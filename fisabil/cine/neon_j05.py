# -*- coding: utf-8 -*-
"""Physics of Danger, film 5: "gas smell in the house". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9006_*.wav + json exist.
    python fisabil/cine/neon_j05.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
import numpy as np
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, phone
from neon_j04 import fireball
from rig import figure, point, LEG, MOUTH, EAR, forearm, palm

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9006"; SCRIPT = os.path.join(HERE, "films", "J05_gas_leak.md")
SECTION = {3, 6, 11, 17, 20, 27}
GAS = (150, 235, 110)
FL = 880                       # floor line of the room
_GR = np.random.default_rng(4).random((60, 4))


def room(c, t, a=1.0, lit=0.0, door_open=0.0, win=0.0):
    c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
    if lit > 0: c.drawPaint(skia.Paint(Color=skia.Color(60, 56, 40, int(90 * lit))))
    stroke(c, line((-400, FL), (W + 400, FL)), DIM, 4, 0.7 * a, glow=0.3, core=False)
    stroke(c, line((-400, 120), (W + 400, 120)), DIM, 3, 0.4 * a, glow=0, core=False)
    dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(140, 300, 420, FL)); stroke(c, dr, WHITE, 6, a)
    if door_open > 0:
        c.save(); c.translate(140, 0); c.scale(1 - 0.85 * door_open, 1); d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(0, 300, 280, FL)); fill(c, d, (24, 25, 32), a); stroke(c, d, WHITE, 6, a); c.restore()
        c.drawRect(skia.Rect.MakeLTRB(140 + 280 * (1 - 0.85 * door_open), 300, 420, FL), skia.Paint(Color=col(GREEN, 0.10 * door_open * a)))
    wx0, wx1, wy0, wy1 = 1380, 1760, 300, 620
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(wx0, wy0, wx1, wy1)); fill(c, w, (14, 20, 34), a); stroke(c, w, WHITE, 6, a)
    for k in range(18):
        c.drawCircle(wx0 + 20 + (k * 53) % 340, wy0 + 20 + (k * 37) % 280, 2 + (k % 3), skia.Paint(AntiAlias=True, Color=col(WHITE, 0.5 * a)))
    hw = (wx1 - wx0) / 2 * (1 - 0.9 * win)
    for sg, x0 in ((1, wx0), (-1, wx1)):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(min(x0, x0 + sg * hw), wy0, max(x0, x0 + sg * hw), wy1)); fill(c, p, CYAN, 0.08 * a); stroke(c, p, CYAN, 4, 0.8 * a, glow=0.6)
    stove = skia.Path(); stove.addRect(skia.Rect.MakeLTRB(760, FL - 260, 1160, FL)); stroke(c, stove, WHITE, 6, a)
    for xx in (850, 1070): stroke(c, circle(xx, FL - 290, 50), DIM, 5, a)
    for xx in (820, 900, 980, 1060): stroke(c, circle(xx, FL - 220, 14), WHITE, 4, a)
    sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(470, 520, 540, 620), 10, 10); stroke(c, sw, WHITE, 5, a)

def haze(c, t, k, a=1.0):
    """Gas filling the room (k 0..1): soft green clouds drifting low, with smell squiggles."""
    if k <= 0: return
    for j in range(26):
        q = _GR[j]; x = -100 + 2100 * q[0] + 40 * math.sin(t * 0.6 + j); y = lerp(FL - 40, 200, q[1] * k)
        r = 140 + 160 * q[2]
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(GAS, 0.06 * k * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
    for j in range(12):
        q = _GR[j + 30]; ph = (t * 0.25 + q[0]) % 1.0; x = 200 + 1500 * q[1]; y = FL - 60 - 600 * ph * k
        p = skia.Path(); p.moveTo(x, y)
        for m in range(1, 6): p.lineTo(x + m * 18, y - 10 * math.sin(m * 1.8 + t * 3))
        stroke(c, p, GAS, 4, 0.6 * k * a * math.sin(ph * math.pi), glow=0.8, core=False)

def switch_close(c, cx, cy, t, press=0.0, spark=0.0, a=1.0):
    """Cut-away of a light switch: two contacts that close; a spark jumps across the last gap."""
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(cx - 300, cy - 360, cx + 300, cy + 360), 40, 40); fill(c, b, (20, 21, 27), a); stroke(c, b, WHITE, 8, a)
    gap = lerp(160, 0, press)
    stroke(c, line((cx - 200, cy + 200), (cx - 200, cy), (cx - gap / 2 - 10, cy)), CYAN, 12, a, glow=0.9)
    stroke(c, line((cx + 200, cy + 200), (cx + 200, cy - 120), (cx + gap / 2 + 10, cy)), CYAN, 12, a, glow=0.9)
    for sg in (-1, 1): c.drawCircle(cx + sg * (gap / 2 + 10), cy, 22, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    if spark > 0 and gap > 2:
        p = skia.Path(); p.moveTo(cx - gap / 2 - 10, cy)
        for m in range(1, 6): p.lineTo(cx - gap / 2 - 10 + (gap + 20) * m / 6, cy + 26 * (_GR[m + int(t * 30) % 20][0] - 0.5))
        p.lineTo(cx + gap / 2 + 10, cy)
        glow_blob(c, cx, cy, 160, YEL, 0.7 * spark * a); stroke(c, p, WHITE, 6, spark * a, glow=1.6)
    stroke(c, line((cx, cy - 360), (cx, cy - 250 + 80 * press)), WHITE, 18, a, glow=0.4)

def meter(c, x0, x1, y, t, val=None, a=1.0, band=1.0):
    """Gas in air, 0% to 20%: burns only between 5% and 15%."""
    sx = lambda v: lerp(x0, x1, v / 20.0)
    stroke(c, line((x0, y), (x1, y)), DIM, 26, 0.5 * a, glow=0.2, core=False)
    if band > 0:
        stroke(c, line((sx(5), y), (sx(15), y)), ORANGE, 26, band * a, glow=1.2, core=False)
        for v in (5, 15): tx(c, ar_num(v) + "٪", sx(v), y + 80, 70, ORANGE, band * a, 1, maxw=200)
    for v in (0, 20): tx(c, ar_num(v) + "٪", sx(v), y + 80, 60, DIM, a, 1, maxw=200)
    if val is not None:
        cc = ORANGE if 5 <= val <= 15 else GAS
        p = skia.Path(); p.moveTo(sx(val), y - 30); p.lineTo(sx(val) - 26, y - 80); p.lineTo(sx(val) + 26, y - 80); p.close(); fill(c, p, cc, a); stroke(c, p, cc, 4, a, glow=1.0)

def valve(c, x, y, k, t, a=1.0):
    stroke(c, line((x - 300, y), (x + 300, y)), YEL, 18, a, glow=0.6)
    c.save(); c.translate(x, y); c.rotate(90 * k)
    stroke(c, line((-110, 0), (110, 0)), RED, 24, a, glow=1.0); c.restore()
    c.drawCircle(x, y, 26, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


PS = 1.6                                         # a person in the room (door ~2.1 m)
SWITCH = (505, 570)                              # the light switch beside the door
def feetw(x, t, k, y=FL, s=PS):
    if k <= 0: return (None, None)
    ph = t * 7.0
    return ((x + 22 * s * math.sin(ph) * k, y - 10 * s * max(0, math.cos(ph)) * k),
            (x - 22 * s * math.sin(ph) * k, y - 10 * s * max(0, -math.cos(ph)) * k))

def man(c, x, t, a=1.0, y=FL, s=PS, walk=0.0, **kw):
    kw.setdefault("arm_len", 52)
    feet = kw.pop("feet", (None, None))
    if walk > 0: feet = feetw(x, t, walk, y, s)
    figure(c, (x, y - LEG * s), s, t, a, feet=feet, **kw)

def rest(x, f=1, y=FL, s=PS): return point((x, y - LEG * s), s, f, 0, 24, -8)
def nose(x, f=1, y=FL, s=PS): return point((x, y - LEG * s), s, f, 0, 40, -158)
def mix(p, q, k): return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))

def bell_icon(c, x, y, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 60, y - 90, x + 60, y + 90), 16, 16); stroke(c, b, WHITE, 6, a)
    stroke(c, circle(x, y + 10, 30), YEL, 6, a, glow=0.8)

def lighter_icon(c, x, y, t, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 40, y - 40, x + 40, y + 100), 12, 12); stroke(c, b, WHITE, 6, a)
    fl = skia.Path(); fl.moveTo(x, y - 140 - 8 * math.sin(t * 13)); fl.quadTo(x + 34, y - 80, x, y - 50); fl.quadTo(x - 34, y - 80, x, y - 140 - 8 * math.sin(t * 13))
    fill(c, fl, ORANGE, 0.8 * a); stroke(c, fl, YEL, 4, a, glow=1.0)

def phone_icon(c, x, y, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 55, y - 100, x + 55, y + 100), 16, 16); fill(c, b, (16, 17, 22), a); stroke(c, b, CYAN, 6, a, glow=0.8)
    c.drawCircle(x, y + 76, 8, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=92, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    def out(a=1.0): return a * (1 - seg(u, d - 0.25, d - 0.05))
    c.save()
    if i == 0:                                   # walks in through the door and smells the gas
        k = smooth(seg(u, 0, 0.6 * d)); x = lerp(260, 700, k); sn = smooth(seg(u, 0.62 * d, 0.8 * d))
        cam(c, lerp(1.5, 1.35, smooth(seg(u, 0, d))), lerp(380, 640, k), 600, t=t)
        room(c, t, door_open=1.0); haze(c, t, 0.9)
        man(c, x, t, walk=1.0 * (k < 1), facing=1, head_tilt=-10 * sn, fear=0.35 * sn, hands=(None, mix(rest(x), nose(x), sn)))
    elif i == 1:                                 # stands in the dark, looks around
        cam(c, lerp(1.35, 1.42, seg(u, 0, d)), 640, 600, t=t); room(c, t, door_open=1.0); haze(c, t, 1.0)
        man(c, 700, t, facing=1, gaze=math.sin(t * 1.6), fear=0.45, hands=(None, nose(700)))
        c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, 110)))
    elif i == 2:                                 # the hand goes to the switch... then the blast
        wa = wt(2, "ممكن", 2.0)
        if u < wa:
            k = smooth(seg(u, 0.25 * wa, 0.95 * wa))
            cam(c, lerp(1.6, 1.75, seg(u, 0, wa)), 600, 540, t=t); room(c, t, door_open=1.0); haze(c, t, 1.0)
            man(c, 640, t, facing=-1, gaze=-1, fear=0.3, hands=(None, mix(rest(640, -1), (SWITCH[0] + 14, SWITCH[1] + 6), k)))
        else:
            v = u - wa; cam(c, 1.0, CX, 560, shake=22 * max(0, 1 - v / 0.6), t=t); room(c, t, 0.5); fireball(c, 900, FL - 100, seg(v, 0.0, 1.4), t)
            if v < 0.12: c.drawPaint(skia.Paint(Color=skia.Color(255, 230, 160, 210)))
    elif i in (3, 4, 5):
        room_ = lambda: (room(c, t, door_open=1.0), haze(c, t, 1.0))
        if i == 3:                               # the hand rises to the switch on its own
            k = smooth(seg(u, 0.1 * d, 0.85 * d))
            cam(c, lerp(1.6, 1.75, seg(u, 0, d)), 600, 540, t=t); room_()
            man(c, 640, t, facing=-1, gaze=1.0 - 2 * k, hands=(None, mix(rest(640, -1), (SWITCH[0] + 14, SWITCH[1] + 6), k)))
        elif i == 4:                             # ...to see where the gas comes from: he looks round the room
            cam(c, lerp(1.3, 1.36, seg(u, 0, d)), 760, 600, t=t); room_()
            for x0 in (850, 1070): glow_blob(c, x0, FL - 290, 130, GAS, 0.3 + 0.1 * math.sin(t * 3))
            man(c, 640, t, facing=-1, gaze=0.9 * math.sin(t * 1.8), fear=0.3, hands=(None, (SWITCH[0] + 14, SWITCH[1] + 6)))
            text(c, "؟", 560, 400, 90, YEL, 0.5 + 0.5 * seg(u, 0.3, 0.6), maxw=100)
        else:                                    # exactly what you must not do: the hand freezes and pulls back
            k = smooth(seg(u, 0.45 * d, 0.8 * d))
            cam(c, lerp(1.7, 1.76, seg(u, 0, d)), 600, 540, t=t); room_()
            man(c, 640, t, facing=-1, gaze=-1, fear=0.6, hands=(None, mix((SWITCH[0] + 14, SWITCH[1] + 6), rest(640, -1), k)))
            xmark(c, SWITCH[0] - 10, SWITCH[1], 55, seg(u, 0.15, 0.4), 1.0, w=13)
    elif 6 <= i <= 10:
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        press = 0.0 if i == 6 else (seg(u, 0.3, d - 0.2) * 0.6 if i == 7 else (0.75 if i in (8, 9) else 0.75))
        switch_close(c, CX, 560, t, press=press, spark=(1.0 if i in (8, 9) else (1.0 if i == 10 else 0.0)) * (0.6 + 0.4 * math.sin(t * 40)))
        if i == 10: haze(c, t, 0.7); glow_blob(c, CX, 560, 420 * seg(u, 0.5, d), ORANGE, 0.4 * seg(u, 0.5, d))
    elif i == 16:                                # in the room the mix is different from place to place: where are you?
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); room(c, t, door_open=1.0); haze(c, t, 1.0)
        for j, (xx, yy, v) in enumerate(((330, 260, 3), (960, 380, 10), (1500, 760, 18), (620, 760, 8))):
            k = seg(u, 0.1 + 0.15 * j, 0.3 + 0.15 * j); cc = ORANGE if 5 <= v <= 15 else GAS
            glow_blob(c, xx, yy, 110, cc, 0.3 * k); tx(c, ar_num(v) + "٪", xx, yy, 100, cc, k, k, maxw=260)
        man(c, 1180, t, facing=-1, gaze=math.sin(t * 2.2), fear=0.6)
        text(c, "؟", 1180, 330, 110, YEL, seg(u, 0.6, 0.8), maxw=120)
    elif 11 <= i <= 15:
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        if i in (11, 12):
            ch = skia.Path(); ch.addRoundRect(skia.Rect.MakeLTRB(560, 260, 1360, 760), 30, 30); stroke(c, ch, WHITE, 6, 1.0)
            for j in range(40):
                q = _GR[j]; x = 600 + 720 * q[0] + 20 * math.sin(t * 2 + j); y = 300 + 420 * q[1] + 20 * math.cos(t * 1.7 + j)
                isgas = j < (8 if i == 11 else 8 + int(10 * seg(u, 0.2, d)))
                mix_ = (i == 12) * seg(u, 0.2, d)
                if isgas and i == 11: x = 640 + 160 * q[0]; y = 320 + 160 * q[1]
                c.drawCircle(x, y, 14, skia.Paint(AntiAlias=True, Color=col(GAS if isgas else CYAN, 0.9)))
            if i == 11: xmark(c, 720, 400, 110, seg(u, 0.6, 0.9), 1.0, w=14)
        else:
            v = {13: 3, 14: 18, 15: 10, 16: 10}[i]
            if i == 15: v = lerp(3, 10, seg(u, 0, 0.8))
            meter(c, 300, 1620, 560, t, val=v, band=seg(u, 0.0, 0.4) if i == 13 else 1.0)
            if i == 13: xmark(c, lerp(300, 1620, 3 / 20), 380, 60, seg(u, 0.6, 0.9), 1.0, w=12)
            if i == 14: xmark(c, lerp(300, 1620, 18 / 20), 380, 60, seg(u, 0.6, 0.9), 1.0, w=12)
            if i == 15: fireball(c, CX, 1000, seg(u, 0.9, d + 0.6), t, 0.7)
            if i == 16: pass
    elif i in (17, 18, 19):
        cam(c, lerp(1.0, 1.06, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        stroke(c, line((-100, 560), (W + 100, 560)), YEL, 40, 0.9, glow=0.5, core=False)
        add = seg(u, 0.4, 1.0) if i == 18 else (1.0 if i == 19 else 0.0)
        for j in range(8):
            ph = (t * 0.3 + j / 8) % 1.0; x = -100 + 2100 * ph
            c.drawCircle(x, 560, 10, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9)))
            if add > 0: c.drawCircle(x + 30, 560, 10 * add, skia.Paint(AntiAlias=True, Color=col(GAS, 1.0)))
        sm = 0.0 if i == 17 else (smooth(seg(u, 0.5 * d, 0.8 * d)) if i == 18 else 1.0)
        man(c, 1500, t, y=1040, s=1.3, facing=-1, head_tilt=-10, fear=0.6 * sm, hands=(None, nose(1500, -1, 1040, 1.3)))
        if i == 17:
            tx(c, "ملوش ريحة", 700, 820, 90, DIM, seg(u, 0.4, 0.7), 1, maxw=800); text(c, "؟", 1500, 560, 90, YEL, seg(u, 0.5, 0.7), maxw=100)
        if sm > 0:
            for j in range(5):
                ph = (t * 0.6 + j / 5) % 1.0; x0 = lerp(1200, 1450, ph); y0 = lerp(600, 760, ph) - 20 * j
                p = skia.Path(); p.moveTo(x0, y0)
                for m in range(1, 5): p.lineTo(x0 + m * 16, y0 - 10 * math.sin(m * 1.8 + t * 3))
                stroke(c, p, GAS, 5, sm * math.sin(ph * math.pi), glow=1.0, core=False)
        if add > 0:
            for j in range(4):
                ph = (t * 0.5 + j / 4) % 1.0
                p = skia.Path(); p.moveTo(700 + 160 * j, 520 - 300 * ph)
                for m in range(1, 6): p.lineTo(700 + 160 * j + m * 18, 520 - 300 * ph - 10 * math.sin(m * 1.8 + t * 3))
                stroke(c, p, GAS, 5, add * math.sin(ph * math.pi), glow=1.0, core=False)
        if i == 19:
            glow_blob(c, 700, 820, 260, RED, 0.25 + 0.15 * math.sin(t * 8)); tx(c, "إنذار", 700, 840, 130, RED, seg(u, 0.2, 0.4), seg(u, 0.2, 0.5), maxw=600)
    elif i == 20:                                # the hand comes up to the switch... and stops
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); b = smooth(seg(u, 0.55 * d, 0.85 * d))
        cam(c, lerp(1.7, 1.76, seg(u, 0, d)), 600, 540, t=t); room(c, t, door_open=1.0); haze(c, t, 1.0)
        tgt = mix(rest(640, -1), (SWITCH[0] + 40, SWITCH[1] + 10), k)
        man(c, 640, t, facing=-1, gaze=-1, fear=0.3, hands=(None, mix(tgt, rest(640, -1), b)))
        xmark(c, SWITCH[0] - 10, SWITCH[1], 55, seg(u, 0.45, 0.65), 1.0, w=13)
    elif i == 21:                                # no doorbell, no lighter, no phone inside
        cam(c, lerp(1.0, 1.04, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14))); haze(c, t, 0.6)
        ws = [wt(21, "جرس", 0.3), wt(21, "ولاعة", 1.0), wt(21, "تليفون", 1.7)]
        for j, xx in enumerate((1440, 960, 480)):
            k = back(seg(u, ws[j], ws[j] + 0.3))
            if k <= 0: continue
            c.save(); c.translate(xx, 560); c.scale(k, k); c.translate(-xx, -560)
            (bell_icon(c, xx, 560) if j == 0 else (lighter_icon(c, xx, 580, t) if j == 1 else phone_icon(c, xx, 560)))
            c.restore()
            xmark(c, xx, 560, 120, seg(u, ws[j] + 0.25, ws[j] + 0.5), 1.0, w=16)
            tx(c, ("جرس الباب", "ولاعة", "تليفون")[j], xx, 820, 70, WHITE, clamp(k), 1, maxw=400)
    elif i == 22:                                # a hand turns the gas valve a quarter turn: closed
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        k = smooth(seg(u, 0.3 * d, 0.7 * d)); vx, vy = CX - 100, 520
        valve(c, vx, vy, k, t)
        tip = (vx + 110 * math.cos(math.radians(90 * k)), vy + 110 * math.sin(math.radians(90 * k)))
        forearm(c, (vx + 520, 1180), tip, 2.2); palm(c, tip[0], tip[1], 2.2, ang=-50 + 70 * k)
        for j in range(5):
            ph = (t * 1.4 + j / 5) % 1.0
            c.drawCircle(vx - 320 - 500 * ph, vy, 10, skia.Paint(AntiAlias=True, Color=col(GAS, (1 - k) * math.sin(ph * math.pi))))
        if k > 0.95: check(c, vx - 420, 360, 60, seg(u, 0.75 * d, 0.9 * d))
    elif i in (23, 24):
        k = smooth(seg(u, 0.2, 1.0)) if i == 23 else 1.0
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); room(c, t, door_open=1.0, win=k)
        haze(c, t, 1.0 - 0.7 * (seg(u, 0.2, d) if i == 24 else 0.0))
        hw_ = (380 / 2) * (1 - 0.9 * k)
        if i == 23: man(c, 1450, t, facing=1, arm_len=60, hands=((1380 + hw_ - 6, 470), (1760 - hw_ + 6, 470)))
        else: man(c, 1300, t, facing=1, gaze=-0.6, hands=(None, None))
        if i == 24:
            for j in range(6):
                ph = (t * 0.8 + j / 6) % 1.0
                arrow(c, 1500 + 300 * ph, 360 + 40 * j, 1580 + 300 * ph, 360 + 40 * j, GAS, 6, math.sin(ph * math.pi))
            meter(c, 300, 1100, 200, t, val=lerp(10, 2, seg(u, 0.2, d)), band=1.0, a=0.9)
    elif i == 25:
        k = smooth(seg(u, 0.1, d - 0.2)); cam(c, lerp(1.1, 1.0, k), CX - 200, 560, t=t); room(c, t, door_open=1.0, win=1.0); haze(c, t, 0.3)
        for j, (sz, x0) in enumerate(((PS, 900), (PS * 0.9, 1080), (PS * 0.6, 1230))):
            x = lerp(x0, 140 + 150 * j - 520, k)
            man(c, x, t, a=clamp((x - 160) / 120), s=sz, walk=1.0, facing=-1, gaze=-1, fear=0.2)
    elif i == 26:
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 560, t=t); sky(c, t)
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(980, 200, 1700, 980)); stroke(c, b, WHITE, 6, 1.0)
        for r in range(3):
            for q in range(3): stroke(c, skia.Path().addRect(skia.Rect.MakeLTRB(1040 + q * 220, 260 + r * 220, 1180 + q * 220, 380 + r * 220)), CYAN, 4, 0.5)
        stroke(c, line((-100, 980), (W + 100, 980)), DIM, 4, 0.7, glow=0.3, core=False)
        k = smooth(seg(u, 0.1 * d, 0.35 * d)); ear = point((560, 980 - LEG * PS), PS, 1, 0, *EAR)
        hd = mix(rest(560, 1, 980), (ear[0] - 4, ear[1] + 26), k)
        man(c, 560, t, y=980, facing=1, gaze=1, hands=(None, hd))
        ph_ = skia.Path(); ph_.addRoundRect(skia.Rect.MakeLTRB(hd[0] - 12, hd[1] - 36, hd[0] + 12, hd[1] + 16), 6, 6); fill(c, ph_, (16, 17, 22)); stroke(c, ph_, CYAN, 3, 1.0, glow=0.8)
        bub = skia.Path(); bub.addRoundRect(skia.Rect.MakeLTRB(640, 300, 900, 440), 30, 30); stroke(c, bub, YEL, 5, seg(u, 0.35, 0.5), glow=0.6)
        tx(c, "١٢٩", 770, 370, 90, YEL, seg(u, 0.35, 0.5), 1, maxw=220)
    elif i in (27, 28):
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        if i == 27:
            haze(c, t, 0.8); check(c, CX, 560, 90, 0.0); tx(c, "الغاز", CX, 560, 200, GAS, 1.0, 1, maxw=800)
            xmark(c, CX, 560, 200, seg(u, 0.6, 1.0), 1.0, w=20)
        else:
            switch_close(c, CX, 600, t, press=0.75, spark=0.6 + 0.4 * math.sin(t * 40)); haze(c, t, 0.6)
            glow_blob(c, CX, 600, 700 * seg(u, 0.55 * d, d), ORANGE, 0.5 * seg(u, 0.55 * d, d))
    elif i == 29:
        ws = [wt(29, "تلمسش", 0.4), wt(29, "افتح", 1.0), wt(29, "اطلع", 1.6)]
        cam(c, 1.0, CX, 540, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        for j, (xx, lab) in enumerate(((1480, "ما تلمسش"), (960, "افتح"), (440, "اطلع"))):
            k = back(seg(u, ws[j], ws[j] + 0.3))
            if k <= 0: continue
            stroke(c, circle(xx, 500, 200 * k), GREEN, 6, 0.8, glow=0.8)
            if j == 0:
                sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(xx - 50 * k, 430, xx + 50 * k, 570), 10, 10); stroke(c, sw, WHITE, 7, 1.0); xmark(c, xx, 500, 80 * k, 1.0, 1.0, w=12)
            elif j == 1:
                for sg in (-1, 1): stroke(c, skia.Path().addRect(skia.Rect.MakeLTRB(xx + min(0, sg * 110) * k, 420, xx + max(0, sg * 110) * k, 580)), CYAN, 6, 1.0)
            else:
                man(c, xx + 10, t, y=640, s=0.75, walk=1.0, facing=-1, gaze=-1); arrow(c, xx + 150, 610, xx - 90, 610, GREEN, 8, 1.0)
            text(c, ar_num(j + 1), xx + 170, 320, 96, YEL, clamp(k), maxw=200); tx(c, lab, xx, 820, 100, WHITE, clamp(k), 1, maxw=440)
    else:
        wa = wt(30, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); sky(c, t); N.bolt(c, CX + 840, 180, CX + 800, 840, eout(seg(u, 0.05, 0.3)), 1.0, seed=5)
        else:
            v = u - wa; cam(c, lerp(1.3, 1.1, eout(seg(v, 0, 1.4))), CX, 560, shake=6 * (v < 0.6), t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
            sh = skia.Path(); sh.addRect(skia.Rect.MakeLTRB(760, 120, 1160, 1000)); stroke(c, sh, DIM, 5, 0.7)
            for j in range(4): stroke(c, line((760, 200 + j * 220), (1160, 200 + j * 220)), DIM, 3, 0.4)
            car_ = skia.Path(); y0 = lerp(200, 640, ein(seg(v, 0.3, 1.6))); car_.addRect(skia.Rect.MakeLTRB(800, y0, 1120, y0 + 260)); fill(c, car_, (22, 23, 30), 1.0); stroke(c, car_, WHITE, 7, 1.0)
            man(c, 960, t, y=y0 + 250, s=0.62, facing=0, fear=1.0, hands=((900, y0 + 40), (1020, y0 + 40)))
            for sg in (-1, 1): stroke(c, line((960 + sg * 60, 120), (960 + sg * 60, y0)), WHITE, 3, 0.6 * (1 - seg(v, 0.2, 0.3)))
    c.restore()

    # ================= words =================
    if i == 0: C("دخلت البيت… وريحة الغاز مالية المكان", -1.0, px=84)
    elif i == 1: C("والدنيا ضلمة", 0.0, color=DIM, px=104)
    elif i == 2:
        wa = wt(2, "ممكن", 2.0); C("أول حاجة إيدك هتعملها…", 0.0, wa - 0.15)
        if u >= wa: k = seg(u, wa, wa + 0.25); big(c, "ممكن تفجر البيت", 300, 160, RED, out(k), k)
    elif i == 3: C("إيدك هتروح على مفتاح النور", 0.0)
    elif i == 4: C("عشان تشوف الغاز جاي منين", 0.0, color=GAS)
    elif i == 5: C("وده بالظبط اللي ما ينفعش تعمله", 0.0, color=RED, px=88)
    elif i == 6: C("جوه مفتاح النور… حتتين معدن", 0.0, color=CYAN)
    elif i == 7: C("لما تدوس… بيقربوا من بعض", 0.0)
    elif i == 8: C("الكهربا بتنط بينهم في الهوا", 0.0, color=YEL)
    elif i == 9: C("شرارة… أقل من ثانية", 0.0, color=YEL, px=100)
    elif i == 10: C("كفاية تولع الغاز", 0.0, color=RED, px=104)
    elif i == 11: C("الغاز لوحده مش بيولع", 0.0, color=GAS, px=100)
    elif i == 12: C("لازم يتخلط بالهوا", 0.0, color=CYAN, px=104)
    elif i == 13: C("أقل من ٥٪… مش هيولع", 0.0, color=GAS, px=100)
    elif i == 14: C("أكتر من ١٥٪… برضه مش هيولع", 0.0, color=GAS, px=96)
    elif i == 15: C("ما بين الاتنين… أي شرارة", 0.0, color=ORANGE, px=100)
    elif i == 16: C("وانت مش عارف انت فين بالظبط", 0.0, color=YEL, px=96)
    elif i == 17: C("الغاز الطبيعي ملوش ريحة", 0.0, px=100)
    elif i == 18: C("الريحة بيحطوها مخصوص", 0.0, color=GAS, px=100)
    elif i == 19: C("الريحة دي إنذار… اسمع كلامه", 0.0, color=YEL, px=96)
    elif i == 20: tx(c, "١", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("ما تلمسش أي مفتاح", 0.3, color=RED, px=104)
    elif i == 21: C("ولا جرس… ولا ولاعة… ولا تليفون", 0.0, color=RED, px=92)
    elif i == 22: tx(c, "٢", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اقفل محبس الغاز", 0.3, color=GREEN, px=104)
    elif i == 23: tx(c, "٣", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("افتح الشبابيك والأبواب", 0.3, color=CYAN, px=100)
    elif i == 24: C("الهوا بيخفف الغاز", 0.0, color=CYAN, px=104, y=980)
    elif i == 25: tx(c, "٤", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("طلع كل اللي في البيت", 0.3, color=GREEN, px=100)
    elif i == 26: C("اتصل من برّه: ١٢٩", 0.0, color=YEL, px=104)
    elif i == 27: C("الغاز مش هو اللي بيفجر البيت", 0.0, px=96)
    elif i == 28: C("الشرارة هي اللي بتفجره", 0.0, color=YEL, px=104)
    elif i == 29: pass
    else:
        wa = wt(30, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); K.endcard(c, u, len(K.T) - 1, 470, 1 - seg(u, wa - 0.2, wa - 0.02))
        else:
            wq = wt(30, "ينفع", 3.0)
            C("المرة الجاية: الأسانسير وقع بيك", wa, d - 0.2, px=84)
            C("ينفع تنط في آخر لحظة؟", wq, d + 9, color=YEL, px=96, y=215)
            tx(c, "فيلم جديد كل أسبوع", CX, 1045, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, D2 / 2, E2 / 2, C2, A1], clock=(0, 1), quiet=(T[1], T[2]),
                bright=[(T[20], T[27]), (T[29], K.END)], open_hit=None,
                hits=(T[2] + wt(2, "ممكن", 2.0), T[5], T[10] + 0.6, T[15] + 0.9, T[19] + 0.2), chimes=(T[20], T[22], T[23], T[25]),
                risers=((T[1], T[2] + wt(2, "ممكن", 2.0)), (T[7], T[8]), (T[14], T[15] + 0.9)))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j05")
