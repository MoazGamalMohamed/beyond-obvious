# -*- coding: utf-8 -*-
"""Physics of Danger daily short J58: a child steps out between parked cars. The parked cars hide a child (shorter than
the cars) from the driver until the last moment; at 50 km/h a car needs about 25 m to stop. Rules: cross where drivers
can see you, if you must, stop at the edge of the parked car and look both ways, hold the child's hand, make sure the
driver has seen you before you move.
    python fisabil/cine/shorts/s58_parked.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from neon_j07 import car_top
from s14_jumpstart import car_side

SCRIPT = os.path.join(HERE, "films", "shorts", "S58_parked_cars.md")
PRE = "FS-P058"; SECTION = {3, 6, 10}
CURB = 820                                                  # curb line (top view): road left of it, pavement right
LANE = 520                                                  # moving lane centre
PARK = [(CURB - 80, 900), (CURB - 80, 1300), (CURB - 80, 1700)]   # parked cars (centres), nose up
GAP_Y = 1500                                                 # gap between the 2nd and 3rd parked cars
KS = 1.1


def street(c, t, a=1.0, parked=True, zebra=False):
    dark(c)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-400, -400, W + 400, H + 400)); fill(c, g, (28, 28, 32), a)
    pv = skia.Path(); pv.addRect(skia.Rect.MakeLTRB(CURB, -400, W + 400, H + 400)); fill(c, pv, (46, 44, 48), a)
    stroke(c, line((CURB, -400), (CURB, H + 400)), WHITE, 8, a, glow=0.3)
    stroke(c, line((180, -400), (180, H + 400)), WHITE, 6, 0.6 * a, glow=0.2)
    for k in range(-2, 14): stroke(c, line((360, k * 180), (360, k * 180 + 90)), DIM, 6, 0.5 * a, glow=0)
    if zebra:
        for k in range(7): stroke(c, line((200 + 90 * k, 1440), (200 + 90 * k, 1600)), WHITE, 40, 0.7 * a, glow=0.2)
    if parked:
        for (x, y) in PARK: car_top(c, x, y, -90, a=a, color=DIM, s=0.8)


def kid_top(c, x, y, a=1.0, color=YEL, r=34):
    """A child seen from above: shoulders and head."""
    glow_blob(c, x, y, r * 2.4, color, 0.4 * a)
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(x - r * 0.8, y - r * 1.5, x + r * 0.8, y + r * 1.5)); fill(c, sh, color, 0.45 * a); stroke(c, sh, color, 4, a, glow=0.6)
    c.drawCircle(x, y, r * 0.75, skia.Paint(AntiAlias=True, Color=col(color, a)))


def sight(c, ox, oy, tx_, ty, blocked, a=1.0):
    col_ = RED if blocked else GREEN
    stroke(c, line((ox, oy), (tx_, ty)), col_, 5, a, glow=0.9, dash=(20, 14))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your son crossed between two parked cars
        k = smooth(seg(u, 0.1 * d, 0.95 * d))
        cam(c, 1.0, CX, 1100, t=t); street(c, t)
        kid_top(c, lerp(1000, 700, k), GAP_Y)
    elif i == 1:                                 # and the oncoming car didn't see him
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1100, t=t); street(c, t)
        ky = GAP_Y; kx = lerp(700, 640, k)
        cy = lerp(760, 900, k); car_top(c, LANE, cy, 90, s=0.9)
        kid_top(c, kx, ky)
        sight(c, LANE + 30, cy + 100, kx, ky, True)
    elif i == 2:                                 # until he was right in front of it
        k = seg(u, 0.0, 0.8 * d)
        cam(c, 1.0, CX, 1100, t=t, shake=0.6 * seg(u, 0.75 * d, 0.85 * d)); street(c, t)
        kx = lerp(640, 560, k); cy = lerp(900, GAP_Y - 260, eout(k))
        for sx in (-50, 50): stroke(c, line((LANE + sx, cy - 400 * k), (LANE + sx, cy - 120)), DIM, 10, seg(u, 0.3 * d, 0.6 * d), glow=0)
        car_top(c, LANE, cy, 90, s=0.9)
        kid_top(c, kx, GAP_Y)
        glow_blob(c, kx, GAP_Y - 100, 220, RED, 0.6 * seg(u, 0.7 * d, 0.8 * d))
    elif i == 3:                                 # parked cars hide a child, because he's shorter than them
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        car_side(c, 460, FL, 0.95, t, lights=0.3)
        man(c, 900, t, s=1.0, facing=-1, gaze=0.0)
        ry = FL - 300 * 1.16 * 0.95
        stroke(c, line((120, ry), (980, ry)), YEL, 6, k, glow=0.9, dash=(22, 14))
    elif i == 4:                                 # the driver only sees him as he steps out from behind it
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 1.0, CX, 1100, t=t); street(c, t)
        cy = 760; car_top(c, LANE, cy, 90, s=0.9)
        kx = lerp(760, 600, k); blocked = kx > CURB - 80 - 120
        sight(c, LANE + 30, cy + 100, kx, GAP_Y, blocked)
        kid_top(c, kx, GAP_Y)
    elif i == 5:                                 # at fifty, a car needs about twenty-five metres to stop
        k = seg(u, 0.0, 0.9 * d)
        cam(c, 0.62, 900, 1300, t=t); dark(c)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-3000, FL, 4000, FL + 3000)); fill(c, g, (28, 28, 32))
        stroke(c, line((-3000, FL), (4000, FL)), DIM, 6, 1.0, glow=0.3)
        x = lerp(-200, 900, eout(k)); car_side(c, x, FL, 0.8, t)
        a_ = seg(u, 0.2 * d, 0.4 * d)
        stroke(c, line((-200 + 320, FL + 140), (900 + 320, FL + 140)), RED, 8, a_, glow=0.9)
        for xx in (120, 1220): stroke(c, line((xx, FL + 100), (xx, FL + 180)), RED, 8, a_, glow=0.9)
        text(c, ar_num(25) + " متر", 670, FL + 290, 120, RED, a_, maxw=700)
        ring(c, 1500, 640, 180, 0.5, ar_num(50), CYAN, px=110)
    elif i == 6:                                 # one: cross where it's open and drivers can see you
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 1.0, CX, 1100, t=t); street(c, t, parked=False, zebra=True)
        for (x, y) in PARK[:2]: car_top(c, x, y - 60, -90, color=DIM, s=0.8)
        kid_top(c, lerp(980, 260, k), 1520, color=GREEN)
        car_top(c, LANE, 780, 90, s=0.9)
        sight(c, LANE + 30, 880, lerp(980, 260, k), 1520, False)
        check(c, 960, 1800, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: if you must, stop at the edge of the parked car and look both ways
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1100, t=t); street(c, t)
        kx = lerp(980, CURB - 80 - 150, smooth(min(1.0, k * 2.2)))
        kid_top(c, kx, GAP_Y)
        look = math.sin(max(0.0, k - 0.45) * 2 * math.pi * 1.5) if k > 0.45 else 0.0
        an = math.radians(-90 + 90 * look if look else -90)
        for s_ in (-1, 1):
            stroke(c, line((kx, GAP_Y), (kx - 260, GAP_Y + s_ * 260)), CYAN, 5, seg(u, 0.45 * d, 0.6 * d) * (0.4 + 0.6 * (look * s_ > 0)), glow=0.8, dash=(16, 12))
    elif i == 8:                                 # three: hold your son's hand as you cross
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        x = lerp(820, 380, k)
        hp = hip(x); hk = hip(x + 130, s=KS)
        hand = point(hp, PS, -1, 0, -40, -110)
        man(c, x, t, facing=-1, walk=1.0, hands=(hand, None))
        man(c, x + 130, t, s=KS, facing=-1, walk=1.3, hands=(hand, None))
        glow_blob(c, *hand, 50, GREEN, 0.6)
        check(c, 540, 820, 45, seg(u, 0.75 * d, 0.92 * d))
    elif i == 9:                                 # and make sure the driver has seen you before you move
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.0, CX, 1100, t=t); street(c, t, parked=False, zebra=True)
        car_top(c, LANE, 1080, 90, s=0.9)
        kid_top(c, 960, 1520, color=YEL)
        sight(c, LANE + 30, 1180, 960, 1520, False, a=seg(u, 0.2 * d, 0.4 * d))
        check(c, 960, 1760, 45, seg(u, 0.6 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i in (0, 1, 2, 4, 6, 7, 9):               # keep the caption band clean over the street
        for j in range(12): c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 300 + 22 * j), skia.Paint(Color=col(BG, 0.16)))
    if i == 0: C("ابنك عدّى من بين عربيتين راكنين", -1.0, px=84)
    elif i == 1: C("والعربية الجاية ما شافتهوش", 0.0, color=RED, px=90)
    elif i == 2: C("لحد ما بقى قدامها على طول", 0.0, color=RED, px=90)
    elif i == 3: C("العربيات الراكنة بتداري الطفل", 0.0, color=YEL, px=86)
    elif i == 4: C("السواق بيشوفه وهو طالع من وراها", 0.0, color=YEL, px=82)
    elif i == 5: C("على ٥٠… محتاجة حوالي ٢٥ متر تقف", 0.0, color=RED, px=80)
    elif i == 6: step(c, u, 1); C("عدّي من مكان مكشوف", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("اقف على الطرف… وبص يمين وشمال", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("امسك إيد ابنك", 0.3, color=GREEN, px=108)
    elif i == 9: C("اتأكد إن السواق شافك", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.75), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s58", cfg=cfg)
