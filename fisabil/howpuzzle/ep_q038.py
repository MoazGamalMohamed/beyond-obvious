"""FS-Q038 «لغز مربعات الشطرنج» — how many squares are on an 8x8 chessboard?

Not 64: a k x k square fits in (9 - k) positions along each side, so there are (9 - k)^2 of them:
64 + 49 + 36 + 25 + 16 + 9 + 4 + 1 = 204 (the sum of the squares 1..8; the square pyramidal number).

Visual: a yellow frame slides over the board; each position of a 2x2 square is marked by its centre (a dot on an
inner corner: 7 x 7 of them). Then the counts stack into a pyramid of 8x8, 7x7, ..., 1x1 cubes = 204 cubes.
"""
import math

try:
    import kit3d as K
    import fbk as F
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["ثمانية", "المربعات", "الكبيرة", "سبعة", "سبعة", "قل", "الأكبر", "نجمع", "مئتين", "ثلاثة", "المعلقة"]

SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}
SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}

LAYER_COL = ["red", "orange", "yellow", "lime", "green", "teal", "blue", "purple"]


def frame(S, name="fr", m="yellow"):
    S.fr = [K.box("%s%d" % (name, k), (0, -0.3, 0), (1.0, 0.12, 0.16) if k < 2 else (0.16, 0.12, 1.0), m)
            for k in range(4)]


def set_frame(S, k, cx, cz, vis=True):
    """k x k frame centred at (cx, cz) on the board (1 unit squares)."""
    h = k / 2
    for j, o in enumerate(S.fr):
        K.hide(o, not vis)
        if j < 2:
            o.location = (cx, -0.3, cz + (h if j == 0 else -h))
            o.scale = (k + 0.16, 1, 1)
        else:
            o.location = (cx + (h if j == 2 else -h), -0.3, cz)
            o.scale = (1, 1, k + 0.16)


def centre(k, i, j):
    """centre of the k x k square in position (i, j), i along x, j down from the top."""
    return -4 + k / 2 + i, 4 - k / 2 - j


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def board(S):
        S.tiles = F.chessboard("cb", (0, 0, 0))
        frame(S)
        S.dots = [K.sphere("dot%d" % k, (0, -0.35, 0), 0.17, "red", seg=10, rings=6) for k in range(49)]
        S.n8 = [F.text3d("n8a", "8", (0, -0.2, -5.0), 0.9, m="ink")]
        S.n7 = [F.text3d("n7a", "7", (0, -0.2, -5.0), 0.9, m="red")]
        S.anchors.update(board=(0, 0, 4.6))

    def show_dots(S, k, n_on, col="red"):
        n = 9 - k
        for idx, o in enumerate(S.dots):
            if idx < n * n and idx < n_on:
                i, j = idx % n, idx // n
                x, z = centre(k, i, j)
                o.location = (x, -0.35, z)
                o.data.materials[0] = K.mat(col)
                K.hide(o, False)
            else:
                K.hide(o, True)

    # ---------------- the board; the question; the usual answer 8 x 8 ----------------
    def a0(S, u, lt, t):
        for o in S.n8:
            K.hide(o, not (T.w(0, 2) <= t < T.l0(2)) and not (T.l0(3) <= t < T.l0(4)))
        for o in S.n7:
            K.hide(o, True)
        show_dots(S, 2, 0)
        if T.l0(1) <= t < T.l0(2):        # squares of many sizes flash
            k = 1 + int((t - T.l0(1)) / 0.45) % 8
            i = (int((t - T.l0(1)) / 0.45) * 3) % (9 - k)
            set_frame(S, k, *centre(k, i, min(i, 8 - k)))
        elif t >= T.w(4, 2):              # a big square: the ones we forgot
            set_frame(S, 3, *centre(3, 2, 1))
        else:
            set_frame(S, 1, 0, 0, vis=False)
        pulse = T.w(3, 2) <= t < T.l0(4)
        for (ix, iy), o in S.tiles.items():
            ph = (ix + iy) * 0.15
            o.location.y = -0.25 * max(0.0, math.sin(6 * (t - T.w(3, 2)) - ph)) if pulse else 0.0
        K.cam_orbit((0, 0, -0.6), 21.5 - 1.0 * u, -10 + 10 * u, 6, 28)
    add(0.0, board, a0, "board", SOFT)

    # ---------------- the 2 x 2 square: 7 places along, 7 across -> 7 x 7 ----------------
    def a5(S, u, lt, t):
        for o in S.n8:
            K.hide(o, True)
        sa, sb = T.w(5, 3), T.w(5, 7)
        if t < sb:      # slide along the top row
            i = min(6, int(max(0.0, t - sa) / ((sb - sa) / 7)))
            set_frame(S, 2, *centre(2, i, 0))
            show_dots(S, 2, i + 1 if t >= sa else 0)
            K.hide(S.n7[0], t < sb - 0.3)
        elif t < T.l0(6):   # slide down the first column
            j = min(6, int((t - sb) / ((T.l0(6) - sb) / 7)))
            set_frame(S, 2, *centre(2, 0, j))
            show_dots(S, 2, 7)
            for jj in range(1, j + 1):
                o = S.dots[7 + jj - 1]
                x, z = centre(2, 0, jj)
                o.location = (x, -0.35, z)
                K.hide(o, False)
            K.hide(S.n7[0], False)
        else:               # all 7 x 7 centres
            n_on = int(49 * K.clamp((t - T.l0(6)) / 1.2))
            show_dots(S, 2, max(n_on, 7))
            set_frame(S, 2, *centre(2, 3, 3))
            for o in S.n7:
                K.hide(o, False)
        K.cam_orbit((0, 0, -0.6), 21.5, -6 + 6 * u, 6, 28)
    add(T.l0(5), board, a5, "two", SOFT)

    # ---------------- bigger squares, fewer places; the whole board is one ----------------
    def a7(S, u, lt, t):
        for o in S.n8 + S.n7:
            K.hide(o, True)
        steps = [T.w(7, 2), T.w(7, 3), T.w(7, 4), T.w(7, 5), T.w(7, 6), T.l1(7) - 0.4]
        k = 3 + sum(1 for s in steps if t >= s) - 1
        k = max(3, min(7, k))
        if t >= T.w(8, 3):
            k = 8
        n = 9 - k
        i = int(t * 2.5) % n
        set_frame(S, k, *centre(k, i, (int(t * 2.5) // n) % n), vis=True)
        show_dots(S, k, n * n, col=LAYER_COL[k - 1] if k < 8 else "red")
        K.cam_orbit((0, 0, -0.6), 21.5, 6 - 8 * u, 6, 28)
    add(T.l0(7), board, a7, "bigger", SOFT)

    # ---------------- add them up: a pyramid of 64 + 49 + ... + 1 = 204 cubes ----------------
    C = 0.5

    def b9(S):
        S.layers = []
        for L_ in range(8):
            n = 8 - L_
            cubes = []
            for i in range(n):
                for j in range(n):
                    x = (i - (n - 1) / 2) * C
                    y = (j - (n - 1) / 2) * C
                    cubes.append(K.box("pc%d_%d_%d" % (L_, i, j), (x, y, C / 2 + L_ * C), (C * 0.96, C * 0.96, C * 0.96),
                                       LAYER_COL[n - 1]))
            S.layers.append(cubes)
        S.anchors.update(pyr=(0, 0, 4.4))

    def a9(S, u, lt, t):
        t0 = T.w(9, 1)
        per = (T.l1(9) - t0) / 8
        for L_, cubes in enumerate(S.layers):
            e = K.ease_out(K.seg(t, t0 + per * L_, t0 + per * L_ + 0.35))
            for o in cubes:
                o.location.z = C / 2 + L_ * C + 3.0 * (1 - e)
                K.hide(o, e < 0.02)
        first = t >= T.l0(11)
        for o in S.layers[0]:
            o.data.materials[0] = K.mat("white" if first and (int(t * 3) % 2 == 0) else LAYER_COL[7])
        K.cam_orbit((0, 0, 1.6), 15.0 - 1.0 * u, -30 + 30 * u, 24, 28)
    add(T.l0(9), b9, a9, "pyramid", WARM)

    # ---------------- teaser: a cable car ----------------
    def bt(S):
        K.box("slope", (0, 8, -6), (30, 30, 0.4), "grass", rot=(0.0, -0.45, 0.0))
        F.pylon("py", (0.0, 0.0, -6.0), 9.0)
        S.cab, _ = F.cabin("cab", (0, -2.0, 0), m="red")
        S.rope = [K.cyl_between("rp%d" % sd, (-14, sd * 2.0, -4.0), (14, sd * 2.0, 9.0), 0.06, "ink")
                  for sd in (-1, 1)]
        S.anchors.update(cab=(0, -2, 1.0))

    def at_(S, u, lt, t):
        x = -5.0 + 2.2 * lt
        S.cab.location = (x, -2.0, -4.0 + 13.0 * (x + 14) / 28 + 0.0)
        K.cam_orbit((0, 0, 0.5), 22.0, -14 + 8 * u, 6, 28)
    add(T.w(12, 5), bt, at_, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="ثمانية في ثمانية", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="عدد كل المربعات؟", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="ثمانية في ثمانية", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="المربعات الكبيرة", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.w(4, 1), t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="سبعة مواضع", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="سبعة في سبعة", x=0.5, y=0.13, size=110, bg=(255, 150, 120))
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="كبر المربع قل عدد المواضع", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.w(8, 6), t1=T.l1(8) + 0.1, text="المربع الأكبر", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="مربعات الأعداد من واحد إلى ثمانية", x=0.5, y=0.13,
        size=78, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="مئتين وأربعة", x=0.5, y=0.13, size=115, bg=G_)
    add(type="emoji", t0=T.w(10, 2), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="أكثر من ثلاثة أضعاف", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.6, text="غدا: العربات المعلقة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    out = [("pop", T.w(0, 2)), ("pop", T.w(1, 1)), ("sting", T.l0(2)), ("pop", T.w(3, 2)), ("groan", T.w(4, 1), -10)]
    sa, sb = T.w(5, 3), T.w(5, 7)
    out += [("tick", sa + (sb - sa) / 7 * k, -8) for k in range(7)]
    out += [("pop", T.l0(6)), ("pop", T.w(7, 2)), ("ding", T.w(8, 6))]
    per = (T.l1(9) - T.w(9, 1)) / 8
    out += [("thud", T.w(9, 1) + per * k, -10) for k in range(8)]
    out += [("ding", T.w(10, 2)), ("pop", T.w(11, 1)), ("ding", T.l0(12)), ("whoosh", T.w(12, 5), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'you forgot the bigger squares'; lift at two hundred and four."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l0(4) - 0.5, T.l0(4)), ("lift", T.l0(10), T.l1(10))]
