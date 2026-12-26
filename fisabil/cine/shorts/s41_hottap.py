# -*- coding: utf-8 -*-
"""Physics of Danger daily short J41: the hot tap at 60 degrees. Adult skin burns deep in about 5 s at 60 C; a child's
thinner skin burns faster. Run cold first, test with the elbow, never leave a child alone in the bath.
    python fisabil/cine/shorts/s41_hottap.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s19_bath import bathroom, tub_back, tub_front, TUB, WTR
from s12_fryer import thermo, deg
from s39_balcony import kid
from rig import forearm

SCRIPT = os.path.join(HERE, "films", "shorts", "S41_hot_tap.md")
PRE = "FS-P041"; SECTION = {3, 6, 10}
HOT = (255, 110, 70); COLD = (120, 200, 255); WARM = (190, 200, 235)
SPOUT = (560, FL - 400)                                     # tap at the left end of the tub, pouring down into it
KB, KR = (470, FL - 500), (590, FL - 500)                   # cold (blue) and hot (red) knobs
KX = 760; KSS = 1.4                                         # the child sitting in the tub
_R = np.random.default_rng(41).random((60, 4))


def tap(c, a=1.0, cold=0.0, hot=0.0):
    p = skia.Path(); p.moveTo(TUB[0] + 20, FL - 420); p.lineTo(SPOUT[0] - 10, FL - 420); p.lineTo(SPOUT[0], SPOUT[1])
    stroke(c, p, WHITE, 14, a, glow=0.5)
    stroke(c, line((KB[0], KB[1] + 30), (KB[0], FL - 420)), WHITE, 8, a); stroke(c, line((KR[0], KR[1] + 30), (KR[0], FL - 420)), WHITE, 8, a)
    for (x, y), colr, k in ((KB, COLD, cold), (KR, HOT, hot)):
        stroke(c, circle(x, y, 34), colr, 7, a, glow=0.8)
        an = math.radians(-90 + 120 * k)
        stroke(c, line((x - 30 * math.cos(an), y - 30 * math.sin(an)), (x + 30 * math.cos(an), y + 30 * math.sin(an))), colr, 7, a)

def stream(c, t, colr, k=1.0, a=1.0, hot=0.0):
    if k <= 0: return
    y1 = lerp(SPOUT[1], WTR, k)
    p = skia.Path(); p.moveTo(*SPOUT)
    for m in range(1, 11):
        y = lerp(SPOUT[1], y1, m / 10); p.lineTo(SPOUT[0] + 3 * math.sin(t * 20 + m), y)
    stroke(c, p, colr, 16, a, glow=1.0); stroke(c, p, WHITE, 4, 0.5 * a, glow=0)
    if hot > 0:                                             # steam: soft rising wisps, no noise
        for j in range(8):
            q = _R[j]; ph = (t * 0.4 + q[0]) % 1.0
            x = SPOUT[0] + (q[1] - 0.5) * 160 + 30 * math.sin(t + j); y = WTR - 40 - 420 * ph
            c.drawCircle(x, y, 40 + 60 * ph, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.08 * hot * a * math.sin(ph * math.pi)),
                                                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24)))

def child(c, t, hand=None, fear=0.0, a=1.0):
    hp = (KX, WTR + 30)
    g = kid(c, hp, KSS, t, a, f=-1, hands=(None, hand), feet=((KX - 70, WTR + 50), (KX - 90, WTR + 56)), fear=fear, gaze=-0.6)
    return g

def parent(c, x, t, a=1.0, **kw):
    man(c, x, t, a=a, facing=1, arm_len=60, **kw)

def layers(c, x0, x1, y0, thick, burn, a=1.0):
    """Skin cross-section: outer skin, inner skin, fat. burn 0..1 = how deep the burn front has gone (of thick)."""
    ys = [y0, y0 + thick * 0.15, y0 + thick * 0.6, y0 + thick]
    for j, colr in enumerate(((255, 200, 180), (230, 140, 140), (250, 220, 150))):
        r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(x0, ys[j], x1, ys[j + 1])); fill(c, r, colr, 0.25 * a); stroke(c, r, colr, 4, a)
    if burn > 0:
        bd = y0 + thick * clamp(burn)
        r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(x0, y0, x1, bd)); fill(c, r, RED, 0.45 * a)
        stroke(c, line((x0, bd), (x1, bd)), RED, 8, a, glow=1.2)
    stroke(c, line((x0, y0), (x1, y0)), HOT, 6, a, glow=0.8)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # bathing your son, you open the hot tap all the way
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, lerp(1.0, 1.15, k), 600, 1250, t=t); bathroom(c, t); tub_back(c)
        child(c, t)
        tap(c, hot=k); stream(c, t, HOT, seg(u, 0.5 * d, 0.65 * d), hot=seg(u, 0.6 * d, d))
        tub_front(c, t)
        parent(c, 300, t, lean=12, gaze=0.5, hands=((KR[0] - 26, KR[1] + 10), None))   # far hand: arm behind the head
    elif i == 1:                                 # he reaches out... before you test the water
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.6, 640, 1170, t=t); bathroom(c, t); tub_back(c)
        tap(c, hot=1); stream(c, t, HOT, 1, hot=1)
        child(c, t, hand=(lerp(KX - 60, SPOUT[0] + 16, k), lerp(WTR - 30, WTR - 120, k)))
        tub_front(c, t)
    elif i == 2:                                 # in one second, his skin is burned
        k = seg(u, 0.05 * d, 0.25 * d)
        cam(c, 2.0, 620, 1140, t=t, shake=8 * k * (1 - seg(u, 0.3 * d, 0.6 * d))); bathroom(c, t); tub_back(c)
        tap(c, hot=1); stream(c, t, HOT, 1, hot=1)
        hand = (lerp(SPOUT[0] + 16, KX - 130, smooth(seg(u, 0.15 * d, 0.4 * d))), WTR - 70)
        child(c, t, hand=hand, fear=k)
        glow_blob(c, hand[0], hand[1], 110, RED, 0.7 * k * (0.7 + 0.3 * math.sin(t * 10)))
        tub_front(c, t)
        c.drawPaint(skia.Paint(Color=col(RED, 0.18 * k * (1 - seg(u, 0.3 * d, d)))))
    elif i == 3:                                 # the heater can put out water at 60 degrees
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1060, t=t); dark(c); floor(c, FL)
        tk = skia.Path(); tk.addRoundRect(skia.Rect.MakeLTRB(160, 720, 460, 1380), 60, 60); fill(c, tk, (30, 26, 24), 1.0); stroke(c, tk, WHITE, 7, 1.0, glow=0.5)
        for j in range(4): stroke(c, line((200, 1300 - 26 * j), (420, 1300 - 26 * j)), HOT, 6, 0.8 * (0.6 + 0.4 * math.sin(t * 4 + j)), glow=1.0)
        pp = skia.Path(); pp.moveTo(310, 720); pp.lineTo(310, 640); pp.lineTo(620, 640); pp.lineTo(620, 760); stroke(c, pp, HOT, 12, 1.0, glow=0.9)
        thermo(c, 800, 1460, 720, 0.6 * k, "", HOT)
        tx(c, deg(60), 930, 1460 - 690 * 0.6 * k, 84, HOT, 1.0, 1, maxw=200)   # beside the tube, not on it
    elif i == 4:                                 # at that heat, your hand burns deep in five seconds
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = seg(u, 0.1 * d, 0.95 * d)
        hx, hy = 540, 800                        # the hand under the hot water, and its skin seen close up below
        p = skia.Path(); p.moveTo(hx, 560)
        for m in range(1, 11): p.lineTo(hx + 3 * math.sin(t * 20 + m), lerp(560, hy - 26, m / 10))
        stroke(c, p, HOT, 16, 1.0, glow=1.0); stroke(c, p, WHITE, 4, 0.5, glow=0)
        stroke(c, line((820, 530), (hx + 10, 530)), WHITE, 14, 1.0); stroke(c, line((hx + 10, 530), (hx, 570)), WHITE, 14, 1.0)
        from rig import _limb
        _limb(c, (-160, hy + 60), (110, hy + 32), (hx - 100, hy + 2), 72, WHITE, 1.0)
        palm(c, hx - 120, hy, 1.6, ang=0)
        glow_blob(c, hx, hy - 10, 120, RED, 0.25 + 0.6 * k)
        for j in range(6):
            ph = (t * 1.5 + j / 6) % 1.0
            c.drawCircle(hx + 120 * (j / 5 - 0.5) * 2, hy + 40 + 90 * ph, 7, skia.Paint(AntiAlias=True, Color=col(HOT, 1 - ph)))
        z = seg(u, 0.05 * d, 0.2 * d)
        for x0, x1 in ((hx - 30, 160), (hx + 30, 920)): stroke(c, line((x0, hy + 20), (x1, 1010)), WHITE, 3, 0.6 * z, glow=0, dash=(14, 10))
        layers(c, 160, 920, 1010, 420, k, z)
        n = min(5, 1 + int(k * 5))
        ring(c, CX, 1590, 100, k, ar_num(n), YEL)
    elif i == 5:                                 # a child's skin is much thinner, so it burns faster
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = seg(u, 0.15 * d, 0.95 * d)
        figure(c, (300, 900), 1.0, t, 1.0, facing=0, glow=False)
        kid(c, (780, 930), 1.0, t, f=0)
        layers(c, 120, 480, 1080, 520, k * 0.9 / 1.0)
        layers(c, 600, 960, 1080, 260, k * 0.9 * 2.0)
        if k * 1.8 >= 1.0: glow_blob(c, 780, 1340, 160, RED, 0.5)
    elif i == 6:                                 # one: open the cold first, then add hot
        k1 = smooth(seg(u, 0.05 * d, 0.35 * d)); k2 = smooth(seg(u, 0.5 * d, 0.8 * d))
        cam(c, 1.7, 540, 1110, t=t); bathroom(c, t); tub_back(c)
        tap(c, cold=k1, hot=0.5 * k2)
        colr = tuple(int(lerp(COLD[j], WARM[j], k2)) for j in range(3))
        stream(c, t, colr, seg(u, 0.25 * d, 0.4 * d))
        tub_front(c, t)
        hx = KB if u < 0.45 * d else KR
        if u < 0.45 * d: forearm(c, (hx[0] - 700, hx[1] + 600), (hx[0] - 40, hx[1] + 30), 0.9, cup=0.6)
        else: forearm(c, (hx[0] + 460, hx[1] + 260), (hx[0] + 45, hx[1] + 30), 0.9, cup=0.6)   # from the right, clear of the cold knob
        check(c, 760, 980, 42, seg(u, 0.85 * d, d))
    elif i == 7:                                 # two: test the water with your elbow before the child goes in
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        wl = 1300
        wt_ = skia.Path(); wt_.addRect(skia.Rect.MakeLTRB(-100, wl, W + 100, H + 200)); fill(c, wt_, WARM, 0.18)
        stroke(c, line((-100, wl + 4 * math.sin(t * 3)), (W + 100, wl - 4 * math.sin(t * 3))), WARM, 6, 1.0, glow=0.8)
        el = (lerp(520, 520, k), lerp(1100, wl + 20, k))
        forearm(c, el, (880, lerp(900, 980, k)), 1.3, cup=0.2)
        from rig import _limb
        _limb(c, (-160, lerp(640, 700, k)), ((el[0] - 160) / 2, (lerp(640, 700, k) + el[1]) / 2), el, 1.3 * 64, WHITE, 1.0)
        for j in range(2):
            ph = (u * 1.2 + j * 0.5) % 1.0
            c.drawOval(skia.Rect.MakeLTRB(el[0] - 120 * ph, wl - 14 * ph, el[0] + 120 * ph, wl + 14 * ph),
                       skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color=col(WARM, (1 - ph) * k)))
        check(c, 860, 720, 50, seg(u, 0.65 * d, 0.85 * d))
    elif i == 8:                                 # three: never leave a child alone in the bath
        cam(c, 1.1, 600, 1230, t=t); bathroom(c, t); tub_back(c)
        tap(c); child(c, t)
        tub_front(c, t)
        hp = (300, FL - 70)                       # kneeling beside the tub
        figure(c, hp, PS, t, 1.0, facing=1, gaze=0.5, feet=((hp[0] - 60, FL), (hp[0] + 40, FL)), knee=(1, 1),
               hands=(None, (TUB[0] + 10, TUB[2] - 6)))
        eye = point(hp, PS, 1, 0, 30, -190)
        stroke(c, line(eye, (KX - 20, WTR - 160)), GREEN, 4, 0.9 * seg(u, 0.1 * d, 0.3 * d), glow=0.8, dash=(16, 10))
        glow_blob(c, KX, WTR - 120, 140, GREEN, 0.25 * seg(u, 0.3 * d, 0.5 * d))
    elif i == 9:                                 # if it burns: lukewarm water on it for twenty minutes
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        sp = (420, 700)
        stroke(c, line((120, 640), (sp[0] - 10, 640)), WHITE, 14, 1.0); stroke(c, line((sp[0] - 10, 640), sp), WHITE, 14, 1.0)
        p = skia.Path(); p.moveTo(*sp)
        for m in range(1, 11): p.lineTo(sp[0] + 3 * math.sin(t * 20 + m), lerp(sp[1], 1080, m / 10))
        stroke(c, p, WARM, 16, 1.0, glow=1.0)
        from rig import _limb
        _limb(c, (-160, 1180), (0, 1146), (320, 1112), 72, WHITE, 1.0)
        palm(c, 300, 1110, 1.6, ang=0)
        glow_blob(c, 420, 1100, 90, RED, 0.35 * (1 - k))
        for j in range(6):
            ph = (t * 1.5 + j / 6) % 1.0
            c.drawCircle(420 + 120 * (j / 5 - 0.5) * 2, 1140 + 260 * ph, 7, skia.Paint(AntiAlias=True, Color=col(WARM, 1 - ph)))
        ring(c, 790, 1200, 130, k, ar_num(20), CYAN)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("فتحت الحنفية السخنة على الآخر", -1.0, px=80)
    elif i == 1: C("مد إيده… قبل ما تجرب المية", 0.0, color=RED, px=86)
    elif i == 2: C("في ثانية… إيده اتحرقت", 0.0, color=RED, px=100)
    elif i == 3: C("السخان: مية على " + deg(60), 0.0, color=YEL, px=96)
    elif i == 4: C("إيدك تتحرق في خمس ثواني", 0.0, color=RED, px=96)
    elif i == 5: C("بشرة الطفل أرق… بيتحرق أسرع", 0.0, color=YEL, px=84)
    elif i == 6: step(c, u, 1); C("البارد الأول… وبعدين السخن", 0.3, color=GREEN, px=86)
    elif i == 7: step(c, u, 2); C("جرب المية بكوعك", 0.3, color=GREEN, px=100)
    elif i == 8: step(c, u, 3); C("ما تسيبش طفل لوحده في البانيو", 0.3, color=GREEN, px=80)
    elif i == 9: C("مية فاترة عشرين دقيقة", 0.0, color=CYAN, px=96)


def cfg():
    return cfg_default("tense", sfx=[(when(0, 0.5), "whoosh", 0.05), (when(2, 0.1), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s41", cfg=cfg)
