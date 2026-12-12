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


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # in a hurry, the cooker still on
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 600, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, whistle=0.6); character(c, 400, TOPY, 1.2, t, look=0.6)
    elif i == 1:                                 # still whistling
        cam(c, lerp(1.4, 1.5, seg(u, 0, d)), PX - 40, TOPY - 420, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, whistle=1.0)
    elif i == 2:                                 # forcing the lid
        cam(c, lerp(1.05, 1.1, seg(u, 0, d)), PX - 160, TOPY - 330, shake=2 * seg(u, 0.4, d), t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        rot = 6 * math.sin(t * 9) * seg(u, 0.3, d)
        pot(c, t, whistle=0.8, lid_rot=rot)
        character(c, 460, TOPY, 1.2, t, look=0.8, fear=0.2, arm=(PX - 250, TOPY - 450))
    elif i == 3:                                 # the lid flies
        k = seg(u, wt(3, "الغطا", 0.6), wt(3, "الغطا", 0.6) + 0.5)
        cam(c, lerp(1.0, 1.1, seg(u, 0, d)), CX, 560, shake=18 * (k > 0) * (1 - seg(u, 1.2, 2.0)), t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, lid_off=(300 * eout(k), -700 * eout(k)), lid_rot=-90 * k)
        if k > 0: fountain(c, t, k)
        character(c, 460 - 120 * eout(k), TOPY, 1.2, t, look=0.8, fear=1.0 * (k > 0))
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
    elif i in (15, 16):                          # flashes to steam, a fountain with the food, at 120
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 540, shake=8, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, s=1.4, inside=True, boil=1.0, lid=False, level=0.4)
        fountain(c, t, 1.0)
        if i == 16:
            character(c, 460, TOPY, 1.2, t, look=0.8, fear=1.0)
            tx(c, deg(120), PX + 680, 420, 140, RED, seg(u, 0.4, 0.7), seg(u, 0.4, 0.8), maxw=420)
    elif i == 17:                                # 1: never open it while it whistles
        cam(c, lerp(1.05, 1.1, seg(u, 0, d)), PX - 160, TOPY - 330, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, whistle=1.0); character(c, 460, TOPY, 1.2, t, look=0.8, arm=(PX - 250, TOPY - 450))
        xmark(c, PX + 120, TOPY - 470, 120, seg(u, 0.5, 0.8), 1.0, w=16)
    elif i == 18:                                # 2: heat off, let it calm
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        stove(c, t, flame=1.0 - seg(u, 0.4, 0.8)); pot(c, t, whistle=1.0 - seg(u, 0.8, d))
        ring(c, PX + 680, 480, 110, seg(u, 0.9, d), "", CYAN, 1.0)
    elif i == 19:                                # or release through the valve, as the manual says
        cam(c, lerp(1.25, 1.3, seg(u, 0, d)), PX, TOPY - 400, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        pot(c, t, whistle=1.0)
        bk = skia.Path(); bk.addRoundRect(skia.Rect.MakeLTRB(PX + 420, TOPY - 700, PX + 600, TOPY - 480), 10, 10)
        stroke(c, bk, YEL, 6, seg(u, 0.6, 0.9), glow=0.6)
        for j in range(4): stroke(c, line((PX + 450, TOPY - 660 + j * 44), (PX + 570, TOPY - 660 + j * 44)), YEL, 3, seg(u, 0.6, 0.9), glow=0.2)
    elif i in (20, 21):                          # 3: when the pressure is gone the lid comes off easily; if it resists, wait
        cam(c, lerp(1.05, 1.1, seg(u, 0, d)), PX - 160, TOPY - 330, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        if i == 20:
            k = smooth(seg(u, 0.5, d - 0.3)); pot(c, t, lid_off=(0, -140 * k), lid_rot=-8 * k)
            character(c, 460, TOPY, 1.2, t, look=0.8, arm=(PX - 250, TOPY - 450 - 140 * k)); check(c, PX + 640, 330, 50, seg(u, d - 0.8, d - 0.4))
        else:
            pot(c, t, lid_rot=1.5 * math.sin(t * 20) * (1 - seg(u, 0.8, 1.2)), p=0.3)
            character(c, 460 - 80 * seg(u, 1.0, 1.6), TOPY, 1.2, t, look=0.8, arm=(PX - 250, TOPY - 450) if u < 1.0 else None)
            ring(c, PX + 540, 330, 90, seg(u, 1.2, d), "", YEL, 1.0)
    elif i == 22:                                # clean the valve every time
        cam(c, lerp(1.9, 2.0, seg(u, 0, d)), PX - 40, TOPY - 470, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0)
        k = seg(u, 0.4, d - 0.4); pot(c, t, valve_dirt=1.0 - k)
        vx, vy = PX - 0.15 * 336, TOPY - 10 - 420 - 52 * 1.4
        bx = vx + 20 * math.sin(t * 12) * (0 < k < 1); stroke(c, line((bx, vy - 40), (bx + 90, vy - 150)), GREEN, 10, 1.0 if 0 < k < 1 else 0.0, glow=0.6)
        check(c, vx + 150, vy - 90, 30, seg(u, d - 0.6, d - 0.3))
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
    elif i == 27:                                # off, wait, it opens on its own
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        ws = [wt(27, "اطفي", 0.1), wt(27, "استنى", 0.8), wt(27, "افتح", 1.6)]
        for j, (xx, wa) in enumerate(zip((1480, 960, 440), ws)):
            k = seg(u, wa, wa + 0.3)
            if j == 0:
                for q in range(3): fl = skia.Path(); fx = xx - 60 + q * 60; fl.moveTo(fx - 18, 700); fl.quadTo(fx, 600, fx + 18, 700); stroke(c, fl, CYAN, 6, k, glow=0.8)
                xmark(c, xx, 650, 90, seg(u, wa + 0.2, wa + 0.5), 1.0, w=12)
            elif j == 1: ring(c, xx, 650, 100, seg(u, wa, wa + 1.0), "", YEL, k)
            else:
                ld = skia.Path(); ld.moveTo(xx - 120, 720); ld.quadTo(xx, 620, xx + 120, 720); ld.close()
                c.save(); c.translate(0, -60 * k); stroke(c, ld, WHITE, 6, k); c.restore()
                stroke(c, line((xx - 130, 740), (xx + 130, 740)), WHITE, 6, k)
            check(c, xx, 880, 40, seg(u, wa + 0.3, wa + 0.6))
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); stove(c, t, flame=0.0); pot(c, t)
        else:                                    # teaser: someone choking at the table
            v = u - wa; cam(c, lerp(1.2, 1.05, eout(seg(v, 0, 1.4))), CX, 600, t=t); c.drawPaint(skia.Paint(Color=BG))
            stroke(c, line((300, 760), (1300, 760)), WHITE, 8, 1.0, glow=0.3)
            for lx in (380, 1220): stroke(c, line((lx, 760), (lx, 960)), WHITE, 6, 1.0)
            character(c, 760, 960, 1.3, t, look=0.4, fear=1.0, arm=(760 + 10, 960 - 1.3 * 170))
            character(c, 1500, 960, 1.3, t, look=-0.8)
            text(c, "؟", 1500, 520, 140, YEL, 0.5 + 0.5 * math.sin(t * 4), maxw=200)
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
        if u < wa: k = seg(u, 0.05, 0.35); big(c, "فيزياء الخطر", 520, 240, YEL, k * (1 - seg(u, wa - 0.2, wa - 0.02)), k)
        else:
            wq = wt(28, "تعمل", 3.4)
            C("المرة الجاية: حد اتشردق قدامك وما بيعرفش يتنفس", wa, d - 0.2, px=80)
            C("تعمل إيه؟", wq, d + 9, color=YEL, px=110, y=215)
            tx(c, "تابع — فيلم جديد كل أسبوع", CX, 1010, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, A1], clock=(0, 4), quiet=(T[10], T[13]),
                bright=[(T[17], T[25]), (T[25], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[3] + 0.6, T[13] + 0.5, T[15], T[26]), chimes=(T[17], T[18], T[20]),
                risers=((T[1], T[3] + 0.6), (T[6], T[8]), (T[12], T[13] + 0.5)))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j10")
