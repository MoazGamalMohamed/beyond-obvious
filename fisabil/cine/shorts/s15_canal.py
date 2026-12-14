# -*- coding: utf-8 -*-
"""Physics of Danger daily short J15: a child in the canal. Reach, throw, don't go in.
    python fisabil/cine/shorts/s15_canal.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S15_kid_canal.md")
PRE = "FS-P015"; SECTION = {3, 6, 10}
WL = 1240                                                  # water line
BANK = 1010                                                # top of both banks
LB, RB = 400, 940                                          # where each bank meets the water
MUD = (90, 70, 40); WEED = (90, 200, 110); JER = (255, 180, 60)
_R = np.random.default_rng(15).random((60, 4))
KS = 0.85                                                  # the child


def canal(c, t, a=1.0, under=0.0):
    dark(c); sky(c, t, 0.5)
    water(c, WL, t, 0.9 * a, amp=8, fa=0.20 + 0.1 * under, bottom=1720)
    for sg, edge in ((-1, LB), (1, RB)):
        top = edge + sg * 170; foot = edge - sg * 100; far = sg * 3000
        p = skia.Path(); p.moveTo(far, BANK); p.lineTo(top, BANK); p.lineTo(edge, WL + 60); p.lineTo(foot, 1720)
        p.lineTo(foot, H + 600); p.lineTo(far, H + 600); p.close()
        fill(c, p, (30, 27, 22), a)
        stroke(c, line((far, BANK), (top, BANK), (edge, WL + 60), (foot, 1720)), SAND, 6, a, glow=0.5)
        for j in range(4):                                  # reeds on the bank
            rx = top + sg * (30 + 60 * j); stroke(c, line((rx, BANK), (rx + 10 * math.sin(t + j), BANK - 60 - 15 * (j % 3))), WEED, 4, a * 0.8, glow=0.4)
    m = skia.Path(); m.addRect(skia.Rect.MakeLTRB(-200, 1720, W + 200, H + 600)); fill(c, m, MUD, 0.35 * a)
    stroke(c, line((-200, 1720), (W + 200, 1720)), MUD, 6, a, glow=0.4)
    for j in range(7):                                      # weeds from the mud
        wx = LB + 80 + 70 * j; p = skia.Path(); p.moveTo(wx, 1720)
        for k in range(1, 6): p.lineTo(wx + 18 * math.sin(t * 1.4 + k + j), 1720 - 45 * k)
        stroke(c, p, WEED, 5, 0.7 * a, glow=0.5)
    for j in range(5):                                      # the current
        ph = (t * 0.5 + j / 5) % 1.0
        arrow(c, LB + 60 + 420 * ph, 1380 + 60 * j, LB + 140 + 420 * ph, 1380 + 60 * j, CYAN, 5, 0.35 * math.sin(ph * math.pi) * a, head=14)

def swimmer(c, x, t, s=KS, a=1.0, look=-1, fear=1.0, arms="wave", rise=70, wl=WL, red=0.0):
    f = -1 if look < 0 else 1
    hip = (x, wl - rise * s + 193 * s + 6 * math.sin(t * 2.6))
    sh = point(hip, s, f, 0, 6, -92)
    if arms == "wave": hands = (None, (sh[0] + (34 + 18 * math.sin(t * 9)) * s * f, sh[1] - 118 * s))
    elif arms == "thrash":
        ph = t * 10; R_ = 84 * s
        hands = tuple((sh[0] + f * R_ * math.cos(ph + k * math.pi), sh[1] - R_ * abs(math.sin(ph + k * math.pi))) for k in (1, 0))
    else: hands = arms
    figure(c, hip, s, t, a, facing=f, gaze=look, fear=fear, red=red, hands=hands, arm_len=62 if arms == "wave" else 52,
           feet=((x - 10 * s, hip[1] + 56 * s), (x + 14 * s, hip[1] + 50 * s)))
    return hip

def head_of(hip, s, f=1): return point(hip, s, f, 0, 0, -193)

def lie(c, x, t, reach=None, a=1.0, s=1.3, shout=0.0):
    """Lying flat on the bank, head toward the water (+x), one arm reaching to `reach`."""
    hip = (x, BANK - 26 * s)
    figure(c, hip, s, t, a, facing=1, lean=88, gaze=0.3, arm_len=58, leg_len=36,
           feet=((x - 150 * s, BANK - 8), (x - 140 * s, BANK - 4)), hands=((x + 60 * s, BANK - 4), reach))
    return hip

def jerrycan(c, x, y, s, t, a=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(-60, -80, 60, 80), 14, 14); fill(c, p, (40, 30, 14), a); stroke(c, p, JER, 6, a, glow=0.9)
    stroke(c, line((-30, -80), (-10, -110), (30, -110)), JER, 6, a, glow=0.6); stroke(c, line((-40, -40), (40, 40)), JER, 4, 0.6 * a, glow=0)
    c.restore()

def shout_arcs(c, x, y, t, a=1.0):
    for k in range(3):
        ph = (t * 1.6 + k / 3) % 1.0; r = 40 + 160 * ph
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -40, 80); stroke(c, p, YEL, 6, a * (1 - ph), glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the child thrashing in the canal; you on the bank, the only one who saw
        k = smooth(seg(u, 0.0, 0.6 * d))
        cam(c, lerp(1.0, 1.08, seg(u, 0, d)), CX, 1040, t=t); canal(c, t)
        swimmer(c, 700, t, arms="thrash", rise=60)
        splash(c, 700, WL, 0.5 + 0.3 * math.sin(t * 8))
        x = lerp(-60, 170, k)
        man(c, x, t, y=BANK, s=1.3, facing=1, walk=1.0 * (k < 1), fear=0.8 * k, gaze=0.6)
    elif i == 1:                                 # every instinct says jump: the ghost of him dives
        k = smooth(seg(u, 0.2 * d, 0.85 * d))
        cam(c, 1.15, 430, 980, t=t); canal(c, t)
        swimmer(c, 720, t, arms="thrash", rise=60)
        man(c, 200, t, y=BANK, s=1.3, facing=1, lean=18, fear=0.6, hands=(at(200, 1, 70, -60, y=BANK, s=1.3), at(200, 1, 70, -60, y=BANK, s=1.3)))
        gx = lerp(220, 600, k); gy = lerp(BANK - 60, WL + 40, ein(k))
        figure(c, (gx, gy), 1.3, t, 0.35 * (1 - seg(k, 0.85, 1.0)), facing=1, lean=lerp(20, 120, k), arm_len=62,
               hands=((gx + 200, gy + 40), (gx + 210, gy + 20)), glow=False)
        if k > 0.85: splash(c, 600, WL, seg(k, 0.85, 1.0))
    elif i == 2:                                 # two go down instead of one
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.2, 660, 1100, t=t); canal(c, t)
        for x, s in ((580, 1.1), (760, KS)):
            swimmer(c, x, t, s=s, arms="thrash", rise=lerp(60, -20, k))
            bubbles(c, x, WL + 60, t, n=6, rise=120, spread=30)
        tx(c, "٢", 900, 900, 220, RED, seg(u, 0.4 * d, 0.6 * d), back(seg(u, 0.4 * d, 0.7 * d)), maxw=300)
    elif i == 3:                                 # the drowning child grabs whatever is in front of him... you
        cam(c, 1.6, 650, 1060, t=t); canal(c, t)
        ah = (600, WL - 60 * 1.1 + 193 * 1.1)
        hd = head_of(ah, 1.1)
        swimmer(c, 600, t, s=1.1, look=1, fear=0.8, arms="thrash", rise=60)
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        sh = (hd[0] + 20, hd[1] + 70)
        kx = lerp(780, 690, k)
        swimmer(c, kx, t, s=KS, look=-1, fear=1.0, red=0.3, arms=(mix((kx - 60, WL - 200), sh, k), mix((kx - 40, WL - 230), (sh[0] + 10, sh[1] - 10), k)), rise=lerp(70, 110, k))
    elif i == 4:                                 # climbs on you for air and pushes you under
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.5, 650, 1120, t=t); canal(c, t, under=0.3)
        ah = swimmer(c, 620, t, s=1.1, look=1, fear=1.0, red=0.4 * k, arms="thrash", rise=lerp(60, -70, k))
        hd = head_of(ah, 1.1)
        swimmer(c, 660, t, s=KS, look=-1, fear=1.0, arms=((hd[0] - 10, hd[1] - 30), (hd[0] + 30, hd[1] - 20)), rise=lerp(110, 170, k))
        bubbles(c, hd[0], hd[1], t, n=8, rise=180, spread=40, a=k)
        arrow(c, 880, WL - 40, 880, WL + 220, RED, 9, k, head=28)
    elif i == 5:                                 # under the water: the mud and the weeds hold your feet
        cam(c, 2.0, 640, 1560, t=t); canal(c, t, under=0.5)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        hip = (640, 1720 - LEG * 1.1 + 40 * k)
        figure(c, hip, 1.1, t, 1.0, facing=1, fear=1.0, gaze=-0.6, arm_len=52, feet=((620, 1720 + 30 * k), (664, 1724 + 30 * k)),
               hands=((560, hip[1] - 160 - 30 * math.sin(t * 5)), (720, hip[1] - 170 + 30 * math.sin(t * 5))))
        for j in range(5):
            wx = 600 + 20 * j; p = skia.Path(); p.moveTo(wx, 1740)
            for m_ in range(1, 6): p.lineTo(wx + 22 * math.sin(m_ * 1.7 + j + t * 2) * k, 1740 - 22 * m_ * k)
            stroke(c, p, WEED, 6, 1.0, glow=0.8)
        c.drawRect(skia.Rect.MakeLTRB(400, 1720, 900, 1800), skia.Paint(Color=col(MUD, 0.55)))
        bubbles(c, 650, hip[1] - 200, t, n=8, rise=220, spread=40)
    elif i == 6:                                 # one: shout for help, then lie flat at the edge
        w = 0.45 * d; k = smooth(seg(u, w, w + 0.6))
        cam(c, 1.3, 500, 980, t=t); canal(c, t)
        swimmer(c, 740, t, arms="wave", rise=70)
        if u < w:
            man(c, 200, t, y=BANK, s=1.3, facing=1, lean=-6, hands=(at(200, 1, 60, -160, y=BANK, s=1.3), at(200, 1, 64, -170, y=BANK, s=1.3)))
            m_ = at(200, 1, 44, -168, y=BANK, s=1.3); shout_arcs(c, m_[0] + 30, m_[1], t)
            shout_arcs(c, m_[0] - 120, m_[1], t + 0.3)
        else:
            lie(c, lerp(200, 170, k), t, reach=None)
            arrow(c, 120, BANK - 160, 120, BANK - 60, GREEN, 8, 1 - k, head=24)
    elif i == 7:                                 # two: reach out a stick, a shirt, anything long
        k = smooth(seg(u, 0.1 * d, 0.55 * d)); g = smooth(seg(u, 0.55 * d, 0.8 * d))
        cam(c, 1.3, 520, 980, t=t); canal(c, t)
        tip = (lerp(380, 690, k), lerp(BANK - 10, WL - 40, k))
        hp = lie(c, 160, t, reach=(330, BANK - 30))
        stroke(c, line((300, BANK - 30), tip), SAND, 10, 1.0, glow=0.6)
        kx = lerp(760, 720, g)
        swimmer(c, kx, t, arms=(None, mix((kx + 40, WL - 230), (tip[0] + 6, tip[1]), g)) if g > 0 else "wave", rise=70, look=-1)
        if g > 0.9: check(c, 880, 880, 70, seg(u, 0.8 * d, d))
    elif i == 8:                                 # three: throw something that floats: an empty jerrycan, a sealed bottle
        k = seg(u, 0.1 * d, 0.55 * d); g = smooth(seg(u, 0.6 * d, 0.85 * d))
        cam(c, 1.2, 540, 980, t=t); canal(c, t)
        throw = smooth(seg(u, 0.0, 0.15 * d))
        man(c, 190, t, y=BANK, s=1.3, facing=1, lean=10 * throw, hands=(None, at(190, 1, lerp(-30, 80, throw), lerp(-200, -190, throw), y=BANK, s=1.3)))
        jx = lerp(330, 640, k); jy = WL - 10 if k >= 1 else lerp(BANK - 260, WL - 10, k) - 380 * math.sin(k * math.pi)
        jerrycan(c, jx, jy + (6 * math.sin(t * 2.4) if k >= 1 else 0), 0.75, t, ang=lerp(0, 720, k) if k < 1 else 10)
        if 0.95 < k < 1.0: splash(c, jx, WL, 0.8)
        kx = 740
        swimmer(c, kx, t, arms=(None, mix((kx + 40, WL - 230), (jx + 40, WL - 50), g)) if g > 0 else "thrash", rise=lerp(60, 90, g), look=-1, fear=1 - 0.6 * g)
        if g > 0.9: check(c, 880, 880, 70, seg(u, 0.85 * d, d))
    elif i == 9:                                 # go in only with something that floats between you and him
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.35, 600, 1060, t=t); canal(c, t)
        ax = lerp(480, 560, k)
        jx = ax + 120
        swimmer(c, ax, t, s=1.1, look=1, fear=0.2, arms=((jx - 50, WL - 30), (jx - 40, WL - 40)), rise=60)
        jerrycan(c, jx, WL - 10 + 5 * math.sin(t * 2.4), 0.75, t, ang=10)
        swimmer(c, 790, t, look=-1, fear=0.5, arms=(None, mix((830, WL - 230), (jx + 50, WL - 40), k)), rise=80)
        for xx in (jx - 70, jx + 70): stroke(c, line((xx, WL - 140), (xx, WL + 80)), GREEN, 5, k, glow=1.0, dash=(14, 10))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("عيل وقع في الترعة", -1.0, px=100)
    elif i == 1: C("مخك بيقولك: انط وراه", 0.0, color=YEL, px=96)
    elif i == 2: C("اتنين بدل واحد", 0.0, color=RED, px=110)
    elif i == 3: C("بيتعلق في أي حاجة… حتى انت", 0.0, px=82)
    elif i == 4: C("بيطلع فوقك… ويغطسك", 0.0, color=RED, px=96)
    elif i == 5: C("الطين والحشايش تحت", 0.0, color=WEED, px=96)
    elif i == 6: step(c, u, 1); C("نادي… ونام جنب الحافة", 0.3, color=GREEN, px=90)
    elif i == 7: step(c, u, 2); C("مد له حاجة طويلة", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("ارمي له حاجة بتعوم", 0.3, color=JER, px=96)
    elif i == 9: C("حاجة بتعوم بينك وبينه", 0.3, color=GREEN, px=90)


def cfg():
    return cfg_default("water", sfx=[(when(0, 0.1), "drop", 0.12), (when(1, 0.8), "whoosh", 0.14), (when(2, 0.1), "boom", 0.10),
                                      (when(6, 0.1), "alarm", 0.08), (when(8, 0.1), "whoosh", 0.12), (when(8, 0.55), "drop", 0.16),
                                      (when(7, 0.6), "tick", 0.1)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s15", cfg=cfg)
