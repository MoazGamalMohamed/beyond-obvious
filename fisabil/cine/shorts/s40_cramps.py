# -*- coding: utf-8 -*-
"""Physics of Danger daily short J40: a leg cramp while playing in the heat is the body's first warning.
Sweat takes water and salts; low salts leave the muscle unable to relax; staying in the heat sends blood to the skin
and less to the brain (heat exhaustion).
    python fisabil/cine/shorts/s40_cramps.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s29_heatstroke import sun, brain, drop, tree, HEAT, lerp_c

SCRIPT = os.path.join(HERE, "films", "shorts", "S40_heat_cramps.md")
PRE = "FS-P040"; SECTION = {3, 7, 10}
SALT = (235, 235, 245)
_R = np.random.default_rng(40).random((80, 4))


def field(c, t, a=1.0, haze=1.0, post=True):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 300), (0, FL)], [col((55, 34, 18)), col((14, 16, 12))])))
    floor(c, FL, a)
    stroke(c, line((-300, FL + 120), (W + 300, FL + 120)), GREEN, 4, 0.35 * a)
    goal = skia.Path(); goal.moveTo(860, FL); goal.lineTo(860, FL - 300); goal.lineTo(1160, FL - 300); goal.lineTo(1160, FL)
    if post: stroke(c, goal, WHITE, 7, 0.6 * a, glow=0.4)
    for j in range(5):                                       # heat shimmer
        y = FL - 30 - 26 * j; p = skia.Path(); p.moveTo(-100, y)
        for m in range(1, 30): p.lineTo(-100 + m * 45, y + 6 * math.sin(m * 0.9 + t * 4 + j))
        stroke(c, p, HEAT, 3, 0.25 * haze * a, glow=0.6, core=False)

def ball(c, x, y, t, a=1.0, r=34):
    stroke(c, circle(x, y, r), WHITE, 6, a, glow=0.6)
    an = t * 9
    for j in range(3):
        b = an + j * 2.094
        stroke(c, line((x, y), (x + r * math.cos(b), y + r * math.sin(b))), WHITE, 3, 0.7 * a)

def calf(c, x, y, s, tight=0.0, t=0.0, a=1.0):
    """Close-up of a lower leg: the calf muscle as a bundle of fibres that bunch up (and glow red) when it cramps."""
    lg = skia.Path(); lg.moveTo(x - 60 * s, y - 380 * s)
    lg.cubicTo(x - 150 * s, y - 250 * s, x - 120 * s, y - 60 * s, x - 55 * s, y + 120 * s)
    lg.lineTo(x + 45 * s, y + 120 * s); lg.cubicTo(x + 60 * s, y - 80 * s, x + 70 * s, y - 250 * s, x + 60 * s, y - 380 * s)
    ft = skia.Path(); ft.moveTo(x - 55 * s, y + 120 * s); ft.lineTo(x - 70 * s, y + 200 * s); ft.lineTo(x + 170 * s, y + 200 * s)
    ft.quadTo(x + 160 * s, y + 150 * s, x + 45 * s, y + 120 * s)
    fill(c, lg, (30, 30, 38), a); stroke(c, lg, WHITE, 6, a, glow=0.5); fill(c, ft, (30, 30, 38), a); stroke(c, ft, WHITE, 6, a, glow=0.5)
    bunch = tight * (0.75 + 0.25 * math.sin(t * 9))
    col_ = lerp_c((255, 170, 170), RED, tight)
    for j in range(7):
        fx = x - 95 * s + 22 * s * j
        y0 = y - 330 * s + 90 * s * bunch; y1 = y + 10 * s - 120 * s * bunch
        p = skia.Path(); p.moveTo(fx + 20 * s, y0)
        p.cubicTo(fx - 10 * s - 30 * s * bunch, lerp(y0, y1, 0.33), fx - 10 * s - 30 * s * bunch, lerp(y0, y1, 0.66), fx + 30 * s, y1)
        stroke(c, p, col_, 5, a, glow=0.5 + tight)
    if tight > 0: glow_blob(c, x - 40 * s, y - 160 * s, 230 * s, RED, 0.45 * tight * a)

def skin(c, y, t, a=1.0):
    """Close-up of skin: a surface line with pores."""
    sk = skia.Path(); sk.moveTo(-100, y)
    for m in range(1, 30): sk.lineTo(-100 + m * 45, y + 8 * math.sin(m * 0.7))
    q = skia.Path(sk); q.lineTo(W + 300, H + 400); q.lineTo(-100, H + 400); q.close()
    fill(c, q, (60, 36, 34), a); stroke(c, sk, (255, 190, 170), 7, a, glow=0.5)
    return [(140 + 200 * j, y + 8 * math.sin((240 + 200 * j) / 45 * 0.7)) for j in range(5)]

def salt(c, x, y, a=1.0, s=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - 8 * s, y - 8 * s, x + 8 * s, y + 8 * s))
    fill(c, p, SALT, 0.9 * a)

def ecg(c, x0, x1, y, t, rate, a=1.0, color=RED):
    p = skia.Path(); n = 140
    for m in range(n + 1):
        x = lerp(x0, x1, m / n); ph = ((m / n) * rate + t * rate * 0.6) % 1.0
        dy = -120 * math.exp(-((ph - 0.5) / 0.02) ** 2) + 40 * math.exp(-((ph - 0.55) / 0.02) ** 2)
        (p.moveTo if m == 0 else p.lineTo)(x, y + dy)
    stroke(c, p, color, 5, a, glow=0.9)

def sitter(c, x, t, a=1.0, hands=(None, None), **kw):
    """Sitting on the ground, knees up."""
    s = PS; hp = (x, FL - 30)
    figure(c, hp, s, t, a, facing=1, feet=((x + 95, FL), (x + 115, FL)), knee=(1, 1), hands=hands, **kw)
    return hp


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # playing football in the heat, then the calf locks
        k = seg(u, 0.0, 0.5 * d); hit = smooth(seg(u, 0.5 * d, 0.7 * d))
        cam(c, lerp(1.1, 1.45, hit), lerp(400, 460, hit), 1230, t=t, shake=4 * seg(u, 0.5 * d, 0.55 * d) * (1 - hit))
        field(c, t); sun(c, 880, lerp(880, 960, hit), t, r=70)
        x = lerp(180, 440, k)
        if hit <= 0:
            man(c, x, t, walk=1.8, lean=10, gaze=0.6); ball(c, x + 110, FL - 34, t * 1.5)
        else:
            hp = hip(x); calfp = (x + 20, FL - 70)
            man(c, x, t, lean=lerp(0, 45, hit), fear=hit, red=0.4 * hit, feet=((x - 10, FL), (lerp(x + 20, x + 120, hit), lerp(FL, FL - 40, hit))),
                hands=(calfp, (calfp[0] + 15, calfp[1] - 20)), head_tilt=-10 * hit)
            ball(c, x + 110 + 200 * hit, FL - 34, 0)
            glow_blob(c, calfp[0], calfp[1], 90, RED, 0.6 * hit * (0.7 + 0.3 * math.sin(t * 9)))
    elif i == 1:                                 # the first warning from your body
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        tight = smooth(seg(u, 0.0, 0.4 * d))
        calf(c, CX - 60, 1250, 1.5, tight, t)
        for j in range(3):                       # warning rings pulsing out from the knot
            ph = (u * 0.9 + j / 3) % 1.0
            stroke(c, circle(CX - 60, 1040, 120 + 260 * ph), YEL, 5, (1 - ph) * seg(u, 0.2 * d, 0.4 * d), glow=0.8)
    elif i == 2:                                 # if you carry on, what comes next is worse
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.15, 1.35, k), 520, 1230, t=t); field(c, t, haze=1 + 2 * k)
        sun(c, lerp(880, 900, k), lerp(900, 990, k), t, r=lerp(70, 92, k))
        x = lerp(260, 520, k)
        man(c, x, t, walk=1.2, lean=8, red=0.3 + 0.4 * k, gaze=0.5, tremble=0.4 * k)
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((CX, 1200), 1100, [col(HEAT, 0), col(HEAT, 0), col(RED, 0.35 * k)])))
    elif i == 3:                                 # sweat takes water and salts out of your body
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        pores = skin(c, 1450, t)
        for j, (px, py) in enumerate(pores):
            for m in range(2):
                ph = (u * 0.5 + m * 0.5 + _R[j][0]) % 1.0
                y = py - 40 - 520 * ph
                drop(c, px, y, 26, 0.9 * (1 - ph) * seg(u, 0.05 * d, 0.2 * d))
                salt(c, px + 40, y + 10, (1 - ph) * seg(u, 0.3 * d, 0.5 * d), 1.6)
            arrow(c, px, py - 10, px, py - 120, CYAN, 5, 0.5 * seg(u, 0.05 * d, 0.2 * d), head=14)
    elif i == 4:                                 # fewer salts: the muscle cannot relax, it tightens
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        calf(c, CX + 60, 1300, 1.5, k, t)
        for j in range(12):                       # salts leaving the muscle
            q = _R[j + 10]
            sx = CX - 150 + 240 * q[0] - 500 * k * (q[1] - 0.3); sy = 1000 + 420 * q[2]
            salt(c, sx, sy, 1 - k, 1.2)
    elif i == 5:                                 # blood goes to the skin to cool you; the brain gets less
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        s = 2.6; hp = (CX, FL - LEG * s)
        figure(c, hp, s, t, 0.35, facing=0, glow=False)
        hd = point(hp, s, 0, 0, 0, -152)
        brain(c, hd[0], hd[1] - 45, 0.42, heat=0.0, a=lerp(1.0, 0.35, k), t=t)
        for j in range(26):                       # blood moving from the core to the skin
            q = _R[j]; ph = (u * 0.4 + q[0]) % 1.0
            ang = math.radians(-160 + 140 * q[1]) if j % 2 else math.radians(20 + 140 * q[1])
            r0, r1 = 30, lerp(60, 170, k)
            cx_, cy_ = CX, hp[1] - 150
            x = cx_ + math.cos(ang) * lerp(r0, r1, ph) * 1.4; y = cy_ + math.sin(ang) * lerp(r0, r1, ph) * 2.2
            c.drawCircle(x, y, 9, skia.Paint(AntiAlias=True, Color=col(RED, 0.9 * (0.4 + 0.6 * k))))
        arrow(c, hd[0] + 150, hd[1] - 40, hd[0] + 150, hd[1] + 120, CYAN, 6, k, head=18)
    elif i == 6:                                 # dizzy, cold wet skin, fast pulse
        k = smooth(seg(u, 0.0, 0.5 * d))
        cam(c, 1.3, 460, 1180, t=t)
        field(c, t, post=False)
        x = 380; ln = 9 * math.sin(t * 2.2) * (0.5 + k)
        man(c, x, t, lean=ln, red=0.0, eyes=0.5, gaze=0.0, hands=(point(hip(x), PS, 1, ln, 34, -212), None))
        for j in range(4):
            ph = (u * 0.7 + j * 0.25) % 1.0; hd = point(hip(x), PS, 1, ln, 0, -170)
            drop(c, hd[0] + (-50 + 33 * j), hd[1] + 40 + 160 * ph, 14, 1 - ph)
        ecg(c, 535, 825, 960, t, 2.6, seg(u, 0.2 * d, 0.4 * d))
    elif i == 7:                                 # one: stop and sit in the shade
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.25, 480, 1130, t=t); field(c, t, haze=1 - k)
        tree(c, 560, FL)
        sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(320, FL - 26, 800, FL + 26)); fill(c, sh, (10, 30, 18), 0.8 * k)
        if k < 0.98: man(c, lerp(200, 440, k), t, walk=1.0 * (1 - k), lean=12, red=0.3)
        else: sitter(c, 440, t, gaze=0.3, red=0.2)
        check(c, 860, 1000, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # two: drink water with salt, or juice, slowly
        cam(c, 1.6, 520, 1080, t=t); field(c, t, haze=0.0)
        tree(c, 560, FL)
        sip = 0.5 + 0.5 * math.sin(u * 2.6 - 1.5)
        hp = (440, FL - 30); mo = point(hp, PS, 1, 0, *MOUTH)
        bt = (lerp(mo[0] + 80, mo[0] + 34, sip), lerp(mo[1] + 120, mo[1] + 30, sip))
        sitter(c, 440, t, gaze=0.3, hands=((bt[0] - 10, bt[1] + 40), (bt[0], bt[1] + 60)))
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(bt[0] - 18, bt[1], bt[0] + 18, bt[1] + 110), 8, 8)
        fill(c, b, CYAN, 0.25); stroke(c, b, CYAN, 5, 1.0, glow=0.8)
        for m in range(4): salt(c, bt[0] - 8 + 6 * m, bt[1] + 90, 1.0, 0.4)
        cup = skia.Path(); cup.moveTo(640, FL - 110); cup.lineTo(655, FL); cup.lineTo(705, FL); cup.lineTo(720, FL - 110)
        q = skia.Path(); q.moveTo(645, FL - 80); q.lineTo(655, FL); q.lineTo(705, FL); q.lineTo(715, FL - 80); q.close()
        fill(c, q, ORANGE, 0.5); stroke(c, cup, ORANGE, 6, 1.0, glow=0.7)
    elif i == 9:                                 # three: vomiting or confused - call the ambulance
        cam(c, 1.0, CX, 1120, t=t); field(c, t, haze=0.0, post=False)
        tree(c, 210, FL)
        hp = sitter(c, 170, t, eyes=0.4, red=0.25, head_tilt=10 * math.sin(t * 1.5))
        hd = point(hp, PS, 1, 0, 0, -180)
        for j in range(3):                       # dizzy: little lights circling the head
            an = t * 4 + j * 2.094
            c.drawCircle(hd[0] + 80 * math.cos(an), hd[1] - 100 + 18 * math.sin(an), 9, skia.Paint(AntiAlias=True, Color=col(YEL, seg(u, 0.1 * d, 0.3 * d))))
        fx = 540; ph = point(hip(fx), PS, -1, 0, 62, -108)     # the helper holds the phone in front, clear of the face
        man(c, fx, t, facing=-1, gaze=-0.6, hands=(None, (ph[0] + 6, ph[1] + 22)))
        tel = skia.Path(); tel.addRoundRect(skia.Rect.MakeLTRB(ph[0] - 17, ph[1] - 36, ph[0] + 17, ph[1] + 30), 6, 6)
        fill(c, tel, (20, 40, 48)); stroke(c, tel, CYAN, 5, 1.0, glow=0.8)
        for j in range(3):                       # the call going out
            q = (u * 1.4 + j / 3) % 1.0; r = 30 + 60 * q
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(ph[0] - r, ph[1] - 40 - r, ph[0] + r, ph[1] - 40 + r), -150, 60)
            stroke(c, arc, RED, 5, 1 - q, glow=0.8)
        hospital(c, 690, seg(u, 0.4 * d, 0.6 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("عضلة رجلك اتقفلت في الحر", -1.0, px=88)
    elif i == 1: C("أول إنذار من جسمك", 0.0, color=YEL, px=104)
    elif i == 2: C("لو كملت… اللي جاي أخطر", 0.0, color=RED, px=92)
    elif i == 3: C("العرق بيطلع مية وأملاح", 0.0, color=CYAN, px=92)
    elif i == 4: C("الأملاح تقل… العضلة تتشد", 0.0, color=RED, px=88)
    elif i == 5: C("الدم يروح للجلد… والمخ ياخد أقل", 0.0, color=YEL, px=76)
    elif i == 6: C("دوخة… جسم ساقع ومبلول… نبض سريع", 0.0, color=RED, px=70)
    elif i == 7: step(c, u, 1); C("وقف فورا واقعد في الضل", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 2); C("مية فيها ملح… بالراحة", 0.3, color=GREEN, px=96)
    elif i == 9: step(c, u, 3); C("رجعت أو اتلخبطت؟ الإسعاف", 0.3, color=YEL, px=84)


def cfg():
    return cfg_default("drive", sfx=[(when(0, 0.52), "boom", 0.08), (when(6, 0.2), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s40", cfg=cfg)
