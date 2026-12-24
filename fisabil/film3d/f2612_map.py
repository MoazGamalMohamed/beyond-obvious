"""FILM 26, scene 12: why did it not stop? A bend, two walls, a wave that finds no door, a computer that does not believe, and a secret map in a safe."""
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
SOURCES = [(1, 1, "Eos"), (3, 3, "Eos"), (4, 4, "Quanta Magazine"), (6, 6, "Quanta Magazine"), (8, 8, "Quanta Magazine")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_calm)), dict(t0=w(1) - .3, f=live(s_bend)), dict(t0=w(2) - .3, f=live(s_lost)), dict(t0=w(3) - .3, f=live(s_pong)), dict(t0=w(4) - .3, f=live(s_computer)), dict(t0=w(5) - .3, f=live(s_nose)),
            dict(t0=w(6) - .3, f=live(s_guard)), dict(t0=w(7) - .3, f=live(s_secret)), dict(t0=e(7) + .1, f=live(s_safe)), dict(t0=w(8) - .3, f=live(s_hum))]


def s_calm(S, T):
    """The soup is still at last; one leaf of parsley turns slowly. My soup was quiet after one minute! Burghi with his chin on the table edge, a spoon stands upright in it."""
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1.1, 2, pipe=6, lamps=((-1.6, .9, 2.4), (1.4, .9, 2.4)))
    b = G.burghi()
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .15, .72), scale=(2.2, .42, .04), size=2, bevel=.01)
    E, L_ = G.bowl((.42, .10, .76), 1.2, None)
    C_ = G.Crumbs(L_, E, 17, 3)
    SP = K.empty("spn", (0, 0, 0), E)
    K.tube("sp", [(0, 0, 0), (0, 0, .42)], .011, O.BRASS(), SP)
    K.prim("uv_sphere", "sp", O.BRASS(), SP, loc=(0, 0, .43), scale=(.035, .012, .05), segments=24, ring_count=14)
    SP.location = (.03, .02, .06)

    def anim(t, lt, u):
        f(t, .3)
        a = .055 * math.exp(-1.1 * lt) * math.sin(4.6 * lt)
        L_.set(t, a)
        C_.set(.6 * t, a)
        SP.rotation_euler = (0, .22 + 2 * a, 0)
        k = ease(seg(u, .45, .6))
        bu(T, t, lt, b, -.28, .72, .12, z=-.04, look=(lerp(.75, .0, k), lerp(-.6, .1, k)), wide=lerp(.1, .5, k), brow=lerp(.2, -.6, k), nod=lerp(.16, 0, k), tilt=.06, arms=(1.2, 1.2 + .9 * k), blink=lt - .9)
        cam((lerp(.95, .10, u), lerp(-.95, -1.25, u), lerp(1.45, 1.25, u)), (lerp(.22, .02, u), .5, lerp(.95, 1.06, u)), 22, roll=lerp(.07, -.04, u))
        return {}
    return anim


PATH = [(-3.4, -.55), (-2.0, -.50), (-.9, -.42), (.0, -.28), (.62, .02), (.92, .50), (1.02, 1.15), (1.05, 2.2), (1.05, 3.4)]


def chan(n=400):
    P = np.array(PATH)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    s = np.linspace(0, d[-1], n)
    C_ = np.column_stack([np.interp(s, d, P[:, 0]), np.interp(s, d, P[:, 1])])
    k = np.ones(31) / 31
    Q_ = np.column_stack([np.convolve(np.pad(C_[:, i], 15, "edge"), k, "valid") for i in range(2)])
    t = np.gradient(Q_, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    return Q_, np.column_stack([-t[:, 1], t[:, 0]])


class Channel:
    """The bent fjord as a table model from above; glowing fronts of waves go from wall to wall. set(t, runs)."""

    def __init__(self, half=.36, bend=True):
        self.C, self.N = chan()
        self.h = half
        C_ = self.C

        def h(x, y):
            d = float(np.min(np.hypot(C_[:, 0] - x, C_[:, 1] - y))) - half
            if d < 0:
                return -.35
            return .62 * (1 - math.exp(-d * 5)) + .28 * K.fbm(x * 1.6, y * 1.6, 3, 5) * min(1, 3 * d) + .02 * math.sin(60 * d)
        K.terrain("ch", G.SLATE(), (8, 6), 170, lambda x, y: h(x, y + .8), None).location = (0, .8, 0)
        K.prim("cube", "ch", G.WATER(), None, loc=(0, .8, -.06), scale=(4, 3, .06), size=2)
        self.D = W.Dots(1400, (.95, .66, .16), 1.0, "n_frt")
        self.q = np.random.default_rng(3).random((1400, 3))

    def front(self, s, v, w_=.5):
        """dots of a front that stands along the channel at s (0..1), at v (-1..1) across it."""
        q = self.q
        i = np.clip(((s + (q[:, 0] - .5) * w_) * 399), 0, 399).astype(int)
        o = (v * .90 + .05 * (q[:, 1] - .5)) * self.h
        P = self.C[i] + self.N[i] * o[:, None] if np.ndim(o) else self.C[i] + self.N[i] * o
        return np.column_stack([P, .02 + .03 * q[:, 2]])


def s_bend(S, T):
    """Because it has a bend. So the wave does not find the way out. The fjord model from above: a golden front runs along, hits the wall in the bend, and is thrown back and across, back and across."""
    A.air("fjord26", 1.0, (0, .4, 0))
    M_ = Channel()
    b = G.burghi()
    b.scale = (.55,) * 3
    K.light("SUN", (-6, -8, 7), 1.6, (1, .80, .48), .05, (0, 0, 0))

    def anim(t, lt, u):
        # along the channel first, then back and across
        k = u * 2.6
        s = .18 + .42 * (1 - abs(1 - (k % 2)))
        v = math.sin(5.2 * lt) * min(1, k * 1.4)
        M_.D.set(M_.front(s, v, .20), .008 + .010 * M_.q[:, 1])
        bu(T, t, lt, b, 1.75, -.25, -.9, z=.55, look=(-.6, -.7), wide=.4, brow=.2, tilt=.04 * math.sin(3 * t), arms=(1.3, 1.3), blink=lt - 1.2)
        cam((lerp(-1.4, .15, u), lerp(-2.9, -2.4, u), lerp(1.9, 2.9, u)), (lerp(-.4, .25, u), lerp(.0, .35, u), 0), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


class Lost:
    """A wave that has lost its way: a green roll with a curl of foam, two eyes, a small suitcase. set(t, look, ...)."""

    def __init__(self, s=1.):
        E = self.E = K.empty("lws", (0, 0, 0))
        E.scale = (s,) * 3
        self.n, self.m = 70, 40
        self.o = K.mesh("lw", [(0, 0, 0)] * (70 * 40), [(j * 70 + i, j * 70 + i + 1, (j + 1) * 70 + i + 1, (j + 1) * 70 + i) for j in range(39) for i in range(69)], K.pbr("n_wal10", (.018, .34, .235), .06, coat=1., sss=.25, bump=.35, bscale=3, col2=(.07, .52, .36), cscale=1.2), E)
        self.o.modifiers.new("s", "SOLIDIFY").thickness = .03
        self.F = W.Dots(420, (.80, .90, .70), .28, "n_foa", E)
        self.q = np.random.default_rng(6).random((420, 4))
        self.ey = G.Z5.eyes(E, .085, .125, -.34, .62)
        self.M = K.prim("uv_sphere", "lw", G.INK(), E, loc=(0, -.40, .40), scale=(.05, .02, .035), segments=20, ring_count=12)
        c = O.case(.30, (.46, .20, .05))
        c.parent, c.location = E, (.62, -.22, 0)
        self.c = c

    def prof(self, u, v, t):
        w = 1 - np.abs(u) ** 3 * .8
        a = v * 2.6
        y = -.20 * np.sin(a) * w - .30 * np.clip(v - .55, 0, 1) ** 1.3 * 2.2 * w + .34 * (1 - v)
        z = .98 * np.sin(np.minimum(a, 1.9) * .82) * w - .28 * np.clip(a - 1.9, 0, 1) * w
        return y, z + .02 * np.sin(6 * u + 5 * t) * v

    def set(self, t, look=(0, 0), blink=9., wide=0., brow=0., lean=0., mouth=1.):
        u, v = np.meshgrid(np.linspace(-1, 1, self.n), np.linspace(0, 1, self.m))
        y, z = self.prof(u, v, t)
        x = .62 * u + lean * z
        A.put(self.o, np.stack([x, y, z], -1).reshape(-1, 3))
        q = self.q
        y, z = self.prof(2 * q[:, 0] - 1, .93 + .07 * q[:, 1], t)
        self.F.set(np.column_stack([.62 * (2 * q[:, 0] - 1) + lean * z, y - .06 * q[:, 2], z + .07 * (q[:, 3] - .4)]), .012 + .035 * q[:, 2] ** 2)
        G.Z5.look(self.ey, look[0], look[1], .085, blink, wide)
        self.M.scale.z = .015 + .03 * mouth


def s_lost(S, T):
    """A lost wave! Right... left... right... A corridor of cliffs with no door: the little green wave with the suitcase runs to the right wall, bump, to the left wall, bump, and reads the map upside down."""
    A.air("fjord26", .95, (0, .9, .6))
    K.prim("cube", "gr", G.WATER(), None, loc=(0, 4, -.05), scale=(12, 9, .05), size=2)
    for s in (-1, 1):
        o = K.terrain("wl", G.SLATE(), (14, 7), 90, lambda x, y: .45 * K.fbm(x * .7 + 5 * s, y * .7, 3, 5), None)
        o.rotation_euler, o.location = (PI / 2, 0, -s * PI / 2 * .93), (s * 1.95, 3, 1.5)
    K.light("SUN", (-2, -8, 7), 1.5, (1, .80, .48), .05, (0, 0, 0))
    L_ = Lost(.95)
    kl = K.light("AREA", (0, -1.0, 1.6), 38, (1, .84, .55), 1.0, (0, .8, .6))

    def anim(t, lt, u):
        f = 3.0 * u + .25
        a = math.sin(PI * f)
        v = math.cos(PI * f)
        hit = math.exp(-((abs(a) - 1) / .03) ** 2)
        L_.E.location = (1.05 * a, .85, .05 * abs(math.sin(11 * lt)) * (1 - hit))
        L_.E.rotation_euler = (0, .10 * v, .6 * v)
        kl.location.x = .8 * a
        L_.E.scale = (.95 * (1 - .22 * hit), .95, .95 * (1 + .12 * hit))
        L_.set(t, (.8 * v, .1), 9, .6, 0, .18 * v, .4 + hit)
        cam((lerp(-.35, .30, u), lerp(-2.2, -1.75, u), lerp(1.15, .95, u)), (.35 * a, .9, .62), 20, roll=.05 * v)
        return {}
    return anim


def giant(col, rot, loc, s=1.):
    """A mountain with a face, an arm and a bat."""
    E = K.empty("gnt", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    V_, n, m = [], 60, 30
    for j in range(m):
        f = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .78 * (1 - f) ** .75 * (1 + .10 * math.sin(5 * a + 3 * f) + .06 * math.sin(9 * a + 5 * f)) + .02
            V_.append((r * math.cos(a), r * .8 * math.sin(a), 1.75 * f))
    Fc = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    K.mesh("gn", V_, Fc[: 20 * n], K.pbr("n_gn%.2f" % col[0], col, .9, bump=1.4, bscale=5), E)
    K.mesh("gn", [(x * 1.04, y * 1.04, z + .01) for x, y, z in V_], Fc[19 * n:], G.SNOW(), E)
    ey = G.Z5.eyes(E, .095, .14, -.42, 1.02)
    MO = K.prim("uv_sphere", "gn", G.INK(), E, loc=(0, -.535, .76), scale=(.07, .02, .03), segments=20, ring_count=12)
    AR = K.empty("gar", (.42, -.30, .72), E)
    K.tube("gn", [(0, 0, 0), (.12, -.22, .02), (.10, -.42, .10)], .07, K.pbr("n_gn%.2f" % col[0], col, .9, bump=1.4, bscale=5), AR)
    K.prim("cylinder", "gn", G.RUST(), AR, loc=(.10, -.50, .34), rot=(PI / 2 - .1, 0, 0), radius=.18, depth=.03, vertices=50, bevel=.008)
    K.tube("gn", [(.10, -.46, .06), (.10, -.50, .20)], .028, O.WOOD(0), AR)
    return E, ey, MO, AR


def s_pong(S, T):
    """Thousands of times between two walls. Two mountains play table tennis with a green drop over the fjord; tock, tick, tock, tick, always faster; both already sweat."""
    A.air("fjord26", 1.05, (0, 1.0, .9))
    K.prim("cube", "gr", G.WATER(), None, loc=(0, 6, -.05), scale=(16, 14, .05), size=2)
    K.light("SUN", (-3, -8, 7), 1.6, (1, .80, .48), .05, (0, 0, 0))
    q = random.Random(3)
    for i in range(16):
        K.prim("cone", "bg", G.SLATE(), None, loc=(-9 + 1.2 * i, 9 + q.uniform(-1, 1), .9), radius1=q.uniform(1.0, 1.7), radius2=.05, depth=q.uniform(2, 3.6), vertices=9)
    G1, e1, m1, a1 = giant((.42, .235, .085), 1.02, (-1.55, 1.0, -.1))
    G2, e2, m2, a2 = giant((.24, .22, .13), -1.02, (1.55, 1.0, -.1))
    a2.location.x = -.42
    BL = K.prim("ico_sphere", "bl", K.pbr("n_drp", (.05, .42, .30), .05, coat=1., sss=.2), None, subdivisions=4, radius=.075)
    TR = W.Dots(140, (.35, .85, .62), .4, "n_trl")
    X0 = .78

    def pos(p):
        i, f = int(p), p % 1
        s = -1 if i % 2 == 0 else 1
        return np.array((s * X0 * (1 - 2 * f), .42, .98 + 1.5 * f * (1 - f))), f, s

    def anim(t, lt, u):
        ph = lambda x: 1.1 * x + 1.0 * x * x * .55
        p, f, s = pos(ph(lt))
        BL.location = p
        P = np.array([pos(max(0, ph(lt - .004 * i)))[0] for i in range(140)])
        TR.set(P, np.linspace(.045, .002, 140))
        for E, ey, mo, ar, sd in ((G1, e1, m1, a1, -1), (G2, e2, m2, a2, 1)):
            h = f if s == sd else 1 - f                       # 0 at the moment of his stroke
            ar.rotation_euler = (.15, 0, -sd * lerp(.55, -.35, math.exp(-(h / .16) ** 2)))
            x = p[0]
            G.Z5.look(ey, .75 * (x - E.location.x) / 2.3 * (1 if sd < 0 else 1) * .6, .1 + .3 * f * (1 - f), .095, (t + sd) % 2.3, .3)
            mo.scale.z = .02 + .05 * math.exp(-(h / .15) ** 2)
            E.scale = (1, 1, 1 + .03 * math.sin(6 * t + sd))
        cam((lerp(-.9, .6, u), lerp(-2.6, -2.2, u), lerp(1.45, 1.20, u)), (0, .9, .95), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def lab(k=1.05, tgt=(0, .8, 1.)):
    f = G.flat((.045, .12, .085), 2, 2.6, 24, k, 6, tgt=tgt, pipe=6, lamps=((-1.6, .9, 2.8), (1.6, .9, 2.8)))
    K.prim("cube", "tb", O.WOOD(1), None, loc=(.25, 1.1, .50), scale=(1.5, .55, .05), size=2, bevel=.012)
    for x in (-1.1, 1.6):
        K.prim("cube", "tb", O.WOOD(1), None, loc=(x, 1.1, .24), scale=(.05, .5, .24), size=2)
    return f


LINE = np.linspace(0, 1, 100)


def s_computer(S, T):
    """But the computer did not believe it! The stout old computer with the green screen shakes itself; its line stays as flat as a board; its eyes half shut, it turns up its nose."""
    f = lab()
    C_ = G.Computer((.45, 1.0, .55), 1.05)
    z = G.ziad()

    def anim(t, lt, u):
        f(t, .3)
        s = math.sin(7 * lt) * seg(u, .45, .5) * (1 - seg(u, .8, .88))
        C_.E.rotation_euler = (0, .02 * s, .16 * s)
        C_.set(t, .02 * np.sin(40 * LINE + 9 * t), (-.5 + .3 * s, .1), (lt - .6) % 1.7, -.45)
        z.location, z.rotation_euler = (-.72, .85, 0), (0, 0, .55)
        zi(T, t, z, (.18, -.42, 1.12, -.2, .8), None, 1, yaw=.25, pitch=.06, brows=.6, blink=lt - .8)
        cam((lerp(-.85, .25, u), lerp(-1.65, -1.30, u), lerp(1.55, 1.30, u)), (lerp(-.10, .15, u), .9, 1.15), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_nose(S, T):
    """A computer as stubborn as the soup! Nose to nose: he frowns, it frowns; he leans right, it leans right."""
    f = lab()
    C_ = G.Computer((.42, 1.0, .55), 1.05, -.75)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .3)
        s = math.sin(2.4 * lt)
        C_.E.rotation_euler = (0, .10 * math.sin(2.4 * lt - .5), -.75)
        C_.set(t, .02 * np.sin(40 * LINE + 9 * t), (-.1, .0), 9, -.4)
        bu(T, t, lt, b, -.42, .52, .85, z=.22, look=(.35, .0), wide=-.35, brow=.9, tilt=.12 * s, arms=(.9, .9), blink=lt - 1.9)
        cam((lerp(-.55, .15, u), lerp(-1.25, -1.05, u), lerp(1.10, 1.32, u)), (.0, .75, 1.22), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_guard(S, T):
    """It lacked an exact map of the bottom, and that lies with the Danish army. A green steel safe, in front of it a guard with a moustache and a cap, stiff as a candle; only his eyes follow a fly."""
    f = G.flat((.115, .125, .055), 0, 2.6, 24, 1.05, 7, pipe=4, lamps=((-.2, .7, 2.9),))
    G.safe((.55, 1.35, 0), 1.35)
    F = G.folk(1, (-.62, .95, 0), .15, 1.06)
    m = mat("n_arm", (.085, .115, .045), .85, bump=.5, bscale=50)
    F.cl.node_tree.nodes["Principled BSDF"]
    for o in O.under(F.R):
        if o.type == "MESH" and o.material_slots and o.material_slots[0].material.name[:2] in ("fc", "fp"):
            o.data = o.data.copy()
            o.data.materials[0] = m
    K.prim("cylinder", "cp", m, F.H, loc=(0, .02, .50), radius=.235, depth=.13, vertices=60, bevel=.02)
    K.prim("cylinder", "cp", O.BRASS(), F.H, loc=(0, .02, .445), radius=.238, depth=.025, vertices=60)
    K.prim("uv_sphere", "cp", G.INK(), F.H, loc=(0, -.16, .43), scale=(.19, .13, .016), segments=40, ring_count=16)
    for s in (-1, 1):
        K.tube("cp", [(0, -.262, .125), (s * .07, -.275, .135), (s * .14, -.25, .11), (s * .17, -.23, .15)], .024, K.pbr("n_mst", (.36, .15, .035), .8, bump=1., bscale=30), F.H, [1.2, 1.2, .8, .2])
    FY = K.prim("uv_sphere", "fly", G.INK(), None, radius=.014, segments=14, ring_count=8)

    def anim(t, lt, u):
        f(t, .3)
        a = 2.3 * lt
        p = Vector((-.62 + .42 * math.sin(a), .42, 1.55 + .20 * math.sin(2.3 * a)))
        FY.location = p + Vector((.01 * math.sin(60 * t), 0, .012 * math.sin(47 * t)))
        F.pose(t, (.9 * math.sin(a), .6 * math.sin(2.3 * a)), .4, .2, 0, -.06, 0, -.03, 0, (lt - .7) % 2.1, None, None)
        cam((lerp(.95, -.35, u), lerp(-1.85, -1.35, u), lerp(1.15, 1.40, u)), (lerp(.15, -.25, u), 1.0, lerp(.95, 1.20, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_secret(S, T):
    """A secret map! I have waited for this moment all my life! Burghi in a coat with a turned up collar, dark glasses over the cap, tiptoes along the wall in the cone of a torch, flat on the wall, roll, on."""
    f = G.flat((.115, .125, .055), 0, 2.6, 24, .40, 7, pipe=6, lamps=())
    b = G.burghi()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    c = mat("n_coat", (.36, .22, .085), .85, bump=.5, bscale=60)
    V.lathe("co", [(.40, -.22), (.36, .0), (.30, .25), (.20, .44), (.19, .47), (.29, .25), (.35, .0), (.39, -.22)], c, B, n=70)
    for s in (-1, 1):
        K.mesh("co", [(s * .03, -.24, .40), (s * .30, -.10, .46), (s * .34, -.05, .66), (s * .10, -.26, .60)], [(0, 1, 2, 3)], c, B, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        K.prim("cylinder", "gl", G.INK(), H, loc=(s * .115, -.375, .27), rot=(PI / 2, 0, 0), radius=.098, depth=.02, vertices=50, bevel=.006)
    K.tube("gl", [(-.02, -.375, .29), (.02, -.375, .29)], .010, G.INK(), H)
    K.light("AREA", (.4, -1.6, 1.9), 26, (1, .82, .5), 1.6, (0, 1.3, 1))
    SPT = K.light("SPOT", (-1.6, -1.6, 2.1), 520, (1, .84, .52), .03, (0, 1, 1), angle=26, blend=.15)

    def anim(t, lt, u):
        f(t, .3)
        st = u * 5
        i, g_ = int(st), st % 1
        x = lerp(-1.15, .85, (i + ease(min(1, g_ * 1.6))) / 5)
        s = -1 if i % 2 else 1
        bu(T, t, lt, b, x, 1.45, .35 * s, z=.05 + .10 * math.sin(PI * min(1, g_ * 1.6)), look=(0, 0), wide=0, brow=.6, yaw=.4 * s, tilt=.05 * s, arms=(2.3, 2.3) if i % 2 else (1.2, 1.5), blink=9)
        SPT.rotation_euler = (Vector((x + .10 * math.sin(5 * t), 1.5, .95)) - SPT.location).to_track_quat("-Z", "Y").to_euler()
        cam((x * .8 + lerp(-.45, .30, u), lerp(-.95, -.70, u), lerp(1.05, 1.25, u)), (x * .9, 1.5, 1.05), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_safe(S, T):
    """Click, click, clack: the heavy door swings open, honey light pours out, and the ivory map with its rings rises from the inside and unrolls."""
    f = G.flat((.115, .125, .055), 0, 2.6, 24, .75, 7, pipe=4, lamps=((-1.6, .7, 2.9),))
    sf = G.safe((0, 1.15, 0), 1.45)
    C_ = G.chart((0, 1.2, .8), 1.0)
    L_ = K.light("POINT", (0, 1.6, .85), 0, (1, .68, .26), .1)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .3)
        k = ease(seg(u, .32, .62))
        sf(k, 2.2 * ease(seg(u, .0, .10)) - 3.1 * ease(seg(u, .13, .22)) + 1.7 * ease(seg(u, .24, .31)))
        L_.data.energy = 60 * k
        m = ease(seg(u, .55, .95))
        C_.location = (.05 * math.sin(2 * t), lerp(1.55, .35, m), lerp(.80, 1.28, m))
        C_.rotation_euler = (lerp(PI / 2, 1.15, m), .08 * math.sin(2.3 * t) * m, 0)
        C_.scale = (lerp(.55, 1.05, m), lerp(.55, 1.05, m), 1)
        bu(T, t, lt, b, 1.05, .75, -.60, z=.05, look=(-.6, .1 + .3 * m), wide=.7, brow=.6, tilt=.05, arms=(1.6, 1.6 + .6 * m), blink=lt - .8)
        cam((lerp(-.35, .30, u), lerp(-1.55, -1.75, u), lerp(1.15, 1.35, u)), (lerp(.10, .22, u), 1.0, lerp(.85, 1.10, u)), 20, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_hum(S, T):
    """They gave it the map, and it began to hum: almost the same tune! The map slides into the slot, all lamps blink, the flat line lifts itself, waves, swings; its eyes grow as round as plates."""
    f = lab()
    C_ = G.Computer((.05, 1.0, .55), 1.15)
    MP = G.chart((0, 0, 0), .52)
    z, b = G.ziad(), G.burghi()

    def anim(t, lt, u):
        f(t, .3 + 1.5 * seg(u, .4, .6))
        i = ease(seg(u, .05, .30))
        MP.location, MP.rotation_euler = (.05, lerp(.12, .72, i), .72), (0, 0, 0)
        MP.scale = (.52, .52 * (1 - .9 * seg(u, .15, .30)), .52)
        MP.hide_render = u > .30
        for o in O.under(MP):
            o.hide_render = u > .30
        k = ease(seg(u, .42, .66))
        C_.set(t, k * .78 * np.sin(2 * PI * 4 * LINE - 3.2 * t) + (1 - k) * .05 * np.sin(90 * LINE + 30 * t) * (u > .28), (0, lerp(-.4, .1, k)), (lt - .8) % 2.5 if u < .4 else 9, lerp(-.3, .8, k))
        C_.E.rotation_euler = (0, .05 * k * math.sin(3.2 * t), 0)
        z.location, z.rotation_euler = (-1.02, .85, 0), (0, 0, .55)
        zi(T, t, z, None, None, 1, yaw=.30, pitch=.05, brows=.4 + .3 * k, blink=lt - 1.0)
        bu(T, t, lt, b, .98, .62, -.55, z=.05 + .05 * k * abs(math.sin(3.2 * t)), look=(-.7, .1), wide=.3 + .5 * k, brow=.4, tilt=.08 * k * math.sin(3.2 * t), arms=(1.5 + k, 1.3), blink=lt - 1.6)
        cam((lerp(.65, -.25, u), lerp(-1.75, -1.35, u), lerp(1.55, 1.30, u)), (.0, .9, lerp(1.08, 1.18, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim
