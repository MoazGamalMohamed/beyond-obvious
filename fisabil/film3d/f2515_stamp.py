"""FILM 25, scene 15: closing time. The stamp falls at last: we do not know yet. A bell that nobody rang; the office is gone; the sock comes back."""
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
SOURCES = [(2, 2, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_lamps)), dict(t0=w(0) - .3, f=live(s_desk)), dict(t0=w(1) - .3, f=live(s_rack)), dict(t0=g(1, .52), f=live(s_print)), dict(t0=w(2) - .3, f=live(s_thin)), dict(t0=w(3) - .3, f=live(s_nest)),
            dict(t0=w(4) - .3, f=live(s_best)), dict(t0=w(5) - .3, f=live(s_two)), dict(t0=w(6) - .3, f=live(s_post)), dict(t0=g(6, .36), f=live(s_earth)), dict(t0=g(6, .74), f=live(s_waves)), dict(t0=w(7) - .3, f=live(s_who)),
            dict(t0=e(7) + .15, f=live(s_ding)), dict(t0=w(8) - .3, f=live(s_gone)), dict(t0=w(9) - .3, f=live(s_run)), dict(t0=w(10) - .3, f=live(s_sock))]


def s_lamps(S, T):
    """Closing time. The long aisle; one lamp after the other goes out from the far end towards us; rain runs over the glass roof."""
    O.space(.5)
    for s in (-1, 1):
        E = K.empty("wal", (s * 1.7, 10, 0))
        E.rotation_euler.z = -s * PI / 2
        O.drawers(E, 26, 7, seed=200 + s)
    O.parquet()
    LL = []
    for i in range(8):
        y = 1.2 + 2.3 * i
        a = set(bpy.data.objects)
        O.lamp((0, y, 2.55), 1.1, 90)
        LL.append(([o for o in bpy.data.objects if o not in a and (o.type == "LIGHT")], [o for o in bpy.data.objects if o not in a and o.type == "MESH" and o.data.materials and "am" in o.data.materials[0].name.lower()], i))
    n = 700
    q = np.random.default_rng(3).random((n, 4))
    D_ = W.Dots(n, (.62, 1, .74), .25, "o_rn9")
    D_.V[:, 2] *= 9

    def anim(t, lt, u):
        for li, me, i in LL:
            on = u < .16 + .72 * (7 - i) / 7
            for o in li:
                o.hide_render = not on
        a = (q[:, 0] + 1.7 * t * (.8 + .4 * q[:, 3])) % 1
        D_.set(np.column_stack([3.4 * (q[:, 1] - .5), 18 * q[:, 2], 7 - 3.4 * a]), .004)
        cam((lerp(-.65, .30, ease(u)), lerp(-1.6, -.9, u), lerp(1.9, 1.45, u)), (0, 6, lerp(1.75, 1.85, u)), 18, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_desk(S, T):
    """It is time to close. What will you write in the form? One lamp is left over the counter; Ziad with his bag on the shoulder leans on it; Burghi behind the form with the pencil high."""
    O.office(seed=201, wide=2.8, k=.32, lamps=0)
    O.counter((0, .45, 0), 2.1, bell=False)
    O.sheet((.20, .30, .845), .50, .52, .05)
    O.ring((-.70, .28, .845))
    O.lamp((.05, .45, 2.05), 1.1, 75)
    z, b = O.ziad(), O.burghi()
    PE = K.prim("cylinder", "pe", mat("o_pe", (.80, .30, .03), .4, coat=.6), None, radius=.012, depth=.26, vertices=6)

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.98, .30, 0), (0, 0, .95)
        zi(T, t, z, (.20, -.42, .98, -.5, 1.0), None, ease(seg(u, .0, .3)), yaw=.10, pitch=.05, lean=.10, brows=.3, blink=lt - .8)
        bu(T, t, lt, b, .22, 1.05, -.12, z=.10, look=(lerp(-.7, .0, seg(u, .6, .7)), lerp(.1, -.6, seg(u, .6, .7))), wide=.3, brow=-.2, tilt=.05 * math.sin(3 * lt), arms=(1.3, 2.0), blink=lt - 1.1)
        bpy.context.view_layer.update()
        PE.location, PE.rotation_euler = O.claw(1) + Vector((.0, -.03, .06)), (.4, .3 + .1 * math.sin(5 * lt), 0)
        cam((lerp(.95, .30, u), lerp(-1.75, -1.55, u), lerp(1.55, 1.30, u)), (-.18, .55, lerp(1.12, 1.16, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_rack(S, T):
    """Found? Or lost? I have no stamp that says: we do not know yet. The stamp rack turns before his eyes; he lifts one, puts it back, lifts the other, puts it back; the last hook is empty."""
    O.back(2.8, seed=202, k=.6)
    O.counter((0, .15, 0), 2.0, bell=False)
    b = O.burghi()
    RK = K.empty("rak", (-.40, .0, .84))
    V.lathe("rk", [(.16, 0), (.17, .015), (.05, .035), (.018, .06), (.018, .50), (.03, .52), (0, .55)], O.BRASS(), RK, n=50)
    K.prim("torus", "rk", O.BRASS(), RK, loc=(0, 0, .42), major_radius=.21, minor_radius=.010, major_segments=70)
    for a in range(3):
        K.tube("rk", [(0, 0, .42), (.21 * math.cos(2.094 * a), .21 * math.sin(2.094 * a), .42)], .007, O.BRASS(), RK)
    HK = []
    for i in range(6):
        a = 2 * PI * i / 6
        E = K.empty("hok", (.21 * math.cos(a), .21 * math.sin(a), .42), RK)
        K.tube("rk", [(0, 0, 0), (0, 0, -.05), (.015, 0, -.065)], .005, O.BRASS(), E)
        if i != 4:
            V.lathe("sp", [(0, -.30), (.055, -.30), (.058, -.275), (.024, -.265), (.013, -.23), (.012, -.17), (.022, -.14), (.024, -.11), (0, -.075)], O.WOOD(i % 3), K.empty("spe", (0, 0, 0), E), n=40)
        HK.append(E)

    def anim(t, lt, u):
        RK.rotation_euler.z = lerp(0, -2 * PI * 4 / 6 - PI / 2 + 2 * PI, ease(u)) + .04 * math.sin(9 * lt)
        for i, e in enumerate(HK):
            e.rotation_euler.y = .10 * math.sin(6 * lt + i)
        bu(T, t, lt, b, .22, .85, -.25, z=.12, look=(-.7 + .15 * math.sin(4 * lt), -.35), wide=lerp(.3, .9, u), brow=lerp(.1, -.9, u), tilt=.07 * math.sin(3 * lt), arms=(1.6 + .3 * math.sin(5 * lt), 1.6 - .3 * math.sin(5 * lt)), blink=lt - .8)
        cam((lerp(-.45, .10, u), lerp(-1.25, -.95, u), lerp(1.20, 1.28, u)), (0, .3, 1.16), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_print(S, T):
    """The stamp falls at last. The sheet from above; a brand new stamp, still with wood shavings on it, comes down with a bang; it lifts, and there it stands in green ink: we do not know yet."""
    O.back(2.6, seed=203, k=.6)
    O.counter((0, .2, 0), 2.4, bell=False)
    O.sheet((0, .10, .845), .78, .62, .05)
    ST = O.Stamp("s25_notyet.png", (0, .02, .85), 1.10)
    q = random.Random(4)
    SH = []
    for i in range(18):
        P = [(.03 * math.cos(.9 * j) * (1 + .1 * j), .012 * j, .03 * math.sin(.9 * j) * (1 + .1 * j)) for j in range(9)]
        SH.append((K.tube("shv", P, .006, mat("o_shv", (.80, .56, .26), .8), None, [.6, 1, 1, .4]), q.uniform(-.55, .55), q.uniform(-.2, .35), q.random()))

    def anim(t, lt, u):
        d = seg(u, .06, .20) ** 2
        up = ease(seg(u, .40, .60))
        ST.hit(d * (1 - up), after=u > .20)
        ST.H.location.x, ST.H.location.y = .55 * up, .10 * up
        ST.H.location.z += .25 * up
        a = max(0, lt - .20 * T_LEN(T, u, lt))
        j = max(0, 1.5 * a - 4.9 * a * a) if u > .20 else 0
        for o, x, y, p in SH:
            o.location, o.rotation_euler = (x, y, .862 + (.4 + .8 * p) * j), (6 * j * p, 5 * j, 6 * p)
        k = math.exp(-9 * a) if u > .20 else 0
        cam((lerp(.38, .04, ease(u)), lerp(-.80, -.52, ease(u)), lerp(1.62, 1.50, u) + .012 * k * math.sin(60 * lt)), (0, .06, .86), 27, roll=lerp(.12, -.03, u))
        return {}
    return anim


def T_LEN(T, u, lt):
    """Length of the running shot."""
    return lt / u if u > .01 else 9.


def s_thin(S, T):
    """The dust will get thinner with the years. And then we shall look again. The brown bank in the black opens like a curtain of smoke; far behind it something small and gold, or nothing? a pair of field glasses in two claws rises before it."""
    O.space()
    st = O.stars(900, 204)
    import f2511_curtain as f11
    DW = f11.dustwall(9000, 5, 4.4, 1.4, (8.5, 5.0))
    GL = K.prim("uv_sphere", "gl", K.pbr("o_em3", (.05, .012, .001), .8, emit=(1, .34, .01), es=2.2), None, loc=(.25, 7.5, .15), radius=.09, segments=30, ring_count=20)
    l = K.light("POINT", (.25, 5.6, .15), 40, (1, .42, .08), .3)
    K.light("AREA", (-3, 0, 3), 90, (.85, 1, .72), 1.5, (0, 4, 0)).visible_glossy = False
    b = O.burghi()
    B1 = K.empty("bin", (0, 0, 0))
    for s in (-1, 1):
        V.lathe("bn", [(.030, 0), (.040, .02), (.038, .06), (.052, .12), (.056, .20), (.050, .20), (0, .18)], O.EMER(), K.empty("bne", (s * .068, 0, 0), B1), n=40)
        K.prim("torus", "bn", O.BRASS(), B1, loc=(s * .068, 0, .20), major_radius=.054, minor_radius=.007, major_segments=40)
    O.key(.8, (-.5, 1.2, .3))

    def anim(t, lt, u):
        st(t)
        DW(t, lerp(1.0, .22, ease(seg(u, .05, .85))))
        k = 1 + .3 * math.sin(2.2 * lt)
        GL.scale = (k,) * 3
        l.data.energy = 40 * k
        bu(T, t, lt, b, -.62, 1.35, PI - .35, z=-1.05, look=(0, 0), arms=(2.2, 2.2), blink=9, tilt=.05 * math.sin(2 * lt))
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        B1.matrix_world = H @ Matrix.Translation((0, -.30, .25)) @ Matrix.Rotation(PI / 2, 4, "X")
        cam((lerp(.7, -.05, u), lerp(-1.0, -.7, u), lerp(.35, .30, u)), (lerp(-.05, .0, u), 3.4, .12), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_nest(S, T):
    """I shall leave it a drawer open... and a lamp, in case it comes back. He tucks a tiny blanket into an open drawer, sets a small burning lamp on its edge and pats the pillow."""
    O.back(1.9, seed=205, k=.38, w=11, h=6, lamps=())
    DR = O.Drawer((.15, 1.86, .74), 1.0, .42, .95)
    DR.set(1)
    B_ = DR.B
    K.prim("cube", "bd", mat("o_mt2", (.80, .70, .46), .9, sss=.1), B_, loc=(0, .46, -.04), scale=(.43, .40, .07), size=2, bevel=.04)
    K.prim("uv_sphere", "bd", O.IVOR(), B_, loc=(0, .76, .08), scale=(.22, .11, .055), segments=50, ring_count=30)
    K.prim("cube", "bd", mat("o_bk9", (.60, .28, .04), .95, bump=1., bscale=60, sss=.08), B_, loc=(0, .34, .045), scale=(.44, .28, .030), size=2, bevel=.03)
    LP = K.empty("nlp", (.40, .02, .215), B_)
    V.lathe("nl", [(.055, 0), (.060, .008), (.045, .03), (.020, .045), (.020, .06)], O.BRASS(), LP, n=40)
    X.thin(V.lathe("nl", [(.030, .06), (.046, .10), (.034, .17), (.026, .21)], K.pbr("o_gg", (.85, 1, .88), .03, coat=1., alpha=.16), LP, n=40))
    FL = K.prim("uv_sphere", "nl", O.AMB(6.), LP, loc=(0, 0, .11), scale=(.011, .011, .030), segments=20, ring_count=14)
    l = K.light("POINT", (0, -.03, .16), 14, (1, .62, .24), .03, None, LP)
    b = O.burghi()

    def anim(t, lt, u):
        l.data.energy = 14 * (1 + .06 * math.sin(13 * t))
        FL.scale.z = .030 * (1 + .12 * math.sin(11 * t))
        p = abs(math.sin(5 * lt)) * (u < .6)
        bu(T, t, lt, b, -.72, 1.02, 1.0, z=.05, look=(.7, -.45), wide=.0, brow=1, tilt=.12, nod=.12, arms=(1.0, 1.75 + .18 * p), blink=lt - .8 if lt < 2 else lt - 2.4)
        cam((lerp(.85, .30, u), lerp(-.95, -.75, u), lerp(1.65, 1.45, u)), (lerp(-.10, -.16, u), 1.15, lerp(1.02, 1.05, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_best(S, T):
    """That is the nicest stamp in the whole office. Ziad holds the sheet to the lamp, the green words shine through; behind him Burghi grows a hand taller."""
    O.back(2.8, seed=206, k=.7)
    z, b = O.ziad(), O.burghi()
    SH = O.sheet((0, 0, 0), .40, .52, n=6, seed=3)
    SH2 = O.Stamp("s25_notyet.png", (0, -.12, .003), .62, SH)
    for o in O.under(SH2.H):
        o.hide_render = True
    SH2.w.hide_render = False

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.30, .45, 0), (0, 0, .20)
        P = Vector((.10, .06, 1.34 + .01 * math.sin(2 * lt)))
        SH.location, SH.rotation_euler = P, (PI / 2 - .18, 0, .10)
        zi(T, t, z, A.grip(z, P + Vector((.17, .03, -.18)), -.3, .9), None, 1, yaw=.28, pitch=.02, brows=.5, tilt=.05, blink=lt - .8)
        k = ease(seg(u, .35, .75))
        bu(T, t, lt, b, .78, .95, -.30, z=.02 + .14 * k, look=(-.6, .1), wide=.3, brow=1, tilt=.05 * math.sin(3 * lt), arms=(1.3, 1.3), blink=lt - 1.2)
        cam((lerp(-.35, .20, u), lerp(-1.45, -1.20, u), lerp(1.40, 1.36, u)), (.14, .4, 1.30), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_two(S, T):
    """And you, what do you think? A black hole, or a star in hiding? Ziad looks at us; over one hand floats the black ball, over the other a small gold star behind a scrap of brown curtain."""
    O.back(3.2, seed=207, k=.75, w=12, h=6)
    z = O.ziad()
    HO = O.Hole((0, 0, 0), .105, .22)
    SR = O.Star((0, 0, 0), .125, es=.62, flames=16)
    o, f = O.curtain(-.24, .24, 0, .20, -.22, (.30, .17, .06), n=60, folds=.09, name="cts")
    o.scale.y = .30
    K.light("POINT", (.55, -.2, 1.65), 5, (1, .6, .2), .1)

    def anim(t, lt, u):
        z.location, z.rotation_euler = (0, .55, 0), (0, 0, .03 * math.sin(lt))
        a, b_ = ease(seg(u, .30, .42)), ease(seg(u, .55, .68))
        zi(T, t, z, (.46, -.32, 1.16, -1.0, .2), (-.46, -.32, 1.16, -1.0, .2), ease(seg(u, .05, .3)), yaw=-.28 * a * (1 - b_) + .28 * b_, pitch=.05, brows=.5, lids=.15, tilt=.05, blink=lt - .9)
        HO.E.location, HO.E.scale = (-.50, .16, 1.42 + .02 * math.sin(2 * lt)), (.105 * max(.01, a),) * 3
        HO.set(t)
        P = Vector((.50, .16, 1.42 + .02 * math.sin(2 * lt + 1)))
        SR.E.location, SR.E.scale = P + Vector((0, .10, 0)), (.125 * max(.01, b_),) * 3
        SR.set(t, (-.5, -.1), .3, .1, (lt * 1.1) % 2.4, 1, 1, brow=.7)
        k = .55 * abs(math.sin(1.9 * lt))
        o.location, o.scale = P + Vector((0, -.06, 0)), (max(.01, b_), .30, max(.01, b_))
        f(k, 1.4 * t)
        cam((lerp(.40, -.10, u), lerp(-1.60, -1.25, u), lerp(1.40, 1.44, u)), (0, .45, 1.36), 21, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_post(S, T):
    """Answer us and follow us. The front hatch of the office: hundreds of letters pour out of a brass letter slot on to Burghi, who swims in them and holds one up."""
    O.back(2.6, seed=208, w=11, h=6)
    q = random.Random(3)
    lt_ = []
    m1, m2 = O.IVOR(), mat("o_pg7", (.70, .58, .34), .8)

    def letter(par=None):
        E = K.empty("ltr", (0, 0, 0), par)
        K.prim("cube", "lt", m1 if q.random() < .6 else m2, E, scale=(.13, .085, .006), size=2, bevel=.003)
        K.tube("lt", [(-.125, .08, .008), (0, -.01, .009), (.125, .08, .008)], .0025, O.WOOD(1), E)
        K.prim("cylinder", "lt", O.EMER() if q.random() < .5 else mat("o_ho", (.86, .42, .03), .6, sss=.1), E, loc=(0, -.012, .009), radius=.020, depth=.006, vertices=24)
        return E
    for i in range(150):
        E = letter()
        x, y = q.uniform(-1.5, 1.5), q.uniform(-.1, 1.5)
        E.location = (x, y, .04 + .42 * math.exp(-(x * x + (y - .6) ** 2) / .7) * q.random() ** .5)
        E.rotation_euler = (q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, 6))
    FL = [(letter(), q.random(), q.uniform(-1, 1), q.random()) for _ in range(34)]
    K.prim("cube", "sl", O.BRASS(), None, loc=(0, 2.50, 2.10), scale=(.42, .03, .12), size=2, bevel=.01)
    K.prim("cube", "sl", O.DARK(), None, loc=(0, 2.47, 2.10), scale=(.34, .01, .05), size=2)
    b = O.burghi()
    HL = letter()

    def anim(t, lt, u):
        for E, p, x, r in FL:
            f = (p + .85 * lt) % 1
            E.location = (.25 * x + 1.1 * x * f, 2.4 - 2.2 * f, 2.10 + .55 * f - 2.4 * f * f)
            E.rotation_euler = (7 * f * r, 5 * f * x, 6 * p)
        bu(T, t, lt, b, .02, .62, .10 * math.sin(3 * lt), z=-.12 + .03 * math.sin(6 * lt), look=(.2, .4), wide=.8, brow=1, tilt=.10 * math.sin(4 * lt), arms=(2.0 + .4 * math.sin(8 * lt), 2.7 + .1 * math.sin(7 * lt)), blink=lt - .7)
        bpy.context.view_layer.update()
        HL.location, HL.rotation_euler = O.claw(1) + Vector((.0, -.03, .08)), (PI / 2 - .1, .15 * math.sin(7 * lt), 0)
        cam((lerp(-.55, .20, u), lerp(-1.70, -1.50, u), lerp(1.15, 1.05, u)), (0, .6, 1.0), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_earth(S, T):
    """In the next film... the Earth rang like a bell. The Earth hangs in the black under a brass crown, a clapper below it; it swings and rings, gold rings of sound run out from it."""
    O.space()
    st = O.stars(1000, 209)
    import f2504_witness as f4
    PV = K.empty("bpv", (0, 3.4, 1.9))
    EA = f4.globe((0, 0, 0), 1.0)
    HD = K.empty("ehd", (0, 0, -1.75), PV)
    EE = EA if hasattr(EA, "parent") else EA.E
    EE.parent, EE.location = HD, (0, 0, 0)
    V.lathe("be9", [(1.10, -.10), (1.16, -.06), (1.10, .0), (1.04, .02)], O.GOLD(), HD, n=90)
    V.lathe("be9", [(.42, .92), (.40, .98), (.16, 1.08), (.08, 1.20), (.05, 1.75)], O.GOLD(), HD, n=60)
    CP = K.empty("clp", (0, 0, -.9), HD)
    K.tube("be9", [(0, 0, 0), (0, 0, -.35)], .035, O.BRASS(), CP)
    K.prim("uv_sphere", "be9", O.BRASS(), CP, loc=(0, 0, -.45), radius=.13, segments=40, ring_count=26)
    rm = K.pbr("o_rn", (1, .55, .12), .4, emit=(1, .46, .06), es=1.4)
    RG = [K.prim("torus", "rn", rm, None, rot=(PI / 2, 0, 0), major_radius=1., minor_radius=.007, major_segments=120) for _ in range(6)]
    O.key(1., (0, 3.4, .1))

    def anim(t, lt, u):
        st(t)
        a = .24 * math.sin(3.4 * lt)
        PV.rotation_euler.y = a
        CP.rotation_euler.y = -1.6 * a
        HD.rotation_euler = (0, .012 * math.sin(70 * lt), 0)
        for i, o in enumerate(RG):
            f = (.55 * lt + i / 6) % 1
            s = 1.2 + 2.6 * f
            o.location, o.scale = (0, 3.7, .12), (s, s, max(.001, (1 - f) * 2.2))
        cam((lerp(-.8, .4, u), lerp(-1.6, -1.2, u), lerp(.0, .35, u)), (0, 3.4, .22), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_waves(S, T):
    """...nine days! And nobody heard it. A quiet lamp lit bedroom: a glass of water on a bed table; tiny rings run over the water, again and again; a clock hand turns; behind it a sleeper's feet in the lost sock's twin."""
    A.air("office", .6, (0, 0, .5))
    K.prim("cube", "tb", O.WOOD(0), None, loc=(0, .5, -.05), scale=(1.3, .7, .05), size=2, bevel=.012)
    K.prim("cube", "wl", mat("o_wp", (.045, .15, .090), .9, bump=.3, bscale=30), None, loc=(0, 3.0, 1.0), scale=(4, .04, 2), size=2)
    GL = K.empty("gls", (-.05, .40, 0))
    X.thin(V.lathe("gs", [(0, .004), (.13, .004), (.16, .40), (.165, .44)], K.pbr("o_gg", (.95, 1, .95), .02, coat=1., alpha=.10), GL, n=70))
    nr, na = 34, 70
    WA = K.mesh("wt", [(0, 0, 0)] * (nr * na), [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(nr - 1) for i in range(na)], mat("o_wa", (.03, .40, .28), .03, coat=1.), GL)
    V.lathe("wt", [(0, .012), (.124, .012), (.148, .315)], mat("o_wa", (.03, .40, .28), .03, coat=1.), GL, n=70)
    import f2508_fall as f8
    E, H = f8.watch(.46)
    E.location, E.rotation_euler = (.52, .78, .26), (-.10, 0, -.30)
    K.prim("cube", "bd", mat("o_mt2", (.80, .70, .46), .9, sss=.1), None, loc=(-1.2, 1.9, .12), scale=(1.5, .7, .22), size=2, bevel=.10)
    SK = O.Sock(None, 1.0)
    SK.E.location, SK.E.rotation_euler = (-.42, 1.5, .40), (0, PI / 2, .3)
    O.lamp((.05, .9, 1.35), 1.0, 26)
    r = np.linspace(.002, 1, nr)[:, None]
    a = 2 * PI * np.arange(na)[None, :] / na

    def anim(t, lt, u):
        H.rotation_euler.y = 3 * lt
        z = .315 + .010 * np.sin(26 * r - 15 * t) * (1 - .5 * r) * (.6 + .4 * math.sin(2 * t)) + 0 * a
        R_ = .149 * r
        A.put(WA, np.stack([R_ * np.cos(a), R_ * np.sin(a), z], -1).reshape(-1, 3))
        SK.rest(t, .02)
        cam((lerp(.38, -.10, u), lerp(-.75, -.45, u), lerp(.80, .66, u)), (.03, .5, lerp(.30, .31, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_who(S, T):
    """Nine days? And who struck the bell? Burghi has the brass desk bell on his head like a hat and holds it with both claws so that it stops humming; his eyes tremble."""
    O.back(2.8, seed=210)
    b = O.burghi()
    BL = K.empty("bhb", (0, .02, .40), bpy.data.objects["b_head"])
    V.lathe("bb", [(.36, -.04), (.375, -.02), (.34, .06), (.24, .20), (.10, .26), (0, .27)], O.GOLD(), BL, n=90)
    K.prim("cylinder", "bb", O.GOLD(), BL, loc=(0, 0, .30), radius=.035, depth=.08, vertices=30, bevel=.01)

    def anim(t, lt, u):
        a = math.exp(-1.2 * lt)
        BL.rotation_euler = (.05 * a * math.sin(55 * lt), .06 * a * math.sin(47 * lt), 0)
        bu(T, t, lt, b, .01 * a * math.sin(60 * lt), .45, .06, z=0, look=(.5 * math.sin(2.6 * lt), .1 + .1 * a * math.sin(50 * lt)), wide=.9, brow=-.4, tilt=.04 * math.sin(2 * lt), arms=(2.45, 2.45), blink=lt - 1.0)
        cam((lerp(.35, -.15, u), lerp(-1.50, -1.25, u), lerp(1.10, 1.20, u)), (0, .4, 1.20), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_ding(S, T):
    """The bell on the counter, by itself: ding. Nobody there. Behind it, small, at the end of the aisle, the bottom drawer stands open; its edge glows."""
    O.office(seed=211, wide=2.8, k=.45, lamps=1, deep=12)
    O.counter((0, .30, 0), 2.0, bell=False)
    BL = O.ring((-.10, .10, .845), None, 1.25)
    DR = O.Drawer((.55, 6.0, .35), 1.2, .6, 1.0)
    HO = O.Hole((0, .45, .34), .20, .30, DR.B)
    K.light("AREA", (-1.6, -1.2, 2.8), 130, (1, .82, .54), 1.0, (0, .4, .9)).visible_glossy = False
    K.light("AREA", (-1.4, 3.5, 3.0), 160, (.70, 1, .74), 1.4, (.5, 6, .5)).visible_glossy = False
    l = K.light("POINT", (.55, 4.7, 1.0), 60, (1, .58, .20), .2)

    def anim(t, lt, u):
        BL.set(lt, (.35,))
        k = ease(seg(u, .55, .95))
        DR.set(k)
        HO.set(t, k)
        l.data.energy = 90 * k
        cam((lerp(-.75, -.15, u), lerp(-.95, -.70, u), lerp(1.05, 1.15, u)), (lerp(-.08, .16, ease(u)), lerp(.4, 3.0, ease(u)), lerp(.92, .80, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def tiles(n=(9, 16), y0=-.6):
    """Loose parquet tiles; set(front): tiles beyond y = front fly to the hole."""
    T_ = []
    for i in range(n[0]):
        for j in range(n[1]):
            x, y = (i - (n[0] - 1) / 2) * .40, y0 + .40 * j
            T_.append((K.prim("cube", "tl", O.WOOD((i + j) % 3), None, loc=(x, y, -.03), scale=(.196, .196, .03), size=2, bevel=.006), x, y, (i * 7 + j * 3) % 10 / 10))

    def f(front, C_, t):
        for o, x, y, r in T_:
            k = max(0, min(1, (y - front) / 2.6 + .25 * r - .12))
            P = Vector((x, y, -.03)).lerp(Vector(C_), k ** 1.6)
            P.z += .5 * math.sin(PI * k) * (r - .3)
            o.location, o.rotation_euler = P, (5 * k * r, 6 * k * (r - .5), 4 * k)
            s = 1 - .95 * k ** 3
            o.scale = (.196 * s, .196 * s, .03 * s)
    return f


def s_gone(S, T):
    """Ziad... where is the office? The two stand back to us and to nothing on a last patch of parquet; no wall, no lamp; the counter just sails away behind them into a black round thing with a gold rim."""
    O.space()
    st = O.stars(900, 212)
    HO = O.Hole((0, 9.5, 1.7), 1.25, .22)
    K.light("POINT", (0, 7.0, 2.2), 260, (1, .58, .2), .6)
    TI = tiles()
    z, b = O.ziad(), O.burghi()
    a = set(bpy.data.objects)
    O.counter((0, 0, 0), 1.9, bell=False)
    CT = K.empty("ctp", (0, 0, 0))
    for o in bpy.data.objects:
        if o not in a and o.parent is None and o is not CT:
            o.parent = CT
    TH = O.things(5, 17, ((0, .01), (0, .01)), 0, 1.)
    for o in TH[::6]:
        o.location.z = -90
    TH = [o for i, o in enumerate(TH) if i % 6 != 0]
    q = np.random.default_rng(5).random((len(TH), 3))
    O.key(1., (0, .8, 1.1))

    def anim(t, lt, u):
        st(t)
        HO.set(t)
        C_ = (0, 9.4, 1.7)
        TI(lerp(2.6, 1.7, u), C_, t)
        k = ease(seg(u, .0, .8)) * .85
        CT.location = Vector((-.5, 2.6, 0)).lerp(Vector((0, 9, 1.4)), k)
        CT.rotation_euler, CT.scale = (.8 * k, 1.2 * k, .9 * k), (1 - .75 * k,) * 3
        for o, p in zip(TH, q):
            f = (p[0] + .30 * lt) % 1
            r = lerp(2.4, .3, f)
            an = 6.28 * p[1] + 3 * f
            o.location = (r * math.cos(an), lerp(2.5, 9, f ** 1.3), 1.7 + r * .8 * math.sin(an))
            o.rotation_euler, o.scale = (3 * lt, 2 * lt, 5 * p[2]), (1 - .8 * f,) * 3
        z.location, z.rotation_euler = (-.42, .90, 0), (0, 0, .12)
        zi(T, t, z, None, None, 1, yaw=.25 * math.sin(2 * lt), pitch=-.03, brows=.5, lids=.5, blink=lt - .8)
        bu(T, t, lt, b, .44, .80, -.10 + .4 * math.sin(2.2 * lt), z=0, look=(.8 * math.sin(2.2 * lt), .1), wide=1, brow=-.7, tilt=.08 * math.sin(3 * lt), arms=(1.4, 1.4), blink=lt - 1.0)
        cam((lerp(.45, -.20, u), lerp(-1.85, -1.65, u), lerp(1.45, 1.35, u)), (0, 1.6, lerp(1.10, 1.18, u)), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_run(S, T):
    """Do not look behind you. Run! They race towards us, the floor tears off right behind their heels; the black round thing fills the picture; Burghi looks round all the same."""
    O.space()
    st = O.stars(900, 213)
    HO = O.Hole((0, 9.5, 1.7), 1.7, .16, n=20000)
    HO.R *= .42
    K.light("POINT", (0, 5.0, 2.6), 260, (1, .58, .2), .6)
    TI = tiles((9, 34), -9.0)
    z, b = O.ziad(), O.burghi()
    KL = K.light("AREA", (-1.6, -3, 2.6), 90, (1, .84, .58), 1.2, (0, 0, 1))
    KL.visible_glossy = False

    def anim(t, lt, u):
        st(t)
        HO.set(t)
        Y = lerp(1.2, -5.2, u)
        HO.E.location = (0, Y + 6.0 - 2.0 * u, 1.55)
        TI(Y + .55, tuple(HO.E.location), t)
        r = 11 * lt
        z.location, z.rotation_euler = (-.45, Y, .09 * abs(math.sin(r))), (.12, 0, .09 * math.sin(r))
        zi(T, t, z, (.26, -.30 * math.sin(r) - .05, 1.10 + .10 * math.sin(r), 0, .8), (-.26, .30 * math.sin(r) - .05, 1.10 - .10 * math.sin(r), 0, .8), 1, yaw=.0, pitch=-.05, lean=.12, brows=-.2, lids=.4, blink=lt - .8)
        k = ease(seg(u, .55, .68)) - ease(seg(u, .88, .96))
        bu(T, t, lt, b, .42, Y - .10, 0, z=.03 * abs(math.sin(14 * lt)), look=(.9 * k, 0), wide=1, brow=-1, tilt=.06 * math.sin(r), yaw=1.2 * k, arms=(2.5 + .4 * math.sin(16 * lt), 2.5 - .4 * math.sin(16 * lt)), blink=9)
        KL.location = (-1.6, Y - 3, 2.6)
        cam((lerp(.30, -.20, u), Y - 1.62, lerp(1.12, 1.26, u) + .02 * abs(math.sin(r))), (0, Y + .4, 1.30), 19, roll=lerp(-.08, .10, u) + .012 * math.sin(30 * lt))
        return {}
    return anim


def s_sock(S, T):
    """My sock! My sock has come back! The black thing hiccups; a long saffron noodle shoots out, becomes a sock again in the air and lands on his head; he strokes it, blissful, while the last tile sails away under him."""
    O.space()
    st = O.stars(900, 214)
    HO = O.Hole((.95, 4.2, 1.75), .62, .2)
    K.light("POINT", (.6, 2.6, 2.2), 70, (1, .58, .2), .4)
    b = O.burghi()
    SK = O.Sock(None, 1.05)
    TL = K.prim("cube", "tl", O.WOOD(0), None, loc=(-.05, .5, -.03), scale=(.42, .40, .03), size=2, bevel=.008)
    O.key(1., (0, .5, 1.1))

    def anim(t, lt, u):
        st(t)
        hc = math.exp(-((u - .10) / .04) ** 2)
        HO.set(t, 1 + 1.2 * hc)
        HO.E.scale = (.62 * (1 + .12 * hc), .62, .62 * (1 - .10 * hc))
        k = seg(u, .10, .34)
        g_ = ease(seg(u, .34, .42))
        bu(T, t, lt, b, -.05, .5, .08, z=.03 * math.sin(3 * lt), look=(lerp(.5, 0, g_), lerp(.4, .9, g_)), wide=lerp(1, .3, g_), brow=1, tilt=.12 * math.sin(3 * lt) * g_, arms=(1.4 + 1.1 * g_, 1.4 + 1.1 * g_ + .1 * math.sin(8 * lt)), blink=.09 if u > .72 else 9)
        TL.location.z, TL.rotation_euler = -.03 + .03 * math.sin(3 * lt), (.05 * math.sin(2 * lt), .06 * math.sin(2.3 * lt), .1 * lt)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world @ Vector((-.02, -.02, .50))
        A_ = Vector((.95, 3.6, 1.75))
        n = SK.n
        if k < 1:
            P, w_ = [], []
            for j in range(n):
                f = max(0, min(1, 1.25 * k - .25 * j / (n - 1)))
                p = A_.lerp(H + Vector((0, 0, .10)), f)
                p.z += .75 * math.sin(PI * f)
                p.y += .012 * (n - j) * (1 - f) * .2
                P.append(tuple(p + Vector((0, 0, .0005 * j))))
                w_.append(lerp(.25, .95, f))
            SK.line(P, w_)
        else:
            P = []
            for j in range(n):
                f = j / (n - 1)
                x = lerp(-.30, .34, f)
                P.append((H.x + x, H.y - .02, H.z + .05 - 1.15 * x * x - .10 * max(0, abs(x) - .2) + .008 * math.sin(6 * lt + 9 * f)))
            SK.line(P)
        SK.o.hide_render = k <= 0
        cam((lerp(-.45, .15, u), lerp(-1.65, -1.25, u), lerp(1.15, 1.22, u)), (lerp(.12, .0, u), .6, 1.22), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim
