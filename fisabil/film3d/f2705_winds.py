"""FILM 27, scene 5: the office of winds. He waits for the storm to pass and rides on the wind behind it. The thirteenth of October: take-off."""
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
SOURCES = [(0, 0, "USGS"), (2, 2, "NWF"), (4, 4, "USGS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_office)), dict(t0=w(0) - .3, f=live(s_waits)), dict(t0=w(1) - .3, f=live(s_good)), dict(t0=g(1, .50), f=live(s_fishy)), dict(t0=w(2) - .3, f=live(s_storm)), dict(t0=g(2, .52), f=live(s_behind)),
            dict(t0=w(3) - .3, f=live(s_tail)), dict(t0=g(3, .46), f=live(s_dryer)), dict(t0=w(4) - .3, f=live(s_date)), dict(t0=e(4) + .15, f=live(s_run)), dict(t0=w(5) - .3, f=live(s_belts)), dict(t0=w(6) - .3, f=live(s_flew)),
            dict(t0=w(7) - .3, f=live(s_ask)), dict(t0=w(8) - .3, f=live(s_none))]


WC = ((.92, .46, .06), (.10, .52, .34), (.62, .165, .040), (.86, .68, .34), (.030, .26, .18), (.42, .50, .14))


def winds(n, start, seed=1, w=.045, L=2.4):
    """Winds as bands of cloth. start(i) -> point; they fly out to the front, up and round. f(t, k(i))."""
    q = np.random.default_rng(seed).random((n, 6))
    R_ = [P.ribbon(70, w * (.7 + .8 * q[i, 0]), mat("g_w%d" % (i % 6), WC[i % 6], .6, sss=.1, coat=.2)) for i in range(n)]

    def f(t, k):
        for i, (o, put) in enumerate(R_):
            kk = k(i)
            o.hide_render = kk <= .01
            if kk <= .01:
                continue
            a = np.linspace(0, 1, 70)[:, None]
            s = np.array(start(i), float)
            d = np.array((2.2 * (q[i, 1] - .5), -1.2 - .5 * q[i, 2], .9 * (q[i, 3] - .3)))
            v = a * kk * L * (.7 + .5 * q[i, 4])
            wv = np.column_stack([.28 * np.sin(3.1 * v[:, 0] - 3.5 * t + 6 * q[i, 5]), .10 * np.cos(2.3 * v[:, 0] - 3 * t), .24 * np.sin(2.6 * v[:, 0] - 4 * t + 9 * q[i, 1])]) * np.minimum(1, v * 1.4)
            Pq = s + d * v + wv
            put(Pq, np.column_stack([.6 * np.sin(4 * a[:, 0] - 3 * t + i), .2 + 0 * a[:, 0], np.cos(4 * a[:, 0] - 3 * t + i)]))
    return f


def wall(k=1., seed=1, y=2.7, look="mud27", tgt=(0, .8, 1.1)):
    """The office: a wall of small brass-fronted drawers with walnut frames, floor, a round window."""
    P.air(look, .5 * k, tgt)
    O.parquet(-4, y + .2, 6)
    E = O.drawers(None, 10, 4.8, .46, .30, seed, (), 0, open_=.22)
    E.location = (0, y, 0)
    for o in O.under(E):
        if o.name.startswith("dw"):
            o.data.materials[0] = K.pbr("g_wdr", (.46, .165, .035), .35, coat=.6, bump=.3, bscale=9, col2=(.62, .30, .07), cscale=1.1)
    for x in (-1.9, 1.9):
        O.lamp((x, 1.4, 2.7), 1.1, 40 * k)
    K.light("AREA", (-2.4, -2.4, 3.4), 190 * k, (1, .84, .56), 1.8, tgt).visible_glossy = False
    K.light("AREA", (2.8, -1.2, 2.4), 80 * k, (.60, 1, .78), 1.6, tgt).visible_glossy = False


def s_office(S, T):
    """The office of winds: a wall of drawers; one after the other springs open, and out of each flies its own wind, a band of colour, whistling, humming, roaring."""
    wall()
    q = random.Random(5)
    PS = [(-2.07 + .46 * q.randint(0, 9), 2.40, .15 + .30 * q.randint(1, 8)) for _ in range(15)]
    f = winds(15, lambda i: PS[i], 2, .055)
    D_ = []
    for x, y, z in PS:
        e = K.empty("dr", (x, 2.66, z))
        K.prim("cube", "dr", O.BRASS(), e, loc=(0, -.03, 0), scale=(.205, .02, .125), size=2, bevel=.012)
        K.prim("cube", "dr", O.WOOD(2), e, loc=(0, .10, -.10), scale=(.19, .12, .01), size=2)
        D_.append(e)

    def anim(t, lt, u):
        k = lambda i: ease(seg(u, .05 + .045 * i, .30 + .045 * i))
        for i, e in enumerate(D_):
            e.location.y = 2.66 - .30 * ease(seg(u, .02 + .045 * i, .10 + .045 * i))
        f(t, k)
        cam((lerp(-1.5, .6, u), lerp(-1.2, -.9, u), lerp(1.0, 1.7, u)), (lerp(-.3, .1, u), 2.2, lerp(1.35, 1.25, u)), 20, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_waits(S, T):
    """Before take-off he waits for the wind, like every pilot. Ziad with one wet finger up; next to him on a stool B6, his bill up in the same way; bands of wind stream round them."""
    wall(1., 3)
    PS = [(2.6, 1.6 + .2 * i, .8 + .28 * i) for i in range(5)]
    q = np.random.default_rng(9).random((6, 3))
    R_ = [P.ribbon(80, .05 * (.7 + q[i, 0]), mat("g_w%d" % i, WC[i], .6, sss=.1, coat=.2)) for i in range(6)]
    z = P.ziad((-.42, 1.05, 0), .12)
    K.prim("cylinder", "stl", P.LEAT(), None, loc=(.50, 1.0, .58), radius=.21, depth=.07, vertices=50, bevel=.02)
    for a in range(3):
        K.tube("stl", [(.50 + .17 * math.cos(2.1 * a), 1.0 + .17 * math.sin(2.1 * a), .56), (.50 + .24 * math.cos(2.1 * a), 1.0 + .24 * math.sin(2.1 * a), 0)], .018, O.BRASS(), None)
    B = P.Bird(1.05, "stand", (.50, 1.0, .615), -.2)

    def anim(t, lt, u):
        for i, (o, put) in enumerate(R_):
            a = np.linspace(0, 1, 80)
            x = lerp(3.2, -3.2, 1) * a + 3.2 * (1 - a) + .0
            x = 3.4 - 6.8 * a
            y = .95 + .75 * np.sin(1.4 * x + 1.7 * t + i) + .2 * (i - 2.5)
            zz = .75 + .26 * i + .16 * np.sin(2.1 * x + 2.6 * t + 2 * i)
            put(np.column_stack([x, y, zz]), np.column_stack([0 * a, .5 * np.sin(3 * a * 4 + 3 * t), np.cos(3 * a * 4 + 3 * t)]))
        zi(T, t, z, None, A.grip(z, Vector((-.72, .80, 1.62 + .015 * math.sin(3 * t))), .1, .1), 1, yaw=.10 + .2 * math.sin(1.2 * lt), pitch=-.10, brows=.7, blink=lt - .7)
        B.set(t, look=(-.2, .8), nod=-.75, yaw=.2 * math.sin(1.2 * lt), brow=.4, blink=(lt - 1.3) % 2.3, wind=1.3)
        cam((lerp(.95, -.35, u), lerp(-1.4, -1.15, u), lerp(1.1, 1.35, u)), (.0, 1.05, 1.18), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_good(S, T):
    """This is a good wind. Burghi, his ear at a small open drawer; a honey band strokes his cheek, he melts."""
    wall(1., 4)
    b = P.burghi()
    o, put = P.ribbon(90, .060, mat("g_w0", WC[0], .6, sss=.1, coat=.2))
    e = K.empty("dr", (.52, 1.25, 1.10))
    K.prim("cube", "dr", O.WOOD(1), e, loc=(0, .15, 0), scale=(.24, .16, .17), size=2, bevel=.012)
    K.prim("cube", "dr", O.BRASS(), e, loc=(0, -.10, -.02), scale=(.20, .10, .11), size=2, bevel=.012)
    K.prim("cylinder", "dr", O.WOOD(1), None, loc=(.52, 1.42, .47), radius=.10, depth=.94, vertices=40)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        bu(T, t, lt, b, -.18, 1.0, .25, z=.06 + .02 * math.sin(3 * lt), look=(.6, .5), wide=-.3, brow=.9, tilt=.16 * k, nod=-.08 * k, arms=(1.3, 1.3), blink=lt - .8)
        a = np.linspace(0, 1, 90)
        th = 1.0 + 6.8 * a * k
        r = .46 + .05 * np.sin(9 * a + 2 * t)
        m = np.minimum(1, a * 4)
        x, y, z = -.18 + r * np.cos(th), 1.0 + r * np.sin(th), .72 + .68 * a + .04 * np.sin(7 * a - 3 * t)
        put(np.column_stack([lerp(.52, 0, 0) * (1 - m) + x * m, 1.10 * (1 - m) + y * m, 1.10 * (1 - m) + z * m]), (0, 0, 1))
        cam((lerp(.70, -.25, u), lerp(-.65, -.45, u), lerp(1.15, 1.30, u)), (.05, 1.0, 1.12), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_fishy(S, T):
    """And this one smells of fish! The next drawer: a green band shoots out with a whole fish on it, which slaps him on the visor, left, right."""
    wall(1., 5)
    import aqua as AQ
    b = P.burghi()
    o, put = P.ribbon(90, .055, mat("g_w1", WC[1], .6, sss=.1, coat=.2))
    F = AQ.fish(None, (.10, .42, .26), (.90, .50, .10), 1.5)
    F = F[0] if isinstance(F, tuple) else F
    e = K.empty("dr", (.62, 1.30, .95))
    K.prim("cube", "dr", O.WOOD(1), e, loc=(0, .15, 0), scale=(.24, .16, .17), size=2, bevel=.012)
    K.prim("cube", "dr", O.BRASS(), e, loc=(0, -.10, -.02), scale=(.20, .10, .11), size=2, bevel=.012)
    K.prim("cylinder", "dr", O.WOOD(1), None, loc=(.62, 1.47, .40), radius=.10, depth=.80, vertices=40)

    def anim(t, lt, u):
        s = math.sin(9 * lt)
        hit = abs(math.cos(9 * lt)) ** 6
        bu(T, t, lt, b, -.20, 1.0, .12, z=.05, look=(.8 * s, .1), wide=.8, brow=-1, tilt=-.14 * s, nod=-.10, arms=(2.3, 2.1 + .3 * s), blink=.09 if hit > .75 else 9)
        a = np.linspace(0, 1, 90)[:, None]
        p0, p2 = np.array((.62, 1.15, .97)), np.array((-.20 + .30 * s, .58, 1.18 + .05 * hit))
        p1 = np.array((.55, .35, 1.65 + .1 * s))
        Q_ = (1 - a) ** 2 * p0 + 2 * a * (1 - a) * p1 + a ** 2 * p2
        put(Q_, (.2, 0, 1))
        F.location, F.rotation_euler = p2, (.4 * s, .5 * s, 1.2 * s)
        cam((lerp(-.75, .25, u), lerp(-.75, -.55, u), lerp(1.30, 1.15, u)), (.05, 1.0, 1.10), 22, roll=lerp(.06, -.05, u) + .02 * s)
        return {}
    return anim


def stormmap(k=1.):
    """A round brass table with the north of the Pacific as a relief: sea of green glass, Alaska in ochre; a swirl of cloud."""
    wall(.55 * k, 6)
    V.lathe("tbl", [(0, 0), (.5, 0), (.52, .05), (.14, .12), (.10, .60), (1.16, .66), (1.20, .70), (1.20, .76), (1.14, .77), (1.14, .72), (0, .72)], O.BRASS(), None, n=90).location = (0, 1.05, 0)
    K.prim("cylinder", "tbl", G.WATER(), None, loc=(0, 1.05, .735), radius=1.14, depth=.03, vertices=90)
    n = 120
    f = lambda x, y: (.13 * max(0, K.fbm(x * 2.3 + 4, y * 2.3, 1, 5) + .9 * (y - .30) * 1.4 + .35 * (x + .1) - .12) if x * x + y * y < 1.22 else -.1) - .004
    o = K.terrain("ala", K.pbr("g_ala", (.44, .27, .10), .9, bump=.8, bscale=12, col2=(.14, .18, .06), cscale=3), (2.2, 2.2), n, f, None)
    o.location = (0, 1.05, .752)
    o.data.materials.append(G.SNOW())
    for p in o.data.polygons:
        p.material_index = p.center.z > .12
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[f_ for f_ in bm.faces if f_.calc_center_median().xy.length > 1.11], context="FACES")
    bm.to_mesh(o.data)
    bm.free()
    q = np.random.default_rng(4)
    m = 3400
    r = .56 * q.random(m) ** .62 + .025
    arm = q.integers(0, 3, m) * 2 * PI / 3
    th = arm - 2.1 * np.log(r + .05) + q.normal(0, .17, m)
    s = .006 + .017 * q.random(m) * (r / .5 + .25)
    z = .06 + .05 * q.random(m) + .05 * (r < .12)
    D_ = W.Dots(m, (.72, .70, .56), .06, "stm")

    def storm(t, c):
        a = th + 2.2 * t / (.35 + r)
        P_ = np.column_stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), .75 + z])
        in_ = (P_[:, 0] ** 2 + (P_[:, 1] - 1.05) ** 2) < 1.25
        D_.set(P_, s * in_)
    K.light("AREA", (-1.4, -.2, 2.5), 60, (1, .82, .5), .9, (0, 1, .8)).visible_glossy = False
    return storm


def s_storm(S, T):
    """He waits until the storm has gone by: on a round table with the coast of Alaska as a relief a swirl of cloud turns over the green glass; a small bird on the shore puts his foot down, waits."""
    storm = stormmap()
    B = P.Bird(.30, "stand", (.05, 1.22, .775), -.5, rich=.6)
    l = K.light("POINT", (0, 1, 1), 0, (1, .92, .7), .03)

    def anim(t, lt, u):
        c = (lerp(-.72, .22, u), lerp(.55, .78, u))
        storm(t, c)
        l.location = (c[0] + .1, c[1], .95)
        l.data.energy = 9 * (math.sin(lt * 23) > .93 or math.sin(lt * 9.1) > .985)
        B.set(t, look=(.5, -.2), nod=.05, walk=0, brow=-.7, blink=(lt - .8) % 1.9, wind=2.2)
        cam((lerp(-.95, .35, u), lerp(-.75, -.45, u), lerp(1.75, 1.45, u)), (lerp(-.10, .05, u), 1.0, .80), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_behind(S, T):
    """Then he rides on the wind that comes behind it: the swirl moves on; a golden band blows after it, and the little bird slides on that band like on a rail."""
    storm = stormmap()
    B = P.Bird(.32, "fly", rich=.6)
    o, put = P.ribbon(90, .030, mat("g_w0", WC[0], .6, sss=.1, coat=.2))
    o2, put2 = P.ribbon(90, .020, mat("g_w3", WC[3], .6, sss=.1, coat=.2))
    path = lambda a: np.stack([.10 - .55 * np.sin(1.9 * a) + .75 * a ** 2, 1.32 - 1.05 * a, .90 + .06 * np.sin(5 * a)], -1)

    def anim(t, lt, u):
        storm(t, (lerp(.30, .82, u), lerp(.72, .35, u)))
        a = np.linspace(0, lerp(.25, 1.05, ease(u)), 90)
        Q_ = path(a)
        Q_[:, 2] += .012 * np.sin(14 * a - 8 * t)
        put(Q_, (1, 0, .2))
        put2(Q_ + (.05, .02, .04), (1, 0, .4))
        k = lerp(.10, .88, ease(u))
        p, d = path(np.array(k)), path(np.array(k + .02)) - path(np.array(k))
        B.E.location = Vector(p) + Vector((0, 0, .05))
        B.E.rotation_euler.z = math.atan2(d[1], d[0]) + PI / 2
        B.set(t, 9., .8)
        cam((lerp(.85, -.30, u), lerp(-.55, -.75, u), lerp(1.35, 1.75, u)), (lerp(-.10, .08, u), .95, .82), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_tail(S, T):
    """He rides on the tail of the storm?! In Burghi's thoughts: a huge dark cloud with an angry brow gallops along, and he hangs on its curly tail."""
    P.air("stor27", 1.2, (0, 2, 1.5))
    sea = P.Sea(-2.4)
    cl = P.Clouds(9, 6, x=(6, 26), y=(14, 80), z=(1, 9), s=(1.5, 3.2), m=K.pbr("g_dcl", (.24, .25, .19), .95, sss=.3, bump=.7, bscale=2.2))
    m = K.pbr("g_dc2", (.20, .215, .165), .9, sss=.3, bump=.6, bscale=3)
    E = K.empty("stm", (0, 0, 0))
    q = random.Random(4)
    for i in range(22):
        a = q.uniform(0, 6.28)
        r = q.uniform(.0, 1.0)
        K.prim("ico_sphere", "sc", m, E, loc=(1.15 * r * math.cos(a), .5 * r * math.sin(a), .45 * q.uniform(-1, 1) * (1 - r * .6)), scale=(q.uniform(.38, .62),) * 3, subdivisions=4)
    import sea5 as Z5
    fc = K.empty("sfc", (-.75, -.72, .12), E)
    ey = Z5.eyes(fc, .13, .17, 0, 0)
    for s in (-1, 1):
        K.prim("cube", "sb", G.INK(), fc, loc=(s * .17, -.10, .17), rot=(0, s * .5, 0), scale=(.13, .02, .025), size=2, bevel=.015)
    TL = [K.prim("ico_sphere", "tl", m, None, radius=1, subdivisions=4) for _ in range(16)]
    b = P.burghi()
    P.key(.8, (0, 2, 1.6))
    fl = K.light("POINT", (0, 1, 3), 0, (1, .95, .75), .2)

    def anim(t, lt, u):
        sea.set(t, 7., .5)
        cl.set(t, 9.)
        E.location = (-1.15, 2.6 + .1 * math.sin(3 * t), 2.05 + .16 * abs(math.sin(5 * lt)))
        E.rotation_euler = (0, .10 * math.sin(5 * lt), 0)
        Z5.look(ey, -.4, -.1, .13, 9, .2)
        for i, o in enumerate(TL):
            k = i / 15
            an = 4.2 * k
            o.location = (.05 + 1.55 * k, 2.5 - .5 * k, 1.95 + .55 * math.sin(2.6 * k + 5 * lt - 2.5 * k) * k - .35 * k)
            o.scale = (.34 * (1 - .72 * k),) * 3
        p = TL[-1].location
        fl.data.energy = 260 * (math.sin(lt * 21) > .95)
        bu(T, t, lt, b, p.x + .10, p.y - .10, .35, z=p.z - 1.02, look=(-.5, .3), wide=1, brow=-1, tilt=.25 * math.sin(5 * lt), arms=(2.9, 2.7), blink=9)
        b.rotation_euler.y = -.35 + .25 * math.sin(5 * lt)
        cam((lerp(1.4, -.2, u), lerp(-2.2, -1.9, u), lerp(1.2, 1.9, u)), (.15, 2.3, 1.80), 19, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_dryer(S, T):
    """And I am afraid of the hair dryer! An old red-brown hair dryer with a cord like a snake hunts him round the stool; his pillow flaps."""
    P.kitchen(1.05)
    b = P.burghi()
    E = K.empty("dry", (0, 0, 0))
    V.lathe("dy", [(0, -.16), (.10, -.15), (.13, -.08), (.13, .02), (.095, .12), (.080, .30), (.092, .32), (.075, .32), (.068, .20), (0, .20)], P.RUST(), E, n=60)          # blows along +z of the lathe
    K.tube("dy", [(0, .10, -.05), (0, .22, -.07), (0, .33, -.11)], .042, G.INK(), E, [1.1, 1, .9])
    import sea5 as Z5
    e = K.empty("dfe", (0, -.105, .0), E)
    e.rotation_euler = (PI / 2, 0, 0)
    cord = None
    R_ = [P.ribbon(40, .022, mat("g_w3", WC[3], .6)) for _ in range(5)]
    n = 60
    TU = [K.prim("uv_sphere", "crd", G.INK(), None, radius=.016, segments=12, ring_count=8) for _ in range(n)]

    def anim(t, lt, u):
        a = 2.4 * lt + .6
        bp = Vector((.62 * math.cos(a), 1.05 + .42 * math.sin(a), 0))
        bu(T, t, lt, b, bp.x, bp.y, a + PI / 2 + PI - PI / 2 * 0 if False else .5 * math.sin(a), z=.05 + .05 * abs(math.sin(9 * lt)), look=(.8 * math.cos(a + 2), .1), wide=1, brow=-1, tilt=.12 * math.sin(9 * lt), arms=(2.4, 2.6), blink=9)
        c = a - 1.25
        p = Vector((.95 * math.cos(c), 1.05 + .60 * math.sin(c), 1.05 + .06 * math.sin(6 * t)))
        d = (bp + Vector((0, 0, 1.0)) - p).normalized()
        E.location = p
        E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        for i, (o, put) in enumerate(R_):
            s = np.linspace(0, 1, 40)[:, None]
            off = np.array((.05 * math.sin(2 * i), .05 * math.cos(2 * i), .05 * math.sin(3 * i)))
            put(np.array(p + d * .32) + off + np.array(d) * s * .55 + .05 * np.sin(9 * s - 14 * t + i) * s * np.array((0, 0, 1.)), (0, .3, 1))
        for i, o in enumerate(TU):
            k = i / (n - 1)
            q = p + Vector((0, .28, -.08)) * (1 - k)
            o.location = (lerp(q.x, 1.7, k) + .22 * math.sin(7 * k - 5 * t) * math.sin(PI * k), lerp(q.y, 1.9, k), lerp(q.z, .05, k ** .6) + .12 * math.sin(9 * k - 6 * t) * math.sin(PI * k))
        cam((lerp(-.55, .45, u), lerp(-1.75, -1.45, u), lerp(1.45, 1.15, u)), (.05, 1.05, .92), 20, roll=.06 * math.sin(2.4 * lt))
        return {}
    return anim


def s_date(S, T):
    """On the thirteenth of October two thousand and twenty-two: a board of falling flaps rattles through numbers and stops at 13, 10, 2022; the crab beside it salutes."""
    P.terminal(.95, seed=12)
    K.prim("cube", "brd", G.INK(), None, loc=(0, 1.75, 1.45), scale=(1.42, .08, .46), size=2, bevel=.03)
    for s in (-1, 1):
        K.prim("cylinder", "brd", O.BRASS(), None, loc=(s * 1.2, 1.78, .5), radius=.045, depth=1.0, vertices=30)
    K.tube("brd", [(-1.44, 1.66, .97), (1.44, 1.66, .97)], .018, O.BRASS(), None)
    K.tube("brd", [(-1.44, 1.66, 1.93), (1.44, 1.66, 1.93)], .018, O.BRASS(), None)
    XS = (-1.16, -.86, -.40, -.10, .36, .64, .92, 1.20)
    F_ = "13102022"
    CE = []
    for i, x in enumerate(XS):
        c = mat("g_flp", (.070, .055, .030), .5, coat=.3)
        for h in (-1, 1):
            K.prim("cube", "fp", c, None, loc=(x, 1.655, 1.45 + h * .155), scale=(.128, .012, .148), size=2, bevel=.012)
        DG = [V.digits(str(d), mat("g_dig", (.95, .58, .12), .5, emit=(1, .46, .06), es=.25), .52, .002, 0., None, (x, 1.638, 1.29)) for d in range(10)]
        fl = K.empty("ff", (x, 1.640, 1.45))
        K.prim("cube", "fp", c, fl, loc=(0, 0, .148), scale=(.128, .005, .145), size=2, bevel=.006)
        CE.append((DG, fl))
    import aqua as AQ
    E, mv = AQ.crab(None, (.62, .155, .030), 2.4)
    E.location = (.95, 1.0, .0)
    B = P.Bird(1.05, "stand", (-.75, .95, 0), PI - .5)

    def anim(t, lt, u):
        for i, (DG, fl) in enumerate(CE):
            stop = .16 + .055 * i
            n = int(F_[i])
            if u < stop:
                n = int(lt * 17 + 3 * i) % 10
                fl.rotation_euler.x = PI * ((lt * 17) % 1)
            else:
                fl.rotation_euler.x = PI
            fl.scale = (1, 1, 1) if u < stop else (.001,) * 3
            for j, o in enumerate(DG):
                o.hide_render = j != n
        mv(t, 1. * ease(seg(u, .62, .7)), .6)
        B.set(t, look=(0, .8), nod=-.35, blink=9, wind=.4)
        cam((lerp(-1.05, .30, u), lerp(-1.6, -1.2, u), lerp(.75, 1.25, u)), (.03, 1.6, lerp(1.25, 1.36, u)), 21, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_run(S, T):
    """A run on wet mud: tap, tap, tap, tap: only the thin black legs and their mirror image, water splashes up like glass; faster... and suddenly nothing under the feet."""
    h = P.mudflat("mud27", 1.05, seed=14)
    P.sun((-6, 110, 7), 6.)
    gr = [o for o in bpy.data.objects if o.name.startswith(("mud", "pol"))]
    y0 = [o.location.y for o in gr]
    B = P.Bird(1.9, "stand", (0, 1.2, 0), PI / 2)
    D_ = W.Dots(220, (.55, .52, .30), .1, "spl")
    q = np.random.default_rng(5).random((220, 5))

    def anim(t, lt, u):
        off = seg(u, .74, 1.)
        z = 1.2 * off ** 1.4
        v = 2.2 * lt + .9 * lt ** 2
        for o in gr:
            o.location.x = -(v % 24) if o.name.startswith("mud") else o.location.x
        B.E.location.z = z
        B.set(t, walk=2.4 * lt + 1.1 * lt ** 2 if u < .76 else 0, look=(0, 0), wind=2.2, blink=9)
        p = (q[:, 0] + 2.6 * lt) % 1
        a = 2 * PI * q[:, 1]
        D_.set(np.column_stack([-.9 * p * q[:, 2] + .10 * (q[:, 4] - .5), 1.2 + .5 * p * np.sin(a) * q[:, 2], .02 + 1.5 * p * q[:, 3] - 1.6 * p * p]), .014 * q[:, 4] * (1 - off > .4))
        cam((lerp(-.5, .55, u), lerp(-.75, -.55, u), lerp(.16, .42, u)), (lerp(.05, .10, u), 1.1, lerp(.36, .75, u)), 22, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_belts(S, T):
    """Ladies and gentlemen, please fasten your... where is the belt?! The bird as big as an aeroplane runs over the mud; Burghi in his seat turns left, right, looks under himself; Ziad ducks in the hatch."""
    P.mudflat("mud27", 1.0, z=-.6, seed=15, tgt=(0, 2.4, 2.5))
    gr = [o for o in bpy.data.objects if o.name.startswith("mud")]
    P.sun((8, 110, 12), 6.)
    A_ = P.Ride(loc=(0, 2.4, 1.6))
    P.key(1.)

    def anim(t, lt, u):
        for o in gr:
            o.location.y = 24 + (7 * lt) % 20
        s = math.sin(4.2 * lt)
        k = seg(u, .55, .62)
        A_.set(T, t, lt, 9., .9, .05 * math.sin(9 * lt), dz=.10 * abs(math.sin(10 * lt)), bk=dict(look=(lerp(.0, .9 * s, k), lerp(.2, -.8, k)), wide=lerp(.3, 1, k), brow=lerp(.8, -1, k), nod=.15 * k, tilt=.12 * s * k, arms=(lerp(1.2, 1.9, k), lerp(2.3, 1.9, k)), blink=lt - .7),
               zk=dict(brows=.7, pitch=.12, yaw=.15 * math.sin(3 * lt)), hop=.04 * abs(math.sin(10 * lt)))
        cam((lerp(-1.65, .45, u), lerp(-1.2, -.75, u), lerp(2.6, 3.05, u)), (.0, 2.2, lerp(2.72, 2.85, u)), 20, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_flew(S, T):
    """And he flew... above the sea! From below and behind: the last mud races away under us, the edge of the land, then only green; the great bird rises into the light."""
    P.air("mud27", 1.05, (0, 8, 2))
    P.sun((5, 150, 12), 9.)
    sea = P.Sea(-3.2)
    h = lambda x, y: .10 * K.fbm(x * .3, y * .3, 0, 3) - .55 * max(0, (y - 8 + 1.6 * K.fbm(x * .25, 3, 0, 3)) * .25)
    o = K.terrain("shr", P.MUD(), (90, 40), 200, lambda x, y: h(x, y), None)
    A_ = P.Ride(loc=(0, 5.0, 1.))
    P.key(1., (0, 5, 1.6))

    def anim(t, lt, u):
        sea.set(t, -5.)
        o.location = (0, lerp(4, -26, u), -2.9)
        k = ease(u)
        A_.set(T, t, lt, 7.5, 1., .10 * math.sin(1.5 * t), pitch=-.22 * (1 - k), yaw=PI, dz=lerp(-1.6, 1.0, k), bk=dict(arms=(2.6, 2.6), look=(0, 0)), zk=dict())
        cam((lerp(2.6, -1.2, k), lerp(-1.6, -2.4, k), lerp(.2, 1.4, k)), (0, 6, lerp(.7, 2.0, k)), 19, roll=lerp(.12, -.04, k))
        return {}
    return anim


def s_ask(S, T):
    """I forgot to ask: how many stops are there on the way? Burghi leans over to us, a paper cup in his hand, still friendly."""
    P.air("mud27", 1., (0, 2.0, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(10, 17)
    A_ = P.Ride(z=False)
    P.key(1.)
    c = P.cup((0, 0, 0), 1.1)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 6.0, .8, bk=dict(look=(lerp(.6, -.1, ease(seg(u, .2, .4))), .1), wide=.2, brow=.8, nod=.06, tilt=-.12, arms=(1.75, 1.2), blink=lt - .9))
        bpy.context.view_layer.update()
        c.location, c.rotation_euler = O.claw(-1) + Vector((-.01, -.05, -.02)), (.05 * math.sin(4 * t), .08 * math.sin(3 * t), 1.6)
        cam((lerp(.85, .15, u), lerp(-.35, -.10, u), lerp(3.55, 3.40, u)), (-.02, 2.0, 3.32), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_none(S, T):
    """Not one single stop. We fall back and up; bird, passengers and all become a dot between an empty sea and an empty sky; one paper cup tumbles down."""
    P.air("noon27", 1.05, (0, 4, 1))
    sea = P.Sea(-4.2, 260, (-14, 190))
    A_ = P.Ride(loc=(0, 4.5, 1.6))
    P.key(1., (0, 4.5, 2))
    c = P.cup((0, 0, 0), 2.2, full=False)

    def anim(t, lt, u):
        sea.set(t, 5.)
        k = ease(u) ** 1.3
        A_.set(T, t, lt, 6.0, .9, bk=dict(look=(0, .3), wide=1, brow=-1, arms=(1.0, 1.0), blink=9), zk=dict(brows=.2))
        j = seg(u, .10, .75)
        c.location, c.rotation_euler = (.9 + .5 * j, 2.6 - .4 * j, 2.6 - 6.5 * j * j), (7 * j, 5 * j, 0)
        cam((lerp(.6, -3.5, k), lerp(-.2, -11.5, k), lerp(3.1, 9.5, k)), (0, lerp(4.0, 9, k), lerp(2.5, .0, k)), 21, roll=lerp(-.05, .06, u))
        return {}
    return anim
