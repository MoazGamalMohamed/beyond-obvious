# -*- coding: utf-8 -*-
"""Physics of Danger, film 8: "ten minutes in a closed car". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9009_*.wav + json exist.
    python fisabil/cine/neon_j08.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
Physics: sunlight (visible) passes the glass, warms seats and dashboard; they re-emit infrared, which the glass blocks,
so heat comes in and stays in (greenhouse effect). About +10 C in the first 10 minutes, about +20 C in 30 minutes;
a cracked window barely helps; a child heats 3 to 5 times faster than an adult. Nothing graphic is shown.
"""
import math, os, sys
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, phone
import rig as R
from rig import figure, point, LEG, EAR

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9009"; SCRIPT = os.path.join(HERE, "films", "J08_hot_car.md")
SECTION = {4, 10, 13, 16, 20, 25}
BG = skia.Color(10, 10, 14)
CARX, CARY, CZ = CX, 900, 2.0                 # cut-away car: centre, wheel line, scale of the neon car path
SUN = (1740, 340)


def heat_col(h):
    h = clamp(h)
    a, b, k = (WHITE, ORANGE, h / 0.5) if h < 0.5 else (ORANGE, RED, (h - 0.5) / 0.5)
    return tuple(int(lerp(a[j], b[j], k)) for j in range(3))


def P(x, y): return CARX + x * CZ, CARY + y * CZ


def kid(c, x, y, s, t, a=1.0, sleep=True):
    """Small faceless child sitting, seen from the side; sleep draws closed eyes and drifting z's."""
    body = skia.Path(); body.moveTo(x - 34 * s, y); body.quadTo(x - 30 * s, y - 70 * s, x, y - 84 * s)
    body.quadTo(x + 30 * s, y - 70 * s, x + 34 * s, y); body.close()
    fill(c, body, WHITE, a); glow_blob(c, x, y - 60 * s, 90 * s, WHITE, 0.2 * a)
    hx, hy = x + (8 * s if sleep else 0), y - 112 * s + (4 * s * math.sin(t * 1.4) if sleep else 0)
    c.drawCircle(hx, hy, 34 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    dark = (20, 20, 26)
    for ex in (-11, 11):
        if sleep: stroke(c, line((hx + ex * s - 6 * s, hy), (hx + ex * s + 6 * s, hy + 2 * s)), dark, 4 * s, a, glow=0, core=False)
        else: c.drawCircle(hx + ex * s, hy, 5 * s, skia.Paint(AntiAlias=True, Color=col(dark, a)))
    if sleep:
        for j in range(3):
            ph = (t * 0.5 + j / 3) % 1.0
            text(c, "z", hx + 40 * s + 50 * ph * s, hy - 40 * s - 90 * ph * s, (26 + 14 * j) * s, CYAN, a * math.sin(ph * math.pi), wt="Bold", maxw=80)


def cutaway(c, t, heat=0.0, a=1.0, kid_on=True, gap=0.0, sleep=True, hot_seats=0.0):
    """The parked car cut open from the side (front to the right): seats, dashboard, a child asleep in the back."""
    c.save(); c.translate(CARX, CARY); c.scale(CZ, CZ)
    c.save(); c.clipPath(N.CAR, True)
    c.drawPaint(skia.Paint(Color=col(tuple(int(lerp(16, 60, heat) * (1 if j == 0 else lerp(1, 0.35, heat))) for j in range(3)), a)))
    glow_blob(c, 0, -170, 360, heat_col(0.4 + 0.6 * heat), 0.55 * heat * a)
    c.restore()
    c.save(); c.clipPath(N.WIN, True)
    c.drawPaint(skia.Paint(Color=col(CYAN, 0.06 * a)))
    c.restore()
    sc = heat_col(0.3 + 0.7 * hot_seats) if hot_seats > 0 else DIM
    for x0 in (-185, 10):                                             # rear and front seats
        st = skia.Path(); st.moveTo(x0, -80); st.lineTo(x0 + 110, -80); st.lineTo(x0 + 110, -100)
        st.lineTo(x0 + 10, -104); st.lineTo(x0 - 8, -205); st.lineTo(x0 - 28, -205); st.lineTo(x0 - 12, -86); st.close()
        fill(c, st, (24, 24, 30), a); stroke(c, st, sc, 3.5, a, glow=0.4 + hot_seats)
    dsh = skia.Path(); dsh.moveTo(150, -192); dsh.quadTo(210, -200, 300, -168); dsh.lineTo(300, -140); dsh.lineTo(170, -150); dsh.close()
    fill(c, dsh, (24, 24, 30), a); stroke(c, dsh, sc, 3.5, a, glow=0.4 + hot_seats)
    stroke(c, circle(150, -180, 24), DIM, 3, a)
    if kid_on: kid(c, -120, -102, 0.62, t, a, sleep)
    stroke(c, N.CAR, WHITE, 3.6, a)
    stroke(c, N.WIN, CYAN, 3.0, 0.9 * a, glow=0.8)
    stroke(c, line((-22, -278), (-22, -200)), WHITE, 3, 0.8 * a, glow=0.3)
    if gap > 0: stroke(c, line((-200, -268), (-40, -268)), (10, 10, 14), 7, a, glow=0, core=False)
    for wx in (-205, 205):
        stroke(c, circle(wx, -58, 56), WHITE, 3.6, a); stroke(c, circle(wx, -58, 22), WHITE, 2.5, 0.8 * a, glow=0.3)
    c.restore()


def sun(c, t, a=1.0, x=SUN[0], y=SUN[1], r=66):
    glow_blob(c, x, y, 3 * r, ORANGE, 0.45 * a); stroke(c, circle(x, y, r), YEL, 9, a, glow=1.2)
    for j in range(12):
        an = j * math.pi / 6 + t * 0.3
        stroke(c, line((x + 1.4 * r * math.cos(an), y + 1.4 * r * math.sin(an)), (x + 1.9 * r * math.cos(an), y + 1.9 * r * math.sin(an))), YEL, 6, a, glow=0.8)


def rays_in(c, t, a=1.0, n=5):
    """Visible sunlight passing straight through the windows into the cabin."""
    for j in range(n):
        tx_, ty_ = P(-150 + j * 70, -110 + 10 * (j % 2))
        stroke(c, line(SUN, (tx_, ty_)), YEL, 6, a, glow=1.0, dash=(40, 30), phase=-t * 260)


def wavy(x0, y0, x1, y1, amp=14, n=7):
    p = skia.Path(); p.moveTo(x0, y0); L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    for j in range(1, 8 * n + 1):
        f = j / (8 * n); w = amp * math.sin(f * n * 2 * math.pi)
        p.lineTo(x0 + ux * L * f - uy * w, y0 + uy * L * f + ux * w)
    return p


def ir_trapped(c, t, a=1.0):
    """Infrared from the hot seats rises, hits the glass, and is sent back in."""
    for j, cx in enumerate((-140, -60, 60, 200)):
        x0, y0 = P(cx, -110 if cx < 150 else -175); x1, y1 = P(cx + 20, -255)
        ph = (t * 0.7 + j * 0.27) % 1.0
        p = wavy(x0, y0, x1, y1, 10, 4)
        stroke(c, p, RED, 5, a, glow=1.2, trim=(0.0, clamp(ph * 2)))
        if ph > 0.5:
            q = wavy(x1, y1, x1 + 60, y0 - 30, 10, 3); stroke(c, q, RED, 5, a * (1 - ph) * 2, glow=1.0, trim=(0.0, clamp((ph - 0.5) * 2)))


def thermo(c, x, y, h, frac, label, color=None, a=1.0, px=60):
    """Bulb at (x, y), tube of height h, filled to frac; label under it."""
    cc = color or heat_col(frac)
    tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(x - 26, y - h, x + 26, y - 20), 26, 26); stroke(c, tb, WHITE, 6, a)
    lv = lerp(y - 40, y - h + 20, clamp(frac))
    f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(x - 14, lv, x + 14, y - 20), 14, 14); fill(c, f, cc, a)
    glow_blob(c, x, y + 20, 70, cc, 0.5 * a); c.drawCircle(x, y + 20, 42, skia.Paint(AntiAlias=True, Color=col(cc, a)))
    if label: tx(c, label, x, y + 110, px, cc, a, 1, maxw=420)


def chart(c, t, k, minutes=30, a=1.0):
    """Cabin temperature rise against time: fast in the first 10 minutes, about +20 C at 30 minutes."""
    x0, y0, x1, y1 = 420, 900, 1560, 330
    stroke(c, line((x0, y0), (x1 + 40, y0)), DIM, 5, a, glow=0.2); stroke(c, line((x0, y0), (x0, y1 - 40)), DIM, 5, a, glow=0.2)
    X = lambda m: lerp(x0, x1, m / 30.0); Y = lambda d: lerp(y0, y1, d / 24.0)
    for m in (10, 20, 30):
        stroke(c, line((X(m), y0), (X(m), y0 + 16)), DIM, 4, a, glow=0)
        tx(c, ar_num(m) + " د", X(m), y0 + 64, 58, DIM, a, 1, maxw=200)
    for dd in (10, 20):
        stroke(c, line((x0 - 16, Y(dd)), (x0, Y(dd))), DIM, 4, a, glow=0)
        tx(c, "°" + ar_num(dd) + "+", x0 - 110, Y(dd), 58, DIM, a, 1, maxw=160)
    rise = lambda m: 22.5 * (1 - math.exp(-m / 13.0))                 # about +12 at 10 min, about +21 at 30 min
    p = skia.Path(); p.moveTo(X(0), Y(0))
    for j in range(1, 61): m = minutes * j / 60.0; p.lineTo(X(m), Y(rise(m)))
    stroke(c, p, ORANGE, 9, a, glow=1.0, trim=(0.0, clamp(k)))
    m = minutes * clamp(k); c.drawCircle(X(m), Y(rise(m)), 14, skia.Paint(AntiAlias=True, Color=col(RED, a)))
    stroke(c, line((X(10), Y(0)), (X(10), Y(rise(10)))), YEL, 4, a * seg(k * minutes, 10, 11), glow=0.5, dash=(14, 12))


def greenhouse(c, x, y, s, t, a=1.0):
    gh = skia.Path(); gh.moveTo(x - 260 * s, y); gh.lineTo(x - 260 * s, y - 220 * s); gh.lineTo(x, y - 380 * s)
    gh.lineTo(x + 260 * s, y - 220 * s); gh.lineTo(x + 260 * s, y); gh.close()
    fill(c, gh, (30, 18, 16), a); glow_blob(c, x, y - 150 * s, 260 * s, ORANGE, 0.4 * a)
    stroke(c, gh, CYAN, 7, a, glow=0.8)
    for j in (-1, 0, 1): stroke(c, line((x + j * 130 * s, y), (x + j * 130 * s, y - (300 if j == 0 else 285) * s + abs(j) * 20 * s)), CYAN, 4, 0.6 * a, glow=0.3)
    for j in range(5):                                                   # plants
        px = x - 200 * s + j * 100 * s
        stroke(c, line((px, y), (px, y - 70 * s)), GREEN, 5, a, glow=0.6)
        stroke(c, line((px, y - 40 * s), (px - 24 * s, y - 64 * s)), GREEN, 4, a, glow=0.6)
        stroke(c, line((px, y - 50 * s), (px + 24 * s, y - 74 * s)), GREEN, 4, a, glow=0.6)


def street(c, t, a=1.0):
    sky(c, t, a)
    stroke(c, line((-100, CARY), (W + 100, CARY)), WHITE, 6, a, glow=0.3)
    for j in range(5):                                                   # shop fronts
        x = 120 + j * 360; b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(x, 380, x + 300, CARY)); stroke(c, b, DIM, 4, 0.5 * a, glow=0.2)


SA = 2.5                                      # adult scale next to the cut-away car (car ~0.83 of a person's height)
def stand(x, s=SA): return (x, CARY - LEG * s)


def walkf(x, s, t, k):
    if k <= 0: return (None, None)
    ph = t * 7.0
    return ((x + 22 * s * math.sin(ph), CARY - 10 * s * max(0, math.cos(ph))), (x - 22 * s * math.sin(ph), CARY - 10 * s * max(0, -math.cos(ph))))


def bag(c, x, y, s=1.0, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 46 * s, y - 30 * s, x + 46 * s, y + 34 * s), 10 * s, 10 * s)
    fill(c, b, (40, 30, 16), a); stroke(c, b, ORANGE, 5, a, glow=0.6)
    hd = skia.Path(); hd.moveTo(x - 22 * s, y - 30 * s); hd.quadTo(x, y - 66 * s, x + 22 * s, y - 30 * s); stroke(c, hd, ORANGE, 5, a, glow=0.4)


def small_car(c, x, t, sc=0.55, blink=0.0):
    c.save(); c.translate(x, CARY); c.scale(sc, sc); c.translate(0, -G); N.car(c, 0, t, occupant=False); c.restore()
    if blink > 0:
        for bx in (x - 300 * sc, x + 300 * sc): glow_blob(c, bx, CARY - 120 * sc, 90 * sc, ORANGE, 0.9 * blink)


def driver(c, t, look=1.0, a=1.0, reach=None):
    """The parent in the driver's seat (inside the cut-away car, in car units); look 1 = ahead, -1 = turned back."""
    c.save(); c.translate(CARX, CARY); c.scale(CZ, CZ)
    hip = (55, -96); wheel = (138, -182)
    figure(c, hip, 0.5, t, a, facing=1, lean=-4 + 6 * (1 - look) / 2, head_tilt=-10 * (1 - look) / 2, head_off=(-6 * (1 - look) / 2, 0),
           feet=((150, -66), (140, -66)), knee=(1, 1), hands=(wheel, wheel if reach is None else reach), glow=False, gaze=look)
    c.restore()


def cracks(c, x, y, k, a=1.0):
    for j in range(7):
        an = j * 0.9 + 0.4; r = 40 + 120 * k * (0.6 + 0.4 * ((j * 0.37) % 1))
        p = line((x, y), (x + r * 0.5 * math.cos(an + 0.3), y + r * 0.5 * math.sin(an + 0.3)), (x + r * math.cos(an), y + r * math.sin(an)))
        stroke(c, p, CYAN, 3, a * k, glow=0.6)


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # parks, locks the car (blinkers), walks off to the shop
        cam(c, lerp(1.05, 1.15, seg(u, 0, d)), CX, 600, t=t); street(c, t); sun(c, t, 0.8)
        lock = seg(u, 0.25 * d, 0.45 * d); blink = (abs(math.sin(t * 9)) if 0 < lock < 1 else 0.0)
        small_car(c, CX - 340, t, 0.55, blink)
        k = smooth(seg(u, 0.45 * d, d)); x = lerp(CX - 60, CX + 520, k); hip = stand(x, 1.4)
        fob = (x - 90, hip[1] - 110) if lock < 1 else None
        figure(c, hip, 1.4, t, facing=1 if lock >= 1 else -1, hands=(None, fob), feet=walkf(x, 1.4, t, 1.0 if 0 < k < 1 else 0.0))
        if 0 < lock < 1:
            for j in range(2):
                ph = (t * 2 + j / 2) % 1.0; stroke(c, circle(fob[0], fob[1], 20 + 40 * ph), CYAN, 4, 1 - ph, glow=0.8)
        tx(c, ar_num(10) + ":" + ar_num(0) + ar_num(0), 260, 300, 90, WHITE, seg(u, 0.6, 0.9), seg(u, 0.6, 1.0), maxw=400)
    elif i == 1:                                 # close on the back window: the child asleep
        cam(c, lerp(2.3, 2.45, seg(u, 0, d)), P(-100, -170)[0], P(-100, -170)[1], t=t); c.drawPaint(skia.Paint(Color=BG)); cutaway(c, t)
    elif i == 2:                                 # sealed, the sun on it
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); street(c, t); sun(c, t)
        cutaway(c, t, heat=0.1 * seg(u, 0, d))
        rays_in(c, t, seg(u, 0.3, 0.8))
    elif i == 3:                                 # ten minutes that can be the last: close on him, the heat rising
        cam(c, lerp(2.2, 2.4, seg(u, 0, d)), P(-110, -170)[0], P(-110, -170)[1], t=t); c.drawPaint(skia.Paint(Color=BG))
        cutaway(c, t, heat=0.2 + 0.4 * seg(u, 0, d))
        kx, ky = P(-120, -220)
        for j in range(4):
            ph = (t * 0.5 + j / 4) % 1.0; x = kx - 60 + j * 40
            stroke(c, wavy(x, ky + 40 - 80 * ph, x, ky - 20 - 80 * ph, 6, 2), RED, 3, math.sin(ph * math.pi) * 0.8, glow=1.0)
        c.restore(); c.save()
        ring(c, 1660, 760, 130, 1 - seg(u, 0.2, d + 2), ar_num(10) + " د", RED, 1.0, px=70)
    elif i in (4, 5):                            # light goes in through the glass, warms everything
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t)
        hs = 0.0 if i == 4 else seg(u, 0.2, d)
        cutaway(c, t, heat=0.25 * hs, hot_seats=hs); rays_in(c, t, 1.0)
        if i == 4: tx(c, "ضوء", 1500, 560, 60, YEL, seg(u, 0.4, 0.7), 1, maxw=300)
    elif i in (6, 7):                            # the seats give it back as infrared, which the glass blocks
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t, 0.5)
        cutaway(c, t, heat=0.35, hot_seats=1.0); ir_trapped(c, t, 1.0)
        if i == 7: tx(c, "تحت الحمرا", 1760, 560, 56, RED, seg(u, 0.3, 0.6), 1, maxw=420)
    elif i == 8:                                 # in, not out
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t)
        cutaway(c, t, heat=0.3 + 0.4 * seg(u, 0, d), hot_seats=1.0); rays_in(c, t, 0.8); ir_trapped(c, t, 0.8)
        ax, ay = P(-60, -300); arrow(c, ax, ay - 70, ax, ay + 60, YEL, 10, seg(u, 0.1, 0.4), head=26)
        bx, by = P(120, -300); arrow(c, bx, by + 60, bx, by - 70, RED, 10, seg(u, 0.6, 0.9), head=26)
        xmark(c, bx, by, 60, seg(u, 0.9, 1.2), 1.0, w=14)
    elif i == 9:                                 # the greenhouse
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t)
        greenhouse(c, CX - 120, 880, 1.6, t)
    elif i in (10, 11):                          # how fast
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        if i == 10: chart(c, t, seg(u, 0.2, d - 0.3), minutes=10)
        else: chart(c, t, lerp(1 / 3, 1.0, seg(u, 0.1, d - 0.3)), minutes=30)
    elif i == 12:                                # 35 outside, 55 inside
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t, 0.6)
        thermo(c, 640, 820, 520, 0.45, "برّه °" + ar_num(35), YEL)
        k = seg(u, wt(12, "جوه", 1.6) - 0.2, d - 0.3)
        thermo(c, 1260, 820, 520, lerp(0.45, 0.95, k), "جوه °" + ar_num(round(lerp(35, 55, k))), heat_col(0.3 + 0.7 * k))
    elif i in (13, 14, 15):                      # a cracked window barely helps
        gk = seg(u, 0.3, 0.8) if i == 13 else 1.0
        cam(c, lerp(1.04, 1.1, seg(u, 0, d)) if i > 13 else 0.9, P(-20, -160)[0] - (0 if i > 13 else 120), 640 - (0 if i > 13 else 60), t=t); c.drawPaint(skia.Paint(Color=BG))
        if i == 13: stroke(c, line((-200, CARY), (W + 200, CARY)), WHITE, 6, 1.0, glow=0.3)
        cutaway(c, t, heat=0.55 if i > 13 else 0.3, hot_seats=1.0 if i > 13 else 0.4, gap=gk)
        if i == 13:                              # the parent pushes the window down a crack
            wx, wy = P(-120, -262); hip = stand(380)
            hand = (lerp(wx - 40, wx - 40, gk), lerp(wy - 30, wy - 4, gk))
            figure(c, hip, SA, t, facing=1, lean=14, hands=(None, hand))
        gx, gy = P(-120, -268)
        for j in range(2):
            ph = (t * 0.8 + j / 2) % 1.0; stroke(c, line((gx - 40 + 50 * j, gy + 10 - 60 * ph), (gx - 10 + 50 * j, gy - 30 - 60 * ph)), CYAN, 4, (1 - ph), glow=0.8)
        if i >= 14:
            ir_trapped(c, t, 0.8)
            if i == 14: xmark(c, gx, gy + 70, 60, seg(u, 0.5, 0.8), 1.0, w=12)
        if i == 15:
            for j, (lab, fr, cc) in enumerate((("حرارة داخلة", 1.0, RED), ("هوا خارج", 0.15, CYAN))):
                y = 975 + j * 62; L = 560 * fr
                stroke(c, line((620, y), (620 + L * seg(u, 0.2, 0.8), y)), cc, 22, 1.0, glow=1.0, core=False)
                tx(c, lab, 1400, y, 46, cc, seg(u, 0.1, 0.4), 1, maxw=320)
    elif i in (16, 17, 18):                      # a child is not a small adult
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        character(c, 520, 880, 1.6, t, look=0.3)
        kid(c, 1000, 880, 1.25, t, 1.0, sleep=False)
        if i == 17:
            k = seg(u, 0.3, d - 0.2)
            thermo(c, 520 + 300, 880, 360, 0.2 + 0.15 * k, "", ORANGE, 0.9)
            thermo(c, 1000 + 300, 880, 360, 0.2 + 0.75 * k, "", RED, 0.9)
            tx(c, "× " + ar_num(3) + "–" + ar_num(5), 1650, 520, 120, RED, seg(u, 0.6, 0.9), seg(u, 0.6, 1.0), maxw=420)
        if i == 18:
            for j in range(4):
                ph = (t * 0.8 + j / 4) % 1.0; x = 480 + j * 30
                c.drawCircle(x, 640 + 120 * ph, 9, skia.Paint(AntiAlias=True, Color=col(CYAN, 1 - ph)))
            ph = (t * 0.8) % 1.0; c.drawCircle(1000, 760 + 60 * ph, 6, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.6 * (1 - ph))))
            xmark(c, 1000, 620, 70, seg(u, 0.6, 0.9), 0.9, w=12)
    elif i == 19:                                # body at 40 degrees: the child limp, glowing red
        cam(c, lerp(2.1, 2.25, seg(u, 0, d)), P(-60, -170)[0], P(-60, -170)[1], t=t); c.drawPaint(skia.Paint(Color=BG))
        k = seg(u, 0.2, d - 0.4)
        cutaway(c, t, heat=0.7 + 0.3 * k, hot_seats=1.0)
        kx, ky = P(-120, -150); glow_blob(c, kx, ky, 140, RED, 0.3 + 0.5 * k * (0.8 + 0.2 * math.sin(t * 6)))
        c.restore(); c.save()
        thermo(c, 1500, 900, 560, lerp(0.4, 0.95, k), "", heat_col(0.4 + 0.6 * k))
        tx(c, "°" + ar_num(round(lerp(37, 40, k))), 1720, 520, 120, heat_col(0.4 + 0.6 * k), 1.0, 1, maxw=400)
    elif i == 20:                                # never, not one minute
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); street(c, t)
        cutaway(c, t, heat=0.2)
        xmark(c, CX, 560, 260, seg(u, 0.5, 0.9), 1.0, w=22)
    elif i == 21:                                # put your bag in the back seat (the parent reaches in at the rear door)
        cam(c, lerp(0.95, 1.0, seg(u, 0, d)), CX - 80, 600, t=t); street(c, t)
        cutaway(c, t, kid_on=True)
        k = smooth(seg(u, 0.5 * d, 0.85 * d)); seat = P(-78, -92)
        hip = stand(330); start = (330 + 120, hip[1] - 120)
        hand = (lerp(start[0], seat[0], k), lerp(start[1], seat[1] - 20, k) - 60 * math.sin(math.pi * k))
        figure(c, hip, SA, t, facing=1, lean=6 + 22 * k, hands=(None, hand))
        bag(c, hand[0], hand[1] + 26, 1.0)
    elif i == 22:                                # so you have to look back before you get out
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), P(-40, -170)[0], P(-40, -170)[1], t=t); c.drawPaint(skia.Paint(Color=BG))
        w = wt(22, "تبص", 0.6); lk = seg(u, w, w + 0.3)
        cutaway(c, t, kid_on=True)
        sp = P(-78, -112); bag(c, sp[0], sp[1], 0.7)
        c.save(); c.translate(CARX, CARY); c.scale(CZ, CZ); c.clipPath(N.CAR, True); c.restore()
        driver(c, t, look=1.0 - 2.0 * lk)
        if lk >= 1: check(c, P(-110, -250)[0], P(-110, -250)[1], 40, seg(u, w + 0.5, w + 0.9))
    elif i == 23:                                # a child alone in a locked car? a passer-by calls 123
        cam(c, lerp(0.95, 1.0, seg(u, 0, d)), CX - 80, 600, t=t); street(c, t); sun(c, t, 0.6)
        cutaway(c, t, heat=0.5, kid_on=True)
        k = smooth(seg(u, 0.0, 0.3 * d)); x = lerp(-100, 380, k); hip = stand(x)
        ph_k = seg(u, 0.45 * d, 0.6 * d); ear = point(hip, SA, 1, 0, *EAR)
        hand = (lerp(x + 40, ear[0] - 10, ph_k), lerp(hip[1] - 40, ear[1] + 30, ph_k)) if ph_k > 0 else None
        figure(c, hip, SA, t, facing=1, hands=(None, hand), feet=walkf(x, SA, t, 1.0 if 0 < k < 1 else 0.0), fear=0.3 * seg(u, 0.3 * d, 0.4 * d))
        if hand:
            ph_ = skia.Path(); ph_.addRoundRect(skia.Rect.MakeLTRB(hand[0] - 16, hand[1] - 46, hand[0] + 16, hand[1] + 20), 8, 8); fill(c, ph_, (16, 17, 22)); stroke(c, ph_, CYAN, 4, 1.0, glow=0.8)
        if 0.3 * d < u < 0.45 * d: text(c, "!", x + 40, hip[1] - 640, 110, YEL, 1.0, maxw=100)
        w = wt(23, "مية", 2.6); kk = seg(u, w, w + 0.3); tx(c, ar_num(123), CX + 200, 330, 130, GREEN, kk, kk, maxw=400)
        tx(c, "٣", 1700, 300, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300)
    elif i == 24:                                # bad state: break the window, lift the child out
        cam(c, lerp(0.95, 1.0, seg(u, 0, d)), CX - 80, 600, t=t); street(c, t)
        hit = seg(u, 0.25 * d, 0.32 * d); lift = smooth(seg(u, 0.45 * d, 0.85 * d))
        cutaway(c, t, heat=0.5, kid_on=lift <= 0)
        wn = P(-120, -235)
        if hit < 1:
            wind = smooth(seg(u, 0.0, 0.25 * d)); hand = (lerp(470, wn[0] - 70, ein(hit)) if hit > 0 else 470, lerp(560 - 120 * wind, wn[1], ein(hit)) if hit > 0 else 560 - 120 * wind)
        else:
            kp = P(-120, -150); chest = (440 + 110, stand(380)[1] - 150)
            hand = (lerp(kp[0], chest[0], lift), lerp(kp[1], chest[1], lift))
        if hit > 0: cracks(c, wn[0], wn[1], hit, 1.0 - seg(u, 0.35 * d, 0.42 * d) * 0.6)
        if hit >= 1 and u < 0.42 * d: R.figure  # glass gone below
        hip = stand(380)
        figure(c, hip, SA, t, facing=1, lean=10 + 10 * hit * (1 - lift), hands=(hand if lift > 0 else None, hand), fist=(False, hit < 1))
        if lift > 0:
            kid(c, hand[0] + 10, hand[1] + 40, 1.25, t, 1.0, sleep=lift < 0.9)
        check(c, 1300, 420, 50, seg(u, d - 0.8, d - 0.4))
    elif i == 25:                                # recap: light in, heat trapped
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t)
        cutaway(c, t, heat=0.6, hot_seats=1.0, kid_on=False); rays_in(c, t, 1.0); ir_trapped(c, t, 1.0)
    elif i == 26:                                # the car is an oven
        cam(c, lerp(1.15, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); sun(c, t)
        cutaway(c, t, heat=1.0, hot_seats=1.0, kid_on=False)
        for j in range(6):
            ph = (t * 0.6 + j / 6) % 1.0; x = P(-260 + j * 100, -300)[0]
            stroke(c, wavy(x, 300 - 80 * ph + 0, x, 220 - 80 * ph, 10, 2), RED, 5, math.sin(ph * math.pi), glow=1.0)
    elif i == 27:                                # look back, every time
        cam(c, lerp(1.12, 1.18, seg(u, 0, d)), P(0, -170)[0], P(0, -170)[1] + 40, t=t); c.drawPaint(skia.Paint(Color=BG))
        cutaway(c, t, kid_on=True)
        c.save(); c.translate(CARX, CARY); c.scale(CZ, CZ); c.clipPath(N.WIN, True)
        character(c, 60, -90, 0.72, t, look=-1.0, legs=False); c.restore()
        check(c, P(250, -340)[0], P(250, -340)[1], 50, seg(u, 0.6, 1.0))
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); street(c, t); sun(c, t, 0.6)
            cutaway(c, t, kid_on=False)
        else:                                    # teaser: a gas water heater in a closed bathroom
            v = u - wa; cam(c, lerp(1.1, 1.0, eout(seg(v, 0, 1.4))), CX, 640, t=t); c.drawPaint(skia.Paint(Color=BG))
            rm = skia.Path(); rm.addRect(skia.Rect.MakeLTRB(460, 380, 1460, 980)); stroke(c, rm, DIM, 6, 1.0)
            hb = skia.Path(); hb.addRoundRect(skia.Rect.MakeLTRB(1080, 450, 1320, 760), 26, 26); stroke(c, hb, WHITE, 7, 1.0)
            for j in range(3):
                fx = 1150 + j * 50; fl = skia.Path(); fl.moveTo(fx - 14, 720); fl.quadTo(fx, 660 - 10 * math.sin(t * 9 + j), fx + 14, 720); fill(c, fl, CYAN, 0.9)
            for j in range(5):
                ph = (t * 0.3 + j / 5) % 1.0; glow_blob(c, 1200 - 600 * ph, 500 + 60 * math.sin(j + t), 140, DIM, 0.5 * math.sin(ph * math.pi))
            character(c, 700, 980, 1.0, t, look=0.6)
    c.restore()

    # ================= words =================
    if i == 0: C("نزلت تشتري حاجة… عشر دقايق بس", -1.0, px=96)
    elif i == 1: C("وابنك نايم في الكرسي اللي ورا", 0.0, px=96)
    elif i == 2: C("العربية مقفولة… والشمس برّه", 0.0, color=YEL, px=100)
    elif i == 3: C("ممكن تكون آخر عشر دقايق", 0.0, color=RED, px=104)
    elif i == 4: C("ضوء الشمس بيعدي من الإزاز بسهولة", 0.0, color=YEL, px=92)
    elif i == 5: C("ويسخن الكراسي والطبلون", 0.0, color=ORANGE, px=100)
    elif i == 6: C("وبيطلعوا الحرارة تاني… في شكل تاني", 0.0, color=ORANGE, px=92)
    elif i == 7: C("أشعة تحت الحمرا ما بتعديش من الإزاز", 0.0, color=RED, px=90)
    elif i == 8: C("الحرارة بتدخل… وما بتخرجش", 0.0, color=RED, px=100)
    elif i == 9: C("زي الصوبة بالظبط", 0.0, color=CYAN, px=110)
    elif i == 10: C("عشر درجات في أول عشر دقايق", 0.0, color=ORANGE, px=100)
    elif i == 11: C("وفي نص ساعة… عشرين درجة", 0.0, color=RED, px=100)
    elif i == 12: C("برّه ٣٥… جوه ممكن ٥٥", 0.0, color=RED, px=104)
    elif i == 13: C("هسيب الشباك مفتوح شوية؟", 0.0, px=100)
    elif i == 14: C("الفتحة الصغيرة تقريبا ما بتفرقش", 0.0, color=RED, px=96)
    elif i == 15: C("الحرارة أسرع ما الهوا يغيرها", 0.0, color=ORANGE, px=98)
    elif i == 16: C("والطفل مش زيك", 0.0, px=110)
    elif i == 17: C("بيسخن أسرع من الكبير من ٣ لحد ٥ مرات", 0.0, color=RED, px=90)
    elif i == 18: C("ولسه ما بيعرفش يعرق كويس", 0.0, color=CYAN, px=100)
    elif i == 19: C("لما حرارته توصل ٤٠ درجة… أعضاؤه بتقف", 0.0, color=RED, px=88)
    elif i == 20: tx(c, "١", 1700, 300, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("ما تسيبش طفل في العربية… ولا دقيقة", 0.3, color=RED, px=88)
    elif i == 21: tx(c, "٢", 1700, 300, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("حط شنطتك أو تليفونك في الكرسي اللي ورا", 0.3, color=GREEN, px=84)
    elif i == 22: C("كده لازم تبص ورا قبل ما تنزل", 0.0, color=GREEN, px=96)
    elif i == 23: C("طفل لوحده في عربية مقفولة؟ اتصل بالإسعاف", 0.3, color=YEL, px=84)
    elif i == 24: C("ولو حالته وحشة… طلعه بأي طريقة", 0.0, color=GREEN, px=94)
    elif i == 25: C("الإزاز بيدخل الشمس… وبيحبس الحرارة", 0.0, color=YEL, px=92)
    elif i == 26: C("والعربية في الشمس… فرن", 0.0, color=RED, px=104)
    elif i == 27: C("بص ورا… كل مرة", 0.0, color=GREEN, px=112)
    else:
        wa = wt(28, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(28, "ليه", 3.0)
            C("المرة الجاية: سخان الغاز في الحمام", wa, d - 0.2, px=86)
            C("ليه ممكن يموتك وانت مش حاسس؟", wq, d + 9, color=YEL, px=96, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1045, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, F1, A1], clock=(0, 4), quiet=(T[16], T[20]),
                bright=[(T[20], T[25]), (T[25], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[3], T[8], T[12] + 1.0, T[19] + 0.8, T[26]), chimes=(T[20], T[21], T[23]),
                risers=((T[2], T[3]), (T[10], T[12] + 1.0), (T[18], T[19] + 0.8)))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j08")
