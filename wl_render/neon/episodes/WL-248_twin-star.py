# -*- coding: utf-8 -*-
"""WL-248 "What If You Flew to a Star and Came Home?" — Feb 10 2027, B slot. Neon kit episode.

SEQUEL to winner WL-116 (light speed) / WL-240 (time dilation): the twin paradox. Spine: hook (you and your twin
are the same age; you fly to a star and back) -> fact (you step off 5 years older; your twin has aged 50) -> near
light speed your clock crawled the whole trip -> the catch: only YOU felt the engines turn you around -> that
turnaround breaks the symmetry; it's why you come home younger -> value (same birthday, now decades apart).
Follow + UP NEXT. Named physics: the twin paradox (special relativity); asymmetry from the traveller's turnaround.
"""
SPEC = {
    "id": "WL-248", "slug": "twin-star",
    "title": "What If You Flew to a Star and Came Home?",
    "lines": [
        "You and your twin are the same age. Then you fly to a distant star and back.",
        "You step off the ship five years older. Your twin has aged fifty.",
        "Near light speed, your clock crawled the entire trip.",
        "But here's the catch: only you felt the engines turn you around.",
        "That turnaround breaks the tie, and it's why you come home the younger one.",
        "Same birthday, same blood, yet now you're decades apart.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Twin paradox (special relativity): the travelling twin returns younger; the Lorentz factor sets the ratio",
        "The asymmetry is real: only the traveller accelerates/turns around (changes inertial frames), breaking symmetry",
        "5 yr vs 50 yr => gamma ~= 10 (v ~= 0.995c); illustrative, not a specific mission",
    ],
    "next_tease": "DID REAL TWINS AGE APART?",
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
T_TWIN = CW("twin", S[0], S[0] + 0.3)
T_STAR = CW("star", S[0], S[0] + 1.9)
T_FIVE = CW("five", S[1], S[1] + 0.6)
T_FIFTY = CW("aged", S[1], S[1] + 1.6)   # whisper writes "fifty" as "50"; key off the prior word
T_CRAWL = CW("crawled", S[2], S[2] + 1.0)
T_CATCH = CW("catch", S[3], S[3] + 0.5)
T_TURN = CW("around", S[3], S[3] + 1.7)
T_TIE = CW("tie", S[4], S[4] + 0.5)
T_YOUNG = CW("younger", S[4], S[4] + 1.6)
T_APART = CW("apart", S[5], S[5] + 1.4)

SHIPC = CYAN
STARC = (255, 230, 150)


# ------------------------------------------------------------------ local props
def clockface(c, x, y, r, frac, a=1.0, color=WHITE):
    stroke(c, circle(x, y, r), color, 5, a, 0.85)
    for i in range(12):
        ang = i * math.pi / 6
        stroke(c, line((x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82),
                       (x + math.cos(ang) * r * 0.95, y + math.sin(ang) * r * 0.95)), color, 2, a, 0.5)
    ang = -math.pi / 2 + frac * 2 * math.pi
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.7, y + math.sin(ang) * r * 0.7)), color, 6, a, 0.95)
    c.drawCircle(x, y, 6, skia.Paint(AntiAlias=True, Color=col(color, a)))


def ship(c, x, y, s, t, a=1.0, flip=False):
    sgn = -1 if flip else 1
    c.save(); c.translate(x, y); c.scale(sgn, 1)
    body = poly((-90 * s, -30 * s), (70 * s, -30 * s), (118 * s, 0), (70 * s, 30 * s), (-90 * s, 30 * s))
    fill(c, body, (18, 24, 56), 0.9 * a); stroke(c, body, SHIPC, 6 * s, a, 0.85)
    stroke(c, poly((-90 * s, -30 * s), (-126 * s, -62 * s), (-58 * s, -30 * s), close=False), SHIPC, 6 * s, a, 0.8)
    c.drawCircle(22 * s, 0, 15 * s, skia.Paint(AntiAlias=True, Color=col(SHIPC, 0.5 * a)))
    c.restore()


def star_pt(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.0, STARC, 0.3 * a)
    for i in range(8):
        ang = i * math.pi / 4 + t * 0.2; rr = r * (1.7 if i % 2 else 1.1)
        stroke(c, line((x, y), (x + math.cos(ang) * rr, y + math.sin(ang) * rr)), STARC, 3, a, 0.6)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((255, 245, 210), a)))


def twin(c, x, y, s, t, a=1.0, old=0.0, label=None, lab_col=WHITE):
    N.character(c, x, y, s, t, a)
    if old > 0.4:                                               # a cane for the aged twin
        stroke(c, line((x + 40 * s, y - 40 * s), (x + 52 * s, y)), DIM, 5, old * a, 0.7)
    if label:
        text(c, label, x, y + 70 * s, 52, lab_col, a, wt_="Black")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_STAR, 12, 0.3), t):
        twin(c, 300, 1120, 0.9, t, 1.0)
        twin(c, 540, 1120, 0.9, t, 1.0)
        if t >= T_TWIN: text(c, "TWINS", 420, 1260, 44, WHITE, seg(t, T_TWIN, T_TWIN + 0.4) * (1 - seg(t, T_STAR - 0.3, T_STAR)), wt_="ExtraBold")
        sk = seg(t, T_STAR - 0.6, T_STAR + 0.4)                 # one flies off toward a star
        if sk > 0:
            star_pt(c, 960, 760, 34, t, sk)
            ship(c, 560 + 360 * sk, 1120 - 320 * sk, 0.7, t, sk)
            speedline(c, 560, 1120, 960, 760, sk)
    cap(c, "YOU AND YOUR TWIN, SAME AGE", t, S[0] + 0.1, T_STAR - 0.1, 300, 76, WHITE)
    cap(c, "YOU FLY TO A STAR AND BACK", t, T_STAR, S[1] - 0.08, 300, 78, SHIPC)


def speedline(c, x0, y0, x1, y1, a):
    for i in range(5):
        f = i / 5
        stroke(c, line((x0 + (x1 - x0) * f, y0 + (y1 - y0) * f), (x0 + (x1 - x0) * (f + 0.08), y0 + (y1 - y0) * (f + 0.08))), WHITE, 3, 0.4 * a, 0.5)


def sc_split(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0, W / 2, 980, punch(t, T_FIFTY, 14, 0.35), t):
        twin(c, 300, 1120, 0.9, t, 1.0, old=0.0,
             label="+5 YEARS" if t >= T_FIVE else None, lab_col=SHIPC)
        twin(c, 760, 1120, 0.9, t, 1.0, old=seg(t, T_FIFTY, T_FIFTY + 0.5),
             label="+50 YEARS" if t >= T_FIFTY else None, lab_col=GOLD)
        clockface(c, 300, 760, 70, 0.08 * seg(t, S[1], S[2]), 1.0, SHIPC)
        clockface(c, 760, 760, 70, 0.8 * seg(t, S[1], S[2]), 1.0, GOLD)
        text(c, "YOU", 300, 1290, 40, SHIPC, seg(t, T_FIVE, T_FIVE + 0.3), wt_="ExtraBold")
        text(c, "YOUR TWIN", 760, 1290, 40, GOLD, seg(t, T_FIFTY, T_FIFTY + 0.3), wt_="ExtraBold")
    cap(c, "YOU AGE 5. YOUR TWIN AGES 50.", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[2], S[4]), W / 2, 980, punch(t, T_TURN, 14, 0.35) + punch(t, T_YOUNG, 12, 0.3), t):
        # the trip: Earth -> star, then a U-turn back. Only the traveller turns around.
        globe_tiny(c, 180, 1100, 46, t, 1.0)
        star_pt(c, W - 160, 760, 36, t, 1.0)
        tk = seg(t, S[2], T_TURN)
        ship(c, 180 + (W - 340) * min(tk, 1), 1100 - 340 * min(tk, 1), 0.6, t, 1.0, flip=False)
        if t >= T_TURN:                                         # the turnaround arc
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(W - 320, 620, W - 40, 900), -60, 300)
            stroke(c, arc, RED, 6, seg(t, T_TURN, T_TURN + 0.4), 0.8)
            text(c, "ONLY YOU TURN AROUND", W / 2, 1360, 52, RED, seg(t, T_TURN, T_TURN + 0.4), wt_="Black")
    cap(c, "YOUR CLOCK CRAWLED THE WHOLE TRIP", t, S[2], T_TURN - 0.1, 300, 66, SHIPC)
    cap(c, "THE TURNAROUND BREAKS THE TIE", t, T_TURN, S[5] - 0.08, 300, 70, RED)


def globe_tiny(c, x, y, r, t, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 40, 70), 0.9 * a); stroke(c, gl, (70, 150, 210), 4, a, 0.85)
    land = skia.Path(); land.addOval(skia.Rect.MakeLTRB(x - r * 0.6, y - r * 0.3, x, y + r * 0.3))
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True); fill(c, land, (60, 150, 110), 0.6 * a); c.restore()


def sc_value(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_APART, 14, 0.3), t):
        twin(c, 360, 1120, 0.95, t, 1.0, old=0.0, label="YOU +5" if seg(t, S[5], S[5] + 0.4) > 0 else None, lab_col=SHIPC)
        twin(c, 760, 1120, 0.95, t, 1.0, old=1.0, label="TWIN +50" if seg(t, S[5], S[5] + 0.4) > 0 else None, lab_col=GOLD)
        if t >= T_APART:
            text(c, "DECADES APART", W / 2, 700, 60, WHITE, seg(t, T_APART, T_APART + 0.4), wt_="Black")
    cap(c, "SAME BIRTHDAY...", t, S[5], T_APART - 0.1, 300, 100, WHITE)
    cap(c, "...DECADES APART IN TIME", t, T_APART, T_NEXT - 0.1 if TEASE else END, 300, 82, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_split), (S[2] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_STAR, "whoosh"), (S[1] - 0.04, "cut"), (T_FIFTY, "land"), (S[2] - 0.04, "cut"),
         (T_TURN, "ding"), (S[5] - 0.04, "cut"), (T_APART, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_STAR - 0.3, T_STAR + 0.3), hush=(T_FIFTY - 0.1, T_FIFTY + 0.4),
    sheet=[0.0, T_STAR + 0.4, S[1] + 0.3, T_FIVE + 0.4, T_FIFTY + 0.4, S[2] + 0.4, T_TURN + 0.4,
           S[5] + 0.3, T_APART + 0.4])
