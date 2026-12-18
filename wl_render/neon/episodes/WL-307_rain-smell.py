# -*- coding: utf-8 -*-
"""WL-307 "Why Does Rain Have a Smell?" -- Mar 12 2027, A slot. Neon kit episode.

Spine: hook (the smell of rain is made by bacteria) -> fact (soil Streptomyces make geosmin) -> mechanism (a drop
hitting dry ground traps tiny air bubbles) -> (bubbles burst upward like soda fizz, flinging aerosols with the
scent) -> sensitivity (noses catch geosmin at a few parts per trillion) -> name (petrichor). Sources: Bear & Thomas,
Nature 201, 993 (1964); Gerber (1965) geosmin; Joung & Buie, Nat. Commun. 6, 6083 (2015).
"""
SPEC = {
    "id": "WL-307", "slug": "rain-smell",
    "title": "Why Does Rain Have a Smell?",
    "lines": [
        "That fresh smell of rain is made by bacteria.",
        "Soil bacteria make a chemical called geosmin, and dry ground is full of it.",
        "When a raindrop hits the dirt, it traps tiny bubbles of air.",
        "They shoot up and burst like soda fizz, flinging the scent into the air.",
        "Your nose can catch geosmin at just a few parts per trillion.",
        "Scientists even named the smell: petrichor, the blood of stones.",
        "Follow for a new what if, every day.",
    ],
    "say": {5: "Scientists even named the smell: petrikor, the blood of stones."},
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Bear & Thomas, Nature 201, 993 (1964): coined 'petrichor' (Greek petra, stone + ichor, the blood of the gods)",
        "Geosmin is made by soil Streptomyces bacteria (Gerber 1965); humans smell it at ~parts-per-trillion levels",
        "Joung & Buie, Nat. Commun. 6, 6083 (2015): raindrops on porous soil trap bubbles that burst into aerosols",
    ],
    "next_tease": "WHAT IF YOU THREW A PAPER PLANE FROM SPACE?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_SMELL = CW("smell", S[0], S[0] + 0.9)
T_BACT = CW("bacteria", S[0], S[0] + 2.0)
T_GEO = CW("geosmin", S[1], S[1] + 1.6)
T_DRY = CW("dry", S[1], S[1] + 2.6)
T_DROP = CW("raindrop", S[2], S[2] + 0.8)
T_BUBB = CW("bubbles", S[2], S[2] + 2.2)
T_SHOOT = CW("shoot", S[3], S[3] + 0.3)
T_FIZZ = CW("fizz", S[3], S[3] + 2.0)
T_NOSE = CW("nose", S[4], S[4] + 0.5)
T_TRIL = CW("trillion", S[4], S[4] + 2.6)
T_NAME = CW("smell", S[5], S[5] + 1.4)
T_STONE = CW("stones", S[5], S[5] + 3.0)

SOIL = (120, 85, 60)
SOILD = (60, 40, 30)
SCENT = (150, 235, 200)
WATER = (120, 200, 255)


def soil(c, y, t, a=1.0, x0=-40, x1=W + 40):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y, x1, H + 40))
    fill(c, p, SOILD, 0.95 * a)
    stroke(c, line((x0, y), (x1, y)), SOIL, 6, a, 0.6)
    rs = np.random.RandomState(3)
    for i in range(70):
        gx, gy, gr = rs.uniform(x0, x1), rs.uniform(y + 20, y + 520), rs.uniform(5, 14)
        c.drawCircle(gx, gy, gr, skia.Paint(AntiAlias=True, Color=col(SOIL, 0.45 * a)))


def hyphae(c, x, y, t, k, seed=1, a=1.0):
    """Streptomyces: thin branching filaments growing through the soil"""
    if k <= 0: return
    rs = np.random.RandomState(seed)
    def br(px, py, ang, ln, depth):
        if depth == 0: return
        ex, ey = px + math.cos(ang) * ln * k, py + math.sin(ang) * ln * k
        stroke(c, line((px, py), (ex, ey)), (200, 230, 160), 3, a, 0.5)
        if depth == 1: c.drawCircle(ex, ey, 6, skia.Paint(AntiAlias=True, Color=col((200, 230, 160), a)))
        for da in (-0.6, 0.5):
            br(ex, ey, ang + da + rs.uniform(-0.2, 0.2), ln * 0.7, depth - 1)
    for ang in (-1.2, -2.0, 0.3, 2.6):
        br(x, y, ang, 90, 4)


def wisp(c, x, y, t, a=1.0, h=260, ph=0.0):
    p = skia.Path(); p.moveTo(x, y)
    for k in range(1, 13):
        u = k / 12
        p.lineTo(x + 26 * math.sin(u * 7 + t * 3 + ph), y - h * u)
    stroke(c, p, SCENT, 5, a, 0.8)


def drop_path(x, y, r):
    p = skia.Path(); p.moveTo(x, y - r * 1.9)
    p.cubicTo(x + r * 0.6, y - r * 0.9, x + r, y - r * 0.3, x + r, y + r * 0.1)
    p.cubicTo(x + r, y + r * 0.75, x + r * 0.5, y + r, x, y + r)
    p.cubicTo(x - r * 0.5, y + r, x - r, y + r * 0.75, x - r, y + r * 0.1)
    p.cubicTo(x - r, y - r * 0.3, x - r * 0.6, y - r * 0.9, x, y - r * 1.9); p.close()
    return p


def head(c, x, y, s, a=1.0):
    """side-profile face looking right"""
    pts = [(-120, -260), (60, -230), (95, -130), (102, -82), (168, -8), (108, 12), (118, 36), (104, 55), (114, 76),
           (96, 122), (40, 150), (40, 260), (-110, 260), (-168, 40), (-182, -120)]
    p = skia.Path(); p.moveTo(x + pts[0][0] * s, y + pts[0][1] * s)
    n = len(pts)
    for i in range(1, n + 1):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i % n]
        p.quadTo(x + x0 * s, y + y0 * s, x + (x0 + x1) / 2 * s, y + (y0 + y1) / 2 * s)
    p.close()
    fill(c, p, (30, 36, 70), 0.95 * a); stroke(c, p, WHITE, 5, a, 0.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_BACT, 12, 0.35), t):
        N.cloud(c, W / 2, 640, t, 1.0, 1.3)
        N.rain(c, t, 0.9, 140, 940, 720)
        soil(c, 1300, t)
        for i, wx in enumerate((260, 460, 660, 840)):
            wisp(c, wx, 1290, t, seg(t, T_SMELL, T_SMELL + 0.5) * 0.8, 300, i * 1.7)
        if t >= T_BACT:
            hyphae(c, 360, 1500, t, seg(t, T_BACT, T_BACT + 0.6), 2)
            hyphae(c, 740, 1560, t, seg(t, T_BACT, T_BACT + 0.6), 5)
            text(c, "BACTERIA", W / 2, 1720, 54, (200, 230, 160), seg(t, T_BACT, T_BACT + 0.4), wt_="Black")
    cap(c, "RAIN'S SMELL IS BACTERIA", t, 0.1, S[1] - 0.08, 300, 84, WHITE)


def sc_geosmin(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_GEO, 10, 0.3), t):
        soil(c, 760, t)
        hyphae(c, 330, 1150, t, smooth(seg(t, S[1], S[1] + 0.8)), 2)
        hyphae(c, 760, 1300, t, smooth(seg(t, S[1] + 0.2, S[1] + 1.0)), 5)
        if t >= T_GEO:
            rs = np.random.RandomState(4)
            k = seg(t, T_GEO, T_GEO + 1.2)
            for i in range(40):
                gx, gy = rs.uniform(150, 930), rs.uniform(860, 1600)
                c.drawCircle(gx, gy, 9 * k, skia.Paint(AntiAlias=True, Color=col(SCENT, 0.8 * k)))
            text(c, "GEOSMIN", W / 2, 640, 80, SCENT, seg(t, T_GEO, T_GEO + 0.3), wt_="Black")
            text(c, "C₁₂H₂₂O", W / 2, 720, 40, DIM, seg(t, T_GEO + 0.2, T_GEO + 0.5), wt_="ExtraBold")
        text(c, "STREPTOMYCES", W / 2, 1700, 44, (200, 230, 160), seg(t, S[1] + 0.3, S[1] + 0.7), wt_="Black")
    cap(c, "SOIL BACTERIA MAKE GEOSMIN", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_hit(c, t):
    stage(c, t, ground=False)
    gy = 1250
    k = seg(t, T_DROP - 0.4, T_DROP + 0.2)
    with cam(c, 1.0, W / 2, 1000, punch(t, T_DROP + 0.2, 14, 0.35), t):
        soil(c, gy, t)
        # porous ground: air pockets between grains
        for i, (px, py) in enumerate(((380, 1300), (500, 1290), (620, 1305), (700, 1295), (440, 1340), (580, 1350))):
            stroke(c, circle(px, py, 16), WHITE, 3, 0.5, 0.3)
        if k < 1:
            p = drop_path(W / 2, lerp(760, gy - 150, ein(k)), 150)
            fill(c, p, WATER, 0.35); stroke(c, p, WATER, 6, 1.0, 0.9)
        else:
            sq = seg(t, T_DROP + 0.2, T_DROP + 0.6)
            p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(W / 2 - 150 - 120 * sq, gy - 230 + 120 * sq, W / 2 + 150 + 120 * sq, gy + 10))
            fill(c, p, WATER, 0.35); stroke(c, p, WATER, 6, 1.0, 0.9)
            nb = seg(t, T_BUBB - 0.4, T_BUBB + 0.4)
            for i, bx in enumerate((-160, -80, 0, 80, 160)):
                if nb > i / 5:
                    stroke(c, circle(W / 2 + bx, gy - 30 - (i % 2) * 30, 18), WHITE, 4, 1.0, 0.8)
            if t >= T_BUBB:
                text(c, "TRAPPED AIR BUBBLES", W / 2, 1600, 50, WHITE, seg(t, T_BUBB, T_BUBB + 0.4), wt_="Black")
    cap(c, "A DROP TRAPS TINY BUBBLES", t, S[2], S[3] - 0.08, 300, 72, WHITE)


def sc_fizz(c, t):
    stage(c, t, ground=False)
    gy = 1250
    with cam(c, 1.0, W / 2, 1000, punch(t, T_FIZZ, 12, 0.35), t):
        soil(c, gy, t)
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(W / 2 - 270, gy - 110, W / 2 + 270, gy + 10))
        fill(c, p, WATER, 0.35); stroke(c, p, WATER, 6, 1.0, 0.9)
        rs = np.random.RandomState(8)
        for i in range(16):
            bx = W / 2 + rs.uniform(-200, 200); t0 = S[3] + rs.uniform(0, 1.4); ph = (t - t0) % 1.6
            if t < t0: continue
            by = gy - 40 - ph * 420
            if ph < 0.9:
                stroke(c, circle(bx, by, 14), WHITE, 3, 1.0, 0.7)
            else:                                                   # burst -> scent-laden aerosol spray
                u = (ph - 0.9) / 0.7
                for j in range(6):
                    ang = -math.pi / 2 + (j - 2.5) * 0.4
                    c.drawCircle(bx + math.cos(ang) * 80 * u, by - 40 + math.sin(ang) * 120 * u, 6,
                                 skia.Paint(AntiAlias=True, Color=col(SCENT, 1 - u)))
        if t >= T_FIZZ:
            text(c, "AEROSOLS CARRY THE SCENT", W / 2, 1560, 46, SCENT, seg(t, T_FIZZ, T_FIZZ + 0.4), wt_="Black")
    cap(c, "BUBBLES BURST LIKE SODA FIZZ", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_nose(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_TRIL, 12, 0.35), t):
        head(c, 640, 960, 1.6, 1.0)
        rs = np.random.RandomState(11)
        for i in range(14):
            ph = (t * 0.45 + rs.uniform(0, 1)) % 1.0
            sx, sy = lerp(1080, 915, ph), lerp(1000 + rs.uniform(-160, 160), 952, ph) + 12 * math.sin(ph * 9 + i)
            c.drawCircle(sx, sy, 7, skia.Paint(AntiAlias=True, Color=col(SCENT, 0.8 * (1 - ph))))
        if t >= T_TRIL:
            text(c, "A FEW PARTS PER 10¹²", W / 2, 1500, 62, SCENT, seg(t, T_TRIL, T_TRIL + 0.4), wt_="Black")
            text(c, "ONE OF THE MOST SENSITIVE SMELLS WE HAVE", W / 2, 1590, 34, DIM, seg(t, T_TRIL + 0.3, T_TRIL + 0.7), wt_="ExtraBold")
    cap(c, "YOUR NOSE IS TUNED TO IT", t, S[4], S[5] - 0.08, 300, 76, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_NAME, 12, 0.35), t):
        soil(c, 1460, t)
        for i, wx in enumerate((240, 440, 640, 840)):
            wisp(c, wx, 1450, t, 0.7, 200, i * 1.3)
        text(c, "PETRICHOR", W / 2, 880, 120, SCENT, seg(t, T_NAME, T_NAME + 0.3), 0.8 + 0.2 * back(seg(t, T_NAME, T_NAME + 0.3)), wt_="Black")
        text(c, "PETRA = STONE", W / 2, 1020, 48, WHITE, seg(t, T_NAME + 0.4, T_NAME + 0.8), wt_="Black")
        text(c, "ICHOR = BLOOD OF THE GODS", W / 2, 1090, 42, GOLD, seg(t, T_STONE - 0.3, T_STONE + 0.2), wt_="Black")
    cap(c, "IT HAS A NAME", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_geosmin), (S[2] - 0.04, sc_hit), (S[3] - 0.04, sc_fizz),
          (S[4] - 0.04, sc_nose), (S[5] - 0.04, sc_name)]


def cues():
    c = [(0.02, "open"), (T_BACT, "ding"), (S[1] - 0.04, "cut"), (T_GEO, "pick"), (S[2] - 0.04, "cut"),
         (T_DROP + 0.2, "land"), (S[3] - 0.04, "cut"), (T_FIZZ, "pick"), (S[4] - 0.04, "cut"), (T_TRIL, "ding"),
         (S[5] - 0.04, "cut"), (T_NAME, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_DROP - 0.5, T_DROP + 0.2), hush=(T_NOSE - 0.1, T_NOSE + 0.4),
    sheet=[0.0, T_BACT + 0.6, T_GEO + 0.8, T_DROP - 0.1, T_BUBB + 0.5, T_FIZZ + 0.4, T_TRIL + 0.6,
           T_NAME + 0.5, T_STONE + 0.4])
