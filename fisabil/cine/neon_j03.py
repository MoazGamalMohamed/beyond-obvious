# -*- coding: utf-8 -*-
"""Physics of Danger, January film 3: "a power line fell on your car" (step voltage). 16:9, neon faceless style.

Same engine as film 1 (neon_j01.py): one shot per narration line, cuts on word times. Until the voice package
(FS-F9004_*.wav + json) exists the timing is estimated from the script, so the film is complete without the voice:

    python fisabil/cine/neon_j03.py sheet  -      OUT.png [first last]
    python fisabil/cine/neon_j03.py render -      OUT.mp4                  # pictures + captions + music, no voice
    python fisabil/cine/neon_j03.py render VO_DIR OUT.mp4                  # final, retimed to the voice by itself
"""
import math, os, sys
import numpy as np
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, carat, phone
from rig import figure, point, LEG, EAR

PS = 0.9                                         # a person next to the car (car ~1.5 m tall)
def man(c, x, t, a=1.0, y=None, s=PS, walk=0.0, **kw):
    y = G if y is None else y
    kw.setdefault("arm_len", 52)
    feet = kw.pop("feet", (None, None))
    if walk > 0:
        ph = t * 7.0
        feet = ((x + 22 * s * math.sin(ph) * walk, y - 10 * s * max(0, math.cos(ph)) * walk),
                (x - 22 * s * math.sin(ph) * walk, y - 10 * s * max(0, -math.cos(ph)) * walk))
    figure(c, (x, y - LEG * s), s, t, a, feet=feet, **kw)

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9004"; SCRIPT = os.path.join(HERE, "films", "J03_power_line.md")
SECTION = {4, 8, 12, 16, 25, 29, 38, 42}
CARX = CX + 200                      # the car's centre in the wide shots
POLE = (300, G)                      # foot of the fallen pole


# ------------------------------------------------------------------ set pieces
def road(c, t, a=1.0):
    stroke(c, line((-600, G), (W + 600, G)), DIM, 4, 0.8 * a, glow=0.3, core=False)
    for k in range(-4, 12): stroke(c, line((k * 220 + 40, G + 40), (k * 220 + 150, G + 40)), DIM, 4, 0.35 * a, glow=0, core=False)

def wire_path(carx=CARX, sag=0.0):
    w = skia.Path(); w.moveTo(POLE[0] + 230, G - 520)
    w.cubicTo(POLE[0] + 420, G - 330 + sag, carx - 420, G - 450 + sag, carx - 120, G - 345)
    w.cubicTo(carx + 140, G - 330, carx + 330, G - 210, carx + 420, G); w.lineTo(carx + 700, G + 6)
    return w

def pole(c, t, fall=1.0, a=1.0, live=1.0, carx=CARX, spark=0.0):
    """The pole tips over (fall 0..1) and drops its wire across the car."""
    ang = lerp(0, 24, ein(fall))
    c.save(); c.translate(*POLE); c.rotate(ang)
    stroke(c, line((0, 0), (0, -620)), WHITE, 13, a); stroke(c, line((-110, -560), (110, -560)), WHITE, 9, a)
    for xx in (-100, 100): c.drawCircle(xx, -575, 9, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    c.restore()
    if fall >= 1:
        w = wire_path(carx)
        stroke(c, w, (240, 240, 240), 5, a, glow=0.6)
        if live > 0: stroke(c, w, YEL, 5, live * a, glow=1.2, dash=(10, 130), phase=-t * 420)
    else:
        tip = (POLE[0] + 620 * math.sin(math.radians(ang)) + 100, G - 620 * math.cos(math.radians(ang)) + 50)
        stroke(c, line((tip[0], tip[1]), (W + 200, 140)), (240, 240, 240), 5, a, glow=0.6)
    if spark > 0:
        for k in range(10):
            an = k * 0.63 + t * 7; r = 40 + 60 * ((t * 5 + k * 0.3) % 1.0)
            stroke(c, line((carx + 420, G), (carx + 420 + r * math.cos(an), G - abs(r * math.sin(an)))), YEL, 4, spark * a, glow=1.2)

def rings(c, cx, t, k=1.0, a=1.0, n=7, sp=1.0, gy=G, scale=1.0):
    """Ground-potential rings around the point where the current enters the ground (perspective ellipses)."""
    for j in range(n):
        r = (90 + 150 * j) * scale; al = k * a * (1 - j / n) * (0.75 + 0.25 * math.sin(t * 6 * sp - j * 0.9))
        c.save(); c.translate(cx, gy); c.scale(1, 0.22)
        stroke(c, circle(0, 0, r), lerp_col(RED, YEL, j / (n - 1)), 6, al, glow=1.1, core=False); c.restore()

def lerp_col(a, b, k): return tuple(int(lerp(a[i], b[i], k)) for i in range(3))

def volt_curve(c, cx, base, t, k=1.0, a=1.0, w=900, h=380, flip=False):
    """Voltage in the ground against distance: high at the contact point, falling off on both sides."""
    p = skia.Path()
    for j, xx in enumerate(range(-w, w + 1, 20)):
        v = math.exp(-abs(xx) / 230.0); yy = base - h * v
        if j == 0: p.moveTo(cx + xx, yy)
        else: p.lineTo(cx + xx, yy)
    stroke(c, p, YEL, 6, a, glow=1.1, trim=(0, k))
    stroke(c, line((cx - w, base), (cx + w, base)), DIM, 3, 0.6 * a, glow=0.2, core=False)
    return lambda xx: base - h * math.exp(-abs(xx - cx) / 230.0)

def legs_view(c, x, t, gap, a=1.0, live=0.0, s=1.6, cy=G):
    """Close view of two feet on the ground, `gap` px apart; live > 0 = current entering one foot and leaving the other."""
    for sg in (-1, 1):
        fx = x + sg * gap / 2
        stroke(c, line((fx, cy - 26), (x + sg * 18 * s, cy - 330 * s)), WHITE, 22 * s, a, glow=0.2, core=False)
        sh = skia.Path(); sh.addRoundRect(skia.Rect.MakeLTRB(fx - 40 * s, cy - 34, fx + 52 * s, cy), 14, 14); fill(c, sh, WHITE, a)
    if live > 0:
        p = skia.Path(); p.moveTo(x - gap / 2, cy - 30); p.lineTo(x - 14 * s, cy - 330 * s); p.lineTo(x + 14 * s, cy - 330 * s); p.lineTo(x + gap / 2, cy - 30)
        stroke(c, p, YEL, 9, live * a, glow=1.4, dash=(30, 46), phase=-t * 500)

def hand_on_car(c, t, live=0.0, a=1.0):
    """The person outside: one hand on the car, feet on the ground; the current runs through the body."""
    x = CARX - 470
    man(c, x, t, a, facing=1, fear=live, tremble=0.8 * live, hands=((CARX - 340, G - 214), (CARX - 330, G - 230)))
    if live > 0:
        p = skia.Path(); p.moveTo(CARX - 330, G - 230); p.lineTo(x + 20, G - 150); p.lineTo(x, G - 6)
        stroke(c, p, YEL, 9, live * a, glow=1.5, dash=(28, 40), phase=-t * 520)
        for k in range(3):
            ph = (t * 1.6 + k / 3) % 1.0
            for sg in (-1, 1): stroke(c, line((x + sg * (20 + 200 * ph), G + 6), (x + sg * (60 + 200 * ph), G + 6)), YEL, 5, live * (1 - ph) * a, glow=1.2)

def flame(c, x, y, s, t, a=1.0):
    for k, (cc, sc) in enumerate(((ORANGE, 1.0), (YEL, 0.6))):
        p = skia.Path(); fl = 1 + 0.12 * math.sin(t * 13 + k)
        p.moveTo(x - 60 * s * sc, y); p.cubicTo(x - 70 * s * sc, y - 90 * s * sc * fl, x - 10 * s * sc, y - 120 * s * sc * fl, x, y - 190 * s * sc * fl)
        p.cubicTo(x + 10 * s * sc, y - 120 * s * sc * fl, x + 70 * s * sc, y - 90 * s * sc * fl, x + 60 * s * sc, y); p.close()
        fill(c, p, cc, 0.25 * a); stroke(c, p, cc, 6, a, glow=1.2)

def tape(c, x0, x1, y, label, a=1.0, color=YEL):
    stroke(c, line((x0, y), (x1, y)), color, 5, a, glow=0.9, dash=(22, 16))
    for xx in (x0, x1): stroke(c, line((xx, y - 24), (xx, y + 24)), color, 5, a, glow=0.9)
    if label: text(c, label, (x0 + x1) / 2, y - 60, 70, color, a, maxw=600)


# ------------------------------------------------------------------ the shots, one per narration line
def shot(c, i, u, d, t):
    T = K.T
    def C(s, t0=0.0, t1=None, color=WHITE, px=92, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    def out(a=1.0): return a * (1 - seg(u, d - 0.25, d - 0.05))
    def wide(z=1.0, px=CX, py=G - 300, fall=1.0, live=1.0, **kw):
        cam(c, z, px, py, t=t); sky(c, t, 0.9); road(c, t); pole(c, t, fall, live=live); carat(c, CARX, G, t, **kw)
        if fall >= 1: pole_wire_front(c, t, live)
    c.save()
    # ---------------- 0 the pole fell, the wire is on your car
    if i == 0:
        f = seg(u, 0.0, 0.7)
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, G - 320, shake=16 * max(0, 1 - abs(u - 0.75) / 0.35) * (u > 0.7), t=t)
        sky(c, t); road(c, t); carat(c, CARX, G, t, fear=0.8 * (u > 0.7), look=-0.8)
        pole(c, t, f, spark=max(0, 1 - abs(u - 0.8) / 0.4) * (u > 0.7))
        if u > 0.7: pole_wire_front(c, t, 1.0)
        if 0.72 < u < 0.82: c.drawPaint(skia.Paint(Color=skia.Color(255, 250, 220, 150)))
    # ---------------- 1 no sparks, no sound
    elif i == 1:
        cam(c, lerp(2.3, 2.5, seg(u, 0, d)), CARX + 470, G - 10, t=t)
        sky(c, t, 0.5); road(c, t); carat(c, CARX, G, t, occupant=False); pole(c, t, 1.0, live=0.0); pole_wire_front(c, t, 0.0)
    # ---------------- 2 so you open the door and put your foot down
    elif i == 2:
        k = smooth(seg(u, 0.3, d - 0.2))
        cam(c, lerp(1.7, 1.9, seg(u, 0, d)), CARX - 120, G - 160, t=t)
        sky(c, t, 0.5); road(c, t); carat(c, CARX, G, t, occupant=False); pole_wire_front(c, t, 0.0)
        dp = skia.Path(); dp.moveTo(CARX + 170, G - 235); dp.lineTo(CARX + 330, G - 205); dp.lineTo(CARX + 330, G - 30); dp.lineTo(CARX + 170, G - 60); dp.close()
        fill(c, dp, (22, 23, 30), 1.0); stroke(c, dp, WHITE, 6, 1.0, glow=0.5)        # the open driver's door
        x = CARX + 60 - 30 * k                   # stepping out: one foot still on the sill, the other going down to the road
        man(c, x, t, y=G - 40 * (1 - k), facing=-1, gaze=-0.4, feet=((x + 30, G - 50), (lerp(x - 10, x - 50, k), lerp(G - 50, G + 14, k))),
            hands=(None, (CARX + 160, G - 236)))
    # ---------------- 3 the last step of your life
    elif i == 3:
        cam(c, lerp(2.4, 2.6, seg(u, 0, d)), CARX - 620, G - 120, t=t)
        sky(c, t, 0.3); road(c, t); carat(c, CARX, G, t, occupant=False)
        legs_view(c, CARX - 620, t, 90 + 50 * smooth(seg(u, 0.2, 0.6)), s=0.7, live=seg(u, 0.6, 0.8))
        rings(c, CARX + 420, t, 0.6, n=8)
        c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(200 * smooth(seg(u, d - 0.9, d - 0.2))))))
    # ---------------- 4 your brain says: run   5 and the wire looks dead
    elif i == 4:
        hx, hy = CARX + 56 * 1.16, G - 274
        cam(c, lerp(2.6, 3.0, seg(u, 0, d)), hx - 120, hy + 10, t=t)
        sky(c, t, 0.5); road(c, t); carat(c, CARX, G, t, fear=0.8, look=-0.9 + 0.4 * math.sin(t * 5)); pole_wire_front(c, t, 0.0)
    elif i == 5:
        cam(c, lerp(2.4, 2.2, seg(u, 0, d)), CARX + 560, G - 30, t=t)
        sky(c, t, 0.3); road(c, t); pole_wire_front(c, t, 0.0)
    # ---------------- 6 a silent wire can be live   7 thousands of volts, no sign
    elif i in (6, 7):
        cam(c, lerp(2.4, 2.6, seg(u, 0, d)) if i == 6 else lerp(1.3, 1.15, seg(u, 0, d)), CARX + 560 if i == 6 else CX, G - 30 if i == 6 else G - 300, t=t)
        sky(c, t, 0.3); road(c, t)
        if i == 7: pole(c, t, 1.0); carat(c, CARX, G, t, fear=0.5, charge=0.5)
        pole_wire_front(c, t, smooth(seg(u, 0.4, 1.0)) if i == 6 else 1.0)
    # ---------------- 8 inside you are safe   9 current runs on the metal outside
    elif i in (8, 9):
        wide(lerp(1.25, 1.35, seg(u, 0, d)), CARX, G - 260, fear=0.2, charge=1.0 if i == 9 else 0.3, safe=smooth(seg(u, 0.2, 0.9)) if i == 8 else 1.0)
    # ---------------- 10 your whole body is at one voltage   11 current only flows between two different points
    elif i == 10:
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); sky(c, t, 0.0)
        bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(560, 300, 1360, 820), 40, 40); stroke(c, bx, CYAN, 8, 1.0)
        stroke(c, bx, CYAN, 10, 1.0, glow=1.5, dash=(46, 62), phase=-t * 620)
        glow_blob(c, 960, 600, 330, GREEN, 0.25)
        man(c, 960, t, y=780, s=1.1, facing=0)
        for xx, yy in ((720, 470), (1200, 470), (960, 360)): tx(c, "١٠٠٠", xx, yy, 84, YEL, seg(u, 0.4, 0.7), 1, maxw=300)
    elif i == 11:
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); sky(c, t, 0.0)
        wa = wt(11, "بين", 1.4)
        for j, (x, v, cc) in enumerate(((560, "١٠٠٠", YEL), (1360, "٠", CYAN))):
            stroke(c, circle(x, 560, 110), cc, 8, 1.0); text(c, v, x, 566, 90, cc, 1.0, maxw=180)
        ok = u > wa
        stroke(c, line((670, 560), (1250, 560)), DIM, 6, 0.8, glow=0.3)
        if ok: stroke(c, line((670, 560), (1250, 560)), YEL, 9, 1.0, glow=1.4, dash=(30, 46), phase=-t * 500)
        stroke(c, circle(1360, 860, 70), YEL, 6, 0.4); text(c, "١٠٠٠", 1360, 866, 56, YEL, 0.5, maxw=140)
        stroke(c, line((560, 670), (1290, 860)), DIM, 4, 0.5, glow=0.2, dash=(16, 14))
        xmark(c, 930, 765, 40, seg(u, 0.4, 0.7), 0.8, w=10)
    # ---------------- 12 danger starts when you touch two things   13 hand on the car, foot on the ground
    elif i in (12, 13):
        cam(c, lerp(1.5, 1.65, seg(u, 0, d)), CARX - 300, G - 230, t=t)
        sky(c, t, 0.5); road(c, t); carat(c, CARX, G, t, occupant=False, charge=1.0); pole_wire_front(c, t, 1.0)
        hand_on_car(c, t, 0.0)
        if i == 13:
            wb = wt(13, "ورجلك", 1.2)
            stroke(c, circle(CARX - 330, G - 230, 46 + 6 * math.sin(t * 8)), YEL, 6, seg(u, 0.1, 0.4), glow=1.2)
            stroke(c, circle(CARX - 470, G - 10, 46 + 6 * math.sin(t * 8)), YEL, 6, seg(u, wb, wb + 0.3), glow=1.2)
    # ---------------- 14 your body becomes the wire   15 all the current runs through you
    elif i in (14, 15):
        cam(c, lerp(1.9, 2.1, seg(u, 0, d)) if i == 14 else lerp(1.5, 1.4, seg(u, 0, d)), CARX - 420, G - 190, shake=6 * (i == 15), t=t)
        sky(c, t, 0.3); road(c, t); carat(c, CARX, G, t, occupant=False, charge=1.0)
        hand_on_car(c, t, 1.0)
        if i == 15: c.drawPaint(skia.Paint(Color=skia.Color(255, 240, 160, int(40 + 30 * math.sin(t * 30)))))
    # ---------------- 16 another, stranger danger   17 the ground itself is live   18 the current spreads in circles
    elif i == 16:
        cam(c, lerp(1.1, 1.25, seg(u, 0, d)), CARX + 300, G - 120, t=t)
        sky(c, t, 0.4); road(c, t); carat(c, CARX, G, t, fear=0.4); pole_wire_front(c, t, 1.0)
        c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(110 * seg(u, 0.2, d)))))
    elif i in (17, 18):
        cam(c, lerp(1.25, 1.12, seg(u, 0, d)), CARX + 300, G - 120, t=t)
        sky(c, t, 0.4); road(c, t); carat(c, CARX, G, t, fear=0.4, charge=1.0); pole_wire_front(c, t, 1.0)
        rings(c, CARX + 420, t, smooth(seg(u, 0.1, 0.8)) if i == 17 else 1.0, n=4 if i == 17 else 8)
    # ---------------- 19 high near the car, lower further out   20 every spot has its own voltage
    elif i in (19, 20):
        cam(c, 1.0, CX, 560, t=t); sky(c, t, 0.0)
        f = volt_curve(c, CX, 820, t, eout(seg(u, 0.1, 1.2)) if i == 19 else 1.0)
        rings(c, CX, t, 1.0, n=7, gy=880, scale=0.9)
        if i == 20:
            for j, xx in enumerate((CX - 640, CX - 320, CX, CX + 320, CX + 640)):
                k = seg(u, 0.2 + 0.25 * j, 0.45 + 0.25 * j); v = int(round(1000 * math.exp(-abs(xx - CX) / 230.0) / 10) * 10)
                c.drawCircle(xx, f(xx), 12, skia.Paint(AntiAlias=True, Color=col(WHITE, k)))
                tx(c, ar_num(v), xx, f(xx) - 70, 80, WHITE, k, k, maxw=300)
    # ---------------- 21 one foot here, one foot there   22 from one foot to the other
    elif i in (21, 22):
        cam(c, 1.0, CX, 560, t=t); sky(c, t, 0.0)
        f = volt_curve(c, CX - 420, 860, t, 1.0, w=1400, h=420)
        x0, x1 = CX + 40, CX + 400
        legs_view(c, (x0 + x1) / 2, t, x1 - x0, s=1.0, live=1.0 if i == 22 else seg(u, 1.0, 1.4), cy=860)
        for xx in (x0, x1):
            stroke(c, line((xx, 860), (xx, f(xx))), WHITE, 3, 0.8, glow=0.4, dash=(12, 10))
            tx(c, ar_num(int(round(1000 * math.exp(-abs(xx - CX + 420) / 230.0) / 10) * 10)), xx + (110 if xx > CX + 200 else -110), f(xx) - 70, 96, YEL, 1.0, 1, maxw=300)
        if i == 22:
            for k in range(3):
                ph = (t * 1.4 + k / 3) % 1.0
                c.drawCircle(lerp(x0, x1, ph), 860 - 340 * math.sin(ph * math.pi), 10, skia.Paint(AntiAlias=True, Color=col(YEL, 1.0)))
    # ---------------- 23 it is called step voltage   24 the bigger your step, the more current
    elif i == 23:
        cam(c, lerp(1.15, 1.0, eout(seg(u, 0, 1.0))), CX, 560, t=t); sky(c, t, 0.0)
        rings(c, CX, t, 1.0, n=8, gy=880, scale=1.0)
        legs_view(c, CX + 380, t, 280, s=0.9, live=1.0, cy=880)
    elif i == 24:
        cam(c, 1.0, CX, 560, t=t); sky(c, t, 0.0)
        f = volt_curve(c, CX - 420, 860, t, 1.0, w=1400, h=420)
        g = lerp(60, 460, 0.5 - 0.5 * math.cos(u * 2.2)); xm = CX + 260
        legs_view(c, xm, t, g, s=1.0, live=1.0, cy=860)
        dv = f(xm + g / 2) - f(xm - g / 2)
        tx(c, "الفرق", 1640, 420, 64, WHITE, 1.0, 1, maxw=300)
        stroke(c, line((1640, 700), (1640, 700 - 3.0 * abs(dv))), YEL, 40, 1.0, glow=1.0, core=False)
    # ---------------- 25 one: stay in the car   26 two: call emergency   27 three: wave people back 10 m   28 nobody touches the car
    elif i == 25:
        wide(lerp(1.5, 1.6, seg(u, 0, d)), CARX, G - 250, fear=0.1, look=0.0, safe=1.0, charge=0.6)
    elif i == 26:
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 560, t=t); sky(c, t, 0.0)
        phone(c, CX, 560, 1.05, t, ringing=1.0); tx(c, "١٢٢", CX, 560, 110, WHITE, seg(u, 0.4, 0.6), 1, maxw=200)
    elif i == 27:
        wide(lerp(1.05, 0.95, seg(u, 0, d)), CX + 100, G - 280, fear=0.1, look=-0.9, hands=0.0)
        for j, x0 in enumerate((CARX - 820, CARX + 760)):
            k = smooth(seg(u, 0.3, d - 0.2)); sg = -1 if j == 0 else 1
            man(c, x0 + sg * 140 * k, t, s=PS * 0.85, facing=sg, gaze=sg, walk=1.0 * (k < 1), fear=0.3)
        tape(c, CARX - 1000, CARX - 400, G - 330, "١٠ متر", seg(u, 0.6, 0.9))
    elif i == 28:
        wide(lerp(1.4, 1.5, seg(u, 0, d)), CARX - 220, G - 230, fear=0.2, look=-0.9)
        k = smooth(seg(u, 0.1, 0.8))
        x = CARX - 650 + 90 * k; rr = smooth(seg(u, 0.45, 0.8))
        man(c, x, t, facing=1, walk=1.0 * (k < 1), hands=(None, (lerp(x + 30, CARX - 380, rr), lerp(G - 100, G - 220, rr))))
        xmark(c, CARX - 430, G - 300, 70, seg(u, 0.7, 1.0), 1.0, w=15)
    # ---------------- 29 what if the car catches fire   30 only then, get out
    elif i in (29, 30):
        wide(lerp(1.35, 1.45, seg(u, 0, d)), CARX, G - 260, fear=1.0, look=0.8)
        flame(c, CARX + 300, G - 180, 1.2 if i == 29 else 1.6, t)
        if i == 30: c.drawPaint(skia.Paint(Color=skia.Color(255, 120, 30, int(25 + 15 * math.sin(t * 9)))))
    # ---------------- 31 open the door, do not touch the metal
    elif i == 31:
        cam(c, lerp(2.0, 2.2, seg(u, 0, d)), CARX - 60, G - 220, t=t)
        sky(c, t, 0.3); road(c, t); carat(c, CARX, G, t, fear=0.6, look=-0.8, charge=1.0)
        stroke(c, line((CARX - 30, G - 210), (CARX - 160, G - 230)), RED, 6, 0.9, glow=1.0)
        xmark(c, CARX - 120, G - 120, 50, seg(u, wt(31, "وما", 1.0), wt(31, "وما", 1.0) + 0.3), 1.0, w=12)
    # ---------------- 32 feet together, jump   33 both feet land together   34 never car and ground at once
    elif i in (32, 33, 34):
        k = smooth(seg(u, 0.4, d - 0.3)) if i == 32 else (1.0 if i == 33 else 0.0)
        cam(c, lerp(1.4, 1.3, seg(u, 0, d)), CARX - 300, G - 230, t=t)
        sky(c, t, 0.4); road(c, t); carat(c, CARX, G, t, occupant=False, charge=1.0); flame(c, CARX + 300, G - 180, 1.4, t)
        rings(c, CARX + 420, t, 0.6, n=6)
        if i == 34:
            x = CARX - 440; man(c, x, t, facing=1, fear=1.0, feet=((x - 30, G), (x + 30, G)), hands=(None, (CARX - 330, G - 230)))
            stroke(c, line((CARX - 330, G - 230), (x, G - 10)), YEL, 9, 1.0, glow=1.5, dash=(28, 40), phase=-t * 520)
            xmark(c, CARX - 330, G - 300, 60, seg(u, 0.3, 0.6), 1.0, w=14)
        else:
            x = lerp(CARX - 400, CARX - 640, k); y = G - 70 * (1 - k) - 230 * math.sin(k * math.pi) * (i == 32)
            sq = 0.3 * (i == 33) * max(0, 1 - u / 0.4) + 0.25 * (i == 32) * (1 - seg(k, 0.0, 0.15))   # knees bend to jump / to land
            hip = (x, y - LEG * PS * (1 - sq))
            figure(c, hip, PS, t, 1.0, facing=-1, gaze=-1, fear=0.5, arm_len=46, feet=((x - 8, y), (x + 8, y)), knee=(1, 1),
                   hands=(point(hip, PS, -1, 0, 30, -110), point(hip, PS, -1, 0, 36, -100)))
            stroke(c, line((x - 13, y - 4), (x + 13, y - 4)), GREEN, 6, 1.0, glow=1.3)
            if i == 33: stroke(c, circle(x, G - 4, 70 + 10 * math.sin(t * 8)), GREEN, 5, 1.0, glow=1.2)
    # ---------------- 35 then do not walk, do not run   36 shuffle, feet glued   37 tiny steps, out to 10 m
    elif i in (35, 36, 37):
        cam(c, 1.0 if i != 36 else lerp(1.7, 1.85, seg(u, 0, d)), CX if i != 36 else CX - 160, 560 if i != 36 else G - 120, t=t); sky(c, t, 0.0)
        if i == 36:
            road(c, t); rings(c, CX + 900, t, 0.8, n=8)
            xs = CX - 140 - 40 * seg(u, 0, d)
            legs_view(c, xs + 6 * math.sin(t * 9), t, 60 + 14 * math.sin(t * 9), s=0.55, cy=G)
            stroke(c, line((xs - 120, G + 30), (xs + 100, G + 30)), GREEN, 5, 0.9, glow=1.0, dash=(10, 10), phase=t * 60)
        else:
            rings(c, CX + 520, t, 1.0, n=8, gy=880, scale=1.0)
            if i == 35:
                legs_view(c, CX - 120, t, 360, s=0.9, live=1.0, cy=880); xmark(c, CX - 120, 620, 120, seg(u, 0.3, 0.6), 1.0, w=20)
            else:
                k = smooth(seg(u, 0.1, d - 0.2)); x = lerp(CX + 160, CX - 680, k)
                legs_view(c, x, t, 70, s=0.9, cy=880)
                tape(c, CX - 680, CX + 520, 360, "١٠ متر", seg(u, 0.3, 0.6), GREEN)
    # ---------------- 38 inside the car: safe   39 one wide step: danger
    elif i == 38:
        wide(lerp(1.55, 1.45, seg(u, 0, d)), CARX, G - 250, fear=0.0, look=0.0, safe=1.0, charge=1.0)
        check(c, CARX + 350, G - 480, 60, seg(u, 0.3, 0.6))
    elif i == 39:
        cam(c, 1.0, CX, 560, t=t); sky(c, t, 0.0)
        rings(c, CX - 380, t, 1.0, n=8, gy=880, scale=1.0)
        legs_view(c, CX + 160, t, 460, s=1.0, live=1.0, cy=880); xmark(c, CX + 160, 560, 120, seg(u, 0.3, 0.6), 1.0, w=20)
    # ---------------- 40 electricity is not hunting you, it is looking for a path   41 do not be the path
    elif i in (40, 41):
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 560, t=t); sky(c, t, 0.0)
        p = skia.Path(); p.moveTo(160, 220); p.cubicTo(700, 220, 520, 700, 1000, 700); p.cubicTo(1300, 700, 1300, 900, 1760, 900)
        stroke(c, p, DIM, 5, 0.6, glow=0.3, core=False); stroke(c, p, YEL, 9, 1.0, glow=1.5, dash=(30, 46), phase=-t * 500)
        stroke(c, line((120, 960), (1800, 960)), DIM, 4, 0.6, glow=0.2, core=False)
        man(c, 1000, t, y=960, s=1.25, facing=-1, gaze=-0.5, fear=0.4 if i == 40 else 0.0, tremble=0.0)
        if i == 41:
            q = skia.Path(); q.moveTo(1000, 700); q.lineTo(1000, 960); stroke(c, q, RED, 7, 1.0, glow=1.2)
            xmark(c, 1000, 820, 90, seg(u, 0.25, 0.55), 1.0, w=18)
    # ---------------- 42 brand
    else:
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); sky(c, t)
        N.bolt(c, CX + 840, 180, CX + 800, 840, eout(seg(u, 0.05, 0.3)), 1.0, seed=5)
    c.restore()

    # ================= words on screen =================
    if i == 0: C("عمود النور وقع… والسلك نزل على عربيتك", -1.0, px=84)
    elif i == 1: C("مفيش شرار… مفيش صوت", 0.0, color=DIM, px=100)
    elif i == 2: C("فتفتح الباب… وتنزل رجلك", 0.0)
    elif i == 3: k = seg(u, 0.4, 0.65); big(c, "ودي آخر خطوة في حياتك", 300, 140, RED, out(k), k)
    elif i == 4: C("مخك بيقولك: اهرب", 0.0, color=YEL, px=104)
    elif i == 5: C("والسلك شكله ميت", 0.0, color=DIM, px=104)
    elif i == 6: C("السلك الساكت… ممكن يكون شغال", 0.0, color=YEL)
    elif i == 7:
        C("آلاف الفولتات… من غير أي علامة", 0.0, color=RED, px=88)
    elif i == 8: C("طول ما انت جوه… انت في أمان", 0.0, color=GREEN)
    elif i == 9: C("الكهربا ماشية على الحديد من برّه", 0.0, color=CYAN)
    elif i == 10: C("جسمك كله على نفس الجهد", 0.0, color=GREEN)
    elif i == 11: C("الكهربا بتمشي بين مكانين مختلفين", 0.0, color=YEL, px=88)
    elif i == 12: C("الخطر: لما تلمس حاجتين مع بعض", 0.0, color=RED)
    elif i == 13:
        wb = wt(13, "ورجلك", 1.2); C("إيدك على العربية", 0.0, wb - 0.1, px=100); C("ورجلك على الأرض", wb, color=RED, px=100)
    elif i == 14: C("جسمك بيبقى هو السلك", 0.0, color=RED, px=104)
    elif i == 15: C("والكهربا كلها بتعدي منك", 0.0, color=RED, px=100)
    elif i == 16: C("وفيه خطر تاني… أغرب", 0.0, color=YEL, px=104)
    elif i == 17: C("الأرض نفسها بقت مكهربة", 0.0, color=RED, px=104)
    elif i == 18: C("الكهربا بتمشي في الأرض في دواير", 0.0, color=YEL)
    elif i == 19:
        wb = wt(19, "وكل", 1.3); C("جنب العربية: الجهد عالي", 0.0, wb - 0.1, color=RED, px=96); C("وكل ما تبعد… بيقل", wb, color=YEL, px=96)
    elif i == 20: C("كل حتة في الأرض ليها جهد مختلف", 0.0)
    elif i == 21: C("رجل هنا… ورجل هناك", 0.0, px=104)
    elif i == 22: C("من رجل… للتانية", 0.0, color=YEL, px=110)
    elif i == 23:
        wa = wt(23, "جهد", 0.8); C("ده اسمه…", 0.0, wa - 0.1)
        if u >= wa: k = seg(u, wa, wa + 0.25); tx(c, "جهد الخطوة", CX, 260, 200, YEL, out(k), k, maxw=1400)
    elif i == 24: C("خطوتك تكبر… الكهربا تزيد", 0.0, color=RED, px=100)
    elif i == 25: tx(c, "١", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("خليك جوه العربية", 0.3, color=GREEN, px=110)
    elif i == 26: tx(c, "٢", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اتصل بالطوارئ", 0.3, color=YEL, px=110)
    elif i == 27: tx(c, "٣", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("شاور للناس تبعد", 0.3, px=104)
    elif i == 28: C("ما تخليش حد يلمس العربية", 0.0, color=RED, px=100)
    elif i == 29: C("طب لو العربية ولعت؟", 0.0, color=ORANGE, px=104)
    elif i == 30: C("ساعتها بس… اطلع", 0.0, color=ORANGE, px=110)
    elif i == 31:
        wb = wt(31, "وما", 1.0); C("افتح الباب", 0.0, wb - 0.1, px=104); C("وما تلمسش الحديد", wb, color=RED, px=104)
    elif i == 32:
        wb = wt(32, "ونط", 1.4); C("ضم رجليك على بعض", 0.0, wb - 0.1, color=GREEN, px=104); C("ونط", wb, color=YEL, px=140)
    elif i == 33: C("الرجلين الاتنين مع بعض", 0.0, color=GREEN, px=104)
    elif i == 34: C("ما تلمسش العربية والأرض في نفس الوقت", 0.0, color=RED, px=80)
    elif i == 35: C("ما تمشيش… وما تجريش", 0.0, color=RED, px=104)
    elif i == 36: C("زحلق رجليك… والاتنين لازقين", 0.0, color=GREEN, px=96)
    elif i == 37: C("خطوات صغيرة أوي… لحد عشرة متر", 0.0, color=GREEN)
    elif i == 38: C("جوه العربية: أمان", 0.0, color=GREEN, px=120)
    elif i == 39: C("خطوة واحدة واسعة: خطر", 0.0, color=RED, px=110)
    elif i == 40:
        wb = wt(40, "بتدور", 1.6); C("الكهربا مش بتدور عليك", 0.0, wb + 0.4, px=100)
        if u > wb + 0.5: C("بتدور على طريق", wb + 0.5, color=YEL, px=110)
    elif i == 41: k = seg(u, 0.15, 0.4); big(c, "ما تبقاش انت الطريق", 260, 170, RED, out(k), k)
    else:
        k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1.0)
        C("فيلم جديد كل أسبوع", wt(42, "فيلم", 3.4), d + 9, color=WHITE, px=80, y=840)


def pole_wire_front(c, t, live):
    w = wire_path()
    stroke(c, w, (240, 240, 240), 5, 1.0, glow=0.6)
    if live > 0: stroke(c, w, YEL, 5, live, glow=1.2, dash=(10, 130), phase=-t * 420)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, A1, E2 / 2, C2, A1], clock=(0, 3, 6), quiet=(T[3] + 1.0, T[4]),
                bright=[(T[25], T[29]), (T[38], K.END)], open_hit=T[0] - K.CUT + 0.75,
                hits=(T[3] + 0.6, T[15], T[17], T[23] + wt(23, "جهد", 0.8), T[39], T[41] + 0.15), chimes=(T[25], T[26], T[27]),
                risers=((T[2], T[3] + 0.6), (T[13], T[15]), (T[22], T[23] + wt(23, "جهد", 0.8))))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j03")
