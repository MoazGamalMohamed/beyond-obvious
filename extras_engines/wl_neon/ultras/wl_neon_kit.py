# -*- coding: utf-8 -*-
"""What If Lab NEON ultra-short kit (6-8 s loops), February 2027 on.

Same look, voice and sound as the locked WL neon short (../WL_NEON_METHOD.md, WL-N01 gold cube, moaz Dec 12
"what if lab perfect"): midnight-blue stage, Watt the faceless character with a bulb halo, glowing gold/cyan
line art drawn to scale, one keyword caption at the top popping in on the spoken word, a hard-cut new camera
angle every 2-3 s with a 2-frame flash, Kokoro am_michael at 1.14, a synthesised tonal score (pad + pizzicato,
bells/plucks/thumps, no noise), the voice on top, -14 LUFS. Ultra format (moaz, Dec 7): the claim is on screen
at frame 0 (frame 0 = cover), one number + one picture proves it, a FOLLOW pill "A NEW WHAT IF EVERY DAY" after
the payoff (growth rule, Dec 8), and the last half second fades back to frame 0 so it loops.

An episode module (wlu_NN.py) defines:
    ID, SLUG, TITLE, LINES (2-3 short sentences), GAP (pause after each line)
    HOOK = [(text, colour), (text, colour)]        the two-line caption on frame 0
    def shots(): [(t0, draw_fn(c, t)), ...]        camera angles in order (t0 from K.wt / K.S)
    def captions(c, t): ...                        keyword captions after the hook (K.cap)
    def cues(): [(t, kind), ...]                   sound accents: open, cut, land, ding, ding2, ask, drop, no, tick
    CHORDS = [Am, F, C, ...] (optional)            one chord per shot
Usage (system python3 with skia-python + kokoro-onnx; Whisper runs in /home/user/cbx):
    python3 wlu_NN.py voice                        Kokoro -> WORK/vo/ID.wav/.json + Whisper word times
    python3 wlu_NN.py sheet OUT.png                contact sheet (LOOK at it before rendering)
    python3 wlu_NN.py frame T OUT.png
    python3 wlu_NN.py render OUT.mp4               60 fps CRF 17 + OUT.lines.json, then the clean-audio gate
"""
import json, math, os, subprocess, sys
import numpy as np
import skia
from PIL import Image, ImageDraw, ImageFilter, ImageFont

KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(KIT))                      # neon.py lives one folder up
import neon as N
from neon import clamp, seg, smooth, eout, ein, back, lerp, col, fill, circle, line, glow_blob

W, H = 1080, 1920
FPS = int(os.environ.get("WL_FPS", "60"))
G = 1300
WHITE = (245, 246, 250); GOLD = (255, 198, 58); CYAN = (84, 214, 255); RED = (255, 76, 86)
DIM = (120, 132, 170); PINK = (255, 110, 180); BG0 = (11, 15, 40); BG1 = (4, 5, 16)
VOICE, SPEED = "am_michael", 1.14
WORK = os.environ.get("WLU_WORK", "/home/user/wlu")
KOKORO = os.environ.get("KOKORO_DIR", "/root/studio_m2/studio/models/")
WHISPER_PY = os.environ.get("WHISPER_PY", "/home/user/cbx/bin/python")
MICRO_TESTS = os.environ.get("MICRO_TESTS", "/mnt/project-files/studio/micro_tests")
TAIL = 1.75                                                   # after the last line: follow pill + loop fade

EP = None; L = None; WORDS = None; S = None; END = None; NUDGE_T = None


def _stroke(c, path, color, w=7, a=1.0, glow=1.0, dash=None, phase=0.0, trim=None, core=True):
    if trim is not None:
        if trim[1] - trim[0] <= 0.002: return
        if trim[0] <= 0.001 and trim[1] >= 0.999: trim = None
    N.stroke(c, path, color, w, a, glow, dash, phase, trim, core)


stroke = _stroke


def load(ep):
    """bind an episode and its narration timings"""
    global EP, L, WORDS, S, END, NUDGE_T
    EP = ep
    base = os.path.join(WORK, "vo", ep.ID)
    if os.path.exists(base + ".json") and os.path.exists(base + ".words.json"):
        L = json.load(open(base + ".json")); WORDS = json.load(open(base + ".words.json"))
        S = [l["start"] for l in L]; NUDGE_T = L[-1]["end"] + 0.12; END = L[-1]["end"] + TAIL


def wt(*prefixes, after=0.0):
    """start time of the first spoken word (at or after `after`) that starts with any of the prefixes"""
    for w, a, b in WORDS:
        ww = w.lower().strip(",.!?'\"")
        if a >= after - 0.01 and any(ww.startswith(p) for p in prefixes):
            return a
    raise KeyError(prefixes)


# ------------------------------------------------------------------ text (Inter Display, from the WL-N01 engine)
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


def cap(c, s, t, t0, t1, y=300, px=112, color=WHITE):
    """keyword caption: pops in with overshoot on the word, holds, drops out fast"""
    if t < t0 or t > t1 + 0.2: return
    k = back(seg(t, t0, t0 + 0.26)); a = seg(t, t0, t0 + 0.1) * (1 - seg(t, t1, t1 + 0.16))
    text(c, s, W / 2, y + (1 - eout(seg(t, t0, t0 + 0.28))) * 30, px, color, a, 0.7 + 0.3 * k)


def hook(c, t, t1):
    """the frame-0 caption (two lines), fully on screen from frame 0, drops out at t1"""
    if t > t1 + 0.2: return
    a = 1 - seg(t, t1, t1 + 0.16)
    (s1, c1), (s2, c2) = EP.HOOK
    text(c, s1, W / 2, 300, 112, c1, a)
    text(c, s2, W / 2, 428, 122, c2, a)


# ------------------------------------------------------------------ stage, camera, character, helpers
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
    """with cam(c, zoom, focus x, focus y, shake, t): world drawing"""
    def __init__(s, c, z=1.0, fx=W / 2, fy=H / 2, shake=0.0, t=0.0, rot=0.0):
        s.c, s.z, s.fx, s.fy, s.sh, s.t, s.rot = c, z, fx, fy, shake, t, rot
    def __enter__(s):
        c = s.c; c.save()
        dx = math.sin(s.t * 97) * s.sh; dy = math.cos(s.t * 83) * s.sh * 0.8
        c.translate(W / 2 + dx, H / 2 + dy); c.rotate(s.rot); c.scale(s.z, s.z); c.translate(-s.fx, -s.fy)
    def __exit__(s, *a): s.c.restore()


def punch(t, t0, amp=14.0, dur=0.32):
    return amp * (1 - seg(t, t0, t0 + dur)) if t >= t0 else 0.0


def poly(*pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p


def watt(c, x, y, s=1.0, t=0.0, a=1.0, glow=1.0, **kw):
    """Watt: the faceless character + a warm bulb halo, three light rays and a bolt on the chest"""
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


WATT_H = 52 + 118 + 46 * 1.72                                 # feet to top of head at s = 1 (px)


def dim_arrow(c, x0, x1, y, label, color, k, px=64, tick=22):
    """a measured horizontal span that draws on, label under it"""
    if k <= 0: return
    k = eout(k); m = (x0 + x1) / 2; h = (x1 - x0) / 2 * k
    p = skia.Path()
    p.moveTo(m - h, y); p.lineTo(m + h, y)
    p.moveTo(m - h, y - tick); p.lineTo(m - h, y + tick); p.moveTo(m + h, y - tick); p.lineTo(m + h, y + tick)
    stroke(c, p, color, 5, 1.0, 0.9)
    text(c, label, m, y + px * 0.95, px, color, seg(k, 0.5, 1.0), 0.8 + 0.2 * back(seg(k, 0.4, 1.0)))


def vdim_arrow(c, x, y0, y1, label, color, k, px=64, tick=22, side=1):
    """a measured vertical span (y0 bottom, y1 top) that draws upward, label beside it"""
    if k <= 0: return
    k = eout(k); yt = lerp(y0, y1, k)
    p = skia.Path()
    p.moveTo(x, y0); p.lineTo(x, yt)
    p.moveTo(x - tick, y0); p.lineTo(x + tick, y0); p.moveTo(x - tick, yt); p.lineTo(x + tick, yt)
    stroke(c, p, color, 5, 1.0, 0.9)
    text(c, label, x + side * px * 1.6, (y0 + y1) / 2, px, color, seg(k, 0.5, 1.0), 0.8 + 0.2 * back(seg(k, 0.4, 1.0)))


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


def ball(c, x, y, r, color, a=1.0, w=7, seams=None, t=0.0):
    """a glowing sphere outline with a soft fill; seams = 'basket' | 'tennis' | None"""
    if a <= 0.003 or r <= 0.5: return
    fill(c, circle(x, y, r), color, 0.16 * a)
    stroke(c, circle(x, y, r), color, w, a, 1.0)
    if seams == "basket":
        stroke(c, line((x - r, y), (x + r, y)), color, w * 0.6, 0.8 * a, 0.6, core=False)
        stroke(c, line((x, y - r), (x, y + r)), color, w * 0.6, 0.8 * a, 0.6, core=False)
        for sg in (-1, 1):
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x + sg * r * 1.3 - r * 0.9, y - r, r * 1.8, 2 * r),
                                      (180 if sg > 0 else 0) - 55, 110)
            stroke(c, p, color, w * 0.6, 0.8 * a, 0.6, core=False)
    elif seams == "tennis":
        for sg in (-1, 1):
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x + sg * r * 0.9 - r * 0.8, y - r * 0.8, r * 1.6, r * 1.6),
                                      (180 if sg > 0 else 0) - 55, 110)
            stroke(c, p, WHITE, max(2, w * 0.5), 0.85 * a, 0.5, core=False)


def counter_text(c, v, x, y, px, color, a=1.0, scale=1.0, suffix=""):
    text(c, f"{int(round(v)):,}{suffix}", x, y, px, color, a, scale)


def follow(c, t, t0):
    """the growth nudge after the payoff: FOLLOW pill + reason, at the caption spot"""
    k = back(seg(t, t0 + 0.05, t0 + 0.35)); a = 1 - seg(t, END - 0.6, END - 0.25)
    if a <= 0.01 or t < t0 + 0.05: return
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 250 * k, 300 - 70 * k, 500 * k, 140 * k), 70 * k, 70 * k)
    p = skia.Path(); p.addRRect(r)
    fill(c, p, CYAN, 0.22 * a); stroke(c, p, CYAN, 7, a, 1.1)
    text(c, "FOLLOW", W / 2, 300, 96, WHITE, a * seg(t, t0 + 0.1, t0 + 0.3), 0.8 + 0.2 * k)
    ring(c, W / 2, 300, t, t0 + 0.3, 330, CYAN, 0.6)
    text(c, getattr(EP, "FOLLOW_REASON", "A NEW WHAT IF EVERY DAY"), W / 2, 440, 58, GOLD, a * seg(t, t0 + 0.45, t0 + 0.7),
         wt_="ExtraBold")


# ------------------------------------------------------------------ frame
_F0 = [None]


def _scene(t):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    sh = EP.shots()
    fn = [f for t0, f in sh if t >= t0][-1]
    fn(c, t)
    cut = max(t0 for t0, _ in sh if t >= t0)
    fl = 0.22 * (1 - seg(t, cut, cut + 0.07)) if cut > 0 else 0
    if fl > 0: c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col(WHITE, fl)))
    hook(c, t, EP.HOOK_OUT())
    EP.captions(c, t)
    if t >= NUDGE_T: follow(c, t, NUDGE_T)
    text(c, "WHAT IF LAB", W / 2, 172, 34, GOLD, 0.55, wt_="ExtraBold")
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), H * 0.68, [col((0, 0, 0), 0), col((0, 0, 0), 0.42)], [0.62, 1.0])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))
    return surf


def frame(t):
    surf = _scene(t)
    k = smooth(seg(t, END - 0.55, END - 0.04))                 # loop: fade back to frame 0
    if k > 0:
        if _F0[0] is None: _F0[0] = _scene(0.0).makeImageSnapshot()
        surf.getCanvas().drawImage(_F0[0], 0, 0, skia.SamplingOptions(), skia.Paint(Color=skia.Color(255, 255, 255, int(255 * k))))
    return surf


# ------------------------------------------------------------------ voice
def voice():
    from kokoro_onnx import Kokoro
    import soundfile as sf
    os.makedirs(os.path.join(WORK, "vo"), exist_ok=True)
    k = Kokoro(KOKORO + "kokoro-v1.0.onnx", KOKORO + "voices-v1.0.bin")
    t = 0.30; sr = 24000; out = [np.zeros(int(t * sr), np.float32)]; meta = []
    for i, s in enumerate(EP.LINES):
        a, sr = k.create(s, voice=VOICE, speed=getattr(EP, "SPEED", SPEED), lang="en-us")   # April 2027: per-episode pace
        a = np.asarray(a, np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.06 * sr)]
        meta.append(dict(i=i, text=s, start=round(t, 3), end=round(t + len(a) / sr, 3)))
        g = EP.GAP[i] if i < len(EP.GAP) else 0.0
        out += [a, np.zeros(int(g * sr), np.float32)]; t += len(a) / sr + g
    y = np.concatenate(out); y = y / max(1e-6, np.abs(y).max()) * 0.89
    base = os.path.join(WORK, "vo", EP.ID)
    sf.write(base + ".wav", y, sr); json.dump(meta, open(base + ".json", "w"), indent=1)
    r = subprocess.run([WHISPER_PY, os.path.join(KIT, "words_fw.py"), base + ".wav", base + ".words.json"],
                       capture_output=True, text=True)
    nw = sum(len(m["text"].split()) for m in meta)
    print(EP.ID, "voice", round(len(y) / sr, 2), "s,", nw, "words,", round(nw / (len(y) / sr) * 60), "wpm")
    print("  script :", " ".join(EP.LINES)); print("  whisper:", r.stdout.strip() or r.stderr[-400:])


# ------------------------------------------------------------------ score: clean, tonal, under the voice
SR = 48000
Am, F, C, Gm, Dm, Em = ((110.0, 164.81, 220.0, 261.63), (87.31, 130.81, 174.61, 220.0), (130.81, 196.0, 261.63, 329.63),
                        (98.0, 146.83, 196.0, 246.94), (73.42, 146.83, 174.61, 220.0), (82.41, 164.81, 196.0, 246.94))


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
    import soundfile as sf, pyloudnorm as pyln
    from scipy.signal import resample_poly
    n = int(END * SR); t = np.arange(n) / SR
    env = lambda a, b, r=0.5: np.clip((t - a) / r, 0, 1) * np.clip((b - t) / r, 0, 1)
    sh = [t0 for t0, _ in EP.shots()] + [END + 1]
    chords = getattr(EP, "CHORDS", None) or [Am, F, C, Gm, C, F, Am, C]
    plan = [(sh[i], sh[i + 1], chords[i % len(chords)]) for i in range(len(sh) - 1)]
    plan[-1] = (plan[-1][0], END + 1, plan[-1][2])
    bed = np.zeros(n)
    for a, b, ch in plan:
        bed += pad(t, ch, 0.5) * env(a - 0.2, b + 0.2, 0.3)
    beat = 60 / 108 / 2; tt = 0.02; i = 0                      # pizzicato eighths, 108 bpm
    while tt < END - 0.3:
        ch = [p for p in plan if p[0] <= tt < p[1]][0][2]
        seq = [ch[1] * 2, ch[2] * 2, ch[3] * 2, ch[2] * 2, ch[1] * 2, ch[3] * 2, ch[2] * 2, ch[3] * 2]
        pluck(bed, tt, seq[i % 8], 0.20 if i % 4 == 0 else 0.13, 0.20)
        if i % 4 == 0: pluck(bed, tt, ch[0], 0.22, 0.30, 0.2)
        tt += beat; i += 1
    fx = np.zeros(n); acc = []
    for at, kind in sorted(EP.cues() + [(NUDGE_T + 0.3, "follow")]):
        if kind == "open":
            for j, f in enumerate((440.0, 659.25, 880.0)): bell(fx, at + j * 0.09, f, 0.10, 0.7)
            acc.append((at, at + 0.9))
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
        elif kind == "tick":
            pluck(fx, at, 1567.98, 0.06, 0.05, 0.4); acc.append((at, at + 0.12))
        elif kind == "drop":
            thump(fx, at, 118, 0.30, 0.14); acc.append((at, at + 0.4))
        elif kind == "follow":
            for j, f in enumerate((659.25, 783.99, 1046.5, 1318.5)): bell(fx, at + j * 0.08, f, 0.08, 0.9)
            acc.append((at, at + 1.4))
    from scipy.signal import butter, sosfilt                   # keep the bed and accents out of the rumble band:
    bed = sosfilt(butter(4, 125, "hp", fs=SR, output="sos"), bed)   # the F chord root (87 Hz) read as rumble
    fx = sosfilt(butter(2, 95, "hp", fs=SR, output="sos"), fx)
    v, vsr = sf.read(voice_wav); g = math.gcd(int(vsr), SR); v = resample_poly(v.astype(np.float64), SR // g, int(vsr) // g)
    vo = np.zeros(n); vo[:min(n, len(v))] = v[:n]
    meter = pyln.Meter(SR, block_size=0.2)
    vo *= 10 ** ((-16.0 - meter.integrated_loudness(vo)) / 20)
    vr = np.sqrt(np.mean(vo[np.abs(vo) > 0.01] ** 2))
    duck = np.ones(n)                                          # slow duck under each line (no pumping)
    for l in L:
        a, b = l["start"], l["end"]
        duck = np.minimum(duck, 1 - 0.5 * np.clip((t - a + 0.12) / 0.12, 0, 1) * np.clip((b + 0.30 - t) / 0.30, 0, 1))
    bed = bed / (np.sqrt(np.mean(bed ** 2)) + 1e-9) * vr * 10 ** (getattr(EP, "BED_DB", -22.5) / 20) * duck
    fx = fx / (np.abs(fx).max() + 1e-9) * vr * 10 ** (-2.0 / 20) * 0.9
    fade = np.clip(t / 0.05, 0, 1) * np.clip((END - t) / 0.45, 0, 1)
    mix = vo + bed * fade + fx * fade
    mix *= 10 ** ((-14.0 - meter.integrated_loudness(mix)) / 20)
    sf.write(out_wav, mix.astype(np.float32), SR, subtype="FLOAT")
    _loudness_lock(out_wav)
    return [[round(a, 3), round(min(b, END), 3)] for a, b in acc]


def _lufs(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", r[r.rfind("Summary:"):]).group(1))


def _loudness_lock(wav, target=-14.0, ceiling=0.74):
    """Bring the mix to -14 LUFS (the gate's own EBU R128 meter) with a clean look-ahead limiter at -2.6 dBFS (true peak stays under -1 dBTP after AAC).
    The voice's peaks sit ~14 dB over its loudness, so one gain + limit lands low (the limiter eats ~1.5 LU);
    repeat gain -> limit until the measured loudness is within 0.2 LU. No waveshaping, no clipping."""
    tmp = wav[:-4] + ".lim.wav"
    for _ in range(5):
        lu = _lufs(wav)
        if abs(lu - target) <= 0.2: break
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", wav, "-af",
                        f"volume={target - lu:.2f}dB,alimiter=limit={ceiling}:attack=4:release=60:level=disabled",
                        "-c:a", "pcm_f32le", tmp], check=True)
        os.replace(tmp, wav)
    print(f"   mix loudness {_lufs(wav):.1f} LUFS", flush=True)


# ------------------------------------------------------------------ cli
def render(out):
    tmp = out[:-4] + ".mix.wav"
    acc = score(tmp, os.path.join(WORK, "vo", EP.ID + ".wav"))
    lines = out[:-4] + ".lines.json"
    json.dump({"lines": [[l["start"], l["end"]] for l in L], "accents": acc}, open(lines, "w"))
    n = int(END * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", tmp, "-c:v", "libx264", "-preset", "slow", "-crf", "17",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart",
                           "-shortest", out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame(i / FPS).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait(); os.remove(tmp)
    print("rendered", out, round(END, 2), "s")
    sys.path.insert(0, MICRO_TESTS)
    import micro_clean_audio as MCA
    MCA.gate(out, lines)


def sheet(out, times=None):
    times = times or list(np.linspace(0.0, END - 0.05, 10))
    ims = []
    for tt in times:
        a = frame(tt).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
        ims.append(Image.fromarray(a[..., :3]).resize((270, 480), Image.LANCZOS))
    cols = 5; rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * 270, rows * 480), (0, 0, 0))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sh.save(out); print("sheet", out, [round(x, 2) for x in times])


def main(ep):
    load(ep)
    cmd = sys.argv[1]
    if cmd == "voice": voice(); return
    load(ep)
    if cmd == "render": render(sys.argv[2])
    elif cmd == "frame": frame(float(sys.argv[2])).makeImageSnapshot().save(sys.argv[3], skia.kPNG)
    elif cmd == "sheet": sheet(sys.argv[2], [float(x) for x in sys.argv[3:]] or None)
