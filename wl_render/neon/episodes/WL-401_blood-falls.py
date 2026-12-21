# -*- coding: utf-8 -*-
"""WL-401 "Why Does This Glacier Bleed Red?" -- Apr 28 2027, A slot (W). Neon kit episode.

Spine: hook (Antarctica: a glacier leaks a blood-red waterfall about five storeys tall) -> early explorers blamed red
algae -> real reason: an old pocket of very salty, iron-rich water under Taylor Glacier -> too salty to freeze, no
oxygen, so the iron stays dissolved and the brine comes out clear -> it meets air and the iron rusts: red ->
microbes live in that dark, oxygen-free brine (Mikucki 2009), a model for life on icy worlds.
Notes: Sklute et al. 2023 found the red comes from iron-rich nanospheres that oxidise in air (not a mineral), so
the voice says "the iron rusts". Height: the falls are ~15 m, about five storeys (NSF/USAP descriptions).
"""
SPEC = {
    "id": "WL-401", "slug": "blood-falls",
    "title": "Why Does This Glacier Bleed Red? 🩸",
    "lines": ["In Antarctica, a glacier leaks a waterfall as red as blood, about five stories tall.",
              "It's called Blood Falls. Early explorers blamed red algae.",
              "The real reason hides under the ice: a pocket of very salty water, full of iron.",
              "It's too salty to freeze, and it has no oxygen, so the water comes out clear.",
              "But the moment it meets the air, the iron rusts. Red.",
              "And in that dark, airless brine, scientists found microbes living, like life might on icy moons.",
              "Follow for a new what if, every day."],
    "gaps": [0.26, 0.24, 0.24, 0.26, 0.26, 0.26],
    "speed": 1.04,
    "sources": ["Blood Falls, Taylor Glacier, McMurdo Dry Valleys: iron-rich hypersaline subglacial brine; ~15 m (about five storeys) high (NSF / US Antarctic Program; Mikucki et al., Science 324:397, 2009) - checked Dec 21 2026",
                "Griffith Taylor's 1911 party attributed the colour to red algae",
                "Brine is anoxic and too salty to freeze; ferrous iron oxidises on contact with air (Mikucki 2009; Sklute et al., Frontiers in Astronomy and Space Sciences 2023: iron-rich nanospheres)",
                "Microbes living without light or oxygen in the brine (Mikucki 2009): an analogue for life on icy moons"],
    "next_tease": "WHAT IF YOU WALKED INTO AN MRI WITH YOUR KEYS?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_BLOOD = CW("blood", S[0], S[0] + 3.3)
T_FIVE = CW("five", S[0], S[0] + 4.3)
T_NAME = CW("blood", S[1], S[1] + 0.3)
T_ALGAE = CW("algae", S[1], S[1] + 3.2)
T_UNDER = CW("under", S[2], S[2] + 1.2)
T_SALTY = CW("salty", S[2], S[2] + 3.4)
T_IRON = CW("iron", S[2], S[2] + 5.0)
T_FREEZE = CW("freeze", S[3], S[3] + 1.0)
T_OXY = CW("oxygen", S[3], S[3] + 2.4)
T_CLEAR = CW("clear", S[3], S[3] + 4.4)
T_AIR = CW("air", S[4], S[4] + 0.9)
T_RUST = CW("rusts", S[4], S[4] + 1.7)
T_REDW = CW("red", S[4] + 1.5, S[4] + 2.3)
T_MICRO = CW("microbes", S[5], S[5] + 3.2)
T_ICY = CW("icy", S[5], S[5] + 5.4)

ICE = (200, 235, 255); ICE2 = (120, 190, 240); BLOODC = (210, 40, 40); RUST = (220, 80, 40); BRINE = (150, 230, 255)
GY2 = 1450


def antarctic(c, t):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col((14, 24, 54)), col((4, 8, 20))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    for i, (sx, sy, sr, sp) in enumerate(K._STARS[:40]):
        c.drawCircle(sx * W, sy * 800, 1 + 1.6 * sr, skia.Paint(AntiAlias=True, Color=col((200, 220, 255), 0.35)))


def glacier(c, t, fx=640, top=900, gy=GY2, red=1.0, flow=1.0):
    """a glacier tongue ending in an ice cliff at fx; the falls stain the cliff and pool on the ground"""
    body = poly((-40, top - 60), (fx - 80, top), (fx, top + 30), (fx + 20, gy), (-40, gy))
    fill(c, body, ICE2, 0.22); stroke(c, body, ICE, 6, 1, 1.0)
    for k in range(6):                                                  # crevasse lines on the cliff
        x = fx - 40 - k * 90
        stroke(c, line((x, top + 20 - k * 8), (x + 30, gy - 60 - (k % 3) * 80)), ICE, 3, 0.35, 0.3)
    stroke(c, line((-40, gy), (W + 40, gy)), (170, 160, 150), 4, 0.8, 0.5)
    fill(c, poly((-300, gy), (W + 300, gy), (W + 300, H + 700), (-300, H + 700)), (40, 34, 36), 1.0)
    if flow > 0:
        clr = tuple(int(lerp(BRINE[i], BLOODC[i], red)) for i in range(3))
        p = skia.Path(); p.moveTo(fx - 10, top + 60)
        p.cubicTo(fx + 10, top + 200, fx - 30, gy - 260, fx + 20, gy - 10)
        stroke(c, p, clr, 30, flow, 1.3, dash=[40, 16], phase=-t * 160)
        stain = poly((fx - 60, top + 60), (fx + 10, top + 60), (fx + 40, gy), (fx - 100, gy))
        fill(c, stain, clr, 0.35 * flow * red)
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(fx - 160, gy - 18, fx + 260, gy + 40))
        fill(c, o, clr, 0.6 * flow); stroke(c, o, clr, 4, flow, 0.8)


def building(c, x, gy, h, floors, a=1.0, color=CYAN):
    p = poly((x - 70, gy), (x - 70, gy - h), (x + 70, gy - h), (x + 70, gy))
    stroke(c, p, color, 4, a, 0.7, dash=[14, 10])
    for i in range(1, floors):
        stroke(c, line((x - 70, gy - h * i / floors), (x + 70, gy - h * i / floors)), color, 2, 0.5 * a, 0.2)


def sc_hook(c, t):
    antarctic(c, t)
    with cam(c, 1.0 + 0.02 * t, W / 2, 1100, 0, t):
        glacier(c, t)
        a = seg(t, T_FIVE - 0.2, T_FIVE + 0.2)
        building(c, 920, GY2, 550, 5, a)
        watt(c, 380, GY2 + 120, 0.3, t, look=1.0)
    text(c, "ABOUT 5 STORIES", 820, 690, 46, CYAN, seg(t, T_FIVE, T_FIVE + 0.3), wt_="ExtraBold")
    text(c, "ANTARCTICA", W / 2, 470, 50, ICE, 1.0, wt_="ExtraBold")
    cap(c, "A GLACIER THAT BLEEDS", t, -1.0, S[1] - 0.06, 320, 88, BLOODC)


def sc_algae(c, t):
    antarctic(c, t)
    glacier(c, t, 640, 980, 1500)
    for i in range(7):                                                    # magnified 'algae' cells in a lens
        ang = i / 7 * 6.28 + t * 0.4; x = 340 + math.cos(ang) * 90; y = 900 + math.sin(ang) * 90
        fill(c, circle(x, y, 26), BLOODC, 0.6 * seg(t, T_ALGAE - 0.6, T_ALGAE - 0.3))
    stroke(c, circle(340, 900, 170), WHITE, 6, seg(t, T_ALGAE - 0.6, T_ALGAE - 0.3), 0.8)
    text(c, "RED ALGAE?", 340, 1150, 60, WHITE, seg(t, T_ALGAE - 0.5, T_ALGAE - 0.2))
    N.xmark(c, 340, 900, 140, seg(t, S[2] - 0.6, S[2] - 0.35), 1.0)
    text(c, "TAYLOR GLACIER", W / 2, 520, 48, ICE, seg(t, T_NAME, T_NAME + 0.3), wt_="ExtraBold")
    watt(c, 860, 1500, 0.6, t, look=-1.0)
    cap(c, "BLOOD FALLS", t, S[1], T_ALGAE - 0.55, 320, 104, WHITE)
    cap(c, "THE EXPLORERS' GUESS", t, T_ALGAE - 0.5, S[2] - 0.06, 320, 84, WHITE)


def pocket_path(cx, cy, s=1.0):
    p = skia.Path(); n = 30
    for i in range(n + 1):
        a = i / n * 2 * math.pi
        r = 1 + 0.12 * math.sin(3 * a) + 0.06 * math.cos(5 * a)
        x, y = cx + math.cos(a) * 330 * r * s, cy + math.sin(a) * 110 * r * s
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close(); return p


_FE = np.random.RandomState(8).rand(40, 3)


def iron_dots(c, cx, cy, t, a=1.0, red=0.0, s=1.0):
    for i, (x, y, z) in enumerate(_FE):
        px = cx + (x - 0.5) * 520 * s + 8 * math.sin(t * 2 + i); py = cy + (y - 0.5) * 140 * s + 6 * math.cos(t * 2.3 + i)
        clr = tuple(int(lerp(GOLD[j], RUST[j], red)) for j in range(3))
        fill(c, circle(px, py, 7 + 3 * z), clr, a)


def underground(c, t, pan):
    """cut-away: ice on top, rock below, the brine pocket deep under the glacier"""
    antarctic(c, t)
    with cam(c, 1.0, W / 2, H / 2 + pan, 0, t):
        ice = poly((-40, 700), (W + 40, 660), (W + 40, 1500), (-40, 1500))
        fill(c, ice, ICE2, 0.25); stroke(c, line((-40, 700), (W + 40, 660)), ICE, 6, 1, 1)
        for k in range(8):
            stroke(c, line((-40, 760 + k * 95), (W + 40, 730 + k * 95)), ICE, 2, 0.18, 0.1)
        fill(c, poly((-40, 1500), (W + 40, 1500), (W + 40, 2600), (-40, 2600)), (50, 40, 44), 1.0)
        stroke(c, line((-40, 1500), (W + 40, 1500)), (170, 160, 150), 4, 0.8, 0.4)
        pp = pocket_path(W / 2, 1500)
        fill(c, pp, BRINE, 0.25); stroke(c, pp, BRINE, 5, 1, 1.0)
        iron_dots(c, W / 2, 1500, t)
    return 1500 - pan


def sc_under(c, t):
    pan = lerp(-250, 200, smooth(seg(t, S[2], T_SALTY)))
    y = underground(c, t, pan)
    text(c, "VERY SALTY WATER", W / 2, y + 230, 54, BRINE, seg(t, T_SALTY, T_SALTY + 0.3))
    text(c, "FULL OF IRON", W / 2, y + 310, 54, GOLD, seg(t, T_IRON, T_IRON + 0.3))
    text(c, "GLACIER ICE", W / 2, y - 560, 40, ICE, seg(t, S[2], S[2] + 0.3) * (1 - seg(t, T_SALTY - 0.5, T_SALTY)), wt_="ExtraBold")
    cap(c, "UNDER THE ICE", t, S[2], S[3] - 0.06, 320, 104, WHITE)


def sc_clear(c, t):
    y = underground(c, t, 200)
    # the crack to the surface; clear brine climbs it
    k = seg(t, T_OXY + 0.3, T_CLEAR + 0.4)
    crack = skia.Path(); crack.moveTo(W / 2 + 200, y - 80); crack.lineTo(W / 2 + 260, y - 300); crack.lineTo(W / 2 + 230, y - 520); crack.lineTo(W / 2 + 290, y - 800)
    stroke(c, crack, ICE, 5, 1, 0.5)
    stroke(c, crack, BRINE, 14, 1, 1.2, trim=(0, k))
    text(c, "TOO SALTY TO FREEZE", W / 2, y + 230, 52, BRINE, seg(t, T_FREEZE, T_FREEZE + 0.3))
    a = seg(t, T_OXY, T_OXY + 0.3)
    o2(c, 260, y - 420, a, 2.6); N.xmark(c, 260, y - 420, 80, a, a)
    text(c, "NO OXYGEN", 260, y - 300, 40, WHITE, a, wt_="ExtraBold")
    text(c, "IT COMES OUT CLEAR", W / 2, y + 310, 52, WHITE, seg(t, T_CLEAR, T_CLEAR + 0.3))
    cap(c, "NO AIR, NO ICE", t, S[3], S[4] - 0.06, 320, 104, WHITE)


def o2(c, x, y, a=1.0, s=1.0):
    fill(c, circle(x - 9 * s, y, 11 * s), WHITE, a); fill(c, circle(x + 9 * s, y, 11 * s), WHITE, a)


def sc_rust(c, t):
    """macro: a clear drop at the cliff meets air; oxygen latches on and the iron turns rust red"""
    antarctic(c, t)
    k = seg(t, T_AIR, T_RUST + 0.3); red = seg(t, T_RUST, T_REDW + 0.2)
    clr = tuple(int(lerp(BRINE[i], RUST[i], red)) for i in range(3))
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(240, 700, 840, 1300))
    fill(c, p, clr, 0.22); stroke(c, p, clr, 6, 1, 1.0)
    for i, (x, y, z) in enumerate(_FE[:18]):
        px = 320 + x * 440; py = 780 + y * 440
        ang = i * 2.4; ox = px + math.cos(ang) * lerp(500, 26, eout(k)); oy = py + math.sin(ang) * lerp(500, 26, eout(k))
        fill(c, circle(px, py, 14), tuple(int(lerp(GOLD[j], RUST[j], red)) for j in range(3)), 1.0)
        o2(c, ox, oy, 0.9 * seg(t, S[4], T_AIR), 0.8)
    text(c, "IRON + AIR = RUST", W / 2, 1440, 64, RUST, seg(t, T_RUST, T_RUST + 0.3))
    cap(c, "IT MEETS THE AIR", t, S[4], T_REDW - 0.05, 320, 92, WHITE)
    cap(c, "RED", t, T_REDW, S[5] - 0.06, 320, 130, BLOODC)


def microbe(c, x, y, ang, t, a=1.0):
    c.save(); c.translate(x, y); c.rotate(ang + 10 * math.sin(t * 3 + x))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-34, -12, 34, 12), 12, 12); p = skia.Path(); p.addRRect(r)
    fill(c, p, (120, 255, 180), 0.3 * a); stroke(c, p, (120, 255, 180), 3, a, 0.6)
    q = skia.Path(); q.moveTo(34, 0); q.cubicTo(50, -10 * math.sin(t * 8), 60, 10 * math.sin(t * 8), 76, 0)
    stroke(c, q, (120, 255, 180), 2.5, a, 0.4)
    c.restore()


def sc_life(c, t):
    antarctic(c, t)
    a = 0.3 + 0.7 * seg(t, T_MICRO - 0.3, T_MICRO)
    stroke(c, circle(W / 2, 880, 300), WHITE, 6, 1, 0.9)
    text(c, "INSIDE THE BRINE", W / 2, 520, 44, BRINE, seg(t, S[5], S[5] + 0.3) * (1 - seg(t, T_MICRO - 0.3, T_MICRO)), wt_="ExtraBold")
    c.save(); c.clipPath(circle(W / 2, 880, 296), doAntiAlias=True)
    fill(c, circle(W / 2, 880, 300), BRINE, 0.12)
    for i in range(9):
        microbe(c, W / 2 - 200 + (i * 151 % 400) + 20 * math.sin(t + i), 720 + (i * 97 % 320), i * 40, t, a)
    c.restore()
    text(c, "NO LIGHT · NO OXYGEN · STILL ALIVE", W / 2, 1240, 42, (120, 255, 180), seg(t, T_MICRO - 0.3, T_MICRO), wt_="ExtraBold")
    ka = seg(t, T_ICY - 0.2, T_ICY + 0.3)
    mx, my = W / 2, 1520
    fill(c, circle(mx, my, 150 * ka + 1), ICE, 0.35 * ka); stroke(c, circle(mx, my, 150 * ka + 1), ICE, 4, ka, 0.8)
    c.save(); c.clipPath(circle(mx, my, 148 * ka + 1), doAntiAlias=True)
    rs = np.random.RandomState(5)
    for j in range(9):                                                  # criss-cross cracks of an ice shell
        a0 = rs.uniform(0, 6.28); d = rs.uniform(-100, 100)
        x0, y0 = mx + math.cos(a0 + 1.57) * d, my + math.sin(a0 + 1.57) * d
        stroke(c, line((x0 - math.cos(a0) * 200, y0 - math.sin(a0) * 200), (x0 + math.cos(a0) * 200, y0 + math.sin(a0) * 200)), RUST, 3, 0.7 * ka, 0.3)
    c.restore()
    text(c, "ICY MOONS?", mx, my + 210, 50, ICE, ka)
    cap(c, "LIFE IN THE DARK", t, S[5], S[6] - 0.06, 320, 104, (120, 255, 180))


def sc_follow(c, t):
    antarctic(c, t)
    with cam(c, 1.05, W / 2, 1100, 0, t):
        glacier(c, t)
    cap(c, "RUST, NOT BLOOD", t, S[6], END, 320, 104, BLOODC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_algae), (S[2] - 0.04, sc_under), (S[3] - 0.04, sc_clear),
          (S[4] - 0.04, sc_rust), (S[5] - 0.04, sc_life), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_FIVE, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.6, "no"), (S[2] - 0.04, "cut"),
                   (T_IRON, "ding2"), (S[3] - 0.04, "cut"), (T_CLEAR, "pick"), (S[4] - 0.04, "cut"), (T_REDW, "land"),
                   (S[5] - 0.04, "cut"), (T_ICY, "ding"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[3], "F"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], S[6], "Em"), (S[6], END + 1, "Am")],
    riser=(T_AIR - 0.2, T_REDW), hush=(S[2] - 0.7, S[2] - 0.1),
    sheet=[0.0, T_FIVE + 0.6, T_NAME + 0.4, T_ALGAE + 0.2, S[2] - 0.2, T_SALTY + 0.4, T_IRON + 0.4, T_OXY + 0.4, T_CLEAR + 0.4,
           T_RUST + 0.2, T_REDW + 0.4, T_MICRO + 0.4, T_ICY + 0.5, S[6] + 0.8])
