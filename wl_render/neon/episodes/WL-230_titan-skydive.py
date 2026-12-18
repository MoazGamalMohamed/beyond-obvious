# -*- coding: utf-8 -*-
"""WL-230 "What If You Skydived on Titan?" — Feb 1 2027, B slot. Neon kit episode.

Spine: hook (jump off a cliff on Titan) -> reveal (you wouldn't fall, you'd FLY) -> why (air ~4x thicker
than Earth's AND gravity ~1/7, so lift beats weight) -> payoff (strap on wings, flap, glide over the orange
dunes -> the one world where a human could fly like a bird). Follow nudge + UP NEXT handled by the kit.
"""
SPEC = {
    "id": "WL-230", "slug": "titan-skydive",
    "title": "What If You Skydived on Titan?",
    "lines": [
        "What if you jumped off a cliff on Saturn's moon, Titan?",
        "You wouldn't fall to your death. You'd fly.",
        "Titan's air is four times thicker than Earth's, and gravity is one seventh as strong.",
        "So strap on a pair of wings, flap your arms, and you lift right off the ground.",
        "No engine, no rocket. Just you, gliding over frozen orange dunes.",
        "It's the only world where a human could fly like a bird.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.34, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Titan surface gravity 1.35 m/s2 ~= 0.14 g (about one seventh of Earth) (NASA Titan fact sheet)",
        "Titan surface atmosphere ~1.45 bar, density ~4.4x Earth's at the surface (NASA Cassini-Huygens)",
        "R. Lorenz, 'Flight on Titan' / Scientific American: a human with wings could fly by flapping (2000s)",
        "Titan's orange haze + vast dune fields imaged by Cassini (2004-2017)",
    ],
    "next_tease": "WHY DOES THE NILE RUN NORTH?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    """cue time of a spoken word, with a fallback time if whisper transcribed it differently"""
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_JUMP = CW("jump", 0.0, S[0] + 0.5)
T_CLIFF = CW("cliff", S[0], S[0] + 1.2)
T_FALL = CW("fall", S[1], S[1] + 0.2)
T_FLY = CW("fly", S[1], S[1] + 1.0)
T_AIR = CW("air", S[2], S[2] + 0.3)
T_THICK = CW("thick", S[2], S[2] + 0.9)
T_GRAV = CW("gravity", S[2], S[2] + 2.2)
T_SEVEN = CW("strong", S[2], S[2] + 3.2)      # end of the "one-seventh ... as strong" line
T_WINGS = CW("wings", S[3], S[3] + 0.7)
T_FLAP = CW("flap", S[3], S[3] + 1.1)
T_LIFT = CW("lift", S[3], S[3] + 1.8)
T_GLIDE = CW("gliding", S[4], S[4] + 0.8)
T_DUNES = CW("dunes", S[4], S[4] + 1.8)
T_BIRD = CW("bird", S[5], S[5] + 1.2)

TITAN = (255, 150, 52)        # Titan's orange haze
AMBER = (255, 184, 92)
WING = CYAN


# ------------------------------------------------------------------ local props
def haze(c, t, a=1.0):
    """amber Titan glow banked along the horizon, over the brand stage"""
    glow_blob(c, W / 2, G - 40, 1200, TITAN, 0.22 * a)
    glow_blob(c, W * 0.3, G + 60, 700, AMBER, 0.14 * a)


def dunes(c, t, a=1.0, drift=0.0):
    """rolling orange dune silhouettes just above the ground line"""
    for layer, (base, amp, col_) in enumerate(((G - 10, 70, TITAN), (G + 40, 120, (210, 120, 44)))):
        p = skia.Path(); p.moveTo(-40, H)
        for i in range(9):
            x = -40 + i * (W + 80) / 8
            y = base - amp * (0.5 + 0.5 * math.sin(i * 1.3 + layer * 2 + t * 0.2 + drift))
            p.lineTo(x, y)
        p.lineTo(W + 40, H); p.close()
        fill(c, p, col_, (0.5 - layer * 0.12) * a)
        stroke(c, p, AMBER, 4, 0.5 * a, 0.7)


def cliff(c, x, y, w, h, a=1.0):
    """a neon cliff ledge the figure stands on / leaps from (top-left corner at x, y)"""
    p = poly((x, y), (x + w, y), (x + w, y + h), (x + w - 40, y + h), (x + 30, y + h - 30), (x, y + h - 70))
    fill(c, p, (40, 46, 90), 0.85 * a); stroke(c, p, WING, 5, a, 0.85)


def wing(c, sx, sy, side, length, droop, a=1.0, color=WING):
    """one neon wing from a shoulder (sx, sy). side -1/+1; length px; droop = tip rise/fall (flap)"""
    tipx = sx + side * length; tipy = sy - length * 0.12 + droop
    p = skia.Path(); p.moveTo(sx, sy)
    p.quadTo(sx + side * length * 0.5, sy - length * 0.5, tipx, tipy)
    p.quadTo(sx + side * length * 0.5, sy + length * 0.12, sx + side * length * 0.12, sy + length * 0.18)
    p.close()
    fill(c, p, color, 0.22 * a); stroke(c, p, color, 5, a, 0.9)
    for i in range(3):
        fx = sx + side * length * (0.34 + 0.22 * i); fy = sy - length * (0.16 - 0.04 * i) + droop * 0.6
        stroke(c, line((sx + side * length * 0.1, sy + 2), (fx, fy)), color, 3, 0.65 * a, 0.8)


def flyer(c, x, y, s, t, spread=0.0, flap=0.0, a=1.0, tilt=0.0, legs=True):
    """the brand figure with two wings. spread 0->1 folds->opens; flap>0 animates the tips."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.translate(-x, -y)
    N.character(c, x, y, s, t, a, legs=legs, look=0.0)
    sh_y = y - (52 + 118 * 0.72) * s                 # near the shoulders
    fl = math.sin(t * 7.0) * 42 * s * flap
    L = (60 + 150 * spread) * s
    for side in (-1, 1):
        wing(c, x + side * 24 * s, sh_y, side, L, fl * side, a)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t); haze(c, t); dunes(c, t)
    z = 1.0 + 0.05 * smooth(seg(t, 0, S[1]))
    with cam(c, z, W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_JUMP, 16, 0.4), t):
        cliff(c, 120, 720, 300, 360)
        jk = seg(t, T_JUMP, T_JUMP + 0.6)            # steps to the edge, then leaps
        fx = lerp(300, 540, eout(jk)); fy = lerp(720, 900, ein(jk))
        flyer(c, fx, fy, 1.0, t, spread=0.0, flap=0.0, a=1.0, tilt=jk * 10)
        if jk > 0.3:
            for i in range(4):
                sparks(c, fx, fy, t, T_JUMP + 0.3, 8, WING, 240, i + 3, 0.5)
                break
    cap(c, "A CLIFF ON TITAN", t, T_CLIFF - 0.1, S[0] + 2.0, 300, 104, AMBER)
    cap(c, "SO YOU JUMP...", t, S[0] + 2.0, S[1] - 0.08, 300, 104)


def sc_fly(c, t):
    stage(c, t); haze(c, t); dunes(c, t, drift=t * 0.1)
    with cam(c, 1.0 + 0.05 * seg(t, S[1], S[2]), W / 2, 900, punch(t, T_FLY, 20, 0.4), t):
        fallk = seg(t, S[1], T_FLY)                  # a beat of falling
        spread = eout(seg(t, T_FLY - 0.05, T_FLY + 0.4))
        fx = 560; fy = lerp(640, 820, fallk) - 180 * spread
        flyer(c, fx, fy, 1.05, t, spread=spread, flap=0.0, a=1.0, tilt=lerp(14, -6, spread))
        if spread > 0.1:
            ring(c, fx, fy - 120, t, T_FLY, 320, WING, 0.6)
            sparks(c, fx, fy - 120, t, T_FLY, 14, WING, 360, 5, 0.7)
    cap(c, "YOU DON'T FALL...", t, S[1], T_FLY - 0.08, 300, 104, RED)
    cap(c, "YOU FLY", t, T_FLY, S[2] - 0.08, 300, 150, WING)


def sc_why(c, t):
    stage(c, t, ground=False); haze(c, t, 0.7)
    with cam(c, 1.0 + 0.05 * seg(t, S[2], S[3]), W / 2, 980, punch(t, T_AIR, 12, 0.3) + punch(t, T_GRAV, 12, 0.3), t):
        fx, fy = W / 2, 980
        flyer(c, fx, fy, 0.95, t, spread=1.0, flap=0.4, a=1.0, legs=False)
        # big UP arrows = thick air pushing up (left), drawn on at T_AIR
        ak = seg(t, T_AIR, T_AIR + 0.5)
        for i in range(4):
            ph = (t * 1.1 + i * 0.3) % 1.0
            y0 = 1360 - ph * 520; x0 = 320
            if ak > i / 5:
                p = skia.Path(); p.moveTo(x0 - 40, y0 + 34); p.lineTo(x0, y0); p.lineTo(x0 + 40, y0 + 34)
                stroke(c, p, HOT := GOLD, 8, 0.85 * ak * (1 - abs(ph - 0.5)), 0.9)
        if ak > 0.4:
            text(c, "AIR 4x THICKER", 330, 560, 60, GOLD, seg(t, T_AIR + 0.2, T_AIR + 0.6), wt_="ExtraBold", maxw=560)
        # tiny DOWN arrow = weak gravity (right), drawn on at T_GRAV
        gk = seg(t, T_GRAV, T_GRAV + 0.5)
        if gk > 0:
            x1 = 820
            p = skia.Path(); p.moveTo(x1 - 22, 1180); p.lineTo(x1, 1206); p.lineTo(x1 + 22, 1180)
            stroke(c, line((x1, 1120), (x1, 1206)), CYAN, 6, gk, 0.9); stroke(c, p, CYAN, 6, gk, 0.9)
            text(c, "GRAVITY 1/7", 820, 980, 56, CYAN, seg(t, T_GRAV + 0.2, T_GRAV + 0.6), wt_="ExtraBold", maxw=460)
    cap(c, "THICK AIR, WEAK GRAVITY", t, S[2], T_SEVEN - 0.1, 300, 92)
    cap(c, "LIFT BEATS WEIGHT", t, T_SEVEN, S[3] - 0.08, 300, 100, WING)


def sc_glide(c, t):
    stage(c, t); haze(c, t); dunes(c, t, drift=t * 0.5)
    with cam(c, 1.0 + 0.05 * seg(t, S[3], END), W / 2, 900, punch(t, T_LIFT, 14, 0.3) + punch(t, T_BIRD, 14, 0.3), t):
        lift = eout(seg(t, T_LIFT, T_LIFT + 0.8))
        glide = seg(t, T_GLIDE, END)
        fx = lerp(420, 760, glide)
        fy = lerp(1080, 560, lift) + 26 * math.sin(t * 2.2)
        flyer(c, fx, fy, 1.0, t, spread=1.0, flap=1.0, a=1.0, tilt=-8 + 4 * math.sin(t * 2.2))
        if lift > 0.2:
            for i in range(3):
                ph = (t * 0.6 + i * 0.4) % 1.0
                stroke(c, line((fx - 150 - ph * 260, fy + 20 + i * 18), (fx - 60 - ph * 260, fy + 20 + i * 18)),
                       WING, 4, 0.5 * (1 - ph), 0.7)
    cap(c, "FLAP AND LIFT OFF", t, S[3], T_DUNES - 0.1, 300, 100, GOLD)
    cap(c, "FLY LIKE A BIRD", t, T_BIRD, T_NEXT - 0.1 if TEASE else END, 300, 104, WING)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fly), (S[2] - 0.04, sc_why), (S[3] - 0.04, sc_glide)]


def cues():
    c = [(0.02, "open"), (T_JUMP, "drop"), (T_FLY, "land"), (T_AIR, "ding"), (T_GRAV, "ding2"),
         (S[3] - 0.04, "cut"), (T_LIFT, "pick"), (T_BIRD, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], END + 1, "C")],
    riser=(S[1] + 0.2, T_FLY - 0.05), hush=(S[1] - 0.1, T_FLY - 0.1),
    sheet=[0.0, T_CLIFF + 0.4, T_JUMP + 0.5, S[1] + 0.3, T_FLY + 0.3, T_AIR + 0.5, T_GRAV + 0.4,
           T_LIFT + 0.4, T_GLIDE + 0.5, T_BIRD + 0.3])
