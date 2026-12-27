# -*- coding: utf-8 -*-
"""WL-405 "Why Do These Stones Move Across the Desert by Themselves?" -- Apr 30 2027, A slot (W). Neon kit episode.

Spine: hook (Death Valley: rocks slide across a flat dry lake by themselves, trails hundreds of metres long) ->
for decades nobody saw one move -> winter 2013: GPS-tagged rocks caught moving (Norris et al. 2014) -> the secret:
rain makes a shallow pond that freezes into a thin sheet at night -> on sunny mornings it breaks into huge panes and a
light breeze pushes them, shoving the rocks -> a few metres a minute, too slow to notice.
"""
SPEC = {
    "id": "WL-405", "slug": "sailing-stones",
    "title": "Why Do These Stones Move Across the Desert by Themselves? 🪨",
    "lines": ["In Death Valley, rocks slide across a flat, dry lake by themselves, leaving trails hundreds of meters long.",
              "For decades, nobody had ever seen one move.",
              "Then in the winter of 2013, scientists with GPS trackers finally caught them in the act.",
              "The secret is ice. After rain, a shallow pond forms, and at night it freezes into a thin sheet.",
              "On sunny mornings the sheet breaks into huge panes, and a light breeze pushes them, shoving the rocks along.",
              "They crawl just a few meters a minute, so slowly you'd barely notice.",
              "Follow for a new what if, every day."],
    "gaps": [0.28, 0.26, 0.26, 0.28, 0.26, 0.28],
    "speed": 1.04,
    "sources": ["Racetrack Playa, Death Valley NP: GPS-instrumented rocks and time-lapse recorded movement on 20 Dec 2013 and in Jan 2014 (Norris et al., PLOS ONE 9:e105948, 2014) - checked Dec 21 2026",
                "Mechanism: ice panes ~3-6 mm thick from a shallow ephemeral pond break up on sunny days and are driven by light winds (~3-5 m/s); rocks moved at ~2-5 m/min, single moves up to 224 m (Norris et al. 2014)",
                "Trails had been documented since the early 1900s without anyone seeing a rock move (NPS)"],
    "next_tease": "WHAT IF YOU SKATED ON ICE THAT SINGS?",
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


T_SLIDE = CW("slide", S[0], S[0] + 1.4)
T_THEM = CW("themselves", S[0], S[0] + 3.7)
T_TRAILS = CW("trails", S[0], S[0] + 5.0)
T_HUND = CW("hundreds", S[0], S[0] + 5.4)
T_DEC = CW("decades", S[1], S[1] + 0.1)
T_NOB = CW("nobody", S[1], S[1] + 0.6)
T_2013 = CW("2013", S[2], S[2] + 0.8)
T_GPS = CW("gps", S[2], S[2] + 3.4)
T_CAUGHT = CW("caught", S[2], S[2] + 5.3)
T_ICE = CW("ice", S[3], S[3] + 0.6)
T_RAIN = CW("rain", S[3], S[3] + 1.8)
T_POND = CW("pond", S[3], S[3] + 2.8)
T_NIGHT = CW("night", S[3], S[3] + 4.4)
T_THIN = CW("thin", S[3], S[3] + 5.6)
T_SUNNY = CW("sunny", S[4], S[4] + 0.1)
T_BREAKS = CW("breaks", S[4], S[4] + 1.2)
T_BREEZE = CW("breeze", S[4], S[4] + 3.8)
T_SHOVE = CW("shoving", S[4], S[4] + 5.3)
T_FEW = CW("few", S[5], S[5] + 0.7)
T_SLOW = CW("slowly", S[5], S[5] + 2.3)

PLAYA = (215, 200, 230); MUD = (120, 105, 140); ROCKC = (230, 220, 210); TRAIL = (255, 190, 110); ICEC = (150, 230, 255)
_HEX = np.random.RandomState(12).rand(70, 2)


def playa_top(c, t, a=1.0, ice=0.0):
    """the dry lake seen from above: pale mud with polygon cracks"""
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col((48, 40, 66)), col((22, 18, 34))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    rs = np.random.RandomState(12); r = 78                              # a jittered honeycomb of mud cracks
    for row in range(16):
        for colm in range(9):
            cx = colm * r * 1.73 + (row % 2) * r * 0.865 - 40; cy = 470 + row * r * 1.5
            pts = [(cx + math.cos(math.radians(60 * k + 30)) * r + rs.uniform(-9, 9), cy + math.sin(math.radians(60 * k + 30)) * r + rs.uniform(-9, 9)) for k in range(6)]
            stroke(c, poly(*pts), MUD, 2.5, 0.40 * a, 0.2)
    if ice > 0:
        c.drawRect(skia.Rect.MakeLTRB(0, 440, W, H), skia.Paint(Color=col(ICEC, 0.12 * ice)))


def rock(c, x, y, s, a=1.0, seed=1, gps=0.0, t=0.0):
    rs = np.random.RandomState(seed); p = skia.Path(); n = 11
    for i in range(n + 1):
        ang = i / n * 2 * math.pi; r = s * (1 + 0.18 * math.sin(3 * ang + seed) + 0.08 * rs.uniform(-1, 1))
        (p.moveTo if i == 0 else p.lineTo)(x + math.cos(ang) * r * 1.2, y + math.sin(ang) * r * 0.85)
    p.close()
    fill(c, p, (90, 84, 90), a); fill(c, p, ROCKC, 0.18 * a); stroke(c, p, ROCKC, max(3, s * 0.07), a, 0.8)
    if gps > 0:
        b = poly((x - s * 0.3, y - s * 0.95), (x + s * 0.3, y - s * 0.95), (x + s * 0.3, y - s * 0.6), (x - s * 0.3, y - s * 0.6))
        fill(c, b, CYAN, 0.4 * gps); stroke(c, b, CYAN, 3, gps, 0.7)
        stroke(c, line((x + s * 0.2, y - s * 0.95), (x + s * 0.3, y - s * 1.4)), CYAN, 3, gps, 0.5)
        fill(c, circle(x - s * 0.1, y - s * 0.78, s * 0.07), (120, 255, 140), gps * (0.4 + 0.6 * (math.sin(t * 8) > 0)))


def trail(c, pts, k, a=1.0, w=10):
    if k <= 0: return
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1, 2):
        p.quadTo(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
    stroke(c, p, TRAIL, w, a, 0.8, trim=(0, k))
    return p


TR1 = [(120, 1780), (260, 1500), (300, 1300), (330, 1080), (480, 920), (640, 760), (720, 600)]
TR2 = [(980, 1800), (900, 1640), (860, 1480), (820, 1330), (760, 1200)]


def point_on(pts, k):
    p = trail.__globals__["skia"].Path(); p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1, 2): p.quadTo(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1])
    m = skia.PathMeasure(p, False); L_ = m.getLength()
    pos, _ = m.getPosTan(L_ * clamp(k))
    return pos.x(), pos.y()


def label(c, s_, x, y, px, color, a, wt_="ExtraBold"):
    """a label on a dark pill so trails and cracks never run through the letters"""
    if a <= 0.003: return
    w_ = ImageFont.truetype(FONT % wt_, px).getlength(s_) + px * 0.9
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w_ / 2, y - px * 0.75, x + w_ / 2, y + px * 0.75), px * 0.5, px * 0.5)
    p = skia.Path(); p.addRRect(r); fill(c, p, (20, 16, 30), 0.85 * a)
    text(c, s_, x, y, px, color, a, wt_=wt_)


def sc_hook(c, t):
    playa_top(c, t)
    k = 0.35 + 0.65 * seg(t, T_SLIDE - 0.3, T_HUND + 0.6)
    trail(c, TR1, k); trail(c, TR2, 0.4 + 0.6 * seg(t, T_SLIDE, T_HUND + 0.6), 1.0, 8)
    x, y = point_on(TR1, k); rock(c, x, y, 46, 1.0, 1)
    x2, y2 = point_on(TR2, 0.4 + 0.6 * seg(t, T_SLIDE, T_HUND + 0.6)); rock(c, x2, y2, 34, 1.0, 3)
    label(c, "HUNDREDS OF METERS", W / 2, 1420, 56, TRAIL, seg(t, T_HUND, T_HUND + 0.3), "Black")
    text(c, "DEATH VALLEY", W / 2, 470, 48, PLAYA, 1.0, wt_="ExtraBold")
    cap(c, "ROCKS THAT MOVE THEMSELVES", t, -1.0, S[1] - 0.06, 320, 74, WHITE)


def sc_mystery(c, t):
    stage(c, t, ground=True)
    rock(c, 640, G - 40, 60, 1.0, 1)
    stroke(c, line((-20, G + 8), (600, G + 8)), TRAIL, 8, 0.7, 0.6)
    watt(c, 260, G, 0.9, t, look=1.0, blink_seed=0.4)
    yr = int(lerp(1940, 2012, seg(t, T_DEC, S[2] - 0.1)))
    text(c, str(yr), W / 2, 700, 120, GOLD, seg(t, S[1], S[1] + 0.2))
    text(c, "NOBODY SAW ONE MOVE", W / 2, 1500, 56, WHITE, seg(t, T_NOB, T_NOB + 0.3))
    cap(c, "A DESERT MYSTERY", t, S[1], S[2] - 0.06, 320, 96, WHITE)


def sc_gps(c, t):
    playa_top(c, t, 0.7)
    stroke(c, line((-20, 1400), (W + 20, 1400)), PLAYA, 3, 0.3, 0.2)
    k = seg(t, T_CAUGHT - 0.4, S[3] - 0.1)
    x, y = point_on(TR1, 0.5 + 0.4 * k)
    trail(c, TR1, 0.5 + 0.4 * k, 1.0)
    rock(c, x, y, 70, 1.0, 1, seg(t, T_GPS - 0.3, T_GPS), t)
    if t >= T_GPS:                                                        # signal rings to the sky
        for j in range(3):
            ring(c, x, y - 100, t, T_GPS + 0.1 + j * 0.3, 160, CYAN, 0.8, 5)
    text(c, "WINTER 2013", W / 2, 560, 64, GOLD, seg(t, T_2013, T_2013 + 0.3))
    label(c, "GPS TRACKERS", 300, 1560, 48, CYAN, seg(t, T_GPS, T_GPS + 0.3))
    label(c, "CAUGHT MOVING", 300, 1650, 48, TRAIL, seg(t, T_CAUGHT, T_CAUGHT + 0.3))
    cap(c, "CAUGHT IN THE ACT", t, S[2], S[3] - 0.06, 320, 92, WHITE)


def sc_pond(c, t):
    night = seg(t, T_NIGHT - 0.3, T_NIGHT + 0.4)
    stage(c, t, ground=False)
    if night > 0:
        fill(c, circle(860, 620, 50), (230, 235, 255), night); glow_blob(c, 860, 620, 140, (200, 210, 255), 0.4 * night)
    gy = 1300
    fill(c, poly((-20, gy), (W + 20, gy), (W + 20, H), (-20, H)), (60, 52, 70), 1.0)
    rain_a = seg(t, T_RAIN - 0.2, T_RAIN) * (1 - seg(t, T_POND + 0.5, T_NIGHT))
    if rain_a > 0: N.rain(c, t, rain_a, 40, W - 40, 520)
    wl = 40 * seg(t, T_POND - 0.3, T_POND + 0.6)
    frz = seg(t, T_NIGHT, T_THIN + 0.2)
    clr = tuple(int(lerp((90, 140, 220)[i], ICEC[i], frz)) for i in range(3))
    if wl > 0:
        fill(c, poly((-20, gy - wl), (W + 20, gy - wl), (W + 20, gy), (-20, gy)), clr, 0.4 + 0.3 * frz)
        stroke(c, line((-20, gy - wl), (W + 20, gy - wl)), clr, 4 + 4 * frz, 1, 1.0)
        if frz > 0:
            for j in range(12):
                fill(c, circle(80 * j + 40, gy - wl + 2, 4), WHITE, frz * (0.4 + 0.6 * abs(math.sin(t * 3 + j))))
    rock(c, 540, gy - 50, 80, 1.0, 1)
    text(c, "SHALLOW POND", W / 2, 1460, 50, (120, 170, 255), seg(t, T_POND, T_POND + 0.3) * (1 - seg(t, T_NIGHT - 0.3, T_NIGHT)))
    text(c, "FREEZES INTO A THIN SHEET", W / 2, 1460, 50, ICEC, seg(t, T_NIGHT, T_NIGHT + 0.3))
    text(c, "JUST A FEW MM OF ICE", W / 2, 1540, 40, WHITE, seg(t, T_THIN, T_THIN + 0.3), wt_="ExtraBold")
    cap(c, "THE SECRET: ICE", t, S[3], S[4] - 0.06, 320, 100, ICEC)


_PANES = [((80, 560), (520, 520), (560, 900), (120, 980)), ((520, 520), (1000, 560), (1020, 960), (560, 900)),
          ((120, 980), (560, 900), (600, 1360), (60, 1420)), ((560, 900), (1020, 960), (1000, 1400), (600, 1360)),
          ((60, 1420), (600, 1360), (620, 1820), (40, 1840)), ((600, 1360), (1000, 1400), (1040, 1840), (620, 1820))]


def sc_panes(c, t):
    playa_top(c, t, 0.6, 1.0)
    glow_blob(c, 900, 440, 300, GOLD, 0.35 * seg(t, T_SUNNY - 0.2, T_SUNNY + 0.4))
    br = seg(t, T_BREAKS - 0.1, T_BREAKS + 0.4)
    drift = 120 * smooth(seg(t, T_BREEZE, S[5]))
    for i, pane in enumerate(_PANES):
        dx = drift * (0.7 + 0.3 * (i % 2)); dy = -drift * 0.25
        pts = [(x + dx * br, y + dy * br) for x, y in pane]
        fill(c, poly(*pts), ICEC, 0.14); stroke(c, poly(*pts), ICEC, 4, 0.4 + 0.6 * br, 0.8)
    for j, (rx, ry) in enumerate(((300, 760), (740, 1180), (330, 1600))):
        x = rx + drift * 0.9
        if drift > 1: stroke(c, line((rx, ry), (x, ry - drift * 0.22)), TRAIL, 8, 1, 0.7)
        rock(c, x, ry - drift * 0.22, 36, 1.0, j + 1)
    if t >= T_BREEZE - 0.2:
        for j in range(4):
            yy = 640 + j * 300; xx = ((t * 260 + j * 200) % 1300) - 150
            stroke(c, line((xx, yy), (xx + 110, yy)), WHITE, 4, 0.7, 0.4)
            stroke(c, poly((xx + 110, yy), (xx + 92, yy - 10), (xx + 92, yy + 10)), WHITE, 4, 0.7, 0.4)
    label(c, "ICE PANES", 330, 1250, 46, ICEC, br)
    label(c, "LIGHT WIND", 780, 600, 46, WHITE, seg(t, T_BREEZE, T_BREEZE + 0.3))
    cap(c, "SUN CRACKS THE ICE", t, S[4], T_BREEZE - 0.05, 320, 90, GOLD)
    cap(c, "WIND PUSHES THE PANES", t, T_BREEZE, S[5] - 0.06, 320, 80, WHITE)


def sc_speed(c, t):
    stage(c, t, ground=True)
    k = seg(t, S[5], S[6])
    rx = lerp(360, 420, k)
    stroke(c, line((-20, G + 8), (rx - 60, G + 8)), TRAIL, 8, 0.7, 0.6)
    watt(c, lerp(80, 1100, k), G, 0.8, t, walk=t * 9, look=1.0)
    rock(c, rx, G - 40, 60, 1.0, 1)
    text(c, "ROCK: 2 TO 5 M PER MINUTE", W / 2, 640, 52, TRAIL, seg(t, T_FEW, T_FEW + 0.3))
    text(c, "YOU WALKING: ABOUT 80", W / 2, 730, 46, WHITE, seg(t, T_SLOW, T_SLOW + 0.3), wt_="ExtraBold")
    cap(c, "A SLOW-MOTION SLIDE", t, S[5], S[6] - 0.06, 320, 88, WHITE)


def sc_follow(c, t):
    playa_top(c, t)
    trail(c, TR1, 1.0); trail(c, TR2, 1.0, 1.0, 8)
    rock(c, *point_on(TR1, 1.0), 46, 1.0, 1); rock(c, *point_on(TR2, 1.0), 34, 1.0, 3)
    cap(c, "PUSHED BY ICE AND WIND", t, S[6], END, 320, 80, TRAIL)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_mystery), (S[2] - 0.04, sc_gps), (S[3] - 0.04, sc_pond),
          (S[4] - 0.04, sc_panes), (S[5] - 0.04, sc_speed), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_HUND, "ding"), (S[1] - 0.04, "cut"), (T_NOB, "ask"), (S[2] - 0.04, "cut"),
                   (T_CAUGHT, "land"), (S[3] - 0.04, "cut"), (T_ICE, "ding2"), (T_THIN, "ding"), (S[4] - 0.04, "cut"),
                   (T_BREAKS, "pick"), (S[5] - 0.04, "cut"), (T_FEW, "ding"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "Em"), (S[4], S[5], "G"), (S[5], S[6], "C"), (S[6], END + 1, "F")],
    riser=(T_GPS, T_CAUGHT), hush=(S[1] + 0.2, S[2] - 0.2),
    sheet=[0.0, T_THEM + 0.3, T_HUND + 0.6, T_NOB + 0.6, T_2013 + 0.4, T_GPS + 0.5, T_CAUGHT + 0.5, T_POND + 0.5, T_NIGHT + 0.8,
           T_THIN + 0.4, T_BREAKS + 0.5, T_BREEZE + 1.2, T_SHOVE + 0.5, T_FEW + 0.5, T_SLOW + 0.5, S[6] + 0.8])
