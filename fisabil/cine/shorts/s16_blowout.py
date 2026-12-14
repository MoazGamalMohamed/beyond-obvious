# -*- coding: utf-8 -*-
"""Physics of Danger daily short J16: a tyre blows at speed. Hold the wheel straight, ease off, no hard braking.
    python fisabil/cine/shorts/s16_blowout.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
import neon_j07 as J7

SCRIPT = os.path.join(HERE, "films", "shorts", "S16_tyre_blowout.md")
PRE = "FS-P016"; SECTION = {3, 6, 10}
RX0, RX1 = 240, 840                                        # road edges in the top view
_R = np.random.default_rng(16).random((60, 4))


def road_top(c, t, speed=1.0, a=1.0, shoulder=True):
    dark(c)
    c.drawRect(skia.Rect.MakeLTRB(RX0, -200, RX1, H + 200), skia.Paint(Color=col((22, 23, 30), a)))
    for x in (RX0, RX1): stroke(c, line((x, -200), (x, H + 200)), WHITE, 6, a, glow=0.5)
    off = (t * 900 * speed) % 200
    for k in range(-1, 12): stroke(c, line((CX, k * 200 + off), (CX, k * 200 + off + 110)), YEL, 7, a, glow=0.8)
    if shoulder:
        c.drawRect(skia.Rect.MakeLTRB(RX1, -200, W + 200, H + 200), skia.Paint(Color=col((34, 30, 22), a)))
        for k in range(-1, 12): stroke(c, line((RX1 + 30, k * 200 + off), (RX1 + 60, k * 200 + off + 40)), DIM, 3, 0.6 * a, glow=0)

def car_up(c, x, y, ang, t, a=1.0, flat=0.0, haz=0.0, s=1.3):
    """Top view, nose up when ang = 0 (degrees, clockwise). flat lights the rear right tyre red."""
    c.save(); c.translate(x, y); c.rotate(ang - 90); J7.car_top(c, 0, 0, 0, a, s=s)
    c.scale(s, s)
    for wx, wy in ((110, -88), (110, 88), (-110, -88), (-110, 88)):
        fl = flat if (wx < 0 and wy > 0) else 0.0
        r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(wx - 34, wy - 14 + (6 * fl if wy > 0 else 0), wx + 34, wy + 14), 6, 6)
        fill(c, r, RED if fl > 0.5 else (60, 60, 70), a); stroke(c, r, RED if fl > 0.5 else WHITE, 4, a, glow=fl)
    if haz > 0 and math.sin(t * 2 * math.pi * 1.6) > 0:
        for hx, hy in ((170, -60), (170, 60), (-170, -60), (-170, 60)): glow_blob(c, hx, hy, 60, ORANGE, 0.8 * haz * a)
    c.restore()

def shreds(c, x, y, t, k, a=1.0):
    if k <= 0: return
    glow_blob(c, x, y, 220 * k, ORANGE, 0.5 * (1 - k) * a)
    for j in range(14):
        q = _R[j]; an = q[0] * 2 * math.pi; v = 360 * k * (0.5 + q[1])
        xx, yy = x + v * math.cos(an), y + v * math.sin(an)
        stroke(c, line((xx, yy), (xx + 26 * math.cos(an + 1), yy + 26 * math.sin(an + 1))), WHITE, 7, a * (1 - k), glow=0.5)

def cabin_v(c, t, **kw):
    """The film-7 cabin (driver facing right) fitted to the vertical frame."""
    c.save(); c.translate(CX, 1150); c.scale(1.0, 1.0); c.translate(-910, -570)
    r = J7.cabin(c, t, **kw); c.restore(); return r

def V(p): return (p[0] - 910 + CX, p[1] - 570 + 1150)        # cabin coords -> screen

def side_scene(c, t, speed, a=1.0, burst=0.0, tilt=0.0):
    dark(c); sky(c, t, 0.5); floor(c, FL)
    off = (t * 1400 * speed) % 300
    for k in range(-1, 6): stroke(c, line((k * 300 - off, FL + 30), (k * 300 - off + 140, FL + 30)), YEL, 6, a, glow=0.6)
    for k in range(6):
        ph = (t * 2.5 + k / 6) % 1.0
        stroke(c, line((W - ph * 1400, 1100 + 50 * k), (W - ph * 1400 - 160, 1100 + 50 * k)), WHITE, 4, 0.5 * (1 - ph), glow=0.4, core=False)
    c.save(); c.translate(CX, FL); c.rotate(tilt); c.scale(0.62, 0.62); c.translate(0, -G)
    N.car(c, 0, t, spin=-t * 30 * speed, occupant=True, fear=burst)
    c.restore()
    if burst > 0:
        rx, ry, rr = CX - 0.62 * 205 * N.CS, FL - 0.62 * 58 * N.CS, 0.62 * 60 * N.CS
        stroke(c, circle(rx, ry, rr), RED, 10, a * burst, glow=1.4)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # 120 km/h... BANG, the rear tyre bursts
        b = 0.6 * d; kb = seg(u, b, b + 0.5)
        cam(c, 1.25, CX, 1240, t=t, shake=10 * kb * (1 - kb) * 4)
        side_scene(c, t, 1.0, burst=1.0 if u > b else 0.0, tilt=-1.5 * (u > b))
        shreds(c, CX - 205 * 0.62 * N.CS, FL - 30, t, kb)
        J7.gauge(c, CX, 1000, 150, 120)
    elif i == 1:                                 # top view: the car pulls to one side
        k = smooth(seg(u, 0.1 * d, d))
        cam(c, 1.0, CX, 960, t=t); road_top(c, t)
        car_up(c, lerp(690, 760, k), 1250, lerp(0, 14, k), t, flat=1.0)
        arrow(c, 820, 1100, 960, 1000, RED, 9, seg(u, 0.2 * d, 0.4 * d), head=28)
    elif i == 2:                                 # your foot heads for the brake
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 960, t=t)
        pe, kn, he = J7.PEDAL, J7.GEAR_KNOB, None
        cabin_v(c, t, speed=1.0, fear=1.0, press=0.0, feet=((lerp(J7.PEDAL[0] - 80, J7.PEDAL[0] - 20, k), lerp(J7.PEDAL[1] + 20, J7.PEDAL[1] - 30, k)), (J7.PEDAL[0] - 70, 896)))
        p = V(J7.PEDAL); glow_blob(c, p[0], p[1] - 30, 110, RED, 0.5 * k); tx(c, "فرامل", p[0] + 40, p[1] + 110, 54, RED, k, 1, maxw=300)
    elif i == 3:                                 # the flat tyre drags its corner back: the car turns toward it
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 960, t=t); road_top(c, t, 0.6)
        car_up(c, 600, 1150, lerp(0, 18, k), t, flat=1.0, s=2.0)
        wx, wy = 600 + 2.0 * 88, 1150 + 2.0 * 110
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0
            arrow(c, wx, wy - 40 + 100 * ph, wx, wy + 60 + 100 * ph, RED, 8, math.sin(ph * math.pi), head=24)
        ring(c, wx, wy, 90, 1.0, "", RED, 1.0)
    elif i == 4:                                 # hard braking throws the weight forward onto that side
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.25, CX, 1240, t=t)
        side_scene(c, t, lerp(1.0, 0.6, k), burst=1.0, tilt=lerp(0, 4, k))
        cx_ = CX - 60; arrow(c, cx_ - 160, 1240, cx_ + 160, 1300, RED, 12, k, head=36)
        tx(c, "وزن", cx_, 1160, 70, RED, k, 1, maxw=200)
    elif i == 5:                                 # ...and the car spins
        k = seg(u, 0.05 * d, d)
        cam(c, 1.0, CX, 960, t=t); road_top(c, t, 0.4 * (1 - k))
        car_up(c, lerp(560, 720, smooth(k)), lerp(1250, 1050, smooth(k)), 30 + 520 * eout(k), t, flat=1.0, s=1.6)
        for j in range(3):
            p = skia.Path(); r = 260 + 40 * j; p.addArc(skia.Rect.MakeLTRB(640 - r, 1150 - r, 640 + r, 1150 + r), t * 200 + j * 120, 70)
            stroke(c, p, RED, 6, 0.6 * (1 - seg(k, 0.8, 1.0)), glow=1.0)
    elif i == 6:                                 # one: both hands on the wheel, keep it straight
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 960, t=t)
        g = J7.GRIP; g2 = (g[0] + 28, g[1] + 190)
        cabin_v(c, t, speed=0.9, fear=0.3 * (1 - k), hands=(mix((g[0] - 120, g[1] + 200), g, k), mix((g[0] - 140, g[1] + 260), g2, k)))
        ww = V(J7.WHL); glow_blob(c, ww[0], ww[1], 160, GREEN, 0.4 * k)
        arrow(c, 920, 560, 920, 430, GREEN, 10, k, head=30)
    elif i == 7:                                 # two: ease off the accelerator, let it slow by itself
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 960, t=t)
        pe = J7.PEDAL
        cabin_v(c, t, speed=lerp(1.0, 0.4, k), press=lerp(0.6, 0.0, k), hands=(J7.GRIP, (J7.GRIP[0] + 28, J7.GRIP[1] + 190)))
        p = V(pe); tx(c, "بنزين", p[0] + 40, p[1] + 110, 54, YEL, 1.0, 1, maxw=300)
        J7.gauge(c, 260, 1680, 130, lerp(120, 60, k))
    elif i == 8:                                 # three: hazards on, gentle brake once slow
        w = 0.4 * d; k = smooth(seg(u, 0.05 * d, w)); b = smooth(seg(u, w + 0.2, d - 0.2))
        cam(c, 1.0, CX, 960, t=t)
        hz = J7.HAZ
        cabin_v(c, t, speed=lerp(0.4, 0.15, b), press=0.3 * b, haz=1.0 if u > w else 0.0,
                hands=(J7.GRIP, mix((J7.GRIP[0] + 28, J7.GRIP[1] + 190), (hz[0] - 6, hz[1] + 10), k * (1 - smooth(seg(u, w, w + 0.4))))))
        J7.gauge(c, 260, 1680, 130, lerp(60, 30, b))
    elif i == 9:                                 # pull right off the road
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.0, CX, 960, t=t); road_top(c, t, 0.3 * (1 - k))
        x = lerp(690, 960, k); ang = 26 * math.sin(math.pi * k)
        car_up(c, x, 1250, ang, t, flat=1.0, haz=1.0)
        check(c, 300, 1500, 80, seg(u, 0.85 * d, d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("١٢٠ كم/س… والكوتش فرقع", -1.0, px=88)
    elif i == 1: C("بتشد ناحية واحدة", 0.0, color=RED, px=100)
    elif i == 2: C("ورجلك رايحة على الفرامل", 0.0, color=RED, px=90)
    elif i == 3: C("الكوتش الفاضي بيشدها", 0.0, color=WHITE, px=96)
    elif i == 4: C("الفرامل الجامدة = وزن على الناحية دي", 0.0, color=RED, px=72)
    elif i == 5: C("وتلف حوالين نفسها", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("الإيدين الاتنين… مستقيمة", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("شيل رجلك بالراحة", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("نور الانتظار… وفرامل خفيفة", 0.3, color=ORANGE, px=84)
    elif i == 9: C("اطلع على جنب الطريق", 0.3, color=GREEN, px=96)


def cfg():
    return cfg_default("drive", sfx=[(when(0, 0.6), "boom", 0.2), (when(0, 0.6), "crackle", 0.12), (when(5, 0.05), "whoosh", 0.14),
                                      (when(5, 0.4), "whoosh", 0.10), (when(8, 0.4), "tick", 0.1), (when(8, 0.55), "tick", 0.1),
                                      (when(8, 0.7), "tick", 0.1), (when(8, 0.85), "tick", 0.1), (when(9, 0.2), "tick", 0.1), (when(9, 0.5), "tick", 0.1)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s16", cfg=cfg)
