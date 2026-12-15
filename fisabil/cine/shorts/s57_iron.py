# -*- coding: utf-8 -*-
"""Physics of Danger daily short J57: leaving the iron on. A plugged-in iron keeps pumping heat into the cloth under it;
the cloth heats until it chars and smokes, then flames, hours later in an empty home. Rules: unplug the iron the moment
you finish and stand it on its heel, check the stove and the iron before you leave, never leave cooking unattended,
fit a smoke alarm.
    python fisabil/cine/shorts/s57_iron.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
from s32_wires import socket, lerp_c
from s47_sleeve import fire
from s48_microwave import wisp
from s51_kite import flow
from s12_fryer import kitchen, pot, PX, TOPY

SCRIPT = os.path.join(HERE, "films", "shorts", "S57_iron_on.md")
PRE = "FS-P057"; SECTION = {3, 6, 10}
BT = FL - 420                                               # ironing board top
B0, B1 = 220, 820
CLOTH = (120, 160, 230)
DOORX = 900


def room(c, t, a=1.0, door=0.0):
    dark(c); floor(c, FL, a)
    for k in range(9): stroke(c, line((-200, 560 + k * 100), (W + 200, 560 + k * 100)), DIM, 2, 0.08 * a, glow=0, core=False)
    fr = skia.Path(); fr.addRect(skia.Rect.MakeLTRB(DOORX, FL - 640, DOORX + 260, FL)); stroke(c, fr, WHITE, 7, a, glow=0.3)
    w = 260 * (1 - door)
    dp = skia.Path(); dp.addRect(skia.Rect.MakeLTRB(DOORX, FL - 640, DOORX + w, FL)); fill(c, dp, (34, 30, 28), a); stroke(c, dp, DIM, 5, a)
    socket(c, 120, FL - 150, 0.6, a)


def board(c, a=1.0, char=0.0, cloth=1.0):
    p = skia.Path(); p.moveTo(B0, BT); p.lineTo(B1 - 60, BT); p.quadTo(B1 + 20, BT + 10, B1 - 60, BT + 30); p.lineTo(B0, BT + 30); p.close()
    fill(c, p, (40, 42, 54), a); stroke(c, p, WHITE, 6, a, glow=0.3)
    stroke(c, line((B0 + 80, BT + 30), (B1 - 120, FL)), WHITE, 7, a, glow=0.2); stroke(c, line((B1 - 120, BT + 30), (B0 + 80, FL)), WHITE, 7, a, glow=0.2)
    if cloth > 0:
        cp = skia.Path(); cp.addRoundRect(skia.Rect.MakeLTRB(B0 + 60, BT - 14, B1 - 100, BT + 2), 6, 6)
        fill(c, cp, lerp_c(CLOTH, (40, 25, 18), char), a * cloth); stroke(c, cp, lerp_c(CLOTH, (90, 50, 30), char), 4, a * cloth, glow=0.5)


def iron(c, x, y, t, a=1.0, ang=0.0, hot=1.0, s=1.0):
    """Iron with its soleplate on y (the base line) and its centre at x; ang tips it (degrees, about the heel)."""
    c.save(); c.translate(x - 120 * s, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, 0); p.lineTo(250, 0); p.quadTo(220, -60, 150, -90); p.lineTo(20, -90); p.quadTo(0, -90, 0, -60); p.close()
    fill(c, p, (34, 36, 48), a); stroke(c, p, WHITE, 6, a, glow=0.5)
    h = skia.Path(); h.moveTo(40, -90); h.quadTo(50, -170, 120, -170); h.lineTo(170, -170); h.quadTo(190, -170, 170, -90)
    stroke(c, h, WHITE, 12, a, glow=0.4)
    stroke(c, line((0, 0), (250, 0)), lerp_c(WHITE, ORANGE, hot), 8, a, glow=0.5 + hot)
    c.drawCircle(80, -50, 10, skia.Paint(AntiAlias=True, Color=col(ORANGE, a * hot)))
    if hot > 0: glow_blob(c, 125, 0, 120, ORANGE, 0.3 * hot * a)
    c.restore()


def cord(c, x0, y0, x1, y1, a=1.0):
    p = skia.Path(); p.moveTo(x0, y0); p.cubicTo(x0 + 40, y0 + 200, x1 - 200, y1 + 160, x1, y1)
    stroke(c, p, WHITE, 5, a, glow=0.3); return p


def alarm(c, x, y, t, a=1.0, on=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 90, y, x + 90, y + 50), 25, 25); fill(c, p, (220, 220, 230), 0.9 * a); stroke(c, p, WHITE, 5, a)
    bl = on * (1.0 if (t * 4) % 1.0 < 0.5 else 0.2)
    c.drawCircle(x, y + 60, 12, skia.Paint(AntiAlias=True, Color=col(RED, a * max(0.2, bl))))
    if bl > 0.5: glow_blob(c, x, y + 60, 90, RED, 0.6 * a)
    for j in range(3):
        ph = (t * 1.3 + j / 3) % 1.0; r = 120 + 200 * ph
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y + 25 - r, x + r, y + 25 + r), 20, 140)
        stroke(c, arc, RED, 6, on * a * (1 - ph), glow=0.8)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    IX = 520
    if i == 0:                                   # you left for work with the iron still on the clothes
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 0.95, 560, 1200, t=t); room(c, t, door=smooth(seg(u, 0.3 * d, 0.5 * d)) * (1 - smooth(seg(u, 0.85 * d, d))))
        board(c); cord(c, 120, FL - 150, IX - 120, BT - 60); iron(c, IX, BT - 14, t)
        man(c, lerp(700, 1080, k), t, facing=1, walk=1.3, a=1 - seg(u, 0.75 * d, 0.85 * d))
    elif i == 1:                                 # two hours later, the cloth starts to smoke
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.5, IX, BT - 40, t=t); room(c, t); board(c, char=0.6 * k); cord(c, 120, FL - 150, IX - 120, BT - 60)
        iron(c, IX, BT - 14, t)
        for x in (IX - 170, IX + 160): wisp(c, x, BT - 16, t, a=k, h=260)
        ring(c, IX - 230, BT + 320, 90, seg(u, 0.0, 0.4 * d), ar_num(2), YEL, px=80)
    elif i == 2:                                 # and when you came back, the room was on fire
        k = seg(u, 0.0, 0.5 * d)
        cam(c, 0.95, 560, 1200, t=t, shake=0.3); room(c, t, door=1.0); board(c, char=1.0)
        iron(c, IX, BT - 14, t)
        fire(c, IX, BT - 10, 520, 420, t); fire(c, IX - 50, FL, 360, 260 * k, t, seed=7)
        glow_blob(c, IX, BT - 200, 600, ORANGE, 0.25)
        man(c, DOORX + 150, t, facing=-1, fear=1.0, lean=-8, hands=(None, point(hip(DOORX + 150), PS, -1, -8, 30, -230)))
    elif i == 3:                                 # an iron keeps giving heat as long as it's plugged in
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        socket(c, 140, 1300, 1.0)
        p = cord(c, 140, 1330, 420, 1080)
        flow(c, p, t, k=seg(u, 0.05 * d, 0.25 * d), n=10, rev=False)
        cl = skia.Path(); cl.addRect(skia.Rect.MakeLTRB(300, 1180, 980, 1210)); fill(c, cl, CLOTH, 0.6); stroke(c, cl, CLOTH, 4, 1.0, glow=0.5)
        iron(c, 640, 1180, t, s=1.5)
        for j in range(5):
            ph = (t * 1.1 + j / 5) % 1.0; x = 500 + 70 * j
            arrow(c, x, 1215, x, 1215 + 140 * ph, RED, 6, seg(u, 0.3 * d, 0.5 * d) * math.sin(ph * math.pi), head=16)
    elif i == 4:                                 # the cloth heats until it chars and gives off smoke
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        for j in range(4):
            y = 1150 + 50 * j; kk = clamp(k * 1.6 - 0.2 * j)
            cl = skia.Path(); cl.addRect(skia.Rect.MakeLTRB(200, y, 880, y + 36)); fill(c, cl, lerp_c(CLOTH, (40, 25, 18), kk), 0.9); stroke(c, cl, lerp_c(CLOTH, (120, 60, 30), kk), 4, 1.0, glow=0.5)
        for x in (330, 540, 750): wisp(c, x, 1140, t, a=seg(u, 0.4 * d, 0.7 * d), h=380)
        glow_blob(c, 540, 1200, 260, ORANGE, 0.4 * k)
    elif i == 5:                                 # then it catches fire, and the house is empty
        k = seg(u, 0.05 * d, 0.6 * d)
        cam(c, 0.95, 560, 1200, t=t); room(c, t); board(c, char=1.0)
        iron(c, IX, BT - 14, t)
        fire(c, IX, BT - 10, 420, 380 * k, t)
    elif i == 6:                                 # one: finished ironing? unplug it at once and stand it on its heel
        k1 = smooth(seg(u, 0.05 * d, 0.35 * d)); k2 = smooth(seg(u, 0.45 * d, 0.75 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        socket(c, 140, 1300, 1.0)
        px = lerp(200, 380, k1)
        pl = skia.Path(); pl.addRoundRect(skia.Rect.MakeLTRB(px, 1260, px + 90, 1340), 14, 14); fill(c, pl, (40, 40, 48)); stroke(c, pl, WHITE, 5)
        stroke(c, line((px + 90, 1300), (560, 1160)), WHITE, 5, 1.0, glow=0.3)
        forearm(c, (px + 300, 1500), (px + 100, 1340), 1.0)
        cl = skia.Path(); cl.addRect(skia.Rect.MakeLTRB(460, 1180, 1000, 1210)); fill(c, cl, CLOTH, 0.6); stroke(c, cl, CLOTH, 4, 1.0, glow=0.5)
        iron(c, 760, 1180, t, ang=-90 * k2, hot=1.0 - k1)
        check(c, 760, 760, 50, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: before you go out, look at the stove and the iron
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 0.95, 560, 1200, t=t); room(c, t, door=1.0); board(c)
        iron(c, IX, BT - 14, t, ang=-90, hot=0.0)
        man(c, DOORX + 120, t, facing=-1, gaze=0.3)
        check(c, IX - 40, BT - 380, 45, seg(u, 0.4 * d, 0.6 * d))
        sv = skia.Path(); sv.addRect(skia.Rect.MakeLTRB(-60, FL - 360, 160, FL)); stroke(c, sv, WHITE, 6); stroke(c, line((-40, FL - 360), (140, FL - 360)), CYAN, 6, 0.3)
        check(c, 50, FL - 520, 45, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: never leave food on the stove and walk off
        k = seg(u, 0.1 * d, 0.7 * d)
        cam(c, 1.0, 560, 1150, t=t); kitchen(c, t); pot(c, PX, TOPY, 1.0, 0.5, 0.6, t)
        man(c, lerp(380, -60, k), t, facing=-1, walk=1.3)
        xmark(c, PX, 760, 55, seg(u, 0.5 * d, 0.7 * d))
    elif i == 9:                                 # and fit a smoke alarm: it wakes you before the fire grows
        k = seg(u, 0.05 * d, 0.6 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        stroke(c, line((-100, 620), (W + 100, 620)), WHITE, 8, 1.0, glow=0.3)
        alarm(c, CX, 620, t, on=seg(u, 0.4 * d, 0.5 * d))
        wisp(c, CX - 120, 1500, t, a=1.0, h=800 * k + 100, n=3)
        fire(c, CX - 120, 1560, 160, 90, t)
        stroke(c, line((-100, 1560), (W + 100, 1560)), DIM, 6, 1.0, glow=0.2)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("نزلت… ونسيت المكوة شغالة", -1.0, px=90)
    elif i == 1: C("بعد ساعتين… القماش بيدخن", 0.0, px=90)
    elif i == 2: C("والأوضة كانت مولعة", 0.0, color=RED, px=100)
    elif i == 3: C("المكوة بتدي حرارة طول ما هي في الكهربا", 0.0, color=YEL, px=72)
    elif i == 4: C("القماش يتفحم… ويطلع دخان", 0.0, color=RED, px=90)
    elif i == 5: C("ويمسك نار… والبيت فاضي", 0.0, color=RED, px=92)
    elif i == 6: step(c, u, 1); C("افصل المكوة… وسيبها واقفة", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("قبل ما تنزل… بص عليهم", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("ما تسيبش الأكل على النار", 0.3, color=GREEN, px=92)
    elif i == 9: C("جهاز إنذار حريق بيصحّيك", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.05), "crackle", 0.08), (when(9, 0.42), "alarm", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s57", cfg=cfg)
