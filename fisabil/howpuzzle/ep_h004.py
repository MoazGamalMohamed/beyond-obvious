"""FS-H004 «أحجار الأهرام» — how wet sand let the Egyptians drag huge stones on sledges.

Facts (checked): the Great Pyramid holds about 2.3 million blocks (avg ~2.5 t; some granite blocks far heavier, so
"some weigh more than two cars" is safe); wheels sink in loose sand; blocks went on wooden sledges pulled with ropes;
a dry-sand sledge bulldozes a heap in front of it; the tomb of the nomarch Djehutihotep (Deir el-Bersha, c. 1900 BC,
~4,000 years ago) shows workers dragging a colossal statue on a sledge while a man pours water on the sand in front;
University of Amsterdam lab tests (Fall et al., PRL 2014) found the right amount of water roughly halves the
pulling force; too much water makes mud and the force rises again.
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["سيارتين", "مليونين", "تغوص", "زلاجة", "بالحبال", "فيتكوم", "الحل", "أربعة", "آلاف", "الماء",
             "الطقوس", "المختبر", "الجاف", "المبلل", "صلبا", "النصف", "بشرط", "طينا", "تسع", "مزيفه"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "desert", "sun": (0.45, -0.6, 0.55)}
GOLD = {"bg": "sunset", "sun": (-0.6, 0.5, 0.25), "sat": 1.2}
TOMB = {"bg": "grad:3a2410:1a0f06", "clouds": False, "vignette": 0.4}
LAB = {"bg": "grad:e8f3ff:9cc3e8", "clouds": False}


# ============================ props ============================
def ground(size=400, m="sand"):
    K.box("ground", (0, 0, -0.5), (size, size, 1), m)


def pyramid(name, loc, r=30, h=28, m="limestone", rot=math.pi / 4):
    return K.cyl(name, (loc[0], loc[1], loc[2] + h / 2), r, h, m, verts=4, r2=0.01, rot=(0, 0, rot), smooth=False)


def sled(name, loc=(0, 0, 0), stone=True, rot=0.0, big=False):
    """wooden sledge (two runners curled at the front, cross-boards) with a stone block on it. Faces -y."""
    root = K.empty(name, loc, rot=(0, 0, rot))
    for sd in (-1, 1):
        run = K.box(name + "_run%d" % sd, (sd * 0.9, 0, 0.15), (0.3, 4.2, 0.3), "wood_d", parent=root, bevel=0.06)
        K.cyl(name + "_curl%d" % sd, (sd * 0.9, -2.15, 0.35), 0.3, 0.3, "wood_d", parent=root, rot=(0, math.pi / 2, 0))
    K.box(name + "_deck", (0, 0, 0.36), (2.3, 3.6, 0.12), "wood", parent=root)
    blk = None
    if stone:
        w = 2.0 if not big else 2.0
        blk = K.box(name + "_blk", (0, 0.1, 0.42 + 0.9), (w, 2.6, 1.8), "limestone", parent=root, bevel=0.06)
    return root, blk


def rope_team(name, n, front=(0, -2.3, 0.6), dy=-1.4, h=1.0, body="cream"):
    """n workers in two lines pulling the rope that runs to the sledge's nose."""
    ws = []
    for i in range(n):
        sd = -1 if i % 2 == 0 else 1
        y = front[1] + dy * (1 + i // 2)
        w = K.Bean("%s%d" % (name, i), (front[0] + sd * 0.8, y, 0), body=body, h=h, skin="skin2", hair="black")
        ws.append(w)
    rl = front[1] + dy * (1 + (n - 1) // 2) - 0.6
    for sd in (-1, 1):
        K.cyl_between(name + "_rope%d" % sd, (front[0] + 0.2 * sd, front[1], front[2]), (front[0] + 0.55 * sd, rl, 1.0 * h),
                      0.05, "wood")
    return ws


def pull(ws, t, k=1.0):
    for i, w in enumerate(ws):
        w.pose(t + i * 0.13, lean=-0.35 * k, arms=(0.2, 0.2), arms_fwd=(-1.0 * k, -1.0 * k), brow=-0.5 * k,
               hop=0.15 * k)


def heap(name, loc, s=1.0):
    return K.sphere(name, loc, 1.0, "sand_d", scale=(1.3 * s, 0.7 * s, 0.5 * s), seg=18, rings=8)


def car(name, loc, col="red", s=1.0):
    root = K.empty(name, loc, scale=s)
    K.box(name + "_b", (0, 0, 0.8), (1.9, 4.2, 0.9), col, parent=root, bevel=0.2)
    K.box(name + "_t", (0, 0.3, 1.55), (1.7, 2.2, 0.75), "glassb", parent=root, bevel=0.15)
    for x in (-0.9, 0.9):
        for y in (-1.3, 1.3):
            K.cyl(name + "_w%s%s" % (x, y), (x, y, 0.4), 0.4, 0.3, "dark", parent=root, rot=(0, math.pi / 2, 0))
    return root


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 1 hook: a team drags a stone heavier than two cars across the desert
    def b(S):
        ground(); pyramid("pyr", (20, 120, 0), 60, 56)
        S.sl, S.blk = sled("sled", (0, 0, 0))
        S.ws = rope_team("wk", 8)
        S.cars = [car("car%d" % k, (5.5, -1 + 5 * k, 0), ("red", "blue")[k]) for k in range(2)]
        for c in S.cars:
            c.scale = (0.02,) * 3
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -3, 1.5), 18, -40, 12, 26), P((1.5, -2, 1.5), 13, -25, 8, 26))
        pull(S.ws, t)
        for k, c in enumerate(S.cars):
            c.scale = (max(0.02, K.back_out(K.seg(t, T.w(0, 8) + 0.2 * k, T.w(0, 8) + 0.2 * k + 0.3))),) * 3
    add(0.0, b, a, "hook", GOLD)

    # 2 more than two million stones in the Great Pyramid
    def b(S):
        ground()
        S.pyr = K.empty("pyrs", (0, 0, 0))
        n = 7
        S.layers = []
        for i in range(n):
            w = 2 * (n - i)
            lay = []
            for x in range(w):
                for y in range(w):
                    lay.append(K.box("b%d_%d_%d" % (i, x, y), (x - w / 2 + 0.5, y - w / 2 + 0.5, i + 0.5), (0.96, 0.96, 0.96),
                                     "limestone" if (x + y + i) % 2 else "stone", parent=S.pyr))
            S.layers.append(lay)
    def a(S, u, lt, t):
        K.cam_orbit((0, 0, 2.5), 28 - 6 * u, -30 + 40 * u, 22, 28)
        for i, lay in enumerate(S.layers):
            g = K.back_out(K.seg(t, T.l0(1) + 0.25 * i, T.l0(1) + 0.25 * i + 0.3))
            for o in lay:
                o.scale = (max(0.02, g),) * 3
    add(T.l0(1), b, a, "blocks", DAY)

    # 3 wheels sink into the sand under the weight
    def b(S):
        ground()
        S.cart = K.empty("cart", (0, 0, 0))
        K.box("cart_bed", (0, 0, 1.6), (2.4, 3.2, 0.25), "wood", parent=S.cart)
        K.box("cart_blk", (0, 0, 2.6), (2.0, 2.6, 1.8), "limestone", parent=S.cart)
        S.wheels = []
        for y in (-1.1, 1.1):
            for x in (-1.35, 1.35):
                S.wheels.append(K.cyl("wheel%s%s" % (x, y), (x, y, 0.9), 0.9, 0.25, "wood_d", parent=S.cart, rot=(0, math.pi / 2, 0)))
        S.anchors["cart"] = (0, 0, 3.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 15, -50, 10, 28), P((0, 0, 1.4), 12, -40, 7, 28))
        sink = 0.9 * K.ease(K.seg(t, T.w(2, 5), T.w(2, 9)))
        S.cart.location.z = -sink
        S.cart.rotation_euler.y = 0.04 * math.sin(t * 9) * (1 - K.seg(t, T.w(2, 5), T.w(2, 9)))
    add(T.l0(2), b, a, "wheels", DAY)

    # 4 so: a wooden sledge, pulled with ropes
    def b(S):
        ground()
        S.sl, S.blk = sled("sled", (0, 0, 0))
        S.ws = rope_team("wk", 6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -2, 1.0), 12, 30, 14, 28), P((0, -3, 1.0), 10, 50, 10, 28))
        S.sl.location.y = -0.4 * t
        for w in S.ws:
            w.root.location.y -= 0.0
        pull(S.ws, t, 1.0 if t > T.w(3, 5) else 0.3)
    add(T.l0(3), b, a, "sled", DAY)

    # 5 but the sledge pushes a heap of sand in front of it and stops
    def b(S):
        ground()
        S.sl, S.blk = sled("sled", (0, 0, 0))
        S.hp = heap("heap", (0, -2.6, 0.0), 0.02)
        S.ws = rope_team("wk", 6)
        S.anchors["heap"] = (0, -2.8, 1.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -2.4, 0.8), 8, -70, 8, 28), P((0, -2.4, 0.8), 6.5, -80, 6, 28))
        g = K.ease(K.seg(t, T.w(4, 2), T.w(4, 6)))
        S.hp.scale = (1.3 * max(0.05, g), 0.8 * max(0.05, g), 0.7 * max(0.05, g))
        stuck = t > T.w(4, 6)
        pull(S.ws, t, 1.2 if stuck else 0.8)
    add(T.l0(4), b, a, "heap", DAY)

    # 6-7 the answer: the Egyptians painted it themselves, on a governor's tomb wall
    def b(S):
        K.box("wallp", (0, 3, 5), (40, 1, 14), "limestone")
        K.box("floor", (0, 0, -0.5), (60, 60, 1), "stone_d")
        # the painting: flat coloured shapes on the wall (a statue on a sledge, rows of pullers, a man pouring water)
        z0 = 3.0
        K.box("p_sled", (1.9, 2.46, z0), (3.2, 0.04, 0.3), "wood_d")
        K.box("p_statue", (2.1, 2.46, z0 + 1.9), (1.3, 0.04, 3.4), "clay")
        K.box("p_head", (2.1, 2.46, z0 + 4.0), (0.9, 0.04, 0.9), "clay")
        K.box("p_crown", (2.1, 2.455, z0 + 4.65), (0.6, 0.04, 0.5), "navy")
        S.figs = []
        for row, zr in enumerate((0.0, 1.9)):
            for i in range(5):
                x = -1.3 - 0.85 * i
                K.box("p_kilt%d_%d" % (row, i), (x, 2.46, z0 + zr + 0.35), (0.45, 0.04, 0.55), "white")
                K.box("p_body%d_%d" % (row, i), (x, 2.46, z0 + zr + 0.95), (0.36, 0.04, 0.7), "clay")
                K.box("p_hd%d_%d" % (row, i), (x, 2.46, z0 + zr + 1.5), (0.34, 0.04, 0.34), "black")
            K.box("p_rope%d" % row, (-1.6, 2.47, z0 + zr + 1.1), (5.0, 0.03, 0.05), "dark")
        S.pourer = K.empty("pourer", (0.3, 2.44, z0 + 0.25))
        K.box("p_pb", (0, 0, 1.0), (0.45, 0.04, 1.5), "navy", parent=S.pourer)
        K.box("p_ph", (0, 0, 2.0), (0.4, 0.04, 0.4), "clay", parent=S.pourer)
        K.box("p_jar", (-0.45, -0.01, 1.4), (0.35, 0.04, 0.45), "orange", parent=S.pourer)
        S.water = K.box("p_water", (-0.6, 2.43, z0 + 0.8), (0.12, 0.04, 0.9), "water")
        S.anchors.update(water=(-0.6, 2.4, z0 + 1.0), wall=(0, 2.4, 10))
    def a(S, u, lt, t):
        if t < T.l0(7):
            K.cam_path(K.seg(t, T.l0(6), T.l0(7)), P((-0.8, 2.4, 5.6), 16, 0, 0, 28), P((-0.8, 2.4, 5.2), 13, 0, 0, 28))
        else:
            K.cam_path(K.seg(t, T.l0(7), T.l1(7)), P((-0.8, 2.4, 5.0), 12, 0, 0, 28), P((0.2, 2.4, 4.4), 8, 0, 0, 28))
        K.hide(S.water, t < T.w(7, 9))
    add(T.l0(6), b, a, "tomb", TOMB)

    # 8 scientists thought it was a ritual — until they tested it in the lab
    def b(S):
        K.box("bench", (0, 0, 0.45), (8, 4, 0.9), "white")
        K.box("tray", (0, 0, 1.0), (6, 2.4, 0.2), "metal")
        S.sand = K.box("tray_sand", (0, 0, 1.2), (5.6, 2.0, 0.2), "sand")
        S.sl = K.box("mini_sled", (1.5, 0, 1.45), (1.0, 0.8, 0.3), "wood")
        K.box("mini_blk", (1.5, 0, 1.85), (0.8, 0.6, 0.5), "limestone")
        K.cyl("meter", (-3.6, 0, 1.6), 0.25, 1.4, "red", rot=(0, math.pi / 2, 0))
        S.sci = K.Bean("sci", (0, 3.0, 0), body="white", h=1.25, hair="dark", rot=math.pi)
        S.anchors["sci"] = S.sci.head
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 9, -20, 25, 28), P((0.5, 0, 1.6), 7, -5, 20, 28))
        S.sci.pose(t, brow=0.8 if t > T.w(8, 6) else -0.4, look=(0, -0.5), arms=(0.3, 0.3), arms_fwd=(0.8, 0.8))
    add(T.l0(8), b, a, "lab", LAB)

    # 9 dry grains slip and pile up in front of the sledge (close-up of grains)
    def b(S):
        rnd = random.Random(3)
        S.grains = []
        for i in range(70):
            g = K.sphere("gr%d" % i, (rnd.uniform(-3, 3), rnd.uniform(-1, 1), rnd.uniform(0.2, 1.2)), 0.22, "sand",
                         seg=8, rings=5)
            S.grains.append((g, g.location.copy()))
        S.sl = K.box("big_sled", (4.0, 0, 1.9), (3.0, 2.6, 0.6), "wood_d", bevel=0.1)
        K.box("floor", (0, 0, -0.25), (30, 30, 0.5), "sand_d")
    def a(S, u, lt, t):
        K.cam_path(u, P((-0.5, 0, 0.8), 8, -8, 14, 28), P((-0.5, 0, 0.8), 6.5, 6, 12, 28))
        p = K.ease(K.seg(t, T.w(9, 3), T.w(9, 7)))
        S.sl.location.x = 4.0 - 3.0 * p
        for g, l0 in S.grains:
            push = max(0.0, (S.sl.location.x - 1.6) - l0.x)
            g.location = (l0.x + min(0.0, push), l0.y, l0.z + 0.35 * max(0.0, -push) * (l0.x > -1))
    add(T.l0(9), b, a, "dry", dict(DAY, clouds=False))

    # 10 wet sand at the right amount holds together and goes hard like a paved road
    def b(S):
        rnd = random.Random(5)
        S.grains = []
        for i in range(70):
            x, y = -3 + 6 * (i % 14) / 13, -1 + 2 * (i // 14) / 4
            g = K.sphere("gr%d" % i, (x, y, 0.3), 0.22, "sand_d", seg=8, rings=5)
            S.grains.append(g)
        S.bridges = [K.cyl("wb%d" % i, (-3 + 6 * (i % 13) / 13 + 0.23, -1 + 2 * (i // 13) / 4, 0.3), 0.07, 0.25, "water",
                           rot=(0, math.pi / 2, 0)) for i in range(52)]
        S.sl = K.box("big_sled", (4.0, 0, 0.9), (3.0, 2.6, 0.6), "wood_d", bevel=0.1)
        K.box("floor", (0, 0, -0.25), (30, 30, 0.5), "sand_d")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.6), 8, -8, 22, 28), P((0, 0, 0.6), 6.5, 8, 18, 28))
        S.sl.location.x = 4.0 - 7.5 * K.ease(K.seg(t, T.w(10, 5), T.l1(10)))
        g = K.seg(t, T.w(10, 2), T.w(10, 2) + 0.4)
        for b_ in S.bridges:
            b_.scale = (max(0.02, g),) * 3
    add(T.l0(10), b, a, "wet", dict(DAY, clouds=False))

    # 11 so the pulling force drops to about half (two teams compared)
    def b(S):
        ground()
        S.s1, _ = sled("dry_s", (-3.2, 0, 0))
        S.s2, _ = sled("wet_s", (3.2, 0, 0))
        K.box("wet_strip", (3.2, -6, 0.02), (2.6, 12, 0.04), "wet")
        S.w1 = rope_team("d", 8, front=(-3.2, -2.3, 0.6), body="cream")
        S.w2 = rope_team("w", 4, front=(3.2, -2.3, 0.6), body="lime")
        S.anchors.update(dry=(-3.2, 0, 4.5), wet=(3.2, 0, 4.5))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -4, 1.2), 22, 0, 22, 26), P((0, -4, 1.2), 19, 0, 18, 26))
        pull(S.w1, t, 1.2); pull(S.w2, t, 0.8)
    add(T.l0(11), b, a, "half", DAY)

    # 12 but not too much water: mud, and it gets hard again
    def b(S):
        ground()
        S.mud = K.box("mud", (0, -3, 0.03), (4, 8, 0.06), "mud")
        S.sl, S.blk = sled("sled", (0, 0, 0))
        S.ws = rope_team("wk", 4)
        S.jar = K.empty("jar", (1.6, -3.0, 2.2))
        K.cyl("jar_b", (0, 0, 0), 0.4, 0.8, "orange", parent=S.jar, r2=0.25)
        S.flow = K.cyl("flow", (1.6, -3.0, 1.1), 0.12, 2.0, "water")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -2.5, 1.0), 10, 40, 16, 28), P((0, -2.5, 1.0), 8, 55, 12, 28))
        S.jar.rotation_euler.y = -1.4 * K.seg(t, T.w(12, 2), T.w(12, 3))
        K.hide(S.flow, not (T.w(12, 3) <= t < T.w(12, 9)))
        S.sl.location.z = -0.25 * K.seg(t, T.w(12, 9), T.w(12, 10))
        pull(S.ws, t, 1.3 if t > T.w(12, 10) else 0.7)
    add(T.l0(12), b, a, "mud", DAY)

    # 13 tomorrow: nine gold coins, one fake
    def b(S):
        K.box("table", (0, 0, -0.25), (30, 30, 0.5), "wood")
        S.coins = [K.cyl("coin%d" % k, (-2.4 + 2.4 * (k % 3), -2.4 + 2.4 * (k // 3), 0.15), 0.9, 0.3, "coin", verts=28)
                   for k in range(9)]
    def a(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 14, 20 * u, 60, 30)
        for k, c in enumerate(S.coins):
            c.location.z = 0.15 + 0.3 * abs(math.sin(t * 3 + k))
    add(T.w(13, 4), b, a, "teaser", {"bg": "grad:2a1a4a:120a24", "clouds": False})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 8), text="بلا عجلات… بلا آلات!", x=0.5, y=0.14, size=120, fill=Y)
    add(type="card", t0=T.w(0, 8), t1=T.l1(0) + 0.1, text="أثقل من سيارتين", x=0.5, y=0.14, size=100, bg=W_)
    add(type="text", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="+2,000,000", x=0.5, y=0.14, size=150, fill=Y)
    add(type="emoji", t0=T.w(2, 5), t1=T.l1(2) + 0.1, code="274c", anchor="cart", dy=-120, size=150)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="زلاجة الخشب", x=0.5, y=0.14, size=110, bg=(255, 214, 40))
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="كومة رمل!", anchor="heap", dy=-120, size=100, bg=R)
    add(type="text", t0=T.l0(5), t1=T.l1(5) + 0.1, text="ما الحل؟", x=0.5, y=0.14, size=170, fill=Y)
    add(type="emoji", t0=T.l0(5) + 0.1, t1=T.l1(5) + 0.1, code="1f914", x=0.5, y=0.26, size=170)
    add(type="card", t0=T.w(6, 12), t1=T.l1(6) + 0.1, text="قبل 4000 عام", x=0.5, y=0.14, size=105, bg=(255, 214, 40))
    add(type="card", t0=T.w(7, 9), t1=T.l1(7) + 0.1, text="الماء!", anchor="water", dy=-160, size=120, bg=(120, 190, 255))
    add(type="emoji", t0=T.w(7, 10), t1=T.l1(7) + 0.1, code="1f4a7", x=0.8, y=0.15, size=150)
    add(type="card", t0=T.w(8, 4), t1=T.w(8, 6), text="طقوس؟", anchor="sci", dy=-150, size=100, bg=W_)
    add(type="card", t0=T.w(8, 6), t1=T.l1(8) + 0.1, text="المختبر", x=0.5, y=0.14, size=115, bg=G)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="رمل جاف", x=0.5, y=0.14, size=115, bg=R)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="رمل مبلل", x=0.5, y=0.14, size=115, bg=(120, 190, 255))
    add(type="emoji", t0=T.w(10, 7), t1=T.l1(10) + 0.1, code="2705", x=0.8, y=0.24, size=150)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="جاف", anchor="dry", dy=-60, size=95, bg=R)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="مبلل", anchor="wet", dy=-60, size=95, bg=(120, 190, 255))
    add(type="text", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="النصف", x=0.72, y=0.14, size=150, fill=Y)
    add(type="card", t0=T.w(12, 2), t1=T.w(12, 7), text="لا تكثر من الماء", x=0.5, y=0.14, size=100, bg=W_)
    add(type="card", t0=T.w(12, 9), t1=T.l1(12) + 0.1, text="طين!", x=0.5, y=0.14, size=130, bg=R, rot=-5)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(13, 7), t1=T.l1(13) + 0.6, code="1fa99", x=0.5, y=0.25, size=150)
    return O


def sfx(T):
    S = [("rumble", 0.0, -4), ("groan", 0.6, -6), ("thud", T.w(0, 8)), ("thud", T.w(0, 8) + 0.2), ("whoosh", T.l0(1)),
         ("tick", T.l0(1) + 0.25), ("tick", T.l0(1) + 0.5), ("tick", T.l0(1) + 0.75), ("tick", T.l0(1) + 1.0),
         ("ding", T.w(1, 5)), ("dig", T.w(2, 5)), ("thud", T.w(2, 9)), ("boing", T.w(2, 9) + 0.2), ("whoosh", T.l0(3)),
         ("groan", T.w(3, 5), -4), ("dig", T.w(4, 2)), ("dig", T.w(4, 4)), ("thud", T.w(4, 6)), ("sting", T.l0(5)),
         ("whoosh", T.l0(6)), ("ding", T.w(6, 12)), ("pour", T.w(7, 9)), ("ding", T.w(7, 11)), ("pop", T.w(8, 4)),
         ("ding", T.w(8, 6)), ("dig", T.w(9, 3)), ("dig", T.w(9, 5)), ("bubble", T.w(10, 2), -4), ("ding", T.w(10, 7)),
         ("ding", T.w(11, 5)), ("pour", T.w(12, 3)), ("thud", T.w(12, 9)), ("boing", T.w(12, 10)), ("ding", T.l0(13)),
         ("coins", T.w(13, 4))]
    S += [("riser", T.l0(6) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while wheels sink and the heap stops the sledge; stop at «فما الحل»; full + lifted when
    the tomb painting gives the answer; a short lift for the lab proof."""
    return [("muffle", T.l0(2), T.l0(5) - 0.1), ("cut", T.l0(5) + 0.2, T.l0(6)), ("lift", T.l0(6), T.l1(7)),
            ("lift", T.l0(10), T.l1(11))]
