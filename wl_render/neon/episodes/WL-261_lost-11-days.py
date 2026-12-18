# -*- coding: utf-8 -*-
"""WL-261 "How Britain Lost 11 Days in 1752" — Feb 17 2027, A slot. Neon kit episode.

Spine: hook (Sep 1752, Britain deleted 11 days) -> fact (asleep on the 2nd, awake on the 14th) ->
why (the Julian year ran ~11 min too long) -> accumulation (that slipped 11 days off the Sun over
centuries) -> fix (jump to the Gregorian calendar, gap erased at once) -> value (lose 11 days once and
the seasons line up for good). Follow + UP NEXT. Source: Calendar (New Style) Act 1750.
Julian year = 365.25 d is ~11 min longer than the tropical year (~365.2422 d) -> drifts ~1 day per 128
years; by 1752 Britain was 11 days off, corrected Wed 2 Sep -> Thu 14 Sep 1752 (Gregorian reform).
"""
SPEC = {
    "id": "WL-261", "slug": "lost-11-days",
    "title": "How Britain Lost 11 Days in 1752",
    "lines": [
        "In September seventeen fifty-two, Britain simply deleted eleven days.",
        "People went to bed on the second and woke up on the fourteenth.",
        "The old Julian calendar ran about eleven minutes too long each year.",
        "Over centuries that tiny error had slipped eleven days off the Sun.",
        "So they jumped to the Gregorian calendar and erased the gap at once.",
        "Lose eleven days once, and the seasons line up for good.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Calendar (New Style) Act 1750: Britain switched Julian -> Gregorian in Sep 1752",
        "Wed 2 Sep 1752 was followed directly by Thu 14 Sep 1752 (11 dates omitted)",
        "Julian year 365.25 d is ~11 min longer than the tropical year -> drifts ~1 day / 128 yr",
        "Accumulated drift since the Julian calendar reached 11 days by 1752; Gregorian rule fixes it",
    ],
    "next_tease": "FOLD PAPER TO THE MOON?",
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
T_DELETE = CW("deleted", S[0], S[0] + 1.9)
T_BED = CW("bed", S[1], S[1] + 1.1)
T_WOKE = CW("woke", S[1], S[1] + 1.9)
T_LONG = CW("long", S[2], S[2] + 2.1)
T_SLIP = CW("slipped", S[3], S[3] + 1.7)
T_JUMP = CW("jumped", S[4], S[4] + 1.0)
T_ERASE = CW("erased", S[4], S[4] + 2.0)
T_LINE = CW("line", S[5], S[5] + 1.4)

PAPER = (236, 238, 245)
GRID = (150, 160, 200)


# ------------------------------------------------------------------ local props
def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def day_cell(c, cx, cy, num, t, a=1.0, hot=False):
    col_ = GOLD if hot else PAPER
    rrect(c, cx, cy, 120, 120, 16, (40, 48, 86), 0.9 * a, True, 0, 0)
    rrect(c, cx, cy, 120, 120, 16, col_, a, False, 4, 0.7 if hot else 0.4)
    text(c, str(num), cx, cy, 54, col_, a, wt_="Black")


def torn_gap(c, x0, x1, cy, t, a=1.0):
    # a ragged torn strip where the 11 dates were cut out
    import random as _r
    rnd = _r.Random(11)
    top = cy - 64; bot = cy + 64
    p = skia.Path(); p.moveTo(x0, top)
    xx = x0
    while xx < x1:
        xx = min(x1, xx + 26 + rnd.random() * 16)
        p.lineTo(xx, top + (rnd.random() - 0.5) * 26)
    p.lineTo(x1, bot)
    xx = x1
    while xx > x0:
        xx = max(x0, xx - 26 - rnd.random() * 16)
        p.lineTo(xx, bot + (rnd.random() - 0.5) * 26)
    p.close()
    fill(c, p, (26, 30, 58), 0.9 * a)
    stroke(c, p, RED, 3, a, 0.7)


def sun_mark(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.7, GOLD, 0.22 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))
    for i in range(10):
        ang = i * math.pi / 5 + 0.25 * math.sin(t * 1.3)
        stroke(c, line((x + math.cos(ang) * r * 1.3, y + math.sin(ang) * r * 1.3),
                       (x + math.cos(ang) * r * 1.75, y + math.sin(ang) * r * 1.75)), GOLD, 4, a, 0.5)


def moon_mark(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.6, CYAN, 0.16 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((210, 225, 245), a)))
    c.drawCircle(x + r * 0.42, y - r * 0.12, r * 0.86, skia.Paint(AntiAlias=True, Color=col(BG0, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    text(c, "SEPTEMBER 1752", W / 2, 560, 52, GRID, seg(t, 0.1, 0.5), wt_="Black")
    cy = 980
    day_cell(c, 210, cy, 1, seg(t, 0.2, 0.6))
    day_cell(c, 350, cy, 2, seg(t, 0.3, 0.7))
    if t >= T_DELETE:
        torn_gap(c, 430, 700, cy, seg(t, T_DELETE, T_DELETE + 0.4))
        text(c, "11 DAYS GONE", 565, cy, 34, RED, seg(t, T_DELETE + 0.15, T_DELETE + 0.5), wt_="Black", rot=-0.08)
    day_cell(c, 790, cy, 14, seg(t, 0.4, 0.8))
    day_cell(c, 930, cy, 15, seg(t, 0.45, 0.85))
    cap(c, "BRITAIN DELETED 11 DAYS", t, 0.1, S[1] - 0.08, 300, 74, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    # left: asleep on the 2nd (moon) ; right: awake on the 14th (sun)
    a_bed = seg(t, T_BED, T_BED + 0.4)
    rrect(c, 320, 900, 300, 360, 28, (40, 48, 86), 0.85 * a_bed, True, 0, 0)
    rrect(c, 320, 900, 300, 360, 28, CYAN, a_bed, False, 4, 0.5)
    moon_mark(c, 320, 820, 58, t, seg(t, T_BED, T_BED + 0.4))
    text(c, "SEP 2", 320, 1000, 56, WHITE, seg(t, T_BED, T_BED + 0.4), wt_="Black")
    text(c, "ASLEEP", 320, 1056, 30, CYAN, seg(t, T_BED, T_BED + 0.4), wt_="ExtraBold")
    if t >= T_WOKE:
        stroke(c, line((490, 900), (620, 900)), GOLD, 6, seg(t, T_WOKE, T_WOKE + 0.3), 0.6)
        text(c, ">", 560, 862, 60, GOLD, seg(t, T_WOKE, T_WOKE + 0.3), wt_="Black")
        rrect(c, 760, 900, 300, 360, 28, (40, 48, 86), 0.85, True, 0, 0)
        rrect(c, 760, 900, 300, 360, 28, GOLD, seg(t, T_WOKE, T_WOKE + 0.4), False, 4, 0.5)
        sun_mark(c, 760, 820, 52, t, seg(t, T_WOKE, T_WOKE + 0.4))
        text(c, "SEP 14", 760, 1000, 56, WHITE, seg(t, T_WOKE, T_WOKE + 0.4), wt_="Black")
        text(c, "AWAKE", 760, 1056, 30, GOLD, seg(t, T_WOKE, T_WOKE + 0.4), wt_="ExtraBold")
    cap(c, "ASLEEP ON THE 2ND, AWAKE ON THE 14TH", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # a timeline with a drift gap that widens to 11 days; Sun marker vs calendar marker
    y0 = 900
    stroke(c, line((120, y0), (960, y0)), GRID, 4, seg(t, S[2] + 0.1, S[2] + 0.5), 0.4)
    text(c, "ONE JULIAN YEAR = 365.25 DAYS", W / 2, 700, 40, WHITE, seg(t, S[2] + 0.1, S[2] + 0.5), wt_="Black")
    text(c, "~11 MIN TOO LONG", W / 2, 756, 34, GOLD, seg(t, T_LONG, T_LONG + 0.4), wt_="Black")
    if t >= T_SLIP:
        g = seg(t, T_SLIP, T_SLIP + 0.9)
        # widening gap bar
        gx0 = 300; gx1 = 300 + 380 * g
        rrect(c, (gx0 + gx1) / 2, y0, max(2, gx1 - gx0), 26, 10, RED, 0.85, True, 0, 0)
        sun_mark(c, gx0, y0, 30, t, 1.0)
        moon_mark(c, gx1, y0, 26, t, 1.0)  # calendar date drifting off the Sun
        text(c, "11 DAYS OFF BY 1752", W / 2, 1080, 42, RED, seg(t, T_SLIP + 0.4, T_SLIP + 0.9), wt_="Black")
        text(c, "+1 DAY EVERY ~128 YEARS", W / 2, 1136, 30, DIM, seg(t, T_SLIP + 0.4, T_SLIP + 0.9), wt_="ExtraBold")
    cap(c, "THE CALENDAR DRIFTED OFF THE SUN", t, S[2], S[3] - 0.08, 300, 62, WHITE)
    cap(c, "A TINY ERROR, PILED UP", t, S[3], S[4] - 0.08, 300, 68, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    # Gregorian fix: calendar date snaps back under the Sun
    sun_mark(c, W / 2, 720, 70, t, seg(t, S[4] + 0.1, S[4] + 0.5))
    if t >= T_JUMP:
        day_cell(c, W / 2, 980, 14, seg(t, T_JUMP, T_JUMP + 0.4), hot=True)
        stroke(c, line((W / 2, 800), (W / 2, 912)), GOLD, 4, seg(t, T_JUMP, T_JUMP + 0.4), 0.5, dash=[10, 10])
    if t >= T_ERASE:
        text(c, "GREGORIAN CALENDAR", W / 2, 1160, 44, WHITE, seg(t, T_ERASE, T_ERASE + 0.4), wt_="Black")
    if t >= T_LINE:
        text(c, "BACK IN STEP WITH THE SUN", W / 2, 1230, 36, GOLD, seg(t, T_LINE, T_LINE + 0.4), wt_="Black")
    cap(c, "ERASE THE GAP, ALL AT ONCE", t, S[4], S[5] - 0.02, 300, 66, WHITE)
    cap(c, "SEASONS LINE UP FOR GOOD", t, S[5] + 0.3, T_NEXT - 0.1 if TEASE else END, 300, 66, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_DELETE, "cut"), (S[1] - 0.04, "cut"), (T_WOKE, "ding"), (S[2] - 0.04, "cut"),
         (T_SLIP, "whoosh"), (S[4] - 0.04, "cut"), (T_JUMP, "land"), (T_LINE, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_SLIP - 0.3, T_SLIP + 0.5), hush=(T_JUMP - 0.1, T_JUMP + 0.4),
    sheet=[0.0, T_DELETE + 0.4, T_BED + 0.4, T_WOKE + 0.4, S[2] + 0.3, T_LONG + 0.4,
           T_SLIP + 0.7, S[4] + 0.3, T_JUMP + 0.4, T_LINE + 0.4])
