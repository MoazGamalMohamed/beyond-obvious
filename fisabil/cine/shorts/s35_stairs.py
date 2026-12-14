# -*- coding: utf-8 -*-
"""Physics of Danger daily short J35: carrying a child down the stairs. The child moves your centre of mass forward,
hides the step below and takes both hands; if you fall, the child lands first.
    python fisabil/cine/shorts/s35_stairs.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from rig import baby

SCRIPT = os.path.join(HERE, "films", "shorts", "S35_child_stairs.md")
PRE = "FS-P035"; SECTION = {3, 6, 10}
X0, Y0, SW, SH, NS = 60, 1180, 120, 78, 8                    # top step, step width / height, number of steps
PSS = 1.5                                                   # the parent
_R = np.random.default_rng(35).random((60, 4))


def stair_y(x):
    k = int(clamp((x - X0) / SW, 0, NS - 1)); return Y0 + SH * k

def stairs(c, t, a=1.0, light=1.0, rail=True):
    dark(c)
    p = skia.Path(); p.moveTo(-300, Y0); p.lineTo(X0, Y0)
    for k in range(NS):
        p.lineTo(X0 + SW * (k + 1), Y0 + SH * k); p.lineTo(X0 + SW * (k + 1), Y0 + SH * (k + 1))
    p.lineTo(W + 400, Y0 + SH * NS)
    q = skia.Path(p); q.lineTo(W + 400, H + 600); q.lineTo(-300, H + 600); q.close()
    fill(c, q, (24, 24, 30), a); stroke(c, p, WHITE, 6, a * (0.4 + 0.6 * light), glow=0.4 * light)
    if rail:
        r0 = (X0 - 40, Y0 - 300); r1 = (X0 + SW * NS, Y0 + SH * NS - 300)
        stroke(c, line(r0, r1), ORANGE, 8, a, glow=0.6)
        for k in range(0, NS + 1, 2):
            x = X0 + SW * k; stroke(c, line((x, Y0 + SH * max(0, k - 1) - 6), (x, lerp(r0[1], r1[1], k / NS))), DIM, 4, a)
    if light > 0: glow_blob(c, 300, 1000, 400, YEL, 0.15 * light * a)

def rail_at(x):
    r0 = (X0 - 40, Y0 - 300); r1 = (X0 + SW * NS, Y0 + SH * NS - 300)
    return (x, lerp(r0[1], r1[1], (x - r0[0]) / (r1[0] - r0[0])))

def walker(c, x, t, a=1.0, lean=0.0, fear=0.0, hold="front", rail_hand=False, walk=1.0, slip=0.0, bags=False):
    """Parent going down the stairs (facing right), carrying the child. hold = "front" (in front of the chest) or "hip"."""
    s = PSS; ph = t * 5.0 * walk
    fa = x - 30 + 25 * math.sin(ph); fb = x + 40 - 25 * math.sin(ph)
    feet = ((fa, stair_y(fa)), (fb + 80 * slip, stair_y(fb) - 30 * slip))
    hy = min(feet[0][1], feet[1][1]) - LEG * s * 0.92
    hp = (x, hy)
    if hold == "front":
        bp = point(hp, s, 1, lean, 64, -100); bs = 0.9
        hands = (point(hp, s, 1, lean, 70, -80), point(hp, s, 1, lean, 62, -60))
    else:
        bp = point(hp, s, 1, lean, -10, -70); bs = 0.8
        hands = (point(hp, s, 1, lean, -10, -40), None)
    if rail_hand: hands = (hands[0], rail_at(x + 70))
    if bags: hands = (hands[0], point(hp, s, 1, lean, 70, -20))
    figure(c, hp, s, t, a, facing=1, lean=lean, fear=fear, arm_len=52, feet=feet, hands=hands, parts="back")
    baby(c, bp[0], bp[1], bs * s, t, a, ang=0 if hold == "front" else -10, kick=0.3, face=1)
    figure(c, hp, s, t, a, facing=1, lean=lean, fear=fear, arm_len=52, feet=feet, hands=hands, parts="front")
    if bags:
        bg = skia.Path(); hh = point(hp, s, 1, lean, 70, -20); bg.addRoundRect(skia.Rect.MakeLTRB(hh[0] - 40, hh[1], hh[0] + 40, hh[1] + 90), 12, 12)
        stroke(c, bg, ORANGE, 6, a, glow=0.6)
    return hp, bp


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # carrying your child, going down the stairs fast
        k = seg(u, 0.0, d)
        x = lerp(160, 520, k)
        cam(c, 1.3, x + 80, 850 + 0.65 * (x - 60), t=t); stairs(c, t)
        walker(c, x, t, walk=1.6)
    elif i == 1:                                 # your foot slips off the step
        k = smooth(seg(u, 0.2 * d, 0.6 * d))
        cam(c, 1.6, 540, 1090, t=t, shake=4 * k); stairs(c, t)
        walker(c, 480, t, walk=0.3 * (1 - k), slip=k, fear=k, lean=8 * k)
        if k > 0: glow_blob(c, 600, stair_y(600) - 20, 90, RED, 0.5 * k)
    elif i == 2:                                 # no free hand to hold on
        k = smooth(seg(u, 0.0, 0.7 * d))
        cam(c, 1.5, 520, 1080, t=t); stairs(c, t)
        hp, bp = walker(c, 460, t, walk=0.0, slip=1.0, fear=1.0, lean=10 + 25 * k)
        rp = rail_at(560)
        stroke(c, line((bp[0] + 40, bp[1] - 20), rp), RED, 4, 0.7, glow=0.6, dash=(16, 12))
        xmark(c, rp[0], rp[1] - 70, 40, seg(u, 0.3 * d, 0.5 * d), 1.0, w=9)
    elif i == 3:                                 # holding a child moves your weight forward
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1050, t=t); dark(c); floor(c, FL)
        s = 2.2; hp = (CX - 80, FL - LEG * s)
        bpos = point(hp, s, 1, 0, 64, -100)
        figure(c, hp, s, t, 1.0, facing=1, arm_len=52, hands=(point(hp, s, 1, 0, 70, -80), point(hp, s, 1, 0, 62, -60)), parts="back")
        baby(c, bpos[0], bpos[1], 0.9 * s, t, seg(u, 0.0, 0.3 * d), kick=0.3)
        figure(c, hp, s, t, 1.0, facing=1, arm_len=52, hands=(point(hp, s, 1, 0, 70, -80), point(hp, s, 1, 0, 62, -60)), parts="front")
        cg = (lerp(hp[0], hp[0] + 60, k), hp[1] - 60 * s)
        stroke(c, circle(*cg, 26), YEL, 6, 1.0, glow=1.0); c.drawCircle(*cg, 10, skia.Paint(AntiAlias=True, Color=col(YEL)))
        arrow(c, hp[0], hp[1] - 60 * s - 70, cg[0] + 40, hp[1] - 60 * s - 70, YEL, 7, seg(u, 0.2 * d, 0.4 * d), head=20)
        stroke(c, line((cg[0], cg[1]), (cg[0], FL)), YEL, 4, 0.6, glow=0.5, dash=(16, 12))
        stroke(c, line((hp[0] - 30, FL + 10), (hp[0] + 50, FL + 10)), GREEN, 8, 1.0, glow=0.8)
    elif i == 4:                                 # the child's body hides the step below your feet
        cam(c, 1.5, 520, 1090, t=t); stairs(c, t)
        hp, bp = walker(c, 460, t, walk=0.4)
        eye = point(hp, PSS, 1, 0, 30, -190)
        tgt = (560, stair_y(560))
        stroke(c, line(eye, (bp[0] + 10, bp[1] - 20)), YEL, 4, 0.9, glow=0.8, dash=(16, 10))
        stroke(c, line((bp[0] + 10, bp[1] - 20), tgt), RED, 4, 0.5, glow=0.6, dash=(16, 10))
        stroke(c, circle(tgt[0], tgt[1] - 10, 50), RED, 5, 0.8 * seg(u, 0.3 * d, 0.5 * d), glow=0.8)
        tx(c, "؟", tgt[0] + 90, tgt[1] - 90, 90, RED, seg(u, 0.4 * d, 0.6 * d), 1, maxw=200)
    elif i == 5:                                 # if you fall, the child hits first
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.4, 620, 1180, t=t, shake=8 * seg(u, 0.55 * d, 0.6 * d) * (1 - seg(u, 0.6 * d, 0.9 * d))); stairs(c, t)
        hp = (lerp(480, 620, k), lerp(stair_y(480) - LEG * PSS, stair_y(760) - 40, k)); ln = lerp(10, 80, k)
        bp = point(hp, PSS, 1, ln, 64, -100)
        figure(c, hp, PSS, t, 1.0, facing=1, lean=ln, fear=1.0, arm_len=52, hands=(point(hp, PSS, 1, ln, 70, -80), point(hp, PSS, 1, ln, 62, -60)), parts="back")
        baby(c, bp[0], bp[1], 0.9 * PSS, t, ang=ln, red=seg(k, 0.8, 1.0))
        figure(c, hp, PSS, t, 1.0, facing=1, lean=ln, fear=1.0, arm_len=52, hands=(point(hp, PSS, 1, ln, 70, -80), point(hp, PSS, 1, ln, 62, -60)), parts="front")
        if k > 0.9: glow_blob(c, bp[0], bp[1], 140, RED, 0.6)
    elif i == 6:                                 # one: one hand on the rail, the other on the child
        k = seg(u, 0.0, d)
        x = lerp(200, 460, k)
        cam(c, 1.35, x + 80, 850 + 0.65 * (x - 60), t=t); stairs(c, t)
        hp, bp = walker(c, x, t, walk=0.8, rail_hand=True)
        rp = rail_at(x + 70); glow_blob(c, rp[0], rp[1], 60, GREEN, 0.6)
    elif i == 7:                                 # two: carry the child on your hip so you see your feet
        cam(c, 1.5, 520, 1090, t=t); stairs(c, t)
        hp, bp = walker(c, 460, t, walk=0.4, hold="hip", rail_hand=True)
        eye = point(hp, PSS, 1, 0, 30, -190); tgt = (560, stair_y(560))
        stroke(c, line(eye, tgt), GREEN, 4, 0.9, glow=0.8, dash=(16, 10))
        check(c, tgt[0] + 100, tgt[1] - 80, 45, seg(u, 0.3 * d, 0.5 * d))
    elif i == 8:                                 # three: carry nothing else with the child, and light the stairs
        k = smooth(seg(u, 0.4 * d, 0.6 * d))
        cam(c, 1.35, 520, 1090, t=t); stairs(c, t, light=k)
        walker(c, 460, t, walk=0.4, bags=(k < 0.5), rail_hand=(k >= 0.5))
        bx = 300; by = 960
        stroke(c, line((bx, by - 100), (bx, by - 40)), DIM, 4, 1.0)
        stroke(c, circle(bx, by, 36), YEL if k > 0.5 else DIM, 6, 1.0, glow=1.2 * k)
        if k < 0.5: xmark(c, 720, 1180, 40, seg(u, 0.1 * d, 0.3 * d), 1.0, w=9)
        else: check(c, 720, 1180, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # do not go down in socks: wear something that grips
        cam(c, 1.5, CX, 1180, t=t); dark(c)
        for j, (good, x) in enumerate(((False, 300), (True, 780))):
            st = skia.Path(); st.moveTo(x - 200, 1250); st.lineTo(x + 140, 1250); st.lineTo(x + 140, 1340); st.lineTo(x + 300, 1340); stroke(c, st, WHITE, 6, 1.0)
            sl = (math.sin(t * 2) * 0.5 + 0.5) * (0 if good else 1)
            f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(x - 70 + 80 * sl, 1190, x + 90 + 80 * sl, 1250), 26, 26)
            fill(c, f, (60, 60, 70) if good else (220, 220, 230), 0.8); stroke(c, f, GREEN if good else WHITE, 6, 1.0)
            if good:
                for m in range(5): stroke(c, line((x - 50 + 30 * m, 1250), (x - 40 + 30 * m, 1240)), GREEN, 4, 1.0)
                check(c, x, 1000, 55, seg(u, 0.5 * d, 0.7 * d))
            else:
                for m in range(3): stroke(c, line((x - 140 - 40 * m * sl, 1230), (x - 100 - 40 * m * sl, 1230)), CYAN, 4, 0.6 * sl)
                xmark(c, x, 1000, 55, seg(u, 0.2 * d, 0.4 * d), 1.0, w=12)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("شايل ابنك ونازل السلم بسرعة", -1.0, px=84)
    elif i == 1: C("رجلك فلتت من على السلمة", 0.0, color=RED, px=90)
    elif i == 2: C("ومفيش إيد فاضية", 0.0, color=RED, px=104)
    elif i == 3: C("تقلك بيتنقل لقدام", 0.0, color=YEL, px=100)
    elif i == 4: C("جسمه بيداري السلمة", 0.0, color=RED, px=100)
    elif i == 5: C("هو اللي هيخبط الأول", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("إيد على الدرابزين", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("شيله على جنبك", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("ما تشيلش حاجة تانية… ونور السلم", 0.3, color=GREEN, px=76)
    elif i == 9: C("البس حاجة ما تزحلقش", 0.0, color=GREEN, px=98)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.3), "whoosh", 0.07), (when(5, 0.58), "boom", 0.14), (when(8, 0.5), "click", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s35", cfg=cfg)
