# -*- coding: utf-8 -*-
"""Physics of Danger, film 4: "the oil caught fire in the kitchen" (grease fire). 16:9, neon faceless style.

Same engine as film 1 (neon_j01.py): one shot per narration line, cuts on word times; script timing until the voice
package (FS-F9005_*.wav + json) exists.
    python fisabil/cine/neon_j04.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
import numpy as np
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, phone, bubbles
from rig import figure, point, LEG, EAR, forearm

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9005"; SCRIPT = os.path.join(HERE, "films", "J04_grease_fire.md")
SECTION = {3, 6, 14, 16, 21, 25, 28}
TOP = 700                     # worktop height (y) in the kitchen views
PX = 1080                     # pan centre (x)
_FR = np.random.default_rng(9).random((40, 4))
KNOBY = TOP + 80              # the stove knobs on the front of the worktop
CS = 2.0                      # a person behind the worktop (legs hidden by it)
def chef(c, x, t, a=1.0, **kw):
    kw.setdefault("arm_len", 56)
    figure(c, (x, TOP - 20), CS, t, a, **kw)
def handle_end(x, y, tilt, s=1.0):
    th = math.radians(tilt); hx, hy = 440 * s, -92 * s
    return (x + hx * math.cos(th) - hy * math.sin(th), y + hx * math.sin(th) + hy * math.cos(th))
def lid_rim(lid, x=PX, y=TOP - 20):
    return (x - 214, y + lerp(-420, -84, eout(lid)))
def mix(p, q, k): return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))


# ------------------------------------------------------------------ set pieces
def kitchen(c, t, a=1.0, burner=1.0, who=None):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [skia.Color(20, 21, 28), skia.Color(10, 10, 14)])))
    for k in range(9): stroke(c, line((-400 + k * 330, 120), (-400 + k * 330, TOP - 40)), DIM, 2, 0.18 * a, glow=0, core=False)   # tiles
    for k in range(4): stroke(c, line((-400, 120 + k * 140), (W + 400, 120 + k * 140)), DIM, 2, 0.18 * a, glow=0, core=False)
    hood = skia.Path(); hood.moveTo(PX - 330, 80); hood.lineTo(PX + 330, 80); hood.lineTo(PX + 230, -200); hood.lineTo(PX - 230, -200); hood.close()
    stroke(c, hood, DIM, 5, 0.7 * a, glow=0.3)
    if who: who(c)                                 # a person standing behind the worktop
    top_ = skia.Path(); top_.addRect(skia.Rect.MakeLTRB(-400, TOP, W + 400, TOP + 40)); fill(c, top_, (30, 31, 40), a); stroke(c, top_, WHITE, 5, 0.8 * a, glow=0.5)
    cab = skia.Path(); cab.addRect(skia.Rect.MakeLTRB(-400, TOP + 40, W + 400, H + 400)); fill(c, cab, (16, 17, 22), a)
    for xx in (PX - 380, PX + 380, 300, 1700): stroke(c, line((xx, TOP + 60), (xx, H + 200)), DIM, 3, 0.4 * a, glow=0, core=False)
    stroke(c, circle(PX - 120, KNOBY, 22), WHITE, 5, 0.8 * a); stroke(c, circle(PX + 120, KNOBY, 22), WHITE, 5, 0.8 * a)
    if burner > 0:
        for k in range(9):
            fx = PX - 120 + k * 30
            p = skia.Path(); p.moveTo(fx - 9, TOP); p.quadTo(fx, TOP - 34 - 8 * math.sin(t * 20 + k), fx + 9, TOP); stroke(c, p, CYAN, 4, burner * a, glow=1.1, core=False)

def pan(c, t, a=1.0, x=PX, y=TOP - 20, s=1.0, oil=1.0, tilt=0.0, lid=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    b = skia.Path(); b.moveTo(-200, -80); b.lineTo(-170, 0); b.lineTo(170, 0); b.lineTo(200, -80)
    if oil > 0:
        o = skia.Path(); o.moveTo(-188, -46); o.lineTo(-172, 0); o.lineTo(172, 0); o.lineTo(188, -46); o.close(); fill(c, o, ORANGE, 0.35 * oil * a)
        stroke(c, line((-188, -46), (188, -46)), YEL, 4, 0.9 * oil * a, glow=0.8)
    stroke(c, b, WHITE, 8, a); stroke(c, line((200, -70), (460, -96)), WHITE, 12, a, glow=0.4)
    if lid > 0:
        ly = lerp(-420, -84, eout(lid))
        l = skia.Path(); l.addArc(skia.Rect.MakeLTRB(-214, ly - 60, 214, ly + 60), 180, 180); l.close()
        fill(c, l, (36, 38, 46), a); stroke(c, l, CYAN, 7, a, glow=1.1); stroke(c, line((-26, ly - 74), (26, ly - 74)), CYAN, 10, a, glow=0.8)
    c.restore()

def fire(c, x, y, w, h, t, a=1.0, seed=0):
    """A column of neon flames, base width w, height h, base at (x, y)."""
    if a <= 0.01 or h <= 2: return
    glow_blob(c, x, y - h * 0.45, max(w, h) * 0.8, ORANGE, 0.28 * a)
    for k in range(7):
        q = _FR[(k + seed) % 40]; fx = x + (q[0] - 0.5) * w * 0.8
        fh = h * (0.45 + 0.55 * q[1]) * (0.85 + 0.15 * math.sin(t * (9 + 5 * q[2]) + k))
        fw = w * (0.18 + 0.16 * q[3]); sway = fh * 0.12 * math.sin(t * 6 + k)
        p = skia.Path(); p.moveTo(fx - fw, y); p.cubicTo(fx - fw * 1.1, y - fh * 0.5, fx + sway - fw * 0.3, y - fh * 0.75, fx + sway, y - fh)
        p.cubicTo(fx + sway + fw * 0.3, y - fh * 0.75, fx + fw * 1.1, y - fh * 0.5, fx + fw, y); p.close()
        cc = (ORANGE, YEL, RED)[k % 3]; fill(c, p, cc, 0.18 * a); stroke(c, p, cc, 5, a, glow=1.1, core=k % 3 == 1)

def glass(c, x, y, s, t, a=1.0, fill_=1.0, tilt=0.0, color=CYAN):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    g = skia.Path(); g.moveTo(-60, -170); g.lineTo(-48, 0); g.lineTo(48, 0); g.lineTo(60, -170)
    if fill_ > 0:
        wv = skia.Path(); wv.moveTo(-58, -170 * fill_ + 10); wv.lineTo(-48, 0); wv.lineTo(48, 0); wv.lineTo(58, -170 * fill_ + 10); wv.close(); fill(c, wv, color, 0.3 * a)
    stroke(c, g, WHITE, 7, a); c.restore()

def fireball(c, x, y, k, t, a=1.0):
    if k <= 0: return
    r = 80 + 760 * eout(k); al = a * (1 - seg(k, 0.6, 1.0))
    glow_blob(c, x, y - r * 0.5, r * 1.3, ORANGE, 0.55 * al); glow_blob(c, x, y - r * 0.5, r * 0.7, YEL, 0.5 * al)
    for j in range(18):
        an = math.radians(-180 + j * 10 + 4 * math.sin(t * 5 + j)); rr = r * (0.7 + 0.3 * _FR[j][0])
        stroke(c, line((x, y - 30), (x + rr * math.cos(an), y - 30 + rr * math.sin(an) * 0.9)), (YEL, ORANGE, RED)[j % 3], 7, al, glow=1.2, trim=(seg(k, 0.0, 0.5) * 0.6, 1.0))
    for j in range(20):
        an = math.radians(-170 + j * 8); rr = 60 + r * 1.1 * (0.6 + 0.4 * _FR[j][1])
        c.drawCircle(x + rr * math.cos(an), y - 30 + rr * math.sin(an) + 300 * k * k, 9 * (1 - k) + 3, skia.Paint(AntiAlias=True, Color=col(ORANGE, al)))

def triangle(c, cx, cy, r, t, a=1.0, cut=-1, labels=True, k=1.0):
    pts = [(cx, cy - r), (cx + r * 0.87, cy + r * 0.5), (cx - r * 0.87, cy + r * 0.5)]
    names = ("حرارة", "وقود", "هوا"); cols = (RED, ORANGE, CYAN)
    for j in range(3):
        p0, p1 = pts[j], pts[(j + 1) % 3]
        al = a * (0.15 if cut == (j + 2) % 3 else 1.0)
        stroke(c, line(p0, p1), YEL, 9, al, glow=1.1, trim=(0, seg(k, j / 3, (j + 1) / 3)))
    for j in range(3):
        mx = (pts[(j + 1) % 3][0] + pts[(j + 2) % 3][0]) / 2; my = (pts[(j + 1) % 3][1] + pts[(j + 2) % 3][1]) / 2
        ox, oy = mx - cx, my - cy; L = math.hypot(ox, oy); lx, ly = cx + ox / L * (L + 95), cy + oy / L * (L + 95)
        if labels: tx(c, names[j], lx, ly, 74, cols[j], a * seg(k, 0.3 + 0.2 * j, 0.5 + 0.2 * j) * (0.3 if cut == j else 1.0), 1, maxw=300)
        if cut == j: xmark(c, mx, my, 46, 1.0, a, w=12)
    if cut < 0: fire(c, cx, cy + 40, 120, 170, t, a * seg(k, 0.8, 1.0))

def soda(c, x, y, t, a=1.0, tilt=0.0, pour=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-70, -200, 70, 0), 12, 12); fill(c, b, (24, 26, 32), a); stroke(c, b, WHITE, 6, a)
    text(c, "صودا", 0, -100, 46, WHITE, a, maxw=120); c.restore()
    if pour > 0:
        for j in range(14):
            ph = (t * 1.8 + j / 14) % 1.0
            c.drawCircle(x + 120 + 30 * _FR[j][0], y - 60 + 230 * ph, 5, skia.Paint(AntiAlias=True, Color=col(WHITE, pour * a)))


# ------------------------------------------------------------------ shots
def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=92, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    def out(a=1.0): return a * (1 - seg(u, d - 0.25, d - 0.05))
    c.save()
    if i == 0:
        k = seg(u, 0.25, 0.7)
        cam(c, lerp(1.7, 1.4, eout(seg(u, 0, 1.0))), PX + 120, TOP - 230, shake=14 * max(0, 1 - abs(u - 0.4) / 0.3), t=t)
        kitchen(c, t); pan(c, t); fire(c, PX, TOP - 66, 330, lerp(30, 300, eout(k)), t)
        if 0.3 < u < 0.42: c.drawPaint(skia.Paint(Color=skia.Color(255, 200, 120, 120)))
    elif i == 1:
        cam(c, lerp(1.0, 0.92, seg(u, 0, d)), PX, 380, t=t)
        kitchen(c, t); pan(c, t); fire(c, PX, TOP - 66, 360, 600 + 30 * math.sin(t * 3), t)
        glow_blob(c, PX, 60, 500, ORANGE, 0.25)
    elif i == 2:
        wa = wt(2, "هي", 2.0)
        if u < wa:
            k = smooth(seg(u, 0.2 * wa, 0.8 * wa))
            cam(c, lerp(1.35, 1.45, seg(u, 0, wa)), 800, 450, t=t)
            kitchen(c, t, who=lambda c_: chef(c_, 640, t, facing=1, fear=0.8, lean=8 * k, hands=(None, mix((690, 560), (850, 520 + 20 * math.sin(t * 7)), k))))
            pan(c, t); fire(c, PX, TOP - 66, 340, 380, t)
        else:
            v = u - wa
            cam(c, lerp(1.15, 1.0, eout(seg(v, 0, 0.5))), PX, 400, shake=10 * max(0, 1 - v / 0.4), t=t)
            kitchen(c, t, 0.7); pan(c, t); fire(c, PX, TOP - 66, 900, 640, t, 0.9)
    elif i in (3, 4):
        if i == 3:
            cam(c, lerp(1.45, 1.55, seg(u, 0, d)), 560, 420, t=t)
            kitchen(c, t, who=lambda c_: chef(c_, 480, t, facing=-1, fear=0.6, gaze=-1, hands=((330, TOP - 300), (414, TOP - 80))))
            fire(c, PX, TOP - 66, 340, 520, t, 0.7)
            stroke(c, line((300, TOP - 330), (300, TOP - 220), (360, TOP - 220)), WHITE, 9, 1.0)       # tap
            for j in range(8):
                ph = (t * 3 + j / 8) % 1.0
                c.drawCircle(360, TOP - 210 + 190 * ph, 6, skia.Paint(AntiAlias=True, Color=col(CYAN, 1.0)))
            glass(c, 360, TOP, 0.9, t, fill_=smooth(seg(u, 0.3, d - 0.2)))
            stroke(c, circle(330, TOP - 330, 14), WHITE, 5, 1.0)
        else:
            k = seg(u, 0.1, 0.9)
            cam(c, lerp(1.38, 1.3, seg(u, 0, d)), PX - 140, 450, t=t)
            gx, gy = lerp(700, PX - 200, k), lerp(TOP - 200, TOP - 380, k)
            kitchen(c, t, who=lambda c_: chef(c_, 700, t, facing=1, fear=0.5, lean=10 * k, arm_len=62, hands=((gx - 30, gy - 60), (gx, gy - 70))))
            pan(c, t); fire(c, PX, TOP - 66, 340, 520, t)
            glass(c, gx, gy, 0.9, t, tilt=lerp(0, 120, k))
            if k > 0.6:
                for j in range(12):
                    ph = seg(k, 0.6 + j * 0.02, 1.0)
                    c.drawCircle(lerp(PX - 260, PX - 30 + 20 * j, ph), lerp(TOP - 360, TOP - 70, ph) - 120 * math.sin(ph * math.pi), 8, skia.Paint(AntiAlias=True, Color=col(CYAN, 1 - seg(ph, 0.9, 1))))
    elif i == 5:
        cam(c, 1.0, PX, 420, shake=24 * max(0, 1 - u / 0.6), t=t)
        kitchen(c, t, 0.6); pan(c, t); fireball(c, PX, TOP - 60, seg(u, 0.0, 1.6), t)
        if u < 0.12: c.drawPaint(skia.Paint(Color=skia.Color(255, 230, 160, 200)))
    # ---- the physics: a cut-away of the pan
    elif 6 <= i <= 13:
        cam(c, 1.0, CX, 560, t=t)
        c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
        bx, by, bw, bh = CX, 860, 1000, 330
        pp = skia.Path(); pp.moveTo(bx - bw / 2 - 60, by - bh); pp.lineTo(bx - bw / 2, by); pp.lineTo(bx + bw / 2, by); pp.lineTo(bx + bw / 2 + 60, by - bh)
        oy = by - 230
        o = skia.Path(); o.moveTo(bx - bw / 2 - 42, oy); o.lineTo(bx - bw / 2, by); o.lineTo(bx + bw / 2, by); o.lineTo(bx + bw / 2 + 42, oy); o.close()
        fill(c, o, ORANGE, 0.28); stroke(c, line((bx - bw / 2 - 42, oy), (bx + bw / 2 + 42, oy)), YEL, 5, 1.0, glow=0.9)
        if i < 12: fire(c, bx, oy, 800, 180 + 30 * math.sin(t * 3), t, 0.55)
        stroke(c, pp, WHITE, 10, 1.0)
        for k in range(10):
            stroke(c, line((bx - 420 + k * 93, by + 40), (bx - 420 + k * 93 + 10 * math.sin(t * 20 + k), by + 20)), CYAN, 4, 1.0, glow=1.0, core=False)
        if i == 6:                                        # water is heavier than oil: drop falls
            ky = lerp(300, by - 40, ein(seg(u, 0.2, 1.2)))
            c.drawCircle(bx, ky, 40, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.6))); stroke(c, circle(bx, ky, 40), CYAN, 6, 1.0)
        elif i == 7:
            ky = by - 40; c.drawCircle(bx, ky, 40, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.6))); stroke(c, circle(bx, ky, 40), CYAN, 6, 1.0)
            arrow(c, bx + 120, oy + 30, bx + 120, by - 50, WHITE, 6, seg(u, 0.2, 0.5))
        elif i in (8, 9):
            th = ring_temp(c, 1640, 360, (320 if i == 8 else 100), u)
        elif i == 10:
            k = seg(u, 0.2, d - 0.3)
            c.drawCircle(bx, by - 40, 40 * (1 - k), skia.Paint(AntiAlias=True, Color=col(CYAN, 0.6)))
            bubbles(c, bx, by - 60, t, n=14, rise=200 * k + 30, spread=60 + 140 * k, sp=2.0)
        elif i == 11:
            k = eout(seg(u, 0.2, d - 0.3)); r = lerp(40, 420, k)
            glow_blob(c, bx, by - 60 - r * 0.4, r * 1.2, WHITE, 0.30); stroke(c, circle(bx, by - 60 - r * 0.4, r), WHITE, 6, 0.9, glow=1.0, dash=(20, 14), phase=t * 30)
        elif i in (12, 13):
            k = seg(u, 0.0, d - 0.2)
            for j in range(16):
                an = math.radians(-160 + j * 9); rr = 120 + 700 * eout(k) * (0.6 + 0.4 * _FR[j][0])
                p0 = (bx, oy); p1 = (bx + rr * math.cos(an), oy + rr * math.sin(an) + 500 * k * k * (i == 13))
                stroke(c, line(p0, p1), WHITE if i == 12 else ORANGE, 6, 0.9 * (1 - seg(k, 0.7, 1.0)), glow=1.0, trim=(seg(k, 0, 0.6), 1.0))
                if i == 13: fire(c, p1[0], p1[1], 60, 90, t, 1 - seg(k, 0.7, 1.0), seed=j)
            if i == 13: fireball(c, bx, oy, seg(u, 0.0, d), t, 0.8)
    elif i in (14, 15):
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
        triangle(c, CX, 600, 280, t, k=seg(u, 0.1, d - 0.3) if i == 14 else 1.0, cut=(2 if (i == 15 and u > 0.8) else -1))
        if i == 15 and u <= 0.8: fire(c, CX, 640, 120, 170, t)
    elif i in (16, 17, 18, 19, 20):
        z = {16: 1.8, 17: 1.4, 18: 1.5, 19: 1.4, 20: 1.4}[i]
        cam(c, lerp(z, z + 0.08, seg(u, 0, d)), PX - 160 * (i == 16) - 120 * (i in (17, 19, 20)), 700 if i == 16 else 450, t=t)
        lid = 0.0 if i == 16 else (smooth(seg(u, 0.15 * d, 0.6 * d)) if i == 17 else 1.0)
        lidv = lid if i != 20 else lerp(1.0, 0.1, smooth(seg(u, 0.25 * d, 0.6 * d)))
        kk = smooth(seg(u, 0.1 * d, 0.4 * d))
        def who(c_):
            if i in (17, 20): chef(c_, 720, t, facing=1, arm_len=64, fear=0.3, hands=(None, lid_rim(lidv)))
            elif i == 19: chef(c_, 640, t, facing=1, gaze=1, hands=(None, None))
        kitchen(c, t, burner=(1 - seg(u, 0.4 * d, 0.6 * d)) if i == 16 else 0.0, who=who if i not in (16, 18) else None)
        fh = 300 if i in (16, 17) and lid < 0.8 else (300 * (1 - seg(u, 0.0, 1.5)) if i == 18 else 0)
        if i == 17: fh = 300 * (1 - seg(lid, 0.8, 1.0))
        pan(c, t, lid=lidv); fire(c, PX, TOP - 66, 330, fh, t)
        if i == 16:
            kn = PX - 120; rot = 90 * smooth(seg(u, 0.35 * d, 0.55 * d))    # close on the knob: a hand turns it off
            stroke(c, line((kn, KNOBY), (kn + 22 * math.cos(math.radians(-90 + rot)), KNOBY + 22 * math.sin(math.radians(-90 + rot)))), YEL, 6, 1.0, glow=0.8)
            wr = mix((kn - 420, KNOBY + 260), (kn - 70, KNOBY + 14), kk)
            forearm(c, (wr[0] - 300, wr[1] + 200), wr, 1.0, cup=0.6)
            stroke(c, circle(kn, KNOBY, 40), GREEN, 6, seg(u, 0.55 * d, 0.7 * d), glow=1.2)
        if i == 18:
            for j in range(6):
                ph = (t * 1.3 + j / 6) % 1.0
                arrow(c, PX - 420 + 840 * (j % 2), TOP - 300 - 60 * j % 180, PX - 250 + 500 * (j % 2), TOP - 200 - 60 * j % 180, CYAN, 5, 0.6 * (1 - seg(u, 0.5, 1.0)))
            xmark(c, PX + 400, TOP - 300, 50, seg(u, 0.5, 0.8), 1.0, w=12)
        if i == 19: ring(c, PX + 460, TOP - 330, 90, seg(u, 0, d), "", CYAN, 1.0)
        if i == 20: fire(c, PX, TOP - 66, 330, 300 * seg(u, 0.45 * d, 0.7 * d), t); xmark(c, PX + 420, TOP - 330, 60, seg(u, 0.7 * d, 0.85 * d), 1.0, w=13)
    elif i in (21, 22):                          # he picks the burning pan up by its handle; oil spills on him
        k = smooth(seg(u, 0.15 * d, 0.6 * d)) if i == 21 else 1.0
        px_, py_, tl = lerp(PX, PX + 160, k), TOP - 20 - 120 * k, lerp(0, -8, k) + (6 * math.sin(t * 5) if i == 22 else 0)
        hd = handle_end(px_, py_, tl)
        cam(c, 1.3, PX + 260, 470, t=t)
        kitchen(c, t, burner=0.0, who=lambda c_: chef(c_, 1740, t, facing=-1, fear=0.8, gaze=-1, arm_len=58, red=0.5 * (i == 22), hands=((hd[0] + 30, hd[1] + 10), hd)))
        pan(c, t, x=px_, y=py_, tilt=tl); fire(c, px_, py_ - 66, 280, 240, t)
        if i == 22:
            for j in range(12):
                ph = (t * 0.9 + j / 12) % 1.0; x0 = lerp(px_ + 190, hd[0], ph if j % 2 else 0.3)
                c.drawCircle(x0 + 6 * math.sin(j), lerp(py_ - 60, TOP + 340, ph * ph), 9, skia.Paint(AntiAlias=True, Color=col(ORANGE, math.sin(ph * math.pi))))
            glow_blob(c, hd[0], hd[1], 90, RED, 0.5 + 0.2 * math.sin(t * 9))
        xmark(c, px_, py_ - 260, 90, seg(u, 0.6, 0.85) if i == 21 else 0.0, 1.0, w=16)
    elif i in (23, 24):
        lift_ = smooth(seg(u, 0.1 * d, 0.4 * d)) if i == 23 else 0.0
        by_ = TOP - 150 - 80 * lift_
        sx_, sy_ = PX - 260, TOP - 260
        if i == 23: who = lambda c_: chef(c_, 400, t, facing=1, fear=0.5, arm_len=60, hands=((PX - 530, by_ + 20), (PX - 520, by_ - 30)))
        else: who = lambda c_: chef(c_, 540, t, facing=1, arm_len=66, hands=((sx_ - 70, sy_ - 40), (sx_ - 60, sy_ - 120)))
        cam(c, 1.3, PX - 100, 450, t=t); kitchen(c, t, burner=0.0, who=who); pan(c, t)
        if i == 23:
            fire(c, PX, TOP - 66, 330, 330, t)
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(PX - 520, by_ - 110, PX - 360, by_ + 110), 20, 20); fill(c, b, (24, 26, 32), 1.0); stroke(c, b, WHITE, 6, 1.0)
            text(c, "دقيق", PX - 440, by_, 50, WHITE, 1.0, maxw=140); xmark(c, PX - 440, by_, 120, seg(u, 0.45, 0.7), 1.0, w=16)
        else:
            fh = 160 * (1 - seg(u, 1.0, 2.2)); fire(c, PX, TOP - 66, 200, fh, t)
            soda(c, PX - 260, TOP - 260, t, tilt=-60 * seg(u, 0.3, 0.7), pour=seg(u, 0.6, 0.8) * (1 - seg(u, 2.2, 2.5)))
            check(c, PX + 300, TOP - 330, 50, seg(u, 2.0, 2.4))
    elif i == 25:
        cam(c, lerp(1.0, 0.92, seg(u, 0, d)), PX, 420, shake=4, t=t); kitchen(c, t, 0.7); pan(c, t); fire(c, PX, TOP - 66, 700, 600, t)
    elif i == 26:
        k = smooth(seg(u, 0.1, d - 0.3))
        cam(c, 1.0, CX, 540, t=t); c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
        glow_blob(c, 1300, 560, 400, ORANGE, 0.35 * (1 - k))
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(860, 220, 1160, 920)); stroke(c, dr, WHITE, 7, 1.0)
        c.save(); c.translate(860, 0); c.scale(lerp(0.15, 1.0, k), 1); door = skia.Path(); door.addRect(skia.Rect.MakeLTRB(0, 220, 300, 920)); fill(c, door, (26, 27, 34), 1.0); stroke(c, door, WHITE, 7, 1.0); c.restore()
        wk = smooth(seg(u, 0, 0.45 * d)); x = lerp(1060, 660, wk); hold = (860 + 300 * lerp(0.15, 1.0, k), 600)
        ph = t * 7.0; fk = 1.0 if wk < 1 else 0.0
        figure(c, (x, 920 - LEG * 1.6), 1.6, t, 1.0, facing=-1 if wk < 1 else 1, gaze=-1 if wk < 1 else 1, arm_len=56 if wk >= 1 else 52,
               feet=((x + 35 * math.sin(ph) * fk, 920 - 16 * max(0, math.cos(ph)) * fk), (x - 35 * math.sin(ph) * fk, 920 - 16 * max(0, -math.cos(ph)) * fk)),
               hands=(None, hold if wk >= 1 else None))
    elif i == 27:
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
        stroke(c, line((-100, 960), (W + 100, 960)), DIM, 4, 0.7, glow=0.3, core=False)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(1180, 260, 1480, 960)); fill(c, dr, (26, 27, 34), 1.0); stroke(c, dr, WHITE, 7, 1.0)
        glow_blob(c, 1330, 600, 300, ORANGE, 0.2 + 0.06 * math.sin(t * 7))
        k = smooth(seg(u, 0.05 * d, 0.3 * d)); hip = (760, 960 - LEG * 1.6); ear = point(hip, 1.6, 1, 0, *EAR)
        hd = mix(point(hip, 1.6, 1, 0, 24, -8), (ear[0] - 4, ear[1] + 26), k)
        figure(c, hip, 1.6, t, 1.0, facing=1, gaze=1, hands=(None, hd), arm_len=52)
        ph_ = skia.Path(); ph_.addRoundRect(skia.Rect.MakeLTRB(hd[0] - 12, hd[1] - 36, hd[0] + 12, hd[1] + 16), 6, 6); fill(c, ph_, (16, 17, 22)); stroke(c, ph_, CYAN, 3, 1.0, glow=0.8)
        bub = skia.Path(); bub.addRoundRect(skia.Rect.MakeLTRB(840, 280, 1100, 420), 30, 30); stroke(c, bub, YEL, 5, seg(u, 0.35, 0.5), glow=0.6)
        tx(c, "١٨٠", 970, 350, 90, YEL, seg(u, 0.35, 0.5), 1, maxw=220)
    elif i in (28, 29):
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
        stroke(c, line((120, 900), (W - 120, 900)), DIM, 4, 0.5, glow=0.2, core=False)
        if i == 28:
            fire(c, 640, 880, 260, 360 * (1 - seg(u, 0.8, 1.8)), t)
            for j in range(4): stroke(c, line((520 + j * 80, 900), (600 + j * 60, 820)), ORANGE, 12, 1.0, glow=0.4)
            glass(c, 1300, 900, 1.0, t, tilt=-30 * seg(u, 0.4, 0.8)); check(c, 640, 560, 60, seg(u, 1.6, 2.0))
        else:
            pan(c, t, x=CX, y=880, s=1.2); fireball(c, CX, 830, seg(u, 0.4, d), t, 0.9)
            glass(c, CX - 500, 720, 1.0, t, tilt=110)
    elif i == 30:
        ws = [wt(30, "اقفل", 0.2), wt(30, "غطي", 0.9), wt(30, "استنى", 1.6)]
        cam(c, 1.0, CX, 540, t=t); c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
        for j, (xx, lab) in enumerate(((1480, "اقفل"), (960, "غطي"), (440, "استنى"))):
            k = back(seg(u, ws[j], ws[j] + 0.3))
            if k <= 0: continue
            stroke(c, circle(xx, 500, 200 * k), GREEN, 6, 0.8, glow=0.8)
            if j == 0:
                stroke(c, circle(xx, 500, 70 * k), WHITE, 8, 1.0); stroke(c, line((xx, 500), (xx, 430)), WHITE, 8, 1.0)
            elif j == 1:
                l = skia.Path(); l.addArc(skia.Rect.MakeLTRB(xx - 110 * k, 470 - 50 * k, xx + 110 * k, 470 + 50 * k), 180, 180); l.close(); stroke(c, l, CYAN, 7, 1.0)
                stroke(c, line((xx - 100 * k, 540), (xx + 100 * k, 540)), WHITE, 8, 1.0)
            else: ring(c, xx, 500, 100 * k, seg(u, ws[2], d), "", CYAN, 1.0)
            text(c, ar_num(j + 1), xx + 170, 320, 96, YEL, clamp(k), maxw=200); tx(c, lab, xx, 820, 100, WHITE, clamp(k), 1, maxw=440)
    else:
        wa = wt(31, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); sky(c, t)
            N.bolt(c, CX + 840, 180, CX + 800, 840, eout(seg(u, 0.05, 0.3)), 1.0, seed=5)
        else:
            v = u - wa
            cam(c, lerp(1.25, 1.1, eout(seg(v, 0, 1.4))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(12, 12, 16)))
            dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(500, 200, 860, 980)); stroke(c, dr, WHITE, 7, 1.0)
            sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(1000, 520, 1120, 680), 14, 14); stroke(c, sw, WHITE, 7, 1.0)
            stroke(c, line((1060, 560), (1060, 640)), YEL, 8, 1.0, glow=1.0)
            for j in range(6):
                ph = (t * 0.4 + j / 6) % 1.0
                p = skia.Path(); p.moveTo(560 + 700 * ph, 900 - 160 * j % 500); p.quadTo(620 + 700 * ph, 860 - 160 * j % 500, 680 + 700 * ph, 900 - 160 * j % 500)
                stroke(c, p, GREEN, 4, 0.5 * math.sin(ph * math.pi), glow=0.8, core=False)
            kk = smooth(seg(v, 0.3, 1.4)); hip = (1260, 980 - LEG * 1.6)
            figure(c, hip, 1.6, t, 1.0, facing=-1, gaze=-1, fear=0.3, arm_len=56, hands=(None, mix(point(hip, 1.6, -1, 0, 24, -8), (1100, 610), kk)))
    c.restore()

    # ================= words =================
    if i == 0: C("الزيت ولّع في الطاسة", -1.0, px=104)
    elif i == 1: C("والنار طالعة لحد السقف", 0.0, color=ORANGE, px=100)
    elif i == 2:
        wa = wt(2, "هي", 2.0); C("أول حاجة إيدك هتعملها…", 0.0, wa - 0.15)
        if u >= wa: k = seg(u, wa, wa + 0.25); big(c, "هي اللي هتحرق المطبخ كله", 300, 130, RED, out(k), k)
    elif i == 3: C("هتجري على الحنفية", 0.0, color=CYAN, px=104)
    elif i == 4: C("وترميها على النار", 0.0, px=104)
    elif i == 5: k = seg(u, 0.4, 0.7); big(c, "كورة نار", 300, 200, RED, out(k), k)
    elif i == 6: C("المية أتقل من الزيت", 0.0, color=CYAN, px=104)
    elif i == 7: C("بتنزل تحته… لقاع الطاسة", 0.0)
    elif i == 8: C("الزيت سخن أوي", 0.0, color=ORANGE, px=104)
    elif i == 9: C("والمية بتغلي على ١٠٠ درجة بس", 0.0, color=CYAN)
    elif i == 10: C("بتتحول لبخار في لحظة", 0.0, px=104)
    elif i == 11:
        C("كوباية المية…", 0.0, wt(11, "بتبقى", 1.0) - 0.1)
        wa = wt(11, "حجمه", 1.6)
        if u >= wa:
            n = int(round(1700 * eout(seg(u, wa, wa + 1.0)) / 10) * 10); k = seg(u, wa, wa + 0.25)
            tx(c, ar_num(n) + " مرة", 1560, 300, 150, YEL, out(k), k, maxw=700)
    elif i == 12: C("البخار بيطلع لفوق… زي الانفجار", 0.0, px=96)
    elif i == 13: C("وبياخد معاه الزيت المولع", 0.0, color=RED, px=100)
    elif i == 14: C("النار محتاجة تلات حاجات", 0.0, color=YEL, px=100)
    elif i == 15: C("اقطع واحدة… والنار تموت", 0.0, color=GREEN, px=100)
    elif i == 16: tx(c, "١", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اقفل البوتاجاز", 0.3, color=GREEN, px=110)
    elif i == 17: tx(c, "٢", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("غطي الطاسة بغطا حديد", 0.3, color=GREEN, px=100)
    elif i == 18: C("من غير هوا… النار هتطفى لوحدها", 0.0, color=CYAN, px=92)
    elif i == 19: tx(c, "٣", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("سيب الغطا لحد ما الطاسة تبرد", 0.3, px=92)
    elif i == 20: C("لو شلته بدري… ممكن يولع تاني", 0.0, color=RED, px=92)
    elif i == 21: C("ما تشيلش الطاسة", 0.0, color=RED, px=110)
    elif i == 22: C("الزيت هيتدلق عليك", 0.0, color=RED, px=104)
    elif i == 23: C("وما ترميش دقيق", 0.0, color=RED, px=104)
    elif i == 24: C("النار الصغيرة: بيكربونات الصودا", 0.0, color=GREEN, px=92)
    elif i == 25: C("طب لو النار كبرت؟", 0.0, color=ORANGE, px=104)
    elif i == 26: C("اطلع… واقفل الباب وراك", 0.0, color=YEL, px=104)
    elif i == 27: C("المطافي: ١٨٠", 0.0, color=RED, px=110)
    elif i == 28: C("المية بتطفي الخشب والورق", 0.0, color=GREEN, px=100)
    elif i == 29: C("بس مع الزيت… وقود للانفجار", 0.0, color=RED, px=100)
    elif i == 30: pass
    else:
        wa = wt(31, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(31, "ليه", 3.0)
            C("المرة الجاية: ريحة غاز في البيت", wa, d - 0.2, px=84)
            C("ليه أول حاجة هتعملها ممكن تفجره؟", wq, d + 9, color=YEL, px=90, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1045, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def ring_temp(c, x, y, deg, u):
    """A thermometer that climbs to `deg` (°C)."""
    k = eout(seg(u, 0.2, 1.2)); v = deg * k; top = 640
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 34, y, x + 34, y + top), 34, 34); stroke(c, b, WHITE, 6, 1.0)
    stroke(c, circle(x, y + top + 50, 64), WHITE, 6, 1.0)
    cc = ORANGE if deg > 150 else CYAN
    c.drawCircle(x, y + top + 50, 52, skia.Paint(AntiAlias=True, Color=col(cc, 0.8)))
    h = top * v / 360.0
    f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(x - 20, y + top - h, x + 20, y + top + 20), 20, 20); fill(c, f, cc, 0.8); stroke(c, f, cc, 4, 1.0, glow=1.0)
    tx(c, "°" + ar_num(int(round(v / 10) * 10)), x - 180, y + top - h, 110, cc, 1.0, 1, maxw=320)
    return v


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, E2 / 2, D2 / 2, A1, C2, E2 / 2, A1], clock=(0, 4), quiet=(1e9, 1e9),
                bright=[(T[16], T[21]), (T[28], K.END)], open_hit=T[0] - K.CUT + 0.35,
                hits=(T[2] + wt(2, "هي", 2.0), T[5], T[13], T[25], T[29] + 0.4), chimes=(T[16], T[17], T[19]),
                risers=((T[1], T[2] + wt(2, "هي", 2.0)), (T[4], T[5]), (T[10], T[12])))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j04")
