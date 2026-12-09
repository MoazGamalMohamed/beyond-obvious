"""Idiom Zoo -- MOTIVATIONAL lane, photo edition (cinematic lyric video, no characters).

moaz's notes on the lane (Dec 8 2026): no characters, no takeaway card, "a professional song with
professional visuals", and for the next videos "more visuals and vivid images". So this renderer cuts
a sequence of real public-domain photographs (NASA) on the sung lines, each with slow cinematic
camera moves, an orange/teal grade, warm light leaks on the chorus, drifting light motes, and the
sung words in the same gold lyric style as "One small step".

A FILM file (JSON) describes one song:
  {
    "title": "Before You're Ready",          # small title card over the instrumental intro
    "bpm": 94,
    "line_word_counts": [5, 6, ...],         # how the timed words split into sung lines
    "chorus_lines": [4, 5, 6, 7, 12, ...],   # indices of chorus lines (bigger light, faster cuts)
    "word_y": 600, "word_size": 96,
    "shots": [                               # one shot per entry, in order
       {"img": "KSC-...0085", "at": 0,          "move": "push", "focus": [0.5, 0.55]},
       {"img": "NHQ...0002",  "at": "line:3",   "move": "rise"},
       {"img": "iss074...",   "at": "line:7+0.5", ...},    # half way through line 7
       ...
    ]
  }
"at" is 0, a time in seconds, "line:N" (a beat before line N is sung) or "line:N+f" (fraction f
through line N). Moves: push (slow zoom in), pull (zoom out), pan_l / pan_r, rise / fall (tilt).
Optional per shot: "focus" [x, y] (0..1 point of interest), "zoom" [z0, z1], "flip": true.

Images live in IMG_DIR as <id>.jpg (downloaded from images.nasa.gov, all public domain / PAO released).

REAL FOOTAGE (Jan 2027 upgrade): a shot can be a NASA video clip instead of a photo:
   {"vid": "kscsunrise", "vs": 505.0, "speed": 1.0, "at": "line:4", "move": "push", "rev": false}
"vid" = <name>.mp4 in VID_DIR, "vs" = source start (s), "speed" = playback rate (8 = time-lapse of
real-time ISS footage, 1 = real time), "rev": play backwards (dusk -> dawn). The clip's frames are
pre-extracted at 60 fps into VCACHE and then get the same camera move, grade, light and lyrics as photos.

Usage:
  python3 iz_motivational_photo.py <film.json> <audio> <words.json> <out.mp4>
  python3 iz_motivational_photo.py <film.json> <audio> <words.json> <out.png> --frame 20
  python3 iz_motivational_photo.py <film.json> <audio> <words.json> <out.mp4> --draft    # 30 fps
"""
import os, sys, json, math, argparse, subprocess
import multiprocessing as mp
import numpy as np
import soundfile as sf
import cv2

RENDER_KIT = os.environ.get("IZ_RENDER_KIT", "/mnt/project-files/studio/concepts/render_kit")
sys.path.insert(0, RENDER_KIT)
import cairo
import core, draw as D, idiomzoo as IZ
from core import W, H, SR, prog, ease, ease_out, ease_out_back, clamp, lerp
from draw import INK, WHITE

IMG_DIR = os.environ.get("MOT_IMG_DIR", "/home/user/mot/img")
VID_DIR = os.environ.get("MOT_VID_DIR", "/home/user/mot/vid")
VCACHE = os.environ.get("MOT_VCACHE", "/home/user/mot/vcache")
GOLD = (1.0, 0.80, 0.26)
XFADE = 0.45          # verse cross-dissolve (s)
XFADE_CH = 0.16       # chorus cut: short dissolve + light flash

FILM = None; LINES = None; SHOTS = None; IMGS = {}; DUR = 0.0


# ============================= timing =============================
def load_lines(words_json, counts, chorus):
    words = json.load(open(words_json))
    assert sum(counts) == len(words), f"word counts {sum(counts)} != {len(words)} timed words"
    lines, k = [], 0
    for li, c in enumerate(counts):
        ws = [(w, float(t0), float(t1)) for w, t0, t1 in words[k:k + c]]
        k += c
        lines.append(dict(words=ws, t0=ws[0][1], t1=ws[-1][2], chorus=li in chorus))
    return lines


def _at(spec):
    if isinstance(spec, (int, float)):
        return float(spec)
    s = str(spec)
    if s.startswith("line:"):
        body = s[5:]
        f = 0.0
        if "+" in body:
            body, fs = body.split("+"); f = float(fs)
        ln = LINES[int(body)]
        if f == 0.0:
            return max(0.0, ln["t0"] - 0.12)
        return ln["t0"] + f * (ln["t1"] - ln["t0"])
    return float(s)


def build_shots(film):
    out = []
    for i, s in enumerate(film["shots"]):
        d = dict(s); d["t0"] = _at(s.get("at", 0)) if i else 0.0
        out.append(d)
    for i, d in enumerate(out):
        d["t1"] = out[i + 1]["t0"] if i + 1 < len(out) else DUR + 0.5
        # a cut that lands on a chorus line start gets the fast cut + flash
        d["hard"] = any(ln["chorus"] and abs(ln["t0"] - 0.12 - d["t0"]) < 0.05 for ln in LINES)
    return out


# ============================= images + camera =============================
def load_img(name, flip=False):
    key = (name, flip)
    if key not in IMGS:
        im = cv2.imread(os.path.join(IMG_DIR, name + ".jpg"), cv2.IMREAD_COLOR)
        assert im is not None, f"missing image {name}"
        if flip:
            im = im[:, ::-1].copy()
        IMGS[key] = im
    return IMGS[key]


def prep_video(shot):
    """Extract the frames this shot needs (60 fps on the song clock) into VCACHE; store their paths."""
    import hashlib, glob
    span = shot["t1"] - shot["t0"] + XFADE + 0.4
    sp = float(shot.get("speed", 1.0))
    key = hashlib.md5(json.dumps([shot["vid"], shot.get("vs", 0), sp, round(span, 2), shot.get("rev", False)]).encode()).hexdigest()[:12]
    d = os.path.join(VCACHE, f"{shot['vid']}_{key}")
    if not os.path.exists(os.path.join(d, "done")):
        os.makedirs(d, exist_ok=True)
        src_len = span * sp + 0.5
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(shot.get("vs", 0)), "-t", f"{src_len:.2f}",
                        "-i", os.path.join(VID_DIR, shot["vid"] + ".mp4"), "-an",
                        "-vf", f"setpts=(PTS-STARTPTS)/{sp},fps=60,scale=-2:'min(1080,ih)'", "-q:v", "2",
                        os.path.join(d, "%05d.jpg")], check=True)
        open(os.path.join(d, "done"), "w").write("ok")
    fr = sorted(glob.glob(os.path.join(d, "*.jpg")))
    assert fr, f"no frames for {shot['vid']}"
    if shot.get("rev"):
        fr = fr[::-1]
    shot["_frames"] = fr
    shot["_vt0"] = shot["t0"] - XFADE * 0.5 - 0.2


_VF = {}
def src(shot, t):
    """The picture for this shot at song time t: a photo, or the right frame of a video clip."""
    if "vid" not in shot:
        return load_img(shot["img"], shot.get("flip", False))
    fr = shot["_frames"]
    i = int(clamp((t - shot["_vt0"]) * 60.0, 0, len(fr) - 1))
    p = fr[i]
    if p not in _VF:
        if len(_VF) > 24:
            _VF.clear()
        im = cv2.imread(p, cv2.IMREAD_COLOR)
        _VF[p] = im[:, ::-1].copy() if shot.get("flip") else im
    return _VF[p]


def shot_name(shot):
    return shot.get("img") or f"vid:{shot['vid']}@{shot.get('vs', 0)}"


MOVES = {   # (zoom0, zoom1, dx0, dx1, dy0, dy1) -- dx/dy are offsets of the view centre in crop widths
    "push": (1.00, 1.14, 0, 0, 0, 0),
    "pull": (1.16, 1.00, 0, 0, 0, 0),
    "pan_l": (1.10, 1.10, 0.16, -0.16, 0, 0),
    "pan_r": (1.10, 1.10, -0.16, 0.16, 0, 0),
    "rise": (1.10, 1.12, 0, 0, 0.12, -0.12),
    "fall": (1.10, 1.12, 0, 0, -0.12, 0.12),
}


def camera(shot, t):
    """Affine matrix for the shot at time t (slow eased Ken Burns move across the shot)."""
    im = src(shot, t)
    h0, w0 = im.shape[:2]
    z0, z1, dx0, dx1, dy0, dy1 = MOVES[shot.get("move", "push")]
    if "vid" in shot and "zoom" not in shot:          # footage already moves: gentler camera
        z0, z1 = 1.0 + (z0 - 1.0) * 0.5, 1.0 + (z1 - 1.0) * 0.5
    if "zoom" in shot:
        z0, z1 = shot["zoom"]
    span = max(0.5, shot["t1"] - shot["t0"] + XFADE)
    u = clamp((t - shot["t0"] + XFADE * 0.5) / span)
    u = 0.5 - 0.5 * math.cos(math.pi * u) * 0.92 - 0.04 * (1 - u)     # gentle ease, never fully still
    z = lerp(z0, z1, u)
    s = max(W / w0, H / h0) * z                                          # cover + zoom
    fx, fy = shot.get("focus", (0.5, 0.5))
    cw, ch = W / s, H / s                                                # crop size in source px
    cx = fx * w0 + lerp(dx0, dx1, u) * cw
    cy = fy * h0 + lerp(dy0, dy1, u) * ch
    cx = clamp(cx, cw / 2, w0 - cw / 2); cy = clamp(cy, ch / 2, h0 - ch / 2)
    return np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]]), im


def _blurred(name, flip, im=None):
    if im is not None:                                # video frame: blur this frame (cheap at 1/8 size)
        h0, w0 = im.shape[:2]
        sm = cv2.resize(im, (max(8, w0 // 8), max(8, h0 // 8)), interpolation=cv2.INTER_AREA)
        return (cv2.GaussianBlur(sm, (0, 0), 6).astype(np.float32) * 0.42).astype(np.uint8)
    key = (name, flip, "blur")
    if key not in IMGS:
        im = load_img(name, flip)
        h0, w0 = im.shape[:2]
        sm = cv2.resize(im, (max(8, w0 // 8), max(8, h0 // 8)), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), 6)
        IMGS[key] = (sm.astype(np.float32) * 0.42).astype(np.uint8)
    return IMGS[key]


def render_fit(shot, t, punch=1.0):
    """Wide subject: show the WHOLE photo across the frame over a blurred, darkened copy of itself."""
    im = src(shot, t)
    h0, w0 = im.shape[:2]
    span = max(0.5, shot["t1"] - shot["t0"] + XFADE)
    u = clamp((t - shot["t0"] + XFADE * 0.5) / span)
    z0, z1 = shot.get("zoom", (1.00, 1.08))
    z = lerp(z0, z1, 0.5 - 0.5 * math.cos(math.pi * u)) * punch
    bl = _blurred(shot.get("img"), shot.get("flip", False), im if "vid" in shot else None)
    hb, wb = bl.shape[:2]
    sb = max(W / wb, H / hb) * 1.08 * z
    Mb = np.float32([[sb, 0, W / 2 - sb * wb / 2], [0, sb, H / 2 - sb * hb / 2]])
    out = cv2.warpAffine(bl, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    sf_ = W / w0 * shot.get("fit_scale", 1.0) * z
    fy = H * shot.get("fit_y", 0.52)
    Mf = np.float32([[sf_, 0, W / 2 - sf_ * w0 / 2], [0, sf_, fy - sf_ * h0 / 2]])
    fg = cv2.warpAffine(im, Mf, (W, H), flags=cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_REFLECT if shot.get("feather", 0) > 5 else cv2.BORDER_CONSTANT)
    mk = cv2.warpAffine(np.full((h0, w0), 255, np.uint8), Mf, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    mk = cv2.GaussianBlur(mk, (0, 0), float(shot.get("feather", 1.2))).astype(np.float32)[..., None] / 255.0
    sh = cv2.GaussianBlur(mk, (0, 0), 22)[..., None] if mk.ndim == 2 else cv2.GaussianBlur(mk[..., 0], (0, 0), 22)[..., None]
    out = out.astype(np.float32) * (1 - 0.55 * sh)                     # soft drop shadow
    out = out * (1 - mk) + fg.astype(np.float32) * mk
    return np.clip(out, 0, 255).astype(np.uint8)


def render_shot(shot, t, punch=1.0):
    if shot.get("fit"):
        return render_fit(shot, t, punch)
    M, im = camera(shot, t)
    if punch != 1.0:
        M = M.copy(); M[:, :2] *= punch
        M[0, 2] = W / 2 - punch * (W / 2 - M[0, 2]); M[1, 2] = H / 2 - punch * (H / 2 - M[1, 2])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s["t0"] <= t < s["t1"]:
            return i
    return len(SHOTS) - 1


# ============================= look =============================
def chorus_energy(t):
    """0 in verses, ramps to 1 through chorus lines (drives light, motes, beat punch)."""
    e = 0.0
    for ln in LINES:
        if ln["chorus"]:
            e = max(e, ease(prog(t, ln["t0"] - 0.5, ln["t0"])) * (1 - ease(prog(t, ln["t1"] + 0.8, ln["t1"] + 2.0))))
    for a, b in FILM.get("energy", []):          # instrumental / vocalise sections that should glow too
        e = max(e, 0.8 * ease(prog(t, a - 0.8, a)) * (1 - ease(prog(t, b, b + 1.5))))
    return e


def grade(x, t):
    """Cinematic orange/teal grade on a float32 BGR image in 0..1."""
    e = chorus_energy(t)
    luma = x[..., 0] * 0.114 + x[..., 1] * 0.587 + x[..., 2] * 0.299
    sh = np.clip(1 - luma * 1.8, 0, 1)[..., None]                       # shadows -> teal
    hi = np.clip((luma - 0.55) * 2.2, 0, 1)[..., None]                   # highlights -> warm
    x = x + sh * np.float32([0.030, 0.012, -0.020]) + hi * np.float32([-0.030, 0.010, 0.045])
    x = (x - 0.5) * (1.10 + 0.05 * e) + 0.5                              # contrast
    sat = 1.18 + 0.08 * e
    l2 = (x[..., 0] * 0.114 + x[..., 1] * 0.587 + x[..., 2] * 0.299)[..., None]
    x = l2 + (x - l2) * sat
    expo = 0.90 + 0.12 * e                                               # verses a touch darker
    return x * expo


_VIG = None
def vignette():
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2)
        _VIG = (1.0 - 0.32 * np.clip((d - 0.55) / 0.85, 0, 1) ** 1.6)[..., None].astype(np.float32)
    return _VIG


def light_leak(x, t):
    """Warm anamorphic light sweeping across on each chorus cut, plus a soft ambient glow."""
    e = chorus_energy(t)
    add = np.zeros((H // 4, W // 4, 3), np.float32)
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    for s in SHOTS:
        if s["hard"]:
            k = prog(t, s["t0"] - 0.08, s["t0"] + 0.9)
            if 0 < k < 1:
                a = math.sin(math.pi * k) ** 1.5
                cx = lerp(-60, W // 4 + 60, k); cy = (H // 4) * 0.35
                g = np.exp(-(((xx - cx) / 70) ** 2 + ((yy - cy) / 160) ** 2))
                add += g[..., None] * np.float32([0.25, 0.55, 1.0]) * 0.75 * a     # BGR warm
                add += np.float32([0.6, 0.8, 1.0]) * 0.22 * max(0.0, 1 - k * 4)    # quick flash
    if e > 0.01:   # slow drifting corner glow in the chorus
        cx = (W // 4) * (0.8 + 0.12 * math.sin(t * 0.5)); cy = (H // 4) * 0.12
        g = np.exp(-(((xx - cx) / 120) ** 2 + ((yy - cy) / 150) ** 2))
        add += g[..., None] * np.float32([0.18, 0.42, 0.85]) * 0.35 * e
    if not add.any():
        return x
    add = cv2.resize(add, (W, H), interpolation=cv2.INTER_LINEAR)
    return 1 - (1 - x) * (1 - np.clip(add, 0, 1))                       # screen blend


def motes(ctx, t):
    """Floating motes of light drifting up -- richer in the chorus."""
    e = chorus_energy(t)
    for i in range(34):
        ph = (t * (0.035 + 0.012 * (i % 5)) + i * 0.137) % 1.0
        x = (i * 211 + 50 * math.sin(t * 0.35 + i)) % W
        y = H * 1.02 - ph * H * 1.05
        a = (0.10 + 0.30 * e) * (0.5 + 0.5 * math.sin(t * 1.7 + i * 1.3)) * math.sin(math.pi * ph)
        r = 1.6 + (i % 4) * 1.0
        rg = cairo.RadialGradient(x, y, 0, x, y, r * 3.2)
        rg.add_color_stop_rgba(0, 1, 0.93, 0.72, a); rg.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.arc(x, y, r * 3.2, 0, 2 * math.pi); ctx.set_source(rg); ctx.fill()


# ============================= lyrics + title =============================
def active_line(t):
    cur = None
    for ln in LINES:
        if ln["t0"] - 0.25 <= t < ln["t1"] + 0.45:
            cur = ln
    return cur


def _wrap(ctx, words, size, maxw):
    """Split a long line into at most two balanced rows."""
    D.font(ctx, size); sp = size * 0.30
    ws = [D.text_w(ctx, w) for w in words]
    tot = sum(ws) + sp * (len(words) - 1)
    if tot <= maxw or len(words) < 4:
        return [list(range(len(words)))]
    best, bi = 1e9, 1
    for i in range(1, len(words)):
        a = sum(ws[:i]) + sp * (i - 1); b = sum(ws[i:]) + sp * (len(words) - i - 1)
        if max(a, b) < best:
            best, bi = max(a, b), i
    return [list(range(bi)), list(range(bi, len(words)))]


def draw_lyrics(ctx, t):
    ln = active_line(t)
    if not ln:
        return
    disp = [w for w, _, _ in ln["words"]]
    act = max((i for i, (_, a, _) in enumerate(ln["words"]) if t >= a), default=-1)
    size = FILM.get("word_size", 96); y0 = FILM.get("word_y", 600); maxw = 960
    rows = _wrap(ctx, disp, size, maxw)
    D.font(ctx, size)
    for r in rows:   # shrink to fit if one row is still too wide
        wsum = sum(D.text_w(ctx, disp[i]) for i in r) + size * 0.30 * (len(r) - 1)
        if wsum > maxw:
            size = int(size * maxw / wsum); D.font(ctx, size)
    space = size * 0.30; lh = size * 1.18
    top = y0 - lh * (len(rows) - 1) / 2
    rg = cairo.RadialGradient(W / 2, y0, 40, W / 2, y0, 760)       # soft scrim, no hard edges
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.42); rg.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()
    appear = ease_out_back(prog(t, ln["t0"] - 0.2, ln["t0"] + 0.15))
    fade = 1 - ease(prog(t, ln["t1"] + 0.15, ln["t1"] + 0.45))
    for ri, r in enumerate(rows):
        widths = [D.text_w(ctx, disp[i]) for i in r]
        x = W / 2 - (sum(widths) + space * (len(r) - 1)) / 2
        y = top + ri * lh
        for i, wd in zip(r, widths):
            cx = x + wd / 2
            if i == act:
                kmax = min(1.12, 1 + 0.8 * space / wd)              # cap the pop so a long word never eats the gap
                k = kmax * appear + (1 - appear)
                ctx.save(); ctx.translate(cx, y); ctx.scale(k, k)
                D.text(ctx, disp[i], 0, 0, size, GOLD, INK, sw=size * 0.15, alpha=fade); ctx.restore()
            else:
                D.text(ctx, disp[i], cx, y, size, WHITE, INK, sw=size * 0.15, alpha=(0.55 + 0.45 * appear) * fade)
            x += wd + space


def draw_title(ctx, t):
    """A quiet title card over the instrumental intro (lyric-video convention, gone before the vocal)."""
    title = FILM.get("title")
    if not title or not LINES:
        return
    if FILM.get("title_mode") == "end":                                # vocal starts at 0 s: title closes the song
        t_in = LINES[-1]["t1"] + 0.9
        a = ease(prog(t, t_in, t_in + 0.9))
    else:
        t_end = LINES[0]["t0"] - 0.4
        a = 1 - ease(prog(t, t_end - 0.7, t_end))                        # full from frame 0 (first frame = cover)
    if a <= 0.01:
        return
    y = FILM.get("word_y", 600)
    rise = 0.0
    D.font(ctx, 108); w = D.text_w(ctx, title)
    size = 108 if w < 940 else int(108 * 940 / w)
    rg = cairo.RadialGradient(W / 2, y, 40, W / 2, y, 700)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.35 * a); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()
    D.text(ctx, title, W / 2, y + rise, size, GOLD, INK, sw=size * 0.12, alpha=a)
    # thin gold rule under the title
    ww = 220 * (0.35 + 0.65 * ease(prog(t, 0.0, 1.2)))
    ctx.move_to(W / 2 - ww, y + 70 + rise); ctx.line_to(W / 2 + ww, y + 70 + rise)
    ctx.set_source_rgba(*GOLD, 0.8 * a); ctx.set_line_width(4); ctx.stroke()


def draw_nudge(ctx, t):
    """Follow nudge + open loop after the last sung line (moaz, Dec 8: growth change from February).
    Two short lines under the lyric/title area, ~1.5-2 s before the end fade. Film keys:
    "next": title of next Sunday's song -> "Next Sunday: <next>" / "Follow so you don't miss it";
    "nudge": [line1, line2] to override; "nudge": [] turns it off.
    Default: "A new song every Sunday" / "Follow for the next one"."""
    if not LINES:
        return
    lines = FILM.get("nudge")
    if lines is None:
        nxt = FILM.get("next")
        lines = ([f"Next Sunday: {nxt}", "Follow so you don't miss it"] if nxt
                 else ["A new song every Sunday", "Follow for the next one"])
    if not lines:
        return
    t_in = min(max(LINES[-1]["t1"] + 0.5, DUR - 3.4), DUR - 2.2)
    a = ease(prog(t, t_in, t_in + 0.35))
    if a <= 0.01:
        return
    y0 = FILM.get("word_y", 600) + (170 if FILM.get("title_mode") == "end" else 0)
    rise = 18 * (1 - a)
    rg = cairo.RadialGradient(W / 2, y0 + 40, 30, W / 2, y0 + 40, 620)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0.38 * a); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()
    s1 = 60; D.font(ctx, s1); w1 = D.text_w(ctx, lines[0]); s1 = s1 if w1 < 960 else int(s1 * 960 / w1)
    D.text(ctx, lines[0], W / 2, y0 + rise, s1, WHITE, INK, sw=s1 * 0.15, alpha=a)
    if len(lines) > 1:
        s2 = 54; D.font(ctx, s2); w2 = D.text_w(ctx, lines[1]); s2 = s2 if w2 < 960 else int(s2 * 960 / w2)
        D.text(ctx, lines[1], W / 2, y0 + 82 + rise, s2, GOLD, INK, sw=s2 * 0.15, alpha=a)


# ============================= frame =============================
def frame_bgr(t):
    i = shot_at(t)
    cur = SHOTS[i]
    e = chorus_energy(t)
    beat = 60.0 / FILM["bpm"]
    punch = 1.0 + 0.010 * e * max(0.0, math.cos(((t / beat) % 1.0) * 2 * math.pi)) ** 4
    img = render_shot(cur, t, punch).astype(np.float32) / 255.0
    # dissolve from the previous shot across the cut
    if i > 0:
        xf = XFADE_CH if cur["hard"] else XFADE
        k = prog(t, cur["t0"] - xf * 0.5, cur["t0"] + xf * 0.5)
        if k < 1:
            prev = render_shot(SHOTS[i - 1], t, punch).astype(np.float32) / 255.0
            k = ease(k); img = prev * (1 - k) + img * k
    if i + 1 < len(SHOTS):
        nxt = SHOTS[i + 1]; xf = XFADE_CH if nxt["hard"] else XFADE
        k = prog(t, nxt["t0"] - xf * 0.5, nxt["t0"] + xf * 0.5)
        if k > 0:
            n_img = render_shot(nxt, t, punch).astype(np.float32) / 255.0
            k = ease(k); img = img * (1 - k) + n_img * k
    x = grade(img, t)
    x = light_leak(np.clip(x, 0, 1), t)
    # frame 0 is a full picture (it is the Shorts first frame); fade out to black at the end
    fin = 1 - ease(prog(t, DUR - 1.6, DUR - 0.1))
    return np.clip(x * fin, 0, 1)


def _finish(x):
    """Bloom + grain + vignette on float BGR 0..1 -> uint8 BGR."""
    luma = x[..., 0] * 0.114 + x[..., 1] * 0.587 + x[..., 2] * 0.299
    bright = (np.clip((luma - 0.80) / 0.20, 0, 1)[..., None] * x)
    small = cv2.resize(bright, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 6)
    bloom = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
    x = 1 - (1 - x) * (1 - 0.35 * bloom)
    x = x * vignette()
    x = x + np.random.default_rng().normal(0, 0.007, (H, W, 1)).astype(np.float32)
    return (np.clip(x, 0, 1) * 255).astype(np.uint8)


def frame_bytes(t):
    bgr = _finish(frame_bgr(t))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)
    buf[:, :W, :3] = bgr; buf[:, :W, 3] = 255; surf.mark_dirty()
    ctx = cairo.Context(surf)
    motes(ctx, t)
    fin = 1 - ease(prog(t, DUR - 1.6, DUR - 0.1))
    ctx.push_group()
    draw_title(ctx, t); draw_lyrics(ctx, t); draw_nudge(ctx, t); IZ.iz_tag(ctx)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(max(0.0, min(1.0, fin * 1.4)))
    surf.flush()
    return np.ascontiguousarray(buf[:, :W, :]).tobytes()


_FPS = 60
def _fb(i):
    return frame_bytes(i / _FPS)


# ============================= driver =============================
def to_wav(path):
    tmp = "/tmp/_motp_audio.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-ar", str(SR), "-ac", "1", tmp], check=True)
    return tmp


def main():
    global FILM, LINES, SHOTS, DUR, _FPS
    ap = argparse.ArgumentParser()
    ap.add_argument("film"); ap.add_argument("audio"); ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--frame", type=float, default=None)
    ap.add_argument("--sheet", type=str, default=None, help="comma list of times -> one contact sheet PNG")
    ap.add_argument("--draft", action="store_true")
    a = ap.parse_args()
    FILM = json.load(open(a.film))
    sig, _ = sf.read(to_wav(a.audio), dtype="float32")
    DUR = len(sig) / SR
    LINES = load_lines(a.words, FILM["line_word_counts"], set(FILM.get("chorus_lines", [])))
    SHOTS = build_shots(FILM)
    for s in SHOTS:                                   # preload before fork (shared copy-on-write)
        if "vid" in s:
            prep_video(s)
        else:
            load_img(s["img"], s.get("flip", False))
    print("shots:", " | ".join(f"{s['t0']:.1f}-{s['t1']:.1f} {shot_name(s)[:22]}{' *' if s['hard'] else ''}" for s in SHOTS))
    if a.frame is not None or a.sheet:
        ts = [a.frame] if a.frame is not None else [float(v) for v in a.sheet.split(",")]
        ims = []
        for t in ts:
            fr = np.frombuffer(frame_bytes(t), np.uint8).reshape(H, W, 4)[..., :3]
            ims.append(fr)
        if len(ims) == 1:
            cv2.imwrite(a.out, ims[0])
        else:
            th = [cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA) for im in ims]
            cols = 6; rows = (len(th) + cols - 1) // cols
            sheet = np.zeros((rows * 480, cols * 270, 3), np.uint8)
            for k, im in enumerate(th):
                sheet[(k // cols) * 480:(k // cols + 1) * 480, (k % cols) * 270:(k % cols + 1) * 270] = im
            cv2.imwrite(a.out, sheet)
        print("still(s) ->", a.out); return
    _FPS = 30 if a.draft else 60
    n = int(DUR * _FPS)
    with mp.get_context("fork").Pool(4) as pool:
        core.encode(pool.imap(_fb, range(n), chunksize=4), a.audio, a.out, fps=_FPS)
    print(f"OK {DUR:.1f}s ({n} frames @ {_FPS}) -> {a.out}")
    if not a.draft:                                   # clean-audio gate on the final file (moaz, Dec 9)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import micro_clean_audio as MCA
        MCA.gate(a.out)


if __name__ == "__main__":
    main()
