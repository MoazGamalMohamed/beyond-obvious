# -*- coding: utf-8 -*-
"""Physics of Danger daily short J102: a small extinguisher runs out in about ten seconds. A fire needs fuel, heat
and air (the fire triangle); the flame on top is not the problem, the burning fuel underneath feeds it, so the agent
must go on the base of the fire. P.A.S.S.: pull the pin, aim the hose low, squeeze, sweep side to side at the base;
keep the exit behind you and leave if the fire grows (NFPA 10 / US Fire Administration extinguisher guidance).
    python fisabil/cine/shorts/s102_extinguisher.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S102_extinguisher.md")
PRE = "FS-P102"; SECTION = {3, 6, 10}
BX = 720                                                   # the burning bin


def ext(c, x, y, a=1.0, ang=0.0, pin=1.0, gauge=1.0, s=1.0):
    """Extinguisher held with its body centre at (x, y)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-45, -110, 45, 130), 30, 30); fill(c, b, (200, 40, 40), a); stroke(c, b, WHITE, 4, a, glow=0.4)
    stroke(c, line((0, -110), (0, -150)), WHITE, 12, a); stroke(c, line((-40, -160), (40, -150)), WHITE, 10, a)
    g = circle(0, -60, 22); fill(c, g, WHITE, a)
    an = math.radians(lerp(200, 340, gauge)); stroke(c, line((0, -60), (16 * math.cos(an), -60 + 16 * math.sin(an))), RED if gauge < 0.25 else GREEN, 4, a, glow=0)
    if pin > 0: stroke(c, circle(-30 - 40 * (1 - pin), -150, 14), YEL, 4, a * min(1, pin * 3), glow=0.6)
    c.restore()


def bin_fire(c, t, h=1.0, a=1.0, fuel_glow=0.0):
    p = skia.Path(); p.moveTo(BX - 110, FL - 240); p.lineTo(BX + 110, FL - 240); p.lineTo(BX + 85, FL); p.lineTo(BX - 85, FL); p.close()
    fill(c, p, (40, 40, 50), a); stroke(c, p, WHITE, 5, a, glow=0.3)
    if fuel_glow > 0: glow_blob(c, BX, FL - 240, 130, ORANGE, 0.6 * fuel_glow)
    if h > 0:
        for dx, sc in ((-50, 0.8), (0, 1.0), (50, 0.75)): flame(c, BX + dx, FL - 230, 330 * h * sc, t + dx, a)


def spray(c, p0, p1, t, a=1.0, w=60):
    for j in range(14):
        ph = (t * 3 + j / 14) % 1.0
        x = lerp(p0[0], p1[0], ph); y = lerp(p0[1], p1[1], ph)
        glow_blob(c, x + 10 * math.sin(j * 3), y + 10 * math.cos(j * 2), 20 + w * ph, WHITE, 0.4 * a * (1 - ph * 0.5))


def holder(c, t, x=300, aim=(BX, FL - 400), fire_a=1.0, gauge=1.0, **kw):
    hp_ = hip(x)
    nz = mix(point(hp_, PS, 1, 0, 60, -95), aim, 0.0)
    ex = point(hp_, PS, 1, 0, 40, -45)
    man(c, x, t, facing=1, hands=((ex[0] + 20, ex[1] - 60), (ex[0] + 70, ex[1] - 80)), **kw)
    ext(c, ex[0] + 30, ex[1] + 40, gauge=gauge, pin=0.0, s=0.9)
    hs = (ex[0] + 70, ex[1] - 80)
    stroke(c, line((ex[0] + 30, ex[1] - 80), hs), (30, 30, 30), 12, 1.0, glow=0)
    return hs


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a small fire, and you grabbed the extinguisher
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        bin_fire(c, t, 0.7)
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        man(c, lerp(100, 300, k), t, facing=1, walk=1.0 if 0 < k < 1 else 0.0, hands=(None, (lerp(100, 300, k) + 60, FL - 260)))
        ext(c, lerp(100, 300, k) + 70, FL - 200, pin=1.0, s=0.9)
    elif i == 1:                                 # you sprayed the fire from the top... and the extinguisher ran out
        k = seg(u, 0.0, 0.85 * d)
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        bin_fire(c, t, 0.9)
        hs = holder(c, t, gauge=1 - k, fear=seg(k, 0.7, 1.0))
        if k < 0.95: spray(c, hs, (BX, FL - 560), t, 1.0)
    elif i == 2:                                 # a small extinguisher runs out in about ten seconds only
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        ext(c, 330, 1250, s=2.0, gauge=1 - seg(u, 0.1 * d, 0.9 * d), pin=0.0)
        ring(c, 760, 1200, 180, seg(u, 0.1 * d, 0.9 * d), "١٠ ثواني", RED, 1.0, px=60)
    elif i == 3:                                 # a fire needs fuel, heat and air to live
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        A, B, Cc = (CX, 760), (CX - 360, 1420), (CX + 360, 1420)
        k = seg(u, 0.0, 0.9 * d)
        for j, (p, q, nm, colr, lp) in enumerate(((B, Cc, "وقود", ORANGE, (CX, 1520)), (A, B, "حرارة", RED, (CX - 300, 1040)), (A, Cc, "هوا", CYAN, (CX + 300, 1040)))):
            aj = seg(k, j / 3, j / 3 + 0.25)
            stroke(c, line(p, mix(p, q, aj)), colr, 14, 1.0, glow=1.0)
            label(c, nm, lp[0], lp[1], 76, colr, aj)
        flame(c, CX, 1330, 300, t, seg(k, 0.8, 1.0))
    elif i == 4:                                 # the flame on top isn't the problem; the fuel underneath feeds it
        cam(c, 1.25, BX - 120, FL - 330, t=t); dark(c); floor(c, FL)
        bin_fire(c, t, 0.9, fuel_glow=0.8 + 0.2 * math.sin(t * 5))
        label(c, "الوقود", BX - 290, FL - 140, 62, ORANGE, seg(u, 0.3 * d, 0.5 * d))
        arrow(c, BX - 190, FL - 190, BX - 110, FL - 230, ORANGE, 6, seg(u, 0.3 * d, 0.5 * d), head=18)
        xmark(c, BX + 200, FL - 520, 40, seg(u, 0.1 * d, 0.3 * d), 1.0, w=10)
    elif i == 5:                                 # so spray what is burning, not the flames
        k = seg(u, 0.2 * d, 0.95 * d)
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        bin_fire(c, t, 0.9 * (1 - 0.8 * k))
        hs = holder(c, t)
        spray(c, hs, (BX - 40, FL - 250), t, 1.0)
        check(c, 860, 860, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 6:                                 # one: pull the pin, point the hose down
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.45 * d)); k2 = smooth(seg(u, 0.5 * d, 0.85 * d))
        ext(c, CX - 60, 1250, s=2.3, pin=1 - k)
        label(c, "المسمار", CX - 330, 820, 62, YEL, seg(u, 0.1 * d, 0.3 * d))
        hp = skia.Path(); hp.moveTo(CX - 60, 900); hp.quadTo(CX + 250, lerp(820, 900, k2), CX + 300, lerp(840, 1150, k2))
        stroke(c, hp, (40, 40, 44), 18, 1.0, glow=0); stroke(c, hp, WHITE, 3, 1.0, glow=0.3)
        arrow(c, CX + 300, lerp(840, 1150, k2), CX + 300, lerp(840, 1150, k2) + 80, GREEN, 8, k2, head=24)
        label(c, "الخرطوم", CX + 300, 760, 62, WHITE, seg(u, 0.5 * d, 0.7 * d))
    elif i == 7:                                 # two: squeeze, and sweep left and right on the base of the fire
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        bin_fire(c, t, 0.9 * (1 - k))
        hs = holder(c, t)
        sw = 70 * math.sin(t * 5)
        spray(c, hs, (BX + sw, FL - 240), t, 1.0)
        arrow(c, BX - 120, FL + 80, BX + 120, FL + 80, GREEN, 8, 1.0, head=22); arrow(c, BX + 120, FL + 80, BX - 120, FL + 80, GREEN, 8, 1.0, head=22)
    elif i == 8:                                 # three: keep the door behind you; if the fire grows, get out
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(20, FL - 640, 220, FL)); fill(c, dr, (20, 40, 30), 1.0); stroke(c, dr, GREEN, 7, 1.0, glow=0.9)
        g = seg(u, 0.35 * d, 0.6 * d)
        bin_fire(c, t, 0.7 + 0.8 * g)
        k = smooth(seg(u, 0.55 * d, 0.95 * d))
        man(c, lerp(380, 120, k), t, facing=1 if k < 0.05 else -1, walk=1.0 if 0.05 < k < 0.98 else 0.0)
        arrow(c, 340, FL - 700, 140, FL - 700, GREEN, 10, seg(u, 0.1 * d, 0.3 * d), head=30)
    elif i == 9:                                 # ten seconds... aim well
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.1 * d, 0.9 * d)
        bin_fire(c, t, 0.9 * (1 - k))
        hs = holder(c, t, gauge=1 - k)
        spray(c, hs, (BX, FL - 240), t, 1.0)
        ring(c, 860, 820, 90, k, "١٠", YEL, 1.0, px=54)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("حريقة صغيرة… ومسكت الطفاية", -1.0, px=86)
    elif i == 1: C("رشيت من فوق… والطفاية خلصت", 0.0, color=RED, px=82)
    elif i == 2: C("بتخلص في حوالي عشر ثواني", 0.0, color=RED, px=86)
    elif i == 3: C("وقود وحرارة وهوا", 0.0, color=YEL, px=104)
    elif i == 4: C("الوقود اللي تحت بيغذيها", 0.0, color=ORANGE, px=90)
    elif i == 5: C("رش على الحاجة اللي بتولع", 0.0, color=GREEN, px=88)
    elif i == 6: step(c, u, 1); C("اسحب المسمار… ووجه لتحت", 0.3, color=GREEN, px=86)
    elif i == 7: step(c, u, 2); C("حرك يمين وشمال على القاعدة", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 3); C("الباب وراك… ولو كبرت اطلع", 0.3, color=GREEN, px=82)
    elif i == 9: C("عشر ثواني… وجه كويس", 0.0, color=YEL, px=96)


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.85), "drop", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s102", cfg=cfg)
