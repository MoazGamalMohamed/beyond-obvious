"""FS-H041 «كيف نحتوا الخزنة في البتراء» — Al-Khazneh, Petra (Nabataeans, about 2,000 years ago, ~40 m tall).

The facade was carved from the top down: the masons cut a ledge at the top and stood on the uncut rock below
them, so the rock itself was the scaffolding; each finished band let them step down. Carving only removes rock,
so a wrong blow cannot be undone. Halls were cut behind the facade, and the Nabataeans cut channels and dams to
turn flash floods away from the city.

Front view of the cliff, camera on -y, z up (1 unit = about 1.3 m; facade ~30 units tall).
"""
import math
import random

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_q040 import khazneh
except ImportError:      # post.py imports this file outside Blender
    K = PR = khazneh = None

HIGHLIGHT = ["نحت", "الخزنه", "الأنباط", "أربعين", "تنهار", "فوق", "يقفون", "السقاله", "خطوه", "إصلاحها",
             "إزاله", "القاعات", "القنوات", "ألفي", "مسمومه"]

DESERT = {"bg": "grad:ffd7a0:ff9e6e", "clouds": False, "vignette": 0.2}
DUSK = {"bg": "grad:ffb38a:7a4fa0", "clouds": False, "vignette": 0.3}
CAVE = {"bg": "grad:2a1a10:5a3420", "clouds": False, "vignette": 0.45}
TOP = 30.5


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook + the facade ----------------
    def b0(S):
        khazneh(S)
        S.v = K.Bean("visitor", (2.2, -3.0, 0), body="teal", h=1.4, rot=0.3)
        S.anchors.update(top=(8.8, -1.0, 28.6), bot=(8.8, -1.0, 0.2))

    def a0(S, u, lt, t):
        S.v.pose(t, arms=(0.9, 0.2), look=(0, 1), brow=0.6)
        K.cam_orbit((0, 0, 14.0), 56.0 - 6 * u, -12 + 10 * u, 6, 28)
    add(0.0, b0, a0, "facade", DESERT)

    # ---------------- top-down carving: the uncut rock is the scaffold ----------------
    def b1(S):
        khazneh(S)
        S.mask = K.box("mask", (0, -0.9, TOP / 2), (17.6, 3.0, TOP), "clay")
        S.ledge = K.box("ledge", (0, -2.7, TOP), (17.6, 0.6, 0.12), "brick")
        S.men = [K.Bean("mason%d" % k, (-5 + 5 * k, -1.8, TOP), body=("orange", "blue", "purple")[k], h=1.3,
                        hat="cap", rot=0.0) for k in range(3)]
        rnd = random.Random(3)
        S.dust = [K.rock("dust%d" % k, (0, 0, 0), 0.32, "stone", seed=k) for k in range(9)]
        S.dph = [(-5 + 5 * (k % 3) + rnd.uniform(-0.8, 0.8), rnd.random()) for k in range(9)]
        S.anchors.update(men=(0, -1.8, TOP + 3.0), mask=(0, -1.0, TOP + 4.0))

    def a1(S, u, lt, t):
        # the uncut rock comes down in steps from line 6 to line 10
        n_steps = 7
        f = K.seg(t, T.l0(6), T.l1(10))
        k = min(n_steps, int(f * n_steps))
        sub = K.ease(K.clamp((f * n_steps - k) / 0.35))
        h = TOP * (1.0 - (k + sub) / n_steps) if t >= T.l0(6) else TOP
        h = max(h, 0.02)
        S.mask.scale = (1, 1, h / TOP)
        S.mask.location = (0, -0.9, h / 2)
        S.ledge.location = (0, -2.7, h)
        for j, m in enumerate(S.men):
            m.root.location = (-5 + 5 * j, -1.8, h)
            m.pose(t + j, arms=(1.1 + 0.4 * math.sin(9 * t + j), 0.3), arms_fwd=(0.6 * abs(math.sin(9 * t + j)), 0))
        for j, d in enumerate(S.dust):
            x, ph = S.dph[j]
            q = (ph + 1.2 * t) % 1.0
            d.location = (x, -2.4 - 1.5 * q, h + 0.5 - 2.5 * q)
            K.hide(d, t < T.l0(5))
        S.anchors["men"] = (0, -1.8, h + 3.0)
        z = max(h, 6.0)
        K.cam_orbit((0, 0, z - 2.0), 30.0, -20 + 6 * u, 14, 28)
    add(T.l0(4), b1, a1, "carve", DESERT)

    # ---------------- a wrong blow cannot be undone ----------------
    def b2(S):
        khazneh(S)
        S.chip = K.box("chip", (-1.2, -1.15, 8.0), (0.5, 0.4, 0.9), "stone", rot=(0.2, 0.3, 0.1))
        S.scar = K.box("scar", (-1.2, -1.1, 8.0), (0.42, 0.06, 0.8), "red")
        S.anchors.update(chip=(-1.2, -1.0, 10.0))

    def a2(S, u, lt, t):
        f = K.seg(t, T.w(9, 1), T.w(9, 1) + 1.0)
        S.chip.location = (-1.2 - 0.6 * f, -1.15 - 1.5 * f, 8.0 - 8.0 * f * f)
        S.chip.rotation_euler = (0.2 + 3 * f, 0.3 + 2 * f, 0.1)
        K.hide(S.scar, t < T.w(9, 1))
        K.cam_orbit((-1.2, 0, 7.0), 18.0, -28 + 8 * u, 10, 28)
    add(T.l0(9), b2, a2, "chip", DESERT)

    # ---------------- halls cut inside the mountain ----------------
    def b3(S):
        # side cross-section through the mountain: facade in front, the hall cut behind it
        K.box("hground", (0, 0, -0.2), (40, 60, 0.4), "sand")
        K.box("hfront", (0, 1.3, 19.0), (6, 1.4, 22.0), "clay")
        K.box("hroof", (0, 7.0, 19.5), (6, 10.0, 21.0), "clay")
        K.box("hback", (0, 15.0, 15.0), (6, 6.0, 30.0), "clay")
        K.box("hfloor", (0, 7.0, 0.05), (6, 10.0, 0.1), "brick")
        K.box("hroom", (-2.9, 7.0, 4.0), (0.2, 10.0, 8.0), "brick")
        for k in range(4):
            K.cyl("hcol%d" % k, (-1.5 + 1.0 * k, -0.6, 6.0), 0.45, 12.0, "stone", verts=14)
        K.box("hlint", (0, -0.6, 12.6), (6.0, 1.4, 1.2), "stone")
        S.torch = [K.sphere("torch%d" % k, (1.0, 4.0 + 5.0 * k, 5.5), 0.35, "orange", seg=10, rings=6) for k in range(2)]
        S.g = K.Bean("guide", (0.5, 6.5, 0.1), body="teal", h=1.6, rot=-math.pi / 2)
        S.anchors.update(hall=(0, 7.0, 10.5))

    def a3(S, u, lt, t):
        S.g.pose(t, arms=(0.9, 0.3), look=(0.5, 0.6))
        for k, o in enumerate(S.torch):
            s = 1.0 + 0.2 * math.sin(11 * t + k)
            o.scale = (s, s, 1.3 * s)
        K.cam_orbit((0, 5.0, 3.5), 40.0 - 3 * u, 90 - 12 * u, 8, 28)
    add(T.l0(11), b3, a3, "hall", CAVE)

    # ---------------- channels and dams against flash floods ----------------
    def b4(S):
        K.box("wadi", (0, 0, -0.2), (60, 60, 0.4), "sand")
        for sd in (-1, 1):
            K.box("wall%d" % sd, (sd * 5.5, 0, 6.0), (5.0, 60, 12.0), "brick")
        S.chan = K.box("chan", (-2.4, 0, 0.12), (0.7, 60, 0.12), "n2")
        S.dam = K.box("dam", (0, -9.0, 1.0), (6.2, 1.2, 2.0), "stone_d")
        S.flood = K.box("flood", (0, -16.0, 0.1), (6.0, 12.0, 0.14), "blue")
        S.drops = [K.sphere("dr%d" % k, (0, 0, 0), 0.28, "white", seg=8, rings=6) for k in range(16)]
        S.anchors.update(chan=(-2.4, 4, 1.2), dam=(0, -9, 2.6))

    def a4(S, u, lt, t):
        for k, d in enumerate(S.drops):
            q = (k / 16.0 + 0.35 * t) % 1.0
            d.location = (-2.4, -10 + 30 * q, 0.25)
        K.cam_orbit((0, -7, 0.5), 27.0, 172 + 8 * u, 52, 28)
    add(T.w(12, 2), b4, a4, "channels", DESERT)

    # ---------------- two thousand years: the facade at dusk ----------------
    def b5(S):
        khazneh(S)

    def a5(S, u, lt, t):
        K.cam_orbit((0, 0, 17.0), 56.0 - 4 * u, 12 - 10 * u, 5, 28)
    add(T.l0(13), b5, a5, "dusk", DUSK)

    # ---------------- teaser: a thousand bottles, one poisoned ----------------
    def bt(S):
        bottles(S)

    def at(S, u, lt, t):
        s = 1.0 + 0.15 * math.sin(6 * t)
        S.bad.scale = (s, s, s)
        K.cam_orbit((0, 0, 0.8), 15.0, -8 + 6 * u, 30, 28)
    add(T.w(14, 4), bt, at, "teaser", DUSK)
    return L


def bottles(S, n=10, m=10):
    """a cellar of bottles in rows (teaser of FS-Q041); one glows purple."""
    K.box("shelf", (0, 0, -0.1), (12, 12, 0.2), "wood_d")
    ps = []
    for i in range(n):
        for j in range(m):
            x, y = -4.5 + i, -4.5 + j
            ps.append(K.cyl("bt%d_%d" % (i, j), (x, y, 0.5), 0.3, 1.0, "glass", verts=12))
            ps.append(K.cyl("bn%d_%d" % (i, j), (x, y, 1.15), 0.11, 0.35, "glass", verts=8))
    K.join(ps, "bottles")
    S.bad = K.empty("bad", (0.5, -1.5, 0))
    K.cyl("badb", (0, 0, 0.52), 0.32, 1.04, "purple", parent=S.bad, verts=14)
    K.cyl("badn", (0, 0, 1.18), 0.12, 0.38, "purple", parent=S.bad, verts=8)
    S.anchors.update(bad=(0.5, -1.5, 2.0))


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="نحت في الجبل", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="الخزنة، البتراء", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.l0(2), t1=T.l1(2) + 0.1, text="قبل ألفي عام", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="ruler", t0=T.w(3, 1), t1=T.l1(3) + 0.1, top="top", bot="bot", text="40 مترا", tdx=150, size=90)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="من فوق", anchor="men", dy=-60, size=115, bg=G_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="الصخر هو السقالة", x=0.5, y=0.12, size=95, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="خطوة", anchor="men", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="لا يمكن إصلاحها", x=0.5, y=0.12, size=95, bg=R)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="إزالة، لا إضافة", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="القاعات", x=0.5, y=0.12, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="القنوات والسدود", x=0.5, y=0.12, size=100, bg=B)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="ألفي عام", x=0.5, y=0.86, size=120, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: الزجاجة المسمومة", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    out = [("thud", 0.1, -6), ("whoosh", T.w(1, 1), -10), ("ding", T.l0(2)), ("riser", T.w(3, 1), -10),
           ("pop", T.w(5, 1))]
    out += [("dig", T.l0(6) + (T.l1(10) - T.l0(6)) * k / 7.0, -10) for k in range(7)]
    out += [("clang", T.w(9, 1), -6), ("thud", T.w(9, 1) + 0.9, -6), ("whoosh", T.l0(11), -10),
            ("pour", T.w(12, 2), -10), ("ding", T.w(13, 2)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'they started from the top!'; muffled inside the mountain; lift at the end."""
    return [("cut", T.l1(4), T.l0(5)), ("muffle", T.l0(11), T.l1(11)), ("lift", T.l0(13), T.l1(13))]
