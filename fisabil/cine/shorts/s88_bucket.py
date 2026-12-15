# -*- coding: utf-8 -*-
"""Physics of Danger daily short J88: a toddler and a bucket of water. A toddler's head is heavy for its body, so the
centre of mass sits high; leaning into a bucket, the head pulls it down and the child can't lift it out; a few
centimetres of water cover the mouth and nose, and drowning is silent (CPSC bucket-drowning warnings).
Rules: empty every bucket or tub after use; store it upside down or locked away; close the bathroom door and never
leave a toddler alone near water.
    python fisabil/cine/shorts/s88_bucket.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid, KS, com_mark
from s13_cleaners import pour

SCRIPT = os.path.join(HERE, "films", "shorts", "S88_bucket.md")
PRE = "FS-P088"; SECTION = {3, 6, 10}
BX = 620                                                    # bucket centre
RIM = FL - 130; BW0, BW1 = 95, 75                           # rim height, half-widths at rim and base
WL = FL - 95                                                # water level
_R = np.random.default_rng(88).random((40, 4))


def tiles(c, a=1.0):
    dark(c); floor(c)
    for j in range(1, 6): stroke(c, line((0, FL - 170 * j), (1080, FL - 170 * j)), DIM, 2, 0.25 * a, glow=0)
    for j in range(1, 8): stroke(c, line((140 * j, FL - 900), (140 * j, FL)), DIM, 2, 0.25 * a, glow=0)


def bucket_shape(x=BX, inv=False):
    p = skia.Path()
    if not inv:
        p.moveTo(x - BW0, RIM); p.lineTo(x + BW0, RIM); p.lineTo(x + BW1, FL); p.lineTo(x - BW1, FL); p.close()
    else:
        p.moveTo(x - BW1, RIM); p.lineTo(x + BW1, RIM); p.lineTo(x + BW0, FL); p.lineTo(x - BW0, FL); p.close()
    return p


def bucket_back(c, x=BX, water=1.0, a=1.0):
    fill(c, bucket_shape(x), (26, 30, 44), a)
    if water > 0.01:
        wl = lerp(FL - 10, WL, water)
        w = skia.Path(); w.moveTo(x - lerp(BW1, BW0, (FL - wl) / (FL - RIM)), wl); w.lineTo(x + lerp(BW1, BW0, (FL - wl) / (FL - RIM)), wl)
        w.lineTo(x + BW1, FL); w.lineTo(x - BW1, FL); w.close(); fill(c, w, CYAN, 0.35 * a)


def bucket_front(c, x=BX, water=1.0, a=1.0, see=0.25):
    """Front wall: drawn over whatever is inside, semi-transparent so the water line shows through."""
    p = bucket_shape(x)
    fill(c, p, (40, 46, 70), see * a); stroke(c, p, (120, 160, 255), 6, a, glow=0.4)
    if water > 0.01:
        wl = lerp(FL - 10, WL, water); hw = lerp(BW1, BW0, (FL - wl) / (FL - RIM))
        stroke(c, line((x - hw, wl), (x + hw, wl)), CYAN, 5, a, glow=0.8)
    hd = skia.Path(); hd.addArc(skia.Rect.MakeLTRB(x - BW0, RIM - 90, x + BW0, RIM + 90), 180, 180); stroke(c, hd, DIM, 4, a, glow=0)


def toddler(c, t, hp, lean=0.0, hands=(None, None), feet=(None, None), a=1.0, **kw):
    return kid(c, hp, KS, t, a, f=1, lean=lean, hands=hands, feet=feet, **kw)


def tipped(c, t, k, a=1.0):
    """Child going over the rim: k 0 leaning on the rim .. 1 head down in the water, legs up."""
    hp = (lerp(BX - 120, BX - 60, k), lerp(FL - 44 * KS, RIM - 30, k))
    lean = lerp(45, 125, ein(k))
    ft = ((hp[0] - lerp(20, 90, k), lerp(FL, RIM - 130, k)), (hp[0] - lerp(0, 70, k), lerp(FL, RIM - 150, k)))
    hn = ((BX - 30, lerp(RIM, WL + 20, k)), (BX + 10, lerp(RIM, WL + 20, k)))
    return toddler(c, t, hp, lean=lean, hands=hn, feet=ft, a=a, fear=0.6 * k)


def bubbles(c, t, k, x=BX, a=1.0):
    for j in range(6):
        q = _R[j]; ph = (t * (0.8 + q[0]) + q[1]) % 1.0
        stroke(c, circle(x - 30 + 60 * q[2], lerp(WL + 20, WL - 30, ph), 5 + 5 * q[3]), WHITE, 3, k * a * (1 - ph), glow=0.4)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a bucket of water in the bathroom, and a child still crawling
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.5, 1.7, k), 480, FL - 150, t=t); tiles(c)
        bucket_back(c); bucket_front(c)
        x = lerp(160, 330, k); ph = t * 5
        hp = (x, FL - 70)
        toddler(c, t, hp, lean=70, hands=((x + 70 + 12 * math.sin(ph), FL), (x + 80 - 12 * math.sin(ph), FL)),
                feet=((x - 60, FL), (x - 50, FL)), gaze=0.6)
    elif i == 1:                                 # he looked into the bucket and leaned forward
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.7, 520, FL - 160, t=t); tiles(c)
        bucket_back(c)
        hp = (BX - 200, FL - 44 * KS)
        toddler(c, t, hp, lean=lerp(10, 45, k), hands=((BX - BW0 + 10, RIM), (BX - BW0 + 20, RIM)), gaze=0.8)
        bucket_front(c)
    elif i == 2:                                 # and fell head first into the water
        k = smooth(seg(u, 0.05 * d, 0.45 * d))
        cam(c, 1.7, 540, FL - 170, t=t); tiles(c)
        bucket_back(c)
        tipped(c, t, k)
        bucket_front(c, see=0.9)
        bubbles(c, t, seg(u, 0.4 * d, 0.6 * d))
        glow_blob(c, 540, 960, 900, RED, 0.12 * seg(u, 0.4 * d, 0.6 * d))
    elif i == 3:                                 # a child's head is heavy for its body, so its centre of mass is high
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, FL - 300, t=t); tiles(c)
        man(c, 300, t, facing=0, gaze=0.0)
        com_mark(c, hip(300), YEL, k)
        g = kid(c, (760, FL - 44 * KS * 1.6), KS * 1.6, t, f=0)
        com_mark(c, g["com"], RED, k)
        arrow(c, g["head"][0], g["head"][1], g["head"][0], g["head"][1] + 200, RED, 8, seg(u, 0.5 * d, 0.8 * d), head=24)
    elif i == 4:                                 # leaning into the bucket, the head pulls him down and he can't lift it
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.7, 540, FL - 170, t=t); tiles(c)
        bucket_back(c)
        g = tipped(c, t, 0.15 + 0.5 * k)
        bucket_front(c, see=0.6)
        com_mark(c, g["com"], RED, 1.0)
        fill(c, circle(BX - BW0, RIM, 10), YEL, 1.0)
        arrow(c, g["head"][0] + 40, g["head"][1] - 80, g["head"][0] + 40, g["head"][1] + 20, RED, 7, seg(u, 0.3 * d, 0.6 * d), head=20)
    elif i == 5:                                 # just a little water is enough to cover his mouth and nose
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        fx, fy = 540, 1100
        p = skia.Path(); p.moveTo(fx - 220, fy - 260); p.quadTo(fx + 40, fy - 330, fx + 120, fy - 120)
        p.lineTo(fx + 170, fy - 40); p.lineTo(fx + 120, fy - 20); p.quadTo(fx + 150, fy + 40, fx + 110, fy + 80)
        p.quadTo(fx + 140, fy + 120, fx + 90, fy + 160); p.quadTo(fx - 100, fy + 300, fx - 220, fy + 160)
        fill(c, p, (240, 225, 210), 0.95); stroke(c, p, WHITE, 6, 1.0)
        fill(c, circle(fx + 40, fy - 120, 16), (24, 26, 32), 1.0)
        wl = lerp(fy + 300, fy - 60, k)
        w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(80, wl, 1000, fy + 420)); fill(c, w, CYAN, 0.35); stroke(c, line((80, wl), (1000, wl)), CYAN, 6, 1.0, glow=0.8)
        for (bx, by) in ((fx + 150, fy - 30), (fx + 120, fy + 90)):
            fill(c, circle(bx + 40, by, 10), WHITE, seg(u, 0.6 * d, 0.8 * d))
        stroke(c, line((900, wl), (900, fy + 420)), YEL, 5, k, glow=0.5)
        stroke(c, line((880, wl), (920, wl)), YEL, 5, k, glow=0.5); stroke(c, line((880, fy + 420), (920, fy + 420)), YEL, 5, k, glow=0.5)
    elif i == 6:                                 # one: empty any bucket or tub when you finish
        k = smooth(seg(u, 0.2 * d, 0.6 * d))
        cam(c, 1.2, 560, FL - 300, t=t); tiles(c)
        dr = skia.Path(); dr.addOval(skia.Rect.MakeLTRB(320, FL - 8, 420, FL + 8)); stroke(c, dr, DIM, 4, 1.0, glow=0)
        bx, by = 560, FL
        c.save(); c.translate(bx - BX + BW0, by - FL); c.translate(BX - BW0, RIM); c.rotate(-80 * k); c.translate(-(BX - BW0), -RIM)
        bucket_back(c, water=1 - k); bucket_front(c, water=1 - k)
        c.restore()
        lipx = bx + BW0 - BW0 * 2 + 10
        pour(c, lipx - 40, RIM - 40 - 60 * k, FL, t, CYAN, smooth(seg(u, 0.35 * d, 0.5 * d)) * (1 - seg(u, 0.8 * d, 0.95 * d)))
        man(c, 820, t, facing=-1, lean=20 * k, gaze=0.7, hands=((680, lerp(RIM, RIM - 200, k)), (700, lerp(FL - 60, RIM - 150, k))))
        check(c, 560, FL - 620, 40, seg(u, 0.75 * d, 0.92 * d))
    elif i == 7:                                 # two: turn it upside down, or put it away somewhere closed
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.2, 540, FL - 300, t=t); tiles(c)
        p = bucket_shape(420, inv=True); fill(c, p, (26, 30, 44), 1.0); stroke(c, p, (120, 160, 255), 6, 1.0, glow=0.4)
        cb = skia.Path(); cb.addRoundRect(skia.Rect.MakeLTRB(600, FL - 380, 880, FL), 12, 12); fill(c, cb, (28, 30, 40)); stroke(c, cb, WHITE, 6)
        dw = lerp(280, 0, k)
        door = skia.Path(); door.addRect(skia.Rect.MakeLTRB(600, FL - 380, 600 + dw * 0.0 + 280 - dw, FL)); fill(c, door, (40, 42, 54), 1.0); stroke(c, door, YEL, 5, 1.0, glow=0.3)
        check(c, 420, FL - 360, 40, seg(u, 0.3 * d, 0.5 * d)); check(c, 740, FL - 460, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: shut the bathroom door, the child never alone near any water
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, 540, FL - 400, t=t); tiles(c)
        fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(560, FL - 640, 820, FL)); stroke(c, fr, WHITE, 6)
        w = (260) * lerp(0.2, 1.0, k)
        dp = skia.Path(); dp.addRect(skia.Rect.MakeLTRB(560, FL - 640, 560 + w, FL)); fill(c, dp, (40, 42, 54), 1.0); stroke(c, dp, YEL, 5, 1.0, glow=0.3)
        fill(c, circle(560 + w - 30, FL - 320, 12), YEL, 1.0)
        kid(c, (300, FL - 44 * KS), KS, t, f=1, gaze=0.4)
        man(c, 180, t, facing=1, gaze=0.4, hands=(None, (280, FL - 260)))
        check(c, 690, FL - 760, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # and drowning happens in silence, with no screaming
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.5, 560, FL - 220, t=t); tiles(c)
        bucket_back(c); bucket_front(c, see=0.9)
        sx, sy = 720, FL - 380
        sp = skia.Path(); sp.moveTo(sx - 40, sy - 24); sp.lineTo(sx - 10, sy - 24); sp.lineTo(sx + 30, sy - 60); sp.lineTo(sx + 30, sy + 60); sp.lineTo(sx - 10, sy + 24); sp.lineTo(sx - 40, sy + 24); sp.close()
        fill(c, sp, (40, 42, 54), 1.0); stroke(c, sp, WHITE, 5, 1.0)
        for j in range(3):
            ar = skia.Path(); ar.addArc(skia.Rect.MakeLTRB(sx + 10 - 30 * j, sy - 40 - 30 * j, sx + 70 + 30 * j, sy + 40 + 30 * j), -40, 80)
            stroke(c, ar, WHITE, 4, 0.8 * (1 - k), glow=0.3)
        xmark(c, sx + 100, sy, 40, seg(u, 0.5 * d, 0.7 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("جردل مية… وطفل لسه بيحبي", -1.0, color=YEL, px=86)
    elif i == 1: C("بص جوه الجردل… ومال لقدام", 0.0, px=88)
    elif i == 2: C("ووقع على راسه جوه المية", 0.0, color=RED, px=88)
    elif i == 3: C("راسه تقيلة… ومركز ثقله عالي", 0.0, color=YEL, px=84)
    elif i == 4: C("الراس بتسحبه لتحت… ومش بيقدر يرفعها", 0.0, color=RED, px=66)
    elif i == 5: C("شوية مية بس… تغطي بقه ومناخيره", 0.0, color=CYAN, px=74)
    elif i == 6: step(c, u, 1); C("فضّي أي جردل أو طشت", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("اقلبه على وشه… أو شيله", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("اقفل باب الحمام… وما يبقاش لوحده", 0.3, color=GREEN, px=70)
    elif i == 9: C("الغرق بيحصل في صمت", 0.0, color=RED, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.4), "drop", 0.07), (when(6, 0.4), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s88", cfg=cfg)
