# -*- coding: utf-8 -*-
"""WL-340 "What If You Could See Wi-Fi?" -- Mar 28 2027, B slot. Neon kit episode.

Spine: hook (your router would glow through the walls) -> twist (to see it sharply your eyes would have to
be over a kilometer wide) -> why (Wi-Fi is light with 12.5 cm waves) -> scale (~2x10^5 longer than visible)
-> physics (diffraction limit: sharpness ~ eye size / wavelength) -> value (with normal eyes: one big blur).
"""
SPEC = {
    "id": "WL-340", "slug": "see-wifi",
    "title": "What If You Could See Wi-Fi?",
    "lines": ['If you could see Wi-Fi, your router would glow through the walls like a lamp.', 'But to see it sharply, your eyes would need to be over a kilometer wide.', 'Wi-Fi is light too, just with waves about twelve centimeters long.', "That's over two hundred thousand times longer than the light you see.", 'And how sharp you see depends on the wave size against the size of your eye.', 'With normal eyes, Wi-Fi would be one big blur. No picture at all.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Wi-Fi 2.4 GHz -> wavelength c/f = 12.5 cm; visible light ~0.55 um -> ratio ~2.3e5', 'Diffraction limit: angular resolution ~1.22 lambda/D; same sharpness as a 5 mm pupil needs D ~ 5 mm x 2.3e5 ~ 1.1 km', 'Drywall/wood are largely transparent at 2.4 GHz'],
    "next_tease": "WHY DO CLOUDS SOMETIMES LOOK LIKE OCEAN WAVES?",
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


T_GLOW = CW("glow", S[0], S[0] + 2.4)
T_WALL = CW("walls", S[0], S[0] + 3.4)
T_KM = CW("kilometer", S[1], S[1] + 3.2)
T_WAVES = CW("waves", S[2], S[2] + 2.2)
T_TIMES = CW("times", S[3], S[3] + 1.6)
T_SEE = CW("see", S[3] + 1.0, S[3] + 2.8)
T_SHARP = CW("sharp", S[4], S[4] + 1.0)
T_EYE = CW("eye", S[4] + 1.5, S[4] + 3.6)
T_BLUR = CW("blur", S[5], S[5] + 2.2)

WIFI = (120, 255, 200)
SPEC_COLS = [(255, 80, 80), (255, 170, 60), (255, 240, 80), (90, 230, 120), (80, 170, 255), (170, 110, 255)]


def router(c, x, y, s=1.0, a=1.0):
    body = poly((x - 90 * s, y), (x + 90 * s, y), (x + 76 * s, y - 50 * s), (x - 76 * s, y - 50 * s))
    fill(c, body, WHITE, 0.2 * a); stroke(c, body, WHITE, 4, a, 0.6)
    for dx in (-50, 50):
        stroke(c, line((x + dx * s, y - 50 * s), (x + dx * 1.3 * s, y - 150 * s)), WHITE, 6 * s, a, 0.6)
    for i in range(4):
        c.drawCircle(x - 45 * s + i * 30 * s, y - 25 * s, 5 * s, skia.Paint(AntiAlias=True, Color=col(WIFI, a)))


def wifi_rings(c, x, y, t, a=1.0, rmax=700):
    for i in range(6):
        r = ((t * 160 + i * rmax / 6) % rmax)
        stroke(c, circle(x, y, r), WIFI, 6, a * (1 - r / rmax) * 0.9, 1.0)
    glow_blob(c, x, y, 240, WIFI, 0.35 * a)


def eye(c, x, y, w, a=1.0, iris=(80, 170, 255)):
    h = w * 0.42
    p = skia.Path(); p.moveTo(x - w / 2, y); p.quadTo(x, y - h, x + w / 2, y); p.quadTo(x, y + h, x - w / 2, y); p.close()
    fill(c, p, WHITE, 0.85 * a)
    c.save(); c.clipPath(p, doAntiAlias=True)
    fill(c, circle(x, y, h * 0.48), iris, a); fill(c, circle(x, y, h * 0.22), (10, 12, 25), a)
    c.restore()
    stroke(c, p, WHITE, max(3, w * 0.01), a, 0.6)


def wave(c, x0, x1, y, lam, amp, color, a=1.0, w=6, t=0.0):
    p = skia.Path(); n = int((x1 - x0) / 3)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        yy = y + amp * math.sin(2 * math.pi * (x - x0) / lam - t * 4)
        (p.moveTo if i == 0 else p.lineTo)(x, yy)
    stroke(c, p, color, w, a, 0.8)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    rx, ry = 300, G - 20
    wifi_rings(c, rx, ry - 120, t, seg(t, 0.2, T_GLOW))
    router(c, rx, ry, 1.0, 1.0)
    for wx in (560, 800):                                  # walls the signal shines through
        wall = poly((wx, G), (wx + 40, G), (wx + 40, 620), (wx, 620))
        fill(c, wall, (150, 150, 175), 0.25); stroke(c, wall, (170, 170, 200), 4, 0.9, 0.3)
    N.character(c, 960, G, 0.9, t, 1.0, look=-1.0)
    if t >= T_WALL:
        text(c, "THROUGH THE WALLS", W / 2, 560, 50, WIFI, seg(t, T_WALL, T_WALL + 0.3))
    cap(c, "IF YOU COULD SEE WI-FI", t, 0.1, S[1] - 0.08, 330, 80, WHITE)


def sc_eye(c, t):
    stage(c, t, ground=True)
    k = eout(seg(t, S[1] + 0.1, T_KM + 0.3))
    eye(c, W / 2, 880, lerp(160, 900, k), 1.0)
    N.character(c, 160, G, 0.5, t, 1.0)
    if t >= T_KM:
        dim_arrow(c, 90, 990, 1180, "OVER 1 km WIDE", GOLD, seg(t, T_KM, T_KM + 0.4), px=60)
    cap(c, "YOU'D NEED GIANT EYES", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def sc_waves(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2], S[2] + 0.3)
    wave(c, 60, 1020, 820, 480, 110, WIFI, a, 7, 0.0)
    if t >= T_WAVES:
        dim_arrow(c, 60 + 120, 60 + 600, 1010, "", WIFI, seg(t, T_WAVES, T_WAVES + 0.3))
        text(c, "Wi-Fi WAVE ~12 cm", W / 2, 1100, 54, WIFI, seg(t, T_WAVES, T_WAVES + 0.3))
        text(c, "(2.4 GHz)", W / 2, 1170, 38, DIM, seg(t, T_WAVES + 0.1, T_WAVES + 0.4), wt_="ExtraBold")
    if t >= S[3] - 0.04:
        b = seg(t, S[3], S[3] + 0.3)
        for i, cc in enumerate(SPEC_COLS):
            wave(c, 180 + i * 125, 290 + i * 125, 1420, 14, 10, cc, b, 4)
        text(c, "VISIBLE LIGHT ~0.5 µm", W / 2, 1520, 46, WHITE, b)
    if t >= T_TIMES:
        text(c, "~2 × 10⁵ TIMES LONGER", W / 2, 620, 60, GOLD, seg(t, T_TIMES, T_TIMES + 0.3))
    cap(c, "WI-FI IS LIGHT TOO", t, S[2], S[3] - 0.08, 330, 86, WHITE)
    cap(c, "LONGER WAVES", t, S[3], S[4] - 0.08, 330, 86, WHITE)


def sc_diff(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[4], S[4] + 0.3)
    # left: small eye + short waves -> sharp dot ; right: same eye + long waves -> spread blob
    for (cx, lam, col_, spread, lab) in ((290, 30, (255, 240, 120), 30, "LIGHT: SHARP"), (790, 220, WIFI, 230, "WI-FI: SMEARED")):
        wave(c, cx - 180, cx + 180, 640, lam, 30, col_, a, 5, t)
        eye(c, cx, 900, 200, a)
        glow_blob(c, cx, 1220, spread, col_, 0.55 * a)
        fill(c, circle(cx, 1220, max(10, spread * 0.25)), col_, 0.7 * a)
        text(c, lab, cx, 1420, 40, col_, seg(t, T_SHARP, T_SHARP + 0.3))
    if t >= T_EYE:
        text(c, "DIFFRACTION LIMIT", W / 2, 1560, 58, GOLD, seg(t, T_EYE, T_EYE + 0.3))
        text(c, "SHARPNESS ~ EYE SIZE / WAVELENGTH", W / 2, 1630, 36, WHITE, seg(t, T_EYE + 0.15, T_EYE + 0.45), wt_="ExtraBold")
    cap(c, "BIG WAVES BLUR", t, S[4], S[5] - 0.08, 330, 86, WHITE)


def sc_value(c, t):
    stage(c, t, ground=True)
    k = seg(t, S[5], T_BLUR + 0.3)
    glow_blob(c, W / 2, 900, lerp(250, 620, k), WIFI, 0.6)
    glow_blob(c, W / 2 - 150, 1000, lerp(200, 520, k), WIFI, 0.4)
    N.character(c, W / 2, G, 1.0, t, 1.0)
    if t >= T_BLUR:
        text(c, "NO PICTURE. JUST A GLOW.", W / 2, 560, 52, WHITE, seg(t, T_BLUR, T_BLUR + 0.3))
    cap(c, "ONE BIG BLUR", t, S[5], S[6] - 0.02, 330, 92, WIFI)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_eye), (S[2] - 0.04, sc_waves), (S[4] - 0.04, sc_diff), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_GLOW, "ding"), (S[1] - 0.04, "cut"), (T_KM, "land"), (S[2] - 0.04, "cut"),
                   (T_WAVES, "whoosh"), (T_TIMES, "ding"), (S[4] - 0.04, "cut"), (T_EYE, "ding"), (S[5] - 0.04, "cut"),
                   (T_BLUR, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_KM - 0.6, T_KM + 0.2), hush=(T_BLUR - 0.1, T_BLUR + 0.5),
    sheet=[0.0, T_WALL + 0.5, T_KM + 0.6, T_WAVES + 0.6, T_TIMES + 0.6, T_SHARP + 0.6, T_EYE + 0.6, T_BLUR + 0.6])
