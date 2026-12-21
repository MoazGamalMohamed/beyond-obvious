"""FS-Q053 «لغز المكعب المدهون» — paint a big cube, cut it into 3 x 3 x 3: how many small cubes have no paint?

Arithmetic: of the 27 small cubes, the 8 corners have paint on 3 faces, the 12 edge pieces on 2, the 6 face centres
on 1, and the 1 piece in the middle has none (8 + 12 + 6 + 1 = 27). For an n x n x n cut the unpainted heart is
(n - 2)^3 pieces, so it grows with the number of cuts (a 5 x 5 x 5 cut hides a 3 x 3 x 3 heart of 27).

Small cube = wooden core + thin red plates on the faces that were on the outside (offset, never coplanar).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h054 import machine
except ImportError:      # post.py imports this file outside Blender
    K = PR = machine = None

HIGHLIGHT = ["المكعب", "الأحمر", "طبقات", "تسعة", "لون", "الجميع", "الأركان", "الثماني", "ثلاثة", "الحواف",
             "اثنتا", "عشرة", "وجهين", "ست", "قلب", "القلب", "وحدها", "الخياطة"]

STUDIO = {"bg": "grad:2b6cb0:9fd4ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffcf70:fff3d6", "clouds": False, "vignette": 0.2}
DARK = {"bg": "grad:141428:2c2c58", "clouds": False, "vignette": 0.45}
CREAM = {"bg": "grad:f4c7ff:fff6e8", "clouds": False, "vignette": 0.2}

CELL = 1.0


def piece(name, n, i, j, k, painted=True):
    """small cube (i, j, k) of an n-cut; returns (root, plates, kind) with kind = number of painted faces."""
    c = (n - 1) / 2
    root = K.empty(name, ((i - c) * CELL, (j - c) * CELL, (k - c) * CELL))
    K.box(name + "_w", (0, 0, 0), (0.96, 0.96, 0.96), "wood", parent=root)
    plates = []
    h = 0.48 + 0.02
    for ax, idx in ((0, i), (1, j), (2, k)):
        for sd, edge in ((-1, 0), (1, n - 1)):
            if idx != edge:
                continue
            loc = [0, 0, 0]
            loc[ax] = sd * h
            size = [0.97, 0.97, 0.97]
            size[ax] = 0.04
            p = K.box(name + "_p%d%d" % (ax, sd > 0), tuple(loc), tuple(size), "red", parent=root)
            plates.append(p)
    for p in plates:
        K.hide(p, not painted)
    return root, plates, len(plates)


def big(S, n=3, painted=True):
    S.pieces = []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                r, pl, kind = piece("c%d%d%d" % (i, j, k), n, i, j, k, painted)
                S.pieces.append(dict(r=r, pl=pl, kind=kind, ijk=(i, j, k), home=tuple(r.location)))


def spread(S, gx, gy, gz, n=3):
    c = (n - 1) / 2
    for p in S.pieces:
        i, j, k = p["ijk"]
        p["r"].location = ((i - c) * (CELL + gx), (j - c) * (CELL + gy), (k - c) * (CELL + gz))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- the big wooden cube gets painted, face by face ----------
    def b0(S):
        K.box("table", (0, 0, -2.2), (30, 30, 1.0), "cream")
        big(S, painted=False)

    def a0(S, u, lt, t):
        k = K.seg(t, 0.5, T.l1(0) - 0.2)       # red paint sweeps over the cube from top to bottom
        lvl = 1.6 - 3.4 * k
        for p in S.pieces:
            for pl in p["pl"]:
                z = p["r"].location.z + pl.location.z
                K.hide(pl, z < lvl)
        K.cam_orbit((0, 0, 0), 10.5, -30 + 70 * u, 22, 30)
    add(0.0, b0, a0, "paint", STUDIO)

    # ---------- cut into three layers, then each layer into nine ----------
    def b1(S):
        K.box("table", (0, 0, -2.4), (30, 30, 1.0), "cream")
        big(S)
        S.anchors.update(top=(0, 0, 2.6), side=(2.4, 0, 0))

    def a1(S, u, lt, t):
        gz = 0.6 * K.ease(K.seg(t, T.w(1, 1), T.l1(1)))
        gxy = 0.6 * K.ease(K.seg(t, T.w(2, 1), T.l1(2)))
        spread(S, gxy, gxy, gz)
        K.cam_orbit((0, 0, 0.0), 11.5 + 2 * u, 30 + 30 * u, 20, 30)
    add(T.l0(1), b1, a1, "cut", STUDIO)

    # ---------- the question + the pause ----------
    def b2(S):
        K.box("table", (0, 0, -2.9), (30, 30, 1.0), "cream")
        big(S)
        spread(S, 0.6, 0.6, 0.6)

    def a2(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 15.5, 60 + 40 * (t - T.l0(3)) / 6.0, 24, 30)
        return {"bg": "grad:141428:2c2c58"} if t >= T.l0(4) else {}
    add(T.l0(3), b2, a2, "ask", STUDIO)

    # ---------- sort them: corners (3 faces), edges (2), face centres (1), the heart (0) ----------
    def b3(S):
        K.box("table", (0, 0, -3.4), (40, 40, 1.0), "cream")
        big(S)
        spread(S, 0.6, 0.6, 0.6)
        S.anchors.update(corner=(-8.35, 0.0, -1.0), edge=(0, 6.65, -1.0), face=(8.65, 0.65, -1.0), heart=(0, 0, -1.0))

    def a3(S, u, lt, t):
        when = {3: T.w(6, 1), 2: T.w(7, 1), 1: T.w(8, 1), 0: T.w(9, 0)}
        slots = {3: [], 2: [], 1: [], 0: []}
        for p in S.pieces:
            slots[p["kind"]].append(p)
        for kind, grp in slots.items():
            for n, p in enumerate(grp):
                i, j, k = p["ijk"]
                home = ((i - 1) * 1.6, (j - 1) * 1.6, (k - 1) * 1.6)
                if kind == 3:
                    dst = (-9.0 + 1.3 * (n % 2), -1.95 + 1.3 * (n // 2), -2.4)
                elif kind == 2:
                    dst = (-3.25 + 1.3 * (n % 6), 6.0 + 1.3 * (n // 6), -2.4)
                elif kind == 1:
                    dst = (8.0 + 1.3 * (n % 2), -1.3 + 1.3 * (n // 2), -2.4)
                else:
                    dst = (0.0, 0.0, -2.4)
                e = K.ease(K.seg(t, when[kind] + 0.04 * n, when[kind] + 0.04 * n + 0.7))
                hop = 2.0 * math.sin(math.pi * e)
                p["r"].location = (K.mix(home[0], dst[0], e), K.mix(home[1], dst[1], e), K.mix(home[2], dst[2], e) + hop)
        K.cam_orbit((0, 1.5, -1.5), 27.0, -6 + 12 * u, 46, 28)
    add(T.l0(6), b3, a3, "sort", dict(WARM, subcut=0))     # counted groups fully in frame

    # ---------- the heart: never reached by the paint ----------
    def b4(S):
        K.box("table", (0, 0, -1.2), (30, 30, 1.0), "cream")
        r, pl, kind = piece("heart", 3, 1, 1, 1)
        S.h = r
        S.ghost = []
        for (dx, dy, dz) in ((1.9, 0, 0), (-1.9, 0, 0), (0, 1.9, 0), (0, -1.9, 1.9)):
            pass
        S.anchors.update(heart=(0, 0, 0.8))

    def a4(S, u, lt, t):
        S.h.rotation_euler = (0.3 * math.sin(t), 0.0, 0.6 * t)
        K.cam_orbit((0, 0, 0), 4.2 + 1.0 * u, 20 + 30 * u, 18, 30)
    add(T.l0(9) + 0.6, b4, a4, "heart", DARK)

    # ---------- more cuts, a bigger heart: 5 x 5 x 5 with its 3 x 3 x 3 heart ----------
    def b5(S):
        K.box("table", (0, 0, -4.4), (40, 40, 1.0), "cream")
        big(S, n=5)
        S.anchors.update(heart=(0, 0, 1.8))

    def a5(S, u, lt, t):
        g = K.ease(K.seg(t, T.l0(12), T.w(12, 3)))
        for p in S.pieces:
            i, j, k = p["ijk"]
            inner = 1 <= i <= 3 and 1 <= j <= 3 and 1 <= k <= 3
            sc = 1.0 + (0.0 if inner else 3.0 * g)
            p["r"].location = ((i - 2) * 1.02 * sc, (j - 2) * 1.02 * sc, (k - 2) * 1.02 * sc)
            K.hide(p["r"], not inner and g > 0.85)
        K.cam_orbit((0, 0, 0), 17.0 + 4 * g, 30 + 30 * u, 24, 30)
    add(T.l0(12), b5, a5, "bigger", CREAM)

    # ---------- teaser: the sewing machine ----------
    def b6(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.m = machine("sm", (0, 0, 0))
        S.anchors.update(machine=(0, 0, 3.6))

    def a6(S, u, lt, t):
        S.m["needle"].location.z = S.m["nz"] - 0.25 * abs(math.sin(9 * t))
        K.cam_orbit((0, 0, 1.9), 13.0 - 1.0 * u, -30 + 25 * u, 14, 30)
    add(T.l0(13), b6, a6, "tease", WARM)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="باللون الأحمر", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="ثلاث طبقات", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="تسعة مكعبات", x=0.5, y=0.13, size=105, bg=W_)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="كم بقي بلا لون؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="وصل إلى الجميع", x=0.5, y=0.13, size=100, bg=R)
    add(type="emoji", t0=T.w(5, 6), t1=T.l1(5) + 0.1, code="274c", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="الأركان الثماني", x=0.5, y=0.12, size=95, bg=R)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="ثلاثة وجوه", x=0.5, y=0.2, size=95, bg=W_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="اثنتا عشرة", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="card", t0=T.w(7, 7), t1=T.l1(7) + 0.1, text="وجهين", x=0.5, y=0.2, size=100, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="ست قطع", x=0.5, y=0.12, size=105, bg=B)
    add(type="card", t0=T.w(8, 7), t1=T.l1(8) + 0.1, text="جهة الخارج", x=0.5, y=0.2, size=95, bg=W_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="قلب المكعب", anchor="heart", dy=-80, size=100, bg=G_)
    add(type="card", t0=T.w(10, 0), t1=T.l1(10) + 0.1, text="لم يصل إليها اللون", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.l0(11), t1=T.l1(11) + 0.1, text="قطعة القلب وحدها", x=0.5, y=0.13, size=95, bg=G_)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="2705", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="كبر القلب", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="آلة الخياطة", anchor="machine", dy=-60, size=100, bg=Y_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("pour", 0.5, -12), ("whoosh", T.w(1, 1), -8), ("pop", T.w(1, 3)),
            ("whoosh", T.w(2, 1), -8), ("pop", T.w(2, 4)), ("tick", T.l0(3)), ("sting", T.l0(4)),
            ("buzz", T.w(5, 6), -8), ("pop", T.w(6, 1)), ("pop", T.w(7, 1)), ("pop", T.w(8, 1)),
            ("ding", T.w(9, 2)), ("ding", T.l0(11)), ("whoosh", T.l0(12), -8), ("ding", T.w(12, 3)),
            ("pop", T.w(13, 5))]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the heart is shown; lift on 'the heart alone'."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(9) - 0.5, T.l0(9)), ("lift", T.l0(11), T.l1(12))]
