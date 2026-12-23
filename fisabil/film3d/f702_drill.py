"""FILM 7, scene 2: the summer of 1964, a drill that would not come out, and a paper with a stamp.

Lines: 0 Z the summer of 1964. a mountain, in America | 1 B and what was he doing there? | 2 Z he was studying old ice. and trees keep history | 3 B so he asked the tree politely? | 4 Z no, with a drill! and they say: the drill got stuck in it | 5 B because it does not like needles! |
6 Z so he asked for permission to cut it. and he got it! | 7 B who agrees to such a thing?! | 8 Z then he sat in the hotel room, counting the rings. seven days! | 9 B and how many did he find? | 10 Z four thousand, eight hundred and sixty-two! | 11 B it was enough to say: old.
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_permit",)
SOURCES = [(0, 0, "U.S. National Park Service"), (2, 2, "U.S. National Park Service"), (4, 4, "Smithsonian Magazine"), (6, 6, "U.S. National Park Service"), (8, 8, "Smithsonian Magazine"), (10, 10, "U.S. National Park Service")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_summer)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_ice)), dict(t0=w(3) - .3, f=live(s_polite)), dict(t0=w(4) - .3, f=live(s_drill)), dict(t0=w(5) - .3, f=live(s_needle)),
            dict(t0=w(6) - .3, f=live(s_permit)), dict(t0=w(7) - .3, f=live(s_agree)), dict(t0=w(8) - .3, f=live(s_hotel)), dict(t0=w(9) - .3, f=live(s_bed)), dict(t0=w(10) - .3, f=live(s_number)), dict(t0=w(11) - .3, f=live(s_old))]


def alp(seed=1., flat=5.):
    """High summer: turquoise sky, white limestone, small flowers that hold on tight."""
    K.world((.30, .62, .86), .85)
    K.light("SUN", (-5, -5, 8), 3.4, (1, .90, .70), .03, (0, 0, 0))
    K.light("AREA", (3.4, -3.6, 2.4), 60, (.55, .80, 1), 1.8, (0, 0, 1))
    h = O.ground(seed, flat, col=(.46, .40, .26), col2=(.24, .34, .10), amp=1.2)
    O.peaks(int(seed * 3) + 1, 30, (.34, .40, .52), (1, 1, 1), 8, 11)
    q = random.Random(int(seed * 9))
    st = K.pbr("lst", (.74, .68, .58), .9, bump=.9, bscale=5, col2=(.58, .50, .42), cscale=2)
    for i in range(34):
        a, r = q.uniform(0, 6.3), q.uniform(2.4, 13)
        x, y = r * math.cos(a), r * math.sin(a)
        if y < -1.2 and abs(x) < 3:
            continue
        o = K.prim("ico_sphere", "rk", st, None, loc=(x, y, h(x, y)), scale=(1, .8, .62), subdivisions=4, radius=q.uniform(.10, .42))
        for v in o.data.vertices:
            v.co *= 1 + .28 * K.fbm(v.co.x * 4 + i, v.co.y * 4, v.co.z * 4, 3)
    ps = [K.pbr("alf%d" % i, c, .6) for i, c in enumerate(((.95, .18, .38), (1, .80, .10), (.42, .22, .85), (1, 1, .95)))]
    for i in range(110):
        x, y = q.uniform(-7, 7), q.uniform(-2.6, 9)
        if abs(x) < 1.1 and y < .9:
            continue
        K.prim("ico_sphere", "fw", ps[i % 4], None, loc=(x, y, h(x, y) + .06), scale=(1, 1, .6), subdivisions=2, radius=.040)
    return h


def clouds(n=6, seed=2, y=26):
    q = random.Random(seed)
    m = K.pbr("cld", (1, 1, 1), 1., sss=.5, emit=(.8, .9, 1), es=.25)
    E = K.empty("cl", (0, 0, 0))
    for i in range(n):
        x, z = -18 + 36 * i / (n - 1) + q.uniform(-2, 2), q.uniform(10, 14)
        for k in range(6):
            K.prim("ico_sphere", "cb", m, E, loc=(x + .95 * (k - 2.5), y + q.uniform(-.5, .5), z + .5 * math.sin(k * 1.2)), scale=(1, .8, .72), subdivisions=3, radius=q.uniform(.8, 1.25))
    return E


def drill(par=None):
    """An increment borer: a hollow bit along -y and a T handle. Returns (E, turning part)."""
    E = K.empty("drl", (0, 0, 0), par)
    R = K.empty("drr", (0, 0, 0), E)
    bl, st = K.pbr("dbl", (.02, .22, .62), .35, coat=.6), K.pbr("rls", (.55, .56, .60), .25, 1.)
    K.prim("cylinder", "d", st, R, loc=(0, -.36, 0), rot=(PI / 2, 0, 0), radius=.026, depth=.72, vertices=24)
    K.tube("d", [(.030 * math.cos(i * .9), -.50 - .0045 * i, .030 * math.sin(i * .9)) for i in range(50)], .008, st, R)
    K.prim("cylinder", "d", bl, R, loc=(0, 0, 0), radius=.030, depth=.62, vertices=24, bevel=.01)
    for s in (-1, 1):
        K.prim("uv_sphere", "d", K.pbr("dor", (1, .40, .04), .5), R, loc=(0, 0, .31 * s), scale=(.042, .042, .05))
    return E, R


def s_summer(S, T):
    """A postcard that moves: peaks, wild flowers, one tree older than the postcard, one small climber."""
    h = alp(1.)
    cl = clouds()
    O.bristle((1.35, 1.2, h(1.35, 1.2) - .05), 1.15, 2, .5)
    F = O.person("student", (-3, 0, 0), .6)
    z = O.ziad((-1.15, -1.6, 0), -.3)

    def anim(t, lt, u):
        cl.location.x = .35 * lt
        x = lerp(-1.0, .15, u)
        F.R.location = (x, .55, h(x, .55) + .03 * abs(math.sin(lt * 6)))
        F.R.rotation_euler.z = 1.15
        s = math.sin(lt * 6)
        F.pose(t, look=(.3, .8), wide=.5, brow=.5, nod=-.12, lean=.12, a=(.34, -.20 + .14 * s, .62), b=(-.34, -.20 - .14 * s, .62), blink=lt - 1.3)
        k = ease(seg(lt, .8, 1.3))
        hands(z, HANG, ((lerp(.36, .50, k), -.36, lerp(1.05, 1.42, k), .1, .8), (-.40, -.32, 1.1, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .35, k), blink=lt - 1.9)
        S3.wear(z)
        q = ease(u)
        cam((lerp(3.2, -.6, q), lerp(-4.2, -6.2, q), lerp(.6, 2.1, q)), (lerp(.6, .05, q), .4, lerp(1.5, 1.45, q)), lerp(24, 27, q), roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_what(S, T):
    """A rock with a hat and two binoculars."""
    h = alp(2.)
    b = O.burghi()
    st = K.pbr("lst", (.74, .68, .58), .9, bump=.9, bscale=5, col2=(.58, .50, .42), cscale=2)
    o = K.prim("ico_sphere", "big", st, None, loc=(0, -.35, .12), scale=(1.25, .55, .72), subdivisions=5)
    for v in o.data.vertices:
        v.co *= 1 + .16 * K.fbm(v.co.x * 2.2, v.co.y * 2.2, v.co.z * 2.2 + 5, 4)
    bk, go = K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("gol", (1, .66, .22), .22, 1.)
    E = K.empty("bin", (0, 0, 0))
    for s in (-1, 1):
        q = K.empty("bq", (.10 * s, 0, 0), E)
        q.rotation_euler.x = PI / 2
        V.lathe("b", [(.055, -.02), (.055, .10), (.080, .14), (.085, .24), (.07, .24), (0, .235)], bk, q, n=36)
        K.prim("cylinder", "b", K.pbr("lns2", (.35, .60, 1), .02, coat=1., emit=(.3, .6, 1), es=.35), q, loc=(0, 0, .243), radius=.068, depth=.006, vertices=36)
        K.prim("torus", "b", go, q, loc=(0, 0, .24), major_radius=.077, minor_radius=.008, major_segments=36)
    # a marmot who does not like the competition
    fu, wh = K.pbr("mrm", (.42, .22, .09), .95, bump=.9, bscale=30), K.pbr("cre", (.92, .80, .62), .9)
    M = K.empty("mar", (1.15, -.15, 0))
    K.prim("ico_sphere", "m", fu, M, loc=(0, 0, .24), scale=(.17, .15, .25), subdivisions=5)
    K.prim("ico_sphere", "m", wh, M, loc=(0, -.05, .22), scale=(.12, .12, .19), subdivisions=5)
    MH = K.empty("mh", (0, -.02, .50), M)
    K.prim("ico_sphere", "m", fu, MH, scale=(.13, .13, .12), subdivisions=5)
    K.prim("ico_sphere", "m", wh, MH, loc=(0, -.10, -.03), scale=(.065, .055, .045), subdivisions=4)
    K.prim("uv_sphere", "m", bk, MH, loc=(0, -.155, -.01), scale=(.022, .015, .016))
    K.prim("cube", "m", K.pbr("tth", (.95, .93, .85), .4), MH, loc=(0, -.145, -.07), scale=(.018, .006, .025), size=2)
    for s in (-1, 1):
        K.prim("uv_sphere", "m", fu, MH, loc=(.10 * s, .02, .09), scale=(.035, .02, .035))
    ey = Z5.eyes(MH, .036, .055, -.10, .035)

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .35))
        place(b, -.10, .28, lerp(-.75, -.22, k), .15 * math.sin(lt * 1.6))
        C.act(t, T.amp(t, "B"), look=(.2, 0), wide=.4, brow=.6, tilt=.12 * math.sin(lt * 1.9), nod=.05, arms=(1.9, 1.9), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        r = ease(seg(lt, .9, 1.15))
        E.matrix_world = H.copy()
        E.location = H @ Vector((0, -.27, lerp(.05, .235, r)))
        MH.rotation_euler = (0, .08 * math.sin(lt * 5), lerp(-.2, -1.0, ease(seg(lt, .8, 1.0))))
        Z5.look(ey, -.7, .2, .036, lt - 1.4, .4)
        M.location.z = .04 * abs(math.sin(lt * 4))
        cam((lerp(-1.4, .7, ease(u)), lerp(-3.1, -2.9, u), lerp(.8, 1.2, u)), (.20, 0, lerp(.80, .86, u)), 27, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_ice(S, T):
    """Two archives side by side: ice in blue layers, wood in gold ones."""
    K.world((.10, .30, .42), .9)
    K.light("AREA", (-3.2, -3.4, 3.4), 170, (1, .84, .62), 1.4, (0, 0, 1.2))
    K.light("AREA", (3.6, -1.6, 2.6), 90, (.35, .80, 1), 1.4, (0, 0, 1.2))
    K.light("AREA", (-1.6, 2.6, 3.2), 260, (.40, .85, 1), 1.4, (-1, 1, 1.2))
    O.ground(3., 30., col=(.52, .60, .66), col2=(.72, .80, .86))
    q = random.Random(5)
    for k in range(13):                                                                  # the ice: every layer a winter
        c = lerp((.05, .34, .60), (.72, .93, 1), (k * .37) % 1)
        o = K.prim("cube", "ice", K.pbr("icl%d" % k, c, .10, coat=1., sss=.4), None, loc=(-1.45 + q.uniform(-.05, .05), .95, .10 + .215 * k), scale=(1.15 + q.uniform(-.06, .06), .55, .104), bevel=.035, size=2)
        o.rotation_euler.z = q.uniform(-.03, .03)
    bm = K.pbr("bbl", (.9, 1, 1), .02, coat=1., alpha=.4)
    for i in range(40):
        K.prim("ico_sphere", "bb", bm, None, loc=(-1.45 + q.uniform(-1, 1), .38, q.uniform(.2, 2.6)), subdivisions=2, radius=q.uniform(.012, .035))
    E, m = O.slab(None, 1.28, .30, 24, 8., (1.45, .95, 1.36), (PI / 2, 0, 0), wob=.05)
    F = O.person("student", (-.35, -.35, 0), .55)
    G = O.glass(None, .12)
    z = O.ziad((.78, -.80, 0), -.05)

    def anim(t, lt, u):
        E.rotation_euler = (PI / 2, .25 * lt, 0)
        k = ease(seg(u, .45, .65))
        F.R.rotation_euler.z = lerp(PI - .75, PI - 2.4 + PI * .25, k) if False else lerp(-2.3, -3.9, k)
        F.pose(t, look=(0, .3), wide=.4, brow=.3, nod=-.05, a=(.12, -.44, .98 + .10 * math.sin(lt * 1.6)), b=(-.30, -.22, .62), blink=lt - 1.1)
        bpy.context.view_layer.update()
        p = F.A[0][2].matrix_world.translation if F.A[0][0] > 0 else F.A[1][2].matrix_world.translation
        G.location = p + Vector((0, 0, .22))
        G.rotation_euler = (0, 0, F.R.rotation_euler.z)
        hands(z, HANG, ((lerp(.34, .50, k), -.32, lerp(1.10, 1.48, k), .1, .8), (lerp(-.48, -.36, k), -.32, lerp(1.45, 1.05, k), .1, .7)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.5, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .30, k), blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(-1.7, 1.2, ease(u)), lerp(-4.0, -4.6, u), lerp(.9, 1.6, u)), (lerp(-.7, .25, ease(u)), .3, 1.32), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_polite(S, T):
    """Tea for two. One of the two is a tree."""
    h = alp(4.)
    O.bristle((.95, .55, 0), 1.0, 2, .5)
    b = O.burghi()
    wd, ch = K.pbr("tbl", (.80, .24, .08), .5, coat=.3), K.pbr("chn", (.95, .93, .88), .15, coat=1.)
    K.prim("cylinder", "tb", wd, None, loc=(0, -.15, .52), radius=.36, depth=.04, vertices=60, bevel=.012)
    K.prim("cylinder", "tb", wd, None, loc=(0, -.15, .26), radius=.03, depth=.52, vertices=20)
    te, go = K.pbr("tea", (.55, .16, .02), .05, coat=1.), K.pbr("gol", (1, .66, .22), .22, 1.)
    for x in (-.17, .19):
        V.lathe("cu", [(.03, 0), (.055, .02), (.075, .08), (.068, .08), (.05, .03), (0, .025)], ch, None, n=40).location = (x, -.18, .545)
        V.lathe("cu", [(0, .002), (.10, .006), (.115, .018), (.10, .010), (0, .008)], ch, None, n=40).location = (x, -.18, .54)
        K.prim("cylinder", "cu", te, None, loc=(x, -.18, .605), radius=.064, depth=.004, vertices=30)
        K.prim("torus", "cu", go, None, loc=(x, -.18, .624), major_radius=.072, minor_radius=.004, major_segments=30)
    P = K.empty("pot", (0, 0, 0))
    V.lathe("po", [(0, 0), (.09, .005), (.135, .08), (.12, .17), (.06, .21), (0, .215)], ch, P, n=50)
    K.prim("uv_sphere", "po", go, P, loc=(0, 0, .235), scale=(.025, .025, .025))
    K.tube("po", [(.11, 0, .07), (.20, 0, .10), (.23, 0, .20)], .024, ch, P, [1.2, .9, .7])
    K.tube("po", [(-.11, 0, .16), (-.20, 0, .15), (-.19, 0, .06), (-.12, 0, .05)], .014, go, P)
    ST = K.tube("st", [(0, 0, 0), (0, 0, -.05), (0, 0, -.1)], .010, te)
    SM = [K.prim("ico_sphere", "sm", K.pbr("smk", (1, 1, 1), 1., alpha=.22), None, subdivisions=3, radius=.03) for _ in range(12)]

    def anim(t, lt, u):
        place(b, -.72, .02, 0, .70)
        k = ease(seg(lt, .2, .6))
        C.act(t, T.amp(t, "B"), look=(.6, .35), wide=.2, brow=.7, tilt=.10 + .05 * math.sin(lt * 2), nod=.10 * math.sin(lt * 2.4), arms=(1.15, lerp(1.2, 1.75, k)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = max((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        P.location, P.rotation_euler = p + Vector((.20, -.05, -.04)), (0, .55 * k, 0)
        bpy.context.view_layer.update()
        a = P.matrix_world @ Vector((.24, 0, .21))
        B_ = ST.data.splines[0].bezier_points
        for i, q in enumerate((a, a.lerp(Vector((-.17, -.18, .62)), .5) + Vector((.03, 0, .04)), Vector((-.17, -.18, .61)))):
            B_[i].co = q
        ST.hide_render = k < .9
        for i, o in enumerate(SM):
            q = (lt * .5 + i / 12) % 1
            o.location, o.scale = ((-.17, .19)[i % 2] + .04 * math.sin(q * 7 + i), -.18, .64 + .40 * q), (.4 + 1.3 * q,) * 3
            o.hide_render = q > .85
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.2, -3.7, u), lerp(1.7, 1.2, u)), (.12, .1, lerp(.95, 1.10, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_drill(S, T):
    """He turns, he turns, it stops. Then both feet on the trunk, and pull."""
    h = alp(5.)
    TR = O.bristle((-1.0, .2, 0), 1.35, 1, 2.2)
    F = O.person("student", (.35, .05, 0), -PI / 2)
    E, R = drill()
    E.rotation_euler = (0, 0, -PI / 2)
    c = K.pbr("chp", (.92, .62, .30), .8)
    q = random.Random(2)
    CH = [(K.prim("cube", "ch", c, None, scale=(.016, .010, .003), size=2), [q.random() for _ in range(4)]) for _ in range(26)]
    dr = K.pbr("ter", (.45, .85, 1), .05, coat=1., emit=(.3, .75, 1), es=.35)
    SW = [K.prim("ico_sphere", "sw", dr, None, scale=(1, 1, 1.4), subdivisions=2, radius=.020) for _ in range(6)]
    z = O.ziad((2.05, -.25, 0), -.65)
    p = max(1.2, T.w(4, 2) - T.w(4) + .3)

    def anim(t, lt, u):
        s = lt < p
        k = ease(seg(lt, p + .1, p + .45))
        a = lt * 5.5 if s else p * 5.5 + .05 * math.sin(lt * 50)
        x = lerp(.02, -.18, min(1, lt / p))
        E.location = (x, .05, 1.00)
        R.rotation_euler = (0, a, 0)
        pull = .05 * math.sin(lt * 9)
        F.R.location = (lerp(.42, .62, k) + pull * k, .05, lerp(0, .52, k))
        F.R.rotation_euler = (0, 0, -PI / 2)
        bpy.context.view_layer.update()
        M = F.B.matrix_world.inverted()
        g = Vector((0, 0, .27))
        g2 = Vector((0, .27 * math.sin(a), .27 * math.cos(a)))
        A_, B_ = E.location + g2, E.location - g2
        F.pose(t, look=(0, .1), wide=.3 if s else 1, brow=.4 if s else -1, nod=.05, lean=lerp(0, -1.0, k), talk=0 if s else .9, a=M @ A_, b=M @ B_, blink=9 if s else .06)
        bpy.context.view_layer.update()
        M = F.B.matrix_world.inverted()
        F.pose(t, look=(0, .1), wide=.3 if s else 1, brow=.4 if s else -1, nod=.05 + .5 * k, lean=lerp(0, -1.0, k), talk=0 if s else .9, a=M @ A_, b=M @ B_, blink=9 if s else .06)
        for o, r in CH:
            v = (lt * 1.3 + r[0]) % 1
            o.location = (-.42 + .5 * v * (r[1] + .2), .05 + .5 * (r[2] - .5) * v, 1.0 + .5 * v * r[3] - 1.4 * v * v)
            o.rotation_euler = (lt * 9 * r[1], lt * 7 * r[2], 0)
            o.hide_render = not s or o.location.z < .02
        for i, o in enumerate(SW):
            v = (lt * 1.6 + i / 6) % 1
            o.location = F.R.location + Vector((.25 + .4 * v * math.cos(i * 2.1), -.1 + .3 * math.sin(i * 2.1) * v, 1.25 + .5 * v - .9 * v * v))
            o.hide_render = s
        hands(z, HANG, ((.34, -.32, 1.1, .2, .5), (-.42, -.36, 1.32, .0, .8)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.6 if s else .2, lids=.1, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.02, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(1.7, -.2, ease(u)), lerp(-3.4, -4.1, u), lerp(1.3, 1.1, u)), (lerp(.0, .25, u), 0, lerp(1.10, 1.08, u)), 26, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_needle(S, T):
    """He understands her completely. A plaster, and a small one for himself."""
    h = alp(6.)
    O.bristle((.55, .35, 0), 1.35, 1, .8)
    b = O.burghi()
    pl, pw = K.pbr("pls", (1, .52, .34), .7, bump=.2, bscale=60), K.pbr("plw", (1, .90, .82), .8)

    def plaster(par, s):
        E = K.empty("pla", (0, 0, 0), par)
        E.scale = (s,) * 3
        for a in (.7, -.7):
            K.prim("cube", "p", pl, E, rot=(0, a, 0), scale=(.26, .014, .075), bevel=.014, size=2)
        K.prim("cube", "p", pw, E, loc=(0, -.010, 0), rot=(0, .7, 0), scale=(.085, .014, .062), bevel=.01, size=2)
        return E
    A = plaster(None, 1.)
    B_ = plaster(bpy.data.objects["b_body"], .36)
    B_.location = (.12, -.27, .16)
    B_.rotation_euler = (0, 0, .4)
    hm = K.pbr("hrt", (.95, .10, .12), .4, coat=.4)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .4))
        place(b, -.62, -.35, 0, lerp(.9, .35, ease(seg(lt, .8, 1.1))))
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.5, brow=-.8, tilt=-.14, nod=.03, arms=(.9, lerp(2.0, 1.55, k)), blink=lt - 1.1)
        A.location = (lerp(.0, .34, k), lerp(-.55, -.13, k), lerp(1.35, 1.12, k))
        A.rotation_euler = (0, .12 * math.sin(PI * seg(lt, .4, .7)), .1)
        A.scale = (1 + .15 * math.sin(PI * seg(lt, .4, .6)),) * 3
        cam((lerp(1.0, -.5, ease(u)), lerp(-2.6, -2.9, u), lerp(1.4, 1.15, u)), (-.10, 0, 1.04), 28, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_permit(S, T):
    """A paper, a small drawing, and a stamp as big as a house."""
    K.world((.10, .17, .17), 1.)
    O.lights(1.2, (0, 0, .4))
    K.prim("cube", "tp", K.pbr("dkt", (.11, .24, .20), .6, coat=.2, bump=.15, bscale=30), None, loc=(0, 0, -.06), scale=(9, 7, .06), size=2)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.12, bscale=20)
    ink = K.pbr("ink7", (.010, .022, .030), .7)
    K.prim("cube", "pp", pp, None, loc=(0, .1, .006), rot=(0, 0, .05), scale=(1.25, 1.6, .004), size=2)
    for i in range(6):                                                                   # lines that mean words
        K.prim("cube", "ln", K.pbr("lnn", (.46, .42, .34), .9), None, loc=(-.10 + .05 * (i % 2), 1.34 - .13 * i + .0, .013), rot=(0, 0, .05), scale=(.82 - .10 * (i % 3), .018, .002), size=2)
    J = K.empty("dw", (-.45, -.15, .014))
    J.rotation_euler.z = .05
    K.tube("d", [(-.10, -.42, 0), (-.02, 0, 0), (-.10, .3, 0)], .05, ink, J, [1.4, .9, .7])                 # a tree, drawn by somebody in a hurry
    for a, b in ((.32, .44), (-.42, .40), (.05, .60), (-.18, .56), (.18, .52)):
        K.tube("d", [(-.05, .15, 0), (a * .6, .25, 0), (a, b, 0)], .028, ink, J)
        K.prim("cylinder", "d", ink, J, loc=(a, b, 0), radius=.13, depth=.012, vertices=26)
    K.tube("d", [(.62, -.44, 0), (.30, -.12, 0)], .026, ink, J)
    K.mesh("d", [(.36, -.02, .01), (.14, -.16, .01), (.10, -.06, .01), (.26, .10, .01)], [(0, 1, 2, 3)], ink, J, smooth=False)
    SM = K.empty("smp", (.52, -.72, .016))
    gm = K.pbr("grn", (.02, .52, .22), .6)
    K.prim("torus", "s", gm, SM, scale=(1, 1, .1), major_radius=.40, minor_radius=.035, major_segments=70)
    K.tube("s", [(-.20, .0, 0), (-.05, -.17, 0), (.22, .17, 0)], .045, gm, SM).scale.z = .1
    ST = K.empty("stm", (.52, -.72, 3))
    V.lathe("t", [(0, 0), (.47, 0), (.47, .10), (.40, .16), (.16, .24), (.12, .55), (.20, .80), (.24, 1.0), (.18, 1.18), (0, 1.24)], K.pbr("stw", (.62, .10, .05), .3, coat=.8), ST, n=70)
    K.prim("torus", "t", K.pbr("gol", (1, .66, .22), .22, 1.), ST, loc=(0, 0, .13), major_radius=.44, minor_radius=.025, major_segments=70)
    b = O.burghi()
    b.scale = (.62,) * 3
    c = max(.7, T.w(6, 3) - T.w(6) + .3)
    du = [K.prim("ico_sphere", "du", K.pbr("dus", (.95, .88, .75), 1., alpha=.35), None, subdivisions=3, radius=.09) for _ in range(16)]

    def anim(t, lt, u):
        d = lt - c
        zz = 3.2 * (1 - min(1, max(0, lt - c + .28) / .28) ** 2) if d < 0 else 0
        if d > .45:
            zz = 2.6 * ease(seg(d, .45, .95))
        ST.location.z = .02 + zz
        ST.rotation_euler = (0, .10 * math.sin(lt * 2) * min(1, zz), 0)
        SM.hide_render = d < 0
        for o in SM.children:
            o.hide_render = d < 0
        for i, o in enumerate(du):
            q = seg(d, 0, .7)
            a = 2 * PI * i / 16
            o.location = (.52 + (.5 + .7 * ease(q)) * math.cos(a), -.72 + (.5 + .7 * ease(q)) * math.sin(a), .06 + .15 * q)
            o.scale = (.4 + 1.6 * q,) * 3
            o.hide_render = d < 0 or q >= 1
        j = max(0, d)
        hop = .55 * max(0, math.sin(PI * min(1, j / .5))) if d > 0 else 0
        place(b, -.95, -1.15, .012 + hop, lerp(-.2, .55, ease(seg(lt, .2, .5))))
        C.act(t, 0, look=(.7, lerp(-.3, .6, ease(seg(lt, c - .5, c - .2))) if d < 0 else -.3), wide=.4 + .6 * (d > -.3), brow=-.7, nod=0, arms=(.8 + 1.4 * min(1, hop * 3),) * 2, blink=lt - .4)
        sh = .05 * math.exp(-6 * j) * math.sin(j * 60) if d > 0 else 0
        cam((lerp(-2.2, .4, ease(u)), lerp(-3.5, -4.0, u), lerp(1.5, 2.9, u) + sh), (lerp(-.35, .0, u), lerp(-.5, -.25, u), lerp(.45, .10, u)), 27, roll=lerp(-.09, .05, u) + sh)
        return {}
    return anim


def s_agree(S, T):
    """The stamp got him too."""
    K.world((.40, .10, .07), .8)
    K.light("AREA", (-3.0, -3.2, 2.8), 150, (1, .72, .45), 1.2, (0, 0, 1.1))
    K.light("AREA", (3.2, -1.8, 2.0), 80, (.30, .85, .90), 1.2, (0, 0, 1.1))
    K.light("AREA", (0, 3, 3), 170, (1, .35, .15), 1.2, (0, 0, 1.2))
    K.prim("cylinder", "fl", K.pbr("rfl", (.36, .06, .04), .35, coat=.4), None, loc=(0, 0, -.02), radius=30, depth=.04, vertices=90)
    q = random.Random(4)
    b = O.burghi()
    bpy.data.objects["stk"].location.z += .02
    B0 = bpy.data.objects["b_body"]
    SM = K.empty("smb", (0, -.292, .06), B0)
    SM.rotation_euler = (PI / 2, 0, .0)
    SM.scale = (.42,) * 3
    gm = K.pbr("grn", (.02, .52, .22), .6)
    K.prim("torus", "s", gm, SM, scale=(1, 1, .3), major_radius=.40, minor_radius=.045, major_segments=60)
    K.tube("s", [(-.20, .0, 0), (-.05, -.17, 0), (.22, .17, 0)], .055, gm, SM)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2)
    PG = [(K.prim("cube", "pg", pp, None, scale=(.13, .17, .002), size=2), [q.random() for _ in range(5)]) for _ in range(38)]

    def anim(t, lt, u):
        for o, r in PG:                                                                  # a whirl of permits
            a = 2 * PI * r[0] + lt * (1.4 + r[1])
            R = 1.1 + 1.6 * r[2]
            o.location = (R * math.cos(a), .5 + R * math.sin(a) * .9, .2 + 2.5 * r[3] + .15 * math.sin(lt * 3 + r[4] * 9))
            o.rotation_euler = (lt * 2 * r[1] + 6 * r[4], lt * 3 * r[2], a)
            o.hide_render = o.location.y < -1.1
        place(b, 0, 0, .06 * abs(math.sin(lt * 9)), .18 * math.sin(lt * 5))
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=1, brow=.9, tilt=.07 * math.sin(lt * 17), nod=-.05, arms=(2.2 + .5 * math.sin(lt * 9), 2.2 - .5 * math.sin(lt * 9)), blink=9)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.3, -2.3, ease(u)), lerp(.7, 1.2, u)), (0, 0, lerp(1.02, 1.12, u)), 27, roll=lerp(-.12, .10, u))
        return {}
    return anim


def room():
    """A hotel room of the sixties: orange wallpaper, one window, one lamp."""
    K.world((.05, .04, .06), 1.)
    wp = K.pbr("wlp", (.60, .20, .05), .8, bump=.1, bscale=30)
    K.prim("cube", "wl", wp, None, loc=(0, 2.0, 1.6), scale=(4.5, .05, 1.8), size=2)
    dt, d2 = K.pbr("wld", (.92, .52, .12), .7), K.pbr("wl2", (.10, .30, .30), .7)
    for i in range(15):
        for k in range(6):
            x, zz = -4.2 + .6 * i + .3 * (k % 2), .75 + .48 * k
            if abs(x + 1.75) < 1.0 and .8 < zz < 2.7:
                continue
            K.prim("cylinder", "w", dt, None, loc=(x, 1.945, zz), rot=(PI / 2, 0, 0), radius=.15, depth=.01, vertices=30)
            K.prim("cylinder", "w", d2, None, loc=(x, 1.938, zz), rot=(PI / 2, 0, 0), radius=.075, depth=.01, vertices=30)
    K.prim("cube", "sk", K.pbr("skt", (.20, .09, .04), .5, coat=.3), None, loc=(0, 1.93, .30), scale=(4.5, .03, .30), size=2)
    K.prim("cube", "fl", K.pbr("flg", (.10, .26, .25), .95, bump=.5, bscale=50), None, loc=(0, 0, -.05), scale=(5, 4, .05), size=2)


def s_hotel(S, T):
    """Seven nights in one shot: the moon and the sun take turns in the window, the coffee cups build a tower."""
    room()
    fr = K.pbr("skt", (.20, .09, .04), .5, coat=.3)
    SK = K.pbr("skw", (.02, .05, .12), .8, emit=(.05, .14, .35), es=1.)
    K.prim("cube", "wn", SK, None, loc=(-1.75, 1.93, 1.75), scale=(.72, .01, .78), size=2)
    SU = K.prim("cylinder", "wn", K.pbr("sbm", (1, .62, .22), .5, emit=(1, .55, .15), es=4.), None, rot=(PI / 2, 0, 0), radius=.14, depth=.01, vertices=40)
    MO = K.prim("cylinder", "wn", K.pbr("moo", (.75, .92, 1), .6, emit=(.6, .88, 1), es=2.), None, rot=(PI / 2, 0, 0), radius=.12, depth=.01, vertices=40)
    for x, zz, a, c in ((-1.75, 1.75, .02, .80), (-2.49, 1.75, .04, .84), (-1.01, 1.75, .04, .84), (-1.75, 2.56, .78, .04), (-1.75, .94, .82, .05), (-1.75, 1.75, .74, .02)):
        K.prim("cube", "wf", fr, None, loc=(x, 1.89, zz), scale=(a, .04, c), size=2, bevel=.01)
    D = V.desk((0, .35, 0))
    F = O.person("student", (0, .92, .08), 0)
    SL, m = O.slab(None, .30, .05, 26, 8., (0, .14, .735), (0, 0, 0), wob=.03)
    G = O.glass(None, .10)
    lp = K.pbr("lsh", (1, .75, .4), .8, emit=(1, .5, .18), es=1.2)
    V.lathe("la", [(.15, 0), (.07, .15), (.05, .15)], lp, None, n=40).location = (.46, .50, 1.05)
    K.tube("la", [(.46, .52, .73), (.46, .54, .95), (.46, .50, 1.16)], .014, K.pbr("gol", (1, .66, .22), .22, 1.))
    LP = K.light("POINT", (.42, .32, 1.04), 26, (1, .62, .30), .08)
    WL = K.light("AREA", (-1.75, 1.7, 1.75), 60, (1, .8, .5), 1.2, (0, 0, .8))
    K.light("AREA", (-1.6, -3.0, 2.4), 46, (1, .70, .46), 1.2, (0, .4, .9))
    ch = K.pbr("chn", (.95, .93, .88), .15, coat=1.)
    CU = []
    q = random.Random(6)
    for i in range(14):
        x = (-.47, .60)[i % 2] - (.04 if i % 2 else 0)
        o = V.lathe("cu", [(.028, 0), (.05, .02), (.062, .085), (.056, .085), (.04, .02), (0, .02)], ch, None, n=30)
        o.location = (x + q.uniform(-.014, .014), .28 + q.uniform(-.014, .014), .73 + .068 * (i // 2))
        CU.append(o)
    d = T.we(8) - T.w(8) + .5

    def anim(t, lt, u):
        k = 7 * min(1, lt / d)
        p = k % 1
        day = max(0, math.sin(2 * PI * p - .5))
        SK.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*lerp((.02, .07, .22), (.25, .62, 1), day), 1)
        a = PI * ((2 * p - .16) % 2)
        for o, s in ((SU, 0), (MO, PI)):
            b_ = 2 * PI * p - .5 + s
            o.location = (-1.75 - .56 * math.cos(b_), 1.915, 1.30 + .92 * math.sin(b_))
            o.hide_render = math.sin(b_) < -.28 or abs(o.location.x + 1.75) > .58
        WL.data.energy, WL.data.color = 20 + 130 * day, lerp((.35, .60, 1), (1, .82, .55), day)
        LP.data.energy = 30 - 18 * day
        for i, o in enumerate(CU):
            o.hide_render = i > 2 * k
            o.scale = (1 + .3 * math.exp(-12 * max(0, k - i / 2)),) * 3
        sl = seg(k, 3.5, 7)
        F.pose(t, look=(.5 * math.sin(lt * 5), -.9), wide=.4 - .5 * sl, brow=-.3 - .5 * sl, nod=.30 + .12 * sl * math.sin(lt * 4), a=(.13, -.60, .86), b=(-.24, -.62, .74), blink=(lt % .9) - .1)
        G.location = (.11 + .05 * math.sin(lt * 3), .24, .98)
        G.rotation_euler = (-.9, .0, .2)
        SL.rotation_euler = (0, 0, lt * .35)
        cam((lerp(1.5, -.35, ease(u)), lerp(-2.5, -3.3, u), lerp(1.15, 1.75, u)), (lerp(.05, -.45, ease(u)), .5, lerp(1.0, 1.18, u)), 26, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_bed(S, T):
    """The suitcase opens. He came along, of course."""
    room()
    K.light("AREA", (-1.8, -2.8, 2.2), 85, (1, .70, .42), 1., (0, 0, .7))
    K.light("AREA", (2.4, -.6, 2.4), 60, (.30, .75, .85), 1., (0, 0, .7))
    le, go = K.pbr("sut", (.42, .13, .04), .5, coat=.5, bump=.3, bscale=30), K.pbr("gol", (1, .66, .22), .22, 1.)
    li = K.pbr("sli", (.95, .60, .20), .8, sss=.1)
    E = K.empty("su", (0, .2, 0))
    for x, y, a, c in ((0, -.48, .80, .02), (0, .48, .80, .02), (-.78, 0, .02, .50), (.78, 0, .02, .50)):
        K.prim("cube", "s", le, E, loc=(x, y, .20), scale=(a, c, .20), bevel=.012, size=2)
    K.prim("cube", "s", li, E, loc=(0, 0, .03), scale=(.76, .46, .02), size=2)
    LD = K.empty("ld", (0, .48, .40), E)
    K.prim("cube", "s", le, LD, loc=(0, -.48, .05), scale=(.80, .50, .05), bevel=.02, size=2)
    K.prim("cube", "s", li, LD, loc=(0, -.48, -.004), scale=(.74, .44, .004), size=2)
    for x in (-.5, .5):
        K.prim("cube", "s", go, E, loc=(x, -.505, .34), scale=(.06, .01, .05), bevel=.008, size=2)
    b = O.burghi()
    q = random.Random(3)
    SK = [K.prim("ico_sphere", "so", K.pbr("sok%d" % (i % 4), ((.85, .12, .06), (.10, .45, .45), (1, .75, .15), (.9, .88, .8))[i % 4], .9), None, scale=(1.6, .8, .6), subdivisions=3, radius=.07) for i in range(12)]
    R = [[q.random() for _ in range(4)] for _ in SK]

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .28))
        LD.rotation_euler.x = -lerp(0, 1.9, k) - .08 * math.sin(PI * seg(lt, .28, .5))
        place(b, 0, .20, lerp(-1.05, -.12, ease(seg(lt, .10, .40))) + .05 * math.sin(PI * seg(lt, .40, .55)), .10 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.2, .2), wide=.8, brow=.5, tilt=.10 * math.sin(lt * 3.5), arms=(2.0, 1.4), blink=lt - .8)
        for o, r in zip(SK, R):
            s = max(0, lt - .15)
            o.location = (1.6 * (r[0] - .5) * (1 + 1.2 * s), .2 - .9 * r[1] * s, max(.06, .3 + (2.2 + 1.4 * r[2]) * s - 3.6 * s * s))
            o.rotation_euler = (r[3] * 6 + 5 * min(s, .9), r[0] * 6, r[1] * 6)
        cam((lerp(-1.3, .6, ease(u)), lerp(-2.6, -3.0, u), lerp(1.6, 1.15, u)), (0, .2, lerp(.70, .92, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_number(S, T):
    """Four thousand, eight hundred and sixty-two: digits cut from the wood itself, on the ridge, at sunset."""
    K.world((.80, .36, .22), .7)
    K.light("SUN", (-6, 3, 2.4), 3.6, (1, .56, .24), .05, (0, 0, 0))
    K.light("AREA", (-2.5, -4.2, 3.0), 210, (1, .72, .46), 1.6, (0, 0, 1.4))
    K.light("AREA", (3.8, -3.2, 2.4), 90, (.42, .55, 1), 1.6, (0, 0, 1.4))
    O.ground(7., 6., col=(.34, .16, .08), col2=(.48, .24, .10))
    O.peaks(11, 28, (.30, .16, .28), (1, .74, .58), 8, 10)
    m = O.rings("dgw", 13., seed=4., wob=.12, axis="Z", off=(-.4, .5))
    D = [V.digits(c, m, 2.05, .24, .05, None, (-1.72 + 1.14 * i, .8, -.05)) for i, c in enumerate("4862")]
    z, b = O.ziad((-1.35, -1.1, 0), .25), O.burghi()
    n = len(T.lines[10]["words"])
    P = [T.w(10, min(n - 1, i)) - T.w(10) + .25 for i in range(4)]
    LV = O.Leaves(30, ((-4, 4), (-2, 3), (0, 4.5)), 7, .05)

    def anim(t, lt, u):
        LV.move(t, .6)
        for o, p in zip(D, P):
            k = seg(lt, p - .22, p)
            q = max(0, lt - p)
            o.location.z = -.05 + 4.2 * (1 - k * k) + .10 * math.exp(-7 * q) * abs(math.sin(q * 16)) * (k >= 1)
            o.hide_render = k <= 0
        k = ease(seg(lt, .2, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.34, lerp(1.1, 1.50, k), .1, .8), (-.40, -.34, 1.12, .1, .7)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.8, lids=0, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.4)
        S3.wear(z)
        i = sum(lt > p for p in P)
        place(b, 1.55, -.95, .10 * math.exp(-6 * max(0, lt - P[max(0, i - 1)])) * (i > 0), -.55)
        C.act(t, 0, look=(-.7, .7), wide=.9, brow=-.5, nod=-.14, tilt=.06 * math.sin(lt * 4), arms=(1.6, 1.6), blink=lt - 1.9)
        cam((lerp(2.0, -.5, ease(u)), lerp(-4.6, -5.9, u), lerp(.6, 1.5, u)), (0, .3, lerp(1.35, 1.25, u)), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_old(S, T):
    """One word, and he is home by lunch."""
    h = alp(8.)
    O.bristle((.75, .9, 0), 1.25, 2, .5)
    b = O.burghi()
    E = K.empty("sgn", (-1.05, -.05, 0))                                                  # a tape measure that gives up
    tp, bk = K.pbr("tpm", (1, .78, .06), .4, coat=.3), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    TP = K.tube("tp", [(0, 0, 0)] * 5, .022, tp)
    BX = K.prim("cylinder", "tb", K.pbr("tbx", (.85, .10, .05), .3, coat=.8), None, rot=(PI / 2, 0, 0), radius=.10, depth=.07, vertices=40, bevel=.012)
    LV = O.Leaves(10, ((-2.5, 2.5), (-1, 2), (0, 3.4)), 5, .05)

    def anim(t, lt, u):
        LV.move(t, .3)
        place(b, -.25, -.40, 0, .12)
        k = ease(seg(lt, .7, 1.0))
        C.act(t, T.amp(t, "B"), look=(.2 * (1 - k), .05), wide=-.05, brow=.25, tilt=.16 * k, nod=.04, arms=(lerp(.7, 1.5, k), lerp(1.7, 1.5, k)), blink=lt - 1.1)
        p = O.hold(BX, .06, 0, 1)
        a = BX.location.copy()
        BX.rotation_euler = (PI / 2, 0, 0)
        top = Vector((.62, .30, 2.5))
        d = math.sin(lt * 13) * .05 * (1 - k)
        for i, q in enumerate(TP.data.splines[0].bezier_points):
            f = i / 4
            v = a.lerp(top, f * (1 - k) + 1e-3)
            q.co = v + Vector((d * math.sin(PI * f) * 2, -.05, 0))
        TP.hide_render = k > .97
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.9, -2.4, ease(u)), lerp(.8, 1.2, u)), (lerp(.05, -.12, u), 0, lerp(1.15, 1.12, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim
