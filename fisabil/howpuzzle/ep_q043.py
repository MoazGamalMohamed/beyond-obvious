"""FS-Q043 «لغز النملات الثلاث» — three ants on the corners of a triangle each pick a direction at random.

Each ant has 2 choices, so there are 2^3 = 8 equally likely cases. No two ants meet only if all go clockwise or
all go anticlockwise: 2 of 8 = 1/4. With 4 ants on a square: 2 of 16 = 1/8.

Front view, triangle in the x-z plane, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h043 import tri_ants
except ImportError:      # post.py imports this file outside Blender
    K = PR = tri_ants = None

HIGHLIGHT = ["زوايا", "بالصدفة", "متساوية", "تلتقي", "النصف", "الربع", "طريقان", "ثمانية", "اليمين", "اليسار",
             "ربع", "الثمن", "المطار"]

PAPER = {"bg": "grad:fff3d6:ffd0b0", "clouds": False, "vignette": 0.2}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.4}
SEA = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}


def corners(side, cx=0.0, cz=0.0):
    r = side / math.sqrt(3)
    return [(cx + r * math.sin(2 * math.pi * k / 3), cz + r * math.cos(2 * math.pi * k / 3)) for k in range(3)]


def mini(S, name, cx, cz, dirs, side=2.2):
    """a small triangle with three direction arrows (+1 clockwise, -1 anticlockwise) and a coloured rim."""
    pts = corners(side, cx, cz)
    edges = []
    for k in range(3):
        a, b = pts[k], pts[(k + 1) % 3]
        edges.append(K.cyl_between("%s_e%d" % (name, k), (a[0], 0, a[1]), (b[0], 0, b[1]), 0.05, "wood_d"))
    K.join(edges, name + "_edges")
    for k in range(3):
        a = pts[k]
        b = pts[(k + dirs[k]) % 3]
        tip = (a[0] + 0.62 * (b[0] - a[0]), a[1] + 0.62 * (b[1] - a[1]))
        PR.arrow3d("%s_a%d" % (name, k), (a[0], -0.2, a[1]), (tip[0], -0.2, tip[1]), "lime" if dirs[k] > 0 else "orange",
                   r=0.13, head=0.42)
        K.sphere("%s_ant%d" % (name, k), (a[0], -0.25, a[1]), 0.16, "ink", seg=10, rings=6)
    safe = len(set(dirs)) == 1
    rim = K.torus(name + "_rim", (cx, 0.1, cz - 0.1), 1.65, 0.15, "lime" if safe else "red", rot=(math.pi / 2, 0, 0),
                  seg=32, rseg=6)
    return rim, safe


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- three ants, two choices each ----------------
    def b0(S):
        K.box("paper", (0, 0.4, 0), (40, 0.2, 40), "cream")
        tri_ants(S)
        S.choice = []
        pts = S.corners
        for k in range(3):
            a = pts[k]
            for sd, col in ((1, "lime"), (-1, "orange")):
                b = pts[(k + sd) % 3]
                tip = (a[0] + 0.3 * (b[0] - a[0]), a[1] + 0.3 * (b[1] - a[1]))
                S.choice.append((PR.arrow3d("ch%d_%d" % (k, sd), (a[0], -0.5, a[1]), (tip[0], -0.5, tip[1]), col,
                                            r=0.09, head=0.32), k, sd))
        S.flash = K.torus("flash", (0, -0.6, 0), 0.5, 0.08, "red", rot=(math.pi / 2, 0, 0), seg=24, rseg=6)
        S.anchors.update(tri=(0, 0, 4.4))

    def a0(S, u, lt, t):
        pts = S.corners
        show = T.l0(1) <= t < T.l1(1)
        for arr, k, sd in S.choice:
            blink = (math.sin(6 * t + k) > 0) == (sd > 0)
            K.hide(arr, not (show and blink))
        # line 2: a sample walk: ant 0 goes clockwise, ant 1 goes anticlockwise -> they meet mid-edge
        dirs = (1, -1, 1)
        f = K.seg(t, T.l0(2), T.l1(2))
        meet = f >= 0.5
        for k, a in enumerate(S.ants):
            p, q = pts[k], pts[(k + dirs[k]) % 3]
            g = min(f, 0.5)
            a.location = (p[0] + (q[0] - p[0]) * g, -0.25, p[1] + (q[1] - p[1]) * g)
        K.hide(S.flash, not (meet and t < T.l1(2) + 0.4))
        m = ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        S.flash.location = (m[0], -0.6, m[1])
        if t >= T.l0(3):
            for k, a in enumerate(S.ants):
                a.location = (pts[k][0], -0.25, pts[k][1])
        K.cam_orbit((0, 0, 0.4), 19.5 - 1.0 * u, -6 + 6 * u, 4, 28)
    add(0.0, b0, a0, "ants", PAPER)

    # ---------------- the eight cases ----------------
    def b1(S):
        K.box("board", (0, 0.4, 0), (40, 0.2, 40), "cream")
        S.rims = []
        cases = [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]
        for i, d in enumerate(cases):
            cx = -5.1 + 3.4 * (i % 4)
            cz = 2.6 - 3.8 * (i // 4)
            rim, safe = mini(S, "m%d" % i, cx, cz, d)
            S.rims.append((rim, safe))
        S.anchors.update(grid=(0, 0, 5.0))

    def a1(S, u, lt, t):
        for k, (rim, safe) in enumerate(S.rims):
            on = (t >= T.w(9, 3) and safe) or (t >= T.l0(10) and not safe)
            K.hide(rim, not on)
        K.cam_orbit((0, 0, 0.0), 34.0, -3 + 3 * u, 2, 28)
    add(T.l0(7), b1, a1, "cases", PAPER)

    # ---------------- a square with four ants ----------------
    def b2(S):
        K.box("paper2", (0, 0.4, 0), (40, 0.2, 40), "cream")
        sq = [(-2.2, -2.2), (2.2, -2.2), (2.2, 2.2), (-2.2, 2.2)]
        e = [K.cyl_between("sq%d" % k, (sq[k][0], 0, sq[k][1]), (sq[(k + 1) % 4][0], 0, sq[(k + 1) % 4][1]), 0.1,
                           "wood_d") for k in range(4)]
        K.join(e, "square")
        S.sq = sq
        S.ants4 = []
        for k in range(4):
            g = K.empty("a4_%d" % k, (0, -0.3, 0), scale=1.6)
            body = [K.sphere("a4_%d_%s" % (k, n), (0, 0, z), r, "ink", parent=g, seg=10, rings=6)
                    for n, z, r in (("a", -0.18, 0.17), ("b", 0.05, 0.11), ("c", 0.24, 0.13))]
            legs = [K.cyl_between("a4_%d_l%d_%d" % (k, sd, j), (0, 0, 0.15 - 0.1 * j), (0.32 * sd, 0, 0.05 - 0.12 * j),
                                  0.025, "ink", parent=g) for sd in (1, -1) for j in range(3)]
            K.join(body + legs, "a4_%d_body" % k)
            S.ants4.append(g)
        S.anchors.update(square=(0, 0, 3.6))

    def a2(S, u, lt, t):
        f = (0.25 * (t - T.l0(12))) % 1.0
        for k, a in enumerate(S.ants4):
            s = (k + 4 * f) % 4
            i = int(s)
            g = s - i
            p, q = S.sq[i], S.sq[(i + 1) % 4]
            a.location = (p[0] + (q[0] - p[0]) * g, -0.3, p[1] + (q[1] - p[1]) * g)
            a.rotation_euler = (0, math.atan2(q[0] - p[0], q[1] - p[1]), 0)
        K.cam_orbit((0, 0, 0.0), 17.0, -6 + 6 * u, 4, 28)
    add(T.l0(12), b2, a2, "square", PAPER)

    # ---------------- teaser: an airport on an island ----------------
    def bt(S):
        kansai(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 0.0), 34.0 - 3 * u, 64 - 6 * u, 22, 28)
    add(T.w(13, 3), bt, at, "teaser", SEA)
    return L


def kansai(S, sink=0.0):
    """a rectangular man-made island in the sea with a long curved terminal and a runway (teaser of FS-H044)."""
    K.box("sea", (0, 0, -0.6), (400, 400, 1.0), "water")
    S.isl = K.empty("island", (0, 0, -sink))
    K.box("isl_body", (0, 0, -0.9), (30, 10, 2.4), "sand", parent=S.isl)
    K.box("runway", (0, 2.2, 0.32), (26, 2.0, 0.04), "dark", parent=S.isl)
    st = [K.box("rws%d" % k, (-11 + 2.5 * k, 2.2, 0.35), (1.2, 0.2, 0.02), "white", parent=S.isl) for k in range(10)]
    K.join(st, "rw_stripes")
    roof = []
    for k in range(13):
        x = -9 + 1.5 * k
        z = 1.0 + 0.6 * math.cos(math.pi * (x / 9.0) / 2)
        roof.append(K.box("roof%d" % k, (x, -2.0, z), (1.52, 3.2, 0.3), "steel" if False else "grey", parent=S.isl))
    K.join(roof, "terminal_roof")
    K.box("term_glass", (0, -2.0, 0.65), (18.0, 3.0, 0.9), "glass", parent=S.isl)
    S.anchors.update(island=(0, 0, 3.0))


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="ثلاث نملات", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="اليمين أو اليسار", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="ألا تلتقي أي نملتين؟", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="النصف؟", x=0.5, y=0.12, size=120, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 1), code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="الربع", x=0.5, y=0.12, size=125, bg=G_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="طريقان", x=0.5, y=0.08, size=115, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="ثماني حالات", x=0.5, y=0.08, size=110, bg=Y_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="حالتان من ثماني حالات", x=0.5, y=0.08, size=120, bg=G_)
    add(type="card", t0=T.l0(11), t1=T.l1(11) + 0.1, text="ربع", x=0.5, y=0.08, size=130, bg=G_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="الثمن", anchor="square", dy=-60, size=120, bg=Y_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 3), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.6, text="غدا: المطار الذي يغرق", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("tick", T.w(1, 2)), ("tick", T.w(1, 2) + 0.5), ("whoosh", T.l0(2), -10),
            ("thud", (T.l0(2) + T.l1(2)) / 2, -6), ("pop", T.w(3, 3)), ("sting", T.l0(4)), ("stamp", T.w(5, 3)),
            ("ding", T.w(6, 1)), ("pop", T.w(7, 2)), ("pop", T.w(8, 2)), ("ding", T.w(9, 3)), ("groan", T.l0(10), -10),
            ("ding", T.l0(11)), ("ding", T.w(12, 4)), ("ding", T.l0(13)), ("whoosh", T.w(13, 3), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'the answer is a quarter'; lift on the quarter."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(11), T.l1(11))]
