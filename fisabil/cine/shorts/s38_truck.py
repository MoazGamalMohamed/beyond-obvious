# -*- coding: utf-8 -*-
"""Physics of Danger daily short J38: standing beside a turning truck. In a turn the rear wheels run on a tighter
circle than the front wheels (off-tracking), cut the corner over the kerb, in the driver's blind spot.
    python fisabil/cine/shorts/s38_truck.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S38_turning_truck.md")
PRE = "FS-P038"; SECTION = {3, 6, 10}
CC = (760, 1300); RR = 330; LL = 360; HW = 75              # turn centre, rear-axle radius, wheelbase, half width
CORNER = (560, 1100)                                        # kerb corner (inside the turn)
PED = (600, 1150)                                           # pedestrian on that corner
_R = np.random.default_rng(38).random((60, 4))


def pose(phi):
    """Rear-axle centre and heading (unit vector) at turn angle phi (radians, 0 = heading up, pi/2 = heading right)."""
    r = (CC[0] - RR * math.cos(phi), CC[1] - RR * math.sin(phi))
    h = (math.sin(phi), -math.cos(phi))
    return r, h

def streets(c, t, a=1.0):
    dark(c)
    rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(260, CORNER[1], CORNER[0], 2400)); rd.addRect(skia.Rect.MakeLTRB(CORNER[0] - 300, 800, 2400, CORNER[1]))
    fill(c, rd, (28, 28, 34), a)
    sw = skia.Path(); sw.addRect(skia.Rect.MakeLTRB(CORNER[0], CORNER[1], 2400, 2400)); fill(c, sw, (44, 40, 36), a)
    sw2 = skia.Path(); sw2.addRect(skia.Rect.MakeLTRB(-400, 0, 260, 2400)); fill(c, sw2, (44, 40, 36), a)
    sw3 = skia.Path(); sw3.addRect(skia.Rect.MakeLTRB(-400, 0, 2400, 800)); fill(c, sw3, (44, 40, 36), a)
    k = skia.Path(); k.moveTo(CORNER[0], 2400); k.lineTo(CORNER[0], CORNER[1] + 40); k.quadTo(CORNER[0], CORNER[1], CORNER[0] + 40, CORNER[1]); k.lineTo(2400, CORNER[1])
    stroke(c, k, SAND, 6, a, glow=0.5)
    stroke(c, line((260, 2400), (260, 800)), SAND, 6, a, glow=0.5); stroke(c, line((260, 800), (2400, 800)), SAND, 6, a, glow=0.5)
    for j in range(5): stroke(c, line((410, 1300 + 120 * j), (410, 1360 + 120 * j)), DIM, 5, 0.6 * a, glow=0)

def truck_top(c, phi, t, a=1.0, blind=0.0):
    r, h = pose(phi); n = (-h[1], h[0])                     # n points to the left of the heading... (screen coords)
    ang = math.degrees(math.atan2(h[1], h[0]))
    c.save(); c.translate(*r); c.rotate(ang)
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(-90, -HW, LL + 110, HW), 14, 14); fill(c, body, (26, 28, 36), a); stroke(c, body, WHITE, 6, a)
    cab = skia.Path(); cab.addRoundRect(skia.Rect.MakeLTRB(LL - 20, -HW + 6, LL + 104, HW - 6), 12, 12); stroke(c, cab, CYAN, 5, a, glow=0.5)
    stroke(c, line((LL - 30, -HW), (LL - 30, HW)), WHITE, 4, a)
    for wx in (0, LL):
        for wy in (-HW, HW):
            w = skia.Path(); w.addRoundRect(skia.Rect.MakeLTRB(wx - 34, wy - 14, wx + 34, wy + 14), 8, 8)
            fill(c, w, (60, 60, 70), a); stroke(c, w, YEL if (wx == 0 and wy == HW) else WHITE, 5, a, glow=0.6 if wx == 0 and wy == HW else 0.2)
    if blind > 0:
        bz = skia.Path(); bz.moveTo(-90, HW); bz.lineTo(LL - 20, HW); bz.lineTo(LL + 40, HW + 260); bz.lineTo(-60, HW + 200); bz.close()
        fill(c, bz, RED, 0.25 * blind * a); stroke(c, bz, RED, 4, 0.8 * blind * a, glow=0.8, dash=(14, 10))
    c.restore()

def wheel_path(c, side, front, k=1.0, color=WHITE, a=1.0):
    """Trace of one wheel over the whole turn (side +1 = right/inner side)."""
    p = skia.Path(); first = True
    for m in range(0, 41):
        phi = (math.pi / 2) * m / 40 * k
        r, h = pose(phi); n = (-h[1], h[0])
        base = (r[0] + h[0] * (LL if front else 0), r[1] + h[1] * (LL if front else 0))
        q = (base[0] - n[0] * HW * side, base[1] - n[1] * HW * side)
        if first: p.moveTo(*q); first = False
        else: p.lineTo(*q)
    stroke(c, p, color, 6, a, glow=0.8, dash=(18, 12))

def walker(c, x, y, t, s=0.9, a=1.0, fear=0.0):
    """Pedestrian seen from above: shoulders and head."""
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(x - 40 * s, y - 22 * s, x + 40 * s, y + 22 * s)); fill(c, sh, (50, 46, 20), a); stroke(c, sh, YEL, 5, a, glow=1.0)
    c.drawCircle(x, y, 18 * s, skia.Paint(AntiAlias=True, Color=col(YEL, a)))
    if fear > 0: glow_blob(c, x, y, 120, RED, 0.5 * fear * a)

def truck_side(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-420, -420, 160, -70), 10, 10); fill(c, b, (26, 28, 36), a); stroke(c, b, WHITE, 6, a)
    cb = skia.Path(); cb.moveTo(170, -70); cb.lineTo(170, -360); cb.lineTo(330, -360); cb.lineTo(380, -220); cb.lineTo(380, -70); cb.close(); fill(c, cb, (26, 28, 36), a); stroke(c, cb, WHITE, 6, a)
    ws = skia.Path(); ws.moveTo(250, -340); ws.lineTo(320, -340); ws.lineTo(360, -230); ws.lineTo(250, -230); ws.close(); stroke(c, ws, CYAN, 4, a, glow=0.5)
    stroke(c, line((380, -300), (420, -300), (420, -240)), WHITE, 5, a)
    for wx in (-330, -210, 290):
        stroke(c, circle(wx, -45, 50), WHITE, 7, a)
        an = -t * 6; stroke(c, line((wx, -45), (wx + 40 * math.cos(an), -45 + 40 * math.sin(an))), WHITE, 4, a)
    c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # standing on the kerb next to a lorry
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.1, 1.25, k), 560, 1250, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        kb = skia.Path(); kb.addRect(skia.Rect.MakeLTRB(-300, FL - 30, 360, FL)); fill(c, kb, (44, 40, 36)); stroke(c, line((-300, FL - 30), (360, FL - 30), (360, FL)), SAND, 5, 1.0)
        man(c, 250, t, y=FL - 30, s=1.2, facing=1)
        truck_side(c, 740, FL, 0.85, t)
    elif i == 1:                                 # the driver turns right
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.0, 600, 1010, t=t); streets(c, t)
        truck_top(c, 0.35 * k, t)
        walker(c, *PED, t)
        r, h = pose(0.35 * k); fr = (r[0] + h[0] * (LL + 110), r[1] + h[1] * (LL + 110))
        arrow(c, fr[0], fr[1], fr[0] + 90, fr[1] - 20, YEL, 8, 1.0, head=24)
    elif i == 2:                                 # the rear wheel comes at you, and he does not see you
        k = smooth(seg(u, 0.0, 0.9 * d))
        cam(c, 1.25, 600, 1010, t=t, shake=3 * seg(k, 0.6, 1.0)); streets(c, t)
        phi = lerp(0.35, 0.85, k)
        truck_top(c, phi, t, blind=seg(u, 0.3 * d, 0.5 * d))
        walker(c, *PED, t, fear=seg(k, 0.4, 1.0))
    elif i == 3:                                 # in a turn the rear wheel runs on a smaller circle
        k = seg(u, 0.05 * d, 0.85 * d)
        cam(c, 1.0, 600, 1010, t=t); streets(c, t)
        wheel_path(c, -1, True, k, CYAN); wheel_path(c, 1, False, k, YEL)
        truck_top(c, (math.pi / 2) * k, t, a=0.8)
    elif i == 4:                                 # so it cuts the corner and runs over the kerb
        k = seg(u, 0.05 * d, 0.85 * d)
        cam(c, 1.4, 600, 1030, t=t); streets(c, t)
        wheel_path(c, 1, True, 1.0, CYAN, 0.6); wheel_path(c, 1, False, k, YEL)
        truck_top(c, (math.pi / 2) * k, t, a=0.7)
        cz = skia.Path(); cz.moveTo(CORNER[0], CORNER[1] + 140); cz.quadTo(CORNER[0] + 20, CORNER[1] + 20, CORNER[0] + 140, CORNER[1]); cz.lineTo(CORNER[0], CORNER[1]); cz.close()
        fill(c, cz, RED, 0.35 * seg(k, 0.3, 0.7)); stroke(c, cz, RED, 4, seg(k, 0.3, 0.7), glow=1.0)
    elif i == 5:                                 # the driver cannot see what is beside that wheel
        cam(c, 1.2, 600, 900, t=t); streets(c, t)      # sight lines stay below the caption
        phi = 0.5
        truck_top(c, phi, t, blind=1.0)
        r, h = pose(phi); cabp = (r[0] + h[0] * (LL + 50), r[1] + h[1] * (LL + 50))
        n = (h[1], -h[0])
        for sgn in (-1, 1):
            end = (cabp[0] + h[0] * 270 + n[0] * sgn * 128, cabp[1] + h[1] * 270 + n[1] * sgn * 128)
            stroke(c, line(cabp, end), GREEN, 4, 0.7, glow=0.6, dash=(14, 10))
        walker(c, *PED, t, fear=0.6)
        xmark(c, PED[0] + 120, PED[1] + 100, 40, seg(u, 0.3 * d, 0.5 * d), 1.0, w=9)
    elif i == 6:                                 # one: keep away from the corner while a big vehicle turns
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, 640, 1080, t=t); streets(c, t)
        truck_top(c, 0.4, t, a=0.8)
        px = lerp(PED[0], 860, k); py = lerp(PED[1], 1450, k)
        walker(c, px, py, t)
        arrow(c, PED[0] + 20, PED[1] + 20, 820, 1400, GREEN, 8, seg(u, 0.05 * d, 0.3 * d), head=24)
        check(c, 900, 1600, 50, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: if you cannot see his face in the mirror, he cannot see you
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        for j, (good, x) in enumerate(((False, 300), (True, 780))):
            m = skia.Path(); m.addRoundRect(skia.Rect.MakeLTRB(x - 150, 900, x + 150, 1300), 40, 40); fill(c, m, (20, 24, 34)); stroke(c, m, WHITE, 7, 1.0)
            stroke(c, line((x, 1300), (x, 1420)), WHITE, 8, 1.0)
            if good:
                c.drawCircle(x, 1070, 70, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.9)))
                for off in (-22, 22): c.drawCircle(x + off, 1060, 9, skia.Paint(AntiAlias=True, Color=col(BG)))
                check(c, x, 800, 55, seg(u, 0.5 * d, 0.7 * d))
            else:
                for q in range(3): stroke(c, line((x - 120, 960 + 100 * q), (x + 120, 1000 + 100 * q)), DIM, 3, 0.5)
                xmark(c, x, 800, 55, seg(u, 0.2 * d, 0.4 * d), 1.0, w=12)
    elif i == 8:                                 # three: do not walk beside its wheels, wait until it has turned
        k = smooth(seg(u, 0.0, 0.7 * d)); go = smooth(seg(u, 0.75 * d, d))
        cam(c, 1.0, 640, 1080, t=t); streets(c, t)
        truck_top(c, lerp(0.3, math.pi / 2 + 0.25, k), t)
        walker(c, 880, lerp(1450, 1250, go), t)
        if go > 0: arrow(c, 880, 1400, 880, 1200, GREEN, 8, go, head=24)
        clk = (300, 1600)
        fill(c, circle(*clk, 70), (16, 16, 22)); stroke(c, circle(*clk, 70), WHITE, 5, 1.0)
        an = math.radians(-90 + 360 * k); stroke(c, line(clk, (clk[0] + 55 * math.cos(an), clk[1] + 55 * math.sin(an))), YEL, 6, 1.0)
    elif i == 9:                                 # a big vehicle needs more room than you think
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, 600, 1010, t=t); streets(c, t)
        sweep = skia.Path(); first = True
        for m in range(0, 41):
            phi = (math.pi / 2) * m / 40; r, h = pose(phi); n = (-h[1], h[0])
            q = (r[0] - n[0] * HW, r[1] - n[1] * HW)
            if first: sweep.moveTo(*q); first = False
            else: sweep.lineTo(*q)
        for m in range(40, -1, -1):
            phi = (math.pi / 2) * m / 40; r, h = pose(phi); n = (-h[1], h[0])
            fr = (r[0] + h[0] * (LL + 110) + n[0] * HW, r[1] + h[1] * (LL + 110) + n[1] * HW)
            sweep.lineTo(*fr)
        sweep.close(); fill(c, sweep, ORANGE, 0.25 * k); stroke(c, sweep, ORANGE, 5, k, glow=0.8)
        truck_top(c, (math.pi / 2) * k, t)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("واقف جنب عربية نقل", -1.0, px=100)
    elif i == 1: C("والسواق بيلف يمين", 0.0, color=YEL, px=100)
    elif i == 2: C("العجل اللي ورا جاي عليك", 0.0, color=RED, px=90)
    elif i == 3: C("العجل اللي ورا بيلف في دايرة أصغر", 0.0, color=YEL, px=74)
    elif i == 4: C("بيقطع الركنة… وياكل من الرصيف", 0.0, color=RED, px=80)
    elif i == 5: C("السواق مش شايف اللي جنب العجل", 0.0, color=RED, px=78)
    elif i == 6: step(c, u, 1); C("ابعد عن ركنة الشارع", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("مش شايف وشه؟ هو مش شايفك", 0.3, color=YEL, px=84)
    elif i == 8: step(c, u, 3); C("استنى لما تخلص لفتها", 0.3, color=GREEN, px=96)
    elif i == 9: C("محتاجة مساحة أكبر من اللي انت شايفها", 0.0, color=ORANGE, px=72)


def cfg():
    return cfg_default("drive", sfx=[(when(2, 0.5), "alarm", 0.06), (when(4, 0.5), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s38", cfg=cfg)
