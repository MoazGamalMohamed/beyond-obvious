# -*- coding: utf-8 -*-
"""Physics of Danger DAILY SHORTS (9:16, ~35 s): the same engine as the long films (neon_j01.py: one shot per
narration line, cuts on word times, script timing until the voice package exists) drawn on a vertical canvas,
with the posable person from rig.py. Each short is one file in fisabil/cine/shorts/ that defines
shot(c, i, u, d, t) and calls run(...).

    python fisabil/cine/shorts/s13_cleaners.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4

Rules (NEON_METHOD.md section 12-13): every shot ACTS OUT its line; captions on top (y ~330) never over a face;
no vowel marks on screen; end on the subscribe card.
"""
import math, os, sys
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


def caption(c, u, d, s, t0=0.0, t1=None, color=WHITE, px=92, y=CAPY):
    cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)

def step(c, u, n):
    """Big step number under the caption (1, 2, 3 of the safe moves)."""
    tx(c, ar_num(n), W - 110, CAPY + 170, 190, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=220)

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
