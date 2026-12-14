# -*- coding: utf-8 -*-
"""Physics of Danger daily short J13: mixing two cleaners makes chlorine gas. 9:16, neon, acted out.
    python fisabil/cine/shorts/s13_cleaners.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403  (engine, rig, colours, helpers)
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S13_mixing_cleaners.md")
PRE = "FS-P013"; SECTION = {3, 7, 10}
GAS = (200, 232, 90)                                       # chlorine: yellow-green
BLEACH, ACID = (120, 200, 255), (255, 200, 60)
DOOR = (40, 320)                                           # door x range (left wall)
WIN = (400, 640, 900, 1100)                                 # window x0 x1 y0 y1
BUCKET = (620, FL)
_R = np.random.default_rng(13).random((60, 4))


def bathroom(c, t, door=0.0, win=0.0, a=1.0):
    dark(c)
    for k in range(12): stroke(c, line((-200, 560 + k * 80), (W + 200, 560 + k * 80)), DIM, 2, 0.12 * a, glow=0, core=False)
    for k in range(16): stroke(c, line((-200 + k * 90, 560), (-200 + k * 90, FL)), DIM, 2, 0.12 * a, glow=0, core=False)
    floor(c, FL, a)
    d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(DOOR[0], FL - 640, DOOR[1], FL)); stroke(c, d, WHITE, 6, a)
    if door > 0:
        dw = (DOOR[1] - DOOR[0]) * (1 - 0.85 * door)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(DOOR[0], FL - 640, DOOR[0] + dw, FL)); fill(c, p, (24, 25, 32), a); stroke(c, p, WHITE, 6, a)
        c.drawRect(skia.Rect.MakeLTRB(DOOR[0] + dw, FL - 640, DOOR[1], FL), skia.Paint(Color=col(GREEN, 0.10 * door * a)))
    else:
        c.drawCircle(DOOR[1] - 40, FL - 320, 10, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    x0, x1, y0, y1 = WIN
    wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); fill(c, wp, (14, 20, 34), a); stroke(c, wp, WHITE, 6, a)
    hw = (x1 - x0) / 2 * (1 - 0.9 * win)
    for sg, xx in ((1, x0), (-1, x1)):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(min(xx, xx + sg * hw), y0, max(xx, xx + sg * hw), y1)); fill(c, p, CYAN, 0.08 * a); stroke(c, p, CYAN, 4, 0.8 * a, glow=0.6)
    # toilet on the right
    tl = skia.Path(); tl.moveTo(830, FL); tl.lineTo(850, FL - 160); tl.lineTo(1040, FL - 160); tl.lineTo(1010, FL); tl.close(); stroke(c, tl, WHITE, 6, a)
    tk = skia.Path(); tk.addRect(skia.Rect.MakeLTRB(960, FL - 380, 1060, FL - 160)); stroke(c, tk, WHITE, 6, a)
    bucket(c, *BUCKET, a=a)

def bucket(c, x, y, a=1.0, fillk=0.6, color=None):
    p = skia.Path(); p.moveTo(x - 90, y - 150); p.lineTo(x - 70, y); p.lineTo(x + 70, y); p.lineTo(x + 90, y - 150)
    if fillk > 0:
        q = skia.Path(); q.moveTo(x - 86, y - 150 * fillk); q.lineTo(x - 70, y); q.lineTo(x + 70, y); q.lineTo(x + 86, y - 150 * fillk); q.close()
        fill(c, q, color or GAS, 0.25 * a)
    stroke(c, p, WHITE, 6, a)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - 90, y - 230, x + 90, y - 70), 200, 140); stroke(c, arc, DIM, 4, a)

def bottle(c, x, y, s, color, label, tilt=0.0, a=1.0):
    """A cleaner bottle standing on (x, y), tilted about its base centre."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-50, -190, 50, 0), 16, 16); fill(c, b, (20, 22, 30), a); stroke(c, b, color, 6, a, glow=0.8)
    n = skia.Path(); n.addRect(skia.Rect.MakeLTRB(-18, -240, 18, -190)); stroke(c, n, color, 5, a)
    text(c, label, 0, -95, 34, color, a, maxw=90)
    c.restore()

def held_bottle(c, cx, cy, s, color, label, tilt=0.0, a=1.0):
    """The same bottle, turned about its middle (where a hand holds it). Returns (spout, middle, lower grip)."""
    bottle(c, cx, cy + 95 * s, s, color, label, a=a) if tilt == 0 else None
    if tilt != 0:
        c.save(); c.translate(cx, cy); c.rotate(tilt); c.translate(0, 95 * s); c.scale(s, s)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-50, -190, 50, 0), 16, 16); fill(c, b, (20, 22, 30), a); stroke(c, b, color, 6, a, glow=0.8)
        n = skia.Path(); n.addRect(skia.Rect.MakeLTRB(-18, -240, 18, -190)); stroke(c, n, color, 5, a)
        text(c, label, 0, -95, 34, color, a, maxw=90)
        c.restore()
    r = math.radians(tilt)
    P = lambda lx, ly: (cx + lx * math.cos(r) - ly * math.sin(r), cy + lx * math.sin(r) + ly * math.cos(r))
    return P(0, -145 * s), P(0, 0), P(0, 70 * s)

def pour(c, x0, y0, y1, t, color, k, a=1.0):
    """Liquid leaving the spout at (x0, y0) and falling under gravity onto the surface y1. k 0..1 = how far the
    first of it has fallen; the stream narrows as it speeds up and splashes where it lands."""
    if k <= 0 or a <= 0: return
    vx = 15.0                                               # a little forward speed from the tipped bottle
    yend = lerp(y0, y1, k)
    p = skia.Path(); p.moveTo(x0, y0); n = 14
    fall = lambda y: (y - y0) / max(1.0, y1 - y0)
    for m in range(1, n + 1):
        y = lerp(y0, yend, m / n); p.lineTo(x0 + vx * math.sqrt(fall(y)) + 2 * math.sin(t * 20 + m), y)
    stroke(c, p, color, 11, a, glow=1.0)
    stroke(c, p, WHITE, 3, 0.5 * a, glow=0.0)
    if k >= 1.0:
        xs = x0 + vx
        for j in range(5):
            ph = (t * 2.2 + j * 0.2) % 1.0; ang = math.radians(-150 + 30 * j)
            c.drawCircle(xs + 60 * ph * math.cos(ang), y1 + 60 * ph * math.sin(ang) + 120 * ph * ph, 5, skia.Paint(AntiAlias=True, Color=col(color, a * (1 - ph))))
        for j in range(2):
            ph = (t * 1.3 + j * 0.5) % 1.0
            c.drawOval(skia.Rect.MakeLTRB(xs - 70 * ph, y1 - 10 * ph, xs + 70 * ph, y1 + 10 * ph), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=col(color, a * (1 - ph))))

def gas(c, t, k, x=BUCKET[0], y=BUCKET[1] - 150, a=1.0, top=None):
    """Chlorine rising from (x, y) and spreading; k 0..1 = how much has come out."""
    if k <= 0: return
    top = (y - 900 * k) if top is None else top
    for j in range(30):
        q = _R[j]; ph = (t * 0.25 + q[0]) % 1.0
        yy = lerp(y, top, ph); xx = x + (q[1] - 0.5) * (120 + 900 * ph) + 30 * math.sin(t + j)
        r = 70 + 140 * q[2] * (0.4 + ph)
        c.drawCircle(xx, yy, r, skia.Paint(AntiAlias=True, Color=col(GAS, 0.09 * k * a * math.sin(ph * math.pi)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
    for j in range(8):
        q = _R[j + 30]; ph = (t * 0.5 + q[0]) % 1.0; xx = x - 120 + 240 * q[1]; yy = y - 500 * ph * k
        p = skia.Path(); p.moveTo(xx, yy)
        for m in range(1, 5): p.lineTo(xx + m * 16, yy - 10 * math.sin(m * 1.8 + t * 3))
        stroke(c, p, GAS, 4, k * a * math.sin(ph * math.pi), glow=0.8, core=False)

def tears(c, x, y, t, a=1.0):
    for j in range(2):
        ph = (t * 1.2 + j * 0.5) % 1.0
        c.drawCircle(x + 14 * j, y + 120 * ph, 7, skia.Paint(AntiAlias=True, Color=col(CYAN, a * (1 - ph))))

def cl2(c, x, y, s, a=1.0):
    for dx in (-22, 22): c.drawCircle(x + dx * s, y, 24 * s, skia.Paint(AntiAlias=True, Color=col(GAS, 0.9 * a)))
    text(c, "Cl", x - 22 * s, y + 2, 20 * s, (20, 30, 10), a, maxw=60 * s); text(c, "Cl", x + 22 * s, y + 2, 20 * s, (20, 30, 10), a, maxw=60 * s)

def lungs(c, cx, cy, s, burn=0.0, a=1.0):
    for sg in (-1, 1):
        p = skia.Path(); p.moveTo(cx + sg * 14 * s, cy - 90 * s)
        p.cubicTo(cx + sg * 120 * s, cy - 110 * s, cx + sg * 140 * s, cy + 80 * s, cx + sg * 90 * s, cy + 110 * s)
        p.cubicTo(cx + sg * 40 * s, cy + 120 * s, cx + sg * 20 * s, cy + 40 * s, cx + sg * 14 * s, cy - 90 * s); p.close()
        fill(c, p, RED if burn > 0.5 else (255, 160, 170), (0.15 + 0.35 * burn) * a); stroke(c, p, (255, 150, 160), 6, a, glow=0.6 + burn)
    stroke(c, line((cx, cy - 200 * s), (cx, cy - 90 * s)), (255, 150, 160), 8, a)
    if burn > 0: glow_blob(c, cx, cy, 200 * s, RED, 0.4 * burn * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # he pours bleach into the bucket that already has the other cleaner
        k = smooth(seg(u, 0.15 * d, 0.5 * d)); g = seg(u, 0.6 * d, d)
        cam(c, lerp(1.5, 1.35, smooth(seg(u, 0, d))), 560, 1250, t=t)
        bathroom(c, t); gas(c, t, 0.4 * g)
        bottle(c, 820, FL, 0.9, ACID, "حمض")
        tl = 125 * k                                              # the bleach bottle in his hands, tipped over the bucket
        cx_, cy_ = lerp(470, 555, k), lerp(FL - 300, FL - 300, k)
        man(c, 320, t, facing=1, lean=10 * k, gaze=0.6, arm_len=60, parts="back",
            hands=((cx_, cy_), None))
        sp, mid, low = held_bottle(c, cx_, cy_, 0.9, BLEACH, "كلور", tilt=tl)
        man(c, 320, t, facing=1, lean=10 * k, gaze=0.6, arm_len=60, parts="front", hands=(None, low))
        pour(c, sp[0], sp[1], BUCKET[1] - 90, t, BLEACH, seg(u, 0.42 * d, 0.55 * d), 1 - g)
    elif i == 1:                                 # the smell hits: hand to the mouth, eyes streaming
        cam(c, lerp(2.3, 2.5, seg(u, 0, d)), 470, 1040, t=t)
        bathroom(c, t); gas(c, t, 0.8)
        h = hip(440); mo = point(h, PS, 1, -8, *MOUTH)
        man(c, 440, t, facing=1, lean=-8, head_tilt=-6, fear=0.9, red=0.35, eyes=0.35, hands=(None, (mo[0] - 4, mo[1] + 18)))
        e = point(h, PS, 1, -8, 22, -186); tears(c, e[0], e[1], t)
    elif i == 2:                                 # the gas spreads; he backs away
        k = smooth(seg(u, 0, d))
        cam(c, lerp(1.35, 1.25, k), 520, 1200, t=t)
        bathroom(c, t); gas(c, t, 0.6 + 0.4 * k)
        x = lerp(440, 300, k)
        man(c, x, t, facing=1, fear=1.0, red=0.3, walk=0.6 * (k < 1), hands=((x + 70, 1160), at(x, 1, 40, -150)))
    elif i == 3:                                 # bleach + acid
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        bottle(c, lerp(200, 420, k), 1180, 1.4, BLEACH, "كلور", tilt=lerp(0, 40, k))
        bottle(c, lerp(880, 660, k), 1180, 1.4, ACID, "حمض", tilt=lerp(0, -40, k))
        text(c, "+", CX, 1050, 120, WHITE, 1 - k, maxw=200)
        if k > 0.9: glow_blob(c, CX, 1100, 260, GAS, 0.5 * seg(u, 0.7 * d, d))
    elif i == 4:                                 # chlorine gas bubbles out of the mix
        cam(c, 1.0, CX, 960, t=t); dark(c)
        bk = skia.Path(); bk.moveTo(CX - 200, 1100); bk.lineTo(CX - 170, 1500); bk.lineTo(CX + 170, 1500); bk.lineTo(CX + 200, 1100)
        lq = skia.Path(); lq.moveTo(CX - 190, 1260); lq.lineTo(CX - 170, 1500); lq.lineTo(CX + 170, 1500); lq.lineTo(CX + 190, 1260); lq.close()
        fill(c, lq, GAS, 0.25); stroke(c, bk, WHITE, 7, 1.0)
        bubbles(c, CX, 1460, t, n=14, rise=220, spread=150, sp=1.6)
        for j in range(7):
            ph = (t * 0.35 + j / 7) % 1.0
            cl2(c, CX + 260 * math.sin(j * 2.3 + ph * 2), lerp(1220, 520, ph), 1.6, math.sin(ph * math.pi))
    elif i == 5:                                 # it gets into your lungs and turns to acid inside
        cam(c, 1.0, CX, 960, t=t); dark(c)
        s = 4.2; hp = (CX, 1480)
        figure(c, hp, s, t, 0.25, facing=0, glow=False)
        cx, cy = CX, hp[1] - 80 * s
        burn = smooth(seg(u, 0.55 * d, 0.9 * d))
        lungs(c, cx, cy, 2.0, burn)
        for j in range(10):
            ph = (t * 0.6 + j / 10) % 1.0; m = (cx + 20, hp[1] - 160 * s)
            yy = lerp(m[1] - 120, cy + 60, ph); xx = cx + (j % 2 * 2 - 1) * 90 * seg(ph, 0.5, 1.0)
            c.drawCircle(xx, yy, 12, skia.Paint(AntiAlias=True, Color=col(GAS, 0.9 * (1 - burn * seg(ph, 0.6, 1.0)))))
        if burn > 0: tx(c, "حمض", cx + 370, cy - 220, 90, RED, burn, burn, maxw=300)
    elif i == 6:                                 # a closed bathroom fills up
        k = seg(u, 0, d)
        cam(c, 1.25, CX, 1180, t=t)
        bathroom(c, t)
        lv = lerp(FL - 100, FL - 700, k)
        c.drawRect(skia.Rect.MakeLTRB(-100, lv, W + 100, FL), skia.Paint(Color=col(GAS, 0.18)))
        stroke(c, line((-100, lv), (W + 100, lv)), GAS, 5, 0.9, glow=1.0, dash=(20, 14), phase=t * 40)
        arrow(c, 980, FL - 80, 980, lv + 40, GAS, 8, 1.0, head=26)
        for xx, yy in ((DOOR[1] - 30, FL - 470), ((WIN[0] + WIN[1]) / 2, WIN[2] - 40)): xmark(c, xx, yy, 34, 1.0, 0.8, w=8)
    elif i == 7:                                 # one: never mix; one cleaner, then rinse
        cam(c, 1.0, CX, 960, t=t); dark(c)
        wb = wt(7, "واحد", 1.6) + 0.9
        if u < wb + 0.6:
            bottle(c, 380, 1200, 1.3, BLEACH, "كلور", tilt=30); bottle(c, 700, 1200, 1.3, ACID, "حمض", tilt=-30)
            xmark(c, CX, 1050, 200, seg(u, 0.3, 0.6), 1.0, w=22)
        else:
            v = u - wb - 0.6
            bucket(c, 640, 1500, fillk=0.5, color=CYAN); bottle(c, 320, 1500, 1.2, BLEACH, "كلور")
            stroke(c, line((640, 900), (640, 980), (720, 980)), WHITE, 9, 1.0)
            for j in range(8):
                ph = (t * 3 + j / 8) % 1.0
                c.drawCircle(720, 990 + 360 * ph, 7, skia.Paint(AntiAlias=True, Color=col(CYAN, seg(v, 0, 0.3))))
            check(c, 900, 1100, 70, seg(v, 0.4, 0.8))
    elif i == 8:                                 # two: out at once, opening the window on the way
        wa = 0.45 * d; k = smooth(seg(u, 0.05 * d, wa)); w = smooth(seg(u, wa, d - 0.2))
        cam(c, 1.3, 480, 1200, t=t)
        bathroom(c, t, door=1.0, win=k); gas(c, t, 0.7 * (1 - 0.4 * w))
        if u < wa:
            x0, x1, y0, y1 = WIN; hw = (x1 - x0) / 2 * (1 - 0.9 * k)
            man(c, 520, t, facing=1, fear=0.6, arm_len=64, hands=((x0 + hw - 6, 1010), (x1 - hw + 6, 1010)))
        else:
            x = lerp(520, 80, w)
            man(c, x, t, a=clamp((x - 40) / 80), facing=-1, gaze=-1, fear=0.5, walk=1.0, hands=(None, at(x, -1, 40, -150)))
            for j in range(5):
                ph = (t * 0.8 + j / 5) % 1.0
                arrow(c, 660 - 220 * ph, 940 + 40 * j, 600 - 220 * ph, 940 + 40 * j, CYAN, 6, math.sin(ph * math.pi))
    elif i == 9:                                 # three: hard breathing or a cough that won't stop: emergency
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 1.25, CX, 1200, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        hd = skia.Path(); hd.addRect(skia.Rect.MakeLTRB(640, FL - 560, 1000, FL)); stroke(c, hd, WHITE, 7, 1.0)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(740, FL - 330, 900, FL)); fill(c, dr, (22, 30, 26)); stroke(c, dr, GREEN, 5, 1.0, glow=0.8)
        stroke(c, line((820, FL - 530), (820, FL - 430)), RED, 22, 1.0, glow=1.0); stroke(c, line((770, FL - 480), (870, FL - 480)), RED, 22, 1.0, glow=1.0)
        text(c, "طوارئ", 820, FL - 395, 56, WHITE, 1.0, maxw=300)
        x = lerp(150, 640, k); cough = 0.5 + 0.5 * math.sin(t * 9)
        man(c, x, t, facing=1, lean=8 + 6 * cough, gaze=1, fear=0.5, red=0.2, walk=1.0 * (k < 1),
            hands=(at(x, 1, 36, -84, lean=8), at(x, 1, 40, -156, lean=8)))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    # ---------------- words (on screen, no vowel marks)
    if i == 0: C("كلور… على منظف تاني", -1.0)
    elif i == 1: C("ريحة تخنق… وعينك بتدمع", 0.0, color=GAS)
    elif i == 2: C("غاز سام… بإيدك", 0.0, color=RED, px=104)
    elif i == 3: C("كلور + حمض", 0.0, color=YEL, px=110)
    elif i == 4: C("غاز الكلور", 0.0, color=GAS, px=120)
    elif i == 5: C("بيتحول في رئتك لحمض", 0.0, color=RED)
    elif i == 6: C("حمام مقفول… بيتجمع بسرعة", 0.0, px=84)
    elif i == 7: step(c, u, 1); C("ما تخلطش منظفين", 0.3, color=RED, px=96)
    elif i == 8: step(c, u, 2); C("اطلع… وافتح الشباك", 0.3, color=GREEN, px=96)
    elif i == 9: step(c, u, 3); C("النفس تقيل؟ الطوارئ", 0.3, color=YEL, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.6), "drop", 0.10), (when(1, 0.1), "rise", 0.08), (when(4, 0.2), "crackle", 0.06),
                                      (when(5, 0.6), "boom", 0.08), (when(8, 0.1), "click", 0.12), (when(9, 0.4), "alarm", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s13", cfg=cfg)
