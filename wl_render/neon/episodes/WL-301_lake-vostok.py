# -*- coding: utf-8 -*-
"""WL-301 "There's a Hidden Lake Sealed Under Antarctica" — Mar 9 2027, A slot. Neon kit episode.

Spine: hook (under ~4 km of Antarctic ice there is a lake of liquid water) -> name/size (Lake Vostok, about
the size of Lake Ontario) -> sealed (cut off from the sky for ~15 million years) -> why liquid (the ice works
as a blanket; Earth's geothermal heat warms it from below; the pressure lowers the melting point) -> reach
(2012: Russian drillers broke through to its surface) -> value (a lake untouched for ages, under the coldest
place ever measured, −89 °C). Follow + UP NEXT.
Named: subglacial lake; geothermal heat.
Sources: Siegert et al., Nature (1996); ~250 × 50 km, ~12,500 km² (Lake Ontario ~19,000 km² -> 'about as big');
ice ~3.7-4 km thick; isolated ~15 Myr (estimates); Vostok borehole reached the lake Feb 2012;
Vostok Station −89.2 °C (1983), WMO record.
"""
SPEC = {
    "id": "WL-301", "slug": "lake-vostok",
    "title": "There's a Hidden Lake Sealed Under Antarctica",
    "lines": [
        "Under almost four kilometres of Antarctic ice, there's a lake of liquid water.",
        "It's called Lake Vostok, and it's about as big as Lake Ontario.",
        "It has been sealed away from the sky for around fifteen million years.",
        "It stays liquid because the ice above works like a blanket, while Earth's heat warms it from below.",
        "In twenty twelve, Russian drillers finally broke through to its surface.",
        "A hidden lake, untouched for ages, under the coldest place ever measured.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": [
        "Lake Vostok: subglacial lake ~250 km x 50 km (~12,500 km2) under ~3.7-4 km of ice (Siegert et al., Nature 1996)",
        "Comparable in area to Lake Ontario; isolated for an estimated ~15 million years",
        "Kept liquid by insulating ice, geothermal heat and pressure-lowered melting point",
        "Russian Vostok borehole reached the lake surface in February 2012; Vostok Station recorded -89.2 °C (1983)",
    ],
    "next_tease": "WHAT IF YOU WALKED ON A VOLCANO MOON?",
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


T_ICE = CW("ice", S[0], S[0] + 2.4)
T_LAKE = CW("lake", S[0], S[0] + 3.4)
T_VOST = CW("vostok", S[1], S[1] + 1.4)
T_ONT = CW("ontario", S[1], S[1] + 3.2)
T_SEAL = CW("sealed", S[2], S[2] + 0.8)
T_MYR = CW("million", S[2], S[2] + 3.4)
T_BLANK = CW("blanket", S[3], S[3] + 2.8)
T_HEAT = CW("heat", S[3], S[3] + 4.0)
T_DRILL = CW("drillers", S[4], S[4] + 1.8)
T_BROKE = CW("broke", S[4], S[4] + 2.8)
T_COLD = CW("coldest", S[5], S[5] + 2.8)

ICEC = (170, 215, 255)
ICE_D = (90, 140, 210)
LAKEC = (40, 120, 255)
ROCK = (110, 80, 70)
TOP = 620       # ice surface
BED = 1460      # bedrock surface


def section(c, t, a=1.0, lake=1.0, glowlake=0.0):
    # ice sheet with annual layers
    sh = skia.GradientShader.MakeLinear([(0, TOP), (0, BED)], [col(ICEC, 0.55 * a), col(ICE_D, 0.6 * a)])
    c.drawRect(skia.Rect.MakeLTRB(0, TOP, W, BED), skia.Paint(Shader=sh))
    for i in range(1, 9):
        y = TOP + i * (BED - TOP) / 9
        p = skia.Path(); p.moveTo(0, y)
        p.cubicTo(W * 0.3, y - 14, W * 0.6, y + 14, W, y - 6)
        stroke(c, p, WHITE, 2, a * 0.25, 0.0)
    stroke(c, line((0, TOP), (W, TOP)), WHITE, 5, a, 0.8)
    # bedrock
    p = skia.Path(); p.moveTo(0, BED - 40)
    p.cubicTo(200, BED - 90, 300, BED + 10, 540, BED + 30)
    p.cubicTo(780, BED + 10, 880, BED - 80, W, BED - 30)
    p.lineTo(W, H); p.lineTo(0, H); p.close()
    fill(c, p, ROCK, 0.85 * a)
    stroke(c, p, (170, 120, 100), 4, a, 0.4)
    # the lake lens
    if lake > 0:
        lp = skia.Path(); lp.moveTo(160, BED - 20)
        lp.cubicTo(360, BED - 110 * lake, 720, BED - 110 * lake, 920, BED - 20)
        lp.cubicTo(700, BED + 40, 380, BED + 40, 160, BED - 20); lp.close()
        fill(c, lp, LAKEC, 0.85 * a * lake)
        stroke(c, lp, (120, 200, 255), 5, a * lake, 0.9 + glowlake)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    section(c, t, seg(t, 0.05, 0.35), lake=seg(t, T_LAKE - 0.2, T_LAKE + 0.4), glowlake=1.0)
    if t >= T_ICE:
        dim_x = 120
        k = seg(t, T_ICE, T_ICE + 0.6)
        stroke(c, line((dim_x, TOP), (dim_x, lerp(TOP, BED - 80, eout(k)))), WHITE, 5, 1.0, 0.6)
        text(c, "\u2248 4 km OF ICE", 330, 760, 46, WHITE, k, wt_="Black")
    if t >= T_LAKE:
        text(c, "LIQUID WATER", W / 2, BED - 160, 50, (150, 220, 255), seg(t, T_LAKE, T_LAKE + 0.4), wt_="Black")
    cap(c, "A LAKE UNDER THE ICE", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    # top-down: the lake outline over a dim ice field, with Lake Ontario's size as a dashed comparison
    a = seg(t, S[1], S[1] + 0.3)
    rr = skia.Path(); rr.addRoundRect(skia.Rect.MakeLTRB(60, 560, W - 60, 1560), 40, 40)
    fill(c, rr, ICEC, 0.12 * a); stroke(c, rr, ICEC, 3, 0.5 * a, 0.3)
    lp = skia.Path(); lp.moveTo(W / 2, 640)
    lp.cubicTo(W / 2 + 140, 760, W / 2 + 120, 1200, W / 2 + 40, 1480)
    lp.cubicTo(W / 2 - 60, 1400, W / 2 - 160, 1000, W / 2 - 100, 760); lp.close()
    fill(c, lp, LAKEC, 0.7 * a); stroke(c, lp, (120, 200, 255), 5, a, 1.0)
    if t >= T_VOST:
        text(c, "LAKE VOSTOK", W / 2, 470, 76, (150, 220, 255), seg(t, T_VOST, T_VOST + 0.4), wt_="Black")
        text(c, "~250 km LONG", W / 2 + 260, 1060, 40, WHITE, seg(t, T_VOST + 0.2, T_VOST + 0.6), wt_="Black")
    if t >= T_ONT:
        text(c, "\u2248 THE SIZE OF LAKE ONTARIO", W / 2, 1650, 46, GOLD, seg(t, T_ONT, T_ONT + 0.4), wt_="Black")
    cap(c, "MEET LAKE VOSTOK", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def sc_sealed(c, t):
    stage(c, t, ground=False)
    section(c, t, 1.0, 1.0)
    a = seg(t, T_SEAL, T_SEAL + 0.4)
    # lock icon over the ice
    lx, ly = W / 2, 980
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(lx - 60, ly - 130, lx + 60, ly - 10), 180, 180)
    stroke(c, q, GOLD, 12, a, 1.0)
    rr = skia.Path(); rr.addRoundRect(skia.Rect.MakeLTRB(lx - 90, ly - 70, lx + 90, ly + 70), 18, 18)
    fill(c, rr, GOLD, 0.35 * a); stroke(c, rr, GOLD, 8, a, 1.0)
    if t >= T_MYR:
        text(c, "~15 MILLION YEARS", W / 2, 470, 68, GOLD, seg(t, T_MYR, T_MYR + 0.4), wt_="Black")
        text(c, "CUT OFF FROM THE SKY", W / 2, 550, 40, WHITE, seg(t, T_MYR + 0.1, T_MYR + 0.5), wt_="ExtraBold")
    cap(c, "SEALED AWAY", t, S[2], S[3] - 0.08, 300, 72, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    section(c, t, 1.0, 1.0, glowlake=0.5)
    if t >= T_BLANK:
        a2 = seg(t, T_BLANK, T_BLANK + 0.4)
        text(c, "ICE = A BLANKET", W / 2, 820, 56, WHITE, a2, wt_="Black")
        text(c, "(KEEPS THE HEAT IN)", W / 2, 890, 36, WHITE, a2, wt_="ExtraBold")
    if t >= T_HEAT:
        a3 = seg(t, T_HEAT, T_HEAT + 0.4)
        for i in range(6):
            x = 220 + i * 130
            y0 = H - 230 - ((t * 140 + i * 50) % 200)
            stroke(c, line((x, y0), (x, y0 - 70)), RED, 7, a3, 0.9)
            fill(c, poly((x - 16, y0 - 60), (x + 16, y0 - 60), (x, y0 - 92)), RED, a3)
        text(c, "GEOTHERMAL HEAT", W / 2, 1810, 50, RED, a3, wt_="Black")
    cap(c, "WHY IT DOESN'T FREEZE", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_drill(c, t):
    stage(c, t, ground=False)
    section(c, t, 1.0, 1.0)
    # drill rig at the surface + drill string going down
    a = seg(t, S[4], S[4] + 0.3)
    rx = 230
    rig = poly((rx - 60, TOP), (rx, TOP - 200), (rx + 60, TOP), close=False)
    stroke(c, rig, WHITE, 6, a, 0.6)
    stroke(c, line((rx - 40, TOP - 70), (rx + 40, TOP - 70)), WHITE, 4, a, 0.4)
    k = eout(seg(t, T_DRILL, T_BROKE + 0.3))
    yb = lerp(TOP, BED - 105, k)
    stroke(c, line((rx, TOP - 200), (rx, yb)), GOLD, 6, a, 1.0)
    if t >= T_BROKE:
        ring(c, rx, BED - 100, t, T_BROKE + 0.2, 160, (150, 220, 255), 0.6)
        text(c, "2012: REACHED THE LAKE", 660, TOP - 120, 40, GOLD, seg(t, T_BROKE, T_BROKE + 0.4), wt_="Black")
    if t >= T_DRILL:
        text(c, "VOSTOK STATION", 660, TOP - 50, 34, WHITE, seg(t, T_DRILL, T_DRILL + 0.4), wt_="ExtraBold")
    cap(c, "DRILLING DOWN", t, S[4], S[5] - 0.08, 300, 72, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    section(c, t, 1.0, 1.0, glowlake=0.8)
    if t >= T_COLD:
        a2 = seg(t, T_COLD, T_COLD + 0.4)
        text(c, "\u221289 \u00b0C ABOVE", W / 2, TOP - 140, 70, ICEC, a2, wt_="Black")
        text(c, "COLDEST EVER MEASURED", W / 2, TOP - 60, 36, WHITE, a2, wt_="ExtraBold")
        text(c, "LIQUID BELOW", W / 2, BED - 170, 50, (150, 220, 255), a2, wt_="Black")
    cap(c, "UNTOUCHED FOR AGES", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_name), (S[2] - 0.04, sc_sealed), (S[3] - 0.04, sc_why),
          (S[4] - 0.04, sc_drill), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_LAKE, "ding"), (S[1] - 0.04, "cut"), (T_ONT, "land"), (S[2] - 0.04, "cut"),
         (T_MYR, "land"), (S[3] - 0.04, "cut"), (T_HEAT, "whoosh"), (S[4] - 0.04, "cut"), (T_BROKE, "ding"),
         (S[5] - 0.04, "cut"), (T_COLD, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "C"),
          (S[5], END + 1, "G")],
    riser=(T_HEAT - 0.3, T_HEAT + 0.4), hush=(T_COLD - 0.1, T_COLD + 0.5),
    sheet=[0.4, T_ICE + 0.7, T_LAKE + 0.6, T_VOST + 0.6, T_ONT + 0.6, T_MYR + 0.6, T_BLANK + 0.5,
           T_HEAT + 0.8, T_DRILL + 0.6, T_BROKE + 0.6, T_COLD + 0.6])
