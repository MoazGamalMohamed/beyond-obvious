# -*- coding: utf-8 -*-
"""WL-364 "What If a Gamma-Ray Burst Hit Earth?" -- Apr 09 2027, B slot. Neon kit episode (fear beat, calm end).

Spine: hook (2022: a burst ~2 billion light-years away shook Earth's upper atmosphere) -> the BOAT, brightest of all
time -> dying giant stars fire two narrow beams -> within a few thousand light-years and aimed at us it could strip
much of the ozone layer -> hypothesis: may have helped the Ordovician extinction ~440 Myr ago -> calm payoff: rare,
must hit dead on, no nearby star known to be ready.
"""
SPEC = {
    "id": "WL-364", "slug": "gamma-ray-burst",
    "title": "What If a Gamma-Ray Burst Hit Earth? 💥",
    "lines": ["In 2022, a gamma-ray burst from about two billion light-years away shook Earth's upper atmosphere.",
              "It was the brightest burst ever seen, nicknamed the BOAT: brightest of all time.",
              "Most come from dying giant stars, firing two narrow beams across space.",
              "If one fired at us from a few thousand light-years away, it could strip away much of our ozone.",
              "One may have helped cause a mass extinction, four hundred and forty million years ago.",
              "But they're rare, the beam must hit us dead on, and no nearby star is known to be ready.",
              "Follow for a new what if, every day."],
    "say": {1: "It was the brightest burst ever seen, nicknamed the boat: brightest of all time."},
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["GRB 221009A, 9 Oct 2022, z = 0.151 (~2.4 billion light-years; 'about two billion'); 'BOAT', brightest of all time (Burns et al. 2023, ApJL 946, L31)",
                "It disturbed Earth's ionosphere (Pal et al. 2023, Nature Communications 14, 3135)",
                "Long GRBs: collapse of massive stars, jetted into two narrow beams",
                "A GRB within ~2 kpc (~6,500 ly) aimed at Earth could deplete ~1/3 of global ozone; proposed link to the late-Ordovician extinction ~440-445 Myr ago (Melott et al. 2004, Int J Astrobiology; Thomas et al. 2005) -- a hypothesis",
                "Rate: rare in the Milky Way; no known nearby progenitor is aimed at Earth"],
    "next_tease": "WHY WOULD BUBBLES FALL DOWN IN A DRINK?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_GAMMA = CW("gamma", S[0], S[0] + 2.0)
T_BIL = CW("billion", S[0], S[0] + 3.7)
T_SHOOK = CW("shook", S[0], S[0] + 5.4)
T_UPPER = CW("upper", S[0], S[0] + 6.2)
T_BRIGHT = CW("brightest", S[1], S[1] + 0.3)
T_BOAT = CW("boat", S[1], S[1] + 2.8)
T_DYING = CW("dying", S[2], S[2] + 0.5)
T_BEAMS = CW("beams", S[2], S[2] + 3.4)
T_FIRED = CW("fired", S[3], S[3] + 0.2)
T_THOU = CW("thousand", S[3], S[3] + 1.6)
T_STRIP = CW("strip", S[3], S[3] + 3.9)
T_OZONE = CW("ozone", S[3], S[3] + 5.2)
T_EXT = CW("extinction", S[4], S[4] + 2.0)
T_440 = CW("440", S[4], S[4] + 3.2)
T_RARE = CW("rare", S[5], S[5] + 0.3)
T_DEAD = CW("dead", S[5], S[5] + 2.2)
T_NEAR = CW("nearby", S[5], S[5] + 3.5)
T_READY = CW("ready", S[5], S[5] + 5.2)

GRB = (255, 120, 230)            # magenta: the burst
OZ = (90, 220, 255)              # cyan: the ozone layer / safe
EARTHB = (40, 110, 200)


def earth(c, x, y, r, t, a=1.0, oz=1.0, shake=0.0):
    glow_blob(c, x, y, r * 1.9, OZ, 0.25 * a)
    fill(c, circle(x, y, r), EARTHB, a)
    for (dx, dy, rr) in ((-0.35, -0.25, 0.32), (0.2, 0.3, 0.36), (0.45, -0.35, 0.18)):
        fill(c, circle(x + dx * r, y + dy * r, rr * r), (90, 200, 120), a)
    stroke(c, circle(x, y, r), WHITE, 3, 0.6 * a, 0.5)
    if oz > 0.01:
        rr = r * 1.18 + shake * 10 * math.sin(t * 40)
        stroke(c, circle(x, y, rr), OZ, 6, a * oz, 1.0)


def beam(c, x0, y0, x1, y1, a, w=26, color=GRB):
    stroke(c, line((x0, y0), (x1, y1)), color, w, 0.35 * a, 1.6, core=False)
    stroke(c, line((x0, y0), (x1, y1)), WHITE, w * 0.25, a, 1.0)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = lerp(0.4, 1.0, seg(t, -0.1, T_SHOOK))
    ex, ey = 700, 1250
    beam(c, 60, 520, lerp(60, ex - 260, eout(k)) + 0, lerp(520, ey - 230, eout(k)), 1.0)
    sh = seg(t, T_SHOOK, T_SHOOK + 0.2) * (1 - seg(t, T_UPPER + 0.8, T_UPPER + 1.6))
    earth(c, ex, ey, 190, t, 1.0, 1.0, sh)
    if sh > 0:
        for i in range(3):                                   # ripples through the upper atmosphere
            ring(c, ex, ey, t, T_SHOOK + i * 0.35, 260 + i * 40, GRB, 0.7)
    fill(c, circle(60, 520, 14), WHITE, 1.0); glow_blob(c, 60, 520, 90, GRB, 0.6)
    if t >= T_BIL:
        text(c, "≈ 2 BILLION LIGHT-YEARS AWAY", W / 2, 1640, 50, GRB, seg(t, T_BIL, T_BIL + 0.25), wt_="ExtraBold")
    if t >= T_UPPER:
        text(c, "OUR UPPER AIR SHOOK", W / 2, 1740, 58, WHITE, seg(t, T_UPPER, T_UPPER + 0.25))
    text(c, "OCT 2022", W / 2, 440, 50, GRB, 1.0 - seg(t, S[1] - 0.3, S[1]), wt_="ExtraBold")
    cap(c, "IT HIT US IN 2022", t, -0.4, S[1] - 0.08, 330, 84, WHITE)


def sc_boat(c, t):
    stage(c, t, ground=False)
    base = 1500
    rs = np.random.RandomState(3)
    for i in range(11):                                      # other bright bursts: small bars
        x = 110 + i * 70; h = rs.uniform(40, 170)
        b = poly((x - 22, base), (x + 22, base), (x + 22, base - h * seg(t, S[1], S[1] + 0.6)), (x - 22, base - h * seg(t, S[1], S[1] + 0.6)))
        fill(c, b, DIM, 0.6)
    k = eout(seg(t, T_BRIGHT, T_BRIGHT + 0.9))
    x = 940; h = 820 * k
    b = poly((x - 40, base), (x + 40, base), (x + 40, base - h), (x - 40, base - h))
    fill(c, b, GRB, 0.6); stroke(c, b, GRB, 5, 1.0, 1.0)
    stroke(c, line((60, base), (1020, base)), WHITE, 4, 0.7, 0.3)
    text(c, "OTHER BURSTS", 460, base + 60, 40, DIM, 1.0, wt_="ExtraBold")
    if t >= T_BOAT:
        a = seg(t, T_BOAT, T_BOAT + 0.25)
        text(c, "THE B.O.A.T.", 560, 760, 96, GRB, a, 0.8 + 0.2 * back(seg(t, T_BOAT, T_BOAT + 0.3)))
        text(c, "BRIGHTEST OF ALL TIME", 520, 860, 50, WHITE, a, wt_="ExtraBold")
    cap(c, "BRIGHTEST EVER SEEN", t, S[1], S[2] - 0.08, 330, 82, WHITE)


def sc_jets(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    col_k = seg(t, T_DYING - 0.2, T_DYING + 1.0)
    r = lerp(230, 40, ein(col_k))
    glow_blob(c, cx, cy, r * 2.2, (255, 140, 90), 0.5)
    fill(c, circle(cx, cy, r), (255, 140, 90), 0.9)
    fill(c, circle(cx, cy, r * 0.5), WHITE, 0.4 + 0.6 * col_k)
    k = eout(seg(t, T_BEAMS - 1.2, T_BEAMS + 0.2))
    if k > 0:
        L = 560 * k
        ang = math.radians(-62)
        for d in (1, -1):
            x1, y1 = cx + d * math.cos(ang) * L, cy + d * math.sin(ang) * L
            beam(c, cx, cy, x1, y1, 1.0, 30)
            p = poly((cx, cy), (x1 + 40 * math.sin(ang), y1 - 40 * math.cos(ang)), (x1 - 40 * math.sin(ang), y1 + 40 * math.cos(ang)))
            fill(c, p, GRB, 0.12)
    if t >= T_DYING:
        text(c, "A GIANT STAR COLLAPSES", W / 2, 1640, 54, (255, 160, 110), seg(t, T_DYING, T_DYING + 0.25), wt_="ExtraBold")
    if t >= T_BEAMS:
        text(c, "TWO NARROW BEAMS", W / 2, 1750, 64, GRB, seg(t, T_BEAMS, T_BEAMS + 0.25))
    cap(c, "HOW A STAR DIES", t, S[2], S[3] - 0.08, 330, 88, WHITE)


def sc_ozone(c, t):
    stage(c, t, ground=False)
    ex, ey = W / 2, 1150
    hit = seg(t, T_STRIP - 0.2, T_OZONE + 0.4)
    k = eout(seg(t, T_FIRED - 0.1, T_STRIP - 0.2))
    beam(c, W / 2, 680, W / 2, lerp(680, ey - 260, k), 1.0, 34)
    earth(c, ex, ey, 230, t, 1.0, 0.0)
    # the ozone shell: the half facing the burst is stripped away
    for i in range(36):
        a0 = i * 10
        mid = math.radians(a0 + 5 - 90)
        face = max(0, math.cos(mid + math.pi / 2 - math.pi / 2) * -1)       # 1 at the top (facing the beam)
        face = max(0.0, -math.sin(mid))
        lost = clamp(hit * 1.6 * face)
        p = skia.Path(); r = 230 * 1.18
        p.addArc(skia.Rect.MakeLTRB(ex - r, ey - r, ex + r, ey + r), a0, 8)
        stroke(c, p, OZ, 7, 1.0 - 0.9 * lost, 1.0)
    text(c, "OZONE LAYER", ex, ey + 360, 46, OZ, 1.0, wt_="ExtraBold")
    if t >= T_THOU:
        text(c, "A FEW THOUSAND LIGHT-YEARS", W / 2, 560, 46, GRB, seg(t, T_THOU, T_THOU + 0.25), wt_="ExtraBold")
    if t >= T_STRIP:
        text(c, "OZONE STRIPPED", W / 2, 1640, 66, RED, seg(t, T_STRIP, T_STRIP + 0.25))
    cap(c, "IF ONE WAS AIMED AT US", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def trilobite(c, x, y, s, a=1.0, t=0.0):
    """a trilobite seen from above: oval body, half-moon head with swept-back spines, three lobes, ribbed segments"""
    c.save(); c.translate(x, y); c.scale(s, s)
    TC = (230, 200, 150)
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-62, -70, 62, 100))
    fill(c, body, (200, 170, 120), 0.22 * a); stroke(c, body, TC, 4, a, 0.6)
    head = skia.Path(); head.moveTo(-62, -10); head.cubicTo(-62, -80, 62, -80, 62, -10)
    stroke(c, head, TC, 4, a, 0.6)
    stroke(c, line((-62, -10), (62, -10)), TC, 4, a, 0.6)
    for d in (-1, 1):
        stroke(c, poly((d * 60, -14), (d * 78, 40), (d * 52, 10), close=False), TC, 4, a, 0.6)   # genal spines
        fill(c, circle(d * 26, -32, 6), TC, a)
    for k in range(8):
        yy = 6 + k * 11; hw = 60 * math.sqrt(max(0.0, 1 - ((yy - 15) / 86) ** 2))
        stroke(c, line((-hw, yy), (hw, yy)), TC, 3, 0.8 * a, 0.3)
    for d in (-1, 1):
        stroke(c, line((d * 18, -60), (d * 18, 92)), TC, 3, 0.8 * a, 0.3)
    c.restore()


def sc_ext(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, 1100), (0, H)], [col((20, 60, 90), 0.6), col((4, 10, 22), 0.9)])
    c.drawRect(skia.Rect.MakeLTRB(0, 1100, W, H), skia.Paint(Shader=sh))
    fade = seg(t, T_EXT, T_EXT + 1.2)
    for i in range(5):
        x = 160 + i * 190 + 20 * math.sin(t + i); y = 1300 + (i % 2) * 180
        trilobite(c, x, y, 1.0, 1.0 - 0.75 * fade, t)
    if t >= T_440:
        a = seg(t, T_440, T_440 + 0.25)
        text(c, "≈ 440 MILLION", W / 2, 700, 104, GOLD, a, 0.8 + 0.2 * back(seg(t, T_440, T_440 + 0.3)))
        text(c, "YEARS AGO", W / 2, 800, 56, WHITE, a, wt_="ExtraBold")
    if t >= T_EXT:
        text(c, "A HYPOTHESIS, NOT PROVEN", W / 2, 1760, 46, DIM, seg(t, T_EXT, T_EXT + 0.25), wt_="ExtraBold")
    cap(c, "A MASS EXTINCTION?", t, S[4], S[5] - 0.08, 330, 84, WHITE)


def check(c, x, y, r, k):
    if k <= 0: return
    stroke(c, line((x - r, y), (x - r * 0.25, y + r * 0.7), (x + r, y - r * 0.7)), (90, 230, 140), 10, 1.0, 1.2, trim=(0, max(0.003, k)))


def sc_calm(c, t):
    stage(c, t, ground=False)
    ex, ey = 760, 880
    earth(c, ex, ey, 140, t, 1.0, 1.0)
    # a beam sweeping far wide of Earth
    ang = math.radians(-5 + 3 * math.sin(t * 0.8))
    beam(c, 40, 1250, 40 + math.cos(ang) * 1300, 1250 + math.sin(ang) * 1300, 0.7, 20)
    rows = [("RARE", T_RARE), ("MUST HIT DEAD ON", T_DEAD), ("NO NEARBY STAR READY", T_NEAR)]
    for i, (nm, t0) in enumerate(rows):
        y = 1420 + i * 120
        check(c, 120, y, 32, seg(t, t0, t0 + 0.4))
        text(c, nm, 590, y, 56, WHITE, seg(t, t0, t0 + 0.25), maxw=800)
    if t >= T_READY:
        text(c, "WE'RE SAFE", ex, ey - 230, 60, OZ, seg(t, T_READY, T_READY + 0.25))
    cap(c, "SO, SHOULD WE WORRY?", t, S[5], S[6] - 0.02, 330, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_boat), (S[2] - 0.04, sc_jets), (S[3] - 0.04, sc_ozone),
          (S[4] - 0.04, sc_ext), (S[5] - 0.04, sc_calm)]


def cues():
    return sorted([(0.02, "open"), (T_SHOOK, "land"), (S[1] - 0.04, "cut"), (T_BOAT, "ding"), (S[2] - 0.04, "cut"),
                   (T_BEAMS, "pick"), (S[3] - 0.04, "cut"), (T_STRIP, "no"), (S[4] - 0.04, "cut"), (T_440, "ding"),
                   (S[5] - 0.04, "cut"), (T_RARE, "pick"), (T_READY, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "Am"), (S[3], S[4], "Dm"), (S[4], S[5], "Em"), (S[5], END + 1, "C")],
    riser=(T_BOAT - 0.8, T_BOAT + 0.1), hush=(T_STRIP - 0.1, T_STRIP + 0.4),
    sheet=[0.0, T_SHOOK + 0.4, T_UPPER + 0.6, T_BOAT + 0.6, T_DYING + 0.6, T_BEAMS + 0.5, T_THOU + 0.4, T_OZONE + 0.4, T_440 + 0.6, T_DEAD + 0.5, T_READY + 0.4])
