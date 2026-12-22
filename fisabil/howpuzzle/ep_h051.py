"""FS-H051 «كيف يرتفع جسر البرج في لندن» — Tower Bridge's bascules.

The road over the central span is two bascules (leaves), each turning about a pivot at its tower; each weighs more
than a thousand tonnes. Behind each pivot, in the chamber inside the pier under the tower, hangs a counterweight that
balances the leaf like a seesaw with a child at each end, so a small push is enough to swing it. From 1894 steam
engines pumped water under pressure into the hydraulic engines that turned the gears; since 1976 the machinery is
electric and uses oil hydraulics. A lift takes a few minutes, then the road returns to traffic.

Bridge along x, camera on -y. hotel() (the teaser) is reused by FS-Q051.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_q050 import tower_bridge, set_bascules
    from mathutils import Vector
except ImportError:      # post.py imports this file outside Blender
    K = PR = tower_bridge = set_bascules = Vector = None

HIGHLIGHT = ["ينشق", "لندن", "قطعتان", "محورين", "مليون", "الآلات", "الموازنة", "الأرجوحة", "طفلان", "والثقل",
             "الخفيف", "البخار", "التروس", "الكهرباء", "دقائق", "تنتهي"]

LONDON = {"bg": "grad:a8c8e8:f0e8d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
INSIDE = {"bg": "grad:3a3048:7a6a80", "clouds": False, "vignette": 0.35}
PARK = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
ENGINE = {"bg": "grad:2a2a3a:6a6a7a", "clouds": False, "vignette": 0.35}
NIGHT = {"bg": "grad:1a2450:6a78b0", "clouds": False, "vignette": 0.3}


def ship(name, loc, s=1.0):
    g = K.empty(name, loc, scale=s)
    K.box(name + "_hull", (0, 0, 0.3), (1.4, 4.2, 0.8), "red", parent=g, bevel=0.1)
    K.box(name + "_deck", (0, 0, 0.75), (1.3, 4.0, 0.1), "wood", parent=g)
    K.box(name + "_cab", (0, 0.9, 1.2), (1.0, 1.2, 0.8), "white", parent=g)
    K.cyl(name + "_mast", (0, -0.6, 2.4), 0.08, 3.4, "wood_d", parent=g, verts=8)
    K.cyl(name + "_fun", (0, 0.9, 1.9), 0.25, 0.7, "ink", parent=g, verts=12)
    return g


def car(name, loc, col):
    g = K.empty(name, loc)
    K.box(name + "_b", (0, 0, 0.25), (0.9, 0.45, 0.3), col, parent=g, bevel=0.06)
    K.box(name + "_t", (-0.05, 0, 0.48), (0.5, 0.4, 0.2), "glass", parent=g, bevel=0.04)
    return g


def gear(name, loc, r, teeth, m, axis="y"):
    g = K.empty(name, loc, rot=(math.pi / 2, 0, 0) if axis == "y" else (0, 0, 0))
    K.cyl(name + "_disc", (0, 0, 0), r, 0.3, m, parent=g, verts=32)
    K.cyl(name + "_hub", (0, 0, 0), r * 0.25, 0.4, "steel_d", parent=g, verts=16)
    for k in range(teeth):
        a = 2 * math.pi * k / teeth
        K.box(name + "_t%d" % k, ((r + 0.08) * math.cos(a), (r + 0.08) * math.sin(a), 0), (0.22, 0.18, 0.3), m,
              parent=g, rot=(0, 0, a))
    return g


def hotel(S, name="ht", loc=(0, 0, 0), rooms=60, w=2.0, floors=3):
    """an endless hotel: a row of rooms running away along +y, each with a door, a lit window and a number slot.
    S.doors[k] is room k+1's door (y grows with the room number)."""
    x0, y0, z0 = loc
    L = rooms * w
    K.box(name + "_walk", (x0 - 1.2, y0 + L / 2 - w / 2, z0 + 0.05), (2.4, L + 4, 0.1), "stone")
    S.doors, S.wins = [], []
    for f in range(floors):
        K.box(name + "_wall%d" % f, (x0 + 0.5, y0 + L / 2 - w / 2, z0 + 1.6 + 3.0 * f), (1.0, L, 3.0),
              ("cream", "brick", "cream")[f % 3])
    for k in range(rooms):
        y = y0 + k * w
        S.doors.append(K.box(name + "_door%d" % k, (x0 - 0.02, y, z0 + 1.1), (0.08, 0.9, 1.9), "wood_d"))
        for f in range(1, floors):
            S.wins.append(K.box(name + "_w%d_%d" % (k, f), (x0 - 0.02, y, z0 + 1.7 + 3.0 * f), (0.06, 0.8, 1.0),
                                "yellow"))
    K.box(name + "_roof", (x0 + 0.5, y0 + L / 2 - w / 2, z0 + 3.0 * floors + 0.25), (1.4, L, 0.3), "navy")
    return S.doors


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the bridge splits in two and rises for a ship ----------------
    def b0(S):
        tower_bridge(S, cw=False)
        S.sh = ship("ship", (0, -14, 0), s=1.1)
        S.cars = [car("car%d" % k, (-14 + 3.0 * k, -0.35 + 0.7 * (k % 2), 1.6 + 0.12), c)
                  for k, c in enumerate(("red", "yellow", "blue", "white", "green"))]
        S.axle = [K.cyl("axle%d" % k, (sx * 3.0, 0, 1.6), 0.28, 2.0, "yellow", rot=(math.pi / 2, 0, 0), verts=16)
                  for k, sx in enumerate((-1, 1))]
        S.anchors.update(leafL=(-1.5, 0, 3.6), leafR=(1.5, 0, 3.6), pivL=(-3.0, 0, 2.4), pivR=(3.0, 0, 2.4))

    def a0(S, u, lt, t):
        op = K.ease(K.seg(t, T.w(0, 2), T.w(0, 5))) * (1 - K.ease(K.seg(t, T.l0(2) + 0.4, T.l0(2) + 1.4)))
        op2 = math.sin(math.pi * K.seg(t, T.w(2, 2), T.l1(2))) * 0.35
        set_bascules(S, math.radians(78) * op + op2)
        S.sh.location.y = -14 + 30 * K.seg(t, T.w(0, 5), T.l1(1) + 0.6)
        for k, c in enumerate(S.cars):
            c.location.x = -14 + 3.0 * k
            K.hide(c, True)
        for a in S.axle:
            K.hide(a, t < T.w(2, 4))
        if t < T.l0(2):
            K.cam_orbit((0, 0, 4.0), 30.0, -18 + 10 * u, 12, 28)
        else:
            f = K.ease(K.seg(t, T.l0(2), T.l0(2) + 1.0))
            K.cam_path(f, dict(target=(0, 0, 4.0), dist=30.0, yaw=-10, pitch=12, lens=28),
                       dict(target=(0, 0, 2.6), dist=20.0, yaw=-4, pitch=8, lens=28))
    add(0.0, b0, a0, "hook", LONDON)

    # ---------------- the cut-away: pivot, leaf and the counterweight in the chamber ----------------
    def b1(S):
        D = 1.6
        # everything is cut along y = 0, so the front faces are the section
        K.box("bed", (0, 15.0, -5.6), (80, 30, 4.0), "sand_d")
        K.box("river", (20.0, 15.0, -1.8), (40, 30, 3.6), "blue")
        K.box("bank", (-20.4, 15.0, -1.2), (32, 30, 5.6), "stone")
        K.box("road_l", (-20.4, 0.9, D - 0.1), (32, 1.8, 0.2), "asphalt")
        K.box("pier_l", (-4.1, 0.9, -1.0), (0.6, 1.8, 5.2), "stone")
        K.box("pier_r", (-0.2, 0.9, -1.0), (0.4, 1.8, 3.6), "stone")
        K.box("pier_f", (-2.2, 0.9, -3.3), (4.4, 1.8, 0.6), "stone")
        K.box("pier_back", (-2.2, 1.85, -1.0), (3.8, 0.1, 4.6), "stone_d")
        K.box("tower_sec", (-2.2, 0.9, 4.6), (4.4, 1.8, 5.6), "cream")
        K.box("tower_band", (-2.2, 0.85, 3.3), (4.5, 1.8, 0.2), "stone_d")
        S.piv = K.empty("piv", (0, 0.9, D))
        K.box("leaf", (2.6, 0, 0), (5.2, 1.6, 0.3), "asphalt", parent=S.piv)
        K.box("leaf_rail", (2.6, -0.75, 0.3), (5.0, 0.06, 0.3), "red", parent=S.piv)
        K.box("arm", (-1.0, 0, 0), (2.0, 1.2, 0.3), "steel", parent=S.piv)
        S.cwt = K.box("cw", (-1.6, 0, -0.7), (1.4, 1.3, 1.2), "steel_d", parent=S.piv, bevel=0.05)
        K.cyl("pin", (0, 0.4, D), 0.3, 1.0, "yellow", rot=(math.pi / 2, 0, 0), verts=16)
        S.push = PR.arrow3d("push", (-1.0, 0.0, 1.0), (-1.0, 0.0, 0.1), "yellow", r=0.1, head=0.35)
        S.anchors.update(pivot=(0, 0, D + 0.8), cw=(-1.6, 0, D - 0.4), leaf=(3.0, 0, D + 0.8),
                         road=(3.6, 0, D + 1.6), weight=(-1.6, 0, D - 1.6))

    def a1(S, u, lt, t):
        ang = 0.0
        if t >= T.w(8, 2):
            ang = math.radians(70) * K.ease(K.seg(t, T.w(8, 2), T.l1(8) + 0.4))
        S.piv.rotation_euler = (0, -ang, 0)
        K.hide(S.push, not (T.w(8, 2) <= t < T.l1(8) + 0.4))
        K.cam_orbit((0.6, 0, 0.2), 20.0, -6 + 4 * u, 3, 28)
    add(T.l0(5), b1, a1, "chamber", INSIDE)

    # ---------------- like a seesaw with a child at each end ----------------
    def b2(S):
        K.box("grass", (0, 0, -0.1), (60, 60, 0.2), "green")
        K.cyl("fulcrum", (0, 0, 0.45), 0.6, 0.9, "red", verts=3, rot=(math.pi / 2, 0, 0))
        S.plank = K.empty("plank", (0, 0, 0.95))
        K.box("plank_b", (0, 0, 0), (6.0, 0.6, 0.16), "wood", parent=S.plank)
        S.kids = [K.Bean("kid%d" % k, (sx * 2.6, 0, 0.08), body=("orange", "teal")[k], h=0.8, parent=S.plank,
                         rot=math.radians(-sx * 20)) for k, sx in enumerate((-1, 1))]
        for k in range(3):
            PR.tree("tr%d" % k, (-6 + 6 * k, 8, 0), h=3.5, seed=k)
        S.anchors.update(seesaw=(0, 0, 2.6))

    def a2(S, u, lt, t):
        S.plank.rotation_euler = (0, 0.18 * math.sin(t * 1.6), 0)
        for k, kd in enumerate(S.kids):
            kd.pose(t + k, arms=(1.2, 1.2), mouth=0.4, brow=0.3)
        K.cam_orbit((0, 0, 1.4), 16.5, -6 + 8 * u, 10, 28)
    add(T.l0(6), b2, a2, "seesaw", PARK)
    add(T.l0(7), b1, a1, "balance", INSIDE)

    # ---------------- steam, then water pressure in the pipes turning the gears; today electricity and oil ----------------
    def b3(S):
        K.box("floor", (0, 0, -0.1), (40, 40, 0.2), "conc_d")
        K.box("wallb", (0, 4.0, 4.0), (40, 0.2, 8.0), "brick")
        S.boiler = K.join([K.cyl("boil", (-4.2, 0.6, 1.2), 1.0, 2.6, "red", rot=(0, math.pi / 2, 0), verts=24),
                           K.cyl("chim", (-4.8, 0.6, 3.0), 0.25, 2.0, "ink", verts=12)], "boiler")
        S.motor = K.join([K.box("mot", (-4.2, 0.6, 0.9), (2.0, 1.4, 1.6), "steel", bevel=0.1),
                          K.cyl("mot_fan", (-3.15, 0.6, 0.9), 0.5, 0.15, "steel_d", rot=(0, math.pi / 2, 0)),
                          K.cyl_between("cable", (-5.2, 0.6, 1.4), (-7.5, 0.6, 4.0), 0.07, "yellow")], "motor")
        S.puffs = [K.sphere("pf%d" % k, (-4.8, 0.6, 4.0), 0.35, "white", seg=8, rings=5) for k in range(5)]
        pts = [(-2.9, 0.6, 1.2), (-1.0, 0.6, 1.2), (-1.0, 0.6, 2.8), (1.4, 0.6, 2.8)]
        S.pipe_pts = [Vector(p) for p in pts]
        for k in range(len(pts) - 1):
            K.cyl_between("pp%d" % k, pts[k], pts[k + 1], 0.13, "steel_d")
        S.drops = [K.sphere("dr%d" % k, pts[0], 0.22, "blue", seg=8, rings=5) for k in range(10)]
        S.oil = [K.sphere("ol%d" % k, pts[0], 0.22, "gold", seg=8, rings=5) for k in range(10)]
        K.cyl("ram", (1.9, 0.6, 2.8), 0.5, 1.2, "steel", rot=(0, math.pi / 2, 0), verts=20)
        S.g1 = gear("g1", (3.4, 0.0, 2.8), 1.0, 14, "gold")
        S.g2 = gear("g2", (5.08, 0.0, 2.8), 0.6, 9, "orange")
        S.anchors.update(boiler=(-4.2, 0.6, 3.6), pipes=(0.2, 0.6, 3.6), gears=(4.0, 0, 4.4), motor=(-4.2, 0.6, 2.6))

    def along(pts, f):
        segs = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]
        d = (f % 1.0) * sum(segs)
        for i, ln in enumerate(segs):
            if d <= ln:
                return pts[i].lerp(pts[i + 1], d / ln)
            d -= ln
        return pts[-1]

    def a3(S, u, lt, t):
        now = t >= T.l0(11)
        K.hide(S.boiler, now)
        K.hide(S.motor, not now)
        for k, p in enumerate(S.puffs):
            ph = (t * 0.6 + k / 5.0) % 1.0
            p.location = (-4.8 + 0.4 * math.sin(k), 0.6, 4.0 + 3.0 * ph)
            p.scale = (0.5 + ph, 0.5 + ph, 0.5 + ph)
            K.hide(p, now)
        flow = t >= T.w(10, 1)
        for k, (d, o) in enumerate(zip(S.drops, S.oil)):
            pos = along(S.pipe_pts, t * 0.35 + k / 10.0)
            d.location = pos
            o.location = pos
            K.hide(d, not flow or now)
            K.hide(o, not now)
        spin = 0.0 if t < T.w(10, 4) else (t - T.w(10, 4)) * 1.2
        S.g1.rotation_euler = (math.pi / 2, 0, spin)
        S.g2.rotation_euler = (math.pi / 2, 0, -spin * 14 / 9 + math.pi / 9)
        K.cam_orbit((0.3, 0.4, 2.4), 26.0, -6 + 8 * u, 8, 28)
    add(T.l0(9), b3, a3, "engine", ENGINE)

    # ---------------- up in minutes, then back to the cars ----------------
    def a4(S, u, lt, t):
        up = K.ease(K.seg(t, T.l0(12), T.w(12, 3))) * (1 - K.ease(K.seg(t, T.w(12, 4), T.w(12, 6))))
        set_bascules(S, math.radians(78) * up)
        S.sh.location.y = -14 + 30 * K.seg(t, T.w(12, 1), T.w(12, 4))
        for a in S.axle:
            K.hide(a, True)
        cf = K.seg(t, T.w(12, 6), T.l1(12) + 0.6)
        for k, c in enumerate(S.cars):
            K.hide(c, t < T.w(12, 6))
            c.location.x = -14 + 3.0 * k + 14 * cf
        K.cam_orbit((0, 0, 4.0), 30.0, -14 + 8 * u, 14, 28)
    add(T.l0(12), b0, a4, "again", LONDON)

    # ---------------- teaser: the hotel whose rooms never end ----------------
    def bt(S):
        K.box("street", (0, 60, -0.1), (200, 200, 0.2), "asphalt")
        hotel(S, "ht", (0, 0, 0), rooms=70, floors=3)
        for k in range(12):
            K.sphere("lamp%d" % k, (-2.6, k * 6.0, 3.2), 0.25, "yellow", seg=8, rings=5)
            K.cyl("lp%d" % k, (-2.6, k * 6.0, 1.5), 0.06, 3.2, "ink", verts=8)

    def at(S, u, lt, t):
        K.cam_look((-5.5 + 0.5 * u, -6.0 + 1.5 * u, 3.6), (0.0, 30.0, 3.0), 28)
    add(T.w(13, 5), bt, at, "teaser", NIGHT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="ينشق نصفين!", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="جسر البرج في لندن", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="قطعتان", anchor="leafL", dy=-60, size=105, bg=Y_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="محورين", anchor="pivR", dy=50, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="أكثر من مليون كيلوغرام", x=0.5, y=0.13, size=88, bg=R)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="فكيف ترفعها الآلات؟", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="المحور", anchor="pivot", dy=-50, size=100, bg=Y_)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="ثقل الموازنة", anchor="weight", dy=40, size=95, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="الأرجوحة", anchor="seesaw", dy=-60, size=105, bg=Y_)
    add(type="card", t0=T.w(7, 0), t1=T.l1(7) + 0.1, text="الطريق", anchor="road", dy=-30, size=105, bg=W_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="الثقل", anchor="weight", dy=40, size=105, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="الدفع الخفيف", x=0.5, y=0.13, size=100, bg=G_)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="البخار", anchor="boiler", dy=-60, size=110, bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="الماء", anchor="pipes", dy=-40, size=105, bg=B)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="التروس", anchor="gears", dy=-50, size=105, bg=Y_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="الكهرباء والزيت", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="في دقائق", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="فندق الغرف التي لا تنتهي", x=0.5, y=0.14, size=88,
        bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("clang", T.w(0, 2), -6), ("stamp", T.w(1, 1)), ("pop", T.w(2, 1)),
            ("pop", T.w(2, 4)), ("thud", T.w(3, 5), -4), ("pop", T.l0(4)), ("clang", T.w(5, 1), -8),
            ("thud", T.w(5, 4), -4), ("pop", T.w(6, 2)), ("pop", T.w(7, 0)), ("pop", T.w(7, 3)),
            ("whoosh", T.w(8, 3), -8), ("whoosh", T.w(9, 4), -8), ("pop", T.w(10, 1)), ("clang", T.w(10, 5), -10),
            ("ding", T.w(11, 2)), ("ding", T.w(12, 3)), ("ding", T.l0(13)), ("whoosh", T.w(13, 5), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the counterweight is shown; lift as the bridge rises again."""
    return [("cut", T.l0(5) - 0.5, T.l0(5)), ("lift", T.l0(12), T.l1(12))]
