# -*- coding: utf-8 -*-
"""WL-314 "What If You Weighed the Whole Milky Way?" -- Mar 15 2027, B slot. Neon kit episode.

Spine: hook (our galaxy weighs about 1.5 trillion Suns, 1.5x10^12 solar masses) -> method (clock how fast distant
globular clusters orbit it, Gaia + Hubble) -> faster orbits mean more mass pulling -> add up every star and gas cloud
we can see: under a tenth of that (~6-9x10^10 solar masses) -> the rest is invisible: dark matter -> value (most of our
galaxy is made of something no one has ever seen). Sources: Watkins et al., ApJ 873, 118 (2019) (1.54x10^12 Msun within
~129,000 ly); Bland-Hawthorn & Gerhard, ARA&A (2016) (stellar + gas mass).
"""
SPEC = {
    "id": "WL-314", "slug": "galaxy-weight",
    "title": "What If You Weighed the Whole Milky Way?",
    "lines": [
        "Put our whole galaxy on a scale, and it weighs about one and a half trillion Suns.",
        "Astronomers weighed it by clocking how fast distant star clusters orbit around it.",
        "The faster they move, the more mass must be pulling on them.",
        "But add up every star and gas cloud we can see, and it's less than a tenth of that.",
        "The rest is invisible. We call it dark matter.",
        "So most of our galaxy is made of something no one has ever seen.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.94,
    "sources": [
        "Watkins et al., ApJ 873, 118 (2019): Milky Way mass ~1.5x10^12 solar masses within ~129,000 light-years, from Gaia + Hubble globular-cluster motions",
        "Stars + gas total ~6-9x10^10 solar masses (Bland-Hawthorn & Gerhard 2016): under a tenth of the total",
        "The remainder is attributed to dark matter, which has not been directly detected",
    ],
    "next_tease": "HOW CAN A BIRD SLEEP WHILE FLYING?",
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
T_SCALE = CW("scale", S[0], S[0] + 1.4)
T_TRIL = CW("trillion", S[0], S[0] + 3.6)
T_CLOCK = CW("clocking", S[1], S[1] + 1.6)
T_CLUST = CW("clusters", S[1], S[1] + 3.4)
T_FASTER = CW("faster", S[2], S[2] + 0.4)
T_PULL = CW("pulling", S[2], S[2] + 2.6)
T_ADD = CW("add", S[3], S[3] + 0.5)
T_TENTH = CW("tenth", S[3], S[3] + 4.0)
T_INVIS = CW("invisible", S[4], S[4] + 1.0)
T_DARK = CW("dark", S[4], S[4] + 2.6)
T_SEEN = CW("seen", S[5], S[5] + 4.0)

STARC = (200, 210, 255)
DMC = (170, 120, 255)


def galaxy(c, x, y, r, t, a=1.0, tilt=0.45):
    glow_blob(c, x, y, r * 0.5, (255, 220, 160), 0.45 * a)
    rs = np.random.RandomState(14)
    rot = t * 0.12
    for arm in range(2):
        for i in range(160):
            u = i / 160
            th = arm * math.pi + u * 4.2 + rot
            rr = r * (0.12 + 0.88 * u) + rs.uniform(-14, 14)
            px = x + math.cos(th) * rr + rs.uniform(-10, 10)
            py = y + math.sin(th) * rr * tilt + rs.uniform(-6, 6)
            sz = rs.uniform(1.5, 4.5) * (1.2 - u * 0.6)
            cc = STARC if rs.rand() > 0.25 else (255, 200, 150)
            c.drawCircle(px, py, sz, skia.Paint(AntiAlias=True, Color=col(cc, a * rs.uniform(0.5, 1.0))))
    c.drawOval(skia.Rect.MakeLTRB(x - r * 0.16, y - r * 0.16 * tilt * 1.4, x + r * 0.16, y + r * 0.16 * tilt * 1.4),
               skia.Paint(AntiAlias=True, Color=col((255, 235, 190), a)))


def gcluster(c, x, y, a=1.0, seed=1):
    rs = np.random.RandomState(seed)
    for i in range(14):
        c.drawCircle(x + rs.normal(0, 9), y + rs.normal(0, 9), 3, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))


def halo(c, x, y, r, t, a=1.0):
    pulse = 1 + 0.03 * math.sin(t * 2)
    glow_blob(c, x, y, r * pulse, DMC, 0.22 * a)
    stroke(c, circle(x, y, r * pulse), DMC, 5, a, 0.8, dash=[22, 16], phase=t * 30)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 960, punch(t, T_TRIL, 12, 0.35), t):
        galaxy(c, W / 2, 880, 400, t)
        # the scale pan under it
        stroke(c, line((180, 1180), (900, 1180)), WHITE, 7, seg(t, T_SCALE, T_SCALE + 0.3), 0.8)
        stroke(c, poly((440, 1420), (540, 1190), (640, 1420), close=False), DIM, 6, seg(t, T_SCALE, T_SCALE + 0.3), 0.5)
        if t >= T_TRIL:
            text(c, "≈ 1.5 × 10¹² SUNS", W / 2, 1540, 72, GOLD, seg(t, T_TRIL, T_TRIL + 0.3), wt_="Black")
    cap(c, "WEIGH THE MILKY WAY", t, 0.1, S[1] - 0.08, 300, 88, WHITE)


def clusters_scene(c, t, speed, t0):
    galaxy(c, W / 2, 960, 300, t, 1.0)
    for i in range(5):
        ang = i * 1.257 + t * 0.4 * speed
        rr = 420
        cx, cy = W / 2 + math.cos(ang) * rr, 960 + math.sin(ang) * rr * 0.75
        gcluster(c, cx, cy, seg(t, t0, t0 + 0.4), i + 3)
        vx, vy = -math.sin(ang), math.cos(ang) * 0.75
        ln = 70 + 90 * (speed - 1)
        stroke(c, line((cx, cy), (cx + vx * ln, cy + vy * ln)), CYAN, 5, seg(t, t0 + 0.3, t0 + 0.6), 0.8)


def sc_method(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_CLUST, 10, 0.3), t):
        clusters_scene(c, t, 1.0, S[1])
        if t >= T_CLUST:
            text(c, "GLOBULAR STAR CLUSTERS", W / 2, 1520, 50, GOLD, seg(t, T_CLUST, T_CLUST + 0.3), wt_="Black")
            text(c, "TRACKED BY GAIA + HUBBLE", W / 2, 1600, 38, DIM, seg(t, T_CLUST + 0.2, T_CLUST + 0.5), wt_="ExtraBold")
    cap(c, "CLOCK THE ORBITS", t, S[1], S[2] - 0.08, 300, 92, WHITE)


def sc_faster(c, t):
    stage(c, t, ground=False)
    sp = 1 + 1.2 * smooth(seg(t, T_FASTER, T_PULL))
    with cam(c, 1.0, W / 2, 960, punch(t, T_PULL, 10, 0.3), t):
        clusters_scene(c, t, sp, S[2] - 0.5)
        if t >= T_PULL:
            text(c, "FASTER ORBITS = MORE MASS", W / 2, 1540, 54, CYAN, seg(t, T_PULL, T_PULL + 0.3), wt_="Black")
    cap(c, "SPEED REVEALS THE MASS", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def sc_visible(c, t):
    stage(c, t, ground=False)
    x0, x1 = 200, 880
    with cam(c, 1.0, W / 2, 960, punch(t, T_TENTH, 12, 0.35), t):
        ka = seg(t, S[3], S[3] + 0.6)
        stroke(c, line((x0, 860), (lerp(x0, x1, eout(ka)), 860)), GOLD, 70, 1.0, 0.8, core=False)
        text(c, "WHAT THE ORBITS SAY: 100%", W / 2, 760, 40, GOLD, ka, wt_="Black")
        kb = seg(t, T_ADD + 0.3, T_TENTH + 0.2)
        stroke(c, line((x0, 1140), (lerp(x0, x0 + (x1 - x0) * 0.06, eout(kb)), 1140)), STARC, 70, 1.0, 0.9, core=False)
        text(c, "STARS + GAS WE CAN SEE", W / 2, 1040, 40, STARC, seg(t, T_ADD, T_ADD + 0.3), wt_="Black")
        if t >= T_TENTH:
            text(c, "< 10%", 500, 1140, 64, WHITE, seg(t, T_TENTH, T_TENTH + 0.3), wt_="Black")
            text(c, "~6×10¹⁰ OF 1.5×10¹² SUNS", W / 2, 1320, 44, DIM, seg(t, T_TENTH + 0.2, T_TENTH + 0.5), wt_="ExtraBold")
    cap(c, "THE VISIBLE PART IS TINY", t, S[3], S[4] - 0.08, 300, 80, WHITE)


def sc_dark(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_DARK, 12, 0.35), t):
        halo(c, W / 2, 960, 470, t, seg(t, T_INVIS, T_INVIS + 0.6))
        galaxy(c, W / 2, 960, 240, t, 1.0)
        if t >= T_DARK:
            text(c, "DARK MATTER HALO", W / 2, 1560, 64, DMC, seg(t, T_DARK, T_DARK + 0.3), wt_="Black")
    cap(c, "THE REST IS INVISIBLE", t, S[4], S[5] - 0.08, 300, 84, DMC)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[5], END), W / 2, 960, punch(t, T_SEEN, 12, 0.35), t):
        halo(c, W / 2, 960, 470, t, 1.0)
        galaxy(c, W / 2, 960, 240, t, 0.5)
        text(c, "> 90% UNSEEN", W / 2, 960, 100, WHITE, seg(t, S[5] + 0.2, S[5] + 0.5),
             0.8 + 0.2 * back(seg(t, S[5] + 0.2, S[5] + 0.5)), wt_="Black")
        if t >= T_SEEN:
            text(c, "NEVER DIRECTLY DETECTED", W / 2, 1560, 50, DMC, seg(t, T_SEEN, T_SEEN + 0.3), wt_="Black")
    cap(c, "MOSTLY SOMETHING UNSEEN", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_method), (S[2] - 0.04, sc_faster), (S[3] - 0.04, sc_visible),
          (S[4] - 0.04, sc_dark), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_TRIL, "land"), (S[1] - 0.04, "cut"), (T_CLUST, "pick"), (S[2] - 0.04, "cut"),
         (T_PULL, "ding"), (S[3] - 0.04, "cut"), (T_TENTH, "drop"), (S[4] - 0.04, "cut"), (T_DARK, "ding"),
         (S[5] - 0.04, "cut"), (T_SEEN, "pick")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_INVIS - 0.4, T_DARK + 0.2), hush=(T_TENTH - 0.1, T_TENTH + 0.4),
    sheet=[0.0, T_TRIL + 0.5, T_CLUST + 0.5, T_PULL + 0.5, T_ADD + 0.6, T_TENTH + 0.6, T_DARK + 0.5,
           S[5] + 0.6, T_SEEN + 0.5])
