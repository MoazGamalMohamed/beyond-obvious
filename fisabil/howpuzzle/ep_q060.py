"""FS-Q060 «لغز البيوت الثلاثة والمحطات» — the three utilities problem (K3,3).

Three houses must each be joined to water, electricity and gas: nine lines with no crossings. On a flat sheet it is
impossible: the graph K3,3 is not planar (proved with Euler's formula; Kuratowski's theorem). Any eight of the lines
can be drawn, but they close off regions so that the last house and the last station end up in different regions. On
a surface with a hole, such as a mug with a handle (a torus), the ninth line can pass over the handle and the puzzle
is solvable.
Sources: Wikipedia "Three utilities problem" (non-planarity of K3,3, solution on the torus / a mug); MathWorld
"Utility Graph".

Board in the x-y plane (z up), houses on the far row (y = 3), stations on the near row (y = -3).
Eight lines drawn without crossings (K3,3 minus the edge a1-b3), routes as waypoints.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["بيوت", "الماء", "الكهرباء", "الغاز", "بتسعة", "تتقاطع", "سهلة", "الأخير", "محبوسا", "مغلقة",
             "مستحيل", "القهوة", "المقبض", "السطح", "السيارة"]

PAPER = {"bg": "grad:fff7e6:ffe2b8", "clouds": False, "vignette": 0.2}
DARK = {"bg": "grad:1c1430:3e2c5e", "clouds": False, "vignette": 0.45}
CAFE = {"bg": "grad:ffd9b0:c98a5a", "clouds": False, "vignette": 0.3}
SKY = {"bg": "grad:8fd0ff:fff2d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

A = [(-3.0, 3.0), (0.0, 3.0), (3.0, 3.0)]          # houses
B = [(-3.0, -3.0), (0.0, -3.0), (3.0, -3.0)]       # stations: water, electricity, gas
STC = ("blue", "yellow", "orange")
ROUTES = [  # (house, station, waypoints) in drawing order
    (0, 0, [A[0], B[0]]),
    (1, 1, [A[1], B[1]]),
    (2, 2, [A[2], B[2]]),
    (0, 1, [A[0], B[1]]),
    (1, 2, [A[1], B[2]]),
    (1, 0, [A[1], (0.0, 4.5), (-4.5, 4.5), (-4.5, -3.0), B[0]]),
    (2, 1, [A[2], (4.5, 3.0), (4.5, -4.5), (0.0, -4.5), B[1]]),
    (2, 0, [A[2], (3.0, 6.0), (-6.0, 6.0), (-6.0, -6.0), (-3.0, -6.0), B[0]]),
]
LAST = [A[0], (-3.6, 3.9), (-3.9, 4.15)]           # the ninth line (house 1 to gas) runs into a closed wall


def house(name, loc, col):
    g = K.empty(name, loc)
    K.box(name + "_w", (0, 0, 0.45), (1.1, 1.0, 0.9), col, parent=g)
    K.poly_prism(name + "_r", [(-0.7, 0.9), (0.7, 0.9), (0.0, 1.55)], 1.1, "brick", parent=g)
    K.box(name + "_d", (0, -0.51, 0.3), (0.3, 0.03, 0.55), "wood_d", parent=g)
    return g


def station(name, loc, k):
    g = K.empty(name, loc)
    if k == 0:      # water: a tank on legs
        K.cyl(name + "_t", (0, 0, 1.0), 0.55, 0.7, "blue", parent=g, verts=20)
        for sx in (-1, 1):
            K.cyl_between(name + "_l%d" % sx, (0.35 * sx, 0, 0), (0.35 * sx, 0, 0.7), 0.06, "grey", parent=g)
    elif k == 1:    # electricity: a pylon
        K.cyl_between(name + "_p", (0, 0, 0), (0, 0, 1.6), 0.09, "grey", parent=g)
        K.box(name + "_x", (0, 0, 1.4), (1.1, 0.1, 0.1), "grey", parent=g)
        K.poly_prism(name + "_bolt", [(-0.1, 0.7), (0.25, 1.15), (0.02, 1.1), (0.15, 1.5), (-0.25, 1.0), (-0.02, 1.05)],
                     0.1, "yellow", loc=(0, -0.2, 0), parent=g)
    else:           # gas: a round tank
        K.sphere(name + "_s", (0, 0, 0.75), 0.6, "orange", parent=g)
        K.cyl(name + "_b", (0, 0, 0.1), 0.4, 0.2, "grey", parent=g, verts=16)
    return g


def path(name, pts, m, z=0.06, r=0.11):
    segs = [K.cyl_between(name + "_%d" % k, (p[0], p[1], z), (q[0], q[1], z), r, m, verts=8)
            for k, (p, q) in enumerate(zip(pts, pts[1:]))]
    for p in pts[1:-1]:
        segs.append(K.sphere(name + "_j%d" % len(segs), (p[0], p[1], z), r, m, seg=8, rings=5))
    return K.join(segs, name)


def board(S):
    K.box("paper", (0, 0, -0.05), (14.5, 14.5, 0.1), "white")
    K.box("table", (0, 0, -0.3), (40, 40, 0.4), "wood")
    S.houses = [house("h%d" % k, (A[k][0], A[k][1] + 0.6, 0), ("pink", "lime", "n2")[k]) for k in range(3)]
    S.stations = [station("s%d" % k, (B[k][0], B[k][1] - 0.6, 0), k) for k in range(3)]
    S.anchors.update({"h%d" % k: (A[k][0], A[k][1] + 0.6, 2.2) for k in range(3)})
    S.anchors.update({"s%d" % k: (B[k][0], B[k][1] - 0.6, 2.2) for k in range(3)})
    S.anchors.update(board=(0, 0, 3.0))


def lines(S):
    S.lines = [path("ln%d" % k, pts, STC[st]) for k, (h, st, pts) in enumerate(ROUTES)]
    S.last = path("last", LAST, "red", z=0.08)


def _q(*a):
    """run the calls of a one-line anim and return no dyn dict."""
    return None


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        board(S)
        lines(S)

    def top(u, d=24.0):
        K.cam_orbit((0, -0.3, 0.0), d - 1.0 * u, 0, 66, 30)

    # ---------------- three houses, three stations ----------------
    def a0(S, u, lt, t):
        for o in S.lines + [S.last]:
            K.hide(o, True)
        for k, h in enumerate(S.houses):
            h.scale = (K.back_out(K.seg(t, 0.1 + 0.2 * k, 0.5 + 0.2 * k)),) * 3
        for k, s in enumerate(S.stations):
            tk = (T.w(1, 3), T.w(1, 4), T.w(1, 5))[k]
            s.scale = (K.back_out(K.seg(t, tk, tk + 0.4)),) * 3
        top(u)
    add(0.0, b0, a0, "meet", PAPER)
    add(T.l0(5), b0, lambda S, u, lt, t: _q([K.hide(o, True) for o in S.lines + [S.last]], top(u)), "pause", DARK)

    # ---------------- the lines go in one by one; the ninth is shut in ----------------
    def a6(S, u, lt, t):
        n = len(S.lines)
        t0, t1 = T.l0(6), T.w(7, 2)
        for k, o in enumerate(S.lines):
            K.hide(o, t < t0 + (t1 - t0) * k / n)
        K.hide(S.last, t < T.w(7, 4))
        top(u, 24.5)
    add(T.l0(6), b0, a6, "draw", PAPER)

    # ---------------- proved impossible on paper ----------------
    def a10(S, u, lt, t):
        K.hide(S.last, False)
        K.cam_orbit((0, -0.3, 0.0), 25.0 - 1.5 * u, -8 + 16 * u, 60, 30)
    add(T.l0(10), b0, a10, "proof", PAPER)

    # ---------------- on a coffee cup with a handle, the ninth line goes over the handle ----------------
    def b11(S):
        K.box("table", (0, 0, -0.2), (40, 40, 0.4), "wood")
        R, H = 3.0, 6.0
        K.shell("cup", R, R, H, 0.25, "white", loc=(0, 0, 0), cap="bottom", seg=40)
        K.torus("handle", (R + 0.9, 0, H / 2), 1.6, 0.35, "white", rot=(math.pi / 2, 0, 0), seg=32, rseg=10)
        S.coffee = K.cyl("coffee", (0, 0, H - 0.6), R - 0.3, 0.1, "wood_d", verts=40)

        def on_cup(p, lift=0.06):
            a = p[0] / 3.4
            return ((R + lift) * math.sin(a), -(R + lift) * math.cos(a), H / 2 + p[1] * 0.42)
        S.dots = []
        for k, p in enumerate(A + B):
            S.dots.append(K.sphere("dot%d" % k, on_cup(p, 0.12), 0.26, ("pink", "lime", "n2", "blue", "yellow", "orange")[k],
                                   seg=12, rings=8))
        S.cl = []
        for k, (h, st, pts) in enumerate(ROUTES):
            fine = []
            for p, q in zip(pts, pts[1:]):
                for j in range(6):
                    fine.append((p[0] + (q[0] - p[0]) * j / 6, p[1] + (q[1] - p[1]) * j / 6))
            fine.append(pts[-1])
            segs = [K.cyl_between("cl%d_%d" % (k, j), on_cup(a), on_cup(b), 0.07, STC[st], verts=6)
                    for j, (a, b) in enumerate(zip(fine, fine[1:]))]
            S.cl.append(K.join(segs, "cl%d" % k))
        # the ninth line: from house 1 around the back to the top of the handle, along it, down to the gas tank
        a1, b3 = on_cup(A[0]), on_cup(B[2])
        top_h, bot_h = (R + 0.2, 0, H / 2 + 1.55), (R + 0.2, 0, H / 2 - 1.55)
        pts = [a1]
        for j in range(1, 9):
            ang = -0.88 - (math.pi - 0.88 + math.pi / 2) * j / 8      # around the back of the cup
            pts.append(((R + 0.06) * math.sin(ang), -(R + 0.06) * math.cos(ang), H / 2 + 1.26 + 0.3 * j / 8))
        pts.append(top_h)
        for j in range(1, 12):
            ph = math.pi / 2 - math.pi * j / 12
            pts.append((R + 0.9 + 1.95 * math.cos(ph), 0.0, H / 2 + 1.95 * math.sin(ph)))
        pts += [bot_h, b3]
        S.ninth = K.join([K.cyl_between("n9_%d" % j, p, q, 0.09, "red", verts=6) for j, (p, q) in
                          enumerate(zip(pts, pts[1:]))], "ninth")
        S.anchors.update(cup=(0, 0, H + 1.0), handle=(R + 2.6, 0, H / 2 + 2.0))

    def a11(S, u, lt, t):
        K.hide(S.ninth, t < T.l0(12))
        K.cam_orbit((0.8, 0, 2.6), 17.0 - 1.0 * u, -10 + 28 * K.ease(K.seg(t, T.l0(12), T.l1(12))) - 6 * u, 14, 30)
    add(T.l0(11), b11, a11, "cup", CAFE)

    # ---------------- teaser: a hand lifting a car with a jack (FS-H061) ----------------
    def bt(S):
        import ep_h061 as J
        J.garage(S)

    def at(S, u, lt, t):
        K.cam_orbit((0.0, -0.5, 1.0), 13.0 - 1.0 * u, -40 + 10 * u, 12, 30)
    add(T.w(14, 2), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="ثلاثة بيوت", x=0.5, y=0.1, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="الماء", anchor="s0", dy=60, size=80, bg=B)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="الكهرباء", anchor="s1", dy=130, size=80, bg=Y_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="الغاز", anchor="s2", dy=60, size=80, bg=(255, 170, 90))
    add(type="card", t0=T.w(2, 6), t1=T.l1(2) + 0.1, text="البيوت الثلاثة", x=0.5, y=0.1, size=100, bg=W_)
    add(type="card", t0=T.w(3, 0), t1=T.l1(3) + 0.1, text="بتسعة خطوط", x=0.5, y=0.1, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(4) + 0.1, text="لا تتقاطع أبدا", x=0.5, y=0.19, size=100, bg=R)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="سهلة", x=0.5, y=0.1, size=115, bg=G_)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="محبوسا", x=0.5, y=0.1, size=115, bg=R)
    add(type="emoji", t0=T.w(7, 6), t1=T.l1(7) + 0.1, code="274c", x=0.5, y=0.19, size=110)
    add(type="card", t0=T.w(8, 5), t1=T.l1(9) + 0.1, text="حدود المناطق", x=0.5, y=0.1, size=105, bg=W_)
    add(type="card", t0=T.w(10, 7), t1=T.l1(10) + 0.1, text="مستحيل", x=0.5, y=0.1, size=120, bg=R)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="فنجان القهوة", x=0.5, y=0.1, size=105, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="فوق المقبض", anchor="handle", dy=-40, size=100, bg=G_)
    add(type="card", t0=T.w(13, 0), t1=T.l1(13) + 0.1, text="شكل السطح", x=0.5, y=0.1, size=110, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="ترفع يدك وحدها السيارة", x=0.5, y=0.14, size=88, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("pop", 0.3), ("pop", 0.5), ("pop", T.w(1, 3)), ("pop", T.w(1, 4)), ("pop", T.w(1, 5)),
            ("pop", T.w(3, 0)), ("sting", T.l0(5)), ("whoosh", T.l0(6), -10), ("buzz", T.w(7, 6)),
            ("pop", T.w(8, 5)), ("stamp", T.w(10, 7)), ("pop", T.w(11, 2)), ("whoosh", T.l0(12), -8),
            ("ding", T.w(12, 3)), ("ding", T.w(13, 0)), ("ding", T.l0(14)), ("pop", T.w(14, 2))]


def music_cues(T):
    return [(0.0, "Monkeys_Spinning_Monkeys.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before the mug; lift as the last line crosses the handle."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(11) - 0.5, T.l0(11)), ("lift", T.l0(12), T.l1(13))]
