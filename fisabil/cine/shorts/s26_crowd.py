# -*- coding: utf-8 -*-
"""Physics of Danger daily short J26: crowd crush. Leaning bodies add up, the chest cannot expand, waves carry you.
    python fisabil/cine/shorts/s26_crowd.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s13_cleaners import lungs

SCRIPT = os.path.join(HERE, "films", "shorts", "S26_crowd_crush.md")
PRE = "FS-P026"; SECTION = {3, 6, 10}
_R = np.random.default_rng(26).random((300, 4))
CS = 1.25                                                   # people in the crowd shots


def lean_of(j, t, push, base=0.0):
    """Lean of person j in a row: a forward wave that travels from the back (left) to the front."""
    return base + 16 * push * math.sin(t * 2.4 - j * 0.75)

def row(c, t, n=9, x0=-60, gap=135, s=CS, y=FL, push=1.0, base=8.0, hero=None, a=0.55, hero_fear=0.0, tight=0.0, hero_hands=None):
    """A packed row seen from the side, everyone facing right, hands on the back in front."""
    gap = lerp(gap, gap * 0.78, tight)
    hips = []
    for j in range(n):
        x = x0 + j * gap + 10 * push * math.sin(t * 2.4 - j * 0.75)
        hips.append(((x, y - LEG * s), lean_of(j, t, push, base)))
    for j, (hp, ln) in enumerate(hips):
        if j + 1 < n:
            nh, nl = hips[j + 1]; tg = point(nh, s, 1, nl, -30, -90)
            hands = ((tg[0] - 4, tg[1] + 10), tg)
        else:
            hands = (None, None)
        isH = (j == hero)
        if isH and hero_hands is not None: hands = hero_hands
        figure(c, hp, s, t, 1.0 if isH else a, facing=1, lean=ln, hands=hands, arm_len=50,
               fear=hero_fear if isH else 0.25 * push, glow=isH)
        if isH: glow_blob(c, hp[0] + 10, hp[1] - 120 * s, 160 * s, YEL, 0.22)
    return hips

def push_arrows(c, t, y, x0, x1, a=1.0, color=RED, n=4):
    for j in range(n):
        ph = (t * 0.9 + j / n) % 1.0; x = lerp(x0, x1, ph)
        arrow(c, x, y, x + 120, y, color, 9, a * math.sin(ph * math.pi), head=26)

def heads_top(c, t, wave=0.0, a=1.0, hero=None, hero_pos=None, edge=None, wx=None):
    """Crowd seen from above: shoulders + heads. wave shoves a band of people along +x as it travels."""
    pts = []
    for r_ in range(16):
        for k in range(11):
            x = 40 + k * 96 + (48 if r_ % 2 else 0) + 14 * (_R[r_ * 11 + k][0] - 0.5)
            y = 700 + r_ * 70 + 10 * (_R[r_ * 11 + k][1] - 0.5)
            if edge is not None and x > edge: continue
            if wave > 0 and wx is not None:
                g = math.exp(-((x - wx) / 140) ** 2); x += 60 * wave * g; y += 18 * wave * g
            pts.append((x, y))
    for x, y in pts:
        sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(x - 40, y - 22, x + 40, y + 22)); fill(c, sh, (30, 32, 40), a); stroke(c, sh, DIM, 3, 0.8 * a, glow=0.2)
        c.drawCircle(x, y, 17, skia.Paint(AntiAlias=True, Color=col((200, 200, 210), 0.8 * a)))
    if hero_pos is not None:
        x, y = hero_pos
        sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(x - 40, y - 22, x + 40, y + 22)); fill(c, sh, (50, 46, 20)); stroke(c, sh, YEL, 5, 1.0, glow=1.0)
        c.drawCircle(x, y, 18, skia.Paint(AntiAlias=True, Color=col(YEL)))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a packed crowd, the push starts from behind
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.55, 1.75, k), 520, 1260, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        for j in range(12):                     # lights over the crowd
            x = 40 + 90 * j; glow_blob(c, x, 760 + 30 * math.sin(j), 26, YEL if j % 2 else CYAN, 0.35)
        row(c, t + 0.6, n=10, x0=-100, gap=125, s=1.0, y=FL - 120, push=0.4 + 0.6 * k, a=0.30)
        row(c, t, n=9, push=0.3 + 0.9 * k, hero=4, hero_fear=0.3 * k)
        push_arrows(c, t, FL - 420, -40, 340, a=seg(u, 0.2 * d, 0.5 * d))
    elif i == 1:                                 # squeezed from both sides: no room to breathe
        k = smooth(seg(u, 0.0, 0.6 * d))
        cam(c, 1.0, CX, 960, t=t, shake=2 * k); dark(c)
        s = 2.4; hp = (CX, 1560 - LEG * s)
        for sg in (-1, 1):                      # the bodies pressing in
            ox = CX + sg * lerp(430, 330, k)
            figure(c, (ox, hp[1]), s, t, 0.55, facing=-sg, lean=sg * -6 * k, arm_len=50, glow=False)
        figure(c, hp, s, t, 1.0, facing=1, fear=0.6 + 0.4 * k, red=0.5 * k, arm_len=50,
               hands=(point(hp, s, 1, 0, -10, -60), point(hp, s, 1, 0, 30, -70)))
        ch = point(hp, s, 1, 0, 0, -84)
        for sg in (-1, 1): arrow(c, ch[0] + sg * 360, ch[1], ch[0] + sg * lerp(250, 170, k), ch[1], RED, 12, 1.0, head=30)
        ring(c, CX, 1700, 90, lerp(1.0, 0.15, k), "النفس", RED if k > 0.5 else YEL)
    elif i == 2:                                 # most die standing up
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, lerp(1.6, 1.9, k), 560, 1250, t=t); dark(c); sky(c, t, 0.4); floor(c, FL)
        hips = row(c, t, n=9, push=0.25, base=6, hero=4, hero_fear=0.2, a=0.45, tight=1.0)
        hp, ln = hips[4]
        glow_blob(c, hp[0], hp[1] - 150 * CS, 300, RED, 0.45 * k)
        stroke(c, line((hp[0] - 120, FL + 40), (hp[0] + 120, FL + 40)), RED, 6, 0.8 * k, glow=1.0)
    elif i == 3:                                 # each person leans on the one in front
        k = seg(u, 0.05 * d, 0.85 * d)
        cam(c, 1.3, CX, 1180, t=t); dark(c); floor(c, FL)
        n = 7; hips = row(c, t, n=n, x0=60, gap=150, s=1.2, push=0.2, base=14, a=0.75)
        for j in range(n):
            f = seg(k, j / n, (j + 1) / n)
            if f > 0:
                hp, ln = hips[j]; p = point(hp, 1.2, 1, ln, 30, -80)
                arrow(c, p[0], p[1] - 220, p[0] + 40 + 14 * j, p[1] - 220, RED, 6 + 2.2 * j, f, head=16 + 3 * j)
        tx(c, "×" + ar_num(1 + int(6 * k)), CX, 960, 120, RED, 1.0, 1, maxw=300)
    elif i == 4:                                 # the pressure adds up and squeezes the chest
        k = smooth(seg(u, 0.05 * d, 0.7 * d)); br = 0.5 + 0.5 * math.sin(t * 4.0)
        cam(c, 1.0, CX, 960, t=t); dark(c)
        rib = lerp(1.0, 0.72, k) + (1 - k) * 0.06 * br
        lungs(c, CX, 1150, 1.5 * rib, burn=0.6 * k)
        for m in range(6):                      # ribs
            y = 1020 + 46 * m; w_ = (250 - 12 * m) * rib
            p = skia.Path(); p.moveTo(CX - 12, y); p.quadTo(CX - w_, y - 10, CX - w_ + 30, y + 60); stroke(c, p, WHITE, 5, 0.7)
            p = skia.Path(); p.moveTo(CX + 12, y); p.quadTo(CX + w_, y - 10, CX + w_ - 30, y + 60); stroke(c, p, WHITE, 5, 0.7)
        for sg in (-1, 1):
            x = CX + sg * (460 * rib + 60)
            for m in range(3): arrow(c, x + sg * 120, 1060 + 110 * m, x, 1060 + 110 * m, RED, lerp(6, 16, k), 1.0, head=lerp(18, 36, k))
        ring(c, CX, 1650, 90, lerp(0.9, 0.1, k), "النفس", RED if k > 0.5 else YEL)
    elif i == 5:                                 # the crowd moves in waves and carries you
        cam(c, 1.0, CX, 1240, t=t); dark(c)
        wx = -200 + ((t * 420) % 1600)
        heads_top(c, t, wave=1.0, wx=wx, hero_pos=(wx + 40 if 100 < wx < 1000 else CX, 1260))
        stroke(c, line((wx, 660), (wx, 1840)), RED, 6, 0.6, glow=1.0, dash=(30, 20))
        arrow(c, wx + 20, 650, wx + 200, 650, RED, 10, 1.0, head=30)
    elif i == 6:                                 # one: arms up in front of the chest, like a boxer
        k = smooth(seg(u, 0.05 * d, 0.45 * d))
        cam(c, 1.0, CX, 980, t=t); dark(c)
        s = 2.4; hp = (CX, 1560 - LEG * s)
        for sg in (-1, 1): figure(c, (CX + sg * 360, hp[1]), s, t, 0.5, facing=-sg, arm_len=50, glow=False)
        g0 = (point(hp, s, 1, 0, -10, -60), point(hp, s, 1, 0, 30, -70))
        g1 = (point(hp, s, 1, 0, 40, -150), point(hp, s, 1, 0, 60, -130))
        figure(c, hp, s, t, 1.0, facing=1, fear=0.2 * (1 - k), arm_len=50, fist=(True, True),
               hands=(mix(g0[0], g1[0], k), mix(g0[1], g1[1], k)))
        ch = point(hp, s, 1, 0, 10, -84)
        sp = skia.Path(); sp.addOval(skia.Rect.MakeLTRB(ch[0] - 150 * k, ch[1] - 110 * k, ch[0] + 150 * k, ch[1] + 110 * k))
        stroke(c, sp, GREEN, 6, 0.9 * k, glow=1.0, dash=(22, 14), phase=-t * 60)
        ring(c, CX, 1700, 90, lerp(0.3, 0.9, k), "النفس", GREEN if k > 0.5 else YEL)
    elif i == 7:                                 # two: go with the wave, drift diagonally to the edge
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, 1.0, CX, 1240, t=t); dark(c)
        e = 860
        ed = skia.Path(); ed.addRect(skia.Rect.MakeLTRB(e + 40, 600, W + 300, 1900)); fill(c, ed, (16, 40, 26), 0.5); stroke(c, line((e + 40, 600), (e + 40, 1900)), GREEN, 6, 0.9, glow=1.0)
        heads_top(c, t, edge=e)
        p0 = (300, 1500); p1 = (980, 900)
        hp = (lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k) + 30 * math.sin(k * 9))
        stroke(c, line(p0, p1), YEL, 6, 0.6, glow=1.0, dash=(24, 16), phase=-t * 80, trim=(0, max(k, 0.01)))
        heads_top(c, t, a=0.0, hero_pos=hp)
        for j in range(3): arrow(c, 120, 900 + 200 * j, 300, 900 + 200 * j, CYAN, 7, 0.6, head=20)
    elif i == 8:                                 # three: away from walls and barriers
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.3, 620, 1200, t=t); dark(c); floor(c, FL)
        wx_ = 900
        wl = skia.Path(); wl.addRect(skia.Rect.MakeLTRB(wx_, 700, W + 300, FL)); fill(c, wl, (30, 30, 38)); stroke(c, wl, WHITE, 7, 1.0)
        for m in range(6): stroke(c, line((wx_ - 260, FL - 60 - 50 * m), (wx_, FL - 60 - 50 * m)), WHITE, 5, 0.8)
        stroke(c, line((wx_ - 260, FL), (wx_ - 260, FL - 330)), WHITE, 7, 1.0)
        row(c, t, n=5, x0=380, gap=110, s=1.2, push=0.5, base=18, a=0.5, tight=1.0)
        glow_blob(c, wx_ - 60, FL - 260, 220, RED, 0.45)
        xmark(c, wx_ - 130, 840, 90, seg(u, 0.15 * d, 0.4 * d), 1.0, w=14)
        hx = lerp(260, 120, k)
        man(c, hx, t, s=1.2, facing=-1, walk=0.6 * (1 - k))
        arrow(c, 300, FL - 470, 120, FL - 470, GREEN, 10, seg(u, 0.4 * d, 0.6 * d), head=28)
    elif i == 9:                                 # if you fall: up fast, or curl on your side and cover the head
        s = 1.8
        if u < 0.45 * d:
            k = smooth(seg(u, 0.0, 0.4 * d))
            cam(c, 1.0, CX, 1050, t=t); dark(c); floor(c, FL)
            for x in (180, 330, 760, 910): man(c, x, t, s=1.3, a=0.4, facing=1, walk=0.5)
            hp = (CX, lerp(FL - 44 * s, FL - LEG * s, k))
            figure(c, hp, s, t, 1.0, facing=1, lean=lerp(60, 0, k), knee=(1, 1), arm_len=52, leg_len=lerp(36, 32, k),
                   feet=((CX - lerp(70, 20, k) * s, FL), (CX + lerp(-60, 20, k) * s, FL - 4)),
                   hands=(point(hp, s, 1, 0, 70, lerp(30, -40, k)), point(hp, s, 1, 0, 80, lerp(40, -30, k))))
            arrow(c, CX + 220, FL - 120, CX + 220, FL - 420, GREEN, 10, seg(u, 0.05 * d, 0.2 * d), head=28)
        else:
            cam(c, 1.0, CX, 1050, t=t); dark(c); floor(c, FL)
            for x in (220, 860): man(c, x, t, s=1.3, a=0.4, facing=1, walk=0.5)
            hp = (CX - 40, FL - 34 * s)
            hd = point(hp, s, 1, 88, 0, -193)
            figure(c, hp, s, t, 1.0, facing=1, lean=88, knee=(-1, -1), arm_len=50, leg_len=34,
                   feet=((hp[0] + 10 * s, FL - 6), (hp[0] + 20 * s, FL - 30)),
                   hands=((hd[0] + 10, hd[1] - 40), (hd[0] - 30, hd[1] - 30)))
            sp = skia.Path(); sp.addOval(skia.Rect.MakeLTRB(hp[0] - 120, FL - 260, hd[0] + 140, FL + 20))
            stroke(c, sp, GREEN, 5, 0.8 * seg(u, 0.55 * d, 0.75 * d), glow=1.0, dash=(22, 14), phase=-t * 60)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الناس بتزق من ورا", -1.0, px=100)
    elif i == 1: C("مش قادر تاخد نفس", 0.0, color=RED, px=100)
    elif i == 2: C("بيموتوا وهما واقفين", 0.0, color=RED, px=100)
    elif i == 3: C("كل واحد بيميل على اللي قدامه", 0.0, px=80)
    elif i == 4: C("صدرك ما يقدرش يتنفخ", 0.0, color=RED, px=96)
    elif i == 5: C("الزحمة بتتحرك موجات", 0.0, color=ORANGE, px=96)
    elif i == 6: step(c, u, 1); C("دراعاتك قدام صدرك", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("مع الموجة… ناحية الطرف", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("ابعد عن الحيطان والحواجز", 0.3, color=YEL, px=84)
    elif i == 9:
        C("قوم بسرعة", 0.0, 0.45 * d - 0.1, color=GREEN, px=104)
        C("أو اتكوّر وغطي راسك", 0.45 * d, color=YEL, px=96)


def cfg():
    return cfg_default("dark", sfx=[(when(2, 0.15), "boom", 0.08), (when(5, 0.0), "rise", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s26", cfg=cfg)
