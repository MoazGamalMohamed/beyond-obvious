"""FS-H067 «سقوف دار الأوبرا من سطح الكرة» — Sydney Opera House, the spherical solution (Apr 30, last of April).

Fact check (Dec 21 2026): Jørn Utzon won the 1957 design competition with free-form roof "sails" that had no
geometry anyone could build. Ove Arup & Partners spent years (1957-61) trying parabolas and ellipsoids. In 1961-62
Utzon's "spherical solution" fixed it: every shell surface is a triangle cut from the surface of ONE sphere of the
same radius (about 75 m), so the curvature is the same everywhere and the precast rib segments could be cast in a
small set of repeated moulds, then lifted into place. The shells are covered by 1,056,006 tiles. Opened 1973,
UNESCO World Heritage 2007 (sydneyoperahouse.com "The spherical solution"; Arup "Designing the Sydney Opera
House"; ICE "Sydney Opera House"; structurae.net).
The common claim that "all 14 shells put together make a perfect sphere" is not made here.

Scale: 1 unit = 10 m. Sphere radius RS = 7.5 (75 m). The harbour side is -x.
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["الكرة", "الأوبرا", "سيدني", "كأشرعة", "عجزوا", "المختلف", "قوالب", "عدد", "الفكرة", "نفسها",
             "انحناء", "فانحناء", "مكان", "واحدة", "القطع", "مليون", "أشهر", "التعليقات", "نشرحه"]

HARBOUR = {"bg": "sky", "clouds": True, "sun": (-0.4, -0.6, 0.7)}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
STUDIO = {"bg": "grad:1e3a5a:8cc0e8", "clouds": False, "vignette": 0.3}
WORK = {"bg": "grad:ffb36a:fff0d0", "clouds": False, "vignette": 0.25}
SUNSET = {"bg": "grad:ff7a4a:ffd9a0", "clouds": False, "vignette": 0.3}

RS = 7.5
# (x, y, yaw, w deg, h deg): two rows of shells (the two halls) and a small pair (the restaurant)
SHELLS = [(-3.0, -2.4, 0.0, 26, 56), (0.4, -2.4, 0.0, 21, 46), (3.2, -2.4, 0.0, 17, 37), (5.4, -2.4, math.pi, 13, 28),
          (-2.4, 2.6, 0.0, 23, 50), (0.8, 2.6, 0.0, 18, 41), (3.4, 2.6, 0.0, 15, 33), (5.4, 2.6, math.pi, 12, 26),
          (-7.2, 0.4, 0.0, 14, 30), (-5.8, 0.4, math.pi, 11, 24)]


def sph(lat, lon, R):
    return (R * math.cos(lat) * math.cos(lon), R * math.cos(lat) * math.sin(lon), R * math.sin(lat))


def patch(name, R, w, h, m, n=12, m2=None, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """spherical triangle on a sphere of radius R centred at the object origin: corners at (lat 0, lon -w),
    (lat 0, lon +w) and the apex (lat h, lon 0). With m2 the faces alternate two colours (tiles)."""
    import bpy
    w, h = math.radians(w), math.radians(h)
    A, B, C = sph(0, -w, 1), sph(0, w, 1), sph(h, 0, 1)
    idx, verts = {}, []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            k = n - i - j
            p = [(i * A[c] + j * B[c] + k * C[c]) / n for c in range(3)]
            s = math.sqrt(sum(q * q for q in p))
            idx[i, j] = len(verts)
            verts.append(tuple(R * q / s for q in p))
    faces, cols = [], []
    for i in range(n):
        for j in range(n - i):
            faces.append((idx[i, j], idx[i + 1, j], idx[i, j + 1]))
            cols.append((i + j) % 2)
            if i + j < n - 1:
                faces.append((idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]))
                cols.append((i + j + 1) % 2)
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    o = K._obj(name, me, m, loc, rot, parent, smooth=True)
    if m2:
        me.materials.append(K.mat(m2))
        for p, c in zip(me.polygons, cols):
            p.material_index = c
    return o


def shell_pose(x, y, yaw, w):
    """object location/rotation that puts a patch's base chord centre at (x, y, PZ) facing yaw."""
    d = RS * math.cos(math.radians(w))
    return (x - d * math.cos(yaw), y - d * math.sin(yaw), PZ), (0, 0, yaw)


PZ = 1.0     # podium top


def water(S):
    K.box("sea", (0, 0, -0.3), (400, 400, 0.6), "n2")


def podium(S):
    K.box("podium", (-0.5, 0.2, 0.5), (18.0, 11.0, 1.0), "stone", bevel=0.05)
    K.box("steps", (8.6, 0.2, 0.5), (1.4, 8.0, 1.0), "stone_d")
    for k in range(5):
        K.box("st%d" % k, (8.0 + 0.3 * k, 0.2, 0.2 * (5 - k)), (0.3, 8.0, 0.04), "stone")


def bridge(S):
    """the arch bridge in the background, half under the water."""
    K.torus("arch", (-6.0, 42.0, -3.0), 16.0, 0.5, "dark", rot=(math.pi / 2, 0, 0), seg=64, rseg=8)
    K.box("deck", (-6.0, 42.0, 5.5), (40.0, 2.0, 0.4), "dark")
    for sx in (-1, 1):
        K.box("pylon%d" % (sx > 0), (-6.0 + 17.5 * sx, 42.0, 3.0), (1.6, 2.4, 6.0), "stone")


def opera(S, col="cream", tiles=False, only=None):
    S.shells = []
    for k, (x, y, yaw, w, h) in enumerate(SHELLS):
        if only is not None and k not in only:
            continue
        loc, rot = shell_pose(x, y, yaw, w)
        S.shells.append(patch("sh%d" % k, RS, w, h, col, n=14, m2="white" if tiles else None, loc=loc, rot=rot))
        # glass wall filling the open end, under the shell
        g = K.empty("gw%d" % k, (x, y, PZ), rot=(0, 0, yaw))
        hw = RS * math.sin(math.radians(w)) * 0.9
        K.poly_prism("gwall%d" % k, [(-hw, 0), (hw, 0), (0, 0.55 * RS * math.sin(math.radians(h)))], 0.05,
                     "glass", loc=(-0.6, 0, 0), rot=(0, 0, math.pi / 2), parent=g)


def scene_full(S, tiles=False):
    water(S)
    podium(S)
    opera(S, tiles=tiles)
    bridge(S)
    S.anchors.update(top=(-3.0, -2.4, 7.5), opera=(0, 0, 9.0))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: triangles peel off one sphere and become the roofs ----------------
    SC = (6.0, 16.0, 9.0)

    def b0(S):
        water(S)
        podium(S)
        bridge(S)
        K.sphere("ball", SC, RS - 0.05, "blue", seg=48, rings=24)
        S.fly = []
        for k, (x, y, yaw, w, h) in enumerate(SHELLS):
            lon = -2.2 + 0.5 * k
            o = patch("sh%d" % k, RS, w, h, "orange", n=12)
            end_loc, end_rot = shell_pose(x, y, yaw, w)
            S.fly.append((o, lon, end_loc, end_rot))

    def a0(S, u, lt, t):
        for k, (o, lon, eloc, erot) in enumerate(S.fly):
            f = K.ease(K.seg(t, T.w(0, 3) + 0.12 * k, T.w(0, 3) + 0.12 * k + 1.3))
            o.location = K.mix(SC, eloc, f)
            o.rotation_euler = (0, 0, lon + (erot[2] - lon) * f)
            o.active_material = K.mat("orange" if f < 0.98 else "cream")
        K.cam_look((-24.0 + 4 * u, -24.0, 13.0), (1.0, 4.0, 5.0), 26)
    add(0.0, b0, a0, "hook", HARBOUR)

    # ---------------- the Sydney Opera House ----------------
    def b1(S):
        scene_full(S)

    def a1(S, u, lt, t):
        K.cam_orbit((0.0, 0.0, 3.5), 30.0, -60 + 30 * u, 14, 26)
    add(T.l0(1), b1, a1, "opera", HARBOUR)

    # ---------------- like the sails of ships ----------------
    def b2(S):
        scene_full(S)
        S.boats = []
        for k, (x, y) in enumerate([(-15.0, -6.0), (-19.0, 2.0), (-13.0, 8.0)]):
            g = K.empty("boat%d" % k, (x, y, 0.0))
            K.box("hull%d" % k, (0, 0, 0.2), (2.6, 0.8, 0.5), "white", parent=g, bevel=0.15)
            K.cyl("mast%d" % k, (0, 0, 2.2), 0.05, 4.0, "wood", parent=g, verts=6)
            K.poly_prism("sail%d" % k, [(0.1, 0.6), (1.3, 0.6), (0.1, 4.0)], 0.04, "white", parent=g)
            S.boats.append(g)
        S.anchors.update(sail=(-15.0, -6.0, 4.6))

    def a2(S, u, lt, t):
        for k, g in enumerate(S.boats):
            g.location.x += 0.0
            g.rotation_euler = (0.05 * math.sin(t * 2 + k), 0, 0)
        K.cam_look((-30.0 + 4 * u, -14.0, 3.0), (-6.0, 1.0, 3.5), 26)
    add(T.l0(2), b2, a2, "sails", HARBOUR)

    # ---------------- the engineers could not build it ----------------
    def b3(S):
        K.box("table", (0, 0, 0.5), (6.0, 3.0, 1.0), "wood")
        S.model = [patch("fm%d" % k, r, w, h, "cream", n=10, loc=(-1.6 + 1.6 * k - r * math.cos(math.radians(w)), 0, 1.0))
                   for k, (r, w, h) in enumerate([(0.9, 40, 60), (1.6, 22, 40), (1.2, 30, 70)])]
        S.eng = [K.Bean("eng%d" % k, (-2.4 + 2.4 * k, -3.0, 0.0), body=c, h=1.0, hat="helmet")
                 for k, c in enumerate(("blue", "green", "orange"))]
        S.anchors.update(eng=(0, -3.0, 3.0))

    def a3(S, u, lt, t):
        for k, m in enumerate(S.model):
            f = K.ease(K.seg(t, T.w(3, 2) + 0.2 * k, T.w(3, 2) + 0.2 * k + 0.6))
            m.rotation_euler = (0, 1.4 * f * (1 if k % 2 else -1), 0.3 * math.sin(t * 5 + k) * (1 - f))
        for k, b in enumerate(S.eng):
            b.pose(t + k, brow=-0.8, mouth=0.3, arms=(1.2, 1.2) if t > T.w(3, 2) else (0.3, 0.3), look=(0, 0.5))
        K.cam_look((0.0, -15.0, 5.0), (0.0, -1.0, 1.8), 26)
    add(T.l0(3), b3, a3, "engineers", WORK)

    # ---------------- every sail has its own shape, and needs its own moulds ----------------
    FREE = [(3.0, 38, 70, "orange"), (5.5, 26, 52, "teal"), (9.0, 16, 44, "pink"), (14.0, 11, 30, "lime")]

    def b4(S):
        K.box("floor", (0, 0, -0.1), (40, 30, 0.2), "concrete")
        S.free = []
        for k, (r, w, h, c) in enumerate(FREE):
            x = -4.5 + 3.0 * k
            S.free.append(patch("fr%d" % k, r, w, h, c, n=12, loc=(x, r * math.cos(math.radians(w)), 0),
                                 rot=(0, 0, -math.pi / 2)))
        S.molds = []
        for k in range(36):
            sx, sy, sz = 0.5 + 0.35 * ((k * 7) % 5), 0.5 + 0.3 * ((k * 3) % 4), 0.3 + 0.2 * ((k * 5) % 3)
            S.molds.append(K.box("mo%d" % k, (-6.0 + 0.42 * (k % 29), -3.5 - 0.9 * (k // 29) - 0.3 * (k % 3),
                                              0.2 + 0.6 * ((k * 11) % 4)), (sx, sy, sz),
                                 ("wood", "wood_d")[k % 2], bevel=0.03))

    def a4(S, u, lt, t):
        for k, o in enumerate(S.free):
            s = K.back_out(K.seg(t, T.w(4, 1) + 0.15 * k, T.w(4, 1) + 0.15 * k + 0.5))
            o.scale = (s, s, s)
        for k, b in enumerate(S.molds):
            K.hide(b, t < T.w(5, 2) + 0.05 * k)
        K.cam_look((0.0, -22.0, 6.0), (0.0, 0.0, 2.6), 26)
    add(T.l0(4), b4, a4, "different", STUDIO)

    # ---------------- how did they solve it? ----------------
    def a6(S, u, lt, t):
        K.cam_orbit((0.0, 0.0, 4.0), 28.0, 120 + 15 * u, 10, 26)
    add(T.l0(6), b1, a6, "ask", DARK)

    # ---------------- years of trying, then the idea ----------------
    def b7(S):
        K.box("floor", (0, 0, -0.1), (30, 20, 0.2), "wood_d")
        K.box("desk", (0, 0.6, 0.8), (3.2, 1.6, 0.1), "wood")
        for k in range(18):
            K.box("pap%d" % k, (-1.0 + 0.11 * (k % 9), 0.4 + 0.05 * k, 0.86 + 0.012 * k), (0.9, 0.6, 0.01), "white",
                  rot=(0, 0, 0.3 * math.sin(k)))
        S.arch = K.Bean("utzon", (0.0, -0.8, 0.0), body="navy", h=1.1, hair="white")
        S.bulb = K.sphere("bulb", (0.0, -0.8, 3.4), 0.32, "grey", seg=16, rings=10)
        K.cyl("bulbb", (0.0, -0.8, 3.0), 0.13, 0.22, "dark", verts=10)
        S.anchors.update(bulb=(0.0, -0.8, 3.9))

    def a7(S, u, lt, t):
        on = t >= T.w(7, 3)
        S.bulb.active_material = K.mat("yellow" if on else "grey")
        S.arch.pose(t, brow=0.8 if on else -0.5, mouth=0.6 if on else 0.0, arms=(2.4, 2.4) if on else (0.3, 0.3),
                    hop=0.15 if on else 0.0)
        K.cam_look((0.0, -7.5, 2.6), (0.0, 0.0, 2.0), 30)
    add(T.l0(7), b7, a7, "idea", WORK)

    # ---------------- cut every sail from the surface of the same sphere ----------------
    def b8(S):
        K.sphere("ball", (0, 0, 0), RS - 0.04, "blue", seg=48, rings=24)
        S.cut = []
        for k, (x, y, yaw, w, h) in enumerate(SHELLS[:6]):
            g = K.empty("cg%d" % k, (0, 0, 0), rot=(math.radians(-25 + 9 * k), 0, math.radians(-150 + 52 * k)))
            S.cut.append((g, patch("cp%d" % k, RS + 0.03, w * 0.8, h * 0.7, "orange", n=10, parent=g)))
        S.anchors.update(ball=(0, 0, RS + 1.0))

    def a8(S, u, lt, t):
        for k, (g, o) in enumerate(S.cut):
            f = K.ease(K.seg(t, T.w(8, 1) + 0.2 * k, T.w(8, 1) + 0.2 * k + 0.8))
            s = 1.0 + 0.35 * f
            o.scale = (s, s, s)
        K.cam_orbit((0, 0, 0), 44.0, 20 * u - 10, 18, 26)
    add(T.l0(8), b8, a8, "cut", STUDIO)

    # ---------------- one curvature everywhere: the same template fits at every spot ----------------
    def b9(S):
        K.sphere("ball", (0, 0, 0), RS - 0.04, "blue", seg=48, rings=24)
        S.tpl = K.empty("tpl", (0, 0, 0))
        pts = [sph(0, math.radians(-21 + 3 * i), RS + 0.25) for i in range(15)]
        K.join([K.cyl_between("tp%d" % i, pts[i], pts[i + 1], 0.3, "yellow", parent=None, verts=8)
                for i in range(14)], "template").parent = S.tpl
        S.anchors.update(ball=(0, 0, RS + 1.0))

    def a9(S, u, lt, t):
        S.tpl.rotation_euler = (0.6 * math.sin(lt * 1.3), 0.6 * math.sin(lt * 0.9 + 1), -math.pi / 2 + 0.7 * math.sin(lt * 0.7))
        K.cam_orbit((0, 0, 0), 44.0, 30 - 15 * u, 12, 26)
    add(T.l0(9), b9, a9, "curve", STUDIO)

    # ---------------- the same moulds make the rib pieces ----------------
    NR = 12

    def b10(S):
        K.box("floor", (0, 0, -0.1), (40, 30, 0.2), "concrete")
        K.box("mould", (5.0, -2.0, 0.4), (1.8, 1.2, 0.8), "wood", bevel=0.05)
        S.rib = []
        S.slots = []
        for i in range(NR):
            a0_ = math.radians(4 + 6.5 * i)
            p = (-RS * math.cos(a0_) + 3.0, 0.0, RS * math.sin(a0_) - 0.6)
            S.slots.append((p, a0_))
            S.rib.append(K.box("rs%d" % i, (5.0, -2.0, 0.8), (0.5, 0.7, 0.85), "cream", bevel=0.04))
        S.anchors.update(mould=(5.0, -2.0, 1.6))

    def a10(S, u, lt, t):
        for i, (o, (p, a)) in enumerate(zip(S.rib, S.slots)):
            f = K.ease(K.seg(t, T.w(10, 0) + 0.16 * i, T.w(10, 0) + 0.16 * i + 0.7))
            o.location = K.mix((5.0, -2.0, 0.9), p, f)
            o.rotation_euler = (0, (math.pi / 2 - a) * f, 0)
            K.hide(o, f <= 0.0)
        K.cam_look((0.5, -25.0, 4.0), (0.5, 0.0, 3.0), 26)
    add(T.l0(10), b10, a10, "moulds", WORK)

    # ---------------- lifted onto the building ----------------
    def b11(S):
        water(S)
        podium(S)
        opera(S)
        K.box("crane_t", (2.0, -7.5, 6.0), (0.5, 0.5, 12.0), "yellow")
        K.box("crane_j", (0.0, -7.5, 12.2), (10.0, 0.4, 0.4), "yellow")
        S.hook = K.box("load", (-2.0, -7.5, 6.0), (0.6, 0.6, 0.6), "cream", bevel=0.04)
        S.cable = None

    def a11(S, u, lt, t):
        for k, o in enumerate(S.shells):
            s = K.ease(K.seg(t, T.l0(11) + 0.2 * k, T.l0(11) + 0.2 * k + 0.6))
            o.scale = (1.0, 1.0, max(0.001, s))
        S.hook.location = (-2.0, -7.5 + 3.0 * u, 11.0 - 4.0 * u)
        K.cam_orbit((0.0, 0.0, 3.5), 32.0, -30 + 10 * u, 12, 26)
    add(T.l0(11), b11, a11, "build", HARBOUR)

    # ---------------- more than a million tiles ----------------
    def b12(S):
        water(S)
        podium(S)
        opera(S, tiles=True)

    def a12(S, u, lt, t):
        K.cam_look((-15.0 + 2 * u, -13.0, 6.0 + u), (-3.0, -2.4, 3.6), 28)
    add(T.l0(12), b12, a12, "tiles", HARBOUR)

    # ---------------- one of the most famous buildings in the world ----------------
    def a13(S, u, lt, t):
        K.cam_orbit((0.0, 4.0, 3.5), 36.0, 200 + 40 * u, 10, 24)
    add(T.l0(13), b1, a13, "famous", SUNSET)

    # ---------------- outro: what should we explain next? ----------------
    def b14(S):
        scene_full(S)
        S.b = K.Bean("host", (-10.0, -9.0, 0.0), body="blue", h=1.5, rot=math.radians(20))
        K.box("dock", (-10.0, -9.0, -0.05), (4.0, 3.0, 0.3), "wood")
        S.anchors.update(host=(-10.0, -9.0, 4.0))

    def a14(S, u, lt, t):
        S.b.pose(t, talk=0.5, arms=(1.0, 0.3), brow=0.5)
        K.cam_look((-17.0, -24.0, 5.0), (-4.0, 0.0, 4.0), 28)
    add(T.l0(14), b14, a14, "outro", HARBOUR)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="من سطح الكرة!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="دار الأوبرا في سيدني", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="كأشرعة السفن", anchor="sail", dy=-50, size=100, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="عجزوا", x=0.5, y=0.13, size=130, bg=R)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="شكله المختلف", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="قوالب بلا عدد", x=0.5, y=0.13, size=110, bg=R)
    add(type="text", t0=T.l0(6), t1=T.l1(6) + 0.1, text="فكيف حلوا المشكلة؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="emoji", t0=T.w(6, 1), t1=T.l1(6) + 0.1, code="2753", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="جاءت الفكرة", anchor="bulb", dy=-40, size=110, bg=Y_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="سطح الكرة الواحدة", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.l0(9), t1=T.l1(9) + 0.1, text="انحناء الكرة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="في كل مكان", x=0.5, y=0.22, size=110, bg=G_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="بالقوالب نفسها", anchor="mould", dy=-40, size=105,
        bg=G_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="فوق المبنى", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="أكثر من مليون بلاطة", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="من أشهر مباني العالم", x=0.5, y=0.13, size=98, bg=W_)
    add(type="card", t0=T.w(14, 1), t1=T.l1(14) + 0.8, text="اكتب في التعليقات", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.8, text="ما الذي تريد أن نشرحه؟", x=0.5, y=0.23, size=95,
        bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("whoosh", T.w(0, 3), -6), ("pop", T.w(0, 6)), ("ding", T.w(1, 1)),
            ("air", T.l0(2), -10), ("groan", T.w(3, 2), -8), ("clang", T.w(3, 3), -10), ("pop", T.w(4, 2)),
            ("thud", T.w(5, 2), -8), ("sting", T.l0(6)), ("ding", T.w(7, 3)), ("whoosh", T.w(8, 1), -6),
            ("pop", T.w(8, 5)), ("tick", T.l0(9)), ("stamp", T.w(10, 0), -6), ("pop", T.w(10, 2)),
            ("clang", T.w(11, 1), -12), ("coins", T.w(12, 4), -10), ("riser", T.l0(13), -10),
            ("ding", T.w(14, 1)), ("pop", T.w(14, 4))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled at the question; dead stop before the idea; lift on «the most famous buildings»."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l0(7) - 0.4, T.l0(7)), ("lift", T.l0(13), T.l1(13))]
