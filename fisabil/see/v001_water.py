# -*- coding: utf-8 -*-
"""FS-V001 «كل مياه الأرض في كورة واحدة» — pilot of the silent line «شوف بعينك».

Facts (USGS Water Science School, "All Earth's water in a bubble", public domain figures):
  all water on, in and above the Earth  -> sphere 1,385 km across (1,386,000,000 km3)
  liquid fresh water (groundwater, lakes, swamps, rivers) -> 272.8 km (10,633,450 km3)
  lakes and rivers -> 56.2 km (93,113 km3).  Earth mean diameter 12,742 km.  Oceans = about 96.5 % of all water.
Every ball is drawn to true scale against the globe.

  python v001_water.py sheet OUT.jpg | frame T OUT.png | render OUT.mp4
"""
import os, sys, math
import numpy as np
import skia
import see_kit as K
from see_kit import W, H, seg, smooth, ease_out, ease_io, back, lerp, clamp, WHITE, GOLD, ICE

CODE = "FS-V001"
EARTH_KM = 12742.0
R_ALL, R_FRESH, R_LAKES = 1385 / EARTH_KM, 272.8 / EARTH_KM, 56.2 / EARTH_KM     # radius in globe-radius units
BEAT = 60 / 122.5
MUSIC = os.path.join(K.HERE, "..", "music", "Voxel_Revolution.mp3")              # Kevin MacLeod, CC BY 4.0
MUSIC_START = 15.74
B = lambda n: n * BEAT
T_RINGS, T_DRAIN, T_REVEAL, T_FRESH, T_LAKES, T_PAY, T_END, DUR = B(6), B(12), B(24), B(32), B(44), B(56), B(64), B(73)

CAPS = {
    "hook1": "لو جمعنا كل مياه الأرض",
    "hook2": "في كورة واحدة…",
    "q1": "هتبقى قد إيه؟",
    "q2": "خمن: أ ولا ب ولا ج؟",
    "d": ["المحيطات", "الجليد", "المياه الجوفية", "السحاب", "وحتى المياه اللي جواك"],
    "r1": "بس كده!",
    "r2": "كورة قطرها ١٣٨٥ كم",
    "r3": "وأغلبها مالحة… فين العذبة؟",
    "f1": "كل المياه العذبة السائلة",
    "f2": "٢٧٣ كم بس",
    "f3": "مياه جوفية وبحيرات وأنهار",
    "f4": "واللي فوق سطح الأرض منها؟",
    "l1": "كل بحيرات وأنهار العالم",
    "l2": "النقطة دي: ٥٦ كم",
    "p1": "اسمه الكوكب الأزرق…",
    "p2": "ومياهه كلها قطرة",
    "e1": "تابع: كل يوم رقم تشوفه بعينك",
    "e2": "بكرة: كل دهب العالم في مكعب واحد؟",
    "brand": "شوف بعينك",
    "src": "المصدر: هيئة المسح الجيولوجي الأمريكية USGS",
    "A": "أ", "Bq": "ب", "C": "ج",
}

P1, P2, P3 = (-0.03, 0.0), (0.135, -0.035), (0.192, -0.052)       # where the three balls rest (disc units, y up)
CY0, R0 = 1070, 480
_globe = _bg = None
rng = np.random.default_rng(11)
NP = 1100
p_r, p_a = np.sqrt(rng.random(NP)) * 0.94, rng.random(NP) * 2 * math.pi
p_t0 = T_DRAIN + rng.random(NP) ** 0.85 * (T_REVEAL - T_DRAIN - 1.0)
p_bulge, p_dur = (rng.random(NP) - 0.5) * 0.9, 0.7 + rng.random(NP) * 0.4


def camera(t):
    """Zoom Z and focus point (disc units) that sits at the screen anchor (540, CY0)."""
    keys = [(0, 1.0, 0, 0), (T_REVEAL, 1.0, 0, 0), (T_REVEAL + B(3), 1.9, P1[0], P1[1]),
            (T_FRESH, 1.9, P1[0], P1[1]), (T_FRESH + B(3), 3.0, 0.085, -0.02), (T_LAKES, 3.0, 0.085, -0.02),
            (T_LAKES + B(3), 3.4, 0.15, -0.045), (T_PAY, 3.4, 0.15, -0.045), (T_PAY + B(4), 1.0, 0, 0),
            (DUR, 1.0, 0, 0)]
    for (ta, za, xa, ya), (tb, zb, xb, yb) in zip(keys, keys[1:]):
        if t <= tb:
            k = ease_io(seg(t, ta, tb))
            return math.exp(lerp(math.log(za), math.log(zb), k)), lerp(xa, xb, k), lerp(ya, yb, k)
    return 1.0, 0.0, 0.0


def frame(t):
    global _globe, _bg
    if _globe is None:
        _globe = K.Globe(os.path.join(K.A, "earth_bluemarble_2048.jpg"))
        _bg = K.backdrop()
    f = np.empty((H, W, 4), np.uint8)
    f[..., :3] = _bg
    f[..., 3] = 255
    Z, fx, fy = camera(t)
    R = R0 * Z * (1 + 0.012 * math.sin(t * 0.9))
    cx, cy = 540 - R * fx, CY0 + R * fy
    S = lambda p: (cx + R * p[0], cy - R * p[1])
    # the globe turns half way round while it drains, then rests on the Atlantic
    spin = ease_out(seg(t, 0, T_REVEAL))
    lon0 = lerp(150, -38, spin) - 2.0 * seg(t, T_REVEAL, DUR)
    drain = smooth(seg(t, T_DRAIN, T_REVEAL - B(1)))
    _globe.draw(f, cx, cy, R, lon0, 14, p=drain)
    surf, c = K.canvas_on(f)
    K.scrim(c)

    # --- guess rings (ج is the true size) ---
    x1, y1 = S(P1)
    for i, (rr, lab) in enumerate([(0.5, "A"), (0.25, "Bq"), (R_ALL, "C")]):
        k = seg(t, T_RINGS + B(1 + i * 1.5), T_RINGS + B(2 + i * 1.5))
        if k <= 0:
            continue
        win = seg(t, T_REVEAL, T_REVEAL + 0.25) if lab == "C" else 0
        gone = seg(t, T_REVEAL + (B(4) if lab == "C" else 0.1), T_REVEAL + (B(5) if lab == "C" else 0.6))
        a = (0.85 if not win else 1.0) * (1 - gone)
        col = GOLD if win else WHITE
        K.ring(c, x1, y1, rr * R, col, a, 5 if not win else 7, dash=None if win else (16, 14), sweep=ease_out(k))
        ang = math.radians({"A": -52, "Bq": -28, "C": 24}[lab])
        lx, ly = x1 + math.cos(ang) * (rr * R + 44), y1 + math.sin(ang) * (rr * R + 44)
        K.draw_text(c, CAPS[lab], lx, ly, 62, col, alpha=a * clamp(k * 2), scale=0.7 + 0.3 * back(k))

    # --- water leaving the globe ---
    gather = smooth(seg(t, T_DRAIN + 0.3, T_REVEAL - 0.15))
    if T_DRAIN < t < T_REVEAL + 0.3:
        pp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap,
                        BlendMode=skia.BlendMode.kPlus)
        k = (t - p_t0) / p_dur
        for i in np.nonzero((k > 0) & (k < 1))[0]:
            sx, sy = cx + R * p_r[i] * math.cos(p_a[i]), cy - R * p_r[i] * math.sin(p_a[i])
            mx, my = (sx + x1) / 2 - (y1 - sy) * p_bulge[i], (sy + y1) / 2 + (x1 - sx) * p_bulge[i]

            def pos(q):
                q = q * q
                return ((1 - q) ** 2 * sx + 2 * q * (1 - q) * mx + q * q * x1,
                        (1 - q) ** 2 * sy + 2 * q * (1 - q) * my + q * q * y1)
            a, b = pos(max(0, k[i] - 0.16)), pos(k[i])
            al = math.sin(math.pi * k[i]) ** 0.6
            pp.setStrokeWidth(3.2)
            pp.setColor(skia.Color(70, 170, 255, int(150 * al)))
            c.drawLine(a[0], a[1], b[0], b[1], pp)
            pp.setStrokeWidth(1.4)
            pp.setColor(skia.Color(210, 245, 255, int(230 * al)))
            c.drawLine(lerp(a[0], b[0], .5), lerp(a[1], b[1], .5), b[0], b[1], pp)

    # --- the three balls, true scale ---
    r1 = R_ALL * R * gather ** (1 / 3) if gather > 0 else 0
    if r1 > 0:
        bob = (1 - seg(t, T_REVEAL - 0.4, T_REVEAL)) * math.sin(t * 5) * 5
        flash = seg(t, T_REVEAL, T_REVEAL + 0.12) * (1 - seg(t, T_REVEAL + 0.12, T_REVEAL + 0.9))
        if flash > 0:
            K.glow(c, x1, y1, r1 * (1.6 + 1.6 * flash), (150, 225, 255), 0.75 * flash, r1 * 0.7)
            K.ring(c, x1, y1, r1 * (1 + 3.2 * seg(t, T_REVEAL, T_REVEAL + 0.9)), ICE, 0.8 * flash, 5)
        K.water_ball(c, x1, y1 + bob, r1, shadow=seg(t, T_REVEAL - 0.4, T_REVEAL))
    for (P, Rk, tk, src) in [(P2, R_FRESH, T_FRESH + B(1), P1), (P3, R_LAKES, T_LAKES + B(1), P2)]:
        k = seg(t, tk, tk + 0.7)
        if k > 0:
            e = ease_out(k)
            px, py = S((lerp(src[0], P[0], e), lerp(src[1], P[1], e)))
            px, py = px, py - math.sin(math.pi * k) * 0.03 * R
            rr = Rk * R
            pulse = 0.5 + 0.5 * math.sin((t - tk) * 6)
            hl = (1 - seg(t, tk + B(9), tk + B(10))) if P is P2 else 1.0
            K.ring(c, px, py, rr + 12 + 6 * pulse, GOLD, 0.75 * k * hl * (0.6 + 0.4 * pulse), 3)
            K.water_ball(c, px, py, rr, shadow=k)

    # --- loupe on the lakes-and-rivers dot ---
    lk = seg(t, T_LAKES + B(3), T_LAKES + B(4.2)) * (1 - seg(t, T_PAY - 0.1, T_PAY + 0.35))
    if lk > 0:
        dx, dy = S(P3)
        Lx, Ly, Lr = 745, 1385, 175 * (0.6 + 0.4 * back(lk))
        ang = math.atan2(Ly - dy, Lx - dx)
        pl = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3,
                        Color=skia.Color(255, 255, 255, int(200 * lk)))
        c.drawLine(dx + math.cos(ang) * 16, dy + math.sin(ang) * 16, Lx - math.cos(ang) * Lr, Ly - math.sin(ang) * Lr, pl)
        c.save()
        path = skia.Path()
        path.addCircle(Lx, Ly, Lr)
        c.clipPath(path, doAntiAlias=True)
        sh = skia.GradientShader.MakeRadial(skia.Point(Lx - 50, Ly - 60), Lr * 1.5,
                                            [skia.Color(176, 142, 104, int(255 * lk)), skia.Color(92, 68, 50, int(255 * lk))])
        c.drawCircle(Lx, Ly, Lr, skia.Paint(AntiAlias=True, Shader=sh))
        K.water_ball(c, Lx - 8, Ly - 6, R_LAKES * R * 14, alpha=lk)
        c.restore()
        K.ring(c, Lx, Ly, Lr, WHITE, lk, 8)
        K.ring(c, Lx, Ly, Lr - 7, ICE, 0.5 * lk, 2)

    # --- captions ---
    C = lambda *a, **kw: K.caption(c, t, *a, **kw)
    if t < T_RINGS + 0.3:
        hold = t < 0.05                                             # frame 0 already shows the full hook
        K.draw_text(c, CAPS["hook1"], 540, 300, 78, WHITE, alpha=1 - seg(t, T_RINGS, T_RINGS + .22),
                    scale=1 if hold else 0.96 + 0.04 * back(seg(t, 0, .3)))
        K.draw_text(c, CAPS["hook2"], 540, 452, 104, GOLD, alpha=1 - seg(t, T_RINGS, T_RINGS + .22),
                    scale=1 if hold else 0.9 + 0.1 * back(seg(t, 0.05, .45)))
    C(T_RINGS + 0.2, T_DRAIN - 0.1, CAPS["q1"], 310, 108, GOLD)
    C(T_RINGS + B(1), T_DRAIN - 0.1, CAPS["q2"], 470, 60, WHITE, font="m")
    nd = len(CAPS["d"])
    step = (T_REVEAL - T_DRAIN - 0.2) / nd
    for i, wd in enumerate(CAPS["d"]):
        C(T_DRAIN + i * step, T_DRAIN + (i + 1) * step - 0.2, wd, 380, 96 if len(wd) < 12 else 76,
          ICE if i < nd - 1 else GOLD, out=0.15)
    C(T_REVEAL + 0.05, T_REVEAL + B(5), CAPS["r1"], 300, 124, GOLD)
    C(T_REVEAL + B(1), T_REVEAL + B(5), CAPS["r2"], 468, 68, WHITE)
    C(T_REVEAL + B(5.5), T_FRESH - 0.1, CAPS["r3"], 380, 72, WHITE)
    C(T_FRESH + B(1), T_FRESH + B(9), CAPS["f1"], 300, 76, WHITE)
    C(T_FRESH + B(2), T_FRESH + B(9), CAPS["f2"], 452, 112, GOLD)
    C(T_FRESH + B(4), T_FRESH + B(9), CAPS["f3"], 1590, 52, ICE, font="m")
    C(T_FRESH + B(9.5), T_LAKES - 0.1, CAPS["f4"], 380, 72, WHITE)
    C(T_LAKES + B(1), T_PAY - 0.2, CAPS["l1"], 300, 76, WHITE)
    C(T_LAKES + B(3), T_PAY - 0.2, CAPS["l2"], 452, 100, GOLD)
    C(T_PAY + B(1), T_END, CAPS["p1"], 300, 80, WHITE)
    C(T_PAY + B(4), T_END, CAPS["p2"], 456, 108, GOLD)
    C(T_END + B(1), DUR, CAPS["e1"], 330, 58, WHITE)
    C(T_END + B(3), DUR, CAPS["e2"], 1600, 54, GOLD)
    # brand pill + source
    K.pill(c, CAPS["brand"], 540, 196, 34, alpha=0.9)
    sa = seg(t, T_REVEAL + B(1), T_REVEAL + B(2)) * (1 - seg(t, T_END + B(2.5), T_END + B(3)))
    K.draw_text(c, CAPS["src"], 540, 1668, 30, (215, 225, 240), "t", sa * 0.9)
    surf.flushAndSubmit()
    return f


def audio(path):
    m = K.load_audio(MUSIC, MUSIC_START, DUR + 0.5)
    ev = [(T_RINGS + B(1 + i * 1.5), K.sfx_ding(660 * 2 ** (i * 3 / 12), 0.6, 0.10)) for i in range(3)]
    ev += [(T_DRAIN - 0.35, K.sfx_whoosh(1.1, 0.2)), (T_DRAIN + 0.4, K.sfx_rise(T_REVEAL - T_DRAIN - 0.45)),
           (T_REVEAL, K.sfx_boom()), (T_REVEAL, K.sfx_ding(1318.5, 1.6, 0.16)),
           (T_FRESH + B(1), K.sfx_ding(987.8, 1.0, 0.14)), (T_LAKES + B(1), K.sfx_ding(1174.7, 1.0, 0.14)),
           (T_LAKES + B(3), K.sfx_ding(1568, 0.8, 0.10)), (T_PAY - 0.3, K.sfx_whoosh(1.3, 0.18, up=False, seed=2)),
           (T_PAY + B(4), K.sfx_boom(1.2, 0.45)), (T_PAY + B(4), K.sfx_ding(1318.5, 1.6, 0.14))]
    # duck the music a little under the drain build-up and drop it back in on the reveal
    n = len(m)
    tt = np.arange(n) / K.SR
    g = 1 - 0.45 * K.seg_arr(tt, T_DRAIN + B(6), T_REVEAL - 0.05) * (tt < T_REVEAL)
    K.write_wav(path, K.mix(m * g[:, None], ev, DUR, music_gain=0.55))


def all_text():
    out = []
    for v in CAPS.values():
        out += v if isinstance(v, list) else [v]
    return out


if __name__ == "__main__":
    K.fs_rules.assert_binding()
    cmd = sys.argv[1]
    if cmd == "frame":
        from PIL import Image
        Image.fromarray(frame(float(sys.argv[2]))[..., :3]).save(sys.argv[3])
    elif cmd == "sheet":
        ts = [0, 1.5, 4.2, 5.6, 7.5, 9.5, 11.4, 11.9, 13.2, 15.0, 17.3, 19.5, 21.0, 23.6, 25.5, 27.2, 28.6, 30.5,
              31.2, 33.0, 34.4, 35.5][:int(sys.argv[3]) if len(sys.argv) > 3 else None]
        K.sheet(frame, ts, sys.argv[2], cols=6, scale=0.3)
    elif cmd == "render":
        wav = sys.argv[2] + ".wav"
        audio(wav)
        K.render(frame, DUR, sys.argv[2], wav)
        os.remove(wav)
