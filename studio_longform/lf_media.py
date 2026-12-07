# -*- coding: utf-8 -*-
"""Real-photo background layer for the long-form film.

Loads the free, commercially-licensed JPGs cached by ``fetch_media.py`` into
cairo surfaces and draws them full-bleed with a slow Ken Burns move plus a
cinematic grade, so real imagery carries the narration from beat to beat.
When a beat's image is missing this module reports ``has(...) == False`` and
``build.py`` draws the vector scene instead (graceful fallback — the film
always renders).
"""
import os, hashlib, cairo
from lf_core import W, H, ease, clamp

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "assets", "media")
_STRIDE = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, W)


def slug(q):
    return hashlib.sha1(q.encode()).hexdigest()[:14]


def path_for(query):
    return os.path.join(MEDIA, slug(query) + ".jpg")


CLIPS = os.path.join(HERE, "assets", "clips")


def is_clip(q):
    return q.startswith("clip:")


def clip_spec(q):
    """'clip:key@12.5*0.5' -> (key, start seconds, playback rate)."""
    body = q[5:]
    rate = 1.0
    if "*" in body:
        body, r = body.split("*", 1); rate = float(r)
    start = 0.0
    if "@" in body:
        body, st = body.split("@", 1); start = float(st)
    return body, start, rate


def clip_path(key):
    return os.path.join(CLIPS, key + ".mp4")


def has(query):
    if not query:
        return False
    if is_clip(query):
        return os.path.exists(clip_path(clip_spec(query)[0]))
    return os.path.exists(path_for(query))


_SURF = {}


def _surface(query):
    """Load a cached JPG -> cover-fit WxH -> cairo ARGB32 surface (cached).

    cairo FORMAT_ARGB32 is B,G,R,A in memory (little-endian); alpha is opaque
    so no premultiplication is needed.  The backing buffer is kept alive in
    ``_SURF`` for the surface's lifetime.
    """
    if query in _SURF:
        return _SURF[query][0]
    from PIL import Image
    im = Image.open(path_for(query)).convert("RGB")
    iw, ih = im.size
    if (iw, ih) != (W, H):                       # cover-fit (fetch_media already does this)
        scale = max(W / iw, H / ih)
        nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
        im = im.resize((nw, nh), Image.LANCZOS)
        l, t = (nw - W) // 2, (nh - H) // 2
        im = im.crop((l, t, l + W, t + H))
    r, g, b = im.split()
    opaque = Image.new("L", im.size, 255)
    bgra = Image.merge("RGBA", (b, g, r, opaque))   # bytes come out B,G,R,A
    buf = bytearray(bgra.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, _STRIDE)
    _SURF[query] = (surf, buf)
    return surf


def draw_photo(c, query, lt, dur, seed=0):
    """Full-bleed photo with a slow Ken Burns zoom + gentle diagonal pan."""
    if is_clip(query):
        return draw_clip(c, query, lt, dur, seed=seed)
    surf = _surface(query)
    p = ease(clamp(lt / max(dur, 0.01), 0.0, 1.0))
    z = 1.06 + 0.09 * p                              # 1.06x -> 1.15x over the beat
    dirx = 1 if (seed % 2 == 0) else -1
    diry = 1 if (seed % 3 == 0) else -1
    head = 0.5 * (z - 1.0)                            # max pan that keeps the frame covered
    px = dirx * W * head * 0.55 * p
    py = diry * H * head * 0.45 * p
    c.save()
    c.translate(W / 2 + px, H / 2 + py)
    c.scale(z, z)
    c.translate(-W / 2, -H / 2)
    c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_BILINEAR)
    c.paint()
    c.restore()


def grade(c, key=None):
    """Cinematic grade over a photo: top scrim, subtle accent duotone, vignette.

    Unifies exposure across stock sources and keeps overlaid type legible.
    """
    # top scrim (sits under the chapter label chip)
    g = cairo.LinearGradient(0, 0, 0, H * 0.30)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.50)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    c.set_source(g); c.rectangle(0, 0, W, H * 0.30); c.fill()
    # subtle accent duotone -> ties every photo into the chapter palette
    if key:
        from lf_scenes import pal
        a = pal(key)[1]
        c.save(); c.set_operator(cairo.OPERATOR_MULTIPLY)
        c.set_source_rgba(a[0] * 0.5 + 0.5, a[1] * 0.5 + 0.5, a[2] * 0.5 + 0.5, 0.22)
        c.rectangle(0, 0, W, H); c.fill(); c.restore()
    # cinematic vignette
    rg = cairo.RadialGradient(W / 2, H / 2, H * 0.33, W / 2, H / 2, W * 0.72)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.0)
    rg.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.set_source(rg); c.paint()


# =====================================================================
# CINEMATIC CAMERA (topics with CINEMATIC = True)
# Each shot gets a film-camera move (push / pull / truck / crane) and, where the
# depth map (assets/media/<slug>.depth.png, Depth-Anything-V2-Small, Apache-2.0)
# shows a clear near subject, a focus pull: the background melts into a soft
# lens blur as the camera pushes in, like a shallow-depth-of-field film lens.
# =====================================================================
try:
    import numpy as _np
    import cv2 as _cv2
except Exception:                                   # pragma: no cover
    _np = _cv2 = None

_NP, _DEPTH, _GRID = {}, {}, {}
HW, HH = W // 2, H // 2                            # warp maps are built at half res, then upscaled


def depth_path(query):
    return os.path.join(MEDIA, slug(query) + ".depth.png")


def _rgb_np(query):
    if query not in _NP:
        from PIL import Image
        im = Image.open(path_for(query)).convert("RGB")
        if im.size != (W, H):
            iw, ih = im.size; s = max(W / iw, H / ih)
            nw, nh = int(iw * s + 0.5), int(ih * s + 0.5)
            im = im.resize((nw, nh), Image.LANCZOS)
            l, t = (nw - W) // 2, (nh - H) // 2
            im = im.crop((l, t, l + W, t + H))
        a = _np.asarray(im, dtype=_np.uint8)
        bgra = _np.empty((H, W, 4), _np.uint8)
        bgra[..., 0], bgra[..., 1], bgra[..., 2], bgra[..., 3] = a[..., 2], a[..., 1], a[..., 0], 255
        _NP[query] = bgra
    return _NP[query]


def _depth_np(query):
    """Half-res depth in [0,1], 1 = nearest; smoothed so edges don't tear."""
    if query not in _DEPTH:
        p, d = depth_path(query), None
        if os.path.exists(p):
            raw = _cv2.imread(p, _cv2.IMREAD_UNCHANGED)
            if raw is not None:
                raw = raw.astype(_np.float32)
                if raw.ndim == 3: raw = raw[..., 0]
                raw = _cv2.resize(raw, (HW, HH), interpolation=_cv2.INTER_AREA)
                lo, hi = _np.percentile(raw, 2), _np.percentile(raw, 98)
                d = _np.clip((raw - lo) / max(hi - lo, 1e-6), 0, 1)
                d = _cv2.GaussianBlur(d, (0, 0), 5)
        _DEPTH[query] = d
    return _DEPTH[query]


def _grid():
    if "g" not in _GRID:
        u = _np.linspace(-1, 1, HW, dtype=_np.float32)[None, :].repeat(HH, 0)
        v = _np.linspace(-1, 1, HH, dtype=_np.float32)[:, None].repeat(HW, 1)
        _GRID["g"] = (u, v)
    return _GRID["g"]


# camera vocabulary per shot: (zoom from, zoom to, pan x px, pan y px, focus pull 0..1)
MOVES = [
    (1.06, 1.16, 0, 0, 1.0),        # slow push-in while focus pulls onto the subject
    (1.16, 1.06, 0, 0, 0.0),        # pull back to reveal (deep focus)
    (1.12, 1.13, 60, 0, 0.7),       # truck right
    (1.12, 1.13, -60, 0, 0.7),      # truck left
    (1.11, 1.15, 0, -44, 0.5),      # crane up
]
_LAY = {}                            # query -> (img BGRA, blurred BGRA, far-weight float32 or None)


def _layers(query):
    """Sharp photo + a lens-blurred copy + a 'far' weight from the depth map. Blending
    them by depth gives a real shallow depth of field (subject sharp, background soft)
    with no geometry change, so nothing can tear or halo. No clear near subject in the
    depth map -> weight None (deep focus, camera move only)."""
    if query in _LAY:
        return _LAY[query]
    if len(_LAY) > 6:
        _LAY.pop(next(iter(_LAY)))
    img = _rgb_np(query)
    small = _cv2.resize(img, (HW, HH), interpolation=_cv2.INTER_AREA)
    blur = _cv2.resize(_cv2.GaussianBlur(small, (0, 0), 4.5), (W, H), interpolation=_cv2.INTER_LINEAR)
    dep, wfar = _depth_np(query), None
    if dep is not None:
        d8 = (dep * 255).astype(_np.uint8)
        thr, m = _cv2.threshold(d8, 0, 255, _cv2.THRESH_BINARY + _cv2.THRESH_OTSU)
        frac = (m > 0).mean()
        if 0.04 <= frac <= 0.60 and thr >= 70:
            t = thr / 255.0
            w = _np.clip((t + 0.06 - dep) / 0.22, 0, 1)          # 0 at the subject, 1 well behind it
            w = _cv2.GaussianBlur(w * w * (3 - 2 * w), (0, 0), 3)
            wfar = _cv2.resize(w, (W, H), interpolation=_cv2.INTER_LINEAR)[..., None].astype(_np.float32)
    res = (img, blur, wfar)
    _LAY[query] = res
    return res


def _affine(z, dx, dy):
    return _np.float32([[z, 0, (1 - z) * W / 2 + dx], [0, z, (1 - z) * H / 2 + dy]])


_READ = {}                           # (query, seed) -> live decoder for a moving-footage shot


_DUR = {}
def clip_duration(key):
    """Length of a normalised clip in seconds (0 if unknown)."""
    if key not in _DUR:
        import subprocess
        try:
            out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                  clip_path(key)], capture_output=True, text=True, timeout=30).stdout.strip()
            _DUR[key] = float(out or 0)
        except Exception:
            _DUR[key] = 0.0
    return _DUR[key]


class _Clip:
    """Streams one normalised 1920x1080/30 fps clip (made by fetch_clips.py) as BGRA frames.
    Frames are pulled in order as the film advances; past the clip's end the last frame holds."""
    def __init__(self, key, start):
        import subprocess
        dur = clip_duration(key)
        if dur and start >= dur - 0.5:                 # a start past the clip's end would give black: wrap it
            start = start % max(dur - 0.5, 0.5)
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", "%.3f" % start, "-i", clip_path(key),
                                   "-f", "rawvideo", "-pix_fmt", "bgra", "-"],
                                  stdout=subprocess.PIPE, stdin=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL)
        self.idx, self.buf, self.done = -1, None, False

    def frame(self, i):
        n = W * H * 4
        while self.idx < i and not self.done:
            b = self.p.stdout.read(n)
            if len(b) < n:
                self.done = True; break
            self.buf = b; self.idx += 1
        return self.buf

    def close(self):
        try:
            self.p.stdout.close(); self.p.kill(); self.p.wait(timeout=5)
        except Exception:
            pass


def draw_clip(c, query, lt, dur, seed=0):
    """Real moving footage (public-domain / CC0 / CC BY video): played at its own rate
    (or slowed with '*0.5'), with a very slow push-in so even static framings breathe."""
    key, start, rate = clip_spec(query)
    from lf_core import FPS
    want = int(max(lt, 0.0) * rate * FPS + 1e-6)
    r = _READ.get((query, seed))
    if r is None or want < r.idx:
        if r is not None:
            r.close()
        for k in list(_READ)[:-3]:                     # keep at most a few decoders alive
            _READ.pop(k).close()
        r = _READ[(query, seed)] = _Clip(key, start)
    buf = r.frame(want)
    if buf is None:
        c.set_source_rgb(0, 0, 0); c.paint(); return
    arr = bytearray(buf)
    surf = cairo.ImageSurface.create_for_data(arr, cairo.FORMAT_ARGB32, W, H, _STRIDE)
    p = ease(clamp(lt / max(dur, 0.01), 0.0, 1.0))
    z = 1.0 + 0.05 * p
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
    c.restore(); surf.finish()


def draw_photo_cine(c, query, lt, dur, seed=0, move=None):
    """One shot: film-camera move (push / pull / truck / crane) with a depth-driven focus
    pull. Falls back to the classic Ken Burns if OpenCV is unavailable."""
    if is_clip(query):
        return draw_clip(c, query, lt, dur, seed=seed)
    if _cv2 is None:
        return draw_photo(c, query, lt, dur, seed=seed)
    z0, z1, px, py, pull = MOVES[(seed if move is None else move) % len(MOVES)]
    p = ease(clamp(lt / max(dur, 0.01), 0.0, 1.0))
    img, blur, wfar = _layers(query)
    src = img
    if wfar is not None and pull > 0:
        k = 0.85 * pull * ease(clamp((p - 0.05) / 0.6, 0, 1))
        src = (img.astype(_np.float32) + (blur.astype(_np.float32) - img) * (wfar * k)).astype(_np.uint8)
    off = p - 0.5
    out = _cv2.warpAffine(src, _affine(z0 + (z1 - z0) * p, px * off, py * off), (W, H),
                          flags=_cv2.INTER_LINEAR, borderMode=_cv2.BORDER_REFLECT)
    out = _np.ascontiguousarray(out); out[..., 3] = 255
    surf = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, W, H, _STRIDE)
    c.save(); c.set_source_surface(surf, 0, 0); c.paint(); c.restore()
    surf.finish()


_TMP = {}
SHOT_X = 0.35          # dissolve between shots inside one beat (seconds)


def draw_shots(c, queries, lt, dur, seed=0):
    """Several photos inside one narrated line: a new image every few seconds, each
    with its own camera move, blended with a short dissolve (never a hard cut)."""
    n = len(queries)
    if n == 1:
        return draw_photo_cine(c, queries[0], lt, dur, seed=seed)
    sl = dur / n
    k = min(int(lt / sl), n - 1)
    slt = lt - k * sl
    if k > 0 and slt < SHOT_X:
        draw_photo_cine(c, queries[k - 1], sl + slt, sl + SHOT_X, seed=seed + 11 * (k - 1))
        if "s" not in _TMP:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); _TMP["s"] = (s, cairo.Context(s))
        s, tc = _TMP["s"]
        draw_photo_cine(tc, queries[k], slt, sl + SHOT_X, seed=seed + 11 * k)
        s.flush()
        c.set_source_surface(s, 0, 0); c.paint_with_alpha(ease(clamp(slt / SHOT_X, 0, 1)))
    else:
        draw_photo_cine(c, queries[k], slt, sl + (SHOT_X if k < n - 1 else 0), seed=seed + 11 * k)


_GRAIN = []


def grain(c, f, amount=0.07):
    """Fine animated film grain (soft-light) so stills read as footage, not slides."""
    if _np is None:
        return
    if not _GRAIN:
        rng = _np.random.default_rng(7)
        for _ in range(6):
            n = rng.normal(128, 38, (HH, HW)).clip(0, 255).astype(_np.uint8)
            a = _np.empty((HH, HW, 4), _np.uint8)
            a[..., 0] = a[..., 1] = a[..., 2] = n; a[..., 3] = 255
            st = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, HW)
            _GRAIN.append((cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, HW, HH, st), a))
    s = _GRAIN[(f // 2) % len(_GRAIN)][0]
    c.save(); c.scale(2, 2); c.set_operator(cairo.OPERATOR_SOFT_LIGHT)
    c.set_source_surface(s, 0, 0); c.paint_with_alpha(amount); c.restore()
