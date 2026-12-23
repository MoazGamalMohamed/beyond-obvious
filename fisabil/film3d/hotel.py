"""Kit of film 10: the lemon-yellow hotel at the edge of a sea that has gone, its manager and its guests, a valley with a white floor, salt, crystals and water that comes back."""
import math
import os
import random

import aqua as A
import bpy
import cast as C
import kit as K
import numpy as np
import sea5 as Z5
import space3 as S3
import tambora as TB
import villa as V
from f512_horse import Horse
from f815_open import gradient
from mathutils import Matrix, Vector
from sea4 import tag_plane

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
LEMON, CREAM, TURQ, TERRA, RED, OLIVE = (.90, .58, .12), (.95, .82, .56), (.015, .36, .34), (.62, .17, .05), (.62, .035, .015), (.13, .15, .035)
GOLD = lambda: K.pbr("gol", (1, .66, .22), .22, 1.)
BLACK = lambda: K.pbr("5k", (.012, .012, .02), .3, coat=.6)


# ---------------------------------------------------------------- the two
def burghi(cap=True, tie=True):
    """Burghi the manager: a red porter's cap with gold braid, a bow tie and two gold buttons."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    rd = K.pbr("prt", RED, .55, coat=.15, bump=.2, bscale=60)
    if cap:
        cp = K.empty("cap", (.03, .01, .435), H)
        cp.rotation_euler = (-.05, .16, 0)
        V.lathe("c0", [(.195, 0), (.200, .02), (.205, .13), (.200, .150), (.10, .160), (0, .160)], rd, cp, n=60)
        for z, r in ((.018, .203), (.128, .208)):
            K.prim("torus", "c1", GOLD(), cp, loc=(0, 0, z), major_radius=r, minor_radius=.011, major_segments=70)
        K.prim("uv_sphere", "c2", GOLD(), cp, loc=(0, 0, .168), radius=.024, segments=20, ring_count=12)
        K.tube("c3", [(-.205, -.02, .03), (-.16, -.15, .045), (0, -.212, .05), (.16, -.15, .045), (.205, -.02, .03)], .010, GOLD(), cp)
    if tie:
        T = K.empty("tie", (0, -.215, .475), B)
        for s in (-1, 1):
            K.prim("cone", "t0", rd, T, loc=(s * .052, 0, 0), rot=(0, -s * PI / 2, 0), scale=(1, .5, 1), radius1=.050, radius2=.010, depth=.10, vertices=24)
        K.prim("uv_sphere", "t0", GOLD(), T, radius=.018, segments=16, ring_count=10)
    return b


def ziad(loc=(0, 0, 0), rot=0., hat=True):
    """Ziad on holiday: an olive jacket, sand trousers, a straw hat with a dark band. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_jak", OLIVE, .75, bump=.25, bscale=70), K.pbr("z_trs", (.50, .34, .17), .8, bump=.2, bscale=70)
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
                if .14 < abs(p.center.x) < .60 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zcp", (0, 0, 0))
    if hat:
        st = K.pbr("strw", (.86, .62, .28), .85, bump=.8, bscale=40, col2=(.70, .44, .16), cscale=8)
        V.lathe("zh", [(.225, -.012), (.215, -.004), (.125, .002), (.116, .02), (.108, .085), (.085, .108), (.03, .098), (0, .094)], st, E, n=60, sy=1.12)
        K.prim("cylinder", "zh", K.pbr("hbd", (.06, .05, .03), .6), E, loc=(0, 0, .024), scale=(1, 1.12, 1), radius=.1175, depth=.032, vertices=60)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.775)) @ Matrix.Rotation(-.10, 4, "X"))
    return z


# ---------------------------------------------------------------- the guests
class Camel(Horse):
    """The happy guest: sand-coloured, one hump, sun glasses, a rubber ring."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., glasses=True, ring=True):
        super().__init__(loc, rot, s)
        P = {"hco": (.62, .36, .13), "hcr": (.84, .62, .34), "hma": (.36, .17, .05)}
        for o in bpy.data.objects:
            if o.type == "MESH":
                for sl in o.material_slots:
                    n = sl.material.name.split(".")[0] if sl.material else ""
                    if n in P:
                        sl.material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*P[n], 1)
        co = K.pbr("cmc", P["hco"], .75, bump=.5, bscale=50, sss=.1)
        o = K.prim("ico_sphere", "cm", co, self.B, loc=(0, .06, .24), scale=(.19, .30, .30), subdivisions=5)
        for v in o.data.vertices:
            v.co.z += .10 * max(0, v.co.z) ** 2
        K.prim("ico_sphere", "cm", K.pbr("cmt", P["hma"], .9, bump=1., bscale=30), self.B, loc=(0, .06, .545), scale=(.09, .13, .06), subdivisions=4)
        if glasses:
            G = self.G = K.empty("cg", (0, -.215, .135), self.H)
            for q in (-1, 1):
                K.prim("uv_sphere", "cg", K.pbr("cgl", (.01, .015, .02), .05, coat=1.), G, loc=(q * .088, .01, 0), scale=(.082, .030, .066), segments=36, ring_count=20)
                K.prim("torus", "cg", K.pbr("cgf", (.95, .52, .03), .3, coat=.6), G, loc=(q * .088, .0, 0), rot=(PI / 2, 0, 0), scale=(1.12, .90, 1), major_radius=.075, minor_radius=.010, major_segments=40)
            K.tube("cg", [(-.02, -.02, .02), (0, -.03, .03), (.02, -.02, .02)], .010, K.pbr("cgf", (.95, .52, .03), .3, coat=.6), G)
        if ring:
            R_ = K.empty("cr", (0, .06, .0), self.B)
            for i in range(12):
                a0, a1 = 2 * PI * i / 12, 2 * PI * (i + 1) / 12
                K.tube("cr", [(.35 * math.cos(a), 0, .37 * math.sin(a)) for a in np.linspace(a0, a1, 6)], .085, K.pbr("crr%d" % (i % 2), (CREAM, (.80, .16, .02))[i % 2], .3, coat=.6), R_)


class Fish:
    """The old lady: a round fish with a pearl necklace and a hat, in a glass bowl on a trolley. Faces -y."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., cart=True, case=True):
        R = self.R = K.empty("fsh", loc)
        R.rotation_euler.z, R.scale = rot, (s,) * 3
        z0 = .52 if cart else 0.
        if cart:
            K.prim("cylinder", "fc", GOLD(), R, loc=(0, 0, .46), radius=.36, depth=.03, vertices=70, bevel=.008)
            for i in range(4):
                a = PI / 4 + i * PI / 2
                x, y = .28 * math.cos(a), .28 * math.sin(a)
                K.tube("fc", [(x, y, .45), (x, y, .12)], .014, GOLD(), R)
                K.prim("torus", "fc", BLACK(), R, loc=(x, y, .06), rot=(0, PI / 2, 0), major_radius=.045, minor_radius=.017, major_segments=30)
        BW = self.BW = K.empty("fb", (0, 0, z0), R)
        gl = K.pbr("gls", (.80, .95, .92), .02, coat=.6, alpha=.045)
        V.lathe("fb", [(0, 0), (.20, .0), (.32, .10), (.375, .28), (.33, .46), (.25, .55), (.275, .58)], gl, BW, n=70)
        self.W = V.lathe("fw", [(0, .02), (.19, .02), (.305, .11), (.357, .28), (.335, .41), (0, .41)], K.pbr("fwt", (.05, .55, .55), .03, alpha=.09), BW, n=70)
        for i in range(26):
            a, q = i * 2.4, .17 * math.sqrt((i + .5) / 26)
            K.prim("ico_sphere", "fp", K.pbr("fpb%d" % (i % 3), ((.80, .62, .34), (.50, .30, .12), (.12, .30, .26))[i % 3], .5), BW, loc=(q * math.cos(a), q * math.sin(a), .035), radius=.026, subdivisions=2)
        F = self.F = K.empty("ff", (0, 0, .25), BW)
        m, fn = K.pbr("fom", (1, .22, .015), .32, coat=.6, bump=.3, bscale=30, sss=.1), K.pbr("fof", (.98, .62, .12), .4, sss=.3)
        K.prim("ico_sphere", "ff", m, F, scale=(.125, .185, .130), subdivisions=5)
        T = self.T = K.empty("ft", (0, .17, 0), F)
        K.mesh("ff", [(0, 0, 0), (0, .13, .11), (0, .09, 0), (0, .13, -.11)], [(0, 1, 2), (0, 2, 3)], fn, T, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        self.fins = []
        for q in (-1, 1):
            f = K.empty("fi", (q * .115, -.02, -.02), F)
            K.mesh("ff", [(0, 0, 0), (q * .09, .05, .03), (q * .10, .06, -.04), (q * .03, .03, -.05)], [(0, 1, 2, 3)], fn, f, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .010
            self.fins.append(f)
        self.eyes = Z5.eyes(F, .046, .062, -.140, .045)
        self.mo = K.prim("torus", "ff", K.pbr("fli", (.62, .05, .02), .3, coat=.6), F, loc=(0, -.186, -.035), rot=(PI / 2, 0, 0), major_radius=.026, minor_radius=.011, major_segments=30)
        for i in range(15):                                                              # pearls
            a = PI * (i + .5) / 15
            K.prim("uv_sphere", "fn", K.pbr("prl", (.96, .90, .78), .12, coat=1., sss=.3), F, loc=(-.120 * math.cos(a), -.135 * math.sin(a) + .0, -.075 - .030 * math.sin(a)), radius=.013, segments=14, ring_count=10)
        HT = self.HT = K.empty("fh", (0, -.02, .125), F)
        V.lathe("fh", [(.105, 0), (.10, .008), (.060, .010), (.055, .055), (.03, .070), (0, .070)], K.pbr("fhb", (.02, .16, .14), .7), HT, n=50)
        K.tube("fh", [(.05, 0, .02), (.09, .02, .08), (.13, .05, .09)], .012, K.pbr("fhf", (.95, .80, .50), .8), HT, [1, .9, .3])
        self.case = None
        if case:
            self.case = suitcase((.52, .05, 0), .9, (.30, .10, .03), R)

    def pose(self, t, look=(0, 0), wide=0., blink=9., yaw=0., talk=0., up=0., sad=0.):
        self.F.location = (.02 * math.sin(t * .9), .02 * math.sin(t * .7), .25 + .012 * math.sin(t * 1.8) + up)
        self.F.rotation_euler = (.12 * sad, .05 * math.sin(t * 1.3), yaw)
        self.T.rotation_euler.z = .45 * math.sin(t * (6 - 3 * sad))
        for q, f in zip((-1, 1), self.fins):
            f.rotation_euler = (0, q * (.3 + .35 * math.sin(t * 7)), 0)
        Z5.look(self.eyes, look[0], look[1] - .3 * sad, .046, blink, wide)
        self.mo.scale = (1 + .4 * talk, 1, 1 + 1.2 * talk)


def suitcase(loc=(0, 0, 0), s=1., col=(.30, .10, .03), par=None, rot=0.):
    E = K.empty("cas", loc, par)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    K.prim("cube", "ca", K.pbr("cas%.2f" % col[0], col, .5, coat=.3, bump=.4, bscale=30), E, loc=(0, 0, .19), scale=(.25, .085, .18), size=2, bevel=.03)
    for x in (-.13, .13):
        K.prim("cube", "ca", K.pbr("cst", (.62, .38, .13), .5), E, loc=(x, 0, .19), scale=(.020, .089, .184), size=2, bevel=.008)
        K.prim("cube", "ca", GOLD(), E, loc=(x, -.092, .25), scale=(.016, .006, .022), size=2, bevel=.003)
    K.tube("ca", [(-.07, 0, .37), (-.05, 0, .43), (.05, 0, .43), (.07, 0, .37)], .014, BLACK(), E)
    return E


def crabs(n=4, loc=(0, 0, 0), s=1.5, towels=True):
    """The crab family in one line, from father to the smallest. Returns [(E, move, home)]."""
    out, x = [], 0.
    for i in range(n):
        k = s * (1, .82, .55, .42, .34)[i]
        E, mv = A.crab(None, ((.86, .10, .02), (.95, .30, .03), (.90, .45, .06), (.80, .16, .03), (.95, .30, .03))[i], k)
        p = (loc[0] + x, loc[1], loc[2])
        E.location = p
        if towels:
            c = (TURQ, CREAM, (.90, .52, .05), (.10, .30, .10), CREAM)[i]
            V_ = [(-.11 + .22 * a / 8, .035 + .02 * math.sin(a), .168 - .5 * abs(a / 8 - .5) ** 2 * .4 - .0 * b, ) for b in range(2) for a in range(9)]
            K.mesh("tw", [(p_[0], -.05 + .13 * j, p_[2]) for j in range(2) for p_ in V_[:9]], [(q, q + 1, q + 10, q + 9) for q in range(8)], K.pbr("twl%d" % i, c, .95, bump=.8, bscale=90), E).modifiers.new("t", "SOLIDIFY").thickness = .018
        out.append((E, mv, p))
        x += .30 * k + .24 * s * (1, .82, .55, .42, .34)[min(i + 1, 4)]
    return out


def gull(loc=(0, 0, 0), s=1., rot=0.):
    """A gull that walks and does not understand. Faces -y. Returns (E, head, legs)."""
    E = K.empty("gul", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    wh, gy, or_ = K.pbr("guw", (.92, .90, .84), .7), K.pbr("gug", (.32, .36, .36), .7), K.pbr("guo", (.95, .42, .03), .4)
    K.prim("ico_sphere", "gu", wh, E, loc=(0, .02, .22), scale=(.085, .15, .09), rot=(.18, 0, 0), subdivisions=4)
    for q in (-1, 1):
        K.prim("ico_sphere", "gu", gy, E, loc=(q * .072, .06, .235), scale=(.025, .15, .06), rot=(.12, 0, 0), subdivisions=4)
    K.prim("cone", "gu", BLACK(), E, loc=(0, .23, .21), rot=(-PI / 2 - .1, 0, 0), scale=(1, .4, 1), radius1=.05, radius2=.01, depth=.13, vertices=16)
    H = K.empty("gh", (0, -.09, .29), E)
    K.tube("gu", [(0, .02, -.05), (0, -.01, .0), (0, -.02, .05)], .050, wh, H)
    K.prim("ico_sphere", "gu", wh, H, loc=(0, -.03, .075), scale=(.062, .070, .060), subdivisions=4)
    K.prim("cone", "gu", or_, H, loc=(0, -.125, .065), rot=(PI / 2 + .12, 0, 0), radius1=.020, radius2=.004, depth=.09, vertices=16)
    for q in (-1, 1):
        K.prim("uv_sphere", "gu", K.pbr("5w", (1, 1, 1), .08, coat=1.), H, loc=(q * .042, -.062, .095), radius=.022, segments=16, ring_count=10)
        K.prim("uv_sphere", "gu", BLACK(), H, loc=(q * .048, -.080, .096), radius=.012, segments=12, ring_count=8)
    L = []
    for q in (-1, 1):
        a = K.empty("gl", (q * .035, .0, .15), E)
        K.tube("gu", [(0, 0, 0), (0, .01, -.07), (0, 0, -.14)], .008, or_, a)
        K.prim("cone", "gu", or_, a, loc=(0, -.03, -.145), rot=(0, 0, 0), scale=(.7, 1, .2), radius1=.045, radius2=.01, depth=.03, vertices=3)
        L.append(a)
    return E, H, L


def gull_walk(G, t, sp=6., look=0.):
    E, H, L = G
    H.location.y = -.09 + .035 * math.sin(t * sp)
    H.rotation_euler.z = look
    for q, a in zip((1, -1), L):
        a.rotation_euler.x = q * .5 * math.sin(t * sp / 2)


# ---------------------------------------------------------------- skies and light
SKY = dict(
    day=dict(sky=((.0, (1, .86, .52)), (.10, (.86, .86, .60)), (.30, (.24, .66, .66)), (.65, (.03, .40, .54)), (1., (.01, .22, .42))), k=.95, w=(.10, .12, .115), sun=3.6, key=(1, .84, .60), fill=(.42, .86, .84)),
    copper=dict(sky=((.0, (1, .72, .34)), (.14, (1, .56, .18)), (.36, (.80, .34, .09)), (.7, (.40, .15, .06)), (1., (.16, .07, .05))), k=.95, w=(.15, .085, .04), sun=3.2, key=(1, .78, .50), fill=(.36, .74, .70)),
    noon=dict(sky=((.0, (1, .90, .62)), (.16, (1, .76, .36)), (.42, (.62, .62, .40)), (.75, (.10, .46, .50)), (1., (.02, .26, .38))), k=1.0, w=(.16, .13, .08), sun=3.8, key=(1, .86, .62), fill=(.50, .86, .78)),
    dusk=dict(sky=((.0, (1, .42, .08)), (.14, (1, .54, .18)), (.32, (.62, .40, .22)), (.6, (.04, .24, .28)), (1., (.008, .08, .15))), k=1.0, w=(.11, .07, .04), sun=2.6, key=(1, .72, .42), fill=(.26, .66, .68)),
    storm=dict(sky=((.0, (.86, .80, .56)), (.14, (.42, .54, .46)), (.4, (.10, .26, .28)), (.7, (.03, .11, .14)), (1., (.01, .05, .07))), k=.95, w=(.12, .17, .17), sun=1.4, key=(1, .84, .60), fill=(.34, .80, .78)),
    night=dict(sky=((.0, (.40, .20, .06)), (.12, (.12, .12, .10)), (.3, (.02, .09, .13)), (.7, (.005, .03, .06)), (1., (.002, .012, .03))), k=1.0, w=(.020, .045, .060), sun=0, key=(1, .74, .42), fill=(.20, .56, .70)))


def air(look="day", k=1., tgt=(0, 0, .9), sunx=6., y=40., z=-8., stars=False, disc=True, seed=1):
    """Backdrop and light of a time of day."""
    D = SKY[look]
    K.world(D["w"], 1)
    gradient((0, y, z), (y * 4, y * 1.25), D["sky"], D["k"])
    if D["sun"]:
        K.light("SUN", (0, 0, 9), D["sun"] * k, D["key"], .03, None).rotation_euler = (-.80, .60 if sunx > 0 else -.60, 0)
        if disc:
            K.prim("cylinder", "sun", K.pbr("sunp", (1, .85, .5), .5, emit=(1, .80, .40), es=4), None, loc=(sunx, y - .6, z + y * (.40 if look in ("day", "noon") else .32)), rot=(PI / 2, 0, 0), radius=y * .040, depth=.05, vertices=90)
    if stars:
        import nerves as W
        q = random.Random(seed)
        S = W.Dots(150, (1, .86, .60), 5., "str")
        S.set([(q.uniform(-1, 1) * y * .8, y - 1, z + y * q.uniform(.28, .95)) for _ in range(150)], [q.choice((.03, .04, .05, .085)) * y / 34 for _ in range(150)])
    for loc, p, c, s in (((-2.8, -4.0, 3.4), 230, D["key"], 1.8), ((3.2, -2.8, 2.4), 85, D["fill"], 1.6), ((1.2, 4.2, 3.8), 150, D["key"], 1.8)):
        L = K.light("AREA", (tgt[0] + loc[0], tgt[1] + loc[1], loc[2] + tgt[2] - .9), p * k, c, s, tgt)
        L.visible_glossy = False


# ---------------------------------------------------------------- the land
STRATA = ((.72, .42, .17), (.56, .25, .09), (.80, .54, .26), (.62, .31, .11), (.44, .34, .17), (.74, .46, .19), (.50, .20, .07), (.84, .62, .34))
SALT = (.90, .87, .78)


def strata(z, x=0., y=0., th=.55):
    """The colour of the layer at height z: the wall of the old sea."""
    q = (z + .28 * K.fbm(x * .22, y * .22, 3., 3)) / th
    i = math.floor(q)
    a, b = STRATA[i % 8], STRATA[(i + 1) % 8]
    return TB.mix(a, b, seg(q - i, .82, 1.))


def saltmat(scale=1.5, col=(.80, .77, .67), edge=(.98, .95, .86)):
    """A salt pan: many-sided plates with raised white edges."""
    import race as R
    m = R.mud(edge, col, scale)
    for n in m.node_tree.nodes:
        if n.type == "BUMP":
            n.invert, n.inputs["Distance"].default_value = True, .05
        if n.type == "MAP_RANGE":
            n.inputs["From Max"].default_value = .085
    I = m.node_tree.nodes["Principled BSDF"].inputs
    I["Roughness"].default_value, I["Subsurface Weight"].default_value = .62, .1
    return m


def salt(size=(120, 48), z=0., scale=1.5, hills=0., seed=1, mat=None, y0=-14):
    """The white floor."""
    if not hills:
        return K.mesh("slt", [(-size[0], y0, z), (size[0], y0, z), (size[0], y0 + size[1], z), (-size[0], y0 + size[1], z)], [(0, 1, 2, 3)], mat or saltmat(scale), None, smooth=False)
    o = K.terrain("slt", mat or saltmat(scale), (size[0], size[1]), 200, lambda x, y: hills * max(0, K.fbm(x * .16 + seed, y * .16, 1, 4)) * seg(math.hypot(x, y + y0 + size[1] / 2), 3, 9))
    o.location = (0, y0 + size[1] / 2, z)
    return o


def walls(y=26., h=9., seed=1, x=70., gap=None, n=300, z=0., base=2.4):
    """The far wall of the basin: cliffs in layers, with folds; gap = (x, width) leaves a notch."""
    m, r = TB.painted("wal%d" % seed, .95, .6, 1.6, emit=.42), 26
    v = []
    for j in range(r):
        q = j / (r - 1)
        for i in range(n):
            X = lerp(-x, x, i / (n - 1))
            top = h * (.78 + .5 * K.fbm(X * .05, seed, 0, 5))
            if gap:
                top *= 1 - .97 * math.exp(-((X - gap[0]) / gap[1]) ** 4)
            f = K.fbm(X * .16, seed * 3, 0, 5)                                            # buttresses
            st = q + .035 * math.sin(q * 26)
            v.append((X + .5 * K.fbm(X * .5, q * 3, seed, 3), y + base * st * 1.6 + 5.5 * f * (1 - .4 * q) + .5 * K.fbm(X * .8, q * 5, seed, 3), z + max(-.05, top * q)))
    o = K.mesh("wal", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(r - 1) for i in range(n - 1)], m, None)
    TB.paint(o, lambda c, nn: (*TB.mix(SALT, strata(c.z - z, c.x, c.y, h * .085), seg(c.z - z, h * .03, h * .11)), 1.))
    return o


def valley(look="day", depth=9., edge=2.0, seed=1, n=250, far=True, boats=True):
    """From the hotel's doorstep (z = 0, y < edge) down to the white floor: the sea is gone."""
    def h(x, y):
        e = edge + .9 * K.fbm(x * .22, seed, 0, 4) + .5 * K.fbm(x * .9, seed, 2, 3)
        d = y - e
        if d < 0:
            return -.10 + .03 * K.fbm(x * 1.2, y * 1.2, 0, 3)
        q = min(1, d / (depth * 1.9))
        z = -depth * (1 - (1 - q) ** 1.35)
        z += 1.5 * K.fbm(x * .16, y * .16, seed, 5) * seg(q, .02, .35) * (1.15 - q)
        st = 1.15                                                                        # old beaches: step under step
        f = z / st - math.floor(z / st)
        return z + st * (seg(f, .62, .92) - f) * .80 * seg(q, .01, .06) * (1 - seg(q, .88, 1.)) - .10
    o = K.terrain("val", TB.painted("vam", .95, .7, 2.2), (90, 44), n, h)
    o.location.y = 15.
    for w in o.data.vertices:
        w.co.z = h(w.co.x, w.co.y + 15.)
    o.data.update()
    TB.paint(o, lambda c, nn: TB.mix(SALT, TB.mix(strata(c.z, c.x, c.y, .80), (.60, .44, .20), seg(c.z, -.45, -.16)), seg(c.z, -depth + .4, -depth + 1.6)))
    salt((140, 60), -depth + .05, y0=8, mat=K.pbr('sfl', (.78, .46, .19), .9, bump=.6, bscale=3., col2=(.98, .86, .58), cscale=.16))
    q = random.Random(seed)
    for i in range(9 if boats else 0):                                                   # everything that lay on the bottom
        x, y = (-13, -7.5, -2.5, 3.2, 8.5, 14, -5, 6, 0.8)[i], (25, 30, 23.5, 31, 25, 33, 37, 40, 28)[i]
        rowboat((x, y, -depth + .25), (q.choice((-.9, .8, 2.7)), q.uniform(-.2, .2), q.uniform(0, 6)), 1.9, ((.02, .28, .28), (.62, .14, .03), (.80, .50, .08))[i % 3])
    if far:
        walls(50, depth * 1.02, seed + 4, 130, z=-depth, n=420)
    return h


def pool(loc=(0, 0, .01), r=1.6, col=(.01, .30, .20), seed=1, n=90):
    """A last pool of brine, green as glass, with a white crust round it."""
    f = lambda a, q: q * (1 + .22 * K.fbm(math.cos(a) * 1.2 + seed * 4, math.sin(a) * 1.2, 0, 3) * 1.6)
    K.mesh("pol", [(0, 0, 0)] + [(f(2 * PI * i / n, r) * math.cos(2 * PI * i / n), f(2 * PI * i / n, r) * .62 * math.sin(2 * PI * i / n), 0) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)],
           K.pbr("plm%.2f" % col[1], col, .10, coat=.5, bump=.04, bscale=2., emit=col, es=.55), None, smooth=False, loc=loc)
    cr = K.pbr("plc", (.96, .93, .84), .8, bump=1., bscale=14, sss=.15)
    v, F_ = [], []
    for i in range(n):
        a = 2 * PI * i / n
        for w, z in ((-.05, -.01), (.0, .05), (.07, .055), (.16, -.01)):
            q = f(a, r) + w * (1 + .8 * K.fbm(a * 3, seed, 1, 3)) * min(1.4, r)
            v.append((q * math.cos(a), q * .62 * math.sin(a), z * (1 + .8 * K.fbm(a * 6, seed, 2, 3))))
        F_ += [(4 * i + k, 4 * ((i + 1) % n) + k, 4 * ((i + 1) % n) + k + 1, 4 * i + k + 1) for k in range(3)]
    K.mesh("pol", v, F_, cr, None, loc=loc)


def crystal(loc, h=1.4, r=.14, tilt=(0, 0), rot=0., mat=None, par=None):
    """A blade of gypsum, clear as honey."""
    m = mat or gypsum()
    E = K.empty("cry", loc, par)
    E.rotation_euler = (tilt[0], tilt[1], rot)
    P = ((1, 0), (.55, .38), (-.55, .38), (-1, 0), (-.55, -.38), (.55, -.38))
    v = [(r * a * k, r * b * k, z) for z, k in ((-.1 * h, .92), (h * .80, 1.), (h, .30)) for a, b in P]
    v = [(x + (.16 * r * 3 if i >= 12 else 0), y, z) for i, (x, y, z) in enumerate(v)]
    o = K.mesh("cry", v, [(6 * j + i, 6 * j + (i + 1) % 6, 6 * j + 6 + (i + 1) % 6, 6 * j + 6 + i) for j in range(2) for i in range(6)] + [tuple(range(12, 18))], m, E, smooth=False)
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = r * .05, 2
    return E


def gypsum(col=(.98, .62, .20), glow=.10, al=.62):
    m = K.pbr("gyp%.2f%.2f" % (col[1], glow), col, .06, coat=1., bump=.12, bscale=4., sss=.35, alpha=al, emit=col, es=glow)
    return m


# ---------------------------------------------------------------- the hotel
class Hotel:
    """Three floors, nine windows, turquoise shutters, awnings, a door under a red sign. The front is at y = 0 and faces -y; 6 wide, 6 high."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., lit=False, sign=True, open_=1.):
        E = self.E = K.empty("hot", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        wl = K.pbr("hwl", LEMON, .85, bump=.35, bscale=9, col2=tuple(.86 * q for q in LEMON), cscale=2.)
        cr, tq, tr = K.pbr("hcr", CREAM, .7, bump=.2, bscale=12), K.pbr("htq", TURQ, .5, coat=.2, bump=.2, bscale=20), K.pbr("htr", TERRA, .8, bump=.8, bscale=14)
        gl = K.pbr("hgl%d" % lit, (.04, .10, .10), .08, coat=1., emit=(1, .62, .20) if lit else None, es=1.5 if lit else 0)
        K.prim("cube", "ho", wl, E, loc=(0, 1.0, 3.0), scale=(3.0, 1.0, 3.0), size=2, bevel=.02)
        for z in (.10, 2.06, 4.02, 6.0):
            K.prim("cube", "ho", cr, E, loc=(0, .96, z), scale=(3.10, 1.10, .07), size=2, bevel=.02)
        for q in (-1, 1):
            K.prim("cube", "ho", cr, E, loc=(q * 2.96, -.01, 3.), scale=(.10, .06, 3.), size=2, bevel=.02)
        n = 40                                                                           # roof tiles
        for j in range(5):
            for i in range(n // 2):
                K.prim("cylinder", "ho", tr, E, loc=((i - n / 4 + .5) * .32, .10 + .24 * j, 6.12 + .14 * j), rot=(PI / 2 - .55, 0, 0), radius=.13, depth=.34, vertices=12)
        self.SH = []
        for j in range(3):
            for i in range(3):
                x, z = (i - 1) * 1.95, .75 + 1.96 * j
                if j < 2 and i == 1:
                    continue
                K.prim("cube", "ho", cr, E, loc=(x, -.01, z + .42), scale=(.46, .05, .66), size=2, bevel=.02)
                K.prim("cube", "ho", gl, E, loc=(x, -.05, z + .42), scale=(.37, .02, .57), size=2)
                for a, b in ((0, .57), (.37, 0)):
                    K.prim("cube", "ho", cr, E, loc=(x, -.075, z + .42 + (0 if a == 0 else .12)), scale=(.018 if a == 0 else .37, .012, .57 if a == 0 else .018), size=2)
                K.prim("cube", "ho", cr, E, loc=(x, -.10, z - .27), scale=(.54, .12, .04), size=2, bevel=.012)
                for q in (-1, 1):
                    H = K.empty("hs", (x + q * .40, -.09, z + .42), E)
                    K.prim("cube", "ho", tq, H, loc=(q * .20, 0, 0), scale=(.195, .022, .58), size=2, bevel=.012)
                    for k in range(9):
                        K.prim("cube", "ho", tq, H, loc=(q * .20, -.020, -.46 + .115 * k), rot=(.5, 0, 0), scale=(.155, .010, .040), size=2)
                    self.SH.append((H, q, i, j))
                if j:                                                                    # flowers
                    K.prim("cube", "ho", tr, E, loc=(x, -.24, z - .16), scale=(.40, .09, .09), size=2, bevel=.02)
                    r = random.Random(i * 7 + j)
                    for k in range(12):
                        K.prim("ico_sphere", "ho", K.pbr("hfl%d" % (k % 3), ((.03, .22, .04), (.90, .30, .02), (.95, .66, .08))[k % 3], .8), E, loc=(x + r.uniform(-.36, .36), -.25 + r.uniform(-.07, .05), z - .04 + r.uniform(0, .10)), subdivisions=2, radius=r.uniform(.04, .075))
        K.prim("cube", "ho", K.pbr("hdr", (.20, .07, .025), .45, coat=.4, bump=.5, bscale=5), E, loc=(0, -.03, .95), scale=(.52, .05, .92), size=2, bevel=.02)
        K.prim("cube", "ho", gl, E, loc=(0, -.09, 1.20), scale=(.36, .01, .48), size=2)
        K.prim("uv_sphere", "ho", GOLD(), E, loc=(.38, -.12, .80), radius=.045, segments=20, ring_count=12)
        for k in range(10):                                                              # the awning over the door
            K.mesh("ho", [((k - 5) * .18, -.08, 1.98), ((k - 4) * .18, -.08, 1.98), ((k - 4) * .18, -.72, 1.72), ((k - 5) * .18, -.72, 1.72), ((k - 4) * .18, -.74, 1.60), ((k - 5) * .18, -.74, 1.60)], [(0, 1, 2, 3), (3, 2, 4, 5)],
                   K.pbr("haw%d" % (k % 2), (CREAM, (.80, .16, .02))[k % 2], .8), E, smooth=False)
        if sign:
            S = K.empty("hsg", (0, -.10, 2.98), E)
            S.scale = (1.22, 1, 1.35)
            K.prim("cube", "ho", GOLD(), S, loc=(0, .035, 0), scale=(1.16, .03, .30), size=2, bevel=.02)
            tag_plane("hsn", os.path.join(IMG, "s_hotel.png"), 1.10, .26, S).location.y = -.005
        self.open(open_)

    def open(self, k, which=None):
        """Shutters: 0 closed .. 1 against the wall; which(i, j) -> own k."""
        for H, q, i, j in self.SH:
            u = which(i, j) if which else k
            H.location.x = (i - 1) * 1.95 + q * lerp(.40, .47, u)
            H.rotation_euler.z = q * lerp(PI, 0, u) * -1 if u < 1 else 0


def bell(par=None, loc=(0, 0, 0), s=1.):
    """The bell of a reception desk: press it."""
    E = K.empty("bel", loc, par)
    E.scale = (s,) * 3
    K.prim("cylinder", "be", BLACK(), E, loc=(0, 0, .012), radius=.085, depth=.024, vertices=50, bevel=.006)
    V.lathe("be", [(.080, .03), (.078, .045), (.062, .085), (.030, .108), (0, .112)], GOLD(), E, n=60)
    P = K.prim("cylinder", "be", K.pbr("5s", (.75, .78, .80), .15, 1.), E, loc=(0, 0, .125), radius=.012, depth=.030, vertices=20)
    return E, P


def viewsign(old=False, s=1.):
    """«Sea view»: a plate on two short chains."""
    E = K.empty("vsg", (0, 0, 0))
    E.scale = (s,) * 3
    K.prim("cube", "vs", K.pbr("vsw%d" % old, (.70, .66, .54) if old else (.26, .10, .03), .8, bump=.6, bscale=9), E, loc=(0, .026, 0), scale=(.64, .022, .215), size=2, bevel=.014)
    tag_plane("vsp", os.path.join(IMG, "s_view2.png" if old else "s_view.png"), .61, .185, E)
    if old:                                                                              # crusts of salt
        r = random.Random(4)
        for i in range(60):
            a = r.uniform(0, 2 * PI)
            K.prim("cube", "vs", K.pbr("slc", (.95, .93, .86), .3, coat=.5, sss=.2), E, loc=(.63 * max(-1, min(1, 1.3 * math.cos(a))), r.uniform(-.02, .04), .21 * max(-1, min(1, 1.3 * math.sin(a)))), rot=(r.random(), r.random(), r.random()), scale=(r.uniform(.010, .030),) * 3, size=2)
    return E


def rowboat(loc=(0, 0, 0), rot=(0, 0, 0), s=1., col=(.02, .28, .28)):
    """A little fishing boat."""
    E = K.empty("rbt", loc)
    E.rotation_euler, E.scale = rot, (s,) * 3
    n, m = 24, 9
    v = []
    for i in range(n + 1):
        x = lerp(-1.15, 1.15, i / n)
        w = .44 * (1 - abs(x / 1.15) ** 2.6) ** .8 + .004
        up = .16 * abs(x / 1.15) ** 2.2
        for j in range(m):
            a = lerp(-1, 1, j / (m - 1))
            v.append((x, w * math.sin(a * PI / 2), up + .40 * (1 - math.cos(a * PI / 2)) * (.6 + .4 * w / .44)))
    o = K.mesh("rb", v, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n) for j in range(m - 1)], K.pbr("rbm%.2f" % col[1], col, .6, bump=.5, bscale=8), E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .035
    cr = K.pbr("rbc", CREAM, .6)
    for q in (0, m - 1):
        K.tube("rb", [v[i * m + q] for i in range(0, n + 1, 2)], .028, cr, E)
    for x in (-.45, .35):
        K.prim("cube", "rb", K.pbr("rbs", (.40, .20, .07), .7, bump=.4, bscale=8), E, loc=(x, 0, .30), scale=(.09, .37, .018), size=2, bevel=.006)
    return E


def bill(par=None, n=5, s=1.):
    """The bill, longer in every scene: a paper roll with lines. set(k) unrolls it."""
    E = K.empty("bil", (0, 0, 0), par)
    E.scale = (s,) * 3
    pp, ik = K.pbr("blp", (.96, .88, .68), .8, sss=.1), K.pbr("bli", (.05, .10, .10), .6)
    o = K.mesh("bi", [(x, 0, -.10 * j) for j in range(n * 2 + 1) for x in (-.11, .11)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n * 2)], pp, E)
    r = random.Random(3)
    LN = [K.prim("cube", "bi", ik, E, loc=(.02 * r.uniform(-1, 1), -.006, -.055 - .045 * j), scale=(r.uniform(.05, .08), .001, .006), size=2) for j in range(int(n * 4.3))]
    K.prim("cylinder", "bi", pp, E, loc=(0, 0, .01), rot=(0, PI / 2, 0), radius=.022, depth=.22, vertices=24)
    v0 = [tuple(w.co) for w in o.data.vertices]

    def set_(t, k=1.):
        f = lambda z: (.05 * math.sin(z * 5 + t * 2.2) * min(1, -z * 1.5))
        co = []
        for x, _, z in v0:
            co += (x, f(z * k), z * k)
        o.data.vertices.foreach_set("co", co)
        o.data.update()
        for j, l in enumerate(LN):
            z = (-.055 - .045 * j) * k
            l.location.y, l.location.z = f(z) - .004, z
    set_(0)
    return E, set_


# ---------------------------------------------------------------- rooms
def room(col=(.88, .66, .30), y=2.6, w=(.09, .08, .06), light=1., tgt=(0, .3, 1.), win=(), low=True):
    """A room of the hotel: plaster, a turquoise skirting, windows full of light at win = [x]."""
    K.world(w, 1)
    K.mesh("rwl", [(-14, y, -1), (14, y, -1), (14, y, 8), (-14, y, 8)], [(0, 1, 2, 3)], K.pbr("rwl", col, .9, bump=.15, bscale=26, col2=tuple(.88 * q for q in col), cscale=1.5), None, smooth=False)
    if low:
        K.prim("cube", "rsk", K.pbr("rsk", TURQ, .6, coat=.2), None, loc=(0, y - .03, .42), scale=(14, .03, .42), size=2)
        K.prim("cube", "rsk", K.pbr("rsl", CREAM, .6), None, loc=(0, y - .05, .86), scale=(14, .045, .035), size=2, bevel=.01)
    for x in win:
        K.prim("cube", "rwn", K.pbr("wng", (1, .9, .6), .3, emit=(1, .82, .46), es=1.5), None, loc=(x, y - .02, 1.95), scale=(.46, .02, .72), size=2)
        for a, b, c, d in ((x, 1.95, .025, .72), (x, 2.12, .46, .022), (x - .49, 1.95, .05, .80), (x + .49, 1.95, .05, .80), (x, 1.19, .56, .05), (x, 2.71, .56, .05)):
            K.prim("cube", "rwn", K.pbr("rsl", CREAM, .6), None, loc=(a, y - .06, b), scale=(c, .035, d), size=2, bevel=.008)
        for q in (-1, 1):
            K.prim("cube", "rwn", K.pbr("htq", TURQ, .5, coat=.2, bump=.2, bscale=20), None, loc=(x + q * .73, y - .05, 1.95), scale=(.18, .03, .74), size=2, bevel=.01)
    for loc, p, c, s in (((-3, -4, 4), 260, (1, .85, .60), 2.), ((3.5, -2.4, 2.8), 105, (.45, .88, .82), 1.8), ((.8, y - 1.5, 4.2), 130, (1, .80, .50), 1.6)):
        K.light("AREA", loc, p * light, c, s, tgt).visible_glossy = False


def desk(loc=(0, 0, 0), w=1.25, h=.86):
    """The reception desk."""
    E = K.empty("dsk", loc)
    wd, dk = K.pbr("dkw", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6, col2=(.22, .075, .025), cscale=2.), K.pbr("dkt", (.18, .06, .025), .25, coat=.8)
    K.prim("cube", "dk", wd, E, loc=(0, 0, h / 2), scale=(w, .30, h / 2), size=2, bevel=.02)
    for x in np.linspace(-w * .72, w * .72, 4):
        K.prim("cube", "dk", dk, E, loc=(x, -.30, h * .48), scale=(w * .20, .012, h * .34), size=2, bevel=.01)
    K.prim("cube", "dk", dk, E, loc=(0, 0, h + .02), scale=(w + .08, .37, .03), size=2, bevel=.015)
    K.prim("cube", "dk", GOLD(), E, loc=(0, -.31, .05), scale=(w, .012, .035), size=2)
    return E


def key(par=None, s=1.):
    """A room key with a heavy red drop."""
    E = K.empty("key", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("torus", "ky", GOLD(), E, loc=(0, 0, -.03), rot=(PI / 2, 0, 0), major_radius=.032, minor_radius=.009, major_segments=30)
    K.prim("cylinder", "ky", GOLD(), E, loc=(0, 0, -.12), radius=.008, depth=.13, vertices=14)
    for z in (-.165, -.140):
        K.prim("cube", "ky", GOLD(), E, loc=(.018, 0, z), scale=(.016, .004, .008), size=2)
    K.prim("uv_sphere", "ky", K.pbr("kyr", RED, .3, coat=.7), E, loc=(-.05, 0, -.12), scale=(.030, .030, .050), segments=20, ring_count=14)
    K.tube("ky", [(-.01, 0, -.01), (-.04, 0, -.03), (-.05, 0, -.07)], .004, GOLD(), E)
    return E


def parasol(loc=(0, 0, 0), h=1.9, r=.95, a=(.90, .52, .05), b=CREAM, tilt=(0, 0), par=None):
    """A beach umbrella in two colours."""
    E = K.empty("prs", loc, par)
    E.rotation_euler = (tilt[0], tilt[1], 0)
    K.tube("ps", [(0, 0, 0), (0, 0, h * .5), (0, 0, h)], .020, K.pbr("rsl", CREAM, .6), E)
    for i in range(12):
        v = [(0, 0, h + .02)]
        for j in range(1, 6):
            q = j / 5
            for k in (0, 1):
                an = 2 * PI * (i + k) / 12
                v.append((r * q * math.cos(an), r * q * math.sin(an), h + .02 - .34 * r * q ** 2))
        f = [(0, 1, 2)] + [(1 + 2 * j, 3 + 2 * j, 4 + 2 * j, 2 + 2 * j) for j in range(4)]
        K.mesh("ps", v, f, K.pbr("psm%d%.2f" % (i % 2, a[0]), (a, b)[i % 2], .8, sss=.2), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    K.prim("uv_sphere", "ps", GOLD(), E, loc=(0, 0, h + .05), radius=.03, segments=16, ring_count=10)
    return E


def ledge(yaw=0., slope=.62, w=1.5, n=26, step=.42, seed=1, H=14.):
    """A staircase cut into the wall of the old sea: it goes down to the right (+x). Returns z(x) of the tread and the empty that holds it all."""
    E = K.empty("ldg", (0, 0, 0))
    E.rotation_euler.z = yaw
    rise = step * slope
    zf = lambda x: -rise * math.floor(x / step + .5)
    st = K.pbr("ldm", (.70, .46, .22), .95, bump=.8, bscale=6, col2=(.52, .28, .11), cscale=1.2)
    r = random.Random(seed)
    for i in range(-n, n + 1):
        x = i * step
        K.prim("cube", "ld", st, E, loc=(x, .0 + r.uniform(-.03, .03), zf(x) - .42), rot=(0, r.uniform(-.015, .015), r.uniform(-.02, .02)), scale=(step / 2 + .012, w / 2, .42), size=2, bevel=.03)
    N, M = 170, 90                                                                       # the wall behind, the drop in front
    for nm, y0, sg in (("bk", w / 2 - .05, 1), ("fr", -w / 2 + .08, -1)):
        v = []
        for j in range(M):
            for i in range(N):
                X = lerp(-n * step, n * step, i / (N - 1))
                base = -rise * X / step
                if sg > 0:
                    Z = base - 1. + H * j / (M - 1)
                    Y = y0 + .18 * (Z - base) + .8 * K.fbm(X * .5, Z * .5, seed, 5) * seg(Z - base, .0, 1.4) + .20 * math.sin(Z * 5.2) * seg(Z - base, .1, .8)
                else:
                    Z = base - .05 - H * j / (M - 1)
                    Y = y0 - .16 * (base - Z) + .7 * K.fbm(X * .5, Z * .5, seed + 7, 5) * seg(base - Z, .0, 1.4) + .18 * math.sin(Z * 5.2) * seg(base - Z, .3, 1.)
                v.append((X, Y, Z))
        f = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M - 1) for i in range(N - 1)]
        o = K.mesh("lw", v, f if sg > 0 else [q[::-1] for q in f], TB.painted("lwm" + nm, .95, .8, 3.), E)
        TB.paint(o, lambda c, nn: strata(c.z * 1., c.x, c.y, .85))
    sh = K.pbr("shl", (.96, .84, .60), .4, coat=.4, sss=.2)                              # shells in the wall
    for i in range(46):
        X, d = r.uniform(-n * step * .6, n * step * .6), r.uniform(.2, 3.4)
        Z = -rise * X / step + d
        Y = w / 2 - .05 + .18 * d + .8 * K.fbm(X * .5, Z * .5, seed, 5) * seg(d, .0, 1.4) + .20 * math.sin(Z * 5.2) * seg(d, .1, .8)
        a = r.uniform(0, 6.28)
        s = r.uniform(.05, .13)
        for k in range(5):
            b = a + (k - 2) * .30
            K.tube("ls", [(X, Y - .02, Z), (X + s * .6 * math.cos(b), Y - .06, Z + s * .6 * math.sin(b)), (X + s * math.cos(b), Y - .03, Z + s * math.sin(b))], .017 * s / .1, sh, E, [.6, 1.1, .8])
    return zf, E


# ---------------------------------------------------------------- the thirsty guest
class Sun:
    """The Sun as a lady guest: a glowing ball, turning flames, big lashes, a straw hat with a red band. Looks at -y. set() poses her."""

    def __init__(self, loc=(0, 0, 0), s=1., hat=True, es=.85):
        R = self.R = K.empty("sun", loc)
        R.scale = (s,) * 3
        self.m = K.pbr("sum", (1, .50, .04), .55, emit=(1, .36, .01), es=es, sss=.2)
        K.prim("uv_sphere", "su", self.m, R, segments=90, ring_count=60, radius=1.)
        F = self.F = K.empty("suf", (0, .10, 0), R)
        fm = K.pbr("suf", (1, .26, .02), .6, emit=(1, .18, .005), es=es)
        self.fl = []
        for i in range(18):
            a = 2 * PI * i / 18
            A = K.empty("sua", (0, 0, 0), F)
            A.rotation_euler.y = a
            L = .42 if i % 2 else .26
            K.tube("su", [(0, 0, .96), (.06, 0, 1.06 + L * .4), (-.02, 0, 1.04 + L)], .13, fm, A, [1.1, .7, .05])
            self.fl.append(A)
        self.eyes = Z5.eyes(R, .21, .31, -.90, .18)
        lm = K.pbr("sul", (.10, .03, .01), .6)
        for q in (-1, 1):
            for k in range(4):
                a = lerp(.15, 1.05, k / 3)
                p = Vector((q * (.31 + .20 * math.sin(a)), -.93, .18 + .20 * math.cos(a)))
                d = Vector((q * math.sin(a), -.45, math.cos(a)))
                K.tube("su", [p, p + d * .07, p + d * .13 + Vector((q * .02, 0, .01))], .014, lm, R, [1.2, .9, .2])
            K.prim("uv_sphere", "su", K.pbr("suc", (.95, .20, .02), .6, emit=(1, .16, .01), es=.8), R, loc=(q * .56, -.80, -.12), scale=(.13, .05, .09), segments=30, ring_count=18)
        self.mo = K.prim("uv_sphere", "su", K.pbr("sumo", (.26, .03, .005), .5), R, loc=(0, -.955, -.27), scale=(.10, .05, .03), segments=36, ring_count=20)
        self.lp = K.prim("torus", "su", K.pbr("sulp", (.75, .06, .01), .3, coat=.8), R, loc=(0, -.96, -.27), rot=(PI / 2, 0, 0), major_radius=.11, minor_radius=.028, major_segments=50)
        self.H = K.empty("suh", (.10, .0, .80), R)
        if hat:
            st = K.pbr("sust", (.90, .62, .22), .85, bump=.8, bscale=40)
            V.lathe("su", [(0, .44), (.36, .40), (.46, .26), (.50, .04), (.98, -.10), (1.0, -.07), (.52, .08)], st, self.H, n=80, wave=.03)
            K.prim("torus", "su", K.pbr("prt", RED, .55), self.H, loc=(0, 0, .09), major_radius=.50, minor_radius=.045, major_segments=70)
            self.H.rotation_euler = (.12, .22, 0)

    def set(self, t, look=(0, 0), wide=0., mouth=.3, blink=9., spin=.25, tilt=0., yaw=0., nod=0., fire=1.):
        self.R.rotation_euler = (nod, tilt, yaw)
        self.F.rotation_euler.y = t * spin
        for i, A in enumerate(self.fl):
            A.scale.z = (1 + .10 * math.sin(t * 7 + i * 2.4)) * (.72 + .28 * fire)
        Z5.look(self.eyes, look[0], look[1], .21, blink, wide)
        self.mo.scale = (.06 + .06 * mouth, .05, .015 + .10 * mouth)
        self.lp.scale = (.62 + .55 * mouth, .25 + .95 * mouth, 1)


def straw(pts, r=.05, name="strw"):
    """A drinking straw along points, with red rings. Returns the objects."""
    o = [K.tube(name, pts, r, K.pbr("stw", CREAM, .35, coat=.5), None)]
    P = [Vector(p) for p in pts]
    L = [0.]
    for a, b in zip(P, P[1:]):
        L.append(L[-1] + (b - a).length)
    rd = K.pbr("prt", RED, .55)
    n = max(2, int(L[-1] / (r * 6)))
    for i in range(n):
        s = L[-1] * (i + .5) / n
        k = max(j for j in range(len(P) - 1) if L[j] <= s)
        d = (P[k + 1] - P[k])
        q = K.prim("cylinder", name, rd, None, loc=P[k] + d * ((s - L[k]) / d.length), radius=r * 1.04, depth=r * 2.4, vertices=30)
        q.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        o.append(q)
    return o


# ---------------------------------------------------------------- guests on foot
class Elephant:
    """A round elephant, 1.9 high at the shoulder, facing -y. The trunk follows points; pose(walk=phase)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., col=(.40, .30, .24), towel=True):
        E = self.E = K.empty("ele", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        sk = self.sk = K.pbr("elk%.2f" % col[0], col, .85, bump=1., bscale=9., col2=tuple(.72 * c for c in col), cscale=1.6, sss=.1)
        ir = K.pbr("eli", (.72, .36, .24), .8, bump=.4, bscale=12, sss=.2)
        B = self.B = K.empty("eb", (0, 0, 1.25), E)
        K.prim("ico_sphere", "el", sk, B, loc=(0, .12, .10), scale=(.66, .98, .68), subdivisions=5)
        K.prim("ico_sphere", "el", sk, B, loc=(0, -.42, .16), scale=(.58, .58, .60), subdivisions=5)
        self.legs = []
        for x, y in ((-.36, -.50), (.36, -.50), (-.36, .66), (.36, .66)):
            A = K.empty("la", (x, y, -.10), B)
            K.tube("el", [(0, 0, .15), (0, 0, -.45), (0, -.02, -1.10)], .215, sk, A, [1.2, .95, 1.])
            K.prim("cylinder", "el", sk, A, loc=(0, -.02, -1.09), radius=.235, depth=.12, vertices=40, bevel=.05)
            for k in range(3):
                K.prim("uv_sphere", "el", K.pbr("eln", CREAM, .5), A, loc=(.10 * (k - 1), -.23, -1.10), scale=(.045, .03, .04), segments=14, ring_count=10)
            self.legs.append(A)
        H = self.H = K.empty("eh", (0, -.98, .52), B)
        K.prim("ico_sphere", "el", sk, H, loc=(0, 0, 0), scale=(.44, .44, .50), subdivisions=5)
        K.prim("ico_sphere", "el", sk, H, loc=(0, .10, .22), scale=(.38, .34, .34), subdivisions=5)
        self.ears = []
        for q in (-1, 1):
            A = K.empty("ee", (q * .36, .10, .12), H)
            n = 26
            P = [(q * (.42 + .44 * math.cos(2 * PI * i / n)) * (1 + .06 * math.sin(i * 1.7)), .02, -.10 + .50 * math.sin(2 * PI * i / n) - .10 * math.cos(2 * PI * i / n)) for i in range(n)]
            o = K.mesh("el", [(q * .36, -.05, -.08)] + P, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], sk, A)
            o.modifiers.new("t", "SOLIDIFY").thickness = .05
            K.mesh("el", [(q * .36, -.10, -.08)] + [(q * .36 + (x - q * .36) * .74, -.045, -.08 + (z + .08) * .74) for x, _, z in P], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], ir, A)
            self.ears.append((A, q))
            K.tube("el", [(q * .22, -.36, -.22), (q * .27, -.62, -.34), (q * .26, -.86, -.22)], .055, K.pbr("elt", (.95, .88, .70), .3, coat=.5), H, [1.2, .9, .2])
        self.eyes = Z5.eyes(H, .085, .20, -.385, .10)
        self.m = 14
        self.nt = 26
        m, nt = self.m, self.nt
        self.tr = K.mesh("elt", [(0, 0, 0)] * (nt * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(nt - 1) for i in range(m)] + [tuple(range((nt - 1) * m, nt * m))], sk, H)
        self.T = K.empty("et", (0, 1.06, .20), B)
        K.tube("el", [(0, 0, 0), (0, .10, -.30), (0, .08, -.62)], .035, sk, self.T, [1.2, .8, .7])
        K.prim("ico_sphere", "el", K.pbr("elh", (.06, .03, .02), .9), self.T, loc=(0, .08, -.68), scale=(.05, .05, .10), subdivisions=3)
        if towel:
            K.prim("uv_sphere", "el", K.pbr("prt", RED, .55), B, loc=(0, .15, .14), scale=(.69, .42, .70), segments=50, ring_count=30)
            for y in (-.17, .47):
                K.prim("torus", "el", GOLD(), B, loc=(0, y, .13), rot=(PI / 2, 0, 0), scale=(1, 1.03, 1), major_radius=.645, minor_radius=.025, major_segments=70)

    def pose(self, t, walk=0., look=(0, 0), wide=0., blink=9., trunk=None, nod=0., yaw=0., flap=.3):
        """walk = phase of the step; trunk = four points of a curve in the head's space."""
        for A, p in zip(self.legs, (0, PI, PI * .75, PI * 1.75)):
            A.rotation_euler.x = .42 * math.sin(walk + p) * (walk != 0)
        self.B.location.z = 1.25 + .03 * abs(math.sin(walk))
        self.B.rotation_euler = (0, .03 * math.sin(walk), 0)
        self.H.rotation_euler = (nod, 0, yaw)
        for A, q in self.ears:
            A.rotation_euler.z = q * (.45 - flap * (.5 + .5 * math.sin(t * 5)))
        self.T.rotation_euler.y = .4 * math.sin(t * 4)
        Z5.look(self.eyes, look[0], look[1], .085, blink, wide)
        P = [Vector(p) for p in (trunk or ((0, -.36, -.08), (0, -.72, -.45), (.10 * math.sin(t * 2), -.62, -1.0), (.16 * math.sin(t * 2 - .6), -.80, -1.30)))]
        co = []
        for j in range(self.nt):
            f = j / (self.nt - 1)
            g = 1 - f
            c = P[0] * g ** 3 + P[1] * 3 * g * g * f + P[2] * 3 * g * f * f + P[3] * f ** 3
            d = ((P[1] - P[0]) * 3 * g * g + (P[2] - P[1]) * 6 * g * f + (P[3] - P[2]) * 3 * f * f).normalized()
            sd = Vector((1, 0, 0))
            up = sd.cross(d).normalized()
            r = lerp(.185, .075, f ** .8) * (1 + .05 * math.sin(f * 60))
            for i in range(self.m):
                a = 2 * PI * i / self.m
                co += (c + sd * (r * math.cos(a)) + up * (r * math.sin(a)))[:]
        self.tr.data.vertices.foreach_set("co", co)
        self.tr.data.update()
        self.tip = P[3]


class Goat:
    """Myotragus: a small, stout goat with two short horns and both eyes in front. .50 at the shoulder with s = 1; faces -y."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., col=(.52, .27, .10)):
        E = self.E = K.empty("goa", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        fu = K.pbr("gof%.2f" % col[0], col, .95, bump=1.2, bscale=34, col2=tuple(.62 * c for c in col), cscale=4., sss=.1)
        cr = K.pbr("goc", (.94, .84, .62), .9, bump=1., bscale=34)
        B = self.B = K.empty("gb", (0, 0, .36), E)
        K.prim("ico_sphere", "go", fu, B, loc=(0, .04, .02), scale=(.165, .27, .165), subdivisions=5)
        K.prim("ico_sphere", "go", cr, B, loc=(0, .02, -.05), scale=(.140, .235, .125), subdivisions=5)
        self.legs = []
        for x, y in ((-.09, -.13), (.09, -.13), (-.09, .20), (.09, .20)):
            A = K.empty("gl", (x, y, -.06), B)
            K.tube("go", [(0, 0, .04), (0, 0, -.14), (0, -.01, -.27)], .036, fu, A, [1.5, 1, .9])
            K.prim("cylinder", "go", K.pbr("goh", (.05, .03, .02), .5), A, loc=(0, -.012, -.275), radius=.038, depth=.05, vertices=24, bevel=.01)
            self.legs.append(A)
        H = self.H = K.empty("gh", (0, -.28, .22), B)
        K.tube("go", [(0, .16, -.14), (0, .06, -.04), (0, 0, 0)], .085, fu, H, [1.2, 1, .9])
        K.prim("ico_sphere", "go", fu, H, loc=(0, -.02, .03), scale=(.105, .11, .105), subdivisions=5)
        K.prim("ico_sphere", "go", cr, H, loc=(0, -.125, -.025), scale=(.066, .080, .058), subdivisions=4)
        K.prim("ico_sphere", "go", K.pbr("goh", (.05, .03, .02), .5), H, loc=(0, -.198, .0), scale=(.030, .018, .020), subdivisions=3)
        self.mo = K.prim("uv_sphere", "go", K.pbr("sumo", (.26, .03, .005), .5), H, loc=(0, -.192, -.045), scale=(.022, .012, .006), segments=18, ring_count=12)
        for q in (-1, 1):
            K.tube("go", [(q * .045, .02, .11), (q * .055, .05, .18), (q * .062, .10, .225)], .024, K.pbr("gor", (.62, .50, .30), .6, bump=.8, bscale=40), H, [1.2, .9, .3])
            e = K.prim("ico_sphere", "go", fu, H, loc=(q * .135, .03, .055), rot=(0, q * .3, 0), scale=(.055, .018, .028), subdivisions=3)
        self.eyes = Z5.eyes(H, .040, .043, -.098, .055)
        self.T = K.prim("ico_sphere", "go", cr, B, loc=(0, .31, .10), scale=(.03, .05, .04), subdivisions=3)

    def pose(self, t, walk=0., look=(0, 0), wide=0., blink=9., nod=0., yaw=0., mouth=0., hop=0., tilt=0.):
        for A, p in zip(self.legs, (0, PI, PI, 0)):
            A.rotation_euler.x = .55 * math.sin(walk + p) * (walk != 0)
        self.B.location.z = .36 + hop
        self.H.rotation_euler = (nod, tilt, yaw)
        self.T.rotation_euler.z = .7 * math.sin(t * 14)
        Z5.look(self.eyes, look[0], look[1], .040, blink, wide)
        self.mo.scale = (.022, .012, .005 + .016 * mouth)


# ---------------------------------------------------------------- the wall of water
class Breaker:
    """A wall of water that rolls towards -y (turn .E for other ways). h = height, w = width. move(t, k): k = how much it stands up."""
    PR = ((9, .70), (5, .86), (2.2, .97), (.9, 1.05), (.2, 1.09), (-.34, 1.03), (-.66, .84), (-.60, .74), (-.30, .72), (.02, .56), (.10, .36), (-.06, .17), (-.50, .05), (-1.5, .0), (-2.6, -.02))

    def __init__(self, loc=(0, 0, 0), h=3., w=30., n=150, seed=1, curl=1.):
        E = self.E = K.empty("brk", loc)
        self.h, self.w, self.n = h, w, n
        P = [Vector((0, y * (curl if y < .5 else 1), z)) for y, z in self.PR]
        Q = []
        for i in range(len(P) - 1):
            a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
            for k in range(5):
                f = k / 5
                Q.append(.5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
        Q.append(P[-1])
        self.Q = np.array([(q.y, q.z) for q in Q])
        m = self.m = len(Q)
        self.X = np.linspace(-w / 2, w / 2, n)
        self.o = K.mesh("brk", [(0, 0, 0)] * (n * m), [((j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1, j * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("brw", (.01, .34, .38), .10, coat=1., emit=(0, .26, .28), es=.45, bump=.5, bscale=3., col2=(.02, .50, .50), cscale=.8), E)
        g = np.random.default_rng(seed)                                                   # foam: thousands of small drops in one mesh, thick on the lip, thin threads on the face, a roll at the foot
        N_ = self.N_ = int(min(5200, max(1500, w * 105)))
        kd = self.kd = g.choice(3, N_, p=(.50, .22, .28))
        x = g.uniform(-w / 2, w / 2, N_)
        th = np.sort(g.uniform(-w / 2, w / 2, max(8, int(w * 1.3))))
        self.fx = np.where(kd == 1, th[g.integers(0, len(th), N_)] + g.normal(0, .045 * h, N_), x)
        self.fa, self.fb, self.fc = g.random(N_), g.normal(0, 1, N_), g.random(N_)
        self.fr = h * np.choose(kd, (.008 + .034 * self.fc ** 2.2, .005 + .010 * self.fc, .007 + .023 * self.fc ** 2))
        t_ = K.prim("ico_sphere", "bf", K.pbr("foa", (.92, .98, .94), .8, bump=.6, bscale=14), None, subdivisions=1)
        self.V0 = np.array([v.co[:] for v in t_.data.vertices])
        fc_ = [tuple(p.vertices) for p in t_.data.polygons]
        bpy.data.objects.remove(t_)
        k_ = len(self.V0)
        self.FO = K.mesh("bf", [(0, 0, 0)] * (N_ * k_), [tuple(a + q * k_ for a in f) for q in range(N_) for f in fc_], K.pbr("fob", (.92, .98, .94), .8, emit=(.80, .95, .90), es=.30), E)
        self.sd = seed

    def crest(self, x, t):
        return .10 * math.sin(x * 1.1 + t * 1.3 + self.sd) + .06 * math.sin(x * 2.7 - t * 2.1)

    def move(self, t, k=1.):
        h = self.h
        X, Q = self.X, self.Q
        c = .10 * np.sin(X * 1.1 + t * 1.3 + self.sd) + .06 * np.sin(X * 2.7 - t * 2.1)
        Y = Q[:, 0][:, None] * h + h * (.35 * c[None, :]) * (Q[:, 1][:, None] > .3) + .06 * h * np.sin(X[None, :] * 1.9 + Q[:, 1][:, None] * 9 - t * 5) * .5
        Z = Q[:, 1][:, None] * h * k * (1 + c[None, :])
        XX = np.broadcast_to(X[None, :], Y.shape)
        self.o.data.vertices.foreach_set("co", np.stack([XX, Y, Z], -1).astype(np.float32).ravel())
        self.o.data.update()
        x, kd = self.fx, self.kd
        cr = .10 * np.sin(x * 1.1 + t * 1.3 + self.sd) + .06 * np.sin(x * 2.7 - t * 2.1)
        f = (t * np.choose(kd, (.8, .45, 1.3)) + self.fa) % 1
        s = np.sin(PI * f) ** .5
        zq = np.choose(kd, (1.06 - .22 * f * f + .05 * self.fb, .16 + .78 * (1 - f), .02 + .15 * np.abs(self.fb) * np.sin(PI * f)))
        yq = np.interp(np.clip(zq, .0, .72), (.0, .05, .17, .36, .56, .72), (-1.0, -.50, -.06, .10, .02, -.30))      # on the hollow face
        yq = np.choose(kd, (-.40 - .34 * f + .07 * self.fb, yq - .015, -.45 - .75 * f + .10 * self.fb))
        P = np.stack([x + .02 * h * self.fb, h * (yq + .35 * cr * (zq > .3)) + .03 * h * np.sin(x * 1.9 + zq * 9 - t * 5), h * k * zq * (1 + cr)], -1)
        self.FO.data.vertices.foreach_set("co", (P[:, None, :] + self.V0[None] * (self.fr * s + .0002)[:, None, None]).astype(np.float32).ravel())
        self.FO.data.update()
