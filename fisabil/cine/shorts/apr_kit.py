# -*- coding: utf-8 -*-
"""Shared pieces for the April 2027 Physics of Danger shorts (J91-J120): rails and a train, a beach, a car on a
road, a simple bar meter, a door. Same neon look and canvas rules as neon_short (captions on top, nothing over the
step number, no vowel marks on screen)."""
import math
from neon_short import *                                   # noqa: F401,F403
import numpy as np

RND = _R = np.random.default_rng(2027).random((80, 4))


def vcar(c, x, y, s, t, rot=0.0, flip=1, **kw):
    """Film car with wheels on (x, y), scaled s (flip=-1 faces left)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s); c.translate(0, -N.G)
    N.car(c, 0, t, **kw); c.restore()


def rails(c, y=FL, a=1.0, x0=-400, x1=1500, sleepers=True, t=0.0, run=0.0):
    """Side view of a track: sleepers and the rail head on y."""
    if sleepers:
        off = (run * 140) % 140
        for k in range(-4, 16):
            x = x0 + k * 140 - off
            p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x, y + 10, x + 90, y + 34)); fill(c, p, (40, 32, 26), a)
    stroke(c, line((x0, y), (x1, y)), (170, 180, 200), 9, a, glow=0.5)


def train(c, x, y=FL, s=1.0, t=0.0, a=1.0, light=1.0, sparks=0.0, cars=3):
    """Side view locomotive facing +x with its nose at x, wheels on y; cars trail to the left."""
    c.save(); c.translate(x, y); c.scale(s, s)
    L = 620
    body = skia.Path(); body.moveTo(0, -60); body.lineTo(-10, -330); body.quadTo(-40, -380, -110, -380); body.lineTo(-L, -380)
    body.lineTo(-L, -60); body.close()
    fill(c, body, (26, 30, 44), a); stroke(c, body, CYAN, 8, a, glow=0.9)
    win = skia.Path(); win.addRoundRect(skia.Rect.MakeLTRB(-150, -340, -40, -250), 10, 10); fill(c, win, (60, 80, 110), a); stroke(c, win, WHITE, 5, a)
    stroke(c, line((-L, -200), (-20, -200)), YEL, 6, a, glow=0.8)
    for k in range(cars):
        x0 = -L - 30 - k * (L + 30)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x0 - L, -360, x0, -60), 16, 16); fill(c, p, (24, 26, 36), a); stroke(c, p, DIM, 6, a, glow=0.3)
        stroke(c, line((x0, -200), (x0 + 30, -200)), DIM, 6, a, glow=0)
        for j in range(4):
            wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(x0 - L + 40 + j * 145, -320, x0 - L + 150 + j * 145, -250)); stroke(c, wp, DIM, 4, a, glow=0)
        for wx in (x0 - L + 90, x0 - L + 190, x0 - 190, x0 - 90): _wheel(c, wx, t, a)
    for wx in (-L + 90, -L + 200, -200, -90): _wheel(c, wx, t, a)
    if light > 0:
        glow_blob(c, 0, -120, 260, YEL, 0.55 * light * a)
        fill(c, circle(-6, -120, 22), WHITE, light * a)
    if sparks > 0:
        for j in range(22):
            q = _R[j]; ph = (t * 3 + q[0]) % 1.0
            for wx in (-90, -200):
                ang = math.radians(200 + 60 * q[1]); r = 40 + 160 * ph
                p0 = (wx + 50 * math.cos(ang) * 0.2, -4)
                stroke(c, line(p0, (wx + r * math.cos(ang), -4 + r * math.sin(ang) * 0.6)), ORANGE, 3, sparks * a * (1 - ph), glow=1.0)
    c.restore()


def _wheel(c, x, t, a):
    stroke(c, circle(x, -45, 44), WHITE, 6, a, glow=0.4)
    ang = t * 9
    stroke(c, line((x + 30 * math.cos(ang), -45 + 30 * math.sin(ang)), (x - 30 * math.cos(ang), -45 - 30 * math.sin(ang))), DIM, 4, a, glow=0)


def speed_lines(c, y0, y1, t, a=1.0, n=10, dirn=1):
    for j in range(n):
        q = _R[20 + j]; ph = (t * 2.2 + q[0]) % 1.0
        y = lerp(y0, y1, q[1]); x = lerp(1300, -300, ph) if dirn > 0 else lerp(-300, 1300, ph)
        stroke(c, line((x, y), (x + 220 * dirn, y)), WHITE, 3, 0.35 * a, glow=0.3)


def bar(c, x, y, w, h, frac, color, a=1.0, label=None, px=52, lc=None):
    """Horizontal meter: frame + fill to frac, optional label under it."""
    fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(x, y, x + w, y + h), 10, 10); stroke(c, fr, DIM, 4, a, glow=0)
    if frac > 0:
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x, y, x + w * clamp(frac), y + h), 10, 10); fill(c, p, color, 0.8 * a)
        stroke(c, p, color, 4, a, glow=0.8)
    if label: text(c, label, x + w / 2, y + h + px * 0.9, px, lc or color, a, maxw=w + 200)


def vbar(c, x, y, w, h, frac, color, a=1.0, label=None, px=52):
    """Vertical meter, bottom at y."""
    fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y), 10, 10); stroke(c, fr, DIM, 4, a, glow=0)
    if frac > 0:
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h * clamp(frac), x + w / 2, y), 10, 10); fill(c, p, color, 0.8 * a)
    if label: text(c, label, x, y + px, px, color, a, maxw=360)


def beach(c, t, wl=1180, a=1.0, sand=(60, 48, 30)):
    """Night beach: sky, sea up to wl, sand below."""
    dark(c); sky(c, t, 0.7)
    water(c, wl, t, a, amp=8, fa=0.22)
    p = skia.Path(); p.moveTo(-200, wl + 60); p.quadTo(540, wl + 10, 1300, wl + 70); p.lineTo(1300, 2200); p.lineTo(-200, 2200); p.close()
    fill(c, p, sand, a); stroke(c, line((-200, wl + 60), (540, wl + 32), (1300, wl + 70)), (200, 170, 110), 5, a, glow=0.5)


def door(c, x, y, w, h, open_deg=0.0, a=1.0, hinge="left", color=YEL):
    """Top view is hard to read on a phone; this is a front view door that swings by narrowing (perspective)."""
    k = math.cos(math.radians(open_deg))
    if hinge == "left": r = skia.Rect.MakeLTRB(x, y, x + w * k, y + h)
    else: r = skia.Rect.MakeLTRB(x + w - w * k, y, x + w, y + h)
    p = skia.Path(); p.addRect(r); fill(c, p, (40, 42, 54), a); stroke(c, p, color, 5, a, glow=0.3)
    kx = r.right() - 30 if hinge == "left" else r.left() + 30
    fill(c, circle(kx, y + h * 0.52, 12), color, a)
    return r


def sun(c, x, y, r=90, a=1.0, t=0.0):
    glow_blob(c, x, y, r * 4, YEL, 0.35 * a)
    fill(c, circle(x, y, r), YEL, a)
    for j in range(12):
        an = j * math.pi / 6 + t * 0.3
        stroke(c, line((x + (r + 25) * math.cos(an), y + (r + 25) * math.sin(an)), (x + (r + 70) * math.cos(an), y + (r + 70) * math.sin(an))), YEL, 6, a, glow=0.8)


def heat_waves(c, x0, x1, y, t, a=1.0, color=ORANGE, n=5):
    for j in range(n):
        x = lerp(x0, x1, (j + 0.5) / n); ph = (t * 0.8 + j * 0.37) % 1.0
        p = skia.Path(); p.moveTo(x, y - ph * 160)
        for k in range(6): p.lineTo(x + 14 * math.sin(k * 1.4 + t * 5), y - ph * 160 - k * 22)
        stroke(c, p, color, 4, a * (1 - ph), glow=0.6)


def label(c, s, x, y, px=52, color=WHITE, a=1.0, maxw=980):
    text(c, s, x, y, px, color, a, maxw=maxw)


def head_c(hp, s=PS, f=1, lean=0.0):
    """Screen centre of a rig.figure head (hip hp, scale s)."""
    return point(hp, s, f, lean, 0, -171)


def headphones(c, hp, s=PS, f=1, a=1.0, color=CYAN):
    hx, hy = head_c(hp, s, f)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(hx - 54 * s, hy - 56 * s, hx + 54 * s, hy + 52 * s), 200, 140)
    stroke(c, arc, color, 7 * s / 1.9, a, glow=0.7)
    p = skia.Path(); cx_ = hx - 32 * s * f; p.addRoundRect(skia.Rect.MakeLTRB(cx_ - 10 * s, hy - 15 * s, cx_ + 10 * s, hy + 15 * s), 6 * s, 6 * s)
    fill(c, p, color, a)


def crossbuck(c, x, y=FL, a=1.0, h=520):
    """Railway crossing post with its X sign."""
    stroke(c, line((x, y), (x, y - h)), WHITE, 9, a, glow=0.4)
    for s_ in (1, -1):
        stroke(c, line((x - 90, y - h - 60 * s_ + 0), (x + 90, y - h + 60 * s_)), WHITE, 22, a, glow=0.5)
        stroke(c, line((x - 90, y - h - 60 * s_), (x + 90, y - h + 60 * s_)), RED, 8, a, glow=0.3)


def lamps(c, x, y, t, a=1.0, on=1.0):
    """Two crossing lamps flashing in turn."""
    ph = (t * 2.0) % 1.0 < 0.5
    stroke(c, line((x - 80, y), (x + 80, y)), WHITE, 8, a, glow=0.3)
    for k, xx in enumerate((x - 80, x + 80)):
        lit = on > 0 and ((k == 0) == ph)
        fill(c, circle(xx, y, 42), (40, 20, 20), a); stroke(c, circle(xx, y, 42), WHITE, 5, a, glow=0.3)
        if lit:
            glow_blob(c, xx, y, 150, RED, 0.6 * a * on); fill(c, circle(xx, y, 34), RED, a * on)


def bell(c, x, y, t, a=1.0, ring_=1.0):
    sw = 0.25 * math.sin(t * 22) * ring_
    c.save(); c.translate(x, y); c.rotate(math.degrees(sw))
    p = skia.Path(); p.moveTo(-50, 40); p.quadTo(-44, -50, 0, -56); p.quadTo(44, -50, 50, 40); p.close()
    fill(c, p, YEL, a); stroke(c, p, WHITE, 4, a, glow=0.6)
    fill(c, circle(0, 52, 12), YEL, a); c.restore()
    for j in range(3):
        r = 80 + 30 * j + 20 * ((t * 3) % 1.0)
        for s_ in (-1, 1):
            ar = skia.Path(); ar.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), (0 if s_ > 0 else 180) - 30, 60)
            stroke(c, ar, YEL, 5, a * ring_ * (0.8 - 0.2 * j), glow=0.6)


def puff(c, x, y, t, a=1.0, n=7, spread=60, rise=260, dirx=0.0, color=WHITE, sz=1.0):
    """Steam: soft blobs rising (and drifting dirx per unit rise) from (x, y)."""
    for j in range(n):
        q = _R[40 + j]; ph = (t * 0.7 + q[0]) % 1.0
        px = x + (q[1] - 0.5) * spread + dirx * rise * ph + 18 * math.sin(t * 2 + j)
        py = y - rise * ph
        glow_blob(c, px, py, (40 + 70 * ph) * sz, color, 0.32 * a * (1 - ph) * min(1.0, ph * 5))


def flame(c, x, y, h, t, a=1.0, color=ORANGE):
    """A flame standing on (x, y), height h."""
    w = h * 0.42; fl = 0.06 * math.sin(t * 13) + 0.04 * math.sin(t * 21)
    p = skia.Path(); p.moveTo(x - w, y); p.cubicTo(x - w * 1.2, y - h * 0.5, x - w * 0.2 + fl * h, y - h * 0.7, x + fl * h, y - h)
    p.cubicTo(x + w * 0.3, y - h * 0.65, x + w * 1.2, y - h * 0.5, x + w, y); p.close()
    glow_blob(c, x, y - h * 0.45, h * 0.9, color, 0.45 * a); fill(c, p, color, a)
    q = skia.Path(); q.moveTo(x - w * 0.45, y); q.cubicTo(x - w * 0.5, y - h * 0.3, x, y - h * 0.4, x + fl * h * 0.5, y - h * 0.55)
    q.cubicTo(x + w * 0.2, y - h * 0.35, x + w * 0.5, y - h * 0.25, x + w * 0.45, y); q.close(); fill(c, q, YEL, a)


def pot(c, x, y, a=1.0, w=240, h=150, color=WHITE):
    """Cooking pot standing on (x, y) with side handles; returns the rim y."""
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y), 14, 14)
    fill(c, p, (40, 44, 56), a); stroke(c, p, color, 6, a, glow=0.5)
    for s_ in (-1, 1): stroke(c, line((x + s_ * w / 2, y - h + 30), (x + s_ * (w / 2 + 34), y - h + 30)), color, 9, a, glow=0.3)
    return y - h


def lid(c, x, y, ang=0.0, a=1.0, w=250, color=WHITE):
    """Pot lid centred on (x, y), turned by ang degrees."""
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(-w / 2, 0); p.quadTo(0, -40, w / 2, 0); p.close()
    fill(c, p, (60, 64, 78), a); stroke(c, p, color, 6, a, glow=0.5)
    stroke(c, line((0, -22), (0, -44)), color, 10, a, glow=0.3); stroke(c, line((-22, -44), (22, -44)), color, 10, a, glow=0.3)
    c.restore()


def counter(c, y, a=1.0, x0=-300, x1=1400):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y, x1, y + 40)); fill(c, p, (44, 40, 36), a); stroke(c, line((x0, y), (x1, y)), WHITE, 6, a, glow=0.4)
    q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(x0, y + 40, x1, FL)); fill(c, q, (24, 24, 30), a)


def pump(c, x, y=FL, a=1.0, h=440):
    """Fuel pump standing on (x, y); returns the hose outlet."""
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 70, y - h, x + 70, y), 14, 14); fill(c, p, (30, 34, 46), a); stroke(c, p, WHITE, 6, a, glow=0.4)
    s_ = skia.Path(); s_.addRect(skia.Rect.MakeLTRB(x - 46, y - h + 40, x + 46, y - h + 120)); fill(c, s_, (20, 60, 40), a); stroke(c, s_, GREEN, 4, a, glow=0.6)
    return (x + 70, y - h + 180)


def hose(c, p0, p1, a=1.0, sag=160):
    h = skia.Path(); h.moveTo(*p0); h.cubicTo(p0[0] + 60, p0[1] + sag * 1.6, p1[0] - 80, p1[1] + sag, p1[0], p1[1])
    stroke(c, h, (90, 90, 100), 12, a, glow=0)


def nozzle(c, x, y, a=1.0, ang=-20):
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(-60, -14); p.lineTo(20, -14); p.lineTo(70, -4); p.lineTo(70, 4); p.lineTo(20, 10); p.lineTo(-10, 40); p.lineTo(-40, 40); p.lineTo(-60, 10); p.close()
    fill(c, p, (60, 60, 70), a); stroke(c, p, YEL, 5, a, glow=0.5); c.restore()


def spark(c, p0, p1, t, a=1.0, color=CYAN):
    """Jagged discharge from p0 to p1."""
    n = 7; pts = [p0]
    for j in range(1, n):
        f = j / n; jit = 18 * math.sin(t * 90 + j * 2.3)
        pts.append((lerp(p0[0], p1[0], f) + jit, lerp(p0[1], p1[1], f) - jit * 0.6))
    pts.append(p1)
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    glow_blob(c, p1[0], p1[1], 60, color, 0.6 * a); stroke(c, p, color, 5, a, glow=1.4); stroke(c, p, WHITE, 2, a, glow=0)


def plus_signs(c, pts, a=1.0, color=YEL, sz=16):
    for (x, y) in pts:
        stroke(c, line((x - sz, y), (x + sz, y)), color, 5, a, glow=0.8); stroke(c, line((x, y - sz), (x, y + sz)), color, 5, a, glow=0.8)


def smoke(c, x, y, t, a=1.0, n=8, rise=420, spread=80, sz=1.0):
    for j in range(n):
        q = RND[50 + j]; ph = (t * 0.5 + q[0]) % 1.0
        glow_blob(c, x + (q[1] - 0.5) * spread + 40 * ph * math.sin(t + j), y - rise * ph, (50 + 90 * ph) * sz, (110, 110, 120), 0.45 * a * (1 - ph) * min(1, ph * 6))


def house(c, x, y, w=360, h=300, a=1.0, color=WHITE, fillc=(26, 28, 38)):
    p = skia.Path(); p.moveTo(x - w / 2, y); p.lineTo(x - w / 2, y - h); p.lineTo(x, y - h - w * 0.45); p.lineTo(x + w / 2, y - h); p.lineTo(x + w / 2, y); p.close()
    fill(c, p, fillc, a); stroke(c, p, color, 6, a, glow=0.5)
    d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(x - 40, y - 130, x + 40, y)); stroke(c, d, color, 5, a, glow=0.3)


def bed_sleeper(c, x, y, t, a=1.0, s=1.0):
    """A bed with a sleeper (head on the pillow, blanket over the body); (x, y) = bed foot on the floor."""
    c.save(); c.translate(x, y); c.scale(s, s)
    fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(-260, -120, 260, -60)); fill(c, fr, (40, 36, 50), a); stroke(c, fr, WHITE, 5, a, glow=0.3)
    for lx in (-250, 250): stroke(c, line((lx, -60), (lx, 0)), WHITE, 8, a, glow=0)
    stroke(c, line((-260, -60), (-260, -260)), WHITE, 9, a, glow=0.3)
    pl = skia.Path(); pl.addRoundRect(skia.Rect.MakeLTRB(-245, -165, -130, -120), 20, 20); fill(c, pl, (200, 200, 220), a)
    fill(c, circle(-180, -190, 46), WHITE, a)
    br = 4 * math.sin(t * 1.6)
    bl = skia.Path(); bl.moveTo(-140, -120); bl.quadTo(-120, -200 - br, 0, -190 - br); bl.quadTo(150, -185, 250, -130); bl.lineTo(250, -120); bl.close()
    fill(c, bl, (60, 90, 150), a); stroke(c, bl, CYAN, 4, a, glow=0.4)
    c.restore()
    for j in range(3):
        q = (t * 0.5 + j / 3) % 1.0
        text(c, "z", x - 180 * s + 60 + 60 * q, y - 260 * s - 120 * q, 46 + 20 * q, CYAN, 1 - q, maxw=80)


def lint_tufts(c, x0, y0, x1, y1, n, t, a=1.0, color=(200, 196, 210)):
    for j in range(n):
        q = RND[j % 80]
        x = lerp(x0, x1, q[0]); y = lerp(y0, y1, q[1]); r = 14 + 18 * q[2]
        p = skia.Path(); p.moveTo(x - r, y)
        for k in range(5): p.quadTo(x - r + (2 * k + 1) * r / 5, y - r * (0.6 + 0.4 * math.sin(k * 3 + j)), x - r + (2 * k + 2) * r / 5, y)
        stroke(c, p, color, 3, a, glow=0.3)
