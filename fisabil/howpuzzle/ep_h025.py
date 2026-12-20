"""FS-H025 «كيف ترفع العجلة القوارب» — the Falkirk Wheel (Scotland, 2002).

A rotating boat lift joining two canals: two water-filled gondolas (caissons) sit at the ends of opposed arms.
A boat sailing in pushes out water of exactly its own weight (Archimedes' principle), so the two gondolas always
weigh the same and the wheel stays balanced: a half turn (lifting boats about 24 m, some eight storeys) takes a few
minutes and only about 1.5 kWh, roughly the energy to boil eight kettles. Gears at the hub turn each gondola back
the other way as the wheel turns, so the gondolas stay level.

Wheel turns about the x axis; canals along x; camera off -y.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["تطفو", "فولكرك", "طوابق", "حوضان", "تدور", "أثقل", "يزيح", "يساوي", "أرخميدس", "الأحوال",
             "أباريق", "ينسكب", "تروس", "عكس", "الجوارب"]

SKY = {"bg": "grad:8fd3ff:fff1cc", "clouds": True, "sun": (0.4, -0.6, 0.7)}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}

HZ = 12.0                # hub height
RA = 10.0                # arm radius to the gondola pivots
GL, GW, GH = 7.0, 2.6, 1.5


def gondola(name, parent=None, loc=(0, 0, 0), water=0.7, col="white"):
    g = K.empty(name, loc, parent)
    walls = [K.box(name + "_b", (0, 0, -GH / 2), (GL, GW, 0.12), col, parent=g)]
    for sx, sy, w, d in ((-GL / 2, 0, 0.12, GW), (GL / 2, 0, 0.12, GW), (0, -GW / 2, GL, 0.12), (0, GW / 2, GL, 0.12)):
        walls.append(K.box(name + "_w%d" % len(walls), (sx, sy, 0), (w, d, GH), col, parent=g))
    K.join(walls, name + "_tub")
    K.box(name + "_water", (0, 0, -GH / 2 + 0.06 + GH * water / 2), (GL - 0.2, GW - 0.2, GH * water), "water",
          parent=g)
    return g


def narrowboat(name, loc=(0, 0, 0), s=1.0, parent=None, col="red"):
    root = K.empty(name, loc, parent, scale=s)
    K.box(name + "_hull", (0, 0, 0.3), (5.0, 1.3, 0.6), "navy", parent=root, bevel=0.15)
    K.box(name + "_cab", (-0.5, 0, 0.85), (3.4, 1.1, 0.6), col, parent=root, bevel=0.06)
    K.box(name + "_roof", (-0.5, 0, 1.2), (3.6, 1.2, 0.1), "yellow", parent=root)
    for k in range(4):
        K.box(name + "_win%d" % k, (-1.8 + 0.85 * k, -0.56, 0.9), (0.4, 0.03, 0.28), "glass", parent=root)
    return root


def wheel_scene(S, boat=True):
    """basin, upper aqueduct, the wheel with two gondolas (A starts at the bottom)."""
    K.box("ground", (0, 0, -0.5), (140, 80, 1.0), "grass")
    K.box("basin", (0, 0, 0.05), (40, 14, 0.2), "water")
    aq = [K.box("aq_b", (14.0, 0, HZ + RA - 1.0), (14.0, 3.4, 0.4), "concrete")]
    for sd in (-1, 1):
        aq.append(K.box("aq_w%d" % sd, (14.0, 1.6 * sd, HZ + RA - 0.4), (14.0, 0.25, 1.2), "concrete"))
    K.join(aq, "aqueduct")
    K.box("aq_water", (14.0, 0, HZ + RA - 0.5), (14.0, 3.0, 0.5), "water")
    for k in range(3):
        K.cyl("aq_leg%d" % k, (10.0 + 4.0 * k, 0, (HZ + RA - 1.2) / 2), 0.5, HZ + RA - 1.2, "concrete", verts=16)
    K.box("hubpost", (-5.2, 0, HZ / 2), (0.8, 2.4, HZ), "concrete")
    K.box("hubpost2", (5.2, 0, HZ / 2 - 0.5), (0.8, 2.4, HZ - 1), "concrete")
    S.wheel = K.empty("wheel", (0, 0, HZ))
    for sx in (-4.4, 4.4):
        arm = [K.sphere("armhub%d" % (sx > 0), (sx, 0, 0), 1.6, "white", parent=S.wheel, scale=(0.4, 1, 1), seg=20,
                        rings=12)]
        for sz in (-1, 1):
            arm.append(K.sphere("blade%d%d" % (sx > 0, sz), (sx, 1.5 * sz, sz * RA * 0.52), 1.0, "white",
                                parent=S.wheel, scale=(0.38, 1.5, RA * 0.56), rot=(-0.32 * sz, 0, 0), seg=24, rings=16))
            arm.append(K.box("tip%d%d" % (sx > 0, sz), (sx, 0, sz * (RA - 0.2)), (0.5, 1.2, 1.4), "white",
                             parent=S.wheel))
        K.join(arm, "arms%d" % (sx > 0))
    K.cyl("axle", (0, 0, 0), 0.7, 9.6, "grey", rot=(0, math.pi / 2, 0), parent=S.wheel, verts=24)
    S.gA = gondola("gA", S.wheel, (0, 0, -RA))
    S.gB = gondola("gB", S.wheel, (0, 0, RA))
    S.boat = narrowboat("boat", (0.0, 0, -GH / 2 + 0.25 + GH * 0.7 - 0.55), s=0.9, parent=S.gA) if boat else None
    S.anchors.update(wheel=(0, 0, HZ + RA + 2.0), gA=(0, 0, HZ - RA + 2.0), gB=(0, 0, HZ + RA + 2.0),
                     hub=(0, 0, HZ + 1.5))


def turn(S, ang):
    S.wheel.rotation_euler = (ang, 0, 0)
    S.gA.rotation_euler = (-ang, 0, 0)
    S.gB.rotation_euler = (-ang, 0, 0)


def gear(name, loc, r, teeth, m, parent=None):
    g = K.empty(name, loc, parent)
    parts = [K.cyl(name + "_d", (0, 0, 0), r, 0.35, m, rot=(0, math.pi / 2, 0), parent=g, verts=40)]
    for k in range(teeth):
        a = 2 * math.pi * k / teeth
        parts.append(K.box(name + "_t%d" % k, (0, r * math.cos(a), r * math.sin(a)), (0.35, 0.3, 0.3), m,
                           rot=(a, 0, 0), parent=g))
    K.join(parts, name + "_body")
    K.cyl(name + "_hub", (-0.25, 0, 0), 0.25 * r, 0.2, "dark", rot=(0, math.pi / 2, 0), parent=g, verts=16)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook + intro: the wheel lifts a floating boat ----------------
    def b0(S):
        wheel_scene(S)
        S.up = PR.arrow3d("up", (-9.0, -3.0, 1.0), (-9.0, -3.0, HZ + RA), "yellow", r=0.3, head=1.6)

    def a0(S, u, lt, t):
        ang = math.pi * K.ease(K.seg(t, 0.0, T.l1(2) + 0.5))
        turn(S, ang)
        K.hide(S.up, t < T.w(2, 3))
        K.cam_orbit((0, 0, HZ - 1.0), 46.0 - 6 * u, -34 + 10 * u, 8, 28)
    add(0.0, b0, a0, "lift", SKY)

    # ---------------- the two water tubs, a boat sails in ----------------
    def b1(S):
        wheel_scene(S)

    def a1(S, u, lt, t):
        turn(S, 0.0)
        f = K.ease(K.seg(t, T.l0(4), T.w(4, 4)))
        S.boat.location.x = -9.0 + 9.0 * f
        S.boat.location.z = -GH / 2 + 0.25 + GH * 0.7 - 0.55
        K.hide(S.boat, False)
        ang = math.pi * 0.15 * K.ease(K.seg(t, T.w(4, 4), T.l1(4) + 0.6))
        turn(S, ang)
        K.cam_orbit((0, 0, HZ - 2.0), 34.0, -28 + 8 * u, 10, 28)
    add(T.l0(3), b1, a1, "tubs", SKY)

    # ---------------- balance: the boat pushes out its own weight of water ----------------
    def b2(S):
        K.box("floor", (0, 0, -0.1), (60, 40, 0.2), "cream")
        K.cyl("fulcrum", (0, 0, 1.1), 1.3, 2.2, "red", r2=0.05, verts=4)
        S.beam = K.empty("beam", (0, 0, 2.3))
        K.box("beam_b", (0, 0, 0), (14.0, 1.4, 0.3), "wood", parent=S.beam)
        S.tA = gondola("tubA", S.beam, (-4.5, 0, 0.95), water=0.75, col="white")
        S.tB = gondola("tubB", S.beam, (4.5, 0, 0.95), water=0.75, col="white")
        S.boat = narrowboat("boat2", (-4.5, 0, 8.0), s=0.8)
        S.spill = [K.sphere("sp%d" % k, (0, 0, 0), 0.32, "water", seg=12, rings=8) for k in range(8)]
        S.anchors.update(tubA=(-4.5, 0, 5.0), tubB=(4.5, 0, 5.0), beam=(0, 0, 6.0))

    def a2(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(6), T.w(6, 2)))
        S.boat.location = (-4.5, 0, 3.25 + 5.0 * (1 - f))
        g = K.seg(t, T.w(6, 2), T.l1(6))
        for k, s in enumerate(S.spill):
            on = 0 < g < 1
            K.hide(s, not on)
            gk = K.clamp(g * 1.6 - 0.08 * k)
            s.location = (-4.5 - GL / 2 - 0.4 - 1.2 * gk, -0.6 + 0.17 * k, 2.3 + 1.7 - 3.6 * gk * gk)
        tilt = 0.05 * math.sin(4 * t) * (1 - K.seg(t, T.w(6, 2), T.l0(7)))
        S.beam.rotation_euler = (0, tilt, 0)
        K.cam_orbit((0.0, 0, 3.0), 24.0 - 2 * u, -12 + 6 * u, 20, 28)
    add(T.l0(6), b2, a2, "balance", SOFT)

    # ---------------- eight kettles ----------------
    def b3(S):
        K.box("counter", (0, 0, -0.3), (12, 8, 0.6), "wood")
        S.steam = []
        for k in range(8):
            x = -3.0 + 2.0 * (k % 4)
            yk = -1.3 + 2.6 * (k // 4)
            K.cyl("kt%d" % k, (x, yk, 0.6), 0.6, 1.2, ("red", "teal", "yellow", "blue")[k % 4], r2=0.45, verts=24)
            K.cyl("ks%d" % k, (x + 0.65, yk, 0.75), 0.1, 0.7, "dark", rot=(0, 0.9, 0), verts=10)
            K.box("kh%d" % k, (x - 0.65, yk, 0.9), (0.12, 0.18, 0.7), "dark")
            S.steam.append(PR.cloud_puff("st%d" % k, (x + 0.9, yk, 1.8), s=0.22))
        S.anchors.update(kettles=(0, 0, 2.5))

    def a3(S, u, lt, t):
        for k, s in enumerate(S.steam):
            f = K.seg(t, T.w(10, 5) + 0.12 * k, T.w(10, 5) + 0.12 * k + 1.0)
            K.hide(s, f <= 0)
            s.location.z = 1.8 + 1.2 * f
            s.scale = (0.12 + 0.2 * f,) * 3
        K.cam_orbit((0, 0, 1.0), 12.0, -14 + 8 * u, 30, 28)
    add(T.l0(10), b3, a3, "kettles", WARM)

    # ---------------- why it doesn't tip: gears at the hub ----------------
    def b4(S):
        wheel_scene(S)
        S.sun = gear("sun", (-5.7, 0, HZ), 2.2, 24, "orange")
        S.idl = [gear("idl%d" % k, (-5.7, 0, HZ), 1.0, 12, "yellow") for k in range(2)]

    def a4(S, u, lt, t):
        ang = 0.9 * math.sin(0.5 * (t - T.l0(11))) + 0.5
        turn(S, ang)
        for k, g in enumerate(S.idl):
            g.location = (-5.7, -3.25 * math.sin(ang + math.pi * k), HZ - 3.25 * math.cos(ang + math.pi * k))
            g.rotation_euler = (-2.2 / 1.0 * ang, 0, 0)
        if t < T.l0(12):
            K.cam_orbit((0, 0, HZ - 1.0), 36.0, -30 + 6 * u, 8, 28)
        else:
            f = K.ease(K.seg(t, T.l0(12), T.l0(12) + 1.0))
            K.cam_path(f, dict(target=(0, 0, HZ - 1.0), dist=36.0, yaw=-30, pitch=8, lens=28),
                       dict(target=(-3.0, 0, HZ), dist=19.0, yaw=-68, pitch=6, lens=28))
    add(T.l0(11), b4, a4, "gears", SKY)

    # ---------------- teaser: the sock drawer in the dark ----------------
    def bt(S):
        from ep_q025 import drawer
        drawer(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 0.6), 7.5, -10 + 8 * u, 32, 28)
    add(T.w(14, 4), bt, at, "teaser", {"bg": "grad:1a1630:3a2c60", "clouds": False, "vignette": 0.45})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="ترفع القارب وهو يطفو!", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="عجلة فولكرك", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="8 طوابق", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="حوضان مملوءان بالماء", anchor="gB", dy=-50, size=95, bg=B)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="أثقل؟", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="يزيح الماء", anchor="tubA", dy=-60, size=100, bg=B)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="يساوي وزن القارب", anchor="beam", dy=-70, size=105, bg=G_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="قاعدة أرخميدس", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="يتساوى الحوضان", anchor="beam", dy=-70, size=105, bg=G_)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="8 أباريق", anchor="kettles", dy=-80, size=115, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="لا ينسكب؟", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(13) + 0.1, text="التروس", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: الجوارب في الظلام", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("splash", 0.1, -8), ("rumble", T.w(0, 3), -12), ("pop", T.w(1, 2)), ("riser", T.w(2, 3), -10),
            ("pop", T.w(3, 2)), ("splash", T.w(4, 2), -8), ("pop", T.w(5, 3)), ("splash", T.w(6, 4), -6),
            ("ding", T.w(7, 3)), ("ding", T.w(8, 1)), ("ding", T.w(9, 2)), ("pop", T.w(10, 5)),
            ("groan", T.w(11, 3), -10), ("clang", T.w(12, 2), -8), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'No!', lift at Archimedes."""
    return [("cut", T.l0(6) - 0.5, T.l0(6)), ("lift", T.l0(8), T.l1(9))]
