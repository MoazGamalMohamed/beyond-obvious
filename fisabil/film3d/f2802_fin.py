"""FILM 28, scene 2: a harbour in southern summer, December 1938; Marjorie finds a blue fin in a heap of fish.

Lines: 0 Z we are in the south of Africa; the year is 1938 | 1 B we are in December, and I melt! | 2 Z here the summer comes in December. This is Marjorie, she runs a small museum | 3 B why does she search in a heap of fish? | 4 Z she asked every sailor to call her when he finds something strange | 5 B a fin! blue! | 6 Z she said: the most beautiful fish I have ever seen | 7 B she has four legs! is it a fish or a chair? | 8 Z a metre and a half long, and nobody knows her name"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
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
SOURCES = [(0, 0, "Linda Hall Library"), (2, 2, "Linda Hall Library"), (4, 4, "Rhodes University"), (6, 6, "Wikipedia"), (7, 7, "Linda Hall Library"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_harbour)), dict(t0=w(0) - .3, f=live(s_globe)), dict(t0=w(1) - .3, f=live(s_melt)), dict(t0=g(1, .55), f=live(s_drip)), dict(t0=w(2) - .3, f=live(s_marj)), dict(t0=w(3) - .3, f=live(s_legs)),
            dict(t0=w(4) - .3, f=live(s_queue)), dict(t0=w(5) - .3, f=live(s_fin)), dict(t0=e(5) + .1, f=live(s_slide)), dict(t0=w(6) - .3, f=live(s_beauty)), dict(t0=w(7) - .3, f=live(s_four)), dict(t0=g(7, .62), f=live(s_chair)), dict(t0=w(8) - .3, f=live(s_tape))]


def port(k=1., ship=(1.5, 11.5), look="sout27", tgt=(0, 3, 1.), gulls=0):
    """A stone quay in the sun, the green trawler behind it, the sea."""
    P.air(look, k, tgt)
    sea = P.Sea(-.95, y=(5.6, 170))
    a = [[], [], []]
    q = random.Random(6)
    for j in range(16):
        x = -13 + (j % 2) * .35
        while x < 13:
            w = q.uniform(.55, 1.05)
            a[q.randrange(3)].append((x + w / 2, -2.6 + .52 * j, -.06 + q.uniform(-.008, .008), w / 2 - .012, .248, .06))
            x += w
    for i, c in enumerate(((.42, .30, .155), (.50, .37, .20), (.34, .245, .13))):
        P.Y.boxes("quy", a[i], mat("c_qu%d" % i, c, .75, bump=.5, bscale=9, coat=.12), None, 0, i + 1, .012)
    K.prim("cube", "quy", mat("c_qu2", (.34, .245, .13), .75), None, loc=(0, 5.62, -.55), scale=(13, .10, .50), size=2)
    for x in (-5.2, -1.6, 2.2, 5.8):
        V.lathe("bol", [(0, 0), (.15, 0), (.13, .06), (.10, .26), (.17, .32), (.17, .38), (.10, .42), (0, .43)], G.INK(), None, n=40).location = (x, 5.2, 0)
    TR = N.trawler((ship[0], ship[1], -1.1), 1.15, PI) if ship else None
    G_ = [H_.gull((0, 0, 0), 1.1) for _ in range(gulls)]

    def f(t):
        sea.set(t, .25)
        if TR:
            TR.location.z, TR.rotation_euler = -1.1 + .05 * math.sin(1.1 * t), (.02 * math.sin(1.3 * t), .012 * math.sin(.9 * t), PI)
        return G_
    return f


FCOL = (((.52, .34, .12), (.20, .11, .04)), ((.42, .44, .34), (.12, .17, .13)), ((.70, .42, .08), (.34, .13, .03)), ((.28, .33, .22), (.08, .10, .06)), ((.62, .55, .38), (.28, .20, .10)))


def heap(c=(0, 2.4), r=1.15, h=1.0, n=120, seed=1, hole=None):
    """A heap of fish on the quay. Returns [(empty, move, home, angle)]."""
    import aqua as AQ
    q = random.Random(seed)
    K.prim("ico_sphere", "hpc", mat("c_hpc", (.13, .10, .05), .5, coat=.5, bump=1., bscale=6), None, loc=(c[0], c[1], 0), scale=(r * .88, r * .80, h * .86), subdivisions=5)
    L_ = []
    for i in range(n):
        a, f = q.uniform(0, 2 * PI), q.random() ** .55
        z = h * math.sqrt(max(0, 1 - f * f)) * q.uniform(.94, 1.04) + .03
        p = (c[0] + r * f * math.cos(a), c[1] + r * .92 * f * math.sin(a), z)
        if hole and (Vector(p) - Vector(hole)).length < .30:
            continue
        F, mv = AQ.fish(None, *FCOL[i % 5], q.uniform(1.2, 2.0), i)
        F.location = p
        F.rotation_euler = (PI / 2 + q.uniform(-.5, .5) - .9 * f * math.sin(a), .8 * f * math.cos(a), q.uniform(0, 2 * PI))
        L_.append((F, mv, Vector(p), a))
    return L_


def hat(F):
    """A straw hat with a green ribbon for Marjorie."""
    m = K.pbr("c_str", (.74, .50, .17), .8, bump=.7, bscale=50)
    V.lathe("cht", [(.40, .02), (.40, .035), (.245, .055), (.235, .14), (.17, .20), (0, .215), (0, .20), (.22, .05), (.40, .02)], m, F.H, n=60).location = (0, .03, .335)
    K.prim("torus", "cht", mat("g_dgr", (.030, .20, .13), .4, coat=.7), F.H, loc=(0, .03, .40), scale=(1, 1, 1.6), major_radius=.240, minor_radius=.016, major_segments=60)
    return F


def book(par, loc=(0, -.36, .62), rot=(.5, 0, 0), s=1.):
    E = K.empty("nbk", loc, par)
    E.rotation_euler, E.scale = rot, (s,) * 3
    K.prim("cube", "nb", P.LEAT(), E, scale=(.13, .095, .012), size=2, bevel=.006)
    K.prim("cube", "nb", K.pbr("c_ppr2", (.86, .74, .50), .85), E, loc=(0, 0, .014), scale=(.122, .088, .006), size=2, bevel=.003)
    return E


def s_harbour(S, T):
    """Gulls; a bell; the sun on the water. The camera flies low over the quay between two gulls towards the green ship, whose net swings out a heap of fish."""
    f = port(1., (1.2, 9.6), gulls=5)
    hp = heap((-.6, 3.6), 1.1, .95, 90)
    q = [(-1.7, 1.2), (.5, .6), (1.7, 2.2), (-3.0, 3.2), (2.9, 4.0)]

    def anim(t, lt, u):
        for i, (gu, (x, y)) in enumerate(zip(f(t), q)):
            fly = max(0, lt - .35 * i - .3)
            H_.gull_walk(gu, t + i, 6, .3 * math.sin(t + i))
            gu[0].location = (x + .5 * fly * (-1) ** i, y + .3 * fly, .0 + .28 * fly * fly * (i < 3))
            gu[0].rotation_euler = (0, .3 * math.sin(14 * t + i) * (fly > 0) * (i < 3), -1.2 + 1.1 * i)
        cam((lerp(-3.0, .3, ease(u)), lerp(-2.2, .2, u), lerp(.45, 1.5, u)), (lerp(.4, -.2, u), 5, lerp(.8, .7, u)), 21, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_globe(S, T):
    """We are in the south of Africa. The globe turns and brings up Africa's southern tip; a small brass fish hook drops on the coast and a spark runs along it."""
    D.deep(.4, "green", 0) if False else P.air("nite27", .8, (0, 0, 0))
    O.stars(500, 4, 60.)
    E = G.earth((0, 3.2, 1.0), 1.05)
    K.light("AREA", (-3.4, -1.6, 4.4), 420, (1, .82, .52), 1.4, (0, 3.2, 1.))
    K.light("AREA", (3.6, 2., .6), 110, (.4, 1, .70), 1.4, (0, 3.2, 1.))
    p = K.empty("pin", (0, 0, 0))
    K.tube("pin", [(0, 0, 0), (0, -.10, .10), (0, -.12, .26)], .012, O.GOLD(), p)
    K.prim("uv_sphere", "pin", P.RUST(), p, loc=(0, -.12, .29), radius=.050, segments=30, ring_count=20)
    r_ = K.prim("torus", "rng", K.pbr("c_rng", (1, .6, .1), .4, emit=(1, .55, .08), es=1.2), None, rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.008, major_segments=60)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        G.aim(E, lerp(-70, 27.9, k), lerp(20, -33.0, k), (0, -1, .10))
        h = seg(u, .50, .62)
        p.location = (0, 2.14, lerp(2.4, 1.10, h * h))
        z_ = seg(u, .62, .90)
        r_.location, r_.scale = (0, 2.10, 1.10), (.2 + 2.6 * z_,) * 3
        r_.hide_render = not 0 < z_ < 1
        cam((lerp(1.6, -.2, ease(u)), lerp(-2.4, -.5, ease(u)), lerp(1.9, 1.25, u)), (0, 3.2, lerp(1.0, 1.05, u)), 25, roll=lerp(.16, -.04, u))
        return {}
    return anim


def s_melt(S, T):
    """We are in December... and I melt from this heat! Burghi under a tiny parasol, a fan in the other claw; oil drops run from his brow."""
    f = port(1.05, (3.4, 10.5))
    b = CO.burghi()
    U = R.many([(0, 0, 0)], L=.62) if False else None
    par = K.empty("prs", (0, 0, 0))
    V.lathe("pr", [(0, .16), (.12, .15), (.28, .09), (.38, 0), (.375, -.01), (.27, .075), (0, .145)], G.SAFF(), par, n=60, wave=.05, k=10)
    K.tube("pr", [(0, 0, .16), (0, 0, -.55)], .012, O.WOOD(1), par)
    sw = [K.prim("uv_sphere", "swt", K.pbr("c_oil", (.55, .28, .03), .05, coat=1., alpha=.9), None, radius=.02, segments=20, ring_count=14) for _ in range(7)]
    P.key(.5, (0, 1.2, 1.))

    def anim(t, lt, u):
        f(t)
        bu(T, t, lt, b, 0, 1.3, .1 + .1 * math.sin(1.4 * lt), z=-.02 - .03 * u, look=(.2 * math.sin(2 * lt), .5), brow=-.9, tilt=.10 * math.sin(1.6 * lt), arms=(1.0 + .5 * math.sin(11 * lt), 1.6), blink=lt - .9)
        par.location, par.rotation_euler = (.52, 1.12, 1.56 + .02 * math.sin(3 * t)), (.10, -.22 + .05 * math.sin(3 * t), t)
        for i, o in enumerate(sw):
            q = (lt * .7 + i * .37) % 1
            a = -1.1 + .37 * i
            o.location = (.31 * math.sin(a), 1.3 - .33 * math.cos(a), 1.32 - .55 * q * q)
            o.scale = (1, 1, 1.4)
        cam((lerp(-.75, .35, u), lerp(-1.5, -1.05, u), lerp(.95, 1.30, u)), (.06, 1.3, lerp(1.02, 1.08, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_drip(S, T):
    """From below: his ice cream cone gives up, the whole ball slides off and lands on a gull's head."""
    f = port(1., (-3.2, 10.5), gulls=1)
    b = CO.burghi()
    ck = K.pbr("c_ice", (.95, .70, .30), .35, coat=.6, sss=.5, bump=.3, bscale=9)
    c = K.empty("icn", (0, 0, 0))
    K.prim("cone", "icn", K.pbr("c_cne", (.55, .28, .07), .8, bump=.8, bscale=40), c, loc=(0, 0, -.12), rot=(PI, 0, 0), radius1=.075, radius2=.004, depth=.24, vertices=40)
    ball = K.prim("ico_sphere", "icn", ck, None, radius=.10, subdivisions=5)
    P.key(.5, (0, 1.2, 1.))

    def anim(t, lt, u):
        gu = f(t)[0]
        k = seg(u, .40, .62)
        bu(T, t, lt, b, .25, 1.5, -.15, look=(-.7, lerp(-.1, -.8, k)), wide=k, brow=lerp(.4, -1, k), arms=(1.55, .7), blink=lt - .4)
        c.location, c.rotation_euler = (-.33, 1.05, 1.02), (.1, -.25 * k, 0)
        a = ease(seg(u, .25, .42))
        ball.location = (lerp(-.33, -.45, a), lerp(1.05, .98, a), lerp(lerp(1.08, 1.05, a), .44, k * k))
        ball.scale = (1 + .5 * seg(u, .62, .68), 1 + .5 * seg(u, .62, .68), 1 - .5 * seg(u, .62, .68))
        H_.gull_walk(gu, t, 5 if u < .6 else 0, .4)
        gu[0].location, gu[0].rotation_euler.z = (-.45, 1.10, -.03 * seg(u, .62, .66)), .25
        cam((lerp(-1.3, -.9, u), lerp(-.55, -.35, u), lerp(.30, .50, u)), (-.12, 1.3, lerp(.95, .62, ease(seg(u, .3, .7)))), 20, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_marj(S, T):
    """Here summer comes in December. And this is Marjorie, who runs a small museum: straw hat, gold glasses, note book, she strides along the quay past the bollards as if the whole sea belonged to her; Ziad and Burghi trot behind."""
    f = port(1., (2.8, 9.8))
    M_ = hat(CO.folk("lady"))
    bk = book(M_.B)
    z = P.ziad((-1.3, 2.7, 0), -.9)
    b = CO.burghi()
    P.key(.45, (0, 1.4, 1.))

    def anim(t, lt, u):
        f(t)
        x = lerp(1.7, -.35, ease(seg(u, 0, .75)))
        st = lt * 7 * (u < .75)
        M_.R.location, M_.R.rotation_euler.z = (x, 1.35, .035 * abs(math.sin(st))), lerp(-1.0, -.05, ease(seg(u, .60, .80)))
        M_.pose(t, look=(.2, .1), brow=.3, yaw=.12 * math.sin(1.3 * t), lean=.10 * (u < .75), a=(.24, -.36, .60), b=(-.26, -.32, .74 + .04 * math.sin(16 * lt)), blink=lt - 2.0)
        bk.rotation_euler.x = .5 + .05 * math.sin(3 * t)
        z.location.x = lerp(1.4, -1.35, ease(seg(u, .05, .85)))
        zi(T, t, z, (.40, -.30, 1.25, -.6, .5), (-.34, -.10, .92, -.2, .6), 1, yaw=.2, brows=.4, blink=lt - 1.2)
        bu(T, t, lt, b, lerp(2.9, .95, ease(seg(u, .1, .95))), 1.75, -.5, look=(-.6, .2), brow=.2, arms=(1., 1.), roll_=0) if False else bu(T, t, lt, b, lerp(2.9, .95, ease(seg(u, .1, .95))), 1.75, -.5, look=(-.6, .2), brow=.2, arms=(1., 1.), blink=lt - 2.4)
        cam((lerp(1.0, -.7, u), lerp(-1.5, -1.15, u), lerp(.80, 1.25, u)), (lerp(.6, -.05, ease(u)), 1.7, lerp(1.0, .98, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_legs(S, T):
    """But why does she search in a heap of fish? Only her skirt and her boots look out of the heap; fish fly over her shoulder; Burghi ducks."""
    f = port(1., (-3.4, 10.4))
    hp = heap((.55, 2.5), 1.15, 1.10, 120, 2)
    M_ = hat(CO.folk("lady", (.35, 1.55, 0), PI))
    b = CO.burghi()
    import aqua as AQ
    fl = [AQ.fish(None, *FCOL[i % 5], 1.6, i) for i in range(6)]
    P.key(.45, (0, 1.6, 1.))

    def anim(t, lt, u):
        f(t)
        M_.pose(t, lean=1.02 + .08 * math.sin(6 * lt), a=(.22, -.55, .52 + .1 * math.sin(9 * lt)), b=(-.22, -.55, .52 - .1 * math.sin(9 * lt)))
        for i, (F, mv) in enumerate(fl):
            q = (lt * .85 + i / 6) % 1
            F.location = (.35 - (.6 + .16 * i) * 1.7 * q, 1.7 - 1.0 * q, .85 + 2.6 * q - 3.3 * q * q)
            F.rotation_euler = (5 * q, 7 * q + i, 3 * q)
            mv(t, 2)
        d = abs(math.sin(4.2 * lt))
        bu(T, t, lt, b, -.75, 1.35, .5, z=-.10 * d, look=(.7, .4), wide=.5, brow=-.4, arms=(1.5, 1.5), blink=lt - 1.3)
        cam((lerp(-.9, .10, u), lerp(-1.75, -1.35, u), lerp(1.55, 1.05, u)), (lerp(-.10, .0, u), 1.8, .78), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_queue(S, T):
    """She had asked every sailor to call her if he found something strange. A row of sailors, each proud of his find: a boot, a starfish as big as a plate, a teapot, a crab on the head; Marjorie walks along the row and ticks."""
    f = port(1., None)
    import aqua as AQ
    L_ = [CO.folk(k, (-1.35 + .92 * i, 2.35 + .12 * (i % 2), 0), .1 * (1 - i), s) for i, (k, s) in enumerate((("clerk1", 1.), ("mason", .98), ("miner2", 1.), ("mason", 1.)))]
    IT = [K.empty("it%d" % i, (0, 0, 0)) for i in range(4)]
    K.tube("itb", [(0, .02, .20), (0, .02, .06), (0, -.05, .0), (0, -.17, .0)], .055, P.LEAT(), IT[0], [1.1, 1, 1, .8])
    for i in range(5):
        a = i * 2 * PI / 5 + PI / 2
        K.tube("its", [(0, 0, 0), (.09 * math.cos(a), -.01, .09 * math.sin(a)), (.18 * math.cos(a), 0, .18 * math.sin(a))], .035, P.RUST(), IT[1], [1.3, 1, .35])
    V.lathe("itt", [(0, 0), (.07, 0), (.105, .05), (.10, .12), (.05, .16), (.02, .17), (.02, .19), (0, .20)], O.BRASS(), IT[2], n=50)
    K.tube("itt", [(.09, 0, .06), (.15, 0, .10), (.17, 0, .16)], .016, O.BRASS(), IT[2])
    c, mv = AQ.crab(None, (.62, .20, .05), .9)
    M_ = hat(CO.folk("lady", (0, 1.2, 0), PI * .8))
    bk = book(M_.B)
    P.key(.45, (0, 2., 1.))

    def anim(t, lt, u):
        f(t)
        for i, F in enumerate(L_):
            h = .80 + .22 * ease(seg(u, .12 * i, .12 * i + .15))
            x, y = F.R.location.x, F.R.location.y
            F.pose(t + i, look=(.5 * math.sin(t + i), .1), brow=.4, nod=-.05, bob=.02 * abs(math.sin(5 * lt + i)), a=(.13, -.42, h) if i < 3 else (.30, -.2, 1.35), b=(-.13, -.42, h) if i < 3 else None, blink=lt - .6 - .5 * i)
            if i < 3:
                IT[i].location, IT[i].rotation_euler = (x, y - .48, h + (.06 if i != 1 else .16)), (0, .12 * math.sin(3 * t + i), .2)
        c.location = (L_[3].R.location.x, L_[3].R.location.y, 1.48)
        mv(t, 1.)
        X = lerp(-1.35, 2.05, ease(u))
        M_.R.location = (X, 1.45, .03 * abs(math.sin(7 * lt)))
        M_.R.rotation_euler.z = lerp(-PI + .5, -PI + .9, u)
        M_.pose(t, yaw=-.25, nod=.1 * math.sin(5 * lt), a=(.22, -.34, .62), b=(-.18, -.36, .74 + .05 * math.sin(20 * lt)))
        cam((lerp(-2.1, .75, ease(u)), lerp(-.55, -.45, u), lerp(1.55, 1.25, u)), (lerp(-.75, .55, ease(u)), 2.2, 1.0), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fin(S, T):
    """Ziad... there is a fin. Blue! Between brown and grey fish one deep blue fin on a stalk stands straight up; the sun runs over it; Burghi's eye comes from below into the picture."""
    f = port(.95, None)
    hp = heap((0, 2.5), 1.2, 1.05, 130, 3, hole=(-.05, 2.1, 1.0))
    F, act = CO.cola(None, 1.9)
    b = CO.burghi()
    lm = K.light("AREA", (-1.6, .6, 2.4), 40, (1, .86, .55), .4, (0, 2.2, 1.1))

    def anim(t, lt, u):
        f(t)
        F.location, F.rotation_euler = (-.30, 2.28, .82), (PI - .35, .10, .35)
        act(1.0, .1, .10 * math.sin(2.2 * lt), 0)
        lm.location.x = lerp(-2.0, 1.4, u)
        k = ease(seg(u, .35, .6))
        bu(T, t, lt, b, .62, 1.55, -.55, z=lerp(-.75, -.12, k), look=(-.8, .3), wide=1, brow=.8, arms=(.8, .8), blink=lt - 1.9)
        cam((lerp(-1.1, -.10, ease(u)), lerp(.10, -.05, u), lerp(1.75, 1.45, u)), (lerp(-.15, .10, u), 2.25, lerp(1.10, 1.13, u)), 24, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_slide(S, T):
    """The heap slides away to all sides like a curtain; there she lies: deep blue, cream spots, gold eyes, in the full sun."""
    f = port(1., (2.6, 10.6))
    hp = heap((0, 2.5), 1.25, 1.0, 130, 4)
    core = bpy.data.objects["hpc"]
    F, act = CO.cola(None, 2.4)
    tb = K.prim("cube", "crt", O.WOOD(1), None, loc=(0, 2.45, .20), scale=(1.25, .42, .20), size=2, bevel=.02)
    K.light("AREA", (-1.4, .2, 3.), 70, (1, .85, .52), .6, (0, 2.4, .8))

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .10, .62))
        core.scale = (1.1 * (1 - k) + .01, 1.0 * (1 - k) + .01, .86 * (1 - k) + .01)
        for i, (o, mv, p, a) in enumerate(hp):
            q = ease(seg(u, .06 + .0015 * i, .55 + .0015 * i))
            o.location = (p.x + 2.0 * q * math.cos(a) * (1 + .3 * math.sin(i)), p.y + 1.6 * q * math.sin(a) - .4 * q, lerp(p.z, .08 + .03 * (i % 3), min(1, 1.5 * q)))
        F.location, F.rotation_euler = (0, 2.40, .74), (-.42, -.03, .08)
        act(.6 + .25 * lt, .12, .15, 0, (.2, .4))
        cam((lerp(.9, -.35, ease(u)), lerp(-.9, -.2, u), lerp(1.2, 1.75, u)), (0, 2.35, lerp(.75, .72, u)), 22, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_beauty(S, T):
    """She said: the most beautiful fish that I have seen in my life. Marjorie, hands clasped, glasses full of light, sees nothing but her; Ziad smiles beside."""
    f = port(1., (-2.8, 10.2))
    F, act = CO.cola(None, 2.2)
    K.prim("cube", "crt", O.WOOD(1), None, loc=(0, 1.45, .12), scale=(1.2, .40, .12), size=2, bevel=.02)
    K.prim("cube", "crt", O.WOOD(1), None, loc=(-.3, 2.35, .07), scale=(1.1, .35, .07), size=2, bevel=.02)
    M_ = hat(CO.folk("lady", (.12, 2.25, .14), 0))
    z = P.ziad((-.85, 2.35, .14), .25)
    q = np.random.default_rng(1).random((60, 4))
    SP = W.Dots(60, (1, .78, .30), 1.6, "gli")
    P.key(.45, (0, 2., 1.))

    def anim(t, lt, u):
        f(t)
        F.location, F.rotation_euler = (0, 1.42, .54), (-.55, -.02, .05)
        act(.6 + .2 * lt, .1, .1, 0, (.1, .8))
        h = 1.02 + .02 * math.sin(3 * t)
        M_.pose(t, look=(0, -.6), wide=.8, brow=.8, nod=.12, tilt=.12 * math.sin(1.4 * t), a=(.06, -.30, h), b=(-.06, -.30, h), blink=lt - 1.5)
        zi(T, t, z, (.34, -.40, 1.10, -.5, .5), (-.30, -.12, .95, -.3, .6), 1, yaw=.25, pitch=.12, brows=.4, blink=lt - 2.1)
        SP.set(np.column_stack([-1.1 + 2.2 * q[:, 0], 1.05 + .3 * q[:, 1], .45 + .45 * q[:, 2]]), .011 * np.maximum(0, np.sin(5 * lt * (.5 + q[:, 3]) + 9 * q[:, 1])) ** 6)
        cam((lerp(-.65, .55, u), lerp(-1.05, -.75, u), lerp(1.55, 1.35, u)), (lerp(-.15, .05, u), 1.9, lerp(.95, 1.02, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_four(S, T):
    """She has four legs! Burghi counts: he lifts one fin on its stalk after the other with a claw; it falls back, flop."""
    f = port(1., (3.2, 10.2))
    F, act = CO.cola(None, 2.3)
    b = CO.burghi()
    for x in (-.75, .75):
        K.prim("cube", "trs", O.WOOD(1), None, loc=(x, 1.42, .42), scale=(.05, .34, .42), size=2, bevel=.01)
    P.key(.5, (0, 1.4, 1.))

    def anim(t, lt, u):
        f(t)
        F.location, F.rotation_euler = (0, 1.42, 1.18), (.10, 0, 0)
        act(2.1 * lt, .05, 1.3, 0, (.3, .3), f=2.1)
        x = lerp(-.52, .42, ease(seg(u, .05, .9)))
        bu(T, t, lt, b, x, .95, .0, z=-.28, look=(.1, .9), wide=.7, brow=.5, tilt=.1 * math.sin(5 * lt), arms=(1.3 + .4 * math.sin(6 * lt), 1.3 - .4 * math.sin(6 * lt)), blink=lt - 1.0)
        cam((lerp(-.9, .6, u), lerp(-1.75, -1.55, u), lerp(.55, .85, u)), (lerp(-.15, .1, u), 1.4, .98), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_chair(S, T):
    """...is this a fish, or a chair? He sits on her as on a sofa, one wheel over the other, with a small cup of tea; her eye rolls up to him."""
    f = port(1., (-3.0, 10.2))
    F, act = CO.cola(None, 2.5)
    b = CO.burghi()
    c = P.cup((0, 0, 0), .8)
    P.key(.5, (0, 1.4, 1.))

    def anim(t, lt, u):
        f(t)
        k = seg(u, .0, .22)
        F.location, F.rotation_euler = (0, 1.5, .62 - .05 * math.sin(PI * seg(u, .2, .4))), (0, 0, .12)
        act(1.0, .05, .15, 0, (-.3, 1), brow=.9 * seg(u, .5, .6))
        bu(T, t, lt, b, .22, 1.42, .10, z=lerp(1.35, .62, k * k), look=(0, .1), brow=.7, tilt=-.12, arms=(.7, 1.45), blink=lt - .6)
        c.location = (.58, 1.12, lerp(2.2, 1.42, k * k) + .01 * math.sin(5 * t))
        cam((lerp(-.55, .25, u), lerp(-1.75, -1.35, u), lerp(1.05, 1.35, u)), (.02, 1.45, 1.05), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_tape(S, T):
    """A metre and a half long, and nobody knows her name. A yellow tape runs from her lip to her tail; Marjorie turns the pages of a thick book, faster and faster: empty pages; she shrugs."""
    f = port(1., (2.4, 10.4))
    F, act = CO.cola(None, 2.5)
    K.prim("cube", "crt", O.WOOD(1), None, loc=(0, 1.5, .10), scale=(1.35, .42, .10), size=2, bevel=.02)
    M_ = hat(CO.folk("lady", (.45, 2.35, 0), 0))
    z = P.ziad((-.55, 2.40, 0), 0)
    tp = K.pbr("c_tap", (.92, .62, .05), .5, coat=.3)
    n = 60
    o = K.mesh("tap", np.zeros((2 * n, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], tp, None)
    TI = [K.prim("cube", "tck", G.INK(), None, loc=(-1.25 + 2.5 * i / 15, 1.035, .225), scale=(.006, .002, .022 if i % 5 else .034), size=2) for i in range(16)]
    bk = K.empty("big", (.45, 1.98, 1.06))
    bk.rotation_euler = (.75, 0, 0)
    K.prim("cube", "bgb", mat("g_dgr", (.030, .20, .13), .4, coat=.7), bk, scale=(.27, .18, .014), size=2, bevel=.008)
    for s in (-1, 1):
        K.prim("cube", "bgb", K.pbr("c_ppr2", (.86, .74, .50), .85), bk, loc=(s * .13, 0, .024), rot=(0, s * -.06, 0), scale=(.125, .165, .012), size=2, bevel=.005)
    PG = []
    for i in range(3):
        p = K.empty("pg", (0, 0, .040), bk)
        K.prim("cube", "pg", K.pbr("c_ppr2", (.86, .74, .50), .85), p, loc=(.125, 0, 0), scale=(.122, .160, .002), size=2)
        PG.append(p)
    P.key(.45, (0, 1.8, 1.))

    def anim(t, lt, u):
        f(t)
        F.location, F.rotation_euler = (0, 1.5, .52), (-.55, 0, .03)
        act(.8, .05, .1, 0, (.1, .6))
        k = ease(seg(u, .05, .42))
        s = np.linspace(-1.25, lerp(-1.25, 1.25, k), n)
        A.put(o, np.stack([np.repeat(s, 2), np.full(2 * n, 1.045), np.tile([.185, .265], n)], -1))
        for i, c in enumerate(TI):
            c.hide_render = c.location.x > lerp(-1.25, 1.25, k)
        for i, p in enumerate(PG):
            p.rotation_euler.y = -PI * ((lt * (1 + 1.4 * u) + i / 3) % 1)
        h = ease(seg(u, .80, .92))
        M_.pose(t, look=(0, lerp(-.8, .1, h)), brow=lerp(-.2, -.8, h), nod=lerp(.22, 0, h), yaw=-.3 * h, a=(lerp(.20, .42, h), -.36, lerp(.98, 1.02, h)), b=(lerp(-.20, -.42, h), -.36, lerp(.98, 1.02, h)), blink=lt - 1.9)
        zi(T, t, z, (.30, -.36, 1.05, -.5, .5), (-.40, -.36, 1.08, -.6, .5), 1, yaw=lerp(.05, .35, h), brows=.3, blink=lt - 1.1)
        cam((lerp(-1.35, .35, ease(u)), lerp(-1.05, -.95, u), lerp(1.05, 1.70, u)), (lerp(-.5, .02, ease(u)), 1.8, lerp(.55, .92, u)), 22, roll=lerp(-.08, .04, u))
        return {}
    return anim
