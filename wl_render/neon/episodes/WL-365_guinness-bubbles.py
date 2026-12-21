# -*- coding: utf-8 -*-
"""WL-365 "Why Do the Bubbles in This Drink Fall Down?" -- Apr 10 2027, A slot. Neon kit episode.

Spine: hook (pour a dark stout: bubbles near the glass sink) -> looks impossible, bubbles are lighter ->
the glass is wider at the top, so rising bubbles drift away from the wall -> a thin bubble-free layer by the wall is
denser and slides down -> it drags the tiny nitrogen bubbles down while the middle keeps rising (a loop) ->
flip the glass shape (narrower at the top) and the wall bubbles rise instead. Generic stout, no brand or logo.
"""
SPEC = {
    "id": "WL-365", "slug": "guinness-bubbles",
    "title": "Why Do the Bubbles in a Stout Fall Down? 🍺",
    "lines": ["Pour a dark stout, and the bubbles near the glass don't rise. They sink.",
              "Bubbles are lighter than the drink, so this looks impossible.",
              "The trick is the glass. It's wider at the top, so rising bubbles drift away from the wall.",
              "That leaves a thin, bubble-free layer by the wall. It's heavier, so it slides down.",
              "And it drags the tiny nitrogen bubbles down with it, while the middle keeps rising.",
              "Flip the shape, narrow at the top, and the bubbles by the wall rise instead.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Benilov, Cummins & Lee 2012, 'Why do bubbles in Guinness sink?', American Journal of Physics 81, 88 (2013; arXiv 1205.5233): in a glass that widens upward, bubbles rise vertically away from the sloping wall, leaving a bubble-free, denser layer at the wall that flows down and carries small bubbles with it; in an 'anti-pint' (narrowing upward) the wall bubbles rise",
                "Stout is served with nitrogen-rich gas, giving very small bubbles that are easily dragged by the flow (Robinson et al., Univ. of Limerick)"],
    "next_tease": "WHAT IF A CAVE MADE ITS OWN CLOUDS?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_STOUT = CW("stout", S[0], S[0] + 0.5)
T_SINK = CW("sink", S[0], S[0] + 3.7)
T_LIGHT = CW("lighter", S[1], S[1] + 0.5)
T_IMP = CW("impossible", S[1], S[1] + 2.4)
T_GLASS = CW("glass", S[2], S[2] + 0.6)
T_WIDER = CW("wider", S[2], S[2] + 1.7)
T_DRIFT = CW("drift", S[2], S[2] + 3.9)
T_FREE = CW("bubble", S[3], S[3] + 0.9)
T_HEAVY = CW("heavier", S[3], S[3] + 3.0)
T_SLIDE = CW("slides", S[3], S[3] + 4.0)
T_DRAG = CW("drags", S[4], S[4] + 0.1)
T_NITRO = CW("nitrogen", S[4], S[4] + 1.1)
T_MIDDLE = CW("middle", S[4], S[4] + 3.7)
T_FLIP = CW("flip", S[5], S[5] + 0.1)
T_NARROW = CW("narrow", S[5], S[5] + 0.9)
T_RISE = CW("rise", S[5], S[5] + 3.6)

STOUT = (34, 20, 14)
CREAM = (245, 228, 190)
AMBER = (255, 170, 80)
BUB = (255, 225, 170)


def glass(c, cx, top, bot, wt_, wb, t, a=1.0, head=70, flow=True, n=120, seed=1, invert=False):
    """a plain pint glass in cross-section (wider at the top unless wt_ < wb), filled with stout and a cream head.
    Bubbles: in the middle they rise; in the thin layer by the wall they are dragged DOWN (or up if invert)."""
    def half(y): return lerp(wb, wt_, (bot - y) / (bot - top)) / 2
    body = poly((cx - wb / 2, bot), (cx + wb / 2, bot), (cx + wt_ / 2, top), (cx - wt_ / 2, top))
    fill(c, body, STOUT, 0.95 * a)
    hp = poly((cx - half(top + head) , top + head), (cx + half(top + head), top + head), (cx + wt_ / 2, top), (cx - wt_ / 2, top))
    fill(c, hp, CREAM, 0.9 * a)
    stroke(c, line((cx - half(top + head), top + head), (cx + half(top + head), top + head)), CREAM, 3, 0.6 * a, 0.4)
    if flow:
        rs = np.random.RandomState(seed)
        for i in range(n):
            u = rs.uniform(-1, 1); v0 = rs.uniform(); r = rs.uniform(2.5, 4.5)
            wall = abs(u) > 0.82
            if wall and not invert: v = (v0 - t * 0.10) % 1.0          # dragged down by the wall layer
            else: v = (v0 + t * (0.22 if not wall else 0.16)) % 1.0
            y = lerp(bot - 10, top + head + 8, v)
            x = cx + u * (half(y) - 10)
            fill(c, circle(x, y, r), BUB, 0.8 * a * (1 - seg(v, 0.92, 1.0)) * seg(v, 0.0, 0.06))
    stroke(c, body, WHITE, 6, a, 0.7)
    base = poly((cx - wb / 2 - 10, bot), (cx + wb / 2 + 10, bot), (cx + wb / 2 + 10, bot + 30), (cx - wb / 2 - 10, bot + 30))
    fill(c, base, WHITE, 0.15 * a); stroke(c, base, WHITE, 5, a, 0.6)


def down_arrow(c, x, y0, y1, color, a, w=6):
    if a <= 0.003: return
    stroke(c, line((x, y0), (x, y1)), color, w, a, 0.9)
    d = 1 if y1 > y0 else -1
    stroke(c, line((x - 18, y1 - d * 24), (x, y1), (x + 18, y1 - d * 24)), color, w, a, 0.9)


def sc_hook(c, t):
    stage(c, t, ground=False)
    glass(c, W / 2, 560, 1560, 520, 360, t, 1.0, n=170)
    a = 0.6 + 0.4 * math.sin(t * 4)
    for d in (-1, 1):
        down_arrow(c, W / 2 + d * 340, 820, 1180, AMBER, a)
    text(c, "SINKING", W / 2 + 0 , 1700, 64, AMBER, seg(t, T_SINK - 0.1, T_SINK + 0.2))
    cap(c, "THESE BUBBLES SINK", t, -0.4, S[1] - 0.08, 330, 86, WHITE)


def sc_imp(c, t):
    stage(c, t, ground=False)
    # one bubble in the drink: buoyancy says UP
    cx, cy = W / 2, 1000
    fill(c, poly((160, 620), (920, 620), (920, 1400), (160, 1400)), STOUT, 0.9)
    stroke(c, poly((160, 620), (920, 620), (920, 1400), (160, 1400)), WHITE, 4, 0.5, 0.3)
    k = seg(t, S[1], S[2])
    by = cy - 60 * math.sin(t * 3)
    fill(c, circle(cx, by, 70), BUB, 0.4); stroke(c, circle(cx, by, 70), BUB, 6, 1.0, 1.0)
    down_arrow(c, cx, by - 100, by - 260, CYAN, seg(t, T_LIGHT - 0.1, T_LIGHT + 0.2), 8)
    text(c, "LIGHTER: SHOULD RISE", cx, 1500, 54, CYAN, seg(t, T_LIGHT, T_LIGHT + 0.25))
    if t >= T_IMP:
        text(c, "?", cx + 200, by, 160, RED, seg(t, T_IMP, T_IMP + 0.2), 1.0 + 0.05 * math.sin(t * 6))
    cap(c, "BUT BUBBLES FLOAT UP", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def wall_zoom(c, t, show_gap, show_layer, slide):
    """close-up of the right wall: it leans outward going up; bubbles rise straight up, so a clear gap opens"""
    x_bot, x_top, yb, yt = 620, 900, 1560, 560
    def wx(y): return lerp(x_bot, x_top, (yb - y) / (yb - yt))
    liq = poly((60, yb), (x_bot, yb), (x_top, yt), (60, yt))
    fill(c, liq, STOUT, 0.95)
    if show_layer > 0:                                       # the bubble-free, denser layer along the wall
        lay = poly((x_bot - 90, yb), (x_bot, yb), (x_top, yt), (x_top - 90, yt))
        fill(c, lay, (90, 50, 30), 0.65 * show_layer)
        stroke(c, line((x_bot - 90, yb), (x_top - 90, yt)), AMBER, 3, 0.7 * show_layer, 0.5, dash=[12, 10])
    rs = np.random.RandomState(4)
    for i in range(70):                                      # rising bubbles: straight up
        x = rs.uniform(90, 600); v = (rs.uniform() + t * 0.18) % 1.0
        y = lerp(yb - 10, yt + 10, v)
        if x < wx(y) - 100 * show_gap - 10:
            fill(c, circle(x, y, 7), BUB, 0.85 * seg(v, 0, 0.05) * (1 - seg(v, 0.95, 1)))
    if slide > 0:
        for i in range(10):                                  # bubbles caught in the layer, carried down
            v = (i / 10 - t * 0.15) % 1.0
            y = lerp(yb - 10, yt + 10, v); x = wx(y) - 45
            fill(c, circle(x, y, 7), AMBER, 0.95 * slide)
        down_arrow(c, x_top - 40 + 0, 700, 980, AMBER, slide, 7)
    stroke(c, line((x_bot, yb + 30), (x_top, yt - 30)), WHITE, 7, 1.0, 0.8)
    text(c, "GLASS WALL", 960, 1500, 40, WHITE, 1.0, wt_="ExtraBold", rot=-74)


def sc_glass(c, t):
    stage(c, t, ground=False)
    wall_zoom(c, t, seg(t, T_DRIFT - 0.3, T_DRIFT + 0.8), 0.0, 0.0)
    if t >= T_WIDER:
        text(c, "WIDER AT THE TOP", W / 2, 1720, 62, WHITE, seg(t, T_WIDER, T_WIDER + 0.25))
    if t >= T_DRIFT:
        text(c, "BUBBLES GO STRAIGHT UP", W / 2, 1820, 46, BUB, seg(t, T_DRIFT, T_DRIFT + 0.25), wt_="ExtraBold")
    cap(c, "IT'S THE GLASS", t, S[2], S[3] - 0.08, 330, 92, WHITE)


def sc_layer(c, t):
    stage(c, t, ground=False)
    wall_zoom(c, t, 1.0, seg(t, T_FREE - 0.2, T_FREE + 0.4), seg(t, T_SLIDE - 0.3, T_SLIDE + 0.2))
    if t >= T_FREE:
        text(c, "NO BUBBLES HERE", W / 2, 1720, 58, AMBER, seg(t, T_FREE, T_FREE + 0.25))
    if t >= T_HEAVY:
        text(c, "HEAVIER, SO IT SLIDES DOWN", W / 2, 1820, 46, WHITE, seg(t, T_HEAVY, T_HEAVY + 0.25), wt_="ExtraBold")
    cap(c, "A HEAVY LAYER", t, S[3], S[4] - 0.08, 330, 92, WHITE)


def loop_arrow(c, cx, cy, rx, ry, d, t, a):
    """a circulation loop: up the middle, out at the top, down by the wall"""
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx if d < 0 else cx, cy - ry, cx if d < 0 else cx + rx, cy + ry))
    stroke(c, p, CYAN, 5, a, 0.9, dash=[30, 22], phase=(t * 80) * (1 if d > 0 else -1))


def sc_loop(c, t):
    stage(c, t, ground=False)
    glass(c, W / 2, 560, 1560, 520, 360, t, 1.0, n=170)
    a = seg(t, T_DRAG - 0.1, T_DRAG + 0.3)
    for d in (-1, 1):
        loop_arrow(c, W / 2, 1080, 200, 400, d, t, a * 0.8)
        down_arrow(c, W / 2 + d * 330, 860, 1240, AMBER, a)
    down_arrow(c, W / 2, 1300, 900, CYAN, seg(t, T_MIDDLE - 0.1, T_MIDDLE + 0.2), 7)
    if t >= T_NITRO:
        text(c, "TINY NITROGEN (N₂) BUBBLES", W / 2, 1700, 48, BUB, seg(t, T_NITRO, T_NITRO + 0.25), wt_="ExtraBold")
    if t >= T_MIDDLE:
        text(c, "MIDDLE: UP   WALL: DOWN", W / 2, 1800, 50, CYAN, seg(t, T_MIDDLE, T_MIDDLE + 0.25))
    cap(c, "A HIDDEN CONVEYOR BELT", t, S[4], S[5] - 0.08, 330, 78, WHITE)


def sc_flip(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, T_FLIP - 0.1, T_NARROW + 0.3))
    # the same glass morphs: top width shrinks below the base width
    wt_ = lerp(520, 300, k); wb = lerp(360, 480, k)
    inv = k > 0.6
    glass(c, W / 2, 620, 1560, wt_, wb, t, 1.0, n=170, invert=inv)
    if inv:
        a = seg(t, T_RISE - 0.4, T_RISE)
        for d in (-1, 1):
            down_arrow(c, W / 2 + d * 330, 1240, 860, GOLD, a)
    if t >= T_NARROW:
        text(c, "NARROW AT THE TOP", W / 2, 1700, 60, WHITE, seg(t, T_NARROW, T_NARROW + 0.25))
    if t >= T_RISE:
        text(c, "NOW THEY RISE", W / 2, 1800, 56, GOLD, seg(t, T_RISE, T_RISE + 0.25))
    cap(c, "FLIP THE GLASS", t, S[5], S[6] - 0.02, 330, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_imp), (S[2] - 0.04, sc_glass), (S[3] - 0.04, sc_layer),
          (S[4] - 0.04, sc_loop), (S[5] - 0.04, sc_flip)]


def cues():
    return sorted([(0.02, "open"), (T_SINK, "ding"), (S[1] - 0.04, "cut"), (T_IMP, "no"), (S[2] - 0.04, "cut"),
                   (T_WIDER, "pick"), (S[3] - 0.04, "cut"), (T_SLIDE, "land"), (S[4] - 0.04, "cut"), (T_NITRO, "ding"),
                   (S[5] - 0.04, "cut"), (T_RISE, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], END + 1, "F")],
    riser=(T_RISE - 0.8, T_RISE + 0.1), hush=(T_IMP - 0.1, T_IMP + 0.4),
    sheet=[0.0, T_SINK + 0.4, T_IMP + 0.5, T_WIDER + 0.5, T_DRIFT + 0.7, T_FREE + 0.7, T_SLIDE + 0.4, T_NITRO + 0.6, T_MIDDLE + 0.4, T_NARROW + 0.6, T_RISE + 0.5])
