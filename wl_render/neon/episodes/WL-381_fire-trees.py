# -*- coding: utf-8 -*-
"""WL-381 "Why Do the Biggest Trees on Earth Need Fire?" -- Apr 18 2027, A slot. Neon kit episode.

Spine: hook (giant sequoias can keep cones sealed for up to ~20 years, waiting for fire) -> fire's heat dries the
cones open -> seeds rain onto ground the fire just cleared, into sunlight (a big tree holds about 2 million seeds)
-> the parents survive with bark up to ~60 cm thick that barely burns -> when people stopped every fire for most of
a century, almost no young sequoias grew; now rangers set small, careful fires on purpose.
New for this episode: a cone macro where the scales peel open with the heat shimmer, and a bark-thickness ruler
against Watt's arm.
Slate facts kept (cones open in fire heat; fire clears the ground; bark up to ~60 cm).
"""
SPEC = {
    "id": "WL-381", "slug": "fire-trees",
    "title": "Why Do the Biggest Trees on Earth Need Fire? 🌲",
    "lines": ["The biggest trees on Earth can keep their cones sealed for up to twenty years, waiting for a fire.",
              "Giant sequoia cones stay green and shut, until the heat of a fire dries them open.",
              "Then seeds rain down onto ground the fire has just cleared, into full sunlight. One big tree holds about two million.",
              "The adult trees survive the flames, thanks to bark up to sixty centimeters thick, that barely burns.",
              "When people stopped every fire for most of a century, almost no new sequoias grew. So now, rangers set small, careful fires on purpose.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32],
    "speed": 1.10,
    "say": {5: "Follow for uh new what if, every day."},
    "sources": ["Giant sequoia cones can stay green and closed on the tree for up to ~20 years; fire heat dries them and releases seeds (US National Park Service, Sequoia & Kings Canyon)",
                "A mature sequoia may carry ~11,000 cones with ~200 seeds each -> ~2 million seeds (NPS)",
                "Seedlings need bare mineral soil and sunlight, which low-intensity fire provides (NPS; Harvey et al. 1980)",
                "Bark up to ~2 ft (~60 cm) thick, rich in tannins, fire-resistant (NPS)",
                "Fire exclusion through much of the 20th century -> little regeneration; prescribed burning in Sequoia NP since 1968 (NPS)"],
    "next_tease": "WHAT IF YOU SAW THE CRASH THAT MADE THE MOON?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SEALED = CW("sealed", S[0], S[0] + 2.4)
T_20 = CW("20", S[0], S[0] + 3.4)
T_FIRE0 = CW("fire", S[0] + 3.0, S[0] + 4.6)
T_GREEN = CW("green", S[1], S[1] + 1.4)
T_HEAT = CW("heat", S[1], S[1] + 2.6)
T_OPEN = CW("open", S[1], S[1] + 3.8)
T_RAIN = CW("rain", S[2], S[2] + 0.8)
T_CLEAR = CW("cleared", S[2], S[2] + 2.2)
T_SUN = CW("sunlight", S[2], S[2] + 3.2)
T_2M = CW("million", S[2] + 3.0, S[2] + 5.6)
T_SURV = CW("survive", S[3], S[3] + 0.8)
T_BARK = CW("bark", S[3], S[3] + 2.0)
T_60 = CW("60", S[3], S[3] + 3.0)
T_STOP = CW("stopped", S[4], S[4] + 0.6)
T_NOYOUNG = CW("new", S[4], S[4] + 3.0)
T_RANGER = CW("rangers", S[4], S[4] + 4.6)
T_PURP = CW("purpose", S[4], S[4] + 6.6)

BARKC = (200, 110, 70)
LEAFC = (90, 200, 120)
FLAME = (255, 140, 40)
CONEG = (120, 190, 90)
CONEB = (170, 110, 60)


def sequoia(c, x, y, h, t, a=1.0):
    """giant sequoia silhouette: massive flared trunk, branches only high up, rounded irregular crown"""
    w0 = h * 0.11
    p = skia.Path(); p.moveTo(x - w0 * 1.3, y)
    p.cubicTo(x - w0 * 0.75, y - h * 0.05, x - w0 * 0.55, y - h * 0.4, x - w0 * 0.3, y - h * 0.82)
    p.lineTo(x + w0 * 0.3, y - h * 0.82)
    p.cubicTo(x + w0 * 0.55, y - h * 0.4, x + w0 * 0.75, y - h * 0.05, x + w0 * 1.3, y); p.close()
    fill(c, p, BARKC, 0.45 * a); stroke(c, p, BARKC, 5, a, 0.6)
    for i in range(5):
        stroke(c, line((x - w0 * 0.4 + i * w0 * 0.2, y - 10), (x - w0 * 0.25 + i * w0 * 0.12, y - h * 0.6)), (150, 80, 50), 3, 0.5 * a, 0.2)
    for (dx, dy, r) in ((0, 0.84, 0.13), (-0.09, 0.72, 0.11), (0.09, 0.70, 0.11), (-0.05, 0.58, 0.10), (0.07, 0.56, 0.09), (0, 0.97, 0.08)):
        cx, cy = x + dx * h, y - dy * h
        cr = r * h * (1 + 0.02 * math.sin(t * 1.5 + dx * 30))
        fill(c, circle(cx, cy, cr), LEAFC, 0.35 * a); stroke(c, circle(cx, cy, cr), LEAFC, 4, a, 0.6)


def cone(c, x, y, s, k, t, a=1.0):
    """sequoia cone: egg-shaped, diamond scales; k 0 = sealed green, 1 = dried brown and opened"""
    c.save(); c.translate(x, y); c.scale(s, s)
    cc = tuple(int(lerp(CONEG[i], CONEB[i], k)) for i in range(3))
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-70, -100, 70, 100))
    fill(c, body, cc, (0.4 - 0.25 * k) * a); stroke(c, body, cc, 4 / s, a, 0.7)
    for row in range(-3, 4):
        for col_i in range(-2, 3):
            sx, sy = col_i * 30 + (row % 2) * 15 - 7, row * 26
            if (sx / 52.0) ** 2 + (sy / 82.0) ** 2 > 1: continue
            op = 8 * k
            sc_ = poly((sx, sy - 13 - op), (sx + 14 + op, sy), (sx, sy + 13 + op), (sx - 14 - op, sy))
            fill(c, sc_, cc, 0.5 * a); stroke(c, sc_, (240, 220, 160) if k > 0.5 else (200, 240, 170), 2.5 / s, a, 0.5)
    stroke(c, line((0, -100), (0, -150)), CONEB, 6 / s, a, 0.3)
    c.restore()


def flames(c, x0, x1, y, t, a=1.0, hgt=80):
    n = int((x1 - x0) / 40)
    for i in range(n):
        x = x0 + i * 40 + 20
        h = hgt * (0.6 + 0.4 * abs(math.sin(t * 7 + i * 1.7)))
        p = skia.Path(); p.moveTo(x - 20, y); p.quadTo(x - 18, y - h * 0.6, x + 3 * math.sin(t * 9 + i), y - h)
        p.quadTo(x + 18, y - h * 0.6, x + 20, y); p.close()
        fill(c, p, FLAME, 0.4 * a); stroke(c, p, FLAME, 3, a, 0.9)


def sc_hook(c, t):
    stage(c, t)
    sequoia(c, W / 2, G, 820, t)
    watt(c, W / 2 + 230, G, 0.4, t, look=-0.4)
    text(c, "UP TO 20 YEARS", W / 2, 1460, 96, FLAME, 1.0 if t < 0.3 else 0.8 + 0.2 * seg(t, T_20 - 0.1, T_20 + 0.2))
    text(c, "CONES SEALED, WAITING FOR FIRE", W / 2, 1560, 44, WHITE, 1.0, wt_="ExtraBold")
    cap(c, "TREES THAT WAIT FOR FIRE", t, -0.4, S[1] - 0.08, 330, 74, WHITE)


def sc_cone(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_HEAT, T_OPEN + 0.5))
    # heat shimmer lines rising
    for i in range(6):
        ph = (t * 0.7 + i / 6) % 1.0
        x = 200 + i * 140
        p = skia.Path()
        for j in range(12):
            yy = 1500 - ph * 700 - j * 12
            (p.moveTo if j == 0 else p.lineTo)(x + 10 * math.sin(j * 0.9 + t * 6), yy)
        stroke(c, p, FLAME, 3, seg(t, T_HEAT - 0.3, T_HEAT) * (1 - ph) * 0.7, 0.6)
    flames(c, 60, W - 60, 1560, t, seg(t, T_HEAT - 0.4, T_HEAT), 120)
    cone(c, W / 2, 900, 2.6, k, t)
    text(c, "SEALED", W / 2, 1300, 60, CONEG, 1 - k)
    text(c, "OPEN", W / 2, 1300, 60, (240, 200, 140), k)
    cap(c, "HEAT OPENS THE CONES", t, S[1], S[2] - 0.08, 330, 82, WHITE)


def sc_seeds(c, t):
    stage(c, t)
    # burned clean ground, sunbeams, seeds fluttering down
    sb = seg(t, T_SUN - 0.4, T_SUN)
    for i in range(4):
        x = 200 + i * 230
        fill(c, poly((x - 30, 420), (x + 30, 420), (x + 120, G), (x + 20, G)), (255, 230, 150), 0.08 * sb)
    stroke(c, line((0, G), (W, G)), (110, 90, 80), 8, 1.0, 0.3)
    rs = np.random.RandomState(4)
    for i in range(60):
        x0 = rs.uniform(60, W - 60); sp = rs.uniform(0.25, 0.5); ph0 = rs.rand()
        ph = ((t - S[2]) * sp + ph0) % 1.0
        x = x0 + 40 * math.sin(t * 2 + i); y = 440 + ph * (G - 460)
        ang = t * 4 + i
        sd = skia.Path(); sd.addOval(skia.Rect.MakeLTRB(-10, -5, 10, 5))
        c.save(); c.translate(x, y); c.rotate(math.degrees(ang)); fill(c, sd, (230, 190, 120), seg(t, T_RAIN - 0.3, T_RAIN) * 0.9); c.restore()
    # seedlings pop up once the ground is clear
    ksd = seg(t, T_SUN - 0.2, T_2M)
    for i in range(7):
        x = 120 + i * 140
        hh = 60 * clamp(ksd * 7 - i)
        if hh > 0:
            stroke(c, line((x, G), (x, G - hh)), LEAFC, 5, 1.0, 0.6)
            for d in (-1, 1):
                stroke(c, line((x, G - hh), (x + d * 16, G - hh - 12)), LEAFC, 4, 1.0, 0.6)
    if t >= T_CLEAR - 0.1:
        text(c, "BARE SOIL + FULL SUN", W / 2, 1460, 60, (255, 230, 150), seg(t, T_CLEAR - 0.1, T_CLEAR + 0.2))
    if t >= T_2M - 0.1:
        text(c, "≈ 2,000,000 SEEDS PER TREE", W / 2, 1570, 50, WHITE, seg(t, T_2M - 0.1, T_2M + 0.2), wt_="ExtraBold")
    cap(c, "SEEDS RAIN DOWN", t, S[2], S[3] - 0.08, 330, 92, WHITE)


def sc_bark(c, t):
    stage(c, t)
    # trunk cross-section (quarter wedge) with a 60 cm bark band, Watt beside it for scale (1 m = 420 px)
    pxm = 420
    cx, cy = 140, G
    R = 3.6 * pxm  # well beyond frame: we see only the outer edge
    k = seg(t, S[3] + 0.1, T_BARK + 0.2)
    outer = skia.Path(); outer.addCircle(cx - R + 820, cy, R)
    inner = skia.Path(); inner.addCircle(cx - R + 820, cy, R - 0.6 * pxm)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 500, W, G))
    fill(c, outer, BARKC, 0.55 * k); fill(c, inner, (240, 200, 140), 0.35)
    for i in range(6):
        rr = R - 0.6 * pxm - 40 - i * 60
        stroke(c, circle(cx - R + 820, cy, rr), (200, 160, 110), 3, 0.5, 0.2)
    stroke(c, outer, BARKC, 6, 1.0, 0.6)
    c.restore()
    flames(c, 830, 1060, G, t, 1.0, 110)
    # ruler across the bark at its widest (at y = G - 40)
    xa, xb = 820 - 0.6 * pxm, 820
    if t >= T_60 - 0.2:
        dim_arrow(c, xa, xb, 760, "60 cm", GOLD, seg(t, T_60 - 0.2, T_60 + 0.3), px=64)
    watt(c, 300, G, 0.85, t, look=0.5)
    if t >= T_BARK - 0.1:
        text(c, "FIRE-RESISTANT BARK", W / 2, 1460, 66, BARKC, seg(t, T_BARK - 0.1, T_BARK + 0.2))
    if t >= T_60 + 0.6:
        text(c, "NO RESIN, LOTS OF TANNIN", W / 2, 1560, 44, WHITE, seg(t, T_60 + 0.6, T_60 + 0.9), wt_="ExtraBold")
    cap(c, "BARK UP TO 60 cm THICK", t, S[3], S[4] - 0.08, 330, 78, WHITE)


def sc_rangers(c, t):
    stage(c, t)
    sequoia(c, 300, G, 820, t)
    # part 1: no fire -> crowded shade, no young sequoias (red X); part 2: a low ranger burn line
    if t < T_RANGER - 0.1:
        rs = np.random.RandomState(8)
        for i in range(9):
            x = 520 + i * 60; hh = rs.uniform(160, 260)
            stroke(c, line((x, G), (x, G - hh)), (90, 140, 100), 6, 0.8, 0.3)
            fill(c, poly((x, G - hh - 60), (x - 40, G - hh + 30), (x + 40, G - hh + 30)), (60, 110, 80), 0.6)
        if t >= T_NOYOUNG - 0.2:
            a = seg(t, T_NOYOUNG - 0.2, T_NOYOUNG + 0.1)
            text(c, "NO FIRE = NO NEW GIANTS", W / 2, 1460, 60, RED, a)
        text(c, "1900s: EVERY FIRE STOPPED", W / 2, 1560, 46, DIM, seg(t, T_STOP - 0.1, T_STOP + 0.2), wt_="ExtraBold")
    else:
        a = seg(t, T_RANGER - 0.1, T_RANGER + 0.2)
        flames(c, 500, 1040, G, t, a, 70)
        watt(c, 860, G - 4, 0.8, t, look=-0.4, a=a)
        text(c, "SMALL, CAREFUL FIRES", W / 2, 1460, 66, FLAME, a)
        if t >= T_PURP - 0.1:
            text(c, "SET ON PURPOSE", W / 2, 1560, 56, WHITE, seg(t, T_PURP - 0.1, T_PURP + 0.2))
    cap(c, "FIRE, ON PURPOSE", t, S[4], S[5] - 0.02, 330, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_cone), (S[2] - 0.04, sc_seeds), (S[3] - 0.04, sc_bark),
          (S[4] - 0.04, sc_rangers)]


def cues():
    return sorted([(0.02, "open"), (T_20, "ding"), (S[1] - 0.04, "cut"), (T_OPEN, "land"), (S[2] - 0.04, "cut"),
                   (T_2M, "ding2"), (S[3] - 0.04, "cut"), (T_60, "land"), (S[4] - 0.04, "cut"), (T_NOYOUNG, "no"),
                   (T_RANGER, "cut"), (T_PURP, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "G"), (S[1], S[2], "Am"), (S[2], S[3], "C"), (S[3], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_OPEN - 0.8, T_OPEN + 0.1), hush=(T_PURP - 0.1, T_PURP + 0.5),
    sheet=[0.0, T_20 + 0.6, T_HEAT + 0.4, T_OPEN + 0.6, T_SUN + 0.5, T_2M + 0.6, T_60 + 0.8, T_NOYOUNG + 0.4, T_RANGER + 0.6, T_PURP + 0.6])
