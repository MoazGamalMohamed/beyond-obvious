# -*- coding: utf-8 -*-
"""Physics of Danger daily short J27: drowning is silent (the instinctive drowning response).
    python fisabil/cine/shorts/s27_drowning.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s13_cleaners import lungs
from neon_j02 import buoy

SCRIPT = os.path.join(HERE, "films", "shorts", "S27_silent_drowning.md")
PRE = "FS-P027"; SECTION = {3, 6, 10}
WL = 1240; SHORE = 1250                                     # water line; sand level
KX = 720; KS = 1.0                                         # the child in the water
_R = np.random.default_rng(27).random((60, 4))


def beach(c, t, a=1.0, fa=0.24):
    dark(c); sky(c, t, 0.7)
    water(c, WL, t, a, amp=8, x0=300, fa=fa)
    p = skia.Path(); p.moveTo(-700, SHORE); p.lineTo(260, SHORE); p.lineTo(470, H + 600); p.lineTo(-700, H + 600); p.close()
    fill(c, p, (40, 34, 24), a); stroke(c, line((-700, SHORE), (260, SHORE), (470, H + 600)), SAND, 6, a, glow=0.5)

def kid(c, x, t, s=KS, sink=0.0, a=1.0, fear=0.8, tilt=-22, wl=WL):
    """Upright in the water, head back, mouth at the surface, arms pressing down at the sides, no kicking."""
    bob = 10 * math.sin(t * 3.1)
    hip = (x, wl + (166 - 0) * s + bob + 120 * sink)
    ph = t * 6.0
    hands = ((x - 95 * s, hip[1] - 70 * s + 14 * math.sin(ph)), (x + 95 * s, hip[1] - 70 * s + 14 * math.sin(ph + 0.5)))
    figure(c, hip, s, t, a, facing=1, head_tilt=tilt, gaze=-0.3, fear=fear, hands=hands, arm_len=58,
           feet=((x - 6 * s, hip[1] + 60 * s), (x + 8 * s, hip[1] + 60 * s)))
    return hip

def parent(c, x, t, a=1.0, **kw):
    man(c, x, t, y=SHORE, s=1.5, a=a, **kw)

def bubble(c, x, y, w, h, a=1.0, color=WHITE, tail=1):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 40, 40)
    fill(c, p, (20, 20, 28), 0.9 * a); stroke(c, p, color, 6, a, glow=0.6)
    stroke(c, line((x + tail * 20, y + h / 2), (x + tail * 60, y + h / 2 + 60)), color, 6, a)

def surface_water(c, t, a=1.0):
    water(c, WL, t, a, amp=8, x0=300, fa=0.5)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your child in the sea, two metres from you
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.35, 1.55, k), 460, 1150, t=t); beach(c, t)
        parent(c, 200, t, facing=1, gaze=0.2)
        kid(c, KX, t, fear=0.3, tilt=0, sink=-0.3)
        surface_water(c, t)
        stroke(c, line((260, WL - 330), (KX - 60, WL - 330)), YEL, 5, seg(u, 0.3 * d, 0.6 * d), glow=0.8, dash=(20, 14))
        tx(c, ar_num(2) + " متر", (260 + KX) / 2, WL - 390, 64, YEL, seg(u, 0.3 * d, 0.6 * d), 1, maxw=400)
    elif i == 1:                                 # no scream, no waving: you think he is playing
        cam(c, 1.4, 460, 1130, t=t); beach(c, t)
        parent(c, 200, t, facing=1, gaze=0.4, hands=(None, at(200, 1, 40, -70, y=SHORE, s=1.5)))
        kid(c, KX, t, fear=0.7)
        surface_water(c, t)
        a_ = seg(u, 0.1 * d, 0.3 * d)
        bubble(c, KX - 90, WL - 430, 240, 140, a_, DIM)
        xmark(c, KX - 90, WL - 430, 50, seg(u, 0.25 * d, 0.45 * d), a_, w=10)
        stroke(c, line((KX + 40, WL - 300), (KX + 70, WL - 420)), DIM, 6, 0.6 * a_)
        xmark(c, KX + 70, WL - 450, 40, seg(u, 0.45 * d, 0.65 * d), a_, w=9)
    elif i == 2:                                 # but he is drowning in front of you
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(2.0, 2.4, k), KX, WL - 60, t=t, shake=2 * k); beach(c, t)
        kid(c, KX, t, fear=1.0, sink=0.3 * k)
        surface_water(c, t)
        bubbles(c, KX + 30, WL + 60, t, n=6, rise=120, spread=26)
        glow_blob(c, KX, WL - 80, 260, RED, 0.25 + 0.2 * k)
    elif i == 3:                                 # every breath goes to breathing, not to calling
        k = seg(u, 0.05 * d, 0.9 * d)
        cam(c, 1.0, CX, 960, t=t); dark(c)
        br = 0.5 + 0.5 * math.sin(t * 5.0)
        lungs(c, 380, 1150, 1.4 * (0.9 + 0.1 * br))
        for j in range(3):
            ph = (t * 0.8 + j / 3) % 1.0
            arrow(c, 380, 760 + 200 * ph, 380, 800 + 200 * ph, CYAN, 8, math.sin(ph * math.pi), head=22)
        bubble(c, 790, 1100, 300, 170, 1.0, DIM)
        for m in range(3): c.drawCircle(720 + 70 * m, 1100, 14, skia.Paint(AntiAlias=True, Color=col(DIM)))
        xmark(c, 790, 1100, 80, seg(u, 0.3 * d, 0.55 * d), 1.0, w=14)
    elif i == 4:                                 # arms press the water down to lift the mouth
        cam(c, 1.0, CX, 1060, t=t); beach(c, t, fa=0.15)
        s = 2.2; hip = kid(c, CX, t, s=s, fear=0.8, wl=1000)
        water(c, 1000, t, 1.0, amp=8, fa=0.45)
        for sg in (-1, 1):
            hx = CX + sg * 70 * s
            for j in range(2):
                ph = (t * 1.4 + j / 2) % 1.0
                arrow(c, hx + sg * 30, 1080 + 160 * ph, hx + sg * 30, 1160 + 160 * ph, CYAN, 9, math.sin(ph * math.pi), head=24)
        mo = point(hip, s, 1, 0, 42, -166)
        arrow(c, mo[0] + 140, mo[1] + 60, mo[0] + 140, mo[1] - 120, YEL, 10, 0.6 + 0.4 * math.sin(t * 6), head=28)
    elif i == 5:                                 # so he cannot wave, and this lasts about a minute
        k = seg(u, 0.0, d)
        cam(c, 1.6, KX, 1120, t=t); beach(c, t)
        kid(c, KX, t, fear=1.0, sink=0.25 * k)
        surface_water(c, t)
        clk = (KX - 150, 900)
        fill(c, circle(*clk, 110), (16, 16, 22)); stroke(c, circle(*clk, 110), WHITE, 6, 1.0)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(clk[0] - 110, clk[1] - 110, clk[0] + 110, clk[1] + 110), -90, 359.9 * k)
        stroke(c, arc, RED, 14, 1.0, glow=1.0)
        tx(c, ar_num(int(60 * k)) + " ث", clk[0], clk[1] + 10, 60, RED, 1.0, 1, maxw=200)
    elif i == 6:                                 # one: know the look
        k = seg(u, 0.05 * d, 0.9 * d)
        cam(c, 1.0, CX, 1060, t=t); beach(c, t, fa=0.15)
        s = 2.0; hip = kid(c, 440, t, s=s, fear=0.8, wl=1100)
        water(c, 1100, t, 1.0, amp=8, fa=0.45)
        hd = point(hip, s, 1, 0, 0, -193); mo = point(hip, s, 1, 0, 42, -166); ft = (440, hip[1] + 60 * s)
        for j, (p, lab) in enumerate(((hd, "راس لورا"), (mo, "بق على سطح المية"), (ft, "ولا رفس"))):
            a_ = seg(k, j / 3, j / 3 + 0.15); y = 820 + 330 * j
            if a_ <= 0: continue
            stroke(c, line((p[0] + 60, p[1]), (690, y)), YEL, 4, a_, glow=0.6)
            tx(c, lab, 830, y, 56, YEL, a_, 1, maxw=330)
    elif i == 7:                                 # two: ask loudly "are you OK?" no answer: act
        k = smooth(seg(u, 0.55 * d, 0.95 * d))
        cam(c, 1.4, 460, 1130, t=t); beach(c, t)
        px = lerp(200, 330, k)
        parent(c, px, t, facing=1, gaze=0.3, walk=1.0 if 0 < k < 1 else 0.0,
               hands=(at(px, 1, 60, -170, y=SHORE, s=1.5), None) if k == 0 else (None, None))
        kid(c, KX, t, fear=1.0)
        surface_water(c, t)
        a_ = seg(u, 0.05 * d, 0.2 * d) * (1 - seg(u, 0.6 * d, 0.7 * d))
        bubble(c, 420, WL - 330, 400, 150, a_, YEL, tail=-1); tx(c, "انت كويس؟", 420, WL - 330, 64, YEL, a_, 1, maxw=360)
    elif i == 8:                                 # three: call the lifeguard, throw something that floats
        k = smooth(seg(u, 0.25 * d, 0.75 * d))
        cam(c, 1.15, 450, 1150, t=t); beach(c, t)
        tw = skia.Path(); tw.addRect(skia.Rect.MakeLTRB(20, SHORE - 330, 180, SHORE - 230)); stroke(c, tw, ORANGE, 6, 1.0)
        for x in (40, 160): stroke(c, line((x, SHORE - 230), (x, SHORE)), WHITE, 6, 1.0)
        man(c, 100, t, y=SHORE - 330, s=0.9, facing=1, hands=(None, at(100, 1, 60, -200, y=SHORE - 330, s=0.9)))
        parent(c, 300, t, facing=1, hands=(None, at(300, 1, 70, lerp(-160, -60, k), y=SHORE, s=1.5)))
        bx = lerp(430, KX + 40, k); by = lerp(SHORE - 380, WL, k) - 300 * math.sin(k * math.pi)
        kid(c, KX, t, fear=lerp(1.0, 0.3, seg(k, 0.95, 1.0)))
        surface_water(c, t)
        buoy(c, bx, by, 50, t)
        if k >= 1: splash(c, KX + 40, WL, seg(u, 0.75 * d, 0.9 * d))
    elif i == 9:                                 # a drowning person is silent
        cam(c, 1.8, KX, 1140, t=t); beach(c, t)
        kid(c, KX, t, fear=1.0, sink=0.15)
        surface_water(c, t)
        sp = (KX - 200, 960)
        s_ = skia.Path(); s_.addRect(skia.Rect.MakeLTRB(sp[0] - 60, sp[1] - 30, sp[0] - 20, sp[1] + 30)); stroke(c, s_, WHITE, 6, 1.0)
        cone = skia.Path(); cone.moveTo(sp[0] - 20, sp[1] - 30); cone.lineTo(sp[0] + 30, sp[1] - 70); cone.lineTo(sp[0] + 30, sp[1] + 70); cone.lineTo(sp[0] - 20, sp[1] + 30)
        stroke(c, cone, WHITE, 6, 1.0)
        xmark(c, sp[0] + 90, sp[1], 36, seg(u, 0.2 * d, 0.4 * d), 1.0, w=9)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("على بعد مترين منك", -1.0, px=100)
    elif i == 1: C("مش بيصرخ… ومش بيشاور", 0.0, px=92)
    elif i == 2: C("بس هو بيغرق قدامك", 0.0, color=RED, px=100)
    elif i == 3: C("كل نفس عشان يتنفس", 0.0, color=CYAN, px=96)
    elif i == 4: C("دراعاته بتزق المية لتحت", 0.0, color=CYAN, px=90)
    elif i == 5: C("تقريبا دقيقة", 0.0, color=RED, px=110)
    elif i == 6: step(c, u, 1); C("اعرف الشكل", 0.3, color=GREEN, px=110)
    elif i == 7: step(c, u, 2); C("ما ردش؟ اتحرك", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("ارمي له حاجة بتعوم", 0.3, color=GREEN, px=96)
    elif i == 9: C("اللي بيغرق… ساكت", 0.0, color=RED, px=104)


def cfg():
    return cfg_default("water", sfx=[(when(2, 0.1), "boom", 0.07), (when(8, 0.75), "drop", 0.12), (when(7, 0.1), "rise", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s27", cfg=cfg)
