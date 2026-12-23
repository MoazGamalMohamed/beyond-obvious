# -*- coding: utf-8 -*-
"""Physics of Danger daily short J02 (9:16 short of film J02): the rip current.
A rip current is a narrow river of water running from the beach out to sea (usually under ~25 m wide), up to about
2.5 m/s, faster than an Olympic swimmer; it pulls you away from shore, not under. Don't swim against it; stay calm and
float; swim parallel to the shore until the pull stops; if you can't, float, raise an arm and shout
(NOAA / US National Weather Service / US Lifesaving Association).
    python fisabil/cine/shorts/s02_rip.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon_j02 as R
from neon_j02 import top, swim_top, swimmer_side, floater, battery, wavy
from neon_j01 import water

SCRIPT = os.path.join(HERE, "films", "shorts", "S02_rip_current.md")
PRE = "FS-P002"; SECTION = {3, 6, 10}
TY = 600                                                   # top views: shoreline lands at 900 + TY = 1500
SY = 1100                                                  # side views: sea surface


def side(c, t, x_shore=None):
    """Side view: sky, sea surface at SY, sloping sand on the right."""
    dark(c)
    sand = skia.Path(); sand.moveTo(700, 1700); sand.lineTo(1300, 1000); sand.lineTo(1300, 2000); sand.lineTo(700, 2000); sand.close()
    if x_shore is not None:
        c.save(); c.translate(x_shore, 0); fill(c, sand, (52, 44, 30)); stroke(c, line((700, 1700), (1300, 1000)), R.SAND, 6, 0.9); c.restore()


def sea(c, t, a=1.0): water(c, SY, t, a=a, amp=9)


def topv(c, t, **kw):
    c.save(); c.translate(0, TY); top(c, t, **kw); c.restore()


def swimT(c, x, y, ang, t, **kw):
    kw.setdefault("s", 1.6); swim_top(c, x, y + TY, ang, t, **kw)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # calm sea, water up to your waist
        cam(c, 1.0, 540, 1020, t=t); side(c, t, x_shore=0)
        man(c, 470, t, y=SY + LEG * PS + 10, facing=1, gaze=0.3)
        sea(c, t)
        stroke(c, wavy(-100, 1200, SY - 4, t, 6, 0.01, 1.0), WHITE, 3, 0.25)
    elif i == 1:                                 # and suddenly... the beach moves away from you
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.0, 0.8, k), 540, lerp(1350, 1100, k), t=t)
        topv(c, t, rip=1.0, river=0.0)
        swimT(c, CX, lerp(780, 380, k), 180, t, stroke_=0.4)
    elif i == 2:                                 # first thing: you'll swim for the beach with all your strength
        k = seg(u, 0.0, d)
        cam(c, 1.0, 540, 1150, t=t, shake=0.3)
        topv(c, t, rip=1.0)
        swimT(c, CX, lerp(560, 460, k), 180, t, stroke_=1.6)
        arrow(c, CX, 1310, CX, 1420, WHITE, 6, 0.8, head=18)
        battery(c, 800, 1640, 1 - 0.85 * k)
    elif i == 3:                                 # the rip current: like a small river from the beach out to sea
        k = smooth(seg(u, 0.0, 0.6 * d))
        cam(c, 0.95, 540, 1150, t=t)
        topv(c, t, rip=1.0, river=k, feed=1.0)
    elif i == 4:                                 # up to 2.5 m/s, faster than the world swimming champion
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        for j, (v, lab, colr) in enumerate(((2.5, "٢٫٥ متر في الثانية", CYAN), (2.1, "بطل العالم", WHITE))):
            y = 900 + 360 * j; L = 760 * v / 2.5 * k
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(160, y, 160 + max(8, L), y + 110), 20, 20); fill(c, b, colr, 0.35); stroke(c, b, colr, 6, 1.0)
            text(c, lab, 540, y - 60, 60, colr, seg(u, 0.1 * d, 0.3 * d))
        swim_top(c, 160 + 760 * 2.1 / 2.5 * k + 50, 1260 + 55, 90, t, s=0.9)
    elif i == 5:                                 # it pulls you away, not under; narrower than 25 m
        k1 = seg(u, 0.0, 0.5 * d); k2 = smooth(seg(u, 0.5 * d, 0.85 * d))
        if u < 0.5 * d:
            cam(c, 1.05, 540, 1150, t=t); side(c, t)
            c.save(); c.translate(lerp(240, -40, k1), SY - R.SEA); swimmer_side(c, 600, t, look=1, fear=0.4); c.restore()
            sea(c, t)
            arrow(c, 560, 940, 260, 940, CYAN, 8, 1.0, head=22)
            arrow(c, 760, 1180, 760, 1420, RED, 7, 1.0, head=20); xmark(c, 760, 1300, 50, seg(u, 0.15 * d, 0.3 * d))
        else:
            cam(c, 1.0, 540, 1150, t=t)
            topv(c, t, rip=1.0, edge=k2)
            stroke(c, line((CX - R.RW, 1010), (CX + R.RW, 1010)), YEL, 6, k2, glow=1.0)
            text(c, "٢٥ متر", CX, 880, 64, YEL, k2)
    elif i == 6:                                 # one: don't swim against it
        cam(c, 1.0, 540, 1150, t=t)
        topv(c, t, rip=1.0)
        swimT(c, CX, 520, 180, t, stroke_=1.5)
        xmark(c, CX + 170, 1180, 50, seg(u, 0.3 * d, 0.5 * d))
    elif i == 7:                                 # two: calm down, keep floating on the surface
        cam(c, 1.2, 540, 1150, t=t); side(c, t)
        c.save(); c.translate(-60, SY - R.SEA); floater(c, 540, t, s=1.1); c.restore()
        sea(c, t, a=0.8)
        check(c, 540, 880, 44, seg(u, 0.5 * d, 0.7 * d))
    elif i == 8:                                 # three: swim sideways, beach beside you not in front, until the pull stops
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 0.95, 540, 1150, t=t)
        topv(c, t, rip=1.0, edge=0.6)
        x = lerp(CX, CX + 340, k); swimT(c, x, 560 - 60 * k, 90, t, stroke_=1.0)
        arrow(c, x + 60, 1100 - 60 * k + 50, x + 160, 1100 - 60 * k + 50, GREEN, 7, 1 - k, head=18)
        check(c, CX + 340, 940, 40, seg(u, 0.85 * d, 0.97 * d))
    elif i == 9:                                 # if you can't: float, raise your hand and shout
        cam(c, 1.2, 540, 1150, t=t); side(c, t)
        c.save(); c.translate(0, SY - R.SEA); swimmer_side(c, 540, t, look=1, arm_up=True, s=1.1, arm_out=72, arm_hi=96); c.restore()   # hand beside the head, not over the face
        sea(c, t)
        for j in range(3):
            ph = (t * 1.2 + j / 3) % 1.0
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(600 - 80 * ph - 40, 830 - 80 * ph, 600 + 80 * ph + 120, 830 + 80 * ph + 80), -60, 120)
            stroke(c, arc, YEL, 5, 1 - ph, glow=0.8)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("البحر هادي… والمية لحد وسطك", 0.0, px=84)
    elif i == 1: C("وفجأة… الشط بيبعد عنك", 0.0, color=RED, px=90)
    elif i == 2: C("هتعوم للشط بكل قوتك… وهتغرق", 0.0, color=RED, px=78)
    elif i == 3: C("التيار الساحب: نهر صغير لجوه البحر", 0.0, color=CYAN, px=72)
    elif i == 4: C("أسرع من بطل العالم في العوم", 0.0, color=CYAN, px=80)
    elif i == 5: C("بيشدك لبعيد… مش لتحت", 0.0, color=YEL, px=90)
    elif i == 6: step(c, u, 1); C("ما تعومش ضده", 0.3, color=GREEN, px=104)
    elif i == 7: step(c, u, 2); C("اهدا… وخليك عايم", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("عوم بالجنب… لحد ما الشد يقف", 0.3, color=GREEN, px=82)
    elif i == 9: C("مش قادر؟ ارفع إيدك ونادي", 0.0, color=CYAN, px=86)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.2), "whoosh", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s02", cfg=cfg)
