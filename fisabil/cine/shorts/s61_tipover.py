# -*- coding: utf-8 -*-
"""Physics of Danger daily short J61: a child climbs open drawers and the dresser and TV tip over. A standing object is
stable while its centre of mass is above its base; the child's weight on an open drawer drags the combined centre of
mass forward, and once it passes the front edge the whole unit tips in about a second. Rules: anchor furniture and TVs
to the wall, heavy things low, nothing tempting on top, drawers are not a ladder.
    python fisabil/cine/shorts/s61_tipover.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S61_tv_tipover.md")
PRE = "FS-P061"; SECTION = {3, 6, 10}
WALL = 340
D0, D1, DH = 360, 680, 620                                  # dresser back, front, height
PIV = (D1, FL)                                              # tipping edge (front bottom)
KS = 1.35


def room(c, a=1.0):
    dark(c); floor(c, FL, a)
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(-400, 560, WALL, FL)); fill(c, w, (24, 24, 32), a)
    stroke(c, line((WALL, 560), (WALL, FL)), WHITE, 6, a, glow=0.3)


def dresser(c, t, ang=0.0, opened=(0, 0, 0), a=1.0, tv=True, toy=1.0, strap=0.0, heavy_low=0.0):
    """Dresser tipped forward by ang degrees about its front bottom edge. opened = how far each drawer (top..bottom) is
    pulled out (0..1). Returns a function mapping a point of the upright dresser to the screen."""
    c.save(); c.translate(*PIV); c.rotate(ang); c.translate(-PIV[0], -PIV[1])
    body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(D0, FL - DH, D1, FL)); fill(c, body, (46, 36, 30), a); stroke(c, body, WHITE, 6, a, glow=0.3)
    for j in range(3):
        y0 = FL - DH + 20 + 196 * j; o = 150 * opened[j]
        dp = skia.Path(); dp.addRect(skia.Rect.MakeLTRB(D0 + 20 + o, y0, D1 - 6 + o, y0 + 180)); fill(c, dp, (60, 48, 40), a); stroke(c, dp, ORANGE, 5, a, glow=0.6)
        c.drawCircle(D1 - 40 + o, y0 + 90, 10, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    if heavy_low > 0:
        for j in range(3):
            bx = lerp(D0 + 60 + 80 * j, D0 + 50 + 80 * j, heavy_low); by = lerp(FL - DH - 70, FL - 150, heavy_low)
            b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(bx, by, bx + 70, by + 70)); fill(c, b, (90, 90, 110), a); stroke(c, b, CYAN, 4, a, glow=0.6)
    if tv:
        st = skia.Path(); st.addRect(skia.Rect.MakeLTRB(D0 + 120, FL - DH - 30, D0 + 200, FL - DH)); fill(c, st, (30, 30, 40), a); stroke(c, st, WHITE, 4, a)
        sc = skia.Path(); sc.addRect(skia.Rect.MakeLTRB(D0 + 10, FL - DH - 330, D0 + 330, FL - DH - 30)); fill(c, sc, (14, 18, 30), a); stroke(c, sc, WHITE, 6, a, glow=0.4)
        glow_blob(c, D0 + 170, FL - DH - 180, 140, CYAN, 0.12 * a)
    if toy > 0.01:
        tx_, ty_ = D1 - 60, FL - DH - 40
        c.drawCircle(tx_, ty_, 34, skia.Paint(AntiAlias=True, Color=col(ORANGE, 0.85 * toy * a)))
        stroke(c, circle(tx_, ty_, 34), WHITE, 4, toy * a, glow=0.5)
    c.restore()
    if strap > 0:
        stroke(c, line((WALL, FL - DH - 20), (D0 + 40, FL - DH + 20)), GREEN, 10, strap * a, glow=1.0)
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(WALL - 4, FL - DH - 44, WALL + 20, FL - DH + 4)); fill(c, b, GREEN, strap * a)
    r = math.radians(ang)
    def to_screen(p):
        dx, dy = p[0] - PIV[0], p[1] - PIV[1]
        return (PIV[0] + dx * math.cos(r) - dy * math.sin(r), PIV[1] + dx * math.sin(r) + dy * math.cos(r))
    return to_screen


def climber(c, t, to_s, step=1, fear=0.0, a=1.0):
    """Child standing on the open drawer `step` (0 top .. 2 bottom), hands on the top edge."""
    y0 = FL - DH + 20 + 196 * step
    foot = to_s((D1 + 100, y0 + 4))
    hip = (foot[0] + 20, foot[1] - 44 * KS)
    hands = (to_s((D1 - 20, FL - DH + 4)), to_s((D1 - 40, FL - DH + 8)))
    kid(c, hip, KS, t, a, f=-1, lean=-10, hands=hands, feet=(foot, (foot[0] + 20, foot[1])), fear=fear)


def com(c, p, color, a=1.0, r=24):
    c.drawCircle(p[0], p[1], r, skia.Paint(AntiAlias=True, Color=col(color, a)))
    stroke(c, circle(p[0], p[1], r + 10), color, 4, a, glow=1.0)
    stroke(c, line(p, (p[0], FL)), color, 5, a, glow=0.8, dash=(18, 12))


def base_line(c, color, a=1.0):
    stroke(c, line((D0, FL + 14), (D1, FL + 14)), color, 12, a, glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your son climbs the drawers to reach a toy on top
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.0, 600, 1020, t=t); room(c)
        op = (smooth(seg(u, 0.0, 0.2 * d)), smooth(seg(u, 0.1 * d, 0.3 * d)), smooth(seg(u, 0.2 * d, 0.4 * d)))
        to_s = dresser(c, t, opened=op)
        if k < 0.5: kid(c, (lerp(980, 830, k * 2), FL - 44 * KS), KS, t, f=-1, gaze=0.8)
        else: climber(c, t, to_s, step=2 if k < 0.8 else 1)
    elif i == 1:                                 # and the whole dresser leaned forward
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, 600, 1020, t=t, shake=0.3 * k); room(c)
        to_s = dresser(c, t, ang=12 * k, opened=(1, 1, 1))
        climber(c, t, to_s, step=1, fear=k)
    elif i == 2:                                 # and fell on him, TV and all
        k = ein(seg(u, 0.05 * d, 0.45 * d))
        cam(c, 0.95, 640, 1020, t=t, shake=1.4 * seg(u, 0.45 * d, 0.5 * d) * (1 - seg(u, 0.5 * d, 0.75 * d))); room(c)
        dresser(c, t, ang=lerp(12, 74, k), opened=(1, 1, 1), toy=1 - k)
        glow_blob(c, 900, FL - 120, 320, RED, 0.6 * seg(u, 0.42 * d, 0.5 * d) * (1 - seg(u, 0.6 * d, d)))
    elif i == 3:                                 # anything standing stays put while its centre of mass is over its base
        cam(c, 1.0, 560, 1020, t=t); room(c)
        dresser(c, t)
        base_line(c, GREEN, seg(u, 0.1 * d, 0.3 * d))
        com(c, ((D0 + D1) / 2 - 10, FL - DH * 0.55), GREEN, seg(u, 0.3 * d, 0.5 * d))
        check(c, D1 + 160, FL - DH, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 4:                                 # his weight on the open drawer drags the centre of mass forward
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, 600, 1020, t=t); room(c)
        to_s = dresser(c, t, opened=(1, 1, 1))
        climber(c, t, to_s, step=1, a=k)
        base_line(c, YEL)
        com(c, (lerp((D0 + D1) / 2 - 10, D1 - 20, k), FL - DH * 0.58), lerp_col(GREEN, YEL, k))
        arrow(c, (D0 + D1) / 2, FL - DH * 0.58 - 80, (D0 + D1) / 2 + 160 * k, FL - DH * 0.58 - 80, YEL, 8, k, head=22)
    elif i == 5:                                 # once it passes the edge of the base, it falls in a second
        k = smooth(seg(u, 0.1 * d, 0.5 * d)); f = ein(seg(u, 0.5 * d, 0.9 * d))
        cam(c, 1.0, 600, 1020, t=t); room(c)
        to_s = dresser(c, t, ang=lerp(0, 4, k) + 60 * f, opened=(1, 1, 1), a=0.9)
        base_line(c, RED)
        p = to_s((lerp(D1 - 20, D1 + 30, k), FL - DH * 0.58))
        com(c, p, RED)
        ring(c, 920, 700, 80, f, None, RED)
    elif i == 6:                                 # one: strap the dresser and the TV to the wall
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); tug = max(0.0, math.sin(seg(u, 0.5 * d, 0.9 * d) * math.pi))
        cam(c, 1.0, 600, 1020, t=t); room(c)
        to_s = dresser(c, t, ang=1.2 * tug, opened=(1, 1, 1), strap=k)
        if tug > 0: climber(c, t, to_s, step=1, a=0.5)
        check(c, D1 + 160, FL - DH, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: heavy things at the bottom, not on top
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, 600, 1020, t=t); room(c)
        dresser(c, t, tv=False, toy=0.0, heavy_low=k)
        com(c, ((D0 + D1) / 2 - 10, lerp(FL - DH * 0.62, FL - DH * 0.32, k)), GREEN, 0.8)
        check(c, D1 + 160, FL - DH, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: no toys or sweets on top of the dresser
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        cam(c, 1.0, 600, 1020, t=t); room(c)
        dresser(c, t, toy=1 - k)
        xmark(c, D1 - 60, FL - DH - 160, 40, seg(u, 0.05 * d, 0.2 * d) * (1 - k))
        check(c, D1 + 160, FL - DH, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and teach your son: drawers are not a ladder
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.0, 600, 1020, t=t); room(c)
        dresser(c, t, opened=(0, 0, 0))
        kid(c, (880, FL - 44 * KS), KS, t, f=-1, gaze=0.2)
        man(c, 1020, t, facing=-1, gaze=-0.3, hands=(None, point(hip(1020), PS, -1, 0, 50, -170)))
        xmark(c, D1 + 120, FL - DH + 300, 45, seg(u, 0.4 * d, 0.6 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ابنك طلع على الدرج يجيب لعبة", -1.0, px=86)
    elif i == 1: C("والدولاب كله مال لقدام", 0.0, color=RED, px=96)
    elif i == 2: C("ووقع عليه… هو والتلفزيون", 0.0, color=RED, px=92)
    elif i == 3: C("مركز التقل فوق القاعدة… ثابت", 0.0, color=YEL, px=86)
    elif i == 4: C("وزنه على الدرج بيشد مركز التقل لقدام", 0.0, color=YEL, px=76)
    elif i == 5: C("يعدّي حرف القاعدة… يقع في ثانية", 0.0, color=RED, px=82)
    elif i == 6: step(c, u, 1); C("اربطه في الحيطة", 0.3, color=GREEN, px=104)
    elif i == 7: step(c, u, 2); C("الحاجات التقيلة تحت", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("ما تحطش لعب فوق الدولاب", 0.3, color=GREEN, px=92)
    elif i == 9: C("الدرج مش سلم", 0.0, color=CYAN, px=110)


def lerp_col(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.45), "boom", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s61", cfg=cfg)
