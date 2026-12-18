# -*- coding: utf-8 -*-
"""WL-342 "What If You Lived on a Planet With No Night?" -- Mar 29 2027, B slot. Neon kit episode.

Spine: hook (on some planets the Sun never sets) -> why (tidal locking: one face always toward the star) ->
day side bakes under a motionless sun -> night side freezes -> the livable band is the terminator, an endless
sunset -> value (Proxima b, nearest known exoplanet, may be one). Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-342", "slug": "no-night",
    "title": "What If You Lived on a Planet With No Night?",
    "lines": ['On some planets, the Sun never sets. Half the world is day, forever.', "They're tidally locked. One side always faces their star.", 'The day side bakes under a sun that never moves.', 'The night side freezes in endless dark.', 'The best place to live would be the thin ring in between, in a sunset that never ends.', 'Proxima b, the nearest known planet beyond our Sun, may be just like that.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Tidal locking: rotation period = orbital period, one hemisphere always faces the star', 'Close-in planets of red dwarfs are expected to be tidally locked; terminator zone discussed as most temperate (e.g. NASA Exoplanet Exploration)', 'Proxima Centauri b (4.2 ly, nearest known exoplanet) is likely tidally locked (Anglada-Escude et al., Nature 2016)'],
    "next_tease": "WHY DOES THE NORTH STAR CHANGE OVER TIME?",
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


T_SETS = CW("sets", S[0], S[0] + 1.6)
T_FOREVER = CW("forever", S[0], S[0] + 3.6)
T_LOCK = CW("locked", S[1], S[1] + 1.2)
T_FACES = CW("faces", S[1], S[1] + 2.4)
T_BAKES = CW("bakes", S[2], S[2] + 1.0)
T_FREEZE = CW("freezes", S[3], S[3] + 1.0)
T_RING = CW("ring", S[4], S[4] + 2.6)
T_SUNSET = CW("sunset", S[4], S[4] + 3.8)
T_PROX = CW("Proxima", S[5], S[5] + 0.2)

STAR = (255, 140, 70)
DAY = (255, 190, 90)
NIGHT = (40, 60, 120)
ICE = (170, 210, 255)


def star(c, x, y, r, t, a=1.0, color=STAR):
    glow_blob(c, x, y, r * 2.4, color, 0.35 * a)
    fill(c, circle(x, y, r), color, a)
    fill(c, circle(x - r * 0.25, y - r * 0.25, r * 0.5), (255, 220, 150), 0.5 * a)


def planet(c, x, y, r, a=1.0, lit_from=math.pi, ring=0.0):
    """half lit (toward lit_from angle), half dark; optional glowing terminator band"""
    fill(c, circle(x, y, r), NIGHT, 0.9 * a)
    c.save(); c.clipPath(circle(x, y, r), doAntiAlias=True)
    dx, dy = math.cos(lit_from), math.sin(lit_from)
    # lit half: big rect on the star side
    c.translate(x, y); c.rotate(math.degrees(lit_from))
    fill(c, poly((0, -r), (r, -r), (r, r), (0, r)), DAY, 0.9 * a)
    if ring > 0:
        fill(c, poly((-r * 0.08, -r), (r * 0.08, -r), (r * 0.08, r), (-r * 0.08, r)), (255, 110, 150), 0.8 * ring * a)
    c.restore()
    stroke(c, circle(x, y, r), WHITE, 3, 0.6 * a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=False)
    star(c, 130, 900, 110, t, 1.0)
    planet(c, 640, 900, 260, seg(t, 0.05, 0.3), lit_from=math.pi)
    if t >= T_SETS:
        text(c, "DAY", 520, 900, 56, (60, 30, 0), seg(t, T_SETS, T_SETS + 0.3))
        text(c, "NIGHT", 770, 900, 56, ICE, seg(t, T_SETS, T_SETS + 0.3))
    if t >= T_FOREVER:
        text(c, "FOREVER", 640, 1270, 70, GOLD, seg(t, T_FOREVER, T_FOREVER + 0.3))
    cap(c, "THE SUN NEVER SETS", t, 0.1, S[1] - 0.08, 330, 86, WHITE)


def sc_lock(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 960
    star(c, cx, cy, 80, t, 1.0)
    stroke(c, circle(cx, cy, 330), DIM, 3, 0.6, 0.3, dash=[12, 12])
    ang0 = (t - S[1]) * 0.9
    for k in range(4):
        ang = ang0 + k * math.pi / 2
        px, py = cx + math.cos(ang) * 330, cy + math.sin(ang) * 330
        planet(c, px, py, 62, 1.0, lit_from=ang + math.pi)
        # the same marked spot always points at the star
        mx, my = px - math.cos(ang) * 62, py - math.sin(ang) * 62
        fill(c, circle(mx, my, 10), RED, 1.0)
    if t >= T_LOCK:
        text(c, "TIDALLY LOCKED", W / 2, 1420, 66, GOLD, seg(t, T_LOCK, T_LOCK + 0.3))
    if t >= T_FACES:
        text(c, "SAME FACE ALWAYS TOWARD THE STAR", W / 2, 1500, 36, WHITE, seg(t, T_FACES, T_FACES + 0.3), wt_="ExtraBold")
    cap(c, "ONE SIDE ALWAYS FACES IT", t, S[1], S[2] - 0.08, 330, 72, WHITE)


def scape(c, t, day=True):
    stage(c, t, ground=False)
    if day:
        sh = skia.GradientShader.MakeLinear([(0, 300), (0, G)], [col((90, 40, 20)), col((200, 110, 50))])
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, G), skia.Paint(Shader=sh))
    land = poly((-20, G), (180, G - 90), (360, G - 40), (560, G - 140), (780, G - 60), (1100, G - 120), (1100, H), (-20, H))
    fill(c, land, (60, 30, 20) if day else (20, 28, 60), 1.0)
    stroke(c, poly((-20, G), (180, G - 90), (360, G - 40), (560, G - 140), (780, G - 60), (1100, G - 120), close=False),
           DAY if day else ICE, 4, 0.9, 0.5)


def sc_day(c, t):
    scape(c, t, True)
    star(c, W / 2, 620, 140, t, 1.0, (255, 170, 90))
    for i in range(5):                                       # heat shimmer
        y = 1080 + i * 40
        pth = skia.Path()
        for j in range(61):
            x = j * W / 60
            yy = y + 6 * math.sin(x / 40 + t * 6 + i)
            (pth.moveTo if j == 0 else pth.lineTo)(x, yy)
        stroke(c, pth, (255, 200, 120), 2, 0.35, 0.2)
    N.character(c, 760, G - 60, 0.9, t, 1.0, fear=0.4)
    if t >= T_BAKES:
        text(c, "ETERNAL NOON", W / 2, 880, 58, WHITE, seg(t, T_BAKES, T_BAKES + 0.3))
    cap(c, "THE DAY SIDE BAKES", t, S[2], S[3] - 0.08, 330, 86, WHITE)


def sc_night(c, t):
    scape(c, t, False)
    for i in range(7):                                       # ice shards
        x = 120 + i * 140
        sp = poly((x - 30, G - 60), (x, G - 200 - (i % 3) * 50), (x + 30, G - 60))
        fill(c, sp, ICE, 0.25); stroke(c, sp, ICE, 3, 0.9, 0.5)
    N.character(c, 520, G - 40, 0.9, t, 1.0, fear=0.6)
    if t >= T_FREEZE:
        text(c, "ENDLESS NIGHT", W / 2, 760, 62, ICE, seg(t, T_FREEZE, T_FREEZE + 0.3))
    cap(c, "THE NIGHT SIDE FREEZES", t, S[3], S[4] - 0.08, 330, 78, WHITE)


def sc_ring(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_RING - 0.3, T_RING + 0.3)
    star(c, 110, 820, 80, t, 1.0)
    planet(c, 600, 820, 280, 1.0, lit_from=math.pi, ring=k)
    if t >= T_RING:
        text(c, "THE TWILIGHT RING", 600, 1180, 52, PINK, seg(t, T_RING, T_RING + 0.3))
        text(c, "(THE TERMINATOR)", 600, 1240, 36, DIM, seg(t, T_RING + 0.1, T_RING + 0.4), wt_="ExtraBold")
    if t >= T_SUNSET - 0.2:
        a = seg(t, T_SUNSET - 0.2, T_SUNSET + 0.3)
        hz = 1560
        sh = skia.GradientShader.MakeLinear([(0, 1330), (0, hz)], [col((60, 30, 90), 0), col((255, 110, 120), 0.6)])
        c.drawRect(skia.Rect.MakeLTRB(0, 1330, W, hz), skia.Paint(Shader=sh, Color=col(WHITE, a)))
        star(c, 250, hz, 60, t, a)
        fill(c, poly((0, hz), (W, hz), (W, H), (0, H)), (20, 14, 40), a)
        stroke(c, line((0, hz), (W, hz)), PINK, 4, a, 0.6)
        N.character(c, 700, hz, 0.8, t, a)
    cap(c, "LIVE ON THE EDGE", t, S[4], S[5] - 0.08, 330, 86, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    star(c, 260, 860, 120, t, 1.0, (255, 90, 60))
    planet(c, 760, 900, 130, 1.0, lit_from=math.pi)
    if t >= T_PROX:
        text(c, "PROXIMA b", 760, 1120, 64, GOLD, seg(t, T_PROX, T_PROX + 0.3))
        text(c, "4.2 LIGHT-YEARS AWAY", 760, 1200, 40, WHITE, seg(t, T_PROX + 0.15, T_PROX + 0.45), wt_="ExtraBold")
        text(c, "LIKELY TIDALLY LOCKED", W / 2, 1420, 46, PINK, seg(t, T_PROX + 0.5, T_PROX + 0.8))
    cap(c, "OUR NEAREST KNOWN PLANET", t, S[5], S[6] - 0.02, 330, 72, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_lock), (S[2] - 0.04, sc_day), (S[3] - 0.04, sc_night),
          (S[4] - 0.04, sc_ring), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_FOREVER, "ding"), (S[1] - 0.04, "cut"), (T_LOCK, "land"), (S[2] - 0.04, "cut"),
                   (T_BAKES, "whoosh"), (S[3] - 0.04, "cut"), (T_FREEZE, "ding"), (S[4] - 0.04, "cut"), (T_RING, "land"),
                   (S[5] - 0.04, "cut"), (T_PROX, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Em"), (S[4], S[5], "F"), (S[5], END + 1, "Am")],
    riser=(T_RING - 0.6, T_RING + 0.2), hush=(T_PROX - 0.1, T_PROX + 0.5),
    sheet=[0.0, T_FOREVER + 0.5, T_FACES + 0.5, T_BAKES + 0.6, T_FREEZE + 0.6, T_RING + 0.5, T_SUNSET + 0.6, T_PROX + 0.9])
