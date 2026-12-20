"""FS-H026 «كيف فتحوا مرآة التلسكوب في الفضاء» — the James Webb Space Telescope (launched 25 Dec 2021).

The 6.5 m primary mirror is wider than the Ariane 5 fairing (about 5.4 m outside, ~4.6 m usable), so it is made of
18 hexagonal gold-coated beryllium segments; the two side wings of three segments each folded back for launch and
were opened in space. Webb sees infrared (heat) light, so its own warmth would swamp faint sources: a five-layer
sunshield about the size of a tennis court (21 m x 14 m), each layer thinner than a human hair, keeps the
sun-facing side near +85 C while the mirror side sits below -230 C. Cold, it can see the oldest galaxies.

Units: metres. Mirror faces -y; sun on -x.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["المرايا", "جيمس", "الزرافه", "أضيق", "سداسية", "عشره", "جناحيها", "الشمس", "حرارة", "لضاعت",
             "درعا", "الخمس", "ثمانين", "الصفر", "المجرات", "السفينه"]

SPACE = {"bg": "grad:05030f:1a1040", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
SEA = {"bg": "grad:8fd3ff:fff1cc", "clouds": True, "sun": (0.4, -0.6, 0.7)}

HS = 0.76                              # hexagon circumradius (1.32 m flat to flat)
MZ = 3.2                               # mirror centre height


def hex_cells():
    cells = []
    for q in range(-2, 3):
        for r in range(-2, 3):
            s = -q - r
            if max(abs(q), abs(r), abs(s)) <= 2 and (q, r) != (0, 0):
                cells.append((q, r))
    return cells


def webb(S, shield=True, stars=True):
    """telescope: 18 gold hexagons (wings = the two outer columns on hinges), secondary mirror on struts,
    sunshield layers below (S.layers), spacecraft bus."""
    S.root = K.empty("webb", (0, 0, 0))
    S.wings = [K.empty("wingL", (-2.25 * HS * 1.0, 0, MZ), S.root), K.empty("wingR", (2.25 * HS * 1.0, 0, MZ), S.root)]
    S.hexes = []
    for k, (q, r) in enumerate(hex_cells()):
        x = 1.5 * HS * q
        z = math.sqrt(3) * HS * (r + q / 2.0)
        if q == -2:
            par, loc = S.wings[0], (x + 2.25 * HS, 0, z)
        elif q == 2:
            par, loc = S.wings[1], (x - 2.25 * HS, 0, z)
        else:
            par, loc = S.root, (x, 0, MZ + z)
        h = K.cyl("hex%d" % k, loc, HS * 0.96, 0.12, "gold", rot=(math.pi / 2, 0, 0), parent=par, verts=6, smooth=False)
        S.hexes.append(h)
    K.box("back", (0, 0.35, MZ), (2.4, 0.5, 4.6), "black", parent=S.root)
    sec = (0, -6.5, MZ + 0.4)
    struts = [K.cyl_between("strut%d" % k, p, sec, 0.05, "grey", parent=S.root, verts=8)
              for k, p in enumerate(((-2.0, -0.1, MZ - 2.2), (2.0, -0.1, MZ - 2.2), (0, -0.1, MZ + 3.2)))]
    K.join(struts, "struts")
    K.cyl("secondary", sec, 0.4, 0.1, "gold", rot=(math.pi / 2, 0, 0), parent=S.root, verts=6, smooth=False)
    K.box("bus", (0, 0.5, -0.6), (2.2, 1.6, 1.2), "dark", parent=S.root)
    S.layers = []
    if shield:
        kite = [(-10.5, 0.0), (0.0, -7.0), (10.5, 0.0), (0.0, 7.0)]
        for k in range(5):
            S.layers.append(K.poly_prism("layer%d" % k, kite, 0.06, ("pink", "purple")[k % 2], loc=(0, 0, 0), rot=(math.pi / 2, 0, 0),
                                         parent=S.root))
        set_layers(S, 1.0, 1.0)
    if stars:
        for k in range(46):
            a, b = k * 2.399, (k * 0.618) % 1.0
            K.sphere("star%d" % k, (60 * math.cos(a), 40 + 30 * b, -20 + 60 * ((k * 0.37) % 1.0)), 0.18 + 0.12 * (k % 3),
                     "white", seg=8, rings=6)
    S.anchors.update(mirror=(0, 0, MZ + 3.4), shield=(6.0, 0, 0.4), hot=(-5.0, 0, -1.2), cold=(0, 0, MZ + 3.0))


def set_wings(S, f):
    """f = 1 open, 0 folded back."""
    a = math.radians(105.0) * (1 - f)
    S.wings[0].rotation_euler = (0, 0, a)
    S.wings[1].rotation_euler = (0, 0, -a)


def set_layers(S, f, gap=1.0):
    """sunshield unfolded fraction f (scale), layer spacing factor gap."""
    for k, l in enumerate(S.layers):
        l.location = (0, 0, -1.6 - 0.42 * gap * k)
        sc = max(0.02, f) * (1.0 - 0.035 * k)
        l.scale = (sc, sc, 1)
        K.hide(l, f <= 0.0)


def giraffe(name, loc, s=1.0):
    g = K.empty(name, loc, scale=s)
    body = [K.sphere(name + "_b", (0, 0, 2.6), 0.75, "yellow", parent=g, scale=(0.8, 1.4, 0.8), seg=18, rings=10)]
    for sx in (-0.35, 0.35):
        for sy in (-0.7, 0.7):
            body.append(K.cyl(name + "_l%d%d" % (sx > 0, sy > 0), (sx, sy, 1.15), 0.12, 2.3, "yellow", parent=g, verts=10))
    body.append(K.cyl_between(name + "_n", (0, -0.8, 3.0), (0, -1.5, 5.0), 0.2, "yellow", parent=g, verts=12))
    body.append(K.sphere(name + "_h", (0, -1.75, 5.15), 0.32, "yellow", parent=g, scale=(0.8, 1.4, 0.8), seg=14, rings=8))
    K.join(body, name + "_body")
    for k in range(16):
        K.sphere(name + "_sp%d" % k, (0.62 * (-1) ** k, -0.8 + 0.13 * k, 2.4 + 0.25 * math.sin(k)), 0.13, "orange",
                 parent=g, seg=8, rings=6, scale=(0.4, 1, 1))
    for sd in (-1, 1):
        K.cyl(name + "_o%d" % sd, (0.15 * sd, -1.6, 5.5), 0.05, 0.3, "wood_d", parent=g, verts=8)
        K.sphere(name + "_e%d" % sd, (0.2 * sd, -2.0, 5.25), 0.05, "ink", parent=g, seg=8, rings=6)
    return g


def rocket_nose(name, loc, r=2.7):
    g = K.empty(name, loc)
    K.cyl(name + "_body", (0, 0, 3.0), r, 6.0, "white", parent=g, verts=40)
    K.cyl(name + "_nose", (0, 0, 8.6), r, 5.2, "white", parent=g, r2=0.3, verts=40)
    K.torus(name + "_band", (0, 0, 5.9), r, 0.08, "blue", parent=g, seg=40, rseg=6)
    return g


def ship(name, loc):
    """small cargo ship along x with a rope ladder over the side facing -y (teaser of FS-Q026)."""
    g = K.empty(name, loc)
    K.box(name + "_hull", (0, 0, 1.2), (14.0, 4.0, 3.0), "red", parent=g, bevel=0.4)
    K.box(name + "_deck", (0, 0, 2.75), (13.6, 3.8, 0.12), "wood", parent=g)
    K.box(name + "_cab", (-4.0, 0, 4.0), (3.0, 3.0, 2.4), "white", parent=g)
    K.cyl(name + "_fun", (-4.0, 0, 5.8), 0.5, 1.4, "yellow", parent=g, verts=16)
    lad = []
    for sx in (-0.45, 0.45):
        lad.append(K.cyl_between(name + "_r%d" % (sx > 0), (2.0 + sx, -2.05, 2.8), (2.0 + sx, -2.1, -1.2), 0.04, "wood_d",
                                 parent=g, verts=6))
    for k in range(9):
        lad.append(K.box(name + "_rung%d" % k, (2.0, -2.1, 2.4 - 0.45 * k), (1.1, 0.1, 0.08), "wood", parent=g))
    K.join(lad, name + "_ladder")
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the telescope opening in space ----------------
    def b0(S):
        webb(S)

    def a0(S, u, lt, t):
        set_wings(S, K.ease(K.seg(t, 0.2, T.l1(1))) * 0.6 + 0.4)
        S.root.rotation_euler = (0, 0, 0.25 * math.sin(0.3 * t))
        K.cam_orbit((0, 0, 1.6), 22.0 - 2 * u, -32 + 10 * u, 22, 28)
    add(0.0, b0, a0, "space", SPACE)

    # ---------------- giraffe, then the rocket nose ----------------
    def b1(S):
        K.box("floor", (0, 0, -0.1), (60, 40, 0.2), "cream")
        webb(S, shield=False, stars=False)
        S.root.location = (0, 0, 0.5)
        S.gir = giraffe("gir", (-6.2, 0.8, 0))
        S.nose = rocket_nose("nose", (7.0, 1.0, 0))
        S.anchors.update(giraffe=(-6.2, 0, 6.4), nose=(7.0, 0, 14.6))

    def a1(S, u, lt, t):
        set_wings(S, 1.0)
        K.hide(S.nose, t < T.l0(3))
        K.hide(S.gir, t >= T.l0(3))
        if t < T.l0(3):
            K.cam_orbit((-3.2, 0, 3.2), 21.0, -8 + 4 * u, 6, 28)
        else:
            K.cam_orbit((3.0, 0, 5.0), 24.0, -10 + 4 * u, 6, 28)
    add(T.l0(2), b1, a1, "size", SOFT)

    # ---------------- 18 hexagons, wings folded like wardrobe doors ----------------
    def b2(S):
        webb(S, shield=False, stars=False)
        S.anchors.update(count=(0, 0, MZ + 3.6))

    def a2(S, u, lt, t):
        for k, h in enumerate(S.hexes):
            f = K.back_out(K.seg(t, T.w(4, 1) + 0.12 * k, T.w(4, 1) + 0.12 * k + 0.4))
            h.scale = (max(0.02, f),) * 3
            K.hide(h, f <= 0)
        set_wings(S, 1.0 - K.ease(K.seg(t, T.w(6, 1), T.l1(6))))
        K.cam_orbit((0, 0, MZ), 13.0, -30 + 14 * K.ease(u), 12, 28)
    add(T.l0(4), b2, a2, "hexes", SOFT)

    # ---------------- unfolding in space ----------------
    def b3(S):
        webb(S)

    def a3(S, u, lt, t):
        set_wings(S, K.ease(K.seg(t, T.w(7, 2), T.l1(7))))
        set_layers(S, 1.0)
        K.cam_orbit((0, 0, 1.6), 20.0, -18 + 8 * u, 24, 28)
    add(T.l0(7), b3, a3, "open", SPACE)

    # ---------------- the sun, heat, the shield ----------------
    def b4(S):
        webb(S)
        S.sun = K.sphere("sun", (-24.0, 8.0, 6.0), 4.0, "yellow", seg=32, rings=16)
        S.rays = [PR.arrow3d("ray%d" % k, (-32.0, 2.0 * k - 4.0, 2.0 + 1.6 * k - 3.0),
                             (-6.0, 2.0 * k - 4.0, 1.0 + 1.2 * k - 2.0), "orange", r=0.18, head=0.9) for k in range(5)]
        S.red = [K.cyl("hot%d" % k, h.location, HS * 0.98, 0.13, "red", rot=(math.pi / 2, 0, 0), parent=h.parent,
                       verts=6, smooth=False) for k, h in enumerate(S.hexes)]
        S.anchors.update(sun=(-24.0, 8.0, 11.0))

    def a4(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(11, 1), T.l1(11)))
        gap = 1.0 + 3.0 * K.ease(K.seg(t, T.l0(12), T.l1(12)))
        set_layers(S, f, gap)
        for k, r in enumerate(S.rays):
            K.hide(r, t < T.l0(8) + 0.1 * k)
        hot = T.l0(10) <= t < T.l1(10)
        for r in S.red:
            K.hide(r, not hot)
        if t < T.l0(11):
            K.cam_orbit((-7.0, 0, 3.0), 42.0, -14 + 6 * u, 10, 28)
        else:
            K.cam_orbit((0, 0, 0.5), 30.0, -28 + 10 * u, 22, 28)
    add(T.l0(8), b4, a4, "sun", SPACE)

    # ---------------- hot face, cold mirror, the oldest galaxies ----------------
    def b5(S):
        webb(S)
        S.sun = K.sphere("sun", (-40.0, 8.0, -14.0), 6.0, "yellow", seg=32, rings=16)
        S.gal = []
        for k in range(6):
            g = K.empty("gal%d" % k, (-14 + 6 * k, -40.0, 8 + 4 * math.sin(k * 1.3)), rot=(1.1, 0.3 * k, 0.4 * k))
            K.sphere("gc%d" % k, (0, 0, 0), 1.3, "yellow", parent=g, seg=12, rings=8)
            K.torus("ga%d" % k, (0, 0, 0), 3.4, 0.6, ("purple", "pink", "n2")[k % 3], parent=g, seg=24, rseg=6)
            S.gal.append(g)
        S.anchors.update(gal=(0, -40.0, 14.0))

    def a5(S, u, lt, t):
        set_layers(S, 1.0, 3.0)
        for k, g in enumerate(S.gal):
            K.hide(g, t < T.l0(15) + 0.15 * k)
        if t < T.l0(15):
            K.cam_orbit((0, 0, 0.5), 30.0, -40 + 8 * u, 16, 28)
        else:
            f = K.ease(K.seg(t, T.l0(15), T.l0(15) + 1.2))
            K.cam_path(f, dict(target=(0, 0, 0.5), dist=30.0, yaw=-36, pitch=16, lens=28),
                       dict(target=(0, -20.0, 6.0), dist=34.0, yaw=172, pitch=12, lens=28))
    add(T.l0(13), b5, a5, "cold", SPACE)

    # ---------------- teaser: the rope ladder on a ship ----------------
    def bt(S):
        K.box("sea", (0, 0, -0.5), (300, 300, 1.0), "water")
        S.sh = ship("ship", (0, 0, 0))
        S.anchors.update(ladder=(2.0, -2.2, 3.6))

    def at(S, u, lt, t):
        S.sh.location.z = 0.12 * math.sin(1.6 * t)
        K.cam_orbit((0.5, 0, 2.5), 32.0, -28 + 10 * u, 18, 28)
    add(T.w(16, 4), bt, at, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0), text="أعرض من الصاروخ!", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="تلسكوب جيمس ويب", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="أكبر من طول الزرافة", anchor="giraffe", dy=-50, size=90,
        bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="أضيق", anchor="nose", dy=-40, size=120, bg=R)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="مرايا سداسية", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="18", anchor="count", dy=-40, size=140, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="مثل أبواب الخزانة", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="في الفضاء", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="الشمس", anchor="sun", dy=-60, size=115, bg=Y_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="يرى الحرارة", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="ضاعت الصورة", anchor="mirror", dy=-40, size=105, bg=R)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="درعا", anchor="shield", dy=-50, size=115, bg=W_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="طبقاته الخمس", anchor="shield", dy=-50, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="أكثر من 80 درجة", x=0.5, y=0.14, size=105, bg=R)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.1, text="تحت الصفر بأكثر من 200", x=0.5, y=0.14, size=100, bg=B)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.1, text="أقدم المجرات", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.l0(16), t1=T.w(16, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(16, 4), t1=T.l1(16) + 0.6, text="غدا: السلم على السفينة", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -6), ("clang", T.l1(0) - 0.3, -10), ("pop", T.w(1, 3)), ("pop", T.w(2, 3)),
            ("groan", T.w(3, 3), -10), ("pop", T.w(4, 3)), ("ding", T.w(5, 1)), ("clang", T.w(6, 2), -8),
            ("riser", T.l0(7), -10), ("ding", T.l1(7) - 0.2), ("rumble", T.w(8, 2), -12), ("groan", T.w(10, 3), -10),
            ("whoosh", T.w(11, 2), -6), ("pop", T.w(12, 1)), ("ding", T.w(13, 3)), ("ding", T.w(14, 4)),
            ("riser", T.l0(15), -10), ("ding", T.l0(16)), ("whoosh", T.w(16, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'but the sun remained', muffled while the mirrors overheat, lift at the galaxies."""
    return [("cut", T.l0(8) - 0.5, T.l0(8)), ("muffle", T.l0(10), T.l1(10)), ("lift", T.l0(15), T.l1(15))]
