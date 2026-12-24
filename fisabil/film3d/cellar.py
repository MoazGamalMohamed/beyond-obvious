"""Kit of film 24, the house without sun: a stubble field with an iron lid, the shaft, halls of honey-coloured stone, the pale residents (spider, water scorpion, snail, worms, leech, shrimp, the king), the cream that floats, the tiny cooks, and the things of an estate agent.

Units: metres on screen. The residents are built about 1 unit long at s = 1; the scenes say how near we are. Everything faces -y at rot 0, except where a creature runs along a path."""
import math
import random

import bpy
import cast as C
import frost as X
import kit as K
import nerves as W
import numpy as np
import rain as R
import space3 as S3
import taiga as A
import villa as V
from mathutils import Matrix, Vector

seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
PI = math.pi
mix = lambda a, b, u: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * u
INK, CREAM, BRASS, COPPER, WALN, STEEL, RUST = X.INK, X.CREAM, X.BRASS, X.COPPER, X.WALN, X.STEEL, X.RUST
IRON = lambda: K.pbr("u_irn", (.075, .070, .055), .55, .75, bump=.5, bscale=14, col2=(.20, .085, .025), cscale=4)
PALE = lambda: K.pbr("u_pal", (.68, .60, .40), .32, coat=.7, sss=.35, bump=.12, bscale=22)
PALE2 = lambda: K.pbr("u_pa2", (.54, .42, .20), .35, coat=.6, sss=.3)
HONEY = lambda k=0: mat("u_hon%d" % k, ((.36, .215, .070), (.24, .165, .060), (.50, .36, .15))[k], .62, bump=1.1, bscale=3.2, col2=((.19, .115, .040), (.10, .095, .045), (.33, .20, .07))[k], cscale=.9, coat=.35)
SLIME = lambda: K.pbr("u_sli", (.66, .54, .24), .28, coat=.9, sss=.45, bump=.5, bscale=9, col2=(.52, .46, .16), cscale=2.4)
STRAW = lambda: mat("u_str", (.62, .42, .12), .85, bump=.6, bscale=60, col2=(.46, .28, .07), cscale=9)

A.SKY.update({
    "harvest": ((.105, .085, .045), [(0, (.20, .13, .04)), (.29, (.98, .60, .18)), (.37, (.82, .64, .28)), (.52, (.30, .46, .32)), (.78, (.05, .24, .22)), (1, (.02, .11, .13))], (-7, 3.5, 3.4), 2.9, (1, .70, .34)),
    "noon24": ((.130, .125, .080), [(0, (.30, .24, .08)), (.29, (.92, .80, .44)), (.40, (.50, .72, .52)), (.7, (.08, .44, .42)), (1, (.02, .25, .29))], (-5, -5, 8), 3.4, (1, .88, .60)),
    "night24": ((.022, .032, .028), [(0, (.02, .025, .012)), (.29, (.115, .085, .030)), (.36, (.05, .095, .060)), (.6, (.012, .046, .044)), (1, (.003, .012, .016))], (-6, -3, 9), .50, (.70, .95, .78)),
})


# ---------------------------------------------------------------- the two
def burghi(lamp=False, tie=True):
    """The estate agent: a straw hat with a green band ("bhat", loose), a long rust tie ("btie"), a ring with too many keys. lamp: a head lamp on the brim ("blamp")."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    E = K.empty("bhat", (.0, .02, .425), H)
    E.rotation_euler = (-.10, .10, 0)
    V.lathe("bh", [(.355, .012), (.36, .0), (.24, -.006), (.215, .02), (.208, .12), (.200, .135), (0, .140)], STRAW(), E, n=90, sy=.95)
    V.lathe("bh", [(.219, .020), (.217, .022), (.213, .072), (.216, .074)], X.VELV(), E, n=90, sy=.95)
    if tie:
        T_ = K.empty("btie", (0, -.262, .215), B)
        K.prim("uv_sphere", "ti", RUST(), T_, scale=(.034, .024, .028), segments=22, ring_count=14)
        n = 12
        v = []
        for i in range(n):
            f = i / (n - 1)
            w, z = lerp(.022, .062, f ** .8) * (1 if f < .9 else 1), -.02 - .33 * f
            y = -.012 - .030 * math.sin(PI * min(1, f * 1.2)) + .10 * max(0, f - .55)
            v += [(-w, y, z), (0, y - .010, z), (w, y, z)]
        v += [(0, v[-2][1] + .012, v[-2][2] - .055)]
        f_ = [(3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3) for i in range(n - 1) for j in range(2)] + [(3 * n - 3, 3 * n - 2, 3 * n), (3 * n - 2, 3 * n - 1, 3 * n)]
        o = K.mesh("ti", v, f_, mat("u_tie", (.46, .125, .016), .75, bump=.5, bscale=70, col2=(.60, .30, .04), cscale=16), T_)
        o.modifiers.new("s", "SOLIDIFY").thickness = .010
    KR = K.empty("bkey", (.235, -.12, .02), B)
    K.prim("torus", "ky", BRASS(), KR, rot=(PI / 2, 0, .5), major_radius=.045, minor_radius=.006, major_segments=40)
    for i in range(5):
        a = -1.1 + .5 * i
        e = K.empty("ky", (.04 * math.sin(a), .006 * i, -.04 * math.cos(a)), KR)
        e.rotation_euler = (0, -a * .6, .4)
        m = BRASS() if i % 2 else COPPER()
        K.prim("torus", "ky", m, e, loc=(0, 0, -.016), rot=(PI / 2, 0, 0), major_radius=.014, minor_radius=.005, major_segments=22)
        K.prim("cube", "ky", m, e, loc=(0, 0, -.060), scale=(.005, .003, .032), size=2)
        K.prim("cube", "ky", m, e, loc=(.010, 0, -.082), scale=(.009, .003, .008), size=2)
    if lamp:
        L_ = K.empty("blamp", (0, -.275, .435), H)
        K.prim("cylinder", "bl", COPPER(), L_, rot=(PI / 2, 0, 0), radius=.052, depth=.055, vertices=40, bevel=.010)
        K.prim("uv_sphere", "bl", K.pbr("u_lmp", (1, .80, .46), .3, emit=(1, .72, .34), es=3.), L_, loc=(0, -.030, 0), scale=(.040, .016, .040), segments=26, ring_count=16)
    return b


def ziad(loc=(0, 0, 0), rot=0., mask=False, helmet=True):
    """The customer: a cream suit with olive straps, a green helmet with a copper lamp; mask: a clear half mask with a copper filter and a hose to a small tin on the chest."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_c24", (.60, .53, .36), .85, bump=.5, bscale=50, sss=.05), K.pbr("z_o24", (.17, .155, .055), .85, bump=.3, bscale=40)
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
    ol = K.pbr("u_oli", (.12, .13, .035), .8, bump=.4, bscale=50)
    K.prim("torus", "zs", ol, E, loc=(0, .012, .0), rot=(.16, 0, 0), scale=(1.10, 1, 1), major_radius=.102, minor_radius=.024, major_segments=50)
    if helmet:
        gr = K.pbr("u_hel", (.035, .175, .085), .35, coat=.8)
        V.lathe("zs", [(.176, .262), (.180, .268), (.146, .276), (.142, .33), (.118, .392), (.060, .428), (0, .436)], gr, E, n=70, sy=1.14)
        K.prim("cylinder", "zs", COPPER(), E, loc=(0, -.158, .318), rot=(PI / 2 - .1, 0, 0), radius=.034, depth=.050, vertices=36, bevel=.007)
        K.prim("uv_sphere", "zs", K.pbr("u_lmp", (1, .80, .46), .3, emit=(1, .72, .34), es=3.), E, loc=(0, -.184, .320), scale=(.026, .010, .026), segments=22, ring_count=14)
    if mask:
        g = K.pbr("u_msk", (.70, .90, .72), .06, coat=1., alpha=.16)
        n_, k_ = 26, 14
        v = []
        for j in range(k_):
            b_ = lerp(-1., 1., j / (k_ - 1))
            for i in range(n_):
                a = lerp(-1.25, 1.25, i / (n_ - 1))
                c = math.sqrt(max(0, 1 - (.92 * b_) ** 2))
                v.append((.078 * math.sin(a) * c * 1.05, -.088 - .080 * math.cos(a) * c, .118 + .070 * b_))
        o = K.mesh("zm", v, [(j * n_ + i, j * n_ + i + 1, (j + 1) * n_ + i + 1, (j + 1) * n_ + i) for j in range(k_ - 1) for i in range(n_ - 1)], g, E)
        X.thin(o)
        K.prim("cylinder", "zm", COPPER(), E, loc=(0, -.166, .072), rot=(PI / 2 - .5, 0, 0), radius=.026, depth=.040, vertices=36, bevel=.006)
        K.tube("zm", [(0, -.185, .062), (.03, -.225, .00), (.055, -.200, -.10), (.05, -.150, -.17)], .012, INK(), E)
        K.prim("cylinder", "zm", COPPER(), E, loc=(.05, -.148, -.215), radius=.034, depth=.085, vertices=36, bevel=.008)
        for s in (-1, 1):
            K.tube("zm", [(s * .078, -.10, .125), (s * .112, -.02, .150), (s * .108, .06, .165)], .0055, ol, E)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


# ---------------------------------------------------------------- above
def field(look="harvest", k=1., seed=1, n=9000, clear=.9, lid_at=(0, .6), stub=.13):
    """The place above: stubble in gold rows to the horizon, low hills, a line of far poplars. Returns h(x, y)."""
    A.air(look, k)
    g = mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4)
    h = A.ground((90, 70), 24, .10, seed, g, 170)
    q = np.random.default_rng(seed)
    st = [K.pbr("u_st%d" % i, c, .8) for i, c in enumerate(((.66, .43, .11), (.50, .31, .07), (.74, .54, .19)))]
    V_, F_, M_ = [], [], []
    for i in range(n):                                             # rows of cut stalks, denser near the lens
        y = -2.4 + 26 * q.random() ** 2.3
        x = (round(q.uniform(-1, 1) * (5 + .7 * y) / .30) * .30) + q.normal(0, .022)
        if math.hypot(x - lid_at[0], y - lid_at[1]) < clear:
            continue
        z, l, r = h(x, y) - .02, stub * q.uniform(.6, 1.25), .0055 + .0006 * max(0, y)
        dx, dy = q.normal(0, .16, 2) * l
        a = len(V_)
        for j in range(3):
            t = 2.094 * j
            V_ += [(x + r * math.cos(t), y + r * math.sin(t), z), (x + dx + r * math.cos(t), y + dy + r * math.sin(t), z + l)]
        F_ += [(a + 2 * j, a + 2 * ((j + 1) % 3), a + 2 * ((j + 1) % 3) + 1, a + 2 * j + 1) for j in range(3)] + [(a + 1, a + 3, a + 5)]
        M_ += [i % 3] * 4
    o = K.mesh("stb", V_, F_, st[0], None, smooth=False)
    for m in st[1:]:
        o.data.materials.append(m)
    o.data.polygons.foreach_set("material_index", M_)
    hl = mat("u_hl", (.17, .16, .055), .95, col2=(.30, .21, .07), cscale=.12)
    r_ = random.Random(seed)
    for i in range(7):
        K.prim("uv_sphere", "hl", hl, None, loc=(-42 + 14 * i, 52, -1.5), scale=(13, 6, r_.uniform(2.6, 5.2)), segments=44, ring_count=24)
    bm = mat("u_bal", (.58, .38, .10), .95, bump=1.8, bscale=22, col2=(.40, .24, .06), cscale=7)
    for x, y, a in ((-5.2, 8.5, .5), (6.4, 11., 1.1), (-9.5, 15., .2), (3.6, 19., 1.4), (13., 20., .7), (-3.4, 24., 1.)):
        K.prim("cylinder", "bal", bm, None, loc=(x, y, h(x, y) + .56), rot=(PI / 2, 0, a), radius=.62, depth=1.05, vertices=54, bevel=.07)
    pp = mat("u_pop", (.060, .095, .030), .95, bump=1.4, bscale=3, col2=(.14, .13, .035), cscale=.9)
    for i in range(16):
        x = -24 + 3.1 * i + r_.uniform(-.8, .8)
        if abs(x) > 3:
            K.prim("uv_sphere", "pop", pp, None, loc=(x, 38, 2.3), scale=(.62, .62, r_.uniform(2.2, 3.4)), segments=24, ring_count=18)
    return h


class Lid:
    """The iron door in the ground: a square concrete rim, a round lid with rivets, a ring and a wheel. set(open 0..1, bump): bump makes it jump a little."""

    def __init__(self, loc=(0, .6, 0), s=1., wheel=True):
        E = self.E = K.empty("lid", loc)
        E.scale = (s,) * 3
        c = mat("u_con", (.36, .32, .22), .9, bump=.8, bscale=12, col2=(.24, .22, .14), cscale=3)
        V.lathe("ld", [(.40, -.6), (.40, .10), (.56, .10), (.60, .06), (.62, -.10)], c, E, n=70)
        D_ = self.D = K.empty("ldd", (0, .46, .125), E)
        i = IRON()
        K.prim("cylinder", "ld", i, D_, loc=(0, -.46, .0), radius=.46, depth=.055, vertices=80, bevel=.012)
        K.prim("torus", "ld", i, D_, loc=(0, -.46, .025), major_radius=.36, minor_radius=.014, major_segments=70)
        for j in range(14):
            a = 2 * PI * j / 14
            K.prim("uv_sphere", "ld", i, D_, loc=(.415 * math.cos(a), -.46 + .415 * math.sin(a), .028), scale=(.022, .022, .014), segments=14, ring_count=8)
        if wheel:
            w = K.empty("ldw", (0, -.46, .10), D_)
            K.prim("torus", "ld", COPPER(), w, major_radius=.14, minor_radius=.016, major_segments=50)
            for j in range(3):
                K.prim("cylinder", "ld", COPPER(), w, rot=(PI / 2, 0, PI * j / 3), radius=.010, depth=.27, vertices=16)
            K.prim("cylinder", "ld", i, w, loc=(0, 0, -.04), radius=.022, depth=.10, vertices=20)
            self.W = w
        for x in (-.10, .10):
            K.prim("cylinder", "ld", i, E, loc=(x, .49, .125), rot=(0, PI / 2, 0), radius=.026, depth=.09, vertices=22)
        self.z = .125

    def set(self, open_=0., bump=0., turn=0.):
        self.D.rotation_euler.x = -1.95 * open_ - .05 * bump
        self.D.location.z = self.z + .02 * bump
        if hasattr(self, "W"):
            self.W.rotation_euler.z = turn


def board(img=None, loc=(0, 0, 0), rot=0., s=1., par=None):
    """A wooden sign on a post, its face to -y, 1.24 x .46; img = a picture in img/. Returns (E, plate empty)."""
    import radio as D
    E = K.empty("brd", loc, par)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    K.prim("cube", "bd", WALN(), E, loc=(0, .035, .52), scale=(.032, .026, .62), size=2, bevel=.008)
    P = K.empty("brp", (0, 0, .98), E)
    K.prim("cube", "bd", K.pbr("u_brd", (.70, .60, .36), .7, bump=.3, bscale=16), P, scale=(.62, .020, .23), size=2, bevel=.014)
    for x in (-.55, .55):
        for z in (-.17, .17):
            K.prim("uv_sphere", "bd", BRASS(), P, loc=(x, -.022, z), scale=(.016, .008, .016), segments=16, ring_count=10)
    if img:
        D.picture("br" + img[:5], img, 1.12, .372, P, .05, (0, -.023, 0))
    return E, P


class Tag:
    """The price tag: a card on a string, squiggles for figures, one more crossed out each time. set(n) = how many are crossed out (0..4)."""

    def __init__(self, par=None, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("tag", loc, par)
        E.scale = (s,) * 3
        pp = K.pbr("u_tag", (.78, .66, .38), .85, bump=.2, bscale=20)
        K.mesh("tg", [(x, y, z) for y in (-.006, .006) for x, z in ((-.13, -.34), (.13, -.34), (.13, -.05), (.06, .02), (-.06, .02), (-.13, -.05))],
               [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)], pp, E, smooth=False)
        K.prim("torus", "tg", BRASS(), E, loc=(0, -.007, -.022), rot=(PI / 2, 0, 0), major_radius=.018, minor_radius=.005, major_segments=26)
        K.tube("tg", [(0, 0, -.02), (.02, 0, .06), (.0, 0, .16)], .004, INK(), E)
        self.X = []
        for i in range(4):
            z = -.095 - .062 * i
            w = .085 - .014 * i
            K.tube("tg", [(-w + 2 * w * j / 8, -.009, z + .012 * math.sin(2.3 * j + i)) for j in range(9)], .0055, INK(), E)
            self.X.append(K.tube("tg", [(-w - .015, -.012, z - .014), (0, -.012, z + .004), (w + .015, -.012, z + .016)], .0065, RUST(), E))
        self.set(0)

    def set(self, n):
        for i, o in enumerate(self.X):
            o.data.bevel_factor_end = max(.001, min(1, n - i))
            o.hide_render = n <= i


class Rig:
    """The drill of 1986: a green derrick on skids, a brass wheel on top, the turning pipe. set(z, turn): z = how deep the pipe has gone."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("rig", loc)
        E.scale = (s,) * 3
        g = K.pbr("u_rig", (.045, .20, .10), .6, .2, bump=.5, bscale=10, col2=(.24, .12, .035), cscale=2.4)
        C_ = [(x, y) for x in (-1, 1) for y in (-1, 1)]
        for x, y in C_:
            K.tube("rg", [(x * .62, y * .62, 0), (x * .16, y * .16, 4.4)], .045, g, E)
        for i in range(6):
            z = .30 + .72 * i
            r0, r1 = lerp(.62, .16, z / 4.4), lerp(.62, .16, (z + .72) / 4.4)
            for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
                K.tube("rg", [(a[0] * r0, a[1] * r0, z), (b[0] * r0, b[1] * r0, z)], .020, g, E)
                if z + .72 < 4.4:
                    K.tube("rg", [(a[0] * r0, a[1] * r0, z), (b[0] * r1, b[1] * r1, z + .72)], .016, g, E)
        self.Wh = K.empty("rgw", (0, 0, 4.50), E)
        K.prim("torus", "rg", BRASS(), self.Wh, rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.030, major_segments=50)
        for j in range(3):
            K.prim("cylinder", "rg", BRASS(), self.Wh, rot=(0, PI * j / 3, 0), radius=.014, depth=.40, vertices=14)
        P = self.P = K.empty("rgp", (0, 0, 0), E)
        for i in range(9):
            K.prim("cylinder", "rg", STEEL(), P, loc=(0, 0, .5 + i), radius=.052, depth=.96, vertices=36)
            K.prim("cylinder", "rg", COPPER(), P, loc=(0, 0, 1.0 + i), radius=.066, depth=.08, vertices=36, bevel=.01)
        K.prim("cube", "rg", COPPER(), P, loc=(0, 0, 2.1), scale=(.13, .13, .16), size=2, bevel=.03)
        K.prim("cylinder", "rg", IRON(), E, loc=(0, 0, .16), radius=.24, depth=.14, vertices=50, bevel=.02)

    def set(self, z=0., turn=0.):
        self.P.location.z = -z
        self.P.rotation_euler.z = turn
        self.Wh.rotation_euler.y = turn * .3


# ---------------------------------------------------------------- the way down
STRATA = [(0, (.055, .040, .020)), (.6, (.13, .080, .032)), (2.2, (.20, .115, .040)), (4.6, (.33, .175, .050)), (7.0, (.22, .15, .058)), (9.4, (.42, .28, .105)), (12., (.30, .205, .080)), (14.6, (.48, .36, .16)), (18., (.38, .265, .105)), (22., (.24, .165, .065))]


def strata(z):
    """Colour of the rock z metres below the grass."""
    for (a, c), (b, d) in zip(STRATA, STRATA[1:]):
        if z <= b:
            return mix(np.array(c), np.array(d), ease((z - a) / (b - a) * 1.6 - .3))
    return np.array(STRATA[-1][1])


def vcol(name, rough=.7, bump=1., bscale=5., coat=.2):
    """A stone that takes its colour from the attribute "Col"."""
    m = K.pbr(name, (.3, .2, .08), rough, bump=bump, bscale=bscale, coat=coat)
    if "u_vc" not in m:
        m["u_vc"] = 1
        N = m.node_tree.nodes
        a = N.new("ShaderNodeVertexColor")
        a.layer_name = "Col"
        p = next(x for x in N if x.type == "BSDF_PRINCIPLED")
        for l in list(p.inputs["Base Color"].links):
            m.node_tree.links.remove(l)
        m.node_tree.links.new(a.outputs[0], p.inputs["Base Color"])
    return m


def paint(o, cols):
    """One colour for every vertex."""
    a = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.column_stack([np.asarray(cols, float), np.ones(len(cols))]).astype(np.float32).ravel())


def shaft(r=1.15, z0=-22., z1=.2, seed=1, k=1., lamps=5, half=False):
    """The well down through the layers, axis z, grass at z 0. half: cut open towards the camera (-y). Returns lights."""
    n, m, wg = 90, int((z1 - z0) * 9), 34 if half else 0             # wg: the cut face of the rock left and right of the open half
    a0, a1 = (0, PI) if half else (0, 2 * PI)
    v, c = [], []
    for j in range(m):
        z = lerp(z0, z1, j / (m - 1))
        for i in range(n + 2 * wg):
            if i < wg or i >= n + wg:                              # the face
                s_, d = (1, wg - i) if i < wg else (-1, i - n - wg + 1)
                x = s_ * (r * 1.02 + .02 * d + 5.5 * (d / wg) ** 2)
                f = K.fbm(x * .8, 4.1, z * .9 + seed, 4)
                v.append((x + s_ * .13 * r * f * (d < 4), -.05 - .16 * f * min(1, d / 5) - .10 * min(1, d / 3), z))
                c.append(strata(max(0, -z + .7 * f + .12 * math.sin(1.4 * x))) * (1 + .3 * f) * .9)
                continue
            a = lerp(a0, a1, (i - wg) / (n - 1))
            f = K.fbm(1.8 * math.cos(a), 1.8 * math.sin(a), z * .9 + seed, 4)
            q = r * (1 + .13 * f + .035 * math.sin(z * 9 + 2 * f))
            v.append((q * math.cos(a), q * math.sin(a), z))
            c.append(strata(max(0, -z + .55 * f + .10 * math.sin(4 * a))) * (1 + .25 * f))
    n += 2 * wg
    o = K.mesh("shf", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], vcol("u_shf", .8, 1.6, 6), None)
    paint(o, np.clip(np.array(c), .004, 1))
    K.world((.018, .014, .007), .8 * k)
    LL = []
    for i in range(lamps):
        z = z1 - (i + .6) * (z1 - z0) / lamps
        l = K.light("POINT", (r * .55 * (-1) ** i, -.2, z), 34 * k * r * r, (1, .66, .30) if i % 3 != 2 else (.46, .92, .78), .15)
        l.visible_glossy = False
        LL.append(l)
    return LL


class Trap:
    """A trapdoor across the shaft: two iron wings. set(open 0..1)."""

    def __init__(self, z=0., r=1.15):
        self.E = K.empty("trp", (0, 0, z))
        K.prim("torus", "tr", IRON(), self.E, major_radius=r, minor_radius=.07, major_segments=80)
        self.w = []
        for s in (-1, 1):
            e = K.empty("trw", (s * r * .98, 0, 0), self.E)
            n = 26
            v = [(-s * .98 * r, y, z_) for z_ in (.0, .05) for y in (-r * .97, r * .97)]
            P = [(s * (math.sqrt(max(0, (r * .97) ** 2 - y * y)) - r * .98), y) for y in np.linspace(-r * .97, r * .97, n)]
            v = [(x, y, z_) for z_ in (0, .05) for x, y in P]
            f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
            K.mesh("tr", v, f, IRON(), e, smooth=False)
            for y in (-.5, 0, .5):
                K.prim("cube", "tr", IRON(), e, loc=(-s * .42 * r, y * r, .06), scale=(.38 * r, .035, .015), size=2, bevel=.006)
            self.w.append((e, s))

    def set(self, k):
        for e, s in self.w:
            e.rotation_euler.y = s * 1.45 * k


class Rope:
    """A straight rope from a to b with a twist. set(a, b)."""

    def __init__(self, r=.016, par=None):
        self.o = K.tube("rop", [(0, 0, 0)] * 6, r, mat("u_rop", (.52, .38, .16), .9, bump=1.4, bscale=40), par)

    def set(self, a, b, sag=0.):
        a, b = Vector(a), Vector(b)
        A.pts(self.o, [tuple(a.lerp(b, i / 5) - Vector((0, 0, sag * math.sin(PI * i / 5)))) for i in range(6)])


# ---------------------------------------------------------------- the rooms
def hall(size=(5.2, 6.2, 3.0), c=(0, .6), seed=1., k=1., doors=((-2.6, 1.1, 1.),), kind=0, amp=.17, warm=(1, .64, .28), cool=(.32, 1, .62), flat=.07, deep=1., wet=False, dome=.95, puddles=4, stones=12):
    """A room of honey-coloured stone, round and scalloped as acid makes it, open towards the camera. doors = [(x, height, radius)]: openings in the back wall that glow from behind; kind: 0 honey, 1 olive, 2 cream, 3 copper red. Returns the floor height h(x, y)."""
    K.world((.026, .022, .011), .9 * k)
    sx, sy, sz = size
    n, m = 170, 92
    D_ = []
    for x, z, r in doors:
        q = max(0., 1 - (x / sx) ** 2 - ((z - .3 * sz) / (sz * dome)) ** 2)
        D_.append((Vector((x, c[1] + sy * math.sqrt(q), z)), r))
    v, cut_ = [], set()
    for j in range(m):
        e = lerp(-.20, 1., j / (m - 1)) * PI / 2
        for i in range(n):
            a = lerp(-.42, PI + .42, i / (n - 1))
            d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
            f, g = K.fbm(d.x * 2.2, d.y * 2.2, d.z * 2.2 + seed * 3, 4), K.fbm(d.x * 6, d.y * 6, d.z * 6 + seed, 3)
            cup = abs(math.sin(5.5 * d.x + 2.6 * f)) * abs(math.sin(6.5 * d.z + 2.2 * f + 1.5 * d.y))      # round scallops, as acid leaves them
            r = 1 + amp * f + .020 * g + .11 * cup
            p = Vector((c[0] + d.x * sx * r, c[1] + d.y * sy * r, .30 * sz + d.z * sz * dome * r))
            sh = 0
            for q, w in D_:
                t = (p - q).length / w
                if t < 1.6:
                    b = 1 - ease(seg(t, .72, 1.25))
                    p += Vector((0, .45 * w, 0)) * b
                    if t < .88:                                    # the rim of the opening: a clean ring
                        cut_.add(len(v))
                        d_ = Vector((p.x - q.x, 0, p.z - q.z))
                        p += d_ * (.88 * w * (1 + .10 * g) / max(d_.length, 1e-4) - 1)
                    sh = max(sh, b)
            v.append(p)
    wm_ = mat("u_wal%d" % kind, ((.62, .43, .18), (.26, .22, .085), (.74, .63, .42), (.46, .185, .065))[kind], .50, bump=1.5, bscale=5.5, col2=((.27, .145, .045), (.11, .105, .042), (.44, .30, .13), (.21, .080, .032))[kind], cscale=1.5, coat=.45)
    F_ = [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)]
    o = K.mesh("hal", v, [f for f in F_ if not all(a in cut_ for a in f)], wm_, None)
    for i_, (q, w) in enumerate(D_):                               # behind every opening a real passage that bends away
        tv, na, nk = [], 54, 26
        for k_ in range(nk):
            s_ = k_ / (nk - 1)
            for i in range(na):
                a = 2 * PI * i / na
                f = K.fbm(1.6 * math.cos(a) + 9 * i_, 1.6 * math.sin(a), 3 * s_ + seed, 4)
                g_ = w * (1.0 - .10 * s_ + .22 * f + .07 * math.sin(15 * s_ + 2 * f))
                tv.append((q.x + g_ * math.cos(a) + (-1) ** i_ * 1.1 * w * s_ * s_, q.y + w * (.12 + 2.6 * s_ * deep), max(q.z + g_ * math.sin(a), -.05)))
        K.mesh("hal", tv, [(k_ * na + i, k_ * na + (i + 1) % na, (k_ + 1) * na + (i + 1) % na, (k_ + 1) * na + i) for k_ in range(nk - 1) for i in range(na)] + [tuple(range((nk - 1) * na, nk * na))], wm_, None)
    h = lambda x, y: flat * K.fbm(x * .8, y * .8, seed, 3) + .02 * K.fbm(x * 3.1, y * 3.1, seed, 3)
    nx, ny = 150, 130
    x0, x1, y0, y1 = c[0] - sx * 1.35, c[0] + sx * 1.35, -6.5, c[1] + sy * 1.5
    P = [(lerp(x0, x1, i / (nx - 1)), lerp(y0, y1, j / (ny - 1))) for j in range(ny) for i in range(nx)]
    fl = mat("u_flo%d" % kind, ((.30, .195, .070), (.17, .145, .055), (.42, .33, .18), (.25, .125, .050))[kind], .30 if wet else .75, bump=.8, bscale=5, col2=((.18, .12, .045), (.09, .085, .035), (.27, .19, .085), (.14, .065, .028))[kind], cscale=1.1, coat=1. if wet else .2)
    K.mesh("haf", [(x, y, h(x, y)) for x, y in P], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], fl, None)
    q_ = random.Random(int(seed * 31))
    if puddles:
        wm = K.pbr("u_pud", (.020, .150, .080), .04, coat=1., bump=.05, bscale=5)
        for i in range(puddles):
            s_ = (-1) ** i
            x, y = c[0] + s_ * q_.uniform(.30, .75) * sx, c[1] + q_.uniform(-.05, .62) * sy
            o = X.patch((x, y, h(x, y) - .015), (q_.uniform(.5, 1.0), q_.uniform(.35, .6), .035), seed=i + int(seed))
            o.data.materials.clear()
            o.data.materials.append(wm)
    st_ = mat("u_bld%d" % kind, ((.46, .30, .11), (.24, .20, .08), (.60, .49, .28), (.38, .165, .060))[kind], .6, bump=.6, bscale=6, col2=((.26, .15, .05), (.13, .12, .05), (.36, .25, .11), (.19, .080, .030))[kind], cscale=1.6, coat=.4)
    for i in range(stones):
        s_ = (-1) ** i
        x, y, a = c[0] + s_ * q_.uniform(.36, .85) * sx, c[1] + q_.uniform(-.1, .8) * sy, q_.uniform(.12, .42)
        K.prim("uv_sphere", "bld", st_, None, loc=(x, y, h(x, y) + .15 * a), scale=(a * q_.uniform(.9, 1.5), a, a * q_.uniform(.45, .8)), rot=(0, 0, q_.uniform(0, 3)), segments=34, ring_count=20)
    for i, (q, w) in enumerate(D_):
        l = K.light("POINT", tuple(q + Vector(((-1) ** i * .55 * w, 2.0 * w * deep, .20 * w))), 62 * k * w * w, (1, .56, .18) if i % 2 == 0 else (.36, 1, .52), .25)
        l.visible_glossy = False
    K.light("AREA", (c[0] - .55 * sx, -3.0, .95 * sz), 210 * k, warm, 1.2, (c[0], c[1], .8)).visible_glossy = False
    K.light("AREA", (c[0] + .62 * sx, c[1] - .2, .85 * sz), 125 * k, cool, 1.6, (c[0], c[1] + 1.2, .6)).visible_glossy = False
    return h


def drips(P, h=None, seed=1, l=(.25, .8)):
    """Straws and knobs of stone that hang from the roof at P = [(x, y, z)]."""
    q = random.Random(seed)
    m = K.pbr("u_drp", (.60, .47, .24), .35, coat=.8, bump=.5, bscale=9)
    for x, y, z in P:
        a, r = q.uniform(*l), q.uniform(.05, .10)
        V.lathe("dp", [(r * 1.8, .10), (r * 1.1, .0), (r * .75, -.35 * a), (r * .55, -.7 * a), (r * .18, -a), (0, -a - .01)], m, K.empty("dp", (x, y, z)), n=22)


def pool(c=(0, 1.6), rx=1.9, ry=1.2, z=.05, col=(.020, .150, .085), rim=True, seed=1):
    """The lake: warm green water with a lip of pale stone. Returns the water object."""
    w = K.prim("cylinder", "wtr", K.pbr("u_wtr", col, .03, coat=1., bump=.05, bscale=4), None, loc=(c[0], c[1], z - .004), scale=(rx, ry, 1), radius=1, depth=.008, vertices=130)
    if rim:
        q, m = random.Random(seed), mat("u_rim", (.50, .38, .17), .5, bump=.7, bscale=7, col2=(.34, .24, .09), cscale=2, coat=.5)
        n = int(16 * (rx + ry))
        for i in range(n):
            a, k = 2 * PI * i / n + q.uniform(-.04, .04), q.uniform(1.0, 1.05)
            K.prim("uv_sphere", "rim", m, None, loc=(c[0] + rx * k * math.cos(a), c[1] + ry * k * math.sin(a), z - .03), scale=(q.uniform(.13, .24), q.uniform(.12, .20), q.uniform(.05, .10)), segments=26, ring_count=16)
    return w


def mats(size=(6, 5), c=(0, 1.5), z=.0, seed=1, amp=.07, holes=((0, 0, 0),), n=190, m=None, wave=1.):
    """The cream: a wrinkled living skin on the water, butter yellow and white, with folds and open places. holes = [(x, y, r)]. Returns (object, h(x, y), set(t))."""
    def h(x, y):
        f = K.fbm(x * .9, y * .9, seed, 4)
        return z + amp * (.6 * f + .55 * abs(math.sin(2.6 * x + 1.7 * y + 4 * f)) ** 3 + .16 * K.fbm(x * 5, y * 5, seed, 3))
    X_ = np.linspace(c[0] - size[0] / 2, c[0] + size[0] / 2, n)
    Y_ = np.linspace(c[1] - size[1] / 2, c[1] + size[1] / 2, n)
    v, col = [], []
    for y in Y_:
        for x in X_:
            zz = h(x, y)
            for a, b, r in holes:
                if r:
                    zz -= .5 * ease(seg(1 - math.hypot(x - a, y - b) / r + .12 * K.fbm(x * 3, y * 3, seed, 3), 0, .18))
            v.append((x, y, zz))
            t = seg((zz - z) / amp, -.4, 1.1)
            col.append(mix(np.array((.34, .25, .05)), np.array((.68, .56, .28)), t))
    o = K.mesh("mts", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], m or vcol("u_mts", .28, .35, 14, .9), None)
    paint(o, col)
    base = np.array(v, float)

    def set_(t, k=1.):
        P = base.copy()
        P[:, 2] += .012 * k * wave * np.sin(1.7 * base[:, 0] + 1.1 * t) + .010 * k * wave * np.sin(2.3 * base[:, 1] - .8 * t)
        o.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        o.data.update()
    return o, h, set_


class Haze:
    """The bad air: thin amber-green veils that wander near the floor. set(t, k)."""

    def __init__(self, n=9, box=((-3, 3), (0, 4), (.1, .9)), seed=1, col=(.62, .62, .16), a=.20, r=(.7, 1.4)):
        q = random.Random(seed)
        m = X.PUFF(a, col)
        self.P = []
        for _ in range(n):
            o = K.prim("uv_sphere", "hz", m, None, scale=(q.uniform(*r), q.uniform(*r) * .6, q.uniform(.12, .26)), segments=30, ring_count=18)
            X.thin(o)
            self.P.append((o, [q.uniform(*b) for b in box], q.uniform(0, 6)))

    def set(self, t, k=1.):
        for o, (x, y, z), p in self.P:
            o.location = (x + .35 * math.sin(.35 * t + p), y + .2 * math.cos(.3 * t + p), z + .06 * math.sin(.6 * t + p) - 5 * (k < .05))


class Glass:
    """The hour glass: brass and glass, .56 high, origin = foot. set(k): 0 = all above, 1 = all below."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None):
        E = self.E = K.empty("hgl", loc, par)
        E.scale = (s,) * 3
        for z in (.015, .545):
            K.prim("cylinder", "hg", BRASS(), E, loc=(0, 0, z), radius=.155, depth=.03, vertices=60, bevel=.008)
        for i in range(3):
            a = 2.094 * i + .5
            K.prim("cylinder", "hg", WALN(), E, loc=(.128 * math.cos(a), .128 * math.sin(a), .28), radius=.012, depth=.50, vertices=18)
        self.pr = lambda z: .012 + .098 * min(1, abs(z - .28) / .20) ** .62 if .04 < z < .52 else .06
        Z = np.linspace(.035, .525, 40)
        g = V.lathe("hg", [(self.pr(z), z) for z in Z], K.pbr("u_gls", (.80, .92, .72), .03, coat=1., alpha=.13), E, n=50)
        X.thin(g)
        sd = mat("u_snd", (.72, .44, .10), .9, bump=.8, bscale=70)
        self.a = V.lathe("hg", [(.02 + .001 * i, .05 + .01 * i) for i in range(14)], sd, E, n=40)
        self.b = V.lathe("hg", [(.02 + .001 * i, .05 + .01 * i) for i in range(14)], sd, E, n=40)
        self.f = K.prim("cylinder", "hg", sd, E, loc=(0, 0, .17), radius=.0045, depth=.22, vertices=10)
        self.set(0)

    def lay(self, o, P):
        n = len(o.data.vertices) // len(P)
        v = np.array([(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z) for r, z in P for i in range(n)], np.float32)
        if len(v) == len(o.data.vertices):
            o.data.vertices.foreach_set("co", v.ravel())
            o.data.update()

    def set(self, k):
        t = lerp(.285, .455, max(0, 1 - k) ** .6)
        self.lay(self.a, [(self.pr(z) * .93, z) for z in np.linspace(.283, t, 12)] + [(self.pr(t) * .5, t - .012), (0, t - .02)])
        b = lerp(.042, .19, min(1, k) ** .7)
        self.lay(self.b, [(self.pr(z) * .93, z) for z in np.linspace(.040, b, 12)] + [(self.pr(b) * .5, b + .022), (0, b + .04)])
        self.f.hide_render = not 0 < k < 1


class Tape:
    """Burghi's measuring tape: a brass case and a yellow strip. set(a, b) from the case at a to the point b."""

    def __init__(self):
        self.E = K.empty("tpe", (0, 0, 0))
        K.prim("cylinder", "tp", BRASS(), self.E, rot=(PI / 2, 0, 0), radius=.062, depth=.045, vertices=44, bevel=.010)
        K.prim("cylinder", "tp", RUST(), self.E, rot=(PI / 2, 0, 0), radius=.026, depth=.052, vertices=30)
        n = self.n = 40
        self.o = K.mesh("tp", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], mat("u_tap", (.80, .50, .05), .5, bump=.0), None, smooth=False)
        mk = self.mk = K.mesh("tp", [(0, 0, 0)] * (4 * 60), [tuple(4 * i + j for j in (0, 1, 2, 3)) for i in range(60)], INK(), None, smooth=False)
        mk.visible_shadow = False

    def set(self, a, b, up=(0, 0, 1), sag=.04, w=.030):
        a, b, up = Vector(a), Vector(b), Vector(up).normalized()
        self.E.location = a
        f = lambda q: a.lerp(b, q) - Vector((0, 0, sag * math.sin(PI * q)))
        P = []
        for i in range(self.n):
            p = f(i / (self.n - 1))
            P += [p - up * w, p + up * w]
        self.o.data.vertices.foreach_set("co", np.array(P, np.float32).ravel())
        self.o.data.update()
        d = (b - a)
        L_ = max(d.length, 1e-3)
        nrm = d.normalized().cross(up)
        if nrm.y > 0:
            nrm = -nrm
        M_ = []
        for i in range(60):
            q = min(1, (i + 1) * .10 / L_)
            p, e = f(q) + nrm * .002, d.normalized() * (.004 if q < 1 else 0)
            h_ = w * (.9 if i % 5 == 4 else .45)
            M_ += [p - e - up * w, p + e - up * w, p + e - up * (w - h_), p - e - up * (w - h_)]
        self.mk.data.vertices.foreach_set("co", np.array(M_, np.float32).ravel())
        self.mk.data.update()


# ---------------------------------------------------------------- the residents
def _leg(par, P, r, m, taper=(1, .8, .5, .25)):
    return K.tube("lg", P, r, m, par, list(taper))


class Spider:
    """The first resident: as white as porcelain, no eyes at all, long fine legs that ask the way. About 1 unit from leg to leg at s = 1, faces -y. set(t, walk=phase or None, feel=0..1 the two front legs search, crouch, chew)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., par=None):
        E = self.E = K.empty("spi", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        B = self.B = K.empty("spb", (0, 0, .20), E)
        m, m2 = PALE(), PALE2()
        K.prim("uv_sphere", "sp", m, B, loc=(0, -.02, 0), scale=(.088, .108, .070), segments=40, ring_count=26)
        ab = K.prim("uv_sphere", "sp", m, B, loc=(0, .185, .040), scale=(.118, .150, .115), segments=44, ring_count=28)
        for i in range(4):
            K.prim("uv_sphere", "sp", m2, B, loc=(0, .10 + .058 * i, .148 + .012 * math.sin(i)), scale=(.044 - .006 * i, .011, .010), segments=20, ring_count=10)
        self.J = [K.prim("uv_sphere", "sp", m2, B, loc=(q * .028, -.125, -.020), scale=(.022, .030, .040), segments=22, ring_count=14) for q in (-1, 1)]
        self.pal = [_leg(B, [(q * .045, -.10, .0), (q * .070, -.165, .015), (q * .060, -.200, -.045)], .013, m) for q in (-1, 1)]
        self.L = []
        for i in range(4):
            for q in (-1, 1):
                a = (-1.02, -.36, .34, .98)[i]
                e = K.empty("spl", (q * .070, -.045 + .035 * i, .0), B)
                l = (1.22, 1.02, .98, 1.16)[i]
                o = _leg(e, [(0, 0, 0), (.16 * l, 0, .165), (.33 * l, 0, .035), (.44 * l, 0, -.195)], .0125, m, (1, .85, .6, .25))
                K.prim("uv_sphere", "sp", m2, e, loc=(.16 * l, 0, .165), radius=.0145, segments=14, ring_count=10)
                self.L.append((e, q, a, i))
        self.ab = ab

    def set(self, t, walk=None, feel=.3, crouch=0., chew=0., wag=0.):
        self.B.location.z = .20 - .10 * crouch + .006 * math.sin(2.2 * t)
        self.ab.rotation_euler.z = .25 * wag * math.sin(9 * t)
        for i, j in enumerate(self.J):
            j.rotation_euler.x = .35 * chew * abs(math.sin(11 * t))
        for e, q, a, i in self.L:
            ph = (walk or 0) + PI * ((i + (q > 0)) % 2)
            s, c = (math.sin(ph), max(0, math.cos(ph))) if walk is not None else (0, 0)
            z = a + .28 * s
            y = -.28 * c + .42 * crouch
            if i == 0:
                z += -.22 * feel + .16 * feel * math.sin(3.1 * t + q)
                y += -.42 * feel * (.6 + .4 * math.sin(2.3 * t + 2 * q))
            e.rotation_euler = (0, y, z if q > 0 else PI - z)


class Nepa:
    """The water scorpion without eyes: flat as a leaf, two folding arms, four swimming legs, a long breathing pipe behind. 1 unit long without the pipe, faces -y. set(t, swim=phase, grab=0..1)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., par=None):
        E = self.E = K.empty("nep", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m, m2 = PALE(), PALE2()
        n, k = 30, 16
        v = []
        for j in range(n):
            f = j / (n - 1)
            w = .30 * math.sin(PI * min(1, .10 + .90 * f) ** .8) ** .55 * (1 - .15 * f)
            for i in range(k):
                a = 2 * PI * i / k
                v.append((w * math.cos(a), -.42 + .92 * f, (.055 if math.sin(a) > 0 else .040) * math.sin(a) * (1 + .3 * math.sin(6 * PI * f) * (math.sin(a) > 0))))
        K.mesh("np", v, [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(n - 1) for i in range(k)] + [tuple(range(k)), tuple(range(k * n - 1, k * n - k - 1, -1))], m, E)
        K.prim("uv_sphere", "np", m2, E, loc=(0, -.46, 0), scale=(.085, .080, .048), segments=30, ring_count=18)
        K.prim("cone", "np", m2, E, loc=(0, -.545, -.015), rot=(PI / 2 + .3, 0, 0), radius1=.022, radius2=.004, depth=.09, vertices=16)
        for i in range(5):
            K.prim("uv_sphere", "np", m2, E, loc=(0, .02 + .09 * i, .052), scale=(.20 - .022 * i, .008, .008), segments=26, ring_count=10)
        self.pipe = K.tube("np", [(0, .48, 0), (.01, .78, .02), (0, 1.12, .05)], .014, m2, E, [1, .9, .7])
        self.L, self.G = [], []
        for q in (-1, 1):
            e = K.empty("npg", (q * .13, -.40, 0), E)
            _leg(e, [(0, 0, 0), (.12, -.13, .015), (.17, -.30, .02)], .030, m, (1, 1.1, .8))
            f = K.empty("npf", (.17, -.30, .02), e)
            _leg(f, [(0, 0, 0), (-.07, -.10, 0), (-.17, -.13, -.01)], .017, m2, (1, .7, .2))
            if q < 0:
                e.scale.x = -1
            self.G.append((e, f, q))
            for i in range(2):
                e = K.empty("npl", (q * .24, -.02 + .20 * i, -.01), E)
                _leg(e, [(0, 0, 0), (.17, .03, .02), (.33, .13, -.02), (.42, .27, -.03)], .013, m, (1, .8, .5, .3))
                if q < 0:
                    e.scale.x = -1
                self.L.append((e, q, i))

    def set(self, t, swim=0., grab=0.):
        for e, q, i in self.L:
            e.rotation_euler.z = q * .42 * math.sin(swim + 1.2 * i)
        for e, f, q in self.G:
            e.rotation_euler.z = q * (.12 * math.sin(1.4 * t + q) - .30 * grab)
            f.rotation_euler.z = q * 1.15 * grab


class King:
    """Cryptops speleorex, the king of the cave: amber and honey bands, 21 pairs of legs that run like a wave, long feelers, two saws behind, and (our joke) a small brass crown. L = length. lay(fn, t, run): fn(s) = point of the spine at s metres behind the head."""

    def __init__(self, L=4.2, w=.17, crown=True, n=21, par=None):
        self.L, self.w, self.n = L, w, n
        m = [K.pbr("u_kg%d" % i, c, .28, coat=.9, sss=.18, bump=.1, bscale=14) for i, c in enumerate(((.46, .235, .040), (.60, .37, .105)))]
        lg = K.pbr("u_kgl", (.30, .125, .022), .35, coat=.7)
        self.S, self.G = [], []
        d = L / (n + 1)
        for i in range(n):
            e = K.empty("kgs")
            f = 1 - .32 * (i / n) ** 2 if i > 1 else .92
            K.prim("uv_sphere", "kg", m[0], e, scale=(w * f, d * .60, w * .46 * f), segments=36, ring_count=22)
            K.prim("uv_sphere", "kg", m[1], e, loc=(0, d * .20, w * .10), scale=(w * .97 * f, d * .30, w * .42 * f), segments=32, ring_count=18)
            for q in (-1, 1):
                a = K.empty("kgl", (q * w * .80 * f, 0, -.02 * w), e)
                l = w * (2.5 + .9 * (i / n))
                _leg(a, [(0, 0, 0), (l * .42, 0, l * .22), (l * .80, .06 * l, -.05 * l), (l, .14 * l, -.34 * l)], w * .115, lg, (1, .8, .5, .2))
                self.G.append((a, q, i))
            self.S.append(e)
        H = self.H = K.empty("kgh")
        K.prim("uv_sphere", "kg", m[0], H, scale=(w * .95, w * 1.0, w * .52), segments=44, ring_count=28)
        self.F = []
        for q in (-1, 1):                                            # the poison claws and the mouth between them
            a = K.empty("kgf", (q * w * .62, -w * .55, -w * .18), H)
            _leg(a, [(0, 0, 0), (q * w * .32, -w * .50, 0), (q * w * .02, -w * .98, -.03 * w), (-q * w * .28, -w * 1.05, -.04 * w)], w * .19, lg, (1, 1, .6, .12))
            self.F.append((a, q))
        K.prim("uv_sphere", "kg", mat("x_drm", (.16, .03, .012), .5), H, loc=(0, -w * .93, -w * .10), scale=(w * .34, w * .12, w * .12), segments=26, ring_count=16)
        self.A = [K.tube("kg", [(0, 0, 0)] * 7, w * .085, m[1], H, [1, .95, .85, .7, .55, .4, .25]) for _ in range(2)]
        T_ = self.T = K.empty("kgt")
        for q in (-1, 1):                                            # the saws
            P = [(q * w * .5, 0, 0), (q * w * 1.1, w * 1.3, w * .3), (q * w * .9, w * 2.7, w * .1), (q * w * .35, w * 3.7, 0)]
            _leg(T_, P, w * .20, lg, (1, 1, .8, .35))
            for j in range(9):
                f = .22 + .075 * j
                p = [np.interp(f, (0, .33, .67, 1), [x[a] for x in P]) for a in range(3)]
                K.prim("cone", "kg", CREAM(), T_, loc=(p[0] - q * w * .16, p[1], p[2]), rot=(0, -q * PI / 2, 0), radius1=w * .055, radius2=w * .006, depth=w * .22, vertices=10)
        if crown:
            CR = self.CR = K.empty("kgc", (0, w * .10, w * .50), H)
            CR.rotation_euler.x = .12
            V.lathe("kg", [(.50 * w, 0), (.53 * w, .02 * w), (.53 * w, .20 * w), (.50 * w, .20 * w)], BRASS(), CR, n=50)
            for j in range(7):
                a = 2 * PI * j / 7
                K.prim("cone", "kg", BRASS(), CR, loc=(.515 * w * math.cos(a), .515 * w * math.sin(a), .30 * w), radius1=.10 * w, radius2=.012 * w, depth=.26 * w, vertices=14)
                K.prim("uv_sphere", "kg", X.AMB(1.5), CR, loc=(.515 * w * math.cos(a), .515 * w * math.sin(a), .44 * w), radius=.035 * w, segments=12, ring_count=8)

    def lay(self, fn, t=0., run=0., mad=0., up=0.):
        """run = phase of the legs; mad opens the claws; up lifts the first third off the ground."""
        n, L = self.n, self.L
        P = []
        for i in range(-1, n + 2):
            s = L * (i + 1) / (n + 2)
            p = Vector(fn(s))
            f = max(0, 1 - i / (n * .38))
            p.z += self.w * 2.6 * up * f * f
            P.append(p)
        def rot(d):
            return Matrix((Vector((d.y, -d.x, 0)).normalized(), d, Vector((d.y, -d.x, 0)).normalized().cross(d))).transposed().to_euler() if abs(d.x) + abs(d.y) > 1e-6 else (0, 0, 0)
        for i, e in enumerate(self.S):
            e.location = P[i + 1]
            e.rotation_euler = rot((P[i + 2] - P[i]).normalized())
        self.H.location = P[0]
        self.H.rotation_euler = rot((P[1] - P[0]).normalized())
        self.H.rotation_euler.z += .10 * math.sin(2.1 * t)
        self.T.location = P[-2]
        self.T.rotation_euler = rot((P[-1] - P[-3]).normalized())
        for a, q, i in self.G:
            ph = run - .85 * i + (PI if q > 0 else 0)
            s, c = math.sin(ph), max(0, math.cos(ph))
            z = .45 * s + .02 * (i - 8)
            y = -.40 * c
            a.rotation_euler = (0, y, z if q > 0 else PI - z)
        w = self.w
        for a, q in self.F:
            a.rotation_euler.z = -q * (-.10 + .55 * mad + .06 * math.sin(7 * t))
        for o, q in zip(self.A, (-1, 1)):
            A.pts(o, [(q * w * (.45 + .62 * j + .12 * math.sin(3.4 * t - .8 * j + q)), -w * (.75 + .92 * j), w * (.10 + .34 * math.sin(.5 * j) + .18 * math.sin(2.7 * t - .7 * j + 2 * q))) for j in range(7)])


def snail(s=1., par=None):
    """The snail of the cave: a small tall glassy shell, a pale foot, two feelers without eyes; +x is forward. Returns (E, set(t))."""
    E = K.empty("snl", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = PALE()
    ft = K.tube("sn", [(-.42, 0, .04), (-.15, 0, .07), (.18, 0, .08), (.36, 0, .13), (.44, 0, .20)], .095, m, E, [.25, 1, 1.05, .9, .7])
    sh = K.pbr("u_shl", (.58, .38, .12), .25, coat=1., sss=.3, bump=.2, bscale=12, col2=(.72, .56, .26), cscale=3)
    n, k = 120, 18
    v = []
    for j in range(n):
        f = j / (n - 1)
        a, r = 2 * PI * 4.2 * f, .205 * (1 - f) ** .95 + .010
        c = Vector((r * 1.02 * math.cos(a), r * 1.02 * math.sin(a), .50 * f))
        for i in range(k):
            b = 2 * PI * i / k
            q = r * .92
            v.append((c.x + q * math.cos(b) * math.cos(a), c.y + q * math.cos(b) * math.sin(a), c.z + q * math.sin(b)))
    o = K.mesh("sn", v, [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(n - 1) for i in range(k)], sh, E, loc=(-.06, 0, .27))
    o.rotation_euler = (0, -.95, 0)
    K.prim("uv_sphere", "sn", m, o, loc=(.215, .02, .0), scale=(.185, .10, .185), segments=30, ring_count=20)          # the body fills the door of the shell
    fe = [K.tube("sn", [(.42, q * .03, .22), (.50, q * .07, .31), (.55, q * .10, .40)], .016, m, E, [1, .8, .6]) for q in (-1, 1)]
    M_ = K.prim("uv_sphere", "sn", mat("x_drm", (.16, .03, .012), .5), E, loc=(.505, 0, .165), scale=(.012, .035, .010), segments=18, ring_count=10)

    def set_(t, chew=0.):
        for i, o_ in enumerate(fe):
            q = 2 * i - 1
            A.pts(o_, [(.42, q * .03, .22), (.50 + .01 * math.sin(2 * t), q * .07, .31), (.55 + .03 * math.sin(1.7 * t + q), q * (.10 + .03 * math.sin(2.1 * t)), .40 + .02 * math.sin(2.6 * t + q))])
        M_.scale = (.012, .035, .010 + .020 * chew * abs(math.sin(8 * t)))
    set_(0)
    return E, set_


class Worm:
    """A thread worm: pale, blind, always hungry. set(P) lays it through the points P (any number)."""

    def __init__(self, r=.03, col=None, par=None, mouth=False, n=13):
        self.n = n
        R_ = np.interp(np.linspace(0, 1, n), (0, .06, .2, .5, .8, 1), (.36, .92, .85, 1.05, .85, .25))
        self.o = K.tube("wrm", [(0, 0, 0)] * n, r, col or PALE(), par, [float(x) for x in R_])
        self.M = K.prim("torus", "wrm", mat("x_drm", (.16, .03, .012), .5), par, major_radius=r * .36, minor_radius=r * .20, major_segments=24) if mouth else None

    def set(self, P):
        P = np.array([tuple(p) for p in P], float)
        x, X_ = np.linspace(0, 1, len(P)), np.linspace(0, 1, self.n)
        A.pts(self.o, [tuple(v) for v in np.column_stack([np.interp(X_, x, P[:, i]) for i in range(3)])])
        if self.M:
            a, b = Vector(P[0]), Vector(P[1])
            self.M.location = a
            self.M.rotation_euler = (a - b).to_track_quat("Z", "Y").to_euler()


class Leech:
    """The guest who does not eat cream: a flat ribbon of thirty rings, olive and honey, a round lip in front, no eyes. set(P, k) lays it along the points P (any number); k 0..1 = how full it is."""

    def __init__(self, w=.05, L=1., n=30, par=None):
        self.w, self.n, self.L = w, n, L
        m = [K.pbr("u_le%d" % i, c, .22, coat=1., sss=.2) for i, c in enumerate(((.24, .20, .045), (.44, .29, .070)))]
        self.S = []
        for i in range(n):
            o = K.prim("uv_sphere", "lee", m[i % 3 == 1], par, segments=22, ring_count=14)
            self.S.append(o)
        self.lip = K.prim("torus", "lee", m[1], par, major_radius=w * .50, minor_radius=w * .20, major_segments=30)

    def set(self, P, k=0.):
        P = [Vector(p) for p in P]
        n = self.n
        Q_ = []
        for i in range(n):
            f = i / (n - 1) * (len(P) - 1)
            j = min(len(P) - 2, int(f))
            a, b, c, d = P[max(0, j - 1)], P[j], P[j + 1], P[min(len(P) - 1, j + 2)]
            q = f - j
            Q_.append(.5 * ((2 * b) + (c - a) * q + (2 * a - 5 * b + 4 * c - d) * q * q + (3 * b - a - 3 * c + d) * q ** 3))
        for i, o in enumerate(self.S):
            f = i / (n - 1)
            d = (Q_[min(n - 1, i + 1)] - Q_[max(0, i - 1)])
            r = self.w * (.42 + .75 * math.sin(PI * min(1, .12 + .88 * f) ** 1.1) ** .7) * (1 + .9 * k * math.sin(PI * f) ** 2)
            o.location = Q_[i]
            o.rotation_euler = d.to_track_quat("Y", "Z").to_euler()
            o.scale = (r, max(d.length * .42, .3 * self.w), r * lerp(.50, .95, k))
        self.lip.location = Q_[0]
        self.lip.rotation_euler = (Q_[0] - Q_[1]).to_track_quat("Z", "Y").to_euler()


class Shrimp:
    """A pale little crustacean, bent like a comma, long feelers; +x is forward, 1 unit long. set(t, k) paddles."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., par=None):
        E = self.E = K.empty("shr", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m, m2 = PALE(), PALE2()
        for i in range(9):
            a = lerp(-.55, 1.75, i / 8)
            r = .135 * math.sin(PI * (i + 1.6) / 11.5)
            K.prim("uv_sphere", "sh", m if i % 2 else m2, E, loc=(.30 * math.cos(a) * 1.35 * (1 if a < 1.57 else 1.2), 0, .30 * math.sin(a) * -.9 + .34 if False else .16 + .28 * math.cos(a - .6) * .55), scale=(.075, r * .8, r), rot=(0, a - .6, 0), segments=26, ring_count=16)
        self.fe = [_leg(E, [(.36, q * .04, .22), (.62, q * .10, .36), (.98, q * .22, .30)], .010, m) for q in (-1, 1)]
        self.L = []
        for i in range(6):
            e = K.empty("shl", (.26 - .10 * i, 0, .10), E)
            for q in (-1, 1):
                _leg(e, [(0, q * .05, 0), (.03, q * .10, -.09), (-.03, q * .11, -.19)], .012, m)
            self.L.append((e, i))

    def set(self, t, k=1.):
        for e, i in self.L:
            e.rotation_euler.y = .45 * k * math.sin(9 * t - .9 * i)


class Cook:
    """One of the tiny cooks: a bean of cream with a cook's hat, a round mouth, two dots of eyes (our joke) and quick arms. Origin at the bottom, .62 high with the hat, faces -y. set(t, talk, look, L, R, hop)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., kind=0, hat=True, par=None):
        E = self.E = K.empty("cok", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.z0, self.s, self.k = loc[2], s, kind
        c = ((.62, .40, .10), (.36, .42, .08), (.60, .25, .035), (.70, .56, .24))[kind % 4]
        m = K.pbr("u_ck%d" % (kind % 4), c, .28, coat=1., sss=.4)
        B = self.B = K.empty("ckb", (0, 0, 0), E)
        f = (1., 1.18, .92, 1.08)[kind % 4]
        V.lathe("ck", [(0, .0), (.10, .012), (.150, .07), (.150, .20 * f), (.146, .30 * f), (.105, .385 * f), (.04, .415 * f), (0, .418 * f)], m, B, n=44)
        self.h = .418 * f
        z = .285 * f
        self.P = []
        for q in (-1, 1):
            K.prim("uv_sphere", "ck", CREAM(), B, loc=(q * .052, -.128, z), scale=(.036, .022, .042), segments=22, ring_count=14)
            self.P.append((q, K.prim("uv_sphere", "ck", INK(), B, loc=(q * .050, -.150, z), scale=(.015, .008, .019), segments=14, ring_count=8)))
        self.z = z
        self.M = K.prim("uv_sphere", "ck", mat("x_drm", (.16, .03, .012), .5), B, loc=(0, -.146, z - .092), scale=(.04, .02, .012), segments=22, ring_count=14)
        if hat:
            w = K.pbr("u_ckh", (.80, .76, .58), .85, bump=.3, bscale=26, sss=.1)
            V.lathe("ck", [(.088, self.h - .045), (.090, self.h + .055), (.118, self.h + .085), (.122, self.h + .125), (.085, self.h + .160), (0, self.h + .168)], w, B, n=36)
        self.A = [K.tube("ck", [(0, 0, 0)] * 3, .018, m, B) for _ in range(2)]
        self.set(0)

    def set(self, t, talk=0., look=(0, 0), L=(.21, -.05, .12), R=(-.21, -.05, .12), hop=0., lean=0.):
        self.M.scale = (.040 + .010 * talk, .020, .007 + .038 * talk)
        for q, p in self.P:
            p.location = (q * .050 + .015 * look[0], -.150, self.z + .016 * look[1])
        self.E.location.z = self.z0 + self.s * .10 * hop
        self.B.rotation_euler = (0, .06 * math.sin(6 * t + self.k) + lean, 0)
        for o, h, q in zip(self.A, (L, R), (1, -1)):
            a, c = Vector((q * .138, -.02, .20)), Vector(h)
            A.pts(o, [tuple(a), tuple((a + c) / 2 + Vector((q * .03, 0, -.03))), tuple(c)])


def web(c=(0, 0, 1.4), r=1.2, n=13, turns=9, par=None, seed=1, rot=0., drops=90, m=None):
    """Threads like glass: spokes and a spiral in the xz plane, with small drops. Returns (E, points of the spokes)."""
    q = random.Random(seed)
    E = K.empty("web", c, par)
    E.rotation_euler.z = rot
    m = m or K.pbr("u_web", (.82, .80, .60), .15, coat=1., emit=(.9, .84, .52), es=.12)
    an = [2 * PI * i / n + q.uniform(-.12, .12) for i in range(n)]
    rr = [r * q.uniform(.85, 1.25) for _ in range(n)]
    for a, l in zip(an, rr):
        K.tube("wb", [(0, 0, 0), (l * .5 * math.cos(a), 0, l * .5 * math.sin(a) - .01), (l * math.cos(a), 0, l * math.sin(a))], .0042, m, E)
    P = []
    for j in range(turns * n):
        a, f = an[j % n], (j + 3) / (turns * n + 3)
        l = rr[j % n] * f * .92
        P.append((l * math.cos(a), -.002, l * math.sin(a) - .012 * (j % 2)))
    for j in range(len(P) - 1):
        a, b = Vector(P[j]), Vector(P[j + 1])
        K.tube("wb", [tuple(a), tuple((a + b) / 2 - (a + b) / 2 * .045), tuple(b)], .0030, m, E)
    if drops:
        D_ = W.Dots(drops, (.86, .90, .62), .5, "wbd", E)
        i = [q.randrange(len(P) - 1) for _ in range(drops)]
        f = [q.random() for _ in range(drops)]
        D_.set([tuple(Vector(P[a]).lerp(Vector(P[a + 1]), b)) for a, b in zip(i, f)], [q.uniform(.004, .011) for _ in range(drops)])
    return E, P


def key(k=1., tgt=(0, 0, 1.2), warm=(1, .74, .40), cool=(.42, .90, .78)):
    return A.key(k, tgt, warm=warm, cool=cool)


class Lift:
    """The way down for two: a copper tub on one rope. Ziad and Burghi stand in it. set(z, turn, sway, top)."""

    def __init__(self, r=.74, lamp=True, h=.74):
        E = self.E = K.empty("lft", (0, 0, 0))
        self.r = r
        V.lathe("lf", [(0, .0), (r * .82, .0), (r * .90, .04), (r, h), (r + .035, h + .012), (r + .035, h + .045), (r - .03, h + .045), (r - .05, h), (r * .84, .07), (0, .06)], K.pbr("u_tub", (.50, .185, .055), .32, 1., bump=.35, bscale=9, col2=(.10, .30, .19), cscale=1.6), E, n=90)
        for z in (.18, h - .12):
            K.prim("torus", "lf", IRON(), E, loc=(0, 0, z), major_radius=lerp(r * .90, r, z / h) + .006, minor_radius=.016, major_segments=80)
        for i in range(24):
            a = 2 * PI * i / 24
            for z in (.18, h - .12):
                q = lerp(r * .90, r, z / h) + .018
                K.prim("uv_sphere", "lf", BRASS(), E, loc=(q * math.cos(a), q * math.sin(a), z), radius=.013, segments=12, ring_count=8)
        self.top = 2.55
        rp = mat("u_rop", (.52, .38, .16), .9, bump=1.4, bscale=40)
        for i in range(3):
            a = 2.094 * i - .52
            K.tube("lf", [(r * math.cos(a), r * math.sin(a), h), (0, 0, self.top)], .012, rp, E)
        K.prim("torus", "lf", BRASS(), E, loc=(0, 0, self.top + .05), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.014, major_segments=30)
        self.R = Rope(.018)
        self.l = K.light("POINT", (0, -.5, 2.35), 16, (1, .74, .40), .12, None) if lamp else None

    def set(self, z=0., turn=0., sway=0., top=12.):
        self.E.location, self.E.rotation_euler = (0, 0, z), (0, sway, turn)
        bpy.context.view_layer.update()
        self.R.set((0, 0, z + top), self.E.matrix_world @ Vector((0, 0, self.top + .10)))
        if self.l:
            self.l.location = (.25, -.62, z + 2.25)

    def at(self, x, y, z=.07):
        return self.E.matrix_world @ Vector((x, y, z))


class Bug:
    """A small guest from above: a round beetle in green and copper with a travelling bag. set(t, walk)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., bag=True, col=(.05, .26, .09)):
        E = self.E = K.empty("bug", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m = K.pbr("u_bug%.2f" % col[0], col, .22, .6, coat=1.)
        dk = K.pbr("u_bgd", (.05, .030, .012), .35, coat=.8)
        K.prim("uv_sphere", "bg", m, E, loc=(0, .06, .15), scale=(.13, .17, .11), segments=44, ring_count=26)
        K.tube("bg", [(0, -.10, .20), (0, .02, .262), (0, .20, .20)], .004, dk, E)
        K.prim("uv_sphere", "bg", dk, E, loc=(0, -.13, .14), scale=(.075, .07, .065), segments=34, ring_count=20)
        for q in (-1, 1):
            K.prim("uv_sphere", "bg", CREAM(), E, loc=(q * .036, -.185, .17), radius=.028, segments=22, ring_count=14)
            K.prim("uv_sphere", "bg", INK(), E, loc=(q * .034, -.208, .172), radius=.013, segments=16, ring_count=10)
            K.tube("bg", [(q * .03, -.17, .195), (q * .06, -.24, .27), (q * .10, -.28, .26)], .005, dk, E)
        self.L = []
        for i in range(3):
            for q in (-1, 1):
                e = K.empty("bgl", (q * .08, -.06 + .09 * i, .11), E)
                K.tube("bg", [(0, 0, 0), (q * .10, 0, .05), (q * .15, 0, -.11)], .010, dk, e)
                self.L.append((e, q, i))
        if bag:
            B = self.bag = K.empty("bgb", (.23, -.08, .075), E)
            K.prim("cube", "bg", mat("u_bag", (.42, .17, .05), .6, bump=.4, bscale=30), B, scale=(.035, .085, .06), size=2, bevel=.012)
            K.prim("torus", "bg", BRASS(), B, loc=(0, 0, .072), rot=(0, PI / 2, 0), major_radius=.026, minor_radius=.006, major_segments=24)

    def set(self, t, walk=None):
        for e, q, i in self.L:
            ph = (walk or 0) + PI * ((i + (q > 0)) % 2)
            e.rotation_euler = (0, (-.22 if q > 0 else .22) * max(0, math.cos(ph)) * (walk is not None), .30 * math.sin(ph) * q * (walk is not None) + (i - 1) * .4 * q)


# ---------------------------------------------------------------- under the water
def below(seed=1, k=1., top=2.4, stones=20, glow=True, clear=.7):
    """The flooded part of the house: warm green water, scalloped walls that fade away, pale stones, a silver skin above at the height top. Returns h(x, y)."""
    K.world((.010, .040, .022), 1.1 * k)
    K.Fog(3.2, 9., (.012, .080, .044), .85)
    q = random.Random(seed)
    m = mat("u_uwl", (.13, .24, .10), .7, bump=1.4, bscale=4, col2=(.045, .11, .045), cscale=1.3)
    n, w = 130, 70
    v = []
    for j in range(w):
        for i in range(n):
            a, e = lerp(-.35, PI + .35, i / (n - 1)), lerp(-.4, 1.35, j / (w - 1))
            f = K.fbm(3 * math.cos(a), 3 * math.sin(a) * math.cos(e), 3 * math.sin(e) + seed, 4)
            r = 1 + .26 * f + .10 * abs(math.sin(5 * a + 2 * f)) * abs(math.sin(5 * e + 2 * f))
            v.append((4.8 * r * math.cos(a) * math.cos(e), 1.0 + 5.0 * r * math.sin(a) * math.cos(e), .3 + 3.4 * r * math.sin(e)))
    K.mesh("uwl", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(w - 1) for i in range(n - 1)], m, None)
    h = lambda x, y: .16 * K.fbm(x * .7, y * .7, seed, 3) + .03 * K.fbm(x * 3, y * 3, seed, 3)
    nx = 120
    P = [(lerp(-7, 7, i / (nx - 1)), lerp(-5, 8, j / (nx - 1))) for j in range(nx) for i in range(nx)]
    K.mesh("ufl", [(x, y, h(x, y)) for x, y in P], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nx - 1) for i in range(nx - 1)], mat("u_ufl", (.30, .27, .11), .85, bump=.8, bscale=6, col2=(.15, .18, .07), cscale=1.2), None)
    st = mat("u_ust", (.42, .36, .17), .6, bump=.7, bscale=6, col2=(.20, .22, .09), cscale=1.6, coat=.2)
    for i in range(stones):
        s_ = (-1) ** i
        x, y, a = s_ * q.uniform(clear, 3.6), q.uniform(-.3, 4), q.uniform(.12, .5)
        K.prim("uv_sphere", "ust", st, None, loc=(x, y, h(x, y) + .1 * a), scale=(a * q.uniform(.9, 1.5), a, a * q.uniform(.5, .95)), rot=(0, 0, q.uniform(0, 3)), segments=34, ring_count=20)
    K.prim("cylinder", "usk", K.pbr("u_usk", (.22, .46, .26), .08, coat=1., bump=.45, bscale=2.2, emit=(.25, .62, .32), es=.22), None, loc=(0, 2, top + .01), radius=8, depth=.02, vertices=80)
    K.light("AREA", (-1.6, -1.8, top - .15), 130 * k, (1, .86, .52), .8, (0, .6, .7)).visible_glossy = False
    K.light("AREA", (1.8, 1.4, top - .15), 130 * k, (.42, 1, .62), 1., (0, .8, .4)).visible_glossy = False
    if glow:
        K.light("POINT", (0, 5.0, .8), 160 * k, (.62, 1, .38), .5).visible_glossy = False
    return h


class Bubbles:
    """Strings of bubbles that rise from points. set(t, P, k): P = list of (x, y, z)."""

    def __init__(self, n=40, seed=1, r=(.008, .030), hgt=2.2):
        q = random.Random(seed)
        m = K.pbr("u_bbl", (.75, .95, .70), .02, coat=1., alpha=.22)
        self.h = hgt
        self.B = [(thin1(K.prim("uv_sphere", "bub", m, None, radius=1, segments=20, ring_count=12)), q.random(), q.uniform(*r), q.uniform(0, 6)) for _ in range(n)]

    def set(self, t, P, k=1., sp=.45, spread=.10):
        for i, (o, f0, r, p) in enumerate(self.B):
            f = (t * sp * (.8 + .4 * f0) + f0 * 7.3) % 1
            c = P[i % len(P)]
            z = c[2] + self.h * f
            o.location = (c[0] + spread * (.3 + f) * math.sin(9 * f + p), c[1] + spread * (.3 + f) * math.cos(7 * f + p), z)
            s = max(1e-4, r * (.6 + .6 * f) * k)
            o.scale = (s * 1.1, s * 1.1, s * .9)


def thin1(o):
    X.thin(o)
    return o


class Bowl:
    """A round glass diving helmet with a copper collar for a head. set(p, r): p = centre of the head."""

    def __init__(self, r=.40, par=None, hose=True):
        E = self.E = K.empty("dbw", (0, 0, 0), par)
        X.thin(K.prim("uv_sphere", "dbw", K.pbr("u_bwl", (.82, .96, .78), .02, coat=1., alpha=.13), E, radius=r, segments=70, ring_count=44))
        V.lathe("dbw", [(r * .62, -r * .90), (r * .72, -r * .84), (r * .74, -r * .70), (r * .66, -r * .66), (r * .60, -r * .80)], COPPER(), E, n=70)
        for i in range(8):
            a = PI * i / 4 + .2
            K.prim("uv_sphere", "dbw", BRASS(), E, loc=(r * .75 * math.cos(a), r * .75 * math.sin(a), -r * .78), radius=r * .045, segments=14, ring_count=10)
        self.r = r
        self.H = K.tube("dbh", [(0, 0, 0)] * 6, .020, K.pbr("u_rub", (.035, .030, .018), .55, coat=.3, bump=.2, bscale=30), None) if hose else None

    def set(self, p, top=(0, .6, 3.), rot=(0, 0, 0)):
        p = Vector(p)
        self.E.location, self.E.rotation_euler = p, rot
        if self.H:
            a = p + Vector((0, self.r * .7, self.r * .55))
            A.pts(self.H, [tuple(a.lerp(Vector(top), i / 5) + Vector((.10 * math.sin(1.7 * i), 0, -.10 * math.sin(PI * i / 5)))) for i in range(6)])


# ---------------------------------------------------------------- the kitchen inside the cream
CREM = lambda: K.pbr("u_crm", (.74, .62, .32), .25, coat=1., sss=.4, bump=.15, bscale=9)
FLAM = ((1, .42, .05), (1, .72, .20), (1, .92, .60))


def flame(e, s=1., green=False):
    """A flame of three nested drops under the empty e. Returns set(k, t)."""
    f_ = K.empty("flm", (0, 0, 0), e)
    P = [(0, 0), (.032, .025), (.040, .06), (.026, .12), (.010, .17), (0, .20)]
    for i, (es, q) in enumerate(((2.6, 1.), (4., .62), (6, .34))):
        c = ((.62, .85, .08), (.95, .95, .20), (1, .95, .62))[i] if green else FLAM[i]
        o = V.lathe("fl", [(r * q, .008 + z * lerp(1, q, .6)) for r, z in P], K.pbr("u_fl%d%d" % (i, green), c, .6, emit=c, es=es, alpha=.6 if i == 0 else 1.), f_, n=22)
        o.visible_shadow = False
    p = 9.7 * e.location.x + 5.1 * e.location.y

    def f(k, t):
        f_.scale = (max(1e-3, s * k * (1 + .08 * math.sin(17 * t + p))), max(1e-3, s * k), max(1e-3, s * k * (1 + .16 * math.sin(11 * t + p) + .08 * math.sin(23 * t + 2 * p))))
        f_.rotation_euler = (.05 * math.sin(7 * t + p), .10 * math.sin(5 * t + p), 0)
    return f


class Stove:
    """A round copper stove with a ring of flames, a pot and, behind it, the gas pipe. Top at z .46. set(t, k)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., pot=True, green=False, light=10):
        E = self.E = K.empty("stv", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        V.lathe("st", [(0, 0), (.27, 0), (.29, .03), (.26, .07), (.255, .36), (.29, .40), (.30, .44), (.27, .46), (0, .46)], COPPER(), E, n=70)
        K.prim("cube", "st", IRON(), E, loc=(0, -.252, .22), scale=(.12, .022, .10), size=2, bevel=.015)
        K.prim("cube", "st", K.pbr("u_stf", (1, .45, .05), .5, emit=(1, .38, .04), es=2.2), E, loc=(0, -.276, .22), scale=(.085, .004, .045), size=2)
        for i in range(5):
            K.prim("cube", "st", IRON(), E, loc=(-.07 + .035 * i, -.282, .22), scale=(.006, .005, .05), size=2)
        self.F = []
        for i in range(7):
            a = 2 * PI * i / 7
            e = K.empty("stq", (.155 * math.cos(a), .155 * math.sin(a), .46), E)
            self.F.append(flame(e, .62, green))
        self.P = None
        if pot:
            P = self.P = K.empty("stp", (0, 0, .56), E)
            V.lathe("st", [(0, 0), (.17, 0), (.205, .03), (.215, .20), (.235, .215), (.205, .215), (.19, .04), (0, .03)], (IRON, COPPER)[int(loc[0] * 7) % 2](), P, n=60)
            for q in (-1, 1):
                K.prim("torus", "st", BRASS(), P, loc=(q * .235, 0, .15), rot=(0, PI / 2, 0), major_radius=.032, minor_radius=.008, major_segments=26)
            self.S = K.prim("cylinder", "st", CREM(), P, loc=(0, 0, .17), radius=.196, depth=.03, vertices=50)
            self.B = [K.prim("uv_sphere", "st", CREM(), P, loc=(.11 * math.cos(2.1 * i), .11 * math.sin(2.1 * i), .185), radius=.04, segments=18, ring_count=12) for i in range(4)]
        self.l = K.light("POINT", (loc[0], loc[1] - .1 * s, loc[2] + .62 * s), light, (1, .66, .24), .12)
        self.l.visible_glossy = False

    def set(self, t, k=1.):
        for f in self.F:
            f(k, t)
        if self.P:
            self.P.rotation_euler = (.02 * math.sin(13 * t), .02 * math.cos(11 * t), 0)
            for i, b in enumerate(self.B):
                q = (t * 1.3 + i * .25) % 1
                b.scale = (max(.01, math.sin(PI * q)),) * 3


def galley(seed=1, k=1., wide=5.2, deep=5.6, stoves=((-1.5, 2.2, .9), (1.45, 2.3, .95), (.0, 3.2, 1.)), far=26):
    """The kitchen in a fold of the living cream: walls like whipped milk, pillars of threads, copper pots on every hook, drops of water as lamps. Returns (h, list of stoves)."""
    K.world((.060, .040, .014), .9 * k)
    n, m = 160, 80
    v = []
    for j in range(m):
        e = lerp(-.15, PI / 2, j / (m - 1))
        for i in range(n):
            a = lerp(-.45, PI + .45, i / (n - 1))
            d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
            f = K.fbm(d.x * 2, d.y * 2, d.z * 2 + seed, 4)
            r = 1 + .16 * f + .07 * abs(math.sin(6 * d.x + 2 * f) * math.sin(5 * d.z + f))
            v.append((d.x * wide * r, 1.0 + d.y * deep * r, .2 + d.z * 3.1 * r))
    wl = mat("u_gwl", (.66, .50, .22), .35, bump=.5, bscale=6, col2=(.46, .28, .075), cscale=1.3, coat=.8, sss=.2)
    K.mesh("gal", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], wl, None)
    h = lambda x, y: .05 * K.fbm(x * 1.1, y * 1.1, seed, 3)
    nx = 100
    P = [(lerp(-7, 7, i / (nx - 1)), lerp(-5, 8, j / (nx - 1))) for j in range(nx) for i in range(nx)]
    K.mesh("gfl", [(x, y, h(x, y)) for x, y in P], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nx - 1) for i in range(nx - 1)], mat("u_gfl", (.50, .34, .12), .3, bump=.4, bscale=5, col2=(.34, .20, .06), cscale=1.5, coat=.8), None)
    q = random.Random(seed)
    for i in range(16):                                            # pillars of threads
        s_ = (-1) ** i
        x, y = s_ * q.uniform(1.9, 4.2), q.uniform(1.2, 5.2)
        for j in range(3):
            p = q.uniform(0, 6)
            K.tube("gpl", [(x + .10 * math.sin(1.4 * z_ + p) + .07 * j, y + .1 * math.cos(1.2 * z_ + p), .52 * z_ - .1) for z_ in range(8)], q.uniform(.035, .075), CREM(), None, [2., 1, .8, .7, .7, .8, 1.1, 2.])
    ST = [Stove((x, y, h(x, y)), 0, s, light=16 * k) for x, y, s in stoves]
    rl = COPPER()
    K.tube("grl", [(-2.6, 3.1, 1.95), (-1, 3.4, 1.85), (1, 3.4, 1.85), (2.6, 3.1, 1.95)], .022, rl, None)
    for i in range(11):                                            # ladles, pans and lids on the rail
        x = -2.2 + .44 * i
        y, z = 3.38 - .05 * x * x, 1.84 + .015 * x * x
        e = K.empty("gld", (x, y, z))
        if i % 3 == 0:
            V.lathe("gl", [(0, 0), (.13, 0), (.16, .045), (.15, .045), (.125, .012), (0, .012)], (COPPER, IRON, BRASS)[i % 2](), K.empty("gp", (0, -.02, -.52), e), n=40).rotation_euler.x = PI / 2
            K.tube("gl", [(0, 0, 0), (0, 0, -.38)], .012, IRON(), e)
        elif i % 3 == 1:
            K.tube("gl", [(0, 0, 0), (0, 0, -.42)], .010, BRASS(), e)
            K.prim("uv_sphere", "gl", BRASS(), e, loc=(0, 0, -.46), radius=.062, segments=26, ring_count=16)
        else:
            K.tube("gl", [(0, 0, 0), (0, 0, -.30)], .010, WALN(), e)
            K.tube("gl", [(0, 0, -.28), (.05, 0, -.40), (0, 0, -.52), (-.05, 0, -.40), (0, 0, -.28)], .006, STEEL(), e)
            K.tube("gl", [(0, 0, -.28), (0, .05, -.40), (0, 0, -.52), (0, -.05, -.40), (0, 0, -.28)], .006, STEEL(), e)
    dr = K.pbr("u_gdr", (.70, .62, .24), .05, coat=1., emit=(1, .72, .24), es=1.6)
    for x, y, z in ((-1.1, 1.6, 2.35), (1.1, 1.8, 2.4), (0, 2.8, 2.55), (-2.2, 2.8, 2.2), (2.2, 2.7, 2.2)):
        K.tube("gdr", [(x, y, 3.1), (x, y, z + .10)], .008, CREM(), None)
        V.lathe("gdr", [(0, -.11), (.07, -.085), (.095, -.02), (.07, .05), (.02, .11), (0, .13)], dr, K.empty("gdr", (x, y, z)), n=26)
        K.light("POINT", (x, y - .05, z - .16), 13 * k, (1, .76, .38), .1).visible_glossy = False
    K.light("AREA", (-2.4, -2.6, 2.7), 120 * k, (1, .82, .50), 1., (0, 1., .6)).visible_glossy = False
    K.light("AREA", (2.6, -1.6, 2.4), 60 * k, (.70, 1, .62), 1., (0, 1.4, .6)).visible_glossy = False
    return h, ST


class Crew:
    """Many cooks at work. P = [(x, y, rot, s, kind)]; set(t): they stir, chop, hop, shout. walk = cooks that run along a line."""

    def __init__(self, P, h=None, seed=1):
        self.h = h or (lambda x, y: 0)
        self.C = [Cook((x, y, self.h(x, y)), r, s, kd) for x, y, r, s, kd in P]
        q = random.Random(seed)
        self.p = [q.uniform(0, 6) for _ in P]

    def set(self, t, k=1., look=None, cheer=0.):
        for i, (c, p) in enumerate(zip(self.C, self.p)):
            a = 7 * t + p
            up = cheer * (.16 + .06 * math.sin(11 * t + p))
            c.set(t + p, talk=k * max(0, math.sin(6 * t + 2 * p)), look=look or (.8 * math.sin(1.7 * t + p), .3 * math.sin(2.1 * t + p)),
                  L=(.20, -.14 - .05 * math.sin(a), .19 + .04 * math.cos(a) + up), R=(-.20, -.14 + .05 * math.sin(a), .19 - .04 * math.cos(a) + up), hop=k * max(0, math.sin(5 * t + p)) * (.25 + .8 * cheer))


CREW = [(-1.0, 1.55, .5, .95, 0), (-.55, 2.45, .1, .9, 1), (.62, 2.55, -.2, .95, 2), (1.0, 1.60, -.6, 1.0, 3), (-1.95, 1.75, .9, .9, 2), (1.95, 1.85, -.9, .9, 1), (.05, 2.35, 0, .85, 3), (-2.4, 2.9, .7, .85, 0), (2.4, 3.0, -.7, .85, 0)]
