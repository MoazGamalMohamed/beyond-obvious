# -*- coding: utf-8 -*-
"""WL-334 "What If You Stood Inside the Biggest Known Star?" — Mar 25 2027, B slot. Neon kit episode.

Spine: hook (put the biggest known star where the Sun is and it swallows Saturn's orbit) -> Stephenson 2-18,
radius ~2,150 solar radii (~10 AU; estimates uncertain) -> Mercury..Jupiter all inside -> light needs ~2.8 h
to cross it -> so puffed up its mean density ~1e-9 g/cm3, about a million times thinner than air -> value:
inside you'd barely feel it, until the ~3,000 C heat. Follow + UP NEXT.
"""
SPEC = {'id': 'WL-334', 'slug': 'biggest-star', 'title': 'What If You Stood Inside the Biggest Known Star?', 'lines': ["Put the biggest known star where the Sun is, and it would swallow Saturn's orbit.", "It's called Stephenson two eighteen, roughly two thousand times wider than the Sun.", 'Mercury, Venus, Earth, Mars and Jupiter would all be inside it.', 'Even light would need almost three hours to cross it.', "Yet it's so puffed up, its outer layers are far thinner than the air we breathe.", "Standing inside a star, you'd barely feel a thing, until the heat.", 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ['Stephenson 2-18: red supergiant, radius estimated ~2,150 solar radii (~10 AU); Saturn orbits at ~9.5 AU', 'Diameter ~3x10^9 km; light crosses it in ~2.8 hours', 'Red-supergiant mean density ~1e-8 g/cm3 vs air ~1.2e-3 g/cm3. Size estimates are uncertain'], 'next_tease': "WHY DOESN'T THE SUN SET FOR MONTHS?"}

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


T_SWALLOW = CW("swallow", S[0], S[0] + 2.6)
T_NAME = CW("called", S[1], S[1] + 0.2)
T_WIDER = CW("times", S[1], S[1] + 2.6)
T_MERC = CW("mercury", S[2], S[2] + 0.2)
T_INSIDE = CW("inside", S[2], S[2] + 2.6)
T_HOURS = CW("hours", S[3], S[3] + 2.0)
T_THIN = CW("thinner", S[4], S[4] + 2.2)
T_AIR = CW("air", S[4], S[4] + 3.0)
T_HEAT = CW("heat", S[5], S[5] + 2.4)

STAR = (255, 90, 60); SUNC = (255, 210, 80)
CX, CY, AU = W / 2, 1060, 37.0                  # 1 AU = 44 px, Saturn's orbit (9.5 AU) = 418 px
ORB = [("MERCURY", 0.39), ("VENUS", 0.72), ("EARTH", 1.0), ("MARS", 1.52), ("JUPITER", 5.2), ("SATURN", 9.54)]
R_STAR = 10.0 * AU                                # ~2,150 solar radii ~ 10 AU


def orbits(c, a=1.0, hi=None):
    for i, (nm, r) in enumerate(ORB):
        colr = GOLD if hi == nm else (140, 160, 220)
        stroke(c, circle(CX, CY, r * AU), colr, 2.5 if r > 1.6 else 1.6, a * (0.9 if r > 1.6 else 0.6), 0.3)
        an = -0.9 + i * 0.95
        c.drawCircle(CX + math.cos(an) * r * AU, CY + math.sin(an) * r * AU, 7 if r > 4 else 4, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    c.drawCircle(CX, CY, 4, skia.Paint(AntiAlias=True, Color=col(SUNC, a)))


def star(c, r, a=1.0, t=0.0):
    if r <= 0 or a <= 0: return
    sh = skia.GradientShader.MakeRadial((CX, CY), r, [col((255, 150, 90), 0.55 * a), col(STAR, 0.40 * a), col((200, 40, 40), 0.25 * a)], [0.0, 0.8, 1.0])
    c.drawCircle(CX, CY, r, skia.Paint(AntiAlias=True, Shader=sh))
    stroke(c, circle(CX, CY, r * (1 + 0.006 * math.sin(t * 3))), STAR, 6, a, 1.0)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, 0.0, T_SWALLOW + 0.4))
    star(c, lerp(0.25 * R_STAR, R_STAR, k), 1.0, t)
    orbits(c, 1.0, "SATURN")
    text(c, "SATURN'S ORBIT", CX, CY - 9.54 * AU - 40, 32, GOLD, 1.0, wt_="Black")
    if t >= T_SWALLOW:
        text(c, "SWALLOWED", CX, 1600, 64, STAR, seg(t, T_SWALLOW, T_SWALLOW + 0.4), wt_="Black")
    cap(c, "THE BIGGEST KNOWN STAR", t, 0.0, S[1] - 0.08, 300, 62, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    star(c, R_STAR, 1.0, t); orbits(c, 0.7)
    a = seg(t, T_NAME, T_NAME + 0.4)
    text(c, "STEPHENSON 2-18", CX, 560, 62, STAR, a, wt_="Black")
    text(c, "RED SUPERGIANT", CX, 620, 32, WHITE, a, wt_="ExtraBold")
    if t >= T_WIDER:
        text(c, "~2,000\u00d7 THE SUN'S WIDTH", CX, 1600, 52, GOLD, seg(t, T_WIDER, T_WIDER + 0.4), wt_="Black")
    cap(c, "STEPHENSON 2-18", t, S[1], S[2] - 0.08, 300, 66, STAR)


def sc_inside(c, t):
    stage(c, t, ground=False)
    star(c, R_STAR, 1.0, t); orbits(c, 0.8)
    names = ["MERCURY", "VENUS", "EARTH", "MARS", "JUPITER"]
    for i, nm in enumerate(names):
        g = seg(t, T_MERC + 0.35 * i, T_MERC + 0.35 * i + 0.3)
        text(c, nm, CX, 560 + 0 * i, 1, WHITE, 0)
        text(c, nm, 200 + (i % 3) * 340, 1560 + (i // 3) * 70, 40, WHITE, g, wt_="Black")
    if t >= T_INSIDE:
        text(c, "ALL INSIDE THE STAR", CX, 590, 56, STAR, seg(t, T_INSIDE, T_INSIDE + 0.4), wt_="Black")
    cap(c, "FIVE PLANETS, INSIDE", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_light(c, t):
    stage(c, t, ground=False)
    star(c, R_STAR, 1.0, t); orbits(c, 0.5)
    k = seg(t, S[3] + 0.1, T_HOURS + 0.3)
    x0, x1 = CX - R_STAR, CX + R_STAR
    stroke(c, line((x0, CY), (lerp(x0, x1, k), CY)), (255, 255, 200), 6, 1.0, 1.0)
    c.drawCircle(lerp(x0, x1, k), CY, 10, skia.Paint(AntiAlias=True, Color=col(WHITE)))
    if t >= T_HOURS:
        text(c, "LIGHT: ~2.8 HOURS TO CROSS", CX, 1600, 50, WHITE, seg(t, T_HOURS, T_HOURS + 0.4), wt_="Black")
    text(c, "~3\u00d710\u2079 km WIDE", CX, 590, 50, GOLD, seg(t, S[3], S[3] + 0.3), wt_="Black")
    cap(c, "EVEN LIGHT TAKES HOURS", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_thin(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, S[4] + 0.1, S[4] + 0.4)
    # two equal boxes: dense air vs nearly empty star gas
    rs = np.random.RandomState(3)
    for bx, n, colr, lab in ((300, 200, CYAN, "AIR"), (780, 3, STAR, "THE STAR")):
        p = skia.Path(); p.addRect(skia.Rect.MakeXYWH(bx - 180, 800, 360, 360)); stroke(c, p, colr, 5, a1, 0.6)
        for i in range(n):
            c.drawCircle(bx - 165 + rs.rand() * 330, 815 + rs.rand() * 330, 5, skia.Paint(AntiAlias=True, Color=col(colr, a1)))
        text(c, lab, bx, 1230, 44, colr, a1, wt_="Black")
    text(c, "~10\u207b\u00b3 g/cm\u00b3", 300, 1300, 38, WHITE, a1, wt_="ExtraBold")
    text(c, "~10\u207b\u2079 g/cm\u00b3", 780, 1300, 38, WHITE, a1, wt_="ExtraBold")
    if t >= T_THIN:
        text(c, "~A MILLION TIMES THINNER", CX, 1500, 52, GOLD, seg(t, T_THIN, T_THIN + 0.4), wt_="Black")
    cap(c, "THINNER THAN AIR", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), skia.Paint(Color=col(STAR, 0.10 + 0.12 * seg(t, T_HEAT - 0.5, T_HEAT + 0.4))))
    N.character(c, CX, 1300, 1.3, t, 1.0, fear=seg(t, T_HEAT, T_HEAT + 0.3))
    text(c, "BARELY ANY GAS", CX, 700, 46, WHITE, seg(t, S[5] + 0.1, S[5] + 0.4), wt_="Black")
    if t >= T_HEAT:
        text(c, "...BUT ~3,000 \u00b0C", CX, 1480, 62, RED, seg(t, T_HEAT, T_HEAT + 0.4), wt_="Black")
    cap(c, "STANDING INSIDE A STAR", t, S[5], S[6] - 0.02, 300, 62, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_name), (S[2] - 0.04, sc_inside), (S[3] - 0.04, sc_light),
          (S[4] - 0.04, sc_thin), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_SWALLOW, "drop"), (S[1] - 0.04, "cut"), (T_WIDER, "ding"), (S[2] - 0.04, "cut"),
         (S[3] - 0.04, "cut"), (T_HOURS, "ding2"), (S[4] - 0.04, "cut"), (T_THIN, "ding"), (S[5] - 0.04, "cut"), (T_HEAT, "no")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "Dm")],
    riser=(S[0] + 0.3, T_SWALLOW), hush=(T_HEAT - 0.05, T_HEAT + 0.4),
    sheet=[0.05, T_SWALLOW + 0.6, T_WIDER + 0.6, T_INSIDE + 0.6, T_HOURS + 0.6, T_THIN + 0.6, T_HEAT + 0.6])
