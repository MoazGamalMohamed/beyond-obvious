# -*- coding: utf-8 -*-
"""Physics of Danger daily short J89: earphones at full volume every day. Inside the ear tiny hair cells bend with the
sound and turn it into nerve signals; very loud sound bends them until they break, and they never grow back; every
small rise in level (+3 dB) halves the safe listening time (WHO Make Listening Safe).
Rules: keep the volume well below maximum; take a break after an hour; if the person next to you can hear your
earphones it's too loud; ringing ears after loud sound are a warning, rest them.
    python fisabil/cine/shorts/s89_headphones.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j01 import phone
from s48_microwave import lerp_col

SCRIPT = os.path.join(HERE, "films", "shorts", "S89_headphones.md")
PRE = "FS-P089"; SECTION = {3, 6, 10}
X0 = 420
_R = np.random.default_rng(89).random((40, 4))


def head_of(x, s=PS):
    return point(hip(x, s=s), s, 1, 0, 0, -118 - 46)


def buds(c, x, a=1.0, f=1):
    hx, hy = head_of(x)
    fill(c, circle(hx - 40 * f, hy + 10, 14), WHITE, a); stroke(c, circle(hx - 40 * f, hy + 10, 14), CYAN, 4, a, glow=0.6)


def waves(c, x, y, n, amp, t, colr=YEL, a=1.0, dirn=1, r0=40):
    for j in range(n):
        ph = (t * 1.2 + j / n) % 1.0; r = r0 + 140 * ph
        ar = skia.Path(); ar.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), (0 if dirn > 0 else 180) - 35, 70)
        stroke(c, ar, colr, 3 + 3 * amp, a * (1 - ph), glow=0.6)


def ring_tone(c, x, y, t, k, a=1.0):
    """Tinnitus: a thin high-pitched wiggle circling the head."""
    if k <= 0.01: return
    p = skia.Path()
    for m in range(181):
        an = 6.283 * m / 180; r = 150 + 8 * math.sin(an * 40 + t * 30)
        px, py = x + r * math.cos(an), y + r * math.sin(an)
        p.moveTo(px, py) if m == 0 else p.lineTo(px, py)
    stroke(c, p, RED, 3, k * a * (0.6 + 0.4 * math.sin(t * 9)), glow=0.8)


def vol_bar(c, x, y, h, k, a=1.0):
    """Vertical volume bar with the halfway mark; k = level 0..1."""
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 30, y - h, x + 30, y), 14, 14); stroke(c, b, WHITE, 5, a)
    lv = skia.Path(); lv.addRoundRect(skia.Rect.MakeLTRB(x - 20, y - h * k + 10, x + 20, y - 10), 10, 10)
    fill(c, lv, GREEN if k <= 0.5 else (YEL if k < 0.8 else RED), a)
    stroke(c, line((x - 50, y - h / 2), (x + 50, y - h / 2)), WHITE, 4, a, glow=0)


def hair_cells(c, t, amp, broken=0.0, a=1.0, n=9):
    """Row of hair cells on a membrane, swaying with the sound; broken = fraction snapped (bent over, dim)."""
    y0 = 1340
    stroke(c, line((120, y0), (960, y0)), (240, 160, 170), 14, a, glow=0.2)
    for j in range(n):
        x = 160 + 95 * j
        q = _R[j]
        br = broken > 0.01 and q[0] < broken
        sway = amp * math.sin(t * 9 + j * 0.6)
        if br:
            tip = (x + 120, y0 - 40)
            stroke(c, line((x, y0), (x + 50, y0 - 120)), DIM, 10, a, glow=0)
            stroke(c, line((x + 50, y0 - 120), tip), DIM, 8, a * 0.6, glow=0)
        else:
            tip = (x + 60 * sway, y0 - 300)
            p = skia.Path(); p.moveTo(x, y0); p.quadTo(x + 30 * sway, y0 - 150, tip[0], tip[1])
            stroke(c, p, YEL, 10, a, glow=0.5)
            for m in (-1, 0, 1): stroke(c, line(tip, (tip[0] + 18 * m + 10 * sway, tip[1] - 40)), YEL, 4, a, glow=0.4)
            fill(c, circle(x, y0 + 30, 26), (200, 120, 140), a)


def _note():
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-14, -10, 14, 10)); return p


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # earphones in, the volume all the way up, every day
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, lerp(1.25, 1.4, smooth(seg(u, 0, d))), X0 + 40, FL - 380, t=t); dark(c); floor(c)
        man(c, X0, t, facing=1, gaze=0.3, hands=(None, (X0 + 120, FL - 320)))
        buds(c, X0)
        phone(c, X0 + 130, FL - 340, 0.3, t)
        hx, hy = head_of(X0)
        waves(c, hx - 40, hy + 10, 4, 1.0, t, RED, dirn=-1)
        vol_bar(c, 780, FL - 260, 360, k)
    elif i == 1:                                 # after a few years you keep saying "what?"
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.1, 540, FL - 400, t=t); dark(c); floor(c)
        man(c, 320, t, facing=1, gaze=0.4)
        man(c, 760, t, facing=-1, gaze=0.4, hands=(None, (680, FL - 330)))
        hx, hy = head_of(320)
        waves(c, 650, hy + 20, 3, 0.4, t, WHITE, dirn=-1, r0=20)
        bub = skia.Path(); bub.addRoundRect(skia.Rect.MakeLTRB(160, hy - 300, 420, hy - 140), 50, 50); fill(c, bub, (30, 32, 42), k); stroke(c, bub, WHITE, 5, k)
        text(c, "إيه؟", 290, hy - 210, 70, YEL, k)
    elif i == 2:                                 # and a ringing in your ears that won't go quiet
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.3, X0 + 60, FL - 420, t=t); dark(c); floor(c)
        man(c, X0, t, facing=1, gaze=0.0, fear=0.4, hands=(head_of(X0), head_of(X0)))
        hx, hy = head_of(X0)
        ring_tone(c, hx, hy, t, k)
    elif i == 3:                                 # inside your ear tiny hairs move with the sound and turn it into a signal
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        hair_cells(c, t, 0.25 * k)
        for j in range(8):
            f = ((j / 8) + t * 0.8) % 1.0
            glow_blob(c, lerp(160, 960, f), 1430, 14, CYAN, 0.9 * k)
        arrow(c, 860, 1430, 1000, 1430, CYAN, 6, k, head=20)
        p = skia.Path(); p.moveTo(80, 760)
        for m in range(1, 60): p.lineTo(80 + 15 * m, 760 + 40 * math.sin(m * 0.8 + t * 9) * k)
        stroke(c, p, YEL, 5, 1.0, glow=0.6)
    elif i == 4:                                 # loud sound shakes them hard until they break, and they don't come back
        k = smooth(seg(u, 0.2 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t, shake=0.4 * (1 - k)); dark(c)
        hair_cells(c, t, lerp(0.9, 0.0, k), broken=0.6 * k)
        p = skia.Path(); p.moveTo(80, 760)
        for m in range(1, 60): p.lineTo(80 + 15 * m, 760 + 120 * math.sin(m * 0.8 + t * 9) * (1 - 0.6 * k))
        stroke(c, p, RED, 7, 1.0, glow=0.8)
    elif i == 5:                                 # every little rise in volume halves the time your ear can take
        k = seg(u, 0.05 * d, 0.85 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        for j in range(4):
            a = seg(k, j * 0.22, j * 0.22 + 0.15)
            y = 820 + 190 * j
            vol_bar_h = 60 + 40 * j
            b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(140, y + 40 - vol_bar_h, 200, y + 40), 10, 10); fill(c, b, lerp_col(YEL, RED, j / 3), a)
            w = 640 / (2 ** j)
            r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(260, y - 20, 260 + w, y + 40), 12, 12); fill(c, r, CYAN, 0.6 * a); stroke(c, r, CYAN, 4, a, glow=0.5)
        ring(c, 860, 1500, 70, k, "النص", YEL, px=40)
    elif i == 6:                                 # one: keep the volume under half
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        vol_bar(c, 540, 1500, 700, lerp(1.0, 0.42, k))
        check(c, 700, 1150, 40, seg(u, 0.65 * d, 0.85 * d))
    elif i == 7:                                 # two: an hour of listening, then a break
        k = smooth(seg(u, 0.05 * d, 0.5 * d)); k2 = smooth(seg(u, 0.55 * d, 0.8 * d))
        cam(c, 1.2, X0 + 80, FL - 400, t=t); dark(c); floor(c)
        man(c, X0, t, facing=1, gaze=0.3, hands=(None, mix(head_of(X0), (X0 + 120, FL - 260), k2)))
        if k2 < 0.95: buds(c, X0, a=1 - k2)
        ring(c, X0 + 260, FL - 600, 80, k, "ساعة", YEL, px=40)
        check(c, X0 + 260, FL - 780, 40, seg(u, 0.8 * d, 0.95 * d))
    elif i == 8:                                 # three: if the person next to you can hear your earphones, it's too loud
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.1, 540, FL - 400, t=t); dark(c); floor(c)
        man(c, 380, t, facing=1, gaze=0.2); buds(c, 380)
        man(c, 720, t, facing=-1, gaze=0.5)
        hx, hy = head_of(380)
        for j in range(4):
            f = ((t * 0.5 + j / 4) % 1.0)
            nx, ny = lerp(hx + 40, 640, f), hy - 40 * math.sin(f * 3.1); na = k * (1 - f * 0.3)
            c.save(); c.translate(nx, ny); c.rotate(-20); fill(c, _note(), YEL, na); c.restore()
            stroke(c, line((nx + 12, ny - 4), (nx + 12, ny - 56)), YEL, 5, na, glow=0.5)
            stroke(c, line((nx + 12, ny - 56), (nx + 34, ny - 42)), YEL, 5, na, glow=0.5)
        xmark(c, 540, FL - 700, 50, seg(u, 0.55 * d, 0.75 * d))
    elif i == 9:                                 # if your ears ring after loud sound, that's a warning, rest them
        k = smooth(seg(u, 0.1 * d, 0.4 * d)); k2 = smooth(seg(u, 0.5 * d, 0.85 * d))
        cam(c, 1.3, X0 + 60, FL - 420, t=t); dark(c); floor(c)
        man(c, X0, t, facing=1, gaze=0.2)
        hx, hy = head_of(X0)
        ring_tone(c, hx, hy, t, k * (1 - k2))
        glow_blob(c, hx, hy, 220, RED, 0.25 * k * (1 - k2))
        check(c, hx + 220, hy - 160, 40, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("السماعات في ودانك… والصوت على الآخر", -1.0, color=RED, px=70)
    elif i == 1: C("بعد كام سنة… بقيت تقول إيه؟ كتير", 0.0, px=74)
    elif i == 2: C("وزنة في ودانك ما بتسكتش", 0.0, color=RED, px=86)
    elif i == 3: C("شعيرات صغيرة بتتهز مع الصوت", 0.0, color=YEL, px=78)
    elif i == 4: C("الصوت العالي بيكسرها… ومش بترجع", 0.0, color=RED, px=72)
    elif i == 5: C("الصوت يعلى حبة… الوقت يقل للنص", 0.0, color=CYAN, px=72)
    elif i == 6: step(c, u, 1); C("الصوت أقل من نص الآخر", 0.3, color=GREEN, px=88)
    elif i == 7: step(c, u, 2); C("ساعة سماع… وبعدها راحة", 0.3, color=GREEN, px=88)
    elif i == 8: step(c, u, 3); C("اللي جنبك سامع؟ يبقى عالي", 0.3, color=GREEN, px=82)
    elif i == 9: C("ودانك بتزن؟ ده إنذار… ريّحها", 0.0, color=CYAN, px=80)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.15), "alarm", 0.03), (when(4, 0.4), "crackle", 0.05), (when(6, 0.4), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s89", cfg=cfg)
