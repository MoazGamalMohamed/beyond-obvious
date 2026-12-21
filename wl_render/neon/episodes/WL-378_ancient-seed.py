# -*- coding: utf-8 -*-
"""WL-378 "What If You Planted a Seed Frozen 32,000 Years Ago?" -- Apr 16 2027, B slot (W). Neon kit episode.

Spine: hook (a flower bloomed from a fruit frozen in Siberia for about 32,000 years) -> an Ice Age ground squirrel
buried it ~38 m under today's surface -> permafrost kept it at about -7 °C -> the seeds were dead, but a few cells in
the unripe fruit were alive -> grown in a lab, it flowered and made seeds of its own -> about 16x older than the
previous record (a ~2,000-year-old date palm seed).
Slate correction: the plant (Silene stenophylla) was NOT sprouted from a seed; it was regenerated from living
placental tissue of an unripe fruit (Yashina et al. 2012, PNAS). Lines say 'fruit' and 'cells', not 'seed'.
New for this episode: a vertical depth dive through 38 m of permafrost layers with a live depth gauge.
"""
SPEC = {
    "id": "WL-378", "slug": "ancient-seed",
    "title": "What If You Planted a Seed Frozen 32,000 Years Ago? 🌸",
    "lines": ["In 2012, a flower bloomed from a fruit that had been frozen in Siberia for about thirty two thousand years.",
              "An Ice Age ground squirrel had stashed it in its burrow, now thirty eight meters underground.",
              "The permafrost kept it at about minus seven degrees, a natural freezer.",
              "The seeds had died. But a few cells inside the unripe fruit were still alive.",
              "Grown in a lab, the plant flowered, and made seeds of its own.",
              "That's about sixteen times older than the previous record, a two thousand year old date palm.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.10,
    "sources": ["Silene stenophylla regenerated from placental tissue of immature fruit, radiocarbon age 31,800 ± 300 yr; plants flowered and set viable seed (Yashina et al. 2012, PNAS 109:4008)",
                "Fossil burrows of Arctic ground squirrels in permafrost, ~38 m below the present surface, Kolyma lowland; permafrost ~-7 °C (Yashina et al. 2012)",
                "Mature seeds from the burrows failed to germinate (Yashina et al. 2012)",
                "Previous record: ~2,000-year-old Judean date palm grown from a Masada seed in 2005 (Sallon et al. 2008, Science)"],
    "next_tease": "WHICH LAKE HOLDS A FIFTH OF ALL FRESH WATER?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_BLOOM = CW("bloomed", S[0], S[0] + 1.2)
T_FROZEN = CW("frozen", S[0], S[0] + 3.0)
T_32 = CW("32", S[0], S[0] + 4.6)
T_SQ = CW("squirrel", S[1], S[1] + 1.4)
T_BUR = CW("burrow", S[1], S[1] + 2.8)
T_38 = CW("38", S[1], S[1] + 3.8)
T_MINUS = CW("minus", S[2], S[2] + 1.8)
T_FREEZER = CW("freezer", S[2], S[2] + 3.4)
T_DIED = CW("died", S[3], S[3] + 0.8)
T_CELLS = CW("cells", S[3], S[3] + 2.0)
T_ALIVE = CW("alive", S[3], S[3] + 3.6)
T_LAB = CW("lab", S[4], S[4] + 0.6)
T_FLOW = CW("flowered", S[4], S[4] + 1.6)
T_SEEDS = CW("seeds", S[4], S[4] + 2.8)
T_16 = CW("16", S[5], S[5] + 1.0)
T_PALM = CW("palm", S[5], S[5] + 4.2)

SOIL = (150, 110, 80)
ICEB = (170, 210, 255)
PET = (255, 225, 240)
LEAF = (110, 210, 130)


def silene(c, x, y, s, t, k=1.0, a=1.0):
    """campion flower: slim stem, narrow leaves, five deeply notched white petals, small calyx tube"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    sh = 300 * eout(clamp(k * 1.6))
    stroke(c, line((0, 0), (4 * math.sin(t), -sh)), LEAF, 6 / s, a, 0.6)
    for d, yy in ((-1, -0.35), (1, -0.6)):
        lf = skia.Path(); lf.moveTo(0, yy * sh); lf.quadTo(d * 60, yy * sh - 30, d * 110, yy * sh - 60)
        lf.quadTo(d * 50, yy * sh - 10, 0, yy * sh)
        fill(c, lf, LEAF, 0.4 * a * clamp(k * 2)); stroke(c, lf, LEAF, 3 / s, a * clamp(k * 2), 0.5)
    pk = clamp(k * 2 - 1)
    if pk > 0:
        fx, fy = 4 * math.sin(t), -sh
        fill(c, poly((fx - 14, fy + 40), (fx + 14, fy + 40), (fx + 10, fy), (fx - 10, fy)), LEAF, 0.6 * a)
        for i in range(5):
            ang = math.radians(-90 + i * 72 + 8 * math.sin(t * 0.7))
            L_ = 85 * eout(pk)
            ca, sa = math.cos(ang), math.sin(ang)
            px_, py_ = -sa, ca
            tip = (fx + ca * L_, fy + sa * L_)
            p = skia.Path(); p.moveTo(fx, fy)
            p.lineTo(fx + ca * L_ * 0.4 + px_ * 18, fy + sa * L_ * 0.4 + py_ * 18)
            p.lineTo(tip[0] + px_ * 20, tip[1] + py_ * 20)
            p.lineTo(fx + ca * L_ * 0.8, fy + sa * L_ * 0.8)               # the deep notch
            p.lineTo(tip[0] - px_ * 20, tip[1] - py_ * 20)
            p.lineTo(fx + ca * L_ * 0.4 - px_ * 18, fy + sa * L_ * 0.4 - py_ * 18)
            p.close()
            fill(c, p, PET, 0.55 * a); stroke(c, p, PET, 3 / s, a, 0.8)
        fill(c, circle(fx, fy, 10), (255, 200, 220), a)
    c.restore()


def sc_hook(c, t):
    stage(c, t)
    # ice block cracking open around a blooming flower
    glow_blob(c, W / 2, 1000, 520, PET, 0.18)
    k = 0.6 + 0.4 * seg(t, T_BLOOM - 0.3, T_BLOOM + 0.8)
    silene(c, W / 2, G, 2.0, t, k)
    for (x0, y0, x1, y1) in ((180, G, 300, 700), (900, G, 780, 680), (300, 700, 420, 600), (780, 680, 660, 600)):
        stroke(c, line((x0, y0), (x1, y1)), ICEB, 6, 0.7, 0.6)
    text(c, "≈ 32,000 YEARS", W / 2, 1460, 96, ICEB, 1.0 if t < 0.3 else 0.8 + 0.2 * seg(t, T_32 - 0.1, T_32 + 0.2))
    text(c, "FROZEN IN SIBERIA", W / 2, 1560, 50, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_BLOOM:
        text(c, "BLOOMED IN 2012", W / 2, 1650, 50, PET, seg(t, T_BLOOM, T_BLOOM + 0.3), wt_="ExtraBold")
    cap(c, "AN ICE AGE FLOWER", t, -0.4, S[1] - 0.08, 330, 88, WHITE)


def squirrel(c, x, y, s, t, a=1.0):
    """ground squirrel standing upright, side view, facing right"""
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-40, -120, 40, 0))
    head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(-20, -170, 42, -112))
    tail = skia.Path(); tail.moveTo(-36, -20); tail.cubicTo(-110, -20, -110, -110, -70, -130); tail.cubicTo(-80, -80, -60, -40, -36, -30)
    for p in (tail, body, head):
        fill(c, p, SOIL, 0.5 * a); stroke(c, p, (230, 190, 150), 4 / s, a, 0.6)
    fill(c, circle(22, -148, 5), WHITE, a)
    fill(c, poly((4, -170), (14, -186), (20, -168)), (230, 190, 150), a)
    stroke(c, line((28, -90), (50, -100)), (230, 190, 150), 4 / s, a, 0.4)
    c.restore()


def sc_dig(c, t):
    stage(c, t, ground=False)
    # depth dive: layers scroll up as the camera goes down 38 m
    k = smooth(seg(t, S[1] + 0.2, T_38 + 0.3))
    px_per_m = 40
    top = lerp(600, 1150 - 38 * px_per_m, k)
    for i in range(60):
        y0 = top + i * px_per_m
        if y0 > H or y0 + px_per_m < 0: continue
        cc = SOIL if i % 2 == 0 else (120, 90, 70)
        fill(c, poly((0, y0), (W, y0), (W, y0 + px_per_m), (0, y0 + px_per_m)), cc, 0.25)
        rs = np.random.RandomState(i)
        for j in range(4):
            fill(c, circle(rs.uniform(40, W - 40), y0 + rs.uniform(5, 35), 3), ICEB, 0.4)
    stroke(c, line((0, top), (W, top)), LEAF, 5, 1.0, 0.5)
    # burrow at 38 m
    by = top + 38 * px_per_m
    burrow = skia.Path(); burrow.addOval(skia.Rect.MakeLTRB(W / 2 - 220, by - 110, W / 2 + 220, by + 40))
    fill(c, burrow, (20, 16, 24), 0.9); stroke(c, burrow, (230, 190, 150), 5, 1.0, 0.5)
    squirrel(c, W / 2 - 100, by + 30, 1.0, t)
    for i in range(6):
        fill(c, circle(W / 2 + 60 + i * 22, by + 18 - (i % 2) * 14, 10), GOLD, 0.9)
    # depth gauge
    gx = 960
    stroke(c, line((gx, 520), (gx, 1600)), WHITE, 4, 0.6, 0.2)
    text(c, "%d m" % round(k * 38), gx - 10, 470, 54, ICEB, 1.0)
    if t >= T_SQ - 0.1:
        text(c, "ICE AGE GROUND SQUIRREL", W / 2, 1720, 50, (230, 190, 150), seg(t, T_SQ - 0.1, T_SQ + 0.2))
    if t >= T_38 - 0.1:
        text(c, "38 m DOWN", W / 2, 1810, 66, ICEB, seg(t, T_38 - 0.1, T_38 + 0.2))
    cap(c, "A SQUIRREL'S STASH", t, S[1], S[2] - 0.08, 330, 86, WHITE)


def sc_freeze(c, t):
    stage(c, t, ground=False)
    # thermometer stuck at -7 °C beside a block of permafrost with the fruit inside
    blk = poly((180, 1300), (780, 1300), (780, 700), (180, 700))
    fill(c, blk, ICEB, 0.18); stroke(c, blk, ICEB, 6, 1.0, 0.8)
    for i in range(6):
        stroke(c, line((200 + i * 100, 720 + 40 * (i % 2)), (260 + i * 100, 1280)), ICEB, 2, 0.35, 0.2)
    fr = skia.Path(); fr.addOval(skia.Rect.MakeLTRB(420, 930, 540, 1070))
    fill(c, fr, (200, 170, 110), 0.7); stroke(c, fr, GOLD, 4, 1.0, 0.6)
    tx = 920
    stroke(c, line((tx, 1240), (tx, 720)), WHITE, 30, 0.2, 0.2, core=False)
    fill(c, circle(tx, 1270, 40), ICEB, 1.0)
    lvl = 1240 - 300 + 6 * math.sin(t * 3)
    fill(c, poly((tx - 10, 1240), (tx + 10, 1240), (tx + 10, lvl), (tx - 10, lvl)), ICEB, 1.0)
    stroke(c, line((tx - 30, 980), (tx + 30, 980)), WHITE, 3, 0.6, 0.2)
    text(c, "0 °C", tx - 80, 980, 32, DIM, 1.0, wt_="ExtraBold")
    if t >= T_MINUS - 0.1:
        text(c, "≈ -7 °C", W / 2, 1460, 100, ICEB, seg(t, T_MINUS - 0.1, T_MINUS + 0.2))
    if t >= T_FREEZER - 0.1:
        text(c, "FOR 32,000 YEARS", W / 2, 1570, 54, WHITE, seg(t, T_FREEZER - 0.1, T_FREEZER + 0.2))
    cap(c, "NATURE'S DEEP FREEZE", t, S[2], S[3] - 0.08, 330, 84, WHITE)


def sc_cells(c, t):
    stage(c, t, ground=False)
    # microscope circle: grey dead seeds, then a cluster of living cells glowing green
    cx, cy, R = W / 2, 1000, 400
    fill(c, circle(cx, cy, R), (20, 26, 40), 0.9); stroke(c, circle(cx, cy, R), WHITE, 6, 1.0, 0.5)
    c.save(); p = skia.Path(); p.addCircle(cx, cy, R); c.clipPath(p, doAntiAlias=True)
    rs = np.random.RandomState(6)
    for i in range(7):
        x, y = cx + rs.uniform(-300, 300), cy + rs.uniform(-300, -40)
        s_ = skia.Path(); s_.addOval(skia.Rect.MakeLTRB(x - 40, y - 28, x + 40, y + 28))
        fill(c, s_, DIM, 0.4); stroke(c, s_, DIM, 3, 0.7, 0.2)
    if t >= T_DIED - 0.1:
        text(c, "DEAD SEEDS", cx, cy - 330, 40, RED, seg(t, T_DIED - 0.1, T_DIED + 0.2), wt_="ExtraBold")
    k = seg(t, T_CELLS - 0.2, T_ALIVE + 0.3)
    for i in range(14):
        a_ = i * 2.4; r_ = 26 * math.sqrt(i)
        x, y = cx + math.cos(a_) * r_, cy + 170 + math.sin(a_) * r_ * 0.7
        pul = 1 + 0.08 * math.sin(t * 4 + i)
        fill(c, circle(x, y, 22 * pul), LEAF, 0.45 * k); stroke(c, circle(x, y, 22 * pul), LEAF, 3, k, 1.0)
        fill(c, circle(x, y, 6), WHITE, 0.8 * k)
    c.restore()
    if t >= T_ALIVE - 0.1:
        text(c, "STILL ALIVE", W / 2, 1520, 90, LEAF, seg(t, T_ALIVE - 0.1, T_ALIVE + 0.2))
        text(c, "CELLS FROM AN UNRIPE FRUIT", W / 2, 1620, 44, WHITE, seg(t, T_ALIVE, T_ALIVE + 0.3), wt_="ExtraBold")
    cap(c, "A FEW LIVING CELLS", t, S[3], S[4] - 0.08, 330, 86, WHITE)


def sc_grow(c, t):
    stage(c, t)
    # lab flask -> pot -> flowering plant -> seed pod
    k = seg(t, S[4] + 0.1, T_FLOW + 0.8)
    pot = poly((W / 2 - 110, G), (W / 2 + 110, G), (W / 2 + 140, G - 160), (W / 2 - 140, G - 160))
    fill(c, pot, SOIL, 0.4); stroke(c, pot, (230, 190, 150), 5, 1.0, 0.5)
    silene(c, W / 2, G - 160, 1.8, t, k)
    if t >= T_SEEDS - 0.1:
        a = seg(t, T_SEEDS - 0.1, T_SEEDS + 0.2)
        for i in range(8):
            ph = ((t - T_SEEDS) * 0.6 + i / 8) % 1.0
            fill(c, circle(W / 2 + 160 + i * 18 * math.cos(i), 500 + ph * 600, 7), GOLD, a * (1 - ph))
        text(c, "+ SEEDS OF ITS OWN", W / 2, 1480, 60, GOLD, a)
    if t >= T_FLOW - 0.1:
        text(c, "IT FLOWERED", W / 2, 1400, 72, PET, seg(t, T_FLOW - 0.1, T_FLOW + 0.2))
    text(c, "SILENE STENOPHYLLA", W / 2, 1560, 38, DIM, seg(t, S[4], S[4] + 0.3), wt_="ExtraBold")
    cap(c, "BACK FROM THE ICE AGE", t, S[4], S[5] - 0.08, 330, 80, WHITE)


def sc_record(c, t):
    stage(c, t, ground=False)
    # two bars to scale: 2,000 vs 32,000 years
    X0 = 140; Wmax = 800
    k = eout(seg(t, S[5] + 0.1, T_16 + 0.6))
    ky = eout(seg(t, T_PALM - 0.4, T_PALM + 0.2))
    fill(c, poly((X0, 820), (X0 + Wmax * k, 820), (X0 + Wmax * k, 920), (X0, 920)), PET, 0.6)
    stroke(c, poly((X0, 820), (X0 + Wmax * k, 820), (X0 + Wmax * k, 920), (X0, 920)), PET, 4, 1.0, 0.8)
    text(c, "THIS FLOWER: ≈ 32,000 YR", W / 2, 760, 50, PET, seg(t, S[5], S[5] + 0.3))
    w2 = Wmax * 2000 / 32000
    fill(c, poly((X0, 1100), (X0 + w2 * ky, 1100), (X0 + w2 * ky, 1200), (X0, 1200)), GOLD, 0.6)
    text(c, "OLD RECORD: DATE PALM, ≈ 2,000 YR", W / 2, 1040, 44, GOLD, ky, wt_="ExtraBold")
    if t >= T_16 - 0.1:
        a = seg(t, T_16 - 0.1, T_16 + 0.2)
        text(c, "≈ 16× OLDER", W / 2, 1420, 110, WHITE, a, 0.9 + 0.1 * back(a))
    cap(c, "A NEW RECORD", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_dig), (S[2] - 0.04, sc_freeze), (S[3] - 0.04, sc_cells),
          (S[4] - 0.04, sc_grow), (S[5] - 0.04, sc_record)]


def cues():
    return sorted([(0.02, "open"), (T_32, "ding"), (S[1] - 0.04, "cut"), (T_38, "land"), (S[2] - 0.04, "cut"),
                   (T_MINUS, "ding2"), (S[3] - 0.04, "cut"), (T_ALIVE, "land"), (S[4] - 0.04, "cut"), (T_FLOW, "ding"),
                   (S[5] - 0.04, "cut"), (T_16, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "Dm"), (S[3], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_ALIVE - 0.8, T_ALIVE + 0.1), hush=(T_16 - 0.1, T_16 + 0.5),
    sheet=[0.0, T_32 + 0.5, T_38 + 0.5, T_FREEZER + 0.5, T_ALIVE + 0.6, T_SEEDS + 0.6, T_16 + 0.4, T_PALM + 0.8])
