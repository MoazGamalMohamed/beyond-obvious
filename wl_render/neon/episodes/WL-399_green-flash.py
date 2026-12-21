# -*- coding: utf-8 -*-
"""WL-399 "Why Does the Sun Flash Green Before It Sets?" -- Apr 27 2027, A slot (W). Neon kit episode.

Spine: hook (for ~1-2 s the last sliver of the setting Sun can flash green) -> real, not your eyes: the air is a
weak prism -> it bends green/blue a bit more than red -> near the horizon the Sun is stacked colour images, red
lowest, green/blue highest -> blue is scattered out, so the last sliver is green -> where to look (flat sea, clear
air) + eye safety (glance only when the Sun is almost gone).
"""
SPEC = {
    "id": "WL-399", "slug": "green-flash",
    "title": "Why Does the Sun Flash Green Before It Sets? 🟢",
    "lines": ["For a second or two as the Sun sets, its last sliver can flash bright green.", "It's real. The air acts like a giant, weak prism.", "It bends green and blue light a little more than red.", "So at the horizon, the Sun is really a stack of colored suns, red at the bottom, green and blue on top.", "The air scatters the blue away. So the last bit you see is green.", "Look for it over a flat sea on a clear evening, but only glance once the Sun is almost gone.", "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.32, 0.30, 0.32],
    "speed": 0.87,
    "sources": ["Green flash: atmospheric refraction is stronger for shorter wavelengths, so the green/blue solar image sits slightly above the red; blue is removed by Rayleigh scattering; the green rim shows for ~1-2 s at sunset/sunrise on a clear, distant horizon (A. T. Young, SDSU green-flash pages; NOAA/NWS) - checked Dec 21 2026",
                "Safety: do not stare at the Sun; look only when almost all of the disc is below the horizon"],
    "next_tease": "WHAT IF YOU WATCHED AN ECLIPSE FROM THE MOON?",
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


T_SLIV = CW("sliver", S[0], S[0] + 3.0)
T_FLASH = CW("flash", S[0], S[0] + 3.8)
T_GREEN = CW("green", S[0], S[0] + 4.6)
T_REAL = CW("real", S[1], S[1] + 0.2)
T_PRISM = CW("prism", S[1], S[1] + 2.9)
T_BENDS = CW("bends", S[2], S[2] + 0.1)
T_MORE = CW("more", S[2], S[2] + 2.3)
T_HOR = CW("horizon", S[3], S[3] + 0.4)
T_STACK = CW("stack", S[3], S[3] + 2.3)
T_REDB = CW("red", S[3] + 3.0, S[3] + 4.5)
T_TOP = CW("top", S[3] + 5.0, S[3] + 7.0)
T_SCAT = CW("scatters", S[4], S[4] + 0.4)
T_LAST = CW("last", S[4], S[4] + 2.6)
T_GRN2 = CW("green", S[4] + 2.0, S[4] + 3.8)
T_FLAT = CW("flat", S[5], S[5] + 0.8)
T_CLEAR = CW("clear", S[5], S[5] + 1.8)
T_GLANCE = CW("glance", S[5], S[5] + 3.7)

HZ = 1250
SUNC = (255, 150, 60); FLASHG = (90, 255, 120); BLUE = (90, 150, 255)
SPEC_C = [(255, 70, 60), (255, 150, 50), (255, 230, 70), (90, 255, 120), (90, 150, 255)]


def sky(c, t, hz=HZ, a=1.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, hz)], [col((30, 16, 60)), col((150, 60, 70)), col((255, 140, 70))], [0.0, 0.7, 1.0])
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, hz), skia.Paint(Shader=sh))
    sh2 = skia.GradientShader.MakeLinear([(0, hz), (0, H)], [col((40, 30, 70)), col((6, 6, 20))])
    c.drawRect(skia.Rect.MakeLTRB(0, hz, W, H), skia.Paint(Shader=sh2))
    for i in range(14):                                                 # glints on the sea
        y = hz + 30 + i * i * 3.2; w_ = 260 - i * 12 + 30 * math.sin(t * 2 + i)
        stroke(c, line((W / 2 - w_ / 2, y), (W / 2 + w_ / 2, y)), SUNC, 4, 0.5 * (1 - i / 14) * a, 0.6, dash=[30, 18], phase=t * 40 * (1 if i % 2 else -1))
    stroke(c, line((-20, hz), (W + 20, hz)), (255, 200, 150), 3, 0.8, 0.8)


def sun_set(c, cx, cy, r, color=SUNC, a=1.0, hz=HZ):
    """a disc cut by the horizon (only the part above the sea shows)"""
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, hz))
    glow_blob(c, cx, cy, r * 2.2, color, 0.45 * a)
    fill(c, circle(cx, cy, r), color, 0.9 * a); stroke(c, circle(cx, cy, r), WHITE, 3, 0.5 * a, 0.6)
    c.restore()


def green_sliver(c, cx, hz, r, k, a=1.0):
    """the green rim: a thin lens of green on top of the last bit of disc"""
    if k <= 0: return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, hz))
    glow_blob(c, cx, hz - 6, r * 0.9, FLASHG, 0.7 * k * a)
    fill(c, circle(cx, hz + r - 16, r), FLASHG, k * a)
    c.restore()


def sc_hook(c, t):
    sky(c, t)
    y = lerp(HZ + 120, HZ + 200, seg(t, 0, S[1]))
    sun_set(c, W / 2, y, 210)
    k = max(1 - seg(t, 0.6, 1.0), seg(t, T_FLASH - 0.1, T_FLASH + 0.2) * (1 - seg(t, T_GREEN + 0.8, S[1])))
    green_sliver(c, W / 2, HZ, 210, k)
    watt(c, 190, H - 120, 0.75, t, look=1.0)
    if t >= T_FLASH: ring(c, W / 2, HZ - 10, t, T_FLASH + 0.05, 220, FLASHG, 0.6)
    text(c, "1 TO 2 SECONDS", W / 2, 1520, 62, FLASHG, seg(t, T_SLIV, T_SLIV + 0.3))
    cap(c, "THE SUN FLASHES GREEN", t, -1.0, S[1] - 0.06, 320, 84, FLASHG)


def sc_prism(c, t):
    stage(c, t, ground=False)
    # a glass block (flat slab, seen side-on) with a sunbeam entering at an angle: the colours fan out a little
    slab = poly((300, 700), (780, 700), (780, 860), (300, 860))
    fill(c, slab, (140, 200, 255), 0.10); stroke(c, slab, (140, 200, 255), 5, 1, 0.8)
    stroke(c, line((120, 520), (420, 700)), WHITE, 9, 1, 1.2)
    k = eout(seg(t, S[1] + 0.2, S[1] + 0.9))
    for i, cl in enumerate(SPEC_C):
        stroke(c, line((420, 700), (520 + i * 7, 860)), cl, 4, 1, 0.6)
        stroke(c, line((520 + i * 7, 860), (lerp(520 + i * 7, 760 + i * 40, k), lerp(860, 1180, k))), cl, 7, 1, 1.0)
    text(c, "GLASS SPLITS SUNLIGHT", W / 2, 1250, 44, WHITE, seg(t, S[1] + 0.4, S[1] + 0.7) * (1 - seg(t, T_PRISM - 0.5, T_PRISM - 0.3)), wt_="ExtraBold")
    # the atmosphere as a 'prism': a curved shell over Earth
    a = seg(t, T_PRISM - 0.4, T_PRISM)
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(-600, 1350, W + 600, 3100), 200, 140)
    stroke(c, q, EARTH_C := (80, 150, 255), 8, a, 1.0)
    q2 = skia.Path(); q2.addArc(skia.Rect.MakeLTRB(-680, 1270, W + 680, 3180), 200, 140)
    stroke(c, q2, (140, 200, 255), 18, 0.35 * a, 1.4, core=False)
    text(c, "THE AIR: A HUGE, WEAK PRISM", W / 2, 1680, 50, (140, 200, 255), a)
    cap(c, "IT'S REAL", t, S[1], T_PRISM - 0.45, 320, 110, WHITE)
    cap(c, "THE AIR IS A PRISM", t, T_PRISM - 0.4, S[2] - 0.06, 320, 96, WHITE)


def sc_bend(c, t):
    """rays from the Sun (below the horizon) curve down to the eye; blue/green curve the most"""
    stage(c, t, ground=False)
    e = skia.Path(); e.addArc(skia.Rect.MakeLTRB(-900, 1300, W + 900, 4000), 180, 180)
    fill(c, e, (30, 60, 140), 0.7); stroke(c, e, (80, 150, 255), 6, 1, 0.9)
    e2 = skia.Path(); e2.addArc(skia.Rect.MakeLTRB(-1000, 1180, W + 1000, 4120), 180, 180)
    stroke(c, e2, (140, 200, 255), 30, 0.18, 1.2, core=False)
    watt(c, 250, 1318, 0.45, t, look=1.0)
    sun_x, sun_y = 1040, 1240
    glow_blob(c, sun_x, sun_y, 160, SUNC, 0.6); fill(c, circle(sun_x, sun_y, 70), SUNC, 0.9)
    k = eout(seg(t, T_BENDS - 0.1, T_BENDS + 0.8))
    for i, (cl, sag) in enumerate(((SPEC_C[0], 70), (SPEC_C[3], 110), (SPEC_C[4], 140))):
        if i > 0 and t < T_MORE - 0.6: continue
        p = skia.Path(); p.moveTo(sun_x - 40, sun_y - 30 - i * 6); p.quadTo(650, 1060 - sag, 262, 1218)
        stroke(c, p, cl, 6, 1, 1.0, trim=(0, k if i == 0 else seg(t, T_MORE - 0.6, T_MORE)))
    text(c, "GREEN & BLUE BEND MORE", W / 2, 760, 56, FLASHG, seg(t, T_MORE - 0.2, T_MORE + 0.1))
    text(c, "BENDING EXAGGERATED", W / 2, 1700, 36, DIM, 1.0, wt_="ExtraBold")
    cap(c, "LIGHT BENDS", t, S[2], S[3] - 0.06, 320, 110, WHITE)


def stack_y(i, k):
    return HZ + 150 - i * 34 * k


def sc_stack(c, t):
    sky(c, t, a=0.6)
    k = eout(seg(t, T_STACK - 0.2, T_STACK + 0.6))
    sink = 60 * seg(t, T_STACK + 0.6, S[4])
    for i, cl in enumerate(SPEC_C):
        a = 0.55 if i in (0, 3, 4) else 0.35
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, HZ))
        fill(c, circle(W / 2, stack_y(i, k) + sink, 210), cl, a)
        stroke(c, circle(W / 2, stack_y(i, k) + sink, 210), cl, 4, 0.9, 0.8)
        c.restore()
    if t >= T_REDB:
        text(c, "RED: LOWEST", 860, HZ + 80, 46, SPEC_C[0], seg(t, T_REDB, T_REDB + 0.3))
    if t >= T_TOP - 1.0:
        text(c, "GREEN & BLUE: HIGHEST", W / 2, 640, 54, FLASHG, seg(t, T_TOP - 1.0, T_TOP - 0.7))
    text(c, "OFFSETS EXAGGERATED", W / 2, 1720, 36, DIM, 1.0, wt_="ExtraBold")
    cap(c, "A STACK OF SUNS", t, S[3], S[4] - 0.06, 320, 104, WHITE)


_SC = np.random.RandomState(4).rand(60, 3)


def sc_scatter(c, t):
    sky(c, t, a=0.6)
    z = lerp(1.0, 2.2, smooth(seg(t, T_LAST - 0.3, T_GRN2)))
    with cam(c, z, W / 2, HZ - (HZ - H / 2) / z, 0, t):
        sink = 60 + 70 * seg(t, S[4], T_GRN2)
        for i in (0, 1, 2, 3):
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, HZ))
            fill(c, circle(W / 2, stack_y(i, 1) + sink, 210), SPEC_C[i], 0.55 if i != 3 else 0.9)
            c.restore()
        kb = seg(t, T_SCAT - 0.1, T_SCAT + 1.2)                      # the blue image breaks into scattered light
        for j, (dx, dy, s) in enumerate(_SC):
            ang = dx * 2 * math.pi; dist = 60 + 700 * kb * (0.4 + s)
            x = W / 2 + math.cos(ang) * dist; y = stack_y(4, 1) + sink - 150 + math.sin(ang) * dist * 0.7
            if 700 < y < HZ: fill(c, circle(x, y, 5 + 4 * s), BLUE, 0.9 * (1 - kb * 0.6))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, HZ))
        fill(c, circle(W / 2, stack_y(4, 1) + sink, 210), BLUE, 0.6 * (1 - kb))
        c.restore()
    if t >= T_GRN2 - 0.1:
        ring(c, W / 2, HZ - 30, t, T_GRN2, 260, FLASHG, 0.7)
    text(c, "BLUE: SCATTERED AWAY", W / 2, 640, 54, BLUE, seg(t, T_SCAT, T_SCAT + 0.3) * (1 - seg(t, T_LAST - 0.3, T_LAST)))
    cap(c, "BYE, BLUE", t, S[4], T_LAST - 0.05, 320, 110, BLUE)
    cap(c, "LAST LIGHT: GREEN", t, T_LAST, S[5] - 0.06, 320, 100, FLASHG)


def sc_tips(c, t):
    sky(c, t)
    sun_set(c, W / 2, HZ + 150, 210)
    green_sliver(c, W / 2, HZ, 210, 0.6 + 0.4 * math.sin(t * 3) ** 2)
    sand = poly((0, 1640), (W, 1580), (W, H), (0, H)); fill(c, sand, (60, 46, 40), 1.0); stroke(c, sand, (200, 150, 110), 4, 0.8, 0.5, )
    watt(c, 300, 1740, 0.75, t, look=1.0)
    for i, (lab, tt) in enumerate((("FLAT SEA", T_FLAT), ("CLEAR AIR", T_CLEAR))):
        a = seg(t, tt, tt + 0.3)
        N.check(c, 560, 640 + i * 110, 34, seg(t, tt, tt + 0.3), a)
        text(c, lab, 760, 640 + i * 110, 56, WHITE, a)
    text(c, "ONLY GLANCE AT THE LAST SLIVER", W / 2, 1470, 46, GOLD, seg(t, T_GLANCE, T_GLANCE + 0.3))
    cap(c, "WHERE TO LOOK", t, S[5], S[6] - 0.06, 320, 104, WHITE)


def sc_follow(c, t):
    sky(c, t)
    sun_set(c, W / 2, HZ + 185, 210)
    green_sliver(c, W / 2, HZ, 210, 0.5 + 0.5 * math.sin(t * 4) ** 2)
    watt(c, 190, H - 120, 0.75, t, look=1.0)
    cap(c, "CATCH THE GREEN FLASH", t, S[6], END, 320, 84, FLASHG)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_prism), (S[2] - 0.04, sc_bend), (S[3] - 0.04, sc_stack),
          (S[4] - 0.04, sc_scatter), (S[5] - 0.04, sc_tips), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_FLASH, "ding"), (S[1] - 0.04, "cut"), (T_PRISM - 0.4, "ding2"), (S[2] - 0.04, "cut"),
                   (T_MORE, "pick"), (S[3] - 0.04, "cut"), (T_STACK, "land"), (S[4] - 0.04, "cut"), (T_GRN2, "ding"),
                   (S[5] - 0.04, "cut"), (T_FLAT, "pick"), (T_CLEAR, "pick"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "F"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], S[5], "F"), (S[5], S[6], "C"), (S[6], END + 1, "G")],
    riser=(T_LAST - 0.6, T_GRN2), hush=(T_SCAT - 0.1, T_SCAT + 0.5),
    sheet=[0.0, T_FLASH + 0.3, S[1] + 0.8, T_PRISM + 0.4, T_BENDS + 0.6, T_MORE + 0.4, T_STACK + 0.6, T_TOP + 0.3,
           T_SCAT + 0.6, T_GRN2 + 0.3, T_CLEAR + 0.4, T_GLANCE + 0.5, S[6] + 0.8])
