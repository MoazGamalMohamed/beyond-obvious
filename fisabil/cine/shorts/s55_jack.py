# -*- coding: utf-8 -*-
"""Physics of Danger daily short J55: under a car held up only by a jack. Over a tonne sits on one small point; on a
slope or soft ground the jack slips or sinks and the car drops in a fraction of a second. Rules: the jack is for lifting
only, axle stands on hard level ground, handbrake on and a chock behind the wheel, leave the jack under as a backup.
    python fisabil/cine/shorts/s55_jack.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s14_jumpstart import car_side
from s47_sleeve import lying

SCRIPT = os.path.join(HERE, "films", "shorts", "S55_car_jack.md")
PRE = "FS-P055"; SECTION = {3, 6, 10}
CX0, CSC = 600, 1.2                                          # car centre and scale
K = 1.16 * CSC                                               # car units -> px
FRONT = CX0 + 230 * K                                        # front wheel contact (the pivot when the rear lifts)
SILL = (CX0 - 200 * K, -58 * K)                              # rear lifting point (x, height above ground)


def garage(c, a=1.0, slope=0.0):
    dark(c)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-2000, FL, 3000, FL + 2000)); fill(c, g, (22, 22, 26), a)
    stroke(c, line((-2000, FL), (3000, FL)), DIM, 6, a, glow=0.3)
    for k in range(9): stroke(c, line((-200, 560 + k * 100), (W + 200, 560 + k * 100)), DIM, 2, 0.07 * a, glow=0, core=False)


def jack(c, x, top, a=1.0, lean=0.0, color=WHITE, sink=0.0):
    """Scissor jack standing on the floor at x, its saddle at height `top` (y); lean tilts it (degrees)."""
    c.save(); c.translate(x, FL + sink); c.rotate(lean)
    h = FL - top
    base = skia.Path(); base.addRect(skia.Rect.MakeLTRB(-70, -14, 70, 0)); fill(c, base, (50, 52, 64), a); stroke(c, base, color, 5, a, glow=0.5)
    p = skia.Path(); p.moveTo(0, -14); p.lineTo(-56, -14 - (h - 28) / 2); p.lineTo(0, -h + 14); p.lineTo(56, -14 - (h - 28) / 2); p.close()
    stroke(c, p, color, 7, a, glow=0.6)
    stroke(c, line((-80, -14 - (h - 28) / 2), (90, -14 - (h - 28) / 2)), ORANGE, 5, a, glow=0.6)
    sd = skia.Path(); sd.addRect(skia.Rect.MakeLTRB(-40, -h, 40, -h + 14)); fill(c, sd, (50, 52, 64), a); stroke(c, sd, color, 5, a, glow=0.5)
    c.restore()


def stand(c, x, top, a=1.0):
    """Axle stand: a wide tripod base with a post up to `top`."""
    p = skia.Path(); p.moveTo(x - 70, FL); p.lineTo(x - 14, top + 40); p.lineTo(x + 14, top + 40); p.lineTo(x + 70, FL)
    stroke(c, p, GREEN, 8, a, glow=0.8)
    stroke(c, line((x, top + 40), (x, top)), GREEN, 14, a, glow=0.8)
    stroke(c, line((x - 26, top), (x + 26, top)), GREEN, 8, a, glow=0.8)


def lifted_car(c, t, ang, a=1.0, lights=0.5):
    """The car with its rear raised by ang degrees about the front wheel contact."""
    c.save(); c.translate(FRONT, FL); c.rotate(ang); c.translate(-FRONT, -FL)
    car_side(c, CX0, FL, CSC, t, a=a, lights=lights)
    c.restore()


def sill_y(ang):
    """Screen y of the rear lifting point when the rear is raised by ang degrees."""
    dx = SILL[0] - FRONT; r = math.radians(ang)
    return FL + SILL[1] + dx * math.sin(r)


def under_man(c, t, a=1.0):
    """Mechanic lying on his back under the rear of the car, legs sticking out behind it."""
    hx = CX0 - 330 * K + 90
    c.save(); c.translate(hx, 0); c.scale(-1, 1); c.translate(-hx, 0); lying(c, hx, t, a=a, cover=0.0); c.restore()


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    ang = 7.0
    if i == 0:                                   # you jacked the car up and got under it
        k = smooth(seg(u, 0.0, 0.5 * d)); sl = smooth(seg(u, 0.45 * d, 0.95 * d))
        cam(c, 0.85, 540, 1200, t=t); garage(c)
        a_ = ang * k
        if sl > 0: under_man(c, t, a=sl)
        lifted_car(c, t, a_)
        jack(c, SILL[0], sill_y(a_))
        if sl < 0.98: man(c, lerp(120, 60, sl), t, facing=1, lean=30 * sl, a=1 - sl)
    elif i == 1:                                 # and the jack slipped, just a little
        k = seg(u, 0.35 * d, 0.5 * d)
        cam(c, 1.5, SILL[0] + 60, FL - 40, t=t, shake=1.2 * k * (1 - seg(u, 0.5 * d, 0.8 * d))); garage(c)
        under_man(c, t)
        a_ = ang - 0.8 * k
        lifted_car(c, t, a_)
        jack(c, SILL[0] + 18 * k, sill_y(a_), lean=8 * k)
        glow_blob(c, SILL[0], FL - 40, 180, RED, 0.5 * k)
    elif i == 2:                                 # and the car came down on you in under a second
        k = ein(seg(u, 0.05 * d, 0.3 * d))
        cam(c, 0.85, 540, 1200, t=t, shake=1.5 * seg(u, 0.3 * d, 0.35 * d) * (1 - seg(u, 0.35 * d, 0.6 * d))); garage(c)
        under_man(c, t)
        a_ = (ang - 0.8) * (1 - k)
        lifted_car(c, t, a_)
        jack(c, SILL[0] + 18 + 160 * k, FL - 20, lean=8 + 80 * k)
        glow_blob(c, 360, FL - 60, 300, RED, 0.6 * seg(u, 0.3 * d, 0.4 * d))
    elif i == 3:                                 # over a tonne, all of it held on a single point
        k = seg(u, 0.1 * d, 0.5 * d)
        cam(c, 0.85, 540, 1150, t=t); garage(c)
        lifted_car(c, t, ang, a=0.6); jack(c, SILL[0], sill_y(ang))
        arrow(c, CX0 - 40, 640, CX0 - 40, 640 + 300 * k, RED, 16, 1.0, head=40)
        text(c, "+١ طن", CX0 + 180, 720, 100, RED, seg(u, 0.2 * d, 0.4 * d), maxw=360)
        glow_blob(c, SILL[0], sill_y(ang) - 4, 90, RED, 0.8 * seg(u, 0.4 * d, 0.6 * d))
        stroke(c, circle(SILL[0], sill_y(ang) - 4, 40), RED, 6, seg(u, 0.4 * d, 0.6 * d), glow=1.2)
    elif i == 4:                                 # on sloping or soft ground the jack slips or sinks
        k = smooth(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        c.save(); c.translate(0, 950 - FL); c.translate(300, FL); c.rotate(-10); c.translate(-300, -FL)
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(40, FL, 560, FL + 30)); fill(c, g, (40, 40, 46)); stroke(c, g, DIM, 5)
        jack(c, 300 + 70 * k, FL - 260, lean=16 * k)
        stroke(c, line((170, FL - 260), (430, FL - 260 + 40 * k)), WHITE, 12, 1.0, glow=0.3)
        c.restore()
        c.save(); c.translate(400, 1500 - FL)
        sand = skia.Path(); sand.addRect(skia.Rect.MakeLTRB(160, FL, 600, FL + 120)); fill(c, sand, (120, 100, 60), 0.5); stroke(c, sand, (220, 190, 120), 5, 1.0, glow=0.5)
        jack(c, 380, FL - 260 + 80 * k, sink=80 * k, color=WHITE)
        stroke(c, line((250, FL - 260 + 80 * k), (510, FL - 260 + 80 * k)), WHITE, 12, 1.0, glow=0.3)
        c.restore()
    elif i == 5:                                 # a tonne coming down: no time to get out
        k = seg(u, 0.2 * d, 0.45 * d)
        cam(c, 0.85, 540, 1200, t=t); garage(c)
        under_man(c, t)
        lifted_car(c, t, ang * (1 - ein(k)), a=0.85)
        ring(c, 540, FL + 330, 110, k, None, RED)
    elif i == 6:                                 # one: the jack is only for lifting; never lie under a car on it
        k = smooth(seg(u, 0.0, 0.4 * d))
        cam(c, 0.85, 540, 1200, t=t); garage(c)
        lifted_car(c, t, ang * k); jack(c, SILL[0], sill_y(ang * k))
        arrow(c, SILL[0] - 120, FL - 60, SILL[0] - 120, FL - 260, GREEN, 10, seg(u, 0.0, 0.2 * d), head=26)
        under_man(c, t, a=0.35 * seg(u, 0.45 * d, 0.6 * d))
        xmark(c, 300, 900, 55, seg(u, 0.55 * d, 0.75 * d))
    elif i == 7:                                 # two: put steel stands under the car, on hard level ground
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 0.85, 540, 1200, t=t); garage(c)
        lifted_car(c, t, ang); jack(c, SILL[0], sill_y(ang))
        sx = SILL[0] + 70
        stand(c, lerp(sx - 300, sx, k), sill_y(ang) + 12 + 2, a=1.0)
        check(c, 560, 860, 50, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: handbrake on and a stone behind the wheel
        k = smooth(seg(u, 0.05 * d, 0.45 * d)); k2 = smooth(seg(u, 0.45 * d, 0.85 * d))
        cam(c, 0.85, 540, 1200, t=t); garage(c)
        lifted_car(c, t, ang); jack(c, SILL[0], sill_y(ang))
        wx = FRONT; r = 72 * K
        ch = skia.Path(); x0 = lerp(wx + 420, wx + r + 4, k2)
        ch.moveTo(x0, FL); ch.lineTo(x0 + 120, FL); ch.lineTo(x0, FL - 80); ch.close(); fill(c, ch, ORANGE, 0.5); stroke(c, ch, ORANGE, 6, 1.0, glow=1.0)
        px, py = 360, FL + 380                               # the handbrake lever, pulled up
        bs = skia.Path(); bs.addRoundRect(skia.Rect.MakeLTRB(px - 60, py - 30, px + 260, py + 20), 14, 14); fill(c, bs, (30, 32, 44)); stroke(c, bs, DIM, 5)
        an = math.radians(lerp(-8, -38, k)); L = 300
        ex, ey = px + L * math.cos(an), py + L * math.sin(an)
        stroke(c, line((px, py), (ex, ey)), GREEN, 22, 1.0, glow=0.8)
        gp = skia.Path(); gp.addCircle(ex, ey, 30); fill(c, gp, GREEN, 0.5); stroke(c, gp, GREEN, 6, 1.0, glow=1.0)
        c.drawCircle(px, py, 18, skia.Paint(AntiAlias=True, Color=col(WHITE)))
        check(c, wx + 60, 820, 40, seg(u, 0.85 * d, 0.97 * d))
    elif i == 9:                                 # and leave the jack under it too, as a backup
        cam(c, 0.85, 540, 1200, t=t); garage(c)
        under_man(c, t, a=seg(u, 0.4 * d, 0.6 * d))
        lifted_car(c, t, ang); jack(c, SILL[0], sill_y(ang), color=(lerp(255, 120, seg(u, 0.1 * d, 0.3 * d)), 255, lerp(255, 150, seg(u, 0.1 * d, 0.3 * d))))
        stand(c, SILL[0] + 70, sill_y(ang) + 14)
        check(c, 560, 860, 50, seg(u, 0.7 * d, 0.9 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("رفعت العربية بالكوريك… ودخلت تحتها", -1.0, px=78)
    elif i == 1: C("والكوريك اتزحلق حتة صغيرة", 0.0, color=RED, px=88)
    elif i == 2: C("نزلت عليك في أقل من ثانية", 0.0, color=RED, px=90)
    elif i == 3: C("أكتر من طن… على نقطة واحدة", 0.0, color=YEL, px=86)
    elif i == 4: C("أرض مايلة أو طرية… يتزحلق أو يغرز", 0.0, color=YEL, px=76)
    elif i == 5: C("ما فيش وقت تخرج", 0.0, color=RED, px=104)
    elif i == 6: step(c, u, 1); C("الكوريك للرفع بس", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("حوامل حديد على أرض مستوية", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("فرامل اليد… وحجر ورا العجل", 0.3, color=GREEN, px=86)
    elif i == 9: C("وسيب الكوريك تحت… احتياطي", 0.0, color=CYAN, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.4), "click", 0.08), (when(2, 0.3), "boom", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s55", cfg=cfg)
