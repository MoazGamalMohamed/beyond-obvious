# -*- coding: utf-8 -*-
"""WL-239 "How a Lake Turns Animals to Stone" — Feb 6 2027, A slot. Neon kit episode.

Spine: hook (a lake leaves animals frozen as stone) -> fact (birds and bats that die in it calcify into statues)
-> why (the water is loaded with natron - soda washed from volcanic ash - scalding and caustic) -> the same
soda ancient Egyptians used to mummify their dead -> value (no magic: it mummifies, on the scale of a lake).
Follow + UP NEXT. Lake Natron, Tanzania (Nick Brandt, Across the Ravaged Land, 2013); natron = sodium carbonate.
"""
SPEC = {
    "id": "WL-239", "slug": "lake-natron",
    "title": "How a Lake Turns Animals to Stone",
    "lines": [
        "In Tanzania, one lake leaves animals frozen as stone.",
        "Birds and bats that die in it don't rot. They calcify into statues.",
        "The water is packed with natron, a soda washed out of volcanic ash.",
        "It's scalding, up to sixty degrees, and alkaline enough to burn skin.",
        "It's the very soda the ancient Egyptians used to mummify their dead.",
        "So the lake casts no spell. It mummifies, on the scale of miles.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Lake Natron, Tanzania: Na-carbonate (natron) brine, pH up to ~10.5, temps up to ~60C, from volcanic ash runoff",
        "Nick Brandt, Across the Ravaged Land (2013): calcified birds/bats preserved by the lake's soda crust",
        "Natron (hydrated sodium carbonate) was the drying salt used in ancient Egyptian mummification",
    ],
    "next_tease": "ONE SECOND, THOUSANDS OF YEARS?",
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


# ---- cue words ----
T_STONE = CW("stone", S[0], S[0] + 1.4)
T_ROT = CW("rot", S[1], S[1] + 0.9)
T_STAT = CW("statues", S[1], S[1] + 1.6)
T_NATR = CW("packed", S[2], S[2] + 0.5)   # whisper writes "natron" as "nature"; key off the prior clean word
T_ASH = CW("ash", S[2], S[2] + 1.9)
T_HOT = CW("scalding", S[3], S[3] + 0.3)
T_BURN = CW("burn", S[3], S[3] + 1.4)
T_EGY = CW("Egyptians", S[4], S[4] + 0.7)
T_MUM = CW("mummify", S[4], S[4] + 1.3)
T_MILES = CW("miles", S[5], S[5] + 1.0)

CRUST = (210, 225, 235)
SODA = (150, 230, 215)
LAVA = (255, 150, 70)


# ------------------------------------------------------------------ local props
def lake(c, cy, t, a=1.0, crust=0.0):
    """a caustic lake band across the frame with a crusted shoreline"""
    surf = skia.Path(); surf.addRect(skia.Rect.MakeLTRB(0, cy, W, H))
    fill(c, surf, (18, 40, 44), 0.75 * a)
    stroke(c, line((0, cy), (W, cy)), SODA, 5, a, 0.6)
    rs = np.random.RandomState(7)                              # dried soda crust ridges
    for i in range(10):
        x = rs.uniform(40, W - 40); w_ = rs.uniform(50, 160); yy = cy + rs.uniform(40, 360)
        stroke(c, line((x, yy), (x + w_, yy)), CRUST, 3, crust * a, 0.4 + 0.3 * rs.uniform())


def bird(c, x, y, s, t, a=1.0, stone=0.0):
    """a standing wading bird (flamingo-ish); stone 0->1 turns it to cracked white statue"""
    col_ = tuple(int(WHITE[i] * (1 - stone) + CRUST[i] * stone) for i in range(3))
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(x - 46 * s, y - 150 * s, x + 54 * s, y - 60 * s))
    fill(c, body, (26, 30, 40), 0.9 * a); stroke(c, body, col_, 6 * s, a, 0.85)
    neck = skia.Path(); neck.moveTo(x + 30 * s, y - 135 * s)
    neck.quadTo(x + 80 * s, y - 230 * s, x + 56 * s, y - 275 * s)
    stroke(c, neck, col_, 9 * s, a, 0.85)
    head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(x + 40 * s, y - 300 * s, x + 80 * s, y - 262 * s))
    fill(c, head, (26, 30, 40), 0.9 * a); stroke(c, head, col_, 5 * s, a, 0.85)
    stroke(c, poly((x + 76 * s, y - 284 * s), (x + 108 * s, y - 276 * s), (x + 76 * s, y - 270 * s)), col_, 4 * s, a, 0.85)  # beak
    for dx in (-14, 18):                                        # two legs down to the surface
        stroke(c, line((x + dx * s, y - 62 * s), (x + dx * s, y)), col_, 5 * s, a, 0.8)
    if stone > 0.3:                                            # cracks when calcified
        rs = np.random.RandomState(3)
        for _ in range(4):
            cx0 = x + rs.uniform(-30, 40) * s; cy0 = y - rs.uniform(70, 150) * s
            stroke(c, line((cx0, cy0), (cx0 + rs.uniform(-20, 20) * s, cy0 + rs.uniform(20, 40) * s)), (90, 100, 110), 2 * s, stone * a, 0.6)
    c.drawCircle(x + 62 * s, y - 283 * s, 4 * s, skia.Paint(AntiAlias=True, Color=col((18, 20, 28), a)))


def volcano(c, x, y, s, t, a=1.0, ash=0.0):
    """a volcano cone with an ash plume raining into the lake"""
    cone = poly((x - 150 * s, y), (x - 44 * s, y - 190 * s), (x + 44 * s, y - 190 * s), (x + 150 * s, y))
    fill(c, cone, (30, 26, 40), 0.85 * a); stroke(c, cone, DIM, 6 * s, a, 0.7)
    if ash > 0:
        rs = np.random.RandomState(11)
        for i in range(16):
            px = x + rs.uniform(-120, 120) * s; drop = ((t * 180 + i * 37) % 360)
            py = y - 200 * s + drop * s
            stroke(c, line((px, py), (px + 4, py + 18 * s)), LAVA if i % 4 else CRUST, 3, ash * a * (1 - drop / 360), 0.6)


def gauge(c, x, y, label, value, color, k, a=1.0):
    """small readout chip: label over a value"""
    box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 120, y, 240, 86), 14, 14)
    p = skia.Path(); p.addRRect(box); fill(c, p, (16, 20, 38), 0.9 * a); stroke(c, p, color, 4, k * a, 0.7)
    text(c, label, x, y + 26, 34, DIM, k * a, wt_="ExtraBold")
    text(c, value, x, y + 64, 48, color, seg(k, 0.3, 1.0) * a, wt_="Black")


def sarcophagus(c, x, y, s, t, a=1.0, k=1.0):
    """an Egyptian mummy case outline"""
    body = skia.Path()
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 70 * s, y - 180 * s, x + 70 * s, y + 180 * s), 60 * s, 30 * s))
    fill(c, body, (36, 30, 18), 0.85 * a); stroke(c, body, GOLD, 6 * s, k * a, 0.8)
    head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(x - 44 * s, y - 150 * s, x + 44 * s, y - 50 * s))
    stroke(c, head, GOLD, 5 * s, k * a, 0.7)
    for i in range(3):
        stroke(c, line((x - 40 * s, y + (i - 1) * 46 * s + 40 * s), (x + 40 * s, y + (i - 1) * 46 * s + 40 * s)), GOLD, 3 * s, k * a, 0.5)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 1100, punch(t, 0.02, 10, 0.4) + punch(t, T_STONE, 14, 0.35), t):
        lake(c, 1230, t, 1.0, crust=seg(t, 0.4, 1.6))
        st = seg(t, T_ROT, T_STAT)                             # the bird petrifies on the fact line
        bird(c, W / 2, 1230, 1.0, t, 1.0, stone=st)
        if t >= T_STAT:
            ring(c, W / 2 + 20, 1000, t, T_STAT, 150, SODA, 0.6)
    cap(c, "A LAKE THAT TURNS ANIMALS TO STONE", t, S[0] + 0.1, T_ROT - 0.1, 300, 68, SODA)
    cap(c, "THEY DON'T ROT — THEY CALCIFY", t, T_ROT, S[2] - 0.08, 300, 74, CRUST)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[2], S[4]), W / 2, 1000, punch(t, T_NATR, 12, 0.3) + punch(t, T_BURN, 12, 0.3), t):
        lake(c, 1320, t, 1.0, crust=1.0)
        volcano(c, W / 2 + 260, 1320, 1.0, t, 1.0, ash=seg(t, T_ASH - 0.4, T_ASH + 0.6))
        text(c, "NATRON", W / 2 - 150, 760, 90, SODA, seg(t, T_NATR, T_NATR + 0.4), wt_="Black")
        text(c, "(SODIUM CARBONATE)", W / 2 - 150, 830, 38, DIM, seg(t, T_NATR + 0.2, T_NATR + 0.6), wt_="ExtraBold")
        if t >= T_HOT:
            gauge(c, 300, 1480, "TEMP", "60°C", LAVA, seg(t, T_HOT, T_HOT + 0.4))
            gauge(c, 300, 1590, "pH", "10.5", SODA, seg(t, T_HOT + 0.15, T_HOT + 0.5))
    cap(c, "A SODA WASHED FROM VOLCANIC ASH", t, S[2], T_HOT - 0.1, 300, 70, SODA)
    cap(c, "SCALDING, AND CAUSTIC ENOUGH TO BURN", t, T_HOT, S[4] - 0.08, 300, 62, LAVA)


def sc_egypt(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[4], S[5]), W / 2, 980, punch(t, T_MUM, 14, 0.3), t):
        sarcophagus(c, 340, 1040, 1.0, t, 1.0, seg(t, S[4], S[4] + 0.4))
        text(c, "NATRON", W / 2, 640, 70, GOLD, seg(t, S[4] + 0.3, S[4] + 0.7), wt_="Black")
        ak = seg(t, T_MUM, T_MUM + 0.5)                        # arrow: same soda, then -> now
        if ak > 0:
            stroke(c, line((470, 1040), (720, 1040)), GOLD, 6, ak, 0.8, dash=[18, 14])
            p = poly((730, 1040), (700, 1026), (700, 1054)); stroke(c, p, GOLD, 6, ak, 0.8)
        bird(c, 860, 1230, 0.72, t, 1.0, stone=1.0)
        text(c, "3000 BC", 340, 1300, 40, DIM, seg(t, S[4] + 0.2, S[4] + 0.6), wt_="ExtraBold")
        text(c, "TODAY", 860, 1300, 40, DIM, seg(t, T_MUM, T_MUM + 0.4), wt_="ExtraBold")
    cap(c, "THE SAME SODA THAT MUMMIFIED EGYPT", t, S[4], S[5] - 0.08, 300, 68, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[5], END), W / 2, 1100, punch(t, T_MILES, 14, 0.3), t):
        lake(c, 1230, t, 1.0, crust=1.0)
        bird(c, W / 2, 1230, 1.05, t, 1.0, stone=1.0)
        if seg(t, T_MILES, T_MILES + 0.3) > 0:
            text(c, "NOT MAGIC — CHEMISTRY", W / 2, 720, 60, SODA, seg(t, T_MILES, T_MILES + 0.4), wt_="ExtraBold")
    cap(c, "NO SPELL", t, S[5], T_MILES - 0.1, 300, 100, CRUST)
    cap(c, "MUMMIFIED ON THE SCALE OF MILES", t, T_MILES, T_NEXT - 0.1 if TEASE else END, 300, 66, SODA)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_egypt), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_ROT, "no"), (S[2] - 0.04, "cut"), (T_NATR, "ding"), (T_BURN, "drop"),
         (S[4] - 0.04, "cut"), (T_MUM, "ding"), (S[5] - 0.04, "cut"), (T_MILES, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[4], "Dm"), (S[4], S[5], "F"), (S[5], END + 1, "C")],
    riser=None, hush=(T_ROT - 0.15, T_ROT + 0.4),
    sheet=[0.0, T_ROT + 0.3, T_STAT + 0.3, S[2] + 0.3, T_NATR + 0.4, T_HOT + 0.5, S[4] + 0.4,
           T_MUM + 0.4, T_MILES + 0.4])
