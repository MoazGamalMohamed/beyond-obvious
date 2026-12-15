# -*- coding: utf-8 -*-
"""Physics of Danger daily short J75: crossing the street looking at the phone with earphones in. A car at 60 km/h
covers about 17 m every second; eyes on the screen don't see what comes from the side, and earphones hide the engine,
so in just two seconds without looking a car closes more than 30 m.
Rules: phone away and earphones out before crossing; look left, right, then left again (traffic drives on the right);
cross at the crossing and catch the driver's eye; hold children's hands to the other kerb.
    python fisabil/cine/shorts/s75_phonecross.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from neon_j07 import car_top
from s49_drowsy import face
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S75_phone_crossing.md")
PRE = "FS-P075"; SECTION = {3, 6, 10}
PXM = 30                                                    # pixels per metre in the top views
RT, RB = 900, 1500                                          # road band (top view): far kerb y, near kerb y
LANE = 1350                                                 # near lane centre (cars going right)


def road_top(c, t, a=1.0, zebra=0.0):
    dark(c)
    sw = skia.Path(); sw.addRect(skia.Rect.MakeLTRB(-3000, -2000, 5000, 4000)); fill(c, sw, (44, 44, 54), a)
    rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(-3000, RT, 5000, RB)); fill(c, rd, (28, 27, 28), a)
    for y in (RT, RB): stroke(c, line((-3000, y), (5000, y)), WHITE, 6, a, glow=0.3)
    for k in range(-20, 40): stroke(c, line((k * 160, (RT + RB) / 2), (k * 160 + 90, (RT + RB) / 2)), DIM, 6, 0.7 * a, glow=0)
    if zebra > 0.01:
        for j in range(8):
            z = skia.Path(); z.addRect(skia.Rect.MakeLTRB(470, RT + 20 + 72 * j, 610, RT + 56 + 72 * j)); fill(c, z, WHITE, 0.75 * zebra * a)


def ped_top(c, x, y, ang, t, a=1.0, phone=True, look=0.0, cone=0.0, cone_w=20.0, L=700):
    """Pedestrian seen from above facing ang (deg); look turns the head (deg); cone = sight cone opacity."""
    if cone > 0.01:
        ha = math.radians(ang + look); w = math.radians(cone_w)
        p = skia.Path(); p.moveTo(x, y)
        p.lineTo(x + L * math.cos(ha - w), y + L * math.sin(ha - w)); p.lineTo(x + L * math.cos(ha + w), y + L * math.sin(ha + w)); p.close()
        fill(c, p, YEL, 0.14 * cone * a); stroke(c, p, YEL, 3, 0.5 * cone * a, glow=0.4)
    c.save(); c.translate(x, y); c.rotate(ang)
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(-26, -46, 26, 46)); fill(c, sh, (60, 60, 76), a); stroke(c, sh, WHITE, 4, a)
    if phone:
        ph = skia.Path(); ph.addRoundRect(skia.Rect.MakeLTRB(34, -14, 58, 14), 4, 4); fill(c, ph, CYAN, 0.5 * a); stroke(c, ph, WHITE, 3, a)
    c.restore()
    c.drawCircle(x, y, 26, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


def walker(c, x, t, phone=True, buds=True, walk=0.6, gaze=None):
    hp = hip(x); hand = point(hp, PS, 1, 0, 70, -150)
    man(c, x, t, facing=1, walk=walk, gaze=(-0.9 if phone else 0.4) if gaze is None else gaze, hands=(None, hand if phone else None))
    if phone:
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(hand[0] - 6, hand[1] - 40, hand[0] + 20, hand[1] + 6), 5, 5); fill(c, p, (16, 17, 22)); stroke(c, p, WHITE, 4)
        glow_blob(c, hand[0] + 6, hand[1] - 16, 50, CYAN, 0.4)
    if buds:
        hd = point(hp, PS, 1, 0, 0, -210)
        c.drawCircle(hd[0] - 6, hd[1] + 6, 10, skia.Paint(AntiAlias=True, Color=col(WHITE))); stroke(c, circle(hd[0] - 6, hd[1] + 6, 10), CYAN, 4, 1.0, glow=0.6)


def street_side(c, t, a=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, sk, (20, 20, 32), a)
    for j in range(6):
        bx = -300 + 320 * j; top = FL - 800 - 150 * ((j * 37) % 5) / 5
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(bx, top, bx + 250, FL)); fill(c, b, (26, 26, 40), a); stroke(c, b, DIM, 3, 0.4 * a, glow=0)
    floor(c, FL, a)


def span(c, x0, x1, y, label, color=YEL, a=1.0, px=56):
    if a <= 0.01: return
    stroke(c, line((x0, y), (x1, y)), color, 7, a, glow=0.8)
    for xx in (x0, x1): stroke(c, line((xx, y - 24), (xx, y + 24)), color, 7, a, glow=0.8)
    if label: text(c, label, (x0 + x1) / 2, y - 46, px, color, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # crossing the street with your eyes on the phone
        x = lerp(200, 560, u / d)
        cam(c, lerp(1.2, 1.4, smooth(u / d)), x + 60, 1250, t=t); street_side(c, t)
        walker(c, x, t)
    elif i == 1:                                 # and the earphones in your ears
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        face(c, 540, 1150, 220, t)
        for sg in (-1, 1):
            c.drawCircle(540 + sg * 230, 1180, 46, skia.Paint(AntiAlias=True, Color=col(WHITE))); stroke(c, circle(540 + sg * 230, 1180, 46), CYAN, 6, 1.0, glow=0.8)
        for j in range(5):
            ph = (t * 0.8 + j / 5) % 1.0; sg = 1 if j % 2 else -1
            nx, ny = 540 + sg * (300 + 120 * ph), 1150 - 200 * ph
            c.drawCircle(nx, ny, 14, skia.Paint(AntiAlias=True, Color=col(VIO, 1 - ph))); stroke(c, line((nx + 12, ny), (nx + 12, ny - 50)), VIO, 4, 1 - ph, glow=0.5)
    elif i == 2:                                 # and you didn't see the car, or hear it
        k = u / d
        cam(c, 0.9, 560, 1250, t=t); road_top(c, t)
        py = lerp(RB + 100, LANE + 20, smooth(seg(u, 0, 0.7 * d)))
        cx_ = lerp(-500, 420, min(1.0, k / 0.75))
        car_top(c, cx_, LANE, 0, s=0.7)
        ped_top(c, 560, py, -90, t, cone=0.9, cone_w=14, L=90)
        glow_blob(c, 560, LANE, 300, RED, 0.5 * seg(u, 0.7 * d, 0.85 * d))
    elif i == 3:                                 # a car at 60 km/h covers about 17 metres every second
        k = (u / d)
        cam(c, 1.0, CX, 1150, t=t); road_top(c, t)
        sec = min(1.0, seg(u, 0.1 * d, 0.6 * d))
        x0 = 140; x = x0 + 17 * PXM * sec
        car_top(c, x, LANE, 0, s=0.5)
        span(c, x0, x0 + 17 * PXM, RB + 90, "١٧ متر", a=seg(u, 0.55 * d, 0.7 * d))
        ring(c, 860, 700, 80, sec, "ثانية", YEL, px=40)
    elif i == 4:                                 # looking at the phone, your eyes don't see what's beside you
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); road_top(c, t)
        ped_top(c, 600, RB + 60, -90, t, cone=1.0, cone_w=lerp(75, 14, k), L=lerp(700, 90, k))
        car_top(c, lerp(-200, 200, u / d), LANE, 0, s=0.5)
        glow_blob(c, lerp(-200, 200, u / d), LANE, 160, RED, 0.3 * k)
    elif i == 5:                                 # two seconds without looking, the car closes more than 30 metres
        sec = min(2.0, 2.0 * seg(u, 0.05 * d, 0.75 * d))
        cam(c, 0.62, 620, 1150, t=t); road_top(c, t)
        x0 = -300; x = x0 + 17 * PXM * sec
        car_top(c, x, LANE, 0, s=0.5)
        ped_top(c, 1000, RB + 60, -90, t, cone=0.9, cone_w=14, L=90)
        span(c, x0, x0 + 34 * PXM, RB + 160, "أكتر من ٣٠ متر", a=seg(u, 0.7 * d, 0.85 * d), px=80)
        ring(c, 620, 520, 110, sec / 2, "ثانيتين", RED, px=50)
    elif i == 6:                                 # one: phone away and earphones out before you cross
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.4, 560, 1200, t=t); street_side(c, t)
        walker(c, 480, t, phone=k < 0.5, buds=k < 0.8, walk=0.0, gaze=lerp(-0.9, 0.4, k))
        check(c, 480, FL - 640, 44, seg(u, 0.75 * d, 0.92 * d))
    elif i == 7:                                 # two: look left, right, then left again
        f = u / d
        look = -90 * math.sin(math.pi * min(1.0, f / 0.33)) if f < 0.33 else (90 * math.sin(math.pi * (f - 0.33) / 0.33) if f < 0.66 else -90 * math.sin(math.pi * min(1.0, (f - 0.66) / 0.34)))
        cam(c, 1.0, CX, 1150, t=t); road_top(c, t)
        ped_top(c, 540, RB + 70, -90, t, phone=False, cone=1.0, cone_w=30, look=look)
        check(c, 860, RB + 260, 40, seg(u, 0.9 * d, 0.98 * d))
    elif i == 8:                                 # three: cross at the marked crossing and look the driver in the eye
        k = smooth(seg(u, 0.1 * d, 0.5 * d)); go = smooth(seg(u, 0.55 * d, d))
        cam(c, 1.0, CX, 1150, t=t); road_top(c, t, zebra=1.0)
        cx_ = lerp(-200, 250, k)
        car_top(c, cx_, LANE, 0, s=0.6)
        py = lerp(RB + 70, RT + 120, go)
        ped_top(c, 540, py, -90, t, phone=False)
        for m in range(8):
            f0, f1 = m / 8, (m + 0.5) / 8
            stroke(c, line((lerp(540, cx_ + 40, f0), lerp(py, LANE, f0)), (lerp(540, cx_ + 40, f1), lerp(py, LANE, f1))), CYAN, 4, 0.8 * seg(u, 0.4 * d, 0.55 * d) * (1 - go), glow=0.6)
    elif i == 9:                                 # with children, hold their hands until you reach the other kerb
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); road_top(c, t, zebra=1.0)
        py = lerp(RB + 80, RT - 80, k)
        ped_top(c, 510, py, -90, t, phone=False)
        c.drawCircle(580, py + 10, 18, skia.Paint(AntiAlias=True, Color=col(YEL)))
        stroke(c, line((536, py + 6), (566, py + 10)), WHITE, 6)
        check(c, 860, RT - 200, 40, seg(u, 0.85 * d, 0.97 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بتعدّي الشارع… وعينك على الموبايل", -1.0, px=78)
    elif i == 1: C("والسماعات في ودانك", 0.0, px=100)
    elif i == 2: C("ما شفتش العربية… ولا سمعتها", 0.0, color=RED, px=84)
    elif i == 3: C("ستين كيلو… سبعتاشر متر كل ثانية", 0.0, color=YEL, px=78)
    elif i == 4: C("عينك في الموبايل… ما بتشوفش الجنب", 0.0, color=YEL, px=76)
    elif i == 5: C("ثانيتين بس… أكتر من تلاتين متر", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("شيل الموبايل… وطلّع السماعات", 0.3, color=GREEN, px=82)
    elif i == 7: step(c, u, 2); C("بص شمال… ويمين… وشمال تاني", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("عدّي من المكان المخصص… وبص للسواق", 0.3, color=GREEN, px=72)
    elif i == 9: C("مع العيال… امسك إيدهم للرصيف التاني", 0.0, color=CYAN, px=74)


VIO = (170, 110, 255)


def cfg():
    return cfg_default("drive", sfx=[(when(2, 0.75), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s75", cfg=cfg)
