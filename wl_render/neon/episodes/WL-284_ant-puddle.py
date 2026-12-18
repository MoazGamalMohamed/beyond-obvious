# -*- coding: utf-8 -*-
"""WL-284 "Shrink to an Ant and a Puddle Becomes a Death Trap" — Feb 28 2027, B slot. Neon kit episode.
RE-CUT of winner WL-118 (shrank to ant size): sharper hook, open on the deadly puddle, then back-explain.

Spine: hook (shrink to ant size and a puddle becomes a death trap) -> trap (touch the water and its skin wraps
around you and won't let go) -> name (surface tension: weak to us, a giant's grip at ant size) -> weight (the
water film clinging to you would weigh more than you do) -> why (shrink, and weight falls far faster than
surface: square-cube law) -> value (that's why insects are waxy and water-repellent). Follow + UP NEXT.
Source: J.B.S. Haldane, "On Being the Right Size" (1926): a man leaving a bath carries ~1 lb of water film,
a wet mouse about its own weight, "a wet fly has to lift many times its own weight". Weight ~ L^3, surface ~ L^2.
"""
SPEC = {
    "id": "WL-284", "slug": "ant-puddle",
    "title": "Shrink to an Ant and a Puddle Becomes a Death Trap",
    "lines": [
        "Shrink to the size of an ant, and a puddle becomes a death trap.",
        "Touch the water, and its skin wraps around you and won't let go.",
        "That skin is surface tension. Weak to us, a giant's grip to something tiny.",
        "Climb out wet, and the water clinging to you weighs more than you do.",
        "Shrink down, and your weight drops far faster than your surface. That's the square cube law.",
        "That's why insects are waxy and waterproof. For them, getting wet is the danger.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "J.B.S. Haldane, 'On Being the Right Size' (1926): a wet fly has to lift many times its own weight",
        "Surface tension of water ~0.072 N/m dominates over weight at millimetre scales",
        "Square-cube law: weight scales with size^3, surface area (and the clinging film) with size^2",
        "Insect cuticle is waxy and hydrophobic, which keeps the water film from forming",
    ],
    "next_tease": "WHY DOES THE MOON FLIP UPSIDE DOWN IN AUSTRALIA?",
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


T_TRAP = CW("death", S[0], S[0] + 2.6)
T_TOUCH = CW("touch", S[1], S[1] + 0.1)
T_WRAPS = CW("wraps", S[1], S[1] + 1.8)
T_GO = CW("go", S[1], S[1] + 3.0)
T_SURF = CW("surface", S[2], S[2] + 1.0)
T_GRIP = CW("grip", S[2], S[2] + 3.6)
T_CLIMB = CW("climb", S[3], S[3] + 0.1)
T_WEIGHS = CW("weighs", S[3], S[3] + 2.0)
T_DROPS = CW("drops", S[4], S[4] + 1.4)
T_LAW = CW("cube", S[4], S[4] + 4.4)
T_WAXY = CW("waxy", S[5], S[5] + 1.2)
T_DANGER = CW("danger", S[5], S[5] + 3.8)

WATER = (84, 170, 255)
ANT = (200, 110, 60)


def puddle_dome(c, cx, base, rx, h, t, a=1.0):
    """a water drop sitting on the ground: a dome with a bright meniscus line"""
    p = skia.Path()
    p.moveTo(cx - rx, base)
    p.cubicTo(cx - rx, base - h * 1.25, cx + rx, base - h * 1.25, cx + rx, base)
    p.close()
    fill(c, p, WATER, 0.28 * a)
    stroke(c, p, WATER, 5, a, 1.0)
    # highlight
    hl = skia.Path(); hl.moveTo(cx - rx * 0.55, base - h * 0.55)
    hl.quadTo(cx - rx * 0.3, base - h * 0.88, cx, base - h * 0.92)
    stroke(c, hl, WHITE, 4, 0.55 * a, 0.3)


def ant(c, x, y, s, t, a=1.0):
    """side-view ant silhouette: head, thorax, abdomen, six legs, antennae"""
    pa = skia.Paint(AntiAlias=True, Color=col(ANT, a))
    c.drawOval(skia.Rect.MakeXYWH(x - 60 * s, y - 34 * s, 70 * s, 50 * s), pa)        # abdomen
    c.drawOval(skia.Rect.MakeXYWH(x + 8 * s, y - 26 * s, 40 * s, 26 * s), pa)         # thorax
    c.drawCircle(x + 62 * s, y - 22 * s, 15 * s, pa)                                   # head
    for i, lx in enumerate((14, 26, 38)):
        sw = 5 * math.sin(t * 12 + i * 2)
        stroke(c, line((x + lx * s, y - 12 * s), (x + (lx - 14 + sw) * s, y + 2 * s), (x + (lx - 22 + sw) * s, y + 26 * s)), ANT, 4 * s, a, 0.0)
        stroke(c, line((x + lx * s, y - 12 * s), (x + (lx + 12 - sw) * s, y + 4 * s), (x + (lx + 22 - sw) * s, y + 26 * s)), ANT, 4 * s, a, 0.0)
    stroke(c, line((x + 70 * s, y - 32 * s), (x + 86 * s, y - 60 * s), (x + 104 * s, y - 64 * s)), ANT, 3 * s, a, 0.0)


def sc_hook(c, t):
    stage(c, t, ground=False)
    # a ground-level puddle, an ant-sized Watt at the edge, about to fall in
    with cam(c, 1.35, W / 2, G - 120):
        stroke(c, line((-400, G), (W + 400, G)), DIM, 4, 0.75, 0.7, core=False)
        puddle_dome(c, W / 2, G, 250, 150, t, 1.0)
        watt(c, 215, G, 0.32, t, look=1.0)
        ant(c, 790, G - 30, 0.9, t, 1.0)
    if t >= T_TRAP:
        text(c, "A DEATH TRAP", W / 2, 700, 64, RED, seg(t, T_TRAP, T_TRAP + 0.3), 0.8 + 0.2 * back(seg(t, T_TRAP, T_TRAP + 0.3)))
    cap(c, "AT ANT SIZE, A PUDDLE KILLS", t, 0.0, S[1] - 0.08, 300, 60, WHITE)


def sc_wrap(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_TOUCH, T_WRAPS + 0.6))
    cx = W / 2
    with cam(c, 1.35, W / 2, G - 120):
        stroke(c, line((-400, G), (W + 400, G)), DIM, 4, 0.75, 0.7, core=False)
        puddle_dome(c, cx, G, 250, 150, t, 1.0)
        # Watt walks in and gets swallowed by the skin
        wx = lerp(215, cx - 40, k)
        watt(c, wx, G - 30 * k, 0.32, t, look=1.0)
        if t >= T_WRAPS:
            g = seg(t, T_WRAPS, T_WRAPS + 0.4)
            stroke(c, circle(wx, G - 90, 70 + 4 * math.sin(t * 10)), WATER, 6, g, 1.0)
            text(c, "STUCK", wx, G - 220, 44, RED, g, wt_="Black")
    if t >= T_GO:
        text(c, "THE WATER WON'T LET GO", W / 2, 900, 48, WATER, seg(t, T_GO, T_GO + 0.4), wt_="Black")
    cap(c, "ITS SKIN GRABS YOU", t, S[1], S[2] - 0.08, 300, 68, WHITE)


def sc_tension(c, t):
    stage(c, t, ground=False)
    # zoomed surface: a stretched membrane of molecules holding hands
    y = 900
    g = seg(t, S[2], S[2] + 0.4)
    for i in range(11):
        x = 110 + i * 86
        dip = 70 * math.exp(-((x - W / 2) / 180.0) ** 2) * seg(t, T_SURF, T_SURF + 0.5)
        c.drawCircle(x, y + dip, 22, skia.Paint(AntiAlias=True, Color=col(WATER, g)))
        if i < 10:
            x2 = x + 86
            dip2 = 70 * math.exp(-((x2 - W / 2) / 180.0) ** 2) * seg(t, T_SURF, T_SURF + 0.5)
            stroke(c, line((x + 22, y + dip), (x2 - 22, y + dip2)), CYAN, 4, g, 0.6)
    watt(c, W / 2, y + 40, 0.3, t, a=seg(t, T_SURF, T_SURF + 0.4))
    if t >= T_SURF:
        text(c, "SURFACE TENSION", W / 2, 700, 64, CYAN, seg(t, T_SURF, T_SURF + 0.4), wt_="Black")
    if t >= T_GRIP:
        g2 = seg(t, T_GRIP, T_GRIP + 0.4)
        text(c, "US: BARELY FELT", 300, 1240, 38, WHITE, g2, wt_="Black")
        text(c, "TINY YOU: A GIANT'S GRIP", 700, 1320, 38, RED, g2, wt_="Black")
    cap(c, "WATER HAS A SKIN", t, S[2], S[3] - 0.08, 300, 72, WHITE)


def scale_pan(c, x, y, ang, a=1.0):
    pass


def sc_weight(c, t):
    stage(c, t, ground=False)
    # balance: tiny you vs the water film you carry out
    g = seg(t, S[3], S[3] + 0.4)
    tip = smooth(seg(t, T_WEIGHS - 0.2, T_WEIGHS + 0.6)) * 0.22
    px, py = W / 2, 1000
    stroke(c, line((px, py), (px, 1300)), WHITE, 6, g, 0.3)
    stroke(c, poly((px - 90, 1300), (px + 90, 1300), (px, 1250)), WHITE, 4, g, 0.3)
    L = 330
    lx, ly = px - L * math.cos(tip), py - L * math.sin(tip)
    rx, ry = px + L * math.cos(tip), py + L * math.sin(tip)
    stroke(c, line((lx, ly), (rx, ry)), GOLD, 7, g, 0.8)
    for x, y in ((lx, ly), (rx, ry)):
        stroke(c, line((x - 100, y + 110), (x + 100, y + 110)), GOLD, 5, g, 0.6)
        stroke(c, line((x, y), (x - 90, y + 110)), DIM, 2, g, 0.0); stroke(c, line((x, y), (x + 90, y + 110)), DIM, 2, g, 0.0)
    watt(c, lx, ly + 108, 0.32, t, a=g)
    # the water film: a blob bigger than Watt
    d = skia.Path(); d.moveTo(rx - 80, ry + 108)
    d.cubicTo(rx - 90, ry - 20, rx + 90, ry - 20, rx + 80, ry + 108); d.close()
    fill(c, d, WATER, 0.35 * g); stroke(c, d, WATER, 5, g, 1.0)
    text(c, "YOU", lx, ly + 170, 34, WHITE, g, wt_="Black")
    text(c, "THE WATER ON YOU", rx, ry + 170, 34, WATER, g, wt_="Black")
    if t >= T_WEIGHS:
        text(c, "THE WATER WINS", W / 2, 720, 64, WATER, seg(t, T_WEIGHS, T_WEIGHS + 0.4), wt_="Black")
    cap(c, "WET = TOO HEAVY TO CLIMB", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_law(c, t):
    stage(c, t, ground=False)
    # cubes shrinking: big cube -> small cube, with surface/weight readouts
    k = smooth(seg(t, S[4] + 0.2, T_DROPS + 0.6))
    cube(c, 330, 1050, 300, t, 1.0, solid=0.25, color=CYAN, w=6)
    cube(c, 820, 1150, lerp(300, 30, k), t, 1.0, solid=0.6, color=GOLD, w=5)
    text(c, "YOU", 330, 1110, 36, CYAN, 1.0, wt_="Black")
    text(c, "TINY YOU", 820, 1060, 36, GOLD, seg(t, T_DROPS, T_DROPS + 0.3), wt_="Black")
    text(c, "SIZE  ×1/10", W / 2, 1280, 42, WHITE, seg(t, S[4] + 0.2, S[4] + 0.6), wt_="Black")
    if t >= T_DROPS:
        g = seg(t, T_DROPS, T_DROPS + 0.4)
        text(c, "SURFACE  ×1/100", W / 2, 1360, 42, CYAN, g, wt_="Black")
        text(c, "WEIGHT  ×1/1000", W / 2, 1440, 50, GOLD, seg(t, T_DROPS + 0.3, T_DROPS + 0.7), wt_="Black")
    if t >= T_LAW:
        text(c, "SQUARE-CUBE LAW", W / 2, 560, 66, GOLD, seg(t, T_LAW, T_LAW + 0.4), wt_="Black")
    cap(c, "WEIGHT SHRINKS FASTEST", t, S[4], S[5] - 0.08, 300, 62, WHITE)


def sc_value(c, t):
    stage(c, t, ground=True)
    # an ant walking past; water beads up and rolls off its waxy body
    ax = 300 + 50 * (t - S[5])
    ant(c, ax, G - 70, 4.0, t, 1.0)
    for i, (dx, dy) in enumerate(((-150, -230), (0, -200), (120, -250))):
        gi = seg(t, T_WAXY + i * 0.12, T_WAXY + 0.3 + i * 0.12)
        stroke(c, circle(ax + dx, G + dy, 30), WATER, 4, gi, 0.8)
        fill(c, circle(ax + dx, G + dy, 30), WATER, 0.3 * gi)
    if t >= T_WAXY:
        text(c, "WAXY = WATERPROOF", W / 2, 820, 58, GOLD, seg(t, T_WAXY, T_WAXY + 0.4), wt_="Black")
    if t >= T_DANGER:
        text(c, "FOR THEM, WET = DANGER", W / 2, 910, 46, RED, seg(t, T_DANGER, T_DANGER + 0.4), wt_="Black")
    cap(c, "WHY BUGS STAY DRY", t, S[5], S[6] - 0.02, 300, 70, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_wrap), (S[2] - 0.04, sc_tension), (S[3] - 0.04, sc_weight),
          (S[4] - 0.04, sc_law), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_TRAP, "no"), (S[1] - 0.04, "cut"), (T_WRAPS, "drop"), (S[2] - 0.04, "cut"),
         (T_SURF, "ding"), (S[3] - 0.04, "cut"), (T_WEIGHS, "land"), (S[4] - 0.04, "cut"), (T_LAW, "ding2"),
         (S[5] - 0.04, "cut")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Dm"), (S[2], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_TOUCH - 0.3, T_WRAPS + 0.2), hush=(T_LAW - 0.1, T_LAW + 0.4),
    sheet=[0.06, T_TRAP + 0.4, T_WRAPS + 0.6, T_SURF + 0.6, T_GRIP + 0.5, T_WEIGHS + 0.6, T_DROPS + 0.8,
           T_LAW + 0.5, T_DANGER + 0.5])
