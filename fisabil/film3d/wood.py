"""Kit of film 7: end-grain wood with real rings, the old bristlecone pine and its stump, an autumn forest, two detectives.

Colours: red and gold leaves, honey wood, deep teal shadows."""
import math
import random

import bpy
import cast as C
import kit as K
import space3 as S3
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp


# ---------------------------------------------------------------- wood
def rings(name, n=26., light=(.86, .52, .22), dark=(.30, .105, .030), wob=.10, seed=0., axis="Z", rough=.55, coat=.25, off=(0, 0), glow=None, es=0., bump=.35):
    """End grain: n rings per unit of radius round the local axis, pale in spring, dark at the end of summer, no two of the same width.
    glow = (radius, width, colour): one ring that shines."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value, b.inputs["Coat Weight"].default_value = rough, coat
    tc = N("ShaderNodeTexCoord")
    mp = N("ShaderNodeMapping")
    mp.inputs["Location"].default_value = {"Z": (off[0], off[1], 0), "Y": (off[0], 0, off[1]), "X": (0, off[0], off[1])}[axis]
    mp.inputs["Scale"].default_value = {"Z": (1, 1, 0), "Y": (1, 0, 1), "X": (0, 1, 1)}[axis]
    L(tc.outputs["Object"], mp.inputs["Vector"])

    def math_(op, a, c=None):
        q = N("ShaderNodeMath")
        q.operation = op
        for i, x in enumerate((a, c)):
            if x is None:
                continue
            if isinstance(x, (int, float)):
                q.inputs[i].default_value = x
            else:
                L(x, q.inputs[i])
        return q.outputs[0]
    ln = N("ShaderNodeVectorMath")
    ln.operation = "LENGTH"
    L(mp.outputs[0], ln.inputs[0])
    r = ln.outputs["Value"]
    ns = N("ShaderNodeTexNoise")                                                         # the tree was never perfectly round
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 1.7, 2
    mv = N("ShaderNodeMapping")
    mv.inputs["Location"].default_value = (seed * 3.1, seed, 0)
    L(mp.outputs[0], mv.inputs["Vector"])
    L(mv.outputs[0], ns.inputs["Vector"])
    r1 = math_("ADD", r, math_("MULTIPLY", math_("SUBTRACT", ns.outputs[0], .5), wob * 2))
    w1 = N("ShaderNodeTexNoise")                                                         # fat years and thin years
    w1.noise_dimensions = "1D"
    w1.inputs["Scale"].default_value, w1.inputs["Detail"].default_value = n / 5, 1
    L(math_("ADD", r1, seed), w1.inputs["W"])
    fr = math_("FRACT", math_("ADD", math_("MULTIPLY", r1, n), math_("MULTIPLY", w1.outputs[0], 2.4)))
    cr = N("ShaderNodeValToRGB")
    e = cr.color_ramp.elements
    e[0].position, e[0].color = 0., (*light, 1)
    e[1].position, e[1].color = .985, (*dark, 1)
    x = e.new(.58)
    x.color = (*lerp(light, dark, .22), 1)
    x = e.new(1.)
    x.color = (*light, 1)
    L(fr, cr.inputs[0])
    gr = N("ShaderNodeTexNoise")                                                         # large soft stains
    gr.inputs["Scale"].default_value = 2.3
    L(tc.outputs["Object"], gr.inputs["Vector"])
    mx = N("ShaderNodeMix")
    mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
    mx.inputs["Factor"].default_value = .55
    st = N("ShaderNodeValToRGB")
    st.color_ramp.elements[0].position, st.color_ramp.elements[1].position = .3, .7
    st.color_ramp.elements[0].color, st.color_ramp.elements[1].color = (.62, .45, .36, 1), (1.1, 1.05, .95, 1)
    L(gr.outputs[0], st.inputs[0])
    L(cr.outputs[0], mx.inputs[6])
    L(st.outputs[0], mx.inputs[7])
    L(mx.outputs[2], b.inputs["Base Color"])
    bp = N("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = bump, .02
    L(math_("SUBTRACT", 1., math_("POWER", fr, 4.)), bp.inputs["Height"])
    L(bp.outputs[0], b.inputs["Normal"])
    if glow:
        g = math_("SUBTRACT", 1., math_("MINIMUM", 1., math_("DIVIDE", math_("ABSOLUTE", math_("SUBTRACT", r1, glow[0])), glow[1])))
        b.inputs["Emission Color"].default_value = (*glow[2], 1)
        k = math_("MULTIPLY", g, es)
        L(k, b.inputs["Emission Strength"])
        m["g"] = k.node.name
    return m


def ring_glow(m, es):
    m.node_tree.nodes[m["g"]].inputs[1].default_value = es


def bark(name="brk", col=(.17, .075, .035), col2=(.33, .16, .075), s=5.):
    return K.pbr(name, col, .92, bump=1., bscale=s, col2=col2, cscale=s * .7)


def slab(par=None, r=1., h=.16, n=22., seed=1., loc=(0, 0, 0), rot=(0, 0, 0), wob=.07, glow=None, es=0., gear=.05, light=(.86, .52, .22), dark=(.30, .105, .030)):
    """A slice of trunk: bark round the edge, rings on both faces. Returns (empty, wood material)."""
    E = K.empty("slab", loc, par)
    E.rotation_euler = rot
    m = rings("sw%.1f%.2f" % (seed, r), n / r, seed=seed, wob=wob * r, glow=glow, es=es, light=light, dark=dark)
    q, N_ = random.Random(seed), 120
    ph = [q.uniform(0, 6.3) for _ in range(5)]

    def R(a):
        return r * (1 + gear * sum(math.sin((k + 2) * a + ph[k]) / (k + 1.4) for k in range(5)))
    v, f = [], []
    for z in (0, h):
        for j in range(1, 13):
            for i in range(N_):
                a = 2 * PI * i / N_
                v.append((R(a) * .965 * j / 12 * math.cos(a), R(a) * .965 * j / 12 * math.sin(a), z))
        c = len(v)
        v.append((0, 0, z))
        o = c - 12 * N_
        for i in range(N_):
            t = (c, o + i, o + (i + 1) % N_)
            f.append(t if z else t[::-1])
            for j in range(11):
                p = (o + j * N_ + i, o + (j + 1) * N_ + i, o + (j + 1) * N_ + (i + 1) % N_, o + j * N_ + (i + 1) % N_)
                f.append(p if z else p[::-1])
    K.mesh("slw", v, f, m, E, smooth=False)
    b = bark("brk%.1f" % seed)
    v = []
    for q_, z in ((.955, h + .004), (1.02, h * .97), (1.05, h * .5), (1.02, h * .03), (.955, -.004)):
        for i in range(N_):
            a = 2 * PI * i / N_
            k = R(a) * q_ * (1 + (.035 * K.fbm(math.cos(a) * 9, math.sin(a) * 9, z * 6 + seed, 3) if q_ > 1 else 0))
            v.append((k * math.cos(a), k * math.sin(a), z))
    K.mesh("slb", v, [((j + 1) * N_ + i, (j + 1) * N_ + (i + 1) % N_, j * N_ + (i + 1) % N_, j * N_ + i) for j in range(4) for i in range(N_)], b, E)
    return E, m


def stump(loc=(0, 0, 0), r=.62, h=.46, seed=3., n=30.):
    """What is left of the old one: roots like fingers and a round face with five thousand years on it."""
    E = K.empty("stp", loc)
    S, m = slab(E, r, .05, n, seed, (0, 0, h - .05), wob=.05, gear=.07)
    q, N_ = random.Random(seed), 120
    ph = [q.uniform(0, 6.3) for _ in range(5)]
    b = bark("brs", (.22, .11, .055), (.42, .23, .11), 4.)
    v, M = [], 22
    for j in range(M):
        z = h * (1 - j / (M - 1)) - .02
        u = j / (M - 1)
        for i in range(N_):
            a = 2 * PI * i / N_
            R = r * (1 + .07 * sum(math.sin((k + 2) * a + ph[k]) / (k + 1.4) for k in range(5)))
            k = R * (1 + .75 * u ** 3 * (.45 + .55 * math.cos(6 * a + 1.5 * math.sin(a) + seed) ** 2)) * (1 + .06 * K.fbm(math.cos(a) * 5, math.sin(a) * 5, z * 1.3, 4))
            v.append((k * math.cos(a), k * math.sin(a), z - .10 * u ** 6))
    K.mesh("sts", v, [((j + 1) * N_ + i, (j + 1) * N_ + (i + 1) % N_, j * N_ + (i + 1) % N_, j * N_ + i) for j in range(M - 1) for i in range(N_)], b, E)
    return E, m


def oldbark():
    """Wood that has stood in the wind for thousands of years: grey-brown, furrowed from top to bottom."""
    m = bpy.data.materials.get("elderbark")
    if not m:
        m = K.pbr("elderbark", (.17, .115, .065), .95)
        nt = m.node_tree
        N, L = nt.nodes.new, nt.links.new
        b, tc, mp, n, r, bp = nt.nodes["Principled BSDF"], N("ShaderNodeTexCoord"), N("ShaderNodeMapping"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB"), N("ShaderNodeBump")
        mp.inputs["Scale"].default_value = (16, 16, 1.1)
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 1.6, 6
        e = r.color_ramp.elements
        e[0].position, e[0].color, e[1].position, e[1].color = .38, (.050, .030, .018, 1), .64, (.30, .215, .125, 1)
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 1., .05
        L(tc.outputs["Object"], mp.inputs[0])
        L(mp.outputs[0], n.inputs["Vector"])
        L(n.outputs[0], r.inputs[0])
        L(n.outputs[0], bp.inputs["Height"])
        L(r.outputs[0], b.inputs["Base Color"])
        L(bp.outputs[0], b.inputs["Normal"])
    return m


def bristle(loc=(0, 0, 0), s=1., seed=1, rot=0., green=True):
    """An old bristlecone: a twisted, half bare trunk that has argued with the wind for four thousand years."""
    E = K.empty("bri", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    q = random.Random(seed)
    w = oldbark()
    d = K.pbr("brd", (.20, .09, .045), .9, bump=1., bscale=6)
    nd = [K.pbr("brn%d" % i, c, .85, sss=.15) for i, c in enumerate(((.05, .17, .10), (.09, .26, .11), (.03, .12, .11)))]
    T = []
    for k in range(6):                                                                   # strands that wind round each other
        a0 = 2 * PI * k / 6
        P = []
        for j in range(9):
            z = 2.3 * j / 8
            a = a0 + 1.5 * j / 8
            rr = .26 * (1 - .55 * j / 8) + .28 * math.exp(-j * .9)
            P.append((.25 * math.sin(z * 1.5) + rr * math.cos(a), .10 * math.sin(z * 2) + rr * math.sin(a), z - (.45 if j == 0 else .06)))
        K.tube("br", P, .20, w if k % 3 else d, E, [1.15, 1, .95, .9, .8, .7, .62, .5, .34])
        T.append(P)
    B = []
    for k in range(9):
        P = T[k % 6]
        a = q.uniform(0, 2 * PI)
        p = Vector(P[4 + k % 5])
        dr = Vector((math.cos(a), .7 * math.sin(a), q.uniform(.15, .8)))
        L_ = q.uniform(.55, 1.15)
        pts = [p, p + dr * .35 * L_, p + dr * .7 * L_ + Vector((0, 0, .16)), p + dr * L_ + Vector((q.uniform(-.1, .1), 0, .30))]
        K.tube("br", pts, .085, w if k % 2 else d, E, [1, .75, .5, .12])
        B.append(pts)
    if green:
        for k, pts in enumerate(B):
            if k % 4 == 3:
                continue                                                                 # some arms died a thousand years ago
            for i in range(5):
                c = pts[2].lerp(pts[3], q.random() * 1.2) + Vector((q.uniform(-.16, .16), q.uniform(-.14, .14), q.uniform(-.02, .16)))
                o = K.prim("ico_sphere", "brl", nd[(k + i) % 3], E, loc=c, scale=(1, 1, .72), subdivisions=4, radius=q.uniform(.12, .21))
                for v in o.data.vertices:
                    v.co *= 1 + .34 * K.fbm(v.co.x * 13, v.co.y * 13, v.co.z * 13 + k + i, 3)
    return E


# ---------------------------------------------------------------- autumn
LEAF = ((.85, .12, .02), (1, .42, .03), (.95, .24, .02), (1, .62, .07), (.62, .04, .03))


def tree(loc, s=1., seed=1, col=None, trunk=(.10, .05, .035), tall=1.):
    """A round, red autumn tree with a crooked leg."""
    q = random.Random(seed)
    E = K.empty("tr", loc)
    E.scale = (s, s, s * tall)
    c = col or LEAF[seed % 5]
    m = [K.pbr("lf%.2f%.2f%d" % (c[0], c[1], i), tuple(min(1, x * (.72 + .28 * i)) for x in c), .8, sss=.25, bump=.5, bscale=16) for i in range(2)]
    t = K.pbr("trk%.2f" % trunk[0], trunk, .9, bump=.8, bscale=7)
    b = q.uniform(-.2, .2)
    K.tube("t", [(0, 0, -.1), (b * .5, 0, .8), (b, .05, 1.6), (b * .6, 0, 2.5)], .15, t, E, [1.4, .9, .8, .5])
    for i in range(3):
        a = 2.1 * i + q.random()
        K.tube("t", [(b, .03, 1.3 + .2 * i), (b + .35 * math.cos(a), .35 * math.sin(a), 1.8 + .2 * i), (b + .7 * math.cos(a), .7 * math.sin(a), 2.3 + .2 * i)], .06, t, E, [1, .8, .4])
    for i in range(9):
        a = 2.4 * i
        rr = .0 if i == 0 else .62 + .16 * q.random()
        o = K.prim("ico_sphere", "t", m[i % 2], E, loc=(b + rr * math.cos(a), rr * math.sin(a), 2.45 + .09 * i + (.35 if i == 0 else 0) - .3 * (i % 2)), scale=(1, 1, .82), subdivisions=4, radius=q.uniform(.52, .74))
        for v in o.data.vertices:
            v.co *= 1 + .20 * K.fbm(v.co.x * 4 + i, v.co.y * 4, v.co.z * 4 + seed, 3)
    return E


def forest(n=26, seed=1, r0=5., r1=17., h=None, back=True, cols=None):
    q = random.Random(seed)
    for i in range(n):
        a = (q.uniform(.06, .94) if back else q.uniform(0, 2)) * PI
        r = r0 + (r1 - r0) * (i / n) ** .8 + q.uniform(0, 1)
        x, y = r * 1.15 * math.cos(a), r * math.sin(a)
        tree((x, y, (h(x, y) if h else 0) - .05), q.uniform(.85, 1.5), seed * 50 + i, cols[i % len(cols)] if cols else None, tall=q.uniform(.95, 1.35))


class Leaves:
    """Leaves on their way down; every one of them takes its time."""

    def __init__(self, n, box, seed=1, size=.055, fall=.42):
        q = random.Random(seed)
        self.box, self.fall, self.O = box, fall, []
        ms = [K.pbr("fl%d" % i, c, .6, sss=.3) for i, c in enumerate(LEAF)]
        for i in range(n):
            v = [(0, -1.1, 0), (.42, -.55, .10), (.62, .10, .14), (.34, .62, .08), (0, 1.0, 0), (-.34, .62, .08), (-.62, .10, .14), (-.42, -.55, .10)]
            o = K.mesh("fl", [tuple(c * size * q.uniform(.8, 1.2) for c in p) for p in v], [(0, 1, 7), (1, 2, 6, 7), (2, 3, 5, 6), (3, 4, 5)], ms[i % 5], None, smooth=False)
            self.O.append((o, [q.random() for _ in range(5)]))

    def move(self, t, wind=.35):
        (x0, x1), (y0, y1), (z0, z1) = self.box
        for o, q in self.O:
            k = (t * self.fall * (.7 + .6 * q[3]) / (z1 - z0) + q[2]) % 1
            s = math.sin(t * 2.2 + q[0] * 9)
            o.location = (x0 + (x1 - x0) * ((q[0] + wind * t / (x1 - x0)) % 1) + .22 * s, y0 + (y1 - y0) * q[1], z1 - (z1 - z0) * k)
            o.rotation_euler = (1.0 * s + q[4] * 6, .9 * math.cos(t * 1.7 + q[1] * 9), t * (q[3] - .5) * 3 + q[4] * 9)


def litter(n, box, h=None, seed=5, size=.06, avoid=0.):
    """Leaves that have already arrived."""
    q = random.Random(seed)
    ms = [K.pbr("fl%d" % i, c, .6, sss=.3) for i, c in enumerate(LEAF)]
    for k in range(5):
        v, f = [], []
        for i in range(n // 5):
            x, y = q.uniform(*box[0]), q.uniform(*box[1])
            if math.hypot(x, y) < avoid:
                continue
            a, s, z = q.uniform(0, 6.3), size * q.uniform(.7, 1.3), (h(x, y) if h else 0) + .012 + .02 * q.random()
            b = len(v)
            tl = q.uniform(-.5, .5)
            for px, py in ((0, -1), (.6, 0), (0, 1), (-.6, 0)):
                v.append((x + s * (px * math.cos(a) - py * math.sin(a)), y + s * (px * math.sin(a) + py * math.cos(a)), z + s * tl * px + (.02 if px else 0)))
            f.append((b, b + 1, b + 2, b + 3))
        K.mesh("lt", v, f, ms[k], None, smooth=False)


def ground(seed=1., flat=4., size=(60, 60), amp=1., col=(.16, .085, .045), col2=(.28, .12, .035), n=170):
    g = K.pbr("grd%.1f" % seed, col, .95, bump=.8, bscale=7, col2=col2, cscale=1.4)

    def h(x, y):
        k = ease(seg(math.hypot(x, y), flat, flat + 12))
        return amp * k * (1.8 * K.fbm(x * .07 + seed * 3, y * .07, 0, 4) + .5) + .05 * K.fbm(x * .5, y * .5, seed, 3)
    K.terrain("gd", g, size, n, h)
    return h


def peaks(seed=1, y=30, col=(.10, .16, .26), snow_=(.85, .90, 1), n=7, tall=9.):
    """A row of mountains with sugar on top."""
    q = random.Random(seed)
    m, s = K.pbr("pk%.2f" % col[0], col, .95, bump=.6, bscale=1.2), K.pbr("pks", snow_, .8, sss=.1)
    for i in range(n):
        x, hh, w = -26 + 52 * i / (n - 1) + q.uniform(-2, 2), tall * q.uniform(.6, 1.15), q.uniform(5, 8)
        N_, M = 60, 26
        v = [(x, y + i % 3 * 2, hh - .85)]
        for j in range(1, M):
            u = j / (M - 1)
            for k in range(N_):
                a = 2 * PI * k / N_
                rr = w * u * (1 + .30 * K.fbm(math.cos(a) * 1.6 + i * 5, math.sin(a) * 1.6, u * 1.5, 4))
                v.append((x + rr * math.cos(a), y + i % 3 * 2 + rr * math.sin(a) * .7, hh * (1 - u ** .85) - .4 + .5 * K.fbm(rr * math.cos(a), rr * math.sin(a), i, 3) * u))
        f = [(0, 1 + k, 1 + (k + 1) % N_) for k in range(N_)] + [(1 + j * N_ + k, 1 + (j + 1) * N_ + k, 1 + (j + 1) * N_ + (k + 1) % N_, 1 + j * N_ + (k + 1) % N_) for j in range(M - 2) for k in range(N_)]
        o = K.mesh("pk", v, f, m, None)
        o.data.materials.append(s)
        for p in o.data.polygons:
            c = p.center
            if c.z > hh * (.56 + .10 * math.sin(math.atan2(c.y - y, c.x - x) * 7)):
                p.material_index = 1


def lights(k=1., tgt=(0, 0, 1), key=(1, .70, .40), rim=(.20, .62, .85)):
    """Low autumn sun from the left, teal shade from the right."""
    K.light("AREA", (-3.4, -3.6, 3.2), 190 * k, key, 1.3, tgt)
    K.light("AREA", (3.8, -2.2, 2.6), 75 * k, rim, 1.6, tgt)
    K.light("AREA", (1.8, 3.6, 3.4), 170 * k, (1, .52, .20), 1.2, tgt)


def night(k=1., tgt=(0, 0, .8)):
    """Teal moonlight on a mountain."""
    K.world((.012, .045, .070), 1.1 * k)
    K.light("SUN", (-4, 6, 7), 1.5 * k, (.45, .80, 1), .03, tgt)
    K.light("AREA", (3.6, -4.0, 3.4), 70 * k, (.40, .75, 1), 1.6, tgt)
    K.light("AREA", (-3.0, 2.6, 2.8), 130 * k, (.30, .85, .95), 1.2, tgt)
    q = random.Random(9)
    m = K.pbr("st7", (.8, .9, 1), .5, emit=(.8, .9, 1), es=2.2)
    for i in range(130):
        a, e = q.uniform(.05, .95) * PI, q.uniform(.03, .75)
        K.prim("ico_sphere", "s", m, None, loc=(48 * math.cos(a) * math.cos(e), 48 * math.sin(a) * math.cos(e), 48 * math.sin(e)), subdivisions=1, radius=q.uniform(.05, .13))


# ---------------------------------------------------------------- the detectives
def fedora(par=None, col=(.42, .20, .05), band=(.02, .10, .12)):
    """A felt hat that has seen things."""
    E = K.empty("fdr", (0, 0, 0), par)
    m = K.pbr("fdm%.2f" % col[0], col, .85, bump=.2, bscale=60, sss=.05)
    n, v = 72, []
    prof = ((0, .19), (.09, .20), (.165, .215), (.198, .18), (.215, .10), (.228, .02), (.27, 0), (.34, .0), (.375, .008))
    for r, z in prof:
        for i in range(n):
            a = 2 * PI * i / n
            c, s = math.cos(a), math.sin(a)
            k = max(0, r - .23) / .145
            z1 = z - (.065 * math.exp(-(r * c / .055) ** 2) * (.6 - .4 * s) if z > .17 else 0) - .05 * k * max(0, -s) + .055 * k * max(0, s) + .02 * k * abs(c)
            v.append((r * c * (.94 - (.10 if z > .15 and s < -.3 else 0)), r * s * 1.05, z1))
    o = K.mesh("c0", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .014
    o.modifiers.new("s", "SUBSURF").render_levels = 1
    K.prim("torus", "c1", K.pbr("fdb%.2f" % band[2], band, .5, coat=.3), E, loc=(0, 0, .050), scale=(.94, 1.05, 2.4), major_radius=.226, minor_radius=.012, major_segments=60)
    return E


def stalker(par=None):
    """Burghi's hat: two peaks, because evidence may come from behind."""
    E = K.empty("stk", (0, 0, 0), par)
    a, b = K.pbr("sta", (.62, .15, .05), .85, bump=.3, bscale=30), K.pbr("stb", (.05, .20, .19), .85, bump=.3, bscale=30)
    V.lathe("c0", [(.262, -.01), (.268, .06), (.235, .15), (.15, .21), (.05, .235), (0, .238)], a, E, n=64)
    for i, r in enumerate((0, PI)):
        q = K.empty("c", (0, 0, 0), E)
        q.rotation_euler = (0, 0, r)
        K.prim("cylinder", "c1", b, q, loc=(0, -.225, .0), rot=(.28, 0, 0), scale=(1.05, .72, 1), radius=.19, depth=.018, vertices=50, bevel=.006)
    for s in (-1, 1):                                                                    # the two flaps, tied on top
        K.prim("uv_sphere", "c2", b, E, loc=(.215 * s, 0, .075), rot=(0, .30 * s, 0), scale=(.040, .125, .085))
    for s in (-1, 1):
        K.prim("torus", "c3", K.pbr("stg", (1, .62, .10), .6), E, loc=(.035 * s, 0, .255), rot=(PI / 2, .5 * s, 0), scale=(1.3, .8, 1), major_radius=.028, minor_radius=.010, major_segments=24)
    return E


def glass(par=None, r=.13):
    """The magnifying glass (handle along -z, lens centre at the origin)."""
    E = K.empty("mag", (0, 0, 0), par)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "m", go, E, rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.014, major_segments=60)
    K.prim("cylinder", "m", K.pbr("lns7", (.75, .92, 1), .02, coat=1., alpha=.16), E, rot=(PI / 2, 0, 0), radius=r, depth=.008, vertices=50)
    K.prim("cylinder", "m", K.pbr("mgh", (.35, .06, .03), .35, coat=.6), E, loc=(0, 0, -r - .12), radius=.02, depth=.2, vertices=24, bevel=.006)
    return E


def burghi():
    b = C.robot()
    c = stalker(bpy.data.objects["b_head"])
    c.location, c.rotation_euler = (0, .03, .350), (-.16, .06, 0)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the hat; call S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m = K.pbr("z_shirt7", (.10, .30, .32), .8, bump=.07, bscale=90)                      # a teal shirt against the red leaves
    for o in bpy.data.objects:
        if o.type == "MESH" and "shirt" in o.name.lower():
            for sl in o.material_slots:
                sl.material = m
    bpy.context.view_layer.update()
    c = fedora(None)
    for o in c.children:
        o.scale = tuple(q * .70 for q in o.scale)
        o.location *= .70
    S3.HATS[z.name] = (c, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .005, 1.79)))
    return z


def hold(E, z=.13, tilt=0., side=None):
    """Put a thing into the higher claw of Burghi (or side = 1/-1)."""
    bpy.context.view_layer.update()
    P = {s: bpy.data.objects["b_hand.%d" % s].matrix_world.translation.copy() for s in (1, -1)}
    s = side or max(P, key=lambda k: P[k].z)
    E.location, E.rotation_euler = P[s] + Vector((0, -.05, z)), (0, tilt, 0)
    return P[s]


# ---------------------------------------------------------------- the people of the cases
def person(kind, loc=(0, 0, 0), rot=0., s=1.):
    """student (1964, cap and rucksack), reader (a sofa, a hood), cedar (the scientist from Japan), expert1-3 (three opinions), viking1-3."""
    import wire as W
    W.KIND.update(
        student=dict(skin=(.84, .54, .40), cloth=(.80, .30, .06), pants=(.16, .22, .14), hair=(.34, .13, .04), w=.92, h=1.08),
        reader=dict(skin=(.70, .40, .27), cloth=(.10, .34, .52), pants=(.10, .10, .16), hair=(.03, .02, .02), w=.96, h=1.02),
        cedar=dict(skin=(.86, .60, .46), cloth=(.92, .92, .88), pants=(.10, .16, .20), hair=(.018, .014, .016), w=.84, h=1.0),
        expert1=dict(skin=(.84, .54, .42), cloth=(.30, .04, .07), pants=(.09, .06, .08), hair=(.66, .62, .58), w=1.14, h=1.02),
        expert2=dict(skin=(.44, .25, .16), cloth=(.06, .22, .24), pants=(.08, .08, .12), hair=(.05, .04, .04), w=.90, h=1.16),
        expert3=dict(skin=(.86, .58, .46), cloth=(.62, .40, .08), pants=(.20, .12, .06), hair=(.52, .20, .05), w=1.02, h=.94),
        viking1=dict(skin=(.84, .50, .38), cloth=(.10, .24, .34), pants=(.20, .12, .07), hair=(.80, .34, .05), w=1.22, h=1.10),
        viking2=dict(skin=(.86, .56, .44), cloth=(.46, .10, .05), pants=(.12, .10, .10), hair=(.86, .62, .22), w=1.04, h=1.16),
        viking3=dict(skin=(.80, .48, .36), cloth=(.22, .28, .10), pants=(.16, .09, .05), hair=(.30, .12, .04), w=1.12, h=1.0))
    F = W.Folk(kind, loc, rot, s)
    H, B = F.H, F.B
    L = W.KIND[kind]
    ha = K.pbr("pha" + kind, L["hair"], .6, bump=.6, bscale=36, coat=.15)
    q = random.Random(kind)
    if kind == "student":
        c = K.pbr("scp", (.10, .30, .32), .75, bump=.2, bscale=40)
        V.lathe("cp", [(.244, 0), (.246, .06), (.20, .14), (.10, .18), (0, .185)], c, H, n=50).location = (0, .01, .335)
        K.prim("cylinder", "cp", c, H, loc=(0, -.20, .345), rot=(.12, 0, 0), scale=(.9, .85, 1), radius=.18, depth=.016, vertices=40)
        k = K.pbr("rck", (.36, .20, .07), .85, bump=.4, bscale=30)
        K.prim("cube", "rk", k, B, loc=(0, .32, .70), scale=(.19, .11, .22), bevel=.07, size=2)
        K.prim("cylinder", "rk", K.pbr("rll", (.75, .14, .05), .8), B, loc=(0, .32, .98), rot=(0, PI / 2, 0), radius=.075, depth=.46, vertices=30, bevel=.02)
    elif kind == "reader":
        V.lathe("hd", [(.16, -.06), (.27, -.02), (.30, .05), (.25, .12), (.21, .10)], F.cl, B, n=50).location = (0, .03, .90 * L["h"])
        for i in range(22):
            a = q.uniform(.1, 2.9) + PI * .02
            K.prim("ico_sphere", "cu", ha, H, loc=(.19 * math.cos(a * 2.2), .02 + .13 * math.sin(a * 2.2), .40 + q.uniform(-.03, .08)), subdivisions=3, radius=q.uniform(.055, .08))
        bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
        for s_ in (-1, 1):
            K.prim("torus", "gl", bk, H, loc=(s_ * .082, -.255, .262), rot=(PI / 2, 0, 0), major_radius=.068, minor_radius=.008, major_segments=36)
    elif kind == "cedar":
        for s_ in (-1, 1):                                                               # a straight black bob
            K.tube("bb", [(0, -.03, .46), (s_ * .20, -.02, .40), (s_ * .245, .02, .22), (s_ * .225, .0, .06)], .062, ha, H, taper=(.7, 1.1, 1.2, .8))
        K.prim("ico_sphere", "bb", ha, H, loc=(0, .10, .20), scale=(.235, .16, .23), subdivisions=4)
        K.tube("bb", [(-.19, -.145, .375), (0, -.215, .405), (.19, -.145, .375)], .042, ha, H)
        for s_ in (-1, 1):
            K.tube("lb", [(s_ * .05, -.20, .84), (s_ * .10, -.262, .72), (s_ * .035, -.275, .56)], .018, K.pbr("lbl", (.62, .70, .72), .7), B)
    elif kind.startswith("expert"):
        V.lathe("bt", [(0, -.05), (.05, -.035), (.015, 0), (.05, .035), (0, .05)], K.pbr("bow" + kind, (.95, .60, .10) if kind != "expert3" else (.10, .40, .42), .5), B, n=30).location = (0, -.215, .845 * L["h"])
        bpy.data.objects[K.last(B).name].rotation_euler = (0, PI / 2, 0)
        if kind != "expert2":
            for i in range(9):
                a = -1.5 + 3. * i / 8
                K.prim("ico_sphere", "bw", ha, H, loc=(.225 * math.sin(a), .10 + .11 * math.cos(a), .20 + .02 * (i % 2)), subdivisions=3, radius=.062)
        K.prim("torus", "mn", K.pbr("gol", (1, .66, .22), .22, 1.), H, loc=(.082, -.262, .262), rot=(PI / 2, 0, 0), major_radius=.066, minor_radius=.007, major_segments=36)
    elif kind.startswith("viking"):                                                      # no horns. see scene 11
        ir, bz = K.pbr("vir", (.36, .38, .42), .35, 1., bump=.15, bscale=20), K.pbr("vbz", (.80, .42, .14), .35, 1.)
        V.lathe("vh", [(.262, 0), (.255, .08), (.20, .18), (.10, .25), (0, .28)], ir, H, n=56).location = (0, .01, .345)
        K.prim("torus", "vh", bz, H, loc=(0, .01, .36), scale=(1, 1, 1.8), major_radius=.258, minor_radius=.017, major_segments=50)
        K.prim("cube", "vh", bz, H, loc=(0, -.258, .315), scale=(.020, .010, .075), bevel=.006, size=2)
        for i in range(34):
            a, b = lerp(-1.3, 1.3, (i % 9) / 8), .5 * (i // 9)
            x = .205 * math.sin(a)
            K.prim("ico_sphere", "bd", ha, H, loc=(x * (1 - .2 * b), -.185 * math.cos(a) - .02, .10 - .095 * b - .05 * math.cos(a)), subdivisions=3, radius=q.uniform(.055, .074))
        for s_ in (-1, 1):
            K.tube("bp", [(s_ * .05, -.24, -.06), (s_ * .06, -.27, -.17), (s_ * .05, -.26, -.27)], .038, ha, H, taper=(1.1, .9, .5))
            K.prim("torus", "bp", bz, H, loc=(s_ * .055, -.268, -.20), major_radius=.032, minor_radius=.009, major_segments=20)
            K.tube("mt", [(0, -.262, .135), (s_ * .09, -.262, .12), (s_ * .17, -.21, .07)], .034, ha, H, taper=(.9, 1.1, .3))
        F.mouth.location = (0, -.268, .075)
        V.lathe("fur", [(.12, .12), (.26, .06), (.29, 0), (.25, -.05), (.14, -.02)], K.pbr("fur", (.34, .22, .12), 1., bump=1., bscale=26), B, n=50, wave=.05).location = (0, .02, .82 * L["h"])
    return F
