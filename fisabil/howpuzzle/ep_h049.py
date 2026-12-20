"""FS-H049 «كيف هبطت المركبة على المريخ بالحبال» — the sky crane (Curiosity 2012, Perseverance 2021).

Entry at more than 20,000 km/h; about seven minutes to stop. The heat shield brakes in the thin air and glows; a
supersonic parachute opens but Mars air is too thin to land on it; the descent stage drops free and fires its
rockets, hovers about 20 m above the ground and lowers the rover on three cables until the wheels touch; the
engines stay high so they do not blast up dust or dig a crater. Then the cables are cut and the crane flies away
to crash at a safe distance.

Mars scene: ground z = 0, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h047 import canopy
    from mathutils import Vector
except ImportError:      # post.py imports this file outside Blender
    K = PR = canopy = Vector = None

HIGHLIGHT = ["الرافعه", "ناسا", "عشرين", "سبع", "يتوهج", "المظلة", "خفيف", "محركاتها", "تقف", "حبال",
             "الأرض", "الغبار", "بعيدا", "السلحفاة"]

MARS = {"bg": "grad:f0a070:ffe0c0", "clouds": False, "vignette": 0.25}
SPACE = {"bg": "grad:05030f:2a1640", "clouds": False, "vignette": 0.45}
HIGHSKY = {"bg": "grad:c87850:f8d0a8", "clouds": False, "vignette": 0.3}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}


def ground(S, rocks=12):
    K.box("mars", (0, 0, -0.1), (120, 120, 0.2), "clay")
    for k in range(rocks):
        K.rock("rk%d" % k, (-14 + 2.6 * k, 5 + 3 * (k % 3), 0.2), 0.4 + 0.25 * (k % 3), "rockbed", seed=k)
    for k in range(4):
        K.sphere("hill%d" % k, (-30 + 20 * k, 40, -6), 12, "sand_d", scale=(1.6, 1, 0.6), seg=20, rings=10)


def crane(name, loc=(0, 0, 0)):
    g = K.empty(name, loc)
    K.box(name + "_body", (0, 0, 0), (2.6, 1.8, 0.7), "gold", parent=g, bevel=0.05)
    S_fl = []
    for sx in (-1.4, 1.4):
        for sy in (-1.0, 1.0):
            K.cyl(name + "_n%d%d" % (sx > 0, sy > 0), (sx, sy, -0.2), 0.22, 0.5, "dark", parent=g, verts=12)
            S_fl.append(K.cyl(name + "_f%d%d" % (sx > 0, sy > 0), (sx, sy, -0.9), 0.2, 1.0, "orange", parent=g,
                              verts=12, r2=0.02))
    return g, S_fl


def rover(name, loc=(0, 0, 0)):
    g = K.empty(name, loc)
    K.box(name + "_body", (0, 0, 0.6), (2.0, 1.4, 0.6), "white", parent=g, bevel=0.04)
    K.cyl(name + "_mast", (0.6, 0, 1.4), 0.08, 1.0, "grey", parent=g, verts=8)
    K.box(name + "_head", (0.6, 0, 1.95), (0.4, 0.3, 0.25), "grey", parent=g)
    for k in range(6):
        K.cyl(name + "_w%d" % k, (-0.8 + 0.8 * (k % 3), (-0.85 if k < 3 else 0.85), 0.25), 0.25, 0.22, "dark",
              rot=(math.pi / 2, 0, 0), parent=g, verts=14)
    return g


def capsule(name, loc=(0, 0, 0)):
    """entry capsule: heat shield (wide shallow cone, nose down) + back shell."""
    g = K.empty(name, loc)
    K.cyl(name + "_shield", (0, 0, 0), 2.2, 0.6, "wood_d", parent=g, r2=0.6, verts=28)
    K.cyl(name + "_back", (0, 0, 1.2), 2.1, 1.8, "white", parent=g, r2=0.9, verts=28)
    return g


def set_cables(S, top, bot, n=3):
    for k, c in enumerate(S.cables):
        a = 2 * math.pi * k / n
        p0 = Vector((top[0] + 0.7 * math.cos(a), top[1] + 0.5 * math.sin(a), top[2] - 0.35))
        p1 = Vector((bot[0] + 0.5 * math.cos(a), bot[1] + 0.4 * math.sin(a), bot[2] + 0.9))
        d = p1 - p0
        c.location = (p0 + p1) / 2
        c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        c.scale = (1, 1, max(0.01, d.length))


def tortoise(name, loc=(0, 0, 0), s=1.0, rot=0.0):
    """green tortoise facing -y: domed shell with plates, head, four legs, tail."""
    g = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    K.sphere(name + "_shell", (0, 0, 0.45), 0.8, "green", parent=g, scale=(1.0, 1.25, 0.62), seg=20, rings=10)
    for k in range(5):
        a = 2 * math.pi * k / 5
        K.sphere(name + "_pl%d" % k, (0.42 * math.cos(a), 0.52 * math.sin(a), 0.78), 0.2, "weed", parent=g,
                 scale=(1, 1, 0.4), seg=10, rings=6)
    K.sphere(name + "_head", (0, -1.15, 0.45), 0.3, "lime", parent=g, seg=14, rings=8)
    for sx in (-1, 1):
        K.sphere(name + "_eye%d" % (sx > 0), (sx * 0.13, -1.4, 0.55), 0.06, "ink", parent=g, seg=8, rings=6)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl(name + "_leg%d%d" % (sx > 0, sy > 0), (sx * 0.6, sy * 0.6, 0.15), 0.16, 0.3, "lime", parent=g,
                  verts=10)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b_land(S):
        ground(S)
        S.cr, S.fl = crane("crane", (0, 0, 7.5))
        S.rv = rover("rover", (0, 0, 5.0))
        S.cables = [K.cyl_between("cb%d" % k, (0, 0, 0), (0, 0, 1), 0.03, "white") for k in range(3)]
        S.puff = [K.sphere("ds%d" % k, (0, 0, 0), 0.6, "sand", seg=10, rings=6) for k in range(8)]
        S.anchors.update(crane=(0, 0, 8.6), rover=(1.6, 0, 1.5), ground=(0, 0, 0.3))

    def flames(S, t, on=True):
        for k, f in enumerate(S.fl):
            K.hide(f, not on)
            f.scale = (1, 1, 0.8 + 0.3 * math.sin(23 * t + k))

    def dust(S, amount):
        for k, p in enumerate(S.puff):
            a = 2 * math.pi * k / 8
            p.location = (2.2 * math.cos(a) * (1 + amount), 2.2 * math.sin(a) * (1 + amount), 0.2)
            p.scale = (amount, amount, amount)
            K.hide(p, amount < 0.05)

    # ---------------- hook: the crane hovers and lowers the rover on cables ----------------
    def a0(S, u, lt, t):
        f = K.ease(K.seg(t, 0.0, T.l1(1)))
        cz = 7.5 + 0.1 * math.sin(3 * t)
        rz = 5.6 - 5.2 * f
        S.cr.location = (0, 0, cz)
        S.rv.location = (0, 0, rz)
        set_cables(S, (0, 0, cz), (0, 0, rz))
        flames(S, t)
        dust(S, 0.0)
        K.cam_orbit((0, 0, 4.6), 16.0 - 2 * u, -24 + 12 * u, 10, 28)
    add(0.0, b_land, a0, "hook", MARS)

    # ---------------- entry: faster than 20,000 km/h, the shield glows ----------------
    def b1(S):
        S.cap = capsule("cap")
        S.glow = [K.sphere("gl%d" % k, (0, 0, 0), 2.4 - 0.18 * k, "orange" if k % 2 else "yellow", seg=16, rings=8,
                           scale=(1, 1, 0.5)) for k in range(10)]
        S.planet = K.sphere("planet", (0, 30, -70), 60, "clay", seg=48, rings=24)
        S.anchors.update(cap=(0, 0, 2.6))

    def a1(S, u, lt, t):
        S.cap.location = (0, 0, 0)
        S.cap.rotation_euler = (0.35, 0, 0.0)
        hot = K.seg(t, T.l0(4), T.l0(4) + 0.8)
        for k, g in enumerate(S.glow):
            K.hide(g, hot <= 0.0)
            g.location = (0, 0.55 * k * 0.4, -0.5 - 0.0 * k + 1.1 * k * 0.5)
            g.scale = (hot * (1.0 - 0.07 * k), hot * (1.0 - 0.07 * k), 0.35 * hot)
        S.planet.location = (0, 30, -70 + 6 * u)
        K.cam_orbit((0, 0, 0.6), 15.0, -60 + 30 * u, 8, 28)
    add(T.l0(2), b1, a1, "entry", SPACE)

    # ---------------- the parachute; Mars air is thin ----------------
    def b2(S):
        ground(S, 6)
        S.can = canopy("chute", (0, 0, 0), r=4.0, col="orange")
        S.cap = capsule("cap2", (0, 0, -0.6))
        S.cap.parent = S.can
        S.anchors.update(chute=(0, 0, 5.4))

    def a2(S, u, lt, t):
        op = K.back_out(K.seg(t, T.w(5, 1), T.w(5, 1) + 0.6))
        S.can.scale = (max(0.1, op), max(0.1, op), max(0.3, op))
        S.can.location = (0, 0, 22.0 - 3.0 * u)
        S.can.rotation_euler = (0.06 * math.sin(2 * t), 0, 0.2 * t)
        K.cam_orbit((0, 0, 23.0 - 3.0 * u), 21.0, -10 + 8 * u, 6, 28)
    add(T.l0(5), b2, a2, "chute", HIGHSKY)

    # ---------------- powered descent: the crane drops free and fires its engines ----------------
    def b3(S):
        b_land(S)
        S.shell = K.cyl("bshell", (0, 0, 0), 2.1, 1.8, "white", r2=0.9, verts=28)

    def a3(S, u, lt, t):
        tl = T.l0(7)
        f = K.seg(t, tl, T.l1(7))
        cz = 16.0 - 6.0 * K.ease(f)
        S.cr.location = (0, 0, cz)
        S.rv.location = (0, 0, cz - 1.2)
        S.shell.location = (1.5 * f, 0, 17.6 + 3.0 * f)
        set_cables(S, (0, 0, cz), (0, 0, cz - 1.2))
        flames(S, t, f > 0.15)
        dust(S, 0.0)
        hv = K.seg(t, T.l0(8), T.l1(8))
        if t >= T.l0(8):
            S.cr.location = (0, 0, 10.0 - 2.5 * K.ease(hv))
            S.rv.location = (0, 0, 10.0 - 2.5 * K.ease(hv) - 1.2)
            set_cables(S, S.cr.location, S.rv.location)
        K.cam_orbit((0, 0, 9.5 if t < T.l0(8) else 5.0), 20.0, -16 + 8 * u, 6, 28)
    add(T.l0(7), b3, a3, "power", MARS)

    # ---------------- three cables lower the rover until the wheels touch ----------------
    def a4(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(9), T.l1(10)))
        cz = 7.5 + 0.1 * math.sin(3 * t)
        rz = 6.3 - 6.3 * f
        S.cr.location = (0, 0, cz)
        S.rv.location = (0, 0, rz)
        set_cables(S, (0, 0, cz), (0, 0, rz))
        flames(S, t)
        dust(S, 0.15 * K.seg(t, T.l0(11), T.l1(11)))
        if t < T.l0(11):
            K.cam_orbit((0, 0, 3.8), 17.0, -14 + 8 * u, 8, 28)
        else:
            K.cam_orbit((0, 0, 4.2), 19.0, -30 + 8 * u, 12, 28)
    add(T.l0(9), b_land, a4, "lower", MARS)

    # ---------------- cut the cables; the crane flies off to crash far away ----------------
    def a5(S, u, lt, t):
        S.rv.location = (0, 0, 0.0)
        cut = t >= T.w(12, 1)
        f = K.seg(t, T.w(12, 3), T.l1(12) + 0.4)
        S.cr.location = (-14.0 * f * f, 6.0 * f, 7.5 + 3.0 * math.sin(math.pi * f) - 7.0 * f * f)
        S.cr.rotation_euler = (0, -0.6 * f, 0)
        set_cables(S, S.cr.location, (0, 0, 0))
        for c in S.cables:
            K.hide(c, cut)
        flames(S, t, f < 0.9)
        dust(S, 0.0)
        K.cam_orbit((-3.0, 0, 3.0), 22.0, -18 + 6 * u, 10, 28)
    add(T.l0(12), b_land, a5, "away", MARS)

    # ---------------- teaser: a runner and a tortoise ----------------
    def bt(S):
        K.box("track", (0, 0, -0.1), (40, 8, 0.2), "clay")
        for sy in (-1.2, 1.2):
            K.box("lane%d" % (sy > 0), (0, sy, 0.01), (40, 0.08, 0.02), "white")
        S.tt = tortoise("tort", (2.0, 0, 0), s=1.0, rot=math.radians(90))
        S.run = K.Bean("runner", (-4.0, 0, 0), body="red", h=1.5, rot=math.radians(-90))

    def at(S, u, lt, t):
        S.run.pose(t, hop=0.3, arms_fwd=(0.8, -0.8), lean=0.2)
        S.run.root.location = (-3.0 + 1.5 * u, 0, 0)
        S.tt.location = (2.0 + 0.2 * u, 0, 0)
        K.cam_orbit((-0.6, 0, 1.2), 20.0, -10 + 8 * u, 14, 28)
    add(T.w(13, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="فوق المريخ!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="الرافعة الطائرة", anchor="crane", dy=-40, size=95, bg=Y_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="20000 كيلومتر في الساعة", x=0.5, y=0.13, size=82,
        bg=W_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="سبع دقائق", x=0.5, y=0.13, size=115, bg=R)
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="يتوهج", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="المظلة العملاقة", anchor="chute", dy=-60, size=95, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="هواء المريخ خفيف", x=0.5, y=0.13, size=95, bg=B)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="محركاتها", anchor="crane", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="20 مترا", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="ثلاثة حبال", anchor="rover", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="تلمس الأرض", anchor="ground", dy=-30, size=100, bg=G_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="لا يتطاير الغبار", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="بعيدا", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: العداء السريع والسلحفاة", x=0.5, y=0.14,
        size=86, bg=W_)
    return O


def sfx(T):
    return [("rumble", 0.1, -10), ("air", T.w(0, 3), -10), ("pop", T.w(1, 1)), ("whoosh", T.l0(2), -4),
            ("pop", T.w(2, 4)), ("tick", T.w(3, 5)), ("tick", T.w(3, 5) + 0.5), ("fizz", T.w(4, 5), -6),
            ("boom", T.w(5, 1), -6), ("groan", T.w(6, 2), -10), ("rumble", T.w(7, 2), -6), ("pop", T.w(8, 2)),
            ("pop", T.w(9, 3)), ("thud", T.w(10, 1), -6), ("pop", T.w(11, 4)), ("clang", T.w(12, 1), -8),
            ("boom", T.l1(12), -8), ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the chute is not enough; a cut as the crane drops; lift at touchdown."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l0(7) - 0.4, T.l0(7)), ("lift", T.l0(10), T.l1(10))]
