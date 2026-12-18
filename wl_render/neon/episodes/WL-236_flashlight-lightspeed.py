# -*- coding: utf-8 -*-
"""WL-236 "What If You Switched On a Flashlight at Light Speed?" — Feb 4 2027, B slot.
SEQUEL to the winner WL-116 "Light speed": same angle (relativity), NEW held-back fact = the invariance of c.

Spine: hook (you're on a ship at ~light speed) -> question (flashlight on; how fast is the beam?) -> wrong
intuition (barely faster? no) -> reveal (the beam still races off at the FULL speed of light, c) -> law
(Einstein's 2nd postulate: light's speed is the same for every observer). Follow nudge + UP NEXT by the kit.
"""
SPEC = {
    "id": "WL-236", "slug": "flashlight-lightspeed",
    "title": "What If You Switched On a Flashlight at Light Speed?",
    "lines": [
        "You're on a ship flying at almost the speed of light.",
        "You switch on a flashlight pointing forward. How fast does the beam go?",
        "You'd think barely faster than you. But no.",
        "The beam races ahead at the full speed of light, three hundred thousand kilometers a second.",
        "Chase light as hard as you like, and it always flees at exactly that speed.",
        "Einstein's rule: light moves at the same speed for everyone, however fast you go.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Second postulate of special relativity (Einstein 1905): the speed of light in vacuum, c, is the same for all inertial observers",
        "Velocities do not add the Galilean way near c; c is invariant, so a beam leaves any ship at c (not c+v)",
        "c = 299,792 km/s ~= 3x10^5 km/s; you can never catch up to your own light",
    ],
    "next_tease": "WHY CAN'T ELEPHANTS JUMP?",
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
T_SHIP = CW("ship", 0.0, S[0] + 0.4)
T_LIGHT1 = CW("light", S[0] + 1.3, S[0] + 2.0)
T_FLASH = CW("flashlight", S[1], S[1] + 0.3)
T_BEAM = CW("beam", S[1], S[1] + 1.8)
T_THINK = CW("think", S[2], S[2] + 0.2)
T_NO = CW("no", S[2], S[2] + 1.3)
T_RACES = CW("races", S[3], S[3] + 0.3)
T_FULL = CW("full", S[3], S[3] + 1.0)
T_KM = CW("kilometers", S[3], S[3] + 2.4)
T_CHASE = CW("chase", S[4], S[4] + 0.1)
T_FLEES = CW("flees", S[4], S[4] + 1.4)
T_EINST = CW("einstein", S[5], S[5] + 0.1)
T_EVERY = CW("everyone", S[5], S[5] + 1.8)

BEAM = (255, 244, 180)
SHIPC = CYAN


# ------------------------------------------------------------------ local props
def ship(c, x, y, s, t, a=1.0, flash=0.0):
    """a sleek neon ship pointing right, with a flashlight lamp at the nose"""
    body = poly((x - 90 * s, y - 34 * s), (x + 70 * s, y - 34 * s), (x + 120 * s, y),
                (x + 70 * s, y + 34 * s), (x - 90 * s, y + 34 * s))
    fill(c, body, (18, 24, 56), 0.9 * a); stroke(c, body, SHIPC, 6 * s, a, 0.85)
    stroke(c, poly((x - 90 * s, y - 34 * s), (x - 130 * s, y - 70 * s), (x - 60 * s, y - 34 * s), close=False), SHIPC, 6 * s, a, 0.8)
    c.drawCircle(x + 20 * s, y, 18 * s, skia.Paint(AntiAlias=True, Color=col(SHIPC, 0.5 * a)))  # window
    # flashlight lamp at the nose
    lamp = col(BEAM, a) if flash > 0.3 else col(DIM, a)
    c.drawCircle(x + 118 * s, y, 12 * s, skia.Paint(AntiAlias=True, Color=lamp))
    if flash > 0.3:
        glow_blob(c, x + 118 * s, y, 60 * s, BEAM, 0.4 * a)


def beam(c, x0, y, reach, a=1.0, label=True):
    """a bright light beam shooting right, arrowhead + 'c' tag at the front"""
    x1 = x0 + reach
    stroke(c, line((x0, y), (x1, y)), BEAM, 10, a, 1.0)
    p = poly((x1, y), (x1 - 34, y - 20), (x1 - 34, y + 20)); fill(c, p, BEAM, a)
    for i in range(5):                                       # photon dashes
        px = x0 + ((0.0 + i / 5)) * reach
        c.drawCircle(px, y, 5, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.6 * a)))
    if label:
        text(c, "c", x1 + 42, y, 72, BEAM, a, wt_="Black")


def speedlines(c, t, a=1.0, n=12):
    for i in range(n):
        yy = 300 + (i * 137) % 1500; ph = (t * 1.5 + i * 0.3) % 1.0
        x = W - ph * (W + 300); stroke(c, line((x, yy), (x + 180, yy)), SHIPC, 3, 0.3 * a * (1 - ph), 0.5)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False); speedlines(c, t)
    with cam(c, 1.0 + 0.04 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4), t):
        ship(c, 520, 900, 1.5, t, 1.0, flash=0.0)
        # a speedometer reading ~0.99c
        sk = seg(t, T_LIGHT1, T_LIGHT1 + 0.5)
        if sk > 0:
            cx, cy, r = W / 2, 1360, 150
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), 180, 180)
            stroke(c, arc, DIM, 8, sk, 0.6)
            ang = math.radians(180 + 178 * 0.99)
            stroke(c, line((cx, cy), (cx + math.cos(ang) * r * 0.9, cy + math.sin(ang) * r * 0.9)), RED, 7, sk, 0.9)
            text(c, "0.99c", cx, cy - 40, 60, RED, sk, wt_="ExtraBold")
    cap(c, "A SHIP AT LIGHT SPEED", t, S[0] + 0.1, T_LIGHT1 - 0.1, 300, 92, SHIPC)


def sc_question(c, t):
    stage(c, t, ground=False); speedlines(c, t)
    with cam(c, 1.0, W / 2, 900, punch(t, T_FLASH, 12, 0.3), t):
        fk = seg(t, T_FLASH, T_FLASH + 0.3)
        ship(c, 360, 820, 1.4, t, 1.0, flash=fk)
        if t >= T_BEAM - 0.2:
            br = seg(t, T_BEAM, T_BEAM + 0.5) * 560
            beam(c, 530, 820, br, seg(t, T_BEAM, T_BEAM + 0.3), label=False)
        # the tempting wrong guess
        gk = seg(t, T_THINK, T_THINK + 0.4)
        if gk > 0:
            text(c, "c + 0.99c ?", W / 2, 1200, 80, DIM, gk, wt_="ExtraBold")
            if t >= T_NO:
                N.xmark(c, W / 2, 1200, 80, back(seg(t, T_NO, T_NO + 0.25)), 1 - seg(t, S[3] - 0.2, S[3]), 16)
    cap(c, "HOW FAST IS THE BEAM?", t, S[1] + 0.2, T_THINK - 0.1, 300, 96, GOLD)
    cap(c, "NEARLY DOUBLE? NO.", t, T_NO, S[3] - 0.08, 300, 96, RED)


def sc_reveal(c, t):
    stage(c, t, ground=False); speedlines(c, t, 0.6)
    with cam(c, 1.0 + 0.04 * seg(t, S[3], S[4]), W / 2, 820, punch(t, T_RACES, 16, 0.35) + punch(t, T_FULL, 12, 0.3), t):
        ship(c, 280, 820, 1.3, t, 1.0, flash=1.0)
        br = eout(seg(t, T_RACES, T_RACES + 0.6)) * 560
        beam(c, 420, 820, br, 1.0, label=seg(t, T_FULL, T_FULL + 0.3) > 0)
        if seg(t, T_KM, T_KM + 0.4) > 0:
            text(c, "3x10^5 km/s", W / 2, 1200, 68, BEAM, seg(t, T_KM, T_KM + 0.4), wt_="ExtraBold")
    cap(c, "STILL THE FULL SPEED OF LIGHT", t, S[3], T_KM - 0.1, 300, 72, BEAM)
    cap(c, "YOU CAN'T CATCH IT", t, S[4] + 0.2, S[5] - 0.08, 300, 100, GOLD)


def sc_law(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[5], END), W / 2, 980, punch(t, T_EVERY, 14, 0.3), t):
        # two observers, both measure the same beam at c
        ship(c, 300, 760, 0.95, t, 1.0, flash=1.0)
        beam(c, 400, 760, 300, 1.0, label=True)
        N.character(c, 300, 1240, 0.7, t, 1.0)                 # a stationary watcher below
        beam(c, 430, 1140, 300, 1.0, label=True)
        text(c, "YOU", 300, 640, 40, SHIPC, 1.0, wt_="ExtraBold")
        text(c, "THEM", 300, 1330, 40, WHITE, 1.0, wt_="ExtraBold")
        ek = seg(t, T_EINST, T_EINST + 0.4)
        if ek > 0:
            text(c, "SAME c", W / 2 + 180, 950, 72, BEAM, ek, wt_="Black")
    cap(c, "SAME SPEED FOR EVERYONE", t, S[5], T_EVERY - 0.1, 300, 84)
    cap(c, "EINSTEIN'S LAW OF LIGHT", t, T_EVERY, T_NEXT - 0.1 if TEASE else END, 300, 92, BEAM)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_question), (S[3] - 0.04, sc_reveal), (S[5] - 0.04, sc_law)]


def cues():
    c = [(0.02, "open"), (T_LIGHT1, "pick"), (T_FLASH, "ding"), (T_THINK, "ask"), (T_NO, "no"),
         (T_RACES, "land"), (T_KM, "ding2"), (S[5] - 0.04, "cut"), (T_EINST, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "Dm"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(S[3] + 0.1, T_RACES - 0.05), hush=(T_NO - 0.15, T_NO + 0.4),
    sheet=[0.0, T_LIGHT1 + 0.4, S[1] + 0.3, T_BEAM + 0.3, T_THINK + 0.4, T_NO + 0.3, T_RACES + 0.4,
           T_KM + 0.3, S[5] + 0.4, T_EINST + 0.4])
