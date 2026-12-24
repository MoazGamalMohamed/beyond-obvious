"""FILM 25, scene 8: the fall. The heart drops, stops dead; a wave runs up the stairs of the star with the whole roof coming down on it, and sits down."""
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
SOURCES = [(0, 0, "OpenStax"), (2, 2, "OpenStax"), (4, 4, "Simons Foundation"), (6, 6, "Simons Foundation")]
UP = (.46, .27)                                                    # one step: tread, rise


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_fall)), dict(t0=w(0) - .3, f=live(s_earth)), dict(t0=g(0, .52), f=live(s_city)), dict(t0=w(1) - .3, f=live(s_hours)), dict(t0=w(2) - .3, f=live(s_tick)), dict(t0=e(2) + .15, f=live(s_rise)), dict(t0=w(3) - .3, f=live(s_run)),
            dict(t0=w(4) - .3, f=live(s_model)), dict(t0=w(5) - .3, f=live(s_sit)), dict(t0=w(6) - .3, f=live(s_tired)), dict(t0=w(7) - .3, f=live(s_glass)), dict(t0=w(8) - .3, f=live(s_flat)), dict(t0=w(9) - .3, f=live(s_what)), dict(t0=w(10) - .3, f=live(s_inward)), dict(t0=w(11) - .3, f=live(s_self))]


def s_fall(S, T):
    """Everything falls. Down a gold shaft, head first past us: Ziad on his back in the air, Burghi with the umbrella turned inside out, a sock, a stamp, papers."""
    SR = O.core(.30, 1.1, (0, 2, 0))
    L = O.boulders(60, 11, (.05, .30))
    q = np.random.default_rng(1).random((60, 3))
    z, b = O.ziad(), O.burghi()
    PP = [K.prim("cube", "pp", O.IVOR(), None, scale=(.10, .002, .14), size=2) for _ in range(16)]
    r = np.random.default_rng(2).random((16, 4))

    def anim(t, lt, u):
        SR.set(t)
        for (o, s), p in zip(L, q):
            a = (p[0] - 1.1 * lt) % 1
            an = 6.28 * p[1]
            o.location = ((2.2 + 1.8 * p[2]) * math.cos(an), 2.2 + (2.2 + 1.8 * p[2]) * math.sin(an), -7 + 14 * (1 - a))
            o.rotation_euler = (5 * lt * p[2], 4 * lt, 0)
        z.location, z.rotation_euler = (-.75 + .1 * math.sin(3 * lt), 2.0, -.65 + .1 * math.sin(2 * lt)), (-.75 + .25 * math.sin(2.2 * lt), .30 * math.sin(1.7 * lt), .5)
        zi(T, t, z, (.72, -.25, 1.65, .2, 0), (-.72, -.20, 1.62, .2, 0), 1, wob=.05, yaw=.2, pitch=.1, brows=.9, lids=.7, blink=9)
        bu(T, t, lt, b, .72, 1.7, -.3 + .8 * math.sin(1.4 * lt), z=-.2 + .12 * math.sin(2.6 * lt), look=(.3 * math.sin(6 * lt), .3), wide=1, brow=-.9, arms=(2.8 + .3 * math.sin(13 * lt), 2.8 - .3 * math.sin(13 * lt)), blink=9)
        b.rotation_euler.y = .45 * math.sin(1.9 * lt) + .3
        b.rotation_euler.x = .35 * math.sin(1.5 * lt)
        for o, p in zip(PP, r):
            o.location = (4 * (p[0] - .5), 1.2 + 2.5 * p[1], 2.4 * math.sin(6.28 * p[2] + .8 * lt))
            o.rotation_euler = (4 * lt * p[0], 3 * lt * p[3], 5 * p[2])
        cam((.5 * math.sin(1.2 * lt), -1.9, lerp(.9, .1, u)), (0, 2.0, .45), 18, roll=lerp(-.35, .30, u))
        return {}
    return anim


def s_earth(S, T):
    """The heart fell in: a ball as big as the Earth. The iron ball beside the real Earth: the same size, eye to eye; and then the iron one begins to sink into itself."""
    O.space()
    st = O.stars(900, 101)
    import f2504_witness as f4
    EA = f4.globe((-1.05, 3.2, 0), .92)
    IR = K.prim("ico_sphere", "irn", mat("o_irn", (.15, .13, .10), .32, bump=.7, bscale=5, coat=.5), None, loc=(1.05, 3.2, 0), subdivisions=6, radius=.92)
    gl = K.pbr("o_ir2", (1, .4, .04), .5, emit=(1, .34, .02), es=1.5)
    RG = [K.prim("torus", "irn", gl, IR, rot=(PI / 2 + .3 * i, .4 * i, 0), major_radius=.93, minor_radius=.010, major_segments=110) for i in range(3)]
    O.key(1.1, (0, 3, 0))
    l = K.light("AREA", (1.6, .6, 1.0), 60, (1, .55, .16), 1., (1.05, 3.2, 0))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .55, 1.0)) ** 2
        s = lerp(1, .50, k) * (1 + .012 * math.sin(40 * lt) * (u > .45))
        IR.scale = (s,) * 3
        IR.rotation_euler.z = .5 * lt + 5 * k
        cam((lerp(-.7, .35, u), lerp(-1.9, -1.45, u), lerp(.6, .1, u)), (lerp(-.1, .25, u), 3.2, 0), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_city(S, T):
    """...and it became as big as a town. The same ball, now tiny and glowing, hangs over the roofs of a night town and just fits between them; the windows rattle."""
    import f2505_flipbook as f5
    O.space(.5)
    st = O.stars(500, 102, up=True)
    q = random.Random(3)
    wl = K.pbr("o_wl", (1, .60, .22), .5, emit=(1, .46, .10), es=1.1)
    cs = [mat("o_hc%d" % i, c, .85, bump=.4, bscale=16) for i, c in enumerate(((.46, .22, .06), (.12, .22, .12), (.52, .36, .14), (.34, .10, .035), (.24, .20, .09)))]
    B_ = []
    for i in range(210):
        a, r = q.uniform(0, 6.283), 2.3 * q.random() ** .5
        h = q.uniform(.10, .30) + .22 * max(0, 1 - r)
        E = K.empty("hs", (r * math.cos(a), 2.6 + r * math.sin(a), 0))
        E.rotation_euler.z = q.uniform(0, 3)
        w_ = q.uniform(.05, .09)
        K.prim("cube", "hs", cs[i % 5], E, loc=(0, 0, h / 2), scale=(w_, w_, h / 2), size=2)
        K.prim("cone", "hs", mat("o_rf", (.24, .10, .03), .7), E, loc=(0, 0, h + .04), rot=(0, 0, PI / 4), radius1=w_ * 1.5, radius2=0, depth=.09, vertices=4)
        for s in (-1, 1):
            for z in np.arange(.06, h - .02, .07):
                if q.random() < .7:
                    K.prim("cube", "hw", wl, E, loc=(s * w_ * .4, -w_ - .001, z), scale=(.012, .002, .018), size=2)
                    K.prim("cube", "hw", wl, E, loc=(w_ + .001, s * w_ * .4, z), scale=(.002, .012, .018), size=2)
    K.prim("cylinder", "gd", mat("o_gr", (.09, .15, .06), .95, bump=1, bscale=20), None, loc=(0, 2.6, -.05), radius=2.9, depth=.1, vertices=100)
    IR = K.prim("ico_sphere", "irn", mat("o_irn", (.15, .13, .10), .32, bump=.7, bscale=5, coat=.5), None, subdivisions=6, radius=.62)
    for i in range(4):
        K.prim("torus", "irn", K.pbr("o_ir2", (1, .4, .04), .5, emit=(1, .34, .02), es=2.), IR, rot=(PI / 2 + .3 * i, .4 * i, 0), major_radius=.625, minor_radius=.010, major_segments=110)
    l = K.light("POINT", (0, 2.6, 1.0), 40, (1, .52, .14), .5)
    O.key(.55, (0, 2.6, .3))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .0, .5))
        IR.location = (0, 2.6, lerp(3.2, 1.18, k) + .02 * math.sin(30 * lt) * (u > .5))
        IR.rotation_euler = (.3, 2 * lt, 3 * lt)
        l.location.z = IR.location.z - .75
        cam((lerp(-1.4, .5, ease(u)), lerp(-.8, -.35, u), lerp(.55, 1.15, u)), (0, 2.6, lerp(.95, .72, u)), 21, roll=lerp(.08, -.04, u))
        return {}
    return anim


def watch(s=1.):
    """A big brass stop watch in the plane y = 0, faces -y. Returns (place, hand)."""
    E = K.empty("wtc", (0, 0, 0))
    E.scale = (s,) * 3
    K.prim("cylinder", "wt", O.BRASS(), E, rot=(PI / 2, 0, 0), radius=.50, depth=.14, vertices=90, bevel=.03)
    K.prim("cylinder", "wt", mat("o_dl", (.82, .74, .54), .5), E, loc=(0, -.068, 0), rot=(PI / 2, 0, 0), radius=.435, depth=.02, vertices=90)
    K.prim("torus", "wt", O.BRASS(), E, loc=(0, -.075, 0), rot=(PI / 2, 0, 0), major_radius=.455, minor_radius=.026, major_segments=100)
    K.prim("cylinder", "wt", O.BRASS(), E, loc=(0, 0, .56), radius=.05, depth=.12, vertices=30, bevel=.01)
    K.prim("torus", "wt", O.BRASS(), E, loc=(0, 0, .69), rot=(PI / 2, 0, 0), major_radius=.085, minor_radius=.018, major_segments=50)
    for i in range(60):
        a = 2 * PI * i / 60
        K.prim("cube", "wt", mat("o_ink", (.035, .025, .015), .7), E, loc=(.39 * math.sin(a), -.080, .39 * math.cos(a)), rot=(0, a, 0), scale=(.010 if i % 5 == 0 else .004, .002, .032 if i % 5 == 0 else .016), size=2)
    H = K.empty("wth", (0, -.088, 0), E)
    K.prim("cube", "wt", mat("o_hd", (.70, .15, .015), .4, coat=.6), H, loc=(0, 0, .15), scale=(.009, .003, .20), size=2, bevel=.002)
    K.prim("cylinder", "wt", O.BRASS(), H, rot=(PI / 2, 0, 0), radius=.028, depth=.02, vertices=30)
    return E, H


def s_hours(S, T):
    """In how many hours? He has put up a deck chair, a night cap, a thermos, and a stop watch as big as his belly: he is ready to wait."""
    O.back(3.0, seed=103)
    b = O.burghi()
    E, H = watch(.55)
    CP = K.empty("ncp", (0, .02, .40), bpy.data.objects["b_head"])
    K.tube("nc", [(0, 0, -.06), (.02, 0, .08), (.12, 0, .22), (.27, 0, .22), (.36, 0, .08)], .26, mat("o_nc", (.70, .30, .03), .85, bump=.6, bscale=60, sss=.1), CP, [1.15, .95, .6, .32, .16])
    K.prim("torus", "nc", O.IVOR(), CP, loc=(0, 0, -.06), major_radius=.29, minor_radius=.045, major_segments=60)
    K.prim("ico_sphere", "nc", O.IVOR(), CP, loc=(.375, 0, .04), subdivisions=4, radius=.055)
    CB = K.empty("chr", (0, .62, 0))
    for s in (-1, 1):
        K.tube("dc", [(s * .42, -.55, .02), (s * .42, .55, .95)], .022, O.WOOD(1), CB)
        K.tube("dc", [(s * .46, .55, .02), (s * .46, -.45, .50)], .022, O.WOOD(1), CB)
    n = 14
    v = []
    for i in range(n):
        f = i / (n - 1)
        v += [(s * .40, lerp(-.42, .52, f), lerp(.34, .92, f) - .22 * math.sin(PI * f)) for s in (-1, 1)]
    K.mesh("dc", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], O.EMER(), CB)

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .42, .12, z=-.10, look=(.1, lerp(-.5, .1, seg(u, .4, .6))), wide=.3, brow=.5, tilt=.10 * math.sin(2 * lt), nod=-.05, arms=(1.5, 1.35), blink=lt - .8)
        bpy.context.view_layer.update()
        q = O.claw(1)
        E.location, E.rotation_euler = q + Vector((.02, -.10, .0)), (-.10, 0, .20)
        H.rotation_euler.y = .02
        cam((lerp(-.45, .30, u), lerp(-1.75, -1.55, u), lerp(1.25, 1.05, u)), (.05, .45, lerp(1.05, 1.0, u)), 21, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_tick(S, T):
    """In less than a second. The dial fills the picture: the red hand shakes, moves... not even one line; the watch glass cracks; a thin gold flash."""
    O.back(2.6, seed=104, k=.8)
    E, H = watch(1.5)
    E.location = (0, .4, 1.1)
    q = random.Random(4)
    CR = []
    for i in range(9):
        a = 2 * PI * i / 9 + q.uniform(-.2, .2)
        P, r = [(0, -.13, 0)], 0
        for j in range(6):
            r += q.uniform(.05, .09)
            a += q.uniform(-.3, .3)
            P.append((r * math.sin(a), -.13, r * math.cos(a)))
        o = K.tube("crk", P, .0028, K.pbr("o_cr", (1, .95, .8), .2, emit=(1, .85, .55), es=.6), E, [1.4, 1, .8, .5, .2])
        CR.append(o)
    gl = K.pbr("o_wg", (.96, 1, .96), .02, coat=1., alpha=.08)
    X.thin(K.prim("cylinder", "wg", gl, E, loc=(0, -.115, 0), rot=(PI / 2, 0, 0), radius=.44, depth=.01, vertices=90))

    def anim(t, lt, u):
        k = seg(u, .40, .46)
        H.rotation_euler.y = 2 * PI / 60 * (.25 * k + .03 * math.sin(60 * lt) * (u < .4))
        for o in CR:
            o.hide_render = u < .52
        s = .012 * math.exp(-9 * max(0, u - .52)) * (u > .52)
        E.location.x = s * math.sin(70 * lt)
        cam((lerp(.35, .02, ease(u)), lerp(-1.05, -.62, ease(u)), lerp(1.45, 1.42, u)), (0, .4, lerp(1.22, 1.40, ease(u))), 27, roll=lerp(.12, -.05, u))
        return {}
    return anim


def stairs(n=16, w=1.6, x0=-3.6, z0=-1.3):
    """Stairs of baked gold up to the right (+x); the way out of the star is at the top."""
    m = [mat("o_sr%d" % i, c, .6, bump=.35, bscale=7, coat=.2) for i, c in enumerate(((.42, .19, .04), (.52, .26, .06)))]
    for i in range(n):
        x, z = x0 + UP[0] * i, z0 + UP[1] * i
        K.prim("cube", "sr", m[i % 2], None, loc=(x, 1.2, z - .9), scale=(UP[0] / 2, w / 2 + .4, .9), size=2, bevel=.015)
    for i in range(0, n, 1):
        x, z = x0 + UP[0] * i, z0 + UP[1] * i
        K.prim("cylinder", "sr", O.BRASS(), None, loc=(x, 2.35, z + .40), radius=.018, depth=.80, vertices=14)
    K.tube("sr", [(x0 + UP[0] * i, 2.35, z0 + UP[1] * i + .82) for i in range(n)], .035, O.WOOD(1))
    return lambda x: z0 + UP[1] * (x - x0) / UP[0]


def rain_(n=46, seed=1, s=(.07, .24)):
    """The falling roof. set(t, k, box)."""
    L_ = O.boulders(n, seed, s)
    q = np.random.default_rng(seed).random((n, 4))

    def f(t, v=1., x=(-3, 3), y=(.6, 2.6), z=(3.6, -2.5)):
        for (o, r), p in zip(L_, q):
            a = (p[0] + v * t * (.8 + .4 * p[3])) % 1
            o.location = (lerp(x[0], x[1], p[1]), lerp(y[0], y[1], p[2]), lerp(z[0], z[1], a * a * .5 + a * .5))
            o.rotation_euler = (5 * a + 6 * p[1], 4 * a, 0)
    return f


def s_rise(S, T):
    """A wave rises from below. The dark stair well; far down a gold gleam, it comes up round the bend: foam, two eyes, a yell."""
    SR = O.core(.13, .8, (0, 1, 0))
    H_z = stairs()
    WV = O.Wave((0, 0, 0), .95, .45)
    l = K.light("POINT", (0, 0, 0), 60, (1, .50, .12), .4)
    R_ = rain_(26, 3, (.05, .15))

    def anim(t, lt, u):
        SR.set(t)
        R_(t, .5)
        x = lerp(-3.4, -.1, ease(u) ** 1.2)
        hop = abs(math.sin(8 * lt))
        WV.E.location = (x, 1.15, H_z(x) + .10 + .14 * hop)
        WV.set(t, 1.05 + .10 * hop, (.4, .4), 1, 9, .9, brow=.9, lean=.0, tilt=.10)
        l.location = (x + .5, .2, H_z(x) + 1.0)
        cam((lerp(1.9, 1.3, u), lerp(-1.9, -2.3, u), lerp(1.7, 1.0, u)), (lerp(-1.6, -.2, u), 1.1, lerp(-.2, .75, u)), 20, roll=lerp(.14, -.04, u))
        return {}
    return anim


def s_run(S, T):
    """A wave! It climbs! This is the explosion! She takes the steps two at a time; Burghi runs up in front of her backwards with both arms in the air."""
    SR = O.core(.24, 1., (0, 1, .8))
    H_z = stairs(26, x0=-7)
    WV = O.Wave((0, 0, 0), .95, .30)
    b = O.burghi()
    R_ = rain_(30, 4)

    def anim(t, lt, u):
        SR.set(t)
        X0 = 1.5 * lt
        x = -.75 + X0
        hop = abs(math.sin(7 * lt))
        WV.E.location = (x, 1.25, H_z(x) + .05 + .16 * hop)
        WV.set(t, 1.02 + .10 * hop, (.4, .2), 1, 9, .8, brow=.8, tilt=.08)
        xb = X0 + .85
        bu(T, t, lt, b, xb, 1.0, -.75, z=H_z(xb) + .06 + .10 * abs(math.sin(9 * lt)), look=(-.7, .1), wide=1, brow=.9, tilt=.08 * math.sin(9 * lt), arms=(2.7 + .3 * math.sin(16 * lt), 2.7 - .3 * math.sin(16 * lt)), blink=lt - .8)
        R_(t, .6, x=(X0 - 3, X0 + 3), z=(H_z(X0) + 4, H_z(X0) - 2))
        c = H_z(X0)
        cam((X0 + lerp(.6, -.2, u), lerp(-2.4, -2.0, u), c + lerp(1.0, 1.25, u)), (X0 + .05, 1.1, c + .82), 20, roll=lerp(-.07, .05, u) + .006 * math.sin(38 * lt))
        return {}
    return anim


def s_model(S, T):
    """That is how stars explode... if the wave gets to the surface. In the black: a star cut open like a melon; from the core a gold ring runs outwards through the shells; it touches the rim: the whole star flies apart into sparks."""
    O.space()
    st = O.stars(900, 105)
    E = K.empty("cut", (0, 3, 0))
    CO = [(.34, .055, .012), (.62, .16, .014), (.82, .34, .03), (.95, .56, .10), (1, .80, .36)]
    PT = []
    for j in range(5):
        r = 1.15 - .21 * j
        m = K.pbr("o_sh%d" % j, CO[j], .6, emit=CO[j], es=.35 + .10 * j, bump=.4, bscale=10)
        n, k = 72, 30
        v = [(r * math.sin(PI * i / (k - 1)) * math.cos(PI * h / (n - 1)), r * math.sin(PI * i / (k - 1)) * math.sin(PI * h / (n - 1)), r * math.cos(PI * i / (k - 1))) for h in range(n) for i in range(k)]
        if j == 0:
            PT.append(K.mesh("cu", v, [(h * k + i, h * k + i + 1, (h + 1) * k + i + 1, (h + 1) * k + i) for h in range(n - 1) for i in range(k - 1)], m, E))
        r2 = r - .21 if j < 4 else 0
        w_ = []
        for i in range(n + 1):
            a = 2 * PI * i / n
            w_ += [(r * math.cos(a), -.004 * j, r * math.sin(a)), (r2 * math.cos(a), -.004 * j, r2 * math.sin(a))]
        PT.append(K.mesh("cu", w_, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], m, E, smooth=False))
    HT = K.prim("uv_sphere", "ht", mat("o_irn", (.15, .13, .10), .32, bump=.7, bscale=5, coat=.5), E, loc=(0, 0, 0), radius=.09, segments=40, ring_count=26)
    rm = K.pbr("o_rn", (1, .85, .45), .4, emit=(1, .78, .32), es=3.)
    RG = K.prim("torus", "rn", rm, E, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.028, major_segments=120)
    n = 3000
    q = np.random.default_rng(8)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    v = .35 + .65 * q.random(n)
    D1, D2 = W.Dots(n // 2, (1, .62, .16), 2.6, "o_x1"), W.Dots(n // 2, (1, .26, .02), 2.0, "o_x2")
    l = K.light("POINT", (0, .5, 0), 0, (1, .70, .32), .3)

    def anim(t, lt, u):
        st(t)
        a = seg(u, .12, .66)
        RG.scale = (lerp(.10, 1.15, a),) * 2 + (1 + a,)
        k = seg(u, .66, 1)
        x = 1 - (1 - k) ** 2.5
        for o in PT + [RG]:
            o.hide_render = k > 0
        P = np.array([0, 3, 0]) + d * (v * (1.1 + 2.4 * x))[:, None]
        far = np.array([0, 60, 0])
        s_ = (.014 + .016 * (1 - k)) * (k > 0)
        D1.set(P[:n // 2] if k > 0 else P[:n // 2] * 0 + far, s_)
        D2.set(P[n // 2:] if k > 0 else P[n // 2:] * 0 + far, s_ * 1.3)
        l.data.energy = 300 * math.exp(-3 * k) * (k > 0)
        cam((lerp(-1.7, .3, ease(u)), lerp(-.2, -.6, u), lerp(1.0, .15, u)), (0, 3, 0), 20, roll=lerp(-.08, .04, u))
        return {}
    return anim


def on_step(H_z, x):
    i = round((x + 3.6) / UP[0])
    return -1.3 + UP[1] * i


def s_sit(S, T):
    """Why did she sit down? The wave in the middle of the stairs: she slows, the comb drops, she lowers herself on to a step, puff; stones patter round her; Burghi comes back two steps and looks at her from below."""
    SR = O.core(.20, 1., (0, 1, .6))
    H_z = stairs()
    WV = O.Wave((0, 0, 0), .95, .12)
    b = O.burghi()
    R_ = rain_(34, 6)

    def anim(t, lt, u):
        SR.set(t)
        R_(t, .8, y=(1.0, 2.8))
        k = ease(seg(u, .05, .5))
        x = lerp(-.75, -.30, ease(seg(u, 0, .3)))
        WV.E.location = (x, 1.35, H_z(x) + .02)
        pf = math.sin(9 * lt)
        WV.set(t, lerp(1.05, .66, k) + .035 * pf * k, (.3, lerp(.2, -.3, k)), lerp(.8, -.1, k), lt - 1.1, .4 + .3 * pf, brow=lerp(.4, -.9, k), tilt=-.05 * k)
        bu(T, t, lt, b, .95, .85, -.95, z=H_z(.95) + .02, look=(-.7, -.2), wide=.8, brow=-.3, tilt=-.20 + .04 * math.sin(3 * lt), nod=.15, arms=(1.1, 1.1), blink=lt - .7)
        cam((lerp(.75, .2, u), lerp(-2.4, -2.1, u), lerp(1.95, 1.65, u)), (.28, 1.1, lerp(1.48, 1.40, u)), 19, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_tired(S, T):
    """She is tired. A whole star is falling on her head. Close: her face, sweat; one stone after the other piles up on her comb, higher and higher, and she goes flatter."""
    SR = O.core(.16, 1., (0, 1, .8))
    WV = O.Wave((0, 1.2, 0), 1.1, 0)
    K.prim("cube", "sr", mat("o_sr0", (.42, .19, .04), .6, bump=.35, bscale=7, coat=.2), None, loc=(0, 1.5, -.5), scale=(3, 1.4, .5), size=2, bevel=.02)
    L_ = O.boulders(15, 8, (.13, .26))
    R_ = rain_(24, 9, (.05, .13))
    q = random.Random(6)
    PO = []
    lv = [6, 4, 3, 2]
    z_ = 0
    i = 0
    for j, c in enumerate(lv):
        for h in range(c):
            PO.append(((h - (c - 1) / 2) * .30 + q.uniform(-.03, .03), q.uniform(-.06, .10), .13 + .24 * j))
    SW = [K.prim("uv_sphere", "swt", mat("o_oi", (.95, .70, .28), .05, coat=1.), None, radius=1., segments=18, ring_count=14) for _ in range(5)]

    def anim(t, lt, u):
        SR.set(t)
        R_(t, .8, y=(1.9, 3.2))
        h = lerp(.80, .52, u)
        for i in range(15):
            h -= .018 * math.exp(-((u - (.08 + .055 * i)) / .015) ** 2)
        WV.set(t, h, (.0, .75 if u < .7 else -.1), .5, lt - 1.4, .25, brow=-1.1)
        top = 1.36 * 1.1 * h
        for i, ((o, r), p) in enumerate(zip(L_, PO)):
            a = seg(u, .02 + .055 * i, .08 + .055 * i)
            o.location = (p[0] * 1.15, 1.10 + p[1], top + p[2] + 2.6 * (1 - a * a))
            o.scale = (.17, .15, .13)
            o.hide_render = a <= 0
        for i, o in enumerate(SW):
            f = (.7 * lt + .2 * i) % 1
            s = (-1) ** i
            o.location = (s * (.52 + .04 * i), .92 - .03 * f, (.95 - .75 * f * f) * 1.1 * h)
            o.scale = (.016, .012, .026)
        cam((lerp(-.65, .20, u), lerp(-1.55, -1.75, u), lerp(.60, .95, u)), (0, 1.1, lerp(.72, 1.02, ease(u))), 21, roll=lerp(-.05, .04, u) + .004 * math.sin(35 * lt))
        return {}
    return anim


def s_glass(S, T):
    """Poor thing! Give her a glass of water! He kneels beside her with a glass and a long straw; she drinks; a puff of steam comes out of the top."""
    SR = O.core(.18, 1.1, (0, 1, .7))
    K.prim("cube", "sr", mat("o_sr0", (.42, .19, .04), .6, bump=.35, bscale=7, coat=.2), None, loc=(0, 1.5, -.5), scale=(3, 1.4, .5), size=2, bevel=.02)
    WV = O.Wave((-.55, 1.25, 0), .95, .35)
    b = O.burghi()
    GL = K.empty("gls", (0, 0, 0))
    X.thin(V.lathe("gs", [(.0, 0), (.055, 0), (.065, .16), (.070, .19)], K.pbr("o_gg", (.85, 1, .88), .03, coat=1., alpha=.22), GL, n=50))
    WA = K.prim("cylinder", "gs", K.pbr("o_wt", (.10, .52, .38), .05, coat=1.), GL, loc=(0, 0, .065), radius=.054, depth=.12, vertices=40)
    ST = K.tube("stw", [(0, 0, 0)] * 9, .009, mat("o_stw", (.88, .44, .04), .4, coat=.5))
    SM = W.Dots(60, (.70, .62, .44), .1, "o_smk")
    q = np.random.default_rng(4).random((60, 4))

    def anim(t, lt, u):
        SR.set(t)
        dr = u > .35
        WV.set(t, .66 + .03 * math.sin(5 * lt), (.55, -.3 if u < .6 else .1), .4 * dr, lt - 1.0, .05 if dr else .5, brow=lerp(-.9, .4, seg(u, .35, .6)), tilt=.04)
        bu(T, t, lt, b, .55, .95, -.80, z=-.02, look=(-.7, -.1), wide=.3, brow=-.5, tilt=-.14, nod=.10, arms=(1.55 + .3 * ease(seg(u, .05, .3)), 1.0), blink=lt - 1.3)
        bpy.context.view_layer.update()
        GL.location, GL.rotation_euler = O.claw(-1) + Vector((-.05, -.05, -.02)), (.05, -.12, 0)
        WA.scale.z = lerp(1, .15, seg(u, .4, .95))
        WA.location.z = .008 + .06 * WA.scale.z
        m = WV.E.matrix_world @ Vector((0, -.25, .44))
        a = GL.matrix_world @ Vector((0, 0, .03))
        c = GL.matrix_world @ Vector((-.03, 0, .32))
        f = np.linspace(0, 1, 9)
        A.pts(ST, [tuple(a * (1 - x) ** 2 + c * 2 * x * (1 - x) + m * x * x) for x in f])
        k = np.clip((u - .5) * 2.2 - .3 * q[:, 0], 0, 1)
        SM.set(np.column_stack([-.55 + .5 * k * (q[:, 1] - .5), 1.15 + .2 * (q[:, 2] - .5), .95 + .8 * k]), .06 * np.sin(PI * k) * (.4 + q[:, 3]))
        cam((lerp(.45, -.10, u), lerp(-1.45, -1.25, u), lerp(1.10, .90, u)), (-.02, 1.0, lerp(.80, .76, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_flat(S, T):
    """And without a wave there is no explosion. The stairs full of stones; between them only a gold puddle with two sleepy eyes; the straw stands in it; Ziad lets his hand sink."""
    SR = O.core(.13, .9, (0, 1, .5))
    K.prim("cube", "sr", mat("o_sr0", (.42, .19, .04), .6, bump=.35, bscale=7, coat=.2), None, loc=(0, 1.5, -.5), scale=(4, 1.8, .5), size=2, bevel=.02)
    WV = O.Wave((-.40, .85, .0), .95, .15)
    L_ = O.boulders(46, 12, (.10, .34))
    q = random.Random(2)
    for o, r in L_:
        a = q.uniform(-.3, PI + .3)
        d = q.uniform(1.2, 2.2)
        o.location = (-.3 + d * math.cos(a), 1.2 + .8 * d * math.sin(a), r * .5 + .2 * q.random())
        o.rotation_euler = (q.uniform(0, 6), q.uniform(0, 6), 0)
    z = O.ziad((.72, 1.0, 0), -.5)

    def anim(t, lt, u):
        SR.set(t, glow=1 - .3 * u)
        k = ease(seg(u, 0, .6))
        WV.set(t, lerp(.50, .20, k), (.2, .0), -.3, .5 * (1 - seg(u, .5, .8)) + .09, .02, brow=-.8)
        z.location, z.rotation_euler = (.72, 1.0, 0), (0, 0, -.55)
        zi(T, t, z, None, (-.30, -.40, lerp(1.10, .98, k), -.4, .9), .9, yaw=-.12, pitch=.18, brows=-.2, blink=lt - .7)
        cam((lerp(-1.0, -.35, u), lerp(-1.75, -1.55, u), lerp(.65, .95, u)), (.18, .95, lerp(.70, .85, u)), 20, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_what(S, T):
    """And what happened to the star? Burghi in the gold snow, everything runs past him downwards: sparks, pebbles, his own pencil; he holds his waistcoat."""
    SR = O.core(.18, 1.1, (0, .5, 1))
    b = O.burghi()
    R_ = rain_(36, 13, (.03, .12))
    D_ = W.Dots(500, (1, .58, .14), 2.4, "o_sp")
    q = np.random.default_rng(7).random((500, 4))

    def anim(t, lt, u):
        SR.set(t)
        R_(t, 1.1, x=(-2.2, 2.2), y=(1.0, 3))
        a = (q[:, 0] + (.5 + .4 * q[:, 1]) * t) % 1
        D_.set(np.column_stack([4.4 * (q[:, 2] - .5), .1 + 3.4 * q[:, 3], 3.2 - 3.8 * a]), .006 + .008 * q[:, 1])
        bu(T, t, lt, b, 0, .45, .10 * math.sin(2 * lt), z=.02, look=(.5 * math.sin(2.4 * lt), lerp(.6, -.5, u)), wide=.9, brow=-.5, tilt=.10 * math.sin(2 * lt), arms=(1.2, 1.2), blink=lt - .7)
        cam((lerp(.40, -.15, u), lerp(-1.35, -1.20, u), lerp(1.20, 1.10, u)), (0, .45, 1.10), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_inward(S, T):
    """All of it fell in after its heart. From outside, quiet: the star with its sleepy face draws in, streams of gold run from the rim to the middle; it gets smaller, darker; a dark point is left with a thin haze."""
    O.space()
    st = O.stars(900, 106)
    SR = O.Star((0, 3, 0), 1.15, es=.9)
    n = 1800
    q = np.random.default_rng(3)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    p = q.random(n)
    D_ = W.Dots(n, (1, .52, .12), 2.2, "o_sp")

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .10, .85))
        s = lerp(1.15, .035, k ** 1.3)
        SR.E.scale = (s,) * 3
        SR.set(t, (0, -.2), 0, .05, lerp(.6, .09, seg(u, .15, .3)), 1 - .9 * k, 1 - k, brow=-.6, tilt=1.2 * k)
        a = (p + .55 * t) % 1
        r = lerp(1.75, .05, 1) + 1.7 * (1 - a) ** .7
        w_ = 1.4 * a
        X_ = np.column_stack([d[:, 0] * np.cos(w_) - d[:, 1] * np.sin(w_), d[:, 0] * np.sin(w_) + d[:, 1] * np.cos(w_), d[:, 2]])
        D_.set(np.array([0, 3, 0]) + X_ * r[:, None], .011 * np.sin(PI * a) ** .5 * (seg(u, .05, .25) * (1 - .75 * seg(u, .8, 1))))
        cam((lerp(.7, -.35, u), lerp(-1.7, -1.1, u), lerp(-.35, .30, u)), (0, 3, 0), 23, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_self(S, T):
    """That is, it got lost... in itself?! He tries it: his head sinks down into his own belly up to the eyes; it turns, and pops up again."""
    O.back(2.8, seed=107)
    b = O.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .32, .58)) - ease(seg(u, .84, .94))
        bu(T, t, lt, b, 0, .45, .08, z=0, look=(.0, lerp(.1, .5, k)), wide=lerp(.6, 1, k), brow=lerp(.2, -.7, k), tilt=.05 * math.sin(4 * lt), arms=(1.3 + .5 * k, 1.3 + .5 * k), blink=lt - .8)
        H = bpy.data.objects["b_head"]
        H.location.z -= .44 * k
        H.rotation_euler.z += .9 * math.sin(5 * lt) * k
        s_ = 1 - .14 * k
        H.scale = (s_, s_, s_)
        cam((lerp(-.35, .20, u), lerp(-1.60, -1.35, u), lerp(1.15, 1.10, u)), (0, .45, lerp(1.06, .98, k)), 21, roll=lerp(.04, -.05, u))
        return {}
    return anim
