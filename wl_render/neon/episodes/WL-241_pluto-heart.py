# -*- coding: utf-8 -*-
"""WL-241 "Why Is Pluto's Heart Made of Frozen Nitrogen?" — Feb 7 2027, A slot. Neon kit episode.

Spine: hook (Pluto has a giant heart) -> fact (its left lobe is a nitrogen-ice glacier bigger than Texas) ->
it isn't frozen solid; it churns like a lava lamp -> nitrogen ice warmed from below rises in cells, sinks at the
edges (thermal convection) -> it resurfaces the plain, erasing craters -> value (a heart that still slowly beats,
billions of miles from the Sun). Follow + UP NEXT. NASA New Horizons (2015), Sputnik Planitia. Named: convection.
"""
SPEC = {
    "id": "WL-241", "slug": "pluto-heart",
    "title": "Why Is Pluto's Heart Made of Frozen Nitrogen?",
    "lines": [
        "Pluto has a giant heart carved into its surface.",
        "Its left half is a glacier of frozen nitrogen, wider than Texas.",
        "And it is not frozen solid. It slowly churns, like a cosmic lava lamp.",
        "Nitrogen ice, warmed from below, rises in huge cells and sinks at the edges.",
        "That erases every crater, resurfacing the whole plain in geological blinks.",
        "So Pluto's heart still beats, billions of miles from the Sun.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "NASA New Horizons (July 2015): Tombaugh Regio, the heart; its west lobe Sputnik Planitia is a N2-ice glacier",
        "The nitrogen ice convects in polygonal cells (warm ice rises, cools, sinks) - thermal (Rayleigh-Benard) convection",
        "Overturn resurfaces the plain on ~0.5 Myr timescales, so it is crater-free (youngest surface in the solar system)",
    ],
    "next_tease": "THE MOON AS CLOSE AS THE ISS?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_HEART = CW("heart", S[0], S[0] + 0.8)
T_GLAC = CW("glacier", S[1], S[1] + 0.5)
T_TEX = CW("Texas", S[1], S[1] + 1.7)
T_CHURN = CW("churns", S[2], S[2] + 0.3)
T_LAMP = CW("lamp", S[2], S[2] + 1.7)
T_RISE = CW("rises", S[3], S[3] + 0.6)
T_SINK = CW("sinks", S[3], S[3] + 1.6)
T_CRAT = CW("crater", S[4], S[4] + 0.9)
T_BEAT = CW("beats", S[5], S[5] + 0.7)
T_SUN = CW("Sun", S[5], S[5] + 1.6)

PLU = (205, 170, 135)
ICE = (210, 235, 245)
N2 = (150, 220, 230)


# ------------------------------------------------------------------ local props
def heart_path(cx, cy, s):
    p = skia.Path(); p.moveTo(cx, cy + 62 * s)
    p.cubicTo(cx - 92 * s, cy - 10 * s, cx - 56 * s, cy - 80 * s, cx, cy - 34 * s)
    p.cubicTo(cx + 56 * s, cy - 80 * s, cx + 92 * s, cy - 10 * s, cx, cy + 62 * s)
    p.close(); return p


def pluto(c, x, y, r, t, a=1.0, heart=1.0):
    glow_blob(c, x, y, r * 1.25, PLU, 0.10 * a)
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (54, 44, 36), 0.9 * a); stroke(c, gl, PLU, 6, a, 0.85)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    rs = np.random.RandomState(9)                                 # mottled dark patches
    for _ in range(6):
        px = x + rs.uniform(-r, r) * 0.8; py = y + rs.uniform(-r, r) * 0.8
        blob = skia.Path(); blob.addOval(skia.Rect.MakeXYWH(px, py, rs.uniform(40, 90), rs.uniform(30, 60)))
        fill(c, blob, (40, 32, 28), 0.5 * a)
    if heart > 0:                                                 # the bright nitrogen-ice heart
        hp = heart_path(x + r * 0.08, y + r * 0.02, r / 95 * 0.9)
        fill(c, hp, ICE, 0.85 * heart * a); stroke(c, hp, ICE, 4, heart * a, 0.9)
    c.restore()


def texas(cx, cy, s):
    """a rough Texas outline (panhandle + body)"""
    return poly((cx - 40 * s, cy - 60 * s), (cx - 10 * s, cy - 60 * s), (cx - 10 * s, cy - 40 * s),
                (cx + 48 * s, cy - 40 * s), (cx + 52 * s, cy + 6 * s), (cx + 20 * s, cy + 58 * s),
                (cx - 6 * s, cy + 44 * s), (cx - 30 * s, cy + 58 * s), (cx - 40 * s, cy + 10 * s))


def cells(c, cx, cy, t, a=1.0, flow=0.0):
    """polygonal convection cells: warm ice rises in the middle, sinks at the seams"""
    pts = [(-150, -120), (40, -150), (170, -40), (120, 120), (-70, 150), (-180, 30)]
    seeds = [(cx - 80, cy - 40), (cx + 90, cy - 10), (cx + 10, cy + 90), (cx - 60, cy + 70)]
    for i, (sx, sy) in enumerate(seeds):
        hexp = skia.Path()
        for k in range(6):
            ang = k * math.pi / 3 + i
            xx = sx + math.cos(ang) * (70 + 8 * ((i + k) % 3)); yy = sy + math.sin(ang) * (70 + 8 * ((i + k) % 3))
            (hexp.moveTo if k == 0 else hexp.lineTo)(xx, yy)
        hexp.close(); fill(c, hexp, (40, 70, 80), 0.35 * a); stroke(c, hexp, N2, 3, a, 0.5)
        if flow > 0:                                              # up in the centre
            uy = 36 * flow
            stroke(c, line((sx, sy + 20), (sx, sy - uy)), ICE, 4, flow * a, 0.8)
            p = poly((sx, sy - uy - 2), (sx - 8, sy - uy + 12), (sx + 8, sy - uy + 12)); stroke(c, p, ICE, 4, flow * a, 0.8)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_HEART, 14, 0.35), t):
        pluto(c, W / 2, 1040, 380, t, 1.0, heart=seg(t, T_HEART, T_HEART + 0.6))
        if t >= T_HEART:
            ring(c, W / 2 + 30, 1055, t, T_HEART, 200, ICE, 0.6)
    cap(c, "PLUTO HAS A HEART", t, S[0] + 0.1, S[1] - 0.08, 300, 100, ICE)


def sc_glacier(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[1], S[2]), W / 2, 980, punch(t, T_GLAC, 12, 0.3), t):
        hp = heart_path(W / 2, 1000, 3.4)
        fill(c, hp, (40, 90, 100), 0.5); stroke(c, hp, N2, 6, 1.0, 0.85)
        text(c, "FROZEN NITROGEN", W / 2, 700, 64, N2, seg(t, T_GLAC, T_GLAC + 0.4), wt_="Black")
        if t >= T_TEX:                                            # Texas, to scale, inside the heart
            tk = seg(t, T_TEX, T_TEX + 0.4)
            stroke(c, texas(W / 2 + 10, 1030, 1.6), GOLD, 5, tk, 0.85)
            text(c, "TEXAS", W / 2 + 10, 1150, 40, GOLD, tk, wt_="ExtraBold")
    cap(c, "A GLACIER OF FROZEN NITROGEN", t, S[1], T_TEX - 0.1, 300, 74, N2)
    cap(c, "WIDER THAN TEXAS", t, T_TEX, S[2] - 0.08, 300, 92, GOLD)


def sc_convect(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[2], S[4]), W / 2, 1000, punch(t, T_CHURN, 12, 0.3) + punch(t, T_RISE, 12, 0.3), t):
        cells(c, W / 2, 1040, t, 1.0, flow=seg(t, T_RISE - 0.3, T_SINK + 0.4))
        if t >= T_LAMP:
            text(c, "LIKE A LAVA LAMP", W / 2, 700, 58, ICE, seg(t, T_LAMP, T_LAMP + 0.4) * (1 - seg(t, S[3] - 0.15, S[3])), wt_="ExtraBold")
        if t >= T_SINK:                                           # sink arrows at the seams
            text(c, "RISE", W / 2 - 80, 760, 42, ICE, seg(t, T_RISE, T_RISE + 0.4), wt_="ExtraBold")
            text(c, "SINK AT THE EDGES", W / 2, 1360, 44, N2, seg(t, T_SINK, T_SINK + 0.4), wt_="ExtraBold")
    cap(c, "IT CHURNS LIKE A LAVA LAMP", t, S[2], T_SINK - 0.1, 300, 78, ICE)
    cap(c, "WARM ICE RISES, COOL ICE SINKS", t, T_SINK, S[4] - 0.08, 300, 70, N2)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[4], END), W / 2, 980, punch(t, T_BEAT, 16, 0.35), t):
        beat = 1.0 + 0.05 * math.sin(max(0, t - T_BEAT) * 7) * (t >= T_BEAT)   # a gentle pulse
        pluto(c, W / 2, 1040, 360 * beat, t, 1.0, heart=1.0)
        if t >= S[4]:
            text(c, "NO CRATERS", W / 2, 680, 54, N2, seg(t, S[4], S[4] + 0.4) * (1 - seg(t, S[5] - 0.2, S[5])), wt_="ExtraBold")
    cap(c, "ALWAYS RESURFACING", t, S[4], T_BEAT - 0.1, 300, 92, N2)
    cap(c, "A HEART THAT STILL BEATS", t, T_BEAT, T_NEXT - 0.1 if TEASE else END, 300, 86, ICE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_glacier), (S[2] - 0.04, sc_convect), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HEART, "ding"), (S[1] - 0.04, "cut"), (T_TEX, "drop"), (S[2] - 0.04, "cut"),
         (T_LAMP, "ding"), (S[4] - 0.04, "cut"), (T_BEAT, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=None, hush=(T_HEART - 0.15, T_HEART + 0.4),
    sheet=[0.0, T_HEART + 0.4, S[1] + 0.3, T_TEX + 0.4, S[2] + 0.3, T_LAMP + 0.4, T_SINK + 0.4,
           S[4] + 0.3, T_BEAT + 0.4])
