# -*- coding: utf-8 -*-
"""Physics of Danger daily short J71: a firecracker held in the hand while lit. The fuse does not burn at a steady speed
and can race through; the powder inside burns in a fraction of a second into very hot gas that expands all at once
and blasts everything round it.
Rules: never hold it while lighting; put it on the ground, light it at arm's length and step away; a dud: don't go
near it, wait, then soak it in water; children only with an adult beside them.
    python fisabil/cine/shorts/s71_firecracker.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S71_firecracker.md")
PRE = "FS-P071"; SECTION = {3, 6, 10}
_R = np.random.default_rng(71).random((160, 4))


def street(c, t, a=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, sk, (16, 16, 30), a)
    for j in range(6):
        bx = -300 + 300 * j; top = FL - 700 - 200 * _R[j][0]
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(bx, top, bx + 240, FL)); fill(c, b, (24, 24, 38), a); stroke(c, b, DIM, 3, 0.4 * a, glow=0)
        for m in range(5):
            c.drawRect(skia.Rect.MakeXYWH(bx + 40 + 90 * (m % 2), top + 60 + 110 * (m // 2), 40, 50), skia.Paint(Color=col(YEL, 0.3 * a)))
    floor(c, FL, a)


def cracker(c, x, y, ang, fuse=1.0, lit=0.0, t=0.0, a=1.0, s=1.0):
    """Firecracker tube centred at (x, y) along ang (deg); fuse = remaining fuse fraction; lit = spark on the fuse."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-60, -18, 60, 18), 8, 8); fill(c, b, RED, 0.8 * a); stroke(c, b, WHITE, 4, a)
    stroke(c, line((-30, -18), (-30, 18)), YEL, 4, a, glow=0); stroke(c, line((30, -18), (30, 18)), YEL, 4, a, glow=0)
    fl = 90 * fuse
    p = skia.Path(); p.moveTo(60, 0); p.quadTo(60 + fl * 0.5, -20, 60 + fl, -6)
    if fl > 1: stroke(c, p, (200, 190, 160), 4, a, glow=0)
    if lit > 0.01:
        tip = (60 + fl, -6)
        glow_blob(c, *tip, 40, ORANGE, 0.7 * lit * a)
        for j in range(6):
            an = t * 30 + j * 1.1; r = 14 + 16 * _R[j][0]
            stroke(c, line(tip, (tip[0] + r * math.cos(an), tip[1] + r * math.sin(an))), YEL, 3, lit * a, glow=1.2)
    c.restore()


def blast(c, x, y, k, a=1.0, r=500):
    if k <= 0.001: return
    glow_blob(c, x, y, 120 + 400 * k, WHITE, 0.6 * (1 - k) * a)
    glow_blob(c, x, y, 80 + 260 * k, ORANGE, 0.6 * (1 - k) * a)
    for j in range(24):
        q = _R[j]; an = 2 * math.pi * q[0]; rr = r * eout(k) * (0.4 + 0.6 * q[1])
        px, py = x + rr * math.cos(an), y + rr * math.sin(an)
        stroke(c, line((px, py), (px + 30 * math.cos(an), py + 30 * math.sin(an))), RED if j % 2 else YEL, 6, (1 - k) * a, glow=1.0)


def hold_pose(c, x, t, crk_k=1.0, lit=0.0, fuse=1.0, fear=0.0, lighter=True):
    """Man facing right holding the cracker out in the near hand, lighter in the far hand."""
    hp = hip(x); hand = point(hp, PS, 1, 0, 110, -170); hand2 = (hand[0] + 70, hand[1] - 10)
    man(c, x, t, facing=1, gaze=0.8, fear=fear, hands=(hand2 if lighter else None, hand))
    cracker(c, hand[0] + 40, hand[1] - 4, -8, fuse=fuse, lit=lit, t=t)
    if lighter:
        lt = skia.Path(); lt.addRoundRect(skia.Rect.MakeLTRB(hand2[0] - 12, hand2[1] - 30, hand2[0] + 12, hand2[1] + 20), 5, 5); fill(c, lt, (60, 60, 80)); stroke(c, lt, WHITE, 3)
        fill(c, circle(hand2[0], hand2[1] - 40, 10), ORANGE, 0.8)
    return hand


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you lit the firecracker and it stayed in your hand
        lit = seg(u, 0.3 * d, 0.45 * d)
        cam(c, lerp(1.2, 1.45, smooth(seg(u, 0, d))), 560, 1200, t=t); street(c, t)
        hold_pose(c, 400, t, lit=lit, fuse=1.0 - 0.15 * seg(u, 0.45 * d, d), lighter=u < 0.6 * d)
    elif i == 1:                                 # you said the fuse is still long
        cam(c, 2.0, 600, 1150, t=t); street(c, t)
        hold_pose(c, 400, t, lit=1.0, fuse=0.85 - 0.35 * (u / d), lighter=False)
    elif i == 2:                                 # and it went off in your hand
        k = seg(u, 0.15 * d, 0.7 * d)
        cam(c, 1.6, 560, 1180, t=t, shake=1.0 - seg(u, 0.2 * d, 0.9 * d) if u > 0.15 * d else 0); street(c, t)
        hp = hip(400)
        if u < 0.15 * d:
            hold_pose(c, 400, t, lit=1.0, fuse=0.3 - 2 * u / d, lighter=False)
        else:
            man(c, 400, t, facing=1, lean=-14, fear=1.0, eyes=0.0, hands=(point(hp, PS, 1, -14, 30, -220), point(hp, PS, 1, -14, 60, -150)))
            blast(c, 562, FL - 456, k)
    elif i == 3:                                 # the fuse doesn't burn at a steady speed, it can race all at once
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        x0, x1, y = 120, 960, 1000
        stroke(c, line((x0, y), (x1, y)), (200, 190, 160), 10, 1.0, glow=0)
        f = u / d; prog = 0.35 * min(1, f / 0.6) + 0.65 * smooth(seg(f, 0.62, 0.7))
        xs = lerp(x0, x1, prog)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y - 12, xs, y + 12)); fill(c, p, (60, 50, 40))
        glow_blob(c, xs, y, 60, ORANGE, 0.8); c.drawCircle(xs, y, 12, skia.Paint(AntiAlias=True, Color=col(YEL)))
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x1, y - 50, x1 + 200, y + 50), 14, 14); fill(c, b, RED, 0.8); stroke(c, b, WHITE, 5)
        gx0, gy0 = 140, 1600
        stroke(c, line((gx0, gy0), (940, gy0)), WHITE, 4); stroke(c, line((gx0, gy0), (gx0, 1250)), WHITE, 4)
        g = skia.Path(); g.moveTo(gx0, gy0)
        for m in range(1, 41):
            ff = m / 40
            if ff > f: break
            pr = 0.35 * min(1, ff / 0.6) + 0.65 * smooth(seg(ff, 0.62, 0.7))
            g.lineTo(lerp(gx0, 940, ff), gy0 - 330 * pr)
        stroke(c, g, ORANGE, 7, 1.0, glow=1.0)
    elif i == 4:                                 # the powder inside burns in a fraction of a second into very hot gas
        k = seg(u, 0.2 * d, 0.6 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(240, 900, 840, 1400), 40, 40); stroke(c, b, WHITE, 10)
        for j in range(60):
            q = _R[j]; gx = 280 + 520 * q[0]; gy = 940 + 420 * q[1]
            if k < 0.02:
                c.drawCircle(gx, gy, 12, skia.Paint(AntiAlias=True, Color=col(DIM)))
            else:
                amp = 40 * k
                x = gx + amp * math.sin(t * (20 + 9 * q[2]) + j); y = gy + amp * math.cos(t * (18 + 11 * q[3]) + 2 * j)
                c.drawCircle(x, y, 9, skia.Paint(AntiAlias=True, Color=col(ORANGE if j % 2 else YEL)))
        glow_blob(c, 540, 1150, 330, ORANGE, 0.45 * k)
    elif i == 5:                                 # and the gas expands all at once and blasts everything round it
        k = seg(u, 0.1 * d, 0.7 * d)
        cam(c, 1.0, CX, 1150, t=t, shake=k * (1 - k) * 2); dark(c)
        if k < 0.05:
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(240, 900, 840, 1400), 40, 40); stroke(c, b, RED, 10, 1.0, glow=1.0)
        blast(c, 540, 1150, k, r=800)
        for j in range(8):
            an = j * math.pi / 4
            arrow(c, 540 + 160 * math.cos(an), 1150 + 160 * math.sin(an), 540 + (160 + 260 * eout(k)) * math.cos(an), 1150 + (160 + 260 * eout(k)) * math.sin(an), WHITE, 7, 1.0 - 0.5 * k, head=22)
    elif i == 6:                                 # one: never hold it in your hand while you light it
        cam(c, 1.5, 560, 1180, t=t); street(c, t)
        hold_pose(c, 400, t, lit=seg(u, 0.2 * d, 0.3 * d), fuse=1.0)
        xmark(c, 600, FL - 600, 50, seg(u, 0.35 * d, 0.55 * d))
    elif i == 7:                                 # two: on the ground, light it with your arm stretched out, then move away
        k = smooth(seg(u, 0.05 * d, 0.35 * d)); go = smooth(seg(u, 0.45 * d, 0.9 * d))
        cam(c, 1.0, 560, 1200, t=t); street(c, t)
        cx_ = 760; cracker(c, cx_, FL - 18, 0, fuse=1.0, lit=seg(u, 0.35 * d, 0.45 * d), t=t)
        x = lerp(560, 200, go)
        hp = hip(x); lean = 30 * k * (1 - go)
        man(c, x, t, facing=1 if go < 0.05 else -1, lean=lean, walk=0.7 * (0.05 < go < 0.98), gaze=0.6,
            hands=(None, (lerp(x + 60, cx_ + 140, k), lerp(FL - 300, FL - 40, k))) if go < 0.05 else (None, None))
        check(c, 200, FL - 700, 44, seg(u, 0.85 * d, 0.97 * d))
    elif i == 8:                                 # three: if it didn't go off, don't go near it, wait, then soak it
        w = seg(u, 0.05 * d, 0.6 * d); pour = seg(u, 0.65 * d, 0.95 * d)
        cam(c, 1.1, 560, 1200, t=t); street(c, t)
        cracker(c, 760, FL - 18, 0, fuse=0.6, lit=0.0, t=t)
        man(c, 280 if pour < 0.01 else lerp(280, 560, smooth(seg(u, 0.6 * d, 0.7 * d))), t, facing=1, gaze=0.5,
            hands=(None, (650, FL - 300)) if pour > 0 else (None, None))
        ring(c, 300, FL - 680, 90, w, "استنى", YEL, px=44)
        if pour > 0:
            bk = skia.Path(); bk.moveTo(620, FL - 340); bk.lineTo(720, FL - 360); bk.lineTo(700, FL - 260); bk.lineTo(630, FL - 250); bk.close(); stroke(c, bk, WHITE, 5)
            for j in range(10):
                ph = (t * 2 + j / 10) % 1.0
                c.drawCircle(720 + 30 * ph, FL - 350 + 320 * ph * ph, 8, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9 * pour)))
            wp = skia.Path(); wp.addOval(skia.Rect.MakeLTRB(680, FL - 12, 840, FL + 12)); fill(c, wp, CYAN, 0.4 * pour)
    elif i == 9:                                 # and children don't light anything without an adult next to them
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.25, 520, 1260, t=t); street(c, t)
        man(c, 300, t, facing=1, gaze=0.8, hands=(None, (480, FL - 150)))
        kid(c, (520, FL - 44 * KS), KS, t, f=1, hands=((480, FL - 150), None), gaze=0.6)
        for j in range(5):
            ph = (t * 0.7 + j / 5) % 1.0; sx = 820 + 40 * math.sin(j * 2)
            c.drawCircle(sx, FL - 30 - 260 * ph, 6, skia.Paint(AntiAlias=True, Color=col(YEL, 1 - ph)))
        check(c, 410, FL - 640, 44, seg(u, 0.6 * d, 0.8 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("ولعت الصاروخ… وفضل في إيدك", -1.0, px=86)
    elif i == 1: C("قلت لسه الفتيل طويل", 0.0, px=98)
    elif i == 2: C("وانفجر في إيدك", 0.0, color=RED, px=110)
    elif i == 3: C("الفتيل ممكن يجري مرة واحدة", 0.0, color=YEL, px=86)
    elif i == 4: C("البارود بيتحول غاز سخن جدا", 0.0, color=YEL, px=86)
    elif i == 5: C("الغاز بيتمدد مرة واحدة… وبيفرقع", 0.0, color=RED, px=78)
    elif i == 6: step(c, u, 1); C("عمرك ما تمسكه وانت بتولعه", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("على الأرض… دراعك ممدود… وابعد", 0.3, color=GREEN, px=78)
    elif i == 8: step(c, u, 3); C("ما فرقعش؟ استنى… واغرقه بالمية", 0.3, color=GREEN, px=80)
    elif i == 9: C("العيال… مع كبير جنبهم", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("urgent", sfx=[(when(0, 0.35), "crackle", 0.05), (when(2, 0.15), "boom", 0.12), (when(5, 0.1), "boom", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s71", cfg=cfg)
