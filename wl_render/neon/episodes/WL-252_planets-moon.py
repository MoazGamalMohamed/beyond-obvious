# -*- coding: utf-8 -*-
"""WL-252 "What If All the Planets Lined Up to the Moon?" — Feb 12 2027, B slot. Neon kit episode.

Spine: hook (the gap to the Moon looks empty) -> fact (line up the seven other planets side by side and
they fit) -> stacked end to end they span about 380,000 km -> the Moon sits about 384,000 km away, so they
fit with room to spare -> Jupiter alone eats more than a third of the gap -> value (every planet tucked
into one empty stretch of sky). Follow + UP NEXT. TO-SCALE strip: planet diameters laid end to end.
Numbers: sum of 7 mean diameters ~= 380,000 km; mean Earth-Moon distance ~= 384,400 km; Jupiter ~140,000 km
(~37%). Drawn to a single px/km scale so the strip genuinely fits the Earth-Moon span with a sliver to spare.
"""
SPEC = {
    "id": "WL-252", "slug": "planets-moon",
    "title": "What If All the Planets Lined Up to the Moon?",
    "lines": [
        "The gap between Earth and the Moon looks empty. But you could fill it.",
        "Line up all seven other planets, side by side, and they fit.",
        "Stacked edge to edge, they span about three hundred eighty thousand kilometers.",
        "The Moon sits about three hundred eighty four thousand kilometers away.",
        "They slot in with room to spare, and Jupiter alone eats a third of the gap.",
        "Every planet in the solar system, tucked into one empty stretch of sky.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.97,
    "sources": [
        "Mean Earth-Moon distance ~= 384,400 km (center to center)",
        "Sum of 7 other planets' mean diameters: Me 4879 + V 12104 + Ma 6771 + J 139822 + Sa 116460 + U 50724 + N 49244 ~= 380,000 km",
        "So all seven fit in the Earth-Moon gap with ~4,400 km to spare (at mean distance)",
        "Jupiter ~= 140,000 km ~= 37% of the span; the four giants dominate; the rocky planets are specks",
        "Drawn to one px/km scale; margin is real but thin (fails near lunar perigee, ~363,000 km)",
    ],
    "next_tease": "WHY FLAMINGOS STAND ON ONE LEG?",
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
T_FILL = CW("fill", S[0], S[0] + 1.8)
T_SEVEN = CW("seven", S[1], S[1] + 0.8)
T_FIT = CW("fit", S[1], S[1] + 2.1)
T_SPAN = CW("span", S[2], S[2] + 0.8)
T_MOON = CW("Moon", S[3], S[3] + 0.3)
T_SPARE = CW("spare", S[4], S[4] + 0.6)
T_JUP = CW("Jupiter", S[4], S[4] + 1.3)
T_TUCK = CW("tucked", S[5], S[5] + 1.2)

# to-scale strip geometry: X0..X1 = the Earth-Moon gap = 384,400 km
X0, X1, YB = 70.0, 1010.0, 980.0
KM_SPAN = 384400.0
PXPK = (X1 - X0) / KM_SPAN
# (name, mean diameter km, color)  -- order by distance from the Sun
PLANETS = [
    ("Me", 4879, (150, 150, 150)),
    ("V", 12104, (225, 200, 140)),
    ("Ma", 6771, (210, 110, 70)),
    ("J", 139822, (210, 170, 120)),
    ("Sa", 116460, (220, 205, 150)),
    ("U", 50724, (140, 210, 220)),
    ("N", 49244, (90, 130, 215)),
]


def strip_positions():
    xs = []; x = X0
    for name, d, c in PLANETS:
        r = d * PXPK / 2.0
        xs.append((name, x + r, r, c, d))
        x += d * PXPK
    return xs, x  # x = right edge of the stacked strip (km-accurate)


# ------------------------------------------------------------------ local props
def earth_glyph(c, x, y, r, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 40, 70), 0.95 * a); stroke(c, gl, (70, 150, 210), 3, a, 0.9)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    land = skia.Path(); land.addOval(skia.Rect.MakeLTRB(x - r * 0.6, y - r * 0.3, x + r * 0.2, y + r * 0.4))
    fill(c, land, (60, 150, 110), 0.6 * a); c.restore()


def moon_glyph(c, x, y, r, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (150, 150, 160), 0.95 * a); stroke(c, gl, (210, 210, 220), 2, a, 0.9)
    c.drawCircle(x - r * 0.3, y - r * 0.2, r * 0.22, skia.Paint(AntiAlias=True, Color=col((110, 110, 120), 0.7 * a)))


def planet(c, x, y, r, color, a=1.0, ring=False):
    glow_blob(c, x, y, r * 1.5, color, 0.18 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(color, a)))
    stroke(c, circle(x, y, r), (255, 255, 255), 1.5, a, 0.3)
    if ring:
        rp = skia.Path(); rp.addOval(skia.Rect.MakeLTRB(x - r * 1.8, y - r * 0.5, x + r * 1.8, y + r * 0.5))
        stroke(c, rp, (220, 205, 150), 3, a, 0.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4), t):
        earth_glyph(c, 140, YB, 56, 1.0)
        moon_glyph(c, 960, YB, 20, 1.0)
        stroke(c, line((205, YB), (935, YB)), DIM, 3, 0.6, 0.5)      # the empty gap
        text(c, "EARTH", 140, YB + 110, 36, (90, 170, 220), seg(t, S[0] + 0.2, S[0] + 0.6), wt_="ExtraBold")
        text(c, "MOON", 960, YB + 70, 32, (200, 200, 210), seg(t, S[0] + 0.2, S[0] + 0.6), wt_="ExtraBold")
        if t >= T_FILL:
            text(c, "384,000 km OF NOTHING", W / 2, YB - 150, 48, WHITE, seg(t, T_FILL, T_FILL + 0.4), wt_="Black")
    cap(c, "THE GAP TO THE MOON...", t, S[0] + 0.1, T_FILL - 0.1, 300, 90, WHITE)
    cap(c, "...LOOKS EMPTY. BUT IS IT?", t, T_FILL, S[1] - 0.08, 300, 80, CYAN)


def sc_fill(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_FIT, 14, 0.3) + punch(t, T_SPAN, 10, 0.25), t):
        earth_glyph(c, 40, YB, 34, 1.0)
        moon_glyph(c, 1035, YB, 16, 1.0)
        xs, right = strip_positions()
        prog = seg(t, S[1], T_SPAN + 0.3)                           # planets fill in left-to-right
        for i, (name, cx, r, color, d) in enumerate(xs):
            appear = min(1.0, max(0.0, prog * len(xs) - i))
            if appear <= 0:
                continue
            planet(c, cx, YB, r, color, appear, ring=(name == "Sa"))
        if t >= T_SPAN:
            # the span bracket under the strip
            stroke(c, line((X0, YB + 230), (right, YB + 230)), CYAN, 4, seg(t, T_SPAN, T_SPAN + 0.4), 0.8)
            text(c, "~380,000 km", (X0 + right) / 2, YB + 300, 48, CYAN, seg(t, T_SPAN, T_SPAN + 0.4), wt_="Black")
            text(c, "J", xs[3][1], YB + 4, 40, (60, 40, 20), seg(t, T_SPAN, T_SPAN + 0.4), wt_="Black")
            text(c, "SATURN", xs[4][1], YB + 4, 30, (60, 50, 20), seg(t, T_SPAN, T_SPAN + 0.4), wt_="Black")
    cap(c, "ALL SEVEN PLANETS, SIDE BY SIDE", t, S[1], T_SPAN - 0.1, 300, 70, WHITE)
    cap(c, "THEY STACK TO ~380,000 km", t, T_SPAN, S[3] - 0.08, 300, 70, CYAN)


def sc_fit(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_MOON, 12, 0.3) + punch(t, T_SPARE, 12, 0.3), t):
        earth_glyph(c, 40, YB, 34, 1.0)
        moon_glyph(c, 1035, YB, 16, 1.0)
        xs, right = strip_positions()
        for i, (name, cx, r, color, d) in enumerate(xs):
            planet(c, cx, YB, r, color, 1.0, ring=(name == "Sa"))
        # the two spans compared, lifted clear above the strip (strip top ~ YB-171)
        stroke(c, line((X0, YB - 300), (right, YB - 300)), CYAN, 5, 1.0, 0.85)                 # planets
        text(c, "PLANETS  ~380,000 km", (X0 + right) / 2, YB - 260, 36, CYAN, seg(t, S[3], S[3] + 0.4), wt_="ExtraBold")
        if t >= T_MOON:
            stroke(c, line((X0, YB - 380), (X1, YB - 380)), (255, 240, 170), 5, seg(t, T_MOON, T_MOON + 0.4), 0.85)  # to the Moon
            text(c, "TO THE MOON  ~384,000 km", W / 2, YB - 420, 36, (255, 240, 170), seg(t, T_MOON, T_MOON + 0.4), wt_="ExtraBold")
        if t >= T_SPARE:                                            # the thin real margin between the two ends
            stroke(c, line((right, YB - 300), (X1, YB - 300)), (80, 220, 140), 7, seg(t, T_SPARE, T_SPARE + 0.4), 0.9)
            text(c, "FITS, WITH A SLIVER TO SPARE", W / 2, YB + 300, 44, (120, 230, 170), seg(t, T_SPARE, T_SPARE + 0.4), wt_="Black")
    cap(c, "THE MOON IS JUST A BIT FARTHER", t, S[3], T_SPARE - 0.1, 300, 64, WHITE)
    cap(c, "SO THEY ALL FIT", t, T_SPARE, S[4] + 0.9, 300, 90, (120, 230, 170))


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_JUP, 14, 0.35) + punch(t, T_TUCK, 12, 0.3), t):
        earth_glyph(c, 40, YB, 34, 1.0)
        moon_glyph(c, 1035, YB, 16, 1.0)
        xs, right = strip_positions()
        for i, (name, cx, r, color, d) in enumerate(xs):
            dim = 0.35 if (name != "J" and t >= T_JUP and t < S[5]) else 1.0
            planet(c, cx, YB, r, color, dim, ring=(name == "Sa"))
        if t >= T_JUP and t < S[5]:                                  # highlight Jupiter's share
            jx, jr = xs[3][1], xs[3][2]
            stroke(c, line((jx - jr, YB + 230), (jx + jr, YB + 230)), (210, 170, 120), 5, seg(t, T_JUP, T_JUP + 0.4), 0.9)
            text(c, "JUPITER ~ 1/3", jx, YB + 300, 44, (220, 180, 130), seg(t, T_JUP, T_JUP + 0.4), wt_="Black")
    cap(c, "JUPITER ALONE EATS A THIRD", t, S[4] + 0.9, S[5] - 0.08, 300, 70, (220, 180, 130))
    cap(c, "EVERY PLANET, TUCKED IN", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 82, CYAN)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fill), (S[3] - 0.04, sc_fit), (S[4] + 0.86, sc_value)]


def cues():
    c = [(0.02, "open"), (T_FILL, "ding"), (S[1] - 0.04, "cut"), (T_FIT, "whoosh"), (T_SPAN, "land"),
         (S[3] - 0.04, "cut"), (T_MOON, "ding"), (T_SPARE, "land"), (S[4] + 0.86, "cut"), (T_JUP, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[4] + 0.86, "F"), (S[4] + 0.86, END + 1, "G")],
    riser=(T_FIT - 0.3, T_SPAN + 0.2), hush=(T_SPARE - 0.1, T_SPARE + 0.4),
    sheet=[0.0, T_FILL + 0.4, S[1] + 0.4, T_FIT + 0.3, T_SPAN + 0.4, S[3] + 0.4,
           T_MOON + 0.4, T_SPARE + 0.5, T_JUP + 0.4, S[5] + 0.3])
