# -*- coding: utf-8 -*-
"""Physics of Danger daily short J18: an earthquake. Running is what hurts people: drop, cover, hold on.
    python fisabil/cine/shorts/s18_quake.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S18_earthquake.md")
PRE = "FS-P018"; SECTION = {3, 6, 10}
CEIL = 620; WIN = (90, 330, 820, 1160); TABLE = (560, 960, FL - 330)    # table x0 x1 top
_R = np.random.default_rng(18).random((60, 4))


def quake(t, amp):                                          # horizontal ground offset
    return amp * (math.sin(t * 23) * 0.6 + math.sin(t * 37 + 1) * 0.4)

def lamp(c, t, amp, a=1.0):
    sw = math.radians(22 * amp / 30 * math.sin(t * 5.5)) if amp else 0
    px, py = CX - 60, CEIL; L = 260
    bx, by = px + L * math.sin(sw), py + L * math.cos(sw)
    stroke(c, line((px, py), (bx, by)), WHITE, 4, a, glow=0.3)
    p = skia.Path(); p.moveTo(bx - 90, by + 70); p.lineTo(bx - 40, by); p.lineTo(bx + 40, by); p.lineTo(bx + 90, by + 70); p.close()
    fill(c, p, YEL, 0.25 * a); stroke(c, p, YEL, 5, a, glow=1.0); glow_blob(c, bx, by + 80, 140, YEL, 0.35 * a)
    return bx, by

def room(c, t, amp=0.0, a=1.0, table=True, shelf=True, glass_k=0.0):
    dark(c)
    c.save(); c.translate(quake(t, amp), 0)
    floor(c, FL, a)
    stroke(c, line((-300, CEIL), (W + 300, CEIL)), WHITE, 6, a, glow=0.3)
    x0, x1, y0, y1 = WIN
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); fill(c, w, (14, 20, 34), a); stroke(c, w, CYAN, 6, a, glow=0.6)
    stroke(c, line(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)), CYAN, 4, a, glow=0.4)
    if glass_k > 0: N_cracks(c, (x0 + x1) / 2, (y0 + y1) / 2, glass_k, a)
    if shelf:
        stroke(c, line((W - 260, 1000), (W - 40, 1000)), WHITE, 6, a)
        for j in range(3): stroke(c, circle(W - 220 + 70 * j, 965, 30), ORANGE if j % 2 else CYAN, 5, a, glow=0.6)
    if table:
        tx0, tx1, ty = TABLE
        stroke(c, line((tx0 - 20, ty), (tx1 + 20, ty)), WHITE, 16, a, glow=0.4)
        for xx in (tx0, tx1): stroke(c, line((xx, ty), (xx, FL)), WHITE, 10, a, glow=0.3)
    c.restore()

def N_cracks(c, x, y, k, a):
    for j in range(9):
        an = j * 0.7 + 0.3; r = 150 * k * (0.6 + _R[j][0] * 0.5)
        stroke(c, line((x, y), (x + r * math.cos(an), y + r * math.sin(an))), WHITE, 3, a, glow=0.8)

def falling(c, t, k, x0=60, x1=W - 60, a=1.0, n=14, top=CEIL, bottom=FL):
    """Shards and objects falling."""
    for j in range(n):
        q = _R[j]; ph = clamp(k * 1.4 - q[0] * 0.4)
        if ph <= 0: continue
        x = lerp(x0, x1, q[1]); y = lerp(top + 200 * q[2], bottom, ein(ph))
        s = 14 + 18 * q[3]
        p = skia.Path(); p.moveTo(x, y - s); p.lineTo(x + s * 0.6, y + s * 0.4); p.lineTo(x - s * 0.5, y + s * 0.6); p.close()
        stroke(c, p, CYAN if j % 2 else WHITE, 4, a, glow=1.0)

def kneel(c, x, t, s=1.6, a=1.0, lean=55.0, hands="head", fear=0.4, f=1):
    hp = (x, FL - 44 * s)
    if hands == "head":
        hd = (point(hp, s, f, lean, -6, -232), point(hp, s, f, lean, -24, -150))
    elif hands == "floor":
        hd = (point(hp, s, f, 0, 70, 30), point(hp, s, f, 0, 80, 40))
    else:
        hd = hands
    figure(c, hp, s, t, a, facing=f, lean=lean, gaze=0.3, fear=fear, arm_len=52, leg_len=36, knee=(1, 1),
           feet=((x - 70 * s * f, FL), (x - 60 * s * f, FL - 4)), hands=hd)
    return hp


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the ground shakes; the light swings overhead
        amp = 14 * seg(u, 0.1 * d, 0.4 * d)
        cam(c, 1.2, CX, 1010, shake=amp, t=t); room(c, t, amp)
        lamp(c, t, amp)
        x = 360 + quake(t, amp)
        man(c, x, t, s=1.7, facing=1, gaze=-0.6 + 0.4 * math.sin(t * 3), fear=seg(u, 0.2 * d, 0.6 * d), hands=(at(x, 1, -30, -60, s=1.7), at(x, 1, 60, -60, s=1.7)))
    elif i in (1, 2):                            # he runs for the stairs... and that's what hurts people
        amp = 14
        k = smooth(seg(u, 0.0, d)) if i == 1 else 1.0
        cam(c, 1.2, CX, 1010, shake=amp, t=t); room(c, t, amp, table=False)
        lamp(c, t, amp)
        door = skia.Path(); door.addRect(skia.Rect.MakeLTRB(W - 200, FL - 560, W - 20, FL)); stroke(c, door, WHITE, 6, 1.0)
        if i == 1:
            x = lerp(250, 600, k)
            man(c, x, t, s=1.7, facing=1, walk=1.3, fear=1.0, lean=12, hands=(at(x, 1, -50, -80, s=1.7, lean=12), at(x, 1, 80, -90, s=1.7, lean=12)))
        else:
            f_ = smooth(seg(u, 0.1 * d, 0.5 * d))
            x = 460 + 60 * f_
            figure(c, (x, lerp(FL - LEG * 1.7, FL - 60, f_)), 1.7, t, 1.0, facing=1, lean=lerp(12, 80, f_), fear=1.0, red=0.3, arm_len=52,
                   hands=((x + 160 * f_, FL), (x + 180 * f_, FL - 10)), feet=((x - 60, FL), (x - 140 * f_, FL - 40 * f_)))
            falling(c, t, seg(u, 0.2 * d, 0.9 * d), x0=420, x1=W - 60, n=12)
            glow_blob(c, x + 100, FL - 120, 220, RED, 0.3 * f_)
    elif i == 3:                                 # the floor slides left and right under your feet
        amp = 40
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        off = quake(t, amp)
        sl = skia.Path(); sl.addRect(skia.Rect.MakeLTRB(160 + off, 1400, 920 + off, 1500)); fill(c, sl, (30, 30, 40)); stroke(c, sl, WHITE, 6, 1.0)
        for sg in (-1, 1): arrow(c, CX + sg * 200, 1620, CX + sg * 420, 1620, YEL, 9, 1.0, head=30)
        x = CX + 0.6 * off
        man(c, x, t, s=1.8, y=1400, facing=1, fear=1.0, lean=-off * 0.35, feet=((CX + off - 40, 1400), (CX + off + 40, 1400)),
            hands=(at(x, 1, -100, -120, y=1400, s=1.8), at(x, 1, 110, -110, y=1400, s=1.8)))
    elif i == 4:                                 # you fall while running, glass and things fall on you
        amp = 14; k = seg(u, 0.05 * d, 0.9 * d)
        cam(c, 1.25, 420, 1010, shake=amp, t=t); room(c, t, amp, glass_k=smooth(seg(u, 0.0, 0.3 * d)), table=False)
        f_ = smooth(seg(u, 0.15 * d, 0.5 * d)); x = lerp(330, 420, f_)
        figure(c, (x, lerp(FL - LEG * 1.7, FL - 60, f_)), 1.7, t, 1.0, facing=-1, lean=lerp(10, 80, f_), fear=1.0, red=0.3, arm_len=52,
               hands=((x - 160 * f_, FL), (x - 180 * f_, FL - 10)), feet=((x + 60, FL), (x + 140 * f_, FL - 40 * f_)))
        falling(c, t, k, x0=WIN[0], x1=WIN[1] + 200, top=WIN[2], n=16)
    elif i == 5:                                 # the stairwell packed with people pushing
        amp = 8
        cam(c, 1.0, CX, 1000, shake=amp, t=t); dark(c)
        st = skia.Path(); st.moveTo(60, 1700)
        for j in range(9): st.lineTo(60 + 110 * j, 1700 - 90 * j); st.lineTo(170 + 110 * j, 1700 - 90 * j)
        stroke(c, st, WHITE, 6, 1.0, glow=0.3)
        for j in range(7):
            xs = 140 + 120 * j + 10 * math.sin(t * 6 + j); ys = 1700 - 90 * ((xs - 60) // 110)
            man(c, xs, t + j, y=ys, s=1.05, facing=-1, lean=-10 + 8 * math.sin(t * 5 + j), fear=1.0,
                hands=(at(xs, -1, 70, -80, y=ys, s=1.05), at(xs, -1, 80, -90, y=ys, s=1.05)), walk=0.6)
        for j in range(3): arrow(c, 900 - 250 * j, 700 + 60 * j, 760 - 250 * j, 790 + 60 * j, RED, 8, 0.8, head=24)
    elif i == 6:                                 # one: drop to your knees
        amp = 10; k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.25, CX, 1010, shake=amp, t=t); room(c, t, amp)
        lamp(c, t, amp)
        x = 330
        if k < 1:
            figure(c, (x, lerp(FL - LEG * 1.7, FL - 44 * 1.7, k)), 1.7, t, 1.0, facing=1, lean=lerp(0, 20, k), fear=0.5, arm_len=52, knee=(1, 1),
                   feet=((x - 30 - 90 * k, FL), (x + 20 - 60 * k, FL)), leg_len=lerp(32, 36, k))
        else:
            kneel(c, x, t, s=1.7, lean=20, hands="floor")
        arrow(c, x + 220, 1060, x + 220, 1260, GREEN, 9, k, head=28)
    elif i == 7:                                 # two: under a heavy table, cover head and neck
        amp = 10; k = smooth(seg(u, 0.05 * d, 0.55 * d))
        cam(c, 1.3, 680, 990, shake=amp, t=t); room(c, t, amp)
        x = lerp(380, 690, k)
        kneel(c, x, t, s=1.6, lean=lerp(30, 62, k), hands="head" if k > 0.7 else "floor", fear=0.4)
        falling(c, t, seg(u, 0.4 * d, d), x0=520, x1=1000, top=CEIL + 100, bottom=TABLE[2] - 10, n=8)
    elif i == 8:                                 # three: hold on to it until the shaking stops
        amp = 12 * (1 - seg(u, 0.55 * d, 0.9 * d))
        cam(c, 1.3, 680, 990, shake=amp, t=t); room(c, t, amp)
        off = quake(t, amp)
        kneel(c, 690 + off, t, s=1.6, lean=62, hands=(point((690 + off, FL - 70), 1.6, 1, 62, -6, -232), (TABLE[1] + off - 6, FL - 160)), fear=0.3)
        glow_blob(c, TABLE[1] + off, FL - 160, 60, GREEN, 0.5)
        check(c, 420, 1050, 70, seg(u, 0.85 * d, d))
    elif i == 9:                                 # after: down the stairs calmly, away from glass
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        st = skia.Path(); st.moveTo(60, 1700)
        for j in range(9): st.lineTo(60 + 110 * j, 1700 - 90 * j); st.lineTo(170 + 110 * j, 1700 - 90 * j)
        stroke(c, st, WHITE, 6, 1.0, glow=0.3)
        w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(760, 760, 1000, 1050)); stroke(c, w, CYAN, 6, 1.0, glow=0.6)
        xmark(c, 880, 905, 80, 1.0, 0.6, w=10)
        xs = lerp(820, 280, k); ys = 1700 - 90 * int((xs - 60) // 110)
        man(c, xs, t, y=ys, s=1.3, facing=-1, walk=0.6, hands=(None, at(xs, -1, -40, -80, y=ys, s=1.3)))
        arrow(c, 500, 1150, 330, 1300, GREEN, 8, 0.8, head=24)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الأرض بتتهز", -1.0, px=110)
    elif i == 1: C("تجري على السلم؟", 0.0, color=YEL, px=104)
    elif i == 2: C("ودي اللي بتعور ناس كتير", 0.0, color=RED, px=92)
    elif i == 3: C("الأرض يمين وشمال", 0.0, color=YEL, px=100)
    elif i == 4: C("بتقع… والإزاز بيقع عليك", 0.0, color=RED, px=90)
    elif i == 5: C("السلم مليان ناس بتتزق", 0.0, color=RED, px=92)
    elif i == 6: step(c, u, 1); C("انزل على ركبك", 0.3, color=GREEN, px=104)
    elif i == 7: step(c, u, 2); C("تحت ترابيزة… وغطي راسك", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("امسك لحد ما تقف", 0.3, color=GREEN, px=100)
    elif i == 9: C("السلم بهدوء… بعيد عن الإزاز", 0.3, color=WHITE, px=84)


def cfg():
    c = cfg_default("quake", sfx=[(when(0, 0.1), "boom", 0.14), (when(0, 0.5), "boom", 0.10), (when(2, 0.3), "boom", 0.12),
                                   (when(2, 0.35), "crackle", 0.10), (when(4, 0.05), "crackle", 0.14), (when(6, 0.4), "boom", 0.06),
                                   (when(8, 0.85), "rise", 0.08)])
    return c


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s18", cfg=cfg)
