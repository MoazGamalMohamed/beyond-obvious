# -*- coding: utf-8 -*-
"""Physics of Danger daily short J69: pulled out of the sea, coughing, says he's fine. Even a little water in the lungs
irritates and inflames their lining; oxygen crosses into the blood with difficulty, and the symptoms can grow over the
following hours (ERC/AHA drowning guidance).
Rules: anyone rescued from drowning who coughs or breathes differently goes to hospital; stay with them and watch their
breathing and colour for hours; drowsy or blue lips -> ambulance now; never "he's fine" just because he's out.
    python fisabil/cine/shorts/s69_afterrescue.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S69_after_rescue.md")
PRE = "FS-P069"; SECTION = {3, 6, 10}
SANDC = (190, 150, 100); BLUE_LIP = (90, 120, 255)
_R = np.random.default_rng(69).random((120, 4))


def lc(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))


def beach(c, t, a=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-2000, -2000, 4000, FL)); fill(c, sk, (18, 24, 40), a)
    sea = skia.Path(); sea.addRect(skia.Rect.MakeLTRB(760, FL - 60, 4000, FL + 600)); fill(c, sea, CYAN, 0.15 * a)
    for j in range(5):
        wx = 800 + 90 * j + 30 * math.sin(t * 1.2 + j)
        stroke(c, line((wx, FL - 40 + 18 * j), (wx + 160, FL - 40 + 18 * j)), CYAN, 4, 0.5 * a, glow=0.5)
    sd = skia.Path(); sd.moveTo(-2000, FL); sd.lineTo(820, FL); sd.lineTo(980, FL + 600); sd.lineTo(-2000, FL + 600); sd.close(); fill(c, sd, SANDC, 0.45 * a)
    stroke(c, line((-2000, FL), (820, FL)), WHITE, 5, a, glow=0.3)


def sitter(c, x, t, cough=0.0, breath=0.0, lips=0.0, sleepy=0.0, a=1.0):
    """Person sitting on the ground, knees up, facing right; cough jerks the body; breath = fast chest pumping."""
    jerk = cough * max(0.0, math.sin(t * 9)) ** 4
    pump = breath * math.sin(t * 9)
    hp = (x, FL - 26)
    lean = 10 + 18 * jerk + 4 * pump - 18 * sleepy
    figure(c, hp, PS, t, a, facing=1, lean=lean, knee=(1, 1), eyes=1.0 - 0.8 * sleepy, gaze=0.3,
           feet=((x + 120, FL - 2), (x + 130, FL - 2)), hands=(point(hp, PS, 1, lean, 70, -40), point(hp, PS, 1, lean, 80, -50)), leg_len=34)
    head = point(hp, PS, 1, lean, 8, -150)
    if lips > 0.01:
        c.drawCircle(head[0] + 30, head[1] + 22, 10, skia.Paint(AntiAlias=True, Color=col(BLUE_LIP, lips * a)))
        glow_blob(c, head[0] + 30, head[1] + 22, 40, BLUE_LIP, 0.5 * lips * a)
    if cough > 0.01 and jerk > 0.3:
        for j in range(3):
            stroke(c, line((head[0] + 60 + 20 * j, head[1] + 10), (head[0] + 100 + 26 * j, head[1] + 4 - 10 * j)), WHITE, 4, jerk * a, glow=0.5)
    return hp, head


def lungs(c, cx, cy, s, t, wet=0.0, sore=0.0, a=1.0):
    """Lungs outline with airway; wet = water drops inside; sore = red inflamed glow."""
    for sg in (-1, 1):
        p = skia.Path(); x0 = cx + sg * 40 * s
        p.moveTo(x0, cy - 200 * s); p.cubicTo(x0 + sg * 200 * s, cy - 220 * s, x0 + sg * 240 * s, cy + 160 * s, x0 + sg * 160 * s, cy + 240 * s)
        p.cubicTo(x0 + sg * 60 * s, cy + 260 * s, x0, cy + 140 * s, x0, cy - 200 * s); p.close()
        fill(c, p, lc((240, 160, 180), RED, sore), (0.25 + 0.25 * sore) * a); stroke(c, p, lc((255, 190, 205), RED, sore), 7, a, glow=0.6 + sore)
    stroke(c, line((cx, cy - 380 * s), (cx, cy - 160 * s)), WHITE, 12 * s, a, glow=0.3)
    for sg in (-1, 1): stroke(c, line((cx, cy - 160 * s), (cx + sg * 90 * s, cy - 80 * s)), WHITE, 10 * s, a, glow=0.3)
    for j in range(int(10 * wet)):
        q = _R[j]; sg = -1 if j % 2 else 1
        c.drawCircle(cx + sg * (90 + 90 * q[0]) * s, cy + (40 + 160 * q[1]) * s, 12 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9 * a)))
    if sore > 0.01: glow_blob(c, cx, cy + 40 * s, 300 * s, RED, 0.3 * sore * a * (0.7 + 0.3 * math.sin(t * 4)))


def sac(c, cx, cy, t, swell=0.0, flow=1.0, a=1.0):
    """One air sac close-up: thin wall next to a blood vessel; oxygen dots hop across; swell thickens the wall red and
    slows them."""
    wall = 10 + 60 * swell
    stroke(c, circle(cx, cy, 260), lc((255, 190, 205), RED, swell), wall, a, glow=0.4 + swell)
    if swell > 0.01: c.drawCircle(cx, cy, 230, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.18 * swell * a)))
    vy = cy + 380
    stroke(c, line((cx - 420, vy), (cx + 420, vy)), RED, 60, 0.6 * a, glow=0.5)
    for j in range(8):
        ph = (t * 0.5 * flow + j / 8) % 1.0
        x = cx - 150 + 300 * _R[j][0]; y = lerp(cy + 40, vy, ph) if flow > 0.2 else cy + 120 + 60 * _R[j][1]
        c.drawCircle(x, y, 13, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9 * a)))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # they pulled him out of the sea, he's coughing, says he's fine
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.05, 1.3, k), 520, 1300, t=t); beach(c, t)
        sitter(c, 420, t, cough=1.0)
        man(c, 760, t, facing=-1, lean=20, gaze=0.7, hands=(None, (560, FL - 230)))
        man(c, 180, t, facing=1, gaze=0.5)
    elif i == 1:                                 # hours later his breathing became fast and heavy
        k = smooth(seg(u, 0.0, 0.5 * d))
        cam(c, 1.3, 540, 1300, t=t); dark(c); floor(c)
        sofa = skia.Path(); sofa.addRoundRect(skia.Rect.MakeLTRB(220, FL - 150, 860, FL), 30, 30); fill(c, sofa, (40, 40, 56)); stroke(c, sofa, WHITE, 6)
        hp, head = sitter(c, 480, t, breath=1.0)
        for j in range(3):
            ph = (t * 1.6 + j / 3) % 1.0
            glow_blob(c, head[0] + 70 + 80 * ph, head[1] + 10, 24 + 30 * ph, WHITE, 0.4 * (1 - ph))
        ring(c, 817, 1038, 80, k, "ساعات", YEL, px=40)
    elif i == 2:                                 # and the danger wasn't over
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        lungs(c, 540, 1200, 1.3, t, wet=0.6, sore=k)
    elif i == 3:                                 # when water gets into the lungs, even a little, it irritates the lining
        k = smooth(seg(u, 0.05 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        lungs(c, 540, 1200, 1.3, t, wet=k, sore=0.5 * seg(u, 0.5 * d, d))
        for j in range(3):
            ph = (t * 0.8 + j / 3) % 1.0
            c.drawCircle(540, lerp(640, 960, ph), 12, skia.Paint(AntiAlias=True, Color=col(CYAN, k * (1 - ph))))
    elif i == 4:                                 # the lung gets inflamed, and oxygen crosses into the blood with difficulty
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        sac(c, 540, 1060, t, swell=k, flow=1.0 - 0.9 * k)
    elif i == 5:                                 # and the symptoms can grow hours later, not straight away
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        x0, x1, y0 = 140, 940, 1500
        stroke(c, line((x0, y0), (x1, y0)), WHITE, 5); stroke(c, line((x0, y0), (x0, 860)), WHITE, 5)
        p = skia.Path(); p.moveTo(x0, y0 - 120)
        for m in range(1, 41):
            f = m / 40
            if f > k: break
            yy = y0 - 120 + 60 * f - 560 * max(0.0, f - 0.35) ** 1.6 * 2.2
            p.lineTo(lerp(x0, x1, f), yy)
        stroke(c, p, RED, 8, 1.0, glow=1.0)
        ring(c, 760, 1700, 80, k, "ساعات", YEL, px=40)
    elif i == 6:                                 # one: anyone rescued who coughs or breathes differently goes to hospital
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, 560, 1260, t=t); dark(c); floor(c)
        hs = skia.Path(); hs.addRect(skia.Rect.MakeLTRB(700, FL - 460, 1100, FL)); fill(c, hs, (26, 30, 40)); stroke(c, hs, WHITE, 6)
        stroke(c, line((900, FL - 400), (900, FL - 280)), GREEN, 26, 1.0, glow=1.0); stroke(c, line((840, FL - 340), (960, FL - 340)), GREEN, 26, 1.0, glow=1.0)
        x = lerp(220, 560, k)
        man(c, x, t, facing=1, walk=0.6 * (k < 1), gaze=0.4)
        man(c, x - 140, t, facing=1, walk=0.6 * (k < 1), gaze=0.5, hands=(None, (x - 40, FL - 300)))
        check(c, 560, FL - 760, 44, seg(u, 0.8 * d, 0.95 * d))
    elif i == 7:                                 # two: stay with him, watch his breathing and colour for hours
        k = smooth(seg(u, 0.05 * d, 0.95 * d))
        cam(c, 1.2, 540, 1280, t=t); dark(c); floor(c)
        hp, head = sitter(c, 420, t, breath=0.3)
        man(c, 760, t, facing=-1, lean=10, gaze=1.0)
        for j in range(4): stroke(c, line((730 - 30 * j, FL - 470 + 6 * j), (head[0] + 60, head[1])), CYAN, 3, 0.15, glow=0)
        ring(c, 340, 1022, 80, k, "ساعات", CYAN, px=40)
    elif i == 8:                                 # three: very drowsy or blue lips, call the ambulance now
        k = smooth(seg(u, 0.05 * d, 0.4 * d)); ph_ = smooth(seg(u, 0.45 * d, 0.7 * d))
        cam(c, 1.4, 540, 1300, t=t); dark(c); floor(c)
        hp, head = sitter(c, 440, t, lips=k, sleepy=k)
        phone(c, 800, FL - 380, 0.55 * ph_ + 0.01, t, ringing=ph_)
    elif i == 9:                                 # and don't say "fine" just because he's out of the water
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.2, 520, 1300, t=t); beach(c, t)
        sitter(c, 420, t, cough=0.5)
        check(c, 560, FL - 600, 44, 1.0 - seg(u, 0.25 * d, 0.4 * d))
        xmark(c, 560, FL - 600, 44, seg(u, 0.4 * d, 0.6 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("طلعوه من البحر… وقال أنا كويس", -1.0, px=82)
    elif i == 1: C("بعد كام ساعة… نفسه بقى سريع وتقيل", 0.0, px=74)
    elif i == 2: C("والخطر ما كانش خلص", 0.0, color=RED, px=100)
    elif i == 3: C("المية في الرئة… بتهيّج جدارها", 0.0, color=YEL, px=82)
    elif i == 4: C("الرئة بتلتهب… والأكسجين يعدّي بصعوبة", 0.0, color=RED, px=72)
    elif i == 5: C("الأعراض ممكن تزيد بعد ساعات", 0.0, color=YEL, px=84)
    elif i == 6: step(c, u, 1); C("بيكح أو نفسه متغير؟ المستشفى", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("خليك جنبه… وراقب نفسه ولونه", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 3); C("نعس جامد أو شفايفه زرقت؟ الإسعاف", 0.3, color=GREEN, px=72)
    elif i == 9: C("ما تقولش كويس… لمجرد إنه طلع", 0.0, color=CYAN, px=80)


def cfg():
    return cfg_default("water", sfx=[(when(2, 0.2), "drop", 0.06), (when(8, 0.5), "alarm", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s69", cfg=cfg)
