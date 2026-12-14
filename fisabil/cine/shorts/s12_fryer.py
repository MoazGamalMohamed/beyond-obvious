# -*- coding: utf-8 -*-
"""Physics of Danger daily short J12: ice on frozen food flashes to steam under hot oil and throws it out of the pot.
    python fisabil/cine/shorts/s12_fryer.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j04 import fire, glass

SCRIPT = os.path.join(HERE, "films", "shorts", "S12_fryer_boilover.md")
PRE = "FS-P012"; SECTION = {3, 7, 10}
OIL = (255, 190, 60); STEAM = (220, 235, 255); ICE = (170, 230, 255)
TOPY = 1180                                                # worktop
PX = 700                                                   # pot centre on the stove
_R = np.random.default_rng(12).random((60, 4))
def deg(n): return "°" + ar_num(n)


def kitchen(c, t, a=1.0, flame=1.0):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 70), (W + 200, 560 + k * 70)), DIM, 2, 0.10 * a, glow=0, core=False)
    wt_ = skia.Path(); wt_.addRect(skia.Rect.MakeLTRB(430, TOPY, W + 100, FL)); fill(c, wt_, (20, 21, 28), a); stroke(c, wt_, WHITE, 6, a)
    stroke(c, line((430, TOPY + 40), (W + 100, TOPY + 40)), DIM, 3, a, glow=0)
    c.drawCircle(560, TOPY + 120, 22, skia.Paint(AntiAlias=True, Color=col(DIM, a)))       # knob
    burner(c, PX, TOPY, t, flame * a)

def burner(c, x, y, t, a=1.0):
    if a <= 0.01: return
    for j in range(9):
        fx = x - 120 + j * 30; h = 26 + 8 * math.sin(t * 17 + j)
        p = skia.Path(); p.moveTo(fx - 9, y); p.quadTo(fx, y - h * 1.4, fx + 9, y); p.close()
        fill(c, p, CYAN, 0.35 * a); stroke(c, p, CYAN, 3, a, glow=1.0)

def pot(c, x, y, s=1.0, level=0.55, boil=0.0, t=0.0, a=1.0, over=0.0, lid=0.0, mark=0.0):
    """Deep pot standing on (x, y); level = oil fill fraction; boil = bubbling; over = oil foaming over the rim."""
    w, h = 190 * s, 230 * s
    body = skia.Path(); body.addRect(skia.Rect.MakeLTRB(x - w, y - h, x + w, y))
    lv = y - h * level - 60 * s * over
    o = skia.Path(); o.addRect(skia.Rect.MakeLTRB(x - w + 6, max(lv, y - h - 30 * s * over), x + w - 6, y - 4)); fill(c, o, OIL, 0.30 * a)
    stroke(c, wavy_line(x - w + 6, x + w - 6, max(lv, y - h), t, 4 + 10 * boil), OIL, 5, a, glow=0.9)
    for j in range(int(14 * boil)):
        q = _R[j]; ph = (t * (1.2 + q[2]) + q[0]) % 1.0
        c.drawCircle(x - w + 20 + (2 * w - 40) * q[1], lerp(y - 20, lv, ph), (5 + 10 * q[3]) * s, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color=col(YEL, a * (1 - ph))))
    stroke(c, body, WHITE, 8, a)
    for sg in (-1, 1): stroke(c, line((x + sg * w, y - h + 30 * s), (x + sg * (w + 50 * s), y - h + 30 * s)), WHITE, 10, a)
    if over > 0:                                    # oil foaming over the rim and down the sides
        for sg in (-1, 1):
            p = skia.Path(); p.moveTo(x + sg * (w - 30 * s), y - h - 20 * s)
            p.quadTo(x + sg * (w + 30 * s), y - h - 40 * s, x + sg * (w + 14 * s), y - h + (h + 6) * over)
            stroke(c, p, OIL, 16 * s, a * over, glow=1.2)
    if mark > 0:
        my = y - h / 3.0
        stroke(c, line((x - w - 30, my), (x + w + 30, my)), GREEN, 6, mark * a, glow=1.0, dash=(22, 12))
        tx(c, "١/٣", x - w - 110, my, 70, GREEN, mark * a, 1, maxw=160)
    if lid > 0:
        ly = lerp(y - h - 360, y - h - 8, eout(lid))
        l = skia.Path(); l.addArc(skia.Rect.MakeLTRB(x - w - 20, ly - 50, x + w + 20, ly + 50), 180, 180); l.close()
        fill(c, l, (36, 38, 46), a); stroke(c, l, CYAN, 7, a, glow=1.1); stroke(c, line((x - 26, ly - 64), (x + 26, ly - 64)), CYAN, 10, a, glow=0.8)

def wavy_line(x0, x1, y, t, amp):
    p = skia.Path(); p.moveTo(x0, y)
    for k in range(1, 21):
        xx = lerp(x0, x1, k / 20); p.lineTo(xx, y + amp * math.sin(xx * 0.05 + t * 9) * 0.5)
    return p

def chicken(c, x, y, s, t, ang=0.0, ice=1.0, a=1.0, wet=0.0):
    """A drumstick with frost crystals; ice 0..1."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    m = skia.Path(); m.addOval(skia.Rect.MakeLTRB(-70, -55, 60, 55)); fill(c, m, (60, 40, 30), a); stroke(c, m, ORANGE, 6, a, glow=0.6)
    stroke(c, line((55, 0), (130, 0)), WHITE, 16, a, glow=0.3)
    for sg in (-1, 1): c.drawCircle(138, sg * 12, 14, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    if ice > 0:
        for j in range(9):
            q = _R[j + 20]; cx, cy = -55 + 100 * q[0], -40 + 80 * q[1]; r = 8 + 8 * q[2]
            for k in range(3):
                an = k * math.pi / 3
                stroke(c, line((cx - r * math.cos(an), cy - r * math.sin(an)), (cx + r * math.cos(an), cy + r * math.sin(an))), ICE, 3, ice * a, glow=1.0)
    if wet > 0:
        for j in range(4):
            ph = (t * 1.3 + j / 4) % 1.0
            c.drawCircle(-40 + 30 * j, 60 + 90 * ph, 8, skia.Paint(AntiAlias=True, Color=col(CYAN, wet * a * (1 - ph))))
    c.restore()

def tongs(c, p0, p1, a=1.0):
    stroke(c, line(p0, p1), DIM, 8, a, glow=0.2); stroke(c, line((p0[0], p0[1] + 14), (p1[0], p1[1] + 14)), DIM, 8, a, glow=0.2)

def drops(c, x, y, t, k, a=1.0, spread=520, n=26):
    """Hot oil thrown up and out of the pot."""
    for j in range(n):
        q = _R[j]; an = math.radians(-160 + 140 * q[0]); v = spread * (0.5 + 0.6 * q[1])
        ph = clamp(k * (1.0 + 0.4 * q[2]))
        xx = x + v * math.cos(an) * ph; yy = y + v * math.sin(an) * ph + 700 * ph * ph
        c.drawCircle(xx, yy, 9 + 5 * q[3], skia.Paint(AntiAlias=True, Color=col(OIL, a * (1 - seg(ph, 0.8, 1.0)))))
        glow_blob(c, xx, yy, 26, OIL, 0.25 * a)

def thermo(c, x, y, h, frac, label, color, a=1.0):
    tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(x - 34, y - h, x + 34, y), 34, 34); stroke(c, tb, WHITE, 6, a)
    stroke(c, circle(x, y + 30, 54), WHITE, 6, a); c.drawCircle(x, y + 30, 42, skia.Paint(AntiAlias=True, Color=col(color, a)))
    lv = y - (h - 30) * frac
    c.drawRect(skia.Rect.MakeLTRB(x - 18, lv, x + 18, y + 10), skia.Paint(Color=col(color, a)))
    glow_blob(c, x, lv, 60, color, 0.4 * a)
    tx(c, label, x, lv - 70, 84, color, a, 1, maxw=300)


def cook(c, t, x=330, hands=(None, None), lean=0.0, fear=0.0, **kw):
    man(c, x, t, facing=1, lean=lean, fear=fear, arm_len=62, hands=hands, **kw)


def xsec(c, t, k_drop=0.0, k_boil=0.0, k_push=0.0, a=1.0, fire_k=0.0):
    """Big cut-away of the pot: one water drop sinks, boils, and the steam bubble throws the oil up."""
    x, y, w, h = CX, 1560, 380, 620
    lv = y - h * 0.55
    o = skia.Path(); o.addRect(skia.Rect.MakeLTRB(x - w + 8, lv - 40 * k_push, x + w - 8, y - 6)); fill(c, o, OIL, 0.28 * a)
    stroke(c, wavy_line(x - w + 8, x + w - 8, lv - 40 * k_push, t, 6 + 10 * k_push), OIL, 6, a, glow=0.9)
    body = skia.Path(); body.moveTo(x - w, y - h); body.lineTo(x - w, y); body.lineTo(x + w, y); body.lineTo(x + w, y - h); stroke(c, body, WHITE, 9, a)
    burner(c, x, y + 40, t, a)
    if k_boil <= 0:
        dy = lerp(lv - 260, y - 60, ein(k_drop))
        p = skia.Path(); p.moveTo(x, dy - 46); p.cubicTo(x + 30, dy - 6, x + 34, dy + 30, x, dy + 34); p.cubicTo(x - 34, dy + 30, x - 30, dy - 6, x, dy - 46)
        fill(c, p, CYAN, 0.6 * a); stroke(c, p, CYAN, 5, a, glow=1.2)
    else:
        r = lerp(36, 330, eout(k_boil)); by = y - 60 - r * 0.8 * k_boil
        st = skia.Path(); st.addCircle(x, by, r); fill(c, st, STEAM, 0.18 * a); stroke(c, st, STEAM, 6, a, glow=1.2)
        for j in range(10):
            an = j * 0.628 + t; c.drawCircle(x + r * 0.6 * math.cos(an), by + r * 0.6 * math.sin(an), 8, skia.Paint(AntiAlias=True, Color=col(STEAM, 0.7 * a)))
    if k_push > 0:
        drops(c, x, y - h, t, k_push, a, spread=600, n=30)
        for sg in (-1, 1):
            arrow(c, x + sg * 120, lv - 20, x + sg * 220, y - h - 220 * k_push, OIL, 9, a * k_push, head=28)
    if fire_k > 0:
        fire(c, x - 450, y + 30, 150, 420 * fire_k, t, a * fire_k, seed=3)
        fire(c, x + 450, y + 30, 150, 420 * fire_k, t, a * fire_k, seed=11)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # he lowers a frozen drumstick into the hot oil
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, lerp(1.3, 1.45, smooth(seg(u, 0, d))), 600, 1060, t=t)
        kitchen(c, t); pot(c, PX, TOPY, 1.0, 0.55, 0.3, t)
        hd = (lerp(470, 610, k), lerp(820, 880, k))
        tip = (hd[0] + 140, hd[1] + lerp(40, 120, k))
        cook(c, t, hands=((hd[0] - 30, hd[1] + 30), hd), lean=6 * k)
        tongs(c, hd, tip); chicken(c, tip[0] + 10, tip[1] + 50, 0.8, t, ang=80, ice=1.0)
        glow_blob(c, PX, TOPY - 140, 200, ORANGE, 0.15)
    elif i == 1:                                 # the oil boils over; he jumps back
        k = eout(seg(u, 0.05 * d, 0.45 * d)); r = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.3, 600, 1060, shake=6 * (1 - seg(u, 0.4 * d, d)), t=t)
        kitchen(c, t); pot(c, PX, TOPY, 1.0, 0.55, 1.0, t, over=k)
        drops(c, PX, TOPY - 240, t, seg(u, 0.05 * d, 0.9 * d), 1.0, spread=440, n=22)
        x = lerp(330, 210, r)
        cook(c, t, x=x, hands=(at(x, 1, 60, -230), at(x, 1, 76, -200)), lean=-14 * r, fear=1.0, red=0.2)
    elif i == 2:                                 # close-up: it is the ice on it
        k = smooth(seg(u, 0.35 * d, 0.8 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        chicken(c, CX - 60, 1120, lerp(3.2, 3.6, seg(u, 0, d)), t, ang=-12, ice=1.0)
        xmark(c, CX - 80, 1120, 170, seg(u, 0.1 * d, 0.3 * d), 0.9 * (1 - k), w=16)
        ring(c, CX + 20, 1010, lerp(160, 110, k), 1.0, "", CYAN, k)
    elif i == 3:                                 # 180 vs 100 degrees
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        thermo(c, 350, 1500, 760, 0.55 * k, deg(100), CYAN); text(c, "مية بتغلي", 350, 1660, 54, CYAN, 1.0, maxw=300)
        thermo(c, 730, 1500, 760, 0.98 * k, deg(180), OIL); text(c, "زيت", 730, 1660, 54, OIL, 1.0, maxw=300)
        stroke(c, line((300, 1500 - 730 * 0.55), (780, 1500 - 730 * 0.55)), CYAN, 4, k, glow=0.6, dash=(16, 12))
    elif i == 4:                                 # the drop sinks under the oil and boils at once
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        kd = seg(u, 0.05 * d, 0.55 * d); kb = seg(u, 0.62 * d, d)
        xsec(c, t, k_drop=kd, k_boil=0.25 * kb)
    elif i == 5:                                 # x1700
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = eout(seg(u, 0.15 * d, 0.75 * d))
        p = skia.Path(); x, y = 230, 1300
        p.moveTo(x, y - 46); p.cubicTo(x + 30, y - 6, x + 34, y + 30, x, y + 34); p.cubicTo(x - 34, y + 30, x - 30, y - 6, x, y - 46)
        fill(c, p, CYAN, 0.6); stroke(c, p, CYAN, 5, 1.0, glow=1.2)
        r = lerp(30, 360, k); st = skia.Path(); st.addCircle(660, 1300 - r * 0.4, r)
        fill(c, st, STEAM, 0.16); stroke(c, st, STEAM, 7, 1.0, glow=1.3)
        tx(c, "×" + ar_num(1700), 660, 1300 - r * 0.4, 150, WHITE, seg(u, 0.5 * d, 0.7 * d), back(seg(u, 0.5 * d, 0.8 * d)), maxw=700)
    elif i == 6:                                 # the steam throws the oil up; oil on the flame ignites
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        kp = seg(u, 0.0, 0.5 * d); kf = smooth(seg(u, 0.5 * d, 0.85 * d))
        xsec(c, t, k_boil=1.0, k_push=kp, fire_k=kf)
    elif i == 7:                                 # one: pat it dry / let it thaw
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        k = smooth(seg(u, 0.2 * d, 0.75 * d))
        pl = skia.Path(); pl.addOval(skia.Rect.MakeLTRB(200, 1290, 880, 1390)); stroke(c, pl, WHITE, 6, 1.0)
        chicken(c, CX - 30, 1260, 2.4, t, ang=-8, ice=1 - k, wet=0.6 * (1 - k))
        tw = (lerp(820, 380, seg(u, 0.2 * d, 0.45 * d)) if u < 0.45 * d else lerp(380, 700, seg(u, 0.45 * d, 0.75 * d)), 1130)
        forearm(c, (tw[0] + 520, 560), tw, 1.5)
        pp = skia.Path(); pp.addRoundRect(skia.Rect.MakeLTRB(tw[0] - 130, tw[1] + 20, tw[0] + 110, tw[1] + 100), 14, 14); fill(c, pp, (230, 230, 235), 0.85); stroke(c, pp, WHITE, 4, 1.0)
        check(c, 260, 1060, 80, seg(u, 0.8 * d, d))
    elif i == 8:                                 # two: lower it slowly, pot at most a third full
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.3, 600, 1060, t=t)
        kitchen(c, t); pot(c, PX, TOPY, 1.0, 0.33, 0.2, t, mark=seg(u, 0.4 * d, 0.6 * d))
        hd = (590, lerp(780, 860, k)); tip = (730, lerp(860, 1010, k))
        cook(c, t, hands=((hd[0] - 30, hd[1] + 30), hd), lean=6)
        tongs(c, hd, tip); chicken(c, tip[0] + 10, tip[1] + 50, 0.8, t, ang=80, ice=0.0)
        arrow(c, 900, 880, 900, 1010, GREEN, 8, seg(u, 0.1 * d, 0.3 * d), head=24)
    elif i == 9:                                 # three: it caught fire: heat off, lid on, never water
        w1 = 0.35 * d; w2 = 0.7 * d
        cam(c, 1.3, 600, 1060, t=t)
        kitchen(c, t, flame=1 - seg(u, 0.1 * d, w1))
        lid = smooth(seg(u, w1, w2))
        fire(c, PX, TOPY - 230, 300, 340 * (1 - lid), t, 1.0, seed=5)
        if u < w1:
            kn = (560, TOPY + 120)
            cook(c, t, hands=(None, (kn[0] - 10, kn[1] - 6)), lean=20, fear=0.4)
            pot(c, PX, TOPY, 1.0, 0.33, 0.4, t)
        else:
            hd = (lerp(600, 690, lid), lerp(700, TOPY - 290, lid))
            cook(c, t, hands=((hd[0] - 60, hd[1]), hd), lean=10, fear=0.3)
            pot(c, PX, TOPY, 1.0, 0.33, 0.4 * (1 - lid), t, lid=lid)
        if u > w2:
            glass(c, 900, 1000, 0.8, t); xmark(c, 900, 940, 90, seg(u, w2, w2 + 0.3), 1.0, w=12)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("فراخ متلجة… في زيت مغلي", -1.0, px=88)
    elif i == 1: C("الزيت فار برّه الحلة", 0.0, color=RED, px=96)
    elif i == 2: C("السبب: نقطة التلج", 0.0, color=CYAN, px=100)
    elif i == 3: C("أكتر من " + deg(100) + " بكتير", 0.0, color=YEL, px=100)
    elif i == 4: C("تنزل تحت… وتغلي فورا", 0.0, color=CYAN, px=96)
    elif i == 5: C("بخار أكبر ١٧٠٠ مرة", 0.0, color=WHITE, px=96)
    elif i == 6: C("بيزق الزيت… وبيولع", 0.0, color=RED, px=100)
    elif i == 7: step(c, u, 1); C("نشف الأكل كويس", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 2); C("بالراحة… وتلت الحلة بس", 0.3, color=GREEN, px=88)
    elif i == 9: step(c, u, 3); C("اقفل النار وغطيه… مش مية", 0.3, color=YEL, px=84)


def cfg():
    return cfg_default("urgent", sfx=[(when(0, 0.8), "crackle", 0.10), (when(1, 0.05), "boom", 0.12), (when(1, 0.1), "crackle", 0.14),
                                      (when(4, 0.5), "drop", 0.14), (when(4, 0.65), "crackle", 0.08), (when(5, 0.5), "rise", 0.10),
                                      (when(6, 0.05), "boom", 0.10), (when(6, 0.5), "whoosh", 0.12), (when(9, 0.15), "click", 0.12),
                                      (when(9, 0.6), "click", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s12", cfg=cfg)
