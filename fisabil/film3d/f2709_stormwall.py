"""FILM 27, scene 9: the wall. A storm in the face; and the story of another bird, who turned back after fifty-seven hours, ate, and tried again."""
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
SOURCES = [(3, 3, "University of Alaska"), (5, 5, "University of Alaska"), (7, 7, "University of Alaska")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_wall)), dict(t0=w(0) - .3, f=live(s_what)), dict(t0=w(1) - .3, f=live(s_storm)), dict(t0=w(2) - .3, f=live(s_back)), dict(t0=w(3) - .3, f=live(s_other)), dict(t0=g(3, .46), f=live(s_line)),
            dict(t0=w(4) - .3, f=live(s_whole)), dict(t0=w(5) - .3, f=live(s_clock)), dict(t0=g(5, .56), f=live(s_prints)), dict(t0=w(6) - .3, f=live(s_sofa)), dict(t0=w(7) - .3, f=live(s_eat)), dict(t0=g(7, .42), f=live(s_again)),
            dict(t0=w(8) - .3, f=live(s_row)), dict(t0=e(8) + .1, f=live(s_tear))]


def bolts(k=1.):
    """Lightning in the clouds. f(t)."""
    L_ = [K.light("POINT", p, 0, (1, .94, .72), 1.) for p in ((-9, 22, 9), (6, 24, 5), (13, 23, 14))]

    def f(t):
        for i, l in enumerate(L_):
            s = math.sin(1.7 * t + 2.1 * i) * math.sin(4.3 * t + i)
            l.data.energy = 26000 * k * (s > .78) * (.5 + .5 * math.sin(60 * t))
    return f


def s_wall(S, T):
    """The wind changes its voice. Before the small bird stands a wall: cloud on cloud from the sea into the sky, dark, with yellow light at the hem; it turns; it comes nearer."""
    P.air("stor27", 1.3, (0, 8, 2))
    sea = P.Sea(-3.2)
    C_ = P.stormwall(34, 90, 34, 230, 1)
    bl = bolts()
    A_ = P.Ride(loc=(0, 7, 1.))
    K.light("AREA", (-9, 6, 4), 2600, (1, .74, .34), 5., (0, 34, 6)).visible_glossy = False
    P.key(.8, (0, 7, 1.5))

    def anim(t, lt, u):
        sea.set(t, -3., .25)
        bl(t)
        for i, (o, p, r) in enumerate(C_):
            o.location = p + Vector((.8 * math.sin(.5 * t + i), -3.5 * u, .5 * math.sin(.7 * t + 2 * i)))
        A_.set(T, t, lt, 7., .9, .10 * math.sin(2 * t), yaw=PI, bk=dict(look=(0, .3), arms=(1., 1.)))
        k = ease(u)
        cam((lerp(2.4, -.8, k), lerp(1.2, -2.0, k), lerp(3.2, 1.6, k)), (0, 14, lerp(3.0, 4.6, k)), 19, roll=lerp(-.08, .05, k))
        return {}
    return anim


def s_what(S, T):
    """Ziad... what is this wall? Burghi's face in the first gust: cap flaps blown back, eyes wide, both claws in the feathers; the light of a flash."""
    P.air("stor27", 1.3, (0, 2, 3))
    sea = P.Sea(-3.2)
    cl = P.Clouds(13, 51, x=(3.5, 24), y=(5, 60), z=(-1.5, 8), s=(1.2, 3.), m=K.pbr("g_dcl", (.24, .25, .19), .95, sss=.3, bump=.7, bscale=2.2))
    A_ = P.Ride(z=False)
    P.key(.9)
    fl = K.light("AREA", (.5, -1.5, 3.4), 0, (1, .95, .78), 1., (0, 2, 3.2))
    rn = P.Rain(420, ((-4, 4), (-1.5, 7), (1, 6)))

    def anim(t, lt, u):
        sea.set(t, 5., .3)
        cl.set(t, 9.)
        rn.set(t, (0, 8, -3))
        fl.data.energy = 170 * (math.exp(-((u - .55) / .03) ** 2) + .7 * math.exp(-((u - .66) / .02) ** 2))
        A_.set(T, t, lt, 8., .9, .12 * math.sin(3 * t), bk=dict(look=(.15, .6), wide=1, brow=-1, nod=-.10, tilt=.06 * math.sin(9 * lt), arms=(.8, .8), blink=lt - .6))
        cam((lerp(-.85, -.15, u), lerp(-.35, .05, u), lerp(2.95, 3.25, u)), (0, 2.0, 3.32), 22, roll=.08 * math.sin(2.2 * lt))
        return {}
    return anim


def s_storm(S, T):
    """A storm, and its wind is in our faces. Ziad's scarf stands straight back; rain comes flat; the wings of the bird bend like saplings."""
    P.air("stor27", 1.3, (0, 2.4, 3))
    sea = P.Sea(-3.2)
    cl = P.Clouds(14, 53, x=(3.5, 24), y=(5, 60), z=(-1.5, 9), s=(1.2, 3.2), m=K.pbr("g_dcl", (.24, .25, .19), .95, sss=.3, bump=.7, bscale=2.2))
    A_ = P.Ride()
    P.key(.95)
    rn = P.Rain(800, ((-5, 5), (-2, 8), (0, 6)))

    def anim(t, lt, u):
        sea.set(t, 5., .4)
        cl.set(t, 9.)
        rn.set(t, (0, 11, -3))
        A_.set(T, t, lt, 9., 1.1, .16 * math.sin(2.6 * t), pitch=-.08, bk=dict(look=(.2, .1), wide=.8, brow=-1, tilt=.10 * math.sin(5 * lt), arms=(.7, .7)),
               zk=dict(yaw=.1, pitch=.05, brows=-.5, lids=.35, lean=.08), zh=((.30, -.28, .98, -.8, .9), (-.42, -.34, 1.50, .2, .2)))
        cam((lerp(1.5, .2, u), lerp(-.35, -.25, u), lerp(3.15, 3.65, u)), (0, 2.4, 3.25), 19, roll=.07 * math.sin(2.1 * lt + 1))
        return {}
    return anim


def s_back(S, T):
    """We are flying backwards! From the side: the bird beats like mad to the left, and slides to the right; a flying fish overtakes it in the other direction, politely."""
    P.air("stor27", 1.35, (0, 5, 1))
    sea = P.Sea(-2.2)
    cl = P.Clouds(13, 55, x=(3, 26), y=(14, 60), z=(-.5, 9), s=(1.4, 3.4), m=K.pbr("g_dcl", (.24, .25, .19), .95, sss=.3, bump=.7, bscale=2.2))
    A_ = P.Ride(loc=(0, 5.2, 1.1))
    P.key(1., (0, 5, 1.5))
    rn = P.Rain(700, ((-6, 6), (-1, 8), (-2, 6)))
    import aqua as AQ
    F = AQ.fish(None, (.10, .42, .26), (.90, .50, .10), 2.2)
    F = F[0] if isinstance(F, tuple) else F
    for s in (-1, 1):
        o = K.mesh("ffw", P.leaves([(0, s * .05, .02)] * 5, [(-math.sin(a), s * math.cos(a), .25) for a in np.linspace(.2, 1.1, 5)], [(0, -s * .2, 1)] * 5, .26, .045), P.lfaces(5), P.FM["edge"](), F)

    def anim(t, lt, u):
        sea.set(t, 1., .35)
        rn.set(t, (11, 0, -3))
        for E, x, y, z in cl.C:
            E.location = (-30 + (x + 30 + 8 * t) % 60, y, z)
        A_.set(T, t, lt, 12., 1.15, .06 * math.sin(4 * t), yaw=-PI / 2, dx=lerp(-1.6, 2.0, u), bk=dict(rot=.9, look=(.2, .1), wide=1, brow=-1, arms=(2.4, 1.0), tilt=.1 * math.sin(8 * lt)), zk=dict(rot=.9, brows=-.3))
        F.location = (lerp(2.6, -3.0, u), 2.9, .15 + 1.0 * math.sin(PI * min(1, u * 1.05)))
        F.rotation_euler = (0, .5 * math.cos(PI * u) * -1, PI)
        cam((lerp(-.8, .6, u), lerp(-2.6, -2.2, u), lerp(.6, 1.35, u)), (lerp(-.4, .5, u), 5, lerp(1.35, 1.25, u)), 19, roll=.06 * math.sin(2 * lt))
        return {}
    return anim


def s_other(S, T):
    """A year before our journey another bird met a wind like this: an old brown photograph in a brass frame comes alive: a second bird, with a green scarf, leans against the storm."""
    P.hall(.55, seed=21)
    P.table(0, 1.15, .62, .9, cloth=False)
    fr = O.GOLD()
    for x, z, a, h in ((-.86, 1.45, .06, .62), (.86, 1.45, .06, .62), (0, 2.03, .92, .06), (0, .87, .92, .06)):
        K.prim("cube", "fr", fr, None, loc=(x, 1.20, z), scale=(a, .05 if a > .1 else .047, h), size=2, bevel=.018)
    K.prim("cube", "fr", K.pbr("g_pho", (.42, .27, .11), .8, col2=(.60, .42, .20), cscale=1.2, emit=(.40, .25, .10), es=.25), None, loc=(0, 1.75, 1.45), scale=(.95, .01, .64), size=2)
    B = P.Bird(1.05, "fly", loc=(0, 1.55, 1.42), rot=-PI / 2 + .35, scarf=False, tag=False, flag=False, seed=5)
    o, put = P.ribbon(40, .018, mat("g_w4", (.030, .30, .20), .6))
    K.prim("torus", "sg", mat("g_w4", (.030, .30, .20), .6), B.B, loc=(0, -.30, .035), rot=(PI / 2 - .3, 0, 0), major_radius=.070, minor_radius=.016, major_segments=40)
    rn = P.Rain(120, ((-.84, .84), (1.3, 1.7), (.9, 2.0)), 2, .0022, .030)
    K.light("AREA", (-.6, .3, 2.6), 26, (1, .82, .5), .5, (0, 1.5, 1.4))

    def anim(t, lt, u):
        rn.set(t, (5, 0, -1.6))
        B.set(t, 12., 1., brow=-.8, wide=.3, blink=(lt - .8) % 2.)
        B.E.location.x = lerp(-.10, .14, u) + .02 * math.sin(7 * t)
        a = np.linspace(0, 1, 40)
        c = B.E.location
        put(np.column_stack([c.x - .25 + .42 * a, c.y - .10 + .03 * np.sin(6 * a), c.z + .10 + .04 * np.sin(8 * a - 12 * t) * a]), (0, .2, 1))
        cam((lerp(-1.0, .20, u), lerp(-1.15, -.75, u), lerp(1.75, 1.50, u)), (0, 1.3, 1.42), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


BACK = [(-162, 60), (-166, 56), (-169, 51.5), (-170.5, 47), (-169, 45.2), (-166, 46), (-163, 50), (-162, 55), (-162, 60)]


def loopline(E, r=1.014, n=120, w=.012):
    q = np.linspace(0, 1, len(BACK))
    pt = lambda k: Vector(G.unit(np.interp(k, q, [p[0] for p in BACK]), np.interp(k, q, [p[1] for p in BACK]))) * r
    Pp = np.array([pt(i / (n - 1)) for i in range(n)])
    for _ in range(6):
        Pp[1:-1] = (Pp[:-2] + 2 * Pp[1:-1] + Pp[2:]) / 4
    D_ = W.Dots(n, (.75, .72, .30), .5, "g_lp", E)
    return (lambda k: D_.set(Pp, np.where(np.arange(n) <= k * (n - 1) + .5, w, 0.))), Pp


def s_line(S, T):
    """He flew almost two thousand kilometres... then he came back. On the globe a pale line leaves Alaska to the south, slows, bends, and runs all the way home."""
    P.air("nite27", 1.2, (0, 4, 1))
    st = O.stars(400, 90)
    E = G.earth((0, 4.2, .6), 3.0, air=None)
    f, Pp = loopline(E, w=.0085)
    B = P.Bird(.24, "fly", tag=False, scarf=False, flag=False)
    B.E.parent = E
    K.light("AREA", (-3.2, -1.5, 4.6), 330, (1, .84, .55), 2., (0, 4, 2)).visible_glossy = False
    K.light("AREA", (3.6, 1.0, 2.4), 120, (.55, 1, .75), 1.6, (0, 4, 2)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .02, .95)) * .985
        f(k)
        i = k * 119
        p = Vector(Pp[int(i)]).lerp(Vector(Pp[min(119, int(i) + 1)]), i % 1)
        d = Vector(Pp[min(119, int(i) + 4)]) - Vector(Pp[max(0, int(i) - 3)])
        n = p.normalized()
        d = (d - n * d.dot(n)).normalized()
        B.E.location = n * 1.045
        B.E.rotation_euler = Matrix((d.cross(n) * -1, -d, n)).transposed().to_euler()
        B.set(t, 10., .9)
        G.aim(E, -166, lerp(53, 50, math.sin(PI * u)), (0, -1, .40))
        cam((lerp(.7, -.4, u), lerp(-.45, -.25, u), lerp(2.6, 2.9, u)), (0, 1.7, 1.75), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_whole(S, T):
    """Went back? All that way?! Burghi's face pops up behind the globe like the sun over Alaska, both claws on the ball."""
    P.air("nite27", 1.2, (0, 2, 1.4))
    st = O.stars(400, 90)
    E = G.earth((0, 1.9, .80), .85, air=None)
    f, Pp = loopline(E, 1.02, w=.018)
    f(1)
    b = P.burghi()
    P.key(.6, (0, 1.8, 1.3))

    def anim(t, lt, u):
        st(t)
        G.aim(E, -166 + 8 * math.sin(lt), 40, (0, -1, .35))
        k = ease(seg(u, .02, .22))
        bu(T, t, lt, b, .0, 2.55, .0, z=lerp(-.4, .86, k) + .02 * math.sin(8 * lt), look=(.3 * math.sin(4 * lt), lerp(-.7, .0, seg(u, .45, .55))), wide=1, brow=-.9, tilt=.12 * math.sin(4 * lt), arms=(1.5, 1.5), blink=lt - 1.0)
        cam((lerp(.75, -.35, u), lerp(-.75, -.55, u), lerp(1.45, 1.80, u)), (0, 2.0, 1.50), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_clock(S, T):
    """Fifty-seven hours in the air: a big station clock hangs in the rain clouds, its hands race round and round; under it the brass number climbs to 57."""
    P.air("stor27", 1.2, (0, 2, 1.5))
    cl = P.Clouds(16, 57, x=(1.5, 14), y=(5, 30), z=(-2, 6), s=(.9, 2.2), m=K.pbr("g_dcl", (.24, .25, .19), .95, sss=.3, bump=.7, bscale=2.2))
    E = K.empty("clk", (0, 2.2, 1.95))
    K.prim("cylinder", "ck", O.BRASS(), E, rot=(PI / 2, 0, 0), radius=.80, depth=.22, vertices=100, bevel=.03)
    K.prim("cylinder", "ck", O.IVOR(), E, loc=(0, -.115, 0), rot=(PI / 2, 0, 0), radius=.71, depth=.02, vertices=100)
    for i in range(12):
        a = PI * i / 6
        K.prim("cube", "ck", G.INK(), E, loc=(.60 * math.sin(a), -.130, .60 * math.cos(a)), rot=(0, a, 0), scale=(.018, .004, .06 if i % 3 == 0 else .032), size=2)
    H1, H2 = K.empty("h1", (0, -.14, 0), E), K.empty("h2", (0, -.15, 0), E)
    K.prim("cube", "ck", G.INK(), H1, loc=(0, 0, .17), scale=(.026, .005, .22), size=2, bevel=.004)
    K.prim("cube", "ck", P.RUST(), H2, loc=(0, 0, .25), scale=(.014, .005, .32), size=2, bevel=.004)
    K.prim("cylinder", "ck", O.BRASS(), E, loc=(0, -.16, 0), rot=(PI / 2, 0, 0), radius=.05, depth=.03, vertices=30)
    K.tube("ck", [(0, 0, .8), (0, 0, 4)], .03, O.BRASS(), E)
    m = K.pbr("g_num", (1, .46, .05), .35, .0, emit=(1, .40, .03), es=.35, coat=.5)
    NU = [V.digits(str(i), m, .75, .05, .010, None, (0, 1.95, .38)) for i in range(0, 58, 3)]
    P.key(.7, (0, 2, 1.5))
    rn = P.Rain(300, ((-3, 3), (-1, 6), (-1, 5)))

    def anim(t, lt, u):
        cl.set(t, .8)
        rn.set(t, (2, 0, -7))
        k = ease(seg(u, .04, .80))
        H1.rotation_euler.y, H2.rotation_euler.y = 2 * PI * 57 / 12 * k, 2 * PI * 57 * k
        E.rotation_euler.y = .05 * math.sin(2 * t)
        for i, o in enumerate(NU):
            o.hide_render = i != int(round(19 * k))
        cam((lerp(-1.2, .55, u), lerp(-1.6, -1.35, u), lerp(.85, 1.45, u)), (0, 2.1, 1.42), 20, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_prints(S, T):
    """...and he landed where he had begun: in the mud there are still his own old foot prints; his wet feet come down exactly in them."""
    h = P.mudflat("dusk27", 1., seed=22)
    gr = next(o for o in bpy.data.objects if o.name.startswith("mud"))
    K.prim("cube", "mdf", P.MUD(), None, loc=(0, 1.0, .02), scale=(1.6, 1.0, .045), size=2, bevel=.04)
    dk = mat("g_prt", (.045, .026, .014), .2, coat=.6)

    def foot(x, y, r):
        e = K.empty("ft", (x, y, .0665))
        e.rotation_euler.z = r
        for a in (-.6, 0, .6):
            K.tube("ft", [(0, 0, 0), (.13 * math.sin(a), -.13 * math.cos(a), 0)], .011, dk, e, [1.4, .8]).scale.z = .25
    for i in range(7):
        foot((-.09 if i % 2 else .09), .95 - .0 + .19 * i - .0, 0)
        foot(-.72 + (.07 if i % 2 else -.07) + .02 * i, .35 + .2 * i, .1)
    B = P.Bird(1.35, "stand", (0, 1.0, 0), 0, scarf=False, tag=False, flag=False, seed=5)
    D_ = W.Dots(90, (.45, .40, .22), .1, "spl")
    q = np.random.default_rng(5).random((90, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .42))
        B.E.location.z = lerp(1.1, .065, k)
        B.set(t, look=(0, -.5), nod=.25 + .15 * seg(u, .5, .7), brow=-1, crouch=.6 * math.exp(-((u - .46) / .07) ** 2) + .25 * seg(u, .6, .8), blink=(lt - 1.6) if u > .6 else 9, wide=-.2)
        j = max(0, u - .42) * 3.2
        a = 2 * PI * q[:, 0]
        D_.set(np.column_stack([.6 * j * np.cos(a) * q[:, 1], .95 + .6 * j * np.sin(a) * q[:, 1], .08 + 1.2 * j * q[:, 2] - 1.8 * j * j]), .010 * q[:, 3] * (0 < j < .75))
        cam((lerp(-.80, .35, u), lerp(-.75, -.60, u), lerp(.40, .72, u)), (0, .95, lerp(.50, .60, u)), 18, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_sofa(S, T):
    """If I were he, I would have bought a sofa. High in the calm above the storm a bottle green sofa stands on a cloud; Burghi, feet... wheel up, a cup, a blanket."""
    P.air("sout27", 1.05, (0, 2, 1))
    P.sun((9, 150, 28), 7.)
    P.stormwall(9, 40, 3.5, 90, 3, -3.2, s=(1.4, 3.), m=P.CLOU())
    P.stormwall(2.2, 9, .6, 26, 4, -1.35, s=(.9, 1.5), m=P.CLOU())
    c = mat("g_sof", (.022, .165, .105), .75, bump=.4, bscale=60, sss=.05)
    E = K.empty("sof", (0, 1.7, .05))
    K.prim("cube", "so", c, E, loc=(0, 0, .28), scale=(1.05, .42, .16), size=2, bevel=.08)
    K.prim("cube", "so", c, E, loc=(0, .40, .62), rot=(-.12, 0, 0), scale=(1.05, .13, .42), size=2, bevel=.10)
    for s in (-1, 1):
        K.prim("cube", "so", c, E, loc=(s * 1.06, -.02, .46), scale=(.15, .44, .30), size=2, bevel=.11)
        K.prim("cube", "so", c, E, loc=(s * .47, -.05, .47), scale=(.45, .38, .09), size=2, bevel=.07)
        K.prim("cylinder", "so", O.WOOD(1), E, loc=(s * .92, -.30, .07), radius=.035, depth=.14, vertices=24)
    K.prim("cube", "so", P.SAFF(), E, loc=(-.78, .12, .74), rot=(-.4, .25, 0), scale=(.20, .07, .20), size=2, bevel=.06)
    b = P.burghi()
    cu = P.cup((0, 0, 0), 1.0)
    P.key(.6, (0, 1.6, .8))

    def anim(t, lt, u):
        r = math.sin(2 * lt)
        bu(T, t, lt, b, 0, 0, 0, look=(.3, .3), wide=-.2, brow=.8, tilt=.06 * r, nod=-.12, arms=(1.1, 1.9), blink=lt - .8)
        b.location, b.rotation_euler = (.62, 1.42, .36 + .010 * r), (0, -1.02, 0)
        bpy.context.view_layer.update()
        cu.location, cu.rotation_euler = O.claw(1) + Vector((-.02, -.04, .02)), (0, .05 * r, .6)
        cam((lerp(-1.2, .55, u), lerp(-1.7, -1.35, u), lerp(1.45, 1.15, u)), (.0, 1.6, .72), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_eat(S, T):
    """He ate for eleven days: a long row of eleven clams in the mud; clack, clack, clack, one after the other is empty; the bird walks along and grows round."""
    h = P.mudflat("mud27", 1., seed=23)
    P.sun((-9, 130, 13), 7.)
    CM = [P.clam(None, (-2.0 + .40 * i, .85, .07), 1.5, .2 * (-1) ** i, .16, ((.62, .40, .17), (.40, .20, .07), (.70, .52, .28))[i % 3]) for i in range(11)]
    HI = [[e for e in O.under(c) if e.name.startswith("clh")] for c in CM]
    B = P.Bird(1.15, "stand", (0, 1.05, 0), .75, scarf=False, tag=False, flag=False, seed=5)

    def anim(t, lt, u):
        x = u * 11.2
        i = int(x)
        n = math.sin(PI * (x % 1)) ** 2
        B.E.location.x = lerp(-1.75, 2.2, u) + .35
        B.set(t, nod=.45 + .62 * n, look=(0, -.6), jaw=1 - n, crouch=.5 * n, fat=lerp(.75, 1.62, u), walk=x * 1., wide=.4, brow=.4, wind=0)
        for j, hh in enumerate(HI):
            k = ease(seg(x, j + .4, j + .7))
            for e, s in zip(hh, (1, -1)):
                e.rotation_euler.x = -s * -1 * (.08 + .62 * k)
        cam((lerp(-1.7, .9, u), lerp(-1.15, -1.0, u), lerp(.65, .85, u)), (lerp(-1.0, 1.2, u), 1.0, .48), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_again(S, T):
    """...and then he tried again. And he arrived! He runs at us over the shining mud, jumps, and shoots over our heads into the sun."""
    h = P.mudflat("sout27", 1.05, seed=24)
    P.sun((0, 150, 14), 10.)
    B = P.Bird(1.5, "fly", loc=(0, 6, .6), scarf=False, tag=False, flag=False, seed=5)
    D_ = W.Dots(160, (.60, .52, .28), .15, "spl")
    q = np.random.default_rng(8).random((160, 5))

    def anim(t, lt, u):
        k = ease(seg(u, .0, 1.))
        z = lerp(.62, 2.35, seg(u, .45, 1.) ** 1.3)
        y = lerp(9.5, .9, u ** .9)
        B.E.location = (.25 * math.sin(3 * u), y, z)
        B.E.rotation_euler = (-.45 * seg(u, .4, .6), .10 * math.sin(3 * lt), 0)
        B.set(t, 13., 1.15, brow=-.5, wide=.5, blink=9)
        for e, _, s in B.L:
            e.rotation_euler.x = lerp(-1.3 + .6 * math.sin(18 * lt + PI * (s > 0)), 0, seg(u, .45, .6))
        g = (q[:, 0] + 2.4 * lt) % 1
        a = 2 * PI * q[:, 1]
        D_.set(np.column_stack([.5 * g * np.cos(a) * q[:, 2], y + .7 * g + .3 * g * np.sin(a), .04 + 1.2 * g * q[:, 3] - 1.4 * g * g]), .014 * q[:, 4] * (u < .5))
        cam((lerp(-.9, .3, u), lerp(-1.7, -1.4, u), lerp(.55, .95, u)), (0, lerp(5, 1.5, u), lerp(.85, 1.95, u)), 20, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_row(S, T):
    """Did you hear, B6? Beat! Beat! Burghi stands up in his seat like the cox of a rowing boat, a paper... a brass horn at his mouth; Ziad beats time on the hatch."""
    P.air("stor27", 1.35, (0, 2.4, 3))
    sea = P.Sea(-3.2)
    cl = P.Clouds(14, 61, x=(3.5, 24), y=(5, 60), z=(-1.5, 9), s=(1.2, 3.2), m=K.pbr("g_dcl", (.24, .25, .19), .95, sss=.3, bump=.7, bscale=2.2))
    A_ = P.Ride()
    P.key(1.)
    rn = P.Rain(600, ((-5, 5), (-2, 8), (0, 6)))
    H = K.empty("hrn", (0, 0, 0))
    V.lathe("hn", [(.018, 0), (.024, .02), (.030, .10), (.050, .20), (.10, .30), (.15, .35), (.145, .35), (.09, .29), (.040, .19), (.018, .10)], O.BRASS(), H, n=50)

    def anim(t, lt, u):
        sea.set(t, 5., .4)
        cl.set(t, 9.)
        rn.set(t, (0, 11, -3))
        s = math.sin(9 * t)
        A_.set(T, t, lt, 9., 1.15, .12 * math.sin(2.6 * t), pitch=-.10, hop=.12 + .06 * abs(s), bk=dict(look=(0, -.1), wide=.8, brow=-.7, nod=.10 * s, arms=(2.5 + .4 * s, 2.0), blink=9),
               zk=dict(yaw=.0, pitch=.05 + .06 * s, brows=-.4), zh=((.32, -.34, 1.02 + .08 * max(0, s), -.8, .7), (-.32, -.34, 1.02 + .08 * max(0, -s), -.8, .7)))
        bpy.context.view_layer.update()
        m = bpy.data.objects["b_mouth"].matrix_world
        d = (m.to_3x3() @ Vector((.25, -1, .05))).normalized()
        H.location, H.rotation_euler = m.translation + d * .02, d.to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.5, .35, u), lerp(-.35, -.05, u), lerp(3.15, 3.75, u)), (0, 2.3, 3.36), 20, roll=.09 * math.sin(2.4 * lt))
        return {}
    return anim


def s_tear(S, T):
    """The wall tears: a crack of gold, cloud rolls to the left and to the right, a road of light falls on the sea; the bird shoots through."""
    P.air("sout27", 1.0, (0, 10, 2))
    P.sun((0, 160, 14), 13.)
    sea = P.Sea(-3.2)
    C_ = P.stormwall(24, 60, 30, 190, 7, s=(2.2, 4.4))
    A_ = P.Ride(loc=(0, 6, 1.4))
    K.light("AREA", (0, 40, 16), 9000, (1, .74, .34), 9., (0, 6, 1))
    P.key(.6, (0, 7, 1.5))

    def anim(t, lt, u):
        sea.set(t, -6., .12)
        k = ease(seg(u, .02, .75))
        for i, (o, p, r) in enumerate(C_):
            s = 1 if p.x > 0 else -1
            o.location = p + Vector((s * (2 + 19 * k * (1.1 - .3 * abs(p.x) / 30)), -2 * k, .3 * math.sin(t + i)))
        A_.set(T, t, lt, 8., 1.05, .08 * math.sin(2 * t), yaw=PI, bk=dict(arms=(2.8, 2.8), look=(0, .3)))
        A_.S.location.y += 7 * k
        cam((lerp(-1.6, .9, u), lerp(-1.2, .5, u), lerp(1.2, 2.7, u)), (0, 14, lerp(2.4, 2.6, u)), 19, roll=lerp(.10, -.04, u))
        return {}
    return anim
