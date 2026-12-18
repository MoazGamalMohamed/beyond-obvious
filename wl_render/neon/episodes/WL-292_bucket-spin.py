# -*- coding: utf-8 -*-
"""WL-292 "What If You Spun a Bucket of Water Over Your Head?" — Mar 4 2027, B slot. Neon kit episode.

Spine: hook (swing a full bucket over your head and not a drop falls out) -> fact (even upside down the water
stays pressed to the bottom) -> why (the water wants to fly straight; the bucket keeps turning it into a
circle: centripetal force) -> rule (at the top, the bucket must turn the water faster than gravity can pull it
away: v >= sqrt(g r)) -> number (arm-length swing ~1 m: about one loop every 2 seconds) -> value (any slower,
gravity wins: splash). Follow + UP NEXT.
Physics: at the top of a vertical circle the water stays in if the needed centripetal acceleration v^2/r is at
least g, i.e. v >= sqrt(g r). For r ~ 1 m: v >= 3.1 m/s; loop length 2 pi r = 6.3 m -> period <= ~2.0 s.
"""
SPEC = {
    "id": "WL-292", "slug": "bucket-spin",
    "title": "What If You Spun a Bucket of Water Over Your Head?",
    "lines": [
        "Swing a full bucket of water over your head, and not a drop falls out.",
        "Even upside down, the water stays pressed to the bottom.",
        "The water wants to fly off in a straight line, but the bucket keeps turning it.",
        "That inward pull is centripetal force, and at the top it beats gravity.",
        "For an arm's length swing, you need about one loop every two seconds.",
        "Any slower, and gravity wins. Splash.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "Vertical circular motion: water stays in at the top if v^2 / r >= g, i.e. v >= sqrt(g r)",
        "r ~ 1 m -> v_min ~ 3.1 m/s; loop 2 pi r ~ 6.3 m -> about one loop per 2 s or faster",
        "Centripetal force: the bucket base pushes the water toward the centre of the circle",
        "Newton's first law: without that push the water would continue in a straight line",
    ],
    "next_tease": "WHY CAN A TARDIGRADE SURVIVE OUTER SPACE?",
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


T_DROP = CW("drop", S[0], S[0] + 2.6)
T_UPSIDE = CW("upside", S[1], S[1] + 0.4)
T_PRESSED = CW("pressed", S[1], S[1] + 1.8)
T_STRAIGHT = CW("straight", S[2], S[2] + 2.0)
T_TURN = CW("turning", S[2], S[2] + 3.2)
T_CENT = CW("centripetal", S[3], S[3] + 1.2)
T_BEATS = CW("beats", S[3], S[3] + 2.8)
T_LOOP = CW("loop", S[4], S[4] + 1.8)
T_TWO = CW("two", S[4], S[4] + 2.8)
T_SLOWER = CW("slower", S[5], S[5] + 0.3)
T_SPLASH = CW("splash", S[5], S[5] + 1.6)

WATER = (84, 170, 255)
BUCK = (200, 205, 220)
CX, CY, R = W / 2, 960, 330


def bucket(c, x, y, ang, a=1.0, water=1.0):
    """bucket at (x, y), opening facing the circle centre; ang = radial direction (rad)"""
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang) - 90)
    # local: opening toward -y (toward centre), base toward +y
    p = skia.Path(); p.moveTo(-70, -60); p.lineTo(70, -60); p.lineTo(52, 70); p.lineTo(-52, 70); p.close()
    if water > 0:
        wpt = skia.Path(); wpt.moveTo(-62, -10); wpt.lineTo(62, -10); wpt.lineTo(52, 70); wpt.lineTo(-52, 70); wpt.close()
        fill(c, wpt, WATER, 0.85 * water * a)
    stroke(c, p, BUCK, 5, a, 0.5)
    hp = skia.Path(); hp.moveTo(-70, -60); hp.quadTo(0, -150, 70, -60)
    stroke(c, hp, BUCK, 3, a, 0.2)
    c.restore()


def arm_person(c, ang, t, a=1.0):
    # Watt in the centre swinging the bucket on a rope/arm
    bx, by = CX + R * math.cos(ang), CY + R * math.sin(ang)
    stroke(c, line((CX, CY), (bx - 80 * math.cos(ang), by - 80 * math.sin(ang))), WHITE, 5, a, 0.4)
    watt(c, CX, CY + 330, 0.9, t, a=a)
    return bx, by


def sc_hook(c, t):
    stage(c, t, ground=False)
    ang = -math.pi / 2 + t * 3.1
    stroke(c, circle(CX, CY, R), DIM, 3, 0.7, 0.3, dash=[12, 12])
    bx, by = arm_person(c, ang, t)
    bucket(c, bx, by, ang, 1.0, 1.0)
    if t >= T_DROP:
        text(c, "NOT A DROP SPILLS", W / 2, 1540, 64, GOLD, seg(t, T_DROP, T_DROP + 0.3), 0.8 + 0.2 * back(seg(t, T_DROP, T_DROP + 0.3)))
    cap(c, "SPIN IT OVERHEAD", t, 0.0, S[1] - 0.08, 300, 76, WHITE)


def sc_top(c, t):
    stage(c, t, ground=False)
    # freeze the bucket at the very top, upside down, water held in
    ang = -math.pi / 2
    stroke(c, circle(CX, CY, R), DIM, 3, 0.7, 0.3, dash=[12, 12])
    bx, by = arm_person(c, ang, t)
    z = 1.0 + 0.3 * smooth(seg(t, S[1], T_PRESSED))
    with cam(c, z, bx, by + 80):
        bucket(c, bx, by, ang, 1.0, 1.0)
    if t >= T_UPSIDE:
        text(c, "UPSIDE DOWN", W / 2, 1520, 60, WHITE, seg(t, T_UPSIDE, T_UPSIDE + 0.3), wt_="Black")
    if t >= T_PRESSED:
        text(c, "WATER STAYS IN", W / 2, 1610, 60, WATER, seg(t, T_PRESSED, T_PRESSED + 0.3), wt_="Black")
    cap(c, "STILL HOLDS AT THE TOP", t, S[1], S[2] - 0.08, 300, 62, WHITE)


def sc_straight(c, t):
    stage(c, t, ground=False)
    ang = -math.pi / 2 + (t - S[2]) * 1.2
    stroke(c, circle(CX, CY, R), DIM, 3, 0.7, 0.3, dash=[12, 12])
    bx, by = CX + R * math.cos(ang), CY + R * math.sin(ang)
    bucket(c, bx, by, ang, 1.0, 1.0)
    c.drawCircle(CX, CY, 10, skia.Paint(AntiAlias=True, Color=col(WHITE)))
    # tangent: where the water 'wants' to go
    if t >= T_STRAIGHT:
        g = seg(t, T_STRAIGHT, T_STRAIGHT + 0.4)
        tx, ty = -math.sin(ang), math.cos(ang)
        stroke(c, line((bx, by), (bx + 320 * tx, by + 320 * ty)), CYAN, 5, g, 0.8, dash=[14, 10])
        text(c, "STRAIGHT LINE", bx + 340 * tx, by + 340 * ty - 30, 34, CYAN, g, wt_="Black")
    if t >= T_TURN:
        g = seg(t, T_TURN, T_TURN + 0.4)
        stroke(c, line((bx, by), (bx + (CX - bx) * 0.55, by + (CY - by) * 0.55)), GOLD, 8, g, 1.0)
        text(c, "BUCKET TURNS IT", W / 2, 1520, 54, GOLD, g, wt_="Black")
    cap(c, "IT WANTS TO FLY OFF", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_cent(c, t):
    stage(c, t, ground=False)
    ang = -math.pi / 2
    stroke(c, circle(CX, CY, R), DIM, 3, 0.7, 0.3, dash=[12, 12])
    bx, by = CX, CY - R
    bucket(c, bx, by, ang, 1.0, 1.0)
    g = seg(t, T_CENT, T_CENT + 0.4)
    # needed inward acceleration (big) vs gravity (smaller), both pointing down at the top
    stroke(c, line((bx - 120, by + 20), (bx - 120, by + 300)), GOLD, 10, g, 1.0)
    text(c, "v", bx - 120, by + 315, 54, GOLD, g, wt_="Black")
    text(c, "NEEDED: v²/r", bx - 120, by + 380, 34, GOLD, g, wt_="Black")
    gg = seg(t, T_BEATS, T_BEATS + 0.4)
    stroke(c, line((bx + 120, by + 20), (bx + 120, by + 180)), RED, 10, gg, 1.0)
    text(c, "v", bx + 120, by + 195, 54, RED, gg, wt_="Black")
    text(c, "GRAVITY: g", bx + 120, by + 260, 34, RED, gg, wt_="Black")
    if t >= T_CENT:
        text(c, "CENTRIPETAL FORCE", W / 2, 1420, 66, GOLD, g, wt_="Black")
    if t >= T_BEATS:
        text(c, "v²/r ≥ g  →  WATER STAYS", W / 2, 1520, 48, WHITE, gg, wt_="Black")
    cap(c, "AN INWARD PULL", t, S[3], S[4] - 0.08, 300, 76, WHITE)


def sc_number(c, t):
    stage(c, t, ground=False)
    ang = -math.pi / 2 + (t - S[4]) * math.pi       # one loop per 2 s
    stroke(c, circle(CX, CY, R), DIM, 3, 0.7, 0.3, dash=[12, 12])
    bx, by = arm_person(c, ang, t)
    bucket(c, bx, by, ang, 1.0, 1.0)
    dim_arrow(c, CX, CX + R, CY - 40, "~1 m", CYAN, seg(t, S[4], S[4] + 0.4), px=40)
    if t >= T_LOOP:
        text(c, "1 LOOP / 2 s", W / 2, 1520, 80, GOLD, seg(t, T_LOOP, T_LOOP + 0.3), wt_="Black")
    if t >= T_TWO:
        text(c, "≈ 3 m/s AT THE BUCKET", W / 2, 1610, 40, WHITE, seg(t, T_TWO, T_TWO + 0.3), wt_="Black")
    cap(c, "HOW FAST IS ENOUGH?", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_splash(c, t):
    stage(c, t, ground=False)
    ang = -math.pi / 2
    stroke(c, circle(CX, CY, R), DIM, 3, 0.7, 0.3, dash=[12, 12])
    bx, by = arm_person(c, ang, t)
    k = seg(t, T_SLOWER, T_SPLASH + 0.2)
    bucket(c, bx, by, ang, 1.0, 1.0 - k)
    for i in range(16):
        ph = clamp((t - T_SLOWER) / 0.9 - i * 0.03)
        if ph <= 0: continue
        x = bx + (i - 8) * 9 + 30 * math.sin(i)
        y = by + 60 + ph * 820
        c.drawCircle(x, y, 10 + (i % 3) * 3, skia.Paint(AntiAlias=True, Color=col(WATER, 1 - 0.3 * ph)))
    if t >= T_SPLASH:
        text(c, "SPLASH!", W / 2, 1560, 110, WATER, seg(t, T_SPLASH, T_SPLASH + 0.3), 0.8 + 0.2 * back(seg(t, T_SPLASH, T_SPLASH + 0.3)))
    cap(c, "TOO SLOW = GRAVITY WINS", t, S[5], S[6] - 0.02, 300, 60, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_top), (S[2] - 0.04, sc_straight), (S[3] - 0.04, sc_cent),
          (S[4] - 0.04, sc_number), (S[5] - 0.04, sc_splash)]


def cues():
    c = [(0.02, "open"), (T_DROP, "ding"), (S[1] - 0.04, "cut"), (T_PRESSED, "pick"), (S[2] - 0.04, "cut"),
         (S[3] - 0.04, "cut"), (T_CENT, "ding2"), (S[4] - 0.04, "cut"), (T_LOOP, "ding"), (S[5] - 0.04, "cut"),
         (T_SPLASH, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "G"), (S[2], S[4], "C"), (S[4], S[5], "F"), (S[5], END + 1, "Am")],
    riser=(T_CENT - 0.5, T_BEATS + 0.2), hush=(T_SPLASH - 0.1, T_SPLASH + 0.4),
    sheet=[0.06, T_DROP + 0.4, T_PRESSED + 0.5, T_TURN + 0.5, T_BEATS + 0.6, T_TWO + 0.5, T_SPLASH + 0.5])
