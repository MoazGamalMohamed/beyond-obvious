# -*- coding: utf-8 -*-
"""Physics of Danger daily short J47: your sleeve catches fire and you run. Running feeds the flame with air (oxygen),
and flames rise toward your face. Stop, drop, cover your face, roll; then cool the burn.
    python fisabil/cine/shorts/s47_sleeve.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s12_fryer import kitchen, pot, PX, TOPY
from s23_heater import mol

SCRIPT = os.path.join(HERE, "films", "shorts", "S47_sleeve_fire.md")
PRE = "FS-P047"; SECTION = {3, 6, 10}
WARM = (190, 200, 235)
_FR = np.random.default_rng(47).random((40, 4))


def fire(c, x, y, w, h, t, a=1.0, seed=0, lean=0.0):
    """A small column of neon flames, base width w, height h, base at (x, y); lean bends the tips sideways."""
    if a <= 0.01 or h <= 2: return
    glow_blob(c, x, y - h * 0.45, max(w, h) * 0.8, ORANGE, 0.28 * a)
    for k in range(6):
        q = _FR[(k + seed) % 40]; fx = x + (q[0] - 0.5) * w * 0.8
        fh = h * (0.45 + 0.55 * q[1]) * (0.85 + 0.15 * math.sin(t * (9 + 5 * q[2]) + k))
        fw = w * (0.18 + 0.16 * q[3]); sway = fh * (0.12 * math.sin(t * 6 + k) + lean)
        p = skia.Path(); p.moveTo(fx - fw, y); p.cubicTo(fx - fw * 1.1, y - fh * 0.5, fx + sway - fw * 0.3, y - fh * 0.75, fx + sway, y - fh)
        p.cubicTo(fx + sway + fw * 0.3, y - fh * 0.75, fx + fw * 1.1, y - fh * 0.5, fx + fw, y); p.close()
        cc = (ORANGE, YEL, RED)[k % 3]; fill(c, p, cc, 0.18 * a); stroke(c, p, cc, 5, a, glow=1.1, core=k % 3 == 1)

def lying(c, x, t, a=1.0, roll=0.0, cover=1.0):
    """Lying on the floor along x, hands over the face; roll (radians) spins the body about its long axis (drawn as a
    squash of the body plus a sideways shift, so it reads as rolling over)."""
    s = 1.5; y = FL - 40
    sq = abs(math.cos(roll))
    c.save(); c.translate(x, y); c.scale(1.0, 0.6 + 0.4 * sq); c.translate(-x, -y)
    hp = (x, y)
    figure(c, hp, s, t, a, facing=1, lean=-90, gaze=0.0, eyes=0.0 if cover > 0.5 else 1.0, leg_len=34,
           feet=((x + 170, y + 6), (x + 180, y - 6)),
           hands=(point(hp, s, 1, -90, 30, -200), point(hp, s, 1, -90, 40, -190)) if cover > 0.5 else (None, None))
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # cooking, and your sleeve catches fire
        k = smooth(seg(u, 0.3 * d, 0.9 * d))
        cam(c, lerp(1.2, 1.5, k), 520, 1150, t=t); kitchen(c, t)
        pot(c, PX, TOPY, 1.0, 0.5, 0.3, t)
        hp = hip(380); hand = (PX - 130, TOPY - 80)
        man(c, 380, t, facing=1, lean=10, gaze=0.6, fear=k, hands=(None, hand))
        sl = point(hp, PS, 1, 10, 70, -120)
        fire(c, lerp(hand[0] - 20, sl[0], 0.5), lerp(hand[1], sl[1], 0.5) + 10, 60, 40 + 120 * k, t, a=seg(u, 0.25 * d, 0.4 * d))
    elif i == 1:                                 # so you ran
        k = seg(u, 0.0, d)
        x = lerp(420, 120, k)
        cam(c, 1.2, 320, 1150, t=t); kitchen(c, t)
        hp = hip(x); arm = point(hp, PS, -1, 12, 70, -140)
        man(c, x, t, facing=-1, walk=2.2, lean=12, fear=1.0, hands=(None, arm))
        fire(c, arm[0] + 20, arm[1] + 10, 70, 160, t, lean=0.6)
    elif i == 2:                                 # and the fire grew and climbed toward your face
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, lerp(1.4, 1.9, k), 300, 1000, t=t); kitchen(c, t)
        x = 260; hp = hip(x); arm = point(hp, PS, -1, 8, 60, -150)
        man(c, x, t, facing=-1, walk=1.0, lean=8, fear=1.0, red=0.3 * k, hands=(None, arm))
        fire(c, arm[0] + 10, arm[1] + 10, 80 + 40 * k, 180 + 160 * k, t, lean=0.3)
        glow_blob(c, *point(hp, PS, -1, 8, 0, -180), 160, ORANGE, 0.4 * k)
    elif i == 3:                                 # fire needs oxygen to live
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        fire(c, CX, 1350, 180, 380, t)
        for j in range(6):
            ph = (u * 0.5 + j / 6) % 1.0; an = j * math.pi / 3
            r = lerp(460, 120, ph)
            mol(c, CX + r * math.cos(an), 1220 + r * 0.7 * math.sin(an), "O2", 1.4, math.sin(ph * math.pi) * seg(u, 0.1 * d, 0.3 * d))
    elif i == 4:                                 # running: the air hits it, it takes more oxygen and grows
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        fire(c, CX + 60, 1350, 180 + 80 * k, 300 + 260 * k, t, lean=0.5 * k)
        for j in range(5):
            ph = (u * 1.4 + j / 5) % 1.0; y = 1000 + 80 * j
            arrow(c, 80 + 300 * ph, y, 220 + 300 * ph, y, CYAN, 7, k * math.sin(ph * math.pi), head=20)
        for j in range(4):
            ph = (u * 0.9 + j / 4) % 1.0
            mol(c, 160 + 360 * ph, 1060 + 90 * j, "O2", 1.2, k * math.sin(ph * math.pi))
    elif i == 5:                                 # and fire always climbs... toward your face
        k = seg(u, 0.1 * d, 0.6 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        hp = (CX - 40, FL - LEG * 2.6)
        figure(c, hp, 2.6, t, 1.0, facing=1, fear=1.0, gaze=0.3, hands=(None, point(hp, 2.6, 1, 0, 110, -110)))
        arm = point(hp, 2.6, 1, 0, 80, -110)
        fire(c, arm[0], arm[1], 130, 200 + 140 * k, t)
        arrow(c, arm[0] + 170, arm[1] - 40, arm[0] + 170, arm[1] - 330, YEL, 8, k, head=24)
    elif i == 6:                                 # one: stop where you are, do not run
        k = smooth(seg(u, 0.0, 0.4 * d))
        cam(c, 1.2, 380, 1150, t=t); kitchen(c, t)
        x = lerp(420, 360, k); hp = hip(x); arm = point(hp, PS, -1, 0, 84, -92)     # burning sleeve held away from the face
        man(c, x, t, facing=-1, walk=2.0 * (1 - k), fear=0.8, hands=(None, arm))
        fire(c, arm[0] + 10, arm[1] + 10, 70, lerp(160, 120, k), t, lean=0.6 * (1 - k))
        check(c, 700, 900, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: get down on the floor and cover your face with your hands
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.3, 420, 1250, t=t); kitchen(c, t)
        if k < 0.6:
            kk = k / 0.6; x = lerp(380, 470, kk); hp = (x, lerp(FL - LEG * PS, FL - 70, kk))
            figure(c, hp, PS, t, 1.0, facing=1, lean=lerp(0, 50, kk), fear=1.0, knee=(1, 1),
                   feet=((x - 30, FL), (x + 40, FL)), hands=(point(hp, PS, 1, lerp(0, 50, kk), 30, -200), point(hp, PS, 1, lerp(0, 50, kk), 40, -190)))
            fire(c, x + 60, hp[1] - 120, 70, 110, t)
        else:
            lying(c, 470, t)
            fire(c, 550, FL - 70, 80, 90, t)
        check(c, 760, 960, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: roll on the floor until the fire is out
        k = seg(u, 0.0, 0.9 * d)
        cam(c, 1.3, 500, 1250, t=t); kitchen(c, t)
        x = 510 + 60 * math.sin(k * math.pi * 3)
        lying(c, x, t, roll=k * 4 * math.pi)
        fire(c, x + 80, FL - 70, 80, 90 * (1 - smooth(k)), t)
        check(c, 760, 960, 45, seg(u, 0.85 * d, d))
    elif i == 9:                                 # then cool the burn with lukewarm water for twenty minutes
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        sp = (420, 700)
        stroke(c, line((120, 640), (sp[0] - 10, 640)), WHITE, 14, 1.0); stroke(c, line((sp[0] - 10, 640), sp), WHITE, 14, 1.0)
        p = skia.Path(); p.moveTo(*sp)
        for m in range(1, 11): p.lineTo(sp[0] + 3 * math.sin(t * 20 + m), lerp(sp[1], 1060, m / 10))
        stroke(c, p, WARM, 16, 1.0, glow=1.0)
        forearm(c, (-160, 1190), (500, 1080), 1.3)
        glow_blob(c, 420, 1090, 100, RED, 0.35 * (1 - k))
        ring(c, 800, 1260, 130, k, ar_num(20), CYAN); tx(c, "دقيقة", 800, 1460, 56, CYAN, 1.0, 1, maxw=260)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("كمك ولع وانت بتطبخ", -1.0, px=100)
    elif i == 1: C("فجريت", 0.0, color=RED, px=120)
    elif i == 2: C("والنار طلعت ناحية وشك", 0.0, color=RED, px=96)
    elif i == 3: C("النار عايزة أكسجين", 0.0, color=YEL, px=104)
    elif i == 4: C("بتجري… فبتاخد أكسجين أكتر وتكبر", 0.0, color=RED, px=78)
    elif i == 5: C("النار بتروح لفوق… ناحية وشك", 0.0, color=YEL, px=84)
    elif i == 6: step(c, u, 1); C("اقف مكانك… ما تجريش", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("انزل على الأرض… وغطي وشك", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("اتقلب لحد ما النار تطفى", 0.3, color=GREEN, px=96)
    elif i == 9: C("برد الحرق تلت ساعة", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("urgent", sfx=[(when(0, 0.35), "crackle", 0.06), (when(2, 0.3), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s47", cfg=cfg)
