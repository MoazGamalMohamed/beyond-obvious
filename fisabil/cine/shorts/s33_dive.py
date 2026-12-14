# -*- coding: utf-8 -*-
"""Physics of Danger daily short J33: diving head first into shallow water. The head stops on the bottom, the body
keeps pushing, the neck folds (axial loading of the cervical spine).
    python fisabil/cine/shorts/s33_dive.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S33_shallow_dive.md")
PRE = "FS-P033"; SECTION = {3, 6, 10}
WL = 1150; BED = 1420                                       # water line, bottom of the shallow water
EDGE = 330                                                  # the bank / pool edge (land to the left)
MURK = (120, 140, 90)
_R = np.random.default_rng(33).random((60, 4))


def scene(c, t, a=1.0, bed=BED, murky=0.0):
    dark(c); sky(c, t, 0.6)
    water(c, WL, t, a, amp=7, x0=EDGE, fa=0.25 + 0.4 * murky, bottom=bed)
    if murky > 0:
        m = skia.Path(); m.addRect(skia.Rect.MakeLTRB(EDGE, WL + 20, W + 300, bed)); fill(c, m, MURK, 0.5 * murky * a)
    p = skia.Path(); p.moveTo(-600, WL - 40); p.lineTo(EDGE, WL - 40); p.lineTo(EDGE, H + 600); p.lineTo(-600, H + 600); p.close()
    fill(c, p, (34, 32, 30), a); stroke(c, line((-600, WL - 40), (EDGE, WL - 40), (EDGE, bed)), SAND, 6, a, glow=0.5)
    b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(EDGE, bed, W + 600, H + 600)); fill(c, b, (40, 34, 26), a)
    stroke(c, line((EDGE, bed), (W + 600, bed)), SAND, 6, a, glow=0.6)
    for j in range(6):                                       # stones on the bottom
        x = EDGE + 80 + 130 * j; stroke(c, circle(x, bed - 12, 16 + 8 * (j % 3)), SAND, 4, 0.6 * a, glow=0.2)

def diver(c, hip_, ang, t, s=1.5, a=1.0, fear=0.0, bend=0.0, red=0.0, glow=True):
    """Stretched dive: ang = body angle (0 upright, 180 head straight down); bend folds the head toward the chest."""
    hands = (point(hip_, s, 1, ang, 6, -255), point(hip_, s, 1, ang, 14, -250))
    if bend > 0: hands = (point(hip_, s, 1, ang, 60, -150), point(hip_, s, 1, ang, 70, -140))
    figure(c, hip_, s, t, a, facing=1, lean=ang, head_tilt=70 * bend, fear=fear, red=red, arm_len=56, leg_len=34,
           feet=(point(hip_, s, 1, ang, -6, 64), point(hip_, s, 1, ang, 6, 64)), hands=hands, glow=glow)

def spine(c, x, y, s, t, fold=0.0, cut=0.0, a=1.0):
    """Side view of the neck: skull, seven vertebrae and the spinal cord. fold bends the column, cut breaks the cord."""
    pts = [(x, y)]
    for j in range(1, 8):
        an = math.radians(fold * 10 * j)
        pts.append((pts[-1][0] + math.sin(an) * 52 * s, pts[-1][1] - math.cos(an) * 52 * s))
    for j, (px, py) in enumerate(pts[:-1]):
        hot = fold * (1 if 3 <= j <= 5 else 0.3)
        v = skia.Path(); v.addRoundRect(skia.Rect.MakeLTRB(px - 34 * s, py - 20 * s, px + 34 * s, py + 20 * s), 10 * s, 10 * s)
        fill(c, v, (40, 40, 48), a); stroke(c, v, RED if hot > 0.6 else WHITE, 5, a, glow=0.4 + hot)
    cord = skia.Path(); cord.moveTo(pts[0][0] - 46 * s, pts[0][1])
    for px, py in pts[1:]: cord.lineTo(px - 46 * s, py)
    stroke(c, cord, YEL if cut < 0.5 else RED, 9, a, glow=1.0, dash=(30, 18) if cut > 0.5 else None)
    an = math.radians(fold * 10 * 8); hd = (pts[-1][0] + math.sin(an) * 75 * s, pts[-1][1] - math.cos(an) * 75 * s)
    stroke(c, circle(hd[0], hd[1], 85 * s), WHITE, 6, a)
    if cut > 0: glow_blob(c, pts[4][0] - 46 * s, pts[4][1], 120 * s, RED, 0.6 * cut * a)
    return pts


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # he dives head first into water that is not deep
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        cam(c, lerp(1.1, 1.25, k), 520, 1180, t=t); scene(c, t)
        if k <= 0:
            man(c, lerp(80, 250, seg(u, 0.0, 0.2 * d)), t, y=WL - 40, s=1.4, facing=1, walk=1.0)
        else:
            x = lerp(260, 640, k); y = lerp(WL - 40 - 120 * 1.4, WL + 60, k) - 150 * math.sin(k * math.pi)
            diver(c, (x, y), lerp(40, 150, k), t, s=1.4)
            if k > 0.9: splash(c, 700, WL, seg(k, 0.9, 1.0))
    elif i == 1:                                 # the bottom was much closer than he thought
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.35, 640, 1240, t=t); scene(c, t)
        diver(c, (640, WL - 120 + 60 * k), 165, t, s=1.3)
        a_ = seg(u, 0.3 * d, 0.5 * d)
        arrow(c, 900, WL + 10, 900, BED - 10, YEL, 7, a_, head=20); arrow(c, 900, BED - 10, 900, WL + 10, YEL, 7, a_, head=20)
        tx(c, ar_num(1) + " متر", 980, (WL + BED) / 2, 52, YEL, a_, 1, maxw=200)
        stroke(c, line((660, WL + 40), (640, BED - 30)), RED, 5, 0.7 * k, glow=0.8, dash=(16, 10))
    elif i == 2:                                 # the neck took the whole blow
        k = smooth(seg(u, 0.0, 0.3 * d))
        cam(c, 1.7, 640, 1300, t=t, shake=10 * (1 - seg(u, 0.1 * d, 0.6 * d)) * (k > 0.9)); scene(c, t)
        hp = (640, BED - 150 * 1.3 - 60 * (1 - k))
        diver(c, hp, 175, t, s=1.3, bend=k, red=k)
        nk = point(hp, 1.3, 1, 175, 10, -124)
        glow_blob(c, nk[0], nk[1], 120, RED, 0.7 * k)
        bubbles(c, 640, BED - 40, t, n=8, rise=260, spread=40)
    elif i == 3:                                 # the body comes down fast and the head hits first
        k = seg(u, 0.0, d)
        cam(c, 1.4, CX, 1250, t=t); scene(c, t)
        y = lerp(WL - 120, BED - 260, (k * 1.3) % 1.0)
        diver(c, (CX, y), 180, t, s=1.3)
        for j in range(3): arrow(c, CX + 160, y - 100 + 60 * j, CX + 160, y - 20 + 60 * j, RED, 8, 0.9, head=24)
        hd = point((CX, y), 1.3, 1, 180, 0, -193)
        glow_blob(c, hd[0], hd[1], 90, YEL, 0.5)
    elif i == 4:                                 # the bottom stops the head, the whole body keeps pushing
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.4, CX, 1250, t=t); scene(c, t)
        hp = (CX, BED - 193 * 1.3 + 10)
        diver(c, hp, 180, t, s=1.3, bend=0.3 * k)
        hd = point(hp, 1.3, 1, 180, 0, -193)
        stroke(c, line((hd[0] - 60, BED + 4), (hd[0] + 60, BED + 4)), YEL, 10, 1.0, glow=1.0)
        for j in range(4):
            yy = hp[1] - 60 + 50 * j
            arrow(c, CX + 140, yy - 70, CX + 140, yy, RED, lerp(6, 12, k), 1.0, head=lerp(18, 30, k))
        xmark(c, hd[0] - 150, hd[1], 40, seg(u, 0.3 * d, 0.5 * d), 1.0, w=9)
    elif i == 5:                                 # the neck folds and the spinal cord can be cut in a second
        k = smooth(seg(u, 0.1 * d, 0.6 * d)); cut = seg(u, 0.6 * d, 0.75 * d)
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        spine(c, CX - 260, 1560, 2.0, t, fold=k, cut=cut)
    elif i == 6:                                 # one: go in feet first, always the first time
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.25, 540, 1200, t=t); scene(c, t)
        x = lerp(300, 450, k); y = lerp(WL - 40 - LEG * 1.4, WL + 140, ein(k))
        figure(c, (x, y), 1.4, t, 1.0, facing=1, arm_len=52, hands=(point((x, y), 1.4, 1, 0, -40, -120), point((x, y), 1.4, 1, 0, 50, -120)),
               feet=((x - 6, y + 60 * 1.4), (x + 10, y + 58 * 1.4)))
        if k > 0.7: splash(c, 450, WL, seg(k, 0.7, 1.0))
        check(c, 820, 900, 60, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: know the depth before you jump, murky water deceives
        k = smooth(seg(u, 0.3 * d, 0.8 * d))
        cam(c, 1.2, 580, 1240, t=t); scene(c, t, murky=1.0 - 0.7 * k)
        man(c, 230, t, y=WL - 40, s=1.4, facing=1, gaze=0.5, hands=(None, at(230, 1, 70, -40, y=WL - 40, s=1.4)))
        stroke(c, circle(700, BED - 40, 50), SAND, 6, k, glow=0.6); stroke(c, circle(800, BED - 30, 36), SAND, 6, k, glow=0.6)
        st = skia.Path(); st.moveTo(330, WL - 120); st.lineTo(620, BED - 10); stroke(c, st, WHITE, 6, 1.0)
        tx(c, "؟", 700, WL - 140, 100, YEL, 1 - k, 1, maxw=200)
    elif i == 8:                                 # three: head first only where it is more than three metres deep
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.6)
        deep = 1880
        water(c, WL, t, 1.0, amp=7, x0=EDGE, fa=0.3, bottom=deep)
        p = skia.Path(); p.moveTo(-600, WL - 40); p.lineTo(EDGE, WL - 40); p.lineTo(EDGE, H + 600); p.lineTo(-600, H + 600); p.close()
        fill(c, p, (34, 32, 30)); stroke(c, line((-600, WL - 40), (EDGE, WL - 40), (EDGE, deep)), SAND, 6, 1.0, glow=0.5)
        stroke(c, line((EDGE, deep), (W + 600, deep)), SAND, 6, 1.0, glow=0.6)
        arrow(c, 950, WL + 10, 950, deep - 10, GREEN, 7, 1.0, head=20); arrow(c, 950, deep - 10, 950, WL + 10, GREEN, 7, 1.0, head=20)
        tx(c, "+" + ar_num(3) + " متر", 850, (WL + deep) / 2, 60, GREEN, 1.0, 1, maxw=260)
        k = smooth(seg(u, 0.3 * d, 0.9 * d))
        x = lerp(260, 600, k); y = lerp(WL - 40 - 120 * 1.3, WL + 200, k) - 220 * math.sin(k * math.pi)
        diver(c, (x, y), lerp(40, 160, k), t, s=1.3)
    elif i == 9:                                 # a neck injury: do not move the head, call the ambulance
        cam(c, 1.2, 620, 1200, t=t); scene(c, t)
        hp = (780, WL + 10)
        figure(c, hp, 1.3, t, 1.0, facing=1, lean=-90, eyes=0.4, arm_len=52, leg_len=36,
               feet=((hp[0] + 250, WL + 20), (hp[0] + 240, WL + 30)), hands=((hp[0] + 60, WL + 40), (hp[0] + 80, WL + 20)))
        hd = point(hp, 1.3, 1, -90, 0, -193)
        hx = hd[0] - 30
        man(c, hx - 120, t, y=BED, s=1.3, facing=1, lean=30, hands=((hd[0] - 40, hd[1] - 50), (hd[0] - 40, hd[1] + 50)))
        for sg in (-1, 1): stroke(c, line((hd[0] - 70, hd[1] + sg * 70), (hd[0] + 10, hd[1] + sg * 70)), GREEN, 5, 0.8, glow=0.8)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نطيت براسك… والمية مش عميقة", -1.0, px=84)
    elif i == 1: C("القاع كان أقرب بكتير", 0.0, color=YEL, px=96)
    elif i == 2: C("رقبتك استلمت الخبطة كلها", 0.0, color=RED, px=88)
    elif i == 3: C("راسك أول حاجة بتخبط", 0.0, color=RED, px=96)
    elif i == 4: C("جسمك كله لسه بيزق من ورا", 0.0, color=RED, px=88)
    elif i == 5: C("الحبل الشوكي ممكن يتقطع", 0.0, color=RED, px=90)
    elif i == 6: step(c, u, 1); C("انزل برجليك الأول", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("اعرف العمق… المية العكرة بتخدع", 0.3, color=YEL, px=78)
    elif i == 8: step(c, u, 3); C("براسك؟ بس لو أكتر من تلاتة متر", 0.3, color=GREEN, px=78)
    elif i == 9: C("ما تحركش راسه… واطلب الإسعاف", 0.0, color=GREEN, px=84)


def cfg():
    return cfg_default("water", sfx=[(when(0, 0.85), "drop", 0.12), (when(2, 0.05), "boom", 0.14), (when(5, 0.6), "crackle", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s33", cfg=cfg)
