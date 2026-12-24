"""FILM 26, scene 14: he has hummed for years. Four old drawers sing the same tune, mountains sleep on pillows of ice, and Burghi looks for his name in the paper."""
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
SOURCES = [(1, 1, "Eos"), (3, 3, "Eos")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_file)), dict(t0=w(0) - .3, f=live(s_soupcourt)), dict(t0=w(1) - .3, f=live(s_drawers)), dict(t0=w(2) - .3, f=live(s_years)), dict(t0=w(3) - .3, f=live(s_pillows)), dict(t0=w(4) - .3, f=live(s_when)),
            dict(t0=w(5) - .3, f=live(s_listen)), dict(t0=w(6) - .3, f=live(s_choir)), dict(t0=w(7) - .3, f=live(s_windows)), dict(t0=w(8) - .3, f=live(s_name))]


def s_file(S, T):
    """A thick file falls shut, dust; a brown finger lifts it again, and honey light falls out of the slit on Burghi's face."""
    f = G.flat((.105, .125, .042), 1, 2.6, 24, .8, 4, pipe=5, lamps=((-1.6, .9, 2.7),))
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .55, .72), scale=(1.5, .55, .05), size=2, bevel=.012)
    m = mat("n_fil", (.40, .22, .065), .85, bump=.5, bscale=30)
    B = K.empty("fil", (.10, .50, .77))
    K.prim("cube", "fi", m, B, loc=(0, 0, .012), scale=(.42, .30, .010), size=2, bevel=.004)
    q = random.Random(2)
    for i in range(16):
        K.prim("cube", "fi", G.PAPR(), B, loc=(q.uniform(-.012, .012), q.uniform(-.01, .01), .030 + .013 * i), rot=(0, 0, q.uniform(-.04, .04)), scale=(.39, .275, .005), size=2)
    LD = K.empty("lid", (-.42, 0, .245), B)
    K.prim("cube", "fi", m, LD, loc=(.42, 0, 0), scale=(.42, .30, .010), size=2, bevel=.004)
    e = G.sign(LD, "peak")
    e.location, e.rotation_euler, e.scale = (.42, -.02, .014), (-PI / 2, 0, 0), (1.3,) * 3
    LT = K.light("POINT", (.0, 0, .30), 0, (1, .68, .26), .08, None, B)
    DU = W.Dots(700, (.62, .46, .25), .1, "n_dst")
    d = np.random.default_rng(4).random((700, 4))
    z, b = G.ziad(), G.burghi()

    def anim(t, lt, u):
        f(t, .3)
        k = 1 - ease(seg(u, .05, .16)) ** 2
        o = ease(seg(u, .55, .90))
        LD.rotation_euler.y = -(1.7 * k + .75 * o)
        LT.data.energy = 14 * o
        g_ = seg(u, .155, .8)
        a = 2 * PI * d[:, 0]
        r = .36 + 1.0 * d[:, 1] * (1 - math.exp(-3 * g_))
        DU.set(np.column_stack([.1 + r * np.cos(a), .5 + .7 * r * np.sin(a), .80 + .35 * d[:, 2] * g_]), (.003 + .006 * d[:, 3]) * (g_ > 0) * (1 - g_) + 1e-5)
        bu(T, t, lt, b, -.62, 1.35, .35, z=.02, look=(.5, -.6), wide=.5 * o, brow=.5, tilt=.04, arms=(1.2, 1.6), blink=lt - .4)
        z.location, z.rotation_euler = (.95, 1.12, 0), (0, 0, -.45)
        zi(T, t, z, None, A.grip(z, Vector((lerp(.62, .50, o), .42, lerp(1.02, 1.18, o))), .1, .8), 1, yaw=-.25, pitch=.25, brows=.5, blink=lt - 1.2)
        cam((lerp(-.75, .20, u), lerp(-1.75, -1.45, u), lerp(1.85, 1.50, u)), (.08, .8, lerp(.95, 1.08, u)), 20, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_soupcourt(S, T):
    """The case is closed! We complain to the soup, then sleep. The soup bowl sits in a tiny dock, wears cuffs of brass; Burghi as a judge with a wig of paper rolls hits with a wooden spoon."""
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1.05, 3, pipe=5, lamps=((-1.6, .9, 2.7), (1.6, .9, 2.7)))
    K.prim("cube", "ds", O.WOOD(1), None, loc=(-.55, 1.10, .45), scale=(.62, .32, .45), size=2, bevel=.02)
    K.prim("cube", "ds", O.WOOD(0), None, loc=(-.55, 1.08, .92), scale=(.70, .38, .03), size=2, bevel=.01)
    for i in range(3):
        K.prim("cube", "ds", O.WOOD(2), None, loc=(-.95 + .40 * i, .77, .45), scale=(.15, .012, .32), size=2, bevel=.008)
    # the dock
    D = K.empty("dck", (.72, .55, 0))
    K.prim("cylinder", "dk", O.WOOD(1), D, loc=(0, 0, .28), radius=.42, depth=.56, vertices=60, bevel=.02)
    for i in range(14):
        a = 2 * PI * i / 14
        K.tube("dk", [(.38 * math.cos(a), .38 * math.sin(a), .55), (.38 * math.cos(a), .38 * math.sin(a), .72)], .014, O.BRASS(), D)
    K.prim("torus", "dk", O.BRASS(), D, loc=(0, 0, .73), major_radius=.38, minor_radius=.018, major_segments=80)
    E, L_ = G.bowl((.72, .55, .66), 1.05)
    C_ = G.Crumbs(L_, E, 15, 4)
    ey = G.Z5.eyes(E, .042, .062, -.275, .15)
    for s in (-1, 1):
        K.prim("torus", "cf", O.BRASS(), E, loc=(s * .32, 0, .12), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.012, major_segments=40)
    K.tube("cf", [(-.32, -.06, .08), (-.18, -.27, .0), (0, -.32, -.03), (.18, -.27, .0), (.32, -.06, .08)], .009, O.BRASS(), E)
    b = G.burghi(False)
    H = bpy.data.objects["b_head"]
    q = random.Random(1)
    for j in range(5):
        for i in range(9):
            a = lerp(-2.0, 2.0, i / 8)
            e = .30 + .30 * j
            r = .37
            K.prim("cylinder", "wg", G.PAPR(), H, loc=(r * math.sin(a) * math.cos(e), .02 + r * math.cos(a) * math.cos(e) * .95, .23 + r * math.sin(e) * .85), rot=(PI / 2, 0, -a), radius=.062, depth=.09, vertices=26)
    SP = K.empty("gvl", (0, 0, 0))
    K.tube("gv", [(0, 0, 0), (0, 0, .42)], .016, O.WOOD(0), SP)
    K.prim("uv_sphere", "gv", O.WOOD(0), SP, loc=(0, 0, .46), scale=(.07, .03, .09), segments=30, ring_count=18)

    def anim(t, lt, u):
        f(t, .3)
        h = 0
        for c in (.10, .20, .30):
            h = max(h, math.exp(-((u - c) / .022) ** 2))
        k = seg(u, .55, .75)
        s = .5 + .5 * math.sin(9 * t)
        L_.set(t, .02 * math.sin(7 * t) + .03 * h)
        C_.set(t, .02 * math.sin(7 * t))
        E.location.x = .72 + .006 * math.sin(37 * t) * (1 - k)
        G.Z5.look(ey, -.7, .5, .042, (lt - 1.0) % 2.0, .4)
        bu(T, t, lt, b, -.55, 1.55, .50, z=.32, look=(lerp(.7, .1, k), -.1), wide=lerp(.3, -.45, k), brow=lerp(1, .2, k), tilt=lerp(.02, .12, k), arms=(1.3, lerp(2.5, 1.5, h) - .6 * k), blink=lt - 1.9)
        bpy.context.view_layer.update()
        SP.location = O.claw(1)
        SP.rotation_euler = (lerp(.4, 1.6, h), .3, 0)
        cam((lerp(.95, .15, u), lerp(-2.05, -1.75, u), lerp(1.35, 1.50, u)), (lerp(.15, -.02, u), .9, 1.02), 19, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_drawers(S, T):
    """Not yet. In the old recordings they found the same tune four times. A high wall of small drawers; one springs open and hums, honey light, a paper strip with the same comb rises like a snake; a second, a third, a fourth."""
    A.air("night26", 1., (0, 1, 1.4))
    q = random.Random(3)
    O.parquet(-3, 3, 10)
    cw, ch = .62, .42
    P4 = [(1, 4), (5, 2), (3, 6), (7, 5)]
    m = [O.WOOD(k) for k in range(3)]
    DR = {}
    for i in range(-3, 13):
        for j in range(11):
            x, z = (i - 4) * cw, .24 + ch * j
            if (i, j) in P4:
                K.prim("cube", "dw", O.DARK(), None, loc=(x, 1.98, z), scale=(cw / 2 - .02, .30, ch / 2 - .02), size=2).hide_render = True
                e = K.empty("drw", (x, 1.62, z))
                K.prim("cube", "dw", m[1], e, scale=(cw / 2 - .022, .02, ch / 2 - .022), size=2, bevel=.01)
                for s in (-1, 1):
                    K.prim("cube", "dw", m[2], e, loc=(s * (cw / 2 - .045), .24, -.03), scale=(.012, .24, ch / 2 - .06), size=2)
                K.prim("cube", "dw", m[2], e, loc=(0, .24, -ch / 2 + .04), scale=(cw / 2 - .04, .24, .010), size=2)
                L_ = K.light("POINT", (0, .20, .10), 0, (1, .68, .26), .06, None, e)
                sp = K.empty("spr", (0, .18, 0), e)
                n = 70
                PS = K.mesh("sp", [(0, 0, 0)] * (2 * n), [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n - 1)], G.PAPR(), sp)
                IK = K.mesh("sp", [(0, 0, 0)] * (2 * n), [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n - 1)], G.INK(), sp)
                DR[(i, j)] = (e, L_, PS, IK, n)
                K.prim("uv_sphere", "dw", O.BRASS(), e, loc=(0, -.035, -.06), radius=.028, segments=20, ring_count=12)
                K.prim("cube", "dw", G.PAPR(), e, loc=(0, -.022, .06), scale=(.12, .004, .05), size=2)
            else:
                K.prim("cube", "dw", m[q.randrange(3)], None, loc=(x, 1.64, z), scale=(cw / 2 - .022, .02, ch / 2 - .022), size=2, bevel=.01)
                K.prim("uv_sphere", "dw", O.BRASS(), None, loc=(x, 1.605, z - .06), radius=.028, segments=16, ring_count=10)
                K.prim("cube", "dw", G.PAPR(), None, loc=(x, 1.617, z + .06), scale=(.12, .004, .05), size=2)
    K.prim("cube", "dw", m[2], None, loc=(0, 1.66, 2.6), scale=(5.4, .012, 2.6), size=2)
    LA = O.ladder((-.35, 1.10, 0), 4.2, .10)
    z = G.ziad()
    O.lamp((-.2, .6, 3.6), 1., 90)
    O.key(1.1, (0, 1.4, 1.6))

    def anim(t, lt, u):
        for c, (ij, (e, L_, PS, IK, n)) in enumerate(DR.items()):
            k = ease(seg(u, .40 + .12 * c, .47 + .12 * c))
            e.location.y = 1.62 - .42 * k + .008 * k * math.sin(31 * t + c)
            L_.data.energy = 12 * k
            r = ease(seg(u, .43 + .12 * c, .60 + .12 * c)) + 1e-4
            s = np.linspace(0, 1, n)
            zz = .62 * r * s
            yy = -.20 * r * s ** 2 + .05 * np.sin(5 * s - 4 * t + c) * s
            for o, w_, dy, wob in ((PS, .11, 0, 0), (IK, .007, -.006, 1)):
                x0 = wob * .065 * np.sin(2 * PI * 5 * s)
                A.put(o, np.stack([np.column_stack([x0 - w_, x0 + w_]).ravel(), np.repeat(yy + dy, 2), np.repeat(zz, 2)], -1))
        z.location, z.rotation_euler = (1.35, .62, 0), (0, 0, PI - .45)
        zi(T, t, z, None, (-.30, .40, 1.50, .1, .8), 1, yaw=.35, pitch=-.25, brows=.6, blink=lt - 1.0)
        cam((lerp(1.0, -.5, u), lerp(-2.2, -2.7, u), lerp(1.25, 1.75, u)), (lerp(.25, -.05, u), 1.5, lerp(1.35, 1.85, u)), lerp(20, 18, u), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_years(S, T):
    """He hummed for years! And nobody noticed. Three scholars sit with their backs to the window over their papers; behind them, on tiptoe, the green wave with the suitcase walks past, whistling; leaves of the calendar fall."""
    import f2612_map as f12
    f = G.flat((.105, .125, .042), 0, 3.0, 24, 1.05, 5, pipe=0, lamps=((-1.6, .9, 2.8), (1.6, .9, 2.8)), window=(1.7, 1.75))
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .62, .70), scale=(1.55, .34, .04), size=2, bevel=.012)
    F = [G.folk(k, (x, 1.05, .10), r, .92) for k, x, r in ((0, -.98, .1), (1, .0, 0), (2, .98, -.1))]
    q = random.Random(6)
    for i in range(12):
        O.sheet((q.uniform(-1.3, 1.3), q.uniform(.40, .75), .742 + .002 * i), .24, .32, q.uniform(-.4, .4), seed=i)
    L_ = f12.Lost(.66)
    K.prim("cube", "rl", O.WOOD(1), None, loc=(0, 2.50, 1.44), scale=(5, .24, .03), size=2, bevel=.01)
    CA = K.empty("cal", (-1.0, 2.86, 2.55))
    K.prim("cube", "ca", G.PAPR(), CA, scale=(.17, .03, .21), size=2, bevel=.006)
    K.prim("cube", "ca", G.RUST(), CA, loc=(0, -.005, .19), scale=(.175, .035, .045), size=2, bevel=.006)
    LV = [(O.sheet((0, 0, 0), .30, .34, 0, seed=30 + i), q.uniform(-.4, .4), q.uniform(0, 6), i) for i in range(12)]
    kl = K.light("AREA", (0, 1.4, 2.4), 24, (1, .84, .55), .8, (0, 2.4, 1.7))

    def anim(t, lt, u):
        f(t, .3)
        x = lerp(-1.9, 1.9, u)
        kl.location.x = x
        L_.E.location = (x, 2.42, 1.48 + .06 * abs(math.sin(7 * lt)))
        L_.E.rotation_euler = (0, .06 * math.sin(7 * lt), .55 * math.cos(2 * lt) + .2)
        L_.set(t, (.5 * math.sin(3 * lt), .1), (lt - 1) % 2, .3, 0, .15, .5 + .5 * math.sin(8 * t))
        for i, g_ in enumerate(F):
            g_.pose(t, (.1 * math.sin(t + i), -.7), .0, -.1, 0, .22 + .05 * math.sin(1.7 * t + 2 * i), .05 * math.sin(t + i), .05, 0, (lt + .7 * i) % 2.4, None, None)
        for o, dx, p, i in LV:
            g_ = seg(u, .05 + .065 * i, .30 + .065 * i)
            o.location = (-1.0 + dx * g_ + .12 * math.sin(6 * g_ + p) * g_, 2.80 - .75 * g_, 2.53 - 2.3 * g_ ** 1.4)
            o.rotation_euler = (PI / 2 - 1.4 * g_, 1.2 * math.sin(5 * g_ + p) * g_, .8 * g_)
        cam((lerp(-.70, .60, u), lerp(-1.95, -1.70, u), lerp(1.75, 1.60, u)), (lerp(-.15, .15, u), 1.4, 1.34), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


class Sleeper:
    """A mountain that sleeps with its cheek on a pillow of ice."""

    def __init__(self, loc, s, k, side=1):
        import f2612_map as f12
        E = self.E = K.empty("slp", loc)
        E.scale = (s,) * 3
        M_, self.ey, self.mo, ar = f12.giant(((.42, .235, .085), (.24, .22, .13), (.36, .17, .055), (.17, .17, .085))[k % 4], 0, (0, 0, 0), 1)
        M_.parent = E
        for o in O.under(ar):
            o.hide_render = True
        self.M, self.sd, self.p = M_, side, k * 1.7
        self.I = K.prim("ico_sphere", "ip", G.ICE(), E, loc=(side * .98, -.05, .42), scale=(.50, .55, .46), subdivisions=5)
        self.Z = [K.tube("zz", [(-.05, 0, .06), (.05, 0, .06), (-.05, 0, -.06), (.05, 0, -.06)], .012, G.IVOR(), None) for _ in range(2)]

    def set(self, t, melt=0., wake=0.):
        s = self.sd
        self.I.scale = (.50 * (1 - .25 * melt), .55 * (1 - .15 * melt), .46 * (1 - .55 * melt))
        self.I.location.z = .42 * (1 - .5 * melt)
        self.M.rotation_euler.y = s * (.34 + .16 * melt + .015 * math.sin(1.6 * t + self.p))
        self.M.scale.z = 1 + .02 * math.sin(1.6 * t + self.p)
        G.Z5.look(self.ey, s * .3, -.3, .095, .09 if wake < .5 else 9, .4 * wake)
        self.mo.scale.z = .02 + .02 * math.sin(1.6 * t + self.p) ** 2
        for i, o in enumerate(self.Z):
            f = (.35 * t + .5 * i + self.p) % 1
            o.location = self.E.location + Vector((s * .5 * self.E.scale.x + .25 * f, -.3, (1.75 + .7 * f) * self.E.scale.x))
            o.rotation_euler.y, o.scale = .4 * math.sin(4 * f), (.6 + 1.4 * f,) * 3
            o.hide_render = wake > .5


def s_pillows(S, T):
    """And there are many mountains that rest on the ice. And the ice melts. A long row of sleeping mountains, each with its cheek on a pillow of green ice; the pillows drip and shrink; one opens an eye."""
    A.air("fjord26", 1.05, (0, 2.0, .9))
    K.prim("cube", "gr", G.WATER(), None, loc=(0, 20, -.05), scale=(60, 30, .05), size=2)
    K.light("SUN", (-3, -8, 7), 1.6, (1, .80, .48), .05, (0, 0, 0))
    SL = [Sleeper((-3.3 + 2.25 * i, 1.6 + .95 * i, -.04), 1.02 + .12 * (i % 2), i) for i in range(6)]
    DR = W.Dots(260, (.42, .92, .72), .3, "n_drp2")
    q = np.random.default_rng(2).random((260, 4))
    R_ = [K.prim("torus", "rg", G.ICE(), None, major_radius=1, minor_radius=.02, major_segments=60) for _ in range(6)]

    def anim(t, lt, u):
        m = ease(seg(u, .30, 1.))
        for i, s in enumerate(SL):
            s.set(t, m * (.7 + .3 * math.sin(i)), ease(seg(u, .72, .80)) * (i == 1))
        j = (q[:, 0] * 6).astype(int)
        P = np.array([[s.E.location.x + .98 * s.E.scale.x, s.E.location.y - .1, s.E.location.z] for s in SL])[j]
        a = 2 * PI * q[:, 1]
        f = (q[:, 2] + .9 * t) % 1
        DR.set(P + np.column_stack([.48 * np.cos(a), .50 * np.sin(a) - .1, .42 * (1 - f ** 2)]), (.010 + .012 * q[:, 3]) * (.25 + m))
        for i, (o, s) in enumerate(zip(R_, SL)):
            g_ = (.7 * t + .37 * i) % 1
            o.location, r = s.E.location + Vector((.98, -.1, .05)), .5 + .7 * g_
            o.scale = (r, r, .5 * (1 - g_) + .01)
        cam((lerp(-4.0, -.6, ease(u)), lerp(-2.0, -1.5, u), lerp(1.0, 1.55, u)), (lerp(-1.8, 1.3, ease(u)), 2.4, lerp(.85, .95, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_when(S, T):
    """And when will the next mountain fall? Burghi, tiny, with a soup bowl on his head as a helmet, right under a leaning mountain; a pebble goes clink on the helmet; both look up, slowly."""
    A.air("fjord26", 1.0, (0, 1.0, .9))
    K.terrain("gd", G.SLATE(), (30, 24), 130, lambda x, y: .10 * K.fbm(x * .8, y * .8, 2, 4), None).location = (0, 8, -.06)
    K.light("SUN", (-3, -8, 7), 1.6, (1, .80, .48), .05, (0, 0, 0))
    SL = Sleeper((1.75, 2.2, -.1), 1.75, 0, -1)
    SL.I.location.y = .35
    b = G.burghi(False)
    H = bpy.data.objects["b_head"]
    E, L_ = G.bowl((0, 0, 0), 1.35, H)
    E.location, E.rotation_euler = (0, .02, .64), (PI, 0, 0)
    L_.set(0, 0)
    for o in O.under(E):
        if o.name.startswith("n_sou") or (o.type == "MESH" and o.material_slots and o.material_slots[0].material.name.startswith("n_sou")):
            o.hide_render = True
    PB = K.prim("ico_sphere", "pb", G.SLATE(), None, subdivisions=3, radius=.05)

    def anim(t, lt, u):
        SL.set(t, .3 + .5 * u, 0)
        c = .42
        k = ease(seg(u, .55, .72))
        n = math.exp(-((u - c - .015) / .03) ** 2)
        bu(T, t, lt, b, -.35, .75, .10 + .15 * k, z=.05 - .06 * n, look=(lerp(.1, .5, k), lerp(-.1, .95, k)), wide=lerp(.3, 1, k), brow=-.6, nod=-.22 * k, tilt=.04 + .08 * n, arms=(1.5, 1.5 + .5 * k), blink=lt - .8)
        bpy.context.view_layer.update()
        p = H.matrix_world @ Vector((.06, 0, .70))
        if u < c:
            PB.location = p + Vector((.35 * (1 - u / c), .2 * (1 - u / c), 9.8 * ((c - u) * 1.4) ** 2 + 0))
        else:
            v = (u - c) * 3
            PB.location = p + Vector((-.6 * v, -.35 * v, 1.0 * v - 3.2 * v * v))
        cam((lerp(-.95, -.25, u), lerp(-1.55, -1.75, u), lerp(1.15, .62, ease(u))), (lerp(-.15, .15, u), 1.0, lerp(1.10, 1.45, ease(u))), lerp(22, 18, ease(u)), roll=lerp(.06, -.08, u))
        return {}
    return anim


def s_listen(S, T):
    """We don't know the day. But we have learnt how to listen. Ziad holds a great brass ear trumpet to the turning Earth, eyes shut; fine golden rings run from Greenland round the ball into the trumpet."""
    O.space()
    st = O.stars(700, 95)
    E = G.earth((-.42, 1.25, 1.18), .62)
    z = G.ziad()
    HN = K.empty("hrn", (0, 0, 0))
    V.lathe("hr", [(.018, 0), (.022, .20), (.045, .34), (.10, .44), (.17, .50), (.175, .505), (.165, .49), (.09, .42), (.035, .33), (.012, .19), (.010, 0)], O.BRASS(), HN, n=70)
    RG = [K.prim("torus", "rg", K.pbr("n_rng", (.95, .60, .12), .4, emit=(1, .52, .08), es=.8), E, major_radius=1., minor_radius=.0035, major_segments=140) for _ in range(6)]
    a0 = G.unit(-27, 72.8)
    O.key(1.3, (0, 1.2, 1.2))
    K.light("SUN", (-6, -8, 7), 1.8, (1, .84, .56), .02, (0, 0, 0))

    def anim(t, lt, u):
        st(t)
        G.aim(E, lerp(-60, -5, u), 40, (.55, -1, .1))
        for i, o in enumerate(RG):
            g_ = (.16 * t + i / 6) % 1
            th = PI * g_
            v = Vector(a0)
            o.location = v * math.cos(th) * 1.012
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
            o.scale = (max(.002, 1.012 * math.sin(th)),) * 2 + (1.,)
        z.location, z.rotation_euler = (.80, 1.25, -.05), (0, 0, .45)
        P = Vector((.42, 1.05, 1.40 + .008 * math.sin(2 * t)))
        zi(T, t, z, None, A.grip(z, P, .1, .8), 1, yaw=.15, pitch=.05, brows=.35, lids=.35, tilt=.14, blink=(lt - 1.1) % 2.8)
        bpy.context.view_layer.update()
        p0, p1 = Vector((.655, 1.20, 1.51)), Vector((.10, 1.12, 1.36))
        HN.location = p0
        HN.rotation_euler = (p1 - p0).to_track_quat("Z", "Y").to_euler()
        cam((lerp(-.75, .35, u), lerp(-1.35, -1.05, u), lerp(1.55, 1.40, u)), (lerp(.0, .15, u), 1.2, 1.28), 20, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_choir(S, T):
    """With the needles in the cellar! Burghi with a baton in front of five drums in a half circle; the needles all swing to his beat."""
    f = G.flat((.30, .115, .030), 0, 3.4, 24, 1.05, 6, pipe=6, lamps=((-1.6, .9, 2.8), (1.6, .9, 2.8)))
    D = []
    for i in range(5):
        a = lerp(-1.05, 1.05, i / 4)
        p = (1.55 * math.sin(a), 1.15 + .95 * math.cos(a), .42 + .22 * (i % 2))
        K.prim("cylinder", "st", O.WOOD(1), None, loc=(p[0], p[1], p[2] / 2), radius=.34, depth=p[2], vertices=50, bevel=.012)
        D.append(G.Drum(p, "comb", s=.95, rot=-a * .7))
    b = G.burghi()
    BT = K.empty("btn", (0, 0, 0))
    K.tube("bt", [(0, 0, 0), (0, 0, .36)], .008, O.IVOR(), BT, [1.3, .5])

    def anim(t, lt, u):
        f(t, .4)
        for d in D:
            d.set(.28 * t * PI, 1.)
        s = math.sin(3.6 * t)
        bu(T, t, lt, b, 0, .75, .15 * s, z=.06 + .04 * abs(s), look=(.3 * s, .1), wide=.3, brow=.8, tilt=.12 * s, arms=(2.0 - .5 * s, 2.0 + .5 * s), blink=lt - .8)
        bpy.context.view_layer.update()
        BT.location, BT.rotation_euler = O.claw(1), (.35, .5 + .4 * s, 0)
        cam((lerp(-.85, .55, u), lerp(-1.65, -1.40, u), lerp(1.75, 1.45, u)), (0, 1.1, 1.05), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_windows(S, T):
    """And with an eye in the sky. And with everybody who asks: what is this sound? Night; the satellite goes as a bright point with eyes over a whole crooked town; one window after the other lights up, in each a little head that looks up."""
    A.air("night26", 1.0, (0, 6, 3))
    st = O.stars(700, 260, up=True)
    K.prim("cylinder", "gr", G.OLIV(), None, loc=(0, 10, -1.45), radius=22, depth=.5, vertices=120)
    q = random.Random(8)
    LT = []
    dk, lit = K.pbr("n_dkw", (.010, .030, .026), .15, coat=1.), O.AMB(2.2)
    for i in range(8):
        x = -6.3 + 1.75 * i
        y0 = 6 + 1.4 * (i % 2)
        z, w0 = -1.2, .74
        for f_ in range(q.choice((4, 5, 6))):
            w, h = q.uniform(.68, .82), q.uniform(.85, 1.0)
            e = K.empty("flr", (x + q.uniform(-.10, .10), y0, z))
            e.rotation_euler.y = q.uniform(-.05, .05)
            k = q.randrange(4)
            K.prim("cube", "tw", mat("n_tw%d" % k, ((.26, .105, .040), (.19, .17, .065), (.34, .19, .060), (.055, .14, .095))[k], .9, bump=.9, bscale=8), e, loc=(0, 0, h / 2), scale=(w, .6, h / 2), size=2, bevel=.02)
            K.prim("cube", "tw", O.WOOD(2), e, loc=(0, 0, h), scale=(w + .06, .66, .035), size=2, bevel=.012)
            for j in (-1, 1):
                wx = j * w * .48
                K.prim("cube", "tw", dk, e, loc=(wx, -.605, h * .52), scale=(.15, .015, .22), size=2)
                o = K.prim("cube", "tw", lit, e, loc=(wx, -.612, h * .52), scale=(.15, .015, .22), size=2)
                for a, b in ((.18, .014), (.014, .24)):
                    K.prim("cube", "tw", G.IVOR(), e, loc=(wx, -.632, h * .52), scale=(a, .010, b), size=2)
                hd = K.prim("uv_sphere", "hd", G.INK(), e, loc=(wx + .04, -.63, h * .52 - .10), scale=(.065, .02, .085), segments=20, ring_count=14)
                ha = K.prim("uv_sphere", "hd", G.INK(), e, loc=(wx + .04, -.63, h * .52 - .22), scale=(.10, .02, .07), segments=20, ring_count=14)
                LT.append((o, hd, ha, abs(x + .3) * .09 + q.uniform(0, .32), q.random() < .45))
            z += h
        for s in (-1, 1):
            K.prim("cube", "tw", (G.RUST(), O.EMER(), G.SAFF())[i % 3], None, loc=(x + s * .38, y0, z + .22), rot=(0, s * .70, 0), scale=(.56, .75, .035), size=2, bevel=.012)
    SW, ey = G.swot((0, 5, 6.4), .42, .3)
    bm = beams(SW)
    K.light("AREA", (-5, -4, 7), 800, (.62, 1, .70), 3, (0, 6, 3)).visible_glossy = False
    K.light("AREA", (5, 0, 3), 300, (1, .70, .36), 2, (0, 6, 3)).visible_glossy = False
    K.light("POINT", (0, 3.8, 6.6), 40, (1, .80, .5), .3)

    def anim(t, lt, u):
        st(t)
        for o, hd, ha, d, w in LT:
            on = u > .10 + d
            o.hide_render = not on
            hd.hide_render = ha.hide_render = not (on and w)
        SW.location = (lerp(-2.6, 2.4, u), 5, lerp(5.7, 6.0, math.sin(PI * u)))
        SW.rotation_euler = (.12, .05 * math.sin(t), .3)
        G.Z5.look(ey, .0, -.8, .062, (lt - .9) % 2.6, .3)
        bm(t, 3.2, 2.2, 1.6)
        cam((lerp(-1.6, .9, u), lerp(-5.6, -4.8, u), lerp(1.0, 2.4, u)), (lerp(-.4, .3, u), 6, lerp(3.0, 3.35, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim




def beams(E, n=700, seed=2):
    """Two curtains of honey light from the ends of the long arm."""
    D = W.Dots(n, (1, .70, .24), .9, "n_bea", E)
    q = np.random.default_rng(seed).random((n, 4))

    def f(t, L_=4., wd=.9, k=1.):
        g_ = (q[:, 0] + .8 * t) % 1
        s = np.where(q[:, 1] > .5, 1., -1.)
        x0 = 1.62 * s
        D.set(np.column_stack([x0 + (s * wd * (.15 + .85 * q[:, 2]) - x0) * g_, .35 * (q[:, 3] - .5) * (1 - .3 * g_), -.4 - L_ * g_]), k * .010 * np.sin(PI * g_) + 1e-5)
    return f


def s_name(S, T):
    """I asked first! Where is my name in the paper? Burghi wound up in an endless paper strip full of lines, runs along it with the lens, and at the very end he sticks a drawing of his own face."""
    f = G.flat((.045, .12, .085), 2, 2.6, 24, 1.05, 4, pipe=5, lamps=((-1.6, .9, 2.7), (1.6, .9, 2.7)))
    # the strip: loops from the ceiling round him to the floor
    n = 420
    s = np.linspace(0, 1, n)
    a = 2 * PI * 2.5 * s - 4.40
    r = .52 + .22 * np.sin(3 * a * .33) ** 2 + .25 * (s > .9) * (s - .9) * 10
    X_, Y_, Z_ = r * np.cos(a), .95 + .62 * r * np.sin(a), 2.1 - 1.95 * s + .06 * np.sin(5 * a)
    hw = .115
    PV = np.stack([np.column_stack([X_, X_]).ravel(), np.column_stack([Y_, Y_]).ravel(), np.column_stack([Z_ - hw, Z_ + hw]).ravel()], -1)
    FA = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)]
    PP = K.mesh("pp", PV, FA, G.PAPR(), None)
    IV, IF = [], []
    q = random.Random(4)
    for i in range(3, n - 3):
        for j in range(5):
            if q.random() < .78:
                k = len(IV)
                z = -.085 + .042 * j
                o = 1.006
                for ii, dz in ((i, 0), (i + 1, 0), (i + 1, .014), (i, .014)):
                    IV.append((X_[ii] * o, .95 + (Y_[ii] - .95) * o, Z_[ii] + z + dz))
                IF.append((k, k + 1, k + 2, k + 3))
    IP = K.mesh("pp", IV, IF, G.INK(), None, smooth=False)
    b = G.burghi()
    GL = K.empty("lns", (0, 0, 0))
    K.prim("torus", "gl", O.BRASS(), GL, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.014, major_segments=50)
    K.tube("gl", [(0, 0, -.13), (0, 0, -.36)], .020, O.WOOD(1), GL)
    X.thin(K.prim("cylinder", "gl", K.pbr("n_gg", (.95, 1, .95), .02, coat=1., alpha=.12), GL, rot=(PI / 2, 0, 0), radius=.125, depth=.008, vertices=60))
    CD = K.empty("crd", (0, 0, 0))                                               # his own portrait
    K.prim("cube", "cd", G.IVOR(), CD, scale=(.13, .006, .15), size=2, bevel=.004)
    K.prim("uv_sphere", "cd", bpy.data.objects["b_head"].children[0].material_slots[0].material if bpy.data.objects["b_head"].children and bpy.data.objects["b_head"].children[0].material_slots else O.EMER(), CD, loc=(0, -.008, -.02), scale=(.075, .006, .065), segments=30, ring_count=18)
    for x in (-1, 1):
        K.prim("uv_sphere", "cd", G.IVOR(), CD, loc=(x * .030, -.014, -.01), scale=(.026, .004, .030), segments=20, ring_count=12)
        K.prim("uv_sphere", "cd", G.INK(), CD, loc=(x * .026, -.018, -.012), scale=(.011, .003, .013), segments=16, ring_count=10)
    K.mesh("cd", [(-.070, -.012, .035), (.070, -.012, .035), (.085, -.012, .115)], [(0, 1, 2)], G.SAFF(), CD, smooth=False)

    def anim(t, lt, u):
        f(t, .4)
        k = ease(seg(u, .62, .74))
        PP.location.z = IP.location.z = .015 * math.sin(3 * t)
        PP.rotation_euler.z = IP.rotation_euler.z = 0
        s_ = math.sin(3.2 * lt)
        bu(T, t, lt, b, 0, .95, lerp(.45 * s_, 0, k), z=.05, look=(lerp(.7 * s_, .1, k), lerp(-.3, .2, k)), wide=lerp(.4, .8, k), brow=lerp(-.3, .9, k), tilt=.08 * s_, nod=.10 * (1 - k), arms=(lerp(1.8, 2.75, k), lerp(2.3, 1.4, k)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        GL.location, GL.rotation_euler = O.claw(1) + Vector((0, -.05, .34)), (.1, -.1, .1)
        GL.hide_render = False
        CD.location = O.claw(-1) + Vector((-.02, -.05, .17))
        CD.rotation_euler = (0, .1 * math.sin(5 * t), .1)
        for o in O.under(CD) + [CD]:
            o.hide_render = k < .1
        cam((lerp(.75, -.10, u), lerp(-1.95, -1.35, u), lerp(1.65, 1.30, u)), (0, .9, lerp(1.05, 1.20, u)), 20, roll=lerp(.07, -.05, u))
        return {}
    return anim
