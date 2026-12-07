# -*- coding: utf-8 -*-
"""Idiom Zoo long-form LOOK-TEST: "Do Ostriches Really Bury Their Heads?" (~40 s, 1920x1080).

2.5D pipeline: Blender cel-shaded savanna rendered once as multiplane layers (savanna.py)
+ the real Kiki & Bruno rigs (render_kit/idiomzoo.py) + a new ostrich in the same style,
animated in cairo over a parallax camera. Voices: Kokoro (Kiki af_bella, Bruno am_fenrir).
Music: "Monkeys Spinning Monkeys" by Kevin MacLeod (incompetech.com), CC BY 4.0.
Facts: ostriches lay eggs in a scrape in the ground and turn them with their beaks several
times a day; from a distance the lowered head looks buried. They run at up to ~70 km/h.
"""
import os, sys, math, random, subprocess
import numpy as np, soundfile as sf, cairo
from scipy.signal import butter, lfilter

KIT = os.environ.get("IZ_RENDER_KIT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit"))
sys.path.insert(0, KIT)
import idiomzoo as IZ
from draw import INK, fill_stroke

HERE = os.path.dirname(os.path.abspath(__file__))
LAYERS = os.environ.get("IZ_LAYERS", os.path.join(HERE, "layers"))
MODELS = os.environ.get("IZ_MODELS", os.path.join(os.path.dirname(HERE), "models"))   # kokoro-v1.0.onnx + voices-v1.0.bin
MUSIC = os.environ.get("IZ_MUSIC", os.path.join(HERE, "Monkeys_Spinning_Monkeys.mp3"))   # incompetech.com, CC BY 4.0
OUT = os.environ.get("IZ_OUTFILE", os.path.join(HERE, "IdiomZoo_LookTest_Ostriches.mp4"))
W, H, FPS, SR = 1920, 1080, 30, 24000
GY = 905                       # ground line (screen y of the characters' feet at zoom 1)
VOICE = {"kiki": ("af_bella", 1.04), "bruno": ("am_fenrir", 1.0)}
rnd = random.Random(3)

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(p): p = clamp(p); return p * p * (3 - 2 * p)
def prog(t, a, b): return clamp((t - a) / max(b - a, 1e-6))
def back(p):
    p = clamp(p); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2

# ------------------------------------------------------------------ story beats
# (who, line, mood, pad_after, action)  action = what happens while/after the line
BEATS = [
    (None,    "",  None, 2.4, "intro"),
    ("bruno", "Kiki! Everybody knows ostriches bury their heads in the sand when they get scared!", "excited", 0.25, None),
    ("kiki",  "Do they, Bruno? Do they really?", "sly", 0.2, None),
    ("bruno", "Watch! I'll show you!", "excited", 0.0, None),
    (None,    "",  None, 2.0, "dig"),
    (None,    "",  None, 0.7, "dive"),
    ("bruno", "Mmph! See? Totally safe!", "happy", 0.3, "muffled"),
    (None,    "",  None, 2.6, "ostrich_in"),
    ("kiki",  "Bruno, there's an ostrich right behind you. And her head is not in the sand.", "wise", 0.15, None),
    (None,    "",  None, 0.9, "popout"),
    ("bruno", "Then why does everybody say it?!", "panic", 0.25, None),
    ("kiki",  "Ostriches lay their eggs in a hole in the ground. Every few hours, they lower their heads to turn them.", "happy", 0.6, "nest"),
    ("bruno", "Ohhh! So from far away, it looks like her head is in the sand!", "excited", 0.3, None),
    ("kiki",  "Exactly! And if an ostrich is in danger? It runs. Up to seventy kilometres an hour!", "happy", 0.1, None),
    (None,    "",  None, 1.6, "dash"),
    ("kiki",  "Myth... busted!", "happy", 1.2, "stamp"),
    (None,    "",  None, 2.4, "end"),
]

# ------------------------------------------------------------------ audio
def tts():
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))
    clips = []
    for who, line, mood, pad, act in BEATS:
        if not who:
            clips.append(None); continue
        v, sp = VOICE[who]
        a, sr = k.create(line, voice=v, speed=sp, lang="en-us")
        a = np.asarray(a, np.float32)
        if sr != SR:
            a = np.interp(np.linspace(0, len(a), int(len(a) * SR / sr), endpoint=False), np.arange(len(a)), a).astype(np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1800]
        if act == "muffled":
            b, aa = butter(4, 700 / (SR / 2)); a = lfilter(b, aa, a).astype(np.float32) * 1.6
        clips.append(a / (np.abs(a).max() + 1e-9) * 0.85)
    return clips

def timeline(clips):
    t, out = 0.0, []
    for (who, line, mood, pad, act), a in zip(BEATS, clips):
        dur = (len(a) / SR if a is not None else 0.0) + pad
        out.append(dict(who=who, line=line, mood=mood, act=act, t0=t, t1=t + dur,
                        talk1=t + (len(a) / SR if a is not None else 0.0), audio=a))
        t += dur
    return out, t

def envelope(a):
    hop = SR // FPS
    n = len(a) // hop + 1
    e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(a) else 0 for i in range(n)])
    return np.clip(e / (e.max() + 1e-9) * 1.4, 0, 1)

def synth_sfx(kind, dur):
    n = int(SR * dur); t = np.arange(n) / SR
    if kind == "scratch":
        x = np.random.default_rng(1).normal(0, 1, n) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 7 * t)))
        b, a = butter(2, [900 / (SR / 2), 5000 / (SR / 2)], "band"); return lfilter(b, a, x) * 0.25
    if kind == "pop":
        f = 900 * np.exp(-t * 18) + 300; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14) * 0.6
    if kind == "whoosh":
        x = np.random.default_rng(2).normal(0, 1, n); env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
        b, a = butter(2, [400 / (SR / 2), 3000 / (SR / 2)], "band"); return lfilter(b, a, x) * env * 0.5
    if kind == "stamp":
        return (np.sin(2 * np.pi * 70 * t) * np.exp(-t * 9) + np.random.default_rng(3).normal(0, 1, n) * np.exp(-t * 30) * 0.4) * 0.8
    if kind == "boing":
        f = 220 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4) * 0.4
    return np.zeros(n)

def mix(tl, total):
    n = int(SR * (total + 0.5)); voice = np.zeros(n, np.float32); fx = np.zeros(n, np.float32)
    for b in tl:
        if b["audio"] is not None:
            i = int(b["t0"] * SR); voice[i:i + len(b["audio"])] += b["audio"]
        cues = {"dig": [("scratch", 0.0, 1.9)], "dive": [("whoosh", 0.0, 0.5), ("pop", 0.45, 0.3)],
                "ostrich_in": [("boing", 1.9, 0.6)], "popout": [("pop", 0.1, 0.3)], "dash": [("whoosh", 0.0, 0.9)],
                "stamp": [("stamp", 0.0, 0.6)]}.get(b["act"], [])
        for kind, off, d in cues:
            s = synth_sfx(kind, d); i = int((b["t0"] + off) * SR); fx[i:i + len(s)] += s[:max(0, n - i)]
    # music bed, ducked under speech
    tmp = os.path.join(HERE, "_music.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MUSIC, "-t", str(total + 0.5), "-ac", "1", "-ar", str(SR), tmp], check=True)
    m, _ = sf.read(tmp, dtype="float32"); m = np.pad(m, (0, max(0, n - len(m))))[:n]
    env = np.convolve((np.abs(voice) > 0.02).astype(np.float32), np.ones(int(SR * 0.25)) / (SR * 0.25), "same")
    duck = 0.30 - 0.18 * np.clip(env * 3, 0, 1)
    fade = np.clip(np.minimum(np.arange(n) / (SR * 0.8), (n - np.arange(n)) / (SR * 1.5)), 0, 1)
    fx *= min(1.0, 0.6 * np.abs(voice).max() / (np.abs(fx).max() + 1e-9))     # SFX never out-shout the voices
    out = voice + fx + m * duck * fade
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    raw = os.path.join(HERE, "_mix_raw.wav"); sf.write(raw, out, SR)
    # two-pass EBU R128 loudness normalisation to the YouTube / social target (-14 LUFS, true peak -1.5 dBTP)
    import json as _json
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    mj = _json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = ("loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"
          % (mj["input_i"], mj["input_tp"], mj["input_lra"], mj["input_thresh"], mj["target_offset"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "48000", os.path.join(HERE, "_mix.wav")], check=True)

# ------------------------------------------------------------------ the set (2.5D camera)
_L = {}
def layer(n):
    if n not in _L:
        sf_ = cairo.ImageSurface.create_from_png(os.path.join(LAYERS, n + ".png"))
        if n == "front":    # keep only the big framing rock on the left; the right-hand bush would hide the nest
            cc = cairo.Context(sf_); cc.set_operator(cairo.OPERATOR_CLEAR); cc.rectangle(1900, 0, 4000, 2000); cc.fill()
        _L[n] = sf_
    return _L[n]
PARALLAX = {"sky": 0.08, "far": 0.25, "mid": 0.55, "ground": 1.0, "front": 1.45}

def cam_xform(c, camx, zoom, par):
    """Layer transform: 3840x1440 plate at scale 0.75 (2880 px wide, 480 px spare each side), panned by camx*par, zoomed about (W/2, GY)."""
    z = 1 + (zoom - 1) * (0.35 + 0.65 * min(par, 1.2))
    c.translate(W / 2, GY); c.scale(z, z); c.translate(-W / 2, -GY)
    c.translate(-camx * par, 0)
    c.translate(-(3840 * 0.75 - W) / 2, 0); c.scale(0.75, 0.75)

def char_xform(c, camx, zoom):
    c.translate(W / 2, GY); c.scale(zoom, zoom); c.translate(-W / 2, -GY); c.translate(-camx, 0)

def shadow(c, x, y, rx, ry, a=0.30):
    c.save(); c.translate(x, y); c.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, 0.45, 0.25, 0.08, a); g.add_color_stop_rgba(1, 0.45, 0.25, 0.08, 0)
    c.set_source(g); c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()

# ------------------------------------------------------------------ ostrich (new character, IZ style)
O_BODY = (0.55, 0.47, 0.42); O_WHITE = (0.98, 0.96, 0.92); O_SKIN = (0.96, 0.76, 0.66); O_BEAK = (0.98, 0.70, 0.45)

def _leg(c, hx, hy, ph, s, run):
    sw = (0.55 if run else 0.32) * math.sin(ph)
    kx, ky = hx + 70 * s * math.sin(sw) + 10 * s, hy + 170 * s
    ax, ay = kx - 30 * s + 60 * s * math.sin(sw), GY - 8 * s - max(0, 40 * s * math.sin(ph + 1.2)) * (1.6 if run else 1)
    c.set_line_cap(1); c.set_line_join(1)
    for col, lw in ((INK, 30 * s), (O_SKIN, 18 * s)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.move_to(hx, hy); c.line_to(kx, ky); c.line_to(ax, ay); c.stroke()
    c.save(); c.translate(ax + 22 * s, ay + 4 * s); c.scale(30 * s, 11 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    fill_stroke(c, O_SKIN, lw=5 * s)

def ostrich(c, x, s=1.0, t=0.0, walk=0.0, run=False, neck_down=0.0, look=(-1, 0), blink=False, flip=False):
    c.save(); c.translate(x, 0)
    if flip: c.translate(0, 0); c.scale(-1, 1)
    bob = (8 if run else 5) * s * abs(math.sin(walk))
    hy = GY - 420 * s - bob
    _leg(c, -28 * s, hy + 40 * s, walk + math.pi, s, run)
    # body + tail plume
    for i, (dx, dy, r) in enumerate(((-190, -40, 46), (-210, 0, 44), (-196, 36, 40))):
        c.arc(dx * s, hy + dy * s, r * s, 0, 2 * math.pi); fill_stroke(c, O_WHITE, lw=6 * s)
    c.save(); c.translate(0, hy); c.scale(175 * s, 112 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    fill_stroke(c, O_BODY, lw=7 * s)
    c.save(); c.translate(-30 * s, hy + 10 * s); c.scale(120 * s, 70 * s); c.arc(0, 0, 1, math.radians(200), math.radians(340)); c.restore()
    c.set_source_rgba(*O_WHITE, 0.9); c.set_line_width(10 * s); c.stroke()
    _leg(c, 28 * s, hy + 40 * s, walk, s, run)
    # neck: S-curve from shoulder to head; neck_down 0 = tall, 1 = head down at the ground in front
    sx, sy = 130 * s, hy - 50 * s
    up = (175 * s, GY - 860 * s); dn = (330 * s, GY - 30 * s)
    k = ease(neck_down)
    hx, hy2 = up[0] + (dn[0] - up[0]) * k, up[1] + (dn[1] - up[1]) * k
    c1 = (sx + 60 * s, sy - 160 * s * (1 - k) + 40 * s * k); c2 = (hx - 40 * s + 80 * s * k, hy2 + 140 * s * (1 - k) - 120 * s * k)
    c.set_line_cap(1)
    for col, lw in ((INK, 44 * s), (O_SKIN, 30 * s)):
        c.set_source_rgb(*col); c.set_line_width(lw)
        c.move_to(sx, sy); c.curve_to(*c1, *c2, hx, hy2); c.stroke()
    # head
    ang = math.radians(15 + 70 * k)
    c.save(); c.translate(hx, hy2); c.rotate(ang)
    c.save(); c.translate(34 * s, 6 * s); c.scale(40 * s, 12 * s); c.arc(0, 0, 1, -math.pi / 2, math.pi / 2); c.restore()
    c.close_path(); fill_stroke(c, O_BEAK, lw=5 * s)
    c.save(); c.scale(38 * s, 32 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fill_stroke(c, O_SKIN, lw=6 * s)
    er = 15 * s; ex, ey = 6 * s, -6 * s
    if blink:
        c.set_source_rgb(*INK); c.set_line_width(4 * s); c.move_to(ex - er, ey); c.line_to(ex + er, ey); c.stroke()
    else:
        c.save(); c.translate(ex, ey); c.scale(er, er * 1.1); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        fill_stroke(c, (1, 1, 1), lw=3.5 * s)
        c.arc(ex + look[0] * er * 0.4, ey + look[1] * er * 0.4, er * 0.48, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.set_line_width(3 * s); c.set_line_cap(1)
        for i in range(3):   # lashes
            a = math.radians(-120 + i * 30); c.move_to(ex + math.cos(a) * er, ey + math.sin(a) * er * 1.1)
            c.line_to(ex + math.cos(a) * (er + 9 * s), ey + math.sin(a) * (er * 1.1 + 9 * s)); c.stroke()
    c.restore(); c.restore()
    return (x + (hx if not flip else -hx), hy2)

# ------------------------------------------------------------------ props
def nest(c, x, s=1.0, eggs=True):
    c.save(); c.translate(x, GY - 6); c.scale(150 * s, 30 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.72, 0.50, 0.28, 1); c.fill()
    c.save(); c.translate(x, GY - 10); c.scale(118 * s, 20 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.45, 0.30, 0.16, 1); c.fill()
    if eggs:
        for i, dx in enumerate((-48, 0, 46)):
            c.save(); c.translate(x + dx * s, GY - 22 * s + (i % 2) * 6); c.scale(30 * s, 23 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            fill_stroke(c, (1.0, 0.97, 0.88), lw=4 * s)

def rim(c, x, s=1.0):
    """Front lip of the nest pit, drawn over the ostrich's head so it disappears 'into' the ground."""
    c.save(); c.translate(x, GY + 2); c.scale(150 * s, 26 * s); c.arc(0, 0, 1, 0, math.pi); c.restore()
    c.set_source_rgba(0.93, 0.70, 0.40, 1); c.fill()
    c.save(); c.translate(x, GY + 2); c.scale(150 * s, 26 * s); c.arc(0, 0, 1, 0.05, math.pi - 0.05); c.restore()
    c.set_source_rgba(*INK, 0.55); c.set_line_width(4); c.stroke()

def hole(c, x, r):
    if r <= 1: return
    c.save(); c.translate(x, GY); c.scale(r, r * 0.25); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.42, 0.27, 0.14, 1); c.fill()

def mound(c, x, r, front=True):
    if r <= 1: return
    c.save(); c.translate(x, GY + 4); c.scale(r * 1.15, r * 0.42); c.arc(0, 0, 1, math.pi if not front else 0, 2 * math.pi if not front else math.pi); c.restore()
    c.set_source_rgba(0.95, 0.73, 0.42, 1); c.fill_preserve(); c.set_source_rgba(*INK, 0.6); c.set_line_width(4); c.stroke()

class Sand:
    def __init__(self): self.p = []
    def emit(self, x, t, n=3, dirx=-1):
        for _ in range(n):
            self.p.append([x + rnd.uniform(-20, 20), GY - 10, dirx * rnd.uniform(200, 520), -rnd.uniform(380, 720), t, rnd.uniform(6, 13)])
    def draw(self, c, t):
        keep = []
        for x0, y0, vx, vy, t0, r in self.p:
            dt = t - t0
            if dt < 0 or dt > 1.6: continue
            x, y = x0 + vx * dt, y0 + vy * dt + 0.5 * 1500 * dt * dt
            if y > GY + 30: continue
            keep.append([x0, y0, vx, vy, t0, r])
            c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.90, 0.66, 0.36, 1); c.fill()
        self.p = keep

def speed_lines(c, x, y, a):
    c.set_line_cap(1)
    for i in range(7):
        yy = y - 300 + i * 70 + 10 * math.sin(i * 3)
        c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(7)
        c.move_to(x + 40, yy); c.line_to(x + 340 + 60 * (i % 3), yy); c.stroke()

# ------------------------------------------------------------------ captions + stamp
def caption(c, who, text, a):
    if not text or a <= 0: return
    c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    words = text.split(); lines, cur = [], ""
    for w_ in words:
        t2 = (cur + " " + w_).strip()
        if c.text_extents(t2).x_advance > 1300 and cur: lines.append(cur); cur = w_
        else: cur = t2
    lines.append(cur)
    y0 = H - 70 - (len(lines) - 1) * 56
    fillc = (0.80, 1.0, 0.95) if who == "kiki" else (1.0, 0.93, 0.78)
    for i, ln in enumerate(lines):
        ext = c.text_extents(ln); x = W / 2 - ext.x_advance / 2; y = y0 + i * 56
        c.move_to(x, y); c.text_path(ln)
        c.set_source_rgba(*INK, a); c.set_line_width(9); c.set_line_join(1); c.stroke_preserve()
        c.set_source_rgba(*fillc, a); c.fill()

def stamp(c, p, fade=1.0):
    if p <= 0 or fade <= 0: return
    k = 2.2 - 1.2 * back(prog(p, 0, 0.35)); a = clamp(p * 4) * fade
    RED = (0.86, 0.12, 0.16)
    c.save(); c.translate(W / 2, 300); c.rotate(math.radians(-8)); c.scale(k, k)
    bw, bh, r = 620, 250, 26
    c.new_sub_path()
    for (cx, cy, a0) in ((bw/2 - r, -bh/2 + r, -math.pi/2), (bw/2 - r, bh/2 - r, 0), (-bw/2 + r, bh/2 - r, math.pi/2), (-bw/2 + r, -bh/2 + r, math.pi)):
        c.arc(cx, cy, r, a0, a0 + math.pi / 2)
    c.close_path(); c.set_source_rgba(1, 0.97, 0.92, 0.92 * a); c.fill_preserve()
    c.set_source_rgba(*RED, a); c.set_line_width(14); c.stroke()
    c.select_font_face("Anton"); c.set_font_size(108)
    for txt, y in (("MYTH", -12), ("BUSTED!", 100)):
        ext = c.text_extents(txt); c.move_to(-ext.x_advance / 2, y); c.text_path(txt)
        c.set_source_rgba(*RED, a); c.fill()
    c.restore()

# ------------------------------------------------------------------ direction (who is where, when)
def find(tl, act=None, idx=None):
    return tl[idx] if idx is not None else next(b for b in tl if b["act"] == act)

def render(tl, total, env):
    B = {i: b for i, b in enumerate(tl)}
    T_dig, T_dive, T_ost, T_pop, T_nest, T_dash, T_stamp, T_end = (find(tl, a) for a in
        ("dig", "dive", "ostrich_in", "popout", "nest", "dash", "stamp", "end"))
    KX, BX, OX, NX = 640, 1040, 1340, 1760
    sand = Sand()
    n = int(total * FPS)
    stills = [float(x) for x in os.environ.get("IZ_STILLS", "").split(",") if x.strip()]
    keep = {int(x * FPS) for x in stills}
    ff = None if stills else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", os.path.join(HERE, "_mix.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                          stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    for f in range(n):
        t = f / FPS
        cur = next((b for b in tl if b["t0"] <= t < b["t1"]), tl[-1])
        def mouth(who):
            if cur["who"] != who or t > cur["talk1"]: return 0.0
            i = int((t - cur["t0"]) * FPS); e = env[id(cur["audio"])]
            return float(e[i]) if i < len(e) else 0.0
        # ---- camera: pan in from the right, punch-ins on reactions, pan to the nest, back for the stamp
        camx = 300 * (1 - ease(prog(t, 0, B[0]["t1"])))
        zoom = 1.0
        zoom += 0.10 * ease(prog(t, T_dive["t0"], T_dive["t1"])) * (1 - ease(prog(t, T_ost["t0"], T_ost["t0"] + 0.8)))
        zoom += 0.12 * ease(prog(t, T_pop["t0"], T_pop["t0"] + 0.25)) * (1 - ease(prog(t, T_pop["t1"] + 1.0, T_pop["t1"] + 1.6)))
        camx += 170 * ease(prog(t, T_nest["t0"], T_nest["t0"] + 1.4)) * (1 - ease(prog(t, T_dash["t0"] - 0.6, T_dash["t0"] + 0.3)))
        camx += 8 * math.sin(t * 0.7)          # handheld drift so held shots breathe
        # ---- background layers
        c.set_operator(cairo.OPERATOR_SOURCE); c.set_source_rgb(0, 0, 0); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        for nm in ("sky", "far", "mid", "ground"):
            c.save(); cam_xform(c, camx, zoom, PARALLAX[nm]); c.set_source_surface(layer(nm), 0, 0); c.paint(); c.restore()
        # ---- characters in world space
        c.save(); char_xform(c, camx, zoom)
        nest(c, NX)
        # Bruno: talk -> dig -> dive (head in sand) -> pop out -> watch -> spin at the dash
        dig_p = prog(t, T_dig["t0"], T_dig["t1"]); dive_p = prog(t, T_dive["t0"], T_dive["t1"])
        popped = t >= T_pop["t0"]
        hole_r = 95 * ease(dig_p)
        hole(c, BX, hole_r if not popped else hole_r)
        mound(c, BX + 170, 70 * ease(dig_p), front=False)
        if T_dig["t0"] <= t < T_dig["t1"] and f % 2 == 0:
            sand.emit(BX, t, n=3, dirx=1)
        sand.draw(c, t)
        # ostrich position / pose
        o_in = prog(t, T_ost["t0"], T_ost["t1"] - 0.4)
        ox = 2500 - (2500 - OX) * ease(o_in) if t < T_nest["t0"] else OX + (NX - 300 - OX) * ease(prog(t, T_nest["t0"], T_nest["t0"] + 1.6))
        walking = (T_ost["t0"] <= t < T_ost["t1"] - 0.4) or (T_nest["t0"] <= t < T_nest["t0"] + 1.6)
        neck = ease(prog(t, T_nest["t0"] + 1.9, T_nest["t0"] + 2.8)) * (1 - ease(prog(t, T_nest["t1"] + 1.2, T_nest["t1"] + 1.8)))
        dash = prog(t, T_dash["t0"], T_dash["t1"])
        if dash > 0:
            ox = ox + 3000 * dash ** 1.6
        show_ost = t >= T_ost["t0"] and ox < 3100
        if show_ost:
            shadow(c, ox, GY + 4, 170, 22)
            look_o = (-1, 0.6) if t < T_nest["t0"] else (1, 0.5)
            ostrich(c, ox, s=0.9, t=t, walk=(t * (16 if dash > 0 else 7)) if (walking or dash > 0) else 0.0, run=dash > 0,
                    neck_down=neck, look=look_o, blink=((t * 1.0) % 3.3) < 0.12, flip=t < T_nest["t0"])
            if dash > 0: speed_lines(c, ox - 640, GY - 360, clamp(1 - dash * 0.6))
        rim(c, NX)
        # Bruno
        if T_dive["t0"] <= t < T_pop["t0"]:
            # head-first in the sand: upside-down, clipped at the ground, legs kicking
            dp = ease(dive_p)
            c.save(); c.rectangle(-4000, -4000, 9000, 4000 + GY + 6); c.clip()
            # pivot = his feet; flip 180 deg so the head (local y -324..-140) ends below the sand, rump + kicking legs above
            c.translate(BX, GY - 130 * dp - 220 * math.sin(math.pi * dp)); c.rotate(math.pi * dp + 0.10 * math.sin(t * 14) * dp)
            # kicking hind legs (local +y points up once flipped), drawn first so the body overlaps their tops
            for sgn in (-1, 1):
                k = math.sin(t * 13 + (0 if sgn < 0 else math.pi)) * dp
                c.set_line_cap(1); c.move_to(sgn * 40, -30); c.line_to(sgn * (46 + 14 * k), 78 + 10 * k)
                c.set_source_rgb(*INK); c.set_line_width(42); c.stroke_preserve(); c.set_source_rgb(*IZ.TAN); c.set_line_width(30); c.stroke()
                c.save(); c.translate(sgn * (46 + 14 * k), 92 + 10 * k); c.scale(30, 17); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                fill_stroke(c, IZ.TAN_HI, lw=4)
            IZ.dog(c, 0, 0, s=1.0, t=t, mouth=0.0, mood="happy", look=(0, 0), pose="both_up")
            c.restore()
            mound(c, BX, 120, front=True)
        else:
            bx = BX
            if t < B[0]["t1"]:          # Bruno bounds in from the right in two hops (clears the nest, lands left of it)
                pin = prog(t, 0.2, B[0]["t1"] - 0.2); bx = BX + 950 * (1 - ease(pin))
            jump = 0
            if t < B[0]["t1"]: jump = -160 * abs(math.sin(math.pi * 2 * prog(t, 0.2, B[0]["t1"] - 0.2)))
            if popped:
                pp = prog(t, T_pop["t0"], T_pop["t0"] + 0.5); jump = -260 * math.sin(math.pi * pp) if pp < 1 else 0
            spin = 0.0
            if dash > 0:
                spin = 2 * math.pi * 2 * ease(prog(t, T_dash["t0"] + 0.15, T_dash["t1"]))
            mood_b = cur["mood"] if cur["who"] == "bruno" else ("panic" if popped and t < T_pop["t1"] + 0.6 else ("shock" if dash > 0 else "happy"))
            pose_b = "both_up" if (T_dig["t0"] <= t < T_dig["t1"]) and (f // 3) % 2 else ("rest" if not (T_dig["t0"] <= t < T_dig["t1"]) else "up")
            if cur["who"] == "bruno" and cur["mood"] == "excited": pose_b = "up" if (f // 12) % 2 else "both_up"
            look_b = (1, 0) if (show_ost and t >= T_pop["t0"] and dash == 0) else (-1, 0)
            sq = 1.0
            if popped and prog(t, T_pop["t0"], T_pop["t0"] + 0.5) < 1:
                pp = prog(t, T_pop["t0"], T_pop["t0"] + 0.5); sq = 1 + 0.15 * math.sin(math.pi * 2 * pp)
            shadow(c, bx, GY + 2, 120 * (1 - 0.3 * abs(jump) / 260), 18)
            c.save(); c.translate(bx, GY + jump); c.rotate(spin * 0.15 * math.sin(spin)); c.scale(1 / sq, sq)
            if T_dig["t0"] <= t < T_dig["t1"]: c.rotate(math.radians(18))
            IZ.dog(c, 0, 0, s=1.0, t=t, mouth=mouth("bruno"), mood=mood_b, look=look_b, pose=pose_b, flip=spin > 0 and math.sin(spin) < 0)
            if popped and t < T_nest["t1"]:     # sand stuck on his head
                c.save(); c.translate(-10, -322); c.scale(1.5, 0.75); c.arc(0, 0, 34, math.pi, 2 * math.pi); c.restore()
                fill_stroke(c, (0.93, 0.72, 0.42), lw=4)
                for gx, gy in ((-60, -300), (40, -296), (-30, -270), (70, -262)):
                    c.arc(gx, gy, 6, 0, 2 * math.pi); c.set_source_rgb(0.93, 0.72, 0.42); c.fill()
            c.restore()
        # Kiki (stays on the left, comments, points)
        kmood = cur["mood"] if cur["who"] == "kiki" else ("shock" if (T_dive["t0"] <= t < T_pop["t0"]) else "happy")
        kpose = "chin" if (cur["who"] == "kiki" and cur["mood"] in ("sly", "wise")) else ("point" if cur["who"] == "kiki" else "rest")
        if cur["act"] == "stamp": kpose = "both_up"
        shadow(c, KX, GY + 2, 105, 16)
        IZ.parrot(c, KX, GY, s=0.95, t=t, mouth=mouth("kiki"), mood=kmood, look=(1, 0), pose=kpose)
        c.restore()
        # ---- foreground layer, captions, stamp, title
        c.save(); cam_xform(c, camx, zoom, PARALLAX["front"]); c.set_source_surface(layer("front"), 0, 0); c.paint(); c.restore()
        if cur["who"]:
            caption(c, cur["who"], cur["line"], clamp((t - cur["t0"]) * 6) * clamp((cur["t1"] - t) * 6))
        stamp(c, prog(t, T_stamp["t0"], T_stamp["t0"] + 1.0), fade=1 - ease(prog(t, T_end["t0"] - 0.2, T_end["t0"] + 0.3)))
        if t < 2.0:
            a = clamp(t * 3) * clamp((2.0 - t) * 3)
            c.select_font_face("Anton"); c.set_font_size(96); txt = "IS IT TRUE?"
            ext = c.text_extents(txt); c.move_to(W / 2 - ext.x_advance / 2, 230); c.text_path(txt)
            c.set_source_rgba(*INK, a); c.set_line_width(14); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgba(1, 0.86, 0.3, a); c.fill()
        if t > T_end["t0"]:
            a = ease(prog(t, T_end["t0"], T_end["t0"] + 0.6))
            c.set_source_rgba(*INK, 0.55 * a); c.paint()
            c.select_font_face("Anton"); c.set_font_size(110); txt = "IDIOM ZOO"
            ext = c.text_extents(txt); c.move_to(W / 2 - ext.x_advance / 2, 360); c.text_path(txt)
            c.set_source_rgba(1, 1, 1, a); c.fill()
            c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
            txt = "Is it true? Animal sayings put to the test"; ext = c.text_extents(txt)
            c.move_to(W / 2 - ext.x_advance / 2, 440); c.set_source_rgba(1.0, 0.86, 0.3, a); c.show_text(txt)
        # open/close fades
        fa = max(1 - clamp(t / 0.5), clamp((t - (total - 0.8)) / 0.8))
        if fa > 0: c.set_source_rgba(0, 0, 0, fa); c.paint()
        surf.flush()
        if ff: ff.stdin.write(bytes(surf.get_data()))
        elif f in keep:
            os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
            surf.write_to_png(os.path.join(HERE, "stills", "f_%05.1f.png" % t))
        if ff is None and f > max(keep): break
    if ff: ff.stdin.close(); ff.wait()

def main():
    clips = tts()
    tl, total = timeline(clips)
    env = {id(b["audio"]): envelope(b["audio"]) for b in tl if b["audio"] is not None}
    mix(tl, total)
    print("duration %.1f s" % total, flush=True)
    for b in tl: print("%-12s %5.1f-%5.1f %s" % (b.get("act"), b["t0"], b["t1"], (b.get("line") or "")[:50]))
    render(tl, total, env)
    print("DONE", OUT)

if __name__ == "__main__":
    main()
