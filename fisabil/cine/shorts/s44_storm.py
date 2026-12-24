# -*- coding: utf-8 -*-
"""Physics of Danger daily short J44: a shower during a thunderstorm. Lightning that hits a house looks for the easiest
path to the ground; water pipes and electric wiring are that path, and so is anyone touching a tap or a charging phone.
    python fisabil/cine/shorts/s44_storm.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon import cloud, rain, bolt
from neon_j01 import phone
from s19_bath import current

SCRIPT = os.path.join(HERE, "films", "shorts", "S44_storm_shower.md")
PRE = "FS-P044"; SECTION = {3, 6, 10}
ROOF = (140, 940, 920, 700)                                 # eaves x0 x1, eaves y, peak y
HIT = (560, 720)                                            # where the bolt lands
PIPE = [(HIT[0], HIT[1] + 20), (200, 920), (200, 1000), (330, 1000), (330, 1060)]
GROUND_PIPE = [(200, 1000), (200, FL + 200)]
WIRE = [(HIT[0] + 20, HIT[1] + 30), (880, 940), (880, 1330), (800, 1330)]
SHOWER = (330, 1070)
ELEC = (150, 220, 255)
_R = np.random.default_rng(44).random((60, 4))


def house(c, t, a=1.0, flash=0.0, inside=1.0, sky=True):
    dark(c)
    if sky:
        cloud(c, 640, 590, t, a, s=1.1, flick=flash); rain(c, t, a * 0.8, top=620)
    floor(c, FL, a)
    x0, x1, ey, py = ROOF
    r = skia.Path(); r.moveTo(x0 - 40, ey); r.lineTo((x0 + x1) / 2, py); r.lineTo(x1 + 40, ey); stroke(c, r, WHITE, 8, a, glow=0.5)
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(x0, ey, x1, FL)); fill(c, w, (16, 18, 24), a * inside); stroke(c, w, WHITE, 7, a, glow=0.4)
    stroke(c, line((520, ey), (520, FL)), DIM, 4, 0.6 * a)                   # wall between bathroom and room
    win = skia.Path(); win.addRect(skia.Rect.MakeLTRB(620, 1020, 780, 1200)); fill(c, win, (20, 30, 50), a)
    stroke(c, win, CYAN, 5, a, glow=0.6)
    if flash > 0: c.drawRect(skia.Rect.MakeLTRB(622, 1022, 778, 1198), skia.Paint(Color=col(WHITE, 0.7 * flash * a)))
    pipes(c, a); wires(c, a)

def pipes(c, a=1.0, hi=0.0):
    p = skia.Path(); p.moveTo(200, 920); p.lineTo(200, FL + 200); p.moveTo(200, 1000); p.lineTo(330, 1000); p.lineTo(330, 1060)
    stroke(c, p, lerp_col(DIM, CYAN, hi), 9, a, glow=0.3 + hi)
    sh = skia.Path(); sh.addRoundRect(skia.Rect.MakeLTRB(300, 1060, 360, 1080), 8, 8); stroke(c, sh, WHITE, 5, a)

def wires(c, a=1.0, hi=0.0):
    p = skia.Path(); p.moveTo(880, 920); p.lineTo(880, 1330); p.lineTo(800, 1330)
    stroke(c, p, lerp_col(DIM, YEL, hi), 6, a, glow=0.3 + hi)
    s = skia.Path(); s.addRoundRect(skia.Rect.MakeLTRB(770, 1300, 830, 1360), 8, 8); stroke(c, s, WHITE, 5, a)

def lerp_col(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))

def shower_water(c, t, a=1.0):
    for j in range(10):
        q = _R[j]; ph = (t * 2.2 + q[0]) % 1.0
        x = SHOWER[0] - 30 + 60 * q[1] + 40 * ph * (q[2] - 0.5); y = SHOWER[1] + 20 + 380 * ph
        stroke(c, line((x, y), (x - 2, y + 30)), CYAN, 4, a * (1 - ph * 0.5), glow=0.6)

def bather(c, t, a=1.0, fear=0.0, live=0.0, x=None):
    x = SHOWER[0] + 10 if x is None else x
    s = 1.15; hp = (x, FL - LEG * s)
    figure(c, hp, s, t, a, facing=1, fear=fear, tremble=live, gaze=-0.2, head_tilt=-10,
           hands=(point(hp, s, 1, 0, 26, -214), None))      # far hand washes the hair, clear of the face
    if live > 0: glow_blob(c, x, hp[1] - 80, 180, ELEC, 0.5 * live * (0.6 + 0.4 * math.sin(t * 30)))
    return hp


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # lightning outside, and you go in for a shower
        k = smooth(seg(u, 0.0, d)); fl = math.exp(-((u - 0.35 * d) / 0.08) ** 2)
        cam(c, lerp(0.95, 1.0, k), 540, lerp(990, 1010, k), t=t); house(c, t, flash=fl)
        if u > 0.5 * d: shower_water(c, t)
        bather(c, t, x=lerp(460, SHOWER[0] + 10, smooth(seg(u, 0.0, 0.5 * d))))
    elif i == 1:                                 # and the lightning hits the house
        g = seg(u, 0.05 * d, 0.25 * d); fl = seg(u, 0.2 * d, 0.3 * d) * (1 - seg(u, 0.3 * d, 0.7 * d))
        cam(c, 1.0, 540, 980, t=t, shake=12 * fl); house(c, t, flash=fl)
        shower_water(c, t); bather(c, t, fear=fl)
        bolt(c, 640, 650, HIT[0], HIT[1], g, 1.0)
        if fl > 0: c.drawPaint(skia.Paint(Color=col(WHITE, 0.35 * fl)))
    elif i == 2:                                 # the current finds a path... to the water on you
        k = seg(u, 0.05 * d, 0.6 * d)
        cam(c, 1.3, 330, 1040, t=t); house(c, t, sky=False)
        pipes(c, hi=1.0); shower_water(c, t)
        n = 1 + int(k * (len(PIPE) - 1))
        current(c, PIPE[:n + 1] if n < len(PIPE) else PIPE, t, a=1.0)
        if k >= 1.0: current(c, [SHOWER, (SHOWER[0] + 10, FL - 40)], t)
        bather(c, t, fear=seg(k, 0.8, 1.0), live=seg(k, 0.8, 1.0))
    elif i == 3:                                 # a strike looks for the easiest path to the ground
        k = seg(u, 0.05 * d, 0.7 * d)
        cam(c, 0.85, 540, 1010, t=t); house(c, t)
        bolt(c, 640, 650, HIT[0], HIT[1], 1.0, 1.0 - seg(u, 0.3 * d, 0.6 * d))
        for j in range(3):
            ph = (u * 0.8 + j / 3) % 1.0
            arrow(c, 540, 900 + 500 * ph, 540, 960 + 500 * ph, YEL, 7, k * math.sin(ph * math.pi), head=20)
        glow_blob(c, 540, FL + 120, 380, YEL, 0.35 * k)
    elif i == 4:                                 # water pipes and electric wires are a ready path
        k1 = smooth(seg(u, 0.1 * d, 0.4 * d)); k2 = smooth(seg(u, 0.45 * d, 0.75 * d))
        cam(c, 1.0, 540, 1100, t=t); house(c, t, sky=False)
        pipes(c, hi=k1); wires(c, hi=k2)
        if k1 > 0.5: current(c, [(200, 920), (200, FL + 200)], t, a=k1)
        if k2 > 0.5: current(c, WIRE[1:], t, a=k2)
    elif i == 5:                                 # anyone holding a tap or a phone on the charger becomes part of it
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.2 * d, 0.5 * d)
        # left: a hand on the tap
        tp = skia.Path(); tp.moveTo(342, 800); tp.lineTo(342, 1270); tp.moveTo(342, 1236); tp.lineTo(396, 1236); tp.lineTo(396, 1274); stroke(c, tp, CYAN, 10, 1.0, glow=0.5)
        s = 1.4; hp1 = (200, FL - LEG * s)
        figure(c, hp1, s, t, 1.0, facing=1, gaze=0.3, tremble=k, hands=(None, (340, 1238)))
        current(c, [(342, 800), (342, 1236), point(hp1, s, 1, 0, 0, -60), (200, FL)], t, a=k)
        # right: a phone on its charger
        stroke(c, line((1000, 1300), (930, 1300)), WHITE, 5, 1.0)
        sk = skia.Path(); sk.addRoundRect(skia.Rect.MakeLTRB(980, 1270, 1040, 1330), 8, 8); stroke(c, sk, WHITE, 5, 1.0)
        hp2 = (720, FL - LEG * s); ear = point(hp2, s, 1, 0, EAR[0] + 24, EAR[1] + 6)
        figure(c, hp2, s, t, 1.0, facing=1, gaze=0.3, tremble=k, hands=(ear, None))
        cb = skia.Path(); cb.moveTo(ear[0] + 10, ear[1] + 40); cb.quadTo(900, 1500, 930, 1300); stroke(c, cb, WHITE, 4, 1.0)
        phone(c, ear[0] + 12, ear[1] + 10, 0.25, t)
        current(c, [(1000, 1300), (930, 1300), (900, 1420), (ear[0] + 10, ear[1] + 40), point(hp2, s, 1, 0, 0, -60), (720, FL)], t, a=k)
    elif i == 6:                                 # one: during lightning, no shower, no washing dishes
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        sh = skia.Path(); sh.moveTo(160, 800); sh.lineTo(300, 800); sh.lineTo(300, 860); stroke(c, sh, WHITE, 10, 1.0)
        hd = skia.Path(); hd.addRoundRect(skia.Rect.MakeLTRB(270, 860, 330, 880), 8, 8); stroke(c, hd, WHITE, 5, 1.0)
        xmark(c, 300, 1150, 70, seg(u, 0.15 * d, 0.35 * d), 1.0, w=14)
        sk = skia.Path(); sk.moveTo(600, 1150); sk.lineTo(640, 1300); sk.lineTo(940, 1300); sk.lineTo(980, 1150); stroke(c, sk, WHITE, 7, 1.0)
        for j in range(3): stroke(c, circle(700 + 90 * j, 1200, 40), DIM, 5, 1.0)
        xmark(c, 790, 950, 70, seg(u, 0.5 * d, 0.7 * d), 1.0, w=14)
    elif i == 7:                                 # two: no phone calls while it is on the charger: unplug it
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        k = smooth(seg(u, 0.45 * d, 0.7 * d))
        phone(c, 400, 1100, 1.0, t)
        cb = skia.Path(); cb.moveTo(400, 1290); cb.quadTo(400, 1450, lerp(880, 700, k), 1450); stroke(c, cb, WHITE, 6, 1.0)
        sk = skia.Path(); sk.addRoundRect(skia.Rect.MakeLTRB(880, 1400, 960, 1500), 10, 10); stroke(c, sk, WHITE, 6, 1.0)
        xmark(c, 700, 900, 60, seg(u, 0.1 * d, 0.3 * d) * (1 - k), 1.0, w=12)
        check(c, 700, 900, 50, seg(u, 0.75 * d, 0.9 * d))
    elif i == 8:                                 # three: keep away from windows and metal doors
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        wn = skia.Path(); wn.addRect(skia.Rect.MakeLTRB(80, 800, 300, 1150)); stroke(c, wn, CYAN, 6, 1.0, glow=0.6)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(800, 880, 1000, FL)); stroke(c, dr, (200, 200, 215), 8, 1.0, glow=0.6)
        for x0, x1 in ((60, 320), (780, 1020)):
            r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(x0, 780, x1, FL)); fill(c, r, RED, 0.18 * seg(u, 0.05 * d, 0.2 * d))
        man(c, lerp(260, 540, k), t, walk=1.0 * (1 - k), gaze=0.0)
        glow_blob(c, 540, FL - 200, 240, GREEN, 0.25 * k)
        check(c, 540, 820, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # and wait half an hour after the last thunder
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        cloud(c, lerp(560, 1400, smooth(k)), 760, t, 1.0, s=1.2)
        ring(c, CX, 1250, 160, k, ar_num(30), GREEN)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("بتبرق بره… وانت داخل تاخد دش", -1.0, px=80)
    elif i == 1: C("والبرق ضرب البيت", 0.0, color=RED, px=104)
    elif i == 2: C("لقت طريق… للمية اللي عليك", 0.0, color=RED, px=88)
    elif i == 3: C("أسهل طريق للأرض", 0.0, color=YEL, px=104)
    elif i == 4: C("المواسير والسلوك… طريق جاهز", 0.0, color=YEL, px=84)
    elif i == 5: C("حنفية أو تليفون في الشاحن", 0.0, color=RED, px=90)
    elif i == 6: step(c, u, 1); C("ما تستحماش… وما تغسلش مواعين", 0.3, color=GREEN, px=82)
    elif i == 7: step(c, u, 2); C("ولا تليفون في الشاحن", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("ابعد عن الشبابيك والبيبان الحديد", 0.3, color=GREEN, px=76)
    elif i == 9: C("نص ساعة بعد آخر رعد", 0.0, color=GREEN, px=100)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.22), "boom", 0.14), (when(2, 0.6), "crackle", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s44", cfg=cfg)
