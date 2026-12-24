"""Kit of film 25: the lost property office. An endless office of walnut drawers, and one customer who has lost a star.

Burghi is the clerk: a mustard waistcoat, emerald sleeve bands, a pencil behind his ear, round glasses pushed up on his forehead. Ziad: a moss green jumper, brown trousers, a honey scarf, a satchel strap.
Colours: walnut, brass, emerald lamp glass, honey light; the star is gold and has a face; the dark thing in the bottom drawer has none."""
import math
import random

import bpy
import cast as C
import cellar as U
import frost as X
import hotel as H_
import island as N
import kit as K
import nerves as W
import numpy as np
import rain as R
import sea5 as Z5
import slime as Y
import space3 as S3
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
BRASS, INK, PAPER, WALN, GOLD, GREEN = A.BRASS, A.INK, A.PAPER, Y.WALN, Y.GOLD, Y.GREEN
WOOD = lambda k=0: mat("o_wd%d" % k, ((.21, .088, .030), (.28, .125, .042), (.150, .060, .022))[k], .42, coat=.55, bump=.25, bscale=9, col2=((.135, .052, .018), (.19, .080, .027), (.095, .036, .013))[k], cscale=5)
EMER = lambda: mat("o_em", (.012, .165, .085), .25, coat=.9)
MUST = lambda: mat("o_mu", (.62, .36, .045), .85, bump=.6, bscale=60, sss=.05)
IVOR = lambda: mat("o_iv", (.80, .70, .48), .6, sss=.1)
AMB = lambda k=2.2: K.pbr("o_am", (1, .66, .24), .4, emit=(1, .52, .14), es=k)
DARK = lambda: K.pbr("o_dk", (0, 0, 0), 1.)

A.SKY.update({
    "office": ((.050, .040, .022), [(0, (.012, .008, .004)), (.28, (.16, .085, .022)), (.36, (.42, .235, .070)), (.50, (.15, .105, .045)), (1, (.018, .028, .020))], (-5, -7, 9), .60, (1, .80, .50)),
    "gold25": ((.180, .090, .022), [(0, (.40, .115, .010)), (.35, (1., .48, .07)), (.6, (.80, .30, .03)), (1, (.36, .09, .008))], (-5, -6, 8), 1.1, (1, .78, .42)),
    "dusk25": ((.055, .050, .034), [(0, (.10, .060, .020)), (.28, (.86, .42, .10)), (.36, (.62, .42, .16)), (.50, (.16, .22, .15)), (1, (.012, .050, .052))], (-7, -3, 5), 1.0, (1, .74, .40)),
})


# ---------------------------------------------------------------- the two
def burghi(specs=True):
    """The clerk. Empties: "bspec" (glasses on the forehead, head space), "bpen" (pencil behind the ear)."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    n, k = 110, 40                                                 # the waistcoat: open in front, so that the dial can be read
    v = []
    for a in range(k):
        f = a / (k - 1)
        z = lerp(-.045, .425, f)
        r = math.sqrt(max(.02, 1 - ((z - .20) / .285) ** 2)) + .012 / .27 + .052 * math.exp(-((z - .20) / .035) ** 2)
        g = lerp(.30, 1.05, f ** 1.3)
        for i in range(n):
            t_ = lerp(-PI / 2 + g, 1.5 * PI - g, i / (n - 1))
            v.append((.276 * r * math.cos(t_), .243 * r * math.sin(t_), z))
    o = K.mesh("wc", v, [(a * n + i, a * n + i + 1, (a + 1) * n + i + 1, (a + 1) * n + i) for a in range(k - 1) for i in range(n - 1)], MUST(), B)
    o.modifiers.new("s", "SOLIDIFY").thickness = .014
    for e in (0, n - 1):
        K.tube("wc", [Vector(v[a * n + e]) * 1.01 for a in range(k)], .010, EMER(), B)
    for i in range(3):
        q = Vector(v[(6 + 7 * i) * n + 2])
        K.prim("uv_sphere", "wc", BRASS(), B, loc=q * 1.03, radius=.013, segments=18, ring_count=12)
    for s in (-1, 1):
        a = bpy.data.objects["b_arm.%d" % s]
        K.prim("torus", "wc", EMER(), a, loc=(s * .080, -.014, -.070), rot=(0, s * -.75, 0), major_radius=.032, minor_radius=.013, major_segments=36)
    P = K.empty("bpen", (.335, -.06, .14), H)
    P.rotation_euler = (PI / 2 + .25, 0, .12)
    K.prim("cylinder", "pn", mat("o_pe", (.80, .30, .03), .4, coat=.6), P, radius=.017, depth=.26, vertices=6)
    K.prim("cone", "pn", IVOR(), P, loc=(0, 0, .150), radius1=.017, radius2=.004, depth=.045, vertices=6)
    K.prim("cylinder", "pn", GREEN(), P, loc=(0, 0, -.140), radius=.018, depth=.030, vertices=20)
    if specs:
        S = K.empty("bspec", (0, -.165, .452), H)
        S.rotation_euler.x = -1.05
        for s in (-1, 1):
            K.prim("torus", "sp", BRASS(), S, loc=(s * .078, 0, 0), rot=(PI / 2, 0, 0), major_radius=.062, minor_radius=.008, major_segments=48)
            K.tube("sp", [(s * .14, 0, .01), (s * .22, .06, .02), (s * .27, .20, .0)], .006, BRASS(), S)
        K.tube("sp", [(-.018, 0, .012), (0, -.006, .026), (.018, 0, .012)], .006, BRASS(), S)
    return b


def ziad(loc=(0, 0, 0), rot=0., scarf=True):
    """The customer."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_c25", (.085, .150, .045), .9, bump=1.1, bscale=70, col2=(.060, .115, .035), cscale=26), K.pbr("z_o25", (.135, .068, .026), .85, bump=.3, bscale=40)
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
    E = K.empty("zsc", (0, 0, 0))
    if scarf:
        h = K.pbr("z_s25", (.74, .42, .07), .9, bump=1., bscale=60, col2=(.60, .27, .035), cscale=14)
        K.prim("torus", "zs", h, E, loc=(0, .012, .0), rot=(.16, 0, 0), scale=(1.12, 1, 1), major_radius=.102, minor_radius=.032, major_segments=50)
        K.tube("zs", [(.055, -.085, -.02), (.075, -.135, -.09), (.070, -.142, -.19), (.078, -.135, -.27)], .028, h, E, [.8, 1, 1.1, 1.15])
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


def tint(E, col, pre="", skip="-"):
    """Give the parts under E another colour (a new material), except materials whose name starts with skip."""
    m = mat("o_t%.2f%.2f" % col[:2], col, .55, bump=.5, bscale=30, sss=.05, coat=.3)
    for o in under(E):
        if o.type == "MESH" and o.data.materials and not o.data.materials[0].name.startswith(skip):
            o.data = o.data.copy()
            o.data.materials[0] = m


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def key(k=1., tgt=(0, 0, 1.1), warm=(1, .78, .46), cool=(.50, 1, .72)):
    A.key(k, tgt, cool=cool) if False else None
    a = K.light("AREA", (-2.2, -3.0, 2.9), 150 * k, warm, 1.6, tgt)
    b = K.light("AREA", (2.7, -.6, 2.5), 60 * k, cool, 1.1, tgt)
    c = K.light("AREA", (.6, 2.4, 3.2), 95 * k, warm, 1.0, tgt)
    for l in (a, b, c):
        l.visible_glossy = False
    return a, b, c


# ---------------------------------------------------------------- the office
def drawers(par=None, w=8., h=6., cw=.52, ch=.34, seed=1, gone=(), m=0, knob=True, tags=.7, open_=.0):
    """A wall of drawers in the plane y = 0 facing -y, x from -w/2, z from 0. gone = holes (i, j). open_ = share that stands open a little."""
    E = K.empty("drw", (0, 0, 0), par)
    n, k = int(w / cw), int(h / ch)
    q = random.Random(seed)
    F, G, T, P = [], [], [], []
    for i in range(n):
        for j in range(k):
            if (i, j) in gone:
                continue
            x, z = -w / 2 + (i + .5) * cw, (j + .5) * ch
            o = q.uniform(.06, .24) if q.random() < open_ else 0
            F.append((x, -.012 - o / 2, z, cw / 2 - .020, .022 + o / 2, ch / 2 - .020))
            if q.random() < tags:
                T.append((x, -.038 - o, z + .055, .070, .004, .024))
                G.append((x, -.036 - o, z + .055, .080, .004, .034))
            P.append((x, -.060 - o, z - .045))
    Y.boxes("dw", F, WOOD(m), E, 0, seed, .008)
    Y.boxes("dt", T, IVOR(), E, 0, 1, 0)
    Y.boxes("dg", G, BRASS(), E, 0, 1, .003)
    D_ = W.Dots(len(P), (.80, .48, .13), 0., "o_kn", E)
    D_.o.data.materials.clear()
    D_.o.data.materials.append(BRASS())
    D_.set(P, .021)
    B = [(-w / 2 + i * cw, .02, h / 2, .018, .04, h / 2) for i in range(n + 1)] + [(0, .02, j * ch, w / 2, .04, .016) for j in range(k + 1)]
    Y.boxes("df", B, WOOD(2), E, 0, 1, .004)
    if not gone:
        K.prim("cube", "db", WOOD(2), E, loc=(0, .08, h / 2), scale=(w / 2, .02, h / 2), size=2)
    return E


def lamp(loc, s=1., watt=40, par=None):
    """A hanging brass lamp with an emerald shade."""
    E = K.empty("olm", loc, par)
    E.scale = (s,) * 3
    K.tube("ol", [(0, 0, 3.), (0, 0, .16)], .008, BRASS(), E)
    V.lathe("ol", [(.022, .19), (.05, .165), (.10, .13), (.235, .02), (.245, .0), (.236, .004), (.09, .115), (.02, .13)], EMER(), E, n=70)
    V.lathe("ol", [(.246, -.006), (.252, .0), (.246, .010), (.240, .002)], BRASS(), E, n=70)
    K.prim("uv_sphere", "ol", AMB(3.2), E, loc=(0, 0, .015), radius=.062, segments=26, ring_count=16).visible_shadow = False
    if watt:
        K.light("POINT", (0, 0, -.10), watt, (1, .72, .36), .08, None, E)
    return E


def parquet(y0=-4, y1=26, w=7.):
    """A herring-bone floor of walnut and honey oak."""
    a, b = [], []
    v1, v2, l, d = [], [], .46, .115
    s2 = math.sqrt(.5)
    def quad(L_, cx, cy, ang):
        c, s = math.cos(ang), math.sin(ang)
        n = len(L_)
        for x, y in ((-l / 2, -d / 2), (l / 2, -d / 2), (l / 2, d / 2), (-l / 2, d / 2)):
            x, y = x * .985, y * .955
            L_.append((cx + x * c - y * s, cy + x * s + y * c, 0))
    st = d / s2
    nx = int(w * 2 / (l * s2 * 2)) + 2
    for i in range(-nx // 2 - 1, nx // 2 + 2):
        for j in range(int((y1 - y0) / st)):
            y = y0 + j * st
            quad(v1 if j % 2 else v2, i * l * s2 * 2, y, PI / 4)
            quad(v2 if j % 3 else v1, i * l * s2 * 2 + l * s2, y + st * .5, -PI / 4)
    for v, m in ((v1, WOOD(1)), (v2, WOOD(0))):
        K.mesh("pq", v, [tuple(range(4 * i, 4 * i + 4)) for i in range(len(v) // 4)], m, None, smooth=False)
    K.prim("cube", "pq", WOOD(2), None, loc=(0, (y0 + y1) / 2, -.03), scale=(w + 1, (y1 - y0) / 2, .025), size=2)


def office(k=1., wide=2.7, deep=24., h=9., seed=1, lamps=5, back=True, look="office", tgt=(0, .3, 1.1), open_=.05, floor=True):
    """The aisle: two walls of drawers that run away from us, lamps in a row, honey haze at the end."""
    A.air(look, k, tgt)
    if floor:
        parquet(-4, deep, wide + .4)
    for s in (-1, 1):
        E = drawers(None, deep + 5, h, .56, .36, seed + (s > 0), open_=open_)
        E.rotation_euler.z = -s * PI / 2
        E.location = (s * wide, (deep - 5) / 2 + .5, 0)
        for y in (3.2, 8.5, 15):
            K.prim("cube", "ps", WOOD(2), None, loc=(s * (wide - .06), y, h / 2), scale=(.09, .10, h / 2), size=2, bevel=.012)
        for z in (3.24,):
            K.tube("rl", [(s * (wide - .13), -3, z), (s * (wide - .13), deep, z)], .020, BRASS())
    if back:
        E = drawers(None, wide * 2 + .3, h * 2, .56, .36, seed + 5, m=0)
        E.location = (0, deep - 1, 0)
    L_ = [lamp((0, 1.6 + 3.6 * i, 3.05 + .02 * i), 1.15, (85 if i < 3 else 60) * k) for i in range(lamps)]
    for y in (6, 13, 20):                                          # honey haze far down the aisle
        K.light("AREA", (0, y, 6.5), 150 * k, (1, .62, .26), 3., (0, y, 0)).visible_glossy = False
    key(1.0 * k, tgt)
    return L_


def back(y=2.6, w=9., h=5.4, k=1., seed=1, lamps=((-1.5, 1.7, 2.75), (1.5, 1.7, 2.75)), look="office", tgt=(0, .3, 1.1), gone=(), m=0, open_=.03, floor=True, cw=.52, ch=.34):
    """The office seen straight on: one wall of drawers at y."""
    A.air(look, k, tgt)
    if floor:
        parquet(-3, y + .2, w / 2)
    E = drawers(None, w, h, cw, ch, seed, gone, m, open_=open_)
    E.location.y = y
    O = [lamp(p, 1.05, 48 * k) for p in lamps]
    key(1.0 * k, tgt)
    return E, O


def ladder(loc=(0, 0, 0), h=3.2, tilt=.22, rot=0., w=.42):
    E = K.empty("lad", loc)
    E.rotation_euler = (-tilt, 0, rot)
    for s in (-1, 1):
        K.prim("cube", "ld", WOOD(1), E, loc=(s * w / 2, 0, h / 2), scale=(.020, .034, h / 2), size=2, bevel=.006)
        K.prim("cylinder", "ld", BRASS(), E, loc=(s * w / 2, 0, .03), rot=(0, PI / 2, 0), radius=.045, depth=.03, vertices=30, bevel=.005)
    for i in range(int(h / .30)):
        K.prim("cube", "ld", WOOD(1), E, loc=(0, 0, .28 + .30 * i), scale=(w / 2, .040, .012), size=2, bevel=.004)
    return E


def counter(loc=(0, 0, 0), w=2.0, h=.82, par=None, bell=True, front=True):
    """The counter, its top at z = h; the bell stands at the customer's side. Returns (E, bell)."""
    E = K.empty("cnt", loc, par)
    K.prim("cube", "ct", WOOD(1), E, loc=(0, 0, h - .03), scale=(w / 2, .30, .030), size=2, bevel=.014)
    K.prim("cube", "ct", WOOD(0), E, loc=(0, .02, (h - .06) / 2), scale=(w / 2 - .06, .22, (h - .06) / 2), size=2, bevel=.006)
    n = max(2, int(w / .5))
    for i in range(n):
        x = (i + .5) / n * (w - .20) - (w - .20) / 2
        K.prim("cube", "ct", WOOD(2), E, loc=(x, -.205, h * .48), scale=((w - .20) / n / 2 - .035, .012, h * .34), size=2, bevel=.010)
        K.prim("cube", "ct", WOOD(1), E, loc=(x, -.214, h * .48), scale=((w - .20) / n / 2 - .075, .012, h * .34 - .04), size=2, bevel=.010)
    K.prim("cube", "ct", BRASS(), E, loc=(0, -.300, h - .03), scale=(w / 2, .006, .012), size=2, bevel=.003)
    b = ring((-.35 * w, -.12, h), E) if bell else None
    return E, b


class ring:
    """The desk bell. set(t, hits): it jumps when it is struck."""

    def __init__(self, loc=(0, 0, 0), par=None, s=1.):
        E = self.E = K.empty("bel", loc, par)
        E.scale = (s,) * 3
        V.lathe("be", [(.095, 0), (.100, .006), (.092, .020), (0, .022)], WOOD(2), E, n=60)
        self.D = K.empty("bed", (0, 0, .026), E)
        V.lathe("be", [(.082, .0), (.086, .004), (.078, .030), (.055, .056), (.020, .068), (0, .070)], GOLD(), self.D, n=70)
        self.B = K.prim("cylinder", "be", GOLD(), E, loc=(0, 0, .106), radius=.013, depth=.026, vertices=30, bevel=.005)
        self.z = loc[2]

    def set(self, t, hits=()):
        a = max([math.exp(-5 * (t - q)) for q in hits if t >= q] or [0])
        p = max([1 - abs(t - q) / .07 for q in hits if abs(t - q) < .07] or [0])
        self.D.rotation_euler = (.05 * a * math.sin(60 * t), .06 * a * math.sin(53 * t), 0)
        self.B.location.z = .106 - .012 * p
        self.D.scale = (1 + .02 * a * math.sin(90 * t),) * 3


def space(k=1.):
    """Black space, one warm sun from the upper left. No horizon."""
    K.world((.0016, .0024, .0020), 1.)
    l = K.light("SUN", (-6, -5, 6), 1.5 * k, (1, .82, .55), .05, (0, 0, 0))
    return l


# ---------------------------------------------------------------- lost things
def tooth(par=None, s=1.):
    E = K.empty("tth", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("tt", [(0, .02), (.055, .015), (.085, .06), (.088, .12), (.070, .160), (.03, .148), (0, .138)], K.pbr("o_tt", (.86, .78, .56), .16, coat=1., sss=.25), E, n=50)
    for q in (-1, 1):
        K.tube("tt", [(q * .040, 0, .05), (q * .052, 0, -.02), (q * .040, 0, -.09)], .036, K.pbr("o_tt", (.86, .78, .56), .16, coat=1., sss=.25), E, [1, .8, .15])
    return E


class Sock:
    """The single sock: saffron with emerald stripes and a hole in the toe. set(P): the line it hangs along."""

    def __init__(self, par=None, s=1., loc=(0, 0, 0)):
        E = self.E = K.empty("sck", loc, par)
        E.scale = (s,) * 3
        self.n, self.k = 40, 20
        v = [(0, 0, 0)] * (self.n * self.k)
        f = [(j * self.k + i, j * self.k + (i + 1) % self.k, (j + 1) * self.k + (i + 1) % self.k, (j + 1) * self.k + i) for j in range(self.n - 1) for i in range(self.k)]
        self.o = K.mesh("sk", v, f, mat("o_sk", (.84, .40, .035), .95, bump=1., bscale=70, sss=.08), E)
        self.o.data.materials.append(mat("o_sk2", (.020, .20, .10), .95, bump=1., bscale=70))
        self.o.data.materials.append(IVOR())
        self.o.data.polygons.foreach_set("material_index", [2 if j < 3 else (1 if (j // 4) % 2 and j < 34 else 0) if j < 36 else 1 for j in range(self.n - 1) for i in range(self.k)])
        self.o.modifiers.new("s", "SOLIDIFY").thickness = .006
        self.rest()

    def rest(self, t=0., sway=.0):
        """The sock hangs from its top at the origin, the foot points to +x."""
        P = []
        for j in range(self.n):
            u = j / (self.n - 1)
            if u < .60:
                P.append((sway * u * math.sin(3 * t + 2 * u), 0, -.40 * u / .60))
            elif u < .74:
                a = (u - .60) / .14 * PI / 2
                P.append((.055 * (1 - math.cos(a)) + sway * .6 * math.sin(3 * t + 1.3), 0, -.40 - .055 * math.sin(a)))
            else:
                P.append((.055 + .20 * (u - .74) / .26 + sway * .6 * math.sin(3 * t + 1.3), 0, -.455 - .012 * math.sin(PI * (u - .74) / .26)))
        self.line(P)

    def line(self, P, w=None):
        P = np.array(P, float)
        T_ = np.gradient(P, axis=0)
        T_ /= np.linalg.norm(T_, axis=1)[:, None] + 1e-9
        a = 2 * PI * np.arange(self.k) / self.k
        out = []
        for j in range(self.n):
            u = j / (self.n - 1)
            r = (.062 + .010 * math.exp(-((u - .67) / .08) ** 2)) * (1 if u < .92 else math.sqrt(max(.03, 1 - ((u - .92) / .08) ** 2))) * (1 if w is None else w[j])
            t = T_[j]
            b = np.array((0, 1., 0)) - t[1] * t
            b /= np.linalg.norm(b) + 1e-9
            c = np.cross(t, b)
            out.append(P[j] + r * (np.cos(a)[:, None] * c + .62 * np.sin(a)[:, None] * b))
        A.put(self.o, np.concatenate(out))


def keyr(par=None, s=1.):
    """An old key, along -z from its ring."""
    E = K.empty("kyy", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("torus", "ke", BRASS(), E, rot=(PI / 2, 0, 0), major_radius=.050, minor_radius=.013, major_segments=40)
    K.prim("cylinder", "ke", BRASS(), E, loc=(0, 0, -.165), radius=.013, depth=.23, vertices=24)
    for z, l in ((-.215, .036), (-.260, .050)):
        K.prim("cube", "ke", BRASS(), E, loc=(l / 2 + .008, 0, z), scale=(l / 2, .008, .013), size=2, bevel=.002)
    return E


def label(par, loc=(0, 0, 0), s=1., rot=(0, 0, 0)):
    """A cardboard label on a string."""
    E = K.empty("lbl", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    K.prim("cube", "lb", IVOR(), E, loc=(0, 0, -.10), scale=(.045, .003, .065), size=2, bevel=.003)
    K.tube("lb", [(0, 0, 0), (.006, -.004, -.03), (0, 0, -.045)], .0025, mat("o_st", (.50, .22, .06), .9), E)
    for i in range(3):
        K.prim("cube", "lb", INK(), E, loc=(-.004 * i, -.004, -.085 - .020 * i), scale=(.028 - .004 * i, .0015, .003), size=2)
    return E


def things(seed=1, n=14, box=((-2, 2), (1.6, 2.2)), z=0., s=1.):
    """A heap of lost things on the floor: umbrellas, balls, boots, hats, cases."""
    q = random.Random(seed)
    O = []
    for i in range(n):
        p = (q.uniform(*box[0]), q.uniform(*box[1]), z)
        k = i % 6
        if k == 0:
            u = R.Um(i, .52, .80, None, (p[0], p[1], .16), (.35 * q.uniform(-1, 1), .4 * q.uniform(-1, 1), 0), o=.04)
            O.append(u.E)
        elif k == 1:
            O.append(H_.suitcase(p, s * q.uniform(.8, 1.1), ((.30, .10, .03), (.05, .16, .09), (.42, .22, .05))[i % 3], None, q.uniform(-.5, .5)))
        elif k == 2:
            E = K.empty("bal", (p[0], p[1], .17 * s))
            K.prim("uv_sphere", "ba", mat("o_ba%d" % (i % 3), ((.70, .16, .02), (.03, .24, .14), (.78, .50, .06))[i % 3], .5, coat=.4), E, radius=.17 * s, segments=40, ring_count=26)
            K.prim("torus", "ba", IVOR(), E, rot=(.5, .3, 0), major_radius=.170 * s, minor_radius=.008, major_segments=50)
            O.append(E)
        elif k == 3:
            E = K.empty("hat", p)
            E.rotation_euler.z = q.uniform(0, 6)
            V.lathe("ha", [(.24, .004), (.245, .012), (.15, .024), (.135, .05), (.128, .20), (.10, .225), (0, .215)], (mat("o_h1", (.10, .055, .025), .8), mat("o_h2", (.30, .17, .05), .85), EMER())[i % 3], E, n=60)
            V.lathe("ha", [(.142, .03), (.146, .034), (.138, .080), (.134, .078)], mat("o_h3", (.56, .19, .02), .6), E, n=60)
            O.append(E)
        elif k == 4:
            E = K.empty("boo", p)
            E.rotation_euler.z = q.uniform(-1, 1)
            m = mat("o_bo", (.62, .38, .03), .3, coat=.9)
            V.lathe("bo", [(.075, .42), (.082, .42), (.074, .20), (.082, .08), (.080, .0), (0, .0)], m, E, n=40)
            K.prim("uv_sphere", "bo", m, E, loc=(0, -.10, .055), scale=(.078, .15, .070), segments=34, ring_count=20)
            O.append(E)
        else:
            E = K.empty("glo", (p[0], p[1], 0))
            K.prim("cylinder", "gl", WOOD(1), E, loc=(0, 0, .02), radius=.11, depth=.04, vertices=40, bevel=.008)
            K.tube("gl", [(0, .0, .04), (.0, .17, .16), (0, .175, .30), (0, .06, .47)], .010, BRASS(), E)
            K.prim("uv_sphere", "gl", mat("o_gl", (.05, .24, .16), .35, coat=.8, col2=(.60, .42, .14), cscale=5), E, loc=(0, 0, .27), radius=.155, segments=44, ring_count=28)
            O.append(E)
    return O


class Drawer:
    """One big drawer, its front in the plane y = 0 when closed, centre of the front at loc. set(k) pulls it out by k (0..1) * depth."""

    def __init__(self, loc=(0, 0, 0), w=.9, h=.5, d=1.0, par=None, m=1, lab=True):
        self.E = K.empty("dra", loc, par)
        B = self.B = K.empty("drb", (0, 0, 0), self.E)
        self.d = d
        K.prim("cube", "da", WOOD(m), B, loc=(0, 0, 0), scale=(w / 2, .022, h / 2), size=2, bevel=.012)
        K.prim("cube", "da", WOOD(0), B, loc=(0, -.020, 0), scale=(w / 2 - .05, .012, h / 2 - .05), size=2, bevel=.012)
        for s in (-1, 1):
            K.prim("cube", "da", WOOD(1), B, loc=(s * (w / 2 - .02), d / 2, -.02), scale=(.014, d / 2, h / 2 - .04), size=2)
        K.prim("cube", "da", WOOD(1), B, loc=(0, d, -.02), scale=(w / 2, .014, h / 2 - .04), size=2)
        K.prim("cube", "da", WOOD(2), B, loc=(0, d / 2, -h / 2 + .035), scale=(w / 2 - .02, d / 2, .010), size=2)
        q = min(w, h * 2)
        K.prim("cube", "da", BRASS(), B, loc=(0, -.036, h * .16), scale=(q * .17, .006, h * .12), size=2, bevel=.004)
        if lab:
            K.prim("cube", "da", IVOR(), B, loc=(0, -.042, h * .16), scale=(q * .15, .004, h * .095), size=2)
        K.tube("da", [(-q * .12, -.03, -h * .14), (-q * .11, -.085, -h * .18), (0, -.10, -h * .20), (q * .11, -.085, -h * .18), (q * .12, -.03, -h * .14)], .013 * q / .9 + .004, BRASS(), B)
        self.set(0)

    def set(self, k, shake=0.):
        self.B.location = (.01 * shake, -k * self.d * .92, .006 * shake)


# ---------------------------------------------------------------- the star
class Star:
    """The lost star: a gold ball with slow cells, a soft crown of flames and a calm old face. Faces -y, radius 1. set(t, look, wide, mouth, blink, glow, fire)."""

    def __init__(self, loc=(0, 0, 0), s=1., face=True, es=.9, flames=22, par=None):
        E = self.E = K.empty("str", loc, par)
        E.scale = (s,) * 3
        self.m = K.pbr("o_star", (1, .50, .05), .6, emit=(1, .40, .035), es=es)
        nt = self.m.node_tree
        N_, L_ = nt.nodes.new, nt.links.new
        tc, n1, r = N_("ShaderNodeTexCoord"), N_("ShaderNodeTexVoronoi"), N_("ShaderNodeValToRGB")
        self.mp = N_("ShaderNodeMapping")
        n1.inputs["Scale"].default_value, n1.feature = 7., "SMOOTH_F1"
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .08, .62
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (1, .60, .030, 1), (1, .27, .002, 1)
        b = self.b = nt.nodes["Principled BSDF"]
        L_(tc.outputs["Object"], self.mp.inputs[0])
        L_(self.mp.outputs[0], n1.inputs["Vector"])
        L_(n1.outputs["Distance"], r.inputs[0])
        L_(r.outputs[0], b.inputs["Emission Color"])
        b.inputs["Base Color"].default_value = (.42, .11, .004, 1)
        self.es = es = es * .72
        K.prim("uv_sphere", "ss", self.m, E, radius=1., segments=100, ring_count=64)
        self.F = []
        self.fm = K.pbr("o_fl", (.42, .10, .002), .6, emit=(1, .31, .003), es=es)
        for i in range(flames):
            a = 2 * PI * i / flames
            e = K.empty("sfl", (0, .12, 0), E)
            e.rotation_euler.y = a
            L = .20 + .10 * (i % 3)
            K.tube("ss", [(0, 0, .95), (.05, 0, 1.03 + L * .4), (-.03, 0, 1.0 + L)], .10, self.fm, e, [1.2, .7, .05])
            self.F.append(e)
        self.eyes = self.mo = None
        if face:
            self.eyes = Z5.eyes(E, .19, .33, -.90, .16)
            bm = mat("o_br", (.46, .12, .008), .7, bump=.8, bscale=30)
            self.br = []
            for q in (-1, 1):
                e = K.empty("sbr", (q * .33, -.95, .42), E)
                K.tube("ss", [(-.15, .02, -.02), (0, -.02, .035), (.15, .04, -.015)], .045, bm, e, [.6, 1, .5])
                self.br.append((e, q))
            self.mo = K.prim("uv_sphere", "ss", K.pbr("o_mo", (.20, .025, .004), .5), E, loc=(0, -.965, -.26), scale=(.10, .05, .03), segments=36, ring_count=20)

    def set(self, t, look=(0, 0), wide=0., mouth=.2, blink=9., glow=1., fire=1., brow=0., yaw=0., nod=0., tilt=0.):
        self.E.rotation_euler = (nod, tilt, yaw)
        self.mp.inputs["Location"].default_value = (.05 * t, .02 * t, .04 * t)
        self.b.inputs["Emission Strength"].default_value = self.es * glow
        self.fm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = self.es * glow
        for i, e in enumerate(self.F):
            e.scale.z = 1 if fire > 0 else .001
            e.scale = (max(fire, .001),) * 2 + (max(.001, lerp(.80, 1, fire) * (1 + .06 * math.sin(6 * t + 2.4 * i))),)
        if self.eyes:
            Z5.look(self.eyes, look[0], look[1], .19, blink, wide)
            for e, q in self.br:
                e.rotation_euler.y = q * .35 * brow
                e.location.z = .42 + .05 * wide
            self.mo.scale = (.07 + .05 * mouth, .05, .014 + .10 * mouth)


def suns(n=1, s=.12, loc=(0, 0, 0), par=None, d=.3):
    """Small suns in a row (weights)."""
    return [Star((loc[0] + d * i, loc[1], loc[2]), s, face=True, flames=12, par=par) for i in range(n)]


def stars(n=700, seed=3, r=60., big=1., up=False, y=None):
    """A quiet black sky with warm and pale green stars. Returns set(t)."""
    q = np.random.default_rng(seed)
    a, e_ = q.uniform(0, 6.283, n), np.arcsin(q.uniform(0 if up else -1, 1, n))
    P = r * np.column_stack([np.cos(e_) * np.cos(a), np.cos(e_) * np.sin(a), np.sin(e_)])
    s = big * (.030 + .12 * q.random(n) ** 6)
    ph, k = q.uniform(0, 6.283, n), q.random(n) < .5
    D1, D2 = W.Dots(int(k.sum()), (1, .70, .32), 4.5, "o_s1"), W.Dots(int((~k).sum()), (.88, 1, .80), 4.5, "o_s2")

    def f(t):
        z = s * (1 + .25 * np.sin(2.6 * t + ph))
        D1.set(P[k], z[k])
        D2.set(P[~k], z[~k])
    return f


class Galaxy:
    """Andromeda as a village of lamps: a tilted disc of warm dots with two arms and a honey heart. Radius 1 at s = 1. set(t)."""

    def __init__(self, loc=(0, 0, 0), s=1., tilt=(.42, .25, 0), n=5200, seed=2, par=None, r=.0052):
        E = self.E = K.empty("gal", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, tilt
        q = np.random.default_rng(seed)
        rr = np.clip(q.exponential(.34, n), .015, 1.15)
        arm = q.integers(0, 2, n) * PI
        th = arm + 3.6 * np.log(rr + .12) + q.normal(0, .30, n) + (q.random(n) < .22) * q.uniform(0, 6.28, n)
        self.rr, self.th = rr, th
        self.z = q.normal(0, .012 + .07 * np.exp(-(rr / .12) ** 2), n)
        self.R = r * (.55 + 1.3 * q.random(n) ** 3) * (1 + .5 * (rr < .15))
        c = np.where(rr < .30, 0, np.where(q.random(n) < .55, 1, 2))
        self.I = [np.where(c == i)[0] for i in range(3)]
        self.D = [W.Dots(len(I_), col, es, "o_g%d" % i, E) for i, (I_, col, es) in enumerate(zip(self.I, ((1, .50, .10), (1, .64, .22), (.30, .90, .52)), (1.5, 1.3, 1.1)))]

    def set(self, t, w=.05):
        a = self.th + w * t / (self.rr + .35)
        P = np.column_stack([self.rr * np.cos(a), self.rr * np.sin(a), self.z])
        for D_, I_ in zip(self.D, self.I):
            D_.set(P[I_], self.R[I_])


class Hole:
    """The thing in the bottom drawer: a black ball, a thin ring of light round it, a bright flat disc, and the far side of the disc bent up over the top. Radius of the ball 1. set(t, k): k = how much it shines."""

    def __init__(self, loc=(0, 0, 0), s=1., tilt=.16, par=None, disc=True, n=7000, seed=1):
        E = self.E = K.empty("hol", loc, par)
        E.scale = (s,) * 3
        o = K.prim("uv_sphere", "ho", DARK(), E, radius=1., segments=80, ring_count=50)
        o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0
        self.m = K.pbr("o_ph", (1, .72, .34), .5, emit=(1, .60, .20), es=5.)
        K.prim("torus", "ho", self.m, E, rot=(PI / 2, 0, 0), major_radius=1.06, minor_radius=.020, major_segments=120)
        self.disc = disc
        if disc:
            q = np.random.default_rng(seed)
            self.r = 1.45 + 2.0 * q.random(n) ** 1.5
            self.a = q.uniform(0, 6.283, n)
            self.w = q.normal(0, .018, n)
            self.R = (.0065 + .0125 * q.random(n) ** 2)
            hot = self.r < 2.0
            self.I = [np.where(hot)[0], np.where(~hot)[0]]
            self.D = [W.Dots(len(i), c, e, "o_d%d" % j, E) for j, (i, c, e) in enumerate(zip(self.I, ((1, .52, .13), (1, .27, .02)), (2.3, 1.4)))]
        self.tilt = tilt

    def set(self, t, k=1., tilt=None):
        ti = self.tilt if tilt is None else tilt
        self.m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 5. * k
        if not self.disc:
            return
        a = self.a + 2.6 * t / self.r ** 1.5
        x, y, z = self.r * np.cos(a), self.r * np.sin(a), self.w + self.r * np.sin(a) * math.sin(ti)
        far = np.clip((y - .15) / 1.0, 0, 1) * np.clip(1 - (np.abs(x) - 1.0) / 1.0, 0, 1)        # behind the ball the light is bent up over it
        rr = 1.16 + .40 * (self.r - 1.45)
        an = np.arctan2(np.maximum(np.sqrt(np.maximum(0, 1 - np.clip(x / (rr + .4), -1, 1) ** 2)), .02), x / (rr + .4))
        X2, Z2 = rr * np.cos(an), rr * np.sin(an)
        P = np.column_stack([x + (X2 - x) * far, y + (.10 - y) * far, z + (Z2 - z) * far])
        for D_, I_ in zip(self.D, self.I):
            D_.set(P[I_], self.R[I_] * (.25 + .75 * k))


# ---------------------------------------------------------------- paper
class Form:
    """The endless form: a paper band that runs along a line. set(P): list of points of its middle, width along x."""

    def __init__(self, w=.42, n=90, par=None):
        self.n, self.w = n, w
        f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]
        self.o = K.mesh("frm", [(0, 0, 0)] * (2 * n), f, PAPER(), par)
        self.o.modifiers.new("s", "SOLIDIFY").thickness = .004
        self.L = K.mesh("frl", [(0, 0, 0)] * (4 * n), [(4 * i, 4 * i + 1, 4 * i + 3, 4 * i + 2) for i in range(n)], INK(), par)
        q = random.Random(3)
        self.q = [(q.uniform(.45, .95), q.random() < .75) for _ in range(n)]

    def set(self, P, up=None):
        """P: function u in 0..1 -> point."""
        n, w = self.n, self.w / 2
        Q = np.array([P(i / (n - 1)) for i in range(n)], float)
        T_ = np.gradient(Q, axis=0)
        T_ /= np.linalg.norm(T_, axis=1)[:, None] + 1e-9
        N_ = np.cross(np.array((1., 0, 0)), T_)
        N_ /= np.linalg.norm(N_, axis=1)[:, None] + 1e-9
        X_ = np.array((1., 0, 0))
        A.put(self.o, np.stack([Q - w * X_, Q + w * X_], 1).reshape(-1, 3))
        V_ = []
        for i in range(n):
            l, on = self.q[i]
            c = Q[i] - .006 * N_[i] * (1 if up is None else up)
            h = .22 * np.linalg.norm(Q[min(n - 1, i + 1)] - Q[max(0, i - 1)]) / 2 * on
            for s in (-1, 1):
                for e in (w * .85, w * .85 - l * 1.6 * w):
                    V_.append(c + e * X_ + s * h * T_[i])
        A.put(self.L, np.array(V_))


class Stamp:
    """The stamp with the word it prints: hit(k) 0 above .. 1 on the paper."""

    def __init__(self, png, loc=(0, 0, 0), s=1., par=None, size=(.34, .15)):
        import radio as D
        E = self.E = K.empty("stp", loc, par)
        E.scale = (s,) * 3
        self.w, _ = D.picture("ow_" + png[:-4], png, size[0], size[1], E, 0, (0, 0, .006), (-PI / 2, 0, .10))
        self.H = K.empty("sth", (0, 0, .4), E)
        V.lathe("sp", [(0, 0), (.16, 0), (.17, .012), (.17, .050), (.07, .075), (.036, .13), (.032, .21), (.060, .25), (.066, .30), (.038, .345), (0, .35)], WOOD(1), self.H, n=60)
        V.lathe("sp", [(.172, .014), (.178, .018), (.178, .044), (.172, .048)], GOLD(), self.H, n=60)
        self.w.hide_render = True

    def hit(self, k, after=False):
        self.H.location.z = lerp(.46, .012, k)
        self.w.hide_render = not (after or k > .98)


def sheet(loc=(0, 0, 0), w=.42, h=.56, rot=0., par=None, n=7, seed=1):
    """A flat form on a desk with lines and boxes."""
    E = K.empty("sht", loc, par)
    E.rotation_euler.z = rot
    K.prim("cube", "sh", PAPER(), E, loc=(0, 0, .002), scale=(w / 2, h / 2, .0016), size=2)
    q = random.Random(seed)
    B = [(0, h * .40, .0045, w * .22, .008, .0006)]
    for i in range(n):
        y = h * .28 - i * h * .60 / n
        l = q.uniform(.18, .30) * w
        B += [(w * .42 - l / 1, y, .0045, l, .0035, .0006), (-w * .36, y, .0045, .016, .012, .0006)]
    Y.boxes("sh", B, INK(), E, 0, 1, 0)
    return E


def curtain(x0, x1, y, z1, z0=0., col=(.42, .060, .012), n=130, folds=.24, name="cur"):
    """A heavy curtain; returns (object, set(k)): k = how far it is gathered to its x0 side."""
    v, m = [], 24
    q = np.linspace(0, 1, n)
    o = K.mesh(name, [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], mat("o_c%.2f" % col[0], col, .85, bump=.3, bscale=80, sss=.05), None)

    def f(k=0., t=0.):
        out = []
        for j in range(m):
            h = j / (m - 1)
            w = lerp(1, .16, k)
            x = x0 + (x1 - x0) * q * w
            a = .06 + .05 * (1 - h) + .04 * k
            y_ = y + a * np.sin(q * abs(x1 - x0) / folds * 2 * PI) + .02 * np.sin(1.4 * t + 9 * q)
            out.append(np.column_stack([x, y_, np.full(n, lerp(z0, z1, h))]))
        A.put(o, np.concatenate(out))
    f()
    return o, f


class Bike:
    """The office bicycle, emerald, faces -y; wheel radius .30. roll(a) turns the wheels and pedals. Seat top at z = .80."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., par=None):
        E = self.E = K.empty("bik", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m, br, bk = EMER(), BRASS(), mat("o_ty", (.03, .025, .02), .8)
        self.W = []
        for y in (-.52, .50):
            w = K.empty("bkw", (0, y, .30), E)
            K.prim("torus", "bk", bk, w, rot=(0, PI / 2, 0), major_radius=.285, minor_radius=.018, major_segments=64)
            K.prim("torus", "bk", br, w, rot=(0, PI / 2, 0), major_radius=.262, minor_radius=.009, major_segments=64)
            K.prim("cylinder", "bk", br, w, rot=(0, PI / 2, 0), radius=.022, depth=.07, vertices=24)
            for i in range(10):
                a = 2 * PI * i / 10
                K.tube("bk", [(0, 0, 0), (0, .26 * math.cos(a), .26 * math.sin(a))], .003, br, w)
            self.W.append(w)
        for P in ([(0, .50, .30), (0, .10, .30), (0, .26, .72)], [(0, .50, .30), (0, .235, .66), (0, -.34, .70)], [(0, .10, .30), (0, -.36, .62)], [(0, -.52, .30), (0, -.38, .60), (0, -.33, .80)]):
            for a, b in zip(P, P[1:]):
                K.tube("bk", [a, b], .017, m, E)
        K.tube("bk", [(-.26, -.16, .90), (-.22, -.28, .92), (0, -.34, .86), (.22, -.28, .92), (.26, -.16, .90)], .013, br, E)
        for s_ in (-1, 1):
            K.tube("bk", [(s_ * .26, -.17, .90), (s_ * .27, -.07, .895)], .019, bk, E)
        K.prim("uv_sphere", "bk", mat("o_sd", (.28, .11, .03), .5, coat=.4), E, loc=(0, .28, .765), scale=(.085, .14, .035), segments=34, ring_count=18)
        self.C = K.empty("bkc", (0, .10, .30), E)
        K.prim("cylinder", "bk", br, self.C, loc=(.03, 0, 0), rot=(0, PI / 2, 0), radius=.075, depth=.01, vertices=40)
        for q in (-1, 1):
            K.tube("bk", [(q * .05, 0, 0), (q * .06, 0, q * .14)], .010, br, self.C)
            K.prim("cube", "bk", bk, self.C, loc=(q * .095, 0, q * .14), scale=(.04, .03, .009), size=2, bevel=.003)
        L = K.empty("bkl", (0, -.44, .80), E)
        V.lathe("bk", [(0, -.02), (.03, -.015), (.055, .03), (.058, .045), (.05, .04)], br, L, n=40).rotation_euler.x = PI / 2
        K.prim("uv_sphere", "bk", AMB(4.), L, loc=(0, -.03, 0), scale=(.045, .015, .045), segments=24, ring_count=14)
        K.tube("bk", [(0, -.38, .78), (0, -.44, .80)], .010, br, E)

    def roll(self, a):
        for w in self.W:
            w.rotation_euler.x = a
        self.C.rotation_euler.x = a * .4


def sandwich(par=None, s=1., n=1):
    """A tall sandwich, n storeys."""
    E = K.empty("swc", (0, 0, 0), par)
    E.scale = (s,) * 3
    br, gr, ch, to = mat("o_b1", (.66, .38, .13), .8, bump=.6, bscale=18, sss=.1), mat("o_g1", (.09, .33, .05), .5, sss=.2, coat=.3), mat("o_ch", (.90, .52, .05), .4, coat=.4, sss=.2), mat("o_to", (.66, .09, .02), .3, coat=.6, sss=.1)
    z = 0
    for i in range(n):
        K.prim("cube", "sw", br, E, loc=(0, 0, z + .025), scale=(.13, .11, .025), size=2, bevel=.018)
        z += .055
        V.lathe("sw", [(0, 0), (.13, 0), (.155, .010), (.13, .012), (0, .012)], gr, E, wave=.12, k=11, n=80).location.z = z
        K.prim("cube", "sw", ch, E, loc=(0, 0, z + .018), rot=(0, 0, .5), scale=(.115, .115, .006), size=2)
        for q in (-1, 1):
            K.prim("cylinder", "sw", to, E, loc=(q * .055, -.03 * q, z + .032), radius=.055, depth=.016, vertices=40, bevel=.004)
        z += .045
    K.prim("cube", "sw", br, E, loc=(0, 0, z + .022), scale=(.13, .11, .025), size=2, bevel=.018)
    K.tube("sw", [(0, 0, z), (0, 0, z + .13)], .004, WOOD(1), E)
    K.prim("uv_sphere", "sw", mat("o_ol", (.16, .22, .03), .3, coat=.8), E, loc=(0, 0, z + .125), radius=.022, segments=20, ring_count=12)
    return E


def ray(a, b, r=.05, n=900, seed=1, col=(1, .52, .12), es=1.9):
    """A road of light from a to b: a soft tube with sparks that run along it. Returns set(t, k): k = how far it has come."""
    a, b = Vector(a), Vector(b)
    q = np.random.default_rng(seed)
    p, an, rr, sp = q.random(n), q.uniform(0, 6.283, n), np.sqrt(q.random(n)) * r, .10 + .10 * q.random(n)
    d = (b - a).normalized()
    x = d.cross(Vector((0, 0, 1))).normalized()
    y = d.cross(x)
    D_ = W.Dots(n, col, es, "o_ry")
    A_, D2, X_, Y2 = np.array(a), np.array(b - a), np.array(x), np.array(y)

    def f(t, k=1., s=1.):
        u = (p + sp * t) % 1
        P = A_ + (u * k)[:, None] * D2 + (rr * np.cos(an))[:, None] * X_ + (rr * np.sin(an))[:, None] * Y2
        D_.set(P, r * .085 * s * (.5 + .8 * p))
    return f


# ---------------------------------------------------------------- warmth
def warmmat(k):
    """The picture of warmth: k = 0 cold .. 1 hot: bottle green, rust, orange, honey, nearly white; the rim of a thing is a little colder."""
    nm = "o_wm%.2f" % k
    m = bpy.data.materials.get(nm)
    if m:
        return m
    C_ = [(0, (.001, .012, .009)), (.25, (.004, .060, .034)), (.45, (.24, .040, .003)), (.65, (.95, .20, .004)), (.85, (1, .60, .05)), (1, (1, .92, .55))]

    def c(x):
        x = max(0, min(1, x))
        for (a, p), (b, q) in zip(C_, C_[1:]):
            if x <= b:
                return tuple(lerp(i, j, (x - a) / (b - a)) for i, j in zip(p, q))
        return C_[-1][1]
    m = bpy.data.materials.new(nm)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N_, L_ = nt.nodes.new, nt.links.new
    o, e, lw, r = N_("ShaderNodeOutputMaterial"), N_("ShaderNodeEmission"), N_("ShaderNodeLayerWeight"), N_("ShaderNodeValToRGB")
    lw.inputs[0].default_value = .45
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c(k + .06), 1), (*c(k - .30), 1)
    r.color_ramp.elements.new(.45).color = (*c(k - .06), 1)
    L_(lw.outputs["Facing"], r.inputs[0])
    L_(r.outputs[0], e.inputs[0])
    e.inputs[1].default_value = .8 + .5 * k
    L_(e.outputs[0], o.inputs[0])
    return m


def warmth(rule, base=.10):
    """Repaint everything: rule = list of (part of a name or an object, warmth); the last rule that fits wins."""
    for o in bpy.data.objects:
        if o.type not in ("MESH", "CURVE", "FONT"):
            continue
        k = base
        for q, v in rule:
            if (isinstance(q, str) and o.name.startswith(q)) or q is o:
                k = v
        for i, sl in enumerate(o.material_slots):
            sl.link = "OBJECT"
            sl.material = warmmat(k)


def under(E):
    return [E] + list(E.children_recursive)


class Witness:
    """The witness: a small round telescope with one big lens for a face, a gold jacket, two solar panels like folded arms and black glasses. Faces -y, about 1 tall. set(t, look, nod, glasses)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., glasses=True, par=None):
        E = self.E = K.empty("wit", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        fo = mat("o_fo", (.95, .58, .13), .30, 1., bump=1.2, bscale=26)
        iv, dk = IVOR(), mat("o_db", (.018, .035, .030), .25, coat=1.)
        B = self.B = K.empty("wib", (0, 0, .52), E)
        o = K.prim("cylinder", "wi", fo, B, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=.25, depth=.46, vertices=60, bevel=.04)
        K.prim("cylinder", "wi", iv, B, loc=(0, -.19, 0), rot=(PI / 2, 0, 0), radius=.285, depth=.10, vertices=70, bevel=.02)
        K.prim("cylinder", "wi", dk, B, loc=(0, -.232, 0), rot=(PI / 2, 0, 0), radius=.235, depth=.03, vertices=70)
        self.L = K.prim("uv_sphere", "wi", K.pbr("o_le", (.015, .10, .070), .04, coat=1., emit=(.02, .22, .12), es=.25), B, loc=(0, -.235, 0), scale=(.215, .06, .215), segments=60, ring_count=34)
        self.eyes = Z5.eyes(B, .070, .098, -.285, .03)
        self.mo = K.prim("uv_sphere", "wi", K.pbr("o_mo", (.20, .025, .004), .5), B, loc=(0, -.292, -.115), scale=(.05, .015, .012), segments=30, ring_count=16)
        for q in (-1, 1):
            a = K.empty("wip", (q * .27, .06, .02), B)
            K.tube("wi", [(0, 0, 0), (q * .10, 0, 0)], .016, BRASS(), a)
            for i in range(3):
                K.prim("cube", "wi", mat("o_pa", (.010, .075, .060), .18, coat=1.), a, loc=(q * (.20 + .17 * i), 0, 0), scale=(.078, .010, .17), size=2, bevel=.004)
                for j in (-1, 0, 1):
                    K.prim("cube", "wi", BRASS(), a, loc=(q * (.20 + .17 * i), -.012, .09 * j), scale=(.078, .002, .003), size=2)
            setattr(self, "R" if q < 0 else "Q", a)
        for x, y in ((-.14, -.06), (.14, -.06), (0, .20)):
            K.tube("wi", [(x * .8, y, -.20), (x * 1.5, y * 1.4, -.51)], .016, BRASS(), B)
            K.prim("uv_sphere", "wi", dk, B, loc=(x * 1.5, y * 1.4, -.50), radius=.030, segments=20, ring_count=12)
        G = self.G = K.empty("wig", (0, -.325, .03), B)
        for q in (-1, 1):
            K.prim("cylinder", "wg", mat("o_bl", (.008, .009, .008), .05, coat=1.), G, loc=(q * .105, 0, 0), rot=(PI / 2, 0, 0), radius=.092, depth=.022, vertices=50, bevel=.008)
            K.prim("torus", "wg", BRASS(), G, loc=(q * .105, -.006, 0), rot=(PI / 2, 0, 0), major_radius=.092, minor_radius=.008, major_segments=50)
        K.tube("wg", [(-.03, -.01, .02), (0, -.02, .035), (.03, -.01, .02)], .008, BRASS(), G)
        self.gl = glasses
        G.scale = (1,) * 3 if glasses else (.001,) * 3

    def set(self, t, look=(0, 0), nod=0., yaw=0., tilt=0., mouth=.2, blink=9., wide=0., down=0., wave=0.):
        self.B.rotation_euler = (nod, tilt + .02 * math.sin(2 * t), yaw)
        self.B.location.z = .52 + .008 * math.sin(2.4 * t)
        Z5.look(self.eyes, look[0], look[1], .070, blink, wide)
        self.mo.scale = (.045 + .02 * mouth, .015, .006 + .035 * mouth)
        self.G.location.z = .03 - .085 * down
        self.G.rotation_euler.x = .25 * down
        self.R.rotation_euler = (0, .35 + .5 * wave * (1 + math.sin(9 * t)), .5)
        self.Q.rotation_euler = (0, -.35, -.5)


def photo(par=None, w=.30, h=.24, star=True, seed=0, loc=(0, 0, 0), warm=1.):
    """A print from the witness: black with small warm points; one of them is the star."""
    E = K.empty("pho", loc, par)
    K.prim("cube", "ph", IVOR(), E, scale=(w / 2, .003, h / 2), size=2)
    K.prim("cube", "ph", mat("o_pk", (.006, .022, .018), .35, coat=.6), E, loc=(0, -.0035, .01), scale=(w / 2 - .018, .001, h / 2 - .03), size=2)
    q = random.Random(9)
    dd = [(q.uniform(-.40, .40) * w, q.uniform(-.30, .36) * h, q.uniform(.0022, .005)) for _ in range(16)]
    D_ = W.Dots(16, (1, .55, .14), 1.7, "o_ph", E)
    D_.set([(x, -.006, z) for x, z, r in dd], [r for _, _, r in dd])
    s = K.prim("uv_sphere", "phs", K.pbr("o_phs", (1, .8, .4), .5, emit=(1, .74, .30), es=3.), E, loc=(.10 * w, -.006, .10 * h), scale=(.013 * warm, .003, .013 * warm), segments=18, ring_count=12)
    if not star:
        s.hide_render = True
    return E, s


# ---------------------------------------------------------------- the scholars
FOLK = dict(
    ast1=dict(skin=(.52, .28, .16), cloth=(.10, .26, .16), pants=(.12, .08, .05), hair=(.06, .04, .03), w=.95, h=1.02),
    ast2=dict(skin=(.80, .52, .36), cloth=(.56, .30, .05), pants=(.10, .12, .08), hair=(.62, .55, .42), w=1.05, h=1.06),
    ast3=dict(skin=(.66, .38, .24), cloth=(.40, .095, .025), pants=(.16, .12, .06), hair=(.20, .08, .025), w=.98, h=.98))


def scholar(k=1, loc=(0, 0, 0), rot=0., s=1.):
    """One of three astronomers (a wire.Folk): 1 a dark bun with a pencil in it and round glasses, 2 white side hair and a beard, 3 brown curls and a rust cardigan."""
    import wire as W_
    W_.KIND.update(FOLK)
    F = W_.Folk("ast%d" % k, loc, rot, s)
    H, ha = F.H, K.pbr("o_h%d" % k, FOLK["ast%d" % k]["hair"], .7, bump=.9, bscale=30)
    q = random.Random(k)
    if k == 1:
        K.prim("ico_sphere", "sh", ha, H, loc=(0, .035, .275), scale=(.236, .205, .215), subdivisions=5)
        K.prim("ico_sphere", "sh", ha, H, loc=(0, .10, .52), scale=(.10, .095, .09), subdivisions=5)
        K.prim("cylinder", "sh", mat("o_pe", (.80, .30, .03), .4, coat=.6), H, loc=(0, .10, .53), rot=(0, 1.25, .3), radius=.013, depth=.36, vertices=6)
        for i in range(9):
            a = lerp(-1.2, 1.2, i / 8)
            K.prim("ico_sphere", "sh", ha, H, loc=(.205 * math.sin(a), -.175 * math.cos(a), .405 + .02 * math.cos(3 * a)), subdivisions=3, radius=.050)
    elif k == 2:
        for i in range(20):
            a = lerp(-2.5, 2.5, i / 19)
            K.prim("ico_sphere", "sh", ha, H, loc=(.225 * math.sin(a), .215 * math.cos(a) if abs(a) < 1.6 else -.02, .22 + q.uniform(-.05, .08)), subdivisions=3, radius=q.uniform(.05, .07))
        for i in range(18):
            a = lerp(-1.1, 1.1, (i % 9) / 8)
            K.prim("ico_sphere", "sh", ha, H, loc=(.19 * math.sin(a), -.185 * math.cos(a) - .015, .065 - .05 * (i // 9) - .03 * math.cos(a)), subdivisions=3, radius=.055)
        F.mouth.location = (0, -.255, .070)
    else:
        for i in range(60):
            a, e = q.uniform(0, 6.283), q.uniform(.25, 1.5)
            x, y, z = math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)
            if y < -.55 and z < .75:
                continue
            K.prim("ico_sphere", "sh", ha, H, loc=(.225 * x, .02 + .205 * y, .215 + .25 * z), subdivisions=3, radius=q.uniform(.055, .08))
    if k != 3:
        for s_ in (-1, 1):
            K.prim("torus", "sg", BRASS(), H, loc=(s_ * .080, -.245, .262), rot=(PI / 2, 0, 0), major_radius=.066, minor_radius=.006, major_segments=44)
        K.tube("sg", [(-.016, -.248, .27), (0, -.256, .28), (.016, -.248, .27)], .005, BRASS(), H)
    return F


# ---------------------------------------------------------------- the theatre
def theatre(k=1., w=5.2, h=3.7, depth=3.4, y=2.2, foot=True):
    """A stage behind a gold arch, seen from the hall. The stage floor is at z = 0, its edge at y. Returns the two curtain setters: f(k, t), k = 0 closed .. 1 open."""
    K.world((.004, .003, .002), 1.)
    x1 = w / 2
    for i in range(int(depth / .16)):
        K.prim("cube", "sf", WOOD(i % 2), None, loc=(0, y + .08 + .16 * i, -.03), scale=(x1 + .5, .077, .03), size=2, bevel=.004)
    K.prim("cube", "sf", WOOD(0), None, loc=(0, y - .02, -.55), scale=(x1 + 1.6, .03, .52), size=2)
    g, d = GOLD(), mat("o_th", (.030, .100, .060), .85, bump=.6, bscale=40, sss=.05)
    for s in (-1, 1):
        V.lathe("ar", [(.24, -.9), (.24, -.55), (.17, -.45), (.15, .2), (.15, h - .5), (.17, h - .3), (.25, h - .1), (.27, h)], g, K.empty("are", (s * (x1 + .26), y - .06, 0)), n=60, wave=.06, k=12)
        K.prim("cube", "ar", d, None, loc=(s * (x1 + 2.4), y - .02, h / 2), scale=(2.0, .05, h / 2 + 1.5), size=2)
    n = 60
    P = [(-(x1 + .30) + (w + .60) * i / (n - 1), y - .10, h + .05 + .75 * math.sin(PI * i / (n - 1))) for i in range(n)]
    K.tube("ar", P[::4] + [P[-1]], .15, g)
    K.tube("ar", [(x, y_ - .10, z - .20) for x, y_, z in P[::4] + [P[-1]]], .045, IVOR())
    v = [(x, y_ + .02, z) for x, y_, z in P] + [(x, y_ + .02, h + 5) for x, y_, z in P]
    K.mesh("ar", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], d, None, smooth=False)
    E = K.empty("arm", (0, y - .20, h + .72))
    K.prim("uv_sphere", "ar", g, E, scale=(.30, .09, .30), segments=50, ring_count=30)
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("cone", "ar", g, E, loc=(.40 * math.cos(a), 0, .40 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.055, radius2=.004, depth=.24 if i % 2 else .16, vertices=16)
    K.light("AREA", (-1.6, y - 3.2, h + 1.6), 170 * k, (1, .84, .58), 2.2, (0, y, h * .55)).visible_glossy = False
    if foot:
        for i in range(11):
            x = -x1 + .3 + (w - .6) * i / 10
            K.prim("uv_sphere", "fl", g, None, loc=(x, y + .04, .02), scale=(.10, .06, .09), segments=26, ring_count=14)
            K.prim("uv_sphere", "fl", AMB(5.), None, loc=(x, y + .10, .05), radius=.035, segments=18, ring_count=12)
        K.light("AREA", (0, y - .25, .05), 60 * k, (1, .68, .30), 2.4, (0, y + 1.6, 1.8)).visible_glossy = False
    _, f1 = curtain(-x1 - .15, .06, y + .35, h + .75, 0, (.40, .055, .012), name="cu1")
    _, f2 = curtain(x1 + .15, -.06, y + .42, h + .75, 0, (.40, .055, .012), name="cu2")
    K.prim("cube", "bk", mat("o_bd", (.012, .032, .026), .95), None, loc=(0, y + depth, h / 2), scale=(x1 + 1.5, .03, h), size=2)
    K.light("AREA", (0, y - 2.6, h + .6), 75 * k, (1, .80, .50), 1.6, (0, y + .6, 1.3)).visible_glossy = False
    return f1, f2


def box(loc=(0, 0, 0), w=1.9, h=.78, rot=0.):
    """The gold balustrade of a theatre box; its velvet top at z = h, front at y = 0 of its place, facing -y."""
    E = K.empty("bxe", loc)
    E.rotation_euler.z = rot
    K.prim("cube", "bx", mat("o_vl", (.36, .050, .012), .9, bump=.3, bscale=70, sss=.05), E, loc=(0, 0, h), scale=(w / 2, .10, .045), size=2, bevel=.035)
    K.prim("cube", "bx", mat("o_bp", (.62, .52, .30), .5, coat=.3), E, loc=(0, .02, h / 2 - .03), scale=(w / 2, .035, h / 2 - .03), size=2, bevel=.01)
    n = max(2, int(w / .32))
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n
        K.prim("torus", "bx", GOLD(), E, loc=(x, -.030, h * .50), rot=(PI / 2, 0, 0), scale=(.82, 1.35, 1), major_radius=.115, minor_radius=.012, major_segments=50)
        K.prim("uv_sphere", "bx", GOLD(), E, loc=(x, -.030, h * .50), scale=(.035, .018, .055), segments=24, ring_count=14)
    for z in (.03, h - .07):
        K.prim("cube", "bx", GOLD(), E, loc=(0, -.025, z), scale=(w / 2, .02, .014), size=2, bevel=.006)
    return E


class Book:
    """The flip book, lying open on z = 0, spine along y. A page (w wide, h high) can be anywhere in its turn. set(page) with page a real number 0 .. n; pics: function (i) -> (radius, colour strength) of the star on page i."""

    def __init__(self, loc=(0, 0, 0), s=1., n=26, w=.62, h=.82, pics=None, rot=0.):
        E = self.E = K.empty("fbk", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        self.n, self.w, self.m = n, w, 12
        for q in (-1, 1):
            K.prim("cube", "fb", mat("o_cv", (.05, .20, .11), .6, bump=.4, bscale=60), E, loc=(q * (w / 2 + .02), 0, -.02), scale=(w / 2 + .03, h / 2 + .03, .012), size=2, bevel=.008)
            K.prim("cube", "fb", IVOR(), E, loc=(q * w / 2, 0, .008), scale=(w / 2, h / 2, .018), size=2, bevel=.006)
        self.P = []
        ra = [mat("o_pg", (.010, .026, .022), .5), IVOR()]
        for i in range(n):
            m = self.m
            o = K.mesh("pg", [(0, 0, 0)] * (2 * m), [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m - 1)], ra[0], E)
            r, g = pics(i) if pics else (.10, 1.)
            d = None
            if r > 0:
                sm = K.pbr("o_ps%d" % i, (1, .55, .10), .5, emit=(1, .50 + .25 * min(1, g * .4), .08 + .3 * min(1, g * .4)), es=.75 * g)
                sm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, .30 + .10 * min(1, g * .4), .01, 1)
                N_ = 96
                vv = [(0, 0, .003)]
                for h_ in range(N_):
                    a_ = 2 * PI * h_ / N_
                    q_ = (h_ % 6) / 6
                    rr_ = r * (1 + (.34 if (h_ // 6) % 2 else .22) * (1 - abs(2 * q_ - 1)) * min(1, .3 + g))
                    vv.append((rr_ * math.cos(a_ + .10 * (rr_ / r - 1) * 3), rr_ * math.sin(a_ + .10 * (rr_ / r - 1) * 3), .003))
                d = K.mesh("pgs", vv, [(0, h_ + 1, (h_ + 1) % N_ + 1) for h_ in range(N_)], sm, E, smooth=False)
            self.P.append((o, d, r))
        self.h = h

    def set(self, p):
        w, h, m = self.w, self.h, self.m
        for i, (o, d, r) in enumerate(self.P):
            k = max(0., min(1., p - i))                                  # 0 lies right, 1 lies left
            a = PI * ease(k)
            b = .9 * math.sin(PI * k)                                    # the paper bends
            V_, x, z = [], 0., .028 + .0011 * (self.n - i if k < .5 else i)
            ds = w / (m - 1)
            for j in range(m):
                c = a + b * (.5 - j / (m - 1))
                if j:
                    x += ds * math.cos(c)
                    z += ds * math.sin(c)
                V_ += [(x, -h / 2, max(z, .02)), (x, h / 2, max(z, .02))]
            A.put(o, np.array(V_))
            o.hide_render = i > p + 2.2 or i < p - 3.2
            if d:
                j = m // 2
                q0, q1 = Vector(V_[2 * j - 2]), Vector(V_[2 * j + 2])
                t_ = (q1 - q0).normalized()
                nn = Vector((-t_.z, 0, t_.x))                             # the upper face of the page while it lies right
                mid = Vector((V_[2 * j][0], 0, V_[2 * j][2]))
                d.location = mid + .004 * nn * (1 if k < .5 else 1)
                d.rotation_euler = (0, -math.atan2(t_.z, t_.x), 0)
                d.hide_render = o.hide_render


# ---------------------------------------------------------------- inside the star
def core(es=.30, k=1., tgt=(0, 0, 1)):
    """We stand inside the star: slow gold cells all round. Returns set(t)."""
    K.world((.040, .017, .005), 1.)
    S = Star((0, 3, 1), 13, face=False, es=es * 1.5, flames=0)
    r = [n for n in S.m.node_tree.nodes if n.type == "VALTORGB"][0].color_ramp
    r.elements[0].position, r.elements[1].position = .10, .66
    r.elements[0].color, r.elements[1].color = (1, .50, .040, 1), (.16, .030, .001, 1)
    e = r.elements.new(.34)
    e.color = (.72, .20, .008, 1)
    S.b.inputs["Base Color"].default_value = (.02, .008, .002, 1)
    K.light("AREA", (-2.6, -2.4, 4.0), 230 * k, (1, .86, .62), 1.4, tgt).visible_glossy = False
    K.light("AREA", (2.8, 2.8, 3.4), 110 * k, (.62, 1, .70), .9, tgt).visible_glossy = False
    return S


def star_door(par=None):
    """A green door with a round top in a brick arch, hinge left, faces -y. Returns (place, hinge)."""
    E = K.empty("sdr", (0, 0, 0), par)
    n = 24
    arc = [(.44 * math.cos(PI * i / n), 1.40 + .44 * math.sin(PI * i / n)) for i in range(n + 1)]
    P = [(.44, 0)] + arc + [(-.44, 0)]
    H = K.empty("sdh", (-.44, -.02, 0), E)
    v = [(x + .44, y, z) for y in (-.035, .035) for x, z in P]
    m = len(P)
    K.mesh("sd", v, [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], EMER(), H, smooth=False)
    for x in (-.2, 0, .2):
        K.prim("cube", "sd", mat("o_e2", (.010, .10, .055), .4, coat=.5), H, loc=(.44 + x, -.040, .78), scale=(.006, .004, .72), size=2)
    K.prim("uv_sphere", "sd", BRASS(), H, loc=(.78, -.08, .85), radius=.045, segments=30, ring_count=20)
    K.prim("torus", "sd", BRASS(), H, loc=(.44, -.060, 1.32), rot=(PI / 2 - .2, 0, 0), major_radius=.07, minor_radius=.014, major_segments=40)
    K.prim("uv_sphere", "sd", BRASS(), H, loc=(.44, -.045, 1.40), radius=.03, segments=24, ring_count=16)
    K.prim("cube", "sd", BRASS(), H, loc=(.44, -.042, .62), scale=(.12, .006, .028), size=2, bevel=.004)
    bk = [mat("o_bk%d" % i, c, .85, bump=.8, bscale=18) for i, c in enumerate(((.52, .16, .035), (.62, .24, .05), (.44, .12, .03)))]
    for i in range(17):
        a = PI * i / 16
        K.prim("cube", "sk", bk[i % 3], E, loc=(.56 * math.cos(a), 0, 1.40 + .56 * math.sin(a)), rot=(0, PI / 2 - a, 0), scale=(.050, .09, .10), size=2, bevel=.012)
    for s in (-1, 1):
        for i in range(12):
            K.prim("cube", "sk", bk[(i + (s > 0)) % 3], E, loc=(s * .56, 0, .06 + .117 * i), scale=(.10, .09, .053), size=2, bevel=.012)
    K.prim("cube", "sk", WOOD(1), E, loc=(0, -.62, -.05), scale=(1.0, .62, .05), size=2, bevel=.015)
    K.prim("cube", "sk", mat("o_mt", (.42, .24, .07), .95, bump=1.2, bscale=60), E, loc=(0, -.42, .012), scale=(.36, .20, .012), size=2, bevel=.006)
    return E, H


class Porter:
    """One of the two who push: 'stone' (the star's own weight) or 'fire'. Faces -y with both palms forward at y = -.78 s. set(t, push, look, wide, size)."""

    def __init__(self, kind="stone", loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("por", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.s, self.kind = s, kind
        B = self.B = K.empty("porb", (0, 0, 0), E)
        q = random.Random(3)
        if kind == "stone":
            m, d = mat("o_sto", (.20, .24, .17), .9, bump=1.6, bscale=9), mat("o_st2", (.12, .15, .10), .95, bump=1.4, bscale=12)
            for (x, y, z), r in (((0, .10, 1.05), (.52, .40, .50)), ((0, .16, .62), (.44, .36, .34)), ((-.45, .14, 1.38), (.20, .19, .17)), ((.45, .14, 1.38), (.20, .19, .17)), ((0, -.08, 1.68), (.30, .28, .27)), ((.05, -.02, 1.90), (.20, .22, .12))):
                o = K.prim("ico_sphere", "po", m, B, loc=(x, y, z), scale=r, subdivisions=4)
                o.data = o.data.copy()
                for v in o.data.vertices:
                    c = Vector((round(v.co.x * 2.6), round(v.co.y * 2.6), round(v.co.z * 2.6)))
                    v.co *= 1 + .05 * math.sin(3.1 * c.x + 5.3 * c.y + 7.7 * c.z)
            for i in range(26):
                a = q.uniform(0, 6.28)
                K.prim("ico_sphere", "po", mat("o_mos", (.16, .34, .05), .95, bump=1.5, bscale=40, sss=.2), B, loc=(.30 * math.cos(a) * q.random(), .02 + .25 * math.sin(a) * q.random(), 1.93 + q.uniform(-.02, .05)), subdivisions=3, radius=q.uniform(.03, .06))
            eye, br, self.y0 = (.075, .105, -.315, 1.70), d, 1.70
        else:
            m = K.pbr("o_fp", (.34, .05, .001), .6, emit=(1, .20, .002), es=.60, bump=.5, bscale=5)
            nt = m.node_tree                                             # red gold at the feet, yellow at the crown, with slow flame lines
            tc, sx, wv, ad, rp = (nt.nodes.new("ShaderNode" + k) for k in ("TexCoord", "SeparateXYZ", "TexWave", "Math", "ValToRGB"))
            wv.inputs["Scale"].default_value, wv.inputs["Distortion"].default_value, wv.inputs["Detail"].default_value = 1.1, 9., 1.
            ad.operation, ad.inputs[1].default_value = "MULTIPLY_ADD", .30
            rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .25, 1.9 / 2.3
            rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (.72, .070, .001, 1), (1, .46, .020, 1)
            nt.links.new(tc.outputs["Object"], sx.inputs[0])
            nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
            dv = nt.nodes.new("ShaderNodeMath")
            dv.operation, dv.inputs[1].default_value = "MULTIPLY", .42
            nt.links.new(sx.outputs[2], dv.inputs[0])
            nt.links.new(wv.outputs[1], ad.inputs[0])
            nt.links.new(dv.outputs[0], ad.inputs[2])
            nt.links.new(ad.outputs[0], rp.inputs[0])
            nt.links.new(rp.outputs[0], nt.nodes["Principled BSDF"].inputs["Emission Color"])
            d = K.pbr("o_fq", (.45, .18, .004), .5, emit=(1, .42, .015), es=.70)
            K.tube("po", [(0, .06, .35), (0, .08, .80), (0, .04, 1.20), (0, -.04, 1.60), (0, -.04, 1.82)], .42, m, B, [.7, 1.05, .98, .72, .25])
            K.prim("uv_sphere", "po", d, B, loc=(0, -.17, .95), scale=(.26, .22, .34), segments=40, ring_count=26)
            self.F = []
            for i in range(13):
                a = -1.25 + 2.5 * i / 12
                e = K.empty("pof", (.23 * math.sin(a), .02, 1.60 + .16 * math.cos(a)), B)
                e.rotation_euler.y = a * .75
                L = .34 + .20 * (i % 3 == 1) + .12 * math.cos(a)
                K.tube("po", [(0, 0, -.05), (.05, 0, L * .4), (-.03, 0, L * .75), (.03, 0, L)], .085, m if i % 2 else d, e, [1.2, 1, .5, .04])
                self.F.append(e)
            for ring_, (z_, r_, L_, n_) in enumerate(((.62, .40, .30, 15), (1.32, .36, .24, 13), (.92, .44, .20, 14))):      # a coat of little flames
                for i in range(n_):
                    a = 2 * PI * (i + .5 * ring_) / n_
                    if ring_ and math.sin(a) < -.55:
                        continue
                    e = K.empty("pof", (r_ * math.cos(a), .06 + r_ * .95 * math.sin(a), z_), B)
                    e.rotation_euler = (-.55 * math.sin(a), .55 * math.cos(a), 0)
                    K.tube("po", [(0, 0, -.08), (.03, 0, L_ * .4), (-.02, 0, L_ * .75), (.02, 0, L_)], .085, d if i % 2 else m, e, [1, 1, .5, .04])
                    self.F.append(e)
            for s_ in (-1, 1):
                for j in range(4):
                    e = K.empty("pof", (s_ * (.46 - .05 * j), -.12 - .16 * j, 1.22 - .02 * j), B)
                    K.tube("po", [(0, 0, 0), (.02, .02, .10), (-.01, .05, .17), (.01, .08, .24)], .06, d if j % 2 else m, e, [1, .9, .5, .04])
                    self.F.append(e)
            eye, br, self.y0 = (.075, .105, -.315, 1.60), mat("o_fb", (.34, .06, .005), .8), 1.60
        for s_ in (-1, 1):
            K.tube("po", [(s_ * .40, 0, 1.26), (s_ * .52, -.30, 1.10), (s_ * .26, -.74, 1.22)], .125, m, B, [1.2, 1.05, .95])
            K.prim("uv_sphere", "po", m, B, loc=(s_ * .26, -.76, 1.24), scale=(.13, .06, .16), segments=30, ring_count=20)
            K.tube("po", [(s_ * .20, .10, .55), (s_ * .24, .05 + .20 * s_, .30), (s_ * .24, .30 * s_ + .15, .04)], .15, m, E, [1.1, 1, 1])
            K.prim("uv_sphere", "po", m, E, loc=(s_ * .24, .30 * s_ + .06, .07), scale=(.15, .24, .08), segments=30, ring_count=20)
        self.eyes = Z5.eyes(B, *eye)
        self.br = []
        for s_ in (-1, 1):
            e = K.empty("pob", (s_ * .115, eye[2] - .06, eye[3] + .12), B)
            K.tube("po", [(-.07, .02, 0), (0, -.01, .012), (.07, .02, 0)], .024, br, e, [.7, 1, .7])
            self.br.append((e, s_))
        self.mo = K.prim("uv_sphere", "po", IVOR(), B, loc=(0, eye[2] + .005, eye[3] - .135), scale=(.075, .03, .022), segments=30, ring_count=16)

    def set(self, t, push=0., look=(0, 0), wide=0., size=1., blink=9., brow=1.):
        self.E.scale = (self.s * size,) * 3
        self.B.rotation_euler = (.10 + .03 * math.sin(9 * t) + push, .02 * math.sin(7 * t), 0)
        Z5.look(self.eyes, look[0], look[1], .075, blink, wide)
        for e, q in self.br:
            e.rotation_euler.y = q * .45 * brow
        self.mo.scale = (.075, .03, .020 + .006 * math.sin(11 * t))
        if self.kind == "fire":
            for i, e in enumerate(self.F):
                e.scale = (1, 1, 1 + .22 * math.sin(9 * t + 2.3 * i))


class Wave:
    """The wave that wants to get out: a curl of hot gold with a foam comb and a face. Faces -y; about 1.4 high, 1.5 wide at s = 1. set(t, h, look, wide, blink, mouth, brow, lean)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("wav", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        self.s = s
        C_ = [(.62, 0), (.60, .30), (.50, .70), (.30, 1.10), (0, 1.36), (-.32, 1.40), (-.56, 1.22), (-.62, 1.00), (-.52, .98), (-.40, 1.10), (-.20, 1.10), (-.06, .90), (-.06, .60), (-.16, .30), (-.36, 0)]
        P = []
        for i in range(len(C_) - 1):                                      # a smooth line through the points
            a, b, c, d = (Vector(C_[max(0, min(len(C_) - 1, i + j))]) for j in (-1, 0, 1, 2))
            for j in range(5):
                u = j / 5
                P.append(.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
        P.append(Vector(C_[-1]))
        n, m = 60, len(P)
        v = []
        for i in range(n):
            x = -1 + 2 * i / (n - 1)
            h = max(.02, 1 - abs(x) ** 2.6)
            for p in P:
                v.append((x * .95, p.x * (.45 + .55 * h) + .16 * x * x, p.y * h ** .6))
        g = K.pbr("o_wv", (.30, .075, .002), .25, emit=(1, .34, .012), es=.60, coat=.5)
        nt = g.node_tree
        tc, sp, wv, rp = (nt.nodes.new("ShaderNode" + k) for k in ("TexCoord", "Mapping", "TexWave", "ValToRGB"))
        self.mp = sp
        wv.inputs["Scale"].default_value, wv.inputs["Distortion"].default_value = 2.2, 2.5
        wv.bands_direction = "X"
        rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (.86, .17, .002, 1), (1, .44, .020, 1)
        nt.links.new(tc.outputs["Object"], sp.inputs[0])
        nt.links.new(sp.outputs[0], wv.inputs["Vector"])
        nt.links.new(wv.outputs[0], rp.inputs[0])
        for k in ("Emission Color",):
            nt.links.new(rp.outputs[0], nt.nodes["Principled BSDF"].inputs[k])
        K.mesh("wv", v, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], g, E)
        fo = K.pbr("o_wf", (1, .86, .56), .6, emit=(1, .74, .36), es=.35, sss=.3)
        q = random.Random(2)
        self.fo = []
        for i in range(120):
            x = q.uniform(-.93, .93)
            h = max(.02, 1 - abs(x) ** 2.6)
            p = P[q.choice(range(24, 41))]
            o = K.prim("ico_sphere", "wf", fo, E, loc=(x * .95, p.x * (.45 + .55 * h) + .16 * x * x, p.y * h ** .6), subdivisions=3, radius=q.uniform(.035, .095) * (.5 + .5 * h))
            self.fo.append((o, q.uniform(0, 6.28)))
        self.eyes = Z5.eyes(E, .135, .20, -.14, .74)
        self.br = []
        for s_ in (-1, 1):
            e = K.empty("wvb", (s_ * .21, -.27, .95), E)
            K.tube("wv", [(-.11, .02, -.01), (0, -.01, .02), (.11, .02, -.01)], .032, fo, e, [.6, 1, .6])
            self.br.append((e, s_))
        self.mo = K.prim("uv_sphere", "wv", K.pbr("o_mo", (.20, .025, .004), .5), E, loc=(0, -.20, .44), scale=(.10, .05, .04), segments=36, ring_count=20)

    def set(self, t, h=1., look=(0, 0), wide=0., blink=9., mouth=.3, brow=0., lean=0., tilt=0.):
        self.E.scale = (self.s * (1 + .35 * (1 - h)), self.s, self.s * h * (1 + .03 * math.sin(6 * t)))
        self.E.rotation_euler.x, self.E.rotation_euler.y = lean, tilt
        self.mp.inputs["Location"].default_value = (.3 * math.sin(t), -.5 * t, .6 * t)
        for i, (o, p) in enumerate(self.fo):
            o.scale = (1 + .20 * math.sin(5 * t + p),) * 3
        Z5.look(self.eyes, look[0], look[1], .135, blink, wide)
        for e, q in self.br:
            e.rotation_euler.y = q * .5 * brow
            e.location.z = .95 + .04 * wide
        self.mo.scale = (.075 + .05 * mouth, .05, .014 + .10 * mouth)


def boulders(n=60, seed=1, s=(.08, .30)):
    """Lumps of the falling star: dark crust, hot cracks. List of (object, radius)."""
    q = random.Random(seed)
    m = [mat("o_bo1", (.36, .14, .03), .9, bump=1.6, bscale=7), mat("o_bo2", (.52, .26, .06), .9, bump=1.6, bscale=7), K.pbr("o_bo3", (.42, .10, .004), .8, emit=(1, .24, .004), es=.34, bump=1.6, bscale=7)]
    nt = m[2].node_tree
    vo, rp = nt.nodes.new("ShaderNodeTexVoronoi"), nt.nodes.new("ShaderNodeValToRGB")
    vo.feature, vo.inputs["Scale"].default_value = "DISTANCE_TO_EDGE", 1.7
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (1, .36, .015, 1), (.10, .016, .001, 1)
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = .02, .16
    nt.links.new(vo.outputs["Distance"], rp.inputs[0])
    nt.links.new(rp.outputs[0], nt.nodes["Principled BSDF"].inputs["Emission Color"])
    nt.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.1
    L = []
    for i in range(n):
        r = q.uniform(*s)
        o = K.prim("ico_sphere", "bo", m[i % 3], None, subdivisions=2, radius=1.)
        o.scale = (r, r * q.uniform(.7, 1), r * q.uniform(.7, 1))
        L.append((o, r))
    return L


# ---------------------------------------------------------------- bath and boat
class Tub:
    """A claw foot bath, long side along x, rim at z = .78; the water turns to a funnel. set(t, k, lev): k = how deep the whirl is, lev = height of the water."""

    def __init__(self, loc=(0, 0, 0), s=1., col=(.03, .40, .28), gold=False):
        E = self.E = K.empty("tub", loc)
        E.scale = (s,) * 3
        n, prof = 90, [(.30, .16), (.60, .17), (.80, .30), (.90, .55), (.96, .76), (1.02, .79), (1.04, .765), (1.0, .74), (.95, .50), (.84, .24), (.62, .12), (.30, .10)]
        P = []
        for i in range(len(prof) - 1):
            for j in range(4):
                P.append(Vector(prof[i]).lerp(Vector(prof[i + 1]), j / 4))
        P.append(Vector(prof[-1]))
        m = len(P)
        v = [(1.05 * p.x * math.cos(2 * PI * i / n), .68 * p.x * math.sin(2 * PI * i / n), p.y + .06 * p.x * (math.cos(2 * PI * i / n) ** 4) * (p.y > .6)) for i in range(n) for p in P]
        K.mesh("tb", v, [(i * m + j, i * m + j + 1, ((i + 1) % n) * m + j + 1, ((i + 1) % n) * m + j) for i in range(n) for j in range(m - 1)], mat("o_tb", (.84, .76, .56), .25, coat=.9), E)
        for a in (.6, PI - .6, PI + .6, -.6):
            e = K.empty("tbf", (.70 * math.cos(a), .46 * math.sin(a), .0), E)
            e.rotation_euler.z = a
            K.tube("tb", [(0, 0, .22), (.10, 0, .16), (.06, 0, .06), (.14, 0, .03)], .040, GOLD(), e, [1.3, 1, .8, 1.2])
            for h in (-1, 0, 1):
                K.prim("uv_sphere", "tb", GOLD(), e, loc=(.17, h * .035, .025), scale=(.045, .018, .024), segments=16, ring_count=10)
        self.nr, self.na = 46, 110
        f = [(j * self.na + i, j * self.na + (i + 1) % self.na, (j + 1) * self.na + (i + 1) % self.na, (j + 1) * self.na + i) for j in range(self.nr - 1) for i in range(self.na)]
        w = mat("o_wa", col, .04, coat=1.) if not gold else K.pbr("o_wg2", (1, .42, .04), .1, emit=(1, .32, .01), es=.5, coat=1.)
        self.W = K.mesh("wa", [(0, 0, 0)] * (self.nr * self.na), f, w, E)
        q = np.random.default_rng(4)
        self.fr, self.fa = .06 + .86 * q.random(420) ** .6, q.uniform(0, 6.283, 420)
        self.D = W.Dots(420, (.92, .96, .82), .10, "o_fm", E)

    def z(self, r, a, t, k):
        """height over the still water at (r, a)."""
        return -k * .46 * np.exp(-((r / .20) ** 1.1)) + .022 * k * np.sin(3 * a + 13 * np.sqrt(np.maximum(r, .01)) - 7 * t) * np.clip(r * 3, 0, 1) + .006 * np.sin(9 * r - 3 * t)

    def set(self, t, k=1., lev=.60):
        r = np.linspace(.012, .94, self.nr)[:, None]
        a = 2 * PI * np.arange(self.na)[None, :] / self.na
        z = lev + self.z(r, a, t, k)
        A.put(self.W, np.stack([1.05 * r * np.cos(a), .68 * r * np.sin(a), z], -1).reshape(-1, 3))
        aa = self.fa + 1.1 * t * (.25 + k) / np.maximum(.12, self.fr) ** 1.0
        self.D.set(np.column_stack([1.05 * self.fr * np.cos(aa), .68 * self.fr * np.sin(aa), lev + self.z(self.fr, aa, t, k) + .003]), .0065)

    def at(self, t, r, a, k=1., lev=.60):
        """World position on the water."""
        bpy.context.view_layer.update()
        return self.E.matrix_world @ Vector((1.05 * r * math.cos(a), .68 * r * math.sin(a), lev + float(self.z(np.float64(r), a, t, k))))


def boat(s=1., m=None):
    """A folded paper boat, bow at +x, water line at z = 0."""
    E = K.empty("pbt", (0, 0, 0))
    E.scale = (s,) * 3
    m = m or IVOR()
    v = [(-.34, 0, -.08), (.34, 0, -.08), (-.62, 0, .24), (.62, 0, .24), (0, -.24, .13), (0, .24, .13), (-.22, 0, .10), (.22, 0, .10), (0, 0, .52)]
    for f in ((0, 1, 4), (0, 4, 2), (1, 3, 4), (1, 0, 5), (0, 2, 5), (1, 5, 3)):
        o = K.mesh("pb", v, [f], m, E, smooth=False)
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("pb", [v[2], v[4], v[3], v[5], v[2]], .008, EMER(), E)
    return E


def duck(s=1.):
    """A rubber duck, looks along +x."""
    E = K.empty("dck", (0, 0, 0))
    E.scale = (s,) * 3
    y = mat("o_dk", (.92, .52, .02), .25, coat=1., sss=.1)
    K.prim("uv_sphere", "dk", y, E, loc=(0, 0, .10), scale=(.20, .15, .12), segments=44, ring_count=28)
    K.tube("dk", [(-.12, 0, .12), (-.20, 0, .18), (-.25, 0, .25)], .07, y, E, [1.2, .8, .15])
    K.prim("uv_sphere", "dk", y, E, loc=(.12, 0, .29), radius=.105, segments=40, ring_count=26)
    K.prim("uv_sphere", "dk", mat("o_db", (.80, .16, .01), .3, coat=.8), E, loc=(.235, 0, .275), scale=(.055, .055, .020), segments=26, ring_count=16)
    for q in (-1, 1):
        K.prim("uv_sphere", "dk", y, E, loc=(-.03, q * .14, .13), scale=(.11, .03, .06), segments=26, ring_count=16)
        K.prim("uv_sphere", "dk", mat("o_ink", (.035, .025, .015), .1, coat=1.), E, loc=(.185, q * .062, .325), radius=.018, segments=18, ring_count=12)
    return E


class Webb:
    """The James Webb telescope: 18 gold hexagons, a small mirror on three legs, the kite of foil below. The mirror looks along -y."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("web", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        g = K.pbr("o_wbm", (1, .60, .14), .30, emit=(1, .42, .04), es=.28, coat=.6)
        g.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 1.
        ir = mat("o_ir", (.030, .034, .028), .55, bump=.5, bscale=20, coat=.2)
        d = .232
        for q in range(-2, 3):
            for r in range(-2, 3):
                if abs(q + r) > 2 or (q == 0 and r == 0):
                    continue
                x, z = d * (q + r / 2) , d * r * math.sqrt(3) / 2
                e = K.empty("wbh", (x, .16 * (x * x + z * z) * -1, z), E)
                e.rotation_euler = (.30 * z, 0, -.30 * x)
                K.prim("cylinder", "wb", g, e, rot=(PI / 2, 0, 0), radius=.130, depth=.03, vertices=6, bevel=.006)
        K.prim("cylinder", "wb", ir, E, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), radius=.10, depth=.10, vertices=6)
        T_ = (0, -.98, .02)
        for P in ((0, 0, .56), (-.50, 0, -.32), (.50, 0, -.32)):
            K.tube("wb", [P, T_], .012, ir, E)
        K.prim("cylinder", "wb", g, E, loc=T_, rot=(PI / 2, 0, 0), radius=.075, depth=.03, vertices=30)
        K.prim("cube", "wb", ir, E, loc=(0, .14, -.2), scale=(.24, .10, .42), size=2, bevel=.03)
        for i, c in enumerate(((.88, .74, .46), (.74, .56, .28), (.88, .74, .46), (.70, .50, .22), (.60, .40, .16))):
            z, k = -.66 - .055 * i, 1 - .035 * i
            P = [(-1.5 * k, 0, z), (-.95 * k, -.62 * k, z + .03), (0, -.80 * k, z + .05), (.95 * k, -.62 * k, z + .03), (1.5 * k, 0, z), (.95 * k, .62 * k, z + .03), (0, .80 * k, z + .05), (-.95 * k, .62 * k, z + .03), (0, 0, z - .02)]
            m = mat("o_foil%d" % i, c, .22, bump=.5, bscale=6, coat=.6)
            m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .8
            K.mesh("wf", P, [(j, (j + 1) % 8, 8) for j in range(8)], m, E, smooth=False)


class Hubble:
    """The Hubble telescope: a silver tube with an open lid and two gold wings. Looks along -y."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("hub", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        sv = mat("o_hs", (.62, .60, .50), .22, coat=.6, bump=.3, bscale=30)
        sv.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .85
        V.lathe("hb", [(0, -.9), (.36, -.9), (.40, -.86), (.40, -.10), (.31, .0), (.31, 1.0), (.335, 1.0), (.335, 1.04), (.29, 1.04), (.28, .2), (0, .2)], sv, K.empty("hbe", (0, 0, 0), E), n=70)
        bpy.data.objects["hbe"].rotation_euler.x = PI / 2
        for y in (-.98, -.5, 0., .5):
            K.prim("torus", "hb", BRASS(), E, loc=(0, y, 0), rot=(PI / 2, 0, 0), major_radius=.325 if y < .1 else .41, minor_radius=.012, major_segments=70)
        K.prim("cylinder", "hb", DARK(), E, loc=(0, -.96, 0), rot=(PI / 2, 0, 0), radius=.285, depth=.02, vertices=60)
        LD = K.empty("hbl", (0, -1.03, .32), E)
        LD.rotation_euler.x = -1.9
        K.prim("cylinder", "hb", sv, LD, loc=(0, 0, -.32), rot=(PI / 2, 0, 0), radius=.33, depth=.02, vertices=60)
        self.P = []
        for q in (-1, 1):
            e = K.empty("hbp", (q * .40, 0, 0), E)
            K.tube("hb", [(0, 0, 0), (q * .16, 0, 0)], .022, BRASS(), e)
            K.prim("cube", "hb", mat("o_hp", (.70, .36, .05), .25, coat=.9), e, loc=(q * .60, 0, 0), scale=(.42, .38, .010), size=2)
            for i in range(-3, 4):
                K.prim("cube", "hb", BRASS(), e, loc=(q * .60 + .12 * i, 0, .012), scale=(.004, .38, .003), size=2)
            for i in (-1, 0, 1):
                K.prim("cube", "hb", BRASS(), e, loc=(q * .60, .19 * i, .012), scale=(.42, .004, .003), size=2)
            e.rotation_euler.x = 1.05
            self.P.append(e)


def case(s=1., col=(.42, .22, .05)):
    """A small travel case."""
    E = K.empty("cse", (0, 0, 0))
    E.scale = (s,) * 3
    K.prim("cube", "cs", mat("o_cs%.2f" % col[0], col, .6, bump=.5, bscale=20, coat=.3), E, loc=(0, 0, .15), scale=(.20, .075, .14), size=2, bevel=.025)
    for q in (-.11, .11):
        K.prim("cube", "cs", BRASS(), E, loc=(q, 0, .15), scale=(.012, .078, .143), size=2, bevel=.006)
    K.tube("cs", [(-.06, 0, .29), (-.05, 0, .34), (.05, 0, .34), (.06, 0, .29)], .010, WOOD(2), E)
    return E
