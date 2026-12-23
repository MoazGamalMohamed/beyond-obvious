"""Kit of film 16: a night radio show for the sea.

The studio is the lamp room of an old lighthouse: curved walls of warm wood, tall windows over a black sea, a desk full of amber dials, a sign that says "on air". Burghi is the host (mustard jacket, big headphones), Ziad the sound engineer (dark green knitwear with a cream band, headphones round his neck).
The voice of caller 52 is always the same thing in the picture: a thin ribbon of gold light. The big whales sing in wide, slow bands of green."""
import math
import random

import bpy
import cast as C
import club as Q
import hotel as H_
import kit as K
import lake as L
import nerves as W
import numpy as np
import rain as R
import space3 as S3
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
MUST = lambda: mat("r_mu", (.62, .33, .025), .75, bump=.3, bscale=70, sss=.03)
BLACK = lambda: mat("r_bk", (.020, .018, .014), .35, coat=.5)
LEATH = lambda: mat("r_le", (.20, .075, .022), .55, coat=.4, bump=.2, bscale=40)
BRASS = lambda: mat("r_br", (.86, .50, .10), .28, .72, coat=.4)
CREAM = lambda: mat("r_cr", (.82, .74, .54), .5, coat=.3)
REDB = lambda: mat("r_rd", (.58, .020, .010), .16, coat=1.)
WOOD = lambda: mat("r_wd", (.30, .125, .038), .45, coat=.45, bump=.15, bscale=9, col2=(.20, .075, .022), cscale=2.2)
STEEL = lambda: mat("r_st", (.48, .49, .43), .3, .7)
AMBER = lambda es=2.4: mat("r_am%.1f" % es, (1, .62, .10), .4, emit=(1, .56, .09), es=es)
GREENL = lambda es=2.: mat("r_gl%.1f" % es, (.20, 1, .42), .4, emit=(.14, 1, .34), es=es)
DARKG = lambda: mat("r_dk", (.012, .030, .024), .4, coat=.5)


# ---------------------------------------------------------------- the two hosts
def phones(par, w=.36, r=.115, z=0., band=True):
    """Big headphones: two leather cushions with brass caps at x = ±w, a band over the top (half circle above z)."""
    for s in (-1, 1):
        K.prim("torus", "hph", LEATH(), par, loc=(s * w, 0, z), rot=(0, PI / 2, 0), major_radius=r * .80, minor_radius=r * .36, major_segments=40, minor_segments=16)
        K.prim("cylinder", "hph", BLACK(), par, loc=(s * (w + .035), 0, z), rot=(0, PI / 2, 0), radius=r * .92, depth=.05, vertices=40, bevel=.012)
        K.prim("cylinder", "hph", BRASS(), par, loc=(s * (w + .064), 0, z), rot=(0, PI / 2, 0), radius=r * .48, depth=.018, vertices=36, bevel=.006)
    if band:
        a = np.linspace(0, PI, 28)
        K.tube("hpb", [((w + .02) * math.cos(q), 0, z + .02 + (w + .06) * math.sin(q) * band) for q in a], .020, LEATH(), par)
        K.tube("hpb", [((w + .02) * math.cos(q), -.012, z + .04 + (w + .075) * math.sin(q) * band) for q in a], .007, BRASS(), par)


def burghi(jacket=True, head=True):
    """Burghi the radio host: a mustard jacket with black lapels, a red bow tie, big headphones. Objects: "rtie"."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if jacket:
        prof = [(.250, .030), (.300, .05), (.312, .19), (.302, .33), (.262, .425), (.215, .452), (.205, .44), (.250, .41), (.286, .32), (.294, .19)]
        n, m = 72, len(prof)
        v = [(r * math.sin(a) * 1., -r * math.cos(a) * .94, z) for r, z in prof for a in (lerp(.23, 2 * PI - .23, i / n) for i in range(n + 1))]
        K.mesh("rjk", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m - 1) for i in range(n)], MUST(), B)
        for s in (-1, 1):
            P = [(.235, .44, .02), (.300, .30, .085), (.317, .12, .03), (.306, .05, .012)]
            lv = []
            for r, z, w in P:
                for q in (0, 1):
                    a = .22 + w / .3 * q * 1.6
                    lv.append((s * (r + .012) * math.sin(a), -(r + .012) * math.cos(a) * .94, z))
            K.mesh("rlp", lv, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], BLACK(), B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        E = K.empty("rtie", (0, -.262, .425), B)
        for s in (-1, 1):
            K.mesh("rt", [(0, 0, .012), (s * .085, -.012, .046), (s * .085, -.012, -.046), (0, 0, -.012)], [(0, 1, 2, 3)], REDB(), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .022
        K.prim("uv_sphere", "rt", REDB(), E, radius=.021, segments=20, ring_count=12)
    if head:
        E = K.empty("rhp", (0, .02, .23), H)
        phones(E, .345, .125, 0., 1.)
    return b


def ziad(loc=(0, 0, 0), rot=0., ears=False):
    """Ziad the sound engineer: dark green knitwear with a cream band, dark trousers, headphones round his neck (ears=True: on his ears). S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m = K.pbr("z_knt", (.020, .115, .060), .9, bump=.7, bscale=90, sss=.04)
    m1, m2 = K.pbr("z_bnd", (.74, .62, .36), .9, bump=.7, bscale=90), K.pbr("z_trs", (.045, .036, .024), .8, bump=.25, bscale=60)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
        if "shirt" in n:
            o.data.materials.append(m1)
            k = len(o.data.materials) - 1
            zs = [p.center.z for p in o.data.polygons]
            a, b = min(zs), max(zs)
            for p in o.data.polygons:
                q = (p.center.z - a) / (b - a)
                if .50 < q < .57 or .61 < q < .635:
                    p.material_index = k
        if "snow_body" in n:
            o.data.materials.append(m)
            k = len(o.data.materials) - 1
            for p in o.data.polygons:
                if .14 < abs(p.center.x) < .60 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zrh", (0, 0, 0))
    if ears:
        phones(E, .115, .062, -.085, 1.05)
    else:
        e = K.empty("zrn", (0, -.02, -.262), E)
        e.rotation_euler = (1.25, 0, 0)
        phones(e, .105, .055, 0., -1.1)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.760)))
    return z


# ---------------------------------------------------------------- things
class Phone:
    """A round red telephone of 1935 with a dial and a cord; origin on the table, .30 wide, faces -y. ring(t, k) shakes it, lift(p, rot) puts the handset at p (own space) or back on the cradle (None)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., par=None, m=None):
        E = self.E = K.empty("tel", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        m = m or REDB()
        V.lathe("tl", [(0, 0), (.150, 0), (.158, .012), (.150, .030), (.105, .060), (.070, .110), (.060, .150), (.075, .170), (0, .172)], m, E, n=60, sy=.86)
        for sx in (-1, 1):
            for y in (-.022, .022):
                K.tube("tl", [(sx * .050, y, .160), (sx * .075, y, .185), (sx * .082, y * 1.5, .212)], .009, BRASS(), E)
        D = self.D = K.empty("tld", (0, -.106, .078), E)
        D.rotation_euler = (.85, 0, 0)
        K.prim("cylinder", "tl", CREAM(), D, radius=.062, depth=.012, vertices=60, bevel=.004)
        R_ = self.R = K.empty("tlr", (0, 0, .009), D)
        K.prim("cylinder", "tl", BRASS(), R_, radius=.055, depth=.006, vertices=60, bevel=.002)
        for i in range(10):
            a = .6 + i * .50
            K.prim("cylinder", "tl", BLACK(), R_, loc=(.041 * math.cos(a), .041 * math.sin(a), .003), radius=.0085, depth=.004, vertices=20)
        K.prim("cylinder", "tl", m, R_, loc=(0, 0, .003), radius=.020, depth=.005, vertices=30)
        H = self.H = K.empty("tlh", (0, 0, .232), E)
        K.tube("tl", [(-.115, 0, -.012), (-.09, 0, .010), (0, 0, .024), (.09, 0, .010), (.115, 0, -.012)], .017, m, H, [1.2, 1, .9, 1, 1.2])
        for sx in (-1, 1):
            V.lathe("tl", [(0, .012), (.020, .010), (.040, -.018), (.041, -.030), (.030, -.034), (0, -.030)], m, H, n=36).location = (sx * .122, 0, -.010)
        self.cu = K.tube("tlc", [(0, 0, 0)] * 14, .0075, BLACK(), E)
        self.lift()

    def ring(self, t, k=1.):
        """Shake while it rings (k 0..1); the handset jumps."""
        s = k * (math.sin(t * 2 * PI * 1.1) > -.35)
        self.E.rotation_euler.y = .035 * s * math.sin(t * 74)
        self.H.location = (.006 * s * math.sin(t * 61), 0, .232 + .012 * s * abs(math.sin(t * 47)))
        self.cord()

    def lift(self, p=None, rot=(0, 0, 0)):
        self.H.location, self.H.rotation_euler = p or (0, 0, .232), rot
        self.cord()

    def cord(self):
        a, b = Vector((-.06, .07, .03)), Vector(self.H.location) + self.H.rotation_euler.to_matrix() @ Vector((-.135, 0, -.035))
        n = len(self.cu.data.splines[0].bezier_points)
        d = (b - a).length
        for i, q in enumerate(self.cu.data.splines[0].bezier_points):
            u = i / (n - 1)
            c = a.lerp(b, u)
            c.z -= .10 * math.sin(PI * u) * min(1, .25 / max(d, .05))
            c.x += .016 * math.sin(i * 2.4) * (0 < i < n - 1) - .06 * math.sin(PI * u)
            c.y += .016 * math.cos(i * 2.4) * (0 < i < n - 1)
            c.z = max(c.z, .010)
            q.co = c


class Mic:
    """A big old microphone in a ring of springs on a stand; head at height h. Faces -y."""

    def __init__(self, loc=(0, 0, 0), h=.42, s=1., par=None):
        E = self.E = K.empty("mic", loc, par)
        E.scale = (s,) * 3
        V.lathe("mc", [(0, 0), (.085, 0), (.090, .012), (.055, .030), (.014, .042), (.012, h - .11), (0, h - .11)], BRASS(), E, n=44)
        P = self.P = K.empty("mch", (0, 0, h), E)
        K.prim("torus", "mc", BRASS(), P, rot=(PI / 2, 0, 0), major_radius=.108, minor_radius=.010, major_segments=60)
        for i in range(8):
            a = i * PI / 4 + PI / 8
            K.tube("mc", [((.062 + .046 * q) * math.cos(a) + .006 * (-1) ** k * math.sin(a), 0, (.062 + .046 * q) * math.sin(a) - .006 * (-1) ** k * math.cos(a)) for k, q in enumerate(np.linspace(0, 1, 8))], .0028, STEEL(), P)
        K.prim("cylinder", "mc", BLACK(), P, rot=(PI / 2, 0, 0), radius=.066, depth=.060, vertices=50, bevel=.012)
        for y in (-.032, .032):
            K.prim("cylinder", "mc", mat("r_grl", (.70, .56, .28), .3, 1., bump=1.2, bscale=120), P, loc=(0, y, 0), rot=(PI / 2, 0, 0), radius=.054, depth=.008, vertices=50, bevel=.003)


class Dial:
    """A round instrument with a needle, faces -y. set(k 0..1)."""

    def __init__(self, loc, r=.09, par=None, col=(1, .66, .18), es=.9, ticks=9):
        E = self.E = K.empty("dil", loc, par)
        K.prim("cylinder", "dl", BRASS(), E, rot=(PI / 2, 0, 0), radius=r * 1.12, depth=.030, vertices=60, bevel=.006)
        K.prim("cylinder", "dl", mat("r_dl%.2f%.1f" % (col[1], es), tuple(c * .8 for c in col), .5, emit=col, es=es), E, loc=(0, -.012, 0), rot=(PI / 2, 0, 0), radius=r, depth=.014, vertices=60)
        for i in range(ticks):
            a = lerp(-2.2, 2.2, i / (ticks - 1))
            K.prim("cube", "dl", BLACK(), E, loc=(r * .80 * math.sin(a), -.021, r * .80 * math.cos(a)), rot=(0, a, 0), scale=(r * .020, .002, r * .10), size=2)
        N = self.N = K.empty("dln", (0, -.024, 0), E)
        K.prim("cube", "dl", REDB(), N, loc=(0, 0, r * .30), scale=(r * .030, .002, r * .44), size=2)
        K.prim("cylinder", "dl", BLACK(), N, rot=(PI / 2, 0, 0), radius=r * .12, depth=.008, vertices=24)

    def set(self, k):
        self.N.rotation_euler.y = lerp(-2.2, 2.2, k)


def picture(name, png, w, h, par=None, es=.0, loc=(0, 0, 0), rot=(0, 0, 0), rough=.5):
    """An image from img/ on a plate that faces -y."""
    import os
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N = m.node_tree.nodes
    t = N.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", png), check_existing=True)
    b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    m.node_tree.links.new(t.outputs[0], b.inputs["Base Color"])
    if es:
        m.node_tree.links.new(t.outputs[0], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = es
    o = K.mesh(name, [(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], m, par, smooth=False, loc=loc)
    uv = o.data.uv_layers.new(name="u")
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = c
    o.rotation_euler = rot
    return o, b


class Air:
    """The sign over the desk: a wooden box with a lit glass, «on the air». set(k) = its light."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None, rot=0.):
        E = self.E = K.empty("air", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        K.prim("cube", "ar", WOOD(), E, loc=(0, .06, 0), scale=(.50, .065, .165), size=2, bevel=.03)
        _, self.b = picture("arp", "s16_air.png", .90, .25, E, 1., (0, -.008, 0))
        self.l = K.light("AREA", (0, -.18, 0), 0, (1, .42, .08), .6, (0, -3, -.6), E)
        self.l.visible_glossy = False

    def set(self, k):
        self.b.inputs["Emission Strength"].default_value = .05 + 1.5 * k
        self.l.data.energy = 14 * k


def beans(loc=(0, 0, 0), s=1., par=None, rot=0.):
    """A tin of beans: the sponsor of the show. Height .13."""
    E = K.empty("bea", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    K.prim("cylinder", "bn", STEEL(), E, loc=(0, 0, .065), radius=.047, depth=.13, vertices=48, bevel=.004)
    K.prim("cylinder", "bn", mat("r_bn", (.72, .30, .02), .45, coat=.5), E, loc=(0, 0, .065), radius=.0485, depth=.100, vertices=48)
    K.prim("cylinder", "bn", mat("r_bn2", (.05, .20, .06), .45, coat=.5), E, loc=(0, 0, .033), radius=.0492, depth=.026, vertices=48)
    q = random.Random(3)
    for i in range(5):
        a = -PI / 2 + (i - 2) * .30
        K.prim("uv_sphere", "bn", mat("r_bn3", (.60, .10, .02), .3, coat=.8), E, loc=(.049 * math.cos(a), .049 * math.sin(a), .075 + .012 * (-1) ** i), rot=(q.random(), 0, a), scale=(.006, .011, .008), segments=16, ring_count=10)
    return E


# ---------------------------------------------------------------- the studio
def desk(y=-.05, w=1.9, h=.80, seed=1, n=12):
    """The radio desk: a wooden front with two rows of dials and lamps towards us, a flat top. Heroes stand behind it (y > .45). Returns tick(t, busy): busy = how many call lamps are lit."""
    K.prim("cube", "dsk", WOOD(), None, loc=(0, y, h / 2), scale=(w / 2, .26, h / 2), size=2, bevel=.04)
    K.prim("cube", "dsk", LEATH(), None, loc=(0, y, h + .012), scale=(w / 2 + .03, .30, .018), size=2, bevel=.012)
    K.tube("dsk", [(-w / 2 - .02, y - .285, h + .010), (w / 2 + .02, y - .285, h + .010)], .010, BRASS())
    q = random.Random(seed)
    D = [Dial((x, y - .272, h * .62), .085, None, (1, .66, .18) if i % 2 else (.36, .95, .46), .55) for i, x in enumerate(np.linspace(-w * .36, w * .36, 5))]
    LM = []
    for i in range(n):
        x = lerp(-w * .42, w * .42, i / (n - 1))
        m = K.pbr("clm", (.5, .20, .03), .3, emit=(1, .50, .06), es=.05)
        K.prim("uv_sphere", "clm", m, None, loc=(x, y - .268, h * .28), radius=.024, segments=24, ring_count=14)
        K.prim("torus", "clm", BRASS(), None, loc=(x, y - .264, h * .28), rot=(PI / 2, 0, 0), major_radius=.030, minor_radius=.006, major_segments=30)
        LM.append((m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], q.random() * 6, q.random()))

    def tick(t, busy=.2, loud=0.):
        for i, d in enumerate(D):
            d.set(.35 + .22 * math.sin(t * (.9 + .3 * i) + i * 2) + .10 * math.sin(t * 7.3 + i) * (.3 + loud) + .2 * loud)
        for e, p, r in LM:
            e.default_value = 4. * (r < busy) * (.55 + .45 * math.sin(t * 6 + p)) + .04
    return tick


def nightsky(k=1., moon=(9, 15), y=60):
    """Dark green night over the sea, an amber strip at the horizon, stars."""
    H_.gradient((0, y, -40), (y * 4, 110), [(0, (.002, .010, .010)), (.355, (.010, .050, .040)), (.366, (.20, .13, .030)), (.40, (.030, .100, .065)), (.55, (.008, .050, .046)), (1, (.002, .014, .020))], k)
    q = random.Random(7)
    S = W.Dots(200, (1, .90, .66), 3.2, "str")
    S.set([(q.uniform(-1.4, 1.4) * y, y - 2, 1.5 + q.random() ** .8 * y * .8) for _ in range(200)], [q.choice((.05, .06, .08, .13)) * y / 40 for _ in range(200)])
    if moon:
        K.prim("uv_sphere", "moo", K.pbr("moo", (.9, .62, .22), .8, emit=(1, .66, .20), es=.80, bump=.2, bscale=.8), None, loc=(moon[0], y - 5, moon[1]), radius=y * .032, segments=50, ring_count=30)


class Sea:
    """The black-green sea at night, moving. h(x, y, t) = height; tick(t). amp scales the waves."""

    def __init__(self, amp=1., col=(.006, .050, .046), x=60., y0=-8., y1=56., z=0., n=210, m=190, rough=.10):
        self.a, self.z = amp, z
        X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
        self.Y = y0 + (y1 - y0) * Y ** 1.8
        self.X = X * (9 + (x - 9) * Y ** 1.3)
        f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]
        self.o = K.mesh("rsea", np.column_stack([self.X.ravel(), self.Y.ravel(), 0 * X.ravel()]).tolist(), f, mat("r_sea%.3f" % col[1], col, rough, coat=1., bump=.22, bscale=2.6), None)

    def h(self, x, y, t):
        s = np.sin
        return self.z + self.a * (.17 * s(.55 * x + .35 * y + .9 * t) + .11 * s(-.75 * x + .85 * y + 1.3 * t) + .050 * s(1.9 * x + 1.2 * y - 1.8 * t) + .026 * s(3.7 * x - 2.6 * y + 2.6 * t))

    def tick(self, t):
        self.o.data.vertices.foreach_set("co", np.column_stack([self.X.ravel(), self.Y.ravel(), self.h(self.X, self.Y, t).ravel()]).astype(np.float32).ravel())
        self.o.data.update()


def studio(k=1., seed=1, sign=True, r=2.75, bench=True, look=True):
    """The lamp room at night: a half circle of tall windows between wooden posts, shelves, a brass lamp, a rug; outside the sea and the moon. Actors at y = .5 .. 1.2 behind the desk. Returns tick(t, busy, loud, air)."""
    K.world((.030, .024, .014), 1)
    nightsky(1.1, (7, 17))
    SE = Sea(1.6, z=-9., y0=2, n=130, m=110)
    c = Vector((0, .3, 0))
    N = 9
    for i in range(N + 1):
        a = lerp(-.16, PI + .16, i / N)
        p = (c.x + r * math.cos(a), c.y + r * math.sin(a))
        K.prim("cube", "pst", WOOD(), None, loc=(*p, 1.45), rot=(0, 0, a), scale=(.075, .060, 1.45), size=2, bevel=.02)
        K.prim("cylinder", "pst", BRASS(), None, loc=(p[0] * .97, p[1] * .975, 1.02), radius=.012, depth=.0, vertices=8) if False else None
    A = np.linspace(-.16, PI + .16, 80)
    for z, h, d in ((.40, .42, .07), (.86, .035, .13), (2.72, .20, .08), (2.50, .03, .11)):
        v = []
        for a in A:
            for q, zz in ((r - d, z - h), (r - d, z + h), (r + d, z + h), (r + d, z - h)):
                v.append((c.x + q * math.cos(a), c.y + q * math.sin(a), zz))
        K.mesh("wal", v, [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for i in range(len(A) - 1) for j in range(4)], WOOD() if h > .1 else BRASS(), None, smooth=False)
    K.prim("cylinder", "flr", mat("r_fl", (.17, .070, .024), .35, coat=.5, bump=.15, bscale=4, col2=(.24, .105, .035), cscale=5), None, loc=(0, .3, -.03), radius=r + .1, depth=.06, vertices=90)
    K.prim("cylinder", "rug", mat("r_rg", (.030, .15, .080), .95, bump=.8, bscale=60, col2=(.045, .20, .10), cscale=9), None, loc=(0, .8, .006), radius=1.55, depth=.012, vertices=80)
    K.prim("torus", "rug", mat("r_rg2", (.62, .36, .05), .95, bump=.8, bscale=60), None, loc=(0, .8, .010), scale=(1, 1, .25), major_radius=1.42, minor_radius=.05, major_segments=90)
    K.prim("cylinder", "cei", WOOD(), None, loc=(0, .3, 2.95), radius=r + .1, depth=.06, vertices=90)
    tk = desk(seed=seed) if bench else (lambda *a: None)
    air = Air((0, 2.55, 2.28), .95) if sign else None
    lt = K.empty("lmp", (-1.25, 1.35, 2.92))                                     # a hanging lamp of brass
    K.tube("lm", [(0, 0, 0), (0, 0, -.42)], .008, BLACK(), lt)
    V.lathe("lm", [(.02, -.42), (.06, -.44), (.17, -.56), (.19, -.60), (.18, -.60), (.05, -.45)], mat("r_lg", (.02, .20, .09), .2, coat=1.), lt, n=50)
    K.prim("uv_sphere", "lm", AMBER(4.), lt, loc=(0, 0, -.56), radius=.052, segments=24, ring_count=14)
    q = random.Random(seed)
    for sx in (-1, 1):                                                          # shelves with records and tins
        E = K.empty("shl", (sx * 2.08, 1.35, 0))
        E.rotation_euler = (0, 0, -sx * 1.02)
        for z in (1.02, 1.42):
            K.prim("cube", "sh", WOOD(), E, loc=(0, 0, z), scale=(.42, .11, .014), size=2, bevel=.005)
            x = -.36
            while x < .34:
                if q.random() < .28:
                    beans((x + .05, 0, z + .014), .9, E, q.uniform(-.5, .5))
                    x += .13
                else:
                    w, h = q.uniform(.014, .034), q.uniform(.20, .27)
                    K.prim("cube", "sh", mat("r_bk%d" % (q.randrange(4)), ((.05, .20, .09), (.55, .26, .04), (.36, .05, .02), (.70, .58, .34))[q.randrange(4)], .7), E, loc=(x + w, 0, z + .014 + h / 2), rot=(0, q.choice((0, 0, .12)), 0), scale=(w, .085, h / 2), size=2, bevel=.004)
                    x += 2 * w + .006
    for loc, p, col, s in (((-1.5, -2.6, 2.6), 150, (1, .74, .38), 1.3), ((2.2, -1.8, 2.0), 62, (.36, 1, .62), 1.2), ((-1.2, 1.4, 2.25), 55, (1, .66, .26), .35), ((1.6, 2.2, 2.4), 60, (.40, 1, .66), .9)):
        K.light("AREA", loc, p * k, col, s, (0, .7, 1.0)).visible_glossy = False

    def tick(t, busy=.2, loud=0., on=1.):
        if look:
            SE.tick(t)
        tk(t, busy, loud)
        if air:
            air.set(on * (.92 + .08 * math.sin(t * 31) * math.sin(t * 3)))
    return tick


def lighthouse(loc=(0, 0, 0), s=1., lit=1.):
    """The old lighthouse from outside: a cream tower with green bands on a rock, a glass room at the top (its middle at z = 9.1). Returns (empty, beam(angle, k))."""
    E = K.empty("lho", loc)
    E.scale = (s,) * 3
    V.lathe("lh", [(1.55, -.4), (1.45, 0), (1.20, 2.8), (1.02, 5.6), (.92, 7.9), (0, 7.9)], mat("r_lw", (.70, .60, .40), .8, bump=.5, bscale=5, col2=(.58, .48, .30), cscale=2), E, n=70)
    for a, b in ((1.4, 2.7), (4.1, 5.4), (6.7, 7.6)):
        ra, rb = np.interp((a, b), (0, 2.8, 5.6, 7.9), (1.45, 1.20, 1.02, .92))
        V.lathe("lh", [(ra + .012, a), (rb + .012, b)], mat("r_lgb", (.025, .19, .095), .7, bump=.4, bscale=5), E, n=70)
    V.lathe("lh", [(0, 7.9), (1.32, 7.92), (1.34, 8.04), (0, 8.06)], LEATH(), E, n=60)
    K.prim("torus", "lh", BRASS(), E, loc=(0, 0, 8.52), major_radius=1.27, minor_radius=.022, major_segments=70)
    for i in range(18):
        a = i * PI / 9
        K.tube("lh", [(1.27 * math.cos(a), 1.27 * math.sin(a), 8.05), (1.27 * math.cos(a), 1.27 * math.sin(a), 8.52)], .012, BRASS(), E)
    g = K.pbr("lhg", (1, .72, .28), .3, emit=(1, .60, .16), es=2.1 * lit + .02, coat=.6)
    V.lathe("lh", [(.86, 8.06), (.86, 9.75)], g, E, n=60)
    for i in range(9):
        a = i * 2 * PI / 9
        K.prim("cube", "lh", WOOD(), E, loc=(.88 * math.cos(a), .88 * math.sin(a), 8.9), rot=(0, 0, a), scale=(.030, .040, .86), size=2)
    V.lathe("lh", [(1.06, 9.72), (1.08, 9.80), (.70, 10.25), (.12, 10.62), (.10, 10.85), (0, 10.90)], mat("r_lro", (.36, .055, .020), .5, coat=.4), E, n=60)
    P = K.light("POINT", (0, 0, 9.), 700 * lit * s * s, (1, .62, .22), .5, None, E)
    P.visible_glossy = False
    B = []
    for i in range(2):
        e = K.empty("lbe", (0, 0, 9.1), E)
        m = K.beam_mat("lbm", (1, .78, .36), .22, 1.4)
        o = K.prim("cone", "lbm", m, e, loc=(9.5, 0, 0), rot=(0, -PI / 2, 0), radius1=1.6, radius2=.16, depth=17.5, vertices=48)
        o.visible_shadow = False
        B.append((e, m))

    def beam(a, k=1.):
        for i, (e, m) in enumerate(B):
            e.rotation_euler = (0, .05, a + PI * i)
            K.beam_power(m, .22 * k)
    return E, beam


def rocks(c=(0, 0), r=3.4, n=16, seed=1, z=-.3, s=(.5, 1.5)):
    q = random.Random(seed)
    m = mat("r_rk", (.075, .062, .040), .9, bump=1.1, bscale=3, col2=(.12, .10, .060), cscale=1.4)
    for i in range(n):
        a, d = q.uniform(0, 2 * PI), r * math.sqrt(q.random())
        w = q.uniform(*s)
        o = L.blob(None, (c[0] + d * math.cos(a), c[1] + d * math.sin(a), z), w, m, seed * 50 + i, q.uniform(.5, .8), .35, 4)


def buoy(loc=(0, 0, 0), s=1., tel=True):
    """A fat buoy, amber and black-green, with a cage, a lamp and (tel) the red telephone in the cage. Deck at z = .55. Returns (empty, phone, lamp(k))."""
    E = K.empty("buo", loc)
    E.scale = (s,) * 3
    V.lathe("by", [(0, -.6), (.55, -.45), (.86, -.05), (.90, .20), (.84, .40), (.62, .52), (0, .55)], mat("r_by", (.70, .30, .015), .4, coat=.5, bump=.3, bscale=7, col2=(.60, .22, .012), cscale=3), E, n=70)
    V.lathe("by", [(.905, .10), (.912, .20), (.880, .32), (.86, .34)], DARKG(), E, n=70)
    for i in range(4):
        a = i * PI / 2 + PI / 4
        K.tube("by", [(.60 * math.cos(a), .60 * math.sin(a), .50), (.40 * math.cos(a), .40 * math.sin(a), 1.35), (.16 * math.cos(a), .16 * math.sin(a), 1.92)], .026, DARKG(), E)
    for z, r in ((1.30, .415), (1.92, .165)):
        K.prim("torus", "by", DARKG(), E, loc=(0, 0, z), major_radius=r, minor_radius=.022, major_segments=50)
    m = K.pbr("bylm", (1, .6, .14), .3, emit=(1, .52, .08), es=3)
    K.prim("uv_sphere", "by", m, E, loc=(0, 0, 2.02), scale=(.10, .10, .13), segments=30, ring_count=18)
    l = K.light("POINT", (0, 0, 2.08), 60, (1, .55, .12), .10, None, E)
    l.visible_glossy = False
    P = None
    if tel:
        K.prim("cylinder", "by", WOOD(), E, loc=(0, 0, .74), radius=.24, depth=.05, vertices=40, bevel=.01)
        K.prim("cylinder", "by", DARKG(), E, loc=(0, 0, .63), radius=.06, depth=.2, vertices=24)
        P = Phone((0, 0, .765), 1.35, 0, E)

    def lamp(k):
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .1 + 5 * k
        l.data.energy = 4 + 90 * k * s * s
    return E, P, lamp


# ---------------------------------------------------------------- the animals
BLUE = ((.050, .115, .120), (.105, .195, .185), (.30, .36, .27))                  # back, spots, belly
FIN = ((.050, .044, .034), (.075, .066, .050), (.62, .56, .40))
MIXED = ((.060, .090, .080), (.12, .15, .115), (.50, .48, .34))


class Herring:
    """A silver herring, .60 long, swims towards -x. bend(ph, amp); copy(loc) shares the mesh."""

    def __init__(self, s=1., loc=(0, 0, 0), rot=0., eyes=True):
        E = self.E = K.empty("her", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        n, m = 26, 34
        v = []
        for j in range(m):
            q = j / (m - 1)
            r = math.sin(PI * min(1, q * .90 + .06)) ** .72
            for i in range(n):
                a = 2 * PI * i / n
                v.append((-.28 + .50 * q, .034 * r * math.cos(a), .072 * r * math.sin(a) - .006 * math.sin(PI * q)))
        f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)]
        b = len(v)
        for y in (-.004, .004):
            v += [(.20, y, 0), (.32, y, .085), (.275, y, 0), (.32, y, -.085)]
        f += [(b, b + 1, b + 2, b + 3), (b + 7, b + 6, b + 5, b + 4)]
        b = len(v)
        for y in (-.003, .003):
            v += [(-.02, y, .066), (.05, y, .125), (.075, y, .058), (.06, y, -.055), (.10, y, -.10), (.11, y, -.045)]
        f += [(b, b + 1, b + 2), (b + 3, b + 4, b + 5), (b + 8, b + 7, b + 6), (b + 11, b + 10, b + 9)]
        self.V0 = np.array(v)
        self.o = K.mesh("her", v, f, None or herring_mat(), E)
        self.ey = []
        if eyes:
            for sd in (-1, 1):
                K.prim("uv_sphere", "hey", mat("r_ww", (.86, .80, .62), .15, coat=1.), E, loc=(-.215, sd * .024, .018), scale=(.021, .013, .021), segments=24, ring_count=14)
                p = K.prim("uv_sphere", "hey", BLACK(), E, loc=(-.219, sd * .034, .018), scale=(.012, .007, .012), segments=20, ring_count=12)
                self.ey.append(p)

    def bend(self, ph, amp=.03):
        w = self.V0.copy()
        q = np.clip((w[:, 0] + .20) / .5, 0, 1) ** 1.5
        w[:, 1] += amp * q * np.sin(ph - w[:, 0] * 7)
        self.o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        self.o.data.update()


def herring_mat():
    """Silver sides, a dark green back."""
    if "r_her" in bpy.data.materials:
        return bpy.data.materials["r_her"]
    m = K.pbr("r_her", (.62, .64, .54), .20, .55, coat=.8, bump=.35, bscale=70)
    nt = m.node_tree
    tc, sx, cr = (nt.nodes.new(q) for q in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB"))
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = -.08, .08
    nt.links.new(sx.outputs[2], mr.inputs[0])
    nt.links.new(mr.outputs[0], cr.inputs[0])
    e = cr.color_ramp
    e.elements[0].position, e.elements[0].color = .55, (.66, .68, .56, 1)
    e.elements[1].position, e.elements[1].color = .78, (.035, .13, .09, 1)
    nt.links.new(cr.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


class Tin:
    """A wind-up warship of painted tin, 1.6 long, nose at -x, waterline at z = 0. set(t, sp) turns its key and gun."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., col=0):
        E = self.E = K.empty("tin", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        c = ((.33, .36, .24), (.62, .42, .12), (.20, .30, .22))[col % 3]
        a, b, r = mat("t_a%d" % (col % 3), c, .35, .35, coat=.8), mat("t_b", (.70, .58, .34), .35, .3, coat=.8), mat("t_r", (.42, .07, .02), .35, .3, coat=.8)
        n = 30
        v = []
        for j in range(n):
            q = j / (n - 1)
            w = .20 * (math.sin(PI * min(1, q * .82 + .02)) ** .6)
            x = -.80 + 1.6 * q
            sh = .10 * (1 - q) ** 3
            v += [(x + .10 * (1 - q), 0, -.14), (x + .05 * (1 - q), -w * .75, -.10), (x, -w, .14 + sh), (x, w, .14 + sh), (x + .05 * (1 - q), w * .75, -.10)]
        K.mesh("tn", v, [(5 * j + i, 5 * j + (i + 1) % 5, 5 * j + 5 + (i + 1) % 5, 5 * j + 5 + i) for j in range(n - 1) for i in range(5)] + [(5 * n - 5, 5 * n - 4, 5 * n - 3, 5 * n - 2, 5 * n - 1)], a, E, smooth=False)
        K.tube("tn", [(-.80 + 1.6 * j / 29, -.205 * math.sin(PI * min(1, j / 29 * .82 + .02)) ** .6, .15 + .10 * (1 - j / 29) ** 3) for j in range(30)], .010, r, E)
        K.tube("tn", [(-.80 + 1.6 * j / 29, .205 * math.sin(PI * min(1, j / 29 * .82 + .02)) ** .6, .15 + .10 * (1 - j / 29) ** 3) for j in range(30)], .010, r, E)
        K.prim("cube", "tn", b, E, loc=(-.05, 0, .24), scale=(.24, .12, .10), size=2, bevel=.02)
        K.prim("cube", "tn", a, E, loc=(-.12, 0, .39), scale=(.11, .09, .06), size=2, bevel=.015)
        for x in (.04, .16):
            K.prim("cylinder", "tn", r, E, loc=(x, 0, .42), rot=(0, .15, 0), radius=.045, depth=.20, vertices=30, bevel=.006)
        K.tube("tn", [(-.14, 0, .44), (-.14, 0, .78)], .010, b, E)
        G = self.G = K.empty("tng", (-.42, 0, .22), E)
        K.prim("cylinder", "tn", b, G, radius=.085, depth=.09, vertices=30, bevel=.015)
        for y in (-.03, .03):
            K.tube("tn", [(0, y, .02), (-.26, y, .05)], .013, a, G)
        KY = self.K = K.empty("tnk", (.46, 0, .18), E)
        K.prim("cylinder", "tn", BRASS(), KY, loc=(0, 0, .09), radius=.014, depth=.18, vertices=20)
        for y in (-1, 1):
            K.prim("torus", "tn", BRASS(), KY, loc=(0, y * .055, .22), rot=(0, PI / 2, 0), major_radius=.052, minor_radius=.014, major_segments=30)

    def set(self, t, sp=3.):
        self.K.rotation_euler.z = t * sp
        self.G.rotation_euler.z = .5 * math.sin(t * .8)


class Whale:
    """A big baleen whale, 12 long at s = 1 (nose at -x), blue or fin or both: a flat broad head, folds under the throat, a small fin far back, flukes. bend(ph, amp, turn, jaw). look(x, z) moves the eyes.
    .eye(side) = place of the eye in its own space."""

    def __init__(self, s=1., col=BLUE, seed=1, loc=(0, 0, 0), rot=0., face=True):
        E = self.E = K.empty("wha", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        n, m = 72, 150
        X = np.linspace(0, 1, m)
        w = np.interp(X, (0, .02, .06, .14, .26, .42, .60, .78, .90, .97, 1), (.02, .20, .42, .68, .84, .86, .68, .38, .19, .115, .08))
        up = np.interp(X, (0, .02, .06, .14, .26, .42, .60, .78, .90, .97, 1), (.02, .08, .16, .34, .62, .74, .62, .42, .25, .16, .10))
        dn = np.interp(X, (0, .02, .06, .14, .26, .42, .60, .78, .90, .97, 1), (.02, .16, .34, .62, .80, .78, .58, .34, .20, .13, .10))
        w, up, dn = (np.convolve(np.pad(a, 3, "edge"), np.ones(7) / 7, "valid") for a in (w, up, dn))
        A = np.linspace(0, 2 * PI, n, endpoint=False)
        V_, C_ = [], []
        q = np.random.default_rng(seed)
        cb, cs, cw = (np.array(c) for c in col)
        for x, a, b, d in zip(X, w, up, dn):
            for g in A:
                c_, s_ = math.cos(g), math.sin(g)
                z = (b if s_ > 0 else d) * abs(s_) ** .86 * (1 if s_ > 0 else -1)
                y = a * abs(c_) ** .86 * (1 if c_ > 0 else -1)
                fold = (s_ < -.05) * max(0, min(1, (.56 - x) / .12)) * min(1, x / .04)
                rr = 1 - .030 * fold * (.5 + .5 * math.cos(g * 34))
                V_.append((-6 + 11.2 * x, y * rr, z * rr))
                nz = K.fbm(x * 26, g * 3.1, seed, 3)
                k = min(1, max(0, (nz - .02) * 5))
                e = min(1, max(0, (-s_ - .18 - .20 * K.fbm(x * 6, g, seed + 4, 2)) * 3.4)) * (.35 + .65 * (x < .66))
                C_.append(tuple((cb * (1 - k) + cs * k) * (1 - e) + (cw * (1 - .35 * fold * (.5 - .5 * math.cos(g * 34)))) * e) + (1,))
        f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)]
        dk = tuple(cb * .85) + (1,)

        def fin(P, half, k=12, g=14):
            """A flat fin along the centre line P with half widths (vectors)."""
            b0 = len(V_)
            for p, h, th in zip(P, half, np.linspace(1, .15, len(P))):
                for i in range(g):
                    a = 2 * PI * i / g
                    v = Vector(p) + Vector(h[0]) * math.cos(a) + Vector(h[1]) * math.sin(a) * th
                    V_.append(tuple(v))
                    C_.append(dk)
            for j in range(len(P) - 1):
                for i in range(g):
                    f.append((b0 + j * g + i, b0 + (j + 1) * g + i, b0 + (j + 1) * g + (i + 1) % g, b0 + j * g + (i + 1) % g))
            return range(b0, len(V_))
        self.fl = []
        for sd in (-1, 1):
            u = np.linspace(0, 1, 12)
            fin([(4.95 + .95 * a ** 1.5, sd * 1.75 * a, 0) for a in u], [((.44 * (1 - a ** 2.6) + .03, 0, 0), (0, 0, .055)) for a in u])
            self.fl.append(fin([(-2.65 + .95 * a, sd * (.70 + 1.15 * a), -.42 - .28 * a) for a in u], [((.24 * (1 - a ** 3) + .03, 0, 0), (0, .02, .055)) for a in u]))
        u = np.linspace(0, 1, 8)
        fin([(2.75 + .32 * a, 0, .38 + .34 * a) for a in u], [((.24 * (1 - a) + .02, 0, 0), (0, .035, 0)) for a in u])
        self.V0 = np.array(V_)
        mt = K.pbr("whs", cb.tolist(), .42, coat=.55, bump=.25, bscale=5, sss=.03)
        vc = mt.node_tree.nodes.new("ShaderNodeVertexColor")
        vc.layer_name = "Col"
        mt.node_tree.links.new(vc.outputs[0], mt.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
        o = self.o = K.mesh("wha", self.V0.tolist(), f, mt, E)
        ca = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        ca.data.foreach_set("color", np.array(C_, np.float32).ravel())
        self.EY, self.MO = [], []
        if face:
            for sd in (-1, 1):
                e = K.empty("wey", (-4.10, sd * .735, -.16), E)
                e.rotation_euler = (0, 0, 0 if sd < 0 else PI)
                K.prim("uv_sphere", "we", mat("r_wl", tuple(cb * .55), .5, coat=.6), e, scale=(.165, .075, .125), segments=36, ring_count=20)
                K.prim("uv_sphere", "we", mat("r_ww", (.86, .80, .62), .15, coat=1.), e, loc=(0, -.030, 0), scale=(.112, .062, .084), segments=36, ring_count=20)
                p = K.empty("wpu", (0, -.066, 0), e)
                K.prim("uv_sphere", "we", mat("r_wi", (.42, .19, .03), .1, coat=1.), p, scale=(.058, .030, .058), segments=30, ring_count=18)
                K.prim("uv_sphere", "we", BLACK(), p, loc=(0, -.016, 0), scale=(.034, .020, .034), segments=24, ring_count=14)
                K.prim("uv_sphere", "we", mat("r_wg", (1, 1, .9), .1, emit=(1, 1, .85), es=2.5), p, loc=(-.018, -.034, .020), radius=.011, segments=16, ring_count=10)
                li = K.prim("uv_sphere", "we", mat("r_wl", tuple(cb * .55), .5, coat=.6), e, loc=(0, -.012, .062), scale=(.135, .090, .060), segments=36, ring_count=20)
                self.EY.append((e, p, li))
                P = [(-5.93, sd * .10, .02), (-5.60, sd * .36, .00), (-5.05, sd * .585, -.04), (-4.55, sd * .705, -.13), (-4.22, sd * .755, -.27), (-4.02, sd * .775, -.36)]
                K.tube("wmo", P, .022, mat("r_wm", tuple(cb * .35), .7), E, [.4, 1, 1.1, 1.1, 1, .3])
        self.bend(0, 0)

    def bend(self, ph, amp=.4, turn=0., fins=0.):
        w = self.V0.copy()
        q = np.clip((w[:, 0] + 1.5) / 7, 0, 1) ** 2
        w[:, 2] += amp * 1.6 * q * np.sin(ph - w[:, 0] * .28) - amp * .10 * np.sin(ph + .6) * np.clip(-w[:, 0] - 1, 0, 9)
        a = turn * np.clip((w[:, 0] + 2) / 7, -1, 1) ** 2 * np.sign(w[:, 0] + 2)
        w[:, 1] += 1.6 * a
        for sd, r in zip((-1, 1), self.fl):
            r = list(r)
            d = np.abs(w[r, 1]) - .7
            w[r, 2] += (.22 * math.sin(ph * .5) + fins) * d
        self.o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        self.o.data.update()

    def eye(self, sd):
        return tuple(self.EY[0 if sd < 0 else 1][0].location)

    def look(self, x=0., z=0., lid=0., wide=0.):
        """lid 0 open .. 1 shut."""
        for (e, p, li), sd in zip(self.EY, (-1, 1)):
            p.location = (.045 * x * -sd * -1, -.066 + .012 * abs(x), .028 * z)
            li.location = (0, -.012 - .022 * lid, .062 + .02 * wide - .050 * lid)


def fan_glow(ph):
    return .5 + .5 * math.sin(ph)


class Voice:
    """The voice of caller 52: a ribbon of gold light along a path. set(path (n,3), t, amp, width, k): the wave runs along it; k(u) = 0..1 how much is there (function or number)."""

    def __init__(self, n=220, col=(1, .47, .035), es=1.35, name="voi", side=(0, 0, 1)):
        self.n, self.side = n, np.array(side, float)
        f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]
        self.o = K.mesh(name, [(i * .01, 0, z) for i in range(n) for z in (0, .01)], f, K.pbr(name, col, .4, emit=col, es=es), None)
        self.o.visible_shadow = False
        self.u = np.linspace(0, 1, n)

    def set(self, P, t, amp=.15, width=.03, k=1., waves=9., speed=5.):
        P = np.asarray(P, float)
        if len(P) != self.n:
            s = np.linspace(0, len(P) - 1, self.n)
            P = np.column_stack([np.interp(s, np.arange(len(P)), P[:, i]) for i in range(3)])
        u = self.u
        g = np.array([k(a) for a in u]) if callable(k) else np.full(self.n, float(k))
        w = P + self.side * (amp * g * np.sin(u * waves * 2 * PI - t * speed) * (.65 + .35 * np.sin(u * 5 - t * 1.3)))[:, None]
        h = self.side * (width * np.clip(g, 0, 1) * (.7 + .3 * np.sin(u * 40 - t * 3)))[:, None]
        co = np.empty((2 * self.n, 3), np.float32)
        co[0::2], co[1::2] = w - h, w + h
        self.o.data.vertices.foreach_set("co", co.ravel())
        self.o.data.update()


def deep(k=1., look="green", snow=300, box=((-12, 12), (-3, 24), (-6, 8)), far=60, floor=None):
    """Open water. look: green | gold | jade | dusk. Returns tick(t)."""
    G = {"green": ([(0, (.000, .010, .010)), (.30, (.002, .040, .036)), (.58, (.006, .13, .10)), (1, (.05, .36, .22))], (.45, 1, .70)),
         "gold": ([(0, (.004, .016, .010)), (.34, (.030, .060, .020)), (.50, (.34, .19, .025)), (.66, (.030, .13, .065)), (1, (.03, .26, .15))], (1, .78, .36)),
         "jade": ([(0, (.002, .030, .026)), (.35, (.010, .13, .085)), (.62, (.05, .34, .20)), (1, (.40, .66, .36))], (.70, 1, .72)),
         "dusk": ([(0, (.006, .008, .006)), (.36, (.050, .030, .010)), (.52, (.30, .11, .014)), (.70, (.10, .080, .026)), (1, (.02, .12, .085))], (1, .60, .24))}[look]
    K.world(tuple(c * 1.1 for c in G[0][1][1]), 1)
    H_.gradient((0, far, -far * .45), (far * 4, far), G[0], k)
    K.light("AREA", (0, 5, 22), 4200 * k, G[1], 8, (0, 9, 0)).visible_glossy = False
    D = W.Dots(snow, tuple(min(1, c * 1.05) for c in G[1]), .9, "sno")
    q = np.random.default_rng(5)
    P = np.column_stack([q.uniform(*b, snow) for b in box])

    def tick(t):
        D.set(P + np.column_stack([.3 * np.sin(t * .4 + P[:, 1]), 0 * P[:, 0], .12 * np.sin(t * .3 + P[:, 0])]), .010 + .0009 * np.clip(P[:, 1], 0, 30))
    return tick


def key(k=1., tgt=(0, 0, 1.), warm_=(1, .80, .50), cool=(.36, 1, .70)):
    """Light on the actors."""
    x, y, z = tgt
    for loc, p, c, s in (((-2.4, -3.0, 2.4), 150, warm_, 1.5), ((2.8, -2.0, 1.2), 60, cool, 1.4), ((.8, 3.2, 2.6), 130, cool, 1.6)):
        K.light("AREA", (x + loc[0], y + loc[1], z + loc[2]), p * k, c, s, tgt).visible_glossy = False
