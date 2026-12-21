# -*- coding: utf-8 -*-
"""Physics of Danger daily short J104: children's fingers in the hinge-side gap of a door. A door is a lever with the
hinge as its pivot; you push at the handle far from the hinge, so the gap next to the hinge closes with a force many
times the push of your hand (torque balance: F_gap x r_gap = F_hand x r_handle), more than small fingers can take.
Fit a hinge-side guard, use a door stop so wind can't slam it, teach children to keep fingers away from the gap
(RoSPA / child-safety guidance on finger-trap injuries).
    python fisabil/cine/shorts/s104_door_hinge.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S104_door_hinge.md")
PRE = "FS-P104"; SECTION = {3, 6, 10}
HXd, DTOP, DW = 430, 840, 400                              # hinge line x, door top, door width (front view)
PV = (220, 1250); LEN = 700                                # top-view pivot and door length


def doorway(c, t, open_deg=60.0, a=1.0, guard=0.0):
    dark(c); floor(c, FL)
    fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(HXd - 30, DTOP - 30, HXd + DW + 30, FL)); stroke(c, fr, WHITE, 8, a, glow=0.4)
    k = math.cos(math.radians(open_deg))
    gap = 12 + 46 * math.sin(math.radians(open_deg))
    r = skia.Rect.MakeLTRB(HXd + gap, DTOP, HXd + gap + DW * k, FL)
    p = skia.Path(); p.addRect(r); fill(c, p, (60, 52, 46), a); stroke(c, p, ORANGE, 6, a, glow=0.5)
    gp_ = skia.Path(); gp_.addRect(skia.Rect.MakeLTRB(HXd, DTOP, HXd + gap, FL)); fill(c, gp_, (4, 4, 6), a); stroke(c, gp_, RED, 3, 0.5 * a * min(1, open_deg / 20), glow=0.6)
    fill(c, circle(r.right() - 34, DTOP + (FL - DTOP) * 0.52, 13), YEL, a)
    for y in (DTOP + 120, FL - 160): fill(c, circle(HXd + gap / 2, y + 30, 10), WHITE, a)
    if guard > 0:
        gp = skia.Path(); gp.addRoundRect(skia.Rect.MakeLTRB(HXd - 24, DTOP, HXd + gap + 24, FL), 12, 12); fill(c, gp, GREEN, 0.35 * guard * a); stroke(c, gp, GREEN, 6, guard * a, glow=0.9)
    return gap


def topview(c, ang, t, a=1.0, hand=0.0, gapf=0.0):
    dark(c)
    stroke(c, line((-200, PV[1]), (PV[0] - 20, PV[1])), WHITE, 18, a, glow=0.3)
    e = (PV[0] + LEN * math.cos(math.radians(-ang)), PV[1] + LEN * math.sin(math.radians(-ang)))
    stroke(c, line(PV, e), ORANGE, 26, a, glow=0.6)
    fill(c, circle(PV[0], PV[1], 26), WHITE, a); stroke(c, circle(PV[0], PV[1], 40), YEL, 6, a, glow=1.0)
    return e


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your child put his fingers in the gap on the hinge side of the door
        cam(c, 1.0, CX, 1180, t=t); gap = doorway(c, t, 60)
        kid(c, (HXd - 110, FL - 57 * KS), KS, t, f=1, hands=(None, (HXd + gap / 2, FL - 260)), gaze=0.6)
    elif i == 1:                                 # and the wind slammed the door shut at once
        k = ein(seg(u, 0.2 * d, 0.6 * d))
        cam(c, 1.0, CX, 1180, t=t, shake=8 * seg(u, 0.58 * d, 0.62 * d)); gap = doorway(c, t, lerp(60, 0, k))
        for j in range(4):
            q = (t * 2 + j / 4) % 1.0
            arrow(c, 1100 - 300 * q, 900 + 120 * j, 1000 - 300 * q, 900 + 120 * j, CYAN, 5, 0.6 * (1 - q), head=16)
        kid(c, (HXd - 110, FL - 57 * KS), KS, t, f=1, hands=(None, (HXd + gap / 2, FL - 260)), gaze=0.6, fear=seg(k, 0.9, 1.0))
        if k > 0.98: glow_blob(c, HXd + 10, FL - 260, 120, RED, 0.7)
    elif i == 2:                                 # the door is like a lever, and the hinge is the pivot
        k = math.sin(t * 1.5) * 0.5 + 0.5
        cam(c, 1.0, CX, 1150, t=t); topview(c, lerp(10, 60, k), t)
        label(c, "المفصلة", PV[0], PV[1] + 110, 64, YEL, seg(u, 0.1 * d, 0.3 * d))
        label(c, "نقطة الارتكاز", PV[0] + 120, PV[1] + 200, 56, YEL, seg(u, 0.45 * d, 0.65 * d))
        label(c, "العتلة", 700, 1450, 64, ORANGE, seg(u, 0.25 * d, 0.45 * d))
    elif i == 3:                                 # you push from the handle, far from the hinge
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); e = topview(c, lerp(32, 14, k), t)
        arrow(c, e[0] + 60, e[1] - 160, e[0] + 10, e[1] - 30, GREEN, 10, 1.0, head=28)
        label(c, "الأوكرة", e[0], e[1] - 220, 60, GREEN, 1.0)
        stroke(c, line((PV[0], PV[1] + 80), (e[0], e[1] + 80)), WHITE, 4, 0.5, glow=0, dash=(16, 12))
    elif i == 4:                                 # so the gap by the hinge closes with many times the force of your hand
        cam(c, 1.0, CX, 1150, t=t); e = topview(c, 12, t)
        arrow(c, e[0] + 30, e[1] - 110, e[0] + 10, e[1] - 30, GREEN, 8, 1.0, head=22)
        g = (PV[0] + 60, PV[1] - 14)
        k = smooth(seg(u, 0.25 * d, 0.7 * d))
        for j in range(3):
            arrow(c, g[0] - 50 + 50 * j, g[1] - 140 - 200 * k, g[0] - 50 + 50 * j, g[1] - 30, RED, 12 + 6 * k, 1.0, head=34)
        glow_blob(c, g[0], g[1], 120 + 60 * k, RED, 0.5 * k)
    elif i == 5:                                 # and small fingers can't take that force
        cam(c, 1.5, HXd + 60, FL - 150, t=t); gap = doorway(c, t, 3)
        for j in range(3):
            f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(HXd - 90, FL - 300 + 26 * j, HXd + 24, FL - 280 + 26 * j), 10, 10); fill(c, f, WHITE, 1.0)
        glow_blob(c, HXd + 10, FL - 270, 120, RED, 0.6 + 0.2 * math.sin(t * 6))
    elif i == 6:                                 # one: fit a cover on the gap by the hinge
        cam(c, 1.0, CX, 1180, t=t); doorway(c, t, 50, guard=smooth(seg(u, 0.15 * d, 0.55 * d)))
        check(c, 990, 1050, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: put a door stop so the wind doesn't shut it
        cam(c, 1.0, CX, 1180, t=t); doorway(c, t, 60 - 3 * math.sin(t * 6))
        k = smooth(seg(u, 0.1 * d, 0.4 * d))
        w = skia.Path(); x0 = lerp(1100, HXd + 230, k); w.moveTo(x0, FL); w.lineTo(x0 + 110, FL); w.lineTo(x0, FL - 50); w.close(); fill(c, w, GREEN, 1.0)
        for j in range(4):
            q = (t * 2 + j / 4) % 1.0
            arrow(c, 1100 - 300 * q, 900 + 120 * j, 1000 - 300 * q, 900 + 120 * j, CYAN, 5, 0.6 * (1 - q), head=16)
        check(c, 990, 1050, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: teach your child: fingers away from the door gap
        cam(c, 1.0, CX, 1180, t=t); doorway(c, t, 60)
        kid(c, (HXd - 120, FL - 57 * KS), KS, t, f=1, gaze=-0.4, hands=(None, None))
        man(c, 180, t, facing=1, gaze=-0.3, hands=(None, at(180, 1, 90, -150)))
        check(c, 990, 1050, 40, seg(u, 0.5 * d, 0.7 * d))
    elif i == 9:                                 # the smallest gap... holds the biggest force
        cam(c, lerp(1.0, 1.8, smooth(seg(u, 0.0, d))), PV[0] + 60, PV[1], t=t); topview(c, 8, t)
        glow_blob(c, PV[0] + 60, PV[1] - 14, 140, RED, 0.6 + 0.2 * math.sin(t * 5))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("صوابعه في فتحة مفصلة الباب", -1.0, px=86)
    elif i == 1: C("والهوا قفل الباب مرة واحدة", 0.0, color=RED, px=86)
    elif i == 2: C("الباب زي العتلة", 0.0, color=YEL, px=104)
    elif i == 3: C("بتزق من الأوكرة… بعيد", 0.0, color=GREEN, px=92)
    elif i == 4: C("بتقفل بقوة أضعاف قوة إيدك", 0.0, color=RED, px=84)
    elif i == 5: C("الصوابع الصغيرة ما تستحملش", 0.0, color=RED, px=84)
    elif i == 6: step(c, u, 1); C("ركب غطا للفتحة", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("حط مسكة للباب", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("الصوابع بعيد عن فتحة الباب", 0.3, color=GREEN, px=84)
    elif i == 9: C("أصغر فتحة… فيها أكبر قوة", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.55), "drop", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s104", cfg=cfg)
