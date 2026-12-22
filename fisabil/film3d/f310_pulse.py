"""FILM 3, scene 10: the pulse of the moon.

Lines: 0 B Ziad! the leak is weakening! I mended it | 1 Z you did nothing | 2 B I gave it an angry look | 3 Z wait. note the time | 4 B it is back! and stronger than before |
5 Z it weakens, then strengthens, weakens, then strengthens. as if it breathes | 6 B the moon is alive! | 7 Z no. somebody is squeezing it | 8 B who can squeeze a moon? | 9 Z he is big. and near. and he has a telephone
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
    from f306_ring import space, plume
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(5, 5, "Hedman 2013, Nature"), (7, 7, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_weak)), dict(t0=w(0, 3) - .3, f=live(s_medal)), dict(t0=w(1) - .3, f=live(s_flat)), dict(t0=w(2) - .3, f=live(s_glare)), dict(t0=w(3) - .3, f=live(s_watch)),
            dict(t0=w(4) - .3, f=live(s_back)), dict(t0=w(5) - .3, f=live(s_pulse)), dict(t0=w(5, 6) - .3, f=live(s_lung)), dict(t0=w(6) - .3, f=live(s_doctor)), dict(t0=w(7) - .3, f=live(s_hand)),
            dict(t0=w(8) - .3, f=live(s_strong)), dict(t0=w(9) - .3, f=live(s_big)), dict(t0=w(9, 3) - .3, f=live(s_ring))]


def crack(x):
    return .9 + .5 * math.sin(x * .45) + .15 * math.sin(x * 1.7)


def leak(sat=(-20, 60, 15), n=7000, hh=9., size=.028, seed=71.):
    """The crack again, seen along its length: nine outlets."""
    S3.sky(sat, 13)
    g, h = S3.snow(seed, flat=0, crack=crack, n=300, size=(36, 36), amp=.4, wide=.75)
    J = S3.Jets(n, [(-6 + 1.0 * k, crack(-6 + 1.0 * k), -2) for k in range(13)], h=hh, size=size, r0=.08, r1=1.1, glow_=0)
    F = S3.Flakes(240, ((-7, 7), (-5, 5), (0, 5)), 6)
    return g, h, J, F


def s_weak(S, T):
    """The fountains sink like a soufflé. He has both arms up already."""
    g, h, J, F = leak()
    b = S3.burghi()
    b.location = (-.6, -1.3, h(-.6, -1.3))
    S3.lights(1.2, (0, 0, 1.1))
    K.light("AREA", (0, 1.2, .3), 160, (.3, .85, 1), 3, (0, 0, 2))

    def anim(t, lt, u):
        F.move(t)
        J.move(t, lerp(.85, .10, ease(u)))
        b.rotation_euler.z = lerp(PI - .7, .15, ease(seg(lt, .15, .6)))
        C.act(t, T.amp(t, "B"), look=(.1, .4), wide=.7, brow=.9, arms=(1.5 + .9 * u, 1.5 + .9 * u), nod=-.08, blink=lt - .8)
        cam((lerp(2.4, -.2, ease(u)), lerp(-5.6, -4.6, u), lerp(1.2, 1.5, u)), (-.35, 0, 1.35), 25, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_medal(S, T):
    """He has prepared a medal. He pins it on himself."""
    g, h, F = field(72., sat=(16, 50, 13))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    M = K.empty("medal")
    go = K.pbr("mg", (1, .62, .10), .12, 1.)
    K.prim("cylinder", "m0", go, M, rot=(PI / 2, 0, 0), radius=.115, depth=.03, vertices=72, bevel=.01)
    n = 5
    pts = [(.075 * (1 if i % 2 == 0 else .42) * math.sin(PI * i / 5), -.022, .075 * (1 if i % 2 == 0 else .42) * math.cos(PI * i / 5)) for i in range(10)]
    K.mesh("m1", [(0, -.034, 0)] + pts, [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], go, M, smooth=False)
    for s, c in ((-1, (.85, .05, .04)), (1, (.03, .25, .75))):
        K.prim("cube", "m2", K.pbr("mr%d" % s, c, .6), M, loc=(s * .028, .01, .17), rot=(0, s * .20, 0), scale=(.030, .006, .10), size=2)
    r = random.Random(5)
    CF = [(K.prim("cube", "cf", K.pbr("cf%d" % (i % 5), ((1, .1, .1), (1, .7, .05), (.1, .7, .3), (.1, .4, 1), (.8, .1, .8))[i % 5], .5, coat=.3), None, scale=(.022, .003, .035), size=2), r.uniform(-1.4, 1.4), r.uniform(-1.1, .8), r.random(), r.uniform(1, 5)) for i in range(80)]
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .05, .35))
        M.location = (lerp(.45, .10, k), lerp(-.75, -.385, k), h(0, 0) + lerp(1.05, .66, k))
        M.rotation_euler = (0, .10 * math.sin(t * 5), 0)
        for o, x, y, ph, v in CF:
            o.location = (x + .1 * math.sin(t * v), y, h(0, 0) + 2.7 - 2.6 * ((ph + t * .22) % 1))
            o.rotation_euler = (t * v, t * 2, v)
        C.act(t, T.amp(t, "B"), look=(-.1, .5), brow=.9, wide=.1, nod=-.16, arms=(-.1, 1.3 * (1 - k) + .2), blink=lt - .5)
        cam((lerp(-1.1, .4, ease(u)), lerp(-2.5, -2.1, u), lerp(.85, 1.0, u)), (0, 0, 1.05), 29, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_flat(S, T):
    """Ziad, arms folded. Behind him a last drop falls upwards."""
    g, h, F = field(73., sat=(-15, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .1)
    dr = K.prim("uv_sphere", "dr", K.pbr("wt", (.30, .78, 1), .03, coat=1., emit=(.03, .28, .48), es=.7), None, scale=(.06, .06, .08), segments=32, ring_count=20)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        hands(z, ((-.10, -.40, 1.20, .9, .9), (.10, -.42, 1.14, .9, .9)))
        K.face(z, brows=-.1, lids=-.40, jaw=T.amp(t, "Z"), pitch=.02, yaw=-.08 * math.sin(lt * 2), blink=lt - .5)
        S3.wear(z)
        dr.location = (.85, .8, .6 + .9 * lt)
        cam((lerp(1.1, -.3, ease(u)), lerp(-2.7, -2.2, u), lerp(1.65, 1.5, u)), (.05, 0, 1.45), 29, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_glare(S, T):
    """The angry look, once more, for the record: heat waves come off it."""
    space()
    V.glow("wr", (1, .10, .02), .55, (0, 8, 1), (7, 1, 5))
    b = S3.burghi()
    K.light("AREA", (0, -2.6, -.2), 160, (1, .22, .05), 1.2, (0, 0, 1.1))
    K.light("AREA", (-2.2, -2.4, 3), 120, (1, .92, .82), 1.2, (0, 0, 1))
    LN = [K.prim("cube", "ln", K.pbr("lnr", (1, .3, .05), .4, emit=(1, .18, .02), es=3), None, scale=(.012, .012, .30), size=2) for _ in range(30)]

    def anim(t, lt, u):
        for i, o in enumerate(LN):
            a = 2 * PI * i / 30
            r = 1.75 + .35 * math.sin(i * 5 + t * 14)
            o.location = (r * math.cos(a), 1.2, 1.12 + r * math.sin(a))
            o.rotation_euler = (0, PI / 2 - a, 0)
        C.act(t, T.amp(t, "B"), look=(0, -.1), wide=-.1, brow=-1., nod=.12, shake=.5, arms=(.35, .35), blink=9)
        cam((lerp(-.5, .1, ease(u)), lerp(-2.6, -1.35, ease(u)), lerp(.9, 1.08, u)), (0, 0, 1.17), 30, roll=lerp(-.12, .04, u))
        return {}
    return anim


def clock(par=None):
    """A fat brass stopwatch. Returns (root, big hand, small hand, button)."""
    R = K.empty("cl", (0, 0, 0), par)
    br, wh, dk, rd = K.pbr("cb", (.95, .58, .16), .18, 1.), K.pbr("cw", (.95, .93, .86), .5), K.pbr("ck", (.03, .04, .08), .5), K.pbr("cr", (.90, .04, .03), .35, coat=.6)
    K.prim("cylinder", "c0", br, R, rot=(PI / 2, 0, 0), radius=1.0, depth=.34, vertices=120, bevel=.08)
    K.prim("cylinder", "c1", wh, R, loc=(0, -.17, 0), rot=(PI / 2, 0, 0), radius=.86, depth=.03, vertices=120)
    K.prim("torus", "c2", br, R, loc=(0, -.19, 0), rot=(PI / 2, 0, 0), major_radius=.90, minor_radius=.055, major_segments=140)
    for i in range(60):
        a = 2 * PI * i / 60
        L = .13 if i % 5 == 0 else .06
        K.prim("cube", "tk", dk, R, loc=((.80 - L / 2) * math.sin(a), -.188, (.80 - L / 2) * math.cos(a)), rot=(0, a, 0), scale=(.016 if i % 5 == 0 else .007, .003, L / 2), size=2)
    H = K.empty("h", (0, -.20, 0), R)
    K.mesh("hd", [(-.035, 0, -.15), (.035, 0, -.15), (0, 0, .74)], [(0, 1, 2)], rd, H, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
    H2 = K.empty("h2", (0, -.195, 0), R)
    K.mesh("hd2", [(-.04, 0, -.08), (.04, 0, -.08), (0, 0, .46)], [(0, 1, 2)], dk, H2, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
    K.prim("uv_sphere", "hp", br, R, loc=(0, -.22, 0), scale=(.07, .04, .07), segments=30, ring_count=20)
    B = K.prim("cylinder", "bt", rd, R, loc=(0, 0, 1.18), radius=.13, depth=.22, vertices=48, bevel=.03)
    K.prim("cylinder", "bn", br, R, loc=(0, 0, 1.04), radius=.09, depth=.14, vertices=40)
    K.prim("torus", "rg", br, R, loc=(0, 0, 1.32), rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.028, major_segments=60)
    return R, H, H2, B


def s_watch(S, T):
    """Click."""
    g, h, F = field(74., sat=(15, 50, 13))
    z = S3.ziad((.45, .55, h(.45, .55)), -.15)
    R, H, H2, B = clock()
    R.scale = (.40,) * 3
    S3.lights(1., (0, 0, 1.4))
    d = T.w(3, 1) - T.w(3) + .15

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, (HANG[0], (-.42, -.50, 1.18, .1, .9)))
        k = 1 if d < lt < d + .12 else 0
        R.location = (lerp(-.45, -.20, ease(u)), -.55, h(0, 0) + 1.42 + .01 * math.sin(t * 40) * (lt > d))
        R.rotation_euler = (0, .06 * math.sin(t * 2), .12)
        B.location.z = 1.18 - .07 * k
        H.rotation_euler = (0, 2 * PI * max(0, lt - d) * .9, 0)
        H2.rotation_euler = (0, 2 * PI * max(0, lt - d) * .075, 0)
        K.face(z, brows=.3, lids=.1, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.10, blink=lt - .4)
        S3.wear(z)
        cam((lerp(-1.4, .1, ease(u)), lerp(-2.8, -2.2, u), lerp(1.2, 1.5, u)), (.0, 0, 1.50), 28, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_back(S, T):
    """It comes back from below his wheel, and takes his medal with it."""
    g, h, J, F = leak((20, 60, 16), 9000, 13., .032)
    b = S3.burghi()
    S3.lights(1.2, (0, 0, 1.4))
    K.light("AREA", (0, 1.2, .3), 320, (.3, .85, 1), 3, (0, 0, 2))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .55))
        J.move(t, lerp(.05, 1.25, k), .8)
        up = ease(seg(lt, .2, 1.3))
        b.location = (.1, -.9 + .25 * up, h(.1, -.9) + 1.25 * up + .06 * math.sin(t * 17) * k)
        b.rotation_euler = (.25 * up * math.sin(t * 5), .35 * up * math.sin(t * 4), .1 + 1.2 * up)
        C.act(t, T.amp(t, "B"), look=(0, -.8), wide=1., brow=-.9, arms=(2.2 + .4 * math.sin(t * 16), 2.2 - .4 * math.sin(t * 16)), blink=9)
        cam((lerp(-2.6, .8, ease(u)), lerp(-5.4, -6.4, u), lerp(.7, 1.0, u)), (0, 0, lerp(1.3, 2.4, u)), 24, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_pulse(S, T):
    """The whole little moon in the dark, and its plume goes out, and in, and out, in time with his words."""
    space((-24, 60, 9), 10)
    M = K.empty("mn")
    M14.moon(M, 1.0)
    P = plume(M, 12000, 4.6, 1.15, 1.0, es=1.5)
    M.rotation_euler = (0, -.30, 0)
    K.light("SUN", (0, 0, 0), 3.4, (1, .95, .86), .02, (.6, .7, -.35))
    M14.matte()
    W = [T.w(5, i) - T.w(5) + .3 for i in (0, 2, 3, 5)]

    def anim(t, lt, u):
        a, b, c, d = W
        k = lerp(1., .22, ease(seg(lt, a, a + .4))) + .85 * ease(seg(lt, b, b + .4)) - .85 * ease(seg(lt, c, c + .4)) + .95 * ease(seg(lt, d, d + .4))
        P(t, max(.15, k), .012 + .016 * k)
        s = 1 + .02 * (k - .6)
        M.scale = (s, s, 2 - s)
        cam((lerp(-3.2, 2.6, ease(u)), lerp(-8.6, -7.4, u), lerp(1.5, -.8, u)), (.2, 0, -1.7), 26, roll=lerp(.15, -.12, u))
        return {}
    return anim


def s_lung(S, T):
    """Ziad breathes, the bowl fogs, clears, fogs."""
    g, h, F = field(75., sat=(-16, 50, 13))
    z = S3.ziad((0, 0, h(0, 0)), .08)
    fg = K.prim("uv_sphere", "fog", K.pbr("fg", (.85, .93, 1), .9, alpha=.35), None, scale=(.17, .06, .13), segments=48, ring_count=30)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        q = .5 - .5 * math.cos(lt * 5.2)
        hands(z, HANG, ((.20, -.42, 1.24, .8, 1.), (-.20, -.42, 1.24, .8, 1.)), .4 + .6 * q)
        K.face(z, brows=.4 + .5 * q, lids=.3 * q, jaw=max(T.amp(t, "Z"), .1), pitch=-.05 * q, yaw=0, blink=lt - .6)
        S3.wear(z)
        fg.location = (0, -.42, h(0, 0) + 1.60)
        s = seg(math.sin(lt * 5.2 + .8), .1, 1.)
        fg.scale = (.17 * s + 1e-3, .03, .12 * s + 1e-3)
        fg.hide_render = s < .05
        cam((lerp(-.9, .3, ease(u)), lerp(-2.4, -1.9, u), lerp(1.35, 1.55, u)), (0, 0, 1.52), 31, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_doctor(S, T):
    """He listens to the ground with a stethoscope as long as a garden hose."""
    g, h, F = field(76., sat=(17, 50, 13))
    b = S3.burghi()
    b.location, b.rotation_euler = (-.35, 0, h(-.35, 0)), (0, 0, .5)
    st, bk = K.pbr("st", (.78, .80, .84), .15, 1.), K.pbr("sb", (.02, .02, .03), .4, coat=.5)
    E = K.empty("chest", (.85, -.55, h(.85, -.55) + .05))
    K.prim("cylinder", "s0", st, E, radius=.22, depth=.09, vertices=72, bevel=.02)
    K.prim("cylinder", "s1", bk, E, loc=(0, 0, .05), radius=.17, depth=.04, vertices=60)
    ro = K.pbr("rw", (.9, .06, .10), .4, emit=(1, .05, .08), es=1.5)
    RG = [K.prim("torus", "rw", ro, None, loc=(.85, -.55, h(.85, -.55) + .05), major_radius=1, minor_radius=.02, major_segments=100) for _ in range(3)]
    hz = h(-.35, 0)
    K.tube("hs", [(.85, -.55, h(.85, -.55) + .10), (.70, -.75, .55), (.25, -.75, .45), (-.10, -.55, hz + .62), (-.30, -.44, hz + .84)], .022, bk)
    for s in (-1, 1):
        K.tube("hs", [(-.30, -.44, hz + .84), (-.33 + s * .30, -.40, hz + .86), (-.35 + s * .52, -.20, hz + 1.02), (-.35 + s * .46, -.02, hz + 1.24)], .016, st)
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        F.move(t)
        bt = math.exp(-6 * ((lt * 1.8) % 1))
        E.scale = (1 + .06 * bt,) * 2 + (1 + .3 * bt,)
        for i, o in enumerate(RG):
            q = ((lt * 1.8 + i) % 3) / 3
            o.scale = (.25 + 1.6 * q, .25 + 1.6 * q, 1 - q + .01)
        C.act(t, T.amp(t, "B"), look=(.5, -.3), wide=1., brow=.9, tilt=.12, arms=(1.1, 1.5 + .4 * bt), nod=.04, blink=lt - 1.)
        cam((lerp(1.9, -.5, ease(u)), lerp(-3.4, -2.9, u), lerp(.6, 1.25, u)), (.12, 0, .92), 28, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_hand(S, T):
    """An orange glove closes slowly round a ball of snow, and water comes out between the fingers."""
    g, h, F = field(77., sat=(-15, 50, 12))
    z = S3.ziad((.25, .1, h(.25, .1)), .05)
    sb = K.prim("ico_sphere", "sb", K.pbr("sn", S3.SNOW, .55, bump=.3, bscale=20, sss=.2), None, scale=(.15,) * 3, subdivisions=5)
    wt = K.pbr("wt", (.30, .78, 1), .03, coat=1., emit=(.03, .28, .48), es=.9)
    D = [K.prim("uv_sphere", "dr", wt, None, segments=20, ring_count=14) for _ in range(26)]
    r = random.Random(3)
    Q = [(r.uniform(0, 2 * PI), r.random(), r.uniform(.4, 1.)) for _ in D]
    S3.lights(1., (0, 0, 1.3))
    d = T.w(7, 3) - T.w(7) + .2

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, d - .15, d + .25))
        q = k * (.8 + .2 * math.sin(lt * 14))
        hands(z, ((.05 - .03 * k, -.48, 1.05, .7, 1.), (-.27 + .05 * k, -.48, 1.05, .7, 1.)))
        c = Vector((.14, -.62, h(.25, .1) + 1.13))
        sb.location = c
        sb.scale = (.12 * (1 - .28 * q), .12, .12 * (1 + .10 * q))
        for o, (a, ph, v) in zip(D, Q):
            p = (ph + lt * 1.3) % 1
            o.location = c + Vector((.10 * math.cos(a) + .55 * v * p * math.cos(a), .06 * math.sin(a) - .1 * p, .10 + .75 * v * p - .6 * p * p))
            s = .024 * k * (1 - .4 * p) + 1e-4
            o.scale = (s, s, s * 1.5)
        K.face(z, brows=-.3 - .3 * k, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.02, pitch=.12 - .12 * k, blink=lt - .5)
        S3.wear(z)
        cam((lerp(1.1, -.3, ease(u)), lerp(-2.6, -1.9, u), lerp(1.7, 1.45, u)), (.16, 0, 1.47), 30, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_strong(S, T):
    """A very small moon tries to look innocent; a strongman's dumb-bell with two moons for weights drops beside Burghi."""
    g, h, F = field(78., sat=(16, 50, 13))
    b = S3.burghi()
    b.location, b.rotation_euler = (-.55, 0, h(-.55, 0)), (0, 0, .25)
    DB = K.empty("db")
    K.prim("cylinder", "bar", K.pbr("bar", (.6, .63, .67), .2, 1.), DB, rot=(0, PI / 2, 0), radius=.05, depth=1.3, vertices=40)
    for s in (-1, 1):
        E = K.empty("w", (s * .62, 0, 0), DB)
        M14.moon(E, .38, seed=3 + s)
    P = S3.puff(260, 4, .06)
    S3.lights(1., (.1, 0, .9))

    def anim(t, lt, u):
        F.move(t)
        k = seg(lt, .1, .38)
        z0 = h(.8, -.1) + .36
        j = .07 * math.exp(-6 * max(0, lt - .38)) * abs(math.sin(lt * 18)) * (lt > .38)
        DB.location = (.85, -.15, lerp(3.4, z0, k * k) + j)
        DB.rotation_euler = (0, .25 * (1 - k), .25)
        P((.85, -.15, z0 - .36), seg(lt, .38, 1.6), 2.0)
        q = seg(lt, .7, 1.)
        C.act(t, T.amp(t, "B"), look=(.8, -.2), wide=.8, brow=lerp(-.6, .8, q), yaw=.3, arms=(lerp(1.6, .6, q), lerp(1.6, 1.9, q)), tilt=.1, blink=lt - .9)
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-4.0, -3.4, u), lerp(.6, 1.2, u)), (.12, 0, .95), 27, roll=lerp(.09, -.09, u))
        return {}
    return anim


def s_big(S, T):
    """Ziad turns round. Very slowly. The whole sky behind him is Saturn, and Saturn has eyebrows."""
    import f302_client as F2
    S3.sky(None, violet=1.)
    g, h = S3.snow(79., amp=.7)
    c = F2.Client(15., (6, 46, 11.5), .24)
    z = S3.ziad((-.75, 0, h(-.75, 0)), .2)
    b = S3.burghi()
    b.location = (.35, .15, h(.35, .15))
    K.light("SUN", (0, 0, 0), 3.0, (1, .95, .86), .02, (.6, .9, -.35))
    K.light("AREA", (-3, -4, 3), 170, (1, .94, .84), 1.5, (0, 0, 1.2))
    d = T.w(9, 1) - T.w(9) + .2

    def anim(t, lt, u):
        k = ease(seg(lt, d - .1, d + .6))
        z.rotation_euler.z = lerp(.2, PI - .6, k)
        hands(z, HANG)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .5, k), pitch=-.12 * k, blink=lt - .5)
        S3.wear(z)
        b.rotation_euler.z = lerp(-.1, PI - .1, ease(seg(lt, d + .3, d + .9)))
        C.act(t, 0, look=(0, .8), wide=1., nod=-.2 * k, arms=(.3, .3), blink=9)
        c.pose(t, (-.25, -.75), .1, lerp(.2, .9, k), blink=lt - d - .5)
        cam((lerp(-1.2, .6, ease(u)), lerp(-4.4, -6.2, u), lerp(1.2, .9, u)), (lerp(-.2, .5, u), 2, lerp(1.4, 2.9, k)), lerp(27, 23, u), roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_ring(S, T):
    """A red telephone in the snow. It rings so hard that it jumps."""
    g, h, F = field(80., sat=(-15, 50, 14))
    R = S3.phone(None, (0, 0, 0))["root"]
    R.scale = (2.4,) * 3
    z0 = h(0, 0)
    P = S3.puff(120, 4, .035)
    S3.lights(1., (0, 0, .5))
    ye = K.pbr("zz", (1, .75, .1), .4, emit=(1, .6, .05), es=2.5)
    ZZ = []
    for s in (-1, 1):
        for i in range(3):
            q = K.empty("z", (0, 0, 0))
            K.tube("zz", [(0, 0, 0), (.09, 0, .05), (.05, 0, .10), (.16, 0, .16)], .014, ye, q)
            ZZ.append((q, s, i))

    def anim(t, lt, u):
        F.move(t)
        on = (lt % .75) < .5
        j = abs(math.sin(lt * 42)) * on
        R.location = (0, 0, z0 + .05 * j)
        R.rotation_euler = (0, .06 * math.sin(lt * 60) * on, .25)
        for q, s, i in ZZ:
            q.location = (s * (.55 + .06 * j), -.05, z0 + .42 + .22 * i)
            q.rotation_euler = (0, (0 if s > 0 else PI) + s * (.5 - .5 * i) * -1, 0)
            q.scale = (1.2 * on + 1e-3,) * 3
        P((0, 0, z0), (lt % .75) / .75 * .8, .9)
        cam((lerp(1.3, -.6, ease(u)), lerp(-2.6, -1.7, ease(u)), lerp(1.3, .75, u)), (0, 0, z0 + .36), 29, roll=lerp(-.16, .12, u))
        return {}
    return anim
