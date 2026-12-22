"""Film 4 kit «محكمة الديناصورات»: the judge (a T. rex who coos), the weeping volcano, the crowd, the jungle court at a magenta dusk.

Everything here is new to film 4. The animals are sculpted and painted in sculpt4.py."""
import math
import os
import random

import bpy
import cast as C
import kit as K
import numpy as np
import sea5 as Z5
import space3 as S3
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
_act = C.act


def _open_face(*a, **k):
    """Wide eyes with cheeky brows read as anger: when he is amazed his brows go up."""
    if k.get("wide", 0) >= .45 and k.get("brow", 0) > 0:
        k["brow"] = -.4 * k["brow"]
    return _act(*a, **k)


C.act = _open_face


# ---------------------------------------------------------------- skins
def skin(name, rough=.42, bump=.35, scale=26., coat=.25, sss=.08):
    """Reads the painted colour of the sculpt; small round scales catch the light."""
    m = K.pbr(name, (1, 1, 1), rough, coat=coat, bump=bump, bscale=scale, kind="voronoi", sss=sss)
    nt = m.node_tree
    a = nt.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "c"
    nt.links.new(a.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def beast(name, mat, parent=None, loc=(0, 0, 0), s=1.):
    d = np.load(os.path.join(K.HERE, "assets", name + ".npz"))
    o = K.mesh(name, d["v"], d["f"], mat, parent, loc=loc)
    a = o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.c_[d["c"], np.ones(len(d["c"]), np.float32)].ravel())
    o.scale = (s,) * 3
    return o


def lid_pair(E, s, dx, y, z, mat, tilt=.25):
    """Upper lids that can close and frown. Returns [(empty, side)]."""
    L = []
    for q in (-1, 1):
        e = K.empty("lid", (q * dx, y, z), E)
        o = K.prim("uv_sphere", "ld", mat, e, scale=(s * 1.13, s * .86, s * 1.24), segments=48, ring_count=32)
        K.keep(o, lambda c: c.z > .02)
        L.append((e, q))
    return L


# ---------------------------------------------------------------- the judge
class Rex:
    """The judge. root = the joint of head and neck (3.3 above his feet). pose() in every frame."""

    def __init__(self, body=True, wig=True, robe=True, s=1.):
        self.R = R = K.empty("rex")
        R.scale = (s,) * 3
        sk = skin("rexs")
        self.neck = K.empty("rn", (0, 0, 0), R)
        self.head = H = K.empty("rh", (0, 0, 0), self.neck)
        beast("rex_head", sk, H)
        self.jaw = J = K.empty("rj", (0, -.10, -.06), H)
        beast("rex_jaw", sk, J)
        if body:
            beast("rex_body", sk, self.neck)
        iv = K.pbr("rxt", (.98, .93, .78), .22, coat=.8, sss=.1)
        r = random.Random(4)
        for q in (-1, 1):
            for k in range(8):
                y = -.42 - .105 * k
                w = .275 - .012 * k - .035 * max(0, k - 5)
                K.prim("cone", "th", iv, H, loc=(q * w, y, -.075), rot=(PI, 0, 0), radius1=.030, radius2=.004, depth=r.uniform(.09, .15), vertices=20)
                if k < 7:
                    K.prim("cone", "tj", iv, J, loc=(q * (w - .035), y + .13, .035), radius1=.026, radius2=.004, depth=r.uniform(.07, .10), vertices=20)
        self.eyes = Z5.eyes(H, .125, .235, -.46, .42)
        am = K.pbr("rxi", (1., .52, .02), .12, coat=1., emit=(1, .42, .0), es=.35)
        for e, p in self.eyes:                                 # gold iris under the pupil: the eye from the end of film 3
            K.prim("uv_sphere", "ir", am, e, loc=(0, -.055, 0), scale=(.088, .040, .100), segments=40, ring_count=28)
        self.lids = lid_pair(H, .125, .235, -.46, .42, K.pbr("rxl", (.02, .26, .22), .45, coat=.3, bump=.2, bscale=30))
        self.pouch = K.prim("uv_sphere", "pch", K.pbr("rxp", (.96, .16, .14), .30, coat=.6, sss=.35), self.neck, loc=(0, -.27, -.36), scale=(.01,) * 3, segments=64, ring_count=40)
        self.arms = []
        for q in (-1, 1) if body else ():
            A = K.empty("ra", (q * .50, -.17, -1.12), self.neck)
            K.tube("a0", [(0, .06, .04), (q * .05, -.10, -.10), (q * .02, -.30, -.08)], .085, sk0(), A, taper=(1.15, .95, .7))
            for w in (-1, 1):
                K.tube("a1", [(q * .02, -.29, -.08), (q * .02 + w * .045, -.37, -.09), (q * .02 + w * .05, -.42, -.14)], .036, sk0(), A, taper=(1.1, .9, .5))
                K.prim("cone", "a2", K.pbr("rcl", (.05, .03, .03), .2, coat=1.), A, loc=(q * .02 + w * .052, -.435, -.165), rot=(PI - .5, 0, 0), radius1=.022, radius2=.003, depth=.07, vertices=16)
            self.arms.append(A)
        if wig:
            self.wig()
        if robe:
            self.jabot()

    def wig(self):
        """A judge's wig of white rolls."""
        W = self.W = K.empty("wig", (0, -.02, .40), self.head)
        wm = K.pbr("wgm", (.92, .90, .84), .75, bump=.5, bscale=40, sss=.1)
        for j, (y, z, w) in enumerate(((-.22, .10, .20), (-.08, .16, .27), (.08, .15, .31), (.22, .06, .33), (.32, -.08, .33))):
            n = 2 + (j > 0) + (j > 2)
            for k in range(n):
                x = lerp(-w, w, (k + .5) / n)
                o = K.prim("cylinder", "wr", wm, W, loc=(x, y, z - .35 * x * x), rot=(0, PI / 2 + .5 * x, 0), radius=.082, depth=2 * w / n * .96, vertices=32, bevel=.03)
        for q in (-1, 1):
            for k in range(4):
                K.prim("cylinder", "wr", wm, W, loc=(q * (.40 + .015 * k), .10 + .03 * k, -.06 - .155 * k), rot=(0, PI / 2, 0), radius=.080, depth=.17, vertices=32, bevel=.03)

    def jabot(self):
        wm, rd = K.pbr("jbm", (.95, .94, .90), .6, sss=.1), K.pbr("jbr", (.55, .02, .06), .55, bump=.15, bscale=50, coat=.2)
        for k in range(3):
            o = K.prim("cube", "jb", wm, self.neck, loc=(0, -.43 - .035 * k, -.74 - .14 * k), rot=(-.35, 0, 0), scale=(.17 - .02 * k, .02, .11), bevel=.02, size=2)
        t = K.prim("torus", "jc", rd, self.neck, loc=(0, .20, -.70), rot=(.28, 0, 0), major_radius=.50, minor_radius=.085, major_segments=80)

    def pose(self, t, jaw=0., coo=0., look=(0, 0), lids=.15, frown=0., yaw=0., pitch=0., roll=0., blink=9., arms=(0., 0.), wide=0., lean=0.):
        """coo 0..1 = the throat balloon; lids 0 open .. 1 closed; frown tilts them; arms = lift angles."""
        br = math.sin(t * 1.5)
        self.neck.rotation_euler = (lean + .012 * br, 0, .02 * math.sin(t * .7))
        self.head.rotation_euler = (pitch - lean * .8 + .015 * math.sin(t * 1.5 - .6), roll + .012 * math.sin(t * .9), yaw)
        self.jaw.rotation_euler = (.62 * jaw, 0, 0)
        c = max(0., 1 - abs(blink / .11 - 1)) if 0 <= blink < .22 else 0.
        for e, p in self.eyes:
            e.scale = (1 + .10 * wide, 1, 1 + .16 * wide)
            p.location = (look[0] * .050, -.078 + .012 * abs(look[0]), look[1] * .050)
            p.scale = (1 - .25 * wide, 1.15, 1 - .25 * wide)
        k = max(c, min(1., lids))
        for e, q in self.lids:
            e.rotation_euler = (lerp(-1.05, .62, k), q * -.42 * frown * (1 - c), 0)
        g = max(.001, coo)
        w = 1 + .05 * math.sin(t * 13) * coo
        self.pouch.scale = (.34 * g * w, .30 * g * w, .30 * g / w)
        self.pouch.location = (0, -.27 - .20 * g, -.36 - .02 * g)
        for A, q, a in zip(self.arms, (-1, 1), arms):
            A.rotation_euler = (-a + .05 * math.sin(t * 1.9 + q), 0, q * .10 * math.sin(t * 1.2))


SK0 = [None, 0]


def sk0():
    k = bpy.context.scene.as_pointer(), len(bpy.data.materials)
    m = bpy.data.materials.get("rxarm")
    if m is None:
        m = K.pbr("rxarm", (.03, .40, .29), .42, coat=.25, bump=.3, bscale=26, kind="voronoi", col2=(.01, .20, .20), cscale=6.)
        m.name = "rxarm"
    return m


# ---------------------------------------------------------------- the accused
class Volcano:
    """Dekkan: a small, shy mountain with lava for tears. 2.3 tall, stands at z=0, faces -y."""

    def __init__(self, s=1., chains=True, seed=5):
        self.R = R = K.empty("volc")
        self.B = B = K.empty("volb", (0, 0, 0), R)
        R.scale = (s,) * 3
        n, m = 160, 70
        v, f = [], []
        for j in range(m + 1):
            q = j / m
            for i in range(n):
                a = 2 * PI * i / n
                r = 1.28 * (1 - q) ** 1.35 + .36 + .10 * (q > .93) * (q - .93) / .07
                k = .5 + .5 * math.cos(a * 11 + 1.6 * math.sin(q * 6 + seed))
                r *= 1 + (.10 * k ** 2 - .03) * (1 - .6 * q) + .05 * K.fbm(math.cos(a) * 2 + seed, math.sin(a) * 2, q * 3, 5)
                front = max(0., -math.sin(a)) ** 6 * math.exp(-((q - .52) / .24) ** 2)
                r = lerp(r, .74 - .30 * (q - .40), .85 * front)          # a smoother place for the face
                v.append((r * math.cos(a), r * math.sin(a), 2.05 * q + .05 * (q > .95) * math.sin(a * 7)))
        f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)]
        rock = K.pbr("vor", (.13, .055, .075), .85, bump=.8, bscale=7, col2=(.34, .12, .09), cscale=2.6)
        self.cone = K.mesh("voc", v, f, rock, B)
        self.lava = K.pbr("vol", (.30, .012, .0), .45, emit=(1, .085, .0), es=1.05, bump=.3, bscale=6)
        K.prim("cylinder", "vop", self.lava, B, loc=(0, 0, 1.93), radius=.40, depth=.05, vertices=64)
        r = random.Random(seed)
        for k in range(9):                                     # streams from the rim
            a = -PI / 2 + (k - 4) * .66 + r.uniform(-.1, .1)
            if abs(a + PI / 2) < .5:
                continue
            L = r.uniform(.35, 1.0)
            pts = []
            for i in range(7):
                q = 1 - i / 6 * L * .75
                rr = 1.28 * (1 - q) ** 1.35 + .40
                b = a + .10 * math.sin(i * 1.7 + k)
                pts.append((rr * 1.02 * math.cos(b), rr * 1.02 * math.sin(b), 2.05 * q + .03))
            K.tube("vs", pts, .055, self.lava, B, taper=(1.1, 1, .8, 1.15))
        self.eyes = Z5.eyes(B, .155, .20, -.70, 1.18)
        self.lids = lid_pair(B, .155, .20, -.70, 1.18, rock)
        dk = K.pbr("vod", (.03, .012, .02), .8)
        self.brows = [K.prim("cube", "vb", dk, B, loc=(q * .21, -.80, 1.44), scale=(.13, .05, .035), bevel=.03, size=2) for q in (-1, 1)]
        self.mouth = K.prim("torus", "vm", K.pbr("vomo", (.4, .03, .0), .4, emit=(1, .12, .0), es=1.3), B, loc=(0, -.80, .80), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.026, major_segments=48)
        K.keep(self.mouth, lambda c: c.y > -.02)
        self.arms = []
        for q in (-1, 1):
            A = K.empty("va", (q * .72, -.32, .92), B)
            for p, rr in (((0, 0, 0), .13), ((q * .12, -.10, -.14), .115), ((q * .16, -.24, -.26), .11), ((q * .12, -.38, -.30), .15)):
                o = K.prim("ico_sphere", "vk", rock, A, loc=p, subdivisions=4, radius=rr)
                for w in o.data.vertices:
                    w.co *= 1 + .22 * K.fbm(w.co.x * 9 + p[0], w.co.y * 9, w.co.z * 9, 3)
            if chains:
                K.prim("torus", "vcu", K.pbr("vci", (.45, .47, .52), .3, 1.), A, loc=(q * .15, -.29, -.28), rot=(PI / 2 - .4, 0, 0), major_radius=.145, minor_radius=.030, major_segments=40)
            self.arms.append(A)
        self.glow = K.light("POINT", (0, 0, 2.5), 90, (1, .35, .08), .35, parent=B)
        self.tears = [K.prim("uv_sphere", "vt", self.lava, B, scale=(.04, .035, .055), segments=24, ring_count=16) for _ in range(8)]

    def pose(self, t, cry=0., smile=-.5, look=(0, 0), brow=-1., blink=9., arms=(0., 0.), hop=0., sq=0., yaw=0., glow=1., wide=0., mad=0.):
        """smile -1 sad .. +1 happy; brow -1 worried .. +1 raised; mad 0..1 = brows down to the middle; cry 0..1 lava tears; hop = height; sq = squash."""
        w = .012 * math.sin(t * 2.2) + sq
        self.B.location.z = hop
        self.B.scale = (1 + w * .6, 1 + w * .6, 1 - w)
        self.B.rotation_euler = (0, .02 * math.sin(t * 1.3), yaw)
        Z5.look(self.eyes, look[0], look[1], .155, blink, wide)
        for e, q in self.lids:
            e.rotation_euler = (lerp(-1.25, -.35, max(0, -brow)), q * -.35 * max(0, -brow), 0)
        for b, q in zip(self.brows, (-1, 1)):
            b.rotation_euler = (0, q * (.38 * max(0, -brow) + .10 * max(0, brow) - .45 * mad), 0)
            b.location.z = 1.44 + (.03 if brow < 0 else .08) * brow + .05 * wide - .05 * mad
        self.mouth.scale = (1, .25 + .55 * abs(smile), 1) if smile < 0 else (1.25, -(.25 + .75 * smile), 1)
        k = max(0., min(1., smile * 4))                        # a smile sits higher and leans out with the slope of the rock
        self.mouth.location, self.mouth.rotation_euler = (0, lerp(-.80, -.93, k), lerp(.80, .92, k)), (PI / 2 - .55 * k, 0, 0)
        for i, d in enumerate(self.tears):
            q = i % 2 * 2 - 1
            p = (t * .75 + i / 8) % 1
            k = cry > 0
            z = 1.05 - .95 * p ** 1.3
            d.location = (q * (.24 + .22 * p), -.86 - .42 * p - .1 * p * p, z) if k else (0, 0, .5)
            d.scale = tuple(x * min(1, cry * 2) * min(1, p * 8) + 1e-4 for x in (.050, .044, .072))
        for A, q, a in zip(self.arms, (-1, 1), arms):
            A.rotation_euler = (-a + .06 * math.sin(t * 2 + q), 0, 0)
        self.glow.data.energy = 90 * glow * (1 + .15 * math.sin(t * 9) + .1 * math.sin(t * 23))


# ---------------------------------------------------------------- the crowd
def small_eyes(o, s, dx, y, z):
    return Z5.eyes(o, s, dx, y, z)


def trike(loc=(0, 0, 0), rot=0., s=1.):
    R = K.empty("tk", loc)
    R.rotation_euler.z, R.scale = rot, (s,) * 3
    beast("trike", skin("tks", scale=18.), R)
    iv = K.pbr("tkh", (.95, .86, .66), .3, coat=.6)
    for q in (-1, 1):
        K.tube("th", [(q * .27, -.70, 1.36), (q * .36, -1.05, 1.62), (q * .33, -1.50, 1.78)], .095, iv, R, taper=(1, .7, .08))
    K.tube("tn", [(0, -1.10, 1.14), (0, -1.24, 1.28), (0, -1.30, 1.42)], .08, iv, R, taper=(1, .7, .1))
    return R, Z5.eyes(R, .10, .34, -.80, 1.24)


def stego(loc=(0, 0, 0), rot=0., s=1.):
    R = K.empty("sg", loc)
    R.rotation_euler.z, R.scale = rot, (s,) * 3
    beast("stego", skin("sgs", scale=20.), R)
    return R, Z5.eyes(R, .055, .105, -1.46, .65)


def longneck(loc=(0, 0, 0), rot=0., s=1.):
    R = K.empty("ln", loc)
    R.rotation_euler.z, R.scale = rot, (s,) * 3
    beast("longneck", skin("lns", scale=14.), R)
    return R, Z5.eyes(R, .10, .20, -1.28, 4.86)


def baby(loc=(0, 0, 0), rot=0., s=1.):
    R = K.empty("bb", loc)
    R.rotation_euler.z, R.scale = rot, (s,) * 3
    beast("baby", skin("bbs", scale=60., bump=.2), R)
    return R, Z5.eyes(R, .062, .088, -.235, .675)


def hen(loc=(0, 0, 0), rot=0., s=1.):
    """The heir to the throne. Returns dict(root, head pieces, legs, eyes)."""
    R = K.empty("hen", loc)
    R.rotation_euler.z, R.scale = rot, (s,) * 3
    B = K.empty("hb", (0, 0, 0), R)
    beast("hen", skin("hns", rough=.7, bump=.5, scale=70., coat=0.), B)
    rd, og = K.pbr("hnr", (.85, .02, .03), .4, coat=.4, sss=.2), K.pbr("hno", (1, .50, .04), .35, coat=.5, bump=.3, bscale=60)
    for y, z, r in ((-.235, .565, .026), (-.195, .582, .032), (-.150, .572, .028), (-.115, .548, .022)):
        K.prim("uv_sphere", "hc", rd, B, loc=(0, y, z), scale=(.013, r, r * 1.25), segments=24, ring_count=16)
    for q in (-1, 1):
        K.prim("uv_sphere", "hw", rd, B, loc=(q * .016, -.262, .430), scale=(.014, .014, .034), segments=24, ring_count=16)
    K.prim("cone", "hk", og, B, loc=(0, -.285, .490), rot=(PI / 2 + .25, 0, 0), radius1=.026, radius2=.002, depth=.085, vertices=24)
    LG = []
    for q in (-1, 1):
        L = K.empty("hl", (q * .062, .02, .16), R)
        K.tube("l0", [(0, 0, .03), (0, .015, -.06), (0, 0, -.145)], .013, og, L)
        for a in (-.55, 0, .55, PI):
            K.tube("l1", [(0, 0, -.145), (.05 * math.sin(a), -.05 * math.cos(a), -.140), ((.09 if a != PI else .05) * math.sin(a), -(.09 if a != PI else .05) * math.cos(a), -.153)], .010, og, L, taper=(1.1, 1, .35))
        LG.append(L)
    return dict(root=R, body=B, legs=LG, eyes=Z5.eyes(B, .026, .047, -.215, .515))


def dove(loc=(0, 0, 0), rot=0., s=1.):
    """Returns (root, throat balloon, eyes)."""
    R = K.empty("dv", loc)
    R.rotation_euler.z, R.scale = rot, (s,) * 3
    beast("dove", skin("dvs", rough=.6, bump=.35, scale=90., coat=.05), R)
    og = K.pbr("dvo", (.95, .22, .16), .4, coat=.4)
    K.prim("cone", "dk", K.pbr("dvk", (.12, .10, .12), .3, coat=.5), R, loc=(0, -.195, .338), rot=(PI / 2 + .2, 0, 0), radius1=.014, radius2=.002, depth=.050, vertices=20)
    for q in (-1, 1):
        K.tube("dl", [(q * .035, .02, .10), (q * .037, .03, .05), (q * .037, .015, .0)], .008, og, R)
        for a in (-.6, 0, .6):
            K.tube("dl", [(q * .037, .015, .004), (q * .037 + .045 * math.sin(a), .015 - .045 * math.cos(a), .0)], .006, og, R, taper=(1, .4))
    P = K.prim("uv_sphere", "dp", K.pbr("dvp", (.08, .45, .38), .3, coat=.6, sss=.2, col2=(.45, .10, .45), cscale=14.), R, loc=(0, -.13, .24), scale=(.01,) * 3, segments=40, ring_count=28)
    return R, P, Z5.eyes(R, .019, .036, -.160, .362)


# ---------------------------------------------------------------- the heroes on the ground
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the orange suit, the bowl left in the van."""
    z = S3.ziad(loc, rot)
    B = S3.HATS[z.name][0]
    for o in B.children_recursive:
        o.hide_render = True
    return z


def burghi(wig=True):
    """Burghi; as a lawyer he wears a wig two sizes too small, held by his own screw."""
    if not wig:
        return S3.burghi()
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    wm = K.pbr("bwg", (.93, .91, .85), .75, bump=.5, bscale=60, sss=.1)
    W = K.empty("bwig", (0, .03, .33), H)
    for y, z, w, n in ((-.13, .115, .13, 2), (-.03, .150, .17, 3), (.08, .135, .18, 3), (.18, .07, .17, 3)):
        for k in range(n):
            x = lerp(-w, w, (k + .5) / n)
            K.prim("cylinder", "wr", wm, W, loc=(x, y, z - .9 * x * x), rot=(0, PI / 2 + 1.2 * x, 0), radius=.050, depth=2 * w / n * .95, vertices=28, bevel=.015)
    for s in (-1, 1):
        for k in range(3):
            K.prim("cylinder", "wr", wm, W, loc=(s * .315, .11, .0 - .095 * k), rot=(0, PI / 2, 0), radius=.047, depth=.10, vertices=28, bevel=.015)
    wh = K.pbr("bbn", (.96, .95, .92), .6)
    for s in (-1, 1):
        K.prim("cube", "bnd", wh, B, loc=(s * .035, -.215, .40), rot=(-.30, s * .16, 0), scale=(.028, .006, .075), bevel=.004, size=2)
    return b


# ---------------------------------------------------------------- the place
def dusk(top=(.10, .015, .20), mid=(.85, .06, .28), low=(1., .42, .10), k=1., sun=(-.45, 1., .10), r=70., stars=True):
    """A dome of magenta evening with a fat sun."""
    m = bpy.data.materials.new("dsk")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, em, tc, sp, rp, ns, mx = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB"), N("ShaderNodeTexNoise"), N("ShaderNodeMath")
    mp = N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.2, 1.2, 7.)
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 2.2, 7.
    mx.operation, mx.inputs[1].default_value = "MULTIPLY_ADD", .16
    e = rp.color_ramp.elements
    e[0].position, e[0].color = .06, (*low, 1)
    e[1].position, e[1].color = .95, (*top, 1)
    for p, c in ((.24, mid), (.50, tuple(.55 * a + .45 * b for a, b in zip(top, mid)))):
        q = e.new(p)
        q.color = (*c, 1)
    L(tc.outputs["Object"], mp.inputs[0])
    L(mp.outputs[0], ns.inputs["Vector"])
    L(tc.outputs["Object"], sp.inputs[0])
    L(ns.outputs[0], mx.inputs[0])
    L(sp.outputs[2], mx.inputs[2])
    L(mx.outputs[0], rp.inputs[0])
    L(rp.outputs[0], em.inputs[0])
    em.inputs[1].default_value = .85 * k
    L(em.outputs[0], out.inputs[0])
    o = K.prim("uv_sphere", "dome", m, None, scale=(r,) * 3, segments=64, ring_count=40)
    o.visible_shadow = False
    K.world(tuple(.5 * (a + b) for a, b in zip(mid, top)), .35 * k)
    if sun:
        d = Vector(sun).normalized()
        q = K.prim("uv_sphere", "sun", K.pbr("snm", (1, .8, .4), .5, emit=(1, .42, .10), es=2.6 * k), None, loc=d * r * .9, scale=(r * .055,) * 3, segments=48, ring_count=32)
        q.visible_shadow = False
    return o


def leaf(name, L=1., W=.32, n=14, bend=.8, fold=.25, teeth=0):
    """One long leaf along -y that bows down; a fern frond when teeth > 0."""
    v, f = [], []
    if teeth:
        for i in range(teeth):
            q = (i + .5) / teeth
            y, z = -L * q, L * bend * (.62 * q - q * q)
            w = W * math.sin(PI * min(1, q * .86 + .14)) ** .8
            for s in (-1, 1):
                b = len(v)
                h = L / teeth * .46
                for u, hw in ((0, h * .8), (.55, h), (1., .001)):
                    v += [(s * w * u, y + h * 0 - hw - .35 * w * u, z - .30 * w * u * u + fold * w * u), (s * w * u, y + hw - .35 * w * u, z - .30 * w * u * u + fold * w * u)]
                f += [(b, b + 1, b + 3, b + 2), (b + 2, b + 3, b + 5, b + 4)]
    else:
        for i in range(n + 1):
            q = i / n
            w = W * math.sin(PI * min(1, q ** .75)) + .002
            y, z = -L * q, L * bend * (.62 * q - q * q)
            v += [(-w, y, z + fold * w), (0, y, z), (w, y, z + fold * w)]
        for i in range(n):
            a = 3 * i
            f += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    return v, f


def greens():
    return [K.pbr("gr%d" % i, a, .45, coat=.35, col2=b, cscale=2., sss=.15) for i, (a, b) in enumerate((((.02, .30, .08), (.05, .50, .10)), ((.0, .22, .16), (.02, .42, .26)), ((.20, .42, .03), (.40, .62, .06)), ((.42, .04, .18), (.72, .10, .22))))]


def plants(spots, seed=1, kinds="fpt"):
    """spots = [(x, y, z, size, kind)]: f fern, p broad paddle leaves, t tree fern. Instanced meshes, so a full jungle stays light. Returns the crowns (they sway)."""
    r = random.Random(seed)
    G = greens()
    bark = K.pbr("bk", (.16, .06, .045), .9, bump=1., bscale=9, col2=(.30, .13, .07), cscale=5)
    ME = {}
    for k, kw in (("f", dict(L=1., W=.24, bend=1.0, teeth=22)), ("p", dict(L=1.1, W=.22, bend=.95, n=12)), ("t", dict(L=1.7, W=.42, bend=.85, teeth=26))):
        v, f = leaf(k, **kw)
        for i, g in enumerate(G):
            o = K.mesh("lf", v, f, g)
            ME[k, i] = o.data
            bpy.data.objects.remove(o)
    out = []
    for x, y, z, s, k in spots:
        E = K.empty("pl", (x, y, z))
        E.scale = (s,) * 3
        if k == "t":
            h = r.uniform(2.6, 4.2)
            K.tube("tr", [(0, 0, -.2), (r.uniform(-.15, .15), 0, h * .5), (0, r.uniform(-.1, .1), h)], .15, bark, E, taper=(1.3, .9, .75))
        else:
            h = 0
        C = K.empty("cr", (0, 0, h), E)
        n = {"f": 13, "p": 9, "t": 15}[k]
        g = r.choice((0, 0, 1, 1, 2) if k != "p" else (0, 1, 2, 3))
        for i in range(n):
            o = bpy.data.objects.new("lv", ME[k, g])
            K.link(o, C)
            o.rotation_euler = (r.uniform(-.15, .75) if k != "t" else r.uniform(-.45, .35), 0, 2 * PI * i / n + r.uniform(-.2, .2))
            o.rotation_euler.x *= -1
            o.scale = (r.uniform(.8, 1.15),) * 3
        out.append((C, r.uniform(0, 6)))
    return out


def sway(P, t, k=1.):
    for C, ph in P:
        C.rotation_euler = (.035 * k * math.sin(t * 1.3 + ph), .030 * k * math.sin(t * 1.0 + 2 * ph), 0)


def ground(seed=1., flat=5., size=(60, 60), n=150, col=((.05, .16, .04), (.16, .12, .03))):
    def h(x, y):
        d = max(0., math.hypot(x, y) - flat)
        return .05 * K.fbm(x * .8 + seed, y * .8, 0, 4) + min(2.2, .10 * d) * (.5 + K.fbm(x * .16 + seed, y * .16, 2., 4))
    return K.terrain("gnd", K.pbr("gdm", col[0], .9, bump=.9, bscale=9, col2=col[1], cscale=1.3), size, n, h), h


class Bugs:
    """Fireflies: warm dots that wander."""

    def __init__(self, n, box, seed=1, col=(1., .75, .15), es=14., r=.014):
        q = random.Random(seed)
        m = K.pbr("ffm", col, .4, emit=col, es=es)
        self.P = [([q.uniform(*b) for b in box], q.uniform(0, 6), q.uniform(.5, 1.4)) for _ in range(n)]
        me = None
        self.O = []
        for _ in self.P:
            if me is None:
                o = K.prim("ico_sphere", "ff", m, None, subdivisions=2, radius=r)
                me = o.data
            else:
                o = K.link(bpy.data.objects.new("ff", me))
            self.O.append(o)

    def move(self, t):
        for o, (p, a, w) in zip(self.O, self.P):
            o.location = (p[0] + .35 * math.sin(t * w * .7 + a), p[1] + .35 * math.cos(t * w * .5 + a), p[2] + .22 * math.sin(t * w * .9 + 2 * a))
            o.scale = (.35 + .65 * max(0, math.sin(t * w * 2.2 + a)),) * 3


def bench(parent=None):
    """The judge's bench: a slab on two boulders, carved with claw marks, a gavel made of a log and a stone. Returns the gavel."""
    st, wd = K.pbr("bns", (.30, .20, .22), .8, bump=.8, bscale=6, col2=(.48, .34, .30), cscale=2), K.pbr("bnw", (.36, .15, .05), .5, coat=.3, bump=.5, bscale=14, col2=(.55, .27, .09), cscale=6)
    E = K.empty("bench", (0, 0, 0), parent)
    K.prim("cube", "b0", wd, E, loc=(0, 0, 1.50), scale=(1.75, .55, .10), bevel=.06, size=2)
    K.prim("cube", "b1", wd, E, loc=(0, -.42, .78), scale=(1.55, .07, .70), bevel=.05, size=2)
    for q in (-1, 1):
        o = K.prim("ico_sphere", "b2", st, E, loc=(q * 1.35, 0, .66), scale=(.44, .55, .80), subdivisions=5)
        for w in o.data.vertices:
            w.co *= 1 + .16 * K.fbm(w.co.x * 2 + q, w.co.y * 2, w.co.z * 2, 4)
        for k in range(3):
            K.tube("b3", [(q * (.62 + .13 * k), -.50, 1.15), (q * (.66 + .13 * k), -.51, .85), (q * (.60 + .13 * k), -.50, .50)], .022, K.pbr("bnc", (.06, .02, .01), .8), E, taper=(.4, 1, .3))
    # the seal: a golden footprint
    br = K.pbr("bng", (1., .62, .16), .22, 1.)
    K.prim("uv_sphere", "f0", br, E, loc=(0, -.50, .72), scale=(.12, .03, .15), segments=40, ring_count=24)
    for a in (-.6, 0, .6):
        K.tube("f1", [(.10 * math.sin(a), -.505, .80 + .04 * math.cos(a)), (.30 * math.sin(a), -.51, .80 + .30 * math.cos(a))], .05, br, E, taper=(1, .2))
    G = K.empty("gavel", (-.75, -.12, 1.66), E)
    K.prim("cylinder", "g0", wd, G, loc=(0, 0, .04), rot=(PI / 2, 0, 0), radius=.13, depth=.36, vertices=48, bevel=.02)
    for y in (-.13, .13):
        K.prim("torus", "g1", br, G, loc=(0, y, .04), rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.014, major_segments=48)
    K.prim("cylinder", "g2", wd, G, loc=(.38, 0, .04), rot=(0, PI / 2, 0), radius=.030, depth=.60, vertices=24)
    return G


def lamps(k=1., tgt=(0, 0, 1.2)):
    """Low sun from behind on the left (gold), a violet sky from the right, a soft warm face light."""
    return [K.light("AREA", (-7, 6, 5), 1500 * k, (1, .50, .18), 3., tgt), K.light("AREA", (7, 1, 6), 620 * k, (.55, .30, 1.), 4., tgt),
            K.light("AREA", (-2.5, -7, 4.5), 620 * k, (1, .80, .62), 3.5, tgt)]


def jungle(seed=3, near=True, n=46, r0=6., sky=True, **kw):
    """The clearing: a ring of plants around flat ground. The open side is -y."""
    if sky:
        dusk(**kw)
    g, h = ground(seed)
    r = random.Random(seed)
    S = []
    for i in range(n):
        a = r.uniform(-.25, PI + .25)
        d = r.uniform(r0, r0 + 11)
        x, y = d * math.cos(a), d * math.sin(a) * .85
        S.append((x, y, h(x, y) - .05, r.uniform(1., 1.9) if d > r0 + 2 else r.uniform(.6, 1.1), r.choice("ttfp" if d > r0 + 2 else "ffp")))
    return h, plants(S, seed)
