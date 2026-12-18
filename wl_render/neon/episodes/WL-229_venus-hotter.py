# -*- coding: utf-8 -*-
"""WL-229 "Why Is Venus Hotter Than Mercury?" — Feb 1 2027, A slot. Neon kit episode.

Spine: wrong guess (Mercury's closest) -> reveal (Venus is hottest, not close) -> number (465 C, melts lead)
-> why (Mercury has no air so heat escapes; Venus has a thick CO2 blanket that traps it) -> value (runaway
greenhouse, the same effect that warms Earth). Follow nudge + UP NEXT handled by the kit (next_tease set).
"""
SPEC = {
    "id": "WL-229", "slug": "venus-hotter",
    "title": "Why Is Venus Hotter Than Mercury?",
    "lines": [
        "Mercury is the closest planet to the Sun. So it's the hottest, right?",
        "Wrong. The hottest planet is Venus, not even close.",
        "Venus is twice as far out, yet its surface hits 465 degrees.",
        "Hot enough to melt lead, everywhere, day and night.",
        "Mercury has almost no air, so its heat escapes to space. At night it drops to minus 180.",
        "Venus is wrapped in thick carbon dioxide that traps the heat for good.",
        "A runaway greenhouse, the same effect that warms Earth, at the extreme.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.34, 0.28, 0.30, 0.30, 0.30, 0.34],
    "speed": 1.00,
    "sources": [
        "Venus mean surface T 464 C / ~737 K; Mercury max 430 C day, -180 C night (NASA planetary fact sheets, checked 2026-12-18)",
        "Venus 0.72 AU vs Mercury 0.39 AU (twice as far, rounded)",
        "Lead melts at 327 C; Venus surface far above it",
        "Venus atmosphere ~96.5% CO2, ~92x Earth surface pressure; runaway greenhouse (NASA)",
    ],
    "next_tease": "WHAT IF YOU COULD FLY ON ANOTHER WORLD?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    """cue time of a spoken word, with a fallback time if whisper transcribed it differently"""
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_CLOSE = CW("closest", 0.0, S[0] + 0.3)
T_HOT1 = CW("hottest", 0.0, S[0] + 1.6)
T_WRONG = CW("wrong", S[1] - 0.05, S[1])
T_VENUS1 = CW("venus", S[1], S[1] + 0.9)
T_FAR = CW("twice", S[2], S[2] + 0.2)
T_465 = CW("465", S[2], S[2] + 1.2)
T_MELT = CW("melt", S[3], S[3] + 0.4)
T_MERC = CW("mercury", S[4], S[4] + 0.1)
T_NIGHT = CW("night", S[4] + 0.6, S[4] + 1.6)
T_MINUS = CW("minus", S[4], S[4] + 2.0)
T_BLANK = CW("blanket", S[5], S[5] + 0.5)
T_TRAP = CW("traps", S[5], S[5] + 1.6)
T_GREEN = CW("runaway", S[6], S[6] + 0.1)
T_EARTH = CW("earth", S[6], S[6] + 1.2)

SUN = (255, 150, 40)
HOT = GOLD
COLD = CYAN


# ------------------------------------------------------------------ local props
def sun(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.4, SUN, 0.45 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((255, 196, 90), a)))
    for i in range(12):
        ang = i / 12 * 2 * math.pi + t * 0.3
        r0 = r * (1.18 + 0.08 * math.sin(t * 3 + i)); r1 = r0 + r * 0.32
        stroke(c, line((x + math.cos(ang) * r0, y + math.sin(ang) * r0),
                       (x + math.cos(ang) * r1, y + math.sin(ang) * r1)), SUN, 6, 0.8 * a, 0.9)


def planet(c, x, y, r, base, t, a=1.0, hot=0.0, outline=WHITE):
    glow_blob(c, x, y, r * 1.7, (base if hot < 0.5 else HOT), (0.14 + 0.5 * hot) * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(base, 0.9 * a)))
    stroke(c, circle(x, y, r), outline, 6, a, 1.0)


def thermo(c, x, y, h, k, color, a=1.0):
    """vertical thermometer at (x = center, y = TOP of tube), height h, fill fraction k (0..1 from bulb up)"""
    w = 30; bulb = 42
    tube = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y, w, h), w / 2, w / 2)
    p = skia.Path(); p.addRRect(tube)
    fill(c, p, (30, 38, 80), 0.9 * a); stroke(c, p, WHITE, 5, a, 0.8)
    c.drawCircle(x, y + h + bulb * 0.3, bulb, skia.Paint(AntiAlias=True, Color=col(color, a)))
    fh = (h - 14) * clamp(k)
    if fh > 2:
        fillp = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 7, y + h - fh - 7, w - 14, fh), (w - 14) / 2, (w - 14) / 2)
        pp = skia.Path(); pp.addRRect(fillp); fill(c, pp, color, 0.95 * a)
    glow_blob(c, x, y + h + bulb * 0.3, bulb * 1.6, color, 0.3 * a)


def heat_arrows(c, cx, cy, r, t, a, inward=False, color=HOT, n=10):
    for i in range(n):
        ang = i / n * 2 * math.pi + t * (0.6 if not inward else -0.6)
        ph = (t * 1.3 + i * 0.37) % 1.0
        if inward:
            r0 = r * (1.9 - 0.9 * ph); r1 = r0 - 60
        else:
            r0 = r * (1.15 + 0.9 * ph); r1 = r0 + 60
        x0, y0 = cx + math.cos(ang) * r0, cy + math.sin(ang) * r0
        x1, y1 = cx + math.cos(ang) * r1, cy + math.sin(ang) * r1
        aa = a * (1 - abs(ph - 0.5) * 1.2)
        stroke(c, line((x0, y0), (x1, y1)), color, 5, 0.8 * aa, 0.9)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t)
    wrong = t >= T_WRONG
    z = 1.0 + 0.05 * smooth(seg(t, 0, S[1]))
    with cam(c, z, W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_WRONG, 20, 0.4), t):
        sun(c, 150, 760, 120, t)
        mx, my, mr = 430, 820, 60
        vx, vy, vr = 820, 1120, 120
        # Mercury near the Sun, "hot" until the reveal flips it
        planet(c, mx, my, mr, (150, 150, 160), t, 1.0, hot=0.7 * (1 - seg(t, T_WRONG, T_WRONG + 0.3)))
        # Venus further out, lights up gold on "wrong"
        vhot = smooth(seg(t, T_WRONG, T_WRONG + 0.4))
        planet(c, vx, vy, vr, (210, 180, 120), t, 1.0, hot=vhot)
        if wrong:
            N.xmark(c, mx, my, 86, back(seg(t, T_WRONG, T_WRONG + 0.22)), 1 - seg(t, T_WRONG + 0.6, END), 18)
            ring(c, vx, vy, t, T_WRONG + 0.1, 320, HOT, 0.6)
            sparks(c, vx, vy, t, T_WRONG + 0.1, 14, HOT, 360, 7, 0.7)
            text(c, "VENUS", vx, vy + vr + 70, 56, HOT, seg(t, T_WRONG + 0.2, T_WRONG + 0.4), wt_="ExtraBold")
        else:
            text(c, "MERCURY", mx, my + mr + 56, 44, COLD, seg(t, T_CLOSE, T_CLOSE + 0.3), wt_="ExtraBold")
    cap(c, "CLOSEST TO THE SUN", t, -1, T_HOT1 - 0.1, 300, 104)
    cap(c, "SO IT'S HOTTEST?", t, T_HOT1, T_WRONG - 0.08, 300, 112, COLD)
    cap(c, "WRONG", t, T_WRONG, S[1] + 0.6, 300, 150, RED)
    cap(c, "HOTTEST = VENUS", t, S[1] + 0.62, S[2] - 0.08, 430, 118, HOT)


def sc_number(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.06 * seg(t, S[2], S[4]), W / 2, 980, punch(t, T_465, 18, 0.3) + punch(t, T_MELT, 14, 0.25), t):
        vx, vy, vr = 460, 1000, 250
        planet(c, vx, vy, vr, (220, 185, 120), t, 1.0, hot=0.5 + 0.3 * math.sin(t * 2))
        heat_arrows(c, vx, vy, vr, t, seg(t, S[2], S[2] + 0.5), inward=False, color=HOT, n=10)
        k = eout(seg(t, T_FAR, T_465 + 0.2))
        thermo(c, 880, 560, 760, k, HOT, seg(t, S[2] + 0.1, S[2] + 0.5))
        kk = seg(t, T_465, T_465 + 0.35)
        if kk > 0:
            text(c, "465 C", 880, 470, 120 * (0.7 + 0.3 * back(kk)), HOT, kk, 0.9, rot=-4)
        mk = seg(t, T_MELT, T_MELT + 0.4)
        if mk > 0:
            text(c, "MELTS LEAD", W / 2, 1640, 72, RED, mk, 0.8 + 0.2 * back(mk), wt_="ExtraBold")
            ring(c, vx, vy, t, T_MELT, 300, RED, 0.5)
    cap(c, "TWICE AS FAR...", t, S[2], T_465 - 0.1, 300, 100)
    cap(c, "STILL THIS HOT", t, T_465 + 0.05, S[3] - 0.08, 300, 104, HOT)


def sc_mercury(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[4], S[5]), W / 2, 980, punch(t, S[4], 12, 0.25) + punch(t, T_MINUS, 12, 0.25), t):
        mx, my, mr = 460, 980, 230
        day = 0.8 * (1 - seg(t, T_NIGHT, T_NIGHT + 0.5))
        planet(c, mx, my, mr, (150, 150, 160), t, 1.0, hot=day)
        heat_arrows(c, mx, my, mr, t, seg(t, S[4] + 0.2, S[4] + 0.7), inward=False, color=HOT, n=11)
        for i in range(6):                           # heat escaping to open space (no blanket)
            ang = -math.pi / 2 + (i - 2.5) * 0.28
            r0 = mr * 1.3 + (t * 220 + i * 60) % 420
            x0 = mx + math.cos(ang) * r0; y0 = my + math.sin(ang) * r0
            stroke(c, line((x0, y0), (x0 + math.cos(ang) * 70, y0 + math.sin(ang) * 70)), HOT, 4, 0.5, 0.8)
        k = 1 - eout(seg(t, T_NIGHT, T_MINUS + 0.2))
        thermo(c, 880, 560, 760, lerp(0.75, 0.08, 1 - k), COLD if t > T_NIGHT else HOT, seg(t, S[4] + 0.1, S[4] + 0.4))
        if t >= T_MINUS:
            kk = seg(t, T_MINUS, T_MINUS + 0.35)
            text(c, "-180 C", 880, 470, 110 * (0.7 + 0.3 * back(kk)), COLD, kk, 0.9, rot=-4)
    cap(c, "MERCURY: NO AIR", t, S[4], T_NIGHT - 0.1, 300, 104)
    cap(c, "HEAT ESCAPES AT NIGHT", t, T_NIGHT, S[5] - 0.08, 300, 92, COLD)


def sc_blanket(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[5], END), W / 2, 980, punch(t, S[5], 12, 0.25) + punch(t, T_TRAP, 14, 0.25), t):
        vx, vy, vr = 430, 940, 210
        planet(c, vx, vy, vr, (220, 185, 120), t, 1.0, hot=0.6)
        bk = eout(seg(t, T_BLANK, T_BLANK + 0.5))                 # the CO2 blanket wraps on
        if bk > 0:
            for rr in range(3):
                stroke(c, circle(vx, vy, vr + 44 + rr * 30), (120, 150, 90), 20 - rr * 4, 0.5 * bk, 0.8)
            text(c, "CO2 BLANKET", vx, vy + vr + 150, 50, (160, 200, 120), seg(t, T_BLANK + 0.2, T_BLANK + 0.5), wt_="ExtraBold")
        if t >= T_TRAP - 0.3:
            heat_arrows(c, vx, vy, vr + 70, t, seg(t, T_TRAP - 0.3, T_TRAP + 0.3), inward=True, color=HOT, n=12)
        # small Earth with a thin blanket, for comparison
        ek = seg(t, T_EARTH, T_EARTH + 0.4)
        if ek > 0:
            ex, ey, er = 860, 1360, 90
            planet(c, ex, ey, er, (70, 130, 200), t, ek, hot=0.1, outline=COLD)
            stroke(c, circle(ex, ey, er + 16), (120, 150, 90), 7, 0.6 * ek, 0.8)
            text(c, "EARTH", ex, ey + er + 56, 42, COLD, ek, wt_="ExtraBold")
    cap(c, "THICK CO2 TRAPS HEAT", t, S[5], T_GREEN - 0.1, 300, 100)
    cap(c, "RUNAWAY GREENHOUSE", t, T_GREEN, T_NEXT - 0.1 if TEASE else END, 300, 104, HOT)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_number), (S[4] - 0.04, sc_mercury), (S[5] - 0.04, sc_blanket)]


def cues():
    c = [(0.02, "open"), (T_HOT1, "ask"), (T_WRONG, "no"), (T_465, "ding"), (T_MELT, "drop"),
         (S[4] - 0.04, "cut"), (T_MINUS, "ding2"), (S[5] - 0.04, "cut"), (T_TRAP, "ding"), (T_EARTH, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "G"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(S[2] + 0.3, T_465 - 0.05), hush=(T_WRONG - 0.2, T_WRONG + 0.5),
    sheet=[0.0, T_WRONG + 0.4, S[2] + 0.6, T_465 + 0.4, T_MELT + 0.3, S[4] + 0.6, T_MINUS + 0.3, T_BLANK + 0.6,
           T_TRAP + 0.2, T_EARTH + 0.4])
