# -*- coding: utf-8 -*-
"""WL-249 "Why Did One Twin Come Back Younger From Space?" — Feb 11 2027, A slot. Neon kit episode.

The REAL-science counterpart to WL-248's thought experiment (WL-248 teases straight into it). Spine:
hook (identical twins Scott & Mark Kelly; one flies a year on the ISS) -> fact (Scott landed a few
milliseconds younger than Mark) -> it's the very same time dilation as the movie twin paradox -> but the
station only crawls at ~8 km/s, nothing next to light -> so the gap is milliseconds, not decades ->
value (real twins, real relativity, the faintest whisper of it). Follow + UP NEXT.
Named physics: time dilation (special relativity), real low-Earth-orbit case. ISS v~7.66 km/s ->
velocity dilation ~28 us/day -> ~a few ms over 340 days; v/c ~ 2.6e-5 so the effect is tiny but real.
"""
SPEC = {
    "id": "WL-249", "slug": "twins-study",
    "title": "Why Did One Twin Come Back Younger From Space?",
    "lines": [
        "Two identical twins. One spends a year in space. The other stays home.",
        "Scott Kelly landed a few milliseconds younger than his twin, Mark.",
        "It is the very same time dilation that ages one movie twin slower than the other.",
        "But the station only crawls at eight kilometers a second, nothing next to light.",
        "So the gap isn't decades. It is thinner than the blink of an eye.",
        "Real twins, real relativity, just the faintest whisper of it.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "NASA twins Scott & Mark Kelly; Scott spent ~340 days on the ISS (One-Year Mission, 2015-16)",
        "Time dilation (special relativity): ISS orbital v ~= 7.66 km/s -> velocity slowdown ~28 us/day",
        "~340 days -> net a few ms younger (SR slowdown dominates the smaller GR speed-up in low orbit)",
        "v/c ~= 2.6e-5, so the Lorentz effect is real but minuscule, unlike the near-light twin paradox",
    ],
    "next_tease": "15 SECONDS IN SPACE, NO SUIT?",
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
T_YEAR = CW("space", S[0], S[0] + 1.3)
T_LAND = CW("landed", S[1], S[1] + 0.5)
T_YOUNG = CW("younger", S[1], S[1] + 1.4)
T_SAME = CW("same", S[2], S[2] + 0.7)
T_CRAWL = CW("crawls", S[3], S[3] + 0.9)
T_LIGHT = CW("nothing", S[3], S[3] + 2.2)   # whisper writes "light" as "life"; key off the clean prior word
T_GAP = CW("decades", S[4], S[4] + 0.6)
T_BLINK = CW("blink", S[4], S[4] + 1.9)
T_WHISP = CW("whisper", S[5], S[5] + 1.4)

SCOTTC = CYAN     # the twin in orbit
MARKC = GOLD      # the twin on Earth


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


def twin(c, x, y, s, t, a=1.0, label=None, lab_col=WHITE):
    N.character(c, x, y, s, t, a)
    if label:
        text(c, label, x, y + 70 * s, 48, lab_col, a, wt_="Black")


def station(c, x, y, s, t, a=1.0):
    """A compact ISS glyph: core truss with two solar wings."""
    c.save(); c.translate(x, y)
    stroke(c, line((-70 * s, 0), (70 * s, 0)), (200, 215, 235), 7 * s, a, 0.9)      # truss
    body = skia.Rect.MakeLTRB(-18 * s, -14 * s, 18 * s, 14 * s)
    fill(c, (lambda p: (p.addRect(body), p)[1])(skia.Path()), (26, 34, 66), 0.95 * a)
    stroke(c, (lambda p: (p.addRect(body), p)[1])(skia.Path()), SCOTTC, 5 * s, a, 0.9)
    for sgn in (-1, 1):                                                              # solar wings
        w = skia.Rect.MakeLTRB(sgn * 70 * s - 46 * s if sgn < 0 else sgn * 70 * s,
                               -34 * s, sgn * 70 * s if sgn < 0 else sgn * 70 * s + 46 * s, 34 * s)
        fill(c, (lambda p: (p.addRect(w), p)[1])(skia.Path()), (30, 60, 110), 0.8 * a)
        stroke(c, (lambda p: (p.addRect(w), p)[1])(skia.Path()), (120, 180, 230), 3 * s, a, 0.7)
    c.restore()


def globe(c, x, y, r, t, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 40, 70), 0.92 * a); stroke(c, gl, (70, 150, 210), 4, a, 0.85)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    land = skia.Path(); land.addOval(skia.Rect.MakeLTRB(x - r * 0.6, y - r * 0.35, x + r * 0.1, y + r * 0.3))
    fill(c, land, (60, 150, 110), 0.6 * a)
    land2 = skia.Path(); land2.addOval(skia.Rect.MakeLTRB(x + r * 0.2, y - r * 0.1, x + r * 0.7, y + r * 0.5))
    fill(c, land2, (60, 150, 110), 0.5 * a)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_YEAR, 12, 0.3), t):
        twin(c, 320, 1120, 0.9, t, 1.0, label="SCOTT" if t >= S[0] + 0.5 else None, lab_col=SCOTTC)
        twin(c, 560, 1120, 0.9, t, 1.0, label="MARK" if t >= S[0] + 0.5 else None, lab_col=MARKC)
        yk = seg(t, T_YEAR - 0.6, T_YEAR + 0.5)                                      # Scott rises to orbit
        if yk > 0:
            globe(c, 300, 1450, 150, t, yk)
            station(c, 820, 780 + 260 * (1 - yk), 1.0, t, yk)
            stroke(c, circle(300, 1450, 720), (120, 180, 230), 2, 0.4 * yk, 0.4)     # orbit arc hint
    cap(c, "TWO IDENTICAL TWINS", t, S[0] + 0.1, T_YEAR - 0.1, 300, 86, WHITE)
    cap(c, "ONE SPENDS A YEAR IN SPACE", t, T_YEAR, S[1] - 0.08, 300, 80, SCOTTC)


def sc_fact(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0, W / 2, 980, punch(t, T_YOUNG, 14, 0.35), t):
        twin(c, 320, 1150, 0.9, t, 1.0, label="SCOTT" if t >= S[1] + 0.3 else None, lab_col=SCOTTC)
        station(c, 320, 820, 0.7, t, 1.0)
        twin(c, 760, 1150, 0.9, t, 1.0, label="MARK" if t >= S[1] + 0.3 else None, lab_col=MARKC)
        globe(c, 760, 820, 70, t, 1.0)
        clockface(c, 320, 560, 62, 0.50 * seg(t, S[1], S[2]) - 0.004 * seg(t, T_YOUNG, S[2]), 1.0, SCOTTC)
        clockface(c, 760, 560, 62, 0.50 * seg(t, S[1], S[2]), 1.0, MARKC)
        if t >= T_YOUNG:
            text(c, "A FEW ms YOUNGER", W / 2, 1360, 54, WHITE, seg(t, T_YOUNG, T_YOUNG + 0.4), wt_="Black")
    cap(c, "SCOTT LANDED YOUNGER THAN MARK", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_LIGHT, 12, 0.3), t):
        # to-scale speed bar: light fills the frame; the ISS speed is a single dot at the far left.
        bx0, bx1, by = 150, W - 150, 980
        lk = seg(t, S[3], T_LIGHT + 0.3)
        stroke(c, line((bx0, by), (bx0 + (bx1 - bx0) * min(lk, 1), by)), (255, 240, 170), 16, 1.0, 0.9)
        text(c, "LIGHT  300,000 km/s", W / 2, by - 70, 50, (255, 240, 170), seg(t, T_LIGHT, T_LIGHT + 0.4), wt_="ExtraBold")
        ck = seg(t, S[3], T_CRAWL + 0.3)
        if ck > 0:
            c.drawCircle(bx0, by + 110, 9 * ck, skia.Paint(AntiAlias=True, Color=col(SCOTTC, ck)))
            text(c, "STATION  8 km/s", bx0 + 220, by + 110, 42, SCOTTC, seg(t, T_CRAWL, T_CRAWL + 0.4), wt_="ExtraBold")
            stroke(c, line((bx0, by + 110), (bx0 + 160, by + 110)), SCOTTC, 3, 0.5 * ck, 0.5)
    cap(c, "ORBIT CRAWLS, LIGHT SPRINTS", t, S[3], T_LIGHT - 0.1, 300, 74, SCOTTC)
    cap(c, "SO THE EFFECT IS TINY", t, T_LIGHT, S[4] - 0.08, 300, 80, (255, 240, 170))


def sc_value(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, S[4], END), W / 2, 980, punch(t, T_BLINK, 14, 0.3) + punch(t, T_WHISP, 12, 0.3), t):
        twin(c, 360, 1150, 0.95, t, 1.0, label="SCOTT" if seg(t, S[4], S[4] + 0.4) > 0 else None, lab_col=SCOTTC)
        twin(c, 720, 1150, 0.95, t, 1.0, label="MARK" if seg(t, S[4], S[4] + 0.4) > 0 else None, lab_col=MARKC)
        if t >= T_GAP:   # decades crossed out, milliseconds stands
            text(c, "DECADES", 360, 680, 52, DIM, seg(t, T_GAP, T_GAP + 0.3), wt_="Black")
            stroke(c, line((250, 680), (470, 680)), RED, 6, seg(t, T_GAP + 0.1, T_GAP + 0.4), 0.9)
        if t >= T_BLINK:
            text(c, "MILLISECONDS", 720, 680, 52, WHITE, seg(t, T_BLINK, T_BLINK + 0.4), wt_="Black")
    cap(c, "NOT DECADES...", t, S[4], T_BLINK - 0.1, 300, 100, WHITE)
    cap(c, "...A WHISPER OF RELATIVITY", t, T_BLINK, T_NEXT - 0.1 if TEASE else END, 300, 78, SCOTTC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[3] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_YEAR, "whoosh"), (S[1] - 0.04, "cut"), (T_YOUNG, "land"), (S[3] - 0.04, "cut"),
         (T_LIGHT, "whoosh"), (S[4] - 0.04, "cut"), (T_BLINK, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_YEAR - 0.3, T_YEAR + 0.3), hush=(T_YOUNG - 0.1, T_YOUNG + 0.4),
    sheet=[0.0, T_YEAR + 0.4, S[1] + 0.3, T_YOUNG + 0.4, S[3] + 0.3, T_LIGHT + 0.4,
           S[4] + 0.3, T_BLINK + 0.4, T_WHISP + 0.3])
