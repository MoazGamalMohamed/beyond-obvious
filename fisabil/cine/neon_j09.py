# -*- coding: utf-8 -*-
"""Physics of Danger, film 9: "the gas water heater in the bathroom" (carbon monoxide). 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9010_*.wav + json exist.
    python fisabil/cine/neon_j09.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
Physics/biology: a flame short of oxygen burns incompletely and makes carbon monoxide (CO): no colour, no smell.
Haemoglobin binds CO about 200-250 times more strongly than O2, so the blood stops carrying oxygen; the first signs
are headache, dizziness and sleepiness. CO is drawn only as grey dashed dots, labelled, never as a visible smoke.
"""
import math, os, sys
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
import rig as R
from rig import figure, point, LEG, EAR
from neon_j01 import arrow, ring, tx, wt, phone
from neon_j08 import kid

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9010"; SCRIPT = os.path.join(HERE, "films", "J09_carbon_monoxide.md")
SECTION = {4, 10, 16, 19, 23, 27}
BG = skia.Color(10, 10, 14)
FL, L_, R_, TOP = 920, 300, 1620, 300          # bathroom floor, walls, ceiling
HX0, HY0, HX1, HY1 = 1330, 400, 1540, 700      # heater box
BLOOD = (200, 40, 60)


def heater(c, t, a=1.0, on=1.0, lack=0.0, flue=False):
    """Gas water heater on the right wall; lack 0 (clean blue flame) .. 1 (starved yellow flame)."""
    hb = skia.Path(); hb.addRoundRect(skia.Rect.MakeLTRB(HX0, HY0, HX1, HY1), 24, 24)
    fill(c, hb, (20, 21, 28), a); stroke(c, hb, WHITE, 7, a)
    win = skia.Path(); win.addRoundRect(skia.Rect.MakeLTRB(HX0 + 40, HY1 - 110, HX1 - 40, HY1 - 30), 14, 14); stroke(c, win, DIM, 4, a)
    if on > 0:
        fc = tuple(int(lerp(CYAN[j], ORANGE[j], lack)) for j in range(3))
        for j in range(4):
            fx = HX0 + 70 + j * 24; hh = lerp(30, 50, lack) + 8 * math.sin(t * (9 + 9 * lack) + j * 1.7) * (0.3 + lack)
            fl = skia.Path(); fl.moveTo(fx - 9, HY1 - 40); fl.quadTo(fx + 4 * math.sin(t * 7 + j) * lack, HY1 - 40 - hh, fx + 9, HY1 - 40)
            fill(c, fl, fc, on * a); glow_blob(c, fx, HY1 - 55, 30, fc, 0.4 * on * a)
    stroke(c, line(((HX0 + HX1) / 2, HY1), ((HX0 + HX1) / 2, FL - 60)), DIM, 6, a, glow=0.2)              # water pipe
    if flue:
        fp = line(((HX0 + HX1) / 2, HY0), ((HX0 + HX1) / 2, TOP + 40), (R_ + 160, TOP + 40))
        stroke(c, fp, WHITE, 16, a, glow=0.4)
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1.0; glow_blob(c, R_ + 160 + 120 * ph, TOP + 20 - 60 * ph, 50, DIM, 0.6 * (1 - ph) * a)


def bathroom(c, t, a=1.0, steam=0.0, door=0.0, win=0.0, heat_on=1.0, lack=0.0, flue=False, vent=False, alarm=None):
    """Side section of a small bathroom: door on the left wall, window high on the back, shower, heater."""
    c.drawPaint(skia.Paint(Color=BG))
    rm = skia.Path(); rm.addRect(skia.Rect.MakeLTRB(L_, TOP, R_, FL)); stroke(c, rm, DIM, 6, a, glow=0.3)
    stroke(c, line((L_ - 400, FL), (R_ + 400, FL)), WHITE, 7, a, glow=0.3)
    # door (left wall) swings open with door
    dw = 30; dx = L_; d0 = FL - 380
    stroke(c, line((dx, d0), (dx, FL)), (10, 10, 14), 14, a, glow=0, core=False)
    stroke(c, line((dx, d0), (dx - 300 * math.sin(door * math.pi / 2), lerp(d0, d0 + 20, door))), WHITE, 9, a, glow=0.4)
    stroke(c, line((dx, FL), (dx - 300 * math.sin(door * math.pi / 2), FL)), WHITE, 9, a * (door > 0.02), glow=0.4)
    if vent:
        vr = skia.Path(); vr.addRect(skia.Rect.MakeLTRB(dx - 34, FL - 170, dx + 34, FL - 30)); stroke(c, vr, GREEN, 5, a, glow=0.6)
        for j in range(6): stroke(c, line((dx - 26, FL - 152 + j * 22), (dx + 26, FL - 152 + j * 22)), GREEN, 4, a, glow=0.6)
    # window high on the back wall
    wx0, wx1, wy0, wy1 = 760, 1000, TOP + 140, TOP + 300
    wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1)); stroke(c, wp, CYAN, 6, a, glow=0.6)
    stroke(c, line((wx0, wy0), (wx0 + (wx1 - wx0) * (1 - 0.8 * win), wy0 + 40 * win)), CYAN, 5, a, glow=0.5)
    stroke(c, line(((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)), CYAN, 4, 0.6 * a * (1 - win), glow=0.3)
    if win > 0.3:
        for j in range(4):
            ph = (t * 0.7 + j / 4) % 1.0; yy = wy0 + 40 + 30 * j
            stroke(c, line((lerp(wx0 + 40, wx1 + 160, ph), yy), (lerp(wx0 + 40, wx1 + 160, ph) + 70, yy)), CYAN, 5, a * win * (1 - ph), glow=0.8)
    # shower
    stroke(c, line((L_ + 200, TOP), (L_ + 200, TOP + 120), (L_ + 260, TOP + 140)), WHITE, 7, a, glow=0.3)
    for j in range(12):
        ph = (t * 1.6 + j * 0.13) % 1.0
        x = L_ + 240 + (j % 5) * 18 + 60 * ph; y = TOP + 160 + 520 * ph
        stroke(c, line((x, y), (x + 6, y + 22)), CYAN, 3, 0.6 * a * heat_on, glow=0.6, core=False)
    heater(c, t, a, heat_on, lack, flue)
    for j in range(int(10 * steam)):
        ph = (t * 0.12 + j * 0.23) % 1.0
        glow_blob(c, L_ + 260 + (j * 113) % 900, TOP + 120 + 300 * (1 - ph), 120, WHITE, 0.16 * steam * a * math.sin(ph * math.pi))
    if alarm is not None:
        ax, ay = 1150, TOP + 60
        stroke(c, circle(ax, ay, 34), WHITE, 6, a); c.drawCircle(ax, ay, 9, skia.Paint(AntiAlias=True, Color=col(RED if alarm > 0 else GREEN, a)))
        if alarm > 0:
            for j in range(3):
                ph = (t * 1.5 + j / 3) % 1.0; stroke(c, circle(ax, ay, 40 + 90 * ph), RED, 4, alarm * a * (1 - ph), glow=0.8)


def co_dots(c, t, k, a=1.0, x0=L_ + 40, x1=R_ - 40, y0=TOP + 40, y1=FL - 40, label=False):
    """Carbon monoxide: dashed grey rings drifting through the room (k = how much of the room it fills)."""
    n = int(60 * k)
    for j in range(n):
        h1 = (math.sin(j * 12.9898) * 43758.5453) % 1.0; h2 = (math.sin(j * 78.233) * 12345.678) % 1.0
        ph = (h2 + t * 0.03 * (0.5 + h1)) % 1.0; qx = (h1 + 0.04 * math.sin(t * 0.7 + j)) % 1.0
        x = lerp(x0, x1, qx); y = lerp(y0, y1, ph)
        stroke(c, circle(x, y, 16), DIM, 3.5, 0.8 * a, glow=0.2, dash=(6, 6), phase=t * 20, core=False)
    if label and k > 0: tx(c, "CO", x1 - 80, y0 + 40, 70, DIM, a, 1, maxw=200)


def mol(c, x, y, kind, s=1.0, a=1.0, t=0.0):
    """O2 = two cyan balls; CO = white C + cyan O (grey dashed halo); CO2 = O C O."""
    def ball(bx, r, cc, lab):
        glow_blob(c, bx, y, 1.6 * r, cc, 0.3 * a); c.drawCircle(bx, y, r, skia.Paint(AntiAlias=True, Color=col((22, 23, 30), a)))
        stroke(c, circle(bx, y, r), cc, 6, a, glow=0.6); text(c, lab, bx, y + 2, r * 1.0, cc, a, wt="Bold", maxw=2 * r)
    r = 40 * s
    if kind == "O2": ball(x - 0.75 * r, r, CYAN, "O"); ball(x + 0.75 * r, r, CYAN, "O")
    elif kind == "CO":
        stroke(c, circle(x, y, 2.2 * r), DIM, 3, 0.7 * a, glow=0, dash=(10, 10), phase=t * 30, core=False)
        ball(x - 0.75 * r, r, WHITE, "C"); ball(x + 0.75 * r, r, CYAN, "O")
    else: ball(x - 1.5 * r, r, CYAN, "O"); ball(x, r, WHITE, "C"); ball(x + 1.5 * r, r, CYAN, "O")


def rbc(c, x, y, s, t, cargo="O2", a=1.0, spin=0.0):
    """A red blood cell (the oxygen carrier) with its cargo docked on top."""
    c.save(); c.translate(x, y); c.rotate(spin)
    d = skia.Path(); d.addOval(skia.Rect.MakeLTRB(-90 * s, -50 * s, 90 * s, 50 * s))
    fill(c, d, (60, 14, 22), a); stroke(c, d, BLOOD, 7 * s + 2, a, glow=0.8)
    i_ = skia.Path(); i_.addOval(skia.Rect.MakeLTRB(-46 * s, -20 * s, 46 * s, 20 * s)); stroke(c, i_, BLOOD, 4, 0.6 * a, glow=0.3)
    c.restore()
    if cargo: mol(c, x, y - 84 * s, cargo, 0.5 * s, a, t)


def vessel(c, t, frac_co=0.0, a=1.0, y=600, speed=1.0):
    """A blood vessel, cells flowing left to right, a share of them carrying CO instead of O2."""
    for sg in (-1, 1): stroke(c, line((-100, y + sg * 230), (W + 100, y + sg * 230)), BLOOD, 8, a, glow=0.6)
    for j in range(8):
        x = (j * 380 + t * 160 * speed) % 3040 - 300
        cargo = "CO" if (j * 0.37) % 1.0 < frac_co else "O2"
        rbc(c, x, y + 70 + 30 * math.sin(j * 2.1), 1.4, t, cargo, a, spin=10 * math.sin(t + j))


def head_heart(c, t, k, a=1.0, x=CX, y=1020, s=1.9):
    """Person outline with brain and heart; k 0 bright .. 1 starved (dim, red, slow)."""
    character(c, x, y, s, t, a * 0.35, legs=True)
    bc = tuple(int(lerp(CYAN[j], RED[j], k)) for j in range(3))
    by = y - 200 * s
    glow_blob(c, x, by, 50 * s, bc, (0.6 - 0.4 * k) * a)
    stroke(c, circle(x, by, 30 * s), bc, 6, a, glow=0.8, dash=(30, 12), phase=t * 20 * (1 - k))
    beat = abs(math.sin(t * math.pi * lerp(1.3, 0.6, k))) ** 6
    hs = (1 + 0.15 * beat) * s / 2.4; hx, hy = x + 12 * s, y - 110 * s
    hp = skia.Path(); hp.moveTo(hx, hy + 40 * hs); hp.cubicTo(hx - 70 * hs, hy - 10 * hs, hx - 30 * hs, hy - 60 * hs, hx, hy - 25 * hs)
    hp.cubicTo(hx + 30 * hs, hy - 60 * hs, hx + 70 * hs, hy - 10 * hs, hx, hy + 40 * hs)
    fill(c, hp, bc, (0.8 - 0.4 * k) * a); glow_blob(c, hx, hy, 60 * s / 2.4 * 1.3, bc, 0.4 * a)


def cooker(c, x, y, s, t, a=1.0):
    """Teaser: a pressure cooker on a burner, the weight hissing."""
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 220 * s, y - 260 * s, x + 220 * s, y), 40 * s, 40 * s)
    fill(c, b, (20, 21, 28), a); stroke(c, b, WHITE, 7, a)
    ld = skia.Path(); ld.addRoundRect(skia.Rect.MakeLTRB(x - 240 * s, y - 300 * s, x + 240 * s, y - 250 * s), 20 * s, 20 * s); stroke(c, ld, WHITE, 7, a)
    stroke(c, line((x + 240 * s, y - 275 * s), (x + 420 * s, y - 275 * s)), WHITE, 12, a)
    stroke(c, line((x, y - 300 * s), (x, y - 350 * s)), YEL, 10, a, glow=0.8)
    for j in range(4):
        ph = (t * 1.2 + j / 4) % 1.0; glow_blob(c, x + 20 * math.sin(j + t * 3), y - 380 * s - 220 * ph * s, 60 * s, WHITE, 0.4 * (1 - ph) * a)
    for j in range(5):
        fx = x - 120 * s + j * 60 * s; fl = skia.Path(); fl.moveTo(fx - 14 * s, y + 30 * s); fl.quadTo(fx, y - 10 * s - 6 * math.sin(t * 9 + j), fx + 14 * s, y + 30 * s); fill(c, fl, CYAN, a)


PS = 1.2                                          # a person in the bathroom (door ~2 m)
KNOB = (HX0 + 44, HY1 - 44)                       # the heater's gas knob (low on its front)
def hipx(x): return (x, FL - LEG * PS)


def person(c, x, t, a=1.0, **kw):
    kw.setdefault("arm_len", 52)
    figure(c, hipx(x), PS, t, a, **kw)


def head_pts(x, lean=0.0, f=1):
    hip = hipx(x); return point(hip, PS, f, lean, -30, -196), point(hip, PS, f, lean, 40, -196)


def seated_floor(c, x, t, a=1.0, droop=0.0, **kw):
    """Sitting on the floor against the wall, knees up; droop 0..1 lets the head and body sag."""
    hip = (x, FL - 10)
    figure(c, hip, PS, t, a, facing=1, lean=-8 + 26 * droop, head_tilt=30 * droop, feet=((x + 90, FL), (x + 76, FL)), knee=(-1, -1),
           hands=((x + 70, FL - 60), (x + 84, FL - 50)), eyes=1.0 - 0.9 * droop, arm_len=52, **kw)


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # closed bathroom, heater on, warm water: he showers
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 610, t=t); bathroom(c, t, steam=0.6 + 0.4 * seg(u, 0, d))
        sc = 10 * math.sin(t * 7); hl, hr = head_pts(L_ + 290)
        person(c, L_ + 290, t, facing=0, hands=((hl[0] + sc, hl[1]), (hr[0] - sc, hr[1])), eyes=0.15)
    elif i in (1, 2, 3):                         # dizzy, headache, sleepy: the camera sways with him
        sw = 0.6 + 0.4 * seg(u, 0, d) if i > 1 else seg(u, 0.2 * d, d)
        c.translate(CX, H / 2); c.rotate(3 * math.sin(t * 1.3) * sw); c.translate(-CX, -H / 2)
        z = {1: 1.5, 2: 1.65, 3: 1.2}[i]
        cam(c, lerp(z, z + 0.1, seg(u, 0, d)), L_ + 290 if i < 3 else CX, FL - 210 if i < 3 else 610, t=t)
        bathroom(c, t, steam=1.0, lack=0.6)
        ln = 8 * math.sin(t * 1.7) * sw; hl, hr = head_pts(L_ + 290, ln)
        if i == 1: hands = ((L_ + 20, FL - 260), hr)                       # one hand finds the wall, one to the head
        else: hands = (hl, hr)
        yawn = 0.5 + 0.5 * math.sin(t * 1.1)
        person(c, L_ + 290, t, facing=1 if i == 1 else 0, lean=ln, hands=hands, fear=0.3 * sw, eyes=lerp(1.0, 0.25, sw * (yawn if i == 2 else 0.6)),
               head_tilt=12 * math.sin(t * 1.3) * sw)
        if i == 2:
            for j in range(3):
                ph = (t * 0.9 + j / 3) % 1.0; stroke(c, circle(L_ + 290, FL - LEG * PS - 205 * PS, 40 + 50 * ph), RED, 4, (1 - ph), glow=0.8)
        c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(80 * sw))))
        if i == 3: co_dots(c, t, seg(u, 0.4, d), 1.0, label=True)
    elif i == 4:                                 # a flame needs lots of oxygen
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), (HX0 + HX1) / 2, HY1 - 120, t=t); bathroom(c, t, lack=0.0)
        for j in range(3):
            ph = (t * 0.5 + j / 3) % 1.0; mol(c, lerp(HX0 - 300, HX0 + 120, ph), HY1 - 60 - 60 * j, "O2", 0.7, math.sin(ph * math.pi))
    elif i in (5, 6):                            # closed room: oxygen runs low, the flame burns short
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 610, t=t)
        lk = seg(u, 0.3, d) if i == 5 else 1.0
        bathroom(c, t, lack=lk, steam=0.5)
        n = int(lerp(9, 2, lk))
        for j in range(n):
            mol(c, L_ + 160 + (j * 137) % 1100, TOP + 140 + (j * 91) % 420 + 20 * math.sin(t + j), "O2", 0.75, 1.0)
        if i == 6: tx(c, "احتراق ناقص", (HX0 + HX1) / 2, HY0 - 70, 56, ORANGE, seg(u, 0.3, 0.6), 1, maxw=420)
    elif i == 7:                                 # instead of CO2 -> CO
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        wa = wt(7, "بتطلع", 1.4)
        mol(c, 560, 600, "CO2", 2.4, 1.0 - 0.6 * seg(u, wa, wa + 0.3))
        xmark(c, 560, 600, 220, seg(u, wa, wa + 0.3), 1.0, w=14)
        arrow(c, 900, 600, 1100, 600, WHITE, 8, seg(u, wa + 0.2, wa + 0.5), head=24)
        k = seg(u, wa + 0.4, wa + 0.8); mol(c, 1400, 600, "CO", 2.4 * back(k) if k > 0 else 0.01, k, t)
        tx(c, "أول أكسيد الكربون", 1400, 880, 72, WHITE, k, 1, maxw=600)
    elif i in (8, 9):                            # no colour, no smell
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 610, t=t); bathroom(c, t, lack=1.0, steam=0.4)
        character(c, L_ + 290, FL, 1.0, t, look=0.2)
        co_dots(c, t, 0.8 * (1 - 0.7 * seg(u, 0.5, d)) if i == 9 else 0.8, 1.0, label=True)
        if i == 8:
            for j, (lab, cc) in enumerate((("لون", YEL), ("ريحة", GREEN))):
                k = seg(u, 0.4 + 0.8 * j, 0.7 + 0.8 * j)
                tx(c, lab, 760 + 340 * j, 620, 70, cc, k, k, maxw=300); xmark(c, 760 + 340 * j, 620, 80, seg(u, 0.6 + 0.8 * j, 0.9 + 0.8 * j), 1.0, w=12)
    elif i in (10, 11):                          # blood carries oxygen around the body
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG)); vessel(c, t, 0.0)
        if i == 11:
            k = seg(u, 0.4, 0.9); stroke(c, circle(CX + 60, 640, 190), YEL, 6, k, glow=1.0, dash=(18, 12), phase=t * 40)
            tx(c, "هيموجلوبين", CX + 60, 900, 70, YEL, k, 1, maxw=500)
    elif i in (12, 13, 14):                      # CO grabs the carrier, 200 times harder, and stays
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        rbc(c, CX, 800, 3.0, t, None)
        dx, dy = CX, 800 - 250
        if i == 12:
            k = smooth(seg(u, 0.3, d - 0.3))
            mol(c, lerp(CX - 700, dx, k), lerp(380, dy, k), "CO", 1.6, 1.0, t)
            mol(c, lerp(dx - 400, dx - 700, k), lerp(dy - 60, 300, k), "O2", 1.6, 1.0 - 0.5 * k)
        else:
            mol(c, dx, dy, "CO", 1.6, 1.0, t)
            stroke(c, line((dx, dy + 66), (dx, 760)), YEL, 6, 1.0, glow=1.0)
            if i == 13:
                k = seg(u, 0.3, 0.6); tx(c, "× " + ar_num(200), 1450, 560, 150, YEL, k, k, maxw=520)
                mol(c, 420, 420 + 30 * math.sin(t * 2), "O2", 1.4, 0.7)
            else:
                for j in range(3):
                    ph = (t * 0.4 + j / 3) % 1.0; mol(c, lerp(260, 640, ph), 340 + 160 * j, "O2", 1.2, 0.7 * math.sin(ph * math.pi))
                stroke(c, circle(dx, dy, 180), RED, 6, seg(u, 0.4, 0.7), glow=1.0)
    elif i == 15:                                # brain and heart start to suffocate
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        head_heart(c, t, seg(u, 0.2, d), y=1060, s=2.3)
    elif i in (16, 17, 18):                      # it makes you sleepy, so instead of leaving you sit down
        cam(c, lerp(1.2, 1.3, seg(u, 0, d)), CX - 200, 640, t=t); bathroom(c, t, lack=1.0, steam=0.6)
        co_dots(c, t, 0.6, 0.8)
        if i == 16:
            k = seg(u, 0.1 * d, d)
            person(c, L_ + 290, t, facing=1, lean=6 * k, head_tilt=22 * k, eyes=1.0 - 0.8 * k, hands=(None, None))
        else:
            k = smooth(seg(u, 0.15 * d, 0.6 * d)) if i == 17 else 1.0
            if k < 1:                            # slides down the wall
                hip = (L_ + 290, lerp(FL - LEG * PS, FL - 10, k))
                figure(c, hip, PS, t, 1.0, facing=1, lean=-8 * k, feet=((L_ + 290 + 90 * k, FL), (L_ + 290 + 76 * k, FL)), knee=(-1, -1), eyes=0.4, arm_len=52)
            else:
                seated_floor(c, L_ + 290, t, droop=0.4 + (0.6 * seg(u, 0.2 * d, d) if i == 18 else 0.0))
            if i == 17:
                arrow(c, L_ + 200, FL - 300, L_ + 20, FL - 300, GREEN, 8, 0.6 * (1 - seg(u, 0.6 * d, d)), head=22)
                xmark(c, L_ + 110, FL - 300, 50, seg(u, 0.5 * d, 0.7 * d), 1.0, w=10)
        if i >= 17:
            for j in range(3):
                ph = (t * 0.5 + j / 3) % 1.0
                text(c, "z", L_ + 360 + 50 * ph, FL - 260 - 120 * ph, 40 + 14 * j, CYAN, math.sin(ph * math.pi), wt="Bold", maxw=80)
        if i == 18: c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, int(140 * seg(u, 0.3 * d, d)))))
    elif i == 19:                                # step 1: dizzy + headache + heater on -> straight out
        cam(c, 1.0, CX, 610, t=t)
        op = smooth(seg(u, 0.45 * d, 0.6 * d)); bathroom(c, t, lack=1.0, door=op)
        k = smooth(seg(u, 0.0, 0.45 * d)); k2 = smooth(seg(u, 0.6 * d, d - 0.2))
        x = lerp(L_ + 290, L_ + 90, k); x = lerp(x, L_ - 320, k2)
        hl, hr = head_pts(x, 0, -1)
        hands = (hl, (L_ + 10, FL - 190)) if 0.4 * d < u < 0.62 * d else (hl, None)
        person(c, x, t, facing=-1, hands=hands, feet=(R.ik and (None, None)) if (k in (0, 1) and k2 in (0, 1)) else
               ((x + 22 * PS * math.sin(t * 7), FL - 10 * PS * max(0, math.cos(t * 7))), (x - 22 * PS * math.sin(t * 7), FL - 10 * PS * max(0, -math.cos(t * 7)))), fear=0.3)
        co_dots(c, t, 0.5, 0.7)
    elif i == 20:                                # step 2: he opens the window
        cam(c, lerp(1.2, 1.3, seg(u, 0, d)), 880, 560, t=t)
        k = smooth(seg(u, 0.3 * d, 0.8 * d))
        bathroom(c, t, lack=1.0, door=1.0, win=k)
        hand = (lerp(870, 990 - 190 * k, smooth(seg(u, 0.1 * d, 0.3 * d))), 605)
        person(c, 860, t, facing=1, hands=(None, hand), arm_len=58, head_tilt=-20)
        co_dots(c, t, 0.5 * (1 - seg(u, 0.6 * d, d)), 0.7)
    elif i == 21:                                # step 3: turns the heater off at its knob
        cam(c, lerp(1.5, 1.6, seg(u, 0, d)), HX0 - 60, HY1 - 60, t=t)
        off = seg(u, 0.5 * d, 0.8 * d)
        bathroom(c, t, lack=1.0, door=1.0, win=1.0, heat_on=1.0 - off)
        stroke(c, circle(KNOB[0], KNOB[1], 22), WHITE, 6, 1.0)
        an = math.radians(-90 + 90 * seg(u, 0.4 * d, 0.7 * d)); stroke(c, line(KNOB, (KNOB[0] + 18 * math.cos(an), KNOB[1] + 18 * math.sin(an))), YEL, 6, 1.0, glow=0.8)
        k = smooth(seg(u, 0.05 * d, 0.35 * d))
        person(c, 1240, t, facing=1, lean=10 * k, hands=(None, (lerp(1270, KNOB[0] - 6, k), lerp(FL - 140, KNOB[1] + 4, k))), arm_len=60)
    elif i == 22:                                # step 4: drag them out to the air, then call 123
        wa = wt(22, "واتصل", 2.6)
        if u < wa:
            cam(c, 1.1, 620, 640, t=t); bathroom(c, t, heat_on=0.0, door=1.0, win=1.0)
            k = smooth(seg(u, 0.15 * wa, wa - 0.2)); vx = lerp(L_ + 300, L_ - 260, k)
            vh = (vx, FL - 30)
            figure(c, vh, PS, t, 1.0, facing=1, lean=-62, head_tilt=30, feet=((vx + 150, FL), (vx + 130, FL)), knee=(-1, -1), eyes=0.12, arm_len=52)
            arm_pits = (point(vh, PS, 1, -62, -10, -96), point(vh, PS, 1, -62, 6, -96))
            hx = vx - 150; walk = (0 < k < 1)
            person(c, hx, t, facing=1, lean=34, hands=arm_pits, feet=((hx + 18 * math.sin(t * 6), FL), (hx - 18 * math.sin(t * 6), FL)) if walk else (None, None))
        else:
            cam(c, 1.2, 700, 640, t=t); bathroom(c, t, heat_on=0.0, door=1.0, win=1.0)
            seated_floor(c, L_ - 330, t, droop=0.3)
            hx = L_ - 90; ear = point(hipx(hx), PS, -1, 0, *EAR)
            kk = seg(u, wa, wa + 0.4); hand = (lerp(hx - 20, ear[0] + 8, kk), lerp(FL - 130, ear[1] + 26, kk))
            person(c, hx, t, facing=-1, hands=(None, hand))
            ph_ = skia.Path(); ph_.addRoundRect(skia.Rect.MakeLTRB(hand[0] - 12, hand[1] - 36, hand[0] + 12, hand[1] + 16), 6, 6); fill(c, ph_, (16, 17, 22)); stroke(c, ph_, CYAN, 4, 1.0, glow=0.8)
            w2 = wt(22, "مية", wa + 0.8); k = seg(u, w2, w2 + 0.3); tx(c, ar_num(123), 1250, 400, 130, GREEN, k, k, maxw=500)
    elif i in (23, 24):                          # the heater lives outside the bathroom, with a flue to the outside
        cam(c, lerp(0.85, 0.88, seg(u, 0, d)), CX + 200, 600, t=t)
        c.drawPaint(skia.Paint(Color=BG)); bathroom(c, t, heat_on=0.6)
        c.drawRect(skia.Rect.MakeLTRB(HX0 - 30, HY0 - 30, HX1 + 30, HY1 + 30), skia.Paint(Color=BG))
        k = smooth(seg(u, 0.9, 1.7)) if i == 23 else 1.0
        sh = 420 * k
        c.save(); c.translate(sh, 0)
        if i == 24: heater(c, t, 1.0, 1.0, 0.0, flue=True)
        else: heater(c, t, 1.0, 1.0, 0.0)
        c.restore()
        stroke(c, line((R_, TOP), (R_, FL)), WHITE, 10, 1.0, glow=0.5)
        if i == 23: xmark(c, (HX0 + HX1) / 2, (HY0 + HY1) / 2, 120, seg(u, 0.2, 0.5) * (1 - k), 1.0, w=14)
        else: check(c, R_ + 250, TOP - 80, 50, seg(u, 0.6, 1.0))
    elif i == 25:                                # always an air opening
        cam(c, lerp(1.8, 1.9, seg(u, 0, d)), L_ + 150, FL - 60, t=t); bathroom(c, t, heat_on=0.6, vent=True)
        for j in range(4):
            ph = (t * 0.8 + j / 4) % 1.0; stroke(c, line((L_ - 160 + 260 * ph, FL - 140 + j * 30), (L_ - 90 + 260 * ph, FL - 140 + j * 30)), CYAN, 6, (1 - ph), glow=0.9)
        check(c, L_ + 330, FL - 170, 40, seg(u, 0.5, 0.9))
    elif i == 26:                                # a small CO alarm
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), 1150, TOP + 160, t=t); bathroom(c, t, heat_on=1.0, lack=0.8, alarm=seg(u, 0.6, 0.8))
        co_dots(c, t, 0.4, 0.8, y0=TOP + 60, y1=TOP + 400, x0=900, x1=1400)
    elif i == 27:                                # the most dangerous gas is the one you cannot feel
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        mol(c, CX, 600, "CO", 3.0 * (1 - 0.15 * seg(u, 0.5, d)), 1.0 - 0.7 * seg(u, 0.6, d), t)
    elif i == 28:                                # air, flue, out at the first dizziness
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        ws = [wt(28, "هوا", 0.2), wt(28, "مدخنة", 0.9), wt(28, "واطلع", 1.7)]
        for j, (xx, wa) in enumerate(zip((1500, 960, 420), ws)):
            k = seg(u, wa, wa + 0.3)
            if j == 0:
                for q in range(3): stroke(c, line((xx - 120, 520 + q * 60), (xx + 120, 520 + q * 60)), CYAN, 8, k, glow=1.0)
            elif j == 1:
                stroke(c, line((xx, 760), (xx, 500), (xx + 200, 500)), WHITE, 18, k, glow=0.6)
            else:
                character(c, xx, 760, 1.0, t, k, walk=t * 7); arrow(c, xx + 80, 560, xx - 220, 560, GREEN, 10, k, head=26)
            check(c, xx, 880, 40, seg(u, wa + 0.2, wa + 0.5))
    else:
        wa = wt(29, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 610, t=t); bathroom(c, t, heat_on=1.0, flue=False, win=1.0)
        else:
            v = u - wa; cam(c, lerp(1.15, 1.0, eout(seg(v, 0, 1.4))), CX, 600, t=t); c.drawPaint(skia.Paint(Color=BG))
            stroke(c, line((300, 860), (1620, 860)), DIM, 8, 1.0, glow=0.3)
            cooker(c, CX - 60, 820, 1.2, t)
    c.restore()

    # ================= words =================
    if i == 0: C("الحمام مقفول… والسخان شغال", -1.0, px=100)
    elif i == 1: C("وفجأة… دوخة", 0.0, color=YEL, px=112)
    elif i == 2: C("وصداع… ونفسك تنام", 0.0, color=YEL, px=108)
    elif i == 3: C("وده مش تعب عادي", 0.0, color=RED, px=112)
    elif i == 4: C("النار محتاجة أكسجين كتير", 0.0, color=CYAN, px=100)
    elif i == 5: C("والأوضة مقفولة… الأكسجين بيقل", 0.0, px=96)
    elif i == 6: C("فالنار بتولع ناقصة", 0.0, color=ORANGE, px=108)
    elif i == 7: C("بتطلع غاز اسمه أول أكسيد الكربون", 0.0, px=92)
    elif i == 8: C("ملوش لون… ملوش ريحة", 0.0, color=RED, px=106)
    elif i == 9: C("مش هتحس بيه خالص", 0.0, color=RED, px=108)
    elif i == 10: C("الدم بيلف الأكسجين على جسمك كله", 0.0, color=CYAN, px=94)
    elif i == 11: C("وفيه حاجة في الدم شغلتها تشيل الأكسجين", 0.0, px=86)
    elif i == 12: C("لما يجي أول أكسيد الكربون… بتمسك فيه هو", 0.0, color=RED, px=84)
    elif i == 13: C("بتحبه أكتر من الأكسجين بميتين مرة", 0.0, color=YEL, px=92)
    elif i == 14: C("بيقعد مكان الأكسجين… وما بيسيبوش", 0.0, color=RED, px=92)
    elif i == 15: C("والمخ والقلب بيبدأوا يتخنقوا", 0.0, color=RED, px=96)
    elif i == 16: C("والأخطر: إنه بيخليك عايز تنام", 0.0, color=RED, px=98)
    elif i == 17: C("فبدل ما تخرج… بتقعد", 0.0, color=YEL, px=106)
    elif i == 18: C("وده اللي بيخلي ناس كتير ما تصحاش", 0.0, color=RED, px=94)
    elif i == 19: tx(c, "١", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("دوخة وصداع والسخان شغال؟ اطلع على طول", 0.3, color=GREEN, px=84)
    elif i == 20: tx(c, "٢", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("افتح الشبابيك", 0.3, color=GREEN, px=110)
    elif i == 21: tx(c, "٣", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اقفل السخان", 0.3, color=GREEN, px=110)
    elif i == 22: tx(c, "٤", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("حد دايخ؟ طلعه للهوا… واتصل بالإسعاف", 0.3, color=GREEN, px=88)
    elif i == 23: C("سخان الغاز مكانه مش جوه الحمام", 0.0, color=YEL, px=96)
    elif i == 24: C("ولازم يبقى ليه مدخنة طالعة برّه", 0.0, color=GREEN, px=96)
    elif i == 25: C("وخلي في الحمام فتحة هوا دايما", 0.0, color=CYAN, px=96)
    elif i == 26: C("وفيه جهاز صغير بيصفر لما الغاز ده يظهر", 0.0, color=YEL, px=86)
    elif i == 27: C("أخطر غاز… هو اللي مش حاسس بيه", 0.0, color=RED, px=98)
    elif i == 28: C("هوا… مدخنة… واطلع أول ما تدوخ", 0.0, color=GREEN, px=98)
    else:
        wa = wt(29, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(29, "ليه", 2.2)
            C("المرة الجاية: حلة الضغط", wa, d - 0.2, px=92)
            C("ليه فتحها بدري ممكن يحرقك؟", wq, d + 9, color=YEL, px=98, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1010, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, F1, A1], clock=(0, 4), quiet=(T[16], T[19]),
                bright=[(T[19], T[27]), (T[27], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[3], T[8], T[13], T[18] + 0.8, T[27]), chimes=(T[19], T[20], T[21], T[22]),
                risers=((T[1], T[3]), (T[12], T[13]), (T[16], T[18])))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j09")
