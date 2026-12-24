"""FILM 24, scene 6: the empty kitchen. Who feeds the house, if the sun has never been here?"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import f414_heir as f4
    import court as CT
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
SOURCES = [(7, 7, "Discover Magazine")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .42
    m3 = w(3) + (e(3) - w(3)) * .26
    m5 = w(5) + (e(5) - w(5)) * .55
    m7 = w(7) + (e(7) - w(7)) * .55
    return [dict(t0=0, f=live(s_doors)), dict(t0=w(0) - .3, f=live(s_inside)), dict(t0=m0, f=live(s_nothing)), dict(t0=w(1) - .3, f=live(s_bib)), dict(t0=w(2) - .3, f=live(s_delivery)), dict(t0=w(3) - .3, f=live(s_think)), dict(t0=m3, f=live(s_mobile)),
            dict(t0=w(4) - .3, f=live(s_hen)), dict(t0=w(5) - .3, f=live(s_wheat)), dict(t0=m5, f=live(s_plug)), dict(t0=e(5) + .1, f=live(s_off)), dict(t0=w(6) - .3, f=live(s_mycake)), dict(t0=w(7) - .3, f=live(s_never)), dict(t0=m7, f=live(s_table)),
            dict(t0=w(8) - .3, f=live(s_who)), dict(t0=w(9) - .3, f=live(s_water))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def spoon(par=None, s=1.):
    e = K.empty("spn", (0, 0, 0), par)
    e.scale = (s,) * 3
    K.tube("sp", [(0, 0, -.22), (0, 0, 0), (0, 0, .12)], .013, U.BRASS(), e, [1.2, .8, 1])
    K.prim("uv_sphere", "sp", U.BRASS(), e, loc=(0, 0, .17), scale=(.050, .018, .068), segments=30, ring_count=18)
    return e


WD = lambda: mat("u_plk", (.26, .12, .04), .7, bump=.7, bscale=9, col2=(.16, .07, .02), cscale=3)


def cupboard(x, z, w=.46, hh=.52, y=1.55, seed=1):
    """A cupboard sunk into the rock: a frame, a shelf, two doors with brass knobs. Returns set(open)."""
    E = K.empty("cpb", (x, y, z))
    in_ = K.pbr("u_cin", (.10, .055, .020), .9)
    K.prim("cube", "cb", in_, E, loc=(0, .34, 0), scale=(w, .02, hh), size=2)
    for a, b, c, d in ((0, hh, w + .05, .035), (0, -hh, w + .05, .035), (-w, 0, .035, hh), (w, 0, .035, hh), (0, 0, w, .018)):
        K.prim("cube", "cb", WD(), E, loc=(a, .15, b), scale=(c, .20, d), size=2, bevel=.010)
    dr = []
    pt = K.pbr("u_cdr", ((.12, .32, .20), (.46, .20, .06), (.55, .38, .10))[seed % 3], .5, bump=.25, bscale=12, coat=.3)
    for q in (-1, 1):
        e = K.empty("cbd", (q * w, -.06, 0), E)
        K.prim("cube", "cb", pt, e, loc=(-q * w * .5, 0, 0), scale=(w * .485, .022, hh * .97), size=2, bevel=.008)
        K.prim("cube", "cb", pt, e, loc=(-q * w * .5, -.020, 0), scale=(w * .34, .010, hh * .78), size=2, bevel=.008)
        K.prim("uv_sphere", "cb", U.BRASS(), e, loc=(-q * w * .88, -.045, 0), radius=.026, segments=20, ring_count=14)
        dr.append((e, q))

    def f(k):
        for e, q in dr:
            e.rotation_euler.z = q * 1.9 * k
    return f


def kitchen(seed, k=1.1, xs=(-1.55, -.42, .72, 1.85)):
    h = U.hall((5.2, 3.6, 3.), (0, .9), seed=seed, kind=3, k=k, doors=(), stones=4, puddles=2)
    return h, [cupboard(x, 1.45 + .12 * ((i * 3) % 2), seed=i, y=2.0) for i, x in enumerate(xs)]


def s_doors(S, T):
    """Cupboards fly open one after the other in the rock: empty; empty; empty; in the last a spoon hangs on a hook, thinks it over, and falls."""
    h, D_ = kitchen(81)
    U.key(.75, (.2, 1.6, 1.4))
    SP = spoon(None, 1.3)

    def anim(t, lt, u):
        for i, f in enumerate(D_):
            a = seg(u, .03 + .15 * i, .13 + .15 * i)
            f(a ** 1.5 * (1 + .12 * math.sin(20 * a) * (1 - a)))
        q = max(0, u - .74) * 2.4
        z = 1.62 - min(1.55, 4.9 * q * q)
        SP.location = (1.85, 1.90 - .5 * min(q, .55), z)
        SP.rotation_euler = (.0 + 3.5 * min(q, .56), .25 * math.sin(6 * lt) * (q == 0) + 5 * min(q, .56), 0)
        SP.scale = (1.3,) * 3
        k = ease(u)
        cam((lerp(-1.7, 1.1, k), lerp(-.75, -1.2, u), lerp(1.55, 1.35, u)), (lerp(-1.3, 1.5, k), 2, lerp(1.5, 1.15, k)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_inside(S, T):
    """I have looked everywhere! Seen from inside a cupboard: Burghi pushes his head in, his lamp dazzles us; an echo."""
    K.world((.020, .017, .009), 1)
    b = U.burghi(lamp=True)
    for a, c, sx, sz in ((0, 1.98, .9, .04), (0, .80, .9, .04), (-.80, 1.4, .04, .62), (.80, 1.4, .04, .62)):
        K.prim("cube", "cb", WD(), None, loc=(a, -.30, c), scale=(sx, .62, sz), size=2, bevel=.01)
    U.hall((5.2, 3.6, 3.), (0, .9), seed=82, kind=3, k=1.0, doors=((1.3, 1.4, .9),))
    SP = spoon(None, 1.)
    F_ = K.light("AREA", (.2, -.95, 1.80), 9, (1, .80, .50), .25, (0, .4, 1.35))
    F_.visible_glossy = False
    U.key(.4, (0, .5, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        bu(T, t, lt, b, .0, lerp(1.0, .42, k), .0, z=.12, look=(.8 * math.sin(3.6 * lt), .5 * math.cos(2.9 * lt)), wide=.9, brow=.6, tilt=.09 * math.sin(3 * lt), arms=(2.0, 2.0), blink=lt - 1.0)
        SP.location, SP.rotation_euler = (.42, -.45, .87), (PI / 2, 0, .9)
        cam((lerp(-.22, .18, ease(u)), -1.22, lerp(1.25, 1.42, u)), (0, .3, 1.38), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_nothing(S, T):
    """No bread, no apples, not one crumb! He holds three empty plates like fans; a shrug; the plates are so clean that his eyes stand in them."""
    h, D_ = kitchen(83)
    b, z = U.burghi(lamp=True), U.ziad(mask=False)
    PL = []
    pm = K.pbr("u_plt", (.72, .62, .40), .10, coat=1.)
    for i in range(3):
        e = K.empty("plt", (0, 0, 0))
        V.lathe("pl", [(0, 0), (.09, .0), (.10, .010), (.165, .034), (.168, .040), (.098, .018), (0, .012)], pm, e, n=70)
        K.prim("torus", "pl", K.pbr("u_plr", (.10, .30, .16), .3, coat=1.), e, loc=(0, 0, .035), major_radius=.152, minor_radius=.005, major_segments=70)
        PL.append(e)
    U.key(.7, (0, .4, 1.1))

    def anim(t, lt, u):
        for f in D_:
            f(1)
        z.location, z.rotation_euler = (-.85, .95, h(-.85, .95)), (0, 0, .5)
        zi(T, t, z, None, None, 1, yaw=.35, pitch=.02, brows=.5, blink=lt - 1.6)
        s = seg(u, .50, .60) - seg(u, .72, .82)
        bu(T, t, lt, b, .22, .42, -.05, z=h(.2, .4), look=(lerp(-.4, .4, seg(u, .3, .6)), .2), wide=1., brow=1, tilt=.09 * math.sin(2.6 * lt), arms=(2.15 + .3 * s, 2.15 + .3 * s), blink=lt - .9)
        bpy.context.view_layer.update()
        for i, e in enumerate(PL):
            c = claw((-1, 1, 1)[i])
            e.location = c + Vector(((-.03, .02, .12)[i], -.06, (.12, .09, .16)[i]))
            e.rotation_euler = (1.25 + .1 * math.sin(3 * lt + i), .1 * math.sin(4 * lt + i), (.3, -.1, -.5)[i])
        cam((lerp(.55, -.20, ease(u)), lerp(-1.75, -1.50, u), 1.22), (.0, .4, 1.08), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bib(S, T):
    """Excellent question. What do they eat? The white spider sits at a tiny table with a checked bib, knife and fork in two of her legs; before her an empty plate; she waits, very well brought up."""
    U.hall((4.4, 3.8, 2.8), (0, 1.4), seed=84, kind=3, k=.85, doors=((-1.4, 1.2, .8),), stones=5)
    TB = K.empty("tbs", (0, -.15, .55))
    K.prim("cylinder", "tb", mat("u_clo", (.62, .22, .06), .85, bump=.3, bscale=40, col2=(.74, .58, .30), cscale=14), TB, loc=(0, 0, .34), radius=.52, depth=.02, vertices=70, bevel=.006)
    V.lathe("tb", [(.52, .345), (.535, .25), (.50 + .03, .10), (.55, .06)], mat("u_clo", (.62, .22, .06), .85, bump=.3, bscale=40, col2=(.74, .58, .30), cscale=14), TB, n=90, wave=.05)
    pm = K.pbr("u_plt", (.72, .62, .40), .10, coat=1.)
    V.lathe("pl", [(0, .355), (.12, .355), (.13, .365), (.215, .395), (.218, .402), (.128, .374), (0, .367)], pm, TB, n=70)
    SP = U.Spider((0, .42, .62), 0, 1.5)
    bb = K.prim("uv_sphere", "bib", K.pbr("u_bib", (.78, .72, .50), .8, bump=.3, bscale=60, sss=.1), SP.B, loc=(0, -.135, -.045), scale=(.062, .020, .070), segments=30, ring_count=18)
    SN, FK = spoon(None, 1.), K.empty("frk", (0, 0, 0))
    K.tube("fk", [(0, 0, -.22), (0, 0, 0), (0, 0, .10)], .011, U.BRASS(), FK, [1.2, .8, 1])
    for q in (-1, 0, 1):
        K.tube("fk", [(0, 0, .09), (q * .028, 0, .13), (q * .028, 0, .23)], .007, U.BRASS(), FK)
    CN, LL, fl = X.candlelamp((.62, -.10, .92), watt=16, s=.7)
    U.key(.75, (0, .1, 1.0))

    def anim(t, lt, u):
        SP.set(t, feel=1., crouch=-.1 + .08 * math.sin(3 * lt), wag=.5)
        s = .05 * abs(math.sin(7 * lt))
        SN.location, SN.rotation_euler = (.34, -.18, 1.13 + s), (0, .12, 0)
        FK.location, FK.rotation_euler = (-.34, -.18, 1.13 + .05 * abs(math.cos(7 * lt))), (0, -.12, 0)
        cam((lerp(.75, -.30, ease(u)), lerp(-1.45, -1.25, u), lerp(1.65, 1.38, u)), (0, .1, lerp(.98, 1.05, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_delivery(S, T):
    """They order their food! A snail with a delivery box on its shell and a tiny helmet races across the picture, at the speed of a snail; the bell on its feeler rings."""
    h = U.hall((5., 3.8, 2.8), (0, 1.5), seed=85, kind=3, k=1.15, doors=((1.9, 1.1, .9),))
    SE, ss = U.snail(1.25)
    BX = K.empty("box", (0, 0, 0))
    K.prim("cube", "bx", K.pbr("u_box", (.62, .32, .05), .5, bump=.2, bscale=30, coat=.3), BX, loc=(0, 0, .16), scale=(.17, .17, .15), size=2, bevel=.02)
    K.prim("cube", "bx", K.pbr("u_bx2", (.10, .30, .18), .5), BX, loc=(0, 0, .16), scale=(.174, .174, .030), size=2, bevel=.008)
    for q in (-1, 1):
        K.tube("bx", [(q * .10, .17, .28), (q * .11, .20, .12), (q * .10, .17, .0)], .012, U.WALN(), BX)
    ST = [K.prim("cube", "spd", K.pbr("u_spl", (.86, .72, .34), .6, emit=(1, .8, .3), es=.4), None, scale=(.16, .003, .006), size=2) for _ in range(9)]
    U.key(.72, (0, .2, .6))

    def anim(t, lt, u):
        x = lerp(.62, -.42, u)
        SE.location, SE.rotation_euler = (x, .15, h(x, .15)), (.0, 0, PI - .35 + .12 * math.sin(3 * lt))
        SE.scale = (1.25 * (1 - .04 * math.sin(8 * lt)), 1.25 * (1 + .07 * math.sin(8 * lt)), 1.25 * (1 - .03 * math.sin(8 * lt)))
        ss(t, 1.)
        BX.location = (x + .22, .15, h(x, .15) + .62 + .012 * abs(math.sin(8 * lt)))
        BX.rotation_euler = (0, .10 + .05 * math.sin(8 * lt), .12)
        for i, o in enumerate(ST):
            f = (lt * 1.5 + i / 9) % 1
            o.location = (x + .75 + .9 * f, .15 + .1 * math.sin(i * 2), .12 + .085 * i)
            o.scale = (.16 * (1 - f) + .01, .003, .005)
        cam((lerp(.35, -.35, ease(u)), lerp(-1.55, -1.35, u), lerp(.42, .62, u)), (lerp(.30, -.20, u), .15, .42), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_think(S, T):
    """Think. Ziad taps his helmet lamp; it goes on with a click: warm light on his face."""
    h = U.hall((4.8, 4.2, 2.9), (0, 1.1), seed=86, kind=3, k=.85, doors=((-1.6, 1.3, .8),))
    z = U.ziad()
    LS = K.light("AREA", (.15, -.9, 1.95), 0, (1, .82, .50), .2, (0, .3, 1.45))
    U.key(.40, (0, .3, 1.3))

    def anim(t, lt, u):
        g = seg(u, .30, .38)
        z.location, z.rotation_euler = (0, .42, h(0, .42)), (0, 0, .10)
        zi(T, t, z, None, (-.25, -.08, 1.72 + .02 * math.sin(14 * lt) * (u < .4), .6, 1.4), 1, yaw=lerp(-.15, .10, u), pitch=.02, brows=lerp(.3, .9, g), blink=lt - .5)
        LS.data.energy = 20 * g
        cam((lerp(.30, -.12, ease(u)), lerp(-1.25, -.98, u), 1.52), (0, .3, lerp(1.45, 1.50, u)), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim


def field2(k=1., look="noon24", seed=91):
    return U.field(look, k, seed)


def s_mobile(S, T):
    """All our food begins with the sun: an apple, a hen, a cake. A child's mobile as big as a tree hangs over the field: on top the sun with a straw hat, and from its threads hang an apple, a hen and a cake; it turns, and each in its turn swings past the lens."""
    h = field2()
    z0 = h(0, 1)
    SU = H_.Sun((0, 1.2, 3.15), .62, es=.9)
    MB = K.empty("mob", (0, 1.2, 0))
    br = U.BRASS()
    for i in range(3):
        a = 2.094 * i
        K.tube("mb", [(0, 0, 2.55), (.65 * math.cos(a), .65 * math.sin(a), 2.50), (1.18 * math.cos(a), 1.18 * math.sin(a), 2.34)], .018, br, MB)
    P_ = []
    for i in range(3):
        a = 2.094 * i
        e = K.empty("mbh", (1.18 * math.cos(a), 1.18 * math.sin(a), 2.34), MB)
        K.tube("mb", [(0, 0, 0), (0, 0, -.62)], .005, br, e)
        P_.append((e, a))
    AP = K.empty("app", (0, 0, -.92), P_[0][0])
    V.lathe("ap", [(0, -.24), (.09, -.27), (.20, -.20), (.275, -.02), (.265, .13), (.17, .235), (.07, .225), (0, .17)], K.pbr("u_apl", (.52, .050, .018), .25, coat=1., col2=(.60, .34, .05), cscale=3), AP, n=70)
    K.tube("ap", [(0, 0, .18), (.01, 0, .28), (.04, 0, .34)], .014, U.WALN(), AP)
    lf = K.prim("uv_sphere", "ap", K.pbr("u_lef", (.12, .34, .04), .5), AP, loc=(.11, 0, .31), scale=(.09, .04, .012), rot=(0, -.4, .2), segments=24, ring_count=12)
    HN = CT.hen((0, 0, -1.30), 0, 1.25)
    HN["root"].parent = P_[1][0]
    CK = X.cake((0, 0, -1.10), 1.25, P_[2][0])
    U.key(.55, (0, 1, 1.6))

    def anim(t, lt, u):
        SU.set(t, look=(.3 * math.sin(2 * lt), -.6)) if hasattr(SU, "set") else None
        r = -1.2 + 5.2 * u
        MB.rotation_euler.z = r
        for i, (e, a) in enumerate(P_):
            e.rotation_euler = (.06 * math.sin(2.4 * lt + i), .06 * math.cos(2.1 * lt + i), -r - 0 + .25 * math.sin(1.4 * lt + i))
        f4.henpose(HN, t, walk=9 * lt, look=(0, 0), blink=lt - 1.1)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.4, -2.9, u), lerp(1.15, 1.5, u) + z0), (0, 1.1, lerp(1.70, 2.05, u) + z0), 19, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_hen(S, T):
    """My hen... eats sun? She sits at a stump with a napkin; on the plate a golden slice of the sun like a melon; she looks at it with one eye, then with the other."""
    h = field2(seed=92)
    z0 = h(0, .3)
    b = U.burghi()
    ST = K.prim("cylinder", "stp", mat("u_stm", (.34, .18, .07), .85, bump=1., bscale=8, col2=(.22, .11, .04), cscale=3), None, loc=(-.32, -.12, z0 + .28), radius=.34, depth=.60, vertices=60, bevel=.02)
    pm = K.pbr("u_plt", (.72, .62, .40), .10, coat=1.)
    V.lathe("pl", [(0, 0), (.12, .0), (.13, .010), (.215, .040), (.218, .046), (.128, .018), (0, .012)], pm, K.empty("plt", (-.32, -.16, z0 + .585)), n=70)
    SL = K.empty("slc", (-.32, -.16, z0 + .61))
    n = 30
    gm, rm = K.pbr("u_ssl", (1, .52, .05), .4, emit=(1, .48, .04), es=.9, coat=.5), K.pbr("u_ssr", (.70, .20, .02), .5, emit=(1, .20, .01), es=.4)
    v = [(.16 * math.cos(PI * i / (n - 1)), y, .16 * math.sin(PI * i / (n - 1))) for y in (-.022, .022) for i in range(n)]
    K.mesh("sl", v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1)), (0, n, 2 * n - 1, n - 1)] + [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], gm, SL, smooth=False)
    K.tube("sl", [(.165 * math.cos(PI * i / 12), 0, .165 * math.sin(PI * i / 12)) for i in range(13)], .024, rm, SL)
    HN = CT.hen((-.55, .30, z0 + .22), .35, 1.25)
    K.prim("uv_sphere", "nap", K.pbr("u_bib", (.78, .72, .50), .8, bump=.3, bscale=60, sss=.1), HN["body"], loc=(0, -.205, .33), scale=(.10, .035, .10), segments=30, ring_count=18)
    K.prim("cylinder", "stp", ST.data.materials[0], None, loc=(-.55, .32, z0 + .08), radius=.22, depth=.30, vertices=50, bevel=.02)
    U.key(.7, (0, .3, .9))

    def anim(t, lt, u):
        s = 1 if (lt % 1.3) < .65 else -1
        f4.henpose(HN, t, walk=0, nod=.18, look=(s, -.8), tilt=.35 * s, blink=(lt % 1.3) - .6)
        SL.rotation_euler.z = .3 + .1 * math.sin(3 * lt)
        bu(T, t, lt, b, .48, .50, -.45, z=z0, look=(-.7, -.4), wide=.9, brow=.9, tilt=.07 * math.sin(3 * lt), nod=.08, arms=(1.8, 1.4), blink=lt - 1.2)
        cam((lerp(-.80, .10, ease(u)), lerp(-1.70, -1.50, u), lerp(.95, 1.05, u) + z0), (lerp(-.22, -.02, u), .2, .88 + z0), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wheat(S, T):
    """She eats wheat, and the wheat lives on the sun. Ears of wheat, tall as trees, turn their heads after the sun as it crosses the sky; the hen pecks among the stalks."""
    h = U.field("noon24", 1., 93, clear=.2)
    wm, wg = K.pbr("u_wh1", (.72, .48, .12), .6, sss=.1), K.pbr("u_wh2", (.46, .44, .10), .7)
    q = random.Random(5)
    WH = []
    for i in range(46):
        x, y = q.uniform(-1.9, 1.9), q.uniform(-.2, 2.8)
        if abs(x - .0) < .30 and y < .8:
            x += .55 if x > 0 else -.55
        e = K.empty("whe", (x, y, h(x, y)))
        l = q.uniform(1.15, 1.6)
        K.tube("wh", [(0, 0, 0), (.02, 0, l * .5), (.0, 0, l)], .010, wg, e)
        g = K.empty("whg", (0, 0, l), e)
        for j in range(7):
            for s in (-1, 1):
                K.prim("uv_sphere", "wh", wm, g, loc=(s * .022, 0, .035 * j), rot=(0, s * .45, 0), scale=(.016, .014, .032), segments=12, ring_count=8)
                K.tube("wh", [(s * .03, 0, .035 * j + .02), (s * .075, 0, .035 * j + .16)], .0016, wm, g)
        K.tube("wh", [(0, 0, l * .35), (.10, .02, l * .5), (.24, .04, l * .42)], .014, wg, e, [1, .8, .1])
        WH.append((g, q.uniform(0, 6)))
    HN = CT.hen((0, .35, h(0, .35)), .5, 1.5)
    SU = H_.Sun((0, 8, 5), .9, es=.9)

    def anim(t, lt, u):
        a = lerp(-1.0, 1.0, ease(u))
        SU.R.location = (5.2 * math.sin(a), 9., 2.4 + 2.4 * math.cos(a))
        SU.set(t, look=(0, -.6)) if hasattr(SU, "set") else None
        for g, p in WH:
            g.rotation_euler = (-.35, .75 * a + .06 * math.sin(3 * lt + p), 0)
        k = max(0, math.sin(5.5 * lt))
        f4.henpose(HN, t, walk=5 * lt * 0, nod=k, look=(.3, 0), blink=lt - 1.0)
        HN["root"].rotation_euler.z = .55 + .2 * math.sin(lt)
        cam((lerp(-.7, .5, ease(u)), -1.75, lerp(.45, .75, u)), (0, .9, lerp(.85, 1.35, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def bigplug():
    """The plug of the sun: brass and copper, on a thick cable."""
    e = K.empty("plu", (0, 0, 0))
    K.prim("cylinder", "pl", U.COPPER(), e, loc=(0, 0, 0), rot=(0, PI / 2, 0), radius=.085, depth=.16, vertices=50, bevel=.02)
    K.prim("cylinder", "pl", U.IRON(), e, loc=(-.11, 0, 0), rot=(0, PI / 2, 0), radius=.055, depth=.08, vertices=40, bevel=.01)
    for q in (-1, 1):
        K.prim("cylinder", "pl", U.BRASS(), e, loc=(.13, 0, q * .036), rot=(0, PI / 2, 0), radius=.014, depth=.12, vertices=20)
    return e


def s_plug(S, T):
    """And what if we switch off the sun? Ziad kneels beside a socket in the field; from the sun a cable runs down over the hills into it; he takes the plug between two fingers... and looks at us."""
    h = field2(seed=94)
    z0 = h(0, .4)
    z = U.ziad()
    SU = H_.Sun((2.3, 7, 3.9), .95, es=.9)
    SK = K.empty("sck", (.62, .10, z0))
    K.prim("cylinder", "sk", U.IRON(), SK, loc=(0, 0, .42), radius=.05, depth=.84, vertices=30)
    K.prim("cube", "sk", U.CREAM(), SK, loc=(0, 0, .96), scale=(.05, .15, .17), size=2, bevel=.03)
    PL = bigplug()
    CB = K.tube("cbl", [(0, 0, 0)] * 8, .020, K.pbr("u_rub", (.035, .030, .018), .55, coat=.3, bump=.2, bscale=30), None)
    U.key(.7, (0, .4, 1.2))

    def anim(t, lt, u):
        g = ease(seg(u, .62, .98))
        SU.set(t, look=(-.5, -.8)) if hasattr(SU, "set") else None
        z.location, z.rotation_euler = (-.08, .52, z0), (0, 0, .55)
        P = Vector((.44 - .13 * g, .10, z0 + .96 + .006 * math.sin(30 * lt) * g))
        PL.location = P
        zi(T, t, z, A.grip(z, P + Vector((-.02, .0, .02)), -.6, .5), None, 1, yaw=lerp(.35, -.25, ease(seg(u, .45, .62))), pitch=lerp(.18, .0, seg(u, .4, .6)), brows=.9, tilt=.05, blink=lt - .7)
        s = SU.R.location
        A.pts(CB, [tuple(P + Vector((-.15, 0, 0))), tuple(P + Vector((-.32, .05, -.28))), (.15, 1.0, z0 + .30), (.9, 2.2, .22), (1.6, 3.8, .8), (2.1, 5.2, 1.6), (2.3, 6.2, 2.5), (2.3, 6.8, 3.2)])
        cam((lerp(-.35, .25, ease(u)), lerp(-1.75, -1.55, u), lerp(1.15, 1.25, u) + z0), (lerp(.25, .30, u), .5, lerp(1.30, 1.25, u) + z0), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_off(S, T):
    """Click. The lights of the world go out one after the other: the sky; the wheat; the hen on her stump; the cake with its candle... dark."""
    K.world((.010, .010, .007), 1)
    gd = mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4)
    K.prim("cylinder", "flr", gd, None, loc=(0, 2, -.1), radius=7, depth=.2, vertices=90)
    q = random.Random(7)
    wm = K.pbr("u_wh1", (.72, .48, .12), .6, sss=.1)
    for i in range(70):
        a, r = q.uniform(0, 6.28), .62 * q.random() ** .5
        x, y = -1.75 + r * math.cos(a), 1.4 + r * math.sin(a)
        K.tube("wh", [(x, y, 0), (x + .02, y, .45), (x + .05, y, .80)], .009, wm, None)
        K.prim("uv_sphere", "wh", wm, None, loc=(x + .06, y, .88), rot=(0, .2, 0), scale=(.022, .022, .085), segments=12, ring_count=10)
    st = mat("u_stm", (.34, .18, .07), .85, bump=1., bscale=8, col2=(.22, .11, .04), cscale=3)
    K.prim("cylinder", "stp", st, None, loc=(0, 1.1, .22), radius=.36, depth=.44, vertices=60, bevel=.02)
    HN = CT.hen((0, 1.1, .44), .15, 1.35)
    K.prim("cylinder", "stp", st, None, loc=(1.65, 1.2, .30), radius=.40, depth=.60, vertices=60, bevel=.02)
    CK = X.cake((1.65, 1.2, .60), 1.5)
    LP = []
    for x, y, e in ((-1.75, 1.4, 170), (0, 1.1, 150), (1.65, 1.2, 150)):
        LP.append((K.light("SPOT", (x, y - 1.2, 4.2), e * 3.2, (1, .78, .40), .12, (x, y, .4), None, 34, .5), e * 3.2))
    BG = K.light("AREA", (0, -3, 4), 260, (.70, .90, .70), 3, (0, 1.5, .5))

    def anim(t, lt, u):
        BG.data.energy = 260 * (1 - seg(u, .10, .14)) + 5
        for i, (l, e) in enumerate(LP):
            l.data.energy = e * (1 - seg(u, .28 + .20 * i, .31 + .20 * i)) * (1 if not .25 + .20 * i < u < .28 + .20 * i else .55 + .45 * math.sin(90 * lt))
        f4.henpose(HN, t, walk=0, look=(math.sin(5 * lt), .4), tall=seg(u, .3, .4), blink=lt - .4)
        cam((lerp(-1.1, .9, ease(u)), lerp(-2.4, -2.1, u), lerp(1.25, 1.05, u)), (lerp(-.7, .8, ease(u)), 1.2, .68), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_mycake(S, T):
    """No! My own cake! Burghi throws himself round the cake in the last light of his own little lamp; the light flickers."""
    K.world((.012, .011, .007), 1)
    gd = mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4)
    K.prim("cylinder", "flr", gd, None, loc=(0, 2, -.1), radius=7, depth=.2, vertices=90)
    b = U.burghi(lamp=True)
    st = mat("u_stm", (.34, .18, .07), .85, bump=1., bscale=8, col2=(.22, .11, .04), cscale=3)
    K.prim("cylinder", "stp", st, None, loc=(0, -.12, .28), radius=.36, depth=.56, vertices=60, bevel=.02)
    CK = X.cake((0, -.12, .56), 1.15)
    LS = K.light("SPOT", (.7, -1.7, 2.6), 300, (1, .78, .42), .10, (0, .1, .9), None, 40, .6)
    K.light("AREA", (-1.6, 1.4, 1.9), 40, (.55, .9, .7), .6, (0, .2, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        LS.data.energy = 300 * (.72 + .28 * math.sin(37 * lt) * (math.sin(5 * lt) > .2))
        k = ease(seg(u, .0, .22))
        bu(T, t, lt, b, lerp(.7, .0, k), lerp(.7, .34, k), .0, z=0, look=(.5 * math.sin(7 * lt), .3), wide=1.2, brow=1, tilt=.12 * math.sin(4 * lt), nod=.10, arms=(1.55, 1.55), blink=9)
        CK.rotation_euler.z = .1 * math.sin(3 * lt)
        cam((lerp(-.50, .28, ease(u)), lerp(-1.75, -1.35, ease(u)), lerp(1.20, 1.08, u)), (0, .1, lerp(.88, .95, u)), 22, roll=lerp(.07, -.06, u))
        return {}
    return anim


def feast(seed, k=1.05):
    """The long stone table of the house with all its guests."""
    h = U.hall((5.4, 4.6, 3.2), (0, 1.6), seed=seed, kind=3, k=k, doors=((-2.0, 1.3, .9), (2.0, 1.2, .8)), stones=5)
    K.prim("uv_sphere", "stn", U.HONEY(1), None, loc=(0, .95, .30), scale=(2.3, .72, .42), segments=90, ring_count=44)
    cr = K.pbr("u_crm", (.74, .62, .32), .25, coat=1., sss=.4, bump=.15, bscale=9)
    G_ = []
    q = random.Random(seed)
    for i in range(7):
        x = -1.65 + .55 * i
        e = K.empty("dsh", (x, .62 + .06 * (i % 2), .70 - .035 * abs(x) ** 2))
        V.lathe("ds", [(0, 0), (.06, 0), (.05, .03), (.10, .06), (.18, .12), (.185, .13), (.17, .125), (0, .09)], U.COPPER(), e, n=50)
        for j in range(9):
            a, r = q.uniform(0, 6.28), .10 * q.random()
            K.prim("uv_sphere", "ds", cr, e, loc=(r * math.cos(a), r * math.sin(a), .13 + .07 * (1 - r / .10) + .01 * j * .5), scale=(.055, .055, .042), segments=20, ring_count=14)
    for i, (x, y, r, s) in enumerate(((-1.55, 1.45, .3, .85), (.10, 1.55, .0, 1.05), (1.60, 1.42, -.3, .85))):
        o = U.Spider((x, y, .72), r, s)
        G_.append(lambda t, o=o, i=i: o.set(t + i, feel=1., chew=1., wag=.4))
    for x, r, s in ((-.80, .5, .72), (.95, -.5, .72)):
        SE, ss = U.snail(s)
        SE.location, SE.rotation_euler = (x, 1.35, .74), (0, 0, r)
        G_.append(lambda t, ss=ss: ss(t, 1.))
    for i in range(5):
        wm = U.Worm(.026)
        x = (-1.20, -.42, .52, 1.28, .30)[i]
        G_.append(lambda t, wm=wm, x=x, i=i: wm.set([(x + .06 * math.sin(1.1 * j + 3 * t + i) * j / 6, 1.05 - .05 * j * (j < 4) - .04 * max(0, j - 3), .66 + .09 * j - .035 * max(0, j - 3) ** 2) for j in range(7)][::-1]))
    CD = []
    for x in (-1.05, 0.02, 1.08):
        CL, LL, fl = X.candlelamp((x, .95, .72), watt=22, s=.7)
    return h, G_


def s_never(S, T):
    """But here there has been no sun for millions of years. The dark hall; a match; one lamp; the lens glides along the edge of a very long table; something chews."""
    h, G_ = feast(87, .5)

    def anim(t, lt, u):
        for g in G_:
            g(t)
        k = ease(u)
        cam((lerp(-1.95, .1, k), lerp(-.30, -.55, u), lerp(1.02, 1.15, u)), (lerp(-1.2, .9, k), 1.0, lerp(.86, .92, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_table(S, T):
    """And the table is full! Copper bowls heaped with cream, spiders, snails and worms shoulder to shoulder; everybody eats."""
    h, G_ = feast(88, 1.2)

    def anim(t, lt, u):
        for g in G_:
            g(t * 1.3)
        k = ease(u)
        cam((lerp(.3, -.35, k), lerp(-.35, -1.6, k), lerp(1.05, 1.75, k)), (0, 1.0, lerp(.95, .85, k)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Then who cooks?! Burghi with a cook's hat over his straw hat and an empty pan; he looks into the pan, under the pan, at us."""
    h, D_ = kitchen(89)
    b = U.burghi(lamp=False)
    HP = bpy.data.objects["bhat"]
    K.prim("cylinder", "ckh", K.pbr("u_ckh", (.80, .76, .58), .85, bump=.3, bscale=26, sss=.1), HP, loc=(0, 0, .16), radius=.15, depth=.22, vertices=50)
    for i in range(7):
        a = 2 * PI * i / 7
        K.prim("uv_sphere", "ckh", K.pbr("u_ckh", (.80, .76, .58), .85, bump=.3, bscale=26, sss=.1), HP, loc=(.10 * math.cos(a), .10 * math.sin(a), .31), radius=.095, segments=28, ring_count=18)
    PN = K.empty("pan", (0, 0, 0))
    V.lathe("pn", [(0, 0), (.15, .0), (.19, .055), (.196, .060), (.182, .058), (.145, .010), (0, .010)], U.COPPER(), PN, n=70)
    K.tube("pn", [(.18, 0, .05), (.30, 0, .075), (.46, 0, .085)], .016, U.WALN(), PN)
    U.key(.75, (0, .3, 1.1))

    def anim(t, lt, u):
        for f in D_:
            f(1)
        k = ease(seg(u, .30, .5)) - ease(seg(u, .72, .85))
        bu(T, t, lt, b, .08, .45, .0, z=h(0, .4), look=(-.35 * (1 - k), lerp(-.5, .5, k)), wide=1., brow=1, tilt=.08 * math.sin(4 * lt), arms=(lerp(1.7, 2.3, k), 1.9), blink=lt - .9)
        bpy.context.view_layer.update()
        PN.location = claw(-1) + Vector((-.30, -.10, .06))
        PN.rotation_euler = (lerp(.5, 1.5, k), .06 * math.sin(6 * lt), .3)
        cam((lerp(-.50, .25, ease(u)), lerp(-1.65, -1.35, u), lerp(1.15, 1.25, u)), (-.02, .3, 1.20), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_water(S, T):
    """Let us ask the water. Ziad points down a passage; at its end the walls shimmer green and gold, and moving light runs over his face."""
    h = U.hall((4.8, 4.6, 3.), (0, 1.3), seed=90, kind=1, k=.75, doors=((.55, 1.0, 1.25),))
    z, b = U.ziad(), U.burghi(lamp=True)
    GL = [K.light("SPOT", (.55, 4.6, .4), 260, (.45, 1, .55), .05, (0, .6, 1.6), None, 60, .4) for _ in range(3)]
    for l in GL:
        l.visible_glossy = False
    wt = U.pool((.6, 4.2), 1.3, 1.2, .10, seed=4)
    U.key(.45, (0, .4, 1.2))

    def anim(t, lt, u):
        for i, l in enumerate(GL):
            l.data.energy = 200 * (1 + .5 * math.sin(2.3 * lt + 2 * i))
            l.rotation_euler = (Vector((-.8 + .8 * i + .3 * math.sin(1.7 * lt + i), .8, 1.3 + .3 * math.sin(1.3 * lt + 2 * i))) - l.location).to_track_quat("-Z", "Y").to_euler()
        g = ease(seg(u, .05, .35))
        z.location, z.rotation_euler = (-.55, .55, h(-.5, .5)), (0, 0, lerp(.4, .8, g))
        zi(T, t, z, (.10, lerp(-.2, -.52, g), lerp(.9, 1.30, g), -.3, .1), None, 1, yaw=lerp(.0, .45, g), pitch=.02, brows=.7, blink=lt - .6)
        bu(T, t, lt, b, .62, .62, lerp(-.3, .5, g), z=h(.6, .6), look=(lerp(-.4, .3, g), .1), wide=.9, brow=.9, tilt=-.06, arms=(1.4, 1.4), blink=lt - 1.)
        cam((lerp(-.45, .15, ease(u)), lerp(-1.85, -1.60, u), 1.38), (lerp(-.05, .12, u), .8, 1.18), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim
