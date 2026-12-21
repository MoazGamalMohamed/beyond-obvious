"""FS-H056 «كيف يصمد المطار أمام الزلزال» — base isolation on sliding (friction-pendulum) bearings.

Sources: ENR "New Terminal Sets Seismic Safety Record With 300 Isolators" (enr.com/articles/4661); Arup project page
"Sabiha Gökçen Terminal"; Zekioglu et al. 2009 (ITU) on the SGIA terminal. The international terminal of Istanbul's
Sabiha Gökçen airport (opened 2009), near the North Anatolian Fault, stands on 300 friction-pendulum isolators: each
is a steel dish with a concave (spherical) surface and an articulated slider under the column. In an earthquake the
ground and the dishes move under the sliders while the building lags behind; because the dish is curved, gravity
brings the building back to the centre like a slow pendulum. The forces reaching the building drop sharply (design
reports: roughly 80 % less).

Units: 1 = about 3 m outside; close-ups larger. Camera on -y. terminal() is reused by FS-Q055's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_q056 import beach
except ImportError:      # post.py imports this file outside Blender
    K = PR = beach = None

HIGHLIGHT = ["الزلزال", "بعنف", "ينهار", "المطار", "إسطنبول", "الزلازل", "قليلا", "سر", "يلتصق", "ثلاثمئة",
             "قاعدة", "صحن", "مقعر", "ينزلق", "بحرية", "مكانه", "الوسط", "كالأرجوحة", "أضعف", "الغريق"]

SKY = {"bg": "grad:7cc8ff:fff4d6", "clouds": True, "sun": (0.4, -0.7, 0.6)}
STORM = {"bg": "grad:4a4f6a:b0b8cc", "clouds": True, "sun": (0.2, -0.6, 0.5)}
CUT = {"bg": "grad:2b3a52:8aa0c0", "clouds": False, "vignette": 0.35}
WARM = {"bg": "grad:ffb070:fff0c8", "clouds": True, "sun": (-0.5, -0.6, 0.5)}


def quake(t, a=0.45):
    return a * (math.sin(11 * t) + 0.6 * math.sin(17 * t + 1.0))


def terminal(S, loc=(0, 0, 0), w=18.0, d=8.0, isolated=True):
    """ground slab (S.ground, moves with the quake), isolator row, terminal hall above (S.bld)."""
    x, y, z = loc
    S.ground = K.empty("gnd", (x, y, z))
    K.box("gslab", (0, 0, -0.5), (200, 200, 1.0), "sand_d", parent=S.ground)
    K.box("apron", (0, -d, 0.02), (w + 20, 8, 0.06), "asphalt", parent=S.ground)
    S.bld = K.empty("bld", (x, y, z))
    if isolated:
        for k in range(10):
            xx = -w / 2 + 1.0 + (w - 2.0) * k / 9
            for yy in (-d / 2 + 0.6, d / 2 - 0.6):
                K.cyl("iso%d_%d" % (k, yy > 0), (xx, yy, 0.12), 0.35, 0.24, "steel", parent=S.ground, verts=16)
    K.box("hall", (0, 0, 2.2), (w, d, 3.6), "white", parent=S.bld)
    K.box("glassf", (0, -d / 2 - 0.02, 2.0), (w - 1.0, 0.05, 2.6), "glass", parent=S.bld)
    K.box("roof", (0, 0, 4.25), (w + 1.6, d + 1.6, 0.5), "conc_d", parent=S.bld)
    for k in range(5):
        K.cyl("dome%d" % k, (-w / 2 + 2 + (w - 4) * k / 4, 0, 4.5), 1.0, 0.5, "glassb", parent=S.bld, r2=0.3, verts=20)
    K.box("tower", (w / 2 + 3, 1.0, 5.0), (1.4, 1.4, 10.0), "concrete", parent=S.ground)
    K.cyl("cab", (w / 2 + 3, 1.0, 10.5), 1.4, 1.2, "glassb", parent=S.ground, verts=16)


def plain(name, loc, floors=6):
    """an ordinary block fixed to the ground: sways with it."""
    g = K.empty(name, loc)
    for f in range(floors):
        K.box(name + "_f%d" % f, (0, 0, 0.6 + 1.2 * f), (3.0, 3.0, 1.1), "brick" if f % 2 else "stone", parent=g)
        K.box(name + "_w%d" % f, (0, -1.51, 0.6 + 1.2 * f), (2.2, 0.04, 0.5), "glass", parent=g)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- an earthquake: an ordinary building shakes with the ground ----------
    def b0(S):
        S.ground = K.empty("gnd")
        K.box("gslab", (0, 0, -0.5), (200, 200, 1.0), "weed", parent=S.ground)
        K.box("road", (0, -4, 0.02), (60, 3, 0.06), "asphalt", parent=S.ground)
        S.p = plain("blk", (0, 0, 0), floors=7)
        S.p2 = plain("blk2", (5, 3, 0), floors=5)
        S.cracks = [K.box("cr%d" % k, (-1.0 + 0.6 * k, -1.53, 1.5 + 1.3 * (k % 3)), (0.5, 0.02, 0.08), "ink",
                          rot=(0, 0.6 * (-1) ** k, 0)) for k in range(5)]
        for c in S.cracks:
            c.parent = S.p

    def a0(S, u, lt, t):
        q = quake(t, 0.5) if t > 0.3 else 0
        S.ground.location.x = q
        for g, k in ((S.p, 1.0), (S.p2, 0.8)):
            g.location.x = (5 if g is S.p2 else 0) + q
            g.rotation_euler.y = -0.06 * k * math.sin(11 * t - 0.8)
        for c in S.cracks:
            K.hide(c, t < T.w(1, 5))
        K.cam_orbit((1.5, 0, 3.6), 17.0 - 2 * u, -25 + 10 * u, 10, 28)
        return {"bg": "grad:4a4f6a:b0b8cc"}
    add(0.0, b0, a0, "quake", STORM)

    # ---------- this airport, near the fault line: hardly shakes ----------
    def b1(S):
        terminal(S)
        S.anchors.update(bld=(0, 0, 5.4), fault=(-6, -8, 0.4))
        S.fault = K.box("fault", (-6, -8.5, 0.07), (40.0, 0.25, 0.04), "red")

    def a1(S, u, lt, t):
        q = quake(t, 0.5)
        S.ground.location.x = q
        S.bld.location.x = 0.08 * q
        K.cam_orbit((0, 0, 2.6), 32.0 - 5 * u, -30 + 20 * u, 14, 28)
    add(T.l0(2), b1, a1, "airport", SKY)

    # ---------- the secret: it does not hold on to the ground ----------
    def b2(S):
        terminal(S)
        S.anchors.update(gap=(-6.5, -4.0, 0.3))

    def a2(S, u, lt, t):
        q = quake(t, 0.35) if t < T.l0(6) else 0.0
        S.ground.location.x = q
        S.bld.location.x = 0.08 * q
        K.cam_orbit((-6.0, -3.6, 0.6), 7.0, -12 + 8 * u, 2, 28)
    add(T.l0(4), b2, a2, "under", CUT)

    # ---------- three hundred bases: the whole grid under the hall ----------
    def b3(S):
        K.box("gslab", (0, 0, -0.5), (200, 200, 1.0), "sand_d")
        S.isos = []
        for i in range(20):
            for j in range(15):
                S.isos.append(K.cyl("i%d_%d" % (i, j), (-9.5 + i, -7.0 + j, 0.15), 0.3, 0.3, "steel", verts=12))
        K.join(S.isos, "isos")
        S.anchors.update(grid=(0, -7.5, 0.5))

    def a3(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 42.0, 88 + 4 * u, 72, 28)
    add(T.l0(6), b3, a3, "grid", dict(CUT, subcut=0))     # counted claim: no punch-in crop

    # ---------- one base, cut away: the curved steel dish and the slider under the column ----------
    RD = 5.0          # radius of the dish curve
    def dish_pts(n=24, span=1.6):
        return [(span * (k / n * 2 - 1), 0, RD - math.sqrt(RD * RD - (span * (k / n * 2 - 1)) ** 2) + 0.6)
                for k in range(n + 1)]

    def b4(S):
        S.ground = K.empty("gnd")
        K.box("gslab", (0, 0, -0.5), (60, 20, 1.0), "sand_d", parent=S.ground)
        K.box("base", (0, 0, 0.25), (3.6, 2.0, 0.5), "steel_d", parent=S.ground)
        pts = dish_pts()
        d = K.join([K.cyl_between("ds%d" % k, pts[k], pts[k + 1], 0.12, "steel", verts=8) for k in range(len(pts) - 1)],
                   "dish")
        d.parent = S.ground
        S.top = K.empty("top")
        K.box("col", (0, 0, 3.0), (0.9, 0.9, 3.6), "concrete", parent=S.top)
        K.box("colcap", (0, 0, 1.1), (1.3, 1.3, 0.25), "steel_d", parent=S.top)
        S.slider = K.sphere("slider", (0, 0, 0.82), 0.32, "yellow", scale=(1.0, 1.0, 0.7), seg=20, rings=10,
                            parent=S.top)
        K.box("floor", (0, 0, 4.9), (8.0, 3.0, 0.3), "white", parent=S.top)
        S.anchors.update(dish=(1.2, 0, 0.9), slider=(-0.6, 0, 0.9), col=(0.6, 0, 3.0))

    def a4(S, u, lt, t):
        shake = K.seg(t, T.l0(9), T.l1(10))
        swing = K.seg(t, T.l0(11), T.l1(11))
        q = 0.0
        if T.l0(9) <= t < T.l0(11):
            q = 1.0 * math.sin(2 * math.pi * 1.3 * (t - T.l0(9)))
        S.ground.location.x = q
        # building lags: stays near x = 0; when the ground stops off-centre, it swings back to the middle
        off = 0.0
        if t >= T.l0(11):
            off = 0.9 * math.cos(2 * math.pi * 0.6 * (t - T.l0(11))) * math.exp(-1.2 * (t - T.l0(11)))
            S.ground.location.x = 0.9
            off = 0.9 - off
        rel = (off if t >= T.l0(11) else 0.05 * q) - S.ground.location.x
        lift = RD - math.sqrt(max(0.0, RD * RD - rel * rel))
        S.top.location = ((off if t >= T.l0(11) else 0.05 * q), 0, lift)
        K.cam_orbit((0.3, 0, 1.6), 9.5, -4, 4, 30)
    add(T.l0(7), b4, a4, "dish", CUT)

    # ---------- side by side: the fixed block shakes hard, the isolated hall barely moves ----------
    def b5(S):
        terminal(S, (3, 0, 0), w=12.0, d=6.0)
        S.p = plain("blk", (-9.0, 0.0, 0.0), floors=6)
        S.anchors.update(bld=(3, 0, 5.4), blk=(-9.0, 0, 8.0))

    def a5(S, u, lt, t):
        q = quake(t, 0.45)
        S.ground.location.x = q
        S.p.location.x = -9.0 + q
        S.p.rotation_euler.y = -0.07 * math.sin(11 * t - 0.8)
        S.bld.location.x = 3 + 0.08 * q
        K.cam_orbit((-2.0, 0, 3.0), 30.0, -10 + 10 * u, 12, 28)
    add(T.l0(12), b5, a5, "compare", WARM)

    # ---------- teaser: the lifeguard on the beach ----------
    def b6(S):
        beach(S)
        S.anchors.update(swim=(4.0, 8.0, 1.2))

    def a6(S, u, lt, t):
        K.cam_orbit((0, 2.0, 0.5), 26.0, -20 + 10 * u, 30, 28)
    add(T.l0(13), b6, a6, "tease", SKY)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="تهتز الأرض بعنف", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="وقد ينهار", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="إسطنبول", anchor="bld", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="خط الزلازل", anchor="fault", dy=40, size=95, bg=R)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="لا يهتز إلا قليلا", x=0.5, y=0.13, size=95, bg=G_)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="ما سر هذا المبنى؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="لا يلتصق بالأرض", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="ثلاثمئة قاعدة", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="صحن حديد", anchor="dish", dx=170, dy=60, size=100, bg=W_)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="مقعر", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="رأس العمود", anchor="col", dx=200, dy=0, size=95, bg=G_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="المبنى في مكانه", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(11, 6), t1=T.l1(11) + 0.1, text="إلى الوسط", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(11, 7), t1=T.l1(11) + 0.1, text="كالأرجوحة", x=0.5, y=0.21, size=105, bg=W_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="أضعف بكثير", anchor="bld", dy=-60, size=105, bg=G_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.6, text="أسرع طريق إلى الغريق", x=0.5, y=0.14, size=88, bg=Y_)
    return O


def sfx(T):
    return [("rumble", 0.2, -4), ("groan", T.w(1, 5), -8), ("rumble", T.l0(2), -10), ("pop", T.w(2, 3)),
            ("ding", T.w(3, 2)), ("sting", T.l0(4)), ("pop", T.w(5, 1)), ("pop", T.w(6, 3)), ("clang", T.w(7, 3), -6),
            ("whoosh", T.w(8, 2), -8), ("rumble", T.l0(9), -8), ("ding", T.w(10, 1)), ("whoosh", T.w(11, 3), -10),
            ("ding", T.w(12, 4)), ("splash", T.l0(13), -8)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the quake opening; cut before the secret; lift as the hall swings back."""
    return [("muffle", 0.0, T.l1(1)), ("cut", T.l0(5) - 0.4, T.l0(5)), ("lift", T.l0(11), T.l1(12))]
