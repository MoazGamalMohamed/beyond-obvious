# -*- coding: utf-8 -*-
"""Antarctica visuals drawn in cairo (used by topics/antarctica.py via viz=..., options in vopt={...}).

  section   - a real cross-section of Antarctica along one straight line (EPSG:3031 y = -400 km), from the Amundsen
              Sea past Thwaites Glacier, the Bentley Subglacial Trench, Lake Vostok and Denman Glacier to the
              Southern Ocean. Bed and ice surface sampled from NOAA ETOPO 2022 (BedMachine bed under the ice)
              every 10 km. Vertical scale exaggerated about 100 times (said on screen).
              vopt mode="ice" | "below" (rock below sea level highlighted) | "rebound" (ice removed, rock slowly
              rising by ~0.27 x the ice thickness it carried: the rough isostatic ratio ice/mantle density).
  thick     - the thickest ice (4,757 m, Bedmap3 2025) next to Mount Fuji (3,776 m) and the average (1.9 km).
  vostok    - Lake Vostok in cross-section: ~3.7 km of ice over a lake ~250 km long and up to ~900 m deep; the
              Russian borehole reached the water at 3,769 m in February 2012. Horizontal scale squeezed.
  lakes     - Antarctica's outline (ETOPO 2022 ice surface > 0 m) with four named lakes at their real positions and
              a counter to the 675 known subglacial lakes (Livingstone et al. 2022).
  depths    - how far below sea level: the Dead Sea shore (~430 m) vs the bed of Denman canyon (>3,500 m).
  timeline  - a log time axis: rainforest ~90 Myr ago (Klages et al., Nature 2020), ice sheet ~34 Myr, frozen
              river landscape >14 Myr (Jamieson et al., Nat Commun 2023), oldest ice ever found ~6 Myr (Allan Hills
              blue ice, Shackleton et al., PNAS 2025), today.
  sealevel  - a 20-storey building as the sea rises 58 m (all of Antarctica's ice, Bedmap3).
  loss      - Antarctica loses ~130 billion tonnes of ice a year (NASA GRACE / GRACE-FO, 2002-2025: 128-135):
              about 4,000 tonnes every second, ~1.6 Olympic pools (2,500 t of water each) a second.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, os, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

ICE = (0.86, 0.93, 1.00)
ICE2 = (0.62, 0.80, 0.96)
ROCK = (0.42, 0.36, 0.31)
ROCK2 = (0.30, 0.25, 0.22)
SEA = (0.10, 0.30, 0.52)
RED = (1.00, 0.40, 0.34)
GOLD = (1.00, 0.80, 0.30)
GREEN = (0.45, 0.85, 0.55)
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- real transect, NOAA ETOPO 2022 (metres, rounded to 10 m), x from XS[0] to XS[1] km in XS[2] samples
XS = (-2150, 2900, 506)
BED = [-4050, -3970, -3870, -3710, -3570, -3380, -3200, -3020, -2880, -2830, -2500, -1580, -570, -410, -420, -430, -430, -430, -460, -440, -470, -130, 10, 90, 10, -210, -230, -240, -240, -260, -200, -150, -290, -330, 30, 130, 20, -260, -750, -620, -100, 10, -370, -160, -530, -430, -60, -210, -580, -750, -780, -1060, -800, -950, -1050, -590, -550, -580, -450, -490, -710, -700, -650, -820, -630, -660, -1030, -1170, -1260, -1180, -1140, -1040, -1100, -840, -1390, -1380, -1420, -1370, -1320, -1440, -1540, -1540, -1310, -1320, -1450, -1540, -1540, -1450, -1550, -1270, -1360, -1380, -1410, -1320, -1110, -370, -310, -330, -410, -390, -370, -520, -840, -970, -1430, -1380, -1170, -1300, -1520, -1750, -1630, -1650, -1710, -1770, -1840, -1940, -2060, -2210, -2110, -1700, -1320, -1000, -650, -730, -410, -380, -170, -400, -160, -210, -330, -330, -260, -260, -200, -220, -420, -430, -650, -610, -770, -370, -690, -890, -920, -1060, -1230, -1470, -1490, -700, -600, -590, -720, -950, -890, -570, -970, -920, -720, -670, -640, -560, -490, -870, -1400, -1250, -820, -560, -700, -990, -770, -1010, -700, -770, -820, -920, -850, -580, -730, -940, -1050, -890, -800, -360, 40, 110, 230, 600, 560, 570, 520, 880, 1090, 910, 650, 990, 1210, 2640, 1870, 1330, 840, 1130, 1790, 810, 1210, 1030, 1130, 1240, 1490, 1540, 1610, 1610, 1600, 1610, 1640, 1670, 1620, 1460, 1320, 1180, 1130, 1320, 1480, 1570, 1530, 1410, 1190, 1030, 980, 920, 920, 950, 800, 660, 810, 770, 440, 270, 290, 330, 360, 340, 220, 200, 210, 200, 170, 130, 110, 70, 50, 30, -10, -50, -70, -120, -190, -290, -350, -430, -480, -530, -550, -590, -620, -650, -520, -420, -380, -350, -310, -260, -170, -70, -20, 30, 60, 70, 60, 50, 40, 30, 0, -30, -130, -20, 90, 160, 230, 300, 360, 400, 450, 520, 470, 340, 310, 310, 320, 320, 300, 230, 170, 170, 190, 80, 40, 80, 90, 90, 130, 180, 210, 220, 280, 240, 140, 40, -40, -70, -80, -80, -70, -100, -110, -110, -40, -20, 40, 90, 190, 210, 40, 150, 160, 260, 370, 390, 440, 350, 510, 690, 610, 880, 510, 180, -110, -410, -330, -320, -370, -100, 170, -170, -450, -250, -10, -280, -80, 40, 60, 170, 240, 90, -120, -100, -160, -20, 100, 160, 190, 210, 220, 220, 220, 220, 170, 200, 280, 310, 260, 260, 150, 170, 120, 120, 70, 20, -10, -30, -50, -60, -60, -40, 0, -30, -50, 10, 80, 200, 210, 200, 170, 120, 80, 60, 60, 110, 40, -40, -40, 0, -20, -20, -30, 10, 40, 40, 70, 90, 120, 90, 20, -40, -80, -120, -180, -220, -270, -330, -380, -440, -520, -600, -740, -860, -840, -780, -760, -770, -800, -860, -950, -1050, -1250, -1420, -1630, -1800, -1840, -1750, -1160, -780, -430, -380, -210, 150, 490, 190, -860, -2420, -2750, -480, 450, 780, 500, 290, 190, 70, -510, -720, -250, -290, 10, -120, -430, -790, -570, -460, -350, -470, -720, -770, -720, -510, -440, -440, -450, -460, -470, -460, -460, -450, -440, -430, -440, -480, -430, -690, -1490, -2010, -2160, -1970, -1820, -1780, -1690, -1690]
SURF = [-4050, -3970, -3870, -3710, -3570, -3380, -3200, -3020, -2880, -2830, -2500, -1580, -570, -410, -420, -430, -430, -430, -460, -440, -470, -120, 340, 380, 120, 30, 30, 30, 30, 40, 20, 150, 130, 130, 520, 640, 460, -170, -750, -620, 0, 50, -370, -160, -530, -430, -40, -210, -580, -750, -780, -1060, -800, -950, -1050, -590, -550, -470, 100, 190, 320, 430, 540, 600, 710, 800, 860, 880, 890, 910, 970, 1000, 1040, 1070, 1090, 1130, 1180, 1190, 1210, 1260, 1250, 1240, 1260, 1290, 1310, 1310, 1320, 1330, 1370, 1410, 1430, 1450, 1480, 1490, 1530, 1560, 1620, 1660, 1680, 1710, 1740, 1770, 1800, 1810, 1820, 1830, 1840, 1830, 1820, 1810, 1790, 1780, 1780, 1770, 1750, 1730, 1720, 1700, 1710, 1720, 1700, 1690, 1680, 1680, 1670, 1650, 1620, 1610, 1560, 1550, 1530, 1490, 1450, 1410, 1370, 1300, 1260, 1210, 1140, 1100, 1050, 1050, 1010, 970, 910, 940, 940, 920, 910, 920, 920, 900, 880, 870, 840, 830, 800, 800, 820, 840, 830, 830, 850, 860, 860, 860, 840, 800, 740, 720, 780, 800, 790, 750, 680, 620, 590, 500, 350, 340, 330, 320, 350, 410, 440, 480, 530, 670, 760, 700, 740, 950, 1160, 920, 790, 1000, 1220, 2670, 1920, 1350, 1280, 1690, 1840, 1830, 1970, 2110, 2300, 2400, 2620, 2660, 2740, 2770, 2790, 2810, 2810, 2800, 2770, 2730, 2710, 2700, 2680, 2700, 2740, 2750, 2740, 2730, 2730, 2690, 2700, 2670, 2670, 2680, 2690, 2710, 2750, 2750, 2780, 2790, 2790, 2800, 2820, 2830, 2810, 2810, 2830, 2830, 2820, 2820, 2810, 2810, 2800, 2810, 2800, 2770, 2790, 2790, 2790, 2780, 2800, 2800, 2820, 2810, 2830, 2820, 2830, 2850, 2860, 2870, 2870, 2880, 2900, 2910, 2920, 2930, 2940, 2950, 2960, 2960, 2960, 2950, 2950, 2950, 2950, 2960, 2970, 2980, 2980, 2980, 3000, 3020, 3040, 3060, 3070, 3090, 3100, 3120, 3130, 3150, 3160, 3170, 3190, 3210, 3220, 3220, 3230, 3230, 3240, 3240, 3250, 3250, 3260, 3270, 3270, 3270, 3300, 3290, 3300, 3320, 3320, 3330, 3330, 3340, 3360, 3350, 3360, 3360, 3370, 3380, 3380, 3380, 3390, 3410, 3420, 3420, 3430, 3440, 3450, 3450, 3470, 3480, 3480, 3490, 3500, 3510, 3520, 3520, 3520, 3520, 3520, 3530, 3530, 3530, 3530, 3540, 3540, 3530, 3530, 3520, 3510, 3490, 3490, 3480, 3470, 3460, 3450, 3450, 3440, 3430, 3420, 3410, 3400, 3400, 3390, 3380, 3380, 3370, 3360, 3340, 3330, 3320, 3310, 3300, 3300, 3290, 3280, 3270, 3250, 3240, 3240, 3230, 3230, 3220, 3210, 3210, 3200, 3190, 3170, 3160, 3170, 3160, 3150, 3150, 3140, 3120, 3110, 3100, 3090, 3080, 3060, 3040, 3030, 3020, 3000, 2980, 2950, 2930, 2910, 2890, 2870, 2840, 2810, 2790, 2760, 2730, 2720, 2700, 2670, 2640, 2620, 2590, 2560, 2530, 2500, 2470, 2440, 2410, 2380, 2350, 2320, 2280, 2250, 2210, 2160, 2150, 2060, 2050, 2020, 1990, 1990, 1980, 1970, 1900, 1860, 1750, 1710, 1660, 1460, 1330, 1200, 1100, 1030, 950, 960, 1040, 1050, 900, 660, 380, 150, 90, 170, 80, 50, 10, 30, 20, 30, 30, 20, 30, 30, 40, -80, -510, -440, -440, -450, -460, -470, -460, -460, -450, -440, -430, -440, -480, -430, -690, -1490, -2010, -2160, -1970, -1820, -1780, -1690, -1690]


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _smooth(v, k=2):
    out = []
    for i in range(len(v)):
        a, b = max(0, i - k), min(len(v), i + k + 1)
        out.append(sum(v[a:b]) / (b - a))
    return out


# ------------------------------------------------------------------ section: the real cross-section
def _exag(L, R, VS):
    return VS / ((R - L) / ((XS[1] - XS[0]) * 1000.0))             # vertical px/m over horizontal px/m


def section(c, lt, dur, key="cold", labels=True, mode="ice"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    x0k, x1k, n = XS
    L, R, Y0, BOT = 110, W - 110, H * 0.50, H * 0.80                # Y0 = sea level
    VS = 300 / 4000.0                                               # px per metre (vertical)
    X = lambda i: lerp(L, R, i / (n - 1))
    Yz = lambda z: Y0 - z * VS
    bed = list(BED); surf = list(SURF)
    reveal = 1.0 if mode != "ice" else ease(prog(lt, 0.2, 1.6))   # first showing draws left to right
    m = max(2, int(n * reveal))
    drain = ease(prog(lt, 0.6, 2.6)) if mode == "rebound" else 0.0
    lift = ease(prog(lt, 2.8, dur - 0.8)) if mode == "rebound" else 0.0
    up = _smooth([0.27 * max(0.0, s - b) for s, b in zip(surf, bed)], 6)
    bnow = [b + u * lift for b, u in zip(bed, up)]
    # sea behind everything below 0
    c.new_path(); c.rectangle(L, Y0, R - L, BOT - Y0)
    g = cairo.LinearGradient(0, Y0, 0, BOT); g.add_color_stop_rgba(0, *SEA, 0.85 * a); g.add_color_stop_rgba(1, 0.03, 0.08, 0.16, 0.9 * a)
    c.set_source(g); c.fill()
    # ice (drains away in "rebound")
    k = 1 - drain
    if k > 0.01:
        c.new_path(); c.move_to(X(0), Yz(bnow[0]))
        for i in range(m):
            th = surf[i] - bed[i]
            c.line_to(X(i), Yz(bnow[i] + th * k if th > 15 else bnow[i]))
        for i in range(m - 1, -1, -1): c.line_to(X(i), Yz(bnow[i]))
        c.close_path()
        g = cairo.LinearGradient(0, Yz(3600), 0, Y0 + 200)
        g.add_color_stop_rgba(0, *ICE, 0.97 * a * k); g.add_color_stop_rgba(1, *ICE2, 0.92 * a * k)
        c.set_source(g); c.fill()
    if mode == "below":                                             # ice that sits below sea level, on a sunken floor
        hb = ease_out(prog(lt, 0.6, 1.6))
        c.save(); c.new_path(); c.rectangle(L, Y0, R - L, BOT - Y0); c.clip()
        c.new_path(); c.move_to(X(0), Y0)
        for i in range(n): c.line_to(X(i), Yz(min(bed[i], 0)) if surf[i] - bed[i] > 15 else Y0)
        c.line_to(X(n - 1), Y0); c.close_path()
        c.set_source_rgba(*RED, 0.62 * hb * a); c.fill(); c.restore()
    # rock
    c.new_path(); c.move_to(X(0), BOT)
    for i in range(m): c.line_to(X(i), Yz(bnow[i]))
    c.line_to(X(m - 1), BOT); c.close_path()
    g = cairo.LinearGradient(0, Yz(1500), 0, BOT); g.add_color_stop_rgba(0, *ROCK, a); g.add_color_stop_rgba(1, *ROCK2, a)
    c.set_source(g); c.fill()
    if mode == "rebound" and lift > 0.01:                           # where the rock floor was
        c.new_path(); c.set_dash([8, 8]); c.set_line_width(2.5); c.set_source_rgba(*GOLD, 0.8 * a)
        for i in range(n): (c.move_to if i == 0 else c.line_to)(X(i), Yz(bed[i]))
        c.stroke(); c.set_dash([])
    # sea level line
    c.new_path(); c.set_dash([14, 10]); c.set_line_width(3); c.set_source_rgba(*sc.INK, 0.75 * a)
    c.move_to(L, Y0); c.line_to(R, Y0); c.stroke(); c.set_dash([])
    if not labels:
        return
    b = ease_out(prog(lt, 0.8, 1.4))
    _t(c, "SEA LEVEL", R - 6, Y0 - 14, 28, (*sc.INK, 0.85 * a), align="r")
    _t(c, "WEST ANTARCTICA", X(95), H * 0.10, 44, (*acc, b)); _t(c, "EAST ANTARCTICA", X(255), H * 0.10, 44, (*acc, b))
    places = [("THWAITES GLACIER", 70), ("BENTLEY TRENCH", 117), ("LAKE VOSTOK", 345), ("DENMAN GLACIER", 460)]
    if mode == "ice":
        for j, (nm, i) in enumerate(places):
            q = ease_out(prog(lt, 1.8 + 0.35 * j, 2.4 + 0.35 * j))
            if q <= 0: continue
            ys = Yz(max(surf[i - 3:i + 4]))
            hgt = 60 if j % 2 == 0 else 110
            c.new_path(); c.set_source_rgba(*sc.INK, 0.8 * q * a); c.set_line_width(3)
            c.move_to(X(i), ys - 14); c.line_to(X(i), ys - hgt); c.stroke()
            _t(c, nm, X(i), ys - hgt - 16, 30, (*sc.INK, q * a))
    if mode == "below":
        q = ease_out(prog(lt, 1.2, 1.8))
        _t(c, "ICE RESTING ON ROCK", X(150), Y0 + 205, 34, (*RED, q * a))
        _t(c, "THAT IS BELOW SEA LEVEL", X(150), Y0 + 245, 34, (*RED, q * a))
    if mode == "rebound":
        q = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "WITHOUT THE ICE, THE ROCK SLOWLY RISES", W / 2, H * 0.19, 40, (*acc, q * a))
        _t(c, "OVER TENS OF THOUSANDS OF YEARS (ROUGH ESTIMATE)", W / 2, H * 0.19 + 46, 28, (*sc.SUB, q * a))
        if lift > 0.05:
            _t(c, "OLD FLOOR", X(118) + 12, Yz(bed[117]) + 34, 26, (*GOLD, min(1, lift * 3) * a), align="l")
    ex = int(round(_exag(L, R, VS), -2))
    _t(c, "REAL PROFILE, ~5,000 KM ACROSS  ·  HEIGHTS EXAGGERATED ~%dx" % ex, W / 2, BOT + 34, 24, (*sc.SUB, 0.8 * b))


# ------------------------------------------------------------------ thick: thickest ice vs Mount Fuji
def thick(c, lt, dur, key="cold", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    base, top = H * 0.76, H * 0.16
    px = (base - top) / 4900.0
    yv = lambda m: base - m * px
    c.new_path(); c.set_source_rgba(*ROCK, a); c.rectangle(0, base, W, H - base); c.fill()
    # Mount Fuji, to scale (left)
    f = ease_out(prog(lt, 0.3, 1.1))
    fx, fw = W * 0.32, 430
    hF = 3776 * f
    c.new_path(); c.move_to(fx - fw, base)
    c.curve_to(fx - fw * 0.55, base - 30, fx - 110, yv(hF * 0.90), fx - 46, yv(hF))
    c.line_to(fx + 46, yv(hF)); c.curve_to(fx + 110, yv(hF * 0.90), fx + fw * 0.55, base - 30, fx + fw, base); c.close_path()
    c.set_source_rgba(0.36, 0.40, 0.52, a); c.fill()
    c.new_path(); c.move_to(fx - 46, yv(hF)); c.line_to(fx + 46, yv(hF)); c.line_to(fx + 82, yv(hF * 0.86))
    c.line_to(fx + 30, yv(hF * 0.89)); c.line_to(fx, yv(hF * 0.84)); c.line_to(fx - 34, yv(hF * 0.89)); c.line_to(fx - 82, yv(hF * 0.86))
    c.close_path(); c.set_source_rgba(0.95, 0.97, 1.0, 0.95 * a); c.fill()              # snow cap
    # the ice column (right) rising to 4,757 m
    q = ease(prog(lt, 1.2, 3.2))
    hgt = 4757 * q
    x0, x1 = W * 0.58, W * 0.80
    g = cairo.LinearGradient(0, yv(hgt), 0, base); g.add_color_stop_rgba(0, *ICE, 0.97 * a); g.add_color_stop_rgba(1, *ICE2, 0.95 * a)
    c.new_path(); c.rectangle(x0, yv(hgt), x1 - x0, hgt * px); c.set_source(g); c.fill()
    for k in range(1, 16):                                         # faint layer lines
        y = base - (hgt * px) * k / 16
        c.new_path(); c.set_source_rgba(0.55, 0.70, 0.88, 0.35 * a); c.set_line_width(2); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    # Fuji's height carried across as a dotted reference
    r = ease_out(prog(lt, 3.2, 3.8))
    c.new_path(); c.set_dash([4, 10]); c.set_source_rgba(*sc.INK, 0.7 * r * a); c.set_line_width(3)
    c.move_to(fx + 60, yv(3776)); c.line_to(x1 + 30, yv(3776)); c.stroke(); c.set_dash([])
    # the average
    g2 = ease_out(prog(lt, 4.0, 4.6))
    c.new_path(); c.set_dash([14, 10]); c.set_source_rgba(*acc, g2 * a); c.set_line_width(4)
    c.move_to(W * 0.02, yv(1948)); c.line_to(x1 + 30, yv(1948)); c.stroke(); c.set_dash([])
    if labels:
        _t(c, "MOUNT FUJI  3,776 m", fx, yv(3776) - 34, 36, (*sc.INK, f * a))
        _t(c, "THICKEST ICE  4,757 m", (x0 + x1) / 2, yv(hgt) - 28, 40, (*sc.INK, ease_out(prog(lt, 2.6, 3.2)) * a))
        _t(c, "AVERAGE THICKNESS  ~1.9 km", W * 0.02, yv(1948) - 18, 32, (*acc, g2 * a), align="l")


# ------------------------------------------------------------------ vostok: the lake in cross-section
def vostok(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    top, base = H * 0.16, H * 0.78
    px = (base - top) / 4900.0
    yv = lambda d: top + d * px                                    # d = depth below the ice surface (m)
    L, R = 160, W - 160
    g = cairo.LinearGradient(0, top, 0, yv(3750)); g.add_color_stop_rgba(0, *ICE, 0.97 * a); g.add_color_stop_rgba(1, *ICE2, 0.95 * a)
    c.new_path(); c.rectangle(L, top, R - L, yv(3750) - top); c.set_source(g); c.fill()
    # lake lens (deepest toward one end, like the real lake) and rock
    lx0, lx1 = L + 220, R - 220
    c.new_path(); c.move_to(lx0, yv(3750))
    for i in range(61):
        u = i / 60.0
        c.line_to(lerp(lx0, lx1, u), yv(3750 + 900 * math.sin(math.pi * u) ** 0.8 * (0.55 + 0.45 * u)))
    c.close_path()
    q = ease_out(prog(lt, 0.6, 1.4))
    c.set_source_rgba(0.12, 0.42, 0.70, 0.95 * q * a); c.fill()
    c.new_path(); c.move_to(L, yv(3750)); c.line_to(lx0, yv(3750))
    for i in range(61):
        u = i / 60.0
        c.line_to(lerp(lx0, lx1, u), yv(3750 + 900 * math.sin(math.pi * u) ** 0.8 * (0.55 + 0.45 * u)))
    c.line_to(R, yv(3750)); c.line_to(R, base + 80); c.line_to(L, base + 80); c.close_path()
    c.set_source_rgba(*ROCK, a); c.fill()
    # borehole
    d = ease(prog(lt, 1.4, dur * 0.75)) * 3769
    bx = lerp(lx0, lx1, 0.35)
    c.new_path(); c.set_source_rgba(*RED, a); c.set_line_width(6); c.move_to(bx, top - 30); c.line_to(bx, yv(d)); c.stroke()
    c.new_path(); c.set_source_rgba(*RED, a); c.set_line_width(5)
    c.move_to(bx - 34, top - 2); c.line_to(bx, top - 96); c.line_to(bx + 34, top - 2)
    c.move_to(bx - 22, top - 34); c.line_to(bx + 22, top - 34); c.move_to(bx - 12, top - 64); c.line_to(bx + 12, top - 64); c.stroke()
    if labels:
        _t(c, "VOSTOK STATION", bx + 52, top - 40, 30, (*sc.INK, a), align="l")
    if labels:
        _t(c, "%s m" % format(int(d), ","), bx + 24, yv(d) + 10, 36, (*RED, a), align="l")
        q2 = ease_out(prog(lt, 0.8, 1.4))
        _t(c, "ABOUT 3.7 km OF ICE", lerp(L, R, 0.80), yv(1800), 40, (*(0.20, 0.30, 0.45), q2 * a))
        _t(c, "LAKE VOSTOK", lerp(lx0, lx1, 0.62), yv(4150), 40, (*sc.INK, q2 * a))
        _t(c, "~250 km LONG · UP TO ~900 m DEEP", lerp(lx0, lx1, 0.62), yv(4150) + 44, 28, (*sc.INK, 0.9 * q2 * a))
        q3 = ease_out(prog(lt, dur * 0.75, dur * 0.75 + 0.5))
        _t(c, "WATER REACHED · FEBRUARY 2012", bx + 24, yv(3769) - 34, 30, (*acc, q3 * a), align="l")
        _t(c, "HORIZONTAL SCALE SQUEEZED", W / 2, base + 60, 24, (*sc.SUB, 0.8 * a))


# ------------------------------------------------------------------ lakes: where they are
_MASK = None


def _mask():
    global _MASK
    if _MASK is None:
        _MASK = cairo.ImageSurface.create_from_png(os.path.join(HERE, "assets", "ant_mask.png"))
    return _MASK


def _fwd(lon, lat):                                                 # EPSG:3031 (same as terrain/polar_data.py)
    A = 6378137.0; F = 1 / 298.257223563; E = math.sqrt(F * (2 - F)); pc = math.radians(71)
    tc = math.tan(math.pi / 4 - pc / 2) / (((1 - E * math.sin(pc)) / (1 + E * math.sin(pc))) ** (E / 2))
    mc = math.cos(pc) / math.sqrt(1 - E * E * math.sin(pc) ** 2)
    phi = -math.radians(lat); lam = math.radians(lon)
    t = math.tan(math.pi / 4 - phi / 2) / (((1 - E * math.sin(phi)) / (1 + E * math.sin(phi))) ** (E / 2))
    rho = A * mc * t / tc
    return rho * math.sin(lam), rho * math.cos(lam)


LAKES = [("VOSTOK", 106.0, -77.5), ("WHILLANS", -153.6, -84.24), ("MERCER", -149.5, -84.64), ("ELLSWORTH", -90.5, -78.97)]


def lakes(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    S = 900.0; cx, cy = W * 0.38, H * 0.46                         # map size (px) for 6,600 km
    m = _mask()
    c.save(); c.translate(cx - S / 2, cy - S / 2); c.scale(S / m.get_width(), S / m.get_height())
    c.set_source_rgba(*ICE, 0.95 * a); c.mask_surface(m, 0, 0); c.restore()
    P = lambda lon, lat: (cx + _fwd(lon, lat)[0] / 6.6e6 * S, cy - _fwd(lon, lat)[1] / 6.6e6 * S)
    for j, (nm, lon, lat) in enumerate(LAKES):
        q = ease_out(prog(lt, 0.8 + 0.5 * j, 1.3 + 0.5 * j))
        if q <= 0: continue
        x, y = P(lon, lat)
        c.new_path(); c.arc(x, y, 12 + 6 * (1 - q), 0, 2 * math.pi); c.set_source_rgba(0.10, 0.45, 0.85, q * a); c.fill()
        if labels:
            dx, dy = {"VOSTOK": (26, 10), "MERCER": (26, 40), "WHILLANS": (-26, -14), "ELLSWORTH": (20, -30)}[nm]
            _t(c, nm, x + dx, y + dy, 30, (*(0.10, 0.20, 0.35), q * a), align="l" if dx > 0 else "r")
    if labels:
        v = int(675 * ease(prog(lt, 1.0, dur - 1.0)))
        _t(c, str(v), W * 0.80, H * 0.42, 150, (*acc, a), font=sc.DISP)
        _t(c, "KNOWN LAKES", W * 0.80, H * 0.42 + 64, 40, (*sc.INK, a))
        _t(c, "UNDER THE ICE", W * 0.80, H * 0.42 + 110, 40, (*sc.INK, a))


# ------------------------------------------------------------------ depths: below sea level
def depths(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    Y0, px = H * 0.20, (H * 0.74 - H * 0.20) / 3700.0
    c.new_path(); c.set_dash([14, 10]); c.set_line_width(3); c.set_source_rgba(*sc.INK, 0.8 * a)
    c.move_to(160, Y0); c.line_to(W - 160, Y0); c.stroke(); c.set_dash([])
    if labels: _t(c, "SEA LEVEL", W - 160, Y0 - 16, 30, (*sc.INK, a), align="r")
    for j, (nm, d, x, col) in enumerate([("DEAD SEA SHORE", 430, W * 0.33, (0.86, 0.72, 0.50)), ("DENMAN CANYON FLOOR", 3500, W * 0.66, acc)]):
        q = ease(prog(lt, 0.4 + 1.2 * j, 1.8 + 1.2 * j))
        if q <= 0: continue
        c.new_path(); _rrect(c, x - 120, Y0, 240, max(10, d * px * q), 12); c.set_source_rgba(*col, 0.9 * a); c.fill()
        if labels:
            _t(c, nm, x, Y0 + d * px * q + 50, 34, (*sc.INK, a))
            _t(c, "%s m BELOW" % format(int(d * q), ","), x, Y0 + d * px * q + 92, 34, (*col, a))


# ------------------------------------------------------------------ timeline: deep time on a log axis
EVENTS = [(90e6, "RAINFOREST NEAR THE SOUTH POLE", GREEN, -1, 190), (34e6, "THE ICE SHEET BEGINS", ICE, 1, 110),
          (14e6, "RIVER VALLEYS FROZEN IN PLACE", (0.55, 0.75, 1.0), -1, 90), (6e6, "OLDEST ICE EVER FOUND", ICE2, 1, 190)]


def timeline(c, lt, dur, key="k1000", labels=True, upto=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    L, R, y = 200, W - 260, H * 0.50
    lo, hi = math.log10(1e6), math.log10(2e8)
    X = lambda yrs: lerp(R, L, (math.log10(yrs) - lo) / (hi - lo))
    c.new_path(); c.set_source_rgba(*sc.SUB, 0.8 * a); c.set_line_width(4); c.move_to(L - 20, y); c.line_to(R + 10, y); c.stroke()
    for e in range(6, 9):                                           # one tick per factor of ten
        c.new_path(); c.set_line_width(3); c.move_to(X(10 ** e), y - 10); c.line_to(X(10 ** e), y + 10); c.stroke()
    if labels:
        _t(c, "TODAY", R + 30, y + 11, 32, (*sc.INK, a), align="l")
        _t(c, "← FURTHER BACK IN TIME  ·  EACH TICK = 10x OLDER", L - 20, H * 0.82, 26, (*sc.SUB, 0.9 * a), align="l")
    ev = EVENTS[:upto] if upto else EVENTS
    for j, (yrs, lab, col, side, hgt) in enumerate(ev):
        q = ease_out(prog(lt, 0.4 + 0.9 * j, 1.0 + 0.9 * j))
        if q <= 0: continue
        x = X(yrs)
        c.new_path(); c.arc(x, y, 14, 0, 2 * math.pi); c.set_source_rgba(*col, q * a); c.fill()
        c.new_path(); c.set_source_rgba(*col, 0.8 * q * a); c.set_line_width(3)
        c.move_to(x, y + 16 * side); c.line_to(x, y + hgt * side); c.stroke()
        if labels:
            ago = "%g MILLION YEARS AGO" % (yrs / 1e6)
            al, xx = "c", x
            if side < 0:
                _t(c, lab, xx, y - hgt - 18, 30, (*col, q * a), align=al)
                _t(c, ago, xx, y - hgt - 56, 24, (*sc.SUB, q * a), align=al)
            else:
                _t(c, lab, xx, y + hgt + 38, 30, (*col, q * a), align=al)
                _t(c, ago, xx, y + hgt + 74, 24, (*sc.SUB, q * a), align=al)


# ------------------------------------------------------------------ sealevel: 58 m against a skyline
def _tower(c, x, w, floors, base, px, a, lit=0.85):
    c.new_path(); c.set_source_rgba(0.20, 0.24, 0.32, a); c.rectangle(x, base - floors * 3 * px, w, floors * 3 * px); c.fill()
    cols = max(2, int(w // 56))
    for f in range(floors):
        for k in range(cols):
            c.new_path(); c.rectangle(x + 14 + (w - 28) * k / cols, base - (f + 1) * 3 * px + 8, (w - 28) / cols - 16, 3 * px - 16)
            c.set_source_rgba(1.0, 0.86, 0.55, lit * a * (0.55 + 0.45 * ((f * 7 + k * 3) % 5 > 0))); c.fill()


def sealevel(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    base, px = H * 0.80, (H * 0.80 - H * 0.16) / 66.0              # 66 m of height on screen
    c.new_path(); c.set_source_rgba(*ROCK2, a); c.rectangle(0, base, W, H - base); c.fill()
    for x, w, fl in [(W * 0.06, 220, 8), (W * 0.19, 180, 13), (W * 0.31, 240, 6), (W * 0.62, 200, 11), (W * 0.75, 260, 15), (W * 0.89, 170, 5)]:
        _tower(c, x, w, fl, base, px, a, lit=0.6)
    bx, bw = W * 0.45, 260
    _tower(c, bx, bw, 20, base, px, a)
    q = ease(prog(lt, 0.8, dur - 1.0))
    lvl = 58 * q
    g = cairo.LinearGradient(0, base - lvl * px, 0, base); g.add_color_stop_rgba(0, 0.16, 0.45, 0.72, 0.80 * a); g.add_color_stop_rgba(1, 0.05, 0.16, 0.32, 0.92 * a)
    c.new_path(); c.rectangle(0, base - lvl * px, W, lvl * px + (H - base)); c.set_source(g); c.fill()
    c.new_path(); c.set_source_rgba(0.75, 0.90, 1.0, 0.9 * a); c.set_line_width(4); c.move_to(0, base - lvl * px); c.line_to(W, base - lvl * px); c.stroke()
    if labels:
        _t(c, "+%d m" % round(lvl), W * 0.25, min(base - lvl * px - 30, H * 0.70), 96, (*acc, a), font=sc.DISP)
        _t(c, "A 20-STOREY BUILDING (60 m)", bx + bw / 2, base - 60 * px - 26, 32, (*sc.INK, a))


# ------------------------------------------------------------------ loss: ice lost every second
def _pool(c, x, y, w, h, fill, a):
    c.new_path(); _rrect(c, x, y, w, h, 10); c.set_source_rgba(0.85, 0.88, 0.92, 0.9 * a); c.set_line_width(5); c.stroke()
    for k in range(1, 8):                                           # lane ropes
        c.new_path(); c.set_source_rgba(0.85, 0.88, 0.92, 0.35 * a); c.set_line_width(2)
        c.move_to(x + 8, y + h * k / 8); c.line_to(x + w - 8, y + h * k / 8); c.stroke()
    if fill > 0:
        c.save(); c.new_path(); _rrect(c, x + 4, y + 4, w - 8, h - 8, 8); c.clip()
        c.new_path(); c.rectangle(x, y + h * (1 - fill), w, h * fill); c.set_source_rgba(0.20, 0.62, 0.95, 0.85 * a); c.fill(); c.restore()


def loss(c, lt, dur, key="payoff", labels=True):
    """~130 billion tonnes a year (NASA GRACE/GRACE-FO 2002-2025: 128-135 Gt/yr) = about 4,000 tonnes a second;
    an Olympic pool holds 2,500 m3 (2,500 tonnes of water), so about 1.6 pools' worth every second."""
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    per_s = 4100.0
    t = max(0.0, lt - 0.8)
    pools = t * per_s / 2500.0
    n = min(int(pools), 12)
    pw, ph = 220, 110
    for k in range(min(12, n + 1)):
        x = 130 + (k % 6) * (pw + 60)
        y = H * 0.36 + (k // 6) * (ph + 50)
        _pool(c, x, y, pw, ph, 1.0 if k < n else pools - n, a)
    if labels:
        q = ease_out(prog(lt, 1.2, 1.8))
        _t(c, "EACH BOX = ONE OLYMPIC POOL (2,500 TONNES OF WATER)", W / 2, H * 0.36 + 2 * (ph + 50) + 30, 28, (*sc.SUB, q * a))
        tonnes = int(t * per_s)
        _t(c, "%s TONNES OF ICE LOST" % format(tonnes, ","), W / 2, H * 0.17, 64, (*acc, a), font=sc.DISP)
        _t(c, "IN %d SECONDS  ·  ABOUT 1.6 OLYMPIC POOLS OF WATER EVERY SECOND" % int(t), W / 2, H * 0.17 + 52, 30, (*sc.INK, a))


VIZ = {"section": section, "thick": thick, "vostok": vostok, "lakes": lakes, "depths": depths,
       "timeline": timeline, "sealevel": sealevel, "loss": loss}
