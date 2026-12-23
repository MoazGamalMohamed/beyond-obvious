"""Kit of film 11: a golden wood of aspens with brass numbers, a census clerk with a visor and a stamp, his friend with a mustard scarf, a mole who drives, deer, a mammoth, and the roots under all of them."""
import math
import os
import random

import bpy
import cast as C
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import sea5 as Z5
import space3 as S3
import tambora as TB
import villa as V
from f1015_sign import aspens, falling, wood
from mathutils import Matrix, Vector
from sea4 import tag_plane

PI = math.pi
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
seg, ease, lerp = K.seg, K.ease, K.lerp
CREAM, RED = H_.CREAM, H_.RED
GOLD, BLACK = H_.GOLD, H_.BLACK
WOOD = lambda: K.pbr("gwd", (.42, .20, .07), .6, coat=.2, bump=.5, bscale=7, col2=(.30, .13, .045), cscale=5)
PAPER = lambda: K.pbr("ppr", (.94, .89, .74), .85, bump=.15, bscale=60)
INK = lambda: K.pbr("inkk", (.05, .04, .035), .8)


# ---------------------------------------------------------------- the two
def burghi():
    """Burghi the census clerk: a green visor, black sleeve garters, a pencil behind the ear, a stamp on a chain."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    gr = K.pbr("vsr", (.02, .30, .10), .12, coat=1., alpha=.82, emit=(.01, .22, .06), es=.25)
    bd = K.pbr("vsb", (.05, .10, .05), .6, bump=.3, bscale=60)
    E = K.empty("vis", (0, .015, .385), H)
    E.scale = (.86, .90, 1)
    E.rotation_euler.x = -.16
    n = 40
    P = [(.292 * math.cos(2 * PI * i / n), .262 * math.sin(2 * PI * i / n), 0) for i in range(n + 1)]
    K.tube("vb", P, .026, bd, E)
    v, f, m = [], [], 26
    for j in range(7):
        q = j / 6
        for i in range(m):
            a = lerp(-PI + .22, -.22, i / (m - 1))
            r = 1 + .62 * q * math.sin(-a) ** .6
            v.append((.292 * math.cos(a) * (1 + .10 * q), .262 * math.sin(a) * r - .02 * q, -.015 - .055 * q ** 1.4 + .05 * q * (1 - math.sin(-a))))
    f = [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(6) for i in range(m - 1)]
    K.mesh("vb", v, f, gr, E).modifiers.new("t", "SOLIDIFY").thickness = .010
    PC = K.empty("pnc", (.315, .02, .16), H)
    PC.rotation_euler = (1.25, 0, .10)
    K.prim("cylinder", "pc", K.pbr("pcy", (.92, .56, .05), .5, coat=.4), PC, loc=(0, 0, 0), radius=.018, depth=.34, vertices=6)
    K.prim("cone", "pc", K.pbr("pcw", (.86, .62, .36), .8), PC, loc=(0, 0, .19), radius1=.018, radius2=.003, depth=.05, vertices=12)
    K.prim("cylinder", "pc", K.pbr("prt", RED, .55), PC, loc=(0, 0, -.185), radius=.0185, depth=.03, vertices=16)
    for s in (-1, 1):
        A = bpy.data.objects["b_arm.%d" % s]
        K.prim("torus", "ga", BLACK(), A, loc=(0, 0, -.10), major_radius=.052, minor_radius=.016, major_segments=30)
    K.tube("chn", [(-.13, -.20, .40), (-.06, -.27, .20), (.02, -.285, .10)], .008, GOLD(), B)
    S = K.empty("stm", (.03, -.295, .06), B)
    V.lathe("st", [(0, -.10), (.045, -.10), (.045, -.07), (.018, -.05), (.016, -.01), (.030, .02), (.026, .05), (0, .055)], WOOD(), S, n=30)
    K.prim("cylinder", "st", K.pbr("prt", RED, .55), S, loc=(0, 0, -.106), radius=.043, depth=.012, vertices=30)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the field: a brown coat, dark trousers, a mustard scarf whose end flies. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_cot", (.23, .085, .03), .8, bump=.4, bscale=60), K.pbr("z_trd", (.045, .06, .05), .8, bump=.2, bscale=70)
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
    sc = K.pbr("scf", (.86, .47, .03), .95, bump=1.1, bscale=55, col2=(.70, .33, .02), cscale=14, sss=.1)
    n = 40
    K.tube("zs", [(.098 * math.cos(2 * PI * i / n), .100 * math.sin(2 * PI * i / n) + .004, .012 * math.sin(4 * PI * i / n)) for i in range(n + 1)], .040, sc, E)
    K.tube("zs", [(.105 * math.cos(2 * PI * i / n), .108 * math.sin(2 * PI * i / n) + .002, -.042 + .010 * math.cos(4 * PI * i / n)) for i in range(n + 1)], .036, sc, E)
    K.tube("zs", [(.045, -.105, -.03), (.070, -.150, -.12), (.075, -.158, -.24), (.080, -.150, -.36)], .034, sc, E, [.9, 1., 1.05, 1.1])
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, .012, 1.490)))
    return z


# ---------------------------------------------------------------- the wood
def light(look="gold", sunx=1., far=44):
    """Air of the wood. gold | dusk | night | winter | spring."""
    D = dict(gold=([(0, (.98, .70, .34)), (.15, (.98, .76, .40)), (.20, (.20, .74, .60)), (.32, (.08, .50, .56)), (1, (.02, .22, .32))], (.08, .17, .18), 4.4, (1, .80, .47), 300, (1, .84, .55)),
             dusk=([(0, (.98, .42, .10)), (.15, (.98, .44, .10)), (.20, (.62, .36, .16)), (.32, (.05, .24, .28)), (1, (.01, .07, .10))], (.04, .08, .09), 2.4, (1, .55, .22), 200, (1, .76, .46)),
             night=([(0, (.06, .17, .16)), (.15, (.05, .16, .15)), (.32, (.012, .06, .07)), (1, (.003, .015, .025))], (.012, .02, .02), .9, (.45, .85, .78), 70, (.65, .95, .85)),
             winter=([(0, (.98, .78, .50)), (.15, (.98, .80, .54)), (.20, (.70, .82, .76)), (.32, (.20, .54, .62)), (1, (.05, .28, .40))], (.12, .14, .13), 2.8, (1, .80, .54), 190, (1, .92, .78)),
             spring=([(0, (.96, .88, .52)), (.15, (.94, .88, .54)), (.20, (.20, .80, .62)), (.32, (.08, .52, .58)), (1, (.02, .26, .36))], (.11, .12, .06), 3.2, (1, .88, .58), 210, (1, .92, .70)))[look]
    K.world(D[1], 1)
    q = far / 44
    H_.gradient((0, far, -12 * q), (240 * q, 180 * q), [(c[0] * (.5 if c[0] < 1 else 1), c[1]) for c in D[0]], 1.)
    K.light("SUN", (0, 0, 9), D[2], D[3], .03, None).rotation_euler = (-.66, .75 * sunx, 0)
    K.light("AREA", (-2.8 * sunx, -4.2, 3.6), D[4], D[5], 2.4, (0, .6, 1.2)).visible_glossy = False


def ground(look="gold", size=(90, 60), y=22, amp=.10, z=0.):
    """The floor of the wood; flat near the actors."""
    c = dict(gold=((.62, .36, .05), (.34, .30, .05)), dusk=((.50, .26, .05), (.24, .20, .05)), night=((.05, .10, .06), (.03, .06, .04)), winter=((.88, .90, .84), (.70, .78, .74)), spring=((.22, .38, .05), (.36, .44, .07)))[look]
    o = K.terrain("gr", K.pbr("grd" + look, c[0], .95, bump=1. if look != "winter" else .4, bscale=6., col2=c[1], cscale=.6), size, 170, lambda x, y_: amp * K.fbm(x * .5, y_ * .5, 2, 4) * seg(math.hypot(x, y_ + y - 1), 1.5, 5))
    o.location = (0, y, z)
    return o


def number(txt, loc, s=1., par=None):
    """A brass plate with a house number."""
    E = K.empty("pt", loc, par)
    E.scale = (s,) * 3
    w = .10 + .055 * len(txt)
    K.prim("cube", "pt", GOLD(), E, scale=(w, .012, .105), size=2, bevel=.02)
    K.prim("cube", "pt", K.pbr("cre", CREAM, .6), E, loc=(0, -.006, 0), scale=(w - .02, .012, .085), size=2, bevel=.015)
    V.digits(txt, INK(), .21, .006, .002, E, (0, -.024, -.055))
    return E


def rows(seed=1, xs=(-3.4, -2.2, -1.05, .15, 1.3, 2.5, 3.6), y=1.0, back=150, h=(5.4, 6.8), leaves=1.4, col="gold", far=True):
    """A street of trunks near the actors and a wood behind. Returns [(x, y, 0, h)] of the near ones."""
    q = random.Random(seed)
    P = [(x + q.uniform(-.12, .12), y + q.uniform(-.12, .22), 0, q.uniform(*h)) for x in xs]
    P2 = [(q.uniform(-6, 6), y + 1.4 + 2.4 * q.random(), 0, q.uniform(*h)) for _ in range(9)]
    o = aspens(P + P2, leaves > 0, seed, max(.2, leaves))
    if far:
        wood(seed + 50, back, 17, y + 4.4, 34, (5, 8), None, .8)
    return P


def tint(col=(.24, .46, .05), col2=(.50, .66, .12), glow=.12):
    """Give every aspen and falling leaf that is already in the scene the green of spring; call it last."""
    m = K.pbr("grs", col, .55, sss=.3, emit=tuple(.8 * c for c in col), es=glow, col2=col2, cscale=5)
    for o in bpy.data.objects:
        for sl in o.material_slots:
            if sl.material and sl.material.name.startswith("asg"):
                sl.material = m


# ---------------------------------------------------------------- the office
def sheet(w=.21, h=.297, par=None, loc=(0, 0, 0), rot=(0, 0, 0), lines=6, stamp=None):
    """A form: boxes and lines, optionally a round red stamp."""
    E = K.empty("sh", loc, par)
    E.rotation_euler = rot
    K.prim("cube", "sh", PAPER(), E, scale=(w / 2, .002, h / 2), size=2)
    for i in range(lines):
        z = h * (.34 - .72 * i / max(1, lines - 1))
        K.prim("cube", "sh", INK(), E, loc=(-.04 * w, -.003, z), scale=(w * (.32 if i % 2 else .26), .0012, h * .008), size=2)
        K.prim("cube", "sh", K.pbr("frb", (.10, .30, .26), .8), E, loc=(w * .37, -.003, z), scale=(w * .045, .0012, w * .045), size=2)
    if stamp:
        K.prim("torus", "sh", K.pbr("prt", RED, .55), E, loc=(.12 * w, -.004, -.10 * h), rot=(PI / 2, .3, 0), major_radius=w * .20, minor_radius=w * .018, major_segments=40)
        K.prim("cube", "sh", K.pbr("prt", RED, .55), E, loc=(.12 * w, -.004, -.10 * h), rot=(0, .3, 0), scale=(w * .15, .0015, w * .035), size=2)
    return E


def hold(b, E, side, off=(0, -.06, .20), rot=(0, 0, 0)):
    """Keep E upright in Burghi's hand (side 1 = +x hand), turned with him; call after C.act and place."""
    bpy.context.view_layer.update()
    p = bpy.data.objects["b_hand.%d" % side].matrix_world.translation
    a = b.rotation_euler.z
    E.location = (p.x + off[0] * math.cos(a) - off[1] * math.sin(a), p.y + off[0] * math.sin(a) + off[1] * math.cos(a), p.z + off[2])
    E.rotation_euler = (rot[0], rot[1], rot[2] + a)


def tower(loc, n=30, w=.30, seed=1, lean=.0):
    """A pile of forms that should have fallen long ago."""
    q = random.Random(seed)
    E = K.empty("tw", loc)
    x = 0.
    for i in range(n):
        x += q.uniform(-.006, .006) + lean
        K.prim("cube", "tw", K.pbr("ppa%d" % (i % 3), ((.94, .89, .74), (.86, .78, .58), (.96, .92, .82))[i % 3], .9), E, loc=(x, q.uniform(-.008, .008), .016 + .032 * i), rot=(0, 0, q.uniform(-.10, .10)), scale=(w / 2, w * .68, .0145), size=2, bevel=.003)
    return E


def stump(loc=(0, 0, 0), r=.62, h=.78, seed=1):
    """A desk: a cut trunk with year rings."""
    E = K.empty("stp", loc)
    n = 60
    f = lambda a: r * (1 + .05 * math.sin(3 * a + seed) + .035 * math.sin(7 * a))
    v = [(f(2 * PI * i / n) * k, 0, 0) for i in range(0) for k in (1,)]
    for zz, k in ((0, 1.35), (.10 * h, 1.12), (.4 * h, 1.0), (h, .98)):
        v += [(f(2 * PI * i / n) * k * math.cos(2 * PI * i / n), f(2 * PI * i / n) * k * math.sin(2 * PI * i / n), zz) for i in range(n)]
    K.mesh("sp", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)], K.pbr("asb", (.86, .82, .68), .8, bump=.5, bscale=18, col2=(.66, .62, .46), cscale=6), E)
    T = K.mesh("sp", [(0, 0, h)] + [(f(2 * PI * i / n) * .98 * k / 14 * math.cos(2 * PI * i / n), f(2 * PI * i / n) * .98 * k / 14 * math.sin(2 * PI * i / n), h) for k in range(1, 15) for i in range(n)],
               [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + (k - 1) * n + i, 1 + k * n + i, 1 + k * n + (i + 1) % n, 1 + (k - 1) * n + (i + 1) % n) for k in range(1, 14) for i in range(n)], TB.painted("rng", .7, .1, 20.), E)
    TB.paint(T, lambda c, nn: TB.mix((.86, .62, .32), (.56, .32, .12), .5 + .5 * math.sin(math.hypot(c.x, c.y) / r * 70 + 2 * K.fbm(c.x * 3, c.y * 3, 1, 3))))
    for i in range(9):
        a = i * .7 + 3.6
        K.prim("ico_sphere", "sp", INK(), E, loc=(f(a) * .985 * math.cos(a), f(a) * .985 * math.sin(a), h * (.25 + .6 * ((i * .37) % 1))), rot=(0, 0, a + PI / 2), scale=(.07, .012, .018), subdivisions=3)
    return E


def lampdesk(par=None, loc=(0, 0, 0), s=1., watt=14):
    """A brass lamp with a green glass shade."""
    E = K.empty("dl", loc, par)
    E.scale = (s,) * 3
    V.lathe("dl", [(0, 0), (.09, 0), (.09, .018), (.03, .035), (.013, .06), (.013, .30), (0, .30)], GOLD(), E, n=40)
    n = 24
    K.mesh("dl", [(x, .085 * math.cos(PI * i / n), .28 + .075 * math.sin(PI * i / n)) for x in (-.15, .15) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], K.pbr("gsh", (.01, .30, .12), .12, coat=1., emit=(.01, .34, .10), es=.8), E).modifiers.new("t", "SOLIDIFY").thickness = .008
    K.prim("cylinder", "dl", K.pbr("dlb", (1, .8, .5), .5, emit=(1, .74, .36), es=6.), E, loc=(0, 0, .30), rot=(0, PI / 2, 0), radius=.022, depth=.22, vertices=20)
    L = K.light("POINT", (0, 0, 0), watt, (1, .76, .42), .06)
    L.parent, L.location = E, (0, -.02, .25)
    return E


# ---------------------------------------------------------------- under the ground
def roots(P, r=.08, mat=None, seed=1, hairs=6, taper=False):
    """Glowing roots along the paths P (lists of points)."""
    q = random.Random(seed)
    m = mat or K.pbr("rtg", (.95, .52, .08), .5, emit=(1, .46, .04), es=.42)
    m2 = K.pbr("rth", (.80, .34, .06), .6, emit=(1, .36, .04), es=.25)
    for p in P:
        n = len(p)
        K.tube("rt", p, r, m, None, [(lerp(1.25, .7, i / (n - 1)) if not taper else .06 + 1.15 * math.sin(PI * (i + .15) / (n - .7)) ** .6) for i in range(n)])
        for _ in range(hairs):
            a = Vector(p[q.randrange(n)])
            d = Vector((q.gauss(0, 1), q.gauss(0, .5), -abs(q.gauss(0, 1)))).normalized()
            L = q.uniform(.25, .8)
            K.tube("rt", [a, a + d * L * .5 + Vector((q.gauss(0, .06), 0, 0)), a + d * L], r * .30, m2, None, [1.2, .7, .12])


class Mole:
    """The driver: velvet black, big claws, a miner's lamp, and small round spectacles that do not help. Faces -y, sits at z = 0, .8 high."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., glasses=False):
        E = self.E = K.empty("mol", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        fu = K.pbr("mof", (.060, .045, .055), .95, bump=1.3, bscale=60, col2=(.030, .022, .03), cscale=6, sss=.1)
        sk = K.pbr("mos", (.86, .40, .24), .5, sss=.4)
        B = self.B = K.empty("mb", (0, 0, .30), E)
        K.prim("ico_sphere", "mo", fu, B, scale=(.27, .25, .33), subdivisions=5)
        H = self.H = K.empty("mh", (0, -.06, .30), B)
        K.prim("ico_sphere", "mo", fu, H, scale=(.215, .21, .19), subdivisions=5)
        K.tube("mo", [(0, -.12, -.02), (0, -.25, -.03), (0, -.34, .0)], .085, fu, H, [1.2, .85, .5])
        self.eyes = []
        self.N = K.prim("ico_sphere", "mo", sk, H, loc=(0, -.375, .008), scale=(.052, .045, .045), subdivisions=4)
        for q in (-1, 1):
            if glasses:
                K.prim("torus", "mo", GOLD(), H, loc=(q * .075, -.200, .070), rot=(PI / 2 - .2, 0, q * .3), major_radius=.052, minor_radius=.008, major_segments=36)
            E_ = K.empty("me", (q * .078, -.186, .070), H)                                     # two very small bright eyes, and their lids
            K.prim("ico_sphere", "mo", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E_, radius=.020, subdivisions=3)
            K.prim("ico_sphere", "mo", K.pbr("5w", (1, 1, 1), .08, emit=(1, .95, .85), es=.6), E_, loc=(.006, -.017, .008), radius=.006, subdivisions=2)
            C_ = K.tube("mo", [(q * .046, -.196, .066), (q * .078, -.210, .056), (q * .110, -.194, .066)], .009, K.pbr("mol", (.70, .58, .50), .6), H)
            self.eyes.append((E_, C_))
            for k in range(3):
                K.tube("mo", [(q * .03, -.33, -.03), (q * .13, -.36, -.03 + .03 * k), (q * .20, -.34, -.05 + .055 * k)], .0035, K.pbr("mol", (.70, .58, .50), .6), H, [1, .8, .3])
        V.lathe("mo", [(.205, .0), (.225, .008), (.200, .02), (.185, .10), (.10, .155), (0, .165)], K.pbr("mhl", (.90, .52, .03), .35, coat=.8), H, n=50).location = (0, .01, .105)
        LM = K.empty("ml", (0, -.195, .19), H)
        K.prim("cylinder", "mo", GOLD(), LM, rot=(PI / 2, 0, 0), radius=.045, depth=.04, vertices=30, bevel=.006)
        K.prim("cylinder", "mo", K.pbr("mll", (1, .9, .6), .3, emit=(1, .78, .40), es=9.), LM, loc=(0, -.022, 0), rot=(PI / 2, 0, 0), radius=.034, depth=.01, vertices=30)
        self.L = K.light("SPOT", (0, 0, 0), 120, (1, .80, .46), .03, (0, -4, 0), angle=58, blend=.6)
        self.L.parent = LM
        self.L.location, self.L.rotation_euler = (0, -.05, 0), (PI / 2 - .08, 0, PI)
        self.arms = []
        for q in (-1, 1):
            A = K.empty("ma", (q * .22, -.06, .08), B)
            K.tube("mo", [(0, 0, 0), (q * .06, -.09, -.05), (q * .03, -.18, -.04)], .070, fu, A, [1.1, 1, .8])
            K.prim("ico_sphere", "mo", sk, A, loc=(q * .02, -.225, -.035), scale=(.078, .060, .035), subdivisions=4)
            for k in range(4):
                a = (k - 1.5) * .34
                K.tube("mo", [(q * .02 + .05 * math.sin(a), -.265, -.035), (q * .02 + .085 * math.sin(a), -.325, -.050)], .016, K.pbr("clw", (.95, .88, .70), .35, coat=.5), A, [1.1, .25])
            self.arms.append((A, q))
        for q in (-1, 1):
            K.prim("ico_sphere", "mo", sk, E, loc=(q * .13, -.15, .03), scale=(.06, .11, .035), subdivisions=4)

    def pose(self, t, arms=(.3, .3), nod=0., yaw=0., tilt=0., lean=0., hop=0., shut=0.):
        for a, c in self.eyes:
            a.scale, c.scale = ((.001,) * 3, (1, 1, 1)) if shut > .5 else ((1, 1, 1), (.001,) * 3)
        self.B.location.z, self.B.rotation_euler = .30 + hop, (lean, 0, 0)
        self.H.rotation_euler = (nod, tilt, yaw)
        self.N.scale = (.052 * (1 + .12 * math.sin(t * 19)), .045, .045 * (1 - .12 * math.sin(t * 19)))
        for (A, q), a in zip(self.arms, arms):
            A.rotation_euler = (-a, 0, 0)


# ---------------------------------------------------------------- those who come at night, and one who came long ago
class Deer:
    """A mule deer: ears like spoons, thin legs, a pale mask, very large eyes. 1.05 at the shoulder with s = 1; faces -y."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., antlers=True, col=(.46, .24, .10)):
        E = self.E = K.empty("dee", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        fu = K.pbr("def%.2f" % col[0], col, .95, bump=.9, bscale=40, col2=tuple(.70 * c for c in col), cscale=4., sss=.1)
        cr = K.pbr("dec", (.90, .80, .60), .9, bump=.8, bscale=40)
        hf = K.pbr("goh", (.05, .03, .02), .5)
        B = self.B = K.empty("db", (0, 0, .86), E)
        K.prim("ico_sphere", "de", fu, B, loc=(0, .16, .02), scale=(.21, .46, .235), subdivisions=5)
        K.prim("ico_sphere", "de", fu, B, loc=(0, -.17, .03), scale=(.185, .25, .225), subdivisions=5)
        K.prim("ico_sphere", "de", cr, B, loc=(0, .10, -.07), scale=(.165, .40, .17), subdivisions=5)
        K.prim("ico_sphere", "de", cr, B, loc=(0, .56, .06), scale=(.13, .09, .14), subdivisions=4)
        self.T = K.prim("ico_sphere", "de", fu, B, loc=(0, .65, .06), scale=(.035, .05, .10), subdivisions=3)
        self.legs = []
        for x, y in ((-.11, -.26), (.11, -.26), (-.11, .42), (.11, .42)):
            A = K.empty("dl", (x, y, -.05), B)
            K.tube("de", [(0, 0, .06), (0, .015 * (y > 0), -.30), (0, -.02, -.78)], .046, fu, A, [1.9, 1., .72])
            K.prim("cylinder", "de", hf, A, loc=(0, -.025, -.785), radius=.042, depth=.06, vertices=24, bevel=.012)
            self.legs.append(A)
        N = self.N = K.empty("dn", (0, -.33, .10), B)
        K.tube("de", [(0, .10, -.10), (0, -.03, .10), (0, -.12, .34)], .110, fu, N, [1.35, 1., .75])
        K.tube("de", [(0, .02, -.12), (0, -.10, .10), (0, -.175, .30)], .066, cr, N, [1.2, 1., .7])
        H = self.H = K.empty("dh", (0, -.14, .42), N)
        K.prim("ico_sphere", "de", fu, H, loc=(0, 0, .02), scale=(.130, .145, .135), subdivisions=5)
        K.tube("de", [(0, -.06, -.01), (0, -.18, -.045), (0, -.25, -.055)], .082, cr, H, [1.05, .85, .68])
        K.prim("ico_sphere", "de", BLACK(), H, loc=(0, -.298, -.035), scale=(.042, .026, .030), subdivisions=4)
        self.mo = K.prim("uv_sphere", "de", K.pbr("sumo", (.26, .03, .005), .5), H, loc=(0, -.292, -.085), scale=(.030, .014, .006), segments=18, ring_count=12)
        self.ears = []
        for q in (-1, 1):
            A = K.empty("de", (q * .095, .03, .105), H)
            A.rotation_euler = (0, q * .95, 0)
            K.prim("ico_sphere", "de", fu, A, loc=(0, .01, .16), scale=(.068, .022, .175), subdivisions=4)
            K.prim("ico_sphere", "de", K.pbr("dei", (.90, .56, .40), .8, sss=.3), A, loc=(0, -.006, .165), scale=(.048, .015, .140), subdivisions=4)
            self.ears.append((A, q))
            if antlers:
                an = K.pbr("ant", (.66, .48, .26), .6, bump=.8, bscale=30)
                K.tube("de", [(q * .05, .03, .13), (q * .13, .08, .30), (q * .25, .06, .46), (q * .27, .02, .64)], .024, an, H, [1.3, 1, .8, .25])
                K.tube("de", [(q * .13, .08, .30), (q * .12, -.02, .44), (q * .15, -.05, .56)], .020, an, H, [1, .8, .25])
                K.tube("de", [(q * .25, .06, .46), (q * .36, .05, .56), (q * .38, .02, .68)], .018, an, H, [1, .8, .25])
        self.eyes = Z5.eyes(H, .052, .075, -.100, .045)
        self.SP = K.tube("de", [(0, 0, -.02), (.0, -.05, -.04), (.0, -.10, -.02)], .012, K.pbr("spr", (.26, .52, .05), .6, emit=(.12, .4, .02), es=.2), H, [1, .9, .3])
        self.SP.location = (.02, -.29, -.09)

    def pose(self, t, walk=0., look=(0, 0), wide=0., blink=9., neck=0., nod=0., yaw=0., mouth=0., chew=0., ears=0., hop=0., sprig=False, amp=.42):
        """neck 0 up .. 1 eats from the ground."""
        for A, p in zip(self.legs, (0, PI, PI, 0)):
            A.rotation_euler.x = amp * math.sin(walk + p) * (walk != 0)
        self.B.location.z = .86 + hop
        self.N.rotation_euler = (1.75 * neck, 0, yaw * .4)
        self.H.rotation_euler = (nod - .55 * neck, .10 * chew * math.sin(t * 9), yaw * .6)
        self.T.rotation_euler.z = .5 * math.sin(t * 11)
        for A, q in self.ears:
            A.rotation_euler = (0, q * (.95 - .25 * ears + .10 * math.sin(t * 2.3 + q)), 0)
        Z5.look(self.eyes, look[0], look[1], .052, blink, wide)
        self.mo.scale = (.030, .014, .005 + .016 * mouth + .008 * chew * abs(math.sin(t * 9)))
        self.SP.scale = (1, 1, 1) if sprig else (.001,) * 3


def shoot(loc, h=.35, seed=1, par=None, col=(.26, .52, .05)):
    """A young aspen: a green spear with small round leaves. Returns (E, [leaf empties])."""
    q = random.Random(seed)
    E = K.empty("sht", loc, par)
    m, l = K.pbr("shs", (.42, .50, .10), .6, sss=.2), K.pbr("shl%.2f" % col[0], col, .5, sss=.35, emit=(col[0] * .6, col[1] * .8, 0), es=.22)
    K.tube("so", [(0, 0, -.02), (.01, 0, h * .5), (0, 0, h)], .011 + .012 * h, m, E, [1.2, .9, .3])
    out = []
    for i in range(max(3, int(9 * h ** .5 + 1))):
        g, a = lerp(.35, 1., (i + .5) / max(3, int(9 * h ** .5 + 1))), i * 2.4 + q.random()
        A = K.empty("lf", (0, 0, h * g), E)
        A.rotation_euler = (0, .9 - .5 * g, a)
        r = .045 * (.6 + h ** .5)
        K.tube("so", [(0, 0, 0), (r * .5, 0, .01), (r, 0, .0)], .004, m, A)
        n = 14
        K.mesh("so", [(r * 1.9 + r * math.cos(2 * PI * k / n) * (1 + .15 * (k == 0)), r * .92 * math.sin(2 * PI * k / n), .12 * r * math.cos(4 * PI * k / n)) for k in range(n)], [tuple(range(n))], l, A, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
        out.append((A, q.random() * 6))
    return E, out


def shiver(S, t, k=1.):
    """The leaves of shoots tremble."""
    for _, L in S:
        for A, p in L:
            A.rotation_euler.x = .55 * k * math.sin(t * 17 + p * 3) * (.6 + .4 * math.sin(t * 3 + p))


class Mammoth(H_.Elephant):
    """An elephant who wears a carpet."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.35):
        super().__init__(loc, rot, s, (.27, .115, .045), False)
        q = random.Random(4)
        m = K.pbr("mam", (.30, .12, .04), .95, bump=1.4, bscale=22, col2=(.17, .06, .02), cscale=3., sss=.1)
        for par, n, sc, c, L in ((self.B, 520, (.70, 1.04, .72), (0, .10, .10), .46), (self.B, 260, (.62, .60, .66), (0, -.42, .18), .50), (self.H, 170, (.44, .42, .52), (0, .08, .12), .30)):
            v, f = [], []
            for _ in range(n):
                a, z = q.uniform(0, 2 * PI), q.uniform(-.35, .97)
                r = math.sqrt(1 - z * z)
                if par is self.H and math.sin(a) < -.35 and z < .72:
                    continue
                p = Vector((c[0] + sc[0] * r * math.cos(a), c[1] + sc[1] * r * math.sin(a), c[2] + sc[2] * z))
                o = Vector((r * math.cos(a), r * math.sin(a), 0))
                l, w = L * q.uniform(.7, 1.3), q.uniform(.035, .07)
                s_ = Vector((-math.sin(a), math.cos(a), 0)) * w
                n0 = len(v)
                v += [p - s_, p + s_, p + o * .10 + Vector((0, 0, -l * .55)) + s_ * .8, p + o * .10 + Vector((0, 0, -l * .55)) - s_ * .8, p + o * .06 + Vector((q.gauss(0, .03), 0, -l))]
                f += [(n0, n0 + 1, n0 + 2, n0 + 3), (n0 + 3, n0 + 2, n0 + 4)]
            K.mesh("mm", v, f, m, par)
        for A, _ in self.ears:
            A.scale = (.50, .8, .50)
        iv = K.pbr("elt", (.95, .88, .70), .3, coat=.5)
        for k in (-1, 1):
            K.tube("mm", [(k * .22, -.36, -.22), (k * .42, -.85, -.70), (k * .52, -1.40, -.62), (k * .30, -1.72, -.10), (k * .08, -1.66, .22)], .080, iv, self.H, [1.25, 1.1, .9, .6, .2])
        K.prim("ico_sphere", "mm", m, self.H, loc=(0, .05, .46), scale=(.26, .26, .22), subdivisions=4)


# ---------------------------------------------------------------- the office in the wood, and the view from above
def office(look="dusk", seed=5, desk_at=(0, .55, 0), sign=True, sunx=-1, xs=(-3.6, -2.5, -1.35, 1.25, 2.4, 3.5)):
    """A clearing with a stump for a desk, towers of forms, green lamps, a sign between two trunks."""
    light(look, sunx)
    ground(look)
    P = rows(seed, xs, y=2.0)
    x, y, z = desk_at
    stump(desk_at, .72, .78, 3)
    lampdesk(None, (x + .46, y + .18, z + .78), 1.05)
    for i, (a, b, n) in enumerate(((-2.3, 1.5, 44), (-1.75, 1.7, 30), (1.75, 1.6, 50), (2.35, 1.35, 34), (-2.9, 1.0, 26), (2.95, .9, 20), (-1.2, 2.1, 20))):
        tower((a, b, 0), n, .42, i + 1)
    if sign:
        E = K.empty("osg", (0, 1.95, 2.62))
        K.prim("cube", "os", GOLD(), E, loc=(0, .03, 0), scale=(.80, .02, .225), size=2, bevel=.02)
        tag_plane("osp", os.path.join(IMG, "s11_office.png"), .77, .195, E)
        for s in (-1, 1):
            K.tube("os", [(s * .7, .03, .2), (s * 1.3, .05, .55)], .012, WOOD(), E)
    return P


def leaf(par=None, s=.2, loc=(0, 0, 0), col=(.95, .56, .03), face=False, veins=True):
    """One large aspen leaf that stands and faces -y, with veins and small round teeth."""
    E = K.empty("lf", loc, par)
    n, m = 72, 8
    v = [(0, -.10 * s, .1 * s)]
    for j in range(1, m + 1):
        for i in range(n):
            a = 2 * PI * i / n
            r = s * (1 + .028 * math.sin(a * 18) * (j == m)) * j / m
            zt = r * math.sin(a) * (.96 if math.sin(a) < 0 else 1.0 + .22 * max(0, math.sin(a)) ** 7)
            v.append((r * 1.02 * math.cos(a), -.10 * s * math.cos(j / m * 1.5) + .05 * s * math.sin(a * 2 + j * .2) * j / m, zt + .1 * s * (1 - j / m)))
    f = [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)] + [(1 + (j - 1) * n + i, 1 + (j - 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n, 1 + j * n + i) for j in range(1, m) for i in range(n)]
    K.mesh("lf", v, f, K.pbr("lfm%.2f" % col[0], col, .5, sss=.3, emit=tuple(.7 * c for c in col), es=.12, bump=.4, bscale=30, col2=tuple(min(1, 1.25 * c + .02) for c in col), cscale=5), E)
    vn = K.pbr("lfv%.2f" % col[0], tuple(.55 * c for c in col), .6)
    if veins:
        K.tube("lf", [(0, -.115 * s, -.9 * s), (0, -.125 * s, 0), (.01 * s, -.06 * s, 1.0 * s)], .016 * s, vn, E, [1.3, 1, .4])
        for i in range(5):
            for q in (-1, 1):
                z0 = (-.62 + .30 * i) * s
                l = s * (.62 - .10 * abs(i - 1.5))
                K.tube("lf", [(0, -.122 * s, z0), (q * l * .5, -.100 * s, z0 + l * .34), (q * l, -.055 * s, z0 + l * .52)], .010 * s, vn, E, [1.2, .9, .3])
    K.tube("lf", [(0, -.08 * s, -.93 * s), (.02 * s, -.02 * s, -1.4 * s), (.10 * s, 0, -1.9 * s)], .022 * s, vn, E)
    if face:
        E["eyes"] = 1
        return E, Z5.eyes(E, .30 * s, .26 * s, -.12 * s, .19 * s)
    return E


class Hills:
    """Hills under a wood, seen from the air: every crown is a small ball. Inside the patch the crowns go from green to gold along a front.
    set(k): 0 = all green, 1 = the whole patch is gold."""

    def __init__(self, z=-16., n=5200, seed=3, y=(8, 74), x=52, look="day", patch=(3., 34., 11.)):
        q = random.Random(seed)
        self.patch = patch
        px, py, pr = patch
        H = self.H = lambda a, b: z + 4.2 * K.fbm(a * .045 + 3, b * .045, 5, 3) + 5.5 * seg(b, 40, 80) ** 2 * (.5 + K.fbm(a * .04, b * .02, 8, 3)) + 2.2 * math.exp(-((a - px) ** 2 + (b - py) ** 2) / 160)
        K.terrain("hl", K.pbr("hlm", (.10, .15, .03), .95, bump=.6, bscale=4., col2=(.22, .20, .05), cscale=.3), (2 * x + 60, y[1] - y[0] + 40), 190, lambda a, b: H(a, b + (y[0] + y[1]) / 2) - 0).location = (0, (y[0] + y[1]) / 2, 0)
        ico = [(0, 0, 1)] + [(math.sin(p) * math.cos(a), math.sin(p) * math.sin(a), math.cos(p)) for p, o in ((.75, 0), (1.45, .5)) for a in ((k + o) * 2 * PI / 6 for k in range(6))]
        F = [(0, 1 + k, 1 + (k + 1) % 6) for k in range(6)] + [(1 + k, 7 + k, 1 + (k + 1) % 6) for k in range(6)] + [(7 + k, 7 + (k + 1) % 6, 1 + (k + 1) % 6) for k in range(6)]
        v, f, c = [], [], []
        while len(v) < n * 13:
            a, b = q.uniform(-x, x), lerp(y[0], y[1], q.random() ** 1.25)
            if abs(a) > 12 + .75 * (b - y[0]) + 10:
                continue
            e = math.atan2(b - py, a - px)
            R = pr * (1 + .20 * math.sin(3 * e + 1) + .12 * math.sin(5 * e))
            d = math.hypot((a - px) / 1.35, b - py) / R
            ins = d < 1
            if not ins and K.fbm(a * .09, b * .09, 9, 3) < -.12:
                continue
            r = q.uniform(.55, .95) * (1.0 if ins else q.uniform(.8, 1.25))
            n0, zz, s = len(v), H(a, b) + r * .9, q.random()
            for p in ico:
                w = r * q.uniform(.86, 1.14)
                v.append((a + p[0] * w, b + p[1] * w, zz + p[2] * w * 1.15))
                c.append((max(0, d + q.uniform(-.05, .05)) if ins else 0, s, 1. if ins else 0., 1.))
            f += [tuple(i + n0 for i in t) for t in F]
        m = K.pbr("crw", (.1, .3, .03), .75, bump=.9, bscale=5., sss=.15)
        nt = m.node_tree
        N, L = nt.nodes.new, nt.links.new
        at, sp, va = N("ShaderNodeVertexColor"), N("ShaderNodeSeparateColor"), N("ShaderNodeValue")
        at.layer_name = "c"
        L(at.outputs[0], sp.inputs[0])
        su, mu, cl = N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMath")
        su.operation, mu.operation, cl.operation = "SUBTRACT", "MULTIPLY", "MULTIPLY"
        su.use_clamp, mu.use_clamp = False, True
        L(va.outputs[0], su.inputs[0]); L(sp.outputs[0], su.inputs[1]); L(su.outputs[0], mu.inputs[0])
        mu.inputs[1].default_value = 7.
        L(mu.outputs[0], cl.inputs[0]); L(sp.outputs[2], cl.inputs[1])
        g, y_, mx = N("ShaderNodeValToRGB"), N("ShaderNodeValToRGB"), N("ShaderNodeMix")
        for r_, a_, b_ in ((g, (.03, .16, .035, 1), (.10, .30, .03, 1)), (y_, (.98, .50, .01, 1), (1., .72, .06, 1))):
            r_.color_ramp.elements[0].color, r_.color_ramp.elements[1].color = a_, b_
            L(sp.outputs[1], r_.inputs[0])
        mx.data_type = "RGBA"
        ca = [i for i in mx.inputs if i.type == "RGBA"]
        L(cl.outputs[0], mx.inputs[0]); L(g.outputs[0], ca[0]); L(y_.outputs[0], ca[1])
        out = [o for o in mx.outputs if o.type == "RGBA"][0]
        P = nt.nodes["Principled BSDF"].inputs
        L(out, P["Base Color"]); L(out, P["Emission Color"])
        P["Emission Strength"].default_value = .10
        o = K.mesh("crw", v, f, m, None)
        vc = o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
        vc.data.foreach_set("color", np.array(c, np.float32).ravel())
        self.va = va.outputs[0]

    def set(self, k):
        self.va.default_value = 1.35 * k - .15


def balloon(loc=(0, 0, 0)):
    """The census balloon: sewn out of forms. Basket floor at z = 0, rim at .82."""
    E = K.empty("bln", loc)
    n, m = 64, 30
    prof = [(.42 + 2.75 * math.sin(PI * min(1, (j / (m - 1)) ** .80 * .93 + .04)) ** .85 if j < m - 1 else .02, 3.0 + 6.2 * (1 - math.cos(PI * .5 * (j / (m - 1)) ** 1.05)) ** .9) for j in range(m)]
    o = K.mesh("bl", [(r * (1 + .018 * abs(math.sin(8 * 2 * PI * i / n / 2 * 2))) * math.cos(2 * PI * i / n), r * (1 + .018 * abs(math.sin(16 * PI * i / n))) * math.sin(2 * PI * i / n), z) for r, z in prof for i in range(n)],
               [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], TB.painted("blm", .8, .2, 30.), E)
    TB.paint(o, lambda c, nn: ((.94, .86, .66) if int((math.atan2(c.y, c.x) + PI) / (2 * PI) * 16) % 2 else (.02, .30, .22)) if not 5.0 < c.z < 5.55 else (.90, .46, .03))
    W_ = K.pbr("bsk", (.56, .32, .10), .8, bump=1.2, bscale=16, col2=(.34, .17, .05), cscale=9)
    for k in range(11):
        z, w = .02 + .078 * k, .78 + .010 * k
        K.tube("bl", [(w * math.copysign(abs(math.cos(a)) ** .45, math.cos(a)), w * .72 * math.copysign(abs(math.sin(a)) ** .45, math.sin(a)), z + .010 * math.sin(a * 22 + k * PI)) for a in np.linspace(0, 2 * PI, 90)], .043, W_, E)
    K.tube("bl", [(.89 * math.copysign(abs(math.cos(a)) ** .45, math.cos(a)), .64 * math.copysign(abs(math.sin(a)) ** .45, math.sin(a)), .86) for a in np.linspace(0, 2 * PI, 90)], .055, K.pbr("bsr", (.36, .12, .03), .5, coat=.4), E)
    K.prim("cube", "bl", W_, E, loc=(0, 0, -.02), scale=(.8, .58, .03), size=2)
    for x in (-.8, .8):
        for y in (-.56, .56):
            K.tube("bl", [(x, y, .86), (x * .55, y * .75, 3.05)], .012, K.pbr("rop", (.70, .52, .28), .9), E)
    V.lathe("bl", [(0, 2.35), (.10, 2.35), (.13, 2.45), (.10, 2.60), (0, 2.60)], GOLD(), E, n=30)
    for s in (-1, 1):                                                                         # bags of forms instead of sand
        V.lathe("bl", [(0, -.02), (.12, .02), (.15, .12), (.10, .26), (.03, .32), (0, .33)], K.pbr("sck", (.66, .50, .26), .95, bump=.8, bscale=30), E, n=24).location = (s * .5, -.68, .30)
    return E


def green(o, col=(.06, .22, .03), col2=(.16, .36, .04)):
    """Give the crowns of an aspens() mesh summer leaves."""
    o.data.materials[0] = K.pbr("asn", col, .55, sss=.3, emit=tuple(.7 * c for c in col2), es=.12, col2=col2, cscale=5)
    return o


def high(sunx=-1., tgt=(0, 0, 1.4)):
    """Light and sky for the balloon over the hills."""
    K.world((.12, .20, .20), 1)
    H_.gradient((0, 120, -40), (300, 150), [(0, (.98, .80, .46)), (.24, (.98, .80, .46)), (.31, (.60, .82, .66)), (.42, (.10, .54, .62)), (1, (.02, .22, .36))], 1.)
    K.light("SUN", (0, 0, 9), 4.2, (1, .82, .52), .03, None).rotation_euler = (-.80, .80 * sunx, 0)
    K.light("AREA", (2.6 * -sunx, -4.0, 3.4), 210, (1, .88, .62), 2.4, tgt).visible_glossy = False


# ---------------------------------------------------------------- tunnels, carts, hands of root
def path(y):
    """The middle of the tunnel at y."""
    return Vector((1.5 * math.sin(.34 * y), y, 1.0 * math.sin(.26 * y + 1) - .84))


def tunnel(y0=-60., y1=8., r=1.75, seed=3, wild=1., rails=True, straight=False):
    """A burrow along the y axis round path(y); its floor lies .95 under the middle. Earth in layers, stones, glowing roots across the ceiling."""
    q = random.Random(seed)
    P_ = (lambda y: Vector((0, y, 0))) if straight else path
    n, m = int((y1 - y0) / .30), 40
    v = []
    for i in range(n):
        y = lerp(y0, y1, i / (n - 1))
        c = P_(y)
        for j in range(m):
            a = 2 * PI * j / m
            R = r * (1 + .16 * K.fbm(math.cos(a) * 1.6 + 3, y * .55 + math.sin(a) * 1.6, seed, 4))
            x, z = R * math.cos(a), R * math.sin(a)
            if z < -.95:
                z = -.95 - .10 * (-z - .95) + .05 * K.fbm(x * 2, y * 2, 2, 3)
            v.append((c.x + x, y, c.z + z))
    o = K.mesh("tu", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n - 1) for j in range(m)], TB.painted("tum", .95, 1., 6.), None)
    TB.paint(o, lambda c, nn: TB.mix(TB.mix((.22, .15, .08), (.045, .12, .11), .5 + 1.3 * K.fbm(c.z * 2.2 + .2 * c.x, c.y * .35, 4, 4)), (.05, .05, .035), .35 + .8 * K.fbm(c.y * .8, c.z * 3, 9, 3)))
    st = K.pbr("tst", (.50, .36, .20), .7, bump=.6, bscale=8, col2=(.28, .20, .13), cscale=3)
    for i in range(int((y1 - y0) * 1.6)):
        y, a = q.uniform(y0, y1), q.uniform(-.5, PI + .5)
        c = P_(y)
        K.prim("ico_sphere", "ts", st, None, loc=(c.x + r * .97 * math.cos(a), y, c.z + r * .97 * math.sin(a)), rot=(q.random() * 6, q.random() * 6, 0), scale=(q.uniform(.08, .2), q.uniform(.08, .2), q.uniform(.06, .13)), subdivisions=2)
    for i in range(int((y1 - y0) * .8)):                                                      # small lamps of the dark: mushrooms on ledges
        y, a = q.uniform(y0, y1), q.choice((q.uniform(-.35, .5), q.uniform(PI - .5, PI + .35)))
        c = P_(y)
        for k in range(3):
            s, b_, c_ = q.uniform(.05, .12), a + q.uniform(-.12, .12), q.uniform(-.22, .22)
            p = (c.x + r * .90 * math.cos(b_), y + c_, max(c.z - .93, c.z + r * .90 * math.sin(b_)))
            V.lathe("ms", [(0, 0), (.25 * s, 0), (.18 * s, 1.2 * s), (.2 * s, 1.5 * s)], K.pbr("mss", (.80, .84, .66), .6, emit=(.5, .9, .6), es=.25), None, n=14).location = p
            V.lathe("ms", [(.2 * s, 1.35 * s), (.95 * s, 1.30 * s), (1. * s, 1.45 * s), (.7 * s, 2.0 * s), (0, 2.25 * s)], K.pbr("msc%d" % (i % 2), ((.02, .55, .36), (.95, .55, .05))[i % 2], .4, coat=.6, emit=((.02, .85, .48), (1, .50, .04))[i % 2], es=.7), None, n=24).location = p
    ROOT, k = [], int((y1 - y0) * .85 * wild)
    for i in range(k):                                                                      # over the ceiling, crosswise and lengthwise
        y, w = q.uniform(y0, y1), q.random()
        if w < .55:
            a0, a1, dy = q.uniform(-.1, .5), PI + q.uniform(-.5, .1), q.uniform(-1.6, 1.6)
            pts = []
            for g in np.linspace(0, 1, 12):
                yy, a = y + dy * g, lerp(a0, a1, g)
                c, R = P_(yy), r * (.93 - .13 * math.sin(PI * g) * q.uniform(.6, 1.2))
                pts.append((c.x + R * math.cos(a), yy, c.z + R * math.sin(a)))
        else:
            a, L = q.uniform(.3, PI - .3), q.uniform(4, 8)
            pts = []
            for g in np.linspace(0, 1, 14):
                yy = y + L * g
                c, aa = P_(yy), a + .25 * math.sin(g * 5 + i)
                pts.append((c.x + r * .88 * math.cos(aa), yy, c.z + r * .88 * math.sin(aa)))
        ROOT.append((pts, q.uniform(.035, .085)))
    for p, w in ROOT:
        roots([p], w, None, int(w * 1e4), 3, True)
    if rails:
        wd = K.pbr("rlr", (.50, .27, .09), .5, coat=.3, bump=.7, bscale=9)
        for s in (-1, 1):
            K.tube("rl", [tuple(P_(y) + Vector((s * .34, 0, -.88))) for y in np.linspace(y0, y1, int((y1 - y0) * 2))], .035, wd, None)
        for y in np.arange(y0, y1, .55):
            c = P_(y)
            K.tube("rl", [(c.x - .52, y, c.z - .925), (c.x + .52, y, c.z - .925)], .042, wd, None)
    return o


class Cart:
    """A mole's cart: planks, four wheels from slices of a trunk, a lantern on a crook. Floor at .28, rim at .86; drives to -y."""

    def __init__(self, lamp=60):
        E = self.E = K.empty("crt", (0, 0, 0))
        w, ir = WOOD(), BLACK()
        for k in range(3):
            for s in (-1, 1):
                K.prim("cube", "ct", w, E, loc=(s * .50, 0, .42 + .175 * k), scale=(.024, .98, .080), size=2, bevel=.010)
                K.prim("cube", "ct", w, E, loc=(0, s * .98, .42 + .175 * k), scale=(.50, .024, .080), size=2, bevel=.010)
        K.prim("cube", "ct", w, E, loc=(0, 0, .27), scale=(.52, 1.0, .03), size=2, bevel=.01)
        for x in (-.52, .52):
            for y in (-.99, .99):
                K.prim("cylinder", "ct", GOLD(), E, loc=(x, y, .60), radius=.032, depth=.66, vertices=20)
                K.prim("ico_sphere", "ct", GOLD(), E, loc=(x, y, .95), radius=.045, subdivisions=3)
        self.wh = []
        for x in (-.42, .42):
            for y in (-.66, .66):
                A = K.empty("cw", (x, y, .155), E)
                K.prim("cylinder", "ct", K.pbr("asb", (.86, .82, .68), .8, bump=.5, bscale=18), A, rot=(0, PI / 2, 0), radius=.155, depth=.075, vertices=40, bevel=.008)
                for r in (.05, .09, .125):
                    K.prim("torus", "ct", K.pbr("rgw", (.44, .24, .09), .7), A, loc=(.038 * (1 if x > 0 else -1), 0, 0), rot=(0, PI / 2, 0), major_radius=r, minor_radius=.005, major_segments=36, minor_segments=6)
                K.prim("cube", "ct", ir, A, loc=(.040 * (1 if x > 0 else -1), .06, 0), scale=(.004, .02, .012), size=2)
                self.wh.append(A)
        K.tube("ct", [(.50, -.98, .85), (.54, -1.04, 1.25), (.48, -1.22, 1.44), (.36, -1.34, 1.42)], .022, ir, E)
        L = self.L = K.empty("cl", (.36, -1.34, 1.40), E)
        V.lathe("ct", [(0, -.05), (.06, -.05), (.085, -.10), (.085, -.12), (0, -.12)], GOLD(), L, n=30)
        K.prim("cylinder", "ct", K.pbr("lgl", (1, .8, .4), .2, emit=(1, .72, .30), es=4.), L, loc=(0, 0, -.19), radius=.06, depth=.13, vertices=30)
        V.lathe("ct", [(0, -.255), (.08, -.255), (.08, -.275), (0, -.29)], GOLD(), L, n=30)
        self.li = K.light("POINT", (0, 0, 0), lamp, (1, .84, .60), .08)
        self.li.parent, self.li.location = L, (0, -.12, -.19)

    def put(self, y, t=0., rock=0., straight=False, dz=0., v=0.):
        """Set it at y on the rails; returns (position of the floor, yaw)."""
        c = Vector((0, y, 0)) if straight else path(y)
        d = Vector((0, 1, 0)) if straight else (path(y + .4) - path(y - .4)).normalized()
        yaw = math.atan2(-d.x, d.y)
        self.E.location = (c.x, y, c.z - .845 + dz)
        self.E.rotation_euler = (math.asin(max(-1, min(1, d.z))), rock, yaw)
        for A in self.wh:
            A.rotation_euler.x = -y / .155
        self.L.rotation_euler = (.35 * math.sin(t * 6), .3 * math.sin(t * 5), 0)
        bpy.context.view_layer.update()
        return self.E.matrix_world.copy(), yaw


def aboard(M, yaw, b=None, z=None, mo=None, by=.10, zy=.62, my=-.62, bx=0., zx=0., yb=0., yz=0., hop=0.):
    """Put the riders on the floor of the cart."""
    f = lambda x, y, h=0.: M @ Vector((x, y, .30 + h))
    if b:
        p = f(bx, by, hop)
        b.location, b.rotation_euler = p, (0, 0, yaw + yb)
    if z:
        z.location, z.rotation_euler = f(zx, zy), (0, 0, yaw + yz)
    if mo:
        mo.E.location, mo.E.rotation_euler = f(0, my, .18), (0, 0, yaw)


def roothand(par=None, loc=(0, 0, 0), s=1., side=1, mat=None):
    """A hand of root that reaches to +x and closes: 4 fingers and a thumb. Set grip with E['f'] list: [(empty, i)]."""
    E = K.empty("rh", loc, par)
    E.scale = (s, s * side, s)
    m = mat or K.pbr("rtg", (.95, .42, .06), .5, emit=(1, .38, .04), es=.42)
    K.tube("rh", [(-1.6, 0, -.25), (-.9, .02, -.06), (-.35, 0, 0), (0, 0, 0), (.16, 0, 0)], .135, m, E, [1.0, .85, .72, 1.05, .9])
    for i in range(4):
        z = .165 - .110 * i
        K.tube("rh", [(.05, -.02, z * .8), (.24, -.075, z), (.40, -.06, z * 1.02), (.46, .04, z), (.40, .115, z)], .043 - .004 * abs(i - 1), m, E, [1.15, 1, .95, .85, .45])
    K.tube("rh", [(-.02, .03, .10), (.10, .13, .17), (.24, .16, .13), (.32, .13, .06)], .050, m, E, [1.1, 1, .9, .45])
    q = random.Random(int(s * 100) + side)
    h = K.pbr("rth", (.80, .34, .06), .6, emit=(1, .36, .04), es=.25)
    for i in range(7):
        x = q.uniform(-1.4, -.2)
        K.tube("rh", [(x, 0, -.10), (x + q.uniform(-.1, .1), q.uniform(-.1, .1), -.28), (x + q.uniform(-.2, .2), q.uniform(-.15, .15), -q.uniform(.4, .7))], .018, h, E, [1.3, .8, .15])
    return E


# ---------------------------------------------------------------- the city of roots, the cut through the earth, a car
def hall(seed=2, n=26, x=22, y=(7, 46), z0=-7., z1=26., near=()):
    """A cavern as wide as a valley: towers of root with small lit windows, roads between them. Returns move(t): the traffic."""
    q = random.Random(seed)
    K.world((.030, .050, .045), 1)
    H_.gradient((0, 60, -30), (150, 70), [(0, (.16, .09, .03)), (.30, (.80, .40, .10)), (.42, (.30, .30, .16)), (.60, (.03, .17, .16)), (1, (.006, .035, .04))], 1.)
    K.terrain("hf", K.pbr("hfm", (.10, .13, .09), .95, bump=1., bscale=4., col2=(.04, .10, .09), cscale=.4), (110, 70), 150, lambda a, b: 1.6 * K.fbm(a * .12, b * .12, 4, 4)).location = (0, 32, z0)
    T_ = list(near)
    while len(T_) < n + len(near):
        a, b = q.uniform(-x, x), lerp(y[0], y[1], q.random() ** 1.2)
        if all(math.hypot(a - c, b - d) > 3.0 for c, d, _ in T_) and abs(a) < 6 + b * .5:
            T_.append((a, b, q.uniform(.45, 1.05)))
    WI, RD = [], []
    for i, (a, b, r) in enumerate(T_):
        dx, dy = q.uniform(-1.5, 1.5), q.uniform(-1, 1)
        pts = [(a + dx * math.sin(g * 6), b + dy * math.sin(g * 7), lerp(z0 - .5, z1, g)) for g in np.linspace(0, 1, 24)]
        roots([pts], r, K.pbr("twr%d" % (i % 3), ((.62, .30, .07), (.40, .24, .09), (.70, .40, .08))[i % 3], .7, bump=.8, bscale=3., emit=(1, .40, .04), es=.05), i, 0)
        for k in range(3):                                                                  # smaller strands round the tower
            f = k * 2.1 + q.random()
            roots([[(p[0] + r * 1.1 * math.cos(f + j * .35), p[1] + r * 1.1 * math.sin(f + j * .35), p[2]) for j, p in enumerate(pts)]], r * .22, None, i * 3 + k, 2)
        for _ in range(26):
            g, f = q.uniform(.05, .55), q.uniform(-2.7, -.45)
            p = Vector(pts[0]).lerp(Vector(pts[-1]), g)
            j = int(g * 23)
            c = Vector(pts[j]).lerp(Vector(pts[min(23, j + 1)]), g * 23 - j)
            WI.append((c.x + r * 1.03 * math.cos(f), c.y + r * 1.03 * math.sin(f), c.z))
        TT = sorted(T_, key=lambda o: math.hypot(o[0] - a, o[1] - b))[1:4]
        for c, d, _r in TT:
            h0, h1 = q.uniform(z0 + 1.5, 5), q.uniform(z0 + 1.5, 5)
            RD.append([(lerp(a, c, g), lerp(b, d, g), lerp(h0, h1, g) - 1.1 * math.sin(PI * g)) for g in np.linspace(0, 1, 12)])
    for i, p in enumerate(RD):
        roots([p], q.uniform(.09, .20), None, i, 3)
    W_ = W.Dots(len(WI), (1, .78, .36), 5., "win")
    W_.set(WI, [q.uniform(.045, .085) for _ in WI])
    m = 5 * len(RD)
    C1, C2 = W.Dots(m, (1, .80, .38), 6., "pla"), W.Dots(m, (.10, .95, .70), 4., "plb")
    ph = [q.random() for _ in range(m)]

    def mv(t):
        A = [W.line(RD[i % len(RD)], [(ph[i] + t * .16) % 1])[0] + np.array((0, -.12, .14)) for i in range(m)]
        B = [W.line(RD[i % len(RD)], [1 - (ph[i] + t * .12) % 1])[0] + np.array((0, -.12, -.12)) for i in range(m)]
        C1.set(A, .062)
        C2.set(B, .062)
    return mv


def cut(fr=.15, depth=5.4, P=None, wavy=.32, zr=-1.55, side=None, look="gold", back=170):
    """The wood above, and below a cut through the earth with one long root on which every trunk hangs. P = trunks [(x, y, 0, h)]. Returns Z(x), the height of the root."""
    q = random.Random(7)
    if P is None:
        P = [(x + q.uniform(-.2, .2), fr + .65 + .5 * (i % 3), 0, q.uniform(4.6, 6.4)) for i, x in enumerate(np.linspace(-6.5, 6.5, 13))]
    aspens(P, True, 3, 1.6)
    if back:
        wood(5, back, 16, 3.0, 30, (5, 8), None, .8)
    ground(look, (90, 40), 20 + fr)
    nx, nz = 220, 60
    v = [(lerp(-12, 12, i / (nx - 1)), fr + .20 * K.fbm(lerp(-12, 12, i / (nx - 1)) * .9, lerp(0, -5, j / (nz - 1)) * 1.2, 1, 4), .05 - depth * j / (nz - 1)) for j in range(nz) for i in range(nx)]
    o = K.mesh("ea", v, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)[::-1] for j in range(nz - 1) for i in range(nx - 1)], TB.painted("eam", .95, .8, 5.), None)
    TB.paint(o, lambda c, nn: TB.mix((.34, .30, .05), TB.mix((.22, .13, .06), (.04, .10, .09), seg(-c.z + .9 * K.fbm(c.x * .5, c.z, 3, 4), .6, 3.4)), seg(-c.z, .02, .16)))
    Z = lambda x: zr + wavy * math.sin(x * .9) + .12 * math.sin(x * 2.7)
    yf = fr - .10
    roots([[(x, yf - .05 * math.sin(x * 2), Z(x)) for x in np.linspace(-11.5, 11.5, 40)]], .13, None, 1, 0)
    for x, y, *_ in P:
        roots([[(x, yf + .10, .04), (x + .10, yf, -.45), (x - .14, yf - .02, -1.0), (x + .06, yf, Z(x))]], .075, None, 2, 2)
    for i in range(40):
        x, s, l = q.uniform(-10, 10), q.choice((-1, 1)), q.uniform(.5, 1.5)
        roots([[(x, yf, Z(x)), (x + s * .3 * l, yf - .03, Z(x) - .25 * l), (x + s * .5 * l, yf, Z(x) - .7 * l), (x + s * .9 * l, yf + .02, Z(x) - l)]], .035, None, i, 0)
    return Z


def car(loc=(0, 0, 0), s=1., col=(.86, .24, .03)):
    """A small round car that drives to +x. Returns (E, wheels)."""
    E = K.empty("car", loc)
    E.scale = (s,) * 3
    pt = K.pbr("cpt%.2f" % col[0], col, .22, coat=1.)
    n, prof = 40, [(-1.05, .34), (-1.08, .62), (-.98, .80), (-.60, .88), (-.42, 1.22), (.18, 1.26), (.52, .90), (.98, .80), (1.10, .58), (1.06, .34)]
    v, m = [], len(prof)
    for y, k in ((-.52, .93), (-.44, 1.), (.44, 1.), (.52, .93)):
        v += [(x * k, y * (1 if z < .85 else .84), .34 + (z - .34) * k) for x, z in prof]
    f = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(3) for i in range(m)] + [tuple(range(m))[::-1], tuple(range(3 * m, 4 * m))]
    o = K.mesh("ca", v, f, pt, E)
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments, b.limit_method = .05, 3, "ANGLE"
    gl = K.pbr("cgl", (.04, .16, .16), .05, coat=1.)
    for y in (-1, 1):
        for x, w in ((-.36, .15), (.10, .20)):
            K.prim("cube", "ca", gl, E, loc=(x + .03, y * .432, 1.05), rot=(-y * .20, 0, 0), scale=(w, .012, .11), size=2, bevel=.02)
    K.prim("cube", "ca", gl, E, loc=(.385, 0, 1.08), rot=(0, -.80, 0), scale=(.012, .34, .17), size=2, bevel=.01)
    K.prim("cube", "ca", GOLD(), E, loc=(1.10, 0, .42), scale=(.05, .50, .05), size=2, bevel=.03)
    K.prim("cube", "ca", GOLD(), E, loc=(-1.09, 0, .42), scale=(.05, .50, .05), size=2, bevel=.03)
    for y in (-.34, .34):
        K.prim("ico_sphere", "ca", K.pbr("chl", (1, .9, .6), .2, emit=(1, .82, .46), es=6.), E, loc=(1.05, y, .66), scale=(.05, .10, .10), subdivisions=3)
    Wh = []
    for x in (-.64, .64):
        for y in (-.48, .48):
            A = K.empty("cw", (x, y, .24), E)
            K.prim("cylinder", "ca", BLACK(), A, rot=(PI / 2, 0, 0), radius=.24, depth=.16, vertices=50, bevel=.04)
            K.prim("cylinder", "ca", GOLD(), A, rot=(PI / 2, 0, 0), radius=.12, depth=.175, vertices=8, bevel=.01)
            Wh.append(A)
    return E, Wh


# ---------------------------------------------------------------- the counting machine, fireflies, the end of the ice age
class Machine:
    """The machine that counts: drums with Arabic digits, a crank, keys, a bell on top. set(n, t): None = empty drums. Front to -y, 1.2 wide, stands on z = 0."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("mac", loc)
        E.scale = (s,) * 3
        K.prim("cube", "ma", WOOD(), E, loc=(0, 0, .05), scale=(.66, .34, .05), size=2, bevel=.02)
        K.prim("cube", "ma", K.pbr("mgr", (.02, .24, .16), .25, coat=.8), E, loc=(0, .03, .36), scale=(.60, .27, .27), size=2, bevel=.05)
        K.prim("cube", "ma", GOLD(), E, loc=(0, -.235, .44), scale=(.53, .02, .155), size=2, bevel=.02)
        self.D = []
        for x in (-.39, -.195, 0, .195, .39):
            K.prim("cylinder", "ma", K.pbr("cre", CREAM, .6), E, loc=(x, -.165, .44), rot=(0, PI / 2, 0), radius=.125, depth=.165, vertices=50, bevel=.008)
            R = []
            for c in "٠١٢٣٤٥٦٧٨٩":
                A = K.empty("dg", (x, -.292, .372), E)
                V.digits(c, INK(), .27, .003, .001, A, (0, 0, 0))
                R.append(A)
            self.D.append(R)
        for j in range(2):
            for i in range(9):
                K.prim("cylinder", "ma", (GOLD(), K.pbr("prt", RED, .55), K.pbr("cre", CREAM, .6))[(i + j) % 3], E, loc=(-.44 + .11 * i, -.30 - .012 * j, .20 - .075 * j), rot=(1.2, 0, 0), radius=.030, depth=.04, vertices=24, bevel=.006)
        self.C = K.empty("cr", (.64, .02, .40), E)
        K.tube("ma", [(0, 0, 0), (.06, 0, 0), (.07, 0, -.24)], .022, GOLD(), self.C)
        K.prim("cylinder", "ma", WOOD(), self.C, loc=(.13, 0, -.24), rot=(0, PI / 2, 0), radius=.035, depth=.12, vertices=24, bevel=.01)
        self.B = K.empty("mb", (0, .02, .70), E)
        V.lathe("ma", [(0, .15), (.06, .145), (.125, .08), (.145, 0), (.135, 0), (.11, .07), (0, .13)], GOLD(), self.B, n=60)
        K.prim("ico_sphere", "ma", GOLD(), self.B, loc=(0, 0, .165), radius=.022, subdivisions=3)
        K.prim("cylinder", "ma", GOLD(), E, loc=(0, .02, .66), radius=.02, depth=.12, vertices=20)

    def set(self, n, crank=0., ring=9., pad=True):
        g = "" if n is None else str(int(n))
        g = g.rjust(5, "0" if pad else " ")
        for R, c in zip(self.D, g):
            for i, A in enumerate(R):
                A.location.z = .372 if c != " " and i == int(c) else -60
        self.C.rotation_euler.x = crank
        k = math.exp(-3.5 * ring) * (ring >= 0) * (ring < 3)
        self.B.rotation_euler = (.35 * k * math.sin(ring * 38), .25 * k * math.sin(ring * 31), 0)


def fireflies(n=40, seed=3, box=((-4, 4), (-1.4, 5), (.3, 3.2)), col=(.75, 1., .30)):
    q = random.Random(seed)
    D = W.Dots(n, col, 9., "ffl")
    P = [(q.uniform(*box[0]), q.uniform(*box[1]), q.uniform(*box[2]), q.random() * 6, q.uniform(.4, 1.2)) for _ in range(n)]

    def mv(t):
        D.set([(x + .35 * math.sin(t * w + a), y + .2 * math.cos(t * w * .8 + a), z + .22 * math.sin(t * w * 1.3 + a * 2)) for x, y, z, a, w in P], [.012 * max(.02, .5 + .7 * math.sin(t * 2.6 * w + a * 3)) for *_, a, w in P])
    return mv


def iceage(look="winter", sunx=1., wall=30., snowy=.5, seed=4, stones=26):
    """The end of the ice age: a wall of ice on the horizon that melts, moss and old snow, brooks, stones. Returns H(x, y)."""
    light(look, sunx, 70)
    H = lambda x, y: .16 * K.fbm(x * .22, y * .22, seed, 4) * seg(math.hypot(x, y), 1.5, 5)
    o = K.terrain("ig", TB.painted("igm", .9, .8, 6.), (110, 80), 230, lambda x, y: H(x, y + 24) if y + 24 < 60 else 0)
    o.location = (0, 24, 0)
    TB.paint(o, lambda c, n: TB.mix(TB.mix((.30, .36, .10), (.42, .28, .09), .5 + 1.2 * K.fbm(c.x * .5, c.y * .5, 7, 3)), (.92, .94, .90), seg(K.fbm(c.x * .28 + 3, (c.y + 24) * .28, 5, 4), .12 - .3 * snowy + .15, .20 - .3 * snowy + .15)))
    nx, nz = 260, 40
    v = []
    for j in range(nz):
        g = j / (nz - 1)
        for i in range(nx):
            x = lerp(-60, 60, i / (nx - 1))
            h = 7.5 + 3.2 * K.fbm(x * .07, 2, 8, 3) + 1.3 * abs(K.fbm(x * .6, 5, 3, 3))
            cr = abs(math.sin(x * .55 + 2 * K.fbm(x * .2, g * 2, 5, 3)))
            v.append((x, wall + 1.6 * K.fbm(x * .25, g * 3, 6, 4) + 1.2 * (1 - cr) ** 4 + 1.5 * g, -.3 + h * g))
    n0 = len(v)
    v += [(lerp(-60, 60, i / (nx - 1)), wall + 40, 11 + 2 * K.fbm(i * .05, 3, 4, 3)) for i in range(nx)]
    f = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)] + [((nz - 1) * nx + i, (nz - 1) * nx + i + 1, n0 + i + 1, n0 + i) for i in range(nx - 1)]
    w = K.mesh("iw", v, f, TB.painted("iwm", .25, .4, 3., .5), None)
    TB.paint(w, lambda c, n: (*TB.mix((.16, .62, .66), (.95, 1., .97), .20 + .75 * seg(c.z, .5, 8) + .8 * K.fbm(c.x * .5, c.z * 1.2, 3, 4)), .42))
    q = random.Random(seed)
    st = K.pbr("tst", (.50, .36, .20), .7, bump=.6, bscale=8, col2=(.28, .20, .13), cscale=3)
    for _ in range(stones):
        x, y = q.uniform(-14, 14), q.uniform(2.4, 24)
        s = q.uniform(.15, .6)
        K.prim("ico_sphere", "is", st, None, loc=(x, y, H(x, y) + s * .2), rot=(q.random(), q.random(), q.random() * 6), scale=(s, s * .8, s * .6), subdivisions=3)
    mw = K.pbr("mlt", (.03, .36, .38), .04, coat=1., emit=(.01, .22, .22), es=.2)
    for i in range(3):
        x0 = (-6.5, 3.6, 10)[i]
        L_, R_ = [], []
        for g in np.linspace(0, 1, 60):
            y = lerp(1.5 if i else -1, wall, g)
            x = x0 + 1.6 * math.sin(y * .28 + i) + .4 * math.sin(y * .9)
            wd = .35 + .5 * g + .12 * math.sin(y * 2)
            z = H(x, y) + .02
            L_.append((x - wd, y, z)); R_.append((x + wd, y, z))
        K.mesh("br", L_ + R_, [(k, 60 + k, 61 + k, k + 1) for k in range(59)], mw, None)
    return H


def seed(par=None, loc=(0, 0, 0), s=1., n=46):
    """One seed of the aspen: a brown point in a tuft of white silk, about as wide as s."""
    E = K.empty("sd", loc, par)
    q = random.Random(2)
    K.prim("ico_sphere", "sd", K.pbr("sdb", (.42, .20, .05), .4, coat=.5), E, scale=(.075 * s, .075 * s, .13 * s), subdivisions=3)
    m = K.pbr("sdw", (1, .98, .92), .7, emit=(1, .95, .82), es=.30)
    for _ in range(n):
        d = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(.55, .8))).normalized()
        b = Vector((q.gauss(0, .12), q.gauss(0, .12), .10)) * s
        K.tube("sd", [(0, 0, .08 * s), d * .28 * s + b * .4, d * .5 * s * q.uniform(.7, 1.1) + b], .0050 * s, m, E, [1.2, .8, .3])
    return E


# ---------------------------------------------------------------- fire
class Flames:
    """Tongues of fire at P = [(x, y, z, height)], three layers; set(t, k) with k = size 0..1 (number or list per tongue)."""

    def __init__(self, P, seed=1, power=0):
        q = random.Random(seed)
        self.P, self.n, self.m = P, 11, 12
        self.L = []
        a = np.linspace(0, 2 * PI, self.m, endpoint=False)
        for li, (c, e, r, h) in enumerate((((1, .085, .002), .62, .30, 1.0), ((1, .27, .006), 1.0, .20, .74), ((1, .66, .07), 1.7, .11, .46))):
            N_ = self.n * self.m
            F = [(j * self.m + i, j * self.m + (i + 1) % self.m, (j + 1) * self.m + (i + 1) % self.m, (j + 1) * self.m + i) for j in range(self.n - 1) for i in range(self.m)]
            o = K.mesh("fl", np.zeros((N_ * len(P), 3)), [tuple(x + k * N_ for x in f) for k in range(len(P)) for f in F], K.pbr("flm%d" % li, (.02, .004, .001), 1., emit=c, es=e), None)
            o.visible_shadow = False
            self.L.append((o, r, h, -.02 * li))
        self.ph = np.array([q.uniform(0, 6) for _ in P])
        self.w = np.array([q.uniform(.8, 1.3) for _ in P])
        self.a = a
        self.li = K.light("POINT", tuple(np.mean(np.array(P)[:, :3], 0) + (0, -.5, .8)), power, (1, .45, .14), .5) if power else None
        self.power = power

    def set(self, t, k=1.):
        P = np.array(self.P, float)
        k = np.broadcast_to(np.asarray(k, float), (len(P),))
        g = np.linspace(0, 1, self.n)[None, :, None]
        for o, r, h, dy in self.L:
            H = P[:, 3] * h * k * (1 + .22 * np.sin(t * 9 * self.w + self.ph) + .10 * np.sin(t * 19 + self.ph * 3))
            R = (P[:, 3] * r * k)[:, None, None] * np.sin(PI * (.14 + .86 * g) ** .75) ** .9 * (1 - g * .15)
            sx = (P[:, 3] * k)[:, None, None] * .20 * g ** 1.4 * np.sin(t * 7 * self.w[:, None, None] + self.ph[:, None, None] - g * 5)
            sy = (P[:, 3] * k)[:, None, None] * .12 * g ** 1.4 * np.cos(t * 6 * self.w[:, None, None] + self.ph[:, None, None] * 2 - g * 4)
            A = self.a[None, None, :]
            X = P[:, 0][:, None, None] + R * np.cos(A) + sx
            Y = P[:, 1][:, None, None] + R * np.sin(A) + sy + 6.5 * dy * (P[:, 3] * k)[:, None, None]      # inner tongues stand in front of the outer one
            Z = P[:, 2][:, None, None] + H[:, None, None] * g + 0 * A
            o.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).astype(np.float32).ravel())
            o.data.update()
        if self.li:
            self.li.data.energy = self.power * float(k.mean()) * (1 + .14 * math.sin(t * 11) + .08 * math.sin(t * 23))


def embers(n=60, seed=2, box=((-4, 4), (-1.5, 5), (0, 4.5))):
    q = random.Random(seed)
    D = W.Dots(n, (1, .42, .06), 9., "emb")
    P = [(q.uniform(*box[0]), q.uniform(*box[1]), q.random(), q.uniform(.7, 1.6)) for _ in range(n)]

    def mv(t, k=1.):
        D.set([(x + .35 * math.sin(t * 2 * w + a * 9), y, lerp(box[2][0], box[2][1], (a + t * .22 * w) % 1)) for x, y, a, w in P], [k * .016 * (1 - (a + t * .22 * w) % 1) + .0001 for _, _, a, w in P])
    return mv


def black(size=(90, 60), y=22):
    """Burnt ground: charcoal with grey ash."""
    o = K.terrain("bk", K.pbr("bkg", (.030, .028, .026), .95, bump=1.2, bscale=7., col2=(.17, .16, .15), cscale=.9), size, 170, lambda x, y_: .10 * K.fbm(x * .6, y_ * .6, 4, 4) * seg(math.hypot(x, y_ + y - 1), 1.5, 5))
    o.location = (0, y, 0)
    return o


def charred(P, seed=1):
    """Black stumps and broken poles."""
    q = random.Random(seed)
    m = K.pbr("chr", (.022, .020, .019), .85, bump=1.3, bscale=10, col2=(.09, .085, .08), cscale=4)
    for x, y, h in P:
        r = .13 * q.uniform(.8, 1.3)
        a = q.uniform(-.12, .12)
        K.tube("ch", [(x, y, -.1), (x + a * h * .5, y, h * .5), (x + a * h, y, h)], r, m, None, [1.3, 1, .8])
        for k in range(4):
            f = q.uniform(0, 6)
            K.prim("cone", "ch", m, None, loc=(x + a * h + r * .5 * math.cos(f), y + r * .5 * math.sin(f), h + .10), radius1=r * .38, radius2=0, depth=.35 * q.uniform(.5, 1.2), vertices=7)


class Spears:
    """Thousands of green shoots in one mesh; set(t, fn) with fn(x, y) -> 0..1 how far each is out of the ground."""

    def __init__(self, P, seed=1):
        q = random.Random(seed)
        self.P = np.array([(x, y, z, h) for x, y, z, h in P], float)
        T_, F = [], []
        for j, (r, z) in enumerate(((.030, 0), (.024, .5), (.004, 1.))):
            T_ += [(r * math.cos(k * PI / 2.5), r * math.sin(k * PI / 2.5), z, 0) for k in range(5)]
        F += [(j * 5 + k, j * 5 + (k + 1) % 5, (j + 1) * 5 + (k + 1) % 5, (j + 1) * 5 + k) for j in range(2) for k in range(5)]
        for i, (g, a) in enumerate(((.45, 0.), (.62, 2.4), (.78, 4.6), (.93, .9), (.99, 3.3))):
            n0, r = len(T_), .13 * (1 - .35 * g)
            T_ += [((.02 + r * (1 + math.cos(b))) * math.cos(a) - r * .8 * math.sin(b) * math.sin(a), (.02 + r * (1 + math.cos(b))) * math.sin(a) + r * .8 * math.sin(b) * math.cos(a), g + .10 * (1 + math.cos(b)) * r / .13 * .5, 1) for b in np.linspace(0, 2 * PI, 7)[:-1]]
            F.append(tuple(range(n0, n0 + 6)))
        self.T = np.array(T_)
        nv, n = len(T_), len(P)
        self.o = K.mesh("spr", np.zeros((nv * n, 3)), [tuple(x + k * nv for x in f) for k in range(n) for f in F], K.pbr("shl0.26", (.24, .52, .05), .5, sss=.35, emit=(.16, .42, 0), es=.24, col2=(.40, .60, .08), cscale=2.), None, smooth=False)
        a = np.array([q.uniform(0, 2 * PI) for _ in P])
        self.c, self.s, self.ph = np.cos(a)[:, None], np.sin(a)[:, None], a[:, None]

    def set(self, t, fn):
        P = self.P
        k = np.array([fn(x, y) for x, y, *_ in P])[:, None]
        h = P[:, 3:4] * k
        w = (P[:, 3:4] * 1.1 + .25) * np.minimum(1, k * 1.6)
        x, y, z, l = (self.T[None, :, i] for i in range(4))
        x = x * w + l * .02 * np.sin(t * 15 + self.ph * 5) * k
        X = P[:, 0:1] + x * self.c - y * w * self.s + .06 * h * z * np.sin(t * 2 + self.ph)
        Y = P[:, 1:2] + x * self.s + y * w * self.c
        Z = P[:, 2:3] + z * h - .03 * (k < .01)
        self.o.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).astype(np.float32).ravel())
        self.o.data.update()


# ---------------------------------------------------------------- leaves that tremble
class Flutter:
    """Many leaves on flat stalks as one mesh. P = [(x, y, z)] the points where the stalks hang; each blade turns about its stalk. set(t, amp, gust)."""

    def __init__(self, P, r=.075, seed=1, col=(.30, .55, .06), col2=(.52, .70, .14), es=.14):
        q = np.random.default_rng(seed)
        n = self.n = len(P)
        a = np.linspace(0, 2 * PI, 16, endpoint=False)
        B = np.stack([r * np.cos(a), .10 * r * np.cos(2 * a), -1.75 * r + r * np.sin(a) * np.where(np.sin(a) < 0, 1.1, .95)], 1)
        st = np.array([(-.012 * r / .075, 0, 0), (.012 * r / .075, 0, 0), (.012 * r / .075, 0, -.85 * r), (-.012 * r / .075, 0, -.85 * r)])
        self.V, m = np.concatenate([B, st]), 20
        self.P = np.array(P, float)
        self.s = q.uniform(.75, 1.25, n)
        self.p, self.w, self.y0 = q.uniform(0, 6.28, n), q.uniform(15, 21, n), q.uniform(-.7, .7, n)
        F = [f for k in range(n) for f in (tuple(k * m + i for i in range(16)), tuple(k * m + i for i in (16, 17, 18, 19)))]
        self.o = K.mesh("flu", np.zeros((n * m, 3)), F, K.pbr("flu%.2f" % col[0], col, .5, sss=.35, emit=tuple(.7 * c for c in col), es=es, col2=col2, cscale=5), None, smooth=False)
        self.set(0)

    def set(self, t, amp=1., gust=None):
        """amp number or one per leaf."""
        w = amp * (.55 + .45 * np.sin(t * 2.1 + self.P[:, 0] * 1.2 + self.p * .3))
        y = self.y0 + 1.25 * w * np.sin(t * self.w + self.p)
        x = .45 * w * np.sin(t * self.w * .5 + self.p * 2)
        c, s, cx, sx = np.cos(y), np.sin(y), np.cos(x), np.sin(x)
        v = self.V[None] * self.s[:, None, None]
        X, Y, Z = v[..., 0], v[..., 1], v[..., 2]
        Y, Z = Y * cx[:, None] - Z * sx[:, None], Y * sx[:, None] + Z * cx[:, None]
        X, Y = X * c[:, None] - Y * s[:, None], X * s[:, None] + Y * c[:, None]
        out = np.stack([X, Y, Z], 2) + self.P[:, None, :]
        self.o.data.vertices.foreach_set("co", out.astype(np.float32).ravel())
        self.o.data.update()


def bough(seed=1, x=(-3.2, 3.2), y=(-.6, .8), z=(2.05, 2.7), n=9, leaves=26, r=.075):
    """Branches that hang into the picture from above, full of trembling leaves. Returns the Flutter."""
    q = random.Random(seed)
    tw, P = K.pbr("twg", (.42, .36, .27), .9), []
    for i in range(n):
        a = Vector((lerp(*x, (i + .5) / n) + q.uniform(-.2, .2), q.uniform(*y), z[1] + .5))
        b = a + Vector((q.uniform(-.7, .7), q.uniform(-.3, .3), z[0] - z[1] - .5 + q.uniform(-.1, .2)))
        m = a.lerp(b, .5) + Vector((q.uniform(-.2, .2), 0, .1))
        K.tube("tw", [a, m, b], .022, tw, None, [1.3, .8, .25])
        for k in range(leaves):
            g = q.uniform(.15, 1.)
            p = a.lerp(m, g * 2) if g < .5 else m.lerp(b, g * 2 - 1)
            P.append(p + Vector((q.uniform(-.13, .13), q.uniform(-.13, .13), q.uniform(-.05, .03))))
    return Flutter(P, r, seed)


# ---------------------------------------------------------------- the electric ear
class Recorder:
    """A small suitcase with two reels and a needle; set(t, level 0..1)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("rec", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        le = K.pbr("rle", (.34, .13, .035), .6, bump=.6, bscale=26, coat=.3)
        cr, br = K.pbr("cre", CREAM, .5), GOLD()
        K.prim("cube", "rc", le, E, loc=(0, 0, .13), scale=(.30, .20, .13), size=2, bevel=.03)
        LI = K.empty("rl", (0, .20, .26), E)
        LI.rotation_euler.x = -.35
        K.prim("cube", "rc", le, LI, loc=(0, 0, .20), scale=(.30, .025, .20), size=2, bevel=.02)
        P = K.empty("rp", (0, -.026, .20), LI)
        K.prim("cube", "rc", cr, P, scale=(.275, .006, .175), size=2, bevel=.004)
        self.R = []
        for x in (-.135, .135):
            R = K.empty("rr", (x, -.022, .03), P)
            K.prim("cylinder", "rc", K.pbr("rtp", (.12, .055, .02), .5), R, rot=(PI / 2, 0, 0), radius=.085, depth=.012, vertices=50)
            K.prim("cylinder", "rc", br, R, loc=(0, -.010, 0), rot=(PI / 2, 0, 0), radius=.030, depth=.012, vertices=30)
            for i in range(3):
                a = i * 2 * PI / 3
                K.tube("rc", [(0, -.012, 0), (.11 * math.cos(a), -.012, .11 * math.sin(a))], .009, br, R)
            K.prim("torus", "rc", br, R, loc=(0, -.010, 0), rot=(PI / 2, 0, 0), major_radius=.112, minor_radius=.007, major_segments=50)
            self.R.append(R)
        D = K.empty("rd", (0, -.205, .135), E)
        K.prim("cylinder", "rc", br, D, rot=(PI / 2, 0, 0), radius=.098, depth=.02, vertices=50)
        K.prim("cylinder", "rc", K.pbr("rdl", (1, .86, .52), .5, emit=(1, .66, .22), es=.7), D, loc=(0, -.008, 0), rot=(PI / 2, 0, 0), radius=.086, depth=.02, vertices=50)
        for i in range(7):
            a = lerp(2.5, .64, i / 6)
            K.tube("rc", [(.060 * math.cos(a), -.020, .060 * math.sin(a) - .02), (.076 * math.cos(a), -.020, .076 * math.sin(a) - .02)], .0035, K.pbr("prt", RED, .55) if i > 4 else INK(), D)
        self.N = K.empty("rn", (0, -.024, -.03), D)
        K.tube("rc", [(0, 0, 0), (0, 0, .085)], .0045, K.pbr("prt", RED, .55), self.N)
        for x in (-.20, .20):
            K.prim("cylinder", "rc", br, E, loc=(x, -.205, .13), rot=(PI / 2, 0, 0), radius=.032, depth=.03, vertices=24, bevel=.006)

    def set(self, t, level=.2):
        for R in self.R:
            R.rotation_euler.y = -t * 2.2
        self.N.rotation_euler.y = lerp(-.95, .95, min(1, max(0, level + .05 * math.sin(t * 17))))


def phones(par, loc=(0, 0, .22), w=.40, h=.24):
    """Big headphones for a head: hoop over the top, two leather cups."""
    E = K.empty("pho", loc, par)
    K.tube("pho", [(w * math.cos(a), 0, h * math.sin(a)) for a in np.linspace(0, PI, 24)], .022, GOLD(), E)
    for s in (-1, 1):
        K.prim("cylinder", "pho", K.pbr("phl", (.60, .14, .03), .6, bump=.5, bscale=30), E, loc=(s * w, 0, 0), rot=(0, PI / 2, 0), radius=.135, depth=.10, vertices=50, bevel=.03)
        K.prim("cylinder", "pho", GOLD(), E, loc=(s * (w + .052), 0, 0), rot=(0, PI / 2, 0), radius=.07, depth=.02, vertices=40, bevel=.006)
    return E


def mic(par=None, loc=(0, 0, 0), s=1.):
    """The electric ear: a brass capsule on a cable, with a grille."""
    E = K.empty("mic", loc, par)
    E.scale = (s,) * 3
    V.lathe("mic", [(0, 0), (.055, .02), (.075, .07), (.075, .16), (.05, .24), (.02, .27), (0, .27)], GOLD(), E, n=40)
    for i in range(5):
        K.prim("torus", "mic", BLACK(), E, loc=(0, 0, .06 + .024 * i), major_radius=.076, minor_radius=.005, major_segments=40)
    return E


class Rings:
    """Rings of sound: set([(pos, radius, thickness, turn x)])."""

    def __init__(self, n=12, col=(1, .62, .10), es=1.6):
        m = K.pbr("rgs", col, .5, emit=col, es=es)
        self.O = [K.prim("torus", "rgs", m, None, major_radius=1, minor_radius=.02, major_segments=70, minor_segments=8) for _ in range(n)]
        a, b = np.meshgrid(np.linspace(0, 2 * PI, 70, endpoint=False), np.linspace(0, 2 * PI, 8, endpoint=False), indexing="ij")
        self.c = np.stack([np.cos(a), np.sin(a), 0 * a], 2).reshape(-1, 3)                              # the circle, and the way out of it: thickness stays free
        self.n = np.stack([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)], 2).reshape(-1, 3)
        for o in self.O:
            o.visible_shadow = False

    def set(self, L):
        for i, o in enumerate(self.O):
            if i < len(L):
                p, r, th, rx = L[i]
                o.location, o.rotation_euler = p, (rx, 0, 0)
                o.scale = (r, r, r)
                o.data.vertices.foreach_set("co", (self.c + self.n * min(.3, th / max(r, .02))).astype(np.float32).ravel())
                o.data.update()
            else:
                o.scale = (.0001,) * 3


# ---------------------------------------------------------------- the fence
def fence(x0=-6., x1=6., y=0., h=2.45, hole=None, post=2.0, step=.17, skip=None):
    """Posts and a wire net as high as two men along x. hole = (x, z, radius): a torn gap with bent ends."""
    rp = K.pbr("fpo", (.46, .26, .10), .85, bump=.8, bscale=10, col2=(.30, .15, .05), cscale=6)
    wr = K.pbr("fwi", (.62, .60, .50), .35, .7)
    n = max(1, round((x1 - x0) / post))
    q = random.Random(4)
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        if skip and skip[0] < x < skip[1]:
            continue
        K.prim("cylinder", "fp", rp, None, loc=(x, y + .05, h / 2), rot=(q.uniform(-.02, .02), q.uniform(-.02, .02), 0), radius=.062, depth=h + .16, vertices=20, bevel=.015)
    V_, F = [], []

    def wire(a, b, r=.0055):
        k, d = len(V_), (Vector(b) - Vector(a)).normalized()
        s = d.cross(Vector((0, 1, 0))).normalized() * r
        o = Vector((0, r, 0))
        for p in (Vector(a), Vector(b)):
            V_.extend([p + s, p + o, p - s, p - o])
        F.extend([(k + i, k + (i + 1) % 4, k + 4 + (i + 1) % 4, k + 4 + i) for i in range(4)])

    def run(a, b, m):
        """A wire in m pieces that stops at the hole and curls away from it."""
        for i in range(m):
            p, s = Vector(a).lerp(Vector(b), i / m), Vector(a).lerp(Vector(b), (i + 1) / m)
            if hole:
                c = Vector((hole[0], y, hole[1]))
                dp, ds = (p - c).length, (s - c).length
                R = hole[2] * (1 + .10 * math.sin(7 * math.atan2(p.z - c.z, p.x - c.x)))
                if dp < R and ds < R:
                    continue
                if dp < R or ds < R:
                    far, near = (s, p) if ds > dp else (p, s)
                    near = far.lerp(near, .6) + Vector((0, -.07, .03))
                    p, s = far, near
            wire(p, s)
    for i in range(int((x1 - x0) / step) + 1):
        x = x0 + step * i
        if not (skip and skip[0] < x < skip[1]):
            run((x, y, .03), (x, y, h), 16)
    for j in range(int(h / step) + 1):
        for a, b in (((x0, skip[0]), (skip[1], x1)) if skip else ((x0, x1),)):
            run((a, y, .05 + step * j), (b, y, .05 + step * j), max(2, int((b - a) / step)))
    return K.mesh("fnet", V_, F, wr, None, smooth=False)


class Nursery:
    """A field of young aspens that all tremble: pts = [(x, y, h)]. One mesh of stalks, one Flutter of leaves; set(t, amp, k grow)."""

    def __init__(self, pts, seed=1, r=.050):
        q = random.Random(seed)
        st = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
        P, self.B = [], []
        v, f = [], []
        for i, (x, y, h) in enumerate(pts):
            dx, dy, w = q.uniform(-.05, .05) * h, q.uniform(-.05, .05) * h, .008 + .010 * h
            for j in range(4):
                g = j / 3
                for a in range(6):
                    v.append((x + dx * g * g + w * (1.1 - .8 * g) * math.cos(a * PI / 3), y + dy * g * g + w * (1.1 - .8 * g) * math.sin(a * PI / 3), h * g))
                    self.B.append(i)
            k = 24 * i
            f += [(k + j * 6 + a, k + j * 6 + (a + 1) % 6, k + (j + 1) * 6 + (a + 1) % 6, k + (j + 1) * 6 + a) for j in range(3) for a in range(6)]
            for m in range(max(4, int(11 * h ** .7 + 2))):
                g = lerp(.28, 1.02, q.random() ** .8)
                a = q.uniform(0, 2 * PI)
                R = q.uniform(.03, .10) * (.6 + h * .5)
                P.append((x + dx * g * g + R * math.cos(a), y + dy * g * g + R * math.sin(a), h * g + .06, i))
        self.pts = np.array(pts, float)
        self.v = np.array(v)
        self.B = np.array(self.B)
        self.o = K.mesh("nst", v, f, st, None)
        self.i = np.array([p[3] for p in P])
        self.P0 = np.array([p[:3] for p in P])
        self.F = Flutter(self.P0, r, seed, (.30, .56, .06), (.52, .72, .14), .12)
        self.s0 = self.F.s.copy()

    def set(self, t, amp=.6, k=1.):
        """k = growth 0..1, a number or one per tree."""
        k = np.broadcast_to(np.asarray(k, float), (len(self.pts),))
        g = np.maximum(k, .0001)
        for X, idx, back in ((self.v, self.B, self.o), (self.P0, self.i, None)):
            b = np.concatenate([self.pts[idx, :2], np.zeros((len(idx), 1))], 1)
            Y = b + (X - b) * g[idx][:, None]
            if back is not None:
                back.data.vertices.foreach_set("co", Y.astype(np.float32).ravel())
                back.data.update()
            else:
                self.F.P = Y
        self.F.s = self.s0 * np.minimum(1, g[self.i] * 1.2)
        self.F.set(t, amp)


def field(n, x, y, h, seed=1, gap=.16, avoid=()):
    """Points for a Nursery, not nearer than gap to each other, nor inside the circles avoid = [(x, y, r)]."""
    q = random.Random(seed)
    P = []
    for _ in range(n * 40):
        a, b = q.uniform(*x), q.uniform(*y)
        if len(P) < n and all((a - c) ** 2 + (b - d) ** 2 > gap * gap for c, d, _ in P) and all((a - c) ** 2 + (b - d) ** 2 > e * e for c, d, e in avoid):
            P.append((a, b, q.uniform(*h)))
    return P
