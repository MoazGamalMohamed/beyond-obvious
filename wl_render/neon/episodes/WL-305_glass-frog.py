# -*- coding: utf-8 -*-
"""WL-305 "Why Are Glass Frogs See-Through?" -- Mar 11 2027, A slot. Neon kit episode.

Spine: hook (a sleeping glass frog turns almost invisible) -> fact (from below you see bones, gut, beating heart)
-> why (red blood is what would give it away) -> mechanism (asleep, it pulls ~89% of its red cells out of
circulation) -> where (packs them into its mirror-like liver) -> value (packed that tight our blood would clot;
theirs never does). Follow + UP NEXT. Source: Taboada et al., Science 378, 1315 (2022).
"""
SPEC = {
    "id": "WL-305", "slug": "glass-frog",
    "title": "Why Are Glass Frogs See-Through?",
    "lines": [
        "When a glass frog falls asleep, it turns almost invisible.",
        "From below, you can see its bones, its gut, even its beating heart.",
        "The one thing that would give it away is red blood.",
        "So while it sleeps, it pulls almost ninety percent of its red cells out of its blood.",
        "It hides them all inside its mirror-like liver.",
        "Packed that tight, our blood would clot. Theirs never does, and doctors want to know why.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Taboada et al., Science 378, 1315 (2022): sleeping glass frogs (Hyalinobatrachium fleischmanni) remove ~89% of red blood cells from circulation",
        "The red cells are packed into the liver, which is covered by a reflective (guanine) layer; transparency rises 2-3x",
        "The tightly packed cells do not form clots -- of interest for anticoagulant research",
    ],
    "next_tease": "HOW COULD ONE GERM OUTWEIGH THE EARTH?",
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
T_ASLEEP = CW("asleep", S[0], S[0] + 1.0)
T_INVIS = CW("invisible", S[0], S[0] + 2.2)
T_BONES = CW("bones", S[1], S[1] + 1.4)
T_GUT = CW("gut", S[1], S[1] + 2.0)
T_HEART = CW("heart", S[1], S[1] + 3.0)
T_RED = CW("red", S[2], S[2] + 1.6)
T_PULLS = CW("pulls", S[3], S[3] + 1.2)
T_CELLS = CW("cells", S[3], S[3] + 3.0)
T_HIDES = CW("hides", S[4], S[4] + 0.3)
T_MIRROR = CW("mirror", S[4], S[4] + 1.4)
T_CLOT = CW("clot", S[5], S[5] + 1.6)
T_NEVER = CW("never", S[5], S[5] + 2.6)
T_DOCS = CW("doctors", S[5], S[5] + 3.4)

GREEN = (120, 235, 150)
GREEND = (30, 90, 60)
LEAFC = (60, 150, 80)
BLOOD = (235, 50, 70)
BONE = (235, 238, 245)
LIVERC = (190, 205, 225)


def _paint(color, a, style=skia.Paint.kFill_Style, w=0.0):
    return skia.Paint(AntiAlias=True, Color=col(color, a), Style=style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def _pl(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    return p


# frog anatomy in local units (head up), sizes in px at s=1
FRONT = [[(120, -95), (205, -150), (235, -235)], [(-120, -95), (-205, -150), (-235, -235)]]
HIND = [[(115, 175), (265, 95), (200, 285), (300, 345)], [(-115, 175), (-265, 95), (-200, 285), (-300, 345)]]


def _toes(c, x, y, ang, paint, dw):
    for da in (-0.55, 0.0, 0.55):
        ex, ey = x + math.cos(ang + da) * 46, y + math.sin(ang + da) * 46
        c.drawPath(_pl([(x, y), (ex, ey)]), _paint(paint[0], paint[1], skia.Paint.kStroke_Style, 12 + dw))
        c.drawCircle(ex, ey, 11 + dw / 2, _paint(paint[0], paint[1]))


def _shapes(c, color, a, dw):
    """every part of the frog, widened by dw (dw > 0 draws the rim pass)"""
    pf = _paint(color, a)
    c.drawOval(skia.Rect.MakeLTRB(-165 - dw / 2, -170 - dw / 2, 165 + dw / 2, 235 + dw / 2), pf)      # body
    c.drawOval(skia.Rect.MakeLTRB(-135 - dw / 2, -270 - dw / 2, 135 + dw / 2, -60 + dw / 2), pf)      # head
    for ex in (-100, 100):
        c.drawCircle(ex, -228, 48 + dw / 2, pf)                                                            # eye bulges
    for leg in FRONT:
        c.drawPath(_pl(leg), _paint(color, a, skia.Paint.kStroke_Style, 40 + dw))
        x0, y0 = leg[-2]; x1, y1 = leg[-1]
        _toes(c, x1, y1, math.atan2(y1 - y0, x1 - x0), (color, a), dw)
    for leg in HIND:
        c.drawPath(_pl(leg[:2]), _paint(color, a, skia.Paint.kStroke_Style, 62 + dw))
        c.drawPath(_pl(leg[1:3]), _paint(color, a, skia.Paint.kStroke_Style, 44 + dw))
        c.drawPath(_pl(leg[2:]), _paint(color, a, skia.Paint.kStroke_Style, 26 + dw))
        x0, y0 = leg[-2]; x1, y1 = leg[-1]
        _toes(c, x1, y1, math.atan2(y1 - y0, x1 - x0), (color, a), dw)


def leaf(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-8)
    p = skia.Path(); p.moveTo(0, -520); p.cubicTo(380, -330, 380, 330, 0, 560); p.cubicTo(-380, 330, -380, -330, 0, -520); p.close()
    fill(c, p, (22, 60, 40), 0.95 * a); stroke(c, p, LEAFC, 5, a, 0.5)
    stroke(c, line((0, -500), (0, 640)), LEAFC, 5, 0.8 * a, 0.3)
    for k in range(-3, 4):
        yy = k * 120
        for sgn in (-1, 1):
            vp = skia.Path(); vp.moveTo(0, yy); vp.quadTo(sgn * 120, yy - 40, sgn * 250, yy - 140)
            stroke(c, vp, LEAFC, 3, 0.55 * a, 0.2)
    c.restore()


def heart_path(x, y, s):
    p = skia.Path(); p.moveTo(x, y + s * 0.62)
    p.cubicTo(x - s, y - s * 0.25, x - s * 0.55, y - s, x, y - s * 0.42)
    p.cubicTo(x + s * 0.55, y - s, x + s, y - s * 0.25, x, y + s * 0.62); p.close()
    return p


VESSELS = [[(0, -40), (0, 200)], [(0, 40), (110, 160), (240, 105)], [(0, 40), (-110, 160), (-240, 105)],
           [(0, -110), (120, -110), (205, -150)], [(0, -110), (-120, -110), (-205, -150)],
           [(240, 105), (200, 280), (290, 340)], [(-240, 105), (-200, 280), (-290, 340)],
           [(0, -110), (60, -190)], [(0, -110), (-60, -190)]]


def frog(c, x, y, s, t, skin=1.0, bones=0.0, gut=0.0, heart=0.0, blood=0.0, liver=0.0, packed=0.0, eyes_closed=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    # translucent flesh
    c.saveLayerAlpha(None, int(255 * clamp(0.12 + 0.78 * skin)))
    _shapes(c, (70, 170, 100), 1.0, 0)
    c.restore()
    # glowing rim (outline only)
    c.saveLayer(None, None)
    _shapes(c, GREEN, 1.0, 9)
    c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstOut)); _shapes(c, (0, 0, 0), 1.0, 0); c.restore()
    c.restore()
    # eyes (gold irises; lids close as it sleeps)
    for ex in (-100, 100):
        c.drawCircle(ex, -232, 34, _paint((235, 225, 160), 1.0))
        c.drawOval(skia.Rect.MakeLTRB(ex - 22, -240, ex + 22, -224), _paint(BG1, 1.0))
        if eyes_closed > 0:
            c.drawCircle(ex, -232, 35, _paint((50, 130, 80), eyes_closed))
            stroke(c, line((ex - 26, -232), (ex + 26, -232)), GREEN, 3, eyes_closed, 0.3)
    if bones > 0:
        stroke(c, line((0, -200), (0, 175)), BONE, 5, 0.8 * bones, 0.3)                    # spine
        for k in range(7):
            yy = -150 + k * 34
            stroke(c, line((-26, yy), (26, yy)), BONE, 3, 0.6 * bones, 0.2)                  # vertebrae
        stroke(c, poly((-110, 180), (0, 120), (110, 180), close=False), BONE, 4, 0.7 * bones, 0.3)   # pelvis
        for leg in FRONT + HIND:
            stroke(c, _pl(leg), BONE, 4, 0.65 * bones, 0.3)
        stroke(c, circle(0, -175, 80), BONE, 3, 0.4 * bones, 0.2)                              # skull
    if gut > 0:
        g = skia.Path(); g.moveTo(-40, 70)
        for k in range(5):
            g.quadTo(60 - k * 8, 90 + k * 22, -10 + k * 6, 110 + k * 22)
            g.quadTo(-70 + k * 6, 120 + k * 22, -40, 130 + k * 22)
        stroke(c, g, (240, 190, 200), 9, 0.8 * gut, 0.3)
    if blood > 0:
        for v in VESSELS:
            stroke(c, _pl(v), BLOOD, 9, blood, 0.9)
    if liver > 0:
        lv = skia.Path(); lv.addOval(skia.Rect.MakeLTRB(-120, -45, 10, 35)); lv.addOval(skia.Rect.MakeLTRB(-20, -40, 115, 30))
        fill(c, lv, LIVERC, 0.85 * liver); stroke(c, lv, WHITE, 3, liver, 0.6)
        for k in range(3):
            stroke(c, line((-90 + k * 70, -25), (-60 + k * 70, -5)), WHITE, 4, 0.8 * liver, 0.5)   # mirror glints
        if packed > 0:
            rs = np.random.RandomState(305)
            n = int(46 * packed)
            for i in range(n):
                px, py = rs.uniform(-100, 95), rs.uniform(-28, 18)
                c.drawCircle(px, py, 7, _paint(BLOOD, 0.45 * liver))
    if heart > 0:
        beat = 1 + 0.12 * max(0.0, math.sin(t * 2 * math.pi * 1.6)) ** 4
        hp = heart_path(0, -95, 34 * beat)
        fill(c, hp, BLOOD, 0.9 * heart); stroke(c, hp, BLOOD, 3, heart, 0.9)
    c.restore()


def label(c, s, x, y, tx, ty, color, a):
    if a <= 0: return
    stroke(c, line((x, y), (tx, ty)), color, 3, a, 0.4)
    c.drawCircle(x, y, 7, _paint(color, a))
    text(c, s, tx + (60 if tx > x else -60), ty, 36, color, a, wt_="Black")


# ------------------------------------------------------------------ scenes
FX, FY = W / 2, 960


def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 980, punch(t, T_INVIS, 12, 0.35), t):
        leaf(c, W / 2, 1000, 1.0, seg(t, 0.0, 0.4))
        k = smooth(seg(t, T_INVIS - 0.2, T_INVIS + 0.8))
        frog(c, FX, FY, 1.0, t, skin=1 - k, eyes_closed=seg(t, T_ASLEEP, T_ASLEEP + 0.5))
        if t >= T_INVIS:
            text(c, "SEE-THROUGH", W / 2, 1680, 56, GREEN, seg(t, T_INVIS, T_INVIS + 0.4), wt_="Black")
    cap(c, "ASLEEP, IT VANISHES", t, 0.1, S[1] - 0.08, 300, 92, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.06, W / 2, 960, punch(t, T_HEART, 10, 0.3), t):
        leaf(c, W / 2, 1000, 1.0, 1.0)
        frog(c, FX, FY, 1.0, t, skin=0.0, eyes_closed=1.0, bones=seg(t, T_BONES, T_BONES + 0.4),
             gut=seg(t, T_GUT, T_GUT + 0.4), heart=seg(t, T_HEART, T_HEART + 0.3))
        label(c, "BONES", FX + 230, FY - 155, 860, 640, BONE, seg(t, T_BONES, T_BONES + 0.4))
        label(c, "GUT", FX - 10, FY + 130, 230, 1430, (240, 190, 200), seg(t, T_GUT, T_GUT + 0.4))
        label(c, "HEART", FX, FY - 95, 230, 640, BLOOD, seg(t, T_HEART, T_HEART + 0.4))
    cap(c, "BONES, GUT, BEATING HEART", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_blood(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.06, W / 2, 960, punch(t, T_RED, 12, 0.35), t):
        leaf(c, W / 2, 1000, 1.0, 1.0)
        frog(c, FX, FY, 1.0, t, skin=0.0, eyes_closed=1.0, bones=0.6, gut=0.6, heart=1.0,
             blood=seg(t, T_RED, T_RED + 0.4))
        if t >= T_RED:
            text(c, "RED = VISIBLE", W / 2, 1680, 56, BLOOD, seg(t, T_RED, T_RED + 0.4), wt_="Black")
    cap(c, "RED BLOOD GIVES IT AWAY", t, S[2], S[3] - 0.08, 300, 76, BLOOD)


def sc_pull(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_PULLS, S[4] + 0.2))
    with cam(c, 1.06, W / 2, 960, 0, t):
        leaf(c, W / 2, 1000, 1.0, 1.0)
        frog(c, FX, FY, 1.0, t, skin=0.0, eyes_closed=1.0, bones=0.6, gut=0.6, heart=1.0,
             blood=1 - 0.89 * k, liver=1.0, packed=k)
        # red cells streaming from the vessels into the liver
        if 0 < k < 1:
            rs = np.random.RandomState(7)
            for i in range(40):
                v = VESSELS[i % len(VESSELS)]; sx, sy = v[-1]
                ph = (k * 1.6 + rs.uniform(0, 1)) % 1.0
                px = FX + lerp(sx, rs.uniform(-90, 90), eout(ph)); py = FY + lerp(sy, rs.uniform(-25, 15), eout(ph))
                c.drawCircle(px, py, 9, _paint(BLOOD, 0.9 * (1 - ph * 0.3)))
    # gauge: share of red cells out of circulation
    if t >= T_CELLS:
        a = seg(t, T_CELLS, T_CELLS + 0.3)
        x0, x1, y = 190, 890, 1650
        stroke(c, line((x0, y), (x1, y)), DIM, 22, 0.6 * a, 0.2)
        stroke(c, line((x0, y), (lerp(x0, x1, 0.89 * smooth(seg(t, T_CELLS, T_CELLS + 1.0))), y)), BLOOD, 22, a, 0.9)
        text(c, "~89% OF RED CELLS PULLED OUT", W / 2, 1730, 40, BLOOD, a, wt_="Black")
    cap(c, "ASLEEP: BLOOD GOES INTO HIDING", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_liver(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.25 * smooth(seg(t, S[4], T_MIRROR + 0.4)), FX, FY + 40, punch(t, T_MIRROR, 10, 0.3), t):
        leaf(c, W / 2, 1000, 1.0, 1.0 - 0.6 * seg(t, S[4], S[4] + 0.5))
        frog(c, FX, FY, 1.0, t, skin=0.0, eyes_closed=1.0, bones=0.5, gut=0.5, heart=1.0, blood=0.11, liver=1.0, packed=1.0)
    if t >= T_MIRROR:
        text(c, "MIRROR-LIKE LIVER", W / 2, 1620, 58, LIVERC, seg(t, T_MIRROR, T_MIRROR + 0.3), wt_="Black")
    cap(c, "HIDDEN IN A MIRRORED LIVER", t, S[4], S[5] - 0.08, 300, 70, LIVERC)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_NEVER, 12, 0.35), t):
        # a packed liver close-up: dense red cells, no clot forms
        lv = skia.Path(); lv.addRoundRect(skia.Rect.MakeLTRB(190, 700, 890, 1160), 120, 120)
        fill(c, lv, LIVERC, 0.25); stroke(c, lv, LIVERC, 6, 1.0, 0.8)
        rs = np.random.RandomState(9)
        for i in range(150):
            px, py = rs.uniform(240, 840), rs.uniform(740, 1120)
            jig = 3 * math.sin(t * 3 + i)
            c.drawOval(skia.Rect.MakeLTRB(px - 18 + jig, py - 11, px + 18 + jig, py + 11), _paint(BLOOD, 0.85))
            c.drawOval(skia.Rect.MakeLTRB(px - 7 + jig, py - 3, px + 7 + jig, py + 3), _paint((150, 20, 40), 0.85))
        if t >= T_CLOT:
            text(c, "HUMANS: CLOT", W / 2, 1280, 50, DIM, seg(t, T_CLOT, T_CLOT + 0.3), wt_="Black")
        if t >= T_NEVER:
            text(c, "GLASS FROG: NO CLOT", W / 2, 1360, 58, GREEN, seg(t, T_NEVER, T_NEVER + 0.3), wt_="Black")
        if t >= T_DOCS:
            text(c, "A CLUE FOR ANTI-CLOT MEDICINE", W / 2, 1460, 40, CYAN, seg(t, T_DOCS, T_DOCS + 0.4), wt_="ExtraBold")
    cap(c, "PACKED TIGHT, YET NO CLOT", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_blood), (S[3] - 0.04, sc_pull),
          (S[4] - 0.04, sc_liver), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_INVIS, "ding"), (S[1] - 0.04, "cut"), (T_HEART, "pick"), (S[2] - 0.04, "cut"),
         (T_RED, "land"), (S[3] - 0.04, "cut"), (T_CELLS, "ding"), (S[4] - 0.04, "cut"), (T_MIRROR, "pick"),
         (S[5] - 0.04, "cut"), (T_NEVER, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_PULLS - 0.3, T_CELLS + 0.3), hush=(T_RED - 0.1, T_RED + 0.4),
    sheet=[0.0, T_INVIS + 0.6, T_HEART + 0.4, T_RED + 0.4, T_CELLS + 0.5, T_CELLS + 1.4,
           T_MIRROR + 0.4, T_NEVER + 0.3, T_DOCS + 0.4])
