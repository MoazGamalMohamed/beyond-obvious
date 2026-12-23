"""Kit of film 18: eighty million trees. An insurance comedy in the woods of Siberia.

Burghi is the inspector of the insurance company: a brown bowler with an amber band, a green necktie, a stamp that always wants to say no. Ziad is the expert: a moss green field jacket and a rust red scarf.
Colours: dark green wood, dawn gold, burnt orange, brass, paper cream."""
import math
import random

import bpy
import cast as C
import clinic as M
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import radio as D
import rain as R
import space3 as S3
import villa as V
from mathutils import Matrix, Quaternion, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
CREAM, BRASS, BLACK, LEATH, WOOD, STEEL, REDB, AMBER = D.CREAM, D.BRASS, D.BLACK, D.LEATH, D.WOOD, D.STEEL, D.REDB, D.AMBER
FELT = lambda: mat("a_fe", (.16, .065, .020), .85, bump=.35, bscale=60)
PAPER = lambda: mat("a_pa", (.80, .70, .46), .85, bump=.15, bscale=30)
INK = lambda: mat("a_in", (.030, .020, .012), .6)
RUST = lambda: mat("a_ru", (.46, .085, .012), .9, bump=.6, bscale=40)
BARK = lambda: mat("a_ba", (.17, .085, .032), .95, bump=1., bscale=16, col2=(.10, .050, .022), cscale=6)
BARE = lambda: mat("a_bb", (.36, .24, .12), .9, bump=.8, bscale=14, col2=(.16, .085, .038), cscale=3)
LEAF = lambda: mat("a_le", (.040, .17, .055), .85, bump=.7, bscale=14, col2=(.10, .24, .045), cscale=3)
MOSS = lambda: mat("a_mo", (.10, .16, .035), .95, bump=.8, bscale=5, col2=(.19, .14, .035), cscale=.7)
STONE = lambda: mat("a_st", (.21, .15, .095), .92, bump=1., bscale=5, col2=(.10, .070, .045), cscale=1.6)
WATER = lambda: mat("a_wa", (.020, .080, .050), .05, bump=.12, bscale=3, coat=1.)


# ---------------------------------------------------------------- the two of the insurance company
def burghi(hat=True):
    """The inspector. The bowler is the empty "bow" (head space)."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        E = K.empty("bow", (0, .02, .415), H)
        E.rotation_euler = (-.05, .09, 0)
        V.lathe("bw", [(.365, .035), (.372, .046), (.340, .030), (.232, .012), (.236, .09), (.222, .18), (.165, .245), (.08, .268), (0, .272)], FELT(), E, n=80, sy=.92)
        K.prim("cylinder", "bw", mat("a_am", (.68, .27, .02), .6), E, loc=(0, 0, .050), scale=(1, .92, 1), radius=.240, depth=.052, vertices=80, bevel=.006)
    t = mat("a_ti", (.035, .20, .075), .6, bump=.3, bscale=60)
    K.prim("uv_sphere", "tie", t, B, loc=(0, -.255, .425), scale=(.040, .026, .034), segments=24, ring_count=14)
    K.mesh("tie", [(-.026, -.262, .41), (.026, -.262, .41), (.058, -.322, .17), (0, -.330, .11), (-.058, -.322, .17)], [(0, 4, 3, 2, 1)], t, B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    K.prim("cylinder", "bdg", BRASS(), B, loc=(.150, -.255, .30), rot=(PI / 2 - .2, 0, .5), radius=.036, depth=.016, vertices=30, bevel=.005)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """The expert: a moss green field jacket, brown trousers, a rust red scarf. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_fj", (.075, .125, .030), .8, bump=.35, bscale=50, sss=.04), K.pbr("z_tr18", (.105, .052, .020), .8, bump=.25, bscale=60)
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
    for i, (zz, r) in enumerate(((0, .104), (.040, .096))):
        K.prim("torus", "zs", RUST(), E, loc=(0, .012, zz), rot=(.16, .06 * (-1) ** i, 0), scale=(1.08, 1, 1), major_radius=r, minor_radius=.030, major_segments=50)
    K.tube("zs", [(.06, -.10, .0), (.085, -.150, -.06), (.080, -.165, -.17), (.095, -.160, -.27)], .034, RUST(), E, [.8, 1, 1, .9])
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


# ---------------------------------------------------------------- light and land
SKY = {
    "dawn": ((.085, .075, .040), [(0, (.10, .13, .06)), (.29, (.70, .34, .07)), (.34, (.95, .56, .16)), (.46, (.50, .46, .19)), (.68, (.12, .28, .20)), (1, (.02, .13, .12))], (-11, 7, 4.5), 3.6, (1, .70, .32)),
    "day": ((.10, .115, .070), [(0, (.20, .22, .10)), (.30, (.72, .60, .28)), (.46, (.36, .46, .26)), (1, (.05, .22, .18))], (-8, -5, 8), 2.6, (1, .82, .50)),
    "dusk": ((.055, .045, .028), [(0, (.05, .05, .03)), (.29, (.42, .14, .025)), (.34, (.72, .30, .05)), (.48, (.24, .20, .09)), (.7, (.04, .12, .09)), (1, (.008, .045, .045))], (-12, 5, 2.6), 2.2, (1, .52, .18)),
    "glow": ((.080, .055, .026), [(0, (.08, .06, .03)), (.28, (.62, .27, .04)), (.40, (.88, .44, .08)), (.60, (.60, .36, .10)), (.82, (.24, .25, .11)), (1, (.07, .15, .10))], (9, 9, 6), 1.3, (1, .66, .28)),
    "night": ((.012, .024, .022), [(0, (.003, .010, .008)), (.31, (.012, .045, .038)), (.5, (.010, .040, .040)), (1, (.002, .012, .014))], (8, 5, 9), .8, (.60, .95, .80)),
}


def air(look="dawn", k=1., tgt=(0, 3, 1.2)):
    w, sky, sun, p, c = SKY[look]
    K.world(w, 1)
    H_.gradient((0, 120, -40), (460, 400), [(q * .425, col) for q, col in sky] + [(1, sky[-1][1])], 1.)
    K.light("SUN", sun, p * k, c, .04, (0, 6, 0))
    K.light("AREA", (6, -4, 7), 700 * k * (.35 if look == "night" else 1), (.50, 1, .74), 4, tgt).visible_glossy = False


key = M.key


def ground(size=(150, 150), y=30, amp=.12, seed=3, m=None, n=150, up=.0):
    """Moss and dry grass; returns h(x, y)."""
    def h(x, y_):
        return amp * K.fbm(x * .35, y_ * .35, seed, 4) + up * max(0, y_ - 8)
    K.terrain("gd", m or MOSS(), size, n, lambda a, b: h(a, b + y), None).location = (0, y, 0)
    return h


class Wood:
    """Siberian larches, instanced from three models. pts = (x, y) list or a count in the box; kind "green" or "bare" (no branches). fall(fn, t): fn(x, y) -> (dx, dy, amount 0..1); amount 1 = on the ground."""

    def __init__(self, pts, seed=4, box=(-26, 26, 2, 46), kind="green", h=(2.4, 4.2), z=None, avoid=None, slim=1.):
        q = random.Random(seed)
        if isinstance(pts, int):
            P = []
            while len(P) < pts:
                p = (q.uniform(box[0], box[1]), q.uniform(box[2], box[3]))
                if avoid and avoid(*p):
                    continue
                P.append(p)
        else:
            P = list(pts)
        self.P, self.T, self.q = P, [], []
        dg = bpy.context.evaluated_depsgraph_get()
        PR = []
        for v in range(3):
            if kind == "bare":
                c = K.tube("wt", [(0, 0, 0), (.012 * (v - 1), .008, .5), (0, 0, 1.)], .024 * slim, BARE(), None, [1.3, 1, .35])
                T_ = [c]
                for i in range(5):
                    a, zz = i * 2.4 + v, .35 + .13 * i
                    T_.append(K.tube("wt", [(0, 0, zz), (.045 * math.cos(a), .045 * math.sin(a), zz + .012)], .006, BARE(), None, [1.2, .5]))
            else:
                c = K.tube("wt", [(0, 0, 0), (.012 * (v - 1), .008, .5), (0, 0, .97)], .022 * slim, BARK(), None, [1.4, 1, .3])
                T_ = [c]
                L_ = 8 + v
                for i in range(L_):                                            # whorls of drooping branches
                    f = i / (L_ - 1)
                    zz, r = .20 + .72 * f, (.185 - .155 * f) * (1 + .12 * math.sin(i * 2.1 + v)) * slim
                    m_ = 26
                    W_, F_ = [(0, 0, zz + .075 * (1 - .4 * f))], []
                    for j in range(m_):
                        a = 2 * PI * j / m_ + i * .7
                        rr = r * (1. if j % 2 else .56) * (1 + .18 * math.sin(j * 3.7 + i))
                        W_.append((rr * math.cos(a), rr * math.sin(a), zz - .040 * (1 if j % 2 else .15) + .012 * math.sin(j * 5.1)))
                        F_.append((0, 1 + j, 1 + (j + 1) % m_))
                    T_.append(K.mesh("wl", W_, F_, LEAF(), None, smooth=False))
                    T_.append(K.mesh("wl", [(x * .97, y * .97, z_ - .014) for x, y, z_ in W_], [f_[::-1] for f_ in F_], LEAF(), None, smooth=False))
            dg.update()
            V_, F_, MI = [], [], []
            for o in T_:
                me = o.evaluated_get(dg).to_mesh()
                k = len(V_)
                V_ += [tuple(p.co) for p in me.vertices]
                F_ += [tuple(i + k for i in f.vertices) for f in me.polygons]
                MI += [0 if o.name.startswith("wt") else 1] * len(me.polygons)
                o.evaluated_get(dg).to_mesh_clear()
            for o in T_:
                bpy.data.objects.remove(o)
            me = bpy.data.meshes.new("tree%d" % v)
            me.from_pydata(V_, [], F_)
            me.materials.append(BARE() if kind == "bare" else BARK())
            me.materials.append(LEAF())
            me.polygons.foreach_set("material_index", MI)
            me.update()
            PR.append(me)
        for i, (x, y) in enumerate(P):
            o = bpy.data.objects.new("tree", PR[i % 3])
            K.link(o)
            s = q.uniform(*h)
            o.scale = (s, s, s)
            o.rotation_mode = "QUATERNION"
            o.location = (x, y, z(x, y) - .02 if z else 0)
            self.T.append(o)
            self.q.append((q.uniform(0, 6.3), q.random()))
        self.fall(None, 0)

    def fall(self, fn, t, wind=.02):
        for o, (x, y), (a, p) in zip(self.T, self.P, self.q):
            Q0 = Quaternion((0, 0, 1), a)
            w = wind * math.sin(t * 1.7 + x * .3 + p * 3)
            dx, dy, f = fn(x, y) if fn else (1, 0, 0)
            g = f * f * (PI / 2 - .05 - .07 * p)
            if f >= 1:
                g = PI / 2 - .05 - .07 * p
            v = Vector((-dy, dx, 0))
            v = v.normalized() if v.length > 1e-4 else Vector((1, 0, 0))
            o.rotation_quaternion = Quaternion(v, g + w * (1 - f)) @ Q0


def ring(c, r, width=5.):
    """A blast ring round c that has come as far as r: for Wood.fall."""
    def f(x, y):
        dx, dy = x - c[0], y - c[1]
        return dx, dy, min(1, max(0, (r - math.hypot(dx, dy)) / width))
    return f


# ---------------------------------------------------------------- things of the office
class Form:
    """The insurance form: a paper ribbon with a head line and boxes. set(fn) lays it: fn(q 0..1) -> (point, across vector). Length n rows."""

    def __init__(self, w=.34, n=70, boxes=16):
        self.w, self.n = w, n
        self.S = M.sheet("frm", n, 5, lambda a, b: (0, 0, 0), PAPER(), None)
        self.I = K.mesh("fri", [(0, 0, 0)] * (boxes * 8), [tuple(range(k * 4, k * 4 + 4)) for k in range(boxes * 2)], INK(), None, smooth=False)
        self.b = boxes

    def set(self, fn, up=Vector((0, 0, .004))):
        v = []
        for j in range(5):
            for i in range(self.n):
                p, a = fn(i / (self.n - 1))
                v.append(Vector(p) + Vector(a) * self.w * (j / 4 - .5))
        self.S.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        self.S.data.update()
        u = []
        for k in range(self.b):
            q = (k + .7) / (self.b + .5)
            for x0, x1, h in ((-.40, .16, .004), (.24, .38, .010)):
                p, a = fn(q)
                p2, _ = fn(min(1, q + h))
                a = Vector(a) * self.w
                for x, b in ((x0, p), (x1, p), (x1, p2), (x0, p2)):
                    u.append(Vector(b) + a * x + up)
        self.I.data.vertices.foreach_set("co", np.array(u, np.float32).ravel())
        self.I.data.update()


def stamp(par=None, s=1.):
    """The big wooden stamp; origin = its rubber face, 0.62 tall."""
    E = K.empty("stp", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("cube", "sp", WOOD(), E, loc=(0, 0, .05), scale=(.17, .085, .035), size=2, bevel=.012)
    K.prim("cube", "sp", REDB(), E, loc=(0, 0, .008), scale=(.16, .075, .010), size=2, bevel=.004)
    V.lathe("sp", [(.05, .08), (.034, .13), (.030, .30), (.06, .38), (.075, .46), (.05, .53), (0, .55)], WOOD(), E, n=50)
    return E


def refused(par=None, w=.34, loc=(0, 0, 0), rot=(0, 0, 0)):
    """The red word "refused" on a small paper plate, faces -y."""
    return D.picture("s_no", "s18_no.png", w, w * 420 / 900, par, .0, loc, rot)[0]


def match(par=None, loc=(0, 0, 0), h=.5, burnt=False, rot=(0, 0, 0)):
    """A match, standing; origin at its foot."""
    E = K.empty("mt", loc, par)
    E.rotation_euler = rot
    K.prim("cube", "mt", mat("a_mw", (.66, .46, .20), .8, bump=.3, bscale=40), E, loc=(0, 0, h / 2), scale=(.022 * h * 1.6, .022 * h * 1.6, h / 2), size=2, bevel=.002)
    K.prim("uv_sphere", "mt", BLACK() if burnt else mat("a_mh", (.55, .040, .010), .7, bump=.5, bscale=40), E, loc=(0, 0, h), scale=(.062 * h, .062 * h, .10 * h), segments=24, ring_count=16)
    return E


def matchbox(par=None, loc=(0, 0, 0), s=1., rot=0.):
    E = K.empty("mbx", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    K.prim("cube", "mx", mat("a_mx", (.62, .25, .02), .7), E, loc=(0, 0, .06), scale=(.18, .11, .055), size=2, bevel=.006)
    K.prim("cube", "mx", PAPER(), E, loc=(.03, 0, .06), scale=(.18, .102, .046), size=2, bevel=.004)
    for s_ in (-1, 1):
        K.prim("cube", "mx", INK(), E, loc=(0, s_ * .111, .06), scale=(.165, .002, .035), size=2)
    K.tube("mx", [(-.03, 0, .1165), (-.03, 0, .117)], .001, INK(), E)
    for i, (x, r) in enumerate(((-.05, .055), (-.05, .032))):
        K.prim("cylinder", "mx", (REDB, CREAM)[i](), E, loc=(x, 0, .1155 + .0015 * i), radius=r, depth=.003, vertices=40)
    return E


# ---------------------------------------------------------------- the stone from the sky
class Rock:
    """The suspect: a brown grey asteroid with pits, two small calm eyes and (if wanted) a soft hat. r = radius; act(t, look, mouth, lids)."""

    def __init__(self, loc=(0, 0, 0), r=.6, seed=3, face=True, hat=False, par=None, m=None, sub=6):
        E = self.E = K.empty("ast", loc, par)
        E.scale = (r,) * 3
        o = self.B = K.prim("ico_sphere", "ast", m or STONE(), E, radius=1, subdivisions=sub)
        q = random.Random(seed)
        pits = []
        while len(pits) < 14:
            c = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized()
            if face and c.y < -.45 and abs(c.x) < .6 and abs(c.z) < .6:
                continue
            pits.append((c, q.uniform(.16, .42)))
        for v in o.data.vertices:
            c = v.co.normalized()
            k = 1 + .16 * K.fbm(c.x * 1.3 + seed, c.y * 1.3, c.z * 1.3, 3) + .05 * K.fbm(c.x * 5, c.y * 5 + seed, c.z * 5, 4)
            for p, a in pits:
                d = (c - p).length / a
                if d < 1.25:
                    k += .10 * a / .3 * ((d * d - 1) if d < 1 else 0) + .035 * math.exp(-((d - 1) / .14) ** 2)
            v.co = Vector((c.x * 1.08, c.y * .95, c.z * .92)) * k
        self.L = []
        if face:
            for s in (-1, 1):
                e = K.empty("ase", (s * .27, -.86, .16), E)
                K.prim("uv_sphere", "ast", CREAM(), e, scale=(.17, .12, .18), segments=34, ring_count=20)
                p = K.prim("uv_sphere", "ast", BLACK(), e, loc=(0, -.10, 0), scale=(.070, .035, .080), segments=26, ring_count=16)
                l = K.prim("uv_sphere", "ast", m or STONE(), e, loc=(0, .01, .10), scale=(.19, .14, .16), segments=34, ring_count=20)
                self.L.append((e, p, l))
            self.M = K.prim("uv_sphere", "ast", BLACK(), E, loc=(0, -.93, -.24), scale=(.14, .04, .03), segments=26, ring_count=14)
        if hat:
            h = K.empty("ash", (.06, .0, .78), E)
            h.rotation_euler = (-.05, .14, 0)
            V.lathe("ah", [(.98, .02), (1.0, .05), (.90, .05), (.60, .02), (.62, .30), (.54, .52), (.30, .50), (0, .46)], mat("a_ha", (.10, .060, .028), .9, bump=.4, bscale=30), h, n=70, sy=.9)
            K.prim("cylinder", "ah", RUST(), h, loc=(0, 0, .13), scale=(1, .9, 1), radius=.632, depth=.15, vertices=70, bevel=.02)

    def act(self, t, look=(0, 0), mouth=0., lids=.35, wob=1.):
        for e, p, l in self.L:
            p.location = (look[0] * .06, -.10, look[1] * .06)
            l.location.z = .30 - .19 * lids
        if self.L:
            self.M.scale = (.14 - .03 * mouth, .04, .025 + .11 * mouth)
        self.B.rotation_euler = (0, 0, 0)


class Comet:
    """The other suspect: a dirty snow ball, always wet, with a shining tail. act(t)."""

    def __init__(self, loc=(0, 0, 0), r=.42, par=None, tail=(0, 1, .35), n=420):
        E = self.E = K.empty("com", loc, par)
        E.scale = (r,) * 3
        o = K.prim("ico_sphere", "com", mat("a_ci", (.40, .56, .42), .25, bump=.9, bscale=4, col2=(.16, .18, .11), cscale=2.2, coat=.8), E, radius=1, subdivisions=5)
        for v in o.data.vertices:
            c = v.co.normalized()
            v.co = c * (1 + .14 * K.fbm(c.x * 2, c.y * 2, c.z * 2 + 5, 4))
        self.L = []
        for s in (-1, 1):
            e = K.empty("coe", (s * .30, -.88, .14), E)
            K.prim("uv_sphere", "com", CREAM(), e, scale=(.21, .13, .23), segments=34, ring_count=20)
            p = K.prim("uv_sphere", "com", BLACK(), e, loc=(0, -.11, 0), scale=(.09, .035, .10), segments=26, ring_count=16)
            self.L.append((e, p))
        self.M = K.prim("uv_sphere", "com", BLACK(), E, loc=(0, -.96, -.26), scale=(.09, .04, .07), segments=26, ring_count=14)
        self.t = Vector(tail).normalized()
        self.D = W.Dots(n, (.55, .95, .60), 1.0, "ctl", E)
        self.A = np.random.default_rng(6).random((n, 4))
        self.D.o.visible_shadow = False

    def act(self, t, look=(0, 0)):
        A = self.A
        f = (t * .35 + A[:, 0]) % 1
        an, r = 2 * PI * A[:, 1], (.75 + 1.1 * f) * np.sqrt(A[:, 2])
        u = Vector((1, 0, 0)) if abs(self.t.x) < .9 else Vector((0, 1, 0))
        a = self.t.cross(u).normalized()
        b = self.t.cross(a)
        P = np.outer(.5 + 3.2 * f, self.t) + np.outer(r * np.cos(an), a) + np.outer(r * np.sin(an), b)
        self.D.set(P, (.016 + .05 * A[:, 3]) * (1 - f) + 1e-5)
        for e, p in self.L:
            p.location = (look[0] * .08, -.11, look[1] * .08)


# ---------------------------------------------------------------- people of 1908 and 1927
class Man:
    """A small round person: coat, head, two arms, two legs. hat: None "ear" "cap" "bowler" "scarf"; beard colour or None; glasses. walk(ph, k), arm(side, target), look(x, z), sit(k)."""

    def __init__(self, loc=(0, 0, 0), rot=0., coat=(.16, .10, .045), skin=(.46, .22, .11), hat="ear", beard=(.13, .055, .018), glasses=False, s=1., skirt=False, pants=(.050, .046, .028)):
        E = self.E = K.empty("man", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        ct = mat("mc%.2f%.2f" % (coat[0], coat[1]), coat, .92, bump=.6, bscale=30, col2=tuple(.7 * c for c in coat), cscale=5)
        sk = mat("ms%.2f" % skin[0], skin, .55, sss=.12)
        self.z0 = 0.
        pr = [(0, .40 if skirt else .62), (.30 if skirt else .25, .40 if skirt else .62), (.27, .80), (.245, 1.08), (.195, 1.28), (.10, 1.36), (0, 1.37)]
        V.lathe("mn", pr, ct, E, n=60, sy=.82)
        K.prim("torus", "mn", LEATH(), E, loc=(0, 0, .90), scale=(1, .82, 1), major_radius=.262, minor_radius=.016, major_segments=60)
        for i in range(3):
            K.prim("uv_sphere", "mn", BRASS(), E, loc=(0, -.205 + .012 * i, 1.0 + .10 * i), radius=.016, segments=16, ring_count=10)
        H = self.H = K.empty("mnh", (0, -.01, 1.40), E)
        K.prim("uv_sphere", "mn", sk, H, loc=(0, 0, .135), scale=(.150, .145, .175), segments=50, ring_count=30)
        K.prim("uv_sphere", "mn", sk, H, loc=(0, -.150, .110), scale=(.028, .036, .028), segments=22, ring_count=14)
        for s_ in (-1, 1):
            K.prim("uv_sphere", "mn", sk, H, loc=(s_ * .150, .0, .12), scale=(.020, .034, .042), segments=20, ring_count=12)
        hc = mat("mh%.2f" % (beard or (.10, .05, .02))[0], beard or (.10, .05, .02), .95, bump=1., bscale=44)
        if beard:
            o = K.prim("ico_sphere", "mn", hc, H, loc=(0, -.060, .035), subdivisions=5, radius=.128)
            for v in o.data.vertices:
                c = v.co
                k = 1 + .22 * K.fbm(c.x * 26, c.y * 26, c.z * 12, 3)
                v.co = Vector((c.x * 1.05, c.y * .82, c.z * (.32 if c.z > 0 else 1.15))) * k
            K.tube("mn", [(-.075, -.150, .070), (-.03, -.172, .084), (0, -.176, .078), (.03, -.172, .084), (.075, -.150, .070)], .014, hc, H, [.4, 1, .9, 1, .4])
        self.M = K.prim("uv_sphere", "mn", mat("mmo", (.10, .018, .012), .6), H, loc=(0, -.150 if not beard else -.166, .050), scale=(.030, .012, .008), segments=20, ring_count=12)
        self.EY = []
        for s_ in (-1, 1):
            e = K.empty("mne", (s_ * .055, -.128, .170), H)
            K.prim("uv_sphere", "mn", CREAM(), e, scale=(.032, .020, .034), segments=24, ring_count=16)
            p = K.prim("uv_sphere", "mn", BLACK(), e, loc=(0, -.016, 0), scale=(.013, .008, .016), segments=18, ring_count=12)
            self.EY.append((e, p))
            K.tube("mn", [(s_ * .022, -.150, .222), (s_ * .055, -.150, .234), (s_ * .092, -.126, .220)], .009, hc, H)
            if glasses:
                K.prim("torus", "mn", BRASS(), H, loc=(s_ * .058, -.160, .168), rot=(PI / 2, 0, 0), major_radius=.044, minor_radius=.005, major_segments=40)
        if glasses:
            K.tube("mn", [(-.014, -.162, .172), (0, -.168, .178), (.014, -.162, .172)], .005, BRASS(), H)
        if hat == "ear":
            V.lathe("mn", [(.160, .185), (.180, .21), (.178, .27), (.150, .33), (.08, .355), (0, .36)], mat("a_fu", (.17, .10, .045), 1., bump=1., bscale=36), H, n=50)
            K.prim("cube", "mn", mat("a_fu", (.17, .10, .045), 1., bump=1., bscale=36), H, loc=(0, -.150, .262), scale=(.105, .022, .044), size=2, bevel=.018)
            for s_ in (-1, 1):
                K.prim("uv_sphere", "mn", mat("a_fu", (.17, .10, .045), 1., bump=1., bscale=36), H, loc=(s_ * .158, .02, .12), scale=(.030, .07, .10), segments=26, ring_count=16)
        elif hat == "cap":
            V.lathe("mn", [(.158, .20), (.175, .225), (.190, .27), (.12, .315), (0, .32)], ct, H, n=50)
            K.prim("uv_sphere", "mn", LEATH(), H, loc=(0, -.155, .212), rot=(.25, 0, 0), scale=(.115, .075, .010), segments=34, ring_count=12)
        elif hat == "bowler":
            V.lathe("mn", [(.245, .225), (.25, .232), (.225, .225), (.160, .213), (.160, .28), (.13, .345), (.06, .37), (0, .372)], mat("a_bk", (.030, .024, .016), .8), H, n=60)
        elif hat == "scarf":
            K.prim("uv_sphere", "mn", RUST(), H, loc=(0, .022, .150), scale=(.172, .160, .195), segments=50, ring_count=30)
            K.prim("torus", "mn", RUST(), H, loc=(0, -.018, -.005), rot=(.2, 0, 0), major_radius=.105, minor_radius=.032, major_segments=40)
        else:
            K.prim("uv_sphere", "mn", hc, H, loc=(0, .022, .185), scale=(.158, .150, .150), segments=50, ring_count=30)
        t = mat("mp%.2f" % pants[0], pants, .88, bump=.3, bscale=40)
        self.LG = []
        for s_ in (-1, 1):
            c = K.tube("ml", [(0, 0, 0)] * 3, .078, t, E, [1.1, 1, .85])
            b = K.prim("uv_sphere", "mb", LEATH(), E, scale=(.080, .145, .075), segments=30, ring_count=18)
            self.LG.append((c, b, s_))
        self.AR = [(K.tube("ma", [(0, 0, 0)] * 4, .058, ct, E, [1.15, 1.05, .95, .8]), K.prim("uv_sphere", "mm", sk, E, scale=(.048, .056, .050), segments=26, ring_count=16)) for _ in range(2)]
        for s_ in (-1, 1):
            self.arm(s_, (s_ * .30, -.06, .80))
        self.walk(0, 0)

    def arm(self, s, p):
        c, h = self.AR[s > 0]
        a, b = Vector((s * .185, 0, 1.23)), Vector(p)
        el = (a + b) / 2 + Vector((s * .09, .05, -.09))
        for q, v in zip(c.data.splines[0].bezier_points, (a, a.lerp(el, .7), el.lerp(b, .45), b)):
            q.co = v
        h.location = b

    def look(self, x=0., z=0., blink=1., mouth=0.):
        for e, p in self.EY:
            e.scale.z = blink
            p.location = (x * .015, -.016, z * .013)
        self.M.scale = (.030 - .006 * mouth, .012, .008 + .024 * mouth)

    def walk(self, ph, k=1.):
        for c, b, s in self.LG:
            f = k * math.sin(ph + (s > 0) * PI)
            up = k * max(0, math.cos(ph + (s > 0) * PI)) * .10
            ft = Vector((s * .11, -.24 * f, .07 + up))
            for q, v in zip(c.data.splines[0].bezier_points, (Vector((s * .10, 0, .72)), Vector((s * .11, -.12 * f - .05 * k, .39 + up * .5)), ft + Vector((0, .02, .03)))):
                q.co = v
            b.location = ft + Vector((0, -.04, 0))
        self.E.location.z = self.z0 + .02 * k * abs(math.sin(ph))

    def sit(self, h=.45, sw=0.):
        """Legs of somebody on a chair whose seat is h below the hips."""
        for c, b, s in self.LG:
            kn = Vector((s * .13, -.40, .70))
            ft = Vector((s * .13, -.44 + .06 * math.sin(sw + s), .70 - h))
            for q, v in zip(c.data.splines[0].bezier_points, (Vector((s * .10, 0, .72)), kn, ft)):
                q.co = v
            b.location = ft + Vector((0, -.05, -.03))


def grip(z, P, r=-1.2, c=.6):
    """A hand of Ziad at the world point P (call after his place is set): for zi()."""
    q = z.matrix_basis.inverted() @ Vector(P)
    return (q.x, q.y, q.z, r, c)


def put(sheet, v):
    """New points for a mesh."""
    sheet.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
    sheet.data.update()


def pts(curve, P):
    """New points for a tube; smooth handles."""
    P = [Vector(v) for v in P]
    for i, q in enumerate(curve.data.splines[0].bezier_points):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]) / 6
        q.handle_left_type = q.handle_right_type = "FREE"
        q.co, q.handle_left, q.handle_right = P[i], P[i] - d, P[i] + d


def frame(P, r, m, par=None):
    """A line with real corners through the points P."""
    for a, b in zip(P, P[1:]):
        K.tube("fr", [a, b], r, m, par)
        K.prim("uv_sphere", "fr", m, par, loc=a, radius=r, segments=10, ring_count=8)


def fallen(seed=11, n=300, look="dawn", clear=3.0, far=46, k=1., c=(0, 90), bare=.55, amp=.16):
    """The place afterwards: the floor of the wood, all trees down, away from the point c behind us or before us. Returns h(x, y)."""
    if look:
        air(look, k)
    g = ground((160, 160), 40, amp, seed)
    h = lambda x, y: g(x, y - 40)
    for kind, m, s in (("green", int(n * (1 - bare)), seed), ("bare", int(n * bare), seed + 50)):
        W_ = Wood(m, s, (-24, 24, clear, far), kind, (2.4, 4.2) if kind == "green" else (3.2, 5.2), z=lambda x, y: h(x, y) + .06, slim=1. if kind == "green" else 1.5)
        W_.fall(ring(c, 900), 0)
    return h


def wing(x, y, R=1.):
    """The butterfly of Tunguska: distance from the middle in units of its edge (< 1 = inside). The stone came along -y -> +y; wings to both sides."""
    a = abs(math.degrees(math.atan2(x, y)))
    e = R * (.24 + .86 * math.exp(-((a - 58) / 25) ** 2) + .60 * math.exp(-((a - 120) / 23) ** 2))
    return math.hypot(x, y) / e


def butterfly(c, R, r, width=.5, core=.0):
    """For Wood.fall / Matches.fall: a blast front that has come as far as r, trees fall only inside the wings; the core (part of R) stays up."""
    def f(x, y):
        dx, dy = x - c[0], y - c[1]
        d = math.hypot(dx, dy)
        k = min(1, max(0, (r - d) / width)) * (wing(dx, dy, R) < 1) * (d > core * R)
        return dx, dy, k
    return f


class Matches:
    """A wood of matches: copies of one match. fall(fn) as Wood.fall."""

    def __init__(self, P, h=.12, z=0., burnt=False, par=None):
        w, r = mat("a_mw", (.66, .46, .20), .8, bump=.3, bscale=40), BLACK() if burnt else mat("a_mh", (.55, .040, .010), .7, bump=.5, bscale=40)
        a = K.prim("cube", "mm1", w, None, scale=(.045 * h, .045 * h, h / 2), size=2)
        a.data.transform(Matrix.Translation((0, 0, h / 2)) @ Matrix.Diagonal((*a.scale, 1)))
        a.scale = (1, 1, 1)
        b = K.prim("uv_sphere", "mm2", r, None, scale=(.085 * h, .085 * h, .12 * h), segments=16, ring_count=10)
        b.data.transform(Matrix.Translation((0, 0, h)) @ Matrix.Diagonal((*b.scale, 1)))
        b.scale = (1, 1, 1)
        self.P, self.h, self.T = P, h, []
        for i, (x, y) in enumerate(P):
            e = K.empty("mte", (x, y, z), par)
            e.rotation_mode = "QUATERNION"
            for o in (a, b):
                c = o if i == 0 else o.copy()
                if i:
                    bpy.context.collection.objects.link(c)
                c.parent = e
            self.T.append(e)

    def fall(self, fn):
        for i, (o, (x, y)) in enumerate(zip(self.T, self.P)):
            dx, dy, f = fn(x, y)
            v = Vector((-dy, dx, 0))
            v = v.normalized() if v.length > 1e-5 else Vector((1, 0, 0))
            o.rotation_quaternion = Quaternion(v, f * f * (PI / 2 - .04 - .03 * (i % 3)))


def clouds(z=-2.4, k=1., seed=3, y=40, size=(150, 110)):
    """A sea of clouds: billows like cauliflower, softly lit from inside."""
    m = K.pbr("cldm", (.80, .72, .52), 1., bump=.25, bscale=3, sss=.35, emit=(.75, .50, .24), es=.22 * k)

    def h(a, b):
        p = K.fbm(a * .10 + 3, b * .10, seed, 3)
        q = abs(K.fbm(a * .28, b * .28 + 5, seed + 1, 2))
        r = abs(K.fbm(a * .75, b * .75, seed + 2, 2))
        return z + 2.4 * p + 2.0 * (.5 - q) + .75 * (.4 - r)
    K.terrain("cld", m, size, 300, h, None).location = (0, y, 0)
