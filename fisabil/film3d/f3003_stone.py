"""FILM 30, scene 3: they were statues; a ship full of treasure; and one ugly green stone.

Lines: 0 Z a hand of bronze! they were not people, they were statues! | 1 B and I greeted them, one by one! | 2 Z here a big ship went down, full of treasures | 3 B and where is the gold? | 4 Z statues, and glass, and horses of marble... and a green stone | 5 B a stone? why did they take the stone? | 6 Z nobody knows; they put it in the museum and forgot it! | 7 B poor stone | 8 Z the dearest treasure in the ship... was the ugliest thing in it! | 9 B exactly like my soup"""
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
    import oklo as OK
    import bronze as Z
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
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
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_fall)), dict(t0=w(0) - .3, f=live(s_bronze)), dict(t0=g(0, .52), f=live(s_faces)), dict(t0=w(1) - .3, f=live(s_greet)), dict(t0=w(2) - .3, f=live(s_storm)), dict(t0=w(3) - .3, f=live(s_dig)),
            dict(t0=w(4) - .3, f=live(s_glass)), dict(t0=g(4, .36), f=live(s_horse)), dict(t0=g(4, .72), f=live(s_net)), dict(t0=w(5) - .3, f=live(s_why)), dict(t0=w(6) - .3, f=live(s_shelf)), dict(t0=w(7) - .3, f=live(s_poor)),
            dict(t0=w(8) - .3, f=live(s_ugly)), dict(t0=w(9) - .3, f=live(s_soup))]


def pearls(n=160, seed=3, x=(-2.5, 2.5), y=(1.2, 5.), v=.35, r=.012):
    """Small bubbles that rise. Returns set(t)."""
    q = np.random.default_rng(seed).random((n, 5))
    D = W.Dots(n, (.66, .92, .95), .3, "prl%d" % seed)

    def f(t):
        a = (q[:, 0] + v * t * (.6 + q[:, 4])) % 1
        D.set(np.column_stack([lerp(x[0], x[1], q[:, 1]) + .06 * np.sin(12 * a + 9 * q[:, 2]), lerp(y[0], y[1], q[:, 2]), 3.4 * a]), r * (.25 + q[:, 3]))
    return f


GL = lambda: K.pbr("z_msk", (.55, .86, .95), .04, coat=1., alpha=.22)


def swim(z=None, b=None):
    """Diving things: a glass bowl for Ziad's head."""
    E = K.empty("gbw", (0, 0, 0))
    K.prim("uv_sphere", "gbw", GL(), E, radius=.27, segments=60, ring_count=40)
    K.prim("torus", "gbw", O.BRASS(), E, loc=(0, 0, -.20), major_radius=.19, minor_radius=.022, major_segments=60)
    return E


def s_fall(S, T):
    """Down to the bottom: the light net plays on the sand; the camera sinks past the old jars and turns to a dark shape: a face of stone."""
    Z.deep(.8)
    f = Z.statue("expert1", (.25, 2.9, -.25), .1, 1.15)
    f.pose(0, a=(.5, -.4, 1.35), b=(-.5, -.35, .75))
    p = pearls()

    def anim(t, lt, u):
        p(t)
        k = ease(u)
        cam((lerp(-2.2, -.35, k), lerp(-1.2, .55, k), lerp(3.4, 1.25, k)), (lerp(-.6, .20, k), 2.9, lerp(.5, .95, k)), lerp(20, 25, u), roll=lerp(-.14, .02, k))
        return {}
    return anim


def s_bronze(S, T):
    """A hand of bronze! Ziad under water, a glass bowl on his head, knocks on the green hand: clang; flakes of salt come off, gold shows."""
    Z.deep(.9)
    z = Z.ziad((-.55, 1.9, 0), .35)
    g_ = swim()
    h = Z.bhand(None, (.32, 1.62, .42), 1.05)
    Z.plinth((.32, 1.62, 0), .42, .20, K.pbr("z_rk0", (.12, .15, .13), .95, bump=1.5, bscale=5))
    p = pearls(seed=5)
    D = W.Dots(80, (.30, .50, .42), 0, "flk")
    q = np.random.default_rng(7).random((80, 4))

    def anim(t, lt, u):
        p(t)
        kn = max(0, math.sin(2 * PI * 1.6 * lt)) ** 8
        h.rotation_euler = (0, .06 * kn, -.2)
        zi(T, t, z, (.64, -.40 - .02 * kn, 1.05, -.2, .3), (-.30, -.20, .95 + .05 * math.sin(2 * t), -.2, .6), 1, yaw=.40, pitch=.08, brows=.6, blink=lt - 1.2)
        g_.location = (-.55 + .02, 1.88, 1.60)
        a = np.clip((lt - 2 * q[:, 0]) / 1.4, 0, 1)
        D.set(np.column_stack([.32 + .22 * (q[:, 1] - .5) * (1 + a), 1.52 + .1 * (q[:, 2] - .5), .75 + .5 * q[:, 3] - .7 * a]), .010 * (a > 0) * (1 - a) * (.4 + q[:, 2]))
        cam((lerp(.60, -.25, ease(u)), lerp(-.75, -.55, u), lerp(1.05, 1.32, u)), (-.08, 1.8, 1.10), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def crowd(xs=((-1.25, 2.9, "mason"), (-.45, 3.3, "lady"), (.45, 3.0, "expert1"), (1.3, 3.3, "clerk1")), sink=.0):
    P_ = [((.62, -.1, 1.25), (-.62, -.1, 1.25)), ((.35, -.4, 1.45), (-.35, -.2, .8)), ((.3, -.3, .9), (-.55, -.3, 1.5)), ((.5, -.35, 1.5), (-.3, -.35, 1.1))]
    f = []
    for i, (x, y, k) in enumerate(xs):
        a = Z.statue(k, (x, y, -sink), -.22 * x, 1.)
        a.pose(0, a=P_[i % 4][0], b=P_[i % 4][1])
        f.append(a)
    return f


def s_faces(S, T):
    """They were not people: they were statues! The lamp swings over a whole class photograph of marble; with every beat one more lights up."""
    Z.deep(.35)
    crowd()
    Z.horse((2.35, 3.6, 0), .6, .95)
    Z.horse((-2.5, 3.8, 0), PI - .5, .95)
    p = pearls(seed=6)
    L_ = [K.light("SPOT", (x, 1.0, 3.6), 0, c, .2, (x, 3.1, .7), angle=30, blend=.7) for x, c in ((-1.25, (1, .84, .54)), (-.45, (.62, .92, 1)), (.45, (1, .84, .54)), (1.3, (.62, .92, 1)))]

    def anim(t, lt, u):
        p(t)
        for i, l in enumerate(L_):
            l.data.energy = 330 * seg(u, .05 + .17 * i, .10 + .17 * i)
        cam((lerp(-.80, .50, ease(u)), lerp(-1.25, -.75, u), lerp(1.75, 1.10, u)), (.05, 3.0, .85), 21, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_greet(S, T):
    """And I greeted them all, one by one! Burghi with snorkel shakes a marble hand; the arm comes off; he hides it behind his back."""
    Z.deep(.9)
    f = crowd(((.62, 2.05, "mason"), (1.65, 2.9, "lady"), (-1.5, 3.1, "expert1")))[0]
    b = Z.burghi("swim")
    a_ = Z.bhand(None, (0, 0, 0), .82, Z.MARB())
    p = pearls(seed=8)
    f.R.rotation_euler.z = -.65

    def anim(t, lt, u):
        p(t)
        q = seg(u, .55, .62)
        s_ = math.sin(9 * lt) * (1 - q)
        bk = ease(seg(u, .72, .90))
        a_.location = (lerp(.36, -.25, bk), lerp(1.50, 1.95, bk), lerp(.62, .45, bk) + .10 * s_)
        a_.rotation_euler = (lerp(1.1, .4, bk), -1.05 + .2 * s_, .3)
        bu(T, t, lt, b, -.45, 1.62, .45 * (1 - bk), look=(lerp(.8, -.6, bk), lerp(.2, .6, bk)), wide=.3 + .7 * q * (1 - bk), brow=lerp(.9, -.4, q), tilt=.08 * s_, arms=(1.2, lerp(1.75 + .15 * s_, .7, bk)), blink=lt - 1.)
        cam((lerp(-.60, .30, ease(u)), lerp(-1.05, -.75, u), lerp(1.40, 1.15, u)), (.05, 1.75, 1.0), 22, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_storm(S, T):
    """Here a big ship went down, two thousand years ago. Night and copper light: a fat merchant ship with a square sail climbs a wave, tips, and the sea closes."""
    Z.air("ecl30", 1.3)
    s = P.Sea(z=-.4, y=(-4, 150), n=180, m=130, col=K.pbr("z_wat", (.012, .075, .13), .07, coat=1., bump=.2, bscale=3, col2=(.02, .11, .15), cscale=.4))
    bo = Z.Boat(2.1, pump=False)
    f = O_sail(bo)
    st = Z.statue("mason", (0, 0, 0), .4, .85)
    st.pose(0, a=(.4, -.4, 1.45), b=(-.4, -.2, .8))
    st.R.parent = bo.E
    st.R.location, st.R.scale = (-.75, 0, .32), (.42,) * 3
    h = Z.horse((.8, 0, .32), .1, .42)
    h.parent = bo.E
    D = W.Dots(500, (.80, .80, .72), .12, "spr")
    q = np.random.default_rng(3).random((500, 4))
    l = K.light("SUN", (0, 0, 5), 0, (.80, .90, 1), .1, (1, 3, 0))

    def anim(t, lt, u):
        s.set(t, 1.2, .62)
        k = ease(seg(u, .42, .98))
        bo.set(t, .1, 5.2, lerp(.10, -2.6, k), .1, 1.)
        bo.E.rotation_euler = (.10 * math.sin(1.7 * t) + .25 * k, .16 * math.sin(1.3 * t) * (1 - k) + .85 * k, .15)
        f(1.8 * t)
        fl = max(0, math.sin(23 * lt)) * (.12 < u < .19 or .55 < u < .60)
        l.data.energy = 5 * fl
        a = (q[:, 0] + 1.1 * t) % 1
        D.set(np.column_stack([5 - 10 * a, 2 + 6 * q[:, 1], -.4 + 3.2 * q[:, 2] - .8 * a]), .010 * (.3 + q[:, 3]))
        cam((lerp(-1.3, .6, ease(u)), lerp(-.8, -.4, u), lerp(.65, 1.0, u)), (.1, 5.2, lerp(1.4, .55, k)), 21, roll=.10 * math.sin(1.1 * t))
        return {}
    return anim


def O_sail(bo):
    """A square sail in terracotta and cream for the old ship. Returns set(t)."""
    n, k = 40, 24
    a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    F = [(i, i + 1, i + n + 1, i + n) for j in range(k - 1) for i in range(j * n, j * n + n - 1)]
    o = [K.mesh("sal", np.zeros((n * k, 3)), [q for i, q in enumerate(F) if ((i % (n - 1)) // 6) % 2 == e], m, bo.E) for e, m in enumerate((Z.CREAM(), Z.TERRA()))]
    for q in o:
        q.location, q.rotation_euler.y = (.15, -.06, 2.35), -.24

    def f(t):
        for q in o:
            A.put(q, np.stack([a * .85, .24 * np.cos(a * 1.4) * np.sin(PI * b) + .07 * np.sin(5 * a + 9 * t) * b, -1.45 * b], -1).reshape(-1, 3))
    return f


def s_dig(S, T):
    """And where is the gold? Burghi digs like a dog, sand flies; he pulls out: a sandal, a jar with a bored crab."""
    Z.deep(.95)
    b = Z.burghi("swim")
    D = W.Dots(300, (.46, .37, .20), 0, "sdf")
    q = np.random.default_rng(11).random((300, 4))
    j = Z.amphora((.55, 1.45, .0), .85)
    ev = [K.prim("uv_sphere", "eye", O.IVOR(), None, scale=(.035, .03, .04), segments=26, ring_count=18) for _ in range(2)]
    ep = [K.prim("uv_sphere", "eye", G.INK(), None, radius=.016, segments=20, ring_count=14) for _ in range(2)]
    cl = [K.prim("uv_sphere", "clw", Z.TERRA(), None, scale=(.06, .03, .045), segments=26, ring_count=18) for _ in range(2)]
    p = pearls(seed=9)

    def anim(t, lt, u):
        p(t)
        dg = 1 - seg(u, .52, .60)
        a = (q[:, 0] + 1.9 * t) % 1
        D.set(np.column_stack([-.2 - 1.3 * a * (.4 + q[:, 1]), 1.35 + 1.0 * (q[:, 2] - .3) * a, .05 + (1.0 + 1.6 * q[:, 3]) * a - 2.3 * a ** 2]), .018 * (.3 + q[:, 3]) * dg)
        up = ease(seg(u, .55, .72))
        j.rotation_euler = (0, lerp(.9, .15, up), 0)
        j.location.z = lerp(-.30, .02, up)
        x, z_ = .55 + .79 * .85 * math.sin(j.rotation_euler.y), j.location.z + .79 * .85 * math.cos(j.rotation_euler.y)
        r = ease(seg(u, .74, .86))
        for i, s in enumerate((-1, 1)):
            ev[i].location = (x + s * .045, 1.40, z_ - .10 + .13 * r)
            ep[i].location = (x + s * .045 - .012, 1.372, z_ - .10 + .13 * r)
            cl[i].location = (x + s * .085, 1.40, z_ - .12 + .12 * r)
        bu(T, t, lt, b, -.25, 1.62, .55, look=(.8, -.7), wide=.4 + .5 * r, brow=.4 - .9 * r, tilt=.15 * math.sin(17 * lt) * dg, z=-.12 * dg, arms=(1.5 + .5 * math.sin(17 * lt) * dg, 1.5 - .5 * math.sin(17 * lt) * dg), blink=lt - 1.)
        cam((lerp(.80, -.05, ease(u)), lerp(-.95, -.55, u), lerp(1.35, 1.05, u)), (.10, 1.5, .78), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_glass(S, T):
    """Statues, and glass: bowls of clear green, honey and blue glass on the sand, light breaks in them; one tilts and a tiny fish swims out."""
    Z.deep(.9)
    C_ = [((.10, .55, .38), .30, -.62, 1.75), ((.75, .38, .05), .24, -.02, 1.45), ((.05, .22, .62), .34, .62, 1.85), ((.12, .50, .45), .18, .30, 1.25)]
    for i, (c, r, x, y) in enumerate(C_):
        V.lathe("bwl", [(0, .0), (r * .45, .0), (r * .8, r * .25), (r, r * .72), (r * 1.03, r * .74), (r * .97, r * .74), (r * .75, r * .30), (r * .4, r * .06), (0, r * .05)], K.pbr("z_bw%d" % i, c, .03, coat=1., alpha=.55, emit=c, es=.25), None, n=80).location = (x, y, .06 + .02 * i)
        for j in range(16):
            a = 2 * PI * j / 16
            K.prim("uv_sphere", "bwl", O.GOLD(), None, loc=(x + r * 1.0 * math.cos(a), y + r * 1.0 * math.sin(a), .06 + .02 * i + r * .74), radius=.010, segments=14, ring_count=10)
    f = K.empty("fsh", (0, 0, 0))
    m = Z.TERRA()
    K.prim("uv_sphere", "fsh", m, f, scale=(.075, .024, .036), segments=30, ring_count=20)
    K.prim("cone", "fsh", m, f, loc=(.095, 0, 0), rot=(0, -PI / 2, 0), scale=(1, .25, 1), radius1=.045, radius2=.004, depth=.06, vertices=20)
    K.prim("uv_sphere", "fsh", O.IVOR(), f, loc=(-.045, -.020, .010), radius=.011, segments=16, ring_count=12)
    K.light("AREA", (.8, 1.0, 1.6), 30, (1, .86, .58), .4, (0, 1.6, .2)).visible_glossy = False
    p = pearls(seed=10)

    def anim(t, lt, u):
        p(t)
        k = ease(seg(u, .15, .9))
        f.location = (lerp(.62, -1.2, k), lerp(1.85, 1.35, k), .28 + .45 * math.sin(PI * k * .8))
        f.rotation_euler = (0, 0, .35 + .25 * math.sin(14 * t))
        cam((lerp(.55, -.35, ease(u)), lerp(.05, .20, u), lerp(1.05, .62, u)), (.0, 1.6, .22), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_horse(S, T):
    """And horses of marble! Two ropes; a white horse rises from the sand, sand streams from its back; it gallops on the ropes up into the light."""
    Z.deep(.9)
    h = Z.horse((0, 0, 0), .15, 1.0)
    R_ = [K.tube("rop", [(x, 0, 1.0), (x * .6, 0, 7)], .016, Z.CREAM(), None) for x in (-.36, .34)]
    B_ = [K.prim("torus", "blt", Z.CREAM(), h, loc=(x, 0, .94), rot=(0, PI / 2, 0), scale=(1.05, 1, 1), major_radius=.235, minor_radius=.02, major_segments=50) for x in (-.30, .30)]
    D = W.Dots(300, (.46, .37, .20), 0, "sdf")
    q = np.random.default_rng(13).random((300, 4))
    p = pearls(seed=12)

    def anim(t, lt, u):
        p(t)
        k = ease(seg(u, .05, 1.))
        z_ = lerp(-.75, 1.0, k)
        h.location, h.rotation_euler = (.05, 2.6, z_), (0, .12 * math.sin(3 * t), .15 + .3 * u)
        for o in R_:
            o.location = (.05, 2.6, z_)
        a = (q[:, 0] + 1.2 * t) % 1
        D.set(np.column_stack([.05 + 1.2 * (q[:, 1] - .5), 2.6 + .3 * (q[:, 2] - .5), np.maximum(-.05, z_ + 1.0 - (z_ + 1.1) * a)]), .014 * (.3 + q[:, 3]))
        cam((lerp(-.9, .45, ease(u)), lerp(-.35, -.65, u), lerp(.45, .85, u)), (.05, 2.6, lerp(.45, 1.55, k)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_net(S, T):
    """...and a green stone. The last net: silver spoons slide away, and there in the middle hangs a dull lump; it looks at nobody."""
    Z.deep(.9)
    l = Z.Lump(1.5)
    n_ = []
    for i in range(12):
        a = 2 * PI * i / 12
        n_.append(K.tube("net", [(.02 * math.cos(a), .02 * math.sin(a), -.10), (.42 * math.cos(a), .30 * math.sin(a), .10), (.46 * math.cos(a), .34 * math.sin(a), .38), (.12 * math.cos(a), .10 * math.sin(a), .95), (0, 0, 1.25)], .008, Z.CREAM(), None))
    for z_, r in ((.0, .28), (.15, .44), (.32, .47), (.52, .40), (.75, .24)):
        n_.append(K.prim("torus", "net", Z.CREAM(), None, loc=(0, 0, z_), scale=(1, .74, 1), major_radius=r, minor_radius=.007, major_segments=70))
    n_.append(K.tube("net", [(0, 0, 1.25), (0, 0, 6)], .014, Z.CREAM(), None))
    b0 = [o.location.copy() for o in n_]
    p = pearls(seed=14)

    def anim(t, lt, u):
        p(t)
        l.set(0)
        z_ = lerp(.35, .72, ease(u)) + .03 * math.sin(2 * t)
        a = .25 * math.sin(.9 * t)
        l.E.location, l.E.rotation_euler = (.0, 1.8, z_), (0, .05 * math.sin(2 * t), a)
        for o, q in zip(n_, b0):
            o.location, o.rotation_euler.z = (q.x, 1.8 + q.y, q.z + z_ + .08), a
        cam((lerp(.45, -.25, u), lerp(-.60, .20, ease(u)), lerp(.80, 1.20, u)), (.0, 1.8, z_ + .30), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_why(S, T):
    """A stone? Why did they take the stone? Burghi holds it up like a potato, knocks on it, sniffs."""
    s = Z.island()
    bo = Z.Boat(1.7)
    b = Z.burghi("swim")
    l = Z.Lump(1.05)
    K.light("AREA", (-2., .2, 2.8), 60, (1, .84, .58), 1.2, (0, 3.2, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        s.set(t, .3, .03)
        bo.set(t, .2, 3.3, 0, 0, .5)
        z_ = bo.E.location.z + .545
        l.set(0)
        l.E.location, l.E.rotation_euler = (.02, 2.62, z_ + .62 + .03 * math.sin(4 * lt)), (.2 * math.sin(2 * lt), 0, 1.6 * u)
        bu(T, t, lt, b, .0, 3.15, .0, z=z_, look=(.2 * math.sin(3 * lt), -.5), wide=.4, brow=-.6, tilt=.16 * math.sin(2.2 * lt), arms=(1.62, 1.62), blink=lt - 1.)
        cam((lerp(-.60, .35, ease(u)), lerp(.30, .65, u), lerp(1.55, 1.75, u)), (.0, 3.1, 1.52), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_shelf(S, T):
    """Nobody knows! They put it into the museum and forgot it. The curator pushes the stone to the back of a shelf, light off; days run over the wall, spiders spin."""
    Z.gallery(.9)
    for z_ in (.55, 1.05, 1.62):
        K.prim("cube", "shf", Z.WD(1), None, loc=(.45, 2.5, z_), scale=(.95, .24, .025), size=2, bevel=.008)
    for x in (-.50, 1.40):
        K.prim("cube", "shf", Z.WD(0), None, loc=(x, 2.5, .85), scale=(.03, .25, .85), size=2, bevel=.008)
    for i in range(5):
        Z.amphora((-.25 + .33 * i, 2.52, .575), .52)
    l = Z.Lump(.75)
    for i, x in enumerate((-.25, .95, 1.2)):
        V.lathe("vas", [(0, 0), (.06, 0), (.10, .10), (.05, .22), (.07, .27), (0, .27)], (Z.TERRA(), Z.NAVY(), Z.CREAM())[i], None, n=50).location = (x, 2.5, 1.075)
    c = Z.folk("curator", (-.75, 2.1, 0), -.7, 1.05)
    ky = max((o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "AREA"), key=lambda o: o.data.energy)
    e0 = ky.data.energy
    wb = [K.tube("web", [(.30 + .20 * math.cos(a), 2.28, 1.24 + .17 * math.sin(a)), (.42, 2.27, 1.24)], .0025, O.IVOR(), None) for a in np.linspace(0, 2 * PI, 9)[:8]]

    def anim(t, lt, u):
        l.set(0)
        k = ease(seg(u, .10, .34))
        l.E.location = (.45, lerp(2.22, 2.58, k), 1.08)
        c.pose(t, look=(.7, .1), yaw=.35, brow=-.2, a=(.52, lerp(-.42, -.62, k) if u < .4 else -.25, lerp(1.0, 1.05, k) if u < .4 else .7), b=(-.42, -.2, .7), blink=lt - .8)
        c.R.location.x = lerp(-.42, -2.6, ease(seg(u, .40, .66)))
        c.R.rotation_euler.z = lerp(-.2, -1.5, seg(u, .38, .46))
        d = seg(u, .56, 1.)
        ky.data.energy = e0 * (1 if d == 0 else .22 + .9 * max(0, math.sin(2 * PI * 3 * d)))
        ky.location.x = -2.3 if d == 0 else lerp(-2.6, 2.6, (3 * d) % 1)
        ky.rotation_euler = (Vector((.4, 2.3, 1.1)) - ky.location).to_track_quat("-Z", "Y").to_euler()
        for i, o in enumerate(wb):
            o.hide_render = d < .3 + .06 * i
        cam((lerp(-.55, .55, ease(u)), lerp(-.95, .20, ease(u)), lerp(1.45, 1.25, u)), (lerp(.05, .42, ease(u)), 2.4, 1.12), 22, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_poor(S, T):
    """Poor stone. Burghi has put a plaster and a woolly blanket on it, pats it; a drop from his eye."""
    Z.gallery(.9)
    Z.plinth((.28, 1.45, 0), .62, .30)
    b = Z.burghi()
    l = Z.Lump(1.05)
    l.E.location = (.28, 1.42, .63)
    bk = Z.TERRA()
    n, k = 40, 20
    a, q = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
    r = np.maximum(0, 1 - np.abs(a) ** 2.4 * .7 - np.abs(q) ** 2.4 * .5)
    K.mesh("blk", np.stack([.28 + .32 * a, 1.42 + .22 * q, .66 + .165 * r + .012 * np.sin(17 * a)], -1).reshape(-1, 3), OK.grid(n, k), bk, None).modifiers.new("t", "SOLIDIFY").thickness = .025
    for s in (-1, 1):
        K.prim("cube", "pls", Z.CREAM(), None, loc=(.33, 1.215, .80), rot=(0, s * .6, 0), scale=(.085, .008, .022), size=2, bevel=.006)
    dr = K.prim("uv_sphere", "ter", K.pbr("z_ter2", (.55, .85, .95), .05, coat=1.), None, scale=(.018, .018, .026), segments=24, ring_count=18)

    def anim(t, lt, u):
        l.set(0)
        pt = abs(math.sin(4 * lt))
        a_ = seg(u, .30, .85)
        dr.location = (-.30, 1.20, 1.10 - .55 * a_ ** 2)
        dr.hide_render = not 0 < a_ < 1
        bu(T, t, lt, b, -.40, 1.52, .40, look=(.8, -.6), wide=.2, brow=-1, tilt=.16, arms=(1.1, 1.75 + .18 * pt), blink=lt - .9)
        cam((lerp(.55, -.10, ease(u)), lerp(-.75, -.45, u), lerp(1.45, 1.18, u)), (-.02, 1.45, .98), 23, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_ugly(S, T):
    """The dearest treasure in the ship was the ugliest thing in it! Marble beauties left and right, spotlights on them; the lights turn, one after the other, to the lump on its small box."""
    Z.gallery(.42)
    f = crowd(((-1.15, 2.7, "lady"), (1.25, 2.7, "mason")))
    for x in (-1.15, 1.25):
        Z.plinth((x, 2.7, 0), .28, .36)
    for q in f:
        q.R.location.z = .30
    Z.plinth((.05, 2.0, 0), .55, .22, Z.WD(1))
    l = Z.Lump(1.1)
    l.E.location = (.05, 1.98, .56)
    L_ = [K.light("SPOT", (x, -.2, 3.3), 420, c, .15, (x, 2.7, 1.), angle=26, blend=.6) for x, c in ((-1.15, (1, .84, .54)), (1.25, (1, .84, .54)))]
    g_ = K.light("POINT", (.05, 1.6, 1.25), 0, Z.AMB, .1)
    D = W.Dots(60, (1, .72, .22), 1.8, "spk")
    q = np.random.default_rng(15).random((60, 4))

    def anim(t, lt, u):
        l.set(0)
        l.E.rotation_euler.z = .5 * u
        for i, (o, x) in enumerate(zip(L_, (-1.15, 1.25))):
            k = ease(seg(u, .38 + .12 * i, .55 + .12 * i))
            p = Vector((lerp(x, .05, k), lerp(2.7, 1.95, k), lerp(1.0, .75, k)))
            o.rotation_euler = (p - o.location).to_track_quat("-Z", "Y").to_euler()
        v = ease(seg(u, .60, .80))
        g_.data.energy = 9 * v
        a = (q[:, 0] + .4 * t) % 1
        D.set(np.column_stack([.05 + (.25 + .4 * a) * np.cos(2 * PI * q[:, 1]), 1.95 + .15 * (q[:, 2] - .5), .75 + (.2 + .4 * a) * np.sin(2 * PI * q[:, 1])]), .009 * v * np.sin(PI * a) * (.3 + q[:, 3]))
        cam((lerp(-.65, .20, ease(u)), lerp(-1.25, -.35, ease(u)), lerp(1.55, 1.10, u)), (.05, 2.2, lerp(1.10, .85, u)), 22, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_soup(S, T):
    """Exactly like my soup. Burghi has put his pot on the pedestal next to it, with a museum rope round it; bows."""
    Z.gallery(.95)
    Z.plinth((.42, 1.55, 0), .62, .34)
    p = OK.Pot((.42, 1.52, .62), .80, lid=False, soup=(.80, .20, .025), seed=30)
    for x, y in ((-.02, 1.05), (.86, 1.05)):
        K.tube("rpe", [(x, y, 0), (x, y, .62)], .018, O.BRASS(), None)
        K.prim("uv_sphere", "rpe", O.BRASS(), None, loc=(x, y, .65), radius=.034, segments=30, ring_count=20)
        K.prim("cylinder", "rpe", O.BRASS(), None, loc=(x, y, .012), radius=.10, depth=.024, vertices=50, bevel=.006)
    K.tube("rpe", [(-.02 + .88 * q, 1.05, .56 - .16 * math.sin(PI * q)) for q in np.linspace(0, 1, 14)], .020, Z.TERRA(), None)
    b = Z.burghi()

    def anim(t, lt, u):
        p.set(t, .15, .25)
        k = math.sin(PI * seg(u, .55, .95))
        bu(T, t, lt, b, -.45, 1.55, .15, look=(.5 * (1 - k), .1 - .5 * k), wide=.3, brow=.95, tilt=.12 * k, z=-.05 * k, arms=(1.0, 2.1 + .1 * math.sin(3 * lt)), blink=lt - .8)
        cam((lerp(-.45, .30, ease(u)), lerp(-1.05, -.80, u), lerp(1.45, 1.22, u)), (.05, 1.5, .95), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim
