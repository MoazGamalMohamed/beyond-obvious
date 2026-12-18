# -*- coding: utf-8 -*-
"""WL-293 "Why Can a Tardigrade Survive Outer Space?" — Mar 5 2027, A slot. Neon kit episode.

Spine: hook (an animal the size of a grain of salt survived open space) -> who (the tardigrade / water bear,
~0.5 mm) -> test (2007: tardigrades rode 10 days on the OUTSIDE of a satellite, FOTON-M3) -> how (it dries out
and curls into a 'tun': cryptobiosis, ~3% water, metabolism almost zero) -> proof (back on Earth, add water:
many revived and laid eggs that hatched) -> value (it doesn't fight space, it switches itself off). Follow + UP NEXT.
Named: cryptobiosis (anhydrobiosis), the 'tun' state.
Source: Jönsson et al., Current Biology 18, R729 (2008) — TARDIS experiment on ESA/FOTON-M3, Sept 2007.
"""
SPEC = {
    "id": "WL-293", "slug": "tardigrade-space",
    "title": "Why Can a Tardigrade Survive Outer Space?",
    "lines": [
        "An animal the size of a grain of salt has survived the open vacuum of space.",
        "It's the tardigrade, the water bear, about half a millimetre long.",
        "In 2007, scientists strapped them to the outside of a satellite, for ten days.",
        "Before trouble hits, it dries out and curls into a tiny ball, and its body almost stops.",
        "Back on Earth, they added water, and many woke up and laid eggs.",
        "It doesn't fight space. It just switches itself off, and waits.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Tardigrades ('water bears'): ~0.1-1.5 mm, typically ~0.5 mm",
        "TARDIS experiment, ESA FOTON-M3 (Sept 2007): tardigrades exposed to open space vacuum for 10 days",
        "Jönsson et al., Current Biology 18, R729 (2008): survived vacuum; revived animals laid eggs that hatched",
        "Cryptobiosis (anhydrobiosis): body dries to a 'tun', water ~3%, metabolism nearly undetectable",
    ],
    "next_tease": "WHAT IF YOU STOOD ON THE SUN?",
}

import os, sys, math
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
T_SALT = CW("salt", S[0], S[0] + 1.2)
T_SPACE = CW("vacuum", S[0], S[0] + 3.0)
T_WATERB = CW("water", S[1], S[1] + 1.4)
T_HALF = CW("half", S[1], S[1] + 2.4)
T_SAT = CW("satellite", S[2], S[2] + 2.4)
T_TEN = CW("ten", S[2] + 1.0, S[2] + 3.2)
T_DRY = CW("dries", S[3], S[3] + 1.1)
T_BALL = CW("ball", S[3], S[3] + 2.4)
T_STOP = CW("stops", S[3], S[3] + 3.4)
T_ADD = CW("added", S[4], S[4] + 1.0)
T_WOKE = CW("woke", S[4], S[4] + 2.0)
T_EGGS = CW("eggs", S[4], S[4] + 2.8)
T_SWITCH = CW("switches", S[5], S[5] + 1.5)
T_WAIT = CW("waits", S[5], S[5] + 2.6)

TAN = (238, 196, 150)
TAN_D = (170, 128, 92)
EARTHC = (70, 120, 200)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6, fa=0.3):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a * fa)
    if sw > 0:
        stroke(c, p, color, sw, a, glow)


def tardigrade(c, x, y, s, t, a=1.0, wiggle=1.0):
    """side view, facing right: plump segmented body, round snout, 4 stubby clawed legs"""
    if a <= 0.003 or s < 0.08: return
    sway = math.sin(t * 5.0) * 4 * s * wiggle
    # legs first (behind the body)
    for i, lx in enumerate((-105, -38, 30, 96)):
        ph = math.sin(t * 6.0 + i * 1.3) * 8 * s * wiggle
        lx = x + lx * s + ph
        ly = y + 40 * s
        rrect(c, lx, ly + 28 * s, 34 * s, 62 * s, 15 * s, TAN, a, True, 4 * s, 0.5, 0.55)
        for k in (-1, 0, 1):
            stroke(c, line((lx + k * 8 * s, ly + 58 * s), (lx + k * 11 * s + 6 * s, ly + 74 * s)),
                   WHITE, 3 * s, a * 0.9, 0.3)
    # body
    p = skia.Path()
    p.moveTo(x - 170 * s, y + 20 * s)
    p.cubicTo(x - 185 * s, y - 50 * s, x - 120 * s, y - 92 * s + sway, x - 20 * s, y - 88 * s + sway)
    p.cubicTo(x + 70 * s, y - 92 * s + sway, x + 140 * s, y - 70 * s, x + 168 * s, y - 20 * s)
    p.cubicTo(x + 190 * s, y + 10 * s, x + 170 * s, y + 55 * s, x + 120 * s, y + 58 * s)
    p.lineTo(x - 130 * s, y + 58 * s)
    p.cubicTo(x - 160 * s, y + 58 * s, x - 170 * s, y + 45 * s, x - 170 * s, y + 20 * s)
    p.close()
    fill(c, p, TAN, 0.35 * a)
    stroke(c, p, TAN, 5 * s, a, 0.8)
    # segment creases
    for sx in (-95, -28, 40, 105):
        q = skia.Path(); q.moveTo(x + sx * s, y - 84 * s + sway * 0.8)
        q.quadTo(x + (sx - 14) * s, y - 15 * s, x + sx * s, y + 54 * s)
        stroke(c, q, TAN_D, 3 * s, a * 0.8, 0.2)
    # snout + eye
    c.drawCircle(x + 178 * s, y + 4 * s, 13 * s, skia.Paint(AntiAlias=True, Color=col(TAN, a)))
    c.drawCircle(x + 140 * s, y - 34 * s, 7 * s, skia.Paint(AntiAlias=True, Color=col((40, 30, 30), a)))


def tun(c, x, y, s, a=1.0, shrink=1.0):
    """the dried 'tun': a wrinkled barrel, legs tucked in"""
    if a <= 0.003 or s * shrink < 0.08: return
    w, h = 190 * s * shrink, 120 * s * shrink
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2))
    fill(c, p, TAN_D, 0.45 * a)
    stroke(c, p, TAN, 5 * s, a, 0.7)
    for k in (-0.3, 0.0, 0.3):
        q = skia.Path(); q.moveTo(x + k * w, y - h * 0.46)
        q.quadTo(x + k * w - 12 * s, y, x + k * w, y + h * 0.46)
        stroke(c, q, TAN, 3 * s, a * 0.7, 0.2)


def salt_grain(c, x, y, r, a=1.0):
    pts = [(x - r, y - r * 0.3), (x - r * 0.2, y - r), (x + r, y - r * 0.6), (x + r * 0.9, y + r * 0.6),
           (x, y + r), (x - r * 0.85, y + r * 0.5)]
    p = poly(*pts)
    fill(c, p, WHITE, 0.55 * a)
    stroke(c, p, WHITE, 4, a, 0.6)
    stroke(c, line((x - r * 0.2, y - r), (x, y + r)), (200, 210, 230), 2, a * 0.6, 0.0)


def satellite(c, x, y, s, a=1.0):
    rrect(c, x, y, 150 * s, 110 * s, 14 * s, WHITE, a, True, 4, 0.6, 0.2)
    for sgn in (-1, 1):
        px = x + sgn * 200 * s
        rrect(c, px, y, 190 * s, 80 * s, 6 * s, CYAN, a, True, 4, 0.7, 0.25)
        for k in range(1, 4):
            xx = px - 95 * s + k * 47.5 * s
            stroke(c, line((xx, y - 40 * s), (xx, y + 40 * s)), CYAN, 2, a * 0.7, 0.0)
        stroke(c, line((x + sgn * 75 * s, y), (x + sgn * 105 * s, y)), WHITE, 4, a, 0.3)
    # the exposed tray on top with tiny animals
    rrect(c, x, y - 78 * s, 120 * s, 28 * s, 6 * s, GOLD, a, True, 3, 0.8, 0.3)
    for k in range(5):
        c.drawCircle(x - 44 * s + k * 22 * s, y - 78 * s, 5 * s, skia.Paint(AntiAlias=True, Color=col(TAN, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    a0 = seg(t, 0.1, 0.5)
    salt_grain(c, 330, 1010, 90, a0)
    text(c, "GRAIN OF SALT", 330, 1160, 34, DIM, a0, wt_="ExtraBold")
    k = eout(seg(t, 0.2, 0.8))
    tardigrade(c, 720, 990, 0.95 * k + 0.01, t, a0)
    text(c, "THIS ANIMAL", 720, 1160, 34, TAN, a0, wt_="ExtraBold")
    if t >= T_SPACE - 0.2:
        a2 = seg(t, T_SPACE - 0.2, T_SPACE + 0.3)
        text(c, "SURVIVED OPEN SPACE", W / 2, 720, 58, GOLD, a2, wt_="Black")
    cap(c, "IT SURVIVED SPACE", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_who(c, t):
    stage(c, t, ground=False)
    k = back(seg(t, S[1], S[1] + 0.4))
    tardigrade(c, W / 2, 1000, 1.7 * k, t, 1.0)
    if t >= T_WATERB - 0.1:
        text(c, "TARDIGRADE", W / 2, 640, 70, TAN, seg(t, T_WATERB - 0.1, T_WATERB + 0.3), wt_="Black")
        text(c, "THE \u201cWATER BEAR\u201d", W / 2, 720, 40, WHITE, seg(t, T_WATERB, T_WATERB + 0.4), wt_="ExtraBold")
    if t >= T_HALF:
        dim_arrow(c, W / 2 - 320, W / 2 + 320, 1300, "\u2248 0.5 mm", GOLD, seg(t, T_HALF, T_HALF + 0.5), px=56)
    cap(c, "MEET THE WATER BEAR", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_test(c, t):
    stage(c, t, ground=False)
    # Earth limb at the bottom
    ea = seg(t, S[2], S[2] + 0.4)
    c.drawCircle(W / 2, 2500, 1150, skia.Paint(AntiAlias=True, Color=col(EARTHC, 0.85 * ea)))
    stroke(c, circle(W / 2, 2500, 1150), (130, 190, 255), 6, ea, 1.0)
    k = eout(seg(t, S[2], S[2] + 0.8))
    sx = lerp(-200, W / 2, k) + math.sin(t * 0.7) * 10
    satellite(c, sx, 900, 1.25, ea)
    if t >= T_SAT:
        text(c, "FOTON-M3 SATELLITE \u00b7 2007", W / 2, 620, 44, WHITE, seg(t, T_SAT, T_SAT + 0.4), wt_="Black")
        text(c, "TARDIGRADES ON THE OUTSIDE", W / 2, 1110, 36, GOLD, seg(t, T_SAT + 0.2, T_SAT + 0.6), wt_="ExtraBold")
    if t >= T_TEN:
        text(c, "10 DAYS IN RAW VACUUM", W / 2, 1180, 46, CYAN, seg(t, T_TEN, T_TEN + 0.4), wt_="Black")
    cap(c, "STRAPPED TO A SATELLITE", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_tun(c, t):
    stage(c, t, ground=False)
    m = seg(t, T_DRY, T_BALL + 0.4)               # morph: animal -> tun
    tardigrade(c, W / 2, 1000, 1.5 * (1 - 0.5 * m), t, 1 - smooth(seg(m, 0.45, 0.8)), wiggle=1 - m)
    tun(c, W / 2, 1010, 1.5, smooth(seg(m, 0.45, 0.9)), 0.8 + 0.2 * (1 - seg(m, 0.6, 1.0)))
    if t >= T_DRY:
        text(c, "WATER: ~85% \u2192 ~3%", W / 2, 700, 48, CYAN, seg(t, T_DRY, T_DRY + 0.4), wt_="Black")
    if t >= T_BALL:
        text(c, "THE \u201cTUN\u201d", W / 2, 1230, 56, TAN, seg(t, T_BALL, T_BALL + 0.4), wt_="Black")
    if t >= T_STOP:
        text(c, "CRYPTOBIOSIS: LIFE ON PAUSE", W / 2, 1310, 40, GOLD, seg(t, T_STOP, T_STOP + 0.4), wt_="ExtraBold")
    cap(c, "DRY UP. CURL UP.", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_revive(c, t):
    stage(c, t, ground=False)
    # a water drop falls on the tun, it swells back into the animal
    drop = seg(t, S[4] + 0.1, T_ADD + 0.5)
    m = seg(t, T_ADD + 0.4, T_WOKE + 0.4)
    if drop < 1:
        dy = lerp(560, 900, ein(drop))
        p = skia.Path(); p.moveTo(W / 2, dy - 50); p.cubicTo(W / 2 + 40, dy, W / 2 + 34, dy + 40, W / 2, dy + 40)
        p.cubicTo(W / 2 - 34, dy + 40, W / 2 - 40, dy, W / 2, dy - 50); p.close()
        fill(c, p, CYAN, 0.7); stroke(c, p, CYAN, 4, 1.0, 0.8)
    else:
        ring(c, W / 2, 1000, t, T_ADD + 0.5, 260, CYAN, 0.6)
    tun(c, W / 2, 1010, 1.5, 1 - smooth(seg(m, 0.2, 0.6)), 0.8 + 0.2 * m)
    tardigrade(c, W / 2 - 80 * seg(t, T_EGGS, T_EGGS + 0.6), 1000, 1.5 * (0.5 + 0.5 * m), t,
               smooth(seg(m, 0.3, 0.8)), wiggle=m)
    if t >= T_WOKE:
        text(c, "IT WAKES UP", W / 2, 680, 58, GOLD, seg(t, T_WOKE, T_WOKE + 0.4), wt_="Black")
    if t >= T_EGGS:
        ae = seg(t, T_EGGS, T_EGGS + 0.5)
        for k in range(4):
            c.drawCircle(W / 2 + 230 + (k % 2) * 46, 1060 - (k // 2) * 46, 18 * back(ae),
                         skia.Paint(AntiAlias=True, Color=col(WHITE, 0.85 * ae)))
        text(c, "AND LAYS EGGS THAT HATCH", W / 2, 1290, 40, WHITE, ae, wt_="ExtraBold")
    cap(c, "JUST ADD WATER", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    on = t >= T_WAIT
    tun(c, W / 2, 1060, 1.3, 1.0 if not on else 1 - seg(t, T_WAIT, T_WAIT + 0.5))
    if on:
        tardigrade(c, W / 2, 1050, 1.3, t, seg(t, T_WAIT, T_WAIT + 0.5))
    # a big power switch icon
    a = seg(t, T_SWITCH - 0.2, T_SWITCH + 0.3)
    cy = 700
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(W / 2 - 90, cy - 90, W / 2 + 90, cy + 90), -60, 300)
    colr = CYAN if on else DIM
    stroke(c, q, colr, 12, a, 1.0)
    stroke(c, line((W / 2, cy - 110), (W / 2, cy - 10)), colr, 12, a, 1.0)
    text(c, "OFF \u2026 THEN ON AGAIN", W / 2, 1330, 44, GOLD, seg(t, T_SWITCH, T_SWITCH + 0.4), wt_="Black")
    cap(c, "IT HITS PAUSE", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_who), (S[2] - 0.04, sc_test), (S[3] - 0.04, sc_tun),
          (S[4] - 0.04, sc_revive), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_SPACE, "ding"), (S[1] - 0.04, "cut"), (T_WATERB, "land"), (S[2] - 0.04, "cut"),
         (T_SAT, "whoosh"), (S[3] - 0.04, "cut"), (T_BALL, "land"), (S[4] - 0.04, "cut"), (T_WOKE, "ding"),
         (S[5] - 0.04, "cut"), (T_SWITCH, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "C"),
          (S[5], END + 1, "G")],
    riser=(T_SAT - 0.3, T_SAT + 0.4), hush=(T_SWITCH - 0.1, T_SWITCH + 0.5),
    sheet=[0.4, T_SPACE + 0.5, T_WATERB + 0.4, T_HALF + 0.6, T_SAT + 0.5, T_TEN + 0.5,
           T_BALL + 0.5, T_STOP + 0.5, T_ADD + 0.3, T_EGGS + 0.6, T_SWITCH + 0.4, T_WAIT + 0.6])
