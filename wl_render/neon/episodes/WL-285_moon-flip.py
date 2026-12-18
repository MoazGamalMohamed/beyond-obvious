# -*- coding: utf-8 -*-
"""WL-285 "Why Does the Moon Flip Upside Down South of the Equator?" — Mar 1 2027, A slot. Neon kit episode.

Spine: hook (fly from London to Sydney and the Moon turns upside down) -> fact (same Moon, same night, face
rotated 180 degrees) -> why (north of the equator you face south to see the Moon; south of it you face north)
-> picture (you're on the other side of the ball, head pointing the other way) -> payoff (the 'man in the
Moon' stands on his head in Australia; crescents flip left/right) -> value (the Moon didn't move, you did).
Follow + UP NEXT.
Source: observational geometry of latitude (e.g. NASA Moon FAQ; Royal Museums Greenwich): observers in opposite
hemispheres look at the Moon from heads pointing in opposite directions, so its apparent orientation differs by
~180 deg; a waxing crescent is lit on the right in the north and on the left in the south.
"""
SPEC = {
    "id": "WL-285", "slug": "moon-flip",
    "title": "Why Does the Moon Flip Upside Down South of the Equator?",
    "lines": [
        "Fly from London to Sydney, and the Moon turns upside down.",
        "Same Moon, same night. Its face is flipped a full 180 degrees.",
        "Up north, you look south to see the Moon. Down south, you look north.",
        "You're standing on the other side of the ball, with your head pointing the other way.",
        "So in Australia, the man in the Moon stands on his head.",
        "The Moon didn't move. You did.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "Observers in opposite hemispheres see the Moon's face rotated by ~180 deg (head directions are opposite)",
        "Northern observers face south toward the Moon; southern observers face north",
        "A waxing crescent is lit on the right from the north and on the left from the south",
        "Geometry of latitude; e.g. Royal Museums Greenwich / NASA Moon FAQ",
    ],
    "next_tease": "WHAT IF YOU FELL INTO A VOLCANO?",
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


T_SYDNEY = CW("sydney", S[0], S[0] + 1.4)
T_UPSIDE = CW("upside", S[0], S[0] + 2.6)
T_FLIPPED = CW("flipped", S[1], S[1] + 2.0)
T_180 = CW("full", S[1], S[1] + 2.8)
T_LSOUTH = CW("south", S[2], S[2] + 1.0)
T_DOWN = CW("down", S[2], S[2] + 2.0)
T_LNORTH = CW("north", T_DOWN, S[2] + 3.2)
T_OTHER = CW("other", S[3], S[3] + 1.2)
T_HEAD = CW("head", S[3], S[3] + 2.6)
T_MAN = CW("man", S[4], S[4] + 1.2)
T_STANDS = CW("stands", S[4], S[4] + 2.0)
T_YOU = CW("you", S[5], S[5] + 1.2)

MOON = (225, 226, 235)
MARE = (120, 124, 145)
OCEAN = (60, 120, 220)
LAND = (80, 200, 140)


def moon(c, x, y, r, rot, a=1.0, glow=1.0):
    """full Moon with its familiar near-side maria; rot in degrees"""
    glow_blob(c, x, y, r * 1.6, (200, 210, 255), 0.18 * a * glow)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(MOON, a)))
    c.save(); c.translate(x, y); c.rotate(rot)
    # maria (approximate near-side layout: Imbrium upper-left, Serenitatis/Tranquillitatis right, Procellarum left)
    for (u, v, rr, ry) in ((-0.30, -0.35, 0.30, 0.24), (0.18, -0.30, 0.17, 0.15), (0.34, -0.02, 0.22, 0.18),
                           (-0.50, 0.08, 0.20, 0.36), (0.10, 0.22, 0.12, 0.10), (0.55, -0.32, 0.09, 0.08)):
        c.drawOval(skia.Rect.MakeXYWH((u - rr) * r, (v - ry) * r, 2 * rr * r, 2 * ry * r),
                   skia.Paint(AntiAlias=True, Color=col(MARE, 0.85 * a)))
    # Tycho crater near the bottom with a bright dot
    c.drawCircle(-0.08 * r, 0.62 * r, 0.06 * r, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    c.restore()
    stroke(c, circle(x, y, r), WHITE, 3, a, 0.4)


def globe(c, cx, cy, r, a=1.0):
    p = circle(cx, cy, r)
    fill(c, p, OCEAN, a)
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    # Europe-ish blob top, Australia blob bottom-right
    for (u, v, sx, sy) in ((-0.05, -0.62, 0.30, 0.22), (0.15, -0.25, 0.32, 0.30), (0.42, 0.55, 0.26, 0.17)):
        c.drawOval(skia.Rect.MakeXYWH(cx + (u - sx) * r, cy + (v - sy) * r, 2 * sx * r, 2 * sy * r),
                   skia.Paint(AntiAlias=True, Color=col(LAND, 0.85 * a)))
    c.restore()
    stroke(c, p, (140, 190, 255), 4, a, 0.5)
    stroke(c, line((cx - r, cy), (cx + r, cy)), WHITE, 2, a * 0.6, 0.0, dash=[10, 10])


def person(c, x, y, ang, s, color, a=1.0):
    """a little standing figure, feet at (x, y), body pointing along ang (deg, 0 = up)"""
    c.save(); c.translate(x, y); c.rotate(ang)
    stroke(c, line((0, 0), (0, -50 * s)), color, 6 * s, a, 0.4)
    c.drawCircle(0, -64 * s, 14 * s, skia.Paint(AntiAlias=True, Color=col(color, a)))
    stroke(c, line((0, -40 * s), (-16 * s, -22 * s)), color, 5 * s, a, 0.2)
    stroke(c, line((0, -40 * s), (16 * s, -22 * s)), color, 5 * s, a, 0.2)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_UPSIDE - 0.3, T_UPSIDE + 0.8))
    moon(c, W / 2, 900, 260, 180 * k, 1.0)
    text(c, "LONDON", 300, 1330, 44, CYAN, 1.0 - 0.5 * k, wt_="Black")
    if t >= T_SYDNEY:
        g = seg(t, T_SYDNEY, T_SYDNEY + 0.4)
        stroke(c, line((420, 1330), (640, 1330)), GOLD, 5, g, 0.6)
        text(c, ">", 655, 1328, 48, GOLD, g, wt_="Black")
        text(c, "SYDNEY", 800, 1330, 44, GOLD, g, wt_="Black")
    cap(c, "THE MOON TURNS UPSIDE DOWN", t, 0.0, S[1] - 0.08, 300, 60, WHITE)


def sc_two(c, t):
    stage(c, t, ground=False)
    moon(c, 300, 900, 190, 0, 1.0)
    k = smooth(seg(t, T_FLIPPED - 0.2, T_FLIPPED + 0.6))
    moon(c, 780, 900, 190, 180 * k, 1.0)
    text(c, "LONDON", 300, 1160, 40, CYAN, 1.0, wt_="Black")
    text(c, "SYDNEY", 780, 1160, 40, GOLD, 1.0, wt_="Black")
    if t >= T_180:
        text(c, "ROTATED 180°", W / 2, 1340, 72, GOLD, seg(t, T_180, T_180 + 0.3), 0.8 + 0.2 * back(seg(t, T_180, T_180 + 0.3)))
        text(c, "SAME MOON · SAME NIGHT", W / 2, 1430, 36, WHITE, seg(t, T_180, T_180 + 0.5), wt_="ExtraBold")
    cap(c, "SAME MOON, FLIPPED", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_look(c, t):
    stage(c, t, ground=False)
    cx, cy, r = 400, 1000, 250
    globe(c, cx, cy, r, 1.0)
    mx, my = 930, 1000
    moon(c, mx, my, 80, -90, 1.0, 0.6)
    gN = seg(t, S[2], S[2] + 0.4)
    gS = seg(t, T_DOWN, T_DOWN + 0.4)
    for ang, colr, g in ((45, CYAN, gN), (135, GOLD, gS)):
        x = cx + r * math.sin(math.radians(ang)); y = cy - r * math.cos(math.radians(ang))
        person(c, x, y, ang, 1.9, colr, g)
    if t >= T_LSOUTH:
        g = seg(t, T_LSOUTH, T_LSOUTH + 0.3)
        hx = cx + (r + 120) * math.sin(math.radians(45)); hy = cy - (r + 120) * math.cos(math.radians(45))
        stroke(c, line((hx, hy), (mx - 85, my - 25)), CYAN, 4, g, 0.6, dash=[12, 10])
        text(c, "NORTH: LOOK SOUTH", W / 2, 620, 46, CYAN, g, wt_="Black")
    if t >= T_LNORTH:
        g = seg(t, T_LNORTH, T_LNORTH + 0.3)
        hx = cx + (r + 120) * math.sin(math.radians(135)); hy = cy - (r + 120) * math.cos(math.radians(135))
        stroke(c, line((hx, hy), (mx - 85, my + 25)), GOLD, 4, g, 0.6, dash=[12, 10])
        text(c, "SOUTH: LOOK NORTH", W / 2, 1420, 46, GOLD, g, wt_="Black")
    cap(c, "YOU LOOK OPPOSITE WAYS", t, S[2], S[3] - 0.08, 300, 62, WHITE)


def sc_heads(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 980, 250
    globe(c, cx, cy, r, 1.0)
    person(c, cx, cy - r, 0, 1.8, CYAN, 1.0)
    g = seg(t, T_OTHER, T_OTHER + 0.4)
    person(c, cx, cy + r, 180, 1.8, GOLD, g)
    if t >= T_HEAD:
        g2 = seg(t, T_HEAD, T_HEAD + 0.4)
        stroke(c, line((cx + 70, cy - r - 160), (cx + 70, cy - r - 60)), CYAN, 5, g2, 0.6)
        text(c, "HEAD UP", cx + 200, cy - r - 110, 34, CYAN, g2, wt_="Black")
        stroke(c, line((cx + 70, cy + r + 160), (cx + 70, cy + r + 60)), GOLD, 5, g2, 0.6)
        text(c, "HEAD 'DOWN'", cx + 220, cy + r + 110, 34, GOLD, g2, wt_="Black")
    cap(c, "OPPOSITE SIDES OF THE BALL", t, S[3], S[4] - 0.08, 300, 56, WHITE)


def sc_payoff(c, t):
    stage(c, t, ground=False)
    moon(c, W / 2, 920, 280, 180, 1.0)
    if t >= T_MAN:
        g = seg(t, T_MAN, T_MAN + 0.4)
        text(c, "THE MAN IN THE MOON", W / 2, 1300, 50, WHITE, g, wt_="Black")
    if t >= T_STANDS:
        text(c, "...STANDS ON HIS HEAD", W / 2, 1380, 50, GOLD, seg(t, T_STANDS, T_STANDS + 0.4), wt_="Black")
    cap(c, "THE VIEW FROM AUSTRALIA", t, S[4], S[5] - 0.08, 300, 60, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    moon(c, W / 2, 820, 180, 0, 1.0)
    text(c, "THE MOON DIDN'T MOVE", W / 2, 1150, 52, WHITE, seg(t, S[5], S[5] + 0.4), wt_="Black")
    if t >= T_YOU:
        text(c, "YOU DID", W / 2, 1260, 96, GOLD, seg(t, T_YOU, T_YOU + 0.3), 0.8 + 0.2 * back(seg(t, T_YOU, T_YOU + 0.3)))
    cap(c, "FLIP YOUR VIEW", t, S[5], S[6] - 0.02, 300, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_two), (S[2] - 0.04, sc_look), (S[3] - 0.04, sc_heads),
          (S[4] - 0.04, sc_payoff), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_UPSIDE, "drop"), (S[1] - 0.04, "cut"), (T_180, "ding"), (S[2] - 0.04, "cut"),
         (T_LSOUTH, "ask"), (T_LNORTH, "ask2"), (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"), (T_STANDS, "ding2"),
         (S[5] - 0.04, "cut"), (T_YOU, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_SYDNEY - 0.3, T_UPSIDE + 0.3), hush=(T_STANDS - 0.1, T_STANDS + 0.4),
    sheet=[0.06, T_UPSIDE + 0.9, T_180 + 0.5, T_LSOUTH + 0.5, T_LNORTH + 0.5, T_HEAD + 0.5, T_STANDS + 0.5,
           T_YOU + 0.5])
