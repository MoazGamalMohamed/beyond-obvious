# -*- coding: utf-8 -*-
"""WL-290 "What If You Dropped a Magnet Down a Copper Pipe?" — Mar 3 2027, B slot. Neon kit episode.

Spine: hook (drop a magnet down a copper pipe and it falls in slow motion) -> control (copper isn't magnetic:
a steel bolt drops straight through) -> cause (a moving magnet makes electric currents swirl in the copper:
eddy currents) -> push (those currents make their own magnetic field that pushes back) -> balance (the faster
it falls, the harder they push, so it drifts down at a steady slow speed) -> value (Lenz's law, the same
braking used on roller coasters). Follow + UP NEXT.
Sources: Faraday's law of induction + Lenz's law (induced current opposes the change in flux); classic
demo: a neodymium magnet takes seconds to fall ~1 m through thick copper pipe vs ~0.45 s free fall; eddy
current brakes are used on roller coasters and drop towers (no contact, no wear).
"""
SPEC = {
    "id": "WL-290", "slug": "magnet-pipe",
    "title": "What If You Dropped a Magnet Down a Copper Pipe?",
    "lines": [
        "Drop a magnet down a copper pipe, and it falls in slow motion.",
        "Copper isn't magnetic. A steel bolt drops straight through.",
        "But a moving magnet makes electric currents swirl inside the copper.",
        "Those eddy currents build their own magnetic field, and it pushes back.",
        "The faster it falls, the harder they push, so it drifts down gently.",
        "That's Lenz's law, the same braking that stops roller coasters.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "Faraday's law: a changing magnetic flux induces currents (eddy currents) in a conductor",
        "Lenz's law: induced currents oppose the change -> a braking force on the falling magnet",
        "Demo: a strong magnet takes several seconds to fall ~1 m of copper pipe vs ~0.45 s in free fall",
        "Eddy-current brakes are used on roller coasters and drop towers",
    ],
    "next_tease": "HOW MANY PAPER FOLDS TO CROSS THE UNIVERSE?",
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


T_SLOW = CW("slow", S[0], S[0] + 2.4)
T_BOLT = CW("bolt", S[1], S[1] + 1.8)
T_THRU = CW("through", S[1], S[1] + 2.6)
T_CURR = CW("currents", S[2], S[2] + 2.0)
T_SWIRL = CW("swirl", S[2], S[2] + 2.6)
T_EDDY = CW("eddy", S[3], S[3] + 0.4)
T_BACK = CW("back", S[3], S[3] + 3.4)
T_FASTER = CW("faster", S[4], S[4] + 0.4)
T_GENTLY = CW("gently", S[4], S[4] + 3.0)
T_LENZ = CW("law", S[5], S[5] + 0.8)
T_COAST = CW("roller", S[5], S[5] + 2.6)

COPPER = (220, 130, 70)
STEEL = (190, 198, 215)
MAGN = (230, 60, 70)
MAGS = (70, 120, 230)

PIPE_TOP, PIPE_BOT = 560, 1500


def pipe(c, x, w=150, a=1.0, cut=False):
    """a copper pipe; cut=True shows it in cross-section so we can see inside"""
    if cut:
        for s in (-1, 1):
            p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x + s * w / 2 - 14, PIPE_TOP, x + s * w / 2 + 14, PIPE_BOT))
            fill(c, p, COPPER, 0.9 * a); stroke(c, p, (255, 180, 120), 2, a, 0.4)
    else:
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, PIPE_TOP, x + w / 2, PIPE_BOT), 12, 12)
        sh = skia.GradientShader.MakeLinear([(x - w / 2, 0), (x + w / 2, 0)],
                                            [col((150, 80, 40), a), col((255, 180, 120), a), col((150, 80, 40), a)])
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
        c.drawOval(skia.Rect.MakeLTRB(x - w / 2, PIPE_TOP - 18, x + w / 2, PIPE_TOP + 18), skia.Paint(AntiAlias=True, Color=col((60, 30, 20), a)))
        stroke(c, skia.Path().addOval(skia.Rect.MakeLTRB(x - w / 2, PIPE_TOP - 18, x + w / 2, PIPE_TOP + 18)) or skia.Path(), (255, 180, 120), 3, a, 0.4)


def magnet(c, x, y, s=1.0, a=1.0):
    """a disc magnet seen side-on: red N half on top, blue S half below"""
    for yy, cc, lab in ((y - 22 * s, MAGN, "N"), (y + 22 * s, MAGS, "S")):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x - 50 * s, yy - 22 * s, 100 * s, 44 * s), 8 * s, 8 * s)
        fill(c, p, cc, a); stroke(c, p, WHITE, 2, a, 0.3)
        text(c, lab, x, yy, 30 * s, WHITE, a, wt_="Black")


def bolt(c, x, y, a=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeXYWH(x - 14, y - 60, 28, 120)); fill(c, p, STEEL, a)
    h = skia.Path(); h.addRect(skia.Rect.MakeXYWH(x - 34, y - 80, 68, 24)); fill(c, h, STEEL, a)
    for k in range(6):
        stroke(c, line((x - 14, y - 40 + k * 18), (x + 14, y - 30 + k * 18)), (120, 128, 150), 2, a, 0.0)


def fall_y(t, t0, dur):
    k = clamp((t - t0) / dur)
    return lerp(PIPE_TOP + 40, PIPE_BOT - 40, k)


def sc_hook(c, t):
    stage(c, t, ground=False)
    pipe(c, W / 2, 170, 1.0, cut=True)
    y = fall_y(t, 0.0, 12.0)
    magnet(c, W / 2, y, 1.2, 1.0)
    for i in range(4):
        stroke(c, line((W / 2 + 160, y - 60 - i * 30), (W / 2 + 160, y - 90 - i * 30)), DIM, 3, 0.5, 0.0)
    if t >= T_SLOW:
        text(c, "SLOW MOTION", W / 2, 1640, 72, GOLD, seg(t, T_SLOW, T_SLOW + 0.3), 0.8 + 0.2 * back(seg(t, T_SLOW, T_SLOW + 0.3)))
    text(c, "COPPER PIPE", W / 2, 470, 32, COPPER, 1.0, wt_="Black")
    cap(c, "A MAGNET IN SLOW MOTION", t, 0.0, S[1] - 0.08, 300, 62, WHITE)


def sc_bolt(c, t):
    stage(c, t, ground=False)
    pipe(c, 300, 150, 1.0, cut=True)
    pipe(c, 780, 150, 1.0, cut=True)
    ym = fall_y(t, S[1] - 3.0, 12.0)
    magnet(c, 300, ym, 1.0, 1.0)
    tb = T_BOLT - 0.1
    yb = PIPE_TOP + 60 + 0.5 * 9.8 * 900 * max(0.0, t - tb) ** 2
    if t >= tb and yb < PIPE_BOT + 200:
        bolt(c, 780, min(yb, PIPE_BOT - 60), 1.0)
    elif t < tb:
        bolt(c, 780, PIPE_TOP + 60, 1.0)
    else:
        bolt(c, 780, PIPE_BOT - 60, 1.0)
    text(c, "MAGNET", 300, 1580, 40, MAGN, 1.0, wt_="Black")
    text(c, "STEEL BOLT", 780, 1580, 40, STEEL, seg(t, T_BOLT, T_BOLT + 0.3), wt_="Black")
    if t >= T_THRU:
        text(c, "DROPS STRAIGHT THROUGH", 780, 1650, 32, WHITE, seg(t, T_THRU, T_THRU + 0.3), wt_="ExtraBold")
    cap(c, "COPPER ISN'T MAGNETIC", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def swirl(c, x, y, rx, t, a=1.0, color=GOLD, d=1):
    """an elliptical current loop in the pipe wall with flowing dashes"""
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - rx, y - 24, x + rx, y + 24))
    stroke(c, p, color, 5, a, 1.0, dash=[18, 14], phase=d * t * 80)


def sc_currents(c, t):
    stage(c, t, ground=False)
    pipe(c, W / 2, 300, 1.0, cut=True)
    y = 980 + 20 * math.sin(t)
    magnet(c, W / 2, y, 1.6, 1.0)
    if t >= T_CURR:
        g = seg(t, T_CURR, T_CURR + 0.4)
        swirl(c, W / 2, y - 140, 175, t, g, GOLD, 1)
        swirl(c, W / 2, y + 140, 175, t, g, GOLD, -1)
        text(c, "ELECTRIC CURRENTS", W / 2, 470, 50, GOLD, g, wt_="Black")
    if t >= T_SWIRL:
        text(c, "SWIRLING IN THE COPPER", W / 2, 1600, 42, WHITE, seg(t, T_SWIRL, T_SWIRL + 0.3), wt_="Black")
    cap(c, "MOTION MAKES CURRENT", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_push(c, t):
    stage(c, t, ground=False)
    pipe(c, W / 2, 300, 1.0, cut=True)
    y = 980
    magnet(c, W / 2, y, 1.6, 1.0)
    swirl(c, W / 2, y - 140, 175, t, 1.0, GOLD, 1)
    swirl(c, W / 2, y + 140, 175, t, 1.0, GOLD, -1)
    if t >= T_EDDY:
        text(c, "EDDY CURRENTS", W / 2, 470, 60, GOLD, seg(t, T_EDDY, T_EDDY + 0.3), wt_="Black")
    if t >= T_BACK:
        g = seg(t, T_BACK, T_BACK + 0.3)
        stroke(c, line((W / 2, y + 330), (W / 2, y + 110)), CYAN, 10, g, 1.2)
        text(c, "^", W / 2, y + 100, 70, CYAN, g, wt_="Black")
        text(c, "THEIR FIELD PUSHES BACK", W / 2, 1600, 44, CYAN, g, wt_="Black")
    cap(c, "THE COPPER FIGHTS BACK", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_balance(c, t):
    stage(c, t, ground=False)
    pipe(c, 300, 170, 1.0, cut=True)
    y = PIPE_TOP + 60 + ((t - S[4]) * 120) % (PIPE_BOT - PIPE_TOP - 120)
    magnet(c, 300, y, 1.1, 1.0)
    # force bars: gravity down vs braking up, equal
    g = seg(t, T_FASTER, T_FASTER + 0.4)
    bx = 760
    stroke(c, line((bx, 980), (bx, 1220)), RED, 12, g, 1.0)
    text(c, "v", bx, 1235, 60, RED, g, wt_="Black")
    text(c, "GRAVITY", bx, 1310, 36, RED, g, wt_="Black")
    stroke(c, line((bx, 960), (bx, 720)), CYAN, 12, g, 1.0)
    text(c, "^", bx, 700, 60, CYAN, g, wt_="Black")
    text(c, "BRAKING", bx, 640, 36, CYAN, g, wt_="Black")
    if t >= T_GENTLY:
        text(c, "STEADY, SLOW FALL", W / 2, 1640, 56, GOLD, seg(t, T_GENTLY, T_GENTLY + 0.3), wt_="Black")
    cap(c, "FASTER = HARDER PUSH", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def coaster(c, t, a=1.0):
    # track rising and dipping, a car braking at the end over fins
    p = skia.Path(); p.moveTo(-20, 1300)
    p.cubicTo(200, 1300, 260, 760, 460, 760); p.cubicTo(640, 760, 700, 1200, 1100, 1200)
    stroke(c, p, WHITE, 6, a, 0.6)
    for k in range(6):
        x = 780 + k * 50
        stroke(c, line((x, 1220), (x, 1260)), COPPER, 8, a, 0.6)
    k = (t * 0.25) % 1.0
    cx = lerp(700, 1000, smooth(k))
    car = skia.Path(); car.addRoundRect(skia.Rect.MakeXYWH(cx - 70, 1130, 140, 60), 14, 14)
    fill(c, car, GOLD, a); stroke(c, car, WHITE, 3, a, 0.4)
    for dx in (-40, 40):
        c.drawCircle(cx + dx, 1195, 12, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


def sc_lenz(c, t):
    stage(c, t, ground=False)
    coaster(c, t, seg(t, T_COAST - 0.3, T_COAST + 0.2))
    if t >= T_LENZ:
        text(c, "LENZ'S LAW", W / 2, 660, 100, GOLD, seg(t, T_LENZ, T_LENZ + 0.3), 0.8 + 0.2 * back(seg(t, T_LENZ, T_LENZ + 0.3)))
    if t >= T_COAST:
        text(c, "MAGNETIC BRAKES, NO TOUCH", W / 2, 1420, 44, COPPER, seg(t, T_COAST, T_COAST + 0.4), wt_="Black")
    cap(c, "IT STOPS ROLLER COASTERS", t, S[5], S[6] - 0.02, 300, 60, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_bolt), (S[2] - 0.04, sc_currents), (S[3] - 0.04, sc_push),
          (S[4] - 0.04, sc_balance), (S[5] - 0.04, sc_lenz)]


def cues():
    c = [(0.02, "open"), (T_SLOW, "ding"), (S[1] - 0.04, "cut"), (T_THRU, "land"), (S[2] - 0.04, "cut"),
         (T_CURR, "pick"), (S[3] - 0.04, "cut"), (T_BACK, "ding2"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"),
         (T_LENZ, "drop")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[4], "Dm"), (S[4], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_EDDY - 0.4, T_BACK + 0.2), hush=(T_LENZ - 0.1, T_LENZ + 0.4),
    sheet=[0.06, T_SLOW + 0.5, T_THRU + 0.5, T_SWIRL + 0.5, T_BACK + 0.5, T_GENTLY + 0.5, T_COAST + 0.6])
