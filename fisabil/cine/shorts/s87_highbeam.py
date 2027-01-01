# -*- coding: utf-8 -*-
"""Physics of Danger daily short J87: oncoming high beams at night. At night the pupil opens wide to gather light, so a
strong beam floods the eye and bleaches the image; after the car passes the eye needs seconds to recover (glare
recovery, longer with age).
Rules: don't look into the lights, look at the line on the right edge of the road; slow down until your eyes recover;
dip your own beams for oncoming cars; keep windscreen and glasses clean (dirt scatters the light into more glare).
    python fisabil/cine/shorts/s87_highbeam.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j07 import car_top
from s10_pressure import gauge
from s82_sungaze import pov

SCRIPT = os.path.join(HERE, "films", "shorts", "S87_high_beams.md")
PRE = "FS-P087"; SECTION = {3, 6, 10}
BEAM = (255, 240, 190)
RL, RR = 260, 820                                           # road edges (top view)
MID = 540
_R = np.random.default_rng(87).random((60, 4))


def road(c, t, speed=0.0, edge=0.0, a=1.0):
    c.drawPaint(skia.Paint(Color=skia.Color(8, 10, 16)))
    r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(RL, 0, RR, 1920)); fill(c, r, (22, 24, 30), a)
    for x in (RL, RR): stroke(c, line((x, 0), (x, 1920)), WHITE, 6, a, glow=0.2)
    if edge > 0.01: stroke(c, line((RR - 14, 0), (RR - 14, 1920)), GREEN, 12, edge * a, glow=1.0)
    for j in range(10):
        y = ((j * 220 + t * 700 * speed) % 2200) - 140
        stroke(c, line((MID, y), (MID, y + 110)), YEL, 8, 0.7 * a, glow=0.2)


def beams(c, x, y, ang, length, spread, a=1.0, colr=BEAM):
    """Headlight cone from (x, y) toward ang (deg)."""
    r = math.radians(ang)
    for k in (1.0, 0.6, 0.3):
        p = skia.Path(); p.moveTo(x, y)
        for s in (-1, 1):
            rr = r + s * math.radians(spread * k)
            p.lineTo(x + length * math.cos(rr), y + length * math.sin(rr))
        p.close(); fill(c, p, colr, 0.10 * a)
    glow_blob(c, x + 0.3 * length * math.cos(r), y + 0.3 * length * math.sin(r), length * 0.35, colr, 0.25 * a)


def oncoming(c, x, y, hi=1.0, a=1.0):
    car_top(c, x, y, 90, a=a)
    beams(c, x, y + 170, 90, lerp(420, 1000, hi), lerp(16, 26, hi), a)
    for hx in (x - 48, x + 48): glow_blob(c, hx, y + 170, 50, WHITE, (0.5 + 0.5 * hi) * a)


def mine(c, x, y, hi=0.0, a=1.0):
    car_top(c, x, y, -90, a=a, color=CYAN)
    beams(c, x, y - 170, -90, lerp(420, 900, hi), lerp(16, 24, hi), 0.7 * a)


def ped(c, x, y, a=1.0, seen=1.0):
    fill(c, circle(x, y, 34), WHITE, a * lerp(0.25, 1.0, seen)); stroke(c, circle(x, y, 34), WHITE, 4, a * lerp(0.2, 1, seen))
    fill(c, circle(x, y - 46, 18), WHITE, a * lerp(0.25, 1.0, seen))


def windscreen(c, t, glare=0.0, dirt=0.0, a=1.0):
    """Driver's view through the windscreen at night: road ahead, oncoming lights, glare whiting out the view."""
    dark(c)
    ws = skia.Path(); ws.moveTo(120, 640); ws.lineTo(960, 640); ws.lineTo(1040, 1300); ws.lineTo(40, 1300); ws.close()
    fill(c, ws, (12, 14, 22), a); stroke(c, ws, WHITE, 8, a)
    c.save(); c.clipPath(ws, doAntiAlias=True)
    rd = skia.Path(); rd.moveTo(500, 900); rd.lineTo(580, 900); rd.lineTo(1000, 1300); rd.lineTo(80, 1300); rd.close(); fill(c, rd, (30, 32, 40), a)
    stroke(c, line((540, 900), (540, 1300)), YEL, 5, 0.6 * a, glow=0)
    for hx in (470, 510): glow_blob(c, hx, 910, 40 + 500 * glare, WHITE, (0.6 + 0.4 * glare) * a)
    if dirt > 0.01:
        for j in range(40):
            q = _R[j]; dx, dy = 140 + q[0] * 800, 680 + q[1] * 580
            d2 = math.hypot(dx - 490, dy - 910)
            glow_blob(c, dx, dy, 10 + 14 * q[2], WHITE, dirt * a * clamp(1.4 - d2 / 500) * (0.5 + 0.5 * glare))
    c.drawPaint(skia.Paint(Color=skia.Color4f(1, 1, 1, clamp(glare * 0.85) * a)))
    c.restore()
    stroke(c, line((300, 1300), (300, 1500)), DIM, 10, a, glow=0)
    whl = skia.Path(); whl.addArc(skia.Rect.MakeLTRB(150, 1360, 450, 1660), 200, 140); stroke(c, whl, WHITE, 14, a)


def iris(c, x, y, r, pupil, a=1.0):
    fill(c, circle(x, y, r * 1.6), (230, 230, 235), 0.9 * a)
    fill(c, circle(x, y, r), (60, 110, 90), a); stroke(c, circle(x, y, r), WHITE, 5, a)
    for j in range(16):
        an = 6.283 * j / 16
        stroke(c, line((x + r * pupil * math.cos(an), y + r * pupil * math.sin(an)), (x + r * 0.95 * math.cos(an), y + r * 0.95 * math.sin(an))), (120, 180, 150), 3, a, glow=0)
    fill(c, circle(x, y, r * pupil), (6, 6, 8), a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # driving at night, the car coming has its high beams on
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.0, CX, 1150, t=t); road(c, t, speed=0.5)
        oncoming(c, 400, lerp(780, 1000, k))
        mine(c, 680, 1560)
    elif i == 1:                                 # your eyes went blind for a moment
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1050, t=t); windscreen(c, t, glare=k)
    elif i == 2:                                 # and you didn't see the man crossing
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); road(c, t, speed=0.5)
        oncoming(c, 400, lerp(900, 1500, k), a=1 - seg(u, 0.6 * d, 0.9 * d))
        px = lerp(860, 700, smooth(seg(u, 0.0, 0.8 * d)))
        ped(c, px, 980, seen=seg(u, 0.6 * d, 0.75 * d))
        mine(c, 680, lerp(1600, 1220, k))
        glow_blob(c, 540, 960, 900, RED, 0.14 * seg(u, 0.7 * d, 0.85 * d))
    elif i == 3:                                 # at night your pupil opens all the way to gather more light
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        iris(c, 540, 1120, 230, lerp(0.3, 0.85, k))
        for j in range(5):
            f = ((t * 0.5 + j / 5) % 1.0)
            arrow(c, 540 + 230 * 0.3 * math.cos(j * 1.256), 1120 + 230 * 0.3 * math.sin(j * 1.256),
                  540 + 230 * 0.8 * math.cos(j * 1.256), 1120 + 230 * 0.8 * math.sin(j * 1.256), YEL, 5, seg(u, 0.2 * d, 0.5 * d) * (1 - seg(u, 0.7 * d, 0.9 * d)), head=14)
    elif i == 4:                                 # so the strong light floods your eye and the picture goes white
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.0, CX, 1060, t=t); pov(c, t, blot=0.0)
        c.save(); fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(90, 560, 990, 1560), 40, 40); c.clipPath(fr, doAntiAlias=True)
        c.drawPaint(skia.Paint(Color=skia.Color4f(1, 1, 0.92, 0.92 * k))); c.restore()
    elif i == 5:                                 # after the car passes, your eye needs seconds to see again
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1060, t=t); pov(c, t, blot=0.0)
        c.save(); fr = skia.Path(); fr.addRoundRect(skia.Rect.MakeLTRB(90, 560, 990, 1560), 40, 40); c.clipPath(fr, doAntiAlias=True)
        c.drawPaint(skia.Paint(Color=skia.Color4f(1, 1, 0.92, 0.92 * (1 - k)))); c.restore()
        ring(c, 860, 1700, 80, k, "ثواني", YEL, px=40)
    elif i == 6:                                 # one: don't look into the light, look at the line on the right edge
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); road(c, t, speed=0.4, edge=k)
        oncoming(c, 400, 820)
        mine(c, 680, 1560)
        for j in range(8):
            f0, f1 = j / 8, (j + 0.5) / 8
            stroke(c, line((lerp(690, RR - 14, f0), lerp(1460, 1100, f0)), (lerp(690, RR - 14, f1), lerp(1460, 1100, f1))), GREEN, 5, k, glow=0.6)
        check(c, 960, 1100, 40, seg(u, 0.6 * d, 0.8 * d))
    elif i == 7:                                 # two: slow down until your eyes come back
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); road(c, t, speed=lerp(0.6, 0.15, k))
        mine(c, 680, 1560)
        gauge(c, 380, 1300, 130, lerp(0.85, 0.3, k))
        check(c, 380, 1080, 40, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: you too, dip your lights as soon as you see a car coming
        k = smooth(seg(u, 0.35 * d, 0.55 * d))
        cam(c, 1.0, CX, 1150, t=t); road(c, t, speed=0.5)
        oncoming(c, 400, lerp(760, 900, smooth(seg(u, 0.0, d))), hi=0.0)
        mine(c, 680, 1560, hi=1 - k)
        check(c, 960, 1300, 40, seg(u, 0.65 * d, 0.85 * d))
    elif i == 9:                                 # keep the glass and your glasses clean, dirt adds to the glare
        k = smooth(seg(u, 0.4 * d, 0.75 * d))
        cam(c, 1.0, CX, 1050, t=t); windscreen(c, t, glare=0.35, dirt=1 - k)
        wx = lerp(140, 940, k)
        stroke(c, line((wx, 660), (wx - 60, 1290)), CYAN, 10, (k > 0.01) * (1 - seg(u, 0.75 * d, 0.85 * d)), glow=0.6)
        check(c, 880, 560, 40, seg(u, 0.8 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i in (0, 1, 2, 6, 7, 8):                           # quiet band behind the caption: no road line or dust colour under the words
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 560), skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [(0, 0), (0, 560)], [col((12, 10, 10), 0.9), col((12, 10, 10), 0.9), col((12, 10, 10), 0.0)], [0.0, 0.72, 1.0])))
    if i == 0: C("سايق بالليل… والنور العالي في عينك", -1.0, color=YEL, px=74)
    elif i == 1: C("عينك اتعمت شوية", 0.0, px=100)
    elif i == 2: C("وما شفتش الراجل اللي بيعدي", 0.0, color=RED, px=80)
    elif i == 3: C("نني عينك بالليل مفتوح على الآخر", 0.0, color=YEL, px=74)
    elif i == 4: C("النور القوي بيغرق عينك… والصورة تبيض", 0.0, color=YEL, px=66)
    elif i == 5: C("عينك محتاجة ثواني عشان ترجع تشوف", 0.0, color=CYAN, px=70)
    elif i == 6: step(c, u, 1); C("بص على الخط اللي على اليمين", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("هدي السرعة… واستنى عينك ترجع", 0.3, color=GREEN, px=78)
    elif i == 8: step(c, u, 3); C("وطي نورك أول ما تشوف عربية جاية", 0.3, color=GREEN, px=70)
    elif i == 9: C("الإزاز والنضارة نضاف", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("tense", sfx=[(when(1, 0.05), "rise", 0.06), (when(2, 0.7), "boom", 0.08), (when(6, 0.3), "click", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s87", cfg=cfg)
