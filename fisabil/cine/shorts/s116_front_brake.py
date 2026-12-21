# -*- coding: utf-8 -*-
"""Physics of Danger daily short J116: front brake only, downhill. Braking stops the front wheel, but the rider's
body keeps its momentum. Because the centre of mass sits high above and only a little behind the front contact
point, the braking force makes the bike and rider rotate about the front wheel: the rear wheel lifts and the rider
is thrown over the handlebars, head first (pitch-over; the effect is stronger downhill). Use both brakes together,
progressively, shift the body back while braking and slow down before the descent, not in the middle of it
(US CPSC bicycle safety; RoSPA cycling advice).
    python fisabil/cine/shorts/s116_front_brake.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S116_front_brake.md")
PRE = "FS-P116"; SECTION = {3, 6, 10}
GA = 14.0                                                  # slope angle (degrees), downhill to the right
R = 70; WB = 260                                           # wheel radius, wheelbase
RS = 1.6                                                   # rider scale
COMC = (-120, -R - 200)                                    # rider+bike centre of mass (local frame)


def gy(x, slope=GA):
    return 1350 + math.tan(math.radians(slope)) * (x - 540)


def hill(c, t, slope=GA, a=1.0, flat_to=None):
    dark(c); sky(c, t, 0.5)
    p = skia.Path()
    if flat_to is None:
        p.moveTo(-300, gy(-300, slope)); p.lineTo(1400, gy(1400, slope))
    else:
        y0 = gy(flat_to, slope); p.moveTo(-300, y0); p.lineTo(flat_to, y0); p.lineTo(1400, y0 + math.tan(math.radians(slope)) * (1400 - flat_to))
    q = skia.Path(); q.addPath(p); q.lineTo(1400, 2600); q.lineTo(-300, 2600); q.close()
    fill(c, q, (40, 44, 40), a); stroke(c, p, WHITE, 6, a, glow=0.4)


def wheel(c, x, y, t, spin=1.0, a=1.0, color=WHITE):
    stroke(c, circle(x, y, R), color, 7, a, glow=0.5)
    for j in range(3):
        an = t * 10 * spin + j * math.pi / 3
        stroke(c, line((x - R * math.cos(an), y - R * math.sin(an)), (x + R * math.cos(an), y + R * math.sin(an))), color, 2, 0.6 * a)
    fill(c, circle(x, y, 8), color, a)


def rig_bike(c, t, x, slope=GA, pitch=0.0, spin=1.0, front=WHITE, rear=WHITE, rider=True, back=0.0, fear=0.0,
             brake_f=None, brake_r=None, a=1.0):
    """Bike + rider in the frame of the front contact point (x on the slope). pitch lifts the rear wheel."""
    c.save(); c.translate(x, gy(x, slope)); c.rotate(slope + pitch)
    bb = (-140, -R + 10); seat = (-170, -R - 120); head = (-25, -R - 135); bar = (-15, -R - 160)
    wheel(c, -WB, -R, t, spin, a, rear); wheel(c, 0, -R, t, spin * (0 if front == RED else 1), a, front)
    fr = skia.Path(); fr.moveTo(-WB, -R); fr.lineTo(*bb); fr.lineTo(*seat); fr.lineTo(-WB, -R)
    fr.moveTo(*bb); fr.lineTo(*head); fr.lineTo(0, -R); fr.moveTo(*seat); fr.lineTo(*head); fr.moveTo(*head); fr.lineTo(*bar)
    stroke(c, fr, ORANGE, 8, a, glow=0.5)
    stroke(c, line((seat[0] - 30, seat[1] - 6), (seat[0] + 30, seat[1] - 6)), WHITE, 12, a)
    if brake_f: glow_blob(c, 0, -R, 60, brake_f, 0.6 * a); stroke(c, circle(0, -R, 26), brake_f, 6, a, glow=1.0)
    if brake_r: glow_blob(c, -WB, -R, 60, brake_r, 0.6 * a); stroke(c, circle(-WB, -R, 26), brake_r, 6, a, glow=1.0)
    if rider:
        hp = (seat[0] - 70 * back, seat[1] - 14 + 20 * back)
        pd = 30 * math.sin(t * 6 * spin)
        figure(c, hp, RS, t, a, facing=1, lean=lerp(32, 10, back), fear=fear,
               feet=((bb[0] + pd, bb[1] + 10), (bb[0] - pd, bb[1] - 10)), hands=(bar, (bar[0] - 6, bar[1] + 4)))
    c.restore()


def to_world(x, slope, pitch, lx, ly):
    an = math.radians(slope + pitch)
    return (x + lx * math.cos(an) - ly * math.sin(an), gy(x, slope) + lx * math.sin(an) + ly * math.cos(an))


def flyer(c, t, p, ang, fear=1.0, red=0.0, a=1.0):
    c.save(); c.translate(*p); c.rotate(ang)
    figure(c, (0, 0), RS, t, a, facing=1, lean=30, fear=fear, red=red, hands=((140, -120), (150, -100)), feet=((-60, 90), (-40, 110)))
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # riding the bike down a slope, you pressed only the front brake
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        x = lerp(380, 640, seg(u, 0.0, d))
        br = seg(u, 0.5 * d, 0.6 * d)
        rig_bike(c, t, x, spin=1 - 0.5 * br, brake_f=RED if br > 0 else None)
        speed_lines(c, gy(x) - 300, gy(x) - 120, t, a=0.4, n=5)
    elif i == 1:                                 # and you flew over the handlebars
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        k = smooth(seg(u, 0.0, 0.45 * d)); f = smooth(seg(u, 0.3 * d, 0.9 * d))
        x = 600
        rig_bike(c, t, x, pitch=lerp(0, 55, k) - 40 * f, spin=0, front=RED, rider=f <= 0)
        if f > 0:
            p0 = to_world(x, GA, 55, -170, -R - 134)
            p1 = (x + 110, gy(x + 367) - 240)
            p = (lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f) - 200 * math.sin(math.pi * f))
            flyer(c, t, p, lerp(40, 110, f))
    elif i == 2:                                 # the front wheel stopped, but your body is still moving
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        x = 540
        rig_bike(c, t, x, spin=0, front=RED, brake_f=RED)
        k = seg(u, 0.15 * d, 0.5 * d)
        cm = to_world(x, GA, 0, *COMC)
        arrow(c, cm[0], cm[1], cm[0] + 300 * k * math.cos(math.radians(GA)), cm[1] + 300 * k * math.sin(math.radians(GA)), YEL, 18, k, head=46)
    elif i == 3:                                 # your body is high above the bike, so it turns around the front wheel
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        x = 540
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        rig_bike(c, t, x, pitch=20 * k, spin=0, front=RED)
        pv = (x, gy(x)); stroke(c, circle(pv[0], pv[1], 22), YEL, 6, 1.0, glow=1.0)
        cm = to_world(x, GA, 20 * k, *COMC)
        fill(c, circle(cm[0], cm[1], 18), YEL, 1.0); stroke(c, circle(cm[0], cm[1], 32), YEL, 5, 1.0, glow=1.0)
        stroke(c, line(pv, cm), YEL, 4, 0.7, glow=0.6, dash=(14, 10))
        rr = math.dist(pv, cm); a0 = math.degrees(math.atan2(cm[1] - pv[1], cm[0] - pv[0]))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(pv[0] - rr, pv[1] - rr, pv[0] + rr, pv[1] + rr), a0, 50 * seg(u, 0.3 * d, 0.7 * d))
        stroke(c, arc, RED, 10, 1.0, glow=1.0)
    elif i == 4:                                 # the rear wheel lifts, and you're thrown forward
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        x = 560
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        rig_bike(c, t, x, pitch=lerp(10, 60, k), spin=0, front=RED, rear=YEL, fear=k)
        rw = to_world(x, GA, lerp(10, 60, k), -WB, -R)
        arrow(c, rw[0] - 40, rw[1] + 140, rw[0] - 40, rw[1] + 20, YEL, 12, seg(u, 0.1 * d, 0.3 * d), head=34)
    elif i == 5:                                 # and the first thing that hits is your head
        cam(c, 1.3, 760, 1300, t=t, shake=8 * seg(u, 0.35 * d, 0.45 * d)); hill(c, t)
        k = smooth(seg(u, 0.0, 0.4 * d))
        rig_bike(c, t, 560, pitch=60 - 50 * k, spin=0, front=RED, rider=False, a=0.7)
        hx = 640
        p = (lerp(560, hx, k), lerp(gy(560) - 420, gy(hx + 257) - 235, k))
        flyer(c, t, p, lerp(60, 110, k), red=seg(u, 0.4 * d, 0.6 * d))
        if k >= 1: glow_blob(c, hx + 257, gy(hx + 257) - 60, 150, RED, 0.7)
    elif i == 6:                                 # one: press both brakes together, gently
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        k = seg(u, 0.3 * d, 0.5 * d)
        rig_bike(c, t, lerp(400, 600, seg(u, 0.0, d)), spin=1 - 0.6 * k, brake_f=GREEN if k > 0 else None, brake_r=GREEN if k > 0 else None)
        check(c, 300, 1700, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: while braking, move your body back
        cam(c, 1.3, 600, 1180, t=t); hill(c, t)
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        x = 560
        rig_bike(c, t, x, spin=0.3, back=k, brake_f=GREEN, brake_r=GREEN)
        cm = to_world(x, GA, 0, COMC[0] - 80 * k, COMC[1] + 30 * k)
        fill(c, circle(cm[0], cm[1], 16), GREEN, 1.0); stroke(c, circle(cm[0], cm[1], 30), GREEN, 5, 1.0, glow=1.0)
        arrow(c, cm[0] + 60, cm[1] - 60, cm[0] - 60, cm[1] - 80, GREEN, 10, seg(u, 0.1 * d, 0.3 * d), head=30)
        check(c, 300, 1700, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: slow down before the descent, not halfway down
        cam(c, 1.3, 600, 1180, t=t); hill(c, t, flat_to=620)
        k = seg(u, 0.0, d)
        x = lerp(200, 560, k)
        c.save(); c.translate(0, gy(620) - gy(x)); rig_bike(c, t, x, slope=0, spin=lerp(1.0, 0.3, k), brake_f=GREEN, brake_r=GREEN); c.restore()
        bar(c, 400, 1600, 260, 40, lerp(0.9, 0.3, k), GREEN, 1.0)
        check(c, 860, 1750, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # one brake... can throw you off
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, 540, 1200, t=t); hill(c, t)
        rig_bike(c, t, 600, pitch=30 + 4 * math.sin(t * 3), spin=0, front=RED, brake_f=RED, fear=1.0)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("دوست الفرامل اللي قدام بس", -1.0, px=90)
    elif i == 1: C("وطرت من فوق الدريكسيون", 0.0, color=RED, px=94)
    elif i == 2: C("العجلة وقفت، بس جسمك لسه ماشي", 0.0, color=YEL, px=82)
    elif i == 3: C("بيلف حوالين العجلة اللي قدام", 0.0, color=YEL, px=86)
    elif i == 4: C("اللي ورا بتترفع… وانت بتترمي", 0.0, color=RED, px=84)
    elif i == 5: C("أول حاجة بتخبط، راسك", 0.0, color=RED, px=96)
    elif i == 6: step(c, u, 1); C("الفرامل الاتنين مع بعض، بالراحة", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("وانت بتفرمل، ارجع بجسمك لورا", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("هدي قبل النزلة، مش في نصها", 0.3, color=GREEN, px=86)
    elif i == 9: C("فرامل واحدة… ممكن توقعك", 0.0, color=RED, px=92)


def cfg():
    return cfg_default("drive", sfx=[(when(1, 0.4), "whoosh", 0.08), (when(5, 0.4), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s116", cfg=cfg)
