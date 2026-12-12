# -*- coding: utf-8 -*-
"""Physics of Danger, film 11: "someone is choking in front of you". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9012_*.wav + json exist.
    python fisabil/cine/neon_j11.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
Physics/first aid (Red Cross / AHA, adult): if they can cough, let them cough. If they cannot breathe, speak or cough:
call 123, 5 back blows between the shoulder blades, then 5 abdominal thrusts (fist above the navel, below the ribs,
inward and upward), repeat. The lungs never empty; a thrust drives the diaphragm up and squeezes that residual air,
a burst that pushes the food out like a cork. Alone: thrust against the back of a chair. Under one year: no
abdominal thrusts, face-down on the forearm and gentle back blows.
"""
import math, os, sys
import skia

import neon as N
import neon_j01 as K
from neon import (stroke, fill, circle, line, glow_blob, text, character, clamp, seg, smooth, eout, ein, back, lerp,
                  col, ar_num, xmark, check, WHITE, YEL, CYAN, RED, GREEN, ORANGE, DIM)
from neon_film import W, H, G, CX, cam, cap, big, sky
from neon_j01 import arrow, ring, tx, wt, phone
from neon_j08 import kid

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9012"; SCRIPT = os.path.join(HERE, "films", "J11_choking.md")
SECTION = {4, 10, 17, 24, 26, 29}
BG = skia.Color(10, 10, 14)
FLR = 960
FOOD = ORANGE


def table(c, t, a=1.0):
    c.drawPaint(skia.Paint(Color=BG))
    stroke(c, line((-100, FLR), (W + 100, FLR)), DIM, 6, a, glow=0.2)
    stroke(c, line((620, 740), (1300, 740)), WHITE, 9, a, glow=0.3)
    for lx in (680, 1240): stroke(c, line((lx, 740), (lx, FLR)), WHITE, 7, a)
    for px in (820, 1100):
        pl = skia.Path(); pl.addOval(skia.Rect.MakeLTRB(px - 70, 718, px + 70, 742)); stroke(c, pl, DIM, 5, a, glow=0.2)


def choker(c, x, y, s, t, k=1.0, a=1.0, lean=0.0):
    """The person choking: hand at the throat, trembling, a red glow on the face."""
    c.save(); c.rotate(lean, x, y)
    glow_blob(c, x, y - 200 * s, 70 * s, RED, 0.5 * k * a)
    character(c, x, y, s, t, a, look=0.0, fear=k, arm=(x + 6 * s, y - 165 * s) if k > 0 else None)
    c.restore()


def airway(c, x, y, s, t, a=1.0, block=0.0, push=0.0, out=0.0, flow=0.0, cough=0.0):
    """Cross-section: mouth, windpipe, two lungs, the diaphragm under them, a bite of food in the windpipe.
    push 0..1 lifts the diaphragm; out 0..1 shoots the food up and out of the mouth."""
    S = lambda px, py: (x + px * s, y + py * s)
    hd = skia.Path(); hd.addCircle(*S(0, -420), 120 * s); stroke(c, hd, DIM, 5, a, glow=0.2)
    tr = line(S(-20, -330), S(-20, -60)); tr2 = line(S(20, -330), S(20, -60))
    stroke(c, tr, WHITE, 6, a, glow=0.4); stroke(c, tr2, WHITE, 6, a, glow=0.4)
    sq = 1 - 0.28 * push
    for sg in (-1, 1):
        lg = skia.Path(); cx_, cy_ = S(sg * 150, 90 - 40 * push)
        lg.addOval(skia.Rect.MakeLTRB(cx_ - 120 * s, cy_ - 170 * s * sq, cx_ + 120 * s, cy_ + 170 * s * sq))
        fill(c, lg, (30, 50, 70), 0.6 * a); stroke(c, lg, CYAN, 6, a, glow=0.7)
        stroke(c, line(S(0, -60), S(sg * 120, 20)), WHITE, 5, a, glow=0.3)
        for j in range(10):                                  # residual air in the lungs
            ph = (t * 0.3 + j * 0.1) % 1.0
            px = cx_ + (((j * 0.618) % 1.0) - 0.5) * 160 * s; py = cy_ + ((((j * 0.382) % 1.0) - 0.5) * 220 * s * sq)
            c.drawCircle(px, py, 7 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.7 * a)))
    dy = 290 - 120 * push
    p0 = S(-330, 300); p1 = S(0, dy - 60); p2 = S(330, 300); dp = skia.Path(); dp.moveTo(*p0); dp.quadTo(p1[0], p1[1], p2[0], p2[1])
    stroke(c, dp, ORANGE, 10, a, glow=0.9)
    if push > 0:
        for sg in (-1, 1): arrow(c, *S(sg * 200, 400), *S(sg * 200, 300), YEL, 8, a * push, head=20)
    # air flowing in the windpipe
    if flow > 0 or cough > 0:
        sp = 1.0 + 3 * max(cough, out)
        for j in range(6):
            ph = (t * sp + j / 6) % 1.0; yy = lerp(-60, -330, ph)
            c.drawCircle(*S(0, yy), 8 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, a * max(flow, cough, out) * (1 - 0.6 * ph))))
    fy = lerp(-230, -560, eout(out)); fx = lerp(0, 160, eout(out))
    if block > 0 or out > 0:
        fp = S(fx, fy); c.drawCircle(fp[0], fp[1], 26 * s, skia.Paint(AntiAlias=True, Color=col(FOOD, a)))
        glow_blob(c, fp[0], fp[1], 50 * s, FOOD, 0.5 * a)
        if block > 0.5 and out == 0: xmark(c, *S(0, -150), 34 * s, 1.0, a, w=6)


def bottle(c, x, y, s, t, k, a=1.0):
    """Champagne-style bottle: pressure builds, the cork flies (k 0..1)."""
    b = skia.Path(); b.moveTo(x - 80 * s, y); b.lineTo(x - 80 * s, y - 260 * s); b.quadTo(x - 80 * s, y - 330 * s, x - 30 * s, y - 380 * s)
    b.lineTo(x - 30 * s, y - 470 * s); b.lineTo(x + 30 * s, y - 470 * s); b.lineTo(x + 30 * s, y - 380 * s)
    b.quadTo(x + 80 * s, y - 330 * s, x + 80 * s, y - 260 * s); b.lineTo(x + 80 * s, y); b.close()
    stroke(c, b, WHITE, 7, a)
    cy = y - 490 * s - 400 * eout(k) * s
    ck = skia.Path(); ck.addRoundRect(skia.Rect.MakeLTRB(x - 26 * s, cy - 40 * s, x + 26 * s, cy + 30 * s), 10 * s, 10 * s)
    fill(c, ck, FOOD, a); glow_blob(c, x, cy, 60 * s, FOOD, 0.4 * a)
    if k > 0:
        for j in range(6):
            an = math.radians(-90 + (j - 2.5) * 12); r = 60 + 300 * k
            stroke(c, line((x + 40 * math.cos(an) * s, y - 470 * s + 40 * math.sin(an) * s), (x + r * math.cos(an) * s, y - 470 * s + r * math.sin(an) * s)), CYAN, 5, a * (1 - k * 0.6), glow=0.8)


def rescue(c, x, y, s, t, mode="back", k=0.0, a=1.0):
    """Side view: the person leans forward (faces right), the helper stands behind.
    mode back: palm strikes between the shoulder blades; mode belly: fist above the navel, pulls in and up."""
    lean = 22 if mode == "back" else 8
    character(c, x - 150 * s, y, s * 1.05, t, a * 0.85, look=0.8, arm=(x - 40 * s, y - (170 if mode == "back" else 95) * s))
    choker(c, x, y, s, t, 0.8, a, lean=lean)
    if mode == "back":
        hx, hy = x - 30 * s + 40 * math.sin(math.radians(lean)) * 0, y - 160 * s
        hit = abs(math.sin(t * math.pi * 1.6)) ** 8
        for j in range(2): stroke(c, circle(hx, hy, (14 + 30 * hit + 18 * j) * s), YEL, 4, a * hit * k, glow=0.8)
    else:
        fx, fy = x - 6 * s, y - 95 * s
        c.drawCircle(fx, fy, 22 * s, skia.Paint(AntiAlias=True, Color=col(YEL, a * k)))
        pull = abs(math.sin(t * math.pi * 1.4)) ** 6
        arrow(c, fx - 70 * s, fy + 40 * s, fx + (20 + 30 * pull) * s, fy - (50 + 30 * pull) * s, YEL, 7, a * k, head=18)


def torso(c, x, y, s, k, t, a=1.0):
    """Front close-up of the belly: ribs, navel, the fist placed between them."""
    bd = skia.Path(); bd.moveTo(x - 260 * s, y - 380 * s); bd.quadTo(x - 300 * s, y, x - 240 * s, y + 260 * s)
    bd.lineTo(x + 240 * s, y + 260 * s); bd.quadTo(x + 300 * s, y, x + 260 * s, y - 380 * s); bd.close()
    fill(c, bd, (20, 21, 28), a); stroke(c, bd, WHITE, 6, a)
    for sg in (-1, 1):
        for j in range(4):
            rb = skia.Path(); rb.moveTo(x, y - 330 * s + j * 50 * s); rb.quadTo(x + sg * 150 * s, y - 300 * s + j * 50 * s, x + sg * 230 * s, y - 220 * s + j * 50 * s)
            stroke(c, rb, DIM, 5, a, glow=0.2)
    c.drawCircle(x, y + 110 * s, 12 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    tx(c, "السرة", x + 420 * s, y + 110 * s, 50 * s, DIM, a, 1, maxw=260)
    tx(c, "الضلوع", x + 420 * s, y - 230 * s, 50 * s, DIM, a, 1, maxw=260)
    if k > 0:
        fy = lerp(y + 400 * s, y + 20 * s, eout(k))
        fs = skia.Path(); fs.addRoundRect(skia.Rect.MakeLTRB(x - 70 * s, fy - 50 * s, x + 70 * s, fy + 50 * s), 30 * s, 30 * s)
        fill(c, fs, (40, 34, 10), a); stroke(c, fs, YEL, 7, a, glow=0.8)


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=96, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    c.save()
    if i == 0:                                   # at the table, then he goes silent
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 600, t=t); table(c, t)
        wa = wt(0, "وفجأة", 0.8)
        character(c, 1460, FLR, 1.3, t, look=-0.6)
        if u < wa: character(c, 460, FLR, 1.3, t, look=0.6)
        else: choker(c, 460, FLR, 1.3, t, seg(u, wa, wa + 0.3))
    elif i == 1:                                 # hand at the throat, face going red
        cam(c, lerp(2.0, 2.15, seg(u, 0, d)), 460, FLR - 230, shake=3, t=t); table(c, t); choker(c, 460, FLR, 1.3, t, 1.0)
    elif i == 2:                                 # not a sound
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), 460, FLR - 260, t=t); table(c, t); choker(c, 460, FLR, 1.3, t, 1.0)
        for j in range(3):
            stroke(c, circle(460, FLR - 260, 120 + 40 * j), DIM, 3, 0.4, glow=0, dash=(10, 14), phase=t * 20)
        xmark(c, 640, FLR - 300, 40, seg(u, 0.4, 0.7), 1.0, w=8)
    elif i == 3:                                 # minutes
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        ring(c, CX, 600, 240, 1 - seg(u, 0.2, d), "", RED, 1.0)
        tx(c, "دقايق", CX, 600, 110, RED, 1.0, 1, maxw=400)
    elif i in (4, 5, 6):                         # coughing = air still passes; let him cough
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        airway(c, 1180, 720, 0.95, t, block=0.4, flow=1.0, cough=1.0 if i == 6 else 0.6)
        character(c, 460, FLR, 1.3, t, look=0.3, fear=0.4)
        if i == 4: text(c, "؟", 460, 520, 150, YEL, 0.6 + 0.4 * math.sin(t * 4), maxw=200)
        for j in range(3):
            ph = (t * 1.4 + j / 3) % 1.0; arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(500 - 40 * ph * 3, 640 - 40 * ph * 3, 500 + 40 * ph * 3 + 80, 640 + 40 * ph * 3), -40, 80)
            stroke(c, arc, CYAN, 5, (1 - ph), glow=0.8)
        if i == 6: check(c, 460, 470, 50, seg(u, 0.6, 1.0))
    elif i == 7:                                 # don't hit his back while he coughs
        cam(c, lerp(1.1, 1.15, seg(u, 0, d)), CX - 200, 650, t=t); table(c, t)
        character(c, 760, FLR, 1.3, t, look=0.3, fear=0.4)
        character(c, 520, FLR, 1.3, t, look=0.8, arm=(700, FLR - 230))
        xmark(c, 700, FLR - 230, 90, seg(u, 0.4, 0.7), 1.0, w=14)
    elif i in (8, 9):                            # no cough, no voice, no breath: fully blocked
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        choker(c, 460, FLR, 1.3, t, 1.0)
        airway(c, 1180, 720, 0.95, t, block=1.0)
        if i == 8:
            for j, lab in enumerate(("كحة", "كلام", "نفس")):
                k = seg(u, 0.3 + 0.6 * j, 0.6 + 0.6 * j); tx(c, lab, 760, 380 + 120 * j, 60, DIM, k, 1, maxw=260); xmark(c, 760, 380 + 120 * j, 50, k, 1.0, w=10)
    elif i in (10, 11, 12):                      # the lungs never empty: that air is the weapon
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        airway(c, CX, 720, 1.05, t, block=1.0 if i == 12 else 0.0)
        if i == 11:
            k = seg(u, 0.3, 0.6)
            for sg in (-1, 1): ring(c, CX + sg * 160 * 1.05, 720 + 90 * 1.05, 150, 0.8 * k, "", CYAN, k)
        if i == 12: glow_blob(c, CX, 800, 380, CYAN, 0.25 + 0.1 * math.sin(t * 4))
    elif i == 13:                                # the diaphragm
        cam(c, lerp(1.2, 1.3, seg(u, 0, d)), CX, 860, t=t); c.drawPaint(skia.Paint(Color=BG))
        airway(c, CX, 720, 1.05, t, block=1.0)
        k = seg(u, wt(13, "الحجاب", 1.4), wt(13, "الحجاب", 1.4) + 0.3); tx(c, "الحجاب الحاجز", CX, 1130, 64, ORANGE, k, k, maxw=600)
    elif i in (14, 15, 16):                      # push it up fast: the air is squeezed and shoots up like a cork
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        if i == 14: airway(c, 1180, 720, 0.95, t, block=1.0, push=smooth(seg(u, 0.4, 1.0)))
        elif i == 15:
            airway(c, 1180, 720, 0.95, t, block=1.0, push=1.0, out=seg(u, 0.2, 0.8))
            bottle(c, 460, 900, 0.9, t, seg(u, wt(15, "فلينة", 1.4), wt(15, "فلينة", 1.4) + 0.6))
        else:
            airway(c, CX, 720, 1.05, t, push=1.0 - seg(u, 0.4, 1.0), out=1.0, flow=0.6)
            check(c, CX + 380, 300, 50, seg(u, 0.6, 1.0))
    elif i == 17:                                # 1: call 123
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        phone(c, CX - 300, 600, 1.2, t, ringing=seg(u, 0.4, 0.6))
        k = seg(u, wt(17, "مية", 1.4), wt(17, "مية", 1.4) + 0.3); tx(c, ar_num(123), CX + 300, 600, 220, GREEN, k, k, maxw=600)
    elif i in (18, 19):                          # 2: stand behind, lean him forward, 5 back blows
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), 930, 790, t=t); table(c, t)
        rescue(c, 1000, FLR, 1.3, t, "back", 0.0 if i == 18 else 1.0)
        if i == 19:
            n = min(5, int(seg(u, 0.4, d) * 5) + (u > 0.4)); tx(c, ar_num(n) + " / " + ar_num(5), 1300, 680, 70, YEL, seg(u, 0.4, 0.6), 1, maxw=400)
    elif i in (20, 21):                          # 3: fist above the navel, below the ribs, the other hand over it
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        torso(c, CX - 120, 660, 1.05, seg(u, 0.3, 1.0) if i == 20 else 1.0, t)
        if i == 21:
            k = seg(u, 0.3, 0.8); hy = lerp(900, 640, eout(k))
            hp = skia.Path(); hp.addRoundRect(skia.Rect.MakeLTRB(CX - 120 - 100, hy + 20, CX - 120 + 100, hy + 100), 30, 30); stroke(c, hp, WHITE, 6, k, glow=0.4)
    elif i in (22, 23):                          # pull in and up, fast, five times; then 5 and 5
        cam(c, lerp(1.6, 1.7, seg(u, 0, d)), 930, 790, t=t); table(c, t)
        rescue(c, 1000, FLR, 1.3, t, "belly", 1.0)
        if i == 22:
            n = min(5, int(seg(u, 0.4, d) * 5) + (u > 0.4)); tx(c, ar_num(n) + " / " + ar_num(5), 1300, 680, 70, YEL, seg(u, 0.4, 0.6), 1, maxw=400)
        else:
            tx(c, ar_num(5) + " + " + ar_num(5), 1300, 680, 70, YEL, seg(u, 0.2, 0.5), seg(u, 0.2, 0.6), maxw=400)
            if u > d - 1.0: c.drawCircle(1040, FLR - 300 - 120 * seg(u, d - 1.0, d - 0.5), 14, skia.Paint(AntiAlias=True, Color=col(FOOD, 1.0)))
    elif i in (24, 25):                          # alone: a chair back
        cam(c, lerp(1.1, 1.15, seg(u, 0, d)), CX, 640, t=t); c.drawPaint(skia.Paint(Color=BG))
        stroke(c, line((-100, FLR), (W + 100, FLR)), DIM, 6, 1.0, glow=0.2)
        ch = line((1080, FLR), (1080, 700), (1080, 560)); stroke(c, ch, WHITE, 9, 1.0, glow=0.3)
        stroke(c, line((1080, 760), (1320, 760), (1320, FLR)), WHITE, 9, 1.0, glow=0.3)
        if i == 24: choker(c, 760, FLR, 1.3, t, 1.0); text(c, "؟", 1500, 460, 150, YEL, 0.6 + 0.4 * math.sin(t * 4), maxw=200)
        else:
            k = abs(math.sin(t * math.pi * 1.3)) ** 6 * seg(u, 0.5, 0.8)
            choker(c, 960 + 30 * k, FLR, 1.3, t, 0.8, lean=28)
            arrow(c, 860, FLR - 300, 1000, FLR - 360, YEL, 8, seg(u, 0.5, 0.8), head=20)
    elif i in (26, 27, 28):                      # a baby under one: no belly thrusts; face down on the forearm, gentle back pats
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        if i in (26, 27):
            kid(c, CX, 900, 2.2, t, 1.0, sleep=False)
            if i == 26: tx(c, "أقل من سنة", CX + 420, 560, 70, CYAN, seg(u, 0.3, 0.6), 1, maxw=500)
            else:
                fs = skia.Path(); fs.addRoundRect(skia.Rect.MakeLTRB(CX - 70, 770, CX + 70, 850), 26, 26); stroke(c, fs, YEL, 6, 1.0, glow=0.6)
                xmark(c, CX, 810, 140, seg(u, 0.3, 0.6), 1.0, w=16)
        else:
            stroke(c, line((520, 760), (1440, 760)), DIM, 22, 1.0, glow=0.3)                       # forearm
            c.save(); c.translate(1160, 720); c.rotate(-104); kid(c, 0, 0, 1.6, t, 1.0, sleep=False); c.restore()
            hit = abs(math.sin(t * math.pi * 1.2)) ** 8
            for j in range(2): stroke(c, circle(1010, 640, 26 + 30 * hit + 22 * j), CYAN, 4, hit * seg(u, 0.6, 0.9), glow=0.8)
            arrow(c, 1010, 460, 1010, 600, CYAN, 6, seg(u, 0.6, 0.9), head=18)
            check(c, 1500, 400, 50, seg(u, d - 0.8, d - 0.4))
    elif i in (29, 30):                          # the air in his chest saves him; push it the right way
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        airway(c, CX, 720, 1.05, t, push=1.0 if i == 30 else 0.0, out=seg(u, 0.3, 1.0) if i == 30 else 0.0, block=1.0 if i == 29 else 0.0, flow=0.5)
        if i == 30: arrow(c, CX + 380, 1000, CX + 380, 600, GREEN, 12, seg(u, 0.2, 0.5), head=30)
    elif i == 31:                                # five on the back, five on the belly
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=BG))
        wa, wb = wt(31, "خمسة", 0.1), wt(31, "على", 1.2) + 0.6
        k1, k2 = seg(u, wa, wa + 0.3), seg(u, wb, wb + 0.3)
        tx(c, ar_num(5), 1340, 520, 220, YEL, k1, k1, maxw=300); tx(c, "ضهر", 1340, 720, 70, YEL, k1, 1, maxw=300)
        tx(c, ar_num(5), 580, 520, 220, GREEN, k2, k2, maxw=300); tx(c, "بطن", 580, 720, 70, GREEN, k2, 1, maxw=300)
        arrow(c, 1150, 560, 800, 560, WHITE, 8, k2, head=24); arrow(c, 800, 640, 1150, 640, WHITE, 8, k2, head=24)
    else:                                        # brand + follow (last film of the run)
        cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 600, t=t); table(c, t)
        character(c, 460, FLR, 1.3, t, look=0.6); character(c, 1460, FLR, 1.3, t, look=-0.6)
        check(c, CX, 520, 60, seg(u, 0.4, 0.8))
    c.restore()

    # ================= words =================
    if i == 0: C("انتوا بتاكلوا… وفجأة سكت", -1.0, px=100)
    elif i == 1: C("إيده على رقبته… ووشه بيحمر", 0.0, color=RED, px=98)
    elif i == 2: C("ومش طالع منه ولا صوت", 0.0, color=RED, px=104)
    elif i == 3: C("قدامك دقايق قليلة", 0.0, color=RED, px=108)
    elif i == 4: C("أول سؤال: هو بيكح؟", 0.0, color=YEL, px=106)
    elif i == 5: C("لو بيكح أو بيتكلم… الهوا لسه بيعدي", 0.0, color=CYAN, px=90)
    elif i == 6: C("سيبه يكح… الكحة أقوى حاجة تطلع اللقمة", 0.0, color=GREEN, px=86)
    elif i == 7: C("ما تضربش على ضهره وهو بيكح", 0.0, color=RED, px=98)
    elif i == 8: C("بس لو مش بيكح ومش بيتكلم ومش بيتنفس", 0.0, color=RED, px=86)
    elif i == 9: C("يبقى اللقمة قافلة الطريق كله", 0.0, color=RED, px=98)
    elif i == 10: C("الرئة عمرها ما بتفضى خالص", 0.0, color=CYAN, px=100)
    elif i == 11: C("حتى بعد ما تطلع نفسك… فيها هوا كتير", 0.0, color=CYAN, px=90)
    elif i == 12: C("والهوا ده هو سلاحك", 0.0, color=YEL, px=108)
    elif i == 13: C("تحت الرئة عضلة كبيرة: الحجاب الحاجز", 0.0, color=ORANGE, px=90)
    elif i == 14: C("زقها لفوق بسرعة… الهوا يتضغط", 0.0, color=YEL, px=96)
    elif i == 15: C("ويطلع مرة واحدة… زي فلينة إزازة", 0.0, color=ORANGE, px=94)
    elif i == 16: C("وبيزق اللقمة برّه", 0.0, color=GREEN, px=108)
    elif i == 17: tx(c, "١", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اطلب الإسعاف… أو خلي حد يطلبه", 0.3, color=YEL, px=94)
    elif i == 18: tx(c, "٢", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اقف وراه… وميله لقدام", 0.3, color=GREEN, px=100)
    elif i == 19: C("خمس ضربات بكف إيدك بين لوحين كتفه", 0.0, color=YEL, px=90)
    elif i == 20: tx(c, "٣", 1740, 300, 240, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("قبضة إيدك فوق سرته… تحت ضلوعه", 0.3, color=GREEN, px=92)
    elif i == 21: C("وامسكها بإيدك التانية", 0.0, color=GREEN, px=104)
    elif i == 22: C("واسحب لجوه ولفوق بسرعة… خمس مرات", 0.0, color=YEL, px=90)
    elif i == 23: C("وكمل خمسة وخمسة لحد ما اللقمة تطلع", 0.0, color=GREEN, px=88)
    elif i == 24: C("ولو انت اللي اتشردقت ومفيش حد؟", 0.0, color=RED, px=94)
    elif i == 25: C("اسند بطنك على ضهر كرسي… وزق بقوة", 0.0, color=GREEN, px=90)
    elif i == 26: C("ولو طفل أقل من سنة؟", 0.0, color=CYAN, px=106)
    elif i == 27: C("ما تضغطش على بطنه", 0.0, color=RED, px=108)
    elif i == 28: C("على دراعك ووشه لتحت… وضربات خفيفة على ضهره", 0.0, color=GREEN, px=80)
    elif i == 29: C("الهوا اللي في صدره… هو اللي هينقذه", 0.0, color=CYAN, px=92)
    elif i == 30: C("انت بس محتاج تزقه في الاتجاه الصح", 0.0, color=GREEN, px=92)
    elif i == 31: C("خمسة على الضهر… خمسة على البطن", 0.0, color=YEL, px=96)
    else:
        k = seg(u, 0.05, 0.35); big(c, "فيزياء الخطر", 300, 240, YEL, k, k)
        wq = wt(32, "تابعنا", 1.2)
        tx(c, "تابعنا — فيلم جديد كل أسبوع", CX, 1010, 60, WHITE, seg(u, wq, wq + 0.3), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, F1, A1], clock=(0, 4), quiet=(T[10], T[13]),
                bright=[(T[16], T[24]), (T[29], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[1], T[3], T[9], T[15] + 0.8, T[27]), chimes=(T[17], T[18], T[20], T[31]),
                risers=((T[1], T[3]), (T[13], T[15] + 0.8), (T[23], T[24])))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j11")
