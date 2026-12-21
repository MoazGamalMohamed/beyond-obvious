# -*- coding: utf-8 -*-
"""WL-357 "Why Has This Crater in the Desert Burned for 50 Years?" -- Apr 6 2027, A slot. Neon kit episode.

Spine: hook (Darvaza gas crater, ~70 m wide, burning ~50 years) -> the story: 1971, a drilling rig collapsed into a
gas-filled cavern (date and details are not documented; said as "the story goes") -> lit to burn off methane, expected
to last days -> never went out: gas keeps seeping up -> "Gates of Hell"; Turkmenistan drilling wells nearby to capture
the gas, and the flames have shrunk (2022 order; officials reported ~3x reduction in 2025).
Slate: ~69 m wide, ~30 m deep. Voice says "seventy meters"; screen says "~69 m".
"""
SPEC = {
    "id": "WL-357", "slug": "door-to-hell",
    "title": "Why Has This Crater in the Desert Burned for 50 Years? 🔥",
    "lines": ["In the desert of Turkmenistan, a crater seventy meters wide has been on fire for about fifty years.",
              "The story goes that in 1971, a gas drilling rig collapsed into a hidden cavern.",
              "To stop methane from spreading, someone lit it on fire, expecting it to burn out in a few days.",
              "It never did. Gas keeps seeping up from below, feeding hundreds of flames, day and night.",
              "Locals call it the Gates of Hell. Now new wells nearby are draining the gas, and the fire is finally shrinking.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.32, 0.32],
    "speed": 1.06,
    "say": {5: "Follow for uh new what if, every day."},
    "sources": ['Darvaza gas crater, Karakum Desert, Turkmenistan: ~69 m wide, ~30 m deep (Kourounis 2013 expedition survey)',
                'Origin story: 1971 Soviet drilling collapse + ignition is widely repeated but undocumented (some local geologists say 1960s/1980s) -> "the story goes"',
                'Set alight to burn off methane, expected to burn out in days; still burning',
                'Turkmenistan: 2022 presidential order to extinguish; 2025 officials reported flames reduced about threefold after wells drilled to capture the gas'],
    "next_tease": "WHAT IF A SPIDER WEB WERE AS THICK AS A PENCIL?",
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


T_CRATER = CW("crater", S[0], S[0] + 2.2)
T_70 = CW("70", S[0], S[0] + 2.4)
T_FIRE = CW("fire", S[0], S[0] + 4.4)
T_50 = CW("50", S[0], S[0] + 5.3)
T_1971 = CW("1971", S[1], S[1] + 1.1)
T_RIG = CW("rig", S[1], S[1] + 3.8)
T_COLL = CW("collapsed", S[1], S[1] + 4.2)
T_METH = CW("methane", S[2], S[2] + 0.3)
T_LIT = CW("lit", S[2], S[2] + 2.2)
T_DAYS = CW("days", S[2], S[2] + 5.2)
T_NEVER = CW("never", S[3], S[3])
T_SEEP = CW("seeping", S[3], S[3] + 1.6)
T_HUND = CW("hundreds", S[3], S[3] + 3.2)
T_GATES = CW("gates", S[4], S[4] + 0.8)
T_WELLS = CW("wells", S[4], S[4] + 2.5)
T_SHRINK = CW("shrinking", S[4], S[4] + 6.0)

FIRE = (255, 140, 40)
FIRE2 = (255, 220, 90)
SAND = (200, 150, 90)
GAS = (150, 255, 150)


def flame(c, x, y, h, t, seed, a=1.0):
    fl = 0.75 + 0.25 * math.sin(t * 11 + seed * 3.1) + 0.1 * math.sin(t * 23 + seed)
    hh = h * fl; w = h * 0.32
    p = skia.Path(); p.moveTo(x - w, y)
    p.cubicTo(x - w, y - hh * 0.5, x - w * 0.2 + 6 * math.sin(t * 7 + seed), y - hh * 0.7, x + 4 * math.sin(t * 9 + seed), y - hh)
    p.cubicTo(x + w * 0.3, y - hh * 0.6, x + w, y - hh * 0.4, x + w, y); p.close()
    fill(c, p, FIRE, 0.75 * a)
    q = skia.Path(); q.moveTo(x - w * 0.5, y); q.quadTo(x, y - hh * 0.75, x + w * 0.5, y); q.close()
    fill(c, q, FIRE2, 0.85 * a)


def dunes(c, t, y=1100, a=1.0):
    p = skia.Path(); p.moveTo(-20, y)
    p.cubicTo(200, y - 90, 360, y - 40, 520, y - 10); p.cubicTo(700, y + 10, 860, y - 120, W + 20, y - 60)
    p.lineTo(W + 20, H + 20); p.lineTo(-20, H + 20); p.close()
    fill(c, p, (60, 40, 30), a); stroke(c, p, SAND, 4, a, 0.5)


def crater(c, cx, cy, rx, ry, t, a=1.0, fire=1.0):
    """the burning pit, oblique view: a dark rim, glowing floor, ring of flames along the inner wall"""
    glow_blob(c, cx, cy, rx * 1.6, FIRE, 0.35 * a * fire)
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    fill(c, o, (40, 15, 10), a)
    sh = skia.GradientShader.MakeRadial((cx, cy + ry * 0.2), rx * 0.9, [col(FIRE, 0.9 * fire * a), col((120, 30, 10), 0.6 * fire * a), col((40, 15, 10), 0)])
    c.save(); c.clipPath(o, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), skia.Paint(Shader=sh))
    n = int(28 * fire) + 2
    for i in range(n):
        ang = math.pi * (0.05 + 0.9 * i / max(1, n - 1))
        x = cx + math.cos(ang) * rx * 0.85; y = cy + math.sin(ang) * ry * 0.55 - ry * 0.1
        flame(c, x, y, 60 * fire + 20, t, i, a)
    for i in range(int(10 * fire)):
        flame(c, cx - rx * 0.5 + i * rx * 0.11, cy + ry * 0.35, 40 * fire + 10, t, i + 40, a)
    c.restore()
    stroke(c, o, SAND, 5, a, 0.6)


def hookcap(c, t, l1, l2, t1, c2=FIRE, px=84):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    dunes(c, t, 1000)
    crater(c, W / 2, 1300, 420, 180, t)
    watt(c, 1000, 1240, 0.18, t)                                 # a person for scale on the rim
    if t >= T_70 - 0.2:
        dim_arrow(c, W / 2 - 420, W / 2 + 420, 1560, "≈ 69 m WIDE", WHITE, seg(t, T_70 - 0.2, T_70 + 0.4), px=56)
    if t >= T_50 - 0.2:
        b = seg(t, T_50 - 0.2, T_50 + 0.1)
        text(c, "≈ 50 YEARS AND COUNTING", W / 2, 1760, 52, FIRE2, b)
    hookcap(c, t, "A CRATER ON FIRE", "FOR 50 YEARS", S[1] - 0.1)


def derrick(c, x, y, h, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    w = h * 0.36
    stroke(c, line((-w / 2, 0), (-w * 0.08, -h), (w * 0.08, -h), (w / 2, 0)), WHITE, 5, a, 0.5)
    for i in range(1, 6):
        yy = -h * i / 6; ww = lerp(w / 2, w * 0.08, i / 6); wp = lerp(w / 2, w * 0.08, (i - 1) / 6)
        stroke(c, line((-ww, yy), (ww, yy)), WHITE, 3, a, 0.3)
        stroke(c, line((-wp, yy + h / 6), (ww, yy)), WHITE, 2, 0.7 * a, 0.2)
        stroke(c, line((wp, yy + h / 6), (-ww, yy)), WHITE, 2, 0.7 * a, 0.2)
    stroke(c, line((-w * 0.7, 0), (w * 0.7, 0)), WHITE, 6, a, 0.4)
    c.restore()


def sc_story(c, t):
    stage(c, t, ground=False)
    gy = 1200
    k = ein(seg(t, T_COLL - 0.2, T_COLL + 0.8))
    hole_r = lerp(60, 330, eout(seg(t, T_COLL - 0.3, T_COLL + 0.5)))
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(W / 2 - hole_r, gy - hole_r * 0.25, W / 2 + hole_r, gy + hole_r * 0.25))
    fill(c, poly((-20, gy), (W + 20, gy), (W + 20, H + 20), (-20, H + 20)), (60, 40, 30), 1.0)
    stroke(c, line((-20, gy), (W + 20, gy)), SAND, 4, 1.0, 0.5)
    fill(c, p, (5, 5, 10), 1.0); stroke(c, p, SAND, 4, 1.0, 0.4)
    cav = skia.Path(); cav.addOval(skia.Rect.MakeLTRB(W / 2 - 380, gy + 120, W / 2 + 380, gy + 480))
    stroke(c, cav, GAS, 4, 0.6, 0.6, dash=[14, 10]); text(c, "HIDDEN GAS CAVERN", W / 2, gy + 560, 42, GAS, seg(t, T_RIG - 0.4, T_RIG), wt_="ExtraBold")
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, gy + 0.01 + (0 if k == 0 else 2000)))
    derrick(c, W / 2, gy + 500 * k, 520, 1.0, 14 * k)
    c.restore()
    if t >= T_1971 - 0.2:
        b = seg(t, T_1971 - 0.2, T_1971 + 0.1)
        text(c, "1971", W / 2, 520, 110, FIRE2, b)
        text(c, "(THE STORY GOES)", W / 2, 610, 38, DIM, b, wt_="ExtraBold")
    cap(c, "HOW IT STARTED", t, S[1], S[2] - 0.08, 320, 92, WHITE)


def sc_lit(c, t):
    stage(c, t, ground=False)
    dunes(c, t, 1000)
    lk = seg(t, T_LIT, T_LIT + 0.6)
    crater(c, W / 2, 1300, 420, 180, t, 1.0, lk)
    if lk < 1:
        for i in range(9):                                      # methane wisps rising
            u = (i / 9 + t * 0.25) % 1.0
            glow_blob(c, W / 2 - 300 + i * 75, 1280 - u * 500, 70, GAS, 0.25 * (1 - u) * (1 - lk))
        text(c, "METHANE", W / 2, 840, 60, GAS, seg(t, T_METH - 0.2, T_METH + 0.1) * (1 - lk))
    if t >= T_LIT:
        ring(c, W / 2, 1300, t, T_LIT, 500, FIRE, 0.7, 10)
    if t >= T_DAYS - 0.3:
        b = seg(t, T_DAYS - 0.3, T_DAYS + 0.1)
        text(c, "EXPECTED: A FEW DAYS", W / 2, 700, 62, WHITE, b)
    cap(c, "LIGHT IT UP", t, S[2], S[3] - 0.08, 320, 104, WHITE)


def sc_seep(c, t):
    stage(c, t, ground=False)
    # NEW: a cutaway under the crater: gas threads seeping up through rock cracks to feed the flames
    top = 900
    fill(c, poly((-20, top), (W + 20, top), (W + 20, H + 20), (-20, H + 20)), (50, 35, 30), 1.0)
    bowl = skia.Path(); bowl.moveTo(140, top); bowl.cubicTo(200, top + 260, 880, top + 260, 940, top); bowl.close()
    fill(c, bowl, (30, 10, 8), 1.0); stroke(c, bowl, SAND, 4, 1.0, 0.5)
    stroke(c, line((-20, top), (140, top)), SAND, 4, 1.0, 0.5); stroke(c, line((940, top), (W + 20, top)), SAND, 4, 1.0, 0.5)
    k = seg(t, T_HUND - 0.4, T_HUND + 0.6)
    for i in range(int(8 + 22 * k)):
        u = i / 30.0
        x = lerp(200, 880, (i * 0.618) % 1.0)
        yb = top + 190 * (1 - (2 * (x - 540) / 740) ** 2) ** 0.5 * 0.9
        flame(c, x, yb, 70, t, i)
    for i, x in enumerate((260, 420, 560, 700, 840)):             # cracks + gas
        crack = line((x, top + 200), (x - 30, top + 380), (x + 20, top + 560), (x - 10, top + 800))
        stroke(c, crack, (110, 90, 80), 4, 1.0, 0.2)
        for j in range(4):
            u = ((t * 0.6 + j / 4 + i * 0.13) % 1.0)
            fill(c, circle(x + 10 * math.sin(u * 9), lerp(top + 800, top + 210, u), 8), GAS, 0.8 * seg(t, T_SEEP - 0.6, T_SEEP))
    if t >= T_SEEP - 0.2:
        text(c, "GAS SEEPS UP", W / 2, 1790, 58, GAS, seg(t, T_SEEP - 0.2, T_SEEP + 0.1))
    if t >= T_HUND - 0.2:
        text(c, "HUNDREDS OF FLAMES", W / 2, 620, 70, FIRE2, seg(t, T_HUND - 0.2, T_HUND + 0.1))
    cap(c, "IT NEVER WENT OUT", t, S[3], S[4] - 0.08, 320, 86, WHITE)


def sc_now(c, t):
    stage(c, t, ground=False)
    dunes(c, t, 1000)
    f = lerp(1.0, 0.35, smooth(seg(t, T_WELLS, T_SHRINK + 0.6)))
    crater(c, W / 2, 1300, 420, 180, t, 1.0, f)
    if t >= T_GATES - 0.2:
        b = seg(t, T_GATES - 0.2, T_GATES + 0.1) * (1 - seg(t, T_WELLS - 0.2, T_WELLS + 0.1))
        text(c, "\"THE GATES OF HELL\"", W / 2, 700, 72, FIRE, b)
    if t >= T_WELLS - 0.3:
        b = seg(t, T_WELLS - 0.3, T_WELLS + 0.1)
        for x in (110, 970):
            derrick(c, x, 1120, 200, b)
            stroke(c, line((x, 1120), (x, 1220), (W / 2 + (x - W / 2) * 0.6, 1260)), GAS, 5, b, 0.6, dash=[12, 10], phase=t * 60)
        text(c, "NEW WELLS DRAIN THE GAS", W / 2, 700, 56, GAS, b)
    if t >= T_SHRINK - 0.2:
        text(c, "THE FIRE IS SHRINKING", W / 2, 1640, 62, FIRE2, seg(t, T_SHRINK - 0.2, T_SHRINK + 0.1))
    cap(c, "FINALLY FADING", t, S[4], S[5] - 0.02, 320, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_story), (S[2] - 0.04, sc_lit), (S[3] - 0.04, sc_seep), (S[4] - 0.04, sc_now)]


def cues():
    return sorted([(0.02, "open"), (T_50, "ding"), (S[1] - 0.04, "cut"), (T_COLL, "drop"), (S[2] - 0.04, "cut"),
                   (T_LIT, "land"), (S[3] - 0.04, "cut"), (T_HUND, "ding"), (S[4] - 0.04, "cut"), (T_SHRINK, "ding2"),
                   (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Em"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], END + 1, "C")],
    riser=(T_LIT - 0.8, T_LIT + 0.1), hush=(T_NEVER - 0.1, T_NEVER + 0.4),
    sheet=[0.0, T_70 + 0.6, T_50 + 0.5, T_1971 + 0.4, T_COLL + 0.8, T_METH + 0.4, T_LIT + 0.4, T_DAYS + 0.3, T_SEEP + 0.4,
           T_HUND + 0.8, T_GATES + 0.4, T_WELLS + 0.6, T_SHRINK + 0.6])
