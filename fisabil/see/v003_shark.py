# -*- coding: utf-8 -*-
"""FS-V003 «سنان قرش الليمون» — «شوف بعينك», animated cartoon (moaz Dec 20: animals, shark, colours, real moving
cartoon, a human figure, interactive, a story that hooks; no "oooh" pad music).

Facts:
- Save Our Seas Foundation, "Shark teeth": "a lemon shark may shed more than 30,000 teeth over the course of its
  lifespan"; "a shark can lose at least one of its teeth every week"; "lost teeth can sometimes be replaced in as
  little as 24 hours"; shark teeth are "the most abundant vertebrate fossil in the world" (found on beaches).
- Natural History Museum, London, "What can shark teeth tell us?": rows of teeth "push forward ... like a conveyor
  belt"; a lost tooth "can be replaced within 24 hours".
- Humans: 20 milk teeth + 32 adult teeth = 52 -> 30,000 / 52 = 577 («أكتر من ٥٠٠ مرة»).
Story: a kid finds a shark tooth on the beach (hook) -> guess with three answers (comment) -> you change your
teeth once, the shark every week -> conveyor-belt jaw -> answer 30,000 -> back on the beach: that's why the beach
is full of them -> loops into frame 0.
Music: an original marimba/pizzicato groove synthesised here (no pads, no voices), shaped to the story.

  python v003_shark.py sheet OUT.jpg | frame T OUT.png | render OUT.mp4
"""
import os, sys, math
import numpy as np
import skia
import see_kit as K
from see_kit import W, H, seg, smooth, ease_out, ease_io, back, lerp, clamp, WHITE, GOLD

CODE = "FS-V003"
BEAT = 0.51085                      # one quarter note of the score (117.5 BPM)
B = lambda n: n * BEAT

S1, S2, S3, S4, S5, END = B(6.5), B(14), B(20), B(31), B(39), B(45)
LOOP = B(2.5)                       # last 2.5 beats replay the hook's lead-in -> seamless loop
TOTAL = END + LOOP

CAPS = {
    "k1": "القرش ده حاول ياكل الصدفة دي…",
    "k2": "وسنته طارت!",
    "k3": "بس عنده غيرها جاهزة!",
    "name": "قرش الليمون",
    "g1": "خمن: بيغيّر كام سنة في عمره؟",
    "g2": "اكتب رقمك في الكومنت… الإجابة في الآخر",
    "c1": "إنت: سنانك بتتغيّر مرة واحدة بس",
    "c2": "هو: سنة كل أسبوع تقريبًا!",
    "q": "إزاي؟",
    "r1": "جوه بقه صفوف سنان مستخبية",
    "r2": "بتتحرك لقدام… زي السير",
    "r3": "سنة وقعت؟ اللي وراها تاخد مكانها",
    "r4": "ممكن في يوم واحد بس!",
    "a0": "الإجابة:",
    "p2": "أكتر من ٥٠٠ مرة قد سنانك كلها",
    "b1": "عشان كده الشط مليان سنان قرش!",
    "e2": "بكرة: أكبر سمكة في العالم… بتاكل إيه؟",
    "src": "المصدر: مؤسسة Save Our Seas ومتحف التاريخ الطبيعي - لندن",
}
CHOICES = ["١٠٠", "١٬٠٠٠", "٣٠٬٠٠٠"]

C = lambda r, g, b, a=255: skia.Color(int(r), int(g), int(b), int(clamp(a / 255) * 255))
NAVY = (22, 34, 78)
SHARK_TOP, SHARK_MID, BELLY = (196, 160, 78), (232, 200, 112), (255, 248, 226)   # lemon shark: yellow-brown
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


def shark(c, x, y, s, t, mouth=0.35, blink=None, roll=0.0, swim=1.0, teeth=True, gap=0.0, regrow=0.0, eyes="normal",
          brow=0.0):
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
    # second dorsal fin almost as big as the first: the lemon shark's field mark
    u1 = 0.76
    bx, by = -L / 2 + u1 * L, spine(u1) - top(u1) * (1 - 0.55 * u1 ** 3) + 6
    d2 = skia.Path()
    d2.moveTo(bx - 45, by + 4)
    d2.cubicTo(bx - 15, by - 55, bx + 8, by - 105, bx + 32, by - 112)
    d2.cubicTo(bx + 24, by - 66, bx + 38, by - 24, bx + 60, by + 4)
    d2.close()
    c.drawPath(d2, fill(SHARK_TOP))
    c.drawPath(d2, ol)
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
            sc_k = 1.0
            if k == 2 and gap > 0:                          # the lost tooth: gone, then the next row flips up
                sc_k = regrow
                if sc_k <= 0.02:
                    continue
            c.save()
            c.translate(tx2, my - 2)
            c.rotate(180 + (1 - sc_k) * 90)
            c.scale(sc_k, sc_k)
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
    er = 44 if eyes == "wide" else 34
    c.drawCircle(0, 0, er, fill((255, 255, 255)))
    c.drawCircle(0, 0, er, stroke(NAVY, 6))
    if eyes == "dizzy":                                     # spiral eye
        sp = skia.Path()
        for j in range(60):
            an = j * 0.35 + t * 9
            r = 2 + j * 0.45
            (sp.moveTo if j == 0 else sp.lineTo)(math.cos(an) * r, math.sin(an) * r)
        c.drawPath(sp, stroke(NAVY, 5))
    else:
        pr = 13 if eyes == "wide" else 19
        c.drawCircle(-8, 2, pr, fill(NAVY))
        c.drawCircle(-12, -4, pr * 0.37, fill((255, 255, 255)))
    c.restore()
    if brow > 0:                                            # sneaky eyebrow
        c.drawLine(ex - 40, ey - 40 - 6 * brow, ex + 36, ey - 52 + 14 * brow, stroke(NAVY, 10))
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



# ---------------- the beach ----------------
_beach = {}


def _beach_static():
    if _beach:
        return
    img = np.zeros((H, W, 4), np.uint8)
    yy = np.linspace(0, 1, 760)[:, None]
    sky = np.array([90, 190, 255]) * (1 - yy) + np.array([200, 240, 255]) * yy
    img[:760, :, :3] = sky[:, None, :].astype(np.uint8)
    img[..., 3] = 255
    s = skia.Surface(img)
    c = s.getCanvas()
    sand = skia.Path()
    sand.moveTo(0, 1060)
    for x in range(0, W + 31, 30):
        sand.lineTo(x, 1040 + 22 * math.sin(x * 0.006))
    sand.lineTo(W, H)
    sand.lineTo(0, H)
    sand.close()
    c.drawPath(sand, P(Shader=skia.GradientShader.MakeLinear([(0, 1030), (0, H)], [C(255, 226, 150), C(240, 196, 118)])))
    rng = np.random.default_rng(8)
    for _ in range(220):
        c.drawCircle(rng.uniform(0, W), rng.uniform(1080, H), rng.uniform(1.5, 4), fill((205, 160, 95), 130))
    for x, y, col in ((150, 1700, (255, 160, 180)), (930, 1620, (255, 200, 120)), (820, 1820, (250, 240, 230))):
        sh = skia.Path()                                     # shells
        sh.moveTo(x - 34, y + 10)
        sh.quadTo(x, y - 46, x + 34, y + 10)
        sh.close()
        c.drawPath(sh, fill(col))
        c.drawPath(sh, stroke((170, 110, 90), 5))
        for k in (-16, 0, 16):
            c.drawLine(x, y + 8, x + k, y - 24, stroke((170, 110, 90), 3))
    _beach["img"] = img


def beach(t):
    _beach_static()
    f = _beach["img"].copy()
    s, c = K.canvas_on(f)
    # sun + rays
    K.glow(c, 860, 190, 120, (255, 236, 150), 0.6)
    c.drawCircle(860, 190, 78, fill((255, 222, 90)))
    for k in range(12):
        an = k * math.pi / 6 + t * 0.3
        c.drawLine(860 + math.cos(an) * 100, 190 + math.sin(an) * 100, 860 + math.cos(an) * 135,
                   190 + math.sin(an) * 135, stroke((255, 222, 90), 9, 200))
    # clouds drifting
    for k, (y, sc, sp) in enumerate(((150, 1.0, 22), (330, 0.7, 14), (250, 0.85, 18))):
        x = (k * 420 + t * sp) % (W + 400) - 200
        for dx, dy, r in ((0, 0, 60), (60, -26, 70), (125, 0, 58), (60, 18, 60)):
            c.drawCircle(x + dx * sc, y + dy * sc, r * sc, fill((255, 255, 255), 235))
    # sea with moving wave lines
    sea = skia.Path()
    sea.moveTo(0, 760)
    sea.lineTo(W, 760)
    sea.lineTo(W, 1060)
    sea.lineTo(0, 1060)
    sea.close()
    c.drawPath(sea, P(Shader=skia.GradientShader.MakeLinear([(0, 760), (0, 1060)], [C(30, 140, 220), C(60, 210, 220)])))
    # lemon-shark fins cruising in the sea (the owner of the tooth is still around)
    for k, (y0, sp) in enumerate(((840, 90), (905, -60))):
        x = (k * 600 + t * sp) % (W + 300) - 150
        fin = skia.Path()
        fin.moveTo(x - 40, y0)
        fin.cubicTo(x - 20, y0 - 40, x, y0 - 70, x + 18, y0 - 78)
        fin.cubicTo(x + 12, y0 - 40, x + 22, y0 - 15, x + 40, y0)
        fin.close()
        c.drawPath(fin, fill(SHARK_TOP))
        c.drawPath(fin, stroke(NAVY, 5))
        c.drawLine(x - 60, y0 + 2, x + 60, y0 + 2, stroke((255, 255, 255), 5, 200))
    for j in range(6):
        y = 790 + j * 48
        wave = skia.Path()
        x0 = -80 + ((t * (40 + j * 8)) % 160)
        wave.moveTo(x0, y)
        x = x0
        while x < W + 80:
            wave.quadTo(x + 40, y - 12, x + 80, y)
            x += 80
        c.drawPath(wave, stroke((255, 255, 255), 4, 120 + j * 15))
    # foam where the sea meets the sand
    foam = skia.Path()
    foam.moveTo(0, 1050)
    for x in range(0, W + 21, 20):
        foam.lineTo(x, 1046 + 12 * math.sin(x * 0.03 + t * 2.4) + 8 * math.sin(t * 1.3))
    c.drawPath(foam, stroke((255, 255, 255), 14, 230))
    return f, c


def kid(c, x, y, s, t, arm=1.0, look=(0.3, -0.6), mouth=0.6, tooth=True, bucket=0.0):
    """Cartoon kid (feet at x, y). arm = how high the right hand holds the shark tooth."""
    SK, SKD = (196, 132, 72), (150, 95, 52)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bob = 6 * math.sin(t * 5)
    ol = stroke(NAVY, 7)
    # legs + shorts
    for lx in (-50, 50):
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(lx - 28, -190, 56, 190), 26, 26)
        c.drawRRect(r, fill(SK))
        c.drawRRect(r, ol)
        c.drawOval(skia.Rect.MakeXYWH(lx - 46, -24, 92, 34), fill((240, 80, 80)))
        c.drawOval(skia.Rect.MakeXYWH(lx - 46, -24, 92, 34), ol)
    sh = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-112, -260 + bob, 224, 110), 30, 30)
    c.drawRRect(sh, fill((40, 110, 230)))
    c.drawRRect(sh, ol)
    # body (T-shirt)
    body = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120, -480 + bob, 240, 250), 70, 70)
    c.drawRRect(body, fill((255, 140, 40)))
    c.drawRRect(body, ol)
    c.drawLine(-90, -360 + bob, 90, -360 + bob, stroke((255, 220, 80), 22))
    # left arm (waves a little) and right arm holding the tooth up
    sx, sy = -105, -440 + bob
    wv = math.sin(t * 6) * 0.25
    ex, ey = sx - 80, sy + 120 - 40 * wv
    c.drawLine(sx, sy, ex, ey, stroke(NAVY, 52))
    c.drawLine(sx, sy, ex, ey, stroke(SK, 38))
    if bucket > 0:
        _bucket(c, ex - 10, ey + 40, bucket, t)
    c.drawCircle(ex, ey, 26, fill(SK))
    c.drawCircle(ex, ey, 26, ol)
    rx, ry = 105, -440 + bob
    hx = rx + lerp(70, 70, arm)
    hy = ry + lerp(140, -230, arm)
    mx = rx + lerp(80, 120, arm)
    my = ry + lerp(70, -100, arm)
    for p, w in ((NAVY, 52), (SK, 38)):
        c.drawLine(rx, ry, mx, my, stroke(p, w))
        c.drawLine(mx, my, hx, hy, stroke(p, w))
    if tooth:
        c.save()
        c.translate(hx, hy - 50)
        c.rotate(8 * math.sin(t * 3))
        c.drawPath(tooth_path(80, 120), fill((250, 250, 245)))
        c.drawPath(tooth_path(80, 120), stroke(NAVY, 7))
        c.drawLine(-14, -20, -4, -80, stroke((255, 255, 255), 6, 255))
        c.restore()
        g = 0.5 + 0.5 * math.sin(t * 4)
        star(c, hx + 50, hy - 150, 30 + 14 * g, (255, 255, 255), 255 * (0.4 + 0.6 * g))
        star(c, hx - 50, hy - 100, 16 + 8 * (1 - g), (255, 240, 160), 255 * (0.4 + 0.6 * (1 - g)))
    c.drawCircle(hx, hy, 28, fill(SK))
    c.drawCircle(hx, hy, 28, ol)
    # head
    hy0 = -600 + bob
    c.drawCircle(-122, hy0 + 10, 28, fill(SK))
    c.drawCircle(122, hy0 + 10, 28, fill(SK))
    c.drawCircle(0, hy0, 125, fill(SK))
    c.drawCircle(0, hy0, 125, ol)
    for dx, dy, r in ((-80, -80, 50), (-30, -110, 55), (30, -112, 55), (82, -82, 50), (0, -95, 50), (-105, -30, 36),
                      (105, -32, 36)):
        c.drawCircle(dx, hy0 + dy, r, fill((40, 26, 20)))
    # eyes look at the tooth
    lx, ly = look
    for ex2 in (-44, 44):
        c.drawOval(skia.Rect.MakeXYWH(ex2 - 26, hy0 - 30, 52, 62), fill((255, 255, 255)))
        c.drawOval(skia.Rect.MakeXYWH(ex2 - 26, hy0 - 30, 52, 62), stroke(NAVY, 5))
        c.drawCircle(ex2 + 10 * lx, hy0 + 2 + 14 * ly, 15, fill(NAVY))
        c.drawCircle(ex2 + 10 * lx + 5, hy0 - 4 + 14 * ly, 5, fill((255, 255, 255)))
        c.drawArc(skia.Rect.MakeXYWH(ex2 - 26, hy0 - 62, 52, 30), 200, 140, False, stroke((40, 26, 20), 7))
    c.drawOval(skia.Rect.MakeXYWH(-96, hy0 + 30, 40, 22), fill((255, 120, 120), 120))
    c.drawOval(skia.Rect.MakeXYWH(56, hy0 + 30, 40, 22), fill((255, 120, 120), 120))
    m = skia.Path()
    m.moveTo(-46, hy0 + 52)
    m.cubicTo(-30, hy0 + 52 + 70 * mouth, 30, hy0 + 52 + 70 * mouth, 46, hy0 + 52)
    m.close()
    c.drawPath(m, fill((140, 40, 60)))
    c.save()
    c.clipPath(m, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(-46, hy0 + 50, 92, 14), fill((255, 255, 255)))
    c.restore()
    c.drawPath(m, stroke(NAVY, 6))
    c.restore()


def _bucket(c, x, y, full, t):
    b = skia.Path()
    b.moveTo(x - 80, y)
    b.lineTo(x + 80, y)
    b.lineTo(x + 62, y + 150)
    b.lineTo(x - 62, y + 150)
    b.close()
    rng = np.random.default_rng(4)
    for j in range(int(26 * full)):                         # teeth heaped above the rim
        tx, ty = rng.uniform(-70, 70), rng.uniform(-50, 20) - 30 * (1 - abs(rng.uniform(-1, 1)))
        c.save()
        c.translate(x + tx, y + ty)
        c.rotate(rng.uniform(-60, 60))
        c.scale(0.4, 0.4)
        c.drawPath(tooth_path(80, 120), fill((250, 250, 245)))
        c.drawPath(tooth_path(80, 120), stroke(NAVY, 9))
        c.restore()
    c.drawPath(b, fill((60, 200, 230)))
    c.drawPath(b, stroke(NAVY, 7))
    c.drawLine(x - 70, y + 40, x + 70, y + 40, stroke((255, 255, 255), 8, 180))
    c.drawArc(skia.Rect.MakeXYWH(x - 80, y - 90, 160, 180), 180, 180, False, stroke(NAVY, 6))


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


# ---------------- scenes ----------------
def clam(c, x, y, t, hit=0.0):
    """Rock-hard clam with a smug face."""
    c.save()
    c.translate(x, y)
    c.drawOval(skia.Rect.MakeXYWH(-150, 40, 300, 90), fill((120, 110, 140)))          # rock
    c.drawOval(skia.Rect.MakeXYWH(-150, 40, 300, 90), stroke(NAVY, 7))
    c.rotate(-6 * hit * math.sin(t * 50))
    sh = skia.Path()
    sh.moveTo(-110, 50)
    sh.cubicTo(-120, -60, 120, -60, 110, 50)
    sh.close()
    c.drawPath(sh, fill((255, 150, 190)))
    for k in range(-3, 4):
        c.drawLine(0, 48, k * 30, -30 + abs(k) * 6, stroke((220, 90, 140), 6))
    c.drawPath(sh, stroke(NAVY, 7))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-115, 40, 230, 26), 12, 12), fill((240, 120, 170)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-115, 40, 230, 26), 12, 12), stroke(NAVY, 6))
    for ex in (-34, 34):                                     # half-closed smug eyes
        c.drawCircle(ex, 0, 20, fill((255, 255, 255)))
        c.drawCircle(ex - 4, 4, 9, fill(NAVY))
        c.drawLine(ex - 22, -6, ex + 22, -6, stroke(NAVY, 7))
    c.drawArc(skia.Rect.MakeXYWH(-22, 14, 44, 20), 10, 160, False, stroke(NAVY, 6))
    c.restore()


def hook(t):
    """Frame 0: a sneaky lemon shark lunges at a clam... CHOMP, a tooth flies out, dizzy, gap grin, the next
    tooth flips up into place."""
    f, c = reef(t)
    T0 = 0.32                                               # the bite
    bite = seg(t, T0 - 0.06, T0 + 0.02)
    hit = clamp(1 - (t - T0) / 0.5) if t > T0 else 0.0
    clam(c, 215, 1340, t, hit)
    if t < T0:
        x, mouth, eyes, brow, roll = 520 - 220 * t, 0.95, "normal", 1.0, -4.0
    else:
        x = 440 + 22 * math.exp(-(t - T0) * 6) * math.sin((t - T0) * 30)
        mouth = 0.0 if t < 1.5 else 0.5 * ease_out(seg(t, 1.5, 1.8))
        eyes = "dizzy" if t < 1.45 else ("wide" if t < 2.6 else "normal")
        brow, roll = 0.0, 6 * math.sin((t - T0) * 7) * (t < 1.45)
    mouth = mouth * (1 - bite) if t < T0 + 0.02 else mouth
    regrow = ease_out(seg(t, 2.15, 2.5))
    mx, my = shark(c, x + 60, 1170, 1.5, t, mouth=mouth, eyes=eyes, brow=brow, roll=roll, gap=1.0 if t > T0 else 0.0,
                   regrow=regrow if t > T0 else 1.0, swim=0.6)
    if t > T0:
        k = (t - T0) / 1.9                                 # the lost tooth flies up over the shark and sinks
        if k < 1:
            c.save()
            K.glow(c, mx + 260 * k, my - 20 - 1900 * k + 1500 * k * k, 70, GOLD, 0.55)
            c.translate(mx + 260 * k, my - 20 - 1900 * k + 1500 * k * k)
            c.rotate(720 * k)
            c.scale(2.3, 2.3)
            c.drawPath(tooth_path(40, 48), fill((255, 255, 255)))
            c.drawPath(tooth_path(40, 48), stroke(NAVY, 4))
            c.restore()
        if t < 1.45:                                        # stars circling the dizzy head
            for j in range(3):
                an = t * 7 + j * 2.1
                star(c, x - 240 + math.cos(an) * 120, 930 + math.sin(an) * 30, 26, GOLD)
        if 2.15 < t < 2.9:                                  # sparkle on the new tooth
            k = seg(t, 2.15, 2.9)
            star(c, mx + 10, my - 70, 50 * math.sin(math.pi * k), (255, 255, 255))
    if T0 < t < T0 + 0.25:                                  # impact burst
        k = (t - T0) / 0.25
        for j in range(8):
            an = j * math.pi / 4
            c.drawLine(260 + math.cos(an) * (60 + 120 * k), 1230 + math.sin(an) * (60 + 120 * k),
                       260 + math.cos(an) * (90 + 170 * k), 1230 + math.sin(an) * (90 + 170 * k),
                       stroke((255, 255, 255), 10, 255 * (1 - k)))
    caption(c, t, -99, 99, "k1", 300, 76)
    caption(c, t, T0 + 0.1, 2.1, "k2", 430, 96, GOLD)
    caption(c, t, 2.2, 99, "k3", 430, 84, GOLD)
    return f


BTN_COLS = [(255, 95, 140), (150, 100, 255), (30, 200, 170)]


def button(c, i, y, a=1.0, sc=1.0, state=0, t=0.0):
    """Answer button. state 0 normal, 1 wrong (dim + strike), 2 right (gold + check + glow)."""
    if a <= 0.01:
        return
    w, h = 640, 150
    col = BTN_COLS[i] if state != 2 else GOLD
    c.save()
    c.translate(540, y)
    c.scale(sc, sc)
    if state == 2:
        K.glow(c, 0, 0, 260, GOLD, 0.45 * a * (0.8 + 0.2 * math.sin(t * 8)), 70)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2 + 12, w, h), 40, 40)
    c.drawRRect(rr, fill(tuple(int(v * 0.6) for v in col), 255 * a * (0.45 if state == 1 else 1)))
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 40, 40)
    c.drawRRect(rr, fill(col, 255 * a * (0.45 if state == 1 else 1)))
    c.drawRRect(rr, stroke(NAVY, 7, 255 * a))
    ink = NAVY if state == 2 else WHITE
    K.draw_text(c, CHOICES[i], 0, 0, 92, ink, "x", a * (0.55 if state == 1 else 1), shadow=state != 2)
    if state == 1:
        c.drawLine(-w / 2 + 40, 0, w / 2 - 40, 0, stroke((255, 255, 255), 10, 220 * a))
    if state == 2:
        ck = skia.Path()
        ck.moveTo(-w / 2 + 50, 0)
        ck.lineTo(-w / 2 + 85, 38)
        ck.lineTo(-w / 2 + 150, -40)
        c.drawPath(ck, stroke(NAVY, 18, 255 * a))
    c.restore()


def guess(t):
    f, c = reef(t + 3)
    sx = 1250 - 620 * ease_out(seg(t, 0.0, 1.2)) + 30 * math.sin(t * 1.2)
    shark(c, sx, 1330, 0.95, t, mouth=0.5)
    K.pill(c, CAPS["name"], sx - 40, 1110, 40, seg(t, 0.6, 0.9))
    for i in range(3):
        k = seg(t, 0.5 + i * 0.25, 0.85 + i * 0.25)
        button(c, i, 560 + i * 185, clamp(k * 2), 0.8 + 0.2 * back(k))
    # countdown ring 3-2-1
    tc = t - 2.0
    if tc > 0:
        n = 3 - int(min(tc, 2.99))
        cx, cy = 540, 1590
        c.drawCircle(cx, cy, 70, fill((10, 30, 70), 170))
        arc = skia.Path()
        arc.addArc(skia.Rect.MakeXYWH(cx - 70, cy - 70, 140, 140), -90, 360 * (1 - (tc % 1)))
        c.drawPath(arc, stroke(GOLD, 12))
        K.draw_text(c, K.ar_num(n), cx, cy, 78, WHITE, "x", 1.0)
    caption(c, t, 0.0, 99, "g1", 300, 72)
    caption(c, t, 1.2, 99, "g2", 1780, 46, (225, 240, 255), font="m")
    return f


def compare(t):
    """Top: the kid's face, one milk tooth drops and one adult tooth grows. Bottom: the shark keeps shedding."""
    f, c = reef(t + 9, dim=0.15)
    # kid face close-up in a round window
    cx, cy, R = 540, 760, 300
    win = skia.Path()
    win.addCircle(cx, cy, R)
    c.drawCircle(cx, cy, R + 12, fill((255, 255, 255)))
    c.save()
    c.clipPath(win, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(cx - R, cy - R, 2 * R, 2 * R), fill((255, 230, 170)))
    kid_face(c, cx, cy + 40, 2.05, t)
    c.restore()
    c.drawCircle(cx, cy, R, stroke(NAVY, 10))
    # shark below shedding teeth nonstop
    mx, my = shark(c, 560 + 25 * math.sin(t * 1.4), 1330, 0.8, t, mouth=0.65)
    for j in range(6):
        flying_tooth(c, mx, my, ((t - 0.4 - j * 0.45) % 2.7) / 1.5, 0.7)
    caption(c, t, 0.0, 99, "c1", 330, 60)
    caption(c, t, 1.4, 99, "c2", 1760, 74, GOLD)
    return f


def kid_face(c, x, y, s, t):
    """Big smiling face: the milk tooth wiggles, pops out, the adult tooth grows into the gap (only once)."""
    SK = (196, 132, 72)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for dx, dy, r in ((-80, -80, 50), (-30, -110, 55), (30, -112, 55), (82, -82, 50), (0, -95, 50)):
        c.drawCircle(dx, dy, r, fill((40, 26, 20)))
    c.drawCircle(0, 0, 125, fill(SK))
    c.drawCircle(0, 0, 125, stroke(NAVY, 5))
    for dx, dy, r in ((-80, -80, 46), (-30, -108, 50), (30, -110, 50), (82, -82, 46), (-108, -36, 30), (108, -36, 30)):
        c.drawCircle(dx, dy, r, fill((40, 26, 20)))
    for ex in (-44, 44):
        c.drawOval(skia.Rect.MakeXYWH(ex - 22, -40, 44, 52), fill((255, 255, 255)))
        c.drawCircle(ex, -12, 13, fill(NAVY))
        c.drawCircle(ex + 4, -18, 4, fill((255, 255, 255)))
    m = skia.Path()
    m.moveTo(-56, 36)
    m.cubicTo(-36, 110, 36, 110, 56, 36)
    m.close()
    c.drawPath(m, fill((140, 40, 60)))
    c.save()
    c.clipPath(m, doAntiAlias=True)
    pop = seg(t, 0.8, 1.6)
    grow = ease_out(seg(t, 1.7, 2.6))
    for k in range(6):
        tx = -45 + k * 18
        if k == 2:
            continue
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(tx - 8, 34, 16, 22), 4, 4), fill((255, 255, 255)))
    # the adult tooth grows in the gap
    gh = 24 * grow
    if gh > 0.5:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-17, 34, 18, gh), 4, 4), fill((255, 255, 250)))
    c.restore()
    if pop < 1:                                             # milk tooth wiggles then flies out
        wig = math.sin(t * 40) * 6 * (t < 0.8)
        yy = 45 + 140 * pop ** 2
        c.save()
        c.translate(-8 + 30 * pop, yy - 60 * math.sin(math.pi * pop))
        c.rotate(wig + 400 * pop)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-8, -11, 16, 22), 4, 4), fill((255, 255, 255)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-8, -11, 16, 22), 4, 4), stroke(NAVY, 2))
        c.restore()
    c.drawPath(m, stroke(NAVY, 4))
    c.restore()


def answer(t):
    f, c = reef(t + 40)
    # buttons come back: two wrong, the right one turns gold
    st = 2 if t > 0.9 else 0
    for i in range(3):
        s_i = (1 if i < 2 else 2) if t > 0.9 else 0
        button(c, i, 560 + i * 185, 1.0, 1.0 + (0.08 * back(seg(t, 0.9, 1.25)) if i == 2 else 0), s_i, t)
    if t > 0.9:
        for j in range(10):                                   # confetti from the right answer
            k = (t - 0.9) / 1.4
            if k < 1:
                an = j * 0.63
                xx = 540 + math.cos(an) * 520 * k
                yy = 930 + math.sin(an) * 300 * k + 400 * k * k
                c.drawRect(skia.Rect.MakeXYWH(xx, yy, 22, 12), fill(CORALS[j % 5], 255 * (1 - k)))
    # shark drops teeth that pile up
    sx = 1300 - t * 280
    shark(c, sx, 1250 + 30 * math.sin(t * 1.5), 0.7, t, mouth=0.5)
    rng = np.random.default_rng(11)
    n = int(clamp(t / 3.6) * 150)
    for j in range(150):
        x = rng.uniform(70, W - 70)
        y = SAND_Y + 40 + rng.uniform(-10, 60) - 50 * math.exp(-((x - 540) / 260) ** 2)
        rot = rng.uniform(-80, 80)
        if j >= n:
            continue
        drop = clamp((n - j) / 40.0 * 3)
        yy = lerp(1300, y, ease_io(drop))
        c.save()
        c.translate(x, yy)
        c.rotate(rot + (1 - drop) * 360)
        c.scale(0.6, 0.6)
        c.drawPath(tooth_path(70, 110), fill((255, 255, 255)))
        c.drawPath(tooth_path(70, 110), stroke(NAVY, 8))
        c.restore()
    caption(c, t, 0.0, 99, "a0", 330, 80)
    caption(c, t, 1.9, 99, "p2", 1090, 62, GOLD)
    return f


def beach_end(t):
    f, c = beach(t + 5)
    kid(c, 420, 1800, 1.0, t, arm=0.55, look=(-0.4, 0.4), mouth=0.9, tooth=True, bucket=1.0)
    caption(c, t, 0.0, 99, "b1", 300, 72, GOLD)
    caption(c, t, 0.9, 99, "e2", 430, 62)
    caption(c, t, 1.1, 99, "src", 1870, 28, (70, 50, 30), font="m")
    return f


def vivid(f, amt=1.1):
    img = f[..., :3].astype(np.int32)
    g = ((img[..., 0] * 77 + img[..., 1] * 150 + img[..., 2] * 29) >> 8)[..., None]
    f[..., :3] = np.clip(g + (img - g) * amt, 0, 255).astype(np.uint8)
    return f


def frame(t):
    if t < S1:
        f = hook(t)
    elif t < S2:
        f = guess(t - S1)
    elif t < S3:
        f = compare(t - S2)
    elif t < S4:
        f = conveyor(t - S3)
    elif t < S5:
        f = answer(t - S4)
    elif t < END:
        f = beach_end(t - S5)
    else:
        f = hook(t - TOTAL)                                # runs into the opening frame -> seamless replay
    f = vivid(f)
    if t > 0:
        f = K.finish(f, t, BEAT, [], beat0=0.0)
    return f


# ---------------- original score (no pads, no voices) ----------------
SR = K.SR


def _note(f, dur, kind):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    if kind == "marimba":
        y = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 7) + 0.25 * np.sin(2 * np.pi * f * 3.9 * tt) * np.exp(-tt * 30)
    elif kind == "pluck":                                   # pizzicato-like
        y = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 11)
    elif kind == "bass":
        y = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.5) + 0.2 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 6)
    elif kind == "bell":
        y = sum(w * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * d) for r, w, d in ((1, 1, 2.5), (2.76, 0.4, 5), (5.4, 0.2, 9)))
    else:
        y = np.zeros(n)
    att = np.minimum(1, tt / 0.004)
    return (y * att).astype(np.float32)


def _noise_hit(dur, hp, vol, seed):
    from scipy.signal import butter, sosfilt
    n = int(dur * SR)
    x = np.random.default_rng(seed).standard_normal(n)
    x = sosfilt(butter(2, hp, "highpass", fs=SR, output="sos"), x)
    return (x * np.exp(-np.arange(n) / SR * 60) * vol).astype(np.float32)


def _kick(vol=0.5):
    n = int(0.3 * SR)
    tt = np.arange(n) / SR
    f = 55 + 60 * np.exp(-tt * 30)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 14) * vol).astype(np.float32)


def score(dur):
    """C - Am - F - G, 117.5 BPM. Sections: hook (marimba only), guess (pluck + tick), groove (all), stop before the
    answer, answer (all + bell), outro (marimba)."""
    out = np.zeros((int(dur * SR) + SR, 2), np.float32)
    def add(t0, y, pan=0.0, g=1.0):
        i = int(t0 * SR)
        y = y[:max(0, len(out) - i)] * g
        out[i:i + len(y), 0] += y * (1 - pan) * 0.7
        out[i:i + len(y), 1] += y * (1 + pan) * 0.7
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]
    arp = [0, 1, 2, 1, 2, 0, 1, 2]
    mel = [76, 74, 72, 74, 76, 76, 76, None, 74, 74, 74, None, 76, 79, 79, None]   # simple bright hook phrase
    stop0, stop1 = S4 - 0.45, S4
    eighth = BEAT / 2
    t = 0.0
    k = 0
    while t < dur:
        bar = int(t / (4 * BEAT))
        ch = chords[bar % 4]
        e = k % 8
        silent = stop0 <= t < stop1
        sect = 0 if t < S1 else 1 if t < S2 else 2 if t < S4 else 3 if t < S5 else 4 if t < END else 0
        if not silent:
            note = ch[arp[e]] + 12
            add(t, _note(hz(note), 0.6, "marimba"), pan=0.25 * (1 if e % 2 else -1), g=0.22)
            if sect in (1, 2, 3) and e in (0, 3, 6):
                add(t, _note(hz(ch[0] + 24), 0.3, "pluck"), pan=-0.3, g=0.10)
            if sect in (2, 3) and e % 2 == 0:
                add(t, _noise_hit(0.06, 6000, 0.05, k), pan=0.4)
            if sect in (2, 3, 4) and e in (0, 4):
                add(t, _note(hz(ch[0] - 24), 0.9, "bass"), g=0.32)
            if sect in (2, 3) and e in (0, 4):
                add(t, _kick(0.35))
            if sect in (0, 3, 4) and k % 2 == 0:
                m = mel[(k // 2) % 16]
                if m is not None:
                    add(t, _note(hz(m), 0.8, "bell"), pan=0.1, g=0.09)
        t += eighth
        k += 1
    return out


def audio(path):
    m = score(TOTAL + 0.3)
    ev = []
    tick = lambda: _note(1900, 0.08, "pluck") * 0.12
    for j in range(3):                                      # countdown ticks
        ev.append((S1 + 2.0 + j, tick()))
    for j in range(3):                                      # button pops
        ev.append((S1 + 0.5 + j * 0.25, _note(660 * 2 ** (j * 4 / 12), 0.25, "pluck") * 0.12))
    ev.append((S4 + 0.9, _note(1046.5, 1.8, "bell") * 0.16))           # right answer
    ev.append((S4 + 0.9, _note(1318.5, 1.8, "bell") * 0.10))
    for t0 in (0.55 + S2, 1.0 + S2):
        ev.append((t0, _note(1500, 0.12, "pluck") * 0.08))              # tooth pops
    K.write_wav(path, K.mix(m, ev, TOTAL, music_gain=1.0, fade_out=0.6))


if __name__ == "__main__":
    K.fs_rules.assert_binding()
    cmd = sys.argv[1]
    if cmd == "frame":
        from PIL import Image
        Image.fromarray(frame(float(sys.argv[2]))[..., :3]).save(sys.argv[3])
    elif cmd == "sheet":
        ts = [0.0, 1.5, S1 + 0.7, S1 + 2.6, S2 + 1.0, S2 + 2.4, S3 + 0.5, S3 + B(3), S3 + B(8.5), S4 + 0.5, S4 + 1.6,
              S4 + 3.5, S5 + 0.4, S5 + 2.4, END + 1.0, TOTAL - 0.02]
        K.sheet(frame, ts, sys.argv[2], cols=4, scale=0.3)
    elif cmd == "render":
        wav = sys.argv[2] + ".wav"
        audio(wav)
        K.render(frame, TOTAL, sys.argv[2], wav)
        os.remove(wav)
