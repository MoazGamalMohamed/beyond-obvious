"""FILM 25, scene 4: the witness with the black glasses, who cannot see colours but sees warmth. And the photographs that nobody looked at."""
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
SOURCES = [(1, 1, "Scientific American"), (6, 6, "Columbia University")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_flash)), dict(t0=w(0) - .3, f=live(s_any)), dict(t0=w(1) - .3, f=live(s_orbit)), dict(t0=g(1, .55), f=live(s_turns)), dict(t0=w(2) - .3, f=live(s_glasses)), dict(t0=w(3) - .3, f=live(s_colour)), dict(t0=g(3, .60), f=live(s_warm)), dict(t0=e(3) + .1, f=live(s_tea)),
            dict(t0=w(4) - .3, f=live(s_hot)), dict(t0=w(5) - .3, f=live(s_oil)), dict(t0=w(6) - .3, f=live(s_drawers)), dict(t0=w(7) - .3, f=live(s_both)), dict(t0=w(8) - .3, f=live(s_scholars)), dict(t0=g(8, .58), f=live(s_compare)), dict(t0=w(9) - .3, f=live(s_missing))]


def s_flash(S, T):
    """A shutter; photographs, thousands of them, fall like leaves through the aisle; a lens looks round the corner."""
    O.office(seed=61, wide=2.4, k=.8)
    n = 260
    q = np.random.default_rng(3)
    P0 = np.column_stack([q.uniform(-2.1, 2.1, n), q.uniform(-.8, 9, n), q.uniform(0, 6.5, n)])
    a, b = q.uniform(0, 6.28, n), q.uniform(.6, 1.6, n)
    me = K.mesh("pp", [(0, 0, 0)] * (4 * n), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], O.IVOR(), None, smooth=False)
    m2 = K.mesh("pq", [(0, 0, 0)] * (4 * n), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], mat("o_pk", (.006, .022, .018), .35, coat=.6), None, smooth=False)
    W1 = O.Witness((1.25, 1.9, .55), -.5, 1.1)
    fl = K.light("POINT", (.7, 1.0, 1.2), 0, (1, .95, .8), .1)

    def anim(t, lt, u):
        z = (P0[:, 2] - 1.25 * b * lt) % 6.5
        c = np.column_stack([P0[:, 0] + .25 * np.sin(2.2 * lt * b + a), P0[:, 1], z])
        t1, t2 = .9 * np.sin(2.2 * lt * b + a), a + .8 * lt
        ux = np.column_stack([np.cos(t2) * np.cos(t1), np.sin(t2) * np.cos(t1), np.sin(t1)])
        uy = np.column_stack([-np.sin(t2), np.cos(t2), np.zeros(n)]) * .8 + np.array((0, 0, .35))
        nn = np.cross(ux, uy)
        for o, w, d in ((me, 1., 0.), (m2, .82, .004)):
            for s in (1,):
                Q_ = np.stack([c - .12 * w * ux - .09 * w * uy, c + .12 * w * ux - .09 * w * uy, c + .12 * w * ux + .09 * w * uy, c - .12 * w * ux + .09 * w * uy], 1) + d * nn[:, None] * np.sign((nn @ np.array((0, -1., .3))))[:, None, None]
            A.put(o, Q_.reshape(-1, 3))
        fl.data.energy = 900 * max(math.exp(-14 * abs(lt - .25)), math.exp(-14 * abs(lt - 1.05)))
        W1.set(t, (-.3, 0), 0, -.2, 0, .1, 9)
        W1.E.location.x = lerp(2.4, 1.0, ease(seg(lt, 0, .5)))
        cam((lerp(-.3, .2, u), lerp(-1.9, -1.5, u), lerp(1.25, 1.05, u)), (.15, 2, lerp(1.3, 1.1, u)), 19, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_any(S, T):
    """And have you got a witness? Burghi turns the desk lamp round, into our faces, as in the old films."""
    O.back(2.9, seed=62, k=.6, lamps=((0, 1.8, 3.0),))
    O.counter((0, .15, 0), 1.6, bell=False)
    LP = K.empty("dsk", (-.45, .05, .82))
    K.prim("cylinder", "dk", O.BRASS(), LP, loc=(0, 0, .012), radius=.10, depth=.024, vertices=50, bevel=.008)
    K.tube("dk", [(0, 0, .02), (0, .02, .22), (0, -.02, .38)], .012, O.BRASS(), LP)
    HD = K.empty("dkh", (0, -.02, .40), LP)
    V.lathe("dk", [(.03, .09), (.06, .07), (.14, -.03), (.146, -.035), (.13, -.02), (.05, .06)], O.EMER(), HD, n=60)
    K.prim("uv_sphere", "dk", O.AMB(7.), HD, loc=(0, 0, -.005), radius=.055, segments=26, ring_count=16)
    l = K.light("SPOT", (0, 0, -.03), 160, (1, .80, .50), .05, None, HD, 95, .6)
    b = O.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .5))
        HD.rotation_euler = (lerp(0, -1.15, k), 0, .15 * k)
        bu(T, t, lt, b, .15, .74, -.08, z=.16, look=(-.1, .0), wide=.1, brow=.9, tilt=.07, nod=.08, arms=(1.75, 1.1), blink=lt - .9)
        cam((lerp(-.12, .12, u), lerp(-1.35, -1.15, u), 1.16), (0, .5, 1.17), 24, roll=lerp(-.06, .03, u))
        return {}
    return anim


def globe(loc=(0, 0, 0), r=1.):
    """The Earth from close by: green and ochre land, bottle green sea, cream clouds."""
    def f(c):
        h_ = K.fbm(c.x * 1.7 + 3, c.y * 1.7, c.z * 1.7, 5)
        cl = K.fbm(c.x * 3 + 9, c.y * 3, c.z * 5, 5)
        a = (.012, .105, .080) if h_ < .06 else R.TB.mix((.09, .20, .05), (.50, .32, .10), seg(h_, .06, .5))
        d = seg(-c.x * .6 - c.y * .7 + c.z * .4, -.2, .5)
        a = R.TB.mix(a, (.86, .82, .66), seg(cl, .18, .5))
        return (*a, .02 + .45 * d)
    return R.ball(loc, r, f, (0, 0, 0), .5, 160, "erd", air=(.25, .85, .45))


def s_orbit(S, T):
    """I have a telescope that photographed the whole sky... The witness floats over the curve of the Earth, panels spread, glasses on, and snaps."""
    O.space()
    st = O.stars(900, 63)
    E = globe((0, 7, -8.6), 8.)
    W1 = O.Witness((0, 0, -.52), .1, 1.)
    fl = K.light("POINT", (0, -1.0, .2), 0, (1, .95, .8), .1)
    O.key(1.1, (0, 0, 0))

    def anim(t, lt, u):
        st(t)
        E.rotation_euler = (.05 * t, 0, .03 * t)
        W1.E.location.x = lerp(.7, -.35, u)
        W1.E.rotation_euler = (.10 * math.sin(lt), .22 * math.sin(.9 * lt), lerp(-.55, .55, u))
        W1.R.scale = W1.Q.scale = (1, 1, 1)
        W1.set(t, (.0, .2), -.1, 0, 0, .1, 9)
        W1.R.rotation_euler, W1.Q.rotation_euler = (0, 0, 0), (0, 0, 0)
        fl.data.energy = 70 * sum(math.exp(-16 * abs(lt - .5 * i - .3)) for i in range(8))
        cam((lerp(-1.0, .8, u), lerp(-2.4, -2.0, u), lerp(.6, .25, u)), (0, 0, -.02), 22, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_turns(S, T):
    """...once, and once more, and once more. A sky dome of photographs: he circles in the middle, and behind his lens the prints fill the black like tiles."""
    O.space()
    W1 = O.Witness((0, 0, -.55), 0, .8)
    TI = []
    for j in range(5):
        for i in range(22):
            a, h_ = 2 * PI * i / 22 + .14 * (j % 2), -.85 + .42 * j
            r = 3.2 * math.cos(h_ * .6)
            E, s = O.photo(None, .86 * math.cos(h_ * .6), .62, seed=i, warm=2.)
            E.location = (r * math.sin(a), r * math.cos(a), 1.75 * h_ + .25)
            E.rotation_euler = (.55 * h_, 0, -a)
            TI.append((E, (i + 22 * j) / 110))
    O.key(1.0, (0, 0, 0))
    K.light("POINT", (0, 0, 1.4), 90, (1, .84, .55), .6)

    def anim(t, lt, u):
        for E, f in TI:
            k = ease(seg(u * 1.25, f, f + .05))
            E.scale = (max(.001, k),) * 3
        a = 2 * PI * (u * 1.2)
        W1.E.rotation_euler.z = PI - a * 1.0
        W1.set(t, (0, .2), -.15, 0, 0, .1, 9)
        c = lerp(-.6, .8, u)
        cam((1.55 * math.sin(c), -1.75 * math.cos(c), lerp(.45, -.15, u)), (0, .3, .10), 17, roll=lerp(-.10, .10, u))
        return {}
    return anim


def chair(loc=(0, 0, 0), h=.62):
    E = K.empty("wch", loc)
    K.prim("cylinder", "wc", O.WOOD(1), E, loc=(0, 0, h), radius=.30, depth=.05, vertices=60, bevel=.015)
    for i in range(4):
        a = PI / 4 + PI / 2 * i
        K.tube("wc", [(.20 * math.cos(a), .20 * math.sin(a), h), (.28 * math.cos(a), .28 * math.sin(a), 0)], .024, O.WOOD(0), E)
    K.prim("torus", "wc", O.BRASS(), E, loc=(0, 0, .22), major_radius=.245, minor_radius=.010, major_segments=50)
    return E


def s_glasses(S, T):
    """And why does he wear black glasses? The witness on the witness chair, mute, very cool; two small Burghis look back out of the black lenses."""
    O.back(2.8, seed=64)
    chair((.25, .55, 0))
    W1 = O.Witness((.25, .55, .645), -.25, .82)
    b = O.burghi()

    def anim(t, lt, u):
        W1.set(t, (0, 0), 0, .12 * math.sin(1.2 * lt), .04, .02, 9)
        bu(T, t, lt, b, -.62, .20, .95, z=.06, look=(.6, .0), wide=.3, brow=-.3, tilt=.18, nod=.06, arms=(1.1, 1.9), blink=lt - .8)
        cam((lerp(-.05, .35, ease(u)), lerp(-1.65, -1.40, u), lerp(1.25, 1.18, u)), (-.10, .45, 1.10), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_colour(S, T):
    """Because he sees no colours. Ziad holds three painted cards before him, green, gold, rust; the witness shrugs with both panels."""
    O.back(2.8, seed=65)
    chair((-.45, .75, 0))
    W1 = O.Witness((-.45, .75, .645), .30, .82)
    z = O.ziad()
    CA = K.empty("crd", (0, 0, 0))
    for i, m in enumerate((O.EMER(), O.GOLD(), mat("o_c1", (.56, .12, .015), .7))):
        o = K.prim("cube", "cd", m, CA, loc=(.10 * (i - 1), -.004 * i, .10), rot=(0, .32 * (i - 1), 0), scale=(.062, .002, .095), size=2, bevel=.004)

    def anim(t, lt, u):
        z.location, z.rotation_euler = (.55, .75, 0), (0, 0, -.62)
        p = Vector((.12, .22, 1.13 + .02 * math.sin(3 * lt)))
        zi(T, t, z, None, A.grip(z, p, -.4, .7), 1, yaw=-.2, brows=.3, blink=lt - 1.)
        CA.location, CA.rotation_euler = p + Vector((0, -.05, .0)), (.1, 0, -.45 + .3 * math.sin(4 * lt))
        s = max(0, math.sin(3.4 * lt - 1.2))
        W1.set(t, (0, 0), 0, .1, .05 * math.sin(3.4 * lt), .03, 9)
        W1.R.rotation_euler, W1.Q.rotation_euler = (0, .35 + .5 * s, .5), (0, -.35 - .5 * s, -.5)
        cam((lerp(.30, -.10, u), lerp(-1.75, -1.55, u), lerp(1.30, 1.20, u)), (.02, .6, 1.13), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def heatroom(seed):
    O.back(2.8, seed=seed, lamps=((-1.1, 1.6, 2.7),))


def s_warm(S, T):
    """He sees warmth. We look through his glasses: the office goes bottle green and cold; Ziad is a glowing honey figure who waves; the lamp a white drop."""
    heatroom(66)
    z = O.ziad((0, .55, 0), .1)
    bpy.context.view_layer.update()
    zz = [o for o in bpy.data.objects if any(k in o.name.lower() for k in ("snow_body", "hair", "shirt", "pant", "trouser", "jean", "shoe", "head", "eye", "brow", "teeth", "tongue"))]
    O.warmth([("dw", .13), ("dt", .20), ("dg", .16), ("df", .06), ("db", .06), ("pq", .19), ("ol", .30), ("o_kn", .24)] + [(o, .72) for o in zz] + [(o, .94) for o in zz if "body" in o.name.lower() or "head" in o.name.lower()] + [("zs", .60)])
    for o in bpy.data.objects:
        if o.name.startswith("ol") and o.type == "MESH" and max(o.dimensions) < .2:
            for sl in o.material_slots:
                sl.material = O.warmmat(1.)

    def anim(t, lt, u):
        z.location, z.rotation_euler = (0, .55, 0), (0, 0, .1)
        zi(T, t, z, (.42, -.25, 1.62 + .03 * math.sin(9 * lt), -.4 + .4 * math.sin(9 * lt), .5), None, 1, yaw=.05, brows=.4, blink=9)
        cam((lerp(-.35, .30, u), lerp(-1.55, -1.75, u), 1.35), (.02, .5, 1.25), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_tea(S, T):
    """A cup of tea glows; a cat glows on a drawer edge, its tail a warm line; the counter is cold; warm finger prints stay on the wood and fade."""
    heatroom(67)
    O.counter((0, .15, 0), 2.0, bell=False)
    CU = K.empty("cup", (-.45, .10, .82))
    V.lathe("cp", [(0, .0), (.09, .0), (.10, .012), (.06, .02), (.075, .05), (.092, .13), (.086, .13), (.07, .05), (0, .045)], O.IVOR(), CU, n=60)
    te = K.prim("cylinder", "te", O.IVOR(), CU, loc=(0, 0, .112), radius=.084, depth=.004, vertices=50)
    K.tube("cp", [(.09, 0, .11), (.14, 0, .10), (.13, 0, .05), (.078, 0, .045)], .010, O.IVOR(), CU)
    CT = K.empty("cat", (.38, .22, .82))
    f = O.IVOR()
    K.prim("uv_sphere", "ct", f, CT, loc=(0, .02, .15), scale=(.14, .13, .17), segments=40, ring_count=26)
    hd = K.empty("cth", (0, -.05, .36), CT)
    K.prim("uv_sphere", "ct", f, hd, scale=(.105, .092, .088), segments=40, ring_count=26)
    for q in (-1, 1):
        K.prim("cone", "ct", f, hd, loc=(q * .060, .0, .085), rot=(0, q * .25, 0), radius1=.036, radius2=.004, depth=.075, vertices=20)
        K.prim("uv_sphere", "cy", O.INK(), hd, loc=(q * .040, -.085, .015), scale=(.017, .008, .020), segments=16, ring_count=10)
        K.prim("uv_sphere", "ct", f, CT, loc=(q * .06, -.10, .035), scale=(.04, .06, .035), segments=20, ring_count=14)
    tl = K.tube("ct", [(.08, .08, .05), (.22, .06, .03), (.30, -.02, .06), (.33, -.06, .16)], .024, f, CT, [1, 1, .9, .6])
    PR = [K.prim("uv_sphere", "fp%d" % i, O.IVOR(), None, loc=(-.02 + .055 * i, -.02 - .012 * (1.5 - abs(i - 1.5)), .823), scale=(.018, .026, .002), segments=16, ring_count=8) for i in range(4)]
    O.warmth([("dw", .13), ("dt", .20), ("df", .06), ("db", .06), ("pq", .16), ("ol", .30), ("o_kn", .22), ("ct", .16), ("cp", .62), ("te", 1.), ("cy", .10)])
    for o in O.under(CT):
        if o.type in ("MESH", "CURVE") and not o.name.startswith("cy"):
            o.material_slots[0].material = O.warmmat(.80)
    tl.material_slots[0].material = O.warmmat(.62)
    ste = W.Dots(60, (1, .5, .1), .5, "o_ste")
    ste.o.data.materials.clear()
    ste.o.data.materials.append(O.warmmat(.55))
    q = np.random.default_rng(1).random((60, 3))

    def anim(t, lt, u):
        hd.rotation_euler = (.05 * math.sin(3 * lt), .15 * math.sin(1.5 * lt), lerp(.5, -.5, u))
        a = (q[:, 0] + .45 * lt) % 1
        ste.set(np.column_stack([-.45 + .05 * np.sin(6 * a + 6 * q[:, 1]) * (.4 + a), .10 + .04 * (q[:, 2] - .5), .95 + .42 * a]), .014 * np.sin(PI * a))
        for i, o in enumerate(PR):
            o.material_slots[0].material = O.warmmat(round(.62 - .44 * min(1, u + .06 * i), 2))
        cam((lerp(-.55, .15, ease(u)), lerp(-.95, -1.10, u), lerp(1.18, 1.25, u)), (lerp(-.30, .12, ease(u)), .15, 1.0), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_hot(S, T):
    """My head is hot! That is from so much thinking. In the picture of warmth his body is cold green, his head a glowing oven; little sparks fly out of the screw."""
    heatroom(68)
    b = O.burghi()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    hh = [o for o in O.under(H) if o.type in ("MESH", "CURVE")]
    ey = [o for o in hh if o.name.startswith(("ep", "visor"))]
    O.warmth([("dw", .13), ("dt", .20), ("df", .06), ("db", .06), ("pq", .16), ("ol", .30), ("o_kn", .22), ("belly", .34), ("wc", .28), ("dial", .40), ("belt", .30), ("arm", .30), ("claw", .36), ("pm", .36), ("spr", .55)] + [(o, .84) for o in hh] + [(o, .30) for o in ey] + [(o, 1.) for o in hh if o.name.startswith(("screw", "slot", "ew"))])
    SP = W.Dots(70, (1, .7, .3), 2., "o_spk")
    SP.o.data.materials.clear()
    SP.o.data.materials.append(O.warmmat(.95))
    q = np.random.default_rng(6).random((70, 4))

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .45, .10 * math.sin(3 * lt), z=0, look=(.1, .2), wide=.9, brow=.8, tilt=.08 * math.sin(5 * lt), arms=(2.75, 2.75), blink=lt - .8)
        bpy.context.view_layer.update()
        p = H.matrix_world @ Vector((0, 0, .54))
        a = (q[:, 0] + .9 * lt) % 1
        an = 6.283 * q[:, 1]
        SP.set(np.column_stack([p.x + .45 * a * np.cos(an) * q[:, 2], p.y + .3 * a * np.sin(an) * q[:, 2], p.z + .9 * a * (.5 + .5 * q[:, 3]) - .7 * a * a]), .013 * (1 - a))
        cam((lerp(.25, -.20, u), lerp(-1.65, -1.35, u), lerp(1.10, 1.22, u)), (0, .4, 1.20), 23, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_oil(S, T):
    """Or from too little oil. In real colours again: Ziad, quite dry, lets one drop of oil fall out of a long brass can into the screw on Burghi's head; ahh."""
    O.back(2.8, seed=69)
    b, z = O.burghi(), O.ziad()
    CN = K.empty("oil", (0, 0, 0))
    V.lathe("oi", [(0, 0), (.085, 0), (.09, .01), (.085, .05), (.03, .12), (.016, .15), (0, .15)], O.BRASS(), CN, n=60)
    K.tube("oi", [(0, 0, .14), (-.03, 0, .24), (-.14, 0, .30), (-.22, 0, .27)], .009, O.BRASS(), CN, [1.4, 1, .8, .6])
    dr = K.prim("uv_sphere", "od", mat("o_oi", (.60, .30, .02), .05, coat=1.), None, scale=(.014, .014, .02), segments=18, ring_count=12)

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .35))
        bu(T, t, lt, b, -.22, .45, .05, z=0, look=(.3, .8) if lt < .9 else (0, 0), wide=.6 if lt < .9 else .0, brow=.4, tilt=.03 * math.sin(4 * lt), arms=(1.0, 1.0), blink=.09 if lt > 1.0 else 9)
        z.location, z.rotation_euler = (.58, .72, 0), (0, 0, -.70)
        p = Vector((.20, .40, lerp(1.35, 1.64, k)))
        zi(T, t, z, None, A.grip(z, p, -.6, .5), 1, yaw=-.15, pitch=.10, brows=-.1, lids=-.15, blink=lt - .7)
        CN.location, CN.rotation_euler = p + Vector((-.06, -.03, -.06)), (0, -.35 * k, 0)
        bpy.context.view_layer.update()
        tip = CN.matrix_world @ Vector((-.22, 0, .265))
        s = max(0, lt - .55) % .7
        dr.location = tip + Vector((0, 0, -.5 * s - 2.5 * s * s))
        dr.hide_render = lt < .5 or dr.location.z < 1.52
        cam((lerp(.05, .22, u), lerp(-1.25, -1.05, u), lerp(1.45, 1.55, u)), (.10, .5, 1.45), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_drawers(S, T):
    """And the pictures stayed in the drawers for years, and nobody noticed. The aisle in dust: drawers stuffed with prints, cobwebs, one lamp; seasons of light walk across the floor."""
    L_ = O.office(seed=70, wide=1.9, k=.45, lamps=4, open_=.0)
    q = random.Random(2)
    for i in range(12):
        s = -1 if i % 2 else 1
        d = O.Drawer((s * 1.86, 1.0 + .62 * i, .50 + .36 * q.randrange(0, 5)), .54, .35, .62, None, i % 2)
        d.E.rotation_euler.z = -s * PI / 2
        d.set(q.uniform(.5, .95))
        for k in range(7):
            E, st_ = O.photo(d.B, .34, .26, seed=k)
            E.location, E.rotation_euler = (q.uniform(-.06, .06), .10 + .065 * k, .10 + q.uniform(0, .07)), (q.uniform(-.25, .25), q.uniform(-.2, .2), 0)
    WB = U.web((-1.3, 2.2, 1.9), .55, rot=.6)
    l = K.light("AREA", (-3, 2, 5), 260, (1, .70, .34), .8, (0, 4, 0))
    du = W.Dots(240, (1, .75, .4), .5, "o_dus")
    p = np.random.default_rng(3).random((240, 4))

    def anim(t, lt, u):
        a = 3 * 2 * PI * u
        l.location = (3.2 * math.cos(a), 3, 4.5 + 1.5 * math.sin(a))
        l.rotation_euler = (Vector((0, 4, .5)) - l.location).to_track_quat("-Z", "Y").to_euler()
        l.data.color = (1, .70 + .15 * math.sin(a), .34 + .2 * math.sin(a))
        du.set(np.column_stack([-1.7 + 3.4 * p[:, 0] + .1 * np.sin(t + 9 * p[:, 3]), .2 + 7 * p[:, 1], (3 * p[:, 2] - .06 * t) % 3]), .004 + .004 * p[:, 3])
        cam((lerp(.35, -.25, u), lerp(-1.3, .4, u), lerp(1.5, 1.2, u)), (lerp(.1, -.1, u), 4.5, 1.15), 19, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_both(S, T):
    """So the star was lost... and its news was lost as well? Burghi upside down deep in a drawer, only his wheel and one arm stand out; he comes up with a print on his nose."""
    O.back(2.7, seed=71)
    d = O.Drawer((0, 1.35, .72), 1.3, .55, 1.0)
    d.set(1.)
    q = random.Random(8)
    for k in range(16):
        E, s = O.photo(d.B, .34, .26, seed=k)
        E.location, E.rotation_euler = (q.uniform(-.45, .45), .12 + .05 * k, .14 + q.uniform(0, .08)), (q.uniform(-.3, .3), q.uniform(-.4, .4), 0)
    b = O.burghi()
    PH, s = O.photo(bpy.data.objects["b_head"], .30, .24)
    PH.location, PH.rotation_euler = (.17, -.31, .16), (.15, .5, 0)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .55))
        bu(T, t, lt, b, 0, .95, 0, z=0, look=(-.4, .1), wide=.9, brow=lerp(1, -.7, seg(u, .4, .6)), tilt=.10 * math.sin(4 * lt), arms=(lerp(2.9, 1.9, k), lerp(2.9, 1.9, k)), blink=lt - 1.1)
        b.rotation_euler = (lerp(PI, 0, k), 0, .1)
        b.location = (0, lerp(.80, .92, k), lerp(1.75, .32, k) + .25 * math.sin(PI * k))
        cam((lerp(.45, .05, u), lerp(-1.45, -1.25, u), lerp(1.55, 1.40, u)), (0, .7, lerp(1.15, 1.25, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_scholars(S, T):
    """Until the scholars opened the drawer. Light falls in from above as if we lay at the bottom among the prints: the drawer opens; three faces and a pencil look down."""
    A.air("office", .8, (0, 0, 2))
    for s in (-1, 1):
        K.prim("cube", "da", O.WOOD(1), None, loc=(s * .85, 0, .35), scale=(.03, 1.0, .55), size=2, bevel=.01)
        K.prim("cube", "da", O.WOOD(1), None, loc=(0, s * 1.0, .35), scale=(.85, .03, .55), size=2, bevel=.01)
    LD = K.prim("cube", "da", O.WOOD(2), None, loc=(0, 0, .93), scale=(.95, 1.15, .02), size=2)
    q = random.Random(4)
    for k in range(10):
        E, s = O.photo(None, .34, .26, seed=k)
        E.location, E.rotation_euler = (q.choice((-1, 1)) * q.uniform(.35, .7), q.uniform(-.8, .8), .05 + .04 * k), (-1.0 + q.uniform(-.3, .3), q.uniform(-.4, .4), q.uniform(0, 6))
    L_ = [O.scholar(2, (.0, 1.05, .62), 0, .9), O.scholar(1, (-.85, .40, .6), .9, .9), O.scholar(3, (.88, .35, .6), -.9, .9)]
    LP = O.lamp((.1, .3, 3.2), 1.2, 160)
    K.light('AREA', (0, -.7, .10), 26, (1, .78, .44), 1.2, (0, .5, 1.6)).visible_glossy = False
    K.prim('cube', 'cl', O.WOOD(1), None, loc=(0, 2, 5.2), scale=(6, 6, .05), size=2)
    K.light("AREA", (0, -.5, 3.4), 90, (1, .82, .5), 1.4, (0, 0, .4))

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .7))
        LD.location.y = lerp(0, 2.6, k)
        for i, s in enumerate(L_):
            s.R.rotation_euler.x = .30 + .04 * math.sin(3 * lt + i)
            s.pose(t + i, look=(0, -.7), wide=.7 * k)
        cam((lerp(-.15, .15, u), lerp(-.55, -.45, u), .12), (0, .22, 1.5), 15, roll=lerp(-.15, .12, u))
        return {}
    return anim


def s_compare(S, T):
    """And compared the pictures. Two prints under a round glass: the same small stars; here a bright one, there nothing; a pencil draws a ring round the nothing."""
    A.air("office", .8, (0, 0, 1))
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, 0, -.03), scale=(1.6, 1.2, .03), size=2, bevel=.01)
    for s, on in ((-1, True), (1, False)):
        E, st_ = O.photo(None, .74, .60, star=on, warm=2.6)
        E.location, E.rotation_euler = (s * .40, 0, .006), (-PI / 2, 0, -.05 * s)
    M_ = N.magnifier(None, 2.6)
    n = 40
    RG = K.tube("rg", [(.474 + .062 * math.cos(2 * PI * i / 11 + 1), .064 + .062 * math.sin(2 * PI * i / 11 + 1), .014) for i in range(13)], .0045, mat("o_rdp", (.80, .14, .01), .6, emit=(.80, .14, .01), es=.3), None)
    PN = K.empty("pnc", (0, 0, 0))
    K.prim("cylinder", "pn", mat("o_pe", (.80, .30, .03), .4, coat=.6), PN, loc=(0, 0, .22), radius=.022, depth=.36, vertices=6)
    K.prim("cone", "pn", O.IVOR(), PN, loc=(0, 0, .022), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.05, vertices=6)
    O.key(1.0, (0, 0, 0))
    O.lamp((-.2, .8, 1.5), 1., 30)

    def anim(t, lt, u):
        k = seg(u, .35, .75)
        RG.data.bevel_factor_end = max(.001, k)
        a = 2 * PI * k * 12 / 11 + 1
        PN.location = (.474 + .062 * math.cos(a), .064 + .062 * math.sin(a), .02 + .25 * (1 - seg(u, .25, .35)))
        PN.rotation_euler = (.5, .5, 0)
        PN.scale = (1,) * 3
        x = lerp(-.40, -.9, ease(seg(u, .05, .4)))
        M_.location, M_.rotation_euler = (x, -.10, .20), (-PI / 2 + .1, 0, .3)
        cam((lerp(-.35, .42, ease(u)), lerp(-.75, -.52, u), lerp(1.05, .80, u)), (lerp(-.25, .40, ease(u)), .03, 0), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_missing(S, T):
    """They opened an old drawer... and found a star too few. Burghi holds the print with the hole in it before his face and looks at us through the hole."""
    O.back(2.8, seed=73)
    b = O.burghi()
    W1 = O.Witness((.85, 1.05, .30), -.45, .8)
    n = 60
    v, f = [], []
    for i in range(n):
        a = 2 * PI * i / n
        c, s = math.cos(a), math.sin(a)
        k = 1 / max(abs(c) / .36, abs(s) / .28)
        v += [(.12 * c, 0, .12 * s), (k * c * .93, 0, k * s * .91), (k * c * .931, -.001, k * s * .911), (k * c, -.001, k * s)]
    fr = [(4 * i, 4 * i + 1, 4 * ((i + 1) % n) + 1, 4 * ((i + 1) % n)) for i in range(n)]
    f2 = [(4 * i + 2, 4 * i + 3, 4 * ((i + 1) % n) + 3, 4 * ((i + 1) % n) + 2) for i in range(n)]
    P = K.empty("prt", (0, 0, 0))
    o = K.mesh("pr", v, fr + f2, mat("o_pk", (.006, .022, .018), .35, coat=.6), P, smooth=False)
    o.data.materials.append(O.IVOR())
    o.data.polygons.foreach_set("material_index", [0] * n + [1] * n)
    q = random.Random(9)
    D_ = W.Dots(22, (1, .55, .14), 1.7, "o_ph", P)
    pp = [(q.uniform(-.31, .31), q.uniform(-.23, .23)) for _ in range(60)]
    pp = [p for p in pp if math.hypot(*p) > .15][:22]
    D_.set([(x, -.004, z) for x, z in pp], .007)

    def anim(t, lt, u):
        W1.set(t, (-.5, 0), .05, .3, .06 * math.sin(3 * lt), .05, lt - 1.2, .3, down=ease(seg(u, .5, .7)))
        bu(T, t, lt, b, -.05, .50, 0, z=.02, look=(0, .0), wide=.9, brow=.6, tilt=.05 * math.sin(3 * lt), arms=(1.85, 1.85), blink=lt - 1.3)
        k = ease(seg(lt, .0, .3))
        P.location, P.rotation_euler = (.065 + .02 * math.sin(3 * lt), .06, lerp(.7, 1.30, k)), (0, .05 * math.sin(3 * lt), 0)
        cam((lerp(-.10, .12, u), lerp(-1.45, -1.15, u), 1.26), (.05, .4, 1.22), 24, roll=lerp(.04, -.05, u))
        return {}
    return anim
