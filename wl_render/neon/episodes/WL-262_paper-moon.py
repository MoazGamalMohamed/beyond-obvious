# -*- coding: utf-8 -*-
"""WL-262 "Fold This Paper 42 Times and It Touches the Moon" — Feb 17 2027, B slot.
RE-CUT of winner WL-102 (paper -> Moon): sharper cold open, front-loads the claim + the "but you can't"
twist in the first second. Neon kit episode.

Spine: hook (42 folds -> the Moon) -> twist (but you can't even fold 8 times) -> why (each fold doubles
the thickness) -> scale (10 folds ~10 cm, 30 folds clears space, 42 folds passes the Moon) -> reality (the
real record for one sheet is 12 folds) -> value (42 in theory vs 12 in reality is exponential growth).
Follow + UP NEXT. Source: exponential growth; Britney Gallivan (2002).
Standard paper ~0.1 mm; thickness after n folds = 0.1 mm x 2^n:
  10 folds -> 10.2 cm ; 20 -> 105 m ; 30 -> 107 km (past the 100 km Karman line) ; 42 -> 4.40e5 km.
Moon mean distance 3.844e5 km, so 42 folds (~4.4e5 km) overshoots it. Gallivan folded one sheet 12 times.
"""
SPEC = {
    "id": "WL-262", "slug": "paper-moon",
    "title": "Fold This Paper 42 Times and It Touches the Moon",
    "lines": [
        "Fold one sheet of paper forty-two times, and it would reach the Moon.",
        "But in real life, you can't even fold it eight times.",
        "Every fold doubles the thickness, and doubling grows savagely fast.",
        "Ten folds is a hand's width. Thirty folds already clears outer space.",
        "By forty-two, the stack is longer than the whole trip to the Moon.",
        "The real record for folding one sheet is just twelve.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Standard paper ~0.1 mm thick; folding n times gives thickness 0.1 mm x 2^n",
        "10 folds ~10 cm; 20 ~105 m; 30 ~107 km (past the 100 km Karman line into space)",
        "42 folds ~440,000 km; Moon mean distance 384,400 km, so 42 folds overshoots it",
        "Real-world record for folding a single sheet is 12 (Britney Gallivan, 2002) -- exponential growth",
    ],
    "next_tease": "WHY IS HELIUM RUNNING OUT?",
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
T_REACH = CW("reach", S[0], S[0] + 2.1)
T_CANT = CW("real", S[1], S[1] + 0.4)
T_DOUB = CW("doubles", S[2], S[2] + 0.9)
T_FAST = CW("fast", S[2], S[2] + 2.0)
T_HAND = CW("hand", S[3], S[3] + 0.9)
T_SPACE = CW("space", S[3], S[3] + 2.0)
T_STACK = CW("stack", S[4], S[4] + 1.2)
T_REC = CW("record", S[5], S[5] + 0.9)
T_TWELVE = CW("just", S[5], S[5] + 1.6)

PAPER = (236, 238, 245)
MOONC = (210, 225, 245)


# ------------------------------------------------------------------ local props
def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def moon_mark(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.6, MOONC, 0.16 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(MOONC, a)))
    for (dx, dy, cr) in ((0.3, -0.25, 0.16), (-0.35, 0.2, 0.12), (0.1, 0.35, 0.1)):
        c.drawCircle(x + dx * r, y + dy * r, cr * r, skia.Paint(AntiAlias=True, Color=col((170, 188, 212), a)))


def sheet_paper(c, x, y, w, t, a=1.0):
    h = w * 0.72
    rrect(c, x, y, w, h, 8, PAPER, a, True, 3, 0.4)
    for i in range(3):
        yy = y - h * 0.22 + i * h * 0.22
        stroke(c, line((x - w * 0.34, yy), (x + w * 0.34, yy)), (150, 160, 190), 2, a, 0.2)


def chip(c, x, y, label, value, t, a=1.0, hot=False):
    cc = GOLD if hot else WHITE
    rrect(c, x, y, 430, 92, 20, (40, 48, 86), 0.9 * a, True, 0, 0)
    rrect(c, x, y, 430, 92, 20, cc, a, False, 3, 0.5 if hot else 0.35)
    text(c, label, x - 120, y, 36, cc, a, wt_="Black")
    text(c, value, x + 118, y, 34, cc, a, wt_="ExtraBold")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_CANT, 14, 0.35), t):
        moon_mark(c, W / 2, 620, 96, t, seg(t, 0.1, 0.6))
        stroke(c, line((W / 2, 760), (W / 2, 1180)), GOLD, 4, seg(t, 0.3, 0.9), 0.4, dash=[12, 14])
        sheet_paper(c, W / 2, 1280, 220, t, seg(t, 0.2, 0.7))
        if t < T_CANT:
            text(c, "42 FOLDS", W / 2 + 150, 980, 44, GOLD, seg(t, 0.4, 0.8), wt_="Black", rot=-0.06)
        else:
            a2 = seg(t, T_CANT, T_CANT + 0.4)
            xx, yy, s = W / 2 - 160, 1280, 34
            stroke(c, line((xx - s, yy - s), (xx + s, yy + s)), RED, 9, a2, 0.6)
            stroke(c, line((xx - s, yy + s), (xx + s, yy - s)), RED, 9, a2, 0.6)
            text(c, "~7 FOLDS MAX", W / 2 - 150, 1380, 30, RED, a2, wt_="Black")
    cap(c, "FOLD 42 TIMES → THE MOON", t, 0.1, T_CANT - 0.08, 300, 72, WHITE)
    cap(c, "BUT YOU CAN'T FOLD IT 8 TIMES", t, T_CANT, S[2] - 0.08, 300, 62, GOLD)


def sc_why(c, t):
    stage(c, t, ground=False)
    # doubling bars: 1,2,4,8,16,32 (relative heights)
    base = 1240
    xs = [230, 370, 510, 650, 790, 930]
    hs = [40, 80, 160, 320, 560, 820]
    labs = ["1", "2", "4", "8", "16", "32"]
    for i, (bx, bh, lb) in enumerate(zip(xs, hs, labs)):
        g = seg(t, S[2] + 0.1 + i * 0.12, S[2] + 0.5 + i * 0.12)
        hh = bh * g
        rrect(c, bx, base - hh / 2, 96, max(4, hh), 10, GOLD, 0.9 * g, True, 0, 0)
        text(c, lb, bx, base - hh - 36, 32, WHITE, g, wt_="Black")
    if t >= T_DOUB:
        text(c, "×2 EACH FOLD", W / 2, 640, 48, GOLD, seg(t, T_DOUB, T_DOUB + 0.4), wt_="Black")
    cap(c, "EACH FOLD DOUBLES THE THICKNESS", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_scale(c, t):
    stage(c, t, ground=False)
    # four ascending milestone chips climbing toward the Moon
    moon_mark(c, W / 2, 470, 70, t, seg(t, T_STACK, T_STACK + 0.5))
    mil = [(230, 1300, "10 FOLDS", "10 cm", False),
           (470, 1110, "20 FOLDS", "105 m", False),
           (710, 920, "30 FOLDS", "107 km · SPACE", False),
           (820, 700, "42 FOLDS", "440,000 km", True)]
    cx = W / 2
    for i, (ty, yy, lab, val, hot) in enumerate(mil):
        g = seg(t, S[3] + 0.15 + i * 0.28, S[3] + 0.55 + i * 0.28)
        if i > 0:
            stroke(c, line((cx, mil[i - 1][1] - 46), (cx, yy + 46)), GOLD, 3, g, 0.3, dash=[8, 10])
        chip(c, cx, yy, lab, val, t, g, hot=hot)
    cap(c, "DOUBLING RACES PAST SPACE...", t, S[3], T_STACK - 0.08, 300, 60, WHITE)
    cap(c, "...AND PAST THE MOON", t, T_STACK, S[5] - 0.08, 300, 64, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    # theory 42 vs reality 12
    text(c, "42", W / 2 - 230, 860, 150, GOLD, seg(t, S[5] + 0.1, S[5] + 0.5), wt_="Black")
    text(c, "IN THEORY", W / 2 - 230, 980, 34, WHITE, seg(t, S[5] + 0.1, S[5] + 0.5), wt_="ExtraBold")
    text(c, "vs", W / 2, 860, 54, DIM, seg(t, T_REC - 0.2, T_REC + 0.2), wt_="Black")
    if t >= T_REC:
        a2 = seg(t, T_REC, T_REC + 0.4)
        text(c, "12", W / 2 + 230, 860, 150, WHITE, a2, wt_="Black")
        text(c, "IN REALITY", W / 2 + 230, 980, 34, WHITE, a2, wt_="ExtraBold")
    if t >= T_TWELVE:
        text(c, "GALLIVAN, 2002", W / 2 + 230, 1026, 26, DIM, seg(t, T_TWELVE, T_TWELVE + 0.4), wt_="ExtraBold")
        text(c, "THAT GAP IS EXPONENTIAL GROWTH", W / 2, 1180, 40, GOLD, seg(t, T_TWELVE, T_TWELVE + 0.4), wt_="Black")
    cap(c, "42 IN THEORY, 12 IN REALITY", t, S[5], S[6] - 0.02, 300, 62, WHITE)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_why), (S[3] - 0.04, sc_scale), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_CANT, "cut"), (S[2] - 0.04, "cut"), (T_DOUB, "ding"), (S[3] - 0.04, "cut"),
         (T_STACK, "whoosh"), (S[5] - 0.04, "cut"), (T_REC, "land"), (T_TWELVE, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_STACK - 0.4, T_STACK + 0.4), hush=(T_REC - 0.1, T_REC + 0.4),
    sheet=[T_REACH + 0.3, T_CANT + 0.4, S[2] + 0.3, T_DOUB + 0.4, S[3] + 0.4, T_STACK + 0.4,
           S[5] + 0.2, T_REC + 0.4, T_TWELVE + 0.4, END - 0.3])
