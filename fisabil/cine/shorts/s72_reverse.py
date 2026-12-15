# -*- coding: utf-8 -*-
"""Physics of Danger daily short J72: reversing over a small child. Light travels in straight lines: from the driver's
eye, the line of sight over the back of the car meets the ground some metres behind it, and everything low in between
is hidden; a small child sitting there disappears completely, and the taller the vehicle the longer the hidden zone.
Rules: walk round the car before getting in; know where the children are and have an adult hold them; reverse very
slowly and use the camera if there is one; if unsure, get out and look.
    python fisabil/cine/shorts/s72_reverse.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s14_jumpstart import car_side
from neon_j07 import car_top
from s49_drowsy import face
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S72_reverse_child.md")
PRE = "FS-P072"; SECTION = {3, 6, 10}
CSV = 0.8


def geom(x, s=CSV):
    """Driver's eye, the top-back corner of the car, where the sight line meets the ground (car nose to +x)."""
    k = s * 1.16
    eye = (x + 40 * k, FL - 238 * k)
    rear = (x - 345 * k, FL - 205 * k)
    gx = eye[0] + (rear[0] - eye[0]) * (FL - eye[1]) / (rear[1] - eye[1])
    return eye, rear, (gx, FL)


def garage(c, t, a=1.0):
    dark(c)
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, w, (22, 22, 30), a)
    for k in range(-3, 8): stroke(c, line((k * 300, FL - 900), (k * 300, FL)), DIM, 2, 0.15 * a, glow=0)
    floor(c, FL, a)


def car(c, x, t, s=CSV, rev=0.0, driver=True):
    car_side(c, x, FL, s, t)
    k = s * 1.16
    if rev > 0.01: glow_blob(c, x - 340 * k, FL - 150 * k, 50, WHITE, 0.6 * rev)
    if driver: face(c, x + 40 * k, FL - 238 * k, 30, t)


def zone(c, x, s=CSV, a=1.0, color=RED):
    eye, rear, g = geom(x, s)
    p = skia.Path(); p.moveTo(*rear); p.lineTo(*g); p.lineTo(rear[0], FL); p.close()
    fill(c, p, color, 0.22 * a); stroke(c, p, color, 4, 0.6 * a, glow=0.5)
    for m in range(12):
        f0, f1 = m / 12, (m + 0.5) / 12
        stroke(c, line((lerp(eye[0], g[0], f0), lerp(eye[1], g[1], f0)), (lerp(eye[0], g[0], f1), lerp(eye[1], g[1], f1))), YEL, 5, a, glow=0.8)
    return g


def sit_kid(c, x, t, a=1.0, fear=0.0, f=1):
    kid(c, (x, FL - 18), KS, t, a, f=f, feet=((x + f * 40, FL - 4), (x + f * 52, FL - 4)), hands=((x + f * 34, FL - 40), (x + f * 40, FL - 42)), gaze=0.6, fear=fear)


def mirror(c, x, y, w, h, t, kid_a=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 30, 30)
    fill(c, p, (14, 16, 24)); stroke(c, p, WHITE, 8)
    c.save(); c.clipPath(p, doAntiAlias=True)
    stroke(c, line((x - w / 2, y + h * 0.15), (x + w / 2, y + h * 0.15)), DIM, 4, 1.0, glow=0)
    for j in range(3):
        stroke(c, line((x - w / 2 + 60 + 160 * j, y + h * 0.15), (x - w / 2 + 60 + 160 * j, y - h * 0.3)), DIM, 3, 0.5, glow=0)
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # reversing the car in the garage
        k = u / d; x = lerp(760, 680, k)
        cam(c, lerp(0.95, 1.1, smooth(k)), 520, 1300, t=t); garage(c, t)
        car(c, x, t, rev=1.0)
        for j in range(3): arrow(c, x - 480 - 40 * j, FL - 120, x - 560 - 40 * j, FL - 120, WHITE, 5, 0.3 + 0.2 * j, head=14)
    elif i == 1:                                 # and you see no one in the mirror
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        mirror(c, 540, 1100, 820, 400, t)
        face(c, 540, 1500, 110, t)
        check(c, 860, 960, 36, seg(u, 0.4 * d, 0.6 * d))
    elif i == 2:                                 # and your child was sitting behind the car
        k = smooth(seg(u, 0.0, 0.5 * d))
        x = lerp(680, 640, k)
        cam(c, 1.2, 420, 1330, t=t, shake=0.3 * seg(u, 0.5 * d, 0.6 * d)); garage(c, t)
        car(c, x, t, rev=1.0)
        sit_kid(c, 250, t, fear=seg(u, 0.4 * d, 0.6 * d), f=-1)
        glow_blob(c, 250, FL - 60, 200, RED, 0.35 * seg(u, 0.45 * d, 0.7 * d) * (0.6 + 0.4 * math.sin(t * 8)))
    elif i == 3:                                 # behind every car there's a stretch the mirror doesn't show
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 0.95, 520, 1320, t=t); garage(c, t)
        car(c, 700, t)
        zone(c, 700, a=k)
    elif i == 4:                                 # a small child sitting on the ground hides in it completely
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 0.95, 520, 1320, t=t); garage(c, t)
        car(c, 700, t)
        g = zone(c, 700, a=1.0)
        sit_kid(c, lerp(-200, 300, k), t, f=1)
    elif i == 5:                                 # and the higher the car, the longer that stretch
        k = smooth(seg(u, 0.1 * d, 0.7 * d)); s = lerp(CSV, 1.15, k)
        cam(c, 0.8, 460, 1260, t=t); garage(c, t)
        car(c, 800, t, s=s)
        g = zone(c, 800, s=s, a=1.0)
        eye, rear, _ = geom(800, s)
        stroke(c, line((g[0], FL + 60), (rear[0], FL + 60)), YEL, 7, 1.0, glow=0.8)
        for xx in (g[0], rear[0]): stroke(c, line((xx, FL + 36), (xx, FL + 84)), YEL, 7, 1.0, glow=0.8)
    elif i == 6:                                 # one: walk round the car before you get in
        k = seg(u, 0.05 * d, 0.9 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        car_top(c, 540, 1150, -90, s=1.4)
        ph = 2 * math.pi * k - math.pi / 2
        px, py = 540 + 260 * math.cos(ph), 1150 + 420 * math.sin(ph)
        pth = skia.Path(); pth.moveTo(540, 730)
        for m in range(1, 61):
            f = m / 60
            if f > k: break
            aa = 2 * math.pi * f - math.pi / 2; pth.lineTo(540 + 260 * math.cos(aa), 1150 + 420 * math.sin(aa))
        stroke(c, pth, GREEN, 6, 0.8, glow=0.8)
        c.drawCircle(px, py, 30, skia.Paint(AntiAlias=True, Color=col(WHITE)))
        check(c, 540, 1700, 44, seg(u, 0.85 * d, 0.98 * d))
    elif i == 7:                                 # two: know where the kids are, and have an adult hold them
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 0.95, 400, 1320, t=t); garage(c, t)
        side = skia.Path(); side.addRect(skia.Rect.MakeLTRB(-600, FL - 30, 180, FL)); fill(c, side, (50, 50, 60)); stroke(c, side, WHITE, 5)
        car(c, 760, t)
        man(c, 10, t, y=FL - 30, facing=1, gaze=0.5, hands=(None, (110, FL - 170)))
        kid(c, (140, FL - 30 - 44 * KS), KS, t, f=1, hands=((110, FL - 170), None), gaze=0.4)
        check(c, 80, FL - 760, 44, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: reverse very slowly, and look at the rear camera too
        k = u / d
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        scr = skia.Path(); scr.addRoundRect(skia.Rect.MakeLTRB(140, 820, 940, 1360), 30, 30); fill(c, scr, (14, 16, 24)); stroke(c, scr, WHITE, 8)
        c.save(); c.clipPath(scr, doAntiAlias=True)
        for sg in (-1, 1):
            stroke(c, line((540 + sg * 260, 1360), (540 + sg * 120, 900)), YEL if sg else GREEN, 6, 0.8, glow=0.6)
        stroke(c, line((330, 1220), (750, 1220)), RED, 6, 0.8, glow=0.6)
        sz = lerp(0.8, 1.3, smooth(seg(u, 0.1 * d, 0.5 * d)))
        kid(c, (540, 1250), KS * sz, t, f=0, gaze=0.0)
        c.restore()
        stroke(c, circle(540, 1600, 90), WHITE, 10)
        glow_blob(c, 900, 1600, 60, RED, 0.6 * seg(u, 0.45 * d, 0.6 * d))
        check(c, 860, 1600, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # and if you're not sure, get out and look yourself
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 0.95, 520, 1320, t=t); garage(c, t)
        car(c, 700, t, driver=False)
        x = lerp(760, 220, k)
        man(c, x, t, facing=-1, walk=0.7 * (k < 0.98), gaze=0.9 * k, lean=10 * k)
        sit_kid(c, 120, t, f=1)
        check(c, 220, FL - 700, 44, seg(u, 0.85 * d, 0.97 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بترجع بالعربية في الجراج", -1.0, px=92)
    elif i == 1: C("ومش شايف حد في المراية", 0.0, px=96)
    elif i == 2: C("وابنك كان قاعد ورا العربية", 0.0, color=RED, px=88)
    elif i == 3: C("مساحة ورا العربية… ما بتبانش", 0.0, color=YEL, px=82)
    elif i == 4: C("الطفل القاعد بيستخبى فيها كله", 0.0, color=RED, px=82)
    elif i == 5: C("العربية أعلى… المساحة أطول", 0.0, color=YEL, px=88)
    elif i == 6: step(c, u, 1); C("لف حوالين العربية قبل ما تركب", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("العيال فين؟ مع حد كبير", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("ارجع بالراحة… وبص في الكاميرا", 0.3, color=GREEN, px=80)
    elif i == 9: C("مش متأكد؟ انزل وبص بنفسك", 0.0, color=CYAN, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.45), "alarm", 0.06), (when(8, 0.5), "click", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s72", cfg=cfg)
