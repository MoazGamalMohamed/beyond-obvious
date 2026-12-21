# -*- coding: utf-8 -*-
"""Physics of Danger daily short J95: back in the car while refuelling. Sliding on the seat charges your body with
static electricity; when you touch the fuel nozzle the charge jumps as a small spark, and the petrol vapour round
the filler ignites from the smallest spark. Stay outside while refuelling; if you got back in, touch bare metal on
the car before the nozzle; if it ignites, leave the nozzle in, move away and tell the attendant
(Petroleum Equipment Institute refuelling-fire studies; NFPA).
    python fisabil/cine/shorts/s95_fuel_static.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S95_fuel_static.md")
PRE = "FS-P095"; SECTION = {3, 6, 10}
CXc, CSc = 700, 0.95                                       # car centre, car scale
FX, FY = CXc - 285 * 1.16 * CSc, FL - 150 * 1.16 * CSc     # fuel filler on the rear quarter
PMX = 110; MX = 250                                        # pump, person at the filler


def station(c, t, a=1.0, occupant=False):
    dark(c); sky(c, t, 0.5); floor(c, FL)
    for x in range(40, 1100, 160): glow_blob(c, x, 760, 110, WHITE, 0.08)
    vcar(c, CXc, FL, CSc, t, occupant=occupant)
    out = pump(c, PMX, FL)
    return out


def nozzle_in(c, out, a=1.0):
    hose(c, out, (FX - 60, FY + 10), a); nozzle(c, FX - 30, FY, a, ang=-15)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # refuelling, and you went back to sit in the car to wait
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); out = station(c, t, occupant=k > 0.95); nozzle_in(c, out)
        if k < 0.95: man(c, lerp(MX, 640, k), t, walk=1.0 if k > 0.02 else 0.0, facing=1, a=1.0 - seg(k, 0.85, 0.95))
        label(c, "بنزين", PMX, FL - 470, 54, GREEN, 1.0)
    elif i == 1:                                 # you got out and held the nozzle... and fire came out
        k = smooth(seg(u, 0.0, 0.45 * d)); f = seg(u, 0.5 * d, 0.75 * d)
        cam(c, 1.15, 420, 1200, t=t, shake=6 * f); out = station(c, t); nozzle_in(c, out)
        x = lerp(560, MX + 20, k)
        man(c, x, t, walk=1.0 if k < 0.98 else 0.0, facing=-1 if k < 0.98 else 1, fear=f,
            hands=(None, (FX - 50, FY - 10) if k > 0.98 else None))
        if 0.45 * d < u < 0.55 * d: spark(c, (FX - 60, FY - 30), (FX - 40, FY - 6), t, 1.0)
        if f > 0: flame(c, FX - 10, FY + 10, 330 * eout(f), t, 1.0)
    elif i == 2:                                 # sliding on the seat charges your body with static electricity
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.05 * d, d)
        seat = skia.Path(); seat.moveTo(300, FL - 220); seat.lineTo(780, FL - 220); seat.lineTo(780, FL - 160); seat.lineTo(300, FL - 160); seat.close()
        fill(c, seat, (50, 40, 60), 1.0); stroke(c, seat, ORANGE, 5, 1.0, glow=0.5)
        stroke(c, line((780, FL - 220), (820, FL - 640)), ORANGE, 14, 1.0, glow=0.5)
        x = lerp(380, 640, smooth(k))
        hp = (x, FL - 260)
        figure(c, hp, PS, t, 1.0, facing=-1, feet=((x - 120, FL), (x - 150, FL)), knee=(1, 1), lean=-6)
        n = int(3 + 14 * k)
        pts = [point(hp, PS, -1, -6, 40 * math.sin(j * 2.1), -20 - 15 * j) for j in range(n)]
        plus_signs(c, pts, 0.9)
        for j in range(4):
            q = (t * 2 + j / 4) % 1.0
            glow_blob(c, x + 60 - 80 * q, FL - 225, 30, YEL, 0.5 * (1 - q))
        label(c, "كهربا ساكنة", CX, 760, 80, YEL, seg(u, 0.3 * d, 0.5 * d))
    elif i == 3:                                 # when you touch the nozzle, the charge jumps out as a small spark
        cam(c, 2.0, FX + 10, FY - 40, t=t); out = station(c, t); nozzle_in(c, out)
        k = smooth(seg(u, 0.0, 0.5 * d))
        hx = lerp(FX - 260, FX - 75, k); hy = FY - 40
        stroke(c, line((hx - 300, hy + 40), (hx, hy)), WHITE, 26, 1.0, glow=0.2)
        fill(c, circle(hx, hy, 18), WHITE, 1.0)
        plus_signs(c, [(hx - 60, hy - 30), (hx - 140, hy - 10), (hx - 220, hy + 10)], 1 - seg(u, 0.5 * d, 0.6 * d), sz=10)
        if 0.48 * d < u < 0.7 * d: spark(c, (hx + 10, hy), (FX - 52, FY - 12), t, 1.0)
        label(c, "شرارة", FX - 60, FY - 160, 44, CYAN, seg(u, 0.5 * d, 0.6 * d))
    elif i == 4:                                 # petrol vapour round the filler lights from the smallest spark
        cam(c, 1.6, FX + 40, FY - 80, t=t); out = station(c, t); nozzle_in(c, out)
        va = 0.5 + 0.1 * math.sin(t * 2)
        for j in range(8):
            q = RND[60 + j]
            glow_blob(c, FX - 40 + 120 * (q[0] - 0.5), FY - 20 - 140 * q[1], 60 + 40 * q[2], GREEN, 0.22 * va)
        label(c, "بخار البنزين", FX + 30, FY - 290, 46, GREEN, seg(u, 0.05 * d, 0.25 * d))
        f = seg(u, 0.55 * d, 0.8 * d)
        if 0.5 * d < u < 0.58 * d: spark(c, (FX - 120, FY - 50), (FX - 52, FY - 12), t, 1.0)
        if f > 0: flame(c, FX - 20, FY + 10, 220 * eout(f), t, 1.0)
    elif i == 5:                                 # and you don't feel that spark until you see the fire
        cam(c, lerp(2.2, 1.0, smooth(seg(u, 0.35 * d, 0.8 * d))), FX, FY - 60, t=t); out = station(c, t); nozzle_in(c, out)
        if u < 0.35 * d: spark(c, (FX - 80, FY - 30), (FX - 52, FY - 12), t, 0.8)
        f = seg(u, 0.35 * d, 0.8 * d)
        if f > 0: flame(c, FX - 20, FY + 10, 380 * eout(f), t, 1.0)
    elif i == 6:                                 # one: while refuelling, don't go back into the car
        cam(c, 1.0, CX, 1150, t=t); out = station(c, t); nozzle_in(c, out)
        man(c, MX, t, facing=1, gaze=0.5, hands=(None, (FX - 50, FY - 10)))
        xmark(c, CXc + 40, FL - 260, 40, 0.0)
        check(c, 860, 900, 45, seg(u, 0.5 * d, 0.7 * d))
    elif i == 7:                                 # two: if you got back in, touch metal on the car before the nozzle
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); k2 = smooth(seg(u, 0.6 * d, 0.85 * d))
        cam(c, 1.15, 420, 1200, t=t); out = station(c, t); nozzle_in(c, out)
        touch = (FX + 140, FL - 240)
        hand = mix(mix((MX + 120, FL - 200), touch, k), (FX - 50, FY - 10), k2)
        man(c, MX + 30, t, facing=1, hands=(None, hand), gaze=0.6)
        if 0.4 * d < u < 0.6 * d:
            glow_blob(c, touch[0], touch[1], 70, GREEN, 0.7)
            for j in range(4): stroke(c, line(touch, (touch[0] + 40 * math.cos(j * 1.6 + t * 9), touch[1] + 40 * math.sin(j * 1.6 + t * 9))), GREEN, 3, 0.8, glow=1.0)
        label(c, "حتة حديد", touch[0] + 60, touch[1] - 170, 46, GREEN, seg(u, 0.3 * d, 0.45 * d))
        check(c, 790, 950, 40, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: if it lights, leave the nozzle in place, move away, tell the attendant
        k = smooth(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 1.0, CX, 1150, t=t); out = station(c, t); nozzle_in(c, out)
        flame(c, FX - 20, FY + 10, 180, t, 1.0)
        man(c, lerp(MX, 700, k), t, walk=1.0 if 0 < k < 1 else 0.0, facing=1, a=1.0)
        man(c, 960, t, facing=-1, s=1.6, gaze=-0.6, a=seg(u, 0.5 * d, 0.7 * d))
        check(c, 860, 900, 45, seg(u, 0.8 * d, 0.95 * d))
    elif i == 9:                                 # a spark smaller than an ant... enough to light a station
        z = lerp(3.0, 0.9, smooth(seg(u, 0.2 * d, 0.8 * d)))
        cam(c, z, FX - 50, FY - 20, t=t); out = station(c, t); nozzle_in(c, out)
        spark(c, (FX - 70, FY - 24), (FX - 52, FY - 12), t, 1.0 - seg(u, 0.4 * d, 0.5 * d))
        f = seg(u, 0.5 * d, 0.9 * d)
        if f > 0:
            for x in (FX - 20, PMX, 500, 900): flame(c, x, FL if x != FX - 20 else FY + 10, 420 * eout(f), t + x, 0.9)
            glow_blob(c, CX, 1200, 700, ORANGE, 0.35 * f)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("رجعت قعدت في العربية تستنى", -1.0, px=86)
    elif i == 1: C("مسكت المسدس… وطلعت نار", 0.0, color=RED, px=90)
    elif i == 2: C("جسمك بيشحن كهربا ساكنة", 0.0, color=YEL, px=88)
    elif i == 3: C("الشحنة بتطلع شرارة صغيرة", 0.0, color=YEL, px=88)
    elif i == 4: C("بيولع من أقل شرارة", 0.0, color=RED, px=100)
    elif i == 5: C("مش بتحس بيها غير لما تشوف النار", 0.0, color=RED, px=76)
    elif i == 6: step(c, u, 1); C("وانت بتمون… ما ترجعش العربية", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 2); C("المس حتة حديد قبل المسدس", 0.3, color=GREEN, px=84)
    elif i == 8: step(c, u, 3); C("سيب المسدس مكانه… وابعد", 0.3, color=GREEN, px=86)
    elif i == 9: C("شرارة أصغر من نملة", 0.0, color=RED, px=96)


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.5), "drop", 0.10), (when(4, 0.55), "whoosh", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s95", cfg=cfg)
