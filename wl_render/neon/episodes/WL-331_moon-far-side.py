# -*- coding: utf-8 -*-
"""WL-331 "Why Isn't the "Dark Side" of the Moon Dark?" — Mar 24 2027, A slot. Neon kit episode.

Spine: hook (the "dark side" gets as much sunlight as the near side) -> "dark" meant hidden, not unlit ->
the Moon spins once per orbit, so one face always points at Earth -> tidal locking -> at new Moon our side is
black while the far side is in full daylight -> value: not the dark side, the far side. Follow + UP NEXT.
"""
SPEC = {'id': 'WL-331', 'slug': 'moon-far-side', 'title': 'Why Isn\'t the "Dark Side" of the Moon Dark?', 'lines': ['The dark side of the Moon gets just as much sunlight as the side we see.', "We call it dark because it's hidden from us, not because it's unlit.", 'The Moon spins exactly once per orbit, so one face always points at Earth.', "That's tidal locking. Earth's pull slowed its spin until the two matched.", 'At new Moon, when our side looks black, the far side is in full daylight.', "So it's not the dark side. It's the far side.", 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ["NASA: the far side receives as much sunlight as the near side; 'dark' meant unseen/unknown", "Tidal locking: Moon's rotation period = orbital period (~27.3 days), so the same hemisphere faces Earth", 'At new Moon the near side is unlit and the far side is fully lit'], 'next_tease': 'WHAT IF YOU TRAVELED TO THE EDGE OF THE UNIVERSE?'}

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


T_SUN = CW("sunlight", S[0], S[0] + 2.4)
T_HID = CW("hidden", S[1], S[1] + 1.6)
T_UNLIT = CW("unlit", S[1], S[1] + 2.8)
T_ONCE = CW("once", S[2], S[2] + 1.2)
T_FACE = CW("face", S[2], S[2] + 2.6)
T_TIDAL = CW("tidal", S[3], S[3] + 0.3)
T_SLOW = CW("slowed", S[3], S[3] + 1.6)
T_BLACK = CW("black", S[4], S[4] + 1.6)
T_DAY = CW("daylight", S[4], S[4] + 3.0)
T_FAR = CW("far", S[5], S[5] + 1.8)

MOONC = (215, 215, 225); SUNC = (255, 205, 70); EARTHC = (70, 140, 230)


def sun(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.0, SUNC, 0.35 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(SUNC, a)))
    for i in range(10):
        an = i * math.pi / 5 + t * 0.3
        stroke(c, line((x + math.cos(an) * r * 1.2, y + math.sin(an) * r * 1.2), (x + math.cos(an) * r * 1.45, y + math.sin(an) * r * 1.45)), SUNC, 5, a, 0.6)


def earth(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(EARTHC, a)))
    for (dx, dy, rr) in ((-0.3, -0.2, 0.35), (0.25, 0.3, 0.28), (0.35, -0.35, 0.18)):
        c.drawCircle(x + dx * r, y + dy * r, rr * r, skia.Paint(AntiAlias=True, Color=col((90, 190, 120), a * 0.9)))
    stroke(c, circle(x, y, r), (140, 190, 255), 3, a, 0.4)


def moon(c, x, y, r, light_dir, a=1.0, mark=None):
    """light_dir: angle (rad) the sunlight comes FROM; the half facing it is lit. mark: angle of a red home-face dot"""
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((40, 44, 60), a)))
    c.save()
    pth = skia.Path(); pth.addCircle(x, y, r); c.clipPath(pth, doAntiAlias=True)
    c.translate(x, y); c.rotate(math.degrees(light_dir))
    c.drawRect(skia.Rect.MakeLTRB(0, -r, r, r), skia.Paint(AntiAlias=True, Color=col(MOONC, a)))
    c.restore()
    for (dx, dy, rr) in ((-0.35, -0.25, 0.16), (0.2, 0.35, 0.12), (0.3, -0.3, 0.1), (-0.1, 0.1, 0.08)):
        stroke(c, circle(x + dx * r, y + dy * r, rr * r), (150, 150, 165), 2.5, 0.6 * a, 0.0)
    stroke(c, circle(x, y, r), MOONC, 3, a, 0.4)
    if mark is not None:
        c.drawCircle(x + math.cos(mark) * r * 0.78, y + math.sin(mark) * r * 0.78, r * 0.13, skia.Paint(AntiAlias=True, Color=col(RED, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    sun(c, 150, 1000, 90, t)
    moon(c, 560, 1000, 150, math.pi, 1.0)          # lit from the left (the Sun); the far side faces the Sun
    earth(c, 950, 1000, 80)
    text(c, "FAR SIDE", 470, 800, 38, SUNC, 1.0, wt_="Black")
    text(c, "NEAR SIDE", 690, 1210, 34, DIM, 1.0, wt_="ExtraBold")
    if t >= T_SUN:
        text(c, "SAME SUNLIGHT", W / 2, 1420, 58, SUNC, seg(t, T_SUN, T_SUN + 0.4), wt_="Black")
    cap(c, "THE 'DARK SIDE' ISN'T DARK", t, 0.0, S[1] - 0.08, 300, 62, WHITE)


def sc_hidden(c, t):
    stage(c, t, ground=False)
    moon(c, W / 2, 980, 260, math.pi * 0.0 + seg(t, S[1], S[2]) * 0.6, 1.0)
    if t >= T_HID:
        a = seg(t, T_HID, T_HID + 0.4)
        text(c, "HIDDEN FROM US", W / 2, 1360, 54, CYAN, a, wt_="Black")
    if t >= T_UNLIT:
        a = seg(t, T_UNLIT, T_UNLIT + 0.4)
        text(c, "NOT UNLIT", W / 2, 1440, 54, SUNC, a, wt_="Black")
    cap(c, "DARK = UNSEEN", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def sc_lock(c, t):
    stage(c, t, ground=False)
    ex, ey, R = W / 2, 1060, 320
    stroke(c, circle(ex, ey, R), DIM, 3, 0.7, 0.3, dash=[10, 10])
    earth(c, ex, ey, 90)
    ang = -math.pi / 2 + (t - S[2]) * 0.9
    mx, my = ex + math.cos(ang) * R, ey + math.sin(ang) * R
    moon(c, mx, my, 70, math.pi, 1.0, mark=ang + math.pi)   # red home face always points at Earth
    if t >= T_ONCE:
        text(c, "1 SPIN = 1 ORBIT", W / 2, 580, 54, WHITE, seg(t, T_ONCE, T_ONCE + 0.4) * (1 - seg(t, T_TIDAL - 0.2, T_TIDAL)), wt_="Black")
    if t >= T_FACE:
        text(c, "SAME FACE TO EARTH", W / 2, 1570, 44, RED, seg(t, T_FACE, T_FACE + 0.4), wt_="Black")
    if t >= T_TIDAL:
        text(c, "TIDAL LOCKING", W / 2, 580, 66, CYAN, seg(t, T_TIDAL, T_TIDAL + 0.4), wt_="Black")
    cap(c, "ONE FACE, ALWAYS", t, S[2], S[4] - 0.08, 300, 66, WHITE)


def sc_newmoon(c, t):
    stage(c, t, ground=False)
    sun(c, 140, 1000, 85, t)
    moon(c, 560, 1000, 150, math.pi, 1.0)
    earth(c, 960, 1000, 80)
    stroke(c, line((240, 1000), (400, 1000)), SUNC, 4, 0.6, 0.6, dash=[14, 10])
    if t >= T_BLACK:
        a = seg(t, T_BLACK, T_BLACK + 0.4)
        text(c, "OUR SIDE: BLACK", 760, 1260, 40, DIM, a, wt_="Black")
        text(c, "(NEW MOON)", 760, 1310, 30, DIM, a, wt_="ExtraBold")
    if t >= T_DAY:
        text(c, "FAR SIDE: FULL DAYLIGHT", W / 2, 720, 48, SUNC, seg(t, T_DAY, T_DAY + 0.4), wt_="Black")
    cap(c, "AT NEW MOON", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    moon(c, W / 2, 1000, 230, math.pi * 1.0, 1.0)
    a = seg(t, S[5] + 0.1, S[5] + 0.4)
    text(c, "DARK SIDE", W / 2, 620, 60, DIM, a, wt_="Black")
    stroke(c, line((W / 2 - 180, 620), (W / 2 + 180, 620)), RED, 8, seg(t, S[5] + 0.6, S[5] + 0.9), 0.8)
    if t >= T_FAR:
        text(c, "FAR SIDE", W / 2, 1380, 76, SUNC, seg(t, T_FAR, T_FAR + 0.4), 0.85 + 0.15 * back(seg(t, T_FAR, T_FAR + 0.4)), wt_="Black")
    cap(c, "IT'S THE FAR SIDE", t, S[5], S[6] - 0.02, 300, 66, SUNC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_hidden), (S[2] - 0.04, sc_lock), (S[4] - 0.04, sc_newmoon), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_TIDAL, "ding"), (S[4] - 0.04, "cut"),
         (T_DAY, "ding2"), (S[5] - 0.04, "cut"), (T_FAR, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_BLACK, T_DAY), hush=(T_TIDAL - 0.05, T_TIDAL + 0.4),
    sheet=[0.05, T_SUN + 0.5, T_HID + 0.5, T_UNLIT + 0.5, T_ONCE + 0.5, T_FACE + 0.5, T_TIDAL + 0.6,
           T_BLACK + 0.5, T_DAY + 0.5, T_FAR + 0.6])
