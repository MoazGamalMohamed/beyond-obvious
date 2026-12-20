"""FS-H046 «كيف كانت الأسود تخرج من تحت الرمل» — the Colosseum lifts.

Under the arena floor of the Colosseum (Rome) ran the hypogeum: two levels of tunnels, animal cages and dozens of
lifts. A lift was a wooden cage running in vertical guides; men walking round a capstan wound the rope and a
counterweight helped. At the cue a trap door in the wooden arena floor opened and the animal sprang onto the sand
in front of the crowd. The floor was wooden boards covered with sand; Latin "harena" (arena) means sand.

Cut-away scene: arena surface at z = 0, hypogeum floor at z = -4, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الأسد", "الكولوسيوم", "الأنفاق", "المصاعد", "خشب", "الرافعه", "الحبل", "الموازنه", "باب",
             "الجمهور", "الرمل", "أرينا", "مجموع"]

SKY = {"bg": "grad:9ad8ff:ffe9c0", "clouds": True, "sun": (0.5, -0.6, 0.6)}
UNDER = {"bg": "grad:3a2410:120a06", "clouds": False, "vignette": 0.45}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}

DEPTH = 4.0
DOOR = 1.6
LIFT_X = (-5.0, 0.0, 5.0)


def arena_floor(S, hole=(0.0, 0.0), size=(26.0, 16.0), sand=True):
    """sand over boards, one solid with a square trap-door hole; the door itself hinges on its +y edge."""
    hx, hy = hole
    sx, sy = size
    h = DOOR / 2
    th = 0.36
    parts = [K.box("fl_a", ((-sx / 2 + hx - h) / 2, 0, -th / 2), (sx / 2 + hx - h, sy, th), "wood"),
             K.box("fl_b", ((sx / 2 + hx + h) / 2, 0, -th / 2), (sx / 2 - hx - h, sy, th), "wood"),
             K.box("fl_c", (hx, (-sy / 2 + hy - h) / 2, -th / 2), (DOOR, sy / 2 + hy - h, th), "wood"),
             K.box("fl_d", (hx, (sy / 2 + hy + h) / 2, -th / 2), (DOOR, sy / 2 - hy - h, th), "wood")]
    S.floor = K.join(parts, "arena_boards")
    if sand:
        sp = [K.box("sd_a", ((-sx / 2 + hx - h) / 2, 0, 0.06), (sx / 2 + hx - h, sy, 0.12), "sand"),
              K.box("sd_b", ((sx / 2 + hx + h) / 2, 0, 0.06), (sx / 2 - hx - h, sy, 0.12), "sand"),
              K.box("sd_c", (hx, (-sy / 2 + hy - h) / 2, 0.06), (DOOR, sy / 2 + hy - h, 0.12), "sand"),
              K.box("sd_d", (hx, (sy / 2 + hy + h) / 2, 0.06), (DOOR, sy / 2 - hy - h, 0.12), "sand")]
        S.sand = K.join(sp, "arena_sand")
    S.hinge = K.empty("hinge", (hx, hy + h, 0.0))
    K.box("door", (0, -h, -0.12), (DOOR - 0.04, DOOR - 0.04, 0.24), "wood_d", parent=S.hinge)
    K.box("door_sand", (0, -h, 0.06), (DOOR - 0.04, DOOR - 0.04, 0.12), "sand_d", parent=S.hinge)


def open_door(S, f):
    S.hinge.rotation_euler = (-math.radians(105) * f, 0, 0)


def stands(S, rx=17.0, ry=12.0, z0=0.2, near=False):
    """tiers of seats round the arena (an ellipse), with a coloured crowd of dots."""
    parts, crowd = [], []
    for tier in range(4):
        r = 1.0 + 0.12 * tier
        n = 44
        for k in range(n):
            a = 2 * math.pi * k / n
            if not near and math.sin(a) < -0.25:
                continue
            x, y = rx * r * math.cos(a), ry * r * math.sin(a)
            parts.append(K.box("seat%d_%d" % (tier, k), (x, y, z0 + 0.9 * tier), (2.6, 1.6, 0.9 + 0.9 * tier * 0.02),
                               "stone" if tier % 2 else "stone_d", rot=(0, 0, a)))
            if k % 2 == 0:
                crowd.append(K.sphere("fan%d_%d" % (tier, k), (x, y, z0 + 0.9 * tier + 0.75), 0.32,
                                      ("red", "blue", "yellow", "green", "white", "purple")[(k + tier) % 6], seg=10,
                                      rings=6))
    S.stands = K.join(parts, "stands")
    S.crowd = K.join(crowd, "crowd")
    wall = []
    for k in range(60):
        a = 2 * math.pi * k / 60
        if not near and math.sin(a) < -0.25:
            continue
        wall.append(K.box("aw%d" % k, (rx * 1.55 * math.cos(a), ry * 1.55 * math.sin(a), 3.0), (2.3, 0.8, 6.4),
                          "stone", rot=(0, 0, a + math.pi / 2)))
    K.join(wall, "outer_wall")


def colosseum(S):
    """outside view: elliptical wall with three rows of arches and an attic, partly broken on one side."""
    rx, ry = 9.0, 7.4
    walls, holes = [], []
    n = 40
    for k in range(n):
        a = 2 * math.pi * k / n
        broken = 0.95 < a < 2.2
        hgt = 7.2 if not broken else 4.6 + 1.6 * math.sin(3 * a)
        walls.append(K.box("cw%d" % k, (rx * math.cos(a), ry * math.sin(a), hgt / 2), (1.5, 0.7, hgt), "stone",
                           rot=(0, 0, a + math.pi / 2)))
        for tier in range(3 if not broken else 2):
            holes.append(K.box("ch%d_%d" % (k, tier), (rx * 1.012 * math.cos(a), ry * 1.012 * math.sin(a),
                                                      1.1 + 2.0 * tier), (0.72, 0.6, 1.3), "wood_d",
                               rot=(0, 0, a + math.pi / 2)))
    K.join(walls, "col_wall")
    K.join(holes, "col_arches")
    K.box("ground", (0, 0, -0.1), (80, 80, 0.2), "sand_d")
    K.box("inner", (0, 0, 0.05), (2 * rx - 2, 2 * ry - 2, 0.1), "sand")


def hypogeum(S):
    """cut-away under the floor: back wall with tunnel arches, two levels, cages, lift guides."""
    K.box("hy_floor", (0, 0, -DEPTH - 0.2), (26, 8, 0.4), "stone_d")
    K.box("hy_back", (0, 3.6, -DEPTH / 2), (26, 0.4, DEPTH), "stone")
    K.box("hy_mid", (0, 1.2, -DEPTH / 2 - 0.2), (26, 0.3, 0.3), "wood_d")
    arches = []
    for k in range(9):
        x = -12 + 3.0 * k
        arches.append(K.box("ar%d" % k, (x, 3.35, -DEPTH + 1.2), (1.4, 0.2, 2.4), "ink"))
    K.join(arches, "tunnels")
    S.cages, S.guides = [], []
    for k, x in enumerate(LIFT_X):
        g = []
        for dx in (-1.0, 1.0):
            g.append(K.box("gd%d_%d" % (k, dx > 0), (x + dx, 0.0, -DEPTH / 2), (0.22, 0.22, DEPTH), "wood"))
        S.guides.append(K.join(g, "guides%d" % k))
        S.cages.append(cage("cage%d" % k, (x, 0, -DEPTH + 0.05)))


def cage(name, loc):
    g = K.empty(name, loc)
    parts = [K.box(name + "_b", (0, 0, 0.08), (1.6, 1.5, 0.16), "wood_d", parent=g),
             K.box(name + "_t", (0, 0, 1.72), (1.6, 1.5, 0.12), "wood_d", parent=g)]
    for k in range(6):
        x = -0.7 + 0.28 * k
        parts.append(K.box(name + "_f%d" % k, (x, -0.72, 0.9), (0.08, 0.08, 1.6), "wood", parent=g))
    for sx in (-0.76, 0.76):
        parts.append(K.box(name + "_s%d" % (sx > 0), (sx, 0, 0.9), (0.1, 1.5, 1.6), "wood", parent=g))
    K.join(parts, name + "_frame")
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the arena; a trap door opens and the lion springs out ----------------
    def b0(S):
        arena_floor(S, size=(30, 22))
        stands(S, 13.5, 9.5)
        S.lion = PR.Quad("lion", "lion", (0, 0, -2.0), rot=math.radians(-20), s=1.1)
        S.anchors.update(door=(0, 0, 0.8), lion=(0, -1.6, 1.6))

    def a0(S, u, lt, t):
        to, tj = T.w(0, 4) - 0.3, T.w(0, 4)
        open_door(S, K.ease_out(K.seg(t, to, to + 0.35)))
        j = K.seg(t, tj, tj + 0.7)
        z = -2.0 + 2.0 * K.ease_out(j) + 1.2 * math.sin(math.pi * j)
        S.lion.root.location = (0, -2.2 * j, z)
        S.lion.walk(t, 1.5 if j > 0 else 0.0)
        S.lion.jaw(0.9 if j > 0.6 else 0.0)
        K.cam_orbit((0, -0.8, 0.8), 16.5 - 2.5 * u, -14 + 8 * u, 22, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the Colosseum in Rome ----------------
    def b1(S):
        colosseum(S)
        S.anchors.update(col=(0, 0, 8.0))

    def a1(S, u, lt, t):
        K.cam_orbit((0, 0, 2.6), 33.0 - 3 * u, -40 + 30 * u, 18, 28)
    add(T.l0(1), b1, a1, "rome", SKY)

    # ---------------- under the floor: tunnels, cages and lifts ----------------
    def b2(S):
        arena_floor(S, sand=True, size=(26.0, 3.2))
        hypogeum(S)
        S.lions = []
        for k, x in enumerate(LIFT_X):
            q = PR.Quad("ln%d" % k, "lion" if k != 2 else "wolf", (x, 0.1, -DEPTH + 0.2), rot=math.radians(180), s=0.55)
            S.lions.append(q)
        S.anchors.update(tunnels=(-8.0, 0, -0.6), lifts=(5.0, 0, -1.8), lift=(0.0, 0, -1.6))

    def a2(S, u, lt, t):
        for k, q in enumerate(S.lions):
            q.walk(t + k, 0.0)
        K.cam_orbit((0, 0, -1.8), 17.5 - 5.5 * K.ease(K.seg(t, T.l0(4), T.l0(4) + 1.2)), -8 + 6 * u, 5, 28)
    add(T.l0(2), b2, a2, "hypogeum", UNDER)

    # ---------------- the capstan: men walk round, the rope winds, the counterweight helps ----------------
    def b3(S):
        K.box("cp_floor", (0, 0, -0.2), (24, 14, 0.4), "stone_d")
        K.box("cp_back", (0, 4.0, 4.0), (24, 0.4, 9), "stone")
        S.drum = K.empty("drum", (-2.2, 0.6, 0))
        K.cyl("drum_c", (0, 0, 1.0), 0.45, 2.0, "wood", parent=S.drum, verts=20)
        for k in range(4):
            a = math.pi * k / 2
            K.box("bar%d" % k, (1.25 * math.cos(a), 1.25 * math.sin(a), 1.1), (2.5, 0.16, 0.16), "wood_d",
                  rot=(0, 0, a), parent=S.drum)
        S.men = [K.Bean("man%d" % k, (0, 0, 0), body=("orange", "teal", "purple", "red")[k], h=1.2) for k in range(4)]
        for dx in (-0.9, 0.9):
            K.box("lg%d" % (dx > 0), (2.6 + dx, 0.6, 4.0), (0.2, 0.2, 8.0), "wood")
        K.cyl("pul", (2.6, 0.6, 7.6), 0.32, 0.2, "dark", rot=(0, math.pi / 2, 0), verts=16)
        K.cyl("pul2", (-2.2, 0.6, 7.6), 0.32, 0.2, "dark", rot=(0, math.pi / 2, 0), verts=16)
        S.cg = cage("lift", (2.6, 0.6, 0.0))
        S.cw = K.box("cweight", (-4.8, 0.6, 5.5), (0.9, 0.9, 1.1), "rock")
        K.cyl("pul3", (-4.8, 0.6, 7.6), 0.32, 0.2, "dark", rot=(0, math.pi / 2, 0), verts=16)
        S.r1 = K.cyl_between("rope1", (2.6, 0.6, 7.3), (2.6, 0.6, 1.8), 0.05, "cream")
        S.r2 = K.cyl_between("rope2", (-2.2, 0.6, 7.9), (2.6, 0.6, 7.9), 0.05, "cream")
        S.r3 = K.cyl_between("rope3", (-2.2, 0.85, 2.0), (-2.2, 0.85, 7.3), 0.05, "cream")
        S.r4 = K.cyl_between("rope4", (-4.8, 0.6, 7.3), (-4.8, 0.6, 6.0), 0.05, "cream")
        K.cyl_between("rope5", (-4.8, 0.6, 7.9), (-2.2, 0.6, 7.9), 0.05, "cream")
        S.lion = PR.Quad("caged", "lion", (2.6, 0.6, 0.2), rot=math.radians(180), s=0.55)
        S.anchors.update(capstan=(-2.2, 0, 3.0), rope=(1.0, 0, 7.6), weight=(-4.8, 0, 7.2), lift=(2.6, 0, 3.0))

    def a3(S, u, lt, t):
        t0, t1 = T.l0(6), T.l1(8)
        f = K.seg(t, t0, t1)
        ang = 2.6 * math.pi * f
        S.drum.rotation_euler = (0, 0, ang)
        for k, m in enumerate(S.men):
            a = ang + math.pi * k / 2 + 0.25
            m.root.location = (-2.2 + 2.25 * math.cos(a), 0.6 + 2.25 * math.sin(a), 0)
            m.root.rotation_euler = (0, 0, a + math.pi)
            m.pose(t + k, hop=0.25 if 0 < f < 1 else 0.0, lean=0.25, arms_fwd=(1.2, 1.2))
        lift = 3.6 * K.ease(f)
        S.cg.location = (2.6, 0.6, lift)
        S.lion.root.location = (2.6, 0.6, lift + 0.2)
        S.r1.scale = (1, 1, max(0.05, (7.3 - 1.8 - lift) / 5.5))
        S.r1.location = (2.6, 0.6, (7.3 + 1.8 + lift) / 2)
        S.cw.location = (-4.8, 0.6, 5.5 - 3.4 * K.ease(f))
        S.r4.scale = (1, 1, (1.3 + 3.4 * K.ease(f)) / 1.3)
        S.r4.location = (-4.8, 0.6, (7.3 + 6.0 - 3.4 * K.ease(f)) / 2)
        if t < T.l0(8):
            K.cam_orbit((0.0, 0, 3.6), 18.0, -16 + 10 * u, 8, 28)
        else:
            K.cam_orbit((-3.2, 0, 4.4), 13.0, -12, 6, 28)
    add(T.l0(5), b3, a3, "capstan", WARM)

    # ---------------- the trap door opens, the lion leaps before the crowd ----------------
    def b4(S):
        arena_floor(S, size=(30, 22))
        stands(S, 13.5, 9.5)
        S.lion = PR.Quad("lion2", "lion", (0, 0, -2.0), rot=0.0, s=1.1)
        S.anchors.update(door=(0, 0, 1.0), crowd=(0, 9.5, 3.4))

    def a4(S, u, lt, t):
        to = T.w(9, 4)
        open_door(S, K.ease_out(K.seg(t, to, to + 0.45)))
        tj = T.l0(10)
        j = K.seg(t, tj, tj + 0.8)
        z = -2.0 + 2.0 * K.ease_out(j) + 1.4 * math.sin(math.pi * j)
        S.lion.root.location = (0, -3.0 * j, z)
        S.lion.walk(t, 1.5 if j > 0 else 0.0)
        S.lion.jaw(0.9 if j > 0.6 else 0.0)
        K.cam_orbit((0, 0.0, 1.2), 12.5, -8 + 8 * u, 16, 28)
    add(T.l0(9), b4, a4, "door", SKY)

    # ---------------- the floor: wooden boards under the sand ----------------
    def b5(S):
        planks = []
        for k in range(12):
            planks.append(K.box("pl%d" % k, (-5.5 + k, 0, -0.18), (0.94, 6, 0.3), "wood" if k % 2 else "wood_d"))
        K.join(planks, "planks")
        S.sandl = K.box("sandl", (0, 0, 0.1), (12, 6, 0.2), "sand")
        for k in range(5):
            K.box("beam%d" % k, (-5 + 2.5 * k, 0, -1.4), (0.4, 6, 2.2), "wood_d")
        S.anchors.update(planks=(-2.0, 0, -0.2), sand=(2.0, 0, 0.4))

    def a5(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(11, 2), T.w(11, 2) + 0.9))
        S.sandl.location = (0, 0, 0.1 + 1.6 * (1 - f))
        S.sandl.hide_render = t < T.w(11, 2)
        K.cam_orbit((0, 0, -0.3), 13.0, -22 + 12 * u, 18, 28)
    add(T.l0(11), b5, a5, "boards", WARM)

    # ---------------- teaser: a staircase of cubes, 1 + 2 + 3 + ... ----------------
    def bt(S):
        S.cols = []
        for k in range(10):
            col = [K.box("q%d_%d" % (k, j), (-4.5 + k, 0, 0.5 + j), (0.92, 0.92, 0.92),
                         ("yellow", "orange", "pink", "teal", "lime")[k % 5]) for j in range(k + 1)]
            S.cols.append(K.join(col, "col%d" % k))
        S.anchors.update(stair=(0, 0, 11.0))

    def at(S, u, lt, t):
        for k, c in enumerate(S.cols):
            f = K.back_out(K.seg(t, T.w(13, 4) + 0.06 * k, T.w(13, 4) + 0.06 * k + 0.35))
            c.scale = (1, 1, max(0.02, f))
        K.cam_orbit((0, 0, 4.6), 26.0, -18 + 10 * u, 10, 28)
    add(T.w(13, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="من تحت الرمل!", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="الكولوسيوم", anchor="col", dy=-40, size=105, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="متاهة الأنفاق", anchor="tunnels", dy=-60, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="المصاعد", anchor="lifts", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="صندوق خشب", anchor="lift", dy=-70, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="ذراع الرافعة", anchor="capstan", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="الحبل", anchor="rope", dy=-50, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="ثقل الموازنة", anchor="weight", dy=-60, size=95, bg=B)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="باب الأرضية", anchor="door", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="ألواح الخشب", anchor="planks", dy=-60, size=95, bg=Y_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="أرينا = الرمل", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: مجموع الأعداد حتى المئة", x=0.5, y=0.14,
        size=84, bg=W_)
    return O


def sfx(T):
    return [("rumble", 0.1, -12), ("clang", T.w(0, 4) - 0.3, -6), ("boom", T.w(0, 4), -6), ("whoosh", T.l0(1), -8),
            ("rumble", T.l0(2), -12), ("pop", T.w(3, 4)), ("clang", T.w(4, 2), -8), ("pop", T.l0(5)),
            ("groan", T.w(6, 3), -10), ("thud", T.w(7, 1), -6), ("thud", T.w(8, 1), -6), ("clang", T.w(9, 4), -6),
            ("boom", T.l0(10), -4), ("pop", T.w(11, 2)), ("ding", T.w(12, 1)),
            ("ding", T.l0(13)), ("pop", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled underground; a cut before the door opens; lift as the lion leaps."""
    return [("muffle", T.l0(2), T.l1(4)), ("cut", T.l1(9) - 0.5, T.l0(10)), ("lift", T.l0(10), T.l1(10))]
