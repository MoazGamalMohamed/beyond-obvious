# -*- coding: utf-8 -*-
"""Physics of Danger daily short J30: no seat belt in a microbus. The bus stops, your body does not (Newton's first law);
a 60 km/h stop is like a fall of about 14 m (v^2 / 2g), five floors.
    python fisabil/cine/shorts/s30_belt.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j07 import gauge
from s14_jumpstart import car_side

SCRIPT = os.path.join(HERE, "films", "shorts", "S30_microbus_belt.md")
PRE = "FS-P030"; SECTION = {3, 6, 10}
BELT = (255, 200, 60)
_R = np.random.default_rng(30).random((60, 4))
SEAT = 1380                                                 # seat height in the cabin shots
SS = 1.7                                                    # people in the cabin


def bus(c, x, y, s, t, a=1.0, heads=True, crush=0.0):
    """Microbus seen from the side, wheels on y, nose toward +x."""
    c.save(); c.translate(x, y); c.scale(s, s)
    nose = 300 - 60 * crush
    b = skia.Path(); b.moveTo(-320, -60); b.lineTo(-320, -330); b.lineTo(nose - 70, -330); b.lineTo(nose, -200); b.lineTo(nose, -60); b.close()
    fill(c, b, (24, 26, 34), a); stroke(c, b, WHITE, 7, a)
    for j in range(4):
        w_ = skia.Path(); w_.addRoundRect(skia.Rect.MakeLTRB(-290 + 130 * j, -300, -190 + 130 * j, -200), 10, 10); stroke(c, w_, CYAN, 4, 0.8 * a, glow=0.4)
        if heads: c.drawCircle(-240 + 130 * j, -240, 26, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.8 * a)))
    ws = skia.Path(); ws.moveTo(nose - 80, -300); ws.lineTo(nose - 20, -210); ws.lineTo(nose - 80, -210); ws.close(); stroke(c, ws, CYAN, 4, 0.8 * a)
    for wx in (-200, 180):
        stroke(c, circle(wx, -50, 50), WHITE, 7, a)
        an = -t * 12; stroke(c, line((wx, -50), (wx + 40 * math.cos(an), -50 + 40 * math.sin(an))), WHITE, 4, a)
    c.drawCircle(nose - 6, -110, 12, skia.Paint(AntiAlias=True, Color=col(YEL, a)))
    c.restore()

def road(c, t, speed=1.0, a=1.0, y=FL):
    floor(c, y, a)
    for k in range(-2, 9):
        x = (k * 260 - (t * 900 * speed) % 260)
        stroke(c, line((x, y + 50), (x + 130, y + 50)), DIM, 5, 0.5 * a, glow=0)

def seat(c, x, a=1.0, y=SEAT, color=WHITE):
    """Bus seat seen from the side, facing +x: cushion at y, back on the left."""
    p = skia.Path(); p.moveTo(x - 90, y - 300); p.lineTo(x - 60, y); p.lineTo(x + 90, y); p.lineTo(x + 90, y + 30); p.lineTo(x - 70, y + 30)
    stroke(c, p, color, 8, a); stroke(c, line((x, y + 30), (x, FL)), DIM, 6, a, glow=0)

def sitter(c, x, t, a=1.0, fly=0.0, lean=0.0, belt=0.0, fear=0.0, s=SS, glow=True, stand=0.0, hands=None):
    """Seated passenger facing +x. fly 0..1 throws him forward off the seat."""
    hp = (x + 260 * fly, SEAT - 10 * s - 120 * fly + 150 * stand * 0)
    ln = lean + 55 * fly
    if stand > 0:
        hp = (x + 20, lerp(SEAT - 10 * s, FL - LEG * s, stand)); ln = lean
    ft = ((hp[0] + 60 * s, FL), (hp[0] + 70 * s, FL - 6)) if stand == 0 else ((hp[0] - 10, FL), (hp[0] + 20, FL - 4))
    hd = hands or (point(hp, s, 1, ln, 60 + 60 * fly, -70 - 40 * fly), point(hp, s, 1, ln, 70 + 60 * fly, -60 - 40 * fly))
    figure(c, hp, s, t, a, facing=1, lean=ln, fear=fear, arm_len=50, leg_len=32, knee=(1, 1) if stand == 0 else (-1, -1),
           feet=ft, hands=hd, glow=glow)
    if belt > 0:
        sh = point(hp, s, 1, ln, -24, -112); hb = point(hp, s, 1, ln, 30, -4); hb2 = point(hp, s, 1, ln, -30, -4)
        stroke(c, line(sh, hb), BELT, 9, belt, glow=1.0, trim=(0, max(belt, 0.01)))
        stroke(c, line(hb2, hb), BELT, 9, belt, glow=1.0)
    return hp

def cabin(c, t, a=1.0, xs=(170, 560, 950), shake=0.0):
    dark(c); floor(c, FL, a)
    stroke(c, line((-200, 760), (W + 200, 760)), DIM, 5, 0.8 * a)
    for j in range(5):
        w_ = skia.Path(); w_.addRoundRect(skia.Rect.MakeLTRB(-60 + 260 * j, 820, 130 + 260 * j, 1040), 16, 16); stroke(c, w_, CYAN, 4, 0.5 * a, glow=0.3)
        for m in range(3):
            y = 860 + 60 * m; x0 = (-40 + 260 * j - (t * 900) % 400)
            stroke(c, line((-60 + 260 * j + 10, y), (130 + 260 * j - 10, y)), DIM, 2, 0.0)
    for x in xs: seat(c, x, a)

def speed_bar(c, x, y, v, label, color, a=1.0, scale=7.0):
    if v <= 0: return
    arrow(c, x, y, x + v * scale, y, color, 14, a, head=36)
    tx(c, label, x + v * scale / 2, y - 70, 56, color, a, 1, maxw=500)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # in the microbus, the driver doing sixty
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.0, 1.12, k), CX, 1200, t=t); dark(c); sky(c, t, 0.5); road(c, t)
        bus(c, 470, FL, 1.3, t)
        gauge(c, 800, 900, 150, lerp(40, 60, seg(u, 0.0, 0.5 * d)), vmax=160)
    elif i == 1:                                 # suddenly it hits a car in front
        k = seg(u, 0.0, 0.5 * d); hit = seg(u, 0.5 * d, 0.6 * d)
        cam(c, 1.05, CX, 1200, t=t, shake=14 * hit * (1 - seg(u, 0.6 * d, d))); dark(c); sky(c, t, 0.5); road(c, t, speed=1 - hit)
        bx = lerp(250, 400, k)
        car_side(c, 960, FL, 0.95, t, lights=0.6)
        bus(c, bx, FL, 1.3, t, crush=hit)
        if hit > 0:
            glow_blob(c, bx + 390, FL - 220, 260, YEL, 0.7 * (1 - seg(u, 0.6 * d, d)))
            for j in range(12):
                an = math.radians(j * 30); r = 60 + 300 * seg(u, 0.5 * d, 0.8 * d)
                stroke(c, line((bx + 390, FL - 220), (bx + 390 + r * math.cos(an), FL - 220 + r * math.sin(an))), YEL, 6, 1 - seg(u, 0.6 * d, d), glow=1.0)
    elif i == 2:                                 # the bus stopped, you are still flying forward
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t, shake=8 * (1 - seg(u, 0.0, 0.3 * d))); cabin(c, t, xs=(170, 640))
        sitter(c, 640, t, a=0.4, belt=1.0, glow=False)
        sitter(c, 170, t, fly=k, fear=k)
        for j in range(4):
            stroke(c, line((170 + 260 * k - 160 - 60 * j, SEAT - 300 + 50 * j), (170 + 260 * k - 60 - 60 * j, SEAT - 300 + 50 * j)), WHITE, 4, 0.5 * k, glow=0.5)
    elif i == 3:                                 # your body moves at the same speed as the vehicle
        cam(c, 1.0, CX, 1150, t=t); dark(c); road(c, t)
        bus(c, 540, FL, 1.6, t, heads=False)
        sitter(c, 360, t, s=1.1)
        speed_bar(c, 100, 720, 60, "العربية " + ar_num(60), CYAN)
        speed_bar(c, 100, 880, 60, "جسمك " + ar_num(60), YEL)
    elif i == 4:                                 # when the bus stops, nothing stops you
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); road(c, t, speed=1 - k)
        bus(c, 540, FL, 1.6, t * (1 - k), heads=False)
        sitter(c, 360, t, s=1.1, fly=0.6 * k, fear=k)
        speed_bar(c, 100, 720, 60 * (1 - k), "العربية " + ar_num(int(60 * (1 - k))), CYAN)
        speed_bar(c, 100, 880, 60, "جسمك " + ar_num(60), YEL)
        if k > 0.95: xmark(c, 180, 720, 50, seg(u, 0.5 * d, 0.6 * d), 1.0, w=10)
    elif i == 5:                                 # a crash at sixty is like falling from the fifth floor
        k = ein(seg(u, 0.25 * d, 0.85 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(160, FL - 750, 560, FL)); fill(c, b, (24, 26, 34)); stroke(c, b, WHITE, 7, 1.0)
        for f in range(5):
            y = FL - 150 * (f + 1)
            stroke(c, line((160, y), (560, y)), DIM, 3, 0.6, glow=0)
            for m in range(2):
                w_ = skia.Path(); w_.addRect(skia.Rect.MakeLTRB(200 + 180 * m, y + 35, 340 + 180 * m, y + 115)); stroke(c, w_, CYAN, 3, 0.5, glow=0.3)
            tx(c, ar_num(f + 1), 110, y + 80, 56, YEL if f == 4 else DIM, 1.0, 1, maxw=100)
        top = FL - 640
        man(c, 700, t, y=lerp(top, FL, k), s=1.1, fear=1.0, lean=20 * k, hands=(at(700, 1, -60, -220, y=lerp(top, FL, k), s=1.1), at(700, 1, 60, -220, y=lerp(top, FL, k), s=1.1)))
        stroke(c, line((620, top), (620, FL)), YEL, 4, 0.5, glow=0.6, dash=(20, 14))
        if k >= 1: glow_blob(c, 700, FL, 200, RED, 0.6)
        gauge(c, 880, 1000, 130, 60, vmax=160)
    elif i == 6:                                 # one: wear the belt, even in the back seat
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); cabin(c, t)
        sitter(c, 950, t, a=0.6, belt=1.0, glow=False)
        sitter(c, 560, t, a=0.6, belt=1.0, glow=False)
        sitter(c, 170, t, belt=k, hands=None)
        check(c, 260, 820, 60, seg(u, 0.6 * d, 0.85 * d))
    elif i == 7:                                 # two: belt on the hip bone and the chest, not the belly
        cam(c, 1.3, CX, 1230, t=t); dark(c); floor(c, FL)
        for x, good in ((330, True), (790, False)):
            seat(c, x, color=GREEN if good else RED)
            hp = sitter(c, x, t, s=1.6)
            if good:
                sitter(c, x, t, s=1.6, belt=1.0)
                hb = point(hp, 1.6, 1, 0, 0, -4); glow_blob(c, hb[0], hb[1], 70, GREEN, 0.5)
                check(c, x + 170, 1130, 55, seg(u, 0.2 * d, 0.45 * d))
            else:
                bl = point(hp, 1.6, 1, 0, 36, -58); bk = point(hp, 1.6, 1, 0, -30, -58)
                stroke(c, line(bk, bl), BELT, 9, 1.0, glow=1.0); glow_blob(c, bl[0], bl[1], 90, RED, 0.5)
                xmark(c, x + 170, 1130, 55, seg(u, 0.5 * d, 0.75 * d), 1.0, w=12)
    elif i == 8:                                 # three: sit back, do not stand while it moves
        cam(c, 1.0, CX, 1150, t=t); cabin(c, t)
        sitter(c, 170, t, belt=1.0)
        hp = (590, FL - LEG * SS)
        lean = 14 * math.sin(t * 3.0)
        figure(c, hp, SS, t, 0.9, facing=1, lean=lean, fear=0.5, arm_len=52, hands=(point(hp, SS, 1, lean, 70, -200), None))
        xmark(c, 600, 820, 60, seg(u, 0.3 * d, 0.55 * d), 1.0, w=12)
        check(c, 170, 820, 60, seg(u, 0.1 * d, 0.3 * d))
    elif i == 9:                                 # heavy bags under the seat, not over your head
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); cabin(c, t, xs=(400,))
        sitter(c, 400, t, belt=1.0)
        stroke(c, line((260, 760), (800, 760)), WHITE, 6, 1.0)
        bx, by = lerp(560, 560, k), lerp(700, FL - 70, k)
        bg = skia.Path(); bg.addRoundRect(skia.Rect.MakeLTRB(bx - 80, by - 70, bx + 80, by + 70), 16, 16); fill(c, bg, (40, 32, 24)); stroke(c, bg, ORANGE, 6, 1.0, glow=0.6)
        stroke(c, line((bx - 30, by - 70), (bx - 30, by - 100), (bx + 30, by - 100), (bx + 30, by - 70)), ORANGE, 5, 1.0)
        if k < 0.3: xmark(c, 820, 660, 50, seg(u, 0.0, 0.1 * d), 1.0, w=10)
        else: check(c, 760, FL - 200, 60, seg(u, 0.6 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الميكروباص ماشي ستين", -1.0, px=96)
    elif i == 1: C("وفجأة… خبط", 0.0, color=RED, px=112)
    elif i == 2: C("انت لسه طاير لقدام", 0.0, color=RED, px=100)
    elif i == 3: C("جسمك ماشي بنفس سرعة العربية", 0.0, color=YEL, px=80)
    elif i == 4: C("مفيش حاجة توقفك انت", 0.0, color=RED, px=96)
    elif i == 5: C("زي ما تقع من الدور الخامس", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("البس الحزام… حتى ورا", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("على الحوض والصدر… مش على بطنك", 0.3, color=GREEN, px=76)
    elif i == 8: step(c, u, 3); C("اقعد مسنود… ما تقفش", 0.3, color=GREEN, px=96)
    elif i == 9: C("الشنط التقيلة تحت الكرسي", 0.0, color=ORANGE, px=88)


def cfg():
    return cfg_default("drive", sfx=[(when(1, 0.5), "boom", 0.18), (when(1, 0.5), "crackle", 0.12), (when(5, 0.85), "boom", 0.10), (when(6, 0.4), "click", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s30", cfg=cfg)
