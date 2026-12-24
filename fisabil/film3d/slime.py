"""Kit of film 21: the yellow applicant. A job interview in a small railway office, and a map drawn by a creature without a brain.

Burghi is the head of the railway: a bottle green cap with a gold band, a green waistcoat with a watch chain, a saffron bow tie. Ziad: a teal jumper with a red pencil behind his ear and a rolled plan.
Colours: walnut and brass, bottle green tiles, the yolk yellow of the slime, oat cream, rust red for the train.
The network round Tokyo (assets/f21_tokyo.npz) is computed by the slime's own rule: tools/physarum.py."""
import math
import os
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
import store as I
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
CREAM, BRASS, BLACK, LEATH, WOOD, STEEL, PAPER, INK = A.CREAM, A.BRASS, A.BLACK, A.LEATH, A.WOOD, A.STEEL, A.PAPER, A.INK
GOLD, SAFF = I.GOLD, I.SAFF
GREEN = lambda: mat("y_gr", (.010, .085, .042), .5, coat=.5)
RUST = lambda: mat("y_ru", (.52, .085, .012), .35, coat=.7)
SLIME = lambda: K.pbr("y_sl", (.74, .40, .001), .22, coat=.7, sss=.06, bump=.05, bscale=30, emit=(1, .50, .0), es=.03)
FILM_ = lambda: K.pbr("y_fi", (.60, .30, .002), .22, coat=.9, sss=.05, bump=.25, bscale=14, emit=(1, .45, .0), es=.02)
OAT = lambda: mat("y_oa", (.80, .62, .36), .85, bump=.35, bscale=16, sss=.15)
WALN = lambda: mat("y_wa", (.115, .042, .016), .42, coat=.5, bump=.25, bscale=5)
TILE = lambda: mat("y_ti", (.012, .110, .062), .16, coat=1.)
TILE2 = lambda: mat("y_t2", (.62, .50, .30), .2, coat=1.)
AGAR = lambda: mat("y_ag", (.026, .046, .036), .30, coat=.4, bump=.10, bscale=5)
AMB = lambda: K.pbr("y_am", (1, .60, .16), .4, emit=(1, .46, .07), es=2.0)
WOOL = lambda: mat("y_wo", (.50, .030, .012), .95, bump=.6, bscale=80)


# ---------------------------------------------------------------- the two
def kepi(par=None):
    """The cap of the head of the railway; origin = the rim."""
    E = K.empty("phat", (0, 0, 0), par)
    V.lathe("ph", [(.176, 0), (.186, .008), (.184, .075), (.205, .125), (.230, .170), (.222, .192), (.12, .206), (0, .208)], GREEN(), E, n=80)
    V.lathe("ph", [(.187, .010), (.193, .014), (.192, .068), (.186, .072)], GOLD(), E, n=80)
    v = K.prim("uv_sphere", "ph", K.pbr("y_vi", (.012, .010, .006), .08, coat=1.), E, loc=(0, -.155, .004), rot=(.30, 0, 0), scale=(.150, .100, .016), segments=50, ring_count=20)
    v.name = "ph"
    K.prim("cylinder", "ph", RUST(), E, loc=(0, -.205, .128), rot=(PI / 2 - .30, 0, 0), radius=.036, depth=.016, vertices=40, bevel=.005)
    for s in (-1, 1):                                                       # a small winged wheel
        K.tube("ph", [(s * .036, -.212, .128), (s * .075, -.200, .142), (s * .105, -.184, .146)], .008, GOLD(), E, [1.2, .9, .2])
    K.prim("uv_sphere", "ph", GOLD(), E, loc=(0, -.216, .130), radius=.013, segments=16, ring_count=10)
    return E


def burghi(hat=True):
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        E = kepi(H)
        E.location, E.rotation_euler = (.03, 0, .400), (-.05, .12, 0)
    V.lathe("jk", [(.125, .455), (.165, .465), (.262, .405), (.292, .345), (.300, .22), (.285, .12), (.277, .118), (.284, .22), (.276, .335), (.250, .385), (.150, .440)], GREEN(), B, n=80, sy=.94)
    for i in range(3):
        K.prim("uv_sphere", "bt", GOLD(), B, loc=(0, -.272 - .008 * (i == 1), .335 - .075 * i), radius=.016, segments=18, ring_count=12)
    for s in (-1, 1):
        K.prim("cone", "bt", SAFF(), B, loc=(s * .050, -.232, .418), rot=(0, -s * PI / 2, 0), scale=(1, .5, 1), radius1=.042, radius2=.010, depth=.075, vertices=30, bevel=.006)
    K.prim("uv_sphere", "bt", SAFF(), B, loc=(0, -.240, .418), radius=.018, segments=18, ring_count=12)
    K.tube("bt", [(.02, -.284, .26), (.075, -.292, .205), (.135, -.262, .24)], .006, GOLD(), B)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad with a pencil behind the ear. S3.wear(z) after K.face() (club.zi does it)."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_tea", (.006, .130, .130), .95, bump=.9, bscale=70, sss=.1), K.pbr("z_tr21", (.105, .048, .020), .85, bump=.3, bscale=40)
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
    E = K.empty("zpe", (0, 0, 0))
    K.tube("zp", [(.118, -.085, .285), (.122, .04, .300)], .0085, RUST(), E)
    K.prim("cone", "zp", OAT(), E, loc=(.1165, -.104, .2825), rot=(PI / 2 + .11, 0, -.03), radius1=.0085, radius2=.001, depth=.038, vertices=20)
    P = [(.105 * math.sin(a), .018 - .098 * math.cos(a), .0) for a in np.linspace(0, 2 * PI, 13)]
    K.tube("zp", P, .022, m, E)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.004, 1.478)))
    return z


# ---------------------------------------------------------------- the applicant
class Blob:
    """The slime as a person: a thick yellow drop with fingers, on the plane z 0 of its parent. Never a face.

    set(t, r, h, lean=(x, y), arms=((x, y, z), ..), lob=0..1): r radius, h height, lean = the top moves; arms = the tips of its two arms in its own space (None = none)."""
    N, J = 132, 30

    def __init__(self, loc=(0, 0, 0), par=None, tie=False, seed=1, arms=2, m=None):
        E = self.E = K.empty("blob", loc, par)
        n, j = self.N, self.J
        self.a = np.arange(n) * 2 * PI / n
        self.q = np.linspace(0, 1, j + 1)
        f = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(j) for k in range(n)]
        self.o = K.mesh("blb", [(0, 0, 0)] * (n * (j + 1)), f, m or SLIME(), E)
        self.seed = seed
        q = random.Random(seed)
        self.L = [(k, q.uniform(0, 6.28), q.uniform(.5, 1.2) * q.choice((-1, 1)), q.uniform(.5, 1.)) for k in (2, 3, 5, 7, 11)]
        X = np.outer(self.q, np.cos(self.a)), np.outer(self.q, np.sin(self.a))
        self.V = np.array([[1 - min(1, abs(K.fbm(x * 2.6 + seed * 3, y * 2.6, seed, 2)) * 3.4) for x, y in zip(*r)] for r in zip(*X)])
        self.AR = [(K.tube("bla", [(0, 0, 0)] * 5, .060, m or SLIME(), E, [1.9, 1.05, .70, .72, .95]), K.prim("uv_sphere", "bla", m or SLIME(), E, radius=1, segments=26, ring_count=16)) for _ in range(arms)]
        self.T = None
        if tie:
            T = self.T = K.empty("btie", (0, 0, 0), E)
            K.mesh("tie", [(-.030, 0, 0), (.030, 0, 0), (.022, -.012, -.045), (-.022, -.012, -.045)], [(0, 1, 2, 3)], RUST(), T, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .022
            K.mesh("tie", [(-.020, -.010, -.045), (.020, -.010, -.045), (.046, -.022, -.20), (0, -.026, -.255), (-.046, -.022, -.20)], [(0, 1, 2, 3, 4)], RUST(), T, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
            for i in range(3):
                K.tube("tie", [(-.026 - .004 * i, -.026 - .003 * i, -.10 - .035 * i), (.026 + .004 * i, -.026 - .003 * i, -.075 - .035 * i)], .004, GOLD(), T)
        self.set(0)

    def set(self, t=0., r=.32, h=.26, lean=(0, 0), arms=None, lob=.12, pw=2.4, vein=.05, neck=0., tie=.62):
        a, q = self.a, self.q
        ed = 1 + lob * sum(w * np.sin(k * a + p + t * s) / (1 + .25 * k) for k, p, s, w in self.L)
        pr = (1 - q ** pw) ** .62                                              # the drop
        bu_ = 1 + .05 * np.sin(q * 9 - t * 3)
        prof = pr * bu_
        rr = r * q * (1 - neck * .55 * np.exp(-((prof - .55) / .22) ** 2) * (q < .97))
        x = rr[:, None] * lerp(1, ed[None], q[:, None] ** 2) * np.cos(a)[None]
        y = rr[:, None] * lerp(1, ed[None], q[:, None] ** 2) * np.sin(a)[None]
        z = h * prof[:, None] + vein * r * self.V * (.4 + .6 * pr[:, None]) * (1 + .3 * np.sin(t * 2.4 - q * 5))[:, None] * (q[:, None] < .985)
        rim = .10 * r * np.exp(-((q - .93) / .05) ** 2)[:, None] * (1 + .3 * np.sin(a * 9 + t))[None]          # the thick front
        z = z + rim
        z[-1] = -.004
        k = np.clip(z / max(h, 1e-6), 0, 1) ** 1.6
        x, y = x + lean[0] * k, y + lean[1] * k
        A.put(self.o, np.stack([x, y, z], -1).reshape(-1, 3))
        for i, (c, s) in enumerate(self.AR):
            p = arms[i] if arms and i < len(arms) else None
            c.hide_render = s.hide_render = p is None
            if p is None:
                continue
            p = Vector(p)
            d = Vector((p.x, p.y, 0))
            d = d.normalized() if d.length > 1e-6 else Vector((1, 0, 0))
            b = Vector((d.x * r * .42 + lean[0] * .4, d.y * r * .42 + lean[1] * .4, h * .48))
            w = .02 * math.sin(t * 5 + i * 2)
            m = b.lerp(p, .5) + Vector((d.x * .06, d.y * .06, -.05 + w))
            A.pts(c, [b, b.lerp(m, .55), m, m.lerp(p, .6) + Vector((0, 0, w * .5)), p])
            s.location, s.scale = p, (.066 * (1 + .08 * math.sin(t * 6 + i)),) * 3
        if self.T:
            i = int(self.J * tie)
            j = 3 * self.N // 4
            self.T.location = (x[i, j], y[i, j] - .022, z[i, j])
            self.T.rotation_euler = (-.5 * min(1, r / max(h, .01)) * .8, 0, 0)

    def at(self, k=.0):
        """The world point of the top."""
        return self.E.matrix_world @ self.o.data.vertices[0].co


class Fizz:
    """Bubbles that grow on the slime and pop: its only word. say(t, times, P) at world points."""

    def __init__(self, n=5, seed=1):
        q = random.Random(seed)
        self.O = [(K.prim("uv_sphere", "fzz", K.pbr("y_bu", (1, .62, .10), .03, coat=1., alpha=.34), None, segments=40, ring_count=24), q.uniform(-.07, .07), q.uniform(-.04, .02), q.uniform(0, .5), q.uniform(.6, 1.2)) for _ in range(n)]

    def set(self, t, t0, P, r=.075):
        for o, x, y, d, s in self.O:
            u = (t - t0 - d) / .75
            on = 0 < u < 1
            o.hide_render = not on
            if on:
                R_ = r * s * (1 - (1 - min(1, u * 1.3)) ** 2) * (1 + .5 * seg(u, .93, 1))
                o.location = Vector(P) + Vector((x, y, R_ * .7 + .10 * u * u))
                o.scale = (R_ * (1 + .06 * math.sin(t * 20)), R_, R_ * (1 - .06 * math.sin(t * 20)))


def oat(par=None, loc=(0, 0, 0), s=.05, seed=1, rot=None):
    """An oat flake: s = its half length; lies flat."""
    k = seed % 4
    nm = "oatp%d" % k
    if nm not in bpy.data.objects:
        o = K.prim("ico_sphere", nm, OAT(), None, subdivisions=5)
        for v in o.data.vertices:
            x, y, z = v.co
            b = .22 * math.sin(x * 2.2 + k) + .10 * K.fbm(x * 1.5, y * 1.5, k, 2)
            gr = -.10 * math.exp(-(y / .10) ** 2) * (1 - x * x)                      # the groove
            v.co = (x * (1 + .10 * K.fbm(x, y, k + 4, 3)), y * .74 * (1 + .16 * K.fbm(x * 2, y * 2, k + 9, 3)), z * .17 + b * .5 + (gr if z > 0 else 0))
        o.hide_render = True
    o = bpy.data.objects.new("oat", bpy.data.objects[nm].data)
    K.link(o, par)
    q = random.Random(seed)
    o.location, o.scale, o.rotation_euler = loc, (s,) * 3, rot or (q.uniform(-.12, .12), q.uniform(-.12, .12), q.uniform(0, 6.28))
    return o


# ---------------------------------------------------------------- veins
class Web:
    """Tubes along the edges of a graph, in one mesh. P (n, 2 or 3), E (m, 2); set(R) = a radius per edge (0 hides it)."""
    S = 7

    def __init__(self, P, E, m=None, par=None, name="web", flat=.72):
        P = np.asarray(P, float)
        self.P = P if P.shape[1] == 3 else np.column_stack([P, np.zeros(len(P))])
        self.E = np.asarray(E, int)
        s, n = self.S, len(self.E)
        a = np.arange(s) * 2 * PI / s
        d = self.P[self.E[:, 1]] - self.P[self.E[:, 0]]
        d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9
        up = np.where(np.abs(d[:, 2:3]) > .9, [[1., 0, 0]], [[0, 0, 1.]])
        u = np.cross(d, up)
        u /= np.linalg.norm(u, axis=1)[:, None] + 1e-9
        v = np.cross(u, d)
        self.dir = u[:, None] * np.cos(a)[None, :, None] + v[:, None] * np.sin(a)[None, :, None] * flat
        q = np.random.default_rng(len(P))
        self.nd = np.unique(self.E)
        self.L = np.linalg.norm(self.P[self.E[:, 1]] - self.P[self.E[:, 0]], axis=1)
        self.bow = u * (q.uniform(-.16, .16, n) * self.L)[:, None]                 # no vein is straight
        F = [((k * 4 + g) * s + i, (k * 4 + g) * s + (i + 1) % s, (k * 4 + g + 1) * s + (i + 1) % s, (k * 4 + g + 1) * s + i) for k in range(n) for g in range(3) for i in range(s)]
        self.m = m or SLIME()
        self.o = K.mesh(name, np.zeros((n * 4 * s, 3)), F, self.m, par)
        self.J = W.Dots(len(self.nd), (.5, .5, .5), .1, name + "j", par)
        self.J.o.data.materials[0] = self.m
        self.J.V = self.J.V * (1, 1, flat)

    def set(self, R_, P=None):
        if P is not None:
            self.P = P
        R_ = np.maximum(np.asarray(R_, float), 1e-6)
        nr = np.zeros(len(self.P))
        np.maximum.at(nr, self.E[:, 0], R_)
        np.maximum.at(nr, self.E[:, 1], R_)
        x = self.P[self.E]                                                     # (m, 2, 3)
        en = np.minimum(nr[self.E], 1.45 * R_[:, None])
        rr = np.stack([en[:, 0], R_ * .92, R_ * .92, en[:, 1]], 1)
        c = np.stack([x[:, 0], x[:, 0] * .67 + x[:, 1] * .33 + self.bow, x[:, 0] * .33 + x[:, 1] * .67 + self.bow * .8, x[:, 1]], 1)
        co = c[:, :, None] + self.dir[:, None] * rr[:, :, None, None]
        A.put(self.o, co.reshape(-1, 3))
        self.J.set(self.P[self.nd], nr[self.nd] * 1.02)


NET = None


def net():
    global NET
    if NET is None:
        z = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "f21_tokyo.npz"))
        NET = {k: z[k] for k in z.files}
    return NET


def near(g, P, k=3, step=6000):
    """The k nearest points of P for every g: distances, indices."""
    d, i = [], []
    P = P.astype(np.float32)
    for a in range(0, len(g), step):
        q = g[a:a + step].astype(np.float32)
        D2 = (q ** 2).sum(1)[:, None] + (P ** 2).sum(1)[None] - 2 * q @ P.T
        j = np.argpartition(D2, k, axis=1)[:, :k]
        e = np.take_along_axis(D2, j, 1)
        o = np.argsort(e, 1)
        i.append(np.take_along_axis(j, o, 1))
        d.append(np.sqrt(np.maximum(np.take_along_axis(e, o, 1), 0)))
    return np.vstack(d), np.vstack(i)


def inland(P):
    p = net()["coast"].astype(float)
    x, y = P[:, 0], P[:, 1]
    c = np.zeros(len(P), bool)
    for (x1, y1), (x2, y2) in zip(p, np.roll(p, -1, 0)):
        c ^= ((y1 > y) != (y2 > y)) & (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-12) + x1)
    return c


class Tokyo:
    """The dish: the land of Tokyo with 36 oat flakes; s = world size of half the map. set(h) = the hour 0..26: it spreads till 13, then thins out.

    parts: self.at(i) the world place of town i; rail(k) = the lines of the engineers lie down on it."""

    def __init__(self, loc=(0, 0, 0), s=6., par=None, light=True, oats=True, oat_s=None, r=.028, film=True, sea=True, thin=1.):
        N_ = net()
        E = self.E = K.empty("tky", loc, par)
        self.s, self.r = s, r * s
        self.P = np.column_stack([N_["P"] * s, np.zeros(len(N_["P"]))])
        ed = N_["E"]
        top = N_["D"][12:].max(0)
        big = N_["D"][-1]
        self.k = np.where((top > .0) & (np.arange(len(ed)) % 3 < 3))[0]
        self.D = N_["D"]
        self.web = Web(self.P, ed, SLIME(), E, "tkw")
        self.ge = N_["G"][ed].max(1)
        self.fin = big
        if sea:
            c = N_["coast"] * s
            co = np.vstack([c, c[:1]])
            V.lathe("dsh", [(0, -.05 * s), (1.55 * s, -.05 * s), (1.60 * s, .0), (1.62 * s, .10 * s), (1.66 * s, .105 * s), (1.68 * s, 0), (1.66 * s, -.06 * s), (0, -.07 * s)], K.pbr("y_dg", (.10, .20, .15), .04, coat=1., alpha=.55), E, n=120)
            self.land = plate([tuple(p) for p in c], AGAR(), E, -.012 * s, .010 * s)
            K.prim("cylinder", "se", K.pbr("y_sea", (.012, .13, .12), .08, coat=1., emit=(.05, .55, .42), es=.10 if light else .0), E, loc=(0, 0, -.030 * s), radius=1.55 * s, depth=.02 * s, vertices=120)
            self.edge = [K.tube("cs", [(*a, -.003 * s), (*((a + b) / 2), -.003 * s), (*b, -.003 * s)], .004 * s, K.pbr("y_ce", (.3, 1, .8), .4, emit=(.20, .9, .62), es=.6), E) for a, b in zip(co, co[1:])]
        self.O = []
        if oats:
            for i, p in enumerate(N_["P"][:36]):
                self.O.append(oat(E, (p[0] * s, p[1] * s, .004 * s), (oat_s or .024 * s) * (1.35 if i == 0 else 1), i))
        self.F = Sheet(self, film) if film else None
        self.RL = None

    def at(self, i):
        p = net()["P"][i] * self.s
        return self.E.matrix_world @ Vector((p[0], p[1], 0))

    def radii(self, h, t=0.):
        n = len(self.D) - 1
        k = n * (.25 + .75 * seg(h, 11., 26.) ** .8) if h > 11 else 0
        i = int(min(k, n - 1e-6))
        D = self.D[i] + (self.D[min(i + 1, n)] - self.D[i]) * (k - i)
        R_ = self.r * np.sqrt(np.clip(D, 0, 1.6)) * (D > .012)
        young = np.clip((h / 13. - self.ge) * 9, 0, 1)                              # the front has passed here
        base = .34 * self.r * (.55 + .45 * np.sin(self.ge * 60 + np.arange(len(D)) * 1.7))
        if h <= 11:
            R_ = base
        else:
            R_ = base + (R_ - base) * ease(seg(h, 11, 16))
        return R_ * young * (1 + .10 * np.sin(t * 2.6 - self.ge * 26))

    def set(self, h, t=0.):
        self.web.set(self.radii(h, t))
        if self.F:
            self.F.set(h, t)

    def rail(self, k):
        """The network of the engineers: green lines come down from above; k 0..1."""
        if self.RL is None:
            m = K.pbr("y_ra", (.02, .46, .20), .35, emit=(.03, 1, .36), es=.42)
            P = net()["P"]
            self.RL = K.empty("rl", (0, 0, 0), self.E)
            for a, b in net()["R"]:
                p, q = P[a] * self.s, P[b] * self.s
                K.tube("rl", [(*p, 0), (*((p + q) / 2), 0), (*q, 0)], .0062 * self.s, m, self.RL)
        self.RL.location.z = lerp(.55, .05, ease(k)) * self.s
        for o in self.RL.children:
            o.hide_render = k <= 0


def plate(P, m, par, z0, h):
    """A flat piece with the outline P, its top at z0 + h."""
    c = bpy.data.curves.new("plt", "CURVE")
    c.dimensions, c.fill_mode, c.extrude, c.bevel_depth = "2D", "BOTH", h / 2, h * .25
    s = c.splines.new("POLY")
    s.points.add(len(P) - 1)
    for a, p in zip(s.points, P):
        a.co = (*p[:2], 0, 1)
    s.use_cyclic_u = True
    c.materials.append(m)
    o = K.link(bpy.data.objects.new("plt", c), par)
    o.location.z = z0 + h * .25
    return o


class Sheet:
    """The thin film of slime between the veins, a height field over the land: comes with the front, dries up from hour 11 on."""

    def __init__(self, T_, n=230):
        self.T, s = T_, T_.s
        n = n if isinstance(n, int) and n > 1 else 230
        N_ = net()
        x = np.linspace(-1.12, 1.12, n)
        X, Y = np.meshgrid(x, x)
        g = np.column_stack([X.ravel(), Y.ravel()])
        d, i = near(g, N_["P"])
        w = 1 / (d + 1e-4)
        self.G = (N_["G"][i] * w).sum(1) / w.sum(1)
        q = np.random.default_rng(2)
        ph = q.uniform(0, 6.28, 12)
        kx, ky = q.normal(size=(2, 12)) * 16
        self.no = sum(np.sin(g[:, 0] * a + g[:, 1] * b + c) for a, b, c in zip(kx, ky, ph)) / 6
        self.G = self.G + .022 * self.no
        self.ok = inland(g) & (d[:, 0] < .07)
        self.g = g
        f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]
        self.o = K.mesh("sht", np.zeros((n * n, 3)), f, FILM_(), T_.E)

    def set(self, h, t=0.):
        s = self.T.s
        e = h / 13. - self.G
        on = np.clip(e * 26, 0, 1)
        fr = np.exp(-((e - .035) / .030) ** 2)                                  # the thick fan at the front
        dry = seg(h, 12, 19)
        z = -.010 + on * (.0145 + .0035 * self.no + .020 * fr * (h < 14)) - .030 * np.clip(dry * 1.9 - .45 - .45 * self.no * .8, 0, 1)
        z = np.where(self.ok, z, -.03)
        A.put(self.o, np.column_stack([self.g * s, np.clip(z, -.03, 1) * s]))
        self.o.hide_render = h <= 0 or h > 22


# ---------------------------------------------------------------- the office
SKYS = {
    "plain": ((.014, .024, .018), [(0, (.004, .008, .005)), (.27, (.30, .13, .020)), (.33, (.13, .095, .030)), (.42, (.016, .050, .038)), (1, (.001, .006, .007))], (-7, 6, 8), .55, (.70, 1, .80)),
    "texas": ((.120, .130, .080), [(0, (.22, .15, .04)), (.28, (1., .56, .13)), (.38, (.80, .55, .20)), (.56, (.14, .38, .28)), (1, (.01, .15, .18))], (-7, -6, 9), 3.4, (1, .86, .55)),
    "dawn21": ((.070, .060, .032), [(0, (.20, .08, .02)), (.27, (1., .46, .06)), (.34, (1., .66, .22)), (.46, (.50, .48, .24)), (.66, (.10, .24, .20)), (1, (.01, .08, .10))], (9, 9, 4.2), 2.6, (1, .66, .30)),
    "wood21": ((.020, .036, .022), [(0, (.006, .014, .008)), (.30, (.10, .16, .06)), (.45, (.04, .09, .05)), (1, (.004, .020, .014))], (6, 5, 9), 1.2, (1, .84, .48)),
}
A.SKY.update(SKYS)
air, key = A.air, A.key


def boxes(name, B, m, par=None, tilt=.0, seed=1, bev=.006):
    """Many boxes (x, y, z, hx, hy, hz) in one mesh."""
    q = random.Random(seed)
    v, f = [], []
    for x, y, z, a, b, c in B:
        n = len(v)
        ry, rz = q.uniform(-tilt, tilt), q.uniform(-tilt, tilt)
        for i in (-1, 1):
            for j in (-1, 1):
                for k in (-1, 1):
                    v.append((x + i * a, y + j * b + (k * c * ry + i * a * rz), z + k * c))
        f += [tuple(n + e for e in g) for g in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    o = K.mesh(name, v, f, m, par, smooth=False)
    if bev:
        w = o.modifiers.new("b", "BEVEL")
        w.width, w.segments = bev, 2
    return o


class Clock:
    """The brass countdown above the door: set(n) hours left. Digits are made once (0..26)."""

    def __init__(self, loc=(0, 2.4, 2.5), s=1., vals=(26,), par=None):
        E = self.E = K.empty("clk", loc, par)
        E.scale = (s,) * 3
        K.prim("cube", "ck", WALN(), E, loc=(0, .06, 0), scale=(.44, .10, .27), size=2, bevel=.04)
        K.prim("cube", "ck", BLACK(), E, loc=(0, -.035, 0), scale=(.36, .012, .20), size=2, bevel=.01)
        A.frame([(-.37, -.05, -.21), (.37, -.05, -.21), (.37, -.05, .21), (-.37, -.05, .21), (-.37, -.05, -.21)], .018, GOLD(), E)
        for q in (-1, 1):
            K.prim("uv_sphere", "ck", GOLD(), E, loc=(q * .2, .0, .32), scale=(.09, .09, .07), segments=30, ring_count=18)
        self.G = {v: V.digits(str(v), AMB(), .40, .008, .004, E, (0, -.055, -.135)) for v in vals}

    def set(self, n):
        for v, o in self.G.items():
            o.hide_render = v != n


def office(k=1., y=3.2, map_=True, window=True, desk=True, clock=(26,), tgt=(0, .4, 1.1), night=True, seed=1):
    """The office of the head of the railway: walnut below, bottle green tiles above, brass lamps, an arched window. Returns a dict of its things."""
    A.air("plain" if night else "dawn21", 1.2 if night else 1., tgt)
    O = {}
    fl = [(x * .5 + (j % 2) * .25, j * .125 - 2.4, -.02, .245, .060, .02) for j in range(48) for x in range(-12, 13)]
    boxes("flo", fl, mat("y_fl", (.20, .080, .028), .30, coat=.8, bump=.12, bscale=6), None, .003, 3, .004)
    st = .165
    T1, T2 = [], []
    win = (1.05, 2.55, 1.0, 2.75) if window else None
    for j in range(16):
        for i in range(-34, 35):
            x, z = i * st + (j % 2) * st / 2, 1.05 + j * st
            if win and win[0] - .10 < x < win[1] + .10 and z < win[3] + .1:
                continue
            (T2 if j in (4, 15) else T1).append((x, y, z, st / 2 - .006, .02, st / 2 - .006))
    boxes("tl", T1, TILE(), None, .03, seed, .010)
    boxes("tl", T2, TILE2(), None, .03, seed, .010)
    K.prim("cube", "wb", WALN(), None, loc=(0, y + .20, 1.9), scale=(7, .10, 2.4), size=2) if not window else [K.prim("cube", "wb", WALN(), None, loc=((win[0] - 7) / 2, y + .16, 1.9), scale=((win[0] + 7) / 2, .10, 2.4), size=2), K.prim("cube", "wb", WALN(), None, loc=((win[1] + 7) / 2, y + .16, 1.9), scale=((7 - win[1]) / 2, .10, 2.4), size=2), K.prim("cube", "wb", WALN(), None, loc=(1.8, y + .16, win[3] + .8), scale=(.75, .10, .75), size=2), K.prim("cube", "wb", WALN(), None, loc=(1.8, y + .16, .45), scale=(.75, .10, .52), size=2)]
    boxes("pn", [(x * .62, y - .03, .48, .27, .025, .36) for x in range(-9, 10)], WALN(), None, .0, 2, .02)
    K.prim("cube", "sk", GOLD(), None, loc=(0, y - .04, .955), scale=(6, .03, .012), size=2, bevel=.004)
    K.prim("cube", "sk", WALN(), None, loc=(0, y - .05, .06), scale=(6, .05, .07), size=2, bevel=.02)
    if window:
        m = GOLD()
        A.frame([(win[0], y - .06, win[2]), (win[1], y - .06, win[2]), (win[1], y - .06, win[3]), (win[0], y - .06, win[3]), (win[0], y - .06, win[2])], .035, m)
        for i in (1, 2):
            K.tube("wn", [(win[0] + .5 * i, y - .04, win[2]), (win[0] + .5 * i, y - .04, win[3])], .013, m)
        for z in (1.6, 2.2):
            K.tube("wn", [(win[0], y - .04, z), (win[1], y - .04, z)], .013, m)
        for i in range(16):                                                 # the lamps of the yard
            q = random.Random(i + seed)
            K.prim("uv_sphere", "yl", AMB(), None, loc=(q.uniform(.6, 7), q.uniform(14, 30), q.uniform(-.5, 3.5)), radius=q.uniform(.05, .11), segments=12, ring_count=8)
    for x in (-2.9, -.05, 3.35):
        L = K.empty("lmp", (x, y - .22, 2.62))
        K.tube("lm", [(0, .2, .0), (0, .08, .16), (0, -.02, .12), (0, -.04, .02)], .014, GOLD(), L)
        V.lathe("lm", [(.03, .05), (.06, .03), (.15, -.06), (.155, -.065), (.05, .02)], GREEN(), L, n=50).location = (0, -.04, 0)
        K.prim("uv_sphere", "lm", AMB(), L, loc=(0, -.04, -.03), radius=.048, segments=24, ring_count=14).visible_shadow = False
        K.light("POINT", (0, -.10, -.10), 46 * k, (1, .70, .34), .06, None, L)
    if map_:
        O["map"] = knot((-1.55, y - .06, 1.98))
    if clock:
        O["clock"] = Clock((-3.55 if map_ else -1.4, y - .06, 2.05), .95, clock)
    if desk:
        O["desk"] = desktop((0, .35, 0))
    A.key(1.45 * k, tgt)
    return O


def desktop(loc=(0, 0, 0), w=1.15, h=.80, par=None):
    """The walnut desk with a green leather top; its top is at h."""
    E = K.empty("dsk", loc, par)
    K.prim("cube", "dk", WALN(), E, loc=(0, 0, h - .035), scale=(w, .46, .035), size=2, bevel=.015)
    K.prim("cube", "dk", mat("y_lt", (.012, .10, .05), .6, bump=.3, bscale=60), E, loc=(0, 0, h + .001), scale=(w - .08, .38, .004), size=2, bevel=.003)
    for s in (-1, 1):
        K.prim("cube", "dk", WALN(), E, loc=(s * (w - .28), .02, h / 2 - .03), scale=(.24, .38, h / 2 - .04), size=2, bevel=.015)
        for i in range(3):
            K.prim("cube", "dk", WALN(), E, loc=(s * (w - .28), -.375, .15 + .21 * i), scale=(.20, .018, .088), size=2, bevel=.012)
            K.prim("uv_sphere", "dk", GOLD(), E, loc=(s * (w - .28), -.405, .15 + .21 * i), radius=.020, segments=18, ring_count=12)
    K.prim("cube", "dk", WALN(), E, loc=(0, -.10, h / 2 + .08), scale=(w - .5, .02, .24), size=2, bevel=.01)
    return E


def knot(loc, w=.95, h=.66, seed=5, n=11):
    """Burghi's own plan: pins and red wool in one big knot, in a gold frame."""
    E = K.empty("knt", loc)
    K.prim("cube", "kt", PAPER(), E, scale=(w, .012, h), size=2)
    A.frame([(-w, -.02, -h), (w, -.02, -h), (w, -.02, h), (-w, -.02, h), (-w, -.02, -h)], .035, GOLD(), E)
    q = random.Random(seed)
    cols = (WOOL(), GREEN(), SAFF(), WOOL())
    P = [(q.uniform(-.85, .85) * w, -.03, q.uniform(-.82, .82) * h) for _ in range(26)]
    for p in P:
        K.prim("uv_sphere", "kt", GOLD(), E, loc=p, radius=.022, segments=16, ring_count=10)
    for i in range(n):
        S = [q.choice(P)]
        for _ in range(4):
            a = q.uniform(0, 6.28)
            S.append((q.gauss(0, .26) * w + .13 * math.cos(a), -.035 - .012 * i * .5 - q.uniform(0, .02), q.gauss(0, .26) * h + .13 * math.sin(a)))
        S.append(q.choice(P))
        K.tube("kt", S, .0085, cols[i % 4], E)
    return E


def bowl(par=None, loc=(0, 0, 0), r=.36, h=.20):
    """A glass bowl; its bottom is at the origin."""
    E = K.empty("bwl", loc, par)
    return V.lathe("bwl", [(0, 0), (r * .55, 0), (r * .86, h * .30), (r, h), (r * .985, h * 1.02), (r * .95, h), (r * .82, h * .34), (r * .52, .018), (0, .014)], K.pbr("y_gl", (.55, .80, .62), .03, coat=1., alpha=.22), E, n=90) and E


def crate(par=None, loc=(0, 0, 0), s=1.):
    """A wooden box with holes and a lid (self.lid is an empty at its hinge, back)."""
    E = K.empty("crt", loc, par)
    E.scale = (s,) * 3
    w = mat("y_cr", (.40, .20, .075), .8, bump=.6, bscale=7)
    B = []
    for i in range(4):
        z = .055 + .115 * i
        B += [(0, -.30, z, .36, .012, .052), (0, .30, z, .36, .012, .052), (-.35, 0, z, .012, .30, .052), (.35, 0, z, .012, .30, .052)]
    B += [(0, 0, .01, .35, .30, .01)] + [(a * .335, b * .315, .23, .035, .012, .23) for a in (-1, 1) for b in (-1, 1)]
    boxes("cr", B, w, E, .004, 2, .006)
    LD = K.empty("lid", (0, .30, .47), E)
    boxes("cr", [(0, -.05 - .10 * i, .012, .375, .047, .013) for i in range(6)] + [(a * .28, -.30, .032, .03, .29, .010) for a in (-1, 1)], w, LD, .004, 3, .006)
    return E, LD


class Stamp:
    """Burghi's stamp «مقبول». hit(k): 0 above .. 1 on the paper; the word stays."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None):
        E = self.E = K.empty("stp", loc, par)
        E.scale = (s,) * 3
        self.w, _ = D.picture("stw", "s21_ok.png", .30, .14, E, 0, (0, 0, .004), (-PI / 2, 0, .10))
        self.H = K.empty("sth", (0, 0, .4), E)
        V.lathe("sp", [(0, 0), (.13, 0), (.14, .01), (.14, .045), (.06, .07), (.035, .12), (.030, .19), (.055, .23), (.060, .27), (.035, .31), (0, .315)], WALN(), self.H, n=60)
        V.lathe("sp", [(.142, .012), (.147, .015), (.147, .040), (.142, .043)], GOLD(), self.H, n=60)
        self.w.hide_render = True

    def hit(self, k, after=False):
        self.H.location.z = lerp(.42, .012, k)
        self.w.hide_render = not (after or k > .98)


# ---------------------------------------------------------------- trains
class Train:
    """A round little train, rust red and cream; runs to -y; origin on the rails. n waggons behind."""

    def __init__(self, loc=(0, 0, 0), s=1., n=2, par=None, watt=60):
        E = self.E = K.empty("trn", loc, par)
        E.scale = (s,) * 3
        self.C = []
        gl = K.pbr("y_wi", (1, .70, .30), .15, coat=1., emit=(1, .56, .16), es=.9)
        for i in range(n + 1):
            U = K.empty("tc", (0, i * 2.62, 0), E)
            self.C.append(U)
            B = K.empty("tb", (0, 0, 0), U)
            K.prim("cube", "tr", RUST(), B, loc=(0, 0, .62), scale=(.50, 1.22, .30), size=2, bevel=.12)
            K.prim("cube", "tr", CREAM(), B, loc=(0, 0, 1.02), scale=(.485, 1.20, .30), size=2, bevel=.18)
            K.prim("cube", "tr", GREEN(), B, loc=(0, 0, 1.33), scale=(.36, 1.08, .05), size=2, bevel=.05)
            K.prim("cube", "tr", GOLD(), B, loc=(0, 0, .80), scale=(.512, 1.20, .016), size=2, bevel=.01)
            for q in (-1, 1):
                for j in range(5):
                    K.prim("cube", "tw", gl, B, loc=(q * .478, -.88 + .44 * j, 1.05), scale=(.015, .15, .12), size=2, bevel=.03)
            if i == 0:
                K.prim("uv_sphere", "tr", RUST(), B, loc=(0, -1.12, .64), scale=(.50, .34, .33), segments=60, ring_count=34)
                K.prim("uv_sphere", "tr", CREAM(), B, loc=(0, -1.05, 1.00), scale=(.475, .32, .32), segments=60, ring_count=34)
                K.prim("uv_sphere", "tw", K.pbr("y_ws", (.02, .06, .05), .04, coat=1.), B, loc=(0, -1.17, 1.06), scale=(.40, .235, .17), segments=60, ring_count=30)
                for q in (-1, 0, 1):
                    K.prim("uv_sphere", "tl", K.pbr("y_hl", (1, .84, .50), .2, emit=(1, .72, .30), es=5.), B, loc=(q * .27, -1.42 - .035 * (q == 0), .62), scale=(.075, .035, .075), segments=30, ring_count=16)
                V.lathe("tr", [(.0, 0), (.09, 0), (.10, .02), (.07, .05), (0, .055)], GOLD(), B, n=40).location = (0, -.95, 1.31)
                self.L = K.light("SPOT", (0, -1.55, .72), watt * 10, (1, .80, .46), .12, (0, -8, .1), U, 60)
            for q in (-1, 1):
                for j in (-.75, .75):
                    for d in (-.2, .2):
                        K.prim("cylinder", "tk", STEEL(), U, loc=(q * .36, j + d, .16), rot=(0, PI / 2, 0), radius=.15, depth=.05, vertices=40, bevel=.008)
            K.prim("cube", "tk", BLACK(), U, loc=(0, 0, .30), scale=(.36, 1.05, .07), size=2, bevel=.02)

    def shake(self, t, k=1.):
        for i, U in enumerate(self.C):
            U.children[0].location.z = .012 * k * math.sin(t * 15 + i * 2)
            U.children[0].rotation_euler.y = .010 * k * math.sin(t * 9 + i)


class Path:
    """A smooth line through points: S(u) = place, S(u, 1) = direction, u 0..1."""

    def __init__(self, P):
        P = np.asarray(P, float)
        self.P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
        self.n = len(P) - 1

    def __call__(self, u, d=0):
        u = np.clip(np.asarray(u, float), 0, 1) * self.n
        i = np.minimum(u.astype(int), self.n - 1)
        f = (u - i)[..., None]
        a, b, c, e = (self.P[i + k] for k in range(4))
        if d:
            return .5 * ((c - a) + 2 * f * (2 * a - 5 * b + 4 * c - e) + 3 * f * f * (3 * b - 3 * c + e - a))
        return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - e) * f ** 2 + (3 * b - 3 * c + e - a) * f ** 3)


def rails(P, g=.36, step=.42, h=None, m=None, wood=True, r=.028):
    """Two rails and sleepers along the line P (list of (x, y, z)), smooth."""
    P = np.array(P, float)
    n = 14 * len(P)
    c = np.linspace(0, 1, len(P))
    u = np.linspace(0, 1, n)
    S = Path(P)
    Q_, T_ = S(u), S(u, 1)
    T_ /= np.linalg.norm(T_, axis=1)[:, None]
    N_ = np.column_stack([-T_[:, 1], T_[:, 0], 0 * T_[:, 0]])
    for s in (-1, 1):
        K.tube("rl", [tuple(p) for p in (Q_ + s * g * N_ + (0, 0, .075))[::4]], r, m or STEEL())
    if wood:
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q_, axis=0), axis=1))]
        w = mat("y_sw", (.12, .055, .025), .9, bump=.6, bscale=8)
        for d in np.arange(0, L[-1], step):
            k = np.interp(d, L, u)
            p, t = S(k), S(k, 1)
            K.prim("cube", "sl", w, None, loc=(p[0], p[1], p[2] + .02), rot=(0, 0, math.atan2(-t[0], t[1])), scale=(g * 1.55, .075, .032), size=2, bevel=.01)
    return S


def leaves(n=300, box=((-4, 4), (-1.5, 6)), z=0., seed=1, s=(.10, .22), cols=((.36, .13, .025), (.50, .24, .035), (.20, .10, .025), (.16, .15, .03))):
    """Fallen leaves that lie on the ground, in one mesh per colour."""
    q = random.Random(seed)
    for c, col in enumerate(cols):
        v, f = [], []
        for i in range(n // len(cols)):
            x, y, r, a = q.uniform(*box[0]), q.uniform(*box[1]), q.uniform(*s), q.uniform(0, 6.28)
            ti = (q.uniform(-.35, .35), q.uniform(-.35, .35))
            o = len(v)
            for u_, w_ in ((0, 0), (.3, .26), (.65, .30), (1, 0), (.65, -.30), (.3, -.26), (.5, 0)):
                lx, ly = (u_ - .5) * r * 2, w_ * r * 2
                zz = z + .012 + .03 * r + abs(ly) * .35 + lx * ti[0] + ly * ti[1] + q.uniform(0, .02) * 0 + .02 * (i % 7) / 7
                v.append((x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a), max(z + .003, zz)))
            f += [(o + 6, o + k, o + (k + 1) % 6) for k in range(6)]
        K.mesh("lvs", v, f, mat("y_lf%d" % c, col, .7, bump=.3, bscale=30, sss=.2), None).modifiers.new("s", "SOLIDIFY").thickness = .004


class Lamps:
    """Little amber windows round every town of a Tokyo dish; on(h) = those the slime has reached by hour h."""

    def __init__(self, T_, n=9, r=.0035, spread=.030, seed=1):
        self.T = T_
        q = np.random.default_rng(seed)
        P = net()["P"][:36]
        self.G = np.repeat(net()["G"][:36], n)
        a, d = q.uniform(0, 6.28, 36 * n), .012 + spread * q.uniform(.4, 1, 36 * n) ** .7
        self.P = np.column_stack([np.repeat(P[:, 0], n) + d * np.cos(a), np.repeat(P[:, 1], n) + d * np.sin(a), q.uniform(.004, .022, 36 * n)]) * T_.s
        self.r = r * T_.s * q.uniform(.6, 1.2, 36 * n)
        self.D = W.Dots(36 * n, (1, .56, .14), 3., "lmps", T_.E)

    def on(self, h, t=0.):
        k = np.clip((h / 13. - self.G) * 14, 0, 1)
        self.D.set(self.P, self.r * k * (1 + .12 * np.sin(t * 7 + np.arange(len(k)) * 2.1)) + 1e-6)


def hour(p):
    """The hour at which the front comes past the map point p."""
    d, i = near(np.array([p], float), net()["P"])
    return 13 * float(net()["G"][i[0]].mean())


def spot(p, s):
    """The place of a dish of size s so that the map point p (-1..1) lies at the origin."""
    return (-p[0] * s, -p[1] * s, 0)


# ---------------------------------------------------------------- inside a vein
class Vein:
    """The inside of a vein along y: a wall that squeezes in waves and a river of gold. set(t, s, k): s = how far the river has run, k = strength of the squeeze."""

    def __init__(self, R_=3.0, y0=-6., y1=42., level=-.55, grains=900, lamps=46, seed=1, bend=1.4):
        self.R, self.bend, self.lv, self.y0, self.y1 = R_, bend, level, y0, y1
        self.nt, self.ny = 72, 190
        nt, ny = self.nt, self.ny
        f = [(j * nt + i, j * nt + (i + 1) % nt, (j + 1) * nt + (i + 1) % nt, (j + 1) * nt + i) for j in range(ny - 1) for i in range(nt)]
        self.w = K.mesh("vw", np.zeros((nt * ny, 3)), f, K.pbr("y_vw", (.62, .17, .010), .34, coat=.7, sss=.3, bump=.4, bscale=2.2, emit=(1, .26, .01), es=.10), None)
        a, y = np.arange(nt) * 2 * PI / nt, np.linspace(y0, y1, ny)
        self.a, self.y = a, y
        self.rb = np.array([[.16 * K.fbm(math.cos(b) * 1.6 + 5, math.sin(b) * 1.6, c * .28 + seed, 3) + .09 * (1 - min(1, abs(K.fbm(math.cos(b) * 2.2, math.sin(b) * 2.2, c * .55 + seed, 2)) * 6)) for b in a] for c in y])
        n = 110
        self.gx, self.gy = np.meshgrid(np.linspace(-R_ * 1.15, R_ * 1.15, 50), np.linspace(y0, y1, n * 2))
        m = 50
        self.v = K.mesh("rv", np.zeros((m * n * 2, 3)), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(2 * n - 1) for i in range(m - 1)], K.pbr("y_rv", (.80, .43, .004), .10, coat=1., bump=.10, bscale=3, emit=(1, .50, .02), es=.10), None)
        q = np.random.default_rng(seed)
        self.G = np.column_stack([q.uniform(-1, 1, grains) * R_ * .92, q.uniform(0, 1, grains), q.uniform(-.02, .06, grains)])
        self.gr = q.uniform(.018, .05, grains)
        self.D = W.Dots(grains, (1, .62, .12), 1.2, "grn")
        self.N = []
        for i in range(lamps):
            E = K.empty("nuc", (0, 0, 0))
            K.prim("uv_sphere", "nu", K.pbr("y_nu", (1, .40, .06), .15, coat=1., alpha=.45, emit=(1, .30, .02), es=.35), E, radius=1, segments=36, ring_count=20)
            K.prim("uv_sphere", "nu", K.pbr("y_nk", (1, .66, .24), .4, emit=(1, .58, .16), es=2.6), E, loc=(.1, 0, .05), radius=.42, segments=24, ring_count=14)
            self.N.append((E, q.uniform(-1, 1) * R_ * .85, q.uniform(0, 1), q.uniform(-.3, 1.5) if i % 3 else q.uniform(-.1, .1), q.uniform(.10, .24), q.uniform(0, 6.28)))
        for i, y_ in enumerate(np.linspace(y0 + 3, y1 - 4, 7)):
            K.light("POINT", (self.cx(y_) + (-1) ** i * .9, y_, 1.3), 190, (1, .62, .22), .6).visible_glossy = False

    def cx(self, y):
        return self.bend * np.sin(np.asarray(y) * .11) * np.clip((np.asarray(y) - 3) / 8, 0, 1)

    def wave(self, y, t, k=1., w=1.9):
        return .085 * k * np.sin(np.asarray(y) * .62 - t * w)

    def set(self, t, s=0., k=1., w=1.9):
        sq = self.wave(self.y, t, k, w)
        r = self.R * (1 + sq[:, None] + self.rb * .55)
        x = self.cx(self.y)[:, None] + r * np.cos(self.a)[None]
        z = r * np.sin(self.a)[None] * .84 + .55
        A.put(self.w, np.stack([x, np.repeat(self.y[:, None], self.nt, 1), z], -1).reshape(-1, 3))
        A.put(self.v, np.column_stack([self.gx.ravel() + self.cx(self.gy.ravel()), self.gy.ravel(), self.h(self.gx, self.gy, t, s, k, w).ravel()]))
        sp = self.y1 - self.y0
        y = self.y0 + (self.G[:, 1] * sp + s * (1 - .45 * (self.G[:, 0] / self.R) ** 2)) % sp
        self.D.set(np.column_stack([self.G[:, 0] + self.cx(y), y, self.h(self.G[:, 0], y, t, s, k, w) + self.G[:, 2]]), self.gr)
        for E, a, b, c, q, p in self.N:
            yy = self.y0 + (b * sp + s * .8) % sp
            E.location = (a + float(self.cx(yy)), yy, float(self.h(a, yy, t, s, k, w)) + .10 + max(0, c) + .06 * math.sin(t * 1.4 + p))
            E.scale = (q * (1 + .05 * math.sin(t * 2 + p)),) * 3

    def h(self, x, y, t, s=0., k=1., w=1.9):
        y_ = np.asarray(y) - s
        return self.lv - 1.6 * self.wave(y, t, k, w) + .05 * np.sin(y_ * 1.3 + x * .8) + .035 * np.sin(y_ * 2.7 - np.asarray(x) * 1.9 + 1) + .02 * np.sin(y_ * 5.1 + np.asarray(x) * 3)


def raft(s=1.3):
    """An oat flake as a boat; its deck is near z .10."""
    E = K.empty("rft", (0, 0, 0))
    oat(E, (0, 0, 0), s, 1, (0, 0, 1.4))
    return E


# ---------------------------------------------------------------- the maze
class Maze:
    """Brass walls on dark agar with one shortest way between two doors. slime(fill 0..1, prune 0..1): fills every alley from both ends, then leaves the dead ends."""

    def __init__(self, nx=9, ny=7, c=1., h=.62, seed=3, loops=4, par=None, wt=.05, r=.17, m=None):
        q = random.Random(seed)
        self.nx, self.ny, self.c = nx, ny, c
        idx = lambda i, j: j * nx + i
        P = [((i - (nx - 1) / 2) * c, j * c) for j in range(ny) for i in range(nx)]
        op, seen, st = set(), {0}, [0]
        while st:
            a = st[-1]
            i, j = a % nx, a // nx
            nb = [idx(i + d, j + e) for d, e in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= i + d < nx and 0 <= j + e < ny and idx(i + d, j + e) not in seen]
            if nb:
                b = q.choice(nb)
                op.add((min(a, b), max(a, b)))
                seen.add(b)
                st.append(b)
            else:
                st.pop()
        al = [(idx(i, j), idx(i + 1, j)) for j in range(ny) for i in range(nx - 1)] + [(idx(i, j), idx(i, j + 1)) for j in range(ny - 1) for i in range(nx)]
        sh = [e for e in al if e not in op]
        q.shuffle(sh)
        op |= set(sh[:loops])
        self.P, self.op = np.array(P), sorted(op)
        self.A, self.B = 0, nx * ny - 1                                          # the doors: front left, back right
        d = {k: self.bfs(k) for k in (self.A, self.B)}
        dA, dB = d[self.A], d[self.B]
        L = dA[self.B]
        cur, self.path = self.B, [self.B]
        while cur != self.A:
            cur = next(b for b in self.nb(cur) if dA[b] == dA[cur] - 1)
            self.path.append(cur)
        self.path = self.path[::-1]
        pe = {(min(a, b), max(a, b)) for a, b in zip(self.path, self.path[1:])}
        dp = self.multi(self.path)
        self.E = np.array(self.op)
        self.on = np.array([e in pe for e in self.op])
        self.far = np.array([max(dp[a], dp[b]) for a, b in self.op], float)
        self.far[self.on] = 0
        self.fill = np.array([min(max(dA[a], dA[b]), max(dB[a], dB[b])) for a, b in self.op], float)
        E = self.E0 = K.empty("mz", (0, 0, 0), par)
        Bx, x0, y0 = [], -(nx / 2) * c, -c / 2
        g = m or GOLD()
        for i in range(nx):
            for j in range(ny + 1):
                if j in (0, ny) and (idx(i, 0) == self.A and j == 0 or idx(i, ny - 1) == self.B and j == ny):
                    continue
                if 0 < j < ny and (idx(i, j - 1), idx(i, j)) in op:
                    continue
                Bx.append((x0 + (i + .5) * c, y0 + j * c, h / 2, c / 2 + wt / 2, wt / 2, h / 2))
        for j in range(ny):
            for i in range(nx + 1):
                if 0 < i < nx and (idx(i - 1, j), idx(i, j)) in op:
                    continue
                Bx.append((x0 + i * c, y0 + (j + .5) * c, h / 2, wt / 2, c / 2 - wt / 2, h / 2))
        boxes("mzw", Bx, g, E, 0, 1, .012)
        K.prim("cube", "mzf", AGAR(), E, loc=(0, y0 + ny * c / 2, -.05), scale=(nx * c / 2 + .6 * c, ny * c / 2 + .6 * c, .05), size=2, bevel=.03)
        self.r = r * c
        self.W = Web(np.column_stack([self.P, np.full(len(P), .05 * c)]), self.E, SLIME(), E, "mzs", .8)
        self.L = L

    def nb(self, a):
        return [y if x == a else x for x, y in self.op if a in (x, y)]

    def bfs(self, s):
        return self.multi([s])

    def multi(self, S_):
        d, Q_ = {s: 0 for s in S_}, list(S_)
        for a in Q_:
            for b in self.nb(a):
                if b not in d:
                    d[b] = d[a] + 1
                    Q_.append(b)
        return d

    def slime(self, fill=1., prune=0., t=0., fat=0.):
        f = np.clip((fill * (self.fill.max() + 1.5) - self.fill + .6) * .9, 0, 1)
        m = self.far.max() + 1
        g = np.where(self.on, 1., np.clip(1 - (prune * (m + 1.) - (m - self.far)) * .8, 0, 1))
        self.W.set(self.r * f * np.where(self.on, 1 + fat * prune, g) * (g > .02) * (1 + .10 * np.sin(t * 2.6 - self.fill * 1.3)))

    def at(self, k, z=0.):
        """World point of the k-th cell of the way (floats allowed)."""
        k = min(max(k, 0), len(self.path) - 1 - 1e-6)
        a, b = self.P[self.path[int(k)]], self.P[self.path[int(k) + 1]]
        p = a + (b - a) * (k % 1)
        return self.E0.matrix_world @ Vector((*p, z))
