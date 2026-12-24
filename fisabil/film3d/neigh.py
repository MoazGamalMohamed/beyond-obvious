"""Kit of film 26: the neighbour who would not be quiet. A tall crooked house that is the whole Earth; behind every door lives somebody who shakes; far below, a fjord that rocks like a bowl of soup.

Burghi: the tenant who cannot sleep, a striped night cap in saffron and olive, a clothes peg on its end. Ziad: a rust red dressing gown colour, olive trousers, a honey scarf against the cold.
Colours: copper pipes, moss and ochre wallpapers, lamp honey; in the fjord slate, ochre strata, turquoise ice, water like green glass."""
import math
import random

import bpy
import cast as C
import clinic as M
import frost as X
import hotel as H_
import kit as K
import lost as O
import nerves as W
import numpy as np
import rain as R
import sea5 as Z5
import space3 as S3
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
BRASS, GOLD, WOOD, IVOR, EMER, DARK, AMB = O.BRASS, O.GOLD, O.WOOD, O.IVOR, O.EMER, O.DARK, O.AMB
COP = lambda: K.pbr("n_cop", (.56, .17, .055), .28, 1., bump=.15, bscale=12, col2=(.30, .115, .045), cscale=3)
SAFF, OLIV = lambda: mat("n_saf", (.80, .42, .045), .85, bump=.7, bscale=60, sss=.05), lambda: mat("n_oli", (.12, .17, .045), .85, bump=.7, bscale=60, sss=.05)
RUST = lambda: mat("n_rus", (.46, .115, .022), .85, bump=.7, bscale=50, sss=.05)
IRON = lambda: mat("n_iro", (.10, .115, .095), .45, coat=.3, bump=.3, bscale=10)
SLATE = lambda: K.pbr("n_sla", (.20, .20, .13), .85, bump=1.3, bscale=3.2, col2=(.58, .335, .125), cscale=.9)
ICE = lambda: K.pbr("n_ice", (.24, .70, .56), .16, coat=1., sss=.35, bump=.5, bscale=3, col2=(.55, .84, .66), cscale=1.4)
SNOW = lambda: mat("n_sno", (.86, .84, .70), .7, bump=.5, bscale=4, sss=.2)
WATER = lambda: K.pbr("n_wat", (.012, .155, .105), .07, coat=1., bump=.18, bscale=5)
INK = lambda: mat("n_ink", (.020, .016, .010), .7)
PAPR = lambda: mat("n_pap", (.82, .74, .52), .85, sss=.1)

A.SKY.update({
    "night26": ((.036, .042, .026), [(0, (.012, .010, .005)), (.28, (.09, .070, .024)), (.36, (.17, .150, .055)), (.50, (.050, .080, .050)), (1, (.006, .024, .020))], (-5, -6, 9), .45, (1, .80, .50)),
    "fjord26": ((.120, .115, .075), [(0, (.10, .11, .06)), (.28, (.92, .62, .26)), (.36, (.80, .64, .30)), (.50, (.34, .46, .30)), (1, (.045, .20, .17))], (-6, -5, 8), 2.2, (1, .82, .52)),
    "cold26": ((.080, .090, .062), [(0, (.06, .08, .05)), (.28, (.62, .56, .32)), (.36, (.46, .50, .32)), (.50, (.20, .32, .24)), (1, (.025, .11, .10))], (-6, -5, 6), 1.3, (1, .84, .60)),
})


# ---------------------------------------------------------------- the two
def burghi(cap=True):
    """The tenant without sleep. Empty "bncap" (night cap, head space); the tail of the cap swings with set by capswing()."""
    b = C.robot()
    H = bpy.data.objects["b_head"]
    if cap:
        E = K.empty("bncap", (0, .02, .36), H)
        E.rotation_euler = (-.10, .06, 0)
        rings = 15
        cen = lambda f: Vector((.52 * f ** 1.7, .05 * f, .34 * math.sin(2.35 * f) + .02))
        P, F, n = [], [], 48
        for j in range(rings + 1):
            f = j / rings
            c, r = cen(f), .295 * (1 - f) ** .8 + .020
            d = (cen(min(1, f + .02)) - cen(max(0, f - .02))).normalized()
            a_ = Vector((0, 1, 0))
            b_ = d.cross(a_).normalized()
            for i in range(n):
                q = 2 * PI * i / n
                P.append(c + a_ * (r * math.cos(q)) + b_ * (r * math.sin(q)))
        for k, m in ((0, SAFF()), (1, OLIV())):
            F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(rings) if (j // 2) % 2 == k for i in range(n)]
            K.mesh("nc", P, F, m, E).modifiers.new("s", "SOLIDIFY").thickness = .010
        K.prim("torus", "nc", IVOR(), E, loc=(0, 0, .01), scale=(1, 1, 1.3), major_radius=.300, minor_radius=.030, major_segments=70)
        t_ = cen(1.)
        K.prim("cube", "nc", WOOD(1), E, loc=t_ + Vector((.03, 0, -.05)), scale=(.016, .014, .062), size=2, bevel=.004)      # a clothes peg
        K.prim("cube", "nc", WOOD(1), E, loc=t_ + Vector((.062, 0, -.05)), rot=(0, .12, 0), scale=(.012, .014, .062), size=2, bevel=.004)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad out of bed: the jumper in rust, olive trousers, the honey scarf."""
    z = O.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.40, .100, .022), (.28, .066, .014)), ("z_o25", (.115, .125, .045), (.08, .09, .03))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


# ---------------------------------------------------------------- the house
def pipes(y, w=9., seed=1, z=(.35, 2.9), n=4, r=.035):
    """Copper pipes with elbows and a wheel on a wall at y. Returns set(t, k): they hum."""
    q = random.Random(seed)
    E = K.empty("npi", (0, y - .07, 0))
    for i in range(n):
        x = lerp(-w / 2 + .5, w / 2 - .5, (i + .5) / n) + q.uniform(-.3, .3)
        zz = q.uniform(*z)
        s = q.choice((-1, 1))
        L_ = q.uniform(.6, 1.6)
        P = [(x, 0, -.2), (x, 0, zz - .10), (x + s * .03, 0, zz - .03), (x + s * .10, 0, zz), (x + s * L_, 0, zz), (x + s * (L_ + .07), 0, zz + .03), (x + s * (L_ + .10), 0, zz + .10), (x + s * (L_ + .10), 0, 5.2)]
        K.tube("np", P, r * q.uniform(.8, 1.4), COP(), E)
        for p in (P[1], P[4], (x, 0, zz * .45)):
            K.prim("uv_sphere", "np", BRASS(), E, loc=p, scale=(r * 1.75, r * 1.5, r * 1.75), segments=20, ring_count=12)
        if i % 2 == 0:
            K.prim("torus", "np", RUST(), E, loc=(x, -.10, zz * .45), rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.013, major_segments=36)
            for a in range(3):
                K.tube("np", [(x + .07 * math.cos(a * PI / 3), -.10, zz * .45 + .07 * math.sin(a * PI / 3)), (x - .07 * math.cos(a * PI / 3), -.10, zz * .45 - .07 * math.sin(a * PI / 3))], .008, RUST(), E)

    def f(t, k=1.):
        E.location.x, E.location.z = .006 * k * math.sin(31 * t), .005 * k * math.sin(37 * t + 1)
    return f


def paper_(col, y=2.6, w=10., h=5.4, seed=1, kind=0):
    """A papered wall facing -y with a wooden skirting: kind 0 stripes, 1 leaves, 2 diamonds."""
    c2 = tuple(min(1, 1.45 * v + .01) for v in col)
    m, m2 = mat("n_wp%.2f%.2f" % col[:2], col, .92, bump=.35, bscale=24), mat("n_wq%.2f%.2f" % col[:2], c2, .85, bump=.35, bscale=24)
    K.prim("cube", "wl", m, None, loc=(0, y + .05, h / 2), scale=(w / 2, .05, h / 2), size=2)
    V_, F = [], []
    q = random.Random(seed)

    def poly(P):
        F.append(tuple(range(len(V_), len(V_) + len(P))))
        V_.extend((a, y - .004, b) for a, b in P)
    if kind == 0:
        for i in range(int(w / .42)):
            x = -w / 2 + .42 * i
            poly([(x, .2), (x + .13, .2), (x + .13, h), (x, h)])
    else:
        for i in range(int(w / .5)):
            for j in range(int(h / .55)):
                x, z = -w / 2 + .25 + .5 * i + .25 * (j % 2), .5 + .55 * j
                if kind == 2:
                    poly([(x, z - .15), (x + .09, z), (x, z + .15), (x - .09, z)])
                else:
                    for s in (-1, 1):
                        poly([(x, z - .12), (x + s * .10, z - .02), (x + s * .13, z + .11), (x + s * .03, z + .04)][:: s])
    K.mesh("wl", V_, F, m2, None, smooth=False)
    K.prim("cube", "wl", WOOD(2), None, loc=(0, y - .03, .10), scale=(w / 2, .035, .10), size=2, bevel=.01)
    K.prim("cube", "wl", WOOD(2), None, loc=(0, y - .02, 2.95), scale=(w / 2, .025, .035), size=2, bevel=.01)


def flat(col=(.10, .125, .045), kind=0, y=2.6, w=10., k=1., seed=1, look="night26", tgt=(0, .4, 1.1), pipe=4, lamps=((0, .9, 2.55),), window=None):
    """A flat of the house: paper, floor, pipes, a lamp. Returns the set of the pipes."""
    A.air(look, k, tgt)
    O.parquet(-3, y + .2, w / 2)
    paper_(col, y, w, 5.4, seed, kind)
    f = pipes(y, w, seed, n=pipe) if pipe else (lambda t, k=1.: None)
    for p in lamps:
        O.lamp(p, 1.05, 55 * k)
    if window:
        win(window, y)
    O.key(.85 * k, tgt)
    return f


def win(c=(1.6, 1.75), y=2.6, r=.55, moon=True):
    """A round window with a night outside."""
    x, z = c
    K.prim("cylinder", "wi", K.pbr("n_ni", (.004, .030, .026), .3, emit=(.006, .050, .042), es=.6), None, loc=(x, y - .01, z), rot=(PI / 2, 0, 0), radius=r, depth=.03, vertices=90)
    q = random.Random(4)
    for i in range(26):
        a, b = q.uniform(0, 6.28), r * .92 * q.random() ** .5
        K.prim("uv_sphere", "wi", AMB(4.), None, loc=(x + b * math.cos(a), y - .03, z + b * math.sin(a)), radius=q.uniform(.003, .007), segments=8, ring_count=6)
    if moon:
        K.prim("uv_sphere", "wi", K.pbr("n_mo", (.9, .74, .40), .8, emit=(1, .72, .30), es=1.1, bump=.6, bscale=9), None, loc=(x - .16, y - .03, z + .14), scale=(.13, .02, .13), segments=50, ring_count=30)
    K.prim("torus", "wi", WOOD(1), None, loc=(x, y - .04, z), rot=(PI / 2, 0, 0), major_radius=r + .03, minor_radius=.045, major_segments=90)
    for a in (0, PI / 2):
        K.prim("cube", "wi", WOOD(1), None, loc=(x, y - .05, z), rot=(0, a, 0), scale=(r, .015, .018), size=2, bevel=.004)


class Door:
    """A flat door facing -y with a brass knocker, a bell and an empty for the name sign (S). set(k): open 0..1 to the inside; shake."""

    def __init__(self, loc=(0, 0, 0), col=(.30, .070, .018), s=1., rot=0.):
        E = self.E = K.empty("dor", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        for x in (-1, 1):
            K.prim("cube", "do", WOOD(1), E, loc=(x * .56, 0, 1.10), scale=(.07, .09, 1.10), size=2, bevel=.012)
        K.prim("cube", "do", WOOD(1), E, loc=(0, 0, 2.24), scale=(.66, .10, .07), size=2, bevel=.012)
        K.prim("cube", "do", DARK(), E, loc=(0, .30, 1.08), scale=(.50, .01, 1.08), size=2)
        m = mat("n_do%.2f%.2f" % col[:2], col, .45, coat=.6, bump=.25, bscale=14)
        D = self.D = K.empty("dol", (-.48, 0, 0), E)
        K.prim("cube", "do", m, D, loc=(.48, 0, 1.08), scale=(.48, .035, 1.08), size=2, bevel=.012)
        for z, h in ((.52, .34), (1.50, .44)):
            for x in (.26, .70):
                K.prim("cube", "do", m, D, loc=(x, -.040, z), scale=(.165, .014, h), size=2, bevel=.012)
        K.prim("uv_sphere", "do", GOLD(), D, loc=(.86, -.085, 1.02), radius=.040, segments=26, ring_count=16)
        self.N = K.empty("don", (.48, -.075, 1.30), D)                          # knocker
        K.prim("uv_sphere", "do", GOLD(), D, loc=(.48, -.05, 1.31), radius=.032, segments=22, ring_count=14)
        K.prim("torus", "do", GOLD(), self.N, loc=(0, 0, -.075), rot=(PI / 2, 0, 0), major_radius=.070, minor_radius=.013, major_segments=40)
        self.S = K.empty("dos", (.48, -.062, 1.62), D)
        K.prim("cube", "do", GOLD(), self.S, scale=(.22, .008, .13), size=2, bevel=.008)

    def set(self, k=0., knock=0., shake=0., t=0.):
        self.D.rotation_euler = (.012 * shake * math.sin(41 * t), 0, 1.75 * k + .02 * shake * math.sin(53 * t))
        self.N.rotation_euler.x = -.9 * knock


def sign(par, kind):
    """A picture on the brass name sign (no words): quake, volcano, ice, peak."""
    e = K.empty("sgn", (0, -.014, 0), par)
    if kind == "quake":
        K.tube("sg", [(-.18, 0, 0), (-.11, 0, 0), (-.08, 0, .07), (-.04, 0, -.09), (0, 0, .10), (.04, 0, -.08), (.07, 0, .05), (.10, 0, 0), (.18, 0, 0)], .008, INK(), e)
    elif kind == "volcano":
        K.mesh("sg", [(-.13, 0, -.09), (.13, 0, -.09), (.035, 0, .035), (-.035, 0, .035)], [(0, 1, 2, 3)], INK(), e, smooth=False)
        for x, z in ((-.05, .085), (0, .105), (.05, .085)):
            K.prim("uv_sphere", "sg", RUST(), e, loc=(x, 0, z), scale=(.014, .006, .018), segments=16, ring_count=10)
    elif kind == "ice":
        for a in range(3):
            c, s = .10 * math.cos(a * PI / 3 + PI / 2), .10 * math.sin(a * PI / 3 + PI / 2)
            K.tube("sg", [(-c, 0, -s), (c, 0, s)], .008, INK(), e)
            for q in (-1, 1):
                for f in (.55,):
                    p = Vector((q * c * f, 0, q * s * f))
                    for b in (-.7, .7):
                        d = Vector((q * (c * math.cos(b) - s * math.sin(b)), 0, q * (c * math.sin(b) + s * math.cos(b)))) * .40
                        K.tube("sg", [p, p + d], .006, INK(), e)
    else:
        K.tube("sg", [(-.16, 0, -.08), (-.06, 0, .05), (-.02, 0, .0), (.05, 0, .10), (.16, 0, -.08)], .008, INK(), e)
    return e


def bed(loc=(0, 0, 0), rot=0., s=1., col=None):
    """A brass bed, head at +y: returns (E, set(t, k)): the patchwork blanket breathes; k = 1 flat, 0 thrown back."""
    E = K.empty("nbe", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    K.prim("cube", "be", mat("n_mat", (.78, .68, .44), .9, sss=.1), E, loc=(0, 0, .42), scale=(.56, 1.0, .11), size=2, bevel=.05)
    K.prim("cube", "be", WOOD(2), E, loc=(0, 0, .27), scale=(.60, 1.04, .05), size=2, bevel=.012)
    for y, h in ((1.04, 1.15), (-1.04, .80)):
        for x in (-1, 1):
            K.tube("be", [(x * .58, y, 0), (x * .58, y, h - .1)], .026, BRASS(), E)
            K.prim("uv_sphere", "be", GOLD(), E, loc=(x * .58, y, h - .06), radius=.045, segments=26, ring_count=16)
        K.tube("be", [(-.58, y, h - .22), (-.30, y, h - .05), (0, y, h), (.30, y, h - .05), (.58, y, h - .22)], .020, BRASS(), E)
        for i in range(5):
            x = -.40 + .20 * i
            K.tube("be", [(x, y, .34), (x, y, h - .03 - .55 * x * x)], .011, BRASS(), E)
    K.prim("uv_sphere", "be", IVOR(), E, loc=(0, .74, .60), scale=(.36, .20, .095), segments=50, ring_count=30)
    nu, nv = 60, 50
    cs = [SAFF(), OLIV(), RUST(), mat("n_tea", (.020, .19, .15), .85, bump=.7, bscale=60, sss=.05)]
    P = [(0, 0, 0)] * (nu * nv)
    B = []
    for k_ in range(4):
        F = [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1) if ((i // 10) + 2 * (j // 10) + (j // 10) // 2) % 4 == k_]
        B.append(K.mesh("bl", P, F, cs[k_], E))
    u, v = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv))

    def f(t, k=1., body=.16):
        x = .66 * u
        y = lerp(-1.02, .50, 0) + 1.52 * v * lerp(.42, 1, k)
        z = .555 + body * np.exp(-(u / .55) ** 2) * (.75 + .25 * np.sin(1.3 * t)) * (v > -1) * np.clip(v * 4, 0, 1) - .30 * np.clip((np.abs(u) - .82) / .18, 0, 1) ** 1.5
        z = z + (1 - k) * .16 * np.sin(9 * v + 3 * u) + .012 * np.sin(14 * u + 5 * v) + .010 * np.sin(17 * v)
        Q = np.stack([x, y, z], -1).reshape(-1, 3)
        for o in B:
            A.put(o, Q)
    f(0)
    return E, f


class Liquid:
    """A round liquid surface with a body under it, inside a bowl or a glass: set(t, tilt, ring, lev): tilt = seiche along x (height at the rim), ring = small rings from the middle."""

    def __init__(self, r, z0, z1, m, par=None, r0=None, dirx=(1, 0)):
        self.r, self.z, self.d = r, z1, dirx
        self.nr, self.na = 30, 72
        E = self.E = K.empty("liq", (0, 0, 0), par)
        self.o = K.mesh("lq", [(0, 0, 0)] * (self.nr * self.na), [(j * self.na + i, j * self.na + (i + 1) % self.na, (j + 1) * self.na + (i + 1) % self.na, (j + 1) * self.na + i) for j in range(self.nr - 1) for i in range(self.na)], m, E)
        self.q, self.a = np.meshgrid(np.linspace(.002, 1, self.nr), 2 * PI * np.arange(self.na) / self.na, indexing="ij")

    def h(self, x, y, t, tilt=0., ring=0.):
        s = (x * self.d[0] + y * self.d[1]) / self.r
        rr = np.hypot(x, y) / self.r
        return self.z + tilt * np.sin(s * PI / 2) + ring * self.r * np.sin(26 * rr - 15 * t) * (1 - .5 * rr)

    def set(self, t, tilt=0., ring=0.):
        x, y = self.r * self.q * np.cos(self.a), self.r * self.q * np.sin(self.a)
        A.put(self.o, np.stack([x, y, self.h(x, y, t, tilt, ring)], -1).reshape(-1, 3))


def glass(loc=(0, 0, 0), s=1., par=None):
    """A glass of water on a table; returns (E, Liquid)."""
    E = K.empty("gls", loc, par)
    E.scale = (s,) * 3
    X.thin(V.lathe("gs", [(0, .004), (.055, .004), (.070, .20), (.072, .215)], K.pbr("n_gg", (.95, 1, .95), .02, coat=1., alpha=.12), E, n=70))
    K.prim("torus", "gs", K.pbr("n_gr", (.9, 1, .9), .05, coat=1., alpha=.55), E, loc=(0, 0, .215), major_radius=.072, minor_radius=.0025, major_segments=70)
    w = K.pbr("n_wt", (.35, .80, .62), .03, coat=1., alpha=.42)
    X.thin(V.lathe("gs", [(0, .010), (.052, .010), (.0655, .150)], w, E, n=70))
    return E, Liquid(.0655, 0, .150, w, E)


def bowl(loc=(0, 0, 0), s=1., par=None, col=(.62, .245, .035), spoon=False):
    """Burghi's soup: a glazed bowl; returns (E, Liquid)."""
    E = K.empty("bwl", loc, par)
    E.scale = (s,) * 3
    V.lathe("bw", [(0, 0), (.13, 0), (.14, .012), (.13, .025), (.22, .07), (.275, .145), (.285, .185), (.272, .188), (.255, .145), (.20, .080), (0, .045)], mat("n_bw", (.030, .22, .155), .16, coat=1., bump=.1, bscale=6), E, n=90)
    K.prim("torus", "bw", BRASS(), E, loc=(0, 0, .186), major_radius=.279, minor_radius=.0065, major_segments=90)
    L_ = Liquid(.262, .05, .150, K.pbr("n_sou", col, .10, coat=1., bump=.15, bscale=12), E)
    if spoon:
        K.tube("bw", [(.10, .02, .09), (.24, .06, .24), (.36, .09, .37)], .010, BRASS(), E)
    return E, L_


class Crumbs:
    """Things that swim in the soup: rounds of carrot, leaves, two noodles."""

    def __init__(self, L_, par, n=15, seed=2, s=1.):
        q = random.Random(seed)
        self.L, self.O = L_, []
        for i in range(n):
            a, r = q.uniform(0, 6.28), L_.r * .82 * q.random() ** .5
            if i % 3:
                o = K.prim("cylinder", "cr", mat("n_car", (.86, .24, .012), .45, coat=.4, sss=.2), par, radius=.026 * s, depth=.010 * s, vertices=30, bevel=.002)
            else:
                o = K.prim("uv_sphere", "cr", mat("n_lea", (.10, .30, .03), .5, coat=.4, sss=.2), par, scale=(.024 * s, .012 * s, .003 * s), segments=18, ring_count=10)
            self.O.append((o, r * math.cos(a), r * math.sin(a), q.uniform(0, 6)))

    def set(self, t, tilt=0.):
        for o, x, y, p in self.O:
            x2 = x + .16 * self.L.r * math.sin(p) * (tilt / max(1e-6, self.L.r))
            o.location = (x2, y, self.L.h(x2, y, t, tilt) + .004)
            o.rotation_euler = (0, -math.atan(tilt / self.L.r * 1.4), p + .2 * t)


# ---------------------------------------------------------------- the cellar of needles
def quake_y(u):
    """Trace of an ordinary earthquake, u 0..1."""
    e = np.where(u < .22, .03, np.exp(-np.maximum(0, u - .30) * 5.) * np.clip((u - .22) * 14, 0, 1))
    return e * (np.sin(210 * u) + .7 * np.sin(341 * u + 1) + .6 * np.sin(517 * u * (1 + .1 * u))) / 1.9


def comb_y(u, n=13):
    return np.sin(2 * PI * n * u) * .72


class Drum:
    """A turning drum with a paper and a needle. kind 'quake' or 'comb'. Axis along x, front = -y. set(a, t): a = turn in rad; the needle rides on the ink."""

    def __init__(self, loc=(0, 0, 0), kind="comb", r=.20, w=.52, s=1., rot=0., legs=True):
        E = self.E = K.empty("drm", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.k, self.r = quake_y if kind == "quake" else comb_y, r
        D = self.D = K.empty("drr", (0, 0, .34), E)
        K.prim("cylinder", "dr", PAPR(), D, rot=(0, PI / 2, 0), radius=r, depth=w, vertices=100)
        for x in (-1, 1):
            K.prim("cylinder", "dr", BRASS(), D, loc=(x * (w / 2 + .010), 0, 0), rot=(0, PI / 2, 0), radius=r + .010, depth=.020, vertices=80, bevel=.004)
            K.prim("cube", "dr", WOOD(1), E, loc=(x * (w / 2 + .055), 0, .20), scale=(.020, .060, .20), size=2, bevel=.008)
        K.prim("cylinder", "dr", BRASS(), D, rot=(0, PI / 2, 0), radius=.014, depth=w + .16, vertices=20)
        K.prim("cube", "dr", WOOD(0), E, loc=(0, 0, .02), scale=(w / 2 + .12, .24, .025), size=2, bevel=.010)
        u = np.linspace(0, 1, 900)
        an = 2 * PI * .985 * u
        for j, (off, th) in enumerate(((0, .0042),)):
            x = off + self.k(u) * .17
            K.tube("dr", [(float(a), float((r + .002) * -math.cos(b)), float((r + .002) * math.sin(b))) for a, b in zip(x, an)], th, INK(), D)
        self.N = K.empty("ndl", (0, -.02, .72), E)
        K.tube("dr", [(0, 0, 0), (0, -(r + .010), -.36)], .0065, IRON(), self.N, [1.4, .5])
        K.prim("uv_sphere", "dr", BRASS(), self.N, radius=.024, segments=24, ring_count=14)
        K.tube("dr", [(-w / 2 - .05, -.02, .40), (-w / 2 - .05, -.02, .72), (w / 2 + .05, -.02, .72), (w / 2 + .05, -.02, .40)], .010, BRASS(), E)

    def set(self, a, k=1.):
        """The point of the paper that is in front now (local angle 0 + a) is where the needle stands."""
        self.D.rotation_euler.x = -a
        u = np.array([(a / (2 * PI * .985)) % 1.])
        self.N.location.x = float(self.k(u)[0]) * .17 * k


# ---------------------------------------------------------------- the tenants
class Tenant:
    """The people behind the doors. kind 'quake' (a pile of rock slabs on springs, a zigzag for a mouth), 'volcano' (a stout cook with a pot of lava on his head), 'ice' (a thin organist of ice). Faces -y. set(t, look, wide, mouth, blink, brow, shake, arms)."""

    def __init__(self, kind="quake", loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("ten", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        B = self.B = K.empty("tenb", (0, 0, 0), E)
        self.kind, self.S = kind, []
        if kind == "quake":
            q = random.Random(6)
            z = .48
            for i, (w, h) in enumerate(((.40, .19), (.44, .17), (.36, .20), (.42, .18), (.33, .22))):
                e = K.empty("slb", (0, 0, z + h / 2), B)
                m = K.pbr("n_sl%d" % i, ((.30, .17, .065), (.20, .125, .055), (.42, .255, .090), (.17, .15, .075), (.36, .185, .055))[i], .9, bump=1.5, bscale=7)
                o = K.prim("cube", "tq", m, e, scale=(w, w * .78, h / 2 * .96), size=2, bevel=.035)
                self.S.append((e, i))
                z += h
            for x in (-1, 1):
                P = [(x * .22 + .07 * math.cos(a), .07 * math.sin(a), .04 + .46 * a / (2 * PI * 4)) for a in np.linspace(0, 2 * PI * 4, 90)]
                K.tube("tq", P, .014, IRON(), E)
                K.prim("uv_sphere", "tq", RUST(), E, loc=(x * .22, -.07, .045), scale=(.11, .17, .055), segments=30, ring_count=18)
            H = self.S[3][0]
            ez, ey, md = .045, -.345, self.S[2][0]
            self.mo = K.tube("tq", [(-.22, -.292, .02), (-.15, -.294, -.05), (-.08, -.294, .03), (0, -.294, -.05), (.08, -.294, .03), (.15, -.294, -.05), (.22, -.292, .02)], .017, INK(), md)
            top = self.S[4][0]
            V.lathe("tq", [(0, .25), (.10, .245), (.155, .20), (.165, .12), (.27, .105), (.28, .115), (.26, .125), (.17, .14)], INK(), K.empty("hat", (.05, 0, 0), top), n=60)
            sh, sz, hm = .46, .95, K.pbr("n_sl0", (.30, .17, .065), .9, bump=1.5, bscale=7)
        elif kind == "volcano":
            m = K.pbr("n_vo", (.115, .075, .050), .95, bump=1.7, bscale=6, col2=(.24, .095, .035), cscale=2)
            V.lathe("tv", [(0, .03), (.50, .03), (.60, .12), (.56, .40), (.42, .85), (.30, 1.20), (.255, 1.42), (.215, 1.42), (.19, 1.36), (0, 1.33)], m, B, n=90)
            self.lv = K.pbr("n_la", (.85, .19, .0), .5, emit=(1, .30, .0), es=.38, bump=.6, bscale=8)
            K.prim("uv_sphere", "tv", self.lv, B, loc=(0, 0, 1.36), scale=(.215, .215, .055), segments=40, ring_count=20)
            q = random.Random(2)
            for i in range(6):
                a = 2 * PI * i / 6 + .4
                R0 = lambda z: float(np.interp(z, (.12, .40, .85, 1.20, 1.42), (.60, .56, .42, .30, .255))) + .008
                zs = np.linspace(1.42, 1.42 - q.uniform(.15, .5), 8)
                K.tube("tv", [(R0(z) * math.cos(a + .12 * math.sin(9 * z)), R0(z) * math.sin(a + .12 * math.sin(9 * z)), z) for z in zs], .030, self.lv, B, [1, 1, 1.1, 1.3])
            ap = [(x_ := .50 * math.sin(a), -.50 * math.cos(a)) for a in np.linspace(-.75, .75, 24)]
            zs = np.linspace(.16, .80, 16)
            P = []
            for z in zs:
                r = float(np.interp(z, (.12, .40, .85), (.60, .56, .42))) + .022
                for a in np.linspace(-.72, .72, 24):
                    P.append((r * math.sin(a), -r * math.cos(a), z))
            K.mesh("tv", P, [(j * 24 + i, j * 24 + i + 1, (j + 1) * 24 + i + 1, (j + 1) * 24 + i) for j in range(15) for i in range(23)], IVOR(), B)
            K.prim("torus", "tv", IVOR(), B, loc=(0, 0, .80), major_radius=.455, minor_radius=.018, major_segments=70)
            H, ez, ey = B, 1.06, -.355
            self.mo = K.prim("uv_sphere", "tv", INK(), B, loc=(0, -.415, .885), rot=(.25, 0, 0), scale=(.080, .025, .035), segments=30, ring_count=18)
            for x in (-1, 1):
                K.tube("tv", [(0, -.405, .945), (x * .07, -.415, .960), (x * .15, -.385, .935), (x * .19, -.35, .965)], .024, m, B, [1.1, 1.2, .9, .3])
            sh, sz, hm = .47, .86, m
        else:
            m = ICE()
            K.tube("ti", [(0, 0, .02), (0, .01, .45), (0, 0, .95), (0, -.02, 1.30)], .22, m, B, [1.15, .95, .80, .55])
            K.prim("ico_sphere", "ti", m, B, loc=(0, -.03, 1.52), scale=(.215, .20, .27), subdivisions=5)
            q = random.Random(5)
            for i in range(13):
                a = -.4 + (PI + .8) * i / 12
                K.prim("cone", "ti", m, B, loc=(.17 * math.cos(a), .03 + .13 * math.sin(a), 1.76 + .03 * math.sin(a)), rot=(-.5 * math.sin(a), .5 * math.cos(a), 0), radius1=.045, radius2=.003, depth=q.uniform(.16, .34), vertices=8)
            for i in range(9):
                a = PI + PI * (i + .5) / 9
                K.prim("cone", "ti", m, B, loc=(.11 * math.cos(a), -.03 + .16 * math.sin(a), 1.27 - .04), rot=(PI, 0, 0), radius1=.026, radius2=.002, depth=.13 + .06 * (i % 2), vertices=8)
            for x in (-1, 1):
                K.tube("ti", [(x * .02, -.225, 1.21), (x * .085, -.235, 1.235), (x * .085, -.235, 1.185), (x * .02, -.225, 1.21)], .012, INK(), B)
            H, ez, ey = B, 1.565, -.200
            self.mo = K.prim("uv_sphere", "ti", INK(), B, loc=(0, -.222, 1.395), scale=(.045, .018, .016), segments=24, ring_count=14)
            sh, sz, hm = .24, 1.18, m
        r = .078 if kind != "ice" else .058
        self.r = r
        self.eyes = Z5.eyes(H, r, r * 1.35, ey, ez)
        self.br = []
        for x in (-1, 1):
            e = K.empty("tbr", (x * r * 1.4, ey - .055, ez + r * 1.45), H)
            K.tube("tb", [(-.075, .02, 0), (0, -.01, .012), (.075, .02, 0)], .020, INK() if kind != "ice" else SNOW(), e, [.7, 1, .7])
            self.br.append((e, x))
        self.A = []
        for x in (-1, 1):
            a = K.empty("tar", (x * sh, -.02, sz), B)
            K.tube("ta", [(0, 0, 0), (x * .13, -.05, -.17), (x * .11, -.22, -.30)], .060 if kind != "ice" else .034, hm, a, [1.1, 1, .8])
            h = K.empty("tha", (x * .11, -.26, -.31), a)
            K.prim("uv_sphere", "ta", hm if kind != "quake" else RUST(), h, scale=(.085, .075, .075) if kind != "ice" else (.05, .05, .05), segments=26, ring_count=16)
            self.A.append((a, h, x))

    def set(self, t, look=(0, 0), wide=0., mouth=0., blink=9., brow=0., shake=0., arms=(0., 0.), lean=0., turn=0.):
        s = shake
        self.B.location = (.03 * s * math.sin(47 * t), 0, .035 * abs(math.sin(23 * t)) * s + .010 * math.sin(2.2 * t))
        self.B.rotation_euler = (lean, .05 * s * math.sin(39 * t) + .015 * math.sin(1.7 * t), turn)
        for e, i in self.S:
            e.location.x = (.02 + .10 * s) * math.sin((2 + 29 * min(1, s * 3)) * t + 2.1 * i) * (.3 + .2 * i)
            e.rotation_euler.z = .12 * s * math.sin(33 * t + 1.3 * i)
        Z5.look(self.eyes, look[0], look[1], self.r, blink, wide)
        for e, x in self.br:
            e.rotation_euler.y = x * .45 * brow
        if self.kind == "quake":
            self.mo.scale.z = .35 + 2.6 * mouth
        else:
            self.mo.scale.z = (.035 if self.kind == "volcano" else .016) * (1 + 1.8 * mouth)
        for (a, h, x), v in zip(self.A, arms):
            a.rotation_euler = (-1.5 * v, .12 * s * math.sin(41 * t + x), 0)


def organ(loc=(0, 0, 0), s=1., n=15):
    """An organ of ice: pipes, keys, a stool of snow; returns set(t, P): P = pressed keys (floats 0..n-1); pipes glow a little and breathe."""
    E = K.empty("org", loc)
    E.scale = (s,) * 3
    m = ICE()
    PI_ = []
    for i in range(n):
        x = (i - (n - 1) / 2) * .155
        h = .75 + 1.25 * (1 - abs(i - (n - 1) / 2) / ((n - 1) / 2)) ** .8 + .12 * (i % 2)
        e = K.empty("opi", (x, .25, .95), E)
        K.prim("cylinder", "og", m, e, loc=(0, 0, h / 2), radius=.066, depth=h, vertices=36, bevel=.012)
        K.prim("cube", "og", K.pbr("n_ogd", (.010, .085, .070), .4), e, loc=(0, -.062, .20), scale=(.030, .012, .045), size=2, bevel=.006)
        PI_.append(e)
    K.prim("cube", "og", SNOW(), E, loc=(0, .22, .47), scale=(1.28, .28, .47), size=2, bevel=.05)
    KY = []
    for i in range(n):
        e = K.empty("oky", ((i - (n - 1) / 2) * .115, -.06, .80), E)
        K.prim("cube", "og", IVOR() if i % 2 else K.pbr("n_oge", (.05, .36, .27), .2, coat=1.), e, loc=(0, -.12, 0), scale=(.050, .13, .022), size=2, bevel=.008)
        KY.append(e)
    for i in range(22):
        q = random.Random(i)
        K.prim("cone", "og", m, E, loc=(-1.25 + 2.5 * i / 21, -.05, .70 - .05), rot=(PI, 0, 0), radius1=.030, radius2=.002, depth=q.uniform(.10, .30), vertices=8)

    def f(t, P=()):
        for i, (a, b) in enumerate(zip(PI_, KY)):
            k = max([max(0, 1 - abs(i - p)) for p in P] + [0])
            b.rotation_euler.x = .16 * k
            a.scale = (1 + .10 * k, 1 + .10 * k, 1 + .05 * k + .01 * math.sin(30 * t) * k)
    return f


class Dragonet:
    """The dragon that was meant as a joke: as big as a tea pot, saffron and olive, puffs. set(t, puff)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("dgt", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m, d = K.pbr("n_dg", (.115, .33, .060), .5, coat=.5, bump=.9, bscale=30, col2=(.22, .42, .06), cscale=8), SAFF()
        K.tube("dg", [(0, .42, .05), (.10, .32, .07), (.02, .18, .13), (0, .02, .19), (0, -.06, .30), (0, -.09, .40)], .095, m, E, [.12, .45, 1.0, 1.25, .75, .6])
        K.prim("uv_sphere", "dg", d, E, loc=(0, -.055, .19), scale=(.085, .08, .115), segments=30, ring_count=20)
        H = self.H = K.empty("dgh", (0, -.12, .46), E)
        K.prim("uv_sphere", "dg", m, H, scale=(.115, .12, .10), segments=36, ring_count=22)
        K.prim("uv_sphere", "dg", m, H, loc=(0, -.12, -.025), scale=(.080, .085, .055), segments=30, ring_count=20)
        for x in (-1, 1):
            K.prim("uv_sphere", "dg", INK(), H, loc=(x * .030, -.200, .0), radius=.011, segments=14, ring_count=8)
            K.tube("dg", [(x * .05, .03, .08), (x * .075, .07, .14), (x * .07, .12, .17)], .018, d, H, [1, .7, .15])
            for y in (-.02, .20):
                K.tube("dg", [(x * .08, y, .14), (x * .12, y - .03, .06), (x * .12, y - .06, .02)], .035, m, E, [1, .8, 1])
        for i in range(8):
            f = i / 7
            K.prim("cone", "dg", d, E, loc=(0, lerp(-.0, .36, f), lerp(.36, .11, f ** .7)), rot=(-.5, 0, 0), radius1=.028, radius2=.002, depth=.075, vertices=4)
        self.W = []
        for x in (-1, 1):
            w = K.empty("dgw", (x * .06, .06, .27), E)
            K.mesh("dg", [(0, 0, 0), (x * .16, .02, .14), (x * .27, .06, .05), (x * .19, .06, -.01), (x * .12, .08, -.05)], [(0, 1, 2, 3, 4)], d, w, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
            self.W.append((w, x))
        self.eyes = Z5.eyes(H, .034, .052, -.085, .045)
        self.P = W.Dots(140, (.62, .56, .40), .10, "n_puf")
        self.q = np.random.default_rng(3).random((140, 4))

    def set(self, t, puff=0., look=(0, 0), blink=9.):
        for w, x in self.W:
            w.rotation_euler.y = x * (.25 + .35 * math.sin(9 * t))
        self.H.rotation_euler = (.10 * math.sin(3 * t), 0, .15 * math.sin(1.7 * t))
        Z5.look(self.eyes, look[0], look[1], .034, blink, .2)
        bpy.context.view_layer.update()
        q, M_ = self.q, self.H.matrix_world
        o = np.array(M_ @ Vector((0, -.21, 0)))
        d = np.array(M_.to_3x3() @ Vector((0, -1, 0)))
        f = (q[:, 0] + .9 * t) % 1
        P = o + d * (f * .55)[:, None] + (q[:, 1:] - .5) * (f * .30)[:, None] + np.array((0, 0, .22)) * (f ** 2)[:, None]
        self.P.set(P, puff * (.008 + .035 * f) * np.sin(PI * f) + 1e-5)


# ---------------------------------------------------------------- the fjord
class Fjord:
    """Two walls and deep water between them, seen from inside, running to +y and then round a bend. half = half width at the water. peak: the mountain on the left at y = 9 stands (1) or is gone (0). ice: the glacier in its gully.
    water(f, t): f(x, y) -> height. s = overall scale."""

    def __init__(self, peak=1., ice=1., look="fjord26", k=1., half=1.9, seed=3, n=150, res=(60, 90), air=True, tgt=(0, 4, 1)):
        if air:
            A.air(look, k, tgt)
        self.half = half
        cx = self.cx = lambda y: 2.6 * ease(seg(y, 12, 22)) * 2.2

        def h(x, y):
            d = abs(x - cx(y)) - half
            if d < 0:
                return -1.2 + .8 * math.exp(d * 3)
            e = 1 - math.exp(-d * 1.15)
            z = (3.9 + .8 * K.fbm(x * .22 + seed, y * .17, 1, 3)) * e + .75 * K.fbm(x * .8, y * .8 + seed, 2, 5) * min(1, d * 1.6)
            z += .16 * math.sin(7.5 * z)                                        # steps of the strata
            if x < cx(y):
                g = math.exp(-((y - 9) / 1.05) ** 2)
                z -= 1.5 * g * math.exp(-((d - 1.4) / 1.6) ** 2)                 # the gully
                p = math.exp(-(((x + 6.0) / 1.7) ** 2 + ((y - 9.0) / 1.7) ** 2))
                z += (3.5 * p if peak > .5 else -1.9 * p)
            return z
        self.h = h
        self.T = K.terrain("fj", SLATE(), (30, 34), n, lambda x, y: h(x, y + 14), None)
        self.T.location = (0, 14, 0)
        if ice:
            nu, nv = 24, 60
            P = []
            for j in range(nv):
                x = lerp(-half - .25, -half - 4.6, j / (nv - 1))
                for i in range(nu):
                    u = -1 + 2 * i / (nu - 1)
                    y = 9 + u * (.62 + .12 * math.sin(j * .3)) * ice + .15 * math.sin(j * .16)
                    P.append((x, y, h(x, y) + .34 * ice * (1 - u * u) + .05 * math.sin(j * 1.9) * (1 - u * u) + .02))
            self.G = K.mesh("gl", P, [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)], ICE(), None)
        self.T.data.materials.append(SNOW())
        for p in self.T.data.polygons:                                          # snow on the flat tops
            c = p.center
            if c.z > 3.7 + .8 * K.fbm(c.x * .6, c.y * .6, 4, 4) and p.normal.z > .62:
                p.material_index = 1
        if air:
            K.light("SUN", (-6, -8, 7), 1.5 * k, (1, .80, .48), .05, tgt)
        nx, ny = self.res = res
        self.u, self.v = np.meshgrid(np.linspace(-1, 1, nx), np.linspace(0, 1, ny))
        self.Y = -4 + 30 * self.v ** 1.4
        self.CX = np.array([cx(y) for y in self.Y[:, 0]])[:, None]
        self.X = self.CX + self.u * (half + .55)
        self.Wt = K.mesh("wt", [(0, 0, 0)] * (nx * ny), [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], WATER(), None)

    def water(self, t, tilt=0., f=None, wob=.018):
        """tilt: the seiche: one side up, the other down (height at the walls)."""
        z = tilt * np.sin(self.u * PI / 2) + wob * (np.sin(5 * self.X + 2 * t) + np.sin(3.7 * self.Y - 1.6 * t + self.X))
        if f is not None:
            z = z + f(self.X, self.Y)
        A.put(self.Wt, np.stack([self.X, self.Y, z], -1).reshape(-1, 3))

    def at(self, x, tilt):
        return tilt * math.sin(max(-1, min(1, x / (self.half + .55))) * PI / 2)


class Spray:
    """Water that is thrown: set(lt, c, k): crown at c, height k."""

    def __init__(self, n=2600, seed=1, col=(.42, .80, .60)):
        self.D = W.Dots(n, col, .10, "n_spr")
        self.q = np.random.default_rng(seed).random((n, 6))

    def set(self, lt, c=(0, 0, 0), k=1., w=1., lean=(0, 0), T=1.8, r=1.):
        q = self.q
        a, v = 6.283 * q[:, 0], .35 + .65 * q[:, 1]
        tt = max(0, lt) * (1.0 - .15 * q[:, 2]) / T
        z = k * 4 * v * tt * (1 - tt / 1.0) * (.5 + .5 * v)
        d = w * (.25 + .9 * q[:, 3]) * tt ** .7
        P = np.column_stack([c[0] + d * np.cos(a) + lean[0] * tt, c[1] + d * np.sin(a) + lean[1] * tt, c[2] + z])
        self.D.set(P, np.where((z > -.05) & (tt > 0), r * (.010 + .045 * q[:, 4] ** 3), 1e-5))


def ship(kind="navy", loc=(0, 0, 0), s=1., rot=0.):
    """A small ship, bow to +x: 'navy' grey green with one mast, 'tour' ivory with rows of windows and a saffron funnel."""
    E = K.empty("shp", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    m = mat("n_na", (.16, .20, .155), .5, coat=.3) if kind == "navy" else IVOR()
    P, F, n = [], [], 26
    for i in range(n):
        f = i / (n - 1)
        x = lerp(-1.5, 1.7, f)
        w = .33 * (1 - max(0, (f - .62) / .38) ** 2.2) * (.86 + .14 * min(1, f * 6))
        sh = .36 + .16 * max(0, f - .5) ** 1.2
        P += [(x - .12 * (f > .9), 0, -.18), (x - .05 * f, w * .72, -.05), (x, w, sh), (x, -w, sh), (x - .05 * f, -w * .72, -.05)]
    F = [(5 * i + a, 5 * i + b, 5 * i + 5 + b, 5 * i + 5 + a) for i in range(n - 1) for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))] + [(0, 1, 2, 3, 4)]
    K.mesh("sp", P, F, m, E, smooth=False)
    if kind == "navy":
        for x, z, a, b, c in ((-.1, .50, .55, .24, .15), (.05, .74, .34, .20, .12), (-.85, .46, .30, .22, .08)):
            K.prim("cube", "sp", m, E, loc=(x, 0, z), scale=(a, b, c), size=2, bevel=.02)
        for y in (-1, 1):
            K.prim("cube", "sp", INK(), E, loc=(.12, y * .20, .78), scale=(.26, .006, .035), size=2)
        K.prim("cube", "sp", INK(), E, loc=(.39, 0, .78), scale=(.006, .17, .035), size=2)
        K.tube("sp", [(-.15, 0, .8), (-.18, 0, 1.45)], .022, m, E)
        K.tube("sp", [(-.18, -.20, 1.22), (-.18, .20, 1.22)], .012, m, E)
        K.prim("uv_sphere", "sp", IVOR(), E, loc=(-.18, 0, 1.48), radius=.055, segments=20, ring_count=14)
        K.prim("cylinder", "sp", m, E, loc=(.95, 0, .50), radius=.09, depth=.10, vertices=24)
        K.tube("sp", [(.95, 0, .54), (1.25, 0, .60)], .018, m, E)
    else:
        for j, (z, a) in enumerate(((.48, 1.05), (.66, .92), (.84, .72))):
            K.prim("cube", "sp", m, E, loc=(-.18 - .05 * j, 0, z), scale=(a, .26 - .03 * j, .085), size=2, bevel=.02)
            for i in range(int(a * 12)):
                for y in (-1, 1):
                    K.prim("cube", "sp", AMB(1.4), E, loc=(-.18 - .05 * j - a + .10 + .165 * i, y * (.262 - .03 * j), z + .01), scale=(.045, .004, .035), size=2)
        K.prim("cylinder", "sp", SAFF(), E, loc=(-.55, 0, 1.02), rot=(0, -.15, 0), radius=.10, depth=.28, vertices=30, bevel=.01)
    return E


def swot(loc=(0, 0, 0), s=1., rot=0.):
    """The satellite with two eyes on a long arm (x axis); looks down (-z)."""
    E = K.empty("swt", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    g = mat("o_foil0", (.88, .74, .46), .22, bump=.5, bscale=6, coat=.6)
    K.prim("cube", "sw", g, E, scale=(.20, .20, .34), size=2, bevel=.02)
    for x in (-1, 1):
        K.tube("sw", [(x * .2, 0, -.18), (x * 1.55, 0, -.18)], .020, IRON(), E)
        for i in range(8):
            K.tube("sw", [(x * (.25 + .16 * i), 0, -.18), (x * (.33 + .16 * i), 0, -.10), (x * (.41 + .16 * i), 0, -.18)], .008, IRON(), E)
        K.prim("cube", "sw", IVOR(), E, loc=(x * 1.62, 0, -.26), rot=(0, x * .25, 0), scale=(.05, .42, .16), size=2, bevel=.012)
        for j in range(3):
            K.prim("cube", "sw", mat("n_pan", (.010, .085, .060), .25, coat=.9), E, loc=(0, x * (.55 + .62 * j), .22), rot=(.0, .35, 0), scale=(.26, .285, .010), size=2, bevel=.004)
            for i in range(4):
                K.prim("cube", "sw", BRASS(), E, loc=(-.18 + .12 * i, x * (.55 + .62 * j), .235 - (-.18 + .12 * i) * .36), rot=(0, .35, 0), scale=(.003, .28, .002), size=2)
    K.prim("uv_sphere", "sw", IVOR(), E, loc=(0, 0, -.40), scale=(.13, .13, .05), segments=30, ring_count=18)
    ey = Z5.eyes(E, .062, .085, -.225, .06)
    return E, ey


class Stage:
    """The fjord as a cut model: a slab of rock with a trough, water that rocks across it. w = half width of the model; set(t, tilt)."""

    def __init__(self, loc=(0, 0, 0), s=1., deep=.62, L=1.1, bend=False):
        E = self.E = K.empty("stg", loc)
        E.scale = (s,) * 3
        self.n, self.m = 60, 40
        prof = lambda x: deep * (1 - min(1, abs(x) / .80) ** 3.2)
        P, F, n = [], [], 90
        for y in (-L, L):
            for i in range(n):
                x = -1.35 + 2.7 * i / (n - 1)
                top = -prof(x) if abs(x) < .80 else min(1.05, (abs(x) - .80) * 2.3) + .05 * math.sin(17 * x)
                P += [(x, y, top), (x, y, -1.0)]
        for i in range(n - 1):
            a, b = 2 * i, 2 * n + 2 * i
            F += [(a, a + 1, a + 3, a + 2), (b, b + 2, b + 3, b + 1), (a, a + 2, b + 2, b)]
        K.mesh("st", P, F, SLATE(), E)
        self.S = K.mesh("sw", [(0, 0, 0)] * (self.n * self.m), [(j * self.n + i, j * self.n + i + 1, (j + 1) * self.n + i + 1, (j + 1) * self.n + i) for j in range(self.m - 1) for i in range(self.n - 1)], WATER(), E)
        self.Fr = K.mesh("sf", [(0, 0, 0)] * (2 * self.n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(self.n - 1)], K.pbr("n_wf", (.020, .24, .165), .08, coat=1.), E)
        self.p, self.L = prof, L

    def set(self, t, tilt=.14, lev=-.10):
        x, y = np.linspace(-.88, .88, self.n), np.linspace(-self.L * .995, self.L, self.m)
        z = lev + tilt * np.sin(x / .80 * PI / 2) + .006 * np.sin(20 * x + 3 * t)
        A.put(self.S, np.stack([np.tile(x, (self.m, 1)), np.tile(y[:, None], (1, self.n)), np.tile(z, (self.m, 1))], -1).reshape(-1, 3))
        bot = np.array([-self.p(a) if abs(a) < .80 else a * 0 + z_ for a, z_ in zip(x, z)])
        A.put(self.Fr, np.stack([np.repeat(x, 2), np.full(2 * self.n, -self.L * 1.002), np.stack([z, np.minimum(bot, z)], 1).ravel()], -1))


def doorglobe(loc=(0, 0, 0), r=1., seed=2, n=34):
    """The Earth as the house: doors, lit round windows, chimneys and copper pipes all over it."""
    import f2504_witness as f4
    G = f4.globe((0, 0, 0), r)
    E = K.empty("dgl", loc)
    G = getattr(G, "E", G)
    G.parent = E
    q = random.Random(seed)
    for i in range(n):
        z = 1 - 2 * (i + .5) / n
        a = i * 2.39996 + .3
        d = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z))
        e = K.empty("dge", d * r, E)
        e.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        e.scale = (r,) * 3
        if i % 3 == 0:
            K.prim("cube", "dg", WOOD(1), e, loc=(0, 0, .005), scale=(.050, .085, .016), size=2, bevel=.004)
            K.prim("cube", "dg", (RUST, EMER, SAFF, OLIV)[i // 3 % 4](), e, loc=(0, 0, .018), scale=(.036, .070, .010), size=2, bevel=.003)
            K.prim("uv_sphere", "dg", GOLD(), e, loc=(.022, 0, .032), radius=.007, segments=12, ring_count=8)
        elif i % 3 == 1:
            K.prim("torus", "dg", WOOD(1), e, loc=(0, 0, .012), major_radius=.050, minor_radius=.010, major_segments=40)
            K.prim("cylinder", "dg", AMB(1.3), e, loc=(0, 0, .010), radius=.046, depth=.012, vertices=40)
        else:
            K.prim("cube", "dg", RUST(), e, loc=(0, 0, .05), scale=(.024, .024, .06), size=2, bevel=.004)
            K.prim("cube", "dg", IVOR(), e, loc=(0, 0, .11), scale=(.030, .030, .008), size=2, bevel=.003)
    return E


def books(loc=(0, 0, 0), s=1., n=5, seed=4):
    """Mountains as giant books in a row that lean on the last one, a book of ice. set(melt, fall): melt 0..1 thins the ice book; fall 0..1 tips them over (to +x)."""
    E = K.empty("bks", loc)
    E.scale = (s,) * 3
    cs = ((.30, .17, .065), (.17, .15, .075), (.42, .235, .085), (.24, .11, .040), (.13, .16, .095))
    B, x = [], -1.55
    for i in range(n):
        h, w = 1.35 + .30 * math.sin(2.3 * i + 1) + .35 * (i == n - 2), .17 + .03 * (i % 2)
        e = K.empty("bkm", (x + w, 0, 0), E)
        m = K.pbr("n_bo%d" % i, cs[i % 5], .8, bump=1.2, bscale=5)
        K.prim("cube", "bk", m, e, loc=(-w / 2, 0, h / 2), scale=(w / 2, .52, h / 2), size=2, bevel=.018)
        K.prim("cube", "bk", PAPR(), e, loc=(-w / 2, -.02, h / 2 + .012), scale=(w / 2 - .022, .49, h / 2 - .02), size=2)
        for z in (.18, .80):
            K.prim("cube", "bk", BRASS(), e, loc=(-w / 2, -.005, h * z), scale=(w / 2 + .004, .523, .014), size=2)
        K.mesh("bk", [(-w * .85, -.527, h * .42), (-w * .5, -.527, h * .62), (-w * .15, -.527, h * .42)], [(0, 1, 2)], SNOW(), e, smooth=False)      # a small mountain on the spine
        B.append((e, w, h))
        x += w + .012
    I_ = K.empty("bki", (x + .02, 0, 0), E)
    K.prim("cube", "bk", ICE(), I_, loc=(.21, 0, .52), scale=(.21, .54, .52), size=2, bevel=.05)
    K.prim("cube", "bk", BRASS(), E, loc=(-1.72, 0, .45), scale=(.02, .5, .45), size=2, bevel=.01)

    def f(melt=0., fall=0., t=0.):
        I_.scale = (1 - .86 * melt, 1, 1 - .45 * melt)
        for i, (e, w, h) in enumerate(B):
            e.rotation_euler.y = .09 + .05 * melt + ease(max(0, min(1, fall * 1.8 - .20 * (len(B) - 1 - i)))) * (1.40 - .10 * (len(B) - 1 - i))
    return f


class Wader:
    """The traveller of the next film: a bar-tailed godwit, long bill a little turned up, long legs, a small leather case and a pilot's scarf. set(t, look, nod, step)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., case=True):
        E = self.E = K.empty("wad", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m, d = K.pbr("n_wa", (.46, .24, .095), .85, bump=.9, bscale=26, col2=(.22, .115, .045), cscale=14), K.pbr("n_wb", (.17, .095, .045), .85, bump=.9, bscale=30)
        B = self.B = K.empty("wdb", (0, 0, .46), E)
        K.prim("ico_sphere", "wd", m, B, scale=(.145, .235, .150), subdivisions=5)
        for x in (-1, 1):
            K.prim("ico_sphere", "wd", d, B, loc=(x * .125, .06, .02), rot=(-.25, 0, x * .10), scale=(.035, .235, .095), subdivisions=5)
            K.tube("wd", [(x * .06, .02, .36), (x * .06, .06, .20), (x * .06, .0, .015)], .012, INK(), E)
            for a in (-.5, 0, .5):
                K.tube("wd", [(x * .06, .0, .012), (x * .06 + .07 * math.sin(a), -.08 * math.cos(a), .006)], .008, INK(), E)
        for k in (-1, 0, 1):
            K.prim("cube", "wd", IVOR() if k else d, B, loc=(.03 * k, .27, .0), rot=(.2, 0, -.15 * k), scale=(.028, .09, .006), size=2, bevel=.004)
        K.tube("wd", [(0, -.15, .06), (0, -.22, .17), (0, -.21, .28)], .065, m, B, [1.2, .85, .75])
        H = self.H = K.empty("wdh", (0, -.215, .315), B)
        K.prim("ico_sphere", "wd", m, H, scale=(.078, .092, .076), subdivisions=5)
        K.tube("wd", [(0, -.07, -.008), (0, -.20, -.020), (0, -.33, -.008), (0, -.42, .018)], .017, K.pbr("n_wbi", (.62, .25, .06), .4, coat=.5), H, [1.1, .85, .6, .3])
        self.eyes = Z5.eyes(H, .026, .044, -.052, .024)
        K.prim("torus", "wd", SAFF(), B, loc=(0, -.195, .14), rot=(.55, 0, 0), major_radius=.066, minor_radius=.022, major_segments=40)
        K.tube("wd", [(.05, -.20, .13), (.13, -.12, .11), (.20, .0, .14), (.27, .10, .11)], .024, SAFF(), B, [1, 1.1, 1.1, .9])
        if case:
            c = O.case(.42, (.30, .11, .030))
            c.parent, c.location = E, (.30, -.02, 0)
            self.case = c

    def set(self, t, look=(0, 0), nod=0., yaw=0., hop=0., blink=9.):
        self.B.location.z = .46 + .04 * abs(math.sin(8 * t)) * hop + .006 * math.sin(2.4 * t)
        self.H.rotation_euler = (nod + .05 * math.sin(2 * t), 0, yaw)
        Z5.look(self.eyes, look[0], look[1], .026, blink, .3)


def safe(loc=(0, 0, 0), s=1., rot=0.):
    """A steel safe facing -y; returns set(k, dial): k = door open."""
    E = K.empty("saf", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    m = mat("n_saf2", (.050, .125, .080), .35, coat=.6, bump=.2, bscale=20)
    for p, c in (((-.50, .4, .55), (.05, .4, .55)), ((.50, .4, .55), (.05, .4, .55)), ((0, .4, .05), (.55, .4, .05)), ((0, .4, 1.05), (.55, .4, .05)), ((0, .78, .55), (.55, .03, .55))):
        K.prim("cube", "sa", m, E, loc=p, scale=c, size=2, bevel=.012)
    D = K.empty("sad", (-.50, .0, .55), E)
    K.prim("cube", "sa", m, D, loc=(.50, -.03, 0), scale=(.50, .05, .50), size=2, bevel=.02)
    for z in (-.4, .4):
        K.prim("cylinder", "sa", BRASS(), D, loc=(0, -.05, z), radius=.03, depth=.16, vertices=24)
    DI = K.empty("sdi", (.50, -.10, .12), D)
    K.prim("cylinder", "sa", BRASS(), DI, rot=(PI / 2, 0, 0), radius=.13, depth=.05, vertices=60, bevel=.008)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cube", "sa", INK(), DI, loc=(.105 * math.sin(a), -.028, .105 * math.cos(a)), rot=(0, a, 0), scale=(.005, .003, .014), size=2)
    WH = K.empty("swh", (.50, -.12, -.20), D)
    K.prim("torus", "sa", BRASS(), WH, rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.014, major_segments=50)
    for a in range(3):
        c, s_ = .12 * math.cos(a * PI / 3), .12 * math.sin(a * PI / 3)
        K.tube("sa", [(-c, 0, -s_), (c, 0, s_)], .010, BRASS(), WH)

    def f(k=0., dial=0.):
        DI.rotation_euler.y, WH.rotation_euler.y, D.rotation_euler.z = dial, 3 * k, -1.9 * k
    return f


def chart(loc=(0, 0, 0), s=1., rot=(0, 0, 0), roll=0.):
    """The map of the bottom: ivory sheet, depth lines of a bent fjord, no words. Faces +z before rot."""
    E = K.empty("cht", loc)
    E.rotation_euler, E.scale = rot, (s,) * 3
    n = 40
    f = lambda u: .02 * math.sin(6 * u) + .03 * u * u
    P = [(x, y, f(x)) for y in (-.42, .42) for x in np.linspace(-.62, .62, n)]
    K.mesh("ch", P, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], PAPR(), E).modifiers.new("s", "SOLIDIFY").thickness = .004
    for j in range(7):
        w = .035 + .042 * j
        m = (RUST(), INK(), EMER())[(j % 3)]
        for q in (-1, 1):
            L_ = []
            for u in np.linspace(-1, 1, 50):
                x = .56 * u
                y = .16 * math.tanh(3.2 * u) + q * w * (1 + .35 * math.sin(5 * u + j))
                if abs(y) < .39:
                    L_.append((x, y, f(x) + .008))
            if len(L_) > 3:
                K.tube("ch", L_, .0035, m, E)
    return E


class Computer:
    """An old stout computer with a round green screen, a face made of a wave. set(t, y): y = array of the curve (100 points, -1..1)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("cmp", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m = mat("n_cm", (.62, .50, .28), .5, coat=.3, bump=.15, bscale=20)
        K.prim("cube", "cm", m, E, loc=(0, 0, .52), scale=(.50, .34, .42), size=2, bevel=.07)
        K.prim("cube", "cm", m, E, loc=(0, -.06, .06), scale=(.56, .44, .06), size=2, bevel=.03)
        K.prim("cube", "cm", K.pbr("n_cs", (.004, .045, .025), .15, coat=1., emit=(.004, .06, .03), es=.6), E, loc=(0, -.335, .56), scale=(.37, .02, .27), size=2, bevel=.05)
        self.c = K.mesh("cm", [(0, 0, 0)] * 200, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(99)], K.pbr("n_cl", (.6, 1, .3), .4, emit=(.52, 1, .16), es=2.6), E)
        for i in range(5):
            for j in range(3):
                K.prim("cube", "cm", IVOR(), E, loc=(-.26 + .13 * i, -.44 + .055 * j, .13), scale=(.050, .020, .012), size=2, bevel=.005)
        self.eyes = Z5.eyes(E, .080, .115, -.30, .99)
        self.L = [K.prim("uv_sphere", "cm", AMB(2.5), E, loc=(.40, -.345, .24 + .08 * i), radius=.018, segments=16, ring_count=10) for i in range(3)]

    def set(self, t, y, look=(0, 0), blink=9., wide=0., brow=0.):
        x = np.linspace(-.33, .33, 100)
        z = .56 + .20 * np.asarray(y)
        d = np.gradient(z, x)
        q = .007 * np.sqrt(1 + d * d)
        A.put(self.c, np.column_stack([np.repeat(x, 2), np.full(200, -.362), np.column_stack([z - q, z + q]).ravel()]))
        Z5.look(self.eyes, look[0], look[1], .080, blink, wide)
        for i, o in enumerate(self.L):
            o.scale = (.5 + .5 * (math.sin(5 * t + 2 * i) > 0),) * 3


# ---------------------------------------------------------------- the real Earth
_LAND = None


def land(lon, lat):
    """True on land (Natural Earth 1:50m, public domain), degrees."""
    global _LAND
    if _LAND is None:
        import os
        d = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "land26.npz"))
        n = tuple(d["shape"])
        _LAND = np.unpackbits(d["m"])[: n[0] * n[1]].reshape(n)
    h, w = _LAND.shape
    return bool(_LAND[min(h - 1, int((90 - lat) / 180 * h)), int((lon + 180) / 360 * w) % w])


def unit(lon, lat):
    """Point on the unit globe: north = +z, longitude 0 = -y, east = +x."""
    a, b = math.radians(lon), math.radians(lat)
    return Vector((math.cos(b) * math.sin(a), -math.cos(b) * math.cos(a), math.sin(b)))


def earth(loc=(0, 0, 0), r=1., seg_=420, air=(.25, .85, .45), clouds=.0):
    """The Earth with its true coasts (img/earth26.jpg from Natural Earth 1:50m): ochre and olive land, white ice, bottle green sea. Returns an empty: turn it with aim()."""
    import os
    E = K.empty("ear", loc)
    E.scale = (r,) * 3
    m = bpy.data.materials.new("n_ear")
    m.use_nodes = True
    nt = m.node_tree
    b, N, L_ = nt.nodes["Principled BSDF"], nt.nodes.new, nt.links.new
    co, tx = N("ShaderNodeTexCoord"), N("ShaderNodeTexEnvironment")
    tx.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "earth26.jpg"), check_existing=True)
    L_(co.outputs["Object"], tx.inputs[0])
    L_(tx.outputs[0], b.inputs["Base Color"])
    L_(tx.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value, b.inputs["Roughness"].default_value = .05, .55
    K.prim("uv_sphere", "ear", m, E, segments=200, ring_count=100)
    if air:
        g = R.ball((0, 0, 0), 1., lambda c: (0, 0, 0, 0), (0, 0, 0), .5, 12, "ear_a", air=air)
        g.parent = E
        for o in O.under(g):
            if o.type == "MESH" and "air" not in o.material_slots[0].material.name:
                o.hide_render, o.scale = True, (.01,) * 3
    return E


def aim(E, lon, lat, to=(0, -1, 0), roll=0.):
    """Turn the globe so that the place looks along `to` (world), north up."""
    a, t = unit(lon, lat), Vector(to).normalized()
    n = Vector((0, 0, 1))
    def frame(d):
        x = n.cross(d)
        x = x.normalized() if x.length > 1e-4 else Vector((1, 0, 0))
        return Matrix((x, d.cross(x), d)).transposed()
    m = frame(t) @ Matrix.Rotation(roll, 3, "Z") @ frame(a).transposed()
    E.rotation_euler = m.to_euler()


# ---------------------------------------------------------------- the sixty-eight
CLOTH = ((.46, .115, .022), (.115, .165, .045), (.62, .33, .045), (.020, .19, .13), (.30, .155, .060), (.070, .16, .10), (.70, .52, .24), (.22, .070, .025))


def folk(i, loc=(0, 0, 0), rot=0., s=1.):
    """One of the sixty-eight: the three astronomers of O in ever new jackets."""
    F = O.scholar(i % 3 + 1, loc, rot, s)
    m = F.cl.copy()
    c = CLOTH[(i * 3 + i // 3) % 8]
    for nd in m.node_tree.nodes:
        if nd.type == "VALTORGB":
            nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*[.7 * v for v in c], 1)
    p = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    if not p.is_linked:
        p.default_value = (*c, 1)
    for o in O.under(F.R):
        if o.type == "MESH" and any(sl.material == F.cl for sl in o.material_slots):
            o.data = o.data.copy() if o.data.users > 1 else o.data
            for sl in o.material_slots:
                if sl.material == F.cl:
                    sl.material = m
    return F


# ---------------------------------------------------------------- the lamps of the sky are never seen themselves
_air0 = A.air


def _air(*a, **k):
    old = set(bpy.data.objects)
    r = _air0(*a, **k)
    for o in set(bpy.data.objects) - old:
        if o.type == "LIGHT" and o.data.type == "AREA":
            o.visible_camera = False
    return r


A.air = _air
