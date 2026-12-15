# -*- coding: utf-8 -*-
"""Physics of Danger daily short J66: quicksand. It is sand full of water; kicking frees the water from the sand so you
sink deeper, and when you stop the sand packs shut round the leg. But it is denser than the body, so it cannot swallow
you whole (Bonn et al., Nature 2005).
Rules: stop kicking and calm down; lean back and spread your weight as if floating; move the legs slowly so water gets
in round them and work toward firm ground; call for help, never yank the leg straight up.
    python fisabil/cine/shorts/s66_quicksand.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S66_quicksand.md")
PRE = "FS-P066"; SECTION = {3, 6, 10}
P0, P1 = 360, 1300                                          # quicksand patch
SANDC = (150, 115, 70); WETC = (70, 62, 52)
_R = np.random.default_rng(66).random((300, 4))


def shore(c, t, a=1.0):
    """Riverside at dusk: firm dry sand left, wet quicksand patch, water beyond."""
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, sk, (20, 22, 34), a)
    glow_blob(c, 1400, FL - 300, 500, ORANGE, 0.12 * a)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-2000, FL, P0, 4000)); fill(c, g, SANDC, 0.55 * a)
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(P1, FL + 10, 4000, 4000)); fill(c, w, CYAN, 0.12 * a)
    for j in range(4): stroke(c, line((P1 + 60 + 200 * j + 30 * math.sin(t + j), FL + 30), (P1 + 160 + 200 * j, FL + 30)), CYAN, 4, 0.5 * a, glow=0.5)
    stroke(c, line((-2000, FL), (P0, FL)), WHITE, 6, a, glow=0.3)


def patch(c, t, a=1.0, ripple=0.0, cx=800):
    """Front face of the quicksand, drawn OVER whatever is sunk in it."""
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(P0, FL, P1, 4000)); fill(c, p, WETC, a)
    for j in range(80):
        q = _R[j]; c.drawCircle(P0 + (P1 - P0) * q[0], FL + 20 + 600 * q[1], 5, skia.Paint(AntiAlias=True, Color=col(SANDC, 0.6 * a)))
    s = skia.Path(); s.moveTo(P0, FL)
    for m in range(41):
        x = lerp(P0, P1, m / 40); s.lineTo(x, FL + 4 * math.sin(x * 0.03 + t * 2))
    stroke(c, s, CYAN, 6, a, glow=0.8)
    for j in range(3):
        r = 60 + 160 * ((t * 0.8 + j / 3) % 1)
        e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(cx - r, FL - 8, cx + r, FL + 8)); stroke(c, e, CYAN, 4, ripple * (1 - (r - 60) / 160) * a, glow=0.6)


def grains(c, cx, cy, t, spread=0.0, pack=0.0, leg=None, a=1.0, n=70):
    """Close-up of quicksand: sand grains (brown) with water (blue) between them. spread = 0..1 grains pushed apart
    (kicking frees the water); pack = 0..1 grains squeezed together (gripping). leg = (x, y_top, y_bottom, w)."""
    box = skia.Rect.MakeLTRB(cx - 380, cy - 420, cx + 380, cy + 420)
    c.save(); c.clipRect(box)
    fill(c, _rect(box), CYAN, (0.22 - 0.1 * pack) * a)
    for j in range(n):
        q = _R[j]; gx = cx - 360 + 720 * q[0]; gy = cy - 400 + 800 * q[1]
        if leg:
            lx = leg[0]; dx = gx - lx
            if leg[1] < gy < leg[2]:
                gx = lx + math.copysign(max(abs(dx), leg[3] / 2 + 32), dx) if abs(dx) < leg[3] / 2 + 32 else gx
            gx = lerp(gx, lx + dx * (1.25 + 0.4 * math.sin(t * 9 + j)), spread * 0.5)
            gx = lerp(gx, lx + math.copysign(leg[3] / 2 + 30, dx) if abs(dx) < leg[3] / 2 + 120 else gx, pack)
        r = 30 + 8 * q[2]
        c.drawCircle(gx, gy, r, skia.Paint(AntiAlias=True, Color=col(SANDC, 0.9 * a)))
        stroke(c, circle(gx, gy, r), (220, 180, 120), 3, 0.6 * a, glow=0)
    if leg:
        lp = skia.Path(); lp.addRoundRect(skia.Rect.MakeLTRB(leg[0] - leg[3] / 2, leg[1], leg[0] + leg[3] / 2, leg[2]), 40, 40)
        fill(c, lp, WHITE, 0.95 * a); stroke(c, lp, lerp_c(WHITE, RED, pack), 8, a, glow=0.5 + pack)
    c.restore()
    stroke(c, _rect(box), WHITE, 6, a)


def _rect(r):
    p = skia.Path(); p.addRoundRect(r, 24, 24); return p


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def stuck(c, x, t, sink, lean=0.0, fear=0.0, hands=(None, None), facing=1, gaze=0.3, walk=0.0, ripple=0.0, kick=0.0):
    """Person sunk `sink` px into the patch at x; the patch's front face hides what is under the surface."""
    yy = FL + sink + kick * 18 * math.sin(t * 14)
    man(c, x, t, y=yy, facing=facing, lean=lean + kick * 8 * math.sin(t * 11), fear=fear, gaze=gaze, hands=hands, walk=walk)
    patch(c, t, ripple=ripple, cx=x)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # walking on wet sand, and your foot sank in
        k = seg(u, 0.0, 0.6 * d); x = lerp(150, 720, smooth(k)); sink = 70 * smooth(seg(u, 0.45 * d, 0.85 * d)) if x > P0 + 120 else 0
        cam(c, lerp(0.95, 1.15, smooth(seg(u, 0, d))), 640, 1250, t=t); shore(c, t)
        stuck(c, x, t, sink, walk=0.6 * (1 - k) if k < 1 else 0.0, fear=seg(u, 0.6 * d, d))
    elif i == 1:                                 # you tried to yank it out, and it sank deeper
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.3, 720, 1320, t=t); shore(c, t)
        yank = max(0.0, math.sin(t * 6)) * (1 - 0.3 * k)
        hp = hip(720, FL + 70 + 60 * k)
        stuck(c, 720, t, 70 + 60 * k, lean=30 - 14 * yank, fear=0.8,
              hands=(point(hp, PS, 1, 30, 40, 20 + 30 * yank), point(hp, PS, 1, 30, 50, 25 + 30 * yank)), ripple=0.6)
        arrow(c, 920, FL - 40, 920, FL - 200, RED, 8, 0.6 * yank, head=24)
        arrow(c, 560, FL - 200, 560, FL - 60, WHITE, 6, seg(u, 0.4 * d, 0.7 * d), head=20)
    elif i == 2:                                 # and every time you move, you go further down
        k = seg(u, 0.0, 0.9 * d)
        cam(c, 1.3, 720, 1300, t=t, shake=0.15); shore(c, t)
        hp = hip(720, FL + 130 + 50 * k)
        stuck(c, 720, t, 130 + 50 * k, fear=1.0, kick=1.0, ripple=1.0,
              hands=(point(hp, PS, 1, 0, -90 + 30 * math.sin(t * 9), -220), point(hp, PS, 1, 0, 100 + 30 * math.sin(t * 10), -230)))
    elif i == 3:                                 # quicksand is sand full of water
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        grains(c, 540, 1180, t, a=1.0)
        for j in range(10):
            q = _R[200 + j]; y = 820 + 720 * ((q[0] + t * 0.05) % 1)
            c.drawCircle(220 + 640 * q[1], y, 7, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.8 * k)))
    elif i == 4:                                 # kick: the water leaves the sand, you sink; stop: the sand shuts on the leg
        kick = 1.0 - seg(u, 0.55 * d, 0.65 * d); pack = smooth(seg(u, 0.6 * d, 0.85 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        yb = 1180 + 160 * smooth(seg(u, 0.05 * d, 0.55 * d))
        lx = 540 + 40 * math.sin(t * 12) * kick
        grains(c, 540, 1180, t, spread=kick, pack=pack, leg=(lx, 700, yb, 140))
        arrow(c, 860, 1000, 860, 1200, WHITE, 7, kick, head=22)
        for sg in (-1, 1): arrow(c, 540 + sg * 330, 1300, 540 + sg * 150, 1300, RED, 8, pack, head=24)
    elif i == 5:                                 # but it's heavier than your body, so it can't swallow you whole
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.15, 720, 1250, t=t); shore(c, t)
        hp = hip(720, FL + 190)
        stuck(c, 720, t, 190 + 10 * math.sin(t * 1.5), fear=0.2, hands=(point(hp, PS, 1, 0, -120, -180), point(hp, PS, 1, 0, 130, -180)))
        stroke(c, line((P0 + 40, FL + 30), (P1 - 40, FL + 30)), GREEN, 6, k, glow=0.8)
        for sg in (-1, 1): arrow(c, 720 + sg * 300, FL + 240, 720 + sg * 300, FL + 60, GREEN, 8, k, head=24)
    elif i == 6:                                 # one: stop kicking and calm down
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.3, 720, 1300, t=t); shore(c, t)
        hp = hip(720, FL + 180)
        stuck(c, 720, t, 180, fear=1.0 - k, kick=1.0 - k, ripple=1.0 - k, gaze=0.2,
              hands=(point(hp, PS, 1, 0, -40, -150), point(hp, PS, 1, 0, 40, -150)))
        check(c, 980, FL - 420, 44, seg(u, 0.7 * d, 0.88 * d))
    elif i == 7:                                 # two: lean back and spread your weight, as if you were floating
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.2, 720, 1300, t=t); shore(c, t)
        ln = -62 * k; hp = hip(720, FL + 180 - 50 * k)
        stuck(c, 720, t, 180 - 50 * k, lean=ln, gaze=0.0,
              hands=(point(hp, PS, 1, ln, -60, -110 - 60 * k), point(hp, PS, 1, ln, 80, -120 - 60 * k)))
        for j in range(5): arrow(c, 440 + 140 * j, FL - 120, 440 + 140 * j, FL - 20, CYAN, 6, seg(u, 0.5 * d, 0.7 * d), head=18)
    elif i == 8:                                 # three: move your legs slowly so water gets in, and head for dry ground
        k = smooth(seg(u, 0.45 * d, d))
        cam(c, 1.1, lerp(720, 560, k), 1290, t=t); shore(c, t)
        x = lerp(720, 470, k); hp = hip(x, FL + 130)
        stuck(c, x, t, 130 - 40 * k, lean=-62, gaze=0.0, facing=1,
              hands=(point(hp, PS, 1, -62, -60, -170), point(hp, PS, 1, -62, 80, -180)), ripple=0.4)
        for sg in (-1, 1):
            for j in range(2): arrow(c, x + sg * (160 + 40 * j), FL + 60, x + sg * 60, FL + 100, CYAN, 5, 0.7 * (1 - k), head=14)
        arrow(c, 420, FL - 260, 200, FL - 260, GREEN, 9, seg(u, 0.3 * d, 0.5 * d), head=26)
    elif i == 9:                                 # and call for help, don't pull your leg straight up hard
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.05, 430, 1280, t=t); shore(c, t)
        hp = hip(640, FL + 110)
        stuck(c, 640, t, 110, lean=-50, gaze=-0.4, facing=1,
              hands=(point(hp, PS, 1, -50, -40, -220), mix(point(hp, PS, 1, -50, 60, -220), (330, FL - 190), k)))
        man(c, 110, t, facing=1, lean=18, gaze=0.5, hands=(None, mix((180, FL - 100), (330, FL - 190), k)))
        arrow(c, 830, FL - 100, 830, FL - 330, RED, 8, seg(u, 0.55 * d, 0.7 * d), head=24)
        xmark(c, 830, FL - 400, 36, seg(u, 0.65 * d, 0.85 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ماشي على رملة مبلولة… ورجلك غرزت", -1.0, px=76)
    elif i == 1: C("حاولت تشدها بالعافية… غرزت أكتر", 0.0, px=80)
    elif i == 2: C("كل ما تتحرك… بتنزل لتحت", 0.0, color=RED, px=90)
    elif i == 3: C("الرمل المتحرك… رمل مليان مية", 0.0, color=YEL, px=82)
    elif i == 4: C("ترفس تنزل… تقف الرمل يقفل على رجلك", 0.0, color=RED, px=72)
    elif i == 5: C("أتقل من جسمك… مستحيل يبلعك كلك", 0.0, color=YEL, px=78)
    elif i == 6: step(c, u, 1); C("بطّل ترفس… واهدى", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("ميّل لورا… ووزّع وزنك", 0.3, color=GREEN, px=94)
    elif i == 8: step(c, u, 3); C("حرّك رجلك بالراحة… ناحية الأرض الناشفة", 0.3, color=GREEN, px=70)
    elif i == 9: C("اطلب مساعدة… وما تشدش رجلك لفوق", 0.0, color=CYAN, px=78)


def cfg():
    return cfg_default("water", sfx=[(when(1, 0.3), "drop", 0.06), (when(4, 0.6), "click", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s66", cfg=cfg)
