# -*- coding: utf-8 -*-
"""WL-258 "What If You Could Hear the Sun?" — Feb 15 2027, B slot. Neon kit episode.

Spine: hook (the Sun is a constant roar you can't hear) -> fact (space is a vacuum, and sound needs a
medium) -> but the Sun is genuinely ringing, packed with trapped sound waves (helioseismology) -> if that
sound could cross the void, it would reach Earth near a hundred decibels -> that's jet-engine loud, from
150 million km away -> value (a silent sky hiding the loudest thing around). Follow + UP NEXT.
Named: vacuum (no medium for sound); helioseismology (the Sun's p-mode oscillations, ~5-min period).
Loudness at Earth ~100+ dB if the vacuum weren't there (solar-acoustics estimate); jet engine ~120 dB.
"""
SPEC = {
    "id": "WL-258", "slug": "hear-the-sun",
    "title": "What If You Could Hear the Sun?",
    "lines": [
        "The Sun is a constant, violent roar. You just can't hear it.",
        "Space is a vacuum, and sound needs stuff to travel through.",
        "But the Sun really is ringing, packed with trapped sound waves.",
        "If that sound could cross the void, it would reach Earth near a hundred decibels.",
        "That's standing by a jet engine, from 150 million kilometers away.",
        "A silent sky, hiding the loudest thing around.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Sound needs a medium; space is a near-vacuum, so the Sun's sound never reaches us",
        "The Sun oscillates with trapped acoustic waves (helioseismology; p-modes, ~5-min period)",
        "If the vacuum weren't there, solar sound at Earth ~100+ dB (solar-acoustics estimate)",
        "Jet engine ~120 dB; distance to the Sun ~150 million km (1 AU) -> still deafening in that estimate",
    ],
    "next_tease": "WHY NAILS FALL OFF IN SPACE?",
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
T_ROAR = CW("roar", S[0], S[0] + 0.7)
T_HEAR = CW("hear", S[0], S[0] + 2.0)
T_VAC = CW("vacuum", S[1], S[1] + 0.7)
T_MED = CW("travel", S[1], S[1] + 1.7)
T_RING = CW("ringing", S[2], S[2] + 0.9)
T_WAVES = CW("waves", S[2], S[2] + 2.0)
T_HUND = CW("hundred", S[3], S[3] + 2.2)
T_JET = CW("jet", S[4], S[4] + 0.6)
T_AWAY = CW("away", S[4], S[4] + 2.0)
T_SILENT = CW("silent", S[5], S[5] + 0.5)
T_LOUD = CW("loudest", S[5], S[5] + 1.3)

SUNC = (255, 200, 90)
SUNCORE = (255, 235, 170)
WAVEC = (255, 170, 90)


# ------------------------------------------------------------------ local props
def sun(c, x, y, r, t, a=1.0, ring=0.0):
    glow_blob(c, x, y, r * 2.1, SUNC, 0.35 * a)
    for i in range(10):
        ang = i * math.pi / 5 + t * 0.3
        rr = r * (1.08 + 0.1 * math.sin(t * 3 + i))
        stroke(c, line((x + math.cos(ang) * r, y + math.sin(ang) * r), (x + math.cos(ang) * rr * 1.18, y + math.sin(ang) * rr * 1.18)), SUNC, 4, a, 0.6)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(SUNC, a)))
    c.drawCircle(x, y, r * 0.7, skia.Paint(AntiAlias=True, Color=col(SUNCORE, 0.8 * a)))
    if ring > 0:                                                                 # internal standing-wave ripples
        for k in range(3):
            rr = r * (0.3 + 0.22 * k)
            stroke(c, circle(x, y, rr), (255, 150, 90), 3, ring * a * (0.8 - 0.2 * k), 0.6)


def soundwaves(c, x, y, t, a=1.0, rmax=520, blocked_r=None):
    for k in range(5):
        rr = ((t * 160 + k * 110) % rmax)
        aa = a * (1 - rr / rmax)
        if blocked_r is not None and rr > blocked_r:
            continue
        stroke(c, circle(x, y, rr), WAVEC, 5, aa, 0.6)


def mute(c, x, y, s, a=1.0):
    sp = skia.Path(); sp.addRect(skia.Rect.MakeLTRB(x - 16 * s, y - 12 * s, x - 4 * s, y + 12 * s))
    fill(c, sp, WHITE, a); fill(c, poly((x - 4 * s, y - 12 * s), (x + 14 * s, y - 26 * s), (x + 14 * s, y + 26 * s), (x - 4 * s, y + 12 * s)), WHITE, a)
    stroke(c, line((x - 26 * s, y - 26 * s), (x + 30 * s, y + 26 * s)), RED, 6, a, 0.95)


def db_bar(c, x, y, w, h, frac, color, label, val, a=1.0):
    stroke(c, (lambda p: (p.addRect(skia.Rect.MakeLTRB(x, y - h, x + w, y)), p)[1])(skia.Path()), DIM, 3, a, 0.4)
    fill(c, (lambda p: (p.addRect(skia.Rect.MakeLTRB(x, y - h * frac, x + w, y)), p)[1])(skia.Path()), color, 0.9 * a)
    text(c, label, x + w / 2, y + 44, 32, color, a, wt_="ExtraBold")
    text(c, val, x + w / 2, y - h * frac - 30, 36, color, a, wt_="Black")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_ROAR, 12, 0.3), t):
        sun(c, W / 2, 920, 220, t, 1.0)
        soundwaves(c, W / 2, 920, t, seg(t, T_ROAR, S[1]))
        if t >= T_HEAR:
            mute(c, W / 2, 1360, 2.0, seg(t, T_HEAR, T_HEAR + 0.4))
            text(c, "BUT SILENT TO US", W / 2, 1480, 44, WHITE, seg(t, T_HEAR, T_HEAR + 0.4), wt_="Black")
    cap(c, "THE SUN ROARS...", t, S[0] + 0.1, T_HEAR - 0.1, 300, 96, SUNC)
    cap(c, "...YOU JUST CAN'T HEAR IT", t, T_HEAR, S[1] - 0.08, 300, 74, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_VAC, 12, 0.3), t):
        sun(c, 300, 760, 130, t, 1.0)
        # sound waves from the sun stop at the vacuum boundary
        soundwaves(c, 300, 760, t, 1.0, rmax=360, blocked_r=200)
        stroke(c, line((560, 420), (560, 1340)), (120, 150, 200), 4, 0.5, 0.4)   # vacuum boundary
        text(c, "VACUUM", 760, 600, 40, (150, 180, 220), seg(t, S[1] + 0.2, S[1] + 0.6), wt_="ExtraBold")
        if t >= T_VAC:
            text(c, "NO MEDIUM", 740, 980, 48, RED, seg(t, T_VAC, T_VAC + 0.4), wt_="Black")
            text(c, "SOUND CAN'T CROSS", 740, 1050, 36, DIM, seg(t, T_MED, T_MED + 0.4), wt_="ExtraBold")
    cap(c, "SPACE IS A VACUUM", t, S[1], S[2] - 0.08, 300, 86, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[2], S[3]), W / 2, 980, punch(t, T_WAVES, 12, 0.3) + punch(t, T_HUND, 14, 0.35), t):
        sun(c, W / 2, 860, 240, t, 1.0, ring=seg(t, T_RING, S[3]))
        if t >= T_WAVES:
            text(c, "HELIOSEISMOLOGY", W / 2, 1230, 44, SUNCORE, seg(t, T_WAVES, T_WAVES + 0.4), wt_="Black")
            text(c, "the Sun rings like a bell", W / 2, 1290, 32, DIM, seg(t, T_WAVES, T_WAVES + 0.4), wt_="ExtraBold")
        if t >= T_HUND:
            text(c, "≈ 100 dB AT EARTH", W / 2, 500, 50, GOLD, seg(t, T_HUND, T_HUND + 0.4), wt_="Black")
    cap(c, "IT'S PACKED WITH SOUND", t, S[2], T_HUND - 0.1, 300, 82, SUNC)
    cap(c, "LOUD ENOUGH TO REACH US", t, T_HUND, S[4] - 0.08, 300, 72, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_JET, 12, 0.3) + punch(t, T_LOUD, 12, 0.3), t):
        db_bar(c, 300, 1200, 150, 520, seg(t, S[4], S[4] + 0.6) * 0.83, GOLD, "SUN AT EARTH", "~100 dB", 1.0)
        if t >= T_JET:
            db_bar(c, 640, 1200, 150, 520, seg(t, T_JET, T_JET + 0.5), RED, "JET ENGINE", "~120 dB", 1.0)
            text(c, "FROM 150 MILLION km", W / 2, 640, 44, WHITE, seg(t, T_AWAY, T_AWAY + 0.4), wt_="Black")
    cap(c, "AS LOUD AS A JET ENGINE", t, S[4], T_LOUD - 0.1, 300, 74, GOLD)
    cap(c, "A SILENT SKY, HIDING A ROAR", t, T_LOUD, T_NEXT - 0.1 if TEASE else END, 300, 66, SUNC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_ROAR, "riser"), (T_HEAR, "ding"), (S[1] - 0.04, "cut"), (T_VAC, "land"),
         (S[2] - 0.04, "cut"), (T_HUND, "ding"), (S[4] - 0.04, "cut"), (T_JET, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[4], "C"), (S[4], END + 1, "G")],
    riser=(T_ROAR - 0.3, T_HEAR - 0.2), hush=(T_VAC - 0.1, T_VAC + 0.4),
    sheet=[0.0, T_ROAR + 0.5, T_HEAR + 0.4, S[1] + 0.3, T_VAC + 0.4, S[2] + 0.3,
           T_WAVES + 0.4, T_HUND + 0.4, S[4] + 0.4, T_JET + 0.5])
