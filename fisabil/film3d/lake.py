"""Kit of film 14: a crater lake that holds its breath, and the two men of the bomb squad.

Burghi wears a padded suit in mustard with a round helmet and a glass visor that claps down; Ziad an orange work vest and a coil of rope.
The country: round green hills (crater), trees with flat crowns, tall grass, round huts with one warm window. The lake is red, or blue, or black."""
import math
import random

import bpy
import cast as C
import club as Q
import grove as G
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import rain as R
import space3 as S3
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
RED, BLUE, INK = (.42, .030, .004), (.004, .20, .22), (.003, .035, .04)
SUIT = lambda: mat("l_su", (.56, .34, .035), .85, bump=.45, bscale=42, sss=.05)
SEAM = lambda: mat("l_se", (.10, .13, .05), .8, bump=.3, bscale=50)
HARD = lambda: mat("l_hd", (.50, .30, .03), .35, coat=.6)
GLASS = lambda: mat("l_gl", (.70, .95, .85), .02, coat=1., alpha=.12)
STEEL = lambda: mat("l_st", (.42, .46, .44), .32, 1., bump=.1, bscale=20)
ORNG = lambda: mat("l_or", (.88, .24, .015), .55, coat=.2)
CREAM = lambda: mat("l_cr", (.88, .76, .50), .6, bump=.15, bscale=30)
ROPE = lambda: mat("l_ro", (.62, .42, .16), .9, bump=.8, bscale=60)
WOOD = G.WOOD


# ---------------------------------------------------------------- the two
def burghi():
    """Burghi of the bomb squad. bpy.data.objects["lvis"].rotation_euler.x: -1.25 = visor up, 0 = down."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    for i in range(5):                                                             # quilted rolls round the belly
        z = .02 + .088 * i
        r = .285 * math.sqrt(max(.1, 1 - ((z - .19) / .34) ** 2))
        K.prim("torus", "qu", SUIT(), B, loc=(0, 0, z), scale=(1, .88, 1.05), major_radius=r - .012, minor_radius=.052, major_segments=80, minor_segments=20)
    V.lathe("cl", [(.215, .425), (.262, .44), (.285, .52), (.268, .60), (.240, .605), (.248, .52), (.215, .46)], SUIT(), B, n=70, sy=.9)
    for s in (-1, 1):
        o = K.prim("uv_sphere", "pd", SUIT(), B, loc=(s * .268, 0, .335), scale=(.105, .10, .085), segments=36, ring_count=22)
        o.rotation_euler = (0, s * .5, 0)
        K.prim("cube", "pk", SEAM(), B, loc=(s * .135, -.262, .115), rot=(.10, 0, s * .42), scale=(.052, .018, .046), size=2, bevel=.012)
    E = K.empty("lhat", (0, .02, .215), H)
    n, m = 60, 20                                                                  # the shell: open in front
    v = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            v.append((.405 * math.sin(lerp(0, 1.62, q)) * math.cos(a), .36 * math.sin(lerp(0, 1.62, q)) * math.sin(a), .355 * math.cos(lerp(0, 1.62, q))))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    f = [k for k in f if not (sum(v[p][1] for p in k) / 4 < -.10 and sum(v[p][2] for p in k) / 4 < .235)]
    o = K.mesh("hs", v, f, HARD(), E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .025
    for s in (-1, 1):
        K.prim("cylinder", "hb", STEEL(), E, loc=(s * .415, -.03, .03), rot=(0, PI / 2, 0), radius=.045, depth=.03, vertices=30, bevel=.008)
    K.prim("cube", "hs", ORNG(), E, loc=(0, .03, .350), scale=(.045, .22, .012), size=2, bevel=.01)
    X = K.empty("lvis", (0, -.03, .03), E)
    n, m = 40, 16
    v = [(.425 * math.sin(lerp(-1.32, 1.32, i / (n - 1))) * math.cos(lerp(-.62, .62, j / (m - 1))), .03 - .405 * math.cos(lerp(-1.32, 1.32, i / (n - 1))) * math.cos(lerp(-.62, .62, j / (m - 1))), .36 * math.sin(lerp(-.62, .62, j / (m - 1))) - .03) for j in range(m) for i in range(n)]
    o = K.mesh("vi", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], GLASS(), X)
    o.visible_shadow = False
    for r_ in (0, m - 1):
        K.tube("vr", [v[r_ * n + i] for i in range(0, n, 3)] + [v[r_ * n + n - 1]], .013, STEEL(), X)
    X.rotation_euler.x = -1.25
    return b


def visor(k):
    """0 = up, 1 = down."""
    bpy.data.objects["lvis"].rotation_euler.x = lerp(-1.25, 0, k)


def coil(par=None, r=.12, n=5, m=None, loc=(0, 0, 0)):
    """A coil of rope."""
    E = K.empty("coi", loc, par)
    for i in range(n):
        K.prim("torus", "co", m or ROPE(), E, loc=(.004 * math.sin(i * 2), .006 * math.cos(i * 3), -.022 * i), rot=(.05 * math.sin(i * 2.1), .05 * math.cos(i * 1.7), 0), major_radius=r + .012 * math.sin(i * 1.9), minor_radius=.013, major_segments=50, minor_segments=10)
    return E


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad of the bomb squad: an orange shirt with cream bands, olive trousers, a coil of rope round the neck."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_vst", (.80, .20, .015), .65, bump=.25, bscale=70, sss=.04), K.pbr("z_olv", (.075, .095, .035), .8, bump=.25, bscale=60)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
        if "snow_body" in n:
            o.data.materials.append(m)
            k = len(o.data.materials) - 1
            for p in o.data.polygons:
                if .14 < abs(p.center.x) < .60 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zcl", (0, 0, 0))
    for i in range(4):
        o = K.prim("torus", "zc", ROPE(), E, loc=(0, .004 + .004 * i, -.010 - .019 * i), rot=(.16 + .05 * i, .04 * math.sin(i * 2), 0), scale=(1, .95, 1), major_radius=.100 + .013 * i, minor_radius=.012, major_segments=60, minor_segments=10)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .012, 1.470)))
    return z


# ---------------------------------------------------------------- the country
LOOK = {                                                                           # sky stops, key (dir, power, colour), fill (power, colour), grass, grass 2, world
    "dawn": ([(0, (.02, .10, .08)), (.33, (.16, .36, .26)), (.385, (.95, .62, .24)), (.47, (.62, .66, .40)), (.62, (.14, .46, .42)), (1, (.02, .20, .26))], ((5, -3.5, 3.2), 2.3, (1, .72, .38)), (330, (.40, 1, .80)), (.045, .20, .035), (.13, .27, .035), (.05, .085, .07)),
    "day": ([(0, (.03, .16, .10)), (.33, (.22, .50, .36)), (.40, (.62, .82, .58)), (.60, (.10, .52, .54)), (1, (.015, .26, .38))], ((-4, -4, 6), 2.9, (1, .88, .62)), (300, (.45, 1, .85)), (.05, .25, .035), (.16, .33, .03), (.07, .11, .09)),
    "dusk": ([(0, (.03, .06, .04)), (.33, (.24, .20, .08)), (.39, (1, .50, .10)), (.48, (.60, .46, .16)), (.64, (.08, .28, .24)), (1, (.01, .08, .11))], ((-6, 2.5, 2.4), 1.7, (1, .52, .16)), (240, (.40, 1, .75)), (.05, .16, .03), (.18, .19, .03), (.035, .05, .035)),
    "night": ([(0, (.003, .015, .015)), (.33, (.02, .12, .10)), (.40, (.05, .23, .17)), (.60, (.012, .10, .11)), (1, (.003, .025, .040))], ((-4, -3, 6), .75, (.78, 1, .78)), (330, (.25, .90, .66)), (.030, .11, .035), (.09, .12, .03), (.010, .022, .020)),
}


def sky(look="dawn", far=60, k=1., moon=None, stars=None):
    """Sky wall, key and fill light."""
    st, (kd, kp, kc), (fp, fc), _, _, w = LOOK[look]
    K.world(w, 1)
    H_.gradient((0, far, -30), (300, 110), st, 1.)
    s = K.light("SUN", kd, kp * k, kc, .05, (0, 0, 0))
    K.light("AREA", (-3.6 if kd[0] > 0 else 3.6, -4.2, 4.2), fp * k, fc, 2.6, (0, .5, .8)).visible_glossy = False
    if stars is None and look == "night" or stars:
        q = np.random.default_rng(2)
        D = W.Dots(260, (.85, .95, .75), 2., "sta")
        D.o.visible_glossy = False
        D.set(np.stack([q.uniform(-60, 60, 260), np.full(260, far - 3.), q.uniform(10, 46, 260)], 1), q.uniform(.03, .10, 260))
    if moon:
        K.prim("uv_sphere", "moo", K.pbr("moo2", (.95, .85, .55), .8, emit=(1, .82, .46), es=2.2), None, loc=(moon[0], far - 6, moon[1]), radius=2.1, segments=60, ring_count=40)
    return s


def basin(c=(0, 9), r=(8.5, 6.8), rise=1.0, near=-4.5, amp=1.2, seed=1.):
    """Height of the ground round a lake at c; z = 0 is the water. The bank towards the camera stays low."""
    def h(x, y):
        a = math.atan2(y - c[1], x - c[0])
        d = math.hypot((x - c[0]) / r[0], (y - c[1]) / r[1]) / (1 + .07 * math.sin(3 * a + seed) + .04 * math.sin(7 * a))
        if d < .94:
            return -1.2
        back = seg(y, near + 3, c[1] + 1)
        e = max(0, d - 1)
        z = .10 + .42 * min(1, e * 5) + e ** 1.1 * lerp(.25, 2.6, back) * rise + amp * back * min(1, e * 1.2) * (.5 + 1.3 * K.fbm(x * .11, y * .11, seed, 4)) * 1.4 + .16 * K.fbm(x * .7, y * .7, seed + 3, 4) * min(1, e * 6)
        return lerp(-1.2, z, seg(d, .94, 1.0))
    return h


class Country:
    """Ground with a round lake in it. water: colour. .h(x, y) = height; wave(f) moves the water (f(X, Y) -> z); tint(c) changes its colour."""

    def __init__(self, look="dawn", water=RED, c=(0, 9), r=(8.5, 6.8), size=(74, 56), y0=-9., n=230, h=None, amp=1.2, rise=1., seed=1., rough=.07, trees=26, grass=900, clear=((-2.4, 2.4), (-9, 2.6)), res=150, k=1., far=60, moon=None, bush=30):
        self.sun = sky(look, far, k, moon)
        self.h = h = h or basin(c, r, rise, amp=amp, seed=seed)
        g, g2 = LOOK[look][3:5]
        v = [(size[0] * (i / (n - 1) - .5), y0 + size[1] * j / (n - 1)) for j in range(n) for i in range(n)]
        self.o = K.mesh("gnd", [(x, y, h(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("gnd", g, .95, bump=.7, bscale=7, col2=g2, cscale=.55), None)
        self.c, self.r, self.m = c, r, res
        self.w = None
        if water:
            m, (rx, ry) = res, r
            self.X, self.Y = np.meshgrid(np.linspace(c[0] - rx * 1.12, c[0] + rx * 1.12, m), np.linspace(c[1] - ry * 1.12, c[1] + ry * 1.12, m))
            self.wm = K.pbr("lwt", water, .32, coat=.12, bump=.05, bscale=2.2, emit=water, es=.16 if look != "night" else .02)
            self.w = K.mesh("lwt", np.stack([self.X, self.Y, 0 * self.X], 2).reshape(-1, 3), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(m - 1) for i in range(m - 1)], self.wm)
        q = random.Random(int(seed * 7) + 3)
        (cx0, cx1), (cy0, cy1) = clear
        self.trees = []

        def spot(y_=(-1, 34), x_=30):
            for _ in range(60):
                y = q.uniform(*y_)
                x = q.uniform(-1, 1) * (3.5 + .62 * (y - y0)) if x_ > 25 else q.uniform(-x_, x_)
                d = math.hypot((x - c[0]) / r[0], (y - c[1]) / r[1])
                if (not water or d > 1.13) and not (cx0 < x < cx1 and cy0 < y < cy1):
                    return x, y
        P = [flattree((0, 0, -60), 1., s_, look) for s_ in (1, 2, 3)] if trees else []
        for i in range(trees):
            s = spot((2, 36))
            if s:
                self.trees.append(copy(P[i % 3], (s[0], s[1], h(*s) - .08), q.uniform(.75, 1.35), q.uniform(0, 6)))
        B = bushes(look) if bush else []
        for i in range(bush):
            s = spot((-1, 22))
            if s:
                copy(B[i % len(B)], (s[0], s[1], h(*s)), q.uniform(.5, 1.5), q.uniform(0, 6))
        if grass:
            pts = []
            for _ in range(grass):
                s = spot((-3.6, 7), 26)
                if s and h(*s) > -.1:
                    pts.append(s)
            self.grass = Grass(pts, h, look)

    def wave(self, f=None, t=0.):
        f = f or (lambda X, Y: .006 * np.sin(X * 2.1 + t) * np.sin(Y * 1.7 - t * .7) + .003 * np.sin(X * 5 - t * 1.6))
        self.w.data.vertices.foreach_set("co", np.stack([self.X, self.Y, f(self.X, self.Y)], 2).ravel().astype(np.float32))
        self.w.data.update()

    def tint(self, a, b=None, k=0.):
        c = [lerp(p, q, k) for p, q in zip(a, b or a)]
        self.wm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1)
        self.wm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*c, 1)


def copy(E, loc, s=1., rot=0.):
    """A second one of E (an empty with meshes) that shares its meshes."""
    N = K.empty("cp", loc)
    N.scale, N.rotation_euler = (s,) * 3, (0, 0, rot)
    for o in E.children:
        p = o.copy()
        p.parent = N
        bpy.context.scene.collection.objects.link(p)
    return N


def blob(par, loc, r, m, seed=1, flat=.6, k=.28, sub=4):
    o = K.prim("ico_sphere", "blb", m, par, loc=loc, subdivisions=sub, radius=1)
    for v in o.data.vertices:
        c = v.co.normalized()
        e = 1 + k * K.fbm(c.x * 2.2 + seed * 3.1, c.y * 2.2, c.z * 2.2 + seed, 4) * 2
        v.co = (c.x * r * e, c.y * r * e, c.z * r * flat * e)
    return o


def leafmat(look="day"):
    d = {"dawn": ((.05, .20, .05), (.20, .30, .05)), "day": ((.05, .26, .05), (.22, .38, .04)), "dusk": ((.05, .15, .035), (.26, .20, .03)), "night": ((.018, .085, .040), (.05, .12, .04))}[look]
    return mat("lv_" + look, d[0], .85, bump=1., bscale=16, col2=d[1], cscale=3.5, sss=.1)


def flattree(loc=(0, 0, 0), s=1., seed=1, look="day"):
    """A tall tree with a flat crown in two or three storeys."""
    E = K.empty("ftr", loc)
    E.scale = (s,) * 3
    q = random.Random(seed)
    b = mat("trk", (.26, .14, .06), .95, bump=.9, bscale=14)
    top = Vector((q.uniform(-.25, .25), q.uniform(-.2, .2), 2.6))
    K.tube("ft", [(0, 0, -.2), (top.x * .3 + .06, top.y * .4, 1.1), tuple(top)], .085, b, E, [1.5, 1, .7])
    for i in range(6):
        a = i * 2.4 + q.random()
        d = q.uniform(.5, 1.0)
        p = top + Vector((d * math.cos(a), d * math.sin(a), q.uniform(.25, .75)))
        z0 = q.uniform(.55, .95)
        K.tube("ft", [tuple(top * z0), tuple(lerp(top.lerp(p, .55), p, .1)), tuple(p)], .034, b, E, [1.2, .9, .5])
        blob(E, p + Vector((0, 0, .06)), q.uniform(.50, .82), leafmat(look), seed * 10 + i, .36, .30, 4)
    blob(E, top + Vector((0, 0, .75)), .80, leafmat(look), seed * 10 + 9, .34, .30, 4)
    return E


def bushes(look="day", n=3):
    out = []
    for k in range(n):
        E = K.empty("bsh", (0, 0, -60))
        q = random.Random(k)
        for i in range(4):
            blob(E, (q.uniform(-.28, .28), q.uniform(-.2, .2), q.uniform(.08, .24)), q.uniform(.18, .32), leafmat(look), 40 + 7 * k + i, .85, .32, 4)
        out.append(E)
    return out


class Grass:
    """Tall grass. set(t, lean): lean(x, y) -> (dx, dy) pushes the tops (1 = flat on the ground)."""

    def __init__(self, pts, h, look="day", size=(.16, .46), seed=2):
        q = np.random.default_rng(seed)
        P = np.array(pts, float).reshape(-1, 2)
        b = 5                                                                      # blades in a tuft
        k = len(P) * b
        self.x, self.y = np.repeat(P[:, 0], b) + q.normal(0, .05, k), np.repeat(P[:, 1], b) + q.normal(0, .05, k)
        self.h, self.p, self.a = q.uniform(*size, k), q.uniform(0, 6.3, k), q.uniform(0, 6.3, k)
        self.z = np.array([h(a, c) for a, c in zip(self.x, self.y)]) - .02
        self.k = k
        c = {"dawn": (.10, .27, .04), "day": (.11, .33, .035), "dusk": (.16, .20, .035), "night": (.035, .13, .035)}[look]
        self.o = K.mesh("grs", np.zeros((k * 5, 3)), [f for i in range(k) for f in ((i * 5, i * 5 + 1, i * 5 + 3, i * 5 + 2), (i * 5 + 2, i * 5 + 3, i * 5 + 4))], mat("grs_" + look, c, .7, sss=.1))
        self.set(0)

    def set(self, t, lean=None):
        s = np.sin(t * 1.6 + self.p)
        dx, dy = .16 * np.cos(self.a) + .07 * s, .16 * np.sin(self.a) + .04 * np.cos(t * 1.3 + self.p)
        if lean:
            lx, ly = lean(self.x, self.y)
            dx, dy = dx + lx, dy + ly
        m = np.sqrt(dx ** 2 + dy ** 2)
        co = np.zeros((self.k, 5, 3))
        for i, (h, w) in enumerate(((0, -.011), (0, .011), (.55, -.008), (.55, .008), (1, 0))):
            co[:, i, 0] = self.x + w + dx * h ** 1.6 * self.h
            co[:, i, 1] = self.y + dy * h ** 1.6 * self.h
            co[:, i, 2] = self.z + self.h * h * np.sqrt(np.maximum(.03, 1 - np.minimum(1, m * h) ** 2))
        self.o.data.vertices.foreach_set("co", co.ravel().astype(np.float32))
        self.o.data.update()


def jetty(x=0., y0=-1.5, y1=2.6, z=.34, w=.62):
    """A wooden pier over the water."""
    q = random.Random(4)
    n = int((y1 - y0) / .17)
    for i in range(n):
        o = Q.box((x + q.uniform(-.02, .02), y0 + .17 * i, z - .02), (w + q.uniform(-.03, .03), .074, .020), WOOD(), None, (q.uniform(-.02, .02), 0, q.uniform(-.02, .02)), .006)
    for y in (y0 + .3, (y0 + y1) / 2, y1 - .15):
        for s in (-1, 1):
            K.prim("cylinder", "jp", WOOD(), None, loc=(x + s * w * .92, y, z - .55), radius=.055, depth=1.5, vertices=20, bevel=.01)


def flags(P, h=.62, n=7, col=None):
    """Warning line: posts at the points P, small orange and cream pennants on a rope between them. Returns set(t)."""
    A, B = [], []
    for p in P:
        K.prim("cylinder", "fp", WOOD(), None, loc=(p[0], p[1], p[2] + h / 2 - .1), radius=.020, depth=h + .2, vertices=14)
    for a, b in zip(P, P[1:]):
        a, b = Vector(a) + Vector((0, 0, h)), Vector(b) + Vector((0, 0, h))
        w = lambda q: a.lerp(b, q) - Vector((0, 0, .11 * 4 * q * (1 - q)))
        K.tube("fr", [tuple(w(q / 8)) for q in range(9)], .006, ROPE())
        for i in range(n):
            q = (i + .5) / n
            p, d = w(q), (b - a).normalized() * .055
            o = K.mesh("fl", [tuple(-d), tuple(d), (0, 0, -.13)], [(0, 1, 2)], ORNG() if i % 2 else CREAM(), None, False, tuple(p))
            A.append(o)

    def set_(t):
        for i, o in enumerate(A):
            o.rotation_euler.x = .30 * math.sin(t * 2.3 + i * .8) + .15
    return set_


class Bottle:
    """The bottle of fizzy water. set(t, fizz 0..1, cap 0..1): bubbles that rise, the cap that lifts (or .cap moved by hand). Height .42."""

    def __init__(self, par=None, s=1., n=46):
        E = self.E = K.empty("btl", (0, 0, 0), par)
        E.scale = (s,) * 3
        V.lathe("bg", [(0, .0), (.070, .0), (.082, .012), (.084, .05), (.078, .09), (.084, .14), (.084, .215), (.066, .275), (.036, .325), (.030, .345), (.030, .392)], mat("btg", (.45, .95, .75), .02, coat=1., alpha=.22, emit=(.10, .9, .6), es=.05), E, n=60).visible_shadow = False
        V.lathe("bw", [(0, .008), (.072, .010), (.076, .05), (.071, .09), (.076, .14), (.076, .215), (.060, .27), (.040, .305), (0, .305)], mat("btw", (.10, .75, .62), .04, coat=.3, alpha=.40, emit=(.05, .85, .6), es=.22), E, n=60).visible_shadow = False
        lb = mat("btl", (.92, .60, .10), .5, coat=.3)
        V.lathe("bl", [(.0855, .115), (.0865, .118), (.0865, .195), (.0855, .198)], lb, E, n=60)
        for i, (x, z, r) in enumerate(((0, .155, .020), (.030, .172, .011), (-.027, .140, .013), (-.022, .176, .008), (.026, .136, .008))):
            a = x / .087
            K.prim("cylinder", "bl", mat("btl2", (.02, .26, .20), .5), E, loc=(.087 * math.sin(a), -.087 * math.cos(a), z), rot=(PI / 2, 0, a), radius=r, depth=.004, vertices=30)
        self.cap = K.empty("cap", (0, 0, .392), E)
        K.prim("cylinder", "bc", ORNG(), self.cap, loc=(0, 0, .012), radius=.040, depth=.034, vertices=36, bevel=.007)
        for i in range(24):
            a = 2 * PI * i / 24
            K.prim("cube", "bc", ORNG(), self.cap, loc=(.040 * math.cos(a), .040 * math.sin(a), .010), rot=(0, 0, a), scale=(.0028, .0026, .012), size=2)
        q = np.random.default_rng(3)
        self.D = W.Dots(n, (.80, 1, .92), .8, "bbl", E)
        self.D.o.visible_shadow = False
        self.a, self.r, self.p, self.v = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(0, 1, n), q.uniform(.5, 1, n)

    def set(self, t, fizz=.3):
        h = (self.p + t * self.v * (.25 + .9 * fizz)) % 1
        z = .015 + .285 * h
        w = np.where(z < .215, .066, np.maximum(.012, .066 - (z - .215) * .45))
        on = np.arange(len(h)) < len(h) * (.15 + .85 * fizz)
        self.D.set(np.stack([w * self.r * np.cos(self.a), w * self.r * np.sin(self.a), z], 1), np.where(on, .0035 + .004 * h * (1 + fizz), 1e-5))


def hut(loc, s=1., rot=0., m=None, power=9, col=(.42, .19, .07)):
    """A round clay house with a thatched roof, a door and one warm window. Returns (window material, lamp): lamp(k) with light_(…)."""
    E = K.empty("hut", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    K.prim("cylinder", "hu", mat("huw%.2f" % col[0], col, .9, bump=.4, bscale=10), E, loc=(0, 0, .40), radius=.52, depth=.80, vertices=50)
    n, k = 70, 12
    v = []
    for j in range(k):
        q = j / (k - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .76 * (1 - q) ** .9 * (1 + .025 * math.sin(a * 19 + j * 2)) + .015
            v.append((r * math.cos(a), r * math.sin(a), .70 + .78 * q))
    K.mesh("hu", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], mat("hur", (.40, .27, .08), .95, bump=1., bscale=26), E)
    Q.box((-.14, -.50, .30), (.13, .04, .30), mat("hud", (.10, .035, .012), .8), E, bev=.01)
    w = m or K.pbr("huwi", (1, .6, .2), .5, emit=(1, .46, .10), es=3.)
    Q.box((.24, -.465, .48), (.085, .03, .085), w, E, (0, 0, .47), .005)
    l = None
    if power:
        l = K.light("POINT", (.30, -.78, .52), power * s * s, (1, .56, .20), .08, None, E)
        l.visible_glossy = False
    return w, l, power * s * s


def glow(h, k):
    """Window of a hut: 1 = lit, 0 = dark."""
    h[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3. * k
    if h[1]:
        h[1].data.energy = h[2] * k


class Fountain:
    """The breath of the lake: a white jet that goes up out of a pipe and falls back like a palm of drops. set(t, H): H = height of the jet now."""

    def __init__(self, loc=(0, 0, 0), n=1500, r=.05, spread=.26, seed=1, col=(.90, 1, .94), es=.35):
        q = np.random.default_rng(seed)
        self.loc, self.n, self.sp = np.array(loc, float), n, spread
        self.D = W.Dots(n, col, es, "ftn")
        self.D.o.visible_shadow = False
        self.a, self.s, self.p, self.h, self.r = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(0, 1, n), q.uniform(.45, 1, n), r * q.uniform(.4, 1.2, n)
        m = K.pbr("ftm", (.92, 1, .95), 1., alpha=.035, emit=(.80, 1, .90), es=.35)
        self.C = [K.prim("cone", "ftc", m, None, loc=loc, radius1=.5, radius2=1, depth=1, vertices=50) for _ in range(3)]
        for o in self.C:
            o.visible_shadow = False

    def set(self, t, H=1., wind=0.):
        g = max(1e-3, H)
        T_ = 1.1 * math.sqrt(g) + .35
        u = (self.p + t / T_) % 1
        hh = g * self.h
        z = hh * (1 - (2 * u - 1) ** 2)
        z = np.where(u < .5, hh * (1 - (1 - 2 * u) ** 2.2), z)
        rr = self.sp * g * self.s * (.18 * np.minimum(1, u * 2) + 1.0 * np.maximum(0, u - .42) ** 1.2)
        x, y = rr * np.cos(self.a) + wind * g * np.maximum(0, u - .3) ** 2, rr * np.sin(self.a)
        self.D.set(self.loc + np.stack([x, y, np.maximum(0, z)], 1), self.r * (1 + .7 * u) * (H > .02))
        for i, o in enumerate(self.C):
            e = g * (.92, .72, .50)[i]
            o.scale = (g * (.045, .075, .11)[i],) * 2 + (e,)
            o.location = self.loc + np.array((0, 0, e / 2))
            o.rotation_euler.z = t * (2 + i)


def raft(loc=(0, 0, 0), s=1.):
    """A small platform on barrels with a pipe in the middle and a valve wheel. Returns (E, wheel, top of the pipe in local coordinates)."""
    E = K.empty("rft", loc)
    E.scale = (s,) * 3
    for i in range(12):
        Q.box((-.99 + .18 * i, 0, .20), (.082, .92, .022), WOOD(), E, (0, 0, .01 * math.sin(i * 3)), .006)
    for x in (-.72, .72):
        for y in (-.55, .55):
            K.prim("cylinder", "rb", ORNG(), E, loc=(x, y, .02), rot=(PI / 2, 0, 0), radius=.19, depth=.66, vertices=40, bevel=.02)
            for k in (-.2, .2):
                K.prim("torus", "rb", STEEL(), E, loc=(x, y + k, .02), rot=(PI / 2, 0, 0), major_radius=.192, minor_radius=.010, major_segments=40)
    K.prim("cylinder", "pp", STEEL(), E, loc=(0, .25, .50), radius=.085, depth=1.0, vertices=36, bevel=.01)
    for z in (.30, .62, .97):
        K.prim("cylinder", "pp", STEEL(), E, loc=(0, .25, z), radius=.125, depth=.045, vertices=36, bevel=.008)
    K.prim("cylinder", "pp", STEEL(), E, loc=(0, .06, .62), rot=(PI / 2, 0, 0), radius=.030, depth=.30, vertices=20)
    X = K.empty("whl", (0, -.10, .62), E)
    K.prim("torus", "vw", ORNG(), X, rot=(PI / 2, 0, 0), major_radius=.150, minor_radius=.020, major_segments=50)
    for i in range(3):
        K.prim("cylinder", "vw", ORNG(), X, rot=(0, i * PI / 3, 0), radius=.012, depth=.30, vertices=14)
    return E, X, (0, .25, 1.0)


class Village:
    """Round huts on the ground h at the points P [(x, y, s)], the doors towards the camera. lamp(i, k) sets the light of one window."""

    def __init__(self, h, P, seed=1, power=9):
        q = random.Random(seed)
        self.P, self.H = P, []
        for i, (x, y, s) in enumerate(P):
            m = K.pbr("huw_%d" % i, (1, .6, .2), .5, emit=(1, .46, .10), es=3.)
            c = ((.42, .19, .07), (.50, .27, .10), (.34, .13, .055))[q.randrange(3)]
            self.H.append(hut((x, y, h(x, y) - .06), s, q.uniform(-.45, .45), m, power if y < 14 else 0, c))

    def lamp(self, i, k):
        glow(self.H[i], k)


class Mist:
    """Low white mist made of soft flat clouds. set(P, R): places and sizes; n clouds."""

    def __init__(self, n, col=(.80, .95, .86), a=.10, es=.10, seed=1, soft=2.2):
        bpy.context.scene.cycles.transparent_max_bounces = 48
        m = K.pbr("mst%d" % seed, col, 1., alpha=a, emit=col, es=es)
        nt = m.node_tree                                                          # thin at the rim
        lw, pw, mu = nt.nodes.new("ShaderNodeLayerWeight"), nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
        lw.inputs[0].default_value = .5
        pw.operation, mu.operation = "POWER", "MULTIPLY"
        inv = nt.nodes.new("ShaderNodeMath")
        inv.operation = "SUBTRACT"
        inv.inputs[0].default_value = 1
        nt.links.new(lw.outputs["Facing"], inv.inputs[1])
        nt.links.new(inv.outputs[0], pw.inputs[0])
        pw.inputs[1].default_value = soft
        nt.links.new(pw.outputs[0], mu.inputs[0])
        mu.inputs[1].default_value = a * soft
        nt.links.new(mu.outputs[0], nt.nodes["Principled BSDF"].inputs["Alpha"])
        self.O = []
        for i in range(n):
            o = K.prim("uv_sphere", "mst", m, None, segments=36, ring_count=22) if i == 0 else self.O[0].copy()
            if i:
                bpy.context.scene.collection.objects.link(o)
            o.visible_shadow = o.visible_glossy = False
            self.O.append(o)

    def set(self, P, R, flat=.45):
        for o, p, r in zip(self.O, P, R):
            o.location, o.scale = p, (max(1e-3, r), max(1e-3, r), max(1e-3, r * flat))


class Volcano:
    """The first suspect: a small round volcano with two worried eyes, a mouth, and the rope of the police round its waist. 1.15 high; faces -y.
    set(t, look, wide, talk, sweat 0..1, puff 0..1, brow)"""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., rope=True):
        E = self.E = K.empty("vol", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        n, k = 110, 60
        pr = [(.0, .74), (.10, .78), (.16, .90), (.20, 1.12), (.235, 1.15), (.29, 1.08), (.37, .86), (.49, .54), (.63, .24), (.80, .02), (.84, -.05)]
        s_ = np.linspace(0, len(pr) - 1, k)
        rr, zz = np.interp(s_, range(len(pr)), [p[0] for p in pr]), np.interp(s_, range(len(pr)), [p[1] for p in pr])
        for _ in range(3):
            rr[1:-1], zz[1:-1] = (rr[:-2] + 2 * rr[1:-1] + rr[2:]) / 4, (zz[:-2] + 2 * zz[1:-1] + zz[2:]) / 4
        self.rad = lambda z: float(np.interp(-z, -zz[int(np.argmax(zz)):], rr[int(np.argmax(zz)):]))
        v = []
        for j in range(k):
            for i in range(n):
                a = 2 * PI * i / n
                e = 1 + (.045 * math.sin(a * 9 + 2 * math.sin(a * 2)) * seg(1.1 - zz[j], 0, .5) + .07 * K.fbm(3 * math.cos(a), 3 * math.sin(a), zz[j] * 3, 4)) * (j > 22)
                v.append((rr[j] * e * math.cos(a), rr[j] * e * math.sin(a), zz[j]))
        K.mesh("vol", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], mat("vol", (.17, .085, .040), .92, bump=.9, bscale=9, col2=(.06, .11, .035), cscale=1.6), E)
        K.prim("cylinder", "vlv", mat("vlv", (.5, .05, .004), .5, emit=(1, .20, .01), es=1.6, bump=.6, bscale=12), E, loc=(0, 0, .84), radius=.15, depth=.02, vertices=40)
        self.Y = Q.eyes(E, .098, .120, -self.rad(.70) - .010, .70)
        self.L = [K.prim("uv_sphere", "vol", mat("vol", ()), q, loc=(0, -.005, .0), scale=(.108, .108, .108), segments=30, ring_count=20) for q, _ in self.Y] if False else []
        self.B = [K.prim("cube", "vbr", mat("vbr", (.05, .035, .015), .9, bump=.6, bscale=20), E, loc=(x * .125, -self.rad(.83) - .075, .835), scale=(.082, .022, .020), size=2, bevel=.012) for x in (-1, 1)]
        self.M = K.prim("uv_sphere", "vmo", mat("vmo", (.10, .012, .004), .6), E, loc=(0, -self.rad(.50) + .012, .50), scale=(.09, .05, .02), segments=30, ring_count=18)
        if rope:
            for i in range(3):
                z = .27 + .045 * i
                r = self.rad(z) * 1.03 + .012
                K.prim("torus", "vrp", ROPE(), E, loc=(0, 0, z), rot=(.04 * math.sin(i * 2), .05 * math.cos(i * 2), 0), major_radius=r, minor_radius=.020, major_segments=90)
            self.K_ = K.empty("vkn", (.0, -self.rad(.31) - .05, .31), E)
            K.prim("uv_sphere", "vrp", ROPE(), self.K_, radius=.045, segments=20, ring_count=14)
            for x in (-1, 1):
                K.tube("vrp", [(0, 0, 0), (x * .09, -.02, .05), (x * .14, -.02, 0), (x * .08, -.01, -.03), (0, 0, 0)], .015, ROPE(), self.K_)
        self.D = [K.prim("ico_sphere", "vdr", mat("vdr", (.65, .95, .90), .05, coat=1., alpha=.75), E, scale=(.022, .018, .030), subdivisions=3) for _ in range(9)]
        self.P = Mist(12, (.80, .72, .50), .22, .10, 7)
        self.w = Vector(loc), s

    def set(self, t, look=(0, 0), wide=0., talk=0., sweat=0., puff=0., brow=0., yaw=None, squash=0.):
        E = self.E
        if yaw is not None:
            E.rotation_euler.z = yaw
        s = self.w[1]
        b = .012 * math.sin(t * 3) + squash
        E.scale = (s * (1 - b * .6), s * (1 - b * .6), s * (1 + b))
        bl = .08 if (t % 3.1) < .10 else 1
        for (q, p), x in zip(self.Y, (-1, 1)):
            q.scale = (1 + .15 * wide, 1, (1 + .15 * wide) * bl)
            q.rotation_euler = (-.55 * look[1], 0, .75 * look[0])
        for o, x in zip(self.B, (-1, 1)):
            o.rotation_euler = (0, x * -.55 * brow, 0)
            o.location.z = .855 + .03 * wide
        self.M.scale = (.095 - .03 * talk, .05, .014 + .05 * talk)
        for i, o in enumerate(self.D):
            q = (t * (.33 + .05 * (i % 3)) + i * .37) % 1
            z = 1.02 - .72 * q
            a = -PI / 2 + (.75 + .30 * (i % 3)) * (1 if i % 2 else -1)
            r = self.rad(z) * 1.03 + .008
            o.location = (r * math.cos(a), r * math.sin(a), z)
            k = max(1e-3, sweat * min(1, q * 8) * min(1, (1 - q) * 8))
            o.scale = (.022 * k, .018 * k, .032 * k)
        Pp, R_ = [], []
        for i in range(12):
            q = (t * .45 + i / 12) % 1
            Pp.append((E.location.x + s * .10 * math.sin(i * 2.4 + q * 4), E.location.y + s * .06 * math.cos(i * 3), E.location.z + s * (1.05 + .75 * q)))
            R_.append(s * puff * (.05 + .16 * q) * min(1, (1 - q) * 3))
        self.P.set(Pp, R_, .85)


class Thermo:
    """A big thermometer on a line; the bulb at the origin, 1 m high. set(k): 0 cold .. 1 hot."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("thm", loc)
        E.scale = (s,) * 3
        Q.box((0, .055, .46), (.125, .020, .56), WOOD(), E, bev=.02)
        K.prim("cylinder", "tmg", GLASS(), E, loc=(0, 0, .50), radius=.040, depth=.86, vertices=30, bevel=.02).visible_shadow = False
        K.prim("uv_sphere", "tmr", mat("tmr", (.60, .045, .004), .2, coat=1., emit=(1, .08, .01), es=.35), E, radius=.080, segments=40, ring_count=26)
        self.C = K.prim("cylinder", "tmr", mat("tmr", ()), E, loc=(0, 0, 0), radius=.022, depth=1, vertices=24)
        for i in range(13):
            Q.box((.088, .030, .14 + .062 * i), (.030 if i % 4 == 0 else .016, .006, .004), mat("tmk", (.92, .84, .60), .6, emit=(.9, .8, .5), es=.15), E, bev=.001)
        K.prim("torus", "tms", STEEL(), E, loc=(0, .055, 1.06), rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.011)
        self.set(.7)

    def set(self, k):
        h = .10 + .78 * k
        self.C.location.z, self.C.scale.z = h / 2, h


def under(col=(.012, .055, .040), k=1., far=30, tint=((0, (.001, .012, .012)), (.5, (.006, .06, .045)), (1, (.05, .24, .15)))):
    """Inside the lake: green dark, a little light from above."""
    K.world(tuple(c * .5 for c in col), 1)
    H_.gradient((0, far, 0), (90, 60), list(tint), 1.)
    K.light("SUN", (1, -2, 6), .9 * k, (.55, 1, .75), .2, (0, 0, 0))


def rowboat(loc=(0, 0, 0), rot=0., s=1., col=(.86, .74, .46)):
    """An open rowing boat along x: 2.6 long, .95 wide, rim .42 over the water, a bench at x = -.45 and .45 (z .22)."""
    E = K.empty("rwb", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    n, m = 40, 15
    m1 = mat("rb%.2f" % col[0], col, .55, bump=.3, bscale=9, coat=.2)
    v = []
    for j in range(n):
        q = 2 * j / (n - 1) - 1
        w = .47 * (1 - abs(q) ** 2.6) ** .7 + .012
        top = .38 + .16 * abs(q) ** 2.4
        for i in range(m):
            a = PI * i / (m - 1)
            v.append((1.30 * q * (1 + .04 * math.sin(a)), -w * math.cos(a), top - (top + .14 - .10 * abs(q) ** 3) * math.sin(a) ** .62))
    o = K.mesh("rwb", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], m1, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .035
    for i in (0, m - 1):
        K.tube("rwb", [v[j * m + i] for j in range(0, n, 3)] + [v[(n - 1) * m + i]], .026, ORNG(), E)
    for x in (-.45, .45):
        Q.box((x, 0, .20), (.11, .42, .018), WOOD(), E, bev=.006)
    return E


def scientist(loc=(0, 0, 0), rot=0., s=1.):
    """The volcano man of 1984: a wide straw hat, a sand coloured jacket with pockets, a short red-brown beard. A wire.Folk: pose(t, look, wide, brow, a, b ...)."""
    import wire as W_
    W_.KIND["vulc"] = dict(skin=(.80, .50, .36), cloth=(.46, .40, .20), pants=(.07, .16, .14), hair=(.34, .12, .03), w=1.0, h=1.05)
    F = W_.Folk("vulc", loc, rot, s)
    H, B = F.H, F.B
    st = mat("sth", (.80, .58, .20), .85, bump=.9, bscale=50)
    V.lathe("sth", [(.40, .395), (.39, .385), (.23, .405), (.215, .42), (.205, .52), (.17, .565), (0, .575)], st, H, n=60)
    K.prim("cylinder", "sth", ORNG(), H, loc=(0, 0, .435), radius=.218, depth=.045, vertices=60, bevel=.005)
    ha = mat("sbe", (.34, .12, .03), .8, bump=1., bscale=34)
    q = random.Random(5)
    for i in range(22):
        a = lerp(-1.25, 1.25, i / 21)
        K.prim("ico_sphere", "sbe", ha, H, loc=(.215 * math.sin(a), .02 - .225 * math.cos(a), .085 + .05 * abs(a) + q.uniform(-.02, .02)), subdivisions=3, radius=q.uniform(.038, .055))
    return F


class Flask:
    """The scientist's sample bottle: thick glass, a grey clip, a black stopper. Origin = bottom, .40 high. set(t, fizz, open 0..1)."""

    def __init__(self, loc=(0, 0, 0), s=1., n=90):
        E = self.E = K.empty("flk", loc)
        E.scale = (s,) * 3
        V.lathe("fg", [(0, 0), (.080, 0), (.094, .012), (.096, .22), (.080, .265), (.046, .295), (.042, .345), (.050, .35), (.050, .365)], mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.16), E, n=60).visible_shadow = False
        V.lathe("fw", [(0, .01), (.084, .012), (.086, .215), (.070, .255), (.038, .285), (0, .285)], mat("fwt", (.42, .55, .16), .05, coat=.3, alpha=.42, emit=(.30, .50, .10), es=.14), E, n=60).visible_shadow = False
        for z in (.05, .19):
            K.prim("torus", "fc", STEEL(), E, loc=(0, 0, z), major_radius=.098, minor_radius=.007, major_segments=50)
        self.cap = K.empty("fcp", (0, 0, .365), E)
        V.lathe("fs", [(0, -.03), (.036, -.03), (.043, .0), (.060, .004), (.062, .038), (.045, .05), (0, .052)], mat("fst", (.035, .040, .030), .6, bump=.2, bscale=30), self.cap, n=40)
        q = np.random.default_rng(7)
        self.D = W.Dots(n, (.95, 1, .80), .6, "fbb", E)
        self.D.o.visible_shadow = False
        self.a, self.r, self.p, self.v = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(0, 1, n), q.uniform(.6, 1.1, n)

    def set(self, t, fizz=.3, size=1.):
        h = (self.p + t * self.v * (.2 + 1.5 * fizz)) % 1
        z = .015 + .265 * h
        w = np.where(z < .215, .076, np.maximum(.012, .076 - (z - .215) * .62))
        on = np.arange(len(h)) < len(h) * fizz
        self.D.set(np.stack([w * self.r * np.cos(self.a), w * self.r * np.sin(self.a), z], 1), np.where(on, size * (.0035 + .006 * h), 1e-5))


def foam(par=None, n=26, r=.05, seed=1):
    """A crown of foam. Returns set(k 0..1, t, base Vector)."""
    q = random.Random(seed)
    m = mat("fom", (.92, 1, .86), .5, coat=.3, sss=.3, emit=(.8, 1, .7), es=.08)
    O = [K.prim("uv_sphere", "fom", m, par, segments=20, ring_count=14) for _ in range(n)]
    A = [(q.uniform(0, 6.3), q.uniform(0, 1), q.uniform(.5, 1.2), q.uniform(-.6, 1)) for _ in O]

    def f(k, t=0., base=(0, 0, 0)):
        for i, (o, (a, d, s, z)) in enumerate(zip(O, A)):
            e = seg(k * 1.6 - .6 * i / n, 0, 1)
            o.location = (base[0] + 1.3 * r * d * math.cos(a) * e, base[1] + 1.3 * r * d * math.sin(a) * e, base[2] + (1.3 * r * z if z > 0 else 3 * r * z) * e)
            o.scale = (max(1e-3, r * .8 * s * e * (1 + .06 * math.sin(t * 8 + i))),) * 3
    return f
