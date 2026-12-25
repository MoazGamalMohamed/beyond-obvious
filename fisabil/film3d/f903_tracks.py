"""FILM 9, scene 3: tracks without feet. Straight ones, dancing ones, twins; and one with nobody at the end.

Lines: 0 Z do not leave the walkway, a footprint stays here for years | 1 B I shall walk on one finger | 2 Z this track is straight, and this one turns! | 3 B and this is a stone that forgot something and went back! | 4 Z and these two walk together like twins | 5 B does one hold the other's hand? | 6 Z here is a track, and no stone at its end | 7 B a ghost stone?! | 8 Z they said somebody stole it | 9 B me?! no, no, there is nothing in my belly! | (something rattles)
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
FULL = ()
SOURCES = [(0, 0, "US National Park Service"), (4, 4, "PLOS ONE 2014"), (8, 8, "US National Park Service")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_walk)), dict(t0=w(1) - .3, f=live(s_finger)), dict(t0=w(2) - .3, f=live(s_turn)), dict(t0=w(3) - .3, f=live(s_forgot)), dict(t0=w(4) - .3, f=live(s_twins)), dict(t0=w(5) - .3, f=live(s_hands)),
            dict(t0=w(6) - .3, f=live(s_nostone)), dict(t0=w(7) - .3, f=live(s_ghost)), dict(t0=w(8) - .3, f=live(s_stolen)), dict(t0=w(9) - .3, f=live(s_me)), dict(t0=T.we(9) + .15, f=live(s_cough))]


def planks(x0=-6, x1=6, y=.9, w=.55):
    """A walkway of boards over the mud."""
    q = random.Random(2)
    M = [K.pbr("plk%d" % i, c, .7, bump=.5, bscale=12) for i, c in enumerate(((.46, .20, .06), (.38, .15, .04), (.54, .26, .09)))]
    n = int((x1 - x0) / .26)
    for i in range(n):
        K.prim("cube", "pk", M[i % 3], None, loc=(x0 + .26 * i, y + q.uniform(-.03, .03), .11), rot=(0, q.uniform(-.02, .02), q.uniform(-.02, .02)), scale=(.115, w, .022), size=2, bevel=.008)
    for s in (-1, 1):
        K.prim("cube", "pk", M[1], None, loc=((x0 + x1) / 2, y + s * w * .7, .045), scale=((x1 - x0) / 2, .04, .045), size=2)


def sole(loc, rot=0., s=1.):
    """The print of a boot, pressed deep into the mud."""
    E = K.empty("sl", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    dk, rm = K.pbr("slk", (.13, .055, .02), .95), K.pbr("slr", (.66, .36, .14), .95, bump=.4, bscale=20)
    out = [(.105 * math.sin(a) * (1 - .30 * math.exp(-((math.cos(a) * .30 + .06) / .08) ** 2)) * (.86 if math.cos(a) < -.2 else 1), .30 * math.cos(a)) for a in np.linspace(0, 2 * PI, 60, endpoint=False)]
    K.mesh("sl", [(x, y, .006) for x, y in out], [tuple(range(60))[::-1]], dk, E, smooth=False)
    v = [(x * k, y * (1 + (k - 1) * .5), z_) for k, z_ in ((1., .006), (1.10, .034), (1.30, .004)) for x, y in out]
    K.mesh("sl", v, [(j * 60 + i, j * 60 + (i + 1) % 60, (j + 1) * 60 + (i + 1) % 60, (j + 1) * 60 + i) for j in range(2) for i in range(60)], rm, E)
    for i in range(9):
        y = -.24 + .06 * i
        if abs(y + .07) > .04:
            K.prim("cube", "sl", rm, E, loc=(0, y, .012), rot=(0, 0, .25 * (-1) ** i), scale=(.062, .009, .007), size=2)
    return E


def s_walk(S, T):
    """Do not leave the walkway. In the mud next to it lies one single boot print with a small fence and a birthday cake: it has been here for years."""
    R.lake("noon", seed=21, sunx=-6)
    planks()
    sole((.55, -.55, 0), -.35, 1.15)
    rp, go = K.pbr("rpe", R.RED, .6), K.pbr("gol", (1, .66, .22), .22, 1.)
    P = [(.0, -1.15), (1.15, -1.15), (1.15, .02), (.0, .02)]
    for i, (x, y) in enumerate(P):
        K.prim("cylinder", "fp", go, None, loc=(x, y, .20), radius=.022, depth=.40, vertices=20)
        K.prim("uv_sphere", "fp", go, None, loc=(x, y, .42), radius=.036, segments=20, ring_count=12)
        a = P[(i + 1) % 4]
        K.tube("fp", [(x, y, .37), ((x + a[0]) / 2, (y + a[1]) / 2, .25), (a[0], a[1], .37)], .016, rp)
    CK = K.empty("ck", (-.42, -.72, 0))
    V.lathe("ck", [(0, 0), (.20, 0), (.20, .10), (.15, .11), (.15, .19), (0, .19)], K.pbr("cke", (.55, .22, .07), .6, bump=.2, bscale=20), CK, n=60)
    V.lathe("ck", [(.16, .10), (.205, .105), (.21, .08), (.20, .075)], K.pbr("ckc", (1, .80, .46), .4, sss=.2), CK, n=60)
    V.lathe("ck", [(0, .20), (.13, .20), (.158, .185), (.155, .155)], K.pbr("ckc", (1, .80, .46), .4, sss=.2), CK, n=60)
    FL = []
    for i in range(5):
        a = 2 * PI * i / 5
        K.prim("cylinder", "cd", K.pbr("cdl%d" % (i % 2), (R.RED, (.02, .40, .30))[i % 2], .4), CK, loc=(.09 * math.cos(a), .09 * math.sin(a), .235), radius=.010, depth=.075, vertices=14)
        FL.append(K.prim("uv_sphere", "cd", K.pbr("flme", (1, .6, .1), .5, emit=(1, .45, .05), es=6), CK, loc=(.09 * math.cos(a), .09 * math.sin(a), .292), scale=(.010, .010, .020), segments=14, ring_count=10))
    z = R.ziad((-.62, .78, .13), .15)
    b = R.burghi()

    def anim(t, lt, u):
        for i, o in enumerate(FL):
            o.scale = (.010, .010, .020 * (1 + .25 * math.sin(lt * 23 + i * 2)))
        k = ease(seg(lt, 1.0, 1.5))
        place(b, lerp(1.35, .60, ease(seg(lt, .0, .8))), .80, .13, -.35)
        b.rotation_euler.x = .10 * math.sin(lt * 7) * (1 - seg(lt, .8, 1.6))
        C.act(t, 0, look=(-.3, -.8 * k), wide=.6, brow=-.4, yaw=-.1, nod=.16 * k, arms=(1.3 + .2 * math.sin(lt * 9), 1.3 - .2 * math.sin(lt * 9)), blink=lt - 1.7)
        hands(z, HANG, ((.42, -.46, 1.02, .1, .9), (-.26, -.34, 1.34, -1.2, .7)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(.45, .2, k), pitch=.18 * k, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.3, .7, ease(u)), lerp(-3.2, -3.8, u), lerp(1.7, 1.45, u)), (lerp(-.1, .1, u), -.05, lerp(.78, .72, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_finger(S, T):
    """I shall walk on one finger. Upside down, on the tip of one claw, wheel in the air; hop, hop, hop, and not a print."""
    R.lake("noon", seed=22)
    b = R.burghi()
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    D = R.Dust(10, seed=4, size=.035)
    q = [R.stone(s_, i + 3, name="z%d" % i) for i, s_ in enumerate((.16, .11, .2))]
    for o, p in zip(q, ((-1.5, .9, 0), (1.4, 1.6, 0), (.9, -1.0, 0))):
        o.location = p

    def anim(t, lt, u):
        h = (lt * 1.7) % 1
        n = int(lt * 1.7)
        x = -.95 + .40 * (n + ease(seg(h, .25, .85)))
        j = math.sin(PI * seg(h, .25, .85))
        PV.location = (x, 0, 1.50 + .16 * j - .03 * math.sin(PI * seg(h, .0, .25)))
        PV.rotation_euler = (0, PI + .16 * math.sin(lt * 5.3), .15)
        place(b, 0, 0, 0, 0)
        C.act(t, T.amp(t, "B"), look=(.2, .6), wide=.6, brow=.7, yaw=.15, arms=(2.95, .9 + .4 * math.sin(lt * 9)), blink=lt - 1.1)
        D.move(t, (x, 0), (0, -.2), .7 * (1 - seg(h, .1, .5)), 1.5)
        cam((lerp(-1.4, .9, ease(u)), lerp(-3.3, -3.6, u), lerp(.45, .95, u)), (lerp(-.35, .20, u), 0, lerp(.80, .86, u)), 27, roll=lerp(.06, -.06, u))
        return {}
    return anim


def runner(path, s=.17, num=None, band=None, seed=3, w=.10, n=130):
    """A stone at the end of its track."""
    R.groove([path(q) for q in np.linspace(0, 1, n)], w)
    o = R.stone(s, seed, num, band, "r%d" % seed)
    p, a = path(1.), path(.97)
    o.location = (*p, 0)
    return o


def s_turn(S, T):
    """This one is straight as a ruler. And this one: a waltz. Seen from above, from the string of a kite, the lake is a drawing somebody made with stones."""
    R.lake("noon", seed=23, scale=4.2)
    runner(lambda q: (-3.6 + 4.4 * q, 1.7 - .9 * q), .17, 2, (.02, .40, .30), 4)
    runner(lambda q: (-.9 + 2.3 * q + .62 * math.sin(q * 9.5), -.9 + 1.9 * q + .62 * math.cos(q * 9.5) - .62), .17, 3, R.YEL, 5)
    runner(lambda q: (3.4 - 1.4 * q + .3 * math.sin(q * 5), -1.6 + 1.5 * q), .13, None, None, 7, .08)
    runner(lambda q: (-3.4 + .6 * math.sin(q * 6), -1.5 + 2.2 * q), .12, None, None, 8, .08)
    z = R.ziad((-.55, .10, 0), .2)
    RL = K.empty("rl", (-1.55, 1.05, .05))
    RL.rotation_euler.z = -.20
    K.prim("cube", "rl", K.pbr("rlr", (1, .62, .10), .5), RL, scale=(1.15, .07, .008), size=2)
    for i in range(24):
        K.prim("cube", "rl", K.pbr("5k", (.012, .012, .02), .3, coat=.6), RL, loc=(-1.1 + .096 * i, .045 - .012 * (i % 5 == 0), .009), scale=(.004, .024 + .012 * (i % 5 == 0), .001), size=2)
    b = R.burghi()

    def anim(t, lt, u):
        q = seg(lt, 1.0, 3.6)
        p = (-.9 + 2.3 * q + .62 * math.sin(q * 9.5), -.9 + 1.9 * q + .62 * math.cos(q * 9.5) - .62)
        r = lt * 3.4
        place(b, p[0] + .25, p[1] + .62, .03 * abs(math.sin(lt * 8)), r)
        C.act(t, 0, look=(.4, -.5), wide=.4, brow=.7, tilt=.15 * math.sin(lt * 4), arms=(1.5, 2.2), blink=lt - 1.6)
        hands(z, HANG, ((.48, -.40, lerp(1.0, 1.2, u), .1, .9), (-.46, -.36, 1.08, .1, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(-.4, .5, seg(lt, .8, 1.6)), pitch=.15, blink=lt - 1.0)
        S3.wear(z)
        a = lerp(-.5, .35, ease(u))
        k = ease(seg(u, 0, .8))
        cam((3.4 * math.sin(a), -3.6 * math.cos(a) + .4, lerp(2.0, 3.9, k)), (0, .15, lerp(.55, .15, k)), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_forgot(S, T):
    """A stone that has forgotten something, and gone back. At the start of the track, all alone, stands an umbrella."""
    R.lake("noon", seed=24)
    P = lambda q: (lerp(-1.35, 1.25, q * 2.2) if q < .4545 else (1.25 + .38 * math.sin(PI * (q - .4545) / .12), -.35 + .38 * (1 - math.cos(PI * (q - .4545) / .12))) [0] if q < .5745 else lerp(1.25, -.35, (q - .5745) / .4255), -.35 if q < .4545 else -.35 + .38 * (1 - math.cos(PI * (q - .4545) / .12)) if q < .5745 else .41)
    TR = R.Track(P, .12, 170)
    ST = R.stone(.21, 6, 4, R.YEL)
    UM = K.empty("um", (-1.55, .42, .02))
    UM.rotation_euler = (.15, .2, 0)
    K.tube("um", [(0, 0, .80), (0, 0, .4), (0, 0, .06), (.05, 0, .0), (.10, 0, .05)], .013, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), UM)
    n = 8
    prof = [(.0, .80), (.16, .775), (.30, .70), (.40, .56)]
    v = [(r * math.cos(PI * i / n) * (1 if i % 2 == 0 else .93), r * math.sin(PI * i / n) * (1 if i % 2 == 0 else .93), z_) for r, z_ in prof for i in range(2 * n)]
    o = K.mesh("um", v, [(j * 2 * n + i, j * 2 * n + (i + 1) % (2 * n), (j + 1) * 2 * n + (i + 1) % (2 * n), (j + 1) * 2 * n + i) for j in range(3) for i in range(2 * n)], K.pbr("umr", R.RED, .5, coat=.3), UM)
    o.data.materials.append(K.pbr("umy", (1, .62, .10), .5, coat=.3))
    for p in o.data.polygons:
        p.material_index = (p.index % (2 * n)) // 2 % 2
    o.modifiers.new("t", "SOLIDIFY").thickness = .006
    b = R.burghi()

    def anim(t, lt, u):
        q = ease(seg(lt, .0, 2.3))
        TR.cut(max(.01, q))
        x, y = P(q)
        ST.location = (x, y, .004 * math.sin(lt * 45) * (q < 1))
        ST.rotation_euler.z = PI * seg(q, .4545, .5745)
        place(b, .35, 1.05, 0, -.1)
        C.act(t, T.amp(t, "B"), look=(max(-1, min(1, (x - .3))), -.6), wide=.3, brow=.9, yaw=max(-.6, min(.6, (x - .3) * .5)), nod=.10, arms=(1.9 * seg(lt, 1.4, 1.8) + .3, .8), blink=lt - 1.5)
        cam((lerp(.8, -.6, ease(u)), lerp(-3.0, -3.3, u), lerp(1.9, 1.2, u)), (lerp(.10, -.20, u), .2, lerp(.45, .58, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def pairpath(y0, ph=0.):
    return lambda q: (-7.5 + 8.6 * q, y0 + .42 * math.sin(q * 11) + .14 * math.sin(q * 23 + 1))


def s_twins(S, T):
    """These two walk together. Same bend to the left, same bend to the right, like skaters on the ice."""
    R.lake("dusk", seed=25)
    TR = [R.Track(pairpath(y), .13, 150) for y in (-.55, .45)]
    ST = [R.stone(.24, 9, 7, R.RED, "ta"), R.stone(.24, 9, 8, (.02, .40, .30), "tb")]
    z = R.ziad((-.1, 1.7, 0), .05)
    D = [R.Dust(8, seed=i, size=.05) for i in range(2)]
    d = T.w(5) - T.w(4)

    def anim(t, lt, u):
        q = lerp(.68, 1.0, seg(lt, 0, d + .1))
        for i, (tr, s) in enumerate(zip(TR, ST)):
            tr.cut(q)
            x, y = tr.path(q)
            x1, y1 = tr.path(q - .01)
            s.location = (x, y, .003 * math.sin(lt * 45 + i))
            s.rotation_euler.z = .7 * math.atan2(y - y1, x - x1)
            D[i].move(t, (x - .2, y), (-1, 0), .8, 1.)
        hands(z, HANG, ((.34 + .1 * math.sin(lt * 3), -.44, 1.14, .1, .9), (-.34 + .1 * math.sin(lt * 3), -.44, 1.14, .1, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .2, u), pitch=.12, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(2.4, .7, ease(u)), lerp(-2.7, -3.6, u), lerp(.42, 1.35, ease(u))), (lerp(-.7, .1, u), .1, lerp(.50, .66, u)), 25, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_hands(S, T):
    """Does one of them hold the other's hand? He has a look. The two head bands are tied together in a bow. He takes off his cap; this is private."""
    R.lake("dusk", seed=26)
    for y in (-.62, .50):
        R.groove([(x, y + .04 * math.sin(x * 2)) for x in np.linspace(-9, 0, 60)], .13)
    A_, B_ = R.stone(.27, 9, 7, R.RED, "ta"), R.stone(.27, 9, 8, (.02, .40, .30), "tb")
    A_.location, B_.location = (-.38, -.42, 0), (.42, -.42, 0)
    m1, m2 = K.pbr("bw1", R.RED, .7, bump=.3, bscale=70), K.pbr("bw2", (.02, .40, .30), .7, bump=.3, bscale=70)
    c = Vector((.02, -.62, .30))
    for s, m, x in ((-1, m1, -.18), (1, m2, .22)):
        K.tube("bw", [(x, -.60, .26), (x * .5, -.64, .24), c], .016, m)
        for q in (-1, 1):
            K.tube("bw", [c, c + Vector((s * .05 + q * .015, -.02, .05 * q)), c + Vector((s * .11, -.03, .06 * q)), c + Vector((s * .05, -.03, .015 * q)), c], .013, m)
        K.tube("bw", [c, c + Vector((s * .03, -.04, -.08)), c + Vector((s * .06, -.05, -.16))], .012, m, None, [1, 1, .5])
    b = R.burghi(cap=False)
    H = K.empty("hat", (0, 0, 0))
    gr, cr = K.pbr("rcg", R.GRN, .55, coat=.2), K.pbr("rcc", (1, .74, .36), .5)
    K.keep(K.prim("uv_sphere", "c0", gr, H, scale=(.262, .250, .185), segments=72, ring_count=36), lambda c: c.z > -.05)
    K.prim("cylinder", "c1", cr, H, loc=(0, -.235, -.004), rot=(.16, 0, 0), radius=.17, depth=.016, vertices=64, bevel=.006)
    HR = []
    q = random.Random(3)
    for i in range(5):                                                                   # little warm stars instead of a kiss
        HR.append((K.prim("uv_sphere", "hs", K.pbr("wst", (1, .55, .08), .3, emit=(1, .42, .04), es=2.5), None, radius=.022, segments=14, ring_count=10), q.uniform(-.25, .3), q.random()))

    def anim(t, lt, u):
        for o, x, a in HR:
            v = (lt * .6 + a) % 1
            o.location = (.02 + x * (.3 + v), -.55, .42 + .55 * v)
            o.scale = (math.sin(PI * v) * (1 + .3 * math.sin(lt * 15 + a * 9)),) * 3
        k = ease(seg(lt, .8, 1.4))
        place(b, .02, .45, 0, .0)
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, .4, seg(lt, .3, .8)) if lt < 1.1 else .8, lerp(-.8, .5, seg(lt, 1.5, 1.8))), wide=.4, brow=lerp(.2, .8, k), yaw=lerp(0, .25, seg(lt, 1.5, 1.8)), nod=lerp(.28, .10, k), tilt=.10 * math.sin(lt * 2), arms=(1.35 * k + .3, .8), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        M = bpy.data.objects["b_head"].matrix_world @ Vector((0, .02, .37))
        H.location = M.lerp(p + Vector((.02, -.12, .02)), k)
        H.rotation_euler = (lerp(-.14, -1.2, k), 0, .2 * k)
        cam((lerp(.8, -.5, ease(u)), lerp(-2.3, -2.7, u), lerp(.40, .85, u)), (lerp(.02, .0, u), 0, lerp(.52, .72, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nostone(S, T):
    """And here is a track, and at its end: nothing. A spotlight looks for her too."""
    R.lake("night", seed=27)
    P = lambda q: (-8 + 8.2 * q, .10 + .25 * math.sin(q * 6))
    R.groove([P(q) for q in np.linspace(0, 1, 140)], .19)
    e = P(1.)
    K.prim("torus", "en", K.pbr("gvm2", (.46, .26, .13), .9), None, loc=(e[0], e[1], .008), scale=(1, 1, .5), major_radius=.20, minor_radius=.035, major_segments=50)
    SP = K.light("SPOT", (2.0, 1.2, 4.6), 1300, (1, .85, .55), .08, (e[0], e[1], 0), angle=17, blend=.25)
    z = R.ziad((-1.05, .85, 0), .55)
    b = R.burghi()
    Q0 = SP.rotation_euler.copy()

    def anim(t, lt, u):
        k = 1 - ease(seg(lt, .3, 1.5))
        a = Vector((e[0] - 1.6 * k, e[1] + .5 * math.sin(lt * 4) * k, 0)) - Vector((2.0, 1.2, 4.6))
        SP.rotation_euler = a.to_track_quat("-Z", "Y").to_euler()
        place(b, 1.05, .55, 0, -.55)
        C.act(t, 0, look=(-.6, -.7), wide=.7, brow=-.5, yaw=-.3, nod=.18, arms=(.9, .7), blink=lt - 1.9)
        hands(z, HANG, ((.46, -.46, .96, .1, .9), (-.34, -.40, 1.06, .1, .8)), ease(seg(lt, .8, 1.3)))
        K.face(z, brows=.8, lids=.0, jaw=T.amp(t, "Z"), yaw=lerp(.2, .45, u), pitch=.22, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.6, .4, ease(u)), lerp(-2.9, -3.6, u), lerp(.5, 1.35, u)), (lerp(-.25, .05, u), .2, lerp(.55, .74, u)), 26, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_ghost(S, T):
    """A ghost stone?! She comes up out of the mud, see-through, with a sheet and a number zero. Burghi is behind Ziad before the word is over."""
    R.lake("night", seed=28)
    R.groove([(x, -.3) for x in np.linspace(-9, .1, 60)], .19)
    G = K.empty("gh", (0, 0, 0))
    m = K.pbr("ghm", (.06, .55, .50), .4, alpha=.72, emit=(.02, .60, .50), es=.45)
    n, prof = 72, [(.0, .62), (.16, .60), (.27, .52), (.33, .38), (.36, .22), (.42, .04), (.48, -.10)]
    base = [(r, z_, 2 * PI * i / n) for r, z_ in prof for i in range(n)]
    o = K.mesh("gh", [(r * math.cos(a), r * math.sin(a), z_) for r, z_, a in base], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, G)
    for s in (-1, 1):
        K.prim("uv_sphere", "gh", K.pbr("5k", (.012, .012, .02), .3, coat=.6), G, loc=(s * .10, -.285, .42), scale=(.045, .03, .062), segments=24, ring_count=16)
    K.prim("uv_sphere", "gh", K.pbr("5k", (.012, .012, .02), .3, coat=.6), G, loc=(0, -.325, .27), scale=(.045, .03, .055), segments=24, ring_count=16)
    P = K.empty("bb", (0, -.405, .11), G)
    K.prim("cube", "gh", K.pbr("bbc", (1, .80, .46), .6), P, scale=(.10, .008, .075), size=2, bevel=.006)
    V.digits(R.ar(0), K.pbr("bbn", (.70, .03, .01), .4), .34, .004, .006, P, (0, -.012, -.09))
    L = K.light("POINT", (0, 0, .3), 60, (.35, 1, .60), .3, None, G)
    z = R.ziad((.95, .70, 0), -.35)
    b = R.burghi()
    X = random.Random(4)
    a0 = np.array([(r * math.cos(a), r * math.sin(a), z_, a, r) for r, z_, a in base])

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .7))
        G.location = (-.25 + .10 * math.sin(lt * 2), -.30, lerp(-.75, .35, k) + .06 * math.sin(lt * 3.3))
        G.rotation_euler = (0, .10 * math.sin(lt * 2.7), .35)
        v = a0[:, :3].copy()
        w = np.clip((.40 - a0[:, 2]) / .5, 0, 1)
        f = 1 + .16 * w * np.sin(a0[:, 3] * 7 + lt * 6)
        v[:, 0] *= f
        v[:, 1] *= f
        v[:, 2] += .05 * w * np.sin(a0[:, 3] * 5 - lt * 5)
        o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        o.data.update()
        L.data.energy = 60 * k * (1 + .2 * math.sin(lt * 9))
        j = ease(seg(lt, .35, .75))
        place(b, lerp(.35, 1.42, j), lerp(.0, 1.10, j), .42 * math.sin(PI * j), lerp(.3, -.35, j))
        C.act(t, T.amp(t, "B"), look=(-.8, .1), wide=1, brow=-1, yaw=-.25, tilt=-.12 * j, arms=(2.2, 2.3), blink=9, shake=1)
        hands(z, HANG, ((.34, -.38, 1.10, .1, .8), (-.40, -.40, 1.18, -.6, .9)), ease(seg(lt, .5, .9)))
        K.face(z, brows=.9, lids=.25, jaw=.1, yaw=-.30, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.1, -3.5, u), lerp(.6, 1.15, u)), (lerp(.05, .32, u), .1, lerp(.78, .88, u)), 26, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_stolen(S, T):
    """They said somebody had stolen her. Tape round the place, a small number for the evidence, and a drawing: a stone, legs, a bag, a mask."""
    R.lake("dusk", seed=29)
    R.groove([(x, .05) for x in np.linspace(-9, .25, 60)], .19)
    m, bk = K.pbr("tpy", (1, .60, .01), .5), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    P = [(-.75, -.75), (1.05, -.75), (1.05, .75), (-.75, .75)]
    for i, (x, y) in enumerate(P):
        K.prim("cylinder", "tp", K.pbr("fst", (.10, .13, .14), .4, .8), None, loc=(x, y, .30), radius=.020, depth=.60, vertices=16)
        a, c = Vector((x, y, .50)), Vector((*P[(i + 1) % 4], .50))
        n = 24
        v = []
        for j in range(n + 1):
            p = a.lerp(c, j / n) - Vector((0, 0, .10 * 4 * (j / n) * (1 - j / n)))
            v += [p - Vector((0, 0, .035)), p + Vector((0, 0, .035))]
        o = K.mesh("tp", v, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n)], m, None, smooth=False)
        o.data.materials.append(bk)
        for p in o.data.polygons:
            p.material_index = p.index % 3 == 0
    EV = K.empty("ev", (.55, -.10, 0))
    for s in (-1, 1):
        K.prim("cube", "ev", m, EV, loc=(0, s * .045, .11), rot=(s * .42, 0, 0), scale=(.085, .004, .115), size=2)
    V.digits(R.ar(1), bk, .26, .004, .006, EV, (0, -.100, .03)).rotation_euler = (PI / 2 - .42, 0, 0)
    BD = K.empty("bd", (1.55, .95, 1.15))                                                 # the drawing on a board
    BD.rotation_euler = (-.08, 0, -.35)
    for x in (-.45, .45):
        K.tube("bd", [(x, .04, .5), (x * 1.15, .10, -1.15)], .022, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), BD)
    K.prim("cube", "bd", K.pbr("bdp", (1, .80, .48), .7), BD, scale=(.52, .015, .60), size=2, bevel=.01)
    ik = K.pbr("ink", (.10, .03, .01), .8)
    ln = lambda pts, r=.010: K.tube("bd", [(x, -.022, z_) for x, z_ in pts], r, ik, BD)
    ln([(.16 * math.cos(a) + .02 * math.sin(3 * a), .32 + .17 * math.sin(a)) for a in np.linspace(0, 2 * PI, 20)])
    ln([(-.16, .36), (-.05, .40), (.05, .40), (.16, .36)], .030)
    for s in (-1, 1):
        K.prim("uv_sphere", "bd", K.pbr("bbc", (1, .80, .46), .6), BD, loc=(s * .055, -.055, .39), scale=(.024, .008, .018), segments=16, ring_count=10)
        ln([(s * .04, -.12), (s * .10, -.32), (s * .13, -.50)])
    ln([(0, .15), (.01, 0), (0, -.12)])
    ln([(0, .08), (-.14, .02), (-.22, .10)])
    ln([(0, .08), (.12, .04), (.18, -.06)])
    ln([(.26 + .11 * math.cos(a), -.17 + .11 * math.sin(a) * 1.1) for a in np.linspace(0, 2 * PI, 16)])
    R.stone(.05, 8, name="bg").location = (0, 0, -9)
    z = R.ziad((-1.35, .95, 0), .45)
    b = R.burghi()

    def anim(t, lt, u):
        BD.rotation_euler.y = .02 * math.sin(lt * 2)
        place(b, .52, 1.25, 0, .15)
        C.act(t, 0, look=(lerp(.8, -.6, seg(lt, 1.2, 1.4)), .1), wide=.5, brow=lerp(.4, -.8, seg(lt, 1.0, 1.3)), yaw=lerp(.45, -.1, seg(lt, 1.2, 1.5)), arms=(.5, .6 + .5 * seg(lt, 1.2, 1.6)), blink=lt - 1.7)
        hands(z, HANG, ((.44, -.42, 1.20, .1, .9), (-.22, -.30, 1.45, -1.0, 1.0)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.4, lids=.22, jaw=T.amp(t, "Z"), yaw=lerp(.5, .3, u), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(1.7, 1.2, u)), (lerp(-.05, .25, u), .3, lerp(.75, .85, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def door(b, r=.115):
    """A small round door in Burghi's belly. Returns (door empty, empty behind it)."""
    B = bpy.data.objects["b_body"]
    for o in list(bpy.data.objects):
        if o.name.startswith(("dial", "needle")):
            bpy.data.objects.remove(o)
    br = K.pbr("gol", (1, .66, .22), .22, 1.)
    F = K.empty("df", (0, -.218, .235), B)
    F.rotation_euler.x = -.12
    K.prim("torus", "do", br, F, rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.013, major_segments=60)
    K.prim("cylinder", "do", K.pbr("dod", (.02, .008, .004), .9), F, loc=(0, .004, 0), rot=(PI / 2, 0, 0), radius=r * .98, depth=.02, vertices=50)
    D = K.empty("dr", (-r, -.012, 0), F)
    K.prim("cylinder", "do", K.pbr("b_cream", (.90, .74, .46), .35, coat=.4), D, loc=(r, 0, 0), rot=(PI / 2, 0, 0), radius=r * .97, depth=.018, vertices=60, bevel=.005)
    K.prim("uv_sphere", "do", br, D, loc=(r * 1.72, -.018, 0), radius=.014, segments=16, ring_count=10)
    for i in range(3):
        K.prim("cube", "do", K.pbr("dod", (.02, .008, .004), .9), D, loc=(r, -.010, .03 * (i - 1)), scale=(.045, .002, .005), size=2)
    return D, F


def s_me(S, T):
    """Me?! No, no. There is nothing in my belly! Both claws in front of a small round door, and an eye on each side."""
    R.lake("dusk", seed=30)
    b = R.burghi()
    D, F = door(b)
    DR = [K.prim("uv_sphere", "sw", K.pbr("swt", (.7, .95, 1), .04, coat=1., alpha=.7), None, segments=14, ring_count=10) for _ in range(5)]

    def anim(t, lt, u):
        place(b, 0, 0, 0, .05 + .06 * math.sin(lt * 3))
        n = math.sin(lt * 9)
        C.act(t, T.amp(t, "B"), look=(.9 * (1 if math.sin(lt * 3.1) > 0 else -1), .05), wide=.8, brow=-.9, yaw=.38 * n * (lt < 2.0), arms=(1.02 + .05 * n, 1.02 - .05 * n), blink=lt - 1.9, shake=.3)
        for s in (-1, 1):
            bpy.data.objects["b_arm.%d" % s].rotation_euler.z = -s * .95
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        for i, o in enumerate(DR):
            v = (lt * .8 + i / 5) % 1
            o.location = M @ Vector(((-1) ** i * (.30 + .02 * i), -.17, .42 - .42 * v * v))
            o.scale = (.013, .012, .018 * (1 + .4 * v))
        D.rotation_euler.z = .10 * abs(math.sin(lt * 14)) * (math.sin(lt * 2.3) > .2)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.9, -2.2, u), lerp(.7, .95, u)), (0, 0, lerp(.86, .90, u)), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_cough(S, T):
    """Something rattles. Through the small slits there is a glow and a round shadow that rolls from left to right. He coughs. The coach looks at him for a long time."""
    R.lake("dusk", seed=31)
    b = R.burghi()
    D, F = door(b)
    PB = R.stone(.055, 12, name="pb", col=(.62, .24, .06))
    PB.parent = F
    K.light("POINT", (0, .02, .03), .35, (1, .6, .2), .03, None, F)
    z = R.ziad((.85, .55, 0), -.45)
    SW = K.pbr("sdl", (1, .72, .22), .5, emit=(1, .5, .08), es=1.2)
    LN = [K.tube("sn", [(.0, 0, 0), (.05, 0, .02), (.10, 0, 0)], .008, SW) for _ in range(6)]

    def anim(t, lt, u):
        c = seg(lt, 1.15, 1.25) * (1 - seg(lt, 1.35, 1.6)) + seg(lt, 1.7, 1.8) * (1 - seg(lt, 1.9, 2.1))
        r = seg(lt, .15, .25) * (1 - seg(lt, 1.0, 1.1))
        place(b, -.35 + .02 * math.sin(lt * 55) * r, -.05, 0, .10)
        C.act(t, .9 * c, look=(lerp(.7, .9, u), lerp(.3, .1, c)), wide=.3 + .7 * r, brow=lerp(-1, .3, seg(lt, 1.0, 1.4)), yaw=.18, nod=-.10 + .28 * c, arms=(.5, .7 + 1.5 * c), blink=lt - 1.2, shake=r)
        D.rotation_euler.z = -.55 * abs(math.sin(lt * 17)) * r
        PB.location = (.05 * math.sin(lt * 17), -.012, -.075 + .02 * abs(math.sin(lt * 23)) * r)
        bpy.context.view_layer.update()
        p = F.matrix_world.translation
        for i, o in enumerate(LN):
            a = 2 * PI * i / 6 + .5
            q = (lt * 5 + i * .17) % 1
            o.location = p + Vector(((.17 + .10 * q) * math.cos(a), -.06, (.17 + .10 * q) * math.sin(a)))
            o.rotation_euler = (0, -a, 0)
            o.scale = (.6 * r + .0001,) * 3
        hands(z, HANG, ((.24, -.30, 1.10, .1, .4), (-.24, -.30, 1.10, .1, .4)), ease(seg(lt, .3, .8)))
        K.face(z, brows=lerp(.1, .9, seg(lt, .8, 1.2)), lids=.34, jaw=0, yaw=-.45, pitch=.14, blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-.9, .25, ease(u)), lerp(-1.9, -3.0, ease(u)), lerp(.62, 1.1, u)), (lerp(-.33, .10, ease(u)), 0, lerp(.66, .92, ease(u))), 27, roll=lerp(-.06, .04, u))
        return {}
    return anim
