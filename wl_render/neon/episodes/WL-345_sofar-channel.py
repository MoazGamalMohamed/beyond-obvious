# -*- coding: utf-8 -*-
"""WL-345 "How Do Whales Talk Across an Ocean?" -- Mar 31 2027, A slot. Neon kit episode.

Spine: hook (a hidden ocean layer carries sound across the planet) -> why (~1 km down sound is slowest:
the sound-speed minimum) -> refraction bends rays back into it, trapping sound -> name (SOFAR channel;
whale calls ride it hundreds of km) -> 1991 Heard Island test heard across the world -> value (the ocean's
own phone line). Replaces slate "Andromeda with bare eyes" (already covered by extra WL-E33).
"""
SPEC = {
    "id": "WL-345", "slug": "sofar-channel",
    "title": "How Do Whales Talk Across an Ocean?",
    "lines": ['Deep in the ocean is a hidden layer that carries sound across the planet.', 'About a kilometer down, sound travels at its slowest.', 'So sound waves above and below bend back toward that layer, and stay trapped.', "It's called the SOFAR channel. Whale calls can ride it for hundreds of kilometers.", 'In 1991, a test signal near Antarctica was heard on the other side of the world.', 'The ocean has its own phone line, and whales were using it first.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "say": {3: "It's called the so far channel. Whale calls can ride it for hundreds of kilometers.", 1: "About a kilometer down, sound travels at its very slowest."},
    "sources": ['SOFAR (Sound Fixing And Ranging) channel: sound-speed minimum ~600-1200 m deep at mid-latitudes', 'Refraction toward the speed minimum traps sound -> low loss over thousands of km (Ewing & Worzel 1944)', 'Baleen whale low-frequency calls detectable hundreds of km away; 1991 Heard Island Feasibility Test signals received in Bermuda and off the US West Coast (Munk et al., JASA 1994)'],
    "next_tease": "WHAT IF YOU WATCHED THE SUN'S LIFE IN ONE MINUTE?",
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


T_LAYER = CW("layer", S[0], S[0] + 2.0)
T_KM = CW("kilometer", S[1], S[1] + 1.0)
T_SLOW = CW("slowest", S[1], S[1] + 2.8)
T_BEND = CW("bend", S[2], S[2] + 2.4)
T_TRAP = CW("trapped", S[2], S[2] + 4.4)
T_CHAN = CW("channel", S[3], S[3] + 1.4)
T_WHALE = CW("Whale", S[3], S[3] + 2.0)
T_HUND = CW("hundreds", S[3], S[3] + 3.8)
T_ANT = CW("Antarctica", S[4], S[4] + 2.6)
T_WORLD = CW("world", S[4], S[4] + 5.0)
T_PHONE = CW("phone", S[5], S[5] + 1.4)

SEA0, SEA1 = (20, 60, 110), (4, 10, 30)
AXIS_Y = 1000
WHALEC = (140, 190, 255)
SND = (120, 255, 220)


def ocean(c, t, surf=480):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, surf), (0, H)], [col(SEA0), col(SEA1)])
    c.drawRect(skia.Rect.MakeLTRB(0, surf, W, H), skia.Paint(Shader=sh))
    pth = skia.Path()
    for i in range(61):
        x = -20 + (W + 40) * i / 60
        y = surf + 8 * math.sin(x / 50 + t * 2)
        (pth.moveTo if i == 0 else pth.lineTo)(x, y)
    stroke(c, pth, (140, 200, 255), 4, 0.9, 0.5)


def band(c, a=1.0):
    glow_blob(c, W / 2, AXIS_Y, 700, SND, 0.10 * a)
    stroke(c, line((-20, AXIS_Y), (W + 20, AXIS_Y)), SND, 3, 0.8 * a, 0.5, dash=[16, 12])


def pulses(c, t, x0, y, a=1.0, spread=1.0):
    for i in range(5):
        r = (t * 260 + i * 140) % 700
        p = skia.Path()
        p.addArc(skia.Rect.MakeLTRB(x0 - r, y - r * 0.35 * spread, x0 + r, y + r * 0.35 * spread), -40, 80)
        stroke(c, p, SND, 5, a * (1 - r / 700), 0.8)


def whale(c, x, y, s, t, a=1.0, flip=False):
    """blue-whale side silhouette, head at left (x, y = centre)"""
    c.save(); c.translate(x, y)
    if flip: c.scale(-1, 1)
    c.scale(s, s)
    sw = math.sin(t * 2.2) * 8
    p = skia.Path()
    p.moveTo(-190, 0)
    p.cubicTo(-190, -42, -120, -58, -20, -52)
    p.cubicTo(80, -46, 150, -26, 210, -10)
    p.quadTo(240, -8, 252, -10 + sw * 0.4)
    p.quadTo(290, -16 + sw, 318, -40 + sw)               # horizontal fluke seen edge-on, swept up
    p.quadTo(300, -4 + sw, 252, 6 + sw * 0.4)
    p.quadTo(236, 8, 210, 10)
    p.cubicTo(140, 30, 40, 50, -60, 48)
    p.cubicTo(-150, 46, -190, 30, -190, 0)
    p.close()
    fill(c, p, WHALEC, 0.30 * a); stroke(c, p, WHALEC, 4 / s, a, 0.7)
    stroke(c, line((-170, 14), (-60, 30)), WHALEC, 2.5 / s, 0.6 * a, 0.2)        # throat grooves
    stroke(c, line((-165, 22), (-70, 38)), WHALEC, 2.5 / s, 0.6 * a, 0.2)
    fin = poly((-70, 34), (-30, 70), (-40, 40))
    fill(c, poly((120, -38), (150, -52), (152, -32)), WHALEC, 0.6 * a)                  # small dorsal fin
    fill(c, fin, WHALEC, 0.5 * a)
    fill(c, circle(-140, -8, 5), WHITE, a)
    c.restore()


def sc_hook(c, t):
    ocean(c, t)
    band(c, seg(t, 0.1, 0.5))
    whale(c, 300, AXIS_Y, 1.3, t, seg(t, 0.05, 0.4))
    pulses(c, t, 640, AXIS_Y, seg(t, 0.4, 0.9))
    if t >= T_LAYER:
        text(c, "A HIDDEN SOUND LAYER", W / 2, 1300, 56, SND, seg(t, T_LAYER, T_LAYER + 0.3))
    cap(c, "SOUND THAT CROSSES OCEANS", t, 0.1, S[1] - 0.08, 330, 70, WHITE)


def sc_profile(c, t):
    ocean(c, t)
    a = seg(t, S[1], S[1] + 0.3)
    stroke(c, line((180, 540), (180, 1700)), WHITE, 4, a, 0.3)
    text(c, "DEPTH ↓", 180, 1760, 36, WHITE, a, wt_="ExtraBold")
    text(c, "SOUND SPEED →", 640, 560, 36, WHITE, a, wt_="ExtraBold")
    k = seg(t, S[1] + 0.2, T_SLOW)
    pth = skia.Path(); n = 60
    for i in range(int(n * k) + 1):
        y = 620 + (1680 - 620) * i / n
        d = (y - AXIS_Y) / 380.0
        x = 560 + 260 * (d * d / (1 + 0.35 * abs(d))) * (1.0 if d < 0 else 0.7)
        (pth.moveTo if i == 0 else pth.lineTo)(x, y)
    stroke(c, pth, GOLD, 6, a, 0.8)
    if t >= T_SLOW - 0.2:
        b = seg(t, T_SLOW - 0.2, T_SLOW + 0.2)
        fill(c, circle(560, AXIS_Y, 14), SND, b)
        band(c, b)
        text(c, "SLOWEST", 800, AXIS_Y - 40, 50, SND, b)
        text(c, "~1 km DOWN", 800, AXIS_Y + 30, 40, WHITE, b, wt_="ExtraBold")
    cap(c, "SOUND SLOWS, THEN SPEEDS UP", t, S[1], S[2] - 0.08, 330, 62, WHITE)


def sc_rays(c, t):
    ocean(c, t)
    band(c, 1.0)
    k = seg(t, S[2] + 0.1, T_TRAP)
    for j, amp in enumerate((360, 250, 150)):
        pth = skia.Path(); n = 120
        for i in range(int(n * k) + 1):
            x = 80 + (W - 120) * i / n
            y = AXIS_Y - amp * math.sin(2 * math.pi * (x - 80) / (560 - j * 60))
            (pth.moveTo if i == 0 else pth.lineTo)(x, y)
        stroke(c, pth, [SND, CYAN, GOLD][j], 4, 0.9, 0.6)
    whale(c, 110, AXIS_Y, 0.35, t, 1.0)
    if t >= T_BEND:
        text(c, "RAYS BEND BACK IN", W / 2, 1500, 52, WHITE, seg(t, T_BEND, T_BEND + 0.3))
    if t >= T_TRAP:
        text(c, "REFRACTION TRAPS THE SOUND", W / 2, 1570, 40, SND, seg(t, T_TRAP, T_TRAP + 0.3), wt_="ExtraBold")
    cap(c, "SOUND GETS TRAPPED", t, S[2], S[3] - 0.08, 330, 80, WHITE)


def sc_chan(c, t):
    ocean(c, t)
    band(c, 1.0)
    whale(c, 230, AXIS_Y - 10, 0.75, t, 1.0)
    whale(c, 900, AXIS_Y + 10, 0.45, t + 1, seg(t, T_HUND - 0.3, T_HUND + 0.2), flip=True)
    pulses(c, t, 430, AXIS_Y, seg(t, T_WHALE - 0.2, T_WHALE + 0.2), 0.6)
    if t >= T_CHAN - 0.3:
        text(c, "THE SOFAR CHANNEL", W / 2, 760, 66, SND, seg(t, T_CHAN - 0.3, T_CHAN + 0.1))
        text(c, "SOUND FIXING AND RANGING", W / 2, 840, 34, DIM, seg(t, T_CHAN, T_CHAN + 0.3), wt_="ExtraBold")
    if t >= T_HUND:
        dim_arrow(c, 300, 820, 1240, "HUNDREDS OF km", GOLD, seg(t, T_HUND, T_HUND + 0.4), px=50)
    cap(c, "A WHALE HOTLINE", t, S[3], S[4] - 0.08, 330, 86, WHITE)


def globe(c, x, y, r, t, a=1.0):
    fill(c, circle(x, y, r), (40, 90, 170), 0.6 * a); stroke(c, circle(x, y, r), (130, 180, 255), 4, a, 0.6)
    for (dx, dy, rx, ry) in ((-0.35, -0.35, 0.22, 0.30), (0.05, -0.45, 0.25, 0.2), (0.35, -0.1, 0.18, 0.32), (-0.1, 0.78, 0.45, 0.12)):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x + (dx - rx) * r, y + (dy - ry) * r, x + (dx + rx) * r, y + (dy + ry) * r))
        fill(c, o, (90, 170, 110), 0.7 * a)


def sc_test(c, t):
    stage(c, t, ground=False)
    gx, gy, gr = W / 2, 980, 340
    globe(c, gx, gy, gr, t, 1.0)
    src = (gx + 0.25 * gr, gy + 0.62 * gr); dst = (gx - 0.42 * gr, gy - 0.30 * gr)
    if t >= T_ANT - 0.3:
        fill(c, circle(*src, 14), GOLD, seg(t, T_ANT - 0.3, T_ANT))
        text(c, "HEARD ISLAND, 1991", src[0] + 120, src[1] + 120, 36, GOLD, seg(t, T_ANT - 0.3, T_ANT))
        k = seg(t, T_ANT, T_WORLD)
        p = skia.Path(); p.moveTo(*src); p.quadTo(gx + gr * 1.25, gy - gr * 0.2, *dst) if False else p.quadTo(gx + gr * 0.9, gy - gr * 0.1, dst[0], dst[1])
        stroke(c, p, SND, 5, 1.0, 0.8, trim=(0.0, max(0.003, k)))
    if t >= T_WORLD:
        fill(c, circle(*dst, 14), SND, 1.0)
        text(c, "HEARD BY BERMUDA", dst[0] - 40, dst[1] - 60, 36, SND, seg(t, T_WORLD, T_WORLD + 0.3))
        text(c, "HALFWAY AROUND THE PLANET", W / 2, 1460, 56, GOLD, seg(t, T_WORLD, T_WORLD + 0.3))
    cap(c, "HEARD ACROSS THE WORLD", t, S[4], S[5] - 0.08, 330, 74, WHITE)


def sc_value(c, t):
    ocean(c, t)
    band(c, 1.0)
    whale(c, 320, AXIS_Y, 1.3, t, 1.0)
    pulses(c, t, 660, AXIS_Y, 1.0, 0.6)
    if t >= T_PHONE:
        text(c, "THE OCEAN'S PHONE LINE", W / 2, 1320, 58, SND, seg(t, T_PHONE, T_PHONE + 0.3))
        text(c, "WHALES USED IT FIRST", W / 2, 1400, 44, WHITE, seg(t, T_PHONE + 0.3, T_PHONE + 0.6), wt_="ExtraBold")
    cap(c, "NATURE'S PHONE LINE", t, S[5], S[6] - 0.02, 330, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_profile), (S[2] - 0.04, sc_rays), (S[3] - 0.04, sc_chan),
          (S[4] - 0.04, sc_test), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_LAYER, "ding"), (S[1] - 0.04, "cut"), (T_SLOW, "land"), (S[2] - 0.04, "cut"),
                   (T_TRAP, "ding"), (S[3] - 0.04, "cut"), (T_CHAN, "land"), (S[4] - 0.04, "cut"), (T_WORLD, "ding"),
                   (S[5] - 0.04, "cut"), (T_PHONE, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Am"), (S[4], S[5], "G"), (S[5], END + 1, "Dm")],
    riser=(T_ANT - 0.2, T_WORLD + 0.1), hush=(T_PHONE - 0.1, T_PHONE + 0.5),
    sheet=[0.0, T_LAYER + 0.5, T_SLOW + 0.6, T_TRAP + 0.6, T_HUND + 0.6, T_WORLD + 0.6, T_PHONE + 0.8])
