# -*- coding: utf-8 -*-
"""Physics of Danger daily short J106: opening the car door into a cyclist (dooring). The rider and bike move fast
and carry their momentum; a door that swings out appears in front of them as a steel wall with no time to steer or
brake, so they hit it or are thrown into the traffic lane. Check the mirror before opening, open with the far hand
(the "Dutch reach", which turns your body so you see behind), open slowly (road-safety guidance on dooring).
    python fisabil/cine/shorts/s106_dooring.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S106_dooring.md")
PRE = "FS-P106"; SECTION = {3, 6, 10}
CL, CR, CT_, CB = 620, 840, 880, 1500                      # parked car (top view), front up
HG = (CL, 1080); DL = 210                                  # driver-door hinge, door length
LX = 470                                                   # cycle line


def road(c, t, a=1.0):
    dark(c)
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-200, 740, 1300, 2300)); fill(c, p, (26, 26, 32), a)
    stroke(c, line((CR + 40, 740), (CR + 40, 2300)), WHITE, 8, a, glow=0.3)
    for j in range(10): stroke(c, line((120, 760 + 160 * j), (120, 840 + 160 * j)), YEL, 6, 0.6 * a, glow=0.3)
    stroke(c, line((370, 740), (370, 2300)), WHITE, 4, 0.4 * a, glow=0)


def car_top(c, door=0.0, a=1.0, red=0.0, mirror_glow=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(CL, CT_, CR, CB), 50, 50); fill(c, p, (40, 44, 60), a); stroke(c, p, WHITE, 6, a, glow=0.4)
    w = skia.Path(); w.addRoundRect(skia.Rect.MakeLTRB(CL + 30, CT_ + 90, CR - 30, CT_ + 190), 20, 20); fill(c, w, (70, 100, 140), a)
    w2 = skia.Path(); w2.addRoundRect(skia.Rect.MakeLTRB(CL + 30, CB - 160, CR - 30, CB - 90), 20, 20); fill(c, w2, (70, 100, 140), a)
    m = skia.Path(); m.addRoundRect(skia.Rect.MakeLTRB(CL - 40, CT_ + 200, CL, CT_ + 230), 8, 8); fill(c, m, CYAN if mirror_glow > 0 else WHITE, a)
    if mirror_glow > 0: glow_blob(c, CL - 20, CT_ + 215, 60, CYAN, 0.6 * mirror_glow)
    an = math.radians(65 * door)
    e = (HG[0] - DL * math.sin(an), HG[1] + DL * math.cos(an))
    stroke(c, line(HG, e), RED if red > 0 else ORANGE, 16, a, glow=0.6 + red)
    if red > 0: glow_blob(c, e[0], e[1], 120, RED, 0.5 * red)
    return e


def driver(c, t, look=0.0, reach=0.0, a=1.0):
    hc = (CL + 70, 1170)
    fill(c, circle(hc[0], hc[1], 44), WHITE, a)
    for s_ in (-1, 1): fill(c, circle(hc[0] + 40 * s_, hc[1] + 30, 22), WHITE, a)
    if look > 0:
        cone = skia.Path(); cone.moveTo(hc[0] - 20, hc[1] + 30); cone.lineTo(LX - 120, 1950); cone.lineTo(LX + 120, 1950); cone.close()
        fill(c, cone, GREEN, 0.15 * look * a); stroke(c, cone, GREEN, 3, 0.6 * look * a, glow=0.5)
    if reach > 0:
        sh = (hc[0] + 40, hc[1] + 30); hd = mix(sh, (CL + 20, 1200), reach)
        stroke(c, line(sh, hd), YEL, 20, a, glow=0.5); fill(c, circle(hd[0], hd[1], 18), YEL, a)


def bike(c, x, y, t, a=1.0, ang=0.0, fear=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1.35, 1.35)
    stroke(c, line((0, -90), (0, 90)), WHITE, 10, a, glow=0.4)
    stroke(c, line((-40, -60), (40, -60)), WHITE, 8, a, glow=0.3)
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(-48, -10, 48, 40)); fill(c, sh, CYAN, a)
    fill(c, circle(0, 0, 30), WHITE if fear <= 0 else (255, 200, 200), a); stroke(c, circle(0, 0, 32), CYAN, 4, a, glow=0.6)
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you parked, and threw the car door open in one go
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        car_top(c, door=eout(seg(u, 0.55 * d, 0.7 * d))); driver(c, t)
        bike(c, LX, lerp(2200, 1900, seg(u, 0.0, d)), t)
    elif i == 1:                                 # and a bike coming from behind you hit the door
        k = seg(u, 0.0, 0.6 * d)
        cam(c, 1.0, CX, 1200, t=t, shake=8 * seg(u, 0.58 * d, 0.64 * d)); road(c, t)
        e = car_top(c, door=1.0); driver(c, t)
        y = lerp(1900, e[1] + 100, k)
        bike(c, LX, y, t, fear=seg(k, 0.6, 1.0), ang=20 * seg(u, 0.6 * d, 0.8 * d))
        if k >= 1.0: glow_blob(c, e[0], e[1], 150, RED, 0.6)
    elif i == 2:                                 # the rider is going fast, and his whole body moves with him
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        car_top(c, 0.0)
        y = lerp(2050, 1650, seg(u, 0.0, d)); bike(c, LX, y, t)
        for j in range(5): stroke(c, line((LX - 60 + 30 * j, y + 140), (LX - 60 + 30 * j, y + 300)), WHITE, 3, 0.4, glow=0.3)
        arrow(c, LX + 110, y + 40, LX + 110, y - 200, ORANGE, 12, seg(u, 0.2 * d, 0.4 * d), head=34)
    elif i == 3:                                 # and the door appeared in front of him suddenly, like an iron wall
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        e = car_top(c, door=eout(seg(u, 0.1 * d, 0.25 * d)), red=seg(u, 0.3 * d, 0.5 * d)); driver(c, t)
        bike(c, LX, 1620, t, fear=seg(u, 0.25 * d, 0.5 * d))
    elif i == 4:                                 # no time to turn or brake
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        e = car_top(c, door=1.0, red=0.5); driver(c, t)
        y = lerp(1620, e[1] + 120, seg(u, 0.0, d)); bike(c, LX, y, t, fear=1.0)
        ring(c, 220, 1650, 80, 1 - seg(u, 0.0, d), "", RED, 1.0)
    elif i == 5:                                 # so he hits the door, or he's thrown into the middle of the road
        k = eout(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        e = car_top(c, door=1.0); driver(c, t)
        bike(c, lerp(LX, 160, k), lerp(e[1] + 100, e[1] - 100, k), t, ang=lerp(0, -70, k), fear=1.0)
        car2y = lerp(2250, 1650, seg(u, 0.3 * d, d))
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(-40, car2y - 300, 180, car2y), 40, 40); fill(c, p, (40, 44, 60), 1.0); stroke(c, p, YEL, 5, 1.0, glow=0.5)
        glow_blob(c, 70, car2y - 320, 140, YEL, 0.45)
    elif i == 6:                                 # one: look in the mirror before opening
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        car_top(c, 0.0, mirror_glow=seg(u, 0.1 * d, 0.3 * d)); driver(c, t)
        bike(c, LX, 1900, t)
        stroke(c, line((CL - 30, CT_ + 230), (LX, 1840)), GREEN, 5, seg(u, 0.2 * d, 0.4 * d), glow=0.8, dash=(18, 12))
        check(c, 220, 1000, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: open with the far hand, so your body turns and you see behind
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        car_top(c, 0.0); driver(c, t, look=seg(u, 0.35 * d, 0.6 * d), reach=smooth(seg(u, 0.05 * d, 0.4 * d)))
        bike(c, LX, 1900, t)
        check(c, 220, 1000, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: open slowly, little by little
        cam(c, 1.0, CX, 1200, t=t); road(c, t)
        st = min(3, int(seg(u, 0.1 * d, 0.9 * d) * 4)); dk = 0.12 * st
        car_top(c, door=dk); driver(c, t)
        bike(c, LX, lerp(2100, 1750, seg(u, 0.0, d)), t)
        check(c, 220, 1000, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # one door... can close a life
        cam(c, lerp(1.0, 1.3, smooth(seg(u, 0.0, d))), CL - 60, 1300, t=t); road(c, t)
        e = car_top(c, door=1.0, red=0.6 + 0.3 * math.sin(t * 4)); driver(c, t)
        bike(c, LX, e[1] + 130, t, fear=1.0, ang=15)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("فتحت باب العربية مرة واحدة", -1.0, px=86)
    elif i == 1: C("وعجلة جاية من وراك خبطت فيه", 0.0, color=RED, px=82)
    elif i == 2: C("راكب العجلة ماشي بسرعة", 0.0, color=YEL, px=90)
    elif i == 3: C("زي حيطة حديد", 0.0, color=RED, px=110)
    elif i == 4: C("ما فيش وقت يلف أو يفرمل", 0.0, color=RED, px=88)
    elif i == 5: C("أو بيترمي في نص الطريق", 0.0, color=RED, px=90)
    elif i == 6: step(c, u, 1); C("بص في المراية قبل ما تفتح", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("افتح بالإيد البعيدة", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("افتح بالراحة… حبة حبة", 0.3, color=GREEN, px=90)
    elif i == 9: C("باب واحد… ممكن يقفل حياة", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("drive", sfx=[(when(1, 0.6), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s106", cfg=cfg)
