# -*- coding: utf-8 -*-
"""WL-338 "What If You Shrank to the Size of a Virus?" -- Mar 27 2027, B slot. Neon kit episode.

Spine: hook (shrink to virus size and one grain of sand becomes a mountain) -> fact (a virus is ~1e-4 mm)
-> sand grain vs Everest to scale -> red blood cell vs a football field -> a hair as a 1 km trunk -> value
(for a virus, dust is a landscape). Scale factor 1.7 m / 100 nm ~ 1.7e7. Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-338", "slug": "virus-size",
    "title": "What If You Shrank to the Size of a Virus?",
    "lines": ['Shrink to the size of a virus, and one grain of sand becomes a mountain.', 'A virus is about a ten-thousandth of a millimeter across.', 'At that size, a single grain of sand towers nearly as high as Everest.', 'A red blood cell becomes a disc wider than a football field.', 'And one human hair is a trunk over a kilometer thick.', 'For a virus, a speck of dust is a whole landscape.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Typical virus ~100 nm = 1e-4 mm (influenza ~80-120 nm)', 'Human 1.7 m -> 100 nm: scale factor ~1.7e7', 'Sand grain 0.5 mm x 1.7e7 ~ 8.5 km (Everest 8.85 km)', 'Red blood cell 7.5 um x 1.7e7 ~ 130 m (football pitch ~105 m)', 'Human hair ~70 um x 1.7e7 ~ 1.2 km'],
    "next_tease": "WHY DOES THE GROUND UNDER YOU RISE TWICE A DAY?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SAND = CW("sand", S[0], S[0] + 2.6)
T_MOUNT = CW("mountain", S[0], S[0] + 3.6)
T_THOU = CW("millimeter", S[1], S[1] + 2.6)
T_EVER = CW("Everest", S[2], S[2] + 3.8)
T_CELL = CW("cell", S[3], S[3] + 1.0)
T_FIELD = CW("football", S[3], S[3] + 2.5)
T_HAIR = CW("hair", S[4], S[4] + 1.0)
T_KM = CW("kilometer", S[4], S[4] + 2.2)
T_DUST = CW("dust", S[5], S[5] + 1.6)

SAND = (236, 196, 120)
RBC = (232, 70, 80)
VIR = (120, 255, 170)
HAIRC = (200, 160, 110)


def blob(x, y, r, seed=3, n=14, rough=0.18, sy=1.0):
    """smooth irregular rock/grain outline"""
    rs = np.random.RandomState(seed)
    rr = [r * (1 + rough * (rs.rand() * 2 - 1)) for _ in range(n)]
    pts = [(x + math.cos(2 * math.pi * i / n) * rr[i], y + math.sin(2 * math.pi * i / n) * rr[i] * sy) for i in range(n)]
    p = skia.Path()
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    p.moveTo(*mids[-1])
    for i in range(n):
        p.quadTo(pts[i][0], pts[i][1], mids[i][0], mids[i][1])
    p.close()
    return p


def grain(c, x, y, r, a=1.0, seed=3):
    p = blob(x, y, r, seed, 16, 0.16, 0.82)
    fill(c, p, SAND, 0.30 * a); stroke(c, p, SAND, max(3, r * 0.025), a, 0.8)
    rs = np.random.RandomState(seed + 9)          # facets/speckles
    for i in range(int(8 + r / 40)):
        ang = rs.rand() * 6.28; d = rs.rand() * r * 0.7
        c.drawCircle(x + math.cos(ang) * d, y + math.sin(ang) * d * 0.8, max(2, r * 0.03),
                     skia.Paint(AntiAlias=True, Color=col(SAND, 0.45 * a)))


def virus(c, x, y, r, t, a=1.0):
    """spherical virion with spike proteins"""
    for i in range(16):
        ang = 2 * math.pi * i / 16 + t * 0.3
        x0, y0 = x + math.cos(ang) * r, y + math.sin(ang) * r
        x1, y1 = x + math.cos(ang) * r * 1.32, y + math.sin(ang) * r * 1.32
        stroke(c, line((x0, y0), (x1, y1)), VIR, max(2, r * 0.07), a, 0.6)
        c.drawCircle(x1, y1, r * 0.1, skia.Paint(AntiAlias=True, Color=col(VIR, a)))
    fill(c, circle(x, y, r), VIR, 0.22 * a); stroke(c, circle(x, y, r), VIR, max(3, r * 0.06), a, 0.9)
    for i in range(5):
        ang = i * 1.3 + 0.4
        c.drawCircle(x + math.cos(ang) * r * 0.45, y + math.sin(ang) * r * 0.45, r * 0.09,
                     skia.Paint(AntiAlias=True, Color=col(VIR, 0.5 * a)))


def tiny(c, x, y, s, t, a=1.0):
    N.character(c, x, y, s, t, a)


def everest(c, base_y, x0, x1, h, a=1.0):
    pts = [(x0, base_y), (x0 + (x1 - x0) * 0.18, base_y - h * 0.38), (x0 + (x1 - x0) * 0.28, base_y - h * 0.32),
           (x0 + (x1 - x0) * 0.44, base_y - h * 0.78), (x0 + (x1 - x0) * 0.52, base_y - h * 0.70),
           (x0 + (x1 - x0) * 0.62, base_y - h), (x0 + (x1 - x0) * 0.74, base_y - h * 0.66),
           (x0 + (x1 - x0) * 0.84, base_y - h * 0.72), (x1, base_y)]
    p = poly(*pts, close=False)
    stroke(c, p, WHITE, 5, a, 0.6)
    snow = poly(pts[5], (pts[5][0] - 34, pts[5][1] + 70), (pts[5][0] + 30, pts[5][1] + 60))
    fill(c, snow, WHITE, 0.6 * a)


def rbc(c, x, y, rx, a=1.0):
    """red blood cell: biconcave disc seen at a tilt"""
    ry = rx * 0.42
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
    fill(c, o, RBC, 0.55 * a); stroke(c, o, (255, 120, 120), max(3, rx * 0.03), a, 0.8)
    i_ = skia.Path(); i_.addOval(skia.Rect.MakeLTRB(x - rx * 0.5, y - ry * 0.42, x + rx * 0.5, y + ry * 0.42))
    fill(c, i_, (120, 20, 35), 0.65 * a)


def field(c, x, y, w, a=1.0):
    h = w * 0.36
    r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    fill(c, r, (40, 150, 80), 0.45 * a); stroke(c, r, WHITE, 3, a, 0.4)
    stroke(c, line((x, y - h / 2), (x, y + h / 2)), WHITE, 3, a, 0.3)
    stroke(c, circle(x, y, h * 0.2), WHITE, 3, a, 0.3)
    for sx in (-1, 1):
        bx = poly((x + sx * w / 2, y - h * 0.3), (x + sx * (w / 2 - w * 0.14), y - h * 0.3),
                  (x + sx * (w / 2 - w * 0.14), y + h * 0.3), (x + sx * w / 2, y + h * 0.3), close=False)
        stroke(c, bx, WHITE, 3, a, 0.3)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    k = eout(seg(t, 0.4, T_MOUNT + 0.2))
    r = lerp(40, 330, k)
    grain(c, W / 2 + 60, G - r * 0.8, r, seg(t, 0.1, 0.4))
    s = lerp(1.1, 0.22, k)
    tiny(c, 220, G, s, t, 1.0)
    if t >= T_MOUNT:
        text(c, "ONE GRAIN OF SAND", W / 2 + 60, G - r * 1.75 - 40, 46, SAND, seg(t, T_MOUNT, T_MOUNT + 0.4))
    cap(c, "SHRINK TO VIRUS SIZE", t, 0.1, S[1] - 0.08, 330, 72, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    virus(c, W / 2, 900, 170 * back(seg(t, S[1], S[1] + 0.4)), t, seg(t, S[1], S[1] + 0.2))
    if t >= T_THOU - 0.4:
        a = seg(t, T_THOU - 0.4, T_THOU)
        text(c, "~100 nm", W / 2, 1230, 92, VIR, a)
        text(c, "= 10⁻⁴ mm", W / 2, 1340, 64, WHITE, seg(t, T_THOU, T_THOU + 0.4))
    cap(c, "A VIRUS IS TINY", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def sc_sand(c, t):
    stage(c, t, ground=True)
    a = seg(t, S[2], S[2] + 0.3)
    hg = 600
    grain(c, 300, G - hg * 0.42, hg * 0.46, a, seed=5)
    text(c, "SAND GRAIN", 300, G + 70, 44, SAND, a)
    text(c, "~8.5 km", 300, G + 130, 44, WHITE, a, wt_="ExtraBold")
    if t >= T_EVER - 0.3:
        b = seg(t, T_EVER - 0.3, T_EVER + 0.3)
        everest(c, G, 610, 1050, hg * 8.85 / 8.5, b)
        text(c, "EVEREST", 830, G + 70, 44, WHITE, b)
        text(c, "8.85 km", 830, G + 130, 44, DIM, b, wt_="ExtraBold")
    tiny(c, 590, G, 0.16, t, a)
    cap(c, "A GRAIN = A MOUNTAIN", t, S[2], S[3] - 0.08, 330, 76, SAND)


def sc_cell(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[3], S[3] + 0.3)
    if t >= T_FIELD - 0.3:
        field(c, W / 2, 1180, 860 * 105 / 130, seg(t, T_FIELD - 0.3, T_FIELD + 0.2))
        text(c, "FOOTBALL FIELD ~105 m", W / 2, 1400, 42, (120, 230, 150), seg(t, T_FIELD, T_FIELD + 0.3))
    rbc(c, W / 2, 820, 430, a)
    text(c, "RED BLOOD CELL ~130 m", W / 2, 620, 42, (255, 130, 130), seg(t, T_CELL, T_CELL + 0.3))
    cap(c, "ONE CELL, WIDER THAN A FIELD", t, S[3], S[4] - 0.08, 330, 64, WHITE)


def sc_hair(c, t):
    stage(c, t, ground=True)
    a = seg(t, S[4], S[4] + 0.3)
    x0, x1 = 230, 850
    body = poly((x0, G), (x1, G), (x1, 420), (x0, 420))
    fill(c, body, HAIRC, 0.25 * a); stroke(c, line((x0, G), (x0, 420)), HAIRC, 6, a, 0.7)
    stroke(c, line((x1, G), (x1, 420)), HAIRC, 6, a, 0.7)
    for i in range(9):                         # overlapping cuticle scales
        y = 480 + i * 92
        p = skia.Path(); p.moveTo(x0, y + 30); p.quadTo(W / 2 + 10, y - 30, x1, y + 30)
        stroke(c, p, HAIRC, 3, 0.6 * a, 0.3)
    if t >= T_KM - 0.3:
        dim_arrow(c, x0, x1, G + 70, "~1.2 km", WHITE, seg(t, T_KM - 0.3, T_KM + 0.3), px=52)
    tiny(c, 160, G, 0.16, t, a)
    text(c, "ONE HUMAN HAIR", W / 2, 1000, 50, WHITE, seg(t, T_HAIR, T_HAIR + 0.3))
    cap(c, "A HAIR = A GIANT TRUNK", t, S[4], S[5] - 0.08, 330, 72, HAIRC)


def sc_value(c, t):
    stage(c, t, ground=True)
    for i, (x, r, sd) in enumerate(((180, 150, 11), (470, 230, 12), (800, 180, 13), (1010, 120, 14))):
        p = blob(x, G - r * 0.55, r, sd, 12, 0.22, 0.7)
        fill(c, p, (150, 140, 170), 0.22); stroke(c, p, (170, 160, 200), 4, 0.9, 0.5)
    virus(c, 470, G - 360, 40, t, 1.0)
    tiny(c, 330, G - 0, 0.18, t, 1.0)
    if t >= T_DUST:
        text(c, "A SPECK OF DUST", W / 2, 700, 52, WHITE, seg(t, T_DUST, T_DUST + 0.3))
        text(c, "= A WHOLE LANDSCAPE", W / 2, 770, 46, VIR, seg(t, T_DUST + 0.15, T_DUST + 0.45))
    cap(c, "SCALE CHANGES EVERYTHING", t, S[5], S[6] - 0.02, 330, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_sand), (S[3] - 0.04, sc_cell),
          (S[4] - 0.04, sc_hair), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_MOUNT, "land"), (S[1] - 0.04, "cut"), (T_THOU, "ding"), (S[2] - 0.04, "cut"),
                   (T_EVER, "land"), (S[3] - 0.04, "cut"), (T_FIELD, "ding"), (S[4] - 0.04, "cut"), (T_KM, "ding"),
                   (S[5] - 0.04, "cut"), (T_DUST, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_MOUNT - 0.6, T_MOUNT + 0.2), hush=(T_DUST - 0.1, T_DUST + 0.5),
    sheet=[0.0, T_MOUNT + 0.5, T_THOU + 0.6, T_EVER + 0.6, T_FIELD + 0.5, T_KM + 0.5, T_DUST + 0.6])
