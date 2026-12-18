# -*- coding: utf-8 -*-
"""WL-245 "Why Does Mars Have Blue Sunsets?" — Feb 9 2027, A slot. Neon kit episode.

Spine: hook (Mars's daytime sky is dusty butterscotch) -> fact (at sunset the glow around the Sun turns blue) ->
it's the reverse of Earth, and the cause is dust -> fine dust scatters red light out to the sides (tan day sky)
-> blue light scatters forward, so it haloes the setting Sun -> value (same star, different air; the colors swap).
Follow + UP NEXT. NASA Spirit/Pathfinder/Curiosity images. Named physics: Mie (dust) scattering vs Rayleigh (gas).
"""
SPEC = {
    "id": "WL-245", "slug": "mars-sunset",
    "title": "Why Does Mars Have Blue Sunsets?",
    "lines": [
        "By day, the Martian sky glows a dusty butterscotch.",
        "But at sunset, the halo around the Sun turns blue.",
        "It's the exact reverse of Earth, and the reason is the dust.",
        "Fine Martian dust scatters red light out to the sides, painting the day sky tan.",
        "But blue light scatters forward, so it pools in a glow right around the Sun.",
        "Same star, different air, and the colors simply swap.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Mars daytime sky is reddish/butterscotch; sunsets show a blue glow near the Sun (NASA Pathfinder, Spirit, Curiosity)",
        "Fine suspended dust (~1.5 um) forward-scatters; it removes red at wide angles and lets blue persist near the Sun (Mie scattering)",
        "Opposite of Earth, where molecular Rayleigh scattering gives a blue sky and red sunsets",
    ],
    "next_tease": "COULD YOU JUMP OFF A COMET?",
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
T_DAY = CW("day", S[0], S[0] + 0.3)
T_BUTTER = CW("butterscotch", S[0], S[0] + 1.6)
T_SUNSET = CW("sunset", S[1], S[1] + 0.5)
T_BLUE = CW("blue", S[1], S[1] + 1.5)
T_REV = CW("reverse", S[2], S[2] + 0.6)
T_DUST = CW("dust", S[2], S[2] + 1.6)
T_RED = CW("red", S[3], S[3] + 0.7)
T_TAN = CW("tan", S[3], S[3] + 1.9)
T_FWD = CW("forward", S[4], S[4] + 0.6)
T_POOL = CW("pools", S[4], S[4] + 1.3)
T_SWAP = CW("swap", S[5], S[5] + 1.4)

TAN = (214, 168, 110)
MARSB = (120, 170, 230)
DUSK = (170, 120, 90)


# ------------------------------------------------------------------ local props
def marsscape(c, horizon, t, a=1.0, sky_blue=0.0, sun_x=None, sun_y=None, sunglow="tan"):
    """Mars sky gradient + dune horizon + sun. sky_blue blends the horizon glow from tan to blue."""
    # sky as stacked bands (cheap gradient); sky_blue blends tan Mars dusk -> blue Earth day
    top = tuple(int((40, 30, 34)[j] * (1 - sky_blue) + (36, 86, 150)[j] * sky_blue) for j in range(3))
    bot = tuple(int(DUSK[j] * (1 - sky_blue) + (150, 185, 225)[j] * sky_blue) for j in range(3))
    for i in range(16):
        f = i / 15; y0 = 300 + f * (horizon - 300)
        cc = tuple(int(top[j] * (1 - f) + bot[j] * f) for j in range(3))
        r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(0, y0, W, y0 + (horizon - 300) / 15 + 2)); fill(c, r, cc, 0.9 * a)
    if sun_x is not None:                                      # the sun + its halo
        halo = (120, 170, 230) if sunglow == "blue" else (235, 180, 110)
        glow_blob(c, sun_x, sun_y, 230, halo, 0.5 * a)
        sd = skia.Path(); sd.addCircle(sun_x, sun_y, 54); fill(c, sd, (255, 220, 170), 0.95 * a)
    ground = skia.Path(); ground.addRect(skia.Rect.MakeLTRB(0, horizon, W, H)); fill(c, ground, (120, 70, 46), 0.95 * a)
    rs = np.random.RandomState(3)                             # dune ridges
    for i in range(4):
        yy = horizon + 60 + i * 120
        p = skia.Path(); p.moveTo(0, yy)
        for x in range(0, W + 1, 120): p.lineTo(x, yy + rs.uniform(-30, 30))
        stroke(c, p, (150, 90, 60), 3, a, 0.4)
    stroke(c, line((0, horizon), (W, horizon)), TAN, 3, a, 0.5)


def scatter(c, cx, cy, t, a=1.0, red=0.0, blue=0.0):
    """a dust grain scattering: red out to the sides, blue forward"""
    gr = skia.Path(); gr.addCircle(cx, cy, 26); fill(c, gr, TAN, 0.8 * a); stroke(c, gr, (230, 200, 150), 3, a, 0.7)
    stroke(c, line((cx - 260, cy), (cx - 40, cy)), WHITE, 4, a, 0.6)   # incoming light
    if red > 0:
        for ang in (-0.9, 0.9, -1.6, 1.6):
            vx, vy = math.cos(ang), math.sin(ang)
            varrow(c, cx + 30 * vx, cy + 30 * vy, vx, vy, 150 * red, RED, red)
    if blue > 0:
        varrow(c, cx + 30, cy, 1, 0, 190 * blue, CYAN, blue, 7)       # forward = blue


def varrow(c, px, py, ux, uy, length, color, a, w=6, head=14):
    x1, y1 = px + ux * length, py + uy * length
    stroke(c, line((px, py), (x1, y1)), color, w, a, 0.9)
    p = poly((x1, y1), (x1 - ux * head - uy * head * 0.6, y1 - uy * head + ux * head * 0.6),
             (x1 - ux * head + uy * head * 0.6, y1 - uy * head - ux * head * 0.6))
    stroke(c, p, color, w, a, 0.9)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, T_BUTTER, 10, 0.3) + punch(t, T_BLUE, 12, 0.3), t):
        bl = seg(t, T_SUNSET, T_BLUE + 0.4)
        marsscape(c, 1240, t, 1.0, sky_blue=0.0,
                  sun_x=W / 2 if t >= T_SUNSET else None, sun_y=1180,
                  sunglow="blue" if t >= T_BLUE else "tan")
    cap(c, "MARS BY DAY: DUSTY BUTTERSCOTCH", t, S[0] + 0.1, T_SUNSET - 0.1, 300, 70, TAN)
    cap(c, "AT SUNSET, A BLUE SUN", t, T_SUNSET, S[2] - 0.08, 300, 92, MARSB)


def panel(c, cx, sky_top, sky_bot, ground_col, sun_halo, sun_x_off, a=1.0):
    """a clean comparison panel: sky gradient + ground + a small sun with a small halo"""
    L, R, T_, B_, HZ = cx - 200, cx + 200, 580, 1340, 1120
    for i in range(12):
        f = i / 11; y0 = T_ + f * (HZ - T_)
        cc = tuple(int(sky_top[j] * (1 - f) + sky_bot[j] * f) for j in range(3))
        r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(L, y0, R, y0 + (HZ - T_) / 12 + 2)); fill(c, r, cc, a)
    gr = skia.Path(); gr.addRect(skia.Rect.MakeLTRB(L, HZ, R, B_)); fill(c, gr, ground_col, a)
    sx, sy = cx + sun_x_off, HZ - 30
    glow_blob(c, sx, sy, 90, sun_halo, 0.6 * a)
    sd = skia.Path(); sd.addCircle(sx, sy, 34); fill(c, sd, (255, 225, 175), 0.95 * a)
    stroke(c, poly((L, T_), (R, T_), (R, B_), (L, B_)), DIM, 3, a, 0.6)


def sc_reverse(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_REV, 12, 0.3), t):
        panel(c, 320, (36, 86, 150), (150, 185, 225), (70, 95, 70), (255, 150, 90), -110)   # Earth: blue sky, warm sun
        panel(c, 760, (46, 32, 36), (200, 150, 95), (120, 70, 46), (120, 170, 230), -110)    # Mars: tan sky, blue sun
        text(c, "EARTH", 320, 1410, 48, WHITE, seg(t, T_REV, T_REV + 0.4), wt_="ExtraBold")
        text(c, "blue sky · red sun", 320, 1466, 32, DIM, seg(t, T_REV + 0.1, T_REV + 0.5), wt_="ExtraBold")
        text(c, "MARS", 760, 1410, 48, WHITE, seg(t, T_REV, T_REV + 0.4), wt_="ExtraBold")
        text(c, "tan sky · blue sun", 760, 1466, 32, DIM, seg(t, T_REV + 0.1, T_REV + 0.5), wt_="ExtraBold")
    cap(c, "THE EXACT REVERSE OF EARTH", t, S[2], T_DUST - 0.1, 300, 80, WHITE)
    cap(c, "AND THE CAUSE IS THE DUST", t, T_DUST, S[3] - 0.08, 300, 80, TAN)


def sc_scatter(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_TAN, 12, 0.3) + punch(t, T_POOL, 12, 0.3), t):
        scatter(c, W / 2 - 60, 1020, t, 1.0, red=seg(t, T_RED, T_TAN + 0.3), blue=seg(t, T_FWD, T_POOL + 0.3))
        if t >= T_RED:
            text(c, "RED → SIDES", W / 2 + 240, 760, 46, RED, seg(t, T_TAN, T_TAN + 0.4), wt_="ExtraBold")
        if t >= T_FWD:
            text(c, "BLUE → FORWARD", W / 2 + 240, 1140, 46, CYAN, seg(t, T_POOL, T_POOL + 0.4), wt_="ExtraBold")
    cap(c, "DUST FLINGS RED OUT TO THE SIDES", t, S[3], T_POOL - 0.1, 300, 70, TAN)
    cap(c, "BLUE PASSES STRAIGHT THROUGH", t, T_POOL, S[5] - 0.08, 300, 74, MARSB)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_SWAP, 14, 0.3), t):
        marsscape(c, 1240, t, 1.0, sky_blue=0.0, sun_x=W / 2, sun_y=1160, sunglow="blue")
        if seg(t, T_SWAP, T_SWAP + 0.3) > 0:
            text(c, "THE COLORS SWAP", W / 2, 700, 58, MARSB, seg(t, T_SWAP, T_SWAP + 0.4), wt_="Black")
    cap(c, "SAME STAR, DIFFERENT AIR", t, S[5], T_SWAP - 0.1, 300, 88, TAN)
    cap(c, "SO MARS GETS A BLUE SUNSET", t, T_SWAP, T_NEXT - 0.1 if TEASE else END, 300, 76, MARSB)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_reverse), (S[3] - 0.04, sc_scatter), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_BLUE, "ding"), (S[2] - 0.04, "cut"), (T_DUST, "whoosh"), (S[3] - 0.04, "cut"),
         (T_TAN, "drop"), (T_POOL, "ding"), (S[5] - 0.04, "cut"), (T_SWAP, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "F"), (S[2], S[3], "Am"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=None, hush=(T_BLUE - 0.15, T_BLUE + 0.4),
    sheet=[0.0, T_BUTTER + 0.3, T_BLUE + 0.5, S[2] + 0.3, T_DUST + 0.4, S[3] + 0.3, T_TAN + 0.4,
           T_POOL + 0.4, T_SWAP + 0.4])
