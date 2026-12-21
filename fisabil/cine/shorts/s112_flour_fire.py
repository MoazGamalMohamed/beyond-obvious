# -*- coding: utf-8 -*-
"""Physics of Danger daily short J112: flour in the air (dust explosion). Flour in a bag or a heap burns poorly: the
grains touch each other and little air reaches them. Dispersed as a cloud, every grain is surrounded by air and has a
huge surface area, so a flame front runs through the whole cloud almost at once: a fireball (the same dust-explosion
physics behind grain-silo and flour-mill explosions; NFPA 652 / OSHA combustible dust). Never shake flour or powder
near a flame, never throw flour on a fire, and for a pan fire cover it with the lid and turn the heat off.
    python fisabil/cine/shorts/s112_flour_fire.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S112_flour_fire.md")
PRE = "FS-P112"; SECTION = {3, 6, 10}
CT = 1250; MX = 300; PX = 760                              # counter top, cook, burner
FLOUR = (235, 230, 215)


def stove(c, t, on=1.0, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(PX - 170, CT - 40, PX + 170, CT), 10, 10); fill(c, b, (50, 54, 66), a); stroke(c, b, WHITE, 5, a, glow=0.4)
    if on > 0:
        for j in range(5): flame(c, PX - 80 + 40 * j, CT - 40, 60 * on, t + j, a * on, CYAN)


def sack(c, x, y, ang=0.0, a=1.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(-60, -90); p.lineTo(60, -90); p.lineTo(75, 80); p.quadTo(0, 100, -75, 80); p.close()
    fill(c, p, (200, 190, 160), a); stroke(c, p, WHITE, 5, a, glow=0.3)
    c.restore()


def cloud(c, x0, y0, x1, y1, n, t, a=1.0, color=FLOUR, seed=0):
    for j in range(n):
        q = RND[(seed + j) % 80]
        x = lerp(x0, x1, q[0]) + 14 * math.sin(t * 1.5 + j); y = lerp(y0, y1, q[1]) + 10 * math.cos(t * 1.3 + j)
        glow_blob(c, x, y, 50, color, 0.18 * a)
        fill(c, circle(x, y, 5), color, 0.8 * a)


def fireball(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.6, ORANGE, 0.6 * a); glow_blob(c, x, y, r, YEL, 0.7 * a)
    for j in range(9):
        an = j * 2 * math.pi / 9 + 0.3 * math.sin(t * 3 + j)
        flame(c, x + 0.55 * r * math.cos(an), y + 0.55 * r * math.sin(an) + 0.4 * r, 0.9 * r, t + j, a, ORANGE if j % 2 else YEL)


def shaker(c, t, k, a=1.0, **kw):
    sh = 30 * math.sin(t * 16) * k
    hp = hip(MX)
    bx, by = MX + 230 + sh, CT - 380
    figure(c, hp, PS, t, a, facing=1, hands=((bx - 40, by - 70), (bx - 30, by - 50)), **kw)
    sack(c, bx, by, 110 + 10 * math.sin(t * 16) * k, a, 0.8)
    return (bx + 60, by + 20)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you shook a bag of flour next to the stove
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        stove(c, t)
        k = seg(u, 0.0, 0.3 * d)
        mo = shaker(c, t, 1.0)
        sp = smooth(seg(u, 0.1 * d, d))
        cloud(c, mo[0] - 40, mo[1] - 80, lerp(mo[0] + 60, PX + 140, sp), lerp(mo[1] + 80, CT - 60, sp), 26, t, k)
    elif i == 1:                                 # and the white cloud lit up into a ball of fire
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        stove(c, t)
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        shaker(c, t, 0.0, red=k, fear=k, lean=-12 * k)
        cloud(c, 560, 820, 900, 1200, 26, t, 1 - k)
        fireball(c, 720, 1000, lerp(40, 260, k), t, min(1.0, 3 * k))
    elif i == 2:                                 # flour in the bag doesn't burn easily
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        sack(c, 420, CT - 100, 0, 1.0, 1.4)
        hp = skia.Path(); hp.moveTo(560, CT); hp.quadTo(680, CT - 160, 800, CT); hp.close(); fill(c, hp, FLOUR, 0.9)
        flame(c, 820, CT, 90, t, 1.0)
        smoke(c, 720, CT - 120, t, 0.4, n=4, rise=200, spread=40, sz=0.6)
        xmark(c, 680, 820, 60, seg(u, 0.4 * d, 0.6 * d), 1.0, w=12)
    elif i == 3:                                 # in the air, every grain is alone with air around it
        z = lerp(1.0, 1.2, smooth(seg(u, 0.0, d)))
        cam(c, z, CX, 1150, t=t); dark(c)
        for j in range(5):
            for m in range(5):
                x = 220 + 160 * j + 20 * math.sin(t + j * 2 + m); y = 830 + 160 * m + 20 * math.cos(t * 1.2 + j + m)
                stroke(c, circle(x, y, 54), CYAN, 3, 0.5 * seg(u, 0.2 * d, 0.5 * d), glow=0.6)
                fill(c, circle(x, y, 18), FLOUR, 1.0)
        label(c, "هوا", CX, 1680, 70, CYAN, seg(u, 0.3 * d, 0.5 * d))
    elif i == 4:                                 # so all the grains burn in the same instant, like an explosion
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.15 * d, 0.45 * d)
        for j in range(5):
            for m in range(5):
                x = 220 + 160 * j; y = 830 + 160 * m
                lit = k > (j * 0.12 + 0.02 * m)
                if lit: glow_blob(c, x, y, 90, ORANGE, 0.7); fill(c, circle(x, y, 22), YEL, 1.0)
                else: stroke(c, circle(x, y, 54), CYAN, 3, 0.5, glow=0.6); fill(c, circle(x, y, 18), FLOUR, 1.0)
        flame(c, 100, 1200, 160, t, 1.0)
        glow_blob(c, CX, 1150, 600, YEL, 0.35 * seg(u, 0.4 * d, 0.55 * d) * (1 - seg(u, 0.7 * d, d)))
    elif i == 5:                                 # the same thing that blows up factories and grain silos
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        for x in (300, 540, 780):
            s_ = skia.Path(); s_.addRect(skia.Rect.MakeLTRB(x - 100, FL - 500, x + 100, FL)); fill(c, s_, (50, 54, 66), 1.0); stroke(c, s_, WHITE, 5, 1.0, glow=0.4)
            r_ = skia.Path(); r_.moveTo(x - 100, FL - 500); r_.lineTo(x, FL - 590); r_.lineTo(x + 100, FL - 500); r_.close(); fill(c, r_, (60, 64, 78), 1.0); stroke(c, r_, WHITE, 5, 1.0, glow=0.4)
        k = smooth(seg(u, 0.2 * d, 0.6 * d))
        fireball(c, 540, FL - 500, lerp(30, 200, k), t, min(1.0, 3 * k))
        smoke(c, 540, FL - 600, t, k, n=8, rise=400, spread=300, sz=1.4)
    elif i == 6:                                 # one: never shake flour or powder next to a fire
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        stove(c, t)
        mo = shaker(c, t, 1.0)
        cloud(c, mo[0] - 40, mo[1] - 60, mo[0] + 120, mo[1] + 120, 14, t)
        xmark(c, CX, 1680, 80, seg(u, 0.3 * d, 0.5 * d), 1.0, w=14)
    elif i == 7:                                 # two: and never throw flour on a fire
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        stove(c, t, 0.0)
        rim = pot(c, PX, CT - 40, w=240, h=110)
        flame(c, PX, rim, 220, t, 1.0)
        hp = hip(MX)
        figure(c, hp, PS, t, 1.0, facing=1, hands=((MX + 260, CT - 420), (MX + 250, CT - 400)))
        cloud(c, MX + 280, CT - 420, PX - 40, rim - 120, 16, t, 0.9)
        xmark(c, CX, 1680, 80, seg(u, 0.3 * d, 0.5 * d), 1.0, w=14)
    elif i == 8:                                 # three: if the pot catches fire, close the lid on it and turn the fire off
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL); counter(c, CT)
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); off = seg(u, 0.5 * d, 0.65 * d)
        stove(c, t, 1 - off)
        rim = pot(c, PX, CT - 40, w=240, h=110)
        flame(c, PX, rim, 220 * (1 - k), t, 1 - k)
        lx, ly = lerp(PX - 220, PX, k), lerp(rim - 260, rim - 4, k)
        lid(c, lx, ly, lerp(-30, 0, k))
        knob = (PX + 140, CT + 20); stroke(c, circle(knob[0], knob[1], 22), GREEN if off > 0.5 else WHITE, 6, 1.0, glow=0.6)
        man(c, MX, t, facing=1, hands=((lx - 110, ly - 10), (knob[0] - 20, knob[1]) if off > 0 else None))
        check(c, 300, 820, 55, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # something you eat every day... can explode
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, CX, 1150, t=t); dark(c)
        cloud(c, CX - 300, 900, CX + 300, 1150, 24, t, 0.8)
        sack(c, CX, 1300, 0, 1.0, 2.0)
        glow_blob(c, CX, 1150, 380, ORANGE, 0.25 + 0.15 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نفضت كيس دقيق جنب البوتاجاز", -1.0, px=86)
    elif i == 1: C("السحابة البيضا ولعت كرة نار", 0.0, color=RED, px=88)
    elif i == 2: C("الدقيق في الكيس ما بيولعش", 0.0, color=YEL, px=88)
    elif i == 3: C("كل حباية حوالينها هوا", 0.0, color=CYAN, px=94)
    elif i == 4: C("بتولع في نفس اللحظة… زي الانفجار", 0.0, color=RED, px=80)
    elif i == 5: C("بيفجر مصانع وصوامع غلال", 0.0, color=RED, px=90)
    elif i == 6: step(c, u, 1); C("عمرك ما تنفض دقيق جنب النار", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("عمرك ما ترمي دقيق على حريقة", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("اقفل عليها الغطا… واطفي النار", 0.3, color=GREEN, px=84)
    elif i == 9: C("حاجة بتاكلها كل يوم… ممكن تنفجر", 0.0, color=RED, px=82)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.2), "whoosh", 0.10), (when(4, 0.3), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s112", cfg=cfg)
