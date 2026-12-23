"""FILM 11, scene 5: a city under the city. Water runs here, sugar runs there, nobody pays; it weighs as much as a thousand elephants, and a road for cars runs over its back.

Lines: 0 B oh my! a city under the city! | 1 Z here runs the water. And there runs the sugar | 2 B and who pays the bill? | 3 Z nobody. Who has water gives to the thirsty | 4 B how large is this house? | 5 Z about sixty football pitches | 6 B and the weight of the inhabitants? |
7 Z six thousand tons | 8 B that is the weight of a thousand elephants! | 9 Z and over his back runs a road for cars | 10 B and he never complained?! what an inhabitant! | 11 Z and now, census clerk... how many are the inhabitants?
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_road",)
SOURCES = [(5, 7, "Rogers & McAvoy 2018"), (9, 9, "Rogers & McAvoy 2018")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_city)), dict(t0=w(1) - .3, f=live(s_pipes)), dict(t0=w(2) - .3, f=live(s_bill)), dict(t0=w(3) - .3, f=live(s_give)), dict(t0=w(4) - .3, f=live(s_tape)), dict(t0=w(5) - .3, f=live(s_pitch)),
            dict(t0=w(6) - .3, f=live(s_weigh)), dict(t0=w(7) - .3, f=live(s_scale)), dict(t0=w(8) - .3, f=live(s_herd)), dict(t0=w(9) - .3, f=live(s_road)), dict(t0=w(10) - .3, f=live(s_never)), dict(t0=w(11) - .3, f=live(s_ask))]


def ledge(z=0.):
    """The rock on which they stand in the hall."""
    o = K.prim("ico_sphere", "lg", K.pbr("lgm", (.20, .15, .09), .95, bump=1., bscale=5, col2=(.05, .12, .11), cscale=2), None, loc=(0, .3, z - 1.02), scale=(2.6, 1.5, 1.0), subdivisions=5)
    return o


def key(k=1., sunx=-1, tgt=(0, 0, 1.2)):
    K.light("AREA", (2.2 * sunx, -3.0, 2.6), 150 * k, (1, .88, .66), 1.6, tgt).visible_glossy = False
    K.light("AREA", (-2.4 * sunx, 2.6, 2.6), 150 * k, (.40, 1., .75), 1.6, tgt).visible_glossy = False


def s_city(S, T):
    """A city under the city! The camera comes over the edge of a rock: a cavern as wide as a valley, towers of root with a thousand lit windows, roads in the air, traffic of gold and green drops; Burghi's arms fly up."""
    mv = G.hall(2, 30)
    ledge()
    key(1.7)
    b = G.burghi()
    z = G.ziad((.62, .10, 0), .1)

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .15, .5))
        place(b, -.45, -.05, .10 * abs(math.sin(lt * 7)) * k * (lt < 1.6), lerp(PI - .5, .25, ease(seg(lt, .5, 1.1))))
        C.act(t, s, look=(.2, .3), wide=1., brow=.9, nod=-.10, tilt=.08 * math.sin(lt * 4), arms=(lerp(1.2, 2.8, k) + .1 * math.sin(lt * 9), lerp(1.2, 2.8, k) - .1 * math.sin(lt * 9)), blink=lt - 1.6)
        hands(z, HANG, ((.40, -.20, 1.02, .2, .6), (-.34, -.24, 1.05, .1, .7)), ease(seg(lt, .4, .9)))
        K.face(z, brows=.9, yaw=.45, pitch=-.06, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.6, 1.1, ease(u)), lerp(-3.2, -5.2, u), lerp(1.5, 2.6, u)), (lerp(.1, 0, u), 6, lerp(1.45, 1.35, u)), 19, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_pipes(S, T):
    """Here runs the water, and there the sugar. Close: two glass-clear roots side by side; in the green one drops climb, in the amber one sugar cubes tumble down; Ziad between them, a finger on each."""
    mv = G.hall(5, 16)
    key(1., 1)
    ledge(-.1)
    z = G.ziad((0, .30, -.1), 0)
    gl = [K.pbr("gp%d" % i, c, .05, coat=1., alpha=.22, emit=e, es=.10) for i, (c, e) in enumerate((((.20, .95, .75), (.05, .9, .6)), ((1, .70, .25), (1, .6, .1))))]
    PA = []
    for i, s in enumerate((-1, 1)):
        P = [(s * (.92 + .12 * math.sin(g * 5)), -.15 + .10 * math.cos(g * 4), lerp(-1.6, 4.4, g)) for g in np.linspace(0, 1, 30)]
        K.tube("gp", P, .235, gl[i], None)
        G.roots([[(a + .27 * math.cos(j * .45), b + .27 * math.sin(j * .45), c) for j, (a, b, c) in enumerate(P)]], .035, None, i, 3)
        PA.append(P)
    DR = [K.prim("ico_sphere", "dr", K.pbr("drp", (.10, .85, .65), .05, coat=1., emit=(.05, .8, .55), es=.5), None, scale=(.07, .07, .085), subdivisions=3) for _ in range(34)]
    SU = [K.prim("cube", "su", K.pbr("sug", (1, .80, .45), .5, sss=.3, emit=(1, .62, .20), es=.4), None, scale=(.052,) * 3, size=2, bevel=.012) for _ in range(34)]
    q = random.Random(3)
    J = [(q.uniform(-.10, .10), q.uniform(-.10, .10), q.uniform(2, 6)) for _ in range(34)]
    d = T.we(1) - T.w(1) + .3

    def anim(t, lt, u):
        mv(t)
        for i, (o, c) in enumerate(zip(DR, SU)):
            a, b_, w = J[i]
            p = W.line(PA[0], [(i / 34 + lt * .16) % 1])[0]
            o.location = (p[0] + a, p[1] + b_, p[2])
            p = W.line(PA[1], [1 - (i / 34 + lt * .11) % 1])[0]
            c.location, c.rotation_euler = (p[0] + a, p[1] + b_, p[2]), (lt * w, lt * w * .7, i)
        k, k2 = ease(seg(lt, .05, .4)), ease(seg(lt, d * .48, d * .65))
        hands(z, HANG, ((lerp(.36, .60, k2), lerp(-.20, -.36, k2), lerp(1.02, 1.34, k2), .3, .2), (-.60, -.36, 1.34, .3, .2)), k)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(-.40, .40, k2), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.1, .9, ease(u)), lerp(-2.9, -2.6, u), lerp(1.0, 1.5, u)), (lerp(-.12, .10, u), .1, lerp(1.24, 1.30, u)), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_bill(S, T):
    """And who pays the bill? He has found a brass water meter on a root, its hand turns like mad; out of its slot runs a bill, longer and longer, he reads and reads; the visor pops up."""
    mv = G.hall(8, 16)
    key(1.05, -1)
    ledge()
    b = G.burghi()
    G.roots([[(.95, .5, -1.5), (.80, .3, .3), (.88, .25, 1.4), (1.2, .5, 3.6)]], .20, None, 2, 8)
    MT = K.empty("mt", (.74, .02, 1.22))
    V.lathe("mt", [(0, 0), (.24, 0), (.27, .05), (.27, .14), (0, .14)], G.GOLD(), MT, n=60).rotation_euler = (PI / 2, 0, 0)
    K.prim("cylinder", "mt", K.pbr("cre", G.CREAM, .6), MT, loc=(0, -.142, 0), rot=(PI / 2, 0, 0), radius=.215, depth=.01, vertices=60)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "mt", G.INK(), MT, loc=(.18 * math.cos(a), -.149, .18 * math.sin(a)), rot=(0, -a, 0), scale=(.022, .002, .006), size=2)
    HN = K.empty("hn", (0, -.155, 0), MT)
    K.tube("mt", [(0, 0, -.04), (0, 0, .165)], .011, K.pbr("prt", G.RED, .55), HN, [1.4, .4])
    n, m = 90, 5
    RL = K.mesh("rl", [(0, 0, 0)] * (n * m), [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], G.PAPER(), None)
    RL.modifiers.new("t", "SOLIDIFY").thickness = .004

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        HN.rotation_euler.y = lt * 11
        MT.rotation_euler.y = .05 * math.sin(lt * 31)
        place(b, -.35, -.05, 0, .45)
        C.act(t, s, look=(.45, lerp(-.6, .1, seg(lt, .9, 1.1))), wide=.4 + .6 * seg(lt, .8, 1.), brow=lerp(-.8, .9, seg(lt, .8, 1.)), yaw=.18, nod=lerp(.12, -.05, seg(lt, .8, 1.)), arms=(1.55, 1.75), blink=lt - .6)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        a, e = Vector((.74, -.10, .95)), p + Vector((.05, -.06, .02))
        L = .8 + 2.2 * lt
        co = []
        for i in range(n):
            g = i / (n - 1)
            if g < .3:
                c = a.lerp(e, g / .3) + Vector((0, -.05 * math.sin(PI * g / .3), -.22 * math.sin(PI * g / .3)))
                w = Vector((.03, .10, 0))
            else:
                h = (g - .3) / .7 * L
                dr = min(h, e.z - .02)
                c = Vector((e.x - .06 * math.sin(h * 4 + lt * 5) - .8 * max(0, h - e.z), e.y - .04 - .30 * max(0, h - e.z), e.z - dr + .03 * abs(math.sin(max(0, h - e.z) * 6))))
                w = Vector((.11, 0, 0)) if h < e.z else Vector((.03, .11, 0))
            for j in range(m):
                co += tuple(c + w * lerp(-1, 1, j / (m - 1)))
        RL.data.vertices.foreach_set("co", co)
        RL.data.update()
        cam((lerp(.9, -.7, ease(u)), lerp(-2.7, -2.9, u), lerp(1.0, 1.5, u)), (lerp(.20, .12, u), 0, lerp(1.10, 1.16, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_give(S, T):
    """Nobody. Who has water gives to the thirsty. The earth cut open: left a pond, right dry cracked ground with a hanging young tree; from the pond a string of green drops runs along the common root, climbs up, and the young tree lifts its head, leaf by leaf."""
    G.light("gold", -1)
    P = [(-5.6, 1.0, 0, 6), (-4.4, .8, 0, 5.4), (-3.4, 1.4, 0, 6), (3.6, 1.5, 0, 6), (4.8, .9, 0, 5.6), (5.9, 1.3, 0, 6)]
    Z = G.cut(.15, 5.4, P + [(1.45, .32, 0, .2)], back=120)
    n = 50
    K.mesh("po", [(-1.55 + 1.05 * math.cos(2 * PI * i / n), .62 + .42 * math.sin(2 * PI * i / n), .075) for i in range(n)], [tuple(range(n))], K.pbr("pnd", (.02, .34, .30), .03, coat=1., emit=(.01, .30, .25), es=.25), None, smooth=False)
    q = random.Random(2)
    for i in range(18):
        a = i * .35
        K.prim("ico_sphere", "ps", K.pbr("tst", (.50, .36, .20), .7, bump=.6, bscale=8, col2=(.28, .20, .13), cscale=3), None, loc=(-1.55 + 1.10 * math.cos(a), .62 + .46 * math.sin(a), .07), scale=(.10 * q.uniform(.6, 1.3), .08, .06), subdivisions=2)
    SH, LV = G.shoot((1.45, .32, .02), 1.25, 3, None, (.30, .46, .05))
    z = G.ziad((.12, .55, .03), .1)
    PU = W.Dots(70, (.10, .95, .65), 4., "wat")
    yf = -.10
    RP = [(-1.55, yf, .02), (-1.45, yf, -.6), (-1.55, yf, Z(-1.5))] + [(x, yf - .04, Z(x)) for x in np.linspace(-1.3, 1.3, 16)] + [(1.52, yf, Z(1.5)), (1.31, yf, -1.0), (1.55, yf, -.45), (1.45, yf + .1, .0)]
    G.roots([RP[:3]], .06, None, 1, 2)
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        k = seg(lt, .1, d * .62)
        PU.set([W.line(RP, [min(k, (i / 70 + lt * .22) % 1)])[0] for i in range(70)], [.040 if (i / 70 + lt * .22) % 1 < k else .0001 for i in range(70)])
        g = ease(seg(lt, d * .55, d * .92))
        SH.rotation_euler = (0, lerp(.75, .03, g), .2)
        SH.scale = (1.7, 1.7, lerp(.95, 1.25, g))
        for i, (A, p) in enumerate(LV):
            A.rotation_euler.y = lerp(1.9, .55, ease(seg(g, i / len(LV) * .5, i / len(LV) * .5 + .5)))
            A.rotation_euler.x = .5 * g * math.sin(lt * 17 + p)
        hands(z, HANG, ((.46, -.30, 1.10, .5, .6), (-.46, -.30, 1.10, .5, .6)), ease(seg(lt, .3, .7)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(-.3, .45, ease(seg(lt, d * .4, d * .7))), blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-4.9, -4.3, u), lerp(.1, 1.3, u)), (lerp(-.25, .25, u), .3, lerp(.12, .32, u)), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_tape(S, T):
    """How large is this house? He holds the case of a measuring tape, the yellow tape runs from it across the whole cavern, between the towers, into the distance; it pulls him, he brakes with the wheel."""
    mv = G.hall(11, 22, near=((-3.6, 7, .7), (3.8, 8, .8)))
    key(1.05, 1)
    ledge()
    b = G.burghi()
    TC = K.empty("tc", (0, 0, 0))
    K.prim("cylinder", "tc", K.pbr("prt", G.RED, .55), TC, rot=(0, PI / 2, 0), radius=.13, depth=.09, vertices=50, bevel=.02)
    K.prim("cylinder", "tc", G.GOLD(), TC, rot=(0, PI / 2, 0), radius=.05, depth=.10, vertices=30)
    n = 160
    TP = K.mesh("tp", [(0, 0, 0)] * (n * 2), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("tpe", (.98, .66, .05), .5, emit=(1, .6, .05), es=.15), None)
    bk = G.INK()
    TK = [K.prim("cube", "tk", bk, None, scale=(.010, .010, .026), size=2) for _ in range(60)]

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        place(b, .45 + .10 * math.sin(lt * 9) * .3 - .25 * seg(lt, .8, 1.6), -.15 + .25 * seg(lt, .8, 1.6), .02 * abs(math.sin(lt * 22)), PI + .80)
        b.rotation_euler.x = .10
        C.act(t, s, look=(.8, .1), wide=.9, brow=.7, yaw=1.0, arms=(1.7, 1.7), blink=lt - 1.1, shake=.5)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((-.08, .06, .08))
        TC.location, TC.rotation_euler = p, (lt * 20 * 0, 0, -.3)
        L = lerp(4, 38, ease(seg(lt, 0, 1.5)))
        co = []
        f = lambda g: Vector((p.x - g * L * .62 + .8 * math.sin(g * L * .16), p.y + g * L, p.z + .5 * math.sin(g * L * .12) * g + .04 * math.sin(g * 60 - lt * 25) * (1 - g)))
        for i in range(n):
            c = f(i / (n - 1))
            co += (c.x, c.y, c.z - .05, c.x + .02, c.y, c.z + .05)
        TP.data.vertices.foreach_set("co", co)
        TP.data.update()
        for i, o in enumerate(TK):
            c = f(((i + lt * 6) % 60) / 60 * min(1, 9 / L))
            o.location = c + Vector((-.004, -.006, .02))
        cam((lerp(-1.5, .9, ease(u)), lerp(-2.6, -3.0, u), lerp(1.3, 1.9, u)), (lerp(.05, .15, u), 3, lerp(1.25, 1.1, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_pitch(S, T):
    """About sixty football pitches. From the air over the golden wood: white lines snap out of the crowns, pitch by pitch, ten by six, with circles and goals; a ball as big as a house bounces from one to the next."""
    G.high(1, (0, 20, 0))
    HL = G.Hills(-15, 7600, 7, patch=(0., 34., 21.), y=(6, 78), x=56)
    HL.set(1.25)
    wh = K.pbr("chk", (1, .97, .88), .6, emit=(1, .95, .8), es=.9)
    L = []
    W0, H0 = 3.5, 2.35
    for j in range(6):
        for i in range(10):
            x, y = (i - 4.5) * (W0 + .35), 34 + (j - 2.5) * (H0 + .35) * 1.35
            E = K.empty("pi", (x, y, HL.H(x, y) + 2.7))
            a, b_ = W0 / 2, H0 / 2 * 1.35
            for p0, p1 in (((-a, -b_, 0), (a, -b_, 0)), ((a, -b_, 0), (a, b_, 0)), ((a, b_, 0), (-a, b_, 0)), ((-a, b_, 0), (-a, -b_, 0))):
                K.tube("pi", [p0, p1], .055, wh, E)
            K.tube("pi", [(0, -b_, 0), (0, b_, 0)], .045, wh, E)
            K.tube("pi", [(.5 * math.cos(k * PI / 10), .5 * math.sin(k * PI / 10), 0) for k in range(21)], .045, wh, E)
            for s in (-1, 1):
                for p0, p1 in (((s * a, -.4, 0), (s * a, -.4, .4)), ((s * a, -.4, .4), (s * a, .4, .4)), ((s * a, .4, .4), (s * a, .4, 0))):
                    K.tube("pi", [p0, p1], .06, wh, E)
            L.append(E)
    BA = K.empty("ba", (0, 0, 0))
    K.prim("ico_sphere", "ba", K.pbr("cre", G.CREAM, .6), BA, radius=.95, subdivisions=5)
    ph = (1 + 5 ** .5) / 2
    for v in [(0, s, p * ph) for s in (-1, 1) for p in (-1, 1)] + [(s, p * ph, 0) for s in (-1, 1) for p in (-1, 1)] + [(p * ph, 0, s) for s in (-1, 1) for p in (-1, 1)]:
        d_ = Vector(v).normalized()
        o = K.prim("cylinder", "ba", G.BLACK(), BA, loc=d_ * .925, radius=.30, depth=.07, vertices=5)
        o.rotation_euler = d_.to_track_quat("Z", "Y").to_euler()
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        for i, E in enumerate(L):
            k = seg(lt, .1 + i * d * .55 / 60, .28 + i * d * .55 / 60)
            E.scale = (ease(k) + .001,) * 3 if k < 1 else (1, 1, 1)
        g = lt / .52 + .3
        i = int(g)
        f = g - i
        pt = lambda k: Vector(((-11, -4, 3, 9, 14, 18)[min(5, k)], (29, 34, 30, 36, 32, 38)[min(5, k)], 0))
        p = pt(i).lerp(pt(i + 1), f)
        BA.location = (p.x, p.y, HL.H(p.x, p.y) + 3.6 + 4.5 * 4 * f * (1 - f))
        BA.rotation_euler = (lt * 3, lt * 5, 0)
        cam((lerp(-11, 9, ease(u)), lerp(8, 5, u), lerp(-1.0, 8.0, ease(u))), (lerp(-2, 0, u), 33, -11.5), 20, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_weigh(S, T):
    """And the weight of the inhabitants? He crouches at the foot of a trunk with a tiny kitchen scale, has pushed it under a root, pulls, and pulls; the scale shoots a spring at the camera."""
    G.light("gold", -1)
    G.ground()
    G.rows(61, xs=(-3.3, -2.1, .55, 1.9, 3.1), y=.75)
    b = G.burghi()
    G.roots([[(.55, .7, .15), (.30, .30, .16), (-.02, .0, .17), (-.5, -.35, .02)]], .085, K.pbr("asb", (.86, .82, .68), .8, bump=.5, bscale=18, col2=(.66, .62, .46), cscale=6), 3, 0)
    SC = K.empty("sc", (.12, -.02, 0))
    K.prim("cube", "sc", K.pbr("prt", G.RED, .55), SC, loc=(0, 0, .055), scale=(.17, .12, .05), size=2, bevel=.02)
    K.prim("cylinder", "sc", K.pbr("cre", G.CREAM, .6), SC, loc=(0, -.121, .06), rot=(PI / 2, 0, 0), radius=.042, depth=.01, vertices=40)
    ND = K.empty("nd", (0, -.13, .06), SC)
    K.tube("sc", [(0, 0, 0), (0, 0, .036)], .004, G.INK(), ND)
    K.prim("cylinder", "sc", G.GOLD(), SC, loc=(0, 0, .115), radius=.14, depth=.015, vertices=50)
    n = 80
    SP = K.tube("sp", [(.045 * math.cos(i * .75), .045 * math.sin(i * .75), i / n) for i in range(n)], .008, G.GOLD(), None)
    LEN = 1.0

    def anim(t, lt, u):
        s = T.amp(t, "B")
        h = max(0, lt - .95)
        ND.rotation_euler.y = min(12, 9 * lt)
        SC.scale = (1, 1, lerp(1, .55, seg(lt, .3, .95)) if h <= 0 else .75 + .2 * math.exp(-4 * h) * math.sin(h * 30))
        place(b, -.48, -.10, .0, .55 + .03 * math.sin(lt * 30) * (lt < .95))
        b.rotation_euler.x = .18
        C.act(t, s, look=(.5, lerp(-.8, .2, seg(h, 0, .1))), wide=.4 + .6 * seg(h, 0, .1), brow=lerp(-1, .9, seg(h, 0, .1)), yaw=.15, nod=lerp(.25, -.08, seg(h, 0, .15)), arms=(lerp(.8, 2.4, seg(h, 0, .15)), lerp(.8, 2.4, seg(h, 0, .15))), blink=lt - .6)
        g = min(1, h / .45)
        SP.location = (.12 + .25 * g + .02 * math.sin(h * 40), -.15 - .9 * g, .12 + 1.3 * g * (2 - g) * .75)
        SP.rotation_euler = (1.0 + h * 5, .4 + h * 3, 0)
        SP.scale = (1, 1, .001 if h <= 0 else .35 + .25 * math.sin(h * 26) * math.exp(-2 * h)) if h > 0 else (.001,) * 3
        cam((lerp(1.1, -.3, ease(u)), lerp(-2.1, -2.6, u), lerp(.45, 1.15, u)), (lerp(.0, -.05, u), 0, lerp(.75, .98, u)), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_scale(S, T):
    """Six thousand tons. A golden balance as high as a house over the wood; on the left pan lies a whole clod with trunks and hanging roots, the pan crashes down; the right pan flies up empty, Ziad stands on it."""
    G.high(-1)
    G.ground(z=-2.6, y=26)
    G.wood(31, 150, 24, 9, 46, (5, 8), None, .7)
    for o in bpy.data.objects:
        if o.name.startswith("as"):
            o.location.z = -2.6
    gd = G.GOLD()
    V.lathe("bs", [(0, -2.6), (1.3, -2.6), (1.25, -2.3), (.5, -2.0), (.16, -1.5), (.13, 2.9), (.22, 3.1), (0, 3.3)], gd, None, n=60).location = (0, 2.2, 0)
    BM = K.empty("bm", (0, 2.2, 3.0))
    K.tube("bm", [(-2.6, 0, 0), (-1.3, 0, .16), (0, 0, .22), (1.3, 0, .16), (2.6, 0, 0)], .085, gd, BM, [.7, 1, 1.5, 1, .7])
    PN = []
    for s in (-1, 1):
        E = K.empty("pn", (0, 0, 0))
        V.lathe("pn", [(0, -.18), (.7, -.14), (1.12, .02), (1.16, .06), (1.08, .05), (.68, -.09), (0, -.12)], gd, E, n=70)
        for k in range(3):
            a = k * 2 * PI / 3 + .5
            K.tube("pn", [(1.13 * math.cos(a), 1.13 * math.sin(a), .04), (0, 0, 2.6)], .014, gd, E)
        PN.append((E, s))
    CL = PN[0][0]
    n = 40
    v = [(0, 0, .30)] + [(r * math.cos(2 * PI * i / n) * (1 + .06 * math.sin(i * 1.9)), r * math.sin(2 * PI * i / n), h) for r, h in ((.85, .26), (.95, .12), (.75, -.08), (.35, -.13)) for i in range(n)]
    K.mesh("cl", v, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(3) for i in range(n)], K.pbr("grdgold", (.62, .36, .05), .95, bump=1., bscale=6., col2=(.34, .30, .05), cscale=.6), CL)
    a0 = set(bpy.data.objects)
    q = random.Random(4)
    G.aspens([(.78 * math.sqrt(q.random()) * math.cos(i * 2.4), .70 * math.sqrt(q.random()) * math.sin(i * 2.4), .30, q.uniform(1.3, 2.0)) for i in range(20)], True, 9, .7)
    for o in set(bpy.data.objects) - a0:
        o.parent = CL
    G.roots([[(.8 * math.cos(a), .8 * math.sin(a), .1), (1.2 * math.cos(a), 1.2 * math.sin(a), -.05), (1.28 * math.cos(a), 1.28 * math.sin(a), -.6)] for a in np.linspace(0, 6, 9)], .035, None, 3, 2, True)
    for o in bpy.data.objects:
        if o.name.startswith("rt") and o.parent is None:
            o.parent = CL
    z = G.ziad((0, 0, 0), 0)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        h = lt - .45
        a = lerp(.24, -.24, ease(seg(h, 0, .28))) - .05 * math.exp(-3 * max(0, h - .28)) * math.sin(max(0, h - .28) * 15) * (h > .28)
        BM.rotation_euler.y = a
        for E, s in PN:
            E.location = (2.6 * s * math.cos(a), 2.2, 3.0 - 2.6 * s * math.sin(a) - 2.6)
            E.rotation_euler = (0, .10 * math.sin(lt * 6) * math.exp(-lt * .6) * s, 0)
        p = PN[1][0].location
        z.location, z.rotation_euler = (p.x, p.y - .15, p.z - .10), (0, 0, -.30)
        hands(z, UP if h > 0 and h < .4 else HANG, ((.52, -.20, 1.20, .7, .4), (-.52, -.20, 1.20, .7, .4)), 1)
        K.face(z, brows=.8, lids=.2, jaw=T.amp(t, "Z"), yaw=-.25, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(3.2, -.6, ease(u)), lerp(-3.6, -4.6, u), lerp(.4, 2.2, u)), (lerp(.6, .1, u), 2.2, lerp(1.35, 1.25, u)), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_herd(S, T):
    """That is the weight of a thousand elephants! The plain full of elephants in ranks up to the horizon, each with a number of paper on the ear, all turn their heads; before them Burghi, small, with a clipboard, ticks them off."""
    G.high(1)
    G.ground("spring", (200, 130), 60)
    EL = H_.Elephant((0, 0, 0), 0, 1.0, (.36, .30, .24), False)
    q = random.Random(6)
    col = bpy.data.collections.new("herd")
    for o in [EL.E] + list(EL.E.children_recursive):
        for c in list(o.users_collection):
            c.objects.unlink(o)
        col.objects.link(o)
    for j in range(40):
        for i in range(25):
            e = bpy.data.objects.new("hi", None)
            e.instance_type, e.instance_collection = "COLLECTION", col
            bpy.context.scene.collection.objects.link(e)
            e.location, e.rotation_euler = ((i - 12) * 2.35 + q.uniform(-.2, .2) + (j % 2) * 1.1, 2.6 + j * 2.7 + q.uniform(-.25, .25), 0), (0, 0, q.uniform(-.12, .12))
            e.scale = (q.uniform(.92, 1.08),) * 3
    b = G.burghi()
    SH = G.sheet(.30, .40)
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = math.sin(lt * 2.2)
        EL.pose(t, trunk=((0, -.36, -.08), (.05 * g, -.62, -.45), (.16 * g, -.62, -.95), (.30 * g, -.75, -1.25)))
        place(b, .0, -.30, .05 * abs(math.sin(lt * 9)), lerp(PI - .4, .15, ease(seg(lt, .15, .5))))
        C.act(t, s, look=(.2, .2), wide=1., brow=.9, yaw=.2 * math.sin(lt * 3), nod=-.05, arms=(1.7 + .9 * seg(lt, .5, .8), 1.6), blink=lt - 1.3)
        G.hold(b, SH, -1, (0, -.04, .22), (-.12, 0, 0))
        k = ease(seg(lt, .25, d * .95))
        cam((lerp(-.9, 1.6, k), lerp(-2.6, -7.5, k), lerp(1.15, 6.6, k)), (0, lerp(1.0, 15, k), lerp(1.2, .4, k)), lerp(22, 20, k), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_road(S, T):
    """And over his back runs a road for cars. The cut again: above, a grey road through the golden wood, a small orange car rattles past, leaves whirl after it; below, a hand's breadth under the asphalt, the great root goes on calmly, only its lights hop."""
    G.light("gold", 1)
    P = [(x, 2.0 + .4 * (i % 2), 0, 5.6 + .3 * (i % 3)) for i, x in enumerate(np.linspace(-6.4, 6.4, 12))]
    Z = G.cut(.0, 5.0, P, .22, -1.30, back=140)
    K.prim("cube", "rd", K.pbr("asp_", (.10, .10, .095), .9, bump=.6, bscale=60), None, loc=(0, .82, .02), scale=(13, .80, .075), size=2)
    for i in range(14):
        K.prim("cube", "rd", K.pbr("chw", (.95, .80, .30), .7), None, loc=(-10 + 1.6 * i, .82, .099), scale=(.42, .035, .003), size=2)
    CA, WH = G.car((0, .55, .095), .92)
    C2, WH2 = G.car((0, 1.12, .095), .92, (.02, .40, .34))
    C2.rotation_euler.z = PI
    BL = [(G.leaf(None, .05, veins=False), random.Random(i).uniform(0, 1), random.Random(i + 50).uniform(-.5, .5)) for i in range(34)]
    PU = W.Dots(90, (1, .84, .45), 6., "pul")
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        x = lerp(-5.5, 5.5, seg(lt, .1, d * .9))
        CA.location = (x, .55, .095 + .02 * abs(math.sin(lt * 21)))
        CA.rotation_euler.y = .02 * math.sin(lt * 17)
        x2 = lerp(7.5, -7.5, seg(lt, d * .25, d * 1.1))
        C2.location.x = x2
        for A in WH + WH2:
            A.rotation_euler.y = x / .22
        for i, (E, a, b_) in enumerate(BL):
            g = (lt * 1.5 + a) % 1
            E.location = (x - .9 - 2.6 * g, .5 + b_ + .2 * math.sin(g * 9 + i), .2 + 1.0 * math.sin(PI * min(1, g * 1.15)) * (.4 + a))
            E.rotation_euler = (lt * 9 + i, lt * 7, i)
        pts = []
        for i in range(90):
            xx = lerp(-9, 9, (i / 90 + lt * .05) % 1)
            pts.append((xx, -.20, Z(xx) + .12 * math.exp(-((xx - x) / .8) ** 2) * abs(math.sin(lt * 20 + i))))
        PU.set(pts, .024)
        sh = .012 * math.sin(lt * 50) * math.exp(-(x / 2.2) ** 2)
        cam((lerp(-1.9, 1.3, ease(u)), lerp(-4.6, -5.2, u), lerp(.9, .35, u) + sh), (lerp(-.5, .3, u), .4, lerp(.35, .0, u) + sh), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_never(S, T):
    """And he never complained?! What an inhabitant! Burghi has taken off nothing but bows so deep that the visor almost falls, then hugs a tower of root that is much too thick for his arms; it glows a little brighter."""
    mv = G.hall(17, 18)
    key(1., -1)
    ledge()
    b = G.burghi()
    G.roots([[(.55, .35, -1.6), (.50, .18, .2), (.56, .16, 1.2), (.75, .4, 4.2)]], .40, K.pbr("twr0", (.62, .30, .07), .7, bump=.8, bscale=3., emit=(1, .40, .04), es=.10), 2, 10)
    PL = K.light("POINT", (.1, -.35, 1.25), 0, (1, .66, .26), .15)
    PU = W.Dots(46, (1, .84, .45), 6., "pul")
    d = T.we(10) - T.w(10) + .3

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, d * .44, d * .62))
        place(b, lerp(-.75, -.12, k), lerp(-.30, -.12, k), .0, lerp(.55, 1.05, k))
        b.rotation_euler.x = .10 * k
        C.act(t, s, look=(.6, .2), wide=.9 * (1 - k), brow=.8, yaw=lerp(.2, -.75, k), nod=-.04, tilt=.16 * k, arms=(lerp(2.2, 1.6, k), lerp(2.2, 1.6, k)), blink=lt - (.9 if k < 1 else d * .75))
        PL.data.energy = 14 * k * (1 + .3 * math.sin(lt * 5))
        PU.set([(.52 - .44 * math.cos(i * .8), .18 - .42 * abs(math.sin(i * .8)), .1 + 2.6 * ((i / 46 + lt * .25) % 1)) for i in range(46)], .010 + .012 * k)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.7, -2.5, u), lerp(1.1, 1.45, u)), (lerp(.0, .16, u), 0, lerp(1.20, 1.24, u)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_ask(S, T):
    """And now, census clerk... how many are the inhabitants? Ziad comes forward from the lights of the city, holds out the pen; in the front Burghi's claws with the form begin to tremble."""
    mv = G.hall(23, 24)
    key(1.1, 1)
    ledge()
    z = G.ziad((.26, .15, 0), -.1)
    b = G.burghi()
    PE = K.empty("pe", (0, 0, 0))
    K.prim("cylinder", "pe", K.pbr("pcy", (.92, .56, .05), .5, coat=.4), PE, radius=.013, depth=.26, vertices=6)
    K.prim("cone", "pe", K.pbr("pcw", (.86, .62, .36), .8), PE, loc=(0, 0, -.15), rot=(PI, 0, 0), radius1=.013, radius2=.002, depth=.04, vertices=12)
    SH = G.sheet(.30, .40)
    d = T.we(11) - T.w(11) + .8

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, d * .40, d * .58))
        h = (lerp(-.34, -.30, k), lerp(-.20, -.48, k), lerp(1.02, 1.28, k), .2, .2)
        hands(z, HANG, ((.38, -.16, 1.02, .1, .6), h), ease(seg(lt, .0, .3)))
        K.face(z, brows=lerp(.2, .8, k), lids=.10, jaw=T.amp(t, "Z"), yaw=-.32, pitch=.06, blink=lt - 1.3)
        S3.wear(z)
        bpy.context.view_layer.update()
        PE.location, PE.rotation_euler = z.matrix_world @ Vector((h[0], h[1] - .05, h[2] + .02)), (.9, .3, 0)
        tr = seg(lt, d * .62, d * .72)
        place(b, -.78, -.25, 0, .75)
        C.act(t, 0, look=(.6, .15), wide=.5 + .5 * tr, brow=lerp(.4, -.9, tr), yaw=.25, arms=(1.4, 1.8), blink=lt - 1.9, shake=1.2 * tr)
        G.hold(b, SH, -1, (.02 + .012 * tr * math.sin(lt * 45), -.06, .22), (-.12, .05 * tr * math.sin(lt * 38), 0))
        cam((lerp(1.2, -.25, ease(u)), lerp(-2.7, -2.1, u), lerp(1.25, 1.5, u)), (lerp(-.10, -.16, u), 0, lerp(1.28, 1.34, u)), 23, roll=lerp(-.06, .04, u))
        return {}
    return anim
