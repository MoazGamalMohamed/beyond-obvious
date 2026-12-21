# -*- coding: utf-8 -*-
"""WL-351 "How Does This Beetle Fire Boiling Spray?" -- Apr 3 2027, A slot. Neon kit episode.

Spine: hook (a beetle fires ~100 C spray from its rear) -> two chambers: hydroquinone + hydrogen peroxide reservoir ->
squeezed into the reaction chamber with enzymes (catalase, peroxidase) -> heat + gas burst -> ~500 pulses a second,
which may help protect the beetle from its own heat (Arndt et al. 2015) -> aims it, even over its back (Eisner) ->
toads that swallow one often vomit it up alive (Sugiura & Sato 2018: 43% of toads did).
"""
SPEC = {
    "id": "WL-351", "slug": "bombardier-beetle",
    "title": "How Does This Beetle Fire Boiling Spray? 🪲",
    "lines": ["This beetle fires a spray at one hundred degrees Celsius, straight out of its rear end.",
              "Inside it are two chambers. One stores hydroquinone and hydrogen peroxide.",
              "Squeeze them into the second chamber, full of enzymes, and they burst into heat and gas.",
              "It fires about five hundred pulses every second, which may stop it from burning itself.",
              "And it can swing its tip to aim, even over its own back.",
              "Toads that swallow one often throw it back up, still alive.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.32, 0.32, 0.32],
    "speed": 1.04,
    "sources": ['Bombardier beetles (Brachinus): spray at ~100 C (Aneshansley, Eisner et al. 1969 Science)',
                'Reservoir: hydroquinones + hydrogen peroxide; reaction chamber: catalases + peroxidases -> p-benzoquinone, heat, oxygen (Eisner; Arndt et al. 2015 Science)',
                'Pulsed spray ~500 pulses/s (Dean et al. 1990 Science); pulsing may protect tissues from heat (Arndt et al. 2015)',
                'Abdomen tip rotates to aim in many directions incl. over the back (Eisner & Aneshansley 1999 PNAS)',
                'Sugiura & Sato 2018 Biology Letters: 43% of toads vomited swallowed Brachinus beetles, all alive'],
    "next_tease": "WHAT IF YOU THREW A BALL ON A TINY MOON?",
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


T_100 = CW("100", S[0], S[0] + 1.6)
T_REAR = CW("rear", S[0], S[0] + 4.3)
T_TWO = CW("two", S[1], S[1] + 0.7)
T_HYDRO = CW("hydroquinone", S[1], S[1] + 2.5)
T_SQ = CW("squeeze", S[2], S[2] + 0.2)
T_ENZ = CW("enzymes", S[2], S[2] + 2.3)
T_BURST = CW("burst", S[2], S[2] + 3.7)
T_500 = CW("500", S[3], S[3] + 0.8)
T_BURN = CW("burning", S[3], S[3] + 4.5)
T_SWING = CW("swing", S[4], S[4] + 0.3)
T_OVER = CW("over", S[4], S[4] + 2.1)
T_TOAD = CW("toads", S[5], S[5] - 0.6)
T_THROW = CW("throw", S[5], S[5] + 1.4)
T_ALIVE = CW("alive", S[5], S[5] + 2.9)

SHELL = (90, 230, 255)
HOT = (255, 120, 190)
CHEM = (255, 210, 90)
TOAD = (150, 220, 110)


def beetle(c, x, y, s, t, a=1.0, rot=0.0, tip=0.0, xray=0.0):
    """ground beetle, top view, head pointing up (-y); tip = abdomen-tip angle (deg); returns the nozzle point"""
    if a <= 0.003: return (x, y)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    lw = 5 / s
    leg_t = math.sin(t * 9) * 4
    for side in (-1, 1):                                  # six jointed legs
        for j, (ay, ex, ey) in enumerate(((-70, 120, -130), (-20, 140, 10), (40, 130, 150))):
            kx = side * 70; ky = ay
            mx, my = side * (ex * 0.65), ay + (ey - ay) * 0.35 + leg_t * (1 if j % 2 else -1)
            stroke(c, line((side * 30, ay), (mx, my), (side * ex, ey + leg_t)), SHELL, lw * 0.9, a, 0.5)
    for side in (-1, 1):                                  # antennae
        p = skia.Path(); p.moveTo(side * 14, -150); p.cubicTo(side * 30, -210, side * 70, -230, side * 90, -290)
        stroke(c, p, SHELL, lw * 0.8, a * (1 - xray), 0.4)
    head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(-34, -175, 34, -118)); fill(c, head, (20, 40, 60), a); stroke(c, head, SHELL, lw, a, 0.7)
    pron = skia.Path(); pron.addRoundRect(skia.Rect.MakeLTRB(-60, -125, 60, -60), 30, 30)
    fill(c, pron, (20, 40, 60), a); stroke(c, pron, SHELL, lw, a, 0.7)
    ely = skia.Path(); ely.moveTo(-70, -55); ely.cubicTo(-95, 40, -75, 150, 0, 175); ely.cubicTo(75, 150, 95, 40, 70, -55); ely.close()
    fill(c, ely, (20, 40, 60), a * (1 - 0.6 * xray)); stroke(c, ely, SHELL, lw, a, 0.8)
    stroke(c, line((0, -55), (0, 172)), SHELL, lw * 0.7, a * (1 - xray), 0.4)
    for gx in (-38, 38):
        stroke(c, line((gx, -40), (gx * 0.9, 120)), SHELL, lw * 0.5, 0.4 * a * (1 - xray), 0.0, core=False)
    c.save(); c.translate(0, 172); c.rotate(tip)
    nz = poly((-12, -4), (12, -4), (6, 26), (-6, 26)); fill(c, nz, HOT, a); stroke(c, nz, HOT, lw * 0.6, a, 0.6)
    m = c.getTotalMatrix()
    c.restore()
    c.restore()
    pt = m.mapXY(0, 30)
    return (pt.x(), pt.y())


def spray(c, x0, y0, ang, t, a=1.0, L=420, pulses=True):
    """a pulsed boiling jet from (x0, y0) toward ang (deg)"""
    if a <= 0.003: return
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    glow_blob(c, x0 + ca * L * 0.4, y0 + sa * L * 0.4, L * 0.55, HOT, 0.22 * a)
    for i in range(44):
        k = ((i / 44.0) + t * 2.4) % 1.0
        d = k * L; w = 6 + 26 * k
        on = 1.0 if not pulses or int(k * 13) % 2 == 0 else 0.35
        px, py = x0 + ca * d - sa * math.sin(i * 7) * w * 0.4, y0 + sa * d + ca * math.sin(i * 7) * w * 0.4
        fill(c, circle(px, py, 7 + 14 * k), WHITE if k < 0.25 else HOT, a * on * (1 - k * 0.7))


def hookcap(c, t, l1, l2, t1, c2=HOT, px=86):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def thermo(c, x, y, k, a=1.0):
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - 22, y - 300, x + 22, y), 22, 22)
    stroke(c, tube, WHITE, 5, a, 0.5); stroke(c, circle(x, y + 30, 44), WHITE, 5, a, 0.5)
    fill(c, circle(x, y + 30, 34), HOT, a)
    fill(c, poly((x - 12, y), (x + 12, y), (x + 12, y - 280 * k), (x - 12, y - 280 * k)), HOT, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    sh = punch(t, T_REAR, 8)
    with cam(c, 1.0, W / 2, H / 2, sh, t):
        nz = beetle(c, 420, 900, 1.3, t, 1.0, rot=0, tip=-18)
        spray(c, nz[0], nz[1], 62, t, 1.0, 560)
    thermo(c, 900, 1100, seg(t, T_100 - 0.6, T_100 + 0.4), 1.0)
    if t >= T_100:
        text(c, "100 °C", 880, 690, 84, HOT, seg(t, T_100, T_100 + 0.3))
    hookcap(c, t, "THIS BEETLE FIRES", "BOILING SPRAY", S[1] - 0.1)


def chambers(c, t, cx, cy, s, fill_k=0.0, flash=0.0, a=1.0):
    """X-ray of the abdomen: reservoir (left/top) -> valve -> reaction chamber -> nozzle"""
    rx, ry = cx - 170 * s, cy - 120 * s
    res = skia.Path(); res.addOval(skia.Rect.MakeLTRB(rx - 150 * s, ry - 120 * s, rx + 150 * s, ry + 120 * s))
    fill(c, res, CHEM, 0.30 * a * (1 - 0.6 * fill_k)); stroke(c, res, CHEM, 6, a, 0.8)
    for i in range(14):
        ang = i * 2.4 + t * 0.6; rr = (i % 5) / 5 * 110 * s
        fill(c, circle(rx + math.cos(ang) * rr, ry + math.sin(ang) * rr * 0.8, 6 * s), CHEM, 0.8 * a)
    vx, vy = cx + 10 * s, cy + 40 * s
    stroke(c, line((rx + 100 * s, ry + 90 * s), (vx - 30 * s, vy - 20 * s)), CHEM, 10 * s, a, 0.6)
    ch = skia.Path(); ch.addOval(skia.Rect.MakeLTRB(vx - 20 * s, vy - 70 * s, vx + 150 * s, vy + 80 * s))
    fill(c, ch, SHELL, 0.18 * a); fill(c, ch, HOT, 0.75 * flash * a); stroke(c, ch, SHELL, 6, a, 0.8)
    for i in range(9):
        ang = i * 0.7 + t * 2; rr = 40 * s
        fill(c, circle(vx + 65 * s + math.cos(ang) * rr, vy + math.sin(ang) * rr, 5 * s), SHELL, 0.8 * a)
    k = fill_k
    if 0 < k < 1:
        for i in range(6):
            u = (i / 6 + t * 1.5) % 1.0
            px = lerp(rx + 100 * s, vx + 40 * s, u); py = lerp(ry + 90 * s, vy, u)
            fill(c, circle(px, py, 9 * s), CHEM, a)
    nx, ny = vx + 150 * s, vy + 10 * s
    stroke(c, line((vx + 140 * s, vy), (nx + 80 * s, ny + 50 * s)), HOT, 14 * s, a, 0.8)
    return (rx, ry, vx + 65 * s, vy, nx + 80 * s, ny + 50 * s)


def sc_inside(c, t):
    stage(c, t, ground=False)
    # NEW: X-ray zoom: the beetle's shell fades and the camera pushes into the abdomen
    z = lerp(1.0, 1.3, smooth(seg(t, S[1], T_TWO + 0.4)))
    with cam(c, z, 540, 1150, 0, t):
        beetle(c, 470, 1060, 1.4, t, 0.3, rot=0, tip=0, xray=1.0)
    k = seg(t, T_TWO - 0.2, T_TWO + 0.2)
    if k > 0:
        rx, ry, vx, vy, nx, ny = chambers(c, t, 540, 1060, 1.0, 0.0, 0.0, k)
        text(c, "RESERVOIR", rx, ry - 160, 44, CHEM, k)
        text(c, "REACTION CHAMBER", vx + 40, vy + 130, 40, SHELL, k)
    if t >= T_HYDRO - 0.1:
        b = seg(t, T_HYDRO - 0.1, T_HYDRO + 0.2)
        text(c, "HYDROQUINONE", W / 2, 1480, 58, CHEM, b)
        text(c, "+ HYDROGEN PEROXIDE (H₂O₂)", W / 2, 1560, 44, CHEM, seg(t, T_HYDRO + 0.6, T_HYDRO + 0.9), wt_="ExtraBold")
    cap(c, "TWO CHAMBERS", t, S[1], S[2] - 0.08, 320, 96, WHITE)


def sc_burst(c, t):
    stage(c, t, ground=False)
    fk = seg(t, T_SQ, T_BURST)
    fl = seg(t, T_BURST - 0.1, T_BURST + 0.1) * (0.6 + 0.4 * math.sin(t * 40) ** 2)
    sh = punch(t, T_BURST, 14)
    with cam(c, 1.0, W / 2, H / 2, sh, t):
        rx, ry, vx, vy, nx, ny = chambers(c, t, 540, 1000, 1.0, fk if t < T_BURST else 0.999, fl)
        if t >= T_BURST:
            spray(c, nx, ny, 38, t, 1.0, 300)
            ring(c, vx, vy, t, T_BURST, 220, HOT)
    if t >= T_ENZ - 0.1:
        text(c, "ENZYMES", vx + 60, vy - 140, 50, SHELL, seg(t, T_ENZ - 0.1, T_ENZ + 0.2))
    if t >= T_BURST:
        text(c, "HEAT + GAS!", W / 2, 1480, 96, HOT, 1.0, 0.8 + 0.2 * back(seg(t, T_BURST, T_BURST + 0.3)))
    cap(c, "MIX = BOOM", t, S[2], S[3] - 0.08, 320, 104, WHITE)


def sc_pulse(c, t):
    stage(c, t, ground=False)
    # an oscilloscope of the jet: one sharp spike per pulse
    x0, x1, y = 90, 990, 1000
    a = seg(t, S[3], S[3] + 0.25)
    box = poly((x0 - 20, y - 220), (x1 + 20, y - 220), (x1 + 20, y + 120), (x0 - 20, y + 120))
    fill(c, box, (10, 30, 30), 0.6 * a); stroke(c, box, SHELL, 4, a, 0.4)
    p = skia.Path(); n = 200; sp = 18.0
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        ph = (i / sp + t * 6) % 1.0
        yy = y + 60 - 220 * math.exp(-((ph - 0.2) / 0.05) ** 2) * 0.9
        (p.moveTo if i == 0 else p.lineTo)(x, yy)
    stroke(c, p, HOT, 5, a, 1.0, trim=(0, max(0.004, seg(t, S[3], T_500 + 0.4))))
    text(c, "1 SECOND (SLOWED DOWN)", W / 2, y + 170, 34, DIM, a, wt_="ExtraBold")
    if t >= T_500 - 0.2:
        b = seg(t, T_500 - 0.2, T_500 + 0.2)
        text(c, "≈ 500", W / 2, 620, 150, HOT, b, 0.8 + 0.2 * back(b))
        text(c, "PULSES EVERY SECOND", W / 2, 730, 50, WHITE, b)
    if t >= T_BURN - 0.2:
        text(c, "MAY KEEP IT FROM", W / 2, 1400, 54, SHELL, seg(t, T_BURN - 0.2, T_BURN + 0.1))
        text(c, "COOKING ITSELF", W / 2, 1480, 54, SHELL, seg(t, T_BURN - 0.2, T_BURN + 0.1))
    cap(c, "A MACHINE GUN", t, S[3], S[4] - 0.08, 320, 96, WHITE)


def sc_aim(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_SWING, T_OVER + 0.5)
    tipang = lerp(-60, 150, smooth(k)) if t < T_OVER else lerp(60, 160, smooth(seg(t, T_OVER - 0.2, T_OVER + 0.5)))
    nz = beetle(c, 540, 1060, 1.1, t, 1.0, rot=0, tip=tipang * 0.6)
    ang = 90 + tipang                                    # jet direction in screen degrees
    if t > T_OVER - 0.2:
        ang = lerp(90 + 60, -60, smooth(seg(t, T_OVER - 0.2, T_OVER + 0.5)))
    spray(c, nz[0], nz[1], ang, t, 1.0, 380)
    if t >= T_OVER:
        text(c, "EVEN OVER ITS BACK", W / 2, 1640, 60, HOT, seg(t, T_OVER, T_OVER + 0.3))
    cap(c, "IT AIMS", t, S[4], S[5] - 0.08, 320, 112, WHITE)


def toad(c, x, y, s, t, a=1.0, mouth=0.0):
    """toad, side view facing left, feet at y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path()
    body.moveTo(-200, -60 - 30 * mouth)                  # upper jaw tip
    body.cubicTo(-150, -170, 40, -200, 170, -110)
    body.cubicTo(230, -70, 220, 0, 150, 0)
    body.lineTo(-120, 0)
    body.cubicTo(-170, 0, -200, -20, -200, -40 + 20 * mouth)
    body.close()
    fill(c, body, (40, 70, 40), a); stroke(c, body, TOAD, 5, a, 0.7)
    stroke(c, line((-200, -50), (-90, -40)), TOAD, 4, a, 0.3)  # mouth line
    eye = skia.Path(); eye.addOval(skia.Rect.MakeLTRB(-130, -175, -80, -130)); fill(c, eye, TOAD, a); fill(c, circle(-104, -152, 10), (20, 20, 20), a)
    for lx in (-110, 120):                                # legs
        stroke(c, line((lx, -20), (lx - 40, 0), (lx - 80, 0)), TOAD, 8, a, 0.5)
    for i in range(6):
        fill(c, circle(-20 + i * 40, -120 + (i % 2) * 20, 8), TOAD, 0.5 * a)
    c.restore()


def sc_toad(c, t):
    stage(c, t, ground=True)
    gk = seg(t, T_THROW - 0.2, T_THROW + 0.2)
    toad(c, 640, G, 1.5, t, 1.0, mouth=gk)
    k = seg(t, T_THROW, T_ALIVE + 0.6)
    bx = lerp(330, 150, eout(k)); by = lerp(1150, G - 40, eout(k))
    if t >= T_THROW:
        beetle(c, bx, by, 0.32, t, 1.0, rot=-90 + 40 * (1 - eout(k)))
    if t >= T_ALIVE - 0.1:
        b = seg(t, T_ALIVE - 0.1, T_ALIVE + 0.2)
        text(c, "STILL ALIVE", W / 2, 800, 100, SHELL, b, 0.8 + 0.2 * back(b))
        text(c, "(43% OF TOADS IN ONE STUDY)", W / 2, 900, 38, DIM, b, wt_="ExtraBold")
    if t >= T_THROW:
        text(c, "BLEH!", 220, 1050, 60, TOAD, seg(t, T_THROW, T_THROW + 0.2) * (1 - seg(t, T_ALIVE, T_ALIVE + 0.3)))
    cap(c, "TOO HOT TO EAT", t, S[5], S[6] - 0.02, 320, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_inside), (S[2] - 0.04, sc_burst), (S[3] - 0.04, sc_pulse), (S[4] - 0.04, sc_aim),
          (S[5] - 0.04, sc_toad)]


def cues():
    return sorted([(0.02, "open"), (T_100, "ding"), (S[1] - 0.04, "cut"), (T_HYDRO, "pick"), (S[2] - 0.04, "cut"),
                   (T_BURST, "land"), (S[3] - 0.04, "cut"), (T_500, "ding"), (S[4] - 0.04, "cut"), (T_OVER, "ding2"),
                   (S[5] - 0.04, "cut"), (T_THROW, "drop"), (T_ALIVE, "ding"), (S[6], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Em"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_BURST - 0.8, T_BURST + 0.1), hush=(T_BURN - 0.1, T_BURN + 0.4),
    sheet=[0.0, T_100 + 0.5, T_REAR + 0.4, T_TWO + 0.6, T_HYDRO + 1.0, T_ENZ + 0.5, T_BURST + 0.4, T_500 + 0.6, T_BURN + 0.4,
           T_SWING + 0.5, T_OVER + 0.6, T_THROW + 0.5, T_ALIVE + 0.5])
