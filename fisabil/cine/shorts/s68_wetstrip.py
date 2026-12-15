# -*- coding: utf-8 -*-
"""Physics of Danger daily short J68: a power strip on the floor next to spilled water. Tap water carries dissolved salts
and conducts; once the water reaches the strip the whole puddle is live, and a bare foot in it closes the circuit to
earth through the body.
Rules: if the water has reached the strip, cut the power at the meter first; never touch a plug with wet hands or feet;
keep strips up off the floor, away from water; no floor strips in the bathroom or kitchen.
    python fisabil/cine/shorts/s68_wetstrip.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s32_wires import socket, strip, cable, room, ELEC
from s19_bath import current

SCRIPT = os.path.join(HERE, "films", "shorts", "S68_strip_wet_floor.md")
PRE = "FS-P068"; SECTION = {3, 6, 10}
SX = 640                                                    # strip on the floor
SOCK = (980, FL - 330)
_R = np.random.default_rng(68).random((120, 4))


def puddle(c, k, t, live=0.0, a=1.0, x0=330, x1=900):
    """Spilled water on the floor spreading from the left; live = pulsing electric glow over all of it."""
    if k <= 0.01: return
    xr = lerp(x0 + 40, x1, k)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x0, FL - 14, xr, FL + 26)); fill(c, p, CYAN, 0.30 * a); stroke(c, p, CYAN, 4, a, glow=0.6)
    for j in range(4): stroke(c, line((x0 + 40 + 120 * j, FL + 4), (x0 + 90 + 120 * j, FL + 4)), WHITE, 3, 0.5 * a * (xr > x0 + 90 + 120 * j), glow=0.4)
    if live > 0.01:
        pl = live * (0.6 + 0.4 * math.sin(t * 30))
        fill(c, p, ELEC, 0.35 * pl * a); glow_blob(c, (x0 + xr) / 2, FL + 6, (xr - x0) * 0.6, ELEC, 0.35 * pl * a)
        for j in range(6):
            q = _R[j]; bx = lerp(x0 + 30, xr - 30, q[0])
            stroke(c, line((bx, FL + 4), (bx + 30 * math.sin(t * 40 + j), FL - 10)), ELEC, 3, pl * a, glow=1.2)


def setup(c, t, wet=1.0, live=0.0, plug_a=1.0):
    room(c, t)
    socket(c, *SOCK, s=1.0)
    cable(c, (SOCK[0], SOCK[1] + 40), (SX + 150, FL - 16), sag=160, a=plug_a)
    puddle(c, wet, t, live)
    strip(c, SX, FL - 22, w=260, n=4)


def mains_box(c, x, y, on=1.0, a=1.0):
    """Meter / breaker box on the wall with one big main switch (up = on)."""
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 130, y - 170, x + 130, y + 170), 18, 18); fill(c, b, (24, 26, 34), a); stroke(c, b, WHITE, 6, a)
    for j in range(3):
        r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(x - 100 + 70 * j, y - 120, x - 50 + 70 * j, y - 30), 8, 8); stroke(c, r, DIM, 4, a, glow=0)
    sw = skia.Path(); sw.addRoundRect(skia.Rect.MakeLTRB(x - 40, y + 10, x + 40, y + 140), 14, 14); fill(c, sw, (40, 42, 54), a); stroke(c, sw, YEL, 5, a, glow=0.5)
    ty = lerp(y + 110, y + 40, on)
    stroke(c, line((x, y + 75), (x, ty)), RED if on > 0.5 else GREEN, 16, a, glow=1.0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the power strip on the floor, and spilled water next to it
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.3, 1.55, k), 640, 1330, t=t); setup(c, t, wet=0.35 + 0.5 * k)
        glass = (360 + 6 * math.sin(t), FL - 30)
        g = skia.Path(); g.moveTo(glass[0] - 40, glass[1] - 30); g.lineTo(glass[0] + 50, glass[1] - 30); g.lineTo(glass[0] + 40, glass[1] + 20)
        g.lineTo(glass[0] - 30, glass[1] + 20); g.close(); stroke(c, g, WHITE, 5)
    elif i == 1:                                 # you walked in barefoot to pick it up
        k = smooth(seg(u, 0.0, 0.85 * d))
        cam(c, 1.3, 560, 1300, t=t); setup(c, t, wet=0.95)
        man(c, lerp(-60, 300, k), t, facing=1, walk=0.7 * (1 - k * k), gaze=0.6, lean=6 * k)
    elif i == 2:                                 # your foot touched the water, and the current grabbed you
        k = seg(u, 0.1 * d, 0.3 * d)
        cam(c, 1.3, 520, 1260, t=t, shake=0.8 * k); setup(c, t, wet=0.95, live=k)
        ft = (lerp(330, 420, smooth(seg(u, 0.0, 0.12 * d))), FL - 2)
        hp = hip(320)
        man(c, 320, t, facing=1, lean=8, fear=k, red=0.0, feet=((300, FL - 2), ft), eyes=1.0 - 0.4 * k)
        if k > 0.05:
            current(c, [(SX - 120, FL - 10), (ft[0], FL - 4), (ft[0] - 6, hp[1] + 10), (hp[0] - 6, hp[1] - 140), (hp[0] - 20, hp[1] + 10), (300, FL - 2)], t, a=k)
            glow_blob(c, hp[0], hp[1] - 100, 260, ELEC, 0.3 * k * (0.6 + 0.4 * math.sin(t * 30)))
    elif i == 3:                                 # house water has salts in it, so it conducts electricity
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        tank = skia.Path(); tank.addRoundRect(skia.Rect.MakeLTRB(120, 820, 960, 1500), 30, 30); fill(c, tank, CYAN, 0.12); stroke(c, tank, CYAN, 6, 1.0, glow=0.5)
        for (ex, cl) in ((230, RED), (850, CYAN)):
            stroke(c, line((ex, 700), (ex, 1400)), cl, 18, 1.0, glow=0.8)
        for j in range(26):
            q = _R[j]; pos = j % 2 == 0
            bx = 300 + 480 * q[0]; by = 880 + 560 * q[1]
            bx += (1 if pos else -1) * 120 * k * math.sin(t * 2 + j) * 0.5 + (1 if pos else -1) * 40 * k
            colr = YEL if pos else VIOLET
            c.drawCircle(bx, by, 18, skia.Paint(AntiAlias=True, Color=col(colr, 0.85)))
            text(c, "+" if pos else "−", bx, by + 12, 30, BG, 1.0)
        stroke(c, line((230, 700), (850, 700)), WHITE, 6, k, glow=0.4)
        c.drawCircle(540, 700, 34, skia.Paint(AntiAlias=True, Color=col(YEL, k))); glow_blob(c, 540, 700, 120, YEL, 0.5 * k)
    elif i == 4:                                 # once the water reaches the strip, all the water is live
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.5, SX, 1350, t=t); setup(c, t, wet=0.95, live=k)
        for j in range(4): c.drawCircle(SX - 98 + 65 * j, FL - 22, 16, skia.Paint(AntiAlias=True, Color=col(ELEC, 0.7 * k)))
    elif i == 5:                                 # your body closes the circuit between the water and the ground
        k = smooth(seg(u, 0.05 * d, 0.4 * d))
        cam(c, 1.2, 520, 1260, t=t); setup(c, t, wet=0.95, live=1.0)
        hp = hip(330)
        man(c, 330, t, facing=1, lean=0, fear=1.0, feet=((300, FL - 2), (420, FL - 2)), eyes=0.3, tremble=0.6)
        current(c, [(SOCK[0], SOCK[1]), (SX + 150, FL - 16), (SX - 100, FL - 10), (420, FL - 4), (414, hp[1] + 10), (hp[0], hp[1] - 150),
                    (hp[0] - 24, hp[1] + 10), (300, FL - 2), (300, FL + 120), (SOCK[0] + 60, FL + 120), (SOCK[0] + 60, SOCK[1])], t, a=k)
    elif i == 6:                                 # one: if the water reached the strip, cut the power at the meter first
        k = smooth(seg(u, 0.2 * d, 0.45 * d))
        cam(c, 1.05, 620, 1220, t=t); setup(c, t, wet=0.95, live=1.0 - k)
        mains_box(c, 160, FL - 560, on=1.0 - k)
        man(c, 340, t, facing=-1, lean=4, gaze=0.6, feet=((360, FL - 2), (330, FL - 2)), hands=(None, (lerp(260, 165, smooth(seg(u, 0.0, 0.25 * d))), lerp(FL - 300, FL - 470 - 30 * k, smooth(seg(u, 0.0, 0.25 * d))))))
        check(c, 160, FL - 820, 44, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: don't touch any plug with a wet hand or foot
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        socket(c, 640, 1100, s=2.2)
        hx, hy = lerp(200, 430, k), 1120
        palm = skia.Path(); palm.addRoundRect(skia.Rect.MakeLTRB(hx - 130, hy - 70, hx + 40, hy + 70), 50, 50)
        fill(c, palm, (226, 196, 170)); stroke(c, palm, WHITE, 5)
        for j in range(4): stroke(c, line((hx + 30, hy - 50 + 32 * j), (hx + 110, hy - 46 + 32 * j)), (226, 196, 170), 26, 1.0, glow=0)
        for j in range(5):
            q = _R[40 + j]; dy = ((t * 0.9 + q[0]) % 1.0) * 140
            c.drawCircle(hx - 100 + 140 * q[1], hy + 70 + dy, 9, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9 * (1 - dy / 140))))
        xmark(c, 540, 1500, 50, seg(u, 0.55 * d, 0.75 * d))
    elif i == 8:                                 # three: keep the strip up, away from the floor and any water
        k = smooth(seg(u, 0.05 * d, 0.55 * d))
        cam(c, 1.1, 640, 1220, t=t); room(c, t); socket(c, *SOCK)
        sy = lerp(FL - 22, FL - 520, k); sxx = lerp(SX, 760, k)
        shelf = skia.Path(); shelf.addRect(skia.Rect.MakeLTRB(600, FL - 486, 920, FL - 470)); fill(c, shelf, (60, 60, 74)); stroke(c, shelf, WHITE, 4)
        cable(c, (SOCK[0], SOCK[1] + 40), (sxx + 150, sy + 6), sag=80)
        strip(c, sxx, sy, w=260, n=4)
        puddle(c, 0.95 * (1 - k), t)
        check(c, 760, FL - 760, 44, seg(u, 0.65 * d, 0.85 * d))
    elif i == 9:                                 # and in the bathroom and kitchen, no strip on the floor at all
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, 1400)
        for j in range(8): stroke(c, line((-100 + 170 * j, 1400), (-100 + 170 * j - 120, 1800)), DIM, 3, 0.5, glow=0)
        tub = skia.Path(); tub.addRoundRect(skia.Rect.MakeLTRB(80, 1120, 560, 1400), 40, 40); stroke(c, tub, WHITE, 7)
        for j in range(3): stroke(c, line((120 + 150 * j, 1170), (200 + 150 * j, 1170)), CYAN, 5, 0.6, glow=0.5)
        cnt = skia.Path(); cnt.addRect(skia.Rect.MakeLTRB(640, 1080, 1040, 1400)); fill(c, cnt, (24, 25, 32)); stroke(c, cnt, WHITE, 6)
        sink = skia.Path(); sink.addRoundRect(skia.Rect.MakeLTRB(700, 1060, 880, 1100), 10, 10); stroke(c, sink, CYAN, 5, 1.0, glow=0.4)
        strip(c, 560, 1378, w=220, n=3, a=1.0 - 0.6 * k)
        xmark(c, 560, 1260, 46, seg(u, 0.35 * d, 0.55 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("المشترك على الأرض… وجنبه مية مدلوقة", -1.0, px=74)
    elif i == 1: C("دخلت حافي عشان تشيله", 0.0, px=96)
    elif i == 2: C("رجلك لمست المية… والكهربا مسكتك", 0.0, color=RED, px=78)
    elif i == 3: C("مية البيت فيها أملاح… بتوصّل الكهربا", 0.0, color=YEL, px=74)
    elif i == 4: C("المية كلها بتبقى مكهربة", 0.0, color=RED, px=94)
    elif i == 5: C("جسمك بيقفل الدايرة… والتيار يعدّي فيك", 0.0, color=RED, px=72)
    elif i == 6: step(c, u, 1); C("اقفل الكهربا من العداد الأول", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("ما تلمسش فيشة وانت مبلول", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("المشترك فوق… بعيد عن الأرض والمية", 0.3, color=GREEN, px=74)
    elif i == 9: C("الحمام والمطبخ… مفيش مشترك على الأرض", 0.0, color=CYAN, px=72)


VIOLET = (170, 110, 255)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.12), "crackle", 0.08), (when(4, 0.1), "crackle", 0.05), (when(6, 0.3), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s68", cfg=cfg)
