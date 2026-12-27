# -*- coding: utf-8 -*-
"""WL-375 "Why Do Cats' Eyes Glow in the Dark?" -- Apr 15 2027, A slot. Neon kit episode.

Spine: hook (cats see in about 1/6 of the light we need; the glow is the secret) -> a mirror layer behind the
retina (tapetum lucidum) -> light that slips past the sensors bounces back for a second pass (ray animation through a
to-shape eye cross-section) -> shine a torch at night and the mirror throws it back: that's the glow -> slit pupils:
area changes ~135x, ours ~15x -> road reflectors are even called cat's eyes.
New for this episode: a single light ray traced through an eye cross-section, there and back, with a 'hit' counter.
Slate facts kept (tapetum; ~1/6 of the light). Pupil numbers: Banks et al. 2015 (Science Advances).
"""
SPEC = {
    "id": "WL-375", "slug": "cat-eyes-glow",
    "title": "Why Do Cats' Eyes Glow in the Dark? 🐈",
    "lines": ["Cats can see in about one sixth of the light you need, and the glow in their eyes is the secret.",
              "Behind the retina sits a mirror layer, called the tapetum lucidum.",
              "Light that slips past the sensors bounces off it, and gets a second chance to be seen.",
              "Shine a light at night, and that mirror throws some of it right back at you. That's the glow.",
              "Their slit-shaped pupils help too, changing their area about a hundred and thirty five times. Human pupils, only fifteen.",
              "Road reflectors copy the same trick, and they're even called cat's eyes.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.97,
    "say": {1: "Behind the retina sits a mirror layer, called the tapeetum loosidum."},
    "sources": ["Cats' light threshold ~1/6 of humans' (Gunter 1951; commonly cited by vet ophthalmology texts)",
                "Tapetum lucidum: reflective layer behind the retina gives photoreceptors a second pass (Ollivier et al. 2004, Vet Ophthalmol)",
                "Pupil area change: domestic cat ~135-fold, human ~15-fold (Banks et al. 2015, Science Advances)",
                "Retroreflective road studs are called 'cat's eyes' (Percy Shaw patent, 1934)"],
    "next_tease": "WHAT IF THE 1859 SOLAR STORM HIT TODAY?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SIXTH = CW("sixth", S[0], S[0] + 1.6)
T_GLOW0 = CW("glow", S[0], S[0] + 3.8)
T_SECRET = CW("secret", S[0], S[0] + 5.0)
T_MIRROR = CW("mirror", S[1], S[1] + 1.4)
T_TAP = CW("tape", S[1], S[1] + 2.6)
T_SLIP = CW("slips", S[2], S[2] + 0.6)
T_BOUNCE = CW("bounces", S[2], S[2] + 1.8)
T_SECOND = CW("second", S[2], S[2] + 3.0)
T_SHINE = CW("shine", S[3], S[3] + 0.2)
T_BACK = CW("back", S[3], S[3] + 3.0)
T_GLOW = CW("glow", S[3] + 2.0, S[3] + 4.4)
T_SLIT = CW("slit", S[4], S[4] + 0.4)
T_135 = CW("135", S[4], S[4] + 3.0)
T_OURS = CW("human", S[4], S[4] + 4.6)
T_15 = CW("15", S[4] + 4.0, S[4] + 5.4)
T_ROAD = CW("road", S[5], S[5] + 0.2)
T_CATS = CW("cat", S[5], S[5] + 3.2)

EYE = (120, 255, 150)        # green eyeshine
FUR = (150, 160, 200)
NIGHT0 = (6, 14, 20)


def night(c, t, a=1.0):
    stage(c, t, ground=False)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col(NIGHT0, 0.55 * a)))


def cat_head(c, x, y, s, t, glow=1.0, a=1.0, look=0.0, pupil=0.15):
    """front-on cat head silhouette: round head, two pointed ears, cheeks; almond eyes with slit pupils"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path()
    p.moveTo(-170, -40)
    p.lineTo(-150, -230); p.lineTo(-60, -130)                                 # left ear
    p.quadTo(0, -150, 60, -130)
    p.lineTo(150, -230); p.lineTo(170, -40)                                   # right ear
    p.cubicTo(200, 60, 150, 150, 0, 160)
    p.cubicTo(-150, 150, -200, 60, -170, -40)
    p.close()
    fill(c, p, (20, 24, 40), 0.95 * a); stroke(c, p, FUR, 5 / s, a, 0.6)
    for d in (-1, 1):
        ex, ey = d * 72, -10
        glow_blob(c, ex, ey, 110 * glow + 10, EYE, 0.55 * glow * a)
        e = skia.Path(); e.moveTo(ex - 52, ey); e.quadTo(ex, ey - 46, ex + 52, ey); e.quadTo(ex, ey + 46, ex - 52, ey); e.close()
        fill(c, e, EYE, (0.25 + 0.75 * glow) * a); stroke(c, e, EYE, 4 / s, a, 0.9)
        pw = 4 + 40 * pupil
        sl = skia.Path(); sl.addOval(skia.Rect.MakeLTRB(ex + look * 12 - pw / 2, ey - 34, ex + look * 12 + pw / 2, ey + 34))
        fill(c, sl, (5, 10, 10), a)
    # nose + whiskers
    fill(c, poly((-14, 60), (14, 60), (0, 76)), PINK, 0.8 * a)
    for d in (-1, 1):
        for j in (-1, 0, 1):
            stroke(c, line((d * 40, 84 + j * 12), (d * 190, 70 + j * 28)), FUR, 2.5 / s, 0.6 * a, 0.2)
    c.restore()


def sc_hook(c, t):
    night(c, t)
    cat_head(c, W / 2, 1000, 1.9, t, 0.8 + 0.2 * math.sin(t * 2.0), 1.0, look=math.sin(t * 0.8) * 0.4)
    # light meter: two bars, YOU vs CAT
    a = 1.0
    for i, (lab, v, cc) in enumerate((("YOU NEED", 1.0, WHITE), ("A CAT NEEDS", 1 / 6.0, EYE))):
        y = 1460 + i * 110
        text(c, lab, 250, y, 40, cc, a, wt_="ExtraBold")
        k = v if t < 0.4 else v * (1.0 if i == 0 else seg(t, T_SIXTH - 0.4, T_SIXTH + 0.2) * 0 + 1.0)
        fill(c, poly((420, y - 22), (420 + 560 * k, y - 22), (420 + 560 * k, y + 22), (420, y + 22)), cc, 0.75)
    if t >= T_SIXTH - 0.1:
        text(c, "≈ 1/6", 420 + 560 / 6 + 90, 1570, 50, EYE, seg(t, T_SIXTH - 0.1, T_SIXTH + 0.2))
    text(c, "LIGHT TO SEE", W / 2, 1720, 36, DIM, 1.0, wt_="ExtraBold")
    cap(c, "WHY CAT EYES GLOW", t, -0.4, S[1] - 0.08, 330, 90, WHITE)


# cross-section geometry: eyeball facing left (light comes from the left)
EX, EY, ER = 600, 1000, 330


def eye_section(c, t, a=1.0, tap=1.0):
    stroke(c, circle(EX, EY, ER), WHITE, 6, a, 0.5)
    # cornea bulge + lens
    cor = skia.Path(); cor.addArc(skia.Rect.MakeLTRB(EX - ER - 50, EY - 150, EX - ER + 110, EY + 150), 110, 140)
    stroke(c, cor, WHITE, 5, a, 0.4)
    lens = skia.Path(); lens.addOval(skia.Rect.MakeLTRB(EX - ER + 70, EY - 110, EX - ER + 170, EY + 110))
    fill(c, lens, CYAN, 0.2 * a); stroke(c, lens, CYAN, 4, a, 0.5)
    # retina (pink arc) and tapetum (green mirror) at the back of the eye
    ret = skia.Path(); ret.addArc(skia.Rect.MakeLTRB(EX - ER + 24, EY - ER + 24, EX + ER - 24, EY + ER - 24), -60, 120)
    stroke(c, ret, PINK, 12, a, 0.6)
    tp = skia.Path(); tp.addArc(skia.Rect.MakeLTRB(EX - ER + 6, EY - ER + 6, EX + ER - 6, EY + ER - 6), -55, 110)
    stroke(c, tp, EYE, 14, a * tap, 1.3)
    # optic nerve
    stroke(c, line((EX + ER, EY + 40), (EX + ER + 140, EY + 80)), WHITE, 18, 0.4 * a, 0.2)


def ray(c, k, a=1.0, bounce=True, y=0.0):
    """ray from far left to the back of the eye (k 0..1) then back out (k 1..2)"""
    x0 = 20; xr = EX + ER - 30
    if k <= 1:
        stroke(c, line((x0, EY + y), (lerp(x0, xr, k), EY + y * (1 - k))), GOLD, 7, a, 1.0)
    else:
        stroke(c, line((x0, EY + y), (xr, EY)), GOLD, 7, a * 0.5, 0.6)
        kk = k - 1
        stroke(c, line((xr, EY), (lerp(xr, x0, kk), EY - y * kk)), EYE, 7, a, 1.2)


def sc_mirror(c, t):
    night(c, t, 0.6)
    eye_section(c, t, 1.0, seg(t, T_MIRROR - 0.2, T_MIRROR + 0.2))
    text(c, "RETINA", EX + 90, EY - ER - 60, 40, PINK, seg(t, S[1], S[1] + 0.3), wt_="ExtraBold")
    if t >= T_MIRROR - 0.2:
        b = seg(t, T_MIRROR - 0.2, T_MIRROR + 0.2)
        text(c, "MIRROR LAYER", W / 2, 1480, 66, EYE, b)
    if t >= T_TAP - 0.1:
        text(c, "TAPETUM LUCIDUM", W / 2, 1570, 48, WHITE, seg(t, T_TAP - 0.1, T_TAP + 0.2), wt_="ExtraBold")
        text(c, "= 'BRIGHT CARPET'", W / 2, 1640, 38, DIM, seg(t, T_TAP + 0.3, T_TAP + 0.6), wt_="ExtraBold")
    cap(c, "A MIRROR INSIDE THE EYE", t, S[1], S[2] - 0.08, 330, 76, WHITE)


def sc_ray(c, t):
    night(c, t, 0.6)
    with cam(c, 1.0 + 0.08 * seg(t, S[2], S[3]), EX, EY, punch(t, T_BOUNCE, 8), t):
        eye_section(c, t)
        k = 2.0 * seg(t, S[2] + 0.1, T_SECOND + 0.6)
        ray(c, k, 1.0, y=-60)
        xr = EX + ER - 30
        if k > 0.95:
            ring(c, xr - 40, EY, t, T_BOUNCE - 0.05, 90, EYE, 0.6)
        if k > 0.9:
            fill(c, circle(xr - 30, EY, 16), PINK, 0.9)
    text(c, "PASS 1", 120, 780, 48, GOLD, seg(t, S[2] + 0.2, S[2] + 0.5))
    if t >= T_SECOND - 0.1:
        text(c, "PASS 2", 120, 1160, 48, EYE, seg(t, T_SECOND - 0.1, T_SECOND + 0.2))
        text(c, "A SECOND CHANCE TO BE SEEN", W / 2, 1520, 52, WHITE, seg(t, T_SECOND, T_SECOND + 0.3))
    cap(c, "LIGHT GETS TWO SHOTS", t, S[2], S[3] - 0.08, 330, 82, WHITE)


def torch(c, x, y, a=1.0):
    body = poly((x - 70, y - 26), (x + 30, y - 26), (x + 60, y - 44), (x + 60, y + 44), (x + 30, y + 26), (x - 70, y + 26))
    fill(c, body, DIM, 0.6 * a); stroke(c, body, WHITE, 4, a, 0.4)


def sc_glow(c, t):
    night(c, t, 1.0)
    on = seg(t, T_SHINE, T_SHINE + 0.2)
    # torch at bottom-left beams to the cat in the bushes; the eyes fire it back
    tx, ty = 160, 1560
    torch(c, tx, ty, 1.0)
    if on > 0:
        beam = poly((tx + 60, ty - 40), (tx + 60, ty + 40), (900, 1040), (580, 760))
        fill(c, beam, (255, 240, 200), 0.10 * on)
    g = seg(t, T_BACK - 0.4, T_BACK + 0.1)
    # bush silhouette with the cat head peeking
    for (bx, by, br) in ((420, 1180, 150), (620, 1150, 190), (820, 1190, 150), (300, 1250, 110), (940, 1260, 110)):
        fill(c, circle(bx, by, br), (20, 50, 40), 0.95); stroke(c, circle(bx, by, br), (70, 140, 100), 4, 0.6, 0.3)
    cat_head(c, 660, 1000, 0.9, t, 0.15 + 0.85 * g, 1.0, pupil=0.6)
    if g > 0:
        for d in (-1, 1):
            ex, ey = 660 + d * 65, 991
            stroke(c, line((ex, ey), (lerp(ex, tx + 60, 0.55 * g), lerp(ey, ty, 0.55 * g))), EYE, 5, 0.6 * g, 1.0)
    if t >= T_GLOW - 0.1:
        text(c, "THAT'S THE GLOW", W / 2, 1730, 70, EYE, seg(t, T_GLOW - 0.1, T_GLOW + 0.2))
    cap(c, "THE MIRROR SHINES BACK", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def iris(c, x, y, r, k, slit=True, a=1.0, label="", n=0.0):
    fill(c, circle(x, y, r), EYE if slit else (110, 170, 255), 0.55 * a)
    stroke(c, circle(x, y, r), WHITE, 5, a, 0.5)
    if slit:
        pw = lerp(10, 1.6 * r, k); ph = lerp(1.6 * r, 1.7 * r, k)
        e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(x - pw / 2, y - ph / 2, x + pw / 2, y + ph / 2))
    else:
        rr = lerp(0.18 * r, 0.7 * r, k)
        e = skia.Path(); e.addCircle(x, y, rr)
    fill(c, e, (5, 8, 12), a)


def sc_pupil(c, t):
    night(c, t, 0.6)
    k = 0.5 - 0.5 * math.cos((t - S[4]) * 2.4)
    iris(c, 300, 960, 200, k, True)
    iris(c, 790, 960, 200, k, False)
    text(c, "CAT", 300, 700, 50, EYE, 1.0)
    text(c, "YOU", 790, 700, 50, (110, 170, 255), 1.0)
    if t >= T_135 - 0.1:
        b = seg(t, T_135 - 0.1, T_135 + 0.2)
        text(c, "≈ 135×", 300, 1260, 92, EYE, b, 0.9 + 0.1 * back(b))
    if t >= T_15 - 0.1:
        b = seg(t, T_15 - 0.1, T_15 + 0.2)
        text(c, "≈ 15×", 790, 1260, 92, (110, 170, 255), b, 0.9 + 0.1 * back(b))
    if t >= T_135:
        text(c, "PUPIL AREA, DARK VS BRIGHT", W / 2, 1400, 40, DIM, seg(t, T_135, T_135 + 0.3), wt_="ExtraBold")
    cap(c, "SLIT PUPILS, HUGE RANGE", t, S[4], S[5] - 0.08, 330, 74, WHITE)


def sc_road(c, t):
    night(c, t, 1.0)
    # perspective road at night with a row of reflective studs lighting up as headlights pass
    vx, vy = W / 2, 760
    road = poly((vx - 20, vy), (vx + 20, vy), (W + 200, H), (-200, H))
    fill(c, road, (25, 28, 40), 0.9)
    stroke(c, line((vx - 20, vy), (-200, H)), DIM, 4, 0.8, 0.3); stroke(c, line((vx + 20, vy), (W + 200, H)), DIM, 4, 0.8, 0.3)
    sweep = ((t - S[5]) * 0.6) % 1.2
    for i in range(9):
        u = (i + 0.5) / 9
        y = lerp(vy, H, u ** 1.8); s = lerp(4, 34, u ** 1.8)
        lit = clamp(1 - abs(u - sweep) * 4)
        glow_blob(c, vx, y, s * 4, EYE, 0.5 * (0.3 + lit))
        fill(c, poly((vx - s, y), (vx + s, y), (vx + s, y + s * 0.5), (vx - s, y + s * 0.5)), EYE, 0.5 + 0.5 * lit)
    if t >= T_ROAD - 0.1:
        text(c, "ROAD REFLECTORS", W / 2, 560, 60, WHITE, seg(t, T_ROAD - 0.1, T_ROAD + 0.2))
    if t >= T_CATS - 0.1:
        text(c, "NICKNAME: \"CAT'S EYES\"", W / 2, 650, 50, EYE, seg(t, T_CATS - 0.1, T_CATS + 0.2))
    cap(c, "WE COPIED THE CAT", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_mirror), (S[2] - 0.04, sc_ray), (S[3] - 0.04, sc_glow),
          (S[4] - 0.04, sc_pupil), (S[5] - 0.04, sc_road)]


def cues():
    return sorted([(0.02, "open"), (T_SIXTH, "ding"), (S[1] - 0.04, "cut"), (T_MIRROR, "land"), (S[2] - 0.04, "cut"),
                   (T_BOUNCE, "ding2"), (S[3] - 0.04, "cut"), (T_BACK, "land"), (S[4] - 0.04, "cut"), (T_135, "ding"),
                   (S[5] - 0.04, "cut"), (T_CATS, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Dm"), (S[4], S[5], "F"), (S[5], END + 1, "Am")],
    riser=(T_BACK - 0.8, T_BACK + 0.1), hush=(T_CATS - 0.1, T_CATS + 0.5),
    sheet=[0.0, T_SECRET + 0.4, T_TAP + 0.6, T_BOUNCE + 0.3, T_SECOND + 0.6, T_GLOW + 0.5, T_15 + 0.5, T_CATS + 0.6])
