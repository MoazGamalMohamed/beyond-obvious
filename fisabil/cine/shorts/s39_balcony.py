# -*- coding: utf-8 -*-
"""Physics of Danger daily short J39: a child climbs a chair next to the balcony rail. A small child's head is heavy
for the body, so the centre of mass sits high; once it passes over the rail the child tips over. A chair next to
the rail makes the rail short for the child.
    python fisabil/cine/shorts/s39_balcony.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from rig import ik, _rot, _limb, FAR, BGC

SCRIPT = os.path.join(HERE, "films", "shorts", "S39_balcony_rail.md")
PRE = "FS-P039"; SECTION = {3, 6, 10}
FLB, RX, RT = 1450, 760, 1160                              # balcony floor, rail line, rail top (rail ~1 m = 290 px)
WX = 130                                                   # house wall
CHX, SY = 650, 1320                                        # chair centre, seat height (~45 cm)
KS = 1.3                                                   # the child


def kid(c, hip, s=KS, t=0.0, a=1.0, lean=0.0, f=1, hands=(None, None), feet=(None, None), fear=0.0, gaze=None,
        tilt=0.0, glow_head=0.0):
    """A toddler: big head, short bell body, short limbs. Same faceless look as rig.figure. Returns head and the
    centre of mass (high, because the head is heavy)."""
    hx, hy = hip; ang = math.radians(lean * (f if f else 1))
    P = lambda lx, ly: (hx + _rot(lx, ly, ang)[0], hy + _rot(lx, ly, ang)[1])
    for k in (0, 1):
        off = (-9 * s if k == 0 else 9 * s) * (0.4 if f else 1.0)
        top = (hx + off, hy - 3 * s)
        tgt = feet[k] if feet[k] is not None else (hx + off, hy + 44 * s)
        kn, ft = ik(top[0], top[1], tgt[0], tgt[1], 23 * s, 23 * s, -(f if f else 1))
        _limb(c, top, kn, ft, 10 * s, FAR if (k == 0 and f) else WHITE, a, outline=bool(f))
    sh = (4 * s * (f if f else 1), -54 * s)
    def arm(k, color):
        sx, sy = P(sh[0] + (0 if f else (-18 * s if k == 0 else 18 * s)), sh[1])
        tgt = hands[k] if hands[k] is not None else (sx + (f * 10 * s if f else (-16 * s if k == 0 else 16 * s)), sy + 48 * s)
        el, hd = ik(sx, sy, tgt[0], tgt[1], 26 * s, 26 * s, (f if f else (-1 if k == 0 else 1)))
        _limb(c, (sx, sy), el, hd, 10 * s, color, a)
        c.drawCircle(hd[0], hd[1], 7 * s, skia.Paint(AntiAlias=True, Color=col(color, a)))
    if f: arm(0, FAR)
    c.save(); c.translate(hx, hy); c.rotate(math.degrees(ang))
    b = skia.Path(); ty = -64 * s
    b.moveTo(-20 * s, ty + 6 * s); b.cubicTo(-24 * s, ty - 12 * s, 24 * s, ty - 12 * s, 20 * s, ty + 6 * s)
    b.cubicTo(28 * s, ty + 32 * s, 38 * s, -12 * s, 34 * s, -4 * s); b.quadTo(0, 10 * s, -34 * s, -4 * s)
    b.cubicTo(-38 * s, -12 * s, -28 * s, ty + 32 * s, -20 * s, ty + 6 * s); b.close()
    glow_blob(c, 0, -40 * s, 140 * s, WHITE, 0.12 * a)
    fill(c, b, WHITE, a)
    c.save(); c.translate(0, -64 * s - 40 * s); c.rotate(tilt * (f if f else 1))
    if glow_head > 0: glow_blob(c, 0, 0, 110 * s, YEL, 0.55 * glow_head * a)
    c.drawCircle(0, 0, 44 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    if glow_head > 0: stroke(c, circle(0, 0, 50 * s), YEL, 6, a * glow_head, glow=1.0)
    er = (5.0 + 2.0 * fear) * s; bl = 1.0 if ((t * 0.9) % 3.1) > 0.1 else 0.12
    for off in (-13 * s, 13 * s):
        g = f if gaze is None else gaze
        ex = off * (1 - 0.45 * abs(g)) + g * 14 * s; ey = 4 * s + (8 * s if (gaze is not None and abs(gaze) < 0.2 and f) else 0)
        c.drawOval(skia.Rect.MakeLTRB(ex - er, ey - er * bl, ex + er, ey + er * bl), skia.Paint(AntiAlias=True, Color=skia.Color(24, 26, 32, int(255 * a))))
    c.restore(); c.restore()
    if f: arm(1, WHITE)
    else: arm(0, WHITE); arm(1, WHITE)
    return {"head": P(0, -104 * s), "com": P(0, -46 * s), "sh": P(*sh)}


def com_mark(c, p, color=YEL, a=1.0):
    stroke(c, circle(p[0], p[1], 24), color, 6, a, glow=1.0)
    c.drawCircle(p[0], p[1], 9, skia.Paint(AntiAlias=True, Color=col(color, a)))


def chair(c, x=CHX, y=FLB, a=1.0, seat=SY, color=ORANGE):
    """Side view, back on the side away from the rail."""
    p = skia.Path(); p.moveTo(x - 50, seat); p.lineTo(x + 50, seat)
    p.moveTo(x - 45, seat); p.lineTo(x - 45, y); p.moveTo(x + 45, seat); p.lineTo(x + 45, y)
    p.moveTo(x - 50, seat); p.lineTo(x - 50, seat - 120)
    stroke(c, p, color, 8, a, glow=0.6)

def table(c, x, y=FLB, a=1.0):
    p = skia.Path(); p.moveTo(x - 70, y - 160); p.lineTo(x + 70, y - 160)
    p.moveTo(x - 55, y - 160); p.lineTo(x - 55, y); p.moveTo(x + 55, y - 160); p.lineTo(x + 55, y)
    stroke(c, p, ORANGE, 8, a, glow=0.6)

def plant(c, x, y=FLB, a=1.0, t=0.0):
    p = skia.Path(); p.moveTo(x - 45, y - 110); p.lineTo(x + 45, y - 110); p.lineTo(x + 32, y); p.lineTo(x - 32, y); p.close()
    stroke(c, p, ORANGE, 7, a, glow=0.5)
    for j in range(5):
        an = math.radians(-70 + 35 * j) + 0.05 * math.sin(t * 1.5 + j)
        stroke(c, line((x, y - 110), (x + 90 * math.sin(an), y - 110 - 90 * math.cos(an))), GREEN, 6, a, glow=0.6)

def balcony(c, t, a=1.0, floors=4):
    """Side view: house wall on the left, balcony slab, rail at the edge, the drop to the street below."""
    dark(c)
    glow_blob(c, 700, 2200, 900, CYAN, 0.05 * a)
    for j in range(1, floors + 1):                         # lower floors and the street
        y = FLB + 330 * j
        if j < floors:
            stroke(c, line((WX, y), (RX + 20, y)), DIM, 5, 0.45 * a)
            stroke(c, line((RX, y), (RX, y - 290)), DIM, 5, 0.35 * a)
            stroke(c, line((RX - 14, y - 290), (RX + 14, y - 290)), DIM, 5, 0.35 * a)
    street = FLB + 330 * floors
    stroke(c, line((-400, street), (W + 400, street)), WHITE, 6, 0.7 * a, glow=0.4)
    for j in range(3):                                      # cars passing far below
        x = ((t * 260 + 520 * j) % 1700) - 300
        car = skia.Path(); car.addRoundRect(skia.Rect.MakeLTRB(x - 70, street - 50, x + 70, street - 8), 14, 14)
        stroke(c, car, WHITE, 5, 0.6 * a, glow=0.5)
        glow_blob(c, x + 70, street - 30, 40, YEL, 0.45 * a)
    stroke(c, line((WX, -600), (WX, street)), WHITE, 7, 0.8 * a, glow=0.4)  # house wall
    door = skia.Path(); door.moveTo(WX, FLB); door.lineTo(WX, FLB - 640); door.lineTo(WX + 18, FLB - 640); door.lineTo(WX + 18, FLB)
    stroke(c, door, CYAN, 5, 0.7 * a, glow=0.5)
    slab = skia.Path(); slab.addRect(skia.Rect.MakeLTRB(WX, FLB, RX + 22, FLB + 34))
    fill(c, slab, (30, 30, 38), a); stroke(c, slab, WHITE, 6, a, glow=0.5)
    rail(c, a)

def rail(c, a=1.0, color=WHITE):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(RX - 7, RT, RX + 7, FLB), 6, 6)
    fill(c, p, (40, 40, 50), a); stroke(c, p, color, 6, a, glow=0.6)
    stroke(c, line((RX - 24, RT), (RX + 24, RT)), color, 10, a, glow=0.8)

def climber(c, t, k_lean, a=1.0, fear=0.0):
    """The child on the chair, pulling up onto the rail and leaning over it (k_lean 0..1)."""
    k = smooth(k_lean)
    hip = (lerp(CHX + 5, RX - 12, k), lerp(SY - 57, RT + 4, k))
    ln = lerp(0, 72, smooth(seg(k_lean, 0.3, 1.0)))
    feet = ((CHX - 4, SY), (CHX + 14, SY)) if k < 0.35 else (None, None)
    hands = ((RX + 6, RT - 4), (RX + 16, RT - 2))
    return kid(c, hip, KS, t, a, lean=ln, hands=hands, feet=feet, fear=fear, gaze=0.0 if ln > 20 else None)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your child climbs a chair next to the balcony rail
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, lerp(1.05, 1.25, k), 480, 1250, t=t); balcony(c, t); chair(c)
        if k < 0.55:
            kk = k / 0.55; x = lerp(320, CHX - 70, kk)
            kid(c, (x, FLB - 57), KS, t, feet=feetw(x, t * 1.4, 1.0, y=FLB, s=0.6))
        else:
            kk = smooth((k - 0.55) / 0.45)
            hip = (lerp(CHX - 70, CHX + 5, kk), lerp(FLB - 57, SY - 57, kk) - 40 * math.sin(math.pi * kk))
            kid(c, hip, KS, t, feet=((lerp(CHX - 70, CHX - 4, kk), lerp(FLB, SY, kk)), (lerp(CHX - 40, CHX + 14, kk), lerp(FLB, SY, smooth(kk * 1.4)))),
                hands=((CHX - 30, SY - 6), None) if kk < 0.7 else ((RX + 6, RT - 4), (RX + 16, RT - 2)))
    elif i == 1:                                 # he looks down to see the street
        k = smooth(seg(u, 0.25 * d, 0.95 * d))
        cam(c, lerp(1.35, 0.72, k), lerp(640, 600, k), lerp(1230, 1780, k), t=t); balcony(c, t); chair(c)
        kid(c, (CHX + 5, SY - 57), KS, t, lean=lerp(0, 18, seg(u, 0.0, 0.4 * d)), hands=((RX + 6, RT - 4), (RX + 16, RT - 2)),
            feet=((CHX - 4, SY), (CHX + 14, SY)), gaze=0.0, tilt=25)
        stroke(c, line((RX + 40, RT - 40), (RX + 120, FLB + 330 * 4 - 60)), YEL, 4, 0.7 * seg(u, 0.2 * d, 0.4 * d), glow=0.6, dash=(18, 14))
    elif i == 2:                                 # and his weight moves... outward
        k = seg(u, 0.05 * d, 0.85 * d)
        cam(c, 1.6, 700, 1230, t=t, shake=5 * seg(k, 0.8, 1.0)); balcony(c, t); chair(c)
        stroke(c, line((RX, RT - 300), (RX, FLB)), WHITE, 3, 0.35, glow=0.0, dash=(14, 12))
        g = climber(c, t, k, fear=seg(k, 0.5, 1.0))
        out = g["com"][0] > RX
        com_mark(c, g["com"], RED if out else YEL)
        if out: glow_blob(c, g["com"][0], g["com"][1], 120, RED, 0.45)
    elif i == 3:                                 # a child's head is heavy for the body
        k = smooth(seg(u, 0.0, 0.5 * d)); h = seg(u, 0.35 * d, 0.6 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c); floor(c, FL)
        s = 2.0; ah = (330, FL - LEG * s)
        figure(c, ah, s, t, 1.0, facing=1, gaze=0.4)
        ks = 2.4; kh = (760, FL - 44 * ks)
        kid(c, kh, ks, t, gaze=-0.4, glow_head=h)
        for x, top, hb, hd in ((140, ah[1] - (118 + 20 + 0.72 * 46 + 46) * s, None, 92 * s), (970, kh[1] - 148 * ks, None, 88 * ks)):
            base = FL
            stroke(c, line((x, base), (x, lerp(base, top, k))), DIM, 6, 1.0)
            for yy in (base, top): stroke(c, line((x - 18, yy), (x + 18, yy)), DIM, 6, k)
            stroke(c, line((x, top), (x, top + hd)), YEL, 12, h, glow=1.0)
    elif i == 4:                                 # so the weight sits high; leaning over the rail, he tips at once
        k = seg(u, 0.05 * d, 0.8 * d)
        cam(c, 1.7, 740, 1210, t=t, shake=6 * seg(k, 0.85, 1.0)); balcony(c, t); chair(c)
        g = climber(c, t, lerp(0.35, 1.0, k), fear=seg(k, 0.4, 1.0))
        p = g["com"]; out = p[0] > RX
        com_mark(c, p, RED if out else YEL)
        stroke(c, line(p, (p[0], FLB + 200)), RED if out else YEL, 4, 0.8, glow=0.6, dash=(16, 12))
        glow_blob(c, RX, RT, 50, WHITE, 0.5)
        if out:
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(RX - 150, RT - 150, RX + 150, RT + 150), -110, 140)
            stroke(c, arc, RED, 8, seg(k, 0.6, 0.8), glow=1.0)
            glow_blob(c, p[0], p[1], 130, RED, 0.4)
    elif i == 5:                                 # a chair next to the rail makes the rail short for him
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1160, t=t); dark(c)
        for side, x0 in ((0, 70), (1, 590)):
            fl = 1450; rx = x0 + 380; rt = fl - 290
            stroke(c, line((x0, fl), (x0 + 440, fl)), WHITE, 6, 1.0, glow=0.4)
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(rx - 7, rt, rx + 7, fl), 6, 6); stroke(c, p, WHITE, 6, 1.0, glow=0.6)
            stroke(c, line((rx - 24, rt), (rx + 24, rt)), WHITE, 10, 1.0, glow=0.8)
            if side == 0:
                feet_y = fl
            else:
                cx_ = lerp(x0 - 200, x0 + 250, k)
                chair(c, cx_, fl, seat=fl - 130)
                feet_y = lerp(fl, fl - 130, seg(u, 0.45 * d, 0.6 * d))
            kx = x0 + 250
            kid(c, (kx, feet_y - 57), KS, t, gaze=0.6)
            good = side == 0 or feet_y > fl - 60
            stroke(c, line((x0 + 20, rt), (rx + 40, rt)), GREEN if good else RED, 4, 0.8, glow=0.6, dash=(16, 12))
            bx = x0 + 150
            stroke(c, line((bx, feet_y), (bx, rt)), GREEN if good else RED, 10, 1.0, glow=1.0)
            for yy in (feet_y, rt): stroke(c, line((bx - 18, yy), (bx + 18, yy)), GREEN if good else RED, 8, 1.0)
        xmark(c, 830, 1660, 45, seg(u, 0.65 * d, 0.85 * d), 1.0, w=10)
        check(c, 310, 1660, 45, seg(u, 0.65 * d, 0.85 * d))
    elif i == 6:                                 # one: no chairs, tables or plant pots next to the rail
        k = smooth(seg(u, 0.15 * d, 0.7 * d))
        cam(c, 1.15, 470, 1240, t=t); balcony(c, t)
        chair(c, lerp(CHX, 260, k)); table(c, lerp(560, 400, k)); plant(c, lerp(700, 530, k), t=t)
        kid(c, (690, FLB - 57), KS, t, seg(k, 0.8, 1.0), gaze=0.6)
        if k > 0.9: glow_blob(c, RX - 80, FLB - 120, 200, GREEN, 0.3)
        check(c, RX - 90, 1000, 45, seg(u, 0.75 * d, 0.9 * d))
    elif i == 7:                                 # two: a lock high on the balcony door, out of his reach
        k = smooth(seg(u, 0.2 * d, 0.5 * d))
        cam(c, 1.0, CX, 1130, t=t); dark(c); floor(c, FL)
        stroke(c, line((-200, FL - 900), (W + 200, FL - 900)), DIM, 4, 0.4)
        dr = skia.Path(); dr.addRoundRect(skia.Rect.MakeLTRB(380, FL - 700, 720, FL), 10, 10)
        fill(c, dr, (22, 30, 40), 1.0); stroke(c, dr, CYAN, 7, 1.0, glow=0.6)
        stroke(c, line((690, FL - 360), (650, FL - 360)), WHITE, 10, 1.0)
        ly = FL - 650
        stroke(c, line((660, ly), (700, ly)), WHITE, 8, 1.0)
        stroke(c, line((lerp(740, 700, k), ly), (lerp(800, 760, k), ly)), GREEN, 12, 1.0, glow=1.0)
        if k > 0.95: glow_blob(c, 720, ly, 80, GREEN, 0.5)
        reach = 0.5 + 0.5 * math.sin(t * 4)
        hx = 620; hip = (hx, FL - 57)
        g = kid(c, hip, KS, t, f=1, hands=(None, (hx + 30, FL - 57 - 120 - 10 * reach)), gaze=0.3, tilt=-25)
        hand_y = FL - 57 - 130
        stroke(c, line((870, hand_y), (870, ly)), YEL, 8, seg(u, 0.5 * d, 0.7 * d), glow=0.8)
        for yy in (hand_y, ly): stroke(c, line((852, yy), (888, yy)), YEL, 7, seg(u, 0.5 * d, 0.7 * d))
        check(c, 860, ly - 110, 42, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: wide gaps in the rail, close them with a net
        k = smooth(seg(u, 0.35 * d, 0.75 * d))
        cam(c, 1.0, CX, 1180, t=t); dark(c)
        fl, rt = 1500, 1120
        stroke(c, line((-200, fl), (W + 200, fl)), WHITE, 6, 1.0, glow=0.4)
        kid(c, (530, fl - 30 - 57), KS, t, f=0, hands=(None, (650, 1330 - 30 * math.sin(t * 3))), gaze=0.2)
        xs = [110 + 215 * j for j in range(5)]
        for x in xs:
            stroke(c, line((x, rt), (x, fl)), WHITE, 9, 1.0, glow=0.6)
        stroke(c, line((80, rt), (1000, rt)), WHITE, 12, 1.0, glow=0.8)
        for j in range(4):
            gp = skia.Path(); gp.addRect(skia.Rect.MakeLTRB(xs[j] + 12, rt + 12, xs[j + 1] - 12, fl - 6))
            stroke(c, gp, RED, 4, 0.7 * (1 - k) * seg(u, 0.05 * d, 0.25 * d), glow=0.6, dash=(14, 10))
        if k > 0:
            for m in range(int(23 * k) + 1):
                x = 110 + 40 * m; stroke(c, line((x, rt), (x, fl)), GREEN, 3, 0.75, glow=0.5)
            for m in range(10):
                y = rt + 38 * m; stroke(c, line((110, y), (lerp(110, 970, k), y)), GREEN, 3, 0.75, glow=0.5)
        check(c, 860, 960, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 9:                                 # and a child on the balcony... always in front of your eyes
        cam(c, 1.15, 450, 1230, t=t); balcony(c, t)
        hip = (300, FLB - LEG * 1.5)
        figure(c, hip, 1.5, t, 1.0, facing=1, gaze=0.6, hands=(None, None))
        g = kid(c, (560 + 20 * math.sin(t * 0.8), FLB - 57), KS, t, f=-1, gaze=-0.5)
        eye = point(hip, 1.5, 1, 0, 30, -190)
        stroke(c, line(eye, (g["head"][0] - 30, g["head"][1])), GREEN, 4, 0.9 * seg(u, 0.1 * d, 0.3 * d), glow=0.8, dash=(16, 10))
        glow_blob(c, g["head"][0], g["head"][1], 120, GREEN, 0.3 * seg(u, 0.3 * d, 0.5 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ابنك طلع على كرسي جنب سور البلكونة", -1.0, px=74)
    elif i == 1: C("وبص لتحت عشان يشوف الشارع", 0.0, color=RED, px=86)
    elif i == 2: C("ووزنه اتنقل… لبرّه", 0.0, color=RED, px=104)
    elif i == 3: C("راس الطفل تقيلة بالنسبة لجسمه", 0.0, color=YEL, px=82)
    elif i == 4: C("لو مال فوق السور… بيقلب على طول", 0.0, color=RED, px=78)
    elif i == 5: C("الكرسي بيخلي السور قصير", 0.0, color=YEL, px=92)
    elif i == 6: step(c, u, 1); C("ما تحطش حاجة جنب السور", 0.3, color=GREEN, px=90)
    elif i == 7: step(c, u, 2); C("قفل عالي… بعيد عن إيده", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("اقفل الفتحات بشبكة", 0.3, color=GREEN, px=100)
    elif i == 9: C("دايما قدام عينك", 0.0, color=GREEN, px=104)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.7), "whoosh", 0.08), (when(7, 0.45), "click", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s39", cfg=cfg)
