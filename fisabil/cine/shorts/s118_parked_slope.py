# -*- coding: utf-8 -*-
"""Physics of Danger daily short J118: parked on a slope with only the handbrake. Gravity pulls the car down the
slope all the time (the component m g sin(theta)); a handbrake that slips or is not pulled hard enough lets the car
roll, and once it moves it keeps accelerating, so nobody standing below it has time to get away. Handbrake AND in
gear (or Park), wheels turned toward the kerb, and never stand below a car parked on a slope (UK Highway Code rule
252; NHTSA).
    python fisabil/cine/shorts/s118_parked_slope.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S118_parked_slope.md")
PRE = "FS-P118"; SECTION = {3, 6, 10}
GA = 12.0                                                  # slope, rising to the right
CS = 0.9                                                  # car scale
PARK = 600                                                 # parked position (x of the car)


def gy(x):
    return 1380 - math.tan(math.radians(GA)) * (x - 540)


def hill(c, t, a=1.0):
    dark(c); sky(c, t, 0.5)
    p = skia.Path(); p.moveTo(-400, gy(-400)); p.lineTo(1500, gy(1500))
    q = skia.Path(); q.addPath(p); q.lineTo(1500, 2600); q.lineTo(-400, 2600); q.close()
    fill(c, q, (44, 44, 50), a); stroke(c, p, WHITE, 6, a, glow=0.4)
    for j in range(12):                                    # kerb blocks
        x = -300 + 160 * j; stroke(c, line((x, gy(x) + 30), (x + 120, gy(x + 120) + 30)), DIM, 8, 0.6 * a)


def car_at(c, x, t, a=1.0, occupant=False):
    vcar(c, x, gy(x), CS, t, rot=-GA, occupant=occupant, a=a)


def lever(c, x, y, ang, color=WHITE, a=1.0):
    """Handbrake lever pivoting at (x, y); ang 0 = down, 40 = pulled up."""
    r = math.radians(-ang)
    tip = (x + 260 * math.cos(r), y + 260 * math.sin(r))
    stroke(c, line((x, y), tip), color, 30, a, glow=0.6)
    fill(c, circle(x, y, 26), (60, 64, 78), a); stroke(c, circle(x, y, 26), color, 5, a)
    return tip


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you parked on a slope, and only pulled the handbrake
        cam(c, 1.0, CX, 1150, t=t); hill(c, t)
        car_at(c, PARK, t)
        mx = lerp(PARK - 330, 120, smooth(seg(u, 0.2 * d, d)))
        man(c, mx, t, s=1.0, y=gy(mx), facing=-1, walk=1.0)
        hb = (PARK - 40, gy(PARK) - 150); glow_blob(c, hb[0], hb[1], 60, YEL, 0.6 * seg(u, 0.0, 0.3 * d))
    elif i == 1:                                 # and the car rolled down on its own
        cam(c, 1.0, CX, 1150, t=t); hill(c, t)
        k = seg(u, 0.1 * d, d)
        x = PARK - 700 * k * k
        car_at(c, x, t)
        if k > 0.2: speed_lines(c, gy(x) - 200, gy(x) - 60, t, a=0.5, n=4, dirn=1)
    elif i == 2:                                 # gravity pulls the car down the slope all the time
        cam(c, 1.0, CX, 1150, t=t); hill(c, t)
        car_at(c, PARK, t, a=0.6)
        cm = (PARK, gy(PARK) - 120)
        k = seg(u, 0.1 * d, 0.4 * d); k2 = seg(u, 0.4 * d, 0.7 * d)
        arrow(c, cm[0], cm[1], cm[0], cm[1] + 300 * k, YEL, 14, k, head=40)
        r = math.radians(GA)
        arrow(c, cm[0], cm[1], cm[0] - 260 * k2 * math.cos(r), cm[1] + 260 * k2 * math.sin(r), RED, 20, k2, head=50)
        label(c, "الجاذبية", cm[0] + 130, cm[1] + 300, 60, YEL, k)
    elif i == 3:                                 # and the handbrake can slip, or not be pulled enough
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.2 * d, 0.8 * d))
        base = skia.Path(); base.addRoundRect(skia.Rect.MakeLTRB(260, 1180, 820, 1300), 20, 20); fill(c, base, (40, 44, 56), 1.0); stroke(c, base, WHITE, 5, 1.0)
        tip = lever(c, 320, 1180, lerp(40, 12, k), color=RED if k > 0.5 else GREEN)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(320 - 300, 1180 - 300, 320 + 300, 1180 + 300), -40, 28 * k); stroke(c, p, RED, 8, k, glow=1.0)
        label(c, "فرامل اليد", 540, 1420, 64, WHITE, 1.0)
    elif i == 4:                                 # once the car moves, its speed grows fast
        cam(c, 1.0, CX, 1150, t=t); hill(c, t)
        k = seg(u, 0.0, d)
        x = PARK - 120 - 500 * k * k
        car_at(c, x, t)
        speed_lines(c, gy(x) - 200, gy(x) - 60, t, a=k, n=5, dirn=1)
        bar(c, 300, 820, 480, 44, 0.1 + 0.85 * k * k, RED, 1.0)
    elif i == 5:                                 # and anyone standing below it won't make it
        cam(c, 1.0, CX, 1150, t=t); hill(c, t)
        k = seg(u, 0.1 * d, d)
        x = PARK + 100 - 380 * k * k
        car_at(c, x, t)
        man(c, 180, t, s=1.0, y=gy(180), facing=-1, fear=seg(u, 0.4 * d, 0.6 * d), gaze=0.6)
        glow_blob(c, 180, gy(180) - 130, 120, RED, 0.4 * seg(u, 0.5 * d, d))
    elif i == 6:                                 # one: handbrake, and the car in gear or in park
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        base = skia.Path(); base.addRoundRect(skia.Rect.MakeLTRB(160, 1300, 920, 1420), 20, 20); fill(c, base, (40, 44, 56), 1.0); stroke(c, base, WHITE, 5, 1.0)
        lever(c, 220, 1300, 40, color=GREEN)
        k = smooth(seg(u, 0.2 * d, 0.5 * d))
        gx = 720
        for j in range(3): stroke(c, line((gx - 100 + 100 * j, 1000), (gx - 100 + 100 * j, 1160)), DIM, 8, 1.0)
        stroke(c, line((gx - 100, 1080), (gx + 100, 1080)), DIM, 8, 1.0)
        kx, ky = lerp(gx, gx - 100, k), lerp(1080, 1000, k)
        stroke(c, line((gx, 1300), (kx, ky)), WHITE, 14, 1.0)
        fill(c, circle(kx, ky, 34), GREEN if k > 0.9 else WHITE, 1.0)
        check(c, CX, 1650, 55, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: turn the wheels toward the kerb
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(160, 700, 920, 1700)); fill(c, rd, (44, 44, 50), 1.0)
        stroke(c, line((780, 700), (780, 1700)), WHITE, 14, 1.0, glow=0.4)
        label(c, "الرصيف", 860, 1760, 56, WHITE, 1.0)
        k = smooth(seg(u, 0.2 * d, 0.6 * d))
        cb = skia.Path(); cb.addRoundRect(skia.Rect.MakeLTRB(470, 900, 730, 1500), 50, 50); fill(c, cb, (40, 46, 60), 1.0); stroke(c, cb, CYAN, 6, 1.0, glow=0.6)
        for (wx, wy, ang) in ((475, 1010, 25 * k), (725, 1010, 25 * k), (475, 1390, 0), (725, 1390, 0)):
            c.save(); c.translate(wx, wy); c.rotate(ang)
            w = skia.Path(); w.addRoundRect(skia.Rect.MakeLTRB(-22, -60, 22, 60), 10, 10); fill(c, w, GREEN if (ang and k > 0.9) else WHITE, 1.0)
            c.restore()
        arrow(c, 600, 1700, 600, 1560, DIM, 8, 1.0, head=26)
        check(c, 300, 1250, 55, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: never stand below a car parked on a slope
        cam(c, 1.0, CX, 1150, t=t); hill(c, t)
        car_at(c, PARK, t)
        man(c, 260, t, s=1.0, y=gy(260), facing=1)
        xmark(c, 260, gy(260) - 380, 70, seg(u, 0.3 * d, 0.5 * d), 1.0, w=14)
    elif i == 9:                                 # a car with no driver... is the most dangerous car
        z = lerp(1.0, 1.3, smooth(seg(u, 0.0, d)))
        cam(c, z, PARK, gy(PARK) - 120, t=t); hill(c, t)
        car_at(c, PARK - 20 * math.sin(t), t)
        glow_blob(c, PARK, gy(PARK) - 120, 300, RED, 0.2 + 0.1 * math.sin(t * 4))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ركنت على مطلع… فرامل اليد بس", -1.0, px=88)
    elif i == 1: C("والعربية نزلت لوحدها", 0.0, color=RED, px=98)
    elif i == 2: C("الجاذبية بتشد العربية لتحت", 0.0, color=YEL, px=88)
    elif i == 3: C("فرامل اليد ممكن ترخي", 0.0, color=RED, px=96)
    elif i == 4: C("أول ما تتحرك، بتزيد سرعتها بسرعة", 0.0, color=RED, px=80)
    elif i == 5: C("أي حد واقف تحتها، مش هيلحق", 0.0, color=RED, px=88)
    elif i == 6: step(c, u, 1); C("فرامل اليد، والعربية على غيار", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("لف العجل ناحية الرصيف", 0.3, color=GREEN, px=94)
    elif i == 8: step(c, u, 3); C("عمرك ما تقف تحت عربية راكنة", 0.3, color=GREEN, px=84)
    elif i == 9: C("عربية من غير سواق… أخطر عربية", 0.0, color=RED, px=84)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.2), "whoosh", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s118", cfg=cfg)
