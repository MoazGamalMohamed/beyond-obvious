# -*- coding: utf-8 -*-
"""WL-282 "What If You Could See a Single Atom?" — Feb 27 2027, B slot. Neon kit episode.
(Swapped in from the spare pool: slate WL-282 'teaspoon of the Sun's core' sat next to WL-280's white-dwarf
teaspoon.)

Spine: hook (a single atom has been photographed with an ordinary camera) -> setup (one strontium atom
floating in a vacuum between metal electrodes, about 2 mm apart) -> trap (electric fields hold it still; a
blue-violet laser makes it glow) -> why it shows (it absorbs and re-emits laser light millions of times a
second) -> twist (you don't see its shape: the atom is ~1,000x smaller than a wavelength of light) -> value
(you see its glow, like a distant candle). Follow + UP NEXT.
Source: David Nadlinger (Univ. of Oxford), "Single Atom in an Ion Trap", EPSRC science photography
competition overall winner, 2018. Positively charged strontium ion, electrodes ~2 mm apart, long exposure on
an ordinary DSLR. Atom size ~10^-10 m (0.2-0.4 nm) vs visible light 400-700 nm.
"""
SPEC = {
    "id": "WL-282", "slug": "single-atom",
    "title": "What If You Could See a Single Atom?",
    "lines": [
        "A single atom has been photographed with an ordinary camera.",
        "One strontium atom, floating in a vacuum between two metal tips.",
        "Electric fields hold it still, and a blue laser makes it glow.",
        "It soaks up the light and shines it back out, millions of times a second.",
        "But you're not seeing its shape. The atom is a thousand times smaller than a light wave.",
        "You're seeing its glow, like a candle spotted from miles away.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "D. Nadlinger, Univ. of Oxford: 'Single Atom in an Ion Trap', EPSRC photo competition winner (2018)",
        "A positively charged strontium atom held by electric fields in an ion trap; electrodes ~2 mm apart",
        "Lit by a blue-violet laser; the atom absorbs and re-emits light; captured on a long camera exposure",
        "Atom ~10^-10 m across; visible light wavelengths 400-700 nm: the image is its glow, not its shape",
    ],
    "next_tease": "WHY IS EARTH NOT A PERFECT SPHERE?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_CAMERA = CW("camera", S[0], S[0] + 2.6)
T_STRON = CW("strontium", S[1], S[1] + 0.3)
T_TIPS = CW("tips", S[1], S[1] + 2.8)
T_FIELDS = CW("fields", S[2], S[2] + 0.6)
T_LASER = CW("laser", S[2], S[2] + 2.2)
T_GLOW = CW("glow", S[2], S[2] + 2.8)
T_SOAK = CW("soaks", S[3], S[3] + 0.2)
T_MILL = CW("millions", S[3], S[3] + 2.4)
T_SHAPE = CW("shape", S[4], S[4] + 1.0)
T_THOUS = CW("thousand", S[4], S[4] + 2.4)
T_WAVE = CW("wave", S[4], S[4] + 3.6)
T_CANDLE = CW("candle", S[5], S[5] + 1.4)
T_MILES = CW("miles", S[5], S[5] + 2.2)

VIOLET = (150, 120, 255)
ATOMC = (170, 150, 255)
METAL = (190, 198, 215)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6, fa=1.0):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a * fa)
    stroke(c, p, color, sw, a, glow)


def tip(c, x, y, up, a=1.0, L=300):
    """a tapered metal electrode pointing at (x, y); up=+1 comes from above"""
    s = -1 if up > 0 else 1
    p = skia.Path()
    p.moveTo(x - 6, y + s * 8); p.lineTo(x - 46, y + s * L); p.lineTo(x + 46, y + s * L); p.lineTo(x + 6, y + s * 8); p.close()
    sh = skia.GradientShader.MakeLinear([(x - 46, 0), (x + 46, 0)], [col((110, 118, 140), a), col((235, 240, 250), a), col((110, 118, 140), a)])
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    stroke(c, p, (225, 232, 248), 2, a, 0.3)


def atom_dot(c, x, y, t, a=1.0, r=9, glow=1.0):
    fl = 0.85 + 0.15 * math.sin(t * 23)
    glow_blob(c, x, y, 90 * glow, VIOLET, 0.55 * a * fl)
    glow_blob(c, x, y, 36 * glow, (210, 200, 255), 0.8 * a * fl)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


def camera(c, x, y, a=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x - 130, y - 70, 260, 160), 22, 22)
    fill(c, p, (40, 46, 70), a); stroke(c, p, WHITE, 5, a, 0.4)
    p2 = skia.Path(); p2.addRoundRect(skia.Rect.MakeXYWH(x - 70, y - 104, 90, 40), 8, 8)
    fill(c, p2, (40, 46, 70), a); stroke(c, p2, WHITE, 4, a, 0.3)
    stroke(c, circle(x, y + 10, 56), CYAN, 6, a, 0.7)
    stroke(c, circle(x, y + 10, 32), CYAN, 3, a, 0.4)


def chamber(c, cx, cy, t, a=1.0, glow=1.0, laser=0.0):
    """vacuum window, two electrode tips, the trapped atom"""
    stroke(c, circle(cx, cy, 330), DIM, 5, a, 0.4)
    stroke(c, circle(cx, cy, 316), (70, 80, 120), 2, a, 0.0)
    for k in range(8):
        ang = k * math.pi / 4
        c.drawCircle(cx + 345 * math.cos(ang), cy + 345 * math.sin(ang), 10, skia.Paint(AntiAlias=True, Color=col(DIM, a)))
    tip(c, cx, cy - 34, +1, a); tip(c, cx, cy + 34, -1, a)
    if laser > 0:
        stroke(c, line((cx - 330, cy), (cx - 330 + 660 * laser, cy)), VIOLET, 6, 0.8 * a, 1.2)
    if glow > 0:
        atom_dot(c, cx, cy, t, a * glow, 7, 0.9)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    chamber(c, W / 2, 900, t, 1.0, 1.0, 1.0)
    text(c, "ONE ATOM", W / 2 + 200, 760, 40, ATOMC, 1.0, wt_="Black")
    stroke(c, line((W / 2 + 170, 790), (W / 2 + 25, 885)), ATOMC, 3, 1.0, 0.4)
    if t >= T_CAMERA:
        g = seg(t, T_CAMERA, T_CAMERA + 0.4)
        camera(c, W / 2, 1420, g)
        text(c, "AN ORDINARY CAMERA", W / 2, 1590, 38, CYAN, g, wt_="ExtraBold")
    cap(c, "A PHOTO OF ONE ATOM", t, 0.0, S[1] - 0.08, 300, 70, WHITE)


def sc_setup(c, t):
    stage(c, t, ground=False)
    z = 1.0 + 0.25 * smooth(seg(t, S[1], T_TIPS + 0.5))
    with cam(c, z, W / 2, 920):
        chamber(c, W / 2, 920, t, 1.0, seg(t, T_STRON, T_STRON + 0.4), 0.0)
    if t >= T_STRON:
        text(c, "STRONTIUM (Sr)", W / 2, 440, 48, ATOMC, seg(t, T_STRON, T_STRON + 0.4), wt_="Black")
    if t >= T_TIPS:
        g = seg(t, T_TIPS, T_TIPS + 0.4)
        text(c, "TIPS ~2 mm APART", W / 2, 1420, 44, WHITE, g, wt_="Black")
        text(c, "INSIDE A VACUUM", W / 2, 1490, 34, DIM, g, wt_="ExtraBold")
    cap(c, "FLOATING IN A VACUUM", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def sc_trap(c, t):
    stage(c, t, ground=False)
    las = eout(seg(t, T_LASER - 0.1, T_LASER + 0.4))
    chamber(c, W / 2, 920, t, 1.0, 0.3 + 0.7 * seg(t, T_GLOW, T_GLOW + 0.3), las)
    if t >= T_FIELDS:
        g = seg(t, T_FIELDS, T_FIELDS + 0.4)
        for r in (70, 110, 150):
            stroke(c, circle(W / 2, 920, r + 6 * math.sin(t * 6 + r)), CYAN, 3, g * 0.6, 0.5, dash=[10, 10])
        text(c, "ION TRAP", W / 2, 1360, 56, CYAN, g, wt_="Black")
        text(c, "ELECTRIC FIELDS HOLD IT STILL", W / 2, 1440, 32, WHITE, g, wt_="ExtraBold")
    if t >= T_LASER:
        text(c, "BLUE-VIOLET LASER", 260, 560, 30, VIOLET, seg(t, T_LASER, T_LASER + 0.4), wt_="Black")
    cap(c, "HELD STILL, LIT BY A LASER", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_emit(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 920
    stroke(c, line((cx - 420, cy), (cx, cy)), VIOLET, 6, 0.8, 1.2)
    atom_dot(c, cx, cy, t, 1.0, 10, 1.3)
    # re-emitted photons flying out in every direction
    if t >= T_SOAK:
        for i in range(14):
            ph = ((t - T_SOAK) * 1.6 + i * 0.37) % 1.0
            ang = i * 2.4
            r = 40 + 380 * ph
            x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
            glow_blob(c, x, y, 26, VIOLET, 0.5 * (1 - ph)); c.drawCircle(x, y, 9, skia.Paint(AntiAlias=True, Color=col((200, 190, 255), 1 - ph)))
    if t >= T_MILL:
        text(c, "~10⁷ TIMES A SECOND", W / 2, 1420, 56, GOLD, seg(t, T_MILL, T_MILL + 0.4), wt_="Black")
        text(c, "ABSORB → RE-EMIT", W / 2, 1500, 34, WHITE, seg(t, T_MILL + 0.1, T_MILL + 0.5), wt_="ExtraBold")
    cap(c, "IT SHINES THE LIGHT BACK", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_scale(c, t):
    stage(c, t, ground=False)
    # one wavelength of visible light, drawn big, next to an atom-sized dot
    g = seg(t, S[4], S[4] + 0.5)
    x0, x1, y = 120, 960, 900
    p = skia.Path(); p.moveTo(x0, y)
    for i in range(0, 841, 6):
        p.lineTo(x0 + i, y - 130 * math.sin(2 * math.pi * i / 840.0))
    stroke(c, p, VIOLET, 6, g, 0.9, trim=(0, eout(g)))
    dim_arrow(c, x0, x1, 1110, "ONE LIGHT WAVE ~400 nm", VIOLET, g, px=34)
    if t >= T_THOUS:
        ga = seg(t, T_THOUS, T_THOUS + 0.4)
        c.drawCircle(540, y, 2.5, skia.Paint(AntiAlias=True, Color=col(WHITE, ga)))
        stroke(c, circle(540, y, 34), GOLD, 3, ga, 0.5)
        stroke(c, line((560, y - 30), (700, y - 230)), GOLD, 3, ga, 0.3)
        text(c, "THE ATOM ~0.4 nm", 780, y - 260, 36, GOLD, ga, wt_="Black")
        text(c, "~1,000× SMALLER", W / 2, 1300, 62, GOLD, ga, wt_="Black")
    if t >= T_WAVE:
        text(c, "TOO SMALL FOR LIGHT TO SHOW ITS SHAPE", W / 2, 1390, 30, WHITE, seg(t, T_WAVE, T_WAVE + 0.4), wt_="ExtraBold")
    cap(c, "NOT ITS SHAPE", t, S[4], S[5] - 0.08, 300, 76, WHITE)


def sc_value(c, t):
    stage(c, t, ground=True)
    # a candle far away in the dark, a tiny glow
    g = seg(t, S[5], S[5] + 0.4)
    x, y = 780, G - 10
    stroke(c, line((x, y), (x, y - 26)), WHITE, 6, g, 0.2)
    glow_blob(c, x, y - 40, 70, GOLD, 0.6 * g)
    c.drawCircle(x, y - 38, 6, skia.Paint(AntiAlias=True, Color=col((255, 230, 160), g)))
    watt(c, 220, G, 0.9, t, look=1.0, a=g)
    if t >= T_CANDLE:
        atom_dot(c, W / 2, 820, t, seg(t, T_CANDLE, T_CANDLE + 0.4), 7, 1.0)
        text(c, "YOU SEE ITS GLOW", W / 2, 640, 56, ATOMC, seg(t, T_CANDLE, T_CANDLE + 0.4), wt_="Black")
    if t >= T_MILES:
        dim_arrow(c, 300, 760, G + 80, "MILES AWAY", GOLD, seg(t, T_MILES, T_MILES + 0.4), px=34)
    cap(c, "LIKE A FARAWAY CANDLE", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_setup), (S[2] - 0.04, sc_trap), (S[3] - 0.04, sc_emit),
          (S[4] - 0.04, sc_scale), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_CAMERA, "ding"), (S[1] - 0.04, "cut"), (T_TIPS, "pick"), (S[2] - 0.04, "cut"),
         (T_GLOW, "ding2"), (S[3] - 0.04, "cut"), (T_MILL, "ding"), (S[4] - 0.04, "cut"), (T_THOUS, "drop"),
         (S[5] - 0.04, "cut"), (T_CANDLE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Em"), (S[2], S[4], "C"), (S[4], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_LASER - 0.5, T_GLOW + 0.2), hush=(T_THOUS - 0.1, T_THOUS + 0.4),
    sheet=[0.06, T_CAMERA + 0.5, T_TIPS + 0.5, T_FIELDS + 0.5, T_GLOW + 0.4, T_MILL + 0.5, T_THOUS + 0.5,
           T_WAVE + 0.6, T_MILES + 0.6])
