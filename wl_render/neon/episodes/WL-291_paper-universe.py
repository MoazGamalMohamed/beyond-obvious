# -*- coding: utf-8 -*-
"""WL-291 "Why 103 Paper Folds Cross the Whole Universe" — Mar 4 2027, A slot. Neon kit episode.
SEQUEL to winner WL-102 (paper folded to the Moon): same angle (doubling), new fact (103 folds > universe).

Spine: hook (fold paper 103 times and it's thicker than the observable universe) -> rule (every fold doubles
the thickness) -> ladder (7 folds = a notebook, 23 = a kilometre) -> 42 = past the Moon, 51 = past the Sun ->
83 = across the Milky Way: exponential growth -> value (the real record: 12 folds, Britney Gallivan, 2002).
Follow + UP NEXT.
Numbers (paper 0.1 mm = 10^-4 m; thickness = 10^-4 x 2^n m): n=7 -> 12.8 mm; n=23 -> 0.84 km;
n=42 -> 4.4 x 10^8 m > Moon 3.84 x 10^8 m; n=51 -> 2.3 x 10^11 m > Sun 1.5 x 10^11 m;
n=83 -> 9.7 x 10^20 m ~ 102,000 ly > Milky Way ~10^5 ly; n=103 -> 1.0 x 10^27 m > observable universe
diameter ~8.8 x 10^26 m (93 billion ly). Britney Gallivan folded paper 12 times in 2002 and derived the
folding-limit equation.
"""
SPEC = {
    "id": "WL-291", "slug": "paper-universe",
    "title": "Why 103 Paper Folds Cross the Whole Universe",
    "lines": [
        "Fold a sheet of paper 103 times, and it would be thicker than the observable universe.",
        "Every fold doubles the thickness.",
        "Seven folds, a notebook. Twenty three, a kilometre.",
        "Forty two, past the Moon. Fifty one, past the Sun.",
        "Eighty three, across the Milky Way. That's exponential growth.",
        "The real world record? Just twelve folds, by a student named Britney Gallivan.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.32, 0.32, 0.34, 0.34, 0.32, 0.32],
    "speed": 1.08,
    "sources": [
        "Paper ~0.1 mm; thickness after n folds = 0.1 mm x 2^n",
        "2^42 x 0.1 mm = 4.4 x 10^8 m > Earth-Moon 3.84 x 10^8 m; 2^51 x 0.1 mm = 2.3 x 10^11 m > 1 AU",
        "2^83 x 0.1 mm ~ 10^5 light-years (Milky Way); 2^103 x 0.1 mm = 1.0 x 10^27 m > universe ~8.8 x 10^26 m",
        "Britney Gallivan (2002): 12 folds; derived the paper-folding limit equation",
    ],
    "next_tease": "WHAT IF YOU SPUN A BUCKET OF WATER OVER YOUR HEAD?",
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


T_UNIV = CW("observable", S[0], S[0] + 3.4)
T_DOUBLE = CW("doubles", S[1], S[1] + 0.8)
T_NOTE = CW("notebook", S[2], S[2] + 0.8)
T_KM = CW("kilomet", S[2], S[2] + 2.6)
T_MOON = CW("moon", S[3], S[3] + 1.0)
T_SUN = CW("sun", S[3], S[3] + 2.6)
T_MILKY = CW("milky", S[4], S[4] + 1.2)
T_EXP = CW("exponential", S[4], S[4] + 2.6)
T_TWELVE = CW("12", S[5], S[5] + 1.6)
T_BRIT = CW("brit", S[5], S[5] + 3.0)

PAPER = (240, 236, 220)

# milestone ladder (folds, label, scientific thickness, color)
LADDER = [(7, "NOTEBOOK", "1.3 × 10⁻² m", WHITE), (23, "1 KILOMETRE", "8.4 × 10² m", WHITE),
          (42, "PAST THE MOON", "4.4 × 10⁸ m", CYAN), (51, "PAST THE SUN", "2.3 × 10¹¹ m", GOLD),
          (83, "THE MILKY WAY", "9.7 × 10²⁰ m", PINK), (103, "> THE UNIVERSE", "1.0 × 10²⁷ m", RED)]


def stack(c, x, base, n, a=1.0, maxh=900):
    """a paper stack whose drawn height grows with the fold count (log scale)"""
    h = 20 + maxh * (n / 103.0)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - 90, base - h, x + 90, base))
    fill(c, p, PAPER, 0.85 * a); stroke(c, p, WHITE, 3, a, 0.4)
    lines = int(min(40, h / 22))
    for i in range(lines):
        y = base - h + (i + 1) * h / (lines + 1)
        stroke(c, line((x - 90, y), (x + 90, y)), (180, 175, 160), 2, a, 0.0)


def sc_hook(c, t):
    stage(c, t, ground=False)
    # a single sheet beside a galaxy swirl hint
    sheet = skia.Path(); sheet.addRect(skia.Rect.MakeXYWH(220, 820, 300, 400))
    fill(c, sheet, PAPER, 1.0); stroke(c, sheet, WHITE, 3, 1.0, 0.4)
    text(c, "×103 FOLDS", 370, 1300, 50, GOLD, 1.0, wt_="Black")
    for i in range(70):
        ang = i * 0.35 + t * 0.4
        r = 10 + i * 3.2
        x, y = 790 + r * math.cos(ang), 1000 + 0.55 * r * math.sin(ang)
        c.drawCircle(x, y, 3 + (i % 3), skia.Paint(AntiAlias=True, Color=col((200, 180, 255), 0.8 - i / 120.0)))
    glow_blob(c, 790, 1000, 160, (180, 150, 255), 0.4)
    if t >= T_UNIV:
        text(c, "> THE UNIVERSE", W / 2, 1480, 84, RED, seg(t, T_UNIV, T_UNIV + 0.3), 0.8 + 0.2 * back(seg(t, T_UNIV, T_UNIV + 0.3)))
    cap(c, "103 FOLDS", t, 0.0, S[1] - 0.08, 300, 100, WHITE)


def sc_double(c, t):
    stage(c, t, ground=False)
    n = 1 + int(max(0.0, t - S[1]) / 0.45)
    n = min(n, 5)
    for i in range(n):
        h = 30 * (2 ** i)
        x = 160 + i * 190
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - 60, 1350 - min(h, 900), x + 60, 1350))
        fill(c, p, PAPER, 0.85); stroke(c, p, WHITE, 3, 1.0, 0.4)
        text(c, "×%d" % (2 ** i), x, 1420, 40, GOLD, 1.0, wt_="Black")
    if t >= T_DOUBLE:
        text(c, "EACH FOLD = ×2", W / 2, 640, 80, GOLD, seg(t, T_DOUBLE, T_DOUBLE + 0.3), wt_="Black")
    cap(c, "EVERY FOLD DOUBLES", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def ladder(c, t, upto_t):
    """vertical log ladder; rungs light up at their cue times"""
    stack_n = 0
    for i, ((n, lab, sci, cc), tt) in enumerate(zip(LADDER, upto_t)):
        y = 1620 - i * 165
        g = seg(t, tt, tt + 0.35) if t >= tt else 0.0
        stroke(c, line((300, y), (980, y)), cc, 3, 0.25 + 0.75 * g, 0.4 * g)
        text(c, "%d" % n, 360, y - 40, 54, cc, 0.3 + 0.7 * g, wt_="Black")
        text(c, lab, 680, y - 62, 40, cc, g, wt_="Black")
        text(c, sci, 680, y - 20, 36, WHITE, g, wt_="ExtraBold")
        if g > 0:
            stack_n = n
    stack(c, 170, 1620, stack_n, 1.0, 850)
    text(c, "FOLDS  (LOG SCALE)", 450, 1680, 28, DIM, 1.0, wt_="ExtraBold")


def sc_ladder(c, t):
    stage(c, t, ground=False)
    times = [T_NOTE, T_KM, T_MOON, T_SUN, T_MILKY, 1e9]
    ladder(c, t, times)
    cap(c, "WATCH IT EXPLODE", t, S[2], S[4] - 0.08, 300, 72, WHITE)


def sc_exp(c, t):
    stage(c, t, ground=False)
    times = [S[2], S[2], S[3], S[3], T_MILKY, T_EXP + 0.4]
    ladder(c, t, times)
    if t >= T_EXP:
        text(c, "EXPONENTIAL GROWTH", W / 2, 560, 60, GOLD, seg(t, T_EXP, T_EXP + 0.3), wt_="Black")
    cap(c, "DOUBLING BEATS ADDING", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_record(c, t):
    stage(c, t, ground=False)
    g = seg(t, S[5], S[5] + 0.4)
    # a real folded wad: 12 layers stepping
    for i in range(12):
        w = 520 - i * 30
        y = 1250 - i * 26
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(W / 2 - w / 2, y - 22, w, 24), 6, 6)
        fill(c, p, PAPER, 0.9 * g); stroke(c, p, (200, 195, 180), 2, g, 0.0)
    if t >= T_TWELVE:
        text(c, "RECORD: 12 FOLDS", W / 2, 720, 76, GOLD, seg(t, T_TWELVE, T_TWELVE + 0.3), 0.8 + 0.2 * back(seg(t, T_TWELVE, T_TWELVE + 0.3)))
    if t >= T_BRIT:
        text(c, "BRITNEY GALLIVAN, 2002", W / 2, 1420, 46, WHITE, seg(t, T_BRIT, T_BRIT + 0.4), wt_="Black")
    cap(c, "REALITY CHECK", t, S[5], S[6] - 0.02, 300, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_double), (S[2] - 0.04, sc_ladder), (S[4] - 0.04, sc_exp),
          (S[5] - 0.04, sc_record)]


def cues():
    c = [(0.02, "open"), (T_UNIV, "drop"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_NOTE, "pick"),
         (T_KM, "pick"), (T_MOON, "ding"), (T_SUN, "ding2"), (S[4] - 0.04, "cut"), (T_EXP, "land"),
         (S[5] - 0.04, "cut"), (T_TWELVE, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "C"), (S[2], S[4], "F"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_MILKY - 0.6, T_EXP + 0.2), hush=(T_TWELVE - 0.1, T_TWELVE + 0.4),
    sheet=[0.06, T_UNIV + 0.5, T_DOUBLE + 1.0, T_KM + 0.5, T_SUN + 0.5, T_EXP + 0.6, T_BRIT + 0.6])
