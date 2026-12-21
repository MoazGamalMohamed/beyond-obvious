"""FS-Q064 «لغز الدودة والحبل المطاطي» — the ant (here: worm) on a rubber rope (Apr 25).

Puzzle check (classic "ant on a rubber rope", Wikipedia; Martin Gardner): a rope 100 m long; a worm crawls 1 cm
each second from one end; after every second the rope is stretched evenly by another 100 m. Because the stretch is
even, the worm is carried forward with the part of the rope behind it, so the FRACTION of the rope already covered
never shrinks; in second n the worm adds (1 cm)/(100 m x n) of the rope. Those additions form the harmonic
series (1 + 1/2 + 1/3 + ...) / 10000, which grows without limit, so the worm does reach the far end, after about
e^10000 seconds (a number with over four thousand digits): far longer than the age of the universe
(about 4 x 10^17 s).

Rope along +x; one unit = 1 m in the near shots (the rope is drawn at a shorter visual length).
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["الدودة", "مئة", "سنتيمترا", "مستحيل", "يحمل", "تزيد", "الزيادات", "يقف", "النهاية", "الكون",
             "يجمدون", "النفق", "تقل"]

FIELD = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
LAB = {"bg": "grad:ffb36b:fff0c8", "clouds": False, "vignette": 0.25}
SPACE = {"bg": "grad:02030a:1a1440", "clouds": False, "vignette": 0.5}
ICE = {"bg": "grad:9ad8ff:eefaff", "clouds": False, "vignette": 0.25}

NDOT = 10


def worm(S, name="wm", n=6, s=1.6):
    S.wseg = [K.sphere("%s%d" % (name, k), (0, 0, 0), 0.16 * s * (1.0 if k else 1.15), "pink", seg=12, rings=8)
              for k in range(n)]
    S.weyes = [K.sphere("%s_e%d" % (name, k), (0, 0, 0), 0.05 * s, "black", seg=8, rings=6) for k in range(2)]


def place_worm(S, x, z, t, s=1.6, y=0.0):
    """head at x, body trailing toward -x, a small crawl wave; eyes on the head facing the camera (-y)."""
    for k, w in enumerate(S.wseg):
        w.location = (x - 0.26 * s * k, y, z + 0.06 * s * max(0.0, math.sin(t * 8 - 0.9 * k)))
    h = S.wseg[0].location
    for k, e in enumerate(S.weyes):
        e.location = (h.x + (0.07 if k else -0.03) * s, y - 0.15 * s, h.z + 0.07 * s)


def field(S):
    K.box("grass", (0, 0, -0.05), (400, 400, 0.1), "green")


def rope(S, x0, length, z=0.6):
    """a red rubber band from x0 to x0 + length, with evenly spaced white marks that spread when it stretches."""
    S.rope = K.cyl("rope", (0, 0, z), 0.16, 1.0, "red", rot=(0, math.pi / 2, 0), verts=12)
    S.marks = [K.cyl("mk%d" % k, (0, 0, 0), 0.18, 0.12, "white", rot=(0, math.pi / 2, 0), verts=12)
               for k in range(NDOT + 1)]
    S.post0 = K.cyl("post0", (x0 - 0.25, 0, 0.6), 0.25, 1.2, "wood_d", verts=12)
    S.post1 = K.cyl("post1", (x0 + length + 0.25, 0, 0.6), 0.25, 1.2, "wood_d", verts=12)
    S.rz = z
    set_rope(S, x0, length)


def set_rope(S, x0, length):
    S.rope.scale.z = length
    S.rope.location = (x0 + length / 2, 0, S.rz)
    for k, m in enumerate(S.marks):
        m.location = (x0 + length * k / NDOT, 0, S.rz)
    S.post1.location.x = x0 + length + 0.25


def set_bar(o, length, z=0.6):
    o.scale.z = max(0.01, length)
    o.location = (length / 2, 0, z)


def cam_top(x_mid, span, lens=30):
    """straight down, rope (+x) running bottom-to-top of the portrait frame; span = metres of rope to fit."""
    import bpy
    cam = bpy.context.scene.camera
    cam.location = (x_mid, 0.0, 1.45 * span + 3.0)
    cam.rotation_euler = (0.0, 0.0, -math.pi / 2)
    cam.data.lens = lens


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the worm sets off along a 100 m rubber rope ----------------
    def b0(S):
        field(S)
        rope(S, 0.0, 10.0)
        worm(S)
        S.anchors.update(start=(0.5, 0, 1.6), far=(10.0, 0, 1.8), mid=(5.0, 0, 1.6))

    def a0(S, u, lt, t):
        L_ = 10.0 * (1 + 1.5 * K.ease(K.seg(t, T.w(3, 4), T.l1(3))))
        set_rope(S, 0.0, L_)
        frac = 0.03 * K.seg(t, T.l0(2), T.l1(4))
        place_worm(S, 0.45 + frac * L_, S.rz + 0.2, t)
        if t < T.l0(1):
            K.cam_look((-1.2, -2.6, 1.3), (0.8, 0, 0.8), 30)
        else:
            cam_top(L_ / 2, L_ + 2.0)
    add(0.0, b0, a0, "start", FIELD)
    add(T.l0(5), b0, lambda S, u, lt, t: [set_rope(S, 0.0, 25.0), place_worm(S, 1.2, S.rz + 0.2, t),
                                          cam_top(12.5, 27.0)] and None, "pause", DARK)

    # ---------------- people say: impossible, the rope runs away ----------------
    def a1(S, u, lt, t):
        L_ = 25.0 + 60.0 * K.ease(K.seg(t, T.l0(6), T.l1(7)))
        set_rope(S, 0.0, L_)
        place_worm(S, 0.45 + 0.03 * L_, S.rz + 0.2, t)
        cam_top(L_ / 2, L_ + 2.0)
    add(T.l0(6), b0, a1, "runaway", FIELD)

    # ---------------- but the stretch carries the worm forward (marks spread, the worm keeps its share) ----
    def a2(S, u, lt, t):
        p = K.ease(K.seg(t, T.w(8, 2), T.l1(8)))
        L_ = 10.0 * (1 + 1.0 * p)
        set_rope(S, 0.0, L_)
        place_worm(S, 0.2 * L_ + 0.45, S.rz + 0.2, t)
        S.anchors.update(wm=(0.2 * L_, 0, 1.4))
        cam_top(10.0, 22.0)
    add(T.l0(8), b0, a2, "carry", FIELD)

    # ---------------- the share never shrinks; it grows every second ----------------
    def a3(S, u, lt, t):
        L_ = 12.0
        set_rope(S, 0.0, L_)
        f = 0.2 + 0.12 * K.ease(K.seg(t, T.l0(10), T.l1(10)))
        place_worm(S, f * L_ + 0.45, S.rz + 0.2, t)
        set_bar(S.cover, f * L_)
        cam_top(L_ / 2, L_ + 2.0)

    def b3(S):
        b0(S)
        S.cover = K.cyl("cover", (0.5, 0, 0.6), 0.22, 1.0, "yellow", rot=(0, math.pi / 2, 0), verts=12)
    add(T.l0(9), b3, a3, "share", FIELD)

    # ---------------- the sum of the small additions keeps growing: a tower of 1, 1/2, 1/3 ... ----------------
    def b4(S):
        K.box("floor", (0, 0, -0.05), (100, 100, 0.1), "cream")
        S.blocks = []
        z = 0.0
        for n in range(1, 61):
            h = 2.2 / n
            S.blocks.append((K.box("blk%d" % n, (0, 0, z + h / 2), (2.0, 2.0, h * 0.94),
                                   ("orange", "yellow", "lime", "teal", "pink")[n % 5]), z + h))
            z += h
        S.anchors.update(tower=(0, 0, 3.0))

    def a4(S, u, lt, t):
        shown = 1 + int(59 * K.ease(K.seg(t, T.l0(11), T.l1(11))))
        top = 0.0
        for n, (b, zt) in enumerate(S.blocks, start=1):
            K.hide(b, n > shown)
            if n <= shown:
                top = zt
        S.anchors["tower"] = (0, 0, top + 1.0)
        K.cam_look((0.0, -16.0, 3.0 + 0.6 * top), (0, 0, 0.5 + 0.5 * top), 28)
    add(T.l0(11), b4, a4, "tower", LAB)

    # ---------------- the worm arrives ----------------
    def a5(S, u, lt, t):
        L_ = 12.0
        set_rope(S, 0.0, L_)
        f = 0.6 + 0.4 * K.ease(K.seg(t, T.l0(12), T.l1(12) - 0.3))
        place_worm(S, min(f * L_, L_ - 0.2), S.rz + 0.2, t)
        cam_top(L_ / 2, L_ + 2.0)
    add(T.l0(12), b0, a5, "arrive", FIELD)

    # ---------------- ... after far longer than the age of the universe ----------------
    def b6(S):
        import random
        r = random.Random(4)
        for k in range(60):
            K.sphere("st%d" % k, (r.uniform(-40, 40), r.uniform(20, 60), r.uniform(-25, 35)), r.uniform(0.08, 0.22),
                     "white", seg=6, rings=4)
        K.sphere("planet", (6, 12, 4), 2.5, "blue")
        K.torus("ring", (6, 12, 4), 3.6, 0.15, "gold", rot=(1.2, 0.3, 0))
        K.sphere("sun", (-10, 30, 10), 5.0, "yellow")
        worm(S, s=1.2)
        S.anchors.update(wm=(0, 0, 1.6))

    def a6(S, u, lt, t):
        place_worm(S, 0.6, 0.0, t, s=1.2)
        K.cam_look((0.5 - 1.0 * u, -4.0 - 6.0 * u, 0.8 + 1.0 * u), (0.0, 4.0 * u, 0.2), 30)
    add(T.l0(13), b6, a6, "universe", SPACE)

    # ---------------- teaser: a tunnel ringed with ice ----------------
    def b7(S):
        K.box("soil", (0, 6, 0), (30, 12, 20), "clay")
        K.shell("ice", 4.2, 4.2, 12.0, 1.6, "white", loc=(0, -0.5, 0), rot=(-math.pi / 2, 0, 0), seg=40)
        K.shell("bore", 2.6, 2.6, 12.0, 0.2, "conc_d", loc=(0, -0.45, 0), rot=(-math.pi / 2, 0, 0), seg=40)
        for k in range(16):
            a = 2 * math.pi * k / 16
            K.cyl_between("fp%d" % k, (3.4 * math.cos(a), -0.6, 3.4 * math.sin(a)),
                          (3.4 * math.cos(a), 11.5, 3.4 * math.sin(a)), 0.14, "n2", verts=8)

    def a7(S, u, lt, t):
        K.cam_look((1.5 - 1.0 * u, -24.0 + 3.0 * u, 1.0), (0, 5.0, 0.0), 24)
    add(T.w(14, 3), b7, a7, "teaser", ICE)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="حبل المطاط", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="مئة متر", anchor="mid", dy=-60, size=110, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="سنتيمترا", anchor="start", dy=-60, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 7), t1=T.l1(3) + 0.1, text="مئة متر", anchor="far", dy=-60, size=110, bg=R)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="هل تصل الدودة؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(7) + 0.1, text="مستحيل", x=0.5, y=0.13, size=130, bg=R)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="يحمل الدودة", anchor="wm", dy=-60, size=105, bg=G_)
    add(type="card", t0=T.w(9, 4), t1=T.l1(10) + 0.1, text="لا تقل أبدا", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="تزيد", x=0.5, y=0.22, size=110, bg=G_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="يكبر ولا يقف", anchor="tower", dy=-40, size=100,
        bg=W_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="تصل!", x=0.5, y=0.13, size=140, bg=G_)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="2705", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="أطول من عمر الكون", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 3), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="يجمدون الأرض", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.2), ("pop", T.w(1, 2)), ("tick", T.w(2, 2)), ("boing", T.w(3, 7), -6), ("sting", T.l0(5)),
            ("groan", T.w(6, 3), -10), ("whoosh", T.l0(7), -8), ("riser", T.w(8, 2), -10), ("ding", T.w(9, 4)),
            ("pop", T.l0(10)), ("tick", T.l0(11), -6), ("tick", T.w(11, 2), -6), ("ding", T.w(12, 1)),
            ("whoosh", T.l0(13), -8), ("ding", T.l0(14)), ("whoosh", T.w(14, 3), -6)]


def music_cues(T):
    return [(0.0, "Sneaky_Snitch.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while you think and while «impossible» sinks in; dead stop before «but the rope
    carries the worm»; lift when it arrives."""
    return [("muffle", T.l0(5), T.l1(7)), ("cut", T.l0(8) - 0.5, T.l0(8)), ("lift", T.l0(12), T.l1(12))]
