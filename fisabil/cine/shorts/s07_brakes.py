# -*- coding: utf-8 -*-
"""Physics of Danger daily short J07 (9:16 short of film J07): the brakes failed going downhill.
Going downhill the car has a lot of motion energy; the brakes turn it into heat; held all the way down they can pass
500 C and lose their grip (brake fade). Don't switch the engine off (the steering can lock). Pump the pedal, shift down
one gear at a time, pull the handbrake slowly (all at once can lock the wheels), hazards and horn, head for an uphill
or sand; on long descents shift down before the slope and let the engine brake with you.
    python fisabil/cine/shorts/s07_brakes.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import neon as N
import neon_j07 as J
from neon_j07 import mountain, car_at, speed_lines, gauge, pedal, disc, wheel, gear, hbrake, ebar, ramp_scene

SCRIPT = os.path.join(HERE, "films", "shorts", "S07_brake_failure.md")
PRE = "FS-P007"; SECTION = {3, 6, 10}
DY = 700                                                   # mountain views shifted down into the 9:16 frame


def road(c, t, off=0.0):
    c.save(); c.translate(0, DY); mountain(c, t, off=off); c.restore()


def car(c, x, t, s=0.75, **kw):
    c.save(); c.translate(0, DY); car_at(c, x, J.RY, t, s=s, **kw); c.restore()


def ignition(c, x, y, k):
    """Key in the ignition turning off (no ON/OFF labels: only words from the script go on screen)."""
    stroke(c, circle(x, y, 120), DIM, 8, 1.0, glow=0.3)
    c.save(); c.rotate(lerp(-40, -140, smooth(k)) + 90, x, y)
    kp = skia.Path(); kp.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - 170, x + 22, y + 10), 10, 10)
    hd = skia.Path(); hd.addOval(skia.Rect.MakeLTRB(x - 70, y - 290, x + 70, y - 160))
    stroke(c, kp, WHITE, 8); stroke(c, hd, WHITE, 8); c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you're going down the mountain road
        cam(c, 1.0, CX, 1250, t=t); road(c, t, off=t * 500)
        car(c, CX, t, spin=t * 12)
        speed_lines(c, t, CX, J.RY + DY - 60)
    elif i == 1:                                 # you pressed the brake... and the car didn't stop
        k = smooth(seg(u, 0.05 * d, 0.4 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        pedal(c, 560, 1080, k, t)
        gauge(c, 540, 1560, 150, lerp(70, 90, seg(u, 0.3 * d, d)), label=False)
        xmark(c, 860, 900, 44, seg(u, 0.55 * d, 0.7 * d))
    elif i == 2:                                 # and the speed keeps rising
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1250, t=t, shake=0.4 * k); road(c, t, off=t * (500 + 900 * k))
        car(c, CX - 100, t, spin=t * 20, fear=1.0)
        speed_lines(c, t, CX - 100, J.RY + DY - 60, n=9)
        gauge(c, 820, 900, 120, lerp(90, 140, k), label=False)
    elif i == 3:                                 # going down, the car has a lot of motion energy; brakes turn it into heat
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        ebar(c, 540, 820, 1 - 0.6 * k, label="طاقة حركة", w=700)
        disc(c, 540, 1300, 230, 0.6 * k, t * 8)
        arrow(c, 540, 900, 540, 1010, ORANGE, 7, k, head=20)
    elif i == 4:                                 # held all the way down they pass 500 degrees and lose their grip
        k = smooth(seg(u, 0.0, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        disc(c, 540, 1200, 250, lerp(0.6, 1.0, k), t * 8 * (1 - 0.3 * k))
        text(c, "٥٠٠°", 540, 1610, 96, RED, seg(u, 0.3 * d, 0.45 * d))
    elif i == 5:                                 # first instinct: switch the car off; a mistake, the steering can lock
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        if u < 0.45 * d:
            ignition(c, 540, 1250, seg(u, 0.1 * d, 0.35 * d))
        else:
            k = seg(u, 0.5 * d, 0.7 * d)
            wheel(c, 540, 1150, 300, 6 * math.sin(t * 3) * (1 - k), lock=k)
            xmark(c, 860, 820, 44, seg(u, 0.75 * d, 0.9 * d))
    elif i == 6:                                 # one: pump the brake again and again, shift down one gear at a time
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        if u < 0.5 * d:
            pedal(c, 560, 1120, 0.5 + 0.5 * math.sin(u * 14), t)
        else:
            k = seg(u, 0.5 * d, 0.95 * d)
            g0, g1, kk = (4, 3, seg(k, 0, 0.5) * 2) if k < 0.5 else (3, 2, (k - 0.5) * 2)
            gear(c, 540, 1150, 1.6, g0, g1, kk)
    elif i == 7:                                 # two: pull the handbrake slowly, not at once, so the wheels don't lock
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        hbrake(c, 340, 1300, k)
        check(c, 760, 900, 40, seg(u, 0.85 * d, 0.97 * d))
    elif i == 8:                                 # three: hazards, horn, and look for an uphill or sand
        if u < 0.4 * d:
            cam(c, 1.1, CX, 1250, t=t); road(c, t, off=t * 900)
            car(c, CX, t, spin=t * 20, hazard=1.0)
            hx, hy = CX + 230, J.RY + DY - 170
            for j in range(3):
                ph = (t * 1.5 + j / 3) % 1.0; r = 40 + 120 * ph
                arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(hx - r, hy - r, hx + r, hy + r), -40, 80); stroke(c, arc, YEL, 5, 1 - ph, glow=1.0)
        else:
            cam(c, 0.6, 1250, 420, t=t)
            ramp_scene(c, t, seg(u, 0.4 * d, d))
    elif i == 9:                                 # on long descents shift down before the slope, let the engine help
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1250, t=t); road(c, t, off=t * 250)
        car(c, CX, t, spin=t * 6)
        gear(c, 440, 1690, 0.75, 3, 2, smooth(seg(u, 0.05 * d, 0.4 * d)))
        gauge(c, 860, 1700, 100, 45, label=False)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نازل الطريق الجبلي", 0.0, px=100)
    elif i == 1: C("دست فرامل… والعربية ما وقفتش", 0.0, color=RED, px=82)
    elif i == 2: C("والسرعة بتزيد", 0.0, color=RED, px=108)
    elif i == 3: C("الفرامل بتحول الطاقة لحرارة", 0.0, color=ORANGE, px=84)
    elif i == 4: C("أكتر من ٥٠٠ درجة… وتفقد قوتها", 0.0, color=RED, px=80)
    elif i == 5: C("ما تطفيش العربية… الدركسيون يتقفل", 0.0, color=RED, px=72)
    elif i == 6: step(c, u, 1); C("دوس كذا مرة… ونزل السرعات", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("فرامل اليد… بالراحة", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("انتظار وكلاكس… ودور على طلعة", 0.3, color=GREEN, px=80)
    elif i == 9: C("نزل سرعة قبل النزلة", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.5), "alarm", 0.04), (when(5, 0.55), "click", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s07", cfg=cfg)
