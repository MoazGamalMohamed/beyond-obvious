"""FS-H063 «كيف مشى مبنى المدرسة» — the Shanghai school that walked on robotic legs (Apr 22).

Fact check (Dec 21 2026): in October 2020 the 85-year-old Lagena primary school building in Shanghai (built
1935, about 7,600 tonnes) was moved about 62 m (203 ft) and turned about 21 degrees to make way for a new
commercial and office project. Engineers dug under it, set it on 198 computer-controlled hydraulic "legs" in two
groups that lift and step in turn (like walking), and the move took 18 days (Interesting Engineering, "The 7600
ton school in Shanghai that walked to a new address on robotic legs"; The Drive; Hackaday, Nov 4 2020;
Shanghai Daily / CGTN reports).

Building: 1 unit = 2 m; it stands on a concrete raft (slab) on the legs. The legs are drawn as 10 x 20 = 200
small yellow/orange jacks (the narration says «about two hundred»).
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["أرجلها", "مئتان", "الآلية", "الصين", "سبعة", "آلاف", "خسارة", "مستحيل", "مئتي", "الحاسوب", "نصفها", "الآخر",
             "قدميك", "ستين", "اتجاهه", "أسابيع", "سليما", "مكعبان"]

DAY = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}
CUT = {"bg": "grad:bfe8ff:f4e6c8", "clouds": False, "vignette": 0.25}
DUSK = {"bg": "grad:ff9a6a:ffe2a8", "clouds": True, "sun": (-0.4, -0.7, 0.35)}
NIGHT = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
DESK = {"bg": "grad:5a3b8c:c7a6ff", "clouds": False, "vignette": 0.3}

BW, BD, BH = 12.0, 6.0, 7.5     # building footprint and height
NX, NY = 20, 10                 # 200 legs
LEG = 0.9


def school(name, loc=(0, 0, 0), rot=0.0, parent=None):
    """five-storey school with a red roof, white window bands and a raised entrance porch, on a concrete raft."""
    g = K.empty(name, loc, rot=(0, 0, rot), parent=parent)
    K.box(name + "_raft", (0, 0, 0.25), (BW + 0.4, BD + 0.4, 0.5), "conc_d", parent=g)
    K.box(name + "_body", (0, 0, 0.5 + BH / 2), (BW, BD, BH), "cream", parent=g)
    K.box(name + "_roof", (0, 0, 0.5 + BH + 0.25), (BW + 0.4, BD + 0.4, 0.5), "brick", parent=g)
    win = []
    for fl in range(5):
        for i in range(8):
            win.append(K.box(name + "_w%d_%d" % (fl, i), (-BW / 2 + 0.9 + 1.47 * i, -BD / 2 - 0.03,
                                                           1.4 + 1.45 * fl), (0.85, 0.06, 0.9), "glass", parent=g))
    K.join(win, name + "_win")
    K.box(name + "_porch", (0, -BD / 2 - 0.6, 1.6), (2.4, 1.2, 2.2), "brick", parent=g)
    K.box(name + "_door", (0, -BD / 2 - 1.22, 1.3), (1.0, 0.04, 1.6), "wood_d", parent=g)
    return g


def legs(S, z_top=0.0, n=(NX, NY)):
    """jacks under the raft in two interleaved groups; group 0 yellow, group 1 orange."""
    S.legs = [[], []]
    for i in range(n[0]):
        for j in range(n[1]):
            grp = (i + j) % 2
            x = -BW / 2 + 0.35 + (BW - 0.7) * i / (n[0] - 1)
            y = -BD / 2 + 0.35 + (BD - 0.7) * j / (n[1] - 1)
            S.legs[grp].append(K.cyl("leg%d_%d" % (i, j), (x, y, z_top - LEG / 2), 0.13, LEG,
                                     ("yellow", "orange")[grp], verts=8))


def city(S, n=10, seed=1):
    import random
    r = random.Random(seed)
    K.box("ground", (0, 0, -0.05), (300, 300, 0.1), "asphalt")
    K.box("site", (14, 2, 0.0), (40, 30, 0.04), "sand")
    for k in range(n):
        x, y = -40 + 90 * k / max(1, n - 1), r.uniform(40, 60)
        h = r.uniform(10, 30)
        K.box("tw%d" % k, (x, y, h / 2), (r.uniform(5, 8), r.uniform(5, 8), h), ("concrete", "glass", "conc_d")[k % 3])
    # a tower crane at the new project
    K.box("cr_mast", (22, 10, 12), (0.8, 0.8, 24), "yellow")
    K.box("cr_jib", (16, 10, 24.4), (20, 0.6, 0.6), "yellow")


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def gait(S, ph, step=1.2):
        """ph = steps taken (float). Each step: one group stands on the ground and carries the raft forward,
        the other group pulls its feet up; the groups swap every step."""
        k, f = int(ph), ph - int(ph)
        x = step * (k + K.ease(f))
        lift = 0.18 * math.sin(math.pi * f)
        S.b.location.x = S.x0 + x
        S.b.location.z = 0.2 + LEG + lift
        top = 0.2 + LEG + lift
        for grp in (0, 1):
            carry = (k % 2 == grp)
            ln = LEG + lift if carry else LEG * 0.62
            for lg in S.legs[grp]:
                lg.location.x = lg["x0"] + S.x0 + x
                lg.scale.z = ln / LEG
                lg.location.z = top - ln / 2
        return x

    # ---------------- hook: the building is walking ----------------
    def b0(S):
        K.box("ground", (0, 0, -0.05), (200, 200, 0.1), "sand_d")
        for k in range(14):
            K.box("track%d" % k, (-6 + 2.2 * k, 0, 0.0), (0.4, BD + 2, 0.05), "conc_d")
        S.b = school("sch", (0, 0, 0.2 + LEG))
        legs(S, z_top=0.2 + LEG)
        for grp in (0, 1):
            for lg in S.legs[grp]:
                lg["x0"] = lg.location.x
        S.x0 = 0.0
        S.anchors.update(bld=(0, 0, BH + 2))

    def a0(S, u, lt, t):
        x = gait(S, t * 0.9)
        K.cam_look((x - 12.0, -24.0, 3.0), (x + 0.5, 0, 3.8), 26)
    add(0.0, b0, a0, "hook", DAY)

    # ---------------- the old school stands in the way of a new project ----------------
    def b1(S):
        city(S)
        S.b = school("sch", (0, 0, 0))
        S.anchors.update(bld=(0, 0, BH + 3), site=(14, 6, 6))

    def a1(S, u, lt, t):
        K.cam_orbit((2.0, 0.0, 3.0), 44.0 - 8.0 * u, -30 + 20 * u, 32, 26)
    add(T.l0(1), b1, a1, "city", DAY)

    # ---------------- demolish = a loss; carry = impossible ----------------
    def b2(S):
        K.box("ground", (0, 0, -0.05), (200, 200, 0.1), "asphalt")
        S.b = school("sch", (0, 0, 0))
        K.box("cr2_mast", (-12, 3, 7), (0.7, 0.7, 14), "yellow")
        K.box("cr2_jib", (-7, 3, 14.2), (12, 0.5, 0.5), "yellow")
        K.box("cr3_mast", (-14, -7, 9), (0.7, 0.7, 18), "yellow")
        K.box("cr3_jib", (-9, -7, 18.2), (12, 0.5, 0.5), "yellow")
        S.cable = K.cyl("cable", (0, 0, 0), 0.06, 1.0, "ink", verts=6)
        S.ball = K.sphere("ball", (-4.0, -7, 8.4), 0.9, "dark")
        S.anchors.update(bld=(0, 0, BH + 3), ball=(-4.0, -7, 10.0))

    def a2(S, u, lt, t):
        from mathutils import Vector
        sw = 0.45 * math.sin(K.seg(t, T.l0(3), T.l1(3)) * 4 * math.pi)
        piv = Vector((-4.0, -7.0, 18.0))
        S.ball.location = piv + Vector((8.0 * math.sin(sw), 0, -8.0 * math.cos(sw)))
        d = S.ball.location - piv
        S.cable.location = piv + d / 2
        S.cable.scale.z = d.length
        S.cable.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        K.cam_orbit((-4.5, -2.0, 7.0), 46.0, -25 + 10 * u, 12, 26)
    add(T.l0(2), b2, a2, "heavy", DUSK)
    add(T.l0(4), b2, lambda S, u, lt, t: [K.hide(S.cable, True), K.hide(S.ball, True),
                                          K.cam_orbit((0, 0, 4.0), 34.0 - 4 * u, 10 * u, 18, 26)] and None, "ask", NIGHT)

    # ---------------- dig under it; about two hundred legs ----------------
    def b3(S):
        K.box("pit", (0, 0, -0.6), (BW + 8, BD + 8, 0.1), "clay")
        K.box("yard", (0, 0, -0.7), (300, 300, 0.1), "sand_d")
        K.box("wall_back", (0, BD / 2 + 4.0, -0.05), (BW + 8, 0.1, 1.2), "wet")
        S.b = school("sch", (0, 0, 0.2 + LEG))
        legs(S, z_top=0.2 + LEG)
        S.dig = K.Bean("dig", (-BW / 2 - 2.0, -BD / 2 - 1.5, -0.55), body="orange", h=0.9, hat="helmet")
        S.anchors.update(legs=(0, -BD / 2, 0.5))

    def a3(S, u, lt, t):
        n = len(S.legs[0]) + len(S.legs[1])
        shown = int(n * K.seg(t, T.w(5, 2), T.l1(5)))
        allg = [lg for pair in zip(S.legs[0], S.legs[1]) for lg in pair]
        for k, lg in enumerate(allg):
            K.hide(lg, k >= shown)
        S.dig.pose(t, arms=(1.0, 0.3), hop=0.1)
        K.cam_look((-2.0 + 2 * u, -30.0, 0.4), (0, 0, 3.2), 26)
    add(T.l0(5), b3, a3, "legs", CUT)

    # ---------------- a computer runs every leg: plan view of all 200 legs (building lifted away) ----------------
    def b4(S):
        K.box("pit", (0, 0, -0.6), (BW + 8, BD + 8, 0.1), "clay")
        legs(S, z_top=0.2 + LEG)
        K.box("table", (0, -BD / 2 - 3.0, 0.0), (2.4, 1.2, 1.0), "wood")
        K.box("laptop", (0, -BD / 2 - 3.0, 0.55), (1.2, 0.8, 0.06), "dark")
        S.eng = K.Bean("eng", (0, -BD / 2 - 4.4, -0.55), body="blue", h=1.0, hat="helmet", rot=math.radians(180))
        for k in range(10):   # cables from the laptop to the leg rows
            K.cyl_between("cab%d" % k, (0, -BD / 2 - 2.6, 0.5), (-BW / 2 + 0.35 + (BW - 0.7) * k / 9, -BD / 2, 0.2),
                          0.04, "ink", verts=6)
        S.anchors.update(pc=(0, -BD / 2 - 3.0, 2.0))

    def a4(S, u, lt, t):
        S.eng.pose(t, arms_fwd=(1.0, 1.0))
        on = int(t * 2.5) % 2
        for grp in (0, 1):
            for lg in S.legs[grp]:
                lg.active_material = K.mat(("yellow", "orange")[grp] if grp == on else "grey")
        K.cam_look((0.0, -16.0, 30.0), (0.0, -1.8, 0.0), 26)
    add(T.l0(6), b4, a4, "computer", CUT)

    # ---------------- half lift and step; then the other half ----------------
    def b5(S):
        b3(S)
        K.hide(S.dig.root, True)
        for grp in (0, 1):
            for lg in S.legs[grp]:
                lg["x0"] = lg.location.x
        S.x0 = 0.0
        S.anchors.update(g0=(-3, -BD / 2, 0.2), g1=(3, -BD / 2, 0.2))

    def a5(S, u, lt, t):
        x = gait(S, K.seg(t, T.w(7, 1), T.l1(7)) + K.seg(t, T.w(8, 1), T.l1(8)))
        K.cam_look((x - 2.0, -30.0, 0.4), (x + 1.0, 0, 3.2), 26)
    add(T.l0(7), b5, a5, "gait", CUT)

    # ---------------- like you walking on your two feet ----------------
    def b6(S):
        K.box("ground", (0, 0, -0.05), (100, 100, 0.1), "green")
        S.kid = K.Bean("kid", (0, 0, 0), body="red", h=1.3, hat="cap", rot=math.radians(60))
        S.feet = [o for o in S.kid.root.children if "_foot" in o.name]

    def a6(S, u, lt, t):
        x = -2.0 + 3.0 * u
        S.kid.root.location.x = x
        S.kid.pose(t, hop=0.25, arms_fwd=(0.5 * math.sin(t * 9), -0.5 * math.sin(t * 9)))
        for k, f in enumerate(S.feet):
            f.location.y = -0.08 * 1.3 + 0.25 * math.sin(t * 9 + math.pi * k)
            f.location.z = 0.065 + 0.12 * max(0.0, math.sin(t * 9 + math.pi * k))
        K.cam_look((x + 1.0, -7.5, 1.6), (x, 0, 1.1), 28)
    add(T.l0(9), b6, a6, "feet", DAY)

    # ---------------- more than sixty metres, turning toward its new direction (top view) ----------------
    def b7(S):
        K.box("ground", (0, 0, -0.05), (300, 300, 0.1), "sand")
        S.ghost = school("old", (0, 0, 0))
        for o in [S.ghost] + list(S.ghost.children_recursive):
            if o.type == "MESH":
                o.active_material = K.mat("grey")
        S.b = school("sch", (0, 0, 0.05))
        S.path = K.box("path", (15.5, 0, 0.02), (31, 0.4, 0.03), "white")
        S.anchors.update(mid=(15.5, -4.0, 1.0), end=(31, 0, BH + 2))

    def a7(S, u, lt, t):
        p = K.ease(K.seg(t, T.l0(10), T.l1(11)))
        S.b.location.x = 31.0 * p                        # 31 units = 62 m
        S.b.rotation_euler.z = math.radians(21.0) * K.ease(K.seg(t, T.l0(11), T.l1(11)))
        import bpy
        cam = bpy.context.scene.camera
        cam.location = (15.5, 0.0, 66.0)
        cam.rotation_euler = (0.0, 0.0, -math.pi / 2)    # straight down; the school walks up the frame
        cam.data.lens = 28
    add(T.l0(10), b7, a7, "top", DAY)

    # ---------------- under three weeks: days pass; it arrives intact ----------------
    def b8(S):
        city(S, seed=3)
        S.b = school("sch", (31.0, 0, 0), rot=math.radians(21))
        S.anchors.update(bld=(31, 0, BH + 3))

    def a8(S, u, lt, t):
        K.cam_orbit((31.0, 0, 5.0), 46.0 - 6 * u, 30 - 25 * u, 18, 26)
        return {}
    add(T.l0(12), b8, a8, "days", NIGHT)
    add(T.l0(13), b8, lambda S, u, lt, t: K.cam_orbit((31.0, 0, 5.0), 38.0, 5 + 15 * u, 12, 26), "arrive", DUSK)

    # ---------------- teaser: two cubes on a desk ----------------
    def b9(S):
        K.box("desk", (0, 0, -0.1), (12, 8, 0.2), "wood")
        S.c = [K.box("cube%d" % k, (-0.65 + 1.3 * k, 0, 0.6), (1.2, 1.2, 1.2), ("white", "cream")[k], bevel=0.08)
               for k in range(2)]
        segs = {"a": (0, 0.42), "g": (0, 0), "d": (0, -0.42), "b": (0.21, 0.21), "c": (0.21, -0.21),
                "f": (-0.21, 0.21), "e": (-0.21, -0.21)}
        for k, dg in enumerate(("abgcd", "bc")):       # 3 and 1 (the 31st)
            for sg in dg:
                x, z = segs[sg]
                horiz = sg in "agd"
                K.box("dg%d%s" % (k, sg), (x, -0.63, z), (0.42 if horiz else 0.1, 0.04, 0.1 if horiz else 0.42),
                      "ink", parent=S.c[k])
        K.box("stand", (0, 0.3, 0.05), (3.2, 1.6, 0.1), "wood_d")

    def a9(S, u, lt, t):
        for k, c in enumerate(S.c):
            c.rotation_euler.z = 0.3 * math.sin(t * 2 + k)
        K.cam_orbit((0, 0, 0.9), 10.5, -15 + 20 * u, 18, 30)
    add(T.w(14, 5), b9, a9, "teaser", DESK)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="مشت على أرجلها!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="في الصين", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="مشروع المدينة", anchor="site", dy=-30, size=95,
        bg=Y_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="سبعة آلاف طن", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="خسارة", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="مستحيل", x=0.5, y=0.22, size=110, bg=R)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="فكيف نقلوه؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(5, 6), t1=T.l1(5) + 0.1, text="مئتان تقريبا", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="الحاسوب", anchor="pc", dy=-20, size=110, bg=W_)
    add(type="card", t0=T.l0(7), t1=T.l1(7) + 0.1, text="نصفها يرفع المبنى", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="النصف الآخر", x=0.5, y=0.13, size=105,
        bg=(255, 170, 60))
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="على قدميك", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="أكثر من ستين مترا", anchor="mid", dy=40, size=95,
        bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="اتجاهه الجديد", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="أقل من ثلاثة أسابيع", x=0.5, y=0.13, size=92,
        bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="سليما", x=0.5, y=0.13, size=125, bg=G_)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="2705", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.l0(14), t1=T.w(14, 5), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.6, text="لغز التقويم", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    return [("thud", 0.3, -6), ("thud", 1.4, -6), ("whoosh", T.l0(1), -8), ("pop", T.w(1, 5)),
            ("rumble", T.w(2, 3), -8), ("clang", T.w(3, 1), -6), ("groan", T.w(3, 3), -10), ("sting", T.l0(4)),
            ("dig", T.l0(5), -6), ("pop", T.w(5, 6)), ("tick", T.l0(6)), ("pump", T.l0(7), -8),
            ("pump", T.w(8, 2), -8), ("boing", T.w(9, 3), -8), ("whoosh", T.l0(10), -8), ("pop", T.w(10, 2)),
            ("tick", T.l0(12)), ("ding", T.w(13, 2)), ("ding", T.l0(14)), ("whoosh", T.w(14, 5), -6)]


def music_cues(T):
    return [(0.0, "Carefree.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled at the problem; dead stop before «they dug under it»; lift on «arrived intact»."""
    return [("muffle", T.l0(2), T.l1(4)), ("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(13), T.l1(13))]
