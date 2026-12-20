"""Shared scene helpers for FS-H033..H039 / Q033..Q038 (wind turbine, port, fridge, island, balloon, aqueduct,
cable car, puzzles). Built only from kit3d primitives plus loft() meshes; one solid = one object."""
import math

try:
    import bpy
    import kit3d as K
    import props  # noqa: F401  (registers the extra palette: grass, water, ...)
except ImportError:      # post.py imports episode files outside Blender
    bpy = K = None


# ---------------------------------------------------------------- generic meshes
def loft(name, sections, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), cap=True, closed=True, smooth=False):
    """skin a list of sections (each a list of n 3D points); caps the two ends."""
    n = len(sections[0])
    verts = [p for sec in sections for p in sec]
    faces = []
    for i in range(len(sections) - 1):
        a, b = i * n, (i + 1) * n
        rng = n if closed else n - 1
        for j in range(rng):
            k = (j + 1) % n
            faces.append((a + j, a + k, b + k, b + j))
    if cap and closed:
        faces.append(tuple(range(n))[::-1])
        last = (len(sections) - 1) * n
        faces.append(tuple(range(last, last + n)))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    return K._obj(name, me, m, loc, rot, parent, smooth=smooth)


def mesh(name, verts, faces, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    return K._obj(name, me, m, loc, rot, parent)


def airfoil(n=14, thick=0.20, camber=0.05):
    """closed 2D outline (x from 0 = leading edge to 1 = trailing edge, y up), counter-clockwise."""
    up, lo = [], []
    for i in range(n + 1):
        b = math.pi * i / n
        x = 0.5 * (1 - math.cos(b))
        t = 5 * thick * (0.2969 * math.sqrt(x) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4)
        c = camber * 4 * x * (1 - x)
        up.append((x, c + t))
        lo.append((x, c - t))
    pts = up[::-1] + lo[1:-1]
    return pts


# ---------------------------------------------------------------- wind turbine
def blade(name, length, root_chord, tip_chord, twist_deg, m="white", parent=None, n=10):
    """blade along +z from its root; chord in the x-y plane, twist decreasing toward the tip."""
    foil = airfoil()
    secs = []
    for i in range(n + 1):
        s = i / n
        z = length * s
        if s < 0.08:
            c = root_chord * 0.55
            th = 0.35
        else:
            c = root_chord + (tip_chord - root_chord) * ((s - 0.08) / 0.92) ** 0.8
            th = 0.20
        tw = math.radians(twist_deg * (1 - s) ** 1.5)
        sec = []
        for x, y in foil:
            xx = (x - 0.3) * c
            yy = y * c * (th / 0.20 if s < 0.08 else 1.0)
            if s < 0.08:      # round root
                a = math.atan2(yy, xx)
                rr = 0.5 * c * 0.6
                xx, yy = rr * math.cos(a) * 1.0, rr * math.sin(a)
            sec.append((xx * math.cos(tw) - yy * math.sin(tw), xx * math.sin(tw) + yy * math.cos(tw), z))
        secs.append(sec)
    return loft(name, secs, m, parent=parent)


class Turbine:
    """tower on +z; rotor in the x-z plane facing -y (toward the default camera); hub turns about y."""

    def __init__(self, name, loc=(0, 0, 0), s=1.0, sea=False, blade_col="white", stripe=True, twist=14):
        self.s = s
        self.root = K.empty(name, loc, scale=s)
        H = 9.0
        self.H = H
        K.cyl(name + "_tower", (0, 0, H / 2), 0.28, H, "white", parent=self.root, r2=0.17, verts=24)
        if sea:
            K.cyl(name + "_base", (0, 0, 0.3), 0.42, 1.2, "yellow", parent=self.root, verts=24)
        self.yaw = K.empty(name + "_yaw", (0, 0, H), parent=self.root)
        nac = [K.box(name + "_nac", (0, 0.55, 0.15), (0.7, 1.9, 0.62), "white", parent=self.yaw, bevel=0.08)]
        K.join(nac, name + "_nacelle")
        self.hub = K.empty(name + "_hub", (0, -0.5, 0.15), parent=self.yaw)
        K.sphere(name + "_nose", (0, -0.15, 0), 0.34, "white", parent=self.hub, scale=(1, 1.3, 1), seg=20, rings=12)
        self.pitch = []
        for k in range(3):
            arm = K.empty(name + "_arm%d" % k, (0, 0, 0), parent=self.hub, rot=(0, 2 * math.pi * k / 3, 0))
            p = K.empty(name + "_pitch%d" % k, (0, 0, 0.25), parent=arm)
            b = blade(name + "_bl%d" % k, 6.2, 0.75, 0.22, twist, blade_col, parent=p)
            # chord along x = in the rotor plane, wind along +y
            if stripe:
                K.box(name + "_tip%d" % k, (0, 0, 6.0), (0.24, 0.1, 0.35), "red", parent=p)
            self.pitch.append(p)
        self.twist = twist

    def chord_mark(self, k, s, m="pink"):
        """thin bar along the chord of blade k at span fraction s (shows the twist)."""
        c = 0.75 + (0.22 - 0.75) * ((s - 0.08) / 0.92) ** 0.8
        tw = math.radians(self.twist * (1 - s) ** 1.5)
        return K.box(self.root.name + "_cm%d_%d" % (k, int(100 * s)), (0.0, 0, 0.25 + 6.2 * s), (c + 0.5, 0.07, 0.07), m,
                     rot=(0, 0, tw), parent=self.pitch[k])

    def spin(self, angle):
        self.hub.rotation_euler = (0, angle, 0)

    def feather(self, u):
        for p in self.pitch:
            p.rotation_euler = (0, 0, u * math.pi / 2)

    def face(self, yaw):
        self.yaw.rotation_euler = (0, 0, yaw)


def wind_streaks(name, n=10, x=(-6, 6), z=(2, 12), y0=-8, length=2.2, m="white", seed=3):
    """thin streaks that drift along +y (wind toward the rotor); move with place_streaks()."""
    import random
    rnd = random.Random(seed)
    out = []
    for k in range(n):
        o = K.box("%s%d" % (name, k), (0, 0, 0), (0.06, length, 0.06), m)
        out.append((o, rnd.uniform(*x), rnd.uniform(*z), rnd.random()))
    return out


def place_streaks(st, t, speed=6.0, y0=-10.0, span=16.0, rot=0.0):
    for o, x, z, ph in st:
        y = y0 + ((t * speed / span + ph) % 1.0) * span
        c, s = math.cos(rot), math.sin(rot)
        o.location = (x * c - y * s, x * s + y * c, z)
        o.rotation_euler = (0, 0, rot)


def airliner(name, loc=(0, 0, 0), s=1.0, rot=0.0, col="white"):
    """simple jet airliner along +x, wings along y."""
    g = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    parts = [K.cyl(name + "_f", (0, 0, 0), 0.5, 7.0, col, rot=(0, math.pi / 2, 0), parent=g, verts=20),
             K.sphere(name + "_n", (3.5, 0, 0), 0.5, col, parent=g, scale=(1.4, 1, 1), seg=16, rings=10),
             K.cyl(name + "_t", (-3.9, 0, 0.1), 0.5, 1.2, col, rot=(0, math.pi / 2, 0), parent=g, r2=0.12, verts=16)]
    K.join(parts, name + "_body")
    wing = [(0.9, -0.0), (-0.6, -0.0), (-1.9, -3.9), (-1.2, -3.9)]
    K.poly_prism(name + "_wl", [(x, z) for x, z in wing], 0.12, col, parent=g, rot=(math.pi / 2, 0, 0))
    K.poly_prism(name + "_wr", [(x, -z) for x, z in wing][::-1], 0.12, col, parent=g, rot=(math.pi / 2, 0, 0))
    K.poly_prism(name + "_fin", [(-3.1, 0.3), (-4.4, 0.3), (-4.6, 1.9), (-4.0, 1.9)], 0.1, "blue", parent=g)
    for sd in (-1, 1):
        K.cyl(name + "_eng%d" % sd, (0.2, sd * 1.5, -0.45), 0.25, 0.9, "grey", rot=(0, math.pi / 2, 0), parent=g,
              verts=16)
    return g


# ---------------------------------------------------------------- number tiles (teasers/puzzles)
def tiles(name, nx, ny, size=0.9, gap=0.1, m="cream", hi=None, hi_m="yellow", loc=(0, 0, 0)):
    """flat tiles in the x-z plane facing -y; hi = set of (ix, iy) drawn in hi_m. Row iy=0 at the top."""
    out = {}
    for iy in range(ny):
        for ix in range(nx):
            mm = hi_m if hi and (ix, iy) in hi else m
            x = (ix - (nx - 1) / 2) * (size + gap)
            z = ((ny - 1) / 2 - iy) * (size + gap)
            out[(ix, iy)] = K.box("%s_%d_%d" % (name, ix, iy), (loc[0] + x, loc[1], loc[2] + z), (size, 0.12, size), mm,
                                  bevel=0.04)
    return out


# ---------------------------------------------------------------- 3D digits (Latin digits / symbols only)
def text3d(name, s, loc, size, m="ink", rot=(math.pi / 2, 0, 0), parent=None, extrude=0.03, align="CENTER"):
    """flat text facing -y (default rot stands it up in the x-z plane). Digits and + - = only (no Arabic shaping)."""
    cu = bpy.data.curves.new(name, type="FONT")
    cu.body = s
    cu.size = size
    cu.extrude = extrude
    cu.align_x = align
    cu.align_y = "CENTER"
    o = bpy.data.objects.new(name, cu)
    o.location = loc
    o.rotation_euler = rot
    o.data.materials.append(K.mat(m))
    return K.link(o, parent)


# ---------------------------------------------------------------- containers and ships
CONT_COLS = ["red", "blue", "orange", "green", "teal", "yellow", "purple", "grey"]


def container(name, loc, m="red", L=2.4, rot=0.0, parent=None, corners=False):
    """40-ft style box (L x 0.8 x 0.85 units) with ribs; corner castings in dark."""
    W, H = 0.8, 0.86
    g = K.empty(name, loc, parent=parent, rot=(0, 0, rot))
    parts = [K.box(name + "_b", (0, 0, H / 2), (L, W, H), m, parent=g)]
    n = int(L / 0.2)
    for k in range(1, n):
        x = -L / 2 + k * L / n
        parts.append(K.box(name + "_r%d" % k, (x, -W / 2 - 0.01, H / 2), (0.05, 0.03, H * 0.9), m, parent=g))
    K.join(parts, name + "_box")
    if not corners:
        return g
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (0, 1):
                K.box("%s_c%d%d%d" % (name, sx, sy, sz), (sx * (L / 2 - 0.06), sy * (W / 2 - 0.06), sz * (H - 0.1) + 0.05),
                      (0.14, 0.14, 0.12), "dark", parent=g)
    return g


def hull(name, L=24.0, B=4.4, D=2.2, m="navy", loc=(0, 0, 0), parent=None, deck="red"):
    """ship hull along x (bow at +x), deck at z = 0."""
    secs = []
    for i in range(13):
        s = i / 12
        x = -L / 2 + L * s
        bow = max(0.0, (s - 0.82) / 0.18)
        w = B / 2 * (1 - 0.85 * bow ** 1.6)
        stern = max(0.0, (0.06 - s) / 0.06)
        w *= (1 - 0.15 * stern)
        bot = -D + 0.9 * bow
        secs.append([(x, -w, 0.0), (x, -w * 0.92, bot * 0.55), (x, -w * 0.6, bot), (x, w * 0.6, bot),
                     (x, w * 0.92, bot * 0.55), (x, w, 0.0)])
    o = loft(name, secs, m, parent=parent, loc=loc)
    return o


def container_ship(name, loc=(0, 0, 0), s=1.0, rows=7, tiers=3, seed=1):
    import random
    rnd = random.Random(seed)
    g = K.empty(name, loc, scale=s)
    hull(name + "_hull", parent=g)
    K.box(name + "_bridge", (-9.6, 0, 1.6), (1.6, 3.6, 3.2), "white", parent=g)
    K.box(name + "_win", (-8.78, 0, 2.7), (0.05, 3.2, 0.4), "glassb", parent=g)
    K.box(name + "_funnel", (-10.6, 0, 3.4), (0.9, 1.0, 1.4), "red", parent=g)
    boxes = []
    for r in range(rows):
        for c in range(4):
            for h in range(tiers - (1 if c in (0, 3) and r % 3 == 0 else 0)):
                boxes.append(container("%s_k%d_%d_%d" % (name, r, c, h), (-6.2 + 2.55 * r, -1.35 + 0.9 * c, 0.88 * h),
                                       rnd.choice(CONT_COLS), parent=g))
    return g, boxes
