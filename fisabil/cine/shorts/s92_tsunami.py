# -*- coding: utf-8 -*-
"""Physics of Danger daily short J92: the sea suddenly pulls back. Before many tsunamis the shoreline withdraws far
and exposes the seabed. A quake under the sea lifts the whole water column; in the deep ocean the wave runs at
about 800 km/h, and near the shore it slows and grows into a wall. Turn and run, get to high ground, and wait:
the first wave is often not the biggest (NOAA NTWC, UNESCO-IOC).
    python fisabil/cine/shorts/s92_tsunami.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S92_tsunami.md")
PRE = "FS-P092"; SECTION = {3, 6, 10}
SEA = (30, 90, 140); SANDC = (70, 56, 34); BED = (52, 44, 34)
LAND = 1330                                                # beach / town level on the left


def gy(x):
    """Ground profile, side view: flat land on the left, the seabed sloping down to the right."""
    return LAND if x < 260 else LAND + (x - 260) * 0.14


def ground(c, a=1.0):
    p = skia.Path(); p.moveTo(-400, LAND)
    for x in range(260, 1500, 40): p.lineTo(x, gy(x))
    p.lineTo(1500, 2300); p.lineTo(-400, 2300); p.close()
    fill(c, p, SANDC, a)
    q = skia.Path(); q.moveTo(-400, LAND)
    for x in range(260, 1500, 40): q.lineTo(x, gy(x))
    stroke(c, q, (200, 170, 110), 5, a, glow=0.4)


def sea(c, t, lvl, a=1.0, crest=None):
    """Water above the seabed up to level lvl (y). crest = (x, h, w): a wave hump."""
    xs = None
    for x in range(-400, 1500, 4):
        if gy(x) > lvl: xs = x; break
    if xs is None: return
    p = skia.Path(); top = []
    for x in range(xs, 1520, 12):
        y = lvl + 6 * math.sin(x * 0.02 + t * 2.0)
        if crest:
            cx_, h, w = crest; y -= h * math.exp(-((x - cx_) / w) ** 2)
        top.append((x, y))
    p.moveTo(*top[0])
    for q in top[1:]: p.lineTo(*q)
    p.lineTo(1520, 2300); p.lineTo(xs, 2300); p.close()
    fill(c, p, SEA, 0.75 * a)
    s = skia.Path(); s.moveTo(*top[0])
    for q in top[1:]: s.lineTo(*q)
    stroke(c, s, CYAN, 6, a, glow=0.8)
    ground(c, a * 0.0)
    q = skia.Path(); q.moveTo(xs, gy(xs))
    for x in range(xs, 1500, 40): q.lineTo(x, gy(x))
    stroke(c, q, (200, 170, 110), 4, 0.5 * a, glow=0)


def fish(c, x, y, t, a=1.0):
    j = 10 * math.sin(t * 9 + x)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - 30, y - 14 - j * 0.2, x + 30, y + 4)); fill(c, p, ORANGE, a)
    tl = skia.Path(); tl.moveTo(x + 26, y - 5); tl.lineTo(x + 50, y - 20 + j); tl.lineTo(x + 50, y + 8 + j); tl.close(); fill(c, tl, ORANGE, a)


def plane(c, x, y, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-90, 0); p.lineTo(80, -6); p.quadTo(100, 0, 80, 6); p.lineTo(-90, 6); p.close()
    p.moveTo(-10, 0); p.lineTo(-40, -50); p.lineTo(-20, -50); p.lineTo(30, 0); p.close()
    p.moveTo(-10, 4); p.lineTo(-40, 50); p.lineTo(-20, 50); p.lineTo(30, 4); p.close()
    p.moveTo(-90, 0); p.lineTo(-100, -30); p.lineTo(-80, -30); p.lineTo(-65, 0); p.close()
    fill(c, p, WHITE, a); c.restore()


def town(c, a=1.0):
    for x, h in ((-40, 260), (60, 180), (150, 320)):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x, LAND - h, x + 90, LAND)); fill(c, p, (26, 28, 38), a); stroke(c, p, DIM, 4, a, glow=0)


def tiny(c, x, t, a=1.0, f=1, walk=0.0, run_=0.0, s=1.0, **kw):
    f = kw.pop('facing', f)
    man(c, x, t, a, y=gy(x), s=s, walk=walk, facing=f, **kw)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the sea pulled back... people went down to look at the seabed
        k = smooth(seg(u, 0.0, 0.7 * d))
        cam(c, 0.8, 700, 1260, t=t); dark(c); sky(c, t, 0.7); ground(c); town(c)
        sea(c, t, lerp(1360, 1445, k))
        for x0 in (700, 880):
            if k > 0.5: fish(c, x0, gy(x0) - 12, t, seg(k, 0.5, 0.7))
        for j, x0 in enumerate((360, 520)):
            x = x0 + 180 * seg(u, 0.4 * d, d)
            tiny(c, x, t, walk=1.0 if u > 0.4 * d else 0.0, s=1.1, gaze=0.6)
    elif i == 1:                                 # the most dangerous moment you can stand on the shore
        cam(c, 0.8, 700, 1260, t=t); dark(c); sky(c, t, 0.7); ground(c); town(c)
        sea(c, t, 1445, crest=(1300, 120 * seg(u, 0.2 * d, d), 140))
        fish(c, 760, gy(760) - 12, t); fish(c, 930, gy(930) - 12, t)
        for x in (600, 760): tiny(c, x, t, s=1.1, gaze=0.8, facing=1)
        glow_blob(c, 1300, 1500, 300, RED, 0.3 * seg(u, 0.3 * d, d))
    elif i == 2:                                 # it is a sign that a tsunami wave is coming
        k = smooth(seg(u, 0.0, d))
        cam(c, 0.8, 700, 1260, t=t, shake=4 * k); dark(c); sky(c, t, 0.7); ground(c); town(c)
        sea(c, t, 1445, crest=(lerp(1350, 1180, k), lerp(140, 460, k), lerp(140, 200, k)))
        for x in (600, 760): tiny(c, x, t, s=1.1, gaze=0.8, fear=k)
        label(c, "موجة تسونامي", 900, 900, 90, RED, seg(u, 0.25 * d, 0.45 * d))
    elif i == 3:                                 # a quake under the sea pushes all the water at once
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.2 * d, 0.5 * d)); sh = 10 * seg(u, 0.2 * d, 0.35 * d) * (1 - seg(u, 0.35 * d, 0.6 * d))
        top = 720
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-300, top, 1400, 1560)); fill(c, p, SEA, 0.65)
        hump = []
        for x in range(-300, 1420, 20): hump.append((x, top - 110 * k * math.exp(-((x - 640) / 260) ** 2) + 5 * math.sin(x * 0.02 + t * 2)))
        hp = skia.Path(); hp.moveTo(*hump[0]); [hp.lineTo(*q) for q in hump[1:]]
        stroke(c, hp, CYAN, 6, 1.0, glow=0.8)
        f2 = skia.Path(); f2.moveTo(*hump[0]); [f2.lineTo(*q) for q in hump[1:]]; f2.lineTo(1420, top); f2.lineTo(-300, top); f2.close(); fill(c, f2, SEA, 0.65)
        dy = -60 * k
        a_ = skia.Path(); a_.moveTo(-300, 1560); a_.lineTo(640, 1560); a_.lineTo(600, 2100); a_.lineTo(-300, 2100); a_.close(); fill(c, a_, BED, 1.0)
        b_ = skia.Path(); b_.moveTo(640, 1560 + dy); b_.lineTo(1400, 1560 + dy); b_.lineTo(1400, 2100); b_.lineTo(600, 2100); b_.close(); fill(c, b_, BED, 1.0)
        stroke(c, line((-300, 1560), (640, 1560)), (200, 170, 110), 5, 1.0, glow=0.3)
        stroke(c, line((640, 1560 + dy), (1400, 1560 + dy)), (200, 170, 110), 5, 1.0, glow=0.3)
        stroke(c, line((640, 1560 + dy), (600, 2100)), RED, 6, 1.0, glow=1.0)
        if sh > 0: glow_blob(c, 630, 1700, 260, RED, 0.06 * sh)
        for x in (420, 640, 860):
            arrow(c, x, 1480, x, 1480 - 260 * k, YEL, 10, k, head=30)
        label(c, "زلزال", 330, 1820, 84, RED, seg(u, 0.15 * d, 0.3 * d))
    elif i == 4:                                 # the wave runs about 800 km/h, like a plane
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.6)
        lv = 1200; x = lerp(1300, -200, k)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-300, lv, 1400, 2100)); fill(c, p, SEA, 0.6)
        sl = []
        for xx in range(-300, 1420, 16): sl.append((xx, lv - 40 * math.exp(-((xx - x) / 120) ** 2) + 4 * math.sin(xx * 0.03 + t * 2)))
        sp = skia.Path(); sp.moveTo(*sl[0]); [sp.lineTo(*q) for q in sl[1:]]; stroke(c, sp, CYAN, 6, 1.0, glow=0.8)
        plane(c, x, 860, 1.0, 1.3)
        for j in range(5):
            stroke(c, line((x + 160 + 70 * j, 860 + 18 * (j - 2)), (x + 320 + 70 * j, 860 + 18 * (j - 2))), WHITE, 3, 0.3, glow=0.3)
            stroke(c, line((x + 140 + 70 * j, lv - 20 + 10 * (j - 2)), (x + 300 + 70 * j, lv - 20 + 10 * (j - 2))), CYAN, 3, 0.3, glow=0.3)
        label(c, "٨٠٠ كيلو في الساعة", CX, 1500, 90, YEL, seg(u, 0.15 * d, 0.35 * d))
    elif i == 5:                                 # near the shore it slows and grows until it becomes a wall
        k = smooth(seg(u, 0.0, 0.95 * d))
        cam(c, 0.8, 700, 1260, t=t); dark(c); sky(c, t, 0.7); ground(c); town(c)
        x = lerp(1400, 640, k); h = lerp(60, 520, k ** 1.6); w = lerp(260, 120, k)
        sea(c, t, 1370, crest=(x, h, w))
        if k > 0.6: glow_blob(c, x, 1430 - h, 200, WHITE, 0.25 * seg(k, 0.6, 1.0))
    elif i == 6:                                 # one: don't go down to look; turn and run
        k = seg(u, 0.25 * d, d)
        cam(c, 0.8, 700, 1260, t=t); dark(c); sky(c, t, 0.7); ground(c); town(c)
        sea(c, t, 1445)
        x = lerp(560, 160, smooth(k))
        f = 1 if u < 0.25 * d else -1
        tiny(c, x, t, f=f, walk=1.4 if f < 0 else 0.0, s=1.3, lean=8 if f < 0 else 0)
        if f < 0: arrow(c, x - 90, LAND - 360, x - 260, LAND - 360, GREEN, 10, 1.0, head=30)
        check(c, 860, 1010, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: get to high ground at once, or a high floor of a strong building
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.7)
        hill = skia.Path(); hill.moveTo(-300, 1600); hill.cubicTo(100, 1600, 200, 820, 520, 820); hill.cubicTo(700, 820, 760, 1300, 1400, 1600)
        hill.lineTo(1400, 2200); hill.lineTo(-300, 2200); hill.close(); fill(c, hill, (36, 46, 34), 1.0)
        hl = skia.Path(); hl.moveTo(-300, 1600); hl.cubicTo(100, 1600, 200, 820, 520, 820); hl.cubicTo(700, 820, 760, 1300, 1400, 1600)
        stroke(c, hl, GREEN, 6, 1.0, glow=0.6)
        pt = lambda q: ((1 - q) ** 3 * -300 + 3 * (1 - q) ** 2 * q * 100 + 3 * (1 - q) * q * q * 200 + q ** 3 * 520,
                        (1 - q) ** 3 * 1600 + 3 * (1 - q) ** 2 * q * 1600 + 3 * (1 - q) * q * q * 820 + q ** 3 * 820)
        q = lerp(0.45, 0.97, k); px, py = pt(q)
        man(c, px, t, y=py, s=1.3, walk=1.2 if k < 0.98 else 0.0, facing=1, lean=10)
        label(c, "مكان عالي", 520, 1060, 72, GREEN, seg(u, 0.4 * d, 0.6 * d))
        water(c, 1700, t, 1.0, amp=10, fa=0.3)
        check(c, 860, 1010, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: wait... the first wave is not always the biggest
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.7)
        hill = skia.Path(); hill.moveTo(-300, 1000); hill.lineTo(330, 1000); hill.cubicTo(420, 1000, 450, 1500, 520, 1700); hill.lineTo(-300, 1700); hill.close()
        fill(c, hill, (36, 46, 34), 1.0); stroke(c, line((-300, 1000), (330, 1000)), GREEN, 6, 1.0, glow=0.6)
        man(c, 200, t, y=1000, s=1.3, facing=1, gaze=0.7)
        k1 = seg(u, 0.0, 0.5 * d); k2 = seg(u, 0.45 * d, d)
        lv = 1560
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(420, lv, 1400, 2200)); fill(c, p, SEA, 0.6)
        sl = []
        for xx in range(420, 1420, 12):
            y = lv - 120 * math.exp(-((xx - lerp(1300, 560, k1)) / 90) ** 2) * (1 - seg(k1, 0.9, 1.0)) \
                   - 330 * math.exp(-((xx - lerp(1500, 700, k2)) / 140) ** 2) + 5 * math.sin(xx * 0.03 + t * 2)
            sl.append((xx, y))
        sp = skia.Path(); sp.moveTo(*sl[0]); [sp.lineTo(*q) for q in sl[1:]]; stroke(c, sp, CYAN, 6, 1.0, glow=0.8)
        label(c, "أول موجة", lerp(1300, 560, k1), lv - 200, 58, WHITE, (1 - seg(k1, 0.85, 1.0)) * seg(u, 0.05 * d, 0.2 * d))
        if k2 > 0.3: glow_blob(c, lerp(1500, 700, k2), lv - 330, 200, RED, 0.35 * seg(k2, 0.3, 0.6))
    elif i == 9:                                 # if the sea ran from you... run too
        cam(c, 0.8, 700, 1260, t=t); dark(c); sky(c, t, 0.7); ground(c); town(c)
        k = smooth(seg(u, 0.0, 0.7 * d))
        sea(c, t, lerp(1360, 1445, k))
        arrow(c, 780, 1180, 1020, 1180, CYAN, 10, seg(u, 0.05 * d, 0.3 * d), head=30)
        x = lerp(480, 200, smooth(seg(u, 0.3 * d, d)))
        tiny(c, x, t, f=-1, walk=1.4, s=1.3, lean=8)
        arrow(c, x - 90, LAND - 360, x - 280, LAND - 360, GREEN, 10, seg(u, 0.3 * d, 0.5 * d), head=30)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("البحر انسحب فجأة لورا", -1.0, px=96)
    elif i == 1: C("أخطر لحظة على الشط", 0.0, color=RED, px=100)
    elif i == 2: C("علامة إن موجة تسونامي جاية", 0.0, color=RED, px=84)
    elif i == 3: C("زلزال تحت البحر", 0.0, color=YEL, px=100)
    elif i == 4: C("زي الطيارة", 0.0, color=YEL, px=110)
    elif i == 5: C("بتهدى وتعلى… لحد ما تبقى حيطة", 0.0, color=RED, px=78)
    elif i == 6: step(c, u, 1); C("لف واجري", 0.3, color=GREEN, px=110)
    elif i == 7: step(c, u, 2); C("اطلع على مكان عالي فورا", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("أول موجة مش دايما الأكبر", 0.3, color=GREEN, px=84)
    elif i == 9: C("لو البحر هرب منك… اهرب انت كمان", 0.0, color=GREEN, px=74)


def cfg():
    return cfg_default("water", sfx=[(when(2, 0.6), "whoosh", 0.08), (when(3, 0.25), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s92", cfg=cfg)
