"""FS-Q011 «لغز زنبق الماء» — the lily pad puzzle (doubling every day).

Classic puzzle (exponential growth): a patch of lily pads doubles every day and covers the whole lake on day 30.
When did it cover half the lake? Not day 15 but day 29, the day before. On day 20 it covers 2^-10, about a thousandth
of the lake, so the lake still looks empty. The lake is drawn as a grid of pad cells; on day d the number of covered
cells is N * 2^(d-30), at least one pad. Cells fill from the left so that "half" reads as the left half of the lake.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ورقة", "يتضاعف", "ورقتان", "أربع", "ثلاثين", "كلها", "نصف", "الخامس", "عشر", "التاسع", "والعشرون",
             "تتضاعف", "فالكل", "التالي", "الأخير", "الأسي", "بطيئا", "ينفجر", "العشرين", "فارغه", "المصعد"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}

if K is not None:
    K.PAL.update({"pad": (0.20, 0.72, 0.30), "pad_d": (0.12, 0.55, 0.22), "petal": (1.0, 0.62, 0.80)})

LR = 6.0                  # lake radius
CR = 0.45                 # pad cell radius
CELLS = []                # pad cell centres, filled from the left
_r = 0
for _j in range(-20, 21):
    for _i in range(-20, 21):
        _x = (2 * _i + (_j % 2)) * CR
        _y = _j * CR * math.sqrt(3)
        if math.hypot(_x, _y) <= LR - CR * 1.4:
            CELLS.append((_x, _y))
CELLS.sort(key=lambda c: (round(c[0] / CR), abs(c[1])))
NC = len(CELLS)
START = CELLS[0]


def count(day):
    """covered cells on a (fractional) day."""
    return max(1, min(NC, int(round(NC * 2.0 ** (day - 30)))))


def pad(name, loc, r, m="pad", parent=None, rot=0.0):
    pts = [(r * math.cos(a), r * math.sin(a)) for a in [0.3 + (2 * math.pi - 0.6) * k / 19 for k in range(20)]]
    return K.poly_prism(name, pts + [(0.0, 0.0)], 0.06, m, loc=loc, rot=(math.pi / 2, 0, rot), parent=parent)


def lake(S):
    K.box("ground", (0, 0, -0.35), (60, 60, 0.6), "grass")
    K.cyl("water", (0, 0, -0.06), LR, 0.12, "water", verts=64)
    K.shell("bank", LR, LR, 0.36, 0.5, "sand", loc=(0, 0, -0.12), seg=64)
    for k in range(10):
        a = 0.4 + k * 0.62
        K.rock("st%d" % k, ((LR + 0.7) * math.cos(a), (LR + 0.7) * math.sin(a), 0.1), 0.45 + 0.1 * (k % 3), "rock", seed=k)
    S.cells = []
    for k, (x, y) in enumerate(CELLS):
        S.cells.append(pad("c%d" % k, (x, y, 0.05), CR * 0.95, "pad" if k % 3 else "pad_d", rot=1.7 * k))
    S.flower = K.empty("flower", (START[0] + 0.1, START[1] + 0.05, 0.12))
    for k in range(6):
        a = k * math.pi / 3
        K.sphere("pt%d" % k, (0.12 * math.cos(a), 0.12 * math.sin(a), 0.06), 0.12, "petal", parent=S.flower,
                 scale=(1.4, 0.7, 0.6), rot=(0, 0, a), seg=10, rings=6)
    K.sphere("pcen", (0, 0, 0.12), 0.07, "yellow", parent=S.flower, seg=10, rings=6)
    S.anchors.update(start=(START[0], START[1], 0.8), lake=(0, 0, 0.5), left=(-LR / 2, -LR - 0.5, 0.5),
                     right=(LR / 2, -LR - 0.5, 0.5))


def cover(S, n):
    for k, o in enumerate(S.cells):
        K.hide(o, k >= n)


def lake_count(T, t):
    """covered cells as the story goes."""
    if t < T.w(2, 2):
        return 1
    if t < T.w(2, 5):
        return 2
    if t < T.w(2, 6):
        return 4
    if t < T.l0(3):
        return 8 if t < T.w(2, 6) + 0.4 else 16
    if t < T.w(3, 5):
        u = K.seg(t, T.l0(3), T.w(3, 5))
        return count(5 + 25 * u)
    if t < T.w(6, 3):
        return NC
    if t < T.w(7, 3):
        return count(15)
    if t < T.w(9, 7):
        return count(29)
    if t < T.l0(12):
        return NC
    return count(20)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    SX, SY = START

    def b(S):
        lake(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((SX + 0.3, SY, 0.1), 3.4, 0, 58, 28), P((SX + 1.0, SY, 0.1), 6.0, 0, 64, 28))
        cover(S, lake_count(T, t))
    add(0.0, b, a0, "hook", DAY)

    def a1(S, u, lt, t):
        K.cam_path(u, P((SX + 1.4, SY, 0.1), 8.0, 0, 60, 28), P((SX + 2.0, SY, 0.1), 9.0, 0, 64, 28))
        cover(S, lake_count(T, t))
    add(T.l0(1), b, a1, "double", DAY)

    def a3(S, u, lt, t):
        K.cam_path(u, P((-1.5, 0, 0.1), 16, 0, 66, 28), P((0, 0, 0.1), 28, 0, 74, 28))
        cover(S, lake_count(T, t))
    add(T.l0(3), b, a3, "day30", DAY)

    def a5(S, u, lt, t):
        K.cam_orbit((0, 0, 0.1), 28 - 2 * u, -30 + 40 * u, 60, 28)
        cover(S, lake_count(T, t))
    add(T.l0(5), b, a5, "pause", DARK)

    def a6(S, u, lt, t):
        if t < T.w(7, 3):
            K.cam_path(K.seg(t, T.l0(6), T.w(7, 3)), P((-2.5, 0, 0.1), 18, 0, 70, 28), P((-1.5, 0, 0.1), 22, 0, 72, 28))
        else:
            K.cam_path(K.seg(t, T.w(7, 3), T.l1(10)), P((0, 0, 0.1), 28, 0, 76, 28), P((0, 0, 0.1), 27, 8, 72, 28))
        cover(S, lake_count(T, t))
    add(T.l0(6), b, a6, "answer", DAY)

    # 11 exponential growth: thirty bars, flat for weeks, then a wall
    def b11(S):
        K.box("floor", (0, 0, -0.3), (60, 60, 0.6), "dark")
        S.bars = []
        for d in range(1, 31):
            h = K.empty("bh%d" % d, (-7.25 + 0.5 * (d - 1), 0, 0))
            K.box("bar%d" % d, (0, 0, 0.5), (0.4, 0.4, 1.0), "gold" if d >= 29 else "pad", parent=h)
            S.bars.append(h)
        S.anchors.update(b29=(-7.25 + 0.5 * 28, 0, 6.0), b30=(-7.25 + 0.5 * 29, 0, 12.4), flat=(-4.0, 0, 1.0))
    def a11(S, u, lt, t):
        K.cam_path(u, P((0.5, 0, 5.6), 34, 0, 6, 28), P((0.5, 0, 5.6), 31, -6, 8, 28))
        g = K.seg(t, T.w(11, 3), T.w(11, 8))
        for d, h in enumerate(S.bars, start=1):
            gd = K.ease_out(K.seg(g, (d - 1) / 34.0, (d - 1) / 34.0 + 0.2))
            h.scale = (1, 1, max(0.02, 12.0 * 2.0 ** (d - 30) * gd))
    add(T.l0(11), b11, a11, "exp", FACT)

    def a12(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.1), 26, 0, 74, 28), P((SX + 2.0, SY, 0.1), 16, 0, 64, 28))
        cover(S, lake_count(T, t))
    add(T.l0(12), b, a12, "day20", DAY)

    # 13 tomorrow: an elevator in its shaft
    def b13(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
        for x in (-1.6, 1.6):
            K.box("rail%d" % (x > 0), (x, 0.6, 6.0), (0.2, 0.2, 12.0), "grey")
        S.cab = K.empty("cab", (0, 0, 3.0))
        K.box("cabin", (0, 0, 1.2), (2.6, 2.2, 2.4), "red", parent=S.cab, bevel=0.08)
        K.box("cabdoor", (0, -1.11, 1.1), (1.2, 0.04, 1.9), "gold", parent=S.cab)
        S.rope = K.cyl("rope", (0, 0, 8.4), 0.06, 6.0, "grey", verts=10)
        S.anchors.update(cab=(0, 0, 6.6))
    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4.6), 17, -20, 12, 28), P((0, 0, 4.6), 15, -8, 10, 28))
        S.cab.location = (0, 0, 3.0 + 0.15 * math.sin(t * 2.0))
        K.hide(S.rope, t >= T.w(13, 9))
    add(T.w(13, 3), b13, a13, "teaser", FACT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="متى غطت النصف؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="ورقة زنبق الماء", anchor="start", dy=-80, size=90, bg=W_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="×2", x=0.5, y=0.14, size=130, bg=Y_)
    for k, (tk, n) in enumerate([(T.w(2, 1), "1"), (T.w(2, 3), "2"), (T.w(2, 5), "4")]):
        t1 = [T.w(2, 3), T.w(2, 5), T.l1(2) + 0.1][k]
        add(type="card", t0=tk, t1=t1, text=n, x=0.5, y=0.14, size=140, bg=W_)
    # day counter racing to 30
    d0, d1 = T.l0(3), T.w(3, 5)
    for d in range(5, 31):
        ta = d0 + (d1 - d0) * (d - 5) / 25.0
        tb = d0 + (d1 - d0) * (d - 4) / 25.0 if d < 30 else T.l1(4) + 0.1
        add(type="card", t0=ta, t1=tb, text="اليوم %d" % d, x=0.5, y=0.13, size=115, bg=Y_ if d == 30 else W_, pop=False)
    add(type="emoji", t0=T.w(4, 0), t1=T.l1(4) + 0.1, code="2753", x=0.5, y=0.26, size=130)
    add(type="emoji", t0=T.w(5, 0), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.w(7, 3), text="اليوم 15", x=0.5, y=0.13, size=115, bg=W_)
    add(type="emoji", t0=T.w(6, 5), t1=T.w(7, 3), code="274c", x=0.8, y=0.13, size=120)
    add(type="card", t0=T.w(7, 3), t1=T.w(9, 7), text="اليوم 29", x=0.5, y=0.13, size=115, bg=G_)
    add(type="emoji", t0=T.w(7, 4), t1=T.l1(7) + 0.1, code="2705", x=0.8, y=0.13, size=120)
    add(type="card", t0=T.w(7, 5), t1=T.w(9, 7), text="نصف", anchor="left", dy=40, size=100, bg=Y_)
    add(type="card", t0=T.w(9, 7), t1=T.l1(10) + 0.1, text="اليوم 30", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="×2", anchor="right", dy=40, size=110, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="النمو الأسي", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(11, 6), t1=T.l1(11) + 0.1, text="بطيئا", anchor="flat", dy=-60, size=90, bg=W_)
    add(type="emoji", t0=T.w(11, 8), t1=T.l1(11) + 0.1, code="1f4a5", anchor="b30", dx=-60, size=130)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="اليوم 20", x=0.5, y=0.13, size=115, bg=W_)
    add(type="emoji", t0=T.w(12, 5), t1=T.l1(12) + 0.1, code="1f62e", anchor="start", dy=-90, size=120)
    add(type="card", t0=T.l0(13), t1=T.w(13, 3), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 3), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.6, text="غدا: المصعد", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(13, 9), t1=T.l1(13) + 0.6, code="2702_fe0f", anchor="cab", dy=-60, size=120)
    return O


def sfx(T):
    out = [("whoosh", 0.1), ("bubble", T.w(0, 3), -6), ("pop", T.w(1, 2)), ("pop", T.w(2, 1)), ("pop", T.w(2, 3)),
           ("pop", T.w(2, 5)), ("riser", T.l0(3), -8), ("ding", T.w(3, 5)), ("boing", T.w(4, 3)),
           ("sting", T.l0(5)), ("stamp", T.l0(6)), ("groan", T.w(6, 5), -6), ("ding", T.w(7, 4)),
           ("pop", T.w(8, 2)), ("boom", T.w(9, 7), -6), ("tick", T.w(10, 3)), ("riser", T.w(11, 5), -6),
           ("boom", T.w(11, 8), -4), ("tick", T.w(12, 2)), ("ding", T.l0(13)), ("clang", T.w(13, 9), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the thinking pause; a stop before the answer; lifted when the lake fills at once."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l1(5), T.l0(6)), ("lift", T.w(9, 7), T.l1(10))]
