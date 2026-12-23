# -*- coding: utf-8 -*-
"""Physics of Danger daily short J10 (9:16 short of film J10): opening a pressure cooker while it is still under pressure. Inside, the water sits
near 120 C without boiling because the pressure is high; open the lid and the pressure falls at once, the hot water
flashes to steam and throws the boiling food out.
Rules: turn off and let the pressure fall by itself, vent with the valve pointed away from you, open only when the valve
pin has dropped (never force the lid), fill no more than two thirds.
    python fisabil/cine/shorts/s10_pressure.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s48_microwave import wisp, lerp_col

# Dec 23 fix: the worktop used to sit at the cook's shoulder and the cooker was ~1 m tall, so every reach to the lid
# went up across his face. Worktop now at his waist and a cooker of believable size.
TOPY = 1300                                                 # worktop (cook's waist)
KS = 0.6                                                    # pressure cooker size on that worktop

def counter(c, a=1.0):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 70), (W + 200, 560 + k * 70)), DIM, 2, 0.10 * a, glow=0, core=False)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(380, TOPY, W + 100, FL)); fill(c, p, (20, 21, 28), a); stroke(c, p, WHITE, 6, a)
    stroke(c, line((380, TOPY + 40), (W + 100, TOPY + 40)), DIM, 3, a, glow=0)

SCRIPT = os.path.join(HERE, "films", "shorts", "S10_pressure_cooker.md")
PRE = "FS-P010"; SECTION = {3, 6, 10}
PX = 660                                                    # pot centre on the stove
FOOD = (230, 150, 60)
_R = np.random.default_rng(62).random((120, 4))


def burner(c, x, y, t, s=1.0, on=1.0, a=1.0):
    """Gas ring under the pot: a row of small blue flames, on = 0..1 flame height."""
    stroke(c, line((x - 190 * s, y + 6), (x + 190 * s, y + 6)), DIM, 8, a, glow=0)
    if on < 0.02: return
    for j in range(9):
        fx = x + (-160 + 40 * j) * s; h = on * s * (34 + 10 * math.sin(t * 17 + j * 1.7))
        p = skia.Path(); p.moveTo(fx - 9, y); p.quadTo(fx - 6, y - h * 0.6, fx, y - h); p.quadTo(fx + 6, y - h * 0.6, fx + 9, y); p.close()
        fill(c, p, CYAN, 0.55 * a); stroke(c, p, CYAN, 3, a, glow=1.0)


def knob(c, x, y, on, a=1.0):
    """Stove knob on the worktop front; on = 1 points up (lit), 0 turned a quarter to the right (off)."""
    stroke(c, circle(x, y, 30), WHITE, 6, a)
    an = math.radians(-90 + 90 * (1 - on))
    stroke(c, line((x, y), (x + 24 * math.cos(an), y + 24 * math.sin(an))), YEL if on > 0.5 else WHITE, 7, a, glow=0.6)


def pot(c, x, y, t, s=1.0, lid=0.0, pin=1.0, shake=0.0, hot=0.0, a=1.0, steam=0.0):
    """Pressure cooker standing on (x, y) (bottom centre). lid = 0 locked .. 1 lifted off and tilted; pin = valve
    pin up (pressurised) .. 0 dropped; hot glows the body red; steam = jet from the valve (0..1)."""
    sx = math.sin(t * 60) * shake * 5
    c.save(); c.translate(x + sx, y); c.scale(s, s)
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(-190, -250, 190, 0), 26, 26)
    fill(c, body, lerp_col((30, 31, 40), (70, 24, 24), hot), a); stroke(c, body, lerp_col(WHITE, RED, hot), 8, a, glow=0.6 + hot)
    stroke(c, line((-190, -205), (190, -205)), DIM, 4, a, glow=0)
    h = skia.Path(); h.addRoundRect(skia.Rect.MakeLTRB(-268, -236, -190, -214), 10, 10); fill(c, h, (40, 42, 54), a); stroke(c, h, WHITE, 5, a)
    c.save()
    k = smooth(clamp(lid)); c.translate(0, -250 - 90 * k); c.rotate(-24 * k)
    lp = skia.Path(); lp.moveTo(-200, 0); lp.cubicTo(-170, -64, 170, -64, 200, 0); lp.close()
    fill(c, lp, (40, 42, 54), a); stroke(c, lp, WHITE, 8, a)
    hl = skia.Path(); hl.addRoundRect(skia.Rect.MakeLTRB(150, -34, 330, -10), 12, 12); fill(c, hl, (26, 27, 36), a); stroke(c, hl, WHITE, 6, a)
    stroke(c, line((0, -48), (0, -70)), WHITE, 12, a)                      # valve stem
    wt = skia.Path(); wt.addRoundRect(skia.Rect.MakeLTRB(-22, -96, 22, -70), 8, 8); fill(c, wt, (26, 27, 36), a); stroke(c, wt, WHITE, 5, a)
    pc = lerp_col(GREEN, RED, pin)                                         # pressure pin beside the valve
    stroke(c, line((-70, -46), (-70, -46 - 34 * pin)), pc, 9, a, glow=1.0)
    c.restore()
    c.restore()
    if steam > 0.01: jet(c, x + sx, y - (250 + 96) * s, t, steam, s)


def jet(c, x, y, t, k, s=1.0, ang=-90.0, L=360):
    """Steam jet leaving the valve along ang (degrees)."""
    for j in range(14):
        ph = (t * 1.8 + j / 14) % 1.0; r = L * s * ph
        an = math.radians(ang + 14 * (_R[j][0] - 0.5) * (0.3 + ph))
        glow_blob(c, x + r * math.cos(an), y + r * math.sin(an), (18 + 70 * ph) * s, WHITE, 0.5 * k * (1 - ph))


def splash(c, x, y, k, a=1.0, aim=(-1.0, -1.0), n=40, sp=900):
    """Boiling food and water thrown out of the open pot at (x, y); k = time (s) since the lid came off."""
    if k <= 0.0: return
    for j in range(n):
        q = _R[j]
        vx = sp * (aim[0] * (0.35 + 0.65 * q[0]) + 0.35 * (q[1] - 0.5)); vy = sp * aim[1] * (0.6 + 0.6 * q[2])
        px, py = x + vx * k, y + vy * k + 0.5 * 2400 * k * k                # falls under gravity
        r = 9 + 12 * q[3]
        colr = FOOD if j % 3 else WHITE
        c.drawCircle(px, py, r, skia.Paint(AntiAlias=True, Color=col(colr, 0.9 * a)))
        glow_blob(c, px, py, 2.4 * r, colr, 0.25 * a)
    glow_blob(c, x, y - 120, 260 * min(1, 3 * k), WHITE, 0.4 * a * max(0, 1 - k))


def xsec(c, cx, cy, t, press=1.0, flash=0.0, a=1.0, temp=1.0):
    """Cut-away of the cooker: water 2/3 full with food, dots = water molecules held liquid by the pressure (red arrows
    pressing down from the lid). flash = 0..1 the water turning to steam all at once and blasting up."""
    L, R, T, B = cx - 300, cx + 300, cy - 360, cy + 340
    wall = skia.Path(); wall.moveTo(L, T); wall.lineTo(L, B); wall.lineTo(R, B); wall.lineTo(R, T)
    lvl = B - (B - T) * 2 / 3
    wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(L, lvl + 60 * flash, R, B)); fill(c, wp, CYAN, (0.16 - 0.1 * flash) * a)
    for j in range(5):
        q = _R[80 + j]; fx = L + 70 + 110 * j; fy = B - 70 - 120 * q[0] - 600 * flash * flash * (0.6 + 0.4 * q[1])
        fp = skia.Path(); fp.addRoundRect(skia.Rect.MakeLTRB(fx - 34, fy - 26, fx + 34, fy + 26), 14, 14)
        fill(c, fp, FOOD, 0.85 * a); stroke(c, fp, WHITE, 3, a, glow=0)
    for j in range(46):
        q = _R[j]; bx = L + 30 + (R - L - 60) * q[0]; by = lvl + 30 + (B - lvl - 60) * q[1]
        amp = 10 + 8 * temp
        x = bx + amp * math.sin(t * (13 + 7 * q[2]) + j); y = by + amp * math.cos(t * (12 + 8 * q[3]) + 2 * j)
        y -= (by - T + 300) * eout(flash) * (0.5 + 0.5 * q[2])
        if flash > 0.02: glow_blob(c, x, y, 18 + 40 * flash, WHITE, 0.45 * flash * a)
        c.drawCircle(x, y, 9, skia.Paint(AntiAlias=True, Color=col(lerp_col(CYAN, WHITE, flash), 0.9 * a)))
    stroke(c, wall, WHITE, 10, a)
    if press > 0.02:
        lp = skia.Path(); lp.moveTo(L - 20, T); lp.cubicTo(L + 40, T - 90, R - 40, T - 90, R + 20, T)
        stroke(c, lp, WHITE, 10, press * a)
        for j in range(5):
            ax = L + 80 + 110 * j; ph = (t * 1.4 + j * 0.2) % 1.0
            arrow(c, ax, T + 30 + 40 * ph, ax, T + 110 + 40 * ph, RED, 7, press * a, head=18)
    therm(c, R + 110, cy + 60, temp, a)


def therm(c, x, y, k, a=1.0):
    """Thermometer beside the cut-away; at k = 1 it reads 120 degrees."""
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - 20, y - 300, x + 20, y + 160), 20, 20); stroke(c, tube, WHITE, 6, a)
    lv = lerp(y + 140, y - 260, k)
    fl = skia.Path(); fl.addRoundRect(skia.Rect.MakeLTRB(x - 9, lv, x + 9, y + 160), 9, 9); fill(c, fl, RED, a)
    c.drawCircle(x, y + 180, 34, skia.Paint(AntiAlias=True, Color=col(RED, a))); stroke(c, circle(x, y + 180, 34), WHITE, 6, a)
    la = a * seg(k, 0.85, 1.0)
    text(c, ar_num(120), x - 14, y - 360, 70, YEL, la); stroke(c, circle(x + 50, y - 382, 9), YEL, 5, la, glow=0.6)


def gauge(c, x, y, r, k, a=1.0, label_a=1.0):
    """Pressure dial; k = 1 high (needle in the red), 0 = no pressure."""
    stroke(c, circle(x, y, r), WHITE, 7, a)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r + 18, y - r + 18, x + r - 18, y + r - 18), -60, 60)
    stroke(c, arc, RED, 12, a, glow=0.8)
    an = math.radians(lerp(-220, -30, k))
    stroke(c, line((x, y), (x + 0.8 * r * math.cos(an), y + 0.8 * r * math.sin(an))), YEL, 8, a, glow=1.0)
    c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    hp = hip(440)
    if i == 0:                                   # the food is done, and you open the cooker straight away
        k = smooth(seg(u, 0.25 * d, 0.85 * d))
        cam(c, lerp(1.1, 1.3, smooth(seg(u, 0, d))), 560, 1160, t=t); counter(c)
        burner(c, PX, TOPY, t, s=KS, on=1.0 - smooth(seg(u, 0.05 * d, 0.25 * d)))
        pot(c, PX, TOPY, t, s=KS, pin=1.0, steam=0.35)
        tip = (lerp(540, PX, k), lerp(TOPY - 40, TOPY - 300 * KS, k))            # one hand to the lid knob, one to its rim
        man(c, 405, t, facing=1, lean=4 + 4 * k, gaze=0.5, hands=(tip, (lerp(520, PX - 180 * KS, k), lerp(TOPY - 30, TOPY - 262 * KS, k))))
    elif i == 1:                                 # the lid came open, forced
        k = smooth(seg(u, 0.55 * d, 0.85 * d)); tw = seg(u, 0.0, 0.55 * d)
        cam(c, 1.45, 560, 1130, t=t, shake=0.4 * tw); counter(c); burner(c, PX, TOPY, t, s=KS, on=0.0)
        pot(c, PX, TOPY, t, s=KS, pin=1.0, lid=0.15 * k, shake=tw * (1 - k), hot=0.4 * tw)
        hand1 = (PX + 12 * math.sin(t * 30) * tw, TOPY - 300 * KS - 20 * k); hand2 = (PX - 180 * KS, TOPY - 262 * KS - 20 * k)
        man(c, 400, t, facing=1, lean=8, gaze=0.6, bend=(1, 1), hands=(hand1, hand2))
        if tw > 0.2: arrow(c, PX + 40, TOPY - 330, PX + 170, TOPY - 290, RED, 9, seg(u, 0.1 * d, 0.3 * d) * (1 - k), head=24)
    elif i == 2:                                 # and the boiling food sprayed on your face
        k = max(0.0, u - 0.05 * d)
        cam(c, 1.5, 560, 1120, t=t, shake=max(0, 1 - 1.5 * k)); counter(c); burner(c, PX, TOPY, t, s=KS, on=0.0)
        pot(c, PX, TOPY, t, s=KS, pin=0.0, lid=min(1.0, 4 * k))
        fl = lerp(12, -18, smooth(seg(u, 0.05 * d, 0.3 * d)))
        man(c, 440, t, facing=1, lean=fl, fear=1.0, red=0.5 * seg(u, 0.2 * d, 0.5 * d), eyes=0.0,
            hands=(point(hp, PS, 1, fl, 50, -230), point(hp, PS, 1, fl, 60, -210)))
        splash(c, PX - 40 * KS, TOPY - 260 * KS, k, aim=(-0.55, -1.1), sp=1000)
        glow_blob(c, *point(hp, PS, 1, fl, 10, -210), 140, RED, 0.35 * seg(u, 0.2 * d, 0.45 * d))
    elif i == 3:                                 # inside, the pressure is high and the water reaches 120 without boiling
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        xsec(c, 480, 1180, t, press=seg(u, 0.0, 0.2 * d), temp=k)
    elif i == 4:                                 # open it suddenly and the pressure drops all at once
        k = seg(u, 0.25 * d, 0.45 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        xsec(c, 480, 1180, t, press=1.0 - k, temp=1.0, a=0.55)
        gauge(c, 480, 1740, 120, 1.0 - eout(k))
        arrow(c, 680, 1660, 680, 1800, RED, 10, k, head=26)
    elif i == 5:                                 # all the water turns to steam in an instant and throws the food out
        k = seg(u, 0.05 * d, 0.6 * d)
        cam(c, 1.0, CX, 1150, t=t, shake=k * (1 - k) * 2); dark(c)
        xsec(c, 480, 1180, t, press=0.0, temp=1.0, flash=eout(k))
        glow_blob(c, 480, 760, 320 * k, WHITE, 0.3 * (1 - k))
    elif i == 6:                                 # one: turn off the fire and let the pressure come down by itself
        k = smooth(seg(u, 0.05 * d, 0.3 * d)); fall = seg(u, 0.3 * d, 0.95 * d)
        cam(c, 1.25, 600, 1150, t=t); counter(c)
        burner(c, PX, TOPY, t, s=KS, on=1.0 - k)
        knob(c, 470, TOPY + 120, 1.0 - k)
        pot(c, PX, TOPY, t, s=KS, pin=1.0 - fall, steam=0.25 * (1 - fall))
        man(c, 260, t, facing=1, lean=6, gaze=0.3, hands=(None, (lerp(420, 455, k), TOPY + 110)))
        gauge(c, 860, 1320, 85, 1.0 - fall)
    elif i == 7:                                 # two: to let the steam out, keep the valve away from your face
        k = smooth(seg(u, 0.1 * d, 0.35 * d))
        cam(c, 1.25, 600, 1150, t=t); counter(c); burner(c, PX, TOPY, t, s=KS, on=0.0)
        pot(c, PX, TOPY, t, s=KS, pin=1.0 - seg(u, 0.4 * d, d))
        vx, vy = PX, TOPY - 346 * KS
        jet(c, vx, vy, t, k, s=KS, ang=-8, L=380)
        man(c, 330, t, facing=1, lean=-4, gaze=0.2, hands=(None, (lerp(440, PX - 30, k), lerp(TOPY - 60, TOPY - 330 * KS, k))))
    elif i == 8:                                 # three: open the lid only when the valve drops, never force it
        k = seg(u, 0.05 * d, 0.4 * d); op = smooth(seg(u, 0.5 * d, 0.85 * d))
        cam(c, lerp(1.6, 1.3, smooth(seg(u, 0.4 * d, 0.6 * d))), PX - 60, 1100, t=t); counter(c); burner(c, PX, TOPY, t, s=KS, on=0.0)
        pot(c, PX, TOPY, t, s=KS, pin=1.0 - eout(k), lid=0.55 * op)
        if op > 0.02: wisp(c, PX - 60 * KS, TOPY - 290 * KS, t, a=0.5 * op, h=120)
        man(c, 420, t, facing=1, lean=6, gaze=0.5, hands=(None, (PX - 180 * KS, TOPY - (262 + 60 * op) * KS)))
        check(c, PX + 250, TOPY + 140, 45, seg(u, 0.85 * d, 0.97 * d))
    elif i == 9:                                 # and don't fill it more than two thirds
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        L, R, T, B = 280, 800, 860, 1520
        lvl = B - (B - T) * 2 / 3 * k
        wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(L, lvl, R, B)); fill(c, wp, CYAN, 0.22)
        wall = skia.Path(); wall.moveTo(L, T); wall.lineTo(L, B); wall.lineTo(R, B); wall.lineTo(R, T); stroke(c, wall, WHITE, 10)
        for j in (1, 2):
            yy = B - (B - T) * j / 3
            for m in range(10):
                x0 = L + 10 + m * 52
                stroke(c, line((x0, yy), (x0 + 30, yy)), GREEN if j == 2 else DIM, 6, 1.0, glow=0.6 if j == 2 else 0)
        ln = B - (B - T) * 2 / 3
        stroke(c, line((R + 30, B), (R + 30, ln)), GREEN, 8, seg(u, 0.6 * d, 0.8 * d), glow=0.8)
        stroke(c, line((R + 30, ln), (R + 30, T)), RED, 8, seg(u, 0.6 * d, 0.8 * d), glow=0.6)
        check(c, R + 130, (B + ln) / 2, 40, seg(u, 0.7 * d, 0.85 * d))
        xmark(c, R + 130, (ln + T) / 2, 40, seg(u, 0.75 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("الأكل استوى… وفتحت الحلة على طول", -1.0, px=78)
    elif i == 1: C("الغطا اتفتح بالعافية", 0.0, px=100)
    elif i == 2: C("الأكل المغلي اتطرطش على وشك", 0.0, color=RED, px=84)
    elif i == 3: C("ضغط عالي… المية ١٢٠ درجة ومش بتغلي", 0.0, color=YEL, px=74)
    elif i == 4: C("الضغط بيقع مرة واحدة", 0.0, color=RED, px=96)
    elif i == 5: C("المية تبقى بخار في لحظة… والأكل يطير", 0.0, color=RED, px=74)
    elif i == 6: step(c, u, 1); C("اطفي النار… وسيب الضغط ينزل لوحده", 0.3, color=GREEN, px=76)
    elif i == 7: step(c, u, 2); C("البلف بعيد عن وشك", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("افتح لما الصمام ينزل… ومن غير عافية", 0.3, color=GREEN, px=74)
    elif i == 9: C("ما تملاش الحلة أكتر من تلتينها", 0.0, color=CYAN, px=84)


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.6), "click", 0.08), (when(2, 0.05), "boom", 0.10), (when(5, 0.05), "boom", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s10", cfg=cfg)
