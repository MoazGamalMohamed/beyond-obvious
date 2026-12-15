# -*- coding: utf-8 -*-
"""Physics of Danger daily short J82: looking at the sun during an eclipse. The eye's lens focuses the sunlight onto a
tiny spot of the retina, like a magnifying glass on paper; the retina has no pain nerves, so it burns without hurting
(solar retinopathy).
Rules: never look straight at the sun, even in an eclipse; ordinary sunglasses don't protect, only proper eclipse
glasses; never through binoculars or a camera. The total eclipse of 2 August 2027 crosses Egypt.
    python fisabil/cine/shorts/s82_sungaze.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s49_drowsy import face
from s39_balcony import kid, KS
from s48_microwave import wisp

SCRIPT = os.path.join(HERE, "films", "shorts", "S82_sun_gazing.md")
PRE = "FS-P082"; SECTION = {3, 6, 10}
SUN = (255, 210, 90)
SKY = (14, 18, 34)
SX, SY = 820, 640                                           # the sun in the sky shots
EYE = (560, 1200); ER = 260                                 # eyeball cross-section
_R = np.random.default_rng(82).random((60, 4))


def sky(c, t, dim=0.0, a=1.0):
    c.drawPaint(skia.Paint(Color=skia.Color(*SKY))); floor(c)
    for j in range(30):
        q = _R[j]; fill(c, circle(q[0] * 1080, 200 + q[1] * 900, 2 + 2 * q[2]), WHITE, 0.25 * dim * a)


def sun(c, x, y, r, cover=0.0, a=1.0):
    """Sun disc with the moon sliding across it (cover 0 none .. 1 total)."""
    glow_blob(c, x, y, r * 3.2, SUN, 0.45 * a * (1 - 0.7 * cover))
    fill(c, circle(x, y, r), SUN, a); stroke(c, circle(x, y, r), YEL, 6, a, glow=1.0)
    if cover > 0.01:
        mx = x + lerp(2.1 * r, 0, cover)
        fill(c, circle(mx, y, r * 1.02), BG, a); stroke(c, circle(mx, y, r * 1.02), DIM, 3, 0.5 * a, glow=0)


def looker(c, t, x, a=1.0, **kw):
    man(c, x, t, a, facing=1, lean=-6, head_tilt=-22, gaze=0.8, **kw)


def eye(c, t, k, burn=0.0, a=1.0, spot_dark=0.0):
    """Eyeball cross-section, light from the left: cornea + lens at the front, retina at the back; k draws the rays
    converging through the lens to one tiny spot on the retina."""
    ex, ey = EYE
    fill(c, circle(ex, ey, ER), (24, 26, 36), a); stroke(c, circle(ex, ey, ER), WHITE, 7, a)
    ret = skia.Path(); ret.addArc(skia.Rect.MakeLTRB(ex - ER + 14, ey - ER + 14, ex + ER - 14, ey + ER - 14), -70, 140)
    stroke(c, ret, RED, 8, a, glow=0.5)
    lx = ex - ER + 70
    ln = skia.Path(); ln.addOval(skia.Rect.MakeLTRB(lx - 34, ey - 90, lx + 34, ey + 90)); fill(c, ln, (60, 90, 130), 0.6 * a); stroke(c, ln, CYAN, 6, a, glow=0.6)
    stroke(c, line((ex + ER + 10, ey), (ex + ER + 150, ey + 30)), YEL, 10, a, glow=0.3)       # optic nerve
    fx, fy = ex + ER - 16, ey
    for j in range(7):
        yy = ey - 150 + 50 * j
        f = smooth(seg(k, 0.0, 0.5))
        stroke(c, line((60, yy), (lerp(60, lx, f), yy)), SUN, 5, a, glow=0.8)
        g = smooth(seg(k, 0.5, 1.0))
        if g > 0: stroke(c, line((lx, yy), (lerp(lx, fx, g), lerp(yy, fy, g))), SUN, 4, a, glow=0.8)
    if burn > 0.01:
        glow_blob(c, fx, fy, 60, SUN, 0.8 * burn * a); fill(c, circle(fx, fy, 14), WHITE, burn * a)
    if spot_dark > 0.01:
        fill(c, circle(fx, fy, 22), (30, 10, 10), spot_dark * a); stroke(c, circle(fx, fy, 22), RED, 4, spot_dark * a, glow=0.6)


def pov(c, t, blot=1.0, a=1.0):
    """What you see the next day: a street, a dark blot in the middle of the view."""
    dark(c)
    fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(90, 560, 990, 1560), 40, 40); fill(c, fr, (26, 34, 52), a); stroke(c, fr, WHITE, 6, a)
    c.save(); c.clipPath(fr, doAntiAlias=True)
    stroke(c, line((90, 1320), (990, 1320)), DIM, 5, a, glow=0)
    for j, (x, h) in enumerate([(200, 380), (360, 300), (700, 420), (860, 330)]):
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(x - 70, 1320 - h, x + 70, 1320)); stroke(c, b, WHITE, 4, a, glow=0.3)
    man(c, 540, t, a, y=1320, s=1.1, facing=0)
    if blot > 0.01:
        for r, al in [(230, 0.35), (170, 0.6), (120, 0.85)]:
            fill(c, circle(540, 1080, r), (6, 6, 10), al * blot * a)
    c.restore()


def magnifier(c, t, k, a=1.0):
    """Magnifying glass focusing sunlight on a sheet of paper: a bright point, then smoke."""
    paper = skia.Path(); paper.moveTo(260, 1440); paper.lineTo(860, 1440); paper.lineTo(820, 1500); paper.lineTo(220, 1500); paper.close()
    fill(c, paper, (230, 230, 220), 0.9 * a)
    gx, gy = 540, 1060
    for j in range(5):
        x0 = gx - 140 + 70 * j
        stroke(c, line((x0, 640), (x0, gy)), SUN, 4, a, glow=0.8)
        stroke(c, line((x0, gy), (lerp(x0, 540, 1.0), 1468)), SUN, 4, a * k, glow=0.8)
    stroke(c, circle(gx, gy, 170), WHITE, 9, a); fill(c, circle(gx, gy, 160), (60, 90, 130), 0.4 * a)
    stroke(c, line((gx + 120, gy + 120), (gx + 260, gy + 260)), WOOD_, 22, a, glow=0)
    if k > 0.5:
        glow_blob(c, 540, 1468, 50, SUN, a); fill(c, circle(540, 1468, 14 * seg(k, 0.6, 1.0)), (40, 20, 10), a)
        wisp(c, 540, 1460, t, a=seg(k, 0.6, 1.0) * a, h=220)


WOOD_ = (160, 110, 60)


def glasses(c, x, y, s, kind, a=1.0):
    """kind 'sun' = ordinary sunglasses (see-through tint); 'eclipse' = cardboard frame with near-black filters."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(sx * 120 - 90, -60, sx * 120 + 90, 60), 30, 30)
        if kind == "sun": fill(c, p, (40, 50, 70), 0.6 * a); stroke(c, p, WHITE, 6, a)
        else: fill(c, p, (6, 6, 8), a); stroke(c, p, (230, 220, 200), 10, a)
    stroke(c, line((-30, -10), (30, -10)), WHITE if kind == "sun" else (230, 220, 200), 7, a)
    c.restore()


def binoculars(c, x, y, a=1.0):
    for sx in (-1, 1):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x + sx * 60 - 45, y - 120, x + sx * 60 + 45, y + 120), 20, 20); fill(c, p, (30, 32, 42), a); stroke(c, p, WHITE, 6, a)
        stroke(c, circle(x + sx * 60, y - 120, 40), CYAN, 5, a, glow=0.5)


def camera(c, x, y, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 150, y - 90, x + 150, y + 90), 20, 20); fill(c, b, (30, 32, 42), a); stroke(c, b, WHITE, 6, a)
    stroke(c, circle(x, y, 70), CYAN, 8, a, glow=0.5); stroke(c, circle(x, y, 40), CYAN, 4, a, glow=0.3)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you look at the sun during the eclipse, a few seconds won't hurt
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(0.95, 1.05, k), 540, 1100, t=t); sky(c, t, dim=0.5)
        sun(c, SX, SY, 80, cover=0.55)
        looker(c, t, 360)
        stroke(c, line((410, FL - 380), (SX - 60, SY + 50)), SUN, 4, 0.5 * k, glow=0.6)
        ring(c, 170, 800, 80, k, "ثواني", YEL, px=40)
    elif i == 1:                                 # you didn't feel any pain
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); sky(c, t, dim=0.5)
        face(c, 540, 1180, 250, t, lid=0.15)
        glow_blob(c, 540, 1100, 400, SUN, 0.18)
    elif i == 2:                                 # next day, a black spot in the middle of what you see
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1060, t=t); pov(c, t, blot=k)
    elif i == 3:                                 # the eye's lens gathers all the sun's light into a tiny point inside
        k = seg(u, 0.05 * d, 0.8 * d)
        cam(c, 1.0, CX, 1200, t=t); dark(c)
        eye(c, t, k, burn=seg(k, 0.9, 1.0))
    elif i == 4:                                 # like a magnifying glass burning paper
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        magnifier(c, t, k)
    elif i == 5:                                 # that spot has no pain nerves, so it burns without you feeling it
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, lerp(1.0, 1.6, k), lerp(CX, EYE[0] + ER - 60, k), EYE[1], t=t); dark(c)
        eye(c, t, 1.0, burn=1 - k, spot_dark=k)
    elif i == 6:                                 # one: never look straight at the sun, not even in an eclipse
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.0, 540, 1100, t=t); sky(c, t, dim=0.5)
        sun(c, SX - 60, SY + 200, 80, cover=0.7)
        looker(c, t, 360)
        stroke(c, line((410, FL - 380), (SX - 120, SY + 250)), SUN, 4, 0.5, glow=0.6)
        xmark(c, 580, 1080, 50, seg(u, 0.3 * d, 0.5 * d))
    elif i == 7:                                 # two: ordinary sunglasses don't protect, you need special eclipse glasses
        k = smooth(seg(u, 0.05 * d, 0.4 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        sun(c, 540, 760, 60, cover=0.5, a=0.8)
        glasses(c, 540, 1060, 1.3, "sun", a=k)
        xmark(c, 900, 1060, 40, seg(u, 0.3 * d, 0.45 * d))
        k2 = smooth(seg(u, 0.45 * d, 0.7 * d))
        glasses(c, 540, 1380, 1.3, "eclipse", a=k2)
        check(c, 900, 1380, 40, seg(u, 0.7 * d, 0.85 * d))
    elif i == 8:                                 # three: nor through binoculars or a camera, they gather more light
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        sun(c, 540, 720, 60, cover=0.5)
        binoculars(c, 320, 1200); camera(c, 760, 1220)
        for x0, x1, y1 in [(260, 300, 1060), (380, 340, 1060), (690, 740, 1140), (830, 780, 1140)]:
            stroke(c, line((x0, 820), (x1, y1)), SUN, 5, k, glow=0.8)
        glow_blob(c, 320, 1080, 60, SUN, k); glow_blob(c, 760, 1150, 60, SUN, k)
        xmark(c, 540, 1500, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # next August the total eclipse crosses Egypt, look after yourself and your kids
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.0, 540, 1100, t=t); sky(c, t, dim=k)
        sun(c, SX, SY, 80, cover=lerp(0.6, 1.0, k))
        if k > 0.95: glow_blob(c, SX, SY, 200, WHITE, 0.3)
        looker(c, t, 340); glasses(c, 340 + 40, FL - 420, 0.32, "eclipse")
        kid(c, (560, FL - 44 * KS), KS, t, f=1, gaze=0.8)
        glasses(c, 580, FL - 44 * KS - 200, 0.22, "eclipse")
        check(c, 220, 960, 40, seg(u, 0.6 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بتبص للشمس وقت الكسوف… ثواني", -1.0, color=YEL, px=78)
    elif i == 1: C("ما حسيتش بأي وجع", 0.0, px=96)
    elif i == 2: C("تاني يوم… بقعة سودا في نص اللي بتشوفه", 0.0, color=RED, px=66)
    elif i == 3: C("عدسة عينك بتلم النور في نقطة صغيرة", 0.0, color=YEL, px=70)
    elif i == 4: C("زي العدسة المكبرة لما بتحرق ورقة", 0.0, color=YEL, px=72)
    elif i == 5: C("مفيهاش أعصاب وجع… بتتحرق وانت مش حاسس", 0.0, color=RED, px=64)
    elif i == 6: step(c, u, 1); C("عمرك ما تبص للشمس… حتى وقت الكسوف", 0.3, color=GREEN, px=68)
    elif i == 7: step(c, u, 2); C("نضارة الشمس ما بتحميش… نضارة كسوف", 0.3, color=GREEN, px=68)
    elif i == 8: step(c, u, 3); C("ولا من منظار أو كاميرا", 0.3, color=GREEN, px=88)
    elif i == 9: C("الكسوف الكلي هيعدّي على مصر", 0.0, color=CYAN, px=82)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.15), "drop", 0.07), (when(3, 0.75), "rise", 0.06), (when(6, 0.3), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s82", cfg=cfg)
