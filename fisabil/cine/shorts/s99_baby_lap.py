# -*- coding: utf-8 -*-
"""Physics of Danger daily short J99: a baby held on the lap in the front seat. In a crash the car stops almost at
once but the passenger and the baby keep moving; at 50 km/h a 10 kg baby pulls like about 300 kg (a crash
deceleration of roughly 30 g), a force no arms can hold, and the adult's own body is thrown onto the baby.
A child car seat on every trip, rear-facing for a baby, never on a lap in a moving car (WHO / NHTSA child
passenger safety; AAP car-seat guidance).
    python fisabil/cine/shorts/s99_baby_lap.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403
from rig import baby

SCRIPT = os.path.join(HERE, "films", "shorts", "S99_baby_lap.md")
PRE = "FS-P099"; SECTION = {3, 6, 10}
SX, SYt = 380, 1270                                        # seat front edge, seat height
BBS = 1.9                                                  # baby scale


def cabin(c, t, run=1.0, a=1.0, dash=True, seat_=True):
    dark(c)
    for j in range(8):
        q = (t * 1.6 * run + j / 8) % 1.0
        stroke(c, line((lerp(1300, -300, q), 760 + 30 * j), (lerp(1300, -300, q) + 160, 760 + 30 * j)), WHITE, 3, 0.18 * run * a, glow=0)
    sh = skia.Path(); sh.moveTo(-100, 760); sh.lineTo(980, 760); sh.lineTo(1100, 1050); sh.lineTo(1100, 1700); sh.lineTo(-100, 1700); sh.close()
    stroke(c, sh, WHITE, 6, 0.6 * a, glow=0.3)
    if not seat_: seat_end(c, a); return
    seat = skia.Path(); seat.moveTo(SX - 260, SYt); seat.lineTo(SX, SYt); seat.lineTo(SX, SYt + 60); seat.lineTo(SX - 260, SYt + 60); seat.close()
    fill(c, seat, (50, 44, 60), a); stroke(c, seat, ORANGE, 5, a, glow=0.5)
    bk = skia.Path(); bk.moveTo(SX - 260, SYt); bk.lineTo(SX - 300, SYt - 520); bk.lineTo(SX - 220, SYt - 520); bk.lineTo(SX - 190, SYt); bk.close()
    fill(c, bk, (50, 44, 60), a); stroke(c, bk, ORANGE, 5, a, glow=0.5)
    if dash:
        d = skia.Path(); d.moveTo(800, 1100); d.lineTo(1100, 980); d.lineTo(1100, 1260); d.lineTo(820, 1260); d.close()
        fill(c, d, (36, 40, 52), a); stroke(c, d, WHITE, 5, a, glow=0.3)
    stroke(c, line((-100, 1700), (1100, 1700)), WHITE, 6, 0.6 * a, glow=0.3)


def parent(c, t, lean=0.0, hands=(None, None), fear=0.0, dx=0.0, **kw):
    hp_ = (SX - 120 + dx, SYt - 10)
    figure(c, hp_, PS, t, 1.0, facing=1, lean=lean, feet=((SX + 140 + dx * 0.3, 1690), (SX + 170 + dx * 0.3, 1690)), knee=(-1, -1),
           hands=hands, fear=fear, **kw)
    return hp_


def lap_baby(c, t, hp_, lean=0.0, a=1.0, **kw):
    p = point(hp_, PS, 1, lean, 46, -40)
    baby(c, p[0], p[1] - 30, BBS, t, a, face=1, **kw)
    return p


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # holding your baby on your lap in the front seat... and suddenly a crash
        hit = seg(u, 0.75 * d, 0.82 * d)
        cam(c, 1.0, CX, 1180, t=t, shake=12 * hit); cabin(c, t, 1.0 - hit)
        hp_ = parent(c, t, gaze=0.4)
        bp = point(hp_, PS, 1, 0, 46, -40)
        baby(c, bp[0], bp[1] - 30, BBS, t, kick=0.3)
        figure(c, hp_, PS, t, 1.0, facing=1, parts="front", hands=(None, (bp[0] + 30, bp[1] - 10)))
        if hit > 0: c.drawPaint(skia.Paint(Color=col(WHITE, 0.5 * hit * (1 - seg(u, 0.82 * d, 0.95 * d)))))
    elif i == 1:                                 # and your baby was ripped from your arms
        k = eout(seg(u, 0.0, 0.5 * d))
        cam(c, 1.0, CX, 1180, t=t, shake=6 * (1 - seg(u, 0.0, 0.4 * d))); cabin(c, t, 0.0)
        hp_ = parent(c, t, lean=lerp(0, 30, k), fear=1.0, dx=40 * k)
        bp = point(hp_, PS, 1, 0, 46, -40)
        bx, by = lerp(bp[0], 860, k), lerp(bp[1] - 30, 1020, k)
        baby(c, bx, by, BBS, t, ang=lerp(0, 60, k), kick=1.0)
        figure(c, hp_, PS, t, 1.0, facing=1, lean=lerp(0, 30, k), parts="front", hands=(None, (lerp(bp[0], 760, k), lerp(bp[1], 1060, k))))
        if k > 0.95: glow_blob(c, 880, 1020, 150, RED, 0.5)
    elif i == 2:                                 # the car stopped in an instant, but you and the baby are still moving
        cam(c, 1.0, CX, 1180, t=t); dark(c); floor(c, FL)
        wall = skia.Path(); wall.addRect(skia.Rect.MakeLTRB(900, FL - 700, 1000, FL)); fill(c, wall, (60, 50, 50), 1.0); stroke(c, wall, WHITE, 6, 1.0, glow=0.3)
        vcar(c, 520, FL, 1.0, t, occupant=True)
        k = seg(u, 0.2 * d, 0.8 * d)
        for j, (y, colr) in enumerate(((FL - 330, YEL), (FL - 230, RED))):
            arrow(c, 480, y, 480 + 260 * k, y, colr, 12, seg(u, 0.2 * d, 0.3 * d), head=34)
    elif i == 3:                                 # at 50, a baby of 10 kilos pulls as if he were 300 kilos
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c, FL)
        k = smooth(seg(u, 0.35 * d, 0.75 * d))
        baby(c, 300, FL - 200, 2.2, t, kick=0.2)
        label(c, "١٠ كيلو", 300, FL + 100, 74, WHITE, seg(u, 0.05 * d, 0.25 * d))
        wt_h = lerp(60, 560, k)
        w = skia.Path(); w.addRoundRect(skia.Rect.MakeLTRB(620, FL - wt_h, 960, FL), 20, 20); fill(c, w, (60, 30, 30), 1.0); stroke(c, w, RED, 7, 1.0, glow=0.9)
        label(c, "٣٠٠ كيلو", 790, FL + 100, 80, RED, seg(u, 0.5 * d, 0.7 * d))
        label(c, "سرعة ٥٠", CX, 800, 80, YEL, seg(u, 0.1 * d, 0.3 * d))
    elif i == 4:                                 # a force no hands in the world can hold
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = seg(u, 0.3 * d, 0.8 * d)
        stroke(c, line((-50, 1300), (430 + 30 * math.sin(t * 30) * (1 - k), 1220)), WHITE, 60, 1.0, glow=0.2)
        fill(c, circle(440, 1215, 44), WHITE, 1.0)
        bx = lerp(520, 880, eout(k))
        baby(c, bx, 1160, 2.4, t, ang=lerp(10, 50, k), kick=1.0)
        arrow(c, bx + 90, 1000, bx + 90 + 220, 1000, RED, 22, 1.0, head=56)
        glow_blob(c, 440, 1215, 120, RED, 0.4 * (1 - k))
    elif i == 5:                                 # worse, your own body is also thrown onto him
        k = eout(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 0.0)
        hp_ = parent(c, t, lean=lerp(0, 55, k), fear=1.0, dx=60 * k)
        bp = point(hp_, PS, 1, 0, 46, -40)
        baby(c, 840, 1150, BBS, t, ang=40, kick=1.0)
        cp = point(hp_, PS, 1, lerp(0, 55, k), 50, -70); arrow(c, cp[0], cp[1], 760, 1150, RED, 14, seg(u, 0.1 * d, 0.3 * d), head=40)
        glow_blob(c, 840, 1150, 170, RED, 0.45 * seg(k, 0.6, 1.0))
    elif i == 6:                                 # one: a child seat on every trip, even a short one
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 1.0, dash=False, seat_=False)
        cs(c, 560, 1400, t, face=-1)
        check(c, 860, 900, 45, seg(u, 0.5 * d, 0.7 * d))
    elif i == 7:                                 # two: the baby in a seat facing the back of the car
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 1.0, dash=False, seat_=False)
        cs(c, 560, 1400, t, face=-1)
        arrow(c, 300, 860, 700, 860, WHITE, 10, seg(u, 0.1 * d, 0.3 * d), head=30)
        arrow(c, 560, 1060, 360, 1060, GREEN, 10, seg(u, 0.35 * d, 0.55 * d), head=30)
        check(c, 860, 900, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: never hold him on your lap while the car moves
        cam(c, 1.0, CX, 1180, t=t); cabin(c, t, 1.0)
        hp_ = parent(c, t, gaze=0.4)
        bp = point(hp_, PS, 1, 0, 46, -40)
        baby(c, bp[0], bp[1] - 30, BBS, t, kick=0.3)
        figure(c, hp_, PS, t, 1.0, facing=1, parts="front", hands=(None, (bp[0] + 30, bp[1] - 10)))
        xmark(c, 700, 900, 70, seg(u, 0.3 * d, 0.5 * d), 1.0, w=14)
    elif i == 9:                                 # your arms are not a seat belt
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        k = smooth(seg(u, 0.3 * d, 0.7 * d))
        baby(c, CX, 1200, 3.0, t, kick=0.2)
        for s_ in (-1, 1):
            ar = skia.Path(); ar.addArc(skia.Rect.MakeLTRB(CX - 260, 1000, CX + 260, 1420), 90 + s_ * 70 - 40, 80)
            stroke(c, ar, WHITE, 40, 1 - k, glow=0.2)
        bl = skia.Path(); bl.moveTo(CX - 280, 900); bl.lineTo(CX + 280, 1450)
        stroke(c, bl, GREEN, 34, k, glow=1.0)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("شايل ابنك في حضنك… وفجأة خبطة", -1.0, px=78)
    elif i == 1: C("وابنك اتخطف من بين إيديك", 0.0, color=RED, px=88)
    elif i == 2: C("انت وابنك لسه ماشيين", 0.0, color=YEL, px=94)
    elif i == 3: C("كأنه تلتميت كيلو", 0.0, color=RED, px=104)
    elif i == 4: C("ما فيش إيد تقدر تمسكها", 0.0, color=RED, px=92)
    elif i == 5: C("وجسمك انت كمان بيرمي عليه", 0.0, color=RED, px=86)
    elif i == 6: step(c, u, 1); C("كرسي أطفال في كل مشوار", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("ضهره لقدام العربية", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("عمرك ما تشيله على رجلك", 0.3, color=GREEN, px=88)
    elif i == 9: C("حضنك مش حزام أمان", 0.0, color=GREEN, px=100)


def seat_end(c, a):
    stroke(c, line((-100, 1700), (1100, 1700)), WHITE, 6, 0.6 * a, glow=0.3)


def cs(c, x, y, t, face=-1, a=1.0):
    """Child car seat on the back seat with the baby; face=-1 = facing the back of the car."""
    sh = skia.Path(); sh.moveTo(x - 150 * face, y); sh.quadTo(x - 190 * face, y - 160, x - 120 * face, y - 380)
    sh.lineTo(x - 40 * face, y - 380); sh.quadTo(x - 70 * face, y - 160, x + 120 * face, y - 60); sh.lineTo(x + 140 * face, y); sh.close()
    fill(c, sh, (40, 70, 110), a); stroke(c, sh, CYAN, 6, a, glow=0.7)
    baby(c, x - 30 * face, y - 160, BBS, t, a, ang=-25 * face, face=1, flip=-face, kick=0.2)
    stroke(c, line((x - 110 * face, y - 190), (x + 50 * face, y - 30)), GREEN, 10, a, glow=0.8)
    stroke(c, line((x - 260, y + 10), (x + 260, y + 10)), WHITE, 8, a, glow=0.3)


def cfg():
    return cfg_default("drive", sfx=[(when(0, 0.78), "drop", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s99", cfg=cfg)
