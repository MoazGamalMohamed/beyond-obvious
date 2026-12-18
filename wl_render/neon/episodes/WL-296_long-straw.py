# -*- coding: utf-8 -*-
"""WL-296 "What If Your Straw Were 20 Metres Long?" — Mar 6 2027, B slot. Neon kit episode.

Spine: hook (no straw can lift water higher than ~10 m, however strong your lungs) -> sipping only lowers the
pressure in your mouth -> the air outside presses on the drink and pushes it up -> but air pressure balances a
water column of only ~10 m (h = P/ρg) -> a 20 m straw: even a perfect vacuum leaves the top half empty ->
value (you never suck a drink; the weight of the sky pushes it). Follow + UP NEXT.
Named: atmospheric pressure; the barometric (Torricelli) limit, h = P/(ρg).
Numbers: P = 1.013×10⁵ Pa, ρ = 1000 kg/m³, g = 9.81 m/s² -> h ≈ 10.3 m.
"""
SPEC = {
    "id": "WL-296", "slug": "long-straw",
    "title": "What If Your Straw Were 20 Metres Long?",
    "lines": [
        "Even with perfect lungs, no straw can lift water higher than about ten metres.",
        "When you sip, you don't pull the drink up. You just lower the pressure in your mouth.",
        "The air outside presses down on the drink, and pushes it up the straw.",
        "But air can only push so hard. It balances a column of water about ten metres tall.",
        "Make the straw twenty metres long, and even a perfect vacuum can't lift it past that line.",
        "So you never really suck a drink. The weight of the sky pushes it to you.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Atmospheric pressure at sea level: 1.013e5 Pa",
        "Max height of a water column held up by air pressure: h = P/(rho g) = 1.013e5/(1000*9.81) ~ 10.3 m",
        "Suction only lowers pressure inside the straw; the outside air does the pushing (Torricelli, 1643)",
        "With a perfect vacuum at the top, water still stops at ~10.3 m (why suction pumps can't lift water higher)",
    ],
    "next_tease": "CAN LIGHTNING TURN SAND INTO GLASS?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_STRAW = CW("straw", S[0], S[0] + 1.6)
T_HIGH = CW("higher", S[0], S[0] + 3.0)
T_PULL = CW("pull", S[1], S[1] + 1.2)
T_LOWER = CW("lower", S[1], S[1] + 2.6)
T_AIR = CW("air", S[2], S[2] + 0.4)
T_PUSH = CW("pushes", S[2], S[2] + 2.2)
T_HARD = CW("hard", S[3], S[3] + 1.2)
T_COL = CW("column", S[3], S[3] + 2.6)
T_TWENTY = CW("long", S[4], S[4] + 1.6)
T_VAC = CW("vacuum", S[4], S[4] + 3.0)
T_LINE = CW("line", S[4], S[4] + 4.2)
T_SKY = CW("sky", S[5], S[5] + 3.0)

WATER = (84, 170, 255)
GLASS = (200, 225, 255)
LIMIT = RED

# tall-straw world: ground y=1700, 20 m -> 1360 px (68 px per metre)
GYb = 1720
PXM = 58.0
Y10 = GYb - 10.3 * PXM
SX = W / 2 + 80


def glass(c, x, y, w, h, a=1.0, level=0.7):
    p = poly((x - w / 2, y - h), (x - w / 2 * 0.82, y), (x + w / 2 * 0.82, y), (x + w / 2, y - h), close=False)
    wl = y - h * level
    fill(c, poly((x - w / 2 * (0.82 + 0.18 * level), wl), (x - w / 2 * 0.82, y), (x + w / 2 * 0.82, y),
                 (x + w / 2 * (0.82 + 0.18 * level), wl)), WATER, 0.45 * a)
    stroke(c, line((x - w / 2 * (0.82 + 0.18 * level), wl), (x + w / 2 * (0.82 + 0.18 * level), wl)), WATER, 4, a, 0.8)
    stroke(c, p, GLASS, 6, a, 0.7)
    return wl


def straw(c, x, ytop, ybot, wl, fill_to, a=1.0, w=26):
    """a straw from ybot up to ytop, water inside from the drink level wl up to fill_to"""
    if fill_to < wl:
        c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 3, fill_to, x + w / 2 - 3, ybot),
                   skia.Paint(Color=col(WATER, 0.85 * a)))
        stroke(c, line((x - w / 2 + 3, fill_to), (x + w / 2 - 3, fill_to)), WHITE, 3, a, 0.8)
    stroke(c, line((x - w / 2, ybot), (x - w / 2, ytop)), WHITE, 4, a, 0.5)
    stroke(c, line((x + w / 2, ybot), (x + w / 2, ytop)), WHITE, 4, a, 0.5)


def push_arrows(c, x0, x1, y, t, a=1.0, n=5):
    for i in range(n):
        x = lerp(x0, x1, (i + 0.5) / n)
        bob = 12 * math.sin(t * 6 + i)
        stroke(c, line((x, y - 150 + bob), (x, y - 40 + bob)), CYAN, 6, a, 0.9)
        fill(c, poly((x - 16, y - 52 + bob), (x + 16, y - 52 + bob), (x, y - 22 + bob)), CYAN, a)


def ruler(c, a=1.0, top=20):
    x = 150
    stroke(c, line((x, GYb), (x, GYb - top * PXM)), DIM, 3, a, 0.3)
    for m in range(0, top + 1, 5):
        y = GYb - m * PXM
        stroke(c, line((x - 14, y), (x + 14, y)), DIM, 3, a, 0.3)
        text(c, "%d m" % m, x + 60, y, 28, DIM, a, wt_="ExtraBold")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.05, 0.4)
    ruler(c, a)
    wl = glass(c, SX, GYb, 200, 190, a, 0.7)
    rise = eout(seg(t, 0.4, T_HIGH + 0.4))
    straw(c, SX, GYb - 20 * PXM, GYb - 20, wl, lerp(wl, Y10, rise), a)
    if t >= T_HIGH:
        a2 = seg(t, T_HIGH, T_HIGH + 0.4)
        stroke(c, line((SX - 230, Y10), (SX + 230, Y10)), LIMIT, 5, a2, 1.0, dash=[18, 12])
        text(c, "STOPS \u2248 10 m", SX + 210, Y10 - 50, 44, LIMIT, a2, wt_="Black")
    cap(c, "NO STRAW BEATS 10 m", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_sip(c, t):
    stage(c, t, ground=False)
    gx, gy = W / 2, 1500
    wl = glass(c, gx, gy, 340, 330, 1.0, 0.65)
    lvl = lerp(wl, 760, eout(seg(t, T_LOWER, S[2])))
    straw(c, gx, 700, gy - 30, wl, lvl, 1.0, 40)
    # mouth region: low pressure
    a2 = seg(t, T_LOWER, T_LOWER + 0.4)
    rrr = skia.Path(); rrr.addRoundRect(skia.Rect.MakeLTRB(gx - 170, 560, gx + 170, 700), 40, 40)
    stroke(c, rrr, PINK, 5, a2, 0.8)
    text(c, "LOW PRESSURE", gx, 630, 32, PINK, a2, wt_="Black")
    if t >= T_PULL:
        text(c, "NOT A PULL", gx, 480, 52, WHITE, seg(t, T_PULL, T_PULL + 0.4), wt_="Black")
    cap(c, "SIPPING ISN'T PULLING", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_push(c, t):
    stage(c, t, ground=False)
    gx, gy = W / 2, 1500
    wl = glass(c, gx, gy, 340, 330, 1.0, 0.65)
    straw(c, gx, 700, gy - 30, wl, lerp(wl - 100, 760, eout(seg(t, T_PUSH, T_PUSH + 0.8))), 1.0, 40)
    if t >= T_AIR:
        a2 = seg(t, T_AIR, T_AIR + 0.3)
        push_arrows(c, gx - 150, gx - 40, wl, t, a2, 2)
        push_arrows(c, gx + 40, gx + 150, wl, t, a2, 2)
        text(c, "AIR PRESSURE", gx - 300, 1010, 40, CYAN, a2, wt_="Black")
    if t >= T_PUSH:
        text(c, "PUSHES IT UP", gx, 500, 56, GOLD, seg(t, T_PUSH, T_PUSH + 0.4), wt_="Black")
    cap(c, "THE AIR DOES THE WORK", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_limit(c, t):
    stage(c, t, ground=False)
    ruler(c, 1.0, 12)
    wl = glass(c, SX, GYb, 200, 190, 1.0, 0.7)
    straw(c, SX, GYb - 12 * PXM, GYb - 20, wl, Y10, 1.0)
    stroke(c, line((SX - 230, Y10), (SX + 230, Y10)), LIMIT, 5, 1.0, 1.0, dash=[18, 12])
    if t >= T_HARD:
        a2 = seg(t, T_HARD, T_HARD + 0.4)
        text(c, "1 atm \u2248 10\u2075 Pa", W / 2 + 40, 460, 54, CYAN, a2, wt_="Black")
    if t >= T_COL:
        a3 = seg(t, T_COL, T_COL + 0.4)
        text(c, "h = P / \u03c1g \u2248 10.3 m", W / 2 + 40, 560, 54, GOLD, a3, wt_="Black")
        text(c, "THE BAROMETRIC LIMIT", W / 2 + 40, 640, 34, WHITE, a3, wt_="ExtraBold")
    cap(c, "AIR HAS A LIMIT", t, S[3], S[4] - 0.08, 300, 66, WHITE)


def sc_twenty(c, t):
    stage(c, t, ground=False)
    ruler(c, 1.0, 20)
    wl = glass(c, SX, GYb, 200, 190, 1.0, 0.7)
    top = GYb - 20 * PXM
    straw(c, SX, top, GYb - 20, wl, Y10, 1.0)
    # balcony + Watt sipping at the top
    stroke(c, line((SX - 40, top - 10), (SX + 260, top - 10)), DIM, 6, 1.0, 0.4)
    watt(c, SX + 120, top - 14, 0.5, t, 1.0)
    stroke(c, line((SX - 230, Y10), (SX + 230, Y10)), LIMIT, 5, 1.0, 1.0, dash=[18, 12])
    if t >= T_VAC:
        a2 = seg(t, T_VAC, T_VAC + 0.4)
        c.drawRect(skia.Rect.MakeLTRB(SX - 10, top, SX + 10, Y10), skia.Paint(Color=col(PINK, 0.35 * a2)))
        text(c, "PERFECT VACUUM", SX + 230, (top + Y10) / 2 - 30, 36, PINK, a2, wt_="Black")
        text(c, "STILL EMPTY", SX + 230, (top + Y10) / 2 + 20, 36, PINK, a2, wt_="Black")
    if t >= T_LINE:
        ring(c, SX, Y10, t, T_LINE, 150, LIMIT, 0.6)
    cap(c, "A 20 m STRAW? HALF EMPTY", t, S[4], S[5] - 0.08, 300, 58, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    # Earth with a glowing atmosphere pressing down on a tiny glass
    c.drawCircle(W / 2, 2300, 1000, skia.Paint(AntiAlias=True, Color=col((70, 120, 200), 0.9)))
    glow_blob(c, W / 2, 1300, 700, CYAN, 0.18)
    for k in range(3):
        stroke(c, circle(W / 2, 2300, 1060 + k * 70), CYAN, 4, 0.5 - 0.12 * k, 0.6)
    a2 = seg(t, T_SKY, T_SKY + 0.4)
    push_arrows(c, 180, 900, 1290, t, a2, 6)
    if t >= T_SKY:
        text(c, "THE SKY PUSHES YOUR DRINK", W / 2, 760, 52, GOLD, a2, wt_="Black")
    cap(c, "YOU NEVER SUCK", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_sip), (S[2] - 0.04, sc_push), (S[3] - 0.04, sc_limit),
          (S[4] - 0.04, sc_twenty), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HIGH, "ding"), (S[1] - 0.04, "cut"), (T_LOWER, "land"), (S[2] - 0.04, "cut"),
         (T_PUSH, "whoosh"), (S[3] - 0.04, "cut"), (T_COL, "ding"), (S[4] - 0.04, "cut"), (T_VAC, "land"),
         (S[5] - 0.04, "cut"), (T_SKY, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_PUSH - 0.3, T_PUSH + 0.4), hush=(T_SKY - 0.1, T_SKY + 0.5),
    sheet=[0.6, T_HIGH + 0.6, T_PULL + 0.5, T_LOWER + 0.8, T_AIR + 0.5, T_PUSH + 0.8, T_HARD + 0.5,
           T_COL + 0.6, T_TWENTY + 0.5, T_VAC + 0.6, T_LINE + 0.4, T_SKY + 0.6])
