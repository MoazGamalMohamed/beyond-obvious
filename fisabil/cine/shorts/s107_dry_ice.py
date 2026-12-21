# -*- coding: utf-8 -*-
"""Physics of Danger daily short J107: dry ice in a sealed bottle. Dry ice (solid CO2) does not melt into water; it
sublimes straight into gas, and one kilogram makes roughly 500 litres of gas at room conditions (1 kg / 44 g/mol
x 24 L/mol). Trapped in a closed bottle the gas has nowhere to go, the pressure rises until the bottle bursts.
Never seal it in anything, never keep it in a small closed room (the gas displaces the air), handle it with gloves
(CDC/NIOSH and university chemical-safety guidance on dry ice).
    python fisabil/cine/shorts/s107_dry_ice.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S107_dry_ice.md")
PRE = "FS-P107"; SECTION = {3, 6, 10}
BX, BY = CX, 1450                                          # bottle base


def bottle(c, t, bulge=0.0, cap=1.0, a=1.0, x=BX, y=BY, s=1.0, color=CYAN):
    c.save(); c.translate(x, y); c.scale(s, s)
    w = 120 * (1 + 0.35 * bulge)
    p = skia.Path(); p.moveTo(-w, 0); p.cubicTo(-w - 10, -200, -w, -380, -60, -470); p.lineTo(-40, -540); p.lineTo(40, -540); p.lineTo(60, -470)
    p.cubicTo(w, -380, w + 10, -200, w, 0); p.close()
    fill(c, p, (80, 160, 220), 0.18 * a); stroke(c, p, color, 6, a, glow=0.7 + bulge)
    if cap > 0:
        cp = skia.Path(); cp.addRoundRect(skia.Rect.MakeLTRB(-48, -600 + 60 * (1 - cap) - 60 * (1 - cap), 48, -540), 8, 8)
        fill(c, cp, (40, 90, 200), a * cap)
    c.restore()


def cube(c, x, y, sz=70, a=1.0, fog=1.0, t=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - sz / 2, y - sz, x + sz / 2, y), 10, 10); fill(c, p, (230, 240, 250), a); stroke(c, p, CYAN, 4, a, glow=0.6)
    if fog > 0:
        for j in range(8):
            q = RND[j]; ph = (t * 0.6 + q[0]) % 1.0
            glow_blob(c, x + (q[1] - 0.5) * sz * 2 + 120 * ph * (1 if j % 2 else -1), y - 10 + 30 * ph, (30 + 60 * ph) * sz / 70, WHITE, 0.25 * fog * a * (1 - ph))


def molecules(c, n, t, x0, y0, x1, y1, a=1.0):
    for j in range(n):
        q = RND[j % 80]
        x = x0 + (x1 - x0) * (0.5 + 0.5 * math.sin(t * (1.5 + q[0] * 2) + 7 * q[1]))
        y = y0 + (y1 - y0) * (0.5 + 0.5 * math.sin(t * (1.2 + q[2] * 2) + 5 * q[3]))
        fill(c, circle(x, y, 9), WHITE, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you put a piece of dry ice in a bottle and closed it
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, BY)
        k = smooth(seg(u, 0.05 * d, 0.4 * d)); kc = smooth(seg(u, 0.5 * d, 0.85 * d))
        bottle(c, t, cap=kc)
        cube(c, BX, lerp(780, BY - 20, k), 70, t=t, fog=0.6)
        if kc < 1: fill(c, circle(BX + 100, 820, 30), WHITE, 1 - kc)
    elif i == 1:                                 # and after a while the bottle burst like a bomb
        k = seg(u, 0.0, 0.6 * d); b = seg(u, 0.6 * d, 0.75 * d)
        cam(c, 1.0, CX, 1150, t=t, shake=10 * b * (1 - seg(u, 0.75 * d, d))); dark(c); floor(c, BY)
        if b <= 0:
            bottle(c, t, bulge=k, color=lerp_c(CYAN, RED, k))
            cube(c, BX, BY - 20, 50, t=t, fog=1.0)
        else:
            glow_blob(c, BX, BY - 260, 500 * b, WHITE, 0.6 * (1 - seg(u, 0.75 * d, d)))
            for j in range(12):
                an = j * math.pi / 6 + 0.3; r = 430 * eout(b)
                fp = skia.Path(); fp.moveTo(BX + r * math.cos(an), BY - 260 + r * math.sin(an)); fp.lineTo(BX + r * math.cos(an) + 40, BY - 260 + r * math.sin(an) + 20); fp.lineTo(BX + r * math.cos(an) + 10, BY - 260 + r * math.sin(an) + 50); fp.close()
                fill(c, fp, CYAN, 1.0)
    elif i == 2:                                 # dry ice doesn't melt into water, it turns straight into gas
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        cube(c, CX, FL, 200, t=t, fog=1.0)
        xmark(c, 300, FL - 60, 50, seg(u, 0.2 * d, 0.4 * d), 1.0, w=12)
        wd = skia.Path(); wd.moveTo(220, FL - 10); wd.quadTo(300, FL - 40, 380, FL - 10); stroke(c, wd, CYAN, 6, seg(u, 0.1 * d, 0.3 * d), glow=0.6)
        label(c, "غاز", CX, FL - 420, 90, WHITE, seg(u, 0.5 * d, 0.7 * d))
    elif i == 3:                                 # one kilo of it makes about five hundred litres of gas
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        cube(c, 220, FL, 110, t=t, fog=0.4)
        label(c, "١ كيلو", 220, FL + 90, 64, WHITE, 1.0)
        k = smooth(seg(u, 0.25 * d, 0.8 * d)); s_ = lerp(60, 520, k)
        bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(700 - s_ / 2, FL - s_, 700 + s_ / 2, FL), 20, 20); fill(c, bx, (200, 210, 230), 0.18); stroke(c, bx, WHITE, 6, 1.0, glow=0.8)
        label(c, "٥٠٠ لتر", 700, FL + 90, 72, YEL, seg(u, 0.6 * d, 0.8 * d))
        arrow(c, 300, FL - 60, 430, FL - 60, WHITE, 8, seg(u, 0.15 * d, 0.3 * d), head=24)
    elif i == 4:                                 # and that gas inside a closed bottle has nowhere to go
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, BY)
        bottle(c, t, bulge=0.2)
        molecules(c, int(10 + 40 * seg(u, 0.0, d)), t, BX - 110, BY - 440, BX + 110, BY - 40)
        for s_ in (-1, 1): arrow(c, BX + s_ * 90, BY - 260, BX + s_ * 170, BY - 260, RED, 8, 0.8, head=22)
        xmark(c, BX, BY - 650, 40, seg(u, 0.4 * d, 0.6 * d), 1.0, w=10)
    elif i == 5:                                 # so the pressure grows until the bottle rips apart
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.0, CX, 1150, t=t, shake=4 * seg(k, 0.8, 1.0)); dark(c); floor(c, BY)
        bottle(c, t, bulge=k, color=lerp_c(CYAN, RED, k))
        molecules(c, 60, t * (1 + 2 * k), BX - 110 - 40 * k, BY - 440, BX + 110 + 40 * k, BY - 40)
        gx, gy_ = 880, 900
        stroke(c, circle(gx, gy_, 90), WHITE, 6, 1.0, glow=0.4)
        an = math.radians(lerp(150, 380, k)); stroke(c, line((gx, gy_), (gx + 70 * math.cos(an), gy_ + 70 * math.sin(an))), RED, 8, 1.0, glow=0.8)
        label(c, "الضغط", gx, gy_ + 150, 56, RED, 1.0)
    elif i == 6:                                 # one: never close anything over it
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        bw = skia.Path(); bw.moveTo(CX - 240, FL - 260); bw.lineTo(CX - 200, FL); bw.lineTo(CX + 200, FL); bw.lineTo(CX + 240, FL - 260)
        stroke(c, bw, WHITE, 8, 1.0, glow=0.5)
        cube(c, CX - 60, FL - 10, 90, t=t); cube(c, CX + 60, FL - 10, 80, t=t + 1)
        puff(c, CX, FL - 260, t, 1.0, n=7, spread=200, rise=300, sz=1.0)
        check(c, 860, 900, 45, seg(u, 0.5 * d, 0.7 * d))
    elif i == 7:                                 # two: not in a small closed room, the gas pushes the air out
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        rm = skia.Path(); rm.addRect(skia.Rect.MakeLTRB(160, 760, 920, FL)); stroke(c, rm, WHITE, 8, 1.0, glow=0.4)
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        fg = skia.Path(); fg.addRect(skia.Rect.MakeLTRB(166, FL - 520 * k, 914, FL - 4)); fill(c, fg, (200, 210, 230), 0.25)
        cube(c, 260, FL - 4, 80, t=t)
        man(c, 640, t, facing=-1, gaze=-0.6, fear=seg(k, 0.5, 1.0))
        xmark(c, 1000, 1100, 42, seg(u, 0.55 * d, 0.75 * d), 1.0, w=12)
    elif i == 8:                                 # three: hold it with a glove, never touch it with your hand
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        for x, glove, ok in ((300, False, False), (780, True, True)):
            hc_ = (40, 90, 200) if glove else WHITE
            arm = skia.Path(); arm.addRoundRect(skia.Rect.MakeLTRB(x - 55, 1300, x + 55, 1700), 40, 40); fill(c, arm, hc_ if glove else WHITE, 1.0)
            palm = skia.Path(); palm.addRoundRect(skia.Rect.MakeLTRB(x - 110, 1200, x + 110, 1330), 50, 50); fill(c, palm, hc_, 1.0)
            for j in range(4): fill(c, circle(x - 80 + 53 * j, 1200, 28), hc_, 1.0)
            th = skia.Path(); th.addOval(skia.Rect.MakeLTRB(x - 170, 1230, x - 80, 1290)); fill(c, th, hc_, 1.0)
            if glove: stroke(c, palm, CYAN, 5, 1.0, glow=0.6)
            cube(c, x, 1195, 90, t=t)
            if not glove: glow_blob(c, x, 1200, 110, RED, 0.35 * seg(u, 0.3 * d, 0.5 * d))
            (check if ok else lambda c_, x_, y_, r_, k_: xmark(c_, x_, y_, r_, k_, 1.0, w=12))(c, x, 960, 50, seg(u, 0.3 * d, 0.5 * d))
    elif i == 9:                                 # a piece of ice... with 500 litres inside it
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        cube(c, CX, FL, 90, t=t)
        k = smooth(seg(u, 0.2 * d, 0.8 * d)); s_ = lerp(90, 640, k)
        bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(CX - s_ / 2, FL - s_, CX + s_ / 2, FL), 20, 20); stroke(c, bx, YEL, 5, 1.0, glow=0.8, dash=(20, 14))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("تلج ناشف في إزازة… وقفلتها", -1.0, px=86)
    elif i == 1: C("الإزازة فرقعت زي القنبلة", 0.0, color=RED, px=90)
    elif i == 2: C("بيتحول غاز على طول", 0.0, color=YEL, px=96)
    elif i == 3: C("كيلو واحد… حوالي خمسميت لتر", 0.0, color=YEL, px=82)
    elif i == 4: C("ما لوش مكان يروح فيه", 0.0, color=RED, px=94)
    elif i == 5: C("الضغط يزيد… لحد ما تتفرتك", 0.0, color=RED, px=86)
    elif i == 6: step(c, u, 1); C("عمرك ما تقفل عليه", 0.3, color=GREEN, px=98)
    elif i == 7: step(c, u, 2); C("الغاز بيطرد الهوا", 0.3, color=GREEN, px=98)
    elif i == 8: step(c, u, 3); C("امسكه بجوانتي", 0.3, color=GREEN, px=104)
    elif i == 9: C("حتة تلج… جواها خمسميت لتر", 0.0, color=YEL, px=86)


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], k)) for j in range(3))


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.62), "drop", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s107", cfg=cfg)
