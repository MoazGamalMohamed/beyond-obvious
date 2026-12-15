# -*- coding: utf-8 -*-
"""Physics of Danger daily short J60: an overloaded small boat. Every extra person pushes the hull deeper, so the side
above the water (freeboard) shrinks until a small wave comes over it; when everyone moves to one side the centre of
mass shifts, the boat rolls, water pours in and it capsizes. Rules: life jacket for everyone, never above the boat's
limit, stay seated and spread on both sides, don't go out when the wind is strong.
    python fisabil/cine/shorts/s60_boat.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from neon_j01 import water

SCRIPT = os.path.join(HERE, "films", "shorts", "S60_overloaded_boat.md")
PRE = "FS-P060"; SECTION = {3, 6, 10}
WL = 1250                                                   # river surface
BX = 540                                                    # boat centre
HW, HH = 330, 150                                           # hull half-width, hull height
PS2 = 0.95                                                  # people on board
VEST = (255, 140, 40)


def river(c, t, a=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-3000, -2000, 4000, WL)); fill(c, sk, (16, 20, 36), a)
    bank = skia.Path(); bank.moveTo(-3000, WL - 30); bank.lineTo(4000, WL - 30); bank.lineTo(4000, WL - 120)
    for x in range(4000, -3001, -120): bank.lineTo(x, WL - 120 - 50 * math.sin(x * 0.01) - 30 * math.sin(x * 0.03))
    bank.close(); fill(c, bank, (20, 40, 26), a)
    for x in range(-600, 1800, 260): stroke(c, line((x, WL - 140), (x + 20, WL - 420)), (40, 90, 60), 8, 0.7 * a, glow=0.2)


def hull_deck(sink): return WL - HH + sink                    # deck line (top of hull) before rolling


def boat(c, t, people, sink=60.0, roll=0.0, a=1.0, vests=0.0, sit=False, bob=1.0):
    """Hull floating with its bottom `sink` px below... (sink = how deep the hull sits); people = list of x offsets on
    the deck (standing unless sit). The whole boat + crew rolls by `roll` degrees about the waterline centre."""
    y0 = WL + sink - HH + 4 * math.sin(t * 1.6) * bob
    c.save(); c.translate(BX, WL); c.rotate(roll + 1.5 * math.sin(t * 1.2) * bob); c.translate(-BX, -WL)
    for ox in people:
        x = BX + ox
        if sit:
            hp = (x, y0 - 20)
            figure(c, hp, PS2, t, a, facing=1 if ox < 0 else -1, feet=((x + 50 * (1 if ox < 0 else -1), y0), (x + 70 * (1 if ox < 0 else -1), y0)), knee=(1, 1))
            vy = y0 - 20
        else:
            man(c, x, t, y=y0, s=PS2, a=a, facing=1 if ox < 0 else -1)
            vy = y0 - LEG * PS2
        if vests > 0:
            v = skia.Path(); v.addRoundRect(skia.Rect.MakeLTRB(x - 34, vy - 120, x + 34, vy - 10), 14, 14)
            fill(c, v, VEST, 0.8 * vests * a); stroke(c, v, VEST, 4, vests * a, glow=0.9)
    h = skia.Path(); h.moveTo(BX - HW - 40, y0); h.lineTo(BX + HW + 40, y0); h.lineTo(BX + HW - 40, y0 + HH); h.lineTo(BX - HW + 40, y0 + HH); h.close()
    fill(c, h, (40, 30, 24), a); stroke(c, h, ORANGE, 7, a, glow=0.7)
    stroke(c, line((BX - HW - 20, y0 + 30), (BX + HW + 20, y0 + 30)), ORANGE, 3, 0.5 * a, glow=0.2)
    c.restore()
    return y0


def wave(c, t, x0, x1, amp, a=1.0):
    p = skia.Path(); p.moveTo(x0, WL)
    for m in range(41):
        f = m / 40; p.lineTo(lerp(x0, x1, f), WL - amp * math.sin(f * math.pi) ** 2)
    stroke(c, p, CYAN, 7, a, glow=1.0)


def bracket(c, x, y0, y1, color, a=1.0):
    stroke(c, line((x, y0), (x, y1)), color, 7, a, glow=0.9)
    for y in (y0, y1): stroke(c, line((x - 22, y), (x + 22, y)), color, 7, a, glow=0.9)


CROWD = [-260, -190, -120, -50, 20, 90, 160, 230, 290]


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a small boat on the Nile, with lots of people in it
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(0.95, 1.15, k), BX, 1150, t=t); river(c, t)
        boat(c, t, CROWD, sink=125)
        water(c, WL, t, amp=8)
    elif i == 1:                                 # everyone got up to take a photo on one side
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.1, BX, 1150, t=t); river(c, t)
        ppl = [lerp(x, 90 + 0.35 * (x + 260), k) for x in CROWD]
        boat(c, t, ppl, sink=125, roll=9 * k)
        water(c, WL, t, amp=8)
    elif i == 2:                                 # and the water came in... and the boat turned over
        k = seg(u, 0.0, 0.7 * d); kr = ein(k)
        cam(c, 1.0, BX, 1150, t=t, shake=0.6 * seg(u, 0.3 * d, 0.5 * d)); river(c, t)
        ppl = [90 + 0.35 * (x + 260) for x in CROWD]
        boat(c, t, ppl if k < 0.5 else [], sink=125 + 110 * kr, roll=9 + 66 * kr)
        for j, x in enumerate(ppl[:6]):
            if k > 0.45:
                f = seg(k, 0.45, 1.0)
                c.drawCircle(BX + x + 80 + 40 * j * f, WL - 30 + 10 * math.sin(t * 3 + j), 26, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.9)))
        water(c, WL, t, amp=10)
        for j in range(8):
            q = j / 8; f = seg(k, 0.35, 0.9)
            c.drawCircle(BX + 300 + 200 * math.cos(q * 6.28) * f, WL - 200 * f * math.sin(q * 3.14), 10, skia.Paint(AntiAlias=True, Color=col(CYAN, (1 - f) * 0.9)))
    elif i == 3:                                 # each extra person sits the boat deeper in the water
        k = seg(u, 0.05 * d, 0.9 * d); n = 1 + int(k * 8.99)
        cam(c, 1.0, BX, 1150, t=t); river(c, t)
        boat(c, t, CROWD[:n], sink=30 + 11 * n)
        water(c, WL, t, amp=6)
        arrow(c, BX + HW + 120, WL - 200, BX + HW + 120, WL - 80 + 4 * n, YEL, 10, seg(u, 0.1 * d, 0.3 * d), head=26)
    elif i == 4:                                 # so the side above the water shrinks until a small wave comes over it
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.4, BX + 200, 1180, t=t); river(c, t)
        sink = lerp(40, 135, k)
        y0 = boat(c, t, CROWD, sink=sink, bob=0.3)
        water(c, WL, t, amp=6)
        bracket(c, BX + HW + 110, y0, WL, YEL)
        wk = seg(u, 0.65 * d, 0.95 * d)
        wave(c, t, BX + HW + 300 - 400 * wk, BX + HW + 600 - 400 * wk, 30 + 20 * wk, a=wk)
    elif i == 5:                                 # and if people crowd to one side, the boat leans and flips
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, BX, 1150, t=t); river(c, t)
        ppl = [lerp(x, 90 + 0.35 * (x + 260), k) for x in CROWD]
        boat(c, t, ppl, sink=125, roll=lerp(0, 22, k))
        water(c, WL, t, amp=8)
        cx_ = BX + sum(ppl) / len(ppl)
        c.drawCircle(cx_, WL - 220, 22, skia.Paint(AntiAlias=True, Color=col(RED)))
        arrow(c, cx_, WL - 220, cx_, WL - 60, RED, 8, 1.0, head=22)
        c.drawCircle(BX, WL - 40, 18, skia.Paint(AntiAlias=True, Color=col(CYAN)))
        arrow(c, BX, WL - 40, BX, WL - 200, CYAN, 8, 1.0, head=22)
    elif i == 6:                                 # one: everyone wears a life jacket, even if they can swim
        k = seg(u, 0.1 * d, 0.6 * d)
        cam(c, 1.15, BX, 1150, t=t); river(c, t)
        boat(c, t, [-220, -110, 0, 110, 220], sink=70, vests=k)
        water(c, WL, t, amp=6)
        check(c, BX, 760, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: never more people than the boat can carry
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, BX, 1150, t=t); river(c, t)
        dk = skia.Path(); dk.addRect(skia.Rect.MakeLTRB(-300, WL - 60, 110, WL - 30)); fill(c, dk, (60, 50, 40)); stroke(c, dk, WHITE, 5, 1.0, glow=0.3)
        boat(c, t, [-170, -50, 70, 190], sink=70)
        water(c, WL, t, amp=6)
        man(c, 40, t, y=WL - 60, s=PS2, facing=1)
        xmark(c, 40, WL - 360, 40, seg(u, 0.5 * d, 0.7 * d))
        check(c, BX, 760, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: stay seated, spread over both sides
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.15, BX, 1150, t=t); river(c, t)
        boat(c, t, [-240, -120, 120, 240], sink=70, sit=True)
        water(c, WL, t, amp=6)
        check(c, BX, 820, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # and if the wind is strong, don't go out at all
        k = seg(u, 0.0, d)
        cam(c, 1.0, BX, 1150, t=t); river(c, t)
        dk = skia.Path(); dk.addRect(skia.Rect.MakeLTRB(-300, WL - 60, 200, WL - 30)); fill(c, dk, (60, 50, 40)); stroke(c, dk, WHITE, 5, 1.0, glow=0.3)
        water(c, WL, t, amp=26)
        for j in range(5):
            ph = (t * 1.2 + j / 5) % 1.0; y = 700 + 90 * j
            arrow(c, -100 + 900 * ph, y, 80 + 900 * ph, y, CYAN, 7, math.sin(ph * math.pi), head=20)
        man(c, 60, t, y=WL - 60, s=PS2, facing=1)
        xmark(c, 700, 1080, 55, seg(u, 0.5 * d, 0.7 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("مركب صغير… وناس كتير", -1.0, px=100)
    elif i == 1: C("الكل قام يتصور على جنب واحد", 0.0, px=86)
    elif i == 2: C("والمية دخلت… والمركب اتقلب", 0.0, color=RED, px=88)
    elif i == 3: C("كل واحد زيادة… المركب يغطس أكتر", 0.0, color=YEL, px=80)
    elif i == 4: C("لحد ما موجة صغيرة تعدّيه", 0.0, color=RED, px=92)
    elif i == 5: C("على جنب واحد… بيميل ويتقلب", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("كل واحد يلبس سترة نجاة", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("مش أكتر من العدد اللي يشيله", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("اقعدوا… ومتوزعين على الجنبين", 0.3, color=GREEN, px=86)
    elif i == 9: C("الهوا شديد؟ ما تطلعوش", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.3), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s60", cfg=cfg)
