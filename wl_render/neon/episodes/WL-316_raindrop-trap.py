# -*- coding: utf-8 -*-
"""WL-316 "What If You Shrank but a Raindrop Could Trap You?" -- Mar 16 2027, B slot. SEQUEL <- WL-118 (shrank to ant).
Angle (distinct from WL-284's puddle): getting WET is the trap -- the water film you carry, square-cube scaling.

Spine: hook (ant-sized, one raindrop could hold you prisoner) -> out of a bath you carry a film of water ~0.5 kg
(Haldane) -> shrink: the film scales with your skin (L^2), your weight with your volume (L^3) -> at ant size the
clinging water outweighs you several times -> a wet insect is held by surface tension, may stay stuck until it drowns
(Haldane) -> value: insects wear waxy, water-repellent coats. Named: square-cube law, surface tension.
Source: J.B.S. Haldane, "On Being the Right Size" (1926).
"""
SPEC = {
    "id": "WL-316", "slug": "raindrop-trap",
    "title": "What If You Shrank but a Raindrop Could Trap You?",
    "lines": [
        "Shrink to the size of an ant, and a single raindrop could hold you prisoner.",
        "Step out of a bath, and you carry a film of water weighing about half a kilo.",
        "Shrink down, and that film shrinks slowly, but your weight shrinks much faster.",
        "At ant size, the water clinging to you can weigh several times more than you.",
        "A wet insect is gripped by surface tension, and may stay stuck until it drowns.",
        "That's why so many insects wear waxy coats that water simply rolls off.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Haldane (1926): a man out of a bath carries a water film ~1/50 inch thick, roughly a pound; a wet fly must lift many times its own weight",
        "Square-cube law: clinging film ~ surface area ~ L^2, body weight ~ volume ~ L^3",
        "Haldane: an insect that 'falls into the grip of the surface tension of the water -- that is to say, gets wet -- is likely to remain so until it drowns'",
        "Many insects have waxy, hydrophobic cuticles and hairs that shed water",
    ],
    "next_tease": "WHY DOES THIS DESERT FILL WITH TURQUOISE LAKES?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_ANT = CW("ant", S[0], S[0] + 1.4)
T_PRISON = CW("prisoner", S[0], S[0] + 3.6)
T_BATH = CW("bath", S[1], S[1] + 1.0)
T_KILO = CW("kilo", S[1], S[1] + 3.6)
T_SLOW = CW("slowly", S[2], S[2] + 1.6)
T_FASTER = CW("faster", S[2], S[2] + 3.6)
T_SIZE = CW("size", S[3], S[3] + 0.8)
T_SEVERAL = CW("several", S[3], S[3] + 3.0)
T_SURF = CW("surface", S[4], S[4] + 1.6)
T_DROWN = CW("drowns", S[4], S[4] + 4.0)
T_WAXY = CW("waxy", S[5], S[5] + 2.0)
T_ROLLS = CW("rolls", S[5], S[5] + 3.6)

WATER = (120, 200, 255)
LEAF = (60, 150, 80)
ANTC = (60, 40, 35)


def drop_dome(c, x, y, r, t, a=1.0, dent=0.0):
    """a raindrop resting on a surface: a flattened dome with a bright skin"""
    p = skia.Path(); p.moveTo(x - r, y)
    p.cubicTo(x - r, y - r * 1.05, x - r * 0.2, y - r * 1.25 + dent * r * 0.25, x, y - r * 1.2 + dent * r * 0.3)
    p.cubicTo(x + r * 0.2, y - r * 1.25 + dent * r * 0.25, x + r, y - r * 1.05, x + r, y); p.close()
    fill(c, p, WATER, 0.28 * a); stroke(c, p, WATER, 6, a, 1.0)
    hl = skia.Path(); hl.addArc(skia.Rect.MakeLTRB(x - r * 0.75, y - r * 1.1, x + r * 0.2, y - r * 0.2), 200, 60)
    stroke(c, hl, WHITE, 6, 0.7 * a, 0.6)


def leaf_floor(c, y, a=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-40, y, W + 40, H + 40))
    fill(c, p, (22, 60, 40), 0.95 * a); stroke(c, line((-40, y), (W + 40, y)), LEAF, 5, a, 0.6)
    for i in range(6):
        stroke(c, line((i * 200 - 40, y + 40), (i * 200 + 120, y + 300)), LEAF, 3, 0.4 * a, 0.2)


def person(c, x, y, s, t, a=1.0, arm=None):
    N.character(c, x, y, s, t, a, arm=arm)


def ant(c, x, y, s, t, a=1.0):
    """side-view ant: head, thorax, big gaster, six jointed legs, elbowed antennae"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, lx in enumerate((-40, 0, 40)):
        ph = math.sin(t * 6 + k)
        stroke(c, poly((lx, -10), (lx - 30 + 8 * ph, -40), (lx - 50 + 8 * ph, 30), close=False), ANTC, 6, a, 0.2)
        stroke(c, poly((lx, -10), (lx + 30 - 8 * ph, -40), (lx + 50 - 8 * ph, 30), close=False), (90, 65, 55), 6, a, 0.2)
    for (cx, cy, rx, ry) in ((-110, -30, 70, 48), (0, -26, 52, 26), (100, -40, 44, 36)):
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
        fill(c, p, ANTC, a); stroke(c, p, (200, 150, 120), 3, a, 0.4)
    stroke(c, poly((120, -70), (150, -120), (200, -110), close=False), (200, 150, 120), 4, a, 0.3)
    stroke(c, poly((110, -72), (125, -130), (175, -140), close=False), (200, 150, 120), 4, a, 0.3)
    c.drawCircle(118, -44, 7, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    c.restore()


def film(c, x, y, s, a=1.0):
    """a glossy water film outline around a standing figure"""
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 70 * s, y - 290 * s, x + 70 * s, y), 70 * s, 70 * s)
    stroke(c, p, WATER, 8, 0.8 * a, 1.0)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_PRISON, 12, 0.35), t):
        leaf_floor(c, 1320)
        drop_dome(c, W / 2, 1320, 360, t)
        person(c, W / 2, 1300, 0.9, t, arm=(W / 2 + 70, 1300 - 330 + 20 * math.sin(t * 6)))
        if t >= T_PRISON:
            text(c, "TRAPPED", W / 2, 1520, 80, WATER, seg(t, T_PRISON, T_PRISON + 0.3), wt_="Black")
        if t >= T_ANT:
            text(c, "YOU, ANT-SIZED", W / 2, 760, 46, WHITE, seg(t, T_ANT, T_ANT + 0.3), wt_="Black")
    cap(c, "ONE RAINDROP, ONE PRISON", t, 0.1, S[1] - 0.08, 300, 76, WHITE)


def sc_bath(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_KILO, 10, 0.3), t):
        stroke(c, line((-40, 1350), (W + 40, 1350)), DIM, 4, 1.0, 0.5)
        person(c, W / 2, 1350, 1.5, t)
        film(c, W / 2, 1350, 1.5, seg(t, T_BATH, T_BATH + 0.4))
        rs = np.random.RandomState(2)
        for i in range(10):
            ph = (t * 0.9 + rs.uniform(0, 1)) % 1.0
            c.drawCircle(W / 2 + rs.uniform(-100, 100), lerp(950, 1340, ph), 7, skia.Paint(AntiAlias=True, Color=col(WATER, 0.8 * seg(t, T_BATH, T_BATH + 0.4))))
        if t >= T_KILO:
            text(c, "WATER FILM ≈ 0.5 kg", W / 2, 1480, 60, WATER, seg(t, T_KILO, T_KILO + 0.3), wt_="Black")
            text(c, "YOU ≈ 70 kg: NO PROBLEM", W / 2, 1570, 42, WHITE, seg(t, T_KILO + 0.3, T_KILO + 0.6), wt_="Black")
    cap(c, "OUT OF THE BATH", t, S[1], S[2] - 0.08, 300, 92, WHITE)


def sc_scale(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, S[2] + 0.2, T_FASTER + 0.4))
    L = lerp(1.0, 0.25, k)
    with cam(c, 1.0, W / 2, 960, punch(t, T_FASTER, 10, 0.3), t):
        cube(c, W / 2 - 200 * L, 1050 + 0 * L, 400 * L, t, 1.0, 0.6, color=WATER)
        x0 = 200
        stroke(c, line((x0, 1300), (x0 + 680 * L ** 2, 1300)), WATER, 46, 1.0, 0.8, core=False)
        text(c, "WATER FILM ~ L² (SKIN)", W / 2, 1240, 38, WATER, 1.0, wt_="Black")
        stroke(c, line((x0, 1440), (x0 + 680 * L ** 3, 1440)), GOLD, 46, 1.0, 0.8, core=False)
        text(c, "YOUR WEIGHT ~ L³", W / 2, 1380, 38, GOLD, 1.0, wt_="Black")
        if t >= T_FASTER:
            text(c, "SQUARE-CUBE LAW", W / 2, 1580, 60, WHITE, seg(t, T_FASTER, T_FASTER + 0.3), wt_="Black")
    cap(c, "WEIGHT SHRINKS FASTER", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def sc_heavy(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SEVERAL, 12, 0.35), t):
        stroke(c, line((-40, 1300), (W + 40, 1300)), DIM, 4, 1.0, 0.5)
        person(c, 300, 1300, 0.9, t)
        blob = skia.Path(); blob.addOval(skia.Rect.MakeLTRB(200, 1000, 400, 1300))
        fill(c, blob, WATER, 0.3 * seg(t, S[3], S[3] + 0.4)); stroke(c, blob, WATER, 6, seg(t, S[3], S[3] + 0.4), 0.9)
        # balance bars: you vs the water on you
        stroke(c, line((560, 1000), (720, 1000)), GOLD, 50, 1.0, 0.8, core=False)
        text(c, "YOU", 640, 920, 40, GOLD, 1.0, wt_="Black")
        kw = seg(t, T_SEVERAL - 0.2, T_SEVERAL + 0.6)
        stroke(c, line((560, 1180), (560 + 420 * eout(kw), 1180)), WATER, 50, 1.0, 0.8, core=False)
        text(c, "WATER ON YOU", 720, 1100, 40, WATER, 1.0, wt_="Black")
        if t >= T_SEVERAL:
            text(c, "SEVERAL TIMES HEAVIER", W / 2, 1480, 62, WATER, seg(t, T_SEVERAL, T_SEVERAL + 0.3), wt_="Black")
    cap(c, "AT ANT SIZE", t, S[3], S[4] - 0.08, 300, 100, WHITE)


def sc_trap(c, t):
    stage(c, t, ground=False)
    push = 0.5 + 0.5 * math.sin(t * 3)
    with cam(c, 1.0, W / 2, 960, punch(t, T_DROWN, 12, 0.35), t):
        leaf_floor(c, 1320)
        drop_dome(c, W / 2, 1320, 340, t, dent=push * seg(t, T_SURF, T_SURF + 0.4))
        person(c, W / 2, 1300, 0.9, t, arm=(W / 2 + 40, 1300 - 300 - 40 * push))
        if t >= T_SURF:
            text(c, "SURFACE TENSION", W / 2, 760, 64, WATER, seg(t, T_SURF, T_SURF + 0.3), wt_="Black")
            text(c, "THE SKIN WON'T LET GO", W / 2, 840, 40, WHITE, seg(t, T_SURF + 0.3, T_SURF + 0.6), wt_="ExtraBold")
        if t >= T_DROWN:
            text(c, "HALDANE, 1926", W / 2, 1520, 40, DIM, seg(t, T_DROWN, T_DROWN + 0.3), wt_="ExtraBold")
    cap(c, "GRIPPED BY THE DROP", t, S[4], S[5] - 0.08, 300, 92, WHITE)


def sc_wax(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_WAXY, 10, 0.3), t):
        leaf_floor(c, 1250)
        ant(c, W / 2, 1180, 2.0, t)
        stroke(c, line((W / 2 - 330, 1040), (W / 2 + 330, 1040)), CYAN, 4, seg(t, T_WAXY, T_WAXY + 0.3) * 0.6, 0.6, dash=[10, 10])
        for i, dx in enumerate((-160, 20, 180)):
            ph = seg(t, T_ROLLS - 0.3 + i * 0.15, T_ROLLS + 0.8 + i * 0.15)
            bx = W / 2 + dx + 260 * ph; by = 1010 + 260 * ein(ph)
            c.drawCircle(bx, by, 26, skia.Paint(AntiAlias=True, Color=col(WATER, 0.45)))
            stroke(c, circle(bx, by, 26), WATER, 4, 1.0, 0.8)
        if t >= T_WAXY:
            text(c, "WAXY, WATER-REPELLING COAT", W / 2, 760, 50, CYAN, seg(t, T_WAXY, T_WAXY + 0.3), wt_="Black")
        if t >= T_ROLLS:
            text(c, "DROPS JUST ROLL OFF", W / 2, 1500, 56, WATER, seg(t, T_ROLLS, T_ROLLS + 0.3), wt_="Black")
    cap(c, "INSECTS DRESS FOR RAIN", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 84, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_bath), (S[2] - 0.04, sc_scale), (S[3] - 0.04, sc_heavy),
          (S[4] - 0.04, sc_trap), (S[5] - 0.04, sc_wax)]


def cues():
    c = [(0.02, "open"), (T_PRISON, "land"), (S[1] - 0.04, "cut"), (T_KILO, "ding"), (S[2] - 0.04, "cut"),
         (T_FASTER, "pick"), (S[3] - 0.04, "cut"), (T_SEVERAL, "ding"), (S[4] - 0.04, "cut"), (T_DROWN, "drop"),
         (S[5] - 0.04, "cut"), (T_ROLLS, "pick")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "Dm"), (S[5], END + 1, "G")],
    riser=(T_SEVERAL - 0.4, T_SEVERAL + 0.2), hush=(T_DROWN - 0.1, T_DROWN + 0.4),
    sheet=[0.0, T_PRISON + 0.5, T_KILO + 0.6, T_SLOW + 0.3, T_FASTER + 0.6, T_SEVERAL + 0.6, T_DROWN + 0.5,
           T_WAXY + 0.4, T_ROLLS + 0.8])
