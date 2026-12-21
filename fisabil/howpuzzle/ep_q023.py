"""FS-Q023 «لغز الصناديق والأسماء الخاطئة» — three boxes labelled apples, oranges, mixed; every label is wrong.
You may draw one fruit from one box. Which box tells you everything?

Draw from "mixed": its label is wrong, so it holds one kind only. If an apple comes out it is the apple box. The box
labelled "oranges" cannot hold oranges and the apples are taken, so it is the mixed box; the last one (labelled
"apples") is the orange box. Drawing from "apples" fails: an orange could come from the orange box or the mixed box.
Contents used here: A (label apples) = oranges, B (label oranges) = mixed, C (label mixed) = apples.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثة", "التفاح", "البرتقال", "خليط", "خاطئة", "ثمرة", "الحقيقة", "الخليط", "تفاحة", "الأخير",
             "الواحدة", "معلومة", "الجسر"]

ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
XS = (-2.3, 0.0, 2.3)
CONTENT = ("orange", "mix", "apple")
WH = 1.15


def crate(name, loc, kind):
    g = K.empty(name, loc)
    walls = [K.box(name + "_b", (0, 0, 0.08), (1.9, 1.5, 0.16), "wood", parent=g)]
    for sx, sy, w, d in ((-0.91, 0, 0.08, 1.5), (0.91, 0, 0.08, 1.5), (0, -0.71, 1.9, 0.08), (0, 0.71, 1.9, 0.08)):
        walls.append(K.box(name + "_w%d" % len(walls), (sx, sy, WH / 2), (w, d, WH), "wood", parent=g))
    for k in range(3):
        walls.append(K.box(name + "_sl%d" % k, (0, -0.76, 0.25 + 0.33 * k), (1.94, 0.04, 0.06), "wood_d", parent=g))
    K.join(walls, name + "_crate")
    k = 0
    for ix in range(4):
        for iy in range(3):
            if kind == "mix":
                m = "red" if (ix + iy) % 2 else "orange"
            else:
                m = "red" if kind == "apple" else "orange"
            K.sphere("%s_f%d" % (name, k), (-0.6 + 0.4 * ix, -0.38 + 0.38 * iy, WH - 0.32 + 0.03 * ((ix * 7 + iy) % 3)),
                     0.2, m, parent=g, seg=14, rings=10)
            k += 1
    hinge = K.empty(name + "_hinge", (0, 0.76, WH), g)
    K.box(name + "_lid", (0, -0.76, 0.05), (2.0, 1.6, 0.1), "wood_d", parent=hinge)
    K.box(name + "_lidbar", (0, -0.76, 0.12), (0.3, 1.6, 0.06), "wood", parent=hinge)
    return g, hinge


def fruit(name, kind):
    o = K.sphere(name, (0, 0, 0), 0.32, "red" if kind == "apple" else "orange", seg=18, rings=12)
    if kind == "apple":
        K.cyl(name + "_stem", (0, 0, 0.36), 0.03, 0.16, "wood_d", parent=o, verts=6)
        K.sphere(name + "_leaf", (0.09, 0, 0.42), 0.08, "green", parent=o, scale=(1.4, 0.5, 0.7), seg=8, rings=6)
    return o


def table_scene(S):
    K.box("table", (0, 0, -0.2), (9.0, 5.0, 0.4), "wood_d")
    K.box("floor", (0, 0, -2.4), (40, 40, 0.2), "cream")
    K.box("wall", (0, 4.0, 2.0), (40, 0.3, 12), "teal")
    S.cr, S.lids = [], []
    for k, (x, kind) in enumerate(zip(XS, CONTENT)):
        c, h = crate("cr%d" % k, (x, 0, 0), kind)
        S.cr.append(c)
        S.lids.append(h)
    S.anchors.update(A=(XS[0], 0, WH + 0.9), B=(XS[1], 0, WH + 0.9), C=(XS[2], 0, WH + 0.9),
                     Alo=(XS[0], 0, -0.4), Blo=(XS[1], 0, -0.4), Clo=(XS[2], 0, -0.4))


def open_lid(h, f):
    h.rotation_euler = (-math.radians(115) * f, 0, 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the three closed boxes and the question ----------------
    def b0(S):
        table_scene(S)
        S.q = fruit("qfruit", "apple")

    def a0(S, u, lt, t):
        for h in S.lids:
            open_lid(h, 0.0)
        f = K.seg(t, T.l0(3), T.l1(3))
        S.q.location = (XS[1], 0, WH + 0.2 + 1.3 * math.sin(math.pi * f))
        K.hide(S.q, not (0 < f < 1))
        K.cam_orbit((0, 0, 0.6), 14.5 - 1.0 * u, -40 + 6 * u, 24, 28)
    add(0.0, b0, a0, "boxes", ROOM)

    # ---------------- the usual try: from 'apples' comes an orange ----------------
    def b1(S):
        table_scene(S)
        S.o = fruit("orange1", "orange")

    def a1(S, u, lt, t):
        for h in S.lids:
            open_lid(h, 0.0)
        open_lid(S.lids[0], 0.07 * K.ease(K.seg(t, T.l0(6), T.l0(6) + 0.6)))
        f = K.back_out(K.seg(t, T.w(7, 2), T.w(7, 2) + 0.7))
        S.o.location = (XS[0], -0.2, WH - 0.2 + 1.5 * f)
        K.hide(S.o, t < T.w(7, 2))
        K.cam_orbit((-0.6, 0, 0.6), 13.5, -38 + 4 * u, 26, 28)
    add(T.l0(6), b1, a1, "apples", ROOM)

    # ---------------- the solution: draw from 'mixed' ----------------
    def b2(S):
        table_scene(S)
        S.a = fruit("apple1", "apple")
        S.ring = K.torus("ring", (XS[2], 0, WH + 0.02), 1.15, 0.07, "lime", seg=32, rseg=6)

    def a2(S, u, lt, t):
        open_lid(S.lids[2], K.ease(K.seg(t, T.l0(8), T.l0(8) + 0.7)) * 0.3 + 0.7 * K.ease(K.seg(t, T.l0(10), T.l0(10) + 0.7)))
        open_lid(S.lids[1], K.ease(K.seg(t, T.l0(11), T.l0(11) + 0.7)))
        open_lid(S.lids[0], K.ease(K.seg(t, T.l0(12), T.l0(12) + 0.7)))
        f = K.back_out(K.seg(t, T.w(10, 1), T.w(10, 1) + 0.7))
        S.a.location = (XS[2], -0.2, WH - 0.2 + 1.6 * f)
        K.hide(S.a, t < T.w(10, 1))
        K.hide(S.ring, not (T.l0(8) <= t < T.l1(9)))
        if t < T.l0(11):
            K.cam_orbit((0.4, 0, 0.6), 13.5, -36 + 4 * u, 28, 28)
        elif t < T.l0(13):
            K.cam_orbit((0.0, 0, 0.6), 13.5, -36 + 4 * u, 32, 28)
        else:
            K.cam_orbit((0, 0, 0.6), 14.0, -34 + 6 * u, 36, 28)
    add(T.l0(8), b2, a2, "mixed", SOFT)

    # ---------------- teaser: the deck pushed over the valley ----------------
    def bt(S):
        from ep_h024 import bridge, set_deck
        bridge(S, masts=False)
        S.set_deck = set_deck

    def at(S, u, lt, t):
        xl, _ = S.set_deck(S, 0.45 + 0.08 * u)
        K.cam_orbit((xl - 3.0, 0, 20.0), 38.0, -56 + 8 * u, 20, 28)
    add(T.w(15, 4), bt, at, "teaser", {"bg": "grad:8fd3ff:fff1cc", "clouds": True, "sun": (0.4, -0.6, 0.7)})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="3 صناديق", x=0.5, y=0.12, size=120, fill=Y_)
    # the (wrong) labels, under each box, until the truth replaces them
    add(type="card", t0=T.w(1, 3), t1=T.l0(12), text="تفاح", anchor="Alo", dy=40, size=95, bg=W_)
    add(type="card", t0=T.w(1, 7), t1=T.l0(11), text="برتقال", anchor="Blo", dy=40, size=95, bg=W_)
    add(type="card", t0=T.w(1, 11), t1=T.l0(10) + 0.4, text="خليط", anchor="Clo", dy=40, size=95, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="كل الأسماء خاطئة", x=0.5, y=0.13, size=95, bg=R)
    add(type="emoji", t0=T.w(2, 2), t1=T.l1(2) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="ثمرة واحدة", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="أي صندوق؟", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="برتقال أم خليط؟", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="اسحب من الخليط", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="لا خليط فيه", anchor="C", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.l0(10) + 0.4, t1=T.l1(14) + 0.1, text="تفاح", anchor="Clo", dy=40, size=95, bg=G_)
    add(type="card", t0=T.l0(11), t1=T.l1(14) + 0.1, text="خليط", anchor="Blo", dy=40, size=95, bg=G_)
    add(type="card", t0=T.l0(12), t1=T.l1(14) + 0.1, text="برتقال", anchor="Alo", dy=40, size=95, bg=G_)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.1, text="الخطأ معلومة", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: الجسر فوق الوادي", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("pop", T.w(1, 3)), ("pop", T.w(1, 7)), ("pop", T.w(1, 11)), ("groan", T.w(2, 2), -8),
            ("whoosh", T.l0(3), -8), ("pop", T.w(4, 1)), ("stamp", T.l0(5)), ("pop", T.w(7, 2)),
            ("groan", T.w(7, 6), -10), ("ding", T.w(8, 4)), ("pop", T.w(10, 1)), ("ding", T.l0(10) + 0.4),
            ("ding", T.l0(11)), ("ding", T.l0(12)), ("ding", T.w(13, 2)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'the answer is to draw from mixed'; lift at the reveal."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(8) - 0.5, T.l0(8)), ("lift", T.l0(10), T.l1(12))]
