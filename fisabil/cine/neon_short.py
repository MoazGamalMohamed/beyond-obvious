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
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, water, bubbles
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

def outro(c, u, d, i, t, teaser=None):
    """Last line: the subscribe card (and, when given, a one-line teaser for tomorrow)."""
    dark(c); sky(c, t, 0.6)
    K.endcard(c, u, i, 900, 1.0)
    if teaser: tx(c, teaser, CX, 1260, 60, DIM, seg(u, 1.2, 1.5), 1, maxw=W * 0.86)

def cfg_default():
    T = K.T; n = len(T)
    return dict(roots=[K.A1, K.F1, K.C2, K.E2 / 2], clock=(0, 2), quiet=(1e9, 1e9),
                bright=[(T[max(0, n - 4)], K.END)], open_hit=T[0] - K.CUT + 0.5,
                hits=(T[2],), chimes=tuple(T[k] for k in range(max(0, n - 4), n - 1)), risers=((T[0], T[2]),))

def run(argv, shot, script, pre, section, tag, cfg=cfg_default):
    K.cli(argv, shot, cfg, pre, script, section, tag=tag)
