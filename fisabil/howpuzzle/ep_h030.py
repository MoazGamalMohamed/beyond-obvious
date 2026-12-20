"""FS-H030 «كيف تقف قبة آيا صوفيا» — a round dome on a square hall: pendentives.

Hagia Sophia (Istanbul, finished 537, more than 14 centuries ago): main dome about 31-33 m across. Four great
piers carry four arches; between the arches four curved stone triangles (pendentives, «المثلثات الكروية») fill
the corners. They are the pieces of one sphere (radius = half the square's diagonal) left inside the square and
under the arch crowns; their top edge is a full circle on which the dome sits, and the dome's weight is led down
through them to the four piers. A ring of 40 windows at the base of the dome lets in light that hides the
supports, so the dome seems to float.

Model: square half-side A = 3, arches spring at z = H0, crowns at H0 + A; pendentive sphere centre (0, 0, H0),
radius A·√2.
"""
import math

try:
    import bpy
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    bpy = K = PR = None

HIGHLIGHT = ["تطفو", "صوفيا", "قرنا", "ثلاثين", "دائره", "مربع", "أقواس", "المنحنيه", "الكرويه", "حلقة",
             "تجلس", "وزنها", "النوافذ", "طائره", "الرمليتين"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
SOFT = {"bg": "grad:c8f0ff:ffe6c0", "clouds": False, "vignette": 0.25}
GOLD = {"bg": "grad:ffcf7a:6a3a1a", "clouds": False, "vignette": 0.35}

A = 3.0
H0 = 4.0
RP = A * math.sqrt(2)


def pendentives(name, m="pink"):
    """the 4 spherical triangles: sphere (0,0,H0) radius RP, inside |x|,|y| <= A, below z = H0 + A."""
    nu, nv = 120, 40
    verts, faces, idx = [], [], {}
    for i in range(nu + 1):
        th = 2 * math.pi * i / nu
        for j in range(nv + 1):
            ph = math.asin(1 / math.sqrt(2)) * j / nv            # elevation 0 .. 45 deg (z from H0 to H0 + A)
            x, y = RP * math.cos(ph) * math.cos(th), RP * math.cos(ph) * math.sin(th)
            z = H0 + RP * math.sin(ph)
            x = max(-A, min(A, x))
            y = max(-A, min(A, y))
            idx[(i, j)] = len(verts)
            verts.append((x, y, z))
    for i in range(nu):
        for j in range(nv):
            q = [verts[idx[(i, j)]], verts[idx[(i + 1, j)]], verts[idx[(i + 1, j + 1)]], verts[idx[(i, j + 1)]]]
            inside = all(abs(abs(p[0]) - A) > 1e-6 and abs(abs(p[1]) - A) > 1e-6 for p in q)
            if inside:
                faces.append((idx[(i, j)], idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    return K._obj(name, me, m, (0, 0, 0), (0, 0, 0), None, smooth=True)


def hall(S):
    """piers, arches, pendentives, ring, window drum and dome (each a separate object so stages can show)."""
    S.piers = [K.box("pier%d" % k, (sx * (A + 0.35), sy * (A + 0.35), H0 / 2), (0.9, 0.9, H0), "limestone")
               for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))]
    S.arches = []
    for k in range(4):
        a = k * math.pi / 2
        S.arches.append(K.shell("arch%d" % k, A + 0.45, A + 0.45, 0.7, 0.45, "stone_d",
                                loc=(A * math.sin(a), -A * math.cos(a), H0), rot=(math.pi / 2, 0, a), a0=0.0,
                                a1=math.pi, seg=36))
    S.pend = pendentives("pend")
    S.ring = K.torus("ring", (0, 0, H0 + A), A, 0.16, "gold", seg=48, rseg=8)
    S.wins = []
    for k in range(40):
        a = 2 * math.pi * k / 40
        S.wins.append(K.box("wp%d" % k, (A * math.cos(a), A * math.sin(a), H0 + A + 0.4), (0.22, 0.3, 0.8),
                            "stone", rot=(0, 0, a)))
    K.join(S.wins, "winpiers")
    S.wins = bpy.data.objects["winpiers"]
    S.glow = K.shell("glow", A - 0.05, A - 0.05, 0.75, 0.04, "yellow", loc=(0, 0, H0 + A + 0.02), seg=48)
    S.dome = K.sphere("dome", (0, 0, H0 + A + 0.8), A + 0.12, "n2", scale=(1, 1, 0.62), seg=48, rings=24)
    S.floor = K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "stone")
    S.anchors.update(dome=(0, 0, H0 + A + 2.8), ring=(A, 0, H0 + A + 0.3), pend=(A - 0.9, -A + 0.9, H0 + 1.4),
                     arch=(0, -A, H0 + A + 0.6), wins=(-A, 0, H0 + A + 0.9))


def stage(S, arches, pend, ring, wins, dome):
    for o in S.arches:
        K.hide(o, not arches)
    K.hide(S.pend, not pend)
    K.hide(S.ring, not ring)
    K.hide(S.wins, not wins)
    K.hide(S.glow, not wins)
    K.hide(S.dome, not dome)


def exterior(S):
    """Hagia Sophia from outside: big block, half domes, main dome, four minarets."""
    K.box("ground", (0, 0, -0.1), (120, 120, 0.2), "grass")
    K.box("body", (0, 0, 3.0), (16, 14, 6.0), "pink")
    K.box("body2", (0, 0, 7.0), (10, 10, 2.0), "pink")
    for sd in (-1, 1):
        K.sphere("half%d" % sd, (0, 5.0 * sd, 8.0), 3.6, "n2", scale=(1, 0.8, 0.55), seg=32, rings=16)
    K.cyl("drum", (0, 0, 8.6), 4.4, 1.2, "pink", verts=40)
    S.xdome = K.sphere("xdome", (0, 0, 9.2), 4.6, "n2", scale=(1, 1, 0.6), seg=48, rings=24)
    K.cyl("finial", (0, 0, 12.2), 0.12, 1.0, "gold")
    for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        K.cyl("min%d" % k, (11.0 * sx, 10.0 * sy, 7.5), 0.55, 15.0, "cream", verts=16)
        K.cyl("minc%d" % k, (11.0 * sx, 10.0 * sy, 16.0), 0.6, 2.4, "n2", r2=0.02, verts=16)
        K.cyl("minb%d" % k, (11.0 * sx, 10.0 * sy, 11.5), 0.85, 0.25, "cream", verts=16)
    S.anchors.update(xdome=(0, 0, 13.0), across=(0, 0, 12.0))


def hourglass(name, loc, minutes, col):
    """teaser of FS-Q030: an hourglass (two glass cones, sand, wooden caps) with its minutes on top."""
    g = K.empty(name, loc)
    K.cyl(name + "_top", (0, 0, 2.3), 0.9, 0.18, "wood_d", parent=g, verts=24)
    K.cyl(name + "_bot", (0, 0, -0.1), 0.9, 0.18, "wood_d", parent=g, verts=24)
    K.cyl(name + "_g1", (0, 0, 1.65), 0.7, 1.1, "glassb", parent=g, r2=0.1, verts=24, rot=(math.pi, 0, 0))
    K.cyl(name + "_g2", (0, 0, 0.55), 0.7, 1.1, "glassb", parent=g, r2=0.1, verts=24)
    sand = K.cyl(name + "_s", (0, 0, 0.3), 0.55, 0.5, col, parent=g, r2=0.2, verts=24)
    for k in range(3):
        a = 2 * math.pi * k / 3
        K.cyl(name + "_rod%d" % k, (0.8 * math.cos(a), 0.8 * math.sin(a), 1.1), 0.05, 2.3, "wood_d", parent=g)
    return g, sand


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: inside, looking up at the floating dome ----------------
    def b0(S):
        hall(S)

    def a0(S, u, lt, t):
        stage(S, True, True, True, True, True)
        S.pend.data.materials[0] = K.mat("limestone")
        K.cam_look((1.2 - 0.6 * u, -2.7, 0.9), (0, 0.8, H0 + A - 0.2), lens=14)
    add(0.0, b0, a0, "inside", GOLD)

    # ---------------- outside: Hagia Sophia, Istanbul ----------------
    def b1(S):
        exterior(S)

    def a1(S, u, lt, t):
        K.cam_orbit((0, 0, 6.5), 44.0 - 4 * u, -30 + 12 * u, 10, 28)
    add(T.l0(1), b1, a1, "outside", SKY)

    # ---------------- the problem, then the solution step by step ----------------
    def b2(S):
        hall(S)

    def a2(S, u, lt, t):
        t6, t7, t9, t10 = T.l0(6), T.l0(7), T.l0(9), T.l0(10)
        arches = t >= t6
        pend = t >= t7
        ring = t >= t9
        wins = t >= T.l0(12)
        S.pend.data.materials[0] = K.mat("pink" if t < T.l0(11) else "limestone")
        stage(S, arches, pend, ring, wins, True)
        # the dome hovers above the square until it sits on the ring
        hov = 1.0 - K.ease(K.seg(t, t10, T.l1(10)))
        S.dome.location.z = H0 + A + 0.8 + 3.5 * hov
        S.dome.scale = (1, 1, 0.62)
        if t < t6:
            K.cam_orbit((0, 0, H0 + 2.6), 26.0, -30 + 10 * u, 22, 28)
        elif t < T.l0(12):
            K.cam_orbit((0, 0, H0 + 2.4), 24.0, -36 + 16 * K.seg(t, t6, T.l0(12)), 16, 28)
        else:
            f = K.ease(K.seg(t, T.l0(12), T.l0(12) + 1.4))
            K.cam_path(f, dict(target=(0, 0, H0 + 2.4), dist=24.0, yaw=-20, pitch=16, lens=28),
                       dict(target=(0, 0, H0 + A + 0.6), dist=9.0, yaw=-20, pitch=6, lens=28))
    add(T.l0(4), b2, a2, "build", SOFT)

    # ---------------- the weight goes down to the four piers ----------------
    def b3(S):
        hall(S)
        S.arr = []
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            p0 = (sx * (A - 0.6), sy * (A - 0.6), H0 + A + 1.4)
            p1 = (sx * (A + 0.35), sy * (A + 0.35), H0 - 0.8)
            S.arr.append(PR.arrow3d("wa%d" % k, p0, p1, "red", r=0.12, head=0.5))

    def a3(S, u, lt, t):
        stage(S, True, True, True, False, True)
        for k, a in enumerate(S.arr):
            K.hide(a, lt < 0.3 + 0.2 * k)
        K.cam_orbit((0, 0, H0 + 0.8), 22.0, -24 + 8 * u, 18, 28)
    add(T.l0(11), b3, a3, "weight", SOFT)

    # ---------------- the window ring: light hides the supports ----------------
    def b4(S):
        hall(S)

    def a4(S, u, lt, t):
        stage(S, True, True, True, True, True)
        S.pend.data.materials[0] = K.mat("limestone")
        K.cam_look((-1.0 + 0.6 * u, -2.7, 0.9), (0, 0.8, H0 + A - 0.2), lens=14)
    add(T.l0(13), b4, a4, "light", GOLD)

    # ---------------- teaser: two hourglasses, 7 and 4 minutes ----------------
    def bt(S):
        S.hg7, _ = hourglass("hg7", (-1.3, 0, 0), 7, "sand")
        S.hg4, _ = hourglass("hg4", (1.3, 0, 0), 4, "orange")
        K.box("table", (0, 0, -0.3), (8, 4, 0.2), "wood")
        S.anchors.update(hg7=(-1.3, 0, 2.9), hg4=(1.3, 0, 2.9))

    def at(S, u, lt, t):
        S.hg4.rotation_euler = (0, math.pi * K.ease(K.seg(lt, 0.6, 1.2)), 0)
        if S.hg4.rotation_euler.y > 0.01:
            S.hg4.location.z = 2.2 * math.sin(S.hg4.rotation_euler.y / 2) ** 2 + 0.0
        K.cam_orbit((0, 0, 1.0), 8.5, -12 + 8 * u, 8, 28)
    add(T.w(14, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="تطفو في الهواء", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="آيا صوفيا", x=0.5, y=0.13, size=125, bg=W_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="إسطنبول", x=0.5, y=0.24, size=100, bg=Y_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="أكثر من 14 قرنا", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="أكثر من 30 مترا", anchor="xdome", dy=-60, size=100,
        bg=W_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="دائرة", anchor="dome", dy=-50, size=115, bg=B)
    add(type="card", t0=T.w(4, 4), t1=T.l1(5) + 0.1, text="مربع", x=0.5, y=0.24, size=115, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="أربعة أقواس", anchor="arch", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(8) + 0.1, text="المثلثات الكروية", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="حلقة الدائرة", anchor="ring", dy=-50, size=95, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="تجلس القبة", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="الأعمدة الأربعة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="صف النوافذ", anchor="wins", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.w(13, 6), t1=T.l1(13) + 0.1, text="طائرة", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="الساعتين الرمليتين", x=0.5, y=0.14, size=95,
        bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("pop", T.w(1, 1)), ("pop", T.w(2, 1)), ("pop", T.w(3, 2)), ("pop", T.w(4, 2)),
            ("pop", T.w(4, 4)), ("tick", T.l0(5)), ("clang", T.w(6, 3), -8), ("pop", T.w(7, 2)), ("ding", T.w(9, 4)),
            ("rumble", T.w(10, 2), -10), ("ding", T.l1(10) - 0.2), ("whoosh", T.w(11, 1), -8),
            ("pop", T.w(12, 3)), ("ding", T.w(13, 6)), ("ding", T.l0(14)), ("tick", T.w(14, 4) + 0.6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the answer (the arches); lift when the dome sits on the ring."""
    return [("cut", T.l1(5), T.l0(6)), ("lift", T.l0(10), T.l1(10))]
