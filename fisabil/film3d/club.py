"""Kit of film 13: a grand club on the sea floor, its doorman, and the oldest guests of the sea."""
import math
import os
import random

import bpy
import cast as C
import grove as G
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import rain as R
import sea5 as Z5
import space3 as S3
import tambora as TB
import villa as V
from f1215_ponds import Jelly, Polyp
from mathutils import Matrix, Vector
from sea4 import tag_plane

PI = math.pi
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
seg, ease, lerp = K.seg, K.ease, K.lerp
WINE, GREEN, AMBER, BRASS = (.26, .012, .020), (.008, .070, .045), (1, .56, .14), (.95, .56, .18)
mat = R.mat
GOLD = lambda: mat("c_gol", (1, .58, .17), .24, .92, emit=(1, .42, .06), es=.045)
VELV = lambda: mat("c_vel", WINE, .85, bump=.25, bscale=60, sss=.05)
MARB = lambda: mat("c_mar", (.006, .050, .034), .10, coat=.9, col2=(.020, .135, .090), cscale=1.3)
NUM = lambda: mat("c_num", (1, .60, .14), .30, .35, emit=(1, .42, .06), es=.45)
BLACK = lambda: mat("c_blk", (.010, .012, .014), .3, coat=.6)
IVORY = lambda: mat("c_ivo", (.86, .76, .54), .45, coat=.3)
LAMP = lambda es=3.5: mat("c_lmp%.1f" % es, (1, .74, .36), .4, emit=(1, .58, .18), es=es)


def box(loc, s, m, par=None, rot=(0, 0, 0), bev=.01):
    return K.prim("cube", "cb", m, par, loc=loc, rot=rot, scale=s, size=2, bevel=bev)


# ---------------------------------------------------------------- the two
def burghi():
    """Burghi the doorman: a tall wine-red hat with a gold band and a shell on it, gold shoulder boards, two rows of buttons."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    E = K.empty("dhat", (.0, .02, .425), H)
    E.rotation_euler = (-.07, .09, 0)
    V.lathe("dh", [(.30, .000), (.315, .008), (.30, .020), (.196, .022), (.190, .05), (.196, .20), (.214, .33), (.205, .350), (.10, .356), (0, .356)], VELV(), E, n=70)
    K.prim("cylinder", "dh", GOLD(), E, loc=(0, 0, .055), radius=.200, depth=.050, vertices=70, bevel=.006)
    shell(E, (0, -.205, .105), .072)
    for s in (-1, 1):
        o = K.prim("uv_sphere", "ep", GOLD(), B, loc=(s * .215, -.01, .405), scale=(.085, .080, .026), segments=34, ring_count=16)
        o.rotation_euler = (0, s * .45, 0)
        for i in range(9):
            a = -1.3 + 2.6 * i / 8
            K.tube("ep", [(s * (.225 + .070 * math.cos(a)), -.01 + .078 * math.sin(a), .385), (s * (.235 + .076 * math.cos(a)), -.01 + .084 * math.sin(a), .335)], .008, GOLD(), B)
        for i in range(3):
            K.prim("uv_sphere", "bu", GOLD(), B, loc=(s * .085, -.268 - .020 * i, .40 - .075 * i), radius=.019, segments=18, ring_count=12)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the evening: a dark green dinner jacket, black trousers, an amber bow tie. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_din", (.010, .105, .062), .60, bump=.2, bscale=80, sss=.04), K.pbr("z_trb", (.018, .020, .024), .7, bump=.2, bscale=70)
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
    E = K.empty("zbt", (0, 0, 0))
    bt = K.pbr("bow", (.92, .42, .03), .5, bump=.2, bscale=60)
    n = 40
    K.tube("zb", [(.082 * math.cos(2 * PI * i / n), .088 * math.sin(2 * PI * i / n), 0) for i in range(n + 1)], .013, IVORY(), E)
    for s in (-1, 1):
        K.prim("cone", "zb", bt, E, loc=(s * .034, -.106, -.004), rot=(0, -s * PI / 2, 0), scale=(1, .5, 1), radius1=.034, radius2=.007, depth=.066, vertices=24)
    K.prim("uv_sphere", "zb", bt, E, loc=(0, -.110, -.004), radius=.013, segments=16, ring_count=10)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .012, 1.478)))
    return z


def lens(par=None, s=1.):
    """The magnifying glass; the glass is at the origin, it looks along y."""
    E = K.empty("lens", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("torus", "ln", GOLD(), E, rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.011, major_segments=70)
    K.prim("uv_sphere", "ln", mat("c_gls", (.75, 1, .92), .02, coat=1., alpha=.10), E, scale=(.10, .012, .10), segments=50, ring_count=24)
    K.prim("cylinder", "ln", G.WOOD(), E, loc=(0, 0, -.195), radius=.015, depth=.17, vertices=24, bevel=.004)
    return E


def card(par=None, s=1., png="s13_card.png"):
    E = K.empty("card", (0, 0, 0), par)
    E.scale = (s,) * 3
    box((0, .004, 0), (.165, .003, .105), GOLD(), E, bev=.002)
    tag_plane("crd", IMG + "/" + png, .16, .10, E).location.y = -.002
    return E


def bu(T, t, lt, b, x=0., y=0., rot=0., z=0., **k):
    """Burghi at a place, talking when it is his line."""
    b.location, b.rotation_euler = (x, y, z), (0, 0, rot)
    C.act(t, T.amp(t, "B"), **k)


def zi(T, t, z, L=None, R_=None, u=1., wob=0., **k):
    """Ziad: hands go from hanging to (L, R_), the face talks, the bow tie follows."""
    from m001_knock import hands
    H = (K.HANG["L"], K.HANG["R"])
    hands(z, H, (L or H[0], R_ or H[1]), u, wob)
    K.face(z, jaw=T.amp(t, "Z"), **k)
    S3.wear(z)


# ---------------------------------------------------------------- the house
def shell(par, loc, r, m=None, ribs=9, rot=(0, 0, 0), deep=.28):
    """A scallop that faces -y, hinge below."""
    na, nr = ribs * 10 + 1, 18
    v = []
    for j in range(nr):
        q = j / (nr - 1)
        for i in range(na):
            a = lerp(-1.18, 1.18, i / (na - 1))
            w = abs(math.cos(PI * ribs * (i / (na - 1))))
            e = r * q * (1 + .05 * w * q) * (1 - .10 * (abs(a) / 1.18) ** 4)
            v.append((e * math.sin(a), -r * deep * math.sin(PI * min(1, q * .92 + .04)) * (.80 + .20 * w) - .012 * r * w, e * math.cos(a)))
    o = K.mesh("shl", v, [(j * na + i, j * na + i + 1, (j + 1) * na + i + 1, (j + 1) * na + i) for j in range(nr - 1) for i in range(na - 1)], m or GOLD(), par, True, loc)
    o.modifiers.new("t", "SOLIDIFY").thickness = .02 * r
    o.rotation_euler = rot
    return o


def curtain(x0, x1, y, z1=5.2, m=None, folds=2.4, seed=1, amp=.13, z0=0.):
    """Heavy velvet in folds."""
    n, k = max(30, int((x1 - x0) * 34)), 14
    v = []
    for j in range(k):
        z = lerp(z0, z1, j / (k - 1))
        for i in range(n):
            x = lerp(x0, x1, i / (n - 1))
            p = x * folds * 2 * PI + .9 * math.sin(x * 1.7 + seed) + .15 * math.sin(z * 1.3 + x)
            v.append((x + .02 * math.sin(p * 2), y - amp * (1 - .25 * j / k) * (.5 + .5 * math.sin(p)) ** 1.4, z))
    return K.mesh("cur", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(k - 1) for i in range(n - 1)], m or VELV())


def column(x, y, h=5., r=.26, par=None):
    """Dark green marble with brass flutes and a shell on top."""
    E = K.empty("col", (x, y, 0), par)
    V.lathe("cl", [(r * 1.5, 0), (r * 1.5, .16), (r * 1.15, .22), (r, .30), (r * .92, h - .5), (r * 1.1, h - .4), (r * 1.6, h - .1), (r * 1.6, h)], MARB(), E, n=50)
    for i in range(10):
        a = 2 * PI * i / 10
        K.prim("cylinder", "cl", GOLD(), E, loc=(r * .96 * math.cos(a), r * .96 * math.sin(a), h / 2 - .05), radius=.016, depth=h - .8, vertices=12)
    for z in (.25, h - .42):
        K.prim("torus", "cl", GOLD(), E, loc=(0, 0, z), major_radius=r * 1.10, minor_radius=.035, major_segments=50)
    return E


def sconce(x, y, z, s=1., watt=26, par=None):
    """A lamp in the shape of a shell."""
    shell(par, (x, y, z), .30 * s, LAMP(2.6), 9)
    shell(par, (x, y + .04 * s, z - .03 * s), .34 * s, GOLD(), 9)
    if watt:
        K.light("POINT", (x, y - .32 * s, z + .25 * s), watt, (1, .62, .26), .15, None, par).visible_glossy = False


def floor(size=(16, 14), y=3., inlay=True):
    K.prim("cube", "fl", MARB(), None, loc=(0, y, -.05), scale=(size[0], size[1], .05), size=2)
    if inlay:
        for r in (1.5, 1.62, 3.2):
            K.prim("torus", "fl", GOLD(), None, loc=(0, .2, .001), scale=(1, 1, .12), major_radius=r, minor_radius=.012, major_segments=120)
        for i in range(16):
            a = 2 * PI * i / 16
            box((2.41 * math.cos(a), .2 + 2.41 * math.sin(a), .001), (.78, .008, .0015), GOLD(), None, (0, 0, a), 0)


def lights(k=1., tgt=(0, 0, 1.), key=(-2.7, -3.8, 3.4), rim=(.20, .92, .74)):
    K.light("AREA", key, 250 * k, (1, .82, .56), 1.7, tgt).visible_glossy = False
    K.light("AREA", (2.9, 2.4, 3.0), 190 * k, rim, 1.6, tgt).visible_glossy = False
    K.light("AREA", (.4, 1.0, 4.8), 230 * k, (1, .60, .24), 2.2, (0, .4, 0)).visible_glossy = False


def bubbles(n=46, box_=((-3.4, 3.4), (-1.0, 3.0), (0, 3.6)), seed=1, sp=.35):
    """Pearls of air that rise all the time: we are under water. Returns set(t)."""
    q = np.random.default_rng(seed)
    D = W.Dots(n, (.62, .95, .82), .28, "bub")
    X, r, p, v = q.uniform([b[0] for b in box_], [b[1] for b in box_], (n, 3)), q.uniform(.005, .018, n), q.random(n), q.uniform(.7, 1.3, n)
    h = box_[2][1] - box_[2][0]

    def f(t):
        k = (t * sp * v / h + p) % 1
        P = X.copy()
        P[:, 0] += .05 * np.sin(k * 25 + p * 9)
        P[:, 2] = box_[2][0] + h * k
        D.set(P, r * np.sin(np.minimum(1, k * 6 + .1) * PI / 2) * np.minimum(1, (1 - k) * 8))
    return f


def hall(k=1., y=3.6, window=False, lamps=True, xs=(-4.4, -2.2, 2.2, 4.4), seed=1, tgt=(0, 0, 1.)):
    """The great hall: marble with brass inlay, velvet, columns, shell lamps; window = a round view into the sea in the middle. Returns set(t)."""
    K.world((.030, .024, .016), 1)
    floor()
    if window:
        curtain(-9, -1.75, y, seed=seed)
        curtain(1.75, 9, y, seed=seed + 1)
        K.prim("torus", "wn", GOLD(), None, loc=(0, y - .05, 2.1), rot=(PI / 2, 0, 0), major_radius=1.72, minor_radius=.10, major_segments=100)
        for i in range(12):
            a = 2 * PI * i / 12
            K.prim("cylinder", "wn", GOLD(), None, loc=(.86 * math.cos(a), y - .03, 2.1 + .86 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius=.018, depth=1.72, vertices=10)
        shaft(y + 6)
        for o_ in (box((0, y + .02, 4.9), (1.9, .05, 1.0), MARB()), box((0, y + .02, -.2), (1.9, .05, .55), MARB())):
            o_.name = "wl"
    else:
        curtain(-9, 9, y, seed=seed)
    for x in xs:
        column(x, y - .45)
        if lamps:
            sconce(x, y - .86, 2.0, 1., 20 * k)
    lights(k, tgt)
    for x in (-3.3, 0, 3.3):                                  # foot lights on the velvet
        K.light("AREA", (x, y - 1.0, .12), 34 * k, (1, .60, .26), 1.0, (x, y + .3, 2.6)).visible_glossy = False
    return bubbles(seed=seed)


def shaft(y=40, z=-20, w=(220, 80), k=1.):
    """The open sea far behind: deep green blue, light from above."""
    H_.gradient((0, y, z * y / 40), (w[0] * y / 40, w[1] * y / 40), [(0, (.002, .022, .022)), (.30, (.006, .075, .070)), (.55, (.02, .24, .19)), (1, (.12, .60, .42))], 1. * k)


def seabed(k=1., seed=2., far=40, tgt=(0, 0, 1.), col=(.34, .30, .17), flat=2., rocks=10, clear=1.6, amp=1.):
    """Outside the club: ripples of olive sand, dark rocks, a green depth. Returns set(t)."""
    K.world((.008, .055, .048), 1)
    shaft(far)
    h = lambda x, y: amp * min(1, max(0, (math.hypot(x, y) - flat) / 6)) * (.8 * K.fbm(x * .2 + seed, y * .2, 0, 4) + .15) + .016 * math.sin(3 * y + 7 * K.fbm(x * .3, y * .3, seed, 2))
    K.terrain("sbd", K.pbr("sbd", col, .95, bump=.5, bscale=14, col2=tuple(c * .65 for c in col), cscale=1.2), (60, 40), 190, lambda x, y: h(x, y + 12)).location = (0, 12, 0)
    q = random.Random(int(seed * 10))
    for i in range(rocks):
        x, y = q.choice((-1, 1)) * q.uniform(clear + 1, 8), q.uniform(1.5, 12)
        o = R.rock(None, q.uniform(.3, 1.), i, (.05, .075, .055), sub=4)
        o.location = (x, y, h(x, y))
    K.light("SUN", (0, 0, 9), 1.9 * k, (.60, 1, .80), .08, None).rotation_euler = (.35, .28, 0)
    lights(k, tgt)
    return bubbles(60, ((-6, 6), (-1.4, 8), (0, 5)), int(seed), .4)


class Rope:
    """Two brass posts and a velvet rope between them. set(open 0..1, t)."""

    def __init__(self, a=(-.8, -.3, 0), b=(.8, -.3, 0), posts=True):
        self.a, self.b = Vector(a), Vector(b)
        if posts:
            for p in (a, b):
                V.lathe("pst", [(0, 1.02), (.035, 1.01), (.05, .96), (.035, .91), (.020, .89), (.020, .06), (.05, .05), (.15, .03), (.16, 0)], GOLD(), K.empty("pst", p), n=40)
        self.o = K.tube("rop", [(0, 0, 0)] * 9, .030, VELV())
        self.set(0)

    def set(self, open_=0., t=0., pull=None):
        a, b = self.a + Vector((0, 0, .86)), self.b + Vector((0, 0, .86))
        e = b.lerp(a + Vector((.04, -.03, -.62)), ease(open_)) if pull is None else Vector(pull)
        for i, p in enumerate(self.o.data.splines[0].bezier_points):
            u = i / 8
            q = a.lerp(e, u)
            q.z -= .26 * math.sin(PI * u) * (1 - .6 * open_) * (0 if pull is not None else 1)
            q.y += .02 * math.sin(t * 2.2 + u * 5)
            p.co = q


class Door:
    """The front of the club: two marble columns, a brass scallop as high as three men that opens in two halves, a sign, lamps, steps."""

    def __init__(self, loc=(0, 2.6, 0), sign=True):
        E = self.E = K.empty("dor", loc)
        for x in (-2.2, 2.2):
            column(x, 0, 4.4, .30, E)
            sconce(x, -.42, 2.0, 1.15, 34, E)
        box((0, .5, 2.6), (5.2, .30, 2.6), MARB(), E)
        box((0, -.05, 4.55), (2.9, .55, .17), GOLD(), E, bev=.03)
        for i in range(3):
            box((0, -.55 - .30 * i, .15 - .06 * i), (1.9 + .16 * i, .32, .04), MARB(), E, bev=.01)
        dark = K.prim("cylinder", "dk", mat("inl", (.42, .030, .020), .8, bump=.6, bscale=9, emit=(1, .16, .02), es=.10), E, loc=(0, .19, 1.75), rot=(PI / 2, 0, 0), radius=1.50, depth=.02, vertices=80)
        self.L = []
        for s in (-1, 1):                                     # two halves of the scallop, hinged outside
            h = K.empty("hng", (s * 1.60, .12, 0), E)
            na, nr = 46, 18
            v = []
            for j in range(nr):
                q = j / (nr - 1)
                for i in range(na):
                    a = s * 1.22 * i / (na - 1)
                    w = abs(math.cos(PI * 5 * i / (na - 1)))
                    e = 3.3 * q * (1 + .035 * w * q) * (1 - .30 * (abs(a) / 1.22) ** 2.4)
                    v.append((e * math.sin(a) * .78 - s * 1.60, -.55 * math.sin(PI * min(1, q * .92 + .04)) * (.82 + .18 * w), e * math.cos(a) + .18))
            o = K.mesh("dsh", v, [(j * na + i, j * na + i + 1, (j + 1) * na + i + 1, (j + 1) * na + i) for j in range(nr - 1) for i in range(na - 1)], GOLD(), h)
            o.modifiers.new("t", "SOLIDIFY").thickness = .03
            K.prim("torus", "dsh", GOLD(), h, loc=(-s * 1.42, -.60, 1.35), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.022, major_segments=40)
            self.L.append(h)
        if sign:
            S = K.empty("sgn", (0, -.62, 4.95), E)
            box((0, .05, 0), (1.62, .05, .40), GOLD(), S, bev=.03)
            tag_plane("sgn", IMG + "/s13_club.png", 1.52, .33, S).location.y = -.012
            K.light("AREA", (0, -1.6, 1.0), 40, (1, .74, .42), .9, (0, 0, 0), S).visible_glossy = False
        self.glow = K.light("AREA", (0, .1, 1.8), 0, (1, .55, .18), 1.4, (0, -4, 1.0), E)
        self.glow.visible_glossy = False

    def set(self, open_=0.):
        for s, h in zip((-1, 1), self.L):
            h.rotation_euler.z = -s * 1.75 * ease(open_)
        self.glow.data.energy = 150 * ease(open_)


# ---------------------------------------------------------------- the guests
def carpet(y0=-6, y1=2, w=.75):
    box((0, (y0 + y1) / 2, .008), (w, (y1 - y0) / 2, .008), VELV(), bev=.004)
    for s in (-1, 1):
        box((s * (w - .06), (y0 + y1) / 2, .013), (.02, (y1 - y0) / 2, .006), GOLD(), bev=0)


class Lobster:
    """A star: a big proud lobster on its tail, sunglasses, two heavy claws. set(t, ...). s scales; it faces -y."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., glasses=True, col=(.62, .075, .012), col2=(.88, .22, .03), ghost=False):
        E = self.E = K.empty("lob", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        m = K.pbr("lbs%d" % ghost, col, .32, coat=.7, bump=.45, bscale=22, col2=col2, cscale=3.5, alpha=.35 if ghost else 1.)
        self.m = m
        B = self.B = K.empty("lb", (0, 0, .62), E)
        # the breast shield: standing, a little bent forward
        V.lathe("ls", [(.10, 0), (.205, .05), (.245, .20), (.235, .36), (.19, .50), (.12, .585), (.05, .63), (0, .64)], m, B, n=54, sy=.92)
        K.tube("ls", [(0, -.10, .56), (0, -.21, .64), (0, -.30, .74)], .030, m, B, [1.3, .8, .15])                    # the thorn on the nose
        for s_ in (-1, 1):
            K.tube("ls", [(s_ * .06, -.15, .55), (s_ * .10, -.22, .62), (s_ * .12, -.26, .69)], .016, m, B, [1.2, .7, .15])
        self.T = []
        p, z = B, .02
        for i in range(6):                                     # tail rings, one in the other
            q = K.empty("lt", (0, 0 if i else .02, z if i == 0 else -.115), p)
            r = .195 - .017 * i
            V.lathe("ls", [(r * .80, .01), (r * .97, -.01), (r * 1.06, -.075), (r * 1.02, -.125), (r * .80, -.135)], m, q, n=46, sy=.86)
            for s_ in (-1, 1):
                K.prim("cone", "ls", m, q, loc=(s_ * r * .98, -.02, -.12), rot=(0, s_ * 2.4, 0), scale=(1, .5, 1), radius1=.045, radius2=.004, depth=.10, vertices=16)
            self.T.append(q)
            p = q
        F = K.empty("lf", (0, 0, -.12), p)
        for a in (-1.05, -.52, 0, .52, 1.05):
            o = K.prim("uv_sphere", "ls", m, F, loc=(.105 * math.sin(a), 0, -.105 * math.cos(a)), scale=(.062, .016, .118), segments=30, ring_count=18)
            o.rotation_euler = (0, -a, 0)
        self.eye = []
        for s_ in (-1, 1):
            K.tube("ls", [(s_ * .075, -.13, .50), (s_ * .098, -.20, .53)], .020, m, B)
            self.eye.append(K.prim("uv_sphere", "le", BLACK(), B, loc=(s_ * .102, -.215, .537), radius=.036, segments=30, ring_count=20))
        if glasses:
            g = self.G = K.empty("lg", (0, -.262, .535), B)
            for s_ in (-1, 1):
                K.prim("uv_sphere", "lg", BLACK(), g, loc=(s_ * .092, 0, 0), scale=(.082, .016, .060), segments=36, ring_count=18)
                K.prim("torus", "lg", GOLD(), g, loc=(s_ * .092, 0, 0), rot=(PI / 2, 0, 0), scale=(1, .73, 1), major_radius=.083, minor_radius=.008, major_segments=44)
            K.tube("lg", [(-.02, 0, .012), (0, -.006, .022), (.02, 0, .012)], .007, GOLD(), g)
        self.A, self.K = [], []
        for s_ in (-1, 1):                                    # the claws
            a = K.empty("la", (s_ * .20, -.06, .34), B)
            K.tube("ls", [(0, 0, 0), (s_ * .12, -.05, -.05), (s_ * .20, -.11, .02)], .040, m, a, [1., .8, 1.1])
            w = K.empty("lw", (s_ * .20, -.11, .02), a)
            c = self._claw(m, w, 1.15 if s_ > 0 else 1.)
            self.A.append((a, w, s_))
            self.K.append(c)
        self.W = []
        for i in range(4):
            for s_ in (-1, 1):
                l = K.empty("ll", (s_ * .16, -.10, .22 - .07 * i), B)
                K.tube("ls", [(0, 0, 0), (s_ * .13, -.05, .05), (s_ * .20, -.10, -.06), (s_ * .19, -.13, -.14)], .017, m, l, [1.2, 1., .8, .3])
                self.W.append((l, s_, i))
        self.N = [K.tube("ln", [(0, 0, 0)] * 8, .011, m, B, [1.4, 1, .8, .6, .5, .4, .3, .15]) for _ in range(2)]
        self.set(0)

    def _claw(self, m, par, s):
        """Palm and thumb; returns the thumb's hinge."""
        P = K.empty("lk", (0, 0, 0), par)
        P.scale = (s,) * 3
        K.prim("uv_sphere", "ls", m, P, loc=(0, 0, .13), scale=(.092, .056, .150), segments=40, ring_count=26)
        K.tube("ls", [(-.035, 0, .20), (-.060, 0, .31), (-.030, 0, .42)], .050, m, P, [1.15, .85, .12])
        h = K.empty("lh", (.045, 0, .20), P)
        K.tube("ls", [(0, 0, -.02), (.045, 0, .10), (.008, 0, .20)], .040, m, h, [1.1, .85, .12])
        for i in range(3):
            K.prim("uv_sphere", "ls", IVORY(), P, loc=(-.018 + .004 * i, 0, .26 + .04 * i), radius=.013, segments=14, ring_count=10)
        return h

    def set(self, t, arms=(.0, .0), snap=(0., 0.), bow=0., tail=0., look=0., sway=1.):
        self.B.rotation_euler = (.10 + bow, .05 * sway * math.sin(t * 2.1), look)
        self.B.location.z = .62 + .012 * math.sin(t * 2.6)
        for i, q in enumerate(self.T):
            q.rotation_euler = (-.10 - .10 * tail * i + .05 * math.sin(t * 1.8 - i * .6), .04 * sway * math.sin(t * 2.1 + 2 - i * .5), 0)
        for (a, w, s_), v in zip(self.A, arms):
            a.rotation_euler = (-.15, -s_ * (v - .3) * .55, 0)
            w.rotation_euler = (.35, s_ * (.35 - .5 * v), 0)
        for h, v in zip(self.K, snap):
            h.rotation_euler = (0, .10 + .55 * v, 0)
        for l, s_, i in self.W:
            l.rotation_euler = (.16 * math.sin(t * 3 + i * 1.1 + s_), 0, 0)
        for o, s_ in zip(self.N, (-1, 1)):
            for i, p in enumerate(o.data.splines[0].bezier_points):
                u = i / 7
                p.co = (s_ * (.05 + .62 * u ** 1.3) + .05 * u * math.sin(t * 2.3 + u * 4), -.20 - .16 * u + .30 * u * u, .57 + .62 * math.sin(u * 1.9) + .04 * u * math.sin(t * 2.9 + s_ + u * 5))


def eyeball(par, loc, r, iris=(.55, .26, .04), rot=(0, 0, 0), m=None):
    """A wet animal eye that faces -y. Returns the part that turns."""
    E = K.empty("eyb", loc, par)
    E.rotation_euler = rot
    T = K.empty("eyt", (0, 0, 0), E)
    K.prim("uv_sphere", "ey", m or mat("c_eyw", (.70, .66, .52), .15, coat=1.), T, radius=r, segments=60, ring_count=40)
    ir = K.pbr("iri", iris, .25, coat=1., bump=.5, bscale=30, col2=tuple(c * .35 for c in iris), cscale=12)
    K.prim("uv_sphere", "ey", ir, T, loc=(0, -.56 * r, 0), scale=(.62 * r, .50 * r, .62 * r), segments=60, ring_count=40)
    K.prim("uv_sphere", "ey", mat("c_pup", (.002, .002, .003), .05, coat=1.), T, loc=(0, -.80 * r, 0), scale=(.36 * r, .30 * r, .30 * r), segments=50, ring_count=30)
    K.prim("uv_sphere", "ey", mat("c_shn", (1, .95, .8), .3, emit=(1, .9, .7), es=1.6), T, loc=(-.20 * r, -1.05 * r, .22 * r), radius=.07 * r, segments=20, ring_count=12)
    return T


class WhaleFace:
    """The side of a bowhead whale as a wall: dark skin with folds and scars, the white chin, a bent mouth line, one wise eye. In front of it, everybody is small. It lies along x, skin towards -y."""

    def __init__(self, loc=(0, 0, 0), s=1., wound=(1.75, .55)):
        E = self.E = K.empty("whl", loc)
        E.scale = (s,) * 3
        nx, nz = 230, 130
        self.eye0 = (0, 1.55)

        def y(x, z):
            v = -1.5 * math.sqrt(max(0, 1 - ((z - 1.8) / 4.6) ** 2)) + .012 * (x + 1) ** 2
            v += .035 * K.fbm(x * .5, z * .9, 3, 4)
            d = math.hypot((x) / 1.25, z - 1.55)
            v -= .20 * math.exp(-((d - .74) / .22) ** 2) - .10 * math.exp(-(d / .50) ** 2)                    # the lid's ring
            for k in range(5):                                                                                  # folds behind the eye
                v += .045 * math.exp(-(((x - .95 - .22 * k) - .10 * math.sin(z * 1.4 + k)) / .035) ** 2) * math.exp(-((z - 1.3) / 1.6) ** 2)
            ml = .55 + .30 * math.sin((x + 6.) * .42)                                                           # the mouth
            v += .20 * math.exp(-((z - ml) / .05) ** 2) * seg(-x, .3, 1.0)
            return v
        X, Z = np.linspace(-9, 9, nx), np.linspace(-1.2, 5.6, nz)
        V_ = [(x, y(x, z), z) for z in Z for x in X]
        m = TB.painted("whs", .42, .0, 18., 0.)
        o = K.mesh("whs", V_, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], m, E)

        def col(c, n):
            ml = .55 + .30 * math.sin((c.x + 6.) * .42)
            w = seg(ml - c.z, .25, .55) * seg(-c.x, .9, 1.8)
            k = .5 + .5 * K.fbm(c.x * 1.2, c.z * 1.2, 1, 5)
            base = TB.mix((.018, .028, .030), (.052, .072, .070), k)
            sc = K.ridge(c.x * .9 + 3, c.z * 2.6, 2, 3)
            base = TB.mix(base, (.20, .24, .21), .5 * seg(sc, 1.45, 1.8))
            return (*TB.mix(base, (.62, .58, .44), w), .5)
        TB.paint(o, col)
        self.y = y
        self.T = eyeball(E, (0, y(0, 1.55) + .13, 1.55), .40, (.20, .10, .03))
        sk = K.pbr("whl", (.030, .042, .042), .4, coat=.4, bump=.6, bscale=9)
        self.L = [K.prim("uv_sphere", "wl", sk, E, loc=(0, y(0, 1.55) + .13, 1.55), scale=(.47, .435, .435), segments=60, ring_count=40) for _ in range(2)]
        for o_, s_ in zip(self.L, (1, -1)):
            me = o_.data                                       # half balls
            kill = [v.index for v in me.vertices if v.co.z * s_ < -.02]
            import bmesh
            b = bmesh.new()
            b.from_mesh(me)
            b.verts.ensure_lookup_table()
            bmesh.ops.delete(b, geom=[b.verts[i] for i in kill], context="VERTS")
            b.to_mesh(me)
            b.free()
        x, z = wound
        self.H = K.empty("hrp", (x, y(x, z) - .02, z), E)
        ir = K.pbr("irn", (.20, .16, .11), .5, .85, bump=.7, bscale=20, col2=(.32, .13, .04), cscale=6)
        K.prim("cone", "hp", ir, self.H, loc=(0, -.10, 0), rot=(PI / 2 + .5, .4, 0), radius1=.055, radius2=.03, depth=.26, vertices=20)
        K.tube("hp", [(.0, -.10, 0), (.07, -.05, .03), (.12, -.14, .05)], .018, ir, self.H, [1.2, 1., .2])
        K.prim("torus", "hp", K.pbr("whr", (.10, .11, .10), .5, bump=.6, bscale=16), self.H, loc=(0, .01, 0), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.05, major_segments=40)
        self.set()

    def set(self, look=(0, 0), open_=1.):
        self.T.rotation_euler = (.35 * -look[1], 0, .45 * look[0])
        self.L[0].rotation_euler.x = -lerp(-.05, .95, open_)
        self.L[1].rotation_euler.x = lerp(-.05, .75, open_)


class Shark:
    """A Greenland shark: a heavy grey-brown body, small round fins, a blunt nose, tired eyes. It swims along -y... slowly. set(t)."""
    N, M = 70, 40

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("shk", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        n, m = self.N, self.M
        self.S = np.linspace(0, 1, n)                           # 0 nose .. 1 tail; the body is 4.4 long
        w = np.interp(self.S, [0, .02, .06, .14, .28, .42, .60, .78, .90, .96, 1], [.02, .13, .24, .36, .46, .47, .36, .20, .10, .07, .05])
        h = np.interp(self.S, [0, .02, .06, .14, .28, .42, .60, .78, .90, .96, 1], [.02, .11, .20, .32, .46, .48, .38, .21, .12, .10, .08])
        ker = np.ones(5) / 5
        self.w, self.h = (np.convolve(np.pad(q, 2, mode="edge"), ker, "valid") for q in (w, h))
        self.w[0] = self.h[0] = .015
        a = np.arange(m) * 2 * PI / m
        self.ca, self.sa = np.cos(a), np.sin(a)
        sk = TB.painted("shs", .62, .0, 30., 0.)
        self.o = K.mesh("shb", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)], sk, E)
        self.set_body(0, 0)
        TB.paint(self.o, lambda c, nn: (*TB.mix(TB.mix((.105, .100, .078), (.20, .19, .145), .5 + .5 * K.fbm(c.x * 3, c.y * 2, c.z * 3, 5)), (.030, .032, .028), .55 * seg(K.ridge(c.x * 5, c.y * 4, c.z * 5, 3), 1.3, 1.7)), .5))
        fm = K.pbr("shf", (.095, .090, .070), .6, bump=.4, bscale=16, col2=(.15, .14, .105), cscale=4)
        self.F = []

        def fin(at, pts, th=.045):
            """at = place along the body; pts = outline in (back, out)."""
            f = K.empty("fn", (0, 0, 0), E)
            nn = len(pts)
            o = K.mesh("fin", [(th / 2, a, b) for a, b in pts] + [(-th / 2, a, b) for a, b in pts], [tuple(range(nn)), tuple(range(2 * nn - 1, nn - 1, -1))] + [(i, (i + 1) % nn, nn + (i + 1) % nn, nn + i) for i in range(nn)], fm, f)
            o.modifiers.new("b", "BEVEL").width = th * .3
            o.modifiers.new("s", "SUBSURF").render_levels = 2
            self.F.append((f, at))
            return f
        self.fins = [fin(.46, [(-.15, -.05), (.02, .16), (.16, .22), (.22, .14), (.20, -.05)]), fin(.78, [(-.10, -.04), (.02, .10), (.12, .14), (.16, .08), (.14, -.04)]),
                     fin(.985, [(-.12, 0), (.10, .30), (.34, .56), (.42, .50), (.30, .16), (.30, -.10), (.26, -.30), (.16, -.28), (.02, -.10)], .05)]
        self.P = []
        for s_ in (-1, 1):
            f = fin(.24, [(-.14, -.06), (.02, .26), (.16, .44), (.28, .38), (.22, .10), (.16, -.06)])
            self.P.append((f, s_))
        self.eye = []
        for s_ in (-1, 1):
            q = K.empty("se", (0, 0, 0), E)
            K.prim("uv_sphere", "se", K.pbr("seb", (.10, .16, .12), .06, coat=1., emit=(.25, .65, .42), es=.10), q, radius=.050, segments=36, ring_count=24)
            K.prim("uv_sphere", "se", mat("c_pup", (.002, .002, .003), .05, coat=1.), q, loc=(s_ * .020, -.012, 0), scale=(.036, .036, .036), segments=30, ring_count=20)
            lid = K.prim("uv_sphere", "sl", fm, q, loc=(-s_ * .010, .0, .030), scale=(.062, .070, .046), segments=30, ring_count=18)
            self.eye.append((q, s_, lid))
        self.mouth = K.tube("sm", [(0, 0, 0)] * 7, .014, BLACK(), E)
        self.set(0)

    def mid(self, s, t, bend):
        return .42 * s * s * np.sin(t * 1.5 - s * 3.6) + bend * s * s

    def set_body(self, t, bend):
        x = self.mid(self.S, t, bend)
        y = -1.6 + 4.4 * self.S
        V_ = np.stack([x[:, None] + self.w[:, None] * self.ca[None], np.repeat(y[:, None], self.M, 1), self.h[:, None] * np.where(self.sa > 0, self.sa, self.sa * .85)[None]], 2)
        self.o.data.vertices.foreach_set("co", V_.reshape(-1, 3).astype(np.float32).ravel())
        self.o.data.update()

    def at(self, s, t, bend):
        e = .01
        x0, x1 = float(self.mid(s, t, bend)), float(self.mid(s + e, t, bend))
        return x0, -1.6 + 4.4 * s, -math.atan2(x1 - x0, 4.4 * e)

    def set(self, t, bend=0., lid=.45, look=0., jaw=0.):
        self.set_body(t, bend)
        for i, (f, s) in enumerate(self.F):
            x, y, a = self.at(s, t, bend)
            if i < 3:
                f.location, f.rotation_euler = (x, y, float(np.interp(s, self.S, self.h)) * (.92 if i < 2 else 0)), (0, 0, a)
        for f, s_ in self.P:
            x, y, a = self.at(.24, t, bend)
            f.location, f.rotation_euler = (x + s_ * .40, y, -.16), (0, s_ * (1.95 + .10 * math.sin(t * 1.5)), a)
        for q, s_, l in self.eye:
            x, y, a = self.at(.085, t, bend)
            q.location, q.rotation_euler = (x + s_ * .262, y, .055), (0, 0, a + look * .3)
            l.location.z = lerp(.052, .010, lid)
        for i, p in enumerate(self.mouth.data.splines[0].bezier_points):
            u = i / 6 * 2 - 1
            x, y, a = self.at(.075 + .035 * u * u, t, bend)
            p.co = (x + .20 * u, y - .02, -.165 - .03 * jaw + .075 * u * u)


class Clam:
    """The clam Ming: two thick shells with a line for every year, a pale foot, two shy eyes in the gap. set(open, ...)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., rings=True):
        E = self.E = K.empty("clm", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        na, nr = 90, 60
        m = TB.painted("cls", .5, .15, 20., 0.)
        self.S = []
        for s_ in (1, -1):
            h = K.empty("ch", (0, .42, 0), E)
            v = []
            for j in range(nr):
                q = j / (nr - 1)
                for i in range(na):
                    a = 2 * PI * i / na
                    rx, ry = .56 * q, .48 * q
                    x, y = rx * math.cos(a), -ry * math.sin(a) + .30 * (1 - q)
                    z = .27 * math.sqrt(max(0, 1 - q ** 2.3)) + (.007 * math.sin(q * 95) if rings else 0) * q
                    v.append((x, y - .42, s_ * z))
            o = K.mesh("csh", v, [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(nr - 1) for i in range(na)], m, h)
            TB.paint(o, lambda c, nn: (*TB.mix((.19, .10, .035), (.55, .38, .17), .5 + .5 * math.sin(120 * math.hypot(c.x / .56, (c.y + .27) / .62)) * .6 + .3 * K.fbm(c.x * 4, c.y * 4, 0, 4)), .5))
            o.modifiers.new("t", "SOLIDIFY").thickness = .022
            self.S.append((h, s_))
        fl = K.pbr("clf", (.92, .62, .34), .35, coat=.6, sss=.4)
        self.F = K.prim("uv_sphere", "cf", fl, E, loc=(0, -.02, 0), scale=(.44, .36, .10), segments=60, ring_count=30)
        self.Y = [K.empty("cy", (s_ * .10, -.36, .03), E) for s_ in (-1, 1)]
        for q in self.Y:
            K.prim("uv_sphere", "cy", mat("c_eyw2", (.95, .92, .80), .2, coat=1.), q, radius=.062, segments=30, ring_count=20)
            K.prim("uv_sphere", "cy", BLACK(), q, loc=(0, -.036, 0), radius=.036, segments=24, ring_count=16)
        self.set(0)

    def set(self, open_=0., look=(0, 0)):
        for h, s_ in self.S:
            h.rotation_euler.x = -s_ * .55 * open_ * (1 if s_ > 0 else .12)
        self.F.scale = (.44, .36, .02 + .10 * open_)
        k = max(1e-3, seg(open_, .15, .5))
        for q in self.Y:
            q.scale = (k,) * 3
            q.location.z = .03 + .10 * open_
            q.rotation_euler = (-look[1] * .5, 0, look[0] * .6)


def coral(loc=(0, 0, 0), h=2.6, seed=1, par=None, m=None, tips=True, depth=5):
    """Black coral: a dark wire tree that grows in one plane, with golden polyps at the tips. Returns (empty, tips)."""
    q = random.Random(seed)
    E = K.empty("crl", loc, par)
    m = m or mat("c_cor", (.030, .022, .016), .45, coat=.4, bump=.5, bscale=30)
    P, L = [], []

    def grow(p, a, l, r, d):
        n = 4
        pts = [p]
        b = a
        for i in range(n):
            b += q.uniform(-.14, .14)
            p = (p[0] + l / n * math.sin(b), p[1] + l / n * q.uniform(-.16, .16), p[2] + l / n * math.cos(b))
            pts.append(p)
        L.append((pts, r))
        if d == 0:
            P.append(p)
            return
        for s_ in (-1, 1) if d > 1 or q.random() < .8 else (q.choice((-1, 1)),):
            grow(pts[q.choice((-1, -1, -2))], b + s_ * q.uniform(.22, .55), l * q.uniform(.66, .82), r * .66, d - 1)
    grow((0, 0, -.05), 0, h * .33, .055 * h / 2.6, depth)
    cu = bpy.data.curves.new("crl", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = "3D", 1., 3, 6
    for pts, r in L:
        sp = cu.splines.new("BEZIER")
        sp.bezier_points.add(len(pts) - 1)
        for i, p in enumerate(pts):
            b = sp.bezier_points[i]
            b.co, b.handle_left_type, b.handle_right_type, b.radius = p, "AUTO", "AUTO", r * (1 - .34 * i / (len(pts) - 1))
    cu.materials.append(m)
    K.link(bpy.data.objects.new("crl", cu), E)
    if tips:
        d = W.Dots(len(P) * 3, (1, .60, .12), 1.1, "ctp", E)
        X = np.array([(p[0] + q.uniform(-.035, .035), p[1] + q.uniform(-.035, .035), p[2] + q.uniform(-.03, .03)) for p in P for _ in range(3)])
        d.set(X, np.array([q.uniform(.012, .024) for _ in range(len(X))]))
        E["n"] = len(X)
    return E, P


class Sponge:
    """The glass sponge: one glass rod higher than two men, twisted light inside, a frilled cup of silk around its upper half; an old face of lines. set(t)."""

    def __init__(self, loc=(0, 0, 0), h=3.0, s=1., face=False):
        E = self.E = K.empty("spg", loc)
        E.scale = (s,) * 3
        g = K.pbr("sgl", (.75, .95, .80), .05, coat=1., alpha=.55, emit=(.75, .90, .55), es=.35)
        K.tube("sg", [(0, 0, -.1), (.03, 0, h * .33), (-.02, 0, h * .66), (.02, 0, h)], .030, g, E, [.8, 1., .9, .3])
        for k in range(3):
            a0 = 2 * PI * k / 3
            K.tube("sg", [(.030 * math.cos(a0 + i * .55), .030 * math.sin(a0 + i * .55), h * i / 40) for i in range(41)], .005, LAMP(1.4), E)
        n, m = 60, 34
        v = []
        for j in range(m):
            q = j / (m - 1)
            r = .05 + .20 * math.sin(PI * min(1, q * .85 + .06)) ** .8 * (1 - .15 * q)
            for i in range(n):
                a = 2 * PI * i / n
                rr = r * (1 + .10 * math.sin(a * 7 + q * 9) + .04 * math.sin(a * 13 - q * 20))
                v.append((rr * math.cos(a), rr * math.sin(a), lerp(h * .34, h * .93, q)))
        sk = K.pbr("ssk", (.92, .80, .50), .5, sss=.4, alpha=.62, bump=.8, bscale=30, emit=(.9, .62, .22), es=.10)
        K.mesh("ssk", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], sk, E)
        self.L = K.light("POINT", (0, -.35, h * .62), 10, (1, .80, .42), .2, None, E)
        self.L.visible_glossy = False
        self.Y = []
        if face:
            for s_ in (-1, 1):
                q = K.empty("sy", (s_ * .085, -.21, h * .70), E)
                K.prim("uv_sphere", "sy", mat("c_eyw2", (.95, .92, .80), .2, coat=1.), q, radius=.055, segments=30, ring_count=20)
                K.prim("uv_sphere", "sy", BLACK(), q, loc=(0, -.032, -.008), radius=.030, segments=24, ring_count=16)
                l = K.prim("uv_sphere", "sy", sk, q, loc=(0, .002, .028), scale=(.066, .066, .046), segments=30, ring_count=16)
                self.Y.append(q)

    def set(self, t):
        self.E.rotation_euler = (.012 * math.sin(t * .7), .018 * math.sin(t * .9), 0)
        self.L.data.energy = 10 + 2 * math.sin(t * 1.3)


def cake(loc=(0, 0, 0), s=1., par=None, candles=1, lit=True):
    """A round cake of three layers with a shell border. Returns (empty, flames)."""
    E = K.empty("cke", loc, par)
    E.scale = (s,) * 3
    ch, cr = mat("c_cho", (.16, .055, .018), .6, bump=.3, bscale=30), mat("c_cre", (.96, .84, .58), .5, sss=.3)
    V.lathe("ck", [(0, .015), (.34, .015), (.36, .02), (.36, 0), (0, 0)], GOLD(), E, n=60)
    for i, (r, z) in enumerate(((.29, .02), (.215, .19), (.14, .34))):
        V.lathe("ck", [(r, z), (r, z + .15), (r - .015, z + .165), (0, z + .165)], ch if i % 2 == 0 else cr, E, n=60)
        for k in range(int(r * 60)):
            a = 2 * PI * k / int(r * 60)
            K.prim("uv_sphere", "ck", cr if i % 2 == 0 else mat("c_ber", (.70, .05, .02), .3, coat=.6), E, loc=(r * .97 * math.cos(a), r * .97 * math.sin(a), z + .165), scale=(.022, .022, .018), segments=14, ring_count=10)
    F = []
    for i in range(candles):
        a, r = 2 * PI * i / max(1, candles), 0 if candles == 1 else .09
        c = V.candle((r * math.cos(a), r * math.sin(a), .505), .13, E, 5 if lit else 0)
        F.append(c)
    return E, F


def jar(loc=(0, 0, 0), s=1., par=None, water=.8, lid=False):
    """The forgotten jar."""
    E = K.empty("jar", loc, par)
    E.scale = (s,) * 3
    V.lathe("jr", [(0, .012), (.20, .012), (.22, .035), (.225, .10), (.225, .46), (.19, .52), (.185, .57), (.20, .575), (.20, .59)], mat("c_jar", (.80, 1, .92), .03, coat=1., alpha=.13), E, n=70)
    K.prim("cylinder", "jw", mat("c_jwt", (.05, .45, .36), .03, coat=1., alpha=.16, emit=(.05, .42, .32), es=.18), E, loc=(0, 0, .02 + .23 * water), radius=.215, depth=.46 * water, vertices=60)
    if lid:
        K.prim("cylinder", "jl", GOLD(), E, loc=(0, 0, .60), radius=.205, depth=.05, vertices=50, bevel=.008)
    return E


def chair(loc=(0, 0, 0), rot=0., s=1., par=None):
    """A velvet chair with a shell back."""
    E = K.empty("chr", loc, par)
    E.rotation_euler, E.scale = (0, 0, rot), (s,) * 3
    K.prim("uv_sphere", "ch", VELV(), E, loc=(0, 0, .50), scale=(.27, .26, .085), segments=50, ring_count=26)
    K.prim("torus", "ch", GOLD(), E, loc=(0, 0, .46), scale=(1, .96, 1), major_radius=.255, minor_radius=.020, major_segments=60)
    shell(E, (0, .22, .50), .52, VELV(), 9, (-.10, 0, 0), .16)
    shell(E, (0, .245, .49), .555, GOLD(), 9, (-.10, 0, 0), .15)
    for x in (-.17, .17):
        for y in (-.16, .16):
            K.tube("ch", [(x, y, .45), (x * 1.05, y * 1.05, .22), (x * 1.3, y * 1.3, 0)], .018, GOLD(), E, [1.2, .9, .7])
    return E


def table(loc=(0, 0, 0), r=.42, h=.72):
    E = K.empty("tbl", loc)
    V.lathe("tb", [(0, h), (r, h), (r + .01, h - .015), (r, h - .03), (.05, h - .05), (.035, h * .5), (.05, .08), (.20, .02), (.21, 0)], MARB(), E, n=60)
    K.prim("torus", "tb", GOLD(), E, loc=(0, 0, h - .015), major_radius=r + .005, minor_radius=.014, major_segments=70)
    return E


# ---------------------------------------------------------------- the people of the forgotten jar
def folk(kind, loc=(0, 0, 0), rot=0., s=1.):
    """student (the forgetful one), pal, prof (does not believe), lamp (the patient man from Japan), mail. A wire.Folk with its own hair and things."""
    import wire as W_
    W_.KIND.update(
        student=dict(skin=(.78, .47, .33), cloth=(.92, .52, .07), pants=(.08, .20, .19), hair=(.11, .05, .025), w=.88, h=1.10),
        pal=dict(skin=(.60, .34, .22), cloth=(.10, .42, .33), pants=(.28, .17, .08), hair=(.05, .035, .03), w=1.04, h=1.0),
        prof=dict(skin=(.84, .54, .42), cloth=(.27, .10, .05), pants=(.10, .06, .05), hair=(.72, .68, .60), w=1.20, h=1.08),
        lamp=dict(skin=(.84, .58, .44), cloth=(.88, .84, .70), pants=(.09, .14, .14), hair=(.03, .025, .025), w=.88, h=1.0),
        mail=dict(skin=(.74, .44, .30), cloth=(.10, .30, .28), pants=(.12, .08, .05), hair=(.30, .12, .04), w=1.0, h=1.02))
    F = W_.Folk(kind, loc, rot, s)
    H, B, L = F.H, F.B, W_.KIND[kind]
    ha = K.pbr("fh" + kind, L["hair"], .6, bump=.6, bscale=36, coat=.15)
    q = random.Random(kind)
    if kind == "student":                                                # a mop of curls, a satchel
        for i in range(30):
            a, b = q.uniform(0, 2 * PI), q.uniform(0, .9)
            K.prim("ico_sphere", "cu", ha, H, loc=(.21 * math.cos(a) * math.cos(b), .035 + .18 * math.sin(a) * math.cos(b) * (.7 if math.sin(a) < 0 else 1), .33 + .15 * math.sin(b)), subdivisions=3, radius=q.uniform(.05, .075))
        k = mat("stc", (.35, .15, .04), .8, bump=.4, bscale=30)
        box((.30, .06, .46), (.07, .15, .11), k, B, bev=.02)
        K.tube("stp", [(.30, .06, .56), (.10, -.24, .74), (-.17, -.10, .86)], .014, k, B)
    elif kind == "prof":                                                 # a bald crown, wild side hair, a monocle, a bow tie
        for i in range(16):
            s_ = -1 if i % 2 else 1
            K.prim("ico_sphere", "cu", ha, H, loc=(s_ * q.uniform(.21, .27), q.uniform(-.03, .13), q.uniform(.16, .36)), subdivisions=3, radius=q.uniform(.05, .075))
        for s_ in (-1, 1):
            K.tube("ms", [(0, -.245, .135), (s_ * .08, -.25, .13), (s_ * .16, -.20, .08)], .036, ha, H, [.9, 1.1, .3])
            K.prim("uv_sphere", "bt", VELV(), B, loc=(s_ * .05, -.215, .845 * L["h"]), scale=(.05, .02, .035), segments=20, ring_count=12)
        F.mono = K.empty("mon", (.082, -.262, .262), H)
        K.prim("torus", "mn", GOLD(), F.mono, rot=(PI / 2, 0, 0), major_radius=.070, minor_radius=.008, major_segments=40)
    elif kind == "lamp":                                                 # neat black hair, round glasses, a long pale coat
        K.tube("fr", [(-.20, -.13, .36), (-.05, -.215, .405), (.19, -.15, .37)], .045, ha, H, [.6, 1.1, .7])
        for s_ in (-1, 1):
            K.prim("torus", "gl", BLACK(), H, loc=(s_ * .082, -.258, .262), rot=(PI / 2, 0, 0), major_radius=.066, minor_radius=.008, major_segments=36)
    elif kind == "mail":
        K.prim("cylinder", "cp", F.cl, H, loc=(0, 0, .42), radius=.215, depth=.09, vertices=50, bevel=.02)
        K.prim("cylinder", "cp", BLACK(), H, loc=(0, -.18, .385), rot=(.15, 0, 0), scale=(1, .8, 1), radius=.15, depth=.014, vertices=40)
    return F


def eyes(par, r=.05, dx=.06, y=-.2, z=.1):
    """Two simple eyes that look along -y. Returns [(empty, pupil)]."""
    out = []
    for s_ in (-1, 1):
        q = K.empty("ey", (s_ * dx, y, z), par)
        K.prim("uv_sphere", "ey", mat("c_eyw2", (.95, .92, .80), .2, coat=1.), q, radius=r, segments=30, ring_count=20)
        p = K.prim("uv_sphere", "ey", BLACK(), q, loc=(0, -r * .62, 0), radius=r * .52, segments=24, ring_count=16)
        out.append((q, p))
    return out
