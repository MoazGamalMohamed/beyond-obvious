# -*- coding: utf-8 -*-
"""Physics of Danger daily short J70: riding on top of an open truck load. The riders keep the truck's speed and
direction (Newton's first law); when the truck turns it changes direction and they don't, nothing holds them, so they
carry straight on and are thrown off.
Rules: never ride on an open load; ride in the cab with the belt on; if there's no seat, wait for the next ride; no
children in the open truck bed.
    python fisabil/cine/shorts/s70_truckload.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S70_truck_load.md")
PRE = "FS-P070"; SECTION = {3, 6, 10}
SACK = (190, 160, 110)
O = (540, 1480); RR = 400                                   # roundabout centre and radius (top views)
RIDERS = [(-150, -40), (-90, 40), (-30, -40)]               # rider spots on the bed (truck local, nose +x)


def road_side(c, t, a=1.0, speed=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-3000, -2000, 5000, FL)); fill(c, sk, (20, 22, 32), a)
    rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(-3000, FL, 5000, FL + 800)); fill(c, rd, (30, 28, 28), a)
    stroke(c, line((-3000, FL), (5000, FL)), DIM, 6, a, glow=0.3)
    off = (t * 600 * speed) % 240
    for k in range(-14, 22): stroke(c, line((k * 240 - off, FL + 60), (k * 240 + 120 - off, FL + 60)), DIM, 5, 0.5 * a, glow=0)


def truck_side(c, x, t, a=1.0, riders=3, kids=False):
    """Open truck seen from the side, nose to the right, sacks on the bed, riders sitting on top."""
    bed = skia.Path(); bed.addRect(skia.Rect.MakeLTRB(x - 330, FL - 190, x + 150, FL - 110)); fill(c, bed, (26, 27, 36), a); stroke(c, bed, WHITE, 7, a)
    cab = skia.Path(); cab.moveTo(x + 160, FL - 110); cab.lineTo(x + 160, FL - 330); cab.lineTo(x + 280, FL - 330); cab.lineTo(x + 350, FL - 220)
    cab.lineTo(x + 350, FL - 110); cab.close(); fill(c, cab, (26, 27, 36), a); stroke(c, cab, WHITE, 7, a)
    win = skia.Path(); win.moveTo(x + 190, FL - 300); win.lineTo(x + 270, FL - 300); win.lineTo(x + 320, FL - 230); win.lineTo(x + 190, FL - 230); win.close()
    stroke(c, win, CYAN, 5, a, glow=0.4)
    glow_blob(c, x + 350, FL - 150, 90, YEL, 0.4 * a)
    for wx in (x - 230, x + 250):
        ang = -t * 8
        stroke(c, circle(wx, FL - 56, 56), WHITE, 9, a); fill(c, circle(wx, FL - 56, 56), (20, 20, 26), a)
        stroke(c, line((wx, FL - 56), (wx + 40 * math.cos(ang), FL - 56 + 40 * math.sin(ang))), DIM, 5, a, glow=0)
    if not kids:
        for j in range(4):
            sk = skia.Path(); sk.addRoundRect(skia.Rect.MakeLTRB(x - 320 + 115 * j, FL - 290, x - 215 + 115 * j, FL - 190), 26, 26)
            fill(c, sk, SACK, 0.85 * a); stroke(c, sk, WHITE, 4, 0.6 * a, glow=0)
    s = 1.3 if not kids else 1.0
    base = FL - 290 if not kids else FL - 190
    for j in range(riders):
        hx = x - 260 + 150 * j; hp = (hx, base - 6)
        figure(c, hp, s, t, a, facing=1, lean=-4 + 3 * math.sin(t * 7 + j), knee=(1, 1), gaze=0.2, leg_len=30,
               feet=((hx + 70, base + 60), (hx + 80, base + 56)), hands=((hx - 40, base - 4), (hx + 40, base - 2)))


def truck_top(c, x, y, ang, s=1.0, a=1.0, riders=(True, True, True)):
    """Top view, nose along ang (degrees); riders as heads with shoulders on the bed."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    bed = skia.Path(); bed.addRect(skia.Rect.MakeLTRB(-220, -90, 60, 90)); fill(c, bed, (26, 27, 36), a); stroke(c, bed, WHITE, 6, a)
    for j in range(3):
        sk = skia.Path(); sk.addRoundRect(skia.Rect.MakeLTRB(-210 + 88 * j, -80, -132 + 88 * j, 80), 20, 20); fill(c, sk, SACK, 0.45 * a)
    cab = skia.Path(); cab.addRoundRect(skia.Rect.MakeLTRB(70, -90, 190, 90), 24, 24); fill(c, cab, (26, 27, 36), a); stroke(c, cab, WHITE, 6, a)
    stroke(c, line((150, -70), (150, 70)), CYAN, 5, a, glow=0.4)
    c.restore()
    for j, on in enumerate(riders):
        if on: rider_top(c, *to_world((x, y), ang, s, RIDERS[j]), a)


def to_world(p, ang, s, loc):
    r = math.radians(ang); lx, ly = loc[0] * s, loc[1] * s
    return (p[0] + lx * math.cos(r) - ly * math.sin(r), p[1] + lx * math.sin(r) + ly * math.cos(r))


def rider_top(c, x, y, a=1.0, hit=0.0):
    c.drawCircle(x, y, 34, skia.Paint(AntiAlias=True, Color=col(lerp_c(WHITE, RED, hit), a)))
    stroke(c, circle(x, y, 34), WHITE, 4, a, glow=0.4 + hit)


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def round_top(c, t, a=1.0):
    dark(c)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-400, -400, 1500, 2500)); fill(c, g, (30, 28, 28), a)
    isl = skia.Path(); isl.addCircle(*O, RR - 130); fill(c, isl, (30, 60, 40), a); stroke(c, isl, GREEN, 5, 0.6 * a, glow=0.3)
    stroke(c, circle(*O, RR + 140), DIM, 5, a, glow=0)


def on_arc(f):
    """Truck pose along the roundabout: f = 0 at the left, going clockwise over the top."""
    ph = math.pi * (1 + f)
    p = (O[0] + RR * math.cos(ph), O[1] + RR * math.sin(ph))
    ang = math.degrees(math.atan2(math.cos(ph), -math.sin(ph)))
    return p, ang, ph


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # riding on top of the load of an open truck
        k = smooth(seg(u, 0, d))
        cam(c, lerp(1.0, 1.2, k), 560, 1250, t=t); road_side(c, t)
        truck_side(c, 520, t)
    elif i == 1:                                 # the truck turned at the roundabout
        f = 0.55 * smooth(seg(u, 0.0, d))
        cam(c, 0.9, 540, 1350, t=t); round_top(c, t)
        p, ang, ph = on_arc(f)
        truck_top(c, *p, ang, s=0.9)
    elif i == 2:                                 # and two were thrown onto the asphalt
        fr = 0.55; p0, a0, ph0 = on_arc(fr); tau = u
        f = fr + 0.25 * smooth(seg(u, 0, d))
        cam(c, 0.9, 540, 1350, t=t, shake=0.5 * seg(u, 0.4 * d, 0.6 * d) * (1 - seg(u, 0.6 * d, d))); round_top(c, t)
        p, ang, ph = on_arc(f)
        truck_top(c, *p, ang, s=0.9, riders=(True, False, False))
        v = (-math.sin(ph0) * 900, math.cos(ph0) * 900)
        for j in (1, 2):
            r0 = to_world(p0, a0, 0.9, RIDERS[j]); sl = min(tau, 0.9)
            rp = (r0[0] + v[0] * sl - 0.5 * v[0] * sl * sl / 0.9, r0[1] + v[1] * sl - 0.5 * v[1] * sl * sl / 0.9)
            rider_top(c, *rp, hit=seg(u, 0.4 * d, 0.6 * d))
            glow_blob(c, *rp, 90, RED, 0.4 * seg(u, 0.4 * d, 0.7 * d))
    elif i == 3:                                 # your body keeps moving at the truck's speed and in its direction
        k = (u / d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(300, -200, 780, 2400)); fill(c, g, (30, 28, 28))
        y = lerp(1700, 900, k)
        truck_top(c, 540, y, -90, s=0.9)
        arrow(c, 860, y + 60, 860, y - 140, WHITE, 8, 1.0, head=26)
        r = to_world((540, y), -90, 0.9, RIDERS[1])
        arrow(c, r[0], r[1], r[0], r[1] - 200, YEL, 8, 1.0, head=26)
    elif i == 4:                                 # when the truck turns, it changes direction, and you don't
        f = 0.15 + 0.35 * smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 0.9, 540, 1350, t=t); round_top(c, t)
        p, ang, ph = on_arc(f)
        truck_top(c, *p, ang, s=0.9, riders=(False, True, False))
        hd = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        arrow(c, p[0], p[1], p[0] + 240 * hd[0], p[1] + 240 * hd[1], WHITE, 8, 1.0, head=26)
        p0, a0, ph0 = on_arc(0.15); r0 = to_world(p0, a0, 0.9, RIDERS[1])
        v0 = (-math.sin(ph0), math.cos(ph0))
        arrow(c, r0[0], r0[1], r0[0] + 300 * v0[0], r0[1] + 300 * v0[1], YEL, 8, seg(u, 0.2 * d, 0.4 * d), head=26)
    elif i == 5:                                 # nothing holds you, so you carry straight on, off the side
        fr = 0.3; p0, a0, ph0 = on_arc(fr)
        k = smooth(seg(u, 0.05 * d, 0.8 * d)); f = fr + 0.45 * k
        cam(c, 0.9, 540, 1350, t=t); round_top(c, t)
        p, ang, ph = on_arc(f)
        truck_top(c, *p, ang, s=0.9, riders=(True, False, True))
        r0 = to_world(p0, a0, 0.9, RIDERS[1]); v0 = (-math.sin(ph0), math.cos(ph0))
        L = RR * (f - fr) * math.pi
        for m in range(14):
            q0, q1 = m / 14 * 700, (m + 0.5) / 14 * 700
            stroke(c, line((r0[0] + q0 * v0[0], r0[1] + q0 * v0[1]), (r0[0] + q1 * v0[0], r0[1] + q1 * v0[1])), YEL, 5, 0.7, glow=0.6)
        rider_top(c, r0[0] + L * v0[0], r0[1] + L * v0[1], hit=seg(u, 0.6 * d, 0.8 * d))
    elif i == 6:                                 # one: never ride on top of any open load
        k = seg(u, 0.3 * d, 0.5 * d)
        cam(c, 1.1, 560, 1250, t=t); road_side(c, t, speed=0.0)
        truck_side(c, 520, t)
        xmark(c, 300, FL - 680, 50, k)
    elif i == 7:                                 # two: ride inside the cab and fasten the belt
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        cab = skia.Path(); cab.addRoundRect(skia.Rect.MakeLTRB(160, 760, 920, 1600), 40, 40); fill(c, cab, (26, 27, 36)); stroke(c, cab, WHITE, 8)
        ws = skia.Path(); ws.addRoundRect(skia.Rect.MakeLTRB(220, 820, 860, 1000), 20, 20); stroke(c, ws, CYAN, 6, 1.0, glow=0.5)
        for (hx, gaze) in ((360, 0.0), (720, 0.0)):
            figure(c, (hx, 1560), 2.0, t, 1.0, facing=0, gaze=gaze)
            bx0, by0 = hx + 80, 1160; bx1, by1 = hx - 60, 1460
            stroke(c, line((bx0, by0), (lerp(bx0, bx1, k), lerp(by0, by1, k))), YEL, 16, 1.0, glow=0.8)
        check(c, 540, 1680, 44, seg(u, 0.7 * d, 0.88 * d))
    elif i == 8:                                 # three: and if there's no room, wait for the next one
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, 560, 1250, t=t); road_side(c, t, speed=0.0)
        sw = skia.Path(); sw.addRect(skia.Rect.MakeLTRB(-400, FL - 30, 340, FL)); fill(c, sw, (50, 50, 60)); stroke(c, sw, WHITE, 5)
        truck_side(c, lerp(640, 1500, k), t, riders=0)
        man(c, 170, t, y=FL - 30, facing=1, gaze=0.5)
        check(c, 170, FL - 620, 44, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # and don't let children ride in the back of the truck
        k = seg(u, 0.35 * d, 0.55 * d)
        cam(c, 1.15, 560, 1260, t=t); road_side(c, t, speed=0.0)
        truck_side(c, 520, t, riders=0, kids=True)
        for j in range(2):
            from s39_balcony import kid, KS
            kid(c, (290 + 140 * j, FL - 190 - 44 * KS * 0.9), KS * 0.9, t, f=1, gaze=0.2)
        xmark(c, 360, FL - 560, 50, k)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("راكبين فوق حمولة عربية مكشوفة", -1.0, px=82)
    elif i == 1: C("العربية لفت في الدوران", 0.0, px=96)
    elif i == 2: C("واتنين اترموا على الأسفلت", 0.0, color=RED, px=90)
    elif i == 3: C("جسمك ماشي بسرعة العربية… وفي اتجاهها", 0.0, color=YEL, px=72)
    elif i == 4: C("العربية بتغير اتجاهها… وانت لأ", 0.0, color=YEL, px=80)
    elif i == 5: C("مفيش حاجة ماسكاك… فبتكمل لبره", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("ما تركبش فوق أي حمولة", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("جوه الكابينة… واربط الحزام", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("مفيش مكان؟ استنى اللي بعدها", 0.3, color=GREEN, px=84)
    elif i == 9: C("والعيال… ما يركبوش ورا في الصندوق", 0.0, color=CYAN, px=76)


def cfg():
    return cfg_default("drive", sfx=[(when(2, 0.45), "boom", 0.08), (when(5, 0.7), "drop", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s70", cfg=cfg)
