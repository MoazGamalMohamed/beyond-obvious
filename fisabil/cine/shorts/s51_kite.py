# -*- coding: utf-8 -*-
"""Physics of Danger daily short J51: a kite string touches a power line. A damp string (or one with metal in it)
conducts; high-voltage lines can arc across a gap without contact; the child holding the string while standing on
the ground completes the path to earth. Rules: fly in open spaces far from lines, if it catches let go, never pull it
or climb, call the power company, never use metallic string.
    python fisabil/cine/shorts/s51_kite.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s14_jumpstart import spark
from s48_microwave import sparks

SCRIPT = os.path.join(HERE, "films", "shorts", "S51_kite_wires.md")
PRE = "FS-P051"; SECTION = {3, 6, 10}
KS = 1.25                                                   # the child
WY = 560                                                    # power line height at the poles
POLES = (-260, 1340)
SKY = (14, 16, 30)


def wire_y(x, sag=90):
    f = (x - POLES[0]) / (POLES[1] - POLES[0]); return WY + 4 * sag * f * (1 - f)


def field(c, t, a=1.0, lines=1.0, hi=0.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 3000, FL)); fill(c, sk, SKY, a)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-2000, FL, 3000, FL + 2000)); fill(c, g, (14, 22, 16), a)
    stroke(c, line((-2000, FL), (3000, FL)), GREEN, 5, 0.5 * a, glow=0.3)
    if lines <= 0: return
    for x in POLES:
        stroke(c, line((x, FL), (x, WY - 60)), DIM, 18, a * lines, glow=0.2)
        stroke(c, line((x - 90, WY - 40), (x + 90, WY - 40)), DIM, 12, a * lines, glow=0.2)
    for dy in (0, 50):
        p = skia.Path(); p.moveTo(POLES[0], WY + dy)
        for m in range(1, 41):
            xx = lerp(POLES[0], POLES[1], m / 40); p.lineTo(xx, wire_y(xx) + dy)
        stroke(c, p, YEL if hi > 0 else (200, 200, 220), 6, a * lines, glow=0.5 + 0.8 * hi)


def kite(c, x, y, t, a=1.0, ang=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang + 6 * math.sin(t * 2.0)); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, -90); p.lineTo(60, -10); p.lineTo(0, 110); p.lineTo(-60, -10); p.close()
    fill(c, p, RED, 0.35 * a); stroke(c, p, RED, 6, a, glow=1.0)
    stroke(c, line((0, -90), (0, 110)), RED, 3, 0.7 * a, glow=0.3); stroke(c, line((-60, -10), (60, -10)), RED, 3, 0.7 * a, glow=0.3)
    tl = skia.Path(); tl.moveTo(0, 110)
    for m in range(1, 9): tl.lineTo(18 * math.sin(t * 4 + m), 110 + 28 * m)
    stroke(c, tl, YEL, 4, a, glow=0.6)
    c.restore()


def string(c, h, k, a=1.0, color=(220, 220, 230), sag=0.18):
    """Kite string from hand h to kite k (a sagging curve). Returns the path (hand -> kite)."""
    mx, my = (h[0] + k[0]) / 2, (h[1] + k[1]) / 2 + sag * abs(k[0] - h[0])
    p = skia.Path(); p.moveTo(*h); p.quadTo(mx, my, *k)
    stroke(c, p, color, 4, a, glow=0.4); return p


def flow(c, path, t, k=1.0, n=10, rev=True, color=YEL, r=11, sp=0.9):
    """Current pulses running along a path (rev: from its end back to its start)."""
    if k <= 0: return
    m = skia.PathMeasure(path, False); L = m.getLength()
    for j in range(n):
        f = (t * sp + j / n) % 1.0
        pos, _ = m.getPosTan(L * ((1 - f) if rev else f))
        glow_blob(c, pos.x(), pos.y(), r * 2.5, color, 0.5 * k)
        c.drawCircle(pos.x(), pos.y(), r, skia.Paint(AntiAlias=True, Color=col(color, k)))


def child(c, x, t, **kw):
    man(c, x, t, s=KS, **kw)


def hand_of(x, lx=60, ly=-200, f=1, lean=0.0): return point(hip(x, s=KS), KS, f, lean, lx, ly)


def arc_jump(c, p, q, t, a=1.0):
    """A zig-zag arc jumping the gap from p to q."""
    if a <= 0.01: return
    pa = skia.Path(); pa.moveTo(*p)
    for m in range(1, 6):
        f = m / 6; j = 22 * math.sin(t * 60 + m * 2.3)
        pa.lineTo(lerp(p[0], q[0], f) + j, lerp(p[1], q[1], f) - j * 0.5)
    pa.lineTo(*q); stroke(c, pa, WHITE, 6, a, glow=1.6); stroke(c, pa, CYAN, 12, 0.4 * a, glow=1.2, core=False)
    glow_blob(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 120, CYAN, 0.5 * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your son flies a kite, and the string drifts near the power line
        k = smooth(seg(u, 0.0, d))
        cam(c, 0.72, 560, 880, t=t); field(c, t)
        x = 220; h = hand_of(x, 60, -190)
        kx, ky = lerp(1100, 800, k), lerp(300, wire_y(800) - 120, k)
        child(c, x, t, facing=1, gaze=0.9, hands=(None, h))
        string(c, h, (kx, ky + 100)); kite(c, kx, ky, t)
    elif i == 1:                                 # and the string touched the line
        k = smooth(seg(u, 0.0, 0.5 * d)); hit = seg(u, 0.5 * d, 0.6 * d)
        cam(c, 1.6, 760, wire_y(760) + 80, t=t, shake=0.6 * hit * (1 - seg(u, 0.6 * d, d))); field(c, t)
        kx, ky = 820, wire_y(820) - 160 + 60 * k
        sp = string(c, (300, 1400), (kx - 10, ky + 100))
        kite(c, kx, ky, t)
        spark(c, 760, wire_y(760) + 4, t, hit * (1 - 0.6 * seg(u, 0.7 * d, d)), r=90)
    elif i == 2:                                 # and the current came down the string to his hand
        k = seg(u, 0.1 * d, 0.6 * d)
        cam(c, 0.8, 560, 1040, t=t); field(c, t, hi=1.0)
        x = 220; h = hand_of(x, 60, -190)
        kx, ky = 800, wire_y(800) - 60
        child(c, x, t, facing=1, gaze=0.9, fear=k, hands=(None, h))
        p = string(c, h, (kx - 10, ky + 100), color=(220, 200, 140))
        kite(c, kx, ky, t)
        flow(c, p, t, k=k, n=12)
        glow_blob(c, *h, 120, YEL, 0.7 * seg(u, 0.55 * d, 0.7 * d))
    elif i == 3:                                 # a wet string, or one with wire in it, conducts
        k = seg(u, 0.1 * d, 0.4 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        for y, wet, lab in ((1000, 1.0, "خيط مبلول"), (1400, 2.0, "خيط فيه سلك")):
            p = skia.Path(); p.moveTo(120, y); p.cubicTo(400, y - 40, 680, y + 40, 960, y)
            stroke(c, p, (220, 220, 230), 8, 1.0, glow=0.4)
            if wet == 1.0:
                for j in range(8): c.drawCircle(160 + 110 * j, y + 22 + 6 * math.sin(t * 3 + j), 9, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9)))
            if wet == 2.0: stroke(c, p, (170, 180, 200), 3, 1.0, glow=1.0, dash=(30, 14))
            if wet > 0: flow(c, p, t, k=k, n=9, rev=False)
            text(c, lab, CX, y - 110, 72, CYAN if wet == 1.0 else WHITE, 1.0, maxw=600)
    elif i == 4:                                 # high-voltage current is strong: a spark can jump the gap
        k = seg(u, 0.2 * d, 0.35 * d)
        cam(c, 1.8, 700, wire_y(700) + 140, t=t); field(c, t)
        kx, ky = 700, wire_y(700) + 200
        string(c, (300, 1500), (kx, ky)); kite(c, kx + 40, ky - 80, t, s=0.7)
        on = 1.0 if (u % 0.5) < 0.32 else 0.25
        arc_jump(c, (kx, wire_y(kx) + 4), (kx + 6, ky - 4), t, a=k * on)
        stroke(c, line((kx - 60, wire_y(kx) + 8), (kx - 60, ky - 8)), WHITE, 3, 0.6 * (1 - k), glow=0.2, dash=(8, 8))
    elif i == 5:                                 # he holds the string and stands on the ground: the path to earth
        k = seg(u, 0.05 * d, 0.5 * d)
        cam(c, 1.05, 420, 1120, t=t); field(c, t, hi=1.0)
        x = 300; hp = hip(x, s=KS); h = hand_of(x, 60, -190)
        child(c, x, t, facing=1, fear=1.0, hands=(None, h))
        p = skia.Path(); p.moveTo(820, wire_y(820) + 60); p.quadTo(560, 900, *h)
        body = skia.Path(); body.moveTo(*h); body.lineTo(hp[0] + 10, hp[1] - 80); body.lineTo(hp[0] + 20, FL - 8)
        stroke(c, p, (220, 200, 140), 4, 1.0, glow=0.4)
        flow(c, p, t, k=k, n=8, rev=False); flow(c, body, t, k=seg(u, 0.3 * d, 0.55 * d), n=5, rev=False, sp=1.3)
        for j in range(3):
            ph = (t * 1.2 + j / 3) % 1.0
            arrow(c, hp[0] + 20 + (j - 1) * 50, FL + 20 + 120 * ph, hp[0] + 20 + (j - 1) * 50, FL + 80 + 120 * ph, YEL, 7, seg(u, 0.5 * d, 0.65 * d) * math.sin(ph * math.pi), head=18)
    elif i == 6:                                 # one: fly it in an open space, far from any lines
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, 0.72, 560, 1060, t=t); field(c, t, lines=0.0)
        x = 260; h = hand_of(x, 60, -190)
        child(c, x, t, facing=1, gaze=0.9, hands=(None, h))
        kx, ky = lerp(800, 1000, k), lerp(700, 420, k)
        string(c, h, (kx, ky + 100)); kite(c, kx, ky, t)
        check(c, 860, 1150, 50, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: if the kite gets caught on the line, let go of the string at once
        k = smooth(seg(u, 0.3 * d, 0.5 * d))
        cam(c, 0.9, 520, 1060, t=t); field(c, t)
        x = 260; h0 = hand_of(x, 60, -190); h1 = hand_of(x, 20, -120)
        child(c, x - 30 * k, t, facing=1, gaze=0.7, hands=(None, mix(h0, h1, k)))
        kx, ky = 800, wire_y(800) - 30
        kite(c, kx, ky, t, ang=30)
        end = (lerp(h0[0], h0[0] + 120, k), lerp(h0[1], FL - 6, k))
        string(c, end, (kx - 10, ky + 100), sag=0.18 + 0.4 * k)
        check(c, 540, 820, 50, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: don't pull it or climb for it, call the power company
        cam(c, 0.9, 520, 1060, t=t); field(c, t)
        kite(c, 800, wire_y(800) - 30, t, ang=30)
        x = 240; hp = hip(x, s=KS); ph = point(hp, KS, 1, 0, 74, -160)
        child(c, x, t, facing=1, gaze=0.8, hands=(None, ph))
        ph_ = skia.Path(); ph_.addRoundRect(skia.Rect.MakeLTRB(ph[0] - 10, ph[1] - 50, ph[0] + 22, ph[1] + 10), 8, 8)
        fill(c, ph_, (30, 32, 44)); stroke(c, ph_, CYAN, 5, 1.0, glow=1.0)
        for j in range(3):
            r = 40 + 30 * ((t * 1.5 + j / 3) % 1.0)
            a_ = 1 - ((t * 1.5 + j / 3) % 1.0)
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(ph[0] - r, ph[1] - 20 - r, ph[0] + r, ph[1] - 20 + r), -60, 60)
            stroke(c, arc, CYAN, 5, a_, glow=0.8)
        ld = skia.Path()
        for yy in range(0, 5): ld.moveTo(620, FL - 60 - 120 * yy); ld.lineTo(700, FL - 60 - 120 * yy)
        ld.moveTo(620, FL); ld.lineTo(640, FL - 560); ld.moveTo(700, FL); ld.lineTo(720, FL - 560)
        stroke(c, ld, DIM, 6, 0.7, glow=0.2)
        xmark(c, 670, FL - 300, 60, seg(u, 0.1 * d, 0.3 * d))
        check(c, 260, 760, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # and never use string with wire in it
        k = seg(u, 0.1 * d, 0.4 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        sp = skia.Path(); sp.addRoundRect(skia.Rect.MakeLTRB(300, 1000, 560, 1300), 30, 30); fill(c, sp, (30, 32, 44)); stroke(c, sp, WHITE, 7)
        for j in range(6): stroke(c, line((310, 1030 + 45 * j), (550, 1050 + 45 * j)), (170, 180, 200), 5, 1.0, glow=0.9)
        p = skia.Path(); p.moveTo(550, 1060); p.cubicTo(700, 900, 820, 820, 960, 600)
        stroke(c, p, (170, 180, 200), 5, 1.0, glow=1.2); stroke(c, p, WHITE, 2, 1.0, glow=0.5, dash=(26, 16), phase=t * 60)
        xmark(c, 760, 1500, 60, seg(u, 0.4 * d, 0.6 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("الخيط قرب من سلك الكهربا", -1.0, px=88)
    elif i == 1: C("والخيط لمس السلك", 0.0, color=RED, px=104)
    elif i == 2: C("والكهربا نزلت لحد إيده", 0.0, color=RED, px=96)
    elif i == 3: C("الخيط المبلول بيوصل الكهربا", 0.0, color=YEL, px=84)
    elif i == 4: C("شرارة من غير ما الخيط يلمس", 0.0, color=YEL, px=86)
    elif i == 5: C("ابنك على الأرض… طريقها للأرض", 0.0, color=RED, px=82)
    elif i == 6: step(c, u, 1); C("مكان مفتوح… بعيد عن الأسلاك", 0.3, color=GREEN, px=82)
    elif i == 7: step(c, u, 2); C("علقت؟ سيب الخيط فورا", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("ما تشدهاش… كلم شركة الكهربا", 0.3, color=GREEN, px=82)
    elif i == 9: C("ما تستعملش خيط فيه سلك", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.5), "crackle", 0.08), (when(4, 0.2), "crackle", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s51", cfg=cfg)
