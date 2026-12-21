# -*- coding: utf-8 -*-
"""Physics of Danger daily short J105: a water bottle left on a car seat in the sun. A clear bottle full of water
acts as a cylindrical lens and gathers the sunlight into one small hot spot; the spot heats the seat fabric until it
scorches and can catch fire. Glasses and any rounded glass do the same. Don't leave clear bottles in the sun inside
the car, keep them shaded or in a bag, cover the seats when parked in the sun (fire-service warnings on solar
ignition by water bottles).
    python fisabil/cine/shorts/s105_bottle_lens.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S105_bottle_lens.md")
PRE = "FS-P105"; SECTION = {3, 6, 10}
ST = 1300                                                  # seat top
BC = (540, 1180)                                           # bottle centre (lying, seen end-on in the lens shots)


def seat(c, a=1.0, burn=0.0, cover=0.0, x=540):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 420, ST, x + 420, ST + 200), 30, 30); fill(c, p, (70, 60, 90), a); stroke(c, p, ORANGE, 6, a, glow=0.4)
    for j in range(1, 6): stroke(c, line((x - 420 + 140 * j, ST + 10), (x - 420 + 140 * j, ST + 190)), (90, 80, 110), 3, a, glow=0)
    if cover > 0:
        cv = skia.Path(); cv.addRoundRect(skia.Rect.MakeLTRB(x - 430, ST - 10, x + 430, ST + 60), 20, 20); fill(c, cv, (200, 200, 210), cover * a); stroke(c, cv, GREEN, 5, cover * a, glow=0.6)
    if burn > 0:
        fill(c, circle(x, ST + 4, 18 + 30 * burn), (30, 20, 10), burn * a)
        glow_blob(c, x, ST, 60 + 60 * burn, ORANGE, 0.6 * burn)
        smoke(c, x, ST - 10, 0.0, burn, n=6, rise=300, spread=40, sz=0.7)


def bottle_side(c, x, y, a=1.0, L=380, R=70):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - L / 2, y - 2 * R, x + L / 2 - 60, y), R * 0.6, R * 0.6)
    fill(c, p, (80, 160, 220), 0.35 * a); stroke(c, p, CYAN, 5, a, glow=0.7)
    n = skia.Path(); n.addRoundRect(skia.Rect.MakeLTRB(x + L / 2 - 70, y - R - 30, x + L / 2, y - R + 30), 10, 10); fill(c, n, (40, 90, 200), a)
    stroke(c, line((x - L / 2 + 30, y - 2 * R + 20), (x + L / 2 - 100, y - 2 * R + 20)), WHITE, 4, 0.6 * a, glow=0.3)


def rays(c, t, foc, a=1.0, n=9, top=500, x0=380, x1=700, r=100, color=YEL, to=None):
    """Parallel sun rays coming down, bent by the round bottle into the focal spot."""
    for j in range(n):
        x = lerp(x0, x1, j / (n - 1))
        yb = BC[1] - r * math.sqrt(max(0.0, 1 - ((x - BC[0]) / r) ** 2)) if abs(x - BC[0]) < r else BC[1]
        stroke(c, line((x, top), (x, yb)), color, 4, a * 0.8, glow=0.8)
        if abs(x - BC[0]) < r:
            stroke(c, line((x, BC[1] + 20), foc if to is None else to), color, 4, a * 0.8, glow=0.8)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you left a water bottle on the car seat in the sun
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5)
        win = skia.Path(); win.moveTo(140, 700); win.lineTo(940, 700); win.lineTo(1000, 1150); win.lineTo(80, 1150); win.close(); stroke(c, win, WHITE, 6, 0.6, glow=0.3)
        sun(c, 200, 800, 60, 1.0, t); seat(c)
        bottle_side(c, 540, ST)
        for j in range(5): stroke(c, line((260 + 20 * j, 860), (470 + 30 * j, ST - 150)), YEL, 3, 0.35, glow=0.5)
    elif i == 1:                                 # and when you came back, you found the seat burned
        k = seg(u, 0.1 * d, 0.7 * d)
        cam(c, lerp(1.0, 1.4, smooth(k)), 540, 1250, t=t); dark(c); sky(c, t, 0.5); seat(c, burn=k)
        bottle_side(c, 400, ST)
    elif i == 2:                                 # the bottle full of water works like a lens
        cam(c, 1.0, CX, 1150, t=t); dark(c); sun(c, 180, 760, 55, 1.0, t)
        k = seg(u, 0.2 * d, 0.6 * d)
        fill(c, circle(BC[0], BC[1], 110), (80, 160, 220), 0.4); stroke(c, circle(BC[0], BC[1], 110), CYAN, 6, 1.0, glow=0.8)
        rays(c, t, (BC[0], ST + 20), k, top=680, x0=420, x1=660, r=110)
        stroke(c, line((-200, ST + 20), (1300, ST + 20)), ORANGE, 6, 1.0, glow=0.4)
    elif i == 3:                                 # it gathers all the sunlight into one small point
        cam(c, 1.0, CX, 1150, t=t); dark(c); sun(c, 180, 760, 55, 1.0, t)
        fill(c, circle(BC[0], BC[1], 110), (80, 160, 220), 0.4); stroke(c, circle(BC[0], BC[1], 110), CYAN, 6, 1.0, glow=0.8)
        rays(c, t, (BC[0], ST + 20), 1.0, top=680, x0=440, x1=640, r=110)
        stroke(c, line((-200, ST + 20), (1300, ST + 20)), ORANGE, 6, 1.0, glow=0.4)
        k = seg(u, 0.3 * d, 0.7 * d)
        glow_blob(c, BC[0], ST + 20, 80 * k + 20, WHITE, 0.8 * k); fill(c, circle(BC[0], ST + 20, 10), WHITE, k)
        label(c, "نقطة واحدة", BC[0] + 260, ST + 120, 62, YEL, seg(u, 0.5 * d, 0.7 * d))
    elif i == 4:                                 # that point heats up until the fabric scorches and lights
        cam(c, 1.6, BC[0], ST - 40, t=t); dark(c)
        fill(c, circle(BC[0], BC[1], 110), (80, 160, 220), 0.4); stroke(c, circle(BC[0], BC[1], 110), CYAN, 6, 1.0, glow=0.8)
        rays(c, t, (BC[0], ST + 6), 1.0, top=1010, x0=440, x1=640, r=110)
        k = seg(u, 0.1 * d, 0.9 * d)
        seat(c, burn=k)
        if k > 0.7: flame(c, BC[0], ST + 6, 120 * seg(k, 0.7, 1.0), t, 1.0)
    elif i == 5:                                 # and the same with glasses and any rounded glass
        cam(c, 1.0, CX, 1150, t=t); dark(c); sun(c, 180, 760, 55, 1.0, t)
        for x in (300, 780): stroke(c, circle(x, 1100, 120), CYAN, 8, 1.0, glow=0.8)
        stroke(c, line((420, 1080), (660, 1080)), CYAN, 8, 1.0, glow=0.8)
        for x in (300, 780):
            for j in range(5):
                xx = x - 80 + 40 * j
                stroke(c, line((xx, 700), (xx, 1000)), YEL, 3, 0.7, glow=0.7)
                stroke(c, line((xx, 1100), (x, 1400)), YEL, 3, 0.7, glow=0.7)
            glow_blob(c, x, 1400, 70, WHITE, 0.6 * seg(u, 0.2 * d, 0.5 * d))
        stroke(c, line((-200, 1400), (1300, 1400)), ORANGE, 6, 1.0, glow=0.4)
    elif i == 6:                                 # one: don't leave a clear bottle in the sun inside the car
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); sun(c, 200, 800, 60, 1.0, t); seat(c)
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        bottle_side(c, lerp(540, 1300, k), lerp(ST, 900, k), a=1 - seg(k, 0.8, 1.0))
        check(c, 300, 900, 45, seg(u, 0.65 * d, 0.85 * d))
    elif i == 7:                                 # two: put it in the shade, or in the bag
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); seat(c)
        k = smooth(seg(u, 0.1 * d, 0.55 * d))
        bottle_side(c, 540, lerp(ST - 500, ST - 60, k), L=300, R=55)
        bg = skia.Path(); bg.addRoundRect(skia.Rect.MakeLTRB(330, ST - 320, 750, ST), 40, 40); fill(c, bg, (60, 50, 40), 1.0); stroke(c, bg, ORANGE, 6, 1.0, glow=0.5)
        stroke(c, line((380, ST - 320), (700, ST - 320)), ORANGE, 8, 1.0, glow=0.5)
        check(c, 860, 900, 45, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: and cover the seats if the car is parked in the sun
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); sun(c, 200, 800, 60, 1.0, t)
        seat(c, cover=smooth(seg(u, 0.1 * d, 0.5 * d)))
        check(c, 300, 900, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # one point of light... can set a car on fire
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        fill(c, circle(CX, 900, 14), WHITE, 1 - k); glow_blob(c, CX, 900, 80, WHITE, 0.6 * (1 - k))
        vcar(c, CX, FL, 1.0, t, occupant=False, a=k)
        for x in (CX - 120, CX + 60): flame(c, x, FL - 220, 260 * k, t + x, k)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("إزازة مية على كرسي العربية", -1.0, px=86)
    elif i == 1: C("لقيت الكرسي محروق", 0.0, color=RED, px=100)
    elif i == 2: C("بتشتغل زي العدسة", 0.0, color=YEL, px=104)
    elif i == 3: C("بتلم ضوء الشمس في نقطة واحدة", 0.0, color=YEL, px=80)
    elif i == 4: C("القماش يشيط ويولع", 0.0, color=RED, px=100)
    elif i == 5: C("ونفس الحاجة مع النضارة", 0.0, color=YEL, px=92)
    elif i == 6: step(c, u, 1); C("ما تسيبش إزازة شفافة في الشمس", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 2); C("حطها في الضل… أو في الشنطة", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("وغطي الكراسي", 0.3, color=GREEN, px=104)
    elif i == 9: C("نقطة نور واحدة… ممكن تولع عربية", 0.0, color=RED, px=76)


def cfg():
    return cfg_default("tense", sfx=[(when(4, 0.7), "whoosh", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s105", cfg=cfg)
