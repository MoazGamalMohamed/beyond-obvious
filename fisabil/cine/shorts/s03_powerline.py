# -*- coding: utf-8 -*-
"""Physics of Danger daily short J03 (9:16 short of film J03): a power line fell on your car.
Inside, the current runs over the car's metal skin and your whole body sits at one voltage, so you are safe; the
danger is touching car and ground together (your body becomes the path). The ground around is live too: the voltage
falls with distance, so two feet apart sit at different voltages (step potential). Stay in, call for help, keep people
10 m away; only if the car burns: jump clear with feet together, touching no metal, then shuffle away with feet together
(ESFI / utility / fire-service downed-line guidance).
    python fisabil/cine/shorts/s03_powerline.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon as N
import neon_j03 as J
from neon_j03 import road, pole, rings, legs_view, hand_on_car, flame, tape, volt_curve
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S03_power_line.md")
PRE = "FS-P003"; SECTION = {3, 6, 10}
G_, CARX = J.G, J.CARX
J.POLE = (60, G_)                                          # pole further left so the car fits the vertical frame


def scene(c, t, fall=1.0, live=1.0, charge=0.0, safe=0.0, fear=0.0, occupant=True, look=0.0, ground=0.0):
    dark(c); road(c, t)
    if ground > 0: rings(c, CARX + 420, t, k=ground)
    N.car(c, CARX, t, charge=charge, safe=safe, fear=fear, occupant=occupant, look=look)
    pole(c, t, fall=fall, live=live)


def wide(c, t, z=0.95, **kw): cam(c, z, 590, G_ - 260, t=t, **kw)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the pole fell and the wire came down on your car
        k = seg(u, 0.0, 0.55 * d)
        wide(c, t, shake=0.8 * seg(u, 0.5 * d, 0.6 * d) * (1 - seg(u, 0.6 * d, 0.9 * d)))
        c.clipRect(skia.Rect.MakeLTRB(-2000, 590, 4000, 4000))
        scene(c, t, fall=1.0 if k >= 1 else k, live=0.0, fear=seg(u, 0.55 * d, 0.7 * d))
    elif i == 1:                                 # no sparks, no sound
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.0, 1.25, k), CARX - 150, G_ - 330, t=t)
        scene(c, t, live=0.0, fear=0.3, look=-0.6)
        xmark(c, CARX - 330, G_ - 600, 40, seg(u, 0.2 * d, 0.35 * d))
    elif i == 2:                                 # you open the door and put your foot on the ground... the last step
        k = smooth(seg(u, 0.0, 0.5 * d))
        wide(c, t, z=1.1)
        scene(c, t, live=k, charge=k, occupant=False)
        hand_on_car(c, t, live=seg(u, 0.5 * d, 0.6 * d))
        glow_blob(c, CARX - 470, G_ - 150, 220, RED, 0.4 * seg(u, 0.5 * d, 0.6 * d))
    elif i == 3:                                 # inside, the current runs over the metal outside; you're safe
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.2, CARX, G_ - 250, t=t)
        scene(c, t, charge=1.0, safe=k, fear=0.2)
        check(c, CARX, G_ - 520, 44, seg(u, 0.6 * d, 0.8 * d))
    elif i == 4:                                 # touching car and ground together: your body becomes the wire
        cam(c, 1.15, CARX - 300, G_ - 250, t=t)
        scene(c, t, charge=1.0, occupant=False)
        hand_on_car(c, t, live=seg(u, 0.2 * d, 0.4 * d))
    elif i == 5:                                 # the ground is live: one foot here, one there, the difference crosses you
        if u < 0.45 * d:
            k = smooth(seg(u, 0.0, 0.4 * d))
            cam(c, 0.8, CARX + 100, G_ - 150, t=t)
            scene(c, t, charge=1.0, ground=k, occupant=False)
            volt_curve(c, CARX + 420, G_ + 260, t, k=k, h=260, w=700)
        else:
            k = seg(u, 0.5 * d, 0.65 * d)
            cam(c, 1.0, CX, 1250, t=t); dark(c)
            rings(c, CX - 600, t, k=1.0, gy=1500, scale=1.6)
            stroke(c, line((-200, 1500), (1300, 1500)), DIM, 4, 0.8)
            legs_view(c, CX, t, 420, live=k, s=1.6, cy=1500)
            text(c, "جهد الخطوة", CX, 1680, 70, YEL, seg(u, 0.65 * d, 0.8 * d))
    elif i == 6:                                 # one: stay inside and call emergency
        k = smooth(seg(u, 0.2 * d, 0.5 * d))
        cam(c, 1.3, CARX, G_ - 260, t=t)
        scene(c, t, charge=1.0, safe=0.6, fear=0.2)
        phone(c, CARX + 60, G_ - 560, 0.45 * k + 0.01, t, ringing=k)
    elif i == 7:                                 # two: wave people back 10 m at least, nobody touches the car
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 0.78, CARX - 330, G_ - 200, t=t)
        scene(c, t, charge=1.0, safe=0.5)
        J.man(c, lerp(CARX - 430, CARX - 830, k), t, facing=-1, walk=0.8 * (k < 0.98))
        tape(c, CARX - 880, CARX - 380, G_ + 110, "١٠ متر", a=seg(u, 0.5 * d, 0.7 * d))
    elif i == 8:                                 # three: if the car catches fire, feet together and jump, no metal
        k = seg(u, 0.25 * d, 0.7 * d)
        cam(c, 1.1, CARX - 250, G_ - 250, t=t)
        scene(c, t, charge=1.0, occupant=False)
        flame(c, CARX + 230, G_ - 230, 1.0, t)
        x = lerp(CARX - 260, CARX - 520, k); yy = G_ - 260 * math.sin(math.pi * k) * 0.6
        J.man(c, x, t, y=yy, facing=-1, hands=((x - 30, yy - 250), (x + 10, yy - 260)),
              feet=((x - 8, yy), (x + 10, yy)))
        if k > 0.98: check(c, x, G_ - 420, 38, seg(u, 0.75 * d, 0.9 * d))
    elif i == 9:                                 # then shuffle, feet together, tiny steps until 10 m away
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1250, t=t); dark(c)
        rings(c, CX + 650, t, k=1.0, gy=1500, scale=1.6)
        stroke(c, line((-200, 1500), (1300, 1500)), DIM, 4, 0.8)
        x = lerp(CX + 150, CX - 250, k) + 8 * math.sin(t * 9)
        legs_view(c, x, t, 70, s=1.6, cy=1500)
        arrow(c, x - 150, 1600, x - 330, 1600, GREEN, 7, 1.0, head=20)
        check(c, x, 900, 40, seg(u, 0.6 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("سلك الكهربا نزل على عربيتك", 0.0, px=88)
    elif i == 1: C("مفيش شرار… مفيش صوت", 0.0, px=96)
    elif i == 2: C("رجلك على الأرض… آخر خطوة", 0.0, color=RED, px=88)
    elif i == 3: C("جوه العربية… انت في أمان", 0.0, color=GREEN, px=90)
    elif i == 4: C("العربية والأرض مع بعض: جسمك هو السلك", 0.0, color=RED, px=68)
    elif i == 5: C("رجل هنا ورجل هناك… جهد الخطوة", 0.0, color=YEL, px=80)
    elif i == 6: step(c, u, 1); C("خليك جوه… واتصل بالطوارئ", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("الناس تبعد عشرة متر", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("ولعت؟ ضم رجليك ونط", 0.3, color=GREEN, px=94)
    elif i == 9: C("زحلق رجليك… خطوات صغيرة", 0.0, color=CYAN, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.55), "boom", 0.06), (when(2, 0.5), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s03", cfg=cfg)
