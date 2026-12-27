# -*- coding: utf-8 -*-
"""WL-397 "Why Is the Sunlight on Your Face Thousands of Years Old?" -- Apr 26 2027, A slot (W). Neon kit episode.

Spine: hook (sunlight reaches you in 8 min, but its energy set off up to 170,000 years ago) -> made in the core
(hydrogen -> helium) -> the inside is so dense light can't fly straight: it random-walks -> ~10,000-170,000 years
to the surface (NASA) -> free at the surface, 8 min 20 s to Earth -> it began before the first cities.
Simplification noted: the energy is absorbed and re-emitted many times (it is not one photon), so the voice says
"its energy" in the hook; "light ... bounces" is the standard teaching picture.
"""
SPEC = {
    "id": "WL-397", "slug": "sunlight-age",
    "title": "Why Is the Sunlight on Your Face Thousands of Years Old? ☀️",
    "lines": ["Sunlight takes 8 minutes to reach your face. But its energy began the trip up to 170,000 years ago.",
              "It's made in the Sun's core, where hydrogen fuses into helium.",
              "But the inside is so packed, light can't fly straight. It bounces from particle to particle, in random directions.",
              "Zigzagging out this way takes about 10,000 to 170,000 years.",
              "Only at the surface does it break free, and cross space in 8 minutes and 20 seconds.",
              "So the warmth on your face began its journey before the first cities were built.",
              "Follow for a new what if, every day."],
    "gaps": [0.26, 0.24, 0.24, 0.26, 0.24, 0.26],
    "speed": 1.04,
    "sources": ["Energy from the core takes ~10,000 to 170,000 years to reach the photosphere (NASA, 'Sun: Facts' / Goddard 'Ask an astrophysicist'), then 8 min 20 s (1 AU / c = 499 s) to Earth - checked Dec 21 2026",
                "Core fusion: hydrogen -> helium (proton-proton chain), NASA",
                "First cities (e.g. Uruk) ~6,000 years ago; even the shortest estimate, 10,000 years, is older"],
    "next_tease": "WHAT IF AN ASTEROID FLEW BELOW OUR SATELLITES?",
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


T_8 = CW("8", S[0], S[0] + 1.0)
T_ENERGY = CW("energy", S[0], S[0] + 3.3)
T_170 = CW("170", S[0], S[0] + 5.2)
T_CORE = CW("core", S[1], S[1] + 1.4)
T_HYD = CW("hydrogen", S[1], S[1] + 2.0)
T_HEL = CW("helium", S[1], S[1] + 3.2)
T_PACK = CW("packed", S[2], S[2] + 1.0)
T_STR = CW("straight", S[2], S[2] + 2.4)
T_BOUN = CW("bounces", S[2], S[2] + 3.2)
T_RAND = CW("random", S[2], S[2] + 5.6)
T_ZIG = CW("zig", S[3], S[3] + 0.1)
T_10K = CW("10", S[3], S[3] + 2.4)
T_170B = CW("170", S[3] + 2.0, S[3] + 3.4)
T_SURF = CW("surface", S[4], S[4] + 1.0)
T_FREE = CW("free", S[4], S[4] + 1.8)
T_820 = CW("8", S[4], S[4] + 3.4)
T_WARM = CW("warmth", S[5], S[5] + 0.5)
T_CIT = CW("cities", S[5], S[5] + 3.8)

SUN = (255, 170, 50); CORE = (255, 240, 170); RAD = (255, 120, 40); PHO = (255, 250, 220)
SX, SY, SR = W / 2, 1020, 420


def space(c, t):
    stage(c, t, ground=False)


def sun_cut(c, t, x=SX, y=SY, r=SR, a=1.0):
    """the Sun cut open: core, radiative zone (dense), convective zone (boiling cells), photosphere rim"""
    glow_blob(c, x, y, r * 1.8, SUN, 0.30 * a)
    fill(c, circle(x, y, r), (120, 40, 10), 0.9 * a)
    fill(c, circle(x, y, r * 0.98), RAD, 0.30 * a)
    for k in range(18):                                                 # convection cells in the outer 30%
        ang = k / 18 * 2 * math.pi + t * 0.05
        cx, cy = x + math.cos(ang) * r * 0.85, y + math.sin(ang) * r * 0.85
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(cx - r * 0.12, cy - r * 0.12, cx + r * 0.12, cy + r * 0.12), (t * 60 + k * 40) % 360, 250)
        stroke(c, p, SUN, 3, 0.55 * a, 0.4)
    stroke(c, circle(x, y, r * 0.70), SUN, 3, 0.5 * a, 0.3, dash=[10, 10], phase=-t * 20)
    glow_blob(c, x, y, r * 0.42, CORE, 0.8 * a)
    fill(c, circle(x, y, r * 0.25), CORE, 0.85 * a)
    stroke(c, circle(x, y, r), SUN, 7, a, 1.2)


def _walk(seed=5, step=20.0, R=1.0):
    rs = np.random.RandomState(seed); p = [(0.0, 0.0)]
    while math.hypot(*p[-1]) < R:
        ang = rs.uniform(0, 2 * math.pi); p.append((p[-1][0] + math.cos(ang) * step, p[-1][1] + math.sin(ang) * step))
    return p


WALK_BIG = _walk(13, 30.0, SR)                                         # core -> surface on the cut-away Sun
WALK_MAC = _walk(3, 70.0, 1e9 if False else 520)                       # the macro view (a few dozen steps)


def path_upto(pts, k, ox, oy, s=1.0):
    n = max(2, int(len(pts) * clamp(k)))
    p = skia.Path(); p.moveTo(ox + pts[0][0] * s, oy + pts[0][1] * s)
    for x, y in pts[1:n]: p.lineTo(ox + x * s, oy + y * s)
    return p, (ox + pts[n - 1][0] * s, oy + pts[n - 1][1] * s)


def sc_hook(c, t):
    space(c, t)
    sun_cut(c, t, 250, 1020, 300)
    watt(c, 880, 1240, 0.9, t, look=-1.0)
    ray = line((560, 1000), (820, 960))
    stroke(c, ray, PHO, 6, 1.0, 1.2, dash=[26, 18], phase=-t * 160)
    text(c, "8 MIN", 700, 900, 64, CYAN, 1.0)
    k = seg(t, T_ENERGY, T_170 + 0.3)
    if t >= T_ENERGY:
        p, e = path_upto(WALK_BIG, k * 0.98, 250, 1020, 300 / SR)
        stroke(c, p, GOLD, 3, 0.9, 0.8)
        fill(c, circle(*e, 8), PHO, 1.0)
    text(c, "UP TO 170,000 YEARS", 330, 1430, 60, GOLD, seg(t, T_170, T_170 + 0.3))
    cap(c, "YOUR SUNLIGHT IS ANCIENT", t, -1.0, S[1] - 0.06, 320, 80, WHITE)


def sc_core(c, t):
    space(c, t)
    z = lerp(1.0, 1.15, smooth(seg(t, S[1], S[1] + 1.2)))
    with cam(c, z, SX, SY, 0, t):
        sun_cut(c, t)
        for i in range(6):                                              # nuclei bumping in the core
            ang = t * (1.4 + i * 0.3) + i
            hx, hy = SX + math.cos(ang) * 60, SY + math.sin(ang * 1.3) * 60
            fill(c, circle(hx, hy, 10), WHITE, 0.9)
    k = seg(t, T_HYD, T_HEL + 0.3)
    text(c, "CORE: 15 MILLION °C", W / 2, 1650, 48, CORE, seg(t, T_CORE, T_CORE + 0.3)) if False else None
    text(c, "HYDROGEN  →  HELIUM", W / 2, 1650, 60, CORE, seg(t, T_HYD, T_HYD + 0.3))
    text(c, "THE CORE", W / 2, 1150, 52, GOLD, seg(t, T_CORE, T_CORE + 0.3), wt_="ExtraBold")
    cap(c, "MADE IN THE CORE", t, S[1], S[2] - 0.06, 320, 100, GOLD)


_DOTS = np.random.RandomState(9).rand(170, 2)


def sc_walk(c, t):
    """macro view inside the Sun: a crowd of particles, the light zigzags between them"""
    space(c, t)
    sh = skia.GradientShader.MakeRadial((W / 2, 1050), 900, [col((120, 40, 12)), col((40, 10, 4))])
    c.drawRect(skia.Rect.MakeLTRB(0, 520, W, 1620), skia.Paint(Shader=sh))
    for i, (x, y) in enumerate(_DOTS):
        xx = 40 + x * (W - 80) + 4 * math.sin(t * 7 + i); yy = 560 + y * 1020 + 4 * math.cos(t * 6 + i)
        fill(c, circle(xx, yy, 9), RAD, 0.75)
    k = seg(t, T_STR - 0.2, S[3] - 0.1)
    p, e = path_upto(WALK_MAC, k, W / 2, 1080, 0.9)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 520, W, 1620))
    stroke(c, p, PHO, 5, 1.0, 1.1)
    fill(c, circle(*e, 14), PHO, 1.0); glow_blob(c, e[0], e[1], 80, PHO, 0.7)
    if t < T_STR:                                                       # the straight dream path, struck out
        stroke(c, line((W / 2, 1080), (W - 60, 600)), CYAN, 5, 0.8, 0.8, dash=[20, 14])
    c.restore()
    if T_STR <= t < T_STR + 1.0:
        xmark = N.xmark if hasattr(N, "xmark") else None
        if xmark: xmark(c, 800, 780, 60, seg(t, T_STR, T_STR + 0.3), 1 - seg(t, T_STR + 0.7, T_STR + 1.0))
    stroke(c, poly((0, 520), (W, 520), (W, 1620), (0, 1620)), SUN, 4, 0.6, 0.5)
    text(c, "INSIDE THE SUN (ZOOMED IN)", W / 2, 1690, 40, DIM, 1.0, wt_="ExtraBold")
    cap(c, "IT CAN'T FLY STRAIGHT", t, S[2], T_BOUN - 0.05, 320, 84, WHITE)
    cap(c, "BOUNCE, BOUNCE, BOUNCE", t, T_BOUN, S[3] - 0.06, 320, 84, GOLD)


def sc_years(c, t):
    space(c, t)
    sun_cut(c, t)
    k = seg(t, S[3] - 0.04, S[4] - 0.2)
    p, e = path_upto(WALK_BIG, k, SX, SY)
    stroke(c, p, PHO, 3, 0.95, 0.8)
    fill(c, circle(*e, 9), PHO, 1.0)
    yrs = int(lerp(0, 170000, ein(k) * 0.4 + k * 0.6) / 1000) * 1000
    text(c, "{:,} YEARS...".format(yrs) if t < T_170B else "UP TO 170,000 YEARS", W / 2, 1560, 72, GOLD, 1.0)
    text(c, "ABOUT 10,000 TO 170,000 YEARS", W / 2, 1660, 46, WHITE, seg(t, T_170B, T_170B + 0.3), wt_="ExtraBold")
    cap(c, "CORE TO SURFACE", t, S[3], S[4] - 0.06, 320, 100, WHITE)


def sc_free(c, t):
    space(c, t)
    x0, x1, y = 220, 860, 1000
    sun_cut(c, t, x0 - 260, y, 330)
    fill(c, circle(x1, y, 26), (80, 150, 255), 1.0); stroke(c, circle(x1, y, 26), CYAN, 4, 1, 0.8)
    text(c, "EARTH", x1, y + 80, 40, CYAN, 1.0, wt_="ExtraBold")
    k = seg(t, T_FREE, T_820 + 1.2)
    if t >= T_FREE - 0.3:
        stroke(c, line((x0 + 70, y), (lerp(x0 + 70, x1 - 30, k), y)), PHO, 7, 1.0, 1.4)
        fill(c, circle(lerp(x0 + 70, x1 - 30, k), y, 12), PHO, 1.0)
    sec = int(500 * k)
    text(c, "%d MIN %02d S" % (sec // 60, sec % 60), W / 2 + 120, 1260, 80, CYAN, seg(t, T_FREE - 0.2, T_FREE + 0.1))
    text(c, "NOTHING IN THE WAY", W / 2 + 120, 1360, 40, WHITE, seg(t, T_FREE, T_FREE + 0.3), wt_="ExtraBold")
    cap(c, "FREE AT LAST", t, S[4], S[5] - 0.06, 320, 104, CYAN)


def sc_cities(c, t):
    """a timeline from 170,000 years ago to today: your sunlight set off before the first cities"""
    space(c, t)
    y = 1100; x0, x1 = 90, 990
    xs = lambda ya: x1 - (x1 - x0) * ya / 170000.0
    k = seg(t, S[5], S[5] + 0.8)
    stroke(c, line((x0, y), (lerp(x0, x1, eout(k)), y)), DIM, 6, 1.0, 0.6)
    for ya, lab, cl, lx, ly in ((170000, "170,000 YEARS AGO", GOLD, 230, y + 70), (10000, "10,000 YEARS AGO", GOLD, 780, y + 140), (0, "TODAY", WHITE, 960, y + 70)):
        a = seg(t, S[5] + 0.3, S[5] + 0.7)
        stroke(c, line((xs(ya), y - 22), (xs(ya), y + 22)), cl, 5, a, 0.8)
        text(c, lab, lx, ly, 40, cl, a, wt_="ExtraBold")
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(xs(170000), y - 14, xs(10000), y + 14))
    fill(c, p, GOLD, 0.35 * seg(t, S[5] + 0.3, S[5] + 0.7))
    text(c, "YOUR SUNLIGHT SET OFF", (xs(170000) + xs(10000)) / 2, y - 140, 48, GOLD, seg(t, T_WARM, T_WARM + 0.3))
    if t >= T_CIT - 0.2:
        xc = xs(6000)
        stroke(c, line((xc, y - 30), (xc, y - 220)), CYAN, 5, seg(t, T_CIT - 0.2, T_CIT), 0.8)
        for j, (bw, bh) in enumerate(((20, 60), (26, 90), (18, 50))):       # tiny city skyline
            bx = xc - 60 + j * 30
            stroke(c, poly((bx, y - 220), (bx, y - 220 - bh), (bx + bw, y - 220 - bh), (bx + bw, y - 220)), CYAN, 3, seg(t, T_CIT - 0.2, T_CIT), 0.6)
        text(c, "FIRST CITIES", xc - 120, y - 360, 44, CYAN, seg(t, T_CIT - 0.2, T_CIT + 0.1))
    watt(c, 820, 1660, 0.8, t, look=-0.6)
    glow_blob(c, 820, 1460, 260, SUN, 0.25)
    cap(c, "OLDER THAN CITIES", t, S[5], S[6] - 0.06, 320, 100, WHITE)


def sc_follow(c, t):
    space(c, t)
    sun_cut(c, t, W / 2, 900, 300)
    p, e = path_upto(WALK_BIG, 1.0, W / 2, 900, 300 / SR); stroke(c, p, PHO, 2.5, 0.7, 0.6)
    watt(c, W / 2, 1700, 0.8, t, look=0.0)
    cap(c, "ANCIENT LIGHT, ON YOUR FACE", t, S[6], END, 320, 72, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_core), (S[2] - 0.04, sc_walk), (S[3] - 0.04, sc_years),
          (S[4] - 0.04, sc_free), (S[5] - 0.04, sc_cities), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_170, "ding"), (S[1] - 0.04, "cut"), (T_HEL, "ding2"), (S[2] - 0.04, "cut"),
                   (T_STR, "no"), (S[3] - 0.04, "cut"), (T_170B, "land"), (S[4] - 0.04, "cut"), (T_FREE, "pick"),
                   (S[5] - 0.04, "cut"), (T_CIT, "ding"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "F"), (S[2], S[3], "Am"), (S[3], S[4], "Dm"), (S[4], S[5], "G"), (S[5], S[6], "C"), (S[6], END + 1, "F")],
    riser=(T_10K - 0.2, T_170B), hush=(T_STR - 0.1, T_STR + 0.5),
    sheet=[0.0, T_170 + 0.6, T_CORE + 0.6, T_HEL + 0.5, T_PACK, T_STR + 0.4, T_RAND + 0.5, T_10K + 0.3, T_170B + 0.6,
           T_FREE + 0.4, T_820 + 1.0, T_WARM + 0.5, T_CIT + 0.6, S[6] + 0.6])
