# -*- coding: utf-8 -*-
"""Physics of Danger, film 6: "the elevator is falling". 16:9, neon faceless style.
Engine as film 1 (neon_j01.py); script timing until FS-F9007_*.wav + json exist.
    python fisabil/cine/neon_j06.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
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

HERE = os.path.dirname(os.path.abspath(__file__))
PRE = "FS-F9007"; SCRIPT = os.path.join(HERE, "films", "J06_elevator.md")
SECTION = {3, 10, 17, 21, 27, 30, 32}
SX, SW = CX, 520                      # shaft centre and width
CW, CH = 380, 420                     # car size


def shaft(c, t, off=0.0, a=1.0, rails=1.0, floors=True):
    """Shaft walls, guide rails and floor slabs; off scrolls the shaft (car moving)."""
    c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
    for sg in (-1, 1):
        stroke(c, line((SX + sg * SW / 2, -400), (SX + sg * SW / 2, H + 400)), DIM, 6, 0.8 * a, glow=0.3)
        stroke(c, line((SX + sg * (CW / 2 + 22), -400), (SX + sg * (CW / 2 + 22), H + 400)), YEL, 6, 0.55 * rails * a, glow=0.6)
    if floors:
        for k in range(-3, 6):
            y = (k * 480 + off) % (480 * 6) - 600
            for sg in (-1, 1): stroke(c, line((SX + sg * SW / 2, y), (SX + sg * (SW / 2 + 400), y)), DIM, 8, 0.6 * a, glow=0.2)

def lift(c, cy, t, a=1.0, fear=0.0, pose="stand", brake=0.0, ropes=4, cut=0, alarm=0.0, look=0.0, door=0.0, lamp=1.0):
    """The car, its top at y = cy - CH. pose: stand / lie / sit."""
    L, R, T_, B = SX - CW / 2, SX + CW / 2, cy - CH, cy
    for k in range(ropes):
        x = SX - 45 + k * 30; broken = k < cut
        stroke(c, line((x, T_ - 1600), (x, T_ - 14)) if not broken else line((x, T_ - 300), (x + 20 * math.sin(t * 5 + k), T_ - 14)), WHITE, 4, a * (0.5 if broken else 0.9), glow=0.4)
    box = skia.Path(); box.addRect(skia.Rect.MakeLTRB(L, T_, R, B)); fill(c, box, (16, 17, 22), a)
    if lamp > 0: glow_blob(c, SX, T_ + 40, 220, WHITE, 0.16 * lamp * a)
    c.save(); c.clipPath(box, True)
    if pose == "stand": character(c, SX - 40, B - 6, 0.95, t, a, fear=fear, look=look)
    elif pose == "sit":
        c.save(); c.translate(R - 70, B - 6); character(c, 0, 0, 0.85, t, a, fear=fear, look=-0.6, legs=False); c.restore()
    elif pose == "lie":
        c.save(); c.translate(SX, B - 40); c.rotate(-88); character(c, 0, 120, 0.85, t, a, fear=fear, legs=True); c.restore()
    c.restore()
    stroke(c, box, WHITE, 7, a)
    if door > 0:
        for sg in (-1, 1): stroke(c, line((SX + sg * 6 * door, T_ + 30), (SX + sg * 6 * door, B - 10)), DIM, 4, a, glow=0.2)
    pn = skia.Path(); pn.addRoundRect(skia.Rect.MakeLTRB(R - 60, T_ + 150, R - 24, T_ + 260), 6, 6); stroke(c, pn, WHITE, 3, a)
    c.drawCircle(R - 42, T_ + 240, 8, skia.Paint(AntiAlias=True, Color=col(YEL if alarm > 0 and (t * 4) % 1 < 0.5 else DIM, a)))
    for sg in (-1, 1):                                              # safety-brake shoes on the rails
        bx = SX + sg * (CW / 2 + 22) - sg * 18 * (1 - brake)
        stroke(c, line((bx, T_ + 10), (bx, T_ + 70)), RED if brake > 0.5 else WHITE, 12, a, glow=0.8 + brake)
        if brake > 0.5:
            for k in range(4): c.drawCircle(bx + sg * (8 + 30 * ((t * 4 + k / 4) % 1)), T_ + 40 - 40 * ((t * 4 + k / 4) % 1), 4, skia.Paint(AntiAlias=True, Color=col(YEL, a)))
    if alarm > 0:
        for k in range(3):
            ph = (t * 1.4 + k / 3) % 1.0; r = 40 + 120 * ph
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(R - 42 - r, T_ + 240 - r, R - 42 + r, T_ + 240 + r), -50, 100)
            stroke(c, arc, YEL, 5, alarm * (1 - ph) * a, glow=1.0)

def bars(c, t, vals, labels, cols_, k=1.0, a=1.0, vmax=26, x0=420, x1=1640, y0=420, gap=230, unit="م/ث"):
    for j, (v, lab, cc) in enumerate(zip(vals, labels, cols_)):
        y = y0 + j * gap; L = (x1 - x0) * v / vmax * k
        stroke(c, line((x0, y + 60), (x1, y + 60)), DIM, 3, 0.4 * a, glow=0, core=False)
        stroke(c, line((x0, y), (x0 + L, y)), cc, 34, a, glow=1.0, core=False)
        tx(c, lab, x1 - 160, y - 78, 56, cc, a, 1, maxw=380)
        if L > 30: tx(c, ar_num(round(v * k)) + " " + unit, x0 + L + 120, y - 4, 58, WHITE, a, 1, maxw=240)


def shot(c, i, u, d, t):
    def C(s, t0=0.0, t1=None, color=WHITE, px=92, y=112): cap(c, s, u, t0, (d - 0.22) if t1 is None else t1, color, px, y)
    def out(a=1.0): return a * (1 - seg(u, d - 0.25, d - 0.05))
    c.save()
    if i == 0:
        sh_ = 14 * max(0, 1 - abs(u - 0.5) / 0.4)
        cam(c, lerp(1.6, 1.45, eout(seg(u, 0, d))), SX, 560, shake=sh_, t=t); shaft(c, t)
        lift(c, 760, t, fear=seg(u, 0.4, 0.8), look=0.6 * math.sin(t * 6), lamp=1.0 if u < 0.6 or (u > 0.8 and (t * 9) % 1 < 0.25) else 0.0)
        if u > 0.6: c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, 150)))
    elif i == 1:
        v = seg(u, 0.2, d); cam(c, lerp(1.3, 1.5, v), SX, 560, shake=6, t=t); shaft(c, t, off=-2400 * v * v)
        lift(c, 760, t, fear=1.0, look=0.3 * math.sin(t * 9), lamp=0.0); c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, 110)))
        for k in range(8): stroke(c, line((SX - 600 + k * 170, 100 + (t * 1600 + k * 90) % 900), (SX - 600 + k * 170, 160 + (t * 1600 + k * 90) % 900)), WHITE, 3, 0.4, glow=0.5, core=False)
    elif i == 2:
        cam(c, lerp(2.6, 3.0, seg(u, 0, d)), SX - 40, 760 - 230, t=t); shaft(c, t); lift(c, 760, t, fear=0.9, look=0.0, lamp=0.4)
        k = (u * 1.6) % 1.0; arrow(c, SX + 60, 640, SX + 60, 640 - 120 * eout(k), YEL, 7, 1.0, head=18)
    elif i in (3, 4):
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        for j in range(3):
            x = 520 + j * 440; ph = (t * 0.8 + j * 0.3) % 1.0
            box = skia.Path(); box.addRect(skia.Rect.MakeLTRB(x - 140, 380, x + 140, 720)); stroke(c, box, WHITE, 6, 1.0)
            character(c, x, 715 - 120 * math.sin(ph * math.pi), 0.7, t, look=0.0, blink_seed=j)
        if i == 4: xmark(c, CX, 560, 200, seg(u, 0.4, 0.8), 1.0, w=22)
    elif i == 5:
        k = seg(u, 0.2, d - 0.3); cam(c, lerp(0.75, 0.7, k), SX + 300, 560, t=t); shaft(c, t, floors=False)
        for f in range(11):
            y = 1100 - f * 180; stroke(c, line((SX + SW / 2, y), (SX + SW / 2 + 260, y)), DIM, 6, 0.7)
            tx(c, ar_num(f), SX + SW / 2 + 340, y - 30, 70, DIM, 0.8, 1, maxw=120)
        y = lerp(1100 - 1800, 1100, ein(k)); lift(c, y + 0 * CH, t, fear=1.0, lamp=0.4)
    elif i in (6, 7, 8):
        cam(c, 1.0, CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        if i == 6: bars(c, t, (25, 3), ("سرعة الوقوع", "أعلى نطة"), (RED, GREEN), k=eout(seg(u, 0.1, 1.2)))
        else:
            bars(c, t, (25, 3, 22), ("سرعة الوقوع", "أعلى نطة", "سرعة الخبطة"), (RED, GREEN, ORANGE), k=1.0, y0=360, gap=210)
            if i == 8: xmark(c, 1000, 780, 90, seg(u, 0.3, 0.6), 1.0, w=18)
    elif i == 9:
        cam(c, lerp(1.6, 1.8, seg(u, 0, d)), SX, 560, shake=4, t=t); shaft(c, t, off=-900 * u)
        lift(c, 760, t, fear=1.0, lamp=0.0); c.drawPaint(skia.Paint(Color=skia.Color(0, 0, 0, 150)))
        for j in range(3): text(c, "؟", SX - CW / 2 - 200 + j * 70, 560 - 20 * math.sin(t * 6 + j), 80, YEL, 0.9, maxw=80)
    elif 10 <= i <= 16:
        cut = 0 if i < 13 else (4 if i >= 14 else int(4 * seg(u, 0.2, d)))
        z = {10: 1.0, 11: 1.3, 12: 1.3, 13: 1.4, 14: 1.3, 15: 1.6, 16: 1.0}[i]
        py = {11: 460, 12: 460}.get(i, 560)
        off = -600 * seg(u, 0, d) if i in (14,) else 0.0
        cam(c, lerp(z, z + 0.06, seg(u, 0, d)), SX, py, t=t); shaft(c, t, off=off)
        lift(c, 820, t, fear=0.2 if i < 13 else 0.8, ropes=4, cut=cut, brake=(smooth(seg(u, 0.3, 0.6)) if i == 15 else (1.0 if i == 16 else 0.0)), lamp=1.0)
        if i == 12:
            for k in range(4):
                x = SX - 45 + k * 30; kk = seg(u, 0.3 + 0.3 * k, 0.6 + 0.3 * k)
                glow_blob(c, x, 300, 40, GREEN, 0.5 * kk); check(c, x, 220, 14, kk, 1.0, w=5)
        if i == 16:
            tx(c, "١٨٥٣", CX + 560, 560, 140, YEL, seg(u, 0.3, 0.6), seg(u, 0.3, 0.7), maxw=500)
    elif 17 <= i <= 20:
        cam(c, lerp(1.2, 1.3, seg(u, 0, d)), SX, 560, t=t); shaft(c, t)
        cy = 820 + 0 if i < 20 else 820 + 220 * ein(seg(u, 0.3, 1.0))
        lift(c, cy, t, fear=0.5, pose="none" if i in (18, 19) else "stand", door=1.0, lamp=1.0)
        stroke(c, line((SX - SW / 2 - 400, 600), (SX - SW / 2, 600)), WHITE, 10, 1.0, glow=0.4)        # the floor outside, half way
        if i in (18, 19):
            k = smooth(seg(u, 0.3, d - 0.2)) if i == 19 else 0.0
            character(c, lerp(SX - 40, SX - 330, k), lerp(814, 594, k), 0.95, t, look=-0.8, arm=(SX - CW / 2 + 20, 600))
        if i == 20: xmark(c, SX - 300, 500, 100, seg(u, 0.4, 0.7), 1.0, w=18)
    elif i in (21, 22):
        cam(c, lerp(1.6, 1.75, seg(u, 0, d)), SX, 560, t=t); shaft(c, t); lift(c, 800, t, fear=0.1, pose="sit", lamp=1.0)
        if i == 22:
            for k in range(6):
                ph = (t * 0.6 + k / 6) % 1.0; x = SX - CW / 2 - 60 + (CW + 120) * ph
                stroke(c, line((x, 450 + 20 * k % 300), (x + 40, 450 + 20 * k % 300)), CYAN, 4, math.sin(ph * math.pi), glow=1.0)
            for yy in (420, 520, 620): stroke(c, line((SX + CW / 2 - 8, yy), (SX + CW / 2 + 8, yy)), CYAN, 6, 1.0, glow=1.0)
    elif i == 23:
        cam(c, lerp(1.9, 2.05, seg(u, 0, d)), SX + CW / 2 - 60, 800 - CH + 330, t=t); shaft(c, t); lift(c, 800, t, fear=0.2, alarm=seg(u, 0.4, 0.5), pose="stand", look=0.8)
    elif i == 24:
        cam(c, lerp(1.0, 1.05, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        phone(c, CX - 250, 560, 1.0, t, ringing=1.0)
        tx(c, "الدور " + ar_num(4) + "–" + ar_num(5), CX + 330, 560, 110, YEL, seg(u, 0.6, 0.9), seg(u, 0.6, 1.0), maxw=600)
    elif i in (25, 26):
        cam(c, lerp(1.6, 1.75, seg(u, 0, d)) if i == 25 else lerp(1.25, 1.3, seg(u, 0, d)), SX, 560, t=t); shaft(c, t); lift(c, 800, t, fear=0.2, pose="stand", door=1.0, look=0.0)
        if i == 25:
            xmark(c, SX, 600, 90, seg(u, 0.3, 0.6), 1.0, w=16)
        else:
            k = smooth(seg(u, 0.4, d)); character(c, lerp(SX - SW / 2 - 500, SX - SW / 2 - 140, k), 600, 0.9, t, look=0.9, walk=t * 7 * (k < 1))
            stroke(c, line((SX - SW / 2 - 600, 600), (SX - SW / 2, 600)), WHITE, 8, 1.0, glow=0.3)
            check(c, SX + 420, 300, 50, seg(u, d - 0.8, d - 0.4))
    elif i in (27, 28, 29):
        pose = "stand" if i == 27 else ("lie" if i == 28 and u > wt(28, "أو", 1.0) else ("sit" if i == 28 else "lie"))
        cam(c, lerp(1.5, 1.6, seg(u, 0, d)), SX, 600, shake=5 * (i == 27), t=t); shaft(c, t, off=-1000 * u if i < 29 else 0.0)
        lift(c, 820, t, fear=0.8, pose=pose, lamp=0.6)
        if i == 29:
            for k in range(7): arrow(c, SX - 160 + k * 52, 680, SX - 160 + k * 52, 760, YEL, 5, 0.9, head=14)
    elif i == 30:
        cam(c, lerp(1.1, 1.0, seg(u, 0, d)), CX, 560, t=t); c.drawPaint(skia.Paint(Color=skia.Color(10, 10, 14)))
        fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(560, 260, 1360, 820)); stroke(c, fr, DIM, 6, 1.0)
        for k in range(10): c.drawCircle(600 + k * 80, 240, 10, skia.Paint(AntiAlias=True, Color=col(DIM, 0.8)))
        character(c, CX, 815 - 220 * math.sin(clamp(u / 1.2) * math.pi), 0.9, t, look=0.0)
        xmark(c, CX, 540, 150, seg(u, 1.3, 1.6), 1.0, w=20)
    elif i == 31:
        cam(c, lerp(1.3, 1.4, seg(u, 0, d)), SX, 560, t=t); shaft(c, t); lift(c, 820, t, fear=0.0, pose="sit", brake=1.0, lamp=1.0)
        check(c, SX + 420, 400, 60, seg(u, 0.4, 0.7))
    else:
        wa = wt(32, "المرة", 1.5)
        if u < wa:
            cam(c, lerp(1.1, 1.0, eout(seg(u, 0, 0.8))), CX, 540, t=t); sky(c, t); N.bolt(c, CX + 840, 180, CX + 800, 840, eout(seg(u, 0.05, 0.3)), 1.0, seed=5)
        else:
            v = u - wa; cam(c, lerp(1.3, 1.1, eout(seg(v, 0, 1.4))), CX, 560, t=t); sky(c, t, 0.6)
            hill = skia.Path(); hill.moveTo(-200, 300); hill.lineTo(W + 200, 1000); stroke(c, hill, DIM, 6, 0.8, glow=0.3)
            k = seg(v, 0.2, d - wa); x = lerp(300, 1500, k * k); y = 300 + (x + 200) * 700 / (W + 400) - 120
            c.save(); c.translate(x, y + 120); c.rotate(20); c.scale(0.6, 0.6); c.translate(0, -G); N.car(c, 0, t, fear=1.0, spin=t * 12); c.restore()
            glow_blob(c, x - 160, y + 100, 60, RED, 0.6 * (0.5 + 0.5 * math.sin(t * 20)))
    c.restore()

    # ================= words =================
    if i == 0: C("الأسانسير اتهز… والنور طفى", -1.0, px=100)
    elif i == 1: C("وحسيت إنك بتقع", 0.0, color=RED, px=110)
    elif i == 2: C("أنط في آخر لحظة؟", 0.0, color=YEL, px=110)
    elif i == 3: C("الفكرة دي مشهورة جدا", 0.0, px=100)
    elif i == 4: C("بس الفيزياء بتقول حاجة تانية", 0.0, color=YEL, px=96)
    elif i == 5:
        C("عشر أدوار", 0.0, wt(5, "هيخبط", 1.4) - 0.1, px=110)
        wa = wt(5, "بسرعة", 2.2)
        if u >= wa: k = seg(u, wa, wa + 0.25); tx(c, "٢٥ متر في الثانية", 560, 300, 110, RED, out(k), k, maxw=800)
    elif i == 6: C("أعلى نطة: ٢ أو ٣ متر في الثانية", 0.0, color=GREEN, px=92)
    elif i == 7: C("بدل ٢٥… هتخبط بسرعة ٢٢", 0.0, color=ORANGE, px=100)
    elif i == 8: C("والفرق ده مش هينقذك", 0.0, color=RED, px=104)
    elif i == 9: C("ومش هتعرف إمتى آخر لحظة", 0.0, color=YEL, px=100)
    elif i == 10: C("الأسانسير تقريبا ما بيقعش", 0.0, color=GREEN, px=100)
    elif i == 11: C("متعلق في كذا حبل حديد", 0.0, px=104)
    elif i == 12: C("كل حبل لوحده يشيله كله", 0.0, color=GREEN, px=100)
    elif i == 13: C("ولو الحبال كلها اتقطعت؟", 0.0, color=RED, px=104)
    elif i == 14: C("فيه فرامل على جوانب البير", 0.0, color=YEL, px=100)
    elif i == 15: C("الفرامل بتمسك في القضبان", 0.0, color=GREEN, px=100)
    elif i == 16: C("اختراع عمره أكتر من ١٧٠ سنة", 0.0, color=YEL, px=96)
    elif i == 17: C("الخطر الحقيقي حاجة تانية", 0.0, color=RED, px=100)
    elif i == 18: C("وقف بين دورين… وتحاول تطلع لوحدك", 0.0, px=88)
    elif i == 19: C("تفتح الباب بإيدك… وتنط", 0.0, color=RED, px=100)
    elif i == 20: C("الأسانسير ممكن يتحرك فجأة", 0.0, color=RED, px=100)
    elif i == 21: tx(c, "١", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اهدا… الهوا مش هيخلص", 0.3, color=GREEN, px=100)
    elif i == 22: C("فيه فتحات بيدخل منها هوا", 0.0, color=CYAN, px=100)
    elif i == 23: tx(c, "٢", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("دوس زرار الإنذار", 0.3, color=YEL, px=104)
    elif i == 24: tx(c, "٣", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("اتصل… وقول انت في أنهي دور", 0.3, px=96)
    elif i == 25: tx(c, "٤", 1700, 250, 260, YEL, seg(u, 0, 0.12), seg(u, 0, 0.3), maxw=300); C("ما تفتحش الباب بالعافية", 0.3, color=RED, px=96)
    elif i == 26: C("استنى الفني", 0.0, color=GREEN, px=110)
    elif i == 27: C("ولو بيقع فعلا؟", 0.0, color=RED, px=110)
    elif i == 28: C("انام على الأرض… أو اقعد وضهرك في الحيطة", 0.0, color=GREEN, px=84)
    elif i == 29: C("الصدمة بتتوزع على جسمك كله", 0.0, color=YEL, px=96)
    elif i == 30: C("النطة في آخر لحظة… فيلم", 0.0, color=RED, px=100)
    elif i == 31: C("الفرامل والهدوء هما اللي بينقذوك", 0.0, color=GREEN, px=92)
    else:
        wa = wt(32, "المرة", 1.5)
        if u < wa: k = seg(u, 0.05, 0.35); big(c, "فيزياء الخطر", 520, 240, YEL, k * (1 - seg(u, wa - 0.2, wa - 0.02)), k)
        else:
            wq = wt(32, "تعمل", 3.4)
            C("المرة الجاية: الفرامل باظت وانت نازل منحدر", wa, d - 0.2, px=80)
            C("تعمل إيه؟", wq, d + 9, color=YEL, px=110, y=215)
            tx(c, "تابع — فيلم جديد كل أسبوع", CX, 1010, 52, DIM, seg(u, wq + 0.6, wq + 0.9), 1)


def cfg():
    T = K.T; E2, F1, A1, C2, D2 = K.E2, K.F1, K.A1, K.C2, K.D2
    return dict(roots=[A1, F1, C2, E2 / 2, D2 / 2, A1, F1, A1], clock=(0, 3), quiet=(T[21], T[23]),
                bright=[(T[23], T[27]), (T[30], K.END)], open_hit=T[0] - K.CUT + 0.55,
                hits=(T[1], T[4], T[8], T[15] + 0.5, T[20] + 0.4, T[30] + 1.3), chimes=(T[21], T[23], T[24], T[25]),
                risers=((T[0], T[1]), (T[5], T[6]), (T[13], T[15] + 0.5)))


if __name__ == "__main__":
    K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag="j06")
