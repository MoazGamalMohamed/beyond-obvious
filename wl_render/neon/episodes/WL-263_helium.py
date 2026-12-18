# -*- coding: utf-8 -*-
"""WL-263 "Why Is Helium Running Out When It's Everywhere?" — Feb 18 2027, A slot. Neon kit episode.

Spine: hook (helium is the 2nd most common element in the universe) -> twist (yet Earth is running out)
-> source (Earth's helium seeps from rock, made by radioactive decay) -> loss (so light it floats up and
escapes to space, gone for good) -> value (we cool MRI scanners and rockets with it) -> punch (every party
balloon is a piece we never get back). Follow + UP NEXT. Source: USGS; helium conservation.
Helium ~24% of baryonic matter (2nd after H). Terrestrial He = alpha decay of U/Th trapped in natural gas;
atmospheric He escapes to space (Jeans escape) -> non-renewable on human timescales.
"""
SPEC = {
    "id": "WL-263", "slug": "helium",
    "title": "Why Is Helium Running Out When It's Everywhere?",
    "lines": [
        "Helium is the second most common element in the whole universe.",
        "Yet here on Earth, we are actually running out of it.",
        "Our helium seeps up slowly from rock, made by radioactive decay.",
        "It is so light that once it escapes, it floats up and leaves for space.",
        "Gone for good, and we use it to cool M R I scanners and rockets.",
        "So every party balloon is a tiny piece we never get back.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Helium is ~24% of the universe's ordinary matter -- 2nd most abundant after hydrogen",
        "Earth's helium forms from alpha (radioactive) decay of uranium/thorium, trapped in natural gas",
        "Helium is so light it reaches escape at the top of the atmosphere and is lost to space (USGS)",
        "Non-renewable on human timescales; vital for MRI magnets, rockets -- 'wasted' on balloons",
    ],
    "next_tease": "PRINT THE WHOLE INTERNET?",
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
T_UNI = CW("universe", S[0], S[0] + 2.1)
T_OUT = CW("running", S[1], S[1] + 1.5)
T_ROCK = CW("rock", S[2], S[2] + 1.4)
T_DECAY = CW("decay", S[2], S[2] + 2.1)
T_LIGHT = CW("light", S[3], S[3] + 0.9)
T_SPACE = CW("space", S[3], S[3] + 2.3)
T_MRI = CW("cool", S[4], S[4] + 1.6)
T_BALLOON = CW("balloon", S[5], S[5] + 1.2)

HE = (120, 210, 255)
ROCKC = (150, 130, 110)


# ------------------------------------------------------------------ local props
def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def he_atom(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.5, HE, 0.2 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(HE, a)))
    text(c, "He", x, y, int(r * 0.95), BG1, a, wt_="Black")


def earth(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.5, (90, 150, 230), 0.16 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((70, 120, 200), a)))
    for (dx, dy, s) in ((-0.3, -0.2, 0.4), (0.35, 0.1, 0.45), (-0.1, 0.4, 0.3)):
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x + (dx - s * 0.5) * r, y + (dy - s * 0.4) * r,
                                                      x + (dx + s * 0.5) * r, y + (dy + s * 0.4) * r))
        fill(c, p, (90, 190, 130), 0.9 * a)
    stroke(c, circle(x, y, r), (120, 170, 240), 3, a, 0.4)


def gauge(c, x, y, r, frac, t, a=1.0):
    # empty-ish fuel gauge: arc from left(empty) to right(full), needle near empty
    import math as _m
    for i in range(31):
        ang = _m.pi * (1 - i / 30.0)
        c0 = RED if i / 30.0 < 0.5 else (90, 200, 120)
        stroke(c, line((x + _m.cos(ang) * r * 0.86, y - _m.sin(ang) * r * 0.86),
                       (x + _m.cos(ang) * r, y - _m.sin(ang) * r)), c0, 4, a * 0.5, 0.2)
    na = _m.pi * (1 - frac)
    stroke(c, line((x, y), (x + _m.cos(na) * r * 0.9, y - _m.sin(na) * r * 0.9)), WHITE, 6, a, 0.5)
    c.drawCircle(x, y, 8, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    if t < T_OUT:
        # universe: He scattered among stars
        import random as _r
        rnd = _r.Random(263)
        for i in range(10):
            hx = 140 + rnd.random() * 800; hy = 680 + rnd.random() * 560
            he_atom(c, hx, hy, 34, t, seg(t, 0.2 + i * 0.03, 0.6 + i * 0.03))
        text(c, "#2 IN THE UNIVERSE", W / 2, 560, 46, HE, seg(t, T_UNI - 0.2, T_UNI + 0.3), wt_="Black")
        text(c, "~24% OF ALL MATTER", W / 2, 1360, 34, DIM, seg(t, T_UNI, T_UNI + 0.4), wt_="ExtraBold")
    else:
        a2 = seg(t, T_OUT, T_OUT + 0.4)
        earth(c, W / 2, 940, 170, t, a2)
        gauge(c, W / 2, 1300, 150, 0.12, t, a2)
        text(c, "RUNNING OUT", W / 2, 1400, 44, RED, a2, wt_="Black")
    cap(c, "#2 ELEMENT IN THE UNIVERSE", t, 0.1, T_OUT - 0.08, 300, 68, WHITE)
    cap(c, "BUT EARTH IS RUNNING LOW", t, T_OUT, S[2] - 0.08, 300, 66, RED)


def sc_source(c, t):
    stage(c, t, ground=False)
    # underground rock; alpha decay makes He that rises into a trapped pocket
    rrect(c, W / 2, 1200, 900, 460, 30, ROCKC, 0.22 * seg(t, S[2] + 0.1, S[2] + 0.5), True, 0, 0)
    text(c, "DEEP IN THE ROCK", W / 2, 1010, 36, ROCKC, seg(t, S[2] + 0.1, S[2] + 0.5), wt_="Black")
    if t >= T_ROCK:
        import math as _m
        for i in range(5):
            bx = 320 + i * 120; ph = seg(t, T_ROCK + i * 0.08, T_ROCK + 0.9 + i * 0.08)
            by = 1340 - ph * 220
            he_atom(c, bx, by, 24, t, ph)
    if t >= T_DECAY:
        text(c, "RADIOACTIVE DECAY MAKES HELIUM", W / 2, 700, 38, HE, seg(t, T_DECAY, T_DECAY + 0.4), wt_="Black")
    cap(c, "BORN FROM DECAYING ROCK", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_escape(c, t):
    stage(c, t, ground=False)
    # a He atom rising from ground, through atmosphere, off to space
    stroke(c, line((120, 1340), (960, 1340)), (90, 190, 130), 5, seg(t, S[3] + 0.1, S[3] + 0.5), 0.3)
    text(c, "GROUND", 180, 1300, 26, DIM, seg(t, S[3] + 0.1, S[3] + 0.5), wt_="ExtraBold")
    if t >= T_LIGHT:
        rise = seg(t, T_LIGHT, T_SPACE + 0.4)
        ay = 1300 - rise * 900
        he_atom(c, W / 2, ay, 40, t, 1.0)
        stroke(c, line((W / 2, 1300), (W / 2, ay + 40)), HE, 3, 0.6, 0.3, dash=[8, 10])
        text(c, "TOO LIGHT TO HOLD", W / 2 + 230, 1000, 34, HE, seg(t, T_LIGHT, T_LIGHT + 0.4), wt_="Black")
    if t >= T_SPACE:
        text(c, "ESCAPES TO SPACE", W / 2, 520, 44, RED, seg(t, T_SPACE, T_SPACE + 0.4), wt_="Black")
        text(c, "GONE FOR GOOD", W / 2, 580, 32, DIM, seg(t, T_SPACE + 0.1, T_SPACE + 0.5), wt_="ExtraBold")
    cap(c, "TOO LIGHT FOR EARTH TO KEEP", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    # MRI + rocket icons; then a balloon as the waste
    if t >= T_MRI:
        a2 = seg(t, T_MRI, T_MRI + 0.4)
        rrect(c, 340, 820, 230, 230, 24, HE, a2, False, 4, 0.5)
        text(c, "MRI", 340, 820, 60, HE, a2, wt_="Black")
        rrect(c, 740, 820, 230, 230, 24, GOLD, a2, False, 4, 0.5)
        text(c, "ROCKETS", 740, 820, 40, GOLD, a2, wt_="Black")
        text(c, "WHAT WE NEED IT FOR", W / 2, 680, 34, WHITE, a2, wt_="ExtraBold")
    if t >= T_BALLOON:
        a3 = seg(t, T_BALLOON, T_BALLOON + 0.4)
        # a balloon
        bx, by = W / 2, 1150
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(bx - 80, by - 100, bx + 80, by + 90))
        fill(c, p, RED, 0.85 * a3); stroke(c, p, RED, 3, a3, 0.5)
        stroke(c, line((bx, by + 90), (bx - 10, by + 240)), (200, 200, 210), 3, a3, 0.3)
        text(c, "NEVER GET IT BACK", W / 2, 1380, 42, RED, a3, wt_="Black")
    cap(c, "WE COOL MRI & ROCKETS WITH IT", t, S[4], T_BALLOON - 0.08, 300, 58, WHITE)
    cap(c, "A BALLOON WE CAN'T REPLACE", t, T_BALLOON, S[6] - 0.02, 300, 62, RED)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_source), (S[3] - 0.04, sc_escape), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_OUT, "cut"), (S[2] - 0.04, "cut"), (T_DECAY, "ding"), (S[3] - 0.04, "cut"),
         (T_SPACE, "whoosh"), (S[4] - 0.04, "cut"), (T_BALLOON, "pop")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[3], "C"), (S[3], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_LIGHT - 0.3, T_SPACE + 0.3), hush=(T_BALLOON - 0.1, T_BALLOON + 0.4),
    sheet=[T_UNI + 0.3, T_OUT + 0.4, S[2] + 0.3, T_DECAY + 0.4, S[3] + 0.3, T_SPACE + 0.4,
           S[4] + 0.3, T_MRI + 0.4, T_BALLOON + 0.4])
