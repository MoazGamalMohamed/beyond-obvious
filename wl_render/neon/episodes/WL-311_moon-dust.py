# -*- coding: utf-8 -*-
"""WL-311 "Why Did Moon Dust Smell Like Gunpowder?" -- Mar 14 2027, A slot. Neon kit episode.

Spine: hook (every Apollo moonwalker: the Moon smells like spent gunpowder) -> dust clung to suits, came inside ->
Earth: wind and water round every grain; the Moon has neither -> moon dust stays jagged, freshly broken, like crushed
glass -> raw surfaces may react with cabin oxygen and moisture, giving the burnt smell -> mystery: back on Earth the
samples lost the smell. Sources: NASA Apollo crew reports (Cernan, Schmitt, Apollo 16/17); NASA Science "The Mysterious
Smell of Moondust" (2006); lunar regolith is unweathered (no erosion by wind or water).
"""
SPEC = {
    "id": "WL-311", "slug": "moon-dust",
    "title": "Why Did Moon Dust Smell Like Gunpowder?",
    "lines": [
        "Apollo moonwalkers kept saying the same thing: the Moon smells like spent gunpowder.",
        "The dust clung to their suits and came back inside the lander with them.",
        "On Earth, wind and water wear every grain smooth. The Moon has neither.",
        "So moon dust stays jagged, like crushed glass, its edges freshly broken.",
        "Those raw edges may react with the cabin's air, giving off a burnt smell.",
        "And the mystery stuck, because back on Earth, the samples lost their smell.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Apollo astronauts (e.g. Gene Cernan, Apollo 17) described lunar dust in the cabin as smelling like spent gunpowder (NASA Science, 2006)",
        "Lunar regolith grains are sharp and glassy: no wind or water erosion on the Moon",
        "One hypothesis: freshly fractured grain surfaces reacting with cabin oxygen/humidity; returned samples, long exposed to air, no longer smell",
    ],
    "next_tease": "WHAT IF YOU SKYDIVED FROM THE EDGE OF SPACE?",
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
T_SAME = CW("same", S[0], S[0] + 1.4)
T_GUN = CW("gunpowder", S[0], S[0] + 3.4)
T_CLUNG = CW("clung", S[1], S[1] + 0.8)
T_LANDER = CW("lander", S[1], S[1] + 2.6)
T_WIND = CW("wind", S[2], S[2] + 1.0)
T_NEITHER = CW("neither", S[2], S[2] + 3.0)
T_JAG = CW("jagged", S[3], S[3] + 1.2)
T_BROKEN = CW("broken", S[3], S[3] + 3.2)
T_REACT = CW("react", S[4], S[4] + 1.0)
T_BURNT = CW("burnt", S[4], S[4] + 3.0)
T_LOST = CW("lost", S[5], S[5] + 3.2)

MOONG = (150, 155, 170)
DUST = (120, 122, 135)
SMOKE = (210, 190, 160)
VISOR = (255, 190, 70)


def moon_ground(c, y, a=1.0):
    p = skia.Path(); p.moveTo(-40, y)
    for i in range(1, 25):
        x = -40 + i * 50; p.lineTo(x, y + 10 * math.sin(i * 1.7))
    p.lineTo(W + 40, H + 40); p.lineTo(-40, H + 40); p.close()
    fill(c, p, (55, 58, 72), 0.95 * a); stroke(c, p, MOONG, 4, a, 0.4)
    for cx, cw in ((220, 120), (760, 90), (520, 60)):
        stroke(c, skia.Path().addOval(skia.Rect.MakeLTRB(cx - cw / 2, y + 60, cx + cw / 2, y + 85)) if False else
               (lambda q: (q.addOval(skia.Rect.MakeLTRB(cx - cw / 2, y + 60, cx + cw / 2, y + 88)), q)[1])(skia.Path()), MOONG, 3, 0.6 * a, 0.2)


def astronaut(c, x, y, s, t, a=1.0, dust=0.0):
    """Apollo moonwalker, standing, feet at (x, y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    suit = (235, 238, 245); edge = (160, 170, 195)
    def rr(l, tp, r, b, rad, colr=suit):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(l, tp, r, b), rad, rad)
        fill(c, p, colr, 0.96 * a); stroke(c, p, edge, 3, a, 0.3)
    rr(-95, -430, 95, -210, 30, (200, 205, 220))                     # backpack (behind)
    for sx in (-1, 1):
        rr(sx * 60 - 34, -200, sx * 60 + 34, -20, 24)                 # legs
        rr(sx * 60 - 42, -36, sx * 60 + 42, 0, 14, (200, 205, 220))  # boots
        rr(sx * 112 - 28, -380, sx * 112 + 28, -230, 22)              # arms
        rr(sx * 112 - 26, -240, sx * 112 + 26, -200, 14, (200, 205, 220))   # gloves
    rr(-85, -400, 85, -180, 36)                                        # torso
    c.drawCircle(0, -470, 78, skia.Paint(AntiAlias=True, Color=col(suit, a)))
    stroke(c, circle(0, -470, 78), edge, 3, a, 0.3)
    vz = skia.Path(); vz.addOval(skia.Rect.MakeLTRB(-58, -510, 58, -430))
    fill(c, vz, VISOR, 0.9 * a); stroke(c, vz, (255, 225, 150), 3, a, 0.6)
    c.drawOval(skia.Rect.MakeLTRB(-40, -500, -10, -485), skia.Paint(AntiAlias=True, Color=col(WHITE, 0.7 * a)))
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-40, -330, 40, -290)); fill(c, p, (90, 100, 140), a)   # chest unit
    if dust > 0:
        rs = np.random.RandomState(31)
        for i in range(int(70 * dust)):
            dx, dy = rs.uniform(-95, 95), rs.uniform(-200, -2)
            c.drawCircle(dx, dy, rs.uniform(3, 7), skia.Paint(AntiAlias=True, Color=col(DUST, 0.95 * a)))
    c.restore()


def lander(c, x, y, s, a=1.0):
    """Apollo lunar module, feet at y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    gold = (220, 170, 70); silv = (190, 195, 210)
    for sx in (-1, 1):
        stroke(c, line((sx * 100, -170), (sx * 190, -10)), silv, 6, a, 0.4)
        stroke(c, line((sx * 190, -10), (sx * 190, 0)), silv, 6, a, 0.4)
        c.drawOval(skia.Rect.MakeLTRB(sx * 190 - 34, -6, sx * 190 + 34, 8), skia.Paint(AntiAlias=True, Color=col(silv, a)))
    ds = poly((-130, -250), (130, -250), (150, -200), (150, -140), (-150, -140), (-150, -200))
    fill(c, ds, gold, 0.85 * a); stroke(c, ds, (255, 215, 130), 4, a, 0.5)
    asc = poly((-100, -250), (-110, -330), (-60, -400), (60, -400), (110, -340), (100, -250))
    fill(c, asc, silv, 0.9 * a); stroke(c, asc, WHITE, 4, a, 0.5)
    w = poly((-50, -370), (-20, -370), (-25, -340), (-55, -340)); fill(c, w, (20, 30, 60), a)
    stroke(c, line((60, -400), (70, -450)), silv, 4, a, 0.4)
    c.restore()


def wisp(c, x, y, t, a=1.0, h=200, ph=0.0, color=SMOKE):
    p = skia.Path(); p.moveTo(x, y)
    for k in range(1, 13):
        u = k / 12; p.lineTo(x + 22 * math.sin(u * 7 + t * 3 + ph), y - h * u)
    stroke(c, p, color, 5, a, 0.7)


def grain(c, x, y, r, jag, t, a=1.0, seed=1, color=MOONG, edges=0.0):
    """a dust grain: jag=0 smooth pebble, jag=1 shard"""
    rs = np.random.RandomState(seed); n = 9
    pts = []
    for i in range(n):
        ang = i / n * 2 * math.pi + rs.uniform(-0.15, 0.15)
        rr = r * (1 + jag * rs.uniform(-0.45, 0.35))
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    if jag < 0.2:
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - r, y - r * 0.78, x + r, y + r * 0.78))
    else:
        p = poly(*pts)
    fill(c, p, (70, 74, 92), 0.95 * a); stroke(c, p, color, 5, a, 0.6)
    if edges > 0 and jag >= 0.2:
        for i in range(0, n, 2):
            stroke(c, line(pts[i], pts[(i + 1) % n]), WHITE, 6, edges * a, 1.2)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_GUN, 12, 0.35), t):
        moon_ground(c, 1420)
        astronaut(c, W / 2, 1440, 1.25, t)
        if t >= T_GUN:
            a = seg(t, T_GUN, T_GUN + 0.4)
            for i, wx in enumerate((300, 780)):
                wisp(c, wx, 1100, t, a * 0.8, 260, i * 2)
            text(c, "\"SPENT GUNPOWDER\"", W / 2, 1610, 62, SMOKE, a, wt_="Black")
    cap(c, "THE MOON SMELLS LIKE...", t, 0.1, S[1] - 0.08, 300, 84, WHITE)


def sc_dust(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_LANDER - 0.2, S[2] - 0.2)
    with cam(c, 1.0, W / 2, 960, punch(t, T_CLUNG, 10, 0.3), t):
        moon_ground(c, 1420)
        lander(c, 760, 1430, 1.2)
        astronaut(c, lerp(280, 560, smooth(k)), 1440, 0.95, t, dust=seg(t, T_CLUNG - 0.2, T_CLUNG + 0.6))
        if t >= T_CLUNG:
            text(c, "DUST CLINGS", 280, 760, 50, DUST, seg(t, T_CLUNG, T_CLUNG + 0.3), wt_="Black")
        if t >= T_LANDER:
            text(c, "...AND RIDES INSIDE", W / 2, 1620, 50, WHITE, seg(t, T_LANDER, T_LANDER + 0.3), wt_="Black")
    cap(c, "IT CAME BACK INSIDE", t, S[1], S[2] - 0.08, 300, 88, WHITE)


def sc_compare(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_NEITHER, 10, 0.3), t):
        stroke(c, line((W / 2, 640), (W / 2, 1420)), DIM, 3, 0.7, 0.3)
        text(c, "EARTH", 270, 660, 54, CYAN, 1.0, wt_="Black")
        text(c, "MOON", 810, 660, 54, MOONG, 1.0, wt_="Black")
        kw = seg(t, T_WIND, T_WIND + 1.2)
        grain(c, 270, 1000, 120, 1 - kw, t, 1.0, 4, (170, 200, 230))
        if t >= T_WIND:
            rs = np.random.RandomState(2)
            for i in range(6):
                ph = (t * 1.2 + i / 6) % 1.0
                stroke(c, line((40 + 380 * ph, 860 + i * 50), (100 + 380 * ph, 860 + i * 50)), CYAN, 3, 0.6, 0.4)
            text(c, "WIND + WATER", 270, 1230, 40, CYAN, seg(t, T_WIND, T_WIND + 0.3), wt_="Black")
            text(c, "→ SMOOTH", 270, 1290, 40, CYAN, seg(t, T_WIND + 0.6, T_WIND + 1.0), wt_="Black")
        grain(c, 810, 1000, 120, 1.0, t, 1.0, 4)
        if t >= T_NEITHER:
            text(c, "NO WIND, NO WATER", 810, 1230, 38, MOONG, seg(t, T_NEITHER, T_NEITHER + 0.3), wt_="Black")
            text(c, "→ STAYS SHARP", 810, 1290, 38, MOONG, seg(t, T_NEITHER + 0.2, T_NEITHER + 0.5), wt_="Black")
    cap(c, "NOTHING WEARS IT DOWN", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def sc_jagged(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[3], S[4]), W / 2, 960, punch(t, T_JAG, 12, 0.35), t):
        grain(c, W / 2, 960, 300, 1.0, t, 1.0, 7, MOONG, edges=seg(t, T_BROKEN, T_BROKEN + 0.4))
        if t >= T_JAG:
            text(c, "LIKE CRUSHED GLASS", W / 2, 1420, 60, WHITE, seg(t, T_JAG, T_JAG + 0.3), wt_="Black")
        if t >= T_BROKEN:
            text(c, "FRESHLY BROKEN EDGES", W / 2, 1510, 46, GOLD, seg(t, T_BROKEN, T_BROKEN + 0.3), wt_="Black")
    cap(c, "MOON DUST IS SHARP", t, S[3], S[4] - 0.08, 300, 92, WHITE)


def sc_react(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_BURNT, 10, 0.3), t):
        grain(c, W / 2, 1050, 220, 1.0, t, 1.0, 7, MOONG, edges=1.0)
        rs = np.random.RandomState(12)
        for i in range(16):                                   # O2 molecules drifting in to the edges
            ph = (t * 0.6 + rs.uniform(0, 1)) % 1.0
            ang = rs.uniform(0, 2 * math.pi)
            r = lerp(380, 240, ph)
            mx, my = W / 2 + math.cos(ang) * r, 1050 + math.sin(ang) * r * 0.9
            for dx in (-10, 10):
                c.drawCircle(mx + dx, my, 10, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.8 * seg(t, T_REACT, T_REACT + 0.4))))
        text(c, "O₂ + H₂O IN CABIN AIR", W / 2, 640, 46, CYAN, seg(t, T_REACT, T_REACT + 0.3), wt_="Black")
        if t >= T_BURNT:
            for i, wx in enumerate((380, 540, 700)):
                wisp(c, wx, 860, t, seg(t, T_BURNT, T_BURNT + 0.4) * 0.8, 160, i * 1.5)
            text(c, "A BURNT SMELL (LEADING IDEA)", W / 2, 1520, 42, SMOKE, seg(t, T_BURNT, T_BURNT + 0.3), wt_="Black")
    cap(c, "RAW EDGES MEET AIR", t, S[4], S[5] - 0.08, 300, 92, WHITE)


def sc_lost(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_LOST, 12, 0.35), t):
        jar = skia.Path(); jar.addRoundRect(skia.Rect.MakeLTRB(360, 760, 720, 1240), 40, 40)
        fill(c, jar, (40, 60, 100), 0.35); stroke(c, jar, WHITE, 5, 1.0, 0.7)
        lid = skia.Path(); lid.addRoundRect(skia.Rect.MakeLTRB(340, 720, 740, 780), 16, 16)
        fill(c, lid, (90, 100, 140), 0.95); stroke(c, lid, WHITE, 4, 1.0, 0.5)
        rs = np.random.RandomState(5)
        for i in range(60):
            c.drawCircle(rs.uniform(390, 690), rs.uniform(1100, 1220), rs.uniform(4, 9), skia.Paint(AntiAlias=True, Color=col(DUST, 0.95)))
        text(c, "LUNAR SAMPLE", W / 2, 1000, 40, MOONG, 1.0, wt_="Black")
        if t >= T_LOST:
            text(c, "SMELL: GONE", W / 2, 1400, 70, RED, seg(t, T_LOST, T_LOST + 0.3), wt_="Black")
            text(c, "?", 860, 820, 150, GOLD, seg(t, T_LOST + 0.3, T_LOST + 0.6), wt_="Black")
    cap(c, "A MYSTERY TO THIS DAY", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 84, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_dust), (S[2] - 0.04, sc_compare), (S[3] - 0.04, sc_jagged),
          (S[4] - 0.04, sc_react), (S[5] - 0.04, sc_lost)]


def cues():
    c = [(0.02, "open"), (T_GUN, "ding"), (S[1] - 0.04, "cut"), (T_CLUNG, "pick"), (S[2] - 0.04, "cut"),
         (T_NEITHER, "no"), (S[3] - 0.04, "cut"), (T_JAG, "land"), (S[4] - 0.04, "cut"), (T_BURNT, "ding"),
         (S[5] - 0.04, "cut"), (T_LOST, "drop")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "Em"), (S[3], S[5], "C"), (S[5], END + 1, "Am")],
    riser=(T_JAG - 0.4, T_JAG + 0.2), hush=(T_LOST - 0.1, T_LOST + 0.4),
    sheet=[0.0, T_GUN + 0.5, T_CLUNG + 0.6, T_LANDER + 0.5, T_WIND + 1.0, T_NEITHER + 0.5, T_BROKEN + 0.4,
           T_BURNT + 0.5, T_LOST + 0.6])
