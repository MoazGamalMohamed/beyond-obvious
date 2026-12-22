"""FS-H050 «كيف يبقى بيت الثلج دافئا» — the igloo.

Outside about -40 °C; inside, hunters sleep safely. Packed snow is full of tiny trapped air bubbles, and still air
is a very poor conductor of heat, so body heat stays in. The blocks are laid in a rising spiral, each block leaning
on the one below and beside it, until a key block closes the top of the dome. The entrance is a tunnel dug lower
than the floor: cold air is dense and stays down in the tunnel, warm air is light and stays up in the living space,
so the inside can be tens of degrees warmer than the outside.

Snow ground z = 0, camera on -y.  konigsberg() (the teaser map) is reused by FS-Q050.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_q049 import igloo
except ImportError:      # post.py imports this file outside Blender
    K = PR = igloo = None

HIGHLIGHT = ["بأربعين", "بأمان", "الإيجلو", "فقاعات", "يوصل", "الأجسام", "حلزون", "القمة", "الباب", "أخفض",
             "ثقيل", "خفيف", "بعشرات", "السبعة"]

SNOWY = {"bg": "grad:8fb8e0:e8f2ff", "clouds": False, "vignette": 0.3}
NIGHT = {"bg": "grad:1a2a50:5070a8", "clouds": False, "vignette": 0.4}
ICE = {"bg": "grad:cfe6ff:f4f9ff", "clouds": False, "vignette": 0.2}
SECT = {"bg": "grad:243a66:7d9cc8", "clouds": False, "vignette": 0.35}
MAP = {"bg": "grad:9ad8ff:fff0c8", "clouds": False, "vignette": 0.2}


def snowfield(S, flakes=0):
    K.box("snow", (0, 0, -0.1), (90, 90, 0.2), "white")
    for k in range(5):
        K.sphere("drift%d" % k, (-24 + 12 * k, 26, -3.5), 7, "white", scale=(1.8, 1, 0.6), seg=18, rings=9)
    S.flakes = [K.sphere("fl%d" % k, (0, 0, 0), 0.07, "white", seg=6, rings=4) for k in range(flakes)]


def snow_fall(S, t, cx=0.0, cy=-2.0):
    for k, f in enumerate(S.flakes or []):
        x = cx - 5 + (k * 2.37) % 10
        y = cy + (k * 1.73) % 4.0
        z = 7.0 - ((t * 1.4 + k * 0.61) % 7.0)
        f.location = (x + 0.5 * math.sin(t * 1.3 + k), y, z)


def thermometer(name, loc, level=0.15, s=1.0):
    g = K.empty(name, loc, scale=s)
    K.cyl(name + "_tube", (0, 0, 1.4), 0.16, 2.4, "glass", parent=g, verts=16)
    K.sphere(name + "_bulb", (0, 0, 0.2), 0.3, "red", parent=g, seg=14, rings=8)
    K.cyl(name + "_lvl", (0, 0, 0.3 + 1.2 * level), 0.09, 2.4 * level, "red", parent=g, verts=12)
    for k in range(6):
        K.box(name + "_tk%d" % k, (0.2, 0, 0.5 + 0.38 * k), (0.12, 0.03, 0.03), "ink", parent=g)
    return g


def hunters(S, z=0.0):
    """two hunters lying on a fur bed at the back of the house, and a small lamp."""
    K.box("bed", (0, 0.9, z + 0.18), (3.0, 1.3, 0.36), "camel", bevel=0.05)
    S.hn = []
    for k in range(2):
        b = K.Bean("hn%d" % k, (0.15 + 1.45 * k, 0.9, z + 0.62), body=("navy", "teal")[k], h=0.62)
        b.root.rotation_euler = (0, math.radians(-88), 0)
        S.hn.append(b)
    K.box("fur", (0.55, 0.75, z + 0.62), (2.6, 1.0, 0.2), "camel_d", bevel=0.06)
    S.lamp = K.sphere("lamp", (1.2, 0.2, z + 0.25), 0.16, "orange", seg=10, rings=6)


def sleep(S, t):
    for k, b in enumerate(S.hn or []):
        b.pose(t + 2 * k, blink=False)
        for e, z0 in zip(b.eyes, b.base_eye_z):
            e.scale.z = z0 * 0.12
        for p in b.pupils:
            p.scale.z = 0.1
        b.hip.scale = (1.0, 1.0, 1.0 + 0.04 * math.sin(t * 2.0 + k))


def heat_puffs(S, n, loc, spread, m, name, r=0.16):
    return [K.sphere("%s%d" % (name, k), (loc[0] + spread[0] * ((k * 0.37) % 1 - 0.5),
                                          loc[1] + spread[1] * ((k * 0.61) % 1 - 0.5),
                                          loc[2] + spread[2] * ((k * 0.83) % 1)), r, m, seg=8, rings=5)
            for k in range(n)]


def drift_puffs(puffs, t, base, amp=0.25):
    for k, p in enumerate(puffs):
        x, y, z = base[k]
        p.location = (x + amp * math.sin(t * 1.1 + k * 1.7), y, z + amp * math.sin(t * 0.9 + k * 2.3))


def konigsberg(S, z=0.0, br_m="wood", houses=True):
    """Königsberg map: the river Pregel with two islands, Kneiphof (island) and Lomse (east), between the north and
    south banks, joined by the seven bridges. The map runs along +x; returns (land dict, bridges list); S.nodes
    holds each land's centre and S.bridge_ends each bridge's (land a, land b)."""
    K.box("water", (3, 0, z - 0.06), (60, 60, 0.12), "blue")
    land = dict(
        north=K.join([K.box("north_a", (-8.5, 13.2, z + 0.1), (23.0, 21.6, 0.4), "green"),
                      K.box("north_b", (11.5, 14.0, z + 0.1), (17.0, 20.0, 0.4), "green")], "north"),
        south=K.join([K.box("south_a", (-8.5, -13.2, z + 0.1), (23.0, 21.6, 0.4), "green"),
                      K.box("south_b", (11.5, -14.0, z + 0.1), (17.0, 20.0, 0.4), "green")], "south"),
        east=K.box("east", (6.6, 0, z + 0.1), (6.0, 6.0, 0.4), "weed", bevel=0.2),
        island=K.cyl("island", (-1.0, 0, z + 0.1), 1.4, 0.4, "lime", verts=32))
    land["island"].scale = (1.6, 0.85, 1.0)
    spans = [((-2.2, 1.05), (-2.2, 2.55)), ((0.2, 1.05), (0.2, 2.55)),
             ((-2.2, -1.05), (-2.2, -2.55)), ((0.2, -1.05), (0.2, -2.55)),
             ((1.15, 0.0), (3.75, 0.0)), ((6.6, 2.85), (6.6, 4.15)), ((6.6, -2.85), (6.6, -4.15))]
    S.bridge_ends = [("island", "north"), ("island", "north"), ("island", "south"), ("island", "south"),
                     ("island", "east"), ("north", "east"), ("south", "east")]
    bridges = []
    S.bridge_mid = []
    for k, ((x0, y0), (x1, y1)) in enumerate(spans):
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        lx, ly = abs(x1 - x0) + 0.3, abs(y1 - y0) + 0.3
        bridges.append(K.box("br%d" % k, (cx, cy, z + 0.34), (max(lx, 0.55), max(ly, 0.55), 0.14), br_m,
                             bevel=0.03))
        S.bridge_mid.append((cx, cy, z + 0.42))
    S.nodes = dict(north=(1.0, 4.2, z + 0.3), south=(1.0, -4.2, z + 0.3), island=(-1.0, 0, z + 0.3),
                   east=(6.6, 0, z + 0.3))
    S.houses = []
    if houses:
        spots = [(-4.5, 4.0), (-2.5, 5.0), (3.0, 6.5), (5.0, 5.4), (8.5, 6.0), (-4.5, -4.2), (-1.0, -5.0),
                 (3.5, -6.6), (8.0, -5.6), (5.6, 1.2), (7.6, -1.0), (-1.6, 0.3)]
        for k, (x, y) in enumerate(spots):
            hz = 0.55 + 0.25 * (k % 3)
            hb = K.box("hs%d" % k, (x, y, z + 0.3 + hz / 2), (0.8, 0.7, hz), ("cream", "brick", "stone")[k % 3])
            rf = K.cyl("rf%d" % k, (x, y, z + 0.3 + hz + 0.25), 0.62, 0.5, ("red", "wood_d")[k % 2], verts=4,
                       r2=0.0, rot=(0, 0, math.pi / 4))
            S.houses += [hb, rf]
    S.anchors.update({k: (v[0], v[1], v[2] + 1.0) for k, v in S.nodes.items()})
    return land, bridges


def section(S):
    """the igloo cut in half (front half removed), its floor higher than the entrance tunnel."""
    F = 1.1        # living floor height = outside snow level
    K.box("base", (0, 20, -0.1), (90, 100, 0.2), "white")
    K.box("back", (0, 15.8, F / 2), (60, 30, F), "white")
    K.box("s_far", (-18.0, 0.4, F / 2), (24, 0.8, F), "white")
    K.box("s_roof", (-2.95, 0.4, 1.0), (3.1, 0.8, 0.2), "white")
    K.box("s_in", (14.5, 0.4, F / 2), (31, 0.8, F), "white")
    K.box("tun_back", (-3.7, 0.78, 0.45), (4.6, 0.05, 0.9), "stone")
    K.box("step", (-1.2, 0.4, 0.3), (0.4, 0.8, 0.6), "white")
    igloo(S, "sx", (0, 0, F), r=2.2, rows=6, tunnel=False)
    for b in S.blocks:
        if b.location.y < -0.05:
            K.hide(b, True)
    K.box("floor_mark", (0, 0.4, F + 0.01), (4.2, 0.8, 0.02), "stone")
    S.cold = heat_puffs(S, 9, (-3.6, 0.4, 0.12), (3.6, 0.5, 0.5), "blue", "cold")
    S.warm = heat_puffs(S, 9, (0.0, 0.6, F + 0.8), (3.0, 0.6, 1.2), "orange", "warm")
    S.cold_base = [tuple(p.location) for p in S.cold]
    S.warm_base = [tuple(p.location) for p in S.warm]
    S.anchors.update(tunnel=(-3.7, 0.4, 1.2), floor=(0.0, 0.4, F + 0.3), dome=(0.0, 0.4, F + 2.6),
                     cold=(-3.6, 0.4, 0.4), warm=(0.0, 0.4, F + 1.4))
    return F


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- outside -40; inside the hunters sleep safely: the igloo ----------------
    def b0(S):
        snowfield(S)
        igloo(S, "ig", (0, 0, 0), r=2.2, rows=6, tunnel=True)
        S.front = [b for b in S.blocks if b.location.y < -0.3]
        S.front_order = sorted(S.front, key=lambda b: -b.location.z)
        hunters(S, 0.0)
        S.th = thermometer("th", (-3.6, -1.6, 0), level=0.1, s=0.9)
        S.anchors.update(therm=(-3.6, -1.6, 2.6), inside=(0, 0.8, 1.6), igloo=(0, 0, 3.0))

    def a0(S, u, lt, t):
        snow_fall(S, t)
        sleep(S, t)
        tr = T.w(1, 1)
        for k, b in enumerate(S.front_order):
            K.hide(b, t >= tr + 0.03 * k)
        K.hide(S.tunnel, t >= tr + 0.03 * len(S.front_order))
        if t < tr:
            K.cam_orbit((-0.8, 0, 1.6), 16.0, -18 + 6 * u, 10, 28)
        else:
            f = K.ease(K.seg(t, tr, tr + 1.2))
            K.cam_path(f, dict(target=(-0.8, 0, 1.6), dist=16.0, yaw=-14, pitch=10, lens=28),
                       dict(target=(0, 0.4, 1.2), dist=11.0, yaw=-6, pitch=14, lens=28))
    add(0.0, b0, a0, "hook", NIGHT)

    # ---------------- inside packed snow: tiny trapped air bubbles; still air does not carry heat ----------------
    def b1(S):
        K.box("blk", (0, 0, 1.2), (3.2, 1.6, 2.4), "white", bevel=0.06)
        S.bub = []
        for k in range(26):
            x = -1.35 + (k * 0.731) % 2.7
            z = 0.25 + (k * 0.413) % 1.9
            r = 0.07 + 0.06 * ((k * 0.37) % 1)
            S.bub.append(K.sphere("bb%d" % k, (x, -0.8, z), r, "blue", seg=10, rings=6))
        S.hot = PR.arrow3d("hot", (-4.2, -0.8, 1.2), (-1.7, -0.8, 1.2), "red", r=0.14, head=0.5)
        K.box("bodyheat", (-4.6, -0.8, 1.2), (0.5, 0.5, 0.5), "orange", bevel=0.1)
        S.cold_side = K.box("outside", (4.6, -0.8, 1.2), (0.5, 0.5, 0.5), "navy", bevel=0.1)
        S.anchors.update(block=(0, -0.8, 2.6), bubble=(0.3, -0.8, 1.4), hot=(-3.0, -0.8, 1.8))

    def a1(S, u, lt, t):
        for k, b in enumerate(S.bub):
            g = K.back_out(K.seg(t, T.w(4, 2) + 0.04 * k, T.w(4, 2) + 0.04 * k + 0.4))
            b.scale = (g, g, g)
            K.hide(b, g <= 0.01)
        h = K.ease(K.seg(t, T.w(5, 2), T.w(5, 2) + 0.8))
        K.hide(S.hot, t < T.l0(5))
        S.hot.scale = (1.0, 1.0, 1.0)
        S.hot.location.x = -0.6 * h
        K.cam_orbit((0, 0, 1.2), 10.5, -8 + 10 * u, 8, 28)
    add(T.l0(4), b1, a1, "bubbles", ICE)

    # ---------------- body heat stays in the house ----------------
    def b2(S):
        b0(S)
        for b in S.front:
            K.hide(b, True)
        K.hide(S.tunnel, True)
        S.heat = heat_puffs(S, 10, (0, 0.4, 0.6), (3.0, 0.8, 1.8), "orange", "ht", r=0.14)
        S.heat_base = [tuple(p.location) for p in S.heat]

    def a2(S, u, lt, t):
        snow_fall(S, t)
        sleep(S, t)
        drift_puffs(S.heat, t, S.heat_base, 0.3)
        K.cam_orbit((0, 0.4, 1.2), 11.0, -6 + 8 * u, 14, 28)
    add(T.l0(6), b2, a2, "heat", NIGHT)

    # ---------------- blocks laid in a rising spiral, each leaning on the one below, closed by the key block ----------------
    def b3(S):
        snowfield(S, flakes=0)
        igloo(S, "bl", (0, 0, 0), r=2.2, rows=6, tunnel=False)
        S.cap = S.blocks[-1]
        S.lay = S.blocks[:-1]
        S.builder = K.Bean("builder", (-2.7, -2.6, 0), body="navy", h=1.0, rot=math.radians(-40))
        S.anchors.update(cap=(0, 0, 2.9), wall=(1.6, -1.2, 1.2))

    def a3(S, u, lt, t):
        n = len(S.lay)
        g = K.seg(t, T.l0(7), T.w(9, 1))
        shown = int(round(g * n))
        for k, b in enumerate(S.lay):
            K.hide(b, k >= shown)
        c = K.ease(K.seg(t, T.w(9, 2), T.w(9, 4)))
        K.hide(S.cap, t < T.w(9, 2))
        S.cap.location.z = 2.2 * 0.98 + 2.0 * (1 - c)
        S.builder.pose(t, arms=(1.2, 0.4) if shown < n else (2.2, 2.2), hop=0.15 if t >= T.w(9, 4) else 0.0,
                       look=(0.5, 0.6))
        K.cam_orbit((0, 0, 1.3), 13.0, -30 + 50 * u, 22, 28)
    add(T.l0(7), b3, a3, "spiral", SNOWY)

    # ---------------- the secret: a tunnel lower than the floor; cold air sinks, warm air rises ----------------
    def b4(S):
        S.F = section(S)
        hunters_z = S.F
        K.box("bed2", (0.6, 0.6, hunters_z + 0.18), (2.0, 0.9, 0.36), "camel", bevel=0.05)
        S.sit = K.Bean("sitter", (0.9, 0.7, hunters_z + 0.36), body="navy", h=0.7)
        S.down = PR.arrow3d("down", (-3.4, 0.4, 2.6), (-3.4, 0.4, 1.0), "blue", r=0.12, head=0.4)
        S.up = PR.arrow3d("up", (0.2, 0.4, 1.7), (0.2, 0.4, 3.2), "orange", r=0.12, head=0.4)
        S.outer = PR.arrow3d("lvl", (-5.6, 0.0, 0.05), (-1.4, 0.0, 0.05), "yellow", r=0.06, head=0.25)

    def a4(S, u, lt, t):
        S.sit.pose(t, look=(-0.4, -0.2), brow=0.2)
        K.hide(S.outer, not (T.w(11, 1) <= t < T.l0(12)))
        for k, p in enumerate(S.cold):
            K.hide(p, t < T.w(12, 1) + 0.06 * k)
        for k, p in enumerate(S.warm):
            K.hide(p, t < T.w(13, 1) + 0.06 * k)
        drift_puffs(S.cold, t, S.cold_base, 0.12)
        drift_puffs(S.warm, t, S.warm_base, 0.25)
        K.hide(S.down, not (T.w(12, 2) <= t < T.l0(13)))
        K.hide(S.up, not (T.w(13, 2) <= t < T.l0(14)))
        K.cam_orbit((-1.3, 0.4, 1.5), 11.5, -40 + 6 * u, 12, 28)
    add(T.l0(10), b4, a4, "door", SECT)

    # ---------------- teaser: the seven bridges of Königsberg ----------------
    def bt(S):
        S.land, S.br = konigsberg(S)

    def at(S, u, lt, t):
        for k, b in enumerate(S.br):
            g = K.back_out(K.seg(t, T.w(15, 6) + 0.12 * k, T.w(15, 6) + 0.12 * k + 0.35))
            b.scale = (1.0, 1.0, max(g, 0.01))
            K.hide(b, g <= 0.01)
        K.cam_orbit((2.8, 0, 0), 27.0, 90 - 8 * u, 66, 28)
    add(T.w(15, 5), bt, at, "teaser", MAP)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0), text="كيف يدفئ الثلج؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 4), t1=T.l1(0) + 0.1, text="تحت الصفر بأربعين", anchor="therm", dy=-40, size=92,
        bg=B)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="بأمان", anchor="inside", dy=-60, size=115, bg=G_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="الإيجلو", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="فكيف يدفئ الثلج؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="فقاعات الهواء", anchor="block", dy=-50, size=100, bg=B)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="لا يوصل الحرارة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="حرارة الأجسام", anchor="inside", dy=-80, size=100,
        bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="حلزون", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="قطعة القمة", anchor="cap", dy=-60, size=105, bg=Y_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="الباب", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="أخفض من أرضية البيت", anchor="tunnel", dy=-70,
        size=88, bg=W_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="ثقيل", anchor="cold", dy=-90, size=115, bg=B)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="خفيف", anchor="dome", dy=-40, size=115,
        bg=(255, 170, 90))
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.1, text="أدفأ بعشرات الدرجات", x=0.5, y=0.13, size=95, bg=G_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 5), t1=T.l1(15) + 0.6, text="الجسور السبعة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("pop", T.w(0, 4)), ("whoosh", T.w(1, 1), -8), ("ding", T.w(1, 4)),
            ("stamp", T.w(2, 3)), ("pop", T.l0(3)), ("pop", T.w(4, 3)), ("thud", T.w(5, 3), -6),
            ("pop", T.w(6, 1)), ("pop", T.w(7, 4)), ("thud", T.w(9, 4), -4), ("ding", T.w(9, 4)),
            ("stamp", T.w(10, 4)), ("pop", T.w(11, 2)), ("whoosh", T.w(12, 2), -8), ("whoosh", T.w(13, 2), -8),
            ("ding", T.w(14, 2)), ("ding", T.l0(15)), ("whoosh", T.w(15, 5), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'the bigger secret is the door'; lift on 'tens of degrees warmer'."""
    return [("cut", T.l0(10) - 0.5, T.l0(10)), ("lift", T.l0(14), T.l1(14))]
