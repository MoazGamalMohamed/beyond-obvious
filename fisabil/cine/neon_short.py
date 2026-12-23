# -*- coding: utf-8 -*-
"""Physics of Danger DAILY SHORTS (9:16, ~35 s): the same engine as the long films (neon_j01.py: one shot per
narration line, cuts on word times, script timing until the voice package exists) drawn on a vertical canvas,
with the posable person from rig.py. Each short is one file in fisabil/cine/shorts/ that defines
shot(c, i, u, d, t) and calls run(...).

    python fisabil/cine/shorts/s13_cleaners.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4

Rules (NEON_METHOD.md section 12-13): every shot ACTS OUT its line; captions on top (y ~330) never over a face;
no vowel marks on screen; end on the subscribe card.
"""
import json, math, os, sys
os.environ["NEON_VERTICAL"] = "1"                      # must be set before neon_film is imported
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)

import skia
import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, clamp, seg, smooth, eout, ein, back, lerp, col, ar_num,
                  xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky, SAND
from neon_j01 import arrow, ring, tx, wt, water, bubbles, splash
from rig import figure, point, LEG, EAR, MOUTH, THROAT, CHEST, forearm, palm

assert W == 1080 and H == 1920
CAPY = 330                                              # caption line (top third, clear of the action)
FL = 1500                                               # floor line of most sets
PS = 1.9                                                # an adult on that floor (~570 px tall)
BG = (10, 10, 14)

# Marks (X / check) always land on screen, under the caption and clear of the step number (Dec 23 audit:
# several shorts had a mark off the edge, over the caption, or under the step number).
_xmark0, _check0 = xmark, check
SAFE_TOP = 430                                          # below the caption block

def _safe(c, x, y, r):
    m = c.getTotalMatrix(); p = m.mapXY(x, y); sc = math.hypot(m.getScaleX(), m.getSkewY()) or 1.0
    R = r * sc + 12; X, Y = p.x(), p.y()
    X = min(max(X, R + 20), W - R - 20); Y = min(max(Y, SAFE_TOP + R), H - R - 20)
    sec = sorted(K.SECTION); i = _SHOT[0]
    if len(sec) > 1 and sec[1] <= i < len(K.T) - 1:                  # the safe-move shots carry a step number
        sx, sy = step_xy(i); bx = (sx - 105, sy - 105, sx + 105, sy + 105)
        if X + R > bx[0] and X - R < bx[2] and Y - R < bx[3] and Y + R > bx[1]:
            Y = bx[3] + R
    if abs(X - p.x()) < 0.5 and abs(Y - p.y()) < 0.5: return x, y
    inv = skia.Matrix()
    if not m.invert(inv): return x, y
    q = inv.mapXY(X, Y); return q.x(), q.y()

def xmark(c, x, y, r, k, a=1.0, w=16):
    if k <= 0: return
    x, y = _safe(c, x, y, r); _xmark0(c, x, y, r, k, a, w)

def check(c, x, y, r, k, a=1.0, w=12):
    if k <= 0: return
    x, y = _safe(c, x, y, r); _check0(c, x, y, r, k, a, w)


def caption(c, u, d, s, t0=0.0, t1=None, color=WHITE, px=92, y=CAPY):
    cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)

# Where the step number sits, per short and shot. Default = top right under the caption; step_place.py moves it to
# a clear corner when the drawing passes under the default spot (Dec 23 audit: the number sat over waves/props).
STEP_XY = (W - 110, CAPY + 170)
STEP_CANDS = [(W - 110, CAPY + 170), (110, CAPY + 170), (W - 110, CAPY + 400), (110, CAPY + 400),
              (W - 110, CAPY + 640), (110, CAPY + 640)]
_STEP_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shorts", "step_pos.json")
STEP_AT = json.load(open(_STEP_FILE)) if os.path.exists(_STEP_FILE) else {}
_SHOT = [0]

def step_xy(i=None):
    i = _SHOT[0] if i is None else i
    return tuple(STEP_AT.get(str(K.PRE), {}).get(str(i), STEP_XY))

def step(c, u, n):
    """Big step number under the caption (1, 2, 3 of the safe moves), in the clear corner chosen for this shot."""
    x, y = step_xy(); a = seg(u, 0, 0.12)
    sh = skia.GradientShader.MakeRadial((x, y), 170, [col(BG, 0.7 * a), col(BG, 0.55 * a), col(BG, 0)], [0.0, 0.45, 1.0])
    c.drawCircle(x, y, 170, skia.Paint(AntiAlias=True, Shader=sh))          # soft shade so no line runs through it
    tx(c, ar_num(n), x, y, 190, YEL, a, seg(u, 0, 0.3), maxw=220)

def feetw(x, t, k, y=FL, s=PS):
    if k <= 0: return (None, None)
    ph = t * 7.0
    return ((x + 22 * s * math.sin(ph) * k, y - 10 * s * max(0, math.cos(ph)) * k),
            (x - 22 * s * math.sin(ph) * k, y - 10 * s * max(0, -math.cos(ph)) * k))

def man(c, x, t, a=1.0, y=FL, s=PS, walk=0.0, **kw):
    """A standing/walking person whose feet are on the line y."""
    kw.setdefault("arm_len", 52)
    feet = kw.pop("feet", (None, None))
    if walk > 0: feet = feetw(x, t, walk, y, s)
    figure(c, (x, y - LEG * s), s, t, a, feet=feet, **kw)

def hip(x, y=FL, s=PS): return (x, y - LEG * s)
def rest(x, f=1, y=FL, s=PS): return point(hip(x, y, s), s, f, 0, 24, -8)
def at(x, f, lx, ly, y=FL, s=PS, lean=0.0): return point(hip(x, y, s), s, f, lean, lx, ly)
def mix(p, q, k): return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))

def dark(c): c.drawPaint(skia.Paint(Color=skia.Color(*BG)))

def floor(c, y=FL, a=1.0):
    """Floor line plus a dark floor in perspective below it, so the lower frame is never empty."""
    c.drawRect(skia.Rect.MakeLTRB(-600, y, W + 600, y + 1400), skia.Paint(Color=skia.Color(16, 17, 23, int(255 * a))))
    for k in range(1, 9):
        yy = y + 18 * k * k
        stroke(c, line((-600, yy), (W + 600, yy)), DIM, 2, 0.16 * a, glow=0, core=False)
    for k in range(-8, 9):
        stroke(c, line((CX + k * 90, y), (CX + k * 420, y + 1400)), DIM, 2, 0.12 * a, glow=0, core=False)
    stroke(c, line((-600, y), (W + 600, y)), DIM, 4, 0.8 * a, glow=0.3, core=False)

def hospital(c, x0=640, a=1.0):
    """Emergency entrance standing on the floor line, left edge at x0."""
    hd = skia.Path(); hd.addRect(skia.Rect.MakeLTRB(x0, FL - 560, x0 + 360, FL)); stroke(c, hd, WHITE, 7, a)
    dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(x0 + 100, FL - 330, x0 + 260, FL)); fill(c, dr, (22, 30, 26), a); stroke(c, dr, GREEN, 5, a, glow=0.8)
    cx = x0 + 180
    stroke(c, line((cx, FL - 530), (cx, FL - 430)), RED, 22, a, glow=1.0); stroke(c, line((cx - 50, FL - 480), (cx + 50, FL - 480)), RED, 22, a, glow=1.0)
    text(c, "طوارئ", cx, FL - 395, 56, WHITE, a, maxw=300)

def outro(c, u, d, i, t, teaser=None):
    """Last line: the subscribe card (and, when given, a one-line teaser for tomorrow)."""
    dark(c); sky(c, t, 0.6)
    K.endcard(c, u, i, 900, 1.0)
    if teaser: tx(c, teaser, CX, 1260, 60, DIM, seg(u, 1.2, 1.5), 1, maxw=W * 0.86)

# Each short gets its own key and motif so the daily feed never sounds the same (picked by mood=).
MOODS = {
    "tense":  dict(roots=[K.A1, K.F1, K.C2, K.E2 / 2], motif=[659.26, 587.33, 523.25, 493.88, 440.0, 0, 493.88, 0]),
    "urgent": dict(roots=[K.D2 / 2, K.D2 / 2, K.A1, K.C2], motif=[587.33, 0, 587.33, 698.46, 659.26, 0, 523.25, 587.33], motif_step=0.25),
    "dark":   dict(roots=[K.E2 / 2, K.C2, K.G1, K.D2 / 2], motif=[493.88, 0, 523.25, 493.88, 392.0, 0, 440.0, 0]),
    "drive":  dict(roots=[K.G1, K.G1, K.E2 / 2, K.D2 / 2], motif=[392.0, 466.16, 523.25, 0, 587.33, 523.25, 466.16, 0], motif_step=0.375),
    "water":  dict(roots=[K.F1, K.C2, K.A1, K.G1], motif=[523.25, 0, 698.46, 0, 659.26, 587.33, 0, 523.25]),
    "quake":  dict(roots=[K.C2, K.C2, K.G1, K.A1], motif=[523.25, 466.16, 392.0, 0, 349.23, 392.0, 0, 0]),
}

def when(i, f):
    """Clock time at fraction f of shot i (shots start CUT before their line)."""
    T = K.T; a = T[i] - K.CUT; b = (T[i + 1] - K.CUT) if i + 1 < len(T) else K.END
    return a + f * (b - a)

def cfg_default(mood="tense", sfx=(), story=True):
    """Score config. sfx = [(time, kind, amp), ...] on top of the cut whooshes (see neon_j01.sfx)."""
    T = K.T; n = len(T)
    c = dict(clock=(0, 2), quiet=(1e9, 1e9), bright=[(T[max(0, n - 4)], K.END)], open_hit=T[0] - K.CUT + 0.5,
             hits=(T[2],), chimes=tuple(T[k] for k in range(max(0, n - 4), n - 1)), risers=((T[0], T[2]),),
             cut_whoosh=0.05, sfx=list(sfx) + (story_sfx() if story else []))
    c.update(MOODS[mood]); return c

def story_sfx():
    """Sound that follows the story shape of every short (week 3 on): a heartbeat under the hook that speeds up,
    a low hit when the physics starts, a rise into the safe moves, a click on each numbered step."""
    sec = sorted(K.SECTION); n = len(K.T); out = []
    a, b = when(0, 0.05), when(sec[0], 0.0) - 0.3
    x, gap = a, 0.95
    while x < b: out.append((x, "heart", 0.05)); x += gap; gap = max(0.62, gap * 0.95)
    out.append((when(sec[0], 0.0) + 0.02, "boom", 0.07))
    if len(sec) > 1:
        out.append((when(sec[1], 0.0) - 0.5, "rise", 0.07))
        for j in range(sec[1], min(sec[1] + 3, n - 1)): out.append((when(j, 0.0) + 0.15, "click", 0.07))
    return out


# Picture polish shared by every short: a punch-in at each cut and slow dust in the light (depth).
_DUST = __import__("numpy").random.default_rng(7).random((40, 4))

def polish(shotfn):
    def f(c, i, u, d, t):
        z = (1.0 + 0.06 * (1 - eout(seg(u, 0.0, 0.35)))) * (1.0 + 0.025 * smooth(seg(u, 0.0, d)))   # punch-in, then a slow push
        dx = 7 * math.sin(t * 0.71 + 1.7 * i); dy = 6 * math.sin(t * 0.53 + 2.3 * i)                 # handheld drift
        rot = 0.35 * math.sin(t * 0.41 + i)
        c.save(); c.translate(CX + dx, H / 2 + dy); c.rotate(rot); c.scale(z, z); c.translate(-CX, -H / 2)
        _SHOT[0] = i
        shotfn(c, i, u, d, t); c.restore()
        # lens vignette: depth on every shot
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((CX, H * 0.52), 1250, [col(BG, 0), col(BG, 0), col((0, 0, 0), 0.45)], [0.0, 0.55, 1.0])))
        sec = sorted(K.SECTION); n = len(K.T)
        tint = None
        if i < sec[0]: tint, ta = RED, 0.16 + 0.08 * math.sin(t * 5.0)          # danger: a red pulse at the edges
        elif len(sec) > 1 and sec[1] <= i < n - 1: tint, ta = GREEN, 0.10        # the right move: a calm green rim
        if tint is not None:
            ta *= seg(u, 0.0, 0.3)
            c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((CX, H / 2), 1150, [col(tint, 0), col(tint, 0), col(tint, ta)], [0.0, 0.62, 1.0])))
        if i in K.SECTION and i < n - 1:                                       # chapter change: a short light flash
            fl = 0.30 * (1 - seg(u, 0.0, 0.18))
            if fl > 0: c.drawPaint(skia.Paint(Color=col(WHITE, fl)))
        for q in _DUST:
            x = (q[0] * W + 18 * t * (q[2] - 0.5) * 4) % W; y = (q[1] * H - 14 * t * (0.3 + q[3])) % H
            c.drawCircle(x, y, 1.5 + 2.5 * q[2], skia.Paint(AntiAlias=True, Color=col(WHITE, 0.10 + 0.10 * math.sin(t * 1.3 + q[0] * 9) ** 2)))
    return f

def run(argv, shot, script, pre, section, tag, cfg=cfg_default):
    K.cli(argv, polish(shot), cfg, pre, script, section, tag=tag)


# ------------------------------------------------------------------ "pulse" score (Dec 14, moaz: more captivating music)
# What keeps people watching (music research, Dec 14): full energy from the first frame (no slow intro), a short
# signature motif the ear recognises from the first second (series identity), a driving pulse under the voice,
# hits that land on the cuts, one drop to silence before the turn, and a lift to hope at the safe moves.
# Built from clean tones only (no noise, moaz hears hiss as noise). Tempo 100 BPM; E minor.
import numpy as _np
_E = dict(E2=82.41, F2=87.31, G2=98.0, A2=110.0, B2=123.47, C3=130.81, D3=146.83)
PULSE_CH = [                      # chords per chapter (2 beats each, looping): root (bass), pad tones (Hz)
    [("E2", (164.8, 196.0, 246.9)), ("E2", (164.8, 196.0, 246.9)), ("C3", (130.8, 164.8, 196.0)), ("B2", (123.5, 155.6, 185.0))],
    [("A2", (220.0, 261.6, 329.6)), ("E2", (164.8, 196.0, 246.9)), ("F2", (174.6, 220.0, 261.6)), ("B2", (123.5, 155.6, 185.0))],
    [("C3", (196.0, 261.6, 329.6)), ("G2", (196.0, 246.9, 293.7)), ("D3", (220.0, 293.7, 370.0)), ("E2", (196.0, 246.9, 329.6))],
    [("C3", (196.0, 261.6, 329.6)), ("D3", (220.0, 293.7, 370.0)), ("G2", (196.0, 246.9, 293.7)), ("G2", (196.0, 246.9, 293.7))],
]
THEME = [(659.26, 0.45), (783.99, 0.45), (739.99, 0.3), (493.88, 0.9)]     # the Physics of Danger signature

def _saw(m, t0, f, amp, dec, sr=K.SR, nh=9):
    i = int(t0 * sr)
    if i < 0 or i >= len(m): return
    k = _np.arange(min(len(m) - i, int(min(1.5, dec * 7) * sr))) / sr
    x = sum(_np.sin(2 * _np.pi * f * h * k) / h * _np.exp(-k * h / (dec * 6)) for h in range(1, nh + 1))
    m[i:i + len(k)] += amp * _np.exp(-k / dec) * _np.clip(k / 0.004, 0, 1) * x

def _bell(m, t0, f, amp, sr=K.SR):
    i = int(t0 * sr)
    if i < 0 or i >= len(m): return
    k = _np.arange(min(len(m) - i, int(2.5 * sr))) / sr
    m[i:i + len(k)] += amp * _np.clip(k / 0.003, 0, 1) * (_np.exp(-k / 0.9) * _np.sin(2 * _np.pi * f * k)
                       + 0.35 * _np.exp(-k / 0.35) * _np.sin(2 * _np.pi * f * 2.76 * k) + 0.2 * _np.exp(-k / 0.2) * _np.sin(2 * _np.pi * f * 5.4 * k))

def _drum(m, t0, amp, f0=95, f1=44, dec=0.28, sr=K.SR):
    i = int(t0 * sr)
    if i < 0 or i >= len(m): return
    k = _np.arange(min(len(m) - i, int(1.2 * sr))) / sr
    f = f1 + (f0 - f1) * _np.exp(-k / 0.04)
    m[i:i + len(k)] += amp * _np.exp(-k / dec) * _np.sin(2 * _np.pi * _np.cumsum(f) / sr)

def _braam(m, t0, f, amp, dur=1.8, sr=K.SR):
    i = int(t0 * sr)
    if i < 0 or i >= len(m): return
    k = _np.arange(min(len(m) - i, int(dur * sr))) / sr
    e = _np.clip(k / 0.06, 0, 1) * _np.exp(-k / (dur * 0.45))
    x = sum(_np.sin(2 * _np.pi * f * (1 + d) * h * k) / h ** 1.2 for d in (-0.006, 0, 0.006) for h in range(1, 12))
    m[i:i + len(k)] += amp * e * x / 3

def pulse_score(t):
    sr = K.SR; m = _np.zeros(len(t)); T = K.T; END = K.END
    beat = 0.6; s16 = beat / 4
    sec = [0.0] + [T[k] - K.CUT for k in sorted(K.SECTION) if k < len(T)] + [END]
    drop_at = sec[2] if len(sec) > 3 else None                 # silence, then the safe moves land
    def chap(x): return max(j for j in range(len(sec) - 1) if x >= sec[j] - 1e-6)
    pad = _np.zeros(len(t))
    for j in range(len(sec) - 1):                               # pads: one chord per 2 beats, cross-faded
        x = sec[j]; n = 0
        while x < sec[j + 1]:
            root, tones = PULSE_CH[min(j, 3)][n % 4]; x1 = min(x + 2 * beat, sec[j + 1])
            e = _np.clip((t - x) / 0.25, 0, 1) * _np.clip((x1 + 0.25 - t) / 0.25, 0, 1)
            sel = e > 0
            for f in tones: pad[sel] += e[sel] * K.N._tone(f, t[sel], nh=4, det=0.005)
            x = x1; n += 1
    if drop_at is not None: pad *= 1 - 0.75 * ((t >= drop_at - 1.2) & (t < drop_at))
    m += 0.55 * pad
    x = 0.0; n = 0                                              # driving 16th-note bass ostinato
    while x < END - 0.9:
        j = chap(x); root = _E[PULSE_CH[min(j, 3)][int((x - sec[j]) / (2 * beat)) % 4][0]]
        quiet = drop_at is not None and drop_at - 1.2 <= x < drop_at
        last = j == len(sec) - 2
        patt = (1, 1, 2, 1, 1, 2, 1.5, 1) if j < 2 else (1, 2, 1.5, 2, 1, 2, 1.5, 2)
        if not quiet and not last:
            _saw(m, x, root * patt[n % 8], 0.16 if n % 4 == 0 else 0.10, 0.09)
        if not quiet and n % 2 == 1 and j < len(sec) - 2:       # clean off-beat tick (no noise)
            K.N._pluck(m, x, 4200, 0.022 if j == 1 else 0.014, 0.012)
        if n % 4 == 0 and not quiet:                             # low drums: 1 and 3 in the hook, every beat in the physics
            b = int(round((x - sec[j]) / beat))
            if (j == 1) or (j in (0, 2) and b % 2 == 0): _drum(m, x, 0.55 if j == 1 else 0.42)
        x += s16; n += 1
    _braam(m, 0.0, 41.2, 0.55)                                  # frame 0: a low brass hit + the theme
    tt = 0.15
    for f, dlen in THEME: _bell(m, tt, f, 0.16); tt += dlen
    if len(sec) > 2:
        _braam(m, sec[1], 43.65, 0.5)                           # into the physics: lower, darker
        tt = sec[1] + 0.1
        for f, dlen in THEME: _bell(m, tt, f / 2, 0.14); tt += dlen
    if drop_at is not None:                                     # rise through the silence, hit on the safe moves
        sel = (t >= drop_at - 1.2) & (t < drop_at); u = (t[sel] - (drop_at - 1.2)) / 1.2
        m[sel] += 0.12 * u ** 2 * _np.sin(2 * _np.pi * _np.cumsum(220 * 2 ** (u * 2)) / sr)
        _drum(m, drop_at, 0.6, 120, 50, 0.4); _bell(m, drop_at, 987.77, 0.10)
    if len(sec) > 4:                                            # the end card: theme once more, resolved up
        tt = sec[-2] + 0.15
        for f, dlen in THEME[:3] + [(987.77, 1.2)]: _bell(m, tt, f, 0.15); tt += dlen
    for a in T[1:]:                                             # soft low hit on every cut
        _drum(m, a - K.CUT, 0.18, 80, 50, 0.18)
    return m

def cfg_pulse(sfx=(), story=True):
    """cfg_default with the pulse score; the heartbeat is dropped (the bass pulse carries the tension)."""
    c = cfg_default("tense", sfx=sfx, story=story)
    c["sfx"] = [e for e in c["sfx"] if e[1] not in ("heart", "boom", "rise")]
    c["music_fn"] = pulse_score; c["cut_whoosh"] = 0.03
    return c
