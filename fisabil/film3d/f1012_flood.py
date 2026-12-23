"""FILM 10, scene 12: the door breaks. A wall of water, faster than a car; everybody rides on it, and the manager serves.

Lines: 0 Z Burghi! the ocean has found a crack in the door! | 1 B everybody to the hotel! quickly! | 2 Z scientists think that the water rushed in like a wall | 3 B how fast was it?! | 4 Z it may have reached a hundred and fifteen kilometres an hour! | 5 B faster than my wheel! faster than a car! | (the wave; they all ride on it)
6 B this is not a sea view! this is the sea! | 7 Z hold on to the bell! | 8 B the room service has arrived! on the wave! | 9 Z and the sea filled up again, in a few years. between two and sixteen years
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import norse as N
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1007_door import wavefolk
    from f1008_thirst import WTR, WOOD, FOA, seabox
    from f1010_walkers import trot
    from f1011_oldfish import bath
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_wave", "s_car")
SOURCES = [(2, 2, "Univ. of Southampton 2025"), (4, 4, "Univ. of Southampton 2025"), (9, 9, "Univ. of Southampton 2025")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_crack)), dict(t0=w(1) - .3, f=live(s_quick)), dict(t0=w(2) - .3, f=live(s_wall)), dict(t0=w(3) - .3, f=live(s_radar)), dict(t0=w(4) - .3, f=live(s_car)), dict(t0=w(5) - .3, f=live(s_wheel)), dict(t0=T.we(5) + .2, f=live(s_wave)),
            dict(t0=w(6) - .3, f=live(s_balcony)), dict(t0=w(7) - .3, f=live(s_bellrope)), dict(t0=w(8) - .3, f=live(s_tray)), dict(t0=w(9) - .3, f=live(s_fill))]


def drops(n, seed=1, r=.03):
    q = random.Random(seed)
    return [(K.prim("uv_sphere", "dr", WTR(), None, segments=12, ring_count=8, radius=1), q.random(), q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(.5, 1.4) * r) for _ in range(n)]


def s_crack(S, T):
    """The ocean has found a crack. Out of the cliff pokes one finger of water, feels about, then the whole hand; a jet shoots over Ziad's hat and knocks the cap off Burghi's head."""
    H_.air("dusk", tgt=(0, 0, 1.3), sunx=-13, y=60, z=-6)
    H_.salt(scale=1.5)
    n, m = 190, 120
    ck = lambda z_: .75 + .16 * math.sin(z_ * 3.3) + .06 * math.sin(z_ * 11)
    v = []
    for j in range(m):
        z_ = lerp(-.1, 6, j / (m - 1))
        for i in range(n):
            x = lerp(-6, 6, i / (n - 1))
            v.append((x, 1.5 + .32 * K.fbm(x * .7, z_ * .7, 12, 5) + .05 * math.sin(z_ * 8 + x) + .55 * math.exp(-((x - ck(z_)) / (.05 + .02 * z_)) ** 2), z_))
    o = K.mesh("rk", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("rkm", .95, .9, 5.), None)
    TB.paint(o, lambda c, nn: tuple(q * (.18 if abs(c.x - ck(c.z)) < .05 + .02 * c.z else 1) for q in H_.strata(c.z, c.x, c.y, .40)[:3]))
    wm = K.pbr("wvm", (.01, .36, .40), .06, coat=1., emit=(0, .26, .28), es=.40, sss=.3, bump=.25, bscale=5.)
    HN = K.empty("hn", (ck(1.9), 1.75, 1.9))
    K.prim("ico_sphere", "hn", wm, HN, loc=(0, -.18, 0), scale=(.20, .26, .20), subdivisions=4)
    K.tube("hn", [(0, .5, 0), (0, .2, 0), (0, -.1, 0)], .16, wm, HN)
    FG = []
    for k in range(4):
        A = K.empty("fg", (-.14 + .095 * k, -.36, .06 - .03 * abs(k - 1.5)), HN)
        K.tube("hn", [(0, .05, 0), (0, -.14, .02), (0, -.30, -.05)], .055, wm, A, [1.1, 1, .7])
        FG.append(A)
    JT = drops(46, 3, .055)
    z = H_.ziad((-.70, .20, 0), .35)
    b = H_.burghi()
    CP = bpy.data.objects["cap"]
    PU = K.prim("cylinder", "pu", WTR(), None, loc=(ck(0), .55, .012), radius=1, depth=.01, vertices=60)
    d = T.we(0) - T.w(0) + .6
    h0 = d * .55

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .45))
        k2 = ease(seg(lt, h0 - .25, h0))
        HN.location.y = lerp(2.1, 1.35, k) - .30 * k2
        for i, A in enumerate(FG):
            A.rotation_euler.x = lerp(.2 + .7 * math.sin(lt * 9 + i), -.1, k2) * (1 if i == 1 or k2 > 0 else 1.2)
            A.scale = (1, 1, 1) if i == 1 or lt > .5 else (.6, .6, .6)
        v = max(0, lt - h0)
        for o_, a, x, y, r in JT:
            f = (lt * 2.6 + a) % 1
            on = v > 0
            o_.location = (ck(1.4) + x * .12 + .10 * x * f, 1.35 - 2.6 * f, 1.45 + .75 * f - 1.1 * f * f + y * .10) if on else (0, 0, -30)
            o_.scale = (r * 1.2, r * 2.6, r * 1.2)
        q = min(1, v * .9)
        PU.scale = (.1 + 1.6 * q, .1 + .9 * q, 1)
        p = ease(seg(lt, .15, .45))
        hands(z, HANG, ((.52, -.05, lerp(1.0, 1.52, p), .3, .3), (-.40, -.30, lerp(1.0, 1.30, p), .4, .6)), 1)
        K.face(z, brows=.9, lids=-.2, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .5, seg(lt, .3, .5)) - .5 * seg(lt, d * .6, d * .7), pitch=-.08, blink=lt - .7)
        S3.wear(z)
        s = .06 * math.sin(lt * 21) * (v > 0)
        place(b, 1.25 + .15 * min(1, v * 4), -.45, .02, lerp(-.9, -.5, k2) + s)
        b.rotation_euler.x = .16 * min(1, v * 6)
        C.act(t, 0, look=(-.6, .3), wide=1., brow=-.8, yaw=.1, arms=(1.4 + 1.1 * min(1, v * 5), 1.4 + 1.1 * min(1, v * 5)), blink=lt - .5, shake=1. * (v > 0))
        CP.location = (.0 + 1.1 * v, -.5 * v, .435 + 1.4 * v - 2.2 * v * v)
        CP.rotation_euler = (5 * v, 7 * v, 0)
        cam((lerp(-2.2, .5, ease(u)), lerp(-3.7, -4.4, u), lerp(.8, 1.4, u)), (lerp(.0, .35, u), .4, lerp(1.4, 1.35, u)), 23, roll=lerp(-.08, .07, u) + s * .2)
        return {}
    return anim


def s_quick(S, T):
    """Everybody to the hotel! He races in front with the bell over his head; behind him in a cloud of dust the crab family, the camel with the bathtub on its back and the old fish in it, the small goat, the elephant."""
    H_.air("dusk", tgt=(0, 0, 1.3), sunx=11, y=70, z=-6)
    H_.salt(scale=1.5)
    H_.walls(60, 6, 84, 150)
    b = H_.burghi()
    BE, _ = H_.bell(None, (0, 0, 0), 1.6)
    CM = H_.Camel((0, 0, 0), PI / 2, 1.05)
    B, WT = bath(None, (0, 0, 0), .56)
    F = H_.Fish((0, 0, 0), .3, .72, cart=False, case=False)
    F.W.hide_render = True
    EL = H_.Elephant((0, 0, 0), PI / 2, 1.15)
    G = H_.Goat((0, 0, 0), PI / 2, 1.1)
    CR = H_.crabs(3, (0, 0, 0), 1.4)
    import race as R
    DU = R.Dust(40, (1, .90, .72), 6, .30)

    def anim(t, lt, u):
        v = lt * 1.9
        g = lt * 11
        s = T.amp(t, "B")
        w = math.sin(lt * 26)
        place(b, 1.7 + v, -.30, .08 * abs(math.sin(lt * 11)), .95)
        b.rotation_euler.y = .24
        C.act(t, s, look=(-.4 + .8 * (math.sin(lt * 3) > 0), .1), wide=.9, brow=-.8, yaw=-.5 + .4 * math.sin(lt * 3), arms=(1.3, 2.75 + .15 * w), blink=lt - .9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        BE.location, BE.rotation_euler = (p.x, p.y - .02, p.z + .02), (0, .5 * w, 0)
        hp = .10 * abs(math.sin(g * .5))
        CM.E.location = (-.55 + v, .55, hp)
        trot(CM, g, t, .8, look=(.2, .3), wide=.6, mouth=1., nod=-.05 + .10 * math.sin(g))
        B.location, B.rotation_euler = (-.75 + v, .55, .98 + hp), (.06 * math.sin(g), .08 * math.sin(g + 1), 0)
        F.R.location = (-.72 + v, .50, 1.18 + hp + .06 * abs(math.sin(g + .6)))
        F.pose(t, look=(.4, .3), wide=1., yaw=.3 * math.sin(lt * 7))
        EL.E.location = (-3.3 + v, 1.4, 0)
        EL.pose(t, walk=g * .8, look=(.3, .1), wide=.8, flap=1., trunk=((0, -.36, -.08), (0, -1.0, -.1), (0, -1.1, .5), (.2 * w, -1.2, .9)))
        G.E.location = (.65 + v, -.75, .22 * abs(math.sin(g * .6)))
        G.pose(t, walk=g * 1.3, wide=.7, look=(.1, .2), blink=lt - .6)
        for i, (E, mv, h) in enumerate(CR):
            mv(lt * 3 + i, 1.)
            E.location = (-.35 - .62 * i + v, -.95 + .1 * i, .07 * abs(math.sin(g * 1.4 + i)))
            E.rotation_euler.z = .35
        DU.move(t, (-1.2 + v, .1), (-2.2, .4), 1., 1.3)
        cam((v + lerp(2.6, -1.0, ease(u)), lerp(-4.0, -6.2, u), lerp(.5, 1.7, u)), (v + lerp(1.1, -.30, ease(u)), .3, lerp(1.2, 1.2, u)), 22, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_wall(S, T):
    """Like a wall. From a rock in the middle of the plain, Ziad small on top: across the whole width of the world the water comes, white head, green body; it breaks round the rock left and right."""
    H_.air("dusk", tgt=(0, 0, 1.4), sunx=-6, y=80, z=-6)
    H_.salt(scale=1.5)
    H_.walls(74, 8, 86, 170)
    BR = H_.Breaker((0, 40, 0), 4.2, 90, 190, 2)
    RK = K.terrain("rk", TB.painted("rkq", .95, .9, 5.), (4, 4), 120, lambda x, y: 2.5 * (1 - seg(math.hypot(x, y) + .22 * K.fbm(x * 1.4, y * 1.4, 2, 5), .52, 1.25)) ** .6 - .04)
    RK.location = (-.55, 1.2, 0)
    TB.paint(RK, lambda c, nn: H_.strata(c.z, c.x, c.y, .34))
    z = H_.ziad((-.55, 1.2, 2.42), PI + .5)
    z.scale = tuple(.62 * s for s in z.scale)
    SP = drops(50, 5, .05)
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        y = lerp(38, 3.6, (lt / d) ** .85)
        BR.E.location.y = y
        BR.move(t, 1.)
        hands(z, HANG, ((.52, -.10, 1.34, .5, .6), (-.52, -.10, 1.34, .5, .6)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.8, yaw=1.15 * (1 - seg(lt, .5, .9)), jaw=T.amp(t, "Z"), blink=lt - 1.)
        S3.wear(z)
        sh = .02 * u * math.sin(lt * 41)
        for o, a, x, q, r in SP:
            f = (lt * 1.4 + a) % 1
            o.location = (-.55 + 1.6 * x, y - 3.2 + q, .6 + 3.4 * f - 3.4 * f * f)
            o.scale = (r * u,) * 3
        cam((lerp(1.6, -.3, ease(u)), lerp(-4.6, -5.4, u), lerp(1.1, 2.3, u) + sh), (lerp(-.2, -.45, u), 2, lerp(2.0, 2.7, u) + sh), 20, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_radar(S, T):
    """How fast was it?! He plays the traffic policeman: white gloves, a red paddle, a speed gun on a tripod; the wind turns his cap, the needle of the gun goes round and round and jumps off."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=9, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(56, 6, 88, 150)
    BR = H_.Breaker((3.8, 15, 0), 3.0, 44, 150, 4)
    BR.E.rotation_euler.z = -.5
    b = H_.burghi()
    TP = K.empty("tp", (.62, -.15, 0))
    for k in range(3):
        a = k * 2 * PI / 3 + .4
        K.tube("tp", [(.30 * math.cos(a), .30 * math.sin(a), 0), (.14 * math.cos(a), .14 * math.sin(a), .5), (0, 0, 1.0)], .018, WOOD(), TP)
    GN = K.empty("gn", (0, 0, 1.12), TP)
    K.prim("cylinder", "gn", K.pbr("gnb", H_.TURQ, .35, coat=.8), GN, rot=(PI / 2, 0, 0), radius=.21, depth=.14, vertices=60, bevel=.02)
    K.prim("cylinder", "gn", K.pbr("cre", H_.CREAM, .6), GN, loc=(0, -.076, 0), rot=(PI / 2, 0, 0), radius=.175, depth=.01, vertices=60)
    K.prim("torus", "gn", H_.GOLD(), GN, loc=(0, -.08, 0), rot=(PI / 2, 0, 0), major_radius=.18, minor_radius=.014, major_segments=60)
    for k in range(9):
        a = lerp(2.4, -2.4, k / 8)
        K.prim("cube", "gn", K.pbr("prt", H_.RED, .55) if k > 6 else K.pbr("blk", (.02, .02, .02), .8), GN, loc=(-.145 * math.sin(a), -.084, .145 * math.cos(a)), rot=(0, -a, 0), scale=(.006, .003, .018), size=2)
    ND = K.empty("nd", (0, -.095, 0), GN)
    K.tube("nd", [(0, 0, -.03), (0, 0, .05), (0, 0, .135)], .010, K.pbr("prt", H_.RED, .55), ND, [1.4, 1, .3])
    K.tube("gn", [(0, .07, 0), (0, .22, 0), (0, .36, 0)], .11, K.pbr("gnb", H_.TURQ, .35, coat=.8), GN, [.6, 1., 1.6])
    SM = [(K.prim("uv_sphere", "sm", K.pbr("smk", (.62, .56, .46), 1., alpha=.24), None, segments=18, ring_count=12), i / 7) for i in range(7)]
    SP = drops(30, 6, .035)
    d = T.we(3) - T.w(3) + .3
    CP = bpy.data.objects["cap"]

    def anim(t, lt, u):
        BR.E.location = (lerp(4.5, 2.2, u), lerp(20, 8.5, u), 0)
        BR.move(t)
        a = lerp(-2.4, 2.4, ease(seg(lt, .1, d * .45))) + 22 * seg(lt, d * .45, d * .8) ** 2
        v = max(0, lt - d * .80)
        ND.rotation_euler.y = a
        ND.location = (.9 * v, -.095 - .5 * v, 1.9 * v - 4.9 * v * v)
        GN.rotation_euler = (.03 * math.sin(lt * 50) * u, .04 * math.sin(lt * 43) * u, -.25)
        for o, q in SM:
            f = (lt * .9 + q) % 1
            o.location, o.scale = (.62 + .2 * f, -.12, 1.30 + .5 * f), ((.03 + .08 * f) * seg(lt, d * .5, d * .7) + .0005,) * 3
        s = T.amp(t, "B")
        w = math.sin(lt * 13)
        place(b, -.35, .10, .02 * abs(w), .45)
        b.rotation_euler.y = -.07 * u
        C.act(t, s, look=(.6, lerp(.1, -.3, u)), wide=.7 + .3 * u, brow=-.6, yaw=.15, nod=.05, arms=(2.2 + .3 * w, 1.6), blink=lt - .8)
        CP.rotation_euler = (0, -.12 * u, 14 * lt * u)
        for o, q, x, y, r in SP:
            f = (lt * 1.7 + q) % 1
            o.location, o.scale = (lerp(2.6, -2.2, f), 1.0 + y, 1.2 + x + .4 * math.sin(f * 3)), (r * 1.8 * u, r * u, r * u)
        cam((lerp(-1.7, .4, ease(u)), lerp(-3.0, -3.4, u), lerp(.85, 1.35, u)), (lerp(.0, .22, u), 0, lerp(1.12, 1.25, u)), 24, roll=lerp(-.08, .07, u) + .008 * u * math.sin(lt * 47))
        return {}
    return anim


def s_car(S, T):
    """A hundred and fifteen an hour. A road beside it, a small red car of our days at full speed, luggage on the roof; the driver looks left, and the wave overtakes him; on his plate stands the number."""
    H_.air("day", tgt=(0, 0, .8), sunx=-12, y=70, z=-6)
    H_.salt(scale=1.5)
    H_.walls(66, 6, 90, 170)
    K.mesh("rd", [(-60, -1.3, .006), (60, -1.3, .006), (60, 1.1, .006), (-60, 1.1, .006)], [(0, 1, 2, 3)], K.pbr("rda", (.045, .042, .038), .85, bump=.5, bscale=30), None, smooth=False)
    LN = [K.prim("cube", "ln", K.pbr("cre", H_.CREAM, .6), None, size=2, loc=(0, -.10, .010), scale=(.42, .045, .003)) for _ in range(14)]
    BR = H_.Breaker((0, 5.2, 0), 2.7, 30, 130, 6)
    BR.E.rotation_euler.z = -.42                                                             # rolls beside the road, towards +x
    CA = K.empty("ca", (0, 0, 0))
    rd = K.pbr("car", (.82, .09, .02), .2, coat=1.)
    n = 40
    pr = [(-1.0, .22), (-1.02, .50), (-.80, .62), (-.52, .66), (-.30, .98), (.30, 1.0), (.55, .68), (.95, .58), (1.02, .40), (1.0, .22)]
    for y0, y1, w0 in ((-.44, .44, 0),):
        v = [(x, y0 + (.05 if z > .7 else 0), z) for x, z in pr] + [(x, y1 - (.05 if z > .7 else 0), z) for x, z in pr]
        m = len(pr)
        o = K.mesh("ca", v, [tuple(range(m))[::-1], tuple(range(m, 2 * m))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)], rd, CA, smooth=False)
        o.modifiers.new("b", "BEVEL").width = .05
        o.modifiers["b"].segments = 4
    gl = K.pbr("cgl", (.10, .30, .30), .05, coat=1., emit=(.2, .5, .46), es=.25)
    K.mesh("ca", [(-.40, -.452, .70), (-.03, -.452, .70), (-.03, -.42, .93), (-.25, -.42, .93)], [(0, 1, 2, 3)], gl, CA, smooth=False)
    K.mesh("ca", [(.04, -.452, .70), (.44, -.452, .70), (.27, -.42, .94), (.04, -.42, .94)], [(0, 1, 2, 3)], gl, CA, smooth=False)
    WH = []
    for x in (-.62, .62):
        for y in (-.44, .44):
            A = K.empty("wh", (x, y, .22), CA)
            K.prim("cylinder", "ca", K.pbr("bst", (.03, .03, .03), .8), A, rot=(PI / 2, 0, 0), radius=.22, depth=.14, vertices=40, bevel=.03)
            for k in range(5):
                a = k * 2 * PI / 5
                K.tube("ca", [(0, -.075, 0), (.07 * math.cos(a), -.078, .07 * math.sin(a)), (.13 * math.cos(a), -.075, .13 * math.sin(a))], .020, K.pbr("cre", H_.CREAM, .6), A)
            WH.append(A)
    K.prim("uv_sphere", "ca", K.pbr("hdl", (1, .92, .7), .1, emit=(1, .85, .5), es=4.), CA, loc=(1.0, -.30, .46), scale=(.05, .09, .09), segments=20, ring_count=14)
    H_.suitcase((-.12, 0, 1.03), .8, (.62, .34, .10), CA, .1)
    H_.suitcase((.10, .02, 1.33), .6, (.02, .28, .27), CA, -.2)
    PL = K.empty("pl", (0, -.462, .50), CA)
    K.prim("cube", "pl", K.pbr("cre", H_.CREAM, .6), PL, scale=(.27, .008, .115), size=2, bevel=.01)
    V.digits("١١٥", K.pbr("dgr", (.02, .16, .15), .5), .40, .008, .002, PL, (0, -.012, -.075))
    F = TB.Farmer((.18, -.60, .55), .2, (.95, .60, .05), .52, False)
    b = None
    SP = drops(46, 8, .04)
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        sp = 9.0
        for i, o in enumerate(LN):
            o.location.x = ((i * 1.9 - lt * sp) % 26.6) - 13.3
        for A in WH:
            A.rotation_euler.y = lt * sp / .22
        CA.location = (lerp(.9, -.35, ease(u)), 0, .015 * abs(math.sin(lt * 31)))
        CA.rotation_euler.y = .012 * math.sin(lt * 17)
        BR.E.location = (lerp(-9.5, 2.4, u), lerp(6.6, 4.6, u), 0)
        BR.move(t * 1.6, 1.)
        x = CA.location.x
        F.E.location = (x + .20, -.30, .66)
        F.E.scale = (.62,) * 3
        F.pose(t, look=(-.8 * seg(lt, d * .35, d * .45), .6), wide=1. * seg(lt, d * .45, d * .55), mouth=.9 * seg(lt, d * .45, d * .55), yaw=lerp(1.2, -.3, seg(lt, d * .35, d * .45)), nod=-.1, blink=lt - .7)
        for o, a, q, y, r in SP:
            f = (lt * 1.6 + a) % 1
            o.location, o.scale = (lerp(3.5, -4.5, f), 1.2 + .8 * y, .3 + .9 * (q + 1) * .7 + .5 * math.sin(PI * f)), (r * 2.2 * u, r * u, r * u)
        cam((lerp(2.4, -.6, ease(u)), lerp(-4.0, -4.5, u), lerp(.55, 1.15, u)), (lerp(.5, .0, u), .4, lerp(.85, 1.15, u)), 22, roll=lerp(.06, -.06, u) + .006 * math.sin(lt * 39))
        return {}
    return anim


def s_wheel(S, T):
    """Faster than my wheel! Straight at us: he pedals for his life, smoke under the tyre, and behind him, over him, as wide as the picture, the wave opens its mouth."""
    H_.air("dusk", tgt=(0, 0, 1.3), sunx=-8, y=70, z=-6)
    H_.salt(scale=1.5)
    BR = H_.Breaker((0, 9, 0), 3.4, 40, 160, 8)
    b = H_.burghi()
    import race as R
    DU = R.Dust(30, (1, .92, .78), 9, .24)
    SP = drops(50, 11, .035)

    def anim(t, lt, u):
        y = lerp(8.5, 3.9, u)
        BR.E.location.y = y
        BR.move(t * 1.4, 1.)
        s = T.amp(t, "B")
        w = math.sin(lt * 24)
        place(b, .28 * math.sin(lt * 5), 0, .10 * abs(math.sin(lt * 13)), .22 * math.sin(lt * 5 + .5))
        b.rotation_euler.x = .20
        C.act(t, s, look=(.5 * math.sin(lt * 5), -.1), wide=1.1, brow=-1., yaw=.9 * math.sin(lt * 3.2) ** 3, nod=.0, arms=(2.1 + .6 * w, 2.1 - .6 * w), blink=lt - 1.2, shake=.6)
        DU.move(t, (.28 * math.sin(lt * 5), .35), (0, 2.2), 1., 1.6)
        for o, a, x, q, r in SP:
            f = (lt * 1.5 + a) % 1
            o.location, o.scale = (2.4 * x, y - 2.6 - 2.4 * f, 2.6 + .7 * f - 2.8 * f * f + .3 * q), (r * u * 1.4,) * 3
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.4, -3.9, u), lerp(.40, .85, u) + .012 * math.sin(lt * 43)), (0, 0, lerp(1.15, 1.55, u)), 21, roll=lerp(-.09, .08, u))
        return {}
    return anim


def ride(BR, x, t, s=.45):
    """A place on the back of the crest at x: (y, z, pitch)."""
    c = BR.crest(x, t)
    return BR.E.location.y + BR.h * (.55 + .35 * c), BR.h * (1.07 + 1.1 * c) + .02


def s_wave(S, T):
    """The wave. On its back, high above the plain: the camel on a deck chair, the crab family in a suitcase, the elephant as calm as a ship with its trunk up, the bathtub with the old fish, who enjoys herself; in front the manager on the reception desk."""
    H_.air("dusk", tgt=(0, 0, 3), sunx=6, y=80, z=-6)
    H_.salt(scale=1.5)
    H_.walls(74, 9, 92, 170)
    BR = H_.Breaker((0, 3, 0), 2.9, 46, 170, 3)
    b = H_.burghi()
    EL = H_.Elephant((0, 0, 0), .3, .95)
    CM = H_.Camel((0, 0, 0), .35, .85)
    B, WT = bath(None, (0, 0, 0), .60)
    F = H_.Fish((0, 0, 0), 0, .82, cart=False, case=False)
    F.W.hide_render = True
    CR = H_.crabs(2, (0, 0, 0), 1.2, towels=False)
    CS = H_.suitcase((0, 0, 0), 1.7, (.80, .30, .04))
    G = H_.Goat((0, 0, 0), .2, .95)
    SP = drops(60, 13, .045)
    d = 3.2

    def anim(t, lt, u):
        BR.move(t * 1.3)
        y = lambda x: ride(BR, x, t * 1.3)
        rk = lambda p: .10 * math.sin(lt * 3 + p)
        a, h = y(0)
        place(b, 0, a - .25, h + .30, .15 * math.sin(lt * 3))
        w = math.sin(lt * 11)
        C.act(t, .8 * abs(math.sin(lt * 9)), look=(.3 * w, 0), wide=1., brow=.8, arms=(2.6 + .2 * w, 2.6 - .2 * w), nod=-.05, blink=lt - 1.1)
        a, h = y(-2.4)
        EL.E.location, EL.E.rotation_euler = (-2.4, a + .3, h - .75), (rk(1), rk(2), .25)
        EL.pose(t, look=(.2, .1), wide=.4, flap=.9, blink=lt - .9, trunk=((0, -.36, -.08), (0, -1.0, -.1), (0, -1.0, .5), (.1 * w, -1.0, 1.0)))
        a, h = y(2.2)
        CM.E.location, CM.E.rotation_euler = (2.2, a, h - .45), (rk(3), rk(4), -.35)
        CM.pose(t, look=(-.2, .1), mouth=1., nod=.05 * w)
        a, h = y(1.1)
        B.location, B.rotation_euler = (1.1, a - .4, h - .10), (rk(5), rk(6), -.2)
        F.R.location = (1.1, a - .42, h + .28)
        F.pose(t, look=(0, .3), wide=.4, yaw=.2 * w, blink=lt - .7)
        a, h = y(-1.05)
        CS.location, CS.rotation_euler = (-1.05, a - .45, h), (rk(7) - 1.3, rk(8), .1)
        for i, (E, mv, q) in enumerate(CR):
            mv(lt * 2 + i, 1.)
            E.location = (-1.2 + .35 * i, a - .50, h + .16 + .04 * abs(math.sin(lt * 9 + i)))
        a, h = y(3.4)
        G.E.location = (3.3, a - .1, h + .15 * abs(math.sin(lt * 6)) - .05)
        G.pose(t, wide=.8, look=(-.3, 0), blink=lt - 1.4)
        for o, p, x, q, r in SP:
            f = (lt * 1.3 + p) % 1
            o.location, o.scale = (4.2 * x, 1.6 - 1.6 * f, 3.0 + 1.0 * f - 2.6 * f * f + .3 * q), (r,) * 3
        cam((lerp(-4.0, 2.4, ease(u)), lerp(-6.4, -5.6, u), lerp(1.4, 4.2, ease(u))), (lerp(-.7, .4, u), 3, lerp(3.2, 3.5, u)), 21, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_balcony(S, T):
    """This is not a sea view, this is the sea! The hotel in the middle of the flood, water up to the balcony; a wave slaps through the window behind him and takes the flower pots; he holds the old brochure into the camera and then the sea."""
    H_.air("day", tgt=(0, 0, 1.4), sunx=-12, y=70, z=-6)
    WS = N.Sea((.01, .30, .33), 26, -9, 60, 180, 150, 1.)
    HT = H_.Hotel((1.7, 4.8, -2.3), 1.0, -.2)
    BC = K.empty("bc", (0, .2, .20))
    K.prim("cube", "bc", K.pbr("cre", H_.CREAM, .6), BC, loc=(0, 0, 0), scale=(1.6, .75, .06), size=2, bevel=.02)
    for i in range(15):
        V.lathe("bc", [(.035, 0), (.05, .06), (.025, .20), (.05, .34), (.035, .42)], K.pbr("cre", H_.CREAM, .6), BC, n=20).location = (-1.5 + .214 * i, -.68, .06)
    K.prim("cube", "bc", H_.GOLD(), BC, loc=(0, -.68, .50), scale=(1.6, .06, .03), size=2, bevel=.01)
    PT = [TB_pot(x) for x in (-1.2, 1.2)]
    b = H_.burghi()
    SP = drops(70, 15, .05)
    FF = [H_.A.fish(None, c, c2, 1.3, i) for i, (c, c2) in enumerate((((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24))))]
    d = T.we(6) - T.w(6) + .3
    h0 = d * .50

    def anim(t, lt, u):
        WS.move(t * 1.3)
        sw = .12 * math.sin(lt * 2.4)
        BC.location.z = .20 + sw * .3
        BC.rotation_euler = (.02 * math.sin(lt * 2), .035 * math.sin(lt * 1.7), 0)
        s = T.amp(t, "B")
        v = max(0, lt - h0)
        w = math.sin(lt * 9)
        place(b, .0, .15, .26 + sw * .3 + .04 * abs(w), .10 * math.sin(lt * 3))
        C.act(t, s, look=(.4 * math.sin(lt * 3), .1), wide=1., brow=-.8, yaw=.25 * math.sin(lt * 2.6), arms=(1.9 + .5 * w, 1.9 - .5 * w), nod=-.04, blink=lt - 1.3, shake=.3)
        for i, P in enumerate(PT):
            f = max(0, v - .15 * i)
            P.location = ((-1.2, 1.2)[i] + (-.5, .5)[i] * f, -.45 - .7 * f, .72 + sw * .3 + 1.6 * f - 4.9 * f * f)
            P.rotation_euler = (3 * f, 2 * f, 0)
        for o, a, x, q, r in SP:
            f = v * 1.0 - .25 * a
            ok = 0 < f < 1.1
            o.location = (1.7 * x + .4 * x * f, 1.0 - 2.4 * f, .4 + (2.4 + q) * f - 4.0 * f * f + .3) if ok else (0, 0, -30)
            o.scale = (r * 1.3,) * 3
        for i, (E, mv) in enumerate(FF):
            mv(lt)
            f = seg(lt, h0 + .1 + .25 * i, h0 + 1.0 + .25 * i)
            E.location = (lerp((1.9, -1.9)[i], (-1.7, 1.6)[i], f), -.35 - .2 * i, .3 + 5.6 * f * (1 - f)) if 0 < f < 1 else (0, 0, -30)
            E.rotation_euler = (0, (1 if i else -1) * lerp(-.9, .9, f), PI if i else 0)
        cam((lerp(-2.0, .4, ease(u)), lerp(-4.0, -4.6, u), lerp(1.0, 1.6, u) + sw * .4), (lerp(-.05, .15, u), .3, lerp(1.35, 1.40, u)), 22, roll=lerp(-.09, .07, u))
        return {}
    return anim


def TB_pot(x):
    E = K.empty("pt", (x, -.45, .72))
    V.lathe("pt", [(0, 0), (.09, 0), (.13, .17), (.145, .17), (.145, .21), (.12, .21), (0, .19)], K.pbr("ptc", (.70, .24, .06), .8), E, n=30)
    for k in range(7):
        a = k * 2 * PI / 7
        K.tube("pt", [(0, 0, .18), (.05 * math.cos(a), .05 * math.sin(a), .32), (.11 * math.cos(a), .11 * math.sin(a), .40)], .008, K.pbr("grs2", (.16, .36, .05), .9), E)
        K.prim("ico_sphere", "pt", K.pbr("flw1", (.95, .26, .02), .6, sss=.2), E, loc=(.11 * math.cos(a), .11 * math.sin(a), .42), scale=(.045, .045, .035), subdivisions=3)
    return E


def s_bellrope(S, T):
    """Hold on to the bell! The hotel's big brass bell swims like a buoy; Ziad has one arm round it and holds with the other the robot's hand, who flies behind it in the wind like a flag."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=10, y=70, z=-6)
    WS = N.Sea((.01, .26, .28), 24, -8, 60, 180, 150, 1.5)
    BY = K.empty("by", (0, 0, 0))
    g = K.pbr("brs", (.95, .56, .14), .24, .85, bump=.1, bscale=30)
    K.prim("torus", "by", K.pbr("prt", H_.RED, .55), BY, loc=(0, 0, .10), major_radius=.80, minor_radius=.20, major_segments=80, minor_segments=24)
    for k in range(4):
        a = k * PI / 2 + .6
        K.prim("torus", "by", K.pbr("cre", H_.CREAM, .6), BY, loc=(.80 * math.cos(a), .80 * math.sin(a), .10), rot=(0, PI / 2, a + PI / 2), scale=(1, 1, 3.2), major_radius=.175, minor_radius=.035, major_segments=40)
        K.tube("by", [(.72 * math.cos(a), .72 * math.sin(a), .2), (.45 * math.cos(a), .45 * math.sin(a), 1.2), (.16 * math.cos(a), .16 * math.sin(a), 2.25)], .035, WOOD(), BY)
    BL = K.empty("bl", (0, 0, 2.12), BY)
    V.lathe("by", [(0, .0), (.10, -.01), (.20, -.10), (.25, -.36), (.34, -.62), (.44, -.72), (.43, -.75), (.32, -.66), (0, -.60)], g, BL, n=70)
    CL = K.empty("cl", (0, 0, -.30), BL)
    K.tube("by", [(0, 0, 0), (0, 0, -.3), (0, 0, -.48)], .02, g, CL)
    K.prim("uv_sphere", "by", g, CL, loc=(0, 0, -.52), radius=.085, segments=24, ring_count=16)
    z = H_.ziad((-.38, -.42, .20), .2)
    b = H_.burghi()
    SP = drops(90, 17, .022)
    HD = bpy.data.objects["b_hand.-1"]

    def anim(t, lt, u):
        WS.move(t * 1.3)
        sw = 1.5 * N.swell(0, 0, t * 1.3)
        BY.location.z = sw
        ry = .16 * math.sin(lt * 2.3)
        BY.rotation_euler = (.08 * math.sin(lt * 1.9), ry, 0)
        BL.rotation_euler.y = .55 * math.sin(lt * 5)
        CL.rotation_euler.y = -.7 * math.sin(lt * 5)
        z.location, z.rotation_euler = (-.42 + 1.0 * ry, -.50, sw + .16), (.05, ry, .15)
        hands(z, HANG, ((.56, -.12, 1.42, .1, .2), (-.24, .12, 1.56, .1, .1)), 1)
        K.face(z, brows=.8, lids=-.1, jaw=T.amp(t, "Z"), yaw=.45, pitch=-.02, blink=lt - .8)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.62, -.16, 1.44))
        fl = .10 * math.sin(lt * 14)
        C.act(t, 0, look=(-.3, .3), wide=1.1, brow=-1., yaw=.35, tilt=-1.0, nod=.0, arms=(1.55, 1.7 + .5 * math.sin(lt * 17)), blink=lt - 1.4)
        b.rotation_euler = (0, 1.18 + fl, .10)
        b.location = (0, 0, 0)
        bpy.context.view_layer.update()
        q = HD.matrix_world.translation
        b.location = (h.x - q.x + .04, h.y - q.y, h.z - q.z)
        for o, a, x, y, r in SP:
            f = (lt * 1.8 + a) % 1
            o.location, o.scale = (lerp(-3.4, 3.6, f), .9 * y - .2, .5 + 1.1 * (x + 1) + .4 * math.sin(PI * f)), (r * 1.3, r * .7, r * .7)
        cam((lerp(-1.6, .7, ease(u)), lerp(-4.2, -5.0, u), lerp(.9, 1.5, u) + .3 * sw), (lerp(.1, .35, u), 0, lerp(1.35, 1.40, u) + .5 * sw), 22, roll=lerp(-.10, .09, u))
        return {}
    return anim


def s_tray(S, T):
    """The room service has arrived! On the wave! He surfs down the green face on a silver tray, one arm behind, on the other hand the plate with the silver bell, and does not spill a drop; the wave closes over him like a tunnel."""
    H_.air("day", tgt=(0, 0, 1.4), sunx=-9, y=80, z=-6)
    BR = H_.Breaker((0, 1.6, 0), 3.3, 40, 170, 5, curl=1.25)
    WS = N.Sea((.01, .30, .33), 26, -12, 3, 170, 60, .35)
    WS.o.location.z = -.12
    b = H_.burghi()
    TR = K.empty("tr", (0, 0, 0))
    sv = K.pbr("dms", (.78, .74, .62), .18, .95)
    V.lathe("tr", [(0, 0), (.60, .0), (.70, .05), (.72, .05), (.61, -.025), (0, -.025)], sv, TR, n=80, sy=.62)
    PL = K.empty("pl", (0, 0, 0))
    V.lathe("pl", [(0, 0), (.24, .01), (.30, .035), (.30, .02), (.22, -.015), (0, -.015)], sv, PL, n=60)
    V.lathe("pl", [(.215, .015), (.21, .05), (.18, .15), (.10, .22), (.0, .235)], sv, PL, n=60)
    K.prim("uv_sphere", "pl", H_.GOLD(), PL, loc=(0, 0, .26), radius=.028, segments=20, ring_count=12)
    WK = [(K.prim("ico_sphere", "wk", FOA(), None, subdivisions=2), i / 26, random.Random(i).uniform(-1, 1)) for i in range(26)]
    SP = drops(40, 19, .035)

    def anim(t, lt, u):
        BR.move(t * 1.2)
        WS.move(t)
        x = lerp(-1.7, 1.1, u) + .15 * math.sin(lt * 3)
        z_ = .62 + .22 * math.sin(lt * 2.6)
        y = 1.6 + 3.3 * (-.16 - .10 * (1 - z_ / 1.2)) - .55
        ln = .16 * math.sin(lt * 2.6 + 1)
        TR.location, TR.rotation_euler = (x, y, z_), (.30, .18 + ln * .5, .25)
        s = T.amp(t, "B")
        place(b, x - .02, y, z_ + .02, .55)
        b.rotation_euler = (.10, .16 + ln, .55)
        C.act(t, s, look=(.3, .0), wide=.3, brow=1., yaw=-.35, tilt=-.10 - ln * .6, nod=-.05, arms=(1.1 + .3 * math.sin(lt * 5), 2.35), blink=lt - 1.)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        PL.location, PL.rotation_euler = (p.x, p.y, p.z + .06), (.04 * math.sin(lt * 4), .05 * math.sin(lt * 5), lt)
        for o, a, q in WK:
            f = (lt * 1.3 + a) % 1
            o.location, r = (x - .55 - 2.6 * f, y + .1 + .3 * q * f, z_ - .02 + .25 * math.sin(PI * f) - .3 * f), .05 + .13 * f
            o.scale = (r * 1.3, r, r * .6)
        for o, a, q, w, r in SP:
            f = (lt * 1.4 + a) % 1
            o.location, o.scale = (x + 1.6 * q, y - .3 - .7 * f, 3.0 - 2.9 * f * f + .2 * w), (r,) * 3
        cam((x + lerp(1.5, -.9, ease(u)), lerp(-4.4, -4.0, u), lerp(.7, 1.3, u)), (x * .8, 0, lerp(1.45, 1.50, u)), 22, roll=lerp(.12, -.09, u))
        return {}
    return anim


def s_fill(S, T):
    """And the sea filled up again. From high above: the white basin between its mountains; from the left, out of a small gap, the blue runs in, first a thread, then a lake, then from edge to edge; the high rocks are islands once more; shoals of fish turn in it like birds."""
    H_.air("day", tgt=(0, 2, 0), sunx=14, y=60, z=-12)
    n = 240
    def h(x, y):
        a = (x / 7.4) ** 2 + ((y - 1.5) / 3.3) ** 2 + .30 * K.fbm(x * .35, y * .35, 1, 5)
        z = 1.1 * seg(a, .92, 1.5) + .55 * K.fbm(x * .5, y * .5, 4, 6) * seg(a, .85, 1.4) - 1.5 * (1 - seg(a, .35, 1.0)) + .16 * K.fbm(x * .9, y * .9, 7, 5)
        for ix, iy, r, q in ((-1.7, 2.0, .55, 2.3), (.9, .6, .75, 2.2), (3.4, 2.6, .5, 2.25), (1.2, 3.3, .35, 2.1), (-3.6, 1.2, .3, 2.05)):
            z += q * math.exp(-((x - ix) ** 2 + (y - iy) ** 2) / (r * r * .6))
        z -= 2.4 * math.exp(-((y - 1.6) / .22) ** 2) * seg(-x, 5.6, 7.0) * seg(z, -.4, .4)        # the strait
        return z
    G = K.terrain("gd", TB.painted("gdq", .95, .8, 4.), (30, 17), n, h)
    G.location.y = 2
    for v in G.data.vertices:
        v.co.z = h(v.co.x, v.co.y + 2)
    TB.paint(G, lambda c, nn: TB.mix(H_.SALT, (.86, .62, .34), seg(c.z, -.95, -.35)) if c.z < -.1 else TB.mix((.80, .52, .24), (.20, .38, .07), seg(c.z, .05, .35) * (1 - seg(c.z, 1.0, 1.5))))
    m1, m2 = 200, 110
    X, Y = np.meshgrid(np.linspace(-15, 9.2, m1), np.linspace(-3.6, 7.2, m2))
    WT = K.mesh("wt", np.stack([X, Y, 0 * X - 9], -1).reshape(-1, 3).tolist(), [(j * m1 + i, j * m1 + i + 1, (j + 1) * m1 + i + 1, (j + 1) * m1 + i) for j in range(m2 - 1) for i in range(m1 - 1)], K.pbr("sbm", (.01, .34, .38), .08, coat=1., emit=(0, .22, .24), es=.4), None)
    FO = [(K.prim("ico_sphere", "fo", FOA(), None, subdivisions=2), random.Random(i).random(), random.Random(i + 60).uniform(-1, 1)) for i in range(60)]
    FS = [[H_.A.fish(None, (1, .42, .03), (.95, .90, .75), .55, i + 9 * k) for i in range(8)] for k in range(2)]
    z = H_.ziad((3.4, 2.6, 1.02), -.2)
    z.scale = tuple(.32 * s for s in z.scale)
    b = H_.burghi()
    b.scale = (.32,) * 3
    d = T.we(9) - T.w(9) + .4

    def anim(t, lt, u):
        k = seg(lt, .1, d * .72)
        fr = lerp(-7.2, 10.5, ease(k))                                                      # the front runs to the right
        lv = lerp(-1.55, .02, ease(seg(lt, .3, d * .80)))
        up = np.clip((fr - X) / 2.6, 0, 1)
        Z = np.where(X < -6.6, 0.0, -2.2 + (lv + 2.2) * up ** .5) + .012 * np.sin(X * 6 + t * 5) + .012 * np.sin(Y * 7 - t * 4)
        WT.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).astype(np.float32).ravel())
        WT.data.update()
        for o, a, q in FO:
            f = (lt * .9 + a) % 1
            if a < .5:
                x, y, r = fr - 1.3 + .4 * q * f, 1.6 + 2.6 * q * min(1, k * 3), .05 + .08 * f
                on = k < .8
            else:
                x, y, r = -6.6 + 1.6 * f, 1.6 + .14 * q * (1 + 2 * f), .06 + .07 * f
                on = lv < -.1
            o.location = (x, y, max(h(x, y), (lv if x < fr else -2.2)) + .02)
            o.scale = ((r * 1.5, r, r * .6) if on else (.0005,) * 3)
        for q, L in enumerate(FS):
            for i, (E, mv) in enumerate(L):
                mv(lt)
                a = lt * 1.3 + i * .22 + q * 2
                s = seg(lt, d * .70 + .1 * q, d * .82 + .1 * q)
                cx, cy = ((-3.0, .0), (4.6, .8))[q]
                E.location = (cx + (.7 + .12 * (i % 3)) * math.cos(a), cy + (.45 + .08 * (i % 3)) * math.sin(a), .10 + .30 * abs(math.sin(a * 2.5 + i * .3)) * s)
                E.scale = (.55 * s + .0005,) * 3
                E.rotation_euler.z = a - PI / 2
        hands(z, HANG, ((.52, -.10, 1.34, .5, .6), (-.52, -.10, 1.34, .5, .6)), ease(seg(lt, .4, .9)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), pitch=-.15, blink=lt - 1.)
        S3.wear(z)
        place(b, .9, .55, .98 + .06 * abs(math.sin(lt * 6)), .2)
        C.act(t, 0, look=(0, .3), wide=.5, brow=.9, arms=(2.5, 2.5), blink=lt - 1.6)
        kk = ease(u)
        cam((lerp(-6.4, 1.6, kk), lerp(-7.6, -9.6, kk), lerp(3.6, 7.2, kk)), (lerp(-3.6, .6, kk), 1.4, lerp(-.2, -.3, kk)), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim
