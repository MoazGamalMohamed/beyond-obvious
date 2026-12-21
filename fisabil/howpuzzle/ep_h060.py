"""FS-H060 «سفينة تنزل إلى البحر فوق البالونات» — airbag launching.

Facts (checked): in many shipyards (the method was developed in China and spread from there) a hull built on keel
blocks is launched on long rubber airbags. Deflated bags are pulled in under the hull, inflated with compressed air
until they lift the ship off its blocks, the blocks are taken away, and the ship then rests on the bags. The yard
slopes gently toward the water; a winch cable holds the ship and is slowly let out, the bags roll like rollers and the
hull moves down over them into the water, where it floats. A roller that rolls without slipping under a load moves
at half the load's speed, so the hull overtakes each bag, which comes out from under its stern end. No big crane,
dry dock or fixed slipway is needed.
Sources: Wikipedia "Airbag launching"; Marine Insight "Using Marine Airbags to Launch and Land Ships"; ISO 14409
(ship launching airbags). Rolling-without-slipping kinematics: the axle of a roller moves at half the speed of the
board on top of it.

Units: 1 = 1 m. The yard slopes down toward +y (the sea); everything on the yard sits in the tilted frame S.slope.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["البالونات", "المطاط", "المضغوط", "المصنع", "المطوية", "تزال", "تميل", "الحبل", "تتدحرج", "العجيب",
             "نصف", "تطفو", "رافعات", "البيوت"]

SKY = {"bg": "grad:8fd0ff:fff2d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
NOON = {"bg": "grad:5fb0ff:dff2ff", "clouds": True, "sun": (0.3, -0.5, 0.7)}
GOLD = {"bg": "grad:ff9a5a:ffe0a0", "clouds": True, "sun": (-0.4, -0.7, 0.35)}
PAPER = {"bg": "grad:fff7e6:ffe2b8", "clouds": False, "vignette": 0.2}

TILT = math.radians(4.0)
SHIP_L = 30.0
NB = 8               # airbags
BR = 0.8             # inflated radius
BAG_Y = [-12.0 + 3.4 * k for k in range(NB)]


def ship(name, parent=None, loc=(0, 0, 0)):
    """small cargo ship along y (bow toward +y, the sea), keel at local z = 0."""
    g = K.empty(name, loc, parent=parent)
    prof = [(-15.0, 0.6), (-15.0, 6.0), (15.5, 6.0), (17.0, 5.6), (13.5, 0.0), (-13.5, 0.0)]
    K.poly_prism(name + "_hull", [(x, z) for x, z in prof], 8.0, "red", rot=(0, 0, math.pi / 2), parent=g)
    K.box(name + "_band", (0, 0, 5.2), (8.04, 29.0, 0.6), "white", parent=g)
    K.box(name + "_deck", (0, -0.5, 6.05), (7.6, 29.0, 0.1), "conc_d", parent=g)
    K.box(name + "_house", (0, -11.0, 8.2), (6.0, 5.0, 4.2), "white", parent=g)
    K.box(name + "_win", (0, -8.45, 9.2), (4.6, 0.1, 0.8), "glassb", parent=g)
    K.cyl(name + "_funnel", (0, -12.5, 11.2), 0.9, 2.2, "navy", parent=g, verts=16)
    for k in range(3):
        K.box(name + "_hatch%d" % k, (0, -3.0 + 5.5 * k, 6.4), (6.0, 4.6, 0.6), ("teal", "yellow", "blue")[k], parent=g)
    return g


def bag(name, y, parent=None):
    g = K.empty(name, (0, y, BR), parent=parent)
    K.cyl(name + "_b", (0, 0, 0), BR, 10.0, "dark", parent=g, rot=(0, math.pi / 2, 0), verts=24)
    for sx in (-1, 1):
        K.sphere(name + "_c%d" % sx, (sx * 5.0, 0, 0), BR, "dark", parent=g, scale=(0.4, 1, 1))
    K.box(name + "_stripe", (0, 0, BR - 0.02), (9.6, 0.25, 0.06), "yellow", parent=g)
    return g


def yard(S, blocks=True):
    K.box("sea", (0, 80.0, -2.5), (240.0, 110.0, 1.0), "water")
    S.slope = K.empty("slope", (0, 0, 0), rot=(TILT, 0, 0))
    K.box("yard", (0, -5.0, -0.5), (40.0, 70.0, 1.0), "concrete", parent=S.slope)
    for k in range(6):
        K.box("mark%d" % k, (0, -30.0 + 10.0 * k, 0.01), (0.3, 4.0, 0.02), "yellow", parent=S.slope)
    S.ship = ship("ship", parent=S.slope, loc=(0, 0, 2.0))
    S.bags = [bag("bag%d" % k, y, parent=S.slope) for k, y in enumerate(BAG_Y)]
    S.blocks = []
    if blocks:
        for k in range(6):
            S.blocks.append(K.box("blk%d" % k, (0, -12.5 + 5.0 * k, 1.0), (3.0, 1.2, 2.0), "wood", parent=S.slope))
    S.winch = K.box("winch", (0, -32.0, 1.0), (3.0, 2.0, 2.0), "steel", parent=S.slope)
    S.cable = K.cyl_between("cable", (0, -31.0, 1.4), (0, -15.0, 1.4), 0.08, "ink", parent=S.slope, verts=6)
    S.anchors.update(ship=(0, 0, 14.0), bags=(0, -8.0, 2.5), blocks=(0, -2.0, 3.0), winch=(0, -32.0, 3.5))


def place(S, d, infl=1.0):
    """ship moved d metres down the yard; bags inflated by infl (0 flat, 1 full); bags roll at half speed."""
    z = 0.25 + (2 * BR - 0.25) * infl
    S.ship.location = (0, d, z)
    for k, b in enumerate(S.bags):
        y = BAG_Y[k] + 0.5 * d
        sc = 0.18 + 0.82 * infl
        b.location = (0, y, BR * sc)
        b.scale = (1.0, 1.0, sc)
        b.rotation_euler.x = -(0.5 * d) / BR
        K.hide(b, y < d - SHIP_L / 2 - 1.0)       # a bag that came out at the stern is taken away
    tail = (0, d - 15.0, z + 0.6)
    S.cable.location = (0, 0, 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        yard(S, blocks=False)

    # ---------------- hook: the ship rolling down on balloons into the sea ----------------
    def a0(S, u, lt, t):
        place(S, 12.0 + 10.0 * u)
        K.hide(S.cable, True)
        K.cam_orbit((-1.0, 6.0, 6.0), 50.0 - 5.0 * u, -22 + 6 * u, 14, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the bag: long rubber, blown up with compressed air ----------------
    def b1(S):
        K.box("ground", (0, 0, -0.1), (60, 60, 0.2), "concrete")
        S.b = bag("bigbag", 0.0)
        S.hose = K.cyl_between("hose", (5.6, 0, 0.5), (9.0, -3.0, 0.3), 0.1, "ink", verts=8)
        S.man = K.Bean("worker", (7.0, -2.0, 0.0), body="orange", h=0.9, hat="helmet", rot=math.radians(-40))
        S.anchors.update(bag=(0, 0, 2.6))

    def a1(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(1, 4), T.l1(1)))
        sc = 0.2 + 0.8 * f
        S.b.scale = (1.0, 1.0, sc)
        S.b.location.z = BR * sc
        S.man.pose(t, arms=(0.6, 1.2), look=(-0.5, 0))
        K.cam_orbit((-2.5, -1.0, 1.0), 18.0 - 2.0 * u, -70 + 6 * u, 16, 28)
    add(T.l0(1), b1, a1, "bag", NOON)

    # ---------------- built on the yard, on blocks: how does it reach the sea? ----------------
    def b2(S):
        yard(S)

    def a2(S, u, lt, t):
        bags_in = K.ease(K.seg(t, T.l0(3), T.l1(3)))
        infl = K.ease(K.seg(t, T.l0(4), T.w(4, 2) + 0.3))
        place(S, 0.0, infl)
        for k, b in enumerate(S.bags):
            b.location.x = K.mix(-24.0, 0.0, bags_in)
            K.hide(b, t < T.l0(3))
        S.ship.location.z = 2.0 + max(0.0, (0.25 + (2 * BR - 0.25) * infl) - 2.0 + 0.6 * infl)
        gone = t >= T.w(5, 1)
        for k, bl in enumerate(S.blocks):
            bl.location.x = -18.0 * K.ease(K.seg(t, T.w(5, 1) + 0.1 * k, T.w(5, 1) + 0.1 * k + 0.6))
        if t >= T.w(5, 2):
            S.ship.location.z = K.mix(S.ship.location.z, 2 * BR, K.ease(K.seg(t, T.w(5, 2), T.l1(5))))
        K.cam_orbit((-2.0, -11.0, 6.0), 42.0 - 4.0 * u, -24 + 6 * u, 12, 28)
    add(T.l0(2), b2, a2, "blocks", NOON)

    # ---------------- the yard slopes to the sea; the cable is let out; the bags roll ----------------
    def a6(S, u, lt, t):
        d = 26.0 * K.ease_in(K.seg(t, T.w(7, 2), T.l1(8))) if t >= T.w(7, 2) else 0.0
        place(S, d)
        for bl in S.blocks:
            K.hide(bl, True)
        S.cable.scale = (1, 1, 1)
        S.cable.location = (0, 0, 0)
        K.hide(S.cable, t >= T.l1(8) - 0.3)
        K.cam_orbit((-1.0, -6.0 + d, 6.0), 50.0, -24 + 4 * u, 14, 28)
    add(T.l0(6), b2, a6, "roll", NOON)

    # ---------------- close-up: the bag moves at half the ship's speed ----------------
    def b9(S):
        yard(S, blocks=False)
        S.mk_ship = K.box("mk_ship", (-4.06, 3.0, 2.4), (0.1, 0.6, 2.4), "yellow", parent=S.ship)
        S.anchors.update(near=(0, 4.0, 6.0))

    def a9(S, u, lt, t):
        d = 4.0 + 10.0 * K.seg(t, T.w(9, 1), T.l1(10))
        place(S, d)
        K.cam_orbit((0, 2.0 + 0.5 * d, 1.6), 24.0, -86, 4, 28)
    add(T.l0(9), b9, a9, "half", GOLD)

    # ---------------- into the sea, afloat; no crane ----------------
    def b11(S):
        yard(S, blocks=False)

    def a11(S, u, lt, t):
        d = 26.0 + 22.0 * K.ease_out(K.seg(t, T.l0(11), T.l1(11)))
        place(S, min(d, 30.0))
        if d > 30.0:
            S.ship.location.y = d
            S.ship.location.z = 2 * BR - 0.6 * K.ease(K.seg(d, 30.0, 48.0)) - 2.2
        K.cam_orbit((-2.0, K.mix(14.0, 34.0, K.ease(u)), 4.0), 58.0, -34 + 10 * u, 14, 28)
    add(T.l0(11), b11, a11, "float", GOLD)

    # ---------------- teaser: three houses and three stations (FS-Q060) ----------------
    def bt(S):
        import ep_q060 as Q
        Q.board(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, -0.3, 0.0), 24.0 - 1.0 * u, 0, 62 + 4 * u, 30)
    add(T.w(13, 2), bt, at, "teaser", PAPER)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="فوق البالونات!", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="أكياس المطاط", anchor="bag", dy=-50, size=100, bg=W_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="بالهواء المضغوط", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="text", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="فكيف تصل إلى البحر؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="المطوية", anchor="bags", dy=-40, size=110, bg=W_)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="ينفخونها", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 0), t1=T.l1(5) + 0.1, text="تزال القواعد", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="تميل نحو البحر", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="الحبل", anchor="winch", dy=-40, size=105, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(8) + 0.1, text="تتدحرج", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(9, 4), t1=T.l1(10) + 0.1, text="نصف سرعة السفينة", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="وتطفو", x=0.5, y=0.13, size=120, bg=G_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="دون رافعات", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.6, text="لغز البيوت الثلاثة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("rumble", 0.3, -12), ("pump", T.w(1, 4), -6), ("pop", T.w(1, 2)),
            ("pop", T.w(2, 5)), ("whoosh", T.l0(3), -8), ("pump", T.l0(4), -6), ("clang", T.w(5, 1), -8),
            ("thud", T.w(5, 2), -6), ("pop", T.w(6, 3)), ("clang", T.w(7, 2), -8), ("rumble", T.w(7, 3), -8),
            ("ding", T.w(9, 4)), ("splash", T.l0(11) + 0.4), ("ding", T.w(12, 5)), ("ding", T.l0(13)),
            ("pop", T.w(13, 2))]


def music_cues(T):
    return [(0.0, "Hyperfun.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the bags go in; a cut before the surprise (half speed); lift as she floats."""
    return [("muffle", T.l0(3), T.l1(5)), ("cut", T.l0(9) - 0.5, T.l0(9)), ("lift", T.l0(11), T.l1(12))]
