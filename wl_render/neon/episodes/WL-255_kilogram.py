# -*- coding: utf-8 -*-
"""WL-255 "Why Is the Kilogram No Longer a Metal Block?" — Feb 14 2027, A slot. Neon kit episode.

Spine: hook (for 130 years the kilogram was one lump of metal near Paris) -> fact (a platinum-iridium
cylinder in a vault, the master copy of all mass) -> but the master was slowly drifting against its copies
-> if the block changed, the kilogram changed, so the world's mass wobbled -> in 2019 they retired it and
fixed the kilogram to a constant of nature, the Planck constant -> value (mass is now locked to physics,
not a block in a box). Follow + UP NEXT. Named: International Prototype Kilogram (IPK / 'Le Grand K'),
Planck constant h = 6.62607015e-34 J s (exact), Kibble balance, 2019 SI redefinition (BIPM).
"""
SPEC = {
    "id": "WL-255", "slug": "kilogram",
    "title": "Why Is the Kilogram No Longer a Metal Block?",
    "lines": [
        "For a hundred and thirty years, the kilogram was one lump of metal near Paris.",
        "A platinum cylinder in a vault, the master copy of all mass.",
        "But the master was slowly drifting, losing a speck against its copies.",
        "If the block changed, so did the kilogram. The world's mass wobbled.",
        "So in 2019 they retired it, and fixed the kilogram to a constant of nature.",
        "Now a kilogram is locked to physics, not a block in a box.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.97,
    "sources": [
        "International Prototype Kilogram (IPK, 'Le Grand K'): Pt-Ir cylinder, BIPM, Sevres, 1889-2019",
        "IPK drifted ~50 micrograms vs its official copies over a century -> an artifact standard is unstable",
        "2019 SI redefinition: the kilogram is fixed via the Planck constant h = 6.62607015e-34 J s (exact)",
        "Realised with a Kibble (watt) balance linking mass to electrical quantities and h; no artifact needed",
    ],
    "next_tease": "WHAT IF EARTH SPUN BACKWARDS?",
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
T_METAL = CW("metal", S[0], S[0] + 1.6)
T_CYL = CW("cylinder", S[1], S[1] + 0.6)
T_MASTER = CW("master", S[1], S[1] + 1.6)
T_DRIFT = CW("drifting", S[2], S[2] + 1.0)
T_SPECK = CW("speck", S[2], S[2] + 1.7)
T_CHANGED = CW("changed", S[3], S[3] + 0.6)
T_WOBBLE = CW("wobbled", S[3], S[3] + 1.9)
T_RETIRE = CW("retired", S[4], S[4] + 0.8)
T_CONST = CW("constant", S[4], S[4] + 2.1)
T_LOCK = CW("locked", S[5], S[5] + 0.8)

METALC = (200, 210, 225)
METALD = (120, 135, 160)
GLASSC = (120, 180, 220)
PLANCK = (255, 225, 140)


# ------------------------------------------------------------------ local props
def cylinder(c, x, y, s, t, a=1.0, color=METALC, edge=METALD):
    top = skia.Path(); top.addOval(skia.Rect.MakeLTRB(x - 46 * s, y - 90 * s, x + 46 * s, y - 66 * s))
    body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(x - 46 * s, y - 78 * s, x + 46 * s, y + 70 * s))
    fill(c, body, color, 0.95 * a); fill(c, top, (235, 240, 248), a)
    stroke(c, body, edge, 4, a, 0.6); stroke(c, top, edge, 3, a, 0.6)
    bot = skia.Path(); bot.addOval(skia.Rect.MakeLTRB(x - 46 * s, y + 58 * s, x + 46 * s, y + 82 * s))
    stroke(c, bot, edge, 3, a, 0.5)
    stroke(c, line((x - 20 * s, y - 40 * s), (x - 20 * s, y + 50 * s)), (255, 255, 255), 3, 0.4 * a, 0.4)  # sheen


def belljar(c, x, y, s, a=1.0):
    jar = skia.Path(); jar.addRoundRect(skia.Rect.MakeLTRB(x - 80 * s, y - 140 * s, x + 80 * s, y + 110 * s), 70 * s, 70 * s)
    stroke(c, jar, GLASSC, 4, a, 0.55)
    fill(c, jar, (90, 150, 190), 0.07 * a)
    stroke(c, line((x - 100 * s, y + 110 * s), (x + 100 * s, y + 110 * s)), GLASSC, 7, a, 0.7)   # base


def balance(c, x, y, s, t, a=1.0):
    """A tiny beam balance to show the master vs a copy diverging."""
    tilt = 0.0
    stroke(c, line((x, y - 110 * s), (x, y + 10 * s)), METALD, 6, a, 0.8)                    # post
    stroke(c, line((x - 120 * s, y - 100 * s), (x + 120 * s, y - 120 * s)), METALD, 6, a, 0.85)  # beam (tilted)
    for sgn, yy in ((-1, y - 100 * s), (1, y - 120 * s)):
        stroke(c, line((x + sgn * 120 * s, yy), (x + sgn * 120 * s, yy + 70 * s)), METALD, 3, a, 0.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 1000, punch(t, 0.02, 10, 0.4) + punch(t, T_METAL, 12, 0.3), t):
        belljar(c, W / 2, 1020, 1.6, 1.0)
        cylinder(c, W / 2, 1010, 1.4, t, 1.0)
        if t >= T_METAL:
            text(c, "1889 – 2019", W / 2, 700, 40, DIM, seg(t, T_METAL, T_METAL + 0.4), wt_="ExtraBold")
    cap(c, "FOR 130 YEARS...", t, S[0] + 0.1, T_METAL - 0.1, 300, 100, WHITE)
    cap(c, "...THE KILOGRAM WAS ONE METAL LUMP", t, T_METAL, S[1] - 0.08, 300, 54, METALC)


def sc_fact(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0, W / 2, 1000, punch(t, T_MASTER, 12, 0.3), t):
        cylinder(c, W / 2, 940, 1.5, t, 1.0)
        if t >= T_MASTER:
            text(c, "THE MASTER", W / 2, 640, 50, METALC, seg(t, T_MASTER, T_MASTER + 0.4), wt_="Black")
            text(c, "KILOGRAM", W / 2, 700, 50, METALC, seg(t, T_MASTER, T_MASTER + 0.4), wt_="Black")
            for i, ang in enumerate((-2.4, -0.7, 0.7, 2.4)):                     # the official copies around it
                cylinder(c, W / 2 + math.cos(ang) * 360, 1140 + math.sin(ang) * 120, 0.5, t, seg(t, T_MASTER + 0.2, T_MASTER + 0.6), METALD, (90, 100, 120))
            text(c, "+ ITS COPIES", W / 2, 1320, 34, DIM, seg(t, T_MASTER + 0.3, T_MASTER + 0.6), wt_="ExtraBold")
    cap(c, "THE MASTER COPY OF ALL MASS", t, S[1], S[2] - 0.08, 300, 68, WHITE)


def sc_why(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, S[2], S[4]), W / 2, 1000, punch(t, T_SPECK, 12, 0.3) + punch(t, T_WOBBLE, 12, 0.3), t):
        balance(c, W / 2, 1060, 1.2, t, 1.0)
        cylinder(c, W / 2 - 144, 1000, 0.55, t, 1.0)                              # master (sunk, heavier/lighter)
        cylinder(c, W / 2 + 144, 976, 0.55, t, 1.0, METALD, (90, 100, 120))       # copy (risen)
        if t >= T_DRIFT:
            text(c, "DRIFTING APART", W / 2, 700, 46, RED, seg(t, T_DRIFT, T_DRIFT + 0.4), wt_="Black")
        if t >= T_SPECK:
            text(c, "~50 µg", W / 2, 1300, 44, GOLD, seg(t, T_SPECK, T_SPECK + 0.4), wt_="ExtraBold")
            text(c, "over a century", W / 2, 1350, 30, DIM, seg(t, T_SPECK, T_SPECK + 0.4), wt_="ExtraBold")
    cap(c, "THE MASTER WAS CHANGING", t, S[2], T_WOBBLE - 0.1, 300, 72, RED)
    cap(c, "SO ALL MASS WOBBLED WITH IT", t, T_WOBBLE, S[4] - 0.08, 300, 66, RED)


def sc_value(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0, W / 2, 1000, punch(t, T_RETIRE, 12, 0.3) + punch(t, T_CONST, 14, 0.35), t):
        rk = seg(t, T_RETIRE, T_RETIRE + 0.5)
        cylinder(c, 330, 1000, 1.0, t, 1.0 - 0.6 * rk)                            # the block, fading/retired
        if t >= T_RETIRE:
            stroke(c, line((230, 880), (430, 1120)), RED, 8, rk, 0.9)            # retired slash
            stroke(c, line((230, 1120), (430, 880)), RED, 8, rk, 0.9)
            text(c, "RETIRED", 330, 1240, 38, RED, rk, wt_="Black")
        if t >= T_CONST:
            glow_blob(c, 770, 980, 150, PLANCK, 0.3 * seg(t, T_CONST, T_CONST + 0.5))
            text(c, "h = 6.626×10⁻³⁴", 770, 960, 46, PLANCK, seg(t, T_CONST, T_CONST + 0.4), wt_="Black")
            text(c, "J·s", 770, 1020, 40, PLANCK, seg(t, T_CONST, T_CONST + 0.4), wt_="Black")
            text(c, "PLANCK CONSTANT", 770, 1100, 34, (255, 245, 200), seg(t, T_CONST + 0.1, T_CONST + 0.5), wt_="ExtraBold")
    cap(c, "RETIRED FOR A CONSTANT OF NATURE", t, S[4], T_LOCK - 0.1, 300, 60, PLANCK)
    cap(c, "MASS, LOCKED TO PHYSICS", t, T_LOCK, T_NEXT - 0.1 if TEASE else END, 300, 76, PLANCK)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_METAL, "ding"), (S[1] - 0.04, "cut"), (T_MASTER, "pop"), (S[2] - 0.04, "cut"),
         (T_SPECK, "ding"), (T_WOBBLE, "whoosh"), (S[4] - 0.04, "cut"), (T_RETIRE, "ding"), (T_CONST, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "Dm"), (S[4], END + 1, "G")],
    riser=(T_CONST - 0.3, T_CONST + 0.3), hush=(T_WOBBLE - 0.1, T_WOBBLE + 0.4),
    sheet=[0.0, T_METAL + 0.4, S[1] + 0.3, T_MASTER + 0.5, S[2] + 0.3, T_DRIFT + 0.4,
           T_SPECK + 0.4, S[4] + 0.3, T_RETIRE + 0.4, T_CONST + 0.5])
