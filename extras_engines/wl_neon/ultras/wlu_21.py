# -*- coding: utf-8 -*-
"""WL-N21 (neon ultra, April 2027, WL-E41): an Arctic tern flies about 70,000 km a year; in a lifetime that is about
three trips to the Moon and back.

Fact: geolocators on Arctic terns from Greenland and Iceland showed an average round trip of about 70,900 km a year
between the Arctic and the Weddell Sea, the longest animal migration known. Over a ~30-year life that is about
2.4 million km, roughly three return trips to the Moon (384,400 km each way).
Source: Egevang C. et al., "Tracking of Arctic terns Sterna paradisaea reveals longest animal migration",
PNAS 107, 2078 (2010).
New this episode: pole-to-pole loop drawn on a neon globe, then three Earth-Moon return arcs stacking up.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N21", "arctic-tern-moon"
TITLE = "What If You Flew Like an Arctic Tern? 🐦"
LINES = ["It flies 70,000 kilometres every year.", "In its life, that's three trips to the Moon and back!"]
GAP = [0.45, 0.0]
SPEED = 1.0
HOOK = [("WHAT IF YOU FLEW", WHITE), ("LIKE AN ARCTIC TERN?", GOLD)]
CHORDS = [K.F, K.C, K.Am]
FOLLOW_REASON = "NEXT: A FISH WITH CLEAR BLOOD"


def HOOK_OUT(): return K.S[0] + 0.1


def T_70(): return K.wt("70", "seventy", after=K.S[0])
def T_THREE(): return K.wt("three", "3", after=K.S[1])


def tern(c, x, y, s, t, ang=0.0, a=1.0):
    """neon tern: slim body, long swept wings flapping, forked tail"""
    fl = math.sin(t * 14)
    c.save(); c.translate(x, y); c.rotate(math.degrees(ang))
    K.stroke(c, line((-40 * s, 0), (40 * s, 0)), WHITE, 5 * s, a, 1.0)
    K.stroke(c, line((-40 * s, 0), (-70 * s, -14 * s)), WHITE, 4 * s, a, 0.8)
    K.stroke(c, line((-40 * s, 0), (-70 * s, 14 * s)), WHITE, 4 * s, a, 0.8)
    for sg in (-1, 1):
        K.stroke(c, K.poly((0, 0), (-10 * s, sg * (50 + 20 * fl) * s), (-50 * s, sg * (70 + 26 * fl) * s), close=False), WHITE, 4 * s, a, 0.9)
    K.stroke(c, line((40 * s, 0), (58 * s, 4 * s)), GOLD, 4 * s, a, 0.9)
    c.restore()


def sc_globe(c, t):
    """a neon globe; the tern draws its yearly loop from the Arctic to Antarctica and back"""
    K.stage(c, t, ground=False)
    t7 = T_70()
    R = 330; cx, cy = W / 2, 960
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), cx, cy, K.punch(t, t7, 7), t):
        fill(c, circle(cx, cy, R), CYAN, 0.08); K.stroke(c, circle(cx, cy, R), CYAN, 6, 1.0, 1.0)
        for lat in (-60, -30, 0, 30, 60):
            ry = R * math.sin(math.radians(lat)); rx = R * math.cos(math.radians(lat))
            p = K.skia.Path(); p.addOval(K.skia.Rect.MakeXYWH(cx - rx, cy - ry - rx * 0.08, 2 * rx, rx * 0.16))
            K.stroke(c, p, DIM, 2.5, 0.6, 0.4, core=False)
        K.text(c, "ARCTIC", cx, cy - R - 50, 44, WHITE, 1.0, wt_="ExtraBold")
        K.text(c, "ANTARCTICA", cx, cy + R + 56, 44, WHITE, 1.0, wt_="ExtraBold")
        k = seg(t, 0.2, t7 + 0.7)
        pts = []
        for i in range(81):                                               # pole -> pole -> pole loop
            u = i / 80 * k
            th = u * 2 * math.pi
            pts.append((cx + 0.55 * R * math.sin(th) * (1.0 if u < 0.5 else 0.8), cy - 0.92 * R * math.cos(th)))
        if len(pts) > 1:
            p = K.skia.Path(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            K.stroke(c, p, GOLD, 6, 1.0, 1.1)
            (x0, y0), (x1, y1) = pts[-2], pts[-1]
            tern(c, x1, y1, 1.0, t, math.atan2(y1 - y0, x1 - x0))


def sc_moon(c, t):
    """Earth on the left, the Moon on the right: three return trips stack up as arcs"""
    K.stage(c, t, ground=False)
    t3 = T_THREE()
    ex, mx, y = 170, 910, 1060
    with K.cam(c, 1.0, W / 2, 960, K.punch(t, t3, 10), t):
        fill(c, circle(ex, y, 90), CYAN, 0.15); K.stroke(c, circle(ex, y, 90), CYAN, 6, 1.0, 1.1)
        fill(c, circle(mx, y, 50), WHITE, 0.10); K.stroke(c, circle(mx, y, 50), WHITE, 5, 1.0, 1.0)
        K.text(c, "EARTH", ex, y + 150, 44, CYAN, 1.0, wt_="ExtraBold")
        K.text(c, "MOON", mx, y + 150, 44, WHITE, 1.0, wt_="ExtraBold")
        for j in range(3):
            kj = seg(t, K.S[1] + 0.1 + j * 0.45, K.S[1] + 0.55 + j * 0.45)
            if kj <= 0: continue
            hgt = 160 + j * 110
            p = K.skia.Path(); p.moveTo(ex + 90, y)
            for i in range(1, 41):
                u = i / 40 * kj
                x = lerp(ex + 90, mx - 50, 0.5 - 0.5 * math.cos(2 * math.pi * u)) if u > 0.5 else lerp(ex + 90, mx - 50, 0.5 - 0.5 * math.cos(2 * math.pi * u))
                yy = y - hgt * math.sin(2 * math.pi * u) if u <= 0.5 else y + hgt * 0.5 * math.sin(2 * math.pi * (u - 0.5))
                p.lineTo(x, yy)
            K.stroke(c, p, GOLD, 5, 0.95, 1.0)
            K.text(c, f"{j + 1}", W / 2, y - hgt - 30, 54, GOLD, kj, wt_="Black")
        K.text(c, "384,400 km EACH WAY", W / 2, y + 260, 44, DIM, seg(t, K.S[1], K.S[1] + 0.3), wt_="ExtraBold")


def shots():
    return [(0.0, sc_globe), (K.S[1] - 0.04, sc_moon)]


def captions(c, t):
    K.cap(c, "70,000 KM A YEAR", t, T_70(), K.S[1] - 0.06, 300, 112, WHITE)
    K.cap(c, "3 MOON TRIPS IN A LIFETIME", t, T_THREE(), K.NUDGE_T - 0.08, 330, 92, GOLD)


def cues():
    return [(0.02, "open"), (T_70(), "land"), (K.S[1], "cut"), (T_THREE(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
