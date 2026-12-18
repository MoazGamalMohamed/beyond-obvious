# -*- coding: utf-8 -*-
"""WL-309 "Why Are Blue Eyes Blue?" -- Mar 13 2027, A slot. Neon kit episode.

Spine: hook (no human eye contains blue pigment) -> brown eyes (melanin in the front layer of the iris, the stroma)
-> blue eyes (almost no melanin there, light goes in) -> mechanism (fibres in the clear stroma scatter short blue
wavelengths back out; longer red light passes deeper and is absorbed by the dark back layer) -> link (same scattering
that makes the sky blue) -> value (so blue eyes can look grey or green as the light changes). Named: Tyndall
scattering / structural colour. Sources: Sturm & Larsson, Pigment Cell Melanoma Res. (2009); Prota et al. (1998).
"""
SPEC = {
    "id": "WL-309", "slug": "blue-eyes",
    "title": "Why Are Blue Eyes Blue?",
    "lines": [
        "There is no blue pigment in a single human eye.",
        "Brown eyes get their color from a dark pigment, melanin, in the front of the iris.",
        "Blue eyes have almost none there, so the light goes in instead.",
        "Tiny fibers scatter the short blue light back out, while red light sinks deeper and is absorbed.",
        "It's the same trick that makes the sky blue.",
        "That's why blue eyes can look grey, or even green, when the light changes.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Sturm & Larsson, Pigment Cell Melanoma Res. 22, 544 (2009): blue irises have little melanin in the anterior stroma",
        "Blue is structural: short wavelengths are scattered by the stroma (Tyndall scattering); long ones are absorbed by the pigmented posterior epithelium",
        "The same short-wavelength scattering colours the daytime sky (Rayleigh scattering)",
    ],
    "next_tease": "WHAT IF GRAVITY SWITCHED OFF FOR 5 SECONDS?",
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


# ---- cue words ----
T_PIG = CW("pigment", S[0], S[0] + 1.0)
T_BROWN = CW("brown", S[1], S[1] + 0.3)
T_MEL = CW("melanin", S[1], S[1] + 2.6)
T_NONE = CW("none", S[2], S[2] + 1.0)
T_IN = CW("instead", S[2], S[2] + 2.4)
T_SCAT = CW("scatter", S[3], S[3] + 1.0)
T_RED = CW("red", S[3], S[3] + 2.4)
T_ABS = CW("absorbed", S[3], S[3] + 4.0)
T_SKY = CW("sky", S[4], S[4] + 1.8)
T_GREY = CW("gr", S[5], S[5] + 1.4)
T_GREEN = CW("green", S[5], S[5] + 2.2)

BLUEI = (70, 150, 235)
BROWNI = (130, 80, 45)
GREYI = (140, 155, 170)
GREENI = (95, 160, 120)
MEL = (110, 65, 35)
REDL = (255, 80, 80)
BLUEL = (90, 170, 255)


def eye(c, x, y, s, iris, t, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    alm = skia.Path(); alm.moveTo(-300, 0); alm.quadTo(0, -250, 300, 0); alm.quadTo(0, 230, -300, 0); alm.close()
    fill(c, alm, (235, 238, 245), 0.95 * a)
    c.save(); c.clipPath(alm, doAntiAlias=True)
    c.drawCircle(0, 0, 120, skia.Paint(AntiAlias=True, Color=col(iris, a)))
    rs = np.random.RandomState(9)
    for i in range(70):
        ang = i / 70 * 2 * math.pi + rs.uniform(-0.03, 0.03)
        r0, r1 = 46, rs.uniform(90, 118)
        lc = tuple(min(255, v + 60) for v in iris) if i % 2 else tuple(max(0, v - 40) for v in iris)
        stroke(c, line((math.cos(ang) * r0, math.sin(ang) * r0), (math.cos(ang) * r1, math.sin(ang) * r1)), lc, 3, 0.55 * a, 0.0, core=False)
    stroke(c, circle(0, 0, 118), tuple(max(0, v - 70) for v in iris), 8, a, 0.0, core=False)
    c.drawCircle(0, 0, 44, skia.Paint(AntiAlias=True, Color=col((8, 8, 14), a)))
    c.drawCircle(-36, -40, 18, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.9 * a)))
    c.restore()
    stroke(c, alm, WHITE, 6, a, 0.6)
    c.restore()


def section(c, t, front_mel=0.0, a=1.0, y0=900):
    """side cross-section of the iris: clear front layer (stroma) over a dark back layer"""
    fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(120, y0, 960, y0 + 300))
    fill(c, fr, (60, 80, 120), 0.35 * a); stroke(c, fr, WHITE, 3, 0.7 * a, 0.3)
    bk = skia.Path(); bk.addRect(skia.Rect.MakeLTRB(120, y0 + 300, 960, y0 + 380))
    fill(c, bk, (25, 15, 12), 0.95 * a); stroke(c, bk, MEL, 3, a, 0.3)
    rs = np.random.RandomState(3)
    for i in range(26):                                      # collagen fibres of the stroma
        fx, fy = rs.uniform(150, 930), rs.uniform(y0 + 30, y0 + 270)
        stroke(c, line((fx - 40, fy), (fx + 40, fy + rs.uniform(-12, 12))), (180, 200, 230), 3, 0.45 * a, 0.2)
    if front_mel > 0:
        for i in range(int(160 * front_mel)):
            c.drawCircle(rs.uniform(130, 950), rs.uniform(y0 + 10, y0 + 120), 8, skia.Paint(AntiAlias=True, Color=col(MEL, 0.9 * a)))
    text(c, "FRONT LAYER", 1000 - 160, y0 - 34, 30, DIM, a, wt_="ExtraBold")
    text(c, "DARK BACK LAYER", 1000 - 200, y0 + 420, 30, MEL, a, wt_="ExtraBold")


def ray(c, pts, color, k, a=1.0, w=8):
    if k <= 0: return
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    stroke(c, p, color, w, a, 1.0, trim=(0, k))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 960, punch(t, T_PIG, 12, 0.35), t):
        eye(c, W / 2, 900, 1.45, BLUEI, t)
        if t >= T_PIG:
            a = seg(t, T_PIG, T_PIG + 0.4)
            text(c, "BLUE PIGMENT: 0", W / 2, 1430, 72, BLUEL, a, wt_="Black")
    cap(c, "NO BLUE PIGMENT. ANYWHERE.", t, 0.1, S[1] - 0.08, 300, 74, WHITE)


def sc_brown(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_MEL, 10, 0.3), t):
        eye(c, W / 2, 620, 0.8, BROWNI, t)
        section(c, t, seg(t, T_MEL - 0.3, T_MEL + 0.5), seg(t, S[1] + 0.2, S[1] + 0.6), 900)
        if t >= T_MEL:
            text(c, "MELANIN", W / 2, 1460, 64, (200, 140, 90), seg(t, T_MEL, T_MEL + 0.3), wt_="Black")
    cap(c, "BROWN = DARK PIGMENT", t, S[1], S[2] - 0.08, 300, 84, (200, 140, 90))


def sc_blue(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_IN - 0.3, T_IN + 0.5)
    with cam(c, 1.0, W / 2, 960, punch(t, T_NONE, 10, 0.3), t):
        eye(c, W / 2, 620, 0.8, BLUEI, t)
        section(c, t, 0.08)
        ray(c, [(380, 760), (560, 1080)], WHITE, k, 1.0, 10)
        if t >= T_NONE:
            text(c, "ALMOST NO MELANIN UP FRONT", W / 2, 1460, 46, BLUEL, seg(t, T_NONE, T_NONE + 0.3), wt_="Black")
    cap(c, "BLUE: LIGHT GOES IN", t, S[2], S[3] - 0.08, 300, 84, BLUEL)


def sc_scatter(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SCAT, 10, 0.3), t):
        section(c, t, 0.08)
        ray(c, [(300, 700), (540, 1060)], WHITE, seg(t, S[3], S[3] + 0.4), 1.0, 10)
        for i, ang in enumerate((-2.2, -1.75, -1.3)):
            ex, ey = 540 + math.cos(ang) * 420, 1060 + math.sin(ang) * 420
            ray(c, [(540, 1060), (ex, ey)], BLUEL, seg(t, T_SCAT + 0.1 * i, T_SCAT + 0.1 * i + 0.5), 1.0, 8)
        kr = seg(t, T_RED, T_ABS + 0.2)
        ray(c, [(540, 1060), (640, 1240)], REDL, kr, 1.0 - 0.8 * seg(t, T_ABS, T_ABS + 0.5), 8)
        if t >= T_ABS:
            ring(c, 640, 1240, t, T_ABS, 60, REDL, 0.5)
            text(c, "ABSORBED", 400, 1350, 40, REDL, seg(t, T_ABS, T_ABS + 0.3), wt_="Black")
        text(c, "BLUE SCATTERS BACK", 300, 640, 40, BLUEL, seg(t, T_SCAT, T_SCAT + 0.3), wt_="Black")
        text(c, "TYNDALL SCATTERING", W / 2, 1560, 56, WHITE, seg(t, T_SCAT + 0.6, T_SCAT + 1.0), wt_="Black")
    cap(c, "BLUE BOUNCES BACK OUT", t, S[3], S[4] - 0.08, 300, 84, BLUEL)


def sc_sky(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[4], S[4] + 0.6)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SKY, 12, 0.35), t):
        sky = skia.Path(); sky.addRoundRect(skia.Rect.MakeLTRB(140, 620, 940, 1320), 40, 40)
        fill(c, sky, (60, 140, 230), 0.55 * k); stroke(c, sky, BLUEL, 5, k, 0.8)
        c.drawCircle(820, 740, 60, skia.Paint(AntiAlias=True, Color=col((255, 230, 140), k)))
        glow_blob(c, 820, 740, 110, GOLD, 0.25 * k)
        rs = np.random.RandomState(5)
        for i in range(12):
            mx, my = rs.uniform(220, 760), rs.uniform(820, 1240)
            c.drawCircle(mx, my, 6, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.8 * k)))
            for da in (0, 2.1, 4.2):
                ang = da + i
                stroke(c, line((mx, my), (mx + math.cos(ang) * 40, my + math.sin(ang) * 40)), BLUEL, 3, 0.7 * k, 0.5)
        text(c, "SAME PHYSICS AS THE SKY", W / 2, 1450, 52, WHITE, seg(t, T_SKY, T_SKY + 0.3), wt_="Black")
    cap(c, "THE SKY DOES IT TOO", t, S[4], S[5] - 0.08, 300, 88, WHITE)


def sc_change(c, t):
    stage(c, t, ground=False)
    k1 = smooth(seg(t, T_GREY - 0.1, T_GREY + 0.4)); k2 = smooth(seg(t, T_GREEN - 0.1, T_GREEN + 0.4))
    ir = tuple(int(lerp(lerp(BLUEI[i], GREYI[i], k1), GREENI[i], k2)) for i in range(3))
    with cam(c, 1.0, W / 2, 960, punch(t, T_GREEN, 10, 0.3), t):
        eye(c, W / 2, 900, 1.4, ir, t)
        lbl = "GREEN" if k2 > 0.5 else ("GREY" if k1 > 0.5 else "BLUE")
        text(c, lbl, W / 2, 1300, 72, ir if lbl != "GREY" else WHITE, 1.0, wt_="Black")
        text(c, "COLOR MADE OF LIGHT, NOT PAINT", W / 2, 1440, 44, GOLD, seg(t, T_GREEN + 0.3, T_GREEN + 0.7), wt_="Black")
    cap(c, "IT SHIFTS WITH THE LIGHT", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_brown), (S[2] - 0.04, sc_blue), (S[3] - 0.04, sc_scatter),
          (S[4] - 0.04, sc_sky), (S[5] - 0.04, sc_change)]


def cues():
    c = [(0.02, "open"), (T_PIG, "no"), (S[1] - 0.04, "cut"), (T_MEL, "ding"), (S[2] - 0.04, "cut"),
         (T_NONE, "pick"), (S[3] - 0.04, "cut"), (T_SCAT, "ding"), (T_ABS, "drop"), (S[4] - 0.04, "cut"),
         (T_SKY, "land"), (S[5] - 0.04, "cut"), (T_GREEN, "pick")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_SCAT - 0.3, T_SCAT + 0.3), hush=(T_PIG - 0.1, T_PIG + 0.4),
    sheet=[0.0, T_PIG + 0.5, T_MEL + 0.5, T_IN + 0.4, T_SCAT + 0.8, T_ABS + 0.4, T_SKY + 0.4,
           T_GREY + 0.4, T_GREEN + 0.8])
