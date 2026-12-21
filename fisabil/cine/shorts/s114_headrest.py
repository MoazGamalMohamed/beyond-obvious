# -*- coding: utf-8 -*-
"""Physics of Danger daily short J114: a low head restraint. In a rear-end crash the seat pushes the torso forward
first while the head, by inertia, stays where it was, so the neck bends backward (whiplash). If the head restraint is
too low or too far back, the head swings back over it and the neck is stretched beyond its range. Top of the
restraint at least level with the top of the head, close behind the head, sit upright (IIHS head-restraint ratings).
    python fisabil/cine/shorts/s114_headrest.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S114_headrest.md")
PRE = "FS-P114"; SECTION = {3, 6, 10}
SX, SY = 470, 1350                                         # seat: back-bottom corner (side view)
DS = 2.4                                                   # driver scale


def seat(c, rest_h=1.0, gap=0.0, recline=8.0, a=1.0, color=ORANGE, rest_c=None):
    """Seat side view facing right. rest_h: 1 = head restraint level with the top of the head, 0 = low.
    Returns the restraint centre."""
    cu = skia.Path(); cu.addRoundRect(skia.Rect.MakeLTRB(SX, SY - 40, SX + 330, SY + 40), 20, 20); fill(c, cu, (50, 44, 60), a); stroke(c, cu, color, 6, a, glow=0.5)
    r = math.radians(recline)
    top = (SX - 480 * math.sin(r), SY - 480 * math.cos(r))
    bk = skia.Path(); bk.moveTo(SX, SY); bk.lineTo(SX + 70, SY); bk.lineTo(top[0] + 70, top[1]); bk.lineTo(top[0], top[1]); bk.close()
    fill(c, bk, (50, 44, 60), a); stroke(c, bk, color, 6, a, glow=0.5)
    ty = lerp(1010, 784, rest_h)                           # restraint top (784 = top of the driver's head)
    hx = 405 - gap                                         # restraint front face (405 = back of the head)
    stroke(c, line((hx - 50, ty + 190), (top[0] + 35, top[1] + 20)), WHITE, 8, a)
    hr = skia.Path(); hr.addRoundRect(skia.Rect.MakeLTRB(hx - 110, ty, hx, ty + 200), 30, 30)
    fill(c, hr, (60, 54, 72), a); stroke(c, hr, rest_c or color, 6, a, glow=0.6)
    return (hx - 55, ty + 100)


def driver(c, t, dx=0.0, lean=-8.0, head_back=0.0, red=0.0, fear=0.0, a=1.0):
    hp = (SX + 110 + dx, SY - 50)
    figure(c, hp, DS, t, a, facing=1, lean=lean, head_off=(-26 * head_back, 6 * head_back), head_tilt=-40 * head_back,
           feet=((SX + 380 + dx, SY + 260), (SX + 400 + dx, SY + 260)), hands=((SX + 420 + dx, SY - 260), (SX + 430 + dx, SY - 250)),
           red=red, fear=fear)
    return hp


def wheel_(c, a=1.0):
    stroke(c, line((SX + 540, SY - 330), (SX + 470, SY - 140)), WHITE, 18, a, glow=0.5)


def neck_glow(c, hp, k, a=1.0):
    p = point(hp, DS, 1, -8, -6, -150)
    glow_blob(c, p[0], p[1], 120, RED, 0.7 * k * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # stopped at a light, and a car hit you from behind
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.1 * d, 0.6 * d)
        vcar(c, 700, FL, 0.55, t, occupant=True)
        vcar(c, lerp(-300, 240, ein(k)), FL, 0.55, t, occupant=True)
        tl = skia.Path(); tl.addRoundRect(skia.Rect.MakeLTRB(940, 780, 1020, 1000), 14, 14); fill(c, tl, (30, 32, 40), 1.0); stroke(c, tl, WHITE, 5, 1.0)
        fill(c, circle(980, 830, 26), RED, 1.0); glow_blob(c, 980, 830, 70, RED, 0.6)
        stroke(c, line((980, 1000), (980, FL)), WHITE, 8, 1.0)
        if k >= 1: glow_blob(c, 470, FL - 120, 160, YEL, 0.7 * (1 - seg(u, 0.6 * d, 0.85 * d)))
    elif i == 1:                                 # and your neck snapped back hard
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.1 * d, 0.35 * d); back = math.sin(math.pi * seg(u, 0.1 * d, 0.6 * d))
        seat(c, rest_h=0.0)
        hp = driver(c, t, dx=-20 * k, head_back=1.3 * back, fear=back, red=0.5 * back); wheel_(c)
        neck_glow(c, hp, back)
    elif i == 2:                                 # the seat pushes your body forward first
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        seat(c, rest_h=0.0)
        driver(c, t, dx=0, head_back=0.0); wheel_(c)
        arrow(c, SX - 80, SY - 250, SX - 80 + 220 * k, SY - 250, YEL, 18, k, head=46)
        label(c, "الكرسي", SX - 40, SY + 130, 62, ORANGE, 1.0)
    elif i == 3:                                 # but your head stays in place, so the neck folds back
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        seat(c, rest_h=0.0)
        hp = driver(c, t, dx=60 * k, head_back=1.1 * k); wheel_(c)
        neck_glow(c, hp, 0.6 * k)
        h0 = point(hp, DS, 1, -8, -26 * 1.1 * k, -180)
        stroke(c, circle(h0[0], h0[1], 110), CYAN, 4, 0.6 * k, glow=0.8, dash=(14, 10))
    elif i == 4:                                 # if the head restraint is low, your head goes over it
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        rc = seat(c, rest_h=0.0, rest_c=RED)
        hp = driver(c, t, dx=60 * k, head_back=1.6 * k, fear=k); wheel_(c)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(rc[0] - 180, rc[1] - 260, rc[0] + 180, rc[1] + 100), 250, -110 * k)
        stroke(c, p, RED, 10, k, glow=1.0)
        label(c, "مسند الراس", SX + 170, SY + 140, 60, RED, 1.0)
    elif i == 5:                                 # so the neck is pulled more than it can take
        z = lerp(1.0, 1.5, smooth(seg(u, 0.0, d)))
        hp0 = (SX + 110 + 60, SY - 50)
        cam(c, z, SX + 120, SY - 360, t=t); dark(c)
        seat(c, rest_h=0.0, rest_c=RED)
        hp = driver(c, t, dx=60, head_back=1.6, fear=1.0, red=0.6); wheel_(c)
        neck_glow(c, hp, 0.8 + 0.2 * math.sin(t * 6))
    elif i == 6:                                 # one: top of the restraint level with your head
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        rc = seat(c, rest_h=lerp(0.0, 1.0, smooth(seg(u, 0.1 * d, 0.5 * d))), rest_c=GREEN)
        hp = driver(c, t); wheel_(c)
        ht = (rc[0], rc[1] - 100)
        stroke(c, line((ht[0] - 120, ht[1]), (ht[0] + 300, ht[1])), GREEN, 5, seg(u, 0.5 * d, 0.6 * d), glow=0.8, dash=(16, 10))
        check(c, 880, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: the restraint close behind your head, not far
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        g = lerp(90, 0, smooth(seg(u, 0.1 * d, 0.5 * d)))
        rc = seat(c, rest_h=1.0, gap=g, rest_c=GREEN)
        hp = driver(c, t); wheel_(c)
        check(c, 880, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: sit upright, not leaning back
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        seat(c, rest_h=1.0, recline=lerp(25, 8, k), rest_c=GREEN)
        driver(c, t, lean=lerp(-26, -8, k)); wheel_(c)
        check(c, 880, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # the head restraint... is not a pillow
        z = lerp(1.0, 1.4, smooth(seg(u, 0.0, d)))
        cam(c, z, SX + 60, SY - 400, t=t); dark(c)
        rc = seat(c, rest_h=1.0, rest_c=YEL)
        driver(c, t); wheel_(c)
        glow_blob(c, rc[0], rc[1], 140, YEL, 0.3 + 0.1 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("واقف في إشارة، وعربية خبطتك من ورا", -1.0, px=80)
    elif i == 1: C("رقبتك اتلوت لورا بقوة", 0.0, color=RED, px=96)
    elif i == 2: C("الكرسي بيزق جسمك لقدام الأول", 0.0, color=YEL, px=84)
    elif i == 3: C("راسك بتفضل مكانها", 0.0, color=CYAN, px=96)
    elif i == 4: C("المسند واطي؟ راسك بتعدي من فوقه", 0.0, color=RED, px=80)
    elif i == 5: C("الرقبة بتتشد أكتر من اللي تستحمله", 0.0, color=RED, px=78)
    elif i == 6: step(c, u, 1); C("طرف المسند على نفس طول راسك", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("المسند قريب من ورا راسك", 0.3, color=GREEN, px=90)
    elif i == 8: step(c, u, 3); C("اقعد مفرود، مش مايل لورا", 0.3, color=GREEN, px=90)
    elif i == 9: C("مسند الراس… مش مخدة", 0.0, color=YEL, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.6), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s114", cfg=cfg)
