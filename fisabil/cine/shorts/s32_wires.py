# -*- coding: utf-8 -*-
"""Physics of Danger daily short J32: chained power strips overload an old wire inside the wall. Heat grows with the
square of the current (Joule heating), the insulation melts, it arcs, out of sight.
    python fisabil/cine/shorts/s32_wires.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j04 import fire
from s14_jumpstart import spark
from s23_heater import heater

SCRIPT = os.path.join(HERE, "films", "shorts", "S32_hot_wires.md")
PRE = "FS-P032"; SECTION = {3, 6, 10}
HEAT = (255, 140, 60); ELEC = (120, 220, 255)
WALL = 700                                                  # x of the wall face in the room shots (wall on the right)
_R = np.random.default_rng(32).random((80, 4))


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))

def socket(c, x, y, s=1.0, a=1.0, hot=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 60 * s, y - 60 * s, x + 60 * s, y + 60 * s), 14 * s, 14 * s)
    fill(c, p, (26, 26, 32), a); stroke(c, p, lerp_c(WHITE, RED, hot), 6, a, glow=0.5 + hot)
    for sg in (-1, 1): c.drawCircle(x + sg * 20 * s, y, 8 * s, skia.Paint(AntiAlias=True, Color=col(DIM, a)))
    if hot > 0: glow_blob(c, x, y, 110 * s, RED, 0.5 * hot * a)

def strip(c, x, y, w=300, a=1.0, hot=0.0, n=4):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - 34, x + w / 2, y + 34), 16, 16)
    fill(c, p, (26, 26, 32), a); stroke(c, p, lerp_c(WHITE, RED, hot), 6, a, glow=0.5 + hot)
    for j in range(n): c.drawCircle(x - w / 2 + w * (j + 0.5) / n, y, 12, skia.Paint(AntiAlias=True, Color=col(lerp_c(DIM, ORANGE, hot), a)))
    if hot > 0: glow_blob(c, x, y, w * 0.6, RED, 0.4 * hot * a)

def cable(c, p0, p1, a=1.0, hot=0.0, sag=80, w=6):
    p = skia.Path(); p.moveTo(*p0); p.cubicTo(p0[0], p0[1] + sag, p1[0], p1[1] + sag, p1[0], p1[1])
    stroke(c, p, lerp_c(WHITE, RED, hot), w, a, glow=0.3 + hot)

def kettle(c, x, y, s=1.0, a=1.0, t=0.0, on=1.0):
    p = skia.Path(); p.moveTo(x - 80 * s, y); p.lineTo(x - 60 * s, y - 170 * s); p.lineTo(x + 60 * s, y - 170 * s); p.lineTo(x + 80 * s, y); p.close()
    fill(c, p, (26, 28, 34), a); stroke(c, p, WHITE, 6, a)
    h = skia.Path(); h.moveTo(x + 64 * s, y - 150 * s); h.quadTo(x + 140 * s, y - 100 * s, x + 74 * s, y - 30 * s); stroke(c, h, WHITE, 6, a)
    stroke(c, line((x - 64 * s, y - 140 * s), (x - 120 * s, y - 180 * s)), WHITE, 6, a)
    if on > 0:
        c.drawCircle(x, y - 30 * s, 9 * s, skia.Paint(AntiAlias=True, Color=col(ORANGE, a * on)))
        for j in range(3):
            ph = (t * 0.8 + j / 3) % 1.0
            c.drawCircle(x - 130 * s + 30 * math.sin(ph * 6), y - 200 * s - 160 * s * ph, (12 + 20 * ph) * s, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.3 * on * a * (1 - ph))))

def charger(c, x, y, a=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 40, y - 80, x + 40, y + 80), 14, 14); stroke(c, p, WHITE, 5, a)
    c.drawCircle(x, y + 50, 8, skia.Paint(AntiAlias=True, Color=col(GREEN, a)))

def room(c, t, a=1.0):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 100), (W + 200, 560 + k * 100)), DIM, 2, 0.08 * a, glow=0, core=False)

def chain_set(c, t, hot=0.0, a=1.0, sx=900, sy=1160):
    """Socket on the wall, strip 1 on the floor, strip 2 plugged into strip 1, three loads plugged in."""
    socket(c, sx, sy, 1.0, a, hot=hot)
    s1 = (720, FL - 40); s2 = (380, FL - 40)
    cable(c, (sx, sy + 40), (s1[0] + 150, s1[1]), a, hot, sag=120)
    strip(c, *s1, w=280, a=a, hot=hot)
    cable(c, (s1[0] - 100, s1[1] - 30), (s2[0] + 140, s2[1]), a, hot, sag=-60)
    strip(c, *s2, w=280, a=a, hot=hot * 0.8)
    return s1, s2

def wall_cut(c, t, hot=0.0, melt=0.0, arc=0.0, a=1.0, thin=True, x0=180, x1=900, y=1100):
    """Cut-away of a wall: plaster, a conduit and the copper wire inside it."""
    w_ = skia.Path(); w_.addRect(skia.Rect.MakeLTRB(-100, y - 260, W + 100, y + 260)); fill(c, w_, (40, 38, 40), a)
    for m in range(6):
        for q in range(6):
            bx = -100 + 220 * q + (110 if m % 2 else 0); by = y - 260 + 86 * m
            stroke(c, line((bx, by), (bx + 210, by)), DIM, 2, 0.3 * a, glow=0)
    ins = lerp_c((230, 230, 230), (80, 60, 40), melt)
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x0 - 40, y - 36, x1 + 40, y + 36), 36, 36); fill(c, tube, (18, 18, 22), a)
    wire_w = 18 if thin else 42
    ip = skia.Path(); ip.addRoundRect(skia.Rect.MakeLTRB(x0, y - wire_w / 2 - 8, x1, y + wire_w / 2 + 8), 14, 14)
    if melt < 0.9: stroke(c, ip, ins, 6, a * (1 - melt), glow=0.2)
    wc = lerp_c((230, 150, 90), (255, 60, 40), hot)
    stroke(c, line((x0, y), (x1, y)), wc, wire_w, a, glow=0.4 + 1.2 * hot)
    if hot > 0: glow_blob(c, (x0 + x1) / 2, y, (x1 - x0) * 0.5, RED, 0.35 * hot * a)
    for j in range(int(10 * melt)):
        q = _R[j]; dx = x0 + (x1 - x0) * q[0]; dy = y + 20 + 60 * ((t * 0.5 + q[1]) % 1.0)
        c.drawCircle(dx, dy, 7, skia.Paint(AntiAlias=True, Color=col((150, 110, 70), a * melt)))
    if arc > 0: spark(c, (x0 + x1) / 2, y, t, arc, a, r=160)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a strip in a strip, all in one wall socket
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.6, 1.8, k), 650, 1380, t=t); room(c, t)
        s1, s2 = chain_set(c, t, hot=0.0)
        a2 = seg(u, 0.2 * d, 0.5 * d)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(s2[0] - 160, s2[1] - 60, s1[0] + 160, s1[1] + 60), 40, 40)
        stroke(c, p, YEL, 5, a2, glow=0.8, dash=(22, 14), phase=-t * 60)
    elif i == 1:                                 # heater, kettle and charger all on together
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.3, 560, 1340, t=t); room(c, t)
        s1, s2 = chain_set(c, t, hot=0.25 * k)
        on = [seg(k, 0.0, 0.3), seg(k, 0.3, 0.6), seg(k, 0.6, 0.9)]
        heater(c, t, on=on[0], x=140); cable(c, (200, FL - 60), (s2[0] - 100, s2[1]), 1.0, sag=40)
        kettle(c, 520, FL - 250, 1.0, t=t, on=on[1])
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(400, FL - 250, 640, FL - 230)); stroke(c, tb, WHITE, 6, 1.0)
        stroke(c, line((420, FL - 230), (420, FL)), WHITE, 5, 1.0); stroke(c, line((620, FL - 230), (620, FL)), WHITE, 5, 1.0)
        cable(c, (520, FL - 240), (s2[0] + 40, s2[1]), 1.0, sag=40)
        charger(c, 760, FL - 280, a=max(0.3, on[2])); cable(c, (760, FL - 200), (s1[0] - 40, s1[1]), 1.0, sag=30)
    elif i == 2:                                 # and inside the wall, a wire is melting
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        wall_cut(c, t, hot=0.6 + 0.4 * k, melt=0.6 * k)
        socket(c, 980, 1100, 1.2, hot=0.6)
        for j in range(4):
            ph = (t * 0.7 + j / 4) % 1.0
            stroke(c, line((300 + 150 * j, 960 - 120 * ph), (310 + 150 * j, 920 - 120 * ph)), HEAT, 6, math.sin(ph * math.pi), glow=1.0)
    elif i == 3:                                 # more current: the wire heats several times more
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        for col_i, (lab, v, colr) in enumerate((("التيار", 1 + k, ELEC), (None, (1 + k) ** 2, HEAT))):
            x = 330 + 420 * col_i; base = 1500; hgt = 140 * v
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 90, base - hgt, x + 90, base), 16, 16)
            fill(c, b, colr, 0.3); stroke(c, b, colr, 6, 1.0, glow=1.0)
            if lab: tx(c, lab, x, base + 80, 60, colr, 1.0, 1, maxw=320)
            else: fire(c, x, base + 120, 70, 90, t)
            tx(c, "×" + ar_num(round(v)), x, base - hgt - 80, 90, colr, seg(u, 0.5 * d, 0.7 * d), 1, maxw=300)
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0
            c.drawCircle(lerp(120, 960, ph), 800, 10, skia.Paint(AntiAlias=True, Color=col(ELEC, math.sin(ph * math.pi))))
        stroke(c, line((120, 800), (960, 800)), lerp_c((230, 150, 90), RED, k), 14, 1.0, glow=0.5 + k)
    elif i == 4:                                 # an old thin wire cannot take it
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        for y, thin, label_ok in ((850, False, True), (1250, True, False)):
            wc = lerp_c((230, 150, 90), RED, k if thin else 0.15 * k)
            stroke(c, line((140, y), (940, y)), wc, 16 if thin else 44, 1.0, glow=0.4 + (1.2 * k if thin else 0.2))
            if thin: glow_blob(c, CX, y, 360, RED, 0.4 * k)
            for j in range(4):
                ph = (t * (2.2 if thin else 1.0) + j / 4) % 1.0
                c.drawCircle(lerp(140, 940, ph), y, 8 if thin else 12, skia.Paint(AntiAlias=True, Color=col(ELEC, 0.9)))
            if label_ok: check(c, 990, y, 45, seg(u, 0.5 * d, 0.7 * d))
            else: xmark(c, 990, y, 45, seg(u, 0.5 * d, 0.7 * d), 1.0, w=10)
    elif i == 5:                                 # the insulation melts and a spark jumps inside the wall
        k = smooth(seg(u, 0.0, 0.6 * d)); ar = seg(u, 0.55 * d, 0.7 * d)
        cam(c, 1.0, CX, 1100, t=t, shake=6 * ar); dark(c)
        wall_cut(c, t, hot=1.0, melt=0.6 + 0.4 * k, arc=ar)
        if ar > 0: fire(c, CX, 1060, 200, 200 * seg(u, 0.65 * d, d), t)
    elif i == 6:                                 # one: never plug a strip into a strip
        cam(c, 1.6, 650, 1320, t=t); room(c, t)
        s1, s2 = chain_set(c, t, hot=0.3)
        xmark(c, (s1[0] + s2[0]) / 2, FL - 170, 60, seg(u, 0.2 * d, 0.45 * d), 1.0, w=14)
        k = smooth(seg(u, 0.5 * d, 0.85 * d))
        stroke(c, line((s1[0] - 100, s1[1] - 30), (s1[0] - 100 - 80 * k, s1[1] - 120 * k)), GREEN, 6, k, glow=0.8)
    elif i == 7:                                 # two: heater and kettle straight into the wall socket
        cam(c, 1.3, CX, 1320, t=t); room(c, t)
        socket(c, 360, 1150); socket(c, 860, 1150)
        heater(c, t, x=240); cable(c, (300, FL - 60), (360, 1190), 1.0, sag=60)
        kettle(c, 760, FL - 250, 1.0, t=t)
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(640, FL - 250, 900, FL - 230)); stroke(c, tb, WHITE, 6, 1.0)
        stroke(c, line((660, FL - 230), (660, FL)), WHITE, 5, 1.0); stroke(c, line((880, FL - 230), (880, FL)), WHITE, 5, 1.0)
        cable(c, (800, FL - 240), (860, 1190), 1.0, sag=-40)
        check(c, 360, 1270, 45, seg(u, 0.2 * d, 0.4 * d)); check(c, 990, 1270, 45, seg(u, 0.4 * d, 0.6 * d))
    elif i == 8:                                 # three: a hot plug or a burning-plastic smell: unplug, call an electrician
        k = smooth(seg(u, 0.45 * d, 0.7 * d))
        cam(c, 1.25, 600, 1300, t=t); room(c, t)
        socket(c, 820, 1150, 1.3, hot=0.8 * (1 - k))
        pl = (lerp(820, 700, k), lerp(1150, 1260, k))
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(pl[0] - 45, pl[1] - 45, pl[0] + 45, pl[1] + 45), 12, 12); fill(c, p, (40, 40, 46)); stroke(c, p, lerp_c(RED, WHITE, k), 6, 1.0)
        cable(c, (pl[0], pl[1] + 45), (400, FL - 20), 1.0, sag=40)
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1.0; sp = skia.Path(); sp.moveTo(760 + 40 * j, 1060)
            for m in range(1, 8): sp.lineTo(760 + 40 * j + 14 * math.sin(m + t * 4), 1060 - 30 * m * (0.5 + ph))
            stroke(c, sp, (170, 160, 140), 5, (1 - k) * math.sin(ph * math.pi), glow=0.4)
        hx = 520
        man(c, hx, t, facing=1, hands=(None, at(hx, 1, 70, -100)) if k < 1 else (None, None))
        ex = lerp(-100, 260, seg(u, 0.55 * d, 0.85 * d))
        man(c, ex, t, facing=1, walk=1.0 if ex < 260 else 0.0, a=0.9)
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(ex - 60, FL - 220, ex + 20, FL - 160)); stroke(c, tb, YEL, 5, 0.9 * seg(u, 0.55 * d, 0.65 * d))
    elif i == 9:                                 # this fire starts where you cannot see it
        k = smooth(seg(u, 0.1 * d, d))
        cam(c, 1.3, 480, 1300, t=t); room(c, t)
        wl = skia.Path(); wl.addRect(skia.Rect.MakeLTRB(WALL, 900, WALL + 60, FL)); fill(c, wl, (40, 38, 40)); stroke(c, wl, WHITE, 6, 1.0)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(WALL, 900, WALL + 60, FL))
        fire(c, WALL + 30, 1350, 70, 380 * k, t); c.restore()
        glow_blob(c, WALL + 30, 1150, 200, ORANGE, 0.3 * k)
        sofa = skia.Path(); sofa.addRoundRect(skia.Rect.MakeLTRB(120, FL - 160, 560, FL - 60), 30, 30); stroke(c, sofa, WHITE, 6, 1.0)
        stroke(c, line((120, FL - 260), (120, FL - 60)), WHITE, 6, 1.0)
        hp = (330, FL - 160 - 10 * 1.6)
        figure(c, hp, 1.6, t, 1.0, facing=1, gaze=-0.4, arm_len=50, knee=(1, 1), feet=((hp[0] + 100, FL), (hp[0] + 110, FL - 4)),
               hands=(point(hp, 1.6, 1, 0, 60, -80), point(hp, 1.6, 1, 0, 70, -70)))
        socket(c, WALL - 30, 1180, 0.8, hot=0.5 * k)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("مشترك في مشترك", -1.0, px=110)
    elif i == 1: C("الدفاية والغلاية والشاحن", 0.0, color=ORANGE, px=90)
    elif i == 2: C("وجوه الحيطة… سلك بيسيح", 0.0, color=RED, px=90)
    elif i == 3: C("السلك يسخن أضعاف", 0.0, color=HEAT, px=104)
    elif i == 4: C("السلك القديم الرفيع ما يستحملش", 0.0, color=RED, px=78)
    elif i == 5: C("شرارة جوه الحيطة", 0.0, color=RED, px=104)
    elif i == 6: step(c, u, 1); C("ما توصّلش مشترك في مشترك", 0.3, color=RED, px=84)
    elif i == 7: step(c, u, 2); C("الدفاية والغلاية في الفيشة", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("افصل… وهات كهربائي", 0.3, color=GREEN, px=96)
    elif i == 9: C("في مكان ما بتشوفوش", 0.0, color=ORANGE, px=100)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.2), "crackle", 0.08), (when(5, 0.55), "crackle", 0.16), (when(5, 0.55), "boom", 0.10), (when(8, 0.5), "click", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s32", cfg=cfg)
