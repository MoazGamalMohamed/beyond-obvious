"""The kit of film 29 «قدر تغلي بلا نار»: a copper pot that needs no fire, a round green fridge, an inspector's coat, a chef's hat, raisin cakes (uranium), a big brass balance,
Sir Alga, a lens of ore that lights itself, sparks, stone ovens, plates and a clay guard.

Everything faces -y; a figure's (0, 0, 0) is the floor under it."""
import math
import random

try:
    import bpy
    import taiga as A
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import villa as V
    from club import bu, zi                                         # noqa: F401  (scenes take them from here)
    mat = G.mat
    from mathutils import Vector
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
seg, ease, lerp = (lambda t, a, b: max(0., min(1., (t - a) / (b - a) if b != a else float(t >= a)))), (lambda u: u * u * (3 - 2 * u)), (lambda a, b, u: a + (b - a) * u)
AMB, JADE = (1, .42, .05), (.34, .86, .56)


def ES(m, k):
    """Emission strength of a kit material."""
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = k


def COPPER():
    return K.pbr("o_cop", (.62, .22, .06), .18, .85, coat=.4, bump=.12, bscale=18)


def grid(n, m):
    """Faces of an m x n sheet of points, row by row."""
    return [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]


# ---------------------------------------------------------------- the two
def burghi(role="sleuth"):
    """sleuth = a felt hat and a coat collar; chef = a tall ivory hat and a neckerchief; plain = only a bow tie."""
    b = P.burghi(cap=False, pillow=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if role == "sleuth":
        f = K.pbr("o_flt", (.34, .20, .075), .9, bump=.35, bscale=60)
        V.lathe("oht", [(.0, .24), (.10, .255), (.20, .235), (.245, .10), (.262, .0), (.40, -.035), (.43, -.02), (.43, -.008), (.40, -.02), (.25, .018), (.22, .06), (0, .08)], f, H, n=80).location = (0, .02, .27)
        V.lathe("oht", [(.262, .005), (.272, .01), (.263, .065), (.252, .065)], mat("o_bnd", (.030, .19, .12), .6), H, n=80).location = (0, .02, .27)
        for o in [o for o in bpy.data.objects if o.name.startswith("oht")]:
            o.location, o.rotation_euler.x = (0, .045, .325), -.20
        for s in (-1, 1):
            K.mesh("ocl", [(s * .03, -.285, .22), (s * .26, -.18, .44), (s * .33, .02, .47), (s * .34, .02, .30), (s * .22, -.255, .20)], [(0, 1, 2, 3, 4)], f, B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .018
    elif role == "chef":
        iv = K.pbr("o_chf", (.84, .76, .58), .85, bump=.15, bscale=30, sss=.1)
        V.lathe("och", [(.25, 0), (.262, .01), (.262, .15), (.25, .16), (0, .16)], iv, H, n=80).location = (0, .02, .24)
        for i in range(9):
            a = 2 * PI * i / 9
            K.prim("ico_sphere", "och", iv, H, loc=(.155 * math.cos(a), .02 + .155 * math.sin(a), .46 + .015 * (i % 2)), scale=(.125, .125, .13), subdivisions=4)
        K.prim("ico_sphere", "och", iv, H, loc=(0, .02, .52), scale=(.17, .17, .12), subdivisions=4)
        for s in (-1, 1):
            K.mesh("ock", [(0, -.29, .37), (s * .16, -.27, .44), (s * .13, -.30, .29)], [(0, 1, 2)], G.SAFF(), B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .015
    else:
        import frost as X
        X.tie(B, (0, -.265, .40), 1.25, G.SAFF())
    return b


ziad = P.ziad if "P" in globals() else None


def hd(q, k):
    """A hand for Folk.pose: q = 1 (a) or -1 (b), k = 0 hangs down .. 1 in front of the chest .. 2 over the head."""
    return (q * (.36 + .05 * k), -.08 - .28 * min(1, k), .43 + .30 * k)


def glass_(par=None, s=1.):
    """The inspector's magnifier: a brass ring, a green handle. The glass is at (0, 0, 0)."""
    E = K.empty("omg", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("torus", "omg", O.BRASS(), E, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.014, major_segments=80, minor_segments=14)
    K.prim("cylinder", "omg", K.pbr("o_gls", (.75, .95, .82), .03, coat=1., alpha=.16), E, rot=(PI / 2, 0, 0), radius=.145, depth=.008, vertices=80)
    K.tube("omg", [(0, 0, -.16), (0, 0, -.40)], .020, mat("o_hnd", (.02, .17, .11), .3, coat=.8), E, [1, 1.25])
    return E


# ---------------------------------------------------------------- pot, stove, fridge
class Pot:
    """The copper pot. E carries it (bottom at z = 0). set(t, k) boils it: k 0 still ... 1 the lid dances."""

    def __init__(self, loc=(0, 0, 0), s=1., lid=True, soup=(.95, .46, .05), seed=1):
        E = self.E = K.empty("opt", loc)
        E.scale = (s,) * 3
        V.lathe("pot", [(0, 0), (.27, 0), (.30, .03), (.31, .30), (.33, .32), (.33, .335), (.30, .33), (.285, .05), (0, .02)], COPPER(), E, n=90)
        for q in (-1, 1):
            K.tube("pot", [(q * .30, -.06, .24), (q * .42, -.06, .27), (q * .42, .06, .27), (q * .30, .06, .24)], .018, O.BRASS(), E)
        self.L = K.empty("lid", (0, 0, .335), E)
        if lid:
            V.lathe("ld", [(.325, 0), (.325, .012), (.20, .055), (.05, .075), (.03, .10), (.05, .13), (0, .14)], COPPER(), self.L, n=80)
        n = 60
        self.a, self.r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 30))
        self.o = K.mesh("sou", np.zeros((n * 30, 3)), grid(n, 30), K.pbr("o_sou%d" % seed, soup, .10, coat=1., emit=soup, es=.4, sss=.3), E)
        self.q, self.p = np.random.default_rng(seed).random((60, 4)), np.random.default_rng(seed + 50).random((300, 4))
        self.B, self.S = W.Dots(60, (1, .60, .14), 1.2, "sob%d" % seed, E), W.Dots(300, (.82, .74, .52), .22, "sos%d" % seed, E)

    def set(self, t, k=1., steam=None):
        a, r, q, p = self.a, self.r, self.q, self.p
        steam = k if steam is None else steam
        A.put(self.o, np.stack([.285 * r * np.cos(a), .285 * r * np.sin(a), .26 + .012 * k * np.sin(26 * r * np.cos(a) + 9 * t) * np.sin(22 * r * np.sin(a) - 7 * t)], -1).reshape(-1, 3))
        g = (q[:, 0] + 1.7 * t) % 1
        rr = .26 * np.sqrt(q[:, 1])
        self.B.set(np.column_stack([rr * np.cos(9 * q[:, 2]), rr * np.sin(9 * q[:, 2]), .255 + .025 * g]), .042 * k * np.sin(PI * g) * (.4 + q[:, 3]))
        s = (p[:, 0] + .55 * t) % 1
        an = 2 * PI * p[:, 1]
        self.S.set(np.column_stack([(.31 + .10 * s) * np.cos(an) + .05 * np.sin(5 * s + 7 * p[:, 2]), (.31 + .1 * s) * np.sin(an), .35 + .75 * s]), .017 * steam * np.sin(PI * s) * (.4 + p[:, 3]))
        self.L.location.z = .335 + .035 * k * abs(math.sin(17 * t)) * (.6 + .4 * math.sin(5 * t))
        self.L.rotation_euler = (.09 * k * abs(math.sin(17 * t + 1)), .09 * k * math.sin(15 * t), .1 * t * k)


def stove(loc=(0, 1.75, 0)):
    """The iron stove, top at z = .885, three ivory knobs (empties, turn round y). Returns the knobs."""
    E = K.empty("ost", loc)
    ir = K.pbr("o_irn", (.030, .038, .030), .45, .4, coat=.4, bump=.3, bscale=12)
    K.prim("cube", "stv", ir, E, loc=(0, 0, .42), scale=(.75, .42, .42), size=2, bevel=.03)
    K.prim("cube", "stv", ir, E, loc=(0, -.03, .86), scale=(.80, .47, .025), size=2, bevel=.012)
    K.prim("cube", "stv", O.BRASS(), E, loc=(0, -.475, .80), scale=(.72, .012, .010), size=2)
    K.prim("cube", "stv", mat("o_ovd", (.02, .10, .07), .3, coat=.8), E, loc=(-.18, -.425, .38), scale=(.42, .012, .24), size=2, bevel=.02)
    kn = []
    for i in range(3):
        e = K.empty("knb", (.40 + .14 * i, -.44, .70), E)
        K.prim("cylinder", "kn", O.IVOR(), e, rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=40, bevel=.008)
        K.prim("cube", "kn", P.RUST(), e, loc=(0, -.030, .018), scale=(.006, .005, .022), size=2)
        kn.append(e)
    for r in (.10, .17, .24):
        K.prim("torus", "stv", ir, E, loc=(0, -.03, .89), major_radius=r, minor_radius=.010, major_segments=60)
    return kn


def fridge(loc=(0, 0, 0), rot=0., s=1.):
    """A round shouldered fridge, bottle green, brass handle. Top at z = 1.25 s. Returns (E, door): the door turns round z."""
    E = K.empty("ofr", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    g = mat("o_frg", (.045, .30, .19), .16, coat=1.)
    K.prim("cube", "frg", g, E, loc=(0, .06, .65), scale=(.37, .30, .60), size=2, bevel=.11)
    K.prim("cube", "frg", G.INK(), E, loc=(0, .06, .04), scale=(.30, .24, .05), size=2)
    D = K.empty("ofd", (-.36, -.24, 0), E)
    K.prim("cube", "frg", g, D, loc=(.36, -.045, .67), scale=(.355, .045, .56), size=2, bevel=.05)
    K.tube("frg", [(.63, -.09, .78), (.63, -.16, .80), (.63, -.16, 1.02), (.63, -.09, 1.04)], .018, O.BRASS(), D)
    K.prim("cube", "frg", O.BRASS(), D, loc=(.32, -.095, 1.02), scale=(.12, .006, .022), size=2, bevel=.004)
    return E, D


# ---------------------------------------------------------------- uranium as a cake
def SPONGE():
    return K.pbr("o_spg", (.70, .47, .17), .85, bump=.9, bscale=30, col2=(.55, .33, .10), cscale=9, sss=.15)


class Cake:
    """A round cake with raisins. E carries it (bottom z = 0). glow(k) lets the raisins shine; show(n) leaves n raisins."""

    def __init__(self, r=.34, h=.17, n=40, loc=(0, 0, 0), par=None, seed=1, cut=0., m=None):
        E = self.E = K.empty("okk", loc, par)
        q = random.Random(seed)
        N, prof = 90, [(0, 0), (.97, 0), (1, .08), (1, .86), (.95, 1), (.6, 1.05), (0, 1.07)]
        c0, c1 = cut / 2, 2 * PI - cut / 2
        V_ = [(r * a * math.cos(c0 + (c1 - c0) * i / (N - 1)), r * a * math.sin(c0 + (c1 - c0) * i / (N - 1)), h * z) for a, z in prof for i in range(N)]
        F = grid(N, len(prof))
        if cut:
            k = len(V_)
            for a in (c0, c1):
                V_ += [(r * p * math.cos(a), r * p * math.sin(a), h * z) for p, z in prof]
            F += [tuple(range(k, k + 7)), tuple(range(k + 7, k + 14))]
        K.mesh("ckm", V_, F, m or SPONGE(), E, smooth=False)
        self.m = K.pbr("o_rsn%d" % seed, (.40, .11, .015), .35, coat=.8, emit=AMB, es=0.)
        self.R = []
        for i in range(n):
            a = q.uniform(c0 + .1, c1 - .1)
            if i % 2:
                p = (r * 1.0 * math.cos(a), r * 1.0 * math.sin(a), h * q.uniform(.15, .8))
            else:
                p_ = r * .9 * math.sqrt(q.random())
                p = (p_ * math.cos(a), p_ * math.sin(a), h * 1.05)
            self.R.append(K.prim("ico_sphere", "rsn", self.m, E, loc=p, scale=(.024, .017, .016), rot=(0, 0, q.uniform(0, 3)), subdivisions=3))

    def glow(self, k):
        ES(self.m, k)

    def show(self, n):
        for i, o in enumerate(self.R):
            o.scale = (.024, .017, .016) if i < n else (.0001,) * 3


def raisin(par=None, s=1., loc=(0, 0, 0), seed=0):
    """One raisin with small worried eyes. Returns (E, m) for glow."""
    E = K.empty("ors", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("o_rb%d" % seed, (.42, .12, .015), .35, coat=.8, bump=1.6, bscale=9, emit=AMB, es=.0)
    K.prim("ico_sphere", "rsb", m, E, scale=(.17, .15, .13), subdivisions=5)
    for q in (-1, 1):
        K.prim("uv_sphere", "rsb", O.IVOR(), E, loc=(q * .055, -.125, .035), radius=.038, segments=30, ring_count=20)
        K.prim("uv_sphere", "rsb", G.INK(), E, loc=(q * .052, -.157, .032), radius=.017, segments=20, ring_count=14)
    return E, m


class Sparks:
    """Neutrons: small jade lights with short tails. set(P, D, k): places, directions, size."""

    def __init__(self, n, r=.022, col=(.14, 1, .40), es=2.4, seed=1):
        self.n, self.r = n, r
        self.A, self.T = W.Dots(n, col, es, "osp%d" % seed), W.Dots(n * 4, col, es * .4, "ost%d" % seed)

    def set(self, X_, D_, k=1.):
        X_, D_ = np.asarray(X_, float).reshape(-1, 3), np.asarray(D_, float).reshape(-1, 3)
        k = np.broadcast_to(np.asarray(k, float), (self.n,))
        self.A.set(X_, self.r * k)
        self.T.set(np.concatenate([X_ - D_ * (.045 * (j + 1)) for j in range(4)]), np.concatenate([self.r * k * (.62 - .13 * j) for j in range(4)]))


# ---------------------------------------------------------------- the balance
class Balance:
    """A big brass balance. set(a): the beam's tilt (+ = the right pan sinks). A and B carry what lies on the pans."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("obl", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        br = O.BRASS()
        V.lathe("blb", [(0, 0), (.30, 0), (.31, .03), (.20, .07), (.06, .10), (.035, .20), (.035, .95), (.06, .99), (.05, 1.04), (0, 1.08)], br, E, n=80)
        self.M = K.empty("bbm", (0, -.045, .98), E)
        K.tube("blb", [(-.52, 0, .02), (-.26, 0, .055), (0, 0, .03), (.26, 0, .055), (.52, 0, .02)], .022, br, self.M, [.7, 1, 1.5, 1, .7])
        K.tube("blb", [(0, -.03, .02), (0, -.03, -.30)], .008, P.RUST(), self.M, [1.4, .3])
        self.A, self.B = K.empty("bpa", (-.52, -.045, 1.0), E), K.empty("bpb", (.52, -.045, 1.0), E)
        for p in (self.A, self.B):
            V.lathe("blp", [(0, -.62), (.15, -.61), (.24, -.57), (.25, -.565), (.15, -.60), (0, -.605)], br, p, n=70)
            for j in range(3):
                a = 2 * PI * j / 3 + .5
                K.tube("blp", [(0, 0, 0), (.235 * math.cos(a), .235 * math.sin(a), -.57)], .0045, br, p)

    def set(self, a):
        self.M.rotation_euler.y = a
        self.A.location = (-.52 * math.cos(a) + .02 * math.sin(a), -.045, .98 + .02 * math.cos(a) + .52 * math.sin(a))
        self.B.location = (.52 * math.cos(a) + .02 * math.sin(a), -.045, .98 + .02 * math.cos(a) - .52 * math.sin(a))


# ---------------------------------------------------------------- Sir Alga
class Alga:
    """The greatest personality of his age: a soft green blob with a small bowler, a monocle and very good manners. set(t, x, y, z, rz, bow, wide, talk, hat, blink)."""

    def __init__(self, s=1., seed=1, hat=True, monocle=True):
        E = self.E = K.empty("oal", (0, 0, 0))
        E.scale = (s,) * 3
        self.s = s
        B = self.B = K.empty("alb", (0, 0, 0), E)
        m = K.pbr("o_alg", (.055, .30, .070), .30, coat=.7, sss=.5, bump=.8, bscale=7, col2=(.16, .46, .06), cscale=3)
        K.prim("ico_sphere", "alg", m, B, loc=(0, 0, .17), scale=(.23, .20, .19), subdivisions=5)
        q = random.Random(seed)
        self.F = []
        for i in range(26):
            a, z = q.uniform(0, 2 * PI), q.uniform(.05, .28)
            r = .21 * math.sqrt(max(.1, 1 - ((z - .17) / .20) ** 2))
            if math.sin(a) < -.55 and z > .10:
                continue
            f = K.empty("alf", (r * math.cos(a), r * .87 * math.sin(a), z), B)
            f.rotation_euler = (0, q.uniform(.7, 1.3), a)
            K.tube("alg", [(0, 0, 0), (.02, 0, .06), (.0, 0, .13)], .022, m, f, [1, .8, .35])
            self.F.append((f, q.uniform(0, 6), f.rotation_euler.y))
        self.I = []
        for j in (-1, 1):
            K.prim("uv_sphere", "alg", O.IVOR(), B, loc=(j * .075, -.165, .22), radius=.055, segments=36, ring_count=24)
            i = K.empty("ali", (j * .075, -.165, .22), B)
            K.prim("uv_sphere", "alg", G.INK(), i, loc=(0, -.042, 0), radius=.022, segments=24, ring_count=16)
            l = K.prim("uv_sphere", "alg", m, B, loc=(j * .075, -.165, .22), radius=.058, segments=36, ring_count=24)
            self.I.append((i, l))
        self.M = K.prim("uv_sphere", "alg", G.INK(), B, loc=(0, -.193, .115), scale=(.045, .012, .012), segments=30, ring_count=18)
        if monocle:
            K.prim("torus", "alg", O.GOLD(), B, loc=(.075, -.215, .22), rot=(PI / 2, 0, 0), major_radius=.063, minor_radius=.006, major_segments=50)
            K.tube("alg", [(.137, -.212, .21), (.17, -.19, .10), (.16, -.17, .03)], .003, O.GOLD(), B)
        self.H = K.empty("alh", (0, -.02, .345), B)
        if hat:
            V.lathe("alg", [(.0, .12), (.06, .112), (.095, .07), (.10, .0), (.155, .006), (.16, .014), (.10, .012), (0, .012)], G.INK(), self.H, n=60)
            V.lathe("alg", [(.1015, .004), (.104, .03), (.1015, .03)], O.GOLD(), self.H, n=60)

    def set(self, t, x=0., y=0., z=0., rz=0., bow=0., wide=0., talk=0., hat=0., blink=9., look=(0., 0.)):
        w = math.sin(2.1 * t + 3 * x)
        self.E.location, self.E.rotation_euler = (x, y, z), (0, 0, rz)
        k = 1 + .04 * w
        self.B.scale, self.B.rotation_euler = (1 / k, 1 / k, k * (1 - .12 * bow)), (.55 * bow, .05 * math.sin(1.3 * t + x), 0)
        for f, p, r in self.F:
            f.rotation_euler.y = r + .22 * math.sin(2.4 * t + p)
        c = max(0, 1 - abs(blink) / .09)
        for i, l in self.I:
            i.rotation_euler = (-.5 * look[1], 0, .5 * look[0])
            l.location.y, l.location.z = -.165 + .012 * (1 - c), .22 + (.046 + .02 * wide) * (1 - c)
        self.M.scale = (.045 - .012 * talk, .012, .010 + .028 * talk)
        self.H.location, self.H.rotation_euler = (.16 * hat, -.02 - .10 * hat, .345 + .15 * hat), (0, .55 * hat, 0)


# ---------------------------------------------------------------- the reactor in the rock
class Ore:
    """A lens of black ore in the rock, in a plane x-z at depth y, that can light up. set(t, p, water, steam): p 0..1 heat; water 0..1 trickles in; steam 0..1 goes out."""

    def __init__(self, c=(0, 2.72, 1.35), w=1.75, h=.52, seed=1, watt=90, top=3.1):
        n, k = 120, 60
        self.c, self.w, self.h, self.top = c, w, h, top
        self.m = K.pbr("o_ore%d" % seed, (.030, .024, .016), .35, coat=.6, bump=1.3, bscale=6, col2=(1, .36, .03), cscale=5, emit=(1, .30, .02), es=0.)
        a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
        R_ = 1 + .10 * np.sin(3 * a + seed) + .05 * np.sin(7 * a)
        X_, Z_ = w * r * R_ * np.cos(a), h * r * R_ * np.sin(a) + .10 * np.sin(1.8 * r * np.cos(a))
        K.mesh("ore", np.stack([c[0] + X_, c[1] - .22 * np.sqrt(np.clip(1 - r * r, 0, 1)) + .02 * np.sin(17 * X_) * np.sin(15 * Z_), c[2] + Z_], -1).reshape(-1, 3), grid(n, k), self.m, None)
        self.q = np.random.default_rng(seed).random((900, 4))
        self.D, self.S = W.Dots(300, (.45, .85, .62), .5, "owt%d" % seed), W.Dots(600, (.80, .74, .54), .25, "osm%d" % seed)
        self.l, self.watt = K.light("POINT", (c[0], c[1] - .62, c[2]), 0, (1, .46, .08), .5), watt

    def set(self, t, p, water=None, steam=None):
        (cx, cy, cz), q, w = self.c, self.q, self.w
        water, steam = 1 - p if water is None else water, p if steam is None else steam
        ES(self.m, .75 * p)
        self.l.data.energy = self.watt * p
        a = (q[:300, 0] + .35 * t) % 1
        s = np.floor(q[:300, 1] * 7)
        self.D.set(np.column_stack([cx + w * (-.86 + .286 * s) + .10 * np.sin(6 * a + s), cy - .02 - .10 * a, self.top - (self.top - cz - .7 * self.h) * a]), .012 * (.5 + q[:300, 3]) * water)
        b = (q[300:, 0] + .45 * t) % 1
        self.S.set(np.column_stack([cx + w * (-.86 + 1.72 * q[300:, 1]) + .12 * np.sin(5 * b + 9 * q[300:, 2] + t), cy - .32 - .4 * b * q[300:, 3], cz + .7 * self.h + 1.5 * b]), .020 * steam * np.sin(PI * b) * (.4 + q[300:, 3]))


def cycle(t, on=.17, T=3.0):
    """Heat of a reactor that opens for `on` of every T seconds: rises softly, falls at once when the water is gone."""
    u = (t % T) / T
    return math.sin(PI * u / on) ** .7 if u < on else 0.


class Oven:
    """A stone oven with a mouth that glows. heat(k). The lid (iron door) opens with door(k)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., seed=1, watt=16):
        E = self.E = K.empty("oov", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        q = random.Random(seed)
        st = [K.pbr("o_st%d" % i, c, .92, bump=1., bscale=9) for i, c in enumerate(((.33, .22, .11), (.22, .20, .12), (.40, .29, .15), (.17, .16, .10)))]
        for j in range(7):
            z = .075 + .125 * j
            r = .46 * math.cos(max(0, (z - .42) / .60) * 1.35)
            n = max(5, int(2 * PI * r / .19))
            for i in range(n):
                a = 2 * PI * (i + .5 * (j % 2)) / n
                if math.sin(a) < -.62 and z < .56:
                    continue
                K.prim("cube", "ovs", st[q.randrange(4)], E, loc=(r * math.cos(a), r * math.sin(a), z), rot=(0, 0, a), scale=(.075, PI * r / n * .95, .058), size=2, bevel=.022)
        K.prim("uv_sphere", "ovs", K.pbr("o_blk", (.012, .009, .006), .95), E, loc=(0, 0, .30), scale=(.43, .43, .50), segments=40, ring_count=26)
        self.m = K.pbr("o_mth%d" % seed, (.03, .02, .01), .6, emit=(1, .36, .03), es=0., bump=1., bscale=8, col2=(1, .4, .04), cscale=6)
        K.prim("uv_sphere", "ovs", self.m, E, loc=(0, -.13, .20), scale=(.27, .32, .15), segments=40, ring_count=26)
        for i in range(9):
            a = PI * i / 8
            K.prim("cube", "ovs", st[(i + 1) % 4], E, loc=(.33 * math.cos(a), -.40, .20 + .36 * math.sin(a)), rot=(0, -a, 0), scale=(.055, .07, .062), size=2, bevel=.018)
        self.l, self.w = K.light("POINT", (0, -.62, .30), 0, (1, .44, .07), .12), watt
        self.l.parent = E

    def heat(self, k):
        ES(self.m, 1.9 * k)
        self.l.data.energy = self.w * k


def toaster(loc=(0, 0, 0), s=1., rot=0., col=(.60, .18, .035)):
    """A round toaster. Returns (E, slices): slices is an empty that pops up (z 0 in, .2 out)."""
    E = K.empty("ots", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    K.prim("cube", "tst", mat("o_ts%.2f" % col[0], col, .15, coat=1.), E, loc=(0, 0, .14), scale=(.19, .11, .115), size=2, bevel=.05)
    K.prim("cube", "tst", O.BRASS(), E, loc=(0, 0, .02), scale=(.18, .10, .016), size=2, bevel=.008)
    K.prim("cube", "tst", O.BRASS(), E, loc=(.20, 0, .17), scale=(.014, .03, .012), size=2, bevel=.004)
    for y in (-.035, .035):
        K.prim("cube", "tst", G.INK(), E, loc=(0, y, .254), scale=(.13, .014, .004), size=2)
    S = K.empty("tss", (0, 0, 0), E)
    for y in (-.035, .035):
        K.prim("cube", "tst", SPONGE(), S, loc=(0, y, .16), scale=(.115, .011, .09), size=2, bevel=.010)
    return E, S


# ---------------------------------------------------------------- the washing up
def plate(par=None, loc=(0, 0, 0), s=1., m=None, rot=(0, 0, 0)):
    o = V.lathe("opl", [(0, .012), (.11, .012), (.16, .030), (.205, .040), (.21, .045), (.20, .046), (.155, .038), (.105, .020), (0, .020)], m or mat("o_pl0", (.78, .68, .45), .18, coat=1.), par, n=60)
    o.location, o.rotation_euler, o.scale = loc, rot, (s,) * 3
    return o


def platemountain(n=150, c=(0, 3.0), r=1.7, seed=1):
    """Stacks of plates of all heights: highest in the middle. Returns the top plates (they can turn)."""
    q = random.Random(seed)
    ms = [mat("o_pl%d" % i, k, .18, coat=1.) for i, k in enumerate(((.78, .68, .45), (.045, .26, .17), (.62, .33, .07), (.30, .42, .24)))]
    P_, top = [], []
    for i in range(4000):
        a, d = q.uniform(0, 2 * PI), r * math.sqrt(q.random())
        x, y = c[0] + d * math.cos(a), c[1] + .7 * d * math.sin(a)
        if all((x - u) ** 2 + (y - v) ** 2 > .40 ** 2 for u, v in P_):
            P_.append((x, y))
        if len(P_) >= 26:
            break
    for x, y in P_:
        d = math.hypot(x - c[0], (y - c[1]) / .7) / r
        h = max(3, int((1.05 - d) * n / 6 * q.uniform(.7, 1.15)))
        for j in range(h):
            o = plate(None, (x + q.uniform(-.014, .014), y + q.uniform(-.014, .014), .040 * j), 1., ms[(j // 3 + int(9 * x)) % 4], (0, 0, 0))
        top.append(o)
    return top


class Guard:
    """A guard of clay: a round body, a pot for a helmet, a spear, very little salary. set(t, x, y, rz, salute, sleepy)."""

    def __init__(self, s=1.):
        E = self.E = K.empty("ogd", (0, 0, 0))
        E.scale = (s,) * 3
        m = K.pbr("o_cly", (.42, .20, .085), .9, bump=.7, bscale=11, col2=(.33, .15, .06), cscale=3)
        d = K.pbr("o_cl2", (.24, .11, .045), .9, bump=.5, bscale=14)
        V.lathe("gdb", [(0, 0), (.24, 0), (.30, .10), (.31, .34), (.24, .56), (.13, .64), (0, .66)], m, E, n=60)
        for z in (.18, .40):
            K.prim("torus", "gdb", d, E, loc=(0, 0, z), major_radius=.302 - .02 * (z > .3), minor_radius=.014, major_segments=60)
        H = self.H = K.empty("gdh", (0, 0, .64), E)
        K.prim("ico_sphere", "gdb", m, H, loc=(0, 0, .17), scale=(.20, .19, .19), subdivisions=5)
        V.lathe("gdb", [(.225, .0), (.235, .02), (.20, .13), (.10, .20), (.03, .22), (.03, .28), (0, .29)], d, H, n=60).location = (0, .01, .22)
        self.Y = []
        for q in (-1, 1):
            K.prim("uv_sphere", "gdb", O.IVOR(), H, loc=(q * .075, -.155, .17), radius=.045, segments=30, ring_count=20)
            K.prim("uv_sphere", "gdb", G.INK(), H, loc=(q * .072, -.192, .168), radius=.019, segments=20, ring_count=14)
            self.Y.append(K.prim("uv_sphere", "gdb", m, H, loc=(q * .075, -.157, .205), radius=.050, segments=30, ring_count=20))
        K.tube("gdb", [(-.05, -.185, .075), (0, -.195, .068), (.05, -.185, .075)], .009, d, H)
        K.prim("ico_sphere", "gdb", m, H, loc=(0, -.20, .125), scale=(.036, .04, .034), subdivisions=4)
        self.R = []
        for q in (-1, 1):
            a = K.empty("gda", (q * .27, 0, .50), E)
            K.tube("gdb", [(0, 0, 0), (q * .10, -.03, -.13), (q * .09, -.14, -.22)], .055, m, a, [1, .9, 1])
            K.prim("ico_sphere", "gdb", m, a, loc=(q * .09, -.17, -.23), radius=.068, subdivisions=4)
            self.R.append(a)
        s_ = K.empty("gds", (.36, -.17, 0), E)
        K.tube("gdb", [(0, 0, 0), (0, 0, 1.25)], .017, O.WOOD(1), s_)
        V.lathe("gdb", [(0, .20), (.045, .05), (.02, 0), (0, 0)], O.BRASS(), s_, n=30).location = (0, 0, 1.24)

    def set(self, t, x=0., y=0., rz=0., salute=0., sleepy=0.):
        self.E.location, self.E.rotation_euler = (x, y, 0), (0, .02 * math.sin(1.4 * t + x), rz)
        self.H.rotation_euler = (.30 * sleepy + .03 * math.sin(1.9 * t), 0, .10 * math.sin(.9 * t + 2 * x))
        self.R[0].rotation_euler = (-2.35 * salute, .3 * salute, 0)
        for o in self.Y:
            o.location.z = .205 - .030 * sleepy


# ---------------------------------------------------------------- paper and places
def sign(png, w=.6, h=.24, par=None, loc=(0, 0, 0), frame=None, rot=(0, 0, 0)):
    """A painted board (img/png), upright, readable from -y."""
    import radio as D
    E = K.empty("osg", loc, par)
    E.rotation_euler = rot
    K.prim("cube", "osb", frame or O.WOOD(0), E, loc=(0, .018, 0), scale=(w / 2 + .025, .014, h / 2 + .025), size=2, bevel=.008)
    D.picture("osg_" + png, png, w, h, E, loc=(0, -.001, 0))
    return E


def book(loc=(0, 0, 0), s=1., pages=()):
    """An open recipe book standing at a slope; pages = up to two (png, w, h) signs. Returns the leaf that can turn (round z)."""
    E = K.empty("obk", loc)
    E.scale = (s,) * 3
    K.prim("cube", "obk", mat("o_bkc", (.34, .11, .025), .5, coat=.5), E, loc=(0, .035, 0), scale=(.62, .02, .43), size=2, bevel=.015)
    pg = K.pbr("o_pag", (.80, .68, .43), .9, bump=.08, bscale=40)
    for q in (-1, 1):
        n, m = 24, 2
        V_ = [(q * .58 * i / (n - 1), .012 - .055 * math.sin(PI * min(1, i / (n - 1) * 1.15)) ** .8, z) for z in (-.40, .40) for i in range(n)]
        K.mesh("obp", V_, grid(n, m), pg, E)
    for i, (png, w, h) in enumerate(pages):
        import radio as D
        D.picture("obp_" + png, png, w, h, E, loc=(-.30 + .60 * i, -.050, .24))
    L = K.empty("obl", (0, -.02, 0), E)
    V_ = [(.57 * i / 23, -.03 * math.sin(PI * i / 23), z) for z in (-.39, .39) for i in range(24)]
    K.mesh("obp", V_, grid(24, 2), pg, L)
    return E, L


def lamplight(k=1., tgt=(0, 1.6, 1.2)):
    K.light("AREA", (-1.8, -1.2, 3.0), 170 * k, (1, .76, .42), .8, tgt).visible_glossy = False
    K.light("AREA", (2.3, -.6, 1.6), 55 * k, (.52, 1, .76), 1., tgt).visible_glossy = False
