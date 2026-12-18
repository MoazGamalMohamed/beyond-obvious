# -*- coding: utf-8 -*-
"""WL-244 "What If You Unspooled All Your DNA?" — Feb 8 2027, B slot. Neon kit episode.

Spine: hook (each cell holds ~2 m of coiled DNA) -> fact (you are built from ~37 trillion cells) -> unspool every
strand end to end -> the thread would reach the Sun and back hundreds of times -> light itself would take days to
cross its length -> value (the whole blueprint of you, spun into one impossibly long thread). Follow + UP NEXT.
Numbers: 2 m/cell x ~3.7e13 cells = ~7.4e13 m ~= Sun round-trip (~3e11 m) x ~250; ~2.8 light-days.
"""
SPEC = {
    "id": "WL-244", "slug": "unspool-dna",
    "title": "What If You Unspooled All Your DNA?",
    "lines": [
        "Every cell in your body holds about two meters of DNA, wound up tight.",
        "And you are built from some thirty-seven trillion cells.",
        "Unspool every strand and tie them end to end.",
        "The thread would reach the Sun and back, hundreds of times over.",
        "Light itself would take days to travel its full length.",
        "The entire blueprint of you, spun into one impossibly long thread.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.30, 0.34],
    "speed": 1.00,
    "sources": [
        "Human diploid genome ~6.2 Gbp x 0.34 nm/bp ~= 2 m of DNA per nucleated cell",
        "~3.7e13 cells (Bianconi et al. 2013); 2 m x 3.7e13 = ~7.4e13 m",
        "Earth-Sun ~1.5e11 m, round trip ~3e11 m -> ~250 round trips; 7.4e13 m / c ~= 2.8 light-days",
    ],
    "next_tease": "WHY MARS HAS BLUE SUNSETS?",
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
T_CELL = CW("cell", S[0], S[0] + 0.4)
T_METERS = CW("meters", S[0], S[0] + 1.3)
T_TRIL = CW("trillion", S[1], S[1] + 1.3)
T_UNSP = CW("Unspool", S[2], S[2] + 0.3)
T_END = CW("end", S[2], S[2] + 1.6)
T_SUN = CW("Sun", S[3], S[3] + 0.6)
T_HUND = CW("hundreds", S[3], S[3] + 1.4)
T_LIGHT = CW("Light", S[4], S[4] + 0.3)
T_DAYS = CW("days", S[4], S[4] + 1.0)
T_BLUE = CW("blueprint", S[5], S[5] + 0.5)
T_THREAD = CW("thread", S[5], S[5] + 1.6)

HELIX = (120, 220, 170)
HELIX2 = (90, 200, 240)


# ------------------------------------------------------------------ local props
def cell(c, x, y, r, t, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (20, 44, 40), 0.7 * a); stroke(c, gl, HELIX, 5, a, 0.7)
    nuc = skia.Path(); nuc.addCircle(x, y, r * 0.42); fill(c, nuc, (26, 56, 60), 0.8 * a); stroke(c, nuc, HELIX2, 4, a, 0.7)


def helix(c, x0, y0, x1, y1, t, a=1.0, turns=4.0, amp=34.0, phase=0.0, rungs=True):
    """a double helix between two points: two phase-shifted strands + connecting rungs"""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    N = 90
    pts1, pts2 = [], []
    for i in range(N + 1):
        f = i / N; bx, by = x0 + dx * f, y0 + dy * f
        s1 = math.sin(f * turns * 2 * math.pi + phase); s2 = math.sin(f * turns * 2 * math.pi + phase + math.pi)
        pts1.append((bx + nx * amp * s1, by + ny * amp * s1))
        pts2.append((bx + nx * amp * s2, by + ny * amp * s2))
    def strand(pts, color):
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        stroke(c, p, color, 5, a, 0.85)
    strand(pts1, HELIX); strand(pts2, HELIX2)
    if rungs:
        for i in range(0, N + 1, 6):
            stroke(c, line(pts1[i], pts2[i]), WHITE, 3, 0.6 * a, 0.5)


def sun_disc(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.5, GOLD, 0.25 * a)
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (255, 190, 70), 0.95 * a); stroke(c, gl, GOLD, 5, a, 0.9)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_METERS, 12, 0.3), t):
        cz = 1 - seg(t, T_CELL, T_CELL + 0.6)                      # cell zooms away, helix unwinds
        if cz > 0: cell(c, W / 2, 1040, 300 * (0.6 + 0.4 * cz), t, cz)
        hk = seg(t, T_CELL + 0.2, T_METERS + 0.4)
        if hk > 0:
            helix(c, W / 2, 1400, W / 2, 680, t, hk, turns=5, amp=70)
            text(c, "2 m OF DNA", W / 2 + 230, 1040, 54, HELIX, seg(t, T_METERS, T_METERS + 0.4), wt_="Black")
            text(c, "PER CELL", W / 2 + 230, 1100, 40, DIM, seg(t, T_METERS + 0.1, T_METERS + 0.5), wt_="ExtraBold")
    cap(c, "EACH CELL: 2 METERS OF DNA", t, S[0] + 0.1, S[1] - 0.08, 300, 78, HELIX)


def sc_count(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_TRIL, 14, 0.35), t):
        rs = np.random.RandomState(1)                             # a field of cells
        nshow = int(60 * seg(t, S[1], T_TRIL + 0.3))
        for i in range(nshow):
            px = 120 + rs.uniform(0, W - 240); py = 760 + rs.uniform(0, 760)
            cell(c, px, py, 34, t, 0.7)
        if t >= T_TRIL:
            box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 300, 540, 600, 180), 20, 20)
            p = skia.Path(); p.addRRect(box); fill(c, p, (10, 24, 30), 0.9); stroke(c, p, HELIX2, 5, seg(t, T_TRIL, T_TRIL + 0.4), 0.85)
            text(c, "37 TRILLION", W / 2, 610, 76, HELIX2, seg(t, T_TRIL, T_TRIL + 0.4), wt_="Black")
            text(c, "3.7 × 10¹³ CELLS", W / 2, 680, 48, DIM, seg(t, T_TRIL + 0.1, T_TRIL + 0.5), wt_="ExtraBold")
    cap(c, "YOU HAVE 37 TRILLION CELLS", t, S[1], S[2] - 0.08, 300, 78, HELIX2)


def sc_reach(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[2], S[4]), W / 2, 980, punch(t, T_SUN, 12, 0.3) + punch(t, T_HUND, 14, 0.35), t):
        ex, sx, y = 170, W - 150, 980
        globe_tiny(c, ex, y, 44, t, 1.0)
        sun_disc(c, sx, 760, 70, t, 1.0)
        bk = seg(t, T_SUN, T_HUND + 0.4)                          # the strand zig-zags Earth<->Sun, many passes
        if bk > 0:
            p = skia.Path(); p.moveTo(ex, y); npass = 7
            for i in range(1, npass + 1):
                tx = sx if i % 2 else ex; ty = 760 if i % 2 else y
                p.lineTo(tx, ty - (i * 26) * (1 if i % 2 == 0 else 0.6))
            stroke(c, p, HELIX, 4, bk, 0.8)
        if t >= T_HUND:
            text(c, "SUN & BACK × HUNDREDS", W / 2, 1360, 56, GOLD, seg(t, T_HUND, T_HUND + 0.4), wt_="Black")
    cap(c, "UNSPOOLED, END TO END", t, S[2], T_HUND - 0.1, 300, 84, HELIX)
    cap(c, "IT REACHES THE SUN, AGAIN AND AGAIN", t, T_HUND, S[4] - 0.08, 300, 60, GOLD)


def globe_tiny(c, x, y, r, t, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 40, 70), 0.9 * a); stroke(c, gl, (70, 150, 210), 4, a, 0.85)
    land = skia.Path(); land.addOval(skia.Rect.MakeLTRB(x - r * 0.6, y - r * 0.3, x, y + r * 0.3))
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True); fill(c, land, (60, 150, 110), 0.6 * a); c.restore()


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[4], END), W / 2, 980, punch(t, T_THREAD, 14, 0.3), t):
        helix(c, 300, 1440, 780, 640, t, 1.0, turns=6, amp=46, phase=t * 1.2)
        if t >= T_LIGHT:
            text(c, "LIGHT: ~3 DAYS TO CROSS", W / 2, 700, 50, GOLD,
                 seg(t, T_LIGHT, T_LIGHT + 0.4) * (1 - seg(t, S[5], S[5] + 0.3)), wt_="ExtraBold")
    cap(c, "LIGHT TAKES DAYS TO CROSS IT", t, S[4], T_THREAD - 0.1, 300, 72, HELIX2)
    cap(c, "THE WHOLE BLUEPRINT OF YOU", t, T_THREAD, T_NEXT - 0.1 if TEASE else END, 300, 76, HELIX)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_count), (S[2] - 0.04, sc_reach), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_METERS, "ding"), (S[1] - 0.04, "cut"), (T_TRIL, "land"), (S[2] - 0.04, "cut"),
         (T_HUND, "ding"), (S[4] - 0.04, "cut"), (T_THREAD, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_SUN, T_HUND), hush=(T_TRIL - 0.1, T_TRIL + 0.4),
    sheet=[0.0, T_METERS + 0.4, S[1] + 0.3, T_TRIL + 0.4, S[2] + 0.3, T_SUN + 0.4, T_HUND + 0.4,
           S[4] + 0.3, T_THREAD + 0.4])
