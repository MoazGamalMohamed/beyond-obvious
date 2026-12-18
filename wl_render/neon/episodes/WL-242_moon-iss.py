# -*- coding: utf-8 -*-
"""WL-242 "What If the Moon Were as Close as the ISS?" — Feb 7 2027, B slot. Neon kit episode.

Spine: hook (bring the Moon as close as the space station orbits) -> fact (it would swallow the sky and start
tearing Earth apart) -> this close it looms over the horizon, far bigger than any full moon -> its gravity heaves
the oceans into miles-high tides and cracks the crust -> it sits deep inside Earth's Roche limit, where tides shred
a moon into a ring -> value (pull a moon in too close and you get rubble and rings, not two worlds). Follow + UP NEXT.
Named physics: the Roche limit (tidal disruption). The scenario is illustrative, not a literal 400 km placement.
"""
SPEC = {
    "id": "WL-242", "slug": "moon-iss",
    "title": "What If the Moon Were as Close as the ISS?",
    "lines": [
        "Bring the Moon down as close as the space station orbits.",
        "It wouldn't hang there quietly. It would swallow the sky and tear at the Earth.",
        "This close, the Moon would loom over the horizon, far bigger than any full moon.",
        "Its gravity would heave the oceans into tides miles high and crack the crust.",
        "And it would sit deep inside Earth's Roche limit, where tides shred a moon into a ring.",
        "Pull a moon in too close and you don't get two worlds. You get rubble, and rings.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Roche limit: the distance within which a body held together only by self-gravity is torn apart by tides",
        "Earth-Moon rigid Roche limit ~9,500 km (fluid ~18,000 km) from Earth's centre; the ISS orbits ~400 km up (~6,800 km from centre) - far inside it",
        "Tidal force scales as 1/distance^3, so shrinking the orbit raises ocean tides and crustal stress enormously",
    ],
    "next_tease": "HOW WE WEIGHED THE WHOLE EARTH?",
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
T_ORBITS = CW("orbits", S[0], S[0] + 1.4)
T_SWAL = CW("swallow", S[1], S[1] + 1.0)
T_TEAR = CW("tear", S[1], S[1] + 1.7)
T_LOOM = CW("loom", S[2], S[2] + 0.6)
T_FULL = CW("full", S[2], S[2] + 1.8)
T_TIDE = CW("tides", S[3], S[3] + 0.9)
T_CRACK = CW("crack", S[3], S[3] + 1.6)
T_ROCHE = CW("limit", S[4], S[4] + 1.3)   # whisper writes "Roche" as "rock"; key off the next word
T_SHRED = CW("shred", S[4], S[4] + 1.8)
T_RING = CW("rings", S[5], S[5] + 1.5)

MOON = (215, 218, 228)
SEA = (84, 180, 230)
CRUST = (90, 80, 70)


# ------------------------------------------------------------------ local props
def moon_disc(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.1, MOON, 0.10 * a)
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (120, 124, 136), 0.9 * a); stroke(c, gl, MOON, 6, a, 0.9)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    rs = np.random.RandomState(4)
    for _ in range(7):
        cr = rs.uniform(0.08, 0.2) * r; px = x + rs.uniform(-r, r) * 0.7; py = y + rs.uniform(-r, r) * 0.7
        cp = skia.Path(); cp.addCircle(px, py, cr); fill(c, cp, (95, 98, 110), 0.7 * a); stroke(c, cp, (150, 152, 162), 2, a, 0.4)
    c.restore()


def city(c, y, a=1.0):
    """a small skyline along the horizon for scale"""
    rs = np.random.RandomState(2); x = 40
    while x < W - 40:
        w_ = rs.uniform(26, 56); h = rs.uniform(50, 150)
        b = skia.Path(); b.addRect(skia.Rect.MakeXYWH(x, y - h, w_, h))
        fill(c, b, (20, 26, 48), 0.9 * a); stroke(c, b, DIM, 2, a, 0.5)
        x += w_ + rs.uniform(10, 26)


def earth_tides(c, x, y, r, t, a=1.0, bulge=0.0, crack=0.0, moonx=None):
    """Earth with a tidal bulge drawn toward the Moon direction"""
    stretch = 1.0 + 0.32 * bulge
    c.save(); c.translate(x, y)
    ang = 0 if moonx is None else math.atan2(0, moonx - x)
    c.scale(stretch, 1.0 / (0.5 * stretch + 0.5))
    gl = skia.Path(); gl.addCircle(0, 0, r); fill(c, gl, (16, 40, 70), 0.9 * a); stroke(c, gl, (70, 150, 210), 6, a, 0.85)
    c.restore()
    if bulge > 0:                                                 # water pulled to the near side
        for sgn in (-1, 1):
            wb = skia.Path(); wb.addOval(skia.Rect.MakeLTRB(x + sgn * r * 0.7, y - r * 0.5, x + sgn * r * 1.3, y + r * 0.5))
            fill(c, wb, SEA, 0.35 * bulge * a)
    if crack > 0:
        rs = np.random.RandomState(6)
        for _ in range(5):
            a0 = rs.uniform(0, 2 * math.pi); r0 = rs.uniform(0.3, 0.9) * r
            x0 = x + math.cos(a0) * r0; y0 = y + math.sin(a0) * r0
            stroke(c, line((x0, y0), (x0 + rs.uniform(-30, 30), y0 + rs.uniform(-30, 30))), RED, 3, crack * a, 0.7)


def roche_ring(c, x, y, r, t, a=1.0, form=0.0):
    """a debris ring forming from a shredded moon"""
    rs = np.random.RandomState(8)
    for i in range(40):
        ang = rs.uniform(0, 2 * math.pi) + t * 0.4
        rr = r * (1.4 + 0.5 * rs.uniform()) * (0.4 + 0.6 * form)
        px = x + math.cos(ang) * rr; py = y + math.sin(ang) * rr * 0.4
        c.drawCircle(px, py, rs.uniform(2, 6), skia.Paint(AntiAlias=True, Color=col(MOON, (0.4 + 0.5 * rs.uniform()) * form * a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    city(c, 1560, 1.0)
    with cam(c, 1.0 + 0.05 * seg(t, 0, S[1]), W / 2, 1200, punch(t, 0.02, 10, 0.4) + punch(t, T_TEAR, 14, 0.4), t):
        rr = 150 + 520 * seg(t, S[0] + 0.3, T_TEAR)              # the Moon drops in and swells
        moon_disc(c, W / 2, 900 - 100 * seg(t, 0, T_TEAR), rr, t, 1.0)
    cap(c, "BRING THE MOON TO THE ISS'S ORBIT", t, S[0] + 0.1, T_SWAL - 0.1, 300, 70, MOON)
    cap(c, "IT WOULD SWALLOW THE SKY", t, T_SWAL, S[2] - 0.08, 300, 84, RED)


def sc_loom(c, t):
    stage(c, t, ground=False)
    city(c, 1620, 1.0)
    with cam(c, 1.0, W / 2, 1200, punch(t, T_LOOM, 12, 0.3), t):
        moon_disc(c, W / 2, 760, 560, t, 1.0)
        if t >= T_FULL:                                          # the real full moon, to scale
            moon_disc(c, 900, 1400, 26, t, seg(t, T_FULL, T_FULL + 0.4))
            text(c, "THE MOON YOU KNOW", 900, 1470, 34, DIM, seg(t, T_FULL, T_FULL + 0.4), wt_="ExtraBold")
    cap(c, "IT WOULD LOOM OVER THE HORIZON", t, S[2], T_FULL - 0.1, 300, 72, MOON)
    cap(c, "FAR BIGGER THAN ANY FULL MOON", t, T_FULL, S[3] - 0.08, 300, 70, MOON)


def sc_tides(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_TIDE, 12, 0.3) + punch(t, T_SHRED, 14, 0.3), t):
        moon_disc(c, 860, 760, 150, t, 1.0)
        earth_tides(c, 420, 1080, 230, t, 1.0, bulge=seg(t, T_TIDE - 0.3, T_TIDE + 0.5),
                    crack=seg(t, T_CRACK, T_CRACK + 0.6), moonx=860)
        if t >= T_ROCHE:
            stroke(c, circle(420, 1080, 410), RED, 4, seg(t, T_ROCHE, T_ROCHE + 0.5), 0.7, dash=[18, 14])
            text(c, "ROCHE LIMIT", 420, 560, 56, RED, seg(t, T_ROCHE, T_ROCHE + 0.4), wt_="Black")
    cap(c, "MILES-HIGH TIDES, A CRACKING CRUST", t, S[3], T_ROCHE - 0.1, 300, 68, SEA)
    cap(c, "DEEP INSIDE EARTH'S ROCHE LIMIT", t, T_ROCHE, S[5] - 0.08, 300, 70, RED)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[5], END), W / 2, 1020, punch(t, T_RING, 14, 0.3), t):
        gl = skia.Path(); gl.addCircle(W / 2, 1040, 200); fill(c, gl, (16, 40, 70), 0.9); stroke(c, gl, (70, 150, 210), 6, 1.0, 0.85)
        roche_ring(c, W / 2, 1040, 200, t, 1.0, form=seg(t, T_RING - 0.4, T_RING + 0.5))
        if seg(t, T_RING, T_RING + 0.3) > 0:
            text(c, "RUBBLE & RINGS", W / 2, 680, 60, MOON, seg(t, T_RING, T_RING + 0.4), wt_="ExtraBold")
    cap(c, "NOT TWO WORLDS...", t, S[5], T_RING - 0.1, 300, 100, MOON)
    cap(c, "...JUST RUBBLE AND RINGS", t, T_RING, T_NEXT - 0.1 if TEASE else END, 300, 86, MOON)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_loom), (S[3] - 0.04, sc_tides), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_TEAR, "drop"), (S[2] - 0.04, "cut"), (T_LOOM, "whoosh"), (S[3] - 0.04, "cut"),
         (T_CRACK, "no"), (T_ROCHE, "ding"), (S[5] - 0.04, "cut"), (T_RING, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Dm"), (S[2], S[3], "Am"), (S[3], S[5], "F"), (S[5], END + 1, "C")],
    riser=(S[0] + 0.3, T_TEAR), hush=(T_TEAR - 0.1, T_TEAR + 0.4),
    sheet=[0.0, T_SWAL + 0.3, T_TEAR + 0.4, S[2] + 0.3, T_FULL + 0.4, S[3] + 0.4, T_CRACK + 0.4,
           T_ROCHE + 0.4, T_RING + 0.4])
