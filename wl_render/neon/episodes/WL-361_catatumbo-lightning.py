# -*- coding: utf-8 -*-
"""WL-361 "Why Does Lightning Strike This Lake 260 Nights a Year?" -- Apr 08 2027, A slot. Neon kit episode.

Spine: hook (one lake in Venezuela: lightning on up to 260 nights a year) -> up to ~28 flashes a minute ->
satellites: Earth's lightning capital, ~230 flashes per km2 per year -> why: warm wet air over the lake, walled in
by the Andes -> at night cool mountain winds slide down and push that air up into storms -> sailors called it a
lighthouse. Slate range "230-250" -> the satellite figure is 232.5 (Albrecht 2016), voiced as "about 230".
"""
SPEC = {
    "id": "WL-361", "slug": "catatumbo-lightning",
    "title": "Why Does Lightning Strike This Lake 260 Nights a Year? ⚡",
    "lines": ["Lightning flashes over one lake in Venezuela on up to two hundred and sixty nights a year.",
              "On a big night, there can be about twenty-eight flashes every minute.",
              "Satellites call it Earth's lightning capital: about two hundred and thirty flashes per square kilometer, every year.",
              "Why there? The lake keeps the air warm and wet, and the Andes mountains wall it in.",
              "At night, cool mountain winds slide down and shove that warm air up into storm clouds.",
              "Sailors once steered by its glow, and called it a lighthouse.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Catatumbo lightning, Lake Maracaibo, Venezuela: storms on up to ~260 nights a year, up to ~28 flashes a minute (Guinness World Records; Burgos et al.)",
                "Highest lightning density on Earth, 232.52 flashes/km2/yr, from 16 yr of TRMM LIS data (Albrecht et al. 2016, BAMS)",
                "Mechanism: nocturnal katabatic/land-breeze flow off the Andes and Perija ranges converges over the warm lake, forcing moist air up (Albrecht 2016; NASA Earth Observatory)",
                "Known to sailors as the 'Lighthouse of Maracaibo'"],
    "next_tease": "COULD A WHALE ACTUALLY SWALLOW YOU?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_VEN = CW("venezuela", S[0], S[0] + 1.9)
T_260 = CW("260", S[0], S[0] + 3.4)
T_BIG = CW("big", S[1], S[1] + 0.2)
T_28 = CW("28", S[1], S[1] + 1.6)
T_MIN = CW("minute", S[1], S[1] + 3.1)
T_SAT = CW("satellites", S[2], S[2])
T_CAP = CW("capital", S[2], S[2] + 1.8)
T_230 = CW("230", S[2], S[2] + 3.1)
T_SQ = CW("square", S[2], S[2] + 5.1)
T_LAKE = CW("lake", S[3], S[3] + 0.8)
T_WARM = CW("warm", S[3], S[3] + 1.7)
T_ANDES = CW("andes", S[3], S[3] + 3.3)
T_NIGHT = CW("night", S[4], S[4] + 0.1)
T_SLIDE = CW("slide", S[4], S[4] + 1.4)
T_SHOVE = CW("shove", S[4], S[4] + 2.7)
T_STORM = CW("storm", S[4], S[4] + 4.2)
T_SAIL = CW("sailors", S[5], S[5])
T_GLOW = CW("glow", S[5], S[5] + 1.4)
T_LIGHT = CW("lighthouse", S[5], S[5] + 2.7)

VIO = (190, 140, 255)
BOLT = (225, 200, 255)
WARM = (255, 150, 70)


def zap(c, x0, y0, x1, y1, grow, a, seed=3, color=BOLT, w=10):
    """a branching lightning bolt that grows from the cloud down"""
    if a <= 0.003 or grow <= 0: return
    p = N.bolt_path(x0, y0, x1, y1, seed)
    stroke(c, p, color, w, a, 1.6, trim=(0, grow))
    b2 = N.bolt_path(lerp(x0, x1, .42), lerp(y0, y1, .42), x1 + 150, lerp(y0, y1, .8), seed + 5, 30, 5)
    stroke(c, b2, color, w * 0.5, a * 0.8 * seg(grow, 0.5, 1), 1.2, trim=(0, max(0.003, seg(grow, 0.45, 1))))


def flashes(t, rate, seed=1):
    """deterministic flash schedule: (t0, x, seed) for flashes active near t"""
    rs = np.random.RandomState(seed); out = []; tt = -1.0
    while tt < t + 0.1:
        tt += rs.exponential(1.0 / rate); x = rs.uniform(140, W - 140); s = rs.randint(1, 99)
        if t - 0.35 < tt <= t: out.append((tt, x, s))
    return out


def lake_scene(c, t, rate, horizon=1150):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, horizon), (0, H)], [col((30, 24, 70)), col((6, 6, 20))])
    c.drawRect(skia.Rect.MakeLTRB(0, horizon, W, H), skia.Paint(Shader=sh))
    stroke(c, line((-20, horizon), (W + 20, horizon)), VIO, 4, 0.8, 0.6)
    fl = 0.0
    for (t0, x, s) in flashes(t, rate):
        k = seg(t, t0, t0 + 0.07); a = 1 - seg(t, t0 + 0.12, t0 + 0.35)
        zap(c, x, 790, x + (s % 7 - 3) * 30, horizon, k, a, s)
        for i in range(5):                                   # its broken reflection on the water
            stroke(c, line((x - 40 + i * 6, horizon + 40 + i * 50), (x + 40 - i * 6, horizon + 40 + i * 50)), BOLT, 4, 0.5 * a * (1 - i / 5), 0.8)
        fl = max(fl, a * k)
    for i, (cx, cy, s) in enumerate(((220, 740, 1.0), (560, 700, 1.15), (900, 750, 0.95))):
        N.cloud(c, cx + 20 * math.sin(t * 0.3 + i), cy, t, 1.0, s, fl)
    return fl


def sc_hook(c, t):
    fl = lake_scene(c, t, 1.6)
    zap(c, 520, 790, 560, 1150, 1.0, 1.0 - seg(t, 0.25, 0.6), 11)   # frame 0 already shows a bolt
    if t >= T_VEN:
        text(c, "LAKE MARACAIBO, VENEZUELA", W / 2, 1270, 46, VIO, seg(t, T_VEN, T_VEN + 0.25), wt_="ExtraBold")
    # 365-night calendar strip: 260 nights light up
    k = seg(t, T_260 - 0.3, T_260 + 1.3)
    for i in range(365):
        r, q = divmod(i, 27)
        x = 150 + q * 29; y = 1400 + r * 29
        on = i < int(260 * k)
        fill(c, circle(x, y, 9), BOLT if on else DIM, 0.95 if on else 0.35)
    text(c, "UP TO 260 NIGHTS A YEAR", W / 2, 1840, 58, BOLT, seg(t, T_260, T_260 + 0.3))
    cap(c, "THE LAKE OF LIGHTNING", t, -0.4, S[1] - 0.08, 330, 82, WHITE)


def sc_rate(c, t):
    lake_scene(c, t, 3.5, 1250)
    cx, cy, r = W / 2, 1560, 190
    stroke(c, circle(cx, cy, r), WHITE, 6, 1.0, 0.6)
    for i in range(12):
        ang = i * math.pi / 6
        stroke(c, line((cx + math.cos(ang) * r * 0.86, cy + math.sin(ang) * r * 0.86), (cx + math.cos(ang) * r, cy + math.sin(ang) * r)), WHITE, 4, 0.8, 0.2)
    k = seg(t, T_BIG, T_MIN + 0.4)
    ang = -math.pi / 2 + 2 * math.pi * k
    stroke(c, line((cx, cy), (cx + math.cos(ang) * r * 0.8, cy + math.sin(ang) * r * 0.8)), BOLT, 6, 1.0, 0.9)
    n = int(28 * k)
    text(c, str(n), cx, cy, 120, BOLT, 1.0)
    text(c, "FLASHES IN 1 MINUTE", cx, cy + r + 60, 46, WHITE, seg(t, T_28, T_28 + 0.3), wt_="ExtraBold")
    cap(c, "≈ 28 FLASHES A MINUTE", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def satellite(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = poly((-30, -24), (30, -24), (30, 24), (-30, 24))
    fill(c, b, WHITE, 0.25 * a); stroke(c, b, WHITE, 4, a, 0.6)
    for d in (-1, 1):
        pn = poly((d * 40, -18), (d * 150, -18), (d * 150, 18), (d * 40, 18))
        fill(c, pn, CYAN, 0.25 * a); stroke(c, pn, CYAN, 3, a, 0.6)
        for k in range(1, 4):
            stroke(c, line((d * (40 + k * 27.5), -18), (d * (40 + k * 27.5), 18)), CYAN, 2, 0.6 * a, 0.2)
        stroke(c, line((d * 30, 0), (d * 40, 0)), WHITE, 3, a, 0.3)
    c.restore()


def sc_density(c, t):
    stage(c, t, ground=False)
    satellite(c, W / 2 + 40 * math.sin(t * 0.6), 560, 1.2, 1.0)
    for i in range(3):                                       # scan beam
        stroke(c, line((W / 2 + 40 * math.sin(t * 0.6), 600), (220 + i * 320, 820)), CYAN, 2, 0.25, 0.4, dash=[8, 12], phase=-t * 60)
    x0, y0, side = 220, 840, 640
    sq = poly((x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side))
    stroke(c, sq, VIO, 5, 1.0, 0.8)
    dim_arrow(c, x0, x0 + side, y0 + side + 50, "1 km", VIO, seg(t, S[2] + 0.1, S[2] + 0.6), 48)
    k = seg(t, T_230 - 0.2, T_SQ + 0.4)
    rs = np.random.RandomState(6)
    pts = [(rs.uniform(x0 + 20, x0 + side - 20), rs.uniform(y0 + 20, y0 + side - 20)) for _ in range(230)]
    n = int(230 * k)
    for i, (px, py) in enumerate(pts[:n]):
        fill(c, circle(px, py, 8), BOLT, 0.9)
    text(c, "%d" % n, W / 2, y0 + side / 2, 150, WHITE, seg(t, T_230 - 0.2, T_230), wt_="Black")
    if t >= T_SQ:
        text(c, "FLASHES PER km² PER YEAR", W / 2, 1720, 50, BOLT, seg(t, T_SQ, T_SQ + 0.3), wt_="ExtraBold")
    if t >= T_CAP:
        text(c, "#1 ON EARTH", W / 2, 760, 58, GOLD, seg(t, T_CAP, T_CAP + 0.25))
    cap(c, "EARTH'S LIGHTNING CAPITAL", t, S[2], S[3] - 0.08, 330, 74, WHITE)


def lake_path(cx, cy, s):
    """Lake Maracaibo seen from above: a broad bowl that narrows north into a strait to the gulf"""
    p = skia.Path()
    p.moveTo(cx - 20 * s, cy - 330 * s); p.lineTo(cx + 20 * s, cy - 330 * s)
    p.cubicTo(cx + 30 * s, cy - 220 * s, cx + 50 * s, cy - 180 * s, cx + 140 * s, cy - 130 * s)
    p.cubicTo(cx + 230 * s, cy - 60 * s, cx + 220 * s, cy + 140 * s, cx + 130 * s, cy + 230 * s)
    p.cubicTo(cx + 40 * s, cy + 300 * s, cx - 110 * s, cy + 280 * s, cx - 170 * s, cy + 170 * s)
    p.cubicTo(cx - 230 * s, cy + 40 * s, cx - 170 * s, cy - 120 * s, cx - 60 * s, cy - 160 * s)
    p.cubicTo(cx - 30 * s, cy - 190 * s, cx - 30 * s, cy - 250 * s, cx - 20 * s, cy - 330 * s)
    p.close(); return p


def peaks(c, pts, color, a=1.0, h=60):
    for (x, y) in pts:
        p = poly((x - h * 0.7, y + h * 0.4), (x, y - h * 0.6), (x + h * 0.7, y + h * 0.4))
        fill(c, p, color, 0.18 * a); stroke(c, p, color, 4, a, 0.6)


def sc_map(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2 - 20, 1020
    lp = lake_path(cx, cy, 1.25)
    fill(c, lp, (40, 70, 140), 0.6); stroke(c, lp, CYAN, 5, 1.0, 0.8)
    ka = seg(t, T_WARM - 0.2, T_WARM + 0.6)
    glow_blob(c, cx, cy + 40, 360, WARM, 0.45 * ka)
    for i in range(6):                                       # warm moist air shimmering up off the water
        x = cx - 150 + i * 60; ph = (t * 0.7 + i * 0.17) % 1.0
        stroke(c, line((x, cy + 120 - ph * 200), (x + 10 * math.sin(t * 3 + i), cy + 60 - ph * 200)), WARM, 4, ka * (1 - ph), 0.8)
    kb = seg(t, T_ANDES - 0.2, T_ANDES + 0.4)
    andes = [(cx + 300 + i * 40, cy + 300 - i * 90) for i in range(6)] + [(cx + 120 + i * 90, cy + 420) for i in range(3)]
    peri = [(cx - 330 + i * 10, cy - 260 + i * 110) for i in range(6)]
    peaks(c, andes, (180, 220, 255), kb)
    peaks(c, peri, (180, 220, 255), kb)
    text(c, "ANDES", cx + 380, cy + 520, 48, (180, 220, 255), kb, wt_="ExtraBold")
    text(c, "MOUNTAINS", cx - 300, cy - 400, 40, (180, 220, 255), kb, wt_="ExtraBold")
    if t >= T_LAKE:
        text(c, "LAKE MARACAIBO", cx, 1560, 56, CYAN, seg(t, T_LAKE, T_LAKE + 0.25))
    if t >= T_WARM:
        text(c, "WARM + WET AIR", cx, 1650, 50, WARM, seg(t, T_WARM, T_WARM + 0.25), wt_="ExtraBold")
    cap(c, "WHY THERE?", t, S[3], S[4] - 0.08, 330, 96, WHITE)


def arrow(c, pts, color, a, k, w=7):
    p = poly(*pts, close=False)
    stroke(c, p, color, w, a, 0.9, trim=(0, max(0.003, k)))
    if k > 0.95:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ang = math.atan2(y1 - y0, x1 - x0)
        for d in (-1, 1):
            stroke(c, line((x1, y1), (x1 - 34 * math.cos(ang + d * 0.5), y1 - 34 * math.sin(ang + d * 0.5))), color, w, a, 0.9)


def sc_cross(c, t):
    stage(c, t, ground=False)
    # cross-section: mountains left and right, the lake between
    mt = poly((0, 1500), (0, 900), (120, 760), (260, 1000), (380, 1500))
    mt2 = poly((W, 1500), (W, 860), (960, 720), (820, 1000), (700, 1500))
    for m in (mt, mt2): fill(c, m, (40, 50, 90), 0.8); stroke(c, m, (180, 220, 255), 5, 1.0, 0.6)
    wat = poly((380, 1500), (700, 1500), (700, 1560), (380, 1560))
    fill(c, poly((300, 1500), (780, 1500), (780, 1600), (300, 1600)), (40, 70, 140), 0.7)
    stroke(c, line((300, 1500), (780, 1500)), CYAN, 5, 1.0, 0.8)
    text(c, "LAKE", 540, 1660, 44, CYAN, 1.0, wt_="ExtraBold")
    text(c, "NIGHT", 540, 560, 44, DIM, seg(t, T_NIGHT, T_NIGHT + 0.3), wt_="ExtraBold")
    k1 = seg(t, T_SLIDE - 0.1, T_SLIDE + 0.8)
    arrow(c, [(210, 790), (340, 1050), (450, 1400)], CYAN, 1.0, k1)
    arrow(c, [(870, 770), (740, 1050), (630, 1400)], CYAN, 1.0, k1)
    if k1 > 0: text(c, "COOL WIND", 220, 1720, 44, CYAN, k1, wt_="ExtraBold"); text(c, "COOL WIND", 860, 1720, 44, CYAN, k1, wt_="ExtraBold")
    k2 = seg(t, T_SHOVE - 0.1, T_SHOVE + 0.8)
    arrow(c, [(540, 1390), (530, 1160), (540, 940)], WARM, 1.0, k2, 9)
    if k2 > 0: text(c, "WARM AIR", 540, 1450, 40, WARM, seg(k2, 0.6, 1.0), wt_="ExtraBold", rot=0)
    k3 = seg(t, T_STORM - 0.3, T_STORM + 0.4)
    N.cloud(c, 540, 800, t, k3, 1.2, seg(t, T_STORM + 0.2, T_STORM + 0.3) * (1 - seg(t, T_STORM + 0.4, T_STORM + 0.8)))
    zap(c, 560, 860, 580, 1490, seg(t, T_STORM + 0.2, T_STORM + 0.3), 1 - seg(t, T_STORM + 0.6, T_STORM + 0.9), 21)
    cap(c, "MOUNTAIN WIND MEETS LAKE AIR", t, S[4], S[5] - 0.08, 330, 64, WHITE)


def sailboat(c, x, y, s, a=1.0, t=0.0):
    c.save(); c.translate(x, y + 6 * math.sin(t * 1.6)); c.rotate(2 * math.sin(t * 1.3)); c.scale(s, s)
    hull = skia.Path(); hull.moveTo(-120, 0); hull.lineTo(120, 0); hull.lineTo(90, 40); hull.lineTo(-90, 40); hull.close()
    fill(c, hull, (20, 20, 40), a); stroke(c, hull, WHITE, 4, a, 0.6)
    stroke(c, line((0, 0), (0, -230)), WHITE, 4, a, 0.6)
    sail = poly((8, -220), (8, -16), (110, -16)); fill(c, sail, WHITE, 0.15 * a); stroke(c, sail, WHITE, 4, a, 0.6)
    jib = poly((-8, -200), (-8, -16), (-90, -16)); fill(c, jib, WHITE, 0.10 * a); stroke(c, jib, WHITE, 4, a, 0.6)
    c.restore()


def sc_sail(c, t):
    stage(c, t, ground=False)
    hz = 1080
    pulse = sum(max(0, 1 - abs(t - t0) * 6) for t0 in (T_GLOW, T_GLOW + 0.9, T_LIGHT, T_LIGHT + 0.7, T_LIGHT + 1.3))
    glow_blob(c, 760, hz - 40, 420, VIO, 0.4 + 0.5 * min(1, pulse))
    for (t0, x, s) in flashes(t, 2.5, 5):
        k = seg(t, t0, t0 + 0.07); a = 1 - seg(t, t0 + 0.12, t0 + 0.35)
        zap(c, 600 + (x / W) * 300, 860, 620 + (x / W) * 300, hz, k, 0.7 * a, s, w=6)
    sh = skia.GradientShader.MakeLinear([(0, hz), (0, H)], [col((25, 20, 60)), col((5, 5, 18))])
    c.drawRect(skia.Rect.MakeLTRB(0, hz, W, H), skia.Paint(Shader=sh))
    stroke(c, line((-20, hz), (W + 20, hz)), VIO, 3, 0.7, 0.5)
    sailboat(c, 300, 1400, 1.3, 1.0, t)
    if t >= T_LIGHT:
        text(c, "NATURE'S LIGHTHOUSE", W / 2, 1680, 64, BOLT, seg(t, T_LIGHT, T_LIGHT + 0.3))
    cap(c, "SAILORS STEERED BY IT", t, S[5], S[6] - 0.02, 330, 78, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_rate), (S[2] - 0.04, sc_density), (S[3] - 0.04, sc_map),
          (S[4] - 0.04, sc_cross), (S[5] - 0.04, sc_sail)]


def cues():
    return sorted([(0.02, "open"), (T_260, "ding"), (S[1] - 0.04, "cut"), (T_28, "pick"), (S[2] - 0.04, "cut"),
                   (T_230, "land"), (S[3] - 0.04, "cut"), (T_ANDES, "pick"), (S[4] - 0.04, "cut"), (T_STORM + 0.2, "ding"),
                   (S[5] - 0.04, "cut"), (T_LIGHT, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "Em")],
    riser=(T_STORM - 0.6, T_STORM + 0.2), hush=(T_LIGHT - 0.1, T_LIGHT + 0.4),
    sheet=[0.0, T_260 + 1.4, T_28 + 0.4, T_MIN + 0.4, T_230 + 0.6, T_SQ + 0.6, T_WARM + 0.5, T_ANDES + 0.6, T_SLIDE + 1.0, T_STORM + 0.35, T_GLOW + 0.1, T_LIGHT + 0.5])
