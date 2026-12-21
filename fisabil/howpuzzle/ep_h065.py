"""FS-H065 «كيف يحفرون النفق في أرض متجمدة» — artificial ground freezing (Apr 26).

Fact check (Dec 21 2026): in wet, loose ground (water-bearing sand, silt, soft clay) tunnellers drill rows of
freeze pipes around the future tunnel and circulate a chilled brine (calcium chloride solution, typically about
-25 to -35 degC) or liquid nitrogen through them. The pore water freezes into a cylinder of frozen soil around each
pipe; the cylinders grow until they merge into a continuous frozen wall that is watertight and strong enough to
hold the ground. The tunnel is dug inside it and lined with concrete while the freezing keeps running; then the
ground is allowed to thaw. Used for metro tunnels and cross-passages in many cities (e.g. Naples and Rome metro
stations, Boston Central Artery, Hong Kong) (Frontiers in Built Environment 2024, "artificial ground freezing";
Guida et al. 2025, Fori Imperiali station field trial, Rome; HK Drainage Services technical paper HATS).

Cross-section: the tunnel runs along +y; the camera looks at the cut face of the ground (plane y = 0) from -y.
1 unit = 1 m. Tunnel radius RT; 16 freeze pipes on a ring of radius RP.
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["جمدوا", "مبتلة", "رخوة", "انهارت", "الماء", "أنابيب", "الملح", "الصفر", "يتجمد", "الجليد",
             "يمنع", "يحمل", "بأمان", "بناء", "القطار", "الإبر"]

FACE = {"bg": "grad:9ad8ff:eefaff", "clouds": False, "vignette": 0.25}
MUD = {"bg": "grad:6a4a2a:d8b48a", "clouds": False, "vignette": 0.3}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
FROST = {"bg": "grad:1b3a6b:a9e4ff", "clouds": False, "vignette": 0.3}
CITY = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}
WOOD = {"bg": "grad:7a4a2a:f2d2a0", "clouds": False, "vignette": 0.25}

RT = 3.0       # tunnel radius
RP = 4.3       # freeze pipe ring
NP = 16
ZC = 0.0       # tunnel centre height (ground surface at z = 9)
DEPTH = 30.0   # length of the ground block along y


def ground(S, wet=True):
    """the ground block behind the cut face y = 0: top soil, a wet sand layer around the tunnel, clay below."""
    K.box("topsoil", (0, DEPTH / 2, 7.5), (40, DEPTH, 3.0), "clay")
    K.box("wetsand", (0, DEPTH / 2, -1.5), (40, DEPTH, 15.0), "wet" if wet else "sand_d")
    K.box("deepclay", (0, DEPTH / 2, -13.0), (40, DEPTH, 8.0), "clay")
    K.box("street", (0, DEPTH / 2, 9.05), (40, DEPTH, 0.1), "asphalt")
    S.anchors.update(soil=(-8.0, 0, 3.5), tunnel=(0, 0, ZC + RT + 0.6))


def pipes(S, flow=False):
    S.pipes = []
    for k in range(NP):
        a = 2 * math.pi * k / NP
        x, z = RP * math.cos(a), ZC + RP * math.sin(a)
        p = K.cyl("fp%d" % k, (x, DEPTH / 2 - 0.15, z), 0.16, DEPTH + 0.3, "steel", rot=(math.pi / 2, 0, 0), verts=12)
        S.pipes.append(p)
    S.anchors.update(pipe=(RP * math.cos(math.radians(45)), 0, ZC + RP * math.sin(math.radians(45)) + 0.8))


def ice(S):
    """one frozen column around every pipe (grows), plus the merged frozen ring (appears when they touch)."""
    S.cols = []
    for k in range(NP):
        a = 2 * math.pi * k / NP
        x, z = RP * math.cos(a), ZC + RP * math.sin(a)
        S.cols.append(K.cyl("ic%d" % k, (x, DEPTH / 2 - 0.1, z), 1.0, DEPTH + 0.2, "white", rot=(math.pi / 2, 0, 0),
                            verts=20))
    S.ring = K.shell("icering", RP + 1.0, RP + 1.0, DEPTH + 0.2, 2.0, "white", loc=(0, -0.1, ZC),
                     rot=(-math.pi / 2, 0, 0), seg=48)


def set_ice(S, r):
    """r = radius of each frozen column; the gap between neighbours on the ring closes at r ~ RP sin(pi/NP)."""
    for c in S.cols:
        c.scale = (max(0.01, r), max(0.01, r), 1.0)
        K.hide(c, r < 0.2)
    K.hide(S.ring, r < 1.0)


def hole(S, name="hole", m="dark", r=RT, y=-0.08):
    return K.cyl(name, (0, y + 0.02, ZC), r, 0.12, m, rot=(math.pi / 2, 0, 0), verts=40)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a tunnel inside a ring of frozen ground ----------------
    def b0(S):
        ground(S)
        pipes(S)
        ice(S)
        set_ice(S, 1.0)
        hole(S, "lining", "conc_d", RT + 0.02, y=-0.16)
        hole(S, "bore", "dark", RT - 0.4, y=-0.24)
        S.men = [K.Bean("wk%d" % k, (-1.0 + 2.0 * k, -0.6, ZC - RT + 0.5), body=("orange", "yellow")[k], h=0.9,
                        hat="helmet") for k in range(2)]

    def a0(S, u, lt, t):
        for k, m in enumerate(S.men):
            m.pose(t + k, arms=(1.2, 0.3) if k else (0.3, 1.2))
        K.cam_look((0.0, -22.0 + 4.0 * u, 1.0), (0, 0, 0.5), 26)
    add(0.0, b0, a0, "hook", FROST)

    # ---------------- wet, soft ground: digging makes it collapse and water rush in ----------------
    def b1(S):
        ground(S)
        S.hole = hole(S)
        S.water = hole(S, "water", "n2", RT - 0.05, y=-0.3)
        S.lumps = [K.rock("lump%d" % k, (math.cos(k) * 1.5, -0.5, ZC + 2.0), 0.6, "wet", seed=k) for k in range(6)]
        S.dig = K.Bean("dig", (-0.8, -0.8, ZC - RT + 0.3), body="orange", h=0.9, hat="helmet")

    def a1(S, u, lt, t):
        dug = K.ease(K.seg(t, T.l0(2), T.w(2, 2)))
        S.hole.scale = (dug, dug, 1)
        K.hide(S.hole, dug < 0.05)
        fall = K.seg(t, T.w(2, 3), T.w(2, 3) + 0.8)
        for k, l in enumerate(S.lumps):
            K.hide(l, fall <= 0)
            l.location = (math.cos(k * 1.7) * 1.6, -0.5, ZC + RT - 0.2 - (2.0 * RT - 0.8) * K.ease_in(fall) * (0.6 + 0.08 * k))
        w = K.ease(K.seg(t, T.w(2, 4), T.l1(2)))
        S.water.scale = (w, w, 1)
        K.hide(S.water, w < 0.05)
        S.dig.pose(t, arms=(1.3, 1.3) if t > T.w(2, 3) else (0.4, 0.4), brow=1.0 if t > T.w(2, 3) else 0.0,
                   mouth=0.6 if t > T.w(2, 3) else 0.0)
        K.hide(S.dig.root, t < T.l0(2))
        K.cam_look((0.0, -20.0, 2.0), (0, 0, 1.5), 26)
    add(T.l0(1), b1, a1, "collapse", MUD)

    def a2(S, u, lt, t):
        K.hide(S.hole, False)
        S.hole.scale = (1, 1, 1)
        for l in S.lumps:
            K.hide(l, True)
        K.hide(S.water, True)
        K.hide(S.dig.root, True)
        K.cam_look((0.0, -20.0 + 2 * u, 2.0), (0, 0, 1.5), 26)
    add(T.l0(3), b1, a2, "ask", DARK)

    # ---------------- pipes around the tunnel; cold brine flows in them ----------------
    def b3(S):
        ground(S)
        pipes(S)
        S.ghost = K.torus("plan", (0, -0.05, ZC), RT, 0.05, "white", rot=(math.pi / 2, 0, 0), seg=48, rseg=6)
        S.brine = [K.sphere("br%d" % k, (0, 0, 0), 0.12, "n2", seg=8, rings=6) for k in range(NP)]
        S.anchors.update(plan=(0, 0, ZC - RT - 0.8))

    def a3(S, u, lt, t):
        n = int(NP * K.seg(t, T.w(4, 1), T.l1(4))) + (NP if t >= T.l1(4) else 0)
        for k, p in enumerate(S.pipes):
            K.hide(p, k >= n)
            p.active_material = K.mat("n2" if t >= T.w(5, 2) else "steel")
        for k, d in enumerate(S.brine):
            a = 2 * math.pi * k / NP
            K.hide(d, t < T.w(5, 2))
            d.location = (RP * math.cos(a), -0.25, ZC + RP * math.sin(a))
            d.scale = (1, 1, 1) if int(t * 4 + k) % 2 else (0.6, 0.6, 0.6)
        K.cam_look((0.0, -19.0 + 2.0 * u, 1.5), (0, 0, 0.5), 26)
    add(T.l0(4), b3, a3, "pipes", FACE)

    # ---------------- far below zero: a thermometer ----------------
    def b4(S):
        b3(S)
        S.th = K.empty("thermo", (-6.5, -1.0, 0.0))
        K.cyl("th_tube", (0, 0, 2.0), 0.35, 6.0, "white", parent=S.th, verts=16)
        K.sphere("th_bulb", (0, 0, -1.2), 0.7, "n2", parent=S.th)
        S.th_col = K.cyl("th_col", (0, -0.2, 0.5), 0.2, 1.0, "n2", parent=S.th, verts=12)
        K.box("th_zero", (0, -0.36, 3.2), (1.1, 0.05, 0.1), "red", parent=S.th)
        S.anchors.update(zero=(-6.5, -1.0, 4.4))

    def a4(S, u, lt, t):
        a3(S, u, lt, t)
        h = 3.6 - 3.0 * K.ease(K.seg(t, T.l0(6), T.l1(6)))
        S.th_col.scale.z = max(0.05, h)
        S.th_col.location.z = -0.6 + h / 2
        K.cam_look((-2.6, -20.0, 1.5), (-2.6, 0, 0.8), 18)
    add(T.l0(6), b4, a4, "cold", FROST)

    # ---------------- the water freezes around each pipe; the columns grow until they touch ----------------
    def b5(S):
        ground(S)
        pipes(S)
        ice(S)

    def a5(S, u, lt, t):
        r = 0.2 + 0.9 * K.ease(K.seg(t, T.l0(7), T.l1(8)))
        set_ice(S, r)
        for p in S.pipes:
            p.active_material = K.mat("n2")
        K.cam_look((0.0, -18.0 + 2.0 * u, 1.2), (0, 0, 0.5), 26)
    add(T.l0(7), b5, a5, "grow", FROST)

    # ---------------- a solid ring of ice blocks the water and holds the ground ----------------
    def b6(S):
        b5(S)
        S.arrows = []
        for k in range(6):
            a = 2 * math.pi * k / 6 + 0.3
            p0 = (9.0 * math.cos(a), -0.5, ZC + 9.0 * math.sin(a))
            p1 = ((RP + 1.4) * math.cos(a), -0.5, ZC + (RP + 1.4) * math.sin(a))
            S.arrows.append(K.cyl_between("wa%d" % k, p0, p1, 0.18, "n2", verts=8))

    def a6(S, u, lt, t):
        set_ice(S, 1.1)
        for p in S.pipes:
            p.active_material = K.mat("n2")
        for k, a_ in enumerate(S.arrows):
            K.hide(a_, t < T.w(10, 2))
        K.cam_look((0.0, -21.0, 1.2), (0, 0, 0.5), 26)
    add(T.l0(9), b6, a6, "wall", FROST)

    # ---------------- digging safely inside; then the concrete lining ----------------
    def b7(S):
        ground(S)
        pipes(S)
        ice(S)
        set_ice(S, 1.1)
        S.bore = hole(S, "bore", "dark", RT - 0.05, y=-0.16)
        S.lining = K.shell("lin", RT, RT, 0.4, 0.45, "conc_d", loc=(0, -0.3, ZC), rot=(-math.pi / 2, 0, 0), seg=48)
        S.men = [K.Bean("wk%d" % k, (-1.2 + 2.4 * k, -0.7, ZC - RT + 0.35), body=("orange", "yellow")[k], h=0.95,
                        hat="helmet") for k in range(2)]
        S.anchors.update(lining=(0, 0, ZC + RT + 0.4))

    def a7(S, u, lt, t):
        dug = K.ease(K.seg(t, T.l0(11), T.w(11, 3)))
        S.bore.scale = (dug, dug, 1)
        for k, m in enumerate(S.men):
            K.hide(m.root, dug < 0.9)
            m.pose(t + k, arms=(1.0, 0.3), hop=0.15)
        K.hide(S.lining, t < T.w(12, 4))
        for p in S.pipes:
            p.active_material = K.mat("n2")
        K.cam_look((0.0, -17.0 + 2.0 * u, 1.0), (0, 0, 0.3), 26)
    add(T.l0(11), b7, a7, "dig", FROST)

    # ---------------- under the city: a metro train in the finished tunnel ----------------
    def b8(S):
        ground(S, wet=False)
        S.lining = K.shell("lin", RT, RT, DEPTH, 0.45, "conc_d", loc=(0, -0.2, ZC), rot=(-math.pi / 2, 0, 0), seg=48)
        hole(S, "bore", "dark", RT - 0.45, y=-0.28)
        for k in range(6):
            x = -15 + 6 * k
            K.box("bd%d" % k, (x, 8, 9.1 + 4.0), (4.5, 4.5, 8.0 + 2 * (k % 3)), ("cream", "brick", "glass")[k % 3])
        S.train = K.empty("train", (0, 6.0, ZC - RT + 1.6))
        K.box("tr_b", (0, 0, 0), (3.2, 12.0, 2.4), "yellow", parent=S.train, bevel=0.2)
        K.box("tr_w", (0, -6.02, 0.3), (2.4, 0.05, 1.0), "glass", parent=S.train)
        K.box("tr_l", (0, -6.03, -0.7), (2.6, 0.05, 0.2), "red", parent=S.train)

    def a8(S, u, lt, t):
        S.train.location.y = 14.0 - 10.0 * K.ease(K.seg(t, T.l0(13), T.l1(13)))
        K.cam_look((6.0 - 4.0 * u, -24.0, 12.0 - 4.0 * u), (0, 2.0, 3.0), 26)
    add(T.l0(13), b8, a8, "city", CITY)

    # ---------------- teaser: needles dropped on a striped wooden floor ----------------
    def b9(S):
        for k in range(9):
            K.box("plank%d" % k, (0, -6 + 1.5 * k, -0.1), (16, 1.44, 0.2), ("wood", "wood_d")[k % 2])
        S.nd = []
        for k in range(10):
            a = k * 1.13
            S.nd.append(K.cyl("nd%d" % k, (-5.0 + 1.1 * k, -2.0 + (k * 37 % 7) * 0.8, 0.05), 0.04, 1.5, "steel",
                              rot=(math.pi / 2, 0, a), verts=6))

    def a9(S, u, lt, t):
        K.cam_look((0.0, -9.0, 9.0), (0, 0.5, 0.0), 28)
    add(T.w(14, 3), b9, a9, "teaser", WOOD)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="جمدوا الأرض!", x=0.5, y=0.12, size=125, fill=B)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="مبتلة ورخوة", anchor="soil", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="انهارت", x=0.5, y=0.13, size=120, bg=R)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="كيف تصمد جدران النفق؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="أنابيب طويلة", anchor="plan", dy=60, size=100, bg=W_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="محلول الملح البارد", x=0.5, y=0.13, size=95, bg=B)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="تحت الصفر", x=0.5, y=0.13, size=105, bg=B)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="بعشرات الدرجات", x=0.5, y=0.22, size=100, bg=W_)
    add(type="card", t0=T.l0(7), t1=T.l1(7) + 0.1, text="يتجمد الماء", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="حتى تتلامس", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="جدار الجليد", anchor="tunnel", dy=-80, size=105, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="يمنع الماء", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="بأمان", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="بناء النفق", anchor="lining", dy=-60, size=100,
        bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="أنفاق القطار", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 3), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 7), t1=T.l1(14) + 0.6, text="رمي الإبر", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    return [("fizz", 0.2, -8), ("dig", T.l0(2), -6), ("rumble", T.w(2, 3), -6), ("splash", T.w(2, 4), -6),
            ("sting", T.l0(3)), ("clang", T.w(4, 1), -8), ("clang", T.w(4, 3), -8), ("bubble", T.w(5, 2), -8),
            ("tick", T.l0(6)), ("fizz", T.l0(7), -6), ("ding", T.w(8, 3)), ("stamp", T.w(9, 2)), ("thud", T.w(10, 2), -6),
            ("dig", T.l0(11), -6), ("pour", T.w(12, 4), -8), ("whoosh", T.l0(13), -8), ("ding", T.l0(14)),
            ("whoosh", T.w(14, 3), -6)]


def music_cues(T):
    return [(0.0, "Voxel_Revolution.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the ground collapses and at the question; dead stop before the pipes; lift
    when the ice ring closes."""
    return [("muffle", T.l0(1), T.l1(3)), ("cut", T.l0(4) - 0.5, T.l0(4)), ("lift", T.w(8, 3), T.l1(9))]
