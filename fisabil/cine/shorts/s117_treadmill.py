# -*- coding: utf-8 -*-
"""Physics of Danger daily short J117: a home treadmill. The belt keeps running while a child's hand stays still on
it; the sliding friction between them turns into heat within seconds, burning and stripping the skin (friction
burn), and the belt drags the hand toward the gap at the rear roller. Remove the safety key after use, unplug it,
and keep children out of the room while it runs (US CPSC treadmill warnings).
    python fisabil/cine/shorts/s117_treadmill.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S117_treadmill.md")
PRE = "FS-P117"; SECTION = {3, 6, 10}
RX, FX, BY, RR = 440, 900, FL - 110, 40                    # rear roller x, front roller x, belt top y, roller radius
KS2 = 1.7
KEY = (980, FL - 430)


def treadmill(c, t, run=1.0, a=1.0, belt_c=WHITE, key=True):
    stroke(c, line((FX + 20, BY + 40), (FX + 80, FL - 400)), WHITE, 14, a, glow=0.3)
    cs = skia.Path(); cs.addRoundRect(skia.Rect.MakeLTRB(FX + 10, FL - 490, FX + 160, FL - 390), 16, 16); fill(c, cs, (40, 46, 58), a); stroke(c, cs, CYAN, 5, a, glow=0.5)
    if key:
        stroke(c, line(KEY, (KEY[0] + 10, KEY[1] + 70)), RED, 5, a); fill(c, circle(KEY[0], KEY[1], 16), RED, a)
    fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(RX - 60, BY - 10, FX + 60, BY + 2 * RR + 20), 30, 30); fill(c, fr, (36, 40, 50), a)
    for x in (RX - 30, FX + 30): stroke(c, line((x, BY + 2 * RR + 20), (x, FL)), WHITE, 10, a)
    bl = skia.Path(); bl.addRoundRect(skia.Rect.MakeLTRB(RX - RR, BY, FX + RR, BY + 2 * RR), RR, RR); stroke(c, bl, belt_c, 8, a, glow=0.5)
    for x in (RX, FX):
        stroke(c, circle(x, BY + RR, RR - 10), WHITE, 4, a)
        an = -t * 12 * run; stroke(c, line((x, BY + RR), (x + (RR - 10) * math.cos(an), BY + RR + (RR - 10) * math.sin(an))), WHITE, 4, a)
    for j in range(8):                                     # belt marks moving toward the rear on top
        q = ((j / 8) - t * 0.6 * run) % 1.0
        x = lerp(RX, FX, q); stroke(c, line((x, BY - 4), (x, BY + 6)), belt_c, 5, a)


def plug_cord(c, plugged=1.0, a=1.0):
    ws = skia.Path(); ws.addRoundRect(skia.Rect.MakeLTRB(980, FL - 300, 1060, FL - 180), 10, 10); fill(c, ws, (50, 54, 66), a); stroke(c, ws, WHITE, 5, a)
    px = lerp(900, 980, plugged)
    cd = skia.Path(); cd.moveTo(FX + 60, BY + 60); cd.quadTo(FX + 20, FL - 10, px - 30, FL - 240); stroke(c, cd, WHITE, 5, a)
    pl = skia.Path(); pl.addRect(skia.Rect.MakeLTRB(px - 40, FL - 260, px, FL - 220)); fill(c, pl, ORANGE, a)
    return (px - 20, FL - 240)


def child(c, t, hand, fear=0.0, red=0.0, a=1.0, pull=0.0):
    hp = (RX - 200 + 60 * pull, FL - 70)
    r = kid(c, hp, KS2, t, a, lean=35 + 20 * pull, f=1, feet=((hp[0] - 50, FL), (hp[0] + 40, FL)), fear=fear,
            hands=(hand, (hand[0] - 20, hand[1] + 10)), gaze=0.5)
    if red > 0: glow_blob(c, hand[0], hand[1], 90, RED, 0.8 * red)
    return r


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the treadmill is on, and your son put his hand on the belt
        cam(c, 1.2, 560, 1300, t=t); dark(c); floor(c, FL)
        treadmill(c, t)
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        child(c, t, (lerp(RX - 60, RX + 40, k), lerp(BY - 120, BY - 6, k)))
    elif i == 1:                                 # and the belt pulled his hand down
        cam(c, 1.2, 560, 1300, t=t); dark(c); floor(c, FL)
        treadmill(c, t)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        an = lerp(-90, -160, k)
        hand = (RX + (RR) * math.cos(math.radians(an)) + lerp(40, 0, k), BY + RR + RR * math.sin(math.radians(an)))
        child(c, t, hand, fear=k, red=seg(u, 0.4 * d, 0.7 * d), pull=k)
    elif i == 2:                                 # the belt runs, and your son's hand is still
        cam(c, 1.5, RX + 20, BY - 60, t=t); dark(c); floor(c, FL)
        treadmill(c, t)
        hand = (RX + 120, BY - 6)
        child(c, t, hand)
        for j in range(3):
            q = (t * 1.2 + j / 3) % 1.0
            arrow(c, RX + 360 - 200 * q, BY + 30, RX + 300 - 200 * q, BY + 30, YEL, 6, math.sin(math.pi * q), head=18)
        stroke(c, circle(hand[0], hand[1], 34), CYAN, 4, 1.0, glow=0.8)
    elif i == 3:                                 # and the friction between them makes big heat in seconds
        cam(c, 1.5, RX + 20, BY - 60, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.1 * d, 0.8 * d)
        treadmill(c, t, belt_c=tuple(int(lerp(v, w, k)) for v, w in zip(WHITE, ORANGE)))
        hand = (RX + 120, BY - 6)
        child(c, t, hand, fear=0.5 * k)
        glow_blob(c, hand[0], hand[1], 60 + 80 * k, ORANGE, 0.8 * k)
        heat_waves(c, hand[0] - 60, hand[0] + 60, hand[1] - 40, t, k, ORANGE, 3)
    elif i == 4:                                 # so the skin burns and peels, as if it were on fire
        cam(c, 1.5, RX + 20, BY - 60, t=t); dark(c); floor(c, FL)
        treadmill(c, t, belt_c=ORANGE)
        hand = (RX + 120, BY - 6)
        child(c, t, hand, fear=1.0, red=1.0)
        flame(c, hand[0] + 50, BY - 10, 90 * seg(u, 0.2 * d, 0.5 * d), t, 0.9)
    elif i == 5:                                 # and the belt pulls the hand toward the gap underneath
        cam(c, 1.8, RX, BY + 20, t=t); dark(c); floor(c, FL)
        treadmill(c, t)
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        hand = (RX + lerp(90, 10, k), BY - 6 + lerp(0, 20, k))
        child(c, t, hand, fear=1.0)
        gp = (RX - RR + 6, BY + RR); glow_blob(c, gp[0], gp[1], 70, RED, 0.6 + 0.2 * math.sin(t * 6))
        stroke(c, circle(gp[0], gp[1], 46), RED, 5, 1.0, glow=1.0)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(RX - RR - 20, BY - 20, RX + RR + 20, BY + 2 * RR + 20), -60, -120); stroke(c, p, RED, 8, 1.0, glow=1.0)
    elif i == 6:                                 # one: take out the safety key when you finish
        cam(c, 1.2, 640, 1250, t=t); dark(c); floor(c, FL)
        k = smooth(seg(u, 0.2 * d, 0.5 * d))
        treadmill(c, t, run=1 - k, key=False)
        kx, ky = lerp(KEY[0], KEY[0] - 120, k), lerp(KEY[1], KEY[1] + 40, k)
        stroke(c, line((kx, ky), (kx + 10, ky + 70)), RED, 5, 1.0); fill(c, circle(kx, ky, 16), RED, 1.0)
        man(c, 700, t, facing=1, hands=((kx - 10, ky + 10), None))
        check(c, 300, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: unplug it
        cam(c, 1.2, 640, 1250, t=t); dark(c); floor(c, FL)
        k = smooth(seg(u, 0.2 * d, 0.5 * d))
        treadmill(c, t, run=1 - k)
        pl = plug_cord(c, 1 - k)
        man(c, 760, t, facing=1, lean=30, hands=(pl, None))
        check(c, 300, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: kids out of the room while it's on
        cam(c, 0.9, CX, 1200, t=t); dark(c); floor(c, FL)
        wl = skia.Path(); wl.addRect(skia.Rect.MakeLTRB(200, FL - 640, 240, FL)); fill(c, wl, (40, 60, 50), 1.0); stroke(c, wl, GREEN, 6, 1.0, glow=0.8)
        fill(c, circle(228, FL - 320, 8), GREEN, 1.0)
        treadmill(c, t)
        man(c, 620, t, y=BY, facing=1, walk=1.0)
        kid(c, (90, FL - 46 * KS2), KS2, t, f=1, gaze=0.4)
        check(c, CX, 1680, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # a sports machine... can hurt the youngest one in the house
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, 640, 1350, t=t); dark(c); floor(c, FL)
        treadmill(c, t, belt_c=RED)
        glow_blob(c, RX, BY + RR, 160, RED, 0.3 + 0.1 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ابنك حط إيده على السير", -1.0, px=94)
    elif i == 1: C("السير سحب إيده لتحت", 0.0, color=RED, px=98)
    elif i == 2: C("السير بيجري، وإيد ابنك ثابتة", 0.0, color=YEL, px=86)
    elif i == 3: C("الاحتكاك بيعمل حرارة كبيرة في ثواني", 0.0, color=ORANGE, px=78)
    elif i == 4: C("الجلد بيتحرق ويتقشر", 0.0, color=RED, px=98)
    elif i == 5: C("بيشد الإيد للفتحة اللي تحت", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("شيل مفتاح الأمان بعد ما تخلص", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("افصل الفيشة", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("العيال بره الأوضة", 0.3, color=GREEN, px=100)
    elif i == 9: C("جهاز رياضة… ممكن يأذي أصغر واحد", 0.0, color=RED, px=80)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.3), "drop", 0.08), (when(6, 0.4), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s117", cfg=cfg)
