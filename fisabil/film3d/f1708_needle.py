"""FILM 17, scene 8: the needle.

Lines: 0 B and now we take a sample; have you a needle? a small one, please! | 1 Z no; I have this needle | (clank: a needle two metres long; Burghi falls over backwards) 2 Z get up, doctor; it is not for you | 3 B I was not afraid! I was examining the floor! |
4 Z this is a probe called the ice mole; its head is hot, it melts the way in front of it | 5 B and is it quick? | 6 Z one metre an hour | 7 B my grandmother is quicker! and my grandmother is a fridge! | 8 Z and before it went down they sterilised it well |
9 B why? will the ice fall ill? | 10 Z so that we bring nothing alive in with it from our side | 11 B something alive? have they got... living things? | (a click deep in the ice; the needle is through; something dark rises in the glass)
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
SOURCES = [(4, 4, "DLR 2015"), (6, 6, "DLR 2015"), (8, 8, "DLR 2015")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_ask)), dict(t0=w(1) - .3, f=live(s_needle)), dict(t0=w(2) - .3, f=live(s_up)), dict(t0=w(4) - .3, f=live(s_mole)), dict(t0=w(5) - .3, f=live(s_quick)), dict(t0=w(6) - .3, f=live(s_snail)), dict(t0=w(7) - .3, f=live(s_granny)),
            dict(t0=w(8) - .3, f=live(s_wash)), dict(t0=w(9) - .3, f=live(s_ill)), dict(t0=w(10) - .3, f=live(s_gate)), dict(t0=w(11) - .3, f=live(s_alive)), dict(t0=e(11) + .1, f=live(s_through))]


class Mole:
    """The ice mole: a long square brass body with a hot pointed copper head, two moon eyes and small feet; along -z. L long; heat = glow material input."""

    def __init__(self, loc=(0, 0, 0), L=2.2, eyes=True):
        E = self.E = K.empty("mo", loc)
        K.prim("cube", "mo", M.BRASS(), E, loc=(0, 0, L / 2 + .35), scale=(.13, .13, L / 2), size=2, bevel=.035)
        for i in range(int(L / .5)):
            K.prim("cube", "mo", (M.REDB(), M.CREAM())[i % 2], E, loc=(0, 0, .75 + .5 * i), scale=(.136, .136, .035), size=2, bevel=.01)
        m = K.pbr("hot", (.62, .20, .05), .25, .7, emit=(1, .20, .01), es=.0)
        self.h = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        K.prim("cone", "mo", m, E, loc=(0, 0, .17), rot=(PI, 0, PI / 4), radius1=.185, radius2=.012, depth=.36, vertices=4, bevel=.01)
        self.EY = []
        if eyes:
            for s in (-1, 1):
                K.prim("uv_sphere", "mo", M.CREAM(), E, loc=(s * .075, -.135, .60), scale=(.075, .045, .080), segments=30, ring_count=18)
                self.EY.append(K.prim("uv_sphere", "mo", M.BLACK(), E, loc=(s * .070, -.178, .59), scale=(.032, .014, .036), segments=22, ring_count=14))
            K.prim("uv_sphere", "mo", M.REDB(), E, loc=(0, -.155, .49), radius=.035, segments=24, ring_count=14)
            for s in (-1, 1):
                for k in (-1, 0, 1):
                    K.tube("mo", [(s * .03, -.15, .48), (s * .16, -.19, .48 + .04 * k)], .004, M.BLACK(), E)


def s_ask(S, T):
    """And now we take a sample. Have you a needle? A small one, please! Burghi rubs a spot on the ice wall with cotton, holds two claws a hair apart and shuts one eye."""
    M.air("day")
    G = M.Glacier(red=False)
    y0 = G.wall(.3, 1.) - 1.1
    b = M.burghi()
    PL = M.plaster(.9, None, (-1.3, min(G.wall(q, 1.9) for q in (-2., -1.6, -1.3, -.9, -.6)) - .10, 1.9))
    CT = M.chunk(None, .07, 3, R.mat("ctn", (.78, .74, .60), .95, bump=.8, bscale=20), .9, 3)
    M.key(1.2, (0, y0, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .45, .6))
        s = math.sin(lt * 7)
        bu(T, t, lt, b, 0, y0, lerp(.9, .0, k), look=(lerp(.5, 0, k), .0), wide=lerp(.7, .2, k), brow=lerp(.3, -.6, k), tilt=lerp(.05, .18, k), arms=(lerp(1.7 + .12 * s, 1.0, k), lerp(1.0, 2.0, k)), blink=lt - 2.6)
        bpy.context.view_layer.update()
        CT.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, .06, .02))
        cam((lerp(-1.2, .5, ease(u)), y0 - lerp(2.7, 2.0, u), lerp(1.0, 1.4, u)), (-.05, y0, 1.12), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_needle(S, T):
    """No. I have this needle. Ziad pulls a cloth from a tripod: the needle is twice as tall as he is, its brass shines; clank; Burghi looks up and up, then falls over backwards like a board."""
    M.air("day")
    M.Glacier(red=False)
    y = 5.2
    ML = Mole((.35, y + .4, .55), 3.0, False)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        K.tube("tr", [(.35 + 1.1 * math.cos(a), y + .4 + 1.1 * math.sin(a), 0), (.35 + .12 * math.cos(a), y + .4 + .12 * math.sin(a), 3.1)], .035, M.REDB())
    K.prim("torus", "tr", M.STEEL(), None, loc=(.35, y + .4, 3.1), major_radius=.22, minor_radius=.035, major_segments=50)
    n = 44
    CL = K.mesh("cl", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], M.LINEN(), None)
    CL.modifiers.new("t", "SOLIDIFY").thickness = .012
    z = M.ziad((1.35, y - .1, 0), -.5)
    b = M.burghi()
    M.key(1.4, (.1, y, 1.6))
    te = T.we(1)
    PF = W.Dots(70, (.80, .84, .66), .3, "pf")
    A = np.random.default_rng(3).random((70, 3))

    def anim(t, lt, u):
        g = seg(t, T.w(1) + .15, T.w(1) + .95)
        v = []
        for j in range(n):
            for i in range(n):
                p, q = -1 + 2 * i / (n - 1), -1 + 2 * j / (n - 1)
                r = max(abs(p), abs(q))
                a = math.atan2(q, p)
                rad = .18 + .75 * r ** 1.5 + .07 * r * math.sin(a * 9)
                x0, y0, z0 = .35 + rad * math.cos(a), y + .4 + rad * math.sin(a), 3.75 - 3.2 * r ** 1.3
                k = ease(g)
                x1, y1, z1 = 1.35 + .30 * p, y - .55 + .10 * q, .75 + .55 * r * math.sin(a * 2) * .5 + .1 * q
                v.append((lerp(x0, x1, k), lerp(y0, y1, k) - .5 * math.sin(PI * k), lerp(z0, z1, k) + 1.3 * math.sin(PI * k) * (1 - r * .6) + .1 * math.sin(p * 9 + lt * 9) * math.sin(PI * k)))
        CL.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        CL.data.update()
        ML.h.default_value = .9 * g
        zi(T, t, z, (.25, -.40, lerp(1.6, 1.05, ease(g)), -1.3, .4), (-.40, lerp(-.30, .22, ease(seg(g, .6, 1))), 1.35, -.8, .5), 1., brows=.6, yaw=-.2, blink=lt - 1.4)
        f0 = te + .55
        k = seg(t, f0, f0 + .55) ** 2
        up = ease(seg(t, T.w(1) + .7, te + .2))
        bu(T, t, lt, b, -.95, y - .35, -.35, look=(.7, .9 * up), wide=1.2 * up, brow=-1. * up, nod=-.25 * up, arms=(.9 + 1.2 * k, .9 + 1.2 * k), blink=(.08 if t > f0 else 9))
        b.rotation_euler = (-PI / 2 * k * .97, 0, -.35 * (1 - k))
        b.location = (-.95, y - .35 + .15 * k, .22 * k + .06 * abs(math.sin((t - f0) * 14)) * math.exp(-max(0, t - f0 - .5) * 5) * (k >= 1))
        q = np.clip((t - f0 - .5) * 1.4, 0, 1)
        an = 2 * PI * A[:, 0]
        PF.set(np.column_stack([-.95 + (.3 + 1.1 * q * A[:, 1]) * np.cos(an), y + .4 + (.3 + 1.0 * q * A[:, 1]) * np.sin(an), .06 + .5 * q * A[:, 2]]), .05 * (0 < q < 1) * (1 - q) * A[:, 1] + 1e-4)
        cam((lerp(-2.2, -.6, ease(u)), lerp(1.0, .3, u), lerp(.7, 1.7, u)), (.12, y, lerp(1.7, 1.35, u)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_up(S, T):
    """Get up, doctor, it is not for you. / I was not afraid! I was examining the floor! From the floor: Ziad bends down over us with an open hand; Burghi, flat on his back, rolls round and looks at the snow with his mirror."""
    M.air("day")
    M.Glacier(red=False)
    z = M.ziad((.55, 3.3, 0), -.45)
    b = M.burghi()
    M.key(1.2, (0, 2.6, .7))
    tb = T.w(3) - .15

    def anim(t, lt, u):
        k = ease(seg(t, tb, tb + .5))
        kk = ease(seg(u, .05, .2))
        zi(T, t, z, (.22, lerp(-.22, -.55, kk) + .15 * k, lerp(.95, .82, kk), -1.3, .5), (-.22, -.14, .95, -1.1, .5), 1., brows=.3, lean=.42 * (1 - .5 * k), pitch=.18, blink=lt - 1.0)
        s = math.sin(lt * 9) * k
        if k < .5:
            bu(T, t, lt, b, look=(.6, .6), wide=1.1, brow=-.9, arms=(1.5, 1.5), blink=lt - .5)
            b.rotation_euler, b.location = (-PI / 2 * .90, 0, 1.75), (.05, 2.35, .26 + .5 * math.sin(PI * k))
        else:
            bu(T, t, lt, b, look=(0, -.7 + 1.1 * seg(t, tb + 1.0, tb + 1.4)), wide=.6, brow=.8, tilt=.05 * s, arms=(2.0, 2.0), blink=t - tb - 1.7)
            b.rotation_euler, b.location = (PI / 2 * .62, 0, .15 + .06 * s), (-.25, 2.95 - .10 * u, .20 + .5 * math.sin(PI * k))
        cam((lerp(-1.0, .15, ease(u)), lerp(-.3, -.5, u), lerp(.45, .75, u)), (.10, 2.6, lerp(.95, .85, u)), 23, roll=lerp(.12, -.04, u))
        return {}
    return anim


def bore(w=3.4, d=9.):
    """The ice cut open round a shaft: green ice left and right of it, the light falls in from above. Returns set_depth(z): the hole is open down to z."""
    dk = K.pbr("bo", (.09, .46, .30), .08, coat=1., bump=.5, bscale=1.8, col2=(.24, .72, .48), cscale=.6, sss=.35)
    n, m = 60, 60
    v = [(x, .25 + .5 * K.fbm(x * .8, z * .8, 3, 4), z) for z in np.linspace(3, -d, m) for x in np.linspace(-w, w, n)]
    K.mesh("ib", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], dk, None)
    SH = K.mesh("sh", [(0, 0, 0)] * 240, [(4 * i + k, 4 * i + k + 1, 4 * i + k + 5, 4 * i + k + 4) for i in range(59) for k in range(3)], K.pbr("shm", (.02, .16, .10), .04, coat=1., emit=(1, .28, .02), es=.05), None)

    def depth(z, t):
        q = []
        for i in range(60):
            zz = lerp(3.2, z - .10, i / 59)
            r = (.20 + .02 * math.sin(zz * 9)) * min(1, (59 - i) / 4 + .02)
            q += [(-r, .02, zz), (-r * .5, .22, zz), (r * .5, .22, zz), (r, .02, zz)]
        SH.data.vertices.foreach_set("co", np.array(q, np.float32).ravel())
        SH.data.update()
    return depth


def s_mole(S, T):
    """This is a probe called the ice mole; its head is hot, it melts the way in front of it. The needle has got moon eyes, whiskers and a red nose; its copper head glows, the ice hisses, drops run up past it, it sinks slowly down through the green glass."""
    K.world((.03, .05, .035), 1)
    dp = bore()
    ML = Mole((0, -.02, 0), 2.6)
    l = K.light("POINT", (0, -.35, 0), 20, (1, .42, .10), .1)
    K.light("AREA", (-2.4, -3.4, 2.5), 300, (1, .82, .50), 1.6, (0, 0, -.5)).visible_glossy = False
    K.light("AREA", (2.8, -2.4, 0), 170, (.46, 1, .68), 1.6, (0, 0, -.5)).visible_glossy = False
    DR = W.Dots(220, (.70, 1, .84), .15, "dr")
    ST = W.Dots(120, (.84, .90, .74), .25, "st")
    A = np.random.default_rng(3).random((220, 4))

    def anim(t, lt, u):
        zz = lerp(.55, -.75, u)
        ML.E.location = (.012 * math.sin(lt * 31), -.02, zz)
        ML.E.rotation_euler = (0, .012 * math.sin(lt * 23), .25 * math.sin(lt * 1.4))
        for e, s in zip(ML.EY, (-1, 1)):
            e.location = (s * .070 + .02 * math.sin(lt * 1.6), -.178, .59 - .02)
        ML.h.default_value = 1.1 + .3 * math.sin(lt * 9)
        l.location, l.data.energy = (0, -.35, zz - .02), 20 + 5 * math.sin(lt * 13)
        dp(zz, t)
        f = (lt * 1.1 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        DR.set(np.column_stack([(.15 + .10 * f) * np.cos(an) * 1.2, -.16 + .05 * np.sin(an), zz + .02 + 1.5 * f * A[:, 2]]), .010 + .016 * A[:, 3] * (1 - f))
        q = f[:120]
        ST.set(np.column_stack([.5 * (A[:120, 1] - .5) * (1 + 1.6 * q), -.30 - .3 * q, zz + .1 + 1.1 * q]), .035 * np.sin(PI * q) * A[:120, 3])
        cam((lerp(.95, -.65, ease(u)), lerp(-2.4, -1.75, u), zz + lerp(1.5, .35, u)), (.0, 0, zz + lerp(.85, .50, u)), 27, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_quick(S, T):
    """And is it quick? Burghi with a stop watch and a chequered flag, in the start position, wheel smoking, next to the hole; the needle moves by a hair."""
    M.air("day")
    M.Glacier(red=False)
    y = 5.
    ML = Mole((.75, y + .2, .05), 2.0, False)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        K.tube("tr", [(.75 + .8 * math.cos(a), y + .2 + .8 * math.sin(a), 0), (.75 + .14 * math.cos(a), y + .2 + .14 * math.sin(a), 2.2)], .030, M.REDB())
    b = M.burghi()
    FG = K.empty("fg", (0, 0, 0))
    K.tube("fg", [(0, 0, -.1), (0, 0, .62)], .012, M.WOOD(), FG)
    SQ = [(K.prim("cube", "fg", (M.BLACK(), M.CREAM())[(i + j) % 2], FG, scale=(.045, .006, .045), size=2), i, j) for i in range(5) for j in range(4)]
    WC = K.empty("wc", (0, 0, 0))
    K.prim("cylinder", "wc", M.BRASS(), WC, rot=(PI / 2, 0, 0), radius=.11, depth=.05, vertices=60, bevel=.012)
    K.prim("cylinder", "wc", M.CREAM(), WC, loc=(0, -.027, 0), rot=(PI / 2, 0, 0), radius=.092, depth=.006, vertices=60)
    K.prim("cylinder", "wc", M.BRASS(), WC, loc=(0, 0, .13), radius=.02, depth=.05, vertices=20)
    HD = K.empty("hd", (0, -.034, 0), WC)
    K.prim("cube", "wc", M.REDB(), HD, loc=(0, 0, .035), scale=(.006, .003, .042), size=2)
    M.key(1.2, (.1, y, 1.1))
    SM = W.Dots(70, (.55, .60, .48), .1, "sm")
    A = np.random.default_rng(3).random((70, 3))

    def anim(t, lt, u):
        s = math.sin(lt * 14)
        ML.E.location.z = .05 - .02 * u
        ML.h.default_value = .8
        bu(T, t, lt, b, -.45, y - .1, .15, look=(.8, -.3), wide=.8, brow=.9, tilt=.04 * s, arms=(2.3 + .12 * s, 1.5), blink=lt - .9)
        bpy.context.view_layer.update()
        h, h2 = (bpy.data.objects["b_hand.%d" % q].matrix_world.translation for q in (1, -1))
        FG.location, FG.rotation_euler = h, (0, .25 + .12 * s, 0)
        for o, i, j in SQ:
            o.location = (.05 + .09 * i, .05 * math.sin(i * .9 - lt * 9) * i / 4, .58 - .09 * j)
        WC.location = h2 + Vector((-.02, -.08, .05))
        HD.rotation_euler.y = lt * 1.6
        f = (lt * 1.6 + A[:, 0]) % 1
        SM.set(np.column_stack([-.45 - .6 * f + .1 * (A[:, 1] - .5), y + .05 + .25 * (A[:, 2] - .5) * f, .06 + .25 * f]), .06 * np.sin(PI * f) * A[:, 1] + 1e-4)
        cam((lerp(-1.4, .3, ease(u)), y - lerp(3.0, 2.5, u), lerp(.8, 1.4, u)), (.12, y, 1.12), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_snail(S, T):
    """One metre an hour. The race on a metre stick of brass: a snail with number 1 and a scarf passes the glowing copper head as if it stood still, looks back and yawns."""
    K.world((.05, .05, .025), 1)
    H_.gradient((0, 9, -3), (34, 14), [(0, (.10, .20, .08)), (.45, (.34, .34, .10)), (.7, (.10, .34, .18)), (1, (.02, .15, .09))], .9)
    K.terrain("fl", R.mat("gsn", (.62, .68, .50), .8, bump=.4, bscale=9), (16, 12), 60, lambda x, y: .03 * K.fbm(x, y, 1, 3), None)
    K.light("AREA", (-3, -4, 4), 420, (1, .82, .50), 1.6, (0, 0, .4)).visible_glossy = False
    K.light("AREA", (3, -2, 3), 170, (.46, 1, .68), 1.6, (0, 0, .4)).visible_glossy = False
    K.light("AREA", (1, 3, 4), 300, (1, .76, .40), 1.6, (0, 0, .4)).visible_glossy = False
    K.prim("cube", "ru", M.YEL(), None, loc=(0, .48, .20), scale=(2.6, .03, .16), size=2, bevel=.01)
    for i in range(53):
        K.prim("cube", "ru", M.BLACK(), None, loc=(-2.6 + .1 * i, .445, .32 - (.05 if i % 10 == 0 else .03 if i % 5 == 0 else .018)), scale=(.006, .004, .05 if i % 10 == 0 else .03 if i % 5 == 0 else .018), size=2)
    ML = Mole((0, 0, 0), 2.4)
    ML.E.rotation_euler = (0, -PI / 2, 0)
    l = K.light("POINT", (.55, -.2, .4), 12, (1, .40, .08), .1)
    SN = K.empty("sn", (0, 0, 0))
    bm = R.mat("snb", (.50, .33, .10), .3, coat=.8, sss=.2)
    BD = K.tube("sb", [(-.40, 0, .03), (-.15, 0, .07), (.15, 0, .07), (.32, 0, .14), (.38, 0, .30)], .085, bm, SN, [.4, 1.1, 1.1, .95, .9])
    HD = K.empty("sh", (.39, 0, .34), SN)
    K.prim("uv_sphere", "sn", bm, HD, radius=.10, segments=36, ring_count=22)
    EY = []
    for s in (-1, 1):
        K.tube("sn", [(0, s * .04, .06), (.02, s * .07, .17)], .016, bm, HD)
        K.prim("uv_sphere", "sn", M.CREAM(), HD, loc=(.02, s * .07, .20), radius=.045, segments=26, ring_count=16)
        EY.append((K.prim("uv_sphere", "sn", M.BLACK(), HD, loc=(.03, s * .07, .20), radius=.020, segments=18, ring_count=12), s))
    MO = K.prim("uv_sphere", "sn", M.BLACK(), HD, loc=(.05, -.085, -.02), radius=.02, segments=20, ring_count=12)
    sp = []
    for q in np.linspace(0, 1, 60):
        a = q * 2 * PI * 2.4
        r = .02 + .23 * q ** 1.2
        sp.append((-.06 + r * math.cos(a), .10 * (1 - q) * 0 - .02, .33 + r * math.sin(a)))
    K.tube("sl", sp, .075, R.mat("sls", (.46, .09, .015), .2, coat=1., bump=.2, bscale=14), SN, [.3, .6, .9, 1.15])
    K.tube("sc", [(.36 + .10 * math.cos(a), .10 * math.sin(a), .22) for a in np.linspace(0, 2 * PI, 14)], .030, R.mat("scg", (.03, .26, .13), .95, bump=.6, bscale=40), SN)
    FT = K.tube("sc", [(.28, 0, .22), (.12, -.10, .24), (-.05, -.12, .27)], .028, R.mat("scg", (.03, .26, .13), .95), SN, [1, .9, .8])
    SL_ = K.mesh("tr", [(0, 0, 0)] * 80, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(39)], K.pbr("slm", (.70, .92, .70), .02, coat=1., alpha=.5), None)

    def anim(t, lt, u):
        ML.E.location = (-.95 + .02 * u, .10, .22)
        ML.E.rotation_euler = (0, -PI / 2, 0)
        ML.h.default_value = 1.0 + .3 * math.sin(lt * 9)
        l.location = (-.95 + .1, -.15, .40)
        x = lerp(-1.75, .55, u)
        c = 1 + .07 * math.sin(lt * 7)
        SN.location, SN.scale = (x, -.42, .04), (1.15 * c, 1.15, 1.15 * (2 - c))
        k = ease(seg(u, .62, .76))
        HD.rotation_euler = (0, 0, -2.3 * k)
        y_ = math.sin(PI * seg(u, .78, .98))
        MO.scale = (.022 + .01 * y_, .012, .010 + .045 * y_)
        for p, q in zip(FT.data.splines[0].bezier_points, range(3)):
            p.co.z = .22 + .03 * q + .04 * math.sin(lt * 8 - q)
        v = []
        for i in range(40):
            xx = lerp(-2.6, x - .3, i / 39)
            v += [(xx, -.50, .045), (xx, -.34, .045)]
        SL_.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        SL_.data.update()
        cam((lerp(-1.2, .55, ease(u)), lerp(-2.3, -2.0, u), lerp(.45, .85, u)), (lerp(-1.0, .05, ease(u)), 0, .32), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_granny(S, T):
    """My grandmother is quicker! And my grandmother is a fridge! On an ice road a round old fridge with a bun, glasses, a shawl and a walking stick shoots by on roller skates; Burghi on a small flag stand cheers; snow flies up behind her."""
    M.air("eve", 1.1)
    K.terrain("rd", M.SNOW(), (60, 40), 160, lambda x, y: .10 * K.fbm(x * .4, y * .4, 2, 4) + (.5 * K.fbm(x * .15, y * .15, 7, 4) + .9 if y > 4 else 0) * min(1, max(0, y - 4) / 5), None).location = (0, 3, 0)
    F = K.empty("fr", (0, 0, 0))
    wm = R.mat("frw", (.62, .56, .36), .16, coat=1.)
    K.prim("cube", "fr", wm, F, loc=(0, 0, .92), scale=(.40, .34, .70), size=2, bevel=.13)
    K.prim("cube", "fr", M.STEEL(), F, loc=(0, -.345, .72), scale=(.40, .006, .010), size=2)
    K.prim("cube", "fr", M.STEEL(), F, loc=(-.27, -.37, .52), scale=(.022, .03, .13), size=2, bevel=.012)
    sg = R.mat("bun", (.42, .42, .34), .85, bump=1., bscale=26)
    K.prim("uv_sphere", "fr", sg, F, loc=(0, .04, 1.64), scale=(.33, .28, .13), segments=40, ring_count=24)
    K.prim("uv_sphere", "fr", sg, F, loc=(0, .10, 1.82), radius=.15, segments=40, ring_count=24)
    K.tube("fr", [(-.24, .10, 1.84), (.24, .10, 1.90)], .012, M.REDB(), F)
    for s in (-1, 1):
        K.prim("uv_sphere", "fr", M.CREAM(), F, loc=(s * .14, -.33, 1.26), scale=(.10, .05, .11), segments=30, ring_count=18)
        K.prim("uv_sphere", "fr", M.BLACK(), F, loc=(s * .14 + .03, -.375, 1.25), scale=(.042, .02, .048), segments=22, ring_count=14)
        K.prim("torus", "fr", M.BRASS(), F, loc=(s * .14, -.38, 1.26), rot=(PI / 2, 0, 0), major_radius=.125, minor_radius=.012, major_segments=50)
    K.tube("fr", [(-.12, -.355, .98), (0, -.36, .93), (.12, -.355, .98)], .016, M.BLACK(), F)
    SHW = K.mesh("sw", [(-.44, -.36, 1.10), (.44, -.36, 1.10), (.46, .36, 1.12), (-.46, .36, 1.12), (-.50, -.42, .80), (0, -.44, .74), (.50, -.42, .80), (.52, .42, .60), (-.52, .42, .60)], [(0, 1, 6, 5, 4), (1, 2, 7, 6), (2, 3, 8, 7), (3, 0, 4, 8)], R.mat("shw", (.40, .06, .012), .95, bump=.8, bscale=30), F)
    SHW.location.z = -.18
    LG = []
    for s in (-1, 1):
        L_ = K.empty("lg", (s * .18, 0, .26), F)
        K.tube("lg", [(0, 0, 0), (0, 0, -.12)], .045, sg, L_)
        K.prim("cube", "lg", M.REDB(), L_, loc=(0, 0, -.14), scale=(.055, .14, .045), size=2, bevel=.03)
        for yy in (-.08, .08):
            K.prim("cylinder", "lg", M.YEL(), L_, loc=(0, yy, -.215), rot=(0, PI / 2, 0), radius=.042, depth=.09, vertices=26)
        LG.append((L_, s))
    ST = K.empty("st", (.52, -.1, .9), F)
    K.tube("st", [(0, 0, -.55), (0, 0, .15), (0, -.08, .20), (0, -.13, .14)], .018, M.WOOD(), ST)
    b = M.burghi()
    PF = W.Dots(300, (.86, .84, .66), .3, "pf")
    A = np.random.default_rng(3).random((300, 4))
    M.key(1., (0, 1.2, 1.1))
    for i in range(5):
        x = -5 + 2.5 * i
        K.tube("fp", [(x, 3.2, 0), (x, 3.2, 1.5)], .02, M.WOOD())
        K.mesh("fl", [(x, 3.2, 1.5), (x + .5, 3.2, 1.35), (x, 3.2, 1.2)], [(0, 1, 2)], (M.YEL(), M.REDB())[i % 2], None, smooth=False)

    def anim(t, lt, u):
        k = seg(u, .22, .95)
        x = lerp(-5.2, 5.6, k)
        s = math.sin(lt * 11)
        F.location, F.rotation_euler = (x, .75, .03 * abs(s)), (.0, -.05 + .05 * s, PI / 2 - .55)
        F.rotation_euler.x = .20
        for L_, sd in LG:
            L_.rotation_euler.x = .55 * math.sin(lt * 11 + (sd > 0) * PI)
        ST.rotation_euler.x = .9 + .5 * s
        lk = max(-1, min(1, (x - .3) / 2.2))
        j = abs(math.sin(lt * 7))
        bu(T, t, lt, b, .45, 2.1, .1, z=.10 * j, look=(lk, 0), wide=.9, brow=.6, yaw=.55 * lk, arms=(2.6 + .2 * s, 2.6 - .2 * s), blink=lt - 1.1)
        f = (lt * 1.5 + A[:, 0]) % 1
        PF.set(np.column_stack([x - .3 - 2.0 * f, .75 + .8 * (A[:, 1] - .5) * (.4 + f), .05 + .8 * A[:, 2] * np.sin(PI * f)]), .05 * A[:, 3] * (1 - f) * (0 < k < 1) + 1e-4)
        cx = lerp(-1.2, .8, ease(u))
        cam((cx, lerp(-3.0, -2.7, u), lerp(.75, 1.2, u)), (lerp(-.5, .55, ease(u)) + .22 * max(-2, min(2, x)), 1.2, .98), 24, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_wash(S, T):
    """And before it went down they sterilised it well. The needle in a bath cap sits in a glass cabin full of foam; two brushes go up and down, a shower rains on it, a bubble with its eyes in it; Ziad in a mask checks its feet with a lamp."""
    tk = M.tent()
    ML = Mole((.25, .75, .05), 1.5)
    V.lathe("cap", [(.24, 0), (.25, .03), (.23, .12), (.12, .21), (0, .23)], M.YEL(), ML.E, n=50).location.z = 1.78
    gl = K.pbr("cab", (.80, 1, .84), .02, coat=1., alpha=.13)
    K.prim("cylinder", "cb", gl, None, loc=(.25, .75, 1.15), radius=.62, depth=2.2, vertices=80)
    for zz in (.05, 2.25):
        K.prim("torus", "cb", M.BRASS(), None, loc=(.25, .75, zz), major_radius=.62, minor_radius=.035, major_segments=80)
    fo = K.pbr("fom", (.86, .84, .64), .15, coat=1., sss=.3)
    base = K.prim("uv_sphere", "fm", fo, None, radius=1, segments=24, ring_count=14)
    base.location = (0, -50, 0)
    FM = []
    for i in range(110):
        q = random.Random(i)
        o = bpy.data.objects.new("fm", base.data)
        K.link(o, None)
        a, r = q.uniform(0, 6.3), .52 * math.sqrt(q.random())
        r_ = q.uniform(.05, .14)
        o.location, o.scale = (.25 + r * math.cos(a), .75 + r * math.sin(a), .08 + .45 * q.random() ** 1.5), (r_,) * 3
        FM.append((o, o.location.z, q.uniform(0, 6)))
    BR = []
    for s in (-1, 1):
        e = K.empty("br", (0, 0, 0))
        K.prim("cylinder", "br", M.WOOD(), e, radius=.05, depth=.34, vertices=30)
        K.prim("cylinder", "br", R.mat("bri", (.05, .30, .13), .95, bump=1.5, bscale=50), e, radius=.11, depth=.26, vertices=40)
        K.tube("br", [(0, 0, .15), (s * .10, 0, .5), (s * .45, 0, .55)], .014, M.STEEL(), e)
        BR.append((e, s))
    V.lathe("sh", [(0, .12), (.03, .12), (.05, .06), (.17, .02), (.17, 0), (0, 0)], M.BRASS(), None, n=50).location = (.25, .75, 2.12)
    RN = W.Dots(200, (.74, 1, .84), .15, "rn")
    A = np.random.default_rng(3).random((200, 4))
    BU = [(K.prim("uv_sphere", "bu", K.pbr("bub", (.85, 1, .72), .02, coat=1., alpha=.20), None, radius=1, segments=36, ring_count=20), i) for i in range(12)]
    z = M.ziad((-1.0, .35, 0), .75)
    LP = K.empty("lp", (0, 0, 0))
    K.prim("cylinder", "lp", M.REDB(), LP, rot=(PI / 2, 0, 0), radius=.03, depth=.18, vertices=26)
    K.prim("cylinder", "lp", M.AMBER(6.), LP, loc=(0, -.095, 0), rot=(PI / 2, 0, 0), radius=.026, depth=.01, vertices=26)

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 5)
        ML.E.location, ML.E.rotation_euler = (.25, .75, .05 + .02 * abs(s)), (0, .05 * s, .35 * math.sin(lt * 1.3))
        for e, sd in zip(ML.EY, (-1, 1)):
            e.location = (sd * .070 + .02 * math.sin(lt * 2.4), -.178, .60 + .015 * math.sin(lt * 1.9))
        for e, sd in BR:
            e.location, e.rotation_euler = (.25 + sd * .27, .70, 1.05 + .45 * math.sin(lt * 4 + sd)), (0, 0, lt * 14 * sd)
        for o, zz, p in FM:
            o.location.z = zz + .02 * math.sin(lt * 3 + p)
        f = (lt * 1.6 + A[:, 0]) % 1
        RN.set(np.column_stack([.25 + .45 * (A[:, 1] - .5) * (.5 + f), .75 + .45 * (A[:, 2] - .5) * (.5 + f), 2.1 - 1.7 * f]), .006 + .008 * A[:, 3])
        for o, i in BU:
            g = (lt * .28 + i / 12) % 1
            q = random.Random(i)
            o.location = (.25 + .6 * math.sin(i * 2.4 + g * 4), .55 - .5 * g, .5 + 1.9 * g)
            o.scale = (q.uniform(.04, .11) * min(1, g * 6) * (g < .95) + 1e-4,) * 3
        zi(T, t, z, (.28, -.50, 1.05 + .08 * s, -1.4, .4), None, 1., brows=.4, yaw=.05, pitch=.18, lean=.12, blink=lt - 2.1)
        LP.location, LP.rotation_euler = z.matrix_world @ Vector((.27, -.62, 1.03 + .08 * s)), (-.3, 0, z.rotation_euler.z)
        cam((lerp(1.0, -.8, ease(u)), lerp(-2.6, -2.2, u), lerp(1.0, 1.6, u)), (-.15, .6, 1.10), 26, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_ill(S, T):
    """Why? Will the ice fall ill? Burghi lays his claw on the brow of the glacier lump in bed, who has a thermometer in the mouth, a scarf and a wet cloth on the head; it sneezes snow over him."""
    tk = M.tent()
    M.bed()
    E = K.empty("ic", (-.10, .50, .96))
    M.chunk(E, .42, 6, M.ICE(), .85)
    EY = []
    for s in (-1, 1):
        K.prim("uv_sphere", "ey", M.CREAM(), E, loc=(s * .12, -.33, .13), scale=(.075, .05, .080), segments=30, ring_count=18)
        EY.append(K.prim("uv_sphere", "ey", M.ICE(), E, loc=(s * .12, -.335, .17), scale=(.082, .055, .060), segments=30, ring_count=18))
        K.prim("uv_sphere", "ey", M.BLACK(), E, loc=(s * .11, -.378, .11), scale=(.030, .014, .034), segments=20, ring_count=12)
    K.tube("th", [(.05, -.34, -.05), (.22, -.62, .02)], .016, K.pbr("tgl", (.90, 1, .88), .03, coat=1., alpha=.6), E)
    K.tube("th", [(.05, -.34, -.05), (.16, -.52, -.005)], .008, M.REDB(), E)
    K.prim("cube", "cl", M.LINEN(), E, loc=(0, -.10, .37), rot=(.2, .04, 0), scale=(.20, .15, .025), size=2, bevel=.02)
    K.tube("sf", [(.40 * math.cos(a), .02 + .33 * math.sin(a), -.20 + .02 * math.sin(a * 3)) for a in np.linspace(0, 2 * PI, 20)], .065, R.mat("scr", (.50, .30, .02), .95, bump=1., bscale=34), E)
    V.lathe("qu", [(0, .14), (.5, .13), (.66, .06), (.70, 0)], R.mat("qlt", (.42, .06, .012), .9, bump=.5, bscale=12), None, n=60, sy=.52).location = (.32, .45, .80)
    b = M.burghi()
    SN = W.Dots(200, (.86, .92, .74), .3, "sn")
    A = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        tk(t)
        q = seg(u, .66, .74)
        s = math.sin(lt * 5)
        E.rotation_euler = (-.10 * math.sin(PI * seg(u, .5, .66)) + .25 * math.sin(PI * q), .02 * s, .10)
        E.scale = (1 + .10 * math.sin(PI * q),) * 3
        for o in EY:
            o.scale = (.082, .055, .060 + .030 * (.66 < u < .8))
        k = ease(seg(u, .72, .8))
        bu(T, t, lt, b, -.98, .10, .75, look=(.6, -.1), wide=.4 + .8 * k, brow=-.8, nod=.10 * (1 - k), tilt=-.12 * k, arms=(1.62, 1.0), blink=lt - 1.0)
        f = np.clip((u - .68) * 5 * (.6 + .6 * A[:, 0]), 0, 1)
        P0, P1 = np.array([-.12, .10, .95]), np.array([-.9, -.35, 1.35])
        P = P0 + (P1 - P0) * f[:, None] * 1.3 + (A[:, 1:4] - .5) * 1.0 * f[:, None]
        P[:, 2] -= .5 * f ** 2
        SN.set(P, .020 * A[:, 1] * (f > 0) * (f < 1) + 1e-5)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.4, -1.9, u), lerp(1.7, 1.4, u)), (-.32, .3, 1.10), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_gate(S, T):
    """So that we bring nothing alive in with it from our side. At the edge of the bore hole stands a barrier with a sentry box; a queue of small living things from our world with suitcases and sun hats wants to travel; Ziad, a giant, lets the barrier down; they sigh and turn round."""
    M.air("day")
    M.Glacier(red=False)
    y = 4.6
    NB = []
    for i in range(9):
        n = M.Neighbour(i + 2, (0, 0, 0), 0, .95)
        c = K.prim("cube", "sc", (M.LEATH(), M.REDB(), M.WOOD())[i % 3], n.E, loc=(.30, -.05, .14), scale=(.12, .045, .09), size=2, bevel=.015)
        K.tube("sc", [(.25, -.05, .23), (.26, -.05, .27), (.34, -.05, .27), (.35, -.05, .23)], .010, M.BRASS(), n.E)
        if i % 2 == 0:
            V.lathe("ht", [(.17, 0), (.18, .008), (.09, .02), (.085, .09), (0, .10)], M.YEL(), n.B, n=40).location.z = (.17, .30, .44, .36, .16, .28)[(i + 2) % 6]
        NB.append(n)
    BX = K.empty("bx", (.95, y + .3, 0))
    for i in range(6):
        K.prim("cube", "bx", (M.REDB(), M.CREAM())[i % 2], BX, loc=(0, 0, .15 + .28 * i), scale=(.26, .26, .14), size=2)
    V.lathe("bx", [(.42, 0), (.40, .04), (0, .34)], M.BRASS(), BX, n=4).location.z = 1.68
    BR = K.empty("br", (.62, y - .15, .52))
    for i in range(8):
        K.prim("cube", "br", (M.REDB(), M.CREAM())[i % 2], BR, loc=(-.12 - .24 * i, 0, 0), scale=(.12, .025, .04), size=2)
    K.prim("cube", "br", M.BRASS(), None, loc=(.62, y - .15, .27), scale=(.06, .06, .27), size=2, bevel=.01)
    V.lathe("ho", [(.55, .10), (.42, .14), (.32, .06), (.30, -.1)], M.DEEP(), None, n=60).location = (1.6, y + .1, -.02)
    z = M.ziad((1.75, y + .55, 0), -.65)
    M.key(1.2, (0, y, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .48))
        BR.rotation_euler.y = lerp(1.25, 0, k) + .05 * math.sin(lt * 20) * math.exp(-max(0, u - .48) * 30) * (u > .48)
        zi(T, t, z, None, (-.52, -.40, lerp(1.35, .98, k), -1.0, .4), 1., brows=lerp(.3, -.3, k), yaw=.05, pitch=.22, blink=lt - 1.7)
        tr = ease(seg(u, .66, .85))
        for i, n in enumerate(NB):
            x = min(-1.75 - .0 * i, -1.75) - .62 * i + 1.55 * min(1, u / .34) - .9 * max(0, u - .8) * 5 * .3
            n.E.location = (x + 1.0, y - .15 + .12 * math.sin(i * 2), .05 * abs(math.sin(lt * 8 + i)) * (u < .34 or u > .8))
            n.E.rotation_euler.z = lerp(PI / 2 - .5, -PI / 2 + .3, tr)
            n.act(t, (.4 * (1 - tr), .5 * (1 - tr) - .3 * tr), .8 * (.45 < u < .7), 0, .10 * math.sin(PI * seg(u, .5, .66)))
        cam((lerp(-1.6, .2, ease(u)), y - lerp(2.9, 2.7, u), lerp(.55, 1.25, u)), (lerp(-.35, .30, ease(u)), y, lerp(.62, .78, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_alive(S, T):
    """Something alive? Have they got... living things? Very near: Burghi's two eyes over the edge of the bore hole, from inside: we look up the shaft at him; warm light from below on his face; his voice falls down to us."""
    K.world((.03, .05, .035), 1)
    n, m = 60, 60
    v = []
    for j in range(m):
        zz = -5.5 + 5.6 * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .62 * (1 + .14 * K.fbm(math.cos(a) * 1.5, math.sin(a) * 1.5, zz * 1.2, 4)) + 14 * max(0, zz - .02) ** 1.2
            v.append((r * math.cos(a), r * math.sin(a), zz))
    K.mesh("sh", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], M.DEEP(), None)
    K.prim("cylinder", "sk", K.pbr("sky", (.3, .6, .35), 1., emit=(.36, .62, .30), es=.9), None, loc=(0, 0, 14), radius=30, depth=.1, vertices=60)
    b = M.burghi(steth=False)
    K.light("POINT", (.1, -.1, -1.2), 45, (1, .62, .26), .3)
    K.light("AREA", (-1.6, -1.2, 2.6), 160, (1, .84, .52), 1., (0, 0, .2)).visible_glossy = False
    K.light("AREA", (1.6, 1.0, 2.2), 100, (.46, 1, .68), 1., (0, 0, .2)).visible_glossy = False
    DR = W.Dots(60, (.74, 1, .84), .2, "dr")
    A = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .25))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, look=(.25 * math.sin(lt * 1.6), 0), wide=1.1, brow=-.7, tilt=.0, arms=(2.0, 2.0), blink=lt - 1.3)
        b.rotation_euler = (PI / 2, 0, .06 * s)
        b.location = (.04 * s, lerp(1.9, 1.08, k), lerp(.75, .42, k))
        f = (lt * .7 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        DR.set(np.column_stack([.5 * np.cos(an), .5 * np.sin(an), .3 - 4.5 * f ** 1.6]), .012 + .010 * A[:, 2])
        cam((lerp(.18, -.12, u), lerp(-.16, .10, u), lerp(-3.6, -2.2, ease(u))), (0, .02, .4), 24, roll=lerp(-.35, .25, u))
        return {}
    return anim


def s_through(S, T):
    """(no words) A click deep in the ice: the copper point breaks through the roof of a black hollow; amber light falls into the dark; the dark water climbs up in the glass tube inside the needle."""
    K.world((.035, .060, .042), 1)
    K.light("AREA", (-3, -3, -1.6), 230, (.36, 1, .62), 2.5, (0, 0, .3)).visible_glossy = False
    K.light("AREA", (4, 3, -1.8), 200, (1, .66, .28), 2.5, (0, 0, .3)).visible_glossy = False
    dk = K.pbr("rf", (.05, .30, .20), .07, coat=1., bump=.5, bscale=1.6, col2=(.14, .50, .34), cscale=.7, sss=.3)
    K.terrain("rf", dk, (12, 12), 160, lambda x, y: .35 * K.fbm(x * .7, y * .7, 2, 5) - .25 * math.exp(-(x * x + y * y) / .4), None)
    WT = K.prim("cube", "wt", K.pbr("bw", (.014, .012, .006), .03, coat=1., bump=.12, bscale=2.5), None, loc=(0, 0, -2.3), scale=(8, 8, .1), size=2)
    ML = Mole((0, 0, 0), 2.2, False)
    l = K.light("POINT", (0, 0, 0), 4, (1, .48, .12), .06)
    l2 = K.light("SPOT", (0, 0, 0), 300, (1, .60, .22), .04, (0, 0, -3), None, 60, .7)
    CH = [(M.chunk(None, random.Random(i).uniform(.02, .09), i, M.DEEP(), .8, 1), random.Random(i + 50)) for i in range(30)]
    CP = [(o, q.uniform(0, 6.3), q.uniform(.2, 1), q.uniform(0, .15)) for o, q in CH]
    TU = K.tube("tu", [(.30, -.05, .4), (.30, -.05, 3.)], .05, K.pbr("tgl", (.86, 1, .84), .02, coat=1., alpha=.25), ML.E)
    LQ = K.prim("cylinder", "lq", K.pbr("lqd", (.30, .10, .012), .05, coat=1., emit=(1, .24, .01), es=.25), ML.E, loc=(.30, -.05, .4), radius=.040, depth=1., vertices=30)

    def anim(t, lt, u):
        k = seg(u, .16, .30)
        zz = lerp(.05, -.62, ease(k)) - .10 * u
        ML.E.location = (.01 * math.sin(lt * 40) * (u < .2), 0, zz)
        ML.h.default_value = 1.2
        l.location, l.data.energy = (0, -.3, zz - .1), 4 + 16 * k
        l2.location, l2.data.energy = (0, 0, zz - .05), 1 + 900 * k
        for o, a, r, d in CP:
            f = max(0, lt - .2 * lt / max(u, .01) - d)
            o.location = (r * .55 * math.cos(a) * (1 + f), r * .55 * math.sin(a) * (1 + f), -.30 - 3.2 * f * f)
            o.scale = (float(f > 0) + 1e-4,) * 3
            o.rotation_euler = (f * 7, f * 5, a)
        h = 2.2 * ease(seg(u, .45, .98)) + .02
        LQ.scale.z, LQ.location.z = h, .4 + h / 2
        cam((lerp(1.9, -1.1, ease(u)), lerp(-2.6, -2.9, u), lerp(-1.7, -1.35, u)), (0, 0, lerp(-.45, -.75, u)), 24, roll=lerp(.20, -.08, u))
        return {}
    return anim
