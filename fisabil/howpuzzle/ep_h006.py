"""FS-H006 «معبد أبو سمبل» — how the rock temple of Ramses II was cut up and lifted above Lake Nasser.

Facts (checked: UNESCO "The Rescue of Nubian Monuments", National Geographic Jul-Aug 2019): carved for Ramses II about
3,200 years ago (13th c. BC); the High Dam's lake would have drowned it; international campaign 1964-1968; the two
temples were cut into ~1,036 blocks (plus the surrounding rock), average ~20 t, delicate faces cut with hand saws;
moved about 65 m up and 200 m back from the river, same orientation (facing east); a concrete dome covered with rock
recreates the mountain; twice a year (about Feb 22 / Oct 22) the sunrise reaches the statues in the sanctuary, one
day later than before the move. Spoken script avoids the exact numbers that vary between sources except "more than a
thousand" and "twenty tonnes on average".
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401  (registers water, limestone, ... materials)
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["تنقل", "المعبد", "تغرقه", "رمسيس", "سمبل", "آلاف", "السد", "العالي", "تصدق", "ألف", "قطعه", "عشرون",
             "الأطنان", "اليدويه", "سر", "مرتين", "الشمس", "التماثيل", "مال", "الأبد", "الهضبة", "الشرق", "قبة",
             "الخرسانة", "يوما", "إبريقان", "أربعة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "desert", "sun": (0.5, -0.6, 0.5)}
DAWN = {"bg": "sunset", "sun": (0.9, -0.2, 0.15), "sat": 1.2}
SIDE = {"bg": "grad:bfe6ff:5aa8e8", "clouds": False}
INSIDE = {"bg": "grad:0a0610:1c1022", "clouds": False, "vignette": 0.5}
MAP = {"bg": "grad:7fd3ff:2f8fe8", "clouds": False}


# ============================ helpers ============================
def statue(name, loc, s=1.0, m="limestone", face=False):
    """seated colossus: throne, legs, torso, head with nemes headdress, double crown."""
    r = K.empty(name, loc, scale=s)
    parts = [K.box(name + "_seat", (0, 0.5, 1.2), (2.2, 1.6, 2.4), "stone_d", parent=r),
             K.box(name + "_legs", (0, -0.6, 1.0), (1.5, 1.6, 2.0), m, parent=r),
             K.box(name + "_torso", (0, 0.1, 3.2), (1.6, 1.0, 2.4), m, parent=r),
             K.cyl(name + "_nemes", (0, 0.1, 4.9), 1.05, 1.4, "gold", parent=r, r2=0.55, verts=4,
                   rot=(0, 0, math.pi / 4)),
             K.sphere(name + "_head", (0, -0.15, 4.85), 0.6, m, parent=r, scale=(1, 0.9, 1.15)),
             K.cyl(name + "_crown", (0, 0.1, 6.0), 0.5, 1.2, "white", parent=r, r2=0.25)]
    if face:
        for sd in (-1, 1):
            K.sphere(name + "_eye%d" % sd, (sd * 0.22, -0.68, 4.95), 0.09, "dark", parent=r)
    return r


def temple(S, x=0.0, z=0.0, n=4, cliff=True):
    """the great temple's front: a cliff of rock, four colossi, a dark door in the middle."""
    if cliff:
        K.box("cliff", (x, 6.5, z + 7), (22, 9, 14), "clay")
    S.kings = [statue("king%d" % k, (x + xx, 0.9, z), 0.85) for k, xx in enumerate((-6.6, -2.7, 2.7, 6.6)[:n])]
    S.door = K.box("door", (x, 1.98, z + 2.0), (1.5, 0.1, 4.0), "dark")
    S.anchors.update(temple=(x, 0, z + 10), door=(x, 1.8, z + 3))


def corridor():
    """the temple's hall seen from above with the mountain cut away: rock on both sides, a long floor, the back wall."""
    K.box("floor", (0, 19, -0.5), (6.2, 38, 1.0), "stone_d")
    for sd in (-1, 1):
        K.box("rock%d" % sd, (sd * 23, 19, 0.0), (40, 38, 8.4), "clay")
    K.box("back", (0, 40.5, 0.0), (86, 5, 8.4), "clay")


def ground(m="sand", size=400):
    K.box("ground", (0, 0, -0.5), (size, size, 1), m)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 0 hook: the temple cut in the mountain, and the water rising toward it
    def b(S):
        ground()
        temple(S)
        S.water = K.box("water", (0, -60, -0.6), (400, 120, 1.0), "water")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 5), 42, -10, 6), P((0, 0, 4), 30, 8, 4))
        S.water.location.z = -0.6 + 5.0 * K.ease(K.seg(t, T.w(0, 8), T.l1(0)))
        S.water.location.y = -60 + 56 * K.ease(K.seg(t, T.w(0, 8), T.l1(0)))
    add(0.0, b, a, "hook", DAY)

    # 1 south of Egypt: map with the Nile, the pin at Abu Simbel
    def b(S):
        K.box("land", (0, 0, -0.5), (300, 300, 1), "sand")
        pts = [(-4, 60), (2, 30), (-3, 0), (6, -30), (10, -60)]
        K.join([K.cyl_between("nile%d" % k, (a[0], a[1], 0.05), (b_[0], b_[1], 0.05), 1.4, "water")
                for k, (a, b_) in enumerate(zip(pts, pts[1:]))], "nile")
        K.sphere("delta", (-4, 66, 0.02), 14, "grass", scale=(1.2, 0.7, 0.04))
        S.pin = K.empty("pin", (9, -52, 0))
        K.sphere("pin_b", (0, 0, 4.5), 1.6, "red", parent=S.pin)
        K.cyl("pin_s", (0, 0, 2), 0.3, 4, "red", parent=S.pin, r2=0.05)
        S.anchors.update(pin=(9, -52, 7), cairo=(-4, 52, 1))
    def a(S, u, lt, t):
        K.cam_path(u, P((2, -10, 0), 120, 0, 88), P((8, -45, 0), 55, 0, 80))
        S.pin.scale = (max(0.02, K.back_out(K.seg(t, T.w(1, 1), T.w(1, 1) + 0.4))),) * 3
    add(T.l0(1), b, a, "map", MAP)

    # 2 carved by Egyptians into the mountain, more than 3,000 years ago
    def b(S):
        ground()
        temple(S)
        S.carvers = [K.Bean("cv%d" % k, (x, -1.2, 0), body="cream", h=0.9, hair="black", skin="skin2") for k, x in
                     enumerate((-7.5, -5.5, 3.0, 5.6, 7.6))]
        for k, c in enumerate(S.carvers):
            K.cyl(c.root.name + "_ch", (0, 0, -0.45), 0.04, 0.6, "metal", parent=c.arms[1])
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.5), 22, -25, 8), P((0, 0, 3), 26, -10, 8))
        for k, c in enumerate(S.carvers):
            sw = 0.5 + 0.5 * math.sin(t * 8 + k)
            c.root.rotation_euler.z = math.pi
            c.pose(t + k, arms=(0.3, 0.3), arms_fwd=(0, -1.8 + 1.4 * sw), brow=-0.2)
    add(T.l0(2), b, a, "carve", {"bg": "desert", "sun": (0.5, -0.6, 0.5), "tint": ("ffcf8a", 0.12)})

    # 3 the High Dam: its lake would drown the temple (side view)
    def b(S):
        K.box("rock", (0, 10, -23), (80, 20, 40), "clay")
        K.box("bank_r", (14, 10, 4), (10, 20, 14), "clay")
        S.dam = K.box("dam", (-10, 10, 4), (3, 20, 14), "stone_d")
        S.lake = K.box("lake", (2, 10, -1.5), (21.6, 19.6, 3), "water")
        S.mini = K.box("mini", (8.2, 3.0, 0.6), (2.4, 0.4, 1.2), "limestone")
        K.box("mini_door", (8.2, 2.75, 0.4), (0.4, 0.1, 0.8), "dark")
        S.anchors.update(dam=(-10, 0, 12), mini=(8.2, 0, 2), lake=(2, 0, 4))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4), 58, 0, 4), P((2, 0, 4), 52, 0, 4))
        g = K.ease(K.seg(t, T.w(3, 6), T.l1(3)))
        h = 3 + 9 * g
        S.lake.scale.z = h / 3
        S.lake.location.z = -3 + h / 2
    add(T.l0(3), b, a, "dam", SIDE)

    # 4 the whole world rushed to help
    def b(S):
        K.box("sea", (0, 0, -0.5), (300, 300, 1), "water")
        S.globe = K.sphere("globe", (0, 0, 6), 6, "water", seg=32, rings=16)
        S.conts = [K.sphere("cont%d" % k, (6 * math.cos(a_), 6 * math.sin(a_) * 0.2, 6 + 6 * math.sin(a_) * 0.5), 2.2,
                            "grass", scale=(1, 1, 0.6)) for k, a_ in enumerate((0.3, 1.5, 2.6, 4.0, 5.2))]
        S.helpers = [K.Bean("hp%d" % k, (11 * math.cos(2 * math.pi * k / 10), 11 * math.sin(2 * math.pi * k / 10), 0),
                            body=("red", "blue", "green", "orange", "purple", "teal", "yellow", "pink", "navy", "lime")[k],
                            h=1.6, hat="helmet") for k in range(10)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4), 48, -20, 24), P((0, 0, 4), 44, 20, 20))
        S.globe.rotation_euler.z = t * 0.6
        for k, h in enumerate(S.helpers):
            ang = 2 * math.pi * k / 10
            rr = 18 - 7 * K.ease(K.seg(t, T.l0(4) + 0.1 * k, T.w(4, 3)))
            h.root.location = (rr * math.cos(ang), rr * math.sin(ang), 0)
            h.root.rotation_euler.z = ang + math.pi / 2
            h.pose(t + k, hop=0.3, arms=(0.4, 0.4), brow=0.5)
    add(T.l0(4), b, a, "world", {"bg": "sky", "sun": (0.4, -0.6, 0.5)})

    # 5 cut into more than a thousand blocks (the cliff front as a wall of blocks that open at the cuts)
    def b(S):
        ground()
        S.blocks = []
        for i in range(10):
            for j in range(6):
                bk = K.box("bk%d_%d" % (i, j), (-11.25 + 2.5 * i, 2.5, 1.1 + 2.2 * j), (2.46, 3.0, 2.16), "clay")
                S.blocks.append((bk, i, j))
        S.kings = [statue("king%d" % k, (xx, 0.2, 0), 0.9) for k, xx in enumerate((-8, -3.8, 3.8, 8))]
        S.door = K.box("door", (0, 0.96, 2.2), (2.2, 0.1, 4.4), "dark")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 6), 34, -15, 6), P((0, 0, 6), 30, 10, 6))
        g = K.ease(K.seg(t, T.w(5, 0), T.w(5, 10)))
        for bk, i, j in S.blocks:
            bk.location = (-11.25 + 2.5 * i + 0.35 * g * (i - 4.5), 2.5 + 0.6 * g * ((i + j) % 2), 1.1 + 2.2 * j + 0.3 * g * j)
        for k, kg in enumerate(S.kings):
            kg.location.y = 0.2 - 0.6 * g * (k % 2)
    add(T.l0(5), b, a, "cut", DAY)

    # 6 a block of about twenty tonnes on the crane hook
    def b(S):
        ground()
        K.box("mast", (-6, 4, 7), (0.8, 0.8, 14), "orange")
        K.box("jib", (-1, 4, 14.2), (12, 0.6, 0.6), "orange")
        S.hook = K.empty("hook", (3.5, 4, 13.9))
        S.cable = K.cyl("cable", (0, 0, -3), 0.06, 6, "dark", parent=S.hook)
        S.blk = K.box("blk", (0, 0, -7.2), (3.0, 2.4, 2.4), "clay", parent=S.hook)
        S.workers = [K.Bean("w%d" % k, (x, 1.0, 0), body="orange", h=1.3, hat="helmet") for k, x in enumerate((0.5, 6.5))]
        S.anchors["blk"] = S.blk
    def a(S, u, lt, t):
        K.cam_path(u, P((2, 4, 4), 20, -25, 10), P((3, 4, 6), 22, -10, 8))
        S.hook.location.z = 13.9 + 2.5 * K.ease(K.seg(t, T.w(6, 1), T.l1(6)))
        S.hook.rotation_euler.z = 0.08 * math.sin(t * 2)
        for k, w in enumerate(S.workers):
            w.pose(t + k, brow=0.8, arms=(1.2, 1.2), mouth=0.3)
    add(T.l0(6), b, a, "crane", DAY)

    # 7 the carved faces cut with hand saws so the stone would not crack
    def b(S):
        ground()
        S.k = statue("bigk", (0, 2, 0), 1.6, face=True)
        S.sawyer = K.Bean("saw", (2.6, -0.8, 5.6), body="orange", h=1.2, hat="helmet")
        K.box("plank", (1.6, -0.8, 5.55), (4, 1.2, 0.1), "wood")
        S.saw = K.box("sawb", (0, 0, 0), (1.6, 0.05, 0.35), "metal", parent=S.sawyer.arms[0])
        S.saw.location = (0, -0.2, -0.6)
        S.anchors["face"] = (0, 0, 8)
    def a(S, u, lt, t):
        K.cam_path(u, P((0.8, 0, 7.6), 8, -35, 6), P((0.8, 0, 7.6), 6.5, -20, 4))
        sw = math.sin(t * 10)
        S.sawyer.root.rotation_euler.z = math.pi * 0.85
        S.sawyer.pose(t, arms=(1.3, 0.3), arms_fwd=(-1.2 + 0.4 * sw, 0), brow=-0.3)
    add(T.l0(7), b, a, "saw", DAY)

    # 8 but the engineers feared for the temple's secret
    def b(S):
        ground()
        temple(S)
        S.eng = [K.Bean("en%d" % k, (x, -4.0, 0), body=("navy", "teal", "blue")[k], h=1.4, hat="helmet")
                 for k, x in enumerate((-1.8, 0, 1.8))]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -4, 1.6), 7, 20, 8), P((0, -2, 3.5), 16, 0, 10))
        for k, e in enumerate(S.eng):
            e.root.rotation_euler.z = math.pi
            e.pose(t + k, brow=-0.7, arms=(0.3, 0.3), mouth=0.2)
    add(T.l0(8), b, a, "worry", DAY)

    # 9 twice a year the sunrise walks deep into the dark and lights the statues at the far end (cut-away)
    def b(S):
        corridor()
        S.small = [statue("sk%d" % k, (x, 34.5, 0), 0.55, m="stone_d") for k, x in enumerate((-2.1, -0.7, 0.7, 2.1))]
        S.glows = [K.sphere("sg%d" % k, (x, 33.9, 2.6), 0.7, "yellow") for k, x in enumerate((-2.1, -0.7, 0.7, 2.1))]
        S.beam = K.box("beam", (0, 1, 1.6), (0.9, 0.1, 0.9), "yellow")
        S.sun = K.sphere("sunb", (0, -60, 2), 5, "yellow")
        S.anchors.update(back=(0, 33, 3.2), gate=(0, 0, 3))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 22, 0), 26, 0, 44), P((0, 26, 0), 19, 0, 36))
        g = K.ease(K.seg(t, T.w(9, 3), T.w(9, 12)))
        S.beam.scale.y = max(0.02, 320 * g)
        S.beam.location.y = 0 + 32 * g / 2
        on = t > T.w(9, 13)
        for k, gl in enumerate(S.glows):
            K.hide(gl, not on or k == 0)
    add(T.l0(9), b, a, "sunray", INSIDE)

    # 10 if the direction shifts a little, the beam misses: lost forever
    def b(S):
        corridor()
        S.small = [statue("sk%d" % k, (x, 34.5, 0), 0.55, m="stone_d") for k, x in enumerate((-2.1, -0.7, 0.7, 2.1))]
        S.beam = K.empty("beamp", (0, 0, 1.6))
        K.box("beam", (0, 16, 0), (0.9, 32, 0.9), "yellow", parent=S.beam)
        S.anchors.update(back=(0, 33, 3.2), miss=(5, 30, 2))
    def a(S, u, lt, t):
        K.cam_orbit((0, 24, 0), 22, 0, 40)
        S.beam.rotation_euler.z = -0.2 * K.ease(K.seg(t, T.w(10, 1), T.w(10, 4)))
    add(T.l0(10), b, a, "miss", INSIDE)

    # 11 the blocks go up the plateau and are rebuilt facing east, as before (side view)
    def b(S):
        K.box("rock", (0, 10, -23), (80, 20, 40), "clay")
        K.box("low", (12, 10, -1.5), (16, 20, 3), "sand")
        K.box("high", (-10, 10, 4.0), (28, 20, 14), "sand_d")
        S.lake = K.box("lake", (16, 10, 0.5), (8, 19.6, 3), "water")
        S.carry = [K.box("cb%d" % k, (0, 1.5, 0), (1.2, 1.0, 1.0), "clay") for k in range(6)]
        S.newt = K.box("newt", (-10, 3.0, 12.0), (5, 3, 2.0), "limestone")
        S.sunp = K.sphere("sunp", (-22, 0, 19), 2.0, "yellow")
        S.anchors.update(high=(-10, 0, 13), low=(10, 0, 2), east=(-22, 0, 21))
    def a(S, u, lt, t):
        K.cam_path(u, P((-2, 0, 6), 68, 0, 6), P((-3, 0, 7), 62, 0, 6))
        for k, cb in enumerate(S.carry):
            f = (K.seg(t, T.w(11, 0), T.w(11, 4)) * 1.5 - 0.1 * k) % 1.0
            # from the low site (x 8, z 0) up a ramp to the plateau top (x -6, z 11)
            cb.location = (8 - 14 * f, 1.5, 0.5 + 11 * f)
            K.hide(cb, t > T.w(11, 5) + 0.6)
        S.newt.scale.z = max(0.02, K.ease(K.seg(t, T.w(11, 5), T.w(11, 7))))
        S.newt.location.z = 11.0 + S.newt.scale.z
        K.hide(S.sunp, t < T.w(11, 8))
    add(T.l0(11), b, a, "lift", SIDE)

    # 12 a concrete dome over it, covered with rock: a mountain made by people
    def b(S):
        ground()
        temple(S, cliff=False)
        S.dome = K.sphere("dome", (0, 9, 0), 14, "stone", scale=(1.2, 0.8, 0.95), seg=32, rings=16)
        S.rocks = [K.sphere("rk%d" % k, (13 * math.cos(a_) * 1.1, 9 + 6 * math.sin(a_ * 1.7), 6 + 7 * math.sin(a_)), 2.6,
                            "clay", scale=(1.4, 1, 0.9)) for k, a_ in enumerate([0.25 + 0.25 * k for k in range(11)])]
        S.anchors["dome"] = (0, 9, 15)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 6, 6), 48, -35, 10), P((0, 6, 6), 42, -15, 8))
        S.dome.scale.z = max(0.02, 0.95 * K.ease(K.seg(t, T.w(12, 1), T.w(12, 3))))
        for k, r in enumerate(S.rocks):
            K.hide(r, t < T.w(12, 5) + 0.12 * k)
    add(T.l0(12), b, a, "dome", DAY)

    # 13 the sun still comes in, twice a year, only a day late (dawn front view, beam into the door)
    def b(S):
        ground()
        temple(S)
        S.beam = K.box("beam", (0, -15, 3.0), (1.2, 30, 0.8), "yellow")
        S.sunf = K.sphere("sunf", (0, -120, 6), 9, "yellow")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -8, 3), 30, -35, 10), P((0, -2, 3), 24, -20, 8))
        g = K.ease(K.seg(t, T.w(13, 3), T.w(13, 5)))
        S.beam.scale.x = max(0.02, g)
    add(T.l0(13), b, a, "again", DAWN)

    # 14 tomorrow's puzzle: two jugs and a water basin
    def b(S):
        ground("stone")
        K.cyl("basin", (0, 2, 0.5), 3.0, 1.0, "stone_d")
        K.cyl("basin_w", (0, 2, 1.02), 2.7, 0.04, "water")
        S.j3 = K.cyl("jug3", (-3.0, -1, 1.1), 0.7, 2.2, "orange", r2=0.5)
        S.j5 = K.cyl("jug5", (3.4, -1, 1.5), 0.9, 3.0, "teal", r2=0.6)
        S.anchors.update(j3=(-3.0, -1, 3.0), j5=(3.4, -1, 3.8))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.0), 17, -10, 16), P((0, 0, 2.0), 15, 5, 14))
    add(T.w(14, 2), b, a, "teaser", {"bg": "sky", "sun": (0.4, -0.6, 0.5)})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 8), text="كيف تنقل معبدا؟", x=0.5, y=0.12, size=115, fill=Y)
    add(type="emoji", t0=T.w(0, 9), t1=T.l1(0) + 0.1, code="1f30a", x=0.75, y=0.16, size=150)
    add(type="card", t0=T.w(1, 2), t1=T.w(1, 6), text="مصر", anchor="cairo", dy=-40, size=90, bg=W_)
    add(type="card", t0=T.w(1, 8), t1=T.l1(1) + 0.1, text="أبو سمبل", anchor="pin", dy=-80, size=100, bg=Y)
    add(type="card", t0=T.w(1, 3), t1=T.w(1, 6), text="رمسيس الثاني", x=0.5, y=0.14, size=105, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="قبل 3000 عام", x=0.5, y=0.14, size=110, bg=Y)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="السد العالي", anchor="dam", dy=-40, size=95, bg=W_)
    add(type="emoji", t0=T.w(3, 9), t1=T.l1(3) + 0.1, code="1f30a", anchor="lake", dy=-60, size=140)
    add(type="emoji", t0=T.w(4, 0), t1=T.l1(4) + 0.1, code="1f30d", x=0.5, y=0.14, size=160)
    add(type="text", t0=T.w(5, 8), t1=T.l1(5) + 0.1, text="+1000", x=0.5, y=0.14, size=190, fill=Y)
    add(type="card", t0=T.w(6, 0), t1=T.l1(6) + 0.1, text="20 طنا", anchor="blk", dy=-150, size=120, bg=Y)
    add(type="emoji", t0=T.w(7, 4), t1=T.l1(7) + 0.1, code="1fa9a", x=0.78, y=0.15, size=150)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="مناشير يدوية", x=0.42, y=0.14, size=95, bg=W_)
    add(type="emoji", t0=T.w(8, 2), t1=T.l1(8) + 0.1, code="1f914", x=0.75, y=0.15, size=150)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="السر", x=0.4, y=0.14, size=120, bg=Y)
    add(type="card", t0=T.w(9, 0), t1=T.w(9, 8), text="مرتين في العام", x=0.5, y=0.14, size=100, bg=Y)
    add(type="emoji", t0=T.w(9, 3), t1=T.w(9, 8), code="1f305", anchor="gate", dy=-40, size=140)
    add(type="emoji", t0=T.w(9, 14), t1=T.l1(9) + 0.1, code="2728", anchor="back", dy=-60, size=130)
    add(type="emoji", t0=T.w(10, 5), t1=T.l1(10) + 0.1, code="274c", anchor="back", dy=-60, size=160)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="أعلى الهضبة", anchor="high", dy=-120, size=100, bg=G)
    add(type="card", t0=T.w(11, 8), t1=T.l1(11) + 0.1, text="الشرق", anchor="east", dy=-90, size=95, bg=Y)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="قبة الخرسانة", anchor="dome", dy=-80, size=95, bg=W_)
    add(type="emoji", t0=T.w(13, 0), t1=T.l1(13) + 0.1, code="1f305", x=0.78, y=0.16, size=150)
    add(type="card", t0=T.w(13, 13), t1=T.l1(13) + 0.1, text="+1 يوم", x=0.4, y=0.15, size=125, bg=G)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 2), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="لغز الغد", x=0.5, y=0.14, size=110, bg=W_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="3", anchor="j3", dy=-60, size=110, bg=W_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="5", anchor="j5", dy=-60, size=110, bg=W_)
    add(type="text", t0=T.w(14, 10), t1=T.l1(14) + 0.6, text="4 ؟", x=0.5, y=0.26, size=160, fill=Y)
    return O


def sfx(T):
    return [("rumble", 0.2, -8), ("splash", T.w(0, 9), -4), ("pop", T.w(1, 1)), ("ding", T.w(1, 8)),
            ("dig", T.w(2, 0)), ("dig", T.w(2, 0) + 0.4), ("dig", T.w(2, 3)), ("ding", T.w(2, 4)),
            ("thud", T.w(3, 1), -4), ("pour", T.w(3, 6), -4), ("whoosh", T.w(4, 0)), ("laugh", T.w(4, 1), -10),
            ("sting", T.w(4, 6), -4), ("dig", T.w(5, 0)), ("clang", T.w(5, 4)), ("clang", T.w(5, 7)), ("ding", T.w(5, 8)),
            ("groan", T.w(6, 1), -6), ("stamp", T.w(6, 3)), ("dig", T.w(7, 1), -4), ("dig", T.w(7, 4), -4),
            ("sting", T.w(8, 4)), ("riser", T.w(9, 3), -4), ("ding", T.w(9, 14)), ("boing", T.w(10, 4)),
            ("thud", T.w(10, 5), -4), ("whoosh", T.w(11, 0)), ("pop", T.w(11, 5)), ("ding", T.w(11, 9)),
            ("rumble", T.w(12, 1), -6), ("thud", T.w(12, 5), -4), ("ding", T.w(13, 3)), ("ding", T.w(13, 13)),
            ("ding", T.l0(14)), ("splash", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the water threatens; muffled under the secret and the near-miss; a stop before the
    lift; full and lifted for the rebuild and the sun coming back."""
    return [("muffle", T.l0(3), T.l1(3)), ("muffle", T.l0(8), T.l1(10)), ("cut", T.l1(10), T.l0(11)),
            ("lift", T.l0(11), T.l1(13))]
