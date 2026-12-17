# -*- coding: utf-8 -*-
"""Physics of Danger daily short J65: a selfie on the edge of a roof. Eyes on the screen, not the feet; you step back to
fit the picture; a low parapet hits the legs below the centre of mass, so the body turns about it and goes over.
Rules: stay two metres from any open edge, never walk backwards while filming, never sit or stand on the parapet, keep
children well away from the roof edge.
    python fisabil/cine/shorts/s65_roofselfie.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid, KS

SCRIPT = os.path.join(HERE, "films", "shorts", "S65_roof_selfie.md")
PRE = "FS-P065"; SECTION = {3, 6, 10}
EDGE = 800                                                  # parapet (inner face) x
PH = 74                                                     # parapet height (below the hip, which is LEG*PS = 114)
PIV = (EDGE + 12, FL - PH)                                  # top of the parapet: the pivot
_R = np.random.default_rng(65).random((120, 4))


def city(c, t, a=1.0):
    """Night sky, the drop beyond the roof and a lit city far below."""
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, 4000)); fill(c, sk, (14, 16, 30), a)
    for j in range(50):
        q = _R[j]; c.drawCircle(-800 + 3000 * q[0], -400 + 1600 * q[1], 2 + 2 * q[2], skia.Paint(AntiAlias=True, Color=col(WHITE, 0.4 * a)))
    for j in range(14):                                     # far towers, tops well below the roof
        q = _R[60 + j]; bx = EDGE + 120 + 230 * j; top = FL + 260 + 420 * q[0]
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(bx, top, bx + 150 + 60 * q[1], 4000)); fill(c, b, (24, 26, 40), a)
        stroke(c, b, DIM, 3, 0.5 * a, glow=0)
        for m in range(10):
            for n in range(3):
                if (j * 7 + m * 3 + n) % 4 == 0:
                    c.drawRect(skia.Rect.MakeXYWH(bx + 20 + 40 * n, top + 30 + 70 * m, 18, 26), skia.Paint(Color=col(YEL, 0.45 * a)))
    roof = skia.Path(); roof.addRect(skia.Rect.MakeLTRB(-2000, FL, EDGE + 40, 4000)); fill(c, roof, (30, 30, 38), a)
    stroke(c, line((-2000, FL), (EDGE, FL)), WHITE, 6, a, glow=0.3)
    stroke(c, line((EDGE + 40, FL - PH), (EDGE + 40, 4000)), WHITE, 6, a, glow=0.3)          # facade drops away
    par = skia.Path(); par.addRect(skia.Rect.MakeLTRB(EDGE, FL - PH, EDGE + 40, FL)); fill(c, par, (50, 50, 62), a); stroke(c, par, WHITE, 6, a)


def mobile(c, x, y, a=1.0, ang=0.0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-20, -36, 20, 36), 8, 8); fill(c, b, (16, 17, 22), a); stroke(c, b, WHITE, 5, a)
    glow_blob(c, 0, 0, 50, CYAN, 0.35 * a)
    c.restore()


def selfie(c, x, t, walk=0.0, tip=0.0, fear=0.0, phone_a=1.0, gaze=0.6):
    """Person facing left (towards the roof), back to the edge, phone held out in front at face height. tip (deg)
    turns the whole body about the parapet top."""
    hp = hip(x); ph = point(hp, PS, -1, 0, 70, -175)
    c.save()
    if tip:
        c.translate(*PIV); c.rotate(tip); c.translate(-PIV[0], -PIV[1])
    man(c, x, t, facing=-1, walk=walk, gaze=gaze, fear=fear, hands=(ph, (ph[0] + 8, ph[1] + 6)) if phone_a > 0.5 else (None, None))
    if phone_a > 0.5: mobile(c, ph[0] - 10, ph[1] - 10)
    c.restore()
    return hp


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # standing on the edge of the roof taking a selfie
        cam(c, lerp(0.9, 1.15, smooth(seg(u, 0, d))), 700, 1250, t=t); city(c, t)
        selfie(c, 640, t)
        glow_blob(c, 560, FL - 330, 120, WHITE, 0.15 * (0.5 + 0.5 * math.sin(t * 8)))
    elif i == 1:                                 # you step back so the whole picture fits
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.25, 720, 1280, t=t); city(c, t)
        selfie(c, lerp(640, EDGE - 40, k), t, walk=0.6 * (1 - abs(2 * k - 1)))
    elif i == 2:                                 # and your foot didn't find any ground
        k = seg(u, 0.05 * d, 0.6 * d)
        cam(c, 1.25, 760, 1300, t=t, shake=0.6 * k); city(c, t)
        tip = 75 * ein(k)
        selfie(c, EDGE - 40, t, tip=tip, fear=1.0, phone_a=1.0 if k < 0.3 else 0.0, gaze=0.0)
        if k >= 0.3:                              # the phone flies off, falling
            tau = (k - 0.3) * 0.55 * d
            mobile(c, 640 + 300 * tau, FL - 340 - 500 * tau + 0.5 * 2400 * tau * tau, ang=400 * tau)
        glow_blob(c, PIV[0], PIV[1] - 100, 300, RED, 0.35 * seg(u, 0.2 * d, 0.5 * d))
    elif i == 3:                                 # while filming, your eyes are on the screen, not on your feet
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.6, 640, 1260, t=t); city(c, t)
        hp = selfie(c, EDGE - 110, t, gaze=0.9)
        eye = point(hp, PS, -1, 0, 18, -250); ph = point(hp, PS, -1, 0, 70, -175)
        for m in range(8):                          # sight line to the screen
            f0, f1 = m / 8, (m + 0.5) / 8
            stroke(c, line(mix(eye, ph, f0), mix(eye, ph, f1)), CYAN, 5, k, glow=0.8)
        sh = skia.Path(); sh.addRect(skia.Rect.MakeLTRB(EDGE - 400, FL - 120, EDGE + 120, FL + 20)); fill(c, sh, BG, 0.55 * k)
        xmark(c, EDGE + 120, FL - 230, 34, seg(u, 0.55 * d, 0.75 * d))
    elif i == 4:                                 # the low wall hits your legs below your centre of mass
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.45, 760, 1330, t=t); city(c, t, a=0.7)
        hp = selfie(c, EDGE - 40, t, tip=8 * k, gaze=0.0)
        cm = hip(EDGE - 40); cm = (cm[0], cm[1] - 40)
        c.drawCircle(*cm, 20, skia.Paint(AntiAlias=True, Color=col(RED, k))); glow_blob(c, *cm, 60, RED, 0.5 * k)
        stroke(c, line((PIV[0] - 120, PIV[1]), (PIV[0] + 140, PIV[1])), YEL, 5, k, glow=0.8)
        stroke(c, line((PIV[0] - 120, cm[1]), (PIV[0] + 140, cm[1])), RED, 5, k, glow=0.8)
        arrow(c, PIV[0] + 120, cm[1] + 10, PIV[0] + 120, PIV[1] - 10, WHITE, 6, k, head=18)
    elif i == 5:                                 # so your body turns about the wall and falls outside
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 1.1, 820, 1350, t=t); city(c, t)
        tip = 100 * ein(k)
        selfie(c, EDGE - 40, t, tip=tip, fear=1.0, phone_a=0.0, gaze=0.0)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(PIV[0] - 240, PIV[1] - 240, PIV[0] + 240, PIV[1] + 240), -150, 120 * seg(u, 0.0, 0.5 * d))
        stroke(c, arc, YEL, 8, 1.0, glow=1.0)
        c.drawCircle(*PIV, 14, skia.Paint(AntiAlias=True, Color=col(YEL)))
    elif i == 6:                                 # one: keep away from any open edge, two metres at least
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, 560, 1250, t=t); city(c, t)
        x = lerp(EDGE - 120, EDGE - 420, k)
        selfie(c, x, t, walk=0.5 * (1 - abs(2 * k - 1)) if 0 < k < 1 else 0.0)
        a2 = seg(u, 0.5 * d, 0.7 * d)
        stroke(c, line((x + 40, FL + 60), (EDGE, FL + 60)), GREEN, 7, a2, glow=0.8)
        for xx in (x + 40, EDGE): stroke(c, line((xx, FL + 36), (xx, FL + 84)), GREEN, 7, a2, glow=0.8)
        text(c, "مترين", (x + 40 + EDGE) / 2, FL + 150, 62, GREEN, a2)
        check(c, x - 40, FL - 660, 44, seg(u, 0.7 * d, 0.88 * d))
    elif i == 7:                                 # two: never step backwards while you're filming
        k = (u / d)
        cam(c, 1.15, 640, 1260, t=t); city(c, t)
        selfie(c, lerp(520, 640, k), t, walk=0.6)
        for j in range(3): arrow(c, 700 + 40 * j, FL + 50, 760 + 40 * j, FL + 50, RED, 6, 0.4 + 0.2 * j, head=16)
        xmark(c, 360, FL - 520, 46, seg(u, 0.4 * d, 0.6 * d))
    elif i == 8:                                 # three: don't sit or stand on the wall
        k = smooth(seg(u, 0.05 * d, 0.3 * d))
        cam(c, 1.25, 720, 1300, t=t); city(c, t)
        hp = (EDGE + 20, FL - PH - 20)
        hp = (EDGE + 20, FL - PH - 8)
        figure(c, hp, PS, t, 1.0, facing=1, lean=-4, gaze=0.8, knee=(1, 1),
               feet=((EDGE + 120, FL + 70 + 10 * math.sin(t * 2)), (EDGE + 132, FL + 60 - 10 * math.sin(t * 2))),
               hands=((EDGE - 10, FL - PH - 4), (EDGE + 30, FL - PH - 4)))
        glow_blob(c, EDGE + 20, FL - PH, 200, RED, 0.25 * k * (0.6 + 0.4 * math.sin(t * 6)))
        xmark(c, EDGE - 260, FL - 520, 46, seg(u, 0.4 * d, 0.6 * d))
    elif i == 9:                                 # and children, keep them well away from the roof edge
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.1, lerp(560, 380, k), 1260, t=t); city(c, t)
        kx = lerp(EDGE - 130, EDGE - 520, k); mx = kx - 160
        khp = (kx, FL - 44 * KS)
        hand = (kx - 70, FL - 150)
        man(c, mx, t, facing=-1, walk=0.5 * (0 < k < 1), gaze=0.6, hands=(None, hand))
        kid(c, khp, KS, t, f=-1, hands=(hand, None), feet=(None, None))
        check(c, mx - 40, FL - 680, 44, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("واقف على حرف السطح… بتتصور سيلفي", -1.0, px=76)
    elif i == 1: C("رجعت خطوة لورا… عشان الصورة", 0.0, px=82)
    elif i == 2: C("ورجلك ما لقتش أرض", 0.0, color=RED, px=104)
    elif i == 3: C("عينك على الشاشة… مش على رجلك", 0.0, color=YEL, px=80)
    elif i == 4: C("السور الواطي تحت مركز تقلك", 0.0, color=YEL, px=84)
    elif i == 5: C("جسمك بيلف حوالين السور… ويقع لبره", 0.0, color=RED, px=74)
    elif i == 6: step(c, u, 1); C("بعيد عن الحرف… مترين على الأقل", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 2); C("ما ترجعش لورا وانت بتصور", 0.3, color=GREEN, px=86)
    elif i == 8: step(c, u, 3); C("ما تقعدش ولا تقف على السور", 0.3, color=GREEN, px=84)
    elif i == 9: C("والأطفال… بعيد عن حرف السطح", 0.0, color=CYAN, px=84)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.1), "drop", 0.08), (when(5, 0.5), "boom", 0.07)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s65", cfg=cfg)
