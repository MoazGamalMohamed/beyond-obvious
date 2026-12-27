# -*- coding: utf-8 -*-
"""WL-377 "How Does a Jellyfish See With 24 Eyes and No Brain?" -- Apr 16 2027, A slot (W). Neon kit episode.

Spine: hook (24 eyes, no brain) -> four clusters (rhopalia) of six eyes, some with real lenses -> a heavy crystal
keeps one eye in every cluster pointing straight up, however the body turns (gimbal demo) -> it looks up through the
surface at the trees on the shore -> if the mangrove canopy drifts out of view it swims back, where its food is ->
2023: these brainless jellyfish can even learn to dodge obstacles.
New for this episode: a gimbal reveal (the bell tumbles, the upper-lens eye stays locked upward) and a Snell's-window
cone through the water surface to the canopy.
Sources: Garm, O'Connor, Parkefelt & Nilsson 2011 (Current Biology) for the canopy steering; Nilsson et al. 2005
(Nature) for the lens eyes; Bielecki et al. 2023 (Current Biology) for learning. Species: Tripedalia cystophora.
"""
SPEC = {
    "id": "WL-377", "slug": "box-jellyfish-eyes",
    "title": "How Does a Jellyfish See With 24 Eyes and No Brain? 👁️",
    "lines": ["This little jellyfish has twenty four eyes, and no brain at all.",
              "The eyes hang in four clusters of six, and some have real lenses, like yours.",
              "A heavy crystal keeps one eye of each cluster looking straight up, no matter how the jellyfish turns.",
              "It peers up through the water's surface, at the trees along the shore.",
              "If the mangrove trees slip out of view, it swims back toward them, where its food gathers.",
              "In 2023, scientists found these brainless jellyfish can even learn to dodge obstacles.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.10,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ["Box jellyfish Tripedalia cystophora: 24 eyes in 4 rhopalia, 6 eyes each of 4 types incl. 2 lens eyes (Nilsson et al. 2005, Nature)",
                "Statolith (heavy crystal) weights each rhopalium so the upper lens eye always points up (Garm et al. 2011, Current Biology)",
                "Upper lens eyes view the mangrove canopy through the water surface; jellyfish steer to stay near the mangroves where copepod prey swarm (Garm et al. 2011)",
                "No centralised brain: a nerve ring + rhopalial neurons; associative learning to avoid obstacles (Bielecki et al. 2023, Current Biology)"],
    "next_tease": "WHAT IF YOU PLANTED A 32,000-YEAR-OLD SEED?",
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


T_24 = CW("24", S[0], S[0] + 1.4)
T_BRAIN = CW("brain", S[0], S[0] + 2.6)
T_FOUR = CW("four", S[1], S[1] + 1.0)
T_SIX = CW("six", S[1], S[1] + 1.8)
T_LENS = CW("lenses", S[1], S[1] + 3.0)
T_CRYS = CW("crystal", S[2], S[2] + 0.6)
T_UP = CW("up", S[2] + 1.0, S[2] + 3.0)
T_TURN = CW("turns", S[2], S[2] + 4.6)
T_SURF = CW("surface", S[3], S[3] + 1.6)
T_TREES = CW("trees", S[3], S[3] + 2.6)
T_SLIP = CW("slip", S[4], S[4] + 1.0)
T_BACK = CW("back", S[4], S[4] + 2.4)
T_FOOD = CW("food", S[4], S[4] + 3.6)
T_LEARN = CW("learn", S[5], S[5] + 3.0)
T_DODGE = CW("dodge", S[5], S[5] + 3.6)

JEL = (170, 140, 255)
AQ = (90, 230, 230)
SEA0 = (10, 40, 70)
MANG = (90, 200, 120)


def water_bg(c, t, surf=None):
    stage(c, t, ground=False)
    top = surf if surf is not None else 0
    sh = skia.GradientShader.MakeLinear([(0, top), (0, H)], [col((20, 70, 110), 0.7), col((3, 10, 30), 0.9)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, W, H), skia.Paint(Shader=sh))
    for i in range(14):                                       # drifting specks
        x = (i * 131 + t * 12) % W; y = (i * 337 + t * 20 * (1 + i % 3)) % (H - top) + top
        fill(c, circle(x, y, 2.5), AQ, 0.25)


def box_jelly(c, x, y, s, t, a=1.0, rot=0.0, eyes=1.0, gimbal=True, hi=-1):
    """cube-ish translucent bell with 4 corner tentacle bundles and 4 rhopalia (eye clusters) on the sides"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pulse = 1 + 0.05 * math.sin(t * 4)
    w, h = 150 * pulse, 170
    bell = skia.Path(); bell.moveTo(-w, 40); bell.cubicTo(-w, -h, w, -h, w, 40)
    bell.lineTo(w * 0.85, 60); bell.lineTo(-w * 0.85, 60); bell.close()
    fill(c, bell, JEL, 0.22 * a); stroke(c, bell, JEL, 5 / s, a, 0.9)
    stroke(c, line((-w * 0.35, -h * 0.55), (-w * 0.45, 40)), JEL, 3 / s, 0.4 * a, 0.3)
    stroke(c, line((w * 0.35, -h * 0.55), (w * 0.45, 40)), JEL, 3 / s, 0.4 * a, 0.3)
    for k, bx in enumerate((-w * 0.85, -w * 0.3, w * 0.3, w * 0.85)):   # tentacles
        for j in range(3):
            p = skia.Path(); p.moveTo(bx + (j - 1) * 8, 60)
            for i in range(1, 9):
                p.lineTo(bx + (j - 1) * 8 + 14 * math.sin(i * 0.8 + t * 2 + k + j), 60 + i * 42)
            stroke(c, p, JEL, 2.5 / s, 0.55 * a, 0.4)
    c.restore()
    # rhopalia: in a gimbal, the eye cluster's 'up' stays world-up
    for k, (rx, ry) in enumerate(((-110, -10), (-40, 10), (40, 10), (110, -10))):
        cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        px, py = x + (rx * cr - ry * sr) * s, y + (rx * sr + ry * cr) * s
        rr = 14 * s
        fill(c, circle(px, py, rr), AQ, (0.6 + 0.4 * (k == hi)) * eyes * a)
        stroke(c, circle(px, py, rr * (1.6 if k == hi else 1.2)), AQ, 3, eyes * a * (1.0 if k == hi else 0.5), 0.8)
        up = 0 if gimbal else rot
        ux, uy = math.sin(math.radians(up)), -math.cos(math.radians(up))
        stroke(c, line((px, py), (px + ux * rr * 1.8, py + uy * rr * 1.8)), WHITE, 3, eyes * a * 0.8, 0.5)


def sc_hook(c, t):
    water_bg(c, t)
    bob = 20 * math.sin(t * 1.3)
    box_jelly(c, W / 2, 760 + bob, 1.6, t, 1.0, 0, 1.0)
    text(c, "24 EYES", 300, 1500, 86, AQ, 1.0)
    text(c, "0 BRAINS", 790, 1500, 86, JEL, 1.0 if t < 0.3 else seg(t, T_BRAIN - 0.1, T_BRAIN + 0.2) * 0.4 + 0.6)
    text(c, "BOX JELLYFISH, ~1 cm", W / 2, 1610, 40, DIM, 1.0, wt_="ExtraBold")
    cap(c, "24 EYES. NO BRAIN.", t, -0.4, S[1] - 0.08, 330, 92, WHITE)


def rhopalium(c, x, y, s, t, a=1.0, k=1.0):
    """one eye cluster: a club on a stalk, 2 lens eyes (big + small), 2 pit eyes, 2 slit eyes, a crystal at the bottom"""
    c.save(); c.translate(x, y); c.scale(s, s)
    stroke(c, line((0, -260), (0, -120)), JEL, 10, a, 0.5)
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-110, -130, 110, 150))
    fill(c, body, (40, 50, 90), 0.8 * a); stroke(c, body, JEL, 5, a, 0.8)
    eyes = [(-0, -70, 34, "LENS"), (0, 40, 46, "LENS"), (-70, -20, 14, ""), (70, -20, 14, ""), (-62, 75, 10, ""), (62, 75, 10, "")]
    for i, (ex, ey, er, kind) in enumerate(eyes):
        ki = clamp(k * 6 - i)
        fill(c, circle(ex, ey, er), (10, 14, 24), ki * a)
        stroke(c, circle(ex, ey, er), AQ, 4, ki * a, 0.9)
        if kind:
            fill(c, circle(ex - er * 0.25, ey - er * 0.25, er * 0.4), AQ, 0.7 * ki * a)
    fill(c, circle(0, 128, 22), WHITE, a); stroke(c, circle(0, 128, 22), GOLD, 4, a, 0.8)   # statolith
    c.restore()


def sc_cluster(c, t):
    water_bg(c, t)
    # inset: whole jelly small at top-left with a highlighted cluster, plus the macro view
    box_jelly(c, 220, 640, 0.7, t, 1.0, 0, 1.0, hi=1)
    stroke(c, line((220 - 40 * 0.7, 640 + 7), (420, 760)), AQ, 3, 0.6, 0.3, dash=[8, 8])
    k = seg(t, T_SIX - 0.4, T_LENS)
    rhopalium(c, 640, 1060, 1.9, t, 1.0, k)
    if t >= T_FOUR - 0.1:
        text(c, "4 CLUSTERS × 6 EYES", W / 2, 1520, 64, AQ, seg(t, T_FOUR - 0.1, T_FOUR + 0.2))
    if t >= T_LENS - 0.2:
        text(c, "2 OF EACH 6 HAVE LENSES", W / 2, 1610, 44, WHITE, seg(t, T_LENS - 0.2, T_LENS + 0.1), wt_="ExtraBold")
    cap(c, "EYES IN CLUSTERS", t, S[1], S[2] - 0.08, 330, 90, WHITE)


def sc_gimbal(c, t):
    water_bg(c, t)
    rot = 55 * math.sin((t - S[2]) * 1.6) * seg(t, S[2] + 0.2, S[2] + 0.8)
    box_jelly(c, W / 2, 820, 1.6, t, 1.0, rot, 1.0)
    # world-up arrow
    a = seg(t, T_UP - 0.3, T_UP)
    stroke(c, line((W / 2, 520), (W / 2, 440)), GOLD, 7, a, 1.0)
    fill(c, poly((W / 2 - 22, 450), (W / 2 + 22, 450), (W / 2, 412)), GOLD, a)
    if t >= T_CRYS - 0.1:
        text(c, "A HEAVY CRYSTAL = A PLUMB WEIGHT", W / 2, 1620, 46, GOLD, seg(t, T_CRYS - 0.1, T_CRYS + 0.2), wt_="ExtraBold")
    if t >= T_TURN - 0.1:
        text(c, "THE BODY TURNS. THE EYE STAYS UP.", W / 2, 1720, 48, WHITE, seg(t, T_TURN - 0.1, T_TURN + 0.2))
    cap(c, "ALWAYS LOOKING UP", t, S[2], S[3] - 0.08, 330, 90, WHITE)


def mangrove(c, x, y, s, a=1.0):
    """a mangrove tree on arching stilt roots, canopy above the water line y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(5):
        p = skia.Path(); p.moveTo(0, -80); p.quadTo(-120 + i * 60, -60, -150 + i * 75, 120)
        stroke(c, p, (170, 130, 90), 6 / s, a, 0.3)
    stroke(c, line((0, -80), (0, -260)), (170, 130, 90), 10 / s, a, 0.3)
    for (dx, dy, r) in ((-80, -300, 90), (60, -320, 100), (0, -380, 90), (-130, -250, 60), (130, -260, 60)):
        fill(c, circle(dx, dy, r), MANG, 0.45 * a); stroke(c, circle(dx, dy, r), MANG, 4 / s, a, 0.6)
    c.restore()


def sc_window(c, t):
    surf = 960
    stage(c, t, ground=False)
    water_bg(c, t, surf)
    mangrove(c, 220, surf + 30, 1.0)
    mangrove(c, 860, surf + 30, 0.8)
    p = skia.Path()
    for i in range(61):
        x = -20 + (W + 40) * i / 60
        (p.moveTo if i == 0 else p.lineTo)(x, surf + 6 * math.sin(x / 50 + t * 2))
    stroke(c, p, AQ, 4, 0.9, 0.6)
    jx, jy = W / 2, 1380
    box_jelly(c, jx, jy, 0.8, t, 1.0, 0, 1.0)
    # Snell's window: a 97° cone up to the surface, bending out to the trees
    k = seg(t, S[3] + 0.2, T_TREES)
    hw = (jy - surf) * math.tan(math.radians(48.6)) * k
    cone = poly((jx, jy - 60), (jx - hw, surf), (jx + hw, surf))
    fill(c, cone, AQ, 0.10); stroke(c, line((jx, jy - 60), (jx - hw, surf)), AQ, 3, 0.8, 0.6); stroke(c, line((jx, jy - 60), (jx + hw, surf)), AQ, 3, 0.8, 0.6)
    if k >= 1:
        b = seg(t, T_TREES, T_TREES + 0.4)
        stroke(c, line((jx - hw, surf), (230, 640)), AQ, 3, b * 0.8, 0.6, dash=[10, 8])
        stroke(c, line((jx + hw, surf), (860, 700)), AQ, 3, b * 0.8, 0.6, dash=[10, 8])
    if t >= T_SURF - 0.1:
        text(c, "LOOKING UP THROUGH THE SURFACE", W / 2, 1770, 44, AQ, seg(t, T_SURF - 0.1, T_SURF + 0.2), wt_="ExtraBold")
    if t >= T_TREES - 0.1:
        text(c, "THE TREES ON THE SHORE", W / 2, 1845, 44, MANG, seg(t, T_TREES - 0.1, T_TREES + 0.2), wt_="ExtraBold")
    cap(c, "IT WATCHES THE TREES", t, S[3], S[4] - 0.08, 330, 84, WHITE)


def sc_steer(c, t):
    surf = 960
    water_bg(c, t, surf)
    # top-down feel: jelly drifts right (trees slide off-view), then swims back left
    drift = seg(t, S[4], T_SLIP + 0.4) - seg(t, T_BACK - 0.2, T_FOOD + 0.6)
    mx = 260
    mangrove(c, mx, surf + 30, 0.9)
    jx = lerp(520, 900, drift)
    box_jelly(c, jx, 1320, 0.7, t, 1.0, 10 * math.sin(t * 2), 1.0)
    view = clamp(1 - drift * 1.5)
    stroke(c, line((jx, 1280), (mx, 700)), MANG if view > 0.3 else RED, 4, 0.8, 0.8, dash=[10, 8])
    if drift > 0.6:
        text(c, "TREES OUT OF VIEW!", W / 2, 1600, 54, RED, seg(drift, 0.6, 0.8))
    if t >= T_FOOD - 0.1:
        a = seg(t, T_FOOD - 0.1, T_FOOD + 0.2)
        rs = np.random.RandomState(3)
        for i in range(40):
            fill(c, circle(mx - 40 + rs.uniform(-120, 300), 1100 + rs.uniform(0, 400) + 10 * math.sin(t * 3 + i), 4), GOLD, a * 0.8)
        text(c, "WHERE THE FOOD SWARMS", W / 2, 1700, 50, GOLD, a)
    cap(c, "STEERED BY THE TREES", t, S[4], S[5] - 0.08, 330, 84, WHITE)


def sc_learn(c, t):
    water_bg(c, t)
    # dark bars (obstacles); first try bumps, later tries curve away
    for bx in (300, 780):
        bar_ = poly((bx - 30, 600), (bx + 30, 600), (bx + 30, 1500), (bx - 30, 1500))
        fill(c, bar_, (30, 30, 40), 0.9); stroke(c, bar_, DIM, 4, 1.0, 0.3)
    k = seg(t, S[5] + 0.2, T_DODGE + 1.0)
    ok = t >= T_LEARN
    jx = W / 2 + (230 if not ok else 140) * math.sin(k * 6)
    if ok:
        jx = W / 2 + 130 * math.sin(k * 6)
    box_jelly(c, jx, 1050, 0.75, t, 1.0, 0, 1.0)
    if not ok and abs(jx - W / 2) > 200:
        ring(c, jx + (60 if jx > W / 2 else -60), 1050, t, t - 0.05, 60, RED, 0.3)
    text(c, "2023 STUDY", W / 2, 520, 50, DIM, seg(t, S[5], S[5] + 0.3), wt_="ExtraBold")
    if ok:
        text(c, "IT LEARNS", W / 2, 1640, 90, AQ, seg(t, T_LEARN, T_LEARN + 0.3))
        text(c, "...WITH NO BRAIN", W / 2, 1740, 54, JEL, seg(t, T_DODGE, T_DODGE + 0.3))
    cap(c, "NO BRAIN, STILL LEARNS", t, S[5], S[6] - 0.02, 330, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_cluster), (S[2] - 0.04, sc_gimbal), (S[3] - 0.04, sc_window),
          (S[4] - 0.04, sc_steer), (S[5] - 0.04, sc_learn)]


def cues():
    return sorted([(0.02, "open"), (T_BRAIN, "ding"), (S[1] - 0.04, "cut"), (T_LENS, "land"), (S[2] - 0.04, "cut"),
                   (T_TURN, "ding2"), (S[3] - 0.04, "cut"), (T_TREES, "land"), (S[4] - 0.04, "cut"), (T_BACK, "ding"),
                   (S[5] - 0.04, "cut"), (T_LEARN, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_TREES - 0.8, T_TREES + 0.1), hush=(T_LEARN - 0.1, T_LEARN + 0.5),
    sheet=[0.0, T_BRAIN + 0.6, T_LENS + 0.6, T_TURN + 0.5, T_TREES + 0.6, T_SLIP + 0.8, T_FOOD + 0.5, T_LEARN + 0.6, T_DODGE + 0.8])
