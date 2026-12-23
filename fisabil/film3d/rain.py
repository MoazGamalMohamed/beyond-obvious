"""Kit of film 12: a striped stall in the dunes with a thousand umbrellas, a ship that is an umbrella, skies that rain glass, iron, stones, acid, slow gas and diamonds, and a toad who sleeps under the door."""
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
import sea5 as Z5
import space3 as S3
import tambora as TB
import villa as V
from mathutils import Matrix, Vector
from sea4 import tag_plane

PI = math.pi
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
seg, ease, lerp = K.seg, K.ease, K.lerp
CREAM, SAFF, VERM, TEAL, MUST, OLIVE = (.93, .80, .54), (.95, .46, .02), (.72, .06, .012), (.004, .27, .27), (.80, .40, .03), (.16, .20, .03)
PAIRS = ((SAFF, CREAM), (VERM, CREAM), (TEAL, CREAM), (MUST, VERM), (TEAL, SAFF))
GOLD, BLACK, WOOD, PAPER, INK = G.GOLD, G.BLACK, G.WOOD, G.PAPER, G.INK
_M = {}


def mat(name, *a, **k):
    """One shared material per name and scene."""
    m = _M.get(name)
    try:
        if m and bpy.data.materials.get(m.name) == m:
            return m
    except ReferenceError:
        pass
    m = _M[name] = K.pbr(name, *a, **k)
    return m


def cloth(c):
    return mat("umc%.2f%.2f" % (c[0], c[1]), c, .75, bump=.12, bscale=70, sss=.12)


# ---------------------------------------------------------------- the two
def burghi():
    """Burghi the umbrella seller: a straw boater, a striped apron and a little bell on it."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    st = K.pbr("bot", (.90, .62, .22), .85, bump=.9, bscale=45, col2=(.80, .50, .15), cscale=20)
    E = K.empty("boater", (.0, .03, .435), H)
    E.rotation_euler = (-.10, .10, 0)
    V.lathe("bo", [(0, .135), (.215, .135), (.225, .12), (.225, .01), (.40, -.004), (.405, .010), (.23, .026)], st, E, n=70)
    K.prim("cylinder", "bo", K.pbr("prt", VERM, .55), E, loc=(0, 0, .052), radius=.232, depth=.058, vertices=70)
    n, m = 15, 9
    v = []
    for j in range(m):
        z = lerp(.30, -.14, j / (m - 1))
        for i in range(n):
            a = lerp(-1.0, 1.0, i / (n - 1)) * (1. if j else .8)
            r = max(.27 * math.sqrt(max(0, 1 - ((z - .20) / .28) ** 2)), .235 if z < .2 else 0) + .022
            v.append((r * math.sin(a), -r * .90 * math.cos(a), z))
    A = [cloth(VERM), cloth(CREAM)]
    o = K.mesh("apr", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], A[0], B)
    o.data.materials.append(A[1])
    for k, p in enumerate(o.data.polygons):
        p.material_index = (k % (n - 1)) // 2 % 2
    o.modifiers.new("t", "SOLIDIFY").thickness = .010
    K.tube("apr", [(.27 * math.sin(a), -.25 * math.cos(a), .06) for a in np.linspace(-PI, PI, 30)], .010, A[1], B)
    V.lathe("bl", [(0, .05), (.018, .048), (.026, .02), (.042, -.02), (.045, -.03), (0, -.028)], GOLD(), K.empty("bell", (.0, -.305, .02), B), n=30)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad the traveller: a light linen shirt, brown trousers, a green cotton scarf. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_lin", (.80, .66, .42), .9, bump=.35, bscale=80), K.pbr("z_tr2", (.10, .055, .025), .8, bump=.2, bscale=70)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
    bpy.context.view_layer.update()
    E = K.empty("zsc", (0, 0, 0))
    sc = K.pbr("scf", (.02, .24, .08), .9, bump=.6, bscale=60, col2=(.03, .32, .12), cscale=14, sss=.1)
    n = 40
    K.tube("zs", [(.100 * math.cos(2 * PI * i / n), .102 * math.sin(2 * PI * i / n) + .004, .014 * math.sin(4 * PI * i / n)) for i in range(n + 1)], .032, sc, E)
    K.tube("zs", [(.110 * math.cos(2 * PI * i / n), .115 * math.sin(2 * PI * i / n), -.036 + .012 * math.cos(6 * PI * i / n)) for i in range(n + 1)], .028, sc, E)
    K.tube("zs", [(-.03, -.115, -.03), (-.01, -.150, -.09), (.02, -.155, -.16)], .040, sc, E, [.7, 1.1, .3])
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .012, 1.490)))
    return z


# ---------------------------------------------------------------- umbrellas
RIB, SEG_ = 8, 6


def canopy(o_, L=.62, sag=.16, flip=0.):
    """Points of the cloth. o_ 0 folded .. 1 open; flip 0..1 blown inside out. The tip of the pole is the origin."""
    n = RIB * SEG_
    s = np.linspace(0, 1, 11)
    ph = np.radians((1 - o_) * 5 + o_ * (86 - 52 * s))
    ph = ph * (1 - flip) + np.radians(104 + 26 * s) * flip
    ds = L / 10
    r = np.concatenate([[0], np.cumsum(np.sin((ph[1:] + ph[:-1]) / 2) * ds)])
    z = -np.concatenate([[0], np.cumsum(np.cos((ph[1:] + ph[:-1]) / 2) * ds)])
    a = np.arange(n) * 2 * PI / n
    c = np.abs(np.sin(a * RIB / 2))                                                      # 0 on a rib, 1 between two
    rr = r[:, None] * (1 - (sag * o_ + .0 * (1 - o_)) * c[None] ** 1.4 * s[:, None]) + (1 - o_) * .035 * c[None] * s[:, None] ** .6 + .012 * (1 - o_)
    zz = z[:, None] + (.045 * o_ * (1 - 2 * flip)) * L / .62 * c[None] * s[:, None] ** 2
    return np.stack([rr * np.cos(a)[None], rr * np.sin(a)[None], np.broadcast_to(zz, rr.shape)], 2).reshape(-1, 3)


class Um:
    """An umbrella: grip at the origin, tip at z = H. set(open, flip)."""

    def __init__(self, col=0, L=.62, H=.86, par=None, loc=(0, 0, 0), rot=(0, 0, 0), holes=0, seed=1, name="um", o=1., crook=True):
        a, b = PAIRS[col % len(PAIRS)]
        E = self.E = K.empty(name, loc, par)
        E.rotation_mode = "ZYX"                                                          # it spins about its own pole, then it leans
        E.rotation_euler = rot
        self.L, self.H = L, H
        q = L / .62
        K.tube(name, [(0, 0, -.02), (0, 0, H + .05 * q)], .010 * q, mat("ump", (.30, .28, .24), .3, 1.), E)
        if crook:
            K.tube(name, [(0, 0, .09 * q), (0, 0, -.05 * q), (.012 * q, 0, -.12 * q), (.055 * q, 0, -.15 * q), (.095 * q, 0, -.115 * q), (.10 * q, 0, -.07 * q)], .019 * q, mat("gwd", (.42, .20, .07), .5, coat=.4), E)
        n = RIB * SEG_
        rnd = random.Random(seed)
        HO = [(rnd.uniform(.25, .95) * L * .85, rnd.uniform(0, 2 * PI), rnd.uniform(.05, .11) * q) for _ in range(holes)]
        P = canopy(1., L).reshape(11, n, 3)
        f, g = [], []
        for j in range(10):
            for i in range(n):
                p = (P[j, i] + P[j + 1, (i + 1) % n]) / 2
                if all(math.hypot(p[0] - h * math.cos(e), p[1] - h * math.sin(e)) > w for h, e, w in HO):
                    f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
                    g.append(i // SEG_ % 2)
        self.o = K.mesh(name, P.reshape(-1, 3), f, cloth(a), E, loc=(0, 0, H))
        self.o.data.materials.append(cloth(b))
        self.o.data.polygons.foreach_set("material_index", g)
        md = self.o.modifiers.new("t", "SOLIDIFY")
        md.thickness = .006 * q
        self.k = None
        self.set(o)

    def set(self, o_=1., flip=0.):
        k = (round(o_, 3), round(flip, 3))
        if k != self.k:
            self.k = k
            self.o.data.vertices.foreach_set("co", canopy(o_, self.L, flip=flip).astype(np.float32).ravel())
            self.o.data.update()


def proto(col, o_=1., L=.62, H=.86, crook=True):
    """One mesh with cloth, pole and crook, to be copied a thousand times."""
    key = "pro%d%.2f%.2f%d" % (col, o_, L, crook)
    me = bpy.data.meshes.get(key)
    if me:
        return me
    a, b = PAIRS[col % len(PAIRS)]
    P = canopy(o_, L)
    n = RIB * SEG_
    v, f, g = [(p[0], p[1], p[2] + H) for p in P], [], []
    for j in range(10):
        for i in range(n):
            f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
            g.append(i // SEG_ % 2)
    q = L / .62
    path = [(0, 0, H + .05 * q), (0, 0, .05 * q)] + ([(0, 0, -.05 * q), (.012 * q, 0, -.12 * q), (.055 * q, 0, -.15 * q), (.095 * q, 0, -.115 * q), (.10 * q, 0, -.07 * q)] if crook else [])
    for k in range(len(path) - 1):
        p, r = Vector(path[k]), (.010 if k == 0 else .019) * q
        d = Vector(path[k + 1]) - p
        X = d.to_track_quat("Z", "Y").to_matrix()
        s = len(v)
        for h in (0, 1):
            for i in range(8):
                v.append(tuple(p + d * h + X @ Vector((r * math.cos(i * PI / 4), r * math.sin(i * PI / 4), 0))))
        for i in range(8):
            f.append((s + i, s + (i + 1) % 8, s + 8 + (i + 1) % 8, s + 8 + i))
            g.append(2)
    me = bpy.data.meshes.new(key)
    me.from_pydata([tuple(map(float, x)) for x in v], [], f)
    for m in (cloth(a), cloth(b), mat("gwd", (.42, .20, .07), .5, coat=.4)):
        me.materials.append(m)
    me.polygons.foreach_set("material_index", g)
    me.polygons.foreach_set("use_smooth", [True] * len(f))
    return me


def many(P, o_=1., L=.62, par=None, crook=True, cols=(0, 1, 2, 3, 4), H=.86):
    """P = [(x, y, z, rx, ry, rz, scale)]; returns the objects."""
    out = []
    for i, p in enumerate(P):
        o = bpy.data.objects.new("mu", proto(cols[i % len(cols)], o_, L, H, crook))
        K.link(o, par)
        o.location, o.rotation_euler, o.scale = p[:3], p[3:6], (p[6],) * 3
        out.append(o)
    return out


def hold(b, E, side, off=(0, -.05, -.06), rot=(0, 0, 0)):
    G.hold(b, E, side, off, rot)


# ---------------------------------------------------------------- the desert
def light(look="noon", sunx=1., far=46, k=1.):
    """noon | evening | storm | night | morning."""
    D = dict(noon=([(0, (.98, .80, .46)), (.15, (.98, .84, .54)), (.22, (.24, .80, .72)), (.36, (.04, .50, .56)), (1, (.01, .24, .34))], (.13, .20, .19), 4.6, (1, .87, .62), 200, (1, .88, .66)),
             evening=([(0, (.98, .48, .10)), (.15, (.98, .52, .12)), (.21, (.92, .52, .18)), (.32, (.18, .42, .38)), (.5, (.03, .22, .27)), (1, (.01, .07, .11))], (.06, .10, .10), 3.0, (1, .56, .22), 190, (1, .78, .50)),
             storm=([(0, (.62, .46, .16)), (.15, (.60, .46, .18)), (.20, (.16, .30, .28)), (.34, (.05, .14, .16)), (1, (.01, .04, .06))], (.05, .08, .08), 1.7, (1, .74, .40), 170, (.96, .92, .74)),
             night=([(0, (.07, .22, .22)), (.15, (.06, .20, .20)), (.32, (.012, .07, .09)), (1, (.002, .014, .026))], (.014, .028, .030), .9, (.55, .92, .86), 80, (.80, .95, .84)),
             morning=([(0, (.98, .72, .34)), (.15, (.98, .76, .40)), (.21, (.40, .80, .66)), (.34, (.06, .46, .50)), (1, (.01, .20, .29))], (.09, .14, .13), 3.6, (1, .76, .44), 190, (1, .86, .62)))[look]
    K.world(D[1], 1)
    q = far / 44
    H_.gradient((0, far, -12 * q), (240 * q, 180 * q), [(c[0] * (.5 if c[0] < 1 else 1), c[1]) for c in D[0]], 1.)
    K.light("SUN", (0, 0, 9), D[2] * k, D[3], .03, None).rotation_euler = (-.72, .80 * sunx, 0)
    K.light("AREA", (-2.8 * sunx, -4.2, 3.6), D[4], D[5], 2.4, (0, .6, 1.2)).visible_glossy = False


def dune(x, y, seed=1., flat=3.2):
    """Height of the sand: long crests, flat round the actors."""
    d = math.hypot(x, y)
    k = ease(seg(d, flat, flat + 9))
    w = y * .16 + 1.3 * K.fbm(x * .05 + seed, y * .04, seed, 3)
    s = (w % 1)
    r = (s / .72 if s < .72 else (1 - s) / .28)                                          # slow up, steep down
    return k * (2.2 * r * (.55 + .5 * K.fbm(x * .06, y * .06 + seed, 3, 2)) * (.7 + .012 * d) - .25) + .02 * K.fbm(x * .8, y * .8, 2, 3)


def sand(look="noon", seed=1., size=(110, 70), y=24, flat=3.2, n=230):
    c = dict(noon=((.80, .46, .13), (.88, .56, .20)), evening=((.72, .33, .08), (.84, .44, .12)), storm=((.50, .32, .12), (.42, .25, .09)), night=((.16, .17, .11), (.12, .13, .09)), morning=((.80, .44, .13), (.86, .54, .19)))[look]
    m = K.pbr("snd" + look, c[0], .92, col2=c[1], cscale=.25)
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    tc, wv, bp, ns, b2 = N("ShaderNodeTexCoord"), N("ShaderNodeTexWave"), N("ShaderNodeBump"), N("ShaderNodeTexNoise"), N("ShaderNodeBump")
    wv.bands_direction = "Y"
    wv.inputs["Scale"].default_value, wv.inputs["Distortion"].default_value, wv.inputs["Detail"].default_value, wv.inputs["Detail Scale"].default_value = 2.6, 5., 2., .5
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = .55, .05
    ns.inputs["Scale"].default_value, b2.inputs["Strength"].default_value, b2.inputs["Distance"].default_value = 160, .25, .01
    L(tc.outputs["Object"], wv.inputs[0])
    L(tc.outputs["Object"], ns.inputs["Vector"])
    L(wv.outputs[1], bp.inputs["Height"])
    L(ns.outputs[0], b2.inputs["Height"])
    L(bp.outputs[0], b2.inputs["Normal"])
    L(b2.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"])
    h = lambda x, yy: dune(x, yy, seed, flat)
    o = K.terrain("sand", m, size, n, lambda x, yy: h(x, yy + y))
    o.location = (0, y, 0)
    return h


def cactus(loc=(0, 0, 0), s=1., seed=1, face=False):
    """A saguaro with two arms; face = a pair of dry eyes. Returns (empty, eyes)."""
    E = K.empty("cac", loc)
    E.scale = (s,) * 3
    g = K.pbr("cag", (.05, .24, .07), .7, bump=.2, bscale=30, coat=.1)
    sp = K.pbr("csp", (.92, .84, .58), .6)

    def limb(P, r):
        n, k = 28, 11 * 3
        Q = W.line(P, np.linspace(0, 1, n))
        v = []
        for j in range(n):
            u = j / (n - 1)
            d = Vector(Q[min(n - 1, j + 1)] - Q[max(0, j - 1)])
            X = d.to_track_quat("Z", "X").to_matrix()
            rr = r * (1 - .12 * u) * math.sqrt(max(.0004, 1 - max(0, (u - .86) / .14) ** 2)) * (.86 + .14 * min(1, u * 6))
            for i in range(k):
                a = 2 * PI * i / k
                v.append(tuple(Vector(Q[j]) + X @ Vector((math.cos(a), math.sin(a), 0)) * rr * (1 + .13 * math.cos(11 * a))))
        o = K.mesh("cac", v, [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(n - 1) for i in range(k)], g, E)
        q = random.Random(seed)
        f, w = [], []
        for j in range(1, n - 1):
            for i in range(0, k, 3):
                p = Vector(v[j * k + i])
                d = (p - Vector(Q[j])).normalized()
                for _ in range(2):
                    e = (d + Vector((q.gauss(0, .5), q.gauss(0, .5), q.gauss(0, .5)))).normalized() * .05
                    t = d.cross(Vector((0, 0, 1))).normalized() * .0022
                    w += [tuple(p - t), tuple(p + t), tuple(p + e)]
                    f.append((len(w) - 3, len(w) - 2, len(w) - 1))
        K.mesh("cac", w, f, sp, E, smooth=False)
        return o
    limb([(0, 0, -.1), (0, 0, .5), (.01, 0, 1.2), (0, 0, 1.9)], .20)
    limb([(.10, 0, .72), (.42, 0, .74), (.50, 0, .95), (.50, 0, 1.40)], .115)
    limb([(-.10, 0, .92), (-.36, 0, .95), (-.44, 0, 1.12), (-.43, 0, 1.45)], .10)
    ey = Z5.eyes(E, .075, .085, -.185, 1.50) if face else None
    if face:
        K.tube("cac", [(-.05, -.215, 1.30), (0, -.222, 1.305), (.05, -.215, 1.30)], .011, INK(), E)
    return E, ey


class Stall:
    """The shop: a counter, a striped roof, umbrellas on every hook. Actors stand behind (y = .55) or in front."""

    def __init__(self, loc=(0, 0, 0), rot=0., n=26, sign=True, seed=1, back=True, roof=True):
        E = self.E = K.empty("stall", loc)
        E.rotation_euler.z = rot
        w = WOOD()
        K.prim("cube", "st", w, E, loc=(0, 0, .40), scale=(1.45, .28, .40), size=2, bevel=.02)
        K.prim("cube", "st", mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6), E, loc=(0, 0, .83), scale=(1.55, .36, .03), size=2, bevel=.015)
        n_ = 14
        for i in range(n_):
            x = lerp(-1.38, 1.38, i / (n_ - 1))
            K.prim("cube", "st", cloth(SAFF if i % 2 else CREAM), E, loc=(x, -.285, .42), scale=(.099, .008, .33), size=2)
        for x in (-1.5, 1.5):
            for y in (-.15, 1.3):
                K.prim("cylinder", "st", w, E, loc=(x, y, 1.15), radius=.035, depth=2.4, vertices=20)
        if roof:
            m, k = 57, 13
            v, f, g = [], [], []
            for j in range(k):
                u = j / (k - 1)
                for i in range(m):
                    x = lerp(-1.75, 1.75, i / (m - 1))
                    if u < .8:
                        p = (x, lerp(1.55, -.62, u / .8), lerp(2.72, 2.22, u / .8) + .03 * math.sin(i * .9))
                    else:
                        p = (x, -.64, 2.22 - (u - .8) / .2 * (.20 + .06 * abs(math.sin((i % 4) / 4 * PI))))
                    v.append(p)
            for j in range(k - 1):
                for i in range(m - 1):
                    f.append((j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i))
                    g.append(i // 4 % 2)
            o = K.mesh("st", v, f, cloth(VERM), E)
            o.data.materials.append(cloth(CREAM))
            o.data.polygons.foreach_set("material_index", g)
            o.modifiers.new("t", "SOLIDIFY").thickness = .012
        q = random.Random(seed)
        P = []
        for i in range(n):
            x = lerp(-1.4, 1.4, (i % 9) / 8) + q.uniform(-.04, .04)
            P.append((x, 1.25 - .42 * (i // 9), 2.42 - .10 * (i // 9) - q.uniform(0, .12), PI, q.uniform(-.1, .1), q.uniform(0, 6), .62))
        self.U = many(P, 0., .62, E)
        if back:                                                                         # a wall of open ones behind
            many([(lerp(-1.5, 1.5, i / 4) + (.18 if j % 2 else -.1), 1.55, .50 + .62 * j, PI / 2, 0, q.uniform(0, 1), .74) for j in range(3) for i in range(5)], 1., .62, E, False)
        self.bk = [barrel((x, y, 0), E, i) for i, (x, y) in enumerate(((-1.95, -.35), (1.98, -.30)))]
        if sign:
            p = tag_plane("sg", os.path.join(IMG, "s12_shop.png"), .80, .19, E)
            p.location = (0, -.72, 2.66)
            K.prim("cube", "st", w, E, loc=(0, -.68, 2.66), scale=(.86, .022, .235), size=2, bevel=.02)


def barrel(loc, par=None, seed=1, n=7):
    E = K.empty("bar", loc, par)
    V.lathe("ba", [(.0, .02), (.21, .02), (.25, .20), (.255, .36), (.22, .58), (.20, .58), (.21, .40), (0, .30)], WOOD(), E, n=40)
    for z in (.12, .48):
        K.prim("torus", "ba", GOLD(), E, loc=(0, 0, z), major_radius=.238, minor_radius=.011, major_segments=50)
    q = random.Random(seed)
    many([(.10 * math.cos(i * 2.4), .10 * math.sin(i * 2.4), .95 + q.uniform(-.05, .1), PI + q.uniform(-.2, .2), q.uniform(-.2, .2), q.uniform(0, 6), .85) for i in range(n)], 0., .62, E)
    return E


def letter(par=None, s=1., text=True, open_=True):
    """The letter: folded yellow paper with one line on it; the sheet stands in the xz plane, its writing towards -y."""
    E = K.empty("let", (0, 0, 0), par)
    E.scale = (s,) * 3
    n = 16
    v = [(x, .012 * math.sin(3 * PI * j / n) + .010 * abs(j / n - .5), lerp(-.13, .13, j / n)) for j in range(n + 1) for x in (-.20, .20)]
    K.mesh("le", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)], K.pbr("lep", (.90, .72, .40), .9, bump=.3, bscale=40, sss=.15), E).modifiers.new("t", "SOLIDIFY").thickness = .003
    if text:
        p = tag_plane("lt", os.path.join(IMG, "s12_letter.png"), .18, .105, E)
        p.location = (0, -.022, 0)
    return E


def envelope(par=None, s=1.):
    """The envelope, open at the top, no name on it, only the print of a small webbed hand."""
    E = K.empty("env", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("lep", (.86, .64, .32), .9, bump=.3, bscale=40)
    K.prim("cube", "en", m, E, scale=(.20, .010, .13), size=2, bevel=.006)
    K.mesh("en", [(-.20, .0, .13), (.20, .0, .13), (.03, .03, .27), (-.03, .03, .27)], [(0, 1, 2, 3)], m, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
    hand((0, -.013, 0), E, .8)
    return E


def hand(loc, par, s=1., col=(.40, .17, .04)):
    """A print of a small round-fingered hand."""
    k = K.pbr("prn", col, .9)
    E = K.empty("hp", loc, par)
    E.scale = (s,) * 3
    K.prim("uv_sphere", "hp", k, E, scale=(.040, .003, .034), segments=30, ring_count=12)
    for a in (-1.0, -.35, .35, 1.0):
        K.tube("hp", [(.03 * math.sin(a), 0, .03 * math.cos(a)), (.085 * math.sin(a), 0, .085 * math.cos(a))], .010, k, E).scale.y = .3
        K.prim("uv_sphere", "hp", k, E, loc=(.09 * math.sin(a), 0, .09 * math.cos(a)), scale=(.016, .003, .016), segments=20, ring_count=10)
    return E


# ---------------------------------------------------------------- the ship
class Ship:
    """The flying umbrella. A round wooden deck (radius 1.5) with a brass rail, a pole with a wheel, and high above the deck a striped canopy; a bubble of air round the deck. Deck floor at z = 0.
    set(t, open) turns the canopy; the crook hangs under the deck."""

    def __init__(self, loc=(0, 0, 0), s=1., canopy_=True, bubble=True, L=5.2, H=6.4, lamp=60, inside=True, col=0):
        E = self.E = K.empty("ship", loc)
        E.scale = (s,) * 3
        w = mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6)
        K.prim("cylinder", "sh", w, E, loc=(0, 0, -.06), radius=1.5, depth=.12, vertices=90, bevel=.03)
        V.lathe("sh", [(1.42, -.10), (1.30, -.34), (.80, -.62), (.22, -.82), (.11, -.90), (0, -.92)], cloth(VERM), E, n=80)
        for q in (-.14, .0):
            K.prim("torus", "sh", GOLD(), E, loc=(0, 0, q - .02), major_radius=1.50, minor_radius=.035, major_segments=100)
        if inside:
            for i in range(20):
                a = 2 * PI * i / 20
                K.prim("cylinder", "sh", GOLD(), E, loc=(1.40 * math.cos(a), 1.40 * math.sin(a), .36), radius=.016, depth=.72, vertices=14)
            K.prim("torus", "sh", w, E, loc=(0, 0, .74), major_radius=1.40, minor_radius=.034, major_segments=100)
        K.tube("sh", [(0, .35, -.02), (0, .35, H)], .055, K.pbr("pol", (.86, .62, .30), .4, .25, coat=.5), E)
        K.tube("sh", [(0, 0, -.85), (0, 0, -1.7), (.06, 0, -2.15), (.36, 0, -2.42), (.70, 0, -2.2), (.74, 0, -1.9)], .12, mat("gwd", (.42, .20, .07), .5, coat=.4), E)
        self.u = None
        if canopy_:
            self.u = Um(col, L, H, E, (0, .35, 0), crook=False, name="shu")
            for i in range(8):
                a = 2 * PI * i / 8
                self.rib = K.tube("sh", [(0, .35, H * .72), (.42 * L * math.cos(a), .35 + .42 * L * math.sin(a), H - .10 * L)], .022, GOLD(), E)
                self.rib.name = "shrib"
        if bubble:
            m = K.pbr("bub", (.70, .95, .88), .03, coat=1., alpha=.055)
            o = K.prim("uv_sphere", "bub", m, E, loc=(0, 0, .75), scale=(1.95, 1.95, 1.75), segments=90, ring_count=60)
            o.visible_shadow = False
        lm = K.pbr("lam", (1, .74, .30), .4, emit=(1, .62, .20), es=5)
        K.prim("uv_sphere", "sh", lm, E, loc=(0, .35, 1.95), scale=(.10, .10, .13), segments=30, ring_count=20)
        if lamp:
            l = K.light("POINT", (0, .10, 1.95), lamp, (1, .74, .42), .12, None, E)
            l.visible_glossy = False
        self.w = K.empty("wh", (0, .16, 1.02), E)
        K.prim("torus", "sh", w, self.w, rot=(PI / 2, 0, 0), major_radius=.24, minor_radius=.022, major_segments=60)
        for i in range(6):
            a = i * PI / 3
            K.tube("sh", [(0, 0, 0), (.32 * math.cos(a), 0, .32 * math.sin(a))], .015, w, self.w)
        K.prim("cylinder", "sh", GOLD(), self.w, rot=(PI / 2, 0, 0), radius=.05, depth=.05, vertices=30)

    def set(self, t, o_=1., turn=.10):
        self.w.rotation_euler.y = .35 * math.sin(t * .9)
        if self.u:
            self.u.set(o_)
            self.u.E.rotation_euler.z = t * turn
            for o in self.E.children:
                if o.name.startswith("shrib"):
                    o.hide_render = o_ < .5


# ---------------------------------------------------------------- the skies
def stars(n=420, seed=11, r=(30, 60), up=False):
    q = np.random.default_rng(seed)
    a, h = q.uniform(.2, PI - .2, n), q.uniform(-.35, 1.1, n)
    d = q.uniform(*r, n)
    D = W.Dots(n, (.95, .95, .80), 5., "star")
    D.set(np.stack([d * np.cos(h) * np.cos(a), d * np.cos(h) * np.sin(a), d * np.sin(h)], 1), q.uniform(.015, .055, n) * d / 45)
    D.o.visible_shadow = False
    return D


def space(k=1., key=(-3.4, -4.2, 3.6), sun=(.5, .9)):
    """Black teal space with stars, a sun from the left and a warm lamp."""
    K.world((.006, .014, .020), 1)
    H_.gradient((0, 70, -60), (400, 260), [(0, (.004, .03, .045)), (.30, (.010, .058, .064)), (.42, (.004, .026, .034)), (1, (.001, .005, .010))], 1.)
    stars()
    K.light("SUN", (0, 0, 9), 3.2 * k, (1, .88, .66), .02, None).rotation_euler = (-sun[0], -sun[1], 0)
    K.light("AREA", key, 110 * k, (1, .86, .64), 2., (0, 0, 1.1)).visible_glossy = False


def ball(loc, r, fn, rot=(0, 0, 0), glow=.5, seg_=200, name="pl", rough=.8, air=None, thick=1.03):
    """A planet painted by fn(co unit) -> (r, g, b, glow). air = colour of a thin shell."""
    E = K.empty(name, loc)
    E.rotation_euler = rot
    E.scale = (r,) * 3
    o = K.prim("uv_sphere", name, TB.painted("pp" + name, rough, .0, 9., glow), E, segments=seg_, ring_count=seg_ // 2)
    TB.paint(o, lambda c, n: fn(c))
    if air:
        m = bpy.data.materials.new("air")
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        N, L = nt.nodes.new, nt.links.new
        o_, mx, tr, em, lw, pw = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeLayerWeight"), N("ShaderNodeMath")
        em.inputs[0].default_value, em.inputs[1].default_value = (*air, 1), 1.2
        lw.inputs[0].default_value = .5
        pw.operation, pw.inputs[1].default_value = "POWER", 2.2
        L(lw.outputs["Facing"], pw.inputs[0])
        L(pw.outputs[0], mx.inputs[0])
        L(tr.outputs[0], mx.inputs[1])
        L(em.outputs[0], mx.inputs[2])
        L(mx.outputs[0], o_.inputs[0])
        a = K.prim("uv_sphere", name, m, E, scale=(thick,) * 3, segments=120, ring_count=70)
        a.visible_shadow = False
    return E


def cobalt(c):
    """HD 189733 b: deep blue with streaks."""
    s = K.fbm(c.x * 1.2, c.y * 1.2, c.z * 7, 4) + .5 * math.sin(c.z * 16 + 2.5 * K.fbm(c.x * 2, c.y * 2, c.z * 2, 3))
    k = seg(s, -.7, .9)
    d = seg(-c.x * .55 - c.y * .6 + c.z * .35, -.35, .6)
    a = TB.mix((.006, .05, .20), (.10, .42, .62), k ** 1.4)
    return (*a, .06 + .55 * d)


def twoface(c, edge=None):
    """A world with one burning and one dark face; day on the -x side."""
    d = seg(-c.x + .10 * K.fbm(c.x * 3, c.y * 3, c.z * 3, 4), -.18, .30)
    s = seg(K.fbm(c.x * 2, c.y * 2, c.z * 6, 5), -.5, .6)
    day = TB.mix((.95, .34, .03), (1, .74, .22), s)
    nt = TB.mix((.012, .020, .026), (.04, .05, .055), s)
    return (*TB.mix(nt, day, d), .04 + 1.3 * d)


def lavaball(c):
    r = K.ridge(c.x * 2.2, c.y * 2.2, c.z * 2.2, 5)
    k = seg(r, .9, 1.7)
    d = seg(-c.x, -.25, .4)
    return (*TB.mix((.05, .020, .012), (1, .32, .03), k), .02 + 2.2 * k * d)


def clouds(cols, y=(6, 10, 16, 24), z=(-1.9, -1.6, -1.2, -.8), a=(.5, .7, 1.1, 1.7), glow=.25, seed=0, name="clg"):
    """Banks of cloud, one behind the other, painted from the dark (low) to the light (high) colour."""
    m = TB.painted(name, .95, .0, 9., glow)
    out = []
    for i, (yy, z0, h) in enumerate(zip(y, z, a)):
        o = K.terrain("cl", m, (90, 6), 130, lambda x, q, i=i, h=h: h * (.8 * K.fbm(x * .16 + i * 7 + seed, q * .3 + i, 5, 5) + .4 * math.sin(x * .3 + i + seed)))
        o.location = (0, yy, z0)
        TB.paint(o, lambda c, nn, h=h: (*TB.mix(cols[0], cols[1], seg(c.z / h, -.5, .9)), .5))
        out.append(o)
    return out


def drift(O, t, v=1.):
    for i, o in enumerate(O):
        o.location.x = 14 - (t * v * (2.2 - .4 * i) + 7 * i) % 28


class Shards:
    """Splinters that fly through a box. set(t, speed, dir) where dir is a unit vector; they lie along their way."""

    def __init__(self, n, box, col=(.60, .92, .95), es=.5, size=(.05, .16), seed=1, name="shd", alpha=.75, thin=.16, metal=0., rough=.04, spin=0.):
        q = np.random.default_rng(seed)
        self.n, self.box, self.spin = n, np.array(box, float), spin
        self.P = q.uniform(0, 1, (n, 3))
        self.s = q.uniform(*size, n)
        self.v = q.uniform(.8, 1.25, n)
        self.a = q.uniform(0, 6.28, n)
        self.r = q.uniform(-.25, .25, (n, 3))
        B = np.array([(0, 0, 1), (1, 0, .1), (0, 1, -.1), (-1, 0, .05), (0, -1, -.05), (0, 0, -1)], float) * (thin, thin, 1)
        self.B = B
        F = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)]
        self.o = K.mesh(name, np.zeros((n * 6, 3)), [tuple(x + 6 * k for x in f) for k in range(n) for f in F], K.pbr(name, col, rough, metal, emit=col, es=es, coat=1., alpha=alpha), None, smooth=False)
        self.o.visible_shadow = False
        self.P0 = None

    def set(self, t, speed=8., d=(-1, 0, -.08), k=1.):
        d = np.array(d, float)
        d /= np.linalg.norm(d)
        lo, hi = self.box[:, 0], self.box[:, 1]
        P = lo + ((self.P + np.outer(self.v * speed * t, d) / (hi - lo)) % 1) * (hi - lo)
        self.P0 = P
        ax = d + self.r
        if self.spin:
            w = self.a[:, None] + t * self.spin * self.v[:, None]
            ax = ax * .3 + np.concatenate([np.cos(w), np.sin(w * 1.3), np.sin(w)], 1)
        ax /= np.linalg.norm(ax, axis=1)[:, None]
        u = np.cross(ax, (0.2, .9, .35))
        u /= np.linalg.norm(u, axis=1)[:, None]
        w = np.cross(ax, u)
        s = (self.s * k)[:, None, None]
        out = P[:, None] + s * (self.B[None, :, 0:1] * u[:, None] + self.B[None, :, 1:2] * w[:, None] + self.B[None, :, 2:3] * ax[:, None])
        self.o.data.vertices.foreach_set("co", out.astype(np.float32).ravel())
        self.o.data.update()


class Drops:
    """Round drops that fall through a box; stretch = how long they are. set(t, v, wind, floor)."""

    def __init__(self, n, box, col=(.70, .88, .86), es=.35, r=(.012, .02), stretch=1., seed=1, name="drp", alpha=1., rough=.05, metal=0.):
        q = np.random.default_rng(seed)
        self.D = W.Dots(n, col, es, name)
        m = K.pbr(name, col, rough, metal, emit=col, es=es, coat=1., alpha=alpha)
        self.D.o.data.materials[0] = m
        self.D.o.visible_shadow = False
        self.n, self.box, self.st = n, np.array(box, float), stretch
        self.P, self.r, self.v = q.uniform(0, 1, (n, 3)), q.uniform(*r, n), q.uniform(.85, 1.15, n)

    def pos(self, t, v=6., wind=0.):
        lo, hi = self.box[:, 0], self.box[:, 1]
        q = (self.P[:, 2] - t * v * self.v / (hi[2] - lo[2])) % 1
        z = lo[2] + q * (hi[2] - lo[2])
        return np.stack([lo[0] + ((self.P[:, 0] + wind * (1 - q) * .2) % 1) * (hi[0] - lo[0]), lo[1] + self.P[:, 1] * (hi[1] - lo[1]), z], 1)

    def set(self, t, v=6., wind=0., k=1., P=None):
        P = self.pos(t, v, wind) if P is None else P
        r = self.r * k
        V_ = self.D.V * (1, 1, self.st)
        self.D.o.data.vertices.foreach_set("co", (P[:, None] + r[:, None, None] * V_[None]).astype(np.float32).ravel())
        self.D.o.data.update()


def under(P, c, r=.62, z=None):
    """Which points lie in the shadow of an umbrella with its tip at c?"""
    d = np.hypot(P[:, 0] - c[0], P[:, 1] - c[1])
    return (d < r) & (P[:, 2] < c[2] - .28 * (d / r) ** 2)


def bowl(scale=.56):
    """A glass bowl on Burghi's head (only when he likes)."""
    B = S3.bowl(scale)
    B.parent, B.location = bpy.data.objects["b_head"], (0, 0, .24)
    return B


def lava(size=(120, 80), y=34, z=-.25, scale=.55, name="lav", amp=.10, es=1.7, n=150):
    """An ocean of molten rock with floating crusts. Returns move(t)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    tc, ns, vo, cr, mp = N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeTexVoronoi"), N("ShaderNodeValToRGB"), N("ShaderNodeMixRGB")
    ns.noise_dimensions, vo.voronoi_dimensions, vo.feature = "4D", "4D", "F1"
    vo.feature = "SMOOTH_F1"
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = scale * 2.2, 5
    vo.inputs["Scale"].default_value = scale
    mp.inputs[0].default_value = .22
    L(tc.outputs["Object"], ns.inputs["Vector"])
    L(tc.outputs["Object"], mp.inputs[1])
    L(ns.outputs[1], mp.inputs[2])
    L(mp.outputs[0], vo.inputs["Vector"])
    L(vo.outputs[0], cr.inputs[0])
    e = cr.color_ramp.elements
    e[0].position, e[0].color, e[1].position, e[1].color = .30, (.02, .010, .008, 1), .80, (1, .24, .008, 1)
    for p, c in ((.46, (.10, .02, .006, 1)), (.58, (.80, .045, .002, 1))):
        q = e.new(p)
        q.color = c
    b.inputs["Base Color"].default_value = (.016, .010, .008, 1)
    L(cr.outputs[0], b.inputs["Emission Color"])
    mr = N("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = .42, .85, 0, es
    L(vo.outputs[0], mr.inputs[0])
    L(mr.outputs[0], b.inputs["Emission Strength"])
    b.inputs["Roughness"].default_value = .8
    b.inputs["Specular IOR Level"].default_value = .03          # no pale sheen towards the horizon
    o = K.terrain(name, m, size, n, lambda x, yy: amp * K.fbm(x * .3, yy * .3, 2, 3))
    o.location = (0, y, z)

    def move(t):
        ns.inputs["W"].default_value = t * .10
        vo.inputs["W"].default_value = t * .13
    move(0)
    return move


def rock(par=None, r=.4, seed=1, col=(.10, .055, .035), hot=.0, sub=4):
    """A lumpy stone; hot = glow in its cracks."""
    o = K.prim("ico_sphere", "rck", K.pbr("rck%.1f" % hot, col, .9, bump=1., bscale=4, col2=(.20, .10, .06), cscale=2, emit=(1, .20, .02) if hot else None, es=hot), par, subdivisions=sub)
    c = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", c)
    c = c.reshape(-1, 3)
    for i, p in enumerate(c):
        c[i] = p * r * (1 + .30 * K.fbm(p[0] * 1.3 + seed * 7, p[1] * 1.3, p[2] * 1.3, 4))
    o.data.vertices.foreach_set("co", c.ravel())
    o.data.update()
    return o


def water(size=(14, 10), loc=(0, 0, .02), col=(.01, .12, .13), rough=.03, bump=.06, bscale=5):
    m = K.pbr("wtr", col, rough, coat=1., bump=bump, bscale=bscale)
    return K.mesh("wtr", [(-size[0] / 2, -size[1] / 2, 0), (size[0] / 2, -size[1] / 2, 0), (size[0] / 2, size[1] / 2, 0), (-size[0] / 2, size[1] / 2, 0)], [(0, 1, 2, 3)], m, None, False, loc)


def puddle(loc, r=.8, seed=1, col=(.012, .13, .13)):
    """A puddle with a soft edge."""
    n = 60
    v = [(0, 0, 0)] + [(r * (1 + .22 * K.fbm(math.cos(a) * 1.4 + seed * 3, math.sin(a) * 1.4, seed, 3)) * math.cos(a), .72 * r * (1 + .22 * K.fbm(math.cos(a) * 1.4 + seed * 3, math.sin(a) * 1.4, seed, 3)) * math.sin(a), 0) for a in (2 * PI * i / n for i in range(n))]
    return K.mesh("pud", v, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], K.pbr("wtr", col, .03, coat=1., bump=.05, bscale=7), None, False, loc)


class Pond(Um):
    """An umbrella upside down with water in it: the cup stands on its tip."""

    def __init__(self, loc=(0, 0, 0), col=0, s=1., tilt=0., glow=0., rot=0.):
        Um.__init__(self, col, .62, .86, None, loc, (PI + tilt, 0, rot))
        self.E.scale = (s,) * 3
        self.E.location = (loc[0], loc[1], loc[2] + .90 * s)
        self.w = K.prim("cylinder", "pw", K.pbr("wtr", (.012, .16, .15), .03, coat=1., bump=.05, bscale=9, emit=(.02, .30, .26), es=glow), None, loc=(loc[0], loc[1], loc[2] + .245 * s), radius=.435 * s, depth=.004, vertices=60)


# ---------------------------------------------------------------- the customer
class Toad:
    """The spadefoot: round as a loaf, golden cat eyes, a sac that blows up when he calls. Faces -y, about .5 wide, origin on the floor."""

    def __init__(self, loc=(0, 0, 0), s=1., name="toad", lady=False, col=(.30, .30, .06)):
        R = self.R = K.empty(name, loc)
        R.scale = (s,) * 3
        self.B = B = K.empty(name + "b", (0, 0, .0), R)
        sk = TB.painted("tds" + name, .45, .5, 26, .05)
        bl = (.84, .72, .36)
        q = random.Random(3 if not lady else 9)
        SP = [(Vector((q.gauss(0, 1), q.gauss(0, 1), abs(q.gauss(0, 1)))).normalized(), q.uniform(.16, .34)) for _ in range(16)]

        def paint(c, n):
            d = c.normalized()
            k = min((d - p).length / w for p, w in SP)
            a = TB.mix((.10, .09, .018), col, seg(k + .25 * K.fbm(c.x * 9, c.y * 9, c.z * 9, 3), .75, 1.05))
            return (*TB.mix(bl, a, seg(d.z + .10 * K.fbm(c.x * 6, c.y * 6, 1, 3), -.30, -.02)), .1)
        o = K.prim("uv_sphere", name, sk, B, segments=90, ring_count=60)
        c = np.empty(len(o.data.vertices) * 3, np.float32)
        o.data.vertices.foreach_get("co", c)
        c = c.reshape(-1, 3)
        x, y, z = c.T.copy()
        f = np.clip(-y, 0, 1)
        c[:, 0] = x * (.27 - .035 * f)
        c[:, 1] = y * .29
        c[:, 2] = .205 + z * (.19 + .02 * f) + .035 * f
        w = 1 + .025 * np.array([K.fbm(a * 7, b_ * 7, d * 7, 2) for a, b_, d in zip(x, y, z)])
        c[:, :2] *= w[:, None]
        o.data.vertices.foreach_set("co", c.ravel())
        o.data.update()
        self.skin = o
        TB.paint(o, lambda p, n: paint(Vector((p.x, p.y, (p.z - .205))), n))
        m = K.pbr("tdl", col, .5, bump=.5, bscale=26, col2=(.13, .12, .025), cscale=9, coat=.2)
        self.m = m
        self.T = K.prim("uv_sphere", name, K.pbr("tth", (.90, .76, .34), .3, coat=.6, sss=.4), B, loc=(0, -.205, .115), scale=(.10, .09, .06), segments=50, ring_count=34)
        self.mo = K.tube(name, [(-.150, -.215, .205), (-.10, -.272, .188), (0, -.302, .180), (.10, -.272, .188), (.150, -.215, .205)], .0075, INK(), B)
        self.mi = K.prim("uv_sphere", name, K.pbr("tmi", (.34, .06, .025), .6), B, loc=(0, -.280, .180), scale=(.08, .03, .004), segments=30, ring_count=18)
        self.e = []
        gold, bk, wh = K.pbr("tye", (1., .60, .05), .06, coat=1., emit=(1, .50, .02), es=.25), K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.6)
        for sd in (-1, 1):
            H = K.empty("te", (sd * .125, -.165, .345), B)
            K.prim("uv_sphere", name, m, H, loc=(0, .018, -.012), scale=(.080, .072, .078), segments=40, ring_count=28)
            E = K.empty("te", (0, -.012, .0), H)
            K.prim("uv_sphere", name, gold, E, scale=(.069, .066, .069), segments=40, ring_count=28)
            P = K.empty("te", (0, -.052, 0), E)
            K.prim("uv_sphere", name, bk, P, scale=(.0125, .017, .044), segments=24, ring_count=18)
            K.prim("uv_sphere", name, wh, P, loc=(.016, -.012, .022), scale=(.010, .006, .010), segments=16, ring_count=10)
            LD = K.empty("te", (0, 0, 0), H)
            l = K.prim("uv_sphere", name, m, LD, loc=(0, -.004, .013), scale=(.080, .080, .078), segments=40, ring_count=28)
            K.keep(l, lambda c: c.z > 0)
            self.e.append((E, P, LD))
            for w_ in (0,) if not lady else (0, 1, 2):
                if lady:
                    K.tube(name, [(sd * .02 * w_, -.062, .040 + .006 * w_), (sd * (.028 + .024 * w_), -.100, .070)], .005, INK(), LD)
        self.a = []
        for sd in (-1, 1):
            A = K.empty("ta", (sd * .195, -.165, .135), B)
            K.tube(name, [(0, 0, 0), (sd * .075, -.045, -.035), (sd * .055, -.110, -.115)], .036, m, A, [1.1, .95, .7])
            for k in (-.8, 0, .8):
                K.tube(name, [(sd * .055, -.110, -.118), (sd * .055 + .05 * math.sin(k), -.110 - .055 * math.cos(k), -.124)], .013, m, A, [1.2, .9])
            self.a.append(A)
            Lg = K.empty("tl", (sd * .20, .10, .09), B)
            K.prim("uv_sphere", name, m, Lg, loc=(sd * .055, -.02, .0), rot=(0, 0, sd * .4), scale=(.085, .135, .085), segments=40, ring_count=26)
            for k in (-.7, 0, .7):
                K.tube(name, [(sd * .10, -.115, -.070), (sd * .12 + .075 * math.sin(k), -.18 - .055 * math.cos(k), -.080)], .015, m, Lg, [1.2, .8])
            K.prim("uv_sphere", name, INK(), Lg, loc=(sd * .10, -.02, -.076), scale=(.022, .032, .012), segments=20, ring_count=12)
        self.s = s

    def pose(self, t, look=(0, 0), blink=9., wide=0., call=0., talk=0., squash=0., arms=0., lids=0., tilt=0., yaw=None):
        """call 0..1 blows the sac; lids 0 awake .. 1 asleep; arms raises the hands."""
        br = .012 * math.sin(t * 5.2)
        self.B.scale = (1 + .5 * squash + br, 1 + .3 * squash, 1 - squash + br)
        self.B.rotation_euler = (-.16 * call, tilt, 0)
        c = 1. if not 0 <= blink < .2 else abs(1 - blink / .1)
        k = min(1 - lids, c)
        for E, P, LD in self.e:
            P.location = (look[0] * .026, -.054 + .010 * abs(look[0]), look[1] * .024)
            P.scale = (1 + 1.5 * wide, 1, 1 + .1 * wide)
            E.scale = (1 + .10 * wide,) * 3
            LD.rotation_euler.x = lerp(1.62, -.12, k)
        T_ = 1 + 1.35 * call + .06 * math.sin(t * 9)
        self.T.scale = (.10 * T_, .09 * T_, .06 * (1 + 2.6 * call))
        self.T.location = (0, -.205 - .07 * call, .115 + .0 * call)
        self.mi.scale = (.075, .03, .004 + .045 * talk)
        for A, sd in zip(self.a, (-1, 1)):
            A.rotation_euler = (-1.6 * arms + .12 * math.sin(t * 6 + sd) * arms, 0, 0)
        if yaw is not None:
            self.R.rotation_euler.z = yaw


def tadpoles(n=30, seed=1, box=((-.35, .35), (-.35, .35)), z=0., r=.012):
    """Small dark commas that wriggle. Returns move(t)."""
    q = random.Random(seed)
    m = K.pbr("tdp", (.03, .035, .012), .4, coat=.6)
    L = []
    for i in range(n):
        E = K.empty("tp", (0, 0, z))
        K.prim("uv_sphere", "tp", m, E, scale=(r, r * 1.35, r * .8), segments=16, ring_count=10)
        T_ = K.empty("tpt", (0, r, 0), E)
        K.mesh("tp", [(0, 0, r * .6), (0, 0, -r * .6), (0, r * 1.8, r * .7), (0, r * 1.8, -r * .6), (0, r * 3.6, 0)], [(0, 1, 3, 2), (2, 3, 4)], m, T_, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = r * .3
        L.append((E, T_, q.uniform(*box[0]), q.uniform(*box[1]), q.uniform(.03, .10), q.uniform(.4, 1.3) * q.choice((-1, 1)), q.random() * 6))

    def move(t, c=(0, 0)):
        for E, T_, x, y, R, w, p in L:
            a = t * w + p
            E.location = (c[0] + x + R * math.cos(a), c[1] + y + R * math.sin(a), z)
            E.rotation_euler.z = a + (PI if w > 0 else 0)
            T_.rotation_euler.z = .7 * math.sin(t * 16 + p)
    return move


class Storm:
    """A wall of cloud with a rain curtain and lightning inside. set(t, x-shift, flash)."""

    def __init__(self, y=26., z=3.5, w=60, seed=1, dark=1.):
        m = TB.painted("stc", .95, .0, 9., .35)
        self.E = K.empty("storm", (0, y, z))
        q = random.Random(seed)
        P = K.prim("ico_sphere", "sc", m, None, subdivisions=5)
        c = np.empty(len(P.data.vertices) * 3, np.float32)
        P.data.vertices.foreach_get("co", c)
        c = c.reshape(-1, 3)
        for i, p in enumerate(c):
            c[i] = p * (1 + .26 * K.fbm(p[0] * 2.2, p[1] * 2.2, p[2] * 2.2, 5))
        P.data.vertices.foreach_set("co", c.ravel())
        TB.paint(P, lambda p, n: (*TB.mix((.025, .06, .07), (.46, .50, .40), seg(p.z + .3 * p.x, -.35, 1.15)), .4))
        P.hide_render = True
        for i in range(120):
            o = bpy.data.objects.new("sc", P.data)
            K.link(o, self.E)
            u = q.uniform(-1, 1)
            o.location = (u * w / 2, q.uniform(-3, 3), lerp(-(z + 1) * (1 - .55 * abs(u)), 7 * (1 - .5 * u * u), i / 120))
            s = q.uniform(2.2, 4.8)
            o.scale, o.rotation_euler = (s * 1.4, s, s * .85), (0, 0, q.uniform(0, 6))
        cu = K.pbr("rcu", (.05, .10, .10), 1., alpha=.30)
        n = 80
        v = [(lerp(-w * .36, w * .36, i / n), 3.2 + .7 * math.sin(i * .7), h) for h in (0, -z - 1) for i in range(n + 1)]
        K.mesh("rcu", v, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], cu, self.E).visible_shadow = False
        self.L = [K.light("POINT", (x, -3.5, 1.5), 0, (.85, 1, .90), 1.5, None, self.E) for x in (-9, 3, 13)]

    def set(self, t, x=0., flash=0., k=0):
        self.E.location.x = x
        for i, l in enumerate(self.L):
            l.data.energy = 26000 * flash * (i == k)


# ---------------------------------------------------------------- under the ground
class Burrow:
    """The desert cut open like a cake: sand on top (z = 0), layers in front, and in them a small round room.
    c = centre of the room (x, z), r = its half axes. .E holds all of it; a toad stands at (x, y0, floor)."""

    def __init__(self, c=(0, -1.15), r=(.52, .40), look="evening", w=9., deep=5., y0=-.6, seed=1):
        E = self.E = K.empty("bur", (0, 0, 0))
        self.floor, self.y = c[1] - r[1] * .80, y0 + .40
        m = TB.painted("bus", .95, .4, 60, .03)
        n, k = 150, 90
        xs = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 1.6 * w + c[0]
        zs = np.concatenate([np.linspace(0, -2.2, 60), np.linspace(-2.35, -deep, k - 60)])

        def inside(x, z):
            a = math.atan2(z - c[1], x - c[0])
            return math.hypot((x - c[0]) / r[0], (z - c[1]) / r[1]) / (1 + .05 * math.sin(3 * a + seed) + .03 * math.sin(7 * a))
        v, Q = [], []
        for z in zs:
            for x in xs:
                q = inside(x, z)
                if .80 < q < 1.:                                                     # drawn out to the rim: a clean edge
                    x, z_ = c[0] + (x - c[0]) / q, c[1] + (z - c[1]) / q
                else:
                    z_ = z
                Q.append(q)
                q = max(q, 1.) if q > .80 else q
                y = y0 + .03 * K.fbm(x * 2, z * 2, seed, 3)
                if q < 1.12:                                                         # the lip bends in
                    y += .10 * (1.12 - q) / .12 if q > 1 else .10
                v.append((x, y, z_))
        f = []
        for j in range(k - 1):
            for i in range(n - 1):
                if min(Q[j * n + i], Q[j * n + i + 1], Q[(j + 1) * n + i], Q[(j + 1) * n + i + 1]) > .80:
                    f.append((j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1))
        o = K.mesh("bus", v, f, m, E)
        L = [(.62, .34, .10), (.50, .24, .06), (.70, .42, .16), (.40, .18, .045), (.56, .30, .09), (.30, .13, .035)]

        def paint(p, nn):
            h = -p.z * 2.1 + .25 * K.fbm(p.x * .8, 0, p.z, 3)
            i = int(max(0, h))
            a = TB.mix(L[i % 6], L[(i + 1) % 6], seg(h - i, .86, 1.))
            return (*TB.mix(a, (.20, .09, .025), .5 * seg(1.35 - inside(p.x, p.z), 0, .4)), .12)
        TB.paint(o, paint)
        b = K.prim("uv_sphere", "bur", K.pbr("burr", (.26, .12, .035), .95, bump=.6, bscale=14), E, loc=(c[0], y0 + .05, c[1]), scale=(r[0] * 1.10, .85, r[1] * 1.10), segments=70, ring_count=40)
        K.keep(b, lambda p: p.y > .02)
        q = random.Random(seed)
        st = K.pbr("bst", (.52, .34, .16), .8, bump=.4, bscale=6)
        for i in range(60):
            x, z = q.uniform(-4, 4) + c[0], -abs(q.gauss(0, 1.5)) - .15
            if inside(x, z) > 1.25:
                s = q.uniform(.02, .085)
                K.prim("ico_sphere", "bst", st, E, loc=(x, y0 - .01, z), scale=(s * 1.4, s * .8, s), subdivisions=3)
        for i in range(7):                                                              # roots
            x = q.uniform(-3, 3)
            P = [(x, y0 - .01, .0)]
            for j in range(5):
                P.append((P[-1][0] + q.uniform(-.10, .10), y0 - .02, P[-1][2] - q.uniform(.06, .14)))
            K.tube("brt", P, .010, mat("gwd", (.42, .20, .07), .5, coat=.4), E, [1.2, 1, .8, .6, .4, .15])


class Mini:
    """A desert on a round table: dunes of the sand from the envelope, a stall as big as a match box."""

    def __init__(self, loc=(0, 0, .86), r=.62, stall=True, seed=3, cut=False):
        E = self.E = K.empty("mini", loc)
        w = mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6)
        K.prim("cylinder", "mn", w, E, loc=(0, 0, -.03), radius=r + .06, depth=.06, vertices=90, bevel=.015)
        K.prim("cylinder", "mn", w, E, loc=(0, 0, -loc[2] / 2), radius=.05, depth=loc[2], vertices=30)
        K.prim("torus", "mn", GOLD(), E, loc=(0, 0, 0), major_radius=r + .04, minor_radius=.014, major_segments=90)
        n, k = 120, 44
        self.h = lambda x, y: max(.004, (1 - (math.hypot(x, y) / r) ** 4) * (.055 + .045 * math.sin(x * 9 + 1.5 * math.sin(y * 6 + seed)) + .02 * math.sin(y * 13 + x * 4)))
        v = [(0, 0, self.h(0, 0))]
        for j in range(1, k + 1):
            for i in range(n):
                a, q = 2 * PI * i / n, r * j / k
                x, y = q * math.cos(a), q * math.sin(a)
                v.append((x, y, self.h(x, y) if j < k else 0))
        f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(k - 1) for i in range(n)]
        self.o = K.mesh("mns", v, f, K.pbr("sndm", (.80, .46, .13), .95, bump=.6, bscale=120, col2=(.88, .56, .20), cscale=6), E)
        if stall:
            S = self.S = Stall((.02, .06, self.h(.02, .06) - .012), .15, 9, sign=True, back=False)
            S.E.parent = E
            S.E.scale = (.105,) * 3
