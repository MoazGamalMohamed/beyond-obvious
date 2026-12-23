"""Kit of film 9: the dry lake of the moving stones in every light, runners with numbers, stadium lamps, a public of lizards, a commentator and his coach."""
import math
import random

import bpy
import cast as C
import kit as K
import numpy as np
import space3 as S3
import villa as V
from f815_open import gradient, groove
from mathutils import Matrix, Vector

PI = math.pi
YEL, GRN, RED, TEAL = (1, .50, .02), (.02, .30, .10), (.80, .045, .015), (.01, .26, .30)
NUM = "٠١٢٣٤٥٦٧٨٩"


def ar(n):
    return "".join(NUM[int(c)] for c in str(n))


# ---------------------------------------------------------------- the two
def burghi(cap=True):
    """Burghi the commentator: a green cap, big ear pads, and a microphone on an arm in front of his mouth."""
    b = C.robot()
    H = bpy.data.objects["b_head"]
    gr, cr, bk = K.pbr("rcg", GRN, .55, coat=.2), K.pbr("rcc", (1, .74, .36), .5), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    if cap:
        cp = K.empty("cap", (0, .02, .37), H)
        cp.rotation_euler = (-.14, .05, .12)
        K.keep(K.prim("uv_sphere", "c0", gr, cp, scale=(.262, .250, .185), segments=72, ring_count=36), lambda c: c.z > -.05)
        K.prim("cylinder", "c1", cr, cp, loc=(0, -.235, -.004), rot=(.16, 0, 0), radius=.17, depth=.016, vertices=64, bevel=.006).scale = (1, .90, 1)
        K.prim("uv_sphere", "c2", cr, cp, loc=(0, 0, .184), radius=.026, segments=20, ring_count=12)
        K.prim("torus", "c3", cr, cp, loc=(0, 0, -.012), scale=(1.05, 1, 1.4), major_radius=.250, minor_radius=.010, major_segments=60)
    for s in (-1, 1):
        K.prim("cylinder", "hs", bk, H, loc=(s * .368, 0, .22), rot=(0, PI / 2, 0), radius=.112, depth=.055, vertices=48, bevel=.02)
        K.prim("cylinder", "hs", K.pbr("rcy", YEL, .3, coat=.6), H, loc=(s * .400, 0, .22), rot=(0, PI / 2, 0), radius=.062, depth=.02, vertices=40, bevel=.008)
    K.tube("hs", [(.395 * math.cos(a), .03, .24 + .385 * math.sin(a)) for a in np.linspace(.18, PI - .18, 13)], .017, bk, H)
    K.tube("hs", [(-.39, -.04, .17), (-.37, -.24, .06), (-.24, -.37, .035), (-.10, -.40, .045)], .010, bk, H)
    K.prim("uv_sphere", "mic", K.pbr("mcf", (.80, .05, .02), .95, bump=.9, bscale=90), H, loc=(-.075, -.405, .048), scale=(.052, .042, .042), segments=30, ring_count=18)
    return b


def ziad(loc=(0, 0, 0), rot=0., cap=True, whistle=True):
    """Ziad the coach: a yellow track suit, a green cap, a whistle. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_suit", YEL, .55, bump=.10, bscale=60, coat=.10), K.pbr("z_suit2", (.015, .16, .09), .6, bump=.1, bscale=60)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
        if "snow_body" in n:                                                             # long sleeves
            o.data.materials.append(m)
            k = len(o.data.materials) - 1
            for p in o.data.polygons:
                if .14 < abs(p.center.x) < .66 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zcp", (0, 0, 0))
    if cap:
        gr, cr = K.pbr("rcg", GRN, .55, coat=.2), K.pbr("rcc", (1, .74, .36), .5)
        K.keep(K.prim("uv_sphere", "zc", gr, E, scale=(.112, .130, .105), segments=64, ring_count=32), lambda c: c.z > -.02)
        K.prim("cylinder", "zc", cr, E, loc=(0, -.125, -.004), rot=(.14, 0, 0), radius=.085, depth=.010, vertices=60, bevel=.004)
        K.prim("uv_sphere", "zc", cr, E, loc=(0, 0, .106), radius=.012, segments=16, ring_count=10)
    if whistle:
        go = K.pbr("gol", (1, .66, .22), .22, 1.)
        w = K.empty("wst", (0, 0, 0), z)
        K.tube("ws", [(-.10, -.075, 1.50), (-.05, -.135, 1.40), (0, -.150, 1.33), (.05, -.135, 1.40), (.10, -.075, 1.50)], .005, K.pbr("wsc", RED, .6), w)
        K.prim("cylinder", "ws", go, w, loc=(0, -.158, 1.305), rot=(0, PI / 2, 0), radius=.020, depth=.022, vertices=30, bevel=.004)
        K.prim("cube", "ws", go, w, loc=(0, -.180, 1.317), scale=(.009, .020, .007), size=2, bevel=.002)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.012, 1.758)) @ Matrix.Rotation(-.10, 4, "X"))
    return z


# ---------------------------------------------------------------- the lake
LOOK = dict(
    night=dict(sky=((.0, (.62, .22, .03)), (.10, (.30, .13, .05)), (.24, (.03, .12, .15)), (.6, (.006, .035, .07)), (1., (.002, .012, .035))), k=1.0, w=(.020, .050, .070), a=(.20, .10, .05), b=(.62, .38, .20), m=((.030, .060, .075), (.012, .026, .036)), sun=0),
    noon=dict(sky=((.0, (1, .74, .36)), (.12, (1, .84, .50)), (.32, (.40, .74, .66)), (.7, (.04, .44, .54)), (1., (.01, .26, .40))), k=.95, w=(.24, .16, .08), a=(.30, .13, .05), b=(.80, .46, .20), m=((.52, .20, .08), (.36, .10, .04)), sun=2.5),
    dusk=dict(sky=((.0, (1, .40, .08)), (.14, (1, .50, .16)), (.32, (.60, .36, .20)), (.6, (.05, .22, .28)), (1., (.01, .08, .16))), k=1.05, w=(.22, .11, .05), a=(.24, .10, .04), b=(.80, .46, .22), m=((.26, .10, .06), (.15, .05, .04)), sun=2.4),
    storm=dict(sky=((.0, (1, .62, .20)), (.2, (.92, .50, .14)), (.5, (.60, .30, .08)), (1., (.26, .14, .06))), k=1., w=(.30, .17, .07), a=(.34, .16, .06), b=(.90, .56, .25), m=((.62, .32, .12), (.44, .20, .07)), sun=1.6),
    winter=dict(sky=((.0, (1, .66, .30)), (.10, (.98, .74, .42)), (.26, (.50, .66, .58)), (.6, (.07, .36, .44)), (1., (.015, .17, .27))), k=1.1, w=(.20, .24, .22), a=(.16, .09, .05), b=(.50, .32, .19), m=((.40, .34, .30), (.22, .15, .12)), sun=2.6))


def mud(a, b, scale=5.5, wet=0.):
    """Cracked into tiles; every tile has its own shade."""
    m = bpy.data.materials.new("pla")
    m.use_nodes = True
    nt = m.node_tree
    A_, L = nt.nodes.new, nt.links.new
    I = nt.nodes["Principled BSDF"].inputs
    I["Roughness"].default_value = .95 - .8 * wet
    I["Coat Weight"].default_value = wet
    tc, v1, v2, mr, mx, no, bp, cr, wn = (A_(q) for q in ("ShaderNodeTexCoord", "ShaderNodeTexVoronoi", "ShaderNodeTexVoronoi", "ShaderNodeMapRange", "ShaderNodeMix", "ShaderNodeTexNoise", "ShaderNodeBump", "ShaderNodeMix", "ShaderNodeMix"))
    no.inputs["Scale"].default_value = 3.2
    L(tc.outputs["Object"], no.inputs["Vector"])
    wn.data_type = "VECTOR"                                                              # the cracks are not ruled with a ruler
    wn.inputs[0].default_value = .06
    L(tc.outputs["Object"], wn.inputs[4])
    L(no.outputs["Color"], wn.inputs[5])
    v1.feature = "DISTANCE_TO_EDGE"
    for q in (v1, v2):
        q.inputs["Scale"].default_value = scale
        L(wn.outputs[1], q.inputs["Vector"])
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .004, .060
    L(v1.outputs["Distance"], mr.inputs[0])
    cr.data_type = mx.data_type = "RGBA"
    cr.inputs[6].default_value, cr.inputs[7].default_value = (*[q * .74 for q in b], 1), (*b, 1)
    sp = A_("ShaderNodeSeparateColor")
    L(v2.outputs["Color"], sp.inputs[0])
    L(sp.outputs[0], cr.inputs[0])
    mx.inputs[6].default_value = (*a, 1)
    L(cr.outputs[2], mx.inputs[7])
    L(mr.outputs[0], mx.inputs[0])
    L(mx.outputs[2], I["Base Color"])
    bp.inputs["Distance"].default_value = .03
    L(mr.outputs[0], bp.inputs["Height"])
    L(bp.outputs[0], I["Normal"])
    return m


def lake(look="noon", k=1., tgt=(0, 0, .8), seed=2, scale=5.5, wet=0., sunx=7., stars=True, key=1.):
    """The Racetrack: flat, cracked, mountains all round. look: night noon dusk storm winter."""
    D = LOOK[look]
    K.world(D["w"], 1)
    gradient((0, 34, -2.0), (120, 45), [(h * .6, c) for h, c in D["sky"]], D["k"])
    K.mesh("pl", [(-120, -14, 0), (120, -14, 0), (120, 34, 0), (-120, 34, 0)], [(0, 1, 2, 3)], mud(D["a"], D["b"], scale, wet), None, smooth=False)
    for j, (y, H_) in enumerate(((31, 6.4), (27, 3.8))):
        n = 330
        xs = np.linspace(-80, 80, n)
        zz = [max(.1, H_ * (.30 + .70 * abs(K.fbm(i * .050 + j * 9, seed, 0, 6) * 1.7 + .22))) for i in range(n)]
        r = 7                                                                            # folds in the slopes
        v = [(x + .5 * K.fbm(x * .5, q * 2.1, j, 3) * (0 < q < r - 1), y + 3 * q / (r - 1) + .8 * K.fbm(x * .7, q, seed, 3), max(-.1, z_ * (q / (r - 1)) ** .8 * (1 + .25 * K.fbm(x * .9, q * .7, 3, 3) * (q < r - 1)) - .1)) for q in range(r) for x, z_ in zip(xs, zz)]
        K.mesh("mtn", v, [(q * n + i, q * n + i + 1, (q + 1) * n + i + 1, (q + 1) * n + i) for q in range(r - 1) for i in range(n - 1)], K.pbr("mtn%d" % j, D["m"][j], .95, bump=.4, bscale=2.), None, smooth=False)
    if D["sun"]:
        K.light("SUN", (0, 0, 9), D["sun"] * k, (1, .74, .44), .03, None).rotation_euler = (-.9, .55 if sunx > 0 else -.55, 0)
        if look != "storm":
            K.prim("cylinder", "sun", K.pbr("sunp", (1, .85, .5), .5, emit=(1, .78, .36), es=4), None, loc=(sunx, 33.2, 8.4 if look in ("noon", "winter") else 4.8), rot=(PI / 2, 0, 0), radius=1.4, depth=.05, vertices=90)
    elif stars:
        q = random.Random(seed)
        import nerves as W
        S = W.Dots(150, (1, .86, .60), 5., "str")
        S.set([(q.uniform(-24, 24), 33, q.uniform(6.5, 23)) for _ in range(150)], [q.choice((.03, .04, .05, .085)) for _ in range(150)])
    K.light("AREA", (-2.8, -4.0, 3.2), 230 * k * key, (1, .84, .62), 1.8, tgt)
    K.light("AREA", (3.2, -2.6, 2.2), 80 * k * key, (.40, .90, .86), 1.5, tgt)
    if look == "night":
        K.light("AREA", (1.0, 4.4, 3.8), 300 * k * key, (1, .60, .22), 1.8, tgt)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "AREA":
            o.visible_glossy = False


# ---------------------------------------------------------------- runners
def stone(s=.30, seed=3, num=None, band=None, name="st", col=None):
    """A grey-brown stone with sharp shoulders; for the race: a cream plate with a number, and a head band. Origin: the middle, it rests on z=0 at .47 s."""
    E = K.empty(name, (0, 0, 0))
    o = K.prim("ico_sphere", name, K.pbr("dlm" + name, col or (.20, .15, .13), .8, bump=.9, bscale=7, col2=tuple(1.9 * q for q in (col or (.20, .15, .12))), cscale=3.), E, subdivisions=5, radius=1)
    for v in o.data.vertices:
        c = v.co
        f = 1 + .34 * K.fbm(c.x * 1.2 + seed * 3, c.y * 1.2, c.z * 1.2, 4)
        v.co = Vector((max(-.92, min(.95, c.x * f)) * 1.12, max(-.74, c.y * f), max(-.50, min(.78, c.z * f))))
    o.scale, o.location = (s,) * 3, (0, 0, .47 * s)
    if num is not None:
        P = K.empty("bib", (0, -.76 * s, .50 * s), E)
        P.rotation_euler.x = -.10
        K.prim("cube", "bib", K.pbr("bbc", (1, .80, .46), .6, bump=.05, bscale=60), P, scale=(.40 * s, .030 * s, .30 * s), size=2, bevel=.02 * s)
        d = V.digits(ar(num), K.pbr("bbn", (.70, .03, .01), .4), .80 * s, .012 * s, (.022 if num < 2 else .010) * s, P, (0, -.040 * s, 0))
        bpy.context.view_layer.update()
        bb = [Vector(c) for c in d.bound_box]
        d.location = (-(bb[0].x + bb[6].x) / 2, -.040 * s, -(bb[0].y + bb[6].y) / 2)      # in the middle of the plate
        for x in (-.32, .32):
            K.prim("uv_sphere", "bib", K.pbr("gol", (1, .66, .22), .22, 1.), P, loc=(x * s, -.035 * s, .22 * s), radius=.028 * s, segments=14, ring_count=8)
    if band:
        n = 90
        dg = bpy.context.evaluated_depsgraph_get()
        pts = []
        for i in range(n):                                                               # a band that follows the shape
            a = 2 * PI * i / n
            d = Vector((math.cos(a), math.sin(a), 0))
            ok, p, *_ = o.ray_cast(Vector((0, 0, .42)) + d * 4, -d, depsgraph=dg)
            pts.append(p if ok else Vector((0, 0, .42)) + d * .9)
        m = K.pbr("bnd%.2f" % band[0], band, .7, bump=.3, bscale=70)
        v = []
        for p in pts:
            r = Vector((p.x, p.y, 0)).normalized() * .035
            v += [((p.x + r.x) * s, (p.y + r.y) * s, (.42 + q + .47 - .02) * s) for q in (-.075, .075)]
        K.mesh("bnd", v, [(2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1) for i in range(n)], m, E).modifiers.new("t", "SOLIDIFY").thickness = .03 * s
        for q in (-1, 1):
            K.tube("bnd", [(.98 * s, .1 * s, .88 * s), (1.25 * s, .2 * s, (.80 + .12 * q) * s), (1.5 * s, .1 * s, (.55 + .2 * q) * s)], .035 * s, m, E, [1, 1, .4])
    return E


def bolt(s=.30, name="st"):
    """The Lightning herself: number 1, red band."""
    return stone(s, 3, 1, RED, name)


class Track:
    """A stone that pulls its track behind it: path(u) -> (x, y), u in 0..1 over the whole length."""

    def __init__(self, path, w=.17, n=90):
        self.path, self.n, self.w = path, n, w
        self.o = groove([path(q) for q in np.linspace(0, 1, n)], w)

    def cut(self, u):
        """Show the track up to u."""
        P = [self.path(q) for q in np.linspace(0, max(.002, u), self.n)]
        P = np.asarray(P, float)
        d = np.gradient(P, axis=0)
        d = d / (np.linalg.norm(d, axis=1)[:, None] + 1e-9)
        N_ = np.stack([-d[:, 1], d[:, 0]], 1)
        PR = ((-1.35, .003), (-1.05, .030), (-.85, .006), (0, .004), (.85, .006), (1.05, .030), (1.35, .003))
        co = np.concatenate([np.concatenate([P + N_ * self.w * a, np.full((self.n, 1), z_)], 1)[:, None] for a, z_ in PR], 1).reshape(-1, 3)
        self.o.data.vertices.foreach_set("co", co.astype(np.float32).ravel())
        self.o.data.update()


# ---------------------------------------------------------------- the stadium
def flood(loc, h=5., s=1., rot=0., power=0., tgt=(0, 0, 0)):
    """A mast with twelve lamps."""
    E = K.empty("fld", loc)
    E.rotation_euler.z = rot
    st = K.pbr("fst", (.10, .13, .14), .4, .8)
    for x in (-.10 * s, .10 * s):
        K.tube("fl", [(x * 2, 0, 0), (x * 1.4, 0, h * .5), (x, 0, h)], .035 * s, st, E)
    for i in range(int(h * 1.6)):
        z_ = i / 1.6
        K.tube("fl", [(-.18 * s, 0, z_), (.16 * s, 0, z_ + .5)], .014 * s, st, E)
    P = K.empty("fp", (0, 0, h + .45 * s), E)
    P.rotation_euler.x = -.35
    K.prim("cube", "fl", st, P, loc=(0, .06, 0), scale=(.86 * s, .05, .50 * s), size=2, bevel=.02)
    lm = K.pbr("flm", (1, .90, .66), .3, emit=(1, .80, .46), es=9.)
    for i in range(4):
        for j in range(3):
            K.prim("cylinder", "fl", st, P, loc=((i - 1.5) * .42 * s, -.02, (j - 1) * .31 * s), rot=(PI / 2, 0, 0), radius=.15 * s, depth=.10, vertices=30)
            K.prim("uv_sphere", "fl", lm, P, loc=((i - 1.5) * .42 * s, -.07, (j - 1) * .31 * s), scale=(.125 * s, .03, .125 * s), segments=20, ring_count=10)
    if power:
        K.light("SPOT", (loc[0], loc[1] - .3, h + .4), power, (1, .82, .52), .3, tgt, angle=46, blend=.6)
    return E


def checker(loc=(0, 0, .004), size=(.5, 4.), n=(4, 32)):
    """The start line, painted on the mud."""
    ma, mb = K.pbr("ckw", (1, .82, .50), .8), K.pbr("ckb", (.02, .03, .03), .8)
    for m, r in ((ma, 0), (mb, 1)):
        v, f = [], []
        for i in range(n[0]):
            for j in range(n[1]):
                if (i + j) % 2 == r:
                    x, y, a, b = size[0] * (i / n[0] - .5), size[1] * (j / n[1] - .5), size[0] / n[0], size[1] / n[1]
                    f.append(tuple(range(len(v), len(v) + 4)))
                    v += [(x, y, 0), (x + a, y, 0), (x + a, y + b, 0), (x, y + b, 0)]
        K.mesh("ck", v, f, m, None, smooth=False, loc=loc)


class Flag:
    """A chequered flag on a stick; move(t)."""

    def __init__(self, loc=(0, 0, 0), h=1.6, s=1., col=None, seed=0):
        self.E = K.empty("flg", loc)
        self.seed, self.s, self.h = seed, s, h
        K.tube("fg", [(0, 0, 0), (0, 0, h / 2), (0, 0, h)], .016 * s, K.pbr("gol", (1, .66, .22), .22, 1.), self.E)
        K.prim("uv_sphere", "fg", K.pbr("gol", (1, .66, .22), .22, 1.), self.E, loc=(0, 0, h), radius=.035 * s, segments=16, ring_count=10)
        nx, nz = 24, 16
        self.g = [(i / nx, j / nz) for j in range(nz + 1) for i in range(nx + 1)]
        ma, mb = K.pbr("fgw", (1, .82, .50), .7), K.pbr("fgb", (.02, .03, .03) if col is None else col, .7)
        self.o = K.mesh("fg", [(x, 0, z_) for x, z_ in self.g], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)], ma, self.E)
        self.o.data.materials.append(mb)
        for p in self.o.data.polygons:
            i, j = p.index % nx, p.index // nx
            p.material_index = (i // 4 + j // 4) % 2 if col is None else 1
        self.move(0)

    def move(self, t, wind=1.):
        s, h = self.s, self.h
        v = [(x * .62 * s, .09 * s * x * math.sin(x * 7 - t * 7 * wind + self.seed), h - .44 * s + z_ * .40 * s - .10 * s * x * x * (1.2 - wind) + .02 * s * x * math.sin(x * 5 - t * 6 + z_ * 2)) for x, z_ in self.g]
        self.o.data.vertices.foreach_set("co", np.asarray(v, np.float32).ravel())
        self.o.data.update()


def lizard(col=(.90, .42, .05), belly=(1, .80, .45), par=None, s=1., arm=(1.2, 1.2)):
    """One of the public: an upright desert lizard, .5 high, faces -y. Returns (root, head, [arms])."""
    E = K.empty("lz", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, mb = K.pbr("lz%.2f%.2f" % col[:2], col, .5, bump=.5, bscale=40, col2=tuple(.55 * q for q in col), cscale=9., sss=.1), K.pbr("lzb", belly, .6)
    K.prim("uv_sphere", "lz", m, E, loc=(0, 0, .17), scale=(.095, .085, .15), segments=30, ring_count=20)
    K.prim("uv_sphere", "lz", mb, E, loc=(0, -.030, .16), scale=(.070, .066, .125), segments=24, ring_count=16)
    K.tube("lz", [(0, .05, .08), (.03, .20, .03), (.14, .34, .025), (.28, .38, .03)], .045, m, E, [1.1, .7, .4, .1])
    H = K.empty("lzh", (0, -.01, .33), E)
    K.prim("uv_sphere", "lz", m, H, loc=(0, -.03, .05), scale=(.095, .120, .072), segments=30, ring_count=20)
    K.prim("uv_sphere", "lz", mb, H, loc=(0, -.045, .022), scale=(.080, .108, .045), segments=24, ring_count=14)
    for q in (-1, 1):
        K.prim("uv_sphere", "lz", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), H, loc=(q * .062, -.065, .105), radius=.044, segments=20, ring_count=14)
        K.prim("uv_sphere", "lz", K.pbr("5k", (.012, .012, .02), .3, coat=.6), H, loc=(q * .070, -.100, .112), scale=(.020, .014, .026), segments=14, ring_count=10)
        K.tube("lz", [(q * .06, 0, .05), (q * .12, -.05, .03), (q * .10, -.09, .012)], .026, m, E, [1.2, .9, .7])
    for i in range(5):
        K.prim("cone", "lz", mb, H, loc=(0, .02 + .025 * i, .115 - .012 * i), rot=(-.4, 0, 0), radius1=.012, radius2=0, depth=.045, vertices=10)
    AR = []
    for q in (-1, 1):
        a = K.empty("lza", (q * .080, -.01, .25), E)
        K.tube("lz", [(0, 0, 0), (q * .05, -.02, .05), (q * .06, -.03, .13)], .018, m, a, [1.1, .9, .8])
        K.prim("uv_sphere", "lz", m, a, loc=(q * .06, -.03, .145), radius=.024, segments=14, ring_count=10)
        AR.append(a)
    return E, H, AR


class Crowd:
    """Rows of lizards on wooden benches; they jump, turn their heads, wave. move(t, joy 0..1, look x)."""
    COL = ((.90, .40, .04), (.05, .42, .34), (.62, .10, .04), (.86, .62, .10), (.22, .36, .06))

    def __init__(self, n=9, rows=3, loc=(0, 6, 0), rot=0., dx=.42, seed=1, s=1.25):
        q = random.Random(seed)
        R = K.empty("cwd", loc)
        R.rotation_euler.z = rot
        wd = K.pbr("bnc", (.30, .11, .03), .6, bump=.3, bscale=8)
        self.L = []
        for j in range(rows):
            K.prim("cube", "bn", wd, R, loc=(0, j * .62, .30 + .42 * j), scale=(n * dx / 2 + .2, .24, .035), size=2, bevel=.01)
            for x in (-1, 0, 1):
                K.prim("cube", "bn", wd, R, loc=(x * n * dx / 2, j * .62, .14 + .21 * j), scale=(.04, .18, .14 + .21 * j), size=2)
            for i in range(n):
                E, H, AR = lizard(self.COL[q.randrange(5)], par=R, s=s * q.uniform(.85, 1.12))
                x, y, z_ = (i - (n - 1) / 2) * dx + q.uniform(-.05, .05) + .12 * (j % 2), j * .62, .335 + .42 * j
                E.location = (x, y, z_)
                self.L.append((E, H, AR, (x, y, z_), q.uniform(0, 6.3), q.uniform(5, 8)))

    def move(self, t, joy=.3, look=0.):
        for E, H, AR, p, a, w in self.L:
            h = abs(math.sin(t * w + a))
            E.location = (p[0], p[1], p[2] + .13 * joy * h)
            E.rotation_euler = (0, .10 * math.sin(t * w * .5 + a), 0)
            H.rotation_euler = (.1 * math.sin(t * 2 + a), 0, look + .25 * math.sin(t * .9 + a))
            for i, o in enumerate(AR):
                o.rotation_euler = (0, (2 * i - 1) * (2.4 - 2.3 * joy * (.6 + .4 * h)), 0)


class Dust:
    """Soft little puffs that rise where something pushes the mud."""

    def __init__(self, n=26, col=(.95, .66, .36), seed=1, size=.10):
        q = random.Random(seed)
        self.m = [K.pbr("dst%d" % i, col, 1., alpha=.26 - .05 * i) for i in range(3)]
        self.P = [(K.prim("uv_sphere", "du", self.m[i % 3], None, segments=16, ring_count=10), q.random(), q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(.6, 1.3)) for i in range(n)]
        self.s = size

    def move(self, t, at, d=(1, 0), k=1., rate=.8):
        for o, a, x, y, r in self.P:
            v = (t * rate + a) % 1
            o.location = (at[0] + d[0] * v * .7 * r + x * .16, at[1] + d[1] * v * .7 * r + y * .12, .03 + .30 * v * r)
            o.scale = (max(.001, k * self.s * r * (.35 + v) * math.sin(PI * min(1, v * 1.02 + .02))),) * 3
