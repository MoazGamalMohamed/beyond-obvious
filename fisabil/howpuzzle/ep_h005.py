"""FS-H005 «قناة السويس» — how the canal joined the Red Sea and the Mediterranean.

Facts (checked): dug 1859-1869 (10 years); in the first years Egyptian peasants were conscripted (corvée) and dug by
hand with picks and baskets, tens of thousands at a time, in heat and thirst; many died (estimates vary widely, so no
number is said); from the mid-1860s steam excavators and huge dredgers took over; Napoleon's engineers (Le Père, 1799)
reported the Red Sea about 10 m (~30 ft) higher than the Mediterranean, which would flood the Delta; surveys in the
1840s (~60 years later... the script says "60 years before" the digging: 1799 -> 1859) showed the levels nearly equal,
so the canal has no locks; it uses the Bitter Lakes on its route; opened 17 Nov 1869; London -> Mumbai is ~7,000 km
shorter than around Africa ("thousands of km").
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الأحمر", "المتوسط", "السويس", "عشر", "سنوات", "بأيديهم", "بالفؤوس", "والسلال", "الآلاف", "البخارية",
             "العملاقة", "واحد", "نابليون", "بعشرة", "الدلتا", "الخطأ", "متقاربان", "أهوسة", "المرة", "افتتحت",
             "بآلاف", "مصباحهم", "الجسر"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "desert", "sun": (0.45, -0.6, 0.55)}
HOT = {"bg": "sunset", "sun": (0.2, -0.8, 0.4), "sat": 1.25, "tint": ("ffb070", 0.1)}
MAP = {"bg": "grad:7fd3ff:2f8fe8", "clouds": False}
SIDE = {"bg": "grad:bfe6ff:5aa8e8", "clouds": False}
DUSK = {"bg": "dusk", "sun": (-0.6, 0.5, 0.1), "sat": 1.2}


# ============================ helpers ============================
def ground(size=400, m="sand"):
    K.box("ground", (0, 0, -0.5), (size, size, 1), m)


def blob(name, parts, m, z=0.0):
    obs = [K.sphere("%s%d" % (name, k), (x, y, z), r, m, scale=(1, 1, 0.05), seg=24, rings=8)
           for k, (x, y, r) in enumerate(parts)]
    return K.join(obs, name)


def suez_map(S):
    """top view: sand land, the Mediterranean (top), the Red Sea's Gulf of Suez (bottom), the Bitter Lakes."""
    K.box("land", (0, 0, -0.5), (300, 300, 1), "sand")
    S.med = blob("med", [(-30, 48, 30), (0, 52, 30), (30, 48, 30), (60, 55, 30), (-60, 55, 30)], "water", 0.02)
    S.red = blob("red", [(22 - 16 * f, -110 + 66 * f, 13 - 10.5 * f) for f in [k / 9 for k in range(10)]], "water", 0.02)
    S.lakes = blob("lakes", [(3, -8, 4.5), (5, -15, 3.2)], "water_d", 0.03)
    S.nile = K.cyl_between("nile", (-38, -80, 0.05), (-30, 14, 0.05), 1.1, "water")
    K.sphere("delta", (-30, 26, 0.02), 16, "grass", scale=(1.2, 0.8, 0.04))


def canal_line(name, segs, m="water", r=1.0):
    obs = [K.cyl_between("%s%d" % (name, k), (a[0], a[1], 0.08), (b[0], b[1], 0.08), r, m) for k, (a, b) in enumerate(segs)]
    return obs


CANAL = [((0, 30), (1, 10)), ((1, 10), (3, -4)), ((5, -18), (6, -40))]     # Port Said -> lakes -> Suez


def digger(name, loc, rot=0.0, tool="pick", body="cream"):
    b = K.Bean(name, loc, body=body, h=0.95, rot=rot, skin="skin2", hair="black")
    if tool == "pick":
        K.cyl(name + "_pick", (0, 0, -0.55), 0.04, 1.1, "wood_d", parent=b.arms[1])
        K.box(name + "_pickh", (0, 0, -1.1), (0.7, 0.1, 0.12), "metal", parent=b.arms[1])
    else:
        K.cyl(name + "_bsk", (0, 0, 0.55), 0.38, 0.35, "wood", parent=b.head, r2=0.45)
    return b


def trench(name, x0, x1, w=6.0, d=2.0):
    """a trench along x cut into the ground: floor at -d, ground slabs either side (top 0), spoil banks."""
    K.box(name + "_floor", (0, 0, -d - 0.5), (400, w + 0.2, 1.0), "sand_d")
    for sd in (-1, 1):
        K.box(name + "_side%d" % sd, (0, sd * (w / 2 + 100), -(d + 1) / 2), (400, 200, d + 1), "sand")
    for sd in (-1, 1):
        K.sphere(name + "_bank%d" % sd, ((x0 + x1) / 2, sd * (w / 2 + 1.2), 0.0), 1.0, "sand_d",
                 scale=(abs(x1 - x0) / 2, 1.6, 0.9))


def ship(name, loc, rot=0.0, col="red", s=1.0):
    root = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    K.box(name + "_hull", (0, 0, 0.7), (3.2, 12, 1.6), col, parent=root, bevel=0.3)
    K.box(name + "_deck", (0, 1.5, 2.0), (2.6, 5, 1.2), "white", parent=root)
    K.cyl(name + "_fun", (0, 2.0, 3.3), 0.5, 1.6, "dark", parent=root)
    K.cyl(name + "_mast", (0, -3.5, 3.0), 0.08, 4.0, "wood_d", parent=root)
    K.box(name + "_flag", (0.4, -3.5, 4.6), (0.8, 0.05, 0.5), "green", parent=root)
    return root


def dredger(name, loc, rot=0.0):
    """steam bucket dredger: a hull, a sloping ladder, a loop of buckets that turns, a funnel that puffs."""
    root = K.empty(name, loc, rot=(0, 0, rot))
    K.box(name + "_hull", (0, 0, 0.8), (5.5, 10, 1.8), "navy", parent=root, bevel=0.25)
    K.box(name + "_house", (0, 2.5, 2.6), (4, 3.5, 1.8), "cream", parent=root)
    K.cyl(name + "_fun", (0, 3.0, 4.5), 0.55, 2.2, "dark", parent=root)
    lad = K.empty(name + "_lad", (0, -1.5, 4.0), root, rot=(math.radians(55), 0, 0))
    K.box(name + "_ladb", (0, 0, -4.0), (0.8, 0.4, 9.0), "steel", parent=lad)
    buckets = []
    for k in range(10):
        bk = K.box(name + "_bk%d" % k, (0, -0.5, 0), (1.2, 0.8, 0.7), "orange", parent=lad, bevel=0.08)
        buckets.append(bk)
    return root, lad, buckets


def run_buckets(buckets, t):
    n = len(buckets)
    for k, bk in enumerate(buckets):
        p = ((t * 0.25) + k / n) % 1.0
        if p < 0.5:
            z, y = 0.3 - 8.6 * (p / 0.5), -0.55
        else:
            z, y = -8.3 + 8.6 * ((p - 0.5) / 0.5), 0.55
        bk.location = (0, y, z)


def side_seas(S, dz_red=0.0):
    """side view (cut face y = 0): Mediterranean on the left, desert in the middle, the Red Sea on the right."""
    K.box("rock", (0, 10, -23), (80, 20, 40), "clay")
    K.box("desert_mid", (0, 10, -1.5), (14, 20, 3.0), "sand")
    K.box("shore_l", (-27, 10, -1.5), (24, 20, 3.0), "sand")
    K.box("shore_r", (27, 10, -1.5), (24, 20, 3.0), "sand")
    S.medw = K.box("med_w", (-11, 10, -1.5), (8, 20, 3.0), "water")
    S.redw = K.box("red_w", (11, 10, -3.0 + (3.0 + dz_red) / 2), (8, 20, 3.0 + dz_red), "water")
    S.red_h0 = 3.0 + dz_red
    S.anchors.update(med=(-11, 0, 1.0), red=(11, 0, 1.0 + dz_red), mid=(0, 0, 4))


def set_red(S, dz):
    S.redw.scale.z = (3.0 + dz) / S.red_h0
    S.redw.location.z = -3.0 + (3.0 + dz) / 2


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 1 hook: two seas, a desert between; a cut appears
    def b(S):
        suez_map(S)
        S.cut = canal_line("cut", CANAL, "water", 1.4)
        for o in S.cut:
            o.scale = (1, 1, 0.02)
        S.anchors.update(med=(0, 46, 1), red=(14, -62, 1))
    def a(S, u, lt, t):
        K.cam_path(u, P((4, -6, 0), 150, 0, 88, 30), P((3, -6, 0), 115, 0, 86, 30))
        for k, o in enumerate(S.cut):
            g = K.ease(K.seg(t, T.w(0, 6) + 0.35 * k, T.w(0, 6) + 0.35 * k + 0.4))
            o.scale.z = max(0.02, g)
            K.hide(o, g < 0.03)
    add(0.0, b, a, "map", MAP)

    # 2 the Suez Canal, ten years of digging
    def b(S):
        ground()
        K.box("canal", (0, 0, -0.45), (12, 400, 1.0), "water")
        for sd in (-1, 1):
            K.box("bank%d" % sd, (sd * 6.6, 0, 0.0), (1.2, 400, 0.6), "sand_d")
        S.sh = ship("ship", (0, -30, 0.1))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -15, 3), 34, -40, 14, 26), P((0, 5, 3), 30, -20, 10, 26))
        S.sh.location.y = -30 + 30 * u
    add(T.l0(1), b, a, "canal", DAY)

    # 3 the first years: Egyptian peasants by hand, with picks and baskets
    def b(S):
        trench("tr", -12, 12, 6, 0.8)
        rnd = random.Random(3)
        S.diggers = [digger("dg%d" % k, (-6 + 1.7 * k + rnd.uniform(-0.3, 0.3), rnd.uniform(-1.6, 1.6), -0.8), rot=rnd.uniform(-0.5, 0.5),
                            tool="pick" if k % 2 == 0 else "basket") for k in range(8)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.0), 13, -40, 22, 28), P((0, 0, 0.0), 10, -20, 18, 28))
        for k, d in enumerate(S.diggers):
            if k % 2 == 0:
                sw = 0.5 + 0.5 * math.sin(t * 7 + k)
                d.pose(t + k, arms=(0.25, 0.3), arms_fwd=(0, -2.4 + 2.6 * sw), lean=0.2 * sw, brow=-0.5)
            else:
                d.pose(t + k, arms=(2.6, 2.6), hop=0.25, brow=-0.3)
                d.root.location.x += 0.0
    add(T.l0(2), b, a, "hands", HOT)

    # 4 tens of thousands together, in heat and thirst; many died
    def b(S):
        trench("tr", -60, 60, 8, 1.0)
        rnd = random.Random(7)
        S.crowd = [digger("cr%d" % k, (-6 + 1.1 * k + rnd.uniform(-0.4, 0.4), rnd.uniform(-3, 3), -1.0), rot=rnd.uniform(-1, 1),
                          tool="pick" if k % 3 else "basket") for k in range(60)]
        S.sun = K.sphere("sun", (160, 30, 45), 10, "yellow")
    def a(S, u, lt, t):
        if t < T.w(3, 10):
            K.cam_path(K.seg(t, T.l0(3), T.w(3, 10)), P((2, 0, 0), 16, -105, 16, 28), P((10, 0, 0), 20, -100, 18, 28))
        else:
            K.cam_path(K.seg(t, T.w(3, 10), T.l1(3)), P((10, 0, 0), 22, -95, 24, 28), P((14, 0, 0), 26, -95, 28, 28))
        slow = 0.3 if t > T.w(3, 10) else 1.0
        for k, d in enumerate(S.crowd):
            sw = 0.5 + 0.5 * math.sin(t * 6 * slow + k)
            d.pose(t + k, arms=(0.25, 0.3), arms_fwd=(0, -2.4 + 2.6 * sw), brow=-0.6)
    add(T.l0(3), b, a, "crowd", HOT)

    # 5 then the steam machines and giant dredgers scooping sand and mud from the bed
    def b(S):
        ground(); K.box("canal", (0, 0, -0.45), (14, 400, 1.0), "water")
        S.dr, S.lad, S.bk = dredger("dr", (0, 0, 0.1), rot=math.pi / 2)
        S.puffs = [K.sphere("puff%d" % k, (0, 0, 0), 0.6, "white", seg=10, rings=6) for k in range(6)]
        S.anchors["fun"] = (0, 0, 6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.5), 26, -55, 14, 26), P((0, 0, 2.5), 22, -40, 10, 26))
        run_buckets(S.bk, t)
        for k, p in enumerate(S.puffs):
            ph = (t * 0.6 + k / 6) % 1.0
            p.location = (-3.0 - 2.5 * ph, 0.0, 6.0 + 4 * ph)
            p.scale = (0.5 + 1.2 * ph,) * 3
    add(T.l0(4), b, a, "dredger", DAY)

    # 6 the big question: are the two seas at the same level? (side view)
    def b(S):
        side_seas(S, 0.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4), 70, 0, 4, 28), P((0, 0, 3), 62, 0, 4, 28))
        set_red(S, 1.2 * math.sin(t * 3) * K.seg(t, T.w(5, 4), T.w(5, 5)))
    add(T.l0(5), b, a, "level_q", SIDE)

    # 7 Napoleon's engineers: the Red Sea is 10 m higher!
    def b(S):
        side_seas(S, 0.0)
        S.eng = [K.Bean("eng%d" % k, (x, 2.0, 0), body=("navy", "blue")[k], h=1.4, hat="tophat") for k, x in enumerate((-2.5, 2.5))]
        S.tri = K.empty("tripod", (0, 2.0, 0))
        for k in range(3):
            a_ = 2 * math.pi * k / 3
            K.cyl_between("leg%d" % k, (0.6 * math.cos(a_), 0.6 * math.sin(a_), 0), (0, 0, 2.0), 0.05, "wood", parent=S.tri)
        K.box("scope", (0, 0, 2.2), (0.3, 0.9, 0.3), "gold", parent=S.tri)
    def a(S, u, lt, t):
        K.cam_path(K.seg(t, T.l0(6), T.w(6, 9)), P((0, 0, 1.5), 13, 0, 6, 28), P((0, 0, 4), 66, 0, 4, 28))
        set_red(S, 10.0 * K.ease(K.seg(t, T.w(6, 9), T.w(6, 12))))
        for k, e in enumerate(S.eng):
            e.pose(t + k, brow=0.6 if t > T.w(6, 9) else -0.2, arms=(0.3, 1.6 if k == 0 else 0.3), mouth=0.3)
    add(T.l0(6), b, a, "napoleon", SIDE)

    # 8 if true: the Red Sea would rush in and drown the Delta
    def b(S):
        K.box("rock", (0, 10, -23), (80, 20, 40), "clay")
        K.box("delta_l", (-23, 10, -1.5), (32, 20, 3.0), "grass")
        K.box("desert_mid", (0, 10, -1.5), (14, 20, 3.0), "sand")
        K.box("shore_r", (27, 10, -1.5), (24, 20, 3.0), "sand")
        S.redw = K.box("red_w", (11, 10, 3.5), (8, 20, 13.0), "water")
        S.wave = K.box("wave", (6.5, 10, 0.9), (1.0, 19.6, 1.8), "water")
        S.palms = [PR.tree("pt%d" % k, (-16 + 3.2 * k, 4, 0), h=2.5, seed=k) for k in range(4)]
        S.anchors.update(delta=(-13, 0, 2), red=(11, 0, 10))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3), 66, 0, 5, 28), P((-4, 0, 3), 60, 0, 5, 28))
        g = K.ease(K.seg(t, T.w(7, 3), T.w(7, 6)))
        S.wave.scale.x = max(0.02, 23 * g)
        S.wave.location.x = 7.0 - 23 * g / 2
        K.hide(S.wave, g < 0.01)
        sc = 1 - 0.6 * g
        S.redw.scale.z = sc
        S.redw.location.z = -3.0 + 13 * sc / 2
    add(T.l0(7), b, a, "flood", dict(SIDE, bg="grad:ffb0a0:7a2a3a"))

    # 9 new measurements found the mistake: the two seas are nearly level
    def b(S):
        side_seas(S, 10.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4), 66, 0, 5, 28), P((0, 0, 2), 60, 0, 4, 28))
        set_red(S, 10.0 * (1 - K.ease(K.seg(t, T.w(8, 3), T.w(8, 5)))))
    add(T.l0(8), b, a, "fix", SIDE)

    # 10 so: no locks — ships pass on the same water from sea to sea
    def b(S):
        ground()
        K.box("canal", (0, 0, -0.45), (12, 400, 1.0), "water")
        S.ships = [ship("sh%d" % k, (0, -40 + 24 * k, 0.1), col=("red", "blue", "green")[k], s=0.8) for k in range(3)]
        S.gate = [K.box("gate%d" % sd, (sd * 3, 0, 2.0), (6, 0.8, 5), "wood_d") for sd in (-1, 1)]
        S.anchors["gate"] = (0, 0, 5)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2), 40, -35, 16, 26), P((0, 8, 2), 36, -25, 14, 26))
        gone = K.ease(K.seg(t, T.w(9, 3), T.w(9, 3) + 0.5))
        for sd, gt in zip((-1, 1), S.gate):
            gt.location.x = sd * (3 + 8 * gone)
            gt.location.z = 2.0 - 6 * gone
        for k, sh in enumerate(S.ships):
            sh.location.y = -40 + 24 * k + 18 * K.seg(t, T.w(9, 4), T.l1(9))
    add(T.l0(9), b, a, "nolocks", DAY)

    # 11 on its way it used the Bitter Lakes: less to dig (map)
    def b(S):
        suez_map(S)
        S.cut = canal_line("cut", CANAL, "water", 1.4)
        S.ring = K.torus("lring", (4, -11, 0.3), 9, 0.4, "yellow")
        S.anchors["lakes"] = (4, -11, 1)
    def a(S, u, lt, t):
        K.cam_path(u, P((3, -5, 0), 90, 0, 88, 30), P((4, -10, 0), 55, 0, 86, 30))
        S.ring.scale = (max(0.02, K.back_out(K.seg(t, T.w(10, 4), T.w(10, 4) + 0.4))),) * 3
    add(T.l0(10), b, a, "lakes", MAP)

    # 12 at last it opened and the first ships passed
    def b(S):
        ground()
        K.box("canal", (0, 0, -0.45), (12, 400, 1.0), "water")
        S.ships = [ship("sh%d" % k, (0, -50 + 16 * k, 0.1), col=("red", "navy", "green", "orange")[k], s=0.7) for k in range(4)]
        S.crowd = [K.Bean("c%d" % k, (sd * 8.5, -12 + 3 * (k // 2), 0), body=("pink", "yellow", "teal", "purple")[k % 4],
                          h=1.0, rot=-sd * 1.57) for k, sd in enumerate([-1, 1] * 6)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -6, 2), 30, -30, 12, 26), P((0, 0, 2), 26, -15, 10, 26))
        for k, sh in enumerate(S.ships):
            sh.location.y = -50 + 16 * k + 22 * u
        for k, c in enumerate(S.crowd):
            c.pose(t + k * 0.3, hop=0.5, arms=(2.4, 2.4), brow=1.0, mouth=0.5)
    add(T.l0(11), b, a, "opening", DUSK)

    # 13 Europe to Asia: thousands of km shorter (around Africa vs through Suez)
    def b(S):
        K.box("ocean", (0, 0, -0.5), (600, 600, 1), "water")
        blob("africa", [(0, -20, 40), (10, -60, 34), (20, -100, 22), (-15, 5, 30)], "grass_d")
        blob("europe", [(-30, 80, 26), (0, 75, 22), (25, 85, 20)], "grass")
        blob("asia", [(90, 40, 50), (120, 0, 40), (70, 70, 30)], "sand_d")
        far = [(-50, 60), (-70, 0), (-60, -80), (-10, -140), (50, -110), (80, -40), (95, -5)]
        near = [(-10, 60), (22, 30), (40, 5), (70, -5), (95, -5)]
        S.far = [K.cyl_between("rf%d" % k, (a[0], a[1], 1), (b[0], b[1], 1), 1.6, "red") for k, (a, b) in enumerate(zip(far, far[1:]))]
        S.near = [K.cyl_between("rn%d" % k, (a[0], a[1], 1.2), (b[0], b[1], 1.2), 1.8, "lime") for k, (a, b) in enumerate(zip(near, near[1:]))]
        S.anchors.update(far=(-60, -80, 2), near=(40, 5, 2))
    def a(S, u, lt, t):
        K.cam_orbit((15, -20, 0), 330, 0, 89, 30)
        for k, o in enumerate(S.far):
            o.scale.z = max(0.02, K.seg(t, T.w(12, 2) + 0.25 * k, T.w(12, 2) + 0.25 * k + 0.25))
        for k, o in enumerate(S.near):
            o.scale.z = max(0.02, K.seg(t, T.w(12, 5) + 0.2 * k, T.w(12, 5) + 0.2 * k + 0.2))
    add(T.l0(12), b, a, "route", MAP)

    # 14 tomorrow's puzzle: four people, a dark bridge, one lamp
    def b(S):
        K.box("chasm", (0, 0, -20), (200, 200, 1), "navy")
        K.box("bridge", (0, 0, -0.2), (30, 2.4, 0.4), "wood")
        for x in range(-14, 15, 2):
            K.cyl("post%d" % x, (x, 1.1, 0.6), 0.06, 1.2, "wood_d")
        S.people = [K.Bean("p%d" % k, (-12 + 1.4 * k, 0, 0), body=("red", "blue", "green", "purple")[k], h=0.9) for k in range(4)]
        S.lamp = K.sphere("lamp", (-12, -0.6, 1.4), 0.25, "yellow")
    def a(S, u, lt, t):
        K.cam_path(u, P((-9, 0, 1), 12, -40, 14, 28), P((-6, 0, 1), 16, -20, 12, 28))
        for k, p in enumerate(S.people):
            p.pose(t + k, brow=-0.4, look=(1, 0))
    add(T.w(13, 4), b, a, "teaser", {"bg": "night", "clouds": False, "vignette": 0.45})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 6), text="عبر رمال الصحراء", x=0.5, y=0.12, size=110, fill=Y)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="البحر الأحمر", anchor="red", dy=-60, size=80, bg=R)
    add(type="card", t0=T.w(0, 4), t1=T.l1(0) + 0.1, text="البحر المتوسط", anchor="med", dy=40, size=80, bg=W_)
    add(type="card", t0=T.w(1, 1), t1=T.w(1, 3), text="قناة السويس", x=0.5, y=0.14, size=120, bg=(255, 214, 40))
    add(type="text", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="عشر سنوات", x=0.5, y=0.14, size=120, fill=W_)
    add(type="card", t0=T.w(2, 6), t1=T.l1(2) + 0.1, text="بالفؤوس والسلال", x=0.5, y=0.14, size=100, bg=W_)
    add(type="card", t0=T.w(3, 3), t1=T.w(3, 7), text="عشرات الآلاف", x=0.5, y=0.14, size=115, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(3, 8), t1=T.w(3, 10), code="1f525", x=0.3, y=0.15, size=150)
    add(type="emoji", t0=T.w(3, 9), t1=T.w(3, 10), code="1f4a7", x=0.7, y=0.15, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="الآلات البخارية", x=0.5, y=0.14, size=105, bg=W_)
    add(type="text", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="مستوى واحد؟", x=0.5, y=0.14, size=125, fill=Y)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="البحر المتوسط", anchor="med", dy=-50, size=70, bg=W_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="البحر الأحمر", anchor="red", dy=-50, size=70, bg=R)
    add(type="emoji", t0=T.w(5, 5), t1=T.l1(5) + 0.1, code="2753", anchor="mid", dy=-40, size=150)
    add(type="card", t0=T.w(6, 1), t1=T.w(6, 7), text="قبل 60 عاما", x=0.5, y=0.14, size=110, bg=(255, 214, 40))
    add(type="card", t0=T.w(6, 9), t1=T.l1(6) + 0.1, text="10 أمتار", anchor="red", dy=-90, size=120, bg=R)
    add(type="emoji", t0=T.w(7, 6), t1=T.l1(7) + 0.1, code="1f30a", x=0.3, y=0.15, size=170)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="الدلتا", anchor="delta", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.w(8, 5), text="الخطأ!", x=0.5, y=0.14, size=140, bg=R, rot=-5)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="متقاربان", anchor="mid", dy=-40, size=110, bg=G)
    add(type="card", t0=T.w(9, 2), t1=T.w(9, 4), text="بلا أهوسة", x=0.5, y=0.14, size=120, bg=G)
    add(type="emoji", t0=T.w(9, 3), t1=T.w(9, 4) + 0.3, code="274c", anchor="gate", dy=-40, size=170)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="البحيرات المرة", anchor="lakes", dy=-120, size=95, bg=(255, 214, 40))
    add(type="text", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="افتتحت القناة", x=0.5, y=0.14, size=120, fill=Y)
    add(type="emoji", t0=T.w(11, 4), t1=T.l1(11) + 0.1, code="1f389", x=0.8, y=0.24, size=160)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="من أوروبا إلى آسيا", x=0.5, y=0.12, size=100, bg=W_)
    add(type="text", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="آلاف الكيلومترات", x=0.5, y=0.23, size=105, fill=G)
    add(type="card", t0=T.w(12, 7), t1=T.l1(12) + 0.1, text="أقصر", x=0.5, y=0.33, size=110, bg=G)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    S = [("splash", 0.2, -4), ("whoosh", T.w(0, 6)), ("pour", T.w(0, 6) + 0.2, -6), ("ding", T.w(1, 1)), ("tick", T.w(1, 5)),
         ("tick", T.w(1, 6)), ("dig", T.w(2, 3)), ("dig", T.w(2, 3) + 0.5), ("dig", T.w(2, 7)), ("dig", T.w(2, 7) + 0.4),
         ("rumble", T.l0(3), -6), ("dig", T.w(3, 1)), ("dig", T.w(3, 2)), ("groan", T.w(3, 10), -8),
         ("pump", T.w(4, 2), -2), ("clang", T.w(4, 7)), ("clang", T.w(4, 8)), ("sting", T.w(5, 3)),
         ("ding", T.w(6, 1)), ("boom", T.w(6, 11), -4), ("rumble", T.w(7, 3)), ("splash", T.w(7, 6)),
         ("stamp", T.w(8, 3)), ("ding", T.w(8, 5)), ("clang", T.w(9, 3)), ("whoosh", T.w(9, 4)), ("pop", T.w(10, 4)),
         ("ding", T.w(11, 2)), ("laugh", T.w(11, 4), -6), ("whoosh", T.w(12, 2)), ("ding", T.w(12, 6)),
         ("ding", T.l0(13)), ("riser", T.w(13, 4), -4)]
    S += [("riser", T.l0(8) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled through the hard years (heat, thirst, deaths); muffled again under Napoleon's warning and
    the flood; stop; full + lifted when new measurements find the mistake."""
    return [("muffle", T.l0(3), T.l0(4) - 0.1), ("muffle", T.l0(6), T.l0(8) - 0.7), ("cut", T.l0(8) - 0.7, T.l0(8)),
            ("lift", T.l0(8), T.l1(9)), ("lift", T.l0(11), T.l1(11))]
