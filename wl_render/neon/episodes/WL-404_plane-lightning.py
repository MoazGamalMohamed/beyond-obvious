# -*- coding: utf-8 -*-
"""WL-404 "What If Lightning Hit Your Plane?" -- Apr 29 2027, B slot (F). Neon kit episode.

Spine: hook (every airliner is struck about once a year) -> a bolt carries ~30,000 amps -> the current stays out:
it runs along the metal skin and leaves at the tail or a wingtip -> Faraday cage: charge sits on the outside ->
planes trigger many of their own strikes -> calm payoff: inside you see a flash and hear a bang; the plane is
inspected after landing.
"""
SPEC = {
    "id": "WL-404", "slug": "plane-lightning",
    "title": "What If Lightning Hit Your Plane? ✈️",
    "lines": ["Every airliner gets hit by lightning about once a year.",
              "A single bolt carries around 30,000 amps.",
              "And yet the current doesn't come inside. It races along the metal skin and leaves from the tail or a wingtip.",
              "The plane works like a Faraday cage. The charge stays on the outside.",
              "Planes even trigger many of their own strikes, just by flying through charged clouds.",
              "Inside, you might see a flash and hear a bang. Then the flight carries on, and the plane gets checked after landing.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.28, 0.28, 0.30, 0.28, 0.30],
    "speed": 1.0,
    "sources": ["Commercial aircraft are struck on average about once a year (~once per 1,000-3,000 flight hours) (FAA; Boeing AERO; NOAA) - checked Dec 21 2026",
                "Typical lightning peak current ~30,000 A (NOAA National Severe Storms Laboratory)",
                "Current flows along the conductive skin and exits at an extremity; the fuselage acts as a Faraday cage; most aircraft strikes are triggered by the aircraft itself (FAA AC 20-155A; Boeing AERO)",
                "Aircraft are inspected after a reported strike (FAA)"],
    "next_tease": "WHY DO THESE STONES MOVE ON THEIR OWN?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_LIGHT = CW("lightning", S[0], S[0] + 1.6)
T_YEAR = CW("year", S[0], S[0] + 2.9)
T_30 = CW("30", S[1], S[1] + 1.3)
T_AMPS = CW("amps", S[1], S[1] + 2.3)
T_INSIDE = CW("inside", S[2], S[2] + 1.1)
T_SKIN = CW("skin", S[2], S[2] + 3.5)
T_TAIL = CW("tail", S[2], S[2] + 5.0)
T_FARA = CW("faraday", S[3], S[3] + 1.0)
T_OUT = CW("outside", S[3], S[3] + 3.9)
T_TRIG = CW("trigger", S[4], S[4] + 0.6)
T_CLOUD = CW("charged", S[4], S[4] + 4.1)
T_FLASH = CW("flash", S[5], S[5] + 1.3)
T_BANG = CW("bang", S[5], S[5] + 2.2)
T_CHECK = CW("checked", S[5], S[5] + 5.5)

YEL = N.YEL; JET = (210, 225, 255); SKY0, SKY1 = (16, 20, 48), (4, 5, 14)


def storm(c, t, flash=0.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(SKY0), col(SKY1)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    if flash > 0: c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col((200, 210, 255), 0.18 * flash)))


def airliner(c, x, y, s, t, a=1.0, color=JET, windows=True):
    """twin-engine airliner, side view, nose to the right; (x, y) = fuselage centre"""
    c.save(); c.translate(x, y); c.scale(s, s)
    f = skia.Path()
    f.moveTo(-300, -28); f.lineTo(230, -30); f.cubicTo(290, -30, 320, -10, 330, 6)
    f.cubicTo(320, 26, 290, 30, 230, 30); f.lineTo(-250, 30); f.cubicTo(-300, 28, -330, 10, -340, -8); f.close()
    fin = poly((-250, -28), (-320, -150), (-290, -150), (-190, -28))
    stab = poly((-280, 0), (-340, 30), (-300, 30), (-230, 4))
    wing = poly((-40, 10), (60, 10), (-60, 110), (-100, 110))
    eng = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-30, 40, 50, 74), 16, 16); ep = skia.Path(); ep.addRRect(eng)
    for p_, k in ((f, 0.18), (fin, 0.22), (stab, 0.2), (wing, 0.2), (ep, 0.25)):
        fill(c, p_, color, k * a); stroke(c, p_, color, 4 / s, a, 0.8)
    stroke(c, line((280, -14), (300, -14)), color, 3 / s, a, 0.4)                 # cockpit window
    if windows:
        for i in range(18):
            wx = -220 + i * 24
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(wx, -14, wx + 10, 0), 4, 4); wp = skia.Path(); wp.addRRect(r)
            fill(c, wp, GOLD, 0.7 * a)
    c.restore()


def skin_pts(x, y, s):
    """points along the top skin, nose -> tail tip (screen coords)"""
    pts = [(330, 6), (300, -22), (230, -30), (0, -30), (-190, -28), (-290, -150)]
    return [(x + px * s, y + py * s) for px, py in pts]


def sc_hook(c, t):
    hit = T_LIGHT
    fl = max(1 - seg(t, 0.0, 0.5), (1 - seg(t, hit, hit + 0.5)) * (t >= hit))
    storm(c, t, fl)
    N.cloud(c, 260, 640, t, 1.0, 1.4, fl); N.cloud(c, 820, 560, t, 1.0, 1.2, fl)
    px = lerp(480, 640, seg(t, 0, S[1]))
    with cam(c, 1.0, W / 2, H / 2, punch(t, hit, 14), t):
        airliner(c, px, 1100, 1.25, t)
        nose = (px + 330 * 1.25, 1100 + 6)
        if fl > 0.05:
            N.bolt(c, nose[0] - 60, 700, nose[0], nose[1], 1.0, fl, seed=4)
    text(c, "ABOUT ONCE A YEAR", W / 2, 1460, 64, YEL, seg(t, T_YEAR - 0.2, T_YEAR + 0.1))
    text(c, "EVERY AIRLINER", W / 2, 1550, 46, WHITE, seg(t, T_YEAR - 0.2, T_YEAR + 0.1), wt_="ExtraBold")
    cap(c, "LIGHTNING VS YOUR PLANE", t, -1.0, S[1] - 0.06, 320, 80, WHITE)


def sc_amps(c, t):
    fl = 1 - seg(t, S[1], S[1] + 0.6)
    storm(c, t, fl)
    N.bolt(c, 540, 380, 540, 1300, 1.0, 0.4 + 0.6 * abs(math.sin(t * 13)) ** 3, seed=9, w=16)
    n = int(30000 * eout(seg(t, T_30 - 0.2, T_AMPS)))
    text(c, "{:,} A".format(n), W / 2, 1450, 130, YEL, seg(t, T_30 - 0.3, T_30))
    text(c, "A HOME CIRCUIT: ABOUT 15 A", W / 2, 1600, 46, DIM, seg(t, T_AMPS, T_AMPS + 0.3), wt_="ExtraBold")
    cap(c, "ONE BOLT", t, S[1], S[2] - 0.06, 320, 110, WHITE)


def sc_skin(c, t):
    storm(c, t)
    x, y, s = 560, 1050, 1.5
    with cam(c, 1.0, W / 2, H / 2, 0, t):
        airliner(c, x, y, s, t)
        pts = skin_pts(x, y, s)
        p = skia.Path(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        k = seg(t, T_SKIN - 0.6, T_TAIL + 0.2)
        stroke(c, p, YEL, 7, 1.0, 1.6, trim=(0, k))
        if k > 0: stroke(c, p, WHITE, 4, 1.0, 0.6, dash=[14, 40], phase=-t * 600, trim=(0, k))
        N.bolt(c, pts[0][0], pts[0][1], pts[0][0] + 80, 500, 1.0, 1 - seg(t, S[2], S[2] + 0.8), seed=2)
        if t >= T_TAIL:
            tip = pts[-1]
            N.bolt(c, tip[0], tip[1], tip[0] - 120, 450, seg(t, T_TAIL, T_TAIL + 0.2), 1 - seg(t, T_TAIL + 0.6, S[3]), seed=6)
    text(c, "IN AT THE NOSE", 820, 1300, 40, YEL, seg(t, S[2] + 0.2, S[2] + 0.5), wt_="ExtraBold")
    text(c, "OUT AT THE TAIL", 260, 1300, 40, YEL, seg(t, T_TAIL, T_TAIL + 0.3), wt_="ExtraBold")
    text(c, "ALONG THE METAL SKIN", W / 2, 1480, 56, WHITE, seg(t, T_SKIN, T_SKIN + 0.3))
    cap(c, "IT STAYS OUTSIDE", t, S[2], S[3] - 0.06, 320, 96, WHITE)


def sc_cage(c, t):
    storm(c, t)
    cx, cy, r = W / 2, 1020, 360
    stroke(c, circle(cx, cy, r), JET, 10, 1, 1.0)
    fill(c, poly((cx - r * 0.9, cy + 120), (cx + r * 0.9, cy + 120), (cx + r * 0.9, cy + 136), (cx - r * 0.9, cy + 136)), JET, 0.4)
    for i in range(3):                                                      # seats with passengers
        sx = cx - 200 + i * 200
        watt(c, sx, cy + 120, 0.5, t, look=0.0, legs=False, blink_seed=i)
    n = 24
    for i in range(n):
        ang = i / n * 2 * math.pi + t * 0.8
        a = seg(t, S[3], S[3] + 0.5)
        text(c, "+", cx + math.cos(ang) * (r + 34), cy + math.sin(ang) * (r + 34), 40, YEL, a)
    text(c, "FARADAY CAGE", W / 2, 1520, 64, YEL, seg(t, T_FARA, T_FARA + 0.3))
    text(c, "CHARGE ON THE OUTSIDE", W / 2, 1610, 46, WHITE, seg(t, T_OUT, T_OUT + 0.3), wt_="ExtraBold")
    text(c, "INSIDE: SAFE", W / 2, 1690, 46, (110, 255, 140), seg(t, T_OUT + 0.3, T_OUT + 0.6), wt_="ExtraBold")
    cap(c, "A METAL SHIELD", t, S[3], S[4] - 0.06, 320, 104, WHITE)


def sc_trigger(c, t):
    storm(c, t, 0.3 * abs(math.sin(t * 2)))
    for i, (x, y) in enumerate(((180, 720), (540, 640), (900, 720), (360, 1400), (760, 1440))):
        N.cloud(c, x, y, t, 0.9, 1.2, 0.3)
        for j in range(3):
            text(c, "+" if i < 3 else "−", x - 60 + j * 60, y + 10, 40, YEL if i < 3 else CYAN, 0.8)
    k = seg(t, S[4], S[5])
    px = lerp(-200, 1200, k)
    airliner(c, px, 1060, 0.9, t)
    g = seg(t, T_TRIG, T_TRIG + 0.4) * (1 - seg(t, T_TRIG + 1.4, T_TRIG + 1.8))
    if g > 0:                                                                # the plane launches leaders both ways
        N.bolt(c, px + 290, 1060, px + 360, 760, g, g, seed=3, w=8)
        N.bolt(c, px - 270, 1080, px - 330, 1380, g, g, seed=8, w=8, color=CYAN)
    text(c, "THE PLANE SPARKS THE STRIKE", W / 2, 1640, 48, YEL, seg(t, T_TRIG, T_TRIG + 0.3), wt_="ExtraBold")
    cap(c, "PLANES START THEM", t, S[4], S[5] - 0.06, 320, 92, WHITE)


def sc_inside(c, t):
    storm(c, t)
    if t < T_CHECK - 0.3:
        fl = (1 - seg(t, T_FLASH, T_FLASH + 0.4)) * (t >= T_FLASH)
        for i in range(4):                                                    # cabin windows
            wx = 180 + i * 240
            r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(wx - 60, 640, wx + 60, 820), 50, 50); p = skia.Path(); p.addRRect(r)
            fill(c, p, (200, 210, 255), 0.1 + 0.8 * fl); stroke(c, p, JET, 5, 1, 0.8)
        stroke(c, line((40, 900), (W - 40, 900)), JET, 4, 0.6, 0.4)
        for i in range(3):
            watt(c, 240 + i * 300, 1340, 0.8, t, look=0.6 if i == 1 else 0.0, blink_seed=i * 0.7, fear=0.3 * fl)
        if t >= T_BANG:
            text(c, "BANG!", 640, 1000, 110, YEL, (1 - seg(t, T_BANG + 0.8, T_BANG + 1.1)), 0.8 + 0.2 * back(seg(t, T_BANG, T_BANG + 0.25)), rot=-6)
        text(c, "THE FLIGHT CARRIES ON", W / 2, 1560, 50, WHITE, seg(t, T_BANG + 0.8, T_BANG + 1.1), wt_="ExtraBold")
    else:
        stroke(c, line((-20, 1300), (W + 20, 1300)), DIM, 4, 0.8, 0.5)
        airliner(c, 470, 1170, 1.2, t)
        watt(c, 990, 1300, 0.6, t, look=-1.0, arm=(920, 1160))
        N.check(c, 540, 820, 80, seg(t, T_CHECK, T_CHECK + 0.4), 1.0)
        text(c, "CHECKED AFTER LANDING", W / 2, 1500, 52, (110, 255, 140), seg(t, T_CHECK - 0.3, T_CHECK))
    cap(c, "FLASH, BANG... FINE", t, S[5], S[6] - 0.06, 320, 92, WHITE)


def sc_follow(c, t):
    storm(c, t)
    N.cloud(c, 260, 1400, t, 0.8, 1.3); N.cloud(c, 860, 1460, t, 0.8, 1.1)
    airliner(c, lerp(400, 700, seg(t, S[6], END)), 1000, 1.25, t)
    cap(c, "SAFE IN THE STORM", t, S[6], END, 320, 100, YEL)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_amps), (S[2] - 0.04, sc_skin), (S[3] - 0.04, sc_cage),
          (S[4] - 0.04, sc_trigger), (S[5] - 0.04, sc_inside), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_LIGHT, "drop"), (S[1] - 0.04, "cut"), (T_AMPS, "ding"), (S[2] - 0.04, "cut"),
                   (T_TAIL, "pick"), (S[3] - 0.04, "cut"), (T_FARA, "land"), (S[4] - 0.04, "cut"), (T_TRIG, "ding2"),
                   (S[5] - 0.04, "cut"), (T_BANG, "drop"), (T_CHECK, "land"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], S[6], "C"), (S[6], END + 1, "Em")],
    riser=(T_30 - 0.6, T_AMPS), hush=(T_FLASH - 0.1, T_BANG + 0.3),
    sheet=[0.0, T_LIGHT + 0.2, T_YEAR + 0.4, T_AMPS + 0.5, T_INSIDE + 0.4, T_SKIN + 0.5, T_TAIL + 0.4, T_FARA + 0.4, T_OUT + 0.6,
           T_TRIG + 0.4, T_CLOUD + 0.3, T_FLASH + 0.2, T_BANG + 0.3, T_CHECK + 0.4, S[6] + 0.8])
