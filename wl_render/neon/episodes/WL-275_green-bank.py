# -*- coding: utf-8 -*-
"""WL-275 "Why Is Wi-Fi Banned in One US Town?" — Feb 24 2027, A slot. Neon kit episode.

Spine: a US town where Wi-Fi is banned -> Green Bank WV next to a giant radio telescope -> 100 m dish hears faint whispers from space -> one router would drown them -> National Radio Quiet Zone ~34,000 km^2 -> a town offline to hear the universe.
"""
SPEC = {
    "id": "WL-275", "slug": "green-bank",
    "title": "Why Is Wi-Fi Banned in One US Town?",
    "lines": [
        "In one American town, Wi-Fi is banned, and cell phones barely work.",
        "Green Bank, West Virginia, sits beside one of the biggest radio telescopes on Earth.",
        "Its dish is a hundred metres wide, listening for whispers from deep space.",
        "Those signals are so faint that a single Wi-Fi router nearby would drown them out.",
        "So a radio quiet zone of thirty-four thousand square kilometres keeps our noise away.",
        "A whole town went offline, just to hear the universe.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Green Bank, WV: Wi-Fi and other interfering transmitters restricted near the observatory (WV Radio Astronomy Zoning Act)",
        "Green Bank Telescope: 100 x 110 m dish, largest fully steerable radio telescope (NRAO/GBO)",
        "National Radio Quiet Zone (1958): ~13,000 sq mi ~ 34,000 km^2 (FCC/NRAO)",
        "Cosmic radio signals are many orders of magnitude weaker than nearby consumer transmitters",
    ],
    "next_tease": "WHAT IF THE OCEANS WERE FRESH WATER?",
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


T_BAN = CW("banned", S[0], S[0] + 1.6)
T_TEL = CW("telescope", S[1], S[1] + 3.2)
T_HUND = CW("wide", S[2], S[2] + 1.3)
T_ROUT = CW("router", S[3], S[3] + 2.4)
T_QUIET = CW("quiet", S[4], S[4] + 1.0)
T_UNI = CW("universe", S[5], S[5] + 2.2)

DISH = (210, 220, 240)


def wifi(c, x, y, s, a=1.0, color=CYAN, crossed=0.0):
    for i, r in enumerate((0.35, 0.7, 1.05)):
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r * s, y - r * s, x + r * s, y + r * s), 225, 90)
        stroke(c, p, color, s * 0.12, a, 0.5)
    c.drawCircle(x, y - s * 0.02, s * 0.1, skia.Paint(AntiAlias=True, Color=col(color, a)))
    if crossed > 0:
        stroke(c, line((x - s * 0.9, y - s * 1.1), (x + s * 0.9, y + s * 0.2)), RED, s * 0.12, 1.0, 0.6, trim=(0, crossed))


def dish(c, x, y, s, a=1.0):
    # pedestal
    stroke(c, poly((x - s * 0.5, y + s * 1.1), (x, y + s * 0.15), (x + s * 0.5, y + s * 1.1), close=False), DISH, 8, a, 0.3)
    stroke(c, line((x - s * 0.7, y + s * 1.1), (x + s * 0.7, y + s * 1.1)), DISH, 8, a, 0.3)
    # bowl (tilted up-right)
    p = skia.Path(); p.moveTo(x - s * 1.0, y - s * 0.2)
    p.quadTo(x - s * 0.1, y + s * 0.6, x + s * 0.7, y - s * 0.9)
    p.quadTo(x - s * 0.05, y - s * 0.15, x - s * 1.0, y - s * 0.2)
    fill(c, p, DISH, 0.25 * a); stroke(c, p, DISH, 6, a, 0.5)
    # feed arm
    stroke(c, line((x + s * 0.55, y - s * 0.75), (x + s * 0.2, y - s * 1.3)), DISH, 5, a, 0.3)
    c.drawCircle(x + s * 0.2, y - s * 1.3, s * 0.07, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))


def house(c, x, y, s, a=1.0, lit=1.0):
    p = poly((x - s, y), (x - s, y - s), (x, y - s * 1.7), (x + s, y - s), (x + s, y))
    fill(c, p, (40, 50, 90), a); stroke(c, p, DIM, 3, a, 0.2)
    c.drawRect(skia.Rect.MakeLTRB(x - s * 0.3, y - s * 0.7, x + s * 0.3, y - s * 0.3),
               skia.Paint(AntiAlias=True, Color=col(GOLD, a * lit)))


def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.1, 0.5)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 170, 680, W / 2 + 170, 1260), 40, 40)
    fill(c, p, (30, 36, 70), a); stroke(c, p, WHITE, 5, a, 0.4)
    wifi(c, W / 2, 1020, 200, a, CYAN, seg(t, T_BAN, T_BAN + 0.35))
    if t >= T_BAN:
        text(c, "WI-FI: BANNED", W / 2, 1380, 60, RED, seg(t, T_BAN, T_BAN + 0.3), wt_="Black")
    cap(c, "A TOWN WITH NO WI-FI", t, 0.1, S[1] - 0.08, 300, 60, WHITE)


def sc_dish(c, t):
    stage(c, t, ground=False)
    dish(c, 640, 900, 280, seg(t, S[1] + 0.1, S[1] + 0.5))
    for i, x in enumerate((140, 250, 360)):
        house(c, x, 1300, 45, seg(t, S[1] + 0.3 + i * 0.1, S[1] + 0.6 + i * 0.1))
    text(c, "GREEN BANK, WEST VIRGINIA", W / 2, 1450, 40, WHITE, seg(t, S[1] + 0.3, S[1] + 0.7), wt_="Black")
    if t >= T_TEL:
        text(c, "GREEN BANK TELESCOPE", W / 2, 450, 46, GOLD, seg(t, T_TEL, T_TEL + 0.3), wt_="Black")
    cap(c, "THE REASON: A GIANT EAR", t, S[1], S[2] - 0.08, 300, 58, WHITE)


def sc_whisper(c, t):
    stage(c, t, ground=False)
    dish(c, 560, 1080, 280, 1.0)
    # faint signal from deep space
    for i in range(3):
        ph = ((t - S[2]) * 0.6 + i / 3) % 1.0
        p = skia.Path()
        for j in range(30):
            xx = 950 - ph * 500 - j * 8
            yy = 520 + ph * 420 + j * 7 + 10 * math.sin(j * 0.9)
            if j == 0: p.moveTo(xx, yy)
            else: p.lineTo(xx, yy)
        stroke(c, p, CYAN, 3, 0.45, 0.6)
    dim_arrow(c, 290, 840, 1470, "100 m DISH", GOLD, seg(t, T_HUND, T_HUND + 0.5), px=44)
    cap(c, "LISTENING TO DEEP SPACE", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_router(c, t):
    stage(c, t, ground=False)
    # tiny cosmic whisper
    p = skia.Path()
    for j in range(80):
        xx = 120 + j * 10.5; yy = 780 + 4 * math.sin(j * 0.7 + t * 4)
        if j == 0: p.moveTo(xx, yy)
        else: p.lineTo(xx, yy)
    stroke(c, p, CYAN, 3, seg(t, S[3], S[3] + 0.3), 0.6)
    text(c, "SIGNAL FROM SPACE", W / 2, 700, 40, CYAN, seg(t, S[3], S[3] + 0.3), wt_="Black")
    if t >= T_ROUT - 0.3:
        a = seg(t, T_ROUT - 0.3, T_ROUT + 0.2)
        q = skia.Path()
        for j in range(80):
            xx = 120 + j * 10.5; yy = 1130 + 150 * math.sin(j * 0.55 + t * 6)
            if j == 0: q.moveTo(xx, yy)
            else: q.lineTo(xx, yy)
        stroke(c, q, RED, 6, a, 0.8)
        text(c, "ONE WI-FI ROUTER", W / 2, 1360, 46, RED, a, wt_="Black")
        text(c, "DROWNS IT OUT", W / 2, 1430, 40, WHITE, seg(t, T_ROUT + 0.2, T_ROUT + 0.5), wt_="ExtraBold")
    cap(c, "TOO FAINT TO COMPETE", t, S[3], S[4] - 0.08, 300, 58, WHITE)


def sc_zone(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[4] + 0.1, T_QUIET + 0.6)
    stroke(c, circle(W / 2, 980, 380 * eout(k)), GOLD, 6, 1.0, 0.7, dash=[22, 14])
    fill(c, circle(W / 2, 980, 380 * eout(k)), GOLD, 0.06)
    dish(c, W / 2, 960, 110, 1.0)
    if t >= T_QUIET:
        text(c, "RADIO QUIET ZONE", W / 2, 1440, 52, GOLD, seg(t, T_QUIET, T_QUIET + 0.3), wt_="Black")
        text(c, "≈ 34,000 km²", W / 2, 1520, 46, WHITE, seg(t, T_QUIET + 0.2, T_QUIET + 0.5), wt_="Black")
    cap(c, "A NO-NOISE BUBBLE", t, S[4], S[5] - 0.08, 300, 60, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    dish(c, 720, 960, 220, 1.0)
    for i, x in enumerate((150, 270, 390)):
        house(c, x, 1300, 50, 1.0, 1.0 - seg(t, S[5] + 0.3 + i * 0.15, S[5] + 0.5 + i * 0.15))
    if t >= T_UNI - 0.3:
        text(c, "OFFLINE, TO HEAR", W / 2, 450, 50, WHITE, seg(t, T_UNI - 0.3, T_UNI), wt_="Black")
        text(c, "THE UNIVERSE", W / 2, 530, 66, GOLD, seg(t, T_UNI, T_UNI + 0.3),
             0.8 + 0.2 * back(seg(t, T_UNI, T_UNI + 0.35)), wt_="Black")
    cap(c, "A TOWN THAT LISTENS", t, S[5], S[6] - 0.02, 300, 60, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_dish), (S[2] - 0.04, sc_whisper), (S[3] - 0.04, sc_router),
          (S[4] - 0.04, sc_zone), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_BAN, "land"), (S[1] - 0.04, "cut"), (T_TEL, "ding"), (S[2] - 0.04, "cut"),
         (T_HUND, "ding"), (S[3] - 0.04, "cut"), (T_ROUT, "whoosh"), (S[4] - 0.04, "cut"), (T_QUIET, "ding"),
         (S[5] - 0.04, "cut"), (T_UNI, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_ROUT - 0.6, T_ROUT), hush=(T_UNI - 0.1, T_UNI + 0.5),
    sheet=[0.8, T_BAN + 0.5, T_TEL + 0.5, T_HUND + 0.6, T_ROUT + 0.6, T_QUIET + 0.6, T_UNI + 0.5])
