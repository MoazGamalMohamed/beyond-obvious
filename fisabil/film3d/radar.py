"""The kit of film 36 «مخالفة سرعة من نجم آخر»: the Solar System is a night roundabout with eight lanes of glass, Burghi is its only policeman, and somebody drove through without stopping.

Look: deep petrol nights, honey lamps, lanes of coloured glass, brass, jade, brick; paper and rubber stamps; ice blue-green in the laboratory. No pink, no violet."""
import math
import random

try:
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import marac as L
    import milpa as M
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi                                                                      # noqa: F401
    from cola import noise
    from mathutils import Matrix, Vector
    from milpa import glow
    from rogue import CREAM, GOLD, IRON, SAFF, TERRA, ball, box, cyl, ease, folk, lerp, mat, ring, seg      # noqa: F401
    A.SKY.update({
        "nit36": ((.050, .072, .072), [(0, (.006, .012, .012)), (.27, (.20, .15, .05)), (.33, (.050, .125, .100)), (.52, (.008, .050, .062)), (1, (.002, .010, .020))], (-5, -6, 8), .9, (.82, 1, .88)),
        "blk36": ((.036, .042, .040), [(0, (.003, .005, .006)), (.30, (.016, .034, .034)), (.6, (.005, .018, .023)), (1, (.001, .004, .009))], (-4, -6, 7), .55, (1, .90, .72)),
        "day36": ((.165, .165, .120), [(0, (.07, .07, .04)), (.27, (.92, .78, .40)), (.35, (.38, .62, .46)), (.52, (.055, .33, .36)), (1, (.010, .12, .19))], (-6, -2, 6), 3.2, (1, .88, .62)),
        "dwn36": ((.120, .115, .080), [(0, (.05, .045, .03)), (.27, (1., .56, .12)), (.33, (.70, .56, .20)), (.46, (.12, .32, .27)), (1, (.008, .075, .110))], (3, 9, 2.4), 2.6, (1, .74, .40))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi
LANES = ((1.00, .34, .03), (.95, .56, .10), (.88, .68, .34), (.95, .50, .06), (.40, .62, .34), (.10, .52, .38), (.05, .44, .38), (.02, .32, .36))      # one colour a lane, from the lamp outwards
BALLS = ((.34, .27, .20), (.78, .54, .22), (.04, .27, .36), (.50, .13, .030), (.62, .38, .18), (.72, .56, .28), (.20, .55, .50), (.03, .17, .44))      # the eight planets
SIZE = (.050, .075, .080, .062, .200, .170, .120, .115)


# ---------------------------------------------------------------- the people
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the night: a moss-green jumper, sand trousers, the honey scarf."""
    z = M.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.060, .135, .060), (.038, .092, .046)), ("z_o25", (.30, .205, .090), (.21, .140, .060))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def CLOTH():
    return K.pbr("q_clo", (.022, .105, .085), .85, bump=.35, bscale=90)


def star(par=None, r=.05, m=None, loc=(0, 0, 0), rot=(0, 0, 0), n=8):
    """A badge: a star with n points that faces -y."""
    v = [((r if i % 2 == 0 else r * .62) * math.sin(PI * i / n), -.006, (r if i % 2 == 0 else r * .62) * math.cos(PI * i / n)) for i in range(2 * n)] + [(0, -.02, 0)]
    o = K.mesh("bdg", v, [(i, (i + 1) % (2 * n), 2 * n) for i in range(2 * n)], m or GOLD(), par, smooth=False)
    o.location, o.rotation_euler = loc, rot
    return o


def cap(par=None, s=1.):
    """The peaked cap of the traffic police. Rim at z = 0."""
    E = K.empty("pcp", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("pcp", [(.225, 0), (.232, .012), (.230, .075), (.250, .100), (.318, .150), (.322, .170), (.26, .196), (.12, .205), (0, .205)], CLOTH(), E, n=80)
    V.lathe("pcb", [(.2335, .014), (.238, .020), (.236, .064), (.232, .068)], SAFF(), E, n=80)
    n = 40
    v, f = [], []
    for j in range(5):
        for i in range(n):
            a = -1.25 + 2.5 * i / (n - 1)
            q = j / 4
            r = .230 + .105 * q * math.cos(a * .95) ** .6
            v.append((r * math.sin(a), -r * math.cos(a), .012 - .022 * q ** 1.5))
    o = K.mesh("pvs", v, OK.grid(n, 5), K.pbr("q_vis", (.010, .016, .014), .15, coat=1.), E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .010
    star(E, .052, GOLD(), (0, -.268, .108), (.32, 0, 0))
    return E


def whistle(par=None, s=1.):
    E = K.empty("whs", (0, 0, 0), par)
    E.scale = (s,) * 3
    cyl(GOLD(), E, (0, 0, 0), .030, .034, (0, PI / 2, 0))
    box(GOLD(), E, (0, -.034, .017), (.026, .060, .020), bevel=.004)
    return E


def burghi(hat=True, belt=True):
    """Burghi, traffic police: a peaked cap (empty "pcp"), a honey belt across, a badge, a whistle on a cord (empty "whs")."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        c = cap(H_, 1.30)
        c.location, c.rotation_euler = (0, .060, .305), (-.20, .08, 0)
        for i in (-1, 1):
            bpy.data.objects["b_brow.%d" % i].scale = (.72, 1, .85)
    if belt:
        q = [(.285 * math.cos(a), -.285 * math.sin(a) * .98, .16 + .16 * math.cos(a)) for a in np.linspace(-.2, PI + .2, 13)]
        K.tube("blt", q, .020, SAFF(), B)
        star(B, .050, GOLD(), (-.115, -.262, .255), (0, 0, -.40))
        K.tube("crd", [(.12, -.20, .36), (.16, -.275, .26), (.145, -.292, .185)], .006, TERRA(), B)
        w = whistle(B, .95)
        w.location, w.rotation_euler = (.145, -.292, .165), (.9, 0, .3)
    return b


# ---------------------------------------------------------------- the road
def asphalt():
    return K.pbr("q_asp", (.030, .036, .036), .62, bump=.55, bscale=70, col2=(.048, .055, .052), cscale=11, coat=.15)


def road(look="nit36", k=1., size=(90, 90), m=None):
    """A wide dark square under the night: soft, a little wet."""
    P.air(look, k)
    K.mesh("rod", [(-size[0] / 2, -8, 0), (size[0] / 2, -8, 0), (size[0] / 2, size[1], 0), (-size[0] / 2, size[1], 0)], [(0, 1, 2, 3)], m or asphalt())


def key(k=1., tgt=(0, 1.9, .95)):
    K.light("AREA", (-2.4, -1.7, 2.7), 85 * k, (1, .84, .56), 1., tgt).visible_glossy = False
    K.light("AREA", (2.7, 1.0, 1.9), 45 * k, (.42, 1, .82), 1., tgt).visible_glossy = False


def sunmat(es=1.25):
    """The surface of the lamp: boiling grains of honey and orange, darker towards the rim."""
    m = K.pbr("q_sunb%.2f" % es, (.05, .02, .002), 1., emit=(1, .5, .05), es=es)
    nt = m.node_tree
    if "Noise Texture" in nt.nodes:
        return m
    N, L_ = nt.nodes, nt.links.new
    co, n1, rp, lw, mx = (N.new("ShaderNode" + q) for q in ("TexCoord", "TexNoise", "ValToRGB", "LayerWeight", "MixRGB"))
    n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value, n1.inputs["Distortion"].default_value = 5.5, 5, .7
    L_(co.outputs["Object"], n1.inputs["Vector"])
    L_(n1.outputs[0], rp.inputs[0])
    e = rp.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = .38, (.86, .20, .008, 1), .64, (1, .70, .18, 1)
    lw.inputs[0].default_value = .35
    L_(lw.outputs["Facing"], mx.inputs[0])
    L_(rp.outputs[0], mx.inputs[1])
    mx.inputs[2].default_value = (.90, .24, .010, 1)
    L_(mx.outputs[0], N["Principled BSDF"].inputs["Emission Color"])
    return m


class Round:
    """The great roundabout: a lamp in the middle, eight lanes of glowing glass, a planet that keeps to each lane. set(t, k, run). R[i] = radius of lane i; spot(i, t) = place of planet i."""

    def __init__(self, c=(0, 7, 0), s=1., watt=420, z=.02, es=1.):
        self.c, self.s = Vector(c), s
        self.E = K.empty("rnd", c)
        self.R = [s * q for q in (.95, 1.45, 1.95, 2.45, 3.10, 3.80, 4.45, 5.05)]
        self.M = []
        for i, r in enumerate(self.R):
            m = glow("q_ln%d" % i, LANES[i], .75 * es)
            self.M.append(m)
            n = 180
            a = np.linspace(0, 2 * PI, n, endpoint=False)
            w = .040 * s
            v = [((r + d) * math.cos(q), (r + d) * math.sin(q), h) for d, h in ((-w, z), (-w * .6, z + .022 * s), (w * .6, z + .022 * s), (w, z)) for q in a]
            K.mesh("lne", v, [(j * n + p, j * n + (p + 1) % n, (j + 1) * n + (p + 1) % n, (j + 1) * n + p) for j in range(3) for p in range(n)], m, self.E)
        cyl(IRON(), self.E, (0, 0, .10 * s), .34 * s, .20 * s)
        ring(GOLD(), self.E, (0, 0, .21 * s), .33 * s, .022 * s)
        self.sun = ball(sunmat(), self.E, (0, 0, .62 * s), (.36 * s,) * 3)
        self.l = K.light("POINT", (0, 0, .70 * s), watt * s * s, (1, .66, .26), .36 * s, parent=self.E)
        self.l.visible_glossy = False
        self.w = watt * s * s
        self.B = []
        for i, c_ in enumerate(BALLS):
            e = K.empty("pln", (0, 0, 0), self.E)
            r = SIZE[i] * s
            ball(K.pbr("q_pl%d" % i, c_, .45, bump=.4, bscale=7, col2=tuple(.55 * q for q in c_), cscale=2.5, coat=.5), e, (0, 0, 0), (r,) * 3)
            if i == 5:
                ring(K.pbr("q_rg", (.62, .48, .22), .5), e, (0, 0, 0), r * 1.75, r * .20, (.42, .1, 0)).scale.z = .12
            self.B.append(e)

    def angle(self, i, t, run=1.):
        return 1.9 * i + .9 + run * t * .95 / (1 + .55 * i)

    def spot(self, i, t, run=1.):
        a = self.angle(i, t, run)
        return Vector((self.R[i] * math.cos(a), self.R[i] * math.sin(a), SIZE[i] * self.s + .045 * self.s))

    def set(self, t, k=1., run=1., lanes=1.):
        for i, e in enumerate(self.B):
            e.location = self.spot(i, t, run)
            e.rotation_euler.z = 1.4 * t
        self.l.data.energy = self.w * k * (1 + .03 * math.sin(3 * t))
        return self


class Mumu:
    """The stranger. kind: "cigar", "cake" or "stone" (all three are only ideas). A rough red-brown body that tumbles. set(p, t, k)."""

    def __init__(self, kind="stone", s=1., par=None, seed=5, es=0.):
        self.E = K.empty("mmu", (0, 0, 0), par)
        ax = dict(cigar=(1.0, .20, .19), cake=(.62, .60, .115), stone=(.62, .40, .30))[kind]
        o = K.prim("ico_sphere", "mmu", K.pbr("q_mm" + kind + ("e" if es else ""), (.33, .115, .045), .82, bump=1., bscale=10, col2=(.17, .062, .030), cscale=3.5, **(dict(emit=(1, .34, .06), es=es) if es else {})), self.E, subdivisions=6)
        v = np.array([p.co for p in o.data.vertices])
        n = noise(1.6 * v[:, 0] + seed + v[:, 2], 1.6 * v[:, 1] - v[:, 2], seed) + .45 * noise(4.5 * v[:, 0] + v[:, 2] * 3, 4.5 * v[:, 1] + 7, seed + 2)
        A.put(o, v * (1 + .17 * n)[:, None] * np.array(ax) * s)
        for p in o.data.polygons:
            p.use_smooth = True
        self.o = o

    def set(self, p, t=0., k=1., s=1.):
        self.E.location = p
        self.E.rotation_euler = (.55 * k * t + .3 * math.sin(.9 * t), .95 * k * t, .40 * k * t)
        self.E.scale = (s,) * 3


class Trail:
    """A streak of light behind something fast. set(head, dir, k)."""

    def __init__(self, n=220, col=(1, .50, .08), es=2.2, seed=1, name="trl"):
        self.r = np.random.default_rng(seed).random((n, 4))
        self.D = W.Dots(n, col, es, name)

    def set(self, p, d, ln=3., w=.10, k=1.):
        d = np.array(d, float)
        d /= np.linalg.norm(d)
        q = self.r[:, 0] ** 1.6
        side = np.cross(d, (0, 0, 1.))
        up = np.cross(side, d)
        a = 2 * PI * self.r[:, 1]
        rr = w * self.r[:, 2] * (1 - .5 * q)
        self.D.set(np.array(p)[None] - d[None] * (q * ln)[:, None] + side[None] * (rr * np.cos(a))[:, None] + up[None] * (rr * np.sin(a))[:, None], k * (.006 + .020 * self.r[:, 3]) * (1 - q))


# ---------------------------------------------------------------- the things of the police
def cone(loc=(0, 0, 0), s=1., rot=0.):
    E = K.empty("cne", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    box(IRON(), E, (0, 0, .015), (.34, .34, .03), bevel=.01)
    V.lathe("cne", [(.135, .03), (.030, .50), (.022, .51), (0, .51)], K.pbr("q_con", (.72, .155, .012), .5, coat=.4), E, n=50)
    V.lathe("cnb", [(.0935, .235), (.0935, .236), (.066, .355), (.0655, .355)], CREAM(), E, n=50)
    return E


def barrier(loc=(0, 0, 0), w=1.5, rot=0.):
    E = K.empty("brr", loc)
    E.rotation_euler.z = rot
    for x in (-w * .42, w * .42):
        for y in (-.16, .16):
            K.tube("brr", [(x, y, 0), (x, 0, .62)], .016, IRON(), E)
    box(CREAM(), E, (0, -.02, .62), (w, .035, .17), bevel=.006)
    for i in range(5):
        x = (-2 + i) * w / 5
        h_ = .083
        q = K.mesh("brs", [(x - .09, -.0395, .62 - h_), (x + .02, -.0395, .62 - h_), (x + .09, -.0395, .62 + h_), (x - .02, -.0395, .62 + h_)], [(0, 1, 2, 3)], K.pbr("q_con", (.72, .155, .012), .5, coat=.4), E)
        q.name = "brs"
    return E


class Siren:
    """An amber turning lamp. set(t, k)."""

    def __init__(self, par=None, loc=(0, 0, 0), s=1., watt=30):
        self.E = K.empty("srn", loc, par)
        self.E.scale = (s,) * 3
        cyl(IRON(), self.E, (0, 0, .012), .062, .025)
        V.lathe("srn", [(.054, .02), (.054, .08), (.036, .112), (0, .120)], K.pbr("q_amb", (1, .42, .03), .12, coat=1., alpha=.42), self.E, n=50)
        self.g = ball(glow("q_srg", (1, .50, .05), 7), self.E, (0, 0, .06), (.018, .018, .030))
        self.l = K.light("SPOT", (0, 0, .07), watt * 6 * s * s, (1, .50, .08), .02, parent=self.E, angle=75, blend=.8)
        self.l.visible_glossy = False
        self.w = watt * 6 * s * s

    def set(self, t, k=1.):
        self.l.rotation_euler = (PI / 2, 0, 6.5 * t)
        self.l.data.energy = self.w * k
        self.g.scale = ((.4 + .6 * k) * .018,) * 2 + ((.4 + .6 * k) * .030,)


class Radar:
    """A camera on a post with one big lens and a flash. flash(k)."""

    def __init__(self, loc=(0, 0, 0), h=2.0, rot=0., watt=900):
        self.E = K.empty("rdr", loc)
        self.E.rotation_euler.z = rot
        cyl(IRON(), self.E, (0, 0, h / 2), .035, h)
        self.H = K.empty("rdh", (0, 0, h), self.E)
        box(K.pbr("q_rdr", (.030, .19, .15), .45, coat=.5), self.H, (0, 0, .13), (.36, .30, .28), bevel=.04)
        ring(GOLD(), self.H, (-.055, -.155, .13), .078, .016, (PI / 2, 0, 0))
        ball(K.pbr("q_ln", (.004, .012, .012), .03, coat=1.), self.H, (-.055, -.150, .13), (.072, .030, .072))
        self.m = glow("q_fls", (1, .88, .62), .25)
        box(self.m, self.H, (.105, -.158, .13), (.085, .02, .16), bevel=.008)
        self.l = K.light("AREA", (.10, -.25, .13), 0, (1, .92, .72), .3, (.10, -5, -.4), parent=self.H)
        self.l.visible_glossy = False
        self.w = watt

    def flash(self, k):
        self.l.data.energy = self.w * k
        self.m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .25 + 9 * k


class Ticket:
    """The fine: a paper strip that comes out of nothing and gets longer. set(n, p): length n metres, hangs from p and rolls on the floor."""

    def __init__(self, w=.20, par=None, seed=2):
        self.w, self.n = w, 120
        self.E = K.empty("tkt", (0, 0, 0), par)
        self.o = K.mesh("tkt", np.zeros((self.n * 2, 3)), OK.grid(2, self.n), K.pbr("q_tkt", (.80, .70, .48), .8, bump=.15, bscale=50), self.E)
        self.o.modifiers.new("t", "SOLIDIFY").thickness = .003
        rd = random.Random(seed)
        self.L = []
        for i in range(54):
            m = K.pbr("q_tk1", (.55, .10, .015), .8) if i % 9 == 0 else K.pbr("q_tk0", (.035, .055, .045), .8)
            a = rd.uniform(.25, .82)
            self.L.append((K.mesh("tkl", np.zeros((8, 3)), OK.grid(2, 4), m, self.E), a))

    def path(self, s, h):
        """Point and normal at arc length s from the top; the strip falls h metres and then folds on the ground."""
        s = np.asarray(s, float)
        z = np.where(s < h, h - s, .012 + .010 * np.floor((s - h) / .42))
        q = np.maximum(0, s - h)
        y = np.where(s < h, .012 * np.sin(5 * s), -.21 * (1 - np.abs((q / .42) % 2 - 1)))
        return y, z

    def set(self, ln, p, h=None, wave=0., rot=0.):
        h = p[2] if h is None else h
        self.E.location, self.E.rotation_euler.z = (p[0], p[1], p[2] - h), rot
        s = np.linspace(0, max(ln, .02), self.n)
        y, z = self.path(s, h)
        y = y + wave * np.sin(3 * s) * np.minimum(s, 1)
        A.put(self.o, np.stack([np.stack([np.full(self.n, d), y, z], -1) for d in (-self.w / 2, self.w / 2)], 1).reshape(-1, 3))
        for i, (o, a) in enumerate(self.L):
            c = ln - .05 - .055 * i
            if c < .03:
                o.scale = (0, 0, 0)
                continue
            o.scale = (1, 1, 1)
            q = np.linspace(c - .011, c + .011, 4)
            y, z = self.path(q, h)
            y = y + wave * np.sin(3 * q) * np.minimum(q, 1) - .0045
            x1 = self.w * .41
            A.put(o, np.stack([np.stack([np.full(4, d), y, z + (.0045 if c > h else 0)], -1) for d in (x1 - 2 * x1 * a, x1)], 1).reshape(-1, 3))


def post(loc=(0, 0, 0), h=2.3, rot=0., watt=0):
    """A street lamp with a glass bell. Returns (empty, light)."""
    E = K.empty("pst", loc)
    E.rotation_euler.z = rot
    K.tube("pst", [(0, 0, 0), (0, 0, h * .8), (.05, 0, h), (.28, 0, h + .06), (.42, 0, h - .06)], .030, IRON(), E, [1.5, 1, .8, .7, .6])
    V.lathe("psg", [(0, .02), (.05, .01), (.125, -.10), (.13, -.115)], K.pbr("q_pst", (.030, .19, .15), .45, coat=.5), E, n=50).location = (.42, 0, h - .06)
    g = ball(glow("q_psb", (1, .62, .17), 5 if watt else .1), E, (.42, 0, h - .16), (.055,) * 3)
    l_ = K.light("POINT", (.42, 0, h - .26), watt, (1, .70, .32), .06, parent=E)
    l_.visible_glossy = False
    return E, l_, g


def kiosk(loc=(0, 0, 0), rot=0., s=1., watt=26):
    """The policeman's glass box: a plinth, brass corners, glass on three sides, a round roof with a lamp; open at the front."""
    E = K.empty("ksk", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    g, b_ = K.pbr("q_ksk", (.030, .19, .15), .45, coat=.5), GOLD()
    box(IRON(), E, (0, 0, .04), (1.30, 1.10, .08))
    for x in (-.60, .60):
        for y in (-.50, .50):
            cyl(b_, E, (x, y, 1.05), .026, 2.0)
    for p, q in (((0, .50, .40), (1.2, .04, .64)), ((-.60, 0, .40), (.04, 1.0, .64)), ((.60, 0, .40), (.04, 1.0, .64))):
        box(g, E, p, q)
    gl = K.pbr("q_gls", (.60, .95, .80), .04, coat=1., alpha=.10)
    for p, q in (((0, .50, 1.36), (1.16, .012, 1.24)), ((-.60, 0, 1.36), (.012, .96, 1.24)), ((.60, 0, 1.36), (.012, .96, 1.24))):
        box(gl, E, p, q, bevel=0)
    V.lathe("ksr", [(.95, 2.03), (.97, 2.06), (.90, 2.12), (.50, 2.30), (.12, 2.40), (.05, 2.50), (0, 2.51)], g, E, n=8 * 8)
    ball(glow("q_ksl", (1, .62, .20), 5), E, (0, 0, 1.94), (.07, .07, .05))
    K.light("POINT", (0, -.05, 1.80), watt, (1, .70, .34), .08, parent=E).visible_glossy = False
    return E


def desk(loc=(0, 0, 0), w=1.5, d=.60, h=.74):
    """A plain police desk of wood with a green top."""
    E = K.empty("pds", loc)
    box(O.WOOD(1), E, (0, 0, h - .03), (w, d, .06), bevel=.012)
    box(K.pbr("q_grn", (.020, .15, .10), .8, bump=.2, bscale=90), E, (0, 0, h + .002), (w * .90, d * .80, .012), bevel=.004)
    for x in (-w * .40, w * .40):
        box(O.WOOD(0), E, (x, .02, (h - .06) / 2), (w * .15, d * .85, h - .06), bevel=.008)
    box(O.WOOD(0), E, (0, d * .30, (h - .06) * .62), (w * .7, .03, (h - .06) * .7), bevel=.006)
    return E


def flip(o, on):
    o.location.z = 0 if on else -60
