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
                cx, cy, cz = sx * (L / 2 - 0.06), sy * (W / 2 - 0.06), sz * (H - 0.1) + 0.05
                K.box("%s_c%d%d%d" % (name, sx, sy, sz), (cx, cy, cz), (0.15, 0.15, 0.12), "grey", parent=g)
                K.box("%s_o%d%d%d" % (name, sx, sy, sz), (cx, cy - sy * 0.0, cz + (0.061 if sz else -0.061)),
                      (0.09, 0.05, 0.004), "ink", parent=g)
                K.box("%s_s%d%d%d" % (name, sx, sy, sz), (cx, cy + sy * 0.076, cz), (0.07, 0.004, 0.05), "ink", parent=g)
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


class Crane:
    """ship-to-shore gantry crane: legs on the quay (y = qy), boom along -y over the water at height zb.
    move(yt, h, turn) places the trolley at y = yt and the spreader bottom at height h; turn 0..1 twists the locks."""

    def __init__(self, name, x=0.0, qy=6.0, zb=14.0, col="red"):
        self.zb = zb
        self.x = x
        g = K.empty(name, (x, 0, 0))
        legs = []
        for sx in (-1, 1):
            for yy in (qy - 2.0, qy + 2.0):
                legs.append(K.box("%s_leg%d%d" % (name, sx, int(yy)), (sx * 1.9, yy, zb / 2), (0.35, 0.35, zb), col, parent=g))
            legs.append(K.box("%s_tie%d" % (name, sx), (sx * 1.9, qy, zb * 0.45), (0.25, 4.0, 0.25), col, parent=g))
        for sx in (-1, 1):
            legs.append(K.box("%s_boom%d" % (name, sx), (sx * 1.2, qy - 7.0, zb + 0.3), (0.3, 24.0, 0.5), col, parent=g))
        legs.append(K.box(name + "_cab", (0, qy, zb + 1.2), (2.8, 3.0, 1.5), "white", parent=g))
        legs.append(K.box(name + "_apex", (0, qy - 2.0, zb + 3.2), (2.6, 0.3, 0.3), col, parent=g))
        K.join(legs, name + "_frame")
        for sx in (-1, 1):
            K.cyl_between("%s_stay%d" % (name, sx), (x + sx * 1.2, qy - 2.0, zb + 3.2), (x + sx * 1.2, qy - 17.0, zb + 0.5), 0.05,
                          "ink")
        self.trolley = K.box(name + "_trolley", (x, 0, zb - 0.1), (2.2, 1.6, 0.5), "dark")
        self.spr = K.empty(name + "_spr", (x, 0, 2))
        K.box(name + "_sframe", (0, 0, 0.18), (2.5, 0.85, 0.2), "yellow", parent=self.spr)
        K.box(name + "_sbeam", (0, 0, 0.38), (0.6, 0.85, 0.25), "yellow", parent=self.spr)
        self.locks = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                lk = K.empty("%s_lk%d%d" % (name, sx, sy), (sx * 1.14, sy * 0.34, 0.06), parent=self.spr)
                K.cyl(lk.name + "_c", (0, 0, -0.05), 0.07, 0.16, "red", parent=lk, r2=0.03, verts=8)
                K.box(lk.name + "_t", (0, 0, -0.1), (0.16, 0.06, 0.05), "red", parent=lk)
                K.box(lk.name + "_flag", (0, 0, 0.36), (0.34, 0.08, 0.08), "red", parent=lk)
                self.locks.append(lk)
        self.cables = [K.box("%s_cb%d" % (name, k), (0, 0, 0), (0.04, 0.04, 1.0), "ink") for k in range(4)]

    def move(self, yt, h, turn=0.0):
        self.trolley.location = (self.x, yt, self.zb - 0.1)
        self.spr.location = (self.x, yt, h)
        for lk in self.locks:
            lk.rotation_euler = (0, 0, turn * math.pi / 2)
        L = self.zb - 0.4 - (h + 0.5)
        for k, c in enumerate(self.cables):
            sx, sy = (-1, 1)[k % 2], (-1, 1)[k // 2]
            c.location = (self.x + 0.8 * sx, yt + 0.3 * sy, h + 0.5 + L / 2)
            c.scale = (1, 1, max(L, 0.01))


def balance(name, loc=(0, 0, 0), s=1.0):
    """two-pan balance; tilt(a) rotates the beam (a > 0: right pan down)."""
    g = K.empty(name, loc, scale=s)
    K.cyl(name + "_base", (0, 0, 0.1), 1.0, 0.2, "wood_d", parent=g, verts=32)
    K.cyl(name + "_post", (0, 0, 1.6), 0.12, 3.0, "gold", parent=g, verts=16)
    beam = K.empty(name + "_beam", (0, 0, 3.1), parent=g)
    K.box(name + "_bar", (0, 0, 0), (4.6, 0.16, 0.16), "gold", parent=beam)
    K.sphere(name + "_pin", (0, -0.12, 0), 0.16, "red", parent=g, seg=12, rings=8)
    pans = []
    for sx in (-1, 1):
        hang = K.empty("%s_h%d" % (name, sx), (sx * 2.2, 0, 0), parent=beam)
        pan = K.empty("%s_pan%d" % (name, sx), (0, 0, -1.6), parent=hang)
        K.cyl("%s_dish%d" % (name, sx), (0, 0, 0), 1.0, 0.12, "gold", parent=pan, r2=0.8, verts=32)
        for k in range(3):
            a = 2 * math.pi * k / 3
            K.cyl_between("%s_str%d%d" % (name, sx, k), (0, 0, 0), (0.85 * math.cos(a), 0.85 * math.sin(a), -1.55), 0.02,
                          "ink", parent=hang)
        pans.append((hang, pan))
    return g, beam, pans


def tilt(beam, pans, a):
    beam.rotation_euler = (0, a, 0)
    for hang, pan in pans:
        hang.rotation_euler = (0, -a, 0)


def brick(name, loc=(0, 0, 0), half=False, parent=None, m="brick"):
    L = 0.75 if half else 1.5
    g = K.empty(name, loc, parent=parent)
    parts = [K.box(name + "_b", (0, 0, 0.25), (L, 0.72, 0.5), m, parent=g, bevel=0.03)]
    for k in range(2 if not half else 1):
        parts.append(K.cyl(name + "_h%d" % k, ((k - 0.5) * 0.7 if not half else 0, 0, 0.51), 0.14, 0.03, "clay",
                           parent=g, verts=16))
    return g


def weight(name, loc=(0, 0, 0), parent=None, label="1", s=1.0, m="grey"):
    """cast-iron weight (bell shape with a knob) and its number on the front."""
    g = K.empty(name, loc, parent=parent, scale=s)
    parts = [K.cyl(name + "_body", (0, 0, 0.3), 0.42, 0.6, m, parent=g, r2=0.32, verts=32),
             K.cyl(name + "_neck", (0, 0, 0.66), 0.12, 0.14, m, parent=g, verts=16),
             K.sphere(name + "_knob", (0, 0, 0.8), 0.17, m, parent=g, seg=16, rings=10)]
    K.join(parts, name + "_w")
    if label:
        text3d(name + "_lbl", label, (0, -0.39, 0.3), 0.38, "ink", parent=g, rot=(math.pi / 2 - 0.16, 0, 0))
    return g


def fridge(name, loc=(0, 0, 0), s=1.0, open_u=0.0, parent=None):
    """kitchen fridge facing -y; returns (root, door pivot)."""
    g = K.empty(name, loc, parent=parent, scale=s)
    K.box(name + "_body", (0, 0.05, 1.8), (1.6, 1.4, 3.6), "white", parent=g, bevel=0.08)
    K.box(name + "_in", (0, -0.675, 2.4), (1.35, 0.03, 2.2), "n2", parent=g)
    door = K.empty(name + "_hinge", (0.8, -0.66, 0), parent=g)
    K.box(name + "_door", (-0.8, -0.05, 2.35), (1.6, 0.12, 2.45), "white", parent=door, bevel=0.05)
    K.box(name + "_handle", (-1.45, -0.16, 2.3), (0.08, 0.1, 0.9), "grey", parent=door)
    K.box(name + "_low", (0, -0.7, 0.55), (1.6, 0.12, 1.0), "white", parent=g, bevel=0.05)
    K.box(name + "_lowh", (-0.6, -0.8, 0.85), (0.5, 0.08, 0.08), "grey", parent=g)
    door.rotation_euler = (0, 0, -1.9 * open_u)
    return g, door


def palm_island(name, s=1.0, grow=1.0, fronds=16, crescent=True, loc=(0, 0, 0)):
    """Palm-shaped sand island seen from above (trunk along +y, fronds fanning out, crescent breakwater around).
    grow 0..1 raises the sand from below the water (z offset)."""
    g = K.empty(name, loc, scale=s)
    zt = -0.5 * (1 - grow)
    parts = [K.box(name + "_trunk", (0, -3.5, zt), (1.6, 9.0, 0.4), "sand", parent=g)]
    parts.append(K.cyl(name + "_crown", (0, 1.0, zt), 1.6, 0.4, "sand", parent=g, verts=28))
    out = []
    for k in range(fronds):
        a = math.pi * (k + 0.5) / fronds - math.pi / 2       # -90..90 deg around +y
        L = 7.5 - 2.2 * abs(a) / (math.pi / 2)
        cx, cy = math.sin(a) * (1.6 + L / 2), 1.0 + math.cos(a) * (1.6 + L / 2)
        out.append(K.box("%s_f%d" % (name, k), (cx, cy, zt), (0.45, L, 0.4), "sand", rot=(0, 0, -a), parent=g))
    K.join(parts + out, name + "_sand")
    if crescent:
        cr = []
        for k in range(36):
            a = -math.pi * 0.62 + 1.24 * math.pi * k / 35
            r = 11.5
            cr.append(K.box("%s_c%d" % (name, k), (math.sin(a) * r, 1.5 + math.cos(a) * r, -0.5 * (1 - grow)),
                            (0.6, 2.1, 0.5), "rock", rot=(0, 0, -a), parent=g))
        K.join(cr, name + "_crescent")
    return g


# ---------------------------------------------------------------- rings, ball, balloon
def tube_arc(name, R, r, a0, a1, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), n=None, rs=8):
    """a round tube along a circle of radius R (in the x-z plane, angle from +x toward +z), from a0 to a1 (rad)."""
    n = n or max(4, int(abs(a1 - a0) / 0.05))
    secs = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        c = (R * math.cos(a), 0.0, R * math.sin(a))
        nx, nz = math.cos(a), math.sin(a)
        secs.append([(c[0] + r * math.cos(b) * nx, r * math.sin(b), c[2] + r * math.cos(b) * nz)
                     for b in [2 * math.pi * j / rs for j in range(rs)]])
    return loft(name, secs, m, parent=parent, loc=loc, rot=rot, smooth=True)


def football(name, loc=(0, 0, 0), r=1.2, parent=None):
    g = K.empty(name, loc, parent=parent)
    K.sphere(name + "_b", (0, 0, 0), r, "white", parent=g, seg=32, rings=16)
    ph = (1 + 5 ** 0.5) / 2
    vs = [(0, a, b * ph) for a in (-1, 1) for b in (-1, 1)] + [(a, b * ph, 0) for a in (-1, 1) for b in (-1, 1)] \
        + [(b * ph, 0, a) for a in (-1, 1) for b in (-1, 1)]
    for k, v in enumerate(vs):
        L = math.sqrt(sum(c * c for c in v))
        d = [c / L for c in v]
        o = K.cyl("%s_p%d" % (name, k), tuple(0.93 * r * c for c in d), 0.36 * r, 0.16 * r, "ink", parent=g,
                  verts=5, smooth=False)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = K.Vector((0, 0, 1)).rotation_difference(K.Vector(d))
    return g


BAL_PROF = [(0.0, 0.35), (0.5, 0.65), (1.3, 1.45), (2.1, 2.15), (2.9, 2.5), (3.7, 2.55), (4.4, 2.3),
            (5.0, 1.75), (5.35, 1.0), (5.5, 0.42)]


class Balloon:
    """hot-air balloon: envelope of coloured gores, crown vent (a lid that can lift), burner flame, wicker basket.
    Origin = throat of the envelope; the basket hangs below."""

    def __init__(self, name, loc=(0, 0, 0), s=1.0, cols=("red", "yellow"), gores=12, cut=False):
        """cut=True leaves out the gores facing -y, so the inside shows (a cut-away)."""
        self.g = K.empty(name, loc, scale=s)
        for k in range(gores):
            a0, a1 = 2 * math.pi * k / gores, 2 * math.pi * (k + 1) / gores
            if cut and math.sin((a0 + a1) / 2) < 0:
                continue
            col = ("blood", "gold")[k % 2] if cut else cols[k % 2]      # the inside of the fabric, paler
            secs = [[(r * math.cos(a0 + (a1 - a0) * i / 5), r * math.sin(a0 + (a1 - a0) * i / 5), z)
                     for i in range(6)] for z, r in BAL_PROF]
            loft("%s_g%d" % (name, k), secs, col, parent=self.g, cap=False, closed=False, smooth=True)
        self.vent = K.cyl(name + "_vent", (0, 0, 5.48), 0.5, 0.08, cols[1], parent=self.g, verts=24)
        self.basket = K.box(name + "_bk", (0, 0, -1.7), (0.95, 0.95, 0.75), "wood", parent=self.g, bevel=0.05)
        K.box(name + "_rim", (0, 0, -1.31), (1.02, 1.02, 0.08), "wood_d", parent=self.g)
        for sx in (-1, 1):
            for sy in (-1, 1):
                K.cyl_between("%s_r%d%d" % (name, sx, sy), (0.45 * sx, 0.45 * sy, -1.3), (0.3 * sx, 0.3 * sy, 0.0),
                              0.025, "dark", parent=self.g)
        K.cyl(name + "_burn", (0, 0, -0.85), 0.2, 0.25, "grey", parent=self.g)
        self.flame = K.cyl(name + "_fl", (0, 0, -0.45), 0.2, 1.1, "orange", parent=self.g, r2=0.0)

    def burn(self, on, t=0.0):
        f = on * (0.85 + 0.15 * math.sin(23 * t))
        self.flame.scale = (max(f, 0.01), max(f, 0.01), max(f * 1.4, 0.01))
        K.hide(self.flame, on < 0.05)

    def open_vent(self, u):
        self.vent.location.z = 5.48 + 0.9 * u


# ---------------------------------------------------------------- road trip (H037 teaser, Q037)
def car(name, loc=(0, 0, 0), m="red", parent=None, s=1.0):
    """small car along +x; origin on the road."""
    g = K.empty(name, loc, parent=parent, scale=s)
    K.box(name + "_body", (0, 0, 0.55), (2.4, 1.2, 0.6), m, parent=g, bevel=0.12)
    K.box(name + "_cab", (-0.15, 0, 1.08), (1.3, 1.05, 0.55), "glass", parent=g, bevel=0.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl("%s_w%d%d" % (name, sx, sy), (0.75 * sx, 0.55 * sy, 0.32), 0.32, 0.22, "ink",
                  rot=(math.pi / 2, 0, 0), parent=g, verts=16)
    K.box(name + "_lamp", (1.21, 0, 0.62), (0.05, 0.8, 0.14), "yellow", parent=g)
    return g


def house(name, loc=(0, 0, 0), m="cream", roof="red", parent=None, s=1.0):
    g = K.empty(name, loc, parent=parent, scale=s)
    K.box(name + "_w", (0, 0, 0.9), (2.0, 1.8, 1.8), m, parent=g)
    K.poly_prism(name + "_r", [(-1.2, 1.8), (1.2, 1.8), (0, 2.8)], 2.0, roof, rot=(0, 0, 0), parent=g)
    K.box(name + "_d", (0.3, -0.91, 0.5), (0.5, 0.04, 1.0), "wood_d", parent=g)
    return g


def town(name, loc=(0, 0, 0), n=6, parent=None, seed=4):
    import random
    rnd = random.Random(seed)
    g = K.empty(name, loc, parent=parent)
    for k in range(n):
        h = 2.0 + 3.0 * rnd.random()
        K.box("%s_t%d" % (name, k), ((k % 3 - 1) * 1.3, (k // 3) * 1.3, h / 2), (1.1, 1.1, h),
              rnd.choice(("glassb", "concrete", "cream", "conc_d")), parent=g)
    return g


def road(name, x0, x1, y=0.0, w=1.8):
    K.box(name, ((x0 + x1) / 2, y, 0.02), (x1 - x0, w, 0.04), "asphalt")
    n = int((x1 - x0) / 1.6)
    for k in range(n):
        K.box("%s_l%d" % (name, k), (x0 + 0.8 + 1.6 * k, y, 0.05), (0.8, 0.1, 0.02), "white")


def trip(S, y0=-5.0, y1=11.0, home_x=-2.6, s_car=0.8):
    """road running away from the camera (+y): the house near, the city far; S.car faces +y at the house."""
    K.box("grnd", (0, 4, -0.25), (60, 60, 0.5), "grass")
    K.box("rd", (0, (y0 + y1) / 2, 0.02), (2.0, y1 - y0 + 3.0, 0.04), "asphalt")
    n = int((y1 - y0 + 2) / 1.6)
    for k in range(n):
        K.box("rdl%d" % k, (0, y0 - 1.0 + 1.6 * k, 0.05), (0.1, 0.8, 0.02), "white")
    house("home", (home_x, y0, 0))
    town("city", (2.0, y1 + 0.5, 0), n=9)
    S.car = car("car", (0.45, y0, 0.04), s=s_car)
    S.car.rotation_euler.z = math.pi / 2
    S.trip_y = (y0, y1)
    return S.car


def drive(S, go, back):
    """go, back in 0..1: the car drives to the city (go) and returns (back), turning round at the city."""
    y0, y1 = S.trip_y
    S.car.location.y = y0 + (y1 - y0) * go - (y1 - y0) * back
    S.car.location.x = 0.45 if back <= 0 else -0.45
    S.car.rotation_euler.z = math.pi / 2 if back <= 0 else -math.pi / 2


# ---------------------------------------------------------------- Roman aqueduct (Pont du Gard)
def arcade(name, n, span, pier, zb, zs, zt, depth, m="stone", parent=None, x0=None):
    """one tier: n round arches side by side, piers `pier` wide, springing at zs, top at zt; one concave prism."""
    W = n * span + pier
    x0 = -W / 2 if x0 is None else x0
    pts = [(x0, zt), (x0, zb)]
    r = (span - pier) / 2
    for k in range(n):
        a = x0 + pier + k * span          # left edge of the opening
        pts += [(a, zb), (a, zs)]
        for j in range(1, 12):
            th = math.pi - math.pi * j / 12
            pts.append((a + r + r * math.cos(th), zs + r * math.sin(th)))
        pts += [(a + 2 * r, zs), (a + 2 * r, zb)]
    pts += [(x0 + W, zb), (x0 + W, zt)]
    return K.poly_prism(name, pts[::-1], depth, m, parent=parent)


def aqueduct(name, loc=(0, 0, 0), s=1.0, lid=True):
    """Pont du Gard-like bridge: 6 big arches, 11 on the middle tier, 35 small ones on top, water channel above.
    Returns (root, channel_z, half_length)."""
    g = K.empty(name, loc, scale=s)
    arcade(name + "_t1", 6, 3.2, 0.9, 0.0, 4.8, 7.4, 2.4, "stone", parent=g)
    arcade(name + "_t2", 11, 3.0, 0.8, 7.4, 11.6, 14.1, 1.9, "stone", parent=g)
    arcade(name + "_t3", 35, 0.96, 0.3, 14.1, 15.0, 16.3, 1.4, "stone_d", parent=g)
    W = 35 * 0.96 + 0.3
    K.box(name + "_cb", (0, 0, 16.4), (W, 1.4, 0.2), "stone_d", parent=g)
    for sd in (-1, 1):
        K.box("%s_cw%d" % (name, sd), (0, sd * 0.55, 17.0), (W, 0.3, 1.0), "stone", parent=g)
    water = K.box(name + "_w", (0, 0, 16.9), (W, 0.8, 0.35), "water", parent=g)
    if lid:     # the channel was roofed with slabs
        K.box(name + "_lid", (0, 0, 17.6), (W, 1.4, 0.2), "stone_d", parent=g)
    return g, water, W / 2


def valley(name, depth=26.0, river=7.0):
    """the Gardon valley under the aqueduct: two banks (x-z profile extruded along y) and the river."""
    for sd in (-1, 1):
        pts = [(10.2, -1.0), (10.2, 0.0), (16.9, 7.4), (17.3, 14.1), (70.0, 14.1), (70.0, -1.0)]
        pts = [(sd * x, z) for x, z in pts]
        if sd < 0:
            pts = pts[::-1]
        K.poly_prism("%s_bank%d" % (name, sd), pts, depth, "grass")
    K.box(name + "_floor", (0, -40 + depth / 2, -0.5), (21.0, 80 + depth, 1.0), "sand")
    K.box(name + "_river", (0, -40 + depth / 2, 0.02), (river, 80 + depth, 0.1), "water")
    for sd in (-1, 1):     # low ground in front of the banks
        K.box("%s_fg%d" % (name, sd), (sd * 45.0, -40.0 - depth / 2 + 0.01, -0.45), (69.0, 80.0, 1.0), "grass")


# ---------------------------------------------------------------- chessboard (Q038, H038 teaser)
def chessboard(name, loc=(0, 0, 0), size=1.0):
    """8x8 board standing in the x-z plane facing -y; returns the tile dict {(ix, iy): obj}, row 0 at the top."""
    dark = {(ix, iy) for ix in range(8) for iy in range(8) if (ix + iy) % 2 == 1}
    t = tiles(name, 8, 8, size=size, gap=0.0, m="cream", hi=dark, hi_m="wood", loc=loc)
    K.box(name + "_frame", (loc[0], loc[1] + 0.12, loc[2]), (8 * size + 0.7, 0.2, 8 * size + 0.7), "wood_d", bevel=0.06)
    return t


def voussoir_arch(name, R=2.0, th=0.7, n=9, depth=1.2, m="stone", parent=None):
    """a semicircular arch of n wedge stones (dry-laid); returns the stones, keystone in the middle."""
    out = []
    for k in range(n):
        a0, a1 = math.pi * k / n, math.pi * (k + 1) / n
        g = 0.012
        arc = [a0 + g + (a1 - a0 - 2 * g) * j / 4 for j in range(5)]
        pts = [((R + th) * math.cos(a), (R + th) * math.sin(a)) for a in arc] + \
              [(R * math.cos(a), R * math.sin(a)) for a in arc[::-1]]
        out.append(K.poly_prism("%s_v%d" % (name, k), pts[::-1], depth, m, parent=parent))
    return out


# ---------------------------------------------------------------- cable car (H039, Q038 teaser)
def cabin(name, loc=(0, 0, 0), m="red", parent=None, s=1.0):
    """gondola hanging from its grip; origin = the grip on the haul rope. Returns (root, jaw) — jaw is the grip's
    moving half (rotate about x to open)."""
    g = K.empty(name, loc, parent=parent, scale=s)
    K.cyl(name + "_hang", (0, 0, -1.0), 0.07, 2.0, "dark", parent=g, verts=10)
    K.box(name + "_arm", (0, 0, -2.0), (0.9, 0.12, 0.12), "dark", parent=g)
    K.box(name + "_body", (0, 0, -3.1), (1.7, 1.5, 1.9), m, parent=g, bevel=0.18)
    K.box(name + "_win", (0, 0, -2.75), (1.74, 1.54, 0.7), "glass", parent=g, bevel=0.12)
    K.box(name + "_roof", (0, 0, -2.08), (1.3, 1.1, 0.16), "white", parent=g, bevel=0.05)
    K.box(name + "_grip", (0, 0, 0.18), (0.5, 0.36, 0.22), "dark", parent=g, bevel=0.03)
    jaw = K.empty(name + "_jawp", (0, -0.18, 0.08), parent=g)
    K.box(name + "_jaw", (0, -0.05, -0.12), (0.5, 0.1, 0.32), "yellow", parent=jaw)
    return g, jaw


def bullwheel(name, loc=(0, 0, 0), R=2.0, parent=None):
    g = K.empty(name, loc, parent=parent)
    K.torus(name + "_rim", (0, 0, 0), R, 0.14, "grey", parent=g, seg=48, rseg=8)
    for k in range(6):
        a = math.pi * k / 6
        K.box("%s_sp%d" % (name, k), (0, 0, 0), (2 * R, 0.1, 0.08), "steel_d", rot=(0, 0, a), parent=g)
    K.cyl(name + "_hub", (0, 0, 0), 0.3, 0.3, "dark", parent=g)
    return g


def pylon(name, base, h, parent=None, m="grey"):
    """lattice tower: 4 tapered legs with cross ties, cross-arm with two sheave trains at the top."""
    x, y, z = base
    g = K.empty(name, (x, y, z), parent=parent)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl_between("%s_l%d%d" % (name, sx, sy), (sx * 0.9, sy * 0.9, 0), (sx * 0.3, sy * 0.3, h), 0.09, m,
                          parent=g)
    for k in range(1, 5):
        zz = h * k / 5
        w = 0.9 - 0.6 * k / 5
        for sy in (-1, 1):
            K.box("%s_t%d%d" % (name, k, sy), (0, sy * w, zz), (2 * w, 0.06, 0.06), m, parent=g)
            K.box("%s_u%d%d" % (name, k, sy), (sy * w, 0, zz), (0.06, 2 * w, 0.06), m, parent=g)
    K.box(name + "_arm", (0, 0, h + 0.1), (0.3, 4.4, 0.3), "dark", parent=g)
    for sy in (-1, 1):
        K.box("%s_sh%d" % (name, sy), (0, sy * 2.0, h + 0.35), (1.4, 0.3, 0.25), "yellow", parent=g)
    return g


# ---------------------------------------------------------------- a flexible rope (polyline of unit cylinders)
def rope_obj(name, n, r=0.06, m="ink"):
    out = []
    for k in range(n):
        o = K.cyl("%s%d" % (name, k), (0, 0, 0), r, 1.0, m, verts=8)
        o.rotation_mode = "QUATERNION"
        out.append(o)
    return out


def place_rope(objs, pts):
    """pts: len(objs) + 1 points; each cylinder spans one segment."""
    from mathutils import Vector
    for o, a, b in zip(objs, pts[:-1], pts[1:]):
        a, b = Vector(a), Vector(b)
        d = b - a
        o.location = (a + b) / 2
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
        o.scale = (1, 1, max(d.length, 1e-3) * 1.02)


def lockers(name, nx, ny, loc=(0, 0, 0), w=0.8, h=1.6, open_set=(), parent=None):
    """school lockers in the x-z plane facing -y; returns {(ix, iy): door} (door hinge on its left edge)."""
    g = K.empty(name, loc, parent=parent)
    doors = {}
    K.box(name + "_back", (0, 0.45, 0), (nx * w + 0.2, 0.1, ny * h + 0.2), "conc_d", parent=g)
    for iy in range(ny):
        for ix in range(nx):
            x = (ix - (nx - 1) / 2) * w
            z = ((ny - 1) / 2 - iy) * h
            K.box("%s_c%d_%d" % (name, ix, iy), (x, 0.1, z), (w - 0.04, 0.7, h - 0.04), "dark", parent=g)
            hinge = K.empty("%s_h%d_%d" % (name, ix, iy), (x - w / 2 + 0.03, -0.27, z), parent=g)
            K.box("%s_d%d_%d" % (name, ix, iy), (w / 2 - 0.03, 0, 0), (w - 0.1, 0.05, h - 0.1),
                  ("teal", "blue")[(ix + iy) % 2], parent=hinge)
            K.box("%s_s%d_%d" % (name, ix, iy), (w / 2 - 0.03, -0.04, h * 0.3), (w * 0.5, 0.02, 0.05), "ink",
                  parent=hinge)
            if (ix, iy) in open_set:
                hinge.rotation_euler.z = -1.9
            doors[(ix, iy)] = hinge
    return doors
