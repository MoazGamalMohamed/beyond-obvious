"""FS-Q009 «لغز الحبلين المحترقين» — two ropes, each burns out in exactly 60 minutes but unevenly; measure 45 minutes.

Answer: light rope 1 at both ends and rope 2 at one end, together. The two flames on rope 1 meet after exactly
30 minutes (together they burn the whole hour of rope in half the time, however unevenly it burns). At that moment
rope 2 has exactly 30 minutes of burning left: light its other end and it is gone in 15 more. 30 + 15 = 45.

Each rope's burning is uneven: the time to burn from its start to a point s (0..1) is 60*G(s) minutes, with
G non-linear but increasing. The story clock on the table shows the minutes (one hand, a full turn = 60 minutes).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["حبلان", "ستين", "دقيقة", "تسرع", "وتتمهل", "نصف", "ثلاثة", "أرباع", "الساعة", "إشعال", "طرفيه",
             "معا", "الجهتين", "ثلاثين", "يلتقيان", "الآخر", "خمس", "عشرة", "بالضبط", "زجاج", "القصدير"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
NIGHT = {"bg": "grad:20123a:5a2a6a", "clouds": False, "vignette": 0.3}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.45}
GLOW = {"bg": "grad:ffb46b:ff6a3d", "clouds": False, "vignette": 0.2}

N, X0, X1 = 48, -4.0, 4.0
Y = {"A": 1.0, "B": -1.0}
G = {"A": lambda s: s - 0.12 * math.sin(2 * math.pi * s),
     "B": lambda s: s + 0.1 * math.sin(3 * math.pi * s)}


def ginv(r, s):
    """the point s where rope r has burned for fraction s of its hour from its start (bisection)."""
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if G[r](mid) < s:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def xs(s):
    return X0 + (X1 - X0) * s


# ============================ world ============================
def flame(name):
    root = K.empty(name, (0, 0, 0))
    K.sphere(name + "_o", (0, 0, 0.35), 0.32, "orange", parent=root, scale=(1, 1, 1.7), seg=14, rings=8)
    K.sphere(name + "_i", (0, -0.12, 0.3), 0.17, "yellow", parent=root, scale=(1, 1, 1.6), seg=12, rings=8)
    K.hide(root)
    return root


def world(S):
    K.box("table", (0, 1, -0.3), (40, 30, 0.6), "wood_d")
    S.seg = {}
    for r in ("A", "B"):
        S.seg[r] = []
        for i in range(N):
            x = xs((i + 0.5) / N)
            S.seg[r].append(K.cyl("%s%d" % (r, i), (x, Y[r], 0.18), 0.16, (X1 - X0) / N * 0.9, "cream",
                                  rot=(0, math.pi / 2, 0), verts=12))
    S.fl = {k: flame("fl_" + k) for k in ("AL", "AR", "BL", "BR")}
    # the story clock: a face, twelve ticks, one hand
    S.clock = K.empty("clock", (0, 5.0, 2.6), rot=(math.pi / 2, 0, 0))
    K.cyl("face", (0, 0, 0), 1.9, 0.2, "white", parent=S.clock, verts=48)
    K.torus("rim", (0, 0, 0), 1.95, 0.14, "red", parent=S.clock)
    for k in range(12):
        a = 2 * math.pi * k / 12
        K.box("tk%d" % k, (1.55 * math.sin(a), 1.55 * math.cos(a), 0.14), (0.12, 0.35 if k % 3 == 0 else 0.2, 0.06), "ink",
              parent=S.clock, rot=(0, 0, -a))
    S.hand = K.empty("hand", (0, 0, 0.18), S.clock)
    K.box("hand_b", (0, 0.65, 0), (0.14, 1.3, 0.06), "ink", parent=S.hand)
    K.sphere("hub", (0, 0, 0.2), 0.16, "red", parent=S.clock)
    K.box("clock_leg", (0, 5.0, 0.35), (0.3, 0.3, 0.7), "dark")
    S.box = K.box("matchbox", (5.4, -2.4, 0.25), (1.2, 0.8, 0.5), "red", bevel=0.05)
    S.match = K.empty("match", (5.2, -2.0, 0.6))
    K.cyl("stick", (0, 0, 0), 0.05, 1.2, "cream", parent=S.match, rot=(0, math.pi / 2 - 0.4, 0))
    K.sphere("mhead", (-0.56, 0, 0.23), 0.1, "red", parent=S.match)
    S.anchors.update(A=(0, Y["A"], 0.6), B=(0, Y["B"], 0.6), AL=(X0, Y["A"], 0.8), AR=(X1, Y["A"], 0.8),
                     BL=(X0, Y["B"], 0.8), BR=(X1, Y["B"], 0.8), clock=(0, 5.0, 4.8), mid=(0, Y["A"], 1.2))


def set_clock(S, minutes):
    S.hand.rotation_euler = (0, 0, -2 * math.pi * minutes / 60.0)


def burn(S, r, lo, hi, fronts, t):
    """rope r: segments outside [lo, hi] are ash; flames at the given fronts (name -> s or None)."""
    for i, o in enumerate(S.seg[r]):
        s = (i + 0.5) / N
        ash = s < lo or s > hi
        o.data.materials[0] = K.mat("dark" if ash else "cream")
        o.scale = (0.55, 0.55, 1.0) if ash else (1, 1, 1)
    for k in ("L", "R"):
        f = S.fl[r + k]
        s = fronts.get(k)
        K.hide(f, s is None)
        if s is not None:
            f.location = (xs(s), Y[r], 0.15)
            fl = 1 + 0.18 * math.sin(t * 19 + ord(k)) + 0.1 * math.sin(t * 31)
            f.scale = (fl, fl, 1 + 0.25 * math.sin(t * 23 + ord(r)))


# ============================ the story's clock ============================
def minutes(T, t):
    """story minutes for the solution (0 when both ropes are lit, 30 when rope 1 is gone, 45 at the end)."""
    a, b = T.w(7, 6), T.l1(9)
    c, d = T.w(11, 2), T.l1(12) - 0.3
    if t < a:
        return 0.0
    if t < b:
        return 30.0 * (t - a) / (b - a)
    if t < c:
        return 30.0
    if t < d:
        return 30.0 + 15.0 * (t - c) / (d - c)
    return 45.0


def solution(S, T, t):
    m = minutes(T, t)
    litA = t >= T.w(6, 1)
    litB = t >= T.w(7, 0)
    # rope 1: both ends; the fronts meet at 30 minutes
    if not litA:
        burn(S, "A", 0, 1, {}, t)
    elif m < 30:
        sl, sr = ginv("A", m / 60.0), ginv("A", 1 - m / 60.0)
        burn(S, "A", sl, sr, {"L": sl, "R": sr}, t)
    else:
        burn(S, "A", 2, -1, {}, t)
    # rope 2: one end, then both after 30 minutes
    if not litB:
        burn(S, "B", 0, 1, {}, t)
    else:
        sl = ginv("B", min(m, 60) / 60.0)
        if m < 30 or t < T.w(11, 2):
            burn(S, "B", sl, 1, {"L": sl}, t)
        elif m < 45:
            sr = ginv("B", 1 - (m - 30) / 60.0)
            sl = ginv("B", m / 60.0)
            burn(S, "B", sl, sr, {"L": sl, "R": sr}, t)
        else:
            burn(S, "B", 2, -1, {}, t)
    set_clock(S, m)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)

    TOP = lambda d, yaw=0, pitch=55, x=0.0, y=0.5: P((x, y, 0.5), d * 1.55, yaw, pitch * 0.75, 28)

    def a0(S, u, lt, t):
        K.cam_path(u, TOP(17, -20, 40), TOP(15, -8, 48))
        burn(S, "A", 0, 1, {}, t); burn(S, "B", 0, 1, {}, t)
        set_clock(S, 0)
        g = K.ease(K.seg(t, T.w(0, 2), T.w(0, 3)))
        S.match.location = (5.2 - 1.0 * g, -2.0 + 0.6 * g, 0.6 + 0.4 * g)
        f = S.fl["BL"]
        K.hide(f, t < T.w(0, 3))
        f.location = (5.2 - 1.0 - 0.5, -1.4, 1.0)
        f.scale = (0.5,) * 3
    add(0.0, b, a0, "hook", NIGHT)

    def a1(S, u, lt, t):        # one rope burns out in an hour (fast-forward), unevenly
        K.cam_path(u, TOP(15, -10, 45, 0, 1.5), TOP(14, 5, 50, 0, 1.5))
        m = 60.0 * K.seg(t, T.w(1, 0), T.l1(2))
        s = ginv("A", m / 60.0)
        burn(S, "A", s, 1, {"L": s} if m < 60 else {}, t)
        burn(S, "B", 0, 1, {}, t)
        set_clock(S, m)
    add(T.l0(1), b, a1, "hour", NIGHT)

    def a3(S, u, lt, t):        # half the rope is not half the hour
        K.cam_path(u, TOP(12, -12, 50, 0, 1.0), TOP(11, 8, 52, 0, 1.0))
        burn(S, "A", 0, 1, {}, t); burn(S, "B", 0, 1, {}, t)
        set_clock(S, 0)
    add(T.l0(3), b, a3, "half", NIGHT)

    def a5(S, u, lt, t):
        K.cam_orbit((0, 1.5, 0.8), 17 - 2 * u, -40 + 50 * u, 40, 28)
        burn(S, "A", 0, 1, {}, t); burn(S, "B", 0, 1, {}, t)
        set_clock(S, 0)
    add(T.l0(5), b, a5, "pause", DARK)

    def a6(S, u, lt, t):
        if t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(6), T.l0(8)), TOP(15, -14, 45, 0, 1.2), TOP(14, -4, 50, 0, 1.2))
        elif t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(8), T.l0(10)), TOP(13, 10, 55, 0, 1.5), TOP(12.5, -6, 55, 0, 1.5))
        elif t < T.l0(12):
            K.cam_path(K.seg(t, T.l0(10), T.l0(12)), TOP(11, -10, 50, 0, 0.0), TOP(10.5, 6, 52, 0, 0.0))
        else:
            K.cam_path(K.seg(t, T.l0(12), T.l1(13)), TOP(14, 8, 50, 0, 1.5), TOP(15, -6, 45, 0, 2.0))
        solution(S, T, t)
    add(T.l0(6), b, a6, "solve", NIGHT)

    # 14 tomorrow: float glass, a glowing ribbon of glass on a bath of molten tin
    def b14(S):
        K.box("floor", (0, 0, -0.5), (80, 80, 1), "dark")
        K.box("bath", (0, 4, 0.5), (8.0, 26, 1.0), "conc_d")
        S.tin = K.box("tin", (0, 4, 1.02), (7.0, 25, 0.06), "grey")
        S.glass = K.box("glass", (0, -8.5, 1.12), (5.0, 1.0, 0.12), "orange")
        S.anchors["bath"] = (0, 4, 2.0)
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 2, 1), 22, -30, 28, 28), P((0, 2, 1), 19, -15, 24, 28))
        g = K.ease(K.seg(t, T.w(14, 5), T.l1(14) + 0.5))
        L_ = 1.0 + 20.0 * g
        S.glass.scale.y = L_
        S.glass.location.y = -9.0 + L_ / 2
    add(T.w(14, 4), b14, a14, "teaser", GLOW)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="ثلاثة أرباع الساعة؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 1), t1=T.l1(0) + 0.1, text="حبلان", anchor="A", dy=-90, size=100, bg=W_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="60 دقيقة", anchor="clock", dy=-40, size=100, bg=Y_)
    add(type="emoji", t0=T.w(2, 2), t1=T.l1(2) + 0.1, code="1f407", x=0.28, y=0.14, size=130)
    add(type="emoji", t0=T.w(2, 4), t1=T.l1(2) + 0.1, code="1f422", x=0.72, y=0.14, size=130)
    add(type="card", t0=T.w(3, 0), t1=T.l1(3) + 0.1, text="نصف الحبل", anchor="mid", dy=-80, size=95, bg=W_)
    add(type="emoji", t0=T.w(3, 2), t1=T.l1(3) + 0.1, code="274c", x=0.5, y=0.14, size=140)
    add(type="frac", t0=T.w(4, 3), t1=T.l1(4) + 0.1, num=3, den=4, x=0.5, y=0.15, size=130, bg=(240, 190, 40))
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="الساعة", x=0.5, y=0.27, size=95, bg=W_)
    add(type="emoji", t0=T.w(5, 0), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.l0(6), t1=T.w(6, 2), text="الحل", x=0.5, y=0.13, size=125, bg=R)
    add(type="card", t0=T.w(6, 2), t1=T.l1(9) + 0.1, text="الأول", anchor="AL", dx=-20, dy=-90, size=85, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(12) + 0.1, text="الثاني", anchor="BL", dx=-20, dy=60, size=85, bg=W_)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="من طرفيه", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="من طرف", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(8, 8), t1=T.l1(9) + 0.1, text="30 دقيقة", anchor="clock", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 10), t1=T.l1(10) + 0.1, text="30 دقيقة", anchor="B", dy=-90, size=95, bg=W_)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="1f525", anchor="BR", dy=-90, size=120)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="15 دقيقة", anchor="clock", dy=-40, size=100, bg=Y_)
    add(type="frac", t0=T.w(13, 1), t1=T.l1(13) + 0.1, num=3, den=4, x=0.5, y=0.15, size=130, bg=(90, 200, 110))
    add(type="emoji", t0=T.w(13, 4), t1=T.l1(13) + 0.1, code="2705", x=0.78, y=0.15, size=120)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: زجاج النوافذ", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("fizz", T.w(0, 3), -6), ("pop", T.w(0, 1)), ("fizz", T.w(1, 0), -10), ("tick", T.w(1, 4)),
            ("whoosh", T.w(2, 2), -6), ("boing", T.w(2, 4)), ("boing", T.w(3, 2)), ("ding", T.w(4, 3)),
            ("sting", T.l0(5)), ("stamp", T.l0(6)), ("fizz", T.w(6, 1), -6), ("fizz", T.w(7, 0), -6),
            ("tick", T.w(8, 8)), ("ding", T.l1(9) - 0.2), ("pop", T.w(10, 10)), ("fizz", T.w(11, 2), -4),
            ("tick", T.w(12, 6)), ("coins", T.w(13, 1), -4), ("ding", T.w(13, 4)), ("ding", T.l0(14)),
            ("pour", T.w(14, 5), -8)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the thinking pause; a stop before the answer; lifted at three quarters of an hour."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(13), T.l1(13))]
