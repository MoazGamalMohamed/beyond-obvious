# -*- coding: utf-8 -*-
"""Physics of Danger daily short J111: a lawn mower throws stones. The blade spins at about 3000 rpm; a ~50 cm blade
then has a tip speed near 80-90 m/s (about 300 km/h; ANSI B71.1 caps it at 19,000 ft/min, about 350 km/h). A pebble
hit by the tip leaves at a speed comparable to a slow bullet and can fly in any direction, tens of metres. Children
indoors while mowing, clear stones and toys from the lawn first, never carry a child on a ride-on mower (American
Academy of Pediatrics / AAOS lawn-mower safety).
    python fisabil/cine/shorts/s111_lawn_mower.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S111_lawn_mower.md")
PRE = "FS-P111"; SECTION = {3, 6, 10}
LAWN = (30, 80, 44)
MX = 620                                                   # mower centre (side view)
KX = 940                                                   # child (side view)
KS2 = 1.7
TV = (540, 1200)                                           # blade hub (top view)
BR = 300                                                   # blade radius on screen (top view)


def lawn(c, t, a=1.0):
    dark(c); sky(c, t, 0.5)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-300, FL, 1400, 2400)); fill(c, g, LAWN, a)
    stroke(c, line((-300, FL), (1400, FL)), GREEN, 5, a, glow=0.5)
    for j in range(40):
        q = RND[j]; x = -100 + 1300 * q[0]
        stroke(c, line((x, FL), (x + 8 * math.sin(t * 2 + j), FL - 22 - 14 * q[1])), GREEN, 3, 0.6 * a, glow=0)


def mower(c, x, t, a=1.0, color=WHITE):
    dk = skia.Path(); dk.moveTo(x - 140, FL - 40); dk.lineTo(x - 120, FL - 120); dk.lineTo(x + 120, FL - 120); dk.lineTo(x + 150, FL - 40); dk.close()
    fill(c, dk, (60, 66, 80), a); stroke(c, dk, color, 6, a, glow=0.5)
    eg = skia.Path(); eg.addRoundRect(skia.Rect.MakeLTRB(x - 60, FL - 190, x + 60, FL - 120), 14, 14); fill(c, eg, (40, 44, 56), a); stroke(c, eg, ORANGE, 5, a, glow=0.5)
    for wx in (x - 100, x + 110):
        stroke(c, circle(wx, FL - 28, 28), color, 6, a, glow=0.4)
        an = t * 12; stroke(c, line((wx, FL - 28), (wx + 22 * math.cos(an), FL - 28 + 22 * math.sin(an))), color, 4, a)
    stroke(c, line((x - 110, FL - 110), (x - 260, FL - 330)), color, 9, a, glow=0.4)
    stroke(c, line((x - 280, FL - 330), (x - 240, FL - 330)), color, 12, a, glow=0.4)
    return (x - 260, FL - 330)


def pusher(c, t, x=MX, a=1.0, **kw):
    hd = mower(c, x, t, a)
    man(c, x - 360, t, a, facing=1, lean=10, hands=(hd, (hd[0] + 10, hd[1] + 6)), feet=((x - 400, FL), (x - 320, FL)), **kw)


def top_blade(c, t, a=1.0, spin=1.0, trail=0.0, color=WHITE):
    x, y = TV
    stroke(c, circle(x, y, BR + 50), color, 6, a, glow=0.5)
    fill(c, circle(x, y, BR + 46), (40, 44, 56), 0.7 * a)
    an = t * 20 * spin
    for k in range(6):
        aa = an - 0.12 * k * spin
        stroke(c, line((x - BR * math.cos(aa), y - BR * math.sin(aa)), (x + BR * math.cos(aa), y + BR * math.sin(aa))), color, 22 if k == 0 else 14, a * (1.0 if k == 0 else 0.12), glow=0.6 if k == 0 else 0)
    fill(c, circle(x, y, 34), ORANGE, a)
    if trail > 0:
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - BR, y - BR, x + BR, y + BR), math.degrees(an) - 120, 120)
        stroke(c, p, RED, 12, trail * a, glow=1.0)
        fill(c, circle(x + BR * math.cos(an), y + BR * math.sin(an), 16), RED, trail * a)
    return an


def stone(c, x, y, a=1.0, r=16, color=(170, 170, 180)):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - r, y - r * 0.75, x + r, y + r * 0.75)); fill(c, p, color, a); stroke(c, p, WHITE, 3, a, glow=0.3)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you're mowing the lawn, and your son is playing next to you
        cam(c, 1.0, CX, 1150, t=t); lawn(c, t)
        pusher(c, t, x=MX + 20 * math.sin(t * 1.2))
        kid(c, (KX, FL - 46 * KS2), KS2, t, f=-1, hands=((KX - 50, FL - 120), None), gaze=-0.6)
        fill(c, circle(KX - 70, FL - 30, 30), YEL, 1.0)
    elif i == 1:                                 # and the mower threw a small stone... into his eye
        cam(c, 1.0, CX, 1150, t=t); lawn(c, t)
        pusher(c, t)
        k = seg(u, 0.15 * d, 0.45 * d)
        r = kid(c, (KX, FL - 46 * KS2), KS2, t, f=-1, fear=seg(u, 0.45 * d, 0.6 * d), lean=-12 * seg(u, 0.45 * d, 0.6 * d))
        hx, hy = r["head"]
        sx, sy = lerp(MX + 150, hx - 20, k), lerp(FL - 60, hy + 10, k) - 60 * math.sin(math.pi * k)
        if k < 1: stone(c, sx, sy); speed_lines(c, sy - 30, sy + 30, t, a=0.6 * k, n=4)
        f = seg(u, 0.45 * d, 0.55 * d) * (1 - seg(u, 0.7 * d, d))
        glow_blob(c, hx - 20, hy + 10, 140, RED, 0.7 * f)
    elif i == 2:                                 # the blade spins very fast
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        top_blade(c, t)
        label(c, "السكينة", TV[0], TV[1] + BR + 130, 64, WHITE, 1.0)
    elif i == 3:                                 # its tip runs about three hundred kilometres an hour
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        top_blade(c, t, trail=seg(u, 0.1 * d, 0.3 * d))
        label(c, "٣٠٠ كيلو في الساعة", CX, TV[1] + BR + 140, 80, RED, seg(u, 0.3 * d, 0.5 * d))
    elif i == 4:                                 # any stone it hits leaves like a bullet
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        an = top_blade(c, t, trail=0.6)
        k = seg(u, 0.2 * d, 0.7 * d)
        sx = lerp(TV[0] + BR + 40, 1300, k); sy = TV[1] - 40
        if k <= 0: stone(c, TV[0] + BR - 10, TV[1] - 40, r=22)
        else:
            stone(c, sx, sy, r=22); speed_lines(c, sy - 40, sy + 40, t, a=1.0, n=5)
        label(c, "زي الرصاصة", CX, TV[1] + BR + 140, 74, RED, seg(u, 0.45 * d, 0.6 * d))
    elif i == 5:                                 # the stone can go any way, to a long distance
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-200, 500, 1300, 2200)); fill(c, g, LAWN, 1.0)
        hub = (CX, 1250)
        stroke(c, circle(hub[0], hub[1], 70), WHITE, 6, 1.0, glow=0.5)
        for j in range(8):
            an = j * math.pi / 4 + 0.3
            k = seg(u, (0.05 + 0.06 * j) * d, (0.45 + 0.06 * j) * d)
            x, y = hub[0] + lerp(80, 480, k) * math.cos(an), hub[1] + lerp(80, 560, k) * math.sin(an)
            if k > 0: stroke(c, line((hub[0] + 80 * math.cos(an), hub[1] + 80 * math.sin(an)), (x, y)), RED, 4, 0.6, glow=0.6, dash=(14, 10)); stone(c, x, y, r=18)
    elif i == 6:                                 # one: the kids inside the house while you mow
        cam(c, 0.85, CX, 1150, t=t); lawn(c, t)
        house(c, 870, FL, w=340, h=360)
        wn = skia.Path(); wn.addRect(skia.Rect.MakeLTRB(760, FL - 300, 860, FL - 200)); fill(c, wn, (80, 70, 40), 1.0); stroke(c, wn, YEL, 5, 1.0, glow=0.6)
        fill(c, circle(810, FL - 240, 28), WHITE, 1.0)
        pusher(c, t, x=480 + 20 * math.sin(t * 1.2))
        check(c, 820, 1720, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: pick up the stones and things from the lawn first
        cam(c, 1.0, CX, 1150, t=t); lawn(c, t)
        mower(c, 150, t, 0.5)
        k = seg(u, 0.1 * d, 0.8 * d)
        bk = skia.Path(); bk.moveTo(820, FL - 160); bk.lineTo(840, FL); bk.lineTo(960, FL); bk.lineTo(980, FL - 160); bk.close()
        fill(c, bk, (50, 60, 80), 1.0); stroke(c, bk, CYAN, 6, 1.0, glow=0.5)
        pts = [(420, FL - 10), (540, FL - 14), (640, FL - 8), (720, FL - 12)]
        for j, (x, y) in enumerate(pts):
            q = seg(k, j / 4, (j + 1) / 4)
            if q < 1: stone(c, lerp(x, 900, q), lerp(y, FL - 190, q) - 120 * math.sin(math.pi * q))
        man(c, 640, t, facing=1, lean=35, hands=((lerp(420, 760, k), FL - 20), (lerp(430, 770, k), FL - 30)))
        check(c, 300, 1750, 55, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: never carry a child with you on the mower
        cam(c, 0.9, CX, 1150, t=t); lawn(c, t)
        rx = 520
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(rx - 260, FL - 220, rx + 260, FL - 60), 20, 20); fill(c, b, (60, 66, 80), 1.0); stroke(c, b, RED, 6, 1.0, glow=0.5)
        for wx, wr in ((rx - 180, 70), (rx + 190, 50)): stroke(c, circle(wx, FL - wr, wr), WHITE, 8, 1.0, glow=0.4)
        stroke(c, line((rx + 120, FL - 220), (rx + 200, FL - 400)), WHITE, 8, 1.0)
        man(c, rx - 60, t, y=FL - 220, s=1.6, facing=1, hands=((rx + 190, FL - 400), None), feet=((rx + 60, FL - 120), (rx + 80, FL - 120)), knee=(1, 1))
        kid(c, (rx + 10, FL - 300), 1.3, t, f=1, fear=0.5)
        xmark(c, rx + 330, FL - 560, 80, seg(u, 0.3 * d, 0.5 * d), 1.0, w=16)
    elif i == 9:                                 # a small stone... at the speed of a bullet
        z = lerp(1.0, 2.2, smooth(seg(u, 0.0, d)))
        cam(c, z, CX, 1150, t=t); dark(c)
        stone(c, CX, 1150, r=30, color=(190, 190, 200)); speed_lines(c, 1100, 1200, t, a=0.8, n=6)
        glow_blob(c, CX, 1150, 120, RED, 0.3 + 0.1 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بتقص النجيلة، وابنك جنبك", -1.0, px=92)
    elif i == 1: C("رمت حجر صغير… في عينه", 0.0, color=RED, px=94)
    elif i == 2: C("السكينة بتلف بسرعة كبيرة أوي", 0.0, color=YEL, px=84)
    elif i == 3: C("طرفها حوالي ٣٠٠ كيلو في الساعة", 0.0, color=RED, px=82)
    elif i == 4: C("أي حجر بيطلع زي الرصاصة", 0.0, color=RED, px=90)
    elif i == 5: C("لأي ناحية، لمسافة بعيدة", 0.0, color=ORANGE, px=92)
    elif i == 6: step(c, u, 1); C("العيال جوه البيت وانت بتقص", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("لم الحجارة من النجيلة الأول", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("عمرك ما تركب عيل معاك", 0.3, color=GREEN, px=90)
    elif i == 9: C("حجر صغير… بسرعة رصاصة", 0.0, color=RED, px=94)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.45), "drop", 0.10), (when(4, 0.25), "whoosh", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s111", cfg=cfg)
