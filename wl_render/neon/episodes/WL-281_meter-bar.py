# -*- coding: utf-8 -*-
"""WL-281 "Why Did the Meter Bar Get Replaced by Light?" — Feb 27 2027, A slot. Neon kit episode.

Spine: hook (the meter used to be one metal bar in a vault near Paris) -> fact (every ruler was copied from
it) -> flaw (metal grows and shrinks with heat; it only counted at the melting point of ice) -> swap (1983:
the bar was replaced by light) -> new def (a meter = how far light travels in 1/299,792,458 s, about 3.3
billionths of a second) -> value (anyone with a laser and an atomic clock can rebuild a meter anywhere).
Follow + UP NEXT. Distinct from WL-255 (kilogram -> Planck constant): this one is length -> speed of light.
Sources: BIPM SI history. 1889 International Prototype Metre (Pt-Ir X-section bar, Sevres, defined at 0 C);
1960 krypton-86 wavelength; 1983 CGPM: metre = path of light in vacuum in 1/299 792 458 s; c fixed exactly.
"""
SPEC = {
    "id": "WL-281", "slug": "meter-bar",
    "title": "Why Did the Meter Bar Get Replaced by Light?",
    "lines": [
        "The meter used to be one metal bar, locked in a vault near Paris.",
        "Every ruler on Earth was copied from that single bar.",
        "But metal grows and shrinks with heat, so it only counted at the temperature of melting ice.",
        "So in 1983, scientists swapped the bar for light.",
        "A meter is now how far light travels in about three billionths of a second.",
        "With a laser and an atomic clock, you can rebuild a meter anywhere in the universe.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "1889 International Prototype Metre: platinum-iridium bar kept at the BIPM, Sevres, near Paris",
        "The bar's length was defined at 0 C (melting ice); metal expands with temperature",
        "1983 CGPM: the metre is the length of the path travelled by light in vacuum during 1/299 792 458 s",
        "1/299 792 458 s = 3.34 x 10^-9 s; c = 299 792 458 m/s exactly",
    ],
    "next_tease": "WHAT IF YOU COULD SEE A SINGLE ATOM?",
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
T_VAULT = CW("vault", S[0], S[0] + 2.4)
T_RULER = CW("ruler", S[1], S[1] + 0.8)
T_COPIED = CW("copied", S[1], S[1] + 1.6)
T_HEAT = CW("heat", S[2], S[2] + 1.6)
T_ICE = CW("ice", S[2], S[2] + 4.2)
T_YEAR = CW("1983", S[3], S[3] + 0.4)
T_LIGHT3 = CW("light", S[3], S[3] + 2.0)
T_TRAVEL = CW("travels", S[4], S[4] + 1.4)
T_BILL = CW("billionths", S[4], S[4] + 2.6)
T_LASER = CW("laser", S[5], S[5] + 0.6)
T_CLOCK = CW("clock", S[5], S[5] + 1.6)
T_ANY = CW("anywhere", S[5], S[5] + 2.6)

SILV = (205, 212, 225)
SILVD = (120, 128, 150)
LASER = (255, 70, 90)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6, fa=1.0):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a * fa)
    stroke(c, p, color, sw, a, glow)


def metal_bar(c, cx, cy, L, a=1.0, stretch=0.0, color=SILV):
    """the prototype metre seen from the side: long bar, engraved marks near each end"""
    if a <= 0: return
    L = L * (1 + stretch)
    h = 54
    rect = skia.Rect.MakeLTRB(cx - L / 2, cy - h / 2, cx + L / 2, cy + h / 2)
    sh = skia.GradientShader.MakeLinear([(0, cy - h / 2), (0, cy + h / 2)],
                                        [col((235, 240, 250), a), col(color, a), col(SILVD, a)])
    p = skia.Path(); p.addRoundRect(rect, 8, 8)
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    stroke(c, p, (230, 236, 250), 3, a, 0.4)
    # the X-section groove along the bar
    stroke(c, line((cx - L / 2 + 14, cy), (cx + L / 2 - 14, cy)), SILVD, 3, a, 0.0)
    for s in (-1, 1):
        x = cx + s * (L / 2 - 34)
        stroke(c, line((x, cy - 18), (x, cy + 18)), (40, 46, 70), 4, a, 0.0)


def vault(c, cx, cy, a=1.0):
    """a glass case on a pedestal"""
    rrect(c, cx, cy, 860, 260, 26, CYAN, a, True, 4, 0.6, fa=0.05)
    stroke(c, line((cx - 380, cy - 118), (cx - 300, cy - 118)), WHITE, 3, a * 0.5, 0.2)
    rrect(c, cx, cy + 160, 520, 46, 10, DIM, a, True, 3, 0.2, fa=0.4)
    rrect(c, cx, cy + 230, 320, 110, 10, DIM, a, True, 3, 0.2, fa=0.25)


def ruler(c, x, y, w, a=1.0, color=GOLD):
    rrect(c, x, y, w, 46, 6, color, a, True, 3, 0.4, fa=0.18)
    n = 10
    for i in range(n + 1):
        xx = x - w / 2 + 12 + i * (w - 24) / n
        hh = 20 if i % 5 == 0 else 11
        stroke(c, line((xx, y - 23), (xx, y - 23 + hh)), color, 3, a, 0.0)


def thermometer(c, x, y, level, a=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - 230, x + 22, y + 40), 22, 22)
    stroke(c, p, WHITE, 4, a, 0.4)
    c.drawCircle(x, y + 60, 40, skia.Paint(AntiAlias=True, Color=col(RED, a)))
    stroke(c, circle(x, y + 60, 40), WHITE, 4, a, 0.3)
    top = y + 20 - level * 230
    rrect(c, x, (top + y + 40) / 2, 20, (y + 40 - top), 10, RED, a, True, 2, 0.3)


def laser_box(c, x, y, a=1.0):
    rrect(c, x, y, 170, 96, 14, WHITE, a, True, 4, 0.4, fa=0.10)
    c.drawCircle(x + 85, y, 12, skia.Paint(AntiAlias=True, Color=col(LASER, a)))


def atomic_clock(c, x, y, t, a=1.0):
    stroke(c, circle(x, y, 78), CYAN, 5, a, 0.7)
    for i in range(12):
        ang = i * math.pi / 6
        stroke(c, line((x + 62 * math.cos(ang), y + 62 * math.sin(ang)),
                       (x + 72 * math.cos(ang), y + 72 * math.sin(ang))), CYAN, 3, a, 0.0)
    ang = t * 7.0
    stroke(c, line((x, y), (x + 54 * math.sin(ang), y - 54 * math.cos(ang))), WHITE, 4, a, 0.3)
    # electron orbit = 'atomic'
    c.save(); c.translate(x, y); c.rotate(30)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-110, -34, 110, 34)); stroke(c, p, GOLD, 3, a * 0.8, 0.5)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    a = 1.0
    vault(c, W / 2, 980, a)
    glow_blob(c, W / 2, 980, 300, (180, 200, 255), 0.10)
    metal_bar(c, W / 2, 980, 760, a)
    text(c, "1 METER", W / 2, 915, 40, GOLD, 1.0, wt_="Black")
    if t >= T_VAULT:
        text(c, "LOCKED IN A VAULT NEAR PARIS", W / 2, 1360, 40, CYAN, seg(t, T_VAULT, T_VAULT + 0.4), wt_="ExtraBold")
    cap(c, "THE METER WAS ONE METAL BAR", t, 0.0, S[1] - 0.08, 300, 60, WHITE)


def sc_copies(c, t):
    stage(c, t, ground=False)
    metal_bar(c, W / 2, 640, 760, 1.0)
    text(c, "THE ORIGINAL", W / 2, 560, 34, SILV, 1.0, wt_="ExtraBold")
    for i in range(6):
        g = seg(t, T_RULER + i * 0.16, T_RULER + 0.4 + i * 0.16)
        row, colm = divmod(i, 2)
        x = W / 2 + (-210 if colm == 0 else 210)
        y = 860 + row * 150
        # a dashed 'copy' line from the bar to each ruler
        stroke(c, line((W / 2, 680), (x, y - 30)), DIM, 2, 0.6 * g, 0.0, dash=[8, 10])
        ruler(c, x, y, 360, g)
    if t >= T_COPIED:
        text(c, "EVERY RULER = A COPY", W / 2, 1360, 44, GOLD, seg(t, T_COPIED, T_COPIED + 0.4), wt_="Black")
    cap(c, "ALL RULERS COPIED ONE BAR", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_heat(c, t):
    stage(c, t, ground=False)
    k = 0.5 + 0.5 * math.sin((t - S[2]) * 3.2)       # warms and cools
    lvl = 0.25 + 0.6 * k if t >= T_HEAT else 0.4
    thermometer(c, 170, 980, lvl, 1.0)
    st = 0.22 * (k - 0.5) if t >= T_HEAT else 0.0
    metal_bar(c, 600, 980, 680, 1.0, stretch=st)
    # fixed reference ticks so the stretch reads
    for x in (600 - 340, 600 + 340):
        stroke(c, line((x, 900), (x, 1060)), CYAN, 3, 0.9, 0.5, dash=[8, 8])
    if t >= T_HEAT:
        text(c, "WARM = LONGER  ·  COLD = SHORTER", W / 2, 1200, 36, RED, seg(t, T_HEAT, T_HEAT + 0.4), wt_="ExtraBold")
        text(c, "(STRETCH EXAGGERATED)", 600, 1080, 24, DIM, seg(t, T_HEAT, T_HEAT + 0.4), wt_="ExtraBold")
    if t >= T_ICE:
        text(c, "ONLY TRUE AT 0 °C", W / 2, 1300, 50, CYAN, seg(t, T_ICE, T_ICE + 0.4), wt_="Black")
        text(c, "(MELTING ICE)", W / 2, 1370, 32, WHITE, seg(t, T_ICE + 0.1, T_ICE + 0.5), wt_="ExtraBold")
    cap(c, "METAL GROWS WITH HEAT", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_swap(c, t):
    stage(c, t, ground=False)
    out = seg(t, T_LIGHT3 - 0.2, T_LIGHT3 + 0.5)
    metal_bar(c, W / 2, 980, 760, 1.0 - out)
    if t >= T_YEAR:
        text(c, "1983", W / 2, 700, 120, GOLD, seg(t, T_YEAR, T_YEAR + 0.3), 0.8 + 0.2 * back(seg(t, T_YEAR, T_YEAR + 0.3)))
    if t >= T_LIGHT3 - 0.2:
        g = eout(seg(t, T_LIGHT3 - 0.2, T_LIGHT3 + 0.5))
        x0, x1 = W / 2 - 380, W / 2 - 380 + 760 * g
        stroke(c, line((x0, 980), (x1, 980)), LASER, 12, 1.0, 1.6)
        c.drawCircle(x1, 980, 14, skia.Paint(AntiAlias=True, Color=col(WHITE, 1.0)))
        text(c, "LIGHT", W / 2, 1080, 54, LASER, seg(t, T_LIGHT3, T_LIGHT3 + 0.3), wt_="Black")
    cap(c, "THE BAR WAS SWAPPED FOR LIGHT", t, S[3], S[4] - 0.08, 300, 58, WHITE)


def sc_def(c, t):
    stage(c, t, ground=False)
    # pulse flies exactly one meter, looping
    x0, x1 = 160, 920
    if t >= T_TRAVEL:
        ph = ((t - T_TRAVEL) / 1.1) % 1.0
        xp = x0 + (x1 - x0) * ph
        stroke(c, line((max(x0, xp - 160), 900), (xp, 900)), LASER, 12, 1.0, 1.6)
        c.drawCircle(xp, 900, 12, skia.Paint(AntiAlias=True, Color=col(WHITE)))
    for x in (x0, x1):
        stroke(c, line((x, 840), (x, 960)), CYAN, 5, 1.0, 0.7)
    dim_arrow(c, x0, x1, 1010, "1 m", CYAN, 1.0, px=52)
    text(c, "1 m = DISTANCE LIGHT TRAVELS IN", W / 2, 1200, 38, WHITE, seg(t, T_TRAVEL, T_TRAVEL + 0.4), wt_="ExtraBold")
    text(c, "1 / 299 792 458 s", W / 2, 1290, 72, GOLD, seg(t, T_TRAVEL + 0.2, T_TRAVEL + 0.6), wt_="Black")
    if t >= T_BILL:
        text(c, "≈ 3.3 × 10⁻⁹ s", W / 2, 1400, 54, CYAN, seg(t, T_BILL, T_BILL + 0.4), wt_="Black")
        text(c, "SPEED OF LIGHT, FIXED EXACTLY", W / 2, 1480, 30, DIM, seg(t, T_BILL + 0.2, T_BILL + 0.6), wt_="ExtraBold")
    cap(c, "A METER IS NOW LIGHT", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    ga = seg(t, T_LASER, T_LASER + 0.4)
    laser_box(c, 300, 900, ga)
    gc = seg(t, T_CLOCK, T_CLOCK + 0.4)
    atomic_clock(c, 780, 900, t, gc)
    text(c, "LASER", 300, 1020, 34, LASER, ga, wt_="Black")
    text(c, "ATOMIC CLOCK", 780, 1040, 34, CYAN, gc, wt_="Black")
    if t >= T_ANY:
        g = seg(t, T_ANY, T_ANY + 0.5)
        # Earth, Moon, Mars -- same meter everywhere
        for i, (nm, cc, r) in enumerate((("EARTH", (80, 140, 230), 60), ("MOON", (200, 200, 210), 36), ("MARS", (220, 110, 70), 44))):
            x = 240 + i * 300
            gi = seg(t, T_ANY + i * 0.15, T_ANY + 0.4 + i * 0.15)
            c.drawCircle(x, 1260, r, skia.Paint(AntiAlias=True, Color=col(cc, gi)))
            text(c, nm, x, 1360, 28, WHITE, gi, wt_="ExtraBold")
        text(c, "SAME METER, ANYWHERE", W / 2, 1460, 44, GOLD, g, wt_="Black")
    cap(c, "NO VAULT NEEDED", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_copies), (S[2] - 0.04, sc_heat), (S[3] - 0.04, sc_swap),
          (S[4] - 0.04, sc_def), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_VAULT, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_ICE, "ding2"),
         (S[3] - 0.04, "cut"), (T_LIGHT3, "drop"), (S[4] - 0.04, "cut"), (T_BILL, "ding"),
         (S[5] - 0.04, "cut"), (T_ANY, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_YEAR - 0.6, T_LIGHT3 + 0.2), hush=(T_BILL - 0.1, T_BILL + 0.4),
    sheet=[0.06, T_VAULT + 0.4, T_COPIED + 0.4, T_HEAT + 0.6, T_ICE + 0.5, T_YEAR + 0.4, T_LIGHT3 + 0.6,
           T_BILL + 0.5, T_ANY + 0.7])
