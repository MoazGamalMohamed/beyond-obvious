"""Kit of film 23, the frozen groom: a small wood frog, birches in four seasons, the wedding things, falling snow and rain, the round houses of the cell city.

Units: metres on screen; the frog is shown big (s = .6: about 28 cm) so that it can act. Everything faces -y at rot 0."""
import math
import random

import bpy
import cast as C
import clinic as M
import kit as K
import nerves as W
import numpy as np
import rain as R
import scute as Y
import space3 as S3
import taiga as A
import villa as V
from mathutils import Matrix, Vector

seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
PI = math.pi
INK, CREAM, BRASS, COPPER, WALN, STEEL = Y.INK, Y.CREAM, Y.BRASS, Y.COPPER, Y.WALN, Y.STEEL
AMB = lambda es=1.5: K.pbr("x_amb%d" % (es * 10), (1, .62, .20), .4, emit=(1, .52, .11), es=es)
VELV = lambda: mat("x_vel", (.018, .105, .062), .75, bump=.25, bscale=70)
RUST = lambda: mat("x_rus", (.42, .115, .018), .85, bump=.6, bscale=60)

K.FAST = True
A.SKY.update({
    "wnight": ((.030, .055, .050), [(0, (.02, .04, .03)), (.29, (.10, .17, .11)), (.38, (.06, .15, .12)), (.6, (.018, .070, .065)), (1, (.004, .018, .022))], (-6, -3, 9), .55, (.62, .95, .80)),
    "gold": ((.110, .095, .050), [(0, (.22, .17, .06)), (.29, (.95, .66, .24)), (.38, (.72, .68, .36)), (.55, (.24, .50, .36)), (.8, (.05, .34, .30)), (1, (.02, .20, .20))], (-8, -4, 7), 3.3, (1, .80, .45)),
    "dusk2": ((.060, .055, .035), [(0, (.05, .05, .025)), (.29, (.46, .20, .045)), (.35, (.62, .34, .09)), (.48, (.16, .22, .12)), (.7, (.02, .10, .085)), (1, (.004, .035, .038))], (-9, 2, 4), 1.3, (1, .62, .28)),
    "wmorn": ((.115, .120, .090), [(0, (.30, .30, .20)), (.29, (.95, .82, .52)), (.40, (.62, .72, .52)), (.7, (.18, .42, .37)), (1, (.05, .24, .26))], (-7, -4, 5), 2.7, (1, .82, .52)),
    "spring": ((.100, .120, .070), [(0, (.12, .20, .08)), (.29, (.78, .82, .42)), (.40, (.36, .64, .42)), (.7, (.06, .38, .34)), (1, (.02, .20, .22))], (-6, -5, 8), 3.2, (1, .88, .58)),
    "rainy": ((.032, .045, .036), [(0, (.02, .03, .02)), (.29, (.14, .16, .08)), (.40, (.07, .12, .08)), (.7, (.018, .050, .045)), (1, (.005, .018, .020))], (-6, -3, 8), .7, (.86, .95, .66)),
    "dawn2": ((.085, .080, .050), [(0, (.12, .10, .04)), (.29, (.90, .48, .13)), (.36, (.90, .66, .28)), (.5, (.38, .50, .30)), (.75, (.06, .24, .20)), (1, (.02, .11, .12))], (7, 6, 3.2), 2.4, (1, .70, .34)),
})
air, key = A.air, A.key


# ---------------------------------------------------------------- the two
def tie(par, loc, s=1., m=None, rot=(0, 0, 0)):
    """A bow tie; bow in the x-z plane, front to -y."""
    E = K.empty("tie", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    m = m or RUST()
    for q in (-1, 1):
        K.prim("cone", "ti", m, E, loc=(q * .062, 0, 0), rot=(0, -q * PI / 2, 0), scale=(1, .55, 1), radius1=.052, radius2=.012, depth=.11, vertices=28)
    K.prim("uv_sphere", "ti", m, E, scale=(.020, .020, .022), segments=20, ring_count=12)
    return E


def burghi(hat=True, bow=True, wool=False):
    """The wedding planner: a bottle green top hat with a brass band and a golden birch leaf, a rust bow tie. "bhat" is loose. wool: a winter cap instead."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        E = K.empty("bhat", (.0, .02, .345), H)
        E.rotation_euler = (-.10, .10, 0)
        if wool:
            V.lathe("bh", [(.30, -.05), (.325, .0), (.318, .06), (.27, .16), (.16, .225), (0, .245)], mat("x_wol", (.46, .20, .025), .95, bump=1.2, bscale=26), E, n=80, sy=.95)
            K.prim("torus", "bh", mat("x_wo2", (.62, .50, .28), .95, bump=1., bscale=40), E, loc=(0, 0, -.03), scale=(1, .95, 1.2), major_radius=.310, minor_radius=.036, major_segments=70)
            K.prim("uv_sphere", "bh", mat("x_wo2", (.62, .50, .28), .95, bump=1., bscale=40), E, loc=(0, 0, .275), radius=.060, segments=30, ring_count=20)
        else:
            V.lathe("bh", [(.36, .012), (.365, .0), (.24, -.006), (.215, .03), (.205, .16), (.232, .335), (.225, .345), (0, .345)], mat("x_hat", (.055, .034, .022), .7, bump=.25, bscale=70), E, n=90, sy=.94)
            V.lathe("bh", [(.219, .03), (.213, .032), (.208, .085), (.214, .087)], RUST(), E, n=90, sy=.94)
            leaf(E, (.16, -.17, .13), .085, 1, rot=(PI / 2 - .2, .5, .5))
    if bow:
        tie(B, (0, -.245, .205), 1.15, rot=(-.35, 0, 0))
    return b


def ziad(loc=(0, 0, 0), rot=0., cap=False):
    """The best man: a bottle green jersey, brown trousers, a rust scarf; cap = a knitted cap for the snow."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_grn", (.022, .150, .090), .85, bump=.5, bscale=60, sss=.05), K.pbr("z_brn", (.085, .048, .022), .85, bump=.3, bscale=40)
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
    m3 = RUST()
    for i, (zz, r) in enumerate(((0, .104), (.038, .096))):
        K.prim("torus", "zs", m3, E, loc=(0, .012, zz), rot=(.16, -.06 * (-1) ** i, 0), scale=(1.08, 1, 1), major_radius=r, minor_radius=.029, major_segments=50)
    K.tube("zs", [(.05, -.10, .0), (.075, -.150, -.05), (.070, -.165, -.13), (.080, -.160, -.20)], .032, m3, E, [.8, 1, 1, .9])
    if cap:
        w_ = mat("x_wo2", (.62, .50, .28), .95, bump=1., bscale=40)
        V.lathe("zs", [(.128, .235), (.137, .265), (.133, .315), (.098, .375), (.045, .402), (0, .407)], mat("x_wol", (.46, .20, .025), .95, bump=1.2, bscale=26), E, n=60, sy=1.12)
        K.prim("torus", "zs", w_, E, loc=(0, 0, .245), scale=(1, 1.12, 1.2), major_radius=.130, minor_radius=.019, major_segments=60)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


# ---------------------------------------------------------------- the groom
class Frog:
    """The wood frog with its black mask. Root E faces -y.

    set(ice=0..1, lid=0 open..1 closed, leap=0..1 stretched, look=(yaw, pitch), sac=0..1 blown, breathe=phase, squash=1): ice pales the skin, grows frost and a glass skin, and turns the eyes white."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=.6, bow=True, veil=False, par=None, simple=False, dark=0):
        E = self.E = K.empty("fr", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.s = s
        I_ = self.I = K.empty("fri", (0, 0, 0), E)
        I_.rotation_euler.z = -PI / 2
        k = 1 if not simple else .5
        self.c0 = [(.34, .165, .045), (.25, .15, .06), (.42, .20, .05)][dark % 3]
        nm = "%d" % (dark % 3) if simple else "_%d" % len([o for o in bpy.data.objects if o.name.startswith("fri")])
        sk = self.sk = K.pbr("x_sk" + nm, self.c0, .38, coat=.7, bump=.45, bscale=26, sss=.08)
        be = self.be = K.pbr("x_be" + nm, (.62, .52, .28), .45, coat=.5, sss=.1)
        dk = mat("x_dk", (.028, .017, .010), .4, coat=.6)
        go = mat("x_go", (.62, .42, .13), .5, coat=.5)
        ns = lambda n: max(12, int(n * k))
        self.B = K.empty("frb", (0, 0, 0), I_)
        K.prim("uv_sphere", "fr", sk, self.B, loc=(-.02, 0, .135), rot=(0, -.38, 0), scale=(.235, .135, .105), segments=ns(70), ring_count=ns(44))
        K.prim("uv_sphere", "fr", be, self.B, loc=(.02, 0, .105), rot=(0, -.30, 0), scale=(.205, .118, .080), segments=ns(60), ring_count=ns(34))
        self.H = H = K.empty("frh", (.15, 0, .195), self.B)
        K.prim("uv_sphere", "fr", sk, H, loc=(.045, 0, .0), rot=(0, .10, 0), scale=(.130, .110, .066), segments=ns(60), ring_count=ns(36))
        K.prim("uv_sphere", "fr", be, H, loc=(.045, 0, -.020), scale=(.120, .100, .052), segments=ns(50), ring_count=ns(30))
        K.tube("fr", [(.045 + .127 * math.cos(a), .104 * math.sin(a), -.010 + .016 * abs(math.sin(a)) ** 2) for a in np.linspace(-1.35, 1.35, 21)], .0035, dk, H)
        self.L, self.EY, self.WH, self.S = [], [], [], []
        ey, wh = K.pbr("x_ey", (.86, .50, .06), .12, coat=1., emit=(.9, .4, .03), es=.12), K.pbr("x_wh", (.72, .84, .74), .30, coat=1., bump=.4, bscale=60)
        for q in (-1, 1):
            K.tube("fr", [(.045 + .127 * math.cos(a), q * .107 * math.sin(a), .010 - .006 * a) for a in np.linspace(.35, 2.35, 12)], .024, dk, H, [.25, .45, .62, .75, .85, .95, 1.05, 1.1, 1.05, .85, .55, .2])
            K.prim("uv_sphere", "fr", sk, H, loc=(.058, q * .068, .050), radius=.036, segments=ns(36), ring_count=ns(24))
            e = K.empty("fre", (.066, q * .078, .055), H)
            e.rotation_euler.z = q * .75
            G = [K.prim("uv_sphere", "fr", ey, e, radius=.034, segments=ns(36), ring_count=ns(24)), K.prim("uv_sphere", "fr", INK(), e, loc=(.024, 0, .002), scale=(.012, .022, .015), segments=ns(24), ring_count=14)]
            if not simple:
                G.append(K.prim("uv_sphere", "fr", K.pbr("x_gl", (1, 1, .9), .1, emit=(1, 1, .85), es=1.2), e, loc=(.034, q * -.010, .011), radius=.0045, segments=12, ring_count=8))
            self.EY.append(G)
            self.WH.append(K.prim("uv_sphere", "fr", wh, e, radius=.0345, segments=ns(36), ring_count=ns(24)))
            self.L.append(K.prim("uv_sphere", "fr", sk, e, radius=.0368, segments=ns(36), ring_count=ns(24)))
            K.tube("fr", [(-.15, q * .075, .19), (-.05, q * .100, .200), (.05, q * .086, .205)], .007, go, self.B, [.6, 1, .6])
            self.S.append(K.prim("uv_sphere", "fr", K.pbr("x_sac", (.66, .50, .22), .25, coat=.8, sss=.3), H, loc=(-.03, q * .10, -.045), radius=.06, segments=ns(40), ring_count=ns(26)))
            K.tube("fr", [(.110, q * .078, .10), (.125, q * .135, .06), (.150, q * .130, .012), (.20, q * .150, .006)], .022, sk, I_, [1.2, 1, .8, .5])
            for a in (-.5, 0, .5):
                K.tube("fr", [(.165, q * .135, .008), (.165 + .062 * math.cos(a), q * .135 + .062 * math.sin(a), .006)], .008, sk, I_, [1, .8])
        r_ = random.Random(3)
        for i in range(0 if simple else 16):
            a, h = r_.uniform(0, 6.28), r_.uniform(.35, 1.2)
            K.prim("uv_sphere", "fr", dk, self.B, loc=(-.04 + .215 * math.cos(a) * math.cos(h), .128 * math.sin(a) * math.cos(h), .135 + .098 * math.sin(h) + .08 * math.cos(a) * math.cos(h)), scale=(.014, .012, .006), segments=14, ring_count=8)
        self.K = [(q, K.tube("fr", [(0, 0, 0)] * 5, .034, sk, I_, [1.5, 1.35, .95, .8, .4])) for q in (-1, 1)]
        self.F = None
        if not simple:
            n = 520
            rg = np.random.default_rng(4)
            a, th = rg.uniform(0, 6.28, n), rg.uniform(-.1, 1.5, n)
            self.fp = np.column_stack([-.02 + .243 * np.cos(a) * np.cos(th), .143 * np.sin(a) * np.cos(th), .137 + .113 * np.sin(th) + .092 * np.cos(a) * np.cos(th)])
            self.fr = .0022 + .0040 * rg.random(n)
            self.F = W.Dots(n, (.80, .92, .78), .35, "x_fz")
            self.F.o.parent = I_ if hasattr(self.F, "o") else None
        self.T = tie(self.B, (.185, 0, .118), .62, rot=(.0, 0, PI / 2)) if bow else None
        if veil:
            leafs = [(.02, 0, .085, -.2), (-.03, .035, .080, .5), (-.03, -.035, .080, -.9)]
            for x, y_, z_, a in leafs:
                leaf(H, (x, y_, z_), .055, 2, rot=(.2, -.3, a))
            for i in range(7):
                a = -1.5 + .5 * i
                K.prim("uv_sphere", "fr", K.pbr("x_prl", (.86, .80, .58), .2, coat=1.), H, loc=(.03 + .05 * math.cos(a), .06 * math.sin(a), .072), radius=.010, segments=14, ring_count=10)
        self.set()

    def set(self, ice=0., lid=0., leap=0., look=(0, 0), sac=0., breathe=None, squash=1.):
        for m, c in ((self.sk, self.c0), (self.be, (.62, .52, .28))):
            b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
            b.inputs["Base Color"].default_value = (*lerp(c, (.34, .47, .37), .62 * ice), 1)
        for e in self.EY:
            for o in e:
                o.hide_render = ice > .5
        for o in self.WH:
            o.hide_render = ice <= .5
        for o in self.L:
            o.hide_render = lid < .08
            o.scale = (1, 1, 1)
            o.location = (0, 0, lerp(.052, 0, min(1, lid)))
        for o in self.S:
            o.scale = (max(.01, sac),) * 3
        self.H.rotation_euler = (0, look[1], look[0])
        if breathe is not None:
            self.B.scale = (1, 1 + .035 * math.sin(breathe), 1 + .05 * math.sin(breathe))
        self.E.scale = (self.s * (1 + .5 * (1 - squash)), self.s * (1 + .5 * (1 - squash)), self.s * squash)
        for q, o in self.K:
            a = [(-.17, q * .07, .11), (.0, q * .175, .13), (-.20, q * .150, .035), (-.06, q * .165, .014), (.03, q * .200, .008)]
            b_ = [(-.17, q * .07, .11), (-.32, q * .110, .03), (-.50, q * .085, -.06), (-.62, q * .080, -.12), (-.72, q * .085, -.17)]
            A.pts(o, [tuple(lerp(m_, n_, leap) for m_, n_ in zip(c, d)) for c, d in zip(a, b_)])
        if self.F:
            f = np.clip(ice * 1.5 - .5 * (self.fp[:, 0] + .25) / .5, 0, 1)
            P = self.fp
            if self.F_world:
                M_ = np.array(self.I.matrix_world)
                P = P @ M_[:3, :3].T + M_[:3, 3]
            self.F.set(P, self.fr * f * (self.s if self.F_world else 1) + 1e-6)

    F_world = False


# ---------------------------------------------------------------- leaves, trees, ground
LEAFC = [((.66, .34, .030), (.46, .17, .015)), ((.52, .15, .015), (.34, .08, .010)), ((.20, .42, .045), (.11, .29, .030)), ((.36, .20, .055), (.22, .11, .030)), ((.74, .50, .060), (.60, .33, .025))]


def leafmesh(l, seed=0, curl=.25, n=11):
    v = []
    for j in range(n):
        f = j / (n - 1)
        w_ = l * .44 * math.sin(PI * min(1, f ** .8)) ** .85 * (1 + .10 * math.sin(f * 30 + seed)) + .0005
        c = curl * l * math.sin(f * 3 + seed)
        v += [((f - .5) * 2 * l, -w_, c + .3 * w_), ((f - .5) * 2 * l, 0, c), ((f - .5) * 2 * l, w_, c + .3 * w_)]
    return v, [(3 * j + k, 3 * j + 3 + k, 3 * j + 4 + k, 3 * j + 1 + k) for j in range(n - 1) for k in (0, 1)]


def leaf(par, loc, l=.1, col=0, rot=(0, 0, 0), seed=0, curl=.25, stalk=True):
    """A birch leaf; col: 0 gold, 1 copper, 2 green, 3 dry brown, 4 yellow."""
    a, b = LEAFC[col]
    m = K.pbr("x_lf%d" % col, a, .55, coat=.25, bump=.35, bscale=26, col2=b, cscale=5, sss=.15)
    E = K.empty("lfe", loc, par)
    E.rotation_euler = rot
    v, f = leafmesh(l, seed, curl)
    K.mesh("lf", v, f, m, E)
    if stalk:
        c = curl * l * math.sin(seed)
        K.tube("lf", [(l * .9, 0, curl * l * math.sin(3 + seed)), (0, 0, curl * l * math.sin(1.5 + seed) + .002), (-l, 0, c), (-1.35 * l, 0, c + .1 * l)], l * .018, mat("x_ls", (.30, .16, .04), .7), E, [.4, .8, 1.2, 1.4])
    return E


def litter(n=170, box=((-3, 3), (-1.2, 5)), cols=(0, 1, 3, 4), seed=1, l=(.06, .13), z=.03, h=None):
    """Leaves on the ground, in one mesh for each colour."""
    q = random.Random(seed)
    for c in cols:
        V_, F_ = [], []
        for i in range(n // len(cols)):
            v, f = leafmesh(q.uniform(*l), q.uniform(0, 6), q.uniform(.1, .5), 7)
            x, y = q.uniform(*box[0]), q.uniform(*box[1])
            M_ = Matrix.Translation((x, y, z + .03 * q.random() + (h(x, y) if h else 0))) @ Matrix.Rotation(q.uniform(0, 6.3), 4, "Z") @ Matrix.Rotation(q.uniform(-.35, .35), 4, "X") @ Matrix.Rotation(q.uniform(-.35, .35), 4, "Y")
            k = len(V_)
            V_ += [tuple(M_ @ Vector(p)) for p in v]
            F_ += [tuple(a + k for a in t) for t in f]
        a, b = LEAFC[c]
        K.mesh("lt", V_, F_, K.pbr("x_lf%d" % c, a, .55, coat=.25, bump=.35, bscale=26, col2=b, cscale=5, sss=.15), None)


def _crown(kind, i):
    """Leaf cloud mesh, shared by all trees of one kind."""
    nm = "crown_%s_%d" % (kind, i)
    if nm in bpy.data.meshes:
        return bpy.data.meshes[nm]
    q = np.random.default_rng(10 * i + len(kind))
    n = 1500
    d = q.normal(0, 1, (n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    P = d * (q.random(n) ** .4)[:, None] * np.array([1, 1, .82])
    P[:, 2] += .20 * np.sin(4 * P[:, 0]) * np.cos(3 * P[:, 1])
    a, b = q.normal(0, 1, (n, 3)), q.normal(0, 1, (n, 3))
    a = a / np.linalg.norm(a, axis=1)[:, None] * (.045 + .035 * q.random(n))[:, None]
    b = np.cross(a, b)
    b = b / np.linalg.norm(b, axis=1)[:, None] * .038
    v = np.stack([P - a, P + b, P + a, P - b], 1).reshape(-1, 3)
    c, e = {"gold": LEAFC[(0, 4, 1)[i % 3]], "green": (((.17, .38, .040), (.30, .50, .06)), ((.10, .30, .04), (.20, .42, .05)), ((.26, .44, .05), (.38, .54, .08)))[i % 3], "snow": ((.70, .74, .60), (.60, .68, .56))}[kind]
    o = K.mesh("cr", v, [(4 * j, 4 * j + 1, 4 * j + 2, 4 * j + 3) for j in range(n)], K.pbr("x_cr_%s%d" % (kind, i % 3), c, .6, col2=e, cscale=1.4, sss=.2), None, smooth=False)
    me = o.data
    bpy.data.objects.remove(o)
    me.name = nm
    return me


def birch(loc, h=5., kind="gold", seed=0, crown=1.):
    """A white-gold trunk with dark eyes; crowns as clouds of leaves; kind "bare" has only branches."""
    q = random.Random(seed)
    x, y, z = loc
    m = K.pbr("x_bir", (.66, .60, .44), .7, bump=.7, bscale=5, col2=(.40, .33, .21), cscale=2.5)
    l = q.uniform(-.35, .35)
    P = [(x, y, z - .15), (x + l * .25, y, z + h * .35), (x + l * .7, y + .1, z + h * .7), (x + l, y, z + h)]
    r = .030 * h * q.uniform(.8, 1.1)
    K.tube("bi", P, r, m, None, [1.35, 1, .7, .25])
    dk = mat("x_bdk", (.045, .032, .020), .9)
    for i in range(7):
        f = q.uniform(.04, .75)
        a = q.uniform(PI * 1.1, PI * 1.9)
        rr = r * lerp(1.25, .68, f)
        cx = x + l * f ** 1.3
        K.prim("uv_sphere", "bi", dk, None, loc=(cx + rr * .93 * math.cos(a), y + .1 * seg(f, .35, .7) + rr * .93 * math.sin(a), z + h * f), rot=(0, 0, a), scale=(.012, rr * .55, .018), segments=12, ring_count=8)
    for i in range(6):
        f, a, d = q.uniform(.42, .95), q.uniform(0, 6.28), h * q.uniform(.12, .24)
        c = Vector((x + l * f ** 1.3, y + .1 * seg(f, .35, .7), z + h * f))
        t = c + Vector((d * math.cos(a), d * math.sin(a), d * .75))
        K.tube("bi", [c, c.lerp(t, .5) + Vector((0, 0, -.05 * d)), t], r * .30, m if kind != "bare" else dk, None, [1.2, .8, .2])
        if kind != "bare" and crown:
            o = bpy.data.objects.new("cr", _crown(kind, q.randint(0, 5)))
            K.link(o)
            o.location, o.rotation_euler, s = t, (0, 0, q.uniform(0, 6)), h * q.uniform(.13, .19) * crown
            o.scale = (s, s, s * .85)
    if kind != "bare" and crown:
        o = bpy.data.objects.new("cr", _crown(kind, q.randint(0, 5)))
        K.link(o)
        o.location, s = (x + l, y, z + h * .98), h * .19 * crown
        o.scale = (s, s, s)


def spruces(n=34, seed=2, y=(14, 34), w=26, snow=False, clear=0.):
    """Dark northern spruces, thin as brushes, far away. One mesh for each, 5 shapes shared."""
    q = random.Random(seed)
    m = K.pbr("x_spr", (.030, .085, .040), .9, bump=1., bscale=9, col2=(.055, .12, .05), cscale=2) if not snow else K.pbr("x_sps", (.10, .16, .11), .9, bump=1., bscale=9, col2=(.56, .62, .50), cscale=2.2)
    ME = []
    for i in range(5):
        pr = [(0, 0), (.02, .02)]
        L_ = 11
        for j in range(L_):
            f = j / L_
            r0 = .20 * (1 - f) ** .8 * q.uniform(.75, 1.2)
            pr += [(r0, .06 + .94 * f), (r0 * .45, .06 + .94 * (f + .75 / L_))]
        pr += [(0, 1.02)]
        o = V.lathe("sp", pr, m, None, n=14, wave=.03, k=5)
        ME.append(o.data)
        bpy.data.objects.remove(o)
    for i in range(n):
        x, yy = q.uniform(-w, w), q.uniform(*y)
        if abs(x) < clear:
            continue
        o = bpy.data.objects.new("sp", ME[i % 5])
        K.link(o)
        h = q.uniform(3.2, 7.5)
        o.location, o.rotation_euler, o.scale = (x, yy, -.1), (0, 0, q.uniform(0, 6)), (h * q.uniform(.7, 1.1), h * q.uniform(.7, 1.1), h)


SNOWM = lambda: K.pbr("x_sno", (.74, .78, .66), .75, bump=.35, bscale=9, col2=(.60, .68, .58), cscale=.7, sss=.25)


def wood(season="snow", look=None, k=1., seed=1, trees=13, clear=1.5, near=2.6, amp=.10, leaves=170, spr=36, far=11.):
    """The wood of the wedding. season: "gold" autumn, "snow" winter, "bare" dark late autumn with frost, "green" spring. Returns the height function of the ground."""
    air(look or {"gold": "gold", "snow": "wmorn", "bare": "dusk2", "green": "spring"}[season], k)
    g = {"gold": mat("x_gg", (.17, .105, .040), .95, bump=1., bscale=8, col2=(.10, .085, .030), cscale=1.5), "snow": SNOWM(), "bare": mat("x_gb", (.095, .075, .045), .95, bump=1., bscale=8, col2=(.24, .28, .21), cscale=1.2),
         "green": mat("x_gn", (.070, .135, .026), .95, bump=1.3, bscale=18, col2=(.13, .15, .036), cscale=1.6)}[season]
    h = A.ground((70, 60), 18, amp, seed, g, 170)
    q = random.Random(seed)
    for i in range(trees):
        for _ in range(40):
            x, y = q.uniform(-8, 8), q.uniform(near, far)
            if abs(x) > clear + .16 * (y - near):
                break
        birch((x, y, h(x, y)), q.uniform(3.8, 6.2), {"gold": "gold", "snow": "bare" if i % 3 else "snow", "bare": "bare", "green": "green"}[season], seed * 20 + i)
    spruces(spr, seed + 3, snow=season == "snow")
    if leaves:
        litter(leaves, seed=seed, cols={"gold": (0, 1, 4), "snow": (1, 3), "bare": (1, 3), "green": (3, 2)}[season], h=h, z=.02) if season != "snow" else litter(26, seed=seed, cols=(1, 3), h=h, z=.02)
    return h


class Fall:
    """Snow (kind "snow") or rain that falls for ever in a box. call(t, k=1, wind=0)."""

    def __init__(self, n=500, box=((-4, 4), (-1.5, 6), 4.), kind="snow", seed=3, col=None):
        self.b, self.r, self.kind = box, np.random.default_rng(seed).random((n, 5)), kind
        if kind == "snow":
            self.D = W.Dots(n, col or (.86, .92, .78), .28, "x_fs")
        else:
            m = K.pbr("x_ra", col or (.66, .74, .58), .1, emit=(.55, .70, .50), es=.25, alpha=.5)
            self.n = n
            self.O = K.mesh("ra", np.zeros((n * 4, 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], m, None, smooth=False)

    def __call__(self, t, k=1., wind=0.):
        (x0, x1), (y0, y1), H = self.b
        r = self.r
        if self.kind == "snow":
            f = (r[:, 2] + t * (.10 + .07 * r[:, 3])) % 1
            x = x0 + (x1 - x0) * ((r[:, 0] + wind * .12 * f) % 1) + .14 * np.sin(5 * f + 9 * r[:, 3])
            self.D.set(np.column_stack([x, y0 + (y1 - y0) * r[:, 1] + .1 * np.cos(4 * f + 7 * r[:, 4]), H * (1 - f)]), (.005 + .011 * r[:, 3] ** 2) * (r[:, 4] < k) + 1e-6)
        else:
            f = (r[:, 2] + t * (1.5 + .5 * r[:, 3])) % 1
            x, y, z = x0 + (x1 - x0) * r[:, 0] + wind * f, y0 + (y1 - y0) * r[:, 1], H * (1 - f)
            l, w_ = (.10 + .10 * r[:, 3]) * (r[:, 4] < k), .0026
            v = np.empty((self.n, 4, 3))
            v[:, 0], v[:, 1] = np.column_stack([x - w_, y, z]), np.column_stack([x + w_, y, z])
            v[:, 2], v[:, 3] = np.column_stack([x + w_ - wind * l / H, y, z + l]), np.column_stack([x - w_ - wind * l / H, y, z + l])
            self.O.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
            self.O.data.update()


# ---------------------------------------------------------------- the wedding things
def cake(loc=(0, 0, 0), s=1., par=None, frost=0.):
    """Three tiers of cream with caramel drops, acorns and a sugar leaf on top; frost: ice needles on it."""
    E = K.empty("cke", loc, par)
    E.scale = (s,) * 3
    cr, ca = K.pbr("x_ckc", (.80, .70, .46), .5, coat=.4, bump=.12, bscale=20, sss=.3), K.pbr("x_cka", (.40, .155, .020), .2, coat=1.)
    K.prim("cylinder", "ck", BRASS(), E, loc=(0, 0, .010), radius=.27, depth=.02, vertices=80, bevel=.006)
    z = .02
    for i, (r, h) in enumerate(((.22, .13), (.155, .11), (.095, .09))):
        V.lathe("ck", [(0, z), (r, z), (r + .004, z + .02), (r, z + h - .02), (r - .018, z + h), (0, z + h)], cr, E, n=80)
        V.lathe("ck", [(0, z + h + .012), (r - .02, z + h + .012), (r + .006, z + h - .004), (r + .008, z + h - .022), (r, z + h - .03)], ca, E, n=90, wave=.0)
        for j in range(int(r * 60)):
            a = 6.283 * j / int(r * 60)
            l = .022 + .022 * ((j * 7) % 5) / 4
            K.prim("uv_sphere", "ck", ca, E, loc=((r + .003) * math.cos(a), (r + .003) * math.sin(a), z + h - .025 - l * .5), scale=(.009, .009, l), segments=14, ring_count=10)
        for j in range(int(r * 45)):
            a = 6.283 * (j + .5) / int(r * 45)
            K.prim("uv_sphere", "ck", cr, E, loc=((r + .008) * math.cos(a), (r + .008) * math.sin(a), z + .012), radius=.014, segments=16, ring_count=10)
        z += h
    leaf(E, (0, 0, z + .06), .055, 0, rot=(PI / 2, -1.2, 0))
    leaf(E, (.03, .0, z + .045), .040, 1, rot=(PI / 2, -.5, 0))
    if frost:
        q = random.Random(3)
        ic = ICE()
        for i in range(60):
            a, r = q.uniform(0, 6.28), q.choice((.21, .15, .09))
            K.prim("cone", "ck", ic, E, loc=(r * math.cos(a), r * math.sin(a), {.21: .15, .15: .26, .09: .35}[r] + .01), rot=(q.uniform(-.6, .6), q.uniform(-.6, .6), 0), radius1=.006, radius2=.0008, depth=q.uniform(.03, .07), vertices=6)
    return E


ICE = lambda: K.pbr("x_ice", (.52, .78, .66), .06, coat=1., bump=.2, bscale=6, alpha=.62, sss=.2, emit=(.2, .5, .4), es=.05)


class Lanterns:
    """Paper lanterns on a string from a to b. set(t, on=0..1)."""

    def __init__(self, a, b, n=6, sag=.5, r=.11, seed=1, watt=9):
        a, b = Vector(a), Vector(b)
        self.P = []
        q = random.Random(seed)
        pts = [a.lerp(b, f) - Vector((0, 0, sag * 4 * f * (1 - f))) for f in np.linspace(0, 1, 25)]
        K.tube("ln", pts, .006, mat("x_str", (.10, .07, .03), .8), None)
        cs = ((.92, .40, .045), (.86, .22, .018), (.82, .58, .07), (.22, .50, .06))
        for i in range(n):
            f = (i + .5) / n
            p = a.lerp(b, f) - Vector((0, 0, sag * 4 * f * (1 - f)))
            E = K.empty("lne", p)
            c = cs[i % 4]
            m = K.pbr("x_ln%d_%d_%d" % (seed, i, len(bpy.data.materials)), tuple(.35 * v for v in c), .7, emit=c, es=1.)
            rr = r * q.uniform(.85, 1.2)
            V.lathe("ln", [(.25 * rr, -.04 - 2.1 * rr)] + [(rr * (.98 + .035 * (-1) ** j) * math.sin(PI * (.10 + .80 * j / 15)), -.04 - rr * (1.05 - 1.0 * math.cos(PI * (.10 + .80 * j / 15)))) for j in range(15, -1, -1)] + [(.25 * rr, -.04)], m, E, n=36)
            for z in (-.035, -.045 - 2.05 * rr):
                K.prim("cylinder", "ln", BRASS(), E, loc=(0, 0, z), radius=.32 * rr, depth=.018, vertices=30)
            K.tube("ln", [(0, 0, 0), (0, 0, -.03)], .004, BRASS(), E)
            K.tube("ln", [(0, 0, -.06 - 2.05 * rr), (0, 0, -.13 - 2.05 * rr)], .006, m, E, [.5, 1.5])
            L_ = K.light("POINT", (0, 0, -1.1 * rr - .04), watt, tuple(lerp(v, 1, .15) for v in c), rr * .9, None, E) if watt else None
            self.P.append((E, m, L_, watt, q.uniform(0, 6)))

    def set(self, t, on=1., wind=1.):
        for i, (E, m, L_, w, p) in enumerate(self.P):
            k = max(0, min(1, on * len(self.P) - i))
            E.rotation_euler = (.10 * wind * math.sin(t * 1.3 + p), .14 * wind * math.sin(t * 1.1 + 2 * p), 0)
            next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = .80 * k * (1 + .06 * math.sin(t * 7 + p))
            if L_:
                L_.data.energy = w * k * (1 + .08 * math.sin(t * 7 + p))


def scroll(par=None, s=1., n=9, done=0, l=.62):
    """The list of the wedding planner: a long paper with drawn lines and small boxes; done = how many boxes are ticked (returns E, ticks)."""
    E = K.empty("scr", (0, 0, 0), par)
    E.scale = (s,) * 3
    pp, ink = K.pbr("x_pap", (.76, .66, .42), .85, bump=.2, bscale=20, sss=.15), INK()
    f = np.linspace(0, 1, 30)
    v = []
    for a in f:
        z, y = -l * a, .02 * math.sin(a * 7) + .05 * max(0, a - .85) / .15
        v += [(-.15, y, z), (.15, y, z)]
    K.mesh("sc", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], pp, E)
    for z in (0, -l):
        K.prim("cylinder", "sc", WALN(), E, loc=(0, .02 if z else 0, z), rot=(0, PI / 2, 0), radius=.016, depth=.36, vertices=24)
        for q in (-1, 1):
            K.prim("uv_sphere", "sc", BRASS(), E, loc=(q * .19, .02 if z else 0, z), radius=.022, segments=18, ring_count=12)
    T_ = []
    for i in range(n):
        a = .10 + .80 * i / (n - 1)
        z, y = -l * a, .02 * math.sin(a * 7) - .004
        K.tube("sc", [(.12, y, z - .013), (.12, y, z + .013), (.094, y, z + .013), (.094, y, z - .013), (.12, y, z - .013)], .0016, ink, E)
        w_ = .13 + .07 * ((i * 5) % 7) / 6
        K.tube("sc", [(.075 - w_ * u, y, z + .004 * math.sin(u * 40 + i)) for u in np.linspace(0, 1, 26)], .0020, ink, E)
        k = K.tube("sc", [(.118, y - .002, z + .002), (.108, y - .002, z - .010), (.088, y - .002, z + .022)], .0034, K.pbr("x_tck", (.06, .30, .05), .5), E)
        k.data.bevel_factor_end = 1 if i < done else 0
        T_.append(k)
    return E, T_


def candlelamp(loc=(0, 0, 0), par=None, s=1., watt=24):
    """A small storm lantern with a candle, brass and glass."""
    E = K.empty("cl", loc, par)
    E.scale = (s,) * 3
    for z in (.012, .235):
        K.prim("cylinder", "cl", BRASS(), E, loc=(0, 0, z), radius=.075, depth=.024, vertices=40, bevel=.004)
    K.prim("cone", "cl", BRASS(), E, loc=(0, 0, .27), radius1=.07, radius2=.022, depth=.05, vertices=40)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.tube("cl", [(.066 * math.cos(a), .066 * math.sin(a), .02), (.066 * math.cos(a), .066 * math.sin(a), .23)], .004, BRASS(), E)
    K.prim("cylinder", "cl", K.pbr("x_gla", (.9, .95, .8), .03, coat=1., alpha=.10), E, loc=(0, 0, .124), radius=.062, depth=.20, vertices=40)
    K.prim("cylinder", "cl", CREAM(), E, loc=(0, 0, .06), radius=.022, depth=.075, vertices=24)
    fl = K.prim("uv_sphere", "cl", K.pbr("x_flm", (1, .6, .14), .4, emit=(1, .55, .10), es=5.), E, loc=(0, 0, .125), scale=(.011, .011, .028), segments=16, ring_count=12)
    K.tube("cl", [(-.05, 0, .285), (-.045, 0, .35), (0, 0, .375), (.045, 0, .35), (.05, 0, .285)], .004, BRASS(), E)
    L_ = K.light("POINT", (0, 0, .13), watt, (1, .66, .28), .03, None, E)
    for o in E.children:      # its own frame throws no shadow: the light reaches the ground
        o.visible_shadow = False
    return E, L_, fl


# ---------------------------------------------------------------- inside: the city of cells
def thin(*O):
    """Clear skins that cost little: no shadow, no part in soft light, the far side is not shaded at all."""
    for o in O:
        o.visible_shadow = o.visible_diffuse = False
        for m in o.data.materials:
            N, L_ = m.node_tree.nodes, m.node_tree.links.new
            if "thin" in N:
                continue
            ou = next(n for n in N if n.type == "OUTPUT_MATERIAL")
            g, tr, mx = N.new("ShaderNodeNewGeometry"), N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeMixShader")
            mx.name = "thin"
            s = ou.inputs[0].links[0].from_socket
            L_(g.outputs["Backfacing"], mx.inputs[0])
            L_(s, mx.inputs[1])
            L_(tr.outputs[0], mx.inputs[2])
            L_(mx.outputs[0], ou.inputs[0])


class City:
    """Round houses, each a clear bubble with a lamp (its nucleus) on a low plinth. set(t, lit=0..1 how far the lamps reach, ice=0..1 of the streets, syrup=0..1 colour of the bubbles)."""

    def __init__(self, n=(9, 9), gap=1.75, seed=1, street=1.15, y0=1.6, floor=True):
        q = random.Random(seed)
        self.C = []
        P = [(x + .3 * q.uniform(-1, 1) + (gap / 2 if j % 2 else 0), y0 + gap * .9 * j + .25 * q.uniform(-1, 1)) for j in range(n[1]) for x in [gap * (i - (n[0] - 1) / 2) for i in range(n[0])]]
        self.P = P = [p for p in P if abs(p[0]) > street or p[1] > y0 + gap * .9 * (n[1] - 1.5)]
        self.sh = K.pbr("x_cel", (.60, .78, .52), .05, coat=1., alpha=.16, emit=(.4, .8, .4), es=.05)
        self.sy = K.pbr("x_syr", (.72, .27, .016), .10, coat=1., alpha=.50, emit=(1, .30, .012), es=.16)
        ring = K.pbr("x_crg", (.30, .52, .32), .3, coat=.8)
        dr = mat("x_cdr", (.11, .20, .13), .5, coat=.5)
        for i, (x, y) in enumerate(P):
            r = q.uniform(.52, .72)
            E = K.empty("ce", (x, y, r * .80))
            o_ = K.prim("uv_sphere", "ce", self.sh, E, scale=(r, r, r * .92), segments=56, ring_count=36)
            s = K.prim("uv_sphere", "ce", self.sy, E, scale=(r * .94, r * .94, r * .86), segments=48, ring_count=30)
            thin(o_, s)
            m = K.pbr("x_nu%d" % i, (.45, .12, .016), .4, coat=.6, emit=(1, .27, .02), es=.02)
            K.prim("uv_sphere", "ce", m, E, loc=(0, .05, .04), radius=r * .30, segments=34, ring_count=22)
            K.prim("torus", "ce", ring, E, loc=(0, 0, -r * .66), major_radius=r * .70, minor_radius=.06, major_segments=50)
            a = -PI / 2 + (.5 if x > 0 else -.5) * -1
            d = K.empty("cd", (r * .97 * math.cos(a), r * .97 * math.sin(a), -r * .34), E)
            d.rotation_euler.z = a + PI / 2
            K.prim("cylinder", "ce", dr, d, rot=(PI / 2, 0, 0), radius=r * .26, depth=.05, vertices=40, bevel=.01)
            K.prim("torus", "ce", BRASS(), d, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=r * .26, minor_radius=.018, major_segments=40)
            K.prim("uv_sphere", "ce", BRASS(), d, loc=(r * .15, -.045, 0), radius=.022, segments=14, ring_count=10)
            for k in range(3):
                b = q.uniform(0, 6.28)
                K.prim("uv_sphere", "ce", mat("x_org%d" % (k % 2), ((.16, .36, .12), (.52, .30, .08))[k % 2], .5, coat=.6), E, loc=(r * .55 * math.cos(b), r * .55 * math.sin(b), q.uniform(-.25, .15)), scale=(r * .16, r * .08, r * .08), rot=(0, 0, b), segments=20, ring_count=12)
            self.C.append((E, m, s, r, q.uniform(0, 6), math.hypot(x, y)))
        if floor:
            self.h = A.ground((50, 46), 14, .05, seed, K.pbr("x_cfl", (.060, .115, .080), .25, coat=.7, bump=.3, bscale=4, col2=(.10, .15, .085), cscale=1.2), 120)
        self.I, self.ic = [], ICE()
        for i in range(150):
            for _ in range(20):
                x, y = q.uniform(-7, 7), q.uniform(.6, 14)
                if min(math.hypot(x - a, y - b) for a, b in P) > .74:
                    break
            e = K.empty("ii", (x, y, 0))
            e.rotation_euler = (q.uniform(-.3, .3), q.uniform(-.3, .3), q.uniform(0, 6))
            for j in range(q.randint(2, 4)):
                a, l = 2.1 * j + q.uniform(0, 1), q.uniform(.16, .46)
                K.prim("cone", "ii", self.ic, e, loc=(.05 * math.cos(a), .05 * math.sin(a), l * .42), rot=(.45 * math.sin(a), .45 * math.cos(a), 0), radius1=.055, radius2=.003, depth=l, vertices=6)
            self.I.append((e, math.hypot(x, y - 1), q.uniform(.7, 1.3)))

    def set(self, t, lit=1., ice=0., syrup=0., es=1.3, front=16.):
        for E, m, s, r, p, d in self.C:
            k = seg(lit * (front + 3) - d, 0, 3)
            next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = .02 + .30 * es * k * (1 + .08 * math.sin(t * 2 + p))
            f = seg(syrup * (front + 3) - d, 0, 3)
            s.scale = (r * .94 * max(.02, f ** .5),) * 2 + (r * .86 * max(.02, f),)
            s.location.z = -r * .80 * (1 - f) * .9
            s.hide_render = f < .02
            E.scale = (1 + .012 * math.sin(t * 1.4 + p),) * 3
        for e, d, k in self.I:
            f = ease(seg(ice * (front + 4) - d, 0, 4)) * k
            e.scale = (max(.001, f),) * 3


def inside(k=1., warm=1.):
    """Air of the inside: deep green to amber."""
    K.world((.020, .050, .034), .9 * k)
    Q_ = [(0, (.03, .07, .04)), (.30, (.16, .20, .08)), (.40, (.10, .20, .10)), (.62, (.03, .11, .075)), (1, (.008, .040, .032))]
    import hotel as H_
    H_.gradient((0, 60, -20), (230, 90), Q_, .9 * k)
    K.light("AREA", (-3, -2, 6), 420 * k, (1, .78, .46), 3., (0, 3, .5)).visible_glossy = False
    K.light("AREA", (5, 1, 5), 260 * k, (.40, 1, .72), 3., (0, 4, .5)).visible_glossy = False


class Drop:
    """A small worker of the inside: a drop of amber syrup on two boots, cap, big mouth. E faces -y; set(t, talk=0..1, look=(x, z), L=, R=(x, y, z) hands, bob=0..1, walk=phase)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., cap=True, col=(.72, .31, .025), arms=True):
        E = self.E = K.empty("dr", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.z0, self.s = loc[2], s
        am = K.pbr("x_dro%d" % int(col[0] * 100), col, .25, coat=1., sss=.10, emit=(1, .32, .015), es=.04)
        V.lathe("dr", [(0, .16), (.16, .18), (.255, .32), (.27, .50), (.22, .68), (.11, .80), (0, .84)], am, E, n=48)
        self.B, self.P = [], []
        for q in (-1, 1):
            b = K.empty("drb", (q * .10, .0, 0), E)
            K.prim("uv_sphere", "dr", INK(), b, loc=(0, .0 - .03, .055), scale=(.075, .11, .06), segments=24, ring_count=14)
            K.tube("dr", [(0, 0, .08), (0, 0, .26)], .025, INK(), b)
            self.B.append(b)
            K.prim("uv_sphere", "dr", CREAM(), E, loc=(q * .085, -.205, .58), scale=(.062, .035, .072), segments=26, ring_count=18)
            self.P.append((q, K.prim("uv_sphere", "dr", INK(), E, loc=(q * .080, -.240, .575), scale=(.024, .012, .030), segments=16, ring_count=10)))
        self.M = K.prim("uv_sphere", "dr", mat("x_drm", (.16, .03, .012), .5), E, loc=(0, -.240, .41), scale=(.08, .04, .03), segments=26, ring_count=16)
        if cap:
            K.prim("cylinder", "dr", RUST(), E, loc=(0, 0, .82), radius=.13, depth=.07, vertices=40, bevel=.015)
            K.prim("uv_sphere", "dr", BRASS(), E, loc=(0, -.13, .83), radius=.026, segments=16, ring_count=10)
        self.A = [K.tube("dr", [(0, 0, 0)] * 3, .030, am, E) for _ in range(2)] if arms else []
        self.set(0)

    def set(self, t, talk=0., look=(0, 0), L=(.34, -.06, .34), R=(-.34, -.06, .34), bob=0., walk=None):
        self.M.scale = (.075 + .02 * talk, .04, .012 + .075 * talk)
        for q, p in self.P:
            p.location = (q * .080 + .030 * look[0], -.240, .575 + .032 * look[1])
        for i, b in enumerate(self.B):
            s = math.sin(walk + PI * i) if walk is not None else 0
            b.location = (b.location.x, .10 * s, .06 * max(0, math.cos((walk or 0) + PI * i)) if walk is not None else 0)
        self.E.location.z = self.z0 + self.s * (.05 * bob * abs(math.sin(t * 7)) + (.02 * abs(math.sin(walk)) if walk is not None else 0))
        for o, h, q in zip(self.A, (L, R), (1, -1)):
            a, c = Vector((q * .245, -.02, .50)), Vector(h)
            m = (a + c) / 2 + Vector((q * .07, 0, -.05))
            A.pts(o, [tuple(a), tuple(m), tuple(c)])


def cube(par=None, s=.09, loc=(0, 0, 0), rot=(0, 0, 0), m=None):
    """A cube of sugar."""
    m = m or K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    return K.prim("cube", "sug", m, par, loc=loc, rot=rot, scale=(s / 2,) * 3, size=2, bevel=s * .10)


def star(par=None, r=.16, seed=1, n=26, loc=(0, 0, 0)):
    """The summer store: beads of sugar in a round, branched cluster (glycogen)."""
    E = K.empty("gly", loc, par)
    q = random.Random(seed)
    m = [K.pbr("x_gl%d" % i, c, .25, coat=1., emit=c, es=.10) for i, c in enumerate(((.80, .46, .07), (.62, .28, .03), (.86, .66, .22)))]
    K.prim("uv_sphere", "gly", mat("x_glc", (.05, .20, .12), .4, coat=.6), E, radius=r * .30, segments=20, ring_count=14)
    for i in range(n):
        a, b = i * 2.39996, math.asin(max(-1, min(1, 1 - 2 * (i + .5) / n)))
        d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
        for j in range(3):
            K.prim("uv_sphere", "gly", m[(i + j) % 3], E, loc=tuple(d * r * (.42 + .24 * j) + Vector((q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1))) * r * .05), radius=r * .125, segments=14, ring_count=9)
    return E


def pond(c=(0, 2.9), rx=2.4, ry=1.6, z=.11, col=(.03, .16, .12), seed=1, n=46, reeds=70, front=True):
    """A round pond: water with a soft ring of moss cushions, stones and reeds."""
    q = random.Random(seed)
    w = K.prim("cylinder", "wtr", K.pbr("wtr", col, .03, coat=1., bump=.06, bscale=5), None, loc=(c[0], c[1], z - .004), scale=(rx, ry, 1), radius=1, depth=.008, vertices=120)
    ms = [mat("ms_%d" % i, a, .95, bump=1.6, bscale=26, col2=b, cscale=4) for i, (a, b) in enumerate((((.13, .19, .035), (.26, .24, .05)), ((.33, .20, .045), (.20, .20, .04))))]
    st = mat("ms_s", (.22, .20, .13), .7, bump=.8, bscale=6, col2=(.13, .14, .08), cscale=2)
    for i in range(n):
        a, k = 2 * PI * i / n + q.uniform(-.05, .05), q.uniform(.98, 1.06)
        K.prim("uv_sphere", "ms", st if i % 6 == 3 else ms[i % 2], None, loc=(c[0] + rx * k * math.cos(a), c[1] + ry * k * math.sin(a), z - .03), scale=(q.uniform(.16, .28), q.uniform(.14, .22), q.uniform(.06, .11)), segments=26, ring_count=16)
    g = mat("ms_r", (.42, .34, .09), .7, col2=(.24, .28, .06), cscale=2)
    for i in range(reeds):
        a, k = q.uniform(.15, PI - .15), q.uniform(1.0, 1.2)
        x, y, l, d = c[0] + rx * k * math.cos(a), c[1] + ry * k * math.sin(a), q.uniform(.4, 1.0), q.uniform(-.25, .25)
        K.tube("rd", [(x, y, z - .05), (x + .3 * d, y, z + l * .6), (x + d, y - .05, z + l)], .008, g, None, [1, .7, .15])
    return w


def pump(t, B):
    """The shape of the last beat of the list B at time t: 0 quiet, 1 full squeeze."""
    k = [b for b in B if b <= t]
    if not k:
        return 0.
    d = t - k[-1]
    return math.exp(-7 * d) * min(1, d * 14) * 2.1 if d < 1.2 else 0.


class Heart:
    """The heart of the frog: one round chamber below, two above, a thick vessel in front. set(beat, ice, glow): beat 0..1 squeezes it, ice 0..1 whitens it from below and grows needles."""

    def __init__(self, loc=(0, 0, 0), s=1., n=110, needles=140, pipes=True, rot=0.):
        E = self.E = K.empty("hrt", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        self.s = s
        m = 60
        a, b = np.meshgrid(np.linspace(0, 2 * PI, n, endpoint=False), np.linspace(.001, PI - .001, m), indexing="ij")
        d = self.d = np.stack([np.cos(a) * np.sin(b), np.sin(a) * np.sin(b), np.cos(b)], -1)
        r = 1. + .05 * np.array([[K.fbm(*(d[i, j] * 2.4), 4) for j in range(m)] for i in range(n)]) + .018 * np.sin(9 * a + 5 * b) * np.sin(b)
        P = d * r[..., None]
        P[..., 0] *= .86 * (1 - .30 * np.clip(-P[..., 2], 0, 1))
        P[..., 1] *= .74 * (1 - .22 * np.clip(-P[..., 2], 0, 1))
        P[..., 2] = np.where(P[..., 2] < 0, P[..., 2] * 1.28, P[..., 2] * .72)
        self.P = P
        f = [(i * m + j, i * m + j + 1, ((i + 1) % n) * m + j + 1, ((i + 1) % n) * m + j) for i in range(n) for j in range(m - 1)]
        k = len(bpy.data.materials)
        self.m = K.pbr("x_hv%d" % k, (.27, .034, .009), .30, coat=.9, bump=.5, bscale=4, sss=.12, emit=(1, .20, .02), es=.03)
        self.a = K.pbr("x_ha%d" % k, (.36, .080, .016), .30, coat=.9, bump=.4, bscale=5, sss=.12, emit=(1, .30, .03), es=.03)
        self.O = K.mesh("hrt", np.zeros((n * m, 3)), f, self.m, E)
        self.AT = [K.prim("uv_sphere", "hrt", self.a, E, loc=(q * .46, .10, .80), rot=(0, q * .35, 0), scale=(.50, .46, .42), segments=56, ring_count=36) for q in (-1, 1)]
        ve = K.pbr("x_hp%d" % k, (.48, .15, .030), .35, coat=.8, bump=.3, bscale=6, sss=.1)
        K.tube("hrt", [(.10, -.50, .35), (.06, -.62, .75), (.0, -.45, 1.15), (0, -.25, 1.45)], .19, ve, E, [.8, 1.1, 1, .9])
        if pipes:
            for q in (-1, 1):
                K.tube("hrt", [(0, -.28, 1.40), (q * .30, -.20, 1.72), (q * .95, .0, 1.78), (q * 1.6, .3, 1.5), (q * 2.1, .5, .9)], .115, ve, E, [1.1, 1, .9, .8, .7])
                K.tube("hrt", [(q * .60, .30, 1.1), (q * .9, .6, 1.4), (q * 1.4, 1.0, 1.35)], .12, mat("x_hv2", (.16, .20, .11), .4, coat=.7), E)
        for i in range(5):
            x = -.5 + .25 * i
            pts_ = []
            for f_ in np.linspace(0, 1, 9):
                z = lerp(.45, -.95, f_)
                xx = x * (1 - .55 * f_) + .06 * math.sin(6 * f_ + i)
                y = -.74 * math.sqrt(max(.02, 1 - (xx / .86) ** 2)) * math.sqrt(max(.03, 1 - (z / (1.28 if z < 0 else .72)) ** 2)) * (1 - .22 * max(0, -z / 1.28)) - .015
                pts_.append((xx, y, z))
            K.tube("hrt", pts_, .022, ve, E, [1.3, 1.2, 1.1, 1, .9, .8, .6, .5, .3])
        q = random.Random(2)
        ic = ICE()
        self.N = []
        for i in range(needles):
            i0, j0 = q.randrange(n), q.randrange(6, m - 3)
            p, nn = Vector(P[i0, j0]), Vector(d[i0, j0])
            if nn.y > .45:
                continue
            e = K.empty("hn", p * .985, E)
            e.rotation_euler = (nn + Vector((q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(-.2, .6)))).to_track_quat("Z", "Y").to_euler()
            l = q.uniform(.07, .26)
            K.prim("cone", "hn", ic, e, loc=(0, 0, l * .45), radius1=.022, radius2=.002, depth=l, vertices=5)
            self.N.append((e, (p.z + 1.28) / 2.0, q.uniform(.8, 1.2)))
        self.L = K.light("POINT", (0, -1.15, .05), 0, (1, .36, .08), .35, None, E)
        self.L.visible_glossy = False
        self.set()

    def set(self, beat=0., ice=0., glow=None):
        b = max(0, beat)
        P = self.P * (1 - .10 * b)
        tw = .22 * b * (P[..., 2] + .3)
        x, y = P[..., 0] * np.cos(tw) - P[..., 1] * np.sin(tw), P[..., 0] * np.sin(tw) + P[..., 1] * np.cos(tw)
        self.O.data.vertices.foreach_set("co", np.stack([x, y, P[..., 2] * (1 + .03 * b)], -1).astype(np.float32).ravel())
        self.O.data.update()
        for o in self.AT:
            k = 1 + .10 * b
            o.scale = (.50 * k, .46 * k, .42 * k)
        for m, c in ((self.m, (.27, .034, .009)), (self.a, (.36, .080, .016))):
            n = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs
            n["Base Color"].default_value = (*lerp(np.array(c), np.array((.44, .50, .38)), .72 * ice ** 2), 1)
            n["Emission Strength"].default_value = .03 + .30 * b if glow is None else .6 * glow
        self.L.data.energy = 60 * self.s ** 2 * b
        for e, z, k in self.N:
            f = ease(seg(ice * 1.35 - z, 0, .25)) * k
            e.scale = (max(.001, f),) * 3


class Aurora:
    """Green curtains of light over the wood. set(t, k)."""

    def __init__(self, n=3, y=26., z=6., w=44., h=9., seed=1):
        self.C = []
        for i in range(n):
            m = bpy.data.materials.new("x_aur%d" % i)
            m.use_nodes = True
            N, L_ = m.node_tree.nodes, m.node_tree.links.new
            N.clear()
            tc, sx, cr, em, tr, mx, ou = (N.new(q) for q in ("ShaderNodeUVMap", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB", "ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial"))
            L_(tc.outputs[0], sx.inputs[0])
            L_(sx.outputs[1], cr.inputs[0])
            e = cr.color_ramp
            e.elements[0].position, e.elements[0].color = 0, (0, 0, 0, 1)
            e.elements[1].position, e.elements[1].color = 1, (0, 0, 0, 1)
            for p, v in ((.06, .75), (.22, .50), (.55, .16)):
                e.elements.new(p).color = (v, v, v, 1)
            ns = N.new("ShaderNodeTexNoise")
            ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 26., 3
            mp = N.new("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = (1, .02, 1)
            L_(tc.outputs[0], mp.inputs[0])
            L_(mp.outputs[0], ns.inputs[0])
            mu, m2 = N.new("ShaderNodeMath"), N.new("ShaderNodeMath")
            mu.operation = m2.operation = "MULTIPLY"
            L_(cr.outputs[0], mu.inputs[0])
            L_(ns.outputs[0], mu.inputs[1])
            L_(mu.outputs[0], m2.inputs[0])
            em.inputs[0].default_value = ((.10, .85, .34, 1), (.22, .90, .26, 1), (.06, .70, .42, 1))[i % 3]
            em.inputs[1].default_value = 1.0
            L_(m2.outputs[0], mx.inputs[0])
            L_(tr.outputs[0], mx.inputs[1])
            L_(em.outputs[0], mx.inputs[2])
            L_(mx.outputs[0], ou.inputs[0])
            nx = 120
            me = bpy.data.meshes.new("aur")
            me.from_pydata([(0, 0, 0)] * (nx * 2), [], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(nx - 1)])
            uv = me.uv_layers.new()
            for lp in me.loops:
                uv.data[lp.index].uv = ((lp.vertex_index // 2) / (nx - 1), lp.vertex_index % 2)
            me.materials.append(m)
            o = bpy.data.objects.new("aur", me)
            bpy.context.scene.collection.objects.link(o)
            o.visible_shadow = o.visible_diffuse = False
            self.C.append((o, m2, nx, y + 3.5 * i, z + 1.3 * i, seed * 3 + i * 2.1))
        self.w, self.h = w, h
        self.L = K.light("AREA", (0, 8, 14), 0, (.35, 1, .55), 9., (0, 2, 0))
        self.L.visible_glossy = False

    def set(self, t, k=1.):
        for o, m2, nx, y, z, p in self.C:
            m2.inputs[1].default_value = 1.5 * k * (1 + .12 * math.sin(t * .9 + p))
            f = np.linspace(0, 1, nx)
            x = -self.w / 2 + self.w * f
            yy = y + 2.4 * np.sin(5 * f + p + .25 * t) + 1.1 * np.sin(13 * f - .5 * t + p)
            zz = z + 1.6 * np.sin(3 * f + p + .15 * t) + .5 * np.sin(11 * f + .4 * t)
            hh = self.h * (.8 + .25 * np.sin(17 * f + .8 * t + p))
            v = np.empty((nx * 2, 3))
            v[0::2], v[1::2] = np.column_stack([x, yy, zz]), np.column_stack([x + .8, yy + .6, zz + hh])
            o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
            o.data.update()
        self.L.data.energy = 420 * k


def peaks(seed=1, y=26, h=7., w=90, snow=True):
    """Mountains at the edge of the wood."""
    m = K.pbr("x_pk", (.30, .40, .32), .8, bump=.6, bscale=.6, col2=(.52, .60, .46), cscale=.35)
    K.terrain("pk", m, (w, 26), 150, lambda a, b: h * max(0, 1 - abs(b) / 13) * (.35 + .9 * abs(K.ridge(a * .09 + seed, b * .09, seed, 5))) - .6, None).location = (0, y + 13, 0)


def berry(par=None, s=1.):
    """A strawberry with a sad face; key 0 = plump, 1 = soup. Returns (E, set(k))."""
    E = K.empty("sb", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 70, 40
    a_, b_ = np.meshgrid(np.linspace(0, 2 * PI, n, endpoint=False), np.linspace(0, 1, m), indexing="ij")
    f = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + j + 1, i * m + j + 1) for i in range(n) for j in range(m - 1)]
    rd = K.pbr("sb_r", (.56, .055, .012), .22, coat=1., sss=.12, bump=.15, bscale=12)
    O = K.mesh("sb", np.zeros((n * m, 3)), f, rd, E)
    sd = mat("sb_s", (.78, .55, .16), .5)
    SE = []
    for i in range(60):
        a, h = i * 2.399, .06 + .84 * ((i * .618) % 1)
        SE.append((K.prim("uv_sphere", "sb", sd, E, scale=(.008, .008, .013), segments=10, ring_count=6), a, h))
    LV = []
    for i in range(6):
        l = leaf(E, (0, 0, .5), .095, 2, rot=(0, .35, i * PI / 3), seed=1, stalk=False)
        LV.append(l)
    st = K.tube("sb", [(0, 0, .48), (.01, 0, .56), (.04, 0, .62)], .012, mat("sb_g", (.12, .30, .04), .6), E)
    EY = [K.prim("uv_sphere", "sb", CREAM() if j < 2 else INK(), E, scale=(.040, .018, .048) if j < 2 else (.018, .010, .022), segments=22, ring_count=14) for j in range(4)]
    MO = K.tube("sb", [(0, 0, 0)] * 5, .007, INK(), E)

    def prof(h, k):
        r = .235 * math.sin(PI * min(1, .04 + h * .92)) ** .62 * (.72 + .42 * h)
        z = .50 * h
        r2 = .50 * (1 - h) ** .5 * (1 + .0 * h) if h < .97 else .06
        return lerp(r, r2 if h > .001 else .47, k), lerp(z, .012 + .05 * h ** .7, k)

    def set_(k, t=0.):
        w = 1 + .10 * k * np.sin(5 * a_ + .7) + .06 * k * np.sin(9 * a_)
        PR = np.array([prof(h, k) for h in np.linspace(0, 1, m)])
        r, z = PR[:, 0][None, :] * w, np.repeat(PR[:, 1][None, :], n, 0)
        O.data.vertices.foreach_set("co", np.stack([r * np.cos(a_), r * np.sin(a_), z], -1).astype(np.float32).ravel())
        O.data.update()
        for o, a, h in SE:
            r1, z1 = prof(h, k)
            r1 *= 1 + .10 * k * math.sin(5 * a + .7) + .06 * k * math.sin(9 * a)
            o.location = (r1 * math.cos(a), r1 * math.sin(a), z1 + .003)
        for i, l in enumerate(LV):
            l.location = (.07 * math.cos(i * PI / 3), .07 * math.sin(i * PI / 3), lerp(.505, .075, k))
        st.location = (0, 0, lerp(0, -.43, k))
        for j, o in enumerate(EY):
            q = -1 if j % 2 else 1
            o.location = (q * .070, lerp(-.218 if j < 2 else -.236, -.26, k), lerp(.31, .055, k))
            o.rotation_euler = (lerp(0, -1.2, k), 0, 0)
        A.pts(MO, [(.045 * (i - 2) / 2, lerp(-.232, -.335, k), lerp(.225 - .016 * ((i - 2) / 2) ** 2, .035, k)) for i in range(5)])
    set_(0)
    return E, set_


class Plane:
    """A small cream and green propeller plane, nose to -y, 7 long, round windows lit amber. set(t, spin=0..1, k = lights)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("pln", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        cr = K.pbr("pl_c", (.72, .66, .46), .30, coat=.8)
        gr = K.pbr("pl_g", (.030, .20, .13), .30, coat=.8)
        B = K.empty("pb", (0, 0, 1.35), E)
        B.rotation_euler.x = PI / 2
        V.lathe("pl", [(0, 3.35), (.22, 3.28), (.46, 2.95), (.62, 2.3), (.68, 1.2), (.68, -.4), (.55, -1.8), (.30, -3.0), (.10, -3.6), (0, -3.62)], cr, B, n=80)
        V.lathe("pl", [(.632, 2.26), (.692, 1.2), (.692, -.4), (.56, -1.75)], gr, B, n=80).scale = (1.004, .20, 1)
        self.win = K.pbr("pl_w", (.9, .5, .1), .2, coat=1., emit=(1, .48, .09), es=1.)
        for q in (-1, 1):
            for i in range(6):
                K.prim("uv_sphere", "pl", self.win, E, loc=(q * .645, -1.35 + .55 * i, 1.60), scale=(.05, .13, .15), segments=26, ring_count=18)
            K.prim("uv_sphere", "pl", self.win, E, loc=(q * .22, -2.72, 1.68), rot=(.5, 0, q * .35), scale=(.20, .07, .15), segments=30, ring_count=18)
            K.prim("cube", "pl", cr, E, loc=(q * .85, 3.05, 1.48), scale=(.85, .30, .035), size=2, bevel=.03)
            e = K.empty("en", (q * 1.75, -.75, 1.72), E)
            N_ = K.empty("eb", (0, 0, 0), e)
            N_.rotation_euler.x = PI / 2
            V.lathe("pl", [(0, .75), (.10, .72), (.24, .55), (.27, 0), (.20, -.7), (0, -.95)], gr, N_, n=50)
            K.tube("pl", [(q * 1.75, -.4, 1.5), (q * 1.75, -.35, .22)], .045, STEEL(), E)
            K.prim("torus", "pl", INK(), E, loc=(q * 1.75, -.35, .20), rot=(0, PI / 2, 0), major_radius=.14, minor_radius=.06, major_segments=44)
        K.prim("cube", "pl", cr, E, loc=(0, -.35, 1.95), scale=(4.3, .62, .055), size=2, bevel=.05)
        K.mesh("pl", [(0, 2.45, 1.75), (0, 3.45, 2.95), (0, 3.85, 2.95), (0, 3.55, 1.45)], [(0, 1, 2, 3)], gr, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .07
        K.tube("pl", [(0, -2.5, 1.0), (0, -2.55, .18)], .04, STEEL(), E)
        K.prim("torus", "pl", INK(), E, loc=(0, -2.55, .16), rot=(0, PI / 2, 0), major_radius=.11, minor_radius=.05, major_segments=40)
        self.PR = []
        for q in (-1, 1):
            p = K.empty("pr", (q * 1.75, -1.52, 1.72), E)
            for a in range(3):
                b = K.empty("bl", (0, 0, 0), p)
                b.rotation_euler.y = a * 2 * PI / 3
                K.prim("cube", "pl", WALN(), b, loc=(0, 0, .36), rot=(0, 0, .5), scale=(.055, .012, .34), size=2, bevel=.01)
            K.prim("uv_sphere", "pl", BRASS(), p, scale=(.09, .13, .09), segments=26, ring_count=18)
            d = K.prim("cylinder", "pl", K.pbr("pl_d", (.6, .62, .42), .4, alpha=.07), p, rot=(PI / 2, 0, 0), radius=.70, depth=.01, vertices=60)
            d.visible_shadow = False
            self.PR.append((p, d))

    def set(self, t, spin=0., k=1.):
        for i, (p, d) in enumerate(self.PR):
            p.rotation_euler.y = i + t * (3 + 11 * spin) * (spin > 0)
            d.hide_render = spin < .3
        next(x for x in self.win.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = k


def wetfield(seed=1, amp=.0, look=0, k=1.):
    """An airfield at night: wet asphalt, rows of amber and green lamps that run into the distance, low hills, a last copper line in the sky. Returns the ground height function."""
    K.world((.018, .045, .036), .8 * k)
    H_Q = [(0, (.03, .06, .04)), (.36, (.10, .13, .05)), (.42, (.60, .27, .05)), (.47, (.22, .24, .10)), (.60, (.035, .13, .095)), (1, (.006, .034, .030))]
    import hotel as H_
    H_.gradient((0, 60, -16), (260, 84), H_Q, .9 * k)
    m = K.pbr("asf", (.028, .036, .026), .16, coat=1., bump=.35, bscale=5, col2=(.05, .055, .036), cscale=.6)
    K.mesh("asf", [(-60, -8, 0), (60, -8, 0), (60, 58, 0), (-60, 58, 0)], [(0, 1, 2, 3)], m, None, smooth=False)
    q = random.Random(seed)
    for i in range(9):
        K.prim("uv_sphere", "hil", K.pbr("hil", (.035, .075, .045), .95, emit=(.05, .12, .07), es=.35), None, loc=(-44 + 11 * i, 54, -.5), scale=(q.uniform(8, 13), 4, q.uniform(2, 5)), segments=40, ring_count=24)
    a, g, st = K.pbr("rla", (1, .5, .1), .4, emit=(1, .33, .03), es=1.5), K.pbr("rlg", (.1, .8, .4), .4, emit=(.10, 1, .40), es=2.), K.pbr("rls", (.62, .56, .36), .4, coat=.5)
    for i in range(24):
        for s in (-1, 1):
            K.prim("uv_sphere", "rl", a, None, loc=(s * 3.6, -1 + 2.2 * i, .09), radius=.055, segments=18, ring_count=12)
            K.prim("uv_sphere", "rl", g, None, loc=(s * 9.5, -1 + 3.2 * i, .09), radius=.055, segments=18, ring_count=12)
        K.prim("cube", "rl", st, None, loc=(0, .2 + 2.2 * i, .003), scale=(.09, .62, .003), size=2)
    return lambda x, y: 0.


class HeartBox:
    """The travelling box: cream sides, copper corners, a clear lid, a handle; inside, on a soft bed, a heart. Origin = centre of the bottom, .34 wide."""

    def __init__(self, s=1., par=None, heart=True):
        E = self.E = K.empty("hbx", (0, 0, 0), par)
        E.scale = (s,) * 3
        cr, co = K.pbr("hb_c", (.74, .68, .48), .35, coat=.6), COPPER()
        for x, y, a, b in ((0, -.13, .19, .014), (0, .13, .19, .014), (-.176, 0, .014, .13), (.176, 0, .014, .13)):
            K.prim("cube", "hb", cr, E, loc=(x, y, .13), scale=(a, b, .13), size=2, bevel=.01)
        K.prim("cube", "hb", cr, E, loc=(0, 0, .015), scale=(.18, .135, .015), size=2)
        K.prim("cube", "hb", mat("hb_b", (.05, .20, .13), .9, bump=.5, bscale=20), E, loc=(0, 0, .085), scale=(.165, .12, .055), size=2, bevel=.03)
        for x in (-1, 1):
            for y in (-1, 1):
                K.prim("cube", "hb", co, E, loc=(x * .178, y * .132, .13), scale=(.020, .020, .138), size=2, bevel=.008)
        li = K.prim("cube", "hb", K.pbr("hb_g", (.8, .92, .7), .03, coat=1., alpha=.10), E, loc=(0, 0, .268), scale=(.18, .134, .006), size=2)
        thin(li)
        K.tube("hb", [(-.10, 0, .27), (-.09, 0, .36), (.09, 0, .36), (.10, 0, .27)], .012, co, E)
        self.H = None
        if heart:
            h = self.H = Heart((0, .02, .175), .075, needles=0, pipes=False)
            h.E.parent = E
            h.E.rotation_euler = (-1.0, 0, 0)
        self.L = K.light("POINT", (0, -.02, .24), 0, (1, .42, .12), .04, None, E)

    def set(self, t, k=1.):
        if self.H:
            self.H.set(0, 0, glow=.07 * k)
        self.L.data.energy = .45 * k


def patch(loc=(0, 0, 0), scale=(1, 1, 1), seed=None, **kw):
    """A last patch of snow: a flat dome with a bay-and-cape outline (unit size, use scale)."""
    PATCH[0] += 1
    s = PATCH[0] if seed is None else seed
    n, m = 64, 12
    v = [(0, 0, 1.)]
    for j in range(1, m + 1):
        f = j / m
        for i in range(n):
            a = 2 * PI * i / n
            r = f * (.80 + .34 * K.fbm(1.3 * math.cos(a) + 7 * s, 1.3 * math.sin(a), s * .7, 4))
            v.append((r * math.cos(a), r * math.sin(a), (1 - f ** 2.4) * (1 + .25 * K.fbm(3 * r * math.cos(a), 3 * r * math.sin(a), s, 3)) - .35 * (j == m)))
    f_ = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + (j - 1) * n + i, 1 + j * n + i, 1 + j * n + (i + 1) % n, 1 + (j - 1) * n + (i + 1) % n) for j in range(1, m) for i in range(n)]
    o = K.mesh("sn", v, f_, SNOWM(), None, loc=loc)
    o.scale = scale
    return o


PATCH = [0]


def PUFF(k=.3, col=(.80, .84, .66)):
    """Breath, steam, fog: a ball that is thickest in the middle and has no edge. Use on spheres, then thin()."""
    nm = "x_puf%d_%d" % (k * 1000, col[0] * 100)
    m = bpy.data.materials.get(nm)
    if m:
        return m
    m = bpy.data.materials.new(nm)
    m.use_nodes = True
    N, L_ = m.node_tree.nodes, m.node_tree.links.new
    N.clear()
    lw, iv, pw, mu, df, tr, mx, ou = (N.new(q) for q in ("ShaderNodeLayerWeight", "ShaderNodeMath", "ShaderNodeMath", "ShaderNodeMath", "ShaderNodeBsdfDiffuse", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial"))
    lw.inputs[0].default_value = .5
    iv.operation, pw.operation, mu.operation = "SUBTRACT", "POWER", "MULTIPLY"
    iv.inputs[0].default_value, pw.inputs[1].default_value, mu.inputs[1].default_value = 1., 1.6, k
    L_(lw.outputs["Facing"], iv.inputs[1])
    L_(iv.outputs[0], pw.inputs[0])
    L_(pw.outputs[0], mu.inputs[0])
    df.inputs[0].default_value = (*col, 1)
    L_(mu.outputs[0], mx.inputs[0])
    L_(tr.outputs[0], mx.inputs[1])
    L_(df.outputs[0], mx.inputs[2])
    L_(mx.outputs[0], ou.inputs[0])
    return m
