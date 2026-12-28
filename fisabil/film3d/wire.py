"""The world of film 6: a one-horse telegraph town in the desert on the night of 1 September 1859, under the greatest aurora on record."""
import math
import random

try:
    import bpy
    import court as Q
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f508_tenth import stars
    from mathutils import Matrix, Vector
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
RED, GREEN, VIOLET = (1, .03, .06), (.03, 1, .30), (.42, .06, 1)


def mix(a, b, k):
    return tuple(p + (q - p) * k for p, q in zip(a, b))


# ---------------------------------------------------------------- the sky
class Aurora:
    """Curtains of light with rays in them: green at the foot, red at the top, as in the real one. move(t, k) every frame."""

    def __init__(self, bands=((GREEN, RED, 24, 3.0, 9, .9), (RED, VIOLET, 30, 6.0, 12, .8), (GREEN, VIOLET, 36, 4.0, 10, .6)), n=150, x=30, seed=0.):
        n, x = 3 * n, 3 * x                                                              # they run far past both edges of any picture
        self.O, self.n, self.x, self.s = [], n, x, seed
        for i, (lo, hi, y, h, w, es) in enumerate(bands):
            N = 14
            m = self.stuff(i, lo, hi, es)
            o = K.mesh("aur", [(0, 0, 0)] * (N * (n + 1)), [(k + j * (n + 1), k + 1 + j * (n + 1), n + 2 + k + j * (n + 1), n + 1 + k + j * (n + 1)) for j in range(N - 1) for k in range(n)], m)
            o.data.attributes.new("f", "FLOAT", "POINT").data.foreach_set("value", [j / (N - 1) for j in range(N) for _ in range(n + 1)])
            o.visible_shadow = False
            self.O.append((o, i, y, h, w, N, m.node_tree.nodes["pw"], es))

    @staticmethod
    def stuff(i, lo, hi, es):
        """Light only: the height in the curtain gives the colour and how much of the stars shines through."""
        m = bpy.data.materials.new("aur%d" % i)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        N, L = nt.nodes.new, nt.links.new
        at, rp, al, em, tr, mx, out, pw = N("ShaderNodeAttribute"), N("ShaderNodeValToRGB"), N("ShaderNodeValToRGB"), N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader"), N("ShaderNodeOutputMaterial"), N("ShaderNodeValue")
        at.attribute_name, pw.name = "f", "pw"
        pw.outputs[0].default_value = es
        e = rp.color_ramp.elements
        e[0].position, e[0].color, e[1].position, e[1].color = .10, (*lo, 1), .72, (*hi, 1)
        a = al.color_ramp.elements
        a[0].position, a[0].color, a[1].position, a[1].color = 0, (0, 0, 0, 1), 1, (0, 0, 0, 1)
        for p, v in ((.14, .62), (.40, .42), (.70, .15)):
            a.new(p).color = (v, v, v, 1)
        for r in (rp, al):
            L(at.outputs["Fac"], r.inputs[0])
        L(rp.outputs[0], em.inputs[0])
        L(pw.outputs[0], em.inputs[1])
        L(al.outputs[0], mx.inputs[0])
        L(tr.outputs[0], mx.inputs[1])
        L(em.outputs[0], mx.inputs[2])
        L(mx.outputs[0], out.inputs[0])
        return m

    def move(self, t, k=1.):
        for o, i, y, h, w, N, pw, es in self.O:
            pw.outputs[0].default_value = es * k * (.85 + .15 * math.sin(t * 1.3 + 2 * i))
            co = []
            for j in range(N):
                f = j / (N - 1)
                for q in range(self.n + 1):
                    x = lerp(-self.x, self.x, q / self.n)
                    d = 1.7 * math.sin(x * .27 + t * .55 + i * 2 + self.s) + .7 * math.sin(x * .8 - t * .9 + i)
                    b = .8 * math.sin(x * .22 + i + self.s) + .3 * math.sin(x * 1.5 + t * 1.2)
                    ray = 1 + .22 * math.sin(x * .55 + t * .8 + i) + .16 * math.sin(x * 3.9 + i - t * 1.4) + .10 * math.sin(x * 9.1 + 2 * i)
                    co += (x + 1.2 * f * math.sin(x * .3 + i), y + d, h + b * (1 - .4 * f) + w * f ** 1.25 * ray)
            o.data.vertices.foreach_set("co", co)
            o.data.update()


def night(k=1., tint=RED, tgt=(0, 0, 1), bands=None, seed=0.):
    """The dome, the stars, the curtains and their light on the ground. Returns the aurora."""
    Q.dusk(top=(.004, .010, .050), mid=(.012, .030, .115), low=mix((.05, .07, .20), tint, .22), sun=None, k=1.0)
    stars(150, 62, 8, (52, 40), .06)
    A = Aurora(seed=seed) if bands is None else Aurora(bands, seed=seed)
    K.light("AREA", (0, 9, 8), 1100 * k, tint, 5, tgt)
    K.light("AREA", (-4, 3, 5), 260 * k, (.15, 1, .55), 2.5, tgt)
    K.light("AREA", (-2.6, -4.5, 3.2), 150 * k, (.80, .84, 1), 1.7, tgt)
    K.light("AREA", (3.2, -3.6, 1.8), 80 * k, (1, .60, .32), 1.4, tgt)
    return A


# ---------------------------------------------------------------- the ground
def desert(seed=1., size=(70, 60), flat=5., n=170, mesas=True):
    """Blue sand with ripples, table mountains far away. Returns h(x, y)."""
    def h(x, y):
        r = max(0, math.hypot(x, y) - flat)
        return .012 * math.sin(7 * y + 2.2 * K.fbm(x * .5 + seed, y * .5, 0, 3) * 3) + .05 * K.fbm(x * .6, y * .6 + seed, 0, 4) + min(1, r / 8) * .7 * max(0, K.fbm(x * .13 + seed, y * .13, 2, 3) + .15)
    K.terrain("ds", K.pbr("dsm", (.40, .22, .16), .92, bump=.35, bscale=30, col2=(.27, .14, .15), cscale=.7), size, n, h).location = (0, size[1] / 2 - 12, 0)
    if mesas:
        r = random.Random(int(seed * 7) + 2)
        m = K.pbr("msa", (.20, .06, .07), .95, bump=1., bscale=1.4, col2=(.11, .035, .06), cscale=.5)
        for i in range(7):
            x, w, z = -34 + 11.3 * i + r.uniform(-3, 3), r.uniform(2.2, 5.0), r.uniform(2.2, 5.2)
            o = V.lathe("ms", [(w * 1.5, 0), (w * 1.12, z * .42), (w, z * .52), (w * .94, z * .96), (w * .86, z), (0, z)], m, None, n=40, wave=.10, k=5)
            o.location = (x, 44 + r.uniform(-5, 5), -.4)
    return lambda x, y: h(x, y - (size[1] / 2 - 12))


def cactus(loc, s=1., seed=1, hat=None):
    """A saguaro. Give it a hat and it is almost a neighbour."""
    E = K.empty("cac", loc)
    E.scale = (s,) * 3
    g = K.pbr("cag", (.04, .30, .14), .55, sss=.15, coat=.2, bump=.5, bscale=16)
    r = random.Random(seed)
    def rib(pts, rad):
        K.tube("cc", pts, rad, g, E, taper=(1, 1.08, 1.05, .9, .35))
        for k in range(9):                                                            # ribs and spines
            a = 2 * PI * k / 9
            d = Vector((math.cos(a), math.sin(a), 0)) * rad * .93
            K.tube("cr", [Vector(p) + d * (1 if i < len(pts) - 1 else .3) for i, p in enumerate(pts)], rad * .20, g, E)
    rib([(0, 0, -.1), (0, 0, .7), (.02, 0, 1.4), (0, 0, 2.0), (0, 0, 2.35)], .23)
    for q, z, l in ((-1, .95 + r.uniform(-.1, .2), .75), (1, .75 + r.uniform(0, .3), .95)):
        rib([(q * .18, 0, z), (q * .48, 0, z + .02), (q * .60, 0, z + .20), (q * .60, 0, z + .45 * l + .1), (q * .58, 0, z + l)], .125)
    if hat:
        cowhat(E, (0, 0, 2.28), .95, hat).rotation_euler = (.08, .14, .3)
    return E


def cowhat(par=None, loc=(0, 0, 0), s=1., col=(.30, .13, .05)):
    E = K.empty("cwh", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("cwm%.2f" % col[0], col, .8, bump=.25, bscale=40, sss=.05)
    n, v = 72, []
    prof = ((.0, .235), (.10, .225), (.175, .235), (.205, .19), (.225, .10), (.235, .02), (.30, .0), (.40, .0), (.455, .005))
    for r, z in prof:
        for i in range(n):
            a = 2 * PI * i / n
            c = math.cos(a)
            k = max(0, r - .24) / .215
            z1 = z + .16 * k ** 1.4 * c * c * (1 if r > .24 else 0) - (.05 * math.exp(-(r * math.cos(a) / .06) ** 2) if z > .2 else 0) - .02 * k * abs(math.sin(a))
            v.append((r * c * .92, r * math.sin(a) * 1.08, z1))
    o = K.mesh("cwo", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .016
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    K.prim("torus", "cwb", K.pbr("cwbn", (.03, .012, .01), .5, coat=.3), E, loc=(0, 0, .045), scale=(.93, 1.08, 1.6), major_radius=.236, minor_radius=.013, major_segments=60)
    return E


# ---------------------------------------------------------------- wire and posts
class Line:
    """Telegraph posts from a to b with two wires on glass bells; pulse() sends light along them."""

    def __init__(self, a, b, n=8, h=2.7, ground=None, sag=.28, s=1., cut=False):
        wd, gl = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9), K.pbr("bel", (.10, .75, .60), .06, coat=1., emit=(.05, .9, .6), es=.35)
        cu = K.pbr("cwr", (.95, .38, .12), .25, 1., emit=(1, .22, .04), es=.5)
        a, b = Vector(a), Vector(b)
        self.W, d = ([], []), (b - a).normalized()
        sd = Vector((-d.y, d.x, 0)) * .42 * s
        T = []
        for i in range(n):
            p = a.lerp(b, i / (n - 1))
            z = ground(p.x, p.y) if ground else 0
            E = K.empty("po", (p.x, p.y, z))
            E.rotation_euler = (0, .03 * math.sin(i * 2.3), math.atan2(sd.y, sd.x))
            E.scale = (s,) * 3
            K.prim("cylinder", "p0", wd, E, loc=(0, 0, h / 2 - .2), radius=.065, depth=h + .4, vertices=20, bevel=.01)
            K.prim("cube", "p1", wd, E, loc=(0, -.05, h - .18), scale=(.52, .04, .05), bevel=.01, size=2)
            for q in (-1, 1):
                V.lathe("p2", [(.022, 0), (.055, .01), (.05, .05), (.036, .07), (.034, .11), (0, .125)], gl, E, n=24).location = (q * .42, -.05, h - .13)
            T.append((Vector((p.x, p.y, z + (h - .03) * s)), sd))
        for i in range(n - 1):
            for k, q in enumerate((-1, 1)):
                p, r = T[i][0] + T[i][1] * q, T[i + 1][0] + T[i + 1][1] * q
                P = [p.lerp(r, f) + Vector((0, 0, -4 * sag * f * (1 - f))) for f in (j / 10 for j in range(11))]
                if not (cut and i == n - 2):
                    K.tube("wr", P, .013 * s, cu)
                    self.W[k].extend(P[:-1])
        self.T = T
        self.B = [K.prim("ico_sphere", "pu", K.pbr("pul", (1, .8, .5), .4, emit=(1, .50, .14), es=5.), None, subdivisions=2, radius=.05 * s) for _ in range(12)]

    def pulse(self, t, on=1., sp=.45):
        for i, o in enumerate(self.B):
            P = self.W[i % 2]
            q = (t * sp * (1 if i % 2 else -1) + i / len(self.B)) % 1
            x = q * (len(P) - 1)
            j = min(int(x), len(P) - 2)
            o.location = P[j].lerp(P[j + 1], x - j)
            o.scale = (on * (.7 + .5 * math.sin(t * 23 + i)) + 1e-4,) * 3


def bolts(n=5, col=(1, .62, .30), es=5., r=.007):
    """Little lightnings. f(k, a, b, t): show the k-th one between two points."""
    m = K.pbr("blt%.2f" % r, col, .4, emit=col, es=es)
    N = 12
    O = [K.mesh("bl", [(0, 0, 0)] * (N * 4), [(j * 4 + q, j * 4 + (q + 1) % 4, (j + 1) * 4 + (q + 1) % 4, (j + 1) * 4 + q) for j in range(N - 1) for q in range(4)], m, smooth=False) for _ in range(n)]
    for o in O:
        o.visible_shadow = False

    def f(k, a, b, t, on=True, w=.16):
        a, b = Vector(a), Vector(b)
        rr = random.Random(int(t * 24 / 2) * 31 + k * 7)
        L = (b - a).length
        co = []
        for j in range(N):
            q = j / (N - 1)
            p = a.lerp(b, q) + Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-1, 1))) * w * L * math.sin(PI * q)
            for i in range(4):
                c = PI / 2 * i
                co += tuple(p + Vector((math.cos(c), .5 * math.cos(c), math.sin(c))) * r * (1.2 - .8 * q)) if on else (0, 0, -30)
        O[k].data.vertices.foreach_set("co", co)
        O[k].data.update()
    return f


# ---------------------------------------------------------------- the town
def planks(E, w, h, d, mat, n=None, y=0., z=0.):
    n = n or max(3, int(w / .22))
    for i in range(n):
        K.prim("cube", "pl", mat, E, loc=(-w / 2 + w * (i + .5) / n, y, z + h / 2), scale=(w / n / 2 - .006, d, h / 2), bevel=.006, size=2)


def house(loc, w=2.6, h=2.6, col=(.55, .16, .09), rot=0., lit=(1, .55, .20), front=.9, porch=True, seed=0):
    """A false front: from the street a palace, from the side a shed."""
    E = K.empty("hs", loc)
    E.rotation_euler.z = rot
    m, tr = K.pbr("hs%d" % seed, col, .85, bump=.5, bscale=7, col2=mix(col, (0, 0, 0), .35), cscale=2), K.pbr("hst", (.62, .50, .34), .8, bump=.3, bscale=9)
    planks(E, w, h + front, .05, m)
    K.prim("cube", "h0", m, E, loc=(0, 1.2, h / 2), scale=(w / 2 - .05, 1.15, h / 2), size=2)
    K.prim("cube", "h1", tr, E, loc=(0, -.05, h + front + .04), scale=(w / 2 + .10, .11, .06), bevel=.015, size=2)
    K.prim("cube", "h1", tr, E, loc=(0, -.05, h + front - .75), scale=(w / 2 + .05, .08, .035), bevel=.01, size=2)
    gl = K.pbr("wgl%d" % seed, lit, .3, emit=(lit[0], lit[1] * .7, lit[2] * .55), es=.85)
    for x in (-w * .30, w * .30):
        K.prim("cube", "h2", gl, E, loc=(x, -.055, h * .48), scale=(w * .115, .012, h * .15), size=2)
        for a, b, c, d in ((0, 0, .012, h * .15), (0, 0, w * .115, .012), (0, h * .16, w * .14, .025), (0, -h * .16, w * .14, .025)):
            K.prim("cube", "h3", tr, E, loc=(x + a, -.075, h * .48 + b), scale=(c, .014, d), size=2)
    K.prim("cube", "h4", K.pbr("hdr%d" % seed, mix(col, (0, 0, 0), .55), .7, bump=.4, bscale=6), E, loc=(0, -.06, h * .34), scale=(w * .125, .02, h * .34), bevel=.012, size=2)
    K.prim("uv_sphere", "h5", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(w * .09, -.095, h * .33), scale=(.03,) * 3)
    if porch:
        K.prim("cube", "h6", tr, E, loc=(0, -.62, .07), scale=(w / 2 + .1, .62, .05), bevel=.012, size=2)
        K.prim("cube", "h7", m, E, loc=(0, -.66, h * .84), rot=(.16, 0, 0), scale=(w / 2 + .15, .72, .03), bevel=.01, size=2)
        for q in (-1, 1):
            K.prim("cylinder", "h8", tr, E, loc=(q * (w / 2), -1.18, h * .40), radius=.045, depth=h * .82, vertices=20)
    return E


def railway(x0=-20, x1=20, y=-1.6, z=.02):
    st, wd = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("slp", (.10, .055, .035), .9, bump=.6, bscale=8)
    for q in (-.36, .36):
        K.prim("cube", "r0", st, None, loc=((x0 + x1) / 2, y + q, z + .09), scale=((x1 - x0) / 2, .025, .035), size=2)
    for i in range(int((x1 - x0) / .55)):
        K.prim("cube", "r1", wd, None, loc=(x0 + .55 * i, y, z + .025), scale=(.10, .58, .035), bevel=.01, size=2)


# ---------------------------------------------------------------- the things of the trade
def paper(L=200, w=.055):
    """The strip that comes out of the machine: f(points) lays it, marks and all."""
    m, ink = K.pbr("ppr", (.70, .58, .40), .9, sss=.15), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    o = K.mesh("pp", [(0, 0, 0)] * (2 * L), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(L - 1)], m)
    o.data.materials.append(ink)
    r = random.Random(4)
    i = 0
    o.modifiers.new("t", "SOLIDIFY").thickness = .003
    v, f = 0, []
    while i < L - 6:
        n = r.choice((1, 1, 3))
        f.append((i, i + n))
        i += n + 1 + (2 if r.random() < .3 else 0)
    k = K.mesh("pk", [(0, 0, 0)] * (4 * len(f)), [(4 * j, 4 * j + 1, 4 * j + 2, 4 * j + 3) for j in range(len(f))], ink, smooth=False)

    def lay(P, W, l0=0., l1=1.):
        """P(q) -> point, W(q) -> width direction, q 0..1; only l0..l1 is there."""
        co, G = [], []
        for i in range(L):
            q = lerp(l0, l1, i / (L - 1))
            p, d = Vector(P(q)), Vector(W(q)).normalized() * w / 2
            G.append((p, d))
            co += tuple(p - d) + tuple(p + d)
        o.data.vertices.foreach_set("co", co)
        o.data.update()
        co = []
        for a, b in f:
            (p, d), (p2, d2) = G[a], G[b]
            n = (p2 - p).cross(d)
            n = n.normalized() * .0035 if n.length > 1e-9 else Vector((0, 0, 0))
            for x, y in ((p, -d), (p, d), (p2, d2), (p2, -d2)):
                co += tuple(x + y * .45 - n)
        k.data.vertices.foreach_set("co", co)
        k.data.update()
    return o, lay


def jars(par=None, n=4):
    """The battery of the time: glass jars with blue vitriol, zinc and copper."""
    E = K.empty("bat", (0, 0, 0), par)
    gl, bl = K.pbr("jgl", (.75, .95, 1), .02, coat=1., alpha=.22), K.pbr("jbl", (.01, .18, .85), .05, coat=1., emit=(.01, .25, 1), es=.45)
    cu, zn, wd = K.pbr("cop2", (.80, .28, .10), .3, 1.), K.pbr("znc", (.6, .63, .68), .35, 1.), K.pbr("mhg", (.24, .05, .02), .25, coat=.9, bump=.3, bscale=6)
    K.prim("cube", "j0", wd, E, loc=(0, 0, .03), scale=(.115 * n + .03, .14, .03), bevel=.012, size=2)
    for i in range(n):
        x = (i - (n - 1) / 2) * .23
        V.lathe("j1", [(0, .062), (.090, .062), (.095, .08), (.095, .27), (.078, .30), (.082, .32)], gl, E, n=40).location.x = x
        K.prim("cylinder", "j2", bl, E, loc=(x, 0, .155), radius=.086, depth=.17, vertices=40)
        K.prim("cylinder", "j3", zn, E, loc=(x - .03, 0, .24), radius=.014, depth=.26, vertices=16)
        K.prim("cube", "j4", cu, E, loc=(x + .035, 0, .24), scale=(.004, .03, .13), size=2)
        if i < n - 1:
            K.tube("j5", [(x + .035, 0, .37), (x + .08, 0, .43), (x + .15, 0, .43), (x + .20, 0, .37)], .008, cu, E)
    return E


def cap(par=None, col=(.02, .06, .22)):
    """The cap of a railway telegraph boy."""
    E = K.empty("cp", (0, 0, 0), par)
    V.lathe("c0", [(.235, 0), (.24, .06), (.295, .13), (.265, .19), (0, .20)], K.pbr("cpb%.2f" % col[2], col, .6, sss=.1), E, n=60)
    K.prim("torus", "c3", K.pbr("cpr1", (.75, .04, .04), .5), E, loc=(0, 0, .035), major_radius=.240, minor_radius=.013, major_segments=60)
    K.prim("cylinder", "c1", K.pbr("sbk", (.018, .018, .025), .3, coat=.6), E, loc=(0, -.17, .008), rot=(.12, 0, 0), scale=(1, .8, 1), radius=.20, depth=.015, vertices=50)
    K.prim("uv_sphere", "c2", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, -.27, .115), rot=(.35, 0, 0), scale=(.045, .015, .045))
    return E


def burghi():
    import cast as C
    b = C.robot()
    c = cap(bpy.data.objects["b_head"])
    c.location, c.rotation_euler, c.scale = (0, .02, .325), (-.08, .08, 0), (1.0,) * 3
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad with the cap of the station; call S3.wear(z) after K.face()."""
    z = Q.ziad(loc, rot)
    bpy.context.view_layer.update()
    c = cap(None, (.35, .03, .03))
    for o in c.children:
        o.scale = tuple(q * .60 for q in o.scale)
        o.location *= .60
    S3.HATS[z.name] = (c, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .005, 1.80)))
    return z


# ---------------------------------------------------------------- the neighbours
KIND = dict(
    miner=dict(skin=(.78, .42, .28), cloth=(.42, .06, .04), pants=(.06, .09, .20), hair=(.42, .16, .04), w=1.05, h=1.0),
    miner2=dict(skin=(.62, .32, .20), cloth=(.10, .24, .14), pants=(.12, .08, .06), hair=(.06, .04, .035), w=.92, h=1.10),
    mason=dict(skin=(.42, .22, .13), cloth=(.62, .56, .46), pants=(.16, .10, .07), hair=(.03, .025, .025), w=1.0, h=1.05),
    sheriff=dict(skin=(.80, .44, .32), cloth=(.07, .10, .16), pants=(.20, .13, .08), hair=(.70, .66, .60), w=1.22, h=1.12),
    lady=dict(skin=(.80, .50, .38), cloth=(.22, .06, .30), pants=(.1, .1, .1), hair=(.30, .29, .32), w=.95, h=.98),
    clerk1=dict(skin=(.84, .56, .44), cloth=(.62, .60, .54), pants=(.10, .08, .10), hair=(.55, .20, .05), w=.90, h=1.05),
    clerk2=dict(skin=(.36, .19, .12), cloth=(.10, .28, .38), pants=(.09, .07, .06), hair=(.03, .025, .025), w=1.0, h=1.0))


class Folk:
    """One of the town: round, 1.45 tall, stands at z=0, faces -y. pose() every frame; hands go where they are told."""

    def __init__(self, kind, loc=(0, 0, 0), rot=0., s=1.):
        L = KIND[kind]
        self.k, w, h = kind, L["w"], L["h"]
        self.R = R = K.empty("fk", loc)
        R.rotation_euler.z, R.scale = rot, (s,) * 3
        self.B = B = K.empty("fkb", (0, 0, 0), R)
        sk, ha = K.pbr("fs" + kind, L["skin"], .5, sss=.25, coat=.1), K.pbr("fh" + kind, L["hair"], .6, bump=.6, bscale=36, coat=.15)
        cl, pa, lt = K.pbr("fc" + kind, L["cloth"], .8, bump=.35, bscale=60), K.pbr("fp" + kind, L["pants"], .85, bump=.4, bscale=45), K.pbr("fkl", (.07, .03, .015), .35, coat=.4)
        self.cl, self.sk = cl, sk
        go = K.pbr("gol", (1, .66, .22), .22, 1.)
        if kind == "lady":
            V.lathe("f0", [(.40, 0), (.39, .04), (.33, .24), (.25, .46), (.20, .60), (.235, .74), (.20, .86), (.09, .93)], cl, B, sy=.9, wave=.08)
            V.lathe("f1", [(.36, .05), (.31, .24), (.235, .46), (.205, .60)], K.pbr("apr", (.92, .90, .84), .8, sss=.2), B, sy=.9, wave=.08).scale = (.72, 1.03, 1)
        else:
            for q in (-1, 1):
                K.tube("f2", [(q * .115 * w, 0, .46 * h), (q * .13 * w, 0, .24), (q * .13 * w, 0, .06)], .088 * w, pa, B, taper=(1.25, 1, .92))
                K.prim("ico_sphere", "f3", lt, B, loc=(q * .135 * w, -.055, .055), scale=(.085, .155, .065), subdivisions=4)
            V.lathe("f4", [(.0, .34), (.17, .35), (.255, .45), (.275, .56), (.25, .70), (.205, .82), (.10, .90)], cl, B, sy=.88).scale = (w, w * .88 / .88, h)
            K.prim("torus", "f5", lt, B, loc=(0, 0, .47 * h), scale=(w, w * .9, 1.6), major_radius=.262, minor_radius=.020, major_segments=60)
            K.prim("cube", "f6", go, B, loc=(0, -.262 * w, .47 * h), scale=(.045, .012, .035), bevel=.008, size=2)
            if kind != "sheriff":
                for q in (-1, 1):                                                            # braces
                    K.tube("f7", [(q * .13 * w, -.225 * w, .50 * h), (q * .13 * w, -.232 * w, .66 * h), (q * .10 * w, -.13 * w, .845 * h)], .017, pa, B)
        self.H = H = K.empty("fkh", (0, -.01, (.90 if kind != "lady" else .92) * h), B)
        K.prim("ico_sphere", "f8", sk, H, loc=(0, 0, .22), scale=(.232, .215, .235), subdivisions=5)
        for q in (-1, 1):
            K.prim("uv_sphere", "f9", sk, H, loc=(q * .232, .02, .20), scale=(.03, .045, .058), segments=24, ring_count=16)
        K.prim("uv_sphere", "fn", K.pbr("fn" + kind, tuple(min(1, 1.12 * c) for c in L["skin"]), .4, sss=.4, coat=.2), H, loc=(0, -.235, .185), scale=(.050, .055, .045) if kind != "lady" else (.030, .040, .032), segments=28, ring_count=18)
        self.eyes = Z5.eyes(H, .058, .080, -.180, .262)
        self.brows = [K.tube("fb", [(-.048, 0, -.004), (0, -.014, .012), (.048, 0, -.004)], .015, ha, K.empty("fbe", (q * .085, -.215, .355), H)).parent for q in (-1, 1)]
        self.mouth = K.prim("uv_sphere", "fm", K.pbr("gmo", (.22, .01, .015), .4), H, loc=(0, -.196, .095), scale=(.045, .02, .012), segments=30, ring_count=18)
        r = random.Random(len(kind))
        if kind in ("miner", "mason"):                                                       # a beard to keep crumbs in
            for i in range(26):
                a, b = lerp(-1.25, 1.25, (i % 9) / 8), .5 * (i // 9)
                x = .20 * math.sin(a)
                K.prim("ico_sphere", "bd", ha, H, loc=(x * (1 - .2 * b), -.185 * math.cos(a) - .02, .10 - .085 * b - .05 * math.cos(a)), subdivisions=3, radius=r.uniform(.055, .072))
            self.mouth.location = (0, -.262, .075)
        if kind in ("miner", "miner2", "mason", "sheriff", "clerk1", "clerk2"):               # moustaches, by rank
            l = dict(sheriff=.33, clerk1=.17, clerk2=.12, miner2=.20).get(kind, .13)
            self.mo = K.empty("fmo", (0, -.238, .135), H)
            for q in (-1, 1):
                K.tube("ms", [(0, 0, 0), (q * l * .4, -.012, .012), (q * l * .8, .03, -.035 if kind != "sheriff" else -.005), (q * l * 1.08, .07, .015 if kind != "sheriff" else .075)], .034 if kind != "sheriff" else .044, ha, self.mo, taper=(.9, 1.15, .7, .12))
        if kind == "lady":
            K.prim("ico_sphere", "bn", ha, H, loc=(0, .06, .27), scale=(.222, .185, .218), subdivisions=5)
            K.prim("ico_sphere", "bn", ha, H, loc=(0, .10, .50), scale=(.105, .10, .095), subdivisions=5)
            for q in (-1, 1):
                K.tube("bh", [(0, -.11, .45), (q * .13, -.12, .41), (q * .215, .0, .29)], .038, ha, H, taper=(.6, 1, .7))
                K.prim("torus", "sg", go, H, loc=(q * .080, -.265, .235), rot=(PI / 2, 0, 0), major_radius=.060, minor_radius=.006, major_segments=40)
        else:
            K.prim("ico_sphere", "bk", ha, H, loc=(0, .045, .255), scale=(.232, .195, .205), subdivisions=5)
        self.lamp = None
        if kind.startswith("miner"):
            hm = K.pbr("hlm" + kind, (.95, .62, .08) if kind == "miner" else (.75, .16, .04), .35, coat=.6)
            V.lathe("hm", [(.265, 0), (.25, .02), (.245, .07), (.20, .15), (.11, .20), (0, .215)], hm, H, n=56).location = (0, .01, .355)
            V.lathe("hm", [(.24, .012), (.33, .0), (.335, .012), (.24, .03)], hm, H, n=56).location = (0, -.01, .355)
            K.prim("cylinder", "hm", go, H, loc=(0, -.235, .455), rot=(PI / 2 - .3, 0, 0), radius=.05, depth=.05, vertices=30)
            K.prim("uv_sphere", "hm", K.pbr("hml", (1, .8, .5), .3, emit=(1, .62, .22), es=5.), H, loc=(0, -.262, .462), scale=(.04, .015, .04))
        elif kind == "sheriff":
            cowhat(H, (0, .0, .375), 1.10, (.55, .42, .26))
            K.mesh("st", [(0, -.012, 0)] + [((.075 if i % 2 == 0 else .034) * math.sin(PI * i / 5), 0, (.075 if i % 2 == 0 else .034) * math.cos(PI * i / 5)) for i in range(10)], [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], go, B, smooth=False, loc=(.12, -.262, .73))
        elif kind == "mason":
            V.lathe("fc", [(.24, 0), (.245, .05), (.22, .12), (.10, .17), (0, .175)], pa, H, n=50).location = (0, .02, .37)
            K.prim("cylinder", "fc", pa, H, loc=(0, -.17, .385), rot=(.15, 0, 0), scale=(1, .75, 1), radius=.17, depth=.016, vertices=40)
        elif kind.startswith("clerk"):                                                        # a green eyeshade
            K.prim("cylinder", "vs", K.pbr("vsr", (.03, .62, .22), .1, coat=1., alpha=.75), H, loc=(0, -.17, .375), rot=(.35, 0, 0), scale=(1, .8, 1), radius=.21, depth=.012, vertices=50)
            K.prim("torus", "vs", lt, H, loc=(0, .01, .375), major_radius=.232, minor_radius=.016, major_segments=60)
        self.w, self.h, self.A = w, h, []
        for q in (-1, 1):
            o = K.mesh("ar", [(0, 0, 0)] * (9 * 14), [(j * 14 + i, j * 14 + (i + 1) % 14, (j + 1) * 14 + (i + 1) % 14, (j + 1) * 14 + i) for j in range(8) for i in range(14)], cl, B)
            hd = K.empty("hd", (0, 0, 0), B)
            K.prim("ico_sphere", "h0", sk, hd, scale=(.066, .060, .072), subdivisions=4)
            K.tube("h1", [(-q * .02, -.03, .03), (-q * .055, -.055, .07)], .024, sk, hd, taper=(1, .8))
            for k in range(3):
                K.tube("h2", [((k - 1) * .036, -.02, .045), ((k - 1) * .042, -.045, .085), ((k - 1) * .040, -.075, .080)], .023, sk, hd, taper=(1, 1, .8))
            self.A.append((q, o, hd))

    def pose(self, t, look=(0, 0), wide=0., brow=0., yaw=0., nod=0., tilt=0., lean=0., talk=0., blink=9., a=None, b=None, bob=0.):
        """a, b = hands (x, y, z) for the screen-right (+x) and the -x hand, in body space; None = hanging down."""
        self.B.rotation_euler = (lean, .015 * math.sin(t * 1.7 + len(self.k)), 0)
        self.B.scale = (1 + .012 * math.sin(t * 2.4), 1 + .012 * math.sin(t * 2.4), 1 + bob)
        self.H.rotation_euler = (nod, tilt, yaw)
        Z5.look(self.eyes, look[0], look[1], .058, blink, wide)
        for e, q in zip(self.brows, (-1, 1)):
            e.rotation_euler = (0, q * .5 * brow, 0)
            e.location.z = .355 + .03 * wide
        self.mouth.scale = (.045 - .008 * talk, .02, .010 + .036 * talk)
        for (q, o, hd), P in zip(self.A, (b, a)):
            S = Vector((q * .215 * self.w, 0, .765 * self.h))
            P = Vector(P) if P is not None else Vector((q * .36 * self.w, -.06, .43 + .01 * math.sin(t * 2 + q)))
            d = P - S
            L = max(.38, d.length * 1.04)
            m = S + d / 2 + Vector((q * .55, .25, -.80)).normalized() * math.sqrt(max(1e-4, (L / 2) ** 2 - (d.length / 2) ** 2))
            co = []
            for j in range(9):
                f = j / 8
                p = S * (1 - f) ** 2 + (m * 2 - (S + P) / 2) * 2 * f * (1 - f) + P * f * f
                g = ((m * 2 - (S + P) / 2) - S) * (1 - f) + (P - (m * 2 - (S + P) / 2)) * f
                g.normalize()
                u = g.cross(Vector((0, 1, .01))).normalized()
                v = g.cross(u)
                r = lerp(.078, .054, f) * (1.12 if j == 8 else 1)
                for i in range(14):
                    c = 2 * PI * i / 14
                    co += tuple(p + (u * math.cos(c) + v * math.sin(c)) * r)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
            hd.location = P
            hd.rotation_euler = (g.to_track_quat("Z", "X")).to_euler() if g.length else (0, 0, 0)


def bird(loc=(0, 0, 0), s=1., col=(.95, .55, .08), seed=0):
    """A small lark that is all chest."""
    E = K.empty("brd", loc)
    E.scale = (s,) * 3
    m, d = K.pbr("bd%d" % seed, col, .7, bump=.4, bscale=40, sss=.1), K.pbr("bdd%d" % seed, mix(col, (.05, .03, .1), .6), .7, bump=.5, bscale=30)
    K.prim("ico_sphere", "b0", m, E, loc=(0, 0, .13), scale=(.095, .115, .105), subdivisions=5)
    H = K.empty("bh", (0, -.045, .235), E)
    K.prim("ico_sphere", "b1", m, H, scale=(.075, .075, .072), subdivisions=5)
    og = K.pbr("bdb", (1, .35, .03), .4, coat=.4)
    J = [K.empty("bj", (0, -.065, -.005), H) for _ in range(2)]
    for e, z in zip(J, (.006, -.006)):
        K.prim("cone", "b2", og, e, loc=(0, -.025, z), rot=(PI / 2, 0, 0), scale=(1, .5, 1), radius1=.020, radius2=.001, depth=.055, vertices=20)
    W_ = []
    for q in (-1, 1):
        w = K.empty("bw", (q * .085, 0, .17), E)
        K.prim("ico_sphere", "b3", d, w, loc=(q * .008, .03, -.03), scale=(.022, .095, .055), subdivisions=4)
        W_.append((q, w))
        for a in (-.5, 0, .5):
            K.tube("b4", [(q * .035, 0, .04), (q * .035, -.005, .004), (q * .035 + .03 * math.sin(a), -.035, .002)], .005, og, E)
    for k in (-1, 0, 1):
        K.prim("cube", "b5", d, E, loc=(.02 * k, .155, .12), rot=(.25, 0, -.2 * k), scale=(.018, .07, .005), bevel=.004, size=2)
    for k in range(3):
        K.tube("b6", [(0, .0, .06), (.01 * (k - 1), .015, .10), (.03 * (k - 1), .045, .12)], .007, d, H, taper=(1, .3))
    ey = Z5.eyes(H, .022, .036, -.052, .022)

    def f(t, sing=0., hop=0., look=(0, 0), blink=9.):
        s1 = sing * (.5 + .5 * math.sin(t * 19))
        J[0].rotation_euler.x, J[1].rotation_euler.x = -.35 * s1, .45 * s1
        H.rotation_euler = (-.45 * sing, .1 * math.sin(t * 3), .2 * math.sin(t * 2.1))
        E.location.z = loc[2] + hop * abs(math.sin(t * 9)) * .06 * s
        for q, w in W_:
            w.rotation_euler = (0, -q * (.15 + .5 * sing * abs(math.sin(t * 13))), 0)
        Z5.look(ey, look[0], look[1], .022, blink, .3)
    return E, f


def notes(n=9, col=(1, .72, .18)):
    """Music in the air. f(t, at, on)."""
    m = K.pbr("nte", col, .4, emit=col, es=1.3)
    O = []
    for i in range(n):
        E = K.empty("nt")
        K.prim("uv_sphere", "n0", m, E, loc=(-.03, 0, 0), rot=(0, .4, 0), scale=(.034, .018, .025), segments=20, ring_count=14)
        K.prim("cube", "n1", m, E, loc=(0, 0, .07), scale=(.005, .005, .07), size=2)
        if i % 2:
            K.prim("uv_sphere", "n0", m, E, loc=(.07, 0, .012), rot=(0, .4, 0), scale=(.034, .018, .025), segments=20, ring_count=14)
            K.prim("cube", "n1", m, E, loc=(.10, 0, .082), scale=(.005, .005, .07), size=2)
            K.prim("cube", "n2", m, E, loc=(.05, 0, .146), rot=(0, -.12, 0), scale=(.055, .006, .011), size=2)
        else:
            K.tube("n3", [(0, 0, .14), (.03, 0, .11), (.035, 0, .07)], .007, m, E, taper=(1.4, 1, .3))
        O.append((E, i))

    def f(t, at, on=1., s=1.):
        for E, i in O:
            q = (t * .55 + i / n) % 1
            a = Vector(at[i % len(at)])
            E.location = a + Vector((.35 * math.sin(i * 2.4 + q * 4), .1 * math.sin(i), .15 + 1.05 * q)) * s
            E.rotation_euler = (0, .4 * math.sin(q * 7 + i), 0)
            E.scale = (on * s * math.sin(PI * min(1, q * 1.1)) ** .6 + 1e-4,) * 3
    return f


def street(n=3, seed=1):
    """Both sides of the only street. Houses look at the middle."""
    C_ = ((.45, .14, .08), (.10, .24, .28), (.50, .30, .07), (.22, .10, .26), (.14, .24, .12), (.46, .20, .18))
    r = random.Random(seed)
    for i in range(n):
        for q in (-1, 1):
            k = 2 * i + (q > 0)
            house((q * (4.3 + r.uniform(0, .4)), 2.8 + 3.7 * i, 0), 2.9, r.uniform(2.1, 2.7), C_[(k + seed) % 6], -q * PI / 2 + q * .22, seed=10 + k)
