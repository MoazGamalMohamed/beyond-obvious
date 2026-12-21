# -*- coding: utf-8 -*-
"""WL-371 "Why Is the Sun's Air Hotter Than Its Surface?" -- Apr 13 2027, A slot (R). Neon kit episode.

Spine: hook (the Sun's outer air is over a million degrees, hundreds of times hotter than its surface) ->
the campfire paradox (walk away from the fire and get hotter) -> numbers: surface ~5,500 °C, corona 1-3 million °C
(a thermometer rising out of the Sun, off its own scale) -> suspects: magnetic field lines that snap and reconnect,
plus waves pumping energy up -> Parker Solar Probe flew through it, 6.1 million km from the surface (Dec 24 2024)
-> payoff: not fully solved, still being answered by the closest machine we ever sent.
New for this episode: a camera that rides OUT of the Sun along a temperature graph, and a thermometer that
outgrows its own scale. Slate facts kept (5,500 °C; 1-3 million °C; 6.1 million km on Dec 24 2024).
"""
SPEC = {
    "id": "WL-371", "slug": "sun-corona",
    "title": "Why Is the Sun's Air Hotter Than Its Surface? ☀️",
    "lines": ["The Sun's outer air is over a million degrees. That's hundreds of times hotter than its surface.",
              "It's like walking away from a campfire, and getting hotter.",
              "The surface sits at about five thousand five hundred degrees. The corona reaches one to three million.",
              "The main suspects: magnetic field lines that snap and reconnect, and waves that pump energy upward.",
              "In 2024, a NASA probe flew right through it, just six point one million kilometers from the surface.",
              "We still haven't fully solved it. But now we've touched it.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.10,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ["Photosphere ~5,772 K (~5,500 °C); corona ~1-3 million K (NASA Sun fact sheet; NASA 'coronal heating problem')",
                "Leading ideas: magnetic reconnection (nanoflares) and Alfvén-wave heating (NASA Parker Solar Probe science goals)",
                "Parker Solar Probe perihelion 22, Dec 24 2024: 3.8 million mi = 6.1 million km from the solar surface (NASA, Dec 27 2024)"],
    "next_tease": "WHAT IF ALL 8 BILLION OF US JUMPED INTO THE SEA?",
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


T_MIL = CW("million", S[0], S[0] + 2.0)
T_HUND = CW("hundreds", S[0], S[0] + 3.4)
T_SURF0 = CW("surface", S[0] + 3.0, S[0] + 4.8)
T_CAMP = CW("campfire", S[1], S[1] + 1.4)
T_HOT = CW("hotter", S[1], S[1] + 2.6)
T_FIVE = CW("5", S[2], S[2] + 1.4)
T_COR = CW("corona", S[2] + 2.0, S[2] + 3.6)
T_ONE = CW("1", S[2] + 3.0, S[2] + 4.4)
T_THREE = CW("3", S[2] + 3.5, S[2] + 4.9)
T_MAG = CW("magnetic", S[3], S[3] + 1.2)
T_SNAP = CW("snap", S[3], S[3] + 2.4)
T_WAVE = CW("waves", S[3], S[3] + 3.8)
T_PROBE = CW("probe", S[4], S[4] + 1.2)
T_THRU = CW("through", S[4], S[4] + 1.8)
T_SIX = CW("6", S[4], S[4] + 2.6)
T_SOLVE = CW("solved", S[5], S[5] + 1.0)
T_TOUCH = CW("touched", S[5], S[5] + 2.2)

SUN = (255, 170, 50)
HOT = (255, 236, 200)
COR = (255, 120, 220)          # corona: hot pink-white, so it reads hotter than the gold surface


def flame_ring(c, cx, cy, r, t, a=1.0, n=46, amp=0.08, color=SUN):
    """the Sun's limb with flickering granulation bumps"""
    p = skia.Path()
    for i in range(n * 4 + 1):
        th = 2 * math.pi * i / (n * 4)
        rr = r * (1 + amp * 0.25 * math.sin(th * n + t * 3) + amp * 0.15 * math.sin(th * 17 - t * 2.1))
        (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(th) * rr, cy + math.sin(th) * rr)
    p.close()
    return p


def sun_disc(c, cx, cy, r, t, a=1.0, corona=0.0):
    if corona > 0:
        for i in range(7):                                             # streamers of the corona
            th = i * 2 * math.pi / 7 + 0.3 + 0.05 * math.sin(t + i)
            L_ = r * (1.9 + 0.25 * math.sin(t * 0.8 + i * 1.7))
            q = skia.Path(); q.moveTo(cx + math.cos(th - 0.18) * r, cy + math.sin(th - 0.18) * r)
            q.quadTo(cx + math.cos(th) * L_ * 0.8, cy + math.sin(th) * L_ * 0.8, cx + math.cos(th) * L_, cy + math.sin(th) * L_)
            q.quadTo(cx + math.cos(th) * L_ * 0.8, cy + math.sin(th) * L_ * 0.8, cx + math.cos(th + 0.18) * r, cy + math.sin(th + 0.18) * r)
            q.close()
            fill(c, q, COR, 0.16 * corona * a, blur=18)
        glow_blob(c, cx, cy, r * 2.4, COR, 0.30 * corona * a)
    glow_blob(c, cx, cy, r * 1.6, SUN, 0.45 * a)
    p = flame_ring(c, cx, cy, r, t, a)
    fill(c, p, SUN, 0.85 * a)
    fill(c, circle(cx - r * 0.25, cy - r * 0.25, r * 0.55), HOT, 0.25 * a, blur=r * 0.15)
    stroke(c, p, HOT, 5, a, 0.8)


def thermo(c, x, y0, y1, k, a=1.0, color=SUN):
    """vertical thermometer, bulb at y0 (bottom), tube to y1; k = fill fraction (can exceed 1: bursts the top)"""
    stroke(c, line((x, y0), (x, y1)), WHITE, 34, 0.25 * a, 0.2, core=False)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 22, y1 - 10, x + 22, y0), 22, 22)
    p = skia.Path(); p.addRRect(rr)
    stroke(c, p, WHITE, 5, a, 0.5)
    fill(c, circle(x, y0 + 30, 44), color, a)
    stroke(c, circle(x, y0 + 30, 44), WHITE, 5, a, 0.5)
    top = y0 - (y0 - y1) * min(k, 1.0)
    fill(c, poly((x - 12, y0), (x + 12, y0), (x + 12, top), (x - 12, top)), color, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    sh = 6 * math.sin(t * 0.7)
    sun_disc(c, W / 2, 1040 + sh, 250, t, 1.0, corona=0.6 + 0.4 * seg(t, T_MIL - 0.2, T_MIL + 0.4))
    # two tags: the cool surface and the blazing air
    a = 1.0
    text(c, "SURFACE", W / 2, 1040, 50, (90, 40, 10), a)
    text(c, "≈ 5,500 °C", W / 2, 1105, 46, (90, 40, 10), a)
    if True:
        b = 1.0 - 0.15 * seg(t, 0.3, 0.6) + 0.15 * seg(t, T_MIL - 0.2, T_MIL + 0.2)
        text(c, "THE CORONA", W / 2, 620, 50, COR, b)
        text(c, "1,000,000+ °C", W / 2, 1490, 92, COR, b, 0.9 + 0.1 * back(b))
    if t >= T_HUND:
        text(c, "HUNDREDS OF TIMES HOTTER", W / 2, 1600, 48, WHITE, seg(t, T_HUND, T_HUND + 0.3))
    cap(c, "THE SUN'S AIR IS HOTTER", t, -0.4, S[1] - 0.08, 330, 78, WHITE)


def campfire(c, x, y, t, a=1.0):
    for i, (dx, h, w) in enumerate(((-30, 150, 60), (24, 190, 64), (0, 230, 70))):
        fl = h * (1 + 0.08 * math.sin(t * 9 + i * 2))
        p = skia.Path(); p.moveTo(x + dx - w, y)
        p.cubicTo(x + dx - w, y - fl * 0.5, x + dx - w * 0.2, y - fl * 0.7, x + dx + 4 * math.sin(t * 7 + i), y - fl)
        p.cubicTo(x + dx + w * 0.3, y - fl * 0.6, x + dx + w, y - fl * 0.5, x + dx + w, y)
        p.close()
        fill(c, p, [RED, SUN, GOLD][i], 0.35 * a); stroke(c, p, [RED, SUN, GOLD][i], 5, a, 0.8)
    stroke(c, line((x - 110, y + 14), (x + 110, y - 10)), (170, 110, 70), 16, a, 0.3)
    stroke(c, line((x - 110, y - 10), (x + 110, y + 14)), (170, 110, 70), 16, a, 0.3)


def sc_camp(c, t):
    stage(c, t)
    campfire(c, 260, G, t)
    k = smooth(seg(t, S[1] + 0.2, T_HOT + 0.6))
    wx = lerp(470, 900, k)
    watt(c, wx, G, 0.95, t, walk=t * 2.2 if 0 < k < 1 else 0.0, look=-0.6)
    # little thermometer above Watt climbs as he walks away (the paradox)
    tk = 0.2 + 0.8 * k
    thermo(c, wx, 860, 560, tk, 1.0, RED if k > 0.6 else SUN)
    for i in range(3):
        aa = clamp(k * 3 - i)
        stroke(c, line((wx - 30 + i * 30, 470 - 20 * aa), (wx - 30 + i * 30, 440 - 20 * aa)), RED, 5, aa * (0.5 + 0.5 * math.sin(t * 9 + i)), 0.8)
    if t >= T_HOT:
        text(c, "FARTHER = HOTTER?!", W / 2, 1520, 66, RED, seg(t, T_HOT, T_HOT + 0.3))
    text(c, "← FIRE", 260, 1420, 40, SUN, 1.0, wt_="ExtraBold")
    cap(c, "BACK AWAY. GET HOTTER.", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def sc_graph(c, t):
    """camera rides out of the Sun along a temperature-vs-height graph; the line explodes off the scale"""
    stage(c, t, ground=False)
    X0, Y0 = 170, 1600
    # sun's edge at the left
    sun_disc(c, -420, Y0 - 300, 560, t, 1.0, corona=seg(t, T_COR - 0.3, T_COR + 0.3))
    a = seg(t, S[2], S[2] + 0.3)
    stroke(c, line((X0, Y0), (X0, 640)), WHITE, 4, a, 0.3)
    stroke(c, line((X0, Y0), (1000, Y0)), WHITE, 4, a, 0.3)
    text(c, "HEIGHT ABOVE THE SURFACE →", 600, Y0 + 60, 34, DIM, a, wt_="ExtraBold")
    text(c, "TEMP.", X0, 600, 34, DIM, a, wt_="ExtraBold")
    # the curve: drops a bit (to ~4,000 °C in the low atmosphere), then shoots up at the transition region
    k = seg(t, S[2] + 0.2, T_THREE + 0.5)
    p = skia.Path(); n = 80
    for i in range(int(n * k) + 1):
        u = i / n
        x = X0 + 10 + (980 - X0) * u
        if u < 0.45:
            v = 0.06 - 0.025 * math.sin(math.pi * u / 0.45)
        else:
            v = 0.035 + 0.92 * smooth((u - 0.45) / 0.18) + 0.03 * (u - 0.63) * (u > 0.63)
        (p.moveTo if i == 0 else p.lineTo)(x, Y0 - (Y0 - 600) * v)
    stroke(c, p, GOLD if k < 0.6 else COR, 7, 1.0, 1.0)
    if t >= T_FIVE - 0.1:
        b = seg(t, T_FIVE - 0.1, T_FIVE + 0.2)
        fill(c, circle(X0 + 10, Y0 - (Y0 - 600) * 0.06, 12), GOLD, b)
        text(c, "≈ 5,500 °C", X0 + 190, Y0 - 140, 50, GOLD, b)
    if t >= T_ONE - 0.1:
        b = seg(t, T_ONE - 0.1, T_ONE + 0.2)
        text(c, "1-3 MILLION °C", W / 2 + 60, 500, 62, COR, b, 0.9 + 0.1 * back(b))
        text(c, "CORONA", 840, 700, 40, COR, b, wt_="ExtraBold")
    if t >= T_COR - 0.2:
        text(c, "THE SUN'S AIR", 840, 760, 40, DIM, seg(t, T_COR - 0.2, T_COR + 0.1), wt_="ExtraBold")
    cap(c, "5,500 °C → MILLIONS", t, S[2], S[3] - 0.08, 330, 86, WHITE)


def loop_path(cx, cy, w, h, pinch=0.0):
    p = skia.Path()
    p.moveTo(cx - w / 2, cy)
    p.cubicTo(cx - w / 2, cy - h, cx - w * pinch, cy - h, cx, cy - h * (1 - pinch * 0.6))
    p.cubicTo(cx + w * pinch, cy - h, cx + w / 2, cy - h, cx + w / 2, cy)
    return p


def sc_suspects(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.06 * seg(t, S[3], S[4]), W / 2, 1300, punch(t, T_SNAP, 12), t):
        # close-up on the surface: a curved strip of Sun at the bottom
        surf = skia.Path(); surf.addOval(skia.Rect.MakeLTRB(-900, 1380, W + 900, 3600))
        fill(c, surf, SUN, 0.8); stroke(c, surf, HOT, 6, 1.0, 0.8)
        glow_blob(c, W / 2, 1400, 600, SUN, 0.3)
        # magnetic loops: stretch, then snap (reconnect) at T_SNAP
        for i, (cx, w, h) in enumerate(((330, 320, 420), (740, 360, 520))):
            s = seg(t, T_SNAP - 0.6, T_SNAP)
            if t < T_SNAP:
                stroke(c, loop_path(cx, 1400, w, h * (0.9 + 0.1 * s), pinch=0.3 * s), COR, 7, seg(t, S[3], S[3] + 0.3), 1.0)
            else:
                k = eout(seg(t, T_SNAP, T_SNAP + 0.6))
                stroke(c, loop_path(cx, 1400, w, h * 0.55), COR, 7, 1.0, 1.0)            # the reconnected lower loop
                q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(cx - 60, 1400 - h - 40 - k * 120, cx + 60, 1400 - h + 60 - k * 120))
                stroke(c, q, COR, 6, 1 - k, 1.0)                                      # the plasmoid flung away
                sparks(c, cx, 1400 - h * 0.9, t, T_SNAP, 14, WHITE, 240, seed=i + 3)
        if t >= T_WAVE:
            k = seg(t, T_WAVE, T_WAVE + 2.0)
            for j in range(3):
                p = skia.Path()
                for i in range(41):
                    y = 1360 - i * 22
                    x = 540 + 26 * math.sin(i * 0.6 - t * 9 + j * 2)
                    (p.moveTo if i == 0 else p.lineTo)(x + (j - 1) * 70, y)
                stroke(c, p, CYAN, 4, 0.8 * seg(t, T_WAVE, T_WAVE + 0.3), 0.8, trim=(0, max(0.01, k)))
    if t >= T_MAG:
        text(c, "MAGNETIC LOOPS SNAP", W / 2, 1640, 54, COR, seg(t, T_MAG, T_MAG + 0.3))
    if t >= T_WAVE:
        text(c, "+ WAVES PUMP ENERGY UP", W / 2, 1720, 46, CYAN, seg(t, T_WAVE, T_WAVE + 0.3), wt_="ExtraBold")
    cap(c, "THE SUSPECTS", t, S[3], S[4] - 0.08, 330, 96, WHITE)


def probe(c, x, y, s, t, a=1.0, ang=0.0):
    """solar probe: a thick round heat shield facing the Sun (left), truss and body behind it, two small wings"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(-40, -120, 0, 120))
    fill(c, sh, WHITE, 0.9 * a); stroke(c, sh, HOT, 5 / s, a, 0.8)
    stroke(c, line((0, -60), (60, -26)), DIM, 4 / s, a, 0.2); stroke(c, line((0, 60), (60, 26)), DIM, 4 / s, a, 0.2)
    body = poly((60, -40), (150, -40), (150, 40), (60, 40))
    fill(c, body, (60, 70, 110), a); stroke(c, body, WHITE, 4 / s, a, 0.5)
    for d in (-1, 1):
        wing = poly((80, d * 40), (120, d * 40), (130, d * 110), (90, d * 110))
        fill(c, wing, CYAN, 0.5 * a); stroke(c, wing, CYAN, 3 / s, a, 0.6)
    stroke(c, line((150, 0), (200, 0)), WHITE, 3 / s, a, 0.3)
    c.restore()


def sc_probe(c, t):
    stage(c, t, ground=False)
    sun_disc(c, -260, 1000, 420, t, 1.0, corona=1.0)
    k = smooth(seg(t, S[4] + 0.1, T_SIX + 1.2))
    px = lerp(1250, 560, k); py = lerp(560, 1000, k) - 80 * math.sin(math.pi * k)
    # trail
    tr = skia.Path(); tr.moveTo(1250, 560); tr.quadTo(900, 680, px, py)
    stroke(c, tr, WHITE, 3, 0.5, 0.4, dash=[12, 12], phase=-t * 60)
    probe(c, px, py, 1.1, t, 1.0)
    if t >= T_PROBE:
        text(c, "NASA PROBE, DEC 24 2024", W / 2, 1460, 48, WHITE, seg(t, T_PROBE, T_PROBE + 0.3))
    if t >= T_SIX - 0.1:
        b = seg(t, T_SIX - 0.1, T_SIX + 0.3)
        dim_arrow(c, 170, px - 50, 1000 + 260, "6.1 MILLION km", GOLD, b, px=56)
        text(c, "FROM THE SURFACE", W / 2, 1600, 40, DIM, b, wt_="ExtraBold")
    cap(c, "WE FLEW THROUGH IT", t, S[4], S[5] - 0.08, 330, 86, WHITE)


def sc_payoff(c, t):
    stage(c, t, ground=False)
    z = 1.0 + 0.12 * seg(t, S[5], S[6] + 1)
    with cam(c, z, W / 2, 1000, 0, t):
        sun_disc(c, W / 2, 1000, 230, t, 1.0, corona=1.0)
        ang = t * 0.9
        probe(c, W / 2 + math.cos(ang) * 420, 1000 + math.sin(ang) * 420, 0.5, t, 1.0, ang=math.degrees(ang) + 180)
    if t >= T_SOLVE:
        text(c, "STILL A MYSTERY", W / 2, 1520, 64, COR, seg(t, T_SOLVE, T_SOLVE + 0.3))
    if t >= T_TOUCH:
        text(c, "BUT WE'VE TOUCHED THE SUN", W / 2, 1610, 48, GOLD, seg(t, T_TOUCH, T_TOUCH + 0.3))
    cap(c, "WE TOUCHED THE SUN", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_camp), (S[2] - 0.04, sc_graph), (S[3] - 0.04, sc_suspects),
          (S[4] - 0.04, sc_probe), (S[5] - 0.04, sc_payoff)]


def cues():
    return sorted([(0.02, "open"), (T_HUND, "ding"), (S[1] - 0.04, "cut"), (T_HOT, "no"), (S[2] - 0.04, "cut"),
                   (T_ONE, "land"), (S[3] - 0.04, "cut"), (T_SNAP, "drop"), (S[4] - 0.04, "cut"), (T_SIX, "ding"),
                   (S[5] - 0.04, "cut"), (T_TOUCH, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "F"), (S[5], END + 1, "Am")],
    riser=(T_ONE - 0.8, T_ONE + 0.1), hush=(T_TOUCH - 0.1, T_TOUCH + 0.5),
    sheet=[0.0, T_HUND + 0.6, T_HOT + 0.6, T_FIVE + 0.5, T_THREE + 0.6, T_SNAP + 0.4, T_WAVE + 0.8, T_SIX + 0.8, T_TOUCH + 0.6])
