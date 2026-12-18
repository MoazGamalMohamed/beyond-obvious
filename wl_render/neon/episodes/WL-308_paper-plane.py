# -*- coding: utf-8 -*-
"""WL-308 "What If You Threw a Paper Plane From Space?" -- Mar 12 2027, B slot. Neon kit episode.

Spine: hook (a paper plane from space might glide down without burning) -> contrast (heavy capsules plunge so fast
they crush the air ahead into a blazing fireball) -> why not paper (almost no weight for its size) -> mechanism
(it slows high up where the air is thin, so it never gets that hot; low mass per area = low ballistic coefficient)
-> proof (2008 Univ. of Tokyo hypersonic wind tunnel: a heat-resistant paper plane survived Mach 7) -> catch (no one
can steer or track it). Sources: Suzuki/Japan Origami Airplane Assoc. + JAXA proposal; Tokyo tunnel test 2008.
"""
SPEC = {
    "id": "WL-308", "slug": "paper-plane",
    "title": "What If You Threw a Paper Plane From Space?",
    "lines": [
        "A paper plane thrown from space might glide all the way down without burning up.",
        "Heavy capsules plunge so fast they crush the air ahead into a blazing fireball.",
        "But a paper plane weighs almost nothing for its size.",
        "It starts slowing down way up high, where the air is thin, so it never gets that hot.",
        "In a Japanese wind tunnel, a paper plane survived air rushing at Mach seven.",
        "The catch: nobody can steer it, so it could land anywhere on Earth.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Reentry heating comes mainly from air compressed in the shock ahead of a fast, heavy body",
        "Very low mass per area (low ballistic coefficient) means deceleration in the thin upper air, at low heating",
        "2008: Univ. of Tokyo hypersonic wind tunnel -- a heat-treated paper plane (Shinji Suzuki, Japan Origami Airplane Assoc.) survived Mach 7 for ~10 s",
    ],
    "next_tease": "WHY ARE BLUE EYES BLUE?",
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
T_SPACE = CW("space", S[0], S[0] + 1.4)
T_BURN = CW("burning", S[0], S[0] + 3.4)
T_CAPS = CW("capsules", S[1], S[1] + 0.8)
T_FIRE = CW("fireball", S[1], S[1] + 3.4)
T_NOTHING = CW("nothing", S[2], S[2] + 1.6)
T_HIGH = CW("high", S[3], S[3] + 2.0)
T_THIN = CW("thin", S[3], S[3] + 3.0)
T_HOT = CW("hot", S[3], S[3] + 4.0)
T_TUNNEL = CW("tunnel", S[4], S[4] + 1.6)
T_SURV = CW("survived", S[4], S[4] + 2.4)
T_STEER = CW("steer", S[5], S[5] + 1.4)
T_ANY = CW("anywhere", S[5], S[5] + 3.0)

PAPER = (240, 242, 248)
PAPERS = (175, 185, 210)
FIRE = (255, 140, 50)
EARTHB = (70, 120, 200)


def plane(c, x, y, s, ang=0.0, a=1.0):
    """classic dart paper plane, 3/4 view, nose pointing right"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    nose, tail_c, tail_l, tail_r, keel = (120, 0), (-110, 6), (-125, -62), (-95, 44), (-105, 34)
    wl = poly(nose, tail_l, tail_c); wr = poly(nose, tail_c, tail_r); kl = poly(nose, tail_c, (-112, 30))
    fill(c, wl, PAPER, 0.95 * a); stroke(c, wl, WHITE, 3, a, 0.5)
    fill(c, kl, PAPERS, 0.95 * a); stroke(c, kl, WHITE, 2, a, 0.4)
    fill(c, wr, (215, 222, 238), 0.95 * a); stroke(c, wr, WHITE, 3, a, 0.5)
    c.restore()


def capsule(c, x, y, s, ang=0.0, a=1.0, glow=0.0):
    """blunt reentry capsule, heat shield leading (down-right)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if glow > 0:
        bow = skia.Path(); bow.moveTo(-90, 150); bow.quadTo(0, -10 + 120, 90, 150)
        bow = skia.Path(); bow.addArc(skia.Rect.MakeLTRB(-120, 20, 120, 200), 200, 140)
        sh = skia.Path(); sh.moveTo(-130, 150); sh.quadTo(0, 30, 130, 150); sh.quadTo(0, 90, -130, 150); sh.close()
        glow_blob(c, 0, 90, 150, FIRE, 0.45 * glow)
        fill(c, sh, FIRE, 0.8 * glow); stroke(c, sh, (255, 210, 120), 5, glow, 1.2)
        for k in range(5):
            stroke(c, line((-100 + k * 50, 120), (-150 + k * 50, -160)), FIRE, 6, 0.5 * glow, 0.8)
    body = poly((-50, -90), (50, -90), (85, 60), (-85, 60))
    fill(c, body, (70, 80, 110), 0.95 * a); stroke(c, body, WHITE, 4, a, 0.6)
    hs = skia.Path(); hs.moveTo(-90, 60); hs.quadTo(0, 110, 90, 60); hs.close()
    fill(c, hs, (130, 90, 70), a); stroke(c, hs, (200, 150, 110), 4, a, 0.6)
    c.restore()


def earth_arc(c, t, a=1.0, cy=2900, r=1500):
    c.drawCircle(W / 2, cy, r, skia.Paint(AntiAlias=True, Color=col(EARTHB, 0.85 * a)))
    stroke(c, circle(W / 2, cy, r + 30), CYAN, 22, 0.18 * a, 1.0, core=False)
    stroke(c, circle(W / 2, cy, r), (120, 170, 240), 4, a, 0.6)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.1, S[1] - 0.1)
    with cam(c, 1.0, W / 2, 960, punch(t, T_BURN, 8, 0.3), t):
        earth_arc(c, t)
        # gentle glide path: big lazy S-curve from orbit to the ground
        p = skia.Path(); p.moveTo(140, 520); p.cubicTo(900, 600, 160, 1050, 760, 1380)
        stroke(c, p, GOLD, 4, 0.7, 0.6, dash=[16, 14], trim=(0, k))
        u = smooth(k); bx = lerp(lerp(140, 900, u), lerp(160, 760, u), u); by = lerp(lerp(520, 600, u), lerp(1050, 1380, u), u)
        plane(c, bx, by, 1.0, 10 + 20 * math.sin(t * 2))
        text(c, "~400 km UP", 200, 460, 36, DIM, seg(t, T_SPACE, T_SPACE + 0.4), wt_="ExtraBold")
        if t >= T_BURN:
            text(c, "NO BURN-UP?", W / 2, 1600, 64, GOLD, seg(t, T_BURN, T_BURN + 0.4), wt_="Black")
    cap(c, "A PAPER PLANE FROM SPACE", t, 0.1, S[1] - 0.08, 300, 80, WHITE)


def sc_capsule(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_CAPS - 0.2, S[2] - 0.1)
    with cam(c, 1.0, W / 2, 960, 6 * seg(t, T_FIRE, T_FIRE + 0.2), t):
        earth_arc(c, t)
        capsule(c, lerp(300, 720, k), lerp(560, 1250, k), 1.3, -28, 1.0, glow=seg(t, T_CAPS, T_FIRE + 0.2))
        if t >= T_FIRE:
            text(c, "SHOCK-HEATED AIR", W / 2, 1620, 56, FIRE, seg(t, T_FIRE, T_FIRE + 0.4), wt_="Black")
    cap(c, "HEAVY CAPSULES = FIREBALL", t, S[1], S[2] - 0.08, 300, 74, FIRE)


def sc_mass(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_NOTHING, 12, 0.35), t):
        capsule(c, 300, 880, 1.2, 0, seg(t, S[2], S[2] + 0.3))
        plane(c, 760, 860, 1.4, -8, seg(t, S[2] + 0.2, S[2] + 0.5))
        text(c, "~800 kg per m²", 300, 1120, 42, FIRE, seg(t, S[2] + 0.2, S[2] + 0.5), wt_="Black")
        text(c, "~0.08 kg per m²", 760, 1120, 42, PAPER, seg(t, S[2] + 0.4, S[2] + 0.7), wt_="Black")
        if t >= T_NOTHING:
            text(c, "~10⁴× LIGHTER FOR ITS SIZE", W / 2, 1360, 54, GOLD, seg(t, T_NOTHING, T_NOTHING + 0.4), wt_="Black")
            text(c, "(MASS PER AREA)", W / 2, 1440, 38, DIM, seg(t, T_NOTHING + 0.2, T_NOTHING + 0.6), wt_="ExtraBold")
    cap(c, "ALMOST WEIGHTLESS FOR ITS SIZE", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_slow(c, t):
    stage(c, t, ground=False)
    top, bot, x0 = 520, 1560, 170
    with cam(c, 1.0, W / 2, 960, punch(t, T_HIGH, 8, 0.3), t):
        # air thickens toward the ground
        for i in range(24):
            yy = lerp(top, bot, i / 24)
            c.drawRect(skia.Rect.MakeLTRB(x0, yy, 960, yy + (bot - top) / 24 + 1),
                       skia.Paint(Color=col(CYAN, 0.02 + 0.22 * (i / 24) ** 2)))
        stroke(c, line((x0, top), (x0, bot)), DIM, 4, 1.0, 0.4)
        for lbl, yy in (("100 km", top + 40), ("50 km", (top + bot) / 2), ("0", bot)):
            text(c, lbl, x0 - 70, yy, 30, DIM, 1.0, wt_="ExtraBold")
        text(c, "THIN AIR", 600, top + 60, 36, DIM, seg(t, T_THIN, T_THIN + 0.3), wt_="Black")
        text(c, "THICK AIR", 600, bot - 40, 36, CYAN, seg(t, T_THIN, T_THIN + 0.3), wt_="Black")
        k = seg(t, S[3], S[4] - 0.2)
        # plane: brakes almost at once, high up
        ky = 1 - math.exp(-4 * k) if k > 0 else 0
        py = lerp(top + 30, top + 280, ky) + (bot - top - 300) * max(0, k - 0.5) * 0.4
        plane(c, 420 + 40 * math.sin(t * 2), py, 0.8, 25)
        if t >= T_HOT:
            text(c, "SLOWS HIGH → STAYS COOL", W / 2, 1680, 50, GOLD, seg(t, T_HOT, T_HOT + 0.4), wt_="Black")
    cap(c, "IT BRAKES WHERE AIR IS THIN", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_tunnel(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SURV, 12, 0.35), t):
        box = skia.Path(); box.addRoundRect(skia.Rect.MakeLTRB(90, 740, 990, 1180), 30, 30)
        fill(c, box, (20, 26, 60), 0.9); stroke(c, box, WHITE, 5, 1.0, 0.6)
        rs = np.random.RandomState(4)
        for i in range(22):
            yy = rs.uniform(770, 1150); ph = (t * 2.6 + rs.uniform(0, 1)) % 1.0
            xx = lerp(1000, 80, ph)
            stroke(c, line((xx, yy), (xx + 90, yy)), CYAN, 3, 0.7, 0.6)
        plane(c, W / 2, 960, 1.3, 180, 1.0)
        glow_blob(c, W / 2 - 150, 960, 80, FIRE, 0.25 * seg(t, T_TUNNEL, T_TUNNEL + 0.5))
        text(c, "← MACH 7 AIRFLOW", W / 2, 680, 52, CYAN, seg(t, T_TUNNEL, T_TUNNEL + 0.4), wt_="Black")
        text(c, "UNIV. OF TOKYO, 2008", W / 2, 1260, 38, DIM, seg(t, T_TUNNEL, T_TUNNEL + 0.4), wt_="ExtraBold")
        if t >= T_SURV:
            text(c, "SURVIVED", W / 2, 1400, 86, GOLD, seg(t, T_SURV, T_SURV + 0.3),
                 0.8 + 0.2 * back(seg(t, T_SURV, T_SURV + 0.3)), wt_="Black")
    cap(c, "TESTED IN A WIND TUNNEL", t, S[4], S[5] - 0.08, 300, 76, WHITE)


def sc_land(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_ANY, 12, 0.35), t):
        r = 330
        c.drawCircle(W / 2, 980, r, skia.Paint(AntiAlias=True, Color=col(EARTHB, 0.9)))
        c.save(); cp = skia.Path(); cp.addCircle(W / 2, 980, r); c.clipPath(cp, doAntiAlias=True)
        for (dx, dy, sx, sy) in ((-120, -90, 150, 110), (110, 40, 130, 170), (-60, 170, 90, 60)):
            p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(W / 2 + dx - sx / 2, 980 + dy - sy / 2, W / 2 + dx + sx / 2, 980 + dy + sy / 2))
            fill(c, p, (90, 190, 130), 0.9)
        c.restore()
        stroke(c, circle(W / 2, 980, r), (120, 170, 240), 4, 1.0, 0.5)
        if t >= T_ANY:
            rs = np.random.RandomState(2)
            for i in range(7):
                ang = rs.uniform(0, 2 * math.pi); rr = rs.uniform(60, 290)
                qx, qy = W / 2 + math.cos(ang) * rr, 980 + math.sin(ang) * rr
                text(c, "?", qx, qy, 64, GOLD, seg(t, T_ANY + i * 0.08, T_ANY + i * 0.08 + 0.3), wt_="Black")
        plane(c, W / 2 + 380 * math.cos(t * 0.8), 560 + 30 * math.sin(t * 1.6), 0.7, 15)
        if t >= T_STEER:
            text(c, "NO STEERING, NO TRACKING", W / 2, 1460, 50, WHITE, seg(t, T_STEER, T_STEER + 0.4), wt_="Black")
    cap(c, "IT COULD LAND ANYWHERE", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 80, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_capsule), (S[2] - 0.04, sc_mass), (S[3] - 0.04, sc_slow),
          (S[4] - 0.04, sc_tunnel), (S[5] - 0.04, sc_land)]


def cues():
    c = [(0.02, "open"), (T_BURN, "ding"), (S[1] - 0.04, "cut"), (T_FIRE, "drop"), (S[2] - 0.04, "cut"),
         (T_NOTHING, "pick"), (S[3] - 0.04, "cut"), (T_HOT, "ding"), (S[4] - 0.04, "cut"), (T_SURV, "land"),
         (S[5] - 0.04, "cut"), (T_ANY, "pick")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_TUNNEL - 0.2, T_SURV + 0.2), hush=(T_FIRE - 0.1, T_FIRE + 0.3),
    sheet=[0.0, T_BURN + 0.5, T_FIRE + 0.4, T_NOTHING + 0.5, T_THIN + 0.4, T_HOT + 0.4, T_SURV + 0.4,
           T_STEER + 0.4, T_ANY + 0.6])
