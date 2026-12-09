"""What If Lab — POP style engine (v2).

Built from short-form retention research (hook <= 2.5 s, bright high-contrast
frames, rapid zoom + colour change + loud audio cue inside 0.8 s, a flash of the
end result first, a visual change on every beat, bold sound-off captions):

  * every narration line is its own SHOT with its own saturated palette and
    background style; shots enter with a whip-pan, white flash or punch-zoom;
  * a 0.55 s FLASH-FORWARD of the climax opens the video, then "rewinds";
  * slam-in stamps, colour emoji stickers, confetti, camera push + shake;
  * kinetic captions (Lilita One, per-word pop, active word highlighted);
  * natural expressive narration (Chatterbox, pre-generated into vox/);
  * a real royalty-free track whose biggest energy DROP is auto-aligned to the
    reveal, ducked under the voice, plus layered SFX on every cut.

Episode module contract:
  META   = dict(id, title, music="file.mp3", credit="...", peak="a6", cta="a8")
  SCRIPT = [("line","a0","text"), ("mark","name"), ...]
  SHOTS  = [dict(at="a0"|seconds, pal=i, bg="burst"|"stripes"|"dots"|"split",
                 enter="whip"|"flash"|"punch"|"wipe"|"cut", paint=fn, z=(1.0,1.08),
                 f=(x,y) close-up focus, cu=1.35 close-up zoom, cuts=[marks] optional), ...]
  Inside a shot the camera cuts to a new framing every ~1.35 s (snapped to the music
  beat): tilted close-up on f, then a medium shot, each with a punch-in. Stamps are
  drawn in screen space so close-ups never crop them.
  SFX    = [(mark_or_seconds, name, gain), ...]
paint(ctx, t, lt, tl) draws the shot content (lt = seconds since the shot began).
"""
import os, sys, json, math, re, subprocess
import multiprocessing as mp
import numpy as np
import soundfile as sf
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from core import W, H, SR, FPS, prog, ease, ease_out, ease_out_back, clamp, lerp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
VOX = os.path.join(ROOT, os.environ.get("WL_VOX", "vox"))
MUSIC = os.path.join(ROOT, "dl", "music")
FONT = "Lilita One"

INK = (0.07, 0.06, 0.12)
WHITE = (1, 1, 1)
YEL = (1.0, 0.86, 0.10)
LIME = (0.62, 1.0, 0.25)

# saturated palettes: (top, bottom, ray tint)
PAL = [
    ((1.00, 0.47, 0.18), (0.98, 0.18, 0.47), (1.0, 0.85, 0.4)),   # 0 orange -> hot pink
    ((0.10, 0.45, 1.00), (0.02, 0.85, 0.95), (0.7, 0.95, 1.0)),   # 1 electric blue -> cyan
    ((0.45, 0.88, 0.20), (0.02, 0.66, 0.60), (0.9, 1.0, 0.6)),    # 2 lime -> teal
    ((0.55, 0.20, 0.95), (0.95, 0.20, 0.70), (1.0, 0.7, 1.0)),    # 3 purple -> magenta
    ((0.35, 0.75, 1.00), (0.80, 0.93, 1.00), (1.0, 1.0, 1.0)),    # 4 day sky
    ((0.05, 0.04, 0.25), (0.30, 0.08, 0.55), (0.6, 0.5, 1.0)),    # 5 space violet
    ((1.00, 0.80, 0.10), (1.00, 0.45, 0.10), (1.0, 1.0, 0.7)),    # 6 sunny yellow -> orange
    ((0.95, 0.15, 0.30), (0.55, 0.05, 0.45), (1.0, 0.6, 0.7)),    # 7 red -> plum
    ((0.00, 0.62, 0.75), (0.00, 0.35, 0.60), (0.6, 1.0, 1.0)),    # 8 teal sea
]


# ============================ text ============================
def font(ctx, size):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def tw(ctx, s, size):
    font(ctx, size)
    return ctx.text_extents(s).x_advance


def txt(ctx, s, x, y, size, fill=WHITE, stroke=INK, sw=None, alpha=1.0, shadow=True):
    """Centred display text with a thick outline + drop shadow (Shorts caption look)."""
    font(ctx, size)
    e = ctx.text_extents(s)
    x0, y0 = x - e.x_advance / 2, y + size * 0.36
    sw = size * 0.2 if sw is None else sw
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if shadow:
        ctx.move_to(x0 + size * 0.06, y0 + size * 0.08); ctx.text_path(s)
        ctx.set_source_rgba(0, 0, 0, 0.35 * alpha); ctx.set_line_width(sw); ctx.stroke_preserve(); ctx.fill()
    ctx.move_to(x0, y0); ctx.text_path(s)
    ctx.set_source_rgba(*stroke, alpha); ctx.set_line_width(sw); ctx.stroke_preserve()
    ctx.set_source_rgba(*fill, alpha); ctx.fill()
    return e.x_advance


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


_HUD = None          # while a shot paints, stamps are queued here and drawn in screen space


def stamp(ctx, s, t, t0, x, y, size=110, fill=YEL, box=None, rot=-0.05, hold=None, scene=False):
    """Slam-in text: drops in big, overshoots, settles; optional coloured box.
    scene=True keeps it in the scene (it moves with the camera, e.g. a label on an object)."""
    if _HUD is not None and not scene:
        _HUD.append((s, t, t0, x, y, size, fill, box, rot, hold)); return
    if t < t0 or (hold is not None and t > t0 + hold):
        return
    k = prog(t, t0, t0 + 0.28)
    sc = lerp(2.4, 1.0, ease_out_back(k, 2.2)) if k < 1 else 1.0 + 0.02 * math.sin((t - t0) * 6)
    a = clamp(k * 3)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    if box:
        w = tw(ctx, s, size) + size * 0.7
        h = size * 1.32
        rrect(ctx, -w / 2 + 10, -h / 2 + 14, w, h, h * 0.3); ctx.set_source_rgba(0, 0, 0, 0.3 * a); ctx.fill()
        rrect(ctx, -w / 2, -h / 2, w, h, h * 0.3); ctx.set_source_rgba(*box, a); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, a); ctx.set_line_width(8); ctx.stroke()
    txt(ctx, s, 0, 0, size, fill, alpha=a)
    ctx.restore()


# ============================ emoji stickers ============================
_EMO = {}


def _emoji_surface(ch):
    if ch in _EMO:
        return _EMO[ch]
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((8, 8), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    a = np.asarray(im).astype(np.float32)
    al = a[..., 3:4] / 255.0
    bgra = np.concatenate([a[..., 2:3] * al, a[..., 1:2] * al, a[..., 0:1] * al, a[..., 3:4]], -1)
    buf = np.ascontiguousarray(bgra.astype(np.uint8))
    h, w = buf.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    if stride != w * 4:
        pad = np.zeros((h, stride // 4, 4), np.uint8); pad[:, :w] = buf; buf = pad
    surf = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h, stride)
    _EMO[ch] = (surf, w, h)
    return _EMO[ch]


def emoji(ctx, ch, x, y, size, t=0.0, t0=None, rot=0.0, bob=0.0):
    """Colour emoji sticker centred at (x,y), `size` px tall; pops in at t0."""
    sc_in = 1.0
    if t0 is not None:
        if t < t0:
            return
        sc_in = ease_out_back(prog(t, t0, t0 + 0.3), 2.5)
        if sc_in < 0.03:
            return
    surf, w, h = _emoji_surface(ch)
    s = size / h * sc_in
    ctx.save(); ctx.translate(x, y + bob * math.sin(t * 4.0)); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_source_surface(surf, -w / 2, -h / 2); ctx.paint()
    ctx.restore()


# ============================ backgrounds ============================
def background(ctx, t, pal, style="burst", lt=0.0):
    c0, c1, ray = PAL[pal]
    g = cairo.LinearGradient(0, 0, W * 0.3, H)
    g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    if style == "burst":
        ctx.save(); ctx.translate(W / 2, H * 0.42); ctx.rotate(t * 0.25)
        n = 18
        for i in range(n):
            a0 = i * 2 * math.pi / n
            ctx.move_to(0, 0); ctx.arc(0, 0, 2200, a0, a0 + math.pi / n); ctx.close_path()
        ctx.set_source_rgba(*ray, 0.16); ctx.fill(); ctx.restore()
    elif style == "stripes":
        ctx.save(); ctx.rotate(-0.5)
        off = (t * 120) % 160
        for x in range(-2400, 2400, 160):
            ctx.rectangle(x + off, -400, 70, 3200)
        ctx.set_source_rgba(*ray, 0.13); ctx.fill(); ctx.restore()
    elif style == "dots":
        off = (t * 40) % 90
        for yy in range(-90, H + 90, 90):
            for xx in range(-90, W + 90, 90):
                r = 10 + 6 * math.sin(yy * 0.01 + xx * 0.01 + t * 2)
                ctx.arc(xx + off + (45 if (yy // 90) % 2 else 0), yy + off, r, 0, 2 * math.pi)
                ctx.new_sub_path()
        ctx.set_source_rgba(*ray, 0.18); ctx.fill()
    elif style == "split":
        ctx.move_to(0, 0); ctx.line_to(W * 0.62, 0); ctx.line_to(W * 0.38, H); ctx.line_to(0, H); ctx.close_path()
        ctx.set_source_rgba(0.08, 0.40, 1.0, 0.85); ctx.fill()
    elif style == "space":
        for i in range(140):
            x = (i * 137.5) % W
            y = (i * 311.7 + 40 * math.sin(i)) % H
            tw_ = 0.5 + 0.5 * math.sin(t * 3 + i)
            ctx.arc(x, y, 1.6 + (i % 3), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.35 + 0.6 * tw_); ctx.fill()
    # floating confetti shapes (always moving)
    for i in range(14):
        sp = 40 + (i % 5) * 18
        x = (i * 193 + 60 * math.sin(t * 0.8 + i)) % W
        y = H - ((i * 271 + t * sp) % (H + 200)) + 100
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * (1 + i % 3) + i)
        if i % 3 == 0:
            ctx.rectangle(-9, -9, 18, 18)
        elif i % 3 == 1:
            ctx.arc(0, 0, 9, 0, 2 * math.pi)
        else:
            ctx.move_to(0, -11); ctx.line_to(10, 8); ctx.line_to(-10, 8); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.28); ctx.fill(); ctx.restore()


def vignette(ctx, a=0.28):
    rg = cairo.RadialGradient(W / 2, H * 0.45, 300, W / 2, H * 0.45, H * 0.78)
    rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0, 0, 0, a)
    ctx.rectangle(0, 0, W, H); ctx.set_source(rg); ctx.fill()


def burst_fx(ctx, x, y, t, t0, dur=0.7, n=22, s=1.0, col=YEL):
    k = prog(t, t0, t0 + dur)
    if k <= 0 or k >= 1:
        return
    for i in range(n):
        a = i / n * 2 * math.pi
        r0, r1 = 40 * s + 300 * s * ease_out(k), 80 * s + 520 * s * ease_out(k)
        ctx.move_to(x + r0 * math.cos(a), y + r0 * math.sin(a))
        ctx.line_to(x + r1 * math.cos(a), y + r1 * math.sin(a))
    ctx.set_source_rgba(*col, 1 - k); ctx.set_line_width(14 * s * (1 - k) + 2); ctx.set_line_cap(1); ctx.stroke()
    for i in range(18):                                   # confetti spray
        a = i * 2.4
        d = 600 * s * ease_out(k)
        ctx.save(); ctx.translate(x + d * math.cos(a), y + d * math.sin(a) + 400 * k * k); ctx.rotate(a + t * 8)
        ctx.rectangle(-12, -7, 24, 14)
        ctx.set_source_rgba(*[(1, .3, .4), (.3, .8, 1), (1, .9, .2), (.5, 1, .4)][i % 4], 1 - k * 0.8); ctx.fill()
        ctx.restore()


# ============================ timeline (pre-generated voice) ============================
def _syl(w):
    return max(1, len(re.findall(r"[aeiouy]+", w.lower())))


class VTL:
    def __init__(self, script, lead=0.15, gap=0.24, tail=1.3):     # v4: 0.24 s breath between lines (v3: 0.10)
        self.lines, self.marks = [], {}
        t = lead
        for it in script:
            if it[0] == "mark":
                self.marks[it[1]] = t
                continue
            _, key, text = it[:3]
            opts = it[3] if len(it) > 3 else {}
            t += opts.get("gap", gap)
            a, sr = sf.read(os.path.join(VOX, key + ".wav"), dtype="float32")
            assert sr == SR, (key, sr)
            dur = len(a) / SR
            words = self._words(key, text, t, dur)
            self.lines.append(dict(key=key, text=text, start=t, end=t + dur, audio=a, words=words,
                                   env=core.envelope(a)))
            self.marks[key] = t
            self.marks[key + "_end"] = t + dur
            t += dur
        self.duration = t + tail

    def _words(self, key, text, t0, dur):
        toks = text.split()
        try:
            ww = json.load(open(os.path.join(VOX, key + ".words.json")))
        except Exception:
            ww = []
        if ww and len(ww) == len(toks):
            return [(w, t0 + s, t0 + e) for w, (_, s, e) in zip(toks, ww)]
        s0 = ww[0][1] if ww else 0.0
        s1 = ww[-1][2] if ww else dur
        wts = [_syl(w) + (0.8 if re.search(r"[,.!?]$", w) else 0) for w in toks]
        tot, acc, out = sum(wts), 0.0, []
        for w, k in zip(toks, wts):
            a = t0 + s0 + (s1 - s0) * acc / tot
            acc += k
            out.append((w, a, t0 + s0 + (s1 - s0) * acc / tot))
        return out

    def s(self, m):
        if callable(m):
            return m(self)
        return m if isinstance(m, (int, float)) else self.marks[m]

    def word_t(self, key, word):
        """Time a given word (prefix match, case-insensitive) is spoken in line `key`."""
        for ln in self.lines:
            if ln["key"] == key:
                for w, a, b in ln["words"]:
                    if re.sub(r"[^a-z0-9]", "", w.lower()).startswith(word.lower()):
                        return a
                return ln["start"]
        raise KeyError(key)

    def mouth(self, t):
        for ln in self.lines:
            if ln["start"] <= t < ln["end"]:
                i = int((t - ln["start"]) * FPS)
                return float(ln["env"][min(i, len(ln["env"]) - 1)])
        return 0.0


# ============================ captions + HUD ============================
CAP_Y = 1520


def captions(ctx, tl, t):
    ln = None
    for l in tl.lines:
        if l["start"] - 0.05 <= t < l["end"] + 0.15:
            ln = l
    if ln is None:
        return
    chunks, cur = [], []
    for w in ln["words"]:
        if cur and (len(cur) >= 3 or sum(len(x[0]) + 1 for x in cur) + len(w[0]) > 17):
            chunks.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.!?,]$", w[0]):
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    ch = chunks[-1]
    for i, c in enumerate(chunks):
        nxt = chunks[i + 1][0][1] if i + 1 < len(chunks) else 1e9
        if t < nxt:
            ch = c
            break
    words = [re.sub(r"[.,]$", "", w[0]).upper() for w in ch]
    act = max([i for i, w in enumerate(ch) if w[1] <= t] + [0])
    size = 96
    sp = size * 0.55
    ws = [tw(ctx, w, size) for w in words]
    tot = sum(ws) + sp * (len(ws) - 1)
    if tot > 980:
        size = size * 980 / tot; sp = size * 0.55
        ws = [tw(ctx, w, size) for w in words]; tot = sum(ws) + sp * (len(ws) - 1)
    pop = ease_out_back(prog(t, ch[0][1] - 0.04, ch[0][1] + 0.16), 2.0)
    if pop < 0.03:
        return
    x = W / 2 - tot / 2
    ctx.save(); ctx.translate(W / 2, CAP_Y); ctx.scale(pop, pop); ctx.translate(-W / 2, -CAP_Y)
    for i, (w, wd) in enumerate(zip(words, ws)):
        cx = x + wd / 2
        ctx.save(); ctx.translate(cx, CAP_Y); s = 1.08 if i == act else 1.0; ctx.scale(s, s)
        txt(ctx, w, 0, 0, size, YEL if i == act else WHITE, INK, sw=size * 0.24)
        ctx.restore()
        x += wd + sp
    ctx.restore()


def progress_bar(ctx, t, dur):
    ctx.rectangle(0, 0, W, 16); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    g = cairo.LinearGradient(0, 0, W, 0)
    g.add_color_stop_rgb(0, *YEL); g.add_color_stop_rgb(1, 1.0, 0.35, 0.5)
    ctx.rectangle(0, 0, W * clamp(t / dur), 16); ctx.set_source(g); ctx.fill()


def brand_tag(ctx):
    s = "WHAT IF LAB"
    w = tw(ctx, s, 36) + 92
    rrect(ctx, 36, H - 96, w, 60, 30); ctx.set_source_rgba(*INK, 0.7); ctx.fill()
    ctx.arc(72, H - 66, 15, 0, 2 * math.pi); ctx.set_source_rgb(*YEL); ctx.fill()
    txt(ctx, s, 36 + 48 + (w - 48) / 2, H - 66, 36, WHITE, shadow=False, sw=0.1)


# ============================ shot director ============================
_EP = _TL = None
FUN = None                # optional v4 fun layer (wl_fun.Fun) set by load()


def _shot_at(t):
    shots = _EP.SHOTS
    cur = 0
    for i, sh in enumerate(shots):
        if _TL.s(sh["at"]) <= t:
            cur = i
    return cur, shots[cur]


CUT_LEN = 1.35            # a new camera framing about every 1.35 s inside each shot
WIPE_COLS = (YEL, (0.98, 0.30, 0.55), (0.25, 0.85, 0.95), (0.62, 0.45, 1.0), LIME)
_CUTS = {}


def _shot_span(i):
    t0 = _TL.s(_EP.SHOTS[i]["at"])
    t1 = _TL.s(_EP.SHOTS[i + 1]["at"]) if i + 1 < len(_EP.SHOTS) else _TL.duration
    return t0, t1


def _cut_times(i):
    """Start times of the camera framings inside shot i: explicit sh['cuts'] or every ~CUT_LEN s,
    snapped to the nearest music beat when one is close (cutting on the beat)."""
    if i in _CUTS:
        return _CUTS[i]
    sh = _EP.SHOTS[i]; t0, t1 = _shot_span(i)
    if "cuts" in sh:
        out = [t0] + sorted(_TL.s(c) for c in sh["cuts"])
    else:
        out, d = [t0], t1 - t0
        n = max(2 if d >= 1.9 else 1, int(round(d / CUT_LEN)))
        bt = getattr(_TL, "beat_times", None)
        for k in range(1, n):
            c = t0 + d * k / n
            if bt is not None and len(bt):
                b = bt[np.argmin(np.abs(bt - c))]
                if abs(b - c) < 0.25:
                    c = float(b)
            if c > out[-1] + 0.7 and c < t1 - 0.7:
                out.append(c)
    # VIRAL B2: no framing held over ~2.3 s (e.g. after an explicit reveal cut): split long holds evenly
    full, ends = [], out[1:] + [t1]
    for a, b in zip(out, ends):
        full.append(a)
        n = int(math.ceil((b - a) / CUT_LEN)) if b - a > 2.3 else 1
        full += [a + (b - a) * k / n for k in range(1, n)]
    out = full
    _CUTS[i] = out
    return out


def cut_list():
    """Every shot start and camera cut of the loaded episode (for QA)."""
    out = []
    for i in range(len(_EP.SHOTS)):
        out += _cut_times(i)
    return sorted(set(round(c, 3) for c in out)) + [_TL.duration]


def _camera(i, sh, t):
    """(scale, centre x, centre y, tilt) of the visible window. Framing 0 is the shot's own slow
    push (z); later framings alternate a tilted close-up on the shot's focus f and a medium shot,
    each with a slow push-in and a zoom punch on the cut."""
    t0, t1 = _shot_span(i)
    cuts = _cut_times(i)
    k = max(j for j, c in enumerate(cuts) if c <= t + 1e-9) if t >= cuts[0] else 0
    c0 = cuts[k]; c1 = cuts[k + 1] if k + 1 < len(cuts) else t1
    p = ease(prog(t, c0, c1))
    z0, z1 = sh.get("z", (1.0, 1.07))
    fx, fy = sh.get("f", (W / 2, H / 2))
    if k == 0:
        sc, cx, cy, rot = lerp(z0, z1, p), W / 2, H / 2, 0.0
    else:
        if k % 2 == 1:
            sc, cx, cy = sh.get("cu", 1.35), fx, fy
            rot = 0.03 if (k // 2) % 2 == 0 else -0.03
        else:
            sc, cx, cy, rot = 1.14, lerp(W / 2, fx, 0.5), lerp(H / 2, fy, 0.5), 0.0
        sc *= (1 + 0.05 * p) * (1 + 0.09 * (1 - ease_out(prog(t, c0, c0 + 0.2))))
    if "zmax" in sh:                 # wide layouts (labels near the edges): gentle, centred framings only
        sc = min(sc, sh["zmax"]); cx = W / 2
    return sc, cx, cy, rot


def _fit(sc, cx, cy, rot):
    """Keep the (possibly tilted) window inside the canvas so no edge ever shows."""
    ca, sa = abs(math.cos(rot)), abs(math.sin(rot))
    hw, hh = W / (2 * sc), H / (2 * sc)
    ex, ey = hw * ca + hh * sa, hh * ca + hw * sa
    cx = clamp(cx, ex, W - ex) if ex < W / 2 else W / 2
    cy = clamp(cy, ey, H - ey) if ey < H / 2 else H / 2
    return cx, cy


def _beat_pulse(t):
    per, ph = getattr(_TL, "beat", (None, None))
    if not per:
        return 0.0
    return max(0.0, math.cos(2 * math.pi * ((t - ph) / per))) ** 3


def _wipe(ctx, t):
    """Diagonal colour band sweeping across the cut into every shot that enters with 'wipe'."""
    for j, sh in enumerate(_EP.SHOTS):
        if sh.get("enter") != "wipe":
            continue
        tj = _TL.s(sh["at"])
        p = prog(t, tj - 0.17, tj + 0.17)
        if 0.0 < p < 1.0:
            x = -800 + (W + 1600) * ease(p)
            col = WIPE_COLS[j % len(WIPE_COLS)]
            ctx.move_to(x - 300, 0); ctx.line_to(x + 220, 0); ctx.line_to(x - 220, H); ctx.line_to(x - 740, H)
            ctx.close_path(); ctx.set_source_rgba(*col, 1.0); ctx.fill()
            ctx.move_to(x + 250, 0); ctx.line_to(x + 320, 0); ctx.line_to(x - 120, H); ctx.line_to(x - 190, H)
            ctx.close_path(); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()


def draw_world(ctx, t):
    global _HUD
    i, sh = _shot_at(t)
    t0, t1 = _shot_span(i)
    lt = t - t0
    enter = sh.get("enter", "cut")
    sc, cx, cy, rot = _camera(i, sh, t)
    dx = 0.0
    if enter == "punch":
        sc *= 1 + 0.22 * (1 - ease_out(prog(lt, 0, 0.22)))
    if enter == "wipe":
        sc *= 1 + 0.15 * (1 - ease_out(prog(lt, 0, 0.25)))
    if enter == "whip":
        dx = W * 0.95 * (1 - ease_out(prog(lt, 0, 0.2))) * sh.get("dir", 1)
    sc *= 1 + 0.014 * _beat_pulse(t)                         # camera breathes on the music beat
    cx, cy = _fit(sc, cx, cy, rot)
    sx = sy = 0.0
    for (st, amp) in sh.get("shake", []):
        k = prog(t, _TL.s(st), _TL.s(st) + 0.45)
        if 0 < k < 1:
            sx += (1 - k) * amp * math.sin(t * 95); sy += (1 - k) * amp * math.cos(t * 81)

    def cam(ctx, extra=1.0, ox=0.0):
        ctx.translate(W / 2 + ox + sx, H / 2 + sy); ctx.scale(sc * extra, sc * extra)
        ctx.rotate(rot); ctx.translate(-cx, -cy)

    ctx.save(); cam(ctx, 1.05)                               # background: no whip offset, overscanned
    background(ctx, t, sh.get("pal", 0), sh.get("bg", "burst"), lt)
    ctx.restore()
    if FUN:
        FUN.under(ctx, t)                                    # v4: focus lines
    _HUD = []
    try:
        ctx.save(); cam(ctx, 1.0, dx)                        # scene: whips / punches / cuts / shakes
        sh["paint"](ctx, t, lt, _TL)
        ctx.restore()
    finally:
        hud, _HUD = _HUD, None
    if FUN:
        FUN.over_scene(ctx, t)                               # v4: suspense spotlight
    ctx.save(); ctx.translate(dx + sx, sy)                   # stamps in screen space, ride the whip
    for a in hud:
        stamp(ctx, *a)
    ctx.restore()
    if enter == "whip" and lt < 0.2:                           # motion streaks
        a = 1 - lt / 0.2
        for k in range(16):
            y = (k * 131 + 47) % H
            ctx.rectangle(0, y, W, 6 + (k % 3) * 5); ctx.set_source_rgba(1, 1, 1, 0.35 * a); ctx.fill()
    if enter == "flash" and lt < 0.25:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 1 - lt / 0.25); ctx.fill()
    if FUN:
        FUN.over(ctx, t)                                     # v4: confetti, reactions, quips
    _wipe(ctx, t)


def draw_hud(ctx, t, vignette_on=True):
    """Screen-space layer drawn once at native resolution (never blurred)."""
    if vignette_on:
        vignette(ctx, 0.22)
    captions(ctx, _TL, t)
    progress_bar(ctx, t, _TL.duration)
    follow_nudge(ctx, t)
    brand_tag(ctx)


def draw_frame(ctx, t):
    draw_world(ctx, t)
    draw_hud(ctx, t)


# ============================ follow nudge (last 3 s) ============================
NUDGE_DEFAULT = "Next experiment drops tomorrow"


def endcard_on():
    """End card (Dec 8, moaz; every batch from February 2027 on, and anything rebuilt): ep.ENDCARD =
    dict(follow=..., tease=..., label=...). Micros (ep.NUDGE_LEN) and ep.NUDGE == '' keep the old path."""
    return bool(getattr(_EP, "ENDCARD", None)) and not hasattr(_EP, "NUDGE_LEN") and getattr(_EP, "NUDGE", "x") != ""


def end_t():
    """End card start: just after the last narrated line, so always after the payoff."""
    return _TL.lines[-1]["end"] + 0.08


def _wrap(ctx, s, size, maxw):
    out = [""]
    for w in s.split():
        c = (out[-1] + " " + w).strip()
        if not out[-1] or tw(ctx, c, size) <= maxw:
            out[-1] = c
        else:
            out.append(w)
    return out


def tease_card(ctx, t, t0, text, label, y=CAP_Y + 40):
    """Open loop: a white lab card with the next episode's question under a Watt-yellow
    'UP NEXT' tab; a little bulb blinks beside it. Stays on the last frame."""
    k = ease_out_back(prog(t, t0, t0 + 0.4), 1.8)
    if k < 0.03:                                             # scale(0) guard
        return
    size = 62; ls = _wrap(ctx, text, size, 820)
    if len(ls) > 2:
        size = 52; ls = _wrap(ctx, text, size, 880)
    w = max(560, max(tw(ctx, x, size) for x in ls) + 110)
    lh = size * 1.2; h = len(ls) * lh + 78
    bob = 7 * math.sin((t - t0) * 5.0)
    ctx.save(); ctx.translate(W / 2, y + bob); ctx.scale(k, k); ctx.rotate(-0.015)
    rrect(ctx, -w / 2 + 10, -h / 2 + 12, w, h, 36); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 36); ctx.set_source_rgb(*WHITE); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for j, x in enumerate(ls):
        txt(ctx, x, 0, -h / 2 + 48 + lh * (j + 0.5), size, INK, shadow=False, sw=0.1)
    lw = tw(ctx, label, 42) + 44
    ctx.save(); ctx.translate(-w / 2 + 40 + lw / 2, -h / 2 - 4); ctx.rotate(-0.05)
    rrect(ctx, -lw / 2, -30, lw, 60, 30); ctx.set_source_rgb(*YEL); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    txt(ctx, label, 0, 2, 42, INK, shadow=False, sw=0.1)
    ctx.restore()
    on = (t - t0) % 0.9 < 0.6                                # blinking bulb on the card's corner
    bx, by = w / 2 - 6, -h / 2 + 4
    ctx.arc(bx, by, 30, 0, 2 * math.pi); ctx.set_source_rgb(*(YEL if on else (0.85, 0.82, 0.70))); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(bx - 12, by + 26, 24, 14); ctx.fill()
    ctx.restore()


def end_card(ctx, t):
    te = end_t()
    if t < te:
        return
    ec = _EP.ENDCARD
    follow_nudge(ctx, t, txt_s=ec.get("follow", "Follow: new experiments every day"), t0=te, t1=_TL.duration + 1.0)
    tease_card(ctx, t, te + 0.55, ec.get("tease") or "Next experiment drops tomorrow", ec.get("label", "UP NEXT"))


def follow_nudge(ctx, t, txt_s=None, t0=None, t1=None):
    """Indirect follow reminder: a chip with a winking Watt-yellow bulb dot and a pulsing
    red follow button, in the last ~3 s. Text per episode via ep.NUDGE ('' turns it off).
    With ep.ENDCARD set, end_card() calls it with its own text and window instead."""
    if txt_s is None:
        if endcard_on():
            return end_card(ctx, t)
        txt_s = getattr(_EP, "NUDGE", NUDGE_DEFAULT)
    # episodes: last 3.3 s at the top; 6-7 s micros (Feb 2027 on): ep.NUDGE_LEN ~1.5 s right after
    # the payoff, at ep.NUDGE_Y (the caption line, empty by then), scaled by ep.NUDGE_K
    if t0 is None:
        t0 = _TL.duration - getattr(_EP, "NUDGE_LEN", 3.3)
        t1 = _TL.duration - getattr(_EP, "NUDGE_GAP", 0.3)
    if not txt_s or not (t0 <= t < t1):
        return
    a = ease_out_back(prog(t, t0, t0 + 0.35), 2.0)
    if a < 0.03:                                             # scale(0) guard
        return
    o = 1 - prog(t, t1 - 0.25, t1)
    size = 46
    w = tw(ctx, txt_s, size) + 64 + 120
    h = 92
    k = getattr(_EP, "NUDGE_K", 1.0)
    ctx.save(); ctx.translate(W / 2, getattr(_EP, "NUDGE_Y", 178)); ctx.scale(a * k, a * k); ctx.rotate(-0.02)
    rrect(ctx, -w / 2 + 8, -h / 2 + 10, w, h, h / 2); ctx.set_source_rgba(0, 0, 0, 0.3 * o); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.set_source_rgba(*WHITE, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(7); ctx.stroke()
    bx = -w / 2 + 50                                         # winking bulb face
    ctx.arc(bx, 0, 30, 0, 2 * math.pi); ctx.set_source_rgba(*YEL, o); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, o); ctx.set_line_width(5); ctx.stroke()
    wink = (t - t0) % 1.6 < 0.22
    ctx.set_line_width(5)
    if wink:
        ctx.move_to(bx - 15, -6); ctx.line_to(bx - 4, -6)
    else:
        ctx.arc(bx - 10, -6, 4.5, 0, 2 * math.pi); ctx.fill()
    ctx.arc(bx + 10, -6, 4.5, 0, 2 * math.pi); ctx.fill()
    ctx.arc(bx, 4, 11, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    txt(ctx, txt_s, bx + 40 + tw(ctx, txt_s, size) / 2, 2, size, INK, shadow=False, sw=0.1, alpha=o)
    px = w / 2 - 52                                          # pulsing red follow button
    pr = 32 * (1 + 0.1 * math.sin((t - t0) * 9))
    ctx.arc(px, 0, pr, 0, 2 * math.pi); ctx.set_source_rgba(0.93, 0.16, 0.22, o); ctx.fill()
    ctx.set_source_rgba(*WHITE, o); ctx.set_line_width(7)
    ctx.move_to(px - 13, 0); ctx.line_to(px + 13, 0); ctx.move_to(px, -13); ctx.line_to(px, 13); ctx.stroke()
    ctx.restore()


# ============================ new bar (Dec 2026) ============================
# 60 fps; the moving world is supersampled (x1.34) and motion-blurred (2 sub-frames over a
# 0.6 shutter); captions/progress/nudge/brand are drawn once at native resolution on top;
# then a light grade + bloom + grain + vignette, then the v4 glitch. CRF 18 in core.encode.
# WL_NEWBAR=0 renders the old 30 fps look (only for comparisons; never for publishing).
NEWBAR = dict(fps=60, ss=1.34, mblur=2, shutter=0.6)
_VIG = {}


def _vig(h, w):
    k = (h, w)
    if k not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * 0.46) / (h * 0.64)) ** 2)
        _VIG[k] = (1.0 - 0.15 * np.clip((d - 0.62) / 0.7, 0, 1) ** 2)[..., None]
    return _VIG[k]


def _finish(a):
    """Grade + bloom + grain + vignette on a BGRA float array (cairo byte order)."""
    from PIL import Image, ImageFilter
    x = np.clip(a[..., :3] / 255.0, 0, 1)
    x = x + 0.09 * (x - 0.5); x[..., 2] *= 1.015; x[..., 0] *= 0.99
    luma = 0.0722 * x[..., 0] + 0.7152 * x[..., 1] + 0.2126 * x[..., 2]
    bright = np.clip((luma - 0.92) / 0.08, 0, 1)[..., None] * x
    bimg = Image.fromarray((np.clip(bright, 0, 1) * 255).astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(8))
    x = 1 - (1 - x) * (1 - 0.18 * np.asarray(bimg).astype(np.float32) / 255.0)
    x = x + np.random.default_rng().normal(0, 0.007, x.shape).astype(np.float32)
    x = x * _vig(a.shape[0], a.shape[1])
    out = np.empty(a.shape[:2] + (4,), np.uint8)
    out[..., :3] = (np.clip(x, 0, 1) * 255).astype(np.uint8); out[..., 3] = 255
    return out


def _surf_np(surf, w, h):
    st = surf.get_stride()
    return np.ascontiguousarray(np.frombuffer(surf.get_data(), np.uint8).reshape(h, st // 4, 4)[:, :w, :])


def _world_np(t):
    ss = NEWBAR["ss"]
    Ws, Hs = int(round(W * ss)), int(round(H * ss))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Ws, Hs)
    ctx = cairo.Context(surf)
    ctx.scale(ss, ss)
    draw_world(ctx, t)
    surf.flush()
    return _surf_np(surf, Ws, Hs)


def _frame_newbar(i):
    try:
        from PIL import Image
        fps, mb = NEWBAR["fps"], NEWBAR["mblur"]
        t0 = i / fps
        acc = None
        for j in range(mb):
            tt = t0 + (j / mb) * (NEWBAR["shutter"] / fps)
            arr = _world_np(tt).astype(np.float32)
            acc = arr if acc is None else acc + arr
        acc /= mb
        acc = np.asarray(Image.fromarray(acc.astype(np.uint8), "RGBA").resize((W, H), Image.LANCZOS))
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)
        buf[:, :W, :3] = acc[..., :3]; buf[:, :W, 3] = 255
        surf.mark_dirty()
        ctx = cairo.Context(surf)
        draw_hud(ctx, t0, vignette_on=False)                 # the finish adds its own vignette
        surf.flush()
        data = _finish(_surf_np(surf, W, H).astype(np.float32)).tobytes()
        return FUN.post(data, t0) if FUN else data
    except Exception as e:
        import traceback
        raise RuntimeError(f"frame {i} (t={i / NEWBAR['fps']:.2f}s): {e!r}\n{traceback.format_exc()}") from None


def use_newbar():
    return os.environ.get("WL_NEWBAR", "1").strip() not in ("0", "false", "no")


def _frame(i):
    try:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        draw_frame(ctx, i / FPS)
        surf.flush()
        data = bytes(surf.get_data())
        return FUN.post(data, i / FPS) if FUN else data
    except Exception as e:                      # re-raise as a plain, picklable error so the
        import traceback                         # pool reports it instead of hanging forever
        raise RuntimeError(f"frame {i} (t={i / FPS:.2f}s): {e!r}\n{traceback.format_exc()}") from None


# ============================ audio ============================
RNG = np.random.default_rng(3)


def _env(n, a, d):
    return np.minimum(1, np.arange(n) / max(1, int(a * SR))) * np.exp(-np.arange(n) / (d * SR))


def _lowpass_sweep(x, f0, f1):
    n = len(x); fc = np.geomspace(f0, f1, n)
    al = 1 - np.exp(-2 * np.pi * fc / SR)
    y = np.zeros(n, np.float32); acc = 0.0
    for i in range(n):
        acc += al[i] * (x[i] - acc); y[i] = acc
    return y


def sfx(name):
    import wl_fun
    r = wl_fun.sfx(name)
    if r is not None:
        return r
    if name == "impact":
        n = int(0.7 * SR); tt = np.arange(n) / SR
        f = 95 * np.exp(-tt * 6) + 38
        sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5)
        nz = _lowpass_sweep(RNG.standard_normal(n).astype(np.float32), 4000, 300) * np.exp(-tt * 28)
        return (0.9 * sub + 1.2 * nz).astype(np.float32)
    if name in ("whoosh", "rewind"):
        n = int(0.38 * SR)
        x = RNG.standard_normal(n).astype(np.float32)
        y = _lowpass_sweep(x, 300, 6000) if name == "whoosh" else _lowpass_sweep(x, 6000, 250)
        e = np.sin(np.linspace(0, np.pi, n)) ** 2
        return (y * e * 2.2).astype(np.float32)
    if name == "swish":
        n = int(0.16 * SR)
        y = _lowpass_sweep(RNG.standard_normal(n).astype(np.float32), 1500, 9000)
        return (y * np.sin(np.linspace(0, np.pi, n)) ** 2 * 1.3).astype(np.float32)
    if name == "riser":
        n = int(1.6 * SR); tt = np.arange(n) / SR
        x = _lowpass_sweep(RNG.standard_normal(n).astype(np.float32), 400, 9000)
        tone = np.sin(2 * np.pi * np.cumsum(np.geomspace(180, 1400, n)) / SR)
        e = (tt / tt[-1]) ** 2.2
        return ((0.9 * x + 0.25 * tone) * e).astype(np.float32)
    if name == "pop":
        n = int(0.13 * SR); tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * np.cumsum(np.linspace(1100, 450, n)) / SR) * np.exp(-tt * 30) * 0.8).astype(np.float32)
    if name == "ding":
        n = int(1.0 * SR); tt = np.arange(n) / SR
        y = sum(a * np.sin(2 * np.pi * 1318 * r * tt) * np.exp(-tt * d) for r, a, d in ((1, 1, 4), (2.76, .5, 7), (5.4, .25, 11)))
        return (y * 0.45).astype(np.float32)
    if name == "zap":
        n = int(0.45 * SR); tt = np.arange(n) / SR
        return (np.sign(np.sin(2 * np.pi * np.cumsum(np.geomspace(2200, 120, n)) / SR)) * np.exp(-tt * 7) * 0.35).astype(np.float32)
    if name == "boom":
        a = sfx("impact"); tail = RNG.standard_normal(int(1.4 * SR)).astype(np.float32) * _env(int(1.4 * SR), 0.005, 0.35)
        tail = _lowpass_sweep(tail, 1200, 200) * 0.8
        out = np.zeros(len(tail), np.float32); out[:len(a)] += a; return out + tail
    return np.zeros(10, np.float32)


def _music_aligned(path, dur, peak_t):
    wav = "/tmp/_wl_music.wav"
    # v4: clear room for the voice: cut the low-end mud and dip the presence band the narration lives in
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR),
                    "-af", "highpass=f=110,equalizer=f=2600:t=q:w=1.3:g=-5,equalizer=f=350:t=q:w=1.0:g=-2", wav], check=True)
    m, _ = sf.read(wav, dtype="float32")
    hop = SR // 4
    env = np.array([np.sqrt(np.mean(m[i:i + hop] ** 2)) for i in range(0, len(m) - hop, hop)])
    env /= env.max() + 1e-9
    best, best_o = -9, 0
    for o4 in range(0, min(len(env) - int((dur + 1) * 4), 150 * 4)):
        p = o4 + int(peak_t * 4)
        if p < 8 or p + 6 >= len(env):
            continue
        jump = env[p:p + 6].mean() - env[p - 8:p].mean()
        start_ok = env[o4:o4 + 8].mean()
        score = jump + 0.35 * min(start_ok, 0.7)
        if score > best:
            best, best_o = score, o4
    o = best_o / 4.0
    seg = m[int(o * SR): int(o * SR) + int(dur * SR)]
    seg = np.pad(seg, (0, max(0, int(dur * SR) - len(seg))))
    fi, fo = int(0.03 * SR), int(1.5 * SR)
    seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo)
    print(f"   music: {os.path.basename(path)} from {o:.2f}s (drop aligned to {peak_t:.2f}s)")
    return seg / (np.max(np.abs(seg)) + 1e-9)


def _beat_grid(m, dur):
    """Tempo + phase of the music bed from an energy-onset envelope (period 0.36-0.80 s,
    weighted toward ~120 BPM to avoid half/double tempo)."""
    hop = 480; fr = SR / hop
    e = np.add.reduceat(m[: len(m) // hop * hop] ** 2, np.arange(0, len(m) // hop * hop, hop))
    on = np.maximum(0, np.diff(np.log(e + 1e-6), prepend=np.log(e[0] + 1e-6)))
    best = (-1, 0.5, 0.0)
    for per in np.arange(0.36, 0.80, 0.002):
        w = math.exp(-0.5 * (math.log2(per / 0.5) / 0.6) ** 2)
        for ph in np.arange(0, per, 0.01):
            idx = ((ph + np.arange(0, dur - ph, per)) * fr).astype(int)
            idx = idx[idx < len(on)]
            sc = on[idx].mean() * w
            if sc > best[0]:
                best = (sc, per, ph)
    _, per, ph = best
    print(f"   beat: {60 / per:.1f} BPM, phase {ph:.2f}s")
    return per, ph


_CLEAN_SIDE = None


def _mca():
    sys.path.insert(0, os.environ.get("MICRO_TESTS", "/mnt/project-files/studio/micro_tests"))
    import micro_clean_audio
    return micro_clean_audio


def mix_clean(tl, meta, sfx_list, wav):
    """Feb 2027 micros (ep.CLEAN_MIX): the long-form clean mix. Tonal SFX only, no swish on
    every cut, slow side-chain duck, bed band-limited and set -15/-24 dB re the voice."""
    global _CLEAN_SIDE
    C = _mca()
    n = int(tl.duration * SR)
    V = np.zeros(n, np.float32)
    spans = []
    for ln in tl.lines:
        i = int(ln["start"] * SR); a = ln["audio"]; a = C.edge_fade(a / (np.max(np.abs(a)) + 1e-9) * 0.9, SR)
        V[i:i + len(a)] += a[: n - i]
        spans.append(C.active_span(a, SR, ln["start"]))
    F = np.zeros(n, np.float32); acc = []
    for (when, name, g) in sfx_list:
        if callable(name):
            name = name(tl)
        s = C.sfx(name, SR)
        if s is None:                                          # wl_fun tonal one-shots (boing, sparkle, zap)
            import wl_fun
            s = wl_fun.sfx(name) if name not in ("zap",) else sfx(name)
            if s is None:
                s = np.zeros(10, np.float32)
        if name == "riser":
            i = int((tl.s(when) - len(s) / SR) * SR)
        elif name in ("whoosh", "rewind"):
            i = int((tl.s(when) - 0.24) * SR)
        else:
            i = int(tl.s(when) * SR)
        i = max(0, i)
        F[i:i + len(s)] += (s * g)[: n - i]
        if np.any(s):
            acc.append(C.accent_span(i / SR, s, SR))
    peak_t = tl.s(meta["peak"])
    M = _music_aligned(os.path.join(MUSIC, meta["music"]), tl.duration, peak_t)[:n]
    tl.beat = _beat_grid(M, tl.duration)
    tl.beat_times = np.arange(tl.beat[1], tl.duration, tl.beat[0])
    _CUTS.clear()
    last = max(b for a, b in spans) if spans else tl.duration
    out = C.clean_mix(V, F, M, SR, tail_t=last + 0.15)
    _CLEAN_SIDE = (spans, acc)
    sf.write(wav, out, SR)
    return wav


def mix(tl, meta, sfx_list, wav):
    if getattr(_EP, "CLEAN_MIX", False):
        return mix_clean(tl, meta, sfx_list, wav)
    n = int(tl.duration * SR)
    V = np.zeros(n, np.float32)
    for ln in tl.lines:
        i = int(ln["start"] * SR); a = ln["audio"]; a = a / (np.max(np.abs(a)) + 1e-9) * 0.9
        V[i:i + len(a)] += a[: n - i]
    F = np.zeros(n, np.float32)
    for (when, name, g) in sfx_list:
        if callable(name):
            name = name(tl)
        s = sfx(name)
        if name == "riser":
            i = int((tl.s(when) - len(s) / SR) * SR)          # riser ENDS on the mark
        elif name in ("whoosh", "rewind"):
            i = int((tl.s(when) - 0.24) * SR)                 # whoosh peaks ON the cut, clears the first word
        else:
            i = int(tl.s(when) * SR)
        i = max(0, i)
        F[i:i + len(s)] += (s * g)[: n - i]
    peak_t = tl.s(meta["peak"])
    M = _music_aligned(os.path.join(MUSIC, meta["music"]), tl.duration, peak_t)[:n]
    tl.beat = _beat_grid(M, tl.duration)
    tl.beat_times = np.arange(tl.beat[1], tl.duration, tl.beat[0])
    _CUTS.clear()
    sw = sfx("swish")
    for i in range(len(_EP.SHOTS)):                           # a soft swish on every in-shot camera cut
        for c in _cut_times(i)[1:]:
            j = max(0, int((c - 0.08) * SR)); F[j:j + len(sw)] += (sw * 0.22)[: n - j]
    env = np.convolve(np.abs(V), np.ones(int(0.12 * SR)) / int(0.12 * SR), mode="same")
    la = int(0.12 * SR)                                        # look-ahead: duck BEFORE the first syllable
    env = np.maximum(env, np.concatenate([env[la:], np.zeros(la, np.float32)]))
    g = np.clip(env / 0.05, 0, 1)
    duck = 1 - 0.62 * g                                       # v4: deeper ducking (v3 0.5)
    boost = np.where(np.arange(n) / SR >= peak_t, 1.15, 1.0)
    out = V * 1.0 + F * 0.5 * (1 - 0.6 * g) + M * 0.32 * duck * boost   # v4: quieter bed (v3 0.42)
    out /= max(1.0, np.max(np.abs(out)) / 0.97)
    sf.write(wav, out, SR)
    return wav


# ============================ render ============================
def load(ep):
    global _EP, _TL, FUN
    _EP = ep
    FUN = getattr(ep, "FUN", None)
    _TL = VTL(ep.SCRIPT, tail=getattr(ep, "TAIL", 1.3))
    _CUTS.clear()
    return _TL


def render(ep, out_mp4, workers=int(os.environ.get("WL_WORKERS", "4"))):
    tl = load(ep)
    sfx_list = list(ep.SFX)
    if endcard_on():                                          # end card: pop on the follow chip, ding on the tease
        te = end_t()
        sfx_list += [(te, "pop", 0.6), (te + 0.55, "ding", 0.5)]
    wav = mix(tl, ep.META, sfx_list, out_mp4 + ".mix.wav")
    if use_newbar():
        fps = NEWBAR["fps"]; n = int(tl.duration * fps)
        with mp.get_context("fork").Pool(workers) as pool:
            core.encode(pool.imap(_frame_newbar, range(n), chunksize=2), wav, out_mp4, fps=fps)
    else:
        n = int(tl.duration * FPS)
        with mp.get_context("fork").Pool(workers) as pool:
            core.encode(pool.imap(_frame, range(n), chunksize=4), wav, out_mp4)
    os.remove(wav)
    print(f"OK  {tl.duration:5.1f}s  {n} frames -> {out_mp4}")
    if getattr(_EP, "CLEAN_MIX", False) and _CLEAN_SIDE:      # independent check of the final file
        C = _mca(); lines = os.path.splitext(out_mp4)[0] + ".lines.json"
        C.write_lines(lines, *_CLEAN_SIDE)
        C.gate(out_mp4, lines)


def cover(ep, t, path):
    load(ep)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ep.cover(ctx) if hasattr(ep, "cover") else draw_frame(ctx, t)
    surf.flush(); png = path + ".png"; surf.write_to_png(png)
    from PIL import Image
    Image.open(png).convert("RGB").save(path, quality=92); os.remove(png)
    print("OK  cover ->", path)
