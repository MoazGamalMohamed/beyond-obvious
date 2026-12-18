# -*- coding: utf-8 -*-
"""WL-344 "What If You Could Hold a Piece of a Rainbow?" -- Mar 30 2027, B slot. Neon kit episode.

Spine: hook (you can never reach a rainbow: walk toward it and it walks away) -> why (a rainbow is an angle,
not a place) -> drops send light back at ~42 deg (refraction + one internal reflection) -> only the drops on
that cone around your eye light up for you -> the person beside you sees other drops -> every rainbow is
personal. Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-344", "slug": "rainbow",
    "title": "What If You Could Hold a Piece of a Rainbow?",
    "lines": ['You can never reach a rainbow. Walk toward it, and it walks away.', "That's because a rainbow isn't a thing in one place. It's an angle.", 'Raindrops bend sunlight back toward you at about forty-two degrees.', 'Only the drops sitting on that angle from your eye light up for you.', 'So the person next to you sees different drops, and their own rainbow.', 'Every rainbow is personal. No two people ever see the same one.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Primary rainbow: light refracted, reflected once inside drops, returning at ~42 deg from the antisolar point', "The bow is a cone centred on the observer's eye: each observer sees light from a different set of drops", 'Walking moves the cone with you, so a rainbow has no fixed location'],
    "next_tease": "HOW DO WHALES TALK ACROSS AN OCEAN?",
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


T_REACH = CW("reach", S[0], S[0] + 1.2)
T_AWAY = CW("away", S[0], S[0] + 3.8)
T_ANGLE = CW("angle", S[1], S[1] + 3.6)
T_BEND = CW("bend", S[2], S[2] + 1.2)
T_DEG = CW("degrees", S[2], S[2] + 3.6)
T_DROPS = CW("drops", S[3], S[3] + 1.0)
T_YOU = CW("you", S[3] + 2.0, S[3] + 3.4)
T_NEXT_ = CW("next", S[4], S[4] + 1.0)
T_OWN = CW("own", S[4], S[4] + 3.4)
T_PERS = CW("personal", S[5], S[5] + 1.4)

BOW = [(255, 70, 70), (255, 150, 50), (255, 230, 70), (90, 220, 110), (70, 160, 255), (150, 100, 255)]


def rainbow(c, cx, cy, r, a=1.0, w=16, trim=None):
    for i, cc in enumerate(BOW):
        rr = r - i * w
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(cx - rr, cy - rr, cx + rr, cy + rr), 180, 180)
        stroke(c, p, cc, w * 0.9, a, 0.6, trim=trim)


def hills(c):
    land = poly((-20, G), (220, G - 70), (480, G - 20), (760, G - 90), (1100, G - 30), (1100, H), (-20, H))
    fill(c, land, (16, 30, 40), 1.0)
    stroke(c, poly((-20, G), (220, G - 70), (480, G - 20), (760, G - 90), (1100, G - 30), close=False), (90, 200, 140), 4, 0.8, 0.4)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.3, S[1])
    rainbow(c, W / 2 + 200 * k, G, 470, seg(t, 0.05, 0.4))
    hills(c)
    N.character(c, 260 + 260 * k, G - 40, 0.9, t, 1.0, walk=t * 9 if t > 0.3 else 0.0)
    if t >= T_AWAY:
        text(c, "IT WALKS AWAY", W / 2, 1480, 60, GOLD, seg(t, T_AWAY, T_AWAY + 0.3))
    cap(c, "YOU CAN NEVER REACH IT", t, 0.1, S[1] - 0.08, 330, 74, WHITE)


def sun(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 2.2, GOLD, 0.3 * a); fill(c, circle(x, y, r), GOLD, a)


def sc_angle(c, t):
    stage(c, t, ground=True)
    ex, ey = 340, G - 150                    # your eye
    SX, SY = 80, G - 260
    sun(c, SX, SY, 55, 1.0)
    for i in range(26):                      # rain curtain ahead of you
        x = 600 + (i % 13) * 36; y0 = 480 + (i // 13) * 30 + ((t * 600 + i * 53) % 600)
        stroke(c, line((x, y0), (x - 6, y0 + 34)), (150, 190, 255), 3, 0.5, 0.2)
    # sunlight passes over your head; the dashed line is its continuation (the anti-solar direction)
    dx, dy = ex - SX, ey - SY
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    stroke(c, line((SX, SY), (ex + ux * 900, ey + uy * 900)), GOLD, 3, 0.6, 0.3, dash=[12, 10])
    N.character(c, ex, G, 0.8, t, 1.0)
    if t >= T_ANGLE - 0.3:
        a = seg(t, T_ANGLE - 0.3, T_ANGLE + 0.2)
        ang0 = math.atan2(uy, ux); ang = ang0 - math.radians(42)
        stroke(c, line((ex, ey), (ex + math.cos(ang) * 820, ey + math.sin(ang) * 820)), PINK, 6, a, 0.7)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(ex - 170, ey - 170, ex + 170, ey + 170), math.degrees(ang), 42)
        stroke(c, arc, WHITE, 4, a, 0.5)
        mid = ang0 - math.radians(21)
        text(c, "42°", ex + math.cos(mid) * 240, ey + math.sin(mid) * 240, 54, WHITE, a)
        text(c, "NOT A PLACE. AN ANGLE.", W / 2, 1560, 52, PINK, a)
    cap(c, "A RAINBOW IS AN ANGLE", t, S[1], S[2] - 0.08, 330, 76, WHITE)


def sc_drop(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 920, 300
    fill(c, circle(cx, cy, r), (120, 180, 255), 0.18); stroke(c, circle(cx, cy, r), (150, 200, 255), 5, 1.0, 0.6)
    k = seg(t, T_BEND - 0.4, T_DEG)
    # sunlight enters top-left-ish, refracts, reflects at the back, exits lower left at 42 deg to the incoming beam
    pin = (cx - r * 0.86, cy - r * 0.5); pback = (cx + r * 0.62, cy + r * 0.78); pout = (cx - r * 0.6, cy + r * 0.8)
    stroke(c, line((-20, pin[1]), pin), WHITE, 6, 1.0, 0.6)
    text(c, "SUNLIGHT", 150, pin[1] - 50, 36, WHITE, 1.0)
    if k > 0:
        stroke(c, line(pin, pback), WHITE, 5, seg(k, 0.0, 0.3), 0.5)
    if k > 0.3:
        for i, cc in enumerate(BOW):
            off = (i - 2.5) * 10
            stroke(c, line(pback, (pout[0] + off, pout[1])), cc, 4, seg(k, 0.3, 0.6), 0.4)
            ex_ = (pout[0] + off - 420, pout[1] + 260 + off * 3)
            stroke(c, line((pout[0] + off, pout[1]), ex_), cc, 5, seg(k, 0.6, 0.9), 0.5)
    if t >= T_DEG:
        text(c, "BACK AT ~42°", W / 2, 1420, 66, GOLD, seg(t, T_DEG, T_DEG + 0.3))
        text(c, "REFRACT · REFLECT · REFRACT", W / 2, 1500, 36, WHITE, seg(t, T_DEG + 0.15, T_DEG + 0.45), wt_="ExtraBold")
    cap(c, "EACH DROP BENDS LIGHT", t, S[2], S[3] - 0.08, 330, 76, WHITE)


DROPS = np.random.RandomState(4).rand(150, 2)


def drop_field(c, cx, cy, r, w, t, a=1.0, color_shift=0):
    for dx, dy in DROPS:
        x = dx * W; y = 420 + dy * 820
        d = math.hypot(x - cx, y - cy)
        on = abs(d - r) < w and y < cy
        if on:
            i = int(clamp((r - d + w) / (2 * w)) * 5.99)
            fill(c, circle(x, y, 11), BOW[i], a)
        else:
            fill(c, circle(x, y, 7), (150, 170, 210), 0.35 * a)


def sc_field(c, t):
    stage(c, t, ground=True)
    drop_field(c, W / 2, G, 560, 70, t, seg(t, T_DROPS - 0.2, T_DROPS + 0.3))
    N.character(c, W / 2, G, 0.8, t, 1.0)
    if t >= T_YOU:
        text(c, "ONLY THESE DROPS LIGHT UP FOR YOU", W / 2, 1460, 40, GOLD, seg(t, T_YOU, T_YOU + 0.3))
    cap(c, "ONLY YOUR DROPS SHINE", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def sc_two(c, t):
    stage(c, t, ground=True)
    x1, x2 = 380, 700
    k = seg(t, T_NEXT_ - 0.2, T_NEXT_ + 0.4)
    rainbow(c, x1, G, 480, 0.9, 12)
    rainbow(c, x2, G, 480, 0.9 * k, 12)
    N.character(c, x1, G, 0.7, t, 1.0)
    N.character(c, x2, G, 0.7, t, k)
    text(c, "YOURS", x1 - 220, G + 70, 40, WHITE, 1.0)
    text(c, "THEIRS", x2 + 220, G + 70, 40, CYAN, k)
    if t >= T_OWN:
        text(c, "DIFFERENT DROPS, DIFFERENT BOW", W / 2, 1520, 42, GOLD, seg(t, T_OWN, T_OWN + 0.3))
    cap(c, "THEIR OWN RAINBOW", t, S[4], S[5] - 0.08, 330, 86, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    rainbow(c, W / 2, G, 470, 1.0)
    hills(c)
    N.character(c, W / 2, G - 40, 0.9, t, 1.0)
    if t >= T_PERS:
        text(c, "NO TWO PEOPLE SEE THE SAME ONE", W / 2, 1500, 44, GOLD, seg(t, T_PERS, T_PERS + 0.3))
    cap(c, "EVERY RAINBOW IS PERSONAL", t, S[5], S[6] - 0.02, 330, 68, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_angle), (S[2] - 0.04, sc_drop), (S[3] - 0.04, sc_field),
          (S[4] - 0.04, sc_two), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_AWAY, "ding"), (S[1] - 0.04, "cut"), (T_ANGLE, "land"), (S[2] - 0.04, "cut"),
                   (T_DEG, "ding"), (S[3] - 0.04, "cut"), (T_YOU, "ding"), (S[4] - 0.04, "cut"), (T_OWN, "land"),
                   (S[5] - 0.04, "cut"), (T_PERS, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], END + 1, "F")],
    riser=(T_BEND - 0.3, T_DEG + 0.1), hush=(T_PERS - 0.1, T_PERS + 0.5),
    sheet=[0.0, T_AWAY + 0.5, T_ANGLE + 0.6, T_DEG + 0.6, T_YOU + 0.6, T_OWN + 0.6, T_PERS + 0.6])
