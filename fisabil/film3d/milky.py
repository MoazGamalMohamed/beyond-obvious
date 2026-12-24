"""The kit of film 48 «من ترك البحر مضاء؟»: the milky sea, a whole sea that shines all night; Burghi is the inspector of the electric company and looks for somebody to send the bill to.

Look: petrol night with a warm brown edge over a sea like a lamp behind milk (pale green gold); mustard, tomato and cream for people and things.
Everything that shines here is the same soft green gold: the sea, the specks in the bucket, the lamp in the belly of a bacterium.
"""
import math
import random

try:
    import bpy
    import bronze as Z                                                                               # noqa: F401
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import taxi as T0
    import villa as V
    from lake import rowboat
    from mathutils import Vector
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "nite48": ((.045, .054, .042), [(0, (.10, .14, .075)), (.27, (.085, .085, .045)), (.5, (.022, .042, .034)), (1, (.005, .012, .012))], (5, -4, 7), 1.9, (1, .88, .62)),
        "dawn48": ((.110, .084, .046), [(0, (.10, .070, .028)), (.27, (1.0, .56, .17)), (.5, (.50, .44, .20)), (1, (.080, .16, .11))], (-4, -4, 6), 2.3, (1, .82, .50)),
        "day48": ((.115, .112, .066), [(0, (.12, .10, .04)), (.27, (.92, .84, .46)), (.5, (.42, .60, .38)), (1, (.10, .28, .20))], (4, -4, 7), 2.8, (1, .90, .62)),
        "room48": ((.105, .078, .042), [(0, (.050, .034, .016)), (.4, (.36, .23, .090)), (1, (.09, .068, .034))], (-3, -4, 7), 1.7, (1, .84, .55)),
        "deep48": ((.040, .070, .050), [(0, (.012, .040, .028)), (.4, (.030, .105, .070)), (1, (.075, .20, .12))], (2, -4, 7), 1.7, (.85, 1, .68))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def LUM(k=1.):
    """The green gold light of the sea."""
    return glow("w_lum%.1f" % k, (.72, 1., .46), k)


def IVOR():
    return K.pbr("w_ivo", (.74, .64, .40), .6, bump=.10, bscale=12)


def OLIV():
    return K.pbr("w_oli", (.15, .20, .060), .55, bump=.15, bscale=10)


def STEEL():
    return K.pbr("w_ste", (.20, .23, .19), .35, metal=.7, bump=.1, bscale=14)


def BRAS():
    return K.pbr("w_bra", (.80, .50, .12), .24, metal=.85, bump=.3, bscale=20)


# ---------------------------------------------------------------- the two
def insp(cap=True, bag=True):
    """Burghi the inspector: a petrol peaked cap with a brass bolt of lightning, a leather bag with the roll of bills."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if cap:
        C = K.empty("cap", (0, .02, .40), H_)
        C.scale = (1.15,) * 3
        C.rotation_euler = (-.10, .06, 0)
        V.lathe("cpt", [(.225, 0), (.232, .075), (.262, .135), (.250, .165), (.12, .195), (0, .198)], PETR(), C, n=70)
        ring(MUST(), C, (0, 0, .045), .231, .013)
        n, m = 26, 7
        a, f = np.meshgrid(np.linspace(-1.05, 1.05, n), np.linspace(0, 1, m))
        r = .215 + .13 * f * np.cos(a * .9)
        K.mesh("cpv", np.stack([r * np.sin(a), -r * np.cos(a), .012 - .055 * f], -1).reshape(-1, 3), OK.grid(n, m), INK(), C).modifiers.new("s", "SOLIDIFY").thickness = .012
        K.mesh("cpb", [(.012, -.262, .165), (-.034, -.262, .100), (-.004, -.262, .100), (-.018, -.262, .052), (.036, -.262, .115), (.006, -.262, .115)], [(0, 1, 2, 5), (2, 3, 4, 5)], BRAS(), C).modifiers.new("s", "SOLIDIFY").thickness = .012
    if bag:
        G = K.empty("bag", (.20, .02, .03), B)
        hb(LEATHER(), G, (0, 0, 0), (.035, .10, .075), bevel=.015)
        cyl(IVOR(), G, (0, 0, .085), .035, .17, (PI / 2, 0, 0))
        K.tube("bgs", [(.19, -.06, .10), (.10, -.19, .28), (-.05, -.19, .34), (-.16, -.10, .38)], .011, LEATHER(), B)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad on the night boat: a mustard sailor's jersey, petrol trousers, a tomato scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.50, .30, .050), (.38, .22, .035)), ("z_o25", (.030, .082, .076), (.020, .056, .050)), ("v_scf", (.46, .080, .025), (.34, .055, .018))))
    return z


# ---------------------------------------------------------------- the sea
class Milk(T0.Sea):
    """The shining sea: a T0.Sea of light. put(t, rings, k=1.) with k = how bright (0 = an ordinary night sea). hole = a flat place without swell."""

    def __init__(self, k=.36, amp=.8, y=(-4, 60), x=(9, 62), n=(170, 170), z=-.10):
        self.k = k
        self.m = m = K.pbr("w_mlk%.2f" % k, (.020, .075, .045), .20, coat=.5, emit=(.42, .95, .30), es=k)
        self.mp = None
        nt = m.node_tree
        if k and not any(nd.type == "TEX_NOISE" for nd in nt.nodes):              # slow clouds of light: dim where one looks down into it, bright towards the horizon
            nw, ln = nt.nodes.new, nt.links.new
            bs, tc, mp = next(nd for nd in nt.nodes if nd.type == "BSDF_PRINCIPLED"), nw("ShaderNodeTexCoord"), nw("ShaderNodeMapping")
            ln(tc.outputs["Object"], mp.inputs["Vector"])
            mp.inputs["Scale"].default_value = (.34, .85, 1)
            no = nw("ShaderNodeTexNoise")
            no.inputs["Scale"].default_value, no.inputs["Detail"].default_value, no.inputs["Distortion"].default_value = .9, 5, .9
            ln(mp.outputs["Vector"], no.inputs["Vector"])
            lw, ad = nw("ShaderNodeLayerWeight"), nw("ShaderNodeMath")
            lw.inputs["Blend"].default_value = .32
            ad.operation, ad.inputs[1].default_value = "MULTIPLY_ADD", .55
            ln(lw.outputs["Facing"], ad.inputs[0])
            ln(no.outputs["Fac"], ad.inputs[2])
            cr = nw("ShaderNodeValToRGB")
            e = cr.color_ramp.elements
            e[0].position, e[0].color, e[1].position, e[1].color = .42, (.018, .095, .040, 1), 1.12 - .12, (.58, .95, .26, 1)
            q = e.new(.72)
            q.color = (.20, .50, .145, 1)
            ln(ad.outputs[0], cr.inputs["Fac"])
            ln(cr.outputs["Color"], bs.inputs["Emission Color"])
            self.mp = mp
        else:
            self.mp = next((nd for nd in nt.nodes if nd.type == "MAPPING"), None)
        super().__init__(m=self.m, y=y, x=x, n=n, amp=amp, z=z)
        self.q = [nd.inputs["Emission Strength"] for nd in self.m.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"]

    def put(self, t, rings=(), k=1.):
        super().put(t, rings)
        for q in self.q:
            q.default_value = 1.7 * self.k * k
        if self.mp:
            self.mp.inputs["Location"].default_value = (.035 * t, .05 * t, .06 * t)


def specks(n=60, r=.016, k=1.8, seed=1, par=None):
    """Loose grains of light: a list of (object, three random numbers)."""
    q = random.Random(seed)
    return [(ball(LUM(k), par, (0, 0, -9), r * q.uniform(.6, 1.3)), q.random(), q.random(), q.random()) for _ in range(n)]


class Boat:
    """The inspector's boat: a rowing boat with a short mast, a lamp, a mustard flag and the meter in front. put(t, loc, rot, lamp 0..1, needle 0..1). Deck height .10, 2.6 long along x."""

    def __init__(self, meter=True, lamp=True, s=1.):
        self.E = E = rowboat((0, 0, 0), 0., s, (.40, .085, .030))
        cyl(O.WOOD(1), E, (-1.02, 0, .95), .024, 1.7)
        self.F = K.mesh("flg", np.zeros((16 * 6, 3)), OK.grid(16, 6), MUST(), E)
        self.F.modifiers.new("s", "SOLIDIFY").thickness = .008
        self.lm = self.L = None
        if lamp:
            G = K.empty("lmp", (-1.02, 0, 1.34), E)
            G.location.y = -.12
            cyl(BRAS(), G, (0, 0, .10), .075, .03)
            self.lm = K.pbr("w_lpg", (.80, .60, .25), .3, emit=(1, .72, .30), es=1.5)
            cyl(self.lm, G, (0, 0, .02), .052, .13)
            cyl(BRAS(), G, (0, 0, -.06), .075, .03)
            self.L = K.light("POINT", (0, -.12, 0), 12, (1, .74, .40), .06)
            self.L.parent = G
        self.M = Meter(E, (1.02, -.10, .52), .85) if meter else None

    def put(self, t, loc=(0, 0, 0), rot=0., lamp=1., needle=0., roll=.03):
        self.E.location = loc
        self.E.rotation_euler = (roll * math.sin(1.4 * t), .8 * roll * math.sin(1.1 * t + 1), rot)
        a, f = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 6))
        A.put(self.F, np.stack([-1.02 + .42 * a, .05 * a * np.sin(9 * a - 6 * t), 1.78 - .26 * f * (1 - .25 * a) - .04 * a], -1).reshape(-1, 3))
        if self.lm:
            self.lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5 * lamp
            self.L.data.energy = 12 * lamp
        if self.M:
            self.M.put(t, needle)


class Meter:
    """An electric meter: a round glass face with a needle, two eyes under it. put(t, needle 0..1, look, wide)."""

    def __init__(self, par=None, loc=(0, 0, 0), s=1., eyes=True):
        self.E = E = K.empty("mtr", loc, par)
        E.scale = (s,) * 3
        hb(PETR(), E, (0, 0, 0), (.16, .07, .22), bevel=.03)
        cyl(CREAM(), E, (0, -.072, .075), .118, .012, (PI / 2, 0, 0))
        ring(BRAS(), E, (0, -.078, .075), .120, .012, (PI / 2, 0, 0))
        for i in range(9):
            a = PI * (1.15 - 1.3 * i / 8)
            hb(INK(), E, (.095 * math.cos(a), -.080, .075 + .095 * math.sin(a)), (.012, .002, .003), (0, -a, 0), bevel=0)
        self.N = K.empty("ndl", (0, -.086, .065), E)
        hb(S0.TOM(), self.N, (0, 0, .042), (.005, .003, .045), bevel=0)
        self.e = Eyes(E, (0, -.075, -.10), .46) if eyes else None

    def put(self, t, needle=0., look=(0, 0), wide=.7):
        self.N.rotation_euler = (0, -1.9 + 3.8 * needle, 0)
        if self.e:
            self.e.put(look, wide, blink=t + 1.3, brow=.3)


class Bill:
    """The bill: a strip of paper as long as you like, laid along points. put(points [(x,y,z)...], w=.10)."""

    def __init__(self, n=50, lines=26):
        self.n = n
        self.o = K.mesh("bil", np.zeros((n * 3, 3)), OK.grid(3, n), IVOR(), None)
        self.o.modifiers.new("s", "SOLIDIFY").thickness = .004
        self.l = [hb(INK(), None, (0, 0, -9), (.050, .002, .005), bevel=0) for _ in range(lines)]

    def put(self, pts, w=.10, side=(1, 0, 0), up=(0, -1, 0)):
        q = np.array(pts, float)
        d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
        s = np.linspace(0, d[-1], self.n)
        c = np.stack([np.interp(s, d, q[:, i]) for i in range(3)], -1)
        h = np.array(side, float) * w
        A.put(self.o, np.stack([c - h, c, c + h], 1).reshape(-1, 3))
        m = len(self.l)
        for i, o in enumerate(self.l):
            f = (i + 1) / (m + 1) * (self.n - 1)
            j = int(f)
            p = c[j] + (c[min(j + 1, self.n - 1)] - c[j]) * (f - j)
            t = Vector(c[min(j + 1, self.n - 1)] - c[j])
            nr = Vector(side).cross(t).normalized() if t.length > 1e-6 else Vector(up)
            if nr.dot(Vector(up)) < 0:
                nr = -nr
            o.location = Vector(p) + nr * .006 - Vector(side) * (.02 * (i % 3))
            o.scale = (.10 - .03 * (i % 3), .004, .010)
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = nr.to_track_quat("Y", "Z") if t.length > 1e-6 else o.rotation_quaternion


class Bac:
    """A little rod: a soft capsule with a lamp in its belly, eyes and a skirt of hairs. put(t, loc, s, rot, lit 0..1, look, wide, talk)."""
    N = 0

    def __init__(self, par=None, hat=None, eyes=True):
        Bac.N += 1
        self.E = E = K.empty("bac", (0, 0, 0), par)
        self.m = K.pbr("w_bac%d" % Bac.N, ((.30, .42, .15), (.40, .44, .15), (.23, .38, .19))[Bac.N % 3], .30, sss=.35, coat=.5, emit=(.70, 1., .42), es=0.)
        V.lathe("bcb", [(0, 0), (.055, .012), (.095, .045), (.112, .10), (.112, .30), (.095, .355), (.055, .388), (0, .40)], self.m, E, n=36)
        self.e = Eyes(E, (0, -.100, .27), .46) if eyes else None
        self.o = ball(K.pbr("w_mth", (.10, .030, .012), .5), E, (0, -.110, .175), (.022, .010, .010)) if eyes else None
        self.T = [K.tube("bct", [(0, 0, 0)] * 9, .0065, self.m, E, [1, .8, .6, .3]) for _ in range(5)]
        self.i = [nd.inputs["Emission Strength"] for nd in self.m.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"]
        self.p = Bac.N * 1.7

    def put(self, t, loc=(0, 0, 0), s=1., rot=(0, 0, 0), lit=0., look=(0, 0), wide=.8, talk=0., brow=.3, k=1.1):
        self.E.location, self.E.scale, self.E.rotation_euler = loc, (max(.001, s),) * 3, rot
        for i in self.i:
            i.default_value = k * lit
        if self.e:
            self.e.put(look, wide, blink=t + self.p, brow=brow)
            self.o.scale = (.020 + .006 * talk, .010, .006 + .020 * talk)
        for i, o in enumerate(self.T):                                                   # a skirt of five short hairs
            g = 1.257 * i + .4
            A.pts(o, [((.045 + .045 * q) * math.cos(g) + .02 * q * math.sin(7 * t + 5 * q + i + self.p), (.045 + .045 * q) * math.sin(g), .012 - .15 * q + .02 * q * math.sin(6 * t + i)) for q in np.linspace(0, 1, 9)])


class Bucket:
    """A tin bucket cut from glass so that one sees its light: .42 high. put(t, loc, stir 0..1, rot): stirred, the specks fade."""

    def __init__(self, n=34, par=None, seed=3):
        self.E = E = K.empty("bkt", (0, 0, 0), par)
        gl = K.pbr("w_bkg", (.62, .74, .56), .08, alpha=.16, coat=.6)
        V.lathe("bkt", [(0, .01), (.15, .01), (.205, .40)], gl, E, n=70)
        ring(STEEL(), E, (0, 0, .40), .206, .012)
        ring(STEEL(), E, (0, 0, .015), .152, .012)
        K.tube("bkh", [(.206 * math.cos(a), 0, .40 + .20 * math.sin(a)) for a in np.linspace(0, PI, 14)], .009, STEEL(), E)
        V.lathe("bkw", [(0, .025), (.143, .025), (.190, .33), (0, .33)], K.pbr("w_bkw", (.06, .17, .12), .06, alpha=.38, coat=.5), E, n=60)
        self.m = glow("w_bks%d" % seed, (.76, 1., .48), 2.0)
        q = random.Random(seed)
        self.S = [(ball(self.m, E, (0, 0, 0), .0105 * q.uniform(.7, 1.3)), 2 * PI * q.random(), q.random() ** .5, q.uniform(.06, .31)) for _ in range(n)]
        self.i = [nd.inputs["Emission Strength"] for nd in self.m.node_tree.nodes if "Emission Strength" in nd.inputs]
        self.w = 0.

    def put(self, t, loc=(0, 0, 0), stir=0., rot=(0, 0, 0), turn=0.):
        self.E.location, self.E.rotation_euler = loc, rot
        for i in self.i:
            i.default_value = 2.0 * (1 - .97 * stir)
        for o, a, r, h in self.S:
            R = r * (.125 + .13 * h)
            o.location = (R * math.cos(a + turn), R * math.sin(a + turn), h + .006 * math.sin(1.3 * t + 5 * a))


def spoon(s=1., par=None):
    """A spoon along z: the bowl below, the handle .6 up."""
    E = K.empty("spn", (0, 0, 0), par)
    E.scale = (s,) * 3
    ball(STEEL(), E, (0, 0, 0), (.055, .016, .075))
    K.tube("spn", [(0, 0, .06), (0, -.006, .30), (0, .012, .62)], .012, STEEL(), E, [1, .8, 1.3])
    return E


class Yacht:
    """A sailing yacht with seven people on deck. put(t, loc, rot, s)."""

    def __init__(self, crew=7):
        self.E = E = K.empty("yct", (0, 0, 0))
        n, m = 40, 13
        v = []
        for j in range(n):
            q = 2 * j / (n - 1) - 1
            w = .42 * (1 - max(0, q) ** 2.2 - .10 * max(0, -q) ** 3)
            for i in range(m):
                a = PI * i / (m - 1)
                v.append((1.7 * q + .12 * q * math.sin(a) * -1, -w * math.cos(a), .42 + .06 * q * q - (.52 + .05 * q) * math.sin(a) ** .7))
        K.mesh("ych", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], CREAM(), E).modifiers.new("s", "SOLIDIFY").thickness = .03
        K.mesh("ycd", [p for j in range(n) for p in (v[j * m], v[j * m + m - 1])], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n - 1)], O.WOOD(1), E)
        for i in (0, m - 1):
            K.tube("ycr", [v[j * m + i] for j in range(n)], .022, S0.TOM(), E)
        hb(CREAM(), E, (-.15, 0, .55), (.52, .24, .10), bevel=.04)
        for x in (-.45, -.15, .15):
            cyl(K.pbr("w_win", (.60, .40, .12), .3, emit=(1, .68, .26), es=.8), E, (x, -.242, .56), .045, .01, (PI / 2, 0, 0))
        cyl(O.WOOD(0), E, (.15, 0, 1.75), .028, 2.6)
        self.s = [K.mesh("ycs", np.zeros((14 * 14, 3)), OK.grid(14, 14), m_, E) for m_ in (IVOR(), S0.TOM())]
        for o in self.s:
            o.modifiers.new("s", "SOLIDIFY").thickness = .012
        r = random.Random(4)
        self.c = []
        for i in range(crew):
            G = K.empty("ycc", (-1.35 + .36 * i + (.2 if i > 3 else 0), -.27 if i % 2 else -.30, .44), E)
            m_ = (MUST(), S0.TOM(), PETR(), OLIV())[i % 4]
            V.lathe("yb", [(0, 0), (.055, 0), (.075, .09), (.045, .19), (0, .20)], m_, G, n=24)
            ball(K.pbr("w_sk%d" % (i % 4), ((.62, .34, .17), (.34, .17, .08), (.74, .44, .24), (.48, .25, .12))[i % 4], .6), G, (0, 0, .255), .068)
            ball(INK(), G, (0, .012, .285), (.070, .068, .052))
            self.c.append((G, r.random() * 6))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=0.):
        self.E.location, self.E.scale = loc, (s,) * 3
        self.E.rotation_euler = (.05 * math.sin(1.1 * t), .03 * math.sin(1.4 * t), rot)
        a, f = np.meshgrid(np.linspace(0, 1, 14), np.linspace(0, 1, 14))
        b = .16 * np.sin(PI * a) * np.sin(PI * (1 - .85 * f)) * (1 + .06 * math.sin(2 * t))
        A.put(self.s[0], np.stack([.12 - 1.35 * a * (1 - f), -b, .82 + 2.10 * f], -1).reshape(-1, 3))
        A.put(self.s[1], np.stack([.20 + 1.30 * a * (1 - f), -b, .62 + 2.05 * f - .10 * a * (1 - f)], -1).reshape(-1, 3))
        for G, p in self.c:
            G.location.z = .44 + .03 * abs(math.sin(5 * t + p)) * look


class Eye:
    """The satellite: a mustard box with two petrol wings and one big glass eye that looks down. put(t, loc, rot, s, look, lid 0..1)."""

    def __init__(self):
        self.E = E = K.empty("sat", (0, 0, 0))
        hb(MUST(), E, (0, 0, 0), (.24, .24, .26), bevel=.05)
        for q in (-1, 1):
            cyl(STEEL(), E, (q * .34, 0, 0), .022, .24, (0, PI / 2, 0))
            for i in range(3):
                hb(PETR(), E, (q * (.58 + .29 * i), 0, 0), (.135, .012, .20), (.25, 0, 0), bevel=.008)
                hb(BRAS(), E, (q * (.58 + .29 * i), -.016, .004), (.120, .004, .006), (.25, 0, 0), bevel=0)
        self.H = K.empty("sey", (0, -.20, -.04), E)
        cyl(STEEL(), self.H, (0, 0, 0), .215, .12, (PI / 2, 0, 0))
        ball(CREAM(), self.H, (0, -.02, 0), (.185, .13, .185))
        self.P = ball(INK(), self.H, (0, -.13, 0), (.085, .035, .085))
        self.G = ball(LUM(1.6), self.H, (0, -.16, 0), (.024, .012, .024))
        self.L = hb(MUST(), self.H, (0, -.10, .30), (.20, .10, .03), bevel=.02)
        K.tube("san", [(.12, 0, .25), (.16, 0, .42), (.12, 0, .52)], .010, STEEL(), E)
        ball(S0.TOM(), E, (.12, 0, .54), .035)

    def put(self, t, loc=(0, 0, 0), rot=(0, 0, 0), s=1., look=(0, 0), lid=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        self.P.location = (.085 * look[0], -.132 + .02 * abs(look[0]), .085 * look[1])
        self.G.location = (.085 * look[0] - .03, -.166, .085 * look[1] + .035)
        self.L.location.z = .235 - .16 * lid


class Fish:
    """A round fish with a napkin; opens its mouth. put(t, loc, rot, s, jaw 0..1, look). It looks to -x."""

    def __init__(self, m=None, m2=None, napkin=True):
        self.E = E = K.empty("fsh", (0, 0, 0))
        m, m2 = m or S0.TOM(), m2 or MUST()
        ball(m, E, (0, 0, 0), (.42, .22, .30))
        self.J = ball(m2, E, (-.30, 0, -.10), (.17, .15, .08))
        self.M = ball(K.pbr("w_mth", (.10, .030, .012), .5), E, (-.36, 0, -.03), (.09, .13, .03))
        self.T = K.empty("ftl", (.38, 0, 0), E)
        for q in (-1, 1):
            ball(m2, self.T, (.14, 0, q * .10), (.17, .025, .09), (0, -q * .6, 0))
        ball(m2, E, (.05, 0, .30), (.17, .025, .10), (0, .25, 0))
        self.F = [ball(m2, E, (-.02, q * .22, -.06), (.10, .02, .06), (0, .4, q * .5)) for q in (-1, 1)]
        self.y = []
        for q in (-1, 1):
            ball(CREAM(), E, (-.26, q * .135, .10), (.075, .060, .085))
            self.y.append((ball(INK(), E, (-.30, q * .185, .10), (.030, .020, .040)), q))
        if napkin:
            K.mesh("fnp", [(-.36, -.17, -.16), (-.10, -.215, -.14), (-.20, -.20, -.34), (-.02, -.17, -.29)], [(0, 1, 3, 2)], CREAM(), E).modifiers.new("s", "SOLIDIFY").thickness = .01

    def put(self, t, loc=(0, 0, 0), rot=(0, 0, 0), s=1., jaw=0., look=(0, 0)):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        self.T.rotation_euler = (0, 0, .35 * math.sin(7 * t))
        self.J.location.z, self.J.rotation_euler = -.10 - .10 * jaw, (0, -.5 * jaw, 0)
        self.M.scale = (.10, .13, .025 + .12 * jaw)
        for o, q in self.y:
            o.location = (-.30 + .02 * look[0], q * (.187), .10 + .03 * look[1])


class Crow:
    """A crow with a long memory: round, dark petrol and brown, a straw beak. put(t, loc, rot, s, look, brow, jaw, hop)."""

    def __init__(self):
        self.E = E = K.empty("crw_", (0, 0, 0))
        m = K.pbr("w_crw", (.022, .040, .038), .35, coat=.4, bump=.3, bscale=18)
        ball(m, E, (0, .03, .22), (.15, .19, .16), (.35, 0, 0))
        self.H = K.empty("crh", (0, -.07, .42), E)
        ball(m, self.H, (0, 0, 0), (.115, .115, .110))
        self.e = Eyes(self.H, (0, -.085, .025), .62, gap=.095, brow=K.pbr("w_crb", (.08, .055, .03), .6))
        be = K.pbr("w_bek", (.44, .26, .06), .45)
        K.prim("cone", "bek", be, self.H, loc=(0, -.17, -.035), rot=(PI / 2, 0, 0), radius1=.038, radius2=.004, depth=.15, vertices=24)
        self.J = K.prim("cone", "bek", be, self.H, loc=(0, -.155, -.060), rot=(PI / 2, 0, 0), radius1=.028, radius2=.004, depth=.11, vertices=24)
        for q in (-1, 1):
            ball(m, E, (q * .145, .06, .22), (.035, .16, .10), (.45, 0, 0))
            K.tube("crl", [(q * .05, .02, .09), (q * .055, .0, .0), (q * .06, -.06, .0)], .010, be, E)
        ball(m, E, (0, .26, .13), (.06, .13, .025), (.4, 0, 0))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), brow=-.8, jaw=0., hop=0., nod=0., tilt=0., wide=.8):
        self.E.location, self.E.rotation_euler, self.E.scale = Vector(loc) + Vector((0, 0, .10 * abs(math.sin(6 * t)) * hop)), (0, 0, rot), (s,) * 3
        self.H.rotation_euler = (nod, tilt, 0)
        self.J.rotation_euler = (PI / 2 + .45 * jaw, 0, 0)
        self.e.put(look, wide, blink=t + .7, brow=brow)


def swim(n=9, seed=2, k=.0):
    """A cloud of rods: list of (Bac, x, y, z, phase) on a unit ball."""
    r = random.Random(seed)
    return [(Bac(), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1), r.random() * 6) for _ in range(n)]


class Noct:
    """A sea sparkle: a clear ball with a curl on its head like a cherry, a grain of a heart and two eyes; it flashes when touched. put(t, loc, s, lit 0..1, look, wide, sleep 0..1, tilt)."""
    N = 0

    def __init__(self, par=None, eyes=True):
        Noct.N += 1
        self.p = Noct.N * 1.3
        self.E = E = K.empty("noc", (0, 0, 0), par)
        self.m = K.pbr("w_noc%d" % Noct.N, (.34, .50, .24), .12, alpha=.42, coat=.8, emit=(.70, 1., .42), es=0.)
        ball(self.m, E, (0, 0, 0), (.20, .20, .19))
        self.h = K.pbr("w_noh%d" % Noct.N, (.50, .42, .12), .4, emit=(.74, 1., .44), es=.1)
        ball(self.h, E, (.03, .02, .06), .055)
        self.T = K.tube("nct", [(0, 0, 0)] * 10, .014, K.pbr("w_noz", (.40, .52, .24), .4, sss=.3), E, [1.2, .9, .6, .3])
        self.e = Eyes(E, (0, -.175, -.01), .55) if eyes else None
        self.i = [[nd.inputs["Emission Strength"] for nd in m.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"] for m in (self.m, self.h)]

    def put(self, t, loc=(0, 0, 0), s=1., lit=0., look=(0, 0), wide=.8, sleep=0., tilt=0., brow=.4):
        self.E.location, self.E.scale, self.E.rotation_euler = loc, (max(.001, s),) * 3, (0, tilt, 0)
        for q, k in zip(self.i, (.75, 1.25)):
            for i in q:
                i.default_value = k * lit + .02
        if self.e:
            self.e.put(look, max(.05, wide * (1 - .93 * sleep)), blink=9 if sleep > .5 else t + self.p, brow=brow)
        A.pts(self.T, [(.075 * math.sin(3.6 * q) + .02 * q * math.sin(3 * t + self.p), .02, .175 + .17 * q - .09 * q * q * q) for q in np.linspace(0, 1, 10)])


def room(kind=0, y=8., seed=1, floor=True):
    """The far wall of a room, so that nobody stands in an empty picture: 0 books, 1 rows of meters, 2 port holes with the shining sea, 3 cables and lamps, 4 tiles and jars."""
    r = random.Random(seed + 10 * kind)
    if floor:
        hb(O.WOOD(0), None, (0, y / 2, -.06), (9, y / 2 + .1, .05), bevel=0)
        for i in range(12):
            hb(INK(), None, (0, 1.6 + .55 * i, -.0085), (9, .006, .002), bevel=0)
    wl = K.pbr("w_rw%d" % kind, ((.17, .085, .032), (.055, .095, .070), (.20, .11, .040), (.13, .13, .050), (.26, .20, .085))[kind], .8, bump=.25, bscale=5)
    hb(wl, None, (0, y + .1, 2.6), (9, .08, 2.8), bevel=0)
    hb(O.WOOD(1), None, (0, y, .12), (9, .05, .14), bevel=.02)
    if kind == 0:
        cs = (S0.TOM(), PETR(), MUST(), OLIV(), LEATHER(), IVOR())
        for z in (.62, 1.42, 2.22, 3.02, 3.82):
            hb(O.WOOD(1), None, (0, y - .22, z), (8, .24, .03), bevel=.005)
            x = -5.4
            while x < 5.4:
                w, h = r.uniform(.05, .13), r.uniform(.42, .66)
                if r.random() < .10:
                    x += .3
                hb(cs[r.randrange(6)], None, (x + w / 2, y - .22, z + .03 + h / 2), (w / 2 - .004, .16, h / 2), (0, .16 if r.random() < .06 else 0, 0), bevel=.008)
                x += w
    elif kind == 1:
        for j in range(4):
            for i in range(13):
                x, z = -5.4 + .9 * i + .45 * (j % 2), .85 + .92 * j
                hb((MUST, PETR, S0.TOM, OLIV)[(i + 2 * j) % 4](), None, (x, y - .10, z), (.24, .10, .32), bevel=.04)
                cyl(CREAM(), None, (x, y - .21, z + .09), .16, .02, (PI / 2, 0, 0))
                a = r.uniform(-1.2, 1.2)
                hb(INK(), None, (x + .06 * math.sin(a), y - .23, z + .09 + .06 * math.cos(a)), (.008, .003, .07), (0, a, 0), bevel=0)
            K.tube("rmw", [(-6 + q, y - .03, .85 + .92 * j - .42 + .03 * math.sin(3 * q)) for q in np.linspace(0, 12, 30)], .018, INK(), None)
    elif kind == 2:
        for i in range(7):
            x = -4.8 + 1.6 * i
            cyl(glow("w_prt", (.50, .95, .32), .42), None, (x, y - .01, 2.1), .42, .03, (PI / 2, 0, 0))
            ring(BRAS(), None, (x, y - .03, 2.1), .44, .05, (PI / 2, 0, 0))
        for z in (1.2, 3.0):
            hb(O.WOOD(1), None, (0, y - .02, z), (9, .05, .05), bevel=.01)
    elif kind == 3:
        for i in range(16):
            x = -5.2 + .7 * i
            h = r.uniform(1.2, 3.4)
            K.tube("rmw", [(x, y - .1, 5.2), (x + .1, y - .16, h + 1.1), (x - .05, y - .25, h + .2)], .016, INK(), None)
            ball(glow("w_rml", (1, .68, .26), 1.1), None, (x - .05, y - .26, h), .085)
            cyl(BRAS(), None, (x - .05, y - .25, h + .11), .05, .09)
    else:
        for j in range(6):
            for i in range(27):
                hb((IVOR(), OLIV(), HTAN())[(i + j) % 2 + (r.random() < .06)], None, (-5.2 + .40 * i, y - .005, .45 + .40 * j), (.19, .02, .19), bevel=.01)
        hb(O.WOOD(1), None, (0, y - .2, 3.1), (9, .22, .035), bevel=.01)
        for i in range(17):
            V.lathe("rmj", [(0, 0), (.13, 0), (.15, .10), (.13, .28), (.09, .32), (.10, .36), (0, .37)], (S0.TOM(), MUST(), PETR(), IVOR())[r.randrange(4)], None, n=24).location = (-4.9 + .60 * i, y - .2, 3.14)


def HTAN():
    return K.pbr("w_htn", (.48, .24, .075), .6)
