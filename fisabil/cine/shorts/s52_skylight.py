# -*- coding: utf-8 -*-
"""Physics of Danger daily short J52: stepping on a clear plastic roof sheet (skylight). All your weight on the small
area of a foot = high pressure (P = F / A), far above what the thin sheet can carry, and sunlight (UV) ages the plastic
and makes it brittle. Rules: never step on clear or thin sheets, walk on the beams only, spread your weight on a wide
board if you must cross, roofs are not play areas.
    python fisabil/cine/shorts/s52_skylight.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S52_skylight.md")
PRE = "FS-P052"; SECTION = {3, 6, 10}
RF = 1200                                                   # roof surface
P0, P1 = 520, 780                                           # the clear panel
BEAMS = (120, 520, 780, 1180)
_R = np.random.default_rng(52).random((40, 4))
AGED = (230, 200, 120)


def roof(c, t, a=1.0, broken=0.0, aged=0.0, glow=0.0):
    dark(c)
    sky = skia.Path(); sky.addRect(skia.Rect.MakeLTRB(-2000, -2000, 3000, RF)); fill(c, sky, (14, 16, 30), a)
    inside = skia.Path(); inside.addRect(skia.Rect.MakeLTRB(-2000, RF + 40, 3000, RF + 2400)); fill(c, inside, (8, 8, 12), a)
    for x0, x1 in ((-2000, P0), (P1, 3000)):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, RF, x1, RF + 30)); fill(c, p, (40, 42, 54), a)
        stroke(c, line((x0, RF), (x1, RF)), WHITE, 6, a, glow=0.4)
        for x in range(int(max(x0, -400)), int(min(x1, 1600)), 40):
            stroke(c, line((x, RF + 4), (x, RF + 26)), DIM, 3, 0.6 * a, glow=0, core=False)
    for x in BEAMS:
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(x - 18, RF + 30, x + 18, RF + 90)); fill(c, b, (60, 62, 74), a); stroke(c, b, WHITE, 4, a, glow=0.2)
    stroke(c, line((-2000, RF + 90), (3000, RF + 90)), DIM, 5, a, glow=0.2)
    if broken < 1.0:
        colr = lerp_col(CYAN, AGED, aged)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(P0, RF + 2, P1, RF + 26)); fill(c, p, colr, (0.22 + 0.3 * glow) * a * (1 - broken))
        stroke(c, p, colr, 4, a * (1 - broken), glow=0.8 + glow)


def lerp_col(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def cracks(c, x, y, k, a=1.0, n=7, r=120, color=WHITE):
    if k <= 0: return
    for j in range(n):
        q = _R[j]; an = math.pi * (0.1 + 0.8 * q[0]) * (1 if j % 2 else -1)
        p = skia.Path(); p.moveTo(x, y)
        L = r * k * (0.5 + 0.5 * q[1])
        p.lineTo(x + 0.5 * L * math.cos(an) + 10 * (q[2] - 0.5), y + 0.12 * L * abs(math.sin(an)))
        p.lineTo(x + L * math.cos(an), y + 0.2 * L * abs(math.sin(an)) * q[3])
        stroke(c, p, color, 3, a, glow=0.9)


def shards(c, x, y, k, a=1.0, color=CYAN):
    for j in range(14):
        q = _R[20 + j % 20]
        px = x + (q[0] - 0.5) * 240 + (q[1] - 0.5) * 120 * k; py = y + 700 * k * k * (0.6 + 0.6 * q[2])
        s = skia.Path(); s.moveTo(px, py); s.lineTo(px + 26, py + 8 * q[3]); s.lineTo(px + 10, py + 22); s.close()
        fill(c, s, color, 0.4 * a); stroke(c, s, color, 3, a, glow=0.6)


def ball(c, x, y, r=40, a=1.0, t=0.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(ORANGE, 0.85 * a)))
    stroke(c, circle(x, y, r), WHITE, 4, a, glow=0.5)
    stroke(c, line((x - r, y), (x + r, y)), (40, 20, 10), 3, a, glow=0, core=False)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you go up on the roof to fetch a ball
        k = seg(u, 0.0, d)
        cam(c, 0.8, 600, 1050, t=t); roof(c, t)
        ball(c, 880, RF - 40)
        man(c, lerp(-100, 380, k), t, y=RF, facing=1, walk=1.3, gaze=0.3)
    elif i == 1:                                 # and step onto a clear plastic sheet
        k = smooth(seg(u, 0.0, 0.6 * d))
        cam(c, 1.4, 560, 980, t=t); roof(c, t, glow=0.6 * seg(u, 0.5 * d, 0.7 * d))
        ball(c, 880, RF - 40)
        x = lerp(380, 600, k)
        man(c, x, t, y=RF, facing=1, walk=1.0 * (1 - k), gaze=0.6, fear=seg(u, 0.75 * d, d))
        cracks(c, x + 20, RF + 10, seg(u, 0.65 * d, d), r=140)
    elif i == 2:                                 # the sheet breaks... and you fall
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.1, 640, 1100 + 300 * k, t=t, shake=1.0 - seg(u, 0.0, 0.4 * d)); roof(c, t, broken=min(1.0, k * 4))
        ball(c, 880, RF - 40)
        yy = RF + 0.5 * 2400 * (k * 0.9) ** 2
        man(c, 640, t, y=yy, facing=1, fear=1.0, hands=(point(hip(640, yy), PS, 1, 0, -120, -190), point(hip(640, yy), PS, 1, 0, 130, -190)))
        shards(c, 650, RF + 10, k)
    elif i == 3:                                 # all your weight comes down on the small area of your foot
        k = seg(u, 0.1 * d, 0.5 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        pl = skia.Path(); pl.addRect(skia.Rect.MakeLTRB(80, 1360, 1000, 1400)); fill(c, pl, CYAN, 0.2); stroke(c, pl, CYAN, 5, 1.0, glow=0.8)
        sh = skia.Path(); sh.moveTo(440, 1360); sh.lineTo(440, 1270); sh.quadTo(450, 1230, 520, 1230); sh.lineTo(700, 1300); sh.quadTo(730, 1330, 720, 1360); sh.close()
        fill(c, sh, (240, 236, 228)); stroke(c, sh, WHITE, 6, 1.0, glow=0.4)
        stroke(c, line((440, 1270), (450, 720)), WHITE, 60, 1.0, glow=0.2)
        for j in range(5):
            xx = lerp(200, 880, j / 4)
            arrow(c, xx, 660, lerp(xx, 470 + 55 * j, k), lerp(740, 1205 + 14 * j, k), RED, 9, seg(u, 0.0, 0.2 * d), head=24)
        fp = skia.Path(); fp.addRect(skia.Rect.MakeLTRB(440, 1362, 720, 1380)); fill(c, fp, RED, 0.6 * k); stroke(c, fp, RED, 5, k, glow=1.2)
    elif i == 4:                                 # and that pressure is far more than the sheet can take
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        lim = 1300 - 300
        stroke(c, line((260, lim), (820, lim)), GREEN, 6, 1.0, glow=1.0, dash=(24, 16))
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(440, 1300 - 680 * k, 640, 1300)); fill(c, b, RED, 0.45); stroke(c, b, RED, 6, 1.0, glow=1.0)
        stroke(c, line((300, 1300), (780, 1300)), WHITE, 6, 1.0, glow=0.3)
        text(c, "ضغط رجلك", 540, 1420, 68, RED, 1.0, maxw=500); text(c, "حد اللوح", 930, lim, 60, GREEN, 1.0, maxw=220)
        cracks(c, 540, 1300, seg(u, 0.5 * d, 0.9 * d), r=260, color=CYAN)
    elif i == 5:                                 # and the sun ages the plastic and makes it weaker
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.3, 650, 1080, t=t); roof(c, t, aged=k)
        glow_blob(c, 860, 780, 220, YEL, 0.5); stroke(c, circle(860, 780, 90), YEL, 8, 1.0, glow=1.4)
        for j in range(6):
            ph = (t * 0.8 + j / 6) % 1.0; x0 = 790 - 40 * j
            arrow(c, x0, 870, lerp(x0, x0 - 160, ph), lerp(870, RF - 10, ph), (200, 120, 255), 6, math.sin(ph * math.pi), head=18)
        for j in range(5):
            cracks(c, P0 + 40 + 45 * j, RF + 12, k * seg(u, (0.3 + 0.1 * j) * d, (0.5 + 0.1 * j) * d), r=60, n=3, color=WHITE)
    elif i == 6:                                 # one: never step on a clear sheet or thin metal
        k = smooth(seg(u, 0.1 * d, 0.45 * d))
        cam(c, 1.5, 560, 980, t=t); roof(c, t, glow=0.4)
        x = 420; hp = hip(x, RF)
        man(c, x, t, y=RF, facing=1, gaze=0.8, feet=(None, (lerp(x + 40, 600, k), RF - 40 * math.sin(k * math.pi) - 30 * k)))
        xmark(c, 650, 860, 50, seg(u, 0.55 * d, 0.75 * d))
    elif i == 7:                                 # two: walk on the beams only
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        for j in range(3):                                         # roof seen from above: sheets between beams
            x0, x1 = 160 + 260 * j, 160 + 260 * (j + 1)
            sh = skia.Path(); sh.addRect(skia.Rect.MakeLTRB(x0 + 14, 760, x1 - 14, 1700))
            if j == 1: fill(c, sh, CYAN, 0.18); stroke(c, sh, CYAN, 5, 1.0, glow=0.8)
            else: fill(c, sh, (40, 42, 54)); stroke(c, sh, DIM, 4, 1.0, glow=0)
        for j in range(4):
            x = 160 + 260 * j
            stroke(c, line((x, 740), (x, 1720)), GREEN if j == 2 else WHITE, 18, 1.0, glow=0.9 if j == 2 else 0.2)
        n = int(k * 8)
        for m in range(n):
            y = 1640 - 110 * m; fx = 680 + (12 if m % 2 else -12)
            fp = skia.Path(); fp.addOval(skia.Rect.MakeLTRB(fx - 14, y - 30, fx + 14, y + 30)); fill(c, fp, GREEN, 0.9)
        check(c, 810, 1500, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: if you must cross, spread your weight on a wide board
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.25, 650, 960, t=t); roof(c, t)
        bd = skia.Path(); bd.addRect(skia.Rect.MakeLTRB(380, RF - 26, 920, RF)); fill(c, bd, ORANGE, 0.35); stroke(c, bd, ORANGE, 6, 1.0, glow=0.8)
        x = lerp(380, 780, k)
        man(c, x, t, y=RF - 26, facing=1, walk=1.0, gaze=0.2)
        for j in range(9):
            xx = lerp(400, 900, j / 8)
            arrow(c, xx, RF + 40, xx, RF + 90, YEL, 5, 0.9, head=14)
        check(c, 650, 860, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and children: the roof is not a playground
        k = seg(u, 0.0, d)
        cam(c, 0.9, 600, 1050, t=t); roof(c, t, glow=0.3)
        ball(c, lerp(300, 700, (k * 2) % 1.0), RF - 40 - 120 * abs(math.sin(k * 2 * math.pi)))
        man(c, lerp(150, 380, k), t, y=RF, s=1.2, facing=1, walk=1.6, gaze=0.3)
        xmark(c, 600, 820, 60, seg(u, 0.5 * d, 0.7 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("طلعت على السطح تجيب كورة", -1.0, px=88)
    elif i == 1: C("ودست على لوح بلاستيك شفاف", 0.0, px=86)
    elif i == 2: C("واللوح اتكسر… وانت وقعت", 0.0, color=RED, px=90)
    elif i == 3: C("وزنك كله على مساحة رجلك", 0.0, color=YEL, px=92)
    elif i == 4: C("الضغط أكبر من اللي اللوح يستحمله", 0.0, color=RED, px=78)
    elif i == 5: C("الشمس بتخلي البلاستيك أضعف", 0.0, color=YEL, px=86)
    elif i == 6: step(c, u, 1); C("ما تدوسش على لوح شفاف", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("امشي على الكمرات بس", 0.3, color=GREEN, px=98)
    elif i == 8: step(c, u, 3); C("وزع وزنك على لوح خشب عريض", 0.3, color=GREEN, px=84)
    elif i == 9: C("السطح مش مكان لعب", 0.0, color=CYAN, px=100)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.02), "crackle", 0.08), (when(2, 0.1), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s52", cfg=cfg)
