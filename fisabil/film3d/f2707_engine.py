"""FILM 27, scene 7: the engine room. Inside the bird: hills of butter, two pistons that never rest, and one small lamp of eleven watts."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
PI = math.pi
SOURCES = [(1, 1, "PLOS Biology"), (3, 3, "Live Science"), (5, 5, "PLOS Biology"), (7, 7, "PLOS Biology")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hatch)), dict(t0=w(0) - .3, f=live(s_room)), dict(t0=g(0, .50), f=live(s_butter)), dict(t0=w(1) - .3, f=live(s_burn)), dict(t0=g(1, .48), f=live(s_flame)), dict(t0=w(2) - .3, f=live(s_rest)),
            dict(t0=w(3) - .3, f=live(s_eagle)), dict(t0=g(3, .62), f=live(s_beat)), dict(t0=w(4) - .3, f=live(s_city)), dict(t0=w(5) - .3, f=live(s_one)), dict(t0=e(5) + .15, f=live(s_glow)), dict(t0=w(6) - .3, f=live(s_cross)),
            dict(t0=w(7) - .3, f=live(s_muscle)), dict(t0=w(8) - .3, f=live(s_eats))]


class Engine:
    """The inside of the bird: a vault of ribs, a quilted rust wall, hills of butter, two pistons as thick as trees, a round stove. set(t, w, fire, fat, thin)."""

    def __init__(self, k=1., butter=1., seed=1, tgt=(0, 1, 1.1), hatch=None, dark=False):
        P.air("nite27", .25 if dark else .6 * k, tgt)
        n, m = 70, 40
        x = np.linspace(-1, 1, n)
        V_, F_ = [], []
        for j in range(m):
            y = -3.4 + 7.6 * j / (m - 1)
            R0 = 3.1 * math.sqrt(max(.03, 1 - ((y - .2) / 4.6) ** 2))
            for i in range(n):
                a = PI * (-.10 + 1.20 * i / (n - 1))
                q = .10 * abs(math.sin(6 * a)) * abs(math.sin(2.6 * y))
                V_.append(((R0 - .0 - q) * math.cos(a), y, .55 + (R0 - q) * .92 * math.sin(a)))
        F_ = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]
        K.mesh("ewl", V_, F_, K.pbr("g_ewl", (.30, .075, .022), .55, bump=.5, bscale=14, coat=.3, sss=.1, col2=(.42, .125, .035), cscale=2), None)
        e = K.prim("ico_sphere", "ewl", K.pbr("g_ewl2", (.26, .065, .02), .6, bump=.5, bscale=8), None, loc=(0, 4.1, 1.0), scale=(2.1, .5, 2.4), subdivisions=5)
        K.prim("cube", "efl", mat("g_efl", (.055, .035, .018), .45, coat=.4, bump=.5, bscale=9), None, loc=(0, .5, -.05), scale=(3.2, 4.2, .05), size=2)
        for i in range(9):
            y = -2.6 + .78 * i
            R0 = 3.0 * math.sqrt(max(.03, 1 - ((y - .2) / 4.6) ** 2))
            K.tube("rib", [((R0) * math.cos(a), y, .55 + R0 * .92 * math.sin(a)) for a in np.linspace(-.12, PI + .12, 25)], .085, mat("g_rib", (.74, .60, .36), .5, coat=.4, bump=.2, bscale=14), None, [.7, 1, 1.1, 1, .7])
        K.tube("rib", [(0, y, .55 + 3.0 * .92 * math.sqrt(max(.03, 1 - ((y - .2) / 4.6) ** 2)) - .02) for y in np.linspace(-2.8, 3.4, 21)], .16, mat("g_rib", (.74, .60, .36), .5, coat=.4), None)
        q = random.Random(seed)
        self.bt = []
        for s in (-1, 1):
            for i in range(26):
                y = q.uniform(-.6, 3.2)
                r = q.uniform(.24, .46)
                x_ = s * (2.55 - q.uniform(.0, 1.0) * (1 - .15 * y))
                z = max(.10, (abs(x_) - 1.55) * 1.1 + q.uniform(-.1, .35))
                o = K.prim("cube", "btr", P.BUTT(), None, loc=(x_, y, z), rot=(q.uniform(-.2, .2), q.uniform(-.2, .2), q.uniform(-.8, .8)), scale=(r, r * .72, r * .52), size=2, bevel=.06)
                self.bt.append((o, r, z, q.random()))
        self.PI_ = []
        for s in (-1, 1):
            e = K.empty("pis", (s * 1.12, 2.15, 0))
            mm = K.pbr("g_mus", (.44, .085, .030), .38, coat=.6, bump=.45, bscale=20, sss=.15, col2=(.30, .05, .02), cscale=7)
            L_ = K.empty("pil", (0, 0, .0), e)
            b = V.lathe("mu", [(.10, 0), (.20, .12), (.33, .40), (.36, .62), (.30, .88), (.18, 1.08), (.12, 1.18), (0, 1.18)], mm, L_, n=70, wave=.03, k=14)
            K.prim("torus", "mu", O.BRASS(), e, loc=(0, 0, .10), major_radius=.25, minor_radius=.055, major_segments=60)
            r_ = K.prim("cylinder", "mu", O.STEEL() if hasattr(O, "STEEL") else O.GOLD(), e, loc=(0, 0, 1.75), radius=.065, depth=1.5, vertices=30)
            c = K.prim("torus", "mu", O.BRASS(), e, loc=(0, 0, 1.22), major_radius=.14, minor_radius=.05, major_segments=50)
            self.PI_.append((s, L_, b, r_, c))
        E = self.E = K.empty("stv", (0, 2.35, 0))
        V.lathe("sv", [(0, .16), (.42, .16), (.50, .24), (.54, .55), (.50, .88), (.36, 1.02), (.16, 1.08), (0, 1.09)], K.pbr("g_stv", (.045, .040, .025), .35, coat=.6, bump=.2, bscale=20), E, n=80)
        for z, r in ((.24, .505), (.88, .505)):
            K.prim("torus", "sv", O.BRASS(), E, loc=(0, 0, z), major_radius=r, minor_radius=.022, major_segments=80)
        K.tube("sv", [(0, 0, 1.05), (0, 0, 1.7), (0, .3, 2.2), (0, 1.0, 2.7)], .10, P.COP(), E)
        for a in range(4):
            K.prim("uv_sphere", "sv", O.BRASS(), E, loc=(.36 * math.cos(.8 + a * PI / 2), .36 * math.sin(.8 + a * PI / 2), .08), scale=(.07, .07, .09), segments=20, ring_count=12)
        K.prim("torus", "sv", O.BRASS(), E, loc=(0, -.505, .58), rot=(PI / 2, 0, 0), major_radius=.235, minor_radius=.030, major_segments=60)
        self.fm = K.pbr("g_fir", (1, .40, .04), .5, emit=(1, .34, .02), es=1.6)
        K.prim("cylinder", "sv", self.fm, E, loc=(0, -.475, .58), rot=(PI / 2, 0, 0), radius=.225, depth=.05, vertices=60)
        for i in range(4):
            K.prim("cube", "sv", G.INK(), E, loc=(-.135 + .09 * i, -.512, .58), scale=(.011, .008, .20), size=2)
        self.lf = K.light("POINT", (0, 1.62, .62), 0, (1, .50, .12), .12)
        self.top = [K.light("AREA", (-1.6, -1.8, 2.5), 0 if dark else 95 * k, (1, .80, .48), 1.3, tgt), K.light("AREA", (1.9, -.6, 2.3), 0 if dark else 55 * k, (.62, 1, .76), 1.1, tgt)]
        for l in self.top:
            l.visible_glossy = False
        self.k = k

    def set(self, t, w_=5.6, fire=1., fat=1., thin=1.):
        for s, L_, b, r_, c in self.PI_:
            q = math.sin(w_ * t)
            f = 1 + .22 * q
            L_.scale = (thin / math.sqrt(f), thin / math.sqrt(f), f)
            c.location.z = 1.22 * f
            r_.location.z = 1.22 * f + .74
        fl = fire * (1 + .15 * math.sin(17 * t) + .1 * math.sin(29 * t + 1))
        self.fm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5 * fl
        self.lf.data.energy = 55 * fl
        for o, r, z, q in self.bt:
            k = max(0, min(1, (fat * 1.3 - q * .3)))
            o.scale = (r * k + .0001, r * .72 * k + .0001, r * .52 * k + .0001)
            o.location.z = z * k


def s_hatch(S, T):
    """A hatch opens in the ceiling, a shaft of honey light; down a brass pole slides Burghi, past ribs like the beams of a ship; to the left and right something huge breathes: flap, flap, flap."""
    E = Engine(.75, seed=1)
    K.tube("pol", [(0, .55, 0), (0, .55, 3.4)], .032, O.BRASS(), None)
    P.sun((0, .55, 3.35), .34, 2.2)
    l = K.light("SPOT", (0, .55, 3.0), 520, (1, .80, .44), .10, (0, .55, 0), angle=44)
    b = P.burghi()

    def anim(t, lt, u):
        E.set(t)
        k = ease(seg(u, .10, .78))
        bu(T, t, lt, b, .0, .72, .5 * math.sin(3 * lt), z=lerp(2.6, .02, k), look=(.4 * math.sin(4 * lt), -.5), wide=1, brow=.2, tilt=.12 * math.sin(5 * lt), arms=(2.9, 2.9), blink=9)
        cam((lerp(-1.4, .5, u), lerp(-2.6, -2.2, u), lerp(.7, 1.35, u)), (0, 1.2, lerp(1.95, 1.15, u)), 18, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_room(S, T):
    """I am in the engine room! He turns round, arms wide; behind him the stove glows, the pistons rise and fall."""
    E = Engine(1., seed=2)
    b = P.burghi()

    def anim(t, lt, u):
        E.set(t)
        bu(T, t, lt, b, lerp(-.25, .05, u), .75, lerp(1.0, -.25, ease(u)), z=.03 + .04 * abs(math.sin(5 * lt)), look=(.3, .4), wide=1, brow=.7, tilt=.08 * math.sin(5 * lt), arms=(2.3, 2.3), blink=lt - .9)
        cam((lerp(1.5, -.3, u), lerp(-1.9, -1.6, u), lerp(.75, 1.25, u)), (.0, 1.2, 1.08), 19, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_butter(S, T):
    """Everything here is made of butter! He has sunk into a yellow hill to the belly; both claws full, a lump on his cap; it runs down his visor."""
    E = Engine(1., seed=3)
    b = P.burghi()
    q = random.Random(3)
    for i in range(22):
        a = q.uniform(0, 6.28)
        r = q.uniform(.30, .95)
        s = q.uniform(.16, .28)
        K.prim("cube", "bt", P.BUTT(), None, loc=(r * math.cos(a), .72 + .65 * r * math.sin(a), .10 + .42 * (1 - r) + q.uniform(-.03, .05)), rot=(q.uniform(-.25, .25), q.uniform(-.25, .25), q.uniform(0, 3)), scale=(s, s * .72, s * .5), size=2, bevel=.045)
    hd = bpy.data.objects["b_head"]
    K.prim("cube", "bt", P.BUTT(), hd, loc=(.06, .0, .60), rot=(.1, -.15, .4), scale=(.15, .11, .075), size=2, bevel=.035)
    dr = [K.tube("bt", [(x, -.24 - .02 * i, .50 - .02 * i), (x + .01, -.31, .40), (x, -.325, .30 - l)], .030, P.BUTT(), hd, [.8, .8, 1.3]) for i, (x, l) in enumerate(((-.13, .02), (.02, -.05), (.17, .05)))]
    L_ = [K.prim("cube", "bt", P.BUTT(), None, scale=(.13, .09, .07), size=2, bevel=.03) for _ in range(2)]

    def anim(t, lt, u):
        E.set(t)
        bu(T, t, lt, b, .0, .80, .10 * math.sin(2 * lt), z=.05, look=(.3 * math.sin(3 * lt), .2), wide=.8, brow=.8, tilt=.09 * math.sin(4 * lt), arms=(1.9 + .15 * math.sin(6 * lt), 1.9 - .15 * math.sin(6 * lt)), blink=lt - .8)
        bpy.context.view_layer.update()
        for o, s in zip(L_, (-1, 1)):
            o.location, o.rotation_euler = O.claw(s) + Vector((0, -.03, .07)), (.1, .2 * s, .5 * s)
        cam((lerp(-1.0, .30, u), lerp(-1.15, -.85, u), lerp(1.40, 1.22, u)), (.0, .85, 1.05), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_burn(S, T):
    """This is his fat. He burns it bit by bit. Ziad at the stove, sleeves up, with a long wooden peel; on it one thin slice of butter; he pushes it into the mouth of the fire."""
    E = Engine(1., seed=4)
    E.E.location = (.55, 1.95, 0)
    E.lf.location = (.55, 1.25, .62)
    z = P.ziad((-.62, 1.05, 0), .75)
    PE = K.empty("pel", (0, 0, 0))
    K.tube("pl", [(0, 0, 0), (0, 1.05, 0)], .018, O.WOOD(0), PE)
    K.prim("cube", "pl", O.WOOD(0), PE, loc=(0, 1.17, 0), scale=(.11, .13, .010), size=2, bevel=.008)
    sl = K.prim("cube", "pl", P.BUTT(), PE, loc=(0, 1.17, .028), scale=(.085, .085, .018), size=2, bevel=.012)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .55))
        E.set(t, fire=1 + .9 * math.exp(-((u - .66) / .10) ** 2))
        tip = Vector((.45, 1.42, .60))
        h = Vector((-.34, .78, 1.02)).lerp(Vector((-.10, .92, .86)), k)
        d = (tip - h).normalized()
        o = h - d * .30
        PE.location = o
        PE.rotation_euler = d.to_track_quat("Y", "Z").to_euler()
        PE.scale = (1, 1, 1)
        sl.hide_render = u > .60
        zi(T, t, z, A.grip(z, h + d * .22, -.6, .9), A.grip(z, h - d * .12, -.6, .9), 1, yaw=.12 + .35 * (1 - k), pitch=.18, brows=.4, lean=.10 * k, blink=lt - .8)
        cam((lerp(1.0, -.25, u), lerp(-1.35, -1.15, u), lerp(1.05, 1.35, u)), (.05, 1.25, 1.02), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_flame(S, T):
    """Little by little: close in the fire: a cube of butter on a brass grid becomes smaller, golden drops, a dancing flame grows out of it."""
    P.air("nite27", .4, (0, 1, .5))
    K.prim("cube", "bck", K.pbr("g_blk", (.05, .028, .014), .8, bump=1., bscale=6), None, loc=(0, 2.2, .8), scale=(4, .1, 2), size=2)
    for i in range(15):
        K.prim("cylinder", "grd", O.BRASS(), None, loc=(-1.05 + .15 * i, 1.0, .40), rot=(PI / 2, 0, 0), radius=.022, depth=1.6, vertices=16)
    for y in (.3, 1.7):
        K.prim("cylinder", "grd", O.BRASS(), None, loc=(0, y, .385), rot=(0, PI / 2, 0), radius=.030, depth=2.6, vertices=16)
    bt = K.prim("cube", "cb", P.BUTT(), None, loc=(0, 1.0, .62), scale=(.24, .20, .20), size=2, bevel=.05)
    V.lathe("pud", [(0, .02), (.32, .015), (.40, .0), (0, -.01)], P.BUTT(), None, n=60).location = (0, 1.0, .425)
    n = 900
    D1, D2 = W.Dots(n, (1, .40, .02), .55, "fl1"), W.Dots(n, (1, .16, .004), .45, "fl2")
    q = np.random.default_rng(1).random((2 * n, 4))
    DR = W.Dots(40, (.95, .62, .13), .15, "drp")
    l = K.light("POINT", (0, .8, 1.1), 40, (1, .55, .16), .15)
    K.light("AREA", (-1., -1., 1.5), 24, (1, .8, .5), .8, (0, 1, .6))

    def anim(t, lt, u):
        s = lerp(1, .35, u)
        bt.scale = (.24 * s, .20 * s, .20 * s)
        bt.location.z = .425 + .20 * s
        g = (q[:, 0] + 1.25 * lt * (.7 + .6 * q[:, 1])) % 1
        a = 2 * PI * q[:, 2]
        r = (.24 * s + .05) * np.sqrt(q[:, 3]) * (1 - g ** 1.5) + .01
        hgt = lerp(.55, 1.0, u)
        X_ = r * np.cos(a) * 1.3 + .10 * g * np.sin(5 * g - 9 * t + 3 * q[:, 3])
        P_ = np.column_stack([X_, 1.0 + r * np.sin(a), .45 + .38 * s * (1 - q[:, 3]) + hgt * g])
        R_ = .030 * (1 - g) ** .8 * (.5 + q[:, 1])
        D1.set(P_[:n], R_[:n] * (g[:n] < .7))
        D2.set(P_[n:], R_[n:])
        d = (q[:40, 0] + .8 * lt) % 1
        DR.set(np.column_stack([-.3 + .6 * q[:40, 1], .8 + .3 * q[:40, 2], .38 - .7 * d * d]), .012 * (d > .02))
        l.data.energy = 40 * (1 + .2 * math.sin(19 * t))
        cam((lerp(-.75, .40, u), lerp(-.45, -.25, u), lerp(.60, .88, u)), (0, 1.0, lerp(.75, .82, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_rest(S, T):
    """And when does the wing have a rest? Burghi has laid his neck pillow and a blanket round a piston; it goes on, throws him up and down like a mattress."""
    E = Engine(1., seed=5)
    b = P.burghi()
    s, L_, mb, r_, c = E.PI_[1]
    L_.parent.location = (.35, 1.45, 0)
    K.prim("torus", "bk", P.SAFF(), c, loc=(0, 0, .06), major_radius=.21, minor_radius=.075, major_segments=50)

    def anim(t, lt, u):
        E.set(t)
        f = 1 + .22 * math.sin(5.6 * t)
        z = 1.22 * f
        bu(T, t, lt, b, .0, 1.08, .25, z=z - .95, look=(.3, -.2), wide=.6, brow=-.4, tilt=-.10 + .08 * math.sin(5.6 * t + .8), nod=.08 * math.sin(5.6 * t), arms=(1.6, 2.1), blink=lt - 1.0)
        cam((lerp(-1.4, .25, u), lerp(-1.6, -1.3, u), lerp(1.0, 1.45, u)), (.08, 1.3, 1.22), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


class Eagle:
    """A broad dark eagle that only lies on the air. set(t)."""

    def __init__(self, s=1., loc=(0, 0, 0)):
        E = self.E = K.empty("egl", loc)
        E.scale = (s,) * 3
        m, d = K.pbr("g_eg", (.13, .070, .030), .8, bump=.8, bscale=30, col2=(.20, .11, .045), cscale=8), P.FM["edge"]()
        K.prim("ico_sphere", "eg", m, E, scale=(.13, .36, .12), subdivisions=5)
        K.prim("ico_sphere", "eg", P.FM["buff"](), E, loc=(0, -.40, .05), scale=(.085, .115, .085), subdivisions=5)
        K.tube("eg", [(0, -.48, .06), (0, -.57, .055), (0, -.60, .015)], .032, K.pbr("g_egb", (.90, .50, .06), .3, coat=.6), E, [1.2, .9, .3])
        self.eyes = P.Z5.eyes(E, .032, .050, -.475, .085)
        for q in (-1, 1):
            K.prim("cube", "eg", m, E, loc=(q * .050, -.50, .125), rot=(0, q * .45, 0), scale=(.045, .03, .010), size=2, bevel=.006)
        Pp, D_, N_, L_, w_, C2 = [], [], [], [], [], []
        for q in (-1, 1):
            for r, (n, y0, l) in enumerate(((17, .02, .40), (15, -.06, .24))):
                for i in range(n):
                    u = (i + .6) / n
                    x = .08 + 1.25 * u
                    a = 1.35 * max(0, u - .55) / .45 if r == 0 else .3 * u
                    Pp.append((q * x, -.16 - .06 * math.sin(PI * u) + y0, .04 + .10 * u + .008 * r))
                    D_.append((q * math.sin(a), math.cos(a), .10 * u * (r == 0)))
                    N_.append((-q * .08, 0, 1))
                    L_.append(l * (1 + .25 * u if r == 0 else 1))
                    w_.append(.055)
        for i in range(9):
            a = -.5 + i / 8
            Pp.append((.05 * a, .28, 0)); D_.append((math.sin(a), math.cos(a), 0)); N_.append((0, 0, 1)); L_.append(.34); w_.append(.05)
        D_ = np.array(D_) / np.linalg.norm(D_, axis=1)[:, None]
        N_ = np.array(N_) / np.linalg.norm(N_, axis=1)[:, None]
        K.mesh("eg", P.leaves(np.array(Pp) + N_ * .004, D_, N_, np.array(L_) * .95, np.array(w_) * .86), P.lfaces(len(Pp)), m, E)
        K.mesh("eg", P.leaves(Pp, D_, N_, L_, w_), P.lfaces(len(Pp)), d, E)
        for q in (-1, 1):
            K.tube("eg", [(q * .05, -.12, .03), (q * .5, -.24, .075), (q * 1.0, -.20, .12), (q * 1.32, -.12, .14)], .055, m, E, [1.4, 1, .7, .4])


def s_eagle(S, T):
    """Almost never. He does not glide like the eagles: a great eagle hangs in the air, its wings stiff, on its back a deck chair and a tea cup... and B6 flutters past below, beat after beat."""
    P.air("noon27", 1.1, (0, 4, 1.5))
    P.sun((-10, 120, 22), 5.)
    cl = P.Clouds(14, 23, x=(4, 26), y=(6, 80), z=(-6, 5), s=(1.2, 3.))
    EA = Eagle(1.75, (0, 3.4, 1.9))
    c = P.cup((0, 0, .13), .9, EA.E)
    K.tube("um", [(.02, .12, .10), (.02, .12, .62)], .010, O.WOOD(1), EA.E)
    V.lathe("um", [(.34, .50), (.20, .60), (.0, .66), (.0, .65), (.20, .59)], P.SAFF(), EA.E, n=8).location = (.02, .12, 0)
    B = P.Bird(1.35, "fly")
    P.key(.9, (0, 3, 1.5))

    def anim(t, lt, u):
        cl.set(t, 1.5)
        EA.E.rotation_euler = (.03 * math.sin(.8 * t), .10 * math.sin(.7 * t), -.35 + .3 * u)
        EA.E.location.z = 2.05 + .08 * math.sin(.9 * t)
        P.Z5.look(EA.eyes, .2, -.2, .032, .09 if u < .55 else 9, 0)
        B.E.location = (lerp(2.6, -1.9, u), lerp(2.6, 2.2, u), .75 + .12 * math.sin(4 * t))
        B.E.rotation_euler = (0, 0, -PI / 2 + .25)
        B.set(t, 13., 1.05, wide=.4, brow=-.5, look=(0, 0))
        cam((lerp(-1.0, .7, u), lerp(-1.8, -1.5, u), lerp(.6, 1.2, u)), (0, 3., lerp(1.55, 1.42, u)), 19, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_beat(S, T):
    """He beats, and beats. Right above the bird: two long wings, up, down, up, down, every feather bends; far below the sea flies past."""
    P.air("noon27", 1.05, (0, 1.5, .5))
    sea = P.Sea(-6.5)
    B = P.Bird(2.6, "fly", loc=(0, 1.9, .55))
    P.key(.9, (0, 1.8, .8))

    def anim(t, lt, u):
        sea.set(t, 8.)
        B.set(t, 11., 1.15, wide=.2, brow=-.7, blink=9)
        cam((lerp(-1.1, .7, u), lerp(-1.0, -.7, u), lerp(1.9, 2.35, u)), (0, 1.9, lerp(.65, .55, u)), 19, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_city(S, T):
    """He must need the electricity of a whole city! Burghi in the dark over a small town full of windows, a cable as thick as his arm on his shoulder, looks for the socket."""
    P.air("nite27", 1.1, (0, 2, .8))
    st = O.stars(400, 200, up=True)
    q = random.Random(7)
    A1, A2, L1 = [], [], []
    for i in range(24):
        for j in range(9):
            x, y = -5.2 + .44 * i + q.uniform(-.05, .05), 1.9 + .60 * j
            h = q.uniform(.15, .55) + .25 * (q.random() < .2) + .05 * j
            (A1 if q.random() < .5 else A2).append((x, y, h / 2, .15, .18, h / 2))
            for k in range(int(h / .12)):
                for s in (-1, 1):
                    if q.random() < .55:
                        L1.append((x + s * .07, y - .183, .07 + .12 * k, .028, .004, .032))
    P.Y.boxes("tw", A1, mat("g_tw1", (.10, .075, .035), .85), None, 0, 1, .01)
    P.Y.boxes("tw", A2, mat("g_tw2", (.040, .10, .070), .85), None, 0, 2, .01)
    lm = K.pbr("g_twl", (1, .60, .18), .5, emit=(1, .50, .10), es=1.8)
    P.Y.boxes("tw", L1, lm, None, 0, 3, 0)
    K.prim("cube", "gr", mat("g_twg", (.040, .050, .025), .9, bump=.5, bscale=5), None, loc=(0, 10, -.05), scale=(20, 14, .05), size=2)
    b = P.burghi()
    E = K.empty("plg", (0, 0, 0))
    K.prim("cylinder", "pg", G.INK(), E, rot=(PI / 2, 0, 0), radius=.13, depth=.20, vertices=50, bevel=.03)
    for s in (-1, 1):
        K.prim("cylinder", "pg", O.BRASS(), E, loc=(s * .055, -.18, 0), rot=(PI / 2, 0, 0), radius=.022, depth=.18, vertices=24, bevel=.006)
    TU = [K.prim("uv_sphere", "cb", G.INK(), None, radius=.050, segments=18, ring_count=12) for _ in range(46)]
    P.key(.55, (0, .9, 1.))

    def anim(t, lt, u):
        st(t)
        lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.8 if math.sin(9 * lt) > -.75 else .4
        bu(T, t, lt, b, -.05, .95, .15 * math.sin(2 * lt), z=.02, look=(.5 * math.sin(3 * lt), .1), wide=.8, brow=.3, tilt=.08 * math.sin(3 * lt), arms=(1.9, 2.0), blink=lt - .9)
        bpy.context.view_layer.update()
        p = O.claw(1) + Vector((.02, -.06, .04))
        E.location, E.rotation_euler = p, (0, .2 * math.sin(3 * lt), .35)
        for i, o in enumerate(TU):
            k = i / 45
            o.location = (p.x + .10 * k + 1.4 * k ** 2, p.y + .14 + 1.5 * k, lerp(p.z, .06, min(1, k * 2.2) ** .8) + .22 * math.sin(PI * min(1, k * 3)) * (k < .34))
        cam((lerp(-1.0, .45, u), lerp(-1.35, -1.1, u), lerp(1.55, 1.25, u)), (.05, 1.3, .92), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_one(S, T):
    """No: one small lamp. Eleven watts. The engine room is pitch black; one single bulb on a cord swings, and in front of it the 11 in brass."""
    E = Engine(1., seed=6, dark=True)
    L_, f = P.lampbulb((0, 1.0, 1.62), 1.3)
    L_.rotation_euler.x = PI
    K.tube("crd", [(0, 1.0, 1.75), (0, 1.0, 3.4)], .010, G.INK(), None)
    num = V.digits("11 W", K.pbr("g_num", (1, .46, .05), .35, .0, emit=(1, .40, .03), es=.45, coat=.5), .52, .05, .010, None, (0, .55, .42))

    def anim(t, lt, u):
        E.set(t, 5.6, .10)
        k = 1. if u > .16 else 0
        f(k * (1 - .5 * math.exp(-30 * max(0, u - .16)) * math.cos(120 * u)))
        a = .10 * math.sin(2.1 * lt)
        L_.location, L_.rotation_euler = (1.7 * math.sin(a), 1.0, 3.35 - 1.73 * math.cos(a)), (PI, -a, 0)
        cam((lerp(-.85, .40, u), lerp(-1.35, -.95, u), lerp(.95, 1.25, u)), (0, 1.0, lerp(1.10, 1.05, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_glow(S, T):
    """Click: and in this one small light the whole engine shines: butter like gold, ribs like a cathedral, pistons that beat."""
    E = Engine(.6, seed=1)
    L_, f = P.lampbulb((0, 1.05, 1.35), 1.0)
    L_.rotation_euler.x = PI
    K.tube("crd", [(0, 1.05, 1.45), (0, 1.05, 3.4)], .010, G.INK(), None)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .35))
        E.set(t, 5.6, .25 + .75 * k)
        f(1.2 + 1.8 * k)
        for l, e in zip(E.top, (75, 42)):
            l.data.energy = e * k
        cam((lerp(.55, -.35, u), lerp(-.9, -2.7, ease(u)), lerp(1.35, 1.15, u)), (0, 1.6, lerp(1.32, 1.35, u)), 18, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_cross(S, T):
    """The bulb of our kitchen... crosses the sea?! At night a light bulb with two small feathered wings beats bravely over the dark ocean, its glow runs along on the waves."""
    P.air("nite27", 1.2, (0, 2, 1.2))
    st = O.stars(600, 260, up=True)
    sea = P.Sea(-.7)
    L_, f = P.lampbulb((0, 0, 0), 1.5)
    f(1)
    W2 = []
    for s in (-1, 1):
        e = K.empty("bw", (s * .06, 0, .02), L_)
        n = 8
        u_ = np.arange(n) / (n - 1)
        a = .25 + 1.1 * u_
        Pp = np.column_stack([s * (.02 + .22 * u_), .0 * u_, .03 + .04 * np.sin(PI * u_)])
        D_ = np.column_stack([s * np.sin(a), .55 * np.cos(a), -.75 * np.cos(a)])
        D_ /= np.linalg.norm(D_, axis=1)[:, None]
        N_ = np.tile(np.array((0., -.8, .6)), (n, 1))
        N_ -= D_ * np.sum(N_ * D_, 1)[:, None]
        N_ /= np.linalg.norm(N_, axis=1)[:, None]
        K.mesh("bw", P.leaves(Pp - N_ * -.004, D_, N_, .20 + .10 * u_, .042), P.lfaces(n), P.FM["mid"](), e)
        K.mesh("bw", P.leaves(Pp, D_, N_, .215 + .10 * u_, .048), P.lfaces(n), P.FM["edge"](), e)
        W2.append((e, s))
    K.light("AREA", (-1.4, -.8, 2.8), 30, (.8, 1, .75), 1., (0, 2, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        sea.set(t, 5., .10)
        w = math.sin(15 * t)
        for e, s in W2:
            e.rotation_euler.y = -s * (.75 * w + .1)
        L_.location = (lerp(-.35, .15, u), 2.0, 1.0 + .06 * math.sin(15 * t - .8) + .08 * math.sin(2 * t))
        L_.rotation_euler = (.25, .10 * math.sin(2 * t), 0)
        cam((lerp(1.0, -.45, u), lerp(-.35, .15, u), lerp(.55, 1.05, u)), (0, 2.2, lerp(1.10, 1.12, u)), 21, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_muscle(S, T):
    """And when the fat runs low, he burns his muscles. The hills of butter are gone but for crumbs; Ziad with a lantern; the two pistons grow thinner and thinner while they work."""
    E = Engine(.8, seed=7)
    z = P.ziad((-.10, 1.15, 0), .10)
    LN = K.empty("ltn", (0, 0, 0))
    K.prim("cylinder", "ln", O.BRASS(), LN, loc=(0, 0, 0), radius=.07, depth=.03, vertices=40)
    K.prim("cylinder", "ln", K.pbr("g_lnt", (1, .7, .3), .2, emit=(1, .52, .10), es=1.6), LN, loc=(0, 0, .09), radius=.045, depth=.14, vertices=30)
    V.lathe("ln", [(.075, .16), (.05, .20), (.02, .22), (0, .22)], O.BRASS(), LN, n=40)
    K.prim("torus", "ln", O.BRASS(), LN, loc=(0, 0, .27), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.007)
    l = K.light("POINT", (0, -.12, .10), 22, (1, .62, .22), .05, None, LN)

    def anim(t, lt, u):
        E.set(t, 5.6, .55 + .1 * math.sin(3 * t), fat=lerp(.42, .22, u), thin=lerp(1., .52, ease(seg(u, .25, .9))))
        h = Vector((-.42, .72, 1.28))
        zi(T, t, z, None, A.grip(z, h, -.2, .9), 1, yaw=lerp(-.45, .45, ease(seg(u, .35, .7))), pitch=.05, brows=-.5, blink=lt - .9)
        LN.location, LN.rotation_euler = h + Vector((0, -.05, -.30)), (0, .10 * math.sin(2.4 * t), 0)
        cam((lerp(1.2, -.35, u), lerp(-2.1, -1.7, u), lerp(.95, 1.30, u)), (0, 1.4, 1.12), 19, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_eats(S, T):
    """He eats his engine... while he flies! The stove has got two eyes and teeth of brass and chews on the end of a piston rod; Burghi pulls at the other end with both arms."""
    E = Engine(1., seed=8, butter=.3)
    E.E.location = (.62, 1.75, 0)
    E.lf.location = (.45, 1.05, .62)
    ey = P.Z5.eyes(E.E, .12, .16, -.44, .90)
    rd = K.prim("cylinder", "rod", K.pbr("g_mus", (.44, .085, .030), .38, coat=.6, bump=.45, bscale=20), None, radius=.075, depth=1.3, vertices=30, bevel=.02)
    K.prim("torus", "rod", O.BRASS(), rd, loc=(0, 0, -.55), major_radius=.085, minor_radius=.030, major_segments=40)
    b = P.burghi()

    def anim(t, lt, u):
        s = math.sin(7 * lt)
        E.set(t, 5.6, 1 + .3 * s, fat=.2, thin=.7)
        P.Z5.look(ey, -.5, -.3, .12, (lt - .8) % 1.9, .3 * s)
        q = Vector((.52 - .03 * s, 1.18, .60))
        p = Vector((-.42 + .06 * s, .72, .72))
        d = (q - p).normalized()
        L_ = lerp(1.15, .88, u)
        rd.scale.z = L_ / 1.3
        rd.location = q - d * L_ / 2
        rd.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        e = q - d * L_
        bu(T, t, lt, b, e.x - .22, e.y + .20, .75, z=.02, look=(.7, -.1), wide=1, brow=-1, tilt=-.14 + .08 * s, arms=(1.75, 1.75), blink=lt - 1.1)
        cam((lerp(-.95, .35, u), lerp(-1.6, -1.35, u), lerp(1.3, 1.1, u)), (.02, 1.1, .92), 20, roll=lerp(.06, -.05, u) + .012 * s)
        return {}
    return anim
