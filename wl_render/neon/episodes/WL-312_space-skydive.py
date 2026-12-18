# -*- coding: utf-8 -*-
"""WL-312 "What If You Skydived From the Edge of Space?" -- Mar 14 2027, B slot. Neon kit episode (spare swapped in
for the slate's straight-line Sahara walk, to break a three-day desert run with WL-313 and WL-317).

Spine: hook (jump from the edge of space and you fall faster than sound) -> Baumgartner 2012: ~39 km up -> air up
there <1% of sea level, barely slows you -> top speed ~1,358 km/h, Mach 1.25, body alone -> lower down the thicker air
brakes you to a normal skydive speed -> value: terminal velocity depends on air density (v_t ~ 1/sqrt(rho)).
Sources: FAI record (Red Bull Stratos, 14 Oct 2012): exit 38,969 m, max 1,357.6 km/h; US Standard Atmosphere:
density at 39 km ~0.004 kg/m^3 vs 1.225 at sea level (~0.3%).
"""
SPEC = {
    "id": "WL-312", "slug": "space-skydive",
    "title": "What If You Skydived From the Edge of Space?",
    "lines": [
        "Jump from the edge of space, and you'd fall faster than the speed of sound.",
        "In twenty twelve, Felix Baumgartner stepped off a capsule thirty-nine kilometers up.",
        "The air up there is less than one percent as thick as at sea level, so it barely slows you.",
        "He hit about thirteen hundred and fifty kilometers per hour, breaking the sound barrier with just his body.",
        "Lower down, thicker air braked him to the speed of a normal skydive.",
        "Terminal speed isn't fixed. It depends on how thick the air is.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.04,
    "sources": [
        "Red Bull Stratos, 14 Oct 2012: Felix Baumgartner jumped from 38,969 m; peak speed 1,357.6 km/h (Mach 1.25) (FAI)",
        "US Standard Atmosphere 1976: air density at 39 km ~0.004 kg/m^3, ~0.3% of sea level (1.225 kg/m^3)",
        "Terminal velocity v_t = sqrt(2mg / (rho C_d A)) scales as 1/sqrt(rho)",
    ],
    "next_tease": "WHY DOES THE DESERT FREEZE AT NIGHT?",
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
T_EDGE = CW("edge", S[0], S[0] + 0.8)
T_FAST = CW("faster", S[0], S[0] + 2.4)
T_FELIX = CW("felix", S[1], S[1] + 1.0)
T_KM = CW("kilometers", S[1], S[1] + 4.0)
T_THICK = CW("thick", S[2], S[2] + 2.4)
T_BARELY = CW("barely", S[2], S[2] + 4.0)
T_HIT = CW("hit", S[3], S[3] + 0.6)
T_BARRIER = CW("barrier", S[3], S[3] + 5.0)
T_LOWER = CW("lower", S[4], S[4] + 0.4)
T_NORMAL = CW("normal", S[4], S[4] + 3.0)
T_TERM = CW("terminal", S[5], S[5] + 0.4)
T_DEPENDS = CW("depends", S[5], S[5] + 2.4)

EARTHB = (70, 120, 200)
SUIT = (235, 238, 245)


def diver(c, x, y, s, t, ang=60.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
    N.character(c, x, y, s, t, a)
    c.restore()


def speed_lines(c, x, y, t, a=1.0, n=10, ln=220):
    rs = np.random.RandomState(3)
    for i in range(n):
        dx = rs.uniform(-90, 90); ph = (t * 3 + rs.uniform(0, 1)) % 1.0
        yy = y - 120 - ph * 320
        stroke(c, line((x + dx, yy), (x + dx, yy - ln * 0.5)), WHITE, 3, a * (1 - ph) * 0.7, 0.5)


def limb(c, a=1.0, cy=2600, r=1700):
    c.drawCircle(W / 2, cy, r, skia.Paint(AntiAlias=True, Color=col(EARTHB, 0.9 * a)))
    stroke(c, circle(W / 2, cy, r + 26), CYAN, 30, 0.16 * a, 1.0, core=False)
    stroke(c, circle(W / 2, cy, r), (130, 180, 245), 4, a, 0.6)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.1, S[1])
    with cam(c, 1.0, W / 2, 960, punch(t, T_FAST, 12, 0.35), t):
        limb(c)
        y = lerp(560, 760, k)
        speed_lines(c, W / 2, y, t, seg(t, T_FAST, T_FAST + 0.3), 12)
        diver(c, W / 2, y, 0.9, t, -15)
        if t >= T_FAST:
            text(c, "FASTER THAN SOUND", W / 2, 1150, 66, GOLD, seg(t, T_FAST, T_FAST + 0.3), wt_="Black")
    cap(c, "JUMP FROM THE EDGE OF SPACE", t, 0.1, S[1] - 0.08, 300, 70, WHITE)


def alt_axis(c, a=1.0):
    x0, top, bot = 160, 800, 1600
    stroke(c, line((x0, top), (x0, bot)), DIM, 4, a, 0.4)
    def yk(km): return bot - (bot - top) * km / 42
    for km, lbl, colr in ((8.8, "EVEREST 8.8 km", DIM), (11, "AIRLINER 11 km", DIM), (39, "39 km", GOLD)):
        stroke(c, line((x0 - 14, yk(km)), (x0 + 14, yk(km))), colr, 4, a, 0.5)
        text(c, lbl, x0 + 130 if km < 30 else x0 + 70, yk(km) - (30 if km == 11 else 0), 30, colr, a, wt_="ExtraBold")
    return yk


def sc_felix(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_KM, 10, 0.3), t):
        yk = alt_axis(c, seg(t, S[1], S[1] + 0.4))
        k = seg(t, S[1], T_KM + 0.3)
        by = lerp(1600, yk(39), smooth(k))
        # balloon + capsule
        b = skia.Path(); b.moveTo(700, by - 330); b.cubicTo(560, by - 330, 560, by - 160, 700, by - 90)
        b.cubicTo(840, by - 160, 840, by - 330, 700, by - 330); b.close()
        fill(c, b, (220, 225, 240), 0.35); stroke(c, b, WHITE, 4, 1.0, 0.6)
        stroke(c, line((700, by - 90), (700, by - 20)), DIM, 3, 1.0, 0.3)
        cap_ = skia.Path(); cap_.addRoundRect(skia.Rect.MakeLTRB(660, by - 20, 740, by + 60), 30, 30)
        fill(c, cap_, (90, 100, 140), 0.95); stroke(c, cap_, WHITE, 4, 1.0, 0.6)
        if t >= T_FELIX:
            text(c, "FELIX BAUMGARTNER, 2012", W / 2 + 80, 1760, 40, WHITE, seg(t, T_FELIX, T_FELIX + 0.3), wt_="Black")
    cap(c, "39 KILOMETERS UP", t, S[1], S[2] - 0.08, 300, 90, GOLD)


def sc_thin(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_BARELY, 10, 0.3), t):
        for i, (lbl, frac, colr, y) in enumerate((("SEA LEVEL", 1.0, CYAN, 820), ("39 km UP", 0.003, GOLD, 1180))):
            stroke(c, line((160, y), (920, y)), DIM, 40, 0.35, 0.0, core=False)
            kk = seg(t, S[2] + 0.2 + i * 0.4, S[2] + 0.8 + i * 0.4)
            w = max(6, 760 * frac * eout(kk))
            stroke(c, line((160, y), (160 + w, y)), colr, 40, 1.0, 0.8, core=False)
            text(c, lbl, W / 2, y - 70, 40, colr, kk, wt_="Black")
        text(c, "AIR DENSITY", W / 2, 640, 52, WHITE, seg(t, S[2], S[2] + 0.3), wt_="Black")
        if t >= T_THICK:
            text(c, "≈ 0.3%  (< 1%)", W / 2, 1290, 56, GOLD, seg(t, T_THICK, T_THICK + 0.3), wt_="Black")
        if t >= T_BARELY:
            text(c, "ALMOST NOTHING TO PUSH ON", W / 2, 1460, 46, WHITE, seg(t, T_BARELY, T_BARELY + 0.3), wt_="Black")
    cap(c, "THE AIR IS ALMOST GONE", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def dial(c, x, y, r, v, vmax, t, a=1.0):
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 150, 240)
    stroke(c, arc, DIM, 14, a, 0.3, core=False)
    stroke(c, arc, GOLD, 14, a, 0.9, trim=(0, clamp(v / vmax)), core=False)
    ang = math.radians(150 + 240 * clamp(v / vmax))
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82)), WHITE, 8, a, 0.8)
    c.drawCircle(x, y, 18, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    sa = math.radians(150 + 240 * 1062 / vmax)                 # local speed of sound (~295 m/s in that cold air)
    stroke(c, line((x + math.cos(sa) * (r - 40), y + math.sin(sa) * (r - 40)), (x + math.cos(sa) * (r + 40), y + math.sin(sa) * (r + 40))), CYAN, 6, a, 0.8)


def sc_speed(c, t):
    stage(c, t, ground=False)
    v = 1358 * smooth(seg(t, S[3], T_BARRIER))
    with cam(c, 1.0, W / 2, 960, punch(t, T_BARRIER, 14, 0.4), t):
        dial(c, W / 2, 1000, 300, v, 1500, t)
        text(c, "%s km/h" % format(int(v), ","), W / 2, 1150, 70, WHITE, 1.0, wt_="Black")
        text(c, "SOUND", W / 2 + 330, 760, 34, CYAN, 1.0, wt_="Black")
        if t >= T_BARRIER:
            text(c, "MACH 1.25 — NO PLANE", W / 2, 1460, 56, GOLD, seg(t, T_BARRIER, T_BARRIER + 0.3), wt_="Black")
    cap(c, "SUPERSONIC, BODY ONLY", t, S[3], S[4] - 0.08, 300, 84, WHITE)


def sc_brake(c, t):
    stage(c, t, ground=False)
    x0, x1, y0, y1 = 180, 940, 1520, 700
    with cam(c, 1.0, W / 2, 960, punch(t, T_NORMAL, 10, 0.3), t):
        stroke(c, line((x0, y0), (x1, y0)), DIM, 4, 1.0, 0.4); stroke(c, line((x0, y0), (x0, y1)), DIM, 4, 1.0, 0.4)
        text(c, "ALTITUDE ↓", 790, y0 + 50, 32, DIM, 1.0, wt_="ExtraBold")
        text(c, "SPEED", x0 + 20, y1 - 40, 32, DIM, 1.0, wt_="ExtraBold")
        k = seg(t, S[4] - 0.2, T_NORMAL + 0.5)
        p = skia.Path(); p.moveTo(x0, y0)
        for i in range(1, 61):
            u = i / 60; sp = (1 - math.exp(-u * 9)) * math.exp(-max(0, u - 0.18) * 5.2) + 0.15 * min(1, u * 3)
            p.lineTo(lerp(x0, x1, u), y0 - (y0 - y1) * min(1.0, sp))
        stroke(c, p, GOLD, 7, 1.0, 1.0, trim=(0, k))
        text(c, "1,358 km/h", 330, y1 - 40 + 60, 40, GOLD, seg(t, S[4], S[4] + 0.3), wt_="Black")
        if t >= T_NORMAL:
            text(c, "→ ~200 km/h: NORMAL SKYDIVE", W / 2, y0 + 130, 40, CYAN, seg(t, T_NORMAL, T_NORMAL + 0.3), wt_="Black")
    cap(c, "THICK AIR BRAKES HIM", t, S[4], S[5] - 0.08, 300, 84, WHITE)


def sc_term(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_DEPENDS, 12, 0.35), t):
        text(c, "TERMINAL VELOCITY", W / 2, 760, 74, WHITE, seg(t, T_TERM, T_TERM + 0.3), wt_="Black")
        text(c, "v  ~  1 / √ρ", W / 2, 960, 110, GOLD, seg(t, T_DEPENDS, T_DEPENDS + 0.3),
             0.8 + 0.2 * back(seg(t, T_DEPENDS, T_DEPENDS + 0.3)), wt_="Black")
        text(c, "ρ = AIR DENSITY", W / 2, 1110, 46, CYAN, seg(t, T_DEPENDS + 0.3, T_DEPENDS + 0.7), wt_="Black")
        text(c, "THINNER AIR → HIGHER TOP SPEED", W / 2, 1230, 44, WHITE, seg(t, T_DEPENDS + 0.6, T_DEPENDS + 1.0), wt_="ExtraBold")
    cap(c, "TOP SPEED ISN'T FIXED", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 84, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_felix), (S[2] - 0.04, sc_thin), (S[3] - 0.04, sc_speed),
          (S[4] - 0.04, sc_brake), (S[5] - 0.04, sc_term)]


def cues():
    c = [(0.02, "open"), (T_FAST, "ding"), (S[1] - 0.04, "cut"), (T_KM, "land"), (S[2] - 0.04, "cut"),
         (T_THICK, "pick"), (S[3] - 0.04, "cut"), (T_BARRIER, "land"), (S[4] - 0.04, "cut"), (T_NORMAL, "ding"),
         (S[5] - 0.04, "cut"), (T_DEPENDS, "pick")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_HIT - 0.2, T_BARRIER + 0.2), hush=(T_THICK - 0.1, T_THICK + 0.3),
    sheet=[0.0, T_FAST + 0.5, T_KM + 0.5, T_THICK + 0.5, T_BARELY + 0.5, T_BARRIER + 0.4, T_NORMAL + 0.5,
           T_TERM + 0.3, T_DEPENDS + 1.0])
