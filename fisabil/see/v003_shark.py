# -*- coding: utf-8 -*-
"""FS-V003 «القرش بيغيّر سنانه طول عمره» — «شوف بعينك», animated cartoon sample (moaz Dec 20: animals, shark,
colours, real moving cartoon, strange fact).

Facts (Natural History Museum, London, "What can shark teeth tell us?"): sharks have rows of teeth that "push
forward so that when one tooth falls out, there's another ready to replace it, like a conveyor belt"; a lost
tooth "can be replaced within 24 hours"; "some species of shark can go through 30,000 teeth in their lifetime".
Humans: 20 milk teeth + 32 adult teeth = 52 in a lifetime -> 30,000 / 52 = 577 (we say «أكتر من ٥٠٠ مرة»).

Everything is drawn with skia (vector cartoon, every layer moves): reef, light rays, swaying seaweed, fish
schools, bubbles, a swimming shark whose body bends and tail beats, a conveyor-belt jaw cut-away.

  python v003_shark.py sheet OUT.jpg | frame T OUT.png | render OUT.mp4
"""
import os, sys, math
import numpy as np
import skia
import see_kit as K
from see_kit import W, H, seg, smooth, ease_out, ease_io, back, lerp, clamp, WHITE, GOLD

CODE = "FS-V003"
# Mixkit Stock Music Free License (commercial/monetised use, no attribution).
MUSIC = os.path.join(K.HERE, "..", "music", "Mixkit_Vastness.mp3")
BEAT, MUSIC_START = 0.51085, 16.834
B = lambda n: n * BEAT

S1, S2, S3, S4, S5, END = B(6), B(13), B(25), B(34), B(41), B(44)   # scene starts; S5 = back to the hook (loop)

CAPS = {
    "k1": "القرش ده بيغيّر سنانه",
    "k2": "طول عمره!",
    "c1": "إنت: سنانك بتتغيّر مرة واحدة بس",
    "c2": "القرش: مبيبطّلش!",
    "you": "إنت",
    "shark": "القرش",
    "q": "إزاي؟",
    "r1": "جوه بقه صفوف سنان مستخبية",
    "r2": "بتتحرك لقدام… زي السير",
    "r3": "سنة وقعت؟ اللي وراها تاخد مكانها",
    "r4": "ممكن في يوم واحد بس!",
    "p1": "لحد ٣٠ ألف سنة في عمره!",
    "p2": "أكتر من ٥٠٠ مرة قد سنانك كلها",
    "p3": "في بعض أنواع القرش",
    "e1": "تابع: كل يوم حيوان وسر غريب",
    "e2": "بكرة: أكبر سمكة في العالم… بتاكل إيه؟",
    "src": "المصدر: متحف التاريخ الطبيعي - لندن",
}

C = lambda r, g, b, a=255: skia.Color(int(r), int(g), int(b), int(clamp(a / 255) * 255))
NAVY = (22, 34, 78)
SHARK_TOP, SHARK_MID, BELLY = (70, 120, 205), (110, 165, 240), (240, 247, 255)
CORALS = [(255, 111, 145), (255, 159, 67), (166, 108, 255), (255, 217, 61), (46, 213, 160)]
SAND_Y = 1560


def P(**kw):
    p = skia.Paint(AntiAlias=True)
    for k, v in kw.items():
        getattr(p, "set" + k)(v)
    return p


def fill(col, a=255):
    return P(Color=C(*col, a))


def stroke(col, w, a=255):
    return P(Color=C(*col, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap,
             StrokeJoin=skia.Paint.kRound_Join)


# ---------------- static reef layers (drawn once) ----------------
_bg = {}


def _static():
    if _bg:
        return
    yy = np.linspace(0, 1, H)[:, None]
    top, mid, deep = np.array([60, 220, 235]), np.array([25, 140, 210]), np.array([18, 60, 145])
    g = np.where(yy < 0.45, top + (mid - top) * (yy / 0.45), mid + (deep - mid) * ((yy - 0.45) / 0.55))
    img = np.zeros((H, W + 400, 4), np.uint8)
    img[..., :3] = np.repeat(g[:, None, :], W + 400, 1).squeeze().astype(np.uint8)
    img[..., 3] = 255
    s = skia.Surface(img)
    c = s.getCanvas()
    rng = np.random.default_rng(3)
    # far reef silhouettes (two depths)
    for depth, col, base, amp in ((0, (40, 120, 190), 1330, 120), (1, (35, 100, 170), 1420, 90)):
        path = skia.Path()
        path.moveTo(0, H)
        x = 0
        while x < W + 400:
            path.lineTo(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.011 + depth * 2)) - rng.uniform(0, 40))
            x += 40
        path.lineTo(W + 400, H)
        path.close()
        c.drawPath(path, fill(col, 160 + depth * 50))
    # sand
    sp = skia.Path()
    sp.moveTo(0, H)
    for x in range(0, W + 401, 30):
        sp.lineTo(x, SAND_Y + 18 * math.sin(x * 0.008) + 10 * math.sin(x * 0.023))
    sp.lineTo(W + 400, H)
    sp.close()
    c.drawPath(sp, P(Shader=skia.GradientShader.MakeLinear([(0, SAND_Y - 30), (0, H)],
                                                           [C(255, 226, 150), C(230, 186, 110)])))
    for _ in range(260):                                    # sand speckles
        x, y = rng.uniform(0, W + 400), rng.uniform(SAND_Y + 30, H)
        c.drawCircle(x, y, rng.uniform(1.5, 4), fill((200, 155, 90), 120))
    # coral (static shapes, bright)
    for i in range(9):
        x = 60 + i * 175 + rng.uniform(-40, 40)
        col = CORALS[i % len(CORALS)]
        _coral(c, x, SAND_Y + 20, rng.uniform(0.8, 1.3), col, int(rng.integers(0, 3)), rng)
    _bg["img"] = img
    # light rays
    _bg["rays"] = [(rng.uniform(-100, W + 100), rng.uniform(60, 160), rng.uniform(0, 6.28)) for _ in range(6)]
    _bg["bub"] = [(rng.uniform(0, W), rng.uniform(0, 1), rng.uniform(5, 16), rng.uniform(60, 130)) for _ in range(40)]


def _coral(c, x, y, s, col, kind, rng):
    dark = tuple(int(v * 0.72) for v in col)
    if kind == 0:                                           # branching coral
        def br(x0, y0, ang, ln, w, d):
            x1, y1 = x0 + math.cos(ang) * ln, y0 + math.sin(ang) * ln
            c.drawLine(x0, y0, x1, y1, stroke(dark, w + 6))
            c.drawLine(x0, y0, x1, y1, stroke(col, w))
            if d < 3:
                br(x1, y1, ang - 0.45, ln * 0.72, w * 0.75, d + 1)
                br(x1, y1, ang + 0.4, ln * 0.72, w * 0.75, d + 1)
            else:
                c.drawCircle(x1, y1, w * 0.9, fill(col))
        br(x, y, -math.pi / 2, 120 * s, 22 * s, 0)
    elif kind == 1:                                         # brain / round coral
        r = 80 * s
        c.drawOval(skia.Rect.MakeXYWH(x - r * 1.3, y - r * 1.1, r * 2.6, r * 1.6), fill(dark))
        c.drawOval(skia.Rect.MakeXYWH(x - r * 1.2, y - r * 1.05, r * 2.4, r * 1.45), fill(col))
        for k in range(5):
            c.drawArc(skia.Rect.MakeXYWH(x - r + k * r * 0.4 - 20, y - r * 0.8, 50, 60), 200, 140, False,
                      stroke(dark, 5))
    else:                                                   # tube sponges
        for k in range(3):
            hgt = (150 + 60 * k) * s
            xx = x - 50 * s + k * 50 * s
            r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(xx - 22 * s, y - hgt, 44 * s, hgt), 20 * s, 20 * s)
            c.drawRRect(r, fill(col))
            c.drawRRect(r, stroke(dark, 6))
            c.drawOval(skia.Rect.MakeXYWH(xx - 18 * s, y - hgt - 6, 36 * s, 18 * s), fill(dark))


def reef(t, pan=0.0, dim=0.0):
    """Moving underwater world. pan in px (camera drift)."""
    _static()
    ox = int(200 + 120 * math.sin(t * 0.25) + pan) % 400
    f = np.ascontiguousarray(_bg["img"][:, ox:ox + W])
    s, c = K.canvas_on(f)
    # light rays (slow sway)
    for x0, w0, ph in _bg["rays"]:
        a = 0.5 + 0.5 * math.sin(t * 0.7 + ph)
        xx = x0 + 60 * math.sin(t * 0.3 + ph)
        path = skia.Path()
        path.moveTo(xx - w0 * 0.3, -20)
        path.lineTo(xx + w0 * 0.3, -20)
        path.lineTo(xx + w0 * 1.6 + 260, 1500)
        path.lineTo(xx - w0 * 0.6 + 260, 1500)
        path.close()
        p = P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 1500)], [C(255, 255, 230, 70 * a), C(255, 255, 230, 0)]))
        c.drawPath(path, p)
    # caustics on the sand
    for k in range(14):
        xx = (k * 97 + 40 * math.sin(t * 1.1 + k)) % W
        yy = SAND_Y + 60 + (k * 53) % 300
        c.drawOval(skia.Rect.MakeXYWH(xx - 60, yy - 10, 120 + 30 * math.sin(t * 2 + k), 22),
                   fill((255, 250, 210), 60))
    # seaweed (sways)
    for k in range(7):
        bx = (k * 170 + 50 - pan * 0.6) % (W + 200) - 100
        hgt = 260 + (k % 3) * 90
        path = skia.Path()
        path.moveTo(bx, SAND_Y + 40)
        for j in range(1, 13):
            u = j / 12
            path.lineTo(bx + 34 * u * math.sin(t * 1.6 + k + u * 3.2), SAND_Y + 40 - hgt * u)
        col = (40, 190, 110) if k % 2 else (90, 215, 90)
        c.drawPath(path, stroke(tuple(int(v * 0.6) for v in col), 30))
        c.drawPath(path, stroke(col, 20))
    # fish school (far, small)
    for k in range(14):
        sp = 120 + (k % 4) * 25
        xx = W + 150 - ((t * sp + k * 140) % (W + 300))
        yy = 980 + 55 * math.sin(k * 1.7) + 18 * math.sin(t * 2 + k)
        fish(c, xx, yy, 0.55 + 0.1 * (k % 3), t, CORALS[k % 4], k)
    # bubbles
    for x0, ph, r, sp in _bg["bub"]:
        yy = H - ((t * sp + ph * H) % (H + 100))
        xx = x0 + 14 * math.sin(t * 2 + ph * 9)
        c.drawCircle(xx, yy, r, stroke((235, 255, 255), 3, 150))
        c.drawCircle(xx - r * 0.35, yy - r * 0.35, r * 0.25, fill((255, 255, 255), 170))
    if dim > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), fill((8, 20, 50), 255 * dim))
    return f, c


def fish(c, x, y, s, t, col, k=0):
    """Small cartoon fish swimming left."""
    wag = math.sin(t * 12 + k) * 0.35
    dark = tuple(int(v * 0.6) for v in col)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    tail = skia.Path()
    tail.moveTo(38, 0)
    tail.lineTo(70, -24 + wag * 30)
    tail.lineTo(70, 24 + wag * 30)
    tail.close()
    c.drawPath(tail, fill(dark))
    c.drawOval(skia.Rect.MakeXYWH(-45, -26, 90, 52), fill(col))
    c.drawLine(5, -22, 5, 22, stroke((255, 255, 255), 7, 200))
    c.drawCircle(-24, -6, 8, fill((255, 255, 255)))
    c.drawCircle(-26, -6, 4, fill(NAVY))
    c.restore()


# ---------------- the shark ----------------
def tooth_path(w, h):
    p = skia.Path()
    p.moveTo(-w / 2, 0)
    p.quadTo(-w * 0.18, -h * 0.45, 0, -h)
    p.quadTo(w * 0.18, -h * 0.45, w / 2, 0)
    p.close()
    return p


def shark(c, x, y, s, t, mouth=0.35, blink=None, roll=0.0, swim=1.0, teeth=True):
    """Cartoon shark facing left. Body bends with a travelling wave, tail beats, eye blinks."""
    L = 600
    ph = t * 7.5 * swim
    def spine(u):
        return 26 * swim * (u ** 2) * math.sin(2 * math.pi * (u * 0.8) - ph)
    def top(u):
        return 118 * math.sin(math.pi * clamp(u, 0, 1) ** 0.62) ** 0.9
    def bot(u):
        return 92 * math.sin(math.pi * clamp(u, 0, 1) ** 0.62) ** 1.1
    N = 48
    us = [i / N for i in range(N + 1)]
    pts_t = [(-L / 2 + u * L, spine(u) - top(u) * (1 - 0.55 * u ** 3)) for u in us]
    pts_b = [(-L / 2 + u * L, spine(u) + bot(u) * (1 - 0.6 * u ** 3)) for u in us]
    body = skia.Path()
    body.moveTo(*pts_t[0])
    for p in pts_t[1:]:
        body.lineTo(*p)
    for p in reversed(pts_b):
        body.lineTo(*p)
    body.close()
    c.save()
    c.translate(x, y)
    c.rotate(roll)
    c.scale(s, s)
    ol = stroke(NAVY, 9)
    tail_ang = 0.5 * swim * math.cos(2 * math.pi * 0.8 - ph)
    tx, ty = L / 2 - 10, spine(1.0)
    # tail fin
    tail = skia.Path()
    tail.moveTo(tx, ty - 22)
    tail.cubicTo(tx + 70, ty - 80, tx + 120, ty - 170, tx + 150, ty - 190)
    tail.cubicTo(tx + 140, ty - 90, tx + 120, ty - 20, tx + 104, ty + 2)
    tail.cubicTo(tx + 125, ty + 40, tx + 130, ty + 80, tx + 128, ty + 110)
    tail.cubicTo(tx + 80, ty + 70, tx + 40, ty + 30, tx, ty + 18)
    tail.close()
    c.save()
    c.translate(tx, ty)
    c.scale(0.75 + 0.25 * math.cos(tail_ang * 3), 1)        # side-to-side beat reads as the fin turning
    c.rotate(math.degrees(tail_ang) * 0.5)
    c.translate(-tx, -ty)
    c.drawPath(tail, fill(SHARK_TOP))
    c.drawPath(tail, ol)
    c.restore()
    # dorsal fin
    u0 = 0.42
    bx, by = -L / 2 + u0 * L, spine(u0) - top(u0) + 8
    d = skia.Path()
    d.moveTo(bx - 60, by + 4)
    d.cubicTo(bx - 20, by - 70, bx + 10, by - 140, bx + 40, by - 150)
    d.cubicTo(bx + 30, by - 90, bx + 50, by - 30, bx + 80, by + 4)
    d.close()
    c.drawPath(d, fill(SHARK_TOP))
    c.drawPath(d, ol)
    # body with belly + gradient
    c.drawPath(body, P(Shader=skia.GradientShader.MakeLinear([(0, -120), (0, 40)], [C(*SHARK_TOP), C(*SHARK_MID)])))
    c.save()
    c.clipPath(body, doAntiAlias=True)
    belly = skia.Path()
    belly.moveTo(-L / 2 - 20, 20)
    for u in us:
        belly.lineTo(-L / 2 + u * L, spine(u) + 22 - 30 * math.sin(math.pi * u) + 40 * u ** 2)
    belly.lineTo(L / 2 + 40, 200)
    belly.lineTo(-L / 2 - 20, 200)
    belly.close()
    c.drawPath(belly, fill(BELLY))
    c.drawOval(skia.Rect.MakeXYWH(-180, -95, 260, 50), fill((255, 255, 255), 60))   # gloss
    c.restore()
    c.drawPath(body, ol)
    # gills
    for k in range(3):
        gx = -L / 2 + 0.3 * L + k * 22
        c.drawArc(skia.Rect.MakeXYWH(gx - 30, -40, 40, 80), -60, 120, False, stroke(NAVY, 6, 200))
    # pectoral fin (flaps)
    fl = math.sin(ph * 0.5) * 8
    pf = skia.Path()
    px, py = -L / 2 + 0.36 * L, spine(0.36) + 55
    pf.moveTo(px - 30, py)
    pf.cubicTo(px - 10, py + 60, px + 30, py + 110 + fl, px + 70, py + 120 + fl)
    pf.cubicTo(px + 50, py + 70, px + 40, py + 30, px + 40, py)
    pf.close()
    c.drawPath(pf, fill(SHARK_TOP))
    c.drawPath(pf, ol)
    # mouth (grin, opens)
    mx, my = -L / 2 + 0.13 * L, spine(0.13) + 30
    mw, mh = 150, 18 + 62 * mouth
    m = skia.Path()
    m.moveTo(mx - mw * 0.55, my - 8)
    m.cubicTo(mx - mw * 0.3, my + mh * 1.2, mx + mw * 0.35, my + mh * 1.1, mx + mw * 0.55, my - 4)
    m.cubicTo(mx + mw * 0.25, my + 6, mx - mw * 0.25, my + 4, mx - mw * 0.55, my - 8)
    m.close()
    c.drawPath(m, fill((120, 30, 60)))
    if teeth:
        c.save()
        c.clipPath(m, doAntiAlias=True)
        for k in range(7):                                  # top row points down
            tx2 = mx - mw * 0.48 + k * mw * 0.16
            c.save()
            c.translate(tx2, my - 2)
            c.rotate(180)
            c.drawPath(tooth_path(22, 26), fill((255, 255, 255)))
            c.restore()
        for k in range(6):
            tx2 = mx - mw * 0.4 + k * mw * 0.16
            c.save()
            c.translate(tx2, my + mh * 0.85)
            c.drawPath(tooth_path(20, 22), fill((255, 255, 255)))
            c.restore()
        c.restore()
    c.drawPath(m, stroke(NAVY, 7))
    # eye
    ex, ey = -L / 2 + 0.17 * L, spine(0.17) - 42
    bl = 1.0
    tb = (t % 3.3) if blink is None else blink
    if tb < 0.14:
        bl = abs(tb - 0.07) / 0.07
    bl = max(bl, 0.08)
    c.save()
    c.translate(ex, ey)
    c.scale(1, bl)
    c.drawCircle(0, 0, 34, fill((255, 255, 255)))
    c.drawCircle(0, 0, 34, stroke(NAVY, 6))
    c.drawCircle(-8, 2, 19, fill(NAVY))
    c.drawCircle(-14, -6, 7, fill((255, 255, 255)))
    c.restore()
    c.drawOval(skia.Rect.MakeXYWH(ex + 10, ey + 34, 46, 20), fill((255, 130, 160), 110))   # cheek
    c.restore()
    # mouth position in world coords (approx, ignoring roll) for teeth that pop out
    return x + s * mx, y + s * (my + mh * 0.5)


def flying_tooth(c, x, y, k, s=1.0, a=1.0):
    """Tooth that left the mouth at k=0: pops up, spins, sinks."""
    if k < 0 or a <= 0:
        return
    xx = x - 160 * k * s
    yy = y - 120 * s * math.sin(math.pi * min(k, 0.5) * 2) * (k < 0.5) + (k > 0.5) * 700 * s * (k - 0.5) ** 2
    c.save()
    c.translate(xx, yy)
    c.rotate(540 * k)
    c.scale(s, s)
    c.drawPath(tooth_path(40, 48), fill((255, 255, 255), 255 * a))
    c.drawPath(tooth_path(40, 48), stroke(NAVY, 5, 255 * a))
    c.restore()
    if k < 0.25:                                           # pop sparkle
        for j in range(6):
            an = j * math.pi / 3
            r0, r1 = 30 + 160 * k, 50 + 220 * k
            c.drawLine(x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * r1, y + math.sin(an) * r1,
                       stroke(GOLD, 7, 255 * (1 - k / 0.25)))


# ---------------- scenes ----------------
def hook(t):
    f, c = reef(t)
    sx = 540 + 40 * math.sin(t * 0.9)
    sy = 1060 + 26 * math.sin(t * 1.3)
    mx, my = shark(c, sx, sy, 1.05, t, mouth=0.55 + 0.15 * math.sin(t * 2))
    for t0 in (0.55, 1.9):                                  # teeth keep popping out
        flying_tooth(c, mx, my, (t - t0) / 1.6, 1.0)
    caption(c, t, -99, 99, "k1", 300, 86)
    caption(c, t, -99, 99, "k2", 440, 104, GOLD)
    return f


def compare(t):
    f, c = reef(t + 7, dim=0.25)
    # left card: you (one swap, then done)
    for side, cx in ((0, 270), (1, 810)):
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - 235, 640, 470, 700), 46, 46)
        c.drawRRect(r, fill((255, 255, 255), 225))
        c.drawRRect(r, stroke(NAVY, 6, 200))
    K.draw_text(c, CAPS["you"], 810, 720, 62, (30, 40, 90), "x", shadow=False)
    K.draw_text(c, CAPS["shark"], 270, 720, 62, (30, 40, 90), "x", shadow=False)
    # human molar: milk tooth wiggles, pops up, adult tooth rises once, then a lock tick
    k = seg(t, 0.5, 1.4)
    k2 = seg(t, 1.4, 2.2)
    molar(c, 810, 1060 - 160 * ease_out(k) + 500 * seg(t, 1.0, 1.8) ** 2, 0.8, (255, 255, 255),
          math.sin(t * 40) * 6 * (t < 0.5), 1 - seg(t, 1.3, 1.6))
    molar(c, 810, 1270 - 230 * ease_out(k2), 1.05, (255, 250, 240), 0, ease_out(k2))
    # shark side: mini shark spitting teeth nonstop
    mx, my = shark(c, 255, 1010, 0.42, t, mouth=0.6)
    for j in range(8):
        flying_tooth(c, mx, my, ((t - j * 0.35) % 2.8) / 1.6, 0.5)
    caption(c, t, 0.0, 99, "c1", 330, 60)
    caption(c, t, 0.9, 99, "c2", 460, 92, GOLD)
    return f


def molar(c, x, y, s, col, wob=0.0, a=1.0):
    if a <= 0.01:
        return
    p = skia.Path()
    p.moveTo(-70, -60)
    p.cubicTo(-80, -110, -30, -115, -20, -95)
    p.cubicTo(-5, -75, 5, -75, 20, -95)
    p.cubicTo(30, -115, 80, -110, 70, -60)
    p.cubicTo(65, -20, 60, 30, 48, 80)
    p.cubicTo(40, 105, 22, 100, 18, 70)
    p.cubicTo(12, 30, -12, 30, -18, 70)
    p.cubicTo(-22, 100, -40, 105, -48, 80)
    p.cubicTo(-60, 30, -65, -20, -70, -60)
    p.close()
    c.save()
    c.translate(x, y)
    c.rotate(wob)
    c.scale(s, s)
    c.drawPath(p, fill(col, 255 * a))
    c.drawPath(p, stroke(NAVY, 8, 255 * a))
    c.drawCircle(-24, -40, 6, fill(NAVY, 255 * a))
    c.drawCircle(24, -40, 6, fill(NAVY, 255 * a))
    c.drawArc(skia.Rect.MakeXYWH(-18, -34, 36, 22), 20, 140, False, stroke(NAVY, 5, 255 * a))
    c.restore()


def conveyor(t):
    """Close-up of the shark's head + a magnifier on the lower jaw: rows of teeth lie folded back inside the gum
    and roll forward like a conveyor belt; the front tooth drops off and the next one stands up in its place."""
    f, c = reef(t + 20, dim=0.35)
    k_in = ease_out(seg(t, 0.0, 0.7))
    # big head, mouth open, entering from the right
    shark(c, 820 + 140 * (1 - k_in), 560, 1.9, t, mouth=0.9, swim=0.35)
    # magnifier
    lx, ly, LR = 540, 1270, 400
    a = seg(t, B(1.2), B(2))
    if a <= 0:
        caption(c, t, 0.0, B(2) - 0.1, "q", 1500, 130, GOLD)
        return f
    c.drawLine(lx + 120, ly - LR + 20, 470, 760, stroke((255, 255, 255), 10, 220 * a))
    c.save()
    c.translate(lx, ly)
    sc = 0.6 + 0.4 * ease_out(a)
    c.scale(sc, sc)
    lens = skia.Path()
    lens.addCircle(0, 0, LR)
    c.drawCircle(0, 0, LR + 14, fill((255, 255, 255), 255 * a))
    c.save()
    c.clipPath(lens, doAntiAlias=True)
    c.drawCircle(0, 0, LR, fill((120, 30, 60)))                    # inside of the mouth
    # jaw cartilage + gum
    gum_top = lambda x: 40 - 0.0009 * (x + 60) ** 2 * 0 + (0 if x > -170 else 0.012 * (x + 170) ** 2)
    jaw = skia.Path()
    jaw.moveTo(LR + 20, 40)
    for x in range(int(LR) + 20, -int(LR) - 30, -10):
        jaw.lineTo(x, gum_top(x))
    jaw.lineTo(-LR - 30, LR + 30)
    jaw.lineTo(LR + 20, LR + 30)
    jaw.close()
    c.drawPath(jaw, fill((250, 140, 160)))
    c.drawRect(skia.Rect.MakeLTRB(-LR, 170, LR, LR), fill((205, 228, 248)))        # cartilage
    c.drawLine(-LR, 170, LR, 170, stroke(NAVY, 6, 160))
    # the belt: u = 0 deep inside (right, folded flat) -> u = 1 at the front edge (left, upright)
    move = max(0.0, t - B(4)) * 0.55
    N = 5
    def belt(u):
        x = 300 - 460 * u
        y = gum_top(x) + 70 * (1 - u) ** 1.5
        return x, y
    for i in range(N + 3):
        u = (i / N + move) % ((N + 3) / N) - 2 / N
        if u < -0.25:
            continue
        if u > 1.0:                                                     # dropped off: falls and spins away
            age = (u - 1.0) / 0.55
            x0, y0 = belt(1.0)
            xx, yy, rot = x0 - 120 * age, y0 - 60 * age + 900 * age ** 2, -300 * age
            sc2 = 1.0
        else:
            xx, yy = belt(u)
            rot = -78 * (1 - smooth(u / 0.85)) if u < 0.85 else 0.0
            sc2 = 0.62 + 0.38 * smooth(u)
        c.save()
        c.translate(xx, yy)
        c.rotate(rot)
        c.scale(sc2, sc2)
        c.drawPath(tooth_path(110, 160), fill((255, 255, 255)))
        c.drawPath(tooth_path(110, 160), stroke(NAVY, 8))
        c.restore()
    # gum flap covering the hidden rows (semi-transparent so you see them waiting)
    flap = skia.Path()
    flap.moveTo(-70, 170)
    flap.lineTo(-70, gum_top(-70))
    flap.cubicTo(20, -30, 220, -40, LR + 30, -30)
    flap.lineTo(LR + 30, 170)
    flap.close()
    c.drawPath(flap, fill((250, 140, 160), 175))
    edge = skia.Path()
    edge.moveTo(-70, gum_top(-70))
    edge.cubicTo(20, -30, 220, -40, LR + 30, -30)
    c.drawPath(edge, stroke((200, 80, 110), 7, 230))
    c.restore()
    c.drawCircle(0, 0, LR, stroke(NAVY, 12))
    c.restore()
    # belt direction arrow over the lens
    if t > B(4):
        aa = seg(t, B(4), B(4.6))
        arc = skia.Path()
        arc.moveTo(lx + 300, ly - 200)
        arc.quadTo(lx + 60, ly - 330, lx - 200, ly - 230)
        c.drawPath(arc, P(Color=C(*GOLD, 255 * aa), Style=skia.Paint.kStroke_Style, StrokeWidth=14,
                          StrokeCap=skia.Paint.kRound_Cap,
                          PathEffect=skia.DashPathEffect.Make([38, 24], t * 140)))
        hd = skia.Path()
        hd.moveTo(lx - 250, ly - 205)
        hd.lineTo(lx - 190, ly - 265)
        hd.lineTo(lx - 175, ly - 195)
        hd.close()
        c.drawPath(hd, fill(GOLD, 255 * aa))
    caption(c, t, 0.0, B(2) - 0.1, "q", 1500, 130, GOLD)
    caption(c, t, B(2), B(4.5), "r1", 1780, 66)
    caption(c, t, B(4.6), B(7.6), "r2", 1780, 72)
    caption(c, t, B(7.7), 99, "r3", 1700, 58)
    caption(c, t, B(9.2), 99, "r4", 1810, 80, GOLD)
    return f


def pile(t):
    f, c = reef(t + 40)
    # shark cruises across, dropping teeth that pile up on the sand
    sx = 1300 - t * 260
    mx, my = shark(c, sx, 1120 + 30 * math.sin(t * 1.5), 0.75, t, mouth=0.5)
    rng = np.random.default_rng(11)
    n = int(clamp(t / (S4 - S3 - 0.6)) * 160)
    for j in range(160):
        x = rng.uniform(80, W - 80)
        y = SAND_Y + 30 + rng.uniform(-10, 60) - 50 * math.exp(-((x - 540) / 260) ** 2)
        rot = rng.uniform(-80, 80)
        if j >= n:
            continue
        dt = (n - j) / 40.0
        drop = clamp(dt * 3)
        yy = lerp(1180, y, ease_io(drop))
        c.save()
        c.translate(x, yy)
        c.rotate(rot + (1 - drop) * 360)
        c.scale(0.7, 0.7)
        c.drawPath(tooth_path(70, 110), fill((255, 255, 255)))
        c.drawPath(tooth_path(70, 110), stroke(NAVY, 8))
        c.restore()
    cnt = int(30000 * ease_io(seg(t, 0.3, 2.8)) / 100) * 100
    s = f"{K.ar_num(cnt // 1000)}٬{K.ar_num(cnt % 1000).rjust(3, '٠')}" if cnt >= 1000 else K.ar_num(cnt)
    K.boxed(c, s, 540, 640, 150, 1.0, 1.0, wipe=1.0)
    caption(c, t, 0.0, 99, "p1", 330, 78, WHITE)
    caption(c, t, 0.2, 99, "p3", 440, 44, (220, 240, 255), font="m")
    caption(c, t, B(5.2), 99, "p2", 830, 62, GOLD)
    return f


def end(t):
    f, c = reef(t + 60)
    sx = 540 + 30 * math.sin(t * 1.1)
    shark(c, sx, 1000, 0.95, t, mouth=0.75)
    # sparkle on the grin
    for j in range(4):
        a = 0.5 + 0.5 * math.sin(t * 6 + j * 1.6)
        x, y = sx - 230 + j * 30, 1050 + 20 * j
        star(c, x, y - 60, 26 * a, (255, 255, 255), 255 * a)
    caption(c, t, 0.0, 99, "e1", 330, 62)
    caption(c, t, 0.5, 99, "e2", 470, 70, GOLD)
    caption(c, t, 0.9, 99, "src", 1840, 32, (225, 240, 255), font="m")
    return f


def star(c, x, y, r, col, a=255):
    p = skia.Path()
    p.moveTo(x, y - r)
    for k in range(4):
        an = -math.pi / 2 + (k + 1) * math.pi / 2
        mid = an - math.pi / 4
        p.quadTo(x + math.cos(mid) * r * 0.18, y + math.sin(mid) * r * 0.18, x + math.cos(an) * r, y + math.sin(an) * r)
    p.close()
    c.drawPath(p, fill(col, a))


def caption(c, t, t0, t1, key, y, size, color=WHITE, font="x"):
    K.caption(c, t, t0, t1, CAPS.get(key, key), y, size, color, font)


def vivid(f, amt=1.12):
    img = f[..., :3].astype(np.int32)
    g = ((img[..., 0] * 77 + img[..., 1] * 150 + img[..., 2] * 29) >> 8)[..., None]
    f[..., :3] = np.clip(g + (img - g) * amt, 0, 255).astype(np.uint8)
    return f


HITS = [0.0, S1, S2, S2 + B(9.2), S3, S3 + B(5.2), S4]


def frame(t):
    if t < S1:
        f = hook(t)
    elif t < S2:
        f = compare(t - S1)
    elif t < S3:
        f = conveyor(t - S2)
    elif t < S4:
        f = pile(t - S3)
    elif t < S5:
        f = end(t - S4)
    else:
        f = hook(t - END)                                  # runs into the opening frame -> seamless replay
    f = vivid(f)
    if t > 0:
        f = K.finish(f, t, BEAT, HITS, beat0=0.0)
    return f


def audio(path):
    """One ambient track shaped to the story: muffled under «إزاي؟», a breath of silence, then it opens on the
    count; soft chimes on each reveal."""
    from scipy.signal import butter, sosfilt
    m = K.load_audio(MUSIC, MUSIC_START, END + 0.5)
    lp = sosfilt(butter(2, 650, "lowpass", fs=K.SR, output="sos"), m, axis=0).astype(np.float32)
    tt = np.arange(len(m)) / K.SR
    sg = lambda a, b: K.seg_arr(tt, a, b)
    muff = sg(S2 - 0.2, S2 + 0.3) * (1 - sg(S2 + B(4) - 0.1, S2 + B(4)))
    muff = np.maximum(muff, sg(S3 - 1.2, S3 - 0.4) * (1 - sg(S3 - 0.05, S3)))
    gain = (1 - (tt > S3 - 0.4) * (tt < S3)) * (1 + 0.35 * sg(S3, S3 + 0.3) * (1 - sg(S4, S4 + 1.0)))
    mm = (m * (1 - muff)[:, None] + lp * muff[:, None] * 1.25) * gain[:, None]
    ev = [(h, K.sfx_ding(880 * 2 ** ((i % 5) * 2 / 12), 1.4, 0.05)) for i, h in enumerate(HITS[1:])]
    ev += [(0.55, K.sfx_ding(1320, 0.6, 0.04)), (1.9, K.sfx_ding(1480, 0.6, 0.04)),
           (S3 - 2.2, K.sfx_rise(1.8, 160, 640, 0.04))]
    K.write_wav(path, K.mix(mm, ev, END, music_gain=0.6, fade_out=1.5))


if __name__ == "__main__":
    K.fs_rules.assert_binding()
    cmd = sys.argv[1]
    if cmd == "frame":
        from PIL import Image
        Image.fromarray(frame(float(sys.argv[2]))[..., :3]).save(sys.argv[3])
    elif cmd == "sheet":
        ts = [0.0, 1.2, S1 + 0.8, S1 + 2.8, S2 + 0.5, S2 + B(3), S2 + B(6), S2 + B(10.5), S3 + 0.6, S3 + 2.0,
              S3 + B(7), S4 + 1.5, S5 + 0.3, END - 0.05]
        K.sheet(frame, ts, sys.argv[2], cols=5, scale=0.3)
    elif cmd == "render":
        wav = sys.argv[2] + ".wav"
        audio(wav)
        K.render(frame, END, sys.argv[2], wav)
        os.remove(wav)
