"""FILM 17, scene 2: the operating tent.

Lines: 0 B bring the scissors! bring the scalpel! bring my lunch! | 1 Z Burghi, first we examine | 2 B all right; I will listen to its heart... Ziad! there is no heart! | 3 Z it is ice | 4 B and its temperature is far below zero! it is dead! | 5 Z if it were dead, how could it bleed? |
6 B excellent question; and what is the answer? | 7 Z here is the wonder: everything round it is frozen, and this liquid runs | 8 B it must have an old file | 9 Z it has; and the first who wrote in it was an explorer
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(7, 7, "UAF 2017")]


def shots(T):
    w = T.w
    a, b = T.w(2), T.we(2)
    return [dict(t0=0, f=live(s_tools)), dict(t0=w(1) - .3, f=live(s_first)), dict(t0=a - .3, f=live(s_listen)), dict(t0=a + (b - a) * .60, f=live(s_noheart)), dict(t0=w(3) - .3, f=live(s_cube)), dict(t0=w(4) - .3, f=live(s_cold)), dict(t0=w(5) - .3, f=live(s_sheet)),
            dict(t0=w(6) - .3, f=live(s_mirror)), dict(t0=w(7) - .3, f=live(s_frozen)), dict(t0=w(8) - .3, f=live(s_files)), dict(t0=w(9) - .3, f=live(s_page))]


def patient(E, z=.80):
    """The edge of the glacier on the table: a long lump of ice with a sheet up to its chin and a night cap. Returns (ice, cap)."""
    o = M.chunk(E, .62, 3, None, .62)
    o.scale, o.location = (1.75, .62, .85), (0, 0, z + .30)
    n, m = 60, 40
    v = []
    for j in range(n):
        for i in range(m):
            x, a = lerp(-.42, 1.32, j / (n - 1)), lerp(-.35, PI + .35, i / (m - 1))
            r = .46 + .03 * math.sin(x * 9 + a * 3) + .02 * math.sin(a * 11)
            h = .78 * math.sin(max(0, min(PI, a))) * math.sqrt(max(.05, 1 - (x / 1.42) ** 2)) + .03 * math.sin(x * 13 + a * 5)
            v.append((x, r * 1.02 * math.cos(a), z - .03 + max(-.32 * (1 if a < 0 or a > PI else 0), h * .98)))
    K.mesh("sh", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], M.LINEN(), E).modifiers.new("t", "SOLIDIFY").thickness = .015
    c = V.bobble(E, (-.98, 0, z + .50), .20, (.02, .20, .15), "np", .9, -.75)
    return o, c


def s_tools(S, T):
    """Bring the scissors! Bring the scalpel! Bring my lunch! Burghi rushes in along the table; a tray flies: huge scissors, a knife, a tin of beans and a spoon; the lamps swing."""
    tk = M.tent()
    E = M.bed()
    patient(E)
    b = M.burghi()
    st = M.STEEL()
    TL = []
    e = K.empty("sc", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cube", "sc", st, e, loc=(s * .035, 0, .22), rot=(0, s * .15, 0), scale=(.022, .008, .22), size=2, bevel=.006)
        K.prim("torus", "sc", M.BRASS(), e, loc=(-s * .085, 0, -.10), major_radius=.065, minor_radius=.016, rot=(PI / 2, 0, 0))
    TL.append(e)
    e = K.empty("kn", (0, 0, 0))
    K.prim("cylinder", "kn", M.WOOD(), e, loc=(0, 0, -.10), radius=.025, depth=.26, vertices=30, bevel=.008)
    K.mesh("kn", [(-.03, 0, .03), (.03, 0, .03), (.035, 0, .22), (-.03, 0, .32)], [(0, 1, 2, 3)], st, e, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    TL.append(e)
    TL.append(D.beans((0, 0, 0), 1.6))
    e = K.empty("sp", (0, 0, 0))
    K.tube("sp", [(0, 0, -.22), (0, 0, .10)], .012, st, e)
    K.prim("uv_sphere", "sp", st, e, loc=(0, 0, .16), scale=(.055, .018, .075), segments=30, ring_count=16)
    TL.append(e)
    TR = K.prim("cylinder", "tr", M.BRASS(), None, radius=.30, depth=.02, vertices=60, bevel=.006)

    def anim(t, lt, u):
        tk(t, 1.)
        k = ease(seg(u, 0, .35))
        x = lerp(-3.2, -.15, k)
        bu(T, t, lt, b, x, -.55, lerp(1.0, .1, k), z=.05 * abs(math.sin(lt * 11)), look=(.3 * math.sin(lt * 4), .5), wide=.8, brow=.8, tilt=.12 * math.sin(lt * 8), arms=(2.3 + .3 * math.sin(lt * 8), 2.3 - .3 * math.sin(lt * 8)), blink=9)
        for i, o in enumerate(TL):
            g = lt * 1.15 + i * .5
            p = (g % 2) / 2
            an = lt * 2.2 + i * PI / 2
            o.location = (x + .62 * math.cos(an), -.60 + .25 * math.sin(an), 1.75 + .75 * math.sin(PI * p))
            o.rotation_euler = (lt * 2 + i, lt * 4.5 + i * 2, 0)
        TR.location, TR.rotation_euler = (x + .9 + 1.2 * u, -.4, .95 + 1.1 * math.sin(PI * min(1, u * 1.3)) - .6 * u), (lt * 5, .4, 0)
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.6, -3.0, u), lerp(1.1, 1.7, u)), (lerp(-.5, 0, u), .2, 1.45), 24, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_first(S, T):
    """Burghi, first we examine. Ziad takes the knife, the scissors and the spoon out of Burghi's claws one after the other, and puts a stethoscope into them; keeps the beans."""
    tk = M.tent()
    E = M.bed()
    patient(E)
    b = M.burghi()
    z = M.ziad((.62, -.45, 0), -.55)
    BN = D.beans((0, 0, 0), 1.35)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .12, .45))
        bu(T, t, lt, b, -.28, -.48, .5, look=(.6, lerp(.2, -.3, k)), wide=.3, brow=lerp(.4, -.6, k), nod=.10 * k, arms=(1.0, lerp(1.6, .5, k)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        zi(T, t, z, (.22, lerp(-.36, -.30, k), lerp(1.05, 1.36, k), -1.5, .4), (-.30, lerp(-.60, -.38, k), lerp(1.02, 1.30, k), -1.5, .4), 1., brows=.3, yaw=-.1, pitch=.08, blink=lt - 1.8)
        a = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, .02))
        c = z.matrix_world @ Vector((-.30, -.46, 1.30))
        BN.location, BN.rotation_euler = a.lerp(c, k), (0, .3 * math.sin(lt * 4) * (1 - k), .3)
        cam((lerp(1.0, -.5, ease(u)), lerp(-2.7, -2.4, u), lerp(1.4, 1.55, u)), (.12, 0, 1.28), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_listen(S, T):
    """All right; I will listen to its heart. From inside the ice, looking out: Burghi's huge face and the brass disc press on the other side of a green window of ice; he listens, eyes to the side."""
    M.key(1.3, (0, -.2, 1.2))
    K.world((.05, .10, .06), 1)
    H_.gradient((0, 9, -3), (30, 10), [(0, (.02, .07, .03)), (.5, (.12, .26, .12)), (1, (.03, .10, .05))], 1.)
    b = M.burghi()
    v, n, m = [], 120, 22                                                     # a round window rubbed into the ice
    for j in range(m):
        for i in range(n):
            a, q = 2 * PI * i / n, j / (m - 1)
            r = .60 + .05 * math.sin(3 * a) + .03 * math.sin(7 * a + 1) + 2.6 * q ** 1.5
            x, zz = r * 1.35 * math.cos(a), 1.22 + r * math.sin(a)
            v.append((x, -1.25 - .75 * math.sqrt(q) - .22 * K.fbm(x * 1.6, zz * 1.6, 2, 4) * min(1, q * 5), zz))
    K.mesh("rim", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], M.DEEP(), None)
    AR = W.Dots(70, (.72, 1, .74), .35, "bb")
    q = np.random.default_rng(2).random((70, 3))
    AR.set(np.column_stack([-1.1 + 2.2 * q[:, 0], -1.55 - .3 * q[:, 1], .5 + 1.5 * q[:, 2]]), .006 + .012 * q[:, 1])

    def anim(t, lt, u):
        k = ease(seg(u, .0, .3))
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, lerp(.5, .06, k), lerp(-.2, -.62, k), .12 * s, look=(.8 * s, .3), wide=.5, brow=.5 * s, tilt=.18 * s, yaw=.2 * s, arms=(1.45, 1.75 + .12 * s), blink=lt - 1.6)
        cam((lerp(.5, -.35, ease(u)), lerp(-2.9, -2.5, u), lerp(1.05, 1.35, u)), (.0, 0, 1.18), 32, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_noheart(S, T):
    """Ziad! There is no heart! Burghi springs up from the table, the ear pieces fly from his head and the tubes swing like snakes; he is grey with fright."""
    tk = M.tent()
    E = M.bed()
    patient(E)
    b = M.burghi(steth=False)
    z = M.ziad((1.35, -.35, 0), -.9)
    TB = [K.tube("tb", [(0, 0, 0)] * 9, .014, M.BLACK()) for _ in range(2)]
    DS = K.prim("cylinder", "ds", M.BRASS(), None, radius=.05, depth=.03, vertices=40, bevel=.008)

    def anim(t, lt, u):
        tk(t)
        g = seg(u, 0, .30)
        zb = .55 * math.sin(PI * g) + .02
        bu(T, t, lt, b, -.25, -.55, .25, z=zb, look=(.5, .1), wide=1.3, brow=-1., tilt=.10 * math.sin(lt * 21) * (1 - u), arms=(2.5, 2.5), shake=1.5, blink=9)
        for s, c in zip((-1, 1), TB):
            for i, p in enumerate(c.data.splines[0].bezier_points):
                q = i / 8
                a = lt * 6 + q * 5 + (s > 0) * 1.4
                p.co = (-.25 + s * (.18 + .55 * q) * (1 - .55 * q) + .16 * q * math.sin(a), -.85 - .10 * math.sin(PI * q), zb + 1.05 + 1.15 * math.sin(PI * q * .8) * (1 - .35 * g) + .10 * q * math.cos(a))
            if s < 0:
                DS.location, DS.rotation_euler = p.co, (a, .4, 0)
        zi(T, t, z, None, (-.30, -.42, 1.25, -1.5, .4), 1., brows=.2, yaw=-.3, blink=lt - .8)
        cam((lerp(-1.3, .1, ease(u)), lerp(-2.7, -2.2, u), lerp(1.7, 1.5, u)), (.05, .1, 1.45), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_cube(S, T):
    """It is ice. Ziad, quite calm, chips a corner off the patient with a spoon, drops it into a glass of lemonade and drinks."""
    tk = M.tent()
    E = M.bed()
    patient(E)
    z = M.ziad((.0, -.42, 0), .05)
    GL = K.empty("gl", (0, 0, 0))
    V.lathe("gl", [(0, 0), (.045, 0), (.062, .15), (.058, .15), (.042, .012), (0, .01)], K.pbr("gls", (.80, .95, .70), .03, coat=1., alpha=.28), GL, n=50)
    V.lathe("gl", [(0, .014), (.041, .014), (.053, .115), (0, .117)], K.pbr("lem", (.85, .52, .04), .1, coat=1., sss=.3), GL, n=50)
    IC = M.chunk(None, .034, 5, M.ICE(), .9, 3)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .52, .72))
        zi(T, t, z, (.26, -.42, 1.28, -1.5, .4), (lerp(-.26, -.07, k), lerp(-.44, -.27, k), lerp(1.16, 1.50, k), -1.6, .4), 1., brows=.3 - .3 * k, pitch=-.14 * k, blink=lt - .5)
        p = z.matrix_world @ Vector((lerp(-.25, -.045, k), lerp(-.50, -.235, k), lerp(1.13, 1.44, k)))
        GL.location, GL.rotation_euler = p, (.75 * k, 0, 0)
        f = seg(u, .18, .38)
        a = z.matrix_world @ Vector((.24, -.50, 1.30))
        IC.location = a.lerp(p + Vector((0, 0, .125)), f) + Vector((0, 0, .22 * math.sin(PI * f)))
        IC.rotation_euler = (5 * f, 3 * f, 0)
        if k > .05:
            IC.location = GL.matrix_basis @ Vector((.01, 0, .118))
        cam((lerp(.7, -.4, ease(u)), lerp(-1.9, -1.6, u), lerp(1.4, 1.5, u)), (0, 0, 1.36), 30, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_cold(S, T):
    """Its temperature is far below zero! It is dead! Burghi pulls a thermometer as long as himself out of the patient: the red column falls and falls, out at the bottom of the glass, on to the floor, through the planks."""
    tk = M.tent()
    E = M.bed()
    patient(E)
    b = M.burghi()
    TH = K.empty("th", (0, 0, 0))
    K.prim("cylinder", "th", K.pbr("gls", (.80, .95, .75), .03, coat=1., alpha=.30), TH, loc=(0, 0, .72), radius=.065, depth=1.5, vertices=50, bevel=.05)
    K.prim("cube", "th", M.CREAM(), TH, loc=(0, .05, .74), scale=(.10, .012, .74), size=2, bevel=.012)
    for i in range(15):
        K.prim("cube", "th", M.BLACK(), TH, loc=(.075 - .02 * (i % 5 == 0), .034, .10 + .09 * i), scale=(.018 + .02 * (i % 5 == 0), .003, .005), size=2)
    CO = K.prim("cylinder", "th", M.RED(), TH, radius=.022, depth=1., vertices=30)
    BA = K.prim("uv_sphere", "th", M.RED(), TH, radius=.062, segments=36, ring_count=20)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .05, .22))
        f = seg(u, .28, .85) ** 1.6
        s = math.sin(lt * 17) * .02 * (f > 0)
        bu(T, t, lt, b, -.35, -.55, -.05, look=(.5, lerp(.7, -1., f)), wide=.4 + .9 * f, brow=lerp(.3, -1., f), nod=.22 * f, arms=(.8, lerp(2.4, 1.7, k)), blink=9)
        bpy.context.view_layer.update()
        TH.location = Vector((lerp(.55, .25, k), -.75, lerp(.75, .26, k)))
        TH.rotation_euler = (0, lerp(1.1, .06, k) + s, 0)
        h = lerp(1.25, .02, f)
        CO.scale, CO.location = (1, 1, max(.01, h)), (0, -.01, .06 + h / 2)
        g = max(0, u - .85) * 9
        BA.location = (0, -.01, .05 - 1.2 * g * g)
        cam((lerp(1.0, -.6, ease(u)), lerp(-2.8, -2.5, u), lerp(1.7, 1.0, u)), (-.02, -.2, lerp(1.35, .85, f)), 28, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_sheet(S, T):
    """If it were dead, how could it bleed? Ziad lifts the corner of the sheet: from the ice under it a deep red thread runs over the edge of the table and draws a small lake on the planks that has the shape of a heart."""
    tk = M.tent()
    E = M.bed()
    patient(E)
    z = M.ziad((.95, -.42, 0), -.75)
    rd = M.RED()
    DR = K.tube("dr", [(-.62, -.42, .98), (-.64, -.50, .84), (-.63, -.53, .62), (-.63, -.53, .30), (-.63, -.54, .02)], .030, rd, None, [1.2, 1, .8, .7, .9])
    N = 90                                                                     # the lake on the floor is a heart
    LK = K.mesh("lk", [(0, 0, 0)] * (1 + 6 * N), [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)] + [(1 + j * N + i, 1 + (j + 1) * N + i, 1 + (j + 1) * N + (i + 1) % N, 1 + j * N + (i + 1) % N) for j in range(5) for i in range(N)], rd, None)
    M.key(.8, (-.3, -.6, .6))
    CL = K.mesh("cl", [(0, 0, 0)] * 100, [(j * 10 + i, j * 10 + i + 1, (j + 1) * 10 + i + 1, (j + 1) * 10 + i) for j in range(9) for i in range(9)], M.LINEN(), None)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .08, .30))
        zi(T, t, z, None, (-.42, -.46, lerp(.92, 1.22, k), -1.4, .4), 1., brows=.5, pitch=.14, yaw=-.1, blink=lt - 1.3)
        h = z.matrix_world @ Vector((-.44, -.50, lerp(.88, 1.16, k)))
        v = []
        for j in range(10):
            for i in range(10):
                a, c = i / 9, j / 9
                e = Vector((lerp(-.40, .75, a), -.47, .74 + .10 * math.sin(a * 9))).lerp(Vector((lerp(-.40, .75, a), -.30, 1.42)), 1 - c)
                w = max(0, 1 - math.hypot(a - .35, c - 1) * .95) ** 1.3 * k
                v.append(tuple(e.lerp(h, w)))
        CL.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        CL.data.update()
        g = seg(u, .22, .90)
        a = np.linspace(0, 2 * PI, N, endpoint=False)
        hx, hy = 16 * np.sin(a) ** 3 / 17, (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)) / 17
        P = [np.array([[-.63, -.98, .032]])]
        for j in range(6):
            q = (j + 1) / 6
            P.append(np.column_stack([-.63 + .46 * g * q * hx, -.98 + .46 * g * q * hy, np.full(N, .030 - .030 * q ** 4) + .003 * np.sin(q * 20 - lt * 6)]))
        P = np.concatenate(P)
        LK.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        LK.data.update()
        cam((lerp(-1.6, -.30, ease(u)), lerp(-2.6, -2.3, u), lerp(1.4, 2.5, ease(u))), (lerp(.1, -.15, u), lerp(-.2, -.65, u), lerp(1.1, .55, ease(u))), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_mirror(S, T):
    """Excellent question; and what is the answer? In the round brass mirror on Burghi's forehead we see the lamps and Ziad, tiny; the camera pulls back from it to Burghi's face, who folds his claws like a professor and has no idea."""
    tk = M.tent()
    b = M.burghi()
    z = M.ziad((.55, -2.9, 0), PI)
    E = M.bed(loc=(0, .8, 0))
    patient(E)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .10, .75))
        zi(T, t, z, None, None, 1., brows=.2, blink=9)
        bu(T, t, lt, b, 0, -.30, .10, look=(lerp(0, .6, seg(u, .7, .8)), .1), wide=.3 * k, brow=.8, tilt=.10 * math.sin(lt * 1.6), arms=(1.35, 1.35), blink=lt - 1.9)
        bpy.context.view_layer.update()
        m = bpy.data.objects["cmir"].matrix_world.translation
        c0, c1 = m + Vector((.05, -.42, -.02)), Vector((-.45, -2.0, 1.35))
        cam(tuple(c0.lerp(c1, k)), tuple(m.lerp(Vector((.0, -.1, 1.25)), k)), lerp(34, 30, k), roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_frozen(S, T):
    """Here is the wonder: everything round it is frozen, and this liquid runs. A gust: tea freezes in the air into an arch out of the pot, a flag stands stiff, a bird's egg rolls like a stone, a boot is a block; and through all of it, warm and quick, runs a red brook."""
    M.air("day")
    G = M.Glacier(red=False)
    ic = K.pbr("fz", (.42, .74, .50), .06, coat=1., alpha=.30, bump=.2, bscale=12)
    tea = K.pbr("tea", (.42, .15, .015), .05, coat=1., sss=.3)
    P = K.empty("pot", (-1.5, 3.4, .42))
    V.lathe("pt", [(0, -.36), (.26, -.34), (.34, -.12), (.28, .08), (.14, .14), (.15, .17), (.05, .22), (0, .22)], M.REDB(), P, n=60)
    K.tube("pt", [(.28, 0, -.14), (.46, 0, .0), (.52, 0, .16)], .05, M.REDB(), P, [1.3, 1, .7])
    K.tube("pt", [(-.28, 0, .02), (-.50, 0, .0), (-.50, 0, -.20), (-.32, 0, -.24)], .03, M.REDB(), P)
    P.rotation_euler = (0, .35, 0)
    K.tube("te", [(-.92, 3.4, .42), (-.70, 3.4, .62), (-.42, 3.4, .60), (-.26, 3.4, .36), (-.22, 3.4, .16)], .045, tea, None, [.7, 1, 1.1, 1, 1.2])
    for i in range(6):
        V.lathe("tc", [(0, -.18), (.008, -.16), (.022, -.02), (.026, .02)], tea, None, n=16).location = (-.80 + .10 * i, 3.4, .52 + .06 * math.sin(i * .7))
    CU = V.lathe("cu", [(0, 0), (.09, 0), (.13, .14), (.12, .14), (.08, .015), (0, .015)], M.CREAM(), None, n=50)
    CU.location = (-.20, 3.4, .06)
    K.tube("fg", [(1.0, 5.0, 0), (1.0, 5.0, 2.3)], .03, M.WOOD())
    n, m = 40, 14
    v = [(1.03 + 1.15 * j / (n - 1), 5.0 + .13 * math.sin(j * .33 + i * .1), 1.55 + .68 * i / (m - 1) + .04 * math.sin(j * .4)) for j in range(n) for i in range(m)]
    K.mesh("fg", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], M.YEL(), None).modifiers.new("t", "SOLIDIFY").thickness = .02
    for i in range(9):
        V.lathe("fi", [(0, -.30 + .03 * (i % 4)), (.008, -.27), (.03, -.02), (.03, .03)], ic, None, n=16).location = (1.1 + .12 * i, 5.0 + .13 * math.sin(i * 1.3), 1.56)
    b = M.burghi()
    ICB = K.prim("cube", "ib", ic, None, loc=(2.35, 3.7, .72), scale=(.52, .45, .82), size=2, bevel=.08)
    n = 120
    BR = K.mesh("br", [(0, 0, 0)] * (n * 7), [(j * 7 + i, j * 7 + i + 1, (j + 1) * 7 + i + 1, (j + 1) * 7 + i) for j in range(n - 1) for i in range(6)], M.RED(), None)
    M.key(1., (.3, 3.6, .9))

    def anim(t, lt, u):
        bu(T, t, lt, b, 2.35, 3.7, -.3, look=(-.6 * math.sin(lt * 1.5), .1), wide=.8, brow=-.5, arms=(1.2, 1.2), blink=lt - 2.)
        q = np.linspace(0, 1, n)
        hd = seg(u, .05, .62)
        s = np.minimum(q, hd)
        y = lerp(10.4, .2, s)
        x = .35 + .75 * np.sin(s * 7) * (1 - .4 * s) + .25 * np.sin(s * 17)
        w = (.24 + .10 * np.sin(s * 23)) * np.minimum(1, np.maximum(0, (hd - q) * 14)) + .001
        P_ = []
        for i in range(7):
            a = -1 + i / 3
            P_.append(np.column_stack([x + a * w, y, .075 + .05 * (1 - a * a) + .018 * np.sin(s * 160 - lt * 14 + a * 3)]))
        BR.data.vertices.foreach_set("co", np.stack(P_, 1).astype(np.float32).ravel())
        BR.data.update()
        cam((lerp(-2.6, .9, ease(u)), lerp(-.2, .6, u), lerp(.8, 1.35, u)), (lerp(-.2, .5, u), 5, lerp(.8, .75, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_files(S, T):
    """It must have an old file. Burghi opens a drawer of a filing cabinet made of ice and brass: it comes out, and out, and out, a drawer as long as a train, across the tent and out at the door; he rides on its end."""
    tk = M.tent()
    b = M.burghi()
    for x in range(-1, 2):
        K.prim("cube", "fc", M.ICE(), None, loc=(-2.9, .9 + .0 * x, .62 + .62 * (x + 1)), scale=(.55, .62, .30), size=2, bevel=.04)
        K.tube("fc", [(-2.34, .70, .62 + .62 * (x + 1)), (-2.27, .74, .62 + .62 * (x + 1)), (-2.27, 1.06, .62 + .62 * (x + 1)), (-2.34, 1.10, .62 + .62 * (x + 1))], .018, M.BRASS())
    DW = K.empty("dw", (0, 0, 0))
    L_ = 6.4
    for p, s in (((-L_ / 2, .5, 1.24), (L_ / 2, .02, .17)), ((-L_ / 2, -.5, 1.24), (L_ / 2, .02, .17)), ((-L_ / 2, 0, 1.08), (L_ / 2, .5, .015))):
        K.prim("cube", "dw", M.WOOD(), DW, loc=p, scale=s, size=2)
    K.prim("cube", "dw", M.ICE(), DW, loc=(0, 0, 1.24), scale=(.05, .58, .29), size=2, bevel=.03)
    K.tube("dw", [(.05, -.2, 1.24), (.12, -.16, 1.24), (.12, .16, 1.24), (.05, .2, 1.24)], .018, M.BRASS(), DW)
    q = random.Random(4)
    for i in range(60):
        K.prim("cube", "pg", (M.LINEN(), M.YEL(), M.CREAM(), R.mat("fgr", (.10, .34, .16), .8))[q.randrange(4)], DW, loc=(-.12 - .10 * i, q.uniform(-.03, .03), 1.30 + q.uniform(-.03, .06)), rot=(0, q.uniform(-.16, .10), 0), scale=(.012, .44, .19), size=2)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .08, .92))
        x = lerp(-2.25, 3.3, k)
        DW.location = (x, .9, 0)
        s = math.sin(lt * 16) * .015 * (0 < k < 1)
        bu(T, t, lt, b, x + .30, .80, lerp(-.9, .2, seg(u, .3, .5)), z=.62 + s, look=(lerp(-.8, .3, seg(u, .3, .5)), 0), wide=.9, brow=.4, tilt=.10 * math.sin(lt * 6), arms=(1.8, 1.8), blink=lt - 1.4)
        cam((lerp(-1.6, 1.4, ease(u)), lerp(-3.2, -3.0, u), lerp(1.6, 2.0, u)), (lerp(-1.6, .9, ease(u)), .7, 1.35), 25, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_page(S, T):
    """It has; and the first who wrote in it was an explorer. Ziad blows the frost from a brown folder tied with a string; he opens it: the lamp goes brown and warm, snow blows out of the pages into his face."""
    tk = M.tent(.8)
    z = M.ziad((0, -.1, 0), 0)
    FO = K.empty("fo", (0, 0, 0))
    lm = R.mat("fob", (.36, .19, .06), .9, bump=.3, bscale=22, col2=(.27, .13, .04), cscale=3)
    HF = []
    for s in (-1, 1):
        h = K.empty("hf", (0, 0, 0), FO)
        K.prim("cube", "fo", lm, h, loc=(s * .17, 0, 0), scale=(.17, .008, .22), size=2, bevel=.004)
        K.prim("cube", "fo", M.CREAM(), h, loc=(s * .165, -.012, 0), scale=(.150, .006, .20), size=2)
        for i in range(8):
            K.prim("cube", "fo", M.BLACK(), h, loc=(s * .165, -.019, .15 - .042 * i), scale=(.11 - .02 * (i % 3), .001, .004), size=2)
        HF.append((h, s))
    SN = W.Dots(420, (1, .93, .70), .8, "sn")
    q = np.random.default_rng(2).random((420, 4))
    l = K.light("POINT", (0, -.8, 1.2), 1, (1, .62, .22), .12)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .30, .52))
        zi(T, t, z, (.24, -.50, 1.18, -1.35, .5), (-.24, -.50, 1.18, -1.35, .5), 1., brows=.6 * k, pitch=.16 - .10 * k, lids=.3 * k, blink=lt - 1.1)
        FO.location, FO.rotation_euler = z.matrix_world @ Vector((0, -.60, 1.20)), (-.55, 0, 0)
        for h, s in HF:
            h.rotation_euler = (0, 0, s * lerp(1.45, .25, k))
        l.data.energy = 1 + 26 * k * (.85 + .15 * math.sin(lt * 13))
        f = (lt * .9 + q[:, 0]) % 1
        an = 2 * PI * q[:, 1]
        o = np.array(FO.location)
        SN.set(np.column_stack([o[0] + (.1 + 1.1 * f) * np.cos(an) * q[:, 2], o[1] - .05 + .8 * f * q[:, 3] + .2 * np.sin(an) * f, o[2] + .05 + 1.1 * f + .15 * np.sin(f * 9 + an)]), (.004 + .009 * q[:, 3]) * k * (1 - f))
        cam((lerp(.8, -.25, ease(u)), lerp(-2.0, -1.55, u), lerp(1.7, 1.85, u)), (0, -.35, lerp(1.32, 1.36, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim
