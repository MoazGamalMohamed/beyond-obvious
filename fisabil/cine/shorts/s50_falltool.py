# -*- coding: utf-8 -*-
"""Physics of Danger daily short J50: a hammer falls from the 10th floor of a building site. Free fall: the speed grows by
about 10 m/s every second (g = 9.8 m/s^2); from ~30 m it lands in ~2.5 s at ~24 m/s (~85 km/h), like a car on the road -
enough to break a skull. Rules: keep out from under scaffolds, hard hat on site, tie tools up there, throw nothing down.
    python fisabil/cine/shorts/s50_falltool.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s14_jumpstart import car_side

SCRIPT = os.path.join(HERE, "films", "shorts", "S50_falling_tool.md")
PRE = "FS-P050"; SECTION = {3, 6, 10}
FLH = 320                                                   # one storey in px (about 3 m)
MS = 1.4                                                    # people on the site drawn at this scale
PXM = FLH / 3.0
TOP = FL - 10 * FLH                                         # the 10th-floor slab
BX0, BX1 = 120, 700                                         # building frame
G_PX = 9.8 * PXM                                            # g in px / s^2
T_FALL = math.sqrt(2 * 10 * 3.0 / 9.8)                      # ~2.47 s from 30 m


def site(c, a=1.0, scaf=1.0):
    """Building under construction: bare slabs + columns, scaffold in front of it, the pavement in front."""
    dark(c); floor(c, FL, a)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-3000, FL, 4000, FL + 3000)); fill(c, g, (16, 17, 22), a)
    stroke(c, line((-3000, FL), (4000, FL)), DIM, 5, a, glow=0.3)
    for k in range(1, 11):
        y = FL - k * FLH
        stroke(c, line((BX0 - 20, y), (BX1 + 20, y)), WHITE, 10, a, glow=0.5)
    for x in (BX0, (BX0 + BX1) / 2, BX1): stroke(c, line((x, FL), (x, TOP)), DIM, 10, a, glow=0.2)
    if scaf > 0:
        for x in (BX1 + 40, BX1 + 140):
            stroke(c, line((x, FL), (x, TOP - 40)), ORANGE, 6, a * scaf, glow=0.6)
        for k in range(0, 11):
            y = FL - k * FLH - 40
            stroke(c, line((BX1 + 30, y), (BX1 + 150, y)), ORANGE, 5, a * scaf, glow=0.4)
            if k < 10: stroke(c, line((BX1 + 40, y), (BX1 + 140, y - FLH)), ORANGE, 3, 0.5 * a * scaf, glow=0.2)


def hammer(c, x, y, ang=0.0, s=1.0, a=1.0, color=WHITE):
    """Claw hammer, centre of mass (the head) at (x, y), handle along +x after rotating by ang degrees."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    stroke(c, line((0, 0), (110, 0)), ORANGE, 14, a, glow=0.4)
    hd = skia.Path(); hd.addRoundRect(skia.Rect.MakeLTRB(-14, -34, 16, 30), 6, 6); fill(c, hd, (60, 62, 74), a); stroke(c, hd, color, 6, a, glow=0.8)
    stroke(c, line((-2, 30), (-26, 46)), color, 6, a, glow=0.5)
    c.restore()


def hat(c, x, y, r, a=1.0):
    """Hard hat sitting on a head of radius r centred at (x, y)."""
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r * 1.05, y - r * 1.25, x + r * 1.05, y + r * 0.6), 180, 180); p.close()
    fill(c, p, YEL, 0.85 * a); stroke(c, p, YEL, 6, a, glow=1.0)
    stroke(c, line((x - r * 1.35, y - r * 0.32), (x + r * 1.35, y - r * 0.32)), YEL, 10, a, glow=0.8)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # walking past a building going up
        k = seg(u, 0.0, d)
        cam(c, lerp(0.30, 0.33, k), 640, -150, t=t); site(c)
        man(c, lerp(1300, 900, k), t, s=MS, facing=-1, walk=1.2, gaze=0.0)
    elif i == 1:                                 # a hammer slips off the 10th floor
        k = smooth(seg(u, 0.1 * d, 0.5 * d)); tt = max(0.0, u - 0.5 * d)
        cam(c, 1.3, 760, TOP + 120 + 40 * smooth(seg(u, 0.5 * d, d)), t=t); site(c)
        hx = lerp(BX1 - 60, BX1 + 70, k); hy = TOP - 18 + 0.5 * G_PX * tt * tt
        hammer(c, hx, hy, ang=-10 + 200 * max(0.0, k - 0.8) + 90 * tt)
        if tt > 0: arrow(c, hx + 90, hy - 40, hx + 90, hy + 60 + 60 * tt, RED, 7, 1.0, head=20)
    elif i == 2:                                 # it reaches your head in under three seconds
        hx = BX1 + 70; head = FL - (LEG + 205) * MS; stop = head - 90
        tf = math.sqrt(2 * (stop - TOP) / G_PX)
        k = seg(u, 0.0, 0.85 * d); tt = tf * k
        hy = TOP + 0.5 * G_PX * tt * tt
        cam(c, 0.9, 720, clamp(hy + 300, TOP + 900, FL - 700), t=t, shake=0.8 * seg(u, 0.85 * d, 0.95 * d)); site(c)
        man(c, hx + 10, t, s=MS, facing=-1, walk=1.2 * (1 - k), fear=k)
        hammer(c, hx, min(hy, stop), ang=90 + 300 * tt, a=1.0)
        glow_blob(c, hx, head, 260, RED, 0.6 * seg(u, 0.85 * d, 0.9 * d) * (1 - seg(u, 0.95 * d, d)))
    elif i == 3:                                 # every second it falls, its speed grows by about 10 m/s
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        x0 = 380
        for n in range(4):
            a_ = seg(u, (0.05 + 0.22 * n) * d, (0.12 + 0.22 * n) * d)
            y = 600 + 110 * n * n                                  # strobe positions, 1 s apart (fall ~ n^2)
            hammer(c, x0, y, ang=90, s=1.1, a=a_ * (0.45 + 0.55 * (n == 3)))
            if n: arrow(c, x0 + 200, y - 40, x0 + 200, y - 40 + 90 * n, RED, 10, a_, head=24)
            if n: text(c, ar_num(10 * n), x0 + 380, y + 6, 96, RED, a_, maxw=240)
            text(c, ar_num(n), x0 - 200, y + 6, 80, DIM, a_, maxw=200)
    elif i == 4:                                 # so it lands at the speed of a car on the road
        k = seg(u, 0.1 * d, 0.5 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        hammer(c, 860, 700 + 30 * math.sin(t * 3), ang=90, s=1.0)
        arrow(c, 860, 820, 860, 820 + 380 * k, RED, 12, 1.0, head=30)
        stroke(c, line((-100, 1560), (W + 100, 1560)), DIM, 5, 1.0, glow=0.3)
        car_side(c, 260, 1560, 0.5, t)
        arrow(c, 200, 1250, 200 + 380 * k, 1250, RED, 12, 1.0, head=30)
        text(c, "=", 720, 1080, 140, YEL, seg(u, 0.5 * d, 0.65 * d), maxw=200)
    elif i == 5:                                 # that blow can break the skull
        k = seg(u, 0.1 * d, 0.45 * d)
        cam(c, 1.0, CX, 1100, t=t, shake=1.2 * seg(u, 0.45 * d, 0.5 * d) * (1 - seg(u, 0.5 * d, 0.7 * d))); dark(c)
        hx, hy = CX, 1180
        c.drawCircle(hx, hy, 230, skia.Paint(AntiAlias=True, Color=col((245, 240, 232))))
        stroke(c, circle(hx, hy, 230), WHITE, 8, 1.0, glow=0.5)
        for ex in (-80, 80): c.drawCircle(hx + ex, hy + 20, 20, skia.Paint(AntiAlias=True, Color=col((20, 20, 28))))
        hammer(c, hx + 20, lerp(500, hy - 280, ein(k)), ang=90 + 20 * (1 - k), s=1.6)
        cr = seg(u, 0.45 * d, 0.65 * d)
        if cr > 0:
            p = skia.Path(); p.moveTo(hx + 20, hy - 230)
            for j, (dx, dy) in enumerate(((-30, 50), (25, 90), (-20, 140), (30, 190))): p.lineTo(hx + 20 + dx * cr, hy - 230 + dy * cr)
            stroke(c, p, RED, 9, 1.0, glow=1.3)
            glow_blob(c, hx + 20, hy - 200, 180, RED, 0.5 * cr)
    elif i == 6:                                 # one: stay out from under the scaffold, walk on the other side
        k = smooth(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        bl = skia.Path(); bl.addRect(skia.Rect.MakeLTRB(-50, 600, 360, 1700)); fill(c, bl, (18, 19, 26)); stroke(c, bl, WHITE, 6)
        zone = skia.Path(); zone.addRect(skia.Rect.MakeLTRB(360, 600, 520, 1700)); fill(c, zone, RED, 0.14); stroke(c, zone, RED, 5, 1.0, glow=0.8)
        for y in range(620, 1700, 90): stroke(c, line((365, y + 60), (515, y)), ORANGE, 4, 0.7, glow=0.4)
        rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(520, 600, 860, 1700)); fill(c, rd, (30, 30, 34))
        for y in range(620, 1700, 140): stroke(c, line((690, y), (690, y + 70)), DIM, 6, 0.8, glow=0)
        sw = skia.Path(); sw.addRect(skia.Rect.MakeLTRB(860, 600, 1130, 1700)); fill(c, sw, GREEN, 0.12); stroke(c, sw, GREEN, 5, 1.0, glow=0.8)
        p = skia.Path(); p.moveTo(440, 1650); p.cubicTo(440, 1450, 990, 1500, 990, 1250); p.lineTo(990, 700)
        stroke(c, p, GREEN, 8, 1.0, glow=1.0, dash=(30, 22), trim=(0, k))
        m = skia.PathMeasure(p, False); pos, _ = m.getPosTan(m.getLength() * k)
        c.drawCircle(pos.x(), pos.y(), 34, skia.Paint(AntiAlias=True, Color=col(WHITE)))
        xmark(c, 440, 1120, 50, seg(u, 0.05 * d, 0.2 * d))
        check(c, 990, 1560, 50, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: on a site, the hard hat is always on your head
        k = smooth(seg(u, 0.1 * d, 0.55 * d))
        cam(c, 1.8, 520, 1060, t=t); site(c, scaf=0.6)
        x = 520; hp = hip(x)
        man(c, x, t, facing=1, gaze=0.2)
        hx, hy = point(hp, PS, 1, 0, 0, -205)
        hat(c, hx, hy + 45 - 160 * (1 - k), 80)
        check(c, 720, 870, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: up there, tie your tools, throw nothing down
        k = seg(u, 0.15 * d, 0.55 * d)
        cam(c, 1.1, 640, TOP - 260, t=t); site(c)
        wx = BX1 - 170; hp = hip(wx, y=TOP)
        man(c, wx, t, y=TOP, facing=1, lean=10, gaze=0.8, hands=(None, point(hp, PS, 1, 10, 40, -80)))
        hat(c, *point(hp, PS, 1, 10, 0, -205), 80)
        belt = point(hp, PS, 1, 0, 10, -10)
        drop = 300 * ein(min(1.0, k * 1.6)); sw = math.sin((u - 0.5 * d) * 4) * 30 * seg(u, 0.5 * d, 0.6 * d) * (1 - seg(u, 0.6 * d, d))
        hx, hy = BX1 + 50 + sw, TOP - 10 + drop
        p = skia.Path(); p.moveTo(*belt); an = -90 * min(1.0, drop / 60); hb = (hx + 105 * math.cos(math.radians(an)), hy + 105 * math.sin(math.radians(an)))   # tied at the handle, head hangs down
        p.quadTo(BX1 + 30, belt[1] + 30, *hb)
        stroke(c, p, CYAN, 5, 1.0, glow=1.0)
        hammer(c, hx, hy, ang=an)
        check(c, BX1 + 240, TOP - 220, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # and never throw anything from a window onto the street
        k = seg(u, 0.1 * d, 0.5 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        w_ = skia.Path(); w_.addRect(skia.Rect.MakeLTRB(200, 700, 620, 1200)); fill(c, w_, (18, 19, 26)); stroke(c, w_, WHITE, 8)
        stroke(c, line((410, 700), (410, 1200)), WHITE, 5, 1.0, glow=0.3)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(416, 0, W, H)); forearm(c, (300, 1040), (700, 980 - 60 * k), 1.0); c.restore()
        bx = 760 + 200 * k; by = 940 + 600 * k * k
        bag = skia.Path(); bag.addRoundRect(skia.Rect.MakeLTRB(bx - 50, by - 50, bx + 50, by + 50), 16, 16); fill(c, bag, (40, 42, 54)); stroke(c, bag, DIM, 5)
        stroke(c, line((-100, 1720), (W + 100, 1720)), DIM, 5, 1.0, glow=0.3)
        xmark(c, 410, 1440, 60, seg(u, 0.55 * d, 0.75 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i in (2, 7):                              # keep the caption band clean over the busy site
        for j in range(12):
            c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 300 + 22 * j), skia.Paint(Color=col(BG, 0.32)))
    if i == 2:
        hd = FL - (LEG + 205) * MS - 90; tf = math.sqrt(2 * (hd - TOP) / G_PX); tt = tf * seg(u, 0.0, 0.85 * d)
        ring(c, 860, 720, 110, tt / 3.0, ar_num(min(3, int(tt) + 1)), RED, px=80)
    if i == 0: C("ماشي جنب عمارة بتتبني", -1.0, px=96)
    elif i == 1: C("شاكوش وقع من الدور العاشر", 0.0, color=RED, px=88)
    elif i == 2: C("وصل لراسك في أقل من ٣ ثواني", 0.0, color=RED, px=84)
    elif i == 3: C("كل ثانية… ١٠ متر في الثانية زيادة", 0.0, color=YEL, px=76)
    elif i == 4: C("بسرعة عربية في الطريق", 0.0, color=YEL, px=96)
    elif i == 5: C("ممكن تكسر الجمجمة", 0.0, color=RED, px=104)
    elif i == 6: step(c, u, 1); C("ابعد عن تحت السقالات", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("الخوذة على راسك دايما", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("اربط عدتك… وما ترميش حاجة", 0.3, color=GREEN, px=86)
    elif i == 9: C("عمرك ما ترمي حاجة من الشباك", 0.0, color=CYAN, px=84)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.86), "boom", 0.10), (when(5, 0.45), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s50", cfg=cfg)
