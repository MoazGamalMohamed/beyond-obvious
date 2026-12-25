"""FILM 25, scene 7: inside the star. Two porters push one door from both sides, for millions of years; then the wood runs out."""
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
SOURCES = [(3, 3, "NASA"), (5, 5, "OpenStax")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_porch)), dict(t0=w(1) - .3, f=live(s_knock)), dict(t0=w(2) - .3, f=live(s_melt)), dict(t0=w(3) - .3, f=live(s_battle)), dict(t0=g(3, .45), f=live(s_weight)), dict(t0=w(4) - .3, f=live(s_fire)),
            dict(t0=w(5) - .3, f=live(s_years)), dict(t0=g(5, .58), f=live(s_log)), dict(t0=w(6) - .3, f=live(s_empty)), dict(t0=e(6) + .15, f=live(s_cough)), dict(t0=w(7) - .3, f=live(s_hold)), dict(t0=w(8) - .3, f=live(s_edge))]


def s_porch(S, T):
    """Let us go in, a day before it is lost. The wall of gold fills the picture; tiny in front of it a wooden porch on ropes with a green door and a lantern; the two come up in the desk drawer like in a lift."""
    O.space()
    st = O.stars(700, 71)
    SR = O.Star((3.4, 11.5, .6), 9.0, face=False, es=.60, flames=26)
    E, H = O.star_door()
    E.location = (0, 2.3, -.2)
    DR = K.empty("dlf", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cube", "dw", O.WOOD(1), DR, loc=(s * .62, 0, .20), scale=(.02, .36, .20), size=2, bevel=.01)
        K.prim("cube", "dw", O.WOOD(0), DR, loc=(0, s * .36, .20), scale=(.64, .02, .20), size=2, bevel=.01)
        K.tube("dr", [(s * .60, 0, .40), (s * .30, 0, 2.2), (0, 0, 6)], .012, O.BRASS(), DR)
    K.prim("cube", "dw", O.WOOD(2), DR, loc=(0, 0, 0), scale=(.62, .36, .02), size=2)
    O.label(DR, (0, -.385, .22), 1.3)
    z, b = O.ziad(), O.burghi()
    O.key(.6, (-.8, 1.4, .6))

    def anim(t, lt, u):
        st(t)
        SR.set(t, glow=1, fire=1)
        k = ease(seg(u, 0, .85))
        P = Vector((-1.35, 1.55, lerp(-2.6, -.25, k)))
        DR.location, DR.rotation_euler = P, (0, .04 * math.sin(2.2 * lt), 0)
        z.location, z.rotation_euler = P + Vector((-.24, .02, .02)), (0, 0, .6)
        zi(T, t, z, (.42, -.34, 1.24, -.4, .8), None, ease(seg(u, .3, .55)), yaw=.10, pitch=-.05, brows=.4, blink=lt - .8)
        bu(T, t, lt, b, P.x + .30, P.y, .6, z=P.z + .02, look=(.3, .3), wide=.6, brow=.2, arms=(1.0, 1.0), blink=lt - 1.3)
        cam((lerp(-.9, -.35, u), lerp(-3.6, -2.2, ease(u)), lerp(.5, 1.0, u)), (-.55, 2.0, lerp(.1, .75, ease(u))), 21, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_knock(S, T):
    """Does a star have a door? He tries the knocker with one claw; the door opens by itself: a blaze of gold falls across his face."""
    O.space()
    st = O.stars(500, 72)
    SR = O.Star((1.6, 11.6, .6), 9.0, face=False, es=.50, flames=0)
    E, H = O.star_door()
    E.location = (.12, 1.5, 0)
    K.prim("cube", "gl", O.AMB(1.6), None, loc=(.12, 1.62, .92), scale=(.42, .01, .90), size=2)
    l = K.light("AREA", (.12, 1.45, 1.0), 0, (1, .60, .20), .8, (-.3, 0, 1))
    b = O.burghi()
    O.key(.6, (-.2, .9, 1.0))

    def anim(t, lt, u):
        st(t)
        SR.set(t)
        kn = abs(math.sin(9 * lt)) if u < .55 else 0
        o_ = ease(seg(u, .60, .88))
        H.rotation_euler.z = -1.75 * o_
        l.data.energy = 150 * o_
        bu(T, t, lt, b, -.38, .95 - .15 * o_, lerp(PI - .75, 1.0, ease(seg(u, .05, .25)) * .6 + .4 * o_), z=.0, look=(.7, .1), wide=.4 + .6 * o_, brow=.4, tilt=.06, arms=(1.1, 1.75 + .35 * kn), blink=lt - .5)
        cam((lerp(-1.15, -.70, u), lerp(-1.1, -.95, u), lerp(1.45, 1.20, u)), (-.05, 1.3, lerp(1.12, 1.06, u)), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def drip(n, seed, col=(.62, .66, .60)):
    m = K.pbr("o_mel", col, .12, coat=1.)
    m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .9
    return [K.prim("uv_sphere", "drp", m, None, radius=1., segments=22, ring_count=16) for _ in range(n)]


def s_melt(S, T):
    """Fresh air! I am only melting a little. Inside the furnace: he breathes in with arms wide; his ears hang, solder drips from his elbows; the head sinks to one side."""
    SR = O.core(.34, 1., (0, .5, 1))
    K.prim("cube", "pl", O.WOOD(1), None, loc=(0, .5, -.04), scale=(1.3, .8, .04), size=2, bevel=.01)
    b = O.burghi()
    D_ = drip(14, 1)
    q = np.random.default_rng(2).random((14, 3))
    HZ = W.Dots(200, (1, .62, .16), 2.5, "o_sp")
    r = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        SR.set(t, glow=1 + .15 * math.sin(2 * t))
        k = ease(seg(u, .30, .95))
        a = (r[:, 0] + .25 * t) % 1
        HZ.set(np.column_stack([5 * (r[:, 1] - .5), 3.5 * r[:, 2] - .3, -.4 + 3.4 * a]), .012 * r[:, 3] * np.sin(PI * a))
        bu(T, t, lt, b, 0, .45, .12 * math.sin(1.5 * lt), z=-.05 * k, look=(0, lerp(.5, -.2, k)), wide=lerp(.8, .2, k), brow=lerp(.8, -.5, k), tilt=.42 * k, nod=lerp(-.12, .06, k), arms=(lerp(2.5, .9, k), lerp(2.5, .9, k)), blink=lt - .8)
        B_, H = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
        s0 = H.scale.copy()
        H.scale = (1 + .07 * k, 1 + .05 * k, 1 - .12 * k)
        bpy.context.view_layer.update()
        for i, o in enumerate(D_):
            P = (O.claw(-1), O.claw(1), H.matrix_world @ Vector((.33, -.05, .10)), H.matrix_world @ Vector((-.33, -.05, .10)))[i % 4]
            f = (q[i][0] + (.8 + .3 * q[i][1]) * lt) % 1
            g_ = max(0, f - .35) / .65
            sz = .020 * min(1, f / .3)
            o.location = P + Vector((.03 * (q[i][2] - .5), -.03, -.05 - 1.1 * g_ * g_))
            o.scale = (sz, sz, sz * (1.5 + g_))
            o.hide_render = u < .25 or o.location.z < .02
        cam((lerp(.40, -.20, u), lerp(-1.55, -1.30, u), lerp(1.0, 1.15, u)), (0, .4, lerp(1.10, 1.04, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def frame(par=None):
    """The free standing door that the two push at: it stands in the plane x = 0."""
    E = K.empty("fd", (0, 0, 0), par)
    H = K.empty("fdh", (0, .52, 0), E)
    K.prim("cube", "fd", O.EMER(), H, loc=(0, -.52, 1.0), scale=(.045, .50, .98), size=2, bevel=.012)
    for z in (.52, 1.42):
        for x in (-.05, .05):
            K.prim("cube", "fd", mat("o_e2", (.010, .10, .055), .4, coat=.5), H, loc=(x, -.52, z), scale=(.006, .34, .34), size=2, bevel=.004)
            K.prim("cube", "fd", O.EMER(), H, loc=(x * 1.12, -.52, z), scale=(.008, .27, .27), size=2, bevel=.01)
    for y in (-.62, .62):
        K.prim("cube", "fd", O.WOOD(0), E, loc=(0, y, 1.05), scale=(.09, .085, 1.06), size=2, bevel=.012)
    K.prim("cube", "fd", O.WOOD(0), E, loc=(0, 0, 2.12), scale=(.10, .72, .08), size=2, bevel=.012)
    for z in (.35, 1.65):
        K.prim("cylinder", "fd", O.BRASS(), E, loc=(0, .53, z), radius=.03, depth=.18, vertices=20)
    return E, H


def pair(sep=.98):
    F, H = frame()
    A1 = O.Porter("stone", (-sep, 0, 0), PI / 2, 1.)
    A2 = O.Porter("fire", (sep, 0, 0), -PI / 2, 1.)
    return F, H, A1, A2


def floor_(seed=1):
    K.prim("cylinder", "gf", mat("o_gf", (.34, .15, .03), .55, bump=.7, bscale=8, coat=.3), None, loc=(0, 1, -.06), radius=6, depth=.12, vertices=90)
    q = random.Random(seed)
    for i in range(14):
        a = q.uniform(.1, PI - .1)
        r = q.uniform(3.4, 5.6)
        K.prim("cylinder", "gp", mat("o_gp", (.50, .24, .05), .6, bump=1., bscale=6), None, loc=(r * math.cos(a), 1 + r * math.sin(a), .9), radius=q.uniform(.10, .22), depth=q.uniform(1.8, 4.5), vertices=8)


def s_battle(S, T):
    """In every star there is a battle. The two and the door, seen from high up like a wrestling ring; we swing down to them."""
    SR = O.core(.26, 1., (0, 0, 1))
    floor_()
    F, H, P1, P2 = pair()
    for r in (2.0, 2.15):
        K.prim("torus", "rg", O.IVOR(), None, loc=(0, 0, .005), major_radius=r, minor_radius=.018, major_segments=110)

    def anim(t, lt, u):
        SR.set(t)
        d = .05 * math.sin(3.1 * lt)
        F.location.x = d
        P1.E.location.x, P2.E.location.x = -.98 + d, .98 + d
        P1.set(t, .04 + d, (0, 0), .2, 1)
        P2.set(t, .04 - d, (0, 0), .2, 1)
        a = lerp(-1.1, -.35, ease(u))
        cam((3.6 * math.sin(a), -3.6 * math.cos(a) + .2, lerp(3.4, 1.5, ease(u))), (0, 0, 1.05), 21, roll=lerp(.08, -.02, u))
        return {}
    return anim


def s_weight(S, T):
    """Its weight presses inward... The stone porter from the front, over the edge of the door: cheeks against the wood, more stones fall on his back and make him heavier."""
    SR = O.core(.26, 1., (0, 0, 1))
    floor_(2)
    P1 = O.Porter("stone", (.10, .85, 0), -.22, 1.05)
    L = O.boulders(16, 5, (.06, .15))
    q = np.random.default_rng(9).random((16, 3))

    def anim(t, lt, u):
        SR.set(t)
        P1.set(t, .10 + .08 * u, (-.1, -.1), .3, 1 + .05 * u, lt - .8, brow=1.3)
        for (o, r), p in zip(L, q):
            a = max(0, lt * .9 - 1.2 * p[0])
            z_ = 3.6 - 3.2 * a * a
            top = 1.98 + .10 * p[1]
            o.location = (.10 + .75 * (p[2] - .5) + (0 if z_ > top else 1.6 * (p[2] - .5) * (a - .7)), .95 + .3 * p[1], z_ if z_ > top else max(.05, top - 3.5 * max(0, a - .70) ** 2 * 1.4 + .25 * max(0, a - .7)))
            o.rotation_euler = (3 * a, 5 * a * p[1], 0)
        cam((lerp(-.75, .30, u), lerp(-1.65, -1.35, u), lerp(.85, 1.15, u)), (.05, .6, 1.42), 22, roll=lerp(-.07, .05, u) + .005 * math.sin(40 * lt))
        return {}
    return anim


def s_fire(S, T):
    """And its fire pushes outward! The other side of the same door: the fire porter, sparks from the soles; Burghi cheers behind him with two little flags of green."""
    SR = O.core(.24, .8, (0, 0, 1))
    floor_(3)
    P2 = O.Porter("fire", (.30, .95, 0), .25, 1.05)
    K.light("POINT", (.3, .2, 1.5), 40, (1, .48, .10), .4)
    b = O.burghi()
    FG = []
    for s in (-1, 1):
        E = K.empty("flg", (0, 0, 0))
        K.prim("cylinder", "fg", O.WOOD(2), E, loc=(0, 0, .14), radius=.008, depth=.36, vertices=12)
        o = K.mesh("fg", [(.02 * i, .02 * math.sin(i), .20 + .11 * j) for i in range(9) for j in range(2)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(8)], O.EMER(), E)
        FG.append((E, s))
    D_ = W.Dots(150, (1, .62, .16), 3., "o_sp")
    q = np.random.default_rng(4).random((150, 4))

    def anim(t, lt, u):
        SR.set(t)
        P2.set(t, .10 + .07 * math.sin(5 * lt), (0, 0), .5, 1.05, lt - 1.1, brow=1.2)
        a = (q[:, 0] + 1.4 * lt) % 1
        D_.set(np.column_stack([.30 + .55 * (q[:, 1] - .5) + .5 * a * (q[:, 2] - .5), 1.0 + 1.2 * a, .05 + .9 * a * q[:, 3] - .5 * a * a]), .013 * (1 - a))
        bu(T, t, lt, b, -.78, 1.35, .35, z=.05 * abs(math.sin(7 * lt)), look=(.5, .1), wide=.8, brow=.8, tilt=.08 * math.sin(7 * lt), arms=(2.4 + .4 * math.sin(14 * lt), 2.4 - .4 * math.sin(14 * lt)), blink=lt - .6)
        bpy.context.view_layer.update()
        for E, s in FG:
            E.location, E.rotation_euler = O.claw(s), (0, s * .2 + .5 * math.sin(14 * lt), 0 if s > 0 else PI)
        cam((lerp(.75, -.25, u), lerp(-1.55, -1.75, u), lerp(1.45, 1.10, u)), (-.06, .7, 1.28), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_years(S, T):
    """For millions of years nobody wins. The same push from the side; the beard of moss grows, a spider's web hangs from the door frame to an elbow, a small bird has built a nest on the stone head; only the two still tremble."""
    SR = O.core(.24, 1., (0, 0, 1))
    floor_(4)
    F, H, P1, P2 = pair()
    v, f = [], []
    n, m = 11, 8
    for j in range(1, m + 1):
        for i in range(n):
            a = -PI / 2 * i / (n - 1)
            v.append((-.09 - .62 * (j / m) * math.cos(a) * (1 - .06 * (i % 2)), -.55, 2.02 + .55 * (j / m) * math.sin(a) * (1 - .06 * (i % 2))))
    wm = mat("o_wb", (.90, .84, .62), .5)
    for j in range(m):
        K.tube("wb", v[j * n:(j + 1) * n], .0035, wm)
    for i in range(0, n):
        K.tube("wb", [(-.09, -.55, 2.02), v[(m - 1) * n + i]], .003, wm)
    NS = K.empty("nst", (0, .02, 2.0), P1.B)
    q = random.Random(5)
    for i in range(46):
        a, r = q.uniform(0, 6.28), q.uniform(.10, .15)
        K.tube("ns", [(r * math.cos(a), r * math.sin(a), q.uniform(0, .07)), (r * 1.1 * math.cos(a + .5), r * 1.1 * math.sin(a + .5), q.uniform(.02, .09)), (r * math.cos(a + 1.), r * math.sin(a + 1.), q.uniform(0, .07))], .006, O.WOOD(i % 3), NS)
    WB = __import__("wire").bird((0, 0, .03), .62, (.86, .42, .04), 3)
    BE = WB[0] if isinstance(WB, tuple) else (WB if hasattr(WB, "location") else WB.E)
    BE.parent = NS

    def anim(t, lt, u):
        SR.set(t)
        d = .02 * math.sin(4 * lt)
        F.location.x = 0
        P1.E.location.x, P2.E.location.x = -.98 + d, .98 + d
        P1.set(t, .04 + d, (0, 0), -.1, 1, lt - .7)
        P2.set(t, .04 - d, (0, 0), -.1, 1, lt - 1.2)
        BE.rotation_euler = (0, .15 * math.sin(6 * lt), .9 * math.sin(1.2 * lt))
        cam((lerp(-1.25, -.35, u), lerp(-2.5, -2.05, u), lerp(1.95, 1.45, u)), (lerp(-.50, .0, u), 0, lerp(1.72, 1.30, u)), 21, roll=lerp(-.05, .03, u))
        return {}
    return anim


def stove():
    """The iron stove of the star. Returns (place, light, fire set)."""
    E = K.empty("stv", (0, 0, 0))
    ir = mat("o_ir", (.030, .034, .028), .55, bump=.5, bscale=20, coat=.2)
    K.prim("cube", "sv", ir, E, loc=(0, .30, .55), scale=(.42, .30, .42), size=2, bevel=.05)
    for s in (-1, 1):
        for y in (.08, .52):
            K.prim("cylinder", "sv", ir, E, loc=(s * .34, y, .07), radius=.04, depth=.16, vertices=16)
    K.prim("cube", "sv", O.BRASS(), E, loc=(0, .30, .99), scale=(.45, .33, .02), size=2, bevel=.01)
    K.prim("cylinder", "sv", ir, E, loc=(.20, .40, 1.9), radius=.09, depth=1.8, vertices=30)
    fm = K.pbr("o_sf", (1, .40, .03), .5, emit=(1, .36, .02), es=2.4)
    K.prim("cube", "sv", fm, E, loc=(0, -.005, .52), scale=(.27, .006, .20), size=2)
    for i in range(5):
        K.prim("cylinder", "sv", ir, E, loc=(-.20 + .10 * i, -.03, .52), radius=.012, depth=.42, vertices=12)
    F_ = []
    for i in range(7):
        e = K.empty("svf", (-.21 + .07 * i, -.012, .34), E)
        K.tube("sv", [(0, 0, 0), (.02, 0, .10), (-.012, 0, .20), (.01, 0, .29)], .040, K.pbr("o_sg", (1, .74, .24), .5, emit=(1, .70, .20), es=3.2), e, [1, .9, .5, .05])
        F_.append(e)
    l = K.light("POINT", (0, -.35, .55), 40, (1, .50, .12), .15)

    def st(t, k=1.):
        fm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.4 * k
        for i, e in enumerate(F_):
            e.scale = (1, 1, max(.001, k * (1 + .3 * math.sin(11 * t + 2 * i))))
        l.data.energy = 40 * k * (1 + .1 * math.sin(17 * t))
    return E, l, st


def logs(P, r=.055, L=.42):
    O_ = []
    for x, y, z, a in P:
        E = K.empty("log", (x, y, z))
        E.rotation_euler.z = a
        K.prim("cylinder", "lg", O.WOOD(2), E, rot=(PI / 2, 0, 0), radius=r, depth=L, vertices=22, bevel=.006)
        for s in (-1, 1):
            K.prim("cylinder", "lg", mat("o_lc", (.66, .42, .18), .8, bump=.5, bscale=30), E, loc=(0, s * L / 2, 0), rot=(PI / 2, 0, 0), radius=r * .92, depth=.006, vertices=22)
        O_.append(E)
    return O_


def s_log(S, T):
    """Until the fuel ends. The stove behind the door; Burghi counts the wood pile: three, two, one; the last log goes in; the chalk marks on the wall are full."""
    SR = O.core(.20, .8, (0, 0, .8))
    floor_(5)
    E, l, st = stove()
    E.location, E.rotation_euler.z = (.55, .75, 0), -.15
    LG = logs([(-.95, .85, .06, .1), (-.80, .80, .06, -.1), (-.87, .82, .165, .05)])
    b = O.burghi()

    def anim(t, lt, u):
        SR.set(t, glow=1 - .3 * u)
        k = ease(seg(u, .35, .75))
        f = ease(seg(u, .0, .30))
        bu(T, t, lt, b, lerp(-.55, .02, k), lerp(.62, .32, k), lerp(-.8, .8 + PI / 2 - .3, ease(seg(u, .25, .5))), z=0, look=(.4, -.5), wide=.4, brow=-.2, tilt=.06 * math.sin(3 * lt), nod=.12, arms=(1.6, 1.6), blink=lt - .7)
        bpy.context.view_layer.update()
        q = (O.claw(-1) + O.claw(1)) / 2 + Vector((0, 0, .04))
        h = seg(u, .75, .92)
        for i, o in enumerate(LG):
            o.hide_render = i < 2 and u > (.10, .22)[i]
        LG[2].location = Vector((-.87, .82, .165)).lerp(q, ease(seg(u, .18, .32))).lerp(Vector((.50, .60, .52)), h)
        LG[2].rotation_euler.z = lerp(.05, PI / 2, ease(seg(u, .18, .4))) - h * 1.4
        LG[2].hide_render = h >= 1
        st(t, .75 + .5 * (h >= 1) - .3 * f)
        cam((lerp(-.75, .15, ease(u)), lerp(-1.75, -1.5, u), lerp(1.25, 1.0, u)), (lerp(-.35, .22, ease(u)), .5, lerp(.70, .78, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_empty(S, T):
    """And if the fuel is gone? From inside the empty wood basket: he looks in, turns his face, one splinter falls out of his claw."""
    SR = O.core(.22, 1., (0, 0, 1))
    n = 44
    m1, m2 = mat("o_wk", (.52, .30, .09), .8, bump=.6, bscale=30), mat("o_wk2", (.34, .18, .05), .8, bump=.6, bscale=30)
    for j in range(9):
        r, z = .46 + .035 * j, .05 + .085 * j
        K.tube("wk", [((r + .018 * (-1) ** (i + j)) * math.cos(2 * PI * i / n), (r + .018 * (-1) ** (i + j)) * math.sin(2 * PI * i / n), z) for i in range(n + 1)], .040, m1 if j % 2 else m2)
    K.prim("cylinder", "wk", m2, None, loc=(0, 0, 0), radius=.50, depth=.03, vertices=60)
    q = random.Random(1)
    for i in range(16):
        a, r = q.uniform(0, 6.28), .42 * q.random()
        K.prim("cube", "ch", O.WOOD(i % 3), None, loc=(r * math.cos(a), r * math.sin(a), .025), rot=(0, 0, q.uniform(0, 3)), scale=(q.uniform(.02, .05), .008, .005), size=2)
    b = O.burghi()
    CH = K.prim("cube", "ch", O.WOOD(0), None, scale=(.045, .010, .006), size=2)

    def anim(t, lt, u):
        SR.set(t, glow=.8)
        bu(T, t, lt, b, .05, .92, 0, z=-.10, look=(.1 * math.sin(3 * lt), -.7), wide=.9, brow=-.5, tilt=.22 * math.sin(1.6 * lt), nod=.62, arms=(1.7, 1.7), blink=lt - 1.0)
        a = max(0, lt - 1.0)
        CH.location, CH.rotation_euler = (.16 + .03 * math.sin(9 * a), .06, max(.03, 1.0 - 1.4 * a * a)), (3 * a, 5 * a, 2 * a)
        cam((lerp(-.10, .12, u), lerp(-.30, -.22, u), .10), (.02, .42, 1.02), 15, roll=lerp(-.18, .14, u))
        return {}
    return anim


def s_cough(S, T):
    """The fire coughs, once, twice, and shrinks: the big porter becomes a match flame; the stone one opens his eyes wide: nobody pushes back."""
    SR = O.core(.24, 1., (0, 0, 1))
    floor_(4)
    F, H, P1, P2 = pair()
    SM = W.Dots(70, (.60, .50, .32), .08, "o_smk")
    q = np.random.default_rng(6).random((70, 4))

    def anim(t, lt, u):
        c = math.exp(-((u - .22) / .05) ** 2) + math.exp(-((u - .45) / .05) ** 2)
        k = ease(seg(u, .50, .90))
        SR.set(t, glow=1 - .6 * k)
        P1.set(t, .05 + .10 * k, (0, 0), lerp(0, 1, seg(u, .75, .85)), 1, 9, brow=lerp(1, -1, seg(u, .7, .85)))
        P2.set(t, .04 - .30 * c, (0, .2 * c), .6 * c + .8 * k, lerp(1, .16, k) * (1 + .06 * c), 9, brow=lerp(.8, -1.2, k))
        P2.E.location.x = lerp(.98, .62, k)
        a = np.clip((u - .16 - .23 * (q[:, 0] > .5)) * 3.2 - .3 * q[:, 3], 0, 1)
        SM.set(np.column_stack([.55 - .1 * a + .5 * a * (q[:, 1] - .5), -.30 - .3 * a, 1.55 + .8 * a + .4 * a * (q[:, 2] - .5)]), .10 * np.sin(PI * a) * (.3 + .6 * q[:, 3]))
        cam((lerp(.10, .45, u), lerp(-3.3, -2.3, ease(u)), lerp(1.45, 1.05, ease(u))), (lerp(.15, .20, u), 0, lerp(1.22, 1.02, ease(u))), 21, roll=lerp(.04, -.06, u))
        return {}
    return anim


def s_hold(S, T):
    """Hold on to me. The floor leans; the door swings open the wrong way and a stone shoulder comes through; Ziad has one arm round the frame and the other round Burghi; everything slides."""
    SR = O.core(.16, .9, (0, 0, 1))
    floor_(6)
    G = K.empty("all", (0, 0, 0))
    F, H = frame(G)
    F.location, F.rotation_euler.z = (.62, 1.0, 0), PI / 2 - .35
    P1 = O.Porter("stone", (.72, 2.3, 0), .10, 1.05)
    z, b = O.ziad(), O.burghi()
    L = O.boulders(26, 7, (.03, .10))
    q = np.random.default_rng(3).random((26, 3))

    def anim(t, lt, u):
        SR.set(t, glow=.7 - .3 * u)
        k = ease(seg(u, .1, .9))
        H.rotation_euler.z = -1.6 * ease(seg(u, .0, .4))
        P1.set(t, .15, (-.3, 0), .8, 1, 9, brow=.6)
        P1.E.location.y = lerp(2.5, 1.9, k)
        z.location, z.rotation_euler = (-.05, .55, 0), (0, .10 + .05 * math.sin(5 * lt), .10)
        zi(T, t, z, (.50, -.05, 1.42, .1, .2), (-.30, -.19, .98, 1.05, .35), .95, yaw=-.15, pitch=.05, brows=.2, lids=.4, blink=lt - .9)
        bu(T, t, lt, b, -.52, .32, .35, z=.04 + .02 * math.sin(20 * lt), look=(.6, .4), wide=1, brow=-.9, tilt=-.10 + .04 * math.sin(15 * lt), arms=(1.4, 1.9), blink=9)
        for (o, r), p in zip(L, q):
            a = (p[0] + .7 * lt) % 1
            o.location = (1.8 - 4.2 * a, -.2 + 1.8 * p[1], .05 + .35 * abs(math.sin(9 * a + 6 * p[2])) * (1 - a))
            o.rotation_euler = (0, -12 * a, p[2] * 6)
        cam((lerp(.35, -.10, u), lerp(-1.95, -1.65, u), lerp(1.25, 1.10, u)), (-.02, .6, 1.10), 20, roll=lerp(.02, .24, k) + .008 * math.sin(38 * lt))
        return {}
    return anim


def s_edge(S, T):
    """Why? What will happen to us? The floor plate has broken off; under Burghi's wheel is only the dark shaft with the small heart of iron far below; he looks down, then at us."""
    SR = O.core(.13, .9, (0, .5, 1))
    m = mat("o_gf", (.34, .15, .03), .55, bump=.7, bscale=8, coat=.3)
    n = 40
    q = random.Random(4)
    P = [((.95 + q.uniform(-.12, .12)) * math.cos(2 * PI * i / n), .55 + (.62 + q.uniform(-.10, .10)) * math.sin(2 * PI * i / n)) for i in range(n)]
    K.mesh("plt", [(x, y, 0) for x, y in P] + [(x * .8, .55 + (y - .55) * .8, -.30) for x, y in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, None, smooth=False)
    IR = K.prim("ico_sphere", "irn", mat("o_irn", (.10, .10, .085), .35, bump=.6, bscale=4, coat=.5), None, loc=(.3, 3.4, -5.2), subdivisions=5, radius=1.5)
    K.prim("torus", "irn", K.pbr("o_ir2", (1, .4, .04), .5, emit=(1, .34, .02), es=1.6), None, loc=(.3, 3.4, -5.2), rot=(.9, 0, 0), major_radius=1.75, minor_radius=.05, major_segments=90)
    b, z = O.burghi(), O.ziad()
    L = O.boulders(40, 9, (.05, .22))
    r = np.random.default_rng(5).random((40, 3))

    def anim(t, lt, u):
        SR.set(t, glow=.8)
        tl = .10 * math.sin(2.4 * lt) * (1 + u)
        bpy.data.objects["plt"].rotation_euler.y = tl if "plt" in bpy.data.objects else 0
        bu(T, t, lt, b, -.30, .42, .15, z=.02 - .30 * math.sin(-tl) * .3, look=(.2, lerp(-.9, .1, ease(seg(u, .35, .55)))), wide=1, brow=-1.0, tilt=tl * 1.5, nod=lerp(.32, 0, ease(seg(u, .35, .55))), arms=(2.0 + .4 * math.sin(12 * lt), 2.0 - .4 * math.sin(12 * lt)), blink=lt - 1.3)
        z.location, z.rotation_euler = (.42, .62, -.05 * tl), (0, tl, -.35)
        zi(T, t, z, (.52, -.12, 1.20, -.4, .1), (-.52, -.16, 1.24, -.4, .1), 1, yaw=.10, pitch=.18, brows=.6, lids=.4, blink=lt - .8)
        for (o, s_), p in zip(L, r):
            a = (p[0] + .5 * lt) % 1
            o.location = (7 * (p[1] - .5), 1.6 + 3.5 * p[2], 3.5 - 8 * a * a)
            o.rotation_euler = (4 * a, 3 * a, 0)
        cam((lerp(-.50, .35, u), lerp(-1.55, -1.75, u), lerp(2.35, 1.70, ease(u))), (.05, .7, lerp(.65, .95, ease(u))), 19, roll=lerp(-.14, .08, u))
        return {}
    return anim
