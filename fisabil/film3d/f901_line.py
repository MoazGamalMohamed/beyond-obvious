"""FILM 9, scene 1: the start line. A stadium, a public of lizards, and a runner of fifteen kilos without legs.

Lines: 0 B ladies and gentlemen, the runner is on the start line! | 1 B 15 kilos, no legs | 2 Z Burghi, this is a stone | 3 B yes, and her name: Lightning! | 4 Z does it move? | 5 B her track behind her, 100 m! | 6 Z no feet, no wheels | 7 B who pushed it then? | 8 Z nobody knows, more than 60 years | 9 B I shall not close my eyes until she moves! | (a fly; she moves) | 10 B Ziad! she cheated!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fly",)
SOURCES = [(8, 8, "PLOS ONE 2014")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_stadium)), dict(t0=w(1) - .3, f=live(s_runner)), dict(t0=w(2) - .3, f=live(s_rock)), dict(t0=w(3) - .3, f=live(s_name)), dict(t0=w(4) - .3, f=live(s_moves)), dict(t0=w(5) - .3, f=live(s_track)),
            dict(t0=w(6) - .3, f=live(s_nofeet)), dict(t0=w(7) - .3, f=live(s_who)), dict(t0=w(8) - .3, f=live(s_sixty)), dict(t0=w(9) - .3, f=live(s_stare)), dict(t0=T.we(9) + .15, f=live(s_fly)), dict(t0=w(10) - .3, f=live(s_cheat))]


def start(S0=(0, 0), crowd=True, power=1., long=True):
    """The start: a painted line, one stone, a track that comes from the dark, masts with lamps, the public."""
    R.lake("night")
    R.checker((.62, .4, .004), (.42, 5.4), (4, 52))
    ST = R.bolt(.30)
    ST.location = (*S0, 0)
    if long:
        R.groove([(x, S0[1] + .05 * math.sin((x - S0[0]) * 1.1)) for x in np.linspace(S0[0] - 14, S0[0] - .1, 110)])
    for x, y in ((-5.2, 7.6), (5.0, 7.6), (0, 12)):
        R.flood((x, y, 0), 4.6, 1., .16 * (1 if x < 0 else -1 if x > 0 else 0))
    K.light("SPOT", (-3.2, 3.6, 5.2), 900 * power, (1, .82, .52), .2, (*S0, .1), angle=26, blend=.5)
    K.light("SPOT", (3.4, 2.8, 5.0), 700 * power, (.75, 1, .85), .2, (*S0, .1), angle=24, blend=.5)
    CW = R.Crowd(11, 3, (0, 5.0, 0)) if crowd else None
    return ST, CW


def s_stadium(S, T):
    """Night in the desert. Bang, bang, bang: the lamps of a stadium. Benches full of lizards, a chequered line, and in the middle of the light the runner. The runner is a stone."""
    ST, CW = start()
    b = R.burghi()
    F = [R.Flag((x, 3.4, 0), 1.7, 1.2, None, i) for i, x in enumerate((-3.1, 3.1))]
    lm = bpy.data.materials["flm"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    SP = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SPOT"]
    E0 = [o.data.energy for o in SP]

    def anim(t, lt, u):
        on = seg(lt, .25, .30) * .5 + seg(lt, .5, .55) * .5
        lm.default_value = .15 + 9 * on
        for o, e in zip(SP, E0):
            o.data.energy = e * on
        CW.move(t, .35 + .65 * seg(lt, .6, 1.2), 0)
        for f in F:
            f.move(t)
        place(b, -1.25, -.15, .10 * abs(math.sin(lt * 6)) * (lt > .7), .35)
        C.act(t, T.amp(t, "B"), look=(.5, .1), wide=.6, brow=.8, yaw=.20, arms=(1.3 + .5 * math.sin(lt * 7), 2.3 + .3 * math.sin(lt * 5)), blink=lt - 1.3)
        cam((lerp(2.1, .5, ease(u)), lerp(-3.0, -4.6, ease(u)), lerp(.45, 1.35, u)), (lerp(.1, -.18, u), .3, lerp(.55, 1.05, u)), 26, roll=lerp(.08, -.03, u))
        return {}
    return anim


def s_runner(S, T):
    """Fifteen kilos. No legs. The camera flies round the runner as they do before a hundred-metre final; steam comes up, the head band flutters."""
    ST, CW = start(crowd=False)
    D = R.Dust(16, (.9, .72, .5), 4, .07)
    F = R.Flag((1.25, 1.2, 0), 1.0, .8, None, 1)
    sc = K.pbr("scl", (.02, .14, .13), .3, coat=.6)
    K.prim("cylinder", "sc", sc, None, loc=(0, 0, .035), radius=.52, depth=.07, vertices=70, bevel=.015)             # she stands on a scale
    K.prim("cylinder", "sc", K.pbr("scd", (1, .8, .46), .5), None, loc=(.36, -.47, .10), rot=(PI / 2 - .5, 0, 0), radius=.13, depth=.03, vertices=50, bevel=.006)
    N = K.empty("nd", (.36, -.488, .108))
    N.rotation_euler.x = -.5
    K.prim("cube", "sc", K.pbr("ndl", R.RED, .4), N, loc=(0, 0, .05), scale=(.007, .003, .055), size=2)
    ST.location.z = .07

    def anim(t, lt, u):
        N.rotation_euler.y = 1.3 * (1 - math.exp(-3 * lt) * math.cos(lt * 11))
        D.move(t, (0, .1), (0, .1), .8, .5)
        F.move(t)
        a = lerp(-1.0, .75, ease(u))
        cam((2.0 * math.sin(a), -2.0 * math.cos(a), lerp(.22, .70, u)), (0, 0, .27), 32, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_rock(S, T):
    """Burghi. This is a stone. The coach has come, looks at the runner, looks at the commentator. Whistle."""
    ST, CW = start()
    z = R.ziad((-.95, .35, 0), .35)
    b = R.burghi()

    def anim(t, lt, u):
        CW.move(t, .15, .2)
        k = ease(seg(lt, 1.0, 1.4))
        place(b, 1.15, -.05, 0, -.55)
        C.act(t, 0, look=(-.7, .3), wide=.3, brow=lerp(.7, -.3, k), yaw=-.35, tilt=.06, arms=(.7, 1.0), blink=lt - .7)
        hands(z, HANG, ((.30, -.46, .96, .1, .8), (-.30, -.24, 1.02, .9, .2)), ease(seg(lt, .3, .8)))
        K.face(z, brows=.2, lids=.38, jaw=T.amp(t, "Z"), yaw=lerp(.62, .25, 1 - k), pitch=lerp(.22, .0, k), blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-.6, .5, ease(u)), lerp(-3.3, -3.7, u), lerp(.75, 1.15, u)), (lerp(-.05, .08, u), .1, lerp(.88, .95, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_name(S, T):
    """Yes, and her name is: Lightning! Her name comes with a real one: a bolt of brass over her head, a storm of paper, and a public that has lost its mind."""
    ST, CW = start()
    P = [(-.06, 1.0), (.14, 1.0), (.04, .62), (.19, .62), (-.12, .0), (-.02, .44), (-.17, .44)]
    E = K.empty("zz", (0, .35, .75))
    n = len(P)
    m = K.pbr("zzb", (1, .62, .04), .2, .6, emit=(1, .5, .03), es=1.6)
    o = K.mesh("zz", [(x, y, z_) for y in (-.04, .04) for x, z_ in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, E, smooth=False)
    o.modifiers.new("b", "BEVEL").width = .012
    q = random.Random(3)
    CM = [K.pbr("cf%d" % i, c, .5) for i, c in enumerate(((1, .62, .04), R.RED, (.02, .40, .30)))]
    CF = [(K.prim("cube", "cf", CM[i % 3], None, scale=(.022, .002, .034), size=2), q.uniform(-1.6, 1.6), q.uniform(-.9, 1.4), q.random(), q.uniform(3, 8)) for i in range(70)]
    b = R.burghi()

    def anim(t, lt, u):
        CW.move(t, 1., 0)
        k = seg(lt, .5, .75)
        E.scale = (1.15 * k * (1 + .4 * math.exp(-5 * max(0, lt - .75)) * math.sin(lt * 20)) + .001,) * 3
        E.rotation_euler = (0, .10 * math.sin(lt * 4), .5 * math.sin(lt * 2.2))
        for o_, x, y, a, w in CF:
            v = (lt * .42 + a) % 1
            o_.location = (x + .12 * math.sin(t * 3 + w), y, 2.5 * (1 - v))
            o_.rotation_euler = (t * w, t * w * .6, a * 6)
            o_.hide_render = lt < .55
        place(b, -1.15, .05, .14 * abs(math.sin(lt * 7)), .45)
        C.act(t, T.amp(t, "B"), look=(.6, .0), wide=.8, brow=.9, yaw=.35, arms=(2.6, 2.5 + .3 * math.sin(lt * 9)), blink=9)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.6, -3.4, u), lerp(.35, .60, u)), (lerp(-.05, -.22, u), .1, lerp(.70, .86, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_moves(S, T):
    """And does it move? The coach lies on his front, nose to nose with a stone."""
    ST, CW = start(crowd=False)
    z = R.ziad((-.62, .52, -.62), .55)
    b = R.burghi()

    def anim(t, lt, u):
        place(b, .95, .55, 0, -.4)
        C.act(t, 0, look=(-.5, -.4), wide=.2, brow=.6, yaw=-.3, nod=.10, arms=(.6, .7), blink=lt - 1.0)
        hands(z, HANG, ((.34, -.40, 1.02 + .02 * math.sin(lt * 4), .1, .8), (-.30, -.34, .98, .2, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.9, lids=.05, jaw=T.amp(t, "Z"), yaw=.35, pitch=.24, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-.7, .6, ease(u)), lerp(-1.9, -2.3, u), lerp(.25, .55, u)), (lerp(-.12, .02, u), .15, lerp(.55, .62, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_track(S, T):
    """Her track. A hundred metres of it. The camera races back along the groove, over the tiles, from the light into the dark and out again."""
    R.lake("dusk", seed=5)
    P = lambda s: (1.1 * math.sin(s * .16) + .25 * math.sin(s * .5), s * .72 - 2)
    R.groove([P(s) for s in np.linspace(0, 46, 420)], .17)
    ST = R.bolt(.30)
    ST.location = (0, -2.1, 0)
    d = T.w(6) - T.w(5)
    fl = [R.Flag((P(s)[0] + .8, P(s)[1], 0), .8, .7, R.RED, i) for i, s in enumerate((9, 19, 29, 39))]
    q = random.Random(8)
    for i in range(12):
        o = R.stone(q.uniform(.08, .22), i + 4, name="o%d" % i)
        s = q.uniform(5, 40)
        o.location = (P(s)[0] + q.choice((-1, 1)) * q.uniform(1.2, 4), P(s)[1], 0)

    def anim(t, lt, u):
        for f in fl:
            f.move(t)
        s = lerp(-3.4, 27, ease(seg(lt, .15, d)) ** 1.25)
        x, y = P(s)
        a, c = P(s + 3.2)
        h = lerp(.55, 1.05, u)
        cam((x, y - .35, h), (a, c, lerp(.18, .75, u)), 22, roll=.10 * math.sin(lt * 1.7))
        return {}
    return anim


def s_nofeet(S, T):
    """No footprints. No wheels. A magnifying glass goes along the groove; only cracks, and a beetle that feels watched."""
    R.lake("night", scale=6.5)
    R.groove([(x, .05 * math.sin(x * 1.1)) for x in np.linspace(-9, 9, 120)], .20)
    z = R.ziad((-.30, .92, -.66), .1)
    K.light("SPOT", (-1.6, -.6, 3.2), 420, (1, .82, .52), .2, (0, .2, 0), angle=40, blend=.6)
    G = K.empty("mg", (0, 0, .4))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "mg", go, G, major_radius=.19, minor_radius=.018, major_segments=60)
    K.prim("uv_sphere", "mg", K.pbr("mgg", (.8, 1, .95), .02, coat=1., alpha=.10), G, scale=(.18, .18, .02), segments=40, ring_count=20)
    K.tube("mg", [(0, .19, 0), (0, .30, .03), (0, .46, .07)], .022, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), G)
    BT = K.empty("bt", (.5, 0, .02))
    bk = K.pbr("btb", (.01, .12, .10), .15, .5, coat=1.)
    K.prim("uv_sphere", "bt", bk, BT, loc=(0, 0, .035), scale=(.065, .045, .035), segments=30, ring_count=18)
    K.prim("uv_sphere", "bt", bk, BT, loc=(-.07, 0, .03), scale=(.026, .030, .022), segments=20, ring_count=12)
    LG = [K.tube("bt", [(x, 0, .02), (x + .01, q * .06, .045), (x - .01 * q, q * .09, 0)], .005, bk, BT) for x in (-.04, 0, .04) for q in (-1, 1)]

    def anim(t, lt, u):
        x = lerp(-.45, .42, ease(seg(lt, .1, 2.6)))
        G.location, G.rotation_euler = (x, -.02 + .04 * math.sin(lt * 3), .30), (.10 * math.sin(lt * 2), .12 * math.cos(lt * 2), 0)
        run = max(0, lt - 2.0)
        BT.location, BT.rotation_euler = (.50 + 1.3 * run * run, .02, .01), (.05 * math.sin(lt * 40), 0, PI * ease(seg(lt, 1.8, 2.0)))
        for i, o in enumerate(LG):
            o.rotation_euler.z = .35 * math.sin(lt * 45 + i * 2) * (run > 0)
        hands(z, HANG, ((lerp(.30, .40, u), -.40, 1.02, .1, .8), (x * .75 + .20, -.50, 1.05, .1, .9)), ease(seg(lt, 0, .3)))
        K.face(z, brows=lerp(.2, .8, u), lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(-.15, .25, u), pitch=.42, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-.9, .5, ease(u)), lerp(-1.7, -2.1, u), lerp(1.15, .80, u)), (lerp(-.12, .10, u), .28, lerp(.46, .54, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Then who pushed it? He pushes. With the claws, with the back, with the head. The runner does not feel like it."""
    ST, CW = start()
    b = R.burghi()
    D = R.Dust(18, seed=3, size=.06)

    def anim(t, lt, u):
        CW.move(t, .25, 0)
        s = math.sin(lt * 9)
        k = ease(seg(lt, 1.0, 1.3))
        place(b, -.70 - .05 * s * (1 - k), .02, .0, lerp(PI / 2 - .55, .1, k))
        b.rotation_euler.x = lerp(-.0, 0, k)
        b.rotation_euler.y = lerp(.30, 0, k)
        C.act(t, T.amp(t, "B"), look=(.6, lerp(-.4, .3, k)), wide=.4, brow=-.6, yaw=lerp(-.2, .15, k), arms=(lerp(1.35, 2.0, k), lerp(1.35, 2.0, k)), blink=lt - 1.1, shake=1 - k)
        D.move(t, (-.75, 0), (-1, 0), 1 - k, 1.6)
        cam((lerp(.7, -.5, ease(u)), lerp(-2.6, -2.9, u), lerp(.4, .85, u)), (lerp(-.30, -.42, u), .1, lerp(.55, .75, u)), 27, roll=lerp(.05, -.06, u))
        return {}
    return anim


HATS = ("fed", "pith", "band", "cap", "none")


def watcher(par, k, kind):
    """A folding chair with a skeleton of patience: a coat, a hat of its time, binoculars, a cobweb."""
    wd, cl = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("wc%d" % k, ((.02, .24, .20), (.60, .10, .03), (.80, .46, .05), (.20, .26, .05), (.30, .12, .05))[k], .8, bump=.4, bscale=40)
    for q in (-1, 1):
        K.tube("ch", [(q * .24, -.20, 0), (q * .24, 0, .24), (q * .24, .22, .50), (q * .24, .30, .95)], .018, wd, par)
        K.tube("ch", [(q * .24, .22, 0), (q * .24, 0, .24), (q * .24, -.22, .47)], .018, wd, par)
    K.prim("cube", "ch", cl, par, loc=(0, -.0, .47), scale=(.24, .20, .012), size=2, bevel=.008)
    K.prim("cube", "ch", cl, par, loc=(0, .275, .78), rot=(-.17, 0, 0), scale=(.24, .012, .13), size=2, bevel=.008)
    sk = K.pbr("sk%d" % (k % 3), ((.72, .42, .24), (.36, .18, .09), (.86, .58, .38))[k % 3], .5, sss=.2)
    K.prim("uv_sphere", "ch", cl, par, loc=(0, .10, .74), scale=(.19, .15, .27), segments=36, ring_count=24)
    for q in (-1, 1):
        K.tube("ch", [(q * .17, .05, .88), (q * .27, -.10, .72), (q * .10, -.24, .62)], .048, cl, par, [1.1, 1, .8])
        K.tube("ch", [(q * .09, 0, .52), (q * .11, -.26, .50), (q * .11, -.30, .06)], .062, K.pbr("wtr", (.05, .05, .06), .8), par, [1.1, 1, .8])
        K.prim("uv_sphere", "ch", K.pbr("wbo", (.14, .06, .02), .5), par, loc=(q * .11, -.36, .05), scale=(.05, .10, .05), segments=20, ring_count=12)
    H = K.empty("hd", (0, .06, 1.06), par)
    K.prim("uv_sphere", "ch", sk, H, loc=(0, 0, .06), scale=(.115, .125, .14), segments=36, ring_count=24)
    K.prim("uv_sphere", "ch", sk, H, loc=(0, -.13, .045), radius=.026, segments=16, ring_count=10)
    for q in (-1, 1):
        K.tube("ch", [(q * .075, -.108, .085), (q * .045, -.122, .072), (q * .018, -.118, .085)], .006, K.pbr("lsh", (.03, .015, .01), .7), H)          # asleep
    ht = K.pbr("ht%d" % k, ((.30, .16, .06), (.72, .52, .28), R.RED, (.02, .20, .22), (.1, .1, .1))[k], .7, bump=.3, bscale=50)
    if kind in ("fed", "pith"):
        V.lathe("ch", [(.0, .16), (.07, .165), (.11, .12), (.125, .03), (.23, .0), (.235, .012), (.13, .05)] if kind == "fed" else [(0, .17), (.08, .15), (.135, .07), (.15, .0), (.22, -.04), (.21, -.045)], ht, H, n=50).location = (0, .01, .13)
    elif kind == "cap":
        K.keep(K.prim("uv_sphere", "ch", ht, H, loc=(0, .01, .12), scale=(.125, .135, .10), segments=40, ring_count=20), lambda c: c.z > 0)
        K.prim("cylinder", "ch", ht, H, loc=(0, -.13, .125), rot=(.15, 0, 0), radius=.08, depth=.010, vertices=40)
    elif kind == "band":
        K.prim("uv_sphere", "ch", K.pbr("whr", (.16, .06, .02), .9, bump=.8, bscale=30), H, loc=(0, .035, .11), scale=(.15, .14, .15), segments=36, ring_count=24)
        K.prim("torus", "ch", ht, H, loc=(0, 0, .105), major_radius=.128, minor_radius=.014, major_segments=50)
    return H


def s_sixty(S, T):
    """Nobody knows. More than sixty years they watched. A row of folding chairs along the track; hats of every decade, binoculars, thermos flasks; and everybody asleep. The stone sits in front and says nothing."""
    R.lake("dusk", seed=7)
    ST = R.bolt(.30)
    ST.location = (-1.6, -.55, 0)
    R.groove([(x, -.55 + .05 * math.sin(x)) for x in np.linspace(-16, -1.7, 110)])
    H = []
    for k in range(5):
        E = K.empty("wt", (-1.1 + 1.02 * k, .55 + .38 * k, 0))
        E.rotation_euler.z = -.55
        H.append((watcher(E, k, ("fed", "pith", "band", "cap", "fed")[k]), k))
    wb = K.pbr("web", (1, .94, .8), .6, alpha=.55)
    for k in range(4):                                                                   # cobwebs from hat to hat
        a, b = Vector((-1.1 + 1.02 * k, .55 + .38 * k, 1.22)), Vector((-.08 + 1.02 * k, .93 + .38 * k, 1.22))
        for j in range(4):
            K.tube("wb", [a + Vector((0, 0, -.05 * j)), (a + b) / 2 + Vector((0, 0, -.10 - .10 * j)), b + Vector((0, 0, -.05 * j))], .0022, wb)
        for j in range(5):
            v = (j + 1) / 6
            p = a.lerp(b, v)
            s = 4 * v * (1 - v)
            K.tube("wb", [p + Vector((0, 0, -.10 * s)), p + Vector((0, 0, -.15 - .20 * s))], .0018, wb)
    z = R.ziad((-2.75, .75, 0), .45)

    def anim(t, lt, u):
        for h, k in H:
            h.rotation_euler = (.30 + .10 * math.sin(lt * 1.4 + k * 1.3), .22 * math.sin(k * 2.1), 0)
        hands(z, HANG, ((.44, -.36, 1.20, .1, .9), HANG[1]), ease(seg(lt, .3, .8)))
        K.face(z, brows=.6, lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(.45, .10, u), blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(3.2, -1.9, ease(u)), lerp(-2.4, -3.5, u), lerp(1.0, 1.25, u)), (lerp(1.2, -1.0, ease(u)), .8, lerp(.80, .86, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_stare(S, T):
    """I shall find out. I shall not close my eyes until she moves! Two matches between the lids; the stone, tiny, in both of the pupils."""
    ST, CW = start((.95, -.75), crowd=False)
    b = R.burghi()
    wd, rd = K.pbr("dwd", (.62, .36, .14), .6), K.pbr("mth", R.RED, .6)
    for s in (-1, 1):
        e = bpy.data.objects["b_eye.%d" % s]
        M = K.empty("mt", (s * .075, -.062, 0), e)
        K.prim("cube", "mt", wd, M, scale=(.0055, .0055, .105), size=2)
        K.prim("uv_sphere", "mt", rd, M, loc=(0, 0, .105), scale=(.011, .011, .017), segments=14, ring_count=10)

    def anim(t, lt, u):
        place(b, 0, 0, 0, .35)
        g = .05 * math.sin(lt * 37)
        C.act(t, T.amp(t, "B"), look=(.55 + g, -.35), wide=lerp(.5, 1.15, seg(lt, .6, 1.5)), brow=-1, yaw=.12, nod=.06, arms=(1.2 + .4 * math.sin(lt * 5), .6), blink=9, shake=.4)
        cam((lerp(1.0, .30, ease(u)), lerp(-2.5, -1.35, ease(u)), lerp(.75, 1.10, u)), (lerp(.18, .0, u), 0, lerp(.88, 1.22, ease(u))), 30, roll=lerp(-.05, .07, u))
        return {}
    return anim


def fly():
    """A fat small fly with glass wings. Returns (root, wings)."""
    E = K.empty("fly", (0, 0, 0))
    bk = K.pbr("flb", (.03, .10, .08), .2, .5, coat=1.)
    K.prim("uv_sphere", "fy", bk, E, scale=(.020, .030, .020), segments=20, ring_count=14)
    for q in (-1, 1):
        K.prim("uv_sphere", "fy", K.pbr("fle", (.70, .05, .02), .15, coat=1.), E, loc=(q * .011, -.030, .006), radius=.012, segments=16, ring_count=10)
    W_ = []
    for q in (-1, 1):
        w = K.empty("fw", (q * .008, .002, .016), E)
        K.prim("uv_sphere", "fy", K.pbr("flw", (.9, 1, .95), .05, coat=1., alpha=.4), w, loc=(q * .030, .012, 0), scale=(.032, .016, .002), segments=20, ring_count=10)
        W_.append((w, q))
    return E, W_


def s_fly(S, T):
    """A fly. It lands on the microphone. He looks at it; one second, one single second. In front of him, without a sound, the runner crosses the start line."""
    ST, CW = start((-.25, -.95), crowd=True, long=False)
    TR = R.Track(lambda q: (lerp(-9, 1.05, q), -.95 + .05 * math.sin(lerp(-9, 1.05, q))), .17)
    b = R.burghi()
    F, W_ = fly()
    d = T.w(10) - .3 - T.we(9) - .15

    def anim(t, lt, u):
        v = lt / d
        k = ease(seg(v, .34, .44)) * (1 - ease(seg(v, .90, .97)))
        x = lerp(-.25, 1.05, ease(seg(v, .44, .84)))
        ST.location = (x, -.95 + .05 * math.sin(x), .004 * math.sin(lt * 50) * (.44 < v < .84))
        TR.cut((x - .05 + 9) / 10.05)
        CW.move(t, lerp(.1, .9, seg(v, .5, .6)), lerp(-.1, .25, seg(v, .44, .84)))
        place(b, -.45, .10, 0, .15)
        g = .06 * math.sin(lt * 37)
        C.act(t, 0, look=(lerp(.25 + g, -.75, k), lerp(-.7, .1, k)), wide=lerp(.9, .3, k), brow=lerp(-1, .5, k), yaw=lerp(.1, -.55, k), nod=lerp(.10, 0, k), arms=(.7, lerp(.6, .9, k)), blink=9, shake=.3 * (1 - k))
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        p = M @ Vector((-.46, -.20, .36))
        q = ease(seg(v, .05, .32))
        F.location = Vector((lerp(-2.0, p.x, q) + .20 * math.sin(lt * 9) * (1 - q), lerp(-1.5, p.y, q), lerp(1.9, p.z, q) + .14 * math.sin(lt * 13) * (1 - q))) + Vector((.02 * math.sin(lt * 7), 0, .02 * math.cos(lt * 9)))
        F.scale = (1.9,) * 3
        F.rotation_euler = (0, 0, .8 + .4 * math.sin(lt * 5))
        for w, s in W_:
            w.rotation_euler.y = s * .9 * math.sin(lt * 95)
        cam((lerp(-.5, .8, ease(u)), lerp(-3.4, -3.8, u), lerp(1.0, .70, u)), (lerp(-.15, .12, u), -.1, lerp(.80, .68, u)), 27, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_cheat(S, T):
    """Ziad! She cheated! The microphone in one claw, the other one on the fresh track; the coach examines the sky; the lizards carry the runner's flag round."""
    ST, CW = start((1.05, -.35))
    b = R.burghi()
    z = R.ziad((-1.25, .55, 0), .45)
    F = R.Flag((1.75, .6, 0), 1.3, 1., None, 2)

    def anim(t, lt, u):
        CW.move(t, 1, .1)
        F.move(t)
        j = abs(math.sin(lt * 8))
        place(b, .0, -.30, .10 * j, .1 + .25 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 5), 0), wide=1, brow=-1, yaw=lerp(-.4, .35, .5 + .5 * math.sin(lt * 4)), arms=(1.5 + .5 * math.sin(lt * 11), 2.4 + .3 * math.sin(lt * 9)), blink=9, shake=.8)
        hands(z, HANG, ((.30, -.46, 1.18, .0, 1.0), (-.22, -.40, 1.26, -.9, 1.)), ease(seg(lt, .1, .5)))
        K.face(z, brows=1, lids=-.1, jaw=.4, yaw=.40, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.0, .7, ease(u)), lerp(-3.3, -3.9, u), lerp(.5, 1.0, u)), (lerp(-.1, .0, u), .1, lerp(.80, .92, u)), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim
