"""FS-Q016 «لغز القطارين والذبابة» — two trains and a fly (the von Neumann anecdote).

Trains 100 km apart close at 50 km/h each, so they meet after 1 hour. A fly at 80 km/h shuttles between them the
whole hour: 80 km, no infinite sum needed. Drawn at 1 unit = 100/14 km: trains start 14 units apart, 7 units/h each;
the fly 11.2 units/h. The zigzag in the picture is the true bounce sequence of that motion.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["مئة", "كيلومتر", "خمسين", "ذبابة", "ثمانين", "الثاني", "الأول", "المسافة", "تنتهي", "تصغر",
             "أسهل", "متى", "ساعة", "الجواب", "الرياضيات", "لحظة", "ذهنه", "الرمل", "رقاقة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:8fd0ff:ffe2b0", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
FACT = {"bg": "grad:1f2a48:4a5a8a", "clouds": False, "vignette": 0.25}
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DESERT = {"bg": "grad:ffd59a:ff9a6a", "clouds": False, "sun": (0.3, -0.6, 0.7)}

X0, VT, VF = 7.0, 7.0, 11.2        # half gap (units), train speed, fly speed (units per hour)
FZ = 3.0                           # fly height


def bounces(n=14):
    """(s, x) where the fly turns, s in hours; it starts on train A's nose going right."""
    s, x, d, out = 0.0, -X0, 1, [(0.0, -X0)]
    for _ in range(n):
        if d > 0:      # meets B: x + VF ds = X0 - VT (s + ds)
            ds = (X0 - VT * s - x) / (VF + VT)
        else:          # meets A: x - VF ds = -X0 + VT (s + ds)
            ds = (x + X0 - VT * s) / (VF + VT)
        s, x, d = s + ds, x + d * VF * ds, -d
        out.append((s, x))
    return out


BOUNCE = bounces()


def fly_x(s):
    if s >= 1.0:
        return 0.0
    for (s0, x0), (s1, x1) in zip(BOUNCE, BOUNCE[1:]):
        if s <= s1:
            return x0 + (x1 - x0) * (s - s0) / max(1e-6, s1 - s0)
    return 0.0


def track(S):
    K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "grass")
    K.box("bed", (0, 0, 0.05), (80, 2.2, 0.1), "stone_d")
    for sx in (-1, 1):
        K.box("rail%d" % (sx > 0), (0, sx * 0.6, 0.18), (80, 0.12, 0.16), "grey")
    for k, (x, r, m) in enumerate(((-26, 14, "grass_d"), (-4, 11, "weed"), (20, 15, "grass_d"), (40, 12, "weed"))):
        K.sphere("hill%d" % k, (x, 34, -5), r, m, scale=(1.8, 1.0, 0.75), seg=24, rings=12)
    for k in range(8):
        K.sphere("bush%d" % k, (-14 + 4.0 * k + (k % 2), 7.5 + 1.5 * (k % 3), 0.5), 1.0 + 0.2 * (k % 3),
                 ("green", "weed", "grass_d")[k % 3], scale=(1.4, 1.0, 0.8), seg=16, rings=10)
    for k in range(-20, 21):
        K.box("tie%d" % (k + 20), (2.0 * k, 0, 0.12), (0.3, 1.8, 0.06), "wood_d")
    S.trains = []
    for k, c in enumerate(("red", "blue")):
        sg = 1 if k == 0 else -1          # A faces +x, B faces -x
        e = K.empty("train%d" % k, (0, 0, 0))
        K.box("body%d" % k, (-1.6 * sg, 0, 1.3), (3.2, 1.9, 2.0), c, parent=e, bevel=0.08)
        K.box("cab%d" % k, (-2.6 * sg, 0, 2.7), (1.1, 1.7, 0.9), c, parent=e, bevel=0.05)
        K.box("win%d" % k, (0.01 * sg, 0, 1.6), (0.05, 1.3, 0.6), "glass", parent=e)
        K.cyl("lamp%d" % k, (0.02 * sg, 0, 0.8), 0.18, 0.08, "yellow", rot=(0, math.pi / 2, 0), parent=e, verts=12)
        for wx in (-0.6, -1.6, -2.6):
            for sy in (-1, 1):
                K.cyl("wh%d_%d_%d" % (k, int(-wx * 10), sy), (wx * sg, sy * 0.95, 0.45), 0.35, 0.15, "dark",
                      rot=(math.pi / 2, 0, 0), parent=e, verts=14)
        S.trains.append(e)
    S.fly = K.empty("fly", (0, 0, FZ))
    K.sphere("fly_b", (0, 0, 0), 0.16, "black", parent=S.fly, scale=(1.5, 1, 0.9))
    for sd in (-1, 1):
        K.sphere("fly_e%d" % (sd > 0), (0.2, 0.09 * sd, 0.05), 0.07, "red", parent=S.fly)
    S.wings = [K.sphere("fly_w%d" % k, (-0.05, 0.2 * sd, 0.14), 0.24, "white", parent=S.fly, scale=(1.3, 0.55, 0.12))
               for k, sd in enumerate((-1, 1))]
    S.trail = []
    for k, ((s0, x0), (s1, x1)) in enumerate(zip(BOUNCE, BOUNCE[1:])):
        zc = FZ - 0.35 - 0.06 * k
        S.trail.append((s1, K.cyl_between("tr%d" % k, (x0, 0, zc), (x1, 0, zc - 0.06), 0.09, "yellow")))
    S.anchors.update(mid=(0, 0, 2.5), a_nose=(-X0, 0, 3.2), b_nose=(X0, 0, 3.2), fly0=(-X0, 0, FZ + 0.4),
                     meet=(0, 0, 3.6), gap=(0, 0, 0.6))


def story_s(T, t):
    """story clock (hours) for each part of the episode."""
    if t < T.l0(4):
        return 0.0
    if t < T.l0(7):                              # first run: the fly zigzags, the trains close in
        return 0.93 * K.ease(K.seg(t, T.l0(4), T.l1(6)))
    if t < T.l0(10):
        return 0.93
    if t < T.l0(12):                             # reset for the clean argument
        return 0.0
    return K.ease(K.seg(t, T.l0(12), T.l1(13)))


def track_state(S, T, t):
    s = story_s(T, t)
    S.trains[0].location = (-X0 + VT * s, 0, 0)
    S.trains[1].location = (X0 - VT * s, 0, 0)
    fx = fly_x(s)
    S.fly.location = (fx, 0, FZ + 0.12 * math.sin(9 * t))
    for k, w in enumerate(S.wings):
        w.rotation_euler = ((1 if k else -1) * 0.5 * math.sin(40 * t), 0, 0)
    show_trail = T.l0(4) <= t < T.l0(10)
    for s1, o in S.trail:
        K.hide(o, not (show_trail and s >= s1 - 1e-6))


# ---------------- von Neumann at the board ----------------
def room(S):
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "wood")
    K.box("wall", (0, 3.0, 3.0), (16, 0.3, 6), "cream")
    K.box("board", (0, 2.8, 3.3), (6.0, 0.1, 2.6), "teal")
    K.box("frame", (0, 2.86, 3.3), (6.3, 0.05, 2.9), "wood_d")
    S.prof = K.Bean("prof", (0, 0.6, 0), body="navy", h=1.1, hair="black")
    S.anchors.update(prof=S.prof.head, board=(0, 2.8, 4.4))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bt(S):
        track(S)

    def a0(S, u, lt, t):
        if t < T.l0(2):
            K.cam_path(K.seg(t, 0, T.l0(2)), P((0, 0, 1.8), 47, -4, 18, 28), P((0, 0, 1.8), 45, 2, 20, 28))
        elif t < T.l0(4):
            K.cam_path(K.seg(t, T.l0(2), T.l0(4)), P((-X0 + 0.3, 0, 2.8), 6.5, -38, 8, 28), P((-X0 + 0.3, 0, 2.9), 5.5, -26, 10, 28))
        else:
            K.cam_path(K.seg(t, T.l0(4), T.l0(7)), P((0, 0, 1.8), 46, -4, 18, 28), P((0, 0, 1.8), 44, 4, 20, 28))
        track_state(S, T, t)
    add(0.0, bt, a0, "track", DAY)

    def ap(S, u, lt, t):
        K.cam_orbit((0, 0, 1.8), 46, -8 + 16 * u, 22, 28)
        track_state(S, T, t)
    add(T.l0(7), bt, ap, "pause", DARK)

    def a8(S, u, lt, t):
        K.cam_path(u, P((-0.6, 0, 2.6), 16, -6, 10, 28), P((0.0, 0, 2.6), 12, 2, 8, 28))
        track_state(S, T, t)
    add(T.l0(8), bt, a8, "trips", DAY)

    def a10(S, u, lt, t):
        if t < T.l0(14):
            K.cam_path(K.seg(t, T.l0(10), T.l0(14)), P((0, 0, 1.8), 46, -6, 18, 28), P((0, 0, 1.8), 44, 4, 20, 28))
        else:
            K.cam_path(K.seg(t, T.l0(14), T.l0(16)), P((0, 0, 2.4), 15, -16, 12, 28), P((0, 0, 2.6), 13, -6, 12, 28))
        track_state(S, T, t)
    add(T.l0(10), bt, a10, "answer", DAY)

    def br(S):
        room(S)

    def ar(S, u, lt, t):
        K.cam_path(u, P((0, 0.6, 1.8), 9.5, -12, 12, 28), P((0, 0.6, 1.8), 8.0, 6, 12, 28))
        S.prof.pose(t, brow=0.6 if t >= T.l0(17) else 0.2, mouth=0.7 if t >= T.l0(17) else 0.2,
                    arms=(1.2, 0.25) if t >= T.w(16, 6) else (0.25, 0.25), look=(0, 0.3))
    add(T.l0(16), br, ar, "neumann", ROOM)

    def bs(S):
        K.box("ground", (0, 0, -0.3), (120, 120, 0.6), "sand")
        K.cyl("dune", (-1.6, 1.0, 0.8), 3.2, 1.6, "sand_d", r2=0.4, verts=28)
        S.chip = K.empty("chip", (1.8, -1.0, 0.0))
        K.box("chip_b", (0, 0, 0.25), (2.0, 2.0, 0.3), "black", parent=S.chip, bevel=0.04)
        K.box("chip_d", (0, 0, 0.42), (1.1, 1.1, 0.05), "grey", parent=S.chip)
        for k in range(5):
            for sx in (-1, 1):
                K.box("pin%d_%d" % (k, sx), (sx * 1.1, -0.8 + 0.4 * k, 0.2), (0.25, 0.1, 0.06), "gold", parent=S.chip)
                K.box("pjn%d_%d" % (k, sx), (-0.8 + 0.4 * k, sx * 1.1, 0.2), (0.1, 0.25, 0.06), "gold", parent=S.chip)
        PR.arrow3d("toarrow", (-0.6, 0.2, 1.0), (0.6, -0.6, 1.0), m="yellow", r=0.12, head=0.4)
        S.anchors.update(sand=(-1.6, 1.0, 2.0), chip=(1.8, -1.0, 1.0))

    def as_(S, u, lt, t):
        K.cam_path(u, P((0.4, -0.2, 0.8), 13, -18, 26, 28), P((0.4, -0.2, 0.8), 11.5, -6, 26, 28))
        S.chip.rotation_euler = (0, 0, 0.3 * math.sin(1.5 * t))
    add(T.w(18, 4), bs, as_, "teaser", DESERT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="كم تطير الذبابة؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="100 كيلومتر", anchor="gap", dy=-40, size=95, bg=W_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="50", anchor="a_nose", dy=-90, size=95, bg=R)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="50", anchor="b_nose", dy=-90, size=95, bg=B)
    add(type="emoji", t0=T.w(2, 5), t1=T.l1(2) + 0.1, code="1fab0", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="80", anchor="fly0", dy=-80, size=110, bg=Y_)
    add(type="emoji", t0=T.w(6, 1), t1=T.l1(6) + 0.1, code="2753", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.l0(7), t1=T.l1(7) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="emoji", t0=T.w(8, 2), t1=T.l1(9) + 0.1, code="2795", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="لا تنتهي", x=0.5, y=0.24, size=100, bg=R)
    add(type="emoji", t0=T.w(10, 2), t1=T.l1(10) + 0.1, code="1f4a1", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="متى يلتقيان؟", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="50 + 50 = 100", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="emoji", t0=T.w(13, 0), t1=T.l1(14) + 0.1, code="23f1_fe0f", x=0.3, y=0.13, size=130)
    add(type="card", t0=T.w(13, 2), t1=T.l1(14) + 0.1, text="ساعة", x=0.55, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(15, 1), t1=T.l1(15) + 0.1, text="80 كيلومترا", anchor="meet", dy=-90, size=105, bg=G_)
    add(type="emoji", t0=T.w(15, 5), t1=T.l1(15) + 0.1, code="2705", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(16, 3), t1=T.l1(16) + 0.1, text="عالم الرياضيات", anchor="prof", dy=-130, size=95, bg=W_)
    add(type="emoji", t0=T.w(16, 6), t1=T.l1(17) + 0.1, code="1f9e0", x=0.35, y=0.13, size=130)
    add(type="emoji", t0=T.w(17, 1), t1=T.l1(17) + 0.1, code="2795", x=0.65, y=0.13, size=120)
    add(type="card", t0=T.l0(18), t1=T.w(18, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(18) + 0.1, t1=T.w(18, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(18, 4), t1=T.l1(18) + 0.6, text="غدا: رقاقة الحاسوب", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("pop", T.w(0, 2)), ("pop", T.w(1, 5)), ("boing", T.w(2, 5)), ("ding", T.w(3, 4)),
            ("whoosh", T.l0(4), -6), ("riser", T.l0(5), -10), ("tick", T.w(6, 1)), ("sting", T.l0(7)),
            ("stamp", T.l0(8)), ("groan", T.w(9, 2), -8), ("ding", T.w(10, 2)), ("pop", T.w(11, 3)),
            ("pop", T.w(12, 5)), ("tick", T.w(13, 2)), ("ding", T.w(15, 1)), ("boing", T.w(16, 3)),
            ("pop", T.w(17, 1)), ("ding", T.l0(18)), ("whoosh", T.w(18, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before the answer; lifted on 80 km."""
    return [("muffle", T.l0(7), T.l1(7)), ("cut", T.l1(7), T.l0(8)), ("lift", T.w(15, 1), T.l1(15))]
