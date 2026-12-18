# -*- coding: utf-8 -*-
"""WL-335 "Why Is There a Place Where the Sun Doesn't Set for Months?" — Mar 26 2027, A slot. Neon kit episode.

Spine: hook (in parts of the Arctic the Sun doesn't set for weeks, even months) -> at midnight it skims the
horizon and climbs back -> Earth's 23.4 degree axial tilt leans the far north into the Sun in summer -> as
Earth spins the Arctic never turns away from the light -> at the North Pole ~6 months of day (equinox to
equinox) -> value: the midnight sun, and its winter flip, polar night. Follow + UP NEXT.
"""
SPEC = {'id': 'WL-335', 'slug': 'midnight-sun', 'title': "Why Is There a Place Where the Sun Doesn't Set for Months?", 'lines': ["In parts of the Arctic, the Sun doesn't set for weeks, even months.", 'At midnight, it just skims the horizon and climbs back up.', 'Earth is tilted twenty three and a half degrees, so in summer the far north leans into the Sun.', 'As the planet spins, the Arctic never turns away from the light.', 'At the North Pole, the Sun stays up for about six months straight.', "It's called the midnight sun, and in winter it flips into months of night.", 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ["Earth's axial tilt ~23.4 degrees; north of the Arctic Circle (66.6 N) the Sun stays up at least one full day at the June solstice", 'At the North Pole the Sun is above the horizon roughly from the March to the September equinox (~6 months)', 'Polar night: the reverse in winter'], 'next_tease': "WHAT IF YOU WATCHED THE DINOSAURS' ASTEROID HIT?"}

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


T_MONTHS = CW("months", S[0], S[0] + 2.6)
T_SKIM = CW("skims", S[1], S[1] + 1.2)
T_CLIMB = CW("climbs", S[1], S[1] + 2.2)
T_TILT = CW("tilted", S[2], S[2] + 0.5)
T_LEAN = CW("leans", S[2], S[2] + 3.0)
T_NEVER = CW("never", S[3], S[3] + 1.4)
T_SIX = CW("six", S[4], S[4] + 2.0)
T_CALLED = CW("called", S[5], S[5] + 0.3)
T_NIGHT = CW("night", S[5], S[5] + 3.0)

SUNC = (255, 205, 70); EARTHC = (60, 120, 210); ICE = (210, 230, 250)
HZ = 1250


def sun(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 2.2, SUNC, 0.30 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(SUNC, a)))


def sun_path(h):
    """midnight-sun time-lapse facing north: 18:00 at left, lowest (never set) at 00:00 centre, 06:00 at right"""
    dt = ((h + 12) % 24) - 12            # hours from midnight, -12..12
    dt = max(-6.0, min(6.0, dt))
    x = W / 2 + dt / 6.0 * 420
    y = HZ - 70 - 300 * (abs(dt) / 6.0) ** 1.6
    return x, y


def horizon(c, a=1.0):
    p = skia.Path(); p.moveTo(-20, HZ)
    for xx in range(0, int(W) + 40, 40):
        p.lineTo(xx, HZ - 14 * math.sin(xx * 0.008) - 8 * math.sin(xx * 0.03))
    p.lineTo(W + 20, HZ + 400); p.lineTo(-20, HZ + 400); p.close()
    fill(c, p, ICE, 0.10 * a); stroke(c, p, ICE, 3, a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=False)
    horizon(c)
    k = seg(t, 0.0, T_MONTHS + 0.4)
    for i in range(13):
        h = 18 + i * 1.0
        if i / 12 > k + 0.02: break
        x, y = sun_path(h % 24)
        sun(c, x, y, 26, 0.55 if i < 12 else 1.0)
    text(c, "THE SUN NEVER SETS", W / 2, 640, 58, SUNC, 1.0, wt_="Black")
    if t >= T_MONTHS:
        text(c, "FOR WEEKS, EVEN MONTHS", W / 2, 1460, 50, WHITE, seg(t, T_MONTHS, T_MONTHS + 0.4), wt_="Black")
    cap(c, "NO SUNSET, FOR MONTHS", t, 0.0, S[1] - 0.08, 300, 62, WHITE)


def sc_midnight(c, t):
    stage(c, t, ground=False)
    horizon(c)
    k = seg(t, S[1], S[2] - 0.2)
    h = 18 + 12 * k                     # 18:00 -> 06:00 through midnight
    for i in range(18, 31):
        x, y = sun_path(i % 24)
        c.drawCircle(x, y, 4, skia.Paint(AntiAlias=True, Color=col(SUNC, 0.4)))
    x, y = sun_path(h % 24)
    sun(c, x, y, 34)
    hh = int(h % 24); mm = int(((h % 24) - hh) * 60) // 10 * 10
    text(c, "%02d:%02d" % (hh, mm), W / 2, 700, 96, WHITE, 1.0, wt_="Black")
    if t >= T_SKIM:
        text(c, "MIDNIGHT: SKIMS THE HORIZON", W / 2, 1440, 44, SUNC, seg(t, T_SKIM, T_SKIM + 0.4), wt_="Black")
    if t >= T_CLIMB:
        text(c, "...AND CLIMBS BACK UP", W / 2, 1510, 40, WHITE, seg(t, T_CLIMB, T_CLIMB + 0.4), wt_="Black")
    cap(c, "AT MIDNIGHT", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def earth_tilted(c, cx, cy, r, t, a=1.0, spin=0.0):
    tilt = math.radians(23.4)
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=col(EARTHC, a)))
    # night half (sunlight from the left)
    c.save(); pth = skia.Path(); pth.addCircle(cx, cy, r); c.clipPath(pth, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(cx, cy - r, cx + r, cy + r), skia.Paint(Color=col((5, 8, 25), 0.72 * a)))
    # arctic circle cap (tilted with the axis)
    c.translate(cx, cy); c.rotate(-23.4)
    cap_p = skia.Path(); cap_p.addRect(skia.Rect.MakeLTRB(-r, -r * 1.05, r, -r * 0.92 + 4))
    fill(c, cap_p, ICE, 0.55 * a)
    stroke(c, line((-r * 0.40, -r * 0.92), (r * 0.40, -r * 0.92)), ICE, 4, a, 0.5, dash=[10, 8])
    # a spinning city marker inside the Arctic circle
    ph = spin
    mx = r * 0.24 * math.sin(ph); my = -r * 0.95
    c.drawCircle(mx, my + 6, 8, skia.Paint(AntiAlias=True, Color=col(RED, a)))
    c.restore()
    stroke(c, circle(cx, cy, r), (140, 190, 255), 3, a, 0.4)
    ax = math.sin(tilt); ay = -math.cos(tilt)
    stroke(c, line((cx + ax * r * 1.35, cy - ay * r * 1.35), (cx - ax * r * 1.35, cy + ay * r * 1.35)), WHITE, 3, a, 0.4, dash=[12, 10])


def sc_tilt(c, t):
    stage(c, t, ground=False)
    sun(c, 110, 1000, 70)
    for i in range(6):
        yy = 760 + i * 95
        stroke(c, line((210, yy), (430, yy)), SUNC, 3, 0.5, 0.4)
    earth_tilted(c, 700, 1000, 250, t, 1.0, 0.0)
    if t >= T_TILT:
        text(c, "TILT: 23.4\u00b0", 700, 640, 62, WHITE, seg(t, T_TILT, T_TILT + 0.4), wt_="Black")
    if t >= T_LEAN:
        text(c, "FAR NORTH LEANS INTO THE SUN", W / 2, 1430, 42, SUNC, seg(t, T_LEAN, T_LEAN + 0.4), wt_="Black")
    cap(c, "EARTH IS TILTED", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_spin(c, t):
    stage(c, t, ground=False)
    sun(c, 110, 1000, 70)
    earth_tilted(c, 700, 1000, 250, t, 1.0, (t - S[3]) * 3.0)
    if t >= T_NEVER:
        text(c, "THE ARCTIC STAYS IN THE LIGHT", W / 2, 1430, 42, SUNC, seg(t, T_NEVER, T_NEVER + 0.4), wt_="Black")
    text(c, "SPIN...", 700, 640, 56, WHITE, seg(t, S[3], S[3] + 0.3), wt_="Black")
    cap(c, "IT NEVER TURNS AWAY", t, S[3], S[4] - 0.08, 300, 64, WHITE)


MONTHS = "JFMAMJJASOND"


def year_bar(c, t, k_day, k_night, a=1.0):
    x0, x1, y = 120, 960, 1000
    wcell = (x1 - x0) / 12
    for i, m in enumerate(MONTHS):
        x = x0 + i * wcell
        day = 2.7 <= i + 0.5 <= 8.7          # ~Mar 20 -> ~Sep 23
        g = k_day if day else k_night
        colr = SUNC if day else (40, 50, 110)
        c.drawRect(skia.Rect.MakeXYWH(x + 3, y - 80, wcell - 6, 160), skia.Paint(Color=col(colr, (0.85 if day else 0.9) * g * a)))
        text(c, m, x + wcell / 2, y + 130, 36, WHITE, a, wt_="Black")
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y - 80, x1, y + 80)); stroke(c, p, DIM, 3, a, 0.2)


def sc_six(c, t):
    stage(c, t, ground=False)
    text(c, "AT THE NORTH POLE", W / 2, 720, 48, WHITE, seg(t, S[4], S[4] + 0.3), wt_="Black")
    year_bar(c, t, seg(t, S[4] + 0.3, T_SIX + 0.3), 0.0)
    if t >= T_SIX:
        text(c, "~6 MONTHS OF DAYLIGHT", W / 2, 1300, 56, SUNC, seg(t, T_SIX, T_SIX + 0.4), wt_="Black")
    cap(c, "SIX MONTHS OF DAY", t, S[4], S[5] - 0.08, 300, 66, SUNC)


def sc_value(c, t):
    stage(c, t, ground=False)
    year_bar(c, t, 1.0, seg(t, T_NIGHT - 0.3, T_NIGHT + 0.3))
    if t >= T_CALLED:
        text(c, "THE MIDNIGHT SUN", W / 2, 720, 66, SUNC, seg(t, T_CALLED, T_CALLED + 0.4), wt_="Black")
    if t >= T_NIGHT:
        text(c, "WINTER: POLAR NIGHT", W / 2, 1300, 56, CYAN, seg(t, T_NIGHT, T_NIGHT + 0.4), wt_="Black")
    cap(c, "THEN MONTHS OF NIGHT", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_midnight), (S[2] - 0.04, sc_tilt), (S[3] - 0.04, sc_spin),
          (S[4] - 0.04, sc_six), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (S[1] - 0.04, "cut"), (T_SKIM, "ding"), (S[2] - 0.04, "cut"), (T_TILT, "pick"),
         (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"), (T_SIX, "land"), (S[5] - 0.04, "cut"), (T_NIGHT, "ding2")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "G"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "Em")],
    riser=(S[4], T_SIX), hush=(T_SKIM - 0.05, T_SKIM + 0.4),
    sheet=[0.05, T_MONTHS + 0.6, T_SKIM + 0.5, T_CLIMB + 0.5, T_LEAN + 0.6, T_NEVER + 0.6, T_SIX + 0.6, T_NIGHT + 0.6])
