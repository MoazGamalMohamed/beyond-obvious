"""FS-Q065 «لغز الإبر والنسبة التقريبية» — Buffon's needle (Apr 27).

Fact check (Dec 21 2026): Georges-Louis Leclerc, Comte de Buffon, posed the problem in 1733 and solved it in 1777
(Wikipedia "Buffon's needle problem"; MathWorld "Buffon's Needle Problem"). A needle of length l dropped at random on
a floor of parallel lines a distance t >= l apart crosses a line with probability 2 l / (pi t); for l = t that is
2 / pi, about 0.64, roughly two needles out of three. So pi ~ 2 x (needles dropped) / (needles crossing). The pi
comes from the needle's angle, which is spread evenly over all directions (a full turn of a circle).

Floor planks run along x; the lines between planks are at y = k * W. Needle length = W. Every needle drawn here is
placed by a fixed pseudo-random generator and coloured by the exact crossing test, so the counts on screen are
real outcomes of the experiment.
"""
import math
import random

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["الإبر", "الإبرة", "اللوح", "ستين", "اتجاه", "التقريبية", "الدائرة", "اثنين", "اقسم", "أكثر",
             "بوفون", "الإشارة"]

WOODL = {"bg": "grad:7a4a2a:f2d2a0", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
STUDY = {"bg": "grad:3a2a5a:c9a6e6", "clouds": False, "vignette": 0.3}
STREET = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}

W = 1.5            # plank width = gap between lines = needle length
NROW = 10          # planks: y from -NROW/2*W to +NROW/2*W
XS = 5.0           # half length of the floor patch where needles land


def drops(n, seed):
    """n needles: (x, y, angle) uniformly at random on the patch, and whether each crosses a line."""
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y, a = r.uniform(-XS + 1, XS - 1), r.uniform(-NROW / 2 * W + 0.8, NROW / 2 * W - 0.8), r.uniform(0, math.pi)
        d = abs(y - W * round(y / W))                      # distance to the nearest line
        out.append((x, y, a, d <= (W / 2) * math.sin(a)))
    return out


def floor(S):
    for k in range(NROW):
        y = -NROW / 2 * W + W * (k + 0.5)
        K.box("plank%d" % k, (0, y, -0.1), (2 * XS + 2, W - 0.06, 0.2), ("wood", "camel")[k % 2])
    K.box("under", (0, 0, -0.25), (2 * XS + 2.4, NROW * W + 0.4, 0.1), "ink")
    S.anchors.update(floor=(0, NROW / 2 * W, 0.5), line=(0, 0, 0.6))


def needle(name, x, y, a, m="steel", z=0.06):
    return K.cyl(name, (x, y, z), 0.045, W, m, rot=(0, math.pi / 2, a), verts=6)


def cam_top(h=21.0, lens=28):
    """straight down on the floor: lines run across the portrait frame, every needle in view."""
    import bpy
    cam = bpy.context.scene.camera
    cam.location = (0.0, 0.0, h)
    cam.rotation_euler = (0.0, 0.0, 0.0)
    cam.data.lens = lens


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    D = drops(40, 7)

    # ---------------- a floor of equal planks; a needle as long as a plank is wide ----------------
    def b0(S):
        floor(S)
        S.one = needle("one", 0.0, 0.75, math.pi / 2)
        S.anchors.update(one=(0.0, 0.75, 0.8))

    def a0(S, u, lt, t):
        K.hide(S.one, t < T.l0(1))
        S.one.location.z = 0.06 + 2.0 * (1 - K.ease(K.seg(t, T.l0(1), T.w(1, 3))))
        K.cam_look((0.0, -9.0 + 2.0 * u, 7.5 - 2.0 * u), (0, 0, 0), 28)
    add(0.0, b0, a0, "floor", WOODL)

    # ---------------- drop them anywhere: 40 needles fall ----------------
    def b1(S):
        floor(S)
        S.nd = [needle("nd%d" % k, x, y, a) for k, (x, y, a, c) in enumerate(D)]
        S.anchors.update(top=(0, 3.0, 2.0))

    def fall(S, t, t0, t1):
        for k, (o, (x, y, a, c)) in enumerate(zip(S.nd, D)):
            tk = t0 + (t1 - t0) * k / len(D)
            f = K.seg(t, tk, tk + 0.45)
            K.hide(o, f <= 0)
            o.location = (x, y, 0.06 + 6.0 * (1 - K.ease_in(f)) ** 1.0 * (1 - f))
            o.rotation_euler = (0, math.pi / 2, a + 3.0 * (1 - f))

    def a1(S, u, lt, t):
        fall(S, t, T.l0(2), T.l1(2))
        cam_top()
    add(T.l0(2), b1, a1, "drop", WOODL)

    def ask(S, u, lt, t):
        fall(S, t, -10, -9)
        cam_top()
    add(T.l0(3), b1, ask, "ask", WOODL)
    add(T.l0(4), b1, ask, "pause", DARK)

    # ---------------- the needles that cross a line light up: about two in three ----------------
    def a2(S, u, lt, t):
        fall(S, t, -10, -9)
        for k, (o, (x, y, a, c)) in enumerate(zip(S.nd, D)):
            on = c and t >= T.w(5, 1) + 0.04 * k
            o.active_material = K.mat("red" if on else ("steel" if c else "grey"))
            o.location.z = 0.06 + (0.12 if on else 0.0)
        cam_top()
    add(T.l0(5), b1, a2, "cross", WOODL)

    # ---------------- why pi: the needle can point in every direction of a circle ----------------
    def b3(S):
        floor(S)
        S.spin = needle("spin", 0.0, 0.0, 0.0, "red", z=0.2)
        S.circle = K.torus("circle", (0, 0, 0.12), W / 2, 0.035, "yellow", seg=64, rseg=6)
        S.anchors.update(circ=(0, W / 2, 0.8))

    def a3(S, u, lt, t):
        S.spin.rotation_euler = (0, math.pi / 2, 2.5 * t)
        g = K.ease(K.seg(t, T.l0(7), T.w(7, 4)))
        S.circle.scale = (max(0.01, g), max(0.01, g), 1)
        K.hide(S.circle, g < 0.02)
        K.cam_look((0.0, -3.5, 4.0), (0, 0, 0), 30)
    add(T.l0(6), b3, a3, "angle", WOODL)

    # ---------------- the recipe: count, double, divide ----------------
    def b4(S):
        b1(S)
        S.bad = [o for o, d in zip(S.nd, D) if not d[3]]

    def a4(S, u, lt, t):
        fall(S, t, -10, -9)
        for o, (x, y, a, c) in zip(S.nd, D):
            o.active_material = K.mat("red" if c else "steel")
            o.location.z = 0.06 + ((0.4 + 0.2 * math.sin(t * 6 + x)) if (c and t >= T.w(10, 5)) else 0.0)
        cam_top()
    add(T.l0(9), b4, a4, "count", WOODL)

    # ---------------- more throws, closer: 400 needles ----------------
    def b5(S):
        floor(S)
        S.many = drops(400, 11)
        S.mo = [needle("mn%d" % k, x, y, a, "red" if c else "steel") for k, (x, y, a, c) in enumerate(S.many)]

    def a5(S, u, lt, t):
        n = int(40 + 360 * K.ease(K.seg(t, T.l0(12), T.l1(12))))
        for k, o in enumerate(S.mo):
            K.hide(o, k >= n)
        cam_top()
    add(T.l0(12), b5, a5, "many", WOODL)

    # ---------------- Buffon at his desk ----------------
    def b6(S):
        K.box("floor", (0, 0, -0.05), (40, 40, 0.1), "wood_d")
        K.box("desk", (0.6, 0.6, 1.0), (3.6, 1.8, 0.15), "wood")
        for sx in (-1, 1):
            K.box("dl%d" % (sx > 0), (0.6 + 1.6 * sx, 0.6, 0.48), (0.15, 1.5, 0.95), "wood")
        K.box("paper", (0.8, 0.5, 1.1), (1.2, 0.9, 0.02), "cream")
        S.b = K.Bean("buffon", (-1.4, -0.6, 0.0), body="purple", h=1.3, hair="white", rot=math.radians(-25))
        S.anchors.update(buffon=(-1.4, -0.6, 3.1))

    def a6(S, u, lt, t):
        S.b.pose(t, talk=0.5, arms_fwd=(0.7, 0.0), brow=0.4)
        K.cam_look((-0.4 + 0.6 * u, -10.5, 3.0), (0.0, 0.3, 1.8), 28)
    add(T.l0(13), b6, a6, "buffon", STUDY)

    # ---------------- teaser: a car waits at a red light ----------------
    def b7(S):
        K.box("road", (0, 0, -0.05), (100, 100, 0.1), "asphalt")
        for k in range(6):
            K.box("lane%d" % k, (0, -14 + 5 * k, 0.01), (0.2, 2.5, 0.02), "white")
        K.box("stop", (0, 5.0, 0.01), (6.0, 0.4, 0.02), "white")
        K.cyl("pole", (3.6, 6.0, 2.5), 0.15, 5.0, "dark", verts=10)
        K.box("head", (3.6, 6.0, 5.6), (0.8, 0.6, 2.2), "dark")
        for k, c in enumerate(("red", "yellow", "green")):
            K.sphere("lamp%d" % k, (3.6, 5.68, 6.3 - 0.7 * k), 0.24, c if k == 0 else "grey")
        car = K.empty("car", (1.3, 2.4, 0))
        K.box("car_b", (0, 0, 0.6), (1.8, 3.6, 0.8), "blue", parent=car, bevel=0.15)
        K.box("car_t", (0, 0.2, 1.25), (1.6, 1.8, 0.6), "glass", parent=car, bevel=0.1)
        for sx in (-1, 1):
            for sy in (-1, 1):
                K.cyl("wh%d%d" % (sx > 0, sy > 0), (0.95 * sx, 1.1 * sy, 0.35), 0.35, 0.25, "ink", parent=car,
                      rot=(0, math.pi / 2, 0), verts=14)

    def a7(S, u, lt, t):
        K.cam_look((-4.0, -9.0, 3.4), (1.8, 4.0, 2.4), 28)
    add(T.w(14, 5), b7, a7, "teaser", STREET)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="ألواحها متساوية العرض", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="طول الإبرة عرض اللوح", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="كيفما اتفق", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="كم منها يقطع الخطوط؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="أكثر من 60 في المئة", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="كل اتجاه", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(8) + 0.1, text="النسبة التقريبية", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="محيط الدائرة", anchor="circ", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.l0(9), t1=T.w(9, 3), text="عد الإبر", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="في اثنين", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="على عدد الإبر التي قطعت", x=0.5, y=0.13, size=82,
        bg=R)
    add(type="card", t0=T.l0(11), t1=T.l1(11) + 0.1, text="النسبة التقريبية", x=0.5, y=0.13, size=110, bg=G_)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="2705", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="اقتربت أكثر", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.1, text="بوفون", anchor="buffon", dy=-40, size=115, bg=W_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 5), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 6), t1=T.l1(14) + 0.6, text="كيف تعرف الإشارة؟", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.2, -6), ("pop", T.w(1, 3)), ("coins", T.l0(2), -10), ("tick", T.l0(3)), ("sting", T.l0(4)),
            ("ding", T.w(5, 1)), ("whoosh", T.l0(6), -10), ("riser", T.l0(7), -10), ("ding", T.w(7, 4)),
            ("pop", T.l0(9)), ("pop", T.w(9, 3)), ("pop", T.l0(10)), ("ding", T.l0(11)), ("coins", T.l0(12), -10),
            ("stamp", T.w(13, 4)), ("ding", T.l0(14)), ("whoosh", T.w(14, 5), -6)]


def music_cues(T):
    return [(0.0, "Investigations.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while you think; dead stop before the answer; lift when pi appears."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(11), T.l1(12))]
