"""Film 5 kit: the island of Sumbawa before, during and after April 1815. Painted terrain, turquoise sea, rice, palms, farmers in straw hats."""
import math
import random

import bpy
import kit as K
import sea5 as Z5
import villa as V
from mathutils import Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp


def mix(a, b, k):
    k = min(1, max(0, k))
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def painted(name, rough=.85, bump=.35, bscale=9, emit=0.):
    """A material that takes its colour from the vertices (attribute 'c'); alpha of the paint = glow."""
    m = K.pbr(name, (.5, .5, .5), rough, bump=bump, bscale=bscale)
    nt = m.node_tree
    a = nt.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "c"
    p = nt.nodes.get("Principled BSDF").inputs
    nt.links.new(a.outputs[0], p["Base Color"])
    if emit:
        nt.links.new(a.outputs[0], p["Emission Color"])
        mu = nt.nodes.new("ShaderNodeMath")
        mu.operation, mu.inputs[1].default_value = "MULTIPLY", emit
        nt.links.new(a.outputs[1], mu.inputs[0])
        nt.links.new(mu.outputs[0], p["Emission Strength"])
    return m


def paint(o, fn):
    """fn(co, normal) -> (r, g, b) or (r, g, b, glow)."""
    vc = o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
    for i, w in enumerate(o.data.vertices):
        c = fn(w.co, w.normal)
        vc.data[i].color = c if len(c) == 4 else (*c, 0.)


GREEN, JUNGLE, ROCK, SAND, LIME = (.030, .20, .010), (.006, .070, .022), (.13, .070, .050), (.72, .46, .19), (.13, .30, .012)


def mount(x, y, H=3.4, R=3.3, top=.42, seed=0.):
    """Height of Tambora: a tall smooth cone with gullies and a round dish at its top."""
    d = math.hypot(x, y)
    a = math.atan2(y, x)
    s = max(0, 1 - d / R)
    h = H * (s ** 1.75)
    g = abs(math.sin(a * 9 + 2.2 * K.fbm(math.cos(a) * 1.3 + seed, math.sin(a) * 1.3, d * .5, 3)))
    h -= .16 * H * (1 - g) ** 2 * s * (1 - s) * 2.2
    rim = H * max(0, 1 - top / R) ** 1.75
    if d < top:
        h = rim - .35 * (1 - (d / top) ** 2) + .02 * math.sin(a * 7)
    return h


def island(H=3.4, R=3.3, r=5.6, size=(17, 17), n=230, seed=0., ash=0., top=.42):
    """The whole island: returns (object, h). ash 0 = green, 1 = grey."""
    def h(x, y):
        d = math.hypot(x, y * 1.08)
        a = math.atan2(y, x)
        e = r * (1 + .13 * math.sin(2 * a + .6 + seed) + .08 * math.sin(5 * a) + .05 * math.sin(9 * a + 2))
        land = ease(seg(e - d, -.6, .8))
        return -.30 + .42 * land + land * (mount(x, y, H, R, top, seed) + .16 * max(0, K.fbm(x * .7, y * .7, 4 + seed, 4) + .15)) + .02 * K.fbm(x * 3, y * 3, 1, 3)
    o = K.terrain("isl", painted("islm"), size, n, h)

    def col(c, nr):
        q = .5 + .8 * K.fbm(c.x * 1.6, c.y * 1.6, c.z, 4)
        if c.z < .09:
            k = SAND
        else:
            k = mix(mix(GREEN, LIME, q), JUNGLE, seg(c.z, .25, .9) * .6 + .5 * (q < .35))
            k = mix(k, ROCK, seg(c.z, H * .50 + .3 * q, H * .82))
            k = mix(k, ROCK, seg(1 - nr.z, .45, .75) * .7)
        k = mix(k, SAND, seg(.14 - c.z, 0, .05))
        g = .22 + .12 * q
        return mix(k, (g, g * .95, g * .92), ash)
    paint(o, col)
    return o, h


def sea(col=(.0, .30, .34), z=.0, size=60, rough=.16, foam=0.):
    m = K.pbr("tse", col, rough, coat=.5, bump=.6, bscale=5, col2=tuple(c * .45 for c in col), cscale=.25)
    o = K.prim("plane", "sea", m, None, loc=(0, 0, z), size=size)
    return o


def palm(loc, s=1., par=None, lean=.25, seed=0):
    r = random.Random(seed)
    E = K.empty("plm", loc, par)
    E.scale, E.rotation_euler.z = (s,) * 3, r.uniform(0, 6.3)
    tr, lf = K.pbr("ptr", (.34, .20, .10), .85, bump=1., bscale=16), K.pbr("plf", (.06, .34, .05), .55, sss=.15, col2=(.20, .46, .06), cscale=2)
    top = Vector((lean, 0, 1.55))
    K.tube("p0", [(0, 0, -.05), (lean * .25, 0, .5), (lean * .65, 0, 1.05), tuple(top)], .055, tr, E, taper=(1.4, 1, .8, .7))
    H = K.empty("ph", top, E)
    for i in range(9):
        a = 2 * PI * i / 9 + r.uniform(-.15, .15)
        L = r.uniform(.65, .85)
        v, f, n = [], [], 10
        for j in range(n + 1):
            q = j / n
            d, z = L * q, .26 * math.sin(q * PI * .75) - .50 * q * q
            w = .105 * math.sin(PI * min(1, .12 + q * .88)) ** .7
            for e in (-1, 0, 1):
                v.append((d * math.cos(a) - e * w * math.sin(a), d * math.sin(a) + e * w * math.cos(a), z - .05 * abs(e)))
        f = [(3 * j + e, 3 * j + e + 1, 3 * j + e + 4, 3 * j + e + 3) for j in range(n) for e in range(2)]
        K.mesh("p1", v, f, lf, H)
    for i in range(3):
        K.prim("ico_sphere", "p2", K.pbr("pco", (.30, .13, .04), .7), H, loc=(.07 * math.cos(i * 2.1), .07 * math.sin(i * 2.1), -.05), subdivisions=3, radius=.055)
    return E, H


def hat(par=None, s=1., loc=(0, 0, 0)):
    """A round straw sun hat: a dome with a wide flat brim."""
    E = K.empty("hat", loc, par)
    E.scale = (s,) * 3
    st = K.pbr("strw", (.80, .56, .22), .85, bump=.8, bscale=30, col2=(.62, .38, .12), cscale=6)
    V.lathe("h0", [(0, .215), (.07, .210), (.135, .185), (.180, .130), (.195, .060), (.205, .030), (.26, .015), (.36, .022), (.385, .012), (.36, .006), (.21, .004), (.185, .060), (.165, .125), (.12, .172), (0, .200)], st, E, n=60)
    K.prim("cylinder", "h1", K.pbr("strd", (.45, .10, .04), .85), E, loc=(0, 0, .050), radius=.203, depth=.040, vertices=60, bevel=.008)
    return E


class Farmer:
    """A small round person under a big straw hat. 1.05 tall."""
    N = 0

    def __init__(self, loc, rot=0., col=(.62, .10, .05), s=1., straw=True):
        Farmer.N += 1
        E = self.E = K.empty("far", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        B = self.B = K.empty("fab", (0, 0, 0), E)
        sk = K.pbr("fsk", (.46, .22, .11), .5, sss=.2)
        cl = K.pbr("fcl%d" % Farmer.N, col, .8, bump=.3, bscale=60)
        V.lathe("f0", [(.0, .0), (.17, .0), (.20, .10), (.185, .32), (.12, .50), (.06, .56), (0, .57)], cl, B, n=36, sy=.85)
        H = self.H = K.empty("fah", (0, 0, .55), B)
        K.prim("ico_sphere", "f1", sk, H, loc=(0, 0, .16), scale=(.165, .155, .165), subdivisions=5)
        K.prim("ico_sphere", "f2", sk, H, loc=(0, -.155, .13), scale=(.028, .026, .024), subdivisions=3)
        self.eyes = Z5.eyes(H, .036, .058, -.135, .185)
        self.mo = K.prim("uv_sphere", "f3", K.pbr("gmo", (.22, .01, .015), .4), H, loc=(0, -.145, .075), scale=(.03, .012, .008), segments=24, ring_count=16)
        ha = K.pbr("fha", (.015, .012, .012), .5)
        K.prim("ico_sphere", "f4", ha, H, loc=(0, .03, .205), scale=(.170, .155, .145), subdivisions=4)
        self.hat = hat(H, .78, (0, .01, .275)) if straw else None
        self.arms = []
        for q in (-1, 1):
            A = K.empty("faa", (q * .13, 0, .46), B)
            K.tube("f5", [(0, 0, 0), (q * .07, -.02, -.12), (q * .08, -.05, -.25)], .040, cl, A, taper=(1.1, 1, .9))
            K.prim("ico_sphere", "f6", sk, A, loc=(q * .082, -.055, -.285), scale=(.040,) * 3, subdivisions=3)
            self.arms.append((q, A))

    def pose(self, t, look=(0, 0), wide=0., mouth=0., arms=(0., 0.), nod=0., yaw=0., lean=0., hop=0., blink=9., turn=0.):
        """arms = 0 down .. PI up."""
        self.B.location.z, self.B.rotation_euler = hop, (lean, 0, turn)
        self.H.rotation_euler = (nod, 0, yaw)
        Z5.look(self.eyes, look[0], look[1], .036, blink, wide)
        self.mo.scale = (.026 + .012 * mouth, .012, .005 + .036 * mouth)
        for (q, A), a in zip(self.arms, arms):
            A.rotation_euler = (-a, 0, -q * .35 * min(1, a))


def rice(box, n, seed=1, h=.16, par=None, sway=True):
    """Tufts of young rice, instanced. Returns the list."""
    r = random.Random(seed)
    m = K.pbr("ric", (.10, .38, .010), .5, sss=.15, col2=(.24, .46, .02), cscale=2)
    v, f = [], []
    for i in range(9):
        a = i * 2.4
        d = .012 + .006 * (i % 3)
        l, b = h * (.7 + .3 * ((i * 7) % 5) / 4), .35 + .25 * (i % 3)
        c, s = math.cos(a), math.sin(a)
        k = len(v)
        for q in (0, .5, 1):
            w = .008 * (1 - q) + .001
            x = d + l * b * q * q
            v += [(x * c - w * s, x * s + w * c, l * q * (1 - .25 * q * b)), (x * c + w * s, x * s - w * c, l * q * (1 - .25 * q * b))]
        f += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 5, k + 4)]
    P = K.mesh("ri0", v, f, m)
    P.hide_render = True
    O = []
    for x, y, z in box(r, n) if callable(box) else [(r.uniform(*box[0]), r.uniform(*box[1]), box[2]) for _ in range(n)]:
        o = bpy.data.objects.new("ri", P.data)
        bpy.context.scene.collection.objects.link(o)
        o.location, o.rotation_euler.z, o.scale = (x, y, z), r.uniform(0, 6.3), (r.uniform(.8, 1.25),) * 3
        o.parent = par
        O.append((o, x))
    return O


def hut(loc, s=1., rot=0.):
    """A house on legs with a roof like a boat."""
    E = K.empty("hut", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    wd = K.pbr("hwo", (.36, .17, .06), .75, bump=.6, bscale=8)
    th = K.pbr("hth", (.42, .27, .10), .95, bump=1., bscale=22, col2=(.30, .17, .06), cscale=5)
    for x in (-.42, .42):
        for y in (-.30, .30):
            K.prim("cylinder", "u0", wd, E, loc=(x, y, .20), radius=.035, depth=.45, vertices=14)
    K.prim("cube", "u1", wd, E, loc=(0, 0, .44), scale=(.55, .40, .025), size=2)
    K.prim("cube", "u2", K.pbr("hwb", (.62, .40, .16), .85, bump=.9, bscale=26), E, loc=(0, 0, .66), scale=(.44, .30, .21), size=2)
    K.prim("cube", "u3", K.pbr("hdk", (.03, .015, .01), .9), E, loc=(0, -.305, .62), scale=(.09, .01, .15), size=2)
    n, v = 12, []
    for i in range(n + 1):
        q = 2 * i / n - 1
        zr = 1.16 + .26 * q * q
        for y, z in ((-.50, .74 + .06 * q * q), (0, zr), (.50, .74 + .06 * q * q)):
            v.append((q * .78, y * (1 - .12 * q * q), z))
    o = K.mesh("u4", v, [(3 * i + j, 3 * i + 3 + j, 3 * i + 4 + j, 3 * i + 1 + j) for i in range(n) for j in range(2)], th, E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .05
    return E


def day(sun=(-3, -4, 5), k=1., tgt=(0, 0, .8)):
    """Tropical light: a small hot sun, a wide blue sky."""
    return [K.light("AREA", sun, 560 * k, (1, .84, .60), .8, tgt), K.light("AREA", (4, -3, 4), 90 * k, (.45, .70, 1), 4, tgt), K.light("AREA", (1, 6, 4), 330 * k, (1, .62, .36), 2.5, tgt)]
