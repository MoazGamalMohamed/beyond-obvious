# -*- coding: utf-8 -*-
"""WL-233 "Why Do Zebras Have Stripes?" — Feb 3 2027, A slot. Neon kit episode.

Spine: hook (stripes = camouflage, everyone says) -> reveal (a lion sees a zebra fine; not it) -> the
experiment (scientists put striped coats on horses and watched biting flies) -> result (flies veer off and
can't land on the stripes) -> value (stripes aren't for hiding; they're bug spray you wear). Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-233", "slug": "zebra-stripes",
    "title": "Why Do Zebras Have Stripes?",
    "lines": [
        "Why do zebras have stripes? Everyone says camouflage.",
        "But a lion sees a zebra just fine. So that's not it.",
        "Scientists dressed horses in striped coats and watched the flies.",
        "The biting flies kept veering off, unable to land on the stripes.",
        "The bold black and white pattern seems to jam a fly's landing.",
        "So the stripes aren't for hiding. They're bug spray you wear.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "T. Caro et al., 'Benefits of zebra stripes: behaviour of tabanid flies around zebras and horses', PLoS ONE (2019): horses in striped coats got far fewer successful fly landings",
        "Lions and hyenas detect zebras readily; the camouflage hypothesis is weakly supported",
        "Leading function of stripes: deterring biting flies (tabanids/tsetse) that carry disease",
    ],
    "next_tease": "WHAT IF EARTH WERE A CUBE?",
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
T_ZEBRA = CW("zebra", 0.0, S[0] + 0.3)
T_CAMO = CW("camouflage", S[0], S[0] + 1.6)
T_LION = CW("lion", S[1], S[1] + 0.3)
T_FINE = CW("fine", S[1], S[1] + 1.1)
T_COAT = CW("striped", S[2] + 0.6, S[2] + 1.8)
T_FLIES = CW("flies", S[2], S[2] + 2.6)
T_VEER = CW("veering", S[3], S[3] + 0.6)
T_LAND = CW("land", S[3], S[3] + 1.6)
T_JAM = CW("jam", S[4], S[4] + 1.6)
T_HIDE = CW("hiding", S[5], S[5] + 0.6)
T_SPRAY = CW("spray", S[5], S[5] + 1.6)

STRIPE = WHITE
FLY = (60, 70, 95)


# ------------------------------------------------------------------ local props
def quad(c, x, y, s, t, a=1.0, stripes=0.0, walk=0.0, color=WHITE):
    """a simple neon horse/zebra: body + neck + head + ears + 4 legs + tail. stripes 0..1 fades the bars in."""
    bx, by = x, y - 150 * s                               # body centre
    # legs
    bob = math.sin(t * 2) * 2 * s
    for i, lx in enumerate((-70, -30, 30, 70)):
        sw = math.sin(walk + i) * 14 * s if walk else 0
        stroke(c, line((bx + lx * s, by + 60 * s), (bx + lx * s + sw, y + bob)), color, 10 * s, a, 0.8)
    # body (ellipse)
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(bx - 120 * s, by - 70 * s, bx + 120 * s, by + 70 * s))
    fill(c, body, (18, 22, 50), 0.9 * a); stroke(c, body, color, 7 * s, a, 0.85)
    # short, thick neck + elongated horse muzzle (NOT a giraffe)
    neck = skia.Path(); neck.moveTo(bx + 85 * s, by - 18 * s)
    neck.quadTo(bx + 122 * s, by - 78 * s, bx + 150 * s, by - 108 * s)
    stroke(c, neck, color, 30 * s, a, 0.8)
    c.save(); c.translate(bx + 166 * s, by - 126 * s); c.rotate(-38)
    head = skia.Path(); head.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-32 * s, -74 * s, 32 * s, 40 * s), 26 * s, 26 * s))
    fill(c, head, (18, 22, 50), 0.9 * a); stroke(c, head, color, 6 * s, a, 0.85)
    for ex in (-15, 15):                                   # ears
        stroke(c, line((ex * s, -70 * s), (ex * s, -100 * s)), color, 7 * s, a, 0.8)
    c.drawCircle(14 * s, -32 * s, 5 * s, skia.Paint(AntiAlias=True, Color=col((18, 20, 40), a)))  # eye
    c.restore()
    for i in range(5):                                     # upright mane along the neck
        mx = bx + (92 + i * 15) * s; my = by - (24 + i * 19) * s
        stroke(c, line((mx, my), (mx + 10 * s, my - 22 * s)), color, 5 * s, a, 0.7)
    stroke(c, line((bx - 118 * s, by - 40 * s), (bx - 170 * s, by + 30 * s)), color, 8 * s, a, 0.8)  # tail
    # stripes, clipped to the body
    if stripes > 0.01:
        c.save(); cl = skia.Path(); cl.addOval(skia.Rect.MakeLTRB(bx - 120 * s, by - 70 * s, bx + 120 * s, by + 70 * s))
        c.clipPath(cl, doAntiAlias=True)
        n = 9
        for i in range(n):
            if i / n > stripes: break
            sx = bx - 110 * s + i * 24 * s
            stroke(c, line((sx, by - 80 * s), (sx - 18 * s, by + 80 * s)), STRIPE, 9 * s, a, 0.5)
        c.restore()


def fly(c, x, y, t, a=1.0, seed=0.0, color=RED):
    buzz = 10 * math.sin(t * 30 + seed); bz = 8 * math.cos(t * 26 + seed)
    px, py = x + buzz, y + bz
    c.drawCircle(px, py, 7, skia.Paint(AntiAlias=True, Color=col(color, a)))
    for dx in (-1, 1):
        w = skia.Path(); w.addOval(skia.Rect.MakeLTRB(px + dx * 4, py - 10, px + dx * 16, py - 2))
        stroke(c, w, color, 2.5, 0.7 * a, 0.6)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.04 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4), t):
        quad(c, 540, 1180, 1.6, t, 1.0, stripes=1.0)
    cap(c, "ZEBRA STRIPES", t, S[0] + 0.1, T_CAMO - 0.1, 300, 104)
    cap(c, "CAMOUFLAGE?", t, T_CAMO, S[1] - 0.08, 300, 120, GOLD)


def sc_lion(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.04 * seg(t, S[1], S[2]), W / 2, 980, punch(t, T_LION, 14, 0.3), t):
        quad(c, 400, 1160, 1.15, t, 1.0, stripes=1.0, walk=t * 3)
        # a lion's watching eyes + sightline
        lk = seg(t, T_LION, T_LION + 0.4)
        if lk > 0:
            ex, ey = 900, 780                             # a lion's eyes: side by side, watching
            for dx in (-42, 42):
                c.drawOval(skia.Rect.MakeLTRB(ex + dx - 38, ey - 24, ex + dx + 38, ey + 24), skia.Paint(AntiAlias=True, Color=col(GOLD, lk)))
                c.drawCircle(ex + dx, ey, 11, skia.Paint(AntiAlias=True, Color=col((20, 16, 8), lk)))
            stroke(c, line((ex - 40, ey + 36), (480, 1050)), GOLD, 4, 0.5 * lk, 0.7, dash=[16, 14])
            if t >= T_FINE:
                N.xmark(c, 540, 560, 70, back(seg(t, T_FINE, T_FINE + 0.25)), 1 - seg(t, S[2] - 0.2, S[2]), 14)
    cap(c, "A LION SEES IT FINE", t, S[1], T_FINE - 0.1, 300, 100)
    cap(c, "NOT CAMOUFLAGE", t, T_FINE, S[2] - 0.08, 300, 104, RED)


def sc_experiment(c, t):
    stage(c, t)
    with cam(c, 1.0, W / 2, 980, punch(t, T_COAT, 12, 0.3) + punch(t, T_LAND, 12, 0.3), t):
        # plain horse (left): flies land on it. striped horse (right): flies veer off.
        quad(c, 320, 1180, 0.92, t, 1.0, stripes=0.0, color=DIM)
        sc = seg(t, T_COAT, T_COAT + 0.5)
        quad(c, 800, 1180, 0.92, t, 1.0, stripes=sc)
        fk = seg(t, T_FLIES, T_FLIES + 0.4)
        if fk > 0:
            for i in range(3):                           # flies happily on the plain horse
                fly(c, 300 + i * 30, 900 + i * 30, t, fk, seed=i, color=RED)
            for i in range(3):                           # flies veer away from the striped one
                away = seg(t, T_VEER, T_VEER + 0.6)
                fx = lerp(820, 1010, away) + i * 14; fy = lerp(900, 760, away) + i * 20
                fly(c, fx, fy, t, fk, seed=i + 5, color=RED)
                if away > 0.3:
                    stroke(c, line((fx - 30, fy + 20), (fx, fy)), RED, 3, 0.5, 0.6)
        text(c, "PLAIN", 320, 760, 44, DIM, seg(t, T_COAT, T_COAT + 0.3), wt_="ExtraBold")
        text(c, "STRIPED", 800, 740, 44, WHITE, sc, wt_="ExtraBold")
    cap(c, "SAME HORSE, STRIPED COAT", t, S[2], T_LAND - 0.1, 300, 80)
    cap(c, "FLIES CAN'T LAND", t, T_LAND, S[4] - 0.08, 300, 104, CYAN)


def sc_value(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.05 * seg(t, S[4], END), W / 2, 980, punch(t, T_JAM, 12, 0.3) + punch(t, T_SPRAY, 14, 0.3), t):
        quad(c, W / 2, 1180, 1.2, t, 1.0, stripes=1.0)
        for i in range(4):                               # flies bounce off the pattern
            away = (t * 0.8 + i * 0.25) % 1.0
            fx = W / 2 + math.cos(i * 1.6) * (120 + away * 260); fy = 900 + math.sin(i * 1.6) * (80 + away * 180)
            fly(c, fx, fy, t, 1 - away, seed=i, color=RED)
    cap(c, "STRIPES JAM THE LANDING", t, S[4], T_SPRAY - 0.1, 300, 88, CYAN)
    cap(c, "BUG SPRAY YOU WEAR", t, T_SPRAY, T_NEXT - 0.1 if TEASE else END, 300, 104, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_lion), (S[2] - 0.04, sc_experiment), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_CAMO, "ask"), (T_LION, "cut"), (T_FINE, "no"), (T_COAT, "pick"),
         (T_LAND, "ding"), (S[4] - 0.04, "cut"), (T_SPRAY, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[4], "G"), (S[4], S[5], "F"), (S[5], END + 1, "C")],
    riser=None, hush=(T_FINE - 0.15, T_FINE + 0.4),
    sheet=[0.0, T_CAMO + 0.3, S[1] + 0.3, T_FINE + 0.3, T_COAT + 0.5, T_FLIES + 0.4, T_VEER + 0.5,
           S[4] + 0.3, T_SPRAY + 0.3])
