# -*- coding: utf-8 -*-
"""WL-304 "What If You Could See Every Kind of Light?" — Mar 10 2027, B slot. Neon kit episode.
(Spare topic 'See Every Wavelength of Light' — swapped in for the slate's 'Earth squeezed to neutron-star
density', which repeated the teaspoon-density angle of late February and whose 'fits in a marble' claim is
wrong: at neutron-star density Earth would be a ~300 m ball.)

Spine: hook (your eyes catch a tiny sliver of light; almost all of it is invisible) -> scale (if all light were a
piano, we'd hear one octave out of 60+) -> radio eyes (phone/Wi-Fi signals glowing everywhere) -> X-ray eyes
(your hand turns see-through, bones shine) -> infrared (every warm body glows in total darkness) -> value (the
world is blazing with light; we're tuned to one slice). Follow + UP NEXT.
Named: the electromagnetic spectrum.
Numbers: visible ≈ 380–750 nm (a factor of ~2 = one octave); spectrum from gamma rays (~10⁻¹⁴ m) to long radio
waves (~10⁵ m) spans ~10¹⁹ ≈ 2⁶³, i.e. 60+ octaves. Wi-Fi 2.4 GHz ≈ 12 cm; body heat peaks ≈ 10 µm (Wien).
"""
SPEC = {
    "id": "WL-304", "slug": "see-all-light",
    "title": "What If You Could See Every Kind of Light?",
    "lines": [
        "Your eyes catch only a tiny sliver of light. Almost all of it is invisible to you.",
        "If all light were a piano, our eyes would hear just one octave, out of more than sixty.",
        "With radio eyes, you'd see phone and Wi-Fi signals glowing all around you.",
        "With X-ray eyes, your own hand would turn see-through, and your bones would shine.",
        "And in infrared, every warm body would glow, even in total darkness.",
        "The world is blazing with light. We're just tuned to one tiny slice of it.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": [
        "Visible light ~380-750 nm, about one octave (factor of 2) of the electromagnetic spectrum",
        "Gamma rays (~1e-14 m) to long radio waves (~1e5 m): ~1e19 ~ 2^63, i.e. 60+ octaves",
        "Wi-Fi at 2.4 GHz has a ~12 cm wavelength; X-rays pass through soft tissue but are absorbed by bone",
        "Human body heat radiates mostly near ~10 micrometres (thermal infrared, Wien's law)",
    ],
    "next_tease": "WHY ARE GLASS FROGS SEE-THROUGH?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SLIV = CW("sliver", S[0], S[0] + 1.8)
T_INVIS = CW("invisible", S[0], S[0] + 4.0)
T_PIANO = CW("piano", S[1], S[1] + 1.6)
T_OCT = CW("octave", S[1], S[1] + 3.6)
T_SIXTY = CW("more", S[1], S[1] + 4.6) + 0.3
T_RADIO = CW("radio", S[2], S[2] + 0.6)
T_WIFI = CW("signals", S[2], S[2] + 2.8)
T_XRAY = CW("hand", S[3], S[3] + 2.0)
T_BONES = CW("bones", S[3], S[3] + 3.8)
T_INFRA = CW("infrared", S[4], S[4] + 0.8)
T_DARK = CW("darkness", S[4], S[4] + 3.4)
T_BLAZE = CW("blazing", S[5], S[5] + 1.2)
T_SLICE = CW("slice", S[5], S[5] + 3.8)

NOCT = 63
VIS_I = 32
BANDS = [(0, 10, (180, 120, 255), "GAMMA"), (10, 22, (120, 150, 255), "X-RAY"), (22, 31, (150, 110, 255), "UV"),
         (33, 43, (255, 110, 80), "INFRARED"), (43, 50, (255, 170, 80), "MICRO"), (50, 63, (90, 220, 160), "RADIO")]


def rainbow(c, x0, y0, x1, y1, a=1.0):
    sh = skia.GradientShader.MakeLinear([(x0, 0), (x1, 0)],
                                        [col((150, 60, 255), a), col((40, 120, 255), a), col((40, 220, 120), a),
                                         col((255, 230, 40), a), col((255, 140, 30), a), col((255, 40, 40), a)])
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=sh))


def keyboard(c, t, y, a=1.0, hi=1.0, labels=0.0):
    """60+ octaves of light as one long strip; only one block lit (visible)"""
    w = (W - 80) / NOCT
    for i in range(NOCT):
        x = 40 + i * w
        if i == VIS_I:
            rainbow(c, x, y - 70, x + w - 1, y + 70, a)
            stroke(c, circle(x + w / 2, y, 90), WHITE, 4, a * hi, 1.0)
        else:
            c.drawRect(skia.Rect.MakeLTRB(x + 1, y - 70, x + w - 1, y + 70),
                       skia.Paint(Color=col((50, 60, 90), 0.9 * a)))
    if labels > 0:
        for i0, i1, cl, nm in BANDS:
            xm = 40 + (i0 + i1) / 2 * w
            c.drawRect(skia.Rect.MakeLTRB(40 + i0 * w, y + 80, 40 + i1 * w - 2, y + 88), skia.Paint(Color=col(cl, labels * a)))
            text(c, nm, xm, y + 125, 26, cl, labels * a, wt_="ExtraBold")
        text(c, "VISIBLE", 40 + (VIS_I + 0.5) * w, y - 120, 32, WHITE, labels * a, wt_="Black")


def eye(c, x, y, s, a=1.0, iris=CYAN):
    p = skia.Path(); p.moveTo(x - 160 * s, y)
    p.quadTo(x, y - 120 * s, x + 160 * s, y); p.quadTo(x, y + 120 * s, x - 160 * s, y); p.close()
    stroke(c, p, WHITE, 6, a, 0.8)
    c.drawCircle(x, y, 55 * s, skia.Paint(AntiAlias=True, Color=col(iris, 0.8 * a)))
    c.drawCircle(x, y, 24 * s, skia.Paint(AntiAlias=True, Color=col((10, 10, 20), a)))


def tower(c, x, base, h, a=1.0):
    pts = poly((x - 40, base), (x, base - h), (x + 40, base), close=False)
    stroke(c, pts, WHITE, 5, a, 0.5)
    for k in range(1, 5):
        yy = base - h * k / 5; ww = 40 * (1 - k / 5)
        stroke(c, line((x - ww, yy), (x + ww, yy)), WHITE, 3, a * 0.7, 0.2)


def city(c, a=1.0, y=1500):
    xs = [(60, 180, 260), (200, 140, 340), (330, 130, 220), (450, 160, 420), (600, 120, 300), (720, 150, 380),
          (860, 170, 250)]
    for x, w, h in xs:
        r = skia.Rect.MakeLTRB(x, y - h, x + w, y)
        p = skia.Path(); p.addRect(r)
        fill(c, p, (40, 50, 80), 0.9 * a); stroke(c, p, DIM, 3, a, 0.3)
        for wx in range(int(x + 20), int(x + w - 20), 34):
            for wy in range(int(y - h + 24), int(y - 20), 46):
                c.drawRect(skia.Rect.MakeLTRB(wx, wy, wx + 16, wy + 22), skia.Paint(Color=col((255, 220, 140), 0.35 * a)))


def waves_from(c, x, y, t, a=1.0, color=(90, 220, 160), n=4, speed=0.7, rmax=600):
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        r = 40 + rmax * ph
        q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 200, 140)
        stroke(c, q, color, 5, a * (1 - ph), 1.0, core=False)


def hand(c, x, y, s, a=1.0, xray=0.0):
    flesh = (230, 190, 160)
    fa = a * (1 - 0.75 * xray)
    palm = skia.Path(); palm.addRoundRect(skia.Rect.MakeLTRB(x - 120 * s, y - 40 * s, x + 120 * s, y + 220 * s), 70 * s, 70 * s)
    fingers = []
    for i, (dx, ln, ang) in enumerate(((-95, 200, -12), (-35, 250, -4), (25, 265, 2), (85, 230, 9))):
        fx = x + dx * s
        fp = skia.Path(); fp.addRoundRect(skia.Rect.MakeLTRB(fx - 28 * s, y - (ln + 10) * s, fx + 28 * s, y + 10 * s), 28 * s, 28 * s)
        fingers.append((fp, fx, ln))
    th = skia.Path(); th.addRoundRect(skia.Rect.MakeLTRB(x + 80 * s, y + 70 * s, x + 250 * s, y + 130 * s), 30 * s, 30 * s)
    th.transform(skia.Matrix.RotateDeg(-40, (x + 90 * s, y + 130 * s)))
    for p in [palm, th] + [f[0] for f in fingers]:
        fill(c, p, flesh, 0.55 * fa)
        stroke(c, p, flesh if xray < 0.5 else (140, 200, 255), 4, a, 0.6 + xray)
    if xray > 0:
        bone = (240, 248, 255)
        for fp, fx, ln in fingers:
            segs = [(-ln + 20, -ln * 0.62), (-ln * 0.6, -ln * 0.3), (-ln * 0.28, 0)]
            for y0, y1 in segs:
                stroke(c, line((fx, y + y0 * s), (fx, y + y1 * s)), bone, 14 * s, xray * a, 1.0)
            stroke(c, line((fx, y + 10 * s), (x + (fx - x) * 0.4, y + 200 * s)), bone, 14 * s, xray * a, 1.0)
        stroke(c, line((x + 100 * s, y + 110 * s), (x + 200 * s, y + 20 * s)), bone, 14 * s, xray * a, 1.0)


def thermal_person(c, x, y, s, t, a=1.0):
    cols = [(255, 240, 120), (255, 160, 40), (230, 60, 60), (130, 40, 160)]
    for i, cl in enumerate(reversed(cols)):
        k = 1 + (3 - i) * 0.09
        c.drawCircle(x, y - 300 * s, 70 * s * k, skia.Paint(AntiAlias=True, Color=col(cl, 0.85 * a)))
        body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(x - 90 * s * k, y - 220 * s, x + 90 * s * k, y + 160 * s), 60 * s, 60 * s)
        fill(c, body, cl, 0.85 * a)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    eye(c, W / 2, 760, 1.2, seg(t, 0.05, 0.4))
    keyboard(c, t, 1250, seg(t, T_SLIV - 0.3, T_SLIV + 0.2), hi=seg(t, T_SLIV, T_SLIV + 0.4))
    if t >= T_INVIS:
        text(c, "THE REST: INVISIBLE", W / 2, 1460, 50, DIM, seg(t, T_INVIS, T_INVIS + 0.4), wt_="Black")
    cap(c, "YOU SEE A SLIVER", t, 0.1, S[1] - 0.08, 300, 70, WHITE)


def sc_piano(c, t):
    stage(c, t, ground=False)
    keyboard(c, t, 1000, 1.0, 1.0, seg(t, T_PIANO, T_PIANO + 0.5))
    if t >= T_OCT:
        text(c, "WE SEE 1 OCTAVE", W / 2, 560, 70, WHITE, seg(t, T_OCT, T_OCT + 0.4), wt_="Black")
    if t >= T_SIXTY:
        text(c, "OUT OF 60+", W / 2, 660, 60, GOLD, seg(t, T_SIXTY, T_SIXTY + 0.4), wt_="Black")
        text(c, "THE ELECTROMAGNETIC SPECTRUM", W / 2, 1400, 40, CYAN, seg(t, T_SIXTY, T_SIXTY + 0.4), wt_="ExtraBold")
    cap(c, "ONE KEY OF A GIANT PIANO", t, S[1], S[2] - 0.08, 300, 58, WHITE)


def sc_radio(c, t):
    stage(c, t, ground=False)
    city(c)
    tower(c, 520, 1060, 300)
    a = seg(t, T_RADIO, T_RADIO + 0.4)
    waves_from(c, 520, 760, t, a, n=5, rmax=700)
    for x, y in ((250, 1200), (800, 1150), (650, 1300)):
        waves_from(c, x, y, t * 1.3, a * 0.8, (120, 255, 200), n=3, speed=1.0, rmax=160)
    if t >= T_RADIO:
        text(c, "RADIO EYES", W / 2, 1600, 72, (90, 220, 160), a, wt_="Black")
    if t >= T_WIFI:
        text(c, "WI-FI: WAVES ~12 cm LONG", W / 2, 1700, 44, WHITE, seg(t, T_WIFI, T_WIFI + 0.4), wt_="Black")
    cap(c, "SIGNALS EVERYWHERE", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_xray(c, t):
    stage(c, t, ground=False)
    xr = seg(t, T_XRAY, T_BONES + 0.3)
    hand(c, W / 2 - 60, 1060, 1.5, 1.0, xr)
    if t >= T_XRAY:
        text(c, "X-RAY EYES", W / 2, 520, 72, (140, 200, 255), seg(t, T_XRAY, T_XRAY + 0.4), wt_="Black")
    if t >= T_BONES:
        text(c, "SKIN: SEE-THROUGH \u00b7 BONE: BLOCKS IT", W / 2, 1560, 38, WHITE, seg(t, T_BONES, T_BONES + 0.4), wt_="ExtraBold")
    cap(c, "BONES THAT SHINE", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_ir(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col((3, 3, 8))))
    a = seg(t, T_INFRA, T_INFRA + 0.5)
    thermal_person(c, 380, 1200, 1.2, t, a)
    # a warm cat
    if a > 0:
        cx, cy = 790, 1320
        for i, cl in enumerate(((130, 40, 160), (230, 60, 60), (255, 160, 40))):
            k = 1 - i * 0.18
            c.drawOval(skia.Rect.MakeLTRB(cx - 120 * k, cy - 70 * k, cx + 120 * k, cy + 70 * k), skia.Paint(AntiAlias=True, Color=col(cl, 0.85 * a)))
            c.drawCircle(cx + 120, cy - 70, 55 * k, skia.Paint(AntiAlias=True, Color=col(cl, 0.85 * a)))
        for sx in (-1, 1):
            fill(c, poly((cx + 120 + sx * 20, cy - 115), (cx + 120 + sx * 50, cy - 160), (cx + 120 + sx * 55, cy - 100)), (255, 160, 40), a)
    if t >= T_INFRA:
        text(c, "INFRARED EYES", W / 2, 520, 70, (255, 140, 60), a, wt_="Black")
    if t >= T_DARK:
        text(c, "WARM = GLOWING, EVEN IN THE DARK", W / 2, 1640, 38, WHITE, seg(t, T_DARK, T_DARK + 0.4), wt_="ExtraBold")
    cap(c, "HEAT YOU CAN SEE", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    keyboard(c, t, 1000, 1.0, 1.0, 1.0)
    if t >= T_BLAZE:
        w = (W - 80) / NOCT
        for i in range(NOCT):
            if i != VIS_I:
                x = 40 + i * w
                cl = (255, 200, 90)
                c.drawRect(skia.Rect.MakeLTRB(x + 1, 930, x + w - 1, 1070), skia.Paint(Color=col(cl, 0.35 * seg(t, T_BLAZE + i * 0.01, T_BLAZE + 0.4 + i * 0.01))))
        text(c, "ALL OF THIS IS LIGHT", W / 2, 560, 66, GOLD, seg(t, T_BLAZE, T_BLAZE + 0.4), wt_="Black")
    if t >= T_SLICE:
        text(c, "WE SEE ONE SLICE", W / 2, 1460, 54, WHITE, seg(t, T_SLICE, T_SLICE + 0.4), wt_="Black")
    cap(c, "A WORLD BLAZING WITH LIGHT", t, S[5], S[6] - 0.02, 300, 56, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_piano), (S[2] - 0.04, sc_radio), (S[3] - 0.04, sc_xray),
          (S[4] - 0.04, sc_ir), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_SLIV, "ding"), (S[1] - 0.04, "cut"), (T_SIXTY, "land"), (S[2] - 0.04, "cut"),
         (T_RADIO, "whoosh"), (S[3] - 0.04, "cut"), (T_BONES, "ding"), (S[4] - 0.04, "cut"), (T_INFRA, "land"),
         (S[5] - 0.04, "cut"), (T_SLICE, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_RADIO - 0.3, T_RADIO + 0.4), hush=(T_SLICE - 0.1, T_SLICE + 0.5),
    sheet=[0.4, T_SLIV + 0.5, T_INVIS + 0.5, T_PIANO + 0.6, T_SIXTY + 0.6, T_RADIO + 0.5, T_WIFI + 0.6,
           T_XRAY + 0.5, T_BONES + 0.6, T_INFRA + 0.6, T_DARK + 0.6, T_BLAZE + 0.6, T_SLICE + 0.6])
