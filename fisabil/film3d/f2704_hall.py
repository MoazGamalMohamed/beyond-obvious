"""FILM 27, scene 4: where are the grown-ups? An empty hall. They left weeks before him; no map, no address."""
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
SOURCES = [(1, 1, "Live Science"), (5, 5, "RNZ"), (7, 7, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(0) - .3, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_gone)), dict(t0=g(1, .58), f=live(s_weeks)), dict(t0=w(2) - .3, f=live(s_map)), dict(t0=w(3) - .3, f=live(s_post)),
            dict(t0=w(4) - .3, f=live(s_fridge)), dict(t0=w(5) - .3, f=live(s_ways)), dict(t0=g(5, .55), f=live(s_choose)), dict(t0=w(6) - .3, f=live(s_bench)), dict(t0=w(7) - .3, f=live(s_mirror)), dict(t0=w(8) - .3, f=live(s_go))]


def s_hall(S, T):
    """The last call echoes. A huge hall with a shining checked floor, a hundred empty seats; one small suitcase rolls slowly, all alone, and stops."""
    P.terminal(1.)
    for j in range(3):
        for x in (-2.6, 2.6):
            P.benches((x, 1.0 + 1.5 * j, 0), 6, .0)
    c = O.case(1.0, (.46, .115, .022))
    W_ = [K.prim("cylinder", "whl", G.INK(), c, loc=(x, 0, .0), rot=(PI / 2, 0, 0), radius=.035, depth=.05, vertices=30) for x in (-.13, .13)]

    def anim(t, lt, u):
        s = 1 - (1 - min(1, u / .85)) ** 2.2
        c.location, c.rotation_euler = (lerp(-2.4, .25, s), lerp(-.3, .35, s), .035), (0, 0, .15 + .25 * s)
        cam((lerp(-1.9, -.4, u), lerp(-2.6, -2.0, u), lerp(.35, 1.25, u)), (lerp(-.4, .15, u), 1.5, lerp(.75, .65, u)), 19, roll=lerp(.08, -.03, u))
        return {}
    return anim


def s_why(S, T):
    """Why is the hall empty? Where are his mother and his father? Burghi, tiny between two rows of seats, turns round and round; B6 sits on the last seat and lets his legs hang."""
    P.terminal(1., seed=3)
    for s in (-1, 1):
        P.benches((s * 1.55, 1.7, 0), 4, s * -.45)
    B = P.Bird(1., "stand", (1.05, 1.42, .23), -.25)
    b = P.burghi()

    def anim(t, lt, u):
        bu(T, t, lt, b, -.12, .75, lerp(-1.0, .7, ease(u)), z=.0, look=(.5 * math.sin(2.4 * lt), .3), wide=.8, brow=-.7, tilt=.08 * math.sin(2 * lt), arms=(1.7, 1.7), blink=lt - 1.1)
        B.set(t, look=(-.6, -.3), nod=.18, yaw=-.1, brow=-1, crouch=.55, blink=(lt - .8) % 2.2, wind=.2)
        cam((lerp(-1.0, .35, u), lerp(-2.0, -1.3, u), lerp(1.75, 1.15, u)), (.15, 1.1, lerp(.75, .85, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_gone(S, T):
    """The grown-ups left before him: a long wedge of birds beats away over the mud, into a big orange sun; B6 stands below, small, and looks after them."""
    h = P.mudflat("dusk27", 1., seed=4)
    P.sun((2, 120, 11), 9.)
    F = []
    for i in range(3):
        F.append(P.Bird(1., "fly", scarf=False, tag=False, flag=False, seed=i, rich=.6))
    B = P.Bird(1.25, "stand", (-.55, 1.6, h(-.55, 1.6)), PI + .35)
    X_ = [(0, 0)] + [(s * .95 * k, .95 * k) for k in range(1, 7) for s in (-1, 1)]
    CL = [F[i % 3].E if i < 3 else P.clone(F[i % 3].E) for i in range(len(X_))]
    for i, c in enumerate(CL):                                # clones beat by turning half a wing is not possible: they share the beat of their model
        pass

    def anim(t, lt, u):
        for i, o in enumerate(F):
            o.set(t + .13 * i, 10., 1.)
        for i, (c, (x, y)) in enumerate(zip(CL, X_)):
            c.location = (.8 + x + .12 * math.sin(2 * t + i), 6 + 9 * u - y, 2.8 + 1.4 * u + .10 * math.sin(3 * t + 1.7 * i))
            c.rotation_euler = (0, 0, PI)
        B.set(t, look=(0, .8), nod=-.42, wind=.8, blink=9)
        cam((lerp(.9, -.1, u), lerp(-1.0, -.7, u), lerp(.55, 1.05, u)), (lerp(.0, .2, u), 5, lerp(1.55, 2.0, u)), 19, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_weeks(S, T):
    """Weeks before: on a hook in the wall the block calendar loses its leaves, one, two, ten, they blow through the hall like birds."""
    P.terminal(.95, seed=5)
    E = K.empty("cal", (0, 1.25, 1.35))
    K.prim("cube", "ca", O.WOOD(1), E, loc=(0, .05, 0), scale=(.36, .03, .46), size=2, bevel=.02)
    K.prim("cube", "ca", O.IVOR(), E, loc=(0, -.01, -.05), scale=(.28, .035, .34), size=2, bevel=.006)
    K.prim("cube", "ca", P.RUST(), E, loc=(0, -.01, .32), scale=(.29, .045, .05), size=2, bevel=.008)
    K.prim("cylinder", "ca", O.WOOD(1), None, loc=(0, 1.40, .5), radius=.05, depth=1.2, vertices=24)
    q = np.random.default_rng(2).random((16, 6))
    n, m = 8, 8
    LV = []
    for i in range(16):
        o = K.mesh("lf", [(0, 0, 0)] * 64, [(j * 8 + a, j * 8 + a + 1, (j + 1) * 8 + a + 1, (j + 1) * 8 + a) for j in range(7) for a in range(7)], O.IVOR(), None)
        d = V.digits(str(1 + (i * 7) % 28), G.INK() if i % 3 else P.RUST(), .26, .001, 0., None, (0, 0, 0))
        LV.append((o, d))
    X_, Z_ = np.meshgrid(np.linspace(-.28, .28, 8), np.linspace(-.34, .34, 8))

    def anim(t, lt, u):
        for i, (o, d) in enumerate(LV):
            a = .02 + .055 * i
            k = seg(u, a, a + .55)
            p = np.array((0, 1.19 - .0025 * (16 - i), 1.30))
            v = k ** 1.4
            c = p + np.array(((-2.6 - 1.6 * q[i, 0]) * v, -1.4 * v * q[i, 1] - .1 * v, (1.5 * q[i, 2] - .4) * v + .25 * math.sin(5 * k + i) * v))
            R_ = np.array(Matrix.Rotation(2.6 * v * (q[i, 3] - .3), 3, "Z") @ Matrix.Rotation(-(2.2 + 3 * q[i, 4]) * v, 3, "X"))
            y = -.22 * v * np.sin(3 * (Z_ + .34) + 7 * t) * (.4 - Z_) - .25 * min(1, 6 * k) * np.maximum(0, .1 - Z_) ** 2 * (k > 0)
            Vv = np.stack([X_, y, Z_], -1).reshape(-1, 3)
            A.put(o, Vv @ R_.T + c)
            d.hide_render = k > .10
            d.location = p + np.array((0, -.004 - .06 * min(1, 10 * k), -.09))
            o.hide_render = k >= 1
        cam((lerp(.75, -.45, u), lerp(-1.0, -1.25, u), lerp(1.15, 1.45, u)), (lerp(.0, -.35, u), 1.2, 1.32), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_map(S, T):
    """And they left him a map? Burghi shakes the little suitcase upside down: sand, a shell, one small feather; nothing else."""
    P.terminal(1., seed=6)
    P.benches((1.2, 2.0, 0), 5, -.2)
    b = P.burghi()
    BG, f = P.openbag(.85, (.46, .115, .022))
    f(1)
    D_ = W.Dots(500, (.72, .50, .24), .0, "snd")
    q = np.random.default_rng(3).random((500, 4))
    cl = P.clam(None, (0, 0, 0), 1.2, 0, .1)

    def anim(t, lt, u):
        s = math.sin(13 * lt) * (1 - seg(u, .7, .8))
        bu(T, t, lt, b, .0, 1.15, .0, z=.03, look=(.0, -.55), wide=.6, brow=-.6, nod=.14, tilt=.05 * s, arms=(1.7 + .10 * s, 1.7 + .10 * s), blink=lt - 1.2)
        BG.location, BG.rotation_euler = (.02, .60, .92 + .03 * s), (2.55, .06 * s, 0)
        k = np.clip((lt - .2 - 1.6 * q[:, 0]) * 1.5, 0, 1)
        r = .32 * np.sqrt(q[:, 1])
        a = 2 * PI * q[:, 2]
        gx = .02 + r * np.cos(a) * (.5 + .6 * k)
        z = .80 - .80 * k ** 2
        heap = .10 * np.exp(-(r / .16) ** 2) * k
        D_.set(np.column_stack([gx, .50 + r * np.sin(a) * (.4 + .6 * k), np.maximum(z, heap * q[:, 3] + .006)]), np.where(k > 0, .006 + .009 * q[:, 3], 0))
        j = seg(u, .45, .62)
        cl.location, cl.rotation_euler = (.12, .42, lerp(.8, .06, j * j)), (5 * (1 - j), 2 * (1 - j), .5)
        for o in O.under(cl):
            o.hide_render = j <= 0
        cam((lerp(-.95, .30, u), lerp(-1.25, -1.05, u), lerp(1.35, .95, u)), (.03, .85, .80), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_post(S, T):
    """No map and no address: a sign post of drift wood in the mud with six arms into all directions; every arm is empty; B6 walks round it and reads."""
    h = P.mudflat("mud27", 1., seed=7)
    P.sun((-9, 110, 10), 5.)
    K.tube("pst", [(0, 1.7, -.1), (.03, 1.7, 1.0), (.0, 1.7, 2.35)], .065, O.WOOD(0), None, [1.2, 1, .8])
    AR = []
    for i in range(6):
        a = -.5 + 1.05 * i
        e = K.empty("arm", (0, 1.7, 2.15 - .20 * i))
        s = .62
        K.mesh("ar", [(.05, -.012, -.075), (s, -.012, -.075), (s + .13, -.012, 0), (s, -.012, .075), (.05, -.012, .075), (.05, .012, -.075), (s, .012, -.075), (s + .13, .012, 0), (s, .012, .075), (.05, .012, .075)],
               [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], (P.SAFF(), O.IVOR(), mat("g_gre", (.030, .20, .13), .35, coat=.8))[i % 3], e, smooth=False)
        AR.append((e, a))
    B = P.Bird(1.5, "stand")

    def anim(t, lt, u):
        for e, a in AR:
            e.rotation_euler.z = a + .08 * math.sin(1.7 * t + 3 * a)
        p = lerp(-2.4, -.5, u)
        B.E.location = (.95 * math.cos(p), 1.7 + .95 * math.sin(p), .0)
        B.E.rotation_euler.z = p + PI
        B.set(t, look=(-.4, .8), nod=-.5, yaw=-.7, walk=1.9 * lt, brow=-.7, wide=.3, blink=(lt - .7) % 2., wind=.7)
        cam((lerp(-1.4, .5, u), lerp(-1.6, -1.25, u), lerp(.65, 1.15, u)), (.0, 1.6, lerp(1.25, 1.30, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_fridge(S, T):
    """Perhaps they left a note on the fridge! Out on the mud stands a round old fridge; Burghi tears it open; cold green light, one egg in a holder, nothing else."""
    h = P.mudflat("dusk27", .9, seed=8)
    E = K.empty("frg", (.45, 1.45, .02))
    m = mat("g_fri", (.74, .56, .24), .22, coat=1.)
    for x, a in ((-.40, .04), (.40, .04)):
        K.prim("cube", "fr", m, E, loc=(x, 0, .86), scale=(a, .33, .86), size=2, bevel=.03)
    K.prim("cube", "fr", m, E, loc=(0, .004, 1.70), scale=(.432, .322, .052), size=2, bevel=.04)
    K.prim("cube", "fr", m, E, loc=(0, .004, .05), scale=(.432, .322, .062), size=2, bevel=.03)
    K.prim("cube", "fr", mat("g_fin", (.55, .70, .56), .3, coat=.5), E, loc=(0, .30, .86), scale=(.38, .02, .82), size=2)
    for z in (.48, .90, 1.28):
        for i in range(9):
            K.prim("cylinder", "fr", O.BRASS(), E, loc=(-.32 + .08 * i, .02, z), rot=(PI / 2, 0, 0), radius=.006, depth=.56, vertices=10)
    DR = K.empty("frd", (.44, -.33, 0), E)
    K.prim("cube", "fr", m, DR, loc=(-.44, -.045, .86), scale=(.44, .045, .86), size=2, bevel=.05)
    K.tube("fr", [(-.78, -.09, .85), (-.80, -.15, .90), (-.80, -.15, 1.15), (-.78, -.09, 1.20)], .018, O.BRASS(), DR)
    for i, (x, z, c) in enumerate(((-.30, 1.35, 0), (-.52, 1.18, 1), (-.25, 1.05, 2))):
        K.prim("uv_sphere", "mg", (P.RUST(), P.SAFF(), G.OLIV())[c], DR, loc=(x, -.095, z), scale=(.035, .02, .035), segments=20, ring_count=12)
    eg = K.prim("uv_sphere", "eg", O.IVOR(), E, loc=(-.05, -.12, .955), scale=(.040, .040, .052), segments=30, ring_count=20)
    l = K.light("POINT", (0, -.10, 1.45), 0, (.62, 1, .74), .05, None, E)
    b = P.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .10, .38))
        DR.rotation_euler.z = 2.0 * k
        l.data.energy = 40 * k
        bu(T, t, lt, b, lerp(-.40, -.62, k), .82, lerp(.85, .75, k), z=.02, look=(.6, .1), wide=lerp(.6, 1, k), brow=lerp(.8, -.8, seg(u, .5, .7)), tilt=.06, arms=(1.3, lerp(1.9, 1.5, k)), blink=lt - .7)
        cam((lerp(-.75, .30, u), lerp(-1.65, -1.35, u), lerp(1.05, 1.30, u)), (.10, 1.1, .95), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def fan(n=11, L=26., y0=1.2):
    """Ways that open like a fan from one point over the ground. f(i -> k)."""
    R_ = []
    for i in range(n):
        a = lerp(-1.25, 1.25, i / (n - 1))
        o, put = P.ribbon(90, .075, mat("g_wf%d" % i, (.95, .58, .12), .5, emit=(1, .46, .05), es=.25))
        o.visible_shadow = False
        q = np.linspace(0, 1, 90)
        d = np.column_stack([np.sin(a) * L * q + 1.4 * np.sin(5 * q + 2 * i) * q, y0 + np.cos(a) * L * q, .05 + .8 * q + 0 * q])
        R_.append((o, put, d))
    return R_


def s_ways(S, T):
    """We do not know how the young find the way: from the toes of B6 eleven thin golden ways grow out over the sea, to the left, straight on, to the right."""
    P.air("dusk27", 1., (0, 4, 1))
    P.sun((0, 150, 7), 9.)
    sea = P.Sea(-.35)
    K.prim("ico_sphere", "rk", mat("g_rck", (.10, .085, .055), .8, bump=1.2, bscale=4), None, loc=(0, 1.2, -.55), scale=(1.1, .9, .56), subdivisions=5)
    B = P.Bird(1.35, "stand", (0, 1.15, .0), PI)
    R_ = fan()
    P.key(.7, (0, 1.2, .8))

    def anim(t, lt, u):
        sea.set(t, .5, .05)
        for i, (o, put, d) in enumerate(R_):
            k = ease(seg(u, .04 + .05 * abs(i - 5), .50 + .05 * abs(i - 5)))
            j = np.linspace(0, max(.001, k), 90) * 89
            Q_ = np.column_stack([np.interp(j, np.arange(90), d[:, c]) for c in range(3)])
            Q_[:, 2] += .05 * np.sin(3 * t + 9 * np.linspace(0, 1, 90) + i)
            put(Q_, (1, 0, 0), .4 + 2.2 * k)
        B.set(t, look=(.6 * math.sin(2 * lt), .2), yaw=.55 * math.sin(1.7 * lt), nod=-.05, wind=.8, blink=9)
        cam((lerp(1.0, -.5, u), lerp(-1.4, -1.9, u), lerp(1.25, 2.3, u)), (0, 4, lerp(.75, .55, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_choose(S, T):
    """...the first time. His face from the front, big: in his eyes the little ways glimmer; he looks at one, at the other; then his brows go up."""
    P.air("dusk27", 1.1, (0, 1, 1))
    sea = P.Sea(-1.5)
    B = P.Bird(2.4, "stand", (0, 1.5, .0), .12)
    P.key(.6, (0, .8, 1.7))
    D_ = W.Dots(26, (1, .48, .05), 1.0, "spk")
    r = np.random.default_rng(6).random((26, 4))

    def anim(t, lt, u):
        sea.set(t, .6, .05)
        k = ease(seg(u, .62, .78))
        B.set(t, look=(lerp(.8 * math.sin(2.6 * lt), 0, k), .15 + .3 * k), yaw=lerp(.30 * math.sin(2.6 * lt - .3), 0, k), nod=-.05 - .12 * k, wide=.7, brow=lerp(-.9, .9, k), blink=lt - 1.0, wind=.9)
        g = (r[:, 0] + .22 * lt) % 1
        D_.set(np.column_stack([lerp(-1.6, 1.6, r[:, 1]) + .1 * np.sin(4 * g + r[:, 3] * 6), .2 + 1.2 * r[:, 2], .8 + 1.6 * g]), .010 * np.sin(PI * g))
        cam((lerp(-.60, .35, u), lerp(-1.05, -.80, u), lerp(1.45, 1.72, u)), (0, 1.0, lerp(1.62, 1.68, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_bench(S, T):
    """And did he travel alone? The two of them side by side on the bench, both with hanging heads; Burghi looks at the bird from the side."""
    P.terminal(1., seed=9)
    P.benches((.0, 1.45, 0), 6)
    b = P.burghi()
    B = P.Bird(1.05, "stand", (.46, 1.32, .25), -.12)

    def anim(t, lt, u):
        k = ease(seg(u, .15, .40))
        bu(T, t, lt, b, -.42, 1.28, lerp(.0, .35, k), z=.20, look=(lerp(0, .9, k), lerp(-.5, -.1, k)), wide=lerp(-.1, .4, k), brow=-.8, nod=lerp(.2, .05, k), tilt=lerp(0, .12, k), arms=(.9, .9), blink=lt - .9)
        B.set(t, look=(lerp(0, -.8, seg(u, .55, .7)), -.3), yaw=lerp(0, -.35, ease(seg(u, .55, .7))), nod=.30, crouch=.55, brow=-1, blink=(lt - 1.2) % 2.1, wind=.1)
        cam((lerp(.85, -.35, u), lerp(-1.25, -.95, u), lerp(.95, 1.10, u)), (.02, 1.3, .82), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mirror(S, T):
    """That too we do not know. Perhaps there was a flock with him: one bird flies alone over water as smooth as glass; but in the mirror below him fly nine."""
    P.air("dusk27", 1.1, (0, 6, 1))
    P.sun((-9, 130, 13), 8.)
    K.prim("cube", "gls", K.pbr("g_mir", (.02, .10, .075), .015, coat=1.), None, loc=(0, 60, -.05), scale=(130, 90, .04), size=2)
    B = P.Bird(1.7, "fly", loc=(0, 4.2, 1.9))
    GH = P.Bird(1.7, "fly", loc=(0, 0, 0), scarf=False, tag=False, flag=False, seed=3, rich=.7)
    CC = [GH.E] + [P.clone(GH.E) for _ in range(7)]
    P.ghosts(CC)
    PS = [(-1.7, 1.1), (1.7, 1.0), (-3.3, 2.2), (3.4, 2.3), (-.9, 2.6), (1.1, 3.0), (-2.6, 3.9), (2.7, 4.0)]
    P.key(1., (0, 4.2, 1.6))

    def anim(t, lt, u):
        B.set(t, 9., 1., look=(.3 * math.sin(lt), 0), blink=(lt - .8) % 2.4)
        B.E.rotation_euler.y = .08 * math.sin(1.2 * t)
        GH.set(t + .2, 9., 1.)
        for i, (c, (x, y)) in enumerate(zip(CC, PS)):
            c.location = (x + .10 * math.sin(1.4 * t + i), 4.2 + y, 1.9 + .12 * math.sin(2 * t + 2 * i))
        cam((lerp(-1.6, .9, u), lerp(-1.9, -1.4, u), lerp(1.6, 2.7, u)), (0, 4.4, lerp(.95, .35, u)), 20, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_go(S, T):
    """Then I go with him! No child travels alone! Burghi pulls the goggles straight, throws his scarf... and pushes a ticket B6 at us; the bird looks up at him, beaming."""
    P.terminal(1.05, seed=10)
    P.benches((-1.6, 2.4, 0), 4, .3)
    b = P.burghi()
    B = P.Bird(1.15, "stand", (.62, 1.05, 0), -.35)
    C_ = K.empty("tkt", (0, 0, 0))
    K.prim("cube", "tk", O.IVOR(), C_, scale=(.19, .006, .11), size=2, bevel=.01)
    K.prim("cube", "tk", P.SAFF(), C_, loc=(0, -.007, .085), scale=(.19, .002, .022), size=2)
    V.digits("B6", G.INK(), .19, .004, 0., C_, (-.03, -.012, -.075))

    def anim(t, lt, u):
        k = ease(seg(u, .48, .62))
        bu(T, t, lt, b, -.22, lerp(1.1, .82, k), lerp(.5, .0, k), z=.03 + .05 * abs(math.sin(6 * lt)) * (1 - k), look=(lerp(.7, 0, k), lerp(-.2, .1, k)), wide=.5, brow=lerp(-.3, .9, k), nod=-.05, tilt=.06 * math.sin(5 * lt), arms=(1.3, lerp(1.4, 2.35, k)), blink=lt - .8)
        bpy.context.view_layer.update()
        C_.location, C_.rotation_euler = O.claw(1) + Vector((.02, -.05, .05)), (-.1, .10 * math.sin(5 * lt), 0)
        B.set(t, look=(-.6, .8), yaw=-.2, nod=-.30, wide=.8, brow=.8, jaw=.4 * k, blink=lt - 1.1, wind=.3, crouch=.3 * abs(math.sin(6 * lt)))
        cam((lerp(.85, -.25, u), lerp(-1.55, -1.10, u), lerp(1.0, 1.2, u)), (.12, 1.0, .95), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim
