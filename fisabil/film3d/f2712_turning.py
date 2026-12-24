"""FILM 27, scene 12: the turning. A little is left; they wait in New Zealand; he turns the wrong way; another empty sea and an empty tank."""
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
SOURCES = [(0, 0, "Science Learning Hub"), (3, 3, "Live Science"), (5, 5, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_beads)), dict(t0=w(0) - .3, f=live(s_little)), dict(t0=g(0, .34), f=live(s_wait)), dict(t0=w(1) - .3, f=live(s_sign)), dict(t0=w(2) - .3, f=live(s_bank)), dict(t0=w(3) - .3, f=live(s_wrong)),
            dict(t0=w(4) - .3, f=live(s_reins)), dict(t0=w(5) - .3, f=live(s_innocent)), dict(t0=g(5, .50), f=live(s_posts)), dict(t0=w(6) - .3, f=live(s_empty)), dict(t0=g(6, .55), f=live(s_gauge)), dict(t0=w(7) - .3, f=live(s_trap)),
            dict(t0=w(8) - .3, f=live(s_fly))]


def s_beads(S, T):
    """Morning. Islands like green beads on a thread, one, two, three, each with its white collar; the bird's shadow hops from bead to bead."""
    P.air("sout27", 1.15, (0, 6, 0))
    P.sun((-16, 150, 24), 7.)
    sea = P.Sea(-3.4)
    q = random.Random(4)
    IS = []
    gm = K.pbr("g_hil", (.10, .24, .055), .9, bump=.9, bscale=5, col2=(.17, .30, .06), cscale=2)
    for i in range(5):
        E = K.empty("isl", (0, 0, -3.4))
        s = q.uniform(1.0, 1.7)
        K.prim("ico_sphere", "is", P.SAND(), E, scale=(1.5 * s, 1.1 * s, .14), subdivisions=5)
        for j in range(4):
            K.prim("ico_sphere", "is", gm, E, loc=(q.uniform(-.6, .6) * s, q.uniform(-.35, .35) * s, .05), scale=(q.uniform(.45, .8) * s, q.uniform(.4, .6) * s, q.uniform(.5, 1.1) * s), subdivisions=4)
        IS.append(E)
    A_ = P.Ride(s=4.2, loc=(0, 6.5, 1.3), z=False, b=False, seat=False)
    P.key(.9, (0, 6, 1))

    def anim(t, lt, u):
        sea.set(t, 5.)
        for i, E in enumerate(IS):
            E.location.x, E.location.y = -3.2 + 2.2 * i + 1.6 * math.sin(2 * i), (6 * i + 5 * lt) % 30 + 2
        A_.set(T, t, lt, 5., .9, .08 * math.sin(1.4 * t))
        cam((lerp(2.4, -1.0, u), lerp(-.6, 0, u), lerp(1.3, 3.4, u)), (0, 8, lerp(-.2, -.7, u)), 18, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_little(S, T):
    """Only a little is left. Ziad with a small map on his knees... holds thumb and finger a tiny bit apart; smiles."""
    P.air("sout27", 1.1, (0, 2.6, 2.9))
    P.sun((9, 150, 20), 7.)
    sea, cl = P.Sea(-3.2), P.Clouds(9, 81)
    A_ = P.Ride(b=False, seat=False)
    P.key(1.)
    o = K.prim("cube", "lft", P.BUTT(), None, scale=(.022, .016, .012), size=2, bevel=.005)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 5.4, .8, .03, zk=dict(yaw=.10 * math.sin(2 * lt), brows=.7, pitch=.0), zh=((.24, -.44, 1.34 + .02 * math.sin(3 * lt), -.2, .8), (-.36, -.24, 1.02, -.5, .5)))
        o.location = (0, 0, -9)
        cam((lerp(1.0, .0, u), lerp(.85, 1.15, u), lerp(3.1, 3.40, u)), (.03, 2.8, 3.24), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """Many of his kin wait there, in New Zealand: a mudflat full of godwits; as if on a word all beaks go up and point to the sky."""
    P.mudflat("sout27", 1.05, seed=32, snow=False)
    P.sun((-14, 150, 17), 7.)
    Bs = []
    q = random.Random(5)
    BB = [P.Bird(1.2, "stand", (x, y, 0), r, scarf=False, tag=False, flag=False, seed=i, rich=.7) for i, (x, y, r) in enumerate(((-.75, 1.2, .5), (.70, 1.5, -.4), (.0, 2.3, .2)))]
    CC = []
    for i in range(20):
        b = BB[i % 3]
        CC.append((P.clone(b.E, (q.uniform(-4.2, 4.2), 3.2 + 6 * q.random(), 0), q.uniform(-1.2, 1.2), q.uniform(.9, 1.1)), q.random()))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .50))
        for i, b in enumerate(BB):
            pk = max(0, math.sin(3 * lt + 2 * i)) ** 3 * (1 - k)
            b.set(t, nod=lerp(.35 + .6 * pk, -.55, k), look=(0, lerp(-.5, .8, k)), wide=.6 * k, brow=.5, crouch=.3 * pk, blink=lt - .5 - .2 * i, wind=0)
        cam((lerp(-1.6, .8, u), lerp(-1.5, -1.2, u), lerp(.45, .85, u)), (0, 2.2, lerp(.55, .72, u)), 19, roll=lerp(-.06, .05, u))
        return {}
    return anim


def flags(p, q_, n=9, par=None):
    """Bunting in amber, bottle green and rust."""
    pts = [(lerp(p[0], q_[0], k), lerp(p[1], q_[1], k), lerp(p[2], q_[2], k) - .22 * math.sin(PI * k)) for k in np.linspace(0, 1, 21)]
    K.tube("bnt", pts, .006, G.INK(), par)
    c = (P.SAFF(), mat("g_gre2", (.022, .165, .105), .35, coat=.8), P.RUST())
    for i in range(n):
        x, y, z = pts[int(20 * (i + .5) / n)]
        K.mesh("bnt", [(x - .055, y, z), (x + .055, y, z), (x, y - .02, z - .13)], [(0, 1, 2)], c[i % 3], par)


def s_sign(S, T):
    """At last! I see a sign: Welcome! On a green shore a big wooden board, bunting, a tiny band of crabs; Burghi's round shadow... he himself bounces into the picture from below, beside himself with joy."""
    P.air("sout27", 1.1, (0, 2.6, 1.4))
    P.sun((12, 150, 22), 7.)
    P.mudflat("sout27", 1., seed=33, snow=False)
    for x in (-1.05, 1.05):
        K.prim("cube", "pst", O.WOOD(1), None, loc=(x, 3.2, .8), scale=(.05, .05, .95), size=2, bevel=.015)
    K.prim("cube", "pst", O.WOOD(0), None, loc=(0, 3.16, 1.42), scale=(1.32, .035, .47), size=2, bevel=.03)
    D.picture("s27a", "s27_ahlan.png", 2.46, .82, None, 0, (0, 3.118, 1.42), (0, 0, 0))
    flags((-1.3, 3.05, 2.2), (1.3, 3.05, 2.2), 11)
    for x in (-1.3, 1.3):
        K.prim("cylinder", "pst", O.WOOD(1), None, loc=(x, 3.1, 1.1), radius=.03, depth=2.2, vertices=24)
    b = P.burghi()
    P.key(.7, (0, 2.6, 1.3))

    def anim(t, lt, u):
        j = abs(math.sin(5.5 * lt))
        bu(T, t, lt, b, lerp(1.75, 1.55, u), 1.85, .45, z=-.05 + .24 * j, look=(.9, .3), wide=1, brow=.9, tilt=.14 * math.sin(5.5 * lt), arms=(2.8, 2.8), blink=9)
        cam((lerp(1.2, -.35, u), lerp(-.7, -.45, u), lerp(.75, 1.25, u)), (.35, 2.6, lerp(1.10, 1.18, u)), 18, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_bank(S, T):
    """One moment... why does he turn? The world tips: the bird lays himself on one wing; the coast with the sign slides out of the picture to the side; Burghi hangs in his seat like a flag."""
    P.air("sout27", 1.1, (0, 2.4, 2.8))
    P.sun((-6, 150, 20), 7.)
    sea = P.Sea(-3.2)
    E = K.empty("cst", (0, 0, 0))
    gm = K.pbr("g_hil", (.10, .24, .055), .9, bump=.9, bscale=5, col2=(.17, .30, .06), cscale=2)
    q = random.Random(9)
    for i in range(16):
        K.prim("ico_sphere", "cs", gm if i % 3 else G.SNOW(), E, loc=(-14 + 1.9 * i, 44 + q.uniform(-2, 2), -3.2), scale=(q.uniform(2, 3.4), 2.4, q.uniform(1.4, 3.0) * (1 if i % 3 else 1.7)), subdivisions=5)
    A_ = P.Ride()
    P.key(1.)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .60))
        sea.set(t, 5.)
        E.rotation_euler.z = -.75 * k
        A_.set(T, t, lt, 5., .7, .50 * k, bk=dict(look=(.8 * k, .2), wide=.9, brow=-.8, tilt=-.35 * k + .05 * math.sin(6 * lt), arms=(1.2, 1.2 + 1.3 * k), blink=lt - .6), zk=dict(yaw=.3 * k, brows=.6, tilt=-.2 * k))
        cam((lerp(-1.0, .5, u), lerp(-.75, -.55, u), lerp(3.2, 3.5, u)), (.05, 2.3, 3.15), 18, roll=lerp(-.04, .30, k))
        return {}
    return anim


def s_wrong(S, T):
    """He has taken the wrong turn: on the globe the gold line runs down to New Zealand, all is well... and then it bends off, to the right... to the west, out into nothing; the tiny bird follows it."""
    P.air("nite27", 1.2, (0, 4, 1))
    st = O.stars(400, 131)
    E = G.earth((0, 4.2, .9), 3.0, air=None)
    f, at = P.way(E, w=.0075)
    B = P.Bird(.17, "fly", tag=False, flag=False)
    B.E.parent = E
    n = 34
    G_ = W.Dots(n, (.80, .95, .62), 1.2, "wsh", E)
    a, b_ = at(.735), Vector(G.unit(174.6, -37.0)) * 1.012
    WP = np.array([(a.lerp(b_, i / (n - 1))).normalized() * 1.012 for i in range(n)])
    pin = K.empty("pin", b_, E)
    pin.rotation_euler = b_.to_track_quat("Z", "Y").to_euler()
    K.prim("cone", "pn", P.SAFF(), pin, loc=(0, 0, .035), rot=(PI, 0, 0), radius1=.016, radius2=.001, depth=.07, vertices=30)
    K.prim("uv_sphere", "pn", P.SAFF(), pin, loc=(0, 0, .075), radius=.020, segments=30, ring_count=20)
    K.light("AREA", (-3.2, -1.5, 4.6), 330, (1, .84, .55), 2., (0, 4, 2)).visible_glossy = False
    K.light("AREA", (3.6, 1.0, 2.4), 130, (.55, 1, .75), 1.6, (0, 4, 2)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = lerp(.60, .93, ease(seg(u, .0, .95)))
        f(k)
        G_.set(WP, np.where((np.arange(n) % 3 < 2) & (np.arange(n) / n < 1.4 * seg(u, .1, .5)), .0045, 0))
        p, d = at(k), at(k + .012) - at(k - .012)
        m = p.normalized()
        d = (d - m * d.dot(m)).normalized()
        B.E.location = m * 1.04
        B.E.rotation_euler = Matrix((d.cross(m) * -1, -d, m)).transposed().to_euler()
        B.set(t, 10., .9)
        G.aim(E, lerp(178, 166, u), lerp(-26, -34, u), (0, -1, .30))
        cam((lerp(.7, -.4, u), lerp(-.55, -.25, u), lerp(2.3, 2.6, u)), (0, 1.7, 1.75), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_reins(S, T):
    """Tell him to go back! Burghi sits on the bird's neck, pulls the saffron scarf like reins with all his might; the bird flies on, unmoved."""
    P.air("noon27", 1.1, (0, 2, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 83)
    A_ = P.Ride()
    P.key(1.)
    R1, p1 = P.ribbon(30, .035, P.SAFF())
    R2, p2 = P.ribbon(30, .035, P.SAFF())

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = .5 + .5 * math.sin(5 * lt)
        A_.set(T, t, lt, 5., .8, .04, bird=dict(look=(0, .3), brow=.1), bk=dict(y=-.62 + .10 * k, look=(.0, -.2), wide=.4, brow=-1, tilt=.08 * math.sin(5 * lt), nod=-.20 * k, arms=(1.5, 1.5), blink=9), zk=dict(yaw=.0, brows=-.2, pitch=.04))
        bpy.context.view_layer.update()
        nk = A_.B.E.matrix_world @ (A_.B.B.location + Vector((0, float(A_.B.cl[0][51]), float(A_.B.cl[1][51]))))
        q = np.linspace(0, 1, 30)[:, None]
        for s, put in ((-1, p1), (1, p2)):
            c = np.array(O.claw(s))
            n_ = np.array(nk + Vector((s * .25, 0, .30)))
            put(c * (1 - q) + n_ * q - np.array((0, 0, .10 * (1 - k))) * np.sin(PI * q), (0, .3, 1))
        cam((lerp(1.4, -.4, u), lerp(-.85, -1.0, u), lerp(3.3, 3.75, u)), (.0, 1.9, 3.10), 19, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_innocent(S, T):
    """He doesn't know that he is wrong. The bird's face, quite near, from the front: friendly, sure, innocent; he smiles... he blinks slowly, first at us, then at the endless water."""
    P.air("noon27", 1.1, (0, 2, 1.2))
    sea, cl = P.Sea(-3.0), P.Clouds(9, 85)
    B = P.Bird(3.4, "fly", loc=(.35, 3.0, .7), rot=-.45)
    P.key(.75, (0, 2, 1.2))

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        B.set(t, 5., .7, look=(.1 * math.sin(lt), .1), wide=.5, brow=.7, yaw=lerp(-.10, .30, ease(seg(u, .4, .8))), nod=.05 + .03 * math.sin(2 * lt), blink=(lt - .7) % 1.4)
        B.H.rotation_euler.y = .12 * math.sin(1.2 * lt)
        cam((lerp(.75, .0, u), lerp(-.75, -.50, u), lerp(.65, 1.10, u)), (-.12, 1.7, .92), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_posts(S, T):
    """Maybe he does not know where he goes: in the middle of the sea stands a sign post with seven empty boards; all of them turn in the wind like a mill; he flies past and nods politely."""
    P.air("noon27", 1.15, (0, 4, 1.4))
    P.sun((13, 150, 30), 6.)
    sea = P.Sea(-.7)
    K.prim("cylinder", "spo", O.WOOD(1), None, loc=(0, 4, .9), radius=.075, depth=4.4, vertices=30)
    K.prim("uv_sphere", "spo", O.GOLD(), None, loc=(0, 4, 3.15), radius=.12, segments=30, ring_count=20)
    BO = []
    c = (O.WOOD(0), P.SAFF(), mat("g_gre2", (.022, .165, .105), .35, coat=.8), P.RUST())
    for i in range(7):
        e = K.empty("bo", (0, 4, .75 + .34 * i))
        o = K.mesh("bo", [(x, y, z) for y in (-.095, -.135) for x, z in ((-.35, -.12), (1.05, -.12), (1.30, 0), (1.05, .12), (-.35, .12))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], c[i % 4], e)
        for x in (-.12, .12):
            K.prim("uv_sphere", "bo", O.BRASS(), e, loc=(x, -.14, 0), radius=.018, segments=14, ring_count=10)
        BO.append((e, (1 if i % 2 else -1) * (1.6 + .35 * i), i))
    B = P.Bird(2.6, "fly")
    P.key(.9, (0, 4, 1.6))

    def anim(t, lt, u):
        sea.set(t, 1., .10)
        for e, w_, i in BO:
            e.rotation_euler.z = .9 * i + w_ * lt
        B.E.location, B.E.rotation_euler = (lerp(3.2, -2.8, u), 5.2 + .6 * u, lerp(2.3, 1.7, u)), (0, .06, -PI / 2 + .3)
        B.set(t, 6., .9, look=(.5, 0), yaw=.4, nod=.25 * math.exp(-((u - .5) / .08) ** 2), brow=.5, wide=.2)
        cam((lerp(-1.7, 1.2, u), lerp(-1.6, -1.2, u), lerp(.2, 1.7, u)), (0, 3.6, lerp(1.9, 1.75, u)), 18, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_empty(S, T):
    """Before him another sea! The bird from behind, tiny, over a plain of water without an end; the camera rises and rises, and there is only more of it."""
    P.air("sout27", 1.15, (0, 10, 0))
    P.sun((4, 160, 13), 9.)
    sea = P.Sea(-3.)
    A_ = P.Ride(loc=(0, 6.5, .2))
    P.key(.8, (0, 7, 1))

    def anim(t, lt, u):
        sea.set(t, -5.)
        A_.set(T, t, lt, 4.6, .8, .04 * math.sin(t), yaw=PI, bk=dict(arms=(2.6, 2.6), look=(0, 0)))
        k = ease(u)
        cam((lerp(1.2, -.6, u), lerp(1.8, -5.5, k), lerp(1.7, 5.2, k)), (0, 16, lerp(.8, -.6, k)), 19, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_gauge(S, T):
    """And his tank is empty! On a brass gauge with a yellow field the red... rust needle trembles at the very end; Burghi's claw taps the glass; it falls the last bit; under it one drop hangs on the tap."""
    P.air("noon27", .7, (0, 1.2, 1.))
    P.hall(.55, seed=35)
    E = K.empty("gau", (0, 1.7, 1.12))
    V.lathe("ga", [(0, 0), (.62, 0), (.66, .05), (.66, .14), (.60, .17), (.58, .14), (.58, .10), (0, .10)], O.BRASS(), E, n=90).rotation_euler.x = PI / 2
    K.prim("cylinder", "ga", O.IVOR(), E, loc=(0, -.105, 0), rot=(PI / 2, 0, 0), radius=.575, depth=.01, vertices=90)
    for i in range(24):
        a, b_ = lerp(-2.2, 2.2, i / 24), lerp(-2.2, 2.2, (i + 1.04) / 24)
        m = P.RUST() if i < 4 else (P.SAFF() if i < 12 else mat("g_gre2", (.022, .165, .105), .35, coat=.8))
        K.mesh("ga", [(r * math.sin(x), -.112, r * math.cos(x)) for r in (.40, .50) for x in (a, b_)], [(0, 1, 3, 2)], m, E)
    N_ = K.empty("gnd", (0, -.125, 0), E)
    K.prim("cube", "ga", G.INK(), N_, loc=(0, 0, .17), scale=(.014, .004, .24), size=2, bevel=.003)
    K.prim("cylinder", "ga", O.BRASS(), N_, rot=(PI / 2, 0, 0), radius=.05, depth=.03, vertices=30)
    K.tube("ga", [(0, 0, -.62), (0, 0, -.80), (0, -.18, -.84), (0, -.20, -.93)], .045, O.BRASS(), E)
    dr = K.prim("uv_sphere", "drb", P.BUTT(), None, radius=.034, segments=30, ring_count=20)
    b = P.burghi()
    P.key(.35, (0, 1.4, 1.1))

    def anim(t, lt, u):
        tp = max(0, math.sin(16 * lt)) * (.25 < u < .6)
        N_.rotation_euler.y = lerp(-1.75, -2.22, ease(seg(u, .55, .66))) + .05 * math.sin(31 * t) * (u < .62)
        bu(T, t, lt, b, .80, 1.35, .75, z=.18, look=(.9, .1), wide=1, brow=-1, tilt=-.10, arms=(2.25 + .12 * tp, .9), blink=lt - .7)
        k = seg(u, .70, .86)
        dr.location = (0, 1.50, lerp(.165, -.4, k * k))
        dr.scale = (lerp(.6, 1, seg(u, .1, .6)),) * 2 + (lerp(.6, 1.35, seg(u, .1, .6)),)
        cam((lerp(-1.1, .15, u), lerp(-.55, -.35, u), lerp(.85, 1.20, u)), (.22, 1.5, 1.02), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_trap(S, T):
    """He can't land, nor can he go back. The bird high over the glass, alone; the camera circles; below only his own reflection, behind him only his own thin line of light."""
    P.air("dusk27", 1.1, (0, 5, 1))
    P.sun((-20, 150, 10), 8.)
    sea = P.Sea(-4., 200, (-60, 150))
    A_ = P.Ride(loc=(0, 5., 1.))
    P.key(.9, (0, 5, 1.6))

    def anim(t, lt, u):
        sea.set(t, 1.5)
        A_.set(T, t, lt, 3.6, .75, .05 * math.sin(t), bird=dict(brow=-.5, look=(0, -.2)), bk=dict(look=(0, -.5), brow=-.8, arms=(.6, .6), tilt=.12), zk=dict(pitch=.15, brows=-.3))
        a = lerp(-1.25, .55, u)
        cam((3.7 * math.sin(a), 5 - 3.9 * math.cos(a), lerp(3.2, 1.9, u)), (0, 4.8, 1.35), 19, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_fly(S, T):
    """Fly, little one. Fly... Burghi lies on the bird's neck, cheek on the feathers, strokes them with one claw; the last sun; no jokes."""
    P.air("dusk27", 1.1, (0, 2, 2.8))
    P.sun((7, 150, 9), 8.)
    sea = P.Sea(-3.2)
    A_ = P.Ride()
    P.key(.9)

    def anim(t, lt, u):
        sea.set(t, 4.)
        s = math.sin(2.1 * lt)
        A_.set(T, t, lt, 3.4, .7, .02, bk=dict(y=-.60, look=(.2, -.7), wide=-.1, brow=-.7, nod=.36, tilt=.24, arms=(1.0 + .25 * s, .7), blink=(lt - .9) % 2.2), zk=dict(pitch=.12, brows=-.2, yaw=.05))
        cam((lerp(-1.25, -.65, u), lerp(-.35, -.15, u), lerp(3.35, 3.15, u)), (.02, 1.8, 3.16), 19, roll=lerp(-.05, .03, u))
        return {}
    return anim
