# -*- coding: utf-8 -*-
"""FS-V002 «أطول مبنى في العالم» — «شوف بعينك» world-records line, sample 2.

Facts (CTBUH Skyscraper Center, Burj Khalifa): architectural height 828 m, 163 floors above ground,
observatory 555.7 m (level 148), top lift speed 10 m/s.  Eiffel Tower 330 m (since 2022 antenna).
Great Pyramid of Giza ~138.5 m today (2.5 Eiffels = 825 m, 6 pyramids = 831 m).
Jeddah Tower (Gulf News, Oct 2026): ~1,008 m planned, 157 floors, completion expected late 2028.
Sunset twice: horizon dip from 556 m = sqrt(2h/R) = 0.76 deg; the Sun sinks ~13.5 deg/h at Dubai -> ~3 min later
at the observatory; the lift takes about a minute.  Every height is drawn to true scale except the curved-Earth
diagram, which is labelled «مش بالمقياس».

  python v002_tower.py sheet OUT.jpg | frame T OUT.png | render OUT.mp4
"""
import os, sys, math
import numpy as np
import cv2
import skia
import see_kit as K
from see_kit import W, H, seg, smooth, ease_out, ease_io, back, lerp, clamp, WHITE, GOLD, ICE

CODE = "FS-V002"
MUSIC = os.path.join(K.HERE, "..", "music", "Wholesome.mp3")      # Kevin MacLeod, CC BY 4.0 (moaz's pick)
BEAT, MUSIC_START = 0.4644, 8.266
B = lambda n: n * BEAT
TH = B(4)
DUR = B(80)
GY = 1690                                         # ground line (px) at the base framing
TOWER_H, EIFFEL_H, PYR_H, PYR_W, JED_H, DECK_H = 828.0, 330.0, 138.5, 230.0, 1008.0, 555.7

CAPS = {
    "k1": "في المبنى ده",
    "k2": "الشمس بتغرب مرتين!",
    "k3": "إزاي؟",
    "t1": "أطول مبنى في العالم",
    "t2": "برج خليفة",
    "h": "٨٢٨ م",
    "e1": "يعني قد إيه؟",
    "e2": "برجين ونص إيفل فوق بعض",
    "eif": "إيفل",
    "p2": "أو ٦ أهرامات فوق بعض!",
    "pyr": "الهرم الأكبر",
    "y1": "وانت جنبه؟",
    "y2": "النقطة دي!",
    "u1": "الأسانسير بيطلعك الدور ١٤٨",
    "u2": "في دقيقة واحدة!",
    "deck": "٥٥٦ م",
    "s1": "تحت: الشمس غربت…",
    "s2": "اطلع بسرعة!",
    "s3": "فوق: لسه شايفها!",
    "s4": "السبب: الأرض كورة",
    "s5": "كل ما تطلع لفوق… بتشوف أبعد",
    "s6": "فوق بتغرب متأخر حوالي ٣ دقايق",
    "scale": "الرسم مش بالمقياس",
    "j1": "بس اللقب ده في خطر…",
    "j2": "برج جدة: أكتر من كيلو!",
    "j3": "بيتبني دلوقتي… ومتوقع يخلص ٢٠٢٨",
    "jed": "برج جدة",
    "bk": "برج خليفة",
    "end1": "تابع: كل يوم رقم قياسي تشوفه بعينك",
    "end2": "بكرة: أكتر فيديو اتشاف في تاريخ يوتيوب",
    "brand": "شوف بعينك",
    "src": "المصدر: مجلس المباني الشاهقة CTBUH",
}

# ---------------- tower geometry (metres; x=0 at the tower axis) ----------------
# stepped Y-plan seen from the side: setbacks alternate left/right as it spirals up
_STEPS = [(0, 76, 76), (95, 70, 66), (175, 62, 58), (250, 55, 50), (320, 46, 44), (385, 40, 36), (445, 32, 30),
          (500, 25, 24), (550, 19, 18), (590, 14, 13), (630, 10, 9.5), (665, 7.5, 7)]


def tower_path(top=TOWER_H):
    """Closed silhouette path in metres (y up)."""
    left, right = [], []
    for i, (y, l, r) in enumerate(_STEPS):
        y2 = _STEPS[i + 1][0] if i + 1 < len(_STEPS) else 700
        left += [(-l, y), (-l * 0.985, y2)]
        right += [(r, y), (r * 0.985, y2)]
    pts = right + [(5.5, 700), (2.2, 790), (0.5, TOWER_H)] + [(-0.5, TOWER_H), (-2.2, 790), (-5.5, 700)] + left[::-1]
    p = skia.Path()
    p.moveTo(pts[0][0], -pts[0][1])
    for x, y in pts[1:]:
        p.lineTo(x, -min(y, top) if y > top else -y)
    p.close()
    return p


def eiffel_path(h=EIFFEL_H):
    s = h / 330.0
    pts = [(-62, 0), (-40, 0), (-24, 40), (24, 40), (40, 0), (62, 0), (44, 57), (30, 57), (22, 115), (16, 115),
           (8, 200), (5, 276), (3, 300), (1.2, 330), (-1.2, 330), (-3, 300), (-5, 276), (-8, 200), (-16, 115),
           (-22, 115), (-30, 57), (-44, 57)]
    p = skia.Path()
    p.moveTo(pts[0][0] * s, -pts[0][1] * s)
    for x, y in pts[1:]:
        p.lineTo(x * s, -y * s)
    p.close()
    # arch cut-out
    a = skia.Path()
    a.moveTo(-36 * s, 0)
    a.cubicTo(-30 * s, -34 * s, 30 * s, -34 * s, 36 * s, 0)
    a.close()
    return skia.Op(p, a, skia.PathOp.kDifference_PathOp)


def pyramid_path():
    p = skia.Path()
    p.moveTo(-PYR_W / 2, 0)
    p.lineTo(0, -PYR_H)
    p.lineTo(PYR_W / 2, 0)
    p.close()
    return p


def jeddah_path():
    """Ghost outline of the planned Jeddah Tower: slender three-petal taper."""
    p = skia.Path()
    p.moveTo(-70, 0)
    p.cubicTo(-62, -420, -26, -820, -2, -JED_H)
    p.lineTo(2, -JED_H)
    p.cubicTo(26, -820, 62, -420, 70, 0)
    p.close()
    return p


rng = np.random.default_rng(21)
SKYLINE = []
for i in range(46):
    x = rng.uniform(-900, 900)
    if abs(x) < 130:
        continue
    SKYLINE.append((x, rng.uniform(22, 60), rng.uniform(25, 140) * (1.3 if abs(x) < 400 else 0.8)))
SKYLINE.sort(key=lambda b: -b[2])
WIN = [(rng.uniform(0, 1), rng.uniform(0, 1), rng.uniform(0.4, 1)) for _ in range(1600)]


# ---------------- camera: px per metre + where ground sits ----------------
def camera(t):
    """(scale px/m, ground y px, x offset px). Body time."""
    full = (GY - 300) / TOWER_H                       # tower fills the frame
    keys = [(0, full, GY, 0), (B(24), full, GY, 0), (B(25.5), 9.0, 1500, -88 * 9.0), (B(29), 9.0, 1500, -88 * 9.0),
            (B(30.5), full, GY, 0), (B(58), full, GY, 0), (B(60), (GY - 330) / JED_H, GY, 60), (DUR, (GY - 330) / JED_H, GY, 60)]
    for (ta, sa, ga, xa), (tb, sb, gb, xb) in zip(keys, keys[1:]):
        if t <= tb:
            k = ease_io(seg(t, ta, tb))
            return math.exp(lerp(math.log(sa), math.log(sb), k)), lerp(ga, gb, k), lerp(xa, xb, k)
    return keys[-1][1:]


def sky(c, dusk):
    """dusk 0 = golden hour, 1 = after sunset (deep blue)."""
    top = [(int(lerp(26, 8, dusk)), int(lerp(20, 12, dusk)), int(lerp(70, 40, dusk)))]
    mid = (int(lerp(150, 40, dusk)), int(lerp(60, 30, dusk)), int(lerp(110, 90, dusk)))
    low = (int(lerp(255, 90, dusk)), int(lerp(140, 60, dusk)), int(lerp(70, 110, dusk)))
    sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)],
                                        [skia.Color(*top[0]), skia.Color(*mid), skia.Color(*low)], [0, 0.55, 0.9])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def sun(c, x, y, r, alpha=1.0):
    K.glow(c, x, y, r * 4.5, (255, 150, 60), 0.35 * alpha, r * 2.4)
    K.glow(c, x, y, r * 1.8, (255, 200, 110), 0.6 * alpha, r * 0.8)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=skia.Color(255, 236, 190, int(255 * alpha))))


def city(c, s, gy, xo, night):
    for (x, w, h) in SKYLINE:
        X, Wd, Hh = 540 + xo + x * s, w * s, h * s
        if X + Wd < -50 or X - Wd > W + 50:
            continue
        col = skia.Color(int(lerp(40, 14, night)), int(lerp(28, 16, night)), int(lerp(52, 34, night)))
        c.drawRect(skia.Rect.MakeXYWH(X - Wd / 2, gy - Hh, Wd, Hh), skia.Paint(AntiAlias=True, Color=col))
    # lit windows
    p = skia.Paint(AntiAlias=True)
    for i, (u, v, b) in enumerate(WIN):
        x, w, h = SKYLINE[i % len(SKYLINE)]
        X, Wd, Hh = 540 + xo + x * s, w * s, h * s
        if Wd < 6:
            continue
        p.setColor(skia.Color(255, 214, 140, int(200 * b * (0.25 + 0.75 * night))))
        c.drawRect(skia.Rect.MakeXYWH(X - Wd / 2 + 3 + u * (Wd - 9), gy - Hh + 4 + v * (Hh - 10), 2.6, 3.6), p)
    c.drawRect(skia.Rect.MakeLTRB(0, gy, W, H), skia.Paint(Color=skia.Color(10, 8, 20)))


def draw_tower(c, s, gy, xo, rise=1.0, night=0.0, glint=0.0):
    c.save()
    c.translate(540 + xo, gy)
    c.scale(s, s)
    path = tower_path()
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(-200, -TOWER_H * rise - 1, 200, 5))
    sh = skia.GradientShader.MakeLinear([skia.Point(-80, 0), skia.Point(80, 0)],
                                        [skia.Color(int(lerp(60, 30, night)), int(lerp(80, 44, night)), int(lerp(120, 80, night))),
                                         skia.Color(int(lerp(150, 60, night)), int(lerp(150, 80, night)), int(lerp(170, 120, night))),
                                         skia.Color(int(lerp(255, 90, night)), int(lerp(170, 90, night)), int(lerp(110, 120, night)))],
                                        [0, 0.55, 1])
    c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh))
    # vertical mullion lines + floor bands
    c.clipPath(path, doAntiAlias=True)
    lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(0.4, 1.2 / s),
                    Color=skia.Color(255, 255, 255, 40))
    for x in range(-74, 76, 6):
        c.drawLine(x, 0, x * 0.1, -700, lp)
    lp.setColor(skia.Color(255, 230, 180, int(30 + 90 * night)))
    for y in range(0, 700, 5):
        c.drawLine(-80, -y, 80, -y, lp)
    c.restore()
    # rim light on the sunset side
    rim = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.4 / s,
                     Color=skia.Color(255, 210, 150, int(160 * (1 - night) + 60)))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, -TOWER_H * rise - 1, 200, 5))
    c.drawPath(path, rim)
    c.restore()
    if glint > 0:                                   # sunlight still on the top
        K.glow(c, 0, -TOWER_H * 0.82, 60, (255, 190, 90), 0.8 * glint, 40)
        c.save()
        c.clipPath(path, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-90, -TOWER_H - 2, 90, -DECK_H + 10),
                   skia.Paint(Color=skia.Color(255, 160, 70, int(150 * glint))))
        c.restore()
    c.restore()
    # aircraft warning light on the spire
    if rise >= 1:
        K.glow(c, 540 + xo, gy - TOWER_H * s, 6, (255, 60, 60), 0.9 * night, 6)


def outline(c, path, x, gy, s, color, alpha, fill_a=0.15, dash=False, width=4):
    c.save()
    c.translate(x, gy)
    c.scale(s, s)
    c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.Color(*color, int(255 * fill_a * alpha))))
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width / s,
                   Color=skia.Color(*color, int(255 * alpha)), StrokeJoin=skia.Paint.kRound_Join)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make([14 / s, 10 / s], 0))
    c.drawPath(path, p)
    c.restore()


def side_measure(c, x, y0, y1, label, alpha, grow=1.0, color=GOLD, size=40, left=False):
    if alpha <= 0.01:
        return
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4,
                   Color=skia.Color(*color, int(255 * alpha)), StrokeCap=skia.Paint.kRound_Cap)
    yt = lerp(y0, y1, ease_out(grow))
    c.drawLine(x, y0, x, yt, p)
    for yy in (y0, yt):
        c.drawLine(x - 14, yy, x + 14, yy, p)
    K.draw_text(c, label, x + (-70 if left else 70), (y0 + yt) / 2, size, color, alpha=alpha * clamp(grow * 2 - 1))


# ---------------- hook ----------------
def hook(t):
    f = np.empty((H, W, 4), np.uint8)
    f[..., 3] = 255
    surf = skia.Surface(f)
    c = surf.getCanvas()
    s, gy = (GY - 330) / TOWER_H, GY
    sky(c, 0.15)
    city(c, s, gy, 0, 0.3)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 0, W, gy - 70))
    sun(c, 880, gy - 92, 46)                                   # last sliver above the roofline, seen from the street
    c.restore()
    draw_tower(c, s, gy, 0, 1.0, 0.25, glint=0.9)
    # arrows: one at the ground sun, one at the lit top
    for (ax, ay, bx, by) in [(720, 1440, 840, 1560), (360, gy - TOWER_H * s * 0.72 + 30, 505, gy - TOWER_H * s * 0.72 + 70)]:
        pa = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=8, StrokeCap=skia.Paint.kRound_Cap,
                        Color=skia.Color(*GOLD, 255))
        bob = 6 * math.sin(t * 7)
        c.drawLine(ax, ay + bob, bx, by + bob, pa)
        ang = math.atan2(by - ay, bx - ax)
        for d in (2.5, -2.5):
            c.drawLine(bx, by + bob, bx - 34 * math.cos(ang + d / 6), by + bob - 34 * math.sin(ang + d / 6), pa)
    K.scrim(c, 0.55, 0.3)
    K.draw_text(c, CAPS["k1"], 540, 285, 80, WHITE)
    K.boxed(c, CAPS["k2"], 540, 452, 96, scale=1 + 0.03 * (0.5 + 0.5 * math.sin(t * 7)))
    K.caption(c, t, B(2), TH, CAPS["k3"], 1820, 80, WHITE, out=0.01)
    K.pill(c, CAPS["brand"], 540, 150, 32, alpha=0.9)
    fl = seg(t, TH - 0.12, TH)
    if fl > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=skia.Color(255, 240, 220, int(200 * fl))))
    surf.flushAndSubmit()
    return f


# ---------------- curved-Earth diagram (why the sun sets twice) ----------------
def diagram(c, t, a):
    if a <= 0:
        return
    c.save()
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=skia.Color(6, 8, 24, int(255 * a))))
    R = 1700
    ecx, ecy = 540, 1380 + R
    sh = skia.GradientShader.MakeRadial(skia.Point(ecx, ecy), R,
                                        [skia.Color(20, 70, 140, int(255 * a)), skia.Color(40, 120, 200, int(255 * a))])
    c.drawCircle(ecx, ecy, R, skia.Paint(AntiAlias=True, Shader=sh))
    # tower on top of the curve (exaggerated)
    bx, by = 540, ecy - R
    th = 300
    tp = skia.Paint(AntiAlias=True, Color=skia.Color(200, 210, 230, int(255 * a)))
    path = skia.Path()
    path.moveTo(bx - 22, by)
    path.lineTo(bx - 4, by - th)
    path.lineTo(bx + 4, by - th)
    path.lineTo(bx + 22, by)
    path.close()
    c.drawPath(path, tp)
    # sun far right, low; its last ray grazes the Earth beyond the base and still reaches the top
    sx, sy = 1160, by - th + 10
    sun(c, sx - 40, sy, 40, a)
    k = seg(t, B(50), B(52))
    # grazing ray: tangent to the circle, passing above the base
    tx = bx + 360
    ty = ecy - math.sqrt(max(R * R - (tx - ecx) ** 2, 0))
    rp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap,
                    Color=skia.Color(255, 200, 90, int(255 * a * k)))
    c.drawLine(sx - 40, sy, lerp(sx - 40, bx + 4, k), lerp(sy, by - th + 6, k), rp)
    rp.setColor(skia.Color(255, 140, 80, int(200 * a * k)))
    rp.setPathEffect(skia.DashPathEffect.Make([16, 12], 0))
    c.drawLine(sx - 40, sy + 40, lerp(sx - 40, tx, k), lerp(sy + 40, ty, k), rp)
    # the lit top and the dark base
    K.glow(c, bx, by - th, 26, (255, 200, 90), 0.9 * a * k, 16)
    K.draw_text(c, CAPS["bk"], bx - 170, by - th * 0.55, 44, WHITE, "m", a)
    K.draw_text(c, CAPS["scale"], 540, 1800, 34, (190, 200, 220), "t", 0.9 * a)
    c.restore()


# ---------------- body ----------------
def body(t):
    f = np.empty((H, W, 4), np.uint8)
    f[..., 3] = 255
    surf = skia.Surface(f)
    c = surf.getCanvas()
    s, gy, xo = camera(t)
    dusk = smooth(seg(t, B(42), B(47))) * (1 - 0.0)
    night = max(dusk, smooth(seg(t, B(58), B(61))))
    sky(c, night)
    sun_y = lerp(gy - 300, gy - 160, seg(t, 0, B(42))) + 260 * smooth(seg(t, B(42), B(46.5)))
    city(c, s, gy, xo, night)
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(0, 0, W, gy - 70))
    sun(c, 880 + xo, sun_y, 46)
    c.restore()
    rise = 0.3 + 0.7 * ease_io(seg(t, 0, B(6)))
    draw_tower(c, s, gy, xo, rise, night, glint=smooth(seg(t, B(47), B(48.5))) * (1 - seg(t, B(57), B(58))))

    # comparisons, true scale, standing beside the tower
    ek = [seg(t, B(9 + 2 * i), B(10.5 + 2 * i)) for i in range(3)]
    eo = 1 - seg(t, B(16), B(17))
    for i, k in enumerate(ek):
        if k <= 0 or eo <= 0:
            continue
        hh = EIFFEL_H if i < 2 else EIFFEL_H
        y0 = gy - i * EIFFEL_H * s
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, gy - TOWER_H * s - 4, W, H))
        drop = (1 - ease_out(k)) * 220
        outline(c, eiffel_path(), 540 + 260, y0 - drop, s, GOLD, k * eo, 0.22)
        c.restore()
        K.draw_text(c, CAPS["eif"], 540 + 410, y0 - EIFFEL_H * s * 0.5 - drop * 0.3, 38, GOLD, "m", k * eo)
    pk = [seg(t, B(17 + i), B(17.8 + i)) for i in range(6)]
    po = 1 - seg(t, B(23.5), B(24.5))
    for i, k in enumerate(pk):
        if k <= 0 or po <= 0:
            continue
        drop = (1 - back(k)) * 160
        outline(c, pyramid_path(), 540 - 320, gy - i * PYR_H * s - drop, s, (255, 214, 140), k * po, 0.3)
    if pk[0] > 0 and po > 0:
        K.draw_text(c, CAPS["pyr"], 540 - 320, gy + 44, 34, (255, 214, 140), "m", pk[0] * po)

    # you, at the base (zoomed shot)
    yk = seg(t, B(25.5), B(26.5)) * (1 - seg(t, B(29), B(30)))
    if yk > 0:
        px = 540 + xo + 88 * s
        hp = 1.75 * s
        p = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, int(255 * yk)))
        c.drawCircle(px, gy - hp * 0.92, hp * 0.09, p)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - hp * 0.1, gy - hp * 0.82, hp * 0.2, hp * 0.82),
                                          hp * 0.06, hp * 0.06), p)
        K.ring(c, px, gy - hp / 2, max(hp * 0.9, 34) + 6 * math.sin(t * 8), GOLD, yk, 5)

    # lift to the observatory
    uk = seg(t, B(31), B(36.5))
    uo = 1 - seg(t, B(41), B(42))
    for (ta, tb) in [(B(31), B(36.5)), (B(47.2), B(48.4))]:
        k = seg(t, ta, tb)
        if 0 < k and t < tb + B(4):
            y = gy - DECK_H * s * ease_io(k)
            for j in range(10):
                yy = y + j * 14
                if yy <= gy:
                    K.glow(c, 540 + xo, yy, 10 - j * 0.7, (255, 230, 150), 0.7 * (1 - j / 10), 6)
            c.drawCircle(540 + xo, y, 9, skia.Paint(AntiAlias=True, Color=skia.Color(255, 250, 220)))
    if uk > 0 and uo > 0:
        side_measure(c, 540 + xo - 150, gy, gy - DECK_H * s, CAPS["deck"], uo, uk, left=True)
    hk = seg(t, B(6), B(7)) * (1 - seg(t, B(8.5), B(9)))
    side_measure(c, 540 + xo + 150, gy, gy - TOWER_H * s, CAPS["h"], hk, seg(t, B(5.5), B(7)))

    # the next tallest: ghost outline of the Jeddah Tower
    jk = seg(t, B(60), B(64))
    if jk > 0:
        jx = 540 + xo - 300
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(0, gy - JED_H * s * ease_out(jk) - 2, W, H))
        outline(c, jeddah_path(), jx, gy, s, ICE, 0.95, 0.12, dash=True, width=4)
        c.restore()
        K.draw_text(c, CAPS["jed"], jx, gy + 46, 40, ICE, "m", jk)
        K.draw_text(c, CAPS["bk"], 540 + xo, gy + 46, 40, WHITE, "m", jk)

    # diagram overlay
    da = seg(t, B(49), B(49.6)) * (1 - seg(t, B(57.5), B(58.2)))
    diagram(c, t, da)
    K.scrim(c, 0.55, 0.35)

    C = lambda *a, **kw: K.caption(c, t, *a, **kw)
    C(0.05, B(8.5), CAPS["t1"], 285, 80, WHITE)
    C(B(1.5), B(8.5), CAPS["t2"], 445, 100, GOLD)
    C(B(9), B(16), CAPS["e1"], 285, 80, WHITE)
    C(B(13), B(16.5), CAPS["e2"], 445, 84, GOLD)
    C(B(17.5), B(24), CAPS["p2"], 445, 92, GOLD)
    C(B(25.5), B(29.5), CAPS["y1"], 285, 84, WHITE)
    C(B(26.5), B(29.5), CAPS["y2"], 445, 100, GOLD)
    C(B(31), B(41), CAPS["u1"], 285, 70, WHITE)
    C(B(36.5), B(41), CAPS["u2"], 445, 100, GOLD)
    C(B(44.5), B(46.8), CAPS["s1"], 285, 84, WHITE)
    C(B(46.8), B(48.8), CAPS["s2"], 445, 104, GOLD)
    C(B(49.5), B(57.5), CAPS["s3"], 285, 80, WHITE)
    C(B(51.5), B(57.5), CAPS["s4"], 445, 96, GOLD)
    C(B(53.5), B(57.5), CAPS["s5"], 1620, 52, ICE, "m")
    C(B(55), B(57.5), CAPS["s6"], 1700, 44, WHITE, "m")
    C(B(58.5), B(70), CAPS["j1"], 285, 80, WHITE)
    C(B(62), B(70), CAPS["j2"], 445, 90, GOLD)
    C(B(64), B(70), CAPS["j3"], 1820, 44, ICE, "m")
    C(B(70.5), DUR, CAPS["end1"], 300, 56, WHITE)
    C(B(72.5), DUR, CAPS["end2"], 1600, 52, GOLD)
    K.pill(c, CAPS["brand"], 540, 150, 32, alpha=0.9)
    sa = seg(t, B(1.5), B(2.5)) * (1 - seg(t, B(48.5), B(49)))
    K.draw_text(c, CAPS["src"], 540, 1846, 28, (215, 225, 240), "t", sa * 0.85)
    surf.flushAndSubmit()
    return f


HITS = [0.0, TH, TH + B(1.5), TH + B(13), TH + B(22), TH + B(26.5), TH + B(36.5), TH + B(46.8), TH + B(51.5),
        TH + B(62)]


def frame(t):
    f = hook(t) if t < TH else body(t - TH)
    if t >= TH:
        wk = 1 - seg(t, TH, TH + 0.22)
        if wk > 0:
            f[..., :3] = cv2.blur(f[..., :3], (1, int(60 * wk) | 1))
    for (a, b) in [(TH + B(49), TH + B(49.5)), (TH + B(57.6), TH + B(58.1))]:      # whips in/out of the diagram
        if a <= t < b:
            wk = 1 - abs((t - a) / (b - a) * 2 - 1)
            f[..., :3] = cv2.blur(f[..., :3], (int(80 * wk) | 1, 1))
    if t > 0:
        f = K.finish(f, t, BEAT, HITS, beat0=TH)
    return f


def audio(path):
    m = K.load_audio(MUSIC, MUSIC_START, DUR + TH + 0.5)
    ev = [(0.0, K.sfx_boom(1.0, 0.4)), (0.0, K.sfx_ding(1318.5, 1.4, 0.13)),
          (TH - 0.45, K.sfx_whoosh(0.6, 0.2, up=False, seed=4))]
    for i, h in enumerate(HITS[2:]):
        ev.append((h, K.sfx_ding(880 * 2 ** ((i % 5) * 2 / 12), 0.9, 0.11)))
    ev += [(TH + B(0.5), K.sfx_rise(B(5.5), 120, 520, 0.08)), (TH + B(31), K.sfx_rise(B(5.5), 200, 900, 0.08)),
           (TH + B(36.5), K.sfx_boom(1.0, 0.35)), (TH + B(49) - 0.2, K.sfx_whoosh(0.7, 0.2, seed=6)),
           (TH + B(57.6) - 0.2, K.sfx_whoosh(0.7, 0.2, up=False, seed=7)), (TH + B(62), K.sfx_boom(1.2, 0.4))]
    K.write_wav(path, K.mix(m, ev, DUR + TH, music_gain=0.55))


def all_text():
    return list(CAPS.values())


if __name__ == "__main__":
    K.fs_rules.assert_binding()
    cmd = sys.argv[1]
    if cmd == "frame":
        from PIL import Image
        Image.fromarray(frame(float(sys.argv[2]))[..., :3]).save(sys.argv[3])
    elif cmd == "sheet":
        ts = [TH + B(x) for x in (0, 3, 8, 14, 21, 27.5, 34, 38, 45, 47.8, 53, 56.5, 66, 75)]
        K.sheet(frame, [0.0] + ts, sys.argv[2], cols=5, scale=0.3)
    elif cmd == "render":
        wav = sys.argv[2] + ".wav"
        audio(wav)
        K.render(frame, DUR + TH, sys.argv[2], wav)
        os.remove(wav)
