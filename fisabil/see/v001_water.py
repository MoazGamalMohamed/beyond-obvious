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
import cv2
import skia
import see_kit as K
from see_kit import W, H, seg, smooth, ease_out, ease_io, back, lerp, clamp, WHITE, GOLD, ICE

CODE = "FS-V001"
EARTH_KM = 12742.0
R_ALL, R_FRESH, R_LAKES = 1385 / EARTH_KM, 272.8 / EARTH_KM, 56.2 / EARTH_KM     # radius in globe-radius units
R_MOON = 3474.8 / EARTH_KM                                                           # NASA Moon fact sheet
# Kevin MacLeod tracks, CC BY 4.0. Each entry: file, seconds per beat, start = first detected beat after 8 s.
TRACKS = {"inspired": ("Inspired.mp3", 0.5108, 8.057), "wholesome": ("Wholesome.mp3", 0.4644, 8.266),
          "dreamy": ("Dreamy_Flashback.mp3", 0.5573, 8.243)}
TRACK = os.environ.get("SEE_TRACK", "wholesome")          # moaz picked B (Dec 20)
_tf, BEAT, MUSIC_START = TRACKS[TRACK]
MUSIC = os.path.join(K.HERE, "..", "music", _tf)

B = lambda n: n * BEAT
T_RINGS, T_DRAIN, T_REVEAL, T_FRESH, T_LAKES, T_PAY, T_END, DUR = B(6), B(12), B(24), B(32), B(44), B(56), B(64), B(73)

CAPS = {
    "k1": "الكورة الزرقا دي",
    "k2": "هي كل مياه الأرض!",
    "k3": "مش مصدق؟",
    "hook1": "لو جمعنا كل مياه الأرض",
    "hook2": "في كورة واحدة…",
    "q1": "أكبر من القمر؟",
    "q2": "ولا أصغر؟ خمن قبل ما تشوف",
    "moon": "القمر",
    "d": ["المحيطات", "الجليد", "المياه الجوفية", "السحاب", "وحتى المياه اللي جواك"],
    "r1": "بس كده!",
    "r2": "كورة قطرها ١٣٨٥ كم",
    "r2b": "أصغر من نص القمر",
    "r3": "وأغلبها مالحة… فين العذبة؟",
    "f1": "لو كل مياه الأرض برتقانة…",
    "f2": "العذبة حباية عنب",
    "f3": "مياه جوفية وبحيرات وأنهار",
    "f4": "واللي فوق سطح الأرض منها؟",
    "l1": "وكل بحيرات وأنهار العالم؟",
    "l2": "حباية سمسم!",
    "l3": "٥٦ كم",
    "p1": "اسمه الكوكب الأزرق…",
    "p2": "ومياهه كلها قطرة",
    "e1": "تابع: كل يوم رقم تشوفه بعينك",
    "e2": "بكرة: أطول مبنى في العالم… قد إيه بجد؟",
    "brand": "شوف بعينك",
    "src": "المصدر: هيئة المسح الجيولوجي الأمريكية USGS و NASA",
}

P1, P2, P3 = (-0.03, 0.0), (0.135, -0.035), (0.192, -0.052)       # where the three balls rest (disc units, y up)
CY0, R0 = 1070, 480
_globe = _bg = _moon = None
rng = np.random.default_rng(11)
NP = 1100
p_r, p_a = np.sqrt(rng.random(NP)) * 0.94, rng.random(NP) * 2 * math.pi
p_t0 = T_DRAIN + rng.random(NP) ** 0.85 * (T_REVEAL - T_DRAIN - 1.0)
p_bulge, p_dur = (rng.random(NP) - 0.5) * 0.9, 0.7 + rng.random(NP) * 0.4


def camera(t):
    """Zoom Z and focus point (disc units) that sits at the screen anchor (540, CY0)."""
    keys = [(0, 1.0, 0, 0), (T_REVEAL + B(3), 1.0, 0, 0), (T_REVEAL + B(5.5), 1.9, P1[0], P1[1]),
            (T_FRESH, 1.9, P1[0], P1[1]), (T_FRESH + B(3), 3.0, 0.085, -0.02), (T_LAKES, 3.0, 0.085, -0.02),
            (T_LAKES + B(3), 3.4, 0.15, -0.045), (T_PAY, 3.4, 0.15, -0.045), (T_PAY + B(4), 1.0, 0, 0),
            (DUR, 1.0, 0, 0)]
    for (ta, za, xa, ya), (tb, zb, xb, yb) in zip(keys, keys[1:]):
        if t <= tb:
            k = ease_io(seg(t, ta, tb))
            return math.exp(lerp(math.log(za), math.log(zb), k)), lerp(xa, xb, k), lerp(ya, yb, k)
    return 1.0, 0.0, 0.0


def body(t):
    _load()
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
    # --- the Moon at true scale: arrives with the question, then waits beside the spot where the water gathers ---
    mk_in = seg(t, T_RINGS - 0.1, T_RINGS + B(2))
    mk_out = seg(t, T_REVEAL + B(3), T_REVEAL + B(4))
    if mk_in > 0 and mk_out < 1:
        start, wait = (1.55, -0.62), (P1[0] + R_ALL + R_MOON + 0.06, P1[1] + 0.02)
        e = ease_out(mk_in)
        mp = (lerp(start[0], wait[0], e), lerp(start[1], wait[1], e))
        if t < T_DRAIN:                                        # gentle float while the viewer guesses
            mp = (mp[0], mp[1] + 0.012 * math.sin(t * 2.2))
        mx, my = S(mp)
        _moon.draw(f, mx, my, R_MOON * R, 20 + 8 * t, 0, light=(-0.5, 0.52, 0.69), air=0.0,
                   alpha=1 - mk_out, gain=1.15)
    surf, c = K.canvas_on(f)
    K.scrim(c)
    if mk_in > 0 and mk_out < 1:
        K.draw_text(c, CAPS["moon"], mx, my + R_MOON * R + 46, 50, (225, 230, 240), "m",
                    clamp(mk_in * 2) * (1 - mk_out))

    # --- water leaving the globe ---
    x1, y1 = S(P1)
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

    # --- measuring lines: each ball's diameter, written where the eye already is ---
    if r1 > 0:
        mk = seg(t, T_REVEAL + B(1), T_REVEAL + B(2)) * (1 - seg(t, T_FRESH + B(9), T_FRESH + B(9.5)))
        K.measure(c, x1, y1, r1, "١٣٨٥ كم", mk, seg(t, T_REVEAL + B(1), T_REVEAL + B(2)), size=50)
    k2 = seg(t, T_FRESH + B(2), T_FRESH + B(3)) * (1 - seg(t, T_FRESH + B(9), T_FRESH + B(9.5)))
    if k2 > 0:
        x2, y2 = S(P2)
        K.measure(c, x2, y2, R_FRESH * R, "٢٧٣ كم", k2, seg(t, T_FRESH + B(2), T_FRESH + B(3)), size=40)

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
        K.draw_text(c, CAPS["l3"], Lx, Ly + Lr + 46, 44, GOLD, alpha=lk)

    # --- captions ---
    C = lambda *a, **kw: K.caption(c, t, *a, **kw)
    if t < T_RINGS + 0.3:
        hold = t < 0.05                                             # frame 0 already shows the full hook
        K.draw_text(c, CAPS["hook1"], 540, 300, 78, WHITE, alpha=1 - seg(t, T_RINGS, T_RINGS + .22),
                    scale=1 if hold else 0.96 + 0.04 * back(seg(t, 0, .3)))
        K.boxed(c, CAPS["hook2"], 540, 456, 92, alpha=1 - seg(t, T_RINGS, T_RINGS + .22),
                scale=1 if hold else 0.9 + 0.1 * back(seg(t, 0.05, .45)), wipe=seg(t, 0, 0.2))
    C(T_RINGS + 0.2, T_DRAIN - 0.1, CAPS["q1"], 310, 108, GOLD)
    C(T_RINGS + B(1), T_DRAIN - 0.1, CAPS["q2"], 470, 60, WHITE, font="m")
    nd = len(CAPS["d"])
    step = (T_REVEAL - T_DRAIN - 0.2) / nd
    for i, wd in enumerate(CAPS["d"]):
        C(T_DRAIN + i * step, T_DRAIN + (i + 1) * step - 0.2, wd, 380, 96 if len(wd) < 12 else 76,
          ICE if i < nd - 1 else GOLD, out=0.15)
    C(T_REVEAL + 0.05, T_REVEAL + B(5), CAPS["r1"], 318, 124, GOLD)
    C(T_REVEAL + B(1), T_REVEAL + B(5), CAPS["r2"], 468, 68, WHITE)
    C(T_REVEAL + B(1.5), T_REVEAL + B(3.5), CAPS["r2b"], 1572, 64, ICE)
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
    K.pill(c, CAPS["brand"], 540, 150, 32, alpha=0.9)
    sa = seg(t, T_REVEAL + B(1), T_REVEAL + B(2)) * (1 - seg(t, T_END + B(2.5), T_END + B(3)))
    K.draw_text(c, CAPS["src"], 540, 1668, 30, (215, 225, 240), "t", sa * 0.9)
    surf.flushAndSubmit()
    return f


TH = B(4)                     # cold open: the payoff picture first, then rewind to the full blue Earth


def _load():
    global _globe, _bg, _moon
    if _globe is None:
        _globe = K.Globe(os.path.join(K.A, "earth_bluemarble_2048.jpg"))
        _moon = K.Globe(os.path.join(K.A, "moon_lroc_1k.jpg"), tw=2048, water=False)
        _bg = K.backdrop()


def hook(t):
    """Frame 0 is already the full hook: dry Earth, one small blue ball, an arrow, the claim."""
    _load()
    f = np.empty((H, W, 4), np.uint8)
    f[..., :3] = _bg
    f[..., 3] = 255
    Z = 1.9 + 0.15 * ease_io(seg(t, 0, TH))                   # slow push-in
    R = R0 * Z
    cx, cy = 540 - R * P1[0], CY0 + 40 + R * P1[1]
    _globe.draw(f, cx, cy, R, -38 - 1.5 * t, 14, p=1.0)
    surf, c = K.canvas_on(f)
    K.scrim(c)
    x1, y1 = cx + R * P1[0], cy - R * P1[1]
    r1 = R_ALL * R
    pulse = 0.5 + 0.5 * math.sin(t * 7)
    K.ring(c, x1, y1, r1 + 18 + 8 * pulse, GOLD, 0.85, 5)
    K.water_ball(c, x1, y1, r1)
    # drawn arrow from the claim down to the ball
    ax, ay0, ay1 = x1, 600, y1 - r1 - 44
    bob = 10 * math.sin(t * 6)
    pa = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9, StrokeCap=skia.Paint.kRound_Cap,
                    StrokeJoin=skia.Paint.kRound_Join, Color=skia.Color(*GOLD, 255))
    c.drawLine(ax, ay0 + bob, ax, ay1 + bob, pa)
    path = skia.Path()
    path.moveTo(ax - 30, ay1 - 34 + bob)
    path.lineTo(ax, ay1 + bob)
    path.lineTo(ax + 30, ay1 - 34 + bob)
    c.drawPath(path, pa)
    K.draw_text(c, CAPS["k1"], 540, 285, 80, WHITE)
    K.boxed(c, CAPS["k2"], 540, 452, 100, scale=1 + 0.03 * pulse)
    K.caption(c, t, B(2), TH, CAPS["k3"], 1560, 84, WHITE, out=0.01)
    K.pill(c, CAPS["brand"], 540, 150, 32, alpha=0.9)
    # quick white flash into the rewind
    fl = seg(t, TH - 0.12, TH)
    if fl > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=skia.Color(235, 248, 255, int(200 * fl))))
    surf.flushAndSubmit()
    return f


HITS = [0.0, TH, TH + T_REVEAL, TH + T_FRESH + B(1), TH + T_LAKES + B(1), TH + T_LAKES + B(3), TH + T_PAY + B(4)]


def frame(t):
    f = hook(t) if t < TH else body(t - TH)
    if t >= TH:                                   # whip into the rewind: smeared, then sharp
        wk = 1 - seg(t, TH, TH + 0.22)
        if wk > 0:
            n = int(60 * wk) | 1
            f[..., :3] = cv2.blur(f[..., :3], (1, n))
    if t > 0:
        f = K.finish(f, t, BEAT, HITS, beat0=TH)
    return f


def audio(path):
    m = K.load_audio(MUSIC, MUSIC_START, DUR + TH + 0.5)
    ev = [(T_RINGS + B(2), K.sfx_ding(784, 0.9, 0.10))]
    ev += [(T_DRAIN - 0.35, K.sfx_whoosh(1.1, 0.2)), (T_DRAIN + 0.4, K.sfx_rise(T_REVEAL - T_DRAIN - 0.45)),
           (T_REVEAL, K.sfx_boom()), (T_REVEAL, K.sfx_ding(1318.5, 1.6, 0.16)),
           (T_FRESH + B(1), K.sfx_ding(987.8, 1.0, 0.14)), (T_LAKES + B(1), K.sfx_ding(1174.7, 1.0, 0.14)),
           (T_LAKES + B(3), K.sfx_ding(1568, 0.8, 0.10)), (T_PAY - 0.3, K.sfx_whoosh(1.3, 0.18, up=False, seed=2)),
           (T_PAY + B(4), K.sfx_boom(1.2, 0.45)), (T_PAY + B(4), K.sfx_ding(1318.5, 1.6, 0.14))]
    ev = [(t0 + TH, s) for t0, s in ev] + [(0.0, K.sfx_boom(1.0, 0.4)), (0.0, K.sfx_ding(1318.5, 1.4, 0.13)),
                                           (TH - 0.45, K.sfx_whoosh(0.6, 0.2, up=False, seed=4))]
    # duck the music a little under the drain build-up and drop it back in on the reveal
    n = len(m)
    tt = np.arange(n) / K.SR
    g = 1 - 0.45 * K.seg_arr(tt, TH + T_DRAIN + B(6), TH + T_REVEAL - 0.05) * (tt < TH + T_REVEAL)
    K.write_wav(path, K.mix(m * g[:, None], ev, DUR + TH, music_gain=0.55))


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
        K.render(frame, DUR + TH, sys.argv[2], wav)
        os.remove(wav)
