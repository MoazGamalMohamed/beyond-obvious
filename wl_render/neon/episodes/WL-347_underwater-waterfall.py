# -*- coding: utf-8 -*-
"""WL-347 "Why Is the Biggest Waterfall on Earth Underwater?" -- Apr 1 2027, A slot. Neon kit episode.

Pays off WL-346's end card ("WHERE IS EARTH'S BIGGEST WATERFALL?") in its first line.
Spine: hook (it's under the sea and falls ~3.5 km) -> scale vs Angel Falls (979 m, ~3.6x) -> why (cold dense Nordic
water meets warmer, lighter Irminger Sea water and sinks down the seafloor slope) -> flow ~5 million m3/s ~ 2,000
Niagaras -> name (Denmark Strait cataract) + value (it helps drive the global overturning currents).
Slate said "~3.5x Angel Falls": NOAA says "more than three times"; 3,505 / 979 = 3.6, kept as "more than three times".
"""
SPEC = {
    "id": "WL-347", "slug": "underwater-waterfall",
    "title": "Why Is the Biggest Waterfall on Earth Underwater? 🌊",
    "lines": ["Earth's biggest waterfall is hidden under the sea, and it falls about three and a half kilometers.",
              "That's more than three times the height of Angel Falls, the tallest waterfall on land.",
              "Freezing Arctic water is heavier than the warmer sea it meets, so it sinks and pours down the seafloor.",
              "About five million cubic meters every second. Roughly two thousand Niagaras.",
              "It's the Denmark Strait cataract, between Greenland and Iceland, and it helps drive currents around the whole planet.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.30, 0.32, 0.32],
    "speed": 1.08,
    "say": {5: "Follow for uh new what if, every day."},
    "sources": ['NOAA Ocean Service "What is the largest waterfall in the world?": Denmark Strait cataract, water drops ~11,500 ft (3,505 m), flow > 5.0 million m3/s, "more than three times the height of Angel Falls"',
                'Angel Falls 979 m (tallest on land); 3,505 / 979 = 3.6',
                'Niagara Falls mean flow ~2,400 m3/s -> 5.0e6 / 2.4e3 ~ 2,100 ("roughly two thousand")',
                'Cold, dense Nordic Seas overflow sinks beneath warmer Irminger Sea water; Denmark Strait Overflow Water feeds North Atlantic Deep Water (Atlantic overturning circulation)'],
    "next_tease": "WHAT IF THE MOON WERE A PERFECT MIRROR?",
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


T_HID = CW("hidden", S[0], S[0] + 1.6)
T_KM = CW("kilomet", S[0], S[0] + 4.6)
T_ANGEL = CW("angel", S[1], S[1] + 2.6)
T_LAND = CW("land", S[1], S[1] + 4.8)
T_HEAVY = CW("heavier", S[2], S[2] + 1.6)
T_SINK = CW("sinks", S[2], S[2] + 3.8)
T_FIVE = CW("5", S[3], S[3] + 0.4) if any(w[0].startswith("5") for w in WORDS) else CW("five", S[3], S[3] + 0.4)
T_SECOND = CW("second", S[3], S[3] + 2.0)
T_ROUGH = CW("roughly", S[3], S[3] + 2.8)
T_NIAG = CW("niagara", S[3], S[3] + 3.8)
T_DEN = CW("denmark", S[4], S[4] + 0.5)
T_GREEN = CW("greenland", S[4], S[4] + 2.0)
T_CURR = CW("currents", S[4], S[4] + 4.4)

SEA0, SEA1 = (14, 46, 96), (3, 8, 26)
COLD = (150, 235, 255)
WARM = (255, 170, 90)
ROCK = (70, 90, 140)

# the slope in world coordinates (scene 1): sill lip -> steep plunge -> abyss
SLOPE = [(-80, 700), (380, 700), (430, 760), (500, 980), (580, 1320), (660, 1720), (740, 2060), (830, 2280), (960, 2360), (1200, 2380)]


def polyline_pt(pts, u):
    """point + direction at fraction u of a polyline's length"""
    ds = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(ds); d = clamp(u) * tot
    for i, L_ in enumerate(ds):
        if d <= L_ or i == len(ds) - 1:
            k = d / L_ if L_ else 0
            x = lerp(pts[i][0], pts[i + 1][0], k); y = lerp(pts[i][1], pts[i + 1][1], k)
            return x, y, (pts[i + 1][0] - pts[i][0]) / L_, (pts[i + 1][1] - pts[i][1]) / L_
        d -= L_


def sea_bg(c, top, bottom, x0=-200, x1=W + 200):
    sh = skia.GradientShader.MakeLinear([(0, top), (0, bottom)], [col(SEA0), col(SEA1)])
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, bottom), skia.Paint(Shader=sh))


def waves(c, y, t, x0=-200, x1=W + 200, a=1.0):
    p = skia.Path()
    for i in range(81):
        x = x0 + (x1 - x0) * i / 80
        yy = y + 7 * math.sin(x / 45 + t * 2.2)
        (p.moveTo if i == 0 else p.lineTo)(x, yy)
    stroke(c, p, (140, 200, 255), 4, 0.9 * a, 0.5)


def seafloor(c, pts, a=1.0, bottom=2800):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.lineTo(pts[-1][0], bottom); p.lineTo(pts[0][0], bottom); p.close()
    fill(c, p, (34, 28, 46), a)
    stroke(c, line(*pts), ROCK, 6, a, 0.6)


def cold_flow(c, pts, t, a=1.0, upto=1.0, n=46, thick=34, speed=0.11):
    """the overflow: a glowing cold tongue hugging the slope, with streaming particles"""
    if upto <= 0.003: return
    m = 60; q = skia.Path()
    top = []; 
    for i in range(m + 1):
        u = upto * i / m
        x, y, dx, dy = polyline_pt(pts, u)
        nx, ny = dy, -dx                     # normal pointing up-left (into the water)
        th = thick * (0.6 + 0.6 * math.sin(u * 9 + t * 3) ** 2)
        top.append((x - nx * th, y - ny * th))
    q.moveTo(*top[0])
    for p_ in top[1:]: q.lineTo(*p_)
    for i in range(m, -1, -1):
        x, y, _, _ = polyline_pt(pts, upto * i / m); q.lineTo(x, y)
    q.close()
    fill(c, q, COLD, 0.28 * a); stroke(c, q, COLD, 3, 0.55 * a, 0.6)
    for j in range(n):
        u = ((j * 0.618 + t * speed) % 1.0)
        if u > upto: continue
        x, y, dx, dy = polyline_pt(pts, u)
        off = ((j * 37) % 11) / 11.0 * thick
        px, py = x - dy * off, y + dx * off
        stroke(c, line((px - dx * 22, py - dy * 22), (px, py)), WHITE, 4, 0.75 * a, 0.8)


def hookcap(c, t, l1, l2, t1, c2=GOLD):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, 78, WHITE, a)
    text(c, l2, W / 2, 400, 78, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, 0.2, T_KM + 0.6))             # NEW: a tilt-down dive that follows the water to the abyss
    z = lerp(1.15, 0.70, k); fy = lerp(900, 1200, k)
    with cam(c, z, W / 2, fy, punch(t, T_KM, 6), t):
        sea_bg(c, 520, 2900)
        waves(c, 520, t)
        seafloor(c, SLOPE)
        cold_flow(c, SLOPE, t, 1.0, 1.0)
        glow_blob(c, 700, 2300, 380, COLD, 0.14)
        if t >= T_KM - 0.2:
            b = seg(t, T_KM - 0.2, T_KM + 0.3)
            x = 1010
            stroke(c, line((x, 700), (x, lerp(700, 2360, eout(b)))), GOLD, 6, b, 0.9)
            for yy in (700, 2360):
                stroke(c, line((x - 26, yy), (x + 26, yy)), GOLD, 6, b * (1.0 if yy == 700 else seg(b, 0.8, 1.0)), 0.9)
            text(c, "≈ 3.5 km", x - 150, 1560, 74, GOLD, seg(t, T_KM + 0.1, T_KM + 0.4))
            text(c, "DROP", x - 150, 1650, 48, WHITE, seg(t, T_KM + 0.1, T_KM + 0.4), wt_="ExtraBold")
    if t >= T_HID:
        text(c, "UNDER THE SEA", W / 2, 1780, 54, COLD, seg(t, T_HID, T_HID + 0.3))
    hookcap(c, t, "EARTH'S BIGGEST", "WATERFALL", S[1] - 0.1)


def tepui(c, x0, x1, top, base, a=1.0):
    """flat-topped table mountain with a waterfall thread off its lip"""
    p = poly((x0, base), (x0 + 26, top + 60), (x0 + 50, top + 14), (x0 + 90, top), (x1 - 40, top), (x1 - 12, top + 30),
             (x1 + 10, top + 120), (x1 + 50, base))
    fill(c, p, (40, 70, 60), 0.75 * a); stroke(c, p, (120, 220, 150), 5, a, 0.7)
    return p


def sc_angel(c, t):
    stage(c, t, ground=False)
    BASE = 1600; PX = 0.30                     # 0.30 px per metre, both drawn to the same scale
    ha, hc = 979 * PX, 3505 * PX
    a = seg(t, S[1], S[1] + 0.25)
    # right: the undersea cataract at true scale
    sea_bg(c, BASE - hc - 30, BASE + 120, 560, 1040)
    waves(c, BASE - hc - 30, t, 560, 1040)
    sl = [(560, BASE - hc + 20), (650, BASE - hc + 20), (690, BASE - hc + 120), (760, BASE - hc * 0.55), (840, BASE - 120), (900, BASE), (1040, BASE)]
    seafloor(c, sl, 1.0, BASE + 120)
    cold_flow(c, sl, t, 1.0, 1.0, n=30, thick=22, speed=0.16)
    # left: Angel Falls, same scale
    stroke(c, line((40, BASE), (520, BASE)), DIM, 4, a, 0.5)
    tepui(c, 150, 400, BASE - ha, BASE, a)
    fx = 330
    for i in range(3):
        stroke(c, line((fx + i * 8, BASE - ha + 6), (fx + i * 8 + 4, BASE - 8)), WHITE, 3, 0.8 * a, 0.6, dash=[18, 10], phase=-t * 160 - i * 9)
    k1 = seg(t, T_ANGEL - 0.2, T_ANGEL + 0.3)
    text(c, "ANGEL FALLS", 280, BASE - ha - 110, 46, (120, 220, 150), k1)
    text(c, "979 m", 280, BASE - ha - 50, 46, WHITE, k1, wt_="ExtraBold")
    text(c, "3,505 m", 800, BASE - hc - 90, 56, COLD, a)
    if t >= T_LAND - 0.6:
        b = seg(t, T_LAND - 0.6, T_LAND - 0.2)
        text(c, "3.6×", 280, 820, 150, GOLD, b, 0.8 + 0.2 * back(b))
        text(c, "TALLER", 280, 940, 56, GOLD, b)
    text(c, "SAME SCALE", 280, BASE + 80, 34, DIM, a, wt_="ExtraBold")
    cap(c, "MORE THAN 3 ANGEL FALLS", t, S[1], S[2] - 0.08, 300, 68, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # top half: a balance with a litre of each water -- the cold one tips it
    cx, cy = W / 2, 700
    tip = -0.22 * back(seg(t, T_HEAVY, T_HEAVY + 0.5), 1.2)
    stroke(c, poly((cx, cy), (cx - 50, cy + 200), (cx + 50, cy + 200)), DIM, 5, 1.0, 0.4)
    stroke(c, line((cx - 110, cy + 200), (cx + 110, cy + 200)), DIM, 5, 1.0, 0.4)
    ex, ey = math.cos(tip) * 330, math.sin(tip) * 330
    stroke(c, line((cx - ex, cy - ey), (cx + ex, cy + ey)), WHITE, 7, 1.0, 0.6)
    fill(c, circle(cx, cy, 12), WHITE, 1.0)
    for side, colr, lab, dots in ((-1, COLD, "COLD", 34), (1, WARM, "WARMER", 16)):
        px, py = cx + side * ex, cy + side * ey
        stroke(c, line((px, py), (px - 70, py + 90)), DIM, 3, 0.8, 0.2); stroke(c, line((px, py), (px + 70, py + 90)), DIM, 3, 0.8, 0.2)
        cup = poly((px - 90, py + 90), (px + 90, py + 90), (px + 70, py + 190), (px - 70, py + 190))
        fill(c, cup, colr, 0.25); stroke(c, cup, colr, 5, 1.0, 0.8)
        rs = __import__("random").Random(side)
        for _ in range(dots):
            dx = rs.uniform(-62, 62); dy = rs.uniform(102, 180)
            fill(c, circle(px + dx + math.sin(t * 3 + dx) * 2, py + dy, 5), colr, 0.9)
        text(c, lab, px, py + 250, 44, colr, 1.0)
    if t >= T_HEAVY:
        text(c, "COLD WATER IS DENSER = HEAVIER", cx, 1240, 40, COLD, seg(t, T_HEAVY + 0.2, T_HEAVY + 0.5), wt_="ExtraBold")
    # bottom: the cold water sliding under the warm water, down the slope
    k = seg(t, T_SINK - 0.4, S[3] - 0.1)
    sea_bg(c, 1320, 1920)
    fill(c, poly((420, 1320), (W + 20, 1320), (W + 20, 1920), (420, 1920)), WARM, 0.10)
    text(c, "WARMER, LIGHTER SEA", 790, 1380, 34, WARM, 1.0, wt_="ExtraBold")
    sl = [(-40, 1520), (330, 1520), (420, 1580), (560, 1720), (700, 1820), (900, 1880), (1120, 1890)]
    seafloor(c, sl, 1.0, 2000)
    cold_flow(c, sl, t, 1.0, max(0.2, k), n=28, thick=30, speed=0.15)
    cap(c, "COLD WATER SINKS", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def niagara(c, x, y, s, t, a=1.0):
    """small horseshoe falls: a curved lip and falling streaks"""
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 60 * s, y - 26 * s, x + 60 * s, y + 26 * s), 180, -180)
    stroke(c, p, CYAN, 5 * s, a, 0.7)
    for i in range(7):
        xx = x - 50 * s + i * 100 * s / 6
        yy = y + math.sin(math.pi * i / 6) * 26 * s
        stroke(c, line((xx, yy), (xx, yy + 90 * s)), WHITE, 3.5 * s, 0.8 * a, 0.5, dash=[14 * s, 8 * s], phase=-t * 120)
    p2 = skia.Path(); p2.addOval(skia.Rect.MakeLTRB(x - 80 * s, y + 80 * s, x + 80 * s, y + 116 * s))
    stroke(c, p2, CYAN, 3 * s, 0.6 * a, 0.4)


def sc_flow(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[3], S[3] + 0.2)
    text(c, "5,000,000 m³", W / 2, 640, 116, COLD, a, 0.85 + 0.15 * back(seg(t, T_FIVE, T_FIVE + 0.3)))
    if t >= T_SECOND - 0.1:
        text(c, "EVERY SECOND", W / 2, 760, 56, WHITE, seg(t, T_SECOND - 0.1, T_SECOND + 0.2))
    # 2,000 dots, one per Niagara Falls -- they pour in row by row
    k = seg(t, T_ROUGH - 0.1, T_NIAG + 0.5)
    cols_, rows_ = 50, 40; x0, y0, d = 115, 900, 17.0
    nshow = int(2000 * ein(k) ** 0.6) if k > 0 else 0
    for i in range(nshow):
        r_, c_ = divmod(i, cols_)
        fill(c, circle(x0 + c_ * d, y0 + r_ * d, 5.2), CYAN if i else GOLD, 0.9)
    if t >= T_NIAG - 0.1:
        b = seg(t, T_NIAG - 0.1, T_NIAG + 0.3)
        text(c, "≈ 2,000 NIAGARAS", W / 2, 1650, 78, GOLD, b, 0.8 + 0.2 * back(b))
        niagara(c, W / 2 - 280, 1745, 0.62, t, b)
        text(c, "1 DOT = 1 NIAGARA FALLS", W / 2 + 90, 1790, 40, DIM, b, wt_="ExtraBold")
    cap(c, "THE FLOW", t, S[3], S[4] - 0.08, 300, 96, WHITE)


GRN = [(-12, 81.6), (-17, 80), (-19, 78), (-18.5, 76.5), (-20, 75), (-22, 73.5), (-21.7, 72), (-22.5, 70.5), (-25, 70),
       (-27, 68.5), (-30, 68.2), (-33, 67.8), (-35, 66.5), (-38, 65.6), (-40, 64.5), (-41, 63), (-42.5, 61.5), (-43.5, 60.2),
       (-44.5, 59.9), (-46, 60.8), (-48, 61.2), (-49.5, 62.5), (-50.5, 64), (-52, 65.5), (-53.5, 67), (-53.5, 68.3),
       (-51, 68.8), (-51.5, 69.8), (-54, 70.3), (-52, 71), (-54.5, 72), (-56, 73.5), (-57.5, 74.5), (-59, 75.8), (-64, 76.2),
       (-68, 76.6), (-71, 77.4), (-72.5, 78.2), (-69, 78.8), (-66, 79.6), (-64, 80.5), (-60, 81.5), (-55, 82.2), (-48, 82.8),
       (-40, 83.5), (-31, 83.6), (-24, 83.2), (-20, 82.5), (-17, 81.8)]
ICE = [(-24, 65.5), (-22, 66.4), (-18, 66.2), (-15, 66.4), (-13.5, 65.2), (-14.5, 64.4), (-18, 63.4), (-21, 63.8),
       (-22.7, 64.0), (-22, 64.8), (-24, 65.2)]


def mp(lon, lat):
    return 620 + (lon + 30) * 0.374 * 34, 1180 - (lat - 70) * 34


def landmass(c, pts, a, colr=(120, 220, 150)):
    p = skia.Path(); p.moveTo(*mp(*pts[0]))
    for q in pts[1:]: p.lineTo(*mp(*q))
    p.close()
    fill(c, p, (30, 60, 55), 0.8 * a); stroke(c, p, colr, 5, a, 0.6)


def sc_map(c, t):
    stage(c, t, ground=False)
    sea_bg(c, 500, H, -10, W + 10)
    landmass(c, GRN, 1.0); landmass(c, ICE, 1.0)
    text(c, "GREENLAND", *mp(-41, 74), 46, (120, 220, 150), seg(t, T_GREEN - 0.2, T_GREEN + 0.1))
    text(c, "ICELAND", mp(-18.5, 64.9)[0], mp(-18.5, 64.9)[1] + 130, 40, (120, 220, 150), seg(t, T_GREEN + 0.3, T_GREEN + 0.6))
    # the strait and the overflow plunging south-west
    sx, sy = mp(-27.5, 66.6)
    glow_blob(c, sx, sy, 120, COLD, 0.25 * (0.7 + 0.3 * math.sin(t * 4)))
    path = skia.Path(); path.moveTo(sx, sy); path.quadTo(*mp(-30, 63.5), *mp(-36, 60.0))
    stroke(c, path, COLD, 9, 1.0, 1.0, dash=[26, 16], phase=-t * 90)
    text(c, "DENMARK", 850, sy - 150, 42, COLD, seg(t, T_DEN - 0.1, T_DEN + 0.2)); text(c, "STRAIT", 850, sy - 100, 42, COLD, seg(t, T_DEN - 0.1, T_DEN + 0.2))
    # NEW reveal: the dashed cold current keeps going -- out of the map, around the frame
    if t >= T_CURR - 0.3:
        k = seg(t, T_CURR - 0.3, S[5] - 0.2)
        ex, ey = mp(-36, 60.0)
        lp = skia.Path(); lp.moveTo(ex, ey)
        lp.cubicTo(ex - 120, ey + 200, 200, 1760, 540, 1760); lp.cubicTo(900, 1760, 1020, 1450, 1020, 1000)
        lp.cubicTo(1020, 760, 980, 640, 880, 620)
        stroke(c, lp, GOLD, 7, 1.0, 1.0, dash=[24, 16], phase=-t * 110, trim=(0.0, max(0.004, eout(k))))
        text(c, "DRIVES GLOBAL CURRENTS", 680, 1640, 38, GOLD, seg(t, T_CURR, T_CURR + 0.3))
    cap(c, "THE DENMARK STRAIT CATARACT", t, S[4], S[5] - 0.02, 300, 62, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_angel), (S[2] - 0.04, sc_why), (S[3] - 0.04, sc_flow), (S[4] - 0.04, sc_map)]


def cues():
    return sorted([(0.02, "open"), (T_KM, "land"), (S[1] - 0.04, "cut"), (T_LAND - 0.6, "ding"), (S[2] - 0.04, "cut"),
                   (T_HEAVY, "drop"), (S[3] - 0.04, "cut"), (T_SECOND, "ding"), (T_NIAG, "ding2"), (S[4] - 0.04, "cut"),
                   (T_DEN, "pick"), (T_CURR, "land"), (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], END + 1, "Am")],
    riser=(T_NIAG - 0.8, T_NIAG + 0.1), hush=(T_CURR - 0.1, T_CURR + 0.4),
    sheet=[0.0, T_KM + 0.8, T_ANGEL + 0.4, T_LAND + 0.3, T_HEAVY + 0.7, T_SINK + 1.0, T_SECOND + 0.4, T_NIAG + 0.6, T_GREEN + 0.6, T_CURR + 1.2, S[5] + 0.5])
