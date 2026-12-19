"""FS-H001 «كيف تبني عموداً في قاع البحر؟» — cofferdam -> pneumatic caisson -> Brooklyn Bridge + the bends.

Facts (checked): 10 m of sea water presses ~10 t on every m2 (1,025 kg/m3 x 10 m); the Brooklyn Bridge towers stand
on pneumatic caissons (1870-72); men who came up from the compressed air got decompression sickness ("caisson
disease"); chief engineer Washington Roebling was left partly paralysed (1872) and directed the work from his window
in Brooklyn Heights with a telescope while his wife Emily Warren Roebling carried his instructions to the site.
"""
import math
import random

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["عشرون", "عشرين", "طنا", "كيلوغرام", "المقلوبة", "الهواء", "فالهواء", "المضغوط", "بروكلين", "النيتروجين", "فقاعات", "الفقاعات", "إيميلي",
             "الصخر", "بشلل", "جافا", "تدريجيا", "اللغز", "الألم"]

ZS, ZB = 0.0, -20.0          # sea surface, sea bed
RC = 7.0                     # cofferdam radius
CH = 7.0                     # caisson half-width


# ============================ building blocks ============================
def slab(name, X0, X1, Y0, Y1, za, zb, m, pit=None, S=None):
    """box [X0,X1]x[Y0,Y1]x[za,zb] minus an open-top pit (px0,px1,py0,py1,zbot), as ONE object (a boolean cut),
    so Workbench's per-object outline draws only real edges. The cutters are kept in S.under so the pit floor can
    move."""
    o = K.box(name, ((X0 + X1) / 2, (Y0 + Y1) / 2, (za + zb) / 2), (X1 - X0, Y1 - Y0, zb - za), m)
    if not pit:
        return o
    px0, px1, py0, py1, zbot = pit
    e0 = 1.0 if py0 <= Y0 + 1e-3 else 0.0           # pit open to the cut face: run the cutter past it
    top = zb + 1.0
    c = K.box(name + "_cut", ((px0 + px1) / 2, (py0 - e0 + py1) / 2, (za + top) / 2),
              (px1 - px0, py1 - py0 + e0, top - za), m)
    c.hide_render = True
    md = o.modifiers.new("pit", "BOOLEAN")
    md.operation = "DIFFERENCE"
    md.solver = "FAST"
    md.object = c
    if S is not None:
        S.setdefault("under", []).append((c, za, top))
    set_floor(c, za, top, zbot)
    return o


def set_floor(c, za, top, zbot):
    """cutter spans [max(za, zbot) - eps, top]; a floor at or below za cuts the slab through."""
    z0 = max(za - 0.01, min(zbot, top - 0.01))
    if z0 <= za:
        z0 = za - 0.01
    c.scale.z = (top - z0) / (top - za)
    c.location.z = (z0 + top) / 2


def pit_floor(S, z):
    for c, za, top in S.get("under", []):
        set_floor(c, za, top, z)


def seabed(S, cut, pit=None, x0=-90, x1=90, y1=160, decor=True):
    y0 = 0.0 if cut else -160.0
    slab("sand", x0, x1, y0, y1, ZB - 6, ZB, "sand", pit, S)
    slab("clay", x0, x1, y0, y1, ZB - 12, ZB - 6, "clay", pit, S)
    slab("bedrock", x0, x1, y0, y1, ZB - 22, ZB - 12, "rockbed", pit, S)
    if not decor:
        return
    rnd = random.Random(4)
    for i in range(60):
        x, y = rnd.uniform(x0 + 3, x1 - 3), rnd.uniform(max(y0, -60) + 2, 90)
        if abs(x) < 13 and abs(y) < 13:
            continue
        K.rock("r%d" % i, (x, y, ZB + 0.2), rnd.uniform(0.6, 1.8), "rock", seed=i)
    for i in range(30):
        x, y = rnd.uniform(x0 + 3, x1 - 3), rnd.uniform(max(y0, -60) + 2, 90)
        if abs(x) < 13 and abs(y) < 13:
            continue
        for k in range(3):
            K.cyl("w%d_%d" % (i, k), (x + 0.3 * k, y + 0.2 * k, ZB + 1.2 + 0.4 * k), 0.25, 2.6 + k * 0.6, "weed",
                  r2=0.02, verts=6, rot=(0.2 * (k - 1), 0.15 * (k - 1), 0), smooth=False)


def fish(S, n=10, seed=2, area=(-40, 40, 5, 60), z=(-15, -4)):
    rnd = random.Random(seed)
    S.fish = []
    for i in range(n):
        root = K.empty("fish%d" % i, (rnd.uniform(*area[:2]), rnd.uniform(*area[2:]), rnd.uniform(*z)))
        col = rnd.choice(["orange", "yellow", "pink"])
        K.sphere("fb%d" % i, (0, 0, 0), 0.6, col, parent=root, scale=(1.6, 0.6, 1))
        K.cyl("ft%d" % i, (1.1, 0, 0), 0.45, 0.2, col, parent=root, rot=(math.pi / 2, 0, 0), verts=3, r2=0.0)
        S.fish.append((root, rnd.uniform(0.8, 2.0), rnd.uniform(0, 6)))


def swim(S, t):
    for root, sp, ph in S.get("fish", []):
        root.location.x += -0.05 * sp
        root.location.z += 0.02 * math.sin(t * 2 + ph)
        root.rotation_euler.z = 0.15 * math.sin(t * 3 + ph)


def shore(S, x_end=-62):
    K.box("land", (x_end - 60, 40, -8), (120, 400, 24), "sand")
    rnd = random.Random(9)
    cols = ["white", "cream", "teal", "orange", "pink", "blue", "yellow"]
    for i in range(26):
        x, y = rnd.uniform(x_end - 70, x_end - 12), rnd.uniform(-40, 160)
        h = rnd.uniform(10, 45)
        K.box("bld%d" % i, (x, y, 4 + h / 2), (rnd.uniform(7, 12), rnd.uniform(7, 12), h), rnd.choice(cols), bevel=0.3)


def pier(name, x, y=0.0, top=13.2, foot=ZB):
    K.box(name + "_foot", (x, y, foot + 1.5), (7, 7, 3), "conc_d", bevel=0.2)
    K.box(name + "_col", (x, y, (foot + 3 + top) / 2), (3.2, 3.2, top - foot - 3), "concrete", bevel=0.2)
    K.box(name + "_cap", (x, y, top - 0.6), (5.5, 8, 1.4), "concrete", bevel=0.2)


def bridge(S, n_done=4, x_from=-60, span=15, x_to=None, skip_site=True):
    zd = 14.0
    last = x_from + span * n_done if x_to is None else x_to
    L = last - x_from + 4
    cx = (x_from + last) / 2
    K.box("deck", (cx, 0, zd), (L, 7, 1.6), "concrete", bevel=0.15)
    K.box("deck_strip", (cx, -3.55, zd), (L, 0.2, 0.7), "yellow")
    K.box("rail_a", (cx, -3.4, zd + 1.3), (L, 0.25, 0.25), "steel")
    K.box("rail_b", (cx, 3.4, zd + 1.3), (L, 0.25, 0.25), "steel")
    x = x_from + span
    k = 1
    while x < last + 0.1:
        if not (skip_site and abs(x) < 1):
            pier("p%d" % k, x)
        x += span
        k += 1


def barge(S, x=14, y=16, crane=True, rot=0.0):
    root = K.empty("barge", (x, y, 0), rot=(0, 0, rot))
    K.box("barge_hull", (0, 0, 0.4), (16, 9, 2.6), "red", parent=root, bevel=0.25)
    K.box("barge_deck", (0, 0, 1.8), (15.4, 8.4, 0.3), "dark", parent=root)
    K.box("cabin", (5, 2, 3.4), (4, 3.5, 3), "white", parent=root, bevel=0.15)
    K.box("cabin_win", (5, 0.2, 3.9), (3.2, 0.1, 1.0), "glass", parent=root)
    if crane:
        K.cyl("crane_base", (-3, 0, 3.0), 1.5, 2.4, "yellow", parent=root)
        boom = K.empty("boom", (-3, 0, 4.2), root, rot=(0, -0.9, 0))
        K.box("boom_bar", (0, 0, 9), (1.0, 1.0, 18), "yellow", parent=boom)
        S.boom = boom
    S.barge = root
    return root


def plates(S, cut, r=RC, n=30, z0=-30, z1=2.5):
    """steel sheet piles in a ring; returns list of (obj, angle)."""
    S.plates = []
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        if cut and math.sin(a) < 0.02:
            continue
        w = 2 * math.pi * r / n * 1.02
        o = K.box("pl%d" % i, (r * math.cos(a), r * math.sin(a), (z0 + z1) / 2), (0.45, w, z1 - z0),
                  "steel" if i % 2 else "steel_d", rot=(0, 0, a))
        S.plates.append((o, a, (z0 + z1) / 2))


def worker(name, loc, rot=0.0, h=1.6, body="orange"):
    return K.Bean(name, loc, body=body, hat="helmet", h=h, rot=rot)


def caisson(S, cut, zc, layers=0, shaft=True, top=None):
    """open-bottom box; bottom edge at zc. Returns root. layers = concrete courses stacked on the roof."""
    root = K.empty("cais", (0, 0, zc))
    y0 = 0.0 if cut else -CH
    w = 1.2
    K.box("c_roof", (0, (y0 + CH) / 2, 6.3), (2 * CH, CH - y0, 1.4), "concrete", parent=root)
    K.box("c_back", (0, CH - w / 2, 2.8), (2 * CH, w, 5.6), "conc_d", parent=root)
    ys = y0 if cut else y0 + w                  # closed box: side walls stop at the front wall (no shared faces)
    K.box("c_left", (-CH + w / 2, (ys + CH - w) / 2, 2.8), (w, CH - w - ys, 5.6), "conc_d", parent=root)
    K.box("c_right", (CH - w / 2, (ys + CH - w) / 2, 2.8), (w, CH - w - ys, 5.6), "conc_d", parent=root)
    if not cut:
        K.box("c_front", (0, -CH + w / 2, 2.8), (2 * CH, w, 5.6), "conc_d", parent=root)
    S.layers = []
    for k in range(layers):
        yl = y0 + (0.08 if cut else 0.0)        # front face just behind the shaft's cut plane: no z-fighting stripes
        o = K.box("lay%d" % k, (0, (yl + CH) / 2, 8.5 + 3 * k), (2 * CH - 0.6, CH - yl - (0 if cut else 0.6), 2.9),
                  "concrete" if k % 2 == 0 else "cream", parent=root)
        S.layers.append(o)
    if shaft:
        sh_top = (top if top is not None else 2.5) - zc
        a0, a1 = (0.0, math.pi) if cut else (0.0, 2 * math.pi)
        K.shell("shaft", 1.25, 1.25, sh_top - 7.0, 0.25, "steel", loc=(0, 0, 7.0), parent=root, a0=a0, a1=a1)
        K.box("airlock", (0, 0.0 if not cut else 0.75, sh_top + 0.9), (3.2, 3.2 if not cut else 1.5, 1.8), "red",
              parent=root, bevel=0.1)
        # ladder inside the shaft
        for sd in (-0.45, 0.45):
            K.box("lad_r%.1f" % sd, (sd, 0.6, (7 + sh_top) / 2 - 3), (0.1, 0.1, sh_top - 1), "yellow", parent=root)
        for k in range(int(sh_top - 1)):
            K.box("lad_s%d" % k, (0, 0.6, 1.5 + k), (0.9, 0.08, 0.08), "yellow", parent=root)
    S.cais = root
    return root


def cais_holes(zc, inner, cut=True):
    """dry zones: chamber (box) above `inner` up to the roof, and the shaft."""
    return [["b", -CH + 1.2, CH - 1.2, -CH + 1.2, CH - 1.2, inner, zc + 5.6], ["c", 0.0, 0.0, 1.0, zc + 5.6]]


def sea(cut, holes=(), sun=(0.5, -0.6, 0.45), bg="sky", y1=160):
    y0 = 0.0 if cut else -160.0
    return {"bg": bg, "sun": sun, "water": {"box": [-90, 90, y0, y1, ZB - 40, ZS], "holes": list(holes),
            "k": 26.0, "kd": 70.0}}


def look(base, **kw):
    d = dict(base)
    d.update(kw)
    return d


P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 1 the bridge stops in mid-sea
    def b(S):
        seabed(S, True); shore(S); bridge(S, 4); barge(S, x=16, y=18); fish(S, 8)
        K.torus("x_mark", (0, 2.5, ZB + 0.15), 2.2, 0.35, "red")
    def a(S, u, lt, t):
        K.cam_path(u, P((-16, 0, -1), 92, -6, 9, 30), P((-3, 0, -3), 66, 4, 7, 30))
        S.boom.rotation_euler.y = -0.9 + 0.08 * math.sin(t)
        swim(S, t)
    add(0.0, b, a, "gap", look(sea(True)))

    # 2 cutaway: 20 m of water over the spot
    def b(S):
        seabed(S, True); shore(S); bridge(S, 4); barge(S); fish(S)
        S.anchors.update(top=(6.5, 0.3, ZS), bot=(6.5, 0.3, ZB))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, -6), 48, 10, 14, 30), P((0, 0, -10), 40, -4, 3, 30)); swim(S, t)
    add(T.w(0, 6), b, a, "depth", look(sea(True)))

    # 3 pour concrete straight into the sea
    def b(S):
        seabed(S, True); bridge(S, 4); barge(S, x=6, y=8, crane=False)
        K.box("chute", (-1.5, 8, 4.5), (1.2, 1.2, 8), "grey", rot=(0, 0.5, 0))
        S.blobs = [K.sphere("blob%d" % i, (0, 0, 0), 0.7 + 0.25 * (i % 3), "conc_d", seg=10, rings=6) for i in range(14)]
    def a(S, u, lt, t):
        K.cam_path(u, P((-1, 6, -3), 30, 25, 10, 32), P((-1, 6, -6), 28, 15, 4, 32))
        for i, o in enumerate(S.blobs):
            ph = (lt * 0.9 + i / 14) % 1.0
            o.location = (-3.5 - 1.2 * math.sin(i), 8 + 0.6 * math.cos(i * 2), 2.5 - 22 * ph)
    add(T.l0(1), b, a, "pour", look(sea(True)))

    # 4 the current washes the cement away (cloud)
    def b(S):
        seabed(S, True); fish(S, 6)
        S.cloud = [K.sphere("cl%d" % i, (0, 0, 0), 1.0, "grey", seg=10, rings=6) for i in range(60)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 10, -14), 26, -5, 6, 30), P((4, 10, -13), 24, 8, 8, 30))
        rnd = random.Random(1)
        for i, o in enumerate(S.cloud):
            d = rnd.uniform(0.2, 1.0)
            o.location = (-8 + 30 * u * d + rnd.uniform(-4, 4), 10 + rnd.uniform(-3, 5), -17 + 9 * u * d + rnd.uniform(-1.5, 2))
            s = (0.3 + 0.8 * u) * rnd.uniform(0.6, 1.2)          # a fine cloud drifting with the current
            o.scale = (s, s, s * 0.8)
        swim(S, t)
    add(T.w(1, 5), b, a, "washout", look(sea(True), sat=0.9))

    # 5 drive steel plates, one by one
    def b(S):
        seabed(S, True); plates(S, True); barge(S, x=16, y=14)
        S.anchors["clang"] = (RC, 0.5, 3)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 3, -8), 72, 26, 22, 30), P((0, 3, -9), 64, 16, 18, 30))
        n = len(S.plates)
        for k, (o, ang, zc) in enumerate(S.plates):
            g = K.ease_in(K.seg(u, k / n * 0.85, k / n * 0.85 + 0.12))
            o.location.z = zc + 12 * (1 - g)
    add(T.l0(2), b, a, "piles", look(sea(True, holes=[["c", 0.0, 0.0, RC - 0.3, ZS]])))

    # 6 top view: the ring closes, pump on
    def b(S):
        seabed(S, False, decor=False); plates(S, False); barge(S, x=16, y=12)
        K.cyl("hose", (8.5, 6, 1.6), 0.35, 12, "black", rot=(0, math.pi / 2, 0.6))
        S.pump = K.cyl("pump", (3, 0, 2.6), 0.9, 1.4, "blue")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 46, -20, 70, 30), P((0, 0, 0), 38, 10, 76, 30))
        S.pump.rotation_euler.z = t * 8
        inner = ZS - (ZS - ZB) * K.ease(K.seg(t, T.w(2, 9), T.l1(2) + 0.5))
        return {"water": {"box": [-90, 90, -160, 160, ZB - 40, ZS], "holes": [["c", 0.0, 0.0, RC - 0.3, inner]], "k": 26.0, "kd": 70.0}}
    add(T.w(2, 6), b, a, "ring", sea(False))

    # 7 a dry hole in the sea bed (worker thumbs up)
    def b(S):
        seabed(S, True, pit=(-RC, RC, 0, RC, ZB)); plates(S, True)
        S.w = worker("wk", (0, 3, ZB), rot=0.25)
        K.cyl("wet", (0, 0, ZB - 0.02), RC - 0.3, 0.1, "wet")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, ZB + 2), 18, 15, 20, 28), P((0, 2, ZB + 1.6), 14, -10, 14, 28))
        S.w.pose(t, hop=0.15 * (u > 0.3), arms=(0.3, 2.6), brow=0.6, mouth=0.4)
    add(T.l0(3), b, a, "dry", look(sea(True, holes=[["c", 0.0, 0.0, RC - 0.3, ZB - 0.05]])))

    # 8 deeper -> the pit goes down, camera follows
    def b(S):
        seabed(S, True, pit=(-RC, RC, 0, RC, ZB)); plates(S, True, z0=-40)
        S.w = worker("wk", (0, 3, ZB), rot=0.25)
        S.anchors.update(top=(RC + 2, 0.3, ZS), bot=(RC + 2, 0.3, ZB - 10))
    def a(S, u, lt, t):
        zf = ZB - 10 * K.ease(K.seg(u, 0.0, 0.5))
        pit_floor(S, zf)
        S.w.root.location.z = zf
        S.w.pose(t, brow=-0.6)
        K.cam_path(u, P((0, 2, -12), 40, 12, 8, 28), P((0, 2, -16), 40, 6, 4, 28))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": [["c", 0.0, 0.0, RC - 0.3, zf - 0.05]], "k": 26.0, "kd": 70.0}}
    add(T.l0(4), b, a, "deeper", sea(True))

    # 9 every 10 m adds 10 tonnes on every square metre
    def b(S):
        seabed(S, True, pit=(-RC, RC, 0, RC, ZB - 10), decor=False); plates(S, True, z0=-40)
        K.box("tile", (0, 3, ZB - 10 + 0.08), (1.6, 1.6, 0.16), "yellow")
        S.wt = []
        for k in range(2):
            r = K.empty("wt%d" % k, (0, 3, 0))
            K.box("wb%d" % k, (0, 0, 0.9), (1.5, 1.5, 1.8), "red", parent=r, bevel=0.12)
            K.torus("wh%d" % k, (0, 0, 2.0), 0.45, 0.12, "dark", parent=r, rot=(math.pi / 2, 0, 0))
            S.wt.append(r)
            S.anchors["w%d" % k] = r
        S.anchors.update(m10=(RC + 2, 0.3, ZS - 10), m20=(RC + 2, 0.3, ZS - 20))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 3, ZB - 6), 20, 20, 14, 28), P((0, 3, ZB - 7), 17, 8, 10, 28))
        zf = ZB - 10
        t1, t2 = T.w(4, 8), T.w(4, 13)
        for k, r in enumerate(S.wt):
            tk = (t1, t2)[k]
            g = K.bounce(K.seg(t, tk - 0.1, tk + 0.45))
            r.location.z = zf + 0.16 + 1.85 * k + 30 * (1 - g)
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": [["c", 0.0, 0.0, RC - 0.3, zf - 0.05]], "k": 26.0, "kd": 70.0}}
    add(T.w(4, 6), b, a, "tonnes", sea(True))

    # 10 water squeezes in under the plates
    def b(S):
        seabed(S, True, pit=(-RC, RC, 0, RC, ZB - 10), decor=False); plates(S, True, z0=-40)
        S.w = worker("wk", (1.5, 3, ZB - 10), rot=0.4)
        S.jets = [K.sphere("j%d" % i, (0, 0, 0), 0.35, "blue", seg=8, rings=5) for i in range(40)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, ZB - 8), 22, 14, 10, 28), P((0, 2, ZB - 8), 20, 4, 8, 28))
        zf = ZB - 10
        lvl = zf - 0.05 + 7 * K.ease(K.seg(t, T.w(5, 5) - 0.3, T.l1(5)))
        for i, o in enumerate(S.jets):
            ang = math.pi * (0.1 + 0.8 * (i % 8) / 7)
            ph = (lt * 1.6 + i / 40) % 1.0
            rr = RC - 0.5 - 5 * ph
            o.location = (rr * math.cos(ang), rr * math.sin(ang), zf + 0.5 + 1.5 * math.sin(math.pi * ph))
            o.hide_render = lvl > zf + 2.5
        S.w.root.location.z = max(zf, lvl - 1.4)
        panic = t > T.w(5, 5) - 0.3
        S.w.pose(t, hop=0.35 if panic else 0.0, arms=(2.7, 2.7) if panic else (0.3, 0.3), brow=-1 if panic else -0.3,
                 mouth=0.8 if panic else 0.1, look=(0.6 * math.sin(t * 4), 0))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": [["c", 0.0, 0.0, RC - 0.3, lvl]], "k": 26.0, "kd": 70.0}}
    add(T.l0(5), b, a, "leak", sea(True))

    # 11-13 the upturned cup in a sink
    def kitchen(S, cup_z, flip, half=True):
        # counter top around the sink opening (front cut away so the sink is seen in section)
        K.box("ctr_l", (-6.1, 0, -0.2), (3.8, 8, 0.4), "wood")
        K.box("ctr_r", (6.1, 0, -0.2), (3.8, 8, 0.4), "wood")
        K.box("ctr_b", (0, 4.0, -0.2), (8.4, 0.8, 0.4), "wood")
        K.box("cab_l", (-6.1, 0, -2.0), (3.8, 8, 3.2), "cream")
        K.box("cab_r", (6.1, 0, -2.0), (3.8, 8, 3.2), "cream")
        K.box("wall", (0, 4.8, 3), (16, 0.8, 9), "cream")
        for i in range(7):
            K.box("tile%d" % i, (-6 + 2 * i, 4.35, 1.6), (1.8, 0.1, 1.8), "teal" if i % 2 else "white")
        K.box("sink_floor", (0, 1.8, -3.0), (8.4, 3.6, 0.4), "grey")
        K.box("sink_back", (0, 3.75, -1.85), (8.4, 0.3, 2.7), "grey")   # top below the counter: no z-fighting
        K.box("sink_l", (-4.05, 1.8, -1.6), (0.3, 3.6, 3.2), "grey")
        K.box("sink_r", (4.05, 1.8, -1.6), (0.3, 3.6, 3.2), "grey")
        K.cyl("tap", (2.6, 3.4, 0.8), 0.25, 2.2, "steel")
        root = K.empty("cup", (0, 1.6, cup_z), rot=(math.pi if flip else 0, 0, 0))
        a0, a1 = ((math.pi, 2 * math.pi) if half else (0.0, 2 * math.pi))
        K.shell("cupw", 0.9, 1.15, 2.4, 0.14, "red", loc=(0, 0, -1.2), parent=root, a0=a0, a1=a1, cap="bottom")
        S.cup = root
        S.anchors.update(cup=root)

    def wlook(inner_hole=None):
        holes = [inner_hole] if inner_hole else []
        return {"bg": "grad:fff1d6:ffd9a8", "clouds": False,
                "water": {"box": [-3.9, 3.9, 0.0, 3.6, -2.8, -0.6], "holes": holes, "k": 2.6, "kd": 6.0,
                          "shallow": "2fb4f5", "deep": "0b64c8", "dens": 0.95, "amin": 0.62}}

    def b(S):
        kitchen(S, 3.0, False, half=False)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1.6, 1.0), 16, 10, 16, 32), P((0, 1.6, 0.8), 13, -6, 12, 32))
        S.cup.rotation_euler.x = math.pi * K.back_out(K.seg(u, 0.25, 0.8))
        S.cup.location.z = 2.6 + 0.6 * math.sin(math.pi * K.seg(u, 0.25, 0.8))
    add(T.l0(6), b, a, "cup_flip", wlook())

    def b(S):
        kitchen(S, 2.4, True)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1.6, -0.2), 12.5, 4, 5, 32), P((0, 1.6, -0.6), 11.0, -3, 3, 32))
        z = 2.4 - 3.9 * K.ease(K.seg(t, T.w(7, 3), T.w(7, 5) + 0.3))
        S.cup.location.z = z
        rim = z - 1.2
        inner = min(-0.6, rim + 0.25)
        return {"water": {"box": [-3.9, 3.9, 0.0, 3.6, -2.8, -0.6], "holes": [["c", 0.0, 1.6, 0.95, inner, z + 1.2]],
                          "k": 2.6, "kd": 6.0, "shallow": "2fb4f5", "deep": "0b64c8", "dens": 0.95, "amin": 0.62}}
    add(T.l0(7), b, a, "cup_push", wlook())

    def b(S):
        kitchen(S, -1.5, True)
        S.anchors.update(air=(0, 1.6, -1.2), wl=(1.4, 1.6, -1.9))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1.6, -1.3), 10.5, 2, 4, 32), P((0, 1.6, -1.4), 9.0, -3, 2, 32))
        return {"water": {"box": [-3.9, 3.9, 0.0, 3.6, -2.8, -0.6], "holes": [["c", 0.0, 1.6, 0.95, -2.45, -0.3]],
                          "k": 2.6, "kd": 6.0, "shallow": "2fb4f5", "deep": "0b64c8", "dens": 0.95, "amin": 0.62}}
    add(T.w(7, 5), b, a, "cup_air", look(wlook()))

    # 14 a giant open-bottom box is lowered
    def b(S):
        seabed(S, False); bridge(S, 4); barge(S, x=13, y=12)
        caisson(S, False, 4.0, shaft=False)
        S.cable = K.cyl("cable", (0, 0, 20), 0.15, 24, "black")
    def a(S, u, lt, t):
        zc = 2.0 - (ZB - 1.0 - 2.0) * -1 * K.ease(K.seg(u, 0.1, 1.0))
        zc = 2.0 + (ZB - 2.0) * K.ease(K.seg(u, 0.1, 1.05))
        S.cais.location.z = zc
        S.cable.location.z = zc + 7 + 12
        K.cam_path(u, P((0, 0, 2), 48, -30, 16, 30), P((0, 0, -4), 44, -18, 10, 30))
        S.boom.rotation_euler.y = -0.75
    add(T.l0(8), b, a, "cais_lower", sea(False))

    # 15 compressed air pushes the water out of the box
    def b(S):
        seabed(S, True, pit=(-CH, CH, 0, CH, ZB)); barge(S, x=14, y=12, crane=False)
        caisson(S, True, ZB)
        K.cyl_between("airhose1", (10, 12, 2.2), (4, 6, 1.0), 0.3, "black")
        K.cyl_between("airhose2", (4, 6, 1.0), (0.8, 0.8, 2.6), 0.3, "black")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, -12), 34, 14, 8, 28), P((0, 2, -13), 30, 6, 5, 28))
        inner = ZB + 5.5 - 5.6 * K.ease(K.seg(t, T.w(8, 5), T.l1(8) + 0.4))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": cais_holes(ZB, inner), "k": 26.0, "kd": 70.0}}
    add(T.w(8, 5), b, a, "air_in", look(sea(True), bubbles={"n": 9, "area": (0.25, 0.55, 0.75, 0.8), "rise": 320, "big": 1.7}))

    # 16 workers go down the ladder
    def b(S):
        seabed(S, True, pit=(-CH, CH, 0, CH, ZB), decor=False); caisson(S, True, ZB)
        S.ws = [worker("wd%d" % i, (0, 0.6, 0), rot=math.pi, h=0.9) for i in range(3)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0.5, -10), 16, 4, 10, 30), P((0, 0.5, -14), 15, -4, 2, 30))
        for i, w in enumerate(S.ws):
            w.root.location = (0, 0.75, 1.0 - 15 * K.seg(u, i * 0.12, 1.0) - 2.2 * i)
            w.pose(t + i, arms=(2.6, 2.6), arms_fwd=(0.4 * math.sin(t * 8), -0.4 * math.sin(t * 8)))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": cais_holes(ZB, ZB - 0.1), "k": 26.0, "kd": 70.0}}
    add(T.l0(9), b, a, "ladder_down", sea(True))

    # 17 digging the mud inside the chamber
    def b(S):
        seabed(S, True, pit=(-CH, CH, 0, CH, ZB), decor=False); caisson(S, True, ZB + 0.6)
        S.ws = []
        for i, x in enumerate((-3.5, 0.5, 3.8)):
            w = worker("wd%d" % i, (x, 2.5, ZB), rot=0.3 - 0.3 * i, h=1.1, body=["orange", "blue", "green"][i])
            sh = K.empty("shv%d" % i, (0, -0.2, 0), w.arms[1])
            K.cyl("shv_h%d" % i, (0, 0, -0.6), 0.05, 1.4, "wood", parent=sh)
            K.box("shv_b%d" % i, (0, 0, -1.4), (0.4, 0.06, 0.45), "steel", parent=sh)
            S.ws.append(w)
        for i in range(3):
            K.sphere("lamp%d" % i, (-4 + 4 * i, 5.2, ZB + 5.2), 0.3, "yellow")
        S.mud = [K.sphere("mud%d" % i, (0, 0, 0), 0.25, "wet", seg=8, rings=5) for i in range(8)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2.5, ZB + 1.6), 14, 6, 6, 26), P((0.5, 2.5, ZB + 1.5), 12, -6, 5, 26))
        for i, w in enumerate(S.ws):
            ph = t * 3 + i * 1.3
            w.pose(t + i, arms=(0.3, 0.6), arms_fwd=(0.0, 1.0 + 0.7 * math.sin(ph)), lean=0.15 + 0.12 * math.sin(ph))
        for i, o in enumerate(S.mud):
            ph = (lt * 1.5 + i / 8) % 1.0
            o.location = (-3.5 + 3.6 * (i % 3), 2.0, ZB + 0.3 + 2.5 * math.sin(math.pi * ph))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": cais_holes(ZB + 0.6, ZB - 0.1), "k": 26.0, "kd": 70.0}}
    add(T.w(9, 4), b, a, "dig", look(sea(True), vignette=0.35))

    # 18-20 layers on top, it sinks through sand and clay, hits the rock
    def b(S):
        seabed(S, True, pit=(-CH, CH, 0, CH, ZB))
        caisson(S, True, ZB, layers=4)
        S.ws = [worker("wd%d" % i, (-3 + 3 * i, 3, ZB), rot=0.2, h=1.0) for i in range(3)]
        S.anchors.update(rock=(9, 0.3, ZB - 12))
    def a(S, u, lt, t):
        tl = (T.w(10, 2), T.w(10, 3) + 0.2, T.w(10, 4) + 0.1, T.w(10, 5))
        for k, o in enumerate(S.layers):
            g = K.bounce(K.seg(t, tl[k] - 0.15, tl[k] + 0.35))
            o.hide_render = g <= 0
            o.location.z = 8.5 + 3 * k + 25 * (1 - g)
        zc = ZB - 12 * K.ease(K.seg(t, T.w(10, 6), T.w(10, 13) + 0.1))
        if t > T.w(10, 13) + 0.1:
            zc = ZB - 12 + 0.25 * math.exp(-(t - T.w(10, 13)) * 9) * math.sin((t - T.w(10, 13)) * 40)
        S.cais.location.z = zc
        pit_floor(S, zc)
        for i, w in enumerate(S.ws):
            w.root.location.z = zc
            w.pose(t + i, arms=(0.3, 0.6), arms_fwd=(0, 1.2 + 0.6 * math.sin(t * 3 + i)), lean=0.2)
        K.cam_path(u, P((0, 2, -16), 52, 12, 8, 26), P((0, 2, -24), 46, 4, 4, 26))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": cais_holes(zc, zc - 0.1), "k": 26.0, "kd": 70.0}}
    add(T.l0(10), b, a, "sink", sea(True))

    # 21 fill the chamber with concrete
    def b(S):
        seabed(S, True, pit=(-CH, CH, 0, CH, ZB - 12), decor=False)
        caisson(S, True, ZB - 12, layers=4)
        S.fill = K.box("fill", (0, (0 + CH - 1.2) / 2, ZB - 12), (2 * CH - 2.4, CH - 1.2, 5.6), (0.42, 0.44, 0.52))
    def a(S, u, lt, t):
        zc = ZB - 12
        g = K.ease(K.seg(t, T.w(11, 1), T.w(11, 4)))
        S.fill.scale.z = max(0.001, g)
        S.fill.location.z = zc + 5.6 * g / 2
        K.cam_path(u, P((0, 2, zc + 7), 36, 12, 7, 28), P((0, 2, zc + 7), 31, 3, 9, 28))
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": cais_holes(zc, zc + 5.6 * g - 0.05), "k": 26.0, "kd": 70.0}}
    add(T.l0(11), b, a, "fill", sea(True))

    # 22 the pier grows; the bridge reaches it
    def b(S):
        seabed(S, False); shore(S); bridge(S, 4)
        S.col = K.box("ncol", (0, 0, 0), (3.2, 3.2, 1.0), "concrete", bevel=0.2)
        S.cap = K.box("ncap", (0, 0, 12.6), (5.5, 8, 1.4), "concrete", bevel=0.2)
        S.ndeck = K.box("ndeck", (0, 0, 14), (15, 7, 1.6), "concrete", bevel=0.15)
    def a(S, u, lt, t):
        g = K.ease(K.seg(u, 0.0, 0.6))
        top = ZB + (13.2 - ZB) * g
        S.col.scale.z = max(0.01, top - ZB)
        S.col.location.z = (ZB + top) / 2
        S.cap.hide_render = g < 0.98
        d = K.back_out(K.seg(u, 0.6, 0.9))
        S.ndeck.hide_render = d <= 0
        S.ndeck.location.x = -15 + 7.5 * d
        S.ndeck.scale.x = max(0.01, d)
        K.cam_path(u, P((0, 0, -8), 40, -40, 6, 28), P((-4, 0, 8), 56, -55, 18, 28))
    add(T.w(11, 4), b, a, "rise", sea(False))

    # 23 Brooklyn Bridge, 1870s
    def brooklyn(S, deck=True, tower_x=(-60, 60)):
        K.box("river_bed", (0, 0, -16), (600, 400, 8), "sand_d")
        for k, x in enumerate(tower_x):
            base = K.empty("tw%d" % k, (x, 0, 0))
            K.box("tw_base%d" % k, (0, 0, -6), (26, 14, 8), "stone_d", parent=base)
            for px in (-9, 0, 9):
                K.box("tw_p%d_%d" % (k, px), (px, 0, 30), (6 if px else 5, 12, 60), "stone", parent=base)
            K.box("tw_top%d" % k, (0, 0, 64), (26, 12.6, 10), "stone", parent=base)
            K.box("tw_cap%d" % k, (0, 0, 69.5), (27, 13.2, 1.5), "stone_d", parent=base)
            for px in (-4.5, 4.5):
                K.poly_prism("arch%d_%.0f" % (k, px), [(-1.5, 0), (1.5, 0), (1.5, 4), (0, 7), (-1.5, 4)], 12.4, "stone",
                             loc=(px, 0, 52), parent=base)
        if deck:
            K.box("bk_deck", (0, 0, 36), (400, 16, 2.2), "wood_d")
            for sd in (-7, 7):
                pts = []
                for i in range(41):
                    x = -60 + 120 * i / 40
                    z = 36 + 30 * ((x / 60) ** 2) + 2
                    pts.append((x, sd, z))
                K.join([K.cyl_between("cab%d_%d" % (sd, i), pts[i], pts[i + 1], 0.35, "ink", verts=6)
                        for i in range(40)], "cab%d" % sd)     # one object: no outline seams between segments
                for i in range(1, 40, 2):
                    K.cyl_between("sus%d_%d" % (sd, i), (pts[i][0], sd, 37), pts[i], 0.08, "ink", verts=4)
        rnd = random.Random(5)
        for i in range(40):
            x = rnd.uniform(-220, 220)
            y = rnd.uniform(70, 200) * (1 if i % 2 else -1)
            h = rnd.uniform(8, 26)
            K.box("ny%d" % i, (x, y, h / 2), (rnd.uniform(10, 18), rnd.uniform(10, 18), h), rnd.choice(["brick", "stone", "cream"]))
        for i, x in enumerate((-150, 120, 190)):
            K.cyl("spire%d" % i, (x, 90 + 10 * i, 30), 3, 60, "stone_d", r2=0.2, verts=4)

    def brook_look(**kw):
        d = {"bg": "sky", "sun": (0.4, -0.7, 0.4), "water": {"box": [-400, 400, -60, 60, -12, 0], "k": 30.0, "kd": 40.0}}
        d.update(kw)
        return d

    def b(S):
        brooklyn(S)
        S.anchors["yr"] = (0, 0, 80)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 40), 190, -35, 10, 28), P((-30, 0, 40), 150, -60, 14, 28))
    add(T.l0(12), b, a, "brooklyn", brook_look())

    # 24 ... something strange happened (dive to the caisson under the tower)
    def b(S):
        K.box("deck_wood", (0, 0, -0.5), (30, 20, 1), "wood")
        K.box("hatch_rim", (0, 0, -0.02), (3.4, 3.4, 0.1), "dark")
        S.lid = K.box("hatch_lid", (0, -1.6, 0.1), (3.2, 0.2, 3.2), "red", bevel=0.05)
        S.wk = worker("odd", (0, 0, -2.6), h=1.2, body="blue")
        K.box("tw_hint", (10, 8, 20), (10, 6, 40), "stone")
        S.anchors["odd"] = (0, 0, 3.4)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.0), 12, -12, 12, 30), P((0, 0, 1.4), 8.5, 4, 6, 30))
        S.lid.rotation_euler.x = -1.6 * K.back_out(K.seg(u, 0.0, 0.35))
        S.wk.root.location.z = -2.6 + 2.6 * K.back_out(K.seg(u, 0.15, 0.55))
        S.wk.pose(t, brow=-0.6, look=(0.8 * math.sin(t * 3), 0.2), mouth=0.2)
    add(T.w(12, 7), b, a, "strange", {"bg": "dusk", "sun": (0.4, -0.7, 0.3), "tint": ("2a1f4a", 0.18), "vignette": 0.45})

    # 25 men climb out happy
    def b(S):
        K.box("deck_wood", (0, 0, -0.5), (30, 20, 1), "wood")
        K.box("hatch", (0, 2, 0.4), (3, 3, 0.8), "red")
        S.ws = [worker("up%d" % i, (-3 + 3 * i, -1 + 0.5 * i, 0), rot=0.2 * (i - 1), h=1.2, body=["blue", "orange", "green"][i])
                for i in range(3)]
        K.box("tw_hint", (10, 8, 20), (10, 6, 40), "stone")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.5), 13, -8, 10, 30), P((0, 0, 1.5), 11, 6, 8, 30))
        for i, w in enumerate(S.ws):
            w.pose(t + i * 0.3, hop=0.25, arms=(2.4, 0.4 + 1.8 * (i % 2)), brow=0.5, mouth=0.5)
    add(T.l0(13), b, a, "happy", {"bg": "sky", "sun": (0.4, -0.7, 0.4)})

    # 26 ... then they bend with pain
    def b(S):
        K.box("deck_wood", (0, 0, -0.5), (30, 20, 1), "wood")
        S.ws = [worker("up%d" % i, (-3 + 3 * i, -1 + 0.5 * i, 0), rot=0.2 * (i - 1), h=1.2, body=["blue", "orange", "green"][i])
                for i in range(3)]
        for i in range(3):
            S.anchors["w%d" % i] = (-3 + 3 * i, -1 + 0.5 * i, 2.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.4), 11, 10, 8, 30), P((0, 0, 1.2), 9.5, -4, 6, 30))
        for i, w in enumerate(S.ws):
            g = K.ease(K.seg(u, 0.1 + 0.1 * i, 0.4 + 0.1 * i))
            w.pose(t, lean=0.55 * g, arms=(0.3, 0.3), arms_fwd=(1.2 * g, 1.2 * g), brow=-1.0 * g, mouth=0.3 * g,
                   sway=0.15 * g)
    add(T.w(13, 5), b, a, "pain", {"bg": "dusk", "sat": 0.85, "vignette": 0.4})

    # 27-28 nitrogen in the blood
    def vessel(S):
        K.shell("vessel", 4.0, 4.0, 60, 0.5, "blood", loc=(-30, 0, 0), rot=(0, math.pi / 2, 0), a0=0, a1=math.pi, seg=36)
        S.cells = []
        rnd = random.Random(3)
        for i in range(22):
            o = K.torus("rbc%d" % i, (0, 0, 0), 0.75, 0.35, "red", rot=(rnd.random() * 3, rnd.random() * 3, 0))
            S.cells.append((o, rnd.uniform(-28, 28), rnd.uniform(0.3, 3.2), rnd.uniform(-2.6, 2.6)))
        S.n2 = []
        for i in range(16):
            r = K.empty("n2_%d" % i, (0, 0, 0))
            K.sphere("na%d" % i, (-0.32, 0, 0), 0.4, "n2", parent=r)
            K.sphere("nb%d" % i, (0.32, 0, 0), 0.4, "n2", parent=r)
            S.n2.append((r, rnd.uniform(-28, 28), rnd.uniform(0.5, 3.0), rnd.uniform(-2.5, 2.5)))
        S.bub = [K.sphere("bb%d" % i, (0, 0, 0), 1.0, "white") for i in range(16)]

    def flow(S, lt, sp=6.0):
        for o, x, y, z in S.cells:
            o.location = ((x + sp * lt + 30) % 60 - 30, y, z)
        return

    def b(S):
        vessel(S)
        g = K.empty("gauge", (6, -9, 6), rot=(1.3, 0, 0.3))
        K.cyl("g_body", (0, 0, 0), 2.4, 0.6, "white", parent=g)
        K.torus("g_rim", (0, 0, 0.3), 2.4, 0.25, "dark", parent=g)
        S.needle = K.empty("needle", (0, 0, 0.4), g)
        K.box("ndl", (0, 1.0, 0), (0.18, 2.0, 0.1), "red", parent=S.needle)
        for i in range(16):
            S.bub[i].hide_render = True
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1, 0), 26, 0, 22, 30), P((2, 1, 0), 22, 8, 18, 30))
        flow(S, lt)
        S.needle.rotation_euler.z = -1.2 - 0.6 * K.ease(K.seg(u, 0, 0.3))
        for i, (r, x, y, z) in enumerate(S.n2):
            fade = K.ease(K.seg(t, T.w(14, 2) + 0.08 * i, T.w(14, 6)))
            r.location = ((x + 6 * lt + 30) % 60 - 30, y, z)
            s = max(0.05, 1 - 0.85 * fade)
            r.scale = (s, s, s)
    add(T.l0(14), b, a, "dissolve", {"bg": "grad:3b0a1a:12030a", "clouds": False, "vignette": 0.35})

    def b(S):
        vessel(S)
        for r, *_ in S.n2:
            r.hide_render = True
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1, 0), 22, 6, 18, 30), P((0, 1, 0), 18, -6, 16, 30))
        flow(S, lt, 4.0)
        for i, o in enumerate(S.bub):
            x, y, z = S.n2[i][1:]
            g = K.back_out(K.seg(t, T.w(14, 10) + 0.06 * i, T.w(14, 12) + 0.4 + 0.06 * i))
            o.location = ((x + 4 * lt + 30) % 60 - 30, y, z)
            s = max(0.01, 1.5 * g)
            o.scale = (s, s, s)
    add(T.w(14, 7), b, a, "bubbles", {"bg": "grad:3b0a1a:12030a", "clouds": False, "vignette": 0.35})

    # 29 the soda bottle
    def b(S):
        K.box("table", (0, 0, -0.5), (12, 8, 1), "wood")
        K.cyl("bottle", (0, 0, 2.2), 1.1, 4.4, "green", verts=24)
        K.cyl("neck", (0, 0, 5.0), 1.1, 1.4, "green", r2=0.45, verts=24)
        K.cyl("label", (0, 0, 2.2), 1.13, 1.6, "red", verts=24)
        S.capo = K.cyl("capb", (0, 0, 5.9), 0.5, 0.45, "red", verts=16)
        S.fz = [K.sphere("fz%d" % i, (0, 0, 0), 0.22 + 0.1 * (i % 3), "white") for i in range(40)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3.5), 12, 10, 8, 32), P((0, 0, 4.5), 14, -10, 14, 32))
        tp = T.w(14, 18)
        g = K.seg(t, tp, tp + 0.4)
        S.capo.location = (1.5 * g, 0, 5.9 + 4 * g)
        S.capo.rotation_euler = (2 * g, 4 * g, 0)
        rnd = random.Random(2)
        for i, o in enumerate(S.fz):
            ph = (t - tp) * rnd.uniform(1.0, 2.0) - rnd.uniform(0, 0.5)
            o.hide_render = ph < 0
            o.location = (rnd.uniform(-0.4, 0.4) + 2.5 * max(0, ph) * rnd.uniform(-0.8, 0.8), rnd.uniform(-0.4, 0.4),
                          6.1 + 6 * max(0.0, ph))
    add(T.w(14, 13), b, a, "soda", {"bg": "grad:d8f3ff:8fd3ff", "clouds": False})

    # 30-32 Roebling at his window, telescope; Emily carries the orders
    def room(S):
        K.box("floor", (0, 0, -0.1), (16, 12, 0.2), "wood_d")
        # wall with a window hole (x -3..3, z 2..7)
        K.box("wl", (-6, 4, 4.5), (6, 0.5, 9), "cream")
        K.box("wr", (6, 4, 4.5), (6, 0.5, 9), "cream")
        K.box("wb", (0, 4, 1), (6, 0.5, 2), "cream")
        K.box("wt", (0, 4, 8), (6, 0.5, 2), "cream")
        K.box("frame", (0, 3.8, 4.5), (6.2, 0.2, 0.3), "wood")
        K.box("frame2", (0, 3.8, 2.1), (6.2, 0.3, 0.3), "wood")
        K.box("chair", (0.8, 0.5, 1.0), (2.4, 2.2, 0.3), "wood")
        K.box("chairb", (0.8, -0.6, 2.2), (2.4, 0.3, 2.6), "wood")
        r = K.empty("scope", (-0.6, 1.8, 3.2), rot=(0.05, 0, 0.15))
        K.cyl("tube", (0, 1.0, 0), 0.25, 2.6, "gold", parent=r, rot=(math.pi / 2, 0, 0))
        for sd in (-0.5, 0.5):
            K.cyl_between("leg%.1f" % sd, (-0.6 + sd, 1.6, 0), (-0.6, 1.8, 3.1), 0.06, "wood_d")
        S.rw = K.Bean("roebling", (0.8, 0.4, 1.1), body="navy", hat=None, hair="black", h=1.25, rot=math.pi + 0.2)
        K.box("blanket", (0.8, 0.2, 1.4), (2.0, 1.4, 1.0), "red", bevel=0.2)

    def b(S):
        room(S)
        brooklyn_far = K.empty("far", (0, 120, -20))
        for k, x in enumerate((-25, 25)):
            K.box("ftw%d" % k, (x, 120, 10), (6, 4, 40), "stone")
        K.box("fdeck", (0, 120, 8), (120, 4, 1), "wood_d")
    def a(S, u, lt, t):
        K.cam_path(u, P((0.5, 1, 3), 8, 160, 10, 30), P((0.5, 1, 3.2), 7, 190, 14, 30))
        S.rw.pose(t, brow=-0.4, arms=(0.2, 0.2), look=(0, 0.3))
    add(T.l0(15), b, a, "window", {"bg": "sky", "sun": (0.2, 0.8, 0.5), "sat": 0.9})

    def b(S):
        brooklyn(S)
        S.ws = [worker("bw%d" % i, (-60 + 4 * i, -10, 36), h=1.4) for i in range(3)]
    def a(S, u, lt, t):
        K.cam_path(u, P((-50, 0, 45), 140, 180, 4, 70), P((-55, 0, 45), 130, 182, 4, 85))
    add(T.w(15, 6), b, a, "scope_view", brook_look(vignette=0.0))

    def b(S):
        K.box("site", (0, 0, -0.5), (40, 30, 1), "wood")
        K.box("stack", (6, 6, 1.5), (6, 3, 3), "stone")
        S.em = K.Bean("emily", (-8, -2, 0), body="purple", hat="bonnet", h=1.25, dress=True, rot=-math.pi / 2)
        S.roll = K.cyl("roll", (0, -0.3, -0.5), 0.12, 1.0, "white", parent=S.em.arms[1], rot=(0, math.pi / 2, 0))
        S.wk = worker("site_w", (3, -1, 0), rot=math.pi / 2 + 0.3, h=1.2)
        S.anchors["em"] = S.em.head
    def a(S, u, lt, t):
        K.cam_path(u, P((-2, -1, 1.6), 14, -10, 10, 30), P((0, -1, 1.6), 11, 8, 8, 30))
        x = -4.5 + 6 * K.ease(K.seg(u, 0.0, 0.6))
        S.em.root.location.x = x
        walking = u < 0.6
        S.em.pose(t, hop=0.12 if walking else 0.0, arms=(0.3, 0.3 if walking else 1.2), arms_fwd=(0, 1.2 if not walking else 0.4),
                  brow=0.2, talk=0.0 if walking else 0.5)
        S.wk.pose(t, brow=0.3, lean=-0.1 + (0.25 * abs(math.sin(t * 5)) if u > 0.65 else 0))
    add(T.w(15, 11), b, a, "emily", {"bg": "sky", "sun": (0.4, -0.6, 0.5)})

    # 33 today: slow climb
    def b(S):
        seabed(S, True, pit=(-CH, CH, 0, CH, ZB), decor=False); caisson(S, True, ZB, top=2.5)
        S.ws = [worker("sl%d" % i, (0, 0.75, 0), rot=math.pi, h=0.9) for i in range(2)]
        S.anchors["clk"] = (6, 0.5, -6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0.5, -6), 24, 30, 6, 30), P((0, 0.5, -5), 22, 18, 6, 30))
        for i, w in enumerate(S.ws):
            z = ZB + 7.5 + 13 * K.ease(K.seg(u, 0.0, 1.0)) * 0.5 - 2.4 * i
            w.root.location.z = z
            w.pose(t * 0.4 + i, arms=(2.7, 2.7), arms_fwd=(0.25 * math.sin(t * 2), -0.25 * math.sin(t * 2)), brow=0.2)
        return {"water": {"box": [-90, 90, 0, 160, ZB - 40, ZS], "holes": cais_holes(ZB, ZB - 0.1), "k": 26.0, "kd": 70.0}}
    add(T.l0(16), b, a, "slow", look(sea(True)))

    # 34 finale: the finished bridge, sunset, cars
    def b(S):
        seabed(S, False); shore(S); bridge(S, x_to=75, skip_site=False)
        K.box("far_land", (130, 40, -8), (120, 400, 24), "sand")
        S.cars = [K.box("car%d" % i, (0, (-1.6 if i % 2 else 1.6), 15.5), (3.2, 1.6, 1.3), ["red", "yellow", "blue", "white"][i % 4], bevel=0.25)
                  for i in range(8)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 10), 70, -160, 14, 28), P((10, 0, 12), 60, -120, 20, 28))
        for i, c in enumerate(S.cars):
            d = 1 if i % 2 else -1
            c.location.x = ((i * 19 + d * 14 * t) % 140) - 65
    add(T.l0(17), b, a, "finale", sea(False, bg="sunset", sun=(-0.6, 0.5, 0.12)))

    # 35 tease: tomorrow's riddle (camels in the desert)
    def b(S):
        K.box("dune", (0, 20, -1), (400, 200, 2), "sand")
        for i in range(5):
            K.sphere("dn%d" % i, (-60 + 30 * i, 60, -6), 18, "sand_d", scale=(2.2, 1, 0.5))
        S.cm = [K.Camel("cm%d" % i, (-14 + 3.6 * i, 12, 0), rot=-math.pi / 2, s=0.8) for i in range(9)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 12, 2), 30, -5, 4, 30), P((2, 12, 2.5), 26, 5, 6, 30))
        for i, c in enumerate(S.cm):
            c.walk(t + i * 0.2)
            c.root.location.x = -14 + 3.6 * i + 1.2 * lt
    add(T.w(17, 6), b, a, "tease", {"bg": "sunset", "sun": (0.0, 0.9, 0.1), "sat": 1.05})
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    add(type="text", t0=0.0, t1=T.w(0, 6), text="عمود في قاع البحر؟!", x=0.5, y=0.15, size=125, fill=(255, 221, 51))
    add(type="ruler", t0=T.w(0, 6) + 0.1, t1=T.l0(1), top="top", bot="bot", text="20 م", ticks=4, tdx=-150)
    add(type="emoji", t0=T.w(1, 5), t1=T.l1(1), code="274c", x=0.78, y=0.25, size=170)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3), text="حفرة جافة!", x=0.5, y=0.2, size=95, bg=(120, 230, 120), rot=-4)
    add(type="ruler", t0=T.w(4, 1), t1=T.w(4, 6), top="top", bot="bot", text="أعمق", ticks=6, tdx=-150)
    add(type="text", t0=T.w(4, 8), t1=T.l1(4), anchor="w0", dx=130, text="10 طن", size=105, fill=(255, 221, 51))
    add(type="text", t0=T.w(4, 13), t1=T.l1(4), anchor="w1", dx=130, text="10 طن", size=105, fill=(255, 221, 51))
    add(type="card", t0=T.w(4, 16), t1=T.l1(4), text="على كل متر مربع", x=0.5, y=0.17, size=80, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(5, 5), t1=T.l1(5), code="1f631", x=0.75, y=0.22, size=190)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6), code="1f4a1", x=0.5, y=0.15, size=190)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7), text="هواء محبوس", anchor="air", dy=0, size=80, bg=(255, 255, 255))
    add(type="emoji", t0=T.w(8, 5), t1=T.l1(8), code="1f4a8", x=0.2, y=0.22, size=150)
    add(type="emoji", t0=T.w(10, 13), t1=T.l1(10) + 0.3, code="1f4a5", x=0.5, y=0.62, size=200)
    add(type="emoji", t0=T.w(11, 4), t1=T.l1(11), code="2705", x=0.82, y=0.15, size=150)
    add(type="card", t0=T.w(12, 3), t1=T.w(12, 7), text="نيويورك 1870", x=0.5, y=0.14, size=85, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(12, 9), t1=T.l1(12) + 0.15, code="2753", anchor="odd", dy=-40, size=170, rot=10)
    add(type="emoji", t0=T.w(13, 4), t1=T.w(13, 5), code="1f44d", x=0.82, y=0.2, size=150)
    for i in range(3):
        add(type="emoji", t0=T.w(13, 7) + 0.1 * i, t1=T.l1(13), code="1f4a2", anchor="w%d" % i, dy=-60, size=110)
    add(type="card", t0=T.w(14, 3), t1=T.w(14, 7), text="ضغط عالٍ", x=0.5, y=0.13, size=85, bg=(255, 120, 90))
    add(type="card", t0=T.w(14, 7), t1=T.w(14, 13), text="صعود سريع", x=0.5, y=0.13, size=85, bg=(120, 200, 255))
    add(type="scope", t0=T.w(15, 6), t1=T.w(15, 11), r=0.47, y=0.42)
    add(type="card", t0=T.w(15, 12), t1=T.l1(15), text="إيميلي روبلينغ", anchor="em", dy=-230, size=80, bg=(225, 190, 255))
    add(type="emoji", t0=T.w(16, 3), t1=T.l1(16), code="23f1", anchor="clk", size=170)
    add(type="emoji", t0=T.w(17, 6), t1=T.l1(17) + 0.6, code="2753", x=0.5, y=0.2, size=260, rot=8)
    return [o for o in O if o]


def sfx(T):
    """sound cues (sfx.py names) on top of the automatic whoosh at each cut."""
    S = [("splash", T.w(1, 1) + 0.3), ("rumble", T.w(1, 5))]
    S += [("clang", T.l0(2) + 0.25 + 0.18 * k) for k in range(8)]
    S += [("pump", T.w(2, 9)), ("ding", T.w(3, 2)), ("thud", T.w(4, 8) + 0.3), ("thud", T.w(4, 13) + 0.3),
          ("leak", T.l0(5)), ("boing", T.w(5, 5)), ("pop", T.l0(6) + 0.3), ("splash", T.w(7, 3) + 0.3),
          ("bubble", T.w(7, 6)), ("air", T.w(8, 5)), ("dig", T.w(9, 4)), ("dig", T.w(9, 4) + 0.6),
          ("thud", T.w(10, 2)), ("thud", T.w(10, 3) + 0.2), ("thud", T.w(10, 4) + 0.1), ("thud", T.w(10, 5)),
          ("rumble", T.w(10, 6)), ("boom", T.w(10, 13) + 0.1), ("pour", T.w(11, 1)), ("ding", T.w(11, 4) + 0.6),
          ("sting", T.w(12, 7)), ("groan", T.w(13, 7)), ("fizz", T.w(14, 10)), ("pop", T.w(14, 18)),
          ("fizz", T.w(14, 18) + 0.05), ("tick", T.l0(16)), ("ding", T.w(17, 1)), ("riser", T.w(17, 6))]
    S += [("riser", T.l0(6) - 2.6, -4), ("riser", T.l0(16) - 2.6, -4)]   # into the music returns
    return S


def music_cues(T):
    """one bright track for the whole episode (time, track, start, dB)."""
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track, shaped: muffled while the problem grows (pressure, leaks), a dead stop, then full on «الحل الذكي»;
    muffled again from «لكن حدث ما لم يتوقعه أحد» through the bends; stop, then full + lifted for the fix."""
    return [("muffle", T.w(4, 0), T.l0(6) - 0.7), ("cut", T.l0(6) - 0.7, T.l0(6)),
            ("muffle", T.w(12, 7), T.l0(16) - 0.7), ("cut", T.l0(16) - 0.7, T.l0(16)),
            ("lift", T.l0(16), T.dur)]
