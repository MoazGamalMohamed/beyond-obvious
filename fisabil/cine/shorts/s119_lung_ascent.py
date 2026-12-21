# -*- coding: utf-8 -*-
"""Physics of Danger daily short J119: holding your breath while ascending on scuba. Water pressure grows with depth
(about one extra atmosphere per 10 m). From 10 m to the surface the absolute pressure halves (2 atm -> 1 atm), so by
Boyle's law (p V = constant at fixed temperature) the air in the lungs doubles its volume. Exhaling lets it out; held
in, it over-expands and can tear the lung (pulmonary barotrauma, arterial gas embolism). Never hold your breath going
up, ascend slowly while breathing out, learn with a certified instructor (Divers Alert Network).
    python fisabil/cine/shorts/s119_lung_ascent.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s115_helium import lungs

SCRIPT = os.path.join(HERE, "films", "shorts", "S119_lung_ascent.md")
PRE = "FS-P119"; SECTION = {3, 6, 10}
WS = 760                                                   # sea surface
M10 = 1700                                                 # 10 m depth line
SEA = (16, 60, 100)
DS = 2.0


def sea(c, t, a=1.0, marks=True):
    dark(c)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-400, WS, 1500, 2600)); fill(c, p, SEA, 0.85 * a)
    for j in range(8):
        y = WS + 80 + 150 * j; stroke(c, line((-400, y + 8 * math.sin(t + j)), (1500, y + 8 * math.sin(t * 1.2 + j))), CYAN, 2, 0.1 * a, glow=0)
    water(c, WS, t, a, amp=7, x0=-400, x1=1500, fa=0.0, bottom=2600)
    if marks:
        stroke(c, line((40, M10), (260, M10)), WHITE, 6, 0.8 * a, dash=(14, 10))
        label(c, "١٠ متر", 150, M10 + 80, 72, WHITE, 0.9 * a)


def diver(c, x, y, t, a=1.0, kick=1.0, ang=0.0, chest=0.0, held=True, fear=0.0, red=0.0):
    """Diver swimming upward at (x, y) = hip. chest = red glow on the chest."""
    k = 22 * math.sin(t * 6) * kick
    hp = (x, y)
    c.save(); c.translate(x, y); c.rotate(ang); c.translate(-x, -y)
    tk = skia.Path(); tk.addRoundRect(skia.Rect.MakeLTRB(x - 90, y - 300, x - 36, y - 50), 22, 22); fill(c, tk, (200, 160, 40), a); stroke(c, tk, YEL, 4, a, glow=0.4)
    figure(c, hp, DS, t, a, facing=1, fear=fear, red=red,
           feet=((x - 24 + k, y + 125), (x + 24 - k, y + 120)), hands=((x + 60, y - 40), (x + 70, y - 60)))
    for sx in (-1, 1):
        fn = skia.Path(); fn.moveTo(x + 24 * sx + (k if sx < 0 else -k), y + 120); fn.lineTo(x + 24 * sx - 24 + (k if sx < 0 else -k), y + 190); fn.lineTo(x + 24 * sx + 24 + (k if sx < 0 else -k), y + 190); fn.close()
        fill(c, fn, CYAN, a)
    if chest > 0:
        p = point(hp, DS, 1, 0, 0, -100); glow_blob(c, p[0], p[1], 110, RED, 0.7 * chest * a)
    c.restore()
    return point(hp, DS, 1, 0, 0, -171)


def pressure_arrows(c, x, y, r, n, mag, color, a=1.0):
    for j in range(n):
        an = j * 2 * math.pi / n
        x0, y0 = x + (r + mag) * math.cos(an), y + (r + mag) * math.sin(an)
        x1, y1 = x + r * math.cos(an), y + r * math.sin(an)
        arrow(c, x0, y0, x1, y1, color, 6, a, head=20)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # diving on a tank, you came up fast while holding your breath
        cam(c, 0.8, CX, 1300, t=t); sea(c, t)
        k = smooth(seg(u, 0.0, d))
        y = lerp(M10 + 100, WS + 500, k)
        h = diver(c, 540, y, t, kick=1.6)
        speed_lines(c, y - 200, y + 100, t, a=0.4, n=4)
        stroke(c, circle(h[0], h[1] + 30, 70), YEL, 4, 0.6, glow=0.8)
    elif i == 1:                                 # and up there, your chest hurt badly
        cam(c, 1.0, CX, 1150, t=t); sea(c, t, marks=False)
        k = seg(u, 0.1 * d, 0.5 * d)
        diver(c, 540, WS + 300, t, kick=0.4, chest=k, fear=k, red=0.4 * k)
    elif i == 2:                                 # under water, the pressure grows the deeper you go
        cam(c, 0.8, CX, 1300, t=t); sea(c, t)
        for j, (y, m) in enumerate(((WS + 200, 30), (WS + 600, 60), (M10, 100))):
            al = seg(u, (0.1 + 0.2 * j) * d, (0.25 + 0.2 * j) * d)
            pressure_arrows(c, 540, y, 70, 8, m, ORANGE, al)
            fill(c, circle(540, y, 70), WHITE, 0.15 * al); stroke(c, circle(540, y, 70), WHITE, 4, al)
    elif i == 3:                                 # from ten metres to the surface, the pressure drops to half
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.2 * d, 0.6 * d))
        vbar(c, 330, 1600, 180, 700, 1.0, ORANGE, 1.0, None); label(c, "١٠ متر", 330, 1680, 60, WHITE, 1.0)
        vbar(c, 750, 1600, 180, 700, lerp(1.0, 0.5, k), CYAN, 1.0, None); label(c, "السطح", 750, 1680, 60, WHITE, 1.0)
        label(c, "النص", 750, 1600 - 350 - 60, 64, CYAN, seg(u, 0.55 * d, 0.7 * d))
        label(c, "الضغط", CX, 820, 66, ORANGE, 1.0)
    elif i == 4:                                 # so the air in your chest doubles in size
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        lungs(c, CX, 1250, lerp(0.85, 0.85 * math.sqrt(2), k), t, he=0.0)
        label(c, "بيتضاعف", CX, 1720, 76, YEL, seg(u, 0.6 * d, 0.8 * d))
    elif i == 5:                                 # and if you hold your breath, the lung itself can tear
        cam(c, 1.0, CX, 1150, t=t, shake=6 * seg(u, 0.4 * d, 0.5 * d)); dark(c)
        k = seg(u, 0.4 * d, 0.6 * d)
        lungs(c, CX, 1250, 0.85 * math.sqrt(2), t, he=0.0, sore=k)
        for sx in (-1, 1):
            p = skia.Path(); x0 = CX + sx * 200; p.moveTo(x0, 1150); p.lineTo(x0 + 30 * sx, 1200); p.lineTo(x0 - 10 * sx, 1240); p.lineTo(x0 + 40 * sx, 1300)
            stroke(c, p, RED, 8, k, glow=1.0)
    elif i == 6:                                 # one: never hold your breath on the way up
        cam(c, 0.8, CX, 1300, t=t); sea(c, t)
        y = lerp(M10, WS + 500, smooth(seg(u, 0.0, d)))
        diver(c, 540, y, t, kick=1.6)
        xmark(c, 820, 1000, 80, seg(u, 0.3 * d, 0.5 * d), 1.0, w=16)
    elif i == 7:                                 # two: come up slowly, while breathing out
        cam(c, 0.8, CX, 1300, t=t); sea(c, t)
        y = lerp(M10, M10 - 300, smooth(seg(u, 0.0, d)))
        h = diver(c, 540, y, t, kick=0.5)
        bubbles(c, h[0] + 60, h[1] - 20, t, n=8, rise=500, spread=40)
        check(c, 860, 1500, 60, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: learn diving with a certified instructor
        cam(c, 0.8, CX, 1300, t=t); sea(c, t)
        h1 = diver(c, 360, M10 - 200 + 10 * math.sin(t), t, kick=0.5)
        h2 = diver(c, 720, M10 - 200 + 10 * math.sin(t + 1), t, kick=0.5)
        bubbles(c, h1[0] + 60, h1[1] - 20, t, n=5, rise=400); bubbles(c, h2[0] + 60, h2[1] - 20, t + 0.5, n=5, rise=400)
        stroke(c, circle(h1[0], h1[1], 90), GREEN, 5, seg(u, 0.3 * d, 0.5 * d), glow=0.9)
        check(c, CX, 2050, 70, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # one trapped breath... can burst a lung
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, CX, 1150, t=t); dark(c)
        lungs(c, CX, 1250, 0.85 * math.sqrt(2), t, he=0.0, sore=0.6 + 0.3 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("طلعت بسرعة وانت كاتم نفسك", -1.0, px=88)
    elif i == 1: C("وفوق، صدرك وجعك جامد", 0.0, color=RED, px=96)
    elif i == 2: C("الضغط بيزيد كل ما تنزل", 0.0, color=ORANGE, px=92)
    elif i == 3: C("من عشرة متر للسطح… للنص", 0.0, color=CYAN, px=90)
    elif i == 4: C("الهوا اللي في صدرك حجمه بيتضاعف", 0.0, color=YEL, px=80)
    elif i == 5: C("الرئة نفسها ممكن تتقطع", 0.0, color=RED, px=94)
    elif i == 6: step(c, u, 1); C("عمرك ما تكتم نفسك وانت طالع", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("اطلع بالراحة، وانت بتطلع نفس", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("اتعلم الغطس مع مدرب معتمد", 0.3, color=GREEN, px=88)
    elif i == 9: C("نفس واحد محبوس… ممكن يفرتك رئة", 0.0, color=RED, px=82)


def cfg():
    return cfg_default("tense", sfx=[(when(5, 0.45), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s119", cfg=cfg)
