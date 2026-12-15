# -*- coding: utf-8 -*-
"""Physics of Danger daily short J83: a pot handle sticking out over the edge of the stove. The handle sits right at a
small child's reach; one pull and the pot tips over its edge and the boiling water pours down on the child. A child's
skin is thinner, so the same water burns deeper in seconds (scalds are the commonest burn in young children).
Rules: turn handles inward; cook on the back burners if you can; keep children away from the cooker while cooking;
for a scald, cool under lukewarm running water for twenty minutes and call the ambulance.
    python fisabil/cine/shorts/s83_pothandle.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid, KS
from s48_microwave import wisp
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S83_pot_handle.md")
PRE = "FS-P083"; SECTION = {3, 6, 10}
STY = FL - 190                                              # cooker top
ST0, ST1 = 330, 820                                         # cooker front .. back (side view, front on the left)
PX = 430                                                    # pot centre on the front burner
PW, PH = 110, 55                                           # pot half-width, height
HOT = (255, 120, 60)
KT = 1.6
KX = 150                                                    # the child
_R = np.random.default_rng(83).random((60, 4))


def cooker(c, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(ST0, STY, ST1, FL), 10, 10); fill(c, b, (24, 26, 34), a); stroke(c, b, WHITE, 6, a)
    ov = skia.Path(); ov.addRoundRect(skia.Rect.MakeLTRB(ST0 + 40, STY + 60, ST1 - 40, FL - 30), 10, 10); stroke(c, ov, DIM, 4, a, glow=0)
    for j in range(3): fill(c, circle(ST0 + 80 + 60 * j, STY + 30, 9), YEL, 0.7 * a)


def flame(c, x, t, a=1.0):
    for j in range(6):
        fx = x - 100 + 40 * j; h = 22 + 8 * math.sin(t * 13 + j)
        stroke(c, line((fx, STY), (fx, STY - h)), CYAN, 6, a, glow=0.9)


def pot(c, t, tilt=0.0, x=PX, level=0.75, handle_in=0.0, boil=1.0, a=1.0):
    """Side view pot; tilt (deg, negative = toward the front/left) about the front-bottom corner; handle sticks out
    to the front (left) unless handle_in. Returns the screen point of the handle end and the front lip."""
    pv = (x - PW, STY)
    c.save(); c.translate(*pv); c.rotate(tilt); c.translate(-pv[0], -pv[1])
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(x - PW, STY - PH * 2, x + PW, STY), 14, 14)
    fill(c, body, (36, 38, 50), a); stroke(c, body, WHITE, 7, a)
    if level > 0 and abs(tilt) < 40:
        wl = STY - PH * 2 * level
        w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(x - PW + 8, wl, x + PW - 8, STY - 8)); fill(c, w, HOT, 0.35 * a)
        for j in range(8 if boil else 0):
            q = _R[j]; ph = (t * (1 + q[0]) + q[1]) % 1.0
            stroke(c, circle(x - PW + 20 + q[2] * (2 * PW - 40), lerp(STY - 20, wl + 10, ph), 6 + 6 * q[3]), WHITE, 3, a * boil, glow=0.3)
    hl = lerp(-1, 1, smooth(handle_in))
    hy = STY - PH * 1.1
    stroke(c, line((x + hl * PW, hy), (x + hl * (PW + 120), hy)), YEL, 16, a, glow=0.5)
    c.restore()
    r = math.radians(tilt)
    def P(px, py):
        dx, dy = px - pv[0], py - pv[1]
        return (pv[0] + dx * math.cos(r) - dy * math.sin(r), pv[1] + dx * math.sin(r) + dy * math.cos(r))
    return P(x + hl * (PW + 115), hy), P(x - PW, STY - PH * 2)


def spill(c, lip, t, k, ground=FL, a=1.0):
    """Boiling water leaving the lip and falling under gravity (parabolas of drops)."""
    if k <= 0.01: return
    for j in range(40):
        q = _R[j % 60]; ph = (t * (1.1 + q[0]) + q[1]) % 1.0; tt = ph * 0.7
        x = lip[0] - (120 + 160 * q[2]) * tt; y = lip[1] - 60 * tt + 0.5 * 2800 * tt * tt
        if y > ground: continue
        glow_blob(c, x, y, 12 + 8 * q[3], HOT if j % 3 else WHITE, 0.9 * k * a)
    for j in range(3): wisp(c, lip[0] - 80 - 50 * j, ground - 60, t + j, a=k * a, h=260)


def toddler(c, t, x=KX, hand=None, fear=0.0, a=1.0):
    kid(c, (x, FL - 44 * KT), KT, t, a, f=1, hands=(hand, hand), fear=fear, gaze=0.8)


def top_cooker(c, t, pos=0, turn=0.0, a=1.0):
    """Cooker from above: four burners (front row at the bottom of the screen); pot on burner pos with its handle
    turned from pointing out over the front edge (turn 0) to pointing inward (turn 1)."""
    x0, x1, y0, y1 = 220, 860, 820, 1460
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), 24, 24); fill(c, b, (24, 26, 34), a); stroke(c, b, WHITE, 6, a)
    stroke(c, line((x0 - 40, y1 + 40), (x1 + 40, y1 + 40)), DIM, 4, a, glow=0)
    B = [(380, 1290), (700, 1290), (380, 990), (700, 990)]
    for bx, by in B: stroke(c, circle(bx, by, 90), DIM, 5, a, glow=0)
    return B


def pot_top(c, x, y, ang, t, a=1.0):
    fill(c, circle(x, y, 120), (36, 38, 50), a); stroke(c, circle(x, y, 120), WHITE, 7, a); fill(c, circle(x, y, 96), HOT, 0.25 * a)
    for j in range(3): wisp(c, x - 30 + 30 * j, y - 30, t + j, a=0.6 * a, h=120, n=2)
    r = math.radians(ang)
    stroke(c, line((x + 120 * math.cos(r), y + 120 * math.sin(r)), (x + 290 * math.cos(r), y + 290 * math.sin(r))), YEL, 18, a, glow=0.5)


def skin(c, x, y, thick, k, a=1.0, who="adult"):
    """Skin block: epidermis + dermis of the given thickness; heat front (orange) creeps down k of a fixed depth."""
    w = 300
    layers = [(thick * 0.25, (230, 190, 170)), (thick * 0.75, (200, 120, 120))]
    yy = y
    for h, colr in layers:
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - w / 2, yy, x + w / 2, yy + h)); fill(c, p, colr, 0.5 * a); stroke(c, p, colr, 4, a, glow=0.2)
        yy += h
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - w / 2, yy, x + w / 2, y + 420)); fill(c, p, (240, 220, 140), 0.25 * a); stroke(c, p, (240, 220, 140), 3, a, glow=0)
    d = 220 * k
    hb = skia.Path(); hb.addRect(skia.Rect.MakeLTRB(x - w / 2 + 6, y, x + w / 2 - 6, y + d)); fill(c, hb, HOT, 0.45 * a)
    for j in range(5): arrow(c, x - 120 + 60 * j, y - 120, x - 120 + 60 * j, y - 20, HOT, 5, a, head=14)
    if who == "adult": man(c, x, t=0.0, a=a, y=y + 560, s=0.6, facing=0)
    else: kid(c, (x, y + 560 - 44 * 0.8), 0.8, 0.0, a, f=0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the pot boils on the flame, its handle sticking out
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.35, 1.5, k), 480, FL - 260, t=t); dark(c); floor(c)
        cooker(c); flame(c, PX, t); pot(c, t)
        wisp(c, PX, STY - 2 * PH - 10, t, h=200, n=4)
        glow_blob(c, PX - PW - 120, STY - PH * 1.1, 60, YEL, 0.5 * (0.5 + 0.5 * math.sin(t * 6)))
    elif i == 1:                                 # your little one saw the handle and reached up
        k = smooth(seg(u, 0.4 * d, 0.9 * d))
        cam(c, 1.35, 400, FL - 230, t=t); dark(c); floor(c)
        cooker(c); flame(c, PX, t); hend, lip = pot(c, t)
        wisp(c, PX, STY - 2 * PH - 10, t, h=200, n=4)
        x = lerp(60, KX, smooth(seg(u, 0.0, 0.4 * d)))
        toddler(c, t, x=x, hand=mix((x + 20, FL - 120), hend, k) if u > 0.4 * d else None)
    elif i == 2:                                 # and pulled the pot, and the boiling water fell on him
        k = smooth(seg(u, 0.0, 0.3 * d))
        cam(c, 1.3, 400, FL - 260, t=t, shake=0.8 * k); dark(c); floor(c)
        cooker(c); flame(c, PX, t)
        hend, lip = pot(c, t, tilt=-70 * k, level=0.75 * (1 - k))
        spill(c, lip, t, seg(u, 0.15 * d, 0.3 * d))
        toddler(c, t, x=KX - 40 * k, hand=hend if k < 0.3 else None, fear=k)
        glow_blob(c, 540, 960, 900, RED, 0.12 * k)
    elif i == 3:                                 # the pot handle is exactly at the height of the child
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.5, 360, FL - 230, t=t); dark(c); floor(c)
        cooker(c); hend, lip = pot(c, t, boil=0.5)
        toddler(c, t, x=KX + 20)
        for j in range(20):
            x0 = lerp(80, hend[0], j / 20); x1 = lerp(80, hend[0], (j + 0.5) / 20)
            stroke(c, line((x0, hend[1]), (x1, hend[1])), GREEN, 5, k, glow=0.6)
        fill(c, circle(hend[0], hend[1], 16), GREEN, k)
    elif i == 4:                                 # pull it, the pot tips over and what's inside pours on him
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.3, 440, FL - 300, t=t); dark(c); floor(c)
        cooker(c)
        hend, lip = pot(c, t, tilt=-70 * k, level=0.75 * (1 - k))
        arrow(c, hend[0] + 20, hend[1] - 40, hend[0] - 20, hend[1] + 120, YEL, 7, seg(u, 0.0, 0.2 * d), head=20)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(PX - PW - 200, STY - 200, PX - PW + 200, STY + 200), -80, -60)
        stroke(c, arc, RED, 6, seg(u, 0.2 * d, 0.4 * d), glow=0.6)
        spill(c, lip, t, seg(u, 0.45 * d, 0.6 * d))
    elif i == 5:                                 # a child's skin is thinner, so boiling water burns it deeper in seconds
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        skin(c, 300, 860, 260, k, who="adult"); skin(c, 780, 860, 130, k, who="child")
        ring(c, 540, 700, 60, k, "ثواني", YEL, px=34)
    elif i == 6:                                 # one: always turn the pot handle inward
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.0, CX, 1180, t=t); dark(c)
        B = top_cooker(c, t)
        pot_top(c, *B[0], lerp(90, -90, k), t)
        hd = (B[0][0] + 290 * math.cos(math.radians(lerp(90, -90, k))), B[0][1] + 290 * math.sin(math.radians(lerp(90, -90, k))))
        fill(c, circle(*hd, 26), WHITE, 0.9)
        check(c, 860, 760, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: cook on the back burners if you can
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1180, t=t); dark(c)
        B = top_cooker(c, t)
        pot_top(c, lerp(B[0][0], B[2][0], k), lerp(B[0][1], B[2][1], k), -90, t)
        for j in range(4): stroke(c, circle(B[2][0], B[2][1], 100 + 6 * j), GREEN, 3, seg(u, 0.6 * d, 0.8 * d), glow=0.5)
        check(c, 860, 760, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: keep the kids away from the cooker while you cook
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, 560, FL - 400, t=t); dark(c); floor(c)
        cooker(c); flame(c, PX, t); pot(c, t, handle_in=1.0)
        man(c, 900, t, facing=-1, gaze=0.4, hands=(None, (ST1 - 20, STY - 160)))
        zx = lerp(ST0 - 20, ST0 - 160, k)
        stroke(c, line((zx, FL + 10), (ST0, FL + 10)), RED, 10, k, glow=0.6)
        toddler(c, t, x=lerp(250, 90, k))
        check(c, 150, FL - 520, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # if he's scalded: the burn under lukewarm water twenty minutes, and the ambulance
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.2, 560, FL - 300, t=t); dark(c); floor(c)
        sk = skia.Path(); sk.addRoundRect(skia.Rect.MakeLTRB(380, FL - 330, 860, FL - 260), 10, 10); fill(c, sk, (30, 32, 42)); stroke(c, sk, WHITE, 6)
        stroke(c, line((620, FL - 560), (620, FL - 480)), WHITE, 10); stroke(c, line((620, FL - 560), (560, FL - 560)), WHITE, 10)
        arm = (610, FL - 360)
        kid(c, (480, FL - 44 * KS), KS, t, f=1, hands=(arm, arm))
        for j in range(8):
            f = ((j / 8) + t * 1.5) % 1.0
            fill(c, circle(620 + 4 * math.sin(j), lerp(FL - 478, arm[1] - 10, f), 7), CYAN, 0.9)
        man(c, 820, t, facing=-1, gaze=0.5, hands=((690, FL - 440), (700, FL - 430)))
        ring(c, 300, FL - 640, 90, k, "عشرين دقيقة", YEL, px=30)
        phone(c, 860, FL - 700, 0.4 * smooth(seg(u, 0.5 * d, 0.7 * d)) + 0.01, t, ringing=seg(u, 0.5 * d, 0.7 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الحلة بتغلي… وإيدها طالعة لبره", -1.0, color=RED, px=80)
    elif i == 1: C("ابنك شاف الإيد… ومد إيده", 0.0, px=88)
    elif i == 2: C("شد الحلة… والمية المغلية وقعت عليه", 0.0, color=RED, px=70)
    elif i == 3: C("إيد الحلة على قد طول الطفل بالظبط", 0.0, color=YEL, px=70)
    elif i == 4: C("يشدها… الحلة تتقلب عليه", 0.0, color=RED, px=88)
    elif i == 5: C("جلد الطفل أرق… بيتحرق أعمق", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("لف إيد الحلة لجوه دايما", 0.3, color=GREEN, px=86)
    elif i == 7: step(c, u, 2); C("اطبخ على العيون اللي ورا", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("العيال بعيد عن البوتاجاز", 0.3, color=GREEN, px=86)
    elif i == 9: C("مية فاترة عشرين دقيقة… والإسعاف", 0.0, color=CYAN, px=74)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.1), "boom", 0.08), (when(6, 0.3), "click", 0.08), (when(9, 0.55), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s83", cfg=cfg)
