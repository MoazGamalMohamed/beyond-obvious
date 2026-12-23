"""FILM 20, scene 3: we fall upwards.

Lines: 0 B why does he not open his parachute? | 1 Z had he opened it up there he would have frozen on the way | 2 B so when will he open it? | 3 Z it opens itself, at a height of three kilometres; in it is a device that measures the pressure of the air | 4 B a clever device! It can never be wrong! (tick, tick; whoop: silk) |
5 Z the cloud has fooled it: it opened before its time! | 6 B you mean... the man now has a sail! | 7 Z yes, and the lift loves sails (the bell goes mad; everything shoots up) | 8 B Ziad! We are falling upwards!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = [(1, 1, "Time 1959"), (3, 3, "Time 1959"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_dive)), dict(t0=w(0) - .3, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_statue)), dict(t0=w(2) - .3, f=live(s_when)), dict(t0=w(3) - .3, f=live(s_box)), dict(t0=w(4) - .3, f=live(s_clever)), dict(t0=e(4) + .15, f=live(s_silk)),
            dict(t0=w(5) - .3, f=live(s_fooled)), dict(t0=w(6) - .3, f=live(s_sail)), dict(t0=w(7) - .3, f=live(s_loves)), dict(t0=e(7) + .2, f=live(s_up)), dict(t0=w(8) - .3, f=live(s_fall))]


def falling(p, t, lt, k=1.):
    p.pose(t, ((-.62, -.10 + .16 * math.sin(lt * 9), 1.38), (.62, -.10 - .16 * math.sin(lt * 9 + 1), 1.32)), .7 * k, 8)


def s_dive(S, T):
    """Head first with the pilot through the cloud: his face, his cheeks flutter, the walls shoot upwards past him; the camera turns round him in one screw."""
    A.air("cell", 1.1)
    SH = I.Shaft("storm", r=4.6, seed=11, front=-9, k2="dark", n=110)
    p = I.Pilot((0, 0, 0))
    SN = I.snowdots(700, ((-3, 3), (-2.5, 3), (-3, 4)), 4, (.005, .012))
    I.key(1.25, (0, 0, .9))

    def anim(t, lt, u):
        SH.set(-lt * 11)
        SN(lt, 6., .2)
        p.E.rotation_euler = (.32 + .10 * math.sin(lt * 5), 2.80 + .14 * math.sin(lt * 3), .1)
        p.E.location = (.35 + .05 * math.sin(lt * 7), -.1, 1.95 + .06 * math.sin(lt * 9))
        falling(p, t, lt)
        p.look(.2 * math.sin(lt * 4), .5, .75, .5 + .3 * math.sin(lt * 21))
        a = lerp(-.7, .55, ease(u))
        cam((2.7 * math.sin(a), -2.9 * math.cos(a), lerp(-.35, 1.1, u)), (0, 0, lerp(.75, 1.0, u)), 25, roll=lerp(-.30, .25, u))
        return {}
    return anim


def s_why(S, T):
    """Why doesn't he open his parachute? Burghi falls beside him on his back in the air, arms behind his head as on a beach, the hat held by its strap; a red umbrella over his face."""
    A.air("cell", 1.1)
    SH = I.Shaft("storm", r=5., seed=12, front=-9, n=100)
    p = I.Pilot((0, 0, 0))
    b = I.burghi()
    UM = I.Chute(b, .42, .30, 10, (0, 0, 0), 5)
    ST = K.tube("us", [(0, 0, .0), (0, 0, .3), (0, 0, .58)], .012, A.WOOD(), UM.E)
    I.key(1.3, (0, 0, 1.))

    def anim(t, lt, u):
        SH.set(-lt * 9)
        s = math.sin(lt * 3)
        p.E.location, p.E.rotation_euler = (.80, .55, .45 + .06 * math.sin(lt * 4)), (.55, .15 * s, -.30)
        falling(p, t, lt)
        b.location, b.rotation_euler = (-.42, -.05, .36 + .05 * math.sin(lt * 3.2)), (-.42, .08 * s, .25)
        C.act(t, T.amp(t, "B"), look=(.8, .2), wide=.4, brow=.8, yaw=.35, nod=.10, tilt=.08 * s, arms=(2.6, 1.3 + .1 * s), blink=lt - 1.1)
        UM.E.location, UM.E.rotation_euler = (-.42, -.30, .60), (.35, -.25, 0)
        UM.set(1, lt, .5)
        cam((lerp(-.9, .35, ease(u)), lerp(-2.3, -2.0, u), lerp(.8, 1.35, u)), (.10, .1, 1.02), 25, roll=lerp(.16, -.10, u))
        return {}
    return anim


def s_statue(S, T):
    """Had he opened it above, he would have frozen on the way. Ziad's picture of it, in a snow globe on his palm: a pilot of ice under a stiff glass parachute, coming down slowly, slowly, tiny icicles on his nose."""
    A.air("milk", 1.0)
    I.floor("ice", 9, flat=2.2)
    z = I.ziad((-.42, 1.0, 0), .22)
    GB = K.empty("gb", (.42, .52, 1.12))
    K.prim("uv_sphere", "gb", K.pbr("t_gb", (.75, .90, .74), .02, coat=1., alpha=.13), GB, radius=.46, segments=80, ring_count=48).visible_shadow = False
    V.lathe("gb", [(.28, -.50), (.32, -.47), (.30, -.36), (.0, -.34)], I.GOLD(), GB, n=70)
    I.puff((0, 0, -.40), (.26, .26, .09), "lemon", GB)
    p = I.Pilot((0, 0, 0), s=.20)
    p.E.parent = GB
    ic = I.ICE()
    for o in p.E.children_recursive:
        if o.type in ("MESH", "CURVE") and hash(o.name) % 3:
            if o.type == "MESH":
                for sl in o.material_slots:
                    sl.material = ic
    ch = I.Chute(p.E, .78, 1.05, 12, (0, .05, 1.3), 6)
    for m in ch.M:
        m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .15
    IC = [K.prim("cone", "ic", ic, p.E, loc=(-.30 + .085 * i, -.12, .52 - .02 * (i % 2)), rot=(PI, 0, 0), radius1=.022, depth=.20 + .05 * (i % 3), vertices=16) for i in range(8)]
    SN = I.snowdots(300, ((.08, .76), (.20, .84), (.78, 1.52)), 3, (.003, .007))
    I.key(1.3, (0, .8, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        GB.location.z = 1.16 + .02 * s
        SN(lt, -.10, .3)
        p.E.location = (.02 * s, 0, lerp(.02, -.30, u))
        p.E.rotation_euler = (0, .10 * s, lt * .5)
        p.pose(0, ((-.30, -.10, 1.75), (.30, -.10, 1.75)), .1, 0)
        p.look(0, 0, 1, .4)
        zi(T, t, z, A.grip(z, (.42, .54, .66 + .02 * s), -1.55, .1), (-.40, -.22, 1.20 + .03 * s, -1.2, .2), ease(seg(u, .0, .12)), yaw=.42 - .3 * seg(u, .6, .75), pitch=.10, brows=.6, blink=lt - 1.3)
        cam((lerp(1.0, .15, ease(u)), lerp(-1.65, -1.15, ease(u)), lerp(1.55, 1.38, u)), (lerp(.0, .16, u), .7, lerp(1.22, 1.24, u)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def dialbox(par=None, s=1.):
    """The pressure box of the parachute: a brass drum with a glass front, a needle, a bellows and a hook. Returns E, needle, bellows, hook."""
    E = K.empty("db", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("db", [(.0, .20), (.42, .20), (.46, .16), (.46, -.14), (.50, -.17), (.50, -.21), (.43, -.21), (.42, -.16)], I.GOLD(), E, n=90).rotation_euler.x = -PI / 2
    K.prim("cylinder", "db", A.CREAM(), E, loc=(0, -.08, 0), rot=(PI / 2, 0, 0), radius=.42, depth=.02, vertices=80)
    for i in range(13):
        a = PI * (-.25 + 1.5 * i / 12)
        K.tube("db", [(.33 * math.cos(a), -.10, .33 * math.sin(a)), (.39 * math.cos(a), -.10, .39 * math.sin(a))], .010 if i % 3 else .016, I.RED() if i < 4 else A.INK(), E)
    N = K.empty("dn", (0, -.12, 0), E)
    K.tube("db", [(-.09, 0, 0), (0, 0, 0), (.32, 0, 0)], .014, I.RED(), N, [1.4, 1.2, .3])
    K.prim("uv_sphere", "db", I.GOLD(), E, loc=(0, -.12, 0), radius=.045, segments=26, ring_count=16)
    BL = K.empty("bw", (0, .0, -.46), E)
    for i in range(6):
        K.prim("torus", "bw", A.STEEL(), BL, loc=(0, 0, -.03 - .055 * i), major_radius=.15, minor_radius=.030, major_segments=50)
    K.prim("cylinder", "bw", A.STEEL(), BL, loc=(0, 0, -.18), radius=.135, depth=.36, vertices=50)
    HK = K.empty("hk", (0, 0, .50), E)
    K.tube("hk", [(0, 0, -.06), (0, 0, .10), (.05, 0, .19), (.13, 0, .16), (.14, 0, .08)], .024, A.STEEL(), HK)
    return E, N, BL, HK


def s_when(S, T):
    """So when will he open it? Burghi, upside down in the falling air, turns past us like a clock hand with a wrist watch as big as his head and taps it."""
    A.air("cell", 1.1)
    SH = I.Shaft("storm", r=4.6, seed=13, front=-9, n=100, k2="lemon")
    b = I.burghi()
    P = K.empty("pv", (0, .2, 1.1))
    b.parent = P
    H = bpy.data.objects["b_hand.-1"]
    W_ = K.empty("wt", (0, -.10, .02), H)
    K.prim("cylinder", "wt", I.GOLD(), W_, rot=(PI / 2, 0, 0), radius=.20, depth=.05, vertices=70, bevel=.012)
    K.prim("cylinder", "wt", A.CREAM(), W_, loc=(0, -.028, 0), rot=(PI / 2, 0, 0), radius=.170, depth=.008, vertices=70)
    MN = K.empty("mn_", (0, -.040, 0), W_)
    K.tube("wt", [(0, 0, 0), (0, 0, .07), (0, 0, .14)], .009, A.INK(), MN)
    HN = K.empty("hn_", (0, -.036, 0), W_)
    K.tube("wt", [(0, 0, 0), (0, 0, .05), (0, 0, .09)], .012, I.RED(), HN)
    for i in range(12):
        a = PI * i / 6
        K.prim("uv_sphere", "wt", A.INK(), W_, loc=(.145 * math.cos(a), -.036, .145 * math.sin(a)), radius=.010, segments=12, ring_count=8)
    I.key(1.3, (0, 0, 1.1))

    def anim(t, lt, u):
        SH.set(-lt * 9)
        MN.rotation_euler.y, HN.rotation_euler.y = lt * 5, lt * .42
        s = math.sin(lt * 8)
        P.rotation_euler = (.10 * math.sin(lt * 2), lerp(-2.5, .35, ease(u)), .15)
        b.location = (0, 0, -.80)
        C.act(t, T.amp(t, "B"), look=(-.7, -.2), wide=.8, brow=-.4, yaw=-.15, tilt=.06 * s, arms=(1.75, 1.45 + .12 * s), blink=lt - .8)
        cam((lerp(.7, -.35, ease(u)), lerp(-2.4, -2.0, u), 1.15), (0, .2, 1.12), 24, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_box(S, T):
    """It opens itself at three kilometres. Inside it a device measures the pressure. Ziad beside the brass box, big as a table clock: bellows breathe in and out, the needle walks to the red marks, the hook waits; small floors of air pile up on a scale behind."""
    SH_ = A.air("cell", 1.05)
    SH = I.Shaft("storm", r=5., seed=14, front=-9, n=100)
    z = I.ziad((-.48, .75, 0), .22)
    E, N, BL, HK = dialbox(None, .92)
    E.location = (.50, .55, 1.34)
    E.rotation_euler.z = -.20
    AR = W.Dots(420, (1, .17, .004), .72, "prs")
    q = np.random.default_rng(3).random((420, 3))
    I.key(1.3, (0, .5, 1.4))

    def anim(t, lt, u):
        SH.set(-lt * 7)
        k = ease(seg(u, .30, .92))
        N.rotation_euler.y = lerp(-3.0, .35, k) + .03 * math.sin(lt * 13)
        BL.scale.z = lerp(1.25, .62, k) * (1 + .03 * math.sin(lt * 6))
        HK.rotation_euler.y = .06 * math.sin(lt * 9)
        n = lerp(.15, 1., k)
        a = q[:, 0] * 6.283 + lt * .6
        r = .30 + .30 * q[:, 1]
        zz = .52 + .42 * ((q[:, 2] + lt * .15) % 1)
        AR.set(np.column_stack([.50 + r * np.cos(a), .55 + r * np.sin(a) * .8, zz]), .010 * (q[:, 1] * .999 < n) + 1e-5)
        s = math.sin(lt * 2.4)
        c = ease(seg(u, .34, .46))
        tg = (.12, .10, lerp(1.55, .98, c) + .03 * s)
        zi(T, t, z, A.grip(z, tg, -1.1, .5), (-.38, -.24, 1.12 - .02 * s, -1., .3), ease(seg(u, .03, .16)), yaw=.42 - .35 * seg(u, .55, .65) + .3 * seg(u, .80, .88), pitch=.02 + .10 * c, brows=.5, blink=lt - 1.4)
        cam((lerp(1.0, .0, ease(u)), lerp(-1.75, -1.35, u), lerp(1.75, 1.36, u)), (.06, .6, lerp(1.32, 1.22, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_clever(S, T):
    """A clever device! It can never be wrong! Burghi kisses the box, pins a medal on it; the box ticks, sweats drops, and its needle begins to tremble."""
    A.air("cell", 1.05)
    SH = I.Shaft("storm", r=4.8, seed=15, front=-9, n=100, k2="dark")
    b = I.burghi()
    E, N, BL, HK = dialbox(None, .72)
    I.key(1.3, (0, .4, 1.))
    MD = K.empty("md", (0, 0, 0))
    K.prim("cylinder", "md", I.GOLD(), MD, rot=(PI / 2, 0, 0), radius=.075, depth=.02, vertices=10, bevel=.006)
    K.prim("cube", "md", I.RED(), MD, loc=(0, .004, .10), scale=(.030, .005, .06), size=2)
    SW = [K.prim("uv_sphere", "sw", K.pbr("t_sw", (.55, .85, .70), .05, coat=1.), E, scale=(.022, .015, .034), segments=20, ring_count=14) for _ in range(5)]

    def anim(t, lt, u):
        SH.set(-lt * 7)
        s = math.sin(lt * 6)
        tr = seg(u, .55, 1)
        E.location = (.36 + .012 * math.sin(lt * 47) * tr, .45, 1.10 + .03 * math.sin(lt * 3))
        E.rotation_euler = (0, .05 * s, -.22)
        N.rotation_euler.y = -1.6 + 1.9 * tr + .22 * math.sin(lt * 31) * tr
        BL.scale.z = 1 + (.10 + .15 * tr) * math.sin(lt * lerp(5, 17, tr))
        for i, o in enumerate(SW):
            q = (lt * .7 + i * .37) % 1
            a = .5 + i * .52
            o.location = (.50 * math.cos(a), -.20, .50 * math.sin(a) - .5 * q * q)
            o.scale = tuple(c * tr * (1 - q) + 1e-4 for c in (.022, .015, .034))
        k = math.exp(-((u - .26) / .06) ** 2)
        bu(T, t, lt, b, lerp(-.50, -.36, k), .52, .45, z=.05, look=(.8, -.1), wide=.5, brow=1., yaw=.2, nod=.05 + .06 * k, tilt=.14 + .05 * s, arms=(1.1 + .2 * s, lerp(1.2, 1.75, seg(u, .4, .5)) - .25 * seg(u, .6, .7)), blink=lt - 1.8)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        q = ease(seg(u, .56, .66))
        MD.location = h.lerp(E.matrix_world @ Vector((-.22, -.24, -.30)), q) + Vector((0, -.05, 0)) * (1 - q)
        MD.scale = (1e-4 if u < .38 else 1,) * 3
        cam((lerp(-.9, .45, ease(u)), lerp(-1.75, -1.35, u), lerp(1.0, 1.18, u)), (lerp(-.05, .08, u), .5, lerp(1.0, 1.08, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_silk(S, T):
    """Tick, tick: whoop. From below: the pilot, out of his back shoots a long saffron snake, it cracks, it opens like a flower and fills the whole shaft."""
    A.air("cell", 1.25)
    SH = I.Shaft("storm", r=6., seed=16, front=-9, n=110, span=20)
    p = I.Pilot((0, 0, 0))
    ch = I.Chute(None, 1.9, 2.5, 16, (0, 0, 0))
    I.key(1.3, (0, 0, 1.6))
    K.light("POINT", (0, 0, 4.2), 130, (1, .74, .36), .5)

    def anim(t, lt, u):
        k = seg(u, .16, .42)
        o = ease(seg(u, .36, .62))
        fall = lerp(9, 1.2, seg(u, .3, .65))
        SH.set(-lt * fall)
        y = .32 * math.sin(PI * seg(u, .52, .80))
        p.E.location = (0, 0, .4 + y)
        p.E.rotation_euler = (lerp(1.5, .0, ease(seg(u, .30, .60))) + .10 * math.sin(lt * 4), .10 * math.sin(lt * 3), .25)
        q = ease(seg(u, .40, .56))
        p.pose(t, ((lerp(-.62, -.26, q), lerp(-.10, .0, q), lerp(1.35, 1.80, q)), (lerp(.62, .26, q), lerp(-.10, .0, q), lerp(1.35, 1.80, q))), .8, 9)
        p.look(0, 1, 1, .8)
        ch.E.location = (0, .10, 1.62 + y)
        ch.E.scale = (max(.001, k),) * 2 + (max(.001, k) * lerp(1.15, 1, o),)
        ch.set(max(.02, o + .10 * math.sin(PI * seg(u, .60, .82))), lt, 1.2 - .6 * o)
        cam((lerp(1.7, -.6, ease(u)), lerp(-2.4, -4.6, ease(u)), lerp(.2, -.7, u)), (0, .1, lerp(1.1, 2.6, ease(u))), 22, roll=lerp(-.16, .08, u))
        return {}
    return anim


def s_fooled(S, T):
    """The cloud has fooled it: it opened before its time! Ziad and the box on the ear of the wall: a big billow with a sly face blows into the bellows; the needle believes it and jumps on the red."""
    A.air("cell", 1.1)
    I.floor("storm", 17, flat=2.0)
    I.bank([(-2.4, 3.6, .8, 1.3), (2.6, 3.4, .9, 1.4), (.2, 5., 1.6, 1.8), (-3.6, 2.6, .4, 1.)], "storm", 5)
    z = I.ziad((-.72, .95, 0), .28)
    E, N, BL, HK = dialbox(None, .66)
    E.location, E.rotation_euler = (.14, .50, 1.18), (0, 0, -.05)
    CF = I.puff((1.02, .85, .86), .50, "lemon", None, 1)
    FC = K.empty("fc", (.92, .46, .92))
    FC.rotation_euler.z = -.55
    for s in (-1, 1):
        K.prim("uv_sphere", "fc", A.CREAM(), FC, loc=(s * .13, .0, .10), scale=(.085, .055, .095), segments=34, ring_count=20)
        K.prim("uv_sphere", "fc", A.BLACK(), FC, loc=(s * .13 - .035, -.045, .09), scale=(.036, .020, .046), segments=24, ring_count=14)
        K.prim("uv_sphere", "fc", I.cmat("lemon"), FC, loc=(s * .13, -.012, .165), rot=(.3, s * .28, 0), scale=(.100, .065, .045), segments=30, ring_count=18)
    LP = K.prim("torus", "fc", I.RED(), FC, loc=(-.03, -.06, -.12), rot=(PI / 2, 0, -.3), major_radius=.055, minor_radius=.026, major_segments=40)
    WD = W.Dots(420, (.86, .92, .74), .45, "wd")
    q = np.random.default_rng(3).random((420, 3))
    I.key(1.3, (0, .7, 1.2))

    def anim(t, lt, u):
        b = seg(u, .10, .22) * (1 - seg(u, .80, .90)) * (.75 + .25 * math.sin(lt * 7))
        CF.scale = (.50 * (1 + .06 * math.sin(lt * 4) - .05 * b),) * 3
        LP.scale = (1 + .2 * b,) * 3
        FC.rotation_euler.y = .06 * math.sin(lt * 4)
        k = ease(seg(u, .28, .46))
        N.rotation_euler.y = lerp(-3.0, .35, k) + .04 * math.sin(lt * 27) * k
        BL.scale.z = lerp(1.25, .6, k)
        HK.location.z = .50 + .16 * ease(seg(u, .46, .52))
        g = (q[:, 0] + lt * 1.5) % 1
        a = FC.matrix_basis @ Vector((-.05, -.12, -.12))
        c = Vector((.14, .42, .82))
        P = np.array(a)[None] * (1 - g)[:, None] + np.array(c)[None] * g[:, None]
        P += (q[:, 1:2] - .5) * np.array([0, .16, 0])[None] * (1 + g[:, None]) + np.column_stack([0 * g, 0 * g, (q[:, 2] - .5) * (.05 + .22 * g) + .06 * np.sin(g * 9 - lt * 9)])
        WD.set(P, .009 * b * (1 - .5 * g) + 1e-5)
        s = math.sin(lt * 2.6)
        zi(T, t, z, (.42, -.30, 1.32 + .03 * s, -1.0, .4), (-.38, -.24, 1.12 - .03 * s, -1.2, .2), ease(seg(u, .05, .2)), yaw=.38 - .3 * seg(u, .55, .7), brows=.8, blink=lt - 1.0, lean=.05)
        cam((lerp(-.95, .55, ease(u)), lerp(-1.95, -1.70, u), lerp(1.45, 1.18, u)), (.12, .7, lerp(1.10, 1.06, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_sail(S, T):
    """You mean... the man now has a sail! Burghi, with a telescope, on the edge of the cage; the pilot hangs beside him like a little boat; the wind from below bends the silk tight."""
    A.air("cell", 1.1)
    SH = I.Shaft("storm", r=7., seed=18, front=-9, n=100, span=20)
    L_ = I.Lift(loc=(-.9, .3, 0))
    b = I.burghi()
    p = I.Pilot((1.75, 1.9, 0), -.3, .8)
    ch = I.Chute(None, 1.15, 1.5, 16)
    I.key(1.2, (0, 0, 1.2))

    def anim(t, lt, u):
        SH.set(lt * .8)
        k = ease(seg(u, .42, .62))
        z0 = lerp(.35, .60, u) + .05 * math.sin(lt * 3)
        p.E.location = (1.75, 1.9, z0)
        p.E.rotation_euler = (0, .10 * math.sin(lt * 2.2), -.3)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .4, 4)
        ch.E.location = (1.75, 1.95, z0 + 1.15)
        ch.E.rotation_euler = (0, .10 * math.sin(lt * 2.2), 0)
        ch.set(lerp(.92, 1.10, k), lt, .5, -.35 * k)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.55, -.45, .38, look=(.8, .35), wide=.6 + .7 * k, brow=lerp(-.2, .9, k), nod=-.12, tilt=.06 * s, arms=(1.0 + .2 * s, lerp(1.2, 1.9, k)), blink=lt - 1.2)
        cam((lerp(-1.7, -.2, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.35, u)), (.32, .4, lerp(1.32, 1.50, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_loves(S, T):
    """Yes, and the lift loves sails. Ziad, serious, over his shoulder the needle of the dial creeps to the far end; amber beads gather under the silk behind him like a crowd; his hair begins to rise."""
    A.air("cell", 1.05)
    SH = I.Shaft("storm", r=6., seed=19, n=100, span=20)
    z = I.ziad((-.35, .15, 0), .12)
    p = I.Pilot((1.15, 2.6, 0), -.2, .8)
    ch = I.Chute(None, 1.15, 1.5, 16)
    WM = I.warm(1500, ((-.6, 2.8), (1.4, 3.8), (-2.6, 4.4)), 5, r=(.008, .020))
    I.key(1.2, (-.2, 0, 1.4))
    l = K.light("AREA", (.6, 1.4, -1.0), 0, (1, .50, .10), 2., (.4, 1.4, 2))
    l.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .25, .95))
        SH.set(lt * .8 + 4 * k * k)
        l.data.energy = 420 * k
        WM(lt, 2.2 + 3 * k, .1, k)
        z0 = .35 + .9 * k * k + .05 * math.sin(lt * 3)
        p.E.location = (1.15, 2.6, z0)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .5, 5)
        ch.E.location = (1.15, 2.65, z0 + 1.15)
        ch.set(lerp(.95, 1.12, k), lt, .5, -.4 * k)
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.44, -.18, lerp(1.10, 1.55, k) + .02 * s, -1.4, .15), (-.34, -.24, 1.10 + .02 * s, -1.0, .3), ease(seg(u, .05, .25)), yaw=.32 - .42 * seg(u, .5, .65), pitch=-.05, brows=.6 - .3 * k, blink=lt - .7, lids=.12)
        cam((lerp(-.9, .15, ease(u)), lerp(-1.75, -1.25, u), lerp(1.40, 1.52, u)), (.12, .3, lerp(1.35, 1.50, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_up(S, T):
    """The bell goes mad; the wind takes everything: from the side, the silk snaps tight, the man is torn out of the picture upwards, then the hat, then the bell, then the whole brass cage."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", r=8., seed=20, front=-9, n=120, span=24, size=(1.6, 2.8))
    L_ = I.Lift(loc=(-1.7, .5, 0))
    p = I.Pilot((1.3, .3, 0), -.2, .85)
    ch = I.Chute(None, 1.25, 1.6, 16)
    b = I.burghi()
    BL = I.bell(None, (0, 0, 0), 1.6)
    WM = I.warm(1800, ((-4, 4), (-.6, 4), (-4, 6)), 6, r=(.008, .024))
    I.key(1.2, (0, 0, 1.4))

    def anim(t, lt, u):
        g = lambda a: 16 * max(0, u - a) ** 2.0
        SH.set(lt * .8 + 26 * u * u)
        WM(lt, 3 + 5 * u, .1)
        za = .1 + g(.22)
        p.E.location = (1.3, .3, za)
        p.E.rotation_euler = (0, .10 * math.sin(lt * 5), -.2)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .9, 11)
        p.look(0, -.8, 1, .9)
        ch.E.location = (1.3, .35, za + 1.22)
        ch.set(1.12, lt, 1.4, -.4)
        zl = g(.55)
        L_.E.location.z = zl + .05 * math.sin(lt * 40) * (u > .2)
        L_.dial(lerp(.2, 1.02, ease(seg(u, .1, .5))) + .04 * math.sin(lt * 35))
        s = math.sin(lt * 22)
        bu(T, t, lt, b, -1.62, -.15, .30, z=L_.E.location.z, look=(.6, .9), wide=1.3, brow=-1, tilt=.10 * s, arms=(2.0 + .4 * s, 2.0 - .4 * s))
        bpy.data.objects["phat"].location.z = .405 + 1.6 * max(0, u - .38) ** 1.3
        BL.location = (-.15, -.75 + .05 * s, .05 + g(.40))
        BL.rotation_euler = (.4 * s, .3 * math.sin(lt * 17), 0)
        cam((lerp(.9, -.1, ease(u)), lerp(-4.6, -5.2, u), lerp(1.3, .7, u)), (-.12, .3, lerp(1.35, 2.7, ease(u))), 23, roll=lerp(.05, -.12, u) + .01 * s)
        return {}
    return anim


def s_fall(S, T):
    """Ziad! We are falling upwards! Both stand on the ceiling of the cage, upside down to each other; everything that was loose lies on the roof; the picture itself turns over."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", r=5.2, seed=21, n=100, span=20, k2="dark")
    L_ = I.Lift(lamp=60)
    L_.LP.location.y = L_.L.location.y = .55
    b = I.burghi()
    z = I.ziad((.42, .30, .30), -.30)
    BL = I.bell(None, (0, 0, 0), 1.4)
    CR = [K.prim("torus", "rg", I.GOLD(), None, major_radius=.05, minor_radius=.014, major_segments=30) for _ in range(10)]
    I.key(1.15, (0, 0, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 13)
        L_.dial(.96 + .04 * math.sin(lt * 33))
        s = math.sin(lt * 6)
        f = ease(seg(u, .0, .16))
        b.location = (-.40, -.05, lerp(1.5, 2.36, f) + .02 * math.sin(lt * 19))
        b.rotation_euler = (0, PI + .10 * s, -.25)
        C.act(t, T.amp(t, "B"), look=(-.7, .3), wide=1.3, brow=-1, tilt=.08 * s, arms=(2.3 + .3 * s, 2.3 - .3 * s), blink=lt - 1.7)
        zz = .30 + .07 * math.sin(lt * 3.1)
        z.location.z = zz
        zi(T, t, z, (.46, -.10, 1.50 + .06 * s, -1.4, .2), (-.40, -.18, 1.42 - .06 * s, -1.4, .2), ease(seg(u, .0, .1)), .8, yaw=-.35, pitch=-.15, brows=.9, blink=lt - .9)
        BL.location, BL.rotation_euler = (.25, -.5, 2.30 - .03 * abs(s)), (PI, .2 * s, 0)
        for i, o in enumerate(CR):
            a = i * 2.4 + lt * .5
            o.location, o.rotation_euler = (.85 * math.cos(a), .75 * math.sin(a) + .1, 1.6 + .55 * math.sin(i * 1.7 + lt)), (lt * 2 + i, lt * 1.4 + i, 0)
        cam((lerp(.7, -.4, ease(u)), lerp(-2.7, -3.1, u), lerp(1.25, 1.5, u)), (0, .1, 1.40), 23, roll=lerp(0, 2.9, ease(seg(u, .35, .95))) + .02 * s)
        return {}
    return anim
