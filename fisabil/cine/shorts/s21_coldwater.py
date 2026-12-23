# -*- coding: utf-8 -*-
"""Physics of Danger daily short J21: cold-water shock. The gasp and the fast breathing pass in about a minute: float first.
    python fisabil/cine/shorts/s21_coldwater.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s13_cleaners import lungs

SCRIPT = os.path.join(HERE, "films", "shorts", "S21_cold_water.md")
PRE = "FS-P021"; SECTION = {3, 6, 10}
WL = 1200; COLD = (140, 200, 255)
_R = np.random.default_rng(21).random((60, 4))


def boat(c, x, t, a=1.0, s=1.0):
    y = WL + 6 * math.sin(t * 1.8)
    c.save(); c.translate(x, y); c.rotate(2 * math.sin(t * 1.3)); c.scale(s, s)
    h = skia.Path(); h.moveTo(-300, -80); h.lineTo(300, -80); h.lineTo(220, 40); h.lineTo(-240, 40); h.close()
    fill(c, h, (30, 26, 22), a); stroke(c, h, ORANGE, 7, a, glow=0.7)
    stroke(c, line((0, -80), (0, -560)), WHITE, 6, a); sl = skia.Path(); sl.moveTo(10, -540); sl.lineTo(240, -120); sl.lineTo(10, -120); sl.close(); stroke(c, sl, WHITE, 5, a, glow=0.4)
    c.restore(); return (x, y - 80 * s)

def sea(c, t, a=1.0, under=0.0):
    dark(c); sky(c, t, 0.7)
    water(c, WL, t, a, amp=10, fa=0.22 + 0.15 * under)

def bobber(c, x, t, s=1.6, a=1.0, look=1, fear=0.0, hands=(None, None), rise=70, **kw):
    hip = (x, WL - rise * s + 193 * s + 6 * math.sin(t * 2.6))
    figure(c, hip, s, t, a, facing=look, gaze=0.3 * look, fear=fear, hands=hands, arm_len=56,
           feet=((x - 10 * s, hip[1] + 56 * s), (x + 14 * s, hip[1] + 50 * s)), **kw)
    return hip

def floater(c, x, t, s=1.6, a=1.0, k=1.0):
    """k 0..1 goes from upright to lying on the back, arms and legs spread."""
    y = WL + 10 + 5 * math.sin(t * 2.2)
    up = (x, WL - 70 * s + 193 * s)
    hip = mix(up, (x + 40 * s, y), k)
    figure(c, hip, s, t, a, facing=1, lean=lerp(0, -90, k), gaze=0.0, arm_len=56, leg_len=36,
           feet=mix(((x - 10 * s, up[1] + 56 * s), (x + 14 * s, up[1] + 50 * s)), ((x + 160 * s, y + 10 * s), (x + 150 * s, y - 10 * s)), k) if False else
           ((lerp(x - 10 * s, x + 170 * s, k), lerp(up[1] + 56 * s, y + 14 * s, k)), (lerp(x + 14 * s, x + 150 * s, k), lerp(up[1] + 50 * s, y - 16 * s, k))),
           hands=((lerp(x - 40 * s, x - 90 * s, k), lerp(up[1] - 60 * s, y + 30 * s, k)), (lerp(x + 40 * s, x - 70 * s, k), lerp(up[1] - 60 * s, y - 40 * s, k))))
    return hip

def top_water(c, t, x0=-700, y0=-300, x1=W + 700, y1=H + 700, a=1.0, r=0):
    """The sea seen from above: a calm blue sheet with slow ripple lines."""
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r)
    fill(c, p, (18, 58, 78), a)
    c.save(); c.clipPath(p, True)
    for j in range(int((y1 - y0) / 110) + 2):
        yy = y0 + 110 * j + (t * 14) % 110 - 60
        q = skia.Path(); q.moveTo(x0, yy)
        for m in range(1, 61):
            xx = lerp(x0, x1, m / 60); q.lineTo(xx, yy + 9 * math.sin(xx * 0.018 + t * 1.2 + j * 1.7))
        stroke(c, q, CYAN, 4, 0.22 * a, glow=0.3, core=False)
    c.restore()

def star(c, x, y, s, t, k=1.0, a=1.0, rings=2):
    """Floating on the back seen from above: k 0..1 opens the arms and the legs."""
    y += 5 * math.sin(t * 2.0); hip = (x, y); sh = y - 92 * s
    for j in range(rings):
        q = (t * 0.35 + j / 2) % 1.0
        stroke(c, circle(x, y - 60 * s, (150 + 130 * q) * s), CYAN, 4, 0.35 * (1 - q) * a, glow=0.5, core=False)
    figure(c, hip, s, t, a, facing=0, arm_len=56, leg_len=36,
           hands=((x - lerp(34, 122, k) * s, sh + lerp(84, -14, k) * s), (x + lerp(34, 122, k) * s, sh + lerp(84, -14, k) * s)),
           feet=((x - lerp(13, 50, k) * s, y + 64 * s), (x + lerp(13, 50, k) * s, y + 64 * s)))

def wave_line(c, x0, x1, y, t, freq, amp, color, a=1.0):
    p = skia.Path(); p.moveTo(x0, y)
    for k in range(1, 121):
        x = lerp(x0, x1, k / 120); p.lineTo(x, y - amp * math.sin((x - x0) * freq - t * 8))
    stroke(c, p, color, 6, a, glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # slips off the boat into cold water
        k = seg(u, 0.25 * d, 0.65 * d)
        cam(c, 1.15, 520, 1000, t=t); sea(c, t)
        dk = boat(c, 780, t)
        if k <= 0:
            man(c, 640, t, y=dk[1], s=1.6, facing=-1, lean=-6 + 10 * math.sin(t * 2), hands=(at(640, -1, 40, -80, y=dk[1], s=1.6), None))
        else:
            x = lerp(620, 430, k); y = lerp(dk[1] - LEG * 1.6, WL + 120, ein(k))
            figure(c, (x, y), 1.6, t, 1.0 - 0.3 * seg(k, 0.9, 1.0), facing=-1, lean=lerp(-20, -150, k), fear=1.0, arm_len=56,
                   hands=((x + 120, y - 300), (x - 40, y - 320)))
            if k > 0.85: splash(c, 430, WL, seg(k, 0.85, 1.0) * 1.2)
        for j in range(10):
            q = _R[j]; stroke(c, line((q[0] * W, 200 + q[1] * 900), (q[0] * W - 6, 220 + q[1] * 900)), COLD, 3, 0.3, glow=0.3, core=False)
    elif i == 1:                                 # the huge involuntary gasp
        cam(c, 2.2, 520, 980, t=t); sea(c, t)
        hp = bobber(c, 520, t, look=1, fear=1.0, rise=110, eyes=1.0)
        mo = point(hp, 1.6, 1, 0, 24, -139)
        g = seg(u, 0.1 * d, 0.35 * d) * (1 - seg(u, 0.6 * d, d))
        c.drawOval(skia.Rect.MakeLTRB(mo[0] - 14 - 6 * g, mo[1] - 10 - 16 * g, mo[0] + 14 + 6 * g, mo[1] + 10 + 16 * g), skia.Paint(AntiAlias=True, Color=col((20, 20, 26))))
        for j in range(4):
            ph = (t * 1.4 + j / 4) % 1.0
            arrow(c, mo[0] + 250 - 150 * ph, mo[1] - 40 + 30 * j, mo[0] + 190 - 150 * ph, mo[1] - 40 + 30 * j, COLD, 6, g * math.sin(ph * math.pi), head=18)
    elif i == 2:                                 # head under: the gasp pulls water into the lungs
        k = smooth(seg(u, 0.15 * d, 0.9 * d))
        cam(c, 1.0, CX, 1000, t=t); sea(c, t, under=0.6)
        hp = bobber(c, 330, t, s=1.4, look=1, fear=1.0, rise=-60, red=0.3)
        mo = point(hp, 1.4, 1, 0, *MOUTH)
        bubbles(c, mo[0], mo[1], t, n=6, rise=180, spread=30)
        lungs(c, 760, 1330, 1.9, burn=0.0)
        lv = lerp(1330 + 200, 1330 - 120, k)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(560, lv, 960, 1600))
        for sg in (-1, 1):
            p = skia.Path(); cx, cy, s = 760, 1330, 1.9
            p.moveTo(cx + sg * 14 * s, cy - 90 * s); p.cubicTo(cx + sg * 120 * s, cy - 110 * s, cx + sg * 140 * s, cy + 80 * s, cx + sg * 90 * s, cy + 110 * s)
            p.cubicTo(cx + sg * 40 * s, cy + 120 * s, cx + sg * 20 * s, cy + 40 * s, cx + sg * 14 * s, cy - 90 * s); p.close(); fill(c, p, CYAN, 0.55)
        c.restore()
        arrow(c, mo[0] + 40, mo[1], 640, 1180, CYAN, 8, seg(u, 0.1 * d, 0.3 * d), head=26)
    elif i == 3:                                 # the sudden cold shocks the body
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        figure(c, (420, 1450), 3.0, t, 1.0, facing=1, fear=k, tremble=k, arm_len=52, glow=True)
        glow_blob(c, 420, 1200, 420, COLD, 0.35 * k)
        for j in range(12):
            an = j * 0.52 + t; r = 380 + 30 * math.sin(t * 6 + j)
            stroke(c, line((420 + r * math.cos(an), 1150 + r * math.sin(an)), (420 + (r + 60) * math.cos(an), 1150 + (r + 60) * math.sin(an))), COLD, 5, k, glow=1.0)
        tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(850, 860, 910, 1500), 30, 30); stroke(c, tb, WHITE, 6, 1.0)
        c.drawRect(skia.Rect.MakeLTRB(866, 1380, 894, 1490), skia.Paint(Color=col(COLD)))
        tx(c, "مية ساقعة", 860, 780, 60, COLD, 1.0, 1, maxw=300)
    elif i == 4:                                 # fast breathing you can't control, for about a minute
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = seg(u, 0.05 * d, 0.95 * d)
        wave_line(c, 80, 1000, 1000, t, lerp(0.07, 0.015, k), lerp(120, 50, k), lerp_c(RED, GREEN, k))
        ring(c, CX, 1450, 170, k, "", YEL, 1.0)
        tx(c, ar_num(round(60 * k)) + " ث", CX, 1450, 80, YEL, 1.0, 1, maxw=300)
        text(c, "نفسك", CX, 800, 72, WHITE, 1.0, maxw=300)
    elif i == 5:                                 # thrashing burns you out and you sink sooner
        k = smooth(seg(u, 0.1 * d, 0.95 * d))
        cam(c, 1.15, 520, 1000, t=t); sea(c, t)
        x = 480; ph = t * 10; s = 1.6
        hip = (x, WL - lerp(80, -20, k) * s + 193 * s)
        sh = hip[1] - 92 * s
        figure(c, hip, s, t, 1.0, facing=0, fear=1.0, red=0.3, arm_len=56,
               hands=tuple((x + g * (125 + 20 * math.cos(ph)) * s * 0.8, sh - (20 + 70 * math.sin(ph + (g > 0) * math.pi)) * s * 0.8) for g in (-1, 1)),
               feet=((x - 30 - 20 * math.sin(ph), hip[1] + 84), (x + 30 + 20 * math.sin(ph), hip[1] + 84)))
        splash(c, x, WL, 0.6 + 0.3 * math.sin(t * 9))
        bx0, by = 200, 700
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(bx0, by - 40, bx0 + 640, by + 40), 20, 20); stroke(c, b, WHITE, 5, 1.0)
        c.drawRect(skia.Rect.MakeLTRB(bx0 + 10, by - 30, bx0 + 10 + 620 * k, by + 30), skia.Paint(Color=col(lerp_c(YEL, RED, k), 0.85)))
        text(c, "بتتعب", bx0 + 320, by + 100, 72, WHITE, 1.0, maxw=200)
    elif i == 6:                                 # one: don't swim. Lie back, arms and legs spread
        if u < 0.32 * d:                         # swimming, crossed out
            cam(c, 1.1, 540, 1000, t=t); sea(c, t)
            x = 520; s = 1.6; hip = (x, WL - 70 * s + 193 * s); ph = t * 9
            figure(c, hip, s, t, 1.0, facing=0, fear=0.5, arm_len=56,
                   hands=tuple((x + g * 170, hip[1] - 92 * s - (20 + 60 * math.sin(ph + (g > 0) * math.pi)) * s) for g in (-1, 1)),
                   feet=((x - 30, hip[1] + 86), (x + 30, hip[1] + 86)))
            xmark(c, x, WL - 40, 230, seg(u, 0.08 * d, 0.22 * d), 1.0, w=20)
        else:                                    # from above: on the back, arms and legs open
            cam(c, 1.0, CX, 960, t=t); dark(c); top_water(c, t)
            star(c, CX, 1330, 2.5, t, k=smooth(seg(u, 0.5 * d, 0.85 * d)))
    elif i == 7:                                 # two: let the body float and calm the breath
        cam(c, 1.0, CX, 960, t=t); dark(c); top_water(c, t)
        k = seg(u, 0.0, d)
        star(c, CX, 1450, 2.2, t)
        wave_line(c, 190, 890, 790, t, lerp(0.04, 0.012, k), lerp(60, 30, k), lerp_c(YEL, GREEN, k))
    elif i == 8:                                 # three: after a minute, swim to safety or call out
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.1, 560, 1000, t=t); sea(c, t)
        dk = boat(c, 900, t, s=0.8)
        x = lerp(300, 480, k); s = 1.5; ph = t * 4
        hip = (x, WL - 70 * s + 193 * s + 6 * math.sin(t * 2.6)); sh = point(hip, s, 1, 0, 6, -92)
        figure(c, hip, s, t, 1.0, facing=1, gaze=0.6, arm_len=62,
               hands=((sh[0] + 70 * math.cos(ph), sh[1] - 50 - 40 * abs(math.sin(ph))), (sh[0] + 135, sh[1] - 95 - 25 * math.sin(t * 9))),
               feet=((x - 10 * s, hip[1] + 56 * s), (x + 14 * s, hip[1] + 50 * s)))
        arrow(c, x + 160, WL - 40, x + 300, WL - 40, GREEN, 8, 0.8, head=24)
    elif i == 9:                                 # remember: float first, then swim
        cam(c, 1.0, CX, 960, t=t); dark(c)
        k = seg(u, 0.1 * d, 0.5 * d); m = seg(u, 0.5 * d, 0.9 * d)
        top_water(c, t, 110, 890, 490, 1250, k, r=36)
        star(c, 300, 1130, 1.05, t, a=k, rings=0)
        tx(c, "١", 300, 1340, 120, GREEN, k, 1, maxw=200); tx(c, "تطفو", 300, 1460, 70, GREEN, k, 1, maxw=300)
        arrow(c, 510, 1080, 610, 1080, WHITE, 8, m, head=26)
        figure(c, (790, 1080), 1.0, t, m, facing=1, lean=60, arm_len=56, hands=((900 + 30 * math.sin(t * 6), 1000), (700, 1060)), feet=((690, 1090), (700, 1080)))
        water(c, 1050, t, m, amp=6, x0=640, x1=1000, bottom=1250)
        tx(c, "٢", 790, 1340, 120, YEL, m, 1, maxw=200); tx(c, "تعوم", 790, 1460, 70, YEL, m, 1, maxw=300)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("وقعت جوه مية ساقعة", -1.0, px=100)
    elif i == 1: C("شهقة… غصب عنك", 0.0, color=COLD, px=104)
    elif i == 2: C("الشهقة بتسحب مية لصدرك", 0.0, color=RED, px=90)
    elif i == 3: C("البرد بيصدم جسمك", 0.0, color=COLD, px=100)
    elif i == 4: C("نفس سريع… حوالي دقيقة", 0.0, color=YEL, px=92)
    elif i == 5: C("العوم بعنف = تغرق أسرع", 0.0, color=RED, px=92)
    elif i == 6: step(c, u, 1); C("ما تعومش", 0.1, 0.30 * d, color=RED, px=100); C("نام على ضهرك", 0.33 * d, 0.51 * d, color=GREEN, px=100); C("إيديك ورجليك مفرودين", 0.54 * d, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("جسمك يطفو… ونفسك يهدى", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("بعد دقيقة: عوم أو نادي", 0.3, color=GREEN, px=90)
    elif i == 9: C("الأول تطفو… وبعدين تعوم", 0.3, color=WHITE, px=90)


def lerp_c(a, b, k): return tuple(int(lerp(a[j], b[j], clamp(k))) for j in range(3))


def cfg():
    return cfg_default("water", sfx=[(when(0, 0.62), "drop", 0.18), (when(0, 0.62), "boom", 0.08), (when(1, 0.12), "rise", 0.12),
                                      (when(2, 0.2), "drop", 0.08), (when(2, 0.4), "drop", 0.08), (when(6, 0.5), "whoosh", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s21", cfg=cfg)
