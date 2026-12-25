"""FILM 21, scene 3: the last applicant.

Lines: 0 B who spilled the eggs on my desk? | 1 Z this is the new engineer! They call him the blob | 2 B pleased to meet you! Are you an animal? (blob) | 3 Z not an animal, not a plant, not a fungus | 4 B so what is he? Soup? | 5 Z one single cell! But a giant cell | 6 B but cells are small! We see them with a microscope! |
7 Z ours, yes. But this one can cover a square metre! | 8 B I will need a bigger chair. And where did he live? | 9 Z in the forest, under the wet leaves, since a long time ago | 10 B good. Sit down, sir! I mean... stay where you are!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = [(1, 1, "CNRS"), (3, 3, "CNRS"), (5, 5, "CNRS"), (7, 7, "CNRS"), (9, 9, "CNRS")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_lid)), dict(t0=w(0) - .3, f=live(s_egg)), dict(t0=w(1) - .3, f=live(s_engineer)), dict(t0=w(2) - .3, f=live(s_shake)), dict(t0=w(3) - .3, f=live(s_notnot)), dict(t0=w(4) - .3, f=live(s_soup)), dict(t0=w(5) - .3, f=live(s_cell)),
            dict(t0=w(6) - .3, f=live(s_micro)), dict(t0=w(7) - .3, f=live(s_metre)), dict(t0=w(8) - .3, f=live(s_chairs)), dict(t0=w(9) - .3, f=live(s_forest)), dict(t0=w(10) - .3, f=live(s_sit))]


def s_lid(S, T):
    """From inside the box: the lid creaks open, two big faces look down into the light; a yellow finger rises between them and feels Ziad's nose."""
    A.air("plain", 1.2)
    E, LD = Y.crate(None, (0, 0, 0), 2.6)
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)
    B = Y.Blob((.0, .05, .05), None, False, 3, 1)
    K.light("POINT", (0, 0, .75), 60, (1, .66, .12), .3)
    for x in (-1.5, 1.5):
        K.light("POINT", (x, -.2, 3.4), 90, (1, .72, .4), .2)
    A.key(1., (0, .6, 1.6))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        LD.rotation_euler.x = -2.6 * k + .02 * math.sin(lt * 30) * (0 < k < 1)
        bu(T, t, lt, b, .55, -1.42, PI + .12, z=.72, look=(-.3, -.9), wide=.9, brow=-.5, nod=.50, tilt=.10, arms=(.5, .5), blink=lt - 1.9)
        z.location, z.rotation_euler = (-.55, -1.50, .42), (0, 0, PI - .18)
        zi(T, t, z, None, None, 0, yaw=-.1, pitch=.45, lean=.20, brows=1., blink=lt - 2.2)
        q = ease(seg(u, .5, .95))
        B.set(t, .62, .30, (0, 0), [(-.10 - .30 * q, lerp(-.2, -.98, q), lerp(.3, 1.72, q) + .04 * math.sin(lt * 5))], .15)
        cam((lerp(-.45, .35, ease(u)), lerp(1.5, .95, ease(u)), lerp(1.75, 1.45, u)), (0, -1.2, lerp(1.45, 1.80, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_egg(S, T):
    """Who spilled the eggs on my desk? From above: a yellow puddle with a round yolk hill among his papers; Burghi with a napkin and a fork; the puddle takes the fork."""
    Y.office(clock=None, tgt=(0, .4, 1.))
    b = Y.burghi()
    B = Y.Blob((.18, .30, .805), None, False, 6, 1)
    WH = Y.Blob((.18, .30, .802), None, False, 11, 0, mat("y_wh", (.80, .74, .55), .25, coat=.8, sss=.3))
    for i, (x, y, a) in enumerate(((-.55, .15, .2), (-.35, .45, -.3), (.72, .42, .5), (.55, .05, -.1))):
        K.prim("cube", "pp", Y.PAPER(), None, loc=(x, y, .808 + .001 * i), rot=(0, 0, a), scale=(.105, .148, .001), size=2)
    FK = K.empty("fk", (0, 0, 0))
    K.tube("fk", [(0, 0, 0), (0, -.02, -.10), (0, 0, -.20)], .008, Y.STEEL(), FK)
    for x in (-.02, 0, .02):
        K.tube("fk", [(x * .4, 0, -.20), (x, 0, -.23), (x, 0, -.30)], .004, Y.STEEL(), FK)
    NP = K.prim("cone", "np", A.CREAM(), bpy.data.objects["b_body"], loc=(0, -.265, .30), rot=(.15, 0, 0), scale=(1, .15, 1), radius1=.02, radius2=.16, depth=.26, vertices=40)

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        k = ease(seg(u, .55, .72))
        g = ease(seg(u, .74, 1.))
        WH.set(t * .3, .40, .012, (0, 0), None, .35, vein=.0)
        bu(T, t, lt, b, -.42, .95, .62, z=.03, look=(.5, -.8), wide=.3 + .7 * k, brow=1. - 1.6 * k, nod=.26 - .12 * k, tilt=.08 * s, arms=(1.0, 1.55 + .1 * s), blink=lt - 1.)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        f0 = hd + Vector((0, -.02, -.06))
        tip = Vector((.02, .22, 1.08))
        B.set(t, .20, .13, (0, 0), [tuple(Vector((.10, .1, .85)).lerp(tip, k).lerp(Vector((.18, .26, .95)), g) - Vector((.18, .30, .805)))], .06, pw=2.)
        FK.location = f0.lerp(tip + Vector((0, 0, .12)), ease(seg(u, .70, .78))).lerp(Vector((.18, .30, .98)), g)
        FK.rotation_euler = (.3 * s * (1 - k), .4 - 1.4 * g, 0)
        cam((lerp(.9, .1, ease(u)), lerp(-1.0, -1.5, u), lerp(2.35, 1.75, u)), (lerp(.10, -.10, u), .45, lerp(.85, 1.02, u)), 24, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_engineer(S, T):
    """This is the new engineer! They call him the blob. Ziad presents him on a silver tray with a tie; he stands up, waves with both arms, a bubble."""
    Y.office(clock=None, map_=True, window=False, desk=False, tgt=(0, .5, 1.2))
    z = Y.ziad((0, 0, 0), 0)
    TY = V.lathe("ty", [(0, 0), (.34, 0), (.40, .025), (.41, .022), (.35, -.012), (0, -.012)], Y.STEEL(), None, n=90)
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    F = Y.Fizz(3, 4)

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        x = lerp(-.9, -.16, ease(seg(u, 0, .4)))
        z.location, z.rotation_euler = (x, .95, .02 * abs(math.sin(lt * 6)) * (u < .4)), (0, 0, lerp(.7, .05, ease(seg(u, .15, .42))))
        bpy.context.view_layer.update()
        c = z.matrix_basis @ Vector((.10, -.46, 1.08 + .015 * s))
        TY.location = c
        zi(T, t, z, (.42, -.40, 1.10 + .015 * s, .1, .9), (-.24, -.40, 1.10 + .015 * s, .1, .9), 1, yaw=.12, pitch=.08, brows=.8, blink=lt - 1.4)
        k = ease(seg(u, .40, .58))
        B.E.location = c + Vector((0, 0, .012))
        w = .10 * math.sin(lt * 11)
        B.set(t, lerp(.26, .20, k), lerp(.12, .36, k), (.02 * s, 0), ((-.30, -.06, lerp(.16, .46, k) + w), (.30, -.06, lerp(.16, .46, k) - w)), .10, pw=lerp(2.4, 3., k))
        F.set(t, T.w(1) + .62 * (T.we(1) - T.w(1)), c + Vector((0, -.05, .40)), .07)
        cam((lerp(.9, -.35, ease(u)), lerp(-1.9, -1.6, u), lerp(1.25, 1.45, u)), (lerp(-.35, -.04, ease(u)), .7, lerp(1.22, 1.28, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_shake(S, T):
    """Pleased to meet you! Burghi shakes the yellow hand, wants his own back: it stretches like chewing gum, the whole robot is pulled; bubble: blob."""
    Y.office(clock=None, map_=False, window=True, tgt=(0, .5, 1.1))
    b = Y.burghi()
    B = Y.Blob((.45, .35, .805), None, True, 5, 2)
    F = Y.Fizz(1, 9)

    def anim(t, lt, u):
        s = math.sin(lt * 13) * (.15 < u < .42)
        pl = ease(seg(u, .46, .62)) * (1 + .12 * math.sin(lt * 9))
        bu(T, t, lt, b, lerp(-.42, -.62, pl), .70, .75 - .3 * pl, z=.03, look=(.6, -.1), wide=.3 + .6 * pl, brow=1. - 1.8 * pl, tilt=-.14 * pl, nod=.05 * s, arms=(.5 + 1.2 * pl, 1.45 + .18 * s), blink=lt - 1.2)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, 0, -.07))
        B.set(t, .23, .40 - .05 * pl, (-.10 * pl, 0), (tuple(hd - B.E.location), (.32, -.08, .30 + .05 * math.sin(lt * 4))), .10, pw=3.)
        bpy.context.view_layer.update()
        F.set(t, T.we(2) + .15, B.at() + Vector((0, -.04, .0)), .17)
        cam((lerp(-.9, .75, ease(u)), lerp(-1.9, -1.5, u), lerp(1.5, 1.2, u)), (lerp(-.10, .10, ease(u)), .5, lerp(1.10, 1.14, u)), 24, roll=lerp(.05, -.06, u))
        return {}
    return anim


def mushroom(loc, s=1., par=None):
    E = K.empty("mu", loc, par)
    E.scale = (s,) * 3
    V.lathe("mu", [(.0, 0), (.12, .0), (.09, .12), (.085, .40), (.10, .50)], A.CREAM(), E, n=50)
    V.lathe("mu", [(0, .78), (.16, .75), (.32, .62), (.38, .47), (.34, .455), (.10, .52), (0, .52)], mat("y_mu", (.40, .13, .035), .45, coat=.5, bump=.3, bscale=9), E, n=80)
    return E


def s_notnot(S, T):
    """Not an animal, not a plant, not a fungus. Three plinths: a goat, a cactus, a mushroom; the blob slides past and copies each: horns, arms, a cap; then he flops flat again."""
    Y.office(clock=None, map_=False, window=False, desk=False, tgt=(0, 1., 1.))
    X = (-1.35, 0, 1.35)
    for x in X:
        V.lathe("pl", [(0, .62), (.38, .62), (.40, .58), (.33, .54), (.30, .10), (.40, .05), (.40, 0)], Y.WALN(), None, n=70).location = (x, 1.75, 0)
    H_.Goat((X[0], 1.80, .62), .25, 1.05)
    R.cactus((X[1], 1.75, .60), .52, 2)
    mushroom((X[2], 1.75, .62), .95)
    B = Y.Blob((0, .35, 0), None, True, 5, 2)
    HL = V.lathe("hl", [(.30, -.02), (.36, .02), (.33, .12), (.18, .22), (0, .25)], Y.SLIME(), None, n=70)

    def anim(t, lt, u):
        W_ = T.lines[3]["words"]
        a = [T.w(3), W_[len(W_) // 3 + 1]["t0"], W_[-1]["t0"]]
        k = [ease(seg(t, a[0] - .1, a[0] + .4)), ease(seg(t, a[1] - .4, a[1])), ease(seg(t, a[2] - .5, a[2]))]
        x = lerp(lerp(X[0], X[1], k[1]), X[2], k[2])
        B.E.location = (x, .55, 0)
        m = k[2]
        p = k[1] * (1 - m)
        g = (1 - k[1])
        s = math.sin(lt * 4)
        ar = ((-.10 * g - .34 * p - .20 * m, -.05, .78 * g + .62 * p + .30 * m + .02 * s), (.10 * g + .34 * p + .20 * m, -.05, .78 * g + .72 * p + .30 * m - .02 * s))
        B.set(t, .30 - .06 * p, .52 + .16 * p + .05 * m, (.02 * s, 0), ar, .10, pw=3.2)
        bpy.context.view_layer.update()
        c = B.at()
        HL.location, HL.scale = c + Vector((0, 0, -.06)), (max(m, 1e-3),) * 3
        cam((x * .55 + lerp(-.5, .5, u), lerp(-2.4, -2.1, u), lerp(1.0, 1.25, u)), (x * .75, .9, lerp(.86, .90, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_soup(S, T):
    """So what is he? Soup? Burghi, spoon in one claw, pepper mill in the other, over the bowl; the blob rises behind his spoon and looks over his shoulder."""
    Y.office(clock=None, map_=True, window=False, tgt=(0, .4, 1.1))
    b = Y.burghi()
    Y.bowl(None, (.16, .20, .805), .30, .17)
    B = Y.Blob((.16, .20, .825), None, False, 8, 1)
    SP = K.empty("sp", (0, 0, 0))
    K.tube("sp", [(0, 0, .10), (0, -.02, -.05), (0, 0, -.20)], .008, Y.STEEL(), SP)
    K.prim("uv_sphere", "sp", Y.STEEL(), SP, loc=(0, -.004, -.24), scale=(.035, .014, .05), segments=30, ring_count=16)
    PM = K.empty("pm", (0, 0, 0))
    V.lathe("pm", [(0, 0), (.035, 0), (.035, .05), (.020, .08), (.030, .13), (.034, .16), (.012, .19), (0, .20)], Y.WALN(), PM, n=40)
    n = 60
    q = np.random.default_rng(2)
    PP = W.Dots(n, (.03, .02, .01), 0, "pep")
    of, ph = q.normal(size=(n, 2)) * .035, q.uniform(0, 1, n)

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = ease(seg(u, .5, .8))
        bu(T, t, lt, b, -.05, .92, .05, z=.03, look=(.2, -.7 + .9 * k), wide=.3 + .8 * k, brow=1. - 1.7 * k, nod=.22 * (1 - k), tilt=.09 * s, arms=(1.75, 1.5 + .14 * s * (1 - k)), blink=lt - 1.)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        SP.location, SP.rotation_euler = c + Vector((0, -.02, -.04)), (.25, -.30 + .2 * s, 0)
        PM.location, PM.rotation_euler = a + Vector((.02, -.04, .06)), (0, 2.5, lt * 5)
        o = a + Vector((.14, -.05, -.08))
        f = (ph + lt * 1.6) % 1
        PP.set(np.column_stack([o.x + of[:, 0] + .03 * f, o.y + of[:, 1], o.z - .30 * f * f]), .005 * (u < .6) + 1e-6)
        B.set(t, .215, lerp(.075, .13, k), (0, 0), [(lerp(.0, .16, k), lerp(-.05, .02, k), lerp(.06, .78, k) + .02 * s)], .04, pw=3.)
        cam((lerp(1.0, -.5, ease(u)), lerp(-1.35, -1.6, u), lerp(1.75, 1.15, u)), (.08, .5, lerp(1.05, 1.16, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_cell(S, T):
    """One single cell! But a giant cell. The office is gone: a yellow dome as high as a house under a spotlight, lit from within, thousands of kernels drift in it; Ziad walks along it with a lamp."""
    A.air("plain", 1.2)
    A.ground((80, 80), 20, .03, 3, Y.AGAR())
    m = K.pbr("y_dome", (.80, .42, .01), .12, coat=1., alpha=.42, sss=.1, emit=(1, .50, .02), es=.10)
    B = Y.Blob((.6, 4.6, 0), None, False, 4, 0, m)
    n = 700
    q = np.random.default_rng(5)
    a, r, h = q.uniform(0, 6.28, n), np.sqrt(q.uniform(.0, 1, n)) * 2.5, q.uniform(.1, 1, n)
    NU = W.Dots(n, (1, .34, .04), 1.6, "nuc")
    z = Y.ziad((0, 0, 0), 0)
    LN = K.prim("uv_sphere", "ln", Y.AMB(), None, radius=.075, segments=24, ring_count=14)
    LL = K.light("POINT", (0, 0, 0), 26, (1, .72, .36), .08)
    K.light("SPOT", (.6, 3.5, 9), 2600, (1, .82, .50), .3, (.6, 4.6, 0), None, 52)
    A.key(1.1, (-.4, .8, 1.2))

    def anim(t, lt, u):
        B.set(t * .5, 3.0, 2.7 + .10 * math.sin(lt * 2), (0, 0), None, .08, pw=2.2, vein=.03)
        g = a + .25 * np.sin(lt * .8 + h * 6)
        top = 2.35 * (1 - (r / 2.9) ** 2.2) ** .62
        NU.set(np.column_stack([.6 + r * np.cos(g), 4.6 + r * np.sin(g), h * top]), .030 + .012 * np.sin(h * 40))
        x = lerp(-1.4, -.45, ease(u))
        z.location, z.rotation_euler = (x, .85, .015 * abs(math.sin(lt * 6)) * (u < .7)), (0, 0, lerp(1.1, .2, ease(seg(u, .5, .75))))
        k = ease(seg(u, 0, .12))
        zi(T, t, z, (.42, -.30, 1.32, -.9, .3), (-.30, -.19, .98, 1.05, .35), k, yaw=.3 * math.sin(u * 5), pitch=-.05, brows=1., blink=lt - 1.3)
        bpy.context.view_layer.update()
        c = z.matrix_basis @ Vector((.45, -.38, 1.30))
        LN.location, LL.location = c, c + Vector((0, -.12, .05))
        cam((lerp(-.6, .5, ease(u)), lerp(-1.6, -3.4, ease(u)), lerp(1.3, 1.0, u)), (lerp(-.9, .15, ease(u)), 2.4, lerp(1.20, 1.45, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_micro(S, T):
    """But cells are small! We see them with a microscope! Burghi at a brass microscope; the blob sits on the glass plate, runs over it, climbs up the tube and looks into the eyepiece from the other side."""
    Y.office(clock=None, map_=False, window=True, tgt=(0, .4, 1.1))
    b = Y.burghi()
    E = K.empty("mi", (.18, .28, .805))
    g = Y.GOLD()
    K.prim("cube", "mi", A.BLACK(), E, loc=(0, .05, .02), scale=(.13, .16, .02), size=2, bevel=.012)
    K.tube("mi", [(0, .17, .03), (0, .20, .20), (0, .12, .34)], .024, g, E)
    K.prim("cube", "mi", A.BLACK(), E, loc=(0, 0, .13), scale=(.10, .10, .008), size=2, bevel=.004)
    TB = K.empty("tb", (0, .0, .17), E)
    TB.rotation_euler.x = -.35
    K.prim("cylinder", "mi", g, TB, loc=(0, 0, .22), radius=.040, depth=.32, vertices=50, bevel=.004)
    K.prim("cylinder", "mi", g, TB, loc=(0, 0, .035), radius=.022, depth=.07, vertices=40)
    K.prim("cylinder", "mi", A.BLACK(), TB, loc=(0, 0, .40), radius=.048, depth=.05, vertices=50, bevel=.006)
    for s in (-1, 1):
        K.prim("cylinder", "mi", g, E, loc=(s * .055, .13, .30), rot=(0, PI / 2, 0), radius=.035, depth=.02, vertices=40, bevel=.004)
    B = Y.Blob((.18, .28, .945), None, False, 3, 1)
    DR = [K.prim("uv_sphere", "dr", Y.SLIME(), E, segments=24, ring_count=14) for _ in range(6)]

    def anim(t, lt, u):
        k = ease(seg(u, .25, .85))
        s = math.sin(lt * 4)
        bu(T, t, lt, b, .16, .98, .0, z=.03, look=(0, -.6), wide=.2 + .9 * seg(u, .75, .85), brow=1. - 1.6 * seg(u, .75, .85), nod=.34 - .30 * ease(seg(u, .8, .9)), tilt=.05 * s, arms=(1.35, 1.35), blink=lt - .8)
        B.set(t, lerp(.07, .17, k), lerp(.03, .09, k), (0, 0), [(-.05 + .02 * s, lerp(-.02, .17, k), lerp(.03, .50, k))], .15)
        for i, o in enumerate(DR):
            f = seg(k, .2 + .1 * i, 1)
            r = .022 * f + 1e-4
            o.location = (-.11 + .045 * i, -.105, .12 - .06 * f * (i % 3) / 2)
            o.scale = (r, r, r * (1 + f))
        cam((lerp(-1.0, .75, ease(u)), lerp(-1.1, -.95, u), lerp(1.15, 1.40, u)), (.16, .5, lerp(1.10, 1.20, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_metre(S, T):
    """Ours, yes. But this one can cover a square metre! A brass frame of one by one metre on the floor; Ziad pours the bowl out: the yellow runs to all four edges and stops there."""
    Y.office(clock=None, map_=False, window=False, desk=False, tgt=(0, .4, .8))
    A.frame([(-.62, -.30, .03), (.62, -.30, .03), (.62, .94, .03), (-.62, .94, .03), (-.62, -.30, .03)], .022, Y.GOLD())
    for i in range(11):
        K.prim("cube", "tk", Y.INK(), None, loc=(-.62 + .124 * i, -.36, .012), scale=(.004, .035 if i % 5 else .055, .004), size=2)
    V.digits("1 m", Y.RUST(), .22, .01, .004, None, (0, -.62, .02)).rotation_euler = (.6, 0, 0)
    z = Y.ziad((0, 0, 0), 0)
    BW = Y.bowl(None, (0, 0, 0), .22, .14)
    n, m = 132, 30
    B = Y.Blob((0, .32, 0), None, False, 5, 0)
    ST = K.tube("st", [(0, 0, 0)] * 4, .045, Y.SLIME(), None, [1.2, .8, .7, 1.3])
    ca = np.maximum(np.abs(np.cos(B.a)), np.abs(np.sin(B.a)))

    def anim(t, lt, u):
        k = ease(seg(u, .18, .85))
        r = lerp(.05, .60, k)
        B.set(t, r, .05 + .02 * (1 - k), (0, 0), None, lerp(.30, .02, k), pw=6., vein=.05)
        v = np.empty(len(B.o.data.vertices) * 3, np.float32)
        B.o.data.vertices.foreach_get("co", v)
        v = v.reshape(B.J + 1, B.N, 3)
        v[:, :, :2] *= (1 + (1 / ca - 1) * k ** 2 * .96)[None, :, None]                      # the round puddle becomes a square
        A.put(B.o, v)
        z.location, z.rotation_euler = (-.05, 1.25, 0), (0, 0, .05)
        p = ease(seg(u, .05, .2))
        g = seg(u, .20, .60)
        bpy.context.view_layer.update()
        c = z.matrix_basis @ Vector((.05, -.46, 1.02))
        BW.location, BW.rotation_euler = c, (1.9 * p, 0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.40, 1.05, .1, .9), 1, pitch=.28 - .28 * seg(u, .6, .75), brows=.7, blink=lt - 1.7)
        ST.hide_render = not (.16 < u < .66)
        zt = c.z - .06 - 1.0 * seg(u, .55, .66)
        zb = max(.03, c.z - .1 - 2.2 * max(0, u - .16) * 6)
        A.pts(ST, [(0, c.y - .14, max(zt, zb + .02)), (.01, .50, lerp(max(zt, zb), zb, .4)), (-.01, .42, lerp(max(zt, zb), zb, .75)), (0, .36, zb)])
        cam((lerp(1.5, .3, ease(u)), lerp(-1.9, -2.3, u), lerp(.95, 1.95, ease(u))), (0, .32, lerp(.55, .50, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_chairs(S, T):
    """I will need a bigger chair. Four chairs in a row from a doll's chair to a throne; the blob runs over each and hangs down; Burghi pushes a sofa in from the side."""
    Y.office(clock=None, map_=True, window=False, desk=False, tgt=(0, .8, 1.))
    for i, (x, s) in enumerate(((-1.75, .42), (-1.10, .75), (-.10, 1.15))):
        Q.chair((x, 1.30, 0), 0, s)
    SO = K.empty("so", (2.2, 1.1, 0))
    m = Y.GREEN()
    K.prim("cube", "so", m, SO, loc=(0, 0, .30), scale=(.95, .40, .16), size=2, bevel=.08)
    K.prim("cube", "so", m, SO, loc=(0, .34, .68), scale=(.95, .12, .36), size=2, bevel=.10)
    for s in (-1, 1):
        K.prim("cylinder", "so", m, SO, loc=(s * .95, 0, .52), rot=(PI / 2, 0, 0), radius=.15, depth=.86, vertices=50, bevel=.05)
        K.prim("cylinder", "so", Y.GOLD(), SO, loc=(s * .8, -.3, .06), radius=.03, depth=.12, vertices=20)
    b = Y.burghi()
    BL = [Y.Blob((x, 1.22, zz), None, False, 3 + i, 0) for i, (x, zz) in enumerate(((-1.75, .20), (-1.10, .36), (-.10, .55)))]
    DR = [K.tube("dr", [(0, 0, 0)] * 3, .05, Y.SLIME(), None, [1., .8, 1.4]) for _ in range(9)]
    q = random.Random(2)
    P = [(BL[i // 3].E.location, q.uniform(-1, 1)) for i in range(9)]

    def anim(t, lt, u):
        for i, o in enumerate(BL):
            o.set(t, (.13, .22, .34)[i], (.08, .13, .18)[i], (0, 0), None, .12)
        for i, (c, x) in enumerate(P):
            w = (.10, .17, .28)[i // 3]
            f = ease(seg(u, .05 * i / 3, .6 + .04 * i))
            d = c.z * .85 * f * (1 - .25 * (i % 3))
            p = c + Vector((x * w, -w * 1.02, .02))
            A.pts(DR[i], [p + Vector((0, .05, 0)), p + Vector((0, -.02, -d * .5)), p + Vector((0, -.02, -d))])
            DR[i].scale = (1, 1, 1)
        k = ease(seg(u, .05, .7))
        x = lerp(2.4, 1.15, k)
        SO.location.x = x
        s = math.sin(lt * 9) * (u < .7)
        bu(T, t, lt, b, x + 1.0 - .55 * seg(u, .7, .85), .60 - .1 * seg(u, .7, .85), lerp(-1.3, -.2, ease(seg(u, .7, .85))), z=.03, look=(-.6, 0), wide=.4, brow=-.5, tilt=.05 * s, nod=.10, arms=(1.5, 1.5), blink=lt - 1.9)
        cam((lerp(-1.4, .9, ease(u)), lerp(-2.4, -2.7, u), lerp(.9, 1.3, u)), (lerp(-1.1, .65, ease(u)), 1., lerp(.66, .84, u)), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_forest(S, T):
    """In the forest, under the wet leaves, since a long time ago. The camera slides just above the brown leaves to a mossy log; the leaves lift, and under them a net of gold pulses; a beam of sun; a snail sized Ziad lifts a leaf like a blanket."""
    A.air("wood21", 1.4)
    A.ground((70, 70), 20, .10, 4)
    Y.leaves(1500, ((-6, 6), (-2.0, 9)), .02, 3, (.16, .34))
    lg = Y.mat("y_lg", (.12, .060, .025), .95, bump=1.4, bscale=7)
    K.tube("lg", [(-5, 4.4, .55), (-1.5, 3.6, .60), (2.2, 3.7, .55), (6, 4.6, .6)], .72, lg)
    q = random.Random(4)
    for i in range(26):
        a = q.uniform(-5, 5)
        o = K.prim("uv_sphere", "ms", A.MOSS(), None, loc=(a, 3.65 + .05 * a * a * .2 + q.uniform(-.3, .3), 1.12 + q.uniform(-.1, .05)), scale=(q.uniform(.3, .6), .35, .16), segments=30, ring_count=18)
    for i in range(16):
        x, y = q.uniform(-9, 9), q.uniform(8, 24)
        K.tube("tr", [(x, y, -.2), (x + q.uniform(-.2, .2), y, 4), (x + q.uniform(-.4, .4), y, 11)], q.uniform(.25, .55), lg)
    n = 90
    g = np.random.default_rng(6)
    P = np.column_stack([g.uniform(-2.2, 2.4, n), g.uniform(-.6, 3.1, n)])
    D2 = np.linalg.norm(P[:, None] - P[None], axis=2)
    E_ = np.array(sorted({tuple(sorted((i, int(j)))) for i in range(n) for j in np.argsort(D2[i])[1:4]}))
    PZ = np.column_stack([P, .10 + .16 * np.sin(P[:, 0] * 1.7) ** 2 * .5 + .55 * np.clip((P[:, 1] - 2.5) * 1.4, 0, 1)])
    WB = Y.Web(PZ, E_)
    dd = np.linalg.norm(PZ[E_[:, 0], :2] - (0, 1.2), axis=1)
    z = Y.ziad((0, 0, 0), 0)
    LF = K.empty("lf", (0, 0, 0))
    v = [(-.9, 0, 0), (-.5, .34, .06), (0, .46, .08), (.5, .30, .05), (.95, 0, 0), (.5, -.30, .05), (0, -.46, .08), (-.5, -.34, .06), (0, 0, -.02)]
    K.mesh("lf", v, [(8, i, (i + 1) % 8) for i in range(8)], mat("y_lfb", (.44, .19, .03), .7, bump=.4, bscale=14, sss=.2), LF).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("lf", [(-1.15, 0, -.02), (-.3, 0, .0), (.85, 0, .02)], .018, lg, LF, [1.2, 1, .3])
    K.light("SPOT", (4, 7, 8), 3000, (1, .84, .46), .2, (.2, 1.2, 0), None, 34)
    A.key(1.0, (0, .8, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .15, .85))
        WB.set(.050 * np.clip(k * 3.2 - dd + .3, 0, 1) * (1 + .16 * np.sin(t * 2.4 - dd * 4)))
        z.location, z.rotation_euler = (-.55, .85, 0), (0, 0, .55)
        s = math.sin(lt * 2)
        up = ease(seg(u, .08, .35))
        zi(T, t, z, (.44, -.28, lerp(.95, 1.42, up) + .02 * s, -.9, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.4 - .3 * seg(u, .6, .8), pitch=.10, brows=.8, blink=lt - 2.)
        LF.location = (.35, .62, lerp(.15, .78, up))
        LF.rotation_euler = (.2, lerp(0, -.95, up), .25)
        cam((lerp(-1.8, .7, ease(u)), lerp(-2.3, -2.1, u), lerp(.35, .95, ease(u))), (lerp(-.2, .1, u), 1.2, lerp(.55, .80, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sit(S, T):
    """Good. Sit down, sir! Burghi pulls out a chair with a bow; the blob flows off the desk past the chair to the floor; I mean... stay where you are! He stamps the paper with the claw."""
    Y.office(clock=None, map_=True, window=True, tgt=(0, .4, 1.))
    b = Y.burghi()
    CH = Q.chair((.95, -.15, 0), .5, .95)
    B = Y.Blob((.20, .30, .805), None, True, 5, 2)
    FL = K.tube("fl", [(0, 0, 0)] * 5, .085, Y.SLIME(), None, [1.5, 1., .8, .8, 1.3])
    PD = Y.Blob((.10, -.35, 0), None, False, 7, 0)

    def anim(t, lt, u):
        k = ease(seg(u, .35, .9))
        bow = math.sin(PI * seg(u, .08, .42))
        s = math.sin(lt * 8) * seg(u, .55, .65)
        bu(T, t, lt, b, -.72, .10, .95, z=.03, look=(.6, -.5 * k), wide=.3 + .7 * seg(u, .5, .6), brow=1. - 1.7 * seg(u, .5, .6), nod=.40 * bow, tilt=.05 * s, arms=(.6 + 1.5 * bow, 1.2 + .7 * seg(u, .5, .62) + .2 * s), blink=lt - 1.3)
        B.set(t, lerp(.24, .17, k), lerp(.42, .10, k), (0, -.10 * k), None if k > .2 else ((-.32, -.08, .35), (.32, -.08, .35)), .10, pw=3.)
        zb = lerp(.80, .05, ease(seg(u, .38, .7)))
        FL.hide_render = u < .37
        A.pts(FL, [(.18, .20, .85), (.14, -.10, .86), (.12, -.20, lerp(.80, zb, .4)), (.10, -.24, lerp(.80, zb, .75)), (.10, -.30, zb)])
        PD.set(t, .02 + .36 * ease(seg(u, .66, 1)), .02 + .10 * seg(u, .66, 1), (0, 0), None, .16)
        PD.o.hide_render = u < .66
        cam((lerp(1.2, .1, ease(u)), lerp(-2.4, -2.6, u), lerp(1.5, 1.15, u)), (lerp(-.05, -.12, u), .1, lerp(.95, .78, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim
