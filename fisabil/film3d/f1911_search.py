"""FILM 19, scene 11: full inspection.

Lines: 0 B from today, a full inspection! Not one seed gets through! | 1 Z and this really happens: the scientists inspect their clothes and bags before they go ashore | 2 B and you too! Your hair, Ziad! | 3 Z my hair? There is nothing in my hair! | (rummaging; clink; clonk; chirp) 4 B a comb, and a spoon, and... a bird?! |
5 Z this is not mine! I swear to you! | 6 B we inspected everything! So how did the tomatoes get in? | 7 Z this is an excellent question. All doors are closed... but one, that nobody inspected | 8 B which door? Speak! | 9 Z come, let us go back to the scene of the crime.
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(1) - .3, f=live(s_brush)), dict(t0=w(2) - .3, f=live(s_you)), dict(t0=w(3) - .3, f=live(s_mirror)), dict(t0=e(3) + .25, f=live(s_rummage)), dict(t0=w(4) - .3, f=live(s_bird)), dict(t0=w(5) - .3, f=live(s_swear)),
            dict(t0=w(6) - .3, f=live(s_mess)), dict(t0=w(7) - .3, f=live(s_doors)), dict(t0=w(8) - .3, f=live(s_lamp)), dict(t0=w(9) - .3, f=live(s_go))]


def scan(loc=(0, 0, 0), rot=0.):
    """A home-made scanner arch: driftwood posts, brass coil, lamps in green and red-orange. Returns (E, lamps)."""
    E = K.empty("sc", loc)
    E.rotation_euler.z = rot
    for q in (-1, 1):
        K.prim("cube", "sc", A.WOOD(), E, loc=(q * .72, 0, 1.05), scale=(.09, .14, 1.05), size=2, bevel=.02)
        K.tube("sc", [(q * .72 + .13 * math.cos(i * .55), .17 * math.sin(i * .55), .25 + .0155 * i) for i in range(100)], .012, I.GOLD(), E)
    K.prim("cube", "sc", I.OFFI(), E, loc=(0, 0, 2.18), scale=(.95, .17, .12), size=2, bevel=.03)
    LP = []
    for i in range(7):
        m = K.pbr("scl%d" % i, (.1, .2, .1), .3, emit=(.10, .9, .16) if i % 2 else (1, .22, .01), es=2.)
        o = K.prim("uv_sphere", "sc", m, E, loc=(-.72 + .24 * i, -.17, 2.18), radius=.050, segments=24, ring_count=14)
        LP.append(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    return E, LP


def s_hall(S, T):
    """From today, a full inspection! The customs hall under the open sky: a rattling conveyor belt out of an old fishing net and barrels, on it bags, boots, a teapot; the arch of coils blinks; Burghi with two brushes stands in it like a conductor."""
    h = I.lava(look="sea", k=1.55, seed=81, amp=.04, clear=3)
    AR, LP = scan((.75, 2.7, h(.75, 2.7)))
    BT = K.empty("bt", (-.55, 1.35, h(-.5, 1.3)))
    BL = M.sheet("bl", 60, 6, lambda a, b: (0, 0, 0), R.mat("blt", (.10, .085, .05), .9, bump=1., bscale=40), BT)
    RO = [K.prim("cylinder", "ro", I.GOLD(), BT, loc=(-2.0 + .5 * i, 0, .60), rot=(PI / 2, 0, 0), radius=.09, depth=.72, vertices=30) for i in range(7)]
    for x in (-1.6, 0, 1.0):
        K.prim("cylinder", "ba", (I.VERM, I.OFFI, I.VERM)[int(x > -1) + int(x > .5)](), BT, loc=(x, 0, .24), radius=.24, depth=.50, vertices=50, bevel=.02)
    q = random.Random(4)
    GD = []
    for i in range(8):
        e = K.empty("gd", (0, 0, 0), BT)
        if i % 4 == 0:
            K.prim("cube", "gd", A.LEATH(), e, loc=(0, 0, .16), scale=(.20, .11, .15), size=2, bevel=.03)
            K.tube("gd", [(-.07, 0, .30), (0, 0, .38), (.07, 0, .30)], .014, I.GOLD(), e)
        elif i % 4 == 1:
            K.prim("uv_sphere", "gd", I.OFFI(), e, loc=(0, 0, .15), scale=(.17, .13, .16), segments=30, ring_count=18)
            K.tube("gd", [(.14, 0, .15), (.24, 0, .18), (.28, 0, .27)], .022, I.OFFI(), e)
            K.prim("uv_sphere", "gd", I.GOLD(), e, loc=(0, 0, .32), radius=.025, segments=16, ring_count=10)
        elif i % 4 == 2:
            for s in (-1, 1):
                V.lathe("gd", [(.055, 0), (.06, .12), (.07, .24), (.06, .24), (.05, .04)], I.YEL(), e, n=24).location = (s * .08, .02, .03)
                K.prim("uv_sphere", "gd", I.YEL(), e, loc=(s * .08, -.05, .045), scale=(.06, .12, .045), segments=20, ring_count=12)
        else:
            K.prim("cylinder", "gd", I.VERM(), e, loc=(0, 0, .12), rot=(0, PI / 2, 0), radius=.11, depth=.34, vertices=30, bevel=.03)
            K.tube("gd", [(-.10, 0, .20), (0, 0, .30), (.10, 0, .20)], .012, A.CREAM(), e)
        GD.append(e)
    b = I.burghi()
    BR = [K.empty("br", (0, 0, 0)) for _ in range(2)]
    for e in BR:
        K.prim("cube", "br", A.WOOD(), e, scale=(.045, .13, .02), size=2, bevel=.012)
        for i in range(24):
            K.prim("cylinder", "br", A.CREAM(), e, loc=(-.03 + .03 * (i % 3), -.11 + .031 * (i // 3), .05), radius=.010, depth=.075, vertices=8)
    I.key(1.45, (0, 2, 1.2))
    X = np.linspace(-2.2, 1.2, 60)

    def anim(t, lt, u):
        z_ = .705 + .012 * np.abs(np.sin(X * 6.28 + lt * 5))
        A.put(BL, np.stack([np.tile(X, 6), np.repeat(np.linspace(-.33, .33, 6), 60), np.tile(z_, 6)], 1))
        for o in RO:
            o.rotation_euler.y = lt * 5
        for i, e in enumerate(GD):
            f = (i / 8 + lt * .085) % 1
            e.location, e.rotation_euler = (-2.4 + 3.9 * f, .06 * math.sin(i * 2), .71 + .02 * abs(math.sin(lt * 11 + i)) - 2.5 * max(0, f - .92)), (0, .04 * math.sin(lt * 11 + i), i * .7)
        for i, l in enumerate(LP):
            l.default_value = 2.2 if (int(lt * 6) + i) % 3 == 0 else .15
        s = math.sin(lt * 5.5)
        bu(T, t, lt, b, .75, 2.25, -.25, z=h(.75, 2.25) + .03, look=(-.2, -.1), wide=.4, brow=-.7, tilt=.07 * s, nod=.04, arms=(1.9 + .55 * s, 1.9 - .55 * s), blink=lt - 1.5)
        bpy.context.view_layer.update()
        for i, e in zip((-1, 1), BR):
            e.location, e.rotation_euler = bpy.data.objects["b_hand.%d" % i].matrix_world.translation + Vector((0, -.04, .04)), (.4, .4 * s, 0)
        cam((lerp(-1.6, .35, ease(u)), lerp(-1.35, -1.2, u), lerp(1.75, 1.40, u)), (lerp(-.15, .22, u), 2.0, lerp(1.0, 1.12, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_brush(S, T):
    """This really happens: the scientists inspect their clothes and bags before they go ashore. On the boat: three scientists in line brush each other's backs, turn pockets inside out, one looks into a boot with a lens; Ziad ticks a list; the island waits."""
    tick, sh = I.sea(.12, look="lemon", k=1.45, w=14)
    D_ = K.empty("dk", (0, 2.4, 0))
    for i in range(16):
        K.prim("cube", "dk", A.WOOD(), D_, loc=(0, -1.2 + .22 * i, .30), scale=(3.2, .104, .03), size=2, bevel=.008)
    for x in (-2.6, -1.3, 0, 1.3, 2.6):
        K.tube("rl", [(x, 1.9, .3), (x, 1.9, 1.15)], .03, A.CREAM(), D_)
    for z_ in (.75, 1.15):
        K.tube("rl", [(-3.2, 1.9, z_), (3.2, 1.9, z_)], .025, A.CREAM(), D_)
    IS = K.terrain("is", I.LAVA(), (34, 12), 180, lambda x, y: 3.1 * math.exp(-((x + 4) ** 2 + y * y) / 9) + 2.5 * math.exp(-((x - 4) ** 2 + y * y) / 10) + .3 * K.fbm(x, y, 3, 4) * math.exp(-(x * x + y * y) / 60) - .5, None)
    IS.location = (2, 26, 0)
    MS = [A.Man((0, 0, 0), 0, c, hat=ht, beard=bd, glasses=g, s=1.) for c, ht, bd, g in (((.10, .24, .15), "cap", (.42, .20, .05), True), ((.55, .30, .04), None, (.12, .06, .02), False), ((.45, .10, .03), "ear", None, True))]
    BR = [K.empty("br", (0, 0, 0)) for _ in range(2)]
    for e in BR:
        K.prim("cube", "br", A.WOOD(), e, scale=(.10, .03, .02), size=2, bevel=.01)
        K.prim("cube", "br", A.CREAM(), e, loc=(0, 0, -.035), scale=(.09, .024, .02), size=2)
    BO = V.lathe("bo", [(.075, 0), (.08, .18), (.095, .34), (.085, .34), (.07, .06)], I.YEL(), None, n=36)
    BO2 = K.prim("uv_sphere", "bo", I.YEL(), BO, loc=(0, -.07, .03), scale=(.075, .16, .055), segments=26, ring_count=16)
    LN = I.magnifier(None, .7)
    z = I.ziad((1.35, 2.3, .33), -.45)
    CB = K.prim("cube", "cb", A.WOOD(), None, scale=(.13, .012, .17), size=2, bevel=.008)
    K.prim("cube", "cb", A.PAPER(), CB, loc=(0, -1.3, -.05), scale=(.88, .2, .88), size=2)
    DU = W.Dots(900, (.75, .70, .40), .2, "du")
    d = np.random.default_rng(3).random((900, 5))
    I.key(1.5, (0, 2, 1.4))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 7)
        for m_, x, r in zip(MS, (-1.65, -.90, -.10), (PI / 2, PI / 2, .3)):
            m_.E.location, m_.E.rotation_euler.z = (x, 2.2, .33 + .012 * math.sin(lt * 3 + x)), r
        MS[0].arm(1, (.14, -.52, 1.12 + .10 * s))
        MS[0].arm(-1, (-.10, -.44, .95))
        MS[1].arm(1, (.14, -.58, 1.12 - .10 * s))
        MS[1].arm(-1, (-.30, -.10, 1.35))
        MS[2].arm(1, (.16, -.36, 1.30 + .02 * s))
        MS[2].arm(-1, (-.12, -.34, 1.02))
        MS[0].look(.2, 0, 1, .1)
        MS[1].look(.2, 0, 1 if lt % 2.3 > .12 else .08, .5 * abs(s))
        MS[2].look(-.3, -.6, 1, .1)
        bpy.context.view_layer.update()
        for m_, e in zip(MS, BR):
            e.location, e.rotation_euler = m_.E.matrix_world @ Vector((.14, -.60, 1.12 + (.10 if m_ is MS[0] else -.10) * s)), (0, 0, 0)
        BO.location, BO.rotation_euler = MS[2].E.matrix_world @ Vector((-.12, -.42, .86)), (.35, 0, .3)
        LN.location, LN.rotation_euler = MS[2].E.matrix_world @ Vector((.10, -.42, 1.42)), (-.7, 0, .3)
        g = (d[:, 0] + lt * .9) % 1
        k = (d[:, 1] > .5)
        DU.set(np.column_stack([np.where(k, -1.12, -.36) + .25 * (d[:, 2] - .5) * (1 + g), 2.0 + .3 * (d[:, 3] - .5), 1.45 - .9 * g * g]), (.003 + .006 * d[:, 4]) * (1 - g) + 1e-5)
        q = math.sin(lt * 6)
        zi(T, t, z, (.16 + .03 * q, -.40, 1.24 + .02 * q, .2, .1), (-.18, -.36, 1.14, .3, .1), 1., yaw=-.35 + .5 * seg(u, .5, .62), pitch=.16 * (1 - seg(u, .5, .62)), brows=.3, blink=lt - 1.4)
        CB.location, CB.rotation_euler = z.matrix_basis @ Vector((-.06, -.42, 1.20)), (-.8, 0, z.rotation_euler.z)
        cam((lerp(-1.5, .85, ease(u)), lerp(-1.2, -1.0, u), lerp(1.65, 1.85, u)), (lerp(-.30, .15, u), 2.6, lerp(1.32, 1.40, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_you(S, T):
    """And you too! Your hair, Ziad! Burghi rolls up a small ladder, big gloves, a head lamp; claws snap over Ziad's bun; Ziad ducks."""
    h = I.lava(look="sea", k=1.55, seed=82, amp=.05, clear=2)
    AR, LP = scan((-.1, 3.1, h(0, 3.1)))
    z = I.ziad((-.42, 1.55, h(-.42, 1.55) + .01), .25)
    b = I.burghi()
    BX = K.prim("cube", "bx", A.WOOD(), None, loc=(.52, 1.70, h(.5, 1.7) + .30), scale=(.30, .28, .30), size=2, bevel=.02)
    K.prim("cube", "bx", I.VERM(), None, loc=(.52, 1.41, h(.5, 1.7) + .30), scale=(.20, .01, .10), size=2, bevel=.005)
    LN = I.magnifier(None, .9)
    I.key(1.4, (0, 1.6, 1.5))

    def anim(t, lt, u):
        for i, l in enumerate(LP):
            l.default_value = 2.2 if (int(lt * 7) + i) % 2 == 0 else .15
        s = math.sin(lt * 7)
        k = ease(seg(u, .25, .55))
        bu(T, t, lt, b, .50 - .10 * k, 1.66, -.95, z=h(.5, 1.7) + .64, look=(-.6, -.2), wide=.5, brow=-.6, nod=.12, tilt=-.14 * k + .04 * s, arms=(1.75 + .15 * s, 1.4), blink=lt - 1.6)
        bpy.context.view_layer.update()
        LN.location, LN.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((-.04, -.05, .22)), (.1, -.3 - .1 * s, -.4)
        zi(T, t, z, (.38, -.26, 1.52 + .02 * s, -1.4, .6), (-.42, -.26, 1.50 - .02 * s, -1.4, .6), ease(seg(u, .3, .5)), yaw=.55 - .5 * k, pitch=.12 * k, brows=.7, blink=lt - 1.0, tilt=-.14 * k)
        cam((lerp(-.95, .50, ease(u)), lerp(-1.05, -.80, u), lerp(1.40, 1.62, u)), (.0, 1.6, lerp(1.38, 1.44, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_mirror(S, T):
    """My hair? There is nothing in my hair! Close on Ziad, hand to his chest, sure of himself; from behind the bun a green stalk rises, then a small fork, looks round and dives again."""
    h = I.lava(look="sea", k=1.55, seed=83, amp=.05, clear=2)
    z = I.ziad((0, 1.45, h(0, 1.45) + .01), .05)
    F = K.empty("fk", (0, 0, 0))
    K.tube("fk", [(0, 0, -.30), (0, 0, .02)], .009, A.STEEL(), F)
    for i in range(3):
        K.tube("fk", [(0, 0, .02), ((i - 1) * .022, 0, .045), ((i - 1) * .022, 0, .12)], .006, A.STEEL(), F)
    SP, lv = I.sprout((0, 0, 0), .8)
    I.key(1.4, (0, 1.4, 1.6))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.44, -.28, 1.30 + .06 * s, -1.4, .9), (.0, -.24, 1.30 + .01 * s, .3, .2), ease(seg(u, .02, .2)), yaw=.20 * s, pitch=-.03, brows=.4, blink=lt - 1.1, tilt=.05 * s)
        bpy.context.view_layer.update()
        H = z.matrix_world @ z.pose.bones["FK-Head"].matrix
        p = z.matrix_basis @ Vector((0, .10, 1.86))
        a = math.sin(PI * seg(u, .22, .60))
        c = math.sin(PI * seg(u, .48, .92))
        SP.location, SP.rotation_euler = p + Vector((.05, .06, -.30 + .24 * a)), (.1, .25 + .2 * math.sin(lt * 5), 0)
        F.location, F.rotation_euler = p + Vector((-.06, .06, -.30 + .26 * c)), (0, -.25, 1.4 * math.sin(lt * 4))
        cam((lerp(.62, -.42, ease(u)), lerp(-.35, -.15, u), lerp(1.62, 1.72, u)), (.0, 1.5, lerp(1.62, 1.66, u)), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_rummage(S, T):
    """Rummaging: from above into the hair: a forest of black curls; Burghi's claws dig like a crane, throw things out: buttons, a key, a paper boat, a pencil; they fly toward us."""
    I.air("sea", 1.6)
    K.terrain("fl", I.LAVA(), (60, 50), 130, lambda x, y: .5 * K.fbm(x * .3, y * .3, 4, 4), None).location = (0, 16, -2.4)
    hr = R.mat("hrm", (.012, .010, .008), .5, bump=.5, bscale=40, coat=.3)
    K.prim("uv_sphere", "hs", hr, None, loc=(0, 1.9, -1.35), scale=(1.95, 1.55, 1.6), segments=60, ring_count=34)
    q = random.Random(5)
    CL = []
    for i in range(210):
        a, r = i * 2.4, 1.62 * math.sqrt((i + .5) / 210)
        x, y = r * math.cos(a), 1.9 + .85 * r * math.sin(a)
        z_ = -1.35 + 1.6 * math.sqrt(max(0, 1 - (x / 1.95) ** 2 - ((y - 1.9) / 1.55) ** 2))
        n, L_, rr = q.uniform(1.6, 2.6), q.uniform(.42, .66), q.uniform(.045, .07)
        c = K.tube("cl", [(rr * math.cos(j * n * PI / 6), rr * math.sin(j * n * PI / 6), L_ * j / 14) for j in range(15)], .034, hr, None, [1.1] * 8 + [.9] * 5 + [.6, .2])
        c.location, c.rotation_euler = (x, y, z_ - .08), (q.uniform(-.2, .2) - .35 * (y - 1.9), q.uniform(-.2, .2) + .35 * x, a)
        CL.append(c)
    cl = K.pbr("clw", (.80, .24, .05), .4, coat=.4)
    AR = []
    for s in (-1, 1):
        E = K.empty("ar", (0, 0, 0))
        K.tube("ar", [(s * 1.6, .9, 2.0), (s * .5, .3, 1.2), (0, 0, .35)], .085, A.STEEL(), E)
        K.prim("uv_sphere", "ar", A.CREAM(), E, loc=(0, 0, .28), radius=.15, segments=30, ring_count=18)
        for j in (-1, 1):
            K.tube("ar", [(j * .05, 0, .22), (j * .22, 0, .08), (j * .15, 0, -.14)], .058, cl, E, [1, 1.1, .7])
        AR.append((E, s))
    TH = []
    for i in range(9):
        e = K.empty("th", (0, 0, 0))
        k = i % 5
        if k == 0:
            K.prim("cylinder", "th", (I.VERM, I.GOLD)[i % 2](), e, radius=.12, depth=.035, vertices=40, bevel=.01)
            for a in range(4):
                K.prim("cylinder", "th", A.BLACK(), e, loc=(.035 * math.cos(a * PI / 2), .035 * math.sin(a * PI / 2), .0), radius=.014, depth=.04, vertices=12)
        elif k == 1:
            K.prim("torus", "th", I.GOLD(), e, major_radius=.08, minor_radius=.02, major_segments=36)
            K.tube("th", [(.08, 0, 0), (.34, 0, 0)], .018, I.GOLD(), e)
            for x in (.26, .32):
                K.prim("cube", "th", I.GOLD(), e, loc=(x, -.04, 0), scale=(.014, .04, .014), size=2)
        elif k == 2:
            K.mesh("th", [(-.24, 0, .06), (.24, 0, .06), (.12, .07, -.06), (-.12, .07, -.06), (.12, -.07, -.06), (-.12, -.07, -.06), (0, 0, .24)], [(0, 1, 2, 3), (1, 0, 5, 4), (2, 4, 5, 3), (3, 2, 6), (5, 4, 6)], A.PAPER(), e, smooth=False)
        elif k == 3:
            K.prim("cylinder", "th", I.YEL(), e, rot=(0, PI / 2, 0), radius=.030, depth=.38, vertices=6)
            K.prim("cone", "th", A.CREAM(), e, loc=(.22, 0, 0), rot=(0, PI / 2, 0), radius1=.030, radius2=.004, depth=.07, vertices=12)
        else:
            I.sprout((0, 0, 0), 1.1, e)
        TH.append(e)
    I.key(1.5, (0, 1.8, .6))

    def anim(t, lt, u):
        for E, s in AR:
            p = lt * 5 + (0 if s < 0 else PI)
            E.location = (s * (.42 + .16 * math.sin(p * .7)), 1.65 + .18 * math.cos(p * .6), .42 + .34 * math.sin(p))
            E.rotation_euler = (0, .25 * math.sin(p + 1), .3 * math.sin(p))
        for i, c in enumerate(CL):
            c.rotation_euler.z = i * 2.4 + .25 * math.sin(lt * 6 + i)
        for i, e in enumerate(TH):
            g = (lt * .75 + i / 9) % 1
            a = i * 2.4
            e.location = (.2 * math.cos(a) + 1.0 * g * math.cos(a), 1.6 - 1.7 * g, .2 + 2.9 * g - 1.7 * g * g)
            e.rotation_euler = (7 * g + i, 5 * g, 3 * g)
        cam((lerp(-.55, .45, u), lerp(-.85, -.65, u), lerp(1.95, 1.7, u)), (0, 1.75, lerp(.30, .40, u)), 21, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_bird(S, T):
    """A comb, and a spoon, and... a bird?! On Burghi's desk the finds lie in a row: he lays down the comb, the spoon; on his claw sits a small yellow bird and sings into his face."""
    h = I.lava(look="lemon", k=1.4, seed=84, amp=.05, clear=2)
    D_ = I.post((0, 1.05, h(0, 1.05)), 0., lamp=False)
    z0 = h(0, 1.05) + .745
    b = I.burghi()
    CM = K.empty("cm", (0, 0, 0))
    K.prim("cube", "cm", I.VERM(), CM, scale=(.14, .022, .010), size=2, bevel=.006)
    for i in range(14):
        K.prim("cube", "cm", I.VERM(), CM, loc=(-.13 + .02 * i, -.045, 0), scale=(.005, .035, .007), size=2)
    SN = K.empty("sn", (0, 0, 0))
    K.prim("uv_sphere", "sn", A.STEEL(), SN, loc=(0, -.12, .01), scale=(.045, .065, .014), segments=30, ring_count=16)
    K.tube("sn", [(0, -.06, .01), (0, .05, .02), (0, .16, .008)], .010, A.STEEL(), SN)
    BI, HD, (BU_, BD) = I.bird(None, 1.2)
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        k1, k2 = ease(seg(u, .05, .16)), ease(seg(u, .26, .37))
        CM.location, CM.rotation_euler = (.22, .92, z0 + .02 + .35 * (1 - k1)), (0, .6 * (1 - k1), .25)
        SN.location, SN.rotation_euler = (.46, .95, z0 + .01 + .40 * (1 - k2)), (.5 * (1 - k2), 0, -.2)
        if k2 <= 0:
            SN.location.z = -5
        up = ease(seg(u, .44, .58))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .06, 1.55, -.10 - .12 * up, z=h(0, 1.5) + .05, look=(lerp(.6, -.7, up), lerp(-.7, .15, up)), wide=.3 + .9 * up, brow=.2 + .7 * up, nod=.20 * (1 - up), tilt=.08 * s * up, arms=(lerp(1.1, 2.05, up), 1.5 - .2 * k2), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        BI.location, BI.rotation_euler = p + Vector((0, -.02, .055 + .01 * abs(math.sin(lt * 8)))), (0, .06 * math.sin(lt * 8), 1.0 + .4 * s)
        BI.scale = (1.2 * max(.01, seg(u, .44, .5)),) * 3
        m_ = abs(math.sin(lt * 12)) * (u > .6)
        BU_.rotation_euler.x, BD.rotation_euler.x = PI / 2 - .5 * m_, PI / 2 + .5 * m_
        cam((lerp(.75, -.45, ease(u)), lerp(-.95, -.65, u), lerp(1.35, 1.25, u)), (lerp(.12, -.08, u), 1.2, lerp(1.0, 1.06, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_swear(S, T):
    """This is not mine! I swear to you! Ziad both hands up; the bird flies back and settles on his bun as in its nest; he looks up slowly."""
    h = I.lava(look="lemon", k=1.45, seed=85, amp=.05, clear=2)
    z = I.ziad((0, 1.55, h(0, 1.55) + .01), -.08)
    BI, HD, (BU_, BD) = I.bird(None, 1.15)
    I.key(1.45, (0, 1.5, 1.5))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        zi(T, t, z, (.42, -.32, 1.44 + .05 * s, -1.5, .8), (-.42, -.32, 1.44 - .05 * s, -1.5, .8), ease(seg(u, .0, .15)), yaw=.10 * s * (u < .6), pitch=-.22 * ease(seg(u, .70, .85)), brows=.9, blink=lt - 1.3)
        bpy.context.view_layer.update()
        nb = z.matrix_world @ z.pose.bones["FK-Head"].matrix @ Vector((0, 0, 0))
        top = z.matrix_basis @ Vector((0, .07 + .05 * seg(u, .70, .85), 1.845))
        k = seg(u, .12, .50)
        p0 = Vector((1.6, .3, 1.5))
        fl = k < 1
        BI.location = p0.lerp(top, ease(k)) + Vector((-.2 * math.sin(PI * k), 0, .45 * math.sin(PI * k) + .06 * math.sin(lt * 20) * fl))
        BI.rotation_euler = (0, .5 * math.sin(lt * 26) * fl, lerp(-1.9, .25 * s, k))
        m_ = abs(math.sin(lt * 12)) * (u > .55)
        BU_.rotation_euler.x, BD.rotation_euler.x = PI / 2 - .5 * m_, PI / 2 + .5 * m_
        cam((lerp(-.70, .45, ease(u)), lerp(-.60, -.35, u), lerp(1.45, 1.62, u)), (.03, 1.6, lerp(1.50, 1.62, u)), 25, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_mess(S, T):
    """We inspected everything! So how did the tomatoes get in? A mountain of inspected things, boots, bags, umbrellas, as high as a house; Burghi's head comes out on top with a sock on the cap; a tomato rolls down the slope to us."""
    h = I.lava(look="sea", k=1.55, seed=86, amp=.05, clear=2.2)
    mt = lambda x, y: 1.05 * max(0, 1 - (math.hypot(x, (y - 2.6) * 1.05) / 1.75) ** 1.3)
    K.terrain("mt", R.mat("clo", (.26, .16, .055), .95, bump=1.4, bscale=5, col2=(.07, .17, .09), cscale=2.6), (3.8, 3.6), 130, lambda x, y: mt(x, y + 2.6) + .13 * K.fbm(x * 2.5, y * 2.5, 4, 4) - .06, None).location = (0, 2.6, .02)
    q = random.Random(8)
    ms = (I.VERM, I.OFFI, I.YEL, A.LEATH, A.CREAM, I.GREEN)
    for i in range(110):
        a, r = q.uniform(0, 6.28), 1.55 * math.sqrt(q.uniform(.03, 1))
        x, y = r * math.cos(a), 2.6 + r * math.sin(a)
        if y > 3.3:
            continue
        m = q.choice(ms)()
        e = K.empty("cl", (x, y, mt(x, y) + .08))
        e.rotation_euler = (q.uniform(-.6, .6), q.uniform(-.6, .6), q.uniform(0, 6.28))
        k = i % 6
        if k == 0:
            K.prim("cube", "cl", m, e, scale=(.17, .10, .12), size=2, bevel=.025)
            K.tube("cl", [(-.06, 0, .12), (0, 0, .19), (.06, 0, .12)], .012, I.GOLD(), e)
        elif k == 1:
            V.lathe("cl", [(.06, 0), (.065, .16), (.08, .30), (.07, .30), (.055, .04)], m, e, n=24)
            K.prim("uv_sphere", "cl", m, e, loc=(0, -.06, .02), scale=(.06, .14, .05), segments=20, ring_count=12)
        elif k == 2:
            K.tube("cl", [(-.22, 0, .02), (0, .06, .05), (.16, -.02, .03), (.24, -.14, .0)], .055, m, e, [1, 1.05, 1, .8])
        elif k == 3:
            V.lathe("cl", [(.17, .0), (.18, .02), (.12, .03), (.115, .12), (.07, .16), (0, .165)], m, e, n=36)
        elif k == 4:
            K.prim("torus", "cl", m, e, major_radius=.12, minor_radius=.035, major_segments=36)
        else:
            K.prim("cone", "cl", m, e, radius1=.04, radius2=.20, depth=.34, vertices=10)
    b = I.burghi()
    SK = K.tube("sk", [(-.10, -.06, .68), (.06, -.10, .70), (.22, -.12, .64), (.30, -.14, .50)], .050, I.YEL(), bpy.data.objects["b_head"], [1, 1.05, 1, .8])
    TM = I.Tomato((0, 0, 0), .95, False)
    I.key(1.5, (0, 2, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 3.4)
        up = ease(seg(u, .02, .16))
        bu(T, t, lt, b, .02, 2.55, .10 * s, z=lerp(-.1, .62, up), look=(.3 * s, -.3 - .4 * seg(u, .6, .8)), wide=.8, brow=.7, tilt=.08 * s, nod=.10, arms=(2.0 + .3 * s, 2.0 - .3 * s), blink=lt - 1.8)
        k = seg(u, .42, .92)
        y = lerp(1.95, .62, ease(k))
        x = lerp(.35, .22, k)
        TM.E.location = (x, y, max(mt(x, y), h(x, y)) + .02 + .10 * abs(math.sin(k * 9)) * (1 - k)) if u > .40 else (0, 3, -3)
        TM.act(lt, (0, .4), 1., .3, 0)
        TM.T.rotation_euler.x = -(1 - ease(k)) * 12.56
        cam((lerp(-.95, .45, ease(u)), lerp(-1.35, -.95, u), lerp(1.45, 1.10, u)), (.04, 2.2, lerp(1.22, 1.02, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_doors(S, T):
    """All doors are closed... but one, that nobody inspected. A row of doors stands free on the black plain: sea door, wind door, boat door, bag door: each falls shut with bolts, bang, bang; the camera goes on to the last: small, round, ajar, warm light behind it."""
    h = I.lava(look="pre", k=2.4, seed=87, amp=.05, clear=3)
    DR = []
    for i, (c, x) in enumerate(((I.OFFI, -2.5), (I.YEL, -1.45), (I.VERM, -.40), (A.LEATH, .65))):
        E = K.empty("dr", (x, 3.0, h(x, 3)))
        for a, b_, sx, sz in ((-.46, .95, .05, .98), (.46, .95, .05, .98), (0, 1.92, .51, .05)):
            K.prim("cube", "fr", A.WOOD(), E, loc=(a, 0, b_), scale=(sx, .07, sz), size=2, bevel=.01)
        HG_ = K.empty("hg", (-.40, 0, 0), E)
        K.prim("cube", "dr", c(), HG_, loc=(.40, 0, .94), scale=(.40, .03, .93), size=2, bevel=.012)
        for z_ in (.45, 1.40):
            K.prim("cube", "dr", I.GOLD(), HG_, loc=(.40, -.035, z_), scale=(.40, .012, .04), size=2, bevel=.006)
        K.prim("uv_sphere", "dr", I.GOLD(), HG_, loc=(.70, -.06, .95), radius=.045, segments=22, ring_count=14)
        ic = K.empty("ic", (.40, -.05, 1.62), HG_)
        if i == 0:
            K.tube("ic", [(-.16 + .02 * j, 0, .04 * math.sin(j * 1.2)) for j in range(17)], .016, A.CREAM(), ic)
        elif i == 1:
            for j in range(3):
                K.tube("ic", [(-.14, 0, .07 - .07 * j), (.04, 0, .07 - .07 * j), (.12, 0, .10 - .07 * j)], .013, A.CREAM(), ic)
        elif i == 2:
            K.mesh("ic", [(-.14, 0, 0), (.14, 0, 0), (.08, 0, -.08), (-.08, 0, -.08), (0, 0, .14), (0, 0, .02), (.10, 0, .02)], [(0, 1, 2, 3), (4, 5, 6)], A.CREAM(), ic, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
        else:
            K.prim("cube", "ic", A.CREAM(), ic, scale=(.09, .012, .065), size=2, bevel=.01)
            K.tube("ic", [(-.04, 0, .065), (0, 0, .11), (.04, 0, .065)], .010, A.CREAM(), ic)
        BO = K.prim("cube", "bo", A.STEEL(), E, loc=(0, -.09, .95), scale=(.52, .03, .05), size=2, bevel=.012)
        DR.append((HG_, BO))
    L_ = K.empty("ld", (2.35, 3.0, h(2.35, 3)))
    K.prim("torus", "ld", I.GOLD(), L_, loc=(0, 0, .52), rot=(PI / 2, 0, 0), major_radius=.50, minor_radius=.055, major_segments=80)
    K.prim("cylinder", "ld", K.pbr("ldw", (1, .5, .12), .5, emit=(1, .36, .035), es=1.4), L_, loc=(0, .06, .52), rot=(PI / 2, 0, 0), radius=.48, depth=.02, vertices=70)
    H2 = K.empty("lh", (-.48, -.03, .52), L_)
    K.prim("cylinder", "ld", R.mat("ldd", (.50, .17, .04), .7, bump=.3, bscale=20), H2, loc=(.48, 0, 0), rot=(PI / 2, 0, 0), radius=.47, depth=.06, vertices=70, bevel=.02)
    K.tube("ld", [(.48 + .05 * math.cos(a * .5), -.045, .05 * math.sin(a * .5)) for a in range(6)] , .012, A.BLACK(), H2)
    l = K.light("SPOT", (2.35, 3.3, .8), 420, (1, .52, .14), .2, (1.7, .5, 0), angle=95, blend=.6)
    q = I.Mites(1, lambda i, t: (2.05, 2.25, h(2.05, 2.25), -1.2 + .5 * math.sin(t), .16))
    z = I.ziad((1.35, 1.95, h(1.35, 1.95) + .01), -.35)
    I.key(1.3, (.5, 2, 1.3))

    def anim(t, lt, u):
        q.act(t)
        for i, (H, B) in enumerate(DR):
            t1 = .10 + .11 * i
            H.rotation_euler.z = -1.25 * (1 - seg(u, t1, t1 + .05) ** 2)
            B.location.x = lerp(-1.1, 0, ease(seg(u, t1 + .05, t1 + .09)))
            B.scale = (.52, .03, .05) if u > t1 + .045 else (1e-3,) * 3
        H2.rotation_euler.z = -.75 - .12 * math.sin(lt * 1.6)
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.50, -.10, 1.10 + .04 * s, -.8, .8), (-.38, -.26, 1.12, -1.1, .4), ease(seg(u, .5, .65)), yaw=lerp(-.5, .5, ease(seg(u, .42, .60))), brows=.6, blink=lt - 1.6)
        k = ease(seg(u, .10, .72))
        cam((lerp(-2.0, 1.15, k), lerp(-1.4, -.95, k), lerp(1.45, 1.15, k)), (lerp(-1.45, 1.75, k), 2.8, lerp(1.0, .86, k)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_lamp(S, T):
    """Which door? Speak! Burghi pulls the desk lamp so near that it lights only Ziad's nose; Ziad puts one finger before the lens, his shadow falls on Burghi's face."""
    h = I.lava(look="pre", k=2.1, seed=88, amp=.05, clear=2)
    z = I.ziad((-.42, 1.45, h(-.42, 1.45) + .01), .50)
    b = I.burghi()
    LP = K.empty("lp", (0, 0, 0))
    V.lathe("lp", [(.03, .16), (.07, .14), (.17, 0), (.16, .0), (.06, .13)], I.OFFI(), LP, n=50)
    K.prim("uv_sphere", "lp", K.pbr("i_bu", (1, .8, .4), .4, emit=(1, .70, .28), es=5), LP, loc=(0, 0, .04), radius=.05, segments=20, ring_count=12)
    l = K.light("SPOT", (0, 0, 0), 26, (1, .84, .50), .05, (0, 1, 1), angle=70, blend=.4)
    I.key(1.35, (0, 1.4, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = ease(seg(u, .05, .35))
        bu(T, t, lt, b, lerp(.62, .36, k), 1.30, -1.05, z=h(.4, 1.3) + .03, look=(-.7, .35), wide=.8, brow=-1., nod=-.10, tilt=.07 * s, arms=(lerp(1.4, 2.0, k), 1.5), blink=lt - 1.1)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.02, .12))
        v = z.matrix_basis @ Vector((0, -.05, 1.62)) - p
        LP.location, LP.rotation_euler = p, (-v).to_track_quat("Z", "Y").to_euler()
        l.location, l.rotation_euler = p + v.normalized() * .10, v.to_track_quat("-Z", "Y").to_euler()
        zi(T, t, z, (.30, -.38, 1.44 + .03 * s, -1.6, .5), (-.38, -.26, 1.12, -1.1, .4), ease(seg(u, .25, .5)), yaw=.30 - .12 * k, pitch=-.06, brows=.5, blink=lt - .7, tilt=-.08 * k)
        cam((lerp(-.75, .30, ease(u)), lerp(-.80, -.62, u), lerp(1.30, 1.45, u)), (.0, 1.4, lerp(1.28, 1.34, u)), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_go(S, T):
    """Come, let us go back to the scene of the crime. Dusk; the torch cone on black rocks; from behind: Ziad walks ahead with the torch, Burghi after him on his wheel, tape and lens; far away one red point between two stones glows."""
    h = I.lava(look="pre", k=2.3, seed=89, amp=.10, clear=1.6)
    z = I.ziad((-.35, 2.2, 0), PI - .15)
    b = I.burghi()
    TO = I.torch_()
    LN = I.magnifier(None, .9)
    l = K.light("SPOT", (0, 0, 0), 900, (1, .86, .54), .04, (0, 9, 0), angle=34, blend=.35)
    TM = I.Tomato((.9, 11.0, h(.9, 11.) + .1), 1.3)
    K.light("POINT", (.9, 10.4, .9), 40, (1, .16, .02), .1)
    I.key(.9, (0, 2.4, 1.2))

    def anim(t, lt, u):
        ph = lt * 5.2
        y = 2.0 + .75 * lt
        x = -.35 + .10 * math.sin(lt)
        z.location = (x, y, h(x, y) + .01 + .02 * abs(math.sin(ph)))
        zi(T, t, z, (-.20, -.52, 1.20 + .02 * math.sin(ph), .2, .1), (.05, -.52, 1.14 + .02 * math.sin(ph), .3, .1), 1., yaw=.65 * math.sin(PI * seg(u, .25, .75)), brows=.4, blink=lt - 1.3, tilt=.03 * math.sin(ph))
        bpy.context.view_layer.update()
        p = z.matrix_basis @ Vector((-.08, -.58, 1.20))
        v = Vector((.9 + .8 * math.sin(lt * 1.1) * (1 - u), 11, .4)) - p
        TO.location, TO.rotation_euler = p, (v).to_track_quat("-Y", "Z").to_euler()
        l.location, l.rotation_euler = p + v.normalized() * .25, v.to_track_quat("-Z", "Y").to_euler()
        TM.act(t, (-.3, .3), 1, 0)
        yb = 1.25 + .75 * lt
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .52, yb, PI + .55 * math.sin(lt * 1.6), z=h(.52, yb) + .03, look=(.3 * s, 0), wide=.7, brow=.5, tilt=.06 * s, arms=(1.9, 1.4), blink=lt - 1.9)
        bpy.context.view_layer.update()
        LN.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, 0, .24))
        cam((lerp(-.6, .35, ease(u)), -1.35 + .70 * lt, lerp(1.55, 1.75, u)), (.08, 4 + .7 * lt, lerp(1.10, 1.05, u)), 21, roll=lerp(-.05, .05, u) + .015 * math.sin(ph))
        return {}
    return anim
