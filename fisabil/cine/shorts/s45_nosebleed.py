# -*- coding: utf-8 -*-
"""Physics of Danger daily short J45: a nosebleed with the head tilted back. Gravity sends the blood back into the throat
(choking, vomiting) and hides a bleed that has not stopped. Lean forward, pinch the soft part, breathe through the mouth.
    python fisabil/cine/shorts/s45_nosebleed.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S45_nosebleed.md")
PRE = "FS-P045"; SECTION = {3, 6, 10}
BLOOD = (230, 40, 60)
_R = np.random.default_rng(45).random((60, 4))


def profile(c, x, y, s, tilt, t, a=1.0, flow=0.0, front=0.0, stomach=0.0, inner=0.0, pinch=0.0, mouth_air=0.0):
    """Side cut of a head facing right, neck base at (x, y), tilted by tilt degrees (negative = back).
    flow 0..1 blood running back down the throat; front 0..1 drops out of the nose; inner = glow of the bleed spot."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    hp = skia.Path()
    hp.moveTo(-90 * s, 0); hp.lineTo(-90 * s, -150 * s)
    hp.cubicTo(-200 * s, -230 * s, -210 * s, -520 * s, -20 * s, -560 * s)
    hp.cubicTo(150 * s, -580 * s, 210 * s, -460 * s, 190 * s, -360 * s)
    hp.lineTo(250 * s, -270 * s); hp.lineTo(195 * s, -250 * s)               # nose
    hp.lineTo(200 * s, -210 * s); hp.lineTo(185 * s, -195 * s); hp.lineTo(200 * s, -180 * s)   # lips
    hp.cubicTo(205 * s, -130 * s, 160 * s, -100 * s, 90 * s, -110 * s)        # chin
    hp.lineTo(60 * s, 0)
    fill(c, hp, (30, 30, 38), a); stroke(c, hp, WHITE, 6, a, glow=0.5)
    cav = skia.Path(); cav.moveTo(220 * s, -265 * s); cav.cubicTo(120 * s, -280 * s, 20 * s, -270 * s, -20 * s, -240 * s)
    cav.cubicTo(-50 * s, -200 * s, -40 * s, -120 * s, -30 * s, 0)
    stroke(c, cav, DIM, 26 * s, 0.6 * a, glow=0.0)
    mo = skia.Path(); mo.moveTo(185 * s, -195 * s); mo.quadTo(80 * s, -190 * s, -30 * s, -150 * s); stroke(c, mo, DIM, 10 * s, 0.5 * a)
    if inner > 0: glow_blob(c, 170 * s, -262 * s, 60 * s, BLOOD, inner * a * (0.6 + 0.4 * math.sin(t * 6)))
    if flow > 0:
        stroke(c, cav, BLOOD, 14 * s, a, glow=0.9, trim=(0, clamp(flow)) if flow < 1 else None)
    if pinch > 0:
        for sg in (-1, 1):
            fp = skia.Path(); fp.addRoundRect(skia.Rect.MakeLTRB(200 * s, -275 * s + sg * 32 * s - 14 * s, 330 * s, -275 * s + sg * 32 * s + 14 * s), 14 * s, 14 * s)
            fill(c, fp, WHITE, pinch * a)
    if mouth_air > 0:
        for j in range(3):
            ph = (t * 1.1 + j / 3) % 1.0
            arrow(c, 330 * s - 120 * s * ph, -190 * s, 260 * s - 120 * s * ph, -190 * s, CYAN, 5, mouth_air * math.sin(ph * math.pi), head=14)
    c.restore()
    if front > 0:                                         # drops from the nostril (screen space, they fall straight down)
        r = math.radians(tilt); nx = x + 215 * s * math.cos(r) + 260 * s * math.sin(r); ny = y + 215 * s * math.sin(r) - 260 * s * math.cos(r)
        for j in range(3):
            ph = (t * 1.6 + j / 3) % 1.0
            c.drawCircle(nx, ny + 260 * ph, 9 * s / 0.8, skia.Paint(AntiAlias=True, Color=col(BLOOD, front * a * (1 - ph))))
    if stomach > 0:
        st = skia.Path(); st.moveTo(x - 30 * s, y); st.lineTo(x - 30 * s, y + 380 * s)
        stroke(c, st, BLOOD, 14 * s, stomach * a, glow=0.9, trim=(0, clamp(stomach)) if stomach < 1 else None)
        bl = skia.Path(); bl.addOval(skia.Rect.MakeLTRB(x - 110 * s, y + 360 * s, x + 110 * s, y + 520 * s)); stroke(c, bl, WHITE, 6, a * seg(stomach, 0.6, 1.0))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # your nose is bleeding, so you tip your head back
        k = smooth(seg(u, 0.35 * d, 0.8 * d))
        cam(c, lerp(0.9, 1.0, k), lerp(CX, 430, k), 1060, t=t); dark(c)
        profile(c, 440, 1450, 1.2, lerp(0, -32, k), t, front=1.0, inner=0.6)
    elif i == 1:                                 # the blood stops coming out the front...
        cam(c, 1.0, 430, 1060, t=t); dark(c)
        profile(c, 440, 1450, 1.2, -32, t, front=1 - seg(u, 0.1 * d, 0.6 * d))
    elif i == 2:                                 # ...but now it runs down your throat
        cam(c, 1.0, 430, 1060, t=t); dark(c)
        profile(c, 440, 1450, 1.2, -32, t, flow=seg(u, 0.1 * d, 0.8 * d), inner=1.0)
    elif i == 3:                                 # head back: gravity takes the blood backwards
        cam(c, 1.0, 430, 1060, t=t); dark(c)
        profile(c, 440, 1450, 1.2, -32, t, flow=1.0, inner=1.0)
        k = seg(u, 0.1 * d, 0.4 * d)
        arrow(c, 830, 760, 830, 1060, YEL, 9, k, head=26)
        for j in range(3):
            ph = (u * 0.8 + j / 3) % 1.0
            arrow(c, 520 - 140 * ph, 1040 + 60 * ph, 470 - 140 * ph, 1060 + 60 * ph, BLOOD, 6, k * math.sin(ph * math.pi), head=16)
    elif i == 4:                                 # into the throat: you can choke on it, or it upsets your stomach
        cam(c, 0.85, CX, 1180, t=t, shake=4 * seg(u, 0.5 * d, 0.6 * d)); dark(c)
        profile(c, 440, 1350, 1.0, -32, t, flow=1.0, inner=1.0, stomach=seg(u, 0.1 * d, 0.7 * d))
        for j in range(3):
            ph = (u * 1.5 + j / 3) % 1.0
            stroke(c, line((620 + 40 * j, 1080 - 60 * ph), (660 + 40 * j, 1060 - 60 * ph)), RED, 5, seg(u, 0.5 * d, 0.6 * d) * (1 - ph))
    elif i == 5:                                 # the bleed has not stopped - you just cannot see it
        k = seg(u, 0.1 * d, 0.5 * d)
        cam(c, lerp(1.0, 1.2, smooth(k)), 420, lerp(1060, 1090, smooth(k)), t=t); dark(c)
        profile(c, 440, 1450, 1.2, -32, t, flow=1.0, inner=1.0)
    elif i == 6:                                 # one: tip your head a little forward
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, lerp(430, CX, smooth(seg(u, 0.1 * d, 0.5 * d))), 1060, t=t); dark(c)
        profile(c, 440, 1450, 1.2, lerp(-32, 14, k), t, front=seg(k, 0.6, 1.0), inner=1.0)
        bw = skia.Path(); bw.moveTo(700, 1500); bw.lineTo(730, 1580); bw.lineTo(870, 1580); bw.lineTo(900, 1500); stroke(c, bw, WHITE, 6, k)
        check(c, 860, 760, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: press the soft part of your nose for ten minutes without letting go
        k = seg(u, 0.2 * d, 0.95 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        profile(c, 400, 1450, 1.2, 14, t, inner=1.0 - k, pinch=seg(u, 0.05 * d, 0.2 * d))
        ring(c, 820, 1450, 120, k, ar_num(10), GREEN)
    elif i == 8:                                 # three: breathe through your mouth while you wait
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        profile(c, 400, 1450, 1.2, 14, t, pinch=1.0, mouth_air=seg(u, 0.1 * d, 0.3 * d))
        check(c, 860, 760, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # and if it goes on past twenty minutes, go to the emergency room
        k = seg(u, 0.05 * d, 0.5 * d)
        cam(c, 1.0, CX, 1060, t=t); dark(c); floor(c, FL)
        ring(c, 330, 1000, 150, k, ar_num(20), RED)
        hospital(c, 560, seg(u, 0.5 * d, 0.7 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("مناخيرك بتنزف… فرجعت راسك لورا", -1.0, px=80)
    elif i == 1: C("الدم بطل ينزل من قدام", 0.0, color=YEL, px=100)
    elif i == 2: C("بس بقى بينزل في زورك", 0.0, color=RED, px=100)
    elif i == 3: C("الدم بيمشي لورا مع الجاذبية", 0.0, color=YEL, px=86)
    elif i == 4: C("ممكن تشرق بيه… أو يقلب معدتك", 0.0, color=RED, px=82)
    elif i == 5: C("النزيف ما وقفش… انت مش شايفه", 0.0, color=RED, px=84)
    elif i == 6: step(c, u, 1); C("ميل راسك لقدام شوية", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("اضغط على الجزء الطري عشر دقايق", 0.3, color=GREEN, px=80)
    elif i == 8: step(c, u, 3); C("اتنفس من بقك", 0.3, color=GREEN, px=110)
    elif i == 9: C("أكتر من عشرين دقيقة؟ الطوارئ", 0.0, color=YEL, px=84)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.2), "drop", 0.06), (when(4, 0.5), "boom", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s45", cfg=cfg)
