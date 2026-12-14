# -*- coding: utf-8 -*-
"""Physics of Danger daily short J24: aquaplaning. A wedge of water lifts the tyre; ease off, wheel straight, no hard brakes.
    python fisabil/cine/shorts/s24_aquaplane.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
import neon_j07 as J7
from s16_blowout import road_top, car_up, cabin_v, V

SCRIPT = os.path.join(HERE, "films", "shorts", "S24_aquaplaning.md")
PRE = "FS-P024"; SECTION = {3, 6, 10}
RAIN = (150, 200, 255)
_R = np.random.default_rng(24).random((80, 4))
RY = 1450                                                  # road line in the tyre close-ups
TC = (CX, RY - 300); TR = 300                              # tyre centre and radius


def rain(c, t, a=1.0, n=50):
    for j in range(n):
        q = _R[j % 80]; ph = (t * (1.2 + q[2]) + q[0]) % 1.0
        x = q[1] * (W + 200) - 100 - 120 * ph; y = -100 + (H + 200) * ph
        stroke(c, line((x, y), (x - 24, y + 70)), RAIN, 3, 0.45 * a, glow=0.4, core=False)

def tyre(c, t, lift=0.0, spin=0.0, a=1.0, grooves=True):
    cx, cy = TC[0], TC[1] - lift
    stroke(c, circle(cx, cy, TR), WHITE, 12, a, glow=0.5); stroke(c, circle(cx, cy, TR * 0.55), DIM, 8, a)
    for k in range(6):
        an = spin + k * math.pi / 3
        stroke(c, line((cx + 0.55 * TR * math.cos(an), cy + 0.55 * TR * math.sin(an)), (cx + 0.2 * TR * math.cos(an), cy + 0.2 * TR * math.sin(an))), DIM, 6, a)
    if grooves:
        for k in range(24):
            an = spin * 1.0 + k * math.pi / 12
            stroke(c, line((cx + TR * math.cos(an), cy + TR * math.sin(an)), (cx + (TR - 30) * math.cos(an), cy + (TR - 30) * math.sin(an))), WHITE, 5, 0.7 * a, glow=0)

def road(c, a=1.0, wet=0.6, t=0.0):
    c.drawRect(skia.Rect.MakeLTRB(-200, RY, W + 200, RY + 300), skia.Paint(Color=col((26, 26, 32), a)))
    stroke(c, line((-200, RY), (W + 200, RY)), WHITE, 6, a, glow=0.3)
    if wet > 0:
        c.drawRect(skia.Rect.MakeLTRB(-200, RY - 18 * wet, W + 200, RY), skia.Paint(Color=col(CYAN, 0.35 * a)))
        stroke(c, line((-200, RY - 18 * wet), (W + 200, RY - 18 * wet)), CYAN, 4, a, glow=0.8)

def wedge(c, k, t, a=1.0):
    """The water wedge in front of (to the right of) the tyre; k 0..1 its size."""
    if k <= 0: return
    p = skia.Path(); x0 = TC[0] + 40
    p.moveTo(x0, RY); p.lineTo(TC[0] + TR * 1.25, RY); p.quadTo(TC[0] + TR * 1.0, RY - 140 * k, x0 + 10, RY - 10 - 140 * k * 0.4); p.close()
    fill(c, p, CYAN, 0.45 * a * k); stroke(c, p, CYAN, 5, a * k, glow=1.0)
    for j in range(5):
        ph = (t * 1.5 + j / 5) % 1.0
        arrow(c, TC[0] + TR * 1.5 - 220 * ph, RY - 12, TC[0] + TR * 1.5 - 220 * ph - 60, RY - 12, CYAN, 5, a * k * math.sin(ph * math.pi), head=16)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # driving in the rain; the wheel suddenly goes light
        k = seg(u, 0.4 * d, d)
        cam(c, 1.0, CX, 960, t=t)
        cabin_v(c, t, speed=1.0, fear=0.8 * k, wheel_rot=35 * math.sin(t * 5) * k)
        rain(c, t)
        ww = V(J7.WHL); stroke(c, circle(ww[0], ww[1], 150), YEL, 5, k * (0.5 + 0.5 * math.sin(t * 6)), glow=1.0, dash=(18, 12))
    elif i == 1:                                 # you turn... and the car won't answer
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 960, t=t); road_top(c, t, 1.0); rain(c, t)
        x, y = 600, 1250
        car_up(c, x, y, 0, t, s=1.6)
        for sx in (-1, 1):
            wx, wy = x + sx * 88 * 1.6, y - 110 * 1.6
            c.save(); c.translate(wx, wy); c.rotate(-25 * k); stroke(c, line((0, -40), (0, 40)), YEL, 14, 1.0, glow=1.0); c.restore()
        arrow(c, x, y - 300, x, y - 560, WHITE, 10, 1.0, head=30)
        arrow(c, x, y - 300, x - 200 * k, y - 520, YEL, 8, k, head=26)
        xmark(c, x - 200, y - 560, 40, seg(u, 0.6 * d, 0.8 * d), 1.0, w=8)
    elif i == 2:                                 # you're on the water now, not on the road
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c); rain(c, t, 0.6)
        road(c, wet=1.0); wedge(c, 1.0, t)
        tyre(c, t, lift=26 * k, spin=-t * 12)
        c.drawRect(skia.Rect.MakeLTRB(TC[0] - 160, RY - 26 * k, TC[0] + 160, RY - 18), skia.Paint(Color=col(CYAN, 0.5)))
        ring(c, TC[0], RY - 10, 90, 1.0, "", RED, k)
    elif i == 3:                                 # the tread grooves push the water out from under the tyre
        cam(c, 1.0, CX, 960, t=t); dark(c)
        tw = skia.Path(); tw.addRoundRect(skia.Rect.MakeLTRB(300, 620, 780, 1700), 40, 40); fill(c, tw, (26, 26, 32)); stroke(c, tw, WHITE, 8, 1.0)
        off = (t * 300) % 140
        for k in range(-1, 9):
            y = 620 + k * 140 + off
            if 620 < y < 1700:
                p = skia.Path(); p.moveTo(320, y); p.lineTo(540, y - 70); p.lineTo(760, y); stroke(c, p, DIM, 10, 1.0)
        for j in range(8):
            ph = (t * 1.2 + j / 8) % 1.0; sg = 1 if j % 2 else -1; y = 900 + 90 * (j // 2)
            arrow(c, 540 + sg * 60, y, 540 + sg * (100 + 300 * ph), y + 80 * ph, CYAN, 6, math.sin(ph * math.pi), head=18)
        text(c, "حزوز", 900, 1150, 60, WHITE, 1.0, maxw=240)
    elif i == 4:                                 # faster, and the water can't get out in time
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c); rain(c, t, 0.5)
        road(c, wet=1.0); wedge(c, 0.3 + 0.7 * k, t)
        tyre(c, t, lift=0, spin=-t * lerp(6, 20, k))
        J7.gauge(c, 870, 700, 140, lerp(50, 110, k))
    elif i == 5:                                 # a layer that lifts the tyre off the road
        k = smooth(seg(u, 0.15 * d, 0.7 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c); rain(c, t, 0.5)
        road(c, wet=1.0); wedge(c, 1.0, t)
        tyre(c, t, lift=90 * k, spin=-t * 20)
        c.drawRect(skia.Rect.MakeLTRB(TC[0] - 220, RY - 90 * k, TC[0] + 220, RY - 18), skia.Paint(Color=col(CYAN, 0.55)))
        arrow(c, TC[0] - 380, RY - 20, TC[0] - 380, RY - 20 - 160 * k, YEL, 9, k, head=28)
    elif i == 6:                                 # one: ease off the accelerator gently
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 1.0, CX, 960, t=t)
        cabin_v(c, t, speed=lerp(1.0, 0.5, k), press=lerp(0.6, 0.0, k), hands=(J7.GRIP, (J7.GRIP[0] + 28, J7.GRIP[1] + 190)))
        rain(c, t, 0.7)
        p = V(J7.PEDAL); tx(c, "بنزين", p[0] + 40, p[1] + 110, 54, YEL, 1.0, 1, maxw=300)
        J7.gauge(c, 260, 1680, 130, lerp(100, 60, k))
    elif i == 7:                                 # two: keep the wheel straight, no sharp turning
        cam(c, 1.0, CX, 960, t=t)
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cabin_v(c, t, speed=0.6, wheel_rot=lerp(30 * math.sin(t * 5), 0, k), hands=(J7.GRIP, (J7.GRIP[0] + 28, J7.GRIP[1] + 190)))
        rain(c, t, 0.7)
        ww = V(J7.WHL); glow_blob(c, ww[0], ww[1], 160, GREEN, 0.4 * k)
        arrow(c, 920, 560, 920, 430, GREEN, 10, k, head=30)
    elif i == 8:                                 # three: no hard braking; wait for the tyre to grip again
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c); rain(c, t, 0.5)
        road(c, wet=1.0 - 0.5 * k); wedge(c, 1.0 - k, t)
        tyre(c, t, lift=50 * (1 - k), spin=-t * lerp(18, 8, k))
        if k < 1: c.drawRect(skia.Rect.MakeLTRB(TC[0] - 200, RY - 50 * (1 - k), TC[0] + 200, RY - 18), skia.Paint(Color=col(CYAN, 0.5 * (1 - k))))
        glow_blob(c, TC[0], RY, 120, GREEN, 0.6 * seg(k, 0.9, 1.0))
        check(c, 880, 900, 70, seg(u, 0.85 * d, d))
    elif i == 9:                                 # and in the rain, slow down from the start
        cam(c, 1.0, CX, 960, t=t); road_top(c, t, 0.45); rain(c, t)
        car_up(c, 690, 1250, 0, t, s=1.3)
        J7.gauge(c, 230, 1600, 140, 60)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الدريكسيون بقى خفيف", -1.0, px=100)
    elif i == 1: C("بتلف… ومش بتسمع الكلام", 0.0, color=YEL, px=92)
    elif i == 2: C("ماشي على المية", 0.0, color=CYAN, px=108)
    elif i == 3: C("الحزوز بتطلع المية", 0.0, color=CYAN, px=100)
    elif i == 4: C("سرعة أكتر = المية ما بتلحقش", 0.0, color=YEL, px=80)
    elif i == 5: C("طبقة مية بترفع الكوتش", 0.0, color=RED, px=92)
    elif i == 6: step(c, u, 1); C("شيل رجلك بالراحة", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("الدريكسيون مستقيم", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("من غير فرامل جامدة", 0.3, color=GREEN, px=96)
    elif i == 9: C("في المطر… هدّي من الأول", 0.3, color=WHITE, px=92)


def cfg():
    return cfg_default("drive", sfx=[(when(0, 0.4), "rise", 0.08), (when(1, 0.6), "whoosh", 0.10), (when(2, 0.2), "drop", 0.10),
                                      (when(5, 0.3), "rise", 0.10), (when(8, 0.85), "click", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s24", cfg=cfg)
