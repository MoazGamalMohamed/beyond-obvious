"""FILM 20, scene 6: the rain department.

Lines: 0 B we have reached the rain department! Everything is free! | 1 Z here Rankin almost drowned, and he was in the sky! | 2 B impossible! Where is the sea? | 3 Z the water came from every side, so he held his breath! (a wall of water; bubbles; the lift is an aquarium) | 4 B Ziad... there is a fish in my head |
5 Z and the lift throws him up, then lets him fall! | 6 B how many metres each time? | 7 Z up to 1800 metres! That is taller than five towers like Eiffel | 8 B my stomach stayed on the second floor! | 9 Z his too, for the poor man threw up | 10 B this is forbidden in the lift!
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
SOURCES = [(1, 1, "MiGFlug"), (3, 3, "MiGFlug"), (5, 5, "Time 1959"), (7, 7, "Time 1959"), (9, 9, "Time 1959")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_rain)), dict(t0=w(1) - .3, f=live(s_drown)), dict(t0=w(2) - .3, f=live(s_sea)), dict(t0=w(3) - .3, f=live(s_sides)), dict(t0=e(3) + .15, f=live(s_tank)), dict(t0=w(4) - .3, f=live(s_fish)),
            dict(t0=w(5) - .3, f=live(s_throw)), dict(t0=w(6) - .3, f=live(s_metres)), dict(t0=w(7) - .3, f=live(s_towers)), dict(t0=w(8) - .3, f=live(s_stomach)), dict(t0=w(9) - .3, f=live(s_sick)), dict(t0=w(10) - .3, f=live(s_rule))]


def wat(n, box, seed=1, r=(.010, .024), st=2.2, name="wdr"):
    """Rain drops of green glass. set(t, v, wind); negative v = rain that falls upwards."""
    return R.Drops(n, box, (.50, .86, .70), .22, r, st, seed, name)


def s_rain(S, T):
    """We have reached the rain department! Everything is free! The cage door opens on a hall of hanging shining strings of water; Burghi in his little hat and a rubber ring sweeps in with a shopping basket, fills it."""
    A.air("cell", 1.2)
    I.floor("storm", 41, flat=3.)
    I.bank([(-4.2, 5, 1.2, 2.), (4.4, 5.4, 1.4, 2.2), (.4, 7.5, 2.0, 2.4)], "storm", 4)
    D1 = wat(420, ((-3.4, 3.4), (1.5, 5.5), (0, 4.2)), 2)
    b = I.burghi()
    RI = K.empty("ri", (0, 0, .10), bpy.data.objects["b_body"])
    for i in range(8):
        a0 = i * PI / 4
        K.tube("ri", [(.37 * math.cos(a0 + PI / 4 * j / 4), .37 * math.sin(a0 + PI / 4 * j / 4), 0) for j in range(5)], .085, I.SAFF() if i % 2 else I.SILK(), RI)
    BK = K.empty("bk", (0, 0, 0))
    V.lathe("bk", [(0, 0), (.17, 0), (.24, .20), (.25, .21), (.235, .20), (.16, .015)], I.GOLD(), BK, n=50)
    K.tube("bk", [(-.24, 0, .20), (-.16, 0, .38), (0, 0, .44), (.16, 0, .38), (.24, 0, .20)], .014, I.GOLD(), BK)
    WT = V.lathe("bw", [(0, 0), (.21, 0), (.212, -.01)], K.pbr("t_wt", (.10, .45, .32), .03, coat=1.), BK, n=50)
    SP = wat(120, ((-.2, .2), (-.2, .2), (.0, 1.4)), 5, (.008, .016), 1.6, "sp6")
    I.key(1.3, (0, .7, 1.))

    def anim(t, lt, u):
        D1.set(lt, 4.5, .1)
        s = math.sin(lt * 4.5)
        x = lerp(-1.4, .0, ease(seg(u, 0, .4)))
        sp = 2 * PI * ease(seg(u, .55, .85))
        bu(T, t, lt, b, x - .08, .80, .25 + sp, z=.03 + .04 * abs(s), look=(.3 * s, .3), wide=.8, brow=1., nod=-.06, tilt=.10 * s, arms=(1.5 + .4 * s, 1.9), blink=lt - 1.6)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        BK.location = hd + Vector((0, -.02, -.44))
        BK.rotation_euler = (.12 * s, .10 * s, 0)
        f = seg(u, .25, .8)
        WT.location.z, WT.scale = .02 + .17 * f, (.74 + .33 * f,) * 2 + (1,)
        P = SP.pos(lt, 3.2)
        P[:, 0] = P[:, 0] * .8 + hd.x
        P[:, 1] = P[:, 1] * .8 + hd.y - .02
        P[:, 2] = P[:, 2] + hd.z - .40
        SP.set(lt, P=P)
        cam((lerp(1.4, -.35, ease(u)), lerp(-2.4, -1.9, u), lerp(1.35, 1.12, u)), (lerp(-.25, .05, u), .8, lerp(1.0, 1.05, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def pool_box(par, x=1.1, y=1.0, z0=.0, z1=2.4):
    """A glass wall of water with a moving top; returns set(level, t)."""
    m = K.pbr("t_aq", (.06, .34, .24), .02, coat=1., alpha=.12)
    N = 26
    X, Y = np.meshgrid(np.linspace(-1, 1, N), np.linspace(-1, 1, N))
    o = M.sheet("aq", N, N, lambda a, c: (0, 0, 0), K.pbr("t_aw", (.10, .46, .33), .02, coat=1., alpha=.40), par)
    r = K.prim("cylinder", "aq", m, par, radius=1., depth=1., vertices=90)
    o.visible_shadow = r.visible_shadow = False

    def f(h, t, k=1.):
        rr = np.sqrt(np.maximum(1e-6, X ** 2 + Y ** 2))
        sc = np.minimum(1, 1 / np.maximum(rr, 1e-6) * np.maximum(np.abs(X), np.abs(Y)))
        A.put(o, np.column_stack([(X * sc * x).ravel(), (Y * sc * x).ravel(), (z0 + h + .035 * k * np.sin(X * 6 + t * 5) + .03 * k * np.cos(Y * 5 - t * 4)).ravel()]))
        r.scale = (x, x, max(h, 1e-3))
        r.location = (0, 0, z0 + h / 2)
    return f


def s_drown(S, T):
    """Here Rankin almost drowned, and he was in the sky! Ziad under an umbrella that is no use, for the drops come from below too; behind him the pilot hangs in the middle of a hanging ball of water and paddles."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", r=6., seed=42, n=100, span=20)
    V.lathe("gf", [(0, -.03), (1.25, -.03), (1.3, 0), (1.25, .01), (0, .01)], I.CARP(), None, n=90).location = (-.2, .7, 0)
    z = I.ziad((-.55, .75, 0), .25)
    p = I.Pilot((1.05, 2.4, 0), -.2, .72)
    BL = K.prim("ico_sphere", "bl", K.pbr("t_bl", (.10, .50, .36), .02, coat=1., alpha=.30), None, subdivisions=6)
    BL.visible_shadow = False
    c0 = np.empty(len(BL.data.vertices) * 3, np.float32)
    BL.data.vertices.foreach_get("co", c0)
    c0 = c0.reshape(-1, 3)
    D1 = wat(260, ((-3, 3), (.0, 4), (-1, 4)), 2)
    D2 = wat(260, ((-3, 3), (.0, 4), (-1, 4)), 3, name="wd2")
    UM = I.Chute(None, .62, .12, 10, (0, 0, 0), 6)
    K.tube("us", [(0, 0, -.55), (0, 0, .0), (0, 0, .5)], .014, A.WOOD(), UM.E)
    BU = W.Dots(90, (.80, .96, .84), .3, "bub")
    q = np.random.default_rng(3).random((90, 4))
    I.key(1.25, (0, .8, 1.3))

    def anim(t, lt, u):
        SH.set(lt * 2)
        D1.set(lt, 4., .2)
        D2.set(lt, -3.4, .2)
        zc = 1.55 + .10 * math.sin(lt * 1.8)
        w = 1 + .07 * np.sin(c0[:, 0] * 4 + lt * 4) + .06 * np.sin(c0[:, 2] * 5 - lt * 5) + .05 * np.cos(c0[:, 1] * 4 + lt * 3)
        A.put(BL, c0 * w[:, None] * 1.02 + np.array([1.05, 2.4, zc]))
        p.E.location = (1.05, 2.4, zc - .70)
        p.E.rotation_euler = (.25 * math.sin(lt * 2), .16 * math.sin(lt * 1.7), -.35)
        a = lt * 6
        p.pose(t, ((-.40 - .12 * math.cos(a), -.25 - .1 * math.sin(a), 1.30 + .22 * math.sin(a)), (.40 + .12 * math.cos(a), -.25 + .1 * math.sin(a), 1.30 - .22 * math.sin(a))), .9, 7)
        p.look(-.6, .2, 1, .9)
        g = (q[:, 0] + lt * .8) % 1
        BU.set(np.column_stack([1.02 + .10 * np.sin(g * 9 + q[:, 1] * 6) + .16 * (q[:, 1] - .5), 2.22 + .16 * (q[:, 2] - .5), zc + .38 + .62 * g]), .020 * (.3 + q[:, 3]) * np.sin(g * PI) + 1e-5)
        s = math.sin(lt * 2.4)
        L = (.30, -.26, 1.22 + .02 * s, -.4, .9)
        zi(T, t, z, L, (-.42, -.24, 1.15 - .03 * s, -1.4, .2), ease(seg(u, .0, .10)), yaw=.35 - .3 * seg(u, .55, .7), brows=.8, blink=lt - 1.3)
        h = z.matrix_basis @ Vector((.28, -.30, 1.26 + .02 * s))
        UM.E.location, UM.E.rotation_euler = h + Vector((-.05, .02, .52)), (0, -.10 + .05 * s, 0)
        UM.set(1, lt, .4)
        cam((lerp(-1.1, .25, ease(u)), lerp(-2.0, -1.65, u), lerp(1.25, 1.45, u)), (.08, 1., lerp(1.35, 1.42, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sea(S, T):
    """Impossible! Where is the sea? Burghi in the open gate with a map, snorkel, one swim fin; he looks under the carpet: nothing but cloud; a tiny paper boat comes out of the wall and sails past on rain."""
    A.air("cell", 1.2)
    SH = I.Shaft("storm", seed=43)
    L_ = I.Lift(lamp=70)
    b = I.burghi()
    H = bpy.data.objects["b_head"]
    K.tube("sn", [(-.06, -.32, .11), (-.30, -.26, .06), (-.43, -.06, .16), (-.44, .0, .66)], .026, I.SAFF(), H)
    MP = M.sheet("mp", 16, 12, lambda a, c: (0, 0, 0), A.PAPER(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 16), np.linspace(-1, 1, 12))
    LS = [K.tube("ml", [(0, 0, 0)] * 6, .005, (I.RED, A.INK)[i % 2]()) for i in range(4)]
    BT = K.empty("bt", (0, 0, 0))
    pm = A.PAPER()
    K.mesh("bt", [(-.24, 0, .13), (.24, 0, .13), (0, -.09, .10), (0, .09, .10), (-.12, 0, 0), (.12, 0, 0), (0, 0, .30)], [(0, 4, 2), (4, 5, 2), (5, 1, 2), (0, 3, 4), (4, 3, 5), (5, 3, 1), (2, 6, 3)], pm, BT, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .006
    D1 = wat(240, ((-2.6, 2.6), (-1.6, 3), (0, 3.4)), 2, (.007, .014))
    I.key(1.1, (0, -.1, 1.1))

    def at(x, y, lt, d=0.):
        return Vector((-.12 + .24 * x, -.50 + .06 * math.sin(x * 5 + lt * 4) - .05 * abs(x) - d, .92 + .16 * y))

    def anim(t, lt, u):
        SH.set(lt * 3)
        D1.set(lt, 5., .1)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.12, .02, .12 * s, look=(.6 * math.sin(lt * 3), -.5 + .5 * seg(u, .6, .7)), wide=.9, brow=-.5, nod=.15, tilt=.10 * s, arms=(1.35 + .05 * s, 1.35 - .05 * s), blink=lt - 1.0)
        A.put(MP, [tuple(at(x, y, lt)) for x, y in zip(X.ravel(), Y.ravel())])
        for i, l in enumerate(LS):
            A.pts(l, [at(-.8 + .32 * j, .55 - .36 * i + .16 * math.sin(j * 1.7 + i * 2), lt, .010) for j in range(6)])
        BT.location = (lerp(2.0, -1.5, u), -.95, .66 + .06 * math.sin(lt * 5) - .10 * u)
        BT.rotation_euler = (.1 * s, .20 * math.sin(lt * 5 + 1), .15)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.5, -2.1, u), lerp(1.20, 1.32, u)), (.0, -.05, lerp(1.08, 1.14, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_sides(S, T):
    """The water came from every side, so he held his breath. The camera flies round the pilot under his silk; four rivers of rain hit him: from above, below, left, right; his cheeks are round like balls."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", r=6.2, seed=44, front=-9, n=120, span=20, k2="dark")
    p = I.Pilot((0, 0, .1))
    sk = mat("ms%.2f" % .62, (.62, .34, .18), .55, sss=.12)
    CK = [K.prim("uv_sphere", "ck", sk, p.H, loc=(s * .075, -.115, .075), radius=.06, segments=30, ring_count=20) for s in (-1, 1)]
    ch = I.Chute(None, 1.6, 2.1)
    n = 1500
    q = np.random.default_rng(4).random((n, 4))
    WA = W.Dots(n, (.50, .86, .70), .25, "wa6")
    WA.o.data.materials[0] = K.pbr("t_w6", (.36, .80, .62), .04, coat=1., emit=(.26, .80, .56), es=.22)
    dr = np.array([(0, 0, -1), (0, 0, 1), (1, .1, .05), (-1, .1, -.05)], float)
    k_ = (q[:, 0] * 4).astype(int)
    I.key(1.3, (0, 0, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 3)
        p.E.rotation_euler = (.10 * math.sin(lt * 5), .12 * math.sin(lt * 4), .10)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .8, 7)
        p.H.rotation_euler = (0, .06 * math.sin(lt * 9), .2 * math.sin(lt * 2))
        p.look(.5 * math.sin(lt * 5), 0, 1, 0)
        c = 1 + .10 * math.sin(lt * 8)
        for o in CK:
            o.scale = (c, c, c)
        p.M.scale = (.010, .012, .010)
        ch.E.location = (0, .05, 1.45)
        ch.set(1, lt, 1.2)
        g = (q[:, 1] + lt * 1.5) % 1
        d = dr[k_]
        s = lerp(-3.2, 3.2, 0) + (g[:, None] * 5.2 - 3.4) * 1.
        s = np.minimum(s, -.30)
        off = (q[:, 2:4] - .5) * .75
        o1 = np.where(np.abs(d[:, 2:3]) > .5, np.column_stack([off[:, 0], off[:, 1], 0 * g]), np.column_stack([0 * g, off[:, 0], off[:, 1]]))
        hit = np.clip((g - .60) / .4, 0, 1)
        bounce = (o1 * 5. + np.column_stack([0 * g, 0 * g - .6, 0 * g])) * hit[:, None]
        on = np.clip((u - .04 - .15 * k_) / .06, 0, 1)
        WA.set(np.array([0, -.05, 1.15]) + d * s + o1 + bounce, (.012 + .016 * q[:, 0]) * (1 - hit) * on + 1e-5)
        a = lerp(-1.0, .85, ease(u))
        cam((3.3 * math.sin(a), -3.3 * math.cos(a), lerp(.9, 1.5, u)), (0, 0, lerp(1.35, 1.62, u)), 23, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_tank(S, T):
    """A wall of water; the brass cage fills up in a second like a glass: Ziad and Burghi in it, cheeks round, hat afloat, eyes meet."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", seed=45, r=5.6)
    L_ = I.Lift(lamp=70)
    b = I.burghi()
    z = I.ziad((.44, .05, 0), -.15)
    AQ = pool_box(None, 1.20, z0=.02)
    HT = bpy.data.objects["phat"]
    HT.parent = None
    BU = Q.bubbles(70, ((-.95, .95), (-.7, .7), (.05, 2.3)), 4, .8)
    D1 = wat(500, ((-1.2, 1.2), (-1.0, 1.0), (.0, 3.4)), 2, (.012, .030), 2.4)
    I.key(1.15, (0, 0, 1.3))

    def anim(t, lt, u):
        SH.set(lt * 2.5)
        h = lerp(.02, 2.05, ease(seg(u, .08, .55)))
        AQ(h, lt, 1.6)
        D1.set(lt, 7., 0, 1 - seg(u, .5, .62) * .999)
        BU(lt)
        fl = .12 * seg(u, .4, .8)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.42, -.05, .25, z=fl + .03 * s, look=(.8, .2), wide=1.2, brow=-.8, tilt=.12 * s, arms=(1.6 + .4 * s, 1.6 - .4 * s), blink=lt - 2.)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world.translation
        HT.location = Vector((hd.x + .06, hd.y, max(hd.z + .40, h + .02) if h > 1.4 else hd.z + .40))
        HT.rotation_euler = (.12 * s, .15 * math.sin(lt * 2.3), 0)
        z.location.z = fl
        zi(T, t, z, (.50, -.15, 1.35 + .16 * s, -1.4, .15), (-.46, -.15, 1.35 - .16 * s, -1.4, .15), ease(seg(u, .10, .4)), yaw=-.40, brows=.9, blink=lt - 1.4)
        cam((lerp(.8, -.3, ease(u)), lerp(-2.9, -2.6, u), lerp(1.55, 1.35, u)), (0, 0, lerp(1.0, 1.28, u)), 23, roll=lerp(.05, -.06, u))
        return {}
    return anim


def fish(par=None, s=1.):
    """A small amber fish; swims to -x. Returns E, tail."""
    E = K.empty("fi", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("t_fs", (.80, .16, .005), .4, coat=.6, emit=(1, .16, .004), es=.12)
    K.prim("uv_sphere", "fi", m, E, scale=(.135, .055, .085), segments=40, ring_count=24)
    TL = K.empty("ft", (.12, 0, 0), E)
    K.mesh("ft", [(0, 0, 0), (.12, 0, .085), (.085, 0, 0), (.12, 0, -.085)], [(0, 1, 2), (0, 2, 3)], m, TL).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.mesh("ft", [(-.04, 0, .075), (.05, 0, .14), (.07, 0, .06)], [(0, 1, 2)], m, E).modifiers.new("s", "SOLIDIFY").thickness = .012
    for q in (-1, 1):
        K.prim("uv_sphere", "fe", A.CREAM(), E, loc=(-.075, q * .042, .022), radius=.024, segments=20, ring_count=12)
        K.prim("uv_sphere", "fe", A.BLACK(), E, loc=(-.084, q * .060, .024), radius=.011, segments=16, ring_count=10)
    return E, TL


def s_fish(S, T):
    """Ziad... there is a fish in my head. Close: Burghi's glass eyes have become two aquariums; an amber fish swims through one and comes out in the other; water drips from the slot of his screw."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", seed=46)
    L_ = I.Lift(lamp=60)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    HT = I.pillbox(H)
    HT.location, HT.rotation_euler = (.16, .0, .385), (-.05, .5, 0)
    F, TL = fish(None, .74)
    GL = []
    for s in (-1, 1):
        g = K.prim("uv_sphere", "gg", K.pbr("t_gg", (.20, .70, .52), .02, coat=1., alpha=.24), H, scale=(.185, .13, .205), segments=60, ring_count=36)
        g.visible_shadow = False
        GL.append((g, s))
    DP = wat(16, ((-.3, .3), (-.3, .0), (.5, 1.5)), 7, (.012, .020), 1.7, "dp6")
    I.key(1.2, (0, -.1, 1.2))

    def anim(t, lt, u):
        SH.set(lt * 2.5)
        DP.set(lt, 2.)
        s = math.sin(lt * 3)
        c = (lt * .42) % 1
        bu(T, t, lt, b, 0, .0, .06 * s, look=(lerp(.9, -.9, c), .1 * s), wide=1.1, brow=-.9, nod=-.02, tilt=.10 * math.sin(lt * 2.3), arms=(.8 + .2 * s, 1.9 * seg(u, .5, .6) + .7 * (1 - seg(u, .5, .6))), blink=9)
        bpy.context.view_layer.update()
        for g, q in GL:
            e = bpy.data.objects["b_eye.%d" % q]
            g.location = H.matrix_world.inverted() @ e.matrix_world.translation + Vector((0, -.03, 0))
        x = lerp(.36, -.36, c)
        F.location = H.matrix_world @ Vector((x, -.455 + .0, .27 + .05 * math.sin(lt * 5)))
        F.rotation_euler = (0, .12 * math.sin(lt * 5 + 1), -.55 * x / .36)
        TL.rotation_euler.z = .6 * math.sin(lt * 16)
        cam((lerp(.8, -.25, ease(u)), lerp(-1.75, -1.30, u), lerp(1.40, 1.22, u)), (0, -.05, lerp(1.10, 1.16, u)), 25, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_throw(S, T):
    """The lift throws him up, then lets him fall. A brass racket of cloud: a long hall seen from the side; the pilot shoots up along a ruler of amber lights, stops, waves, drops, is thrown again."""
    A.air("cell", 1.1)
    SH = I.Shaft("storm", r=9., seed=47, front=-9, n=130, span=26, size=(1.6, 3.0), k2="dark")
    p = I.Pilot((0, 0, 0), s=1.05)
    ch = I.Chute(None, 1.5, 1.8)
    WM = I.warm(1500, ((-1.6, 1.6), (-1.0, 2.0), (-6, 8)), 5, r=(.014, .034))
    RL = K.empty("rl", (2.4, .6, 0))
    K.prim("cube", "rl", I.GOLD(), RL, loc=(0, 0, .8), scale=(.10, .05, 6.4), size=2, bevel=.02)
    for i in range(27):
        K.prim("cube", "rl", I.RED() if i % 5 == 0 else A.INK(), RL, loc=(-.18, -.03, -5.6 + .48 * i), scale=(.16 if i % 5 == 0 else .09, .02, .02), size=2)
    I.key(1.2, (0, 0, 1.4))
    K.light("AREA", (-3, -4, 3), 300, (1, .74, .40), 4, (0, 0, 1)).visible_glossy = False

    def anim(t, lt, u):
        c = u * 2.1 % 1
        q = ease(c / .52) if c < .52 else 1 - ((c - .52) / .48) ** 2
        z0 = lerp(-3.8, 3.0, q)
        up = c < .52
        SH.set(lt * .6)
        WM(lt, 6., 0, 1. if up else .35)
        p.E.location = (0, 0, z0)
        p.E.rotation_euler = (.12 * math.sin(lt * 5), .22 * math.sin(lt * 3), .30)
        p.pose(t, ((-.28, 0, 1.78), (.28, 0, 1.78)), 1., 9)
        p.look(0, .8 if up else -.9, 1, .8)
        ch.E.location = (0, .05, z0 + 1.45)
        ch.E.rotation_euler = (0, .16 * math.sin(lt * 3), 0)
        ch.set(1.12 if up else lerp(1, .45, seg(c, .60, .85)), lt, 1.2, -.4 if up else .1)
        cam((lerp(-2.4, 1.4, ease(u)), lerp(-8.6, -7.6, u), lerp(.2, 1.0, u)), (.5, 0, .9 + .36 * z0), 24, roll=lerp(-.09, .09, u))
        return {}
    return anim


def s_metres(S, T):
    """How many metres each time? Burghi has hooked a folding rule on his wheel; it snaps open, longer and longer, out of the roof; he hangs on it."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", seed=48, r=6.)
    b = I.burghi()
    V.lathe("gf", [(0, -.03), (1.25, -.03), (1.3, 0), (1.25, .01), (0, .01)], I.CARP(), None, n=90).location = (0, .4, 0)
    n = 13
    SG = []
    for i in range(n):
        o = K.empty("fr", (0, 0, 0))
        K.prim("cube", "fr", I.SAFF() if i % 2 else I.SILK(), o, loc=(0, 0, .22), scale=(.040, .010, .235), size=2, bevel=.006)
        for j in range(5):
            K.prim("cube", "fr", A.INK(), o, loc=(-.020, -.012, .06 + .08 * j), scale=(.018, .002, .004), size=2)
        K.prim("cylinder", "fr", I.GOLD(), o, rot=(PI / 2, 0, 0), radius=.022, depth=.036, vertices=24)
        SG.append(o)
    I.key(1.25, (0, .3, 1.2))

    def anim(t, lt, u):
        SH.set(lt * 4)
        s = math.sin(lt * 5)
        k = ease(seg(u, .10, .80))
        lift = .38 * ease(seg(u, .55, .85))
        bu(T, t, lt, b, -.12, .45, .15, z=.03 + lift, look=(.4, lerp(0, 1, k)), wide=1., brow=-.5, nod=-.25 * k, tilt=.10 * s, arms=(1.3 + .3 * s, 2.35), blink=lt - .8)
        bpy.context.view_layer.update()
        P = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.04, -.12))
        for i, o in enumerate(SG):
            op = seg(k * n, i, i + 1.6)
            a = (1 if i % 2 else -1) * lerp(1.52, .05, ease(op)) + .02 * s
            o.location = P + Vector((0, -.012 * (i % 2), 0))
            o.rotation_euler = (0, a, 0)
            P = P + Vector((math.sin(a), 0, math.cos(a))) * .44
        cam((lerp(1.1, -.6, ease(u)), lerp(-2.0, -3.0, ease(u)), lerp(1.1, .6, u)), (.12, .5, lerp(1.10, 2.0, ease(u))), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def eiffel(loc, h=1., par=None, m=None):
    """A brass lattice tower of height h."""
    E = K.empty("eif", loc, par)
    E.scale = (h,) * 3
    g = m or I.GOLD()
    w = lambda z: .20 * (1 - z) ** 2.1 + .012
    Z = np.linspace(0, .92, 15)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.tube("ei", [(sx * w(q), sy * w(q), q) for q in Z], .0125, g, E, [1.3, 1, .7])
    for i in range(len(Z) - 1):
        a, c = w(Z[i]), w(Z[i + 1])
        for (x0, y0), (x1, y1) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
            for (p, q_) in (((x0, y0), (x1, y1)), ((x1, y1), (x0, y0))):
                K.tube("ei", [(p[0] * a, p[1] * a, Z[i]), ((p[0] * a + q_[0] * c) / 2, (p[1] * a + q_[1] * c) / 2, (Z[i] + Z[i + 1]) / 2), (q_[0] * c, q_[1] * c, Z[i + 1])], .0042, g, E)
    for z_, k in ((.185, 1.28), (.38, 1.35), (.90, 2.0)):
        K.prim("cube", "ei", g, E, loc=(0, 0, z_), scale=(w(z_) * k, w(z_) * k, .010), size=2, bevel=.003)
    K.tube("ei", [(0, 0, .90), (0, 0, .95), (0, 0, 1.0)], .007, g, E)
    for s_, ax in ((-1, 0), (1, 0), (-1, 1), (1, 1)):
        P = [(.135 * math.cos(a), .135 * math.sin(a)) for a in np.linspace(0, PI, 11)]
        K.tube("ei", [((x, s_ * .155, z_) if ax == 0 else (s_ * .155, x, z_)) for x, z_ in P], .008, g, E)
    return E


def s_towers(S, T):
    """Up to 1800 metres: taller than five towers like Eiffel. Ziad puts brass towers one on the other like cups; the fifth goes out of the picture, the camera climbs with it; the tiny pilot jumps past the top."""
    A.air("milk", 1.05)
    I.floor("lemon", 49, flat=2.6)
    I.bank([(-3.4, 4.6, 1., 1.6), (3.6, 4.8, 1.2, 1.8), (.0, 6.4, 1.6, 2.0), (-3.8, 5.6, 3.4, 1.4), (3.4, 6.2, 4.0, 1.5), (-1.6, 7., 5.2, 1.6)], "lemon", 4)
    z = I.ziad((-.80, .85, 0), .32)
    TW = [eiffel((.35, .95, 0), .86) for _ in range(5)]
    p = I.Pilot((0, 0, 0), s=.17)
    ch = I.Chute(p.E, 1.5, 1.8, 12, (0, .05, 1.45), 6)
    I.key(1.3, (0, .9, 1.5))
    K.light("AREA", (-2.4, -2.6, 5.), 220, (1, .78, .44), 2., (.3, 1, 3.6)).visible_glossy = False

    def anim(t, lt, u):
        for i, o in enumerate(TW):
            a = seg(u, .02 + .095 * i, .11 + .095 * i)
            o.location = (.35, .95, .86 * i + 2.6 * (1 - ease(a)) + .05 * math.sin(PI * seg(a, .85, 1)))
            o.scale = ((.86 if a > 0 else 1e-4),) * 3
            o.rotation_euler.z = .6 * (1 - ease(a))
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .10, .50))
        zi(T, t, z, (.46, -.12, lerp(1.0, 1.74, k) + .05 * math.sin(lt * 9) * (1 - k), -1.3, .25), (-.34, -.24, 1.12 + .02 * s, -1., .3), ease(seg(u, .0, .10)), yaw=.45, pitch=lerp(.10, -.40, k), brows=.8, blink=lt - 1.6)
        c = (u * 1.6 + .1) % 1
        q = 4 * c * (1 - c)
        p.E.location = (1.02, .75, lerp(.2, 4.3, q))
        p.E.rotation_euler = (0, .2 * math.sin(lt * 4), .2)
        p.pose(t, ((-.28, 0, 1.78), (.28, 0, 1.78)), 1., 9)
        ch.set(1, lt, 1.)
        k2 = ease(seg(u, .30, .92))
        cam((lerp(-.6, .9, ease(u)), lerp(-2.0, -4.6, k2), lerp(1.2, 2.1, k2)), (lerp(-.05, .25, u), .95, lerp(1.0, 2.35, k2)), 24, roll=lerp(-.04, .06, u))
        return {}
    return anim


def s_stomach(S, T):
    """My stomach stayed on the second floor! Burghi's belly has a round open lid; far below at a lit door stands a small brass stomach with legs, a suitcase and waves at the lift that flies away."""
    A.air("cell", 1.1)
    SH = I.Shaft("storm", seed=50, r=5.4, front=-9, n=110, span=20)
    L_ = I.Lift(lamp=70)
    b = I.burghi()
    B = bpy.data.objects["b_body"]
    K.prim("cylinder", "ho", A.BLACK(), B, loc=(0, -.292, .12), rot=(PI / 2 - .05, 0, 0), radius=.135, depth=.05, vertices=60)
    K.prim("torus", "ho", I.GOLD(), B, loc=(0, -.318, .12), rot=(PI / 2 - .05, 0, 0), major_radius=.138, minor_radius=.016, major_segments=60)
    LD = K.empty("ld", (.145, -.325, .12), B)
    K.prim("cylinder", "ho", mat("t_ld", (.0, .36, .40), .25, coat=.8), LD, loc=(.135, 0, 0), rot=(PI / 2, 0, 0), radius=.135, depth=.022, vertices=60, bevel=.006)
    SP = K.tube("spg", [(.03 * math.cos(i * 1.57), -.30 - .014 * i, .12 + .03 * math.sin(i * 1.57)) for i in range(22)], .007, A.STEEL(), B)
    ST = K.empty("sto", (1.75, .9, 0))
    m = K.pbr("t_mg", (.80, .30, .11), .35, coat=.7, sss=.15)
    K.tube("so", [(-.05, 0, .62), (-.06, 0, .50), (.02, 0, .36), (-.02, 0, .20), (-.20, 0, .19)], .13, m, ST, [.38, .9, 1.25, 1.1, .35])
    for s in (-1, 1):
        K.prim("uv_sphere", "so", A.CREAM(), ST, loc=(.0 + s * .06, -.135, .42), scale=(.045, .03, .052), segments=24, ring_count=14)
        K.prim("uv_sphere", "so", A.BLACK(), ST, loc=(-.01 + s * .06, -.160, .43), scale=(.018, .012, .024), segments=18, ring_count=12)
        K.tube("so", [(s * .06, 0, .22), (s * .07, -.01, .12), (s * .07, -.02, .02)], .018, A.BLACK(), ST)
        K.prim("uv_sphere", "so", I.RED(), ST, loc=(s * .07, -.05, .02), scale=(.035, .06, .025), segments=20, ring_count=12)
    AR = K.tube("so", [(.14, -.02, .40), (.24, -.05, .50), (.28, -.05, .64)], .016, A.BLACK(), ST)
    H_.suitcase((-.28, -.02, 0), .32, (.30, .10, .03), ST)
    K.prim("cylinder", "ldg", I.CARP(), ST, loc=(0, 0, -.03), radius=.48, depth=.05, vertices=60)
    K.prim("cube", "ldg", I.GOLD(), ST, loc=(0, .32, .50), scale=(.30, .03, .55), size=2, bevel=.02)
    K.prim("cube", "ldg", I.AMB(), ST, loc=(0, .28, .50), scale=(.25, .02, .49), size=2)
    I.key(1.15, (0, -.3, 1.2))

    def anim(t, lt, u):
        w = lerp(0, 1, seg(u, .30, 1))
        SH.set(1.2 + 9 * w * w)
        s = math.sin(lt * 5)
        LD.rotation_euler.z = -2.0 + .25 * s
        bu(T, t, lt, b, -.20, -.30, .25, look=(.7, lerp(.0, -.9, seg(u, .3, .6))), wide=1., brow=-1, nod=.10 + .10 * seg(u, .3, .6), tilt=.08 * s, arms=(1.3 + .2 * s, 1.7 + .2 * s), blink=lt - 1.2)
        SP.rotation_euler.x = .12 * s
        ST.location.z = .75 - 5.0 * w * w
        A.pts(AR, [(.14, -.02, .40), (.24 + .05 * math.sin(lt * 9), -.05, .52), (.26 + .13 * math.sin(lt * 9), -.05, .66)])
        cam((lerp(-1.0, .35, ease(u)), lerp(-3.0, -2.6, u), lerp(1.15, 1.75, ease(u))), (.28, -.1, lerp(1.0, .78, ease(u))), 23, roll=lerp(-.05, .07, u))
        return {}
    return anim


def s_sick(S, T):
    """His too, for the poor man threw up. The pilot, green face, swings under his silk; he turns away politely with a hand before his mouth; a fountain of confetti in brass and red leaves the picture; the tiny white cloud flees."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", r=6.4, seed=51, front=-9, n=120, span=20)
    p = I.Pilot((0, 0, 0))
    gm = mat("ms%.2f" % .62, (.62, .34, .18), .55, sss=.12).node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    ch = I.Chute(None, 1.6, 2.1)
    n = 340
    q = np.random.default_rng(4).random((n, 5))
    CF = [W.Dots(n // 2, c, .12, "cf%d" % i) for i, c in enumerate(((.92, .40, .03), (.70, .06, .012)))]
    PT = [I.puff((0, 0, 0), .16 + .05 * (i % 2), "lemon", None, i) for i in range(4)]
    z = I.ziad((-1.25, .3, .0), .45)
    I.puff((-1.25, .35, -.55), (.85, .8, .56), "storm", None, 2)
    I.key(1.3, (0, 0, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 5)
        g = ease(seg(u, .05, .35))
        gm.default_value = (lerp(.62, .22, g), lerp(.34, .42, g), lerp(.18, .06, g), 1)
        sw = math.sin(lt * 2.6)
        p.E.location = (.62 + .16 * sw, .3, .30)
        p.E.rotation_euler = (0, .20 * sw, lerp(-.4, -1.35, ease(seg(u, .35, .50))))
        b = seg(u, .50, .54) * (1 - seg(u, .86, .94))
        p.pose(t, ((-.26, 0, 1.78), (lerp(.26, .04, g) + .10 * b, -.34, lerp(1.7, 1.47, g))), .5, 6)
        p.H.rotation_euler = (.25 * b, 0, 0)
        p.look(0, -.3, lerp(1, .55, g), b)
        ch.E.location = (.62 + .16 * sw, .35, 1.68)
        ch.E.rotation_euler = (0, .14 * sw, 0)
        ch.set(1, lt, .7)
        bpy.context.view_layer.update()
        m0 = p.H.matrix_world @ Vector((0, -.22, .05))
        d = (p.H.matrix_world.to_3x3() @ Vector((0, -1, 0))).normalized()
        h = (q[:, 0] + lt * 1.1) % 1
        P = np.array(m0)[None] + np.array(d)[None] * (1.5 * h)[:, None] + (q[:, 1:4] - .5) * (.10 + .7 * h)[:, None]
        P[:, 2] += .25 * h - 1.5 * h * h
        r = (.010 + .012 * q[:, 4]) * b * (1 - h) ** .5 + 1e-5
        CF[0].set(P[:n // 2], r[:n // 2])
        CF[1].set(P[n // 2:], r[n // 2:])
        for i, o in enumerate(PT):
            f = seg(u, .55, .95)
            o.location = (1.55 + .22 * i + 2.8 * f * f, .1 + .05 * i, .95 + .10 * (i % 2) + .05 * math.sin(lt * 6 + i))
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.42, -.24, 1.20 + .03 * s, -1.4, .2), (-.36, -.24, 1.15, -1.2, .2), ease(seg(u, .0, .12)), yaw=.35 - .55 * seg(u, .5, .6), brows=.9 - .8 * seg(u, .5, .6), blink=lt - 1.4, lids=.2 * seg(u, .5, .6))
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.3, -2.9, u), lerp(1.2, 1.45, u)), (-.12, .2, lerp(1.45, 1.52, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_rule(S, T):
    """This is forbidden in the lift! Burghi in a rain hat hammers up a round sign: a green face, crossed out; one nail, two; the sign swings and falls on his foot wheel."""
    A.air("cell", 1.15)
    SH = I.Shaft("storm", seed=52)
    L_ = I.Lift(lamp=70)
    b = I.burghi()
    SG = K.empty("sg", (.36, -.62, 1.22))
    K.prim("cylinder", "sg", A.CREAM(), SG, loc=(0, 0, -.27), rot=(PI / 2, 0, 0), radius=.27, depth=.03, vertices=80, bevel=.006)
    K.prim("torus", "sg", I.RED(), SG, loc=(0, -.01, -.27), rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.030, major_segments=80)
    fm = mat("t_gf3", (.20, .42, .05), .5, coat=.4)
    K.prim("uv_sphere", "sg", fm, SG, loc=(0, -.02, -.27), scale=(.155, .035, .165), segments=50, ring_count=30)
    for s in (-1, 1):
        K.tube("sg", [(s * .10, -.062, -.20), (s * .06, -.068, -.225), (s * .10, -.062, -.25)], .009, A.INK(), SG)
    K.tube("sg", [(-.075, -.062, -.34), (-.035, -.070, -.315), (0, -.072, -.345), (.035, -.070, -.315), (.075, -.062, -.34)], .010, A.INK(), SG)
    K.tube("sg", [(-.19, -.075, -.08), (0, -.080, -.27), (.19, -.075, -.46)], .024, I.RED(), SG)
    H = bpy.data.objects["b_hand.1"]
    HM = K.empty("hm", (0, -.02, .0), H)
    K.tube("hm", [(0, 0, -.12), (0, 0, .06), (0, 0, .24)], .016, A.WOOD(), HM)
    K.prim("cylinder", "hm", A.STEEL(), HM, loc=(0, 0, .26), rot=(PI / 2, 0, 0), radius=.042, depth=.17, vertices=30, bevel=.008)
    I.key(1.1, (0, -.2, 1.1))

    def anim(t, lt, u):
        SH.set(lt * 5)
        k = math.sin(lt * 11) * (u < .62)
        d = seg(u, .74, .84)
        SG.location.z = 1.62 - 1.32 * d ** 2
        SG.rotation_euler = (0, .10 * math.sin(lt * 9) * (u < .74) + .8 * d, 0)
        s = math.sin(lt * 6)
        j = math.exp(-((u - .87) / .03) ** 2)
        bu(T, t, lt, b, -.34, -.22, .48 - .3 * seg(u, .6, .7), z=.10 * j, look=(.6, .2 - .9 * seg(u, .8, .86)), wide=.5 + .8 * seg(u, .84, .88), brow=lerp(.9, -1, seg(u, .84, .88)), nod=.04, tilt=.05 * s, arms=(1.0, 2.0 + .30 * k), blink=lt - 1.1)
        cam((lerp(1.0, -.25, ease(u)), lerp(-2.4, -2.05, u), lerp(1.45, 1.20, u)), (.05, -.2, lerp(1.15, 1.05, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim
