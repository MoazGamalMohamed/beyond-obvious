# -*- coding: utf-8 -*-
"""Physics of Danger daily short J85: jumping off a microbus before it stops. Inside, your body moves at the bus's speed;
when your feet hit the ground they stop but the rest of you keeps going forward (inertia), so you pitch forward and can
fall under the wheels.
Rules: wait for a full stop; get off on the kerb side; ask the driver to stop rather than jump; don't run after a moving
vehicle to board.
    python fisabil/cine/shorts/s85_busjump.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S85_bus_jump.md")
PRE = "FS-P085"; SECTION = {3, 6, 10}
BUSC = (240, 240, 250)
_R = np.random.default_rng(85).random((40, 4))


def road(c, t, speed=0.0, a=1.0):
    dark(c); floor(c)
    for j in range(8):
        x = ((j * 200 - t * 600 * speed) % 1600) - 260
        stroke(c, line((x, FL + 110), (x + 100, FL + 110)), DIM, 8, 0.6 * a, glow=0)


def bus(c, x, t, roll=0.0, door=1.0, a=1.0, glow_wheel=0.0):
    """Microbus side view, nose to the right; x = middle; the sliding door (between the wheels) open by `door`."""
    y0, y1 = FL - 560, FL - 50
    p = skia.Path(); p.moveTo(x - 330, y1); p.lineTo(x - 330, y0 + 20); p.quadTo(x - 330, y0, x - 300, y0)
    p.lineTo(x + 230, y0); p.lineTo(x + 330, y0 + 220); p.lineTo(x + 340, y1); p.close()
    fill(c, p, (28, 30, 40), a); stroke(c, p, BUSC, 7, a)
    for j in range(3):
        w = skia.Path(); w.addRoundRect(skia.Rect.MakeLTRB(x - 300 + 150 * j, y0 + 30, x - 180 + 150 * j, y0 + 180), 10, 10); stroke(c, w, CYAN, 4, a, glow=0.3)
    ws = skia.Path(); ws.moveTo(x + 170, y0 + 30); ws.lineTo(x + 230, y0 + 30); ws.lineTo(x + 315, y0 + 180); ws.lineTo(x + 170, y0 + 180); ws.close(); stroke(c, ws, CYAN, 4, a, glow=0.3)
    dx0 = x - 60; dw = 190
    dp = skia.Path(); dp.addRect(skia.Rect.MakeLTRB(dx0, y0 + 20, dx0 + dw, y1 - 10))
    if door > 0.01: fill(c, dp, (60, 50, 30), door * a)
    stroke(c, dp, YEL, 4, a, glow=0.3)
    for wx in (x - 210, x + 220):
        fill(c, circle(wx, FL - 44, 44), (20, 20, 26), a); stroke(c, circle(wx, FL - 44, 44), WHITE, 7, a)
        an = -roll / 44.0
        for m in range(3):
            aa = an + m * 2.094
            stroke(c, line((wx, FL - 44), (wx + 34 * math.cos(aa), FL - 44 + 34 * math.sin(aa))), WHITE, 4, a, glow=0)
        if glow_wheel > 0.01: glow_blob(c, wx, FL - 44, 110, RED, 0.4 * glow_wheel * a)
    glow_blob(c, x + 335, y1 - 70, 50, YEL, 0.6 * a)
    return dx0 + dw / 2


def speed_lines(c, x, y, k, a=1.0):
    for j in range(4):
        stroke(c, line((x - 40, y - 60 + 40 * j), (x - 40 - 160 * k, y - 60 + 40 * j)), WHITE, 4, 0.5 * k * a, glow=0.3)


def faller(c, t, fx, f, a=1.0, fear=1.0):
    """Body pivoting forward over feet planted at fx; f 0 upright .. 1 face down on the road."""
    lean = lerp(0, 86, ein(f))
    L = LEG * PS
    hp = (fx + L * 0.4 * math.sin(math.radians(lean)), FL - L * math.cos(math.radians(lean)) * lerp(1, 0.6, f))
    figure(c, hp, PS, t, a, facing=1, lean=lean, fear=fear, leg_len=34, arm_len=52,
           feet=((fx - 10, FL), (fx + 14, FL)),
           hands=(point(hp, PS, 1, lean, 80, -60), point(hp, PS, 1, lean, 90, -40)))


def top_road(c, a=1.0):
    dark(c)
    st = skia.Path(); st.addRect(skia.Rect.MakeLTRB(0, 700, 1080, 1500)); fill(c, st, (26, 28, 36), a)
    pv = skia.Path(); pv.addRect(skia.Rect.MakeLTRB(0, 1500, 1080, 1760)); fill(c, pv, (50, 52, 60), a)
    stroke(c, line((0, 1500), (1080, 1500)), WHITE, 8, a)
    for j in range(6): stroke(c, line((j * 200, 1100), (j * 200 + 100, 1100)), DIM, 8, a, glow=0)


def bus_top(c, x, y, a=1.0, door_side=1):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 320, y - 110, x + 320, y + 110), 30, 30); fill(c, p, (30, 32, 42), a); stroke(c, p, BUSC, 7, a)
    stroke(c, line((x + 200, y - 110), (x + 200, y + 110)), CYAN, 4, a, glow=0.3)
    dy = y + 110 * door_side
    stroke(c, line((x - 60, dy), (x + 90, dy)), YEL, 10, a, glow=0.6)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the microbus slowed and you jumped off before it stopped
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        cam(c, 0.95, 540, FL - 400, t=t); road(c, t, speed=0.6)
        bx = 560
        dc = bus(c, bx, t, roll=t * 300, door=1.0)
        speed_lines(c, bx - 340, FL - 200, 0.8)
        hx = lerp(dc, dc - 40, k); hy = lerp(FL - 70 - LEG * PS - 40, FL - LEG * PS - 20, k)
        figure(c, (hx, hy), PS, t, facing=1, lean=10, fear=0.3, leg_len=34, arm_len=52,
               feet=((hx - 30, hy + 120), (hx + 20, hy + 110)), hands=(point((hx, hy), PS, 1, 10, 60, -40), point((hx, hy), PS, 1, 10, 70, -60)))
    elif i == 1:                                 # your foot touched the ground
        k = smooth(seg(u, 0.0, 0.5 * d))
        cam(c, 1.45, 460, FL - 200, t=t); road(c, t, speed=0.6)
        bus(c, 860 + 200 * k, t, roll=t * 300, door=1.0)
        hx = 420
        man(c, hx, t, facing=1, lean=8, fear=0.5, feet=((hx - 10, lerp(FL - 60, FL, k)), (hx + 20, lerp(FL - 50, FL, k))))
        glow_blob(c, hx + 5, FL, 70, RED, 0.6 * seg(u, 0.4 * d, 0.6 * d))
    elif i == 2:                                 # and you fell forward on your face
        f = smooth(seg(u, 0.05 * d, 0.55 * d))
        cam(c, 1.15, 560, FL - 300, t=t, shake=0.8 * seg(u, 0.5 * d, 0.65 * d)); road(c, t, speed=0.4)
        bus(c, 1100 + 300 * f, t, roll=t * 300)
        faller(c, t, 300, f)
        glow_blob(c, 540, 960, 900, RED, 0.12 * seg(u, 0.5 * d, 0.7 * d))
    elif i == 3:                                 # inside, your body moves at the same speed as the microbus
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 0.95, 540, FL - 400, t=t); road(c, t, speed=0.6)
        dc = bus(c, 540, t, roll=t * 300, door=1.0)
        man(c, dc, t, y=FL - 70, facing=1, gaze=0.2)
        arrow(c, 240, FL - 660, 240 + 300 * k, FL - 660, CYAN, 9, k, head=26)
        arrow(c, dc + 60, FL - 330, dc + 60 + 240 * k, FL - 330, CYAN, 9, k, head=26)
        speed_lines(c, 200, FL - 200, 0.8)
    elif i == 4:                                 # when your foot touches the ground it stops, the rest of you carries on
        k = smooth(seg(u, 0.1 * d, 0.5 * d)); f = smooth(seg(u, 0.45 * d, 0.95 * d))
        cam(c, 1.3, 480, FL - 260, t=t); road(c, t)
        faller(c, t, 400, 0.35 * f, fear=0.4)
        stroke(c, line((360, FL + 4), (450, FL + 4)), RED, 12, k, glow=0.8)
        xmark(c, 405, FL + 60, 30, seg(u, 0.1 * d, 0.3 * d))
        arrow(c, 480, FL - 270, 480 + 260 * k, FL - 270, CYAN, 9, k, head=26)
    elif i == 5:                                 # so you tip forward, and can fall under the wheels
        f = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.1, 600, FL - 300, t=t, shake=0.5 * f); road(c, t, speed=0.4)
        bx = lerp(440, 640, smooth(seg(u, 0.0, 0.7 * d)))
        bus(c, bx, t, roll=bx * 3, glow_wheel=seg(u, 0.4 * d, 0.6 * d))
        faller(c, t, 520, f)
    elif i == 6:                                 # one: wait until it stops completely
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 0.95, 540, FL - 400, t=t); road(c, t, speed=0.5 * (1 - k))
        dc = bus(c, 560, t, roll=300 * (t - 2 * k), door=1.0)
        speed_lines(c, 220, FL - 200, 0.8 * (1 - k))
        man(c, dc, t, y=FL - 70, facing=1, gaze=0.2)
        check(c, dc, FL - 760, 40, seg(u, 0.65 * d, 0.85 * d))
    elif i == 7:                                 # two: get off on the pavement side, not the street side
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        cam(c, 1.0, CX, 1200, t=t); top_road(c)
        bus_top(c, 560, 1360, door_side=1)
        px = 580; py = lerp(1440, 1620, k)
        fill(c, circle(px, py, 34), WHITE, 1.0)
        check(c, 860, 1620, 40, seg(u, 0.7 * d, 0.9 * d))
        stroke(c, line((500, 1250), (600, 1250)), RED, 8, 0.6, glow=0.4)
        xmark(c, 560, 1180, 40, seg(u, 0.3 * d, 0.5 * d))
    elif i == 8:                                 # three: if the driver didn't stop, tell him to stop, and don't jump
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        cam(c, 0.95, 540, FL - 400, t=t); road(c, t, speed=0.5 * (1 - k))
        dc = bus(c, 540, t, roll=300 * (t - 2 * k), door=0.0)
        man(c, 600, t, y=FL - 70, facing=1, gaze=0.3, hands=(None, (700, FL - 400)))
        for j in range(3):
            ar = skia.Path(); ar.addArc(skia.Rect.MakeLTRB(740 - 30 * j, FL - 480 - 30 * j, 820 + 30 * j, FL - 400 + 30 * j), -40, 80)
            stroke(c, ar, YEL, 4, seg(u, 0.05 * d + 0.08 * d * j, 0.15 * d + 0.08 * d * j) * (1 - k), glow=0.5)
        check(c, 540, FL - 760, 40, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and the same getting on, don't run after a moving vehicle
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 0.95, 540, FL - 400, t=t); road(c, t, speed=0.6)
        bus(c, 700 + 80 * k, t, roll=t * 300)
        speed_lines(c, 700 + 80 * k - 340, FL - 200, 0.8)
        mx = lerp(120, 300, k)
        man(c, mx, t, facing=1, lean=12, walk=1.0, gaze=0.4, hands=(None, (mx + 140, FL - 300)))
        xmark(c, 240, FL - 700, 50, seg(u, 0.4 * d, 0.6 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الميكروباص هدّى… ونطيت قبل ما يقف", -1.0, color=RED, px=74)
    elif i == 1: C("رجلك لمست الأرض", 0.0, px=100)
    elif i == 2: C("ووقعت على وشك لقدام", 0.0, color=RED, px=94)
    elif i == 3: C("جسمك ماشي بنفس سرعة الميكروباص", 0.0, color=CYAN, px=72)
    elif i == 4: C("رجلك تقف… وباقي جسمك يكمل لقدام", 0.0, color=YEL, px=70)
    elif i == 5: C("بتتقلب لقدام… وممكن تقع تحت العجل", 0.0, color=RED, px=68)
    elif i == 6: step(c, u, 1); C("استنى لحد ما يقف خالص", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("انزل ناحية الرصيف… مش الشارع", 0.3, color=GREEN, px=78)
    elif i == 8: step(c, u, 3); C("قول للسواق يقف… وما تنطش", 0.3, color=GREEN, px=84)
    elif i == 9: C("ما تجريش ورا عربية ماشية", 0.0, color=RED, px=86)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.45), "click", 0.07), (when(2, 0.55), "boom", 0.09), (when(6, 0.6), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s85", cfg=cfg)
