"""Kit of film 15: a city of leafcutter ants, seen by two spies who are as big as ants.

Burghi wears an ant suit of cardboard and tape (belly, two more legs on wires, spoons for feelers); Ziad a brown shirt, a collar of leaves and two feelers on a headband.
Ants look along +x and are about 1.7 long at s = 1. Halls of earth with lamps of resin, gardens of cream-white fungus, a meadow of towers."""
import math
import random

import bpy
import cast as C
import club as Q
import grove as G
import hotel as H_
import kit as K
import lake as L
import nerves as W
import numpy as np
import rain as R
import space3 as S3
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
L.LOOK["morn"] = ([(0, (.03, .12, .06)), (.33, (.24, .38, .12)), (.385, (.98, .66, .07)), (.47, (.52, .56, .12)), (.62, (.10, .40, .24)), (1, (.01, .17, .18))], ((5, -3.5, 3.2), 2.5, (1, .74, .36)), (330, (.42, 1, .74)), (.045, .20, .035), (.13, .27, .035), (.05, .08, .055))
L.LOOK["eve"] = ([(0, (.04, .07, .03)), (.33, (.26, .24, .06)), (.39, (.95, .52, .05)), (.48, (.52, .44, .08)), (.64, (.08, .29, .18)), (1, (.01, .09, .09))], ((-6, 2.5, 2.4), 1.7, (1, .58, .18)), (240, (.40, 1, .70)), (.05, .16, .03), (.18, .19, .03), (.035, .05, .030))
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
CARD = lambda: mat("a_cd", (.34, .15, .045), .85, bump=.35, bscale=26, col2=(.27, .11, .03), cscale=5)
TAPE = lambda: mat("a_tp", (.80, .62, .26), .35, coat=.4)
SPOON = lambda: mat("a_sp", (.62, .58, .48), .22, 1.)
WIRE = lambda: mat("a_wr", (.30, .28, .22), .35, 1.)
RED, DARK = (.40, .095, .014), (.17, .045, .010)
EARTH, EARTH2 = (.24, .105, .034), (.40, .20, .058)
GREEN, GREEN2 = (.05, .33, .03), (.17, .46, .04)
FUNGUS = (.86, .80, .56)


# ---------------------------------------------------------------- the two spies
def burghi():
    """Burghi, the sixth-legged agent. Objects: "sbel" (the big belly behind), "sleg.0..3" (the extra legs on wires; .3 can fall off), "sfeel.±1" (the spoons)."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    V.lathe("sv", [(.262, .045), (.292, .06), (.306, .19), (.296, .33), (.246, .42), (.232, .42), (.272, .33), (.284, .19)], CARD(), B, n=60, sy=.92)
    for i, a in enumerate((.7, 2.2, 3.9, 5.4)):
        K.prim("cube", "st", TAPE(), B, loc=(.304 * math.cos(a), .282 * math.sin(a), .22), rot=(0, .5 * (-1) ** i, a), scale=(.004, .028, .075), size=2)
    E = K.empty("sbel", (0, .24, .14), B)
    v, n, m = [], 30, 16
    for j in range(m):
        q = j / (m - 1)
        r = .235 * math.sin(PI * min(1, q * .97 + .03)) ** .62 * (1 + .035 * math.cos(q * 22))
        for i in range(n):
            a = 2 * PI * i / n
            v.append((r * math.cos(a), .02 + .60 * q, r * math.sin(a) * .92 + .05 * math.sin(PI * q)))
    K.mesh("sb", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], CARD(), E)
    for q in (.30, .52, .74):
        r = .235 * math.sin(PI * (q * .97 + .03)) ** .62 + .004
        K.tube("sb", [(r * math.cos(a), .02 + .60 * q, r * math.sin(a) * .92 + .05 * math.sin(PI * q)) for a in np.linspace(0, 2 * PI, 30)], .011, TAPE(), E)
    k = 0
    for z in (.26, .10):
        for s in (-1, 1):
            e = K.empty("sleg.%d" % k, (s * .27, .06, z), B)
            K.tube("sl", [(0, 0, 0), (s * .14, 0, .10), (s * .24, 0, -.04)], .010, WIRE(), e)
            K.tube("sl", [(s * .24, 0, -.04), (s * .30, 0, -.16), (s * .27, 0, -.27)], .024, CARD(), e, [1.2, 1, .7])
            K.prim("uv_sphere", "sl", mat("a_kn", (.55, .24, .04), .6), e, loc=(s * .27, 0, -.28), radius=.034, segments=20, ring_count=12)
            k += 1
    K.tube("sh", [(.318 * math.cos(a), .02 + .275 * math.sin(a), .365 + .02 * math.sin(a)) for a in np.linspace(-.15, PI + .15, 24)], .016, CARD(), H)
    for s in (-1, 1):
        e = K.empty("sfeel.%d" % s, (s * .15, .0, .42), H)
        K.tube("sf", [(0, 0, 0), (s * .05, .01, .13), (s * .10, -.05, .25)], .009, SPOON(), e)
        o = K.prim("uv_sphere", "sf", SPOON(), e, loc=(s * .118, -.085, .300), scale=(.046, .018, .066), segments=30, ring_count=18)
        o.rotation_euler = (.55, s * .35, 0)
        K.prim("cube", "sf", TAPE(), e, loc=(0, 0, .02), scale=(.022, .022, .018), size=2, bevel=.006)
    return b


def jiggle(t, k=1., walk=0.):
    """The suit follows late: spoons, wire legs, the belly behind."""
    O = bpy.data.objects
    for s in (-1, 1):
        O["sfeel.%d" % s].rotation_euler = (.13 * k * math.sin(t * 6.1 + s), .10 * k * math.sin(t * 7.3 + 2 * s), 0)
    for i in range(4):
        s = -1 if i % 2 == 0 else 1
        O["sleg.%d" % i].rotation_euler = (.12 * k * math.sin(t * 5.2 + i) + .5 * walk * math.sin(t * 9 + i * PI / 2), .16 * k * math.sin(t * 6.4 + i * 1.3) * s, 0)
    O["sbel"].rotation_euler = (.05 * k * math.sin(t * 4.3), 0, .07 * k * math.sin(t * 3.7))


def scout():
    """Burghi before the disguise: a lamp on a band round the head. "blamp" = its light."""
    b = C.robot()
    H = bpy.data.objects["b_head"]
    K.tube("hb", [(.250 * math.cos(a), .0 + .215 * math.sin(a), .385 + .02 * math.sin(a)) for a in np.linspace(-PI, PI, 50)], .018, mat("a_bd", (.30, .13, .03), .8), H)
    K.prim("cylinder", "hb", WIRE(), H, loc=(0, -.232, .432), rot=(PI / 2 - .1, 0, 0), radius=.046, depth=.07, vertices=40, bevel=.01)
    K.prim("cylinder", "hb", K.pbr("a_le", (1, .8, .4), .2, emit=(1, .74, .30), es=4), H, loc=(0, -.271, .428), rot=(PI / 2 - .1, 0, 0), radius=.036, depth=.01, vertices=40)
    l = K.light("SPOT", (0, -.31, .43), 260, (1, .80, .45), .05, None, H, 52, .6)
    l.rotation_euler = (PI / 2 - .12, 0, 0)
    l.name, l.visible_glossy = "blamp", False
    return b


def ziad(loc=(0, 0, 0), rot=0., agent=True):
    """Ziad the agent: a dark brown shirt, olive trousers, a collar of leaves, a headband with two feelers (agent=False: only a head lamp). S3.wear(z) after K.face() (Q.zi does it)."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_bra", (.21, .080, .022), .75, bump=.3, bscale=60, sss=.04), K.pbr("z_olv", (.085, .10, .035), .8, bump=.25, bscale=60)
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
    E = K.empty("zag", (0, 0, 0))
    lf = leafmat()
    for i in range(11 if agent else 0):                                                             # the collar; z = 0 is the headband
        a = 2 * PI * i / 11 + .1
        e = K.empty("zlf", (.088 * math.cos(a), .012 + .090 * math.sin(a), -.285), E)
        e.rotation_euler = (0, .62 + .10 * math.sin(i * 2.3), a)
        N = 9
        v = [(q * .155, w * .052 * math.sin(PI * min(1, q * .93 + .07)) ** .8, -.02 * abs(w) + .03 * math.sin(PI * q)) for q in np.linspace(0, 1, N) for w in (-1, -.5, 0, .5, 1)]
        K.mesh("zl", v, [(j * 5 + k, j * 5 + k + 1, (j + 1) * 5 + k + 1, (j + 1) * 5 + k) for j in range(N - 1) for k in range(4)], lf, e).modifiers.new("t", "SOLIDIFY").thickness = .006
    K.tube("zh", [(.128 * math.cos(a), .006 + .142 * math.sin(a), .010 * math.sin(a)) for a in np.linspace(0, 2 * PI, 40)], .011, CARD(), E)
    if not agent:
        K.prim("cylinder", "zh", WIRE(), E, loc=(0, -.150, .012), rot=(PI / 2, 0, 0), radius=.030, depth=.035, vertices=30, bevel=.005)
        K.prim("cylinder", "zh", K.pbr("a_le", (1, .8, .4), .2, emit=(1, .74, .30), es=4), E, loc=(0, -.169, .012), rot=(PI / 2, 0, 0), radius=.024, depth=.006, vertices=30)
        l = K.light("SPOT", (0, -.18, .012), 120, (1, .80, .45), .04, None, E, 50, .6)
        l.rotation_euler, l.name, l.visible_glossy = (PI / 2, 0, 0), "zlamp", False
    for s in (-1, 1) if agent else ():
        K.tube("zh", [(s * .050, -.120, .0), (s * .085, -.15, .13), (s * .15, -.24, .17)], .007, WIRE(), E)
        K.prim("uv_sphere", "zh", mat("a_kn", (.55, .24, .04), .6), E, loc=(s * .155, -.247, .172), radius=.024, segments=20, ring_count=12)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.760)))
    return z


# ---------------------------------------------------------------- the ants
class Ant:
    """kind: "worker", "guard" (a head like a door), "minim" (round and tiny, set s yourself), "old" (greyer, one bent feeler), "stone" (armour), "queen" (big belly, s ~3).
    wings: four long wings (set flap). white: the pharmacy on the breast.
    set(t, walk, yaw, pitch, jaw, feel, wide, blink, brow, look, flap, bob)"""

    def __init__(self, s=1., kind="worker", wings=False, white=False, col=None):
        E = self.E = K.empty("ant", (0, 0, 0))
        E.scale = (s,) * 3
        self.s, self.kind = s, kind
        c0 = col or {"stone": (.62, .56, .40), "old": (.27, .20, .13), "queen": (.36, .085, .014), "minim": (.52, .19, .028), "guard": (.33, .065, .012)}.get(kind, RED)
        c1 = {"stone": (.36, .31, .20), "old": (.12, .09, .06)}.get(kind, DARK)
        c = mat("an_" + kind + str(c0), c0, {"old": .55, "stone": .80}.get(kind, .30), coat={"old": .1, "stone": .05}.get(kind, .7), bump=.15 if kind != "stone" else 1.1, bscale=22, col2=tuple(x * .72 for x in c0), cscale=2.5)
        d = mat("ad_" + kind, c1, .35, coat=.6)
        B = self.B = K.empty("anb", (0, 0, .56), E)
        hs = {"guard": 1.62, "minim": 1.18, "queen": .92}.get(kind, 1.)
        G_ = self.G = K.empty("ang", (-.30, 0, .0), B)
        gs = {"queen": 2.0, "guard": .95}.get(kind, 1.)
        gx = -.36 * gs - .04
        n, m = 48, 28
        v = []
        for j in range(m):
            q = j / (m - 1)
            r = math.sin(PI * q) ** .72
            for i in range(n):
                a = 2 * PI * i / n
                st = 1 - .05 * (abs((q * 5) % 1 - .5) > .43) * (0 < j < m - 1)
                v.append((gx + .38 * gs * -math.cos(PI * q), .275 * gs * r * st * math.cos(a), .02 + .265 * gs * r * st * math.sin(a)))
        K.mesh("an", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], c, G_)
        for x, r in ((-.23, .070), (-.12, .058)):
            K.prim("uv_sphere", "an", d, B, loc=(x, 0, .02), scale=(r, r * .95, r * 1.25), segments=24, ring_count=16)
        K.prim("uv_sphere", "an", c, B, loc=(.08, 0, .02), scale=(.215, .125, .125), segments=36, ring_count=22)
        K.prim("uv_sphere", "an", c, B, loc=(.18, 0, .07), scale=(.125, .135, .115), segments=36, ring_count=22)
        if kind != "minim":
            for x, h in ((.20, .13), (.06, .10), (-.05, .12)):
                for t in (-1, 1):
                    K.prim("cone", "an", d, B, loc=(x, t * .085, .150), rot=(-t * .55, -.35, 0), radius1=.024, radius2=.002, depth=h, vertices=14)
        self.leg = []
        for i, x in enumerate((.20, .08, -.04)):
            for t in (-1, 1):
                e = K.empty("anl", (x, t * .09, -.04), B)
                dx = (.26, .0, -.30)[i]
                K.tube("an", [(0, 0, 0), (dx * .30, t * .24, .20), (dx * .62, t * .43, .22)], .030, c, e, [1.5, 1.15, .8])
                K.tube("an", [(dx * .62, t * .43, .22), (dx * .95, t * .56, -.16), (dx * 1.05, t * .58, -.42), (dx * 1.25, t * .62, -.52)], .022, d, e, [1.3, 1., .7, .4])
                self.leg.append((e, i, t))
        N_ = K.empty("ann", (.30, 0, .085), B)
        H = self.H = K.empty("anh", (0, 0, 0), N_)
        N_.scale = (hs,) * 3
        self.N = N_
        K.prim("uv_sphere", "an", c, H, loc=(.115, 0, .02), scale=(.165, .165, .150), segments=44, ring_count=28)
        for t in (-1, 1):                                                            # the heart: two lobes behind
            K.prim("uv_sphere", "an", c, H, loc=(.045, t * .082, .085), scale=(.125, .105, .115), segments=36, ring_count=22)
            if kind != "minim":
                K.prim("cone", "an", d, H, loc=(-.03, t * .125, .185), rot=(-t * .5, -.7, 0), radius1=.022, radius2=.002, depth=.09, vertices=14)
        self.ey, self.pu, self.li, self.br = [], [], [], []
        er = {"minim": .072, "guard": .052}.get(kind, .070)
        for t in (-1, 1):
            e = K.empty("ane", (.225, t * .092, .075), H)
            K.prim("uv_sphere", "an", mat("an_wh", (.92, .86, .66), .18, coat=1.), e, radius=er, segments=30, ring_count=20)
            p = K.empty("anp", (0, 0, 0), e)
            K.prim("uv_sphere", "an", Q.BLACK(), p, loc=(er * .58, 0, 0), radius=er * .56, segments=24, ring_count=16)
            K.prim("uv_sphere", "an", mat("an_gl", (1, 1, .9), .1, emit=(1, 1, .85), es=1.), p, loc=(er * 1.08, -er * .16, er * .22), radius=er * .13, segments=12, ring_count=8)
            q = K.empty("anlid", (0, 0, 0), e)
            n, m = 24, 9
            v = [(er * 1.07 * math.cos(b) * math.cos(a), er * 1.07 * math.sin(a), er * 1.07 * math.sin(b) * math.cos(a)) for b in np.linspace(0, PI * .95, m) for a in np.linspace(-PI / 2, PI / 2, n)]
            K.mesh("an", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], c, q)
            w = K.empty("anw", (er * .45, 0, er * 1.35), e)
            K.prim("cube", "an", d, w, scale=(.014, er * .85, .010), size=2, bevel=.006)
            self.ey.append(e), self.pu.append(p), self.li.append(q), self.br.append(w)
        self.M = []
        jm = mat("anj_" + kind, (.10, .030, .008) if kind != "stone" else (.22, .18, .10), .25, coat=.8)
        for t in (-1, 1):
            e = K.empty("anm", (.20, t * .085, -.055), H)
            v = []
            P = [(0, 0), (.07, t * .025), (.135, t * .005), (.175, -t * .045), (.185, -t * .085)]
            K.tube("an", [(x, y, -.004 * i) for i, (x, y) in enumerate(P)], .030, jm, e, [1.25, 1.2, 1., .7, .25])
            for i, (x, y) in enumerate(((.11, -.012), (.135, -.030), (.155, -.052))):
                K.prim("cone", "an", mat("an_th", (.62, .50, .26), .25, .3, coat=.8), e, loc=(x, t * y, -.006), rot=(t * PI / 2, 0, t * .5), radius1=.013, radius2=.001, depth=.036, vertices=12)
            self.M.append((e, t))
        self.F = []
        for t in (-1, 1):
            e = K.empty("anf", (.215, t * .048, .125), H)
            K.tube("an", [(0, 0, 0), (.03, t * .10, .17), (.02, t * .15, .25)], .013, d, e, [1.3, 1., 1.])
            f = K.empty("anf2", (.02, t * .15, .25), e)
            K.tube("an", [(0, 0, 0), (.14, t * .05, .015), (.27, t * .07, -.06)] if not (kind == "old" and t > 0) else [(0, 0, 0), (.08, t * .06, -.03), (.10, t * .06, -.16)], .013, d, f, [.9, 1.1, 1.7])
            self.F.append((e, f, t))
        self.wg = []
        if white:
            q = random.Random(3)
            wh = mat("an_ph", (.90, .84, .62), .9, sss=.3, bump=.5, bscale=50, emit=(1, .88, .55), es=.10)
            for i in range(120):
                a, b_ = q.uniform(-2.5, -.6), q.uniform(-1, 1)
                K.prim("ico_sphere", "an", wh, B, loc=(.17 + .125 * b_, .130 * math.cos(a), .035 + .125 * math.sin(a) * (1 - .3 * b_ * b_)), radius=q.uniform(.011, .024), subdivisions=2)
        if kind == "stone":
            q = random.Random(5)
            cr = mat("an_cr", (.88, .74, .42), .10, coat=1., emit=(1, .80, .38), es=.05)
            cp = [K.prim("cone", "an", cr, None, loc=(0, 0, -80), radius1=1, radius2=.30, depth=2.4, vertices=n_) for n_ in (4, 5, 6)]
            for P, n, r in ((B, 190, None), (H, 120, None)):
                for i in range(n):
                    a, b_ = q.uniform(.15, PI - .15), q.uniform(-1, 1)
                    if P is B:
                        c_, s_ = ((.10, 0, .04), (.25, .135, .135)) if i < 75 else ((-.30 + gx, 0, .02), (.36, .27, .26))
                    else:
                        c_, s_ = (.075, 0, .05), (.155, .175, .155)
                    y_ = math.sqrt(max(0, 1 - b_ * b_))
                    nrm = Vector((b_, y_ * math.cos(a), y_ * math.sin(a)))
                    if P is H and nrm.x > .55:
                        continue
                    o = cp[i % 3].copy()
                    bpy.context.scene.collection.objects.link(o)
                    o.parent, o.location = P, Vector(c_) + Vector([x * y for x, y in zip(nrm, s_)])
                    r_ = q.uniform(.018, .042)
                    o.scale = (r_, r_, r_ * q.uniform(.7, 1.3))
                    o.rotation_euler = (nrm + Vector((q.uniform(-.3, .3), q.uniform(-.3, .3), .1))).to_track_quat("Z", "Y").to_euler()
        if wings:
            wm = mat("an_wi", (.85, .66, .30), .15, coat=1., alpha=.38, bump=.5, bscale=9, emit=(1, .72, .28), es=.12)
            for t in (-1, 1):
                for ln, wd, a0 in ((1.45, .24, .0), (.95, .17, .16)):
                    e = K.empty("anwg", (.08 - a0 * .5, t * .07, .15), B)
                    v = [(-ln * q_ + .0, t * (.06 * q_ + wd * r_ * math.sin(PI * min(1, q_ * .86 + .06)) ** .7), .02 * math.sin(4 * q_)) for q_ in np.linspace(0, 1, 16) for r_ in np.linspace(-.35, 1, 7)]
                    o = K.mesh("anwg", v, [(j * 7 + i, j * 7 + i + 1, (j + 1) * 7 + i + 1, (j + 1) * 7 + i) for j in range(15) for i in range(6)], wm, e)
                    o.visible_shadow = False
                    for r_ in (-.3, .15, .6):
                        K.tube("anwg", [(-ln * q_, t * (.06 * q_ + wd * r_ * math.sin(PI * min(1, q_ * .86 + .06)) ** .7), .02 * math.sin(4 * q_) + .004) for q_ in np.linspace(0, .95, 9)], .005, d, e)
                    self.wg.append((e, t, a0))

    def set(self, t, walk=0., yaw=0., pitch=0., roll=0., jaw=0., feel=1., wide=0., blink=9., brow=0., look=(0, 0), flap=0., bob=1., lid=0., belly=0., spread=0.):
        for e, i, s in self.leg:
            p = 10 * t + PI * ((i + (s > 0)) % 2)
            e.rotation_euler = (.20 * s * max(0, math.cos(p)) * walk + .10 * s * spread, 0, .30 * math.sin(p) * walk + s * .0)
        self.B.location.z = .56 + .012 * math.sin(20 * t) * walk + .010 * bob * math.sin(t * 2.3) * (1 - walk)
        self.B.rotation_euler = (.03 * math.sin(10 * t) * walk, 0, 0)
        self.G.rotation_euler = (0, .05 * math.sin(t * 2.1) + belly, .05 * math.sin(10 * t) * walk)
        self.H.rotation_euler = (roll + .03 * math.sin(t * 2.7), pitch + .03 * math.sin(t * 1.9), yaw)
        for e, s in self.M:
            e.rotation_euler.z = s * (.10 + .75 * jaw)
        for e, f, s in self.F:
            e.rotation_euler = (.16 * feel * math.sin(t * 5.1 + 2 * s), .20 * feel * math.sin(t * 6.7 + s), .16 * feel * math.sin(t * 4.3 + s))
            f.rotation_euler = (0, .25 * feel * math.sin(t * 8.3 + 1.4 * s), .20 * feel * math.sin(t * 7.1 + s))
        c = 1. if not 0 <= blink < .2 else max(0., abs(1 - blink / .10))
        for e, p, l, w, s in zip(self.ey, self.pu, self.li, self.br, (-1, 1)):
            e.scale = (1 + .22 * wide,) * 3
            p.rotation_euler = (0, -.55 * look[1], .55 * look[0])
            l.rotation_euler.y = lerp(1.75, .20, lid if c == 1 else max(lid, 1 - c)) - PI / 2 - .95
            w.rotation_euler.x = s * .5 * brow
            w.location.z = .075 + .02 * wide
        for e, s, a0 in self.wg:
            e.rotation_euler = (s * (.12 + (.95 * math.sin(t * 34 + a0 * 3) + .25) * flap), .10 - .10 * flap, -s * (.05 + 1.05 * flap + a0 * flap))

    def put(self, x, y, z=0., rot=0.):
        self.E.location, self.E.rotation_euler = (x, y, z), (0, 0, rot)

    def hide(self, on=True):
        self.E.scale = (1e-4 if on else self.s,) * 3


def clone(a):
    """A second Ant that shares the meshes of a."""
    M = {}
    for o in [a.E] + list(a.E.children_recursive):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        M[o] = c
    for o, c in M.items():
        if o.parent in M:
            c.parent = M[o.parent]
            c.matrix_parent_inverse = o.matrix_parent_inverse.copy()
    N = Ant.__new__(Ant)
    f = lambda v: M[v] if isinstance(v, bpy.types.Object) and v in M else tuple(map(f, v)) if isinstance(v, tuple) else list(map(f, v)) if isinstance(v, list) else v
    for k, v in vars(a).items():
        setattr(N, k, f(v))
    return N


def solid(E, name="sol"):
    """All meshes under the empty E melted into one mesh object at the origin (for crowds). Hides E."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    inv = E.matrix_world.inverted()
    v, f, mi, ms = [], [], [], []
    for o in E.children_recursive:
        if o.type not in ("MESH", "CURVE"):
            continue
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        X, k = inv @ o.matrix_world, len(v)
        v += [tuple(X @ w.co) for w in me.vertices]
        m = o.data.materials[0] if o.data.materials else None
        if m not in ms:
            ms.append(m)
        for p in me.polygons:
            f.append([k + i for i in p.vertices])
            mi.append(ms.index(m))
        ev.to_mesh_clear()
        o.hide_render = True
    me = bpy.data.meshes.new(name)
    me.from_pydata(v, [], f)
    for m in ms:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", mi)
    me.polygons.foreach_set("use_smooth", [True] * len(f))
    return me


class Horde:
    """n small distant ants from two frozen steps, with a sail each if sail. set(t, P, A): places and headings; s = size."""

    def __init__(self, n, s=1., sail=True, kind="worker", seed=1):
        self.me = []
        for k in range(2):
            a = Ant(1., kind)
            a.set(.157 + .314 * k, 1.)
            if sail:
                hold(a, piece(None, .85, seed + k), 0)
            self.me.append(solid(a.E))
        q = random.Random(seed)
        self.O, self.p, self.s = [], [q.random() for _ in range(n)], [s * q.uniform(.85, 1.15) for _ in range(n)]
        for i in range(n):
            o = bpy.data.objects.new("hor", self.me[i % 2])
            bpy.context.scene.collection.objects.link(o)
            self.O.append(o)

    def set(self, t, P, A, walk=1.):
        for i, (o, p, a) in enumerate(zip(self.O, P, A)):
            u = t * 4.2 * walk + self.p[i]
            o.data = self.me[int(u) % 2]
            o.location = (p[0], p[1], p[2] + .05 * self.s[i] * abs(math.sin(PI * u)))
            o.rotation_euler = (.05 * math.sin(PI * u), 0, a)
            o.scale = (self.s[i],) * 3


# ---------------------------------------------------------------- leaves
def leafmat(k=0):
    return mat("a_lf%d" % k, (GREEN, (.10, .40, .03), (.03, .24, .06), (.42, .40, .03))[k], .42, coat=.45, bump=.35, bscale=9, col2=(GREEN2, (.30, .52, .04), (.08, .36, .06), (.62, .50, .05))[k], cscale=1.6, sss=.15)


def piece(par=None, r=.8, seed=1, k=None):
    """A cut piece of leaf that stands up (in the xz plane, the straight side with the main vein down): the sail of a carrier."""
    q = random.Random(seed)
    E = K.empty("pce", (0, 0, 0), par)
    k = q.randrange(3) if k is None else k
    n, m = 40, 7
    a1, a2, a3 = q.uniform(.03, .09), q.uniform(0, 6), q.uniform(.02, .05)
    R_ = lambda a: r * (.72 + .28 * math.sin(a) + a1 * math.sin(3 * a + a2) + a3 * math.sin(11 * a + a2))
    v = []
    for j in range(m):
        f = j / (m - 1)
        for i in range(n):
            a = PI * i / (n - 1)
            x, z = f * R_(a) * math.cos(a), f * R_(a) * math.sin(a) * 1.05
            v.append((x, .10 * r * math.sin(2.4 * x / r + a2) * f + .05 * r * math.sin(5 * z / r + a2), z))
    K.mesh("pce", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], leafmat(k), E).modifiers.new("t", "SOLIDIFY").thickness = .022 * r
    vm = mat("a_vn", (.34, .50, .10), .5, coat=.3)
    for i in range(6):
        a = .35 + (PI - .7) * i / 5
        K.tube("pcv", [(.92 * f * R_(a) * math.cos(a), .10 * r * math.sin(2.4 * f * R_(a) * math.cos(a) / r + a2) * f + .05 * r * math.sin(5 * f * R_(a) * math.sin(a) / r + a2), .92 * f * R_(a) * math.sin(a) * 1.05) for f in (0, .35, .7, 1)], .012 * r, vm, E, [1.8, 1.3, .8, .3])
    return E


def hold(a, E, tilt=.35, turn=.5):
    """The piece of leaf in the jaws of ant a, over its back."""
    E.parent = a.H
    E.location, E.rotation_euler = (.30, 0, -.02), (.0, -tilt, turn)
    return E


def bigleaf(L_=9., w=3.0, k=0, bite=(), n=120, m=60, wave=.35, par=None):
    """A whole leaf as big as a square, lying along +x from 0 to L_. bite = [(x, y, r)] pieces already cut out. Returns (object, z(x, y))."""
    z = lambda x, y: wave * math.sin(x * .55) + .10 * wave * math.sin(3 * x) + .16 * abs(y) ** 1.2 - .06 * abs(math.sin((x - abs(y) * .8) * 3.3)) ** 6 * -1
    hw = lambda q: w * math.sin(PI * min(1, q * .94 + .05)) ** .75
    v = [(L_ * i / (n - 1), hw(i / (n - 1)) * (2 * j / (m - 1) - 1), 0) for i in range(n) for j in range(m)]
    v = [(x, y, z(x, y)) for x, y, _ in v]
    f = [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]
    ins = lambda p: any(math.hypot(p[0] - x, p[1] - y) < r for x, y, r in bite)
    f = [k_ for k_ in f if not ins([sum(v[i][c] for i in k_) / 4 for c in (0, 1)])]
    o = K.mesh("blf", v, f, leafmat(k), par)
    o.modifiers.new("t", "SOLIDIFY").thickness = .05
    vm = mat("a_vn", (.34, .50, .10), .5, coat=.3)
    K.tube("blv", [(x, 0, z(x, 0) + .02) for x in np.linspace(-.6, L_ * .98, 40)], .10, vm, par, list(np.linspace(1.5, .25, 40)))
    for i in range(1, 12):
        x0 = L_ * i / 13
        for s in (-1, 1):
            P = [(x0 + .8 * y, s * y) for y in np.linspace(0, hw(min(1, x0 / L_ + .08)) * .86, 10)]
            P = [p for p in P if not ins(p) and p[0] < L_ * .97]
            if len(P) > 3:
                K.tube("blv", [(x, y, z(x, y) + .015) for x, y in P], .040, vm, par, list(np.linspace(1.3, .3, len(P))))
    return o, z


# ---------------------------------------------------------------- the meadow of towers
class Meadow:
    """We are as big as ants: blades of grass like towers, a road of polished earth along y (x = road(y)), pebbles like rocks, drops of dew. set(t) = wind."""

    def __init__(self, look="day", k=1., n=70, road=True, seed=1, clear=2.0, size=(60, 60), dew=26, moon=None, back=(3, 34), hmax=13.):
        L.sky(look, 60, k * (1.9 if look == "night" else 1.), moon)
        q = random.Random(seed)
        self.road = lambda y: .9 * math.sin(y * .16 + seed) - .9 * math.sin(seed)
        self.clear = clear
        nn = 170
        self.h = h = lambda x, y: (.55 * seg(abs(x - self.road(y)), clear * .75, clear * 1.5) if road else .0) * (.55 + .9 * abs(K.fbm(x * .5, y * .5, seed, 4))) + .10 * K.fbm(x * .8, y * .8, seed, 4) * (seg(abs(x - self.road(y)), clear * .6, clear) if road else 1)
        g = {"night": ((.085, .070, .032), (.15, .105, .040)), "eve": ((.13, .070, .025), (.20, .11, .03))}.get(look, ((.17, .085, .030), (.27, .15, .045)))
        v = [(size[0] * (i / (nn - 1) - .5), -12 + size[1] * j / (nn - 1)) for j in range(nn) for i in range(nn)]
        K.mesh("mgr", [(x, y, h(x, y)) for x, y in v], [(j * nn + i, j * nn + i + 1, (j + 1) * nn + i + 1, (j + 1) * nn + i) for j in range(nn - 1) for i in range(nn - 1)], K.pbr("mgr", g[0], .92, bump=1., bscale=9, col2=g[1], cscale=1.2), None)
        gc = {"night": ((.030, .20, .045), (.08, .30, .05)), "eve": ((.10, .20, .03), (.26, .28, .04))}.get(look, ((.05, .30, .03), (.18, .46, .04)))
        P = []
        for k_ in range(5):
            m = K.pbr("bld%d" % k_, gc[0], .5, coat=.25, bump=.3, bscale=3, col2=gc[1], cscale=.5 + .1 * k_, sss=.12)
            H, w, ln, N = 1., q.uniform(.030, .046), q.uniform(.10, .34), 26
            v = []
            for j in range(N):
                f = j / (N - 1)
                ww = w * (1 - f ** 2.6) + .001
                for i, s in enumerate((-1, -.5, 0, .5, 1)):
                    v.append((s * ww, ln * f ** 2.2 + .35 * ww * abs(s), H * (f - .5 * ln * f ** 4)))
            o = K.mesh("bld", v, [(j * 5 + i, j * 5 + i + 1, (j + 1) * 5 + i + 1, (j + 1) * 5 + i) for j in range(N - 1) for i in range(4)], m)
            o.location = (0, 0, -80)
            o.modifiers.new("t", "SOLIDIFY").thickness = .006
            P.append(o)
        self.B = []
        for i in range(n):
            for _ in range(30):
                y = q.uniform(*back)
                x = self.road(y) + q.choice((-1, 1)) * (clear * 1.35 + q.random() ** 1.5 * (4 + .75 * abs(y)))
                if abs(x) < 26:
                    break
            for _ in range(q.choice((1, 2, 3))):
                o = P[q.randrange(5)].copy()
                bpy.context.scene.collection.objects.link(o)
                x_, y_ = x + q.uniform(-.7, .7), y + q.uniform(-.5, .5)
                if abs(x_ - self.road(y_)) < clear * 1.15:
                    continue
                o.location = (x_, y_, h(x_, y_) - .1)
                H = q.uniform(.45, 1.) * hmax
                o.scale = (H * q.uniform(.75, 1.2),) + (H, H)
                r = q.uniform(0, 6.3)
                o.rotation_euler = (q.uniform(-.1, .1), 0, r)
                self.B.append((o, q.uniform(0, 6), o.rotation_euler.copy()))
        st = K.pbr("mst", (.36, .27, .15), .8, bump=.7, bscale=5, col2=(.20, .18, .11), cscale=1.4)
        for i in range(60):
            y = q.uniform(-4, 22)
            x = self.road(y) + q.choice((-1, 1)) * q.uniform(clear * 1.02, clear * 1.2 + .5 * abs(y) + 2)
            r = q.uniform(.08, .42)
            o = L.blob(None, (x, y, h(x, y) + r * .3), r, st, i, .7, .22, 3)
        dm = mat("a_dw", (.80, 1, .88), .02, coat=1., alpha=.22, emit=(.3, 1, .6), es=.03)
        for i in range(dew):
            y = q.uniform(-1, 9)
            x = self.road(y) + q.choice((-1, 1)) * q.uniform(clear * 1.2, clear + 3.5)
            r = q.uniform(.06, .24)
            o = K.prim("uv_sphere", "dew", dm, None, loc=(x, y, h(x, y) + r * .85), scale=(r, r, r * .9), segments=36, ring_count=24)
            o.visible_shadow = False

    def set(self, t, k=1.):
        for o, p, r in self.B:
            o.rotation_euler = (r.x + .030 * k * math.sin(t * .9 + p), .035 * k * math.sin(t * 1.1 + p * 1.7), r.z)


def road(M, s, side=0.):
    """A point s along the road of Meadow M and the heading towards the camera (-y)."""
    x = M.road(s) + side
    return (x, s, M.h(x, s)), math.atan2(-1, -(M.road(s) - M.road(s - .1)) / .1)


# ---------------------------------------------------------------- under the ground
def earth(k=0):
    return mat("a_ea%d" % k, (EARTH, (.105, .060, .030))[k], .92, bump=1.1, bscale=6, col2=(EARTH2, (.18, .12, .045))[k], cscale=1.3)


def hall(size=(6., 6.5, 3.4), c=(0, .4, 0), seed=1., k=1., key=(1, .62, .26), fill=(.35, 1, .66), roots=9, kind=0, hole=None, flat=.10, world=(.030, .020, .008)):
    """A hall in the earth, open towards the camera. hole = (x, z, r): a round way out in the back wall. Returns floor height f(x, y)."""
    K.world(world, 1)
    n, m = 120, 64
    v = []
    for j in range(m):
        q = lerp(-.12, 1.0, j / (m - 1)) * PI
        for i in range(n):
            a = lerp(-.30, PI + .30, i / (n - 1))
            d = Vector((math.cos(a) * math.sin(q), math.sin(a) * math.sin(q), math.cos(q)))
            r = 1 + .15 * K.fbm(d.x * 2.3, d.y * 2.3, d.z * 2.3 + seed, 4)
            v.append((c[0] + d.x * size[0] * r, c[1] + d.y * size[1] * r, size[2] * .38 + d.z * size[2] * .80 * r))
    f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)]
    if hole:
        cen = lambda q: [sum(v[p][e] for p in q) / 4 for e in range(3)]
        f = [q for q in f if not (cen(q)[1] > c[1] and math.hypot(cen(q)[0] - hole[0], cen(q)[2] - hole[1]) < hole[2])]
    K.mesh("hal", v, f, earth(kind))
    fh = lambda x, y: flat * K.fbm(x * .9, y * .9, seed, 3) + .03 * K.fbm(x * 3, y * 3, seed, 3)
    nx, ny = 130, 110
    X0, X1, Y0, Y1 = c[0] - size[0] * 1.15, c[0] + size[0] * 1.15, -6., c[1] + size[1] * 1.15
    v = [(lerp(X0, X1, i / (nx - 1)), lerp(Y0, Y1, j / (ny - 1))) for j in range(ny) for i in range(nx)]
    K.mesh("haf", [(x, y, fh(x, y)) for x, y in v], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], earth(kind))
    q = random.Random(int(seed * 7))
    rt = mat("a_rt", (.46, .27, .09), .85, bump=.5, bscale=14)
    top = size[2] * 1.12
    for i in range(roots):
        x, y = c[0] + q.uniform(-.62, .62) * size[0], c[1] + q.uniform(.15, .62) * size[1]
        K.tube("rtt", [(x, y, top + .3), (x + q.uniform(-.3, .3), y, top * .82), (x + q.uniform(-.5, .5), y - .1, top * q.uniform(.55, .75))], .075, rt, None, [1.6, .9, .2])
    K.light("AREA", (c[0] - .5 * size[0], -3.2, size[2]), 420 * k, key, 1.4, (c[0], c[1] + .4, .8)).visible_glossy = False
    K.light("AREA", (c[0] + .62 * size[0], c[1] + .6, size[2] * .85), 260 * k, fill, 1.6, (c[0], c[1], .7)).visible_glossy = False
    return fh


class Lamps:
    """Drops of honey-coloured resin that shine, hanging from a root or stuck to the wall. P = [(x, y, z, r)]. set(t, k)"""

    def __init__(self, P, watt=26, col=(1, .66, .20), stalk=True):
        self.m = K.pbr("rsn", (.46, .17, .004), .12, coat=1., sss=.2, emit=(1, .40, .01), es=.50)
        self.L = []
        for i, (x, y, z, r) in enumerate(P):
            V.lathe("rsn", [(0, -1.05 * r), (.62 * r, -.85 * r), (.95 * r, -.30 * r), (.88 * r, .25 * r), (.48 * r, .75 * r), (.16 * r, 1.15 * r), (.0, 1.5 * r)], self.m, None, n=36).location = (x, y, z)
            if stalk:
                K.tube("rsk", [(x, y, z + 1.3 * r), (x + .05, y, z + 1.3 * r + .5), (x + .02, y + .1, z + 1.3 * r + 1.6)], .03, mat("a_rt", (.46, .27, .09), .85, bump=.5, bscale=14))
            if watt:
                l = K.light("POINT", (x, y - 2.0 * r, z - 1.0 * r), watt, col, .12)
                l.visible_glossy = False
                self.L.append(l)
        self.w = watt

    def set(self, t, k=1.):
        self.m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .55 * k * (1 + .06 * math.sin(t * 2))
        for i, l in enumerate(self.L):
            l.data.energy = self.w * k * (1 + .08 * math.sin(t * 2.3 + i * 2))


class Garden:
    """The crop: a cream-white city of soft towers with fine threads; pearls = bunches of round food on top. P = [(x, y, z, R)].
    ill(k): droops and turns grey. pos(i) = top of heap i."""

    def __init__(self, P, seed=1, n=34, pearls=10, glow=.10, fuzz=0):
        q = random.Random(seed)
        self.P = P
        self.m = m = K.pbr("fgs", FUNGUS, .75, sss=.35, bump=.9, bscale=14, emit=(1, .82, .44), es=glow, col2=(.93, .90, .72), cscale=2.5)
        self.g = glow
        T = []
        for k in range(4):                                                           # four kinds of tower
            E = []
            n_, m_ = 26, 20
            v = []
            for j in range(m_):
                f = j / (m_ - 1)
                r = .16 * (1 - .35 * f) * (1 + .22 * math.sin(f * (13 + 3 * k) + k)) * math.sqrt(max(0, 1 - max(0, (f - .82) / .18) ** 2))
                for i in range(n_):
                    a = 2 * PI * i / n_
                    r_ = r * (1 + .30 * K.fbm(2 * math.cos(a) + k * 7, 2 * math.sin(a), f * 5, 4))
                    v.append((r_ * math.cos(a) + .05 * math.sin(3 * f + k), r_ * math.sin(a), f))
            o = K.mesh("fgt", v, [(j * n_ + i, j * n_ + (i + 1) % n_, (j + 1) * n_ + (i + 1) % n_, (j + 1) * n_ + i) for j in range(m_ - 1) for i in range(n_)], m)
            o.location = (0, 0, -60)
            T.append(o)
        b0 = K.prim("ico_sphere", "fgk", m, None, loc=(0, 0, -60), subdivisions=3, radius=1)
        self.pm = K.pbr("prl", (.95, .84, .50), .12, coat=1., sss=.4, emit=(1, .80, .32), es=.22)
        p0 = K.prim("uv_sphere", "prl", self.pm, None, loc=(0, 0, -60), radius=1, segments=24, ring_count=16)
        self.T, self.pl = [], []
        for h_, (x, y, z, Rr) in enumerate(P):
            L.blob(None, (x, y, z), Rr * .98, m, seed + h_, .62, .20, 4)
            for i in range(n):
                a, r = q.uniform(0, 6.3), Rr * .94 * math.sqrt(q.random())
                o = T[q.randrange(4)].copy()
                bpy.context.scene.collection.objects.link(o)
                e = 1 - (r / Rr) ** 2
                s = Rr * (.42 + .62 * e) * q.uniform(.6, 1.05)
                o.location = (x + r * math.cos(a), y + r * math.sin(a), z + Rr * .42 * e)
                o.scale = (Rr * q.uniform(.75, 1.15),) * 2 + (s,)
                o.rotation_euler = (-.45 * r / Rr * math.sin(a), .45 * r / Rr * math.cos(a), q.uniform(0, 6))
                self.T.append((o, o.scale.copy(), o.rotation_euler.copy(), q.uniform(-1, 1), q.uniform(0, 6)))
                if i < pearls:
                    X = o.rotation_euler.to_matrix() @ Vector((0, 0, s)) + o.location
                    for k in range(9):
                        g = p0.copy()
                        bpy.context.scene.collection.objects.link(g)
                        rr = Rr * q.uniform(.040, .062)
                        d = Vector((q.gauss(0, 1), q.gauss(0, 1), abs(q.gauss(0, 1)))).normalized() * rr * 1.7
                        g.location, g.scale = X + d, (rr,) * 3
                        self.pl.append(g)
            for i in range(n):
                a, r = q.uniform(0, 6.3), Rr * q.uniform(.75, 1.04)
                o = b0.copy()
                bpy.context.scene.collection.objects.link(o)
                o.location = (x + r * math.cos(a), y + r * math.sin(a), z + Rr * .10 * q.random())
                o.scale = (Rr * q.uniform(.07, .17),) * 3
        self.X = self.m.node_tree.nodes["Principled BSDF"].inputs
        self.rmp = [n_ for n_ in self.m.node_tree.nodes if n_.type == "VALTORGB"][0].color_ramp.elements

    def set(self, t=0., ill=0., k=1.):
        self.X["Emission Strength"].default_value = self.g * k * (1 + .10 * math.sin(t * 1.7)) * (1 - ill)
        for e, c, d in zip(self.rmp, (FUNGUS, (.93, .90, .72)), ((.13, .125, .10), (.24, .22, .17))):
            e.color = tuple(lerp(a, b, ill) for a, b in zip(c, d)) + (1,)
        for o, s, r, a, p in self.T:
            o.scale = (s[0], s[1], s[2] * (1 - .42 * ill * (1 + .3 * a)))
            o.rotation_euler = (r.x + .75 * ill * a + .012 * math.sin(t + p), r.y + .7 * ill * math.sin(p) + .012 * math.cos(t * 1.2 + p), r.z)
        for g in self.pl:
            g.hide_render = ill > .5


def spores(n=140, box=((-4, 4), (-2, 5), (.1, 3.4)), seed=1, col=(1, .84, .46), es=1.6, r=.012):
    """Fine dust that floats in the light. Returns set(t, k)."""
    q = np.random.default_rng(seed)
    D = W.Dots(n, col, es, "spr")
    D.o.visible_shadow = False
    X, f, s = q.uniform([b[0] for b in box], [b[1] for b in box], (n, 3)), q.uniform(0, 6.3, n), q.uniform(.4, 1.2, n)

    def mv(t, k=1.):
        D.set(X + np.stack([.22 * np.sin(f + t * .7), .15 * np.cos(f + t * .5), .22 * np.sin(f * 2 + t * .6)], 1), r * s * k + 1e-5)
    return mv


class Cut:
    """The city cut open: a wall of earth in the xz plane with rooms and passages in it. ROOMS = [(x, z, r)], WAYS = [(i, j)].
    Gardens and lamps sit in the rooms. set(t, k(i) -> 0..1 light)"""

    def __init__(self, ROOMS, WAYS, x=(-7, 7), z=(-9, 1.2), n=260, seed=1, lamps=40, grass=True, y=0., garden=True, depth=.95, watt=13):
        self.R = ROOMS
        m = int(n * (z[1] - z[0]) / (x[1] - x[0]))
        X, Z = np.meshgrid(np.linspace(*x, n), np.linspace(*z, m))
        D = .10 * np.array([[K.fbm(a * 1.4, b * 1.4, seed, 4) for a, b in zip(p, q)] for p, q in zip(X, Z)])
        w = .07 * np.array([[K.fbm(a * 2.4, b * 2.4, seed + 5, 3) for a, b in zip(p, q)] for p, q in zip(X, Z)])
        d = np.zeros_like(X)
        for a, b, r in ROOMS:
            e = np.hypot(X - a, (Z - b) * 1.25) / r + w / r
            d = np.maximum(d, depth * min(1, r * 1.6) * np.sqrt(np.clip(1 - e ** 2, 0, 1)))
        for i, j in WAYS:
            (a, b, _), (c, e, _) = ROOMS[i], ROOMS[j]
            u = np.clip(((X - a) * (c - a) + (Z - b) * (e - b)) / max(1e-6, (c - a) ** 2 + (e - b) ** 2), 0, 1)
            bend = .16 * np.sin(u * 2 * PI + i)
            g = np.hypot(X - a - u * (c - a) - bend, Z - b - u * (e - b)) + w
            d = np.maximum(d, .42 * np.sqrt(np.clip(1 - (g / .19) ** 2, 0, 1)))
        Y = y + d + D * (d < .02)
        v = np.stack([X, Y, Z], 2).reshape(-1, 3)
        K.mesh("cut", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], earth(0))
        q = random.Random(seed)
        self.G = Garden([(a, y + depth * min(1, r * 1.6) * .45, b - r * .62, r * .52) for a, b, r in ROOMS if r > .28], seed, 12, 0, .16) if garden else None
        big = sorted(range(len(ROOMS)), key=lambda i: -ROOMS[i][2])[:lamps]
        self.L = []
        for i in big:
            a, b, r = ROOMS[i]
            l = K.light("POINT", (a, y + .12, b + r * .45), watt * r * r * 4, (1, .80, .30), .06)
            l.visible_glossy = False
            self.L.append((i, l, l.data.energy))
            K.prim("uv_sphere", "clp", mat("a_clp", (.9, .4, .04), .2, emit=(1, .44, .06), es=2.6), None, loc=(a, y + .30, b + r * .55), radius=.045, segments=16, ring_count=10)
        if grass:
            pts = [(q.uniform(*x), y + q.uniform(.0, 2.2)) for _ in range(500)]
            L.Grass(pts, lambda a, b: z[1] - .02, "day", (.10, .30))

    def set(self, t, k=lambda i: 1.):
        for i, l, e in self.L:
            l.data.energy = e * k(i) * (1 + .08 * math.sin(t * 2 + i))


def city(n=26, seed=1, x=(-6.4, 6.4), z=(-8.2, -.7), r=(.40, .86)):
    """Rooms and passages for Cut: a tree of rooms that grows down from the gate at (0, 0.7)."""
    q = random.Random(seed)
    RM, WY = [(0, .9, .22)], []
    for _ in range(4000):
        if len(RM) >= n:
            break
        a, b, c = q.uniform(*x), q.uniform(*z), q.uniform(*r)
        d = [(math.hypot(a - p, b - s) - c - t, i) for i, (p, s, t) in enumerate(RM)]
        if min(d)[0] < .22 or min(d)[0] > 1.1 and len(RM) > 1:
            continue
        up = [e for e in d if RM[e[1]][1] > b - .2] or d
        WY.append((min(up)[1], len(RM)))
        RM.append((a, b, c))
    return RM, WY


class Sandwich:
    """Burghi's emergency food: two slices of bread, cheese that hangs out, a leaf. s = 1 is .3 wide. set(ill) lets it grow a green fur (fur=True)."""

    def __init__(self, par=None, s=1., fur=False, loc=(0, 0, 0)):
        E = self.E = K.empty("swc", loc, par)
        E.scale = (s,) * 3
        br, cr = R.mat("s_br", (.82, .58, .26), .85, bump=.8, bscale=30), R.mat("s_cr", (.42, .17, .04), .7, bump=.4, bscale=30)
        ch, lt = R.mat("s_ch", (.95, .56, .04), .35, coat=.4, sss=.2), R.mat("s_lt", (.16, .48, .05), .5, coat=.3)
        for z, r in ((-.038, .06), (.044, -.05)):
            K.prim("cube", "sw", cr, E, loc=(0, 0, z), rot=(0, r * .3, r), scale=(.155, .130, .026), size=2, bevel=.02)
            K.prim("cube", "sw", br, E, loc=(0, 0, z), rot=(0, r * .3, r), scale=(.143, .118, .0285), size=2, bevel=.015)
        o = K.prim("cube", "sw", ch, E, rot=(0, 0, .62), scale=(.150, .150, .010), size=2, bevel=.005)
        n = 60
        v = [((.165 + .018 * math.sin(9 * a) * f) * math.cos(a) * f, (.142 + .018 * math.sin(9 * a) * f) * math.sin(a) * f, .016 + .010 * math.sin(11 * a) * f) for f in (0, .5, 1) for a in np.linspace(0, 2 * PI, n)]
        K.mesh("sw", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(2) for i in range(n - 1)], lt, E)
        self.F = []
        if fur:
            q = random.Random(4)
            fm = [R.mat("s_f%d" % k, c, .9, sss=.3, bump=.6, bscale=30, emit=c, es=.35) for k, c in enumerate(((.20, .50, .08), (.10, .36, .10), (.55, .62, .22)))]
            for i in range(210):
                x, y = q.uniform(-.15, .15), q.uniform(-.125, .125)
                z = .084 if q.random() < .7 else q.uniform(-.07, .07)
                if z < .08:
                    y = -.132
                h, f = q.uniform(.03, .10) * (1 - 2.5 * abs(x)), fm[q.randrange(3)]
                e = K.empty("fur", (x, y, z), E)
                e.rotation_euler = (q.uniform(-.4, .4) + (1.2 if z < .08 else 0), q.uniform(-.4, .4), 0)
                K.tube("fr", [(0, 0, 0), (.006, 0, h * .5), (0, .006, h)], .003, f, e)
                K.prim("uv_sphere", "fr", f, e, loc=(0, .006, h), radius=q.uniform(.008, .015), segments=12, ring_count=8)
                self.F.append((e, q.uniform(0, 6)))

    def set(self, t, k=1.):
        for e, p in self.F:
            e.scale = (max(1e-3, k),) * 3
            e.rotation_euler.z = .3 * math.sin(t * 1.7 + p)


def night(k=1., h=None, trees=26, clear=((-3, 3), (-9, 4)), grass=800, **a):
    """The forest at normal size: moon, trees with flat crowns, short grass."""
    return L.Country("night", None, **dict(dict(h=h or (lambda x, y: .10 * K.fbm(x * .7, y * .7, 2., 3) + .05 * max(0, abs(x) - 4) ** 1.4 + .04 * max(0, y - 5) ** 1.3), trees=trees, clear=clear, grass=grass, k=2.0 * k, bush=26, moon=(-10, 19)), **a))


class Fly:
    """The hump-backed fly that hunts ants: along +x, about 1 long, big eyes, wings that blur, a needle behind. set(t, look, mad, tilt)"""

    def __init__(self, s=1.):
        E = self.E = K.empty("fly", (0, 0, 0))
        E.scale = (s,) * 3
        self.s = s
        c, d = R.mat("fl_c", (.12, .13, .045), .35, coat=.8, bump=.2, bscale=20), R.mat("fl_d", (.035, .035, .018), .35, coat=.6)
        K.prim("uv_sphere", "fl", c, E, loc=(0, 0, .06), scale=(.26, .20, .22), segments=40, ring_count=26)
        for i in range(5):
            r = .17 - .030 * i
            K.prim("uv_sphere", "fl", c if i % 2 else d, E, loc=(-.22 - .11 * i, 0, .0 - .035 * i * i * .35), scale=(.10, r, r), segments=30, ring_count=20)
        K.prim("cone", "fl", d, E, loc=(-.78, 0, -.20), rot=(0, -2.1, 0), radius1=.03, radius2=.002, depth=.24, vertices=16)
        H = self.H = K.empty("flh", (.25, 0, .02), E)
        K.prim("uv_sphere", "fl", d, H, loc=(.05, 0, 0), scale=(.10, .13, .12), segments=30, ring_count=20)
        em = R.mat("fl_e", (.52, .10, .01), .15, coat=1., bump=.5, bscale=60, kind="voronoi")
        self.P = []
        for t in (-1, 1):
            K.prim("uv_sphere", "fl", em, H, loc=(.08, t * .095, .045), scale=(.095, .085, .115), segments=36, ring_count=24)
            p = K.prim("uv_sphere", "fl", Q.BLACK(), H, loc=(.165, t * .100, .05), radius=.026, segments=20, ring_count=12)
            w = K.prim("cube", "fl", d, H, loc=(.13, t * .10, .16), scale=(.02, .07, .013), size=2, bevel=.008)
            w.rotation_euler = (t * .5, 0, 0)
            self.P.append((p, t))
            K.tube("fl", [(.14, t * .03, -.02), (.20, t * .05, .01)], .012, d, H)
        K.tube("fl", [(.12, 0, -.07), (.16, 0, -.15)], .022, d, H, [1, 1.5])
        self.W = []
        wm = R.mat("fl_w", (.80, .80, .50), .1, coat=1., alpha=.30, emit=(.8, .9, .4), es=.08)
        for t in (-1, 1):
            e = K.empty("flw", (.02, t * .10, .20), E)
            v = [(-.80 * q_ + .1, t * (.10 * q_ + .30 * r_ * math.sin(PI * min(1, q_ * .85 + .07)) ** .7), .02 * math.sin(4 * q_)) for q_ in np.linspace(0, 1, 14) for r_ in np.linspace(-.2, 1, 6)]
            K.mesh("flw", v, [(j * 6 + i, j * 6 + i + 1, (j + 1) * 6 + i + 1, (j + 1) * 6 + i) for j in range(13) for i in range(5)], wm, e).visible_shadow = False
            self.W.append((e, t))
        self.L = []
        for i, x in enumerate((.12, .0, -.10)):
            for t in (-1, 1):
                e = K.empty("fll", (x, t * .13, -.08), E)
                K.tube("fl", [(0, 0, 0), (.02, t * .14, -.06), (-.05, t * .20, -.22), (-.02, t * .22, -.34)], .015, d, e, [1.4, 1, .8, .4])
                self.L.append((e, i, t))

    def set(self, t, look=(0, 0), yaw=0., fly=1.):
        for e, s in self.W:
            e.rotation_euler = (s * (.25 + .75 * fly * math.sin(t * 61)), 0, -s * (.25 + .85 * fly))
        for e, i, s in self.L:
            e.rotation_euler = (.12 * math.sin(t * 9 + i + s), .35 + .12 * math.sin(t * 7 + i * 2), 0)
        for p, s in self.P:
            p.location.y, p.location.z = s * .100 + .02 * look[0], .05 + .03 * look[1]
        self.H.rotation_euler = (0, 0, yaw)


def gate(y=2.6, s=1., k=1.):
    """The door of the city: a crater of crumbs with a round dark arch that looks at the camera; two lamps of resin beside it. Returns the Lamps."""
    q = random.Random(7)
    E = K.empty("gte", (0, y, 0))
    E.scale = (s,) * 3
    n, m = 90, 44
    v = []
    for j in range(m):
        b = lerp(0, PI * .5, j / (m - 1))
        for i in range(n):
            a = 2 * PI * i / n
            r = 1 + .13 * K.fbm(2 * math.cos(a) * math.cos(b), 2 * math.sin(a) * math.cos(b), 2 * math.sin(b), 5)
            v.append((4.6 * r * math.cos(a) * math.cos(b), 3.0 * r * math.sin(a) * math.cos(b) + 1.4, 3.2 * r * math.sin(b) ** .9 - .1))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    cen = lambda p: [sum(v[i][c] for i in p) / 4 for c in range(3)]
    f = [p for p in f if not (cen(p)[1] < .6 and (cen(p)[0] / 1.25) ** 2 + ((cen(p)[2] - .75) / 1.35) ** 2 < 1)]
    K.mesh("gte", v, f, earth(0), E)
    n, m = 60, 16                                                                    # the throat
    v = [((1.32 - .03 * j) * math.cos(2 * PI * i / n), -1.2 + .32 * j, .75 + (1.42 - .03 * j) * math.sin(2 * PI * i / n) - .05 * j) for j in range(m) for i in range(n)]
    K.mesh("gte", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], earth(0), E)
    K.prim("cylinder", "gtb", mat("a_bk", (.004, .002, .001), 1.), E, loc=(0, 3.4, .5), rot=(PI / 2, 0, 0), radius=1.5, depth=.1, vertices=50)
    l = K.light("POINT", (0, 2.4, 1.0), 60 * k, (1, .48, .10), .3, None, E)
    l.visible_glossy = False
    for i in range(170):                                                             # crumbs of the digging round the arch and on the slope
        if i < 60:
            a = lerp(-.25, PI + .25, i / 59)
            p = (1.36 * math.cos(a), -1.30 + .1 * q.random() + .25 * max(0, math.sin(a)), .75 + 1.48 * math.sin(a))
            r = q.uniform(.15, .27)
        else:
            a = q.uniform(0, 2 * PI)
            p, r = (5.2 * math.cos(a) * q.uniform(.9, 1.15), 1.4 + 3.6 * math.sin(a) * q.uniform(.9, 1.1), .05), q.uniform(.12, .34)
            if abs(p[0]) < 1.6 and p[1] < 1:
                continue
        blobs(E, p, r, i)
    return Lamps([(-1.95 * s, y - 1.75 * s, 2.0 * s, .22 * s), (1.95 * s, y - 1.75 * s, 2.0 * s, .22 * s)], 34 * k)


_B = {}


def blobs(par, p, r, i):
    """One crumb of earth (five shared shapes)."""
    k = i % 5
    if _B.get(k, "-") not in bpy.data.objects:
        c = L.blob(None, (0, 0, -90), 1., earth(0), 50 + k, .85, .22, 3)
        c.name = _B[k] = "crumb.%d" % k
    o = bpy.data.objects[_B[k]].copy()
    bpy.context.scene.collection.objects.link(o)
    o.parent, o.location, o.scale, o.rotation_euler = par, p, (r,) * 3, (i, i * 2.1, 0)
    return o


def shaft(r=2.6, z0=-16., z1=1.6, turns=3.2, lamps=11, k=1.):
    """A round shaft straight down round the z axis with a spiral road on its wall. Returns (way(s) -> point on the road, Lamps)."""
    K.world((.020, .013, .006), 1)
    n, m = 110, 150
    v = []
    for j in range(m):
        z = lerp(z1 + 3., z0, j / (m - 1))
        for i in range(n):
            a = 2 * PI * i / n
            R_ = r * (1 + .10 * K.fbm(1.8 * math.cos(a), 1.8 * math.sin(a), z * .7, 5))
            d = (z - lerp(z1 - .8, z0, (a / (2 * PI)) / turns)) % ((z1 - z0) / turns)      # height over the road
            d = min(d, (z1 - z0) / turns - d)
            R_ -= .95 * math.exp(-(d / .30) ** 4)
            v.append((R_ * math.cos(a), R_ * math.sin(a), z))
    K.mesh("shf", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], earth(0))
    h = (z1 - z0)
    way = lambda s: ((r - .50) * math.cos(2 * PI * turns * s), (r - .50) * math.sin(2 * PI * turns * s), z1 - .8 - (h - .8) * s + .28)
    P = []
    for i in range(lamps):
        x, y, z = way((i + .5) / lamps)
        P.append((x * 1.15, y * 1.15, z + 1.0, .16))
    LP = Lamps(P, 0, stalk=False)
    for i, (x, y, z, _) in enumerate(P):
        l = K.light("POINT", (x * .72, y * .72, z), 46 * k, (1, .52, .14), .12)
        l.visible_glossy = False
        LP.L.append(l)
    LP.w = 46 * k
    b = K.light("POINT", (0, 0, z0 + 1.5), 260 * k, (.55, 1, .35), .5)
    b.visible_glossy = False
    return way, LP


def garden(P=None, size=(9, 11, 5.4), k=1.15, seed=1, n=34, pearls=10, lamps=None, dust=150, glow=.10):
    """The great hall of the garden: heap behind heap, honey lamps over it. Returns (floor, Garden, tick(t))."""
    fh = hall(size, (0, 2.2, 0), seed=seed, k=k, roots=12, fill=(.45, 1, .55))
    P = P or [(-2.6, 2.2, 0, 1.35), (.4, 3.6, 0, 1.75), (3.1, 2.4, 0, 1.3), (-5.2, 4.0, 0, 1.6), (5.8, 4.4, 0, 1.7), (-1.6, 6.4, .2, 1.9), (2.9, 6.8, .2, 2.0)]
    GD = Garden(P, seed, n, pearls, glow)
    LP = Lamps(lamps or [(-1.3, 2.4, 3.3, .24), (1.9, 2.8, 3.5, .26), (-3.8, 4.4, 3.7, .26), (4.4, 4.6, 3.8, .26)], 46)
    SP = spores(dust, ((-6, 6), (-2, 7), (.1, 4.2)))

    def tick(t, k_=1.):
        GD.set(t)
        LP.set(t, k_)
        SP(t)
    return fh, GD, tick


def bunch(loc, s=1., seed=1, n=26):
    """A bunch of pearls from near, on a white tuft. Returns [(object, place)]."""
    m = bpy.data.materials["prl"]
    q = random.Random(seed)
    O = []
    for i in range(n):
        a, h = i * 2.4, 1 - 2 * (i + .5) / n
        r = math.sqrt(1 - h * h)
        p = Vector(loc) + Vector((r * math.cos(a), r * math.sin(a), h * .85)) * .20 * s
        if not i:
            o0 = K.prim("uv_sphere", "pr3", m, None, radius=1, segments=36, ring_count=24)
        o = o0.copy() if i else o0
        if i:
            bpy.context.scene.collection.objects.link(o)
        o.location, o.scale = p, (q.uniform(.062, .080) * s,) * 3
        O.append((o, p, q.uniform(0, 6)))
    return O


# ---------------------------------------------------------------- the thief: Escovopsis
def mouldmat():
    return mat("mld", (.40, .215, .025), .92, bump=.8, bscale=26, col2=(.17, .075, .012), cscale=5, emit=(.9, .55, .05), es=.03)


def tuft(seed=1, hairs=70, face=False):
    """One tuft of the thief: a brown knob full of hairs with little heads (a mesh of its own, hidden away; copy it). face: short hairs, none in front."""
    q = np.random.default_rng(seed)
    v, f = [], []
    n, m = 22, 12
    for j in range(m):
        b_ = PI * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            d = (math.cos(a) * math.sin(b_), math.sin(a) * math.sin(b_), math.cos(b_))
            r = .72 * (1 + .35 * K.fbm(d[0] * 2, d[1] * 2, d[2] * 2 + seed * 9, 4))
            v.append(tuple(c * r for c in d))
    f += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    for _ in range(hairs):
        d = Vector(q.normal(0, 1, 3)).normalized()
        d.z = abs(d.z) * .9 + .05
        d.normalize()
        s = d.orthogonal().normalized()
        w = d.cross(s)
        L_ = q.uniform(.85, 1.35) if not face else q.uniform(.80, 1.02)
        if face and d.y < -.45 and d.z < .80:
            continue
        k = Vector(q.normal(0, .12, 3))
        i0 = len(v)
        for h, r in ((.55, .030), (.8 * L_, .022), (L_, .020), (L_ + .03, .060), (L_ + .10, .055), (L_ + .14, .005)):
            for a in range(6):
                v.append(tuple(d * h + k * h * h + (s * math.cos(a * PI / 3) + w * math.sin(a * PI / 3)) * r))
        f += [(i0 + j * 6 + a, i0 + j * 6 + (a + 1) % 6, i0 + (j + 1) * 6 + (a + 1) % 6, i0 + (j + 1) * 6 + a) for j in range(5) for a in range(6)]
    o = K.mesh("tuf", v, f, mouldmat())
    o.location = (0, 0, -70)
    return o


def stick(eye, aim, spread, n, seed=1):
    """Where n rays from eye round aim meet the picture: [(point, normal, distance from the middle 0..1)]."""
    q = random.Random(seed)
    dg = bpy.context.evaluated_depsgraph_get()
    e, a = Vector(eye), Vector(aim)
    d0 = (a - e).normalized()
    s = d0.orthogonal().normalized()
    w = d0.cross(s)
    R_ = []
    for i in range(n):
        an, r = q.uniform(0, 2 * PI), math.sqrt((i + .5) / n)
        p = a + (s * math.cos(an) + w * math.sin(an)) * r * spread
        ok, loc, nor, *_ = bpy.context.scene.ray_cast(dg, e, (p - e).normalized())
        if ok:
            R_.append((loc.copy(), nor.copy(), r))
    return R_


class Mould:
    """The stain: tufts on the points of stick(). set(k, t): 0 nothing, 1 all; grows from the middle."""

    def __init__(self, P, size=.12, seed=1):
        q = random.Random(seed)
        T = [tuft(seed + i) for i in range(3)]
        self.O = []
        for p, n, r in P:
            o = T[q.randrange(3)].copy()
            bpy.context.scene.collection.objects.link(o)
            o.location = p
            o.rotation_euler = (n.to_track_quat("Z", "Y") @ Vector((0, 0, 1)).to_track_quat("Z", "Y")).to_euler()
            self.O.append((o, r, size * q.uniform(.7, 1.3) * (1.25 - .5 * r), q.uniform(0, 6)))

    def set(self, k=1., t=0.):
        for o, r, s, p in self.O:
            h = ease(seg(k, r * .8, r * .8 + .2))
            o.scale = (max(1e-3, s * h * (1 + .05 * math.sin(t * 2 + p))),) * 3
            o.hide_render = h <= 0


# ---------------------------------------------------------------- passages
def tunnel(c, s0=0., s1=30., r=1.7, k=1., step=3.2, seed=1, n=70, warm=(1, .62, .22), cool=(.5, 1, .45)):
    """A passage round the line c(s) (points, s in units of length along y). Honey light from the wall every step, green in between. Returns floor(s, x offset)."""
    m = int((s1 - s0) * 7)
    v = []
    for j in range(m):
        s = lerp(s0, s1, j / (m - 1))
        p = Vector(c(s))
        for i in range(n):
            a = 2 * PI * i / n
            q = r * (1 + .20 * K.fbm(1.6 * math.cos(a), 1.6 * math.sin(a) + seed * 7, s * .55, 5))
            z = q * math.sin(a)
            v.append((p.x + q * math.cos(a) * 1.12, p.y, p.z + max(z, -.72 * r + .06 * K.fbm(3 * math.cos(a), s * 2, seed, 3))))
    K.mesh("tun", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], earth(0))
    K.world((.018, .012, .005), 1)
    g = mat("a_clp", (.9, .4, .04), .2, emit=(1, .44, .06), es=2.6)
    s, i = s0 + step * .5, 0
    while s < s1:
        p = Vector(c(s))
        x = (-1) ** i * r * .74
        l = K.light("POINT", (p.x + x * .8, p.y, p.z + r * .42), 62 * k, warm if i % 3 else cool, .12)
        l.visible_glossy = False
        K.prim("uv_sphere", "tlp", g, None, loc=(p.x + x * 1.18, p.y, p.z + r * .50), scale=(.12, .12, .16), segments=20, ring_count=14)
        s, i = s + step, i + 1
    p = Vector(c(s1))                                                              # the far end glows
    K.prim("uv_sphere", "tue", mat("a_tue", (.80, .36, .06), .9, emit=(1, .48, .08), es=.55, bump=.8, bscale=3), None, loc=tuple(p), scale=(r * 1.5, .5, r * 1.5), segments=40, ring_count=24)
    return lambda s, x=0.: Vector(c(s)) + Vector((x, 0, -.72 * r))


def seedball(r=.62, par=None):
    """A round seed with ribs, to run on."""
    m = mat("sdb", (.62, .33, .05), .35, coat=.7, bump=.5, bscale=9, col2=(.34, .13, .018), cscale=3)
    E = K.empty("sdb", (0, 0, 0), par)
    n, k = 60, 36
    v = []
    for j in range(k):
        b_ = PI * j / (k - 1)
        for i in range(n):
            a = 2 * PI * i / n
            q = r * (1 + .045 * math.cos(9 * a) * math.sin(b_))
            v.append((q * math.cos(b_), q * math.cos(a) * math.sin(b_), q * math.sin(a) * math.sin(b_)))
    K.mesh("sdb", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], m, E)
    for s in (-1, 1):
        K.prim("uv_sphere", "sdb", mat("sdc", (.88, .70, .28), .5, bump=.4, bscale=12), E, loc=(s * r * .96, 0, 0), scale=(.05, .16, .16), segments=26, ring_count=14)
    return E
