# -*- coding: utf-8 -*-
"""Physics of Danger daily short J84: a child swallows tablets. A child's body is small, so the same tablet makes a far
higher dose per kilo; for some medicines one or two tablets can seriously harm a toddler, and the symptoms can be
delayed for hours (poison-control centres).
Rules: lock medicines up high, out of reach and sight; never call medicine sweets; for any swallowed medicine call the
ambulance at once even if the child looks fine; don't force vomiting; take the medicine pack with you.
    python fisabil/cine/shorts/s84_pills.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid, KS
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S84_pills.md")
PRE = "FS-P084"; SECTION = {3, 6, 10}
TY = FL - 200                                               # table top
PILLC = [(255, 90, 110), (255, 210, 80), (110, 220, 150), (120, 180, 255), (255, 150, 60), (220, 120, 255)]
KT = 1.5
_R = np.random.default_rng(84).random((40, 4))


def table(c, x0=250, x1=830, a=1.0):
    stroke(c, line((x0, TY), (x1, TY)), WHITE, 10, a)
    for x in (x0 + 30, x1 - 30): stroke(c, line((x, TY), (x, FL)), WHITE, 8, a)


def blister(c, x, y, s, eaten=0, a=1.0, t=0.0):
    """Foil strip of 2x4 coloured tablets; eaten = how many pockets are empty."""
    c.save(); c.translate(x, y); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-130, -60, 130, 60), 12, 12); fill(c, b, (170, 175, 190), 0.5 * a); stroke(c, b, WHITE, 4, a)
    n = 0
    for r in range(2):
        for k in range(4):
            px, py = -96 + 64 * k, -28 + 56 * r
            pk = skia.Path(); pk.addOval(skia.Rect.MakeLTRB(px - 24, py - 18, px + 24, py + 18))
            if n >= eaten:
                fill(c, pk, PILLC[n % 6], a); stroke(c, pk, WHITE, 3, a, glow=0.6)
            else:
                stroke(c, pk, DIM, 3, a, glow=0)
            n += 1
    c.restore()
    glow_blob(c, x, y, 120 * s, (255, 150, 200), 0.15 * a * (0.6 + 0.4 * math.sin(t * 4)))


def candy(c, x, y, s, colr, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-40, -26, 40, 26)); fill(c, p, colr, a); stroke(c, p, WHITE, 4, a, glow=0.5)
    for sx in (-1, 1):
        w = skia.Path(); w.moveTo(sx * 38, 0); w.lineTo(sx * 70, -26); w.lineTo(sx * 70, 26); w.close(); fill(c, w, colr, 0.7 * a); stroke(c, w, WHITE, 3, a)
    c.restore()


def toddler(c, t, x, hands=(None, None), a=1.0, **kw):
    kid(c, (x, FL - 44 * KT), KT, t, a, hands=hands, **kw)


def beaker(c, x, y, w, h, conc, a=1.0):
    """A body drawn as a container: the same tablet dissolved gives darker colour (higher dose) in the smaller one."""
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y), 16, 16)
    fill(c, p, (255, 90, 110), conc * a); stroke(c, p, WHITE, 6, a)


def cabinet(c, x, y, a=1.0, locked=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 160, y - 150, x + 160, y + 150), 14, 14); fill(c, p, (28, 30, 40), a); stroke(c, p, WHITE, 6, a)
    stroke(c, line((x, y - 150), (x, y + 150)), WHITE, 4, a)
    lk = skia.Path(); lk.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - 4, x + 22, y + 34), 6, 6); fill(c, lk, YEL, locked * a)
    sh = skia.Path(); sh.addArc(skia.Rect.MakeLTRB(x - 15, y - 28, x + 15, y + 8), 180, 180); stroke(c, sh, YEL, 5, locked * a, glow=0.5)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a strip of colourful tablets on the table
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, lerp(1.6, 1.4, k), 540, TY - 40, t=t); dark(c); floor(c); table(c)
        blister(c, 540, TY - 40, 1.0, t=t)
        for j in range(3):
            q = _R[j]; ph = (t * 0.7 + q[0]) % 1.0
            glow_blob(c, 440 + 200 * q[1], TY - 80 - 30 * q[2], 20, WHITE, 0.6 * math.sin(ph * math.pi))
    elif i == 1:                                 # and your child thought they were sweets
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.2, 520, TY - 120, t=t); dark(c); floor(c); table(c)
        blister(c, 600, TY - 40, 0.8, t=t)
        x = lerp(60, 300, smooth(seg(u, 0.0, 0.5 * d)))
        toddler(c, t, x, f=1, gaze=0.7)
        bub = skia.Path(); bub.addRoundRect(skia.Rect.MakeLTRB(x - 40, TY - 560, x + 260, TY - 360), 60, 60); fill(c, bub, (30, 32, 42), k); stroke(c, bub, WHITE, 5, k)
        for j, cx in enumerate((x + 40, x + 180)): candy(c, cx, TY - 460, 0.9, PILLC[j], k)
    elif i == 2:                                 # and ate a few tablets
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.4, 470, TY - 80, t=t); dark(c); floor(c); table(c)
        n = int(5 * k)
        blister(c, 600, TY - 40, 0.8, eaten=n, t=t)
        ph = (u * 2.2) % 1.0
        hand = mix((560, TY - 40), (360, FL - 44 * KT - 64 * KT - 30), smooth(min(1, ph * 2)) if ph < 0.5 else 1 - smooth((ph - 0.5) * 2))
        toddler(c, t, 330, hands=(None, hand), f=1, gaze=0.5)
        if ph < 0.5 and n < 8: fill(c, circle(hand[0], hand[1], 12), PILLC[n % 6], 1.0)
    elif i == 3:                                 # a child's body is small, so the same tablet does several times more
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c)
        man(c, 200, t, facing=0, gaze=0.0)
        toddler(c, t, 660, f=0)
        beaker(c, 400, FL, 220, 380, 0.12 * k)
        beaker(c, 860, FL, 110, 170, 0.75 * k)
        for xx, yy in ((400, FL - 520), (860, FL - 300)):
            fill(c, circle(xx, lerp(yy, yy + 140, k), 16 * (1 - k) + 0.1), PILLC[0], 1 - k)
        text(c, "أضعاف", 860, FL - 380, 52, RED, seg(u, 0.6 * d, 0.8 * d))
    elif i == 4:                                 # some medicines, one or two tablets can harm a very small child
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.2, 540, FL - 260, t=t); dark(c); floor(c)
        toddler(c, t, 540, f=0)
        glow_blob(c, 540, FL - 200, 300, RED, 0.3 * k * (0.6 + 0.4 * math.sin(t * 5)))
        for j in range(2):
            pk = skia.Path(); px = 460 + 160 * j; pk.addOval(skia.Rect.MakeLTRB(px - 40, FL - 560, px + 40, FL - 510))
            fill(c, pk, PILLC[j], seg(u, 0.05 * d + 0.15 * d * j, 0.2 * d + 0.15 * d * j)); stroke(c, pk, WHITE, 4, seg(u, 0.05 * d + 0.15 * d * j, 0.2 * d + 0.15 * d * j), glow=0.6)
    elif i == 5:                                 # and the symptoms can come hours later, so you think he's fine
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); floor(c)
        x0, x1, y0 = 140, 940, 1300
        stroke(c, line((x0, y0), (x1, y0)), WHITE, 5); stroke(c, line((x0, y0), (x0, y0 - 420)), WHITE, 5)
        p = skia.Path(); p.moveTo(x0, y0 - 10)
        for m in range(1, 41):
            f = m / 40; xx = lerp(x0, x1, f)
            if f > k: break
            yy = y0 - 10 - 380 * smooth(seg(f, 0.55, 0.9))
            p.lineTo(xx, yy)
        stroke(c, p, RED, 8, 1.0, glow=0.8)
        toddler(c, t, 300, f=0)
        ring(c, 700, 760, 80, k, "ساعات", YEL, px=40)
    elif i == 6:                                 # one: lock the medicines up high, out of the children's reach and sight
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, 520, FL - 480, t=t); dark(c); floor(c)
        cabinet(c, 540, FL - 760, locked=k)
        blister(c, 540, lerp(FL - 300, FL - 780, k), 0.6, t=t)
        man(c, 820, t, facing=-1, gaze=0.6, hands=(None, (lerp(620, 600, k), lerp(FL - 320, FL - 780, k))))
        toddler(c, t, 300, f=1, gaze=0.8)
        check(c, 260, FL - 820, 40, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: never tell a child medicine is sweets
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, FL - 380, t=t); dark(c); floor(c)
        man(c, 720, t, facing=-1, gaze=0.5)
        toddler(c, t, 360, f=1, gaze=0.6)
        bub = skia.Path(); bub.addRoundRect(skia.Rect.MakeLTRB(420, FL - 800, 800, FL - 580), 60, 60); fill(c, bub, (30, 32, 42), k); stroke(c, bub, WHITE, 5, k)
        pk = skia.Path(); pk.addOval(skia.Rect.MakeLTRB(470, FL - 720, 560, FL - 660)); fill(c, pk, PILLC[0], k); stroke(c, pk, WHITE, 3, k)
        text(c, "=", 610, FL - 676, 60, WHITE, k)
        candy(c, 720, FL - 690, 0.8, PILLC[1], k)
        xmark(c, 610, FL - 690, 70, seg(u, 0.5 * d, 0.7 * d))
    elif i == 8:                                 # three: if he swallowed any medicine not his, call the ambulance now
        k = smooth(seg(u, 0.05 * d, 0.4 * d))
        cam(c, 1.0, CX, FL - 380, t=t); dark(c); floor(c)
        toddler(c, t, 330, f=1, gaze=0.3)
        man(c, 700, t, facing=-1, gaze=0.4, hands=(None, (620, FL - 420)))
        phone(c, 620, FL - 460, 0.4 * k + 0.01, t, ringing=k)
        check(c, 540, FL - 820, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 9:                                 # don't force him to vomit, and take the medicine box with you
        k = smooth(seg(u, 0.05 * d, 0.45 * d))
        cam(c, 1.1, 520, FL - 360, t=t); dark(c); floor(c)
        toddler(c, t, 330, f=1, gaze=0.3)
        mouth = (372, FL - 44 * KT - 64 * KT - 20)
        k2 = smooth(seg(u, 0.5 * d, 0.75 * d))
        hand = mix(mix((560, FL - 300), mouth, smooth(seg(u, 0.05 * d, 0.25 * d))), (520, FL - 420), k2)
        man(c, 620, t, facing=-1, gaze=0.5, lean=10 * (1 - k2), hands=(None, hand))
        xmark(c, 360, FL - 420, 50, seg(u, 0.2 * d, 0.4 * d))
        box = skia.Path(); box.addRoundRect(skia.Rect.MakeLTRB(hand[0] - 70, hand[1] - 40, hand[0] + 50, hand[1] + 40), 8, 8)
        fill(c, box, (40, 60, 90), k2); stroke(c, box, CYAN, 5, k2, glow=0.5)
        check(c, 560, FL - 620, 40, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("شريط برشام ملون على الترابيزة", -1.0, color=YEL, px=82)
    elif i == 1: C("وطفلك افتكره حلويات", 0.0, px=96)
    elif i == 2: C("وكل كام حباية", 0.0, color=RED, px=100)
    elif i == 3: C("نفس الحباية… أضعاف تأثيرها في الطفل", 0.0, color=YEL, px=68)
    elif i == 4: C("حباية أو اتنين ممكن تأذيه", 0.0, color=RED, px=86)
    elif i == 5: C("الأعراض ممكن تتأخر ساعات", 0.0, color=RED, px=86)
    elif i == 6: step(c, u, 1); C("اقفل على الأدوية فوق", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("عمرك ما تقول إن الدوا حلويات", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 3); C("بلع دوا؟ الإسعاف فورا… حتى لو كويس", 0.3, color=GREEN, px=68)
    elif i == 9: C("ما ترجّعهوش… وخد علبة الدوا معاك", 0.0, color=CYAN, px=74)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.3), "tick", 0.06), (when(5, 0.6), "drop", 0.06), (when(6, 0.5), "click", 0.08),
                                     (when(8, 0.1), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s84", cfg=cfg)
