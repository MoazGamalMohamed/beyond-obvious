# -*- coding: utf-8 -*-
"""WL-332 "What If You Traveled to the Edge of the Universe?" — Mar 24 2027, B slot. Neon kit episode.

Spine: hook (even at light speed you could never reach the edge) -> farthest visible galaxies now ~46 billion
light-years away -> space keeps stretching, faster every year (accelerating expansion) -> far enough out,
galaxies recede faster than light: Hubble's law v = H0 d -> chase one at c and the gap still grows -> value:
most galaxies we see are already out of reach forever (cosmic event horizon). Follow + UP NEXT.
"""
SPEC = {'id': 'WL-332', 'slug': 'universe-edge', 'title': 'What If You Traveled to the Edge of the Universe?', 'lines': ['Even at the speed of light, you could never reach the edge of the universe.', 'The farthest galaxies we can see are now forty six billion light years away.', 'And the space between us keeps stretching, faster every year.', "Far enough out, galaxies recede faster than light. That's Hubble's law.", 'Chase one at light speed, and the gap between you still grows.', 'Most galaxies we can see today are already out of reach, forever.', 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ['Observable universe radius ~46 billion light-years (comoving), Planck 2018 cosmology', "Hubble's law v = H0 d: beyond the Hubble distance (~14 Gly) recession speed exceeds c; expansion is accelerating (dark energy)", 'Cosmic event horizon ~16-17 Gly: galaxies beyond it (the large majority of those we see) can never be reached (Davis & Lineweaver 2004)'], 'next_tease': 'WHY DOES A COMPASS GO HAYWIRE AT THE POLES?'}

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


T_NEVER = CW("never", S[0], S[0] + 2.0)
T_46 = CW("light", S[1], S[1] + 2.8)
T_STRETCH = CW("stretching", S[2], S[2] + 1.6)
T_FASTER = CW("faster", S[2], S[2] + 2.6)
T_RECEDE = CW("recede", S[3], S[3] + 1.0)
T_HUBBLE = CW("hubble", S[3], S[3] + 2.6)
T_GAP = CW("gap", S[4], S[4] + 1.6)
T_REACH = CW("reach", S[5], S[5] + 2.0)

VIOLET = (170, 130, 255)


def galaxy(c, x, y, s, t, a=1.0, color=VIOLET, spin=0.0):
    glow_blob(c, x, y, 60 * s, color, 0.30 * a)
    c.drawCircle(x, y, 9 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    for arm in range(2):
        p = skia.Path()
        for i in range(40):
            th = i * 0.13 + arm * math.pi + spin
            r = 6 * s + i * 1.4 * s
            px, py = x + math.cos(th) * r, y + math.sin(th) * r * 0.55
            (p.moveTo if i == 0 else p.lineTo)(px, py)
        stroke(c, p, color, 3.5 * s, a, 0.7)


def rocket(c, x, y, s, a=1.0, flame=0.0, t=0.0):
    p = skia.Path(); p.moveTo(x + 60 * s, y)
    p.cubicTo(x + 40 * s, y - 22 * s, x - 10 * s, y - 22 * s, x - 40 * s, y - 18 * s)
    p.lineTo(x - 40 * s, y + 18 * s)
    p.cubicTo(x - 10 * s, y + 22 * s, x + 40 * s, y + 22 * s, x + 60 * s, y); p.close()
    fill(c, p, WHITE, 0.18 * a); stroke(c, p, WHITE, 4, a, 0.5)
    for sg in (-1, 1):
        stroke(c, poly((x - 20 * s, y + sg * 18 * s), (x - 48 * s, y + sg * 40 * s), (x - 40 * s, y + sg * 18 * s), close=False), CYAN, 4, a, 0.5)
    c.drawCircle(x + 18 * s, y, 8 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))
    if flame > 0:
        fl = (0.8 + 0.2 * math.sin(t * 30))
        stroke(c, poly((x - 42 * s, y - 10 * s), (x - (60 + 50 * fl) * s, y), (x - 42 * s, y + 10 * s), close=False), GOLD, 5, a * flame, 1.0)


def field(c, t, scale, a=1.0, cx=W / 2, cy=1000, grey_out=None):
    rs = np.random.RandomState(11)
    for i in range(46):
        dx, dy = rs.uniform(-1, 1), rs.uniform(-1, 1)
        r = math.hypot(dx, dy)
        if r > 1: continue
        x, y = cx + dx * 420 * scale, cy + dy * 420 * scale
        colr = VIOLET
        if grey_out is not None and r > 0.33:
            colr = (90, 95, 120)
        galaxy(c, x, y, 0.35, t, a, colr, i)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    k = (t - 0.0)
    rocket(c, 240 + 30 * k, 1000, 1.3, 1.0, 1.0, t)
    stroke(c, line((330 + 30 * k, 1000), (700 + 25 * k, 1000)), RED, 4, 0.8, 0.6, dash=[14, 12])
    galaxy(c, 760 + 25 * k, 1000, 1.4, t, 1.0)
    text(c, "THE EDGE?", 760 + 25 * k, 840, 44, VIOLET, 1.0, wt_="Black")
    if t >= T_NEVER:
        text(c, "NEVER REACHED", W / 2, 1300, 66, RED, seg(t, T_NEVER, T_NEVER + 0.4), wt_="Black")
    cap(c, "EVEN AT LIGHT SPEED", t, 0.0, S[1] - 0.08, 300, 66, WHITE)


def sc_size(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, S[1], S[1] + 0.9))
    field(c, t, 1.0, 1.0)
    stroke(c, circle(W / 2, 1000, 430 * k), CYAN, 4, 0.9, 0.6, dash=[16, 12])
    c.drawCircle(W / 2, 1000, 10, skia.Paint(AntiAlias=True, Color=col(GOLD)))
    text(c, "US", W / 2, 1040, 28, GOLD, 1.0, wt_="Black")
    if t >= T_46:
        a = seg(t, T_46, T_46 + 0.4)
        text(c, "~4.6\u00d710\u00b9\u2070 LIGHT-YEARS", W / 2, 1520, 54, CYAN, a, wt_="Black")
        text(c, "TO THE FARTHEST GALAXIES WE SEE", W / 2, 1590, 32, WHITE, a, wt_="ExtraBold")
    cap(c, "46 BILLION LIGHT-YEARS", t, S[1], S[2] - 0.08, 300, 62, CYAN)


def sc_stretch(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[2], S[3])
    sc = 0.55 + 0.6 * k * k
    for gx in range(-3, 4):
        for gy in range(-3, 4):
            x, y = W / 2 + gx * 120 * sc, 1000 + gy * 120 * sc
            if 60 < x < W - 60 and 560 < y < 1500:
                galaxy(c, x, y, 0.3, t, 1.0, VIOLET, gx + gy)
    for gx in range(-3, 4):
        x = W / 2 + gx * 120 * sc
        if 40 < x < W - 40:
            stroke(c, line((x, 560), (x, 1480)), DIM, 1.5, 0.35, 0.0)
    if t >= T_STRETCH:
        text(c, "SPACE ITSELF STRETCHES", W / 2, 1580, 50, WHITE, seg(t, T_STRETCH, T_STRETCH + 0.4), wt_="Black")
    if t >= T_FASTER:
        text(c, "...FASTER EVERY YEAR", W / 2, 1650, 42, GOLD, seg(t, T_FASTER, T_FASTER + 0.4), wt_="Black")
    cap(c, "SPACE KEEPS STRETCHING", t, S[2], S[3] - 0.08, 300, 62, WHITE)


def sc_hubble(c, t):
    stage(c, t, ground=False)
    ox, oy, gw, gh = 190, 1380, 720, 640
    a = seg(t, S[3], S[3] + 0.3)
    stroke(c, line((ox, oy - gh), (ox, oy), (ox + gw, oy)), WHITE, 4, a, 0.3)
    text(c, "DISTANCE", ox + gw / 2, oy + 50, 30, DIM, a, wt_="ExtraBold")
    text(c, "SPEED", ox - 10, oy - gh - 40, 30, DIM, a, wt_="ExtraBold")
    k = eout(seg(t, S[3] + 0.2, T_HUBBLE))
    stroke(c, line((ox, oy), (ox + gw * k, oy - gh * k)), VIOLET, 7, 1.0, 0.9)
    yc = oy - gh * 0.45
    stroke(c, line((ox, yc), (ox + gw, yc)), GOLD, 4, a, 0.6, dash=[14, 10])
    text(c, "LIGHT SPEED  c", ox + gw - 130, yc - 36, 30, GOLD, a, wt_="Black")
    if t >= T_RECEDE and k > 0.5:
        g = seg(t, T_RECEDE, T_RECEDE + 0.4)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(ox + gw * 0.45, oy - gh, ox + gw, yc)); fill(c, p, RED, 0.10 * g)
        text(c, "FASTER THAN LIGHT", ox + gw * 0.72, oy - gh - 24, 34, RED, g, wt_="Black")
    if t >= T_HUBBLE:
        text(c, "HUBBLE'S LAW:  v = H\u2080 \u00d7 d", W / 2, 620, 50, CYAN, seg(t, T_HUBBLE, T_HUBBLE + 0.4), wt_="Black")
    cap(c, "FASTER THAN LIGHT", t, S[3], S[4] - 0.08, 300, 66, RED)


def sc_chase(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[4], S[5])
    rx = 180 + 120 * k
    gx = 560 + 360 * k
    rocket(c, rx, 1000, 1.2, 1.0, 1.0, t)
    galaxy(c, gx, 1000, 1.2, t)
    text(c, "YOU AT c", rx, 1120, 32, CYAN, 1.0, wt_="Black")
    if t >= T_GAP:
        g = seg(t, T_GAP, T_GAP + 0.3)
        dim_arrow(c, rx + 80, gx - 80, 880, "GAP GROWS", RED, g, px=44)
    cap(c, "THE GAP STILL GROWS", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    field(c, t, 1.0, 1.0, grey_out=True)
    stroke(c, circle(W / 2, 1000, 430), CYAN, 4, 0.8, 0.6, dash=[16, 12])
    stroke(c, circle(W / 2, 1000, 430 * 0.33), GREEN if False else (110, 240, 140), 5, seg(t, S[5], S[5] + 0.4), 0.8)
    text(c, "REACHABLE", W / 2, 1000 - 430 * 0.33 - 30, 30, (110, 240, 140), seg(t, S[5], S[5] + 0.4), wt_="Black")
    if t >= T_REACH:
        text(c, "THE REST: OUT OF REACH FOREVER", W / 2, 1560, 44, RED, seg(t, T_REACH, T_REACH + 0.4), wt_="Black")
    cap(c, "MOST ARE ALREADY GONE", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_size), (S[2] - 0.04, sc_stretch), (S[3] - 0.04, sc_hubble),
          (S[4] - 0.04, sc_chase), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_NEVER, "no"), (S[1] - 0.04, "cut"), (T_46, "ding"), (S[2] - 0.04, "cut"),
         (S[3] - 0.04, "cut"), (T_HUBBLE, "ding2"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_REACH, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_STRETCH, T_FASTER + 0.4), hush=(T_NEVER - 0.05, T_NEVER + 0.4),
    sheet=[0.05, T_NEVER + 0.5, T_46 + 0.6, T_STRETCH + 0.4, T_FASTER + 0.6, T_RECEDE + 0.6, T_HUBBLE + 0.6,
           T_GAP + 0.7, T_REACH + 0.6])
