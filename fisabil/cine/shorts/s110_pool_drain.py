# -*- coding: utf-8 -*-
"""Physics of Danger daily short J110: the suction outlet at the bottom of a pool. The main drain is plumbed to a
pump that pulls water all the time. A small opening concentrates the pump's pull into a large holding force
(pressure difference times area; reported entrapment forces of several hundred kilograms), enough to hold an adult
under water, and long hair wound into the grate does not come free. Know where the pump switch is, keep everyone
out if a drain cover is broken or missing, tie long hair up and keep away from the outlet (US CPSC, Virginia Graeme
Baker Pool & Spa Safety Act guidance).
    python fisabil/cine/shorts/s110_pool_drain.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S110_pool_drain.md")
PRE = "FS-P110"; SECTION = {3, 6, 10}
WS, PB, PX0, PX1 = 1050, 1720, 40, 760                      # water surface, pool bottom, pool walls
DX = 420                                                   # drain centre
MOT = (950, 950)                                           # pump on the deck
POOL = (20, 70, 110)
HAIR = (150, 100, 60)
KS2 = 2.0


def pool(c, t, a=1.0, flow=1.0, flow_c=CYAN, cover=True):
    dark(c)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(PX0, WS, PX1, PB)); fill(c, p, POOL, 0.8 * a)
    for j in range(5):
        y = WS + 70 + 130 * j; stroke(c, line((PX0, y + 8 * math.sin(t + j)), (PX1, y + 8 * math.sin(t * 1.3 + j))), CYAN, 2, 0.12 * a, glow=0)
    water(c, WS, t, a, amp=5, x0=PX0, x1=PX1, fa=0.0, bottom=PB)
    for x0, x1 in ((-300, PX0), (PX1, 1400)):
        dk = skia.Path(); dk.addRect(skia.Rect.MakeLTRB(x0, WS - 30, x1, 2300)); fill(c, dk, (50, 54, 66), a)
        stroke(c, line((x0, WS - 30), (x1, WS - 30)), WHITE, 6, a, glow=0.4)
    stroke(c, line((PX0, WS - 30), (PX0, PB)), WHITE, 5, 0.6 * a, glow=0.3); stroke(c, line((PX1, WS - 30), (PX1, PB)), WHITE, 5, 0.6 * a, glow=0.3)
    stroke(c, line((PX0, PB), (PX1, PB)), WHITE, 5, 0.6 * a, glow=0.3)
    # pipe: drain -> under the floor -> up to the pump
    pp = skia.Path(); pp.moveTo(DX, PB); pp.lineTo(DX, PB + 70); pp.lineTo(MOT[0], PB + 70); pp.lineTo(MOT[0], MOT[1] + 60)
    stroke(c, pp, (90, 96, 110), 34, a, glow=0); stroke(c, pp, WHITE, 3, 0.4 * a, glow=0)
    if flow > 0:
        L = [(DX, PB), (DX, PB + 70), (MOT[0], PB + 70), (MOT[0], MOT[1] + 60)]
        segs = [math.dist(L[k], L[k + 1]) for k in range(3)]; tot = sum(segs)
        for j in range(7):
            q = (t * 0.5 + j / 7) % 1.0; s_ = q * tot; k = 0
            while s_ > segs[k]: s_ -= segs[k]; k += 1
            f = s_ / segs[k]; x = lerp(L[k][0], L[k + 1][0], f); y = lerp(L[k][1], L[k + 1][1], f)
            fill(c, circle(x, y, 8), flow_c, flow * a)
    motor(c, t, a, on=flow)
    drain(c, a, cover=cover)


def motor(c, t, a=1.0, on=1.0):
    x, y = MOT
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 90, y - 70, x + 90, y + 70), 16, 16); fill(c, b, (40, 46, 58), a)
    stroke(c, b, ORANGE if on > 0.5 else WHITE, 6, a, glow=0.6)
    for j in range(3):
        an = t * 18 * on + j * 2 * math.pi / 3
        stroke(c, line((x, y), (x + 44 * math.cos(an), y + 44 * math.sin(an))), ORANGE if on > 0.5 else WHITE, 8, a, glow=0.5)
    fill(c, circle(x, y, 10), WHITE, a)


def drain(c, a=1.0, cover=True, color=WHITE):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(DX - 70, PB - 8, DX + 70, PB + 6)); fill(c, p, (10, 14, 20), a)
    if cover:
        for j in range(7): stroke(c, line((DX - 66 + 22 * j, PB - 10), (DX - 66 + 22 * j, PB + 6)), color, 5, a, glow=0.4)
    else:
        stroke(c, line((DX - 70, PB - 6), (DX - 10, PB - 40)), RED, 6, a, glow=0.6)
        stroke(c, line((DX + 10, PB - 44), (DX + 66, PB - 8)), RED, 6, a, glow=0.6)


def inflow(c, t, a=1.0, color=CYAN, r=320, n=10):
    for j in range(n):
        q = (t * 0.9 + j / n) % 1.0; an = math.pi + math.pi * (j + 0.5) / n
        rr = lerp(r, 30, q)
        x0, y0 = DX + rr * math.cos(an), PB - 10 + rr * math.sin(an)
        x1, y1 = DX + (rr - 60) * math.cos(an), PB - 10 + (rr - 60) * math.sin(an)
        arrow(c, x0, y0, x1, y1, color, 5, a * math.sin(math.pi * q), head=16)


def under_kid(c, t, hx, hy, ang=90, eyes=1.0, fear=0.0, kick=1.0, a=1.0, tied=False):
    k = 26 * math.sin(t * 6) * kick
    r = kid(c, (hx, hy), KS2, t, a=a, lean=ang, f=1, fear=fear,
            feet=((hx - 70 * KS2, hy - 10 + k), (hx - 70 * KS2, hy + 16 - k)),
            hands=((hx + 60 * KS2, hy - 30 + k), (hx + 70 * KS2, hy - 10 - k)))
    if tied:
        h = r["head"]; fill(c, circle(h[0] - 40 * KS2, h[1] - 30 * KS2, 14 * KS2), HAIR, a)
    return r


def hair(c, head, tgt, t, k, a=1.0, n=6, w=5):
    for j in range(n):
        o = (j - n / 2) * 7
        p = skia.Path(); p.moveTo(head[0] + o, head[1] + 30)
        mx = lerp(head[0], tgt[0], 0.5) + 30 * math.sin(t * 3 + j); my = lerp(head[1], tgt[1], 0.5)
        ex = lerp(head[0] + o, tgt[0] + o * 0.4, k); ey = lerp(head[1] + 80, tgt[1], k)
        p.quadTo(mx, my, ex, ey); stroke(c, p, HAIR, w, a, glow=0.2)


def adult(c, t, x, y, a=1.0, kick=1.0, fear=0.0):
    k = 24 * math.sin(t * 7) * kick
    hp_ = (x, y)
    figure(c, hp_, 1.5, t, a, facing=1, lean=6 * math.sin(t * 5) * kick, fear=fear,
           feet=((x - 110 + k, PB - 10), (x + 110 - k, PB - 10)),
           hands=((x - 120 + k, y - 380), (x + 100 - k, y - 400)))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your son is playing at the bottom of the pool, next to the outlet
        cam(c, 1.0, CX, 1150, t=t); pool(c, t)
        x = lerp(150, 190, 0.5 + 0.5 * math.sin(t * 0.8))
        under_kid(c, t, x, PB - 120, ang=100)
        bubbles(c, x + 170, PB - 180, t, n=4, rise=300)
        stroke(c, circle(DX, PB - 4, 90 + 10 * math.sin(t * 4)), YEL, 5, 0.7, glow=0.8)
    elif i == 1:                                 # suddenly his hair is sucked into the outlet and he can't get up
        cam(c, 1.0, CX, 1150, t=t); pool(c, t)
        k = smooth(seg(u, 0.0, 0.4 * d))
        hx, hy = lerp(170, 220, k), lerp(PB - 120, PB - 170, k)
        tug = 10 * math.sin(t * 9) * seg(u, 0.3 * d, d)
        r = under_kid(c, t, hx, hy + tug, ang=lerp(100, 140, k), fear=k, kick=1 + k)
        hair(c, r["head"], (DX, PB - 8), t, k)
        inflow(c, t, 0.7, RED, r=220, n=8)
        bubbles(c, r["head"][0], r["head"][1] - 40, t, n=6, rise=380, a=0.8)
    elif i == 2:                                 # it is connected to a pump that pulls the water all the time
        cam(c, 1.0, CX, 1150, t=t); pool(c, t, flow=1.0, flow_c=YEL)
        stroke(c, circle(MOT[0], MOT[1], 105), YEL, 6, seg(u, 0.2 * d, 0.4 * d), glow=0.9)
        label(c, "الموتور", MOT[0] - 30, MOT[1] - 160, 62, YEL, seg(u, 0.2 * d, 0.4 * d))
        inflow(c, t, 0.9, CYAN)
    elif i == 3:                                 # suction through a small opening makes a very large force
        z = lerp(1.0, 1.6, smooth(seg(u, 0.0, 0.6 * d)))
        cam(c, z, DX, PB - 220, t=t); pool(c, t)
        inflow(c, t, 1.0, ORANGE, r=380, n=14)
        k = seg(u, 0.4 * d, 0.8 * d)
        arrow(c, DX, PB - 340, DX, PB - 40, RED, 22, k, head=50)
        glow_blob(c, DX, PB - 20, 140, RED, 0.5 * k)
    elif i == 4:                                 # a force that can hold a grown man under water
        cam(c, 1.0, CX, 1150, t=t); pool(c, t)
        k = seg(u, 0.0, d)
        adult(c, t, DX, PB - 60, kick=1 + k, fear=k)
        arrow(c, DX + 170, PB - 200, DX + 70, PB - 40, RED, 14, 1.0, head=36); arrow(c, DX - 170, PB - 200, DX - 70, PB - 40, RED, 14, 1.0, head=36)
        bubbles(c, DX + 30, PB - 520, t, n=7, rise=320, a=0.9)
        glow_blob(c, DX, PB - 10, 140, RED, 0.4)
    elif i == 5:                                 # long hair winds into the grate and won't come out
        cam(c, 2.2, DX, PB - 60, t=t); pool(c, t)
        for j in range(5):
            p = skia.Path(); x0 = DX - 120 + 40 * j
            p.moveTo(x0, PB - 200)
            for m in range(6):
                yy = PB - 160 + 28 * m; xx = DX - 60 + 22 * (m % 6) + 30 * math.sin(t * 2 + j + m)
                p.lineTo(xx, min(yy, PB + 2))
            stroke(c, p, HAIR, 4, 1.0, glow=0.2)
        drain(c, 1.0, color=RED)
    elif i == 6:                                 # one: know where the pump switch is, to turn it off at once
        cam(c, 0.8, CX, 1000, t=t)
        k = seg(u, 0.35 * d, 0.5 * d)
        pool(c, t, flow=1 - k)
        sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(MOT[0] - 50, MOT[1] - 260, MOT[0] + 50, MOT[1] - 140), 12, 12)
        fill(c, sw, (40, 46, 58), 1.0); stroke(c, sw, GREEN if k > 0.5 else RED, 6, 1.0, glow=0.8)
        fill(c, circle(MOT[0], MOT[1] - 200, 22), GREEN if k > 0.5 else RED, 1.0)
        man(c, 830, t, y=WS - 30, facing=1, hands=((MOT[0] - 20, MOT[1] - 200), None))
        check(c, 300, 1350, 60, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: if the outlet cover is broken, nobody goes in the pool
        cam(c, 0.8, CX, 1000, t=t); pool(c, t, cover=False)
        man(c, 830, t, y=WS - 30, facing=-1, gaze=-0.6)
        glow_blob(c, DX, PB - 10, 130, RED, 0.5)
        xmark(c, 440, 1350, 100, seg(u, 0.3 * d, 0.5 * d), 1.0, w=16)
    elif i == 8:                                 # three: long hair tied up, and away from the outlet
        cam(c, 1.0, CX, 1150, t=t); pool(c, t)
        x = 180 + 30 * math.sin(t * 0.8)
        under_kid(c, t, x, WS + 200, ang=95, tied=True)
        stroke(c, line((x + 220, WS + 300), (DX - 90, PB - 40)), GREEN, 5, seg(u, 0.3 * d, 0.5 * d), glow=0.8, dash=(16, 12))
        check(c, 700, 1300, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # danger in the pool... sometimes it's at the bottom
        z = lerp(1.0, 1.5, smooth(seg(u, 0.0, d)))
        cam(c, z, DX, PB - 200, t=t); pool(c, t, flow_c=RED)
        glow_blob(c, DX, PB - 10, 200, RED, 0.35 + 0.15 * math.sin(t * 4))
        inflow(c, t, 0.8, RED)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ابنك بيلعب في قاع البيسين", -1.0, px=90)
    elif i == 1: C("شعره اتشفط جوه الفتحة", 0.0, color=RED, px=96)
    elif i == 2: C("متوصلة بموتور بيشفط طول الوقت", 0.0, color=YEL, px=82)
    elif i == 3: C("فتحة صغيرة… قوة كبيرة أوي", 0.0, color=ORANGE, px=88)
    elif i == 4: C("ممكن تمسك راجل كبير", 0.0, color=RED, px=96)
    elif i == 5: C("الشعر بيتلف جوه الشبكة", 0.0, color=RED, px=92)
    elif i == 6: step(c, u, 1); C("اعرف زرار الموتور فين", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("الغطا مكسور؟ محدش ينزل", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("الشعر مربوط… وبعيد عن الفتحة", 0.3, color=GREEN, px=84)
    elif i == 9: C("الخطر ساعات بيبقى في القاع", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.2), "whoosh", 0.08), (when(6, 0.45), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s110", cfg=cfg)
