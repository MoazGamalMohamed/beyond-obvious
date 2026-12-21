# -*- coding: utf-8 -*-
"""WL-400 "What If You Watched an Eclipse From the Moon?" -- Apr 27 2027, B slot (W). Neon kit episode.

Spine: hook (14 Mar 2025, a robot lander on the Moon filmed Earth swallowing the Sun) -> from the Moon Earth looks
~4x wider than the Moon does from here (~1.9 deg vs ~0.5 deg), enough to hide the Sun -> Earth isn't dark: a thin
red ring of light -> every sunrise and sunset on Earth at once -> our air bends red light into the shadow, onto
the Moon -> that's why an eclipsed Moon turns red. The lander's maker is not named on purpose (no brands).
"""
SPEC = {
    "id": "WL-400", "slug": "eclipse-from-moon",
    "title": "What If You Watched an Eclipse From the Moon? 🌑",
    "lines": ["On March 14th, 2025, a robot lander on the Moon watched the Earth swallow the Sun.",
              "From the Moon, Earth looks about four times wider than the Moon looks to us. Big enough to hide the Sun completely.",
              "But Earth doesn't go dark. A thin red ring of light glows all around its edge.",
              "That ring is every sunrise and sunset on Earth, all happening at once.",
              "Our air bends that red light into Earth's shadow, and it lands on the Moon.",
              "That's why, back here, an eclipsed Moon turns red.",
              "Follow for a new what if, every day."],
    "gaps": [0.26, 0.24, 0.24, 0.26, 0.24, 0.26],
    "speed": 1.04,
    "sources": ["14 Mar 2025 total lunar eclipse: a commercial lander on the Moon (Blue Ghost Mission 1, NASA CLPS) imaged the Sun being covered by Earth, with a bright ring around Earth (NASA, Mar 2025) - checked Dec 21 2026",
                "Earth's angular diameter from the Moon ~1.9 deg vs the Moon's ~0.52 deg from Earth (12,742 km vs 3,474 km at the same distance: ~3.7x, 'about four times')",
                "Red ring = sunlight refracted and reddened by Earth's atmosphere (all sunrises/sunsets at once); the same light makes the Moon red during a total lunar eclipse (NASA)"],
    "next_tease": "WHY DOES THIS GLACIER BLEED RED?",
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


T_ROBOT = CW("robot", S[0], S[0] + 3.3)
T_SWAL = CW("swallow", S[0], S[0] + 5.6)
T_FOUR = CW("four", S[1], S[1] + 1.8)
T_HIDE = CW("hide", S[1], S[1] + 5.3)
T_DARK = CW("dark", S[2] - 0.4, S[2] + 0.9)
T_RING = CW("ring", S[2], S[2] + 2.5)
T_EVERY = CW("every", S[3], S[3] + 0.5)
T_ONCE = CW("once", S[3], S[3] + 3.8)
T_BENDS = CW("bends", S[4], S[4] + 0.4)
T_SHADOW = CW("shadow", S[4], S[4] + 2.2)
T_LANDS = CW("lands", S[4], S[4] + 3.2)
T_ECL = CW("eclipsed", S[5], S[5] + 1.5)
T_REDM = CW("red", S[5] + 1.5, S[5] + 2.5)

MOONG = (190, 195, 210); RINGC = (255, 90, 50); RING2 = (255, 170, 80); SUNW = (255, 245, 220); EBLUE = (60, 110, 220)
_CR = np.random.RandomState(21).rand(14, 3)


def moonscape(c, t, gy=1460, lander_x=170):
    stage(c, t, ground=False)
    p = skia.Path(); p.moveTo(-20, gy)
    for i in range(23):
        x = i * 50; p.lineTo(x, gy - 18 * math.sin(i * 0.9) - 10 * math.sin(i * 2.3))
    p.lineTo(W + 20, gy); p.lineTo(W + 20, H); p.lineTo(-20, H); p.close()
    fill(c, p, (40, 42, 52), 1.0); stroke(c, p, MOONG, 4, 0.8, 0.5)
    for x, y, r in _CR:
        o = skia.Path(); cx, cy, rr = x * W, gy + 80 + y * (H - gy - 120), 18 + r * 60
        o.addOval(skia.Rect.MakeLTRB(cx - rr, cy - rr * 0.3, cx + rr, cy + rr * 0.3))
        stroke(c, o, MOONG, 3, 0.45, 0.3)
    if lander_x is not None:                                            # a four-legged robot lander, side view
        x, y = lander_x, gy + 10
        body = poly((x - 60, y - 150), (x + 60, y - 150), (x + 60, y - 80), (x - 60, y - 80))
        fill(c, body, GOLD, 0.25); stroke(c, body, GOLD, 4, 1, 0.7)
        for sg in (-1, 1):
            stroke(c, line((x + sg * 50, y - 80), (x + sg * 95, y)), MOONG, 5, 1, 0.5)
            stroke(c, line((x + sg * 88, y), (x + sg * 108, y)), MOONG, 6, 1, 0.5)
        d = skia.Path(); d.addArc(skia.Rect.MakeLTRB(x - 10, y - 230, x + 60, y - 170), 150, 180)
        stroke(c, d, WHITE, 4, 1, 0.5); stroke(c, line((x + 20, y - 150), (x + 25, y - 190)), WHITE, 3, 1, 0.4)
        stroke(c, poly((x + 60, y - 140), (x + 140, y - 140), (x + 140, y - 100), (x + 60, y - 100)), CYAN, 3, 0.9, 0.4)


def sun_disc(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 4, SUNW, 0.45 * a)
    fill(c, circle(x, y, r), SUNW, a)


def dark_earth(c, x, y, r, ring=1.0, t=0.0, bead=0.0):
    """Earth's night side as a black disc; ring = how bright the red rim of sunsets is"""
    if ring > 0:
        glow_blob(c, x, y, r * 1.5, RINGC, 0.35 * ring)
        stroke(c, circle(x, y, r + 3), RINGC, 10, ring, 1.6, core=False)
        stroke(c, circle(x, y, r + 1), RING2, 3, ring, 0.8)
    fill(c, circle(x, y, r), (4, 4, 10), 1.0)
    if bead > 0:                                                        # the brightest bead of the ring
        glow_blob(c, x - r * 0.7, y - r * 0.7, r * 0.5, SUNW, 0.6 * bead)


def sc_hook(c, t):
    moonscape(c, t)
    ex, ey, er = 560, 820, 230
    k = seg(t, 0, T_SWAL + 0.4)
    sx = lerp(ex + 150, ex, smooth(k))
    if sx - ex > 1:
        sun_disc(c, sx, ey, 62)
    dark_earth(c, ex, ey, er, seg(t, T_SWAL, T_SWAL + 0.6), t, 1 - seg(t, T_SWAL + 0.2, T_SWAL + 0.8))
    text(c, "MARCH 14, 2025", W / 2, 470, 50, GOLD, 1.0, wt_="ExtraBold")
    if t >= T_ROBOT:
        text(c, "A ROBOT LANDER WATCHED", W / 2, 1640, 46, WHITE, seg(t, T_ROBOT, T_ROBOT + 0.3), wt_="ExtraBold")
    cap(c, "EARTH SWALLOWS THE SUN", t, -1.0, S[1] - 0.06, 320, 82, WHITE)


def sc_size(c, t):
    stage(c, t, ground=False)
    # same distance, true ratio 12,742 / 3,474 = 3.7
    rm, re = 44, 44 * 3.67
    fill(c, circle(270, 800, rm), MOONG, 0.85); stroke(c, circle(270, 800, rm), WHITE, 3, 0.8, 0.6)
    text(c, "THE MOON", 270, 900, 40, MOONG, seg(t, S[1] + 0.1, S[1] + 0.4), wt_="ExtraBold")
    text(c, "SEEN FROM EARTH", 270, 950, 34, DIM, seg(t, S[1] + 0.1, S[1] + 0.4), wt_="ExtraBold")
    k = back(seg(t, T_FOUR - 0.2, T_FOUR + 0.4))
    fill(c, circle(760, 800, re * k), EBLUE, 0.7 * seg(t, T_FOUR - 0.2, T_FOUR)); stroke(c, circle(760, 800, re * k), CYAN, 4, seg(t, T_FOUR - 0.2, T_FOUR), 0.8)
    text(c, "EARTH", 760, 1040, 40, CYAN, seg(t, T_FOUR, T_FOUR + 0.3), wt_="ExtraBold")
    text(c, "SEEN FROM THE MOON", 760, 1090, 34, DIM, seg(t, T_FOUR, T_FOUR + 0.3), wt_="ExtraBold")
    text(c, "≈ 4× WIDER", W / 2, 1300, 78, GOLD, seg(t, T_FOUR + 0.3, T_FOUR + 0.6))
    if t >= T_HIDE - 0.3:                                               # the Sun, as wide as the Moon looks, slides behind Earth
        kk = smooth(seg(t, T_HIDE - 0.3, T_HIDE + 0.8))
        sx = lerp(1000, 760, kk)
        c.save(); p = skia.Path(); p.addCircle(760, 800, re); p.setFillType(skia.PathFillType.kInverseWinding); c.clipPath(p, doAntiAlias=True)
        sun_disc(c, sx, 800, 44)
        c.restore()
        text(c, "SUN: ABOUT AS WIDE AS OUR MOON LOOKS", W / 2, 1520, 40, SUNW, seg(t, T_HIDE - 0.3, T_HIDE), wt_="ExtraBold")
    cap(c, "EARTH LOOKS HUGE", t, S[1], S[2] - 0.06, 320, 100, CYAN)


def sc_ring(c, t):
    moonscape(c, t, 1560, None)
    z = 1.0 + 0.10 * seg(t, S[2], S[3])
    with cam(c, z, W / 2, 900, 0, t):
        k = seg(t, T_RING - 0.3, T_RING + 0.4)
        dark_earth(c, W / 2, 900, 330, 0.25 + 0.75 * k, t)
        if t < T_RING:
            qmark(c, W / 2, 900, 160, t, 1 - seg(t, T_RING - 0.3, T_RING), WHITE)
    text(c, "A RING OF RED LIGHT", W / 2, 1380, 62, RINGC, seg(t, T_RING, T_RING + 0.3))
    cap(c, "NOT DARK", t, S[2], T_RING - 0.05, 320, 110, WHITE)
    cap(c, "IT GLOWS", t, T_RING, S[3] - 0.06, 320, 110, RINGC)


def mini_sunset(c, x, y, ang, s, a=1.0, rise=True):
    """a half sun on a little horizon, rotated so the horizon is tangent to the ring"""
    c.save(); c.translate(x, y); c.rotate(ang)
    stroke(c, line((-30 * s, 0), (30 * s, 0)), WHITE, 3, a, 0.4)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-16 * s, -16 * s, 16 * s, 16 * s), 180, 180)
    fill(c, p, RING2 if rise else RINGC, a)
    c.restore()


def sc_sunsets(c, t):
    stage(c, t, ground=False)
    r = 520; cx, cy = W / 2, 1250
    with cam(c, 1.0, W / 2, H / 2, 0, t):
        dark_earth(c, cx, cy, r, 1.0, t)
        n = 14
        for i in range(n):
            ang = 180 + (i + 0.5) / n * 180
            a = seg(t, T_EVERY + i * 0.12, T_EVERY + i * 0.12 + 0.25)
            x, y = cx + math.cos(math.radians(ang)) * (r + 46), cy + math.sin(math.radians(ang)) * (r + 46)
            mini_sunset(c, x, y, ang + 90, 1.4, a, i % 2 == 0)
    text(c, "EVERY SUNRISE", W / 2, 1060, 58, RING2, seg(t, T_EVERY, T_EVERY + 0.3))
    text(c, "AND SUNSET", W / 2, 1140, 58, RINGC, seg(t, T_EVERY + 0.3, T_EVERY + 0.6))
    text(c, "AT ONCE", W / 2, 1240, 70, WHITE, seg(t, T_ONCE, T_ONCE + 0.3))
    cap(c, "WHAT'S IN THE RING?", t, S[3], S[4] - 0.06, 320, 86, WHITE)


def sc_bend(c, t):
    """side view: Sun, Earth with its air, Moon in the shadow; red rays bend around Earth onto the Moon"""
    stage(c, t, ground=False)
    sx, ex, mx, y = -120, 420, 930, 1000
    sun_disc(c, sx, y, 200)
    sh = poly((ex, y - 150), (mx + 200, y - 80), (mx + 200, y + 80), (ex, y + 150))
    fill(c, sh, (0, 0, 0), 0.55)
    stroke(c, circle(ex, y, 172), (120, 180, 255), 16, 0.35, 1.2, core=False)
    fill(c, circle(ex, y, 150), EBLUE, 0.8); stroke(c, circle(ex, y, 150), CYAN, 4, 1, 0.8)
    k = seg(t, T_BENDS - 0.1, T_LANDS)
    for sg in (-1, 1):
        p = skia.Path(); p.moveTo(60, y + sg * 172); p.lineTo(ex, y + sg * 166)
        p.quadTo(ex + 160, y + sg * 160, mx, y + sg * 30)
        stroke(c, p, RINGC, 6, 1, 1.1, trim=(0, k))
    red = seg(t, T_LANDS - 0.1, T_LANDS + 0.4)
    fill(c, circle(mx, y, 48), tuple(int(lerp(MOONG[i], RINGC[i], red)) for i in range(3)), 0.9)
    text(c, "SUN", 120, y + 260, 44, SUNW, 1.0, wt_="ExtraBold")
    text(c, "EARTH + AIR", ex, y + 240, 44, CYAN, 1.0, wt_="ExtraBold")
    text(c, "MOON", mx, y + 120, 44, MOONG, 1.0, wt_="ExtraBold")
    text(c, "NOT TO SCALE", W / 2, 1640, 34, DIM, 1.0, wt_="ExtraBold")
    cap(c, "AIR BENDS RED LIGHT", t, S[4], T_SHADOW - 0.05, 320, 92, RINGC)
    cap(c, "INTO THE SHADOW", t, T_SHADOW, S[5] - 0.06, 320, 96, WHITE)


def sc_bloodmoon(c, t):
    stage(c, t, ground=True)
    red = seg(t, T_ECL - 0.2, T_REDM + 0.2)
    mc = tuple(int(lerp(MOONG[i], (220, 70, 45)[i], red)) for i in range(3))
    glow_blob(c, 680, 760, 260, mc, 0.4)
    fill(c, circle(680, 760, 120), mc, 0.95)
    for dx, dy, rr in ((-30, -20, 22), (40, 30, 16), (10, 50, 12)):
        stroke(c, circle(680 + dx, 760 + dy, rr), (0, 0, 0), 3, 0.25, 0.0)
    watt(c, 300, G, 1.0, t, look=1.0, arm=(430, G - 330))
    text(c, "SAME LIGHT, SEEN FROM HERE", W / 2, 1450, 46, mc, seg(t, T_REDM, T_REDM + 0.3), wt_="ExtraBold")
    cap(c, "BACK ON EARTH...", t, S[5], T_REDM - 0.05, 320, 96, WHITE)
    cap(c, "A RED MOON", t, T_REDM, S[6] - 0.06, 320, 110, RINGC)


def sc_follow(c, t):
    moonscape(c, t)
    dark_earth(c, 560, 820, 230, 1.0, t)
    cap(c, "SUNSETS, SEEN FROM SPACE", t, S[6], END, 320, 76, RING2)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_size), (S[2] - 0.04, sc_ring), (S[3] - 0.04, sc_sunsets),
          (S[4] - 0.04, sc_bend), (S[5] - 0.04, sc_bloodmoon), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_SWAL, "drop"), (S[1] - 0.04, "cut"), (T_FOUR, "land"), (S[2] - 0.04, "cut"),
                   (T_RING, "ding"), (S[3] - 0.04, "cut"), (T_ONCE, "ding2"), (S[4] - 0.04, "cut"), (T_LANDS, "ding"),
                   (S[5] - 0.04, "cut"), (T_REDM, "land"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "Am"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], S[6], "Am"), (S[6], END + 1, "F")],
    riser=(T_RING - 0.8, T_RING), hush=(T_DARK - 0.1, T_DARK + 0.5),
    sheet=[0.0, T_ROBOT + 0.5, T_SWAL + 0.8, T_FOUR + 0.7, T_HIDE + 0.9, T_DARK + 0.3, T_RING + 0.6, T_EVERY + 1.2, T_ONCE + 0.4,
           T_SHADOW + 0.2, T_LANDS + 0.6, T_ECL + 0.3, T_REDM + 0.5, S[6] + 0.8])
