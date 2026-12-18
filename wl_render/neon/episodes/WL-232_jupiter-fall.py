# -*- coding: utf-8 -*-
"""WL-232 "What If You Fell Into Jupiter?" — Feb 2 2027, B slot. Neon kit episode.

Spine: hook (fall into Jupiter -> where do you land?) -> reveal (nowhere; no solid ground) -> fall through
endless cloud bands -> why it kills you (pressure crushes, heat cooks as you go deeper) -> proof (NASA's
Galileo probe was destroyed within ~an hour, long before any 'surface') -> value (not a world you land on,
a bottomless storm). Follow nudge + UP NEXT handled by the kit.
"""
SPEC = {
    "id": "WL-232", "slug": "jupiter-fall",
    "title": "What If You Fell Into Jupiter?",
    "lines": [
        "What if you fell into Jupiter? Where would you land?",
        "Nowhere. Jupiter has no solid ground to hit.",
        "You'd just keep falling through endless bands of cloud.",
        "And the deeper you go, the worse it gets: crushed by pressure, cooked by heat.",
        "NASA's Galileo probe tried it, and was destroyed within an hour.",
        "Jupiter isn't a world you land on. It's a bottomless storm.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Jupiter is a gas giant with no solid surface; density/pressure rise continuously with depth (NASA)",
        "Galileo atmospheric probe (Dec 7 1995) transmitted ~58 min to ~22 bar / ~150 C before failing, then was crushed deeper (NASA JPL)",
        "Interior: molecular H2 -> metallic hydrogen under immense pressure; no sharp 'ground' for a falling body",
    ],
    "next_tease": "WHY DO ZEBRAS HAVE STRIPES?",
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
T_FELL = CW("fell", 0.0, S[0] + 0.3)
T_LAND = CW("land", S[0], S[0] + 1.6)
T_NO = CW("nowhere", S[1], S[1] + 0.1)
T_GROUND = CW("ground", S[1], S[1] + 1.2)
T_FALL = CW("falling", S[2], S[2] + 0.6)
T_DEEP = CW("deeper", S[3], S[3] + 0.3)
T_CRUSH = CW("crushed", S[3], S[3] + 1.6)
T_COOK = CW("cooked", S[3], S[3] + 2.6)
T_PROBE = CW("probe", S[4], S[4] + 0.8)
T_DESTROY = CW("destroyed", S[4], S[4] + 2.0)
T_STORM = CW("storm", S[5], S[5] + 1.6)

CREAM = (236, 222, 184)
TAN = (214, 172, 120)
RUST = (190, 118, 70)
DARKB = (120, 80, 62)
SPOT = (214, 96, 72)


# ------------------------------------------------------------------ local props
def jupiter(c, x, y, r, t, a=1.0):
    """banded gas giant with a red spot, clipped to a disc"""
    c.save()
    cl = skia.Path(); cl.addCircle(x, y, r); c.clipPath(cl, doAntiAlias=True)
    bands = [CREAM, TAN, RUST, CREAM, DARKB, TAN, RUST, CREAM, TAN, DARKB]
    bh = 2 * r / len(bands)
    for i, cc in enumerate(bands):
        yy = y - r + i * bh + 10 * math.sin(t * 0.5 + i)
        c.drawRect(skia.Rect.MakeLTRB(x - r, yy, x + r, yy + bh + 2), skia.Paint(Color=col(cc, a)))
    # Great Red Spot
    sx = x + r * 0.35 + 18 * math.sin(t * 0.3); sy = y + r * 0.22
    c.drawOval(skia.Rect.MakeLTRB(sx - 70, sy - 42, sx + 70, sy + 42), skia.Paint(AntiAlias=True, Color=col(SPOT, a)))
    c.restore()
    stroke(c, circle(x, y, r), CREAM, 5, a, 0.9)
    glow_blob(c, x, y, r * 1.5, RUST, 0.2 * a)


def bands_bg(c, t, scroll, a=1.0, warm=0.0):
    """full-frame horizontal cloud bands that scroll UP as you fall; warms/darkens with depth"""
    pal = [CREAM, TAN, RUST, DARKB]
    bh = 150
    for i in range(-1, H // bh + 2):
        yy = (i * bh + scroll) % (H + bh) - bh
        cc = pal[i % 4]
        cc = tuple(int(lerp(cc[j], (90, 50, 44)[j], warm * 0.6)) for j in range(3))
        c.drawRect(skia.Rect.MakeLTRB(0, yy, W, yy + bh + 1), skia.Paint(Color=col(cc, (0.9 - 0.25 * (i % 2)) * a)))
    glow_blob(c, W / 2, H / 2, 900, (90, 40, 40), 0.25 * a * warm)


def gauge(c, x, y, h, k, color, label, a=1.0):
    """a vertical meter filling from the bottom to fraction k, with a label under it"""
    w = 34
    fr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y, w, h), w / 2, w / 2)
    p = skia.Path(); p.addRRect(fr); fill(c, p, (26, 30, 60), 0.85 * a); stroke(c, p, WHITE, 4, a, 0.7)
    fh = (h - 10) * clamp(k)
    if fh > 2:
        ff = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + 6, y + h - fh - 5, w - 12, fh), (w - 12) / 2, (w - 12) / 2)
        pp = skia.Path(); pp.addRRect(ff); fill(c, pp, color, 0.95 * a)
        glow_blob(c, x, y + h - fh, 60, color, 0.3 * a)
    text(c, label, x, y + h + 48, 40, color, a, wt_="ExtraBold")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_FELL, 14, 0.35), t):
        jupiter(c, W / 2, 1120, 360, t)
        fk = seg(t, T_FELL, S[1])                      # tiny figure drops toward the planet
        fy = lerp(420, 700, eout(fk))
        N.character(c, W / 2, fy, 0.5, t, 1.0, fear=0.3 * fk)
        if fk > 0.2:
            for i in range(3):
                stroke(c, line((W / 2 - 8, fy - 60 - i * 40 - (t * 300 % 120)), (W / 2 - 8, fy - 90 - i * 40 - (t * 300 % 120))),
                       WHITE, 4, 0.4, 0.6)
    cap(c, "YOU FALL INTO JUPITER", t, S[0] + 0.1, T_LAND - 0.1, 300, 92)
    cap(c, "WHERE DO YOU LAND?", t, T_LAND, S[1] - 0.08, 300, 100, GOLD)


def sc_fall(c, t):
    scroll = (t - S[1]) * 420
    warm = seg(t, S[1], S[3])
    bands_bg(c, t, scroll, warm=warm)
    with cam(c, 1.0, W / 2, 980, punch(t, T_NO, 14, 0.3), t):
        fy = 760 + 40 * math.sin(t * 3)
        N.character(c, W / 2, fy, 0.72, t, 1.0, fear=0.4 + 0.3 * warm)
        for i in range(4):                             # streaks = still falling, no bottom
            yy = (t * 500 + i * 220) % (H + 200) - 100
            stroke(c, line((W / 2 - 150 + i * 90, yy), (W / 2 - 150 + i * 90, yy + 90)), WHITE, 3, 0.35, 0.5)
    cap(c, "NO GROUND. EVER.", t, T_NO, T_FALL - 0.1, 300, 104, RED)
    cap(c, "JUST ENDLESS CLOUD", t, T_FALL, S[3] - 0.08, 300, 100)


def sc_crush(c, t):
    scroll = (t - S[1]) * 420
    bands_bg(c, t, scroll, warm=1.0)
    with cam(c, 1.0, W / 2, 980, punch(t, T_CRUSH, 14, 0.3) + punch(t, T_COOK, 14, 0.3), t):
        sq = seg(t, T_CRUSH, T_CRUSH + 0.6)
        N.character(c, W / 2, 900, 0.72, t, 1.0, fear=0.7, squash=0.4 * sq)
        # inward pressure arrows
        if sq > 0:
            for ang in range(0, 360, 45):
                aa = math.radians(ang); ph = (t * 1.6) % 1.0
                r0 = 320 - ph * 150
                x0 = W / 2 + math.cos(aa) * r0; y0 = 900 + math.sin(aa) * r0
                p = poly((x0, y0), (x0 - math.cos(aa) * 36 - math.sin(aa) * 18, y0 - math.sin(aa) * 36 + math.cos(aa) * 18),
                         (x0 - math.cos(aa) * 36 + math.sin(aa) * 18, y0 - math.sin(aa) * 36 - math.cos(aa) * 18))
                stroke(c, p, CYAN, 6, 0.8 * sq, 0.9)
        gauge(c, 170, 560, 640, eout(seg(t, T_CRUSH, S[4] - 0.2)), CYAN, "PRESSURE", seg(t, T_CRUSH, T_CRUSH + 0.3))
        gauge(c, 910, 560, 640, eout(seg(t, T_COOK, S[4] - 0.2)), RED, "HEAT", seg(t, T_COOK, T_COOK + 0.3))
    cap(c, "CRUSHED AND COOKED", t, S[3] + 0.2, S[4] - 0.08, 300, 100, RED)


def sc_probe(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[4], END), W / 2, 980, punch(t, T_DESTROY, 18, 0.35) + punch(t, T_STORM, 12, 0.3), t):
        jupiter(c, W / 2, 1200, 380, t)
        pk = seg(t, S[4], T_DESTROY)                   # the probe descends on a tether of band layers
        py = lerp(560, 980, eout(pk))
        if t < T_DESTROY:
            # little probe: a cone + dish
            c.save(); c.translate(W / 2, py)
            p = poly((0, -34), (-34, 20), (34, 20)); fill(c, p, WHITE, 1.0); stroke(c, p, CYAN, 4, 1.0, 0.8)
            stroke(c, line((-46, 24), (46, 24)), CYAN, 5, 1.0, 0.8)
            c.restore()
            text(c, "~1 HOUR", W / 2 + 230, py, 54, GOLD, seg(t, S[4] + 0.3, S[4] + 0.7), wt_="ExtraBold")
        else:
            sparks(c, W / 2, 980, t, T_DESTROY, 18, RED, 420, 7, 0.7)
            ring(c, W / 2, 980, t, T_DESTROY, 300, RED, 0.5)
            N.xmark(c, W / 2, 980, 70, back(seg(t, T_DESTROY, T_DESTROY + 0.25)), 1 - seg(t, T_DESTROY + 0.9, END), 16)
    cap(c, "GALILEO PROBE: GONE IN AN HOUR", t, S[4], T_STORM - 0.1, 300, 72, GOLD)
    cap(c, "A BOTTOMLESS STORM", t, T_STORM, T_NEXT - 0.1 if TEASE else END, 300, 100, RED)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fall), (S[3] - 0.04, sc_crush), (S[4] - 0.04, sc_probe)]


def cues():
    c = [(0.02, "open"), (T_FELL, "drop"), (T_NO, "no"), (T_CRUSH, "cut"), (T_COOK, "ding2"),
         (S[4] - 0.04, "cut"), (T_DESTROY, "drop"), (T_STORM, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "Dm"), (S[3], S[4], "Em"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(S[3] + 0.2, T_CRUSH - 0.05), hush=(T_NO - 0.15, T_NO + 0.4),
    sheet=[0.0, T_LAND + 0.3, T_NO + 0.3, T_FALL + 0.4, T_CRUSH + 0.4, T_COOK + 0.4, S[4] + 0.4,
           T_DESTROY + 0.3, T_STORM + 0.3])
