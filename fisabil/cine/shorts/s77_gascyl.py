# -*- coding: utf-8 -*-
"""Physics of Danger daily short J77: a gas cylinder left in a closed car in the sun. The cylinder holds liquefied gas
under pressure with a vapour space on top; as it heats, the vapour pressure rises steeply and the liquid expands,
shrinking the vapour space; the relief valve then vents gas into the closed car, and a cylinder heated with no room
left can rupture.
Rules: never leave a cylinder in a closed car in the sun; carry it upright with the windows open and go straight there;
at home keep it in the shade with air around it; if you smell gas, no flame or switch, open up and move away.
    python fisabil/cine/shorts/s77_gascyl.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s14_jumpstart import car_side
from s08_hotcar import thermo
from s10_pressure import gauge

SCRIPT = os.path.join(HERE, "films", "shorts", "S77_gas_cylinder_sun.md")
PRE = "FS-P077"; SECTION = {3, 6, 10}
SUN = (255, 210, 90); HOT = (255, 120, 60); GAS = (190, 230, 160)
CYLC = (90, 150, 230)
SX, SY = 820, FL - 560                                      # the sun
_R = np.random.default_rng(77).random((60, 4))


def sky(c, t, a=1.0):
    dark(c); floor(c)
    glow_blob(c, SX, SY, 260, SUN, 0.5 * a); fill(c, circle(SX, SY, 70), SUN, a)
    for j in range(8):
        an = 6.283 * j / 8 + t * 0.2
        stroke(c, line((SX + 95 * math.cos(an), SY + 95 * math.sin(an)), (SX + 140 * math.cos(an), SY + 140 * math.sin(an))), SUN, 5, 0.7 * a, glow=0.6)


def cyl(c, x, y, s=1.0, ang=0.0, a=1.0, hot=0.0):
    """Butane cylinder (bottom centre at x, y), turned about its bottom; hot = orange glow."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-80, -260, 80, 0), 60, 40); fill(c, b, (30, 40, 70), a); stroke(c, b, CYLC, 6, a, glow=0.5)
    ft = skia.Path(); ft.addRect(skia.Rect.MakeLTRB(-70, -10, 70, 6)); stroke(c, ft, CYLC, 5, a)
    vl = skia.Path(); vl.addRect(skia.Rect.MakeLTRB(-16, -300, 16, -260)); fill(c, vl, (180, 180, 190), a)
    hd = skia.Path(); hd.addArc(skia.Rect.MakeLTRB(-60, -360, 60, -250), 180, 180); stroke(c, hd, CYLC, 6, a)
    if hot > 0.01: glow_blob(c, 0, -130, 160, HOT, 0.45 * hot * a)
    c.restore()


def hiss(c, x, y, t, k, a=1.0, dirn=1):
    if k <= 0.01: return
    for j in range(6):
        q = _R[j]; ph = (t * 2.2 + q[0]) % 1.0
        glow_blob(c, x + dirn * 160 * ph, y - 40 * ph + 20 * math.sin(t * 9 + j), 16 + 40 * ph, GAS, 0.45 * k * a * (1 - ph))
    for j in range(3):
        ar = skia.Path(); r = 30 + 25 * j; ar.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -40 if dirn > 0 else 140, 80)
        stroke(c, ar, WHITE, 3, k * a * (0.5 + 0.5 * math.sin(t * 20 + j)), glow=0.5)


def trunk_cut(c, t, x=520, heat=0.0, a=1.0):
    """Car side view with the boot cut away to show the cylinder lying inside."""
    car_side(c, x, FL, 0.62, t, 1, lights=0.0)
    bx0, bx1, by0, by1 = x - 255, x - 95, FL - 200, FL - 110
    bt = skia.Path(); bt.addRoundRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1), 10, 10); fill(c, bt, (40, 20, 14), 0.85 * a); stroke(c, bt, YEL, 4, a, glow=0.4)
    if heat > 0.01: glow_blob(c, (bx0 + bx1) / 2, (by0 + by1) / 2, 200, HOT, 0.35 * heat * a)
    cyl(c, bx0 + 14, by1 - 45, 0.27, ang=90, a=a, hot=heat)
    return (bx0 + 14 + 0.27 * 330, by1 - 45)


def cutaway(c, t, level=0.8, press=0.5, heat=0.0, vent=0.0, a=1.0):
    """Big cylinder cut-away: liquid at the bottom, vapour on top, pressure arrows on the walls."""
    x0, x1, y0, y1 = 300, 780, 760, 1560
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 140, 80); fill(c, b, (24, 28, 44), a); stroke(c, b, CYLC, 8, a, glow=0.5)
    ly = lerp(y1 - 20, y0 + 60, level)
    c.save(); c.clipPath(b, doAntiAlias=True)
    lq = skia.Path(); lq.addRect(skia.Rect.MakeLTRB(x0, ly, x1, y1)); fill(c, lq, lerp_c(CYLC, HOT, heat), 0.45 * a)
    p = skia.Path(); p.moveTo(x0, ly)
    for m in range(1, 41): p.lineTo(lerp(x0, x1, m / 40), ly + 6 * math.sin(m * 0.7 + t * 4))
    stroke(c, p, WHITE, 4, a, glow=0.4)
    for j in range(14):
        q = _R[j]; ph = (t * (0.5 + q[0] * (0.5 + 2 * heat)) + q[1]) % 1.0
        fill(c, circle(lerp(x0 + 40, x1 - 40, q[2]), lerp(y0 + 20, ly - 10, ph), 6), GAS, a * 0.8)
    c.restore()
    n = int(3 + 4 * press)
    for j in range(n):
        yy = lerp(y0 + 120, y1 - 120, j / max(1, n - 1))
        arrow(c, x0 + 90, yy, x0 + 20, yy, YEL, 4 + 6 * press, a * press, head=14 + 8 * press)
        arrow(c, x1 - 90, yy, x1 - 20, yy, YEL, 4 + 6 * press, a * press, head=14 + 8 * press)
    vl = skia.Path(); vl.addRect(skia.Rect.MakeLTRB(510, y0 - 70, 570, y0)); fill(c, vl, (180, 180, 190), a)
    if vent > 0.01: hiss(c, 570, y0 - 50, t, vent, a)


def lerp_c(p, q, k): return tuple(int(lerp(p[m], q[m], clamp(k))) for m in range(3))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you bought the gas cylinder and left it in the car boot in the sun
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.25, 1.4, k), 520, FL - 330, t=t); sky(c, t)
        trunk_cut(c, t)
    elif i == 1:                                 # and went off to run your errands
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.2, 540, FL - 380, t=t); sky(c, t)
        trunk_cut(c, t, heat=0.4 * k)
        x = lerp(820, 1200, k)
        man(c, x, t, facing=1, walk=0.8, gaze=0.2)
    elif i == 2:                                 # and the cylinder got hot and started to hiss
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 2.2, 360, FL - 170, t=t, shake=0.3 * k); sky(c, t)
        vp = trunk_cut(c, t, heat=1.0)
        hiss(c, vp[0] + 10, vp[1] - 4, t, k)
        glow_blob(c, 540, 960, 900, RED, 0.1 * k * (0.6 + 0.4 * math.sin(t * 6)))
    elif i == 3:                                 # inside the cylinder the gas has turned to liquid under pressure
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        cutaway(c, t, level=0.75, press=0.5 * k)
    elif i == 4:                                 # with the heat the liquid expands and the pressure climbs fast
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        cutaway(c, t, level=lerp(0.75, 0.95, k), press=lerp(0.5, 1.0, k), heat=k)
        thermo(c, 900, 1500, lerp(0.3, 0.95, k), colr=RED, h=360)
        gauge(c, 160, 900, 90, lerp(0.4, 1.0, k))
    elif i == 5:                                 # gas escapes from the valve, or the cylinder bursts, and the car's shut on it
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.2, 540, FL - 380, t=t, shake=0.6 * seg(u, 0.6 * d, 0.75 * d)); sky(c, t)
        vp = trunk_cut(c, t, heat=1.0)
        hiss(c, vp[0] + 10, vp[1] - 4, t, 1.0)
        for j in range(16):
            q = _R[j + 20]
            glow_blob(c, lerp(180, 900, q[0]), lerp(FL - 420, FL - 140, q[1]), 40 + 40 * q[2], GAS, 0.18 * k)
        glow_blob(c, vp[0], vp[1], 400, HOT, 0.5 * seg(u, 0.6 * d, 0.7 * d) * (1 - seg(u, 0.75 * d, 0.95 * d)))
    elif i == 6:                                 # one: never leave the cylinder in a closed car in the sun
        cam(c, 1.2, 540, FL - 380, t=t); sky(c, t)
        trunk_cut(c, t, heat=0.6)
        xmark(c, 380, FL - 560, 60, seg(u, 0.3 * d, 0.55 * d))
    elif i == 7:                                 # two: carry it upright, windows open, and go straight home
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, 540, FL - 380, t=t); dark(c); floor(c)
        x = lerp(420, 640, k)
        cyl(c, x - 120, FL - 110, 0.3)
        car_side(c, x, FL, 0.62, t, 1, lights=1.0)
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0
            arrow(c, x - 30 - 200 * ph, FL - 300 + 20 * j, x - 90 - 200 * ph, FL - 300 + 20 * j, CYAN, 4, 0.8 * (1 - ph), head=12)
        arrow(c, 120, FL + 120, 960, FL + 120, GREEN, 8, k, head=26)
        check(c, 540, FL - 640, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: at home, keep it in the shade, somewhere with air
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, 540, FL - 400, t=t); dark(c); floor(c)
        roof = skia.Path(); roof.moveTo(180, FL - 620); roof.lineTo(900, FL - 620); stroke(c, roof, WHITE, 8, 1.0)
        sh = skia.Path(); sh.moveTo(180, FL - 620); sh.lineTo(900, FL - 620); sh.lineTo(900, FL); sh.lineTo(180, FL); sh.close(); fill(c, sh, (10, 14, 26), 0.6)
        for x in (300, 520, 740): stroke(c, line((x, FL - 620), (x, FL - 560)), DIM, 4, 1.0, glow=0)
        cyl(c, 540, FL, 0.9)
        for j in range(4):
            ph = (t * 0.6 + j / 4) % 1.0
            arrow(c, lerp(80, 1000, ph), FL - 380 + 40 * j, lerp(80, 1000, ph) + 80, FL - 380 + 40 * j, CYAN, 4, k * (1 - abs(ph - 0.5) * 2), head=14)
        check(c, 540, FL - 760, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # if you smell gas, don't light anything, open up and get away
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); k2 = smooth(seg(u, 0.5 * d, 0.9 * d))
        cam(c, 1.0, 540, FL - 400, t=t); dark(c); floor(c)
        win = skia.Path(); win.addRect(skia.Rect.MakeLTRB(120, FL - 760, 120 + 260 * (1 - 0.6 * k2), FL - 420)); stroke(c, win, WHITE, 6, 1.0)
        for j in range(10):
            q = _R[j + 30]
            glow_blob(c, lerp(200, 900, q[0]), lerp(FL - 700, FL - 200, q[1]), 50, GAS, 0.2 * (1 - k2))
        x = lerp(560, 960, k2)
        lx, ly = x - 70, FL - 330
        man(c, x, t, facing=-1 if k2 < 0.1 else 1, gaze=0.3, walk=0.7 * (0.05 < k2 < 0.98), hands=(None, (lx, ly)) if k2 < 0.1 else (None, None))
        if k2 < 0.1:
            lt = skia.Path(); lt.addRoundRect(skia.Rect.MakeLTRB(lx - 18, ly - 30, lx + 18, ly + 30), 6, 6); fill(c, lt, (200, 60, 60), 1.0)
            xmark(c, lx, ly - 120, 40, seg(u, 0.1 * d, 0.3 * d))
        check(c, 540, FL - 860, 40, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الأنبوبة في شنطة العربية… في الشمس", -1.0, color=YEL, px=74)
    elif i == 1: C("وطلعت تخلص مشاويرك", 0.0, px=94)
    elif i == 2: C("الأنبوبة سخنت… وبدأت تصفّر", 0.0, color=RED, px=84)
    elif i == 3: C("الغاز جواها سايل تحت ضغط", 0.0, color=CYAN, px=86)
    elif i == 4: C("السخونية… السايل يتمدد والضغط يعلى", 0.0, color=RED, px=70)
    elif i == 5: C("الغاز يطلع… أو الأنبوبة تنفجر", 0.0, color=RED, px=82)
    elif i == 6: step(c, u, 1); C("عمرك ما تسيبها في عربية مقفولة", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 2); C("واقفة… والشبابيك مفتوحة… وروّح", 0.3, color=GREEN, px=76)
    elif i == 8: step(c, u, 3); C("في الضل… في مكان فيه هوا", 0.3, color=GREEN, px=86)
    elif i == 9: C("شميت غاز؟ ما تولعش… افتح وابعد", 0.0, color=CYAN, px=76)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.15), "alarm", 0.04), (when(5, 0.62), "boom", 0.09), (when(6, 0.4), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s77", cfg=cfg)
