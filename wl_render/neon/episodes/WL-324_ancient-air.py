# -*- coding: utf-8 -*-
"""WL-324 "What If You Could Breathe Ancient Earth's Air?" — Mar 20 2027, B slot. Neon kit episode.

Late Carboniferous/early Permian atmospheric O2 ~30-35% (Berner model) vs 21% today. Meganeura (griffinfly) wingspan ~70 cm. Insects breathe by tracheal diffusion, limiting body size; hyperoxia raises the limit (Harrison et al., Proc. R. Soc. B 2010). High O2 also makes even moist vegetation burn readily (fire-frequency evidence, charcoal record).
"""
SPEC = {
    "id": 'WL-324', "slug": 'ancient-air',
    "title": "What If You Could Breathe Ancient Earth's Air?",
    "lines": [
        'Three hundred million years ago, dragonflies had wings seventy centimetres across.',
        "The air back then was about thirty five percent oxygen. Today it's twenty one.",
        "Insects don't have lungs. They breathe through tiny tubes that pipe air into their bodies.",
        'Air only seeps so far down those tubes, so oxygen sets a limit on size.',
        'With richer air, that limit grew, and so did the bugs.',
        'But that air was a fire hazard. Even damp forests could burst into flames.',
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Carboniferous-Permian O2 peaked ~30-35% (Berner, GEOCARBSULF); 21% today',
        'Meganeura griffinflies: wingspan ~70 cm',
        'Tracheal diffusion limits insect size; hyperoxia allows larger insects (Harrison, Kaiser & VandenBrooks, Proc. R. Soc. B 277, 1937 (2010))',
        'High O2 lets even moist plant matter ignite (charcoal record of frequent wildfires)',
    ],
    "next_tease": "WHY IS THERE SNOW THAT'S BRIGHT PINK?",
}

import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_WINGS = CW("wings", S[0], S[0] + 2.4)
T_ACROSS = CW("across", S[0], S[0] + 3.6)
T_OXY = CW("oxygen", S[1], S[1] + 2.2)
T_TODAY = CW("today", S[1], S[1] + 2.8)
T_LUNGS = CW("lungs", S[2], S[2] + 1.0)
T_TUBES = CW("tubes", S[2], S[2] + 2.6)
T_SEEPS = CW("seeps", S[3], S[3] + 0.6)
T_LIMIT = CW("limit", S[3], S[3] + 2.6)
T_GREW = CW("grew", S[4], S[4] + 1.0)
T_BUGS = CW("bugs", S[4], S[4] + 1.8)
T_FIRE = CW("fire", S[5], S[5] + 1.0)
T_FLAMES = CW("flames", S[5], S[5] + 3.0)

BUG = (120, 230, 170); OXC = (120, 200, 255); FIREC = (255, 120, 40)


def dragonfly(c, x, y, s, a=1.0, t=0.0, colr=BUG):
    flap = 4.0 * math.sin(t * 30)
    for sd in (-1, 1):
        for k, (dy, ln, wd, sweep) in enumerate([(-0.1, 1.25, 0.17, 6), (0.12, 1.15, 0.2, 14)]):
            c.save(); c.translate(x, y + dy * s); c.rotate(sd * (sweep + flap))
            wp = skia.Path()
            wp.addOval(skia.Rect.MakeLTRB(sd * s * 0.08, -wd * s, sd * ln * s, wd * s) if sd > 0 else skia.Rect.MakeLTRB(sd * ln * s, -wd * s, sd * s * 0.08, wd * s))
            fill(c, wp, (200, 240, 255), 0.25 * a); stroke(c, wp, (200, 240, 255), 2, 0.8 * a, 0.3)
            stroke(c, line((sd * s * 0.08, 0), (sd * ln * s * 0.95, 0)), (200, 240, 255), 1.5, 0.6 * a, 0.0)
            c.restore()
    ab = skia.Path(); ab.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.05, y + s * 0.1, x + s * 0.05, y + s * 1.6), s * 0.05, s * 0.05)
    fill(c, ab, colr, a)
    for i in range(7):
        yy = y + s * (0.25 + i * 0.19)
        stroke(c, line((x - s * 0.05, yy), (x + s * 0.05, yy)), BG1, 2, 0.6 * a, 0.0)
    th = skia.Path(); th.addOval(skia.Rect.MakeLTRB(x - s * 0.11, y - s * 0.25, x + s * 0.11, y + s * 0.2)); fill(c, th, colr, a)
    for sd in (-1, 1):
        c.drawCircle(x + sd * s * 0.08, y - s * 0.32, s * 0.09, skia.Paint(AntiAlias=True, Color=col((90, 180, 255), a)))


def sc_hook(c, t):
    stage(c, t, ground=False)
    dragonfly(c, W / 2, 880, 360, 1.0, t)
    dragonfly(c, 920, 1250, 60, 1.0, t)
    text(c, "TODAY", 920, 1400, 28, DIM, 1.0, wt_="ExtraBold")
    if t >= T_ACROSS:
        a2 = seg(t, T_ACROSS, T_ACROSS + 0.4)
        dim_arrow(c, W / 2 - 450, W / 2 + 450, 640, "~70 cm WINGSPAN", GOLD, a2, px=44)
    if t >= T_WINGS:
        text(c, "MEGANEURA · 300 MILLION YEARS AGO", W / 2, 1520, 34, BUG, seg(t, T_WINGS, T_WINGS + 0.4), wt_="Black")
    cap(c, "DRAGONFLIES LIKE HAWKS", t, 0.0, S[1] - 0.08, 300, 60, WHITE)


def o2bar(c, x, frac, label, colr, a, k):
    yb, hmax = 1350, 700
    h = hmax * frac / 0.4 * k
    bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x - 110, yb - h, x + 110, yb), 20, 20)
    fill(c, bp, colr, 0.8 * a); stroke(c, bp, colr, 3, a, 0.5)
    text(c, "%d%%" % round(frac * 100), x, yb - h - 50, 60, colr, a * seg(k, 0.6, 1.0), wt_="Black")
    text(c, label, x, yb + 50, 36, WHITE, a, wt_="Black")


def sc_oxy(c, t):
    stage(c, t, ground=False)
    o2bar(c, 330, 0.35, "THEN", OXC, seg(t, T_OXY - 0.2, T_OXY + 0.2), eout(seg(t, T_OXY, T_OXY + 0.8)))
    o2bar(c, 750, 0.21, "TODAY", DIM, seg(t, T_TODAY - 0.2, T_TODAY + 0.2), eout(seg(t, T_TODAY, T_TODAY + 0.8)))
    text(c, "OXYGEN IN THE AIR", W / 2, 520, 44, OXC, seg(t, S[1], S[1] + 0.4), wt_="Black")
    cap(c, "RICHER AIR", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def insect(c, x, y, s, a, tubes=0.0):
    # side-view beetle-like insect body with branching air tubes (tracheae)
    for seg_ in [(x - s * 0.9, x - s * 0.45, 0.32), (x - s * 0.45, x + s * 0.15, 0.36), (x + s * 0.15, x + s * 1.1, 0.42)]:
        bp = skia.Path(); bp.addOval(skia.Rect.MakeLTRB(seg_[0], y - s * seg_[2], seg_[1], y + s * seg_[2]))
        fill(c, bp, (70, 120, 90), 0.85 * a); stroke(c, bp, BUG, 3, a, 0.4)
    for i in range(3):
        lx = x - s * 0.35 + i * s * 0.25
        lp = skia.Path(); lp.moveTo(lx, y + s * 0.3); lp.lineTo(lx - s * 0.15, y + s * 0.6); lp.lineTo(lx - s * 0.05, y + s * 0.85)
        stroke(c, lp, BUG, 5, a, 0.3)
    stroke(c, line((x - s * 0.85, y - s * 0.2), (x - s * 1.25, y - s * 0.6)), BUG, 3, a, 0.3)
    if tubes > 0:
        for i in range(5):
            sx = x - s * 0.2 + i * s * 0.25
            sp_ = (sx, y + s * 0.28)
            c.drawCircle(sp_[0], sp_[1], 8, skia.Paint(AntiAlias=True, Color=col(OXC, a * tubes)))
            tp = skia.Path(); tp.moveTo(*sp_); tp.lineTo(sx, y - s * 0.05)
            tp.moveTo(sx, y); tp.lineTo(sx - s * 0.12, y - s * 0.18); tp.moveTo(sx, y); tp.lineTo(sx + s * 0.12, y - s * 0.16)
            stroke(c, tp, OXC, 4, a * tubes, 0.6, trim=(0, tubes))


def sc_tubes(c, t):
    stage(c, t, ground=False)
    insect(c, W / 2, 1000, 340, 1.0, tubes=seg(t, T_TUBES - 0.3, T_TUBES + 0.6))
    if t >= T_LUNGS:
        text(c, "NO LUNGS", W / 2, 560, 60, RED, seg(t, T_LUNGS, T_LUNGS + 0.4), wt_="Black")
    if t >= T_TUBES:
        text(c, "AIR TUBES: TRACHEAE", W / 2, 1420, 44, OXC, seg(t, T_TUBES, T_TUBES + 0.4), wt_="Black")
    cap(c, "INSECTS BREATHE THROUGH TUBES", t, S[2], S[3] - 0.08, 300, 54, WHITE)


def sc_seep(c, t):
    stage(c, t, ground=False)
    x0, x1, y = 120, 960, 1000
    tp = skia.Path(); tp.addRoundRect(skia.Rect.MakeLTRB(x0, y - 70, x1, y + 70), 70, 70)
    stroke(c, tp, BUG, 5, 1.0, 0.5)
    rnd = random.Random(4)
    reach = 0.75 * seg(t, T_SEEPS - 0.2, T_LIMIT)
    for i in range(70):
        u = rnd.random() ** 1.6
        if u > reach: continue
        ph = (t * 0.3 + rnd.random()) % 1.0
        x = x0 + 40 + u * (x1 - x0 - 80); yy = y + rnd.uniform(-45, 45)
        c.drawCircle(x, yy, 7, skia.Paint(AntiAlias=True, Color=col(OXC, 0.9 * (1 - u / max(reach, 0.01)) + 0.1)))
    text(c, "O₂ IN →", x0 + 20, y - 120, 40, OXC, 1.0, wt_="Black")
    if t >= T_LIMIT:
        xl = x0 + 40 + 0.75 * (x1 - x0 - 80)
        stroke(c, line((xl, y - 140), (xl, y + 140)), RED, 6, seg(t, T_LIMIT, T_LIMIT + 0.3), 0.6, dash=[14, 10])
        text(c, "DIFFUSION LIMIT = SIZE LIMIT", W / 2, 1300, 42, RED, seg(t, T_LIMIT, T_LIMIT + 0.4), wt_="Black")
    cap(c, "AIR ONLY SEEPS SO FAR", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_grow(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, T_GREW - 0.3, T_BUGS + 0.6))
    o2bar(c, 170, 0.21 + 0.14 * k, "O₂", OXC, 1.0, 1.0)
    dragonfly(c, 680, 900, 110 + 170 * k, 1.0, t)
    if t >= T_BUGS:
        text(c, "MORE O₂ → BIGGER BUGS", 640, 1500, 44, GOLD, seg(t, T_BUGS, T_BUGS + 0.4), wt_="Black")
    cap(c, "THE LIMIT GREW", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def tree(c, x, y, s, a):
    stroke(c, line((x, y), (x, y - s * 2.2)), (110, 90, 70), s * 0.18, a, 0.0)
    for i in range(6):
        ang = -0.6 + i * 0.24
        lp = skia.Path(); lp.moveTo(x, y - s * 2.2)
        lp.quadTo(x + math.sin(ang) * s * 0.9, y - s * 2.2 - s * 0.6, x + math.sin(ang) * s * 1.4, y - s * 2.2 + s * 0.2)
        stroke(c, lp, (80, 170, 100), s * 0.09, a, 0.2)


def flame(c, x, y, s, t, a):
    f = 1 + 0.12 * math.sin(t * 18 + x)
    p = skia.Path(); p.moveTo(x - s * 0.5, y)
    p.cubicTo(x - s * 0.6, y - s * 0.8 * f, x - s * 0.1, y - s * 0.9 * f, x, y - s * 1.6 * f)
    p.cubicTo(x + s * 0.1, y - s * 0.9 * f, x + s * 0.6, y - s * 0.8 * f, x + s * 0.5, y); p.close()
    fill(c, p, FIREC, 0.85 * a)
    q = skia.Path(); q.moveTo(x - s * 0.25, y)
    q.cubicTo(x - s * 0.3, y - s * 0.5 * f, x, y - s * 0.5, x, y - s * 0.9 * f)
    q.cubicTo(x, y - s * 0.5, x + s * 0.3, y - s * 0.5 * f, x + s * 0.25, y); q.close()
    fill(c, q, (255, 220, 90), a)


def sc_fire(c, t):
    stage(c, t, ground=True)
    for i in range(5):
        tree(c, 140 + i * 200, G, 130, 1.0)
    burn = seg(t, T_FIRE - 0.2, T_FLAMES + 0.6)
    for i in range(9):
        g = seg(burn, i * 0.08, i * 0.08 + 0.4)
        if g > 0: flame(c, 90 + i * 112, G, 110 * g, t, g)
    if t >= T_FIRE:
        text(c, "35% O₂ = A FIRE HAZARD", W / 2, 560, 48, FIREC, seg(t, T_FIRE, T_FIRE + 0.4), wt_="Black")
    if t >= T_FLAMES:
        text(c, "EVEN DAMP FORESTS BURN", W / 2, 1440, 42, WHITE, seg(t, T_FLAMES, T_FLAMES + 0.4), wt_="Black")
    cap(c, "BUT THE AIR BURNED", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_oxy), (S[2] - 0.04, sc_tubes), (S[3] - 0.04, sc_seep),
          (S[4] - 0.04, sc_grow), (S[5] - 0.04, sc_fire)]


def cues():
    return sorted([(0.02, "open"), (T_ACROSS, "ding"), (S[1] - 0.04, "cut"), (T_TODAY, "ding"), (S[2] - 0.04, "cut"),
                   (T_LUNGS, "no"), (S[3] - 0.04, "cut"), (T_LIMIT, "ding"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_FLAMES, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[3], "C"), (S[3], S[5], "Am"), (S[5], END + 1, "Dm")],
    riser=(T_GREW - 0.3, T_BUGS + 0.4), hush=(T_LUNGS - 0.1, T_LUNGS + 0.4),
    sheet=[0.06, T_ACROSS + 0.6, T_TODAY + 1.0, T_TUBES + 0.8, T_LIMIT + 0.8, T_BUGS + 0.6, T_FLAMES + 0.8])
