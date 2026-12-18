# -*- coding: utf-8 -*-
"""What If Lab NEON kit: everything every episode shares (look, text, camera stage, drawing parts, voice, word
timings, score, mix, render, audio gate). An episode is ONE file in episodes/ (see episodes/WL-N01_gold_cube.py and
WL_NEON_METHOD.md); build it with one command:  python wl_make.py episodes/WL-NNN_slug.py

Free stack only: skia-python, Pillow, numpy, ffmpeg, Kokoro (voice), faster-whisper (word times).
"""
import json, math, os, subprocess, sys, wave
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import neon as N
from neon import clamp, seg, smooth, eout, ein, back, lerp, col, stroke, fill, circle, line, glow_blob

_stroke = stroke


def stroke(c, path, color, w=7, a=1.0, glow=1.0, dash=None, phase=0.0, trim=None, core=True):
    """neon.stroke, but an empty or full trim is not a path effect (Skia returns None for those)"""
    if trim is not None:
        if trim[1] - trim[0] <= 0.002: return
        if trim[0] <= 0.001 and trim[1] >= 0.999: trim = None
    _stroke(c, path, color, w, a, glow, dash, phase, trim, core)


W, H = 1080, 1920
FPS = int(os.environ.get("WL_FPS", "60"))
G = 1300
VOICE = os.environ.get("WL_VOICE", "am_michael")
WHITE = (245, 246, 250); GOLD = (255, 198, 58); CYAN = (84, 214, 255); RED = (255, 76, 86)
DIM = (120, 132, 170); PINK = (255, 110, 180); BG0 = (11, 15, 40); BG1 = (4, 5, 16)

# ------------------------------------------------------------------ episode state (set by begin())
SPEC = {}; L = []; WORDS = []; S = []; END = 0.0; VO = ""; TEASE = None; T_NEXT = 0.0
_EP = dict(scenes=[], cues=lambda: [], plan=None, riser=None, hush=None, sheet=None)
MODELS = os.environ.get("WL_MODELS", os.path.join(HERE, "models") + os.sep)   # Kokoro onnx + voices (voice step only)
GATE = os.environ.get("WL_GATE", os.path.join(HERE, "audio_qa_micro.py"))      # blocking audio gate ships with the kit
NEXT_HOLD = 1.9                                  # seconds the UP NEXT card stays on screen (it is the last frame)


def vo_dir(spec_path):
    return os.path.join(os.path.dirname(os.path.abspath(spec_path)), "vo", os.path.basename(spec_path)[:-3])


def begin(spec, spec_path):
    """load the episode's voice timings; call it before `from wl_kit import *` so S, END, wt see this episode"""
    global SPEC, L, WORDS, S, END, VO, TEASE, T_NEXT
    SPEC = spec; VO = vo_dir(spec_path)
    L = json.load(open(os.path.join(VO, VOICE + ".json")))
    WORDS = json.load(open(os.path.join(VO, VOICE + ".words.json")))
    S = [l["start"] for l in L]
    TEASE = os.environ.get("WL_TEASE") or spec.get("next_tease")
    T_NEXT = L[-1]["end"] + (0.55 if TEASE else 1.25)       # the UP NEXT card cuts in here
    END = T_NEXT + (NEXT_HOLD if TEASE else 0.0)


def register(scenes, cues, plan=None, riser=None, hush=None, sheet=None):
    """scenes [(t0, fn)], cues() -> [(t, kind)], plan [(t0, t1, chord)], riser (t0, t1), hush (t0, t1), sheet [t]"""
    _EP.update(scenes=scenes, cues=cues, plan=plan, riser=riser, hush=hush, sheet=sheet)


def wt(prefix, after=0.0):
    """start time of the first spoken word that begins with `prefix`, at or after `after` seconds"""
    for w, a, b in WORDS:
        if a >= after - 0.01 and w.lower().lstrip(",.").startswith(prefix):
            return a
    raise KeyError("no word starting %r after %.2f s; heard: %s" % (prefix, after, " ".join(w for w, _, _ in WORDS)))


# ------------------------------------------------------------------ text (Latin, Inter Display)
_TC = {}
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-%s.otf"


def text_img(s, px, color, wt_="Black"):
    k = (s, int(px), color, wt_)
    if k in _TC: return _TC[k]
    f = ImageFont.truetype(FONT % wt_, int(px))
    tmp = ImageDraw.Draw(Image.new("L", (8, 8)))
    l, t, r, b = tmp.textbbox((0, 0), s, font=f)
    pad = int(px * 0.6); w, h = r - l + 2 * pad, b - t + 2 * pad
    base = Image.new("L", (w, h), 0)
    ImageDraw.Draw(base).text((pad - l, pad - t), s, font=f, fill=255)
    glow = base.filter(ImageFilter.GaussianBlur(px * 0.15))
    out = np.zeros((h, w, 4), np.float32)
    ga = np.asarray(glow, np.float32) / 255 * 0.5; ta = np.asarray(base, np.float32) / 255
    for i in range(3):
        core = color[i] * 0.3 + 255 * 0.7 if color == WHITE else color[i] * 0.86 + 255 * 0.14
        out[..., i] = color[i] * ga * (1 - ta) + core * ta
    out[..., 3] = (ga * (1 - ta) + ta) * 255
    arr = np.ascontiguousarray(np.clip(out, 0, 255).astype(np.uint8))
    img = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    _TC[k] = (img, w, h, px); return _TC[k]


def text(c, s, x, y, px, color=WHITE, a=1.0, scale=1.0, wt_="Black", maxw=W * 0.9, rot=0.0):
    if a <= 0.003: return
    img, w, h, _ = text_img(s, px, color, wt_)
    sc = scale * min(1.0, maxw / max(1, w - px * 1.2))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.drawImage(img, -w / 2, -h / 2, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear),
                skia.Paint(Color=skia.Color(255, 255, 255, int(255 * clamp(a)))))
    c.restore()


def cap(c, s, t, t0, t1, y=320, px=112, color=WHITE):
    """keyword caption: pops in with overshoot, holds, drops out fast"""
    if t < t0 or t > t1 + 0.2: return
    k = back(seg(t, t0, t0 + 0.26)); a = seg(t, t0, t0 + 0.1) * (1 - seg(t, t1, t1 + 0.16))
    text(c, s, W / 2, y + (1 - eout(seg(t, t0, t0 + 0.28))) * 30, px, color, a, 0.7 + 0.3 * k)


# ------------------------------------------------------------------ stage
_STARS = np.random.RandomState(7).rand(90, 4)


def stage(c, t, drift=0.0, ground=True, a_ground=1.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(BG0), col(BG1)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    glow_blob(c, W / 2, 760, 900, (40, 60, 150), 0.30)
    for sx, sy, sr, sp in _STARS:
        x = (sx * W + drift * (0.3 + sr) * 40 + t * 6 * (0.2 + sr)) % W; y = sy * 1500
        tw = 0.35 + 0.65 * abs(math.sin(t * (0.6 + sp * 1.7) + sx * 9))
        c.drawCircle(x, y, 1.2 + 2.2 * sr, skia.Paint(AntiAlias=True, Color=col((160, 185, 255), 0.5 * tw)))
    if ground:
        stroke(c, line((-40, G), (W + 40, G)), DIM, 4, 0.75 * a_ground, 0.7, core=False)


class cam:
    """with cam(c, zoom, focus x, focus y, shake): world drawing"""
    def __init__(s, c, z=1.0, fx=W / 2, fy=H / 2, shake=0.0, t=0.0, rot=0.0):
        s.c, s.z, s.fx, s.fy, s.sh, s.t, s.rot = c, z, fx, fy, shake, t, rot
    def __enter__(s):
        c = s.c; c.save()
        dx = math.sin(s.t * 97) * s.sh; dy = math.cos(s.t * 83) * s.sh * 0.8
        c.translate(W / 2 + dx, H / 2 + dy); c.rotate(s.rot); c.scale(s.z, s.z); c.translate(-s.fx, -s.fy)
    def __exit__(s, *a): s.c.restore()


def punch(t, t0, amp=14.0, dur=0.32):
    """camera shake envelope after a hit at t0"""
    return amp * (1 - seg(t, t0, t0 + dur)) if t >= t0 else 0.0


# ------------------------------------------------------------------ props
def cube_pts(x, y, a, depth=0.42):
    """oblique cube, front face bottom-left (x, y), side a -> the 7 visible corner points"""
    dx, dy = a * depth * 0.9, -a * depth * 0.56
    A, B, C, D = (x, y), (x + a, y), (x + a, y - a), (x, y - a)
    return A, B, C, D, (B[0] + dx, B[1] + dy), (C[0] + dx, C[1] + dy), (D[0] + dx, D[1] + dy)


def poly(*pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p


def cube(c, x, y, a, t=0.0, alpha=1.0, solid=1.0, dash=None, color=GOLD, w=7, level=None, shine=True):
    """solid in [0,1]: 0 = wireframe only (dashed "?" cube), 1 = glowing gold block. level = fill height 0..1."""
    if alpha <= 0.003 or a < 2: return
    A, B, C, D, B2, C2, D2 = cube_pts(x, y, a)
    w = max(2.0, min(w, a * 0.05))
    if solid > 0:
        glow_blob(c, x + a * 0.6, y - a * 0.55, a * 1.25, color, 0.20 * alpha * solid)
        for pts, k in ((poly(A, B, C, D), 0.30), (poly(D, C, C2, D2), 0.44), (poly(B, B2, C2, C), 0.17)):
            fill(c, pts, color, k * alpha * solid)
        if shine and a > 60:                                       # a slow light sweep across the front face
            c.save(); c.clipPath(poly(A, B, C, D), doAntiAlias=True)
            sx = x - a * 0.6 + ((t * 0.38) % 1.0) * a * 2.2
            fill(c, poly((sx, y), (sx + a * 0.16, y), (sx + a * 0.46, y - a), (sx + a * 0.30, y - a)), WHITE,
                 0.16 * alpha * solid, blur=a * 0.03)
            c.restore()
    if level is not None and level > 0:
        lv = clamp(level); yy = y - a * lv
        fill(c, poly(A, B, (x + a, yy), (x, yy)), color, 0.34 * alpha)
        stroke(c, line((x, yy), (x + a, yy)), WHITE, w * 0.7, 0.9 * alpha * (1 - seg(lv, 0.97, 1.0)), 1.2)
    kw = dict(dash=dash, phase=-t * 70) if dash else {}
    edges = skia.Path()
    for p, q in ((A, B), (B, C), (C, D), (D, A), (B, B2), (C, C2), (D, D2), (B2, C2), (C2, D2)):
        edges.moveTo(*p); edges.lineTo(*q)
    stroke(c, edges, color, w, alpha, 1.0, **kw)


def qmark(c, x, y, px, t, a=1.0, color=GOLD):
    text(c, "?", x, y, px, color, a, 1.0 + 0.06 * math.sin(t * 5.2))


def bar(c, x, y, w, a=1.0, rot=0.0, color=GOLD):
    """a gold bar seen from the side (trapezoid), centre (x, y)"""
    h = w * 0.34
    c.save(); c.translate(x, y); c.rotate(rot)
    p = poly((-w / 2, h / 2), (w / 2, h / 2), (w * 0.38, -h / 2), (-w * 0.38, -h / 2))
    fill(c, p, color, 0.34 * a); stroke(c, p, color, max(2.5, w * 0.045), a, 0.8)
    c.restore()


def watt(c, x, y, s=1.0, t=0.0, a=1.0, glow=1.0, **kw):
    """Watt: the faceless character + a warm bulb halo and three light rays over the head"""
    if a <= 0.003: return
    hy = y - (52 + 118 + 46 * 0.72) * s
    pulse = 0.75 + 0.25 * math.sin(t * 4.0)
    glow_blob(c, x, hy, 150 * s, GOLD, 0.34 * a * glow * pulse)
    for ang in (-52, -90, -128):
        r0, r1 = 66 * s, (88 + 10 * pulse) * s
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        stroke(c, line((x + ca * r0, hy + sa * r0), (x + ca * r1, hy + sa * r1)), GOLD, 5.5 * s, 0.9 * a * glow, 0.9)
    N.character(c, x, y, s, t, a, **kw)
    by = y - 52 * s
    bolt = poly((x + 5 * s, by - 86 * s), (x - 9 * s, by - 56 * s), (x + 2 * s, by - 56 * s), (x - 5 * s, by - 30 * s),
                (x + 11 * s, by - 64 * s), (x, by - 64 * s))
    fill(c, bolt, (255, 176, 30), a)


def dim_arrow(c, x0, x1, y, label, color, k, px=64, tick=22):
    """a measured span: line with end ticks that draws on, label under it"""
    if k <= 0: return
    k = eout(k); m = (x0 + x1) / 2; h = (x1 - x0) / 2 * k
    p = skia.Path()
    p.moveTo(m - h, y); p.lineTo(m + h, y)
    p.moveTo(m - h, y - tick); p.lineTo(m - h, y + tick); p.moveTo(m + h, y - tick); p.lineTo(m + h, y + tick)
    stroke(c, p, color, 5, 1.0, 0.9)
    text(c, label, m, y + px * 0.95, px, color, seg(k, 0.5, 1.0), 0.8 + 0.2 * back(seg(k, 0.4, 1.0)))


def sparks(c, x, y, t, t0, n=12, color=GOLD, spread=260, seed=1, life=0.5):
    if t < t0 or t > t0 + life: return
    k = (t - t0) / life; rs = np.random.RandomState(seed)
    for i in range(n):
        ang = rs.uniform(-math.pi, 0.15); sp = rs.uniform(0.45, 1.0) * spread
        px = x + math.cos(ang) * sp * eout(k); py = y + math.sin(ang) * sp * eout(k) + 240 * k * k
        qx = x + math.cos(ang) * sp * eout(max(0, k - 0.12)); qy = y + math.sin(ang) * sp * eout(max(0, k - 0.12)) + 240 * max(0, k - 0.12) ** 2
        stroke(c, line((qx, qy), (px, py)), color, 5, 1 - k, 0.9)


def ring(c, x, y, t, t0, r=160, color=GOLD, life=0.55, w=7):
    if t < t0 or t > t0 + life: return
    k = (t - t0) / life
    stroke(c, circle(x, y, r * eout(k)), color, w * (1 - k) + 1, 1 - k, 0.9, core=False)


def carton(c, x, y, w, h, color=WHITE, a=1.0, level=0.0, lw=6):
    """milk carton, bottom centre (x, y): body + gable top. level = gold fill 0..1"""
    bh = h * 0.74
    body = poly((x - w / 2, y), (x + w / 2, y), (x + w / 2, y - bh), (x - w / 2, y - bh))
    if level > 0:
        yy = y - bh * clamp(level)
        fill(c, poly((x - w / 2, y), (x + w / 2, y), (x + w / 2, yy), (x - w / 2, yy)), GOLD, 0.5 * a)
        if level < 1: stroke(c, line((x - w / 2, yy), (x + w / 2, yy)), WHITE, lw * 0.6, 0.9 * a, 1.0)
    p = skia.Path(body)
    p.moveTo(x - w / 2, y - bh); p.lineTo(x - w * 0.12, y - h * 0.93); p.lineTo(x + w * 0.12, y - h * 0.93)
    p.lineTo(x + w / 2, y - bh)
    p.moveTo(x - w * 0.12, y - h * 0.93); p.lineTo(x - w * 0.12, y - h); p.lineTo(x + w * 0.12, y - h)
    p.lineTo(x + w * 0.12, y - h * 0.93)
    stroke(c, p, color, lw, a, 0.8)


def mountain_path():
    return poly((40, G), (250, 880), (330, 980), (520, 560), (650, 800), (730, 720), (1040, G), close=False)


def stadium(c, cx, cy, rx, ry, a=1.0, trim=None, color=CYAN, w=6, dash=None, t=0.0):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    p.addOval(skia.Rect.MakeLTRB(cx - rx * 0.62, cy - ry * 0.56, cx + rx * 0.62, cy + ry * 0.56))
    for k in range(10):
        ang = math.radians(18 + k * 36)
        p.moveTo(cx + math.cos(ang) * rx * 0.62, cy + math.sin(ang) * ry * 0.56)
        p.lineTo(cx + math.cos(ang) * rx, cy + math.sin(ang) * ry)
    kw = dict(dash=dash, phase=-t * 70) if dash else {}
    stroke(c, p, color, w, a, 0.9, trim=trim, **kw)




def wrap(s, px, maxw, wt_="Black"):
    """break a caption into lines no wider than maxw"""
    f = ImageFont.truetype(FONT % wt_, px); out = []; cur = ""
    for w in s.split():
        if cur and f.getlength(cur + " " + w) > maxw: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out + [cur] if cur else out


def up_next(c, t):
    """END CARD: 'UP NEXT' + the tease (a question or a claim, never the answer). It is the last frame and it holds."""
    stage(c, t, ground=False)
    k = back(seg(t, T_NEXT, T_NEXT + 0.28)); a = seg(t, T_NEXT, T_NEXT + 0.12)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 230 * k, 560 - 56 * k, 460 * k, 112 * k), 56 * k, 56 * k)
    p = skia.Path(); p.addRRect(r)
    fill(c, p, GOLD, 0.20 * a); stroke(c, p, GOLD, 6, a, 1.1)
    text(c, "UP NEXT", W / 2, 560, 76, GOLD, a, 0.8 + 0.2 * k)
    rows = wrap(TEASE.upper(), 104, W * 0.84)
    y0 = 900 - 62 * (len(rows) - 1)
    for i, row in enumerate(rows):
        ka = seg(t, T_NEXT + 0.14 + 0.07 * i, T_NEXT + 0.36 + 0.07 * i)
        text(c, row, W / 2, y0 + 124 * i + 26 * (1 - eout(ka)), 104, WHITE, ka)
    ring(c, W / 2, 560, t, T_NEXT + 0.25, 300, GOLD, 0.6)
    watt(c, W / 2, 1620, 1.0, t, look=0.0, arm=(W / 2 + 110, 1620 - 350 + 18 * math.sin(t * 9)))
    text(c, "FOLLOW SO YOU DON'T MISS IT", W / 2, 1740, 50, CYAN, seg(t, T_NEXT + 0.6, T_NEXT + 0.85), wt_="ExtraBold")


def frame(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    SC = _EP["scenes"]
    if TEASE and t >= T_NEXT:
        up_next(c, t); cut = T_NEXT
    else:
        fn = [f for t0, f in SC if t >= t0][-1]
        fn(c, t)
        cut = max(t0 for t0, _ in SC if t >= t0)                      # a 2-frame white flash softens each hard cut
    fl = 0.22 * (1 - seg(t, cut, cut + 0.07)) if cut > 0 else 0
    if fl > 0: c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col(WHITE, fl)))
    text(c, "WHAT IF LAB", W / 2, 172, 34, GOLD, 0.55, wt_="ExtraBold")
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), H * 0.68, [col((0, 0, 0), 0), col((0, 0, 0), 0.42)], [0.62, 1.0])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))
    return surf


# ------------------------------------------------------------------ score: clean, tonal, under the voice
SR = 48000
CHORDS = {"Am": (110.0, 164.81, 220.0, 261.63), "F": (87.31, 130.81, 174.61, 220.0), "C": (130.81, 196.0, 261.63, 329.63),
          "G": (98.0, 146.83, 196.0, 246.94), "Dm": (73.42, 146.83, 174.61, 220.0), "Em": (82.41, 123.47, 164.81, 196.0)}


def _env_pluck(k, dec): return np.exp(-k / dec) * np.clip(k / 0.004, 0, 1)


def pluck(m, at, f, amp=0.1, dec=0.28, bright=0.3):
    i = int(at * SR)
    if i < 0 or i >= len(m): return
    k = np.arange(min(len(m) - i, int(1.4 * SR))) / SR
    m[i:i + len(k)] += amp * _env_pluck(k, dec) * (np.sin(2 * np.pi * f * k) + bright * np.sin(4 * np.pi * f * k)
                                                  + 0.5 * bright * np.sin(6 * np.pi * f * k))


def bell(m, at, f, amp=0.12, dec=0.9):
    i = int(at * SR)
    if i < 0 or i >= len(m): return
    k = np.arange(min(len(m) - i, int(2.6 * SR))) / SR
    m[i:i + len(k)] += amp * np.clip(k / 0.003, 0, 1) * (np.exp(-k / dec) * np.sin(2 * np.pi * f * k)
        + 0.5 * np.exp(-k / (dec * 0.6)) * np.sin(2 * np.pi * f * 2.76 * k) + 0.25 * np.exp(-k / (dec * 0.4)) * np.sin(2 * np.pi * f * 5.4 * k))


def thump(m, at, f=128, amp=0.3, dec=0.11):
    i = int(at * SR)
    if i < 0 or i >= len(m): return
    k = np.arange(min(len(m) - i, int(0.6 * SR))) / SR
    m[i:i + len(k)] += amp * np.exp(-k / dec) * np.clip(k / 0.003, 0, 1) * np.sin(2 * np.pi * (f + 60 * np.exp(-k / 0.03)) * k)


def pad(t, freqs, amp):
    s = np.zeros_like(t)
    for f in freqs:
        for d in (-0.003, 0.003):
            s += np.sin(2 * np.pi * f * (1 + d) * t) + 0.28 * np.sin(4 * np.pi * f * (1 + d) * t)
    return s * amp / (2 * len(freqs))


def score(out_wav, voice_wav):
    """bed + accents + voice -> final mix at -14 LUFS; returns the accent windows for the audio gate"""
    import soundfile as sf, pyloudnorm as pyln
    from math import gcd
    from scipy.signal import resample_poly
    n = int(END * SR); t = np.arange(n) / SR
    env = lambda a, b, r=0.5: np.clip((t - a) / r, 0, 1) * np.clip((b - t) / r, 0, 1)
    Am, F, C, Gm = CHORDS["Am"], CHORDS["F"], CHORDS["C"], CHORDS["G"]
    bed = np.zeros(n)
    plan = _EP["plan"]
    if plan is None:                                                  # default: one chord per narration line
        seqc = [Am, F, Am, Gm, C, F, Gm, C]
        plan = [(S[i] if i else 0, S[i + 1] if i + 1 < len(S) else END + 1, seqc[i % 8]) for i in range(len(S))]
    else:
        plan = [(a, b, CHORDS[ch] if isinstance(ch, str) else ch) for a, b, ch in plan]
    hush = _EP["hush"] or (-1, -1)                                    # the pizzicato stops here (the "no" beat)
    cue_list = sorted(_EP["cues"]())
    if TEASE: cue_list.append((T_NEXT, "next"))
    for a, b, ch in plan:
        bed += pad(t, ch, 0.5) * env(a - 0.2, b + 0.2, 0.4)
    beat = 60 / 108 / 2; tt = 0.02; i = 0                             # pizzicato eighths, 108 bpm
    while tt < END - 0.4:
        ch = [p for p in plan if p[0] <= tt < p[1]][0][2]
        seq = [ch[1] * 2, ch[2] * 2, ch[3] * 2, ch[2] * 2, ch[1] * 2, ch[3] * 2, ch[2] * 2, ch[3] * 4 / 2]
        if not (hush[0] <= tt < hush[1]):
            pluck(bed, tt, seq[i % 8], 0.20 if i % 4 == 0 else 0.13, 0.20)
            if i % 4 == 0: pluck(bed, tt, ch[0], 0.22, 0.30, 0.2)
        tt += beat; i += 1
    fx = np.zeros(n); acc = []
    for at, kind in cue_list:
        if kind == "open":
            for j, f in enumerate((440.0, 659.25, 880.0)): bell(fx, at + j * 0.09, f, 0.10, 0.7)
            acc.append((at, at + 0.9))
        elif kind == "pick":
            thump(fx, at, 150, 0.16, 0.06); pluck(fx, at, 1318.5, 0.07, 0.08, 0.5); acc.append((at, at + 0.2))
        elif kind == "cut":
            thump(fx, at, 132, 0.20, 0.09); acc.append((at, at + 0.3))
        elif kind in ("ask", "ask2"):
            f = 523.25 if kind == "ask" else 587.33
            pluck(fx, at, f, 0.14, 0.25); pluck(fx, at + 0.1, f * 1.26, 0.14, 0.3); acc.append((at, at + 0.6))
        elif kind == "no":
            for j, f in enumerate((311.13, 233.08)):
                i0 = int((at + j * 0.16) * SR); k = np.arange(int(0.3 * SR)) / SR
                fx[i0:i0 + len(k)] += 0.14 * np.exp(-k / 0.12) * np.clip(k / 0.004, 0, 1) * (np.sin(2 * np.pi * f * k) + 0.4 * np.sin(4 * np.pi * f * k))
            thump(fx, at, 120, 0.24, 0.12); acc.append((at, at + 0.7))
        elif kind == "land":
            thump(fx, at, 128, 0.26, 0.12)
            for j, f in enumerate((523.25, 659.25, 783.99, 1046.5)): bell(fx, at + 0.04 + j * 0.07, f, 0.085, 0.8)
            acc.append((at, at + 1.3))
        elif kind in ("ding", "ding2"):
            bell(fx, at, 1046.5 if kind == "ding" else 1318.5, 0.085, 0.6); acc.append((at, at + 0.8))
        elif kind == "drop":
            thump(fx, at, 118, 0.30, 0.14); acc.append((at, at + 0.4))
        elif kind == "next":
            thump(fx, at, 128, 0.22, 0.10)
            for j, f in enumerate((783.99, 1046.5, 1318.5)): bell(fx, at + 0.05 + j * 0.09, f, 0.08, 0.9)
            acc.append((at, at + 1.3))
        elif kind == "follow":
            for j, f in enumerate((659.25, 783.99, 1046.5, 1318.5)): bell(fx, at + j * 0.08, f, 0.08, 0.9)
            acc.append((at, at + 1.4))
    # the riser into the reveal: a pure rising tone (no noise)
    if _EP["riser"]:
        r0, r1 = _EP["riser"]
        k = (t - r0) / (r1 - r0); msk = (k > 0) & (k < 1)
        ph = 2 * np.pi * np.cumsum(np.where(msk, 220 * 2 ** (np.clip(k, 0, 1) * 1.6), 0)) / SR
        fx += np.where(msk, 0.07 * np.clip(k, 0, 1) ** 2 * np.sin(ph), 0)
        acc.append((r0, r1))
    v, vsr = sf.read(voice_wav)
    if v.ndim > 1: v = v.mean(axis=1)
    g = gcd(SR, int(vsr)); v = resample_poly(v.astype(np.float64), SR // g, int(vsr) // g)   # 24k voice -> 48k mix
    voice = np.zeros(n); voice[:min(n, len(v))] = v[:n]
    meter = pyln.Meter(SR)
    voice *= 10 ** ((-16.0 - meter.integrated_loudness(voice)) / 20)
    vr = np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2))
    duck = np.ones(n)                                                 # slow duck under each line (no pumping)
    for l in L:
        a, b = l["start"], l["end"]
        duck = np.minimum(duck, 1 - 0.5 * np.clip((t - a + 0.12) / 0.12, 0, 1) * np.clip((b + 0.30 - t) / 0.30, 0, 1))
    from scipy.signal import butter, sosfiltfilt                      # drop < 110 Hz from music + SFX: a phone speaker
    _hp = butter(4, 110.0, "hp", fs=SR, output="sos")                # can't play it and it reads to the gate as rumble
    bed = sosfiltfilt(_hp, bed); fx = sosfiltfilt(_hp, fx)           # (voice is untouched; it has no sub-110 Hz energy)
    bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * vr * 10 ** (-21.0 / 20) * duck
    fxp = np.abs(fx).max() + 1e-9
    fx = fx / fxp * vr * 10 ** (-2.0 / 20) * 0.9                      # accent peaks about the voice RMS
    fade = np.clip(t / 0.05, 0, 1) * np.clip((END - t) / 0.5, 0, 1)
    mix = (voice + bed * fade + fx * fade)
    from scipy.signal import resample_poly                            # target -14 LUFS AND inter-sample (true) peak
    thr = 0.6                                                         # <= -2.0 dBTP together: soft-clip the crest, then
    for _ in range(8):                                                # re-level, and judge the peak in the 4x-oversampled
        mix *= 10 ** ((-14.0 - meter.integrated_loudness(mix)) / 20)  # (true-peak) domain, not on raw samples -- a sample
        tp = np.abs(resample_poly(mix, 4, 1)).max() + 1e-9           # peak under ceiling can still ring over between
        if tp <= 0.794: break                                        # samples. tighten the knee until it clears -2 dBTP,
        mix = np.where(np.abs(mix) > thr, np.sign(mix) * (thr + (0.79 - thr) * np.tanh((np.abs(mix) - thr) / (0.79 - thr))), mix)
        thr *= 0.9                                                    # which keeps AAC under the gate's -1.0 dBTP ceiling
    if tp > 0.794: mix *= 0.794 / tp                                  # last-resort linear guard if it did not converge
    sf.write(out_wav, mix.astype(np.float32), SR, subtype="PCM_16")
    return [[round(a, 3), round(min(b, END), 3)] for a, b in acc]


# ------------------------------------------------------------------ voice + word times (step 1 of wl_make)
def voice(spec, spec_path, force=False):
    """Kokoro narration at native speed (never time-stretched), then word times from faster-whisper"""
    import soundfile as sf
    vo = vo_dir(spec_path); os.makedirs(vo, exist_ok=True)
    wav, meta_p, words_p = (os.path.join(vo, VOICE + e) for e in (".wav", ".json", ".words.json"))
    lines = spec["lines"]; gaps = spec.get("gaps") or [0.30] * len(lines); speed = spec.get("speed", 1.14)
    if not force and os.path.exists(words_p) and [m["text"] for m in json.load(open(meta_p))] == lines:
        print("voice: up to date"); return
    from kokoro_onnx import Kokoro
    k = Kokoro(MODELS + "kokoro-v1.0.onnx", MODELS + "voices-v1.0.bin")
    sr = 24000; t = 0.35; out = [np.zeros(int(t * sr), np.float32)]; meta = []
    for i, s in enumerate(lines):
        a, sr = k.create(spec.get("say", {}).get(i, s), voice=VOICE, speed=speed, lang="en-us" if VOICE[0] == "a" else "en-gb")
        a = np.asarray(a, np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.06 * sr)]
        meta.append(dict(i=i, text=s, start=round(t, 3), end=round(t + len(a) / sr, 3)))
        g = gaps[i] if i < len(lines) - 1 else 0.0
        out += [a, np.zeros(int(g * sr), np.float32)]; t += len(a) / sr + g
    y = np.concatenate(out); y = y / max(1e-6, np.abs(y).max()) * 0.89
    sf.write(wav, y, sr); json.dump(meta, open(meta_p, "w"), indent=1)
    nw = sum(len(m["text"].split()) for m in meta); wpm = round(nw / (len(y) / sr) * 60)
    print("voice:", VOICE, round(len(y) / sr, 2), "s", nw, "words", wpm, "wpm")
    if not 150 <= wpm <= 185: print("  WARNING: pace outside 150-185 wpm; change spec['speed']")
    import librosa
    from faster_whisper import WhisperModel
    asr = WhisperModel("base.en", device="cpu", compute_type="int8")
    segs, _ = asr.transcribe(librosa.resample(y, orig_sr=sr, target_sr=16000), word_timestamps=True)   # array in, not a file
    words = [(w.word.strip(), round(w.start, 3), round(w.end, 3)) for s in segs for w in s.words]
    json.dump(words, open(words_p, "w"))
    print("heard:", " ".join(w for w, _, _ in words))


# ------------------------------------------------------------------ picture
def png(surf, path):
    surf.makeImageSnapshot().save(path, skia.kPNG)


def render(out):
    tmp = out[:-4] + ".mix.wav"
    acc = score(tmp, os.path.join(VO, VOICE + ".wav"))
    json.dump({"lines": [[l["start"], l["end"]] for l in L], "accents": acc}, open(out[:-4] + ".lines.json", "w"))
    n = int(END * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", tmp, "-c:v", "libx264", "-preset", "slow", "-crf", "17",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart",
                           out], stdin=subprocess.PIPE)
    for i in range(n):
        s = frame(i / FPS)
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        if i % 300 == 0: print("frame", i, "/", n, flush=True)
    ff.stdin.close(); ff.wait(); os.remove(tmp)
    print("done", out, round(END, 2), "s")


def sheet(out, times=None):
    """contact sheet: LOOK at it before the full render (overlaps, empty frames, text off the edge)"""
    times = times or _EP["sheet"] or [0.0] + [s + 0.6 for s in S[1:]]
    times = [x for x in times if x < END] + ([T_NEXT + 0.1, END - 0.05] if TEASE else [])
    ims = []
    for tt in times:
        a = frame(tt).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
        ims.append(Image.fromarray(a[..., :3]).resize((270, 480), Image.LANCZOS))
    cols = 8; rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 270, rows * 480), (0, 0, 0))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sh.save(out); print("sheet", out, [round(x, 2) for x in times])


def gate(mp4):
    """the blocking audio gate (clean mix: voice on top, tonal accents, no hiss or rumble); False = do not publish"""
    r = subprocess.run([sys.executable, GATE, mp4, "--lines", mp4[:-4] + ".lines.json"], capture_output=True, text=True)
    print(r.stdout[-1500:], r.stderr[-500:]); return r.returncode == 0
