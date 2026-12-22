"""FILM 3, scene 12: under the ice.

Lines: 0 Z let us see what is inside | 1 B under all this ice? | 2 B but my suit is new! | 3 Z kilometres of ice, then... | 4 B a sea! no sun, no fish. where have I seen this before? |
5 Z and at the bottom there seems to be hot water. ninety degrees! | 6 B how did they know? nobody went down | 7 Z from grains of sand, smaller than dust, that came out with the water |
8 Z and such grains are only made in hot water | 9 B the tap sends us letters! | 10 Z and in the letters also: salt, phosphorus, organic stuff | 11 B this is no letter, this is a recipe! | 12 Z the recipe of life
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import space3 as S3
    import vents as V
    from f303_powder import field, pair
    from mathutils import Euler, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 4, "NASA"), (5, 8, "Hsu 2015, Nature"), (10, 10, "Postberg 2023, Nature")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_go)), dict(t0=w(1) - .3, f=live(s_edge)), dict(t0=w(2) - .3, f=live(s_suit)), dict(t0=w(3) - .3, f=live(s_shaft)), dict(t0=w(4) - .35, f=live(s_sea)),
            dict(t0=w(4, 5) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_vents)), dict(t0=w(5, 7) - .3, f=live(s_ninety)), dict(t0=w(6) - .3, f=live(s_how)), dict(t0=w(7) - .3, f=live(s_grain)),
            dict(t0=w(7, 6) - .3, f=live(s_up)), dict(t0=w(8) - .3, f=live(s_grow)), dict(t0=w(9) - .3, f=live(s_post)), dict(t0=w(10) - .3, f=live(s_open)), dict(t0=w(10, 4) - .3, f=live(s_light)),
            dict(t0=w(10, 5) - .2, f=live(s_molecule)), dict(t0=w(11) - .3, f=live(s_chef)), dict(t0=w(12) - .3, f=live(s_life))]


def crackf(x):
    return 1.3 + .4 * math.sin(x * .5) + .15 * math.sin(x * 1.9)


def s_go(S, T):
    """Headlamps on, a rope over the shoulder, toes over the edge."""
    S3.sky((-22, 60, 15), 13)
    g, h = S3.snow(121., flat=0, crack=crackf, n=300, size=(36, 36), amp=.35, wide=.8)
    F = S3.Flakes(240, ((-7, 7), (-5, 5), (0, 5)), 6)
    z, b = pair(h, .45, -.50, PI + .5, PI - .4, -.35)
    ro = K.pbr("ro", (.95, .20, .05), .7)
    R = K.empty("rope")
    for k in range(5):
        K.prim("torus", "rp", ro, R, loc=(0, .02 * k, 0), rot=(PI / 2 + .1 * k, .1 * k, 0), major_radius=.22 + .01 * (k % 2), minor_radius=.022, major_segments=60)
    S3.lights(1.2, (0, 0, 1.2))
    K.light("AREA", (0, 1.8, -.2), 220, (.2, .75, 1), 2.4, (0, -.5, 1.4))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, (HANG[0], (-.42, -.50, 1.15, .2, .3)), ease(seg(lt, .1, .5)))
        z.location.z = h(.45, -.35) + .05 * abs(math.sin(lt * 6))
        K.face(z, brows=.8, lids=.2, jaw=T.amp(t, "Z"), yaw=.35, pitch=.10, blink=lt - .6)
        S3.wear(z)
        R.location, R.rotation_euler = (.72, -.30, h(.45, -.35) + 1.28), (0, 0, .9)
        C.act(t, 0, look=(-.5, -.5), nod=.12, arms=(.3, .3), wide=.5, blink=lt - .9)
        cam((lerp(2.5, .5, ease(u)), lerp(4.6, 4.9, u), lerp(.7, 1.4, u)), (0, 0, 1.12), 27, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_edge(S, T):
    """From below, out of the blue throat: two heads look over the rim."""
    S3.sky((3, 12, 34), 8)
    ic = K.pbr("ic", (.30, .66, .92), .14, coat=.8, sss=.35, bump=.45, bscale=2.4, col2=(.75, .93, 1), cscale=1.2)
    n, m = 120, 90
    v = []
    for j in range(m):
        z = 8. * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = 1.0 + .06 * z + .30 * K.fbm(math.cos(a) * 1.3, math.sin(a) * 1.3, z * .5, 5) + .10 * K.ridge(a * 1.2, z * .5, 3)
            v.append((r * math.cos(a) * 1.25, r * math.sin(a) * .9, z))
    K.mesh("well", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], ic)
    z_, b = S3.ziad((.62, .95, 7.2), .4), S3.burghi()
    z_.rotation_euler = (1.0, 0, .35)
    b.location, b.rotation_euler = (-.62, .95, 7.25), (.95, 0, -.35)
    K.light("AREA", (0, -1, 9.4), 210, (1, .93, .82), 2.4, (0, .3, 6))
    K.light("AREA", (0, -.4, 1.2), 90, (.10, .50, 1), 1.2, (0, 0, 8))
    K.light("AREA", (.3, -.6, 5.6), 40, (.6, .85, 1), .8, (0, 1, 8.2))

    def anim(t, lt, u):
        hands(z_, HANG)
        K.face(z_, brows=.5, lids=.4, pitch=.1, blink=lt - .8)
        S3.wear(z_)
        C.act(t, T.amp(t, "B"), look=(0, -.3), wide=1., brow=-.6, nod=.05, arms=(1.2, 1.2), blink=lt - .5)
        cam((lerp(-.25, .25, u), lerp(-.35, -.15, u), lerp(1.2, 3.0, ease(u))), (0, lerp(.35, .5, u), 8.2), 24, roll=lerp(-.35, .25, u))
        return {}
    return anim


def s_suit(S, T):
    """He has a swimming ring round his middle, with a duck's head, and no wish to get it wet."""
    g, h, F = field(122., sat=(16, 50, 13))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    ye = K.pbr("du", (1, .72, .03), .25, coat=1.)
    D = K.empty("duck")
    K.prim("torus", "d0", ye, D, major_radius=.40, minor_radius=.13, major_segments=90, minor_segments=40)
    K.tube("d1", [(.10, -.44, .05), (.13, -.54, .24), (.13, -.55, .38)], .075, ye, D)
    K.prim("uv_sphere", "d2", ye, D, loc=(.13, -.57, .44), scale=(.12, .13, .11), segments=48, ring_count=30)
    K.prim("uv_sphere", "d3", K.pbr("bk", (1, .25, .02), .3, coat=.6), D, loc=(.13, -.72, .42), scale=(.06, .08, .022), segments=30, ring_count=18)
    for s in (-1, 1):
        K.prim("uv_sphere", "d4", K.pbr("5k", (.01, .01, .02), .04, coat=1.), D, loc=(.13 + s * .06, -.67, .49), scale=(.018,) * 3, segments=16, ring_count=10)
    K.prim("uv_sphere", "d5", ye, D, loc=(-.05, .56, .10), rot=(.8, 0, 0), scale=(.06, .06, .14), segments=24, ring_count=16)
    S3.lights(1., (0, 0, 1.))

    def anim(t, lt, u):
        F.move(t)
        q = math.sin(lt * 7)
        C.act(t, T.amp(t, "B"), look=(.2, -.2), wide=.4, brow=-.8, tilt=.06 * q, arms=(1.15, 1.15), nod=.05, blink=lt - .8)
        D.location, D.rotation_euler = (0, 0, h(0, 0) + .60 + .012 * q), (.05 * q, .06 * math.sin(lt * 5), .05)
        cam((lerp(1.3, -.8, ease(u)), lerp(-3.1, -2.6, u), lerp(.9, 1.2, u)), (0, -.1, .98), 28, roll=lerp(.10, -.09, u))
        return {}
    return anim


def lamp(b_or_z, name="hl", e=60):
    L = K.light("SPOT", (0, 0, 0), e, (1, .90, .70), .06, None, angle=62, blend=.5)
    return L


def s_shaft(S, T):
    """They slide down a rope through a tube of blue glass; stripes of older and older ice run upwards past them."""
    K.world((.004, .020, .060), 1)
    ic = K.pbr("ic", (.12, .45, .85), .12, coat=.8, sss=.3, bump=.5, bscale=2.0, col2=(.55, .85, 1), cscale=1.0)
    n, m, LEN = 110, 260, 34.
    v = []
    for j in range(m):
        z = -LEN * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = 2.1 + .55 * K.fbm(math.cos(a) * 1.2, math.sin(a) * 1.2, z * .28, 5) + .14 * math.sin(z * 2.3 + math.sin(a * 2))
            v.append((r * math.cos(a), r * math.sin(a), z + 4))
    W = K.mesh("tube", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], ic)
    st = K.pbr("sst", (.75, .95, 1), .3, emit=(.25, .75, 1), es=1.0)
    for k in range(16):
        z = 2.0 - 2.05 * k
        P = []
        for i in range(97):
            a = 2 * PI * i / 96
            r = 2.02 + .55 * K.fbm(math.cos(a) * 1.2, math.sin(a) * 1.2, (z - 4) * .28, 5) + .14 * math.sin((z - 4) * 2.3 + math.sin(a * 2))
            P.append((r * math.cos(a), r * math.sin(a), z + .15 * math.sin(a * 3 + k)))
        K.tube("sr", P, .02 + .014 * (k % 3), st, W)
    K.tube("rope", [(0, 0, 9), (0, 0, -34)], .022, K.pbr("ro", (.95, .20, .05), .7))
    z_, b = S3.ziad((0, 0, 0), 0), S3.burghi()
    K.light("AREA", (-.8, -1.3, 2.6), 60, (1, .92, .80), .8, (0, 0, .6))
    K.light("AREA", (0, 0, -7), 260, (.05, .45, 1), 1.6, (0, 0, 2))
    K.light("AREA", (.8, 1.4, 3), 90, (.4, .5, 1), 1., (0, 0, 1))
    P = V.embers(40, ((-1.5, 1.5), (-1.5, 1.5), (-3, 3)), 3, (.7, .9, 1), (.008, .02), 1.5) if False else None

    def anim(t, lt, u):
        W.location.z = (lt * 6.5) % 2.05 + lt * 6.5 - (lt * 6.5) % 2.05
        z_.location = (.30 + .06 * math.sin(t * 2), .10, -.55)
        z_.rotation_euler = (.10 * math.sin(t * 2.4), .08, .35 + .4 * math.sin(lt * 1.3))
        hands(z_, ((.05, -.22, 1.98, -1., .4), (-.30, -.24, 1.70, -1., .4)))
        K.face(z_, brows=.4, lids=.1, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.12, blink=lt - .8)
        S3.wear(z_)
        b.location = (-.42, -.05, -1.7 + .05 * math.sin(t * 9))
        b.rotation_euler = (.12 * math.sin(t * 3), -.10, .3 * math.sin(lt * 1.7))
        C.act(t, 0, look=(0, -1), wide=1., brow=-.9, arms=(2.6, 2.6), shake=.8, blink=9)
        cam((lerp(-1.0, .9, ease(u)), lerp(-1.75, -1.6, u), lerp(3.6, 2.5, u)), (.05, 0, lerp(.75, .55, u)), 14, roll=lerp(-.35, .30, u))
        return {}
    return anim


def deep(col=(.002, .016, .060), n=150, seed=3, box=((-7, 7), (-3, 12), (-3, 6))):
    """Black-blue water with slow bright motes."""
    K.world(col, 1)
    V.glow("dp", (.02, .22, .75), .55, (0, 22, 2.5), (20, 2, 8))
    r = random.Random(seed)
    m = K.pbr("mt", (.6, .9, 1), .4, emit=(.35, .75, 1), es=1.6)
    M = [(K.prim("uv_sphere", "mt", m, None, scale=(1,) * 3, segments=10, ring_count=7), [r.uniform(a, b) for a, b in box], r.uniform(.006, .018), r.uniform(0, 6)) for _ in range(n)]

    def move(t):
        for o, p, s, ph in M:
            o.location = (p[0] + .15 * math.sin(t * .5 + ph), p[1], p[2] + .10 * math.sin(t * .7 + ph * 2))
            o.scale = (s, s, s)
    return move


def ceiling(z=6., amp=.9, size=(60, 60)):
    ic = K.pbr("icc", (.25, .60, .95), .15, coat=.8, sss=.3, bump=.4, bscale=1.6, col2=(.70, .92, 1), cscale=.5, emit=(.01, .10, .25), es=.5)
    return K.terrain("ceil", ic, size, 170, lambda x, y: z + amp * K.fbm(x * .22, y * .22, 4, 6) - 1.3 * max(0, K.ridge(x * .14, y * .14, 2, 5) - .5))


def s_sea(S, T):
    """The tube ends. There is nothing under them, in every direction."""
    mv = deep(n=240, box=((-14, 14), (-4, 24), (-9, 5)))
    ceiling(5.4, 1.1)
    z_, b = S3.ziad((0, 0, 0), 0), S3.burghi()
    K.tube("rope", [(.0, 0, 7), (.02, 0, 3), (0, 0, 1.4)], .012, K.pbr("ro", (.95, .20, .05), .7))
    K.light("AREA", (-2.5, -3.5, 3.5), 260, (1, .92, .80), 1.4, (0, 0, .9))
    K.light("AREA", (0, 4, 4), 900, (.10, .50, 1), 5, (0, 6, 6))
    K.light("AREA", (2.4, 2, -1), 160, (.15, .45, 1), 2, (0, 0, .8))
    BM = [K.light("SPOT", (0, 0, 0), 900, (1, .88, .62), .05, (0, -8, -3), angle=30, blend=.6) for _ in range(2)]
    BB = [K.prim("uv_sphere", "bb", K.pbr("bbm", (.75, .95, 1), .05, coat=1., emit=(.2, .6, .9), es=.5), None, segments=16, ring_count=12) for _ in range(40)]
    r = random.Random(4)
    Q = [(r.uniform(-.7, .7), r.uniform(-.4, .4), r.random(), r.uniform(.012, .035)) for _ in BB]

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, 0, .8))
        z0 = lerp(3.0, 0, k)
        z_.location = (.50, 0, z0 + .06 * math.sin(t * 1.5))
        z_.rotation_euler = (.15 * math.sin(t * 1.2), .12, .15)
        q = math.sin(lt * 3.4)
        hands(z_, ((.62, -.20, 1.45 + .15 * q, -.6, .2), (-.62, -.20, 1.45 + .15 * q, -.6, .2)))
        K.face(z_, brows=.8, lids=.5, yaw=.2, blink=lt - 1.)
        S3.wear(z_)
        b.location = (-.55, -.1, z0 + .15 + .08 * math.sin(t * 1.8))
        b.rotation_euler = (.1 * math.sin(t * 1.6), -.12, -.1)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 1.6), .1), wide=1., brow=.6, yaw=.35 * math.sin(lt * 1.6), arms=(1.6 + .4 * q, 1.6 - .4 * q), blink=lt - 1.4)
        for o, (x, y, ph, s) in zip(BB, Q):
            p = (ph + lt * .45) % 1
            o.location = (x + .1 * math.sin(p * 20 + ph * 9), y, z0 + 1.0 + 3.6 * p)
            o.scale = (s, s, s)
        for L, x in zip(BM, (.5, -.55)):
            L.location = (x, -.5, z0 + 1.5)
        c = ease(u)
        cam((lerp(-1.2, 2.4, c), lerp(-3.2, -10.5, c), lerp(.6, -1.6, c)), (0, 0, lerp(1.4, 1.3, c)), 23, roll=lerp(-.16, .10, u))
        return {}
    return anim


def s_where(S, T):
    """He taps his forehead: this water, he knows this water."""
    mv = deep(seed=5)
    b = S3.burghi()
    K.light("AREA", (-2, -3, 2.8), 170, (1, .92, .80), 1.2, (0, 0, .9))
    K.light("AREA", (1.6, 1.8, 2), 120, (.10, .50, 1), 1.4, (0, 0, .9))
    CL = K.empty("cloud", (.85, .5, 1.95))
    w = K.pbr("clw", (.75, .92, 1), .6, emit=(.20, .55, 1), es=.6)
    for x, y, s in ((-.30, -.05, .22), (0, .06, .32), (.32, -.02, .24), (.05, -.14, .24)):
        K.prim("uv_sphere", "cw", w, CL, loc=(x, 0, y), scale=(s, .06, s * .8), segments=40, ring_count=26)
    for i, s in enumerate((.075, .045, .028)):
        K.prim("uv_sphere", "cw", w, None, loc=(.52 - .12 * i, .30, 1.62 - .13 * i), scale=(s, .04, s), segments=24, ring_count=16)
    TW = K.empty("tw", (0, -.09, -.16), CL)
    V.tower("t1", .34, .06, 4, V.rock("tr", 1.2), TW, (-.06, 0, 0), n=24, m=30)
    V.tower("t2", .24, .05, 6, V.rock("tr", 1.2), TW, (.12, 0, 0), n=24, m=30)

    def anim(t, lt, u):
        mv(t)
        b.location = (-.20, 0, .08 * math.sin(t * 1.6))
        b.rotation_euler = (.06 * math.sin(t * 1.3), .08 * math.sin(t), .20)
        k = ease(seg(lt, .15, .6))
        CL.scale = (k + 1e-3,) * 3
        C.act(t, T.amp(t, "B"), look=(.5, .7), wide=.2, brow=.7, tilt=.16, arms=(.5, 2.35 + .12 * math.sin(lt * 14)), blink=lt - .9)
        cam((lerp(1.4, -.6, ease(u)), lerp(-3.1, -2.6, u), lerp(1.0, 1.3, u)), (.18, 0, 1.25), 28, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_vents(S, T):
    """The bottom: pale towers, white as candles, and warm gold water rises from them. Two small lamps come nearer."""
    mv = deep((.001, .012, .045), 160, 7, ((-10, 10), (-2, 16), (0, 8)))
    sd = K.pbr("flr", (.30, .34, .36), .9, bump=.4, bscale=4, col2=(.12, .20, .26), cscale=2)
    K.terrain("flr", sd, (60, 60), 200, lambda x, y: .8 * K.fbm(x * .22, y * .22, 8, 6) + .05 * max(0, math.hypot(x, y - 6) - 8))
    pa = K.pbr("pal", (.80, .84, .80), .7, bump=.5, bscale=5, col2=(.45, .60, .62), cscale=2.5, sss=.2)
    r = random.Random(9)
    A = []
    for i, (x, y, hh, rr) in enumerate(((-2.4, 6, 4.6, .75), (1.0, 7.5, 6.2, .95), (3.6, 5.5, 3.4, .6), (-4.8, 9, 5.2, .9), (5.8, 9.5, 4.4, .8), (-.6, 4.4, 2.0, .42))):
        V.tower("pt%d" % i, hh, rr, 11 + i, pa, None, (x, y, -.4), spires=3)
        A.append((x, y, hh * .80 - .4))
        K.light("POINT", (x, y - .3, hh * .80 - .1), 60 + 26 * hh, (1, .55, .16), .3)
        V.glow("vg%d" % i, (1, .50, .12), .50, (x, y + .5, hh * .80 + .7), (.55 + .1 * hh * .5, 1, 1.5))
    n = 1500
    J = S3.Jets(n, [(x, y, z) for x, y, z in A], h=4.2, size=.026, r0=.06, r1=.62, col=(1, .62, .20), es=2.6, glow_=0)
    z_, b = S3.ziad((0, 0, 0), 0), S3.burghi()
    for o in (z_, b):
        pass
    b.scale = (.8,) * 3
    K.light("AREA", (-3, -5, 5), 380, (.35, .65, 1), 3, (0, 5, 2))
    K.light("AREA", (0, -4, 3), 60, (1, .9, .75), 1, (0, 0, 3))

    def anim(t, lt, u):
        mv(t)
        J.move(t, 1., .30)
        z_.location = (.9, lerp(0, 1.4, u), lerp(3.2, 2.4, u) + .06 * math.sin(t * 1.5))
        z_.rotation_euler = (-.5, .1, PI - .4)
        q = math.sin(lt * 3)
        hands(z_, ((.62, -.30, 1.40 + .2 * q, -.6, .2), (-.62, -.30, 1.40 + .2 * q, -.6, .2)))
        K.face(z_)
        S3.wear(z_)
        b.location = (-.5, lerp(-.2, 1.2, u), lerp(3.0, 2.3, u) + .08 * math.sin(t * 1.8))
        b.rotation_euler = (-.45, 0, PI + .3)
        C.act(t, 0, look=(0, -.3), arms=(1.6 + .4 * q, 1.6 - .4 * q))
        cam((lerp(-2.6, 1.8, ease(u)), lerp(-5.2, -3.4, u), lerp(4.8, 3.0, u)), (lerp(-.2, .3, u), 6, 2.9), 23, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_ninety(S, T):
    """The thermometer goes in with a hiss, and the red climbs and climbs."""
    from f303_powder import therm
    mv = deep((.001, .012, .045), 90, 8)
    pa = K.pbr("pal", (.80, .84, .80), .7, bump=.5, bscale=5, col2=(.45, .60, .62), cscale=2.5, sss=.2)
    K.terrain("flr", K.pbr("flr", (.30, .34, .36), .9, bump=.4, bscale=4, col2=(.12, .20, .26), cscale=2), (30, 30), 140, lambda x, y: .5 * K.fbm(x * .3, y * .3, 12, 6) - .2)
    V.tower("pt", 1.15, .55, 17, pa, None, (.35, .4, -.3), spires=2)
    f = therm(2.1)
    b = S3.burghi()
    J = S3.Jets(900, [(.35, .4, .75)], h=3.2, size=.022, r0=.06, r1=.6, col=(1, .62, .20), es=2.6, glow_=0)
    V.glow("vg", (1, .50, .12), .50, (.4, 1.2, 1.9), (.8, 1, 1.6))
    K.light("POINT", (.35, .1, 1.0), 60, (1, .55, .16), .2)
    K.light("AREA", (-2.4, -3.4, 3.2), 220, (1, .93, .82), 1.4, (0, 0, 1.2))
    K.light("AREA", (2.4, 1.6, 2), 130, (.10, .50, 1), 1.6, (0, 0, 1))

    def anim(t, lt, u):
        mv(t)
        J.move(t, 1., .45)
        k = ease(seg(lt, .15, .85))
        f(lerp(.10, .90, k) + .01 * math.sin(t * 22) * k)
        f.root.location, f.root.rotation_euler = (.36, .02, .72), (0, .10 + .02 * math.sin(t * 20) * k, 0)
        b.location, b.rotation_euler = (-.80, -.1, .30 + .06 * math.sin(t * 1.7)), (0, -.08, .55)
        C.act(t, 0, look=(.7, lerp(-.4, .7, k)), wide=lerp(.2, 1., k), brow=lerp(.3, .9, k), arms=(.5, 1.6), nod=lerp(.1, -.16, k), blink=lt - .3)
        cam((lerp(-1.4, 1.1, ease(u)), lerp(-4.2, -3.6, u), lerp(1.0, 1.8, u)), (-.05, 0, 1.55), 27, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_how(S, T):
    """Two of them upside down and a robot who wants to see the receipt."""
    mv = deep(seed=9)
    b = S3.burghi()
    K.light("AREA", (-2, -3, 2.8), 170, (1, .92, .80), 1.2, (0, 0, .9))
    K.light("AREA", (1.6, 1.8, 2), 120, (.10, .50, 1), 1.4, (0, 0, .9))

    def anim(t, lt, u):
        mv(t)
        a = lerp(PI, PI * .12, ease(seg(lt, .4, 1.3)))
        b.rotation_euler = (0, a, .15)
        b.location = Vector((0, 0, .95 + .06 * math.sin(t * 1.7))) - Euler((0, a, .15)).to_matrix() @ Vector((0, 0, .85))
        C.act(t, T.amp(t, "B"), look=(.1, .2), wide=.3, brow=-.3, tilt=.1, arms=(1.4, 1.7), blink=lt - .8)
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.1, -2.5, u), lerp(.6, 1.2, u)), (0, 0, .98), 28, roll=lerp(.20, -.12, u))
        return {}
    return anim


def gem(par, s, seed, m):
    o = K.prim("ico_sphere", "gem", m, par, subdivisions=2)
    r = random.Random(seed)
    for v in o.data.vertices:
        v.co *= 1 + r.uniform(-.14, .14)
    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    o.scale = (s,) * 3
    return o


def s_grain(S, T):
    """A ball of dust as big as a house, a hair like a tree trunk, and in front of them a grain no larger than a pea."""
    K.world((.030, .010, .050), 1)
    V.glow("w1", (.70, .15, .55), .50, (-4, 16, 2), (12, 2, 8))
    V.glow("w2", (.05, .45, .70), .45, (7, 18, -2), (12, 2, 8))
    du = K.pbr("dust", (.42, .36, .34), .95, bump=1., bscale=6)
    r = random.Random(5)
    D = K.empty("dust", (-2.4, 4.2, .6))
    K.prim("ico_sphere", "d0", du, D, scale=(1.5,) * 3, subdivisions=5)
    for i in range(130):
        a, q = r.uniform(0, 2 * PI), r.uniform(-1, 1)
        d = Vector((math.sqrt(1 - q * q) * math.cos(a), math.sqrt(1 - q * q) * math.sin(a), q))
        s = d.orthogonal().normalized()
        K.tube("d1", [d * 1.3, d * 1.7 + s * r.uniform(-.4, .4), d * 2.0 + s * r.uniform(-.9, .9)], r.uniform(.03, .07), du, D, (1, .8, .3))
    hr = K.pbr("hair", (.16, .06, .025), .35, coat=.6, bump=.3, bscale=3)
    n = 60
    v = []
    for j in range(140):
        q = j / 139
        c = Vector((lerp(6.5, 1.6, q), 5.0, lerp(-6, 7, q) + 0))
        for i in range(n):
            a = 2 * PI * i / n
            rr = .85 + .07 * ((q * 22 + .3 * math.sin(a * 3)) % 1)
            v.append((c.x + rr * math.cos(a), c.y + rr * math.sin(a), c.z))
    K.mesh("hr", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(139) for i in range(n)], hr)
    gm = K.pbr("si", (1, .80, .30), .06, coat=1., emit=(1, .55, .10), es=1.3)
    G = [(gem(None, r.uniform(.05, .09), i, gm), r.uniform(-1.3, 1.5), r.uniform(-1.2, .6), r.uniform(-.7, 1.0), r.uniform(-2, 2)) for i in range(16)]
    K.light("AREA", (-3, -4, 5), 620, (1, .94, .86), 2.4, (0, 2, 0))
    K.light("AREA", (4, -1, -2), 260, (.8, .25, .9), 2.4, (0, 3, 0))

    def anim(t, lt, u):
        D.rotation_euler = (t * .2, t * .15, .1 * t)
        for o, x, y, z, w_ in G:
            o.location = (x + .15 * math.sin(t * .8 + w_), y, z + .15 * math.sin(t * .9 + w_ * 3))
            o.rotation_euler = (t * w_, t * .7, 0)
        cam((lerp(-1.6, .9, ease(u)), lerp(-5.8, -4.2, u), lerp(.9, .1, u)), (lerp(-.5, .2, u), 1, .25), 25, roll=lerp(.16, -.14, u))
        return {}
    return anim


def s_up(S, T):
    """Up through the crack with the golden grains, out into the stars, a cube-shaped nose waits there: Cassini."""
    pal = K.pbr("ic", (.18, .52, .90), .12, coat=.8, sss=.3, bump=.5, bscale=2.0, col2=(.65, .90, 1), cscale=1.0)
    S3.sky(None)
    n, m = 100, 150
    v = []
    for j in range(m):
        z = -16 + 16. * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = 1.25 + .45 * K.fbm(math.cos(a) * 1.2, math.sin(a) * 1.2, z * .35, 5) + 1.3 * max(0, (z + 2.2) / 2.2) ** 2
            v.append((r * math.cos(a), r * math.sin(a), z))
    K.mesh("tube", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], pal)
    r = np.random.default_rng(4)
    N = 3400
    ph, a, d, sz = r.random(N), r.uniform(0, 2 * PI, N), np.sqrt(r.random(N)), r.uniform(.012, .035, N)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 2.6), (0, 0, -2.6)], np.float32)
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    O = [K.mesh("sp%d" % q, [(0, 0, 0)] * (6 * k), [tuple(6 * i + j for j in e) for i in range(k) for e in f], m_, None, smooth=False) for q, (k, m_) in enumerate(((3000, K.pbr("sw", (.6, .9, 1), .2, emit=(.4, .8, 1), es=1.2)), (400, K.pbr("sg", (1, .75, .25), .2, emit=(1, .55, .08), es=3.))))]
    X = S3.cassini(1.)
    X["root"].location, X["root"].rotation_euler = (.4, 1.0, 10), (2.6, .2, .4)
    K.light("AREA", (0, 0, -14), 700, (.05, .45, 1), 2, (0, 0, 0))
    K.light("AREA", (-3, -3, 7), 500, (1, .93, .82), 2.5, (.4, 1, 10))
    K.light("AREA", (.4, -.4, -5), 120, (.5, .8, 1), .8, (0, 0, 2))

    def anim(t, lt, u):
        z = -15 + 24 * ((ph + t * .55) % 1)
        rr = d * (.85 + 1.6 * np.maximum(0, (z + 2) / 8) ** 1.2)
        p = np.stack([rr * np.cos(a), rr * np.sin(a), z], 1)
        kz = ease(u)
        cz = lerp(-13, 3.2, kz)
        dc = np.sqrt((p[:, 0] - lerp(.35, -.8, kz)) ** 2 + (p[:, 1] - lerp(-.35, -1.0, kz)) ** 2 + (p[:, 2] - cz) ** 2)
        near = np.clip((dc - .8) / 1.6, 0, 1)
        for o, (i0, i1), k in zip(O, ((0, 3000), (3000, 3400)), (1., 1.5)):
            o.data.vertices.foreach_set("co", (p[i0:i1, None] + c[None] * (sz[i0:i1] * k * near[i0:i1])[:, None, None]).astype(np.float32).ravel())
            o.data.update()
        X["root"].rotation_euler.z = .4 + .4 * u
        k = ease(u)
        cam((lerp(.35, -.8, k), lerp(-.35, -1.0, k), lerp(-13, 3.2, k)), (lerp(0, .25, k), lerp(.1, .6, k), lerp(-4, 10, k)), 19, roll=lerp(-.5, .35, u))
        return {}
    return anim


def s_grow(S, T):
    """In the hot kitchen of the sea floor the grains bead together like sugar on a thread. In the cold pot: nothing."""
    mv = deep((.001, .010, .040), 70, 11)
    gl = K.pbr("jar", (.75, .92, 1), .03, coat=1., alpha=.18)
    n = 80
    pr = [(.0, 0), (.50, 0), (.60, .06), (.62, .5), (.60, .95), (.64, 1.0), (.60, 1.02), (.55, .95), (.57, .5), (.54, .10), (0, .06)]
    JR = []
    for x in (-.95, .95):
        E = K.empty("jar", (x, 0, .25))
        v = [(a * math.cos(2 * PI * i / n), a * math.sin(2 * PI * i / n), c) for a, c in pr for i in range(n)]
        K.mesh("jr", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(5) for i in range(n // 2)], gl, E)
        JR.append(E)
    # cut open towards us: no glass in front of the grains, so every one of them stays sharp
    rm = K.pbr("rim", (.80, .95, 1), .05, .2, coat=1., emit=(.4, .8, 1), es=.35)
    for x, wm in ((-.95, K.pbr("wc", (.02, .22, .60), .25, coat=.6, emit=(.01, .10, .35), es=.35)), (.95, K.pbr("wh", (.85, .20, .03), .25, coat=.6, emit=(1, .20, .02), es=.45))):
        q = np.linspace(-.12, PI + .12, 60)
        v = [(.54 * math.cos(p), .54 * math.sin(p), z) for z in (.32, 1.0) for p in q] + [(0, 0, .32)]
        K.mesh("wtr", v, [(i, i + 1, 61 + i, 60 + i) for i in range(59)] + [(120, i + 1, i) for i in range(59)], wm, None, loc=(x, 0, 0))
        for z, rr in ((1.25, .62), (.30, .55)):
            K.prim("torus", "rim", rm, None, loc=(x, 0, z), major_radius=rr, minor_radius=.022, major_segments=100)
        K.tube("lin", [(x + .54 * math.cos(p), .54 * math.sin(p), 1.0) for p in q], .010, rm, None)
    ic = K.pbr("icp", (.75, .93, 1), .1, coat=1.)
    for k in range(4):
        K.prim("cube", "ice", ic, None, loc=(-1.15 + .16 * k, .1 * math.sin(k * 3), .98), rot=(.3 * k, .4, .5 * k), scale=(.085,) * 3, bevel=.02, size=2)
    V.tower("st", .5, .5, 5, V.rock("hr", 2.6), None, (.95, 0, -.14), spires=1, n=40, m=50)
    V.tower("st2", .5, .5, 6, V.rock("cr", 0., (.10, .14, .20), (.18, .25, .34)), None, (-.95, 0, -.14), spires=1, n=40, m=50)
    K.terrain("flr", K.pbr("flr", (.30, .34, .36), .9, bump=.4, bscale=4, col2=(.12, .20, .26), cscale=2), (26, 26), 120, lambda x, y: .3 * K.fbm(x * .4, y * .4, 14, 5) - .15)
    gm = K.pbr("si", (1, .80, .30), .06, coat=1., emit=(1, .55, .10), es=1.6)
    r = random.Random(6)
    G = [(gem(None, .01, i, gm), r.uniform(0, 2 * PI), r.uniform(.05, .42), r.uniform(.40, .92), r.uniform(.035, .075), r.uniform(0, .5)) for i in range(26)]
    BB = [K.prim("uv_sphere", "bb", K.pbr("bbm", (1, .85, .6), .05, coat=1., emit=(1, .5, .1), es=.6), None, segments=16, ring_count=12) for _ in range(24)]
    K.light("AREA", (-3, -4, 4), 420, (1, .94, .86), 2, (0, 0, .6))
    K.light("AREA", (-2.5, 2, 2), 130, (.10, .50, 1), 1.5, (-.9, 0, .6))
    K.light("POINT", (.95, 0, .22), 30, (1, .35, .06), .2)

    def anim(t, lt, u):
        mv(t)
        for o, a, rr, z, s, t0 in G:
            k = ease(seg(u, t0, t0 + .45))
            a2 = a + t * .9
            o.location = (.95 + rr * math.cos(a2), rr * math.sin(a2), z + .06 * math.sin(t * 2 + a * 3))
            o.scale = (s * k + 1e-4,) * 3
            o.rotation_euler = (t + a, t * 1.3, 0)
        for i, o in enumerate(BB):
            q = (i / 24 + t * .8) % 1
            o.location = (.95 + .40 * math.sin(i * 2.4) * (.6 + .4 * q), .35 * math.cos(i * 2.4), .34 + .66 * q)
            s = .012 + .018 * q
            o.scale = (s, s, s)
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-4.0, -3.2, u), lerp(1.4, .95, u)), (lerp(-.15, .35, u), 0, .62), 28, roll=lerp(-.10, .09, u))
        return {}
    return anim


def bottle(par=None, s=1.):
    """A green bottle, a cork, a rolled letter."""
    B = K.empty("btl", (0, 0, 0), par)
    n = 60
    pr = [(0, 0), (.13, 0), (.15, .03), (.15, .34), (.12, .44), (.05, .54), (.05, .66), (.065, .67), (.065, .71), (.045, .71)]
    v = [(a * math.cos(2 * PI * i / n), a * math.sin(2 * PI * i / n), c) for a, c in pr for i in range(n)]
    K.mesh("bt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)], K.pbr("btm", (.05, .60, .32), .03, coat=1., alpha=.42), B)
    K.prim("cylinder", "ck", K.pbr("ckm", (.62, .38, .18), .9), B, loc=(0, 0, .74), radius=.045, depth=.12, vertices=30)
    K.prim("cylinder", "lt", K.pbr("ltm", (.95, .88, .70), .8), B, loc=(0, 0, .25), rot=(.12, 0, 0), radius=.055, depth=.36, vertices=30)
    K.prim("torus", "rb", K.pbr("rbm", (.85, .04, .04), .5), B, loc=(0, 0, .25), rot=(.12, 0, 0), major_radius=.058, minor_radius=.012, major_segments=30)
    B.scale = (s,) * 3
    return B


def s_post(S, T):
    """The fountain is a post office: bottles with letters shoot out of the ice. One lands in his claws."""
    S3.sky((-22, 60, 16), 13)
    g, h = S3.snow(123., flat=0, crack=crackf, n=280, size=(36, 36), amp=.35, wide=.7)
    J = S3.Jets(4200, [(-4 + 1. * k, crackf(-4 + 1. * k), -2) for k in range(9)], h=10, size=.026, r0=.1, r1=1.2, glow_=0)
    b = S3.burghi()
    b.location = (-.1, -.9, h(-.1, -.9))
    BT = [bottle(None, .9) for _ in range(9)]
    r = random.Random(5)
    Q = [(r.uniform(-2.4, 2.4), r.random(), r.uniform(-3, 3), r.uniform(-1.4, .4)) for _ in BT]
    S3.lights(1.2, (0, 0, 1.2))
    K.light("AREA", (0, 1.4, .3), 260, (.3, .85, 1), 3, (0, 0, 2))
    d = .55

    def anim(t, lt, u):
        J.move(t, 1.1)
        for i, (o, (x, ph, w_, y)) in enumerate(zip(BT, Q)):
            if i == 0:
                k = seg(lt, 0, d)
                o.location = (lerp(1.2, .18, k), lerp(.9, -1.42, k), h(0, -.9) + lerp(.4, .95, k) + 1.9 * math.sin(PI * k) * .8)
                o.rotation_euler = (0, (1 - k) * 8 + .35, 0)
                continue
            p = (ph + t * .42) % 1
            o.location = (x + x * .5 * p, crackf(x) + (y - crackf(x)) * p, -.6 + 9.5 * p - 7.0 * p * p)
            o.rotation_euler = (t * w_, t * 2 + i, 0)
        k = seg(lt, d - .1, d + .1)
        C.act(t, T.amp(t, "B"), look=(.2, lerp(.8, .1, k)), wide=.7, brow=.9, tilt=.08 * math.sin(lt * 6), arms=(lerp(2.0, 1.4, k),) * 2, nod=lerp(-.15, .04, k), blink=lt - 1.)
        cam((lerp(1.8, -.7, ease(u)), lerp(-4.9, -4.3, u), lerp(.8, 1.3, u)), (0, 0, 1.35), 26, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_open(S, T):
    """Ziad unrolls the letter; out of it falls salt."""
    g, h, F = field(124., sat=(15, 50, 13))
    z = S3.ziad((0, 0, h(0, 0)), .05)
    pp = K.pbr("ltm", (.95, .88, .70), .8)
    n = 30
    L = K.mesh("let", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], pp)
    L.modifiers.new("s", "SOLIDIFY").thickness = .006
    sa = K.pbr("sa", (.97, .98, 1), .15, coat=.8, emit=(.6, .8, 1), es=.35)
    r = random.Random(8)
    SA = [(K.prim("cube", "sc", sa, None, scale=(.02,) * 3, bevel=.003, size=2), r.uniform(-.2, .2), r.random(), r.uniform(.010, .028), r.uniform(-3, 3)) for _ in range(46)]
    S3.lights(1., (0, 0, 1.3))
    d = T.w(10, 3) - T.w(10) + .15

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .7))
        hands(z, ((.30, -.46, lerp(1.32, 1.48, k), .2, .9), (-.30, -.46, lerp(1.32, 1.12, k), .2, .9)))
        v = []
        for i in range(n):
            q = i / (n - 1)
            y = -.60 - .05 * math.sin(q * PI) - (.05 * math.cos(q * 20) * (1 - k))
            zz = h(0, 0) + 1.50 - lerp(.10, .52, k) * q
            v += [(-.20, y, zz), (.20, y, zz)]
        L.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        L.data.update()
        q0 = seg(lt, d - .1, d + .1)
        for o, x, ph, s, w_ in SA:
            p = (ph + max(0, lt - d) * .55) % 1
            o.location = (x, -.72 - .25 * p, h(0, 0) + 1.22 - .75 * p)
            o.scale = (s * q0 + 1e-4,) * 3
            o.rotation_euler = (t * w_, t * 2, 0)
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), pitch=.14, yaw=.05 * math.sin(lt * 5), blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.2, .5, ease(u)), lerp(-2.7, -2.2, u), lerp(1.7, 1.45, u)), (0, 0, 1.36), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_light(S, T):
    """Phosphorus: he strikes a match on the letter. In the dark everything turns gold."""
    K.world((.006, .004, .016), 1)
    M14.stars()
    b = S3.burghi()
    MT = K.empty("mt")
    K.prim("cube", "m0", K.pbr("mw", (.75, .52, .26), .7), MT, loc=(0, 0, -.20), scale=(.012, .012, .20), size=2)
    K.prim("uv_sphere", "m1", K.pbr("mr", (.65, .04, .03), .6), MT, scale=(.024, .024, .034), segments=24, ring_count=16)
    fl = K.prim("uv_sphere", "fl", K.pbr("fl", (1, .6, .15), .4, emit=(1, .48, .10), es=12), None, scale=(.04, .04, .1), segments=30, ring_count=20)
    fi = K.prim("uv_sphere", "fi", K.pbr("fi", (1, .9, .6), .4, emit=(1, .9, .6), es=20), None, scale=(.02, .02, .05), segments=24, ring_count=16)
    L = K.light("POINT", (0, 0, 0), 0, (1, .55, .20), .06)
    G = V.glow("mg", (1, .50, .12), .40, (0, 1.4, 1.2), (1.6, 1, 1.6))
    r = random.Random(3)
    SP = [(K.prim("uv_sphere", "sp", K.pbr("fi", (1, .9, .6), .4, emit=(1, .9, .6), es=20), None, segments=8, ring_count=6), r.uniform(0, 2 * PI), r.uniform(.4, 1.2)) for _ in range(36)]
    K.light("AREA", (1.6, 1.6, 2), 50, (.25, .35, 1), 1.2, (0, 0, .9))
    d = .22

    def anim(t, lt, u):
        k = seg(lt, d, d + .10)
        p = Vector((lerp(.62, .30, ease(seg(lt, 0, d))), -.58, .98 + .10 * ease(seg(lt, 0, d))))
        MT.location, MT.rotation_euler = p, (.2, .35, 0)
        fk = 1 + .12 * math.sin(t * 23) + .6 * math.exp(-8 * max(0, lt - d))
        fl.location, fi.location = p + Vector((0, 0, .10)), p + Vector((0, -.01, .07))
        fl.scale = (.042 * k * fk + 1e-4, .042 * k + 1e-4, .11 * k * fk + 1e-4)
        fi.scale = (.02 * k + 1e-4, .02 * k + 1e-4, .05 * k + 1e-4)
        L.location, L.data.energy = p + Vector((0, -.10, .16)), 60 * k * fk
        G.hide_render = k < .5
        for o, a, v in SP:
            q = seg(lt, d, d + .55 * v)
            o.location = p + Vector((math.cos(a) * v * .8 * q, -.1 * q, math.sin(a) * v * .8 * q + .1 - .3 * q * q))
            o.scale = (.007 * (1 - q) * (q > 0) + 1e-5,) * 3
        C.act(t, 0, look=(.5, -.1), wide=lerp(.2, 1., k), brow=.6, arms=(.5, 1.5), tilt=.06, nod=.04, blink=9)
        cam((lerp(-.9, .6, ease(u)), lerp(-2.6, -2.0, u), lerp(1.3, 1.1, u)), (.10, 0, 1.08), 29, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_molecule(S, T):
    """Organic stuff: rings and tails of coloured balls that dance arm in arm."""
    K.world((.012, .030, .055), 1)
    V.glow("w1", (.05, .65, .45), .50, (-5, 14, 2), (10, 2, 7))
    V.glow("w2", (.75, .30, .05), .40, (6, 15, -1), (9, 2, 6))
    CM = dict(C=K.pbr("ac", (.06, .07, .09), .2, coat=1.), H=K.pbr("ah", (.95, .95, .95), .25, coat=.8), O=K.pbr("ao", (.90, .03, .03), .2, coat=1.), N=K.pbr("an", (.05, .15, .95), .2, coat=1.))
    bd = K.pbr("bd", (.72, .75, .8), .2, 1.)
    R_ = dict(C=.17, H=.105, O=.155, N=.16)

    def mol(at, bo):
        E = K.empty("mol")
        for e, p in at:
            K.prim("uv_sphere", "a", CM[e], E, loc=p, scale=(R_[e],) * 3, segments=36, ring_count=24)
        for i, j in bo:
            K.tube("b", [at[i][1], at[j][1]], .045, bd, E)
        return E
    hx = [(.46 * math.cos(PI / 3 * i), 0, .46 * math.sin(PI / 3 * i)) for i in range(6)]
    ho = [(.80 * math.cos(PI / 3 * i), 0, .80 * math.sin(PI / 3 * i)) for i in range(6)]
    benz = mol([("C", p) for p in hx] + [("H", p) for p in ho], [(i, (i + 1) % 6) for i in range(6)] + [(i, i + 6) for i in range(6)])
    gly = mol([("N", (-.72, 0, .1)), ("C", (-.30, 0, -.10)), ("C", (.14, 0, .12)), ("O", (.18, 0, .52)), ("O", (.55, 0, -.10)), ("H", (-.98, 0, -.08)), ("H", (-.74, 0, .38)), ("H", (-.36, .26, -.30)), ("H", (-.36, -.26, -.30)), ("H", (.82, 0, .06))],
              [(0, 1), (1, 2), (2, 3), (2, 4), (0, 5), (0, 6), (1, 7), (1, 8), (4, 9)])
    met = mol([("C", (0, 0, 0)), ("O", (.42, 0, .1)), ("H", (-.28, 0, .28)), ("H", (-.16, .28, -.22)), ("H", (-.16, -.28, -.22)), ("H", (.62, 0, -.12))], [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5)])
    ME = [(benz, -1.05, 0, .15, 1.1), (gly, .85, -.3, .35, -1.), (met, -.05, -.8, -.75, 1.6)]
    K.light("AREA", (-3, -4, 4), 480, (1, .95, .88), 2, (0, 0, 0))
    K.light("AREA", (3, -1, -1), 200, (.1, .8, .6), 2, (0, 0, 0))

    def anim(t, lt, u):
        for i, (E, x, y, z, w_) in enumerate(ME):
            q = seg(lt, .06 * i, .06 * i + .3)
            E.location = (x + .12 * math.sin(t * 2.2 + i * 2), y, z + .14 * math.sin(t * 2.8 + i))
            E.rotation_euler = (.5 * math.sin(t * 1.4 + i), t * w_, .6 * math.sin(t + i))
            E.scale = (ease(q) * (1 + .25 * math.sin(PI * q)) + 1e-3,) * 3
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-5.0, -4.3, u), lerp(.8, -.2, u)), (.05, 0, .05), 28, roll=lerp(.22, -.18, u))
        return {}
    return anim


def pot(col=(.80, .06, .04)):
    P = K.empty("pot")
    m, st = K.pbr("pt", col, .22, coat=1.), K.pbr("ps", (.75, .77, .8), .2, 1.)
    n = 90
    pr = [(0, .0), (.42, 0), (.50, .05), (.52, .30), (.53, .52), (.56, .54), (.53, .56), (.48, .52), (.47, .10), (0, .06)]
    v = [(a * math.cos(2 * PI * i / n), a * math.sin(2 * PI * i / n), c) for a, c in pr for i in range(n)]
    K.mesh("pm", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)], m, P)
    for s in (-1, 1):
        K.tube("ph", [(s * .52, -.10, .42), (s * .68, -.08, .44), (s * .68, .08, .44), (s * .52, .10, .42)], .030, st, P)
    return P


def s_chef(S, T):
    """A tall white hat, a red pot, a ladle, and stars of salt from high up."""
    g, h, F = field(125., sat=(-16, 50, 13))
    b = S3.burghi()
    b.location = (-.25, .25, h(-.25, .25))
    H = K.empty("hat")
    w = K.pbr("hw", (.96, .96, .97), .8, sss=.1)
    K.prim("cylinder", "h0", w, H, loc=(0, 0, .10), radius=.26, depth=.22, vertices=64, bevel=.01)
    for i in range(7):
        a = 2 * PI * i / 7
        K.prim("uv_sphere", "h1", w, H, loc=(.18 * math.cos(a), .18 * math.sin(a), .34), scale=(.17, .17, .17), segments=40, ring_count=26)
    K.prim("uv_sphere", "h2", w, H, loc=(0, 0, .42), scale=(.20, .20, .16), segments=40, ring_count=26)
    P = pot()
    P.location = (.30, -.55, h(.3, -.55) + .10)
    so = K.prim("cylinder", "so", K.pbr("som", (.05, .55, .80), .08, coat=1., emit=(.02, .40, .7), es=.8), None, loc=(.30, -.55, h(.3, -.55) + .56), radius=.47, depth=.02, vertices=80)
    LD = K.empty("ld")
    st = K.pbr("ps", (.75, .77, .8), .2, 1.)
    K.tube("l0", [(0, 0, 0), (0, 0, .62), (.05, 0, .70)], .018, st, LD)
    r = random.Random(2)
    BB = [(K.prim("uv_sphere", "bb", K.pbr("bbm", (.6, .95, 1), .05, coat=1., emit=(.05, .5, .8), es=.8), None, segments=20, ring_count=14), r.uniform(0, 2 * PI), r.uniform(0, .38), r.random(), r.uniform(.02, .06)) for _ in range(22)]
    SM = [K.tube("wv", [(.06 * math.sin(k * .9), 0, .07 * k) for k in range(9)], .022, K.pbr("stm", (.8, .95, 1), .9, emit=(.3, .7, 1), es=.5), None, (.2, 1, 1, .2)) for _ in range(5)]
    K.light("POINT", (.3, -.55, h(.3, -.55) + .9), 14, (.2, .8, 1), .2)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B"), look=(.3, -.3), wide=.2, brow=.9, tilt=.08 * math.sin(lt * 4), nod=.06, arms=(.9, 1.6), blink=lt - .9)
        H.location, H.rotation_euler = (-.25, .25, h(-.25, .25) + 1.62), (.04 * math.sin(lt * 5), .10 + .05 * math.sin(lt * 4), 0)
        a = lt * 5
        LD.location, LD.rotation_euler = (.30 + .20 * math.cos(a), -.55 + .20 * math.sin(a), h(.3, -.55) + .45), (.15 * math.sin(a), .25 + .15 * math.cos(a), 0)
        for o, q, d, ph, s in BB:
            p = (ph + t * 1.1) % 1
            o.location = (.30 + d * math.cos(q), -.55 + d * math.sin(q), h(.3, -.55) + .55 + .06 * p)
            o.scale = (s * math.sin(PI * p) + 1e-4,) * 3
        for i, o in enumerate(SM):
            p = (i / 5 + t * .4) % 1
            o.location = (.30 + .3 * math.sin(i * 2.4), -.55, h(.3, -.55) + .65 + .9 * p)
            o.scale = (math.sin(PI * p) + 1e-3,) * 3
        cam((lerp(1.5, -.7, ease(u)), lerp(-3.7, -3.1, u), lerp(1.5, 1.35, u)), (.03, 0, 1.15), 28, roll=lerp(-.10, .09, u))
        return {}
    return anim


def s_life(S, T):
    """Ziad says it quietly. Out of the pot unrolls a ladder of light, and turns."""
    K.world((.008, .006, .028), 1)
    M14.stars()
    V.glow("w1", (.02, .55, .45), .45, (0, 14, 3), (12, 2, 9))
    P = pot()
    z = S3.ziad((-1.05, .15, 0), .75)
    b = S3.burghi()
    b.location, b.rotation_euler = (1.05, .15, 0), (0, 0, -.75)
    K.prim("cylinder", "fl", K.pbr("flp", (.03, .04, .09), .22, coat=.8), None, loc=(0, 0, -.05), radius=5, depth=.1, vertices=100)
    cA, cB = K.pbr("dA", (.10, .95, .75), .2, coat=.8, emit=(.03, .90, .60), es=1.5), K.pbr("dB", (1, .70, .15), .2, coat=.8, emit=(1, .50, .04), es=1.5)
    rg = [K.pbr("dr%d" % i, c, .3, emit=c, es=.9) for i, c in enumerate(((1, .15, .20), (.15, .45, 1), (.65, .20, 1), (.2, .9, .4)))]
    D = K.empty("dna", (0, 0, 0))
    N = 30
    IT = []
    s0 = K.prim("uv_sphere", "b0", cA, D, segments=24, ring_count=16)
    for i in range(N):
        a = i * .42
        zz = .55 + .105 * i
        p, q = Vector((.40 * math.cos(a), .40 * math.sin(a), zz)), Vector((-.40 * math.cos(a), -.40 * math.sin(a), zz))
        o1, o2 = K.prim("uv_sphere", "bA", cA, D, loc=p, scale=(.075,) * 3, segments=24, ring_count=16), K.prim("uv_sphere", "bB", cB, D, loc=q, scale=(.075,) * 3, segments=24, ring_count=16)
        m = (p + q) / 2
        t1, t2 = K.tube("rg", [p, m], .026, rg[i % 4], D), K.tube("rg", [m, q], .026, rg[(i + 1) % 4], D)
        IT.append((i, (o1, o2), (t1, t2)))
    s0.hide_render = True
    K.light("POINT", (0, -.3, 1.6), 60, (.2, 1, .75), .4)
    K.light("AREA", (-3, -4, 3.4), 170, (1, .93, .82), 1.8, (-.3, 0, 1.2))
    K.light("AREA", (3, -3, 2.6), 90, (.5, .4, 1), 1.8, (.5, 0, 1.))

    def anim(t, lt, u):
        k = ease(seg(lt, .05, 1.35)) * N
        for i, S_, Tt in IT:
            q = seg(k, i, i + 1.5)
            for o in S_:
                o.scale = (.075 * q + 1e-4,) * 3
            for o in Tt:
                o.hide_render = q < .5
        D.rotation_euler = (0, 0, t * .9)
        hands(z, HANG)
        K.face(z, brows=.6, lids=.2, jaw=T.amp(t, "Z"), yaw=.25, pitch=lerp(0, -.22, u), blink=lt - .9)
        S3.wear(z)
        C.act(t, 0, look=(-.4, lerp(0, .9, u)), wide=1., brow=.6, arms=(.3, .3), nod=-.12 * u, blink=9)
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-4.4, -5.6, u), lerp(.8, 1.3, u)), (0, 0, lerp(1.2, 1.95, u)), 25, roll=lerp(-.08, .07, u))
        return {}
    return anim
