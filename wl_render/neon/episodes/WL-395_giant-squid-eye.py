# -*- coding: utf-8 -*-
"""WL-395 "Why Does the Giant Squid Have Eyes Bigger Than a Soccer Ball?" -- Apr 25 2027, A slot (R). Neon kit episode.

Spine: hook (a giant squid's eye is ~27 cm wide, wider than a soccer ball ~22 cm) -> yours ~2.4 cm (to scale) ->
biggest eye of any living animal, but why in the dark? -> the only light down there is living light; sperm whales
hunt squid -> a diving whale sets glowing plankton alight -> only a giant eye sees that faint glow from >120 m,
early enough to escape (Nilsson et al. 2012).
Title note: slate said "as big as a football"; sharpened to "bigger than a soccer ball" (football is ambiguous; a
size-5 ball is ~22 cm, the eye ~27 cm).
"""
SPEC = {
    "id": "WL-395", "slug": "giant-squid-eye",
    "title": "Why Does the Giant Squid Have Eyes Bigger Than a Soccer Ball? 👁️",
    "lines": ["A giant squid's eye can be 27 centimeters wide. That's bigger than a soccer ball.",
              "Your eye? About two and a half.",
              "It's the biggest eye of any animal alive. But why so big, in total darkness?",
              "Down there, the only light is living light. And sperm whales hunt these squid.",
              "When a whale dives, the tiny plankton around it flash and glow.",
              "A giant eye can spot that faint glow from over 120 meters away, in time to escape.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.32, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Giant and colossal squid eyes up to ~27 cm diameter, pupil ~9 cm: largest in the animal kingdom (Nilsson et al., Current Biology 22:683, 2012) - checked Dec 21 2026",
                "Human eyeball ~24 mm axial length (standard anatomy); size-5 soccer ball ~22 cm diameter (68-70 cm circumference)",
                "Model: giant eyes detect the bioluminescence a diving sperm whale stirs up in plankton at distances beyond ~120 m, giving time to flee (Nilsson et al. 2012)"],
    "next_tease": "WHAT IF A VOLCANO GREW IN YOUR BACKYARD?",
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


T_27 = CW("27", S[0], S[0] + 1.6)
T_SOC = CW("soccer", S[0], S[0] + 4.4)
T_HALF = CW("half", S[1], S[1] + 1.2)
T_BIG = CW("biggest", S[2], S[2] + 0.5)
T_WHY = CW("why", S[2], S[2] + 2.8)
T_DARK = CW("darkness", S[2], S[2] + 4.2)
T_LIVE = CW("living", S[3], S[3] + 1.6)
T_SPERM = CW("sperm", S[3], S[3] + 2.6)
T_DIVE = CW("dives", S[4], S[4] + 0.8)
T_FLASH = CW("flash", S[4], S[4] + 2.6)
T_SPOT = CW("spot", S[5], S[5] + 0.8)
T_120 = CW("120", S[5], S[5] + 2.2)
T_ESC = CW("escape", S[5], S[5] + 5.0)

SEA = (70, 150, 230)
EYE = (150, 215, 255)
GLOWP = (90, 255, 210)
SQUID = (255, 120, 110)
_PL = np.random.RandomState(11).rand(140, 3)


def deep(c, t, light=1.0):
    """deep-sea stage: dark blue water, slow drifting motes (no ground)"""
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col((6, 20, 46)), col((1, 3, 10))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    glow_blob(c, W / 2, 500, 900, (30, 70, 140), 0.22 * light)
    for x, y, s in _PL[:60]:
        xx = (x * W + t * 8 * (0.3 + s)) % W; yy = (y * H - t * 14 * (0.2 + s)) % H
        c.drawCircle(xx, yy, 1.4 + 2 * s, skia.Paint(AntiAlias=True, Color=col((120, 170, 230), 0.35 * light)))


def big_eye(c, x, y, r, t, a=1.0):
    """the squid's eye, front view: silver rim, blue iris, huge round pupil with two glints"""
    if a <= 0.003: return
    glow_blob(c, x, y, r * 1.9, EYE, 0.22 * a)
    fill(c, circle(x, y, r), (40, 80, 130), 0.55 * a)
    fill(c, circle(x, y, r * 0.78), (70, 130, 200), 0.45 * a)
    for k in range(24):                                              # iris fibres
        ang = k / 24 * 2 * math.pi + t * 0.08
        stroke(c, line((x + math.cos(ang) * r * 0.40, y + math.sin(ang) * r * 0.40),
                       (x + math.cos(ang) * r * 0.74, y + math.sin(ang) * r * 0.74)), EYE, max(1.5, r * 0.012), 0.35 * a, 0.3)
    pr = r * 0.36 * (1 + 0.04 * math.sin(t * 1.7))
    fill(c, circle(x, y, pr), (2, 6, 14), a)
    stroke(c, circle(x, y, pr), EYE, max(2, r * 0.016), 0.8 * a, 0.6)
    fill(c, circle(x - pr * 0.38, y - pr * 0.42, pr * 0.16), WHITE, 0.9 * a)
    fill(c, circle(x + pr * 0.30, y + pr * 0.30, pr * 0.07), WHITE, 0.7 * a)
    stroke(c, circle(x, y, r), EYE, max(3, r * 0.03), a, 1.0)


def soccer(c, x, y, r, a=1.0, rot=0.0, color=CYAN):
    """a soccer ball: outline, central pentagon, seams to five half-hidden pentagons at the rim"""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.rotate(rot)
    fill(c, circle(0, 0, r), color, 0.10 * a)
    pr = r * 0.30
    pts = [(math.cos(math.radians(-90 + 72 * i)) * pr, math.sin(math.radians(-90 + 72 * i)) * pr) for i in range(5)]
    fill(c, poly(*pts), color, 0.55 * a)
    p = skia.Path()
    for i, (px, py) in enumerate(pts):
        ang = math.atan2(py, px); q = (math.cos(ang) * r * 0.62, math.sin(ang) * r * 0.62)
        p.moveTo(px, py); p.lineTo(*q)
        # a rim pentagon around q (only partly inside the ball)
        rp = r * 0.22
        pp = [(q[0] + math.cos(ang + math.radians(36 + 72 * j)) * rp, q[1] + math.sin(ang + math.radians(36 + 72 * j)) * rp) for j in range(5)]
        fill(c, poly(*pp), color, 0.40 * a)
    c.save(); c.clipPath(circle(0, 0, r), doAntiAlias=True)
    stroke(c, p, color, max(2, r * 0.02), 0.8 * a, 0.4)
    c.restore()
    stroke(c, circle(0, 0, r), color, max(3, r * 0.025), a, 1.0)
    c.restore()


def squid(c, x, y, s, t, a=1.0, eye_glow=1.0, jet=0.0):
    """giant squid side view, mantle to the right, arms trailing left; (x, y) = the eye"""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.scale(s, s)
    pulse = 1 + 0.05 * math.sin(t * 3.0) - 0.10 * jet
    m = skia.Path()                                                  # mantle (a long torpedo)
    m.moveTo(40, -48 * pulse); m.cubicTo(200, -70 * pulse, 360, -48, 470, 0)
    m.cubicTo(360, 48, 200, 70 * pulse, 40, 48 * pulse); m.close()
    fin = poly((370, -30), (430, -95), (480, 0), (430, 95), (370, 30))
    head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(-60, -46, 60, 46))
    for p_, k in ((m, 0.22), (fin, 0.30), (head, 0.26)):
        fill(c, p_, SQUID, k * a); stroke(c, p_, SQUID, 4 / s, a, 0.7)
    for i in range(8):                                               # eight arms, waving
        yy = -34 + i * 9.7; L_ = 240 + 25 * math.sin(i * 1.7)
        p = skia.Path(); p.moveTo(-50, yy)
        ph = t * 3.0 + i * 0.8
        p.cubicTo(-120, yy + 18 * math.sin(ph), -180, yy * 1.6 + 18 * math.cos(ph), -50 - L_, yy * 2.2 + 24 * math.sin(ph + 1))
        stroke(c, p, SQUID, (9 - i % 3) / s, a, 0.6)
    for sgn in (-1, 1):                                              # two long feeding tentacles with clubs
        ph = t * 2.4 + sgn
        p = skia.Path(); p.moveTo(-50, sgn * 6)
        ex, ey = -560, sgn * (40 + 30 * math.sin(ph))
        p.cubicTo(-220, sgn * 30 + 30 * math.sin(ph), -380, sgn * 10 - 30 * math.cos(ph), ex, ey)
        stroke(c, p, SQUID, 4 / s, a, 0.6)
        club = skia.Path(); club.addOval(skia.Rect.MakeLTRB(ex - 50, ey - 11, ex + 6, ey + 11))
        fill(c, club, SQUID, 0.5 * a)
    c.restore()
    big_eye(c, x, y - 4 * s, 30 * s, t, a * eye_glow)


def sperm_whale(c, x, y, s, t, a=1.0, color=(170, 190, 230)):
    """sperm whale side view, square head to the left; (x, y) = body centre"""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = math.sin(t * 2.0) * 10
    p = skia.Path()
    p.moveTo(-300, -30); p.quadTo(-300, -72, -255, -74); p.lineTo(-60, -74)
    p.cubicTo(60, -72, 190, -44, 290, -14)
    p.quadTo(320, -10, 336, -10 + sw * 0.4); p.quadTo(370, -22 + sw, 400, -50 + sw)
    p.quadTo(384, -4 + sw, 336, 8 + sw * 0.4); p.quadTo(320, 10, 290, 12)
    p.cubicTo(180, 40, 20, 62, -110, 56)
    p.lineTo(-250, 44); p.quadTo(-300, 40, -300, -30); p.close()
    fill(c, p, color, 0.24 * a); stroke(c, p, color, 4 / s, a, 0.7)
    stroke(c, line((-262, 40), (-120, 56)), color, 3 / s, 0.7 * a, 0.3)            # narrow lower jaw
    fill(c, poly((150, -46), (185, -62), (200, -40)), color, 0.6 * a)                 # low dorsal hump
    fill(c, circle(-110, 6, 6), WHITE, a)
    c.restore()


def plankton(c, t, lit=None, a=1.0):
    """drifting plankton specks; lit(x, y) -> 0..1 makes them flash"""
    for i, (x, y, s) in enumerate(_PL):
        xx = (x * W + 20 * math.sin(t * 0.4 + i)) % W; yy = 520 + y * 1300
        k = lit(xx, yy) if lit else 0.0
        if k > 0.02:
            glow_blob(c, xx, yy, 40 + 30 * s, GLOWP, 0.35 * k * a)
        c.drawCircle(xx, yy, 2.5 + 3 * s + 4 * k, skia.Paint(AntiAlias=True, Color=col(lerp_c((90, 120, 170), GLOWP, k), (0.45 + 0.55 * k) * a)))


def lerp_c(p, q, k): return tuple(p[i] + (q[i] - p[i]) * clamp(k) for i in range(3))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    deep(c, t)
    z = 1.0 + 0.04 * t
    ex, ey = W / 2, 900
    with cam(c, z, W / 2, 900, 0, t):
        big_eye(c, ex, ey, 270, t)
        if t >= T_27 - 0.1:
            dim_arrow(c, ex - 270, ex + 270, 1250, "27 CM", GOLD, seg(t, T_27 - 0.1, T_27 + 0.4), 60)
        if t >= T_SOC - 0.2:
            k = eout(seg(t, T_SOC - 0.2, T_SOC + 0.4))
            soccer(c, lerp(1400, ex, k), ey, 220, 0.9, -t * 20 * (1 - k))
    if t >= T_SOC:
        text(c, "SOCCER BALL: ONLY 22 CM", W / 2, 1590, 46, CYAN, seg(t, T_SOC + 0.2, T_SOC + 0.5), wt_="ExtraBold")
    cap(c, "AN EYE 27 CM WIDE", t, -1.0, S[1] - 0.06, 320, 92, WHITE)


def sc_scale(c, t):
    """the pull-back: start on YOUR eye, rush out to the giant one (all drawn at 20 px per cm)"""
    deep(c, t)
    hx, hy = 840, 1380
    k = smooth(seg(t, S[1] + 0.1, T_HALF + 0.35))
    z = lerp(5.5, 1.0, k); fx = lerp(hx, W / 2, k); fy = lerp(hy, 960, k)
    with cam(c, z, fx, fy, punch(t, T_HALF + 0.35, 8), t):
        big_eye(c, 540, 760, 216, t)
        soccer(c, 380, 1290, 176, 1.0, t * 6)
        fill(c, circle(hx, hy, 19), WHITE, 0.9); stroke(c, circle(hx, hy, 19), (140, 120, 90), 3, 1, 0.4)
        fill(c, circle(hx, hy, 8), (90, 150, 90), 1.0); fill(c, circle(hx, hy, 4), (5, 5, 10), 1.0)
    la = seg(t, T_HALF + 0.25, T_HALF + 0.55)
    text(c, "SQUID: 27 CM", 540, 1020, 44, EYE, la, wt_="ExtraBold")
    text(c, "BALL: 22 CM", 380, 1520, 40, CYAN, la, wt_="ExtraBold")
    text(c, "YOURS: 2.4 CM", hx, hy + 70, 40, WHITE, la, wt_="ExtraBold")
    text(c, "ALL TO SCALE", W / 2, 1700, 40, DIM, la, wt_="ExtraBold")
    cap(c, "YOURS: 2.4 CM", t, S[1], S[2] - 0.06, 320, 92, GOLD)


def sc_record(c, t):
    dark = seg(t, T_DARK - 0.1, T_DARK + 0.5)
    deep(c, t, 1 - 0.8 * dark)
    x = 560 + 30 * math.sin(t * 0.7)
    squid(c, x - 160, 1000, 1.05, t, 1 - 0.75 * dark, 1.0)
    if t >= T_BIG:
        ring(c, x - 160, 996, t, T_BIG + 0.05, 120, EYE, 0.6)
        text(c, "BIGGEST EYE OF ANY ANIMAL", W / 2, 1320, 52, GOLD, seg(t, T_BIG, T_BIG + 0.3) * (1 - dark * 0.6))
    if t >= T_WHY:
        qmark(c, W / 2, 1560, 180, t, seg(t, T_WHY, T_WHY + 0.3), GOLD)
    cap(c, "RECORD EYES", t, S[2], T_WHY - 0.05, 320, 104, WHITE)
    cap(c, "WHY, IN THE DARK?", t, T_WHY, S[3] - 0.06, 320, 92, GOLD)


def sc_hunt(c, t):
    deep(c, t, 0.35)
    plankton(c, t, lambda x, y: 0.25 + 0.25 * math.sin(t * 3 + x * 0.05) if (x + y) % 7 < 1.2 else 0.0)
    k = seg(t, T_SPERM - 0.3, S[4] + 0.2)
    sperm_whale(c, lerp(1500, 760, eout(k)), 900, 1.15, t, seg(t, T_SPERM - 0.3, T_SPERM + 0.2))
    squid(c, 190, 1420, 0.42, t, 0.9)
    if t >= T_LIVE:
        text(c, "THE ONLY LIGHT: LIVING LIGHT", W / 2, 1640, 46, GLOWP, seg(t, T_LIVE, T_LIVE + 0.3))
    if t >= T_SPERM:
        text(c, "SPERM WHALE: SQUID HUNTER", 760, 720, 40, (170, 190, 230), seg(t, T_SPERM + 0.2, T_SPERM + 0.5), wt_="ExtraBold")
    cap(c, "LIVING LIGHT", t, S[3], T_SPERM - 0.05, 320, 104, GLOWP)
    cap(c, "THE HUNTER", t, T_SPERM, S[4] - 0.06, 320, 104, WHITE)


def _whale_pos(t):
    k = seg(t, S[4] - 0.1, S[5] + 1.5)
    return lerp(840, 600, k), lerp(760, 1180, smooth(k))


def _lit(t):
    wx, wy = _whale_pos(t)
    on = seg(t, T_FLASH - 0.4, T_FLASH + 0.2)
    def f(x, y):
        d = math.hypot((x - wx) / 1.6, y - wy)
        return on * clamp(1.2 - d / 330) * (0.75 + 0.25 * math.sin(t * 9 + x))
    return f


def sc_glow(c, t):
    deep(c, t, 0.25)
    plankton(c, t, _lit(t))
    wx, wy = _whale_pos(t)
    with cam(c, 1.0 + 0.03 * (t - S[4]), W / 2, H / 2, 0, t, rot=0):
        c.save(); c.translate(wx, wy); c.rotate(14 * seg(t, S[4], T_DIVE + 0.5)); c.translate(-wx, -wy)
        sperm_whale(c, wx, wy, 1.0, t, 0.9)
        c.restore()
    if t >= T_FLASH:
        text(c, "PLANKTON LIGHT UP", W / 2, 1640, 54, GLOWP, seg(t, T_FLASH, T_FLASH + 0.3))
    cap(c, "A WHALE DIVES...", t, S[4], T_FLASH - 0.05, 320, 96, WHITE)
    cap(c, "...AND THE SEA GLOWS", t, T_FLASH, S[5] - 0.06, 320, 84, GLOWP)


def sc_escape(c, t):
    deep(c, t, 0.25)
    plankton(c, t, _lit(S[5] - 0.1))
    with cam(c, 0.82, W / 2, H / 2 + 60, 0, t):
        sperm_whale(c, 840, 760, 0.55, t, 0.6)
        glow_blob(c, 840, 760, 300, GLOWP, 0.25)
        jk = ein(seg(t, T_ESC - 0.1, T_ESC + 1.2))
        sx = 260 - 900 * jk
        # squid faces the glow: flip so its eye looks right, then it jets away mantle-first (to the left)
        c.save(); c.translate(sx, 1380); c.scale(-1, 1); c.translate(-sx, -1380)
        squid(c, sx, 1380, 0.42, t, 1.0, 1.0, jk)
        c.restore()
        if t >= T_SPOT:
            k = seg(t, T_SPOT, T_SPOT + 0.5)
            stroke(c, line((300, 1340), (300 + 480 * eout(k), 1340 - 520 * eout(k))), GOLD, 5, 0.9, 0.9, dash=[18, 14], phase=-t * 80)
        if t >= T_120:
            text(c, "OVER 120 M", 800, 1240, 64, GOLD, seg(t, T_120, T_120 + 0.3))
    if t >= T_ESC:
        text(c, "SEEN IN TIME", W / 2, 1640, 60, WHITE, seg(t, T_ESC, T_ESC + 0.3))
    cap(c, "SPOTTED FROM 120 M", t, S[5], S[6] - 0.06, 320, 84, GOLD)


def sc_follow(c, t):
    deep(c, t)
    big_eye(c, W / 2, 950, 300, t)
    for k in range(3):
        ring(c, W / 2, 950, t, S[6] + 0.1 + 0.35 * k, 420, EYE, 0.9)
    cap(c, "BUILT TO SEE IN THE DARK", t, S[6], END, 320, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_scale), (S[2] - 0.04, sc_record), (S[3] - 0.04, sc_hunt),
          (S[4] - 0.04, sc_glow), (S[5] - 0.04, sc_escape), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_27, "ding"), (T_SOC, "pick"), (S[1] - 0.04, "cut"), (T_HALF + 0.35, "land"),
                   (S[2] - 0.04, "cut"), (T_BIG, "ding"), (T_WHY, "ask"), (S[3] - 0.04, "cut"), (T_SPERM, "drop"),
                   (S[4] - 0.04, "cut"), (T_FLASH, "ding2"), (S[5] - 0.04, "cut"), (T_120, "ding"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Em"), (S[5], S[6], "G"), (S[6], END + 1, "Am")],
    riser=(T_SPOT - 0.3, T_120 + 0.1), hush=(T_DARK - 0.1, T_DARK + 0.6),
    sheet=[0.0, T_27 + 0.5, T_SOC + 0.6, S[1] + 0.3, T_HALF + 0.6, T_BIG + 0.6, T_DARK + 0.6, T_LIVE + 0.5, T_SPERM + 0.8,
           T_DIVE + 0.4, T_FLASH + 0.6, T_SPOT + 0.4, T_120 + 0.6, T_ESC + 0.8, S[6] + 0.6])
