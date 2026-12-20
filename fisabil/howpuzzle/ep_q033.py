"""FS-Q033 «لغز الرقم تسعة» — how many times do you write the digit 9 from 1 to 100?

Units place: 9, 19, ..., 99 -> 10 times. Tens place: 90, 91, ..., 99 -> 10 more times. 99 holds two nines and is
counted twice. Total 20 (the usual answer is 10, or 19 if 99 is counted once).

Hundred chart in the x-z plane facing -y: row 0 (1..10) at the top, each number made of separate digit objects
so every 9 can be lit on its own.
"""
import math

try:
    import kit3d as K
    import fbk as F
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["تسعه", "عشر", "الآحاد", "العشرات", "التسعين", "تسعتان", "مرتين", "عشرين", "تفحص", "الحاويات"]

WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SEA = {"bg": "grad:66c6ff:e8f8ff", "clouds": True, "sun": (0.4, -0.7, 0.6), "vignette": 0.15}

STEP = 1.05


def cell(n):
    """centre (x, z) of number n (1..100)."""
    ix, iy = (n - 1) % 10, (n - 1) // 10
    return ((ix - 4.5) * STEP, (4.5 - iy) * STEP)


def setm(o, m):
    o.data.materials[0] = K.mat(m)


UNITS = [n for n in range(9, 100, 10)]          # nine in the units place
TENS = list(range(90, 100))                     # nine in the tens place


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def scene(S):
        K.box("board", (0, 0.2, 0), (10 * STEP + 0.5, 0.2, 10 * STEP + 0.5), "navy", bevel=0.08)
        S.tile, S.dig = {}, {}
        for n in range(1, 101):
            x, z = cell(n)
            S.tile[n] = K.box("tile%d" % n, (x, 0, z), (0.94, 0.14, 0.94), "cream", bevel=0.05)
            txt = str(n)
            w = 0.27
            for k, ch in enumerate(txt):
                dx = (k - (len(txt) - 1) / 2) * w
                S.dig[(n, k)] = F.text3d("d%d_%d" % (n, k), ch, (x + dx, -0.09, z - 0.17), 0.5, "ink")
        S.anchors.update(board=(0, 0, 5.9), n99=(cell(99)[0], 0, cell(99)[1] + 0.6), units=(cell(9)[0], 0, 5.9),
                         tens=(0, 0, cell(95)[1] - 0.8))

    def paint(S, t, units=0, tens=0, big99=0.0, col_units=False, row_tens=False, tile_mode=None):
        """units/tens: how many nines are lit (red digit + yellow tile)."""
        lit_u = set(UNITS[:units])
        lit_t = set(TENS[:tens])
        for n in range(1, 101):
            tm = "cream"
            iu = (col_units and n % 10 == 9) or n in lit_u
            it = (row_tens and 90 <= n <= 99) or n in lit_t
            if iu and it:
                tm = "pink"
            elif iu:
                tm = "yellow"
            elif it:
                tm = "lime"
            setm(S.tile[n], tm)
            s = str(n)
            for k in range(len(s)):
                red = (k == len(s) - 1 and n in lit_u) or (k == 0 and len(s) == 2 and n in lit_t)
                setm(S.dig[(n, k)], "red" if red else "ink")
        s = 1.0 + 0.45 * big99 * (0.85 + 0.15 * math.sin(10 * t))
        S.tile[99].scale = (s, 1, s)
        S.tile[99].location.y = -0.3 * big99
        for k in range(2):
            d = S.dig[(99, k)]
            x, z = cell(99)
            d.location = (x + (k - 0.5) * 0.27 * s, -0.09 - 0.35 * big99, z - 0.17 * s)
            d.scale = (s, s, s)

    def count(t, t0, t1, n):
        return 0 if t < t0 else min(n, int((t - t0) / max((t1 - t0) / n, 1e-3)) + 1)

    def a0(S, u, lt, t):
        paint(S, t)
        K.cam_orbit((0, 0, -0.4), 27.5 - 1.5 * u, -12 + 10 * u, 6, 28)
    add(0.0, scene, a0, "chart", WARM)

    def ap(S, u, lt, t):
        paint(S, t)
        K.cam_orbit((0, 0, -0.4), 27.5, -28 + 56 * u, 12, 28)
    add(T.l0(2), scene, ap, "pause", DARK)

    def a1(S, u, lt, t):
        units = count(t, T.w(4, 3), T.we(4, -1), 10)
        paint(S, t, units=units, col_units=t >= T.w(4, 1))
        K.cam_orbit((0, 0, -0.4), 26.5, -6 + 6 * u, 4, 28)
    add(T.l0(3), scene, a1, "units", WARM)

    def a2(S, u, lt, t):
        tens = count(t, T.w(6, 3), T.we(7, -1), 10)
        paint(S, t, units=10, tens=tens, col_units=True, row_tens=t >= T.w(5, 2))
        if t < T.l0(6):
            K.cam_orbit((0, 0, -0.4), 26.5, 0, 4, 28)
        else:
            f = K.ease(K.seg(t, T.l0(6), T.l0(6) + 1.0))
            K.cam_path(f, dict(target=(0, 0, -0.4), dist=26.5, yaw=0, pitch=4, lens=28),
                       dict(target=(0, 0, -2.0), dist=24.5, yaw=0, pitch=8, lens=28))
    add(T.l0(5), scene, a2, "tens", SOFT)

    def a3(S, u, lt, t):
        b = K.ease(K.seg(t, T.w(8, 3), T.w(8, 5) + 0.3))
        paint(S, t, units=10, tens=10, col_units=True, row_tens=True, big99=b)
        f = K.ease(K.seg(t, T.l0(8), T.l0(8) + 1.0))
        x, z = cell(99)
        K.cam_path(f, dict(target=(0, 0, -2.0), dist=24.5, yaw=0, pitch=8, lens=28),
                   dict(target=(x - 0.8, 0, z + 0.4), dist=10.0, yaw=-14, pitch=6, lens=28))
    add(T.l0(8), scene, a3, "n99", WARM)

    def a4(S, u, lt, t):
        paint(S, t, units=10, tens=10, col_units=t < T.l0(11) or t >= T.w(11, 3),
              row_tens=t < T.l0(11) or t >= T.w(11, 5))
        if t < T.l0(11):
            K.cam_orbit((0, 0, -0.4), 27.5 - 1.0 * u, -10 + 10 * u, 6, 28)
        else:
            K.cam_orbit((0, 0, -0.4), 26.5, 4 - 8 * K.seg(t, T.l0(11), T.l1(11)), 6, 28)
    add(T.l0(10), scene, a4, "total", WARM)

    # ---------------- teaser: the container ship ----------------
    def bt(S):
        K.box("sea", (0, 0, -0.6), (400, 400, 0.1), "water")
        S.ship, _ = F.container_ship("ship", (0, 0, 0), s=1.0)
        S.anchors.update(ship=(0, 0, 4.0))

    def at(S, u, lt, t):
        S.ship.location = (2.0 * u, 0, 0.05 * math.sin(1.3 * t))
        K.cam_orbit((0, 0, 1.0), 44.0, -34 + 8 * u, 16, 28)
    add(T.w(12, 4), bt, at, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="من 1 إلى 100", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="كم مرة؟ 9", x=0.5, y=0.13, size=115, bg=W_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.w(4, 1), text="عشر مرات", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(5), t1=T.w(5, 2), text="عشر مرات", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="الخانة الأخيرة", anchor="units", dy=-70, size=90, bg=G_)
    add(type="emoji", t0=T.l0(5), t1=T.w(5, 2), code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="خانة العشرات", x=0.5, y=0.13, size=100, bg=(255, 170, 80))
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="فوق العشر الأولى", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(9) + 0.1, text="تسعتان", anchor="n99", dy=-110, size=105, bg=R)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="عشرين مرة", x=0.5, y=0.13, size=120, bg=G_)
    add(type="emoji", t0=T.w(10, 3), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="الخانتين بالترتيب", x=0.5, y=0.13, size=92, bg=W_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: الحاويات في الميناء", x=0.5, y=0.14, size=88,
        bg=W_)
    return O


def sfx(T):
    out = [("pop", 0.1), ("pop", T.w(1, 2)), ("sting", T.l0(2)), ("stamp", T.l0(3)), ("pop", T.w(4, 1))]
    out += [("tick", T.w(4, 3) + k * (T.we(4, -1) - T.w(4, 3)) / 10, -10) for k in range(10)]
    out += [("groan", T.l0(5), -10), ("pop", T.w(5, 2))]
    out += [("tick", T.w(6, 3) + k * (T.we(7, -1) - T.w(6, 3)) / 10, -10) for k in range(10)]
    out += [("pop", T.w(8, 5)), ("ding", T.l0(9)), ("ding", T.w(10, 3)), ("whoosh", T.w(11, 3), -8),
            ("ding", T.l0(12)), ("whoosh", T.w(12, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but there is the tens place'; lift at the answer."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l1(4), T.l0(5)), ("lift", T.l0(10), T.l1(10))]
