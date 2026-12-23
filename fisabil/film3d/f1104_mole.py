"""FILM 11, scene 4: under the trunks a mole with a miner's lamp and a cart on rails of root. Whoever rides with him sees the ceiling: the roots hold hands.

Lines: 0 B who is this? and where are his glasses? | 1 Z this is a mole. He knows every street here | 2 B has he a driving licence? | 3 Z he does not see well. But he knows the way by his nose | (the cart drops into the dark; he screams) | 4 B Ziad! The driver has shut his eyes! |
5 Z hold tight! And look at the ceiling! | 6 B roots... roots everywhere! | 7 Z and look where they go | 8 B this root holds the hand of its neighbour! | 9 Z and its neighbour holds the hand of its neighbour. To the end of the wood
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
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
FULL = ("s_drop", "s_blind", "s_ceiling", "s_every")
SOURCES = []


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_street)), dict(t0=w(2) - .3, f=live(s_licence)), dict(t0=w(3) - .3, f=live(s_nose)), dict(t0=T.we(3) + .15, f=live(s_drop)), dict(t0=w(4) - .3, f=live(s_blind)),
            dict(t0=w(5) - .3, f=live(s_ceiling)), dict(t0=w(6) - .3, f=live(s_every)), dict(t0=w(7) - .3, f=live(s_where)), dict(t0=w(8) - .3, f=live(s_hand)), dict(t0=w(9) - .3, f=live(s_chain))]


def dark(tgt=(0, 0, .2), k=1.):
    """Air under the ground: warm key, a little green from behind."""
    K.world((.035, .030, .022), 1)
    K.light("AREA", (-1.0, -1.35, .45), 26 * k, (1, .90, .70), .7, tgt).visible_glossy = False
    K.light("AREA", (.9, 2.6, .5), 26 * k, (.35, .95, .70), .8, tgt).visible_glossy = False


def cave(seed=3, y0=-7, y1=14):
    """A quiet straight piece of the burrow, wider, floor at z = 0."""
    G.tunnel(y0, y1, 2.3, seed, 1.3, True, True)
    for o in bpy.data.objects:
        if o.parent is None:
            o.location.z += .95


def s_who(S, T):
    """Who is this? Light falls through the hole in the ceiling on a heap of golden leaves; Burghi sticks in it upside up, spits out a leaf; in front of him the ground bulges, a lamp, a nose, two claws."""
    cave(5)
    dark((0, 0, .8), 1.5)
    K.light("SPOT", (0, .25, 4.2), 420, (1, .86, .55), .12, (0, .25, 0), angle=34, blend=.4)
    b = G.burghi()
    q = random.Random(3)
    for i in range(170):
        r, a = .75 * q.random() ** .6, q.uniform(0, 2 * PI)
        E = G.leaf(None, q.uniform(.05, .085), (r * math.cos(a) - .45, .35 + r * math.sin(a) * .8, .03 + .30 * (1 - r / .75) * q.random()), veins=False)
        E.rotation_euler = (q.uniform(-1.8, -1.1), q.uniform(-.4, .4), q.uniform(0, 6))
    M = G.Mole((.62, -.42, 0), .9, .95)
    HP = [K.prim("ico_sphere", "hp", K.pbr("ert", (.24, .10, .03), .95, bump=1., bscale=12), None, loc=(.62 + .34 * math.cos(a), -.42 + .30 * math.sin(a), .02), scale=(.13, .12, .09), subdivisions=3) for a in np.linspace(0, 2 * PI, 14, endpoint=False)]
    fl = G.falling(16, 3, ((-.7, .3), (-.1, .9), (0, 3)))

    def anim(t, lt, u):
        fl(t * 1.6)
        s = T.amp(t, "B")
        k = ease(seg(lt, .10, .55))
        M.E.location.z = lerp(-.95, -.10, k) + .02 * math.sin(lt * 7)
        M.pose(t, (1.1, 1.1), nod=-.10 + .06 * math.sin(lt * 9), yaw=.12 * math.sin(lt * 3))
        place(b, -.45, .35, -.10, .75 + .04 * math.sin(lt * 6))
        C.act(t, s, look=(.4, lerp(-.2, -.45, k)), wide=lerp(.2, .9, k), brow=lerp(-.4, .7, k), yaw=.15, nod=.10, tilt=.10, arms=(1.4, 1.3 + .6 * seg(lt, 1.2, 1.5)), blink=lt - .8)
        cam((lerp(1.7, -.2, ease(u)), lerp(-2.7, -2.9, u), lerp(1.0, 1.35, u)), (lerp(.05, .02, u), .1, lerp(.95, .80, u)), 21, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_street(S, T):
    """This is a mole. He knows every street here. A crossing of burrows with brass street numbers; the mole salutes with his lamp, points three ways at once; Ziad has to bend his head."""
    cave(8)
    dark((0, 0, 1.), 1.7)
    for i, (x, y, a) in enumerate(((-1.35, 1.6, .7), (1.30, 1.9, -.7), (0, 4.2, 0))):
        G.number(("١٧", "١٨", "١٩")[i], (x, y, 1.72 if i < 2 else 1.9)).rotation_euler.z = a
        K.prim("ico_sphere", "ho", K.pbr("hol", (.012, .006, .003), 1.), None, loc=(x * 1.35, y + .35, .85), rot=(0, 0, a), scale=(.55, .2, .75), subdivisions=4)
        K.light("POINT", (x * 1.1, y - .2, 1.35), 14, (1, .70, .34), .06)
    z = G.ziad((-.42, .25, 0), .15)
    M = G.Mole((.42, -.05, 0), -.15, 1.15)

    def anim(t, lt, u):
        k = ease(seg(lt, .9, 1.2))
        M.pose(t, (lerp(2.4, 1.2 + .8 * math.sin(lt * 8), k), lerp(.3, 1.2 - .8 * math.sin(lt * 8), k)), nod=-.08, yaw=lerp(0, .8 * math.sin(lt * 5), k), hop=.03 * abs(math.sin(lt * 8)) * k)
        hands(z, HANG, ((.46, -.32, 1.02, .5, .3), (-.34, -.20, 1.02, .1, .6)), ease(seg(lt, .05, .4)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(.35, .05, seg(u, .5, .7)), pitch=.10, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.1, -2.7, u), lerp(1.55, 1.2, u)), (lerp(.02, .06, u), .2, lerp(1.0, 1.04, u)), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_licence(S, T):
    """Has he a driving licence? Burghi with form and stamp before the mole; the mole holds up a card: his picture is one black dot with a pink nose; he bites off a corner."""
    cave(11)
    dark((0, 0, .9), 1.7)
    b = G.burghi()
    M = G.Mole((.55, -.05, .10), -.35, 1.25)
    SH = G.sheet(.32, .44)
    CD = K.empty("cd", (0, 0, 0))
    K.prim("cube", "cd", K.pbr("lic", (.10, .40, .30), .6), CD, scale=(.17, .006, .115), size=2, bevel=.012)
    K.prim("cube", "cd", G.PAPER(), CD, loc=(-.075, -.006, .01), scale=(.068, .004, .080), size=2)
    K.prim("ico_sphere", "cd", K.pbr("mof2", (.03, .025, .03), .9), CD, loc=(-.075, -.012, .0), scale=(.045, .004, .055), subdivisions=3)
    K.prim("ico_sphere", "cd", K.pbr("mos", (.86, .40, .24), .5), CD, loc=(-.075, -.017, .012), radius=.013, subdivisions=3)
    for i in range(4):
        K.prim("cube", "cd", G.GOLD(), CD, loc=(.075, -.006, .065 - .04 * i), scale=(.065 - .012 * (i % 2), .003, .007), size=2)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .75, 1.1))
        place(b, -.52, .05, 0, .45)
        C.act(t, s, look=(.5, -.25 + .1 * k), wide=.3 + .5 * k, brow=lerp(-.7, .8, k), yaw=.18, nod=.08, arms=(lerp(1.3, 1.7, .5 + .5 * math.sin(lt * 6)), 1.7), blink=lt - .6)
        G.hold(b, SH, -1, (.02, -.06, .24), (-.12, .06, 0))
        M.pose(t, (lerp(.4, 1.75, k), .7), nod=-.05, yaw=-.25 + .35 * k, tilt=.10 * math.sin(lt * 4))
        bpy.context.view_layer.update()
        A = M.arms[0][0]
        CD.location = A.matrix_world @ Vector((-.02, -.30, .10))
        CD.rotation_euler = (0, .12 * math.sin(lt * 7), -.15)
        cam((lerp(1.0, -.55, ease(u)), lerp(-2.7, -2.35, u), lerp(1.0, 1.3, u)), (lerp(.05, .08, u), 0, lerp(.98, 1.0, u)), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_nose(S, T):
    """He does not see well. But he knows the way by his nose. The pink nose fills the picture, trembles left, trembles right; focus pulls back: all sit in the cart; he pulls the lever."""
    G.tunnel(-16, 6, 1.75, 3, 1.2)
    z = G.ziad((0, 0, 0), 0)
    b = G.burghi()
    M = G.Mole()
    CT = G.Cart(40)
    LV = K.empty("lv", (.38, -.55, .85), CT.E)
    K.tube("lv", [(0, 0, 0), (0, 0, .34)], .018, G.GOLD(), LV)
    K.prim("ico_sphere", "lv", K.pbr("prt", G.RED, .55), LV, loc=(0, 0, .36), radius=.045, subdivisions=4)
    L = K.light("AREA", (0, 0, 0), 26, (1, .91, .74), .8, None)
    L.visible_glossy = False
    K.world((.035, .030, .022), 1)
    d = T.we(3) - T.w(3) + .45

    def anim(t, lt, u):
        X, yaw = CT.put(-.6, t, .01 * math.sin(lt * 5))
        G.aboard(X, yaw, b, z, M, bx=-.10, zx=.12)
        k = ease(seg(lt, d * .42, d * .75))
        LV.rotation_euler.x = lerp(-.5, .7, ease(seg(lt, d * .88, d * .97)))
        M.pose(t, (.7, lerp(.9, 1.3, k)), nod=-.10 + .05 * math.sin(lt * 9), yaw=.28 * math.sin(lt * 4.6), tilt=.06 * math.sin(lt * 6))
        hands(z, HANG, ((.34, -.36, 1.00, .3, .4), (-.30, -.30, 1.04, .3, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=.10, pitch=.10, blink=lt - 1.6)
        S3.wear(z)
        C.act(t, 0, look=(0, -.35), wide=.6, brow=-.6, nod=.05, tilt=.05, arms=(1.3, 1.3), blink=lt - 1.3)
        n = M.N.matrix_world.translation
        f = X.to_3x3() @ Vector((0, -1, 0))
        r = X.to_3x3() @ Vector((1, 0, 0))
        p = n + f * lerp(.42, 2.35, k) + r * lerp(.20, -.45, k) + Vector((0, 0, lerp(.02, .45, k)))
        L.location = p + Vector((-.3, 0, .35))
        L.rotation_euler = (n - L.location).to_track_quat("-Z", "Y").to_euler()
        cam(p, n + Vector((0, 0, lerp(.0, .22, k))) - f * .4 * k, lerp(26, 21, k), roll=lerp(.12, -.04, u))
        return {}
    return anim


def ride(S, T, v0=6., lamp=60, y_start=-4., zl=True):
    """Cart, riders and tunnel in full run. Returns the pieces and step(t, lt) -> (matrix, forward, right)."""
    G.tunnel(-62, 8, 1.75, 3, 1.35)
    K.world((.040, .034, .026), 1)
    z = G.ziad((0, 0, 0), 0) if zl else None
    b = G.burghi()
    M = G.Mole()
    CT = G.Cart(lamp)
    L = K.light("AREA", (0, 0, 0), 40, (1, .91, .74), .8, None)
    L.visible_glossy = False

    def step(t, lt, y=None, **k):
        y = y_start - v0 * lt if y is None else y
        X, yaw = CT.put(y, t, .05 * math.sin(lt * 11) + .03 * math.sin(lt * 17), dz=.03 * abs(math.sin(lt * 23)))
        G.aboard(X, yaw, b, z, M, **k)
        R = X.to_3x3()
        return X, R @ Vector((0, -1, 0)), R @ Vector((1, 0, 0))

    def lit(p, tgt):
        L.location = p + Vector((-.25, 0, .30))
        L.rotation_euler = (tgt - L.location).to_track_quat("-Z", "Y").to_euler()
    return z, b, M, CT, step, lit


def s_drop(S, T):
    """The cart tips over an edge into the dark: from ahead, the three faces rush after us, leaves, sparks at the wheels, Burghi's arms up, his mouth as wide as a gate."""
    z, b, M, CT, step, lit = ride(S, T)
    SP = W.Dots(60, (1, .62, .20), 7., "spk")
    q = random.Random(4)
    PP = [(q.choice((-1, 1)), q.random(), q.uniform(-.6, .6), q.uniform(.3, 1.2)) for _ in range(60)]
    sc = [G.leaf(None, .06, veins=False) for _ in range(12)]

    def anim(t, lt, u):
        y = -2.6 - .6 * lt - 2.6 * lt ** 2 if lt < 1.25 else -2.6 - .75 - 4.06 - 7.1 * (lt - 1.25)
        X, f, r = step(t, lt, y, hop=.10 * seg(lt, .5, .9), bx=-.24, zx=.22, zy=.30, by=.20)
        g = ease(seg(lt, .35, .7))
        M.pose(t, (1.4, 1.4), nod=-.12, lean=-.10 * g, shut=1 if lt > .8 else 0)
        hands(z, UP, ((.42, -.30, 1.02, .2, .3), (-.42, -.30, 1.02, .2, .3)), 1)
        K.face(z, brows=1., lids=.5, jaw=.75 * g, yaw=.1 * math.sin(lt * 6), blink=9)
        S3.wear(z)
        C.act(t, .95 * g, look=(.1 * math.sin(lt * 9), .1), wide=1., brow=.9, nod=-.10 * g, tilt=.08 * math.sin(lt * 8), arms=(lerp(1.2, 2.9, g), lerp(1.2, 2.9, g)), blink=9, shake=.6)
        pts = []
        for s, a, x, h in PP:
            w = (lt * 2.4 + a) % 1
            pts.append(X @ Vector((s * .42 + x * w * .5, -.66 + 1.8 * w, .05 + h * .5 * math.sin(PI * w))))
        SP.set(pts, .009 * (lt > .3) + .0001)
        for i, E in enumerate(sc):
            w = (lt * 1.6 + i / 12) % 1
            E.location = X @ Vector((.5 * math.sin(i * 2.4), -1.4 + 3.4 * w, .9 + .7 * math.sin(i * 1.7 + w * 3)))
            E.rotation_euler = (lt * 7 + i, lt * 5, i)
        n = X @ Vector((0, 0, 1.25))
        c = G.path(y - lerp(1.9, 2.55, ease(u)))
        p = Vector((c.x, c.y, c.z)) + r * .35 * math.sin(lt * 2) + Vector((0, 0, lerp(.55, -.10, ease(u))))
        lit(p, n)
        cam(p, n, 18, roll=.22 * math.sin(lt * 2.6))
        return {}
    return anim


def s_blind(S, T):
    """Ziad! The driver has shut his eyes! Beside the mole: blissful, eyes shut, the nose in the wind, whiskers fly; behind him Burghi's face pushes in, waves a claw before the shut eyes."""
    z, b, M, CT, step, lit = ride(S, T, 6.5, 50, -9., False)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        X, f, r = step(t, lt, by=-.02, my=-.66, bx=-.20, yb=.10)
        M.pose(t, (1.1 + .2 * math.sin(lt * 3), 1.1 - .2 * math.sin(lt * 3)), nod=-.16 + .04 * math.sin(lt * 5), tilt=.10 * math.sin(lt * 2.4), shut=1)
        C.act(t, s, look=(.5, -.6), wide=1., brow=-.7, yaw=.12, nod=.12, tilt=-.06, arms=(2.3 + .4 * math.sin(lt * 15), 2.6), blink=lt - 1.4, shake=.4)
        n = X @ Vector((-.03, -.45, 1.10))
        p = X @ Vector((lerp(.62, -.38, ease(u)), -2.05, lerp(1.05, 1.42, u)))
        lit(p, n)
        cam(p, n, 21, roll=.10 * math.sin(lt * 3.1))
        return {}
    return anim


def s_ceiling(S, T):
    """Hold tight! And look at the ceiling! Low before the cart, looking up: Ziad holds his hair with one hand and points with the other; over them the roots flash by like the lamps of a road tunnel."""
    z, b, M, CT, step, lit = ride(S, T, 6.5, 70, -14.)

    def anim(t, lt, u):
        X, f, r = step(t, lt, by=.46, zy=-.05, bx=-.24, zx=.10, my=-.72)
        M.pose(t, (1.1, 1.1), nod=-.14, shut=1)
        k = ease(seg(lt, .55, .85))
        hands(z, HANG, ((lerp(.42, .40, k), lerp(-.34, -.18, k), lerp(1.02, 1.95, k), .3, .2), (-.40, -.32, 1.02, .2, .3)), 1)
        K.face(z, brows=.9, lids=.2, jaw=T.amp(t, "Z"), yaw=-.05, pitch=lerp(.02, -.20, k), blink=lt - .4)
        S3.wear(z)
        C.act(t, 0, look=(.1, lerp(0, .95, k)), wide=.9, brow=.6, nod=lerp(.05, -.25, k), arms=(2.0, 2.0), blink=lt - .9, shake=.3)
        n = X @ Vector((.02, 0, lerp(1.35, 1.75, k)))
        p = X @ Vector((lerp(-.62, .10, ease(u)), -1.95, lerp(1.45, 1.10, u)))
        lit(p + Vector((0, 0, .2)), n)
        cam(p, n, 19, roll=.10 * math.sin(lt * 2.7 + 1))
        return {}
    return anim


def s_every(S, T):
    """Roots... roots everywhere! His view: we fly backwards on the cart, look up into the arches: glowing arms cross over us, hang down, whip past, close to the lens; at the lower edge his big eyes run from one to the next."""
    z, b, M, CT, step, lit = ride(S, T, 7., 90, -20., False)
    q = random.Random(12)
    for i in range(46):                                                                      # more of them, hanging into the way
        y = -52 + i * .9 + q.uniform(-.3, .3)
        c, a = G.path(y), q.uniform(.6, PI - .6)
        p0 = Vector((c.x + 1.6 * math.cos(a), y, c.z + 1.6 * math.sin(a)))
        G.roots([[p0, p0 + Vector((q.uniform(-.2, .2), .1, -.3)), p0 + Vector((q.uniform(-.3, .3), q.uniform(-.2, .2), -.62))]], .045, None, i, 2)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        X, f, r = step(t, lt, by=-.35, my=9., bx=0.)
        C.act(t, s, look=(.9 * math.sin(lt * 7), .85), wide=1., brow=.8, nod=-.30, yaw=.3 * math.sin(lt * 3.5), arms=(2.6, 2.6), blink=lt - 1.3)
        n = X @ Vector((0, .6, lerp(1.70, 1.62, u)))
        p = X @ Vector((lerp(.42, -.42, ease(u)), -2.0, lerp(.98, 1.16, u)))
        lit(p, X @ Vector((0, -.3, 1.4)))
        cam(p, n, 17, roll=.16 * math.sin(lt * 2.3))
        return {}
    return anim


def s_where(S, T):
    """And look where they go. The cart rolls slowly; one root on the wall carries a run of lights; Ziad's finger follows it, and so do we, ahead into the dark."""
    K.world((.035, .030, .022), 1)
    G.tunnel(-20, 6, 1.75, 6, .9)
    z = G.ziad((0, 0, 0), 0)
    b = G.burghi()
    CT = G.Cart(46)
    X0 = np.linspace(-20, 5, 60)
    RP = [tuple(G.path(y) + Vector((1.42 - .06 * math.sin(y * 1.7), 0, .30 + .22 * math.sin(y * .9)))) for y in X0]
    G.roots([RP], .10, None, 5, 14)
    PU = W.Dots(60, (1, .84, .45), 6., "pul")
    L = K.light("AREA", (0, 0, 0), 34, (1, .91, .74), .8, None)
    L.visible_glossy = False

    def anim(t, lt, u):
        y = -1.0 - 1.1 * lt
        X, yaw = CT.put(y, t, .012 * math.sin(lt * 6))
        G.aboard(X, yaw, b, z, None, bx=-.24, by=.42, zy=-.38, zx=.08, yb=.55, yz=.35)
        PU.set([W.line(RP, [((i / 60 * 1.0 - lt * .10) % 1)])[0] + np.array((-.10, 0, 0)) for i in range(60)], [.020 + .012 * (i % 3 == 0) for i in range(60)])
        k = ease(seg(lt, .05, .5))
        hands(z, HANG, ((lerp(.5, .56, k), -.40, 1.36, .5, .2), (-.36, -.32, 1.02, .2, .4)), k)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(.0, .35, k), blink=lt - .9)
        S3.wear(z)
        C.act(t, 0, look=(.8, .1), wide=.7, brow=.6, yaw=.3, arms=(1.4, 1.4), blink=lt - 1.3)
        n = X @ Vector((lerp(.15, .38, u), -.1, 1.28))
        p = X @ Vector((lerp(-.95, -.45, ease(u)), lerp(-2.3, -2.6, u), lerp(1.3, 1.5, u)))
        L.location = p + Vector((0, 0, .3))
        L.rotation_euler = (n - L.location).to_track_quat("-Z", "Y").to_euler()
        cam(p, n, 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_hand(S, T):
    """This root holds the hand of its neighbour! Two hands of root, finger in finger, a warm light where they touch; Burghi's face behind them, one eye through the gap."""
    cave(15)
    K.world((.040, .034, .026), 1)
    K.light("AREA", (-1.4, -1.6, 1.9), 30, (1, .80, .5), .8, (0, 0, 1.15)).visible_glossy = False
    K.light("AREA", (1.5, 1.9, 1.6), 40, (.35, .95, .70), .8, (0, .3, 1.2)).visible_glossy = False
    A = G.roothand(None, (-.16, -.62, .84), .92, 1)
    B_ = G.roothand(None, (.16, -.62, .84), .92, 1, K.pbr("rtr", (.60, .13, .02), .5, emit=(.8, .14, .01), es=.25))
    PL = K.light("POINT", (0, -.74, 1.12), 5, (1, .62, .24), .05)
    b = G.burghi()
    PU = W.Dots(40, (1, .84, .45), 6., "pul")

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .0, .7))
        w = .05 * math.sin(lt * 5) * (1 - seg(lt, .7, 1.4))
        A.location.x, B_.location.x = lerp(-.62, -.17, k), lerp(.62, .17, k)
        A.rotation_euler = (0, w, 0)
        B_.rotation_euler = (0, w, PI)
        PL.data.energy = 9 * k * (1 + .3 * math.sin(lt * 6))
        PU.set([(lerp(-1.6, 1.6, (i / 40 + lt * .22) % 1), -.78, .84 - .22 * abs(lerp(-1.6, 1.6, (i / 40 + lt * .22) % 1)) ** 1.6 * .6) for i in range(40)], .013 * k + .0001)
        place(b, .02, .10, .16, .06 * math.sin(lt * 2))
        C.act(t, s, look=(.25 * math.sin(lt * 4), -.45), wide=1., brow=.9, nod=.12, tilt=.10 * math.sin(lt * 1.6), arms=(2.3, 2.3), blink=lt - 1.1)
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.3, -2.1, u), lerp(1.0, 1.45, u)), (0, -.2, lerp(1.14, 1.18, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_chain(S, T):
    """And its neighbour holds the hand of its neighbour. To the end of the wood. Along an endless chain of clasped hands of root, link after link lights up into the distance; Ziad and Burghi walk beside it, small; at the end it grows bright."""
    G.tunnel(-6, 40, 2.6, 9, .7, False, True)
    K.world((.040, .034, .026), 1)
    n = 15
    H, P = [], []
    for i in range(n):
        x, y = 1.15 + .10 * math.sin(i * 1.3), -1.6 + 2.35 * i
        for q in (-1, 1):
            E = G.roothand(None, (x, y - .16 * q, .28 + .06 * math.sin(i * 2)), .86, 1, K.pbr("rtr", (.60, .13, .02), .5, emit=(.8, .14, .01), es=.25) if q > 0 else None)
            E.rotation_euler = (0, 0, PI / 2 if q > 0 else -PI / 2)
            H.append(E)
        P.append(K.light("POINT", (x - .35, y, .55), 0, (1, .66, .26), .08))
    PU = W.Dots(150, (1, .84, .45), 6., "pul")
    K.light("AREA", (0, 36, .6), 1500, (1, .74, .36), 3., (0, 0, 0)).visible_glossy = False
    K.prim("ico_sphere", "end", K.pbr("endg", (1, .8, .4), 1., emit=(1, .70, .28), es=2.2), None, loc=(0, 39, 0), scale=(2.6, .3, 2.4), subdivisions=4)
    z = G.ziad((-.35, 1.2, -.95), .3)
    b = G.burghi()
    L = K.light("AREA", (-1.4, -1.8, 1.0), 130, (1, .90, .70), .9, (0, 1.2, .4))
    L.visible_glossy = False
    d = T.we(9) - T.w(9) + .6

    def anim(t, lt, u):
        k = seg(lt, d * .12, d * .85) * n
        for i, li in enumerate(P):
            li.data.energy = 26 * ease(seg(k, i, i + 1.2))
        lim = -2.4 + 2.35 * k
        pts = [(1.02 + .06 * math.sin(i), -2.4 + ((i / 150 * 34 + lt * 3) % 34), .34 + .05 * math.sin(i * 2.2)) for i in range(150)]
        PU.set(pts, [.020 if y < lim else .0001 for _, y, _ in pts])
        hands(z, HANG, ((.56, -.28, 1.12, .6, .4), (-.30, -.12, 1.0, .1, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .45, ease(seg(lt, d * .6, d * .75))), blink=lt - 1.2)
        S3.wear(z)
        place(b, -1.15, 1.9, -.95, .5 + 1.6 * ease(seg(lt, d * .5, d * .8)))
        C.act(t, 0, look=(.7, 0), wide=.9, brow=.8, yaw=.25, arms=(1.5, 1.5), blink=lt - 1.6)
        cam((lerp(.25, -.95, ease(u)), lerp(-1.6, -2.4, u), lerp(-.35, 1.0, ease(u))), (lerp(.25, .20, u), 6, lerp(.15, .0, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim
