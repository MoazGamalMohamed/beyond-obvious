"""FILM 13, scene 9: the night watch.

Lines: 0 B how many hours shall we wait? | 1 Z a day, and perhaps a day and a half | 2 B wait for what? She has died! | 3 Z are you sure? Take my lens, and do not sleep | (a root creeps out of the drop, then a stalk) 4 B Ziad! The dot has got a stalk! |
5 Z and this is what she looked like when she was a child | 6 B you mean that she... came back?! | 7 Z she came back to the beginning of her life | 8 B dear guests! Do not put out the candles! Our guest did not die!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    from f1308_body import drop
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Natural History Museum"), (5, 5, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dome)), dict(t0=w(1) - .3, f=live(s_hours)), dict(t0=w(2) - .3, f=live(s_dead)), dict(t0=w(3) - .3, f=live(s_sure)), dict(t0=T.we(3) + .3, f=live(s_root)), dict(t0=w(4) - .3, f=live(s_stalk)), dict(t0=w(5) - .3, f=live(s_child)),
            dict(t0=w(6) - .3, f=live(s_back)), dict(t0=w(7) - .3, f=live(s_start)), dict(t0=w(8) - .3, f=live(s_candles))]


def dome(loc=(0, 0, 0), s=1., glass=True):
    """A glass dome on a dark stand with a golden ring; the drop lies in it on a cushion. Returns (empty, drop)."""
    E = K.empty("dom", loc)
    E.scale = (s,) * 3
    V.lathe("dm", [(0, 0), (.27, 0), (.28, .02), (.25, .05), (.24, .06), (0, .06)], Q.mat("dmb", (.10, .035, .012), .4, coat=.6), E, n=70)
    K.prim("torus", "dm", Q.GOLD(), E, loc=(0, 0, .062), major_radius=.222, minor_radius=.011, major_segments=70)
    K.prim("uv_sphere", "dm", Q.VELV(), E, loc=(0, 0, .065), scale=(.20, .20, .045), segments=50, ring_count=20)
    if glass:
        V.lathe("dm", [(.215, .06), (.215, .30), (.205, .37), (.17, .44), (.10, .49), (.03, .505), (0, .506)], K.pbr("dgl", (.80, 1, .92), .03, coat=1., alpha=.10), E, n=80)
        K.prim("uv_sphere", "dm", Q.GOLD(), E, loc=(0, 0, .53), radius=.026, segments=24, ring_count=16)
    D, H = drop((0, 0, .105), .62, E)
    return E, D


def ring(n, r, seed=1, z=0., par=None, x=0., y=0.):
    """Candles in a circle. Returns their flames' lights."""
    q = random.Random(seed)
    return [V.candle((x + r * math.cos(2 * PI * i / n + .2), y + r * math.sin(2 * PI * i / n + .2), z), q.uniform(.10, .22), par, 7) for i in range(n)]


def s_dome(S, T):
    """How many hours shall we wait? Dark hall, a circle of candles, in the middle a small table with a glass dome, and all the old guests around it like at a bedside; Burghi taps on a wrist that has no watch."""
    bb = Q.hall(.34, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.table((0, 0, 0), .42, .74)
    dome((0, 0, .74), .95)
    ring(9, 1.35, 2)
    L = Q.Lobster((-1.35, .85, 0), .85, .7)
    Q.table((1.35, .95, 0), .35, .55)
    M = Q.Clam((1.35, .9, .72), .62, -.5)
    Q.coral((.75, 1.7, 0), 1.9, 4)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        L.set(t, (-.2, -.2), (.1, .1), bow=.15, tail=.2, look=.6)
        M.set(.35, (-.8, -.3))
        bu(T, t, lt, b, -.62, -.35, .75, look=(.6 - 1.1 * (abs(u - .6) < .15), -.6), wide=.3, brow=.4, nod=.10, arms=(1.2 + .12 * (math.sin(lt * 14) > 0), 1.5), blink=lt - .9)
        cam((lerp(1.8, -.5, ease(u)), lerp(-3.4, -4.1, u), lerp(2.2, 1.5, u)), (.0, 0, .92), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_hours(S, T):
    """A day, perhaps a day and a half. Time runs: a golden hand races round over the dome like the sun, shadows wheel over the floor, the candles shrink to stubs, Ziad's hand drops in quick jumps."""
    bb = Q.hall(.42, 3.4, xs=(-3.2, 3.2))
    Q.table((0, 0, 0), .55, .74)
    dome((0, 0, .74), 1.15)
    F = K.empty("cf", (0, .25, 1.12))
    K.prim("torus", "cf", Q.GOLD(), F, rot=(PI / 2, 0, 0), major_radius=.78, minor_radius=.022, major_segments=110)
    LM = []
    for i in range(12):
        a = i * PI / 6
        m = K.pbr("cl%d" % i, (1, .7, .3), .4, emit=(1, .46, .10), es=.2)
        K.prim("uv_sphere", "cf", m, F, loc=(.78 * math.sin(a), 0, .78 * math.cos(a)), radius=.042, segments=24, ring_count=16)
        LM.append(m)
    HD = K.empty("chd", (0, 0, 0), F)
    Q.box((0, 0, .60), (.012, .006, .13), Q.LAMP(1.6), HD, bev=0)
    CN = [K.prim("cylinder", "wx", Q.mat("wxm", (.95, .84, .58), .5, sss=.4), None, loc=(x, -.28, .74), radius=.035, depth=1, vertices=30) for x in (-.42, -.31, .33, .43)]
    FL = [K.prim("uv_sphere", "wf", Q.LAMP(6), None, scale=(.013, .013, .032), segments=20, ring_count=14) for _ in CN]
    z = Q.ziad((-1.15, .1, 0), .45)
    SP = K.light("SPOT", (0, 0, 3), 260, (1, .74, .40), .06, (0, 0, .9), None, 60)
    SP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .10, .95)) * 3 * 2 * PI                                # a day and a half: three rounds of twelve hours
        HD.rotation_euler.y = k
        for i, m in enumerate(LM):
            d = (k / (PI / 6) - i) % 12
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .25 + 3.2 * math.exp(-d * 1.1)
        SP.location = (2.3 * math.sin(k), -1.7, 1.5 + 1.5 * math.cos(k))
        SP.rotation_euler = (Vector((0, 0, .9)) - SP.location).to_track_quat("-Z", "Y").to_euler()
        for i, (o, f) in enumerate(zip(CN, FL)):
            h = lerp(.34 - .04 * i, .035, u)
            o.scale.z, o.location.z = h, .74 + h / 2
            f.location = (o.location.x + .004 * math.sin(lt * 17 + i), -.28, .74 + h + .035)
        zi(T, t, z, (.42, -.32, 1.25, -.6, .4), None, ease(seg(lt, .1, .4)), brows=.3, yaw=.3, blink=lt - .8)
        cam((lerp(.9, -.4, u), lerp(-3.5, -3.1, u), 1.45), (-.18, 0, 1.12), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_dead(S, T):
    """Wait for what? She has died! He blows his nose in a handkerchief as big as a flag; the lobster holds his hat to his chest."""
    bb = Q.hall(.48, 3.4, xs=(-3.2, 3.2))
    b = Q.burghi()
    L = Q.Lobster((1.05, .55, 0), .95, -.4, False)
    n = 26
    HK = K.mesh("hk", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], Q.mat("hkm", (.88, .60, .16), .8, bump=.2, bscale=60), None)
    HK.modifiers.new("t", "SOLIDIFY").thickness = .008

    def anim(t, lt, u):
        bb(t)
        p = seg(u, .55, .75) * (1 - seg(u, .85, .95))
        X = np.zeros((n, n, 3))
        for j in range(n):
            for i in range(n):
                x, y = i / (n - 1) - .5, j / (n - 1)
                X[j, i] = (-.36 + .46 * x + .03 * math.sin(y * 9 + lt * 5), -.50 - .10 * p * math.sin(y * 5) + .03 * math.sin(x * 14 + lt * 4) * y - .06 * math.cos(x * 6), lerp(1.12, 1.26, p) - .42 * y * (1 - .35 * p * math.sin(lt * 30) ** 2))
        HK.data.vertices.foreach_set("co", X.reshape(-1).astype(np.float32))
        HK.data.update()
        bu(T, t, lt, b, -.42, 0, .15, look=(.4, -.3), wide=.3, brow=1., tilt=-.12, nod=.05 + .14 * p, arms=(1.8, 1.7 + .1 * p), blink=lt - 1.1, shake=.7 * p)
        L.set(t, (-.4, .35), (0, 0), bow=.22, look=-.5)
        cam((lerp(-.9, .5, u), lerp(-3.2, -2.8, u), lerp(1.4, 1.25, u)), (.12, 0, 1.12), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sure(S, T):
    """Are you sure? Take my lens, and do not sleep. From one hand to the other; and Burghi clips two little clothes pegs on his eyelids."""
    bb = Q.hall(.62, 3.2, xs=(-3.0, 3.0))
    z, b = Q.ziad((.62, 0, 0), -.5), Q.burghi()
    LN = Q.lens(None, 1.25)
    PG = [K.empty("pg", (0, 0, 0), bpy.data.objects["dhat"].parent) for _ in range(2)]
    wd = Q.mat("pgw", (.80, .52, .20), .7)
    for P in PG:
        for s in (-1, 1):
            Q.box((0, s * .012, 0), (.012, .008, .055), wd, P, (s * .10, 0, 0), .002)
        K.prim("cylinder", "pg", Q.GOLD(), P, rot=(0, PI / 2, 0), radius=.010, depth=.030, vertices=16)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .25, .5))
        LN.location = (lerp(.24, -.28, k), -.42, 1.22 + .10 * math.sin(PI * k))
        LN.rotation_euler = (0, .4 * math.sin(PI * k), .1)
        zi(T, t, z, None, (-.36, -.32, lerp(1.10, 1.0, seg(u, .5, .7)), -.6, .4), 1 - .8 * seg(u, .55, .8), brows=.3, yaw=-.35, blink=lt - 1.1)
        bu(T, t, lt, b, -.62, 0, .55, look=(.5, 0), wide=lerp(.2, 1, seg(u, .62, .7)), brow=.2, nod=.03, arms=(1.0 + 1.3 * seg(u, .55, .65), 1.7))
        q = ease(seg(u, .60, .70))
        for s, P in zip((-1, 1), PG):
            P.location, P.rotation_euler = (s * .15, lerp(-.75, -.395, q), .235), (-.25, 0, 0)
            P.scale = (max(1e-3, q),) * 3
        cam((lerp(.8, -.7, ease(u)), lerp(-3.1, -2.6, u), 1.4), (lerp(.05, -.15, u), 0, 1.24), 28, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_root(S, T):
    """Something moves. As near as a grain of sand: out of the amber drop creeps one thin root over the velvet, feels its way, holds on; then another; candlelight shakes. The shark's eye opens in the round window behind."""
    K.world((.012, .022, .016), 1)
    Q.shaft(40, k=.55)
    K.prim("plane", "vv", Q.mat("vvm", (.34, .010, .014), .85, bump=.5, bscale=3.), None, size=14)
    DR, H = drop((0, 0, 0), 5.2)
    m = K.pbr("rtm", (.95, .62, .26), .35, coat=.6, sss=.3, emit=(.9, .45, .12), es=.15)
    RT = []
    q = random.Random(4)
    for i in range(6):
        a = -2.6 + i * .95
        p, pts = Vector((.26 * math.cos(a), .26 * math.sin(a), .05)), []
        d = a
        for k in range(9):
            pts.append(tuple(p))
            d += q.uniform(-.5, .5)
            p = p + Vector((.17 * math.cos(d), .17 * math.sin(d), 0))
        cu = bpy.data.curves.new("rt", "CURVE")
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.bevel_factor_mapping_end = "3D", .045, 4, "SPLINE"
        sp = cu.splines.new("NURBS")
        sp.points.add(8)
        for k, c in enumerate(pts):
            sp.points[k].co, sp.points[k].radius = (*c, 1), 1.2 - .10 * k
        sp.use_endpoint_u, sp.order_u, cu.use_fill_caps = True, 4, True
        cu.materials.append(m)
        o = K.link(bpy.data.objects.new("rt", cu))
        tip = K.prim("uv_sphere", "rt", m, None, radius=.045, segments=20, ring_count=14)
        RT.append((cu, pts, tip, .04 + .10 * i))
    E = Q.eyeball(None, (1.6, 4.6, 1.7), .75)
    C1 = [V.candle((x, y, 0), .5, None, 30) for x, y in ((-1.8, .8), (1.9, .2))]
    K.light("AREA", (-1.5, -2.6, 2.6), 60, (1, .78, .46), .8, (0, 0, .2)).visible_glossy = False

    def anim(t, lt, u):
        H.scale = tuple(q_ * (1 + .12 * max(0, math.sin(lt * 4))) for q_ in (.036, .036, .032))
        DR.scale = (5.2 * (1 + .03 * math.sin(lt * 4)), 5.2 * (1 + .03 * math.sin(lt * 4)), 5.2 * (1 + .14 * seg(u, .5, 1)))
        for cu, pts, tip, t0 in RT:
            k = ease(seg(u, t0, t0 + .42))
            cu.bevel_factor_end = max(.001, k)
            f = k * 8
            i = min(7, int(f))
            tip.location = tuple(lerp(a, b_, f - i) for a, b_ in zip(pts[i], pts[i + 1]))
            tip.hide_render = k <= .01 or k >= .99
        cam((lerp(-1.5, .7, ease(u)), lerp(-2.9, -3.5, u), lerp(.75, 1.35, u)), (0, 0, lerp(.25, .38, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_stalk(S, T):
    """The dot has got a stalk! Through the glass: out of the drop a stalk rises and lifts a golden crown; behind the dome Burghi's face, huge and round, comes nearer until his nose is flat."""
    K.world((.012, .022, .016), 1)
    Q.shaft(40, k=.6)
    K.prim("plane", "vv", Q.mat("vvm", (.34, .010, .014), .85, bump=.5, bscale=3.), None, size=14)
    DR, H = drop((0, 0, 0), 2.6)
    P = Pd.Polyp((0, 0, .15), 1.9)
    b = Q.burghi()
    b.scale = tuple(3.1 * q for q in b.scale)
    K.light("AREA", (-2.2, -2.8, 2.8), 130, (1, .78, .46), 1., (0, .6, .8)).visible_glossy = False
    K.light("AREA", (2.4, 2.8, 2.6), 170, (.2, .92, .70), 1.2, (0, .8, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        P.set(t)
        k = ease(seg(u, .05, .55))
        P.E.scale = (1.9 * (.4 + .6 * k), 1.9 * (.4 + .6 * k), max(1e-3, 1.9 * k))
        o = ease(seg(u, .4, .75))
        for B in P.A:
            B.rotation_euler.y = lerp(-1.7, B.rotation_euler.y, o)
        DR.scale = (2.6 * (1 - .4 * k),) * 3
        bu(T, t, lt, b, .15, lerp(2.9, 2.35, k), .0, z=-2.95, look=(-.1, -.35), wide=1., brow=.8, arms=(.5, .5), blink=lt - 1.4)
        cam((lerp(-1.3, .5, u), lerp(-3.3, -3.0, u), lerp(1.0, .9, u)), (lerp(-.1, .05, u), 0, .88), 34, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_child(S, T):
    """This is what she looked like when she was a child. Ziad opens an album: a small round picture in a golden frame shows a stalk with a crown of arms; he holds it beside the dome: the same."""
    bb = Q.hall(.66, 3.2, xs=(-3.0, 3.0))
    Q.table((.55, -.05, 0), .45, .74)
    E, D = dome((.55, -.05, .74), 1.35)
    D.scale = (1e-3,) * 3
    P = Pd.Polyp((0, 0, .10), .46, E)
    F = K.empty("fr", (0, 0, 0))
    K.prim("torus", "fr", Q.GOLD(), F, rot=(PI / 2, 0, 0), scale=(.86, 1, 1), major_radius=.20, minor_radius=.024, major_segments=70)
    K.prim("cylinder", "fr", Q.mat("frb", (.70, .50, .24), .8), F, loc=(0, .02, 0), rot=(PI / 2, 0, 0), scale=(.86, 1, 1), radius=.20, depth=.012, vertices=70)
    P2 = Pd.Polyp((0, -.010, -.17), .42, F)
    P2.E.scale = (.42, .05, .42)
    z = Q.ziad((-.55, 0, 0), .35)
    ring(5, .30, 4, .74, None, .55, -.05)

    def anim(t, lt, u):
        bb(t)
        P.set(t)
        P2.set(0)
        k = ease(seg(u, .08, .42))
        F.location, F.rotation_euler = (lerp(-.35, .02, k), -.44, lerp(.95, 1.26, k)), (-.1, 0, lerp(-.5, .05, k))
        zi(T, t, z, (.52, -.24, lerp(.95, 1.20, k), -.6, .5), None, 1, brows=.5, yaw=.35, pitch=.06, blink=lt - 1.1)
        cam((lerp(-.8, .5, u), lerp(-3.0, -2.5, u), 1.4), (.08, 0, 1.18), 28, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_back(S, T):
    """You mean that she... came back?! His hat rises on its spring, his arms fall; the small polyp in the dome waves at him with one arm."""
    bb = Q.hall(.70, 3.2, xs=(-3.0, 3.0))
    Q.table((.62, -.35, 0), .42, .74)
    E, D = dome((.62, -.35, .74), 1.35)
    D.scale = (1e-3,) * 3
    P = Pd.Polyp((0, 0, .10), .46, E)
    b = Q.burghi()
    H = bpy.data.objects["dhat"]
    SPR = K.tube("spr", [(.055 * math.cos(i * .8), .055 * math.sin(i * .8), i / 60) for i in range(61)], .007, Q.GOLD(), H.parent)

    def anim(t, lt, u):
        bb(t)
        P.set(t)
        P.A[10].rotation_euler.y = -1.2 + .5 * math.sin(lt * 9)
        k = seg(u, .42, .5)
        h = .32 * k * (1 + .5 * math.exp(-5 * seg(u, .5, 1)) * math.sin(lt * 16))
        H.location = (.02, .02, .425 + h)
        SPR.location, SPR.scale = (.02, .02, .42), (1, 1, max(.001, h))
        bu(T, t, lt, b, -.32, 0, .45, look=(.7, -.5), wide=1, brow=.9, arms=(lerp(1.6, .1, k), lerp(1.6, .1, k)), blink=lt - .8)
        cam((lerp(.9, -.4, u), lerp(-2.9, -2.5, u), lerp(1.2, 1.4, u)), (.12, 0, 1.24), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_start(S, T):
    """Back to the beginning of her life. A round track of light on the dark floor like a toy railway; on it her ages: the stalk, a tiny bell, a grown one; the little lamp runs forward to the big one, stops, shakes, and runs all the way back."""
    bb = Q.hall(.36, 4.2, window=True, xs=(-4., -2.6, 2.6, 4.))
    R0 = 1.35
    K.prim("torus", "trk", Q.GOLD(), None, loc=(0, .3, .02), major_radius=R0, minor_radius=.016, major_segments=140)
    AN = [PI * 1.15, PI * 1.62, PI * 2.05]
    ST = []
    for i, a in enumerate(AN):
        x, y = R0 * math.cos(a), .3 + R0 * math.sin(a)
        K.prim("cylinder", "std", Q.MARB(), None, loc=(x, y, .06), radius=.30, depth=.12, vertices=60, bevel=.01)
        l = K.light("SPOT", (x, y - .4, 3.6), 0, (1, .80, .48), .1, (x, y, .5), None, 22)
        l.visible_glossy = False
        ST.append((x, y, l))
    P = Pd.Polyp((ST[0][0], ST[0][1], .12), .95)
    J1, J2 = Pd.Jelly(.26), Pd.Jelly(.66)
    BL = K.prim("uv_sphere", "bl", Q.LAMP(5), None, radius=.06, segments=24, ring_count=16)
    z = Q.ziad((-.25, 1.55, 0), 0)

    def anim(t, lt, u):
        bb(t)
        P.set(t)
        J1.set(t, None, 0)
        J2.set(t + 1, None, .25 * seg(u, .42, .55))
        J1.E.location = (ST[1][0], ST[1][1], .52 + .05 * math.sin(lt * 3.4))
        J2.E.location = (ST[2][0], ST[2][1], .95 + .06 * math.sin(lt * 3.4 + 1))
        f = ease(seg(u, .05, .40)) - ease(seg(u, .56, .92))
        a = lerp(AN[0], AN[2], f)
        BL.location = (R0 * math.cos(a), .3 + R0 * math.sin(a), .09 + .02 * math.sin(lt * 40) * (.42 < u < .56))
        for i, (x, y, l) in enumerate(ST):
            l.data.energy = 30 + 330 * math.exp(-((a - AN[i]) / .30) ** 2)
        zi(T, t, z, (.42, -.36, 1.15, -.7, .5), (-.42, -.36, 1.15, -.7, .5), ease(seg(lt, .1, .5)), .4, brows=.4, pitch=.10, blink=lt - 1.3)
        cam((lerp(1.6, -1.0, ease(u)), lerp(-3.6, -4.1, u), lerp(1.4, 1.9, u)), (0, .3, .78), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_candles(S, T):
    """Do not put out the candles! Our guest did not die! He stands on the table with the dome held high, the whole hall lights up lamp by lamp; the lobster claps with both claws, the clam throws up her lid."""
    bb = Q.hall(1., 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.table((0, .1, 0), .62, .55)
    b = Q.burghi()
    E, D = dome((0, 0, 0), .95)
    D.scale = (1e-3,) * 3
    P = Pd.Polyp((0, 0, .10), .46, E)
    L = Q.Lobster((-1.45, .35, 0), .95, .5)
    Q.table((1.45, .45, 0), .42, .55)
    M = Q.Clam((1.45, .4, .74), .75, -.4)
    ring(14, 1.75, 6)
    KL = K.light("AREA", (0, -3.4, 3.4), 0, (1, .80, .50), 2.2, (0, 0, 1.1))
    KL.visible_glossy = False
    D_ = W.Dots(170, (1, .66, .18), .8, "cnf")
    q = np.random.default_rng(4)
    X, V0 = q.uniform(-1, 1, (170, 3)) * (2.4, 1.2, .4) + (0, .2, 0), q.uniform(.7, 1.5, 170)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .30))
        KL.data.energy = 170 * seg(u, .2, .6)
        E.location = (.26, -.42, lerp(1.35, 1.92, k) + .03 * math.sin(lt * 9))
        P.set(t * 1.4)
        bu(T, t, lt, b, 0, .1, .1, z=.55 + .06 * abs(math.sin(lt * 7)), look=(.3 * math.sin(lt * 3), .3), wide=.8, brow=.8, arms=(2.7 + .2 * math.sin(lt * 9), lerp(1.8, 2.5, k)), blink=lt - 1.2)
        L.set(t, (1.0 + .3 * math.sin(lt * 11), 1.0 + .3 * math.sin(lt * 11)), (abs(math.sin(lt * 11)),) * 2, tail=.5, look=.4)
        M.set(.5 + .4 * abs(math.sin(lt * 5)), (-.5, .6))
        M.E.location.z = .74 + .10 * abs(math.sin(lt * 5))
        h = max(0, u - .30) * 3.
        D_.set(X + np.stack([0 * V0, 0 * V0, .3 + V0 * 2.4 * h - .9 * h * h], 1), .016 * (u > .30) + 1e-4)
        cam((lerp(-1.3, .9, ease(u)), lerp(-4.2, -4.9, u), lerp(1.0, 1.7, u)), (0, 0, 1.42), 29, roll=lerp(.06, -.04, u))
        return {}
    return anim
