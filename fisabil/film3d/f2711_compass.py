"""FILM 27, scene 11: a compass without an answer. The equator; the stars that changed places; an island that smells of grilled fish; and no stop."""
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
SOURCES = [(1, 1, "PLOS Biology"), (3, 3, "PLOS Biology"), (7, 7, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_spin)), dict(t0=w(0) - .3, f=live(s_fan)), dict(t0=w(1) - .3, f=live(s_belt)), dict(t0=w(2) - .3, f=live(s_how)), dict(t0=w(3) - .3, f=live(s_bysun)), dict(t0=g(3, .34), f=live(s_bystars)),
            dict(t0=w(4) - .3, f=live(s_moved)), dict(t0=w(5) - .3, f=live(s_south)), dict(t0=w(6) - .3, f=live(s_island)), dict(t0=g(6, .52), f=live(s_smell)), dict(t0=w(7) - .3, f=live(s_atoll)), dict(t0=g(7, .52), f=live(s_past)),
            dict(t0=w(8) - .3, f=live(s_form))]


def s_spin(S, T):
    """A brass compass fills the picture, lid open, in the first light: the needle turns to the left; stops; thinks; turns to the right; faster; faster; round and round."""
    P.air("sout27", 1.1, (0, 1.2, .6))
    P.sun((-7, 150, 16), 7.)
    sea = P.Sea(-3.)
    C = P.Compass((0, 1.3, .55), 1.25)
    C.E.rotation_euler = (.35, 0, 0)
    K.light("AREA", (-1.6, .2, 2.4), 60, (1, .84, .55), .8, (0, 1.3, .5))
    P.key(.35, (0, 1.3, .5))

    def anim(t, lt, u):
        sea.set(t, 5.)
        a = 1.5 * math.sin(4 * lt) * (u < .30) + (u >= .30) * (-2.2 * (u - .30) - 34 * max(0, u - .42) ** 1.7)
        C.set(a)
        C.E.rotation_euler = (.35 + .05 * math.sin(2 * lt), .06 * math.sin(1.7 * lt), .10 * math.sin(1.1 * lt) + .03 * math.sin(40 * lt) * (u > .5))
        cam((lerp(-.75, .35, u), lerp(-.05, -.25, u), lerp(1.75, 1.45, u)), (.0, 1.32, lerp(.60, .66, u)), 23, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_fan(S, T):
    """My compass turns like a fan! He holds it before his face; the needle whirls, the flaps of his cap blow back, he enjoys the wind."""
    P.air("sout27", 1.1, (0, 2.2, 2.9))
    P.sun((10, 150, 16), 7.)
    sea, cl = P.Sea(-3.2), P.Clouds(8, 71)
    A_ = P.Ride()
    P.key(1.)
    C = P.Compass((0, 0, 0), .34)

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        A_.set(T, t, lt, 5.2, .8, .04, bk=dict(rot=.35, look=(.6, .0), wide=.5, brow=.7, tilt=.08 * math.sin(4 * lt), nod=-.06, arms=(1.2, 2.25), blink=(lt - .5) % 1.6), zk=dict(yaw=.15, brows=.6))
        bpy.context.view_layer.update()
        C.E.location, C.E.rotation_euler = O.claw(1) + Vector((.03, -.07, .16)), (1.35, 0, -.45)
        C.set(-26 * lt)
        cam((lerp(-1.0, .05, u), lerp(-.50, -.25, u), lerp(3.55, 3.40, u)), (.12, 2.1, 3.30), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_belt(S, T):
    """We are near the equator: the Earth wears a brass belt with a buckle; the tiny bird flies over it like over a hurdle; behind it hangs the compass, helpless."""
    P.air("nite27", 1.2, (0, 4, 1))
    st = O.stars(500, 121, big=1.2)
    E = G.earth((0, 5.0, 1.0), 2.3, air=None)
    G.aim(E, -172, 6, (0, -1, .10))
    K.prim("torus", "blt", O.BRASS(), E, major_radius=1.008, minor_radius=.016, major_segments=200)
    for i in range(48):
        a = 2 * PI * i / 48
        K.prim("uv_sphere", "blt", O.GOLD(), E, loc=(1.025 * math.cos(a), 1.025 * math.sin(a), 0), radius=.0075, segments=12, ring_count=8)
    f, at = P.way(E, w=.0085)
    B = P.Bird(.20, "fly", tag=False, flag=False)
    B.E.parent = E
    C = P.Compass((1.25, 2.3, .65), .55)
    C.E.rotation_euler = (1.15, 0, -.25)
    K.light("AREA", (-3.4, -1.0, 4.4), 420, (1, .84, .55), 2., (0, 4, 1)).visible_glossy = False
    K.light("AREA", (3.6, .8, 2.4), 130, (.55, 1, .75), 1.6, (0, 4, 1)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = lerp(.33, .64, ease(u))
        f(k)
        p, d = at(k), at(k + .01) - at(k - .01)
        n = p.normalized()
        d = (d - n * d.dot(n)).normalized()
        B.E.location = n * (1.06 + .05 * math.exp(-((n.z) / .10) ** 2))
        B.E.rotation_euler = Matrix((d.cross(n) * -1, -d, n)).transposed().to_euler()
        B.set(t, 10., .9)
        C.set(-3 * lt + .8 * math.sin(6 * lt))
        cam((lerp(-1.1, .7, u), lerp(-.5, .1, u), lerp(1.9, 1.15, u)), (lerp(.1, .35, u), 4, lerp(1.35, 1.05, u)), 21, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_how(S, T):
    """Then how does he know the way? Burghi lies on the bird's head, belly down... leans over the brow from above, knocks on the feathers, looks into the bird's eye from very close."""
    P.air("sout27", 1.1, (0, 1.2, 1.2))
    P.sun((-10, 150, 15), 7.)
    sea = P.Sea(-3.)
    B = P.Bird(4.4, "fly", loc=(.15, 3.1, .7))
    b = P.burghi()
    P.key(.7, (0, 1.4, 1.4))

    def anim(t, lt, u):
        sea.set(t, 5.)
        B.set(t, 5., .7, look=(-.5 + .3 * math.sin(2 * lt), .9), wide=.7, brow=.4, yaw=.05 * math.sin(lt), blink=lt - 1.)
        kn = max(0, math.sin(14 * lt)) * (.2 < u < .6)
        bu(T, t, lt, b, .15, 1.42, .1 * math.sin(2 * lt), z=1.06 + .02 * math.sin(4 * lt), look=(.1, -.9), wide=.6, brow=-.4, nod=.34 + .05 * kn, tilt=.10 * math.sin(2 * lt), arms=(1.2 + .5 * kn, .9), blink=lt - .7)
        cam((lerp(-1.45, .55, u), lerp(-1.15, -.95, u), lerp(1.55, 1.95, u)), (.1, 1.4, 1.62), 18, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_bysun(S, T):
    """Maybe by the sun: the great amber disc stands low; the bird flies across it; a thin brass protractor lies over the sky and measures the angle between beak and sun."""
    P.air("dusk27", 1.1, (0, 6, 1))
    P.sun((0, 60, 7), 9.)
    sea = P.Sea(-2.4)
    B = P.Bird(3.4, "fly", loc=(0, 7, 1.))
    E = K.empty("prt", (0, 7.6, .7))
    K.tube("pr", [(2.6 * math.cos(a), 0, 2.6 * math.sin(a)) for a in np.linspace(0, PI, 50)], .030, O.BRASS(), E)
    K.tube("pr", [(-2.6, 0, 0), (2.6, 0, 0)], .022, O.BRASS(), E)
    for i in range(37):
        a = PI * i / 36
        l = .26 if i % 6 == 0 else .13
        K.tube("pr", [((2.6 - l) * math.cos(a), 0, (2.6 - l) * math.sin(a)), (2.6 * math.cos(a), 0, 2.6 * math.sin(a))], .012, O.BRASS(), E)
    H = K.empty("prh", (0, 0, 0), E)
    K.tube("pr", [(0, -.02, 0), (2.75, -.02, 0)], .022, P.RUST(), H)
    K.light("AREA", (-3, 2, 4.5), 420, (1, .84, .55), 2., (0, 7, 1)).visible_glossy = False

    def anim(t, lt, u):
        sea.set(t, 1.)
        B.set(t, 6., .9, look=(.3, .2))
        B.E.location.x = lerp(1.6, -1.3, u)
        B.E.rotation_euler = (0, 0, -PI / 2 + .15)
        H.rotation_euler.y = -lerp(.5, 2.3, ease(u))
        cam((lerp(-1.5, 1.0, u), lerp(-.8, .2, u), lerp(-.6, 1.0, u)), (0, 7, lerp(1.9, 1.75, u)), 19, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_bystars(S, T):
    """Maybe by the stars: long exposure: all the stars draw circles round one point; the dark bird flies to its middle. And nobody has decided it yet: the circles stop... they turn back a little."""
    P.air("nite27", 1.2, (0, 8, 2))
    sea = P.Sea(-2.6)
    n, m = 90, 22
    q = np.random.default_rng(5)
    r, a0, l = 1.2 + 17 * q.random(n) ** .8, 2 * PI * q.random(n), .5 + .5 * q.random(n)
    D_ = [W.Dots(n * m // 2, c, 3.2, "trl%d" % i) for i, c in enumerate(((1, .70, .32), (.80, 1, .72)))]
    j = np.linspace(0, 1, m)[None]
    B = P.Bird(3.0, "fly", loc=(0, 9, 1.8), rot=PI)
    K.light("AREA", (-4, 4, 7), 520, (.66, 1, .80), 2., (0, 9, 2)).visible_glossy = False
    K.light("AREA", (4, 6, 4), 330, (1, .78, .42), 2., (0, 9, 2)).visible_glossy = False

    def anim(t, lt, u):
        sea.set(t, -2.)
        w_ = .9 * ease(seg(u, 0, .7)) - .12 * seg(u, .75, 1.)
        a = a0[:, None] + w_ - l[:, None] * w_ * j
        X_, Z_ = r[:, None] * np.cos(a), 5.2 + r[:, None] * np.sin(a)
        R_ = (.022 + .028 * (1 - j)) * np.ones((n, 1)) * (Z_ > -1.5)
        Q = np.stack([X_, np.full_like(X_, 26.), Z_], -1)
        for i, d in enumerate(D_):
            d.set(Q[i::2].reshape(-1, 3), R_[i::2].ravel())
        B.set(t, 6., .9)
        B.E.location.z = lerp(1.2, 2.2, u)
        cam((lerp(1.3, -.6, u), lerp(.6, 2.0, u), lerp(.2, 1.4, u)), (0, 14, lerp(3.4, 4.0, u)), 19, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_moved(S, T):
    """And the stars have changed! Who has moved the sky? Burghi stands on his seat with a spyglass at one lens, points up, outraged."""
    P.air("nite27", 1.2, (0, 2.2, 3.))
    st = O.stars(900, 124, big=1.4)
    A_ = P.Ride()
    K.light("AREA", (-3.4, -1.2, 5.2), 230, (.66, 1, .80), 2., (0, 2.2, 3)).visible_glossy = False
    K.light("AREA", (2.6, 1.2, 4.4), 190, (1, .78, .42), 1.6, (0, 2.2, 3)).visible_glossy = False
    H = K.empty("spy", (0, 0, 0))
    for i, (a, b_, r) in enumerate(((0, .15, .030), (.13, .29, .040), (.27, .44, .052))):
        K.prim("cylinder", "sp", (O.BRASS(), P.LEAT(), O.BRASS())[i], H, loc=(0, 0, (a + b_) / 2), radius=r, depth=b_ - a, vertices=40)
    K.prim("torus", "sp", O.GOLD(), H, loc=(0, 0, .44), major_radius=.052, minor_radius=.010, major_segments=40)
    hd = bpy.data.objects["b_head"]

    def anim(t, lt, u):
        st(t)
        A_.set(T, t, lt, 3.6, .7, .03, hop=.10, bk=dict(rot=-.25, look=(-.1, .9), wide=1, brow=-.8, nod=-.30, tilt=.05 * math.sin(5 * lt), arms=(2.3, 2.5 + .2 * math.sin(7 * lt)), blink=9), zk=dict(yaw=.0, pitch=-.12, brows=.5))
        bpy.context.view_layer.update()
        M_ = hd.matrix_world
        d = (M_.to_3x3() @ Vector((-.15, -1, .28))).normalized()
        H.location, H.rotation_euler = M_ @ Vector((-.155, -.33, .32)), d.to_track_quat("Z", "Y").to_euler()
        cam((lerp(1.3, -.25, u), lerp(-.55, -.35, u), lerp(2.95, 3.15, u)), (.0, 2.1, 3.42), 19, roll=lerp(-.08, .05, u))
        return {}
    return anim


CRANE = ((-2.7, .9), (-1.9, .55), (-1.1, .25), (-.3, 0), (.7, -.15), (1.5, -.1), (0, .95), (.9, 1.75), (2.0, 2.1), (.1, -.95), (1.0, -1.55), (2.1, -1.7))
CL_ = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (3, 6), (6, 7), (7, 8), (3, 9), (9, 10), (10, 11))


def s_south(S, T):
    """In the south there is another sky: gold threads join the strange stars: a crane of stars opens its wings (there is such a constellation, Grus); under it the bird, small, looks up."""
    P.air("nite27", 1.2, (0, 8, 3))
    st = O.stars(900, 125, big=1.1)
    sea = P.Sea(-2.6)
    pts = [Vector((3.5 * x + 1.5, 24, 9.0 + 2.5 * z)) for x, z in CRANE]
    m = K.pbr("g_thr", (1, .62, .16), .4, emit=(1, .56, .10), es=1.1)
    TH = []
    for i, j in CL_:
        e = K.empty("thr", pts[i])
        d = pts[j] - pts[i]
        e.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        K.prim("cylinder", "th", m, e, loc=(0, 0, .5), radius=.045, depth=1., vertices=12)
        TH.append((e, d.length))
    D_ = W.Dots(len(pts), (1, .82, .46), 4.5, "crn")
    B = P.Bird(3.0, "fly", loc=(-1.9, 9, .2), rot=PI - .5)
    K.light("AREA", (-4, 4, 7), 520, (.66, 1, .80), 2., (0, 9, 1)).visible_glossy = False
    K.light("AREA", (4, 6, 4), 330, (1, .78, .42), 2., (0, 9, 1)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        sea.set(t, -2.)
        for i, (e, l) in enumerate(TH):
            e.scale = (1, 1, max(.001, l * ease(seg(u, .06 + .05 * i, .16 + .05 * i))))
        D_.set(np.array(pts), .13 + .05 * np.sin(3 * t + np.arange(len(pts))))
        B.set(t, 6., .9, nod=-.3)
        cam((lerp(-1.6, 1.2, u), lerp(.2, 1.6, u), lerp(-.8, .6, u)), (0, 14, lerp(5.0, 5.6, u)), 18, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_island(S, T):
    """Ziad! An island! Palms! Burghi shakes Ziad... jumps in his seat, both arms to the horizon, where a small green thing lies on the sea."""
    P.air("noon27", 1.1, (0, 3, 2.6))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 73, y=(10, 70), z=(3, 8))
    E, H = P.atoll((7.4, 20, -3.1), 3.4, 30, 3)
    A_ = P.Ride(loc=(-.2, 4.2, 1.2))
    P.key(1., (0, 4, 2.4))

    def anim(t, lt, u):
        sea.set(t, -4.)
        cl.set(t, -2.)
        j = abs(math.sin(7 * lt))
        A_.set(T, t, lt, 5.2, .9, .05 * math.sin(3 * t), yaw=PI - .25, hop=.20 * j, bk=dict(look=(-.3, .1), wide=1, brow=.8, arms=(2.6 + .3 * math.sin(14 * lt), 2.6 - .3 * math.sin(14 * lt)), tilt=.12 * math.sin(7 * lt)), zk=dict(yaw=-.3))
        E.location.y = lerp(21, 16.5, u)
        cam((lerp(-2.2, -.7, u), lerp(-.2, .6, u), lerp(3.6, 2.6, u)), (1.6, 9, .8), 19, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_smell(S, T):
    """I smell grilled fish! On the white beach a small grill: three fish over the coals, a curl of smoke; the smoke draws a hand... a hook that beckons towards the sky; palms sway."""
    P.air("noon27", 1.1, (0, 2, .8))
    import aqua as AQ
    import tambora as TB
    sea = P.Sea(-.25, y=(4, 170))
    n = 120
    X_, Y_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 6.2, n))
    Z_ = -.55 * np.clip((Y_ - 2.6) / 3.4, 0, 1) ** 1.3 + .02 * np.sin(2 * X_ + np.sin(3 * Y_)) + .008 * np.sin(17 * Y_ + 2 * np.sin(3 * X_))
    K.mesh("bch", np.stack([X_, Y_, Z_], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], P.SAND(), None)
    Hs = [TB.palm(p, s, None, l, k)[1] for p, s, l, k in (((-1.9, 2.9, 0), 1.5, .5, 1), ((2.3, 3.4, -.1), 1.7, .4, 2), ((-3.2, 4.2, -.1), 1.4, .3, 3), ((3.7, 2.2, 0), 1.3, .4, 4))]
    E = K.empty("grl", (0, 1.45, .0))
    V.lathe("gr", [(0, .22), (.24, .25), (.33, .36), (.34, .42), (.32, .42), (.30, .37), (.22, .28), (0, .26)], K.pbr("g_grl", (.045, .040, .025), .4, coat=.4), E, n=60)
    for a in range(3):
        K.tube("gr", [(.2 * math.cos(2.1 * a), .2 * math.sin(2.1 * a), .26), (.32 * math.cos(2.1 * a), .32 * math.sin(2.1 * a), 0)], .014, O.BRASS(), E)
    q = random.Random(2)
    co = K.pbr("g_coa", (.9, .20, .02), .7, emit=(1, .22, .01), es=.8, bump=.8, bscale=20)
    for i in range(24):
        a, r = q.uniform(0, 6.28), .25 * q.random() ** .5
        K.prim("ico_sphere", "gr", co if i % 3 else G.INK(), E, loc=(r * math.cos(a), r * math.sin(a), .32), scale=(.045,) * 3, subdivisions=2)
    for i in range(9):
        K.tube("gr", [(-.30 + .075 * i, -.28, .425), (-.30 + .075 * i, .28, .425)], .006, O.BRASS(), E)
    F = []
    for i in range(3):
        f = AQ.fish(None, (.50, .22, .05), (.16, .07, .02), .82, i)
        f = f[0] if isinstance(f, tuple) else f
        f.location, f.rotation_euler = (-.25 + .27 * i, 1.33 + .03 * (i % 2), .72 + .05 * (i % 2)), (0, .08 * (i - 1), .12)
        K.tube("gr", [(-.25 + .27 * i, 1.34, .36), (-.25 + .27 * i, 1.33, 1.0)], .010, O.WOOD(0), None)
        F.append(f)
    m = 200
    sm = np.random.default_rng(3).random((m, 3))
    SM = W.Dots(m, (.72, .70, .52), .12, "smk")
    P.key(.6, (0, 1.6, .6))

    def anim(t, lt, u):
        sea.set(t, -.4)
        for i, h in enumerate(Hs):
            h.rotation_euler = (.05 * math.sin(1.7 * t + i), .06 * math.sin(1.3 * t + 2 * i), 0)
        k = (sm[:, 0] + .22 * t) % 1
        a = 5.2 * k
        x = .10 * np.sin(9 * k - 3 * t) * k + .42 * np.sin(np.maximum(0, a - 2.6)) * (a > 2.6)
        z = .48 + 1.5 * np.minimum(k, .75) - .30 * np.maximum(0, k - .75)
        SM.set(np.column_stack([x + .06 * k * (sm[:, 1] - .5), 1.62 + .08 * k * (sm[:, 2] - .5), z]), .012 + .045 * k * np.minimum(1, 6 * (1 - k)))
        cam((lerp(.95, -.65, u), lerp(-.55, -.35, u), lerp(.62, 1.10, u)), (0, 1.6, lerp(.62, .80, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_atoll(S, T):
    """This is Kiribati. He passed near it: from high up: the ring of white sand with its green lagoon slides below; the shadow of the bird runs over the water, over the sand, over the palms."""
    P.air("noon27", 1.15, (0, 3, 0))
    sea = P.Sea(-7.0, 200, (-60, 130))
    E, H = P.atoll((0, 4, -6.93), 4.2, 44, 5, 6)
    A_ = P.Ride(s=3.4, loc=(0, 3.2, 1.2), z=False, b=False, seat=False)
    K.light("SUN", (2, 1, 9), 1.6, (1, .90, .66), .02, (0, 4, -7))

    def anim(t, lt, u):
        sea.set(t, 2.)
        E.location = (lerp(-.8, .6, u), lerp(-1.5, 7.5, u), -6.93)
        A_.set(T, t, lt, 5.4, .9, .05 * math.sin(t))
        for i, h in enumerate(H):
            h.rotation_euler = (.06 * math.sin(1.7 * t + i), .06 * math.sin(1.3 * t + 2 * i), 0)
        cam((lerp(1.6, -1.1, u), lerp(-1.4, -.6, u), lerp(5.4, 6.6, u)), (0, 3.6, lerp(-2.2, -2.8, u)), 20, roll=lerp(.22, -.10, u))
        return {}
    return anim


def s_past(S, T):
    """...and he did not land. The island goes away behind him, smaller, smaller; Burghi turned round, one claw stretched toward it; the last palm waves."""
    P.air("noon27", 1.1, (0, 2.4, 2.8))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 75, y=(10, 80), z=(3, 8))
    E, H = P.atoll((4.6, 14, -3.1), 2.8, 26, 7)
    A_ = P.Ride()
    P.key(1.)

    def anim(t, lt, u):
        sea.set(t, 6.)
        cl.set(t, 3.)
        E.location.y = lerp(9.5, 30, u)
        for i, h in enumerate(H):
            h.rotation_euler = (.10 * math.sin(4 * t + i), .10 * math.sin(3.3 * t + 2 * i), 0)
        A_.set(T, t, lt, 5.2, .8, .04, bk=dict(rot=2.5, look=(0, 0), brow=-.9, arms=(1.0, 2.0 + .1 * math.sin(5 * lt)), tilt=.12), zk=dict(yaw=.25, pitch=.05, brows=.4))
        cam((lerp(-1.4, -.3, u), lerp(-.8, -.6, u), lerp(3.2, 4.0, u)), (.55, 3, lerp(3.1, 2.95, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_form(S, T):
    """Not even a minute?! I shall write a complaint to the company! A form with one word on it, a feather as a pen: he writes, furious; the wind takes the paper from him; it sticks on his face."""
    P.air("noon27", 1.1, (0, 2.2, 2.9))
    sea, cl = P.Sea(-3.2), P.Clouds(9, 77)
    A_ = P.Ride(z=False)
    P.key(1.)
    E = K.empty("frm", (0, 0, 0))
    K.prim("cube", "fr", O.IVOR(), E, scale=(.17, .004, .23), size=2)
    D.picture("s27f", "s27_form.png", .30, .133, E, 0, (0, -.0065, .145), (0, 0, 0))
    bx = [(0, .04 - .045 * i, 0, .13 - .03 * (i % 3 == 2), .003, .001) for i in range(5)]
    for x, z, _, a, b_, c_ in bx:
        K.prim("cube", "fr", G.INK(), E, loc=(x, -.0055, z), scale=(a, .001, b_), size=2)
    F, _ = P.feather(.42, .045, "dark")

    def anim(t, lt, u):
        sea.set(t, 5.)
        cl.set(t, 4.)
        k = ease(seg(u, .66, .74))
        s = math.sin(24 * lt) * (u < .62)
        A_.set(T, t, lt, 5.2, .8, .05 * math.sin(2 * t), bk=dict(look=(lerp(.1, 0, k), lerp(-.8, 0, k)), wide=lerp(.2, 1, k), brow=-1, nod=lerp(.12, -.05, k), tilt=.05 * s + .12 * k * math.sin(8 * lt), arms=(lerp(1.65, 2.7, k), lerp(1.75 + .06 * s, 2.7, k)), blink=9))
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.40, .16))
        p = O.claw(-1) + Vector((.17, -.12, .06))
        E.location = p.lerp(h, k)
        E.rotation_euler = (lerp(-.35, .0, k), .05 * math.sin(20 * lt) * k, lerp(.25, .02, k))
        F.location = O.claw(1) + Vector((-.10 + .05 * s, -.10, -.02 + .015 * math.sin(9 * lt)))
        F.rotation_euler = (1.0, .5, .3)
        F.scale = (lerp(1, .001, k),) * 3
        cam((lerp(-.75, .35, u), lerp(-.35, -.15, u), lerp(3.55, 3.40, u)), (.0, 2.0, 3.24), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim
