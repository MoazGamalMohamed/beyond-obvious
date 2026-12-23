"""Kit of film 17: the glacier that bleeds. A hospital comedy on the ice of Antarctica.

Burghi is the great surgeon: a cream cap, a brass mirror on the forehead, a stethoscope. Ziad is the doctor who asks: a burnt orange parka with fur, a knitted hat. The patient is a wall of jade ice with a deep red tongue.
Colours: jade ice, deep red, ambulance yellow, canvas green, brass."""
import math
import random

import bpy
import cast as C
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import radio as D
import rain as R
import space3 as S3
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
YEL = lambda: mat("c_ye", (.66, .27, .006), .28, coat=.9)
RED = lambda: mat("c_rd", (.50, .016, .005), .14, bump=.35, bscale=6, col2=(.30, .010, .003), cscale=1.4, coat=1.)
CANV = lambda: mat("c_cv", (.11, .25, .12), .92, bump=.5, bscale=60, col2=(.08, .19, .09), cscale=2)
LINEN = lambda: mat("c_ln", (.74, .68, .48), .9, bump=.3, bscale=50)
PLAST = lambda: mat("c_pl", (.74, .42, .13), .8, bump=.3, bscale=30)
FUR = lambda: mat("c_fu", (.66, .50, .28), 1., bump=1., bscale=40)
ICE = lambda: mat("c_ic", (.27, .56, .39), .26, bump=.55, bscale=2.2, col2=(.055, .31, .21), cscale=.45, coat=.6)
DEEP = lambda: mat("c_dp", (.10, .42, .29), .12, bump=.35, bscale=2.6, col2=(.03, .22, .15), cscale=.7, coat=1.)
SNOW = lambda: mat("c_sn", (.50, .56, .40), .6, bump=.3, bscale=9, col2=(.34, .50, .36), cscale=.6)
CREAM, BRASS, BLACK, LEATH, WOOD, STEEL, REDB, AMBER = D.CREAM, D.BRASS, D.BLACK, D.LEATH, D.WOOD, D.STEEL, D.REDB, D.AMBER


# ---------------------------------------------------------------- the two doctors
def burghi(cap=True, steth=True):
    """Dr Burghi. The stethoscope's disc is the empty "cdisc" (body space)."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if cap:
        E = K.empty("ccap", (0, .02, .40), H)
        V.lathe("cc", [(.262, -.02), (.285, .02), (.300, .08), (.262, .16), (.15, .20), (0, .205)], LINEN(), E, n=70, sy=.86, wave=.012, k=17)
        K.prim("torus", "cc", mat("c_cb", (.06, .28, .14), .9), E, loc=(0, 0, 0), scale=(1, .86, 1.5), major_radius=.272, minor_radius=.018, major_segments=70)
        F = K.empty("cmir", (.05, -.262, .06), E)
        F.rotation_euler = (1.35, 0, .12)
        V.lathe("cm", [(0, .0), (.05, .008), (.088, .03), (.094, .032), (.090, .022), (.05, -.004), (0, -.012)], mat("c_mr", (.95, .72, .30), .10, .9), F, n=50)
    if steth:
        K.tube("cst", [(-.13, .10, .50), (-.21, -.10, .44), (-.17, -.245, .30), (-.02, -.300, .10), (.06, -.305, .06)], .013, BLACK(), B)
        K.tube("cst", [(.13, .10, .50), (.21, -.10, .44), (.17, -.245, .30), (-.02, -.300, .10)], .013, BLACK(), B)
        e = K.empty("cdisc", (.08, -.312, .05), B)
        K.prim("cylinder", "cs", BRASS(), e, rot=(PI / 2, 0, 0), radius=.042, depth=.026, vertices=40, bevel=.008)
    return b


def ziad(loc=(0, 0, 0), rot=0., hat=True):
    """Dr Ziad: a burnt orange parka with a fur collar and a green knitted hat. S3.wear(z) after K.face()."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_pk", (.38, .085, .005), .8, bump=.45, bscale=26, sss=.04), K.pbr("z_ptr", (.045, .050, .030), .8, bump=.25, bscale=60)
    m1 = K.pbr("z_pkb", (.78, .60, .26), .8, bump=.4, bscale=26)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
        if "shirt" in n:
            o.data.materials.append(m1)
            k = len(o.data.materials) - 1
            zs = [p.center.z for p in o.data.polygons]
            a, b = min(zs), max(zs)
            for p in o.data.polygons:
                if .40 < (p.center.z - a) / (b - a) < .455:
                    p.material_index = k
        if "snow_body" in n:
            o.data.materials.append(m)
            k = len(o.data.materials) - 1
            for p in o.data.polygons:
                if .14 < abs(p.center.x) < .60 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zph", (0, 0, 0))
    K.prim("torus", "zf", FUR(), E, loc=(0, .012, -.268), rot=(.16, 0, 0), scale=(1.12, 1, 1), major_radius=.098, minor_radius=.042, major_segments=50)
    if hat:
        V.bobble(E, (0, .012, .035), .118, (.52, .22, .010), "c17", 1.12, .0)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.760)))
    return z


# ---------------------------------------------------------------- light and land
SKY = {
    "day": ((.10, .12, .080), [(0, (.30, .34, .22)), (.30, (.80, .66, .34)), (.45, (.34, .46, .28)), (1, (.03, .20, .16))], (-9, -5, 7), 2.1, (1, .80, .44)),
    "eve": ((.085, .070, .038), [(0, (.10, .10, .05)), (.29, (.50, .22, .04)), (.33, (1., .52, .10)), (.45, (.62, .42, .14)), (.65, (.14, .28, .16)), (1, (.02, .12, .10))], (-12, 4, 3.2), 3.4, (1, .60, .20)),
    "night": ((.014, .032, .024), [(0, (.004, .014, .010)), (.31, (.012, .055, .040)), (.40, (.04, .13, .08)), (.6, (.012, .07, .05)), (1, (.002, .016, .016))], (8, 5, 9), .8, (.62, 1, .72)),
}


def air(look="day", k=1., tgt=(0, 3, 1.2)):
    """Sky and sun of the ice country."""
    w, sky, sun, p, c = SKY[look]
    K.world(w, 1)
    H_.gradient((0, 90, -30), (340, 130), sky, 1.)
    K.light("SUN", sun, p * k, c, .04, (0, 6, 0))
    K.light("AREA", (6, -4, 7), 800 * k * (.35 if look == "night" else 1), (.46, 1, .74), 4, tgt).visible_glossy = False


def key(k=1., tgt=(0, 0, 1.2), warm=(1, .76, .42), cool=(.42, 1, .70)):
    """Two soft lamps on the actors."""
    for p, e, c, s in (((-2.5, -3.4, 2.7), 230, warm, 1.5), ((2.8, -2.6, 2.3), 95, cool, 1.6), ((1.4, 2.6, 3.0), 130, warm, 1.2)):
        K.light("AREA", (tgt[0] + p[0], tgt[1] + p[1], p[2] + tgt[2] - 1.), e * k, c, s, tgt).visible_glossy = False


class Glacier:
    """The patient: a wall of jade ice at y = 11 with a red tongue from the mouth at (0, wall, 4.8) down to the frozen lake. flow(t, k): k = how far down it has come (0..1)."""

    def __init__(self, seed=3, red=True, lake=True, x=22., top=6.4, n=150):
        self.s, V_ = seed, []
        nx, nz = n, 60
        for j in range(nz):
            for i in range(nx):
                a, q = -x + 2 * x * i / (nx - 1), j / (nz - 1)
                tp = top + 1.7 * K.fbm(a * .3, 0, 6 + seed, 4) - .06 * abs(a)
                z = -.4 + (tp + .4) * min(1, q / .8)
                V_.append((a, self.wall(a, z) + (14 * (q - .8) / .2 if q > .8 else 0), z + (1.2 * (q - .8) / .2 if q > .8 else 0)))
        K.mesh("ic", V_, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], ICE(), None)
        if lake:
            K.terrain("lk", SNOW(), (70, 46), 130, lambda a, b: .10 * K.fbm(a * .3, b * .3, 4, 4), None).location = (0, -2, -.1)
        self.red = red
        if red:
            self.mouth = Vector((.05, self.wall(.05, 4.8) - .06, 4.8))
            K.prim("uv_sphere", "mo", K.pbr("hol", (.002, .001, .001), 1.), None, loc=self.mouth + Vector((0, .06, 0)), scale=(.70, .30, .34), segments=40, ring_count=20)
            for i in range(9):                                                 # icicles over it: one day we shall see that this is a mouth
                x = -.62 + .155 * i
                L_ = (.34, .52, .30, .20, .24, .18, .30, .56, .32)[i]
                V.lathe("ti", [(0, -L_), (.012, -L_ + .03), (.050, -.10), (.085, .05), (0, .12)], DEEP(), None, n=20).location = (x + .05, self.mouth.y - .30 + .10 * abs(i - 4) / 4, self.mouth.z + .36 - .05 * (abs(i - 4) / 4) ** 2)
            N, M_ = 26, 80
            self.N = N
            self.F = K.mesh("fal", [(0, 0, 0)] * (N * M_), [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M_ - 1) for i in range(N - 1)], RED(), None)
            B = []
            for j in range(M_):
                q = j / (M_ - 1)
                if q < .55:
                    f = q / .55
                    z, wd, off = lerp(4.6, .10, f), .35 + 1.0 * f ** 1.6, .16 + .10 * f
                else:
                    f = (q - .55) / .45
                    z, wd, off = .06 - .02 * f, (1.35 + 2.6 * math.sin(PI * min(1, f * .72)) ** 1.2) * math.sqrt(max(0, 1 - f ** 5)) + .02, .26 + 5.2 * f
                for i in range(N):
                    a = -1 + 2 * i / (N - 1)
                    p = a * wd * (1 + .18 * math.sin(q * 13 + (a > 0) * 2)) + .35 * math.sin(q * 5)
                    B.append((p, min(self.wall(p, z), self.wall(0, z)) - off - .18 * (1 - a * a), z + .05 * (1 - a * a) - (0 if q < .55 else .22 * abs(a) ** 5 + .20 * f ** 6), q, a))
            self.B = np.array(B)
            self.D = W.Dots(260, (.62, .035, .006), .15, "dr")
            self.A = np.random.default_rng(2).random((260, 4))

    def wall(self, x, z):
        s = self.s
        return 11 + 1.6 * K.fbm(x * .22, z * .35, s, 5) + .5 * abs(math.sin(x * .9 + 2 * K.fbm(x * .2, z * .1, s + 4, 3))) + .10 * z

    def flow(self, t, k=1.):
        if not self.red:
            return
        B, A = self.B, self.A
        q, a = B[:, 3], B[:, 4]
        w = (.055 * np.sin(q * 46 - t * 9 + a * 5) + .035 * np.sin(q * 27 - t * 6 - a * 9)) * (1 - np.abs(a) ** 4)
        d = np.where(q < .55, 1., 0.)
        P = np.column_stack([B[:, 0], B[:, 1] - w * d, B[:, 2] + w * (1 - d) * .7])
        if k < 1:                                                              # what has not come yet waits at the front row
            row = int(k * (len(B) // self.N - 1))
            P[(row + 1) * self.N:] = np.tile(P[row * self.N:(row + 1) * self.N], (len(B) // self.N - row - 1, 1))
        self.F.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        self.F.data.update()
        f = (t * .9 + A[:, 0]) % 1
        an = PI + PI * A[:, 1]
        self.D.set(np.column_stack([.2 + (1.2 * A[:, 2] + 1.2 * f) * np.cos(an), self.wall(0, .1) - .55 + (.2 + f) * np.sin(an), .05 + (1.6 + 1.6 * A[:, 3]) * f * (1 - f)]), (.018 + .035 * A[:, 3]) * (1 - f) * (k > .6))


# ---------------------------------------------------------------- things
def plaster(s=1., par=None, loc=(0, 0, 0)):
    """A sticking plaster, 1.72 wide at s = 1, faces -y."""
    E = K.empty("pla", loc, par)
    E.scale = (s,) * 3
    V_ = []
    for sd in (-1, 1):
        for k in range(17):
            a = -PI / 2 + PI * k / 16
            V_.append((sd * (.62 + .24 * math.cos(a)), 0, sd * .24 * math.sin(a)))
    K.mesh("pl", V_, [tuple(range(34))], PLAST(), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
    K.prim("cube", "pl", CREAM(), E, loc=(0, -.018, 0), scale=(.26, .012, .20), size=2, bevel=.01)
    for i in range(16):
        for q in (-1, 1):
            K.prim("uv_sphere", "pl", LEATH(), E, loc=(q * (.38 + .09 * (i % 4)), -.014, -.12 + .08 * (i // 4)), scale=(.012, .006, .012), segments=10, ring_count=8)
    return E


class Ambulance:
    """A round yellow van on two skis with a red lamp and a brass horn; faces -y, 3 long. turn(t) = lamp and horn."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("amb", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        y, d = YEL(), mat("c_gl", (.02, .10, .07), .05, coat=1.)
        K.prim("cube", "am", y, E, loc=(0, .35, 1.18), scale=(.78, 1.05, .68), size=2, bevel=.26)
        K.prim("cube", "am", y, E, loc=(0, -.95, .82), scale=(.70, .50, .34), size=2, bevel=.18)
        K.prim("cube", "am", mat("c_gn", (.05, .28, .13), .4, coat=.6), E, loc=(0, .35, .92), scale=(.795, 1.02, .07), size=2, bevel=.03)
        K.prim("cube", "am", d, E, loc=(0, -.66, 1.42), rot=(-.20, 0, 0), scale=(.58, .06, .25), size=2, bevel=.04)
        for s_ in (-1, 1):
            K.prim("cube", "am", d, E, loc=(s_ * .775, -.18, 1.42), scale=(.03, .30, .22), size=2, bevel=.05)
            K.prim("cylinder", "am", REDB(), E, loc=(s_ * .79, .72, 1.38), rot=(0, PI / 2, 0), radius=.24, depth=.03, vertices=50)
            K.mesh("am", [(s_ * .815, .72 + p * .15 * 1.0, 1.38 + q * .15) for p, q in ((0, -.95), (-.95, .10), (-.70, .62), (-.30, .66), (0, .34), (.30, .66), (.70, .62), (.95, .10))], [tuple(range(8))], CREAM(), E, smooth=False)
            K.prim("cylinder", "am", AMBER(3.), E, loc=(s_ * .42, -1.45, .88), rot=(PI / 2, 0, 0), radius=.13, depth=.06, vertices=40, bevel=.02)
            K.prim("torus", "am", BRASS(), E, loc=(s_ * .42, -1.47, .88), rot=(PI / 2, 0, 0), major_radius=.14, minor_radius=.02, major_segments=40)
            K.tube("sk", [(s_ * .62, 1.7, .06), (s_ * .62, 0, .05), (s_ * .62, -1.5, .05), (s_ * .62, -1.95, .16), (s_ * .62, -2.1, .42)], .055, WOOD(), E, [.8, 1, 1, .9, .6])
            for y_ in (-.8, .9):
                K.tube("sk", [(s_ * .62, y_, .08), (s_ * .55, y_, .60)], .035, BLACK(), E)
        self.L = K.empty("aml", (0, -.15, 1.92), E)
        K.prim("cylinder", "am", BLACK(), E, loc=(0, -.15, 1.88), radius=.17, depth=.06, vertices=40)
        K.prim("uv_sphere", "am", mat("c_sr", (.62, .02, .006), .1, emit=(1, .04, .005), es=1.4, coat=1.), self.L, loc=(0, 0, .03), scale=(.13, .13, .16), segments=40, ring_count=20)
        self.p = K.light("SPOT", (0, 0, .06), 260, (1, .10, .02), .05, (0, -5, -.4), self.L, 70, .8)
        self.H = K.empty("amh", (.38, -.35, 1.90), E)
        V.lathe("am", [(.02, 0), (.03, .16), (.06, .28), (.15, .38), (.165, .385), (.13, .36), (.03, .25)], BRASS(), self.H, n=40).rotation_euler = (PI / 2, 0, 0)

    def turn(self, t, on=1.):
        self.L.rotation_euler.z = t * 7
        self.p.data.energy = 260 * on
        q = 1 + .16 * on * abs(math.sin(t * 5.2))
        self.H.scale = (q, q, 1 / q)


def tent(k=1.):
    """The operating tent: green canvas on brass poles, two round lamps, a floor of planks. Actors at y = .3 .. 1; returns tick(t, wind)."""
    K.world((.036, .046, .026), 1)
    n, m = 90, 40
    w = K.mesh("tn", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], CANV(), None)
    X, S_ = np.linspace(-4.2, 4.2, n), np.linspace(0, 1, m)
    XX, SS = np.meshgrid(X, S_, indexing="ij")
    K.prim("cube", "fl", WOOD(), None, loc=(0, .5, -.05), scale=(4.4, 4.4, .05), size=2)
    for i in range(16):
        K.prim("cube", "fl", mat("c_ln2", (.06, .028, .010), .9), None, loc=(-4 + .54 * i, .5, .001), scale=(.012, 4.4, .003), size=2)
    for x in (-3.0, -1.0, 1.0, 3.0):
        K.tube("po", [(x, 2.72, 0), (x, 2.66, 2.4), (x, 1.6, 3.35), (x, -.6, 3.5)], .032, BRASS())
    LP = []
    for x in (-1.05, 1.05):
        e = K.empty("olp", (x, .7, 2.72))
        K.tube("ol", [(0, 0, 1.), (0, 0, .1)], .014, BLACK(), e)
        V.lathe("ol", [(.03, .12), (.10, .10), (.34, -.04), (.36, -.07), (.33, -.06), (.09, .06)], mat("c_lg", (.05, .24, .11), .25, coat=1.), e, n=60)
        for i in range(6):
            K.prim("uv_sphere", "ol", AMBER(5.), e, loc=(.19 * math.cos(i * PI / 3), .19 * math.sin(i * PI / 3), -.03), radius=.045, segments=18, ring_count=12)
        LP.append(e)
        K.light("AREA", (x, .5, 2.55), 95 * k, (1, .78, .44), .5, (x * .3, .3, .9)).visible_glossy = False
    K.light("AREA", (-2.6, -3.0, 2.6), 120 * k, (1, .78, .46), 1.6, (0, .5, 1.1)).visible_glossy = False
    K.light("AREA", (2.8, -2.4, 2.2), 75 * k, (.42, 1, .68), 1.5, (0, .5, 1.1)).visible_glossy = False

    def tick(t, wind=.4):
        r = .05 * wind * np.sin(XX * 2.1 + t * 3.1 + SS * 4) + .03 * wind * np.sin(XX * 5.3 - t * 5.2 + SS * 7) + .05 * np.abs(np.sin(XX * PI / 2 + PI / 2))
        a = SS * PI / 2
        y = np.where(SS < .5, 2.85, lerp(2.85, -2.4, np.clip((SS - .5) * 2, 0, 1) ** 1.2))
        z = np.where(SS < .5, SS * 2 * 2.5, 2.5 + 1.1 * np.sin(np.clip((SS - .5) * 2, 0, 1) * PI / 2) ** .7)
        P = np.stack([XX, y - r * np.cos(a), z - r * np.sin(a)], -1)
        w.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        w.data.update()
        for i, e in enumerate(LP):
            e.rotation_euler = (.05 * wind * math.sin(t * 1.9 + i), .07 * wind * math.sin(t * 1.5 + i), 0)
    return tick


def bed(par=None, loc=(0, .45, 0), w=1.3, h=.78):
    """The operating table: brass legs on wheels, a green mattress. Returns its empty."""
    E = K.empty("bed", loc, par)
    K.prim("cube", "bd", mat("c_mt", (.06, .24, .12), .7, bump=.3, bscale=12), E, loc=(0, 0, h - .06), scale=(w, .46, .06), size=2, bevel=.04)
    for x in (-1, 1):
        for y in (-1, 1):
            K.tube("bd", [(x * (w - .1), y * .38, h - .1), (x * (w - .1), y * .38, .12)], .024, BRASS(), E)
            K.prim("torus", "bd", BLACK(), E, loc=(x * (w - .1), y * .38, .07), rot=(0, PI / 2, .3), major_radius=.055, minor_radius=.020, major_segments=30)
        K.tube("bd", [(x * (w + .02), -.4, h), (x * (w + .02), -.4, h + .16), (x * (w + .02), .4, h + .16), (x * (w + .02), .4, h)], .022, BRASS(), E)
    return E


def chunk(par, r=.4, seed=1, m=None, flat=.6, sub=4):
    """A lump of jade ice."""
    o = K.prim("ico_sphere", "chk", m or ICE(), par, subdivisions=sub, radius=r)
    for v in o.data.vertices:
        c = v.co
        k = 1 + .55 * K.fbm(c.x / r * .8 + seed, c.y / r * .8, c.z / r * .8, 3) + .10 * K.fbm(c.x / r * 3, c.y / r * 3 + seed, c.z / r * 3, 3)
        v.co = Vector((c.x * k, c.y * k, c.z * k * flat))
    return o


class Neighbour:
    """One of the seventeen: a little living thing with big eyes and slippers. kind 0..5 = ball, rod, spiral, chain, star, bean; origin at the feet, about .5 tall."""
    COL = ((.62, .33, .025), (.07, .36, .16), (.55, .10, .015), (.60, .50, .24), (.04, .30, .25), (.42, .20, .04))

    def __init__(self, i, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("nb", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        k, c = i % 6, self.COL[(i * 5 + i // 6) % 6]
        self.i = i
        m = mat("c_nb%d" % ((i * 5 + i // 6) % 6), c, .35, bump=.15, bscale=12, coat=.7, sss=.12)
        B = self.B = K.empty("nbb", (0, 0, .30), E)
        if k == 0:
            K.prim("uv_sphere", "nb", m, B, radius=.20, segments=50, ring_count=30)
            for a in np.linspace(0, 2 * PI, 12)[:-1]:
                K.tube("nb", [(.18 * math.cos(a), .02, .18 * math.sin(a)), (.27 * math.cos(a + .1), .04, .27 * math.sin(a + .1))], .010, m, B)
        elif k == 1:
            K.prim("cylinder", "nb", m, B, loc=(0, 0, .06), radius=.13, depth=.46, vertices=50, bevel=.12)
        elif k == 2:
            K.tube("nb", [(.10 * math.sin(q * 9), .03 * math.cos(q * 9), -.16 + .62 * q) for q in np.linspace(0, 1, 22)], .085, m, B, [.7, 1, 1.15, 1.2, 1.1])
        elif k == 3:
            for j in range(3):
                K.prim("uv_sphere", "nb", m, B, loc=(.03 * (-1) ** j, 0, -.10 + .19 * j), radius=.135 + .02 * (j == 2), segments=40, ring_count=24)
        elif k == 4:
            for a in np.linspace(0, 2 * PI, 6)[:-1]:
                K.tube("nb", [(0, 0, 0), (.24 * math.sin(a), 0, .24 * math.cos(a))], .085, m, B, [1.3, .55])
            K.prim("uv_sphere", "nb", m, B, scale=(.16, .11, .16), segments=40, ring_count=24)
        else:
            K.prim("uv_sphere", "nb", m, B, loc=(0, 0, .03), rot=(0, .35, 0), scale=(.17, .15, .27), segments=50, ring_count=30)
        ez, ey = (.03, .22, .30, .28, .02, .10)[k], (-.17, -.12, -.10, -.14, -.10, -.13)[k]
        self.L = []
        for s_ in (-1, 1):
            e = K.empty("nbe", (s_ * .062, ey, ez), B)
            K.prim("uv_sphere", "nb", CREAM(), e, scale=(.055, .038, .062), segments=30, ring_count=18)
            p = K.prim("uv_sphere", "nb", BLACK(), e, loc=(0, -.030, 0), scale=(.026, .014, .030), segments=24, ring_count=14)
            self.L.append((e, p))
            K.prim("uv_sphere", "nb", mat("c_sl", (.44, .03, .010), .95, bump=1., bscale=40), E, loc=(s_ * .09, -.04, .035), scale=(.065, .115, .045), segments=26, ring_count=14)
            K.tube("nb", [(s_ * .07, 0, .22), (s_ * .09, 0, .05)], .016, m, E)
        self.M = K.prim("uv_sphere", "nb", BLACK(), B, loc=(0, ey - .012, ez - .105), scale=(.034, .012, .012), segments=20, ring_count=12)

    def act(self, t, look=(0, 0), mouth=0., hop=0., puff=0.):
        i = self.i
        s = math.sin(t * (2.2 + .3 * (i % 5)) + i * 1.7)
        self.B.location.z = .30 + .012 * s + hop
        self.B.rotation_euler = (0, .07 * s, 0)
        self.B.scale = (1 + .02 * s + .30 * puff, 1 + .30 * puff, 1 - .02 * s + .18 * puff)
        c = .08 if (t * .37 + i * .29) % 1 < .035 else 1.
        for e, p in self.L:
            e.scale.z = c
            p.location = (look[0] * .022, -.030, look[1] * .024)
        self.M.scale = (.034 - .008 * mouth, .012, .012 + .035 * mouth)


class Parka:
    """A scientist on the ice: a thick parka with a fur hood, big goggles, mittens. About 1.7 tall, faces -y. walk(t) moves the legs, arm(side, target)."""

    def __init__(self, loc=(0, 0, 0), rot=0., col=(.60, .26, .01), s=1.):
        E = self.E = K.empty("pk", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m = mat("pk%.2f%.2f" % (col[0], col[1]), col, .8, bump=.5, bscale=22, col2=tuple(.75 * c for c in col), cscale=3)
        V.lathe("pk", [(0, .62), (.25, .62), (.27, .75), (.255, 1.05), (.20, 1.28), (.10, 1.36), (0, 1.37)], m, E, n=60, sy=.80)
        K.prim("torus", "pk", mat("pkb", (.10, .085, .05), .8), E, loc=(0, 0, .86), scale=(1, .80, 1), major_radius=.262, minor_radius=.016, major_segments=60)
        H = self.H = K.empty("pkh", (0, -.01, 1.40), E)
        K.prim("uv_sphere", "pk", m, H, loc=(0, .03, .13), scale=(.175, .175, .20), segments=50, ring_count=30)
        K.prim("torus", "pk", FUR(), H, loc=(0, -.095, .135), rot=(PI / 2 - .12, 0, 0), scale=(1, 1.16, 1.2), major_radius=.122, minor_radius=.040, major_segments=60)
        K.prim("uv_sphere", "pk", mat("pks", (.42, .20, .09), .5, sss=.12), H, loc=(0, -.06, .13), scale=(.105, .105, .125), segments=40, ring_count=24)
        K.prim("uv_sphere", "pk", mat("pks", (.42, .20, .09), .5), H, loc=(0, -.172, .095), scale=(.018, .022, .018), segments=20, ring_count=12)
        K.tube("pk", [(-.035, -.158, .045), (0, -.168, .036), (.035, -.158, .045)], .007, mat("pkm", (.25, .06, .03), .5), H)
        K.prim("uv_sphere", "pk", BLACK(), H, loc=(0, -.115, .165), scale=(.098, .062, .046), segments=40, ring_count=24)
        K.prim("uv_sphere", "pk", mat("pkg", (.85, .42, .04), .04, .5, coat=1.), H, loc=(0, -.128, .165), scale=(.086, .058, .036), segments=40, ring_count=24)
        t = mat("pkt", (.05, .055, .035), .85, bump=.3, bscale=40)
        self.LG = []
        for s_ in (-1, 1):
            c = K.tube("pl", [(0, 0, 0)] * 3, .085, t, E, [1.1, 1, .85])
            b = K.prim("uv_sphere", "pb", LEATH(), E, scale=(.085, .15, .08), segments=30, ring_count=18)
            self.LG.append((c, b, s_))
        self.AR = [(K.tube("pa", [(0, 0, 0)] * 3, .070, m, E, [1.1, 1, .8]), K.prim("uv_sphere", "pm", LEATH(), E, scale=(.062, .070, .062), segments=26, ring_count=16)) for _ in range(2)]
        for s_ in (-1, 1):
            self.arm(s_, (s_ * .30, -.06, .74))
        self.walk(0, 0)

    def arm(self, s, p):
        c, h = self.AR[s > 0]
        a, b = Vector((s * .20, 0, 1.22)), Vector(p)
        for q, v in zip(c.data.splines[0].bezier_points, (a, (a + b) / 2 + Vector((s * .09, .05, -.07)), b)):
            q.co = v
        h.location = b

    def walk(self, ph, k=1.):
        for c, b, s in self.LG:
            f = k * math.sin(ph + (s > 0) * PI)
            up = k * max(0, math.cos(ph + (s > 0) * PI)) * .10
            ft = Vector((s * .11, -.24 * f, .07 + up))
            for q, v in zip(c.data.splines[0].bezier_points, (Vector((s * .11, 0, .70)), Vector((s * .12, -.12 * f - .05 * k, .38 + up * .5)), ft + Vector((0, .02, .03)))):
                q.co = v
            b.location = ft + Vector((0, -.04, 0))
        self.E.location.z = getattr(self, "z0", 0.) + .02 * k * abs(math.sin(ph))


def picture(name, a, es=1., see=True):
    """A material that shines with the picture a (rows from the bottom, h x w x 4, 0..1 linear); see: its alpha channel lets the back show through."""
    h, w = a.shape[:2]
    im = bpy.data.images.new(name, w, h, alpha=True, float_buffer=True)
    im.pixels.foreach_set(np.asarray(a, np.float32).ravel())
    im.pack()
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, L_ = m.node_tree.nodes, m.node_tree.links.new
    N.clear()
    o, e, t = N.new("ShaderNodeOutputMaterial"), N.new("ShaderNodeEmission"), N.new("ShaderNodeTexImage")
    t.image, t.extension = im, "EXTEND"
    e.inputs[1].default_value = es
    L_(t.outputs[0], e.inputs[0])
    if see:
        x, c = N.new("ShaderNodeMixShader"), N.new("ShaderNodeBsdfTransparent")
        L_(t.outputs[1], x.inputs[0])
        L_(c.outputs[0], x.inputs[1])
        L_(e.outputs[0], x.inputs[2])
        L_(x.outputs[0], o.inputs[0])
    else:
        L_(e.outputs[0], o.inputs[0])
    return m


def sheet(name, nu, nv, fn, m, par=None):
    """A grid with picture coordinates: fn(u, v) -> point, u and v from 0 to 1."""
    P = [fn(i / (nu - 1), j / (nv - 1)) for j in range(nv) for i in range(nu)]
    o = K.mesh(name, P, [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)], m, par)
    uv = o.data.uv_layers.new(name="u")
    for l in o.data.loops:
        uv.data[l.index].uv = ((l.vertex_index % nu) / (nu - 1), (l.vertex_index // nu) / (nv - 1))
    return o


def aurora(n=3, y=60, es=1.2, z=16):
    """Curtains of green light over the ice. tick(t)."""
    O = []
    for k in range(n):
        q = np.linspace(0, 1, 512)
        v = np.linspace(0, 1, 64)[:, None]
        r = .5 + .5 * np.sin(q * 90 + 3 * np.sin(q * 11 + k)) * np.sin(q * 37 + k)
        al = (.25 + .75 * r) * np.sin(PI * q) ** .6 * np.clip(v * 9, 0, 1) * (1 - v) ** 1.7
        a = np.zeros((64, 512, 4))
        a[..., 0], a[..., 1], a[..., 2], a[..., 3] = .10 + .30 * (1 - v) ** 3, .85, .30 * v + .16, np.clip(al, 0, 1) * .85
        m = picture("aur%d" % k, a, es)
        o = sheet("au", 160, 2, lambda u, w: (0, 0, 0), m)
        o.visible_shadow = False
        O.append((o, k))
    u = np.linspace(0, 1, 160)

    def tick(t):
        for o, k in O:
            x = -62 + 124 * u + 6 * k
            yy = y + 9 * k + 7 * np.sin(u * 9 + k * 2 + t * .35) + 2.5 * np.sin(u * 23 - t * .6 + k)
            z0 = z + 4 * k + 3 * np.sin(u * 5 + k + t * .2)
            P = np.concatenate([np.column_stack([x, yy, z0]), np.column_stack([x + 3, yy + 2, z0 + 20 + 4 * np.sin(u * 14 + t * .5 + k)])])
            o.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
            o.data.update()
    return tick


class Village:
    """The village of the seventeen on the floor of the black sea: round houses of ice and stone with warm windows, a street of flat stones, lamps, a washing line, bubbles from the chimneys. The street runs along y. tick(t, k): k = how bright the windows are."""

    def __init__(self, n=16, street=1.9, y0=2., sky=True, k=1.):
        K.world((.020, .034, .024), 1)
        if sky:
            H_.gradient((0, 40, -2), (90, 40), [(0, (.012, .045, .03)), (.35, (.02, .12, .08)), (.6, (.015, .07, .05)), (1, (.004, .02, .014))], .9)
        K.terrain("vf", mat("c_vf", (.035, .115, .075), .9, bump=.8, bscale=5, col2=(.05, .085, .05), cscale=1.2), (50, 60), 160, lambda x, y: .06 * K.fbm(x, y, 2, 4) + .02 * max(0, abs(x) - 3) ** 1.6, None).location = (0, 22, -.03)
        st = mat("c_vs", (.13, .15, .09), .7, bump=.6, bscale=9)
        for i in range(70):
            q = random.Random(i)
            o = K.prim("uv_sphere", "vs", st, None, loc=(q.uniform(-.8, .8) * street * .5, -3 + 28 * i / 70, .0), scale=(q.uniform(.18, .30), q.uniform(.15, .25), .035), segments=20, ring_count=10)
        self.W = K.pbr("c_vw", (.45, .20, .03), .5, emit=(1, .43, .06), es=2.2)
        self.L = []
        cols = ((.10, .28, .19), (.30, .15, .05), (.16, .24, .10), (.34, .22, .07), (.06, .22, .20))
        self.CH = []
        for i in range(n):
            q = random.Random(i + 40)
            s, y = (-1) ** i, y0 + 1.35 * (i // 2) * 1.35 + q.uniform(-.2, .2)
            x = s * (street + .55 + q.uniform(0, .4))
            h, r = q.uniform(1.15, 1.9), q.uniform(.70, .92)
            E = K.empty("vh", (x, y, 0))
            E.rotation_euler.z = s * -.45
            m = mat("c_vh%d" % (i % 5), cols[i % 5], .6, bump=.7, bscale=6, coat=.2)
            V.lathe("vh", [(r * .92, -.05), (r, .3 * h), (r * .90, .75 * h), (r * .98, .78 * h), (r * .55, 1.12 * h), (.10, 1.42 * h), (0, 1.45 * h)], m, E, n=40)
            K.prim("cylinder", "vh", WOOD(), E, loc=(-.18, -r * .95, .33), rot=(PI / 2, 0, 0), scale=(1, 1.5, 1), radius=.20, depth=.12, vertices=40)
            K.prim("uv_sphere", "vh", BRASS(), E, loc=(-.06, -r * .95 - .08, .33), radius=.028, segments=16, ring_count=10)
            for zz, xx, rr in ((.52 * h, .30, .15), (.98 * h, .0, .11)):
                yy = -math.sqrt(max(.01, (r * (.97 if zz < .7 * h else .72)) ** 2 - xx * xx))
                K.prim("cylinder", "vh", self.W, E, loc=(xx, yy, zz), rot=(PI / 2, 0, 0), radius=rr, depth=.10, vertices=36)
                K.prim("torus", "vh", BRASS(), E, loc=(xx, yy - .05, zz), rot=(PI / 2, 0, 0), major_radius=rr, minor_radius=.022, major_segments=36)
                K.tube("vh", [(xx, yy - .06, zz - rr), (xx, yy - .06, zz + rr)], .012, BRASS(), E)
            K.prim("cylinder", "vh", m, E, loc=(.32 * r, .1, 1.18 * h), radius=.10, depth=.42, vertices=26)
            self.CH.append(E.location + Vector((.32 * r, .1, 1.40 * h)))
            if i % 3 == 0:
                l = K.light("POINT", (x - s * (r + .35), y - .5, .75), 34 * k, (1, .58, .20), .15)
                l.visible_glossy = False
                self.L.append(l)
        for i in range(4):
            x, y = (-1) ** i * street * .62, y0 - .6 + 3.2 * i
            K.tube("vl", [(x, y, 0), (x, y, 1.5), (x - .12 * (-1) ** i, y, 1.66), (x - .28 * (-1) ** i, y, 1.60)], .026, BRASS())
            K.prim("uv_sphere", "vl", AMBER(5.), None, loc=(x - .28 * (-1) ** i, y, 1.50), radius=.075, segments=24, ring_count=14)
            l = K.light("POINT", (x - .28 * (-1) ** i, y - .15, 1.42), 26 * k, (1, .62, .24), .1)
            l.visible_glossy = False
            self.L.append(l)
        self.E = [l.data.energy for l in self.L]
        self.B = W.Dots(130, (.70, 1, .80), .25, "vb")
        self.A = np.random.default_rng(7).random((130, 4))

    def tick(self, t, k=1.):
        self.W.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.2 * k * (1 + .06 * math.sin(t * 3))
        for l, e in zip(self.L, self.E):
            l.data.energy = e * k
        A = self.A
        f = (t * .22 + A[:, 0]) % 1
        C_ = np.array([self.CH[int(a * len(self.CH))] for a in A[:, 1]])
        C_[:, 0] += .10 * np.sin(f * 14 + A[:, 2] * 9)
        C_[:, 2] += 2.6 * f
        self.B.set(C_, (.018 + .035 * A[:, 3]) * (1 - f * .4))
