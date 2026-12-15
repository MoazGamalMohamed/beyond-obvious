# -*- coding: utf-8 -*-
"""Physics of Danger daily short J74: the calm-looking water below a low weir. Water pouring over the weir plunges to
the bottom, then rises and turns back toward the weir like a wheel (a recirculating hydraulic jump, 'the drowning
machine'); whoever falls in is carried round and round and can't get out.
Rules: stay well away from any weir or barrage, even a small one; if caught, go down and leave with the water moving
downstream along the bottom; to rescue, throw a rope from the bank, never jump in after them.
    python fisabil/cine/shorts/s74_weir.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S74_weir.md")
PRE = "FS-P074"; SECTION = {3, 6, 10}
WX, UP, DN, BOT = 380, 1020, 1220, 1540                     # weir face x, upstream level, downstream level, river bed
RC = (590, 1310); RA, RB = 170, 90                          # roller centre and radii
_R = np.random.default_rng(74).random((80, 4))


def river(c, t, a=1.0, calm=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, DN)); fill(c, sk, (16, 20, 32), a)
    up = skia.Path(); up.addRect(skia.Rect.MakeLTRB(-2000, UP, WX, BOT)); fill(c, up, CYAN, 0.18 * a)
    dn = skia.Path(); dn.addRect(skia.Rect.MakeLTRB(WX, DN, 4000, BOT)); fill(c, dn, CYAN, 0.18 * a)
    wl = skia.Path(); wl.addRect(skia.Rect.MakeLTRB(WX - 60, UP + 20, WX, 2600)); fill(c, wl, (60, 60, 70), a); stroke(c, wl, WHITE, 6, a)
    bed = skia.Path(); bed.addRect(skia.Rect.MakeLTRB(-2000, BOT, 4000, 2600)); fill(c, bed, (50, 40, 30), a); stroke(c, line((-2000, BOT), (4000, BOT)), DIM, 5, a, glow=0)
    s = skia.Path(); s.moveTo(-2000, UP)
    for x in range(-2000, WX - 59, 40): s.lineTo(x, UP + 3 * math.sin(x * 0.02 + t))
    stroke(c, s, CYAN, 5, a, glow=0.6)
    s2 = skia.Path(); s2.moveTo(WX, DN)
    for x in range(WX, 4001, 30): s2.lineTo(x, DN + (3 if x > 800 else 3 + 6 * (1 - calm)) * math.sin(x * 0.03 + t * 2))
    stroke(c, s2, CYAN, 5, a, glow=0.6)
    sh = skia.Path(); sh.moveTo(WX - 60, UP); sh.cubicTo(WX + 10, UP, WX + 60, UP + 60, WX + 90, DN + 40)    # falling sheet
    stroke(c, sh, WHITE, 10, 0.8 * a, glow=0.8)
    for j in range(10):
        q = _R[j]; ph = (t * 1.5 + q[0]) % 1.0
        glow_blob(c, WX + 70 + 140 * q[1], DN - 10 + 20 * ph, 30, WHITE, 0.25 * a * (1 - ph))


def flow(c, pts, t, color=WHITE, a=1.0, n=10, sp=0.5, r=9):
    L = [0.0]
    for j in range(1, len(pts)): L.append(L[-1] + math.dist(pts[j - 1], pts[j]))
    for m in range(n):
        s = ((m / n + t * sp) % 1.0) * L[-1]
        j = next((jj for jj in range(1, len(pts)) if L[jj] >= s), len(pts) - 1)
        w = (s - L[j - 1]) / max(1e-6, L[j] - L[j - 1])
        x, y = lerp(pts[j - 1][0], pts[j][0], w), lerp(pts[j - 1][1], pts[j][1], w)
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(color, a)))


def roll_pts(n=40):
    return [(RC[0] - RA * math.cos(2 * math.pi * m / n), RC[1] + RB * math.sin(2 * math.pi * m / n)) for m in range(n + 1)]


def plunge_pts():
    return [(WX - 50, UP + 4), (WX + 30, UP + 40), (WX + 80, DN + 60), (WX + 110, BOT - 40), (WX + 300, BOT - 30), (WX + 600, BOT - 30), (1300, BOT - 40)]


def swimmer(c, x, y, t, a=1.0, fear=1.0):
    c.drawCircle(x, y, 30, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    for sg in (-1, 1):
        an = t * 9 + sg
        stroke(c, line((x + sg * 20, y + 20), (x + sg * 60 + 14 * math.cos(an), y - 30 + 20 * math.sin(an))), WHITE, 12, a, glow=0.3)
    if fear > 0.5:
        for sg in (-1, 1): c.drawCircle(x + sg * 10, y - 4, 4, skia.Paint(AntiAlias=True, Color=col(BG, a)))


def on_roll(f):
    an = 2 * math.pi * f
    return (RC[0] - RA * math.cos(an), RC[1] - RB * math.sin(an))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the weir is small and the water below it looks calm
        cam(c, lerp(0.8, 1.0, smooth(seg(u, 0, d))), 560, 1200, t=t); river(c, t)
    elif i == 1:                                 # you jumped in to swim below it
        k = seg(u, 0.1 * d, 0.8 * d)
        cam(c, 0.95, 560, 1200, t=t); river(c, t)
        x = lerp(900, 640, k); y = DN - 300 * 4 * k * (1 - k) - 20 + 60 * k * k
        if k < 1: figure(c, (x, y), 1.4, t, 1.0, facing=-1, lean=lerp(0, 80, k), eyes=1.0, gaze=0.3, hands=(point((x, y), 1.4, -1, lerp(0, 80, k), 30, -180), point((x, y), 1.4, -1, lerp(0, 80, k), 40, -170)))
        if k > 0.85: glow_blob(c, 640, DN, 120, WHITE, 0.5 * (1 - seg(u, 0.85 * d, d)))
    elif i == 2:                                 # the water kept pulling you down and bringing you back to the same place
        f = (u / d) * 1.4 + 0.15
        cam(c, 1.2, 580, 1280, t=t); river(c, t)
        flow(c, roll_pts(), t, WHITE, 0.25, n=14, sp=0.7)
        swimmer(c, *on_roll(f), t)
    elif i == 3:                                 # coming over the weir, the water plunges down fast
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, 600, 1250, t=t); river(c, t)
        flow(c, plunge_pts(), t, YEL, k, n=18, sp=0.6, r=11)
        arrow(c, WX + 70, UP + 120, WX + 95, DN + 120, YEL, 10, k, head=30)
    elif i == 4:                                 # then rises and turns back toward the weir, like a wheel
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, 600, 1250, t=t); river(c, t)
        flow(c, plunge_pts(), t, YEL, 0.5, n=14, sp=0.6, r=9)
        flow(c, roll_pts(), t, RED, k, n=18, sp=0.7, r=11)
        arc = skia.Path(); arc.addOval(skia.Rect.MakeLTRB(RC[0] - RA, RC[1] - RB, RC[0] + RA, RC[1] + RB)); stroke(c, arc, RED, 4, 0.5 * k, glow=0.8)
        arrow(c, RC[0] + 60, RC[1] - RB - 20, RC[0] - 90, RC[1] - RB - 20, RED, 9, k, head=28)
    elif i == 5:                                 # whoever falls in keeps going round with it and can't get out
        f = (u / d) * 2.2
        cam(c, 1.2, 580, 1280, t=t); river(c, t)
        flow(c, roll_pts(), t, RED, 0.6, n=18, sp=0.7)
        swimmer(c, *on_roll(f), t)
    elif i == 6:                                 # one: stay away from any weir or barrage, even a small one
        cam(c, 0.8, 700, 1150, t=t); river(c, t)
        bank = skia.Path(); bank.addRect(skia.Rect.MakeLTRB(1050, DN - 40, 2000, 2600)); fill(c, bank, (40, 50, 34)); stroke(c, line((1050, DN - 40), (2000, DN - 40)), WHITE, 5)
        man(c, 1110, t, y=DN - 40, facing=-1, gaze=0.3, s=1.4)
        glow_blob(c, RC[0], DN, 260, RED, 0.3 * (0.6 + 0.4 * math.sin(t * 4)))
        check(c, 860, DN - 420, 44, seg(u, 0.5 * d, 0.7 * d))
    elif i == 7:                                 # two: if you fall in, dive down and leave with the water moving downstream
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, 0.95, 640, 1280, t=t); river(c, t)
        flow(c, plunge_pts(), t, GREEN, 0.5, n=14, sp=0.6)
        pts = [on_roll(0.1), (RC[0] - 60, BOT - 60), (RC[0] + 200, BOT - 50), (RC[0] + 500, BOT - 80), (RC[0] + 650, DN - 10)]
        L = [0.0]
        for j in range(1, len(pts)): L.append(L[-1] + math.dist(pts[j - 1], pts[j]))
        s = k * L[-1]; j = next((jj for jj in range(1, len(pts)) if L[jj] >= s), len(pts) - 1)
        w = (s - L[j - 1]) / max(1e-6, L[j] - L[j - 1])
        sp_ = (lerp(pts[j - 1][0], pts[j][0], w), lerp(pts[j - 1][1], pts[j][1], w))
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        stroke(c, p, GREEN, 6, 0.6, glow=0.6)
        swimmer(c, *sp_, t, fear=0.0)
    elif i == 8:                                 # three: to rescue someone, throw a rope from the bank, don't jump in
        k = smooth(seg(u, 0.15 * d, 0.55 * d))
        cam(c, 0.9, 700, 1250, t=t); river(c, t)
        bank = skia.Path(); bank.addRect(skia.Rect.MakeLTRB(1000, DN - 40, 2000, 2600)); fill(c, bank, (40, 50, 34)); stroke(c, line((1000, DN - 40), (2000, DN - 40)), WHITE, 5)
        hp = hip(1070, DN - 40, 1.4)
        man(c, 1070, t, y=DN - 40, s=1.4, facing=-1, lean=6, hands=(None, point(hp, 1.4, -1, 6, 70, -160)))
        sw = on_roll(0.3 + 0.05 * math.sin(t))
        hd = point(hp, 1.4, -1, 6, 70, -160)
        tip = (lerp(hd[0], sw[0] + 20, k), lerp(hd[1], sw[1] - 20, k) - 200 * 4 * k * (1 - k))
        rp = skia.Path(); rp.moveTo(*hd); rp.quadTo((hd[0] + tip[0]) / 2, min(hd[1], tip[1]) - 120 * (1 - k), *tip); stroke(c, rp, YEL, 6, 1.0, glow=0.6)
        c.drawCircle(*tip, 18, skia.Paint(AntiAlias=True, Color=col(ORANGE)))
        swimmer(c, *sw, t)
        check(c, 1180, DN - 160, 44, seg(u, 0.7 * d, 0.88 * d))
    elif i == 9:                                 # and the calm water below the weir is the most dangerous spot
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, lerp(0.9, 1.2, k), 580, 1250, t=t); river(c, t)
        glow_blob(c, RC[0], DN, 300, RED, 0.45 * k * (0.6 + 0.4 * math.sin(t * 4)))
        flow(c, roll_pts(), t, RED, 0.5 * k, n=18, sp=0.7)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الهدار صغير… والمية تحته هادية", -1.0, px=82)
    elif i == 1: C("نطيت تعوم تحته", 0.0, px=104)
    elif i == 2: C("المية بتشدك لتحت… وترجعك لنفس المكان", 0.0, color=RED, px=70)
    elif i == 3: C("المية بتغطس لتحت بسرعة", 0.0, color=YEL, px=94)
    elif i == 4: C("وترجع لفوق… وتلف زي العجلة", 0.0, color=YEL, px=84)
    elif i == 5: C("اللي يقع فيها… بيلف معاها", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("ابعد عن أي هدار… حتى لو صغير", 0.3, color=GREEN, px=82)
    elif i == 7: step(c, u, 2); C("غطس لتحت… واطلع مع المية لقدام", 0.3, color=GREEN, px=78)
    elif i == 8: step(c, u, 3); C("ارميله حبل من البر… ما تنطش", 0.3, color=GREEN, px=82)
    elif i == 9: C("المية الهادية تحت الهدار… أخطر حتة", 0.0, color=CYAN, px=76)


def cfg():
    return cfg_default("water", sfx=[(when(1, 0.8), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s74", cfg=cfg)
