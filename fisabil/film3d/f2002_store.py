"""FILM 20, scene 2: the store in the cloud.

Lines: (a revolving door; ding) 0 B welcome to the cloud store! Which floor would you like? | 1 Z Burghi? What are you doing here? | 2 B I found a new job! I am the driver of the lift | 3 Z and where is the stop button? | 4 B I looked for it all day. There is none! | 5 Z because this lift is air: warm air that runs upwards |
6 B and how many floors are in this store? | 7 Z it was taller than all the mountains of the earth | 8 B Ziad! There is a customer falling on us! | 9 Z this is the pilot Rankin, and he will not get out easily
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
SOURCES = [(5, 5, "NOAA NSSL"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_door)), dict(t0=w(0) - .3, f=live(s_welcome)), dict(t0=w(1) - .3, f=live(s_ziad)), dict(t0=w(2) - .3, f=live(s_job)), dict(t0=w(3) - .3, f=live(s_button)), dict(t0=w(4) - .3, f=live(s_none)),
            dict(t0=w(5) - .3, f=live(s_air)), dict(t0=w(6) - .3, f=live(s_floors)), dict(t0=w(7) - .3, f=live(s_tall)), dict(t0=w(8) - .3, f=live(s_customer)), dict(t0=w(9) - .3, f=live(s_rankin))]


def s_door(S, T):
    """Through a soft wall of cloud: a brass revolving door turns, amber light sweeps over the billows; above it a sign of a cloud and an arrow up. The camera is swallowed by the door."""
    A.air("milk", .8)
    q = random.Random(5)
    for i in range(70):
        a = i * 2.4
        x, z = q.uniform(-6, 6), q.uniform(-1, 5.5)
        if abs(x) < 2.7 and z < 3.6:
            x = math.copysign(2.7 + q.uniform(0, 1.6), x)
        I.puff((x, 5 + q.uniform(-.4, 1.0), z), q.uniform(.8, 1.5), "lemon", None, i)
    I.floor("lemon", 3, flat=3.5)
    D_ = K.empty("rd", (0, 4.6, 0))
    gl = K.pbr("t_rg", (.72, .50, .18), .04, coat=1., alpha=.30)
    for i in range(4):
        E = K.empty("rw", (0, 0, 0), D_)
        E.rotation_euler.z = PI / 2 * i
        K.prim("cube", "rd", gl, E, loc=(.60, 0, 1.35), scale=(.54, .010, 1.20), size=2)
        for x in (.06, 1.14):
            K.prim("cube", "rd", I.GOLD(), E, loc=(x, 0, 1.35), scale=(.035, .035, 1.30), size=2, bevel=.008)
        for z in (.08, 1.05, 2.62):
            K.prim("cube", "rd", I.GOLD(), E, loc=(.60, 0, z), scale=(.56, .035, .045), size=2, bevel=.008)
    V.lathe("rt", [(1.22, 2.68), (1.36, 2.70), (1.36, 3.02), (1.20, 3.10), (0, 3.16)], I.GOLD(), None, n=90).location = (0, 4.6, 0)
    V.lathe("rt", [(1.36, 0), (1.36, .05), (0, .05)], I.CARP(), None, n=90).location = (0, 4.6, 0)
    SG = K.empty("sg", (0, 3.2, 3.42))
    for x, r in ((-.34, .20), (0, .30), (.34, .22)):
        K.prim("uv_sphere", "sg", I.SILK(), SG, loc=(x, 0, r * .5), radius=r, segments=40, ring_count=24)
    K.tube("sg", [(.72, 0, -.05), (.72, 0, .2), (.72, 0, .52)], .040, I.RED(), SG)
    K.tube("sg", [(.58, 0, .36), (.72, 0, .54)], .040, I.RED(), SG)
    K.tube("sg", [(.86, 0, .36), (.72, 0, .54)], .040, I.RED(), SG)
    l = K.light("POINT", (0, 4.6, 1.8), 160, (1, .62, .22), .3)
    I.key(1.1, (0, 4, 1.5))

    def anim(t, lt, u):
        D_.rotation_euler.z = lt * 1.5
        l.data.energy = 170 + 40 * math.sin(lt * 6)
        SG.rotation_euler.y = .05 * math.sin(lt * 2)
        k = ease(u)
        cam((lerp(-2.0, 0, k), lerp(-2.6, 2.3, k), lerp(.9, 1.45, k)), (0, 4.6, lerp(1.95, 1.45, k)), lerp(26, 24, k), roll=lerp(-.08, .03, u))
        return {}
    return anim


def lift(k="storm", lamp=70, seed=1, **a):
    A.air("cell", 1.)
    SH = I.Shaft(k, seed=seed, **a)
    L_ = I.Lift(lamp=lamp)
    return SH, L_


def s_welcome(S, T):
    """Welcome to the store of clouds! Which floor? The brass gate slides away and Burghi in his red hat bows so low that the hat falls, catches it, and hits the bell."""
    SH, L_ = lift()
    b = I.burghi()
    BL = I.bell(None, (.62, -.45, .80), 1.3)
    K.prim("cylinder", "bs", I.GOLD(), None, loc=(.62, -.45, .40), radius=.03, depth=.80, vertices=24)
    K.prim("cylinder", "bs", I.GOLD(), None, loc=(.62, -.45, .79), radius=.19, depth=.02, vertices=50)
    G = []
    for s in (-1, 1):
        E = K.empty("gt", (0, -1.32, 0))
        for i in range(6):
            K.tube("gt", [(s * (.06 + .19 * i), 0, .05), (s * (.06 + .19 * i), 0, 1.2), (s * (.06 + .19 * i), 0, 2.3)], .014, I.GOLD(), E)
        for z in (.12, 1.2, 2.2):
            K.tube("gt", [(s * .06, 0, z), (s * .5, 0, z), (s * 1.02, 0, z)], .020, I.GOLD(), E)
        G.append((E, s))
    H = bpy.data.objects["phat"]
    I.key(1.0, (0, 0, 1.2))

    def anim(t, lt, u):
        SH.set(lt * .5)
        L_.dial(.02 + .01 * math.sin(lt * 9))
        k = ease(seg(u, 0, .22))
        for E, s in G:
            E.scale.x, E.location.x = lerp(1, .12, k), s * 1.05 * k
        bw = math.sin(PI * seg(u, .22, .52))
        dg = math.sin(PI * seg(u, .72, .84))
        bu(T, t, lt, b, -.10, -.10, .22 * (u > .55), look=(.3, .1 - .5 * bw), wide=.6, brow=1., nod=.75 * bw, tilt=.06 * math.sin(lt * 5), arms=(lerp(.9, 1.5, bw), .9 + 1.0 * seg(u, .6, .7) - .7 * dg), blink=lt - 2.2)
        b.rotation_euler.x = .30 * bw
        H.location = (.07, -.10 * bw, .405 + .13 * bw)
        cam((lerp(-1.0, .30, ease(u)), lerp(-3.0, -2.1, ease(u)), lerp(1.0, 1.25, u)), (.03, -.1, lerp(1.10, 1.02, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_ziad(S, T):
    """Burghi? What are you doing here? Ziad has just been spat out by the door onto a carpet of cloud, hair full of fluff, one palm up; the red hat shines at the edge of the picture."""
    A.air("milk", 1.05)
    h = I.floor("lemon", 8, flat=2.0)
    I.bank([(-2.2, 3.2, .6, 1.1), (2.0, 3.6, .7, 1.3), (-.2, 4.6, 1.2, 1.5), (-3.4, 2.2, .2, .9)], "lemon", 7)
    z = I.ziad((-.18, .85, 0), .15)
    FL = [I.puff((0, 0, 0), .035 + .012 * i, "lemon", None, i) for i in range(4)]
    b = I.burghi()
    I.key(1.35, (0, .8, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .72, .15, -.95, look=(-.6, .5), wide=.5, brow=.9, arms=(.7, 1.0), blink=lt - 1.0)
        bpy.context.view_layer.update()
        zi(T, t, z, (.44, -.26, 1.14 + .03 * s, -1.5, .15), (-.40, -.20, 1.02 + .02 * s, -1.4, .2), ease(seg(u, .08, .30)), yaw=.40 - .2 * seg(u, .6, .8), pitch=.05, brows=.8, tilt=-.08, blink=lt - .7, lean=.05)
        hd = (z.matrix_world @ z.pose.bones["FK-Head"].matrix).translation
        for i, o in enumerate(FL):
            o.location = hd + Vector((-.10 + .07 * i, -.02 + .05 * (i % 2), .30 - .02 * abs(i - 1.5)))
        cam((lerp(.75, -.10, ease(u)), lerp(-1.75, -1.35, u), lerp(1.25, 1.42, u)), (.12, .7, lerp(1.22, 1.30, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_job(S, T):
    """I found a new job, I am the driver of the lift! Burghi strokes his gold buttons, throws the big red lever; the whole cage jumps, the needle whips, the walls begin to run."""
    SH, L_ = lift(seed=3)
    b = I.burghi()
    I.key(1.05, (0, 0, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .55, .66))
        go = max(0, u - .60)
        L_.lever(lerp(0, 1, k))
        L_.dial(lerp(.02, .30, ease(seg(u, .62, 1))) + .02 * math.sin(lt * 22) * (u > .62))
        SH.set(go * 9 * (1 + 2 * go))
        j = .07 * math.sin(lt * 30) * math.exp(-max(0, u - .62) * 14) * (u > .62)
        L_.E.location.z = j
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .08, .05, .30 - .1 * s, z=j * 1.6, look=(.35, .2), wide=.5 + .7 * k, brow=1., nod=-.08, tilt=.08 * s, arms=(1.0 + .2 * s, lerp(1.0, 1.9, ease(seg(u, .35, .5))) - .3 * k), blink=lt - 1.3)
        cam((lerp(1.0, -.75, ease(u)), lerp(-2.0, -2.35, u), lerp(1.35, 1.10, u) + j * .5), (.14, .1, lerp(1.05, 1.25, u)), 25, roll=lerp(.05, -.06, u) + j)
        return {}
    return anim


def panel(par=None, n=12):
    """A brass button board, no stop on it. Returns the buttons."""
    E = K.empty("pn", (0, 0, 0), par)
    K.prim("cube", "pn", I.GOLD(), E, scale=(.30, .022, .46), size=2, bevel=.02)
    B = []
    for i in range(n):
        x, z = -.17 + .17 * (i % 3), .34 - .17 * (i // 3)
        K.prim("torus", "pn", A.STEEL(), E, loc=(x, -.026, z), rot=(PI / 2, 0, 0), major_radius=.058, minor_radius=.009, major_segments=40)
        m = K.pbr("bt%d" % i, (.90, .70, .32), .35, emit=(1, .46, .07), es=.05, coat=.6)
        o = K.prim("cylinder", "pn", m, E, loc=(x, -.034, z), rot=(PI / 2, 0, 0), radius=.048, depth=.03, vertices=40, bevel=.008)
        K.tube("pn", [(x - .018, -.052, z - .008), (x, -.053, z + .014), (x + .018, -.052, z - .008)], .005, I.RED(), E)
        B.append((o, m))
    K.prim("torus", "pn", A.STEEL(), E, loc=(0, -.026, -.36), rot=(PI / 2, 0, 0), major_radius=.062, minor_radius=.009, major_segments=40)
    K.prim("cylinder", "pn", A.BLACK(), E, loc=(0, -.020, -.36), rot=(PI / 2, 0, 0), radius=.052, depth=.012, vertices=40)
    return E, B


def s_button(S, T):
    """Where is the stop button? Ziad's finger runs down the brass board: arrows up, up, up; the last place is an empty hole out of which a spring jumps and a tiny cloud."""
    SH, L_ = lift(seed=4, k2="dark")
    z = I.ziad((-.42, .25, 0), .35)
    E, B = panel()
    E.location, E.scale = (.44, .10, 1.22), (1.15,) * 3
    E.rotation_euler.z = -.25
    SPR = K.tube("spr", [(0, 0, 0)] * 25, .007, A.STEEL())
    PF = I.puff((0, 0, 0), .05, "lemon")
    I.key(1.1, (0, 0, 1.35))

    def anim(t, lt, u):
        SH.set(lt * 3.)
        k = seg(u, .12, .70)
        i = min(11, int(k * 12))
        for j, (o, m) in enumerate(B):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 * (j == i) + .05
        bpy.context.view_layer.update()
        tg = E.matrix_world @ (Vector((-.17 + .17 * (i % 3), -.16, .34 - .17 * (i // 3))) if u < .70 else Vector((.02, -.20, -.30)))
        zi(T, t, z, A.grip(z, tg, -1.0, .8), (-.30, -.24, 1.16, -.5, .4), ease(seg(u, .02, .12)), yaw=.45, pitch=lerp(-.05, .28, k), brows=.4 + .5 * seg(u, .7, .8), blink=lt - .9, lean=.05)
        q = seg(u, .72, .80)
        p0, d = E.matrix_world @ Vector((0, -.03, -.36)), Vector((-.10, -1, .35)).normalized()
        L = .34 * (q + .25 * math.sin(lt * 26) * math.exp(-max(0, u - .8) * 16) * (q >= 1)) + 1e-3
        sd, up = d.cross(Vector((0, 0, 1))).normalized(), d.cross(d.cross(Vector((0, 0, 1)))).normalized()
        A.pts(SPR, [p0 + d * (L * j / 24) + (sd * math.cos(j * 1.57) + up * math.sin(j * 1.57)) * .030 for j in range(25)])
        PF.location = p0 + d * (L + .04)
        PF.scale = (.055 * q + 1e-4,) * 3
        cam((lerp(-.9, .35, ease(u)), lerp(-1.65, -1.15, ease(u)), lerp(1.65, 1.22, u)), (lerp(.05, .20, u), .1, lerp(1.32, 1.12, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_none(S, T):
    """I looked for it all day, there is none! Burghi upside down in the cage: he has lifted the carpet, taken the lamp apart, wears the lever as a moustache; a heap of screws, springs, buttons."""
    SH, L_ = lift(seed=5)
    b = I.burghi()
    q = random.Random(4)
    for i in range(46):
        a, d = q.uniform(0, 6.28), q.uniform(.15, .75)
        x, y = .35 + d * math.cos(a) * .8, -.45 + d * math.sin(a) * .5
        z = .02 + .22 * max(0, 1 - d / .5)
        k = i % 4
        if k == 0:
            K.prim("cylinder", "sc", A.STEEL(), None, loc=(x, y, z + .02), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), radius=.016, depth=.09, vertices=16)
        elif k == 1:
            K.prim("torus", "sc", I.GOLD(), None, loc=(x, y, z + .02), rot=(q.uniform(-.6, .6), q.uniform(-.6, .6), 0), major_radius=.045, minor_radius=.014, major_segments=30)
        elif k == 2:
            K.prim("cylinder", "sc", I.RED(), None, loc=(x, y, z + .02), rot=(q.uniform(-.5, .5), q.uniform(-.5, .5), 0), radius=.045, depth=.025, vertices=36, bevel=.006)
        else:
            K.tube("sc", [(x + .02 * math.cos(j * 1.6), y + .02 * math.sin(j * 1.6), z + .010 * j) for j in range(14)], .005, A.STEEL())
    MS = K.tube("ms", [(-.17, -.02, .02), (-.09, -.05, -.02), (0, -.06, .02), (.09, -.05, -.02), (.17, -.02, .02)], .020, A.STEEL(), bpy.data.objects["b_head"], [.3, 1, .7, 1, .3])
    MS.location = (0, -.29, .185)
    H = [bpy.data.objects["b_hand.%d" % s] for s in (-1, 1)]
    K.tube("wr", [(0, -.02, -.10), (0, -.02, .05), (0, -.02, .20)], .018, A.STEEL(), H[0])
    K.prim("torus", "wr", A.STEEL(), H[0], loc=(0, -.02, .25), rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.018, major_segments=30)
    I.key(1.1, (0, 0, .9))

    def anim(t, lt, u):
        SH.set(lt * 3.6)
        L_.dial(.40 + .02 * math.sin(lt * 13))
        s = math.sin(lt * 6)
        k = ease(seg(u, .50, .60))
        bu(T, t, lt, b, -.20, -.05, .15 * s, look=(.5 * s, lerp(-.5, .1, k)), wide=.9, brow=lerp(-.3, -1, k), nod=lerp(.25, -.05, k), tilt=.12 * s, arms=(lerp(1.3 + .3 * s, 2.5, k), lerp(1.4 - .3 * s, 2.3, k)), blink=lt - 1.6)
        MS.rotation_euler.y = .10 * math.sin(lt * 9)
        cam((lerp(1.2, -.5, ease(u)), lerp(-2.0, -1.75, u), lerp(1.75, .85, ease(u))), (.03, -.05, lerp(.70, .92, u)), 25, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_air(S, T):
    """This lift is air: warm air that runs upwards. Ziad kneels at the open edge and lets a red scarf go: it stands straight up; the floor of the lift turns to glass and below it amber beads race up in a river."""
    A.air("cell", 1.)
    SH = I.Shaft("storm", seed=6, r=5.6)
    WM = I.warm(1500, ((-2.6, 2.6), (-.9, 3.2), (-2.6, 5)), 3, r=(.008, .020))
    z = I.ziad((-.30, .55, 0), .20)
    V.lathe("gf", [(0, -.03), (1.15, -.03), (1.2, 0), (1.15, .01), (0, .01)], K.pbr("t_gf", (.75, .55, .22), .04, coat=1., alpha=.22), None, n=90).location = (0, .5, 0)
    V.lathe("gf", [(1.17, -.05), (1.23, -.03), (1.23, .02), (1.17, .03)], I.GOLD(), None, n=90).location = (0, .5, 0)
    SC = M.sheet("sc", 6, 34, lambda a, c: (0, 0, 0), I.RED(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 6), np.linspace(0, 1, 34))
    K.light("AREA", (0, .8, -1.4), 260, (1, .52, .12), 2.4, (0, .5, 1.)).visible_glossy = False
    I.key(1.05, (0, .5, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 3.2)
        WM(lt, 3.4, .1)
        s = math.sin(lt * 2.4)
        up = ease(seg(u, .10, .34))
        g = (.36, -.34, 1.22 + .03 * s, -1.4, .30)
        zi(T, t, z, g, (-.36, -.22, 1.18 - .02 * s, -1.1, .2), ease(seg(u, .02, .16)), yaw=.25 - .35 * seg(u, .55, .7), pitch=-.12 * up, brows=.6, blink=lt - 1.0)
        p = z.matrix_basis @ Vector((.36, -.42, 1.24 + .03 * s))
        L = 1.15
        y = Y * L
        hx = np.sin(Y * 7 - lt * 11) * .10 * Y
        P = np.column_stack([(p.x + X * .075 + hx + (1 - up) * .10 * Y).ravel(), (p.y + .05 * np.sin(Y * 5 - lt * 8) * Y).ravel(), (p.z + y * lerp(-.9, 1., up)).ravel()])
        A.put(SC, P)
        cam((lerp(-1.1, .45, ease(u)), lerp(-1.7, -1.55, u), lerp(1.95, .78, ease(u))), (.02, .5, lerp(1.12, 1.42, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_floors(S, T):
    """How many floors? Burghi folds out a paper plan of the building: it falls out of his hands, out of the cage and rolls down for ever between the clouds."""
    SH, L_ = lift(seed=7)
    b = I.burghi()
    PL = M.sheet("pl", 8, 90, lambda a, c: (0, 0, 0), A.PAPER(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 8), np.linspace(0, 1, 90))
    LNS = [K.tube("ln", [(0, 0, 0)] * 2, .006, I.RED() if i % 5 == 0 else A.INK()) for i in range(40)]
    I.key(1.1, (0, 0, 1.1))

    def path(y, k, lt):
        """The strip: from the hands down over the edge of the floor and away."""
        d = y * 7.
        if d < .62:
            return -.46 - .16 * d, .92 - d
        d -= .62
        if d < .80:
            return -.56 - d, .30 - .24 * d / .8 * 1. - .0
        d -= .80
        return -1.42 - .10 * math.sin(d * 1.4 - lt * 3) * min(1, d), .06 - d

    def anim(t, lt, u):
        SH.set(lt * 2.4)
        k = ease(seg(u, .12, .75))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .05, 0, look=(.3 * s, -.8), wide=1., brow=-.7, nod=.22, tilt=.06 * s, arms=(1.35 + .06 * s, 1.35 - .06 * s), blink=lt - 1.1)
        Q = [path(float(y) * max(.04, k), k, lt) for y in np.linspace(0, 1, 90)]
        yy, zz = np.repeat([q[0] for q in Q], 8), np.repeat([q[1] for q in Q], 8)
        A.put(PL, np.column_stack([(X * .27).ravel(), yy, zz]))
        for i, l in enumerate(LNS):
            a, c = path((i + .5) / 40 * max(.04, k), k, lt)
            A.pts(l, [(-.20, a - .006, c + .008), (.20 - .06 * (i % 3), a - .006, c + .008)])
        cam((lerp(.8, 1.7, ease(u)), lerp(-1.75, -3.2, ease(u)), lerp(1.5, 1.0, u)), (.02, lerp(-.1, -.7, u), lerp(.92, .30, ease(u))), 24, roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_tall(S, T):
    """It was taller than all the mountains. A row of brass and paper mountains like dolls stands on a table of cloud, each with a small flag; behind them, out of a trap door, the thunder cloud grows and grows until its flat top pushes the picture's edge."""
    A.air("edge", 1.2)
    I.floor("lemon", 15, flat=3.4)
    z = I.ziad((-1.25, .75, 0), .35)
    m = mat("t_ro", (.17, .12, .070), .95, bump=1., bscale=4, col2=(.52, .46, .32), cscale=2.6)
    for i, (x, hh) in enumerate(((-.35, .55), (.12, .72), (.62, 1.0), (1.12, .66), (1.55, .48))):
        o = K.prim("cone", "mt", m, None, loc=(x, 1.5, hh / 2 - .02), radius1=.33 * (.6 + .4 * hh), radius2=.0, depth=hh, vertices=64)
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=9, use_grid_fill=True)
        for v in bm.verts:
            r = 1 + .30 * K.fbm(v.co.x * 5 + i, v.co.y * 5, v.co.z * 4, 4)
            v.co.x, v.co.y = v.co.x * r, v.co.y * r
        bm.to_mesh(o.data)
        K.tube("mf", [(x, 1.5, hh - .06), (x, 1.5, hh + .16)], .008, I.GOLD())
        K.mesh("mf", [(x, 1.5, hh + .16), (x, 1.5, hh + .07), (x + .13, 1.5, hh + .115)], [(0, 1, 2)], I.RED() if hh == 1 else I.SAFF())
    TW = I.tower((.65, 3.6, -3.0), .165, "lemon", seed=3)
    I.key(1.2, (0, 1, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .78))
        TW.location.z = lerp(-3.4, -.05, k)
        TW.scale = (.165 * (1 + .02 * math.sin(lt * 7) * (1 - k)),) * 2 + (.165,)
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.42, -.20, lerp(1.0, 1.72, k) + .02 * s, -1.4, .2), (-.34, -.22, 1.05, -.8, .4), ease(seg(u, .05, .2)), yaw=.55, pitch=lerp(.1, -.28, k), brows=.7, blink=lt - .8)
        cam((lerp(.9, -.35, ease(u)), lerp(-1.6, -3.1, ease(u)), lerp(.75, 1.05, u)), (lerp(.35, .10, u), 1.6, lerp(.78, 1.42, k)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_customer(S, T):
    """There is a customer falling on us! From the floor of the cage straight up: the brass roof, the dial, and in the round sky a tiny man getting bigger and bigger; Burghi's face pops into the picture upside down."""
    SH, L_ = lift(seed=8, lamp=30)
    for o in list(L_.E.children):                       # the roof is open: the lamp is in the way
        pass
    L_.LP.location.x, L_.L.location.x = .75, .75
    b = I.burghi()
    p = I.Pilot((0, 0, 0))
    I.key(.9, (0, 0, 1.2))
    K.light("AREA", (0, -.4, .2), 60, (1, .80, .46), 1.4, (0, 0, 2)).visible_glossy = False

    def anim(t, lt, u):
        SH.set(lt * 2.)
        k = u ** 2.2
        p.E.location = (lerp(.7, .10, u), lerp(.3, .45, u), lerp(24, 4.3, k))
        p.E.rotation_euler = (1.45 + .3 * math.sin(lt * 5), .3 * math.sin(lt * 3), lt * 1.3)
        p.pose(t, ((-.62, -.10 + .2 * math.sin(lt * 9), 1.35), (.62, -.10 - .2 * math.sin(lt * 9), 1.30)), .8, 9)
        q = ease(seg(u, .10, .24))
        s = math.sin(lt * 7)
        b.location, b.rotation_euler = (lerp(-1.0, -.52, q), -.22, .0), (0, .10 * s, .75)
        C.act(t, T.amp(t, "B"), look=(.2, 1.), wide=1.2, brow=-1, nod=-.55, tilt=.08 * s, arms=(2.5 + .2 * s, 2.5 - .2 * s), blink=lt - 1.4)
        cam((lerp(.45, .30, u), lerp(-1.05, -.85, u), lerp(.30, .22, u)), (lerp(-.20, -.02, u), .02, lerp(1.9, 2.2, u)), 19, roll=lerp(-.18, .12, u))
        return {}
    return anim


def s_rankin(S, T):
    """This is the pilot Rankin, and he will not get out easily. He falls past the open cage, for one breath level with Ziad: they look at each other, he lifts two fingers to his helmet; and he is gone; Ziad leans out after him."""
    SH, L_ = lift(seed=9, front=-9, r=6.)
    z = I.ziad((.42, -.55, 0), -.35)
    b = I.burghi()
    p = I.Pilot((0, 0, 0), .4)
    I.key(1.15, (-.4, -1, 1.4))

    def anim(t, lt, u):
        SH.set(-lt * 1.5)
        a = seg(u, .02, .34)
        c = seg(u, .62, .90)
        zp = lerp(4.6, .45, ease(a)) - 7.5 * c ** 2
        p.E.location = (-1.05, -1.95, zp + .05 * math.sin(lt * 4))
        p.E.rotation_euler = (.10 * math.sin(lt * 3), .06 * math.sin(lt * 4), .55)
        h = ease(seg(u, .38, .46))
        p.pose(t, ((lerp(-.55, -.20, h), lerp(-.1, -.24, h), lerp(1.4, 1.70, h)), (.55, -.1, 1.45 + .06 * math.sin(lt * 11))), .6, 8)
        p.H.rotation_euler = (0, 0, .35)
        p.look(.9, .1, .1 if .50 < u < .53 else 1, .2)
        s = math.sin(lt * 2.5)
        zi(T, t, z, (.34, -.30, 1.22 + .02 * s, -1.0, .3), (-.42, -.34, lerp(1.35, .95, c) + .03 * s, -.9, .3), ease(seg(u, .05, .2)), yaw=-.45, pitch=lerp(-.25, .05, ease(a)) + .45 * c, brows=.5, blink=lt - 1.2, lean=.06 + .16 * c)
        bu(T, t, lt, b, -.30, .25, -.35, look=(-.4, lerp(.6, -.8, seg(u, .2, .9))), wide=1., brow=-.6, nod=.12 * c, arms=(1.4, .8), blink=lt - 2.0)
        cam((lerp(1.5, .2, ease(u)), lerp(-3.9, -3.5, u), lerp(1.75, 1.60, u)), (-.18, -.6, lerp(1.45, 1.15, u)), 24, roll=lerp(.05, -.06, u))
        return {}
    return anim
