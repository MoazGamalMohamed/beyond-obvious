"""FS-Q026 «لغز سلم السفينة والمد» — a rope ladder hangs on a ship's side, the last rung touching the water, rungs a
hand-span (about 20 cm) apart. The tide raises the sea by one metre: how many rungs go under?

Wrong answer: 1 m / 20 cm = 5 rungs (true only for a ladder fixed to a wall). The ship floats, so it rises with the
water and the last rung stays on the surface: no rung goes under. Same reason floating pontoons are used for boat
docks in tidal harbours: the deck keeps its height above the water.

Side views: x along the ship, z up, sea surface at z = level(t), camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["السلم", "تلمس", "الشبر", "متر", "تغرق", "بخمس", "أي", "تطفو", "ترتفع", "الأخيره", "يطفو",
             "عائمه", "القفل"]

DAY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:c8f0ff:ffe6c0", "clouds": False, "vignette": 0.25}

HB = 2.2                      # half beam of the ship (y)
DRAFT = 1.8                   # hull bottom below the waterline
RUNG = 0.2                    # rung spacing (a hand-span, m)
NR = 13                       # rungs
LAD_X = 1.2                   # ladder position along the ship
LAD_Y = -HB - 0.06


def hull(S, name="ship"):
    """cartoon hull along x, red below the waterline, cream above (reads against the sea), white deck house; origin on the waterline."""
    g = K.empty(name)
    bot = [(-6.0, -DRAFT + 0.3), (-5.0, -DRAFT), (4.6, -DRAFT), (6.4, -0.2), (6.4, 0.0), (-6.0, 0.0)]
    top = [(-6.0, 0.0), (6.4, 0.0), (7.2, 3.2), (-6.2, 3.2)]
    K.poly_prism(name + "_bot", bot, 2 * HB, "red", parent=g)
    K.poly_prism(name + "_top", top, 2 * HB, "cream", parent=g)
    K.box(name + "_deck", (0.4, 0, 3.25), (13.2, 2 * HB + 0.1, 0.12), "wood", parent=g)
    K.box(name + "_band", (0.3, 0, 2.6), (13.0, 2 * HB + 0.06, 0.22), "navy", parent=g)
    K.box(name + "_house", (-3.2, 0, 4.4), (3.4, 2.8, 2.2), "white", parent=g, bevel=0.1)
    for k in range(3):
        K.box(name + "_win%d" % k, (-4.3 + 1.1 * k, -1.42, 4.6), (0.7, 0.05, 0.6), "glassb", parent=g)
    K.cyl(name + "_fun", (-3.6, 0, 6.2), 0.5, 1.6, "yellow", parent=g)
    for k in range(4):
        K.cyl(name + "_port%d" % k, (2.4 + 1.2 * k, -HB - 0.02, 1.5), 0.22, 0.06, "glassb", rot=(math.pi / 2, 0, 0),
              parent=g, verts=16)
    return g


def ladder(name, parent=None, top=3.2, n=NR, rung_col="wood", hi=None):
    """rope ladder hanging from the deck edge: two ropes + n rungs, the last one at z = 0 (local)."""
    g = K.empty(name, (LAD_X, LAD_Y, 0), parent=parent)
    for sd in (-1, 1):
        K.cyl(name + "_rope%d" % sd, (0.45 * sd, 0, top / 2 - 0.05), 0.035, top + 0.1, "wood_d", parent=g, verts=8)
    rungs = []
    for k in range(n):
        m = rung_col
        if hi is not None and k in hi:
            m = "red"
        rungs.append(K.box(name + "_r%d" % k, (0, 0, RUNG * k), (1.0, 0.09, 0.06), m, parent=g))
    K.box(name + "_hook", (0, 0.03, top + 0.02), (1.1, 0.1, 0.1), "dark", parent=g)
    return g


def tide_post(name, loc, h=3.2):
    """fixed harbour pile with 20 cm bands (yellow/black) and a red 1 m mark."""
    g = K.empty(name, loc)
    parts = []
    for k in range(int(h / RUNG)):
        parts.append(K.box("%s_b%d" % (name, k), (0, 0, -1.0 + RUNG * (k + 0.5)), (0.34, 0.34, RUNG - 0.004),
                           "yellow" if k % 2 else "ink", parent=g))
    K.join(parts, name + "_pile")
    K.box(name + "_m0", (0, -0.2, 0.0), (0.6, 0.06, 0.05), "white", parent=g)
    K.box(name + "_m1", (0, -0.2, 1.0), (0.6, 0.06, 0.05), "red", parent=g)
    return g


def sea(S, w=160):
    S.water = K.box("sea", (0, 0, -1.5), (w, w, 3.0), "water")       # top at z = 0, moved with the tide
    K.box("bed", (0, 0, -6.0), (w, w, 0.5), "seabed")


def set_level(S, z):
    S.water.location.z = z - 1.5


def key_and_lock(S, loc=(0, 0, 0)):
    """teaser: a brass lock cylinder face and a key sliding in (for FS-H027)."""
    g = K.empty("lock", loc)
    K.cyl("lock_body", (0, 0.3, 0), 1.3, 0.6, "metal", rot=(math.pi / 2, 0, 0), parent=g, verts=40)
    K.cyl("lock_plug", (0, -0.02, 0), 0.8, 0.06, "gold", rot=(math.pi / 2, 0, 0), parent=g, verts=40)
    K.box("lock_slot", (0, -0.06, 0), (0.12, 0.04, 0.9), "ink", parent=g)
    S.key = K.empty("key", (0, -2.0, 0))
    kp = [K.cyl("key_bow", (0, -1.2, 0), 0.6, 0.12, "gold", rot=(0, 0, 0), parent=S.key, verts=32),
          K.box("key_blade", (0, 0.2, 0), (0.1, 2.4, 0.42), "gold", parent=S.key)]
    for k, hgt in enumerate((0.25, 0.1, 0.32, 0.15, 0.28)):
        kp.append(K.box("key_t%d" % k, (0, 0.2 + 0.42 * k, -0.2 - hgt / 2), (0.1, 0.22, hgt), "gold", parent=S.key))
    K.join(kp, "key_body")
    S.key.rotation_euler = (0, 0, 0)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the ship, the rope ladder touching the water ----------------
    def b0(S):
        sea(S)
        S.ship = hull(S)
        S.lad = ladder("lad", parent=S.ship)
        S.post = tide_post("post", (LAD_X + 2.3, -HB - 0.8, 0))
        S.post.hide_render = True
        for c in S.post.children_recursive:
            c.hide_render = True
        S.gap = PR.arrow3d("gap", (LAD_X + 0.85, LAD_Y - 0.1, RUNG * 4), (LAD_X + 0.85, LAD_Y - 0.1, RUNG * 5 - 0.01),
                           "pink", r=0.03, head=0.08)
        S.anchors.update(ladder=(LAD_X, LAD_Y, 1.6), post=(LAD_X + 2.3, -HB - 0.8, 2.4), rung=(LAD_X, LAD_Y, 0.4))

    def a0(S, u, lt, t):
        bob = 0.03 * math.sin(1.6 * t)
        S.ship.location.z = bob
        set_level(S, bob)
        K.hide(S.gap, not (T.w(2, 1) <= t < T.l1(2) + 0.1))
        if t < T.l0(1):
            K.cam_orbit((0.0, 0, 2.6), 27.0 - 3.0 * u, -38 + 6 * u, 14, 28)
        elif t < T.l0(2):
            f = K.ease(K.seg(t, T.l0(1), T.l0(1) + 1.0))
            K.cam_path(f, dict(target=(0.0, 0, 2.6), dist=24.5, yaw=-33, pitch=14, lens=28),
                       dict(target=(LAD_X, LAD_Y, 0.3), dist=5.0, yaw=-14, pitch=6, lens=28))
        else:
            K.cam_orbit((LAD_X, LAD_Y, 0.9), 5.2, -10, 4, 28)
    add(0.0, b0, a0, "ship", DAY)

    # ---------------- the question: the tide raises the sea one metre (pile only) ----------------
    def b1(S):
        sea(S)
        S.post = tide_post("post", (0, 0, 0))
        K.box("quay", (-3.6, 2.0, 0.4), (4.0, 4.0, 4.8), "concrete")
        S.anchors.update(post=(0, 0, 2.5), one=(0.6, 0, 0.5))

    def a1(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(3, 1), T.l1(3)))
        set_level(S, 1.0 * f)
        K.cam_orbit((0.2, 0, 1.2), 7.8, -16 + 6 * u, 6, 28)
    add(T.l0(3), b1, a1, "tide", DAY)

    # ---------------- pause ----------------
    def b2(S):
        b0(S)

    def a2(S, u, lt, t):
        S.ship.location.z = 0
        set_level(S, 0)
        K.hide(S.gap, True)
        K.cam_orbit((LAD_X - 0.3, 0, 1.4), 11.0, -18 + 8 * u, 8, 28)
    add(T.l0(5), b2, a2, "pause", DARK)

    # ---------------- the usual answer: a ladder FIXED to a wall loses five rungs ----------------
    def b3(S):
        sea(S)
        K.box("wall", (LAD_X, 0.6, 0.3), (4.0, 1.0, 7.0), "concrete")
        S.lad = ladder("flad", hi=set(range(5)))
        S.lad.location = (LAD_X, -0.12, 0)
        S.anchors.update(ladder=(LAD_X, -0.12, 2.4), under=(LAD_X, -0.12, 0.4))

    def a3(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(6) + 0.3, T.l1(6)))
        set_level(S, 1.0 * f)
        K.cam_orbit((LAD_X, -0.12, 1.0), 5.4, -12 + 6 * u, 6, 28)
    add(T.l0(6), b3, a3, "wall", SOFT)

    # ---------------- the truth: the ship floats and rises with the tide ----------------
    def b4(S):
        b0(S)
        S.post.hide_render = False
        for c in S.post.children_recursive:
            c.hide_render = False

    def a4(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(9), T.l1(9)))
        lvl = 1.0 * f
        S.ship.location.z = lvl + 0.03 * math.sin(1.6 * t)
        set_level(S, lvl + 0.03 * math.sin(1.6 * t))
        K.hide(S.gap, True)
        if t < T.l0(10):
            K.cam_orbit((LAD_X + 1.4, -HB, 1.6), 9.5, -16 + 4 * u, 6, 28)
        else:
            f2 = K.ease(K.seg(t, T.l0(10), T.l0(10) + 1.0))
            K.cam_path(f2, dict(target=(LAD_X + 1.4, -HB, 1.6), dist=9.5, yaw=-14, pitch=6, lens=28),
                       dict(target=(LAD_X + 0.6, LAD_Y, 1.4), dist=5.2, yaw=-10, pitch=4, lens=28))
    add(T.l0(7), b4, a4, "float", DAY)

    # ---------------- everything that floats rises and falls with the water ----------------
    def b5(S):
        sea(S)
        S.fl = []
        bt = PR.boat("boat", (-1.6, 1.0, 0), rot=0.4, s=0.9)
        S.fl.append(bt.root)
        buoy = K.empty("buoy", (1.3, 0.2, 0))
        K.cyl("buoy_b", (0, 0, 0.1), 0.5, 0.7, "red", parent=buoy, verts=24)
        K.cyl("buoy_w", (0, 0, 0.55), 0.42, 0.22, "white", parent=buoy, verts=24)
        K.cyl("buoy_m", (0, 0, 1.0), 0.06, 0.8, "dark", parent=buoy)
        K.sphere("buoy_l", (0, 0, 1.45), 0.14, "yellow", parent=buoy)
        S.fl.append(buoy)
        S.post = tide_post("post", (0.2, 2.6, 0))
        S.anchors.update(float=(0, 0, 1.6))

    def a5(S, u, lt, t):
        lvl = 0.55 * math.sin(2 * math.pi * K.seg(t, T.l0(11), T.l1(11)) - math.pi / 2) + 0.55
        set_level(S, lvl)
        for k, o in enumerate(S.fl):
            o.location.z = lvl + 0.04 * math.sin(2 * t + k)
        K.cam_orbit((0.0, 0.8, 0.8), 9.0, -12 + 8 * u, 12, 28)
    add(T.l0(11), b5, a5, "bob", DAY)

    # ---------------- floating docks ----------------
    def b6(S):
        sea(S)
        K.box("quay", (-4.6, 0, 1.4), (3.0, 5.0, 6.0), "concrete")
        S.pont = K.empty("pont", (0.6, 0, 0))
        K.box("pont_d", (0, 0, 0.15), (5.0, 2.4, 0.4), "wood", parent=S.pont)
        K.box("pont_f", (0, 0, -0.15), (4.8, 2.2, 0.3), "dark", parent=S.pont)
        for sx in (-1.8, 1.8):
            K.cyl("pile%d" % int(sx), (sx + 0.6, 1.4, 1.0), 0.18, 6.0, "wood_d")
        S.ramp = K.empty("ramp", (-3.1, 0, 4.4))
        K.box("ramp_b", (1.6, 0, 0), (3.2, 1.0, 0.1), "metal", parent=S.ramp)
        S.bt = PR.boat("dboat", (1.0, -2.7, 0), rot=0.0, s=0.9)
        S.anchors.update(dock=(0.6, 0, 1.4))

    def a6(S, u, lt, t):
        lvl = 1.0 * K.ease(K.seg(t, T.l0(12), T.l1(12)))
        set_level(S, lvl)
        S.pont.location.z = lvl
        S.bt.root.location.z = lvl
        dz = (lvl + 0.35) - 4.4
        S.ramp.rotation_euler = (0, -math.atan2(dz, 3.2), 0)
        K.cam_orbit((-0.8, 0, 1.6), 11.0, -22 + 6 * u, 10, 28)
    add(T.l0(12), b6, a6, "dock", DAY)

    # ---------------- teaser: the key goes into the lock ----------------
    def bt(S):
        key_and_lock(S)
        S.anchors.update(lock=(0, 0, 1.8))

    def at(S, u, lt, t):
        S.key.location = (0, -2.0 + 1.0 * K.ease(K.seg(lt, 0.2, 1.2)), 0)
        S.key.rotation_euler = (0, 0.9 * K.ease(K.seg(lt, 1.4, 2.0)), 0)
        K.cam_orbit((0, -0.8, 0), 7.5, -34 + 8 * u, 12, 28)
    add(T.w(13, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="سلم الحبال", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="تلمس الماء", anchor="rung", dy=-90, size=100, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="شبر", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="متر", anchor="post", dy=-60, size=120, bg=B)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="كم درجة تغرق؟", x=0.5, y=0.13, size=100, bg=W_)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="خمس درجات؟", x=0.5, y=0.13, size=105, bg=R)
    add(type="emoji", t0=T.l0(7), t1=T.w(7, 2), code="274c", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="لن تغرق أي درجة", x=0.5, y=0.13, size=92, bg=G_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="تطفو", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="ترتفع السفينة والسلم", x=0.5, y=0.13, size=88, bg=B)
    add(type="emoji", t0=T.w(10, 1), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="الدرجة الأخيرة", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="كل ما يطفو", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="أرصفة عائمة", anchor="dock", dy=-80, size=100, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: المفتاح والقفل", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("splash", 0.1, -8), ("pop", T.w(1, 2)), ("tick", T.w(2, 3)), ("pour", T.w(3, 1), -10),
            ("pop", T.w(4, 1)), ("sting", T.l0(5)), ("stamp", T.l0(6)), ("pour", T.l0(6) + 0.3, -10),
            ("groan", T.l0(7), -10), ("ding", T.w(7, 2)), ("pop", T.w(8, 1)), ("riser", T.l0(9), -10),
            ("ding", T.w(10, 1)), ("splash", T.l0(11), -10), ("pop", T.w(12, 3)), ("ding", T.l0(13)),
            ("clang", T.w(13, 4) + 1.2, -8)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'no rung goes under'; lift as the ship rises."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l1(6), T.l0(7)), ("lift", T.l0(9), T.l1(10))]
