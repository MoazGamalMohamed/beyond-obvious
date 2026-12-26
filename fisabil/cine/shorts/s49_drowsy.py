# -*- coding: utf-8 -*-
"""Physics of Danger daily short J49: falling asleep at the wheel. A microsleep of a few seconds goes unnoticed; at
100 km/h the car covers 100 m in 3.6 s, so 4 s asleep = over 100 m with nobody driving.
Rules: yawning and heavy eyes = pull over somewhere safe, nap about 20 minutes, an open window or loud music does not
keep you awake, share long drives.
    python fisabil/cine/shorts/s49_drowsy.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s14_jumpstart import car_side
from s37_floodroad import road, beams, RD
from s29_heatstroke import brain

SCRIPT = os.path.join(HERE, "films", "shorts", "S49_drowsy.md")
PRE = "FS-P049"; SECTION = {3, 6, 10}
SKIN = (245, 240, 232)
CSS = 0.75 * 1.16                                           # car_side scale (s 0.75 times the rig's CS)


def face(c, x, y, r, t, lid=0.0, yawn=0.0, a=1.0, tilt=0.0, red=0.0):
    """Close-up driver head: lid 0 open .. 1 shut; yawn opens the mouth; tilt nods the head (degrees)."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.drawCircle(0, 0, r, skia.Paint(AntiAlias=True, Color=col(SKIN, a)))
    stroke(c, circle(0, 0, r), WHITE, 6, a, glow=0.5)
    for sx in (-0.36, 0.36):
        ex, ey = sx * r, -0.08 * r; eh = max(2.0, 0.16 * r * (1 - lid))
        e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(ex - 0.11 * r, ey - eh, ex + 0.11 * r, ey + eh)); fill(c, e, (20, 20, 28), a)
        stroke(c, line((ex - 0.16 * r, ey - eh - 4), (ex + 0.16 * r, ey - eh - 4)), (20, 20, 28), 5, a * lid, glow=0, core=False)
    m = skia.Path(); m.addOval(skia.Rect.MakeLTRB(-0.14 * r, 0.36 * r - 0.20 * r * yawn, 0.14 * r, 0.42 * r + 0.20 * r * yawn))
    fill(c, m, (20, 20, 28), a)
    c.restore()


def cockpit(c, t, a=1.0):
    """Driver's-seat view: night road lines rushing at the windscreen + dashboard glow + steering wheel."""
    dark(c)
    for k in range(6):
        ph = (t * 1.3 + k / 6) % 1.0; y = lerp(760, 1500, ph * ph); w = lerp(6, 60, ph * ph)
        stroke(c, line((CX - w * 0.2, y), (CX + w * 0.2, y + 30 * ph)), YEL, 4 + 10 * ph, a * 0.7 * ph, glow=0.8)
    stroke(c, line((CX - 40, 760), (-200, 1600)), DIM, 4, 0.5 * a, glow=0); stroke(c, line((CX + 40, 760), (W + 200, 1600)), DIM, 4, 0.5 * a, glow=0)
    glow_blob(c, CX, 1720, 360, CYAN, 0.18 * a)


def wheel(c, x, y, r, a=1.0, ang=0.0):
    edge = lambda p, w: c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=col(BG, a)))
    edge(circle(x, y, r), 44)                               # dark edge: the wheel stays visible over the light body
    for k in range(3):
        an = math.radians(ang + 90 + k * 120); edge(line((x, y), (x + r * math.cos(an), y + r * math.sin(an))), 32)
    stroke(c, circle(x, y, r), CYAN, 18, a, glow=0.6)
    for k in range(3):
        an = math.radians(ang + 90 + k * 120)
        stroke(c, line((x, y), (x + r * math.cos(an), y + r * math.sin(an))), CYAN, 10, a, glow=0.3)
    for sx in (-1, 1):                                      # hands on the wheel
        hx, hy = x + sx * r * 0.9, y - r * 0.42
        c.drawCircle(hx, hy, 50, skia.Paint(AntiAlias=True, Color=col(BG, a))); c.drawCircle(hx, hy, 42, skia.Paint(AntiAlias=True, Color=col(SKIN, a)))


def heads(c, x, s, t, swap=0.0, sleep=0.0, n=1):
    """Heads in the side windows of car_side at x (nose +x): driver in front, passenger behind; swap trades seats."""
    fy = RD - 238 * CSS; dx, px = x + 40 * CSS, x - 120 * CSS
    if n == 1:
        face(c, dx, fy, 34, t, lid=sleep, tilt=20 * sleep); return
    xa = lerp(dx, px, swap); xb = lerp(px, dx, swap); lift = 40 * math.sin(swap * math.pi)
    face(c, xa, fy - lift, 34, t, lid=0.8 * (1 - swap) + 0.6 * swap)
    face(c, xb, fy + lift * 0.5, 34, t, lid=0.0)


def wroad(c, t):
    """The night road of J37 without the flood, extended far to both sides for the long tracking shots."""
    road(c, t, flood=0.0)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-3000, RD, 4200, H + 2000)); fill(c, p, (26, 24, 24))
    stroke(c, line((-3000, RD), (4200, RD)), DIM, 6, 1.0, glow=0.3)
    for k in range(-14, 20): stroke(c, line((k * 220 + 40, RD + 30), (k * 220 + 140, RD + 30)), DIM, 4, 0.4, glow=0)


def torso(c, x, y, r, a=1.0):
    p = skia.Path(); p.moveTo(x - 1.5 * r, y + 5.0 * r); p.quadTo(x - 1.3 * r, y + 1.1 * r, x, y + 1.0 * r)
    p.quadTo(x + 1.3 * r, y + 1.1 * r, x + 1.5 * r, y + 5.0 * r); p.close()
    fill(c, p, SKIN, a); stroke(c, p, WHITE, 6, a, glow=0.4)


def span(c, x0, x1, y, label, color=YEL, a=1.0, px=60):
    stroke(c, line((x0, y), (x1, y)), color, 6, a, glow=0.8)
    for xx in (x0, x1): stroke(c, line((xx, y - 22), (xx, y + 22)), color, 6, a, glow=0.8)
    if label: text(c, label, (x0 + x1) / 2, y - 50, px, color, a, maxw=abs(x1 - x0) + 120)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # driving at night, your eyes closing on their own
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1060, t=t); cockpit(c, t)
        lid = 0.5 * k + 0.5 * k * (0.5 + 0.5 * math.sin(t * 2.2))
        torso(c, CX, 1060, 190); face(c, CX, 1060, 190, t, lid=lid, tilt=10 * k)
        wheel(c, CX, 1520, 300)
    elif i == 1:                                 # you shut them for just four seconds
        k = seg(u, 0.05 * d, 0.95 * d)
        cam(c, 1.0, CX, 1060, t=t); cockpit(c, t, a=0.5)
        torso(c, CX - 60, 1060, 190); face(c, CX - 60, 1060, 190, t, lid=1.0, tilt=22)
        wheel(c, CX - 60, 1520, 300, ang=8 * k)
        ring(c, 850, 760, 110, k, ar_num(min(4, 1 + int(k * 4))), YEL, px=90)
    elif i == 2:                                 # and the car drove itself for over a hundred metres
        k = smooth(seg(u, 0.0, 0.95 * d))
        x = lerp(160, 1500, k)
        cam(c, 0.62, lerp(520, 1240, k), 1320, t=t); wroad(c, t)
        c.save(); c.translate(0, 26 * smooth(seg(u, 0.5 * d, d))); car_side(c, x, RD, 0.75, t); heads(c, x, 0.75, t, sleep=1.0)
        beams(c, x + 240, RD - 90); c.restore()
        span(c, 160, x, RD + 240, ar_num(100) + " متر", RED, a=seg(u, 0.2 * d, 0.4 * d), px=120)
    elif i == 3:                                 # at 100 km/h the car covers 100 metres in under four seconds (3.6 s)
        k = seg(u, 0.05 * d, 0.95 * d)
        cam(c, 0.45, 1050, 1320, t=t); wroad(c, t)
        x0 = -100; M = 18.0                      # units per metre
        x = lerp(x0, x0 + 100 * M, k)
        ring(c, 1050, 560, 300, (u % 1.0), ar_num(100) + " كيلو", CYAN, px=130)
        car_side(c, x, RD, 0.75, t); heads(c, x, 0.75, t)
        for m in (25, 50, 75, 100):              # distance posts light up as the car passes
            xm = x0 + m * M; on = smooth(seg(x, xm - 60, xm))
            stroke(c, line((xm, RD + 60), (xm, RD + 250)), YEL, 9, 0.25 + 0.75 * on, glow=0.8 * on)
            text(c, ar_num(m), xm, RD + 350, 120, YEL, 0.25 + 0.75 * on)
        span(c, x0, max(x, x0 + 1), RD + 440, "", YEL)
        text(c, ar_num(100) + " متر", x0 + 50 * M, RD + 580, 150, YEL, seg(u, 0.8 * d, 0.92 * d))
    elif i == 4:                                 # four seconds asleep = over 100 m with no driver
        cam(c, 0.45, 1050, 1320, t=t); wroad(c, t)
        x0 = -100; L = 28 * 18
        x = lerp(x0, x0 + 4 * L, smooth(seg(u, 0.0, 0.85 * d)))
        car_side(c, x, RD, 0.75, t); heads(c, x, 0.75, t, sleep=1.0)
        for j in range(4):
            span(c, x0 + j * L, x0 + (j + 1) * L, RD + 240, ar_num(j + 1), YEL, a=seg(u, (0.05 + 0.2 * j) * d, (0.15 + 0.2 * j) * d), px=130)
        span(c, x0, x0 + 4 * L, RD + 420, "+" + ar_num(100) + " متر", RED, a=seg(u, 0.7 * d, 0.8 * d), px=150)
    elif i == 5:                                 # a tired brain shuts down for seconds without you feeling it
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        off = 1.0 if (u % 1.6) > 1.1 else 0.0
        brain(c, CX, 1150, 2.0, a=1.0 - 0.75 * off, t=t)
        glow_blob(c, CX, 1100, 380, (60, 60, 90), 0.5 * off)
        face(c, CX, 1620, 90, t, lid=off, tilt=12 * off)
    elif i == 6:                                 # one: yawning and heavy eyes, park somewhere safe
        k = smooth(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 0.7, 760, 1300, t=t); wroad(c, t)
        bay = skia.Path(); bay.addRect(skia.Rect.MakeLTRB(760, RD + 4, 1260, RD + 120)); fill(c, bay, GREEN, 0.10); stroke(c, bay, GREEN, 5, 0.8)
        stroke(c, line((1320, RD), (1320, RD - 520)), DIM, 10, 1.0, glow=0.3); glow_blob(c, 1320, RD - 540, 160, YEL, 0.35)
        x = lerp(100, 960, k); y = RD + 70 * smooth(seg(u, 0.4 * d, 0.85 * d))
        car_side(c, x, y, 0.75, t)
        face(c, x + 40 * CSS, y - 238 * CSS, 34, t, lid=0.5, yawn=0.5 + 0.5 * math.sin(t * 3))
        check(c, 1010, 1000, 60, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: sleep twenty minutes before you go on
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        face(c, 420, 1250, 170, t, lid=1.0, tilt=-25)
        seat = skia.Path(); seat.moveTo(180, 1600); seat.lineTo(260, 1050); seat.quadTo(280, 1000, 330, 1010); stroke(c, seat, DIM, 20, 1.0, glow=0.3)
        ring(c, 790, 980, 140, k, ar_num(20), CYAN, px=100)
    elif i == 8:                                 # three: an open window and loud music will not wake you
        k = seg(u, 0.1 * d, 0.8 * d)
        cam(c, 1.0, CX, 1060, t=t); cockpit(c, t, a=0.6)
        torso(c, CX, 1080, 170); face(c, CX, 1080, 170, t, lid=0.55 + 0.45 * (0.5 + 0.5 * math.sin(t * 2.6)), tilt=12)
        for j in range(4):
            ph = (t * 0.8 + j / 4) % 1.0
            arrow(c, -40 + 260 * ph, 900 + 70 * j, 120 + 260 * ph, 900 + 70 * j, CYAN, 6, k * math.sin(ph * math.pi), head=18)
            nx, ny = 860 + 60 * math.sin(t * 2 + j), 1150 - 380 * ph
            c.drawCircle(nx, ny, 16, skia.Paint(AntiAlias=True, Color=col(YEL, k * math.sin(ph * math.pi))))
            stroke(c, line((nx + 14, ny), (nx + 14, ny - 60)), YEL, 5, k * math.sin(ph * math.pi), glow=0.6)
        xmark(c, CX, 700, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # and on a long trip, take turns driving with someone
        k = smooth(seg(u, 0.25 * d, 0.75 * d))
        cam(c, 1.2, 560, 1240, t=t); wroad(c, t)
        car_side(c, 520, RD, 0.75, t); heads(c, 520, 0.75, t, swap=k, n=2)
        check(c, 560, 860, 55, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("سايق بالليل… وعينك بتقفل", -1.0, px=88)
    elif i == 1: C("غمضت أربع ثواني بس", 0.0, px=100)
    elif i == 2: C("والعربية مشيت لوحدها", 0.0, color=RED, px=96)
    elif i == 3: C("١٠٠ متر في أقل من ٤ ثواني", 0.0, color=YEL, px=88)
    elif i == 4: C("أربع ثواني… من غير سواق", 0.0, color=RED, px=92)
    elif i == 5: C("المخ التعبان بيقفل ثواني", 0.0, color=YEL, px=92)
    elif i == 6: step(c, u, 1); C("اركن في مكان أمان", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("نام عشرين دقيقة", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("الشباك والأغاني ما بيصحوكش", 0.3, color=GREEN, px=84)
    elif i == 9: C("بدل السواقة مع حد", 0.0, color=CYAN, px=100)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.9), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s49", cfg=cfg)
