# -*- coding: utf-8 -*-
"""WL-294 "What If You Stood on the Sun?" — Mar 5 2027, B slot. Neon kit episode.

Spine: hook (try to stand on the Sun: there is nothing to stand on) -> fact (no surface: glowing gas, plasma,
all the way down) -> the 'surface' we see is the photosphere, just where the gas turns see-through (and it is
thinner than Earth's air) -> step through: you keep sinking into hotter, denser plasma -> ~5,500 °C: you
vaporize at once -> value (what looks like a surface is the edge of the glow). Follow + UP NEXT.
Named: photosphere; plasma.
Sources: NASA Sun fact sheet (photosphere ~5,500 °C / 5,772 K); photosphere density ~2×10⁻⁴ kg/m³
(vs ~1.2 kg/m³ for air at sea level); the Sun is a gaseous/plasma sphere with no solid surface.
"""
SPEC = {
    "id": "WL-294", "slug": "stand-on-sun",
    "title": "What If You Stood on the Sun?",
    "lines": [
        "If you tried to stand on the Sun, there would be nothing to stand on.",
        "The Sun has no surface. It's glowing gas, all the way down.",
        "The bright edge we see, the photosphere, is just where that gas turns see-through.",
        "Step through it, and you'd keep sinking, into hotter, thicker plasma.",
        "At about five thousand five hundred degrees, you'd vaporize in an instant.",
        "What looks like a surface is really just the edge of the glow.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "The Sun is a sphere of hot plasma with no solid surface (NASA)",
        "Photosphere = the visible 'surface': the layer where the gas becomes transparent to its own light",
        "Photosphere temperature ~5,500 °C (5,772 K); density ~2e-4 kg/m^3, thinner than Earth's air (~1.2 kg/m^3)",
        "Below it, temperature and density rise steadily inward (convection zone)",
    ],
    "next_tease": "IS THIS WHOLE FOREST ONE TREE?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_STAND = CW("stand", S[0], S[0] + 0.8)
T_NOTH = CW("nothing", S[0], S[0] + 2.2)
T_SURF = CW("surface", S[1], S[1] + 0.8)
T_GAS = CW("gas", S[1], S[1] + 1.8)
T_PHOTO = CW("photo", S[2], S[2] + 1.4)
T_SEE = CW("see", S[2] + 1.6, S[2] + 3.2)
T_STEP = CW("step", S[3], S[3] + 0.2)
T_HOT = CW("hotter", S[3], S[3] + 2.0)
T_VAP = CW("vapor", S[4], S[4] + 2.6)
T_EDGE = CW("edge", S[5], S[5] + 2.4)
T_GLOW = CW("glow", S[5], S[5] + 2.8)

SUN1 = (255, 214, 90)
SUN2 = (255, 140, 40)
SUN3 = (230, 70, 30)


def sun_disk(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.35, SUN2, 0.35 * a)
    sh = skia.GradientShader.MakeRadial((x, y), r, [col((255, 250, 220), a), col(SUN1, a), col(SUN2, a)],
                                        [0.0, 0.6, 1.0])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))
    # granulation shimmer
    for i in range(26):
        ang = i * 2.399 + t * 0.15
        rr = r * (0.25 + 0.7 * ((i * 37) % 100) / 100)
        c.drawCircle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.05,
                     skia.Paint(AntiAlias=True, Color=col((255, 245, 200), 0.18 * a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    sun_disk(c, W / 2, 2050, 1050, t, seg(t, 0.05, 0.4))
    fall = seg(t, T_STAND, S[1])
    y = lerp(700, 1080, ein(fall))
    watt(c, W / 2, y, 0.75, t, seg(t, 0.1, 0.4))
    if t >= T_NOTH:
        text(c, "NOTHING TO STAND ON", W / 2, 520, 58, GOLD, seg(t, T_NOTH, T_NOTH + 0.4), wt_="Black")
    cap(c, "STAND ON THE SUN?", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_gas(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, S[1], S[1] + 0.5))
    cx, cy, R = W / 2, 1000, 400 * (0.7 + 0.3 * k)
    sun_disk(c, cx, cy, R, t, 1.0)
    if t >= T_SURF:
        # dashed 'no solid surface' ring + layers cutaway
        a2 = seg(t, T_SURF, T_SURF + 0.4)
        for f, cl in ((0.72, SUN2), (0.45, SUN3), (0.22, (255, 255, 230))):
            stroke(c, circle(cx, cy, R * f), cl, 4, a2 * 0.8, 0.4, dash=[14, 12])
        text(c, "NO FLOOR, ANYWHERE", W / 2, 470, 56, WHITE, a2, wt_="Black")
    if t >= T_GAS:
        text(c, "GLOWING GAS (PLASMA) ALL THE WAY DOWN", W / 2, 1500, 36, SUN1, seg(t, T_GAS, T_GAS + 0.4),
             wt_="ExtraBold")
    cap(c, "NO SURFACE AT ALL", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_photo(c, t):
    stage(c, t, ground=False)
    # zoom on the limb: a glowing band fading out into space
    a = seg(t, S[2], S[2] + 0.4)
    sh = skia.GradientShader.MakeLinear([(0, 1500), (0, 820)],
                                        [col(SUN2, a), col(SUN1, a), col(SUN1, 0)], [0.0, 0.55, 1.0])
    c.drawRect(skia.Rect.MakeLTRB(0, 820, W, H), skia.Paint(Shader=sh))
    if t >= T_PHOTO:
        a2 = seg(t, T_PHOTO, T_PHOTO + 0.4)
        stroke(c, line((60, 1060), (W - 60, 1060)), WHITE, 4, a2, 0.6, dash=[18, 14])
        text(c, "PHOTOSPHERE", W / 2, 1010, 60, WHITE, a2, wt_="Black")
    if t >= T_SEE:
        a3 = seg(t, T_SEE, T_SEE + 0.4)
        text(c, "WHERE THE GAS TURNS SEE-THROUGH", W / 2, 560, 40, GOLD, a3, wt_="Black")
        text(c, "THINNER THAN THE AIR YOU BREATHE", W / 2, 640, 34, CYAN, seg(t, T_SEE + 0.3, T_SEE + 0.7),
             wt_="ExtraBold")
    cap(c, "THE 'SURFACE' IS AN ILLUSION", t, S[2], S[3] - 0.08, 300, 56, WHITE)


def sc_sink(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_STEP, S[4] + 0.2)
    # layered plasma, getting redder with depth; the view scrolls down
    off = 900 * ein(k)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), skia.Paint(Color=col((200, 90, 30), 0.9)))
    for i in range(12):
        y0 = 240 + i * 260 - off
        f = min(1.0, i / 5.0)
        cl = (int(lerp(225, 170, f)), int(lerp(120, 30, f)), int(lerp(40, 20, f)))
        c.drawRect(skia.Rect.MakeLTRB(0, y0, W, y0 + 262), skia.Paint(Color=col(cl, 0.85)))
    watt(c, W / 2, 1060, 0.7, t, 1.0)
    if t >= T_HOT:
        a2 = seg(t, T_HOT, T_HOT + 0.4)
        x = 130
        p = skia.Path(); p.moveTo(x, 560); p.lineTo(x, 1500)
        stroke(c, p, WHITE, 5, a2, 0.6)
        stroke(c, poly((x - 18, 1470), (x + 18, 1470), (x, 1510)), WHITE, 5, a2, 0.6)
        text(c, "DEEPER", 290, 640, 40, WHITE, a2, wt_="Black")
        text(c, "HOTTER + DENSER", 400, 1420, 40, WHITE, a2, wt_="Black")
    cap(c, "SINKING, NOT LANDING", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_vapor(c, t):
    stage(c, t, ground=False)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col(SUN2, 0.6)))
    glow_blob(c, W / 2, 1000, 700, SUN1, 0.6)
    text(c, "\u2248 5,500 \u00b0C", W / 2, 640, 120, WHITE, seg(t, S[4], S[4] + 0.4), wt_="Black")
    va = seg(t, T_VAP, T_VAP + 0.5)
    watt(c, W / 2, 1180, 0.7, t, 1 - va)
    sparks(c, W / 2, 1050, t, T_VAP, n=18, color=SUN1, spread=320, seed=4, life=0.8)
    if t >= T_VAP:
        text(c, "GONE IN AN INSTANT", W / 2, 1420, 52, WHITE, va, wt_="Black")
    cap(c, "VAPORIZED", t, S[4], S[5] - 0.08, 300, 72, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    sun_disk(c, W / 2, 1000, 380, t, 1.0)
    if t >= T_EDGE:
        a2 = seg(t, T_EDGE, T_EDGE + 0.4)
        stroke(c, circle(W / 2, 1000, 400), WHITE, 5, a2, 1.0, dash=[16, 14])
        text(c, "THE 'SURFACE' = EDGE OF THE GLOW", W / 2, 1500, 40, WHITE, a2, wt_="Black")
    cap(c, "JUST THE EDGE OF THE GLOW", t, S[5], S[6] - 0.02, 300, 58, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_gas), (S[2] - 0.04, sc_photo), (S[3] - 0.04, sc_sink),
          (S[4] - 0.04, sc_vapor), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_NOTH, "ding"), (S[1] - 0.04, "cut"), (T_SURF, "land"), (S[2] - 0.04, "cut"),
         (T_PHOTO, "ding"), (S[3] - 0.04, "cut"), (T_HOT, "whoosh"), (S[4] - 0.04, "cut"), (T_VAP, "land"),
         (S[5] - 0.04, "cut"), (T_EDGE, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_HOT - 0.3, T_HOT + 0.4), hush=(T_EDGE - 0.1, T_EDGE + 0.5),
    sheet=[0.4, T_NOTH + 0.5, T_SURF + 0.5, T_GAS + 0.6, T_PHOTO + 0.5, T_SEE + 0.8, T_STEP + 0.6,
           T_HOT + 0.8, S[4] + 0.5, T_VAP + 0.6, T_EDGE + 0.6, T_GLOW + 0.4])
