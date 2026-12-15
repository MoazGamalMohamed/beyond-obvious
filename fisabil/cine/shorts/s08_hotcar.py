# -*- coding: utf-8 -*-
"""Physics of Danger daily short J08 (9:16 short of film J08): a child left in a parked car in the sun. Sunlight passes through the glass and
heats the seats and dashboard; that heat is trapped inside, so the cabin warms about 10 degrees C in the first 10
minutes, and a window left open a little barely changes it (McLaren et al., Pediatrics 2005); a child's body heats far
faster than an adult's.
Rules: never leave a child alone in the car, not even a minute; check the back seat before locking; a child shut in a
car in the sun -> call the ambulance at once; keep the car locked so children can't get in to play.
    python fisabil/cine/shorts/s08_hotcar.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s14_jumpstart import car_side
from s49_drowsy import face
from neon_j01 import phone
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S08_hot_car.md")
PRE = "FS-P008"; SECTION = {3, 6, 10}
CXX, CSS_ = 560, 1.0                                        # car position and scale
K = CSS_ * 1.16


def sunny(c, t, heat=0.0, a=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, sk, (40, 34, 30), a)
    c.drawCircle(900, 560, 90, skia.Paint(AntiAlias=True, Color=col(YEL, a))); glow_blob(c, 900, 560, 260, YEL, 0.5 * a)
    floor(c, FL, a)
    if heat > 0.01:
        for j in range(6):
            ph = (t * 0.6 + j / 6) % 1.0; x = 100 + 170 * j
            p = skia.Path(); p.moveTo(x, FL - 10)
            for m in range(1, 9): p.lineTo(x + 12 * math.sin(m + t * 3), FL - 10 - 30 * m * ph)
            stroke(c, p, ORANGE, 3, 0.4 * heat * (1 - ph) * a, glow=0.4)


def car(c, t, child=1.0, hot=0.0, slump=0.0, crack=0.0, locked=0.0, a=1.0):
    car_side(c, CXX, FL, CSS_, t, a=a)
    kx, ky = CXX - 120 * K, FL - 228 * K
    if child > 0.01:
        face(c, kx, ky + 14 * slump, 30, t, lid=slump, tilt=25 * slump, red=hot, a=child * a)
    if hot > 0.01: glow_blob(c, CXX - 40 * K, FL - 200 * K, 260 * K, RED, 0.35 * hot * a)
    if crack > 0.01:
        stroke(c, line((kx - 60, FL - 290 * K), (kx + 60, FL - 290 * K)), WHITE, 5, crack * a, glow=0.8)
    if locked > 0.01:
        lx, ly = CXX + 40 * K, FL - 360 * K
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(lx - 34, ly, lx + 34, ly + 50), 8, 8); fill(c, b, GREEN, 0.7 * locked * a)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(lx - 22, ly - 34, lx + 22, ly + 10), 180, 180); stroke(c, arc, GREEN, 7, locked * a, glow=0.8)
    return (kx, ky)


def thermo(c, x, y, k, a=1.0, label=None, colr=RED, h=420):
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - h, x + 22, y), 22, 22); stroke(c, tube, WHITE, 6, a)
    fl = skia.Path(); fl.addRoundRect(skia.Rect.MakeLTRB(x - 10, lerp(y - 40, y - h + 20, k), x + 10, y), 10, 10); fill(c, fl, colr, a)
    c.drawCircle(x, y + 24, 36, skia.Paint(AntiAlias=True, Color=col(colr, a))); stroke(c, circle(x, y + 24, 36), WHITE, 6, a)
    if label: text(c, label, x, y - h - 40, 60, colr, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you left your son in the car for five minutes, sun outside
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, lerp(0.95, 1.1, k), 560, 1250, t=t); sunny(c, t)
        car(c, t)
        man(c, lerp(900, 1300, k), t, facing=1, walk=0.6 * (k < 0.98), gaze=0.3)
        ring(c, 230, 1010, 80, k, "دقايق", YEL, px=40)
    elif i == 1:                                 # and you said the window is open a little
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.6, CXX - 120 * K, FL - 260 * K, t=t); sunny(c, t)
        car(c, t, crack=k)
        arrow(c, CXX - 120 * K, FL - 380 * K, CXX - 120 * K, FL - 300 * K, CYAN, 6, k, head=18)
    elif i == 2:                                 # and when you came back he was hot and not responding
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.3, 520, 1200, t=t); sunny(c, t, heat=1.0)
        car(c, t, hot=1.0, slump=k)
        man(c, lerp(1200, 690, smooth(seg(u, 0.0, 0.6 * d))), t, facing=-1, walk=0.8, fear=1.0)
    elif i == 3:                                 # the sun comes in through the glass and heats the seats and dashboard
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.25, 520, 1220, t=t); sunny(c, t)
        kx, ky = car(c, t)
        for j in range(4):
            x0, y0 = 860 - 40 * j, 600
            x1, y1 = CXX - 60 * K - 60 * j, FL - 160 * K
            for m in range(8):
                f0, f1 = ((m / 8) + t * 0.5) % 1.0, ((m / 8) + t * 0.5) % 1.0 + 0.05
                stroke(c, line((lerp(x0, x1, f0), lerp(y0, y1, f0)), (lerp(x0, x1, min(1, f1)), lerp(y0, y1, min(1, f1)))), YEL, 5, 0.9, glow=0.8)
        glow_blob(c, CXX - 40 * K, FL - 150 * K, 200, ORANGE, 0.45 * k)
    elif i == 4:                                 # the heat is trapped inside: the car warms about 10 degrees in 10 minutes
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.1, 520, 1200, t=t); sunny(c, t)
        car(c, t, hot=0.6 * k)
        for j in range(5):
            ph = (t * 0.8 + j / 5) % 1.0
            x = CXX - 260 * K + 90 * j * K; y = FL - 140 * K - 140 * K * ph
            p = skia.Path(); p.moveTo(x, y)
            for m in range(1, 7): p.lineTo(x + 10 * math.sin(m * 1.5 + t * 4), y - 14 * m)
            stroke(c, p, RED, 4, 0.8 * (1 - ph), glow=0.6)
        thermo(c, 170, 1280, k, label="+١٠°" if k > 0.95 else None)
        ring(c, 880, 1040, 70, k, "دقايق", YEL, px=34)
    elif i == 5:                                 # a child's body heats far faster than an adult's, the open window hardly helps
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        man(c, 300, t, y=1560, facing=0, s=1.6)
        kid(c, (760, 1560 - 44 * KS * 1.3), KS * 1.3, t, f=0)
        thermo(c, 430, 1460, 0.35 * k, colr=ORANGE, h=420)
        thermo(c, 900, 1460, k, colr=RED, h=420)
    elif i == 6:                                 # one: never leave a child alone in the car, not even a minute
        cam(c, 1.15, 520, 1240, t=t); sunny(c, t)
        car(c, t)
        xmark(c, CXX - 120 * K, FL - 470 * K, 50, seg(u, 0.3 * d, 0.5 * d))
    elif i == 7:                                 # two: before you lock the car, look at the back seat
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.25, 520, 1240, t=t); sunny(c, t)
        kx, ky = car(c, t, child=1.0 - smooth(seg(u, 0.6 * d, 0.8 * d)))
        hp = hip(kx - 220)
        man(c, kx - 220, t, facing=1, lean=18 * k, gaze=0.6)
        for m in range(6):
            f0, f1 = m / 6, (m + 0.5) / 6
            stroke(c, line((lerp(kx - 180, kx, f0), lerp(FL - 420, ky, f0)), (lerp(kx - 180, kx, f1), lerp(FL - 420, ky, f1))), CYAN, 4, k, glow=0.6)
        check(c, kx, ky - 260, 40, seg(u, 0.75 * d, 0.9 * d))
    elif i == 8:                                 # three: a child shut in a car in the sun, call the ambulance at once
        k = smooth(seg(u, 0.1 * d, 0.45 * d))
        cam(c, 1.1, 600, 1220, t=t); sunny(c, t, heat=1.0)
        car(c, t, hot=1.0, slump=0.6)
        man(c, 960, t, facing=-1, gaze=0.5, fear=0.5)
        phone(c, 880, FL - 420, 0.5 * k + 0.01, t, ringing=k)
    elif i == 9:                                 # and always lock the car so kids can't get in to play
        k = smooth(seg(u, 0.1 * d, 0.4 * d))
        cam(c, 1.1, 560, 1240, t=t); sunny(c, t)
        car(c, t, child=0.0, locked=k)
        kid(c, (930, FL - 44 * KS), KS, t, f=-1, gaze=0.6)
        check(c, CXX + 40 * K, FL - 520 * K, 40, seg(u, 0.55 * d, 0.75 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("سبت ابنك في العربية خمس دقايق", -1.0, px=82)
    elif i == 1: C("وقلت الشباك مفتوح حتة", 0.0, px=96)
    elif i == 2: C("رجعت… كان سخن ومش بيرد", 0.0, color=RED, px=90)
    elif i == 3: C("الشمس بتدخل… وتسخن الكراسي والطابلوه", 0.0, color=YEL, px=72)
    elif i == 4: C("عشر درجات في عشر دقايق", 0.0, color=RED, px=94)
    elif i == 5: C("الطفل بيسخن أسرع من الكبير بكتير", 0.0, color=RED, px=78)
    elif i == 6: step(c, u, 1); C("عمرك ما تسيبه لوحده… ولا دقيقة", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("قبل ما تقفل… بص على الكرسي اللي ورا", 0.3, color=GREEN, px=70)
    elif i == 8: step(c, u, 3); C("طفل محبوس في الشمس؟ اطلب الإسعاف", 0.3, color=GREEN, px=74)
    elif i == 9: C("اقفل العربية دايما", 0.0, color=CYAN, px=100)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.1), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s08", cfg=cfg)
