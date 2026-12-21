# -*- coding: utf-8 -*-
"""WL-348 "What If the Moon Were a Perfect Mirror?" -- Apr 1 2027, B slot. Neon kit episode.

Spine: hook (a mirror Moon would vanish, leaving one blazing dot) -> today the Moon reflects ~12% (dark as worn
asphalt) -> rough dust scatters light everywhere, so the whole disk glows -> a mirror ball only shows what's around it:
black space -> one tiny image of the Sun, about twice as bright as today's full Moon -> and no more phases.
Slate said "the rest of the night sky would go darker, not brighter": CORRECTED. A perfectly reflecting sphere scatters
sunlight equally in all directions, flux at Earth = F*R^2/(4d^2); the full Moon gives F*p*R^2/d^2 with geometric albedo
p = 0.12, so the mirror Moon sends ~1/(4*0.12) ~ 2x the light of a full Moon, from one point, at every phase.
"""
SPEC = {
    "id": "WL-348", "slug": "moon-mirror",
    "title": "What If the Moon Were a Perfect Mirror? 🪞",
    "lines": ["Turn the Moon into a perfect mirror, and it would vanish from the sky, except for one blazing dot.",
              "Today the Moon reflects only about twelve percent of sunlight. It's as dark as worn asphalt.",
              "But its rough dust scatters light in every direction, so the whole disk glows.",
              "A mirror ball only shows what's around it, and around the Moon is black space.",
              "So you'd see one tiny reflection of the Sun, about twice as bright as a full Moon.",
              "And it would never change shape. A mirror Moon has no phases.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.32, 0.30, 0.32, 0.32],
    "speed": 1.00,
    "sources": ['NASA Moon Fact Sheet: geometric albedo 0.12, Bond albedo 0.11 ("about twelve percent"); worn asphalt albedo ~0.12 (fresh ~0.04)',
                'Lunar regolith is a rough, diffuse (non-specular) reflector, so the whole sunlit disk is bright',
                'A perfectly reflecting specular sphere scatters isotropically (van de Hulst, Light Scattering by Small Particles): flux at Earth = F R^2 / (4 d^2) vs full Moon F p R^2 / d^2 -> 1/(4 x 0.12) ~ 2.1 ("about twice")',
                'Isotropic scattering -> same brightness at every Sun-Moon-Earth angle: no phases; the Sun image is a ~4 arcsec point (R/2 focal distance)'],
    "next_tease": "HOW DOES VOYAGER 1 STILL TALK TO US?",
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


T_VAN = CW("vanish", S[0], S[0] + 3.4)
T_DOT = CW("blazing", S[0], S[0] + 5.2)
T_12 = CW("12", S[1], S[1] + 2.4)
T_ASP = CW("asphalt", S[1], S[1] + 5.0)
T_ROUGH = CW("rough", S[2], S[2] + 0.4)
T_EVERY = CW("every", S[2], S[2] + 2.2)
T_GLOW = CW("glows", S[2], S[2] + 4.0)
T_BALL = CW("ball", S[3], S[3] + 0.6)
T_BLACK = CW("black", S[3], S[3] + 3.8)
T_TINY = CW("tiny", S[4], S[4] + 1.0)
T_TWICE = CW("twice", S[4], S[4] + 3.0)
T_SHAPE = CW("shape", S[5], S[5] + 1.4)
T_PHASE = CW("phases", S[5], S[5] + 3.0)

MOON = (176, 178, 188)
SUNC = (255, 226, 140)
SILVER = (205, 215, 235)
CRATERS = [(-0.35, -0.2, 0.16), (0.25, -0.35, 0.12), (0.1, 0.25, 0.2), (-0.3, 0.42, 0.09), (0.45, 0.15, 0.08), (-0.05, -0.55, 0.07)]


def moon(c, x, y, r, a=1.0):
    if a <= 0.003: return
    glow_blob(c, x, y, r * 1.7, MOON, 0.22 * a)
    fill(c, circle(x, y, r), MOON, a)
    for dx, dy, rx, ry in ((-0.25, -0.25, 0.32, 0.22), (0.18, -0.05, 0.22, 0.28), (-0.05, 0.3, 0.2, 0.13)):   # dark seas
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x + (dx - rx) * r, y + (dy - ry) * r, x + (dx + rx) * r, y + (dy + ry) * r))
        fill(c, o, (120, 122, 136), 0.75 * a, blur=r * 0.06)
    for dx, dy, rr in CRATERS:
        fill(c, circle(x + dx * r, y + dy * r, rr * r * 0.5), (150, 152, 164), 0.8 * a)
        stroke(c, circle(x + dx * r, y + dy * r, rr * r * 0.5), (215, 217, 226), max(1.5, r * 0.012), 0.7 * a, 0.0, core=False)


def glint(c, x, y, s, t, a=1.0):
    """the Sun's reflection: a blazing point with soft glare and four spikes"""
    if a <= 0.003: return
    fl = 1 + 0.08 * math.sin(t * 13)
    glow_blob(c, x, y, 160 * s * fl, SUNC, 0.55 * a)
    glow_blob(c, x, y, 60 * s, WHITE, 0.9 * a)
    for ang in (0, 90, 45, 135):
        L_ = (150 if ang % 90 == 0 else 70) * s * fl
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        stroke(c, line((x - ca * L_, y - sa * L_), (x + ca * L_, y + sa * L_)), SUNC, 4 * s, 0.8 * a, 0.9)
    fill(c, circle(x, y, 10 * s), WHITE, a)


def hookcap(c, t, l1, l2, t1, c2=GOLD, px=84):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 980, 330
    k = seg(t, T_VAN - 0.1, T_VAN + 0.7)
    # NEW reveal: a mirror sheen wipes across the Moon and takes the grey away
    c.save()
    clip = skia.Path(); clip.addRect(skia.Rect.MakeLTRB(cx - r - 200 + (2 * r + 400) * eout(k), 0, W + 400, H))
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    moon(c, cx, cy, r, 1.0)
    c.restore()
    if 0 < k < 1:
        sx = cx - r - 200 + (2 * r + 400) * eout(k)
        stroke(c, line((sx, cy - r - 60), (sx, cy + r + 60)), SILVER, 10, 0.9, 1.2)
    stroke(c, circle(cx, cy, r), SILVER, 3, 0.25 * k, 0.4)
    glint(c, cx - 70, cy - 40, 1.0, t, seg(t, T_DOT - 0.3, T_DOT + 0.1))
    if t >= T_DOT:
        text(c, "ONE BLAZING DOT", W / 2, 1500, 62, SUNC, seg(t, T_DOT, T_DOT + 0.3))
    hookcap(c, t, "WHAT IF THE MOON", "WERE A MIRROR?", S[1] - 0.1, SILVER)


def sc_albedo(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_12 - 0.1, T_12 + 0.7)
    x0, y0, d = 240, 520, 62
    for i in range(100):
        r_, c_ = divmod(i, 10)
        lit = i < int(12 * eout(k)) + (1 if k >= 1 else 0) and i < 12
        p = skia.Path(); p.addRect(skia.Rect.MakeXYWH(x0 + c_ * d, y0 + r_ * d, d - 10, d - 10))
        if lit: fill(c, p, SUNC, 0.9)
        else: fill(c, p, (60, 64, 84), 0.8); stroke(c, p, DIM, 2, 0.4, 0.0, core=False)
    if t >= T_12:
        text(c, "≈ 12% BOUNCES BACK", W / 2, 1180, 64, SUNC, seg(t, T_12, T_12 + 0.3))
    if t >= T_ASP - 0.3:
        a = seg(t, T_ASP - 0.3, T_ASP + 0.1)
        moon(c, 290, 1460, 120, a)
        text(c, "THE MOON", 290, 1640, 40, MOON, a, wt_="ExtraBold")
        text(c, "=", W / 2, 1460, 90, WHITE, a)
        road = poly((650, 1360), (960, 1360), (960, 1560), (650, 1560))
        fill(c, road, (112, 114, 124), a)
        for i in range(3):
            fill(c, poly((680 + i * 100, 1452), (740 + i * 100, 1452), (740 + i * 100, 1468), (680 + i * 100, 1468)), WHITE, 0.8 * a)
        text(c, "WORN ASPHALT", 805, 1640, 40, MOON, a, wt_="ExtraBold")
    cap(c, "THE MOON IS DARK", t, S[1], S[2] - 0.08, 320, 92, WHITE)


def surface_profile():
    pts = []
    for i in range(41):
        x = -40 + (W + 80) * i / 40
        y = 1260 + 60 * math.sin(i * 1.7) * math.cos(i * 0.7) + 30 * math.sin(i * 3.1)
        pts.append((x, y))
    return pts


def sc_rough(c, t):
    stage(c, t, ground=False)
    z = lerp(1.0, 1.25, smooth(seg(t, S[2], S[3])))        # slow push into the dust (macro)
    with cam(c, z, W / 2, 1100, 0, t):
        pts = surface_profile()
        p = line(*pts); q = skia.Path(p); q.lineTo(W + 40, 2200); q.lineTo(-40, 2200); q.close()
        fill(c, q, (48, 50, 64), 1.0); stroke(c, p, MOON, 6, 1.0, 0.6)
        for i in range(5):                              # sunlight coming in, parallel
            x = 180 + i * 180
            yb = 1230
            stroke(c, line((x - 200, 720), (x, yb)), SUNC, 5, 0.9, 0.8, dash=[30, 18], phase=-t * 140)
        k = seg(t, T_EVERY - 0.3, T_EVERY + 0.5)
        if k > 0:
            for i in range(5):
                x = 180 + i * 180
                for j in range(7):
                    ang = math.radians(-170 + j * 26 + i * 7)
                    L_ = 170 * eout(k)
                    stroke(c, line((x, 1230), (x + math.cos(ang) * L_, 1230 + math.sin(ang) * L_)), SUNC, 4, 0.75, 0.6)
    if t >= T_EVERY:
        text(c, "SCATTERED EVERY WHICH WAY", W / 2, 1600, 52, SUNC, seg(t, T_EVERY, T_EVERY + 0.3))
    if t >= T_GLOW:
        text(c, "SO THE WHOLE DISK GLOWS", W / 2, 1690, 44, WHITE, seg(t, T_GLOW, T_GLOW + 0.3), wt_="ExtraBold")
    cap(c, "ROUGH DUST", t, S[2], S[3] - 0.08, 320, 104, WHITE)


def mirror_ball(c, x, y, r, t, a=1.0, sun_at=None):
    sh = skia.GradientShader.MakeRadial((x - r * 0.3, y - r * 0.3), r * 1.4, [col((40, 46, 70), a), col((6, 7, 16), a)])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))
    rs = __import__("random").Random(4)
    for _ in range(26):                                  # tiny reflected stars, squeezed towards the rim
        ang = rs.uniform(0, 2 * math.pi); rr = math.sqrt(rs.uniform(0, 1)) * r * 0.92
        fill(c, circle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, 2.2), (190, 205, 255), 0.6 * a * (0.5 + 0.5 * abs(math.sin(t * 2 + ang))))
    stroke(c, circle(x, y, r), SILVER, 5, a, 0.9)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r * 0.82, y - r * 0.82, x + r * 0.82, y + r * 0.82), 200, 50)
    stroke(c, p, WHITE, 6, 0.5 * a, 0.4)


def sc_ball(c, t):
    stage(c, t, ground=False)
    mirror_ball(c, W / 2, 900, 300, t, 1.0)
    watt(c, 140, 1600, 0.9, t, look=0.6)
    a = seg(t, T_BALL, T_BALL + 0.3)
    text(c, "A MIRROR BALL SHOWS", W / 2, 1300, 46, WHITE, a, wt_="ExtraBold")
    text(c, "WHAT'S AROUND IT", W / 2, 1360, 46, WHITE, a, wt_="ExtraBold")
    if t >= T_BLACK:
        b = seg(t, T_BLACK, T_BLACK + 0.3)
        text(c, "AROUND THE MOON:", 640, 1480, 44, DIM, b, wt_="ExtraBold")
        text(c, "BLACK SPACE", 640, 1560, 74, SILVER, b, 0.8 + 0.2 * back(b))
    cap(c, "A MIRROR SHOWS ITS SURROUNDINGS", t, S[3], S[4] - 0.08, 320, 60, WHITE)


def sc_glint(c, t):
    stage(c, t, ground=False)
    sx, sy = 150, 700; mx, my, mr = 560, 900, 150; ex, ey = 900, 1240
    glow_blob(c, sx, sy, 160, SUNC, 0.5); fill(c, circle(sx, sy, 70), SUNC, 1.0)
    text(c, "SUN", sx, sy + 120, 40, SUNC, 1.0)
    mirror_ball(c, mx, my, mr, t, 1.0)
    fill(c, circle(ex, ey, 46), (80, 150, 255), 1.0); stroke(c, circle(ex, ey, 46), CYAN, 4, 1.0, 0.6)
    text(c, "EARTH", ex, ey + 90, 40, CYAN, 1.0)
    # the one point where the mirror bounces sunlight to Earth: normal bisects Sun and Earth directions
    u1 = ((sx - mx), (sy - my)); u2 = ((ex - mx), (ey - my))
    n1 = math.hypot(*u1); n2 = math.hypot(*u2)
    bx, by = u1[0] / n1 + u2[0] / n2, u1[1] / n1 + u2[1] / n2; nb = math.hypot(bx, by)
    gx, gy = mx + bx / nb * mr, my + by / nb * mr
    k = seg(t, S[4] + 0.1, T_TINY + 0.4)
    stroke(c, line((sx, sy), (lerp(sx, gx, eout(k)), lerp(sy, gy, eout(k)))), SUNC, 5, 0.9, 0.8, dash=[22, 12], phase=-t * 120)
    k2 = seg(t, T_TINY, T_TINY + 0.6)
    if k2 > 0:
        stroke(c, line((gx, gy), (lerp(gx, ex, eout(k2)), lerp(gy, ey, eout(k2)))), SUNC, 5, 0.9, 0.8, dash=[22, 12], phase=-t * 120)
        glint(c, gx, gy, 0.5, t, k2)
    if t >= T_TWICE - 0.2:
        b = seg(t, T_TWICE - 0.2, T_TWICE + 0.2)
        text(c, "≈ 2×", W / 2, 1500, 130, SUNC, b, 0.8 + 0.2 * back(b))
        text(c, "THE LIGHT OF A FULL MOON", W / 2, 1620, 48, WHITE, b, wt_="ExtraBold")
        text(c, "ALL FROM ONE POINT", W / 2, 1690, 40, DIM, seg(t, T_TWICE + 0.3, T_TWICE + 0.6), wt_="ExtraBold")
    cap(c, "A TINY IMAGE OF THE SUN", t, S[4], S[5] - 0.08, 320, 72, WHITE)


def phase_icon(c, x, y, r, f, a=1.0):
    """normal Moon at illuminated fraction f (0 new .. 1 full), waxing (lit on the right)"""
    fill(c, circle(x, y, r), (60, 62, 76), a)
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 180)
    tx = r * (1 - 2 * f)                                  # terminator ellipse half-width
    p.arcTo(skia.Rect.MakeLTRB(x - abs(tx), y - r, x + abs(tx), y + r), 90, -180 if tx > 0 else 180, False)
    p.close()
    fill(c, p, MOON, a)


def sc_phases(c, t):
    stage(c, t, ground=False)
    fs = [0.05, 0.25, 0.5, 0.75, 1.0, 0.75, 0.5, 0.25]
    a = seg(t, S[5], S[5] + 0.25)
    text(c, "TODAY", W / 2, 640, 46, MOON, a)
    for i, f in enumerate(fs):
        x = 135 + i * 115
        if i <= 4: phase_icon(c, x, 760, 46, f, a)
        else:
            c.save(); c.translate(2 * x, 0); c.scale(-1, 1); phase_icon(c, x, 760, 46, f, a); c.restore()
    if t >= T_SHAPE - 0.2:
        k = seg(t, T_SHAPE - 0.2, T_SHAPE + 0.3)
        stroke(c, line((90, 700), (990, 820)), RED, 9, k, 1.0, trim=(0, max(0.005, k)))
    kb = seg(t, T_PHASE - 0.6, T_PHASE)
    text(c, "A MIRROR MOON", W / 2, 1060, 46, SUNC, kb)
    for i in range(8):
        x = 135 + i * 115
        stroke(c, circle(x, 1190, 46), SILVER, 2, 0.3 * kb, 0.3)
        glint(c, x - 10, 1180, 0.22, t + i, kb)
    if t >= T_PHASE:
        text(c, "NO PHASES. EVER.", W / 2, 1460, 84, SUNC, seg(t, T_PHASE, T_PHASE + 0.3))
    cap(c, "SAME DOT, EVERY NIGHT", t, S[5], S[6] - 0.02, 320, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_albedo), (S[2] - 0.04, sc_rough), (S[3] - 0.04, sc_ball),
          (S[4] - 0.04, sc_glint), (S[5] - 0.04, sc_phases)]


def cues():
    return sorted([(0.02, "open"), (T_VAN, "drop"), (T_DOT, "ding"), (S[1] - 0.04, "cut"), (T_12, "ding"), (T_ASP, "pick"),
                   (S[2] - 0.04, "cut"), (T_EVERY, "ding2"), (S[3] - 0.04, "cut"), (T_BLACK, "drop"), (S[4] - 0.04, "cut"),
                   (T_TWICE, "land"), (S[5] - 0.04, "cut"), (T_SHAPE, "no"), (T_PHASE, "ding"), (S[6], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Am"), (S[4], S[5], "G"), (S[5], END + 1, "Dm")],
    riser=(T_TWICE - 0.8, T_TWICE + 0.1), hush=(T_BLACK - 0.1, T_BLACK + 0.4),
    sheet=[0.0, T_VAN + 0.4, T_DOT + 0.5, T_12 + 0.8, T_ASP + 0.5, T_EVERY + 0.6, T_GLOW + 0.4, T_BALL + 0.6, T_BLACK + 0.6,
           T_TINY + 0.6, T_TWICE + 0.7, T_SHAPE + 0.4, T_PHASE + 0.5])
