# -*- coding: utf-8 -*-
"""Physics of Danger, film 10: "the pressure cooker". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9011_*.wav + json exist.
    python fisabil/cine/neon_j10.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
Physics: at about one extra atmosphere water boils at about 120 C. The water inside is superheated relative to the
outside boiling point; forcing the lid drops the pressure at once and the water flashes to steam, spraying out with
the food. Safe use: heat off, let it cool or release through the valve as the manual says, never force the lid,
keep the valve clean, fill to two thirds at most (half for beans and rice, which foam).
"""
import math, os, sys
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
import rig as R
from rig import figure, point, LEG
from neon_j01 import arrow, ring, tx, wt

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9011"; SCRIPT = os.path.join(HERE, "films", "J10_pressure_cooker.md")
SECTION = {4, 10, 17, 22, 25}
BG = skia.Color(10, 10, 14)
TOPY = 860                                      # counter / stove top
PX = 1000                                       # pot centre x
WATER = (60, 140, 230)


def deg(n): return "°" + ar_num(n)


def stove(c, t, a=1.0, flame=1.0):
    stroke(c, line((-100, TOPY), (W + 100, TOPY)), WHITE, 7, a, glow=0.3)
    stroke(c, line((PX - 260, TOPY), (PX + 260, TOPY)), DIM, 12, a, glow=0.2)
    for j in range(7):
        if flame <= 0: break
        fx = PX - 180 + j * 60; hh = (34 + 8 * math.sin(t * 11 + j * 1.3)) * flame
        fl = skia.Path(); fl.moveTo(fx - 13, TOPY - 6); fl.quadTo(fx, TOPY - 6 - hh, fx + 13, TOPY - 6)
        fill(c, fl, CYAN, a * flame); glow_blob(c, fx, TOPY - 20, 30, CYAN, 0.35 * a * flame)


def pot(c, t, a=1.0, s=1.4, inside=False, level=0.55, boil=0.0, temp=None, p=0.0, lid=True, lid_rot=0.0, lid_off=(0, 0),
        whistle=0.0, food=True, valve_dirt=0.0, open_pot=False, bottom=TOPY - 10):
    """Pressure cooker (or open pot) cut away: water to `level` (0..1 of the body), bubbles with `boil`, `p` = inner pressure
    drawn as arrows pushing on the walls, lid with handle, weight valve hissing with `whistle`."""
    w, h = 240 * s, 300 * s
    x0, x1, y1 = PX - w, PX + w, bottom; y0 = y1 - h
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 34 * s, 34 * s)
    fill(c, body, (18, 19, 26), a)
    if inside:
        c.save(); c.clipPath(body, True)
        wy = y1 - h * level
        wr = skia.Rect.MakeLTRB(x0, wy, x1, y1)
        c.drawRect(wr, skia.Paint(Color=col(WATER, 0.28 * a)))
        stroke(c, line((x0, wy), (x1, wy)), CYAN, 5, a, glow=0.8)
        if food:
            for j in range(7):
                fx = x0 + 60 * s + (j * 71 * s) % (2 * w - 120 * s); fy = y1 - 40 * s - (j * 37 * s) % (h * level * 0.6)
                c.drawCircle(fx, fy, 22 * s, skia.Paint(AntiAlias=True, Color=col(ORANGE, 0.75 * a)))
        for j in range(int(18 * boil)):
            ph = (t * 1.4 + j * 0.173) % 1.0; bx = x0 + 30 * s + ((j * 0.618) % 1.0) * (2 * w - 60 * s)
            by = lerp(y1 - 20 * s, wy + 10, ph)
            stroke(c, circle(bx, by, (5 + 8 * ph) * s), WHITE, 3, a * boil * (1 - 0.5 * ph), glow=0.5, core=False)
        c.restore()
        if temp is not None: tx(c, deg(temp), PX, y1 - h * level * 0.45, 96 * s, heat(temp), a, 1, maxw=2 * w)
    stroke(c, body, WHITE, 7, a)
    for sg in (-1, 1): stroke(c, line((PX + sg * w, y0 + 50 * s), (PX + sg * (w + 70 * s), y0 + 50 * s)), WHITE, 12, a)
    if p > 0:
        for j in range(6):
            an = math.radians(-160 + j * 28); ph = (t * 1.2 + j / 6) % 1.0
            r0 = 0.5 * w; r1 = 0.5 * w + 120 * s * p
            cx_, cy_ = PX, y0 + h * 0.45
            arrow(c, cx_ + r0 * math.cos(an), cy_ + r0 * math.sin(an) * 0.8, cx_ + r1 * math.cos(an), cy_ + r1 * math.sin(an) * 0.8, RED, 6, a * p * (0.5 + 0.5 * math.sin(t * 6 + j)), head=16)
    if open_pot or not lid: return
    c.save(); c.translate(lid_off[0], lid_off[1]); c.rotate(lid_rot, PX, y0)
    ld = skia.Path(); ld.moveTo(x0 - 16 * s, y0 + 6); ld.quadTo(PX, y0 - 70 * s, x1 + 16 * s, y0 + 6); ld.close()
    fill(c, ld, (22, 23, 30), a); stroke(c, ld, WHITE, 7, a)
    stroke(c, line((PX + 0.2 * w, y0 - 40 * s), (x1 + 200 * s, y0 - 40 * s)), WHITE, 16, a)         # long handle
    vx, vy = PX - 0.15 * w, y0 - 52 * s
    vv = skia.Path(); vv.addRoundRect(skia.Rect.MakeLTRB(vx - 18 * s, vy - 46 * s, vx + 18 * s, vy), 8 * s, 8 * s)
    stroke(c, vv, YEL if whistle > 0 else WHITE, 6, a, glow=0.6 + whistle)
    if valve_dirt > 0:
        for j in range(5): c.drawCircle(vx - 10 * s + (j * 7 % 20) * s, vy - 10 * s - (j * 9 % 30) * s, 5 * s, skia.Paint(AntiAlias=True, Color=col((120, 90, 60), valve_dirt * a)))
    c.restore()
    if whistle > 0:
        for j in range(5):
            ph = (t * 1.6 + j / 5) % 1.0
            glow_blob(c, vx + lid_off[0] + 20 * math.sin(j * 2 + t * 5), vy + lid_off[1] - 60 * s - 260 * ph * s, 50 * s + 40 * ph * s, WHITE, 0.45 * whistle * (1 - ph) * a)


def heat(T):
    if T <= 100: return CYAN
    k = clamp((T - 100) / 20.0)
    return tuple(int(lerp(ORANGE[j], RED[j], k)) for j in range(3))


def fountain(c, t, k, a=1.0, top=None):
    """The flash boil: steam and food shooting up out of the pot."""
    y0 = TOPY - 440
    for j in range(26):
        ph = (k * 1.6 + j * 0.091) % 1.0 if k < 1 else (t * 0.9 + j * 0.091) % 1.0
        sp = 0.6 + (j * 0.37) % 0.6; ang = math.radians(-90 + ((j * 23) % 50 - 25))
        x = PX + math.cos(ang) * 700 * ph * sp; y = y0 + math.sin(ang) * 700 * ph * sp + 400 * ph * ph
        if j % 3 == 0: c.drawCircle(x, y, 14, skia.Paint(AntiAlias=True, Color=col(ORANGE, a * (1 - ph))))
        else: glow_blob(c, x, y, 50 + 60 * ph, WHITE, 0.55 * a * (1 - ph))


def bp_chart(c, t, k, a=1.0):
    """Boiling point against pressure: 1 atm -> 100, about 2 atm -> about 120."""
    x0, y0, x1, y1 = 520, 880, 1480, 330
    stroke(c, line((x0, y0), (x1 + 40, y0)), DIM, 5, a, glow=0.2); stroke(c, line((x0, y0), (x0, y1 - 40)), DIM, 5, a, glow=0.2)
    X = lambda p: lerp(x0, x1, (p - 0.5) / 2.0); Y = lambda T: lerp(y0, y1, (T - 80) / 50.0)
    pts = skia.Path(); first = True
    for j in range(41):
        p = 0.6 + 1.8 * j / 40; T = 100 + 23.8 * math.log(p) / math.log(2.0) * (1 - 0.06 * math.log(p))
        (pts.moveTo if first else pts.lineTo)(X(p), Y(T)); first = False
    stroke(c, pts, ORANGE, 8, a, glow=0.9, trim=(0.0, clamp(k)))
    for p, T, lab in ((1.0, 100, "ضغط عادي"), (2.0, 120, "ضغط الحلة")):
        kk = seg(k, (p - 0.6) / 1.8 - 0.05, (p - 0.6) / 1.8 + 0.1)
        c.drawCircle(X(p), Y(T), 16, skia.Paint(AntiAlias=True, Color=col(heat(T + 0.1), a * kk)))
        stroke(c, line((X(p), y0), (X(p), Y(T))), DIM, 3, a * kk, glow=0, dash=(12, 10))
        stroke(c, line((x0, Y(T)), (X(p), Y(T))), DIM, 3, a * kk, glow=0, dash=(12, 10))
        tx(c, deg(T), x0 - 100, Y(T), 60, heat(T + 0.1), a * kk, 1, maxw=200)
        tx(c, lab, X(p), y0 + 60, 50, DIM, a * kk, 1, maxw=320)


def fill_lines(c, t, k, a=1.0):
    pot(c, t, a, 1.5, inside=True, level=lerp(0.2, 0.66, k), food=False, lid=False, bottom=TOPY - 10)
    h = 300 * 1.5; y1 = TOPY - 10
    for frac, lab, cc in ((2 / 3, "تلتين", GREEN), (0.5, "نص", YEL)):
        y = y1 - h * frac
        stroke(c, line((PX - 380, y), (PX + 380, y)), cc, 5, a, glow=0.8, dash=(20, 14))
        tx(c, lab, PX + 520, y, 64, cc, a, 1, maxw=260)


# ------------------------------------------------------------------ the kitchen with a person (people-scale shots)
KX, KFL, KS, KP = 1180, 1040, 2.0, 0.42         # pot centre x, floor, person scale, pot scale
KTOP = KFL - 250                                # counter top
KW, KH = 240 * KP, 300 * KP
KY0 = KTOP - 8 - KH                             # top of the pot body
HANDLE = (KX - (KW + 200 * KP) + 14, KY0 - 40 * KP)   # end of the long lid handle (it points toward the cook)
VALVE = (KX + 0.15 * KW, KY0 - 52 * KP - 30 * KP)
KNOB = (KX - 60, KTOP + 52)
COOK = (KX - 470, KFL - LEG * KS)               # the cook's hip


def kitchen(c, t, flame=0.0, a=1.0, **potkw):
    c.drawPaint(skia.Paint(Color=BG))
    glow_blob(c, KX - 200, KTOP - 200, 800, (40, 44, 60), 0.5 * a)
    stroke(c, line((-200, KFL), (W + 200, KFL)), DIM, 6, a, glow=0.2)
    ct = skia.Path(); ct.addRect(skia.Rect.MakeLTRB(KX - 330, KTOP, W + 100, KFL)); fill(c, ct, (16, 17, 22), a)
    stroke(c, line((KX - 330, KTOP), (W + 100, KTOP)), WHITE, 7, a, glow=0.3); stroke(c, line((KX - 330, KTOP), (KX - 330, KFL)), WHITE, 5, a, glow=0.2)
    stroke(c, circle(KNOB[0], KNOB[1], 18), WHITE, 5, a, glow=0.4)
    stroke(c, line((KX - 160, KTOP - 4), (KX + 160, KTOP - 4)), DIM, 9, a, glow=0.2)
    for j in range(5):
        if flame <= 0: break
        fx = KX - 100 + j * 50; hh = (18 + 5 * math.sin(t * 11 + j * 1.3)) * flame
        fl = skia.Path(); fl.moveTo(fx - 9, KTOP - 8); fl.quadTo(fx, KTOP - 8 - hh, fx + 9, KTOP - 8); fill(c, fl, CYAN, a * flame)
        glow_blob(c, fx, KTOP - 16, 20, CYAN, 0.35 * a * flame)
    c.save(); c.translate(KX, 0); c.scale(-1, 1); c.translate(-PX, 0)          # mirrored: the handle points to the cook
    potkw.setdefault("bottom", KTOP - 8)
    pot(c, t, a, KP, **potkw)
    c.restore()


def cook(c, t, hands=(None, None), lean=0.0, fear=0.0, red=0.0, dx=0.0, a=1.0, **kw):
    figure(c, (COOK[0] + dx, COOK[1]), KS, t, a, facing=1, lean=lean, hands=hands, fear=fear, red=red, arm_len=50, **kw)


def burst(c, t, k, a=1.0, toward=None):
    """Steam + bits of food blasting up out of the open pot (k = time since it blew, 0..1)."""
    y0 = KY0
    for j in range(22):
        ph = clamp(k * 1.4 - (j % 5) * 0.06); sp = 0.6 + (j * 0.37) % 0.6
        ang = math.radians(-90 - 35 + (j * 23) % 70)
        x = KX + math.cos(ang) * 520 * ph * sp; y = y0 + math.sin(ang) * 520 * ph * sp + 260 * ph * ph
        if j % 3 == 0: c.drawCircle(x, y, 10, skia.Paint(AntiAlias=True, Color=col(ORANGE, a * (1 - ph) * (ph > 0))))
        else: glow_blob(c, x, y, 40 + 50 * ph, WHITE, 0.6 * a * (1 - ph) * (ph > 0))


def booklet(c, x, y, a=1.0):
    bk = skia.Path(); bk.addRoundRect(skia.Rect.MakeLTRB(x - 40, y - 54, x + 40, y + 54), 6, 6)
    fill(c, bk, (30, 28, 14), a); stroke(c, bk, YEL, 4, a, glow=0.5)
    for j in range(4): stroke(c, line((x - 26, y - 30 + j * 20), (x + 26, y - 30 + j * 20)), YEL, 2, a, glow=0)


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # food's done, in a hurry: checks the watch, foot tapping
        cam(c, lerp(1.0, 1.1, seg(u, 0, d)), KX - 220, 640, t=t); kitchen(c, t, whistle=0.6)
        wr = point(COOK, KS, 1, 0, 56, -112)
        tap = (COOK[0] + 34, KFL - 14 * max(0, math.sin(t * 8)))
        cook(c, t, hands=(None, wr), feet=(None, tap), head_tilt=26)
    elif i == 1:                                 # still whistling
        cam(c, lerp(1.4, 1.5, seg(u, 0, d)), PX - 40, TOPY - 420, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, whistle=1.0)
    elif i == 2:                                 # forcing the lid: both hands on the handle, straining
        cam(c, lerp(1.45, 1.55, seg(u, 0, d)), KX - 260, KY0 - 40, shake=2 * seg(u, 0.4, d), t=t)
        jerk = math.sin(t * 9) * seg(u, 0.2, d)
        kitchen(c, t, whistle=0.9, lid_rot=-4 * jerk)
        h = (HANDLE[0], HANDLE[1] + 10 * jerk)
        cook(c, t, hands=((h[0] + 40, h[1]), h), lean=14 + 4 * jerk, fear=0.15, tremble=0.6, fist=(True, True))
    elif i == 3:                                 # the lid flies, the cook is thrown back
        w0 = wt(3, "الغطا", 0.6); k = seg(u, w0, w0 + 0.5); kb = seg(u, w0, w0 + 1.2)
        cam(c, lerp(1.05, 1.12, seg(u, 0, d)), KX - 200, 600, shake=18 * (k > 0) * (1 - seg(u, w0 + 0.6, w0 + 1.4)), t=t)
        kitchen(c, t, lid_off=(-260 * eout(k), -620 * eout(k)), lid_rot=-120 * k, lid=k < 1)
        if k > 0: burst(c, t, kb)
        hk = eout(kb)
        hands = ((HANDLE[0] + 40, HANDLE[1]), HANDLE) if k <= 0 else (point(COOK, KS, 1, -20 * hk, 30, -200), point(COOK, KS, 1, -20 * hk, 50, -170))
        cook(c, t, hands=hands, lean=14 - 34 * hk, fear=1.0 * (k > 0), dx=-90 * hk, red=0.5 * hk)
        if 0 < k < 0.2: c.drawPaint(skia.Paint(Color=skia.Color(255, 255, 255, int(160 * (1 - k / 0.2)))))
    elif i in (4, 5):                            # an open pot boils at 100 and stays there
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=1.0 + 0.6 * (i == 5) * seg(u, 0.3, 1.0))
        pot(c, t, s=1.5, inside=True, boil=1.0, temp=100, open_pot=True, food=False)
        for j in range(6):
            ph = (t * 0.7 + j / 6) % 1.0; glow_blob(c, PX - 160 + j * 60, TOPY - 360 - 200 * ph, 50, WHITE, 0.35 * (1 - ph))
        if i == 5: xmark(c, PX + 660, 500, 60, seg(u, 0.8, 1.1), 1.0, w=12); tx(c, deg(101), PX + 660, 500, 70, DIM, seg(u, 0.5, 0.8), 1, maxw=200)
    elif i in (6, 7):                            # sealed: steam has nowhere to go, pressure rises
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t)
        pp = seg(u, 0.3, d) if i == 6 else 1.0
        pot(c, t, s=1.5, inside=True, boil=0.6, p=pp, food=False)
        if i == 7:
            k = seg(u, 0.3, 0.7); tx(c, "× " + ar_num(2), PX + 680, 420, 140, RED, k, k, maxw=400)
            tx(c, "ضغط", PX + 680, 560, 60, RED, k, 1, maxw=300)
    elif i == 8:                                 # boiling point rises to about 120
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); bp_chart(c, t, seg(u, 0.2, d - 0.3))
    elif i == 9:                                 # food cooks faster
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t)
        pot(c, t, s=1.5, inside=True, boil=0.5, temp=120, p=0.4)
        ring(c, PX + 680, 520, 110, (t * 0.5) % 1.0, "", GREEN, 1.0)
        arrow(c, PX + 680, 520, PX + 680, 440, GREEN, 6, 1.0, head=14)
    elif i in (10, 11, 12):                      # the water is at 120, above the outside boiling point; it is waiting
        cam(c, lerp(1.05, 1.1, seg(u, 0, d)), PX + 100, TOPY - 300, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, s=1.5, inside=True, boil=0.15, temp=120, p=0.5)
        if i >= 11:
            k = seg(u, 0.2, 0.5); sx = PX + 560
            stroke(c, line((sx, 820), (sx, 360)), DIM, 6, k, glow=0.2)
            for T_, yy, lab in ((100, 680, "برّه"), (120, 460, "جوه")):
                stroke(c, line((sx - 30, yy), (sx + 30, yy)), heat(T_ + 0.1) if T_ > 100 else CYAN, 8, k, glow=0.8)
                tx(c, lab + " " + deg(T_), sx + 170, yy, 54, heat(T_ + 0.1) if T_ > 100 else CYAN, k, 1, maxw=280)
        if i == 12:
            for j in range(4):
                ph = (t * 1.5 + j / 4) % 1.0; stroke(c, circle(PX, TOPY - 200, 220 + 30 * ph), YEL, 3, 0.5 * (1 - ph), glow=0.6)
    elif i in (13, 14):                          # forced open: pressure drops at once, everything boils together
        k = seg(u, 0.2, 0.6)
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), PX + 100, TOPY - 300, shake=6 * (i == 14), t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        if i == 13: pot(c, t, s=1.5, inside=True, boil=0.15, temp=120, p=0.5 * (1 - k), lid_off=(0, -60 * k), lid_rot=-8 * k)
        else: pot(c, t, s=1.5, inside=True, boil=1.0, temp=120, lid=False)
        if i == 13: arrow(c, PX + 560, 380, PX + 560, 700, RED, 12, k, head=34); tx(c, "ضغط", PX + 700, 540, 60, RED, k, 1, maxw=240)
    elif i == 15:                                # flashes to steam, a fountain with the food, at 120
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 540, shake=8, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, s=1.4, inside=True, boil=1.0, lid=False, level=0.4)
        fountain(c, t, 1.0)
    elif i == 16:                                # ...onto your face and hands, at 120
        k = seg(u, 0.15 * d, 0.9 * d)
        cam(c, lerp(1.45, 1.55, seg(u, 0, d)), KX - 380, KY0 - 100, shake=6 * (1 - k), t=t)
        kitchen(c, t, lid=False)
        burst(c, t, 0.35 + 0.5 * k)
        hk = eout(seg(u, 0.1 * d, 0.5 * d))
        face = point(COOK, KS, 1, 20 - 40 * hk, 44, -180)
        hands = (point(COOK, KS, 1, 20 - 40 * hk, 70, -190), point(COOK, KS, 1, 20 - 40 * hk, 64, -150))
        for hp in hands + (face,): glow_blob(c, hp[0], hp[1], 70, RED, 0.6 * hk)
        cook(c, t, hands=hands, lean=20 - 40 * hk, fear=1.0, red=hk, dx=-60 * hk, eyes=0.2)
        tx(c, deg(120), KX + 260, KY0 - 150, 110, RED, seg(u, 0.4 * d, 0.7 * d), seg(u, 0.4 * d, 0.8 * d), maxw=400)
    elif i == 17:                                # 1: never open it while it whistles: the hand stops
        cam(c, lerp(1.35, 1.42, seg(u, 0, d)), KX - 260, KY0 - 60, t=t); kitchen(c, t, whistle=1.0)
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); back_ = smooth(seg(u, 0.65 * d, 1.0 * d))
        rest = point(COOK, KS, 1, 0, 30, -40)
        h = (lerp(rest[0], HANDLE[0], k * (1 - back_)), lerp(rest[1], HANDLE[1] - 20, k * (1 - back_)))
        cook(c, t, hands=(None, h), lean=10 * k * (1 - back_))
        xmark(c, HANDLE[0] + 20, HANDLE[1] - 60, 70, seg(u, 0.4 * d, 0.6 * d), 1.0, w=12)
    elif i == 18:                                # 2: turns the heat off, steps back, lets it calm
        cam(c, lerp(1.2, 1.26, seg(u, 0, d)), KX - 280, 700, t=t)
        turn = seg(u, 0.3 * d, 0.6 * d); off = seg(u, 0.45 * d, 0.7 * d); step = smooth(seg(u, 0.75 * d, 1.3 * d))
        kitchen(c, t, flame=1.0 - off, whistle=1.0 - seg(u, 0.9, d))
        rest = point(COOK, KS, 1, 0, 30, -40)
        k = smooth(seg(u, 0.05 * d, 0.3 * d)) * (1 - step)
        h = (lerp(rest[0], KNOB[0], k), lerp(rest[1], KNOB[1], k))
        cook(c, t, hands=(None, h), lean=24 * k, dx=-120 * step, feet=((COOK[0] - 120 * step - 10, KFL), (COOK[0] - 120 * step + 14, KFL)) if step > 0 else (None, None))
        if turn > 0: stroke(c, line(KNOB, (KNOB[0] + 18 * math.cos(math.radians(-90 + 90 * turn)), KNOB[1] + 18 * math.sin(math.radians(-90 + 90 * turn)))), YEL, 5, 1.0, glow=0.8)
        ring(c, KX + 330, 380, 80, seg(u, 1.0, d + 1), "", CYAN, seg(u, 0.9 * d, 1.2 * d))
    elif i == 19:                                # or lets the steam out through the valve, manual in the other hand
        cam(c, lerp(1.5, 1.58, seg(u, 0, d)), KX - 200, KY0 - 80, t=t)
        k = seg(u, 0.3 * d, 0.6 * d)
        kitchen(c, t, whistle=0.3 + 0.7 * k)
        vt = (VALVE[0] - 6, VALVE[1] - 14 - 10 * k)
        bkp = point(COOK, KS, 1, 8, 60, -110)
        cook(c, t, hands=(bkp, vt), lean=10)
        booklet(c, bkp[0] + 20, bkp[1] - 30, seg(u, 0.0 * d, 0.2 * d))
        for j in range(5):                          # the jet goes up and away from the hand
            ph = (t * 2.2 + j / 5) % 1.0
            glow_blob(c, VALVE[0] + 30 + 160 * ph, VALVE[1] - 40 - 200 * ph, 30 + 40 * ph, WHITE, 0.6 * k * (1 - ph))
    elif i == 20:                                # 3: pressure gone: the lid turns and lifts off easily
        cam(c, lerp(1.4, 1.46, seg(u, 0, d)), KX - 260, KY0 - 80, t=t)
        k = smooth(seg(u, 0.45, d - 0.4)); tw = smooth(seg(u, 0.2 * d, 0.45 * d))
        kitchen(c, t, lid_off=(-60 * k, -150 * k), lid_rot=-8 * tw)
        h = (HANDLE[0] - 60 * k, HANDLE[1] - 150 * k)
        cook(c, t, hands=((h[0] + 40, h[1]), h), lean=12 - 6 * k)
        check(c, KX + 300, KY0 - 260, 44, seg(u, d - 0.8, d - 0.4))
    elif i == 21:                                # still tight? there's still pressure: let go and wait
        cam(c, lerp(1.4, 1.46, seg(u, 0, d)), KX - 260, KY0 - 80, t=t)
        tug = seg(u, 0.1 * d, 0.55 * d); let = smooth(seg(u, 0.6 * d, 0.9 * d))
        kitchen(c, t, lid_rot=-1.2 * math.sin(t * 24) * tug * (1 - let), p=0.3)
        rest = point(COOK, KS, 1, 0, 30, -40)
        h = (lerp(HANDLE[0], rest[0], let), lerp(HANDLE[1] + 4 * math.sin(t * 24) * (1 - let), rest[1], let))
        cook(c, t, hands=((h[0] + 40, h[1]) if let < 0.5 else None, h), lean=16 * (1 - let), tremble=0.4 * tug * (1 - let), fist=(True, True))
        ring(c, KX + 300, KY0 - 240, 80, seg(u, 1.0, d), "", YEL, seg(u, 0.9 * d, 1.2 * d))
    elif i == 22:                                # clean the valve every time: a hand scrubs it with a small brush
        cam(c, lerp(1.9, 2.0, seg(u, 0, d)), PX - 40, TOPY - 470, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        k = seg(u, 0.4, d - 0.4); pot(c, t, valve_dirt=1.0 - k)
        vx, vy = PX - 0.15 * 336, TOPY - 10 - 420 - 52 * 1.4
        sc = 12 * math.sin(t * 14) * (0 < k < 1)
        bx, by = vx + 26 + sc, vy - 70
        bx, by = vx + 30 + sc, vy - 10
        stroke(c, line((bx, by), (bx + 190, by + 40)), GREEN, 9, 1.0, glow=0.5)
        for q in range(5): stroke(c, line((bx - 2, by - 14 + 7 * q), (bx - 22, by - 16 + 7 * q)), GREEN, 3, 1.0, glow=0.4)
        R.palm(c, bx + 170, by + 36, 0.9, 1.0, ang=190)
        for j in range(4):
            ph = (t * 1.5 + j / 4) % 1.0
            c.drawCircle(vx - 10 + 14 * j, vy - 20 + 140 * ph, 5, skia.Paint(AntiAlias=True, Color=col((120, 90, 60), (1 - ph) * (0 < k < 1))))
        check(c, vx - 110, vy - 30, 30, seg(u, d - 0.6, d - 0.3))
    elif i in (23, 24):                          # two thirds; half for beans and rice
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        fill_lines(c, t, seg(u, 0.2, 1.2) if i == 23 else 1.0)
        if i == 24:
            for j in range(10):
                ph = (t * 0.8 + j * 0.1) % 1.0
                stroke(c, circle(PX - 300 + j * 64, TOPY - 10 - 450 * 0.5 - 30 * ph, 12 + 6 * ph), WHITE, 3, (1 - ph), glow=0.4, core=False)
    elif i in (25, 26):                          # pressure cooks the food ... and waits for a mistake
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t)
        pot(c, t, s=1.5, inside=True, boil=0.5, temp=120, p=0.6 if i == 26 else 0.3)
        if i == 26: glow_blob(c, PX, TOPY - 200, 420, RED, 0.25 + 0.1 * math.sin(t * 4))
    elif i == 27:                                # off. wait. open when it opens by itself
        ws = [wt(27, "اطفي", 0.1), wt(27, "استنى", 0.8), wt(27, "افتح", 1.6)]
        ph = 0 if u < ws[1] else (1 if u < ws[2] else 2)
        cam(c, 1.3, KX - 260, 700, t=t)
        rest = point(COOK, KS, 1, 0, 30, -40)
        if ph == 0:
            kitchen(c, t, flame=1.0 - seg(u, ws[0] + 0.3, ws[0] + 0.6)); cook(c, t, hands=(None, KNOB), lean=24)
        elif ph == 1:
            kitchen(c, t); cook(c, t, hands=(None, None), dx=-100); ring(c, KX + 300, 420, 80, seg(u, ws[1], ws[2]), "", YEL, 1.0)
        else:
            k = smooth(seg(u, ws[2] + 0.3, ws[2] + 1.0)); kitchen(c, t, lid_off=(-60 * k, -150 * k))
            h = (HANDLE[0] - 60 * k, HANDLE[1] - 150 * k); cook(c, t, hands=((h[0] + 40, h[1]), h), lean=12)
        for j, wa in enumerate(ws): check(c, 1450 + 0 * j, 300 + 0 * j, 0.0001, 0.0)
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0); pot(c, t)
        else:                                    # teaser: someone choking at the table
            v = u - wa; cam(c, lerp(1.2, 1.05, eout(seg(v, 0, 1.4))), CX, 600, t=t); c.drawPaint(skia.Paint(Color=BG))
            stroke(c, line((300, 760), (1300, 760)), WHITE, 8, 1.0, glow=0.3)
            for lx in (380, 1220): stroke(c, line((lx, 760), (lx, 960)), WHITE, 6, 1.0)
            hip = (760, 960 - LEG * 1.3); th = point(hip, 1.3, 1, 8, *R.THROAT)
            figure(c, hip, 1.3, t, facing=1, lean=8, head_tilt=-14, hands=((th[0] - 4, th[1] + 4), (th[0] + 8, th[1] + 10)), fear=1.0, red=1.0)
            figure(c, (1500, 960 - LEG * 1.3), 1.3, t, facing=-1, lean=-6, fear=0.5)
    c.restore()

    # ================= words =================
    if i == 0: C("الأكل خلص… وانت مستعجل", -1.0, px=100)
    elif i == 1: C("والحلة لسه بتصفر", 0.0, color=YEL, px=108)
    elif i == 2: C("وانت بتلف الغطا بالعافية", 0.0, color=ORANGE, px=100)
    elif i == 3: C("وفي ثانية… الغطا طار", 0.0, color=RED, px=108)
    elif i == 4: C("الحلة العادية بتغلي على ١٠٠ درجة", 0.0, color=CYAN, px=92)
    elif i == 5: C("ومش بتعدي المية مهما ولعت النار", 0.0, px=94)
    elif i == 6: C("في حلة الضغط البخار مش لاقي مكان يخرج", 0.0, color=YEL, px=86)
    elif i == 7: C("فالضغط جوه بيعلى… لحد الضعف تقريبا", 0.0, color=RED, px=92)
    elif i == 8: C("والمية تغلي على ١٢٠ درجة", 0.0, color=ORANGE, px=100)
    elif i == 9: C("علشان كده الأكل بيستوي أسرع", 0.0, color=GREEN, px=98)
    elif i == 10: C("المية جوه دلوقتي على ١٢٠", 0.0, color=ORANGE, px=100)
    elif i == 11: C("أسخن من درجة الغليان برّه", 0.0, color=RED, px=100)
    elif i == 12: C("هي بس مستنية الضغط يقل", 0.0, color=YEL, px=102)
    elif i == 13: C("لو فتحت بالعافية… الضغط بيقع في لحظة", 0.0, color=RED, px=88)
    elif i == 14: C("والمية كلها بتغلي مرة واحدة", 0.0, color=RED, px=98)
    elif i == 15: C("وتطلع بخار لفوق زي النافورة", 0.0, color=ORANGE, px=98)
    elif i == 16: C("ومعاها الأكل… على وشك وإيدك", 0.0, color=RED, px=98)
    elif i == 17: tx(c, "١", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("ما تفتحش الحلة وهي بتصفر", 0.3, color=RED, px=98)
    elif i == 18: tx(c, "٢", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اطفي النار… وسيبها تهدا", 0.3, color=GREEN, px=100)
    elif i == 19: C("أو طلع البخار من الصمام زي الكتالوج", 0.0, color=GREEN, px=90)
    elif i == 20: tx(c, "٣", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("الضغط خلص؟ الغطا هيتفتح لوحده", 0.3, color=GREEN, px=94)
    elif i == 21: C("لسه ماسك؟ لسه فيه ضغط… استنى", 0.0, color=YEL, px=96)
    elif i == 22: C("نضف الصمام كل مرة", 0.0, color=GREEN, px=106)
    elif i == 23: C("ما تملاش الحلة لآخرها… تلتين بس", 0.0, color=GREEN, px=94)
    elif i == 24: C("الفول والرز… نصها بس", 0.0, color=YEL, px=104)
    elif i == 25: C("الضغط بيستوي الأكل", 0.0, color=ORANGE, px=108)
    elif i == 26: C("بس هو كمان مستني أي غلطة", 0.0, color=RED, px=100)
    elif i == 27: C("اطفي… استنى… افتح لما يفتح لوحده", 0.0, color=GREEN, px=94)
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(28, "تعمل", 3.4)
            C("المرة الجاية: حد شرق قدامك وما بيعرفش يتنفس", wa, d - 0.2, px=80)
            C("تعمل إيه؟", wq, d + 9, color=YEL, px=110, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1010, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, A1], clock=(0, 4), quiet=(T[10], T[13]),
                bright=[(T[17], T[25]), (T[25], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[3] + 0.6, T[13] + 0.5, T[15], T[26]), chimes=(T[17], T[18], T[20]),
                risers=((T[1], T[3] + 0.6), (T[6], T[8]), (T[12], T[13] + 0.5)))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j10")
