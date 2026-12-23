"""FILM 17, scene 10: seventeen neighbours.

Lines: 0 B Ziad... there are people here! | 1 Z they are not people; they are living things that the eye does not see | 2 B and how many kinds did they find? | 3 Z seventeen kinds at least; all of them alive! | 4 B alive?! without a sun, and without air? | 5 Z their ancestors lived in the sea; then the door was shut on them |
6 B imagine! with the same neighbours... a million years! | 7 Z a scientist said: as if we had found a forest that nobody has seen for a million and a half years | 8 B neighbours! do you know who won the cup? | 9 Z they do not know that man exists | 10 B that is the best news they ever heard!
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
SOURCES = [(3, 3, "BBC Wildlife 2026"), (5, 5, "Harvard 2009"), (7, 7, "Harvard 2009")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_street)), dict(t0=w(1) - .3, f=live(s_drop)), dict(t0=w(2) - .3, f=live(s_bells)), dict(t0=w(3) - .3, f=live(s_seventeen)), dict(t0=w(4) - .3, f=live(s_check)), dict(t0=w(5) - .3, f=live(s_beach)), dict(t0=w(6) - .3, f=live(s_balcony)),
            dict(t0=w(7) - .3, f=live(s_forest)), dict(t0=w(8) - .3, f=live(s_cup)), dict(t0=w(9) - .3, f=live(s_portrait)), dict(t0=w(10) - .3, f=live(s_party))]


def warm(y=1., k=1.):
    """Lamps for the actors in the street."""
    K.light("AREA", (-2.2, y - 2.6, 2.6), 130 * k, (1, .72, .36), 1.3, (0, y, 1.)).visible_glossy = False
    K.light("AREA", (2.4, y - 2.2, 2.0), 62 * k, (.42, 1, .68), 1.4, (0, y, 1.)).visible_glossy = False


def s_street(S, T):
    """There are people here! We glide low along a street of flat stones: round houses with warm port holes, bubbles from the chimneys; a door opens, two big eyes look out; Burghi and Ziad, tall as towers, come on tip toe between the roofs."""
    vl = M.Village()
    b = M.burghi()
    z = M.ziad((0, 0, 0), 0)
    NB = [M.Neighbour(i, p, r, 1.) for i, p, r in ((0, (-.95, 1.0, 0), .7), (3, (1.0, 1.6, 0), -.7), (2, (1.35, -.2, 0), -.9), (4, (-1.25, 2.6, 0), .6))]
    warm(3.)

    def anim(t, lt, u):
        vl.tick(lt)
        y = lerp(5.8, 4.4, u)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -.28, y - .3, .05, look=(.8 * math.sin(lt * 2.1), -.1), wide=1.1, brow=-.5, tilt=.07 * s, arms=(1.5, 1.3), blink=lt - 1.2)
        z.location = (.45, y + .1, .03 * abs(s))
        zi(T, t, z, (.24, -.30, 1.10, -1.1, .4), (-.24, -.24, 1.05, -1.1, .4), 1., brows=.8, yaw=.4 * math.sin(lt * 1.3), pitch=.12, blink=lt - 1.9)
        for n in NB:
            n.act(t, (0, .7), .5 * (u > .4), .06 * abs(math.sin(lt * 6 + n.i)) * (u > .4))
        cam((lerp(.35, -.25, u), lerp(-2.6, -1.3, ease(u)), lerp(.35, .85, ease(u))), (lerp(-.1, .1, u), 4, lerp(.75, 1.05, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_drop(S, T):
    """They are not people; they are living things that the eye does not see. Ziad's huge face behind one drop of water that hangs from his finger; in the drop, upright and tiny, stands the whole street with its lit windows and three waving neighbours."""
    K.world((.03, .035, .02), 1)
    H_.gradient((0, 7, -6), (24, 12), [(0, (.05, .10, .05)), (.5, (.16, .32, .13)), (1, (.03, .08, .04))], .9)
    z = M.ziad((-.46, 1.45, -1.42), .22)
    DR = K.empty("dr", (0, 0, 0))
    V.lathe("dr", [(0, -.23), (.12, -.20), (.21, -.09), (.225, .03), (.16, .17), (.07, .29), (.025, .36), (0, .37)], K.pbr("dgl", (.75, 1, .82), .01, coat=1., alpha=.17), DR, n=90)
    VI = K.empty("vi", (0, 0, -.11), DR)
    VI.scale = (.10,) * 3
    K.prim("uv_sphere", "vf", R.mat("vfl", (.05, .15, .09), .9), VI, scale=(1.6, 1.4, .16), segments=40, ring_count=16)
    wn = K.pbr("wn", (.45, .20, .03), .5, emit=(1, .43, .06), es=2.4)
    for i in range(7):
        x, y = -1.15 + .38 * i, .55 + .25 * math.cos(i * 2.2)
        h = 1. + .4 * math.sin(i * 1.9)
        V.lathe("vh", [(.26, 0), (.28, .4 * h), (.24, .7 * h), (.05, 1.15 * h), (0, 1.18 * h)], R.mat("vh%d" % (i % 3), ((.10, .28, .19), (.32, .16, .05), (.16, .24, .10))[i % 3], .6), VI, n=26).location = (x, y, .1)
        K.prim("cylinder", "vw", wn, VI, loc=(x, y - .27, .1 + .42 * h), rot=(PI / 2, 0, 0), radius=.075, depth=.06, vertices=26)
    NB = [M.Neighbour(i, (x, -.35 - .1 * (i % 2), .12), 0, 1.) for i, x in ((0, -.7), (3, 0), (4, .7))]
    for n in NB:
        n.E.parent = VI
    K.light("AREA", (-2.2, -1.6, 1.8), 210, (1, .78, .44), 1.2, (-.2, .7, 0)).visible_glossy = False
    K.light("AREA", (2.4, -1.0, 1.0), 110, (.45, 1, .68), 1.2, (0, .7, 0)).visible_glossy = False
    K.light("AREA", (.4, 2.6, 2.0), 80, (1, .70, .34), 1., (-.2, .9, 0))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.42, -.84, 1.80, -1.7, .2), None, 1., brows=.6, yaw=.18, pitch=.02, blink=lt - 2.0)
        bpy.context.view_layer.update()
        DR.location = (.10 + .008 * s, .12, -.03)
        DR.scale = (1 + .025 * s, 1 + .025 * s, 1 - .03 * s)
        for i, n in enumerate(NB):
            n.act(t, (0, .1), .7, .10 * abs(math.sin(lt * 5 + i)))
        k = ease(seg(u, .25, .95))
        cam((lerp(.55, .10, k), lerp(-1.55, -.62, k), lerp(.10, -.02, k)), (lerp(-.10, .10, k), .2, lerp(.05, -.055, k)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bells(S, T):
    """And how many kinds did they find? Burghi stands at a door with a row of brass bells as long as his arm; he presses all at once; heads come out of every window of the round tower."""
    vl = M.Village(10, 2.6, 4.)
    b = M.burghi()
    TW = K.empty("tw", (.95, 1.9, 0))
    V.lathe("tw", [(.98, -.05), (1.0, 1.2), (.96, 2.6), (1.10, 2.65), (.5, 3.4), (0, 3.7)], R.mat("twm", (.30, .16, .055), .6, bump=.6, bscale=6), TW, n=60)
    NB = []
    for i, (a, zz) in enumerate(((-.75, .95), (0.05, 1.10), (.72, .85), (-.42, 1.72), (.40, 1.80))):
        x, y = 1.0 * math.sin(a), -1.0 * math.cos(a)
        K.prim("cylinder", "tw", vl.W, TW, loc=(x * .98, y * .98, zz), rot=(PI / 2, 0, a), radius=.235, depth=.06, vertices=40)
        K.prim("torus", "tw", M.BRASS(), TW, loc=(x * 1.02, y * 1.02, zz), rot=(PI / 2, 0, a), major_radius=.24, minor_radius=.032, major_segments=40)
        n = M.Neighbour(i * 3 + 1, (0, 0, 0), a, .72)
        n.E.parent = TW
        NB.append((n, x, y, zz))
    BP = K.empty("bp", (-.42, 1.05, .98))
    BP.rotation_euler.z = -.55
    K.prim("cube", "bp", M.WOOD(), BP, scale=(.13, .03, .50), size=2, bevel=.02)
    BT = [K.prim("cylinder", "bp", M.BRASS(), BP, loc=(-.055 + .11 * (i % 2), -.045, .42 - .105 * (i // 2)), rot=(PI / 2, 0, 0), radius=.032, depth=.04, vertices=26, bevel=.006) for i in range(17)]
    warm(1.2)

    def anim(t, lt, u):
        vl.tick(lt)
        k = ease(seg(u, .18, .3))
        j = int(lt * 14) % 9
        bu(T, t, lt, b, -.95, .62, 1.0, look=(.8, lerp(.1, .5, seg(u, .4, .6))), wide=.7, brow=.4, tilt=.06 * math.sin(lt * 5), arms=(1.72 + .22 * math.sin(lt * 11), 1.2), blink=lt - 1.1)
        for i, o in enumerate(BT):
            o.location.y = -.045 + .018 * (i // 2 == j) * (u > .1)
        for i, (n, x, y, zz) in enumerate(NB):
            g = ease(seg(u, .34 + .07 * i, .42 + .07 * i))
            q = lerp(.55, 1.22, g)
            n.E.location = (x * q, y * q, zz - .33)
            n.act(t, (-.8, -.6), .9, 0)
        cam((lerp(-1.7, .3, ease(u)), lerp(-2.3, -2.0, u), lerp(.9, 1.55, u)), (lerp(-.35, .25, ease(u)), 1.2, 1.18), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_seventeen(S, T):
    """Seventeen kinds at least, all of them alive! The neighbours for the group photo on the steps of the town hall: seventeen different ones, a wave runs through the rows; each lifts a lantern as the camera passes."""
    vl = M.Village(8, 4.2, 6.)
    for r in range(3):
        V.lathe("sp", [(2.9 - .62 * r, 0), (2.9 - .62 * r, .30 * (r + 1)), (0, .30 * (r + 1))], R.mat("stp", (.17, .20, .12), .7, bump=.5, bscale=8), None, n=90).location = (0, 3.6, -.02)
    NB = []
    i = 0
    for r, n in enumerate((7, 6, 4)):
        for j in range(n):
            a = lerp(-1.02, 1.02, j / (n - 1)) * (1 - .06 * r)
            R_ = 2.62 - .62 * r
            nb = M.Neighbour(i, (R_ * math.sin(a), 3.6 - R_ * math.cos(a), .30 * (r + 1) - .02), a * .8, 1. + .12 * math.sin(i * 2.7))
            l = K.prim("uv_sphere", "la", M.AMBER(5.), nb.E, loc=(.30, -.10, .30), radius=.045, segments=20, ring_count=12)
            K.tube("la", [(.18, -.04, .30), (.30, -.10, .36)], .012, M.BRASS(), nb.E)
            NB.append((nb, l, i))
            i += 1
    warm(1.6, 1.5)
    K.light("AREA", (0, 5.5, 4), 160, (1, .70, .34), 2, (0, 2.5, .6)).visible_glossy = False

    def anim(t, lt, u):
        vl.tick(lt)
        for nb, l, i in NB:
            x = nb.E.location.x
            w = max(0, math.sin(lt * 3.6 - x * 1.5))
            nb.act(t, (-.3 * x / 2 + .3 * math.sin(lt), .1), w, .20 * w ** 2)
            l.location.z = .30 + .22 * w
        k = ease(u)
        cam((lerp(-1.9, 1.3, k), lerp(-1.6, -2.3, u), lerp(.55, 1.7, k)), (lerp(-.55, .1, k), 2.0, lerp(.75, .72, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_check(S, T):
    """Alive?! Without a sun, and without air? Burghi puts his stethoscope to a round neighbour: it giggles and lays its own ear on his belly; his cap lamp is the only light on the two."""
    vl = M.Village(14, 2.0, 3.)
    b = M.burghi()
    n = M.Neighbour(0, (.62, .55, 0), -.75, 1.9)
    m2 = M.Neighbour(5, (1.55, 1.5, 0), -.6, 1.)
    TB = K.tube("st", [(0, 0, 0)] * 4, .018, M.BLACK())
    DS = K.prim("cylinder", "st", M.STEEL(), None, radius=.055, depth=.03, vertices=36, bevel=.008)
    warm(.6)

    def anim(t, lt, u):
        vl.tick(lt)
        s = math.sin(lt * 9)
        k = ease(seg(u, .55, .75))
        bu(T, t, lt, b, -.42, .40, .75, look=(.7, -.3), wide=.8 + .4 * k, brow=-.6, tilt=.10 * k, nod=.10, arms=(1.62, 1.1), blink=lt - 1.0)
        bpy.context.view_layer.update()
        n.E.location = (lerp(.62, .34, k), .55, 0)
        n.act(t, (-.8, .5 - .6 * k), .5 + .5 * abs(s), .02 * abs(s))
        n.B.rotation_euler.y = .06 * s - .38 * k
        m2.act(t, (-.7, .3), .3, .08 * abs(math.sin(lt * 5)))
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        p = n.E.matrix_world @ Vector((-.10, -.20, .26))
        d = h.lerp(p, .75)
        DS.location, DS.rotation_euler = d, (PI / 2, 0, -.8)
        a = bpy.data.objects["b_body"].matrix_world @ Vector((.12, -.25, .10))
        for q, v in zip(TB.data.splines[0].bezier_points, (a, a.lerp(d, .35) + Vector((0, -.06, -.16)), a.lerp(d, .7) + Vector((0, -.05, -.10)), d)):
            q.co = v
        cam((lerp(1.2, -.35, ease(u)), lerp(-2.2, -1.8, u), lerp(.8, 1.15, u)), (.05, .4, .88), 26, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_beach(S, T):
    """Their ancestors lived in the sea; then the door was shut on them. Sunlit green water with rays: the forefathers swim, play ball, one sleeps on a sponge; from the right a dark lid of ice slides over the surface, the rays go out one after the other; all look up."""
    K.world((.05, .10, .07), 1)
    H_.gradient((0, 14, 0), (46, 22), [(0, (.01, .10, .08)), (.45, (.04, .36, .25)), (.8, (.45, .62, .28)), (1, (.80, .72, .32))], 1.)
    K.terrain("sf", R.mat("bsa", (.46, .34, .13), .95, bump=.6, bscale=18, col2=(.36, .27, .10), cscale=1.5), (22, 18), 100, lambda x, y: .10 * K.fbm(x * .6, y * .6, 3, 4) + .02 * math.sin(x * 7 + y), None).location = (0, 5, -.05)
    for i in range(13):
        q = random.Random(i)
        x, y = q.uniform(-5, 5), q.uniform(3.5, 8)
        c = ((.44, .08, .015), (.55, .30, .03), (.05, .26, .12))[i % 3]
        for j in range(5):
            a = q.uniform(0, 6.3)
            K.tube("co", [(x, y, 0), (x + .12 * math.cos(a), y + .12 * math.sin(a), .4), (x + .35 * math.cos(a), y + .3 * math.sin(a), q.uniform(.6, 1.2))], .07, R.mat("cor%d" % (i % 3), c, .8, bump=.8, bscale=20), None, [1.2, 1, .6])
    RY = []
    rm = K.beam_mat("ry", (.72, 1, .50), .30)
    for i in range(9):
        x = -4 + 1.0 * i
        RY.append((K.prim("cone", "ry", rm, None, loc=(x + .8, 4.2, 2.6), rot=(0, .28, 0), radius1=.62, radius2=.22, depth=6.5, vertices=40), x))
    LD = K.empty("ld", (0, 0, 0))
    K.terrain("ld", M.DEEP(), (13, 16), 120, lambda x, y: -.30 * abs(K.fbm(x * .8, y * .8, 6, 5)) * 2 - .1, LD)
    ex = M.chunk(LD, 1., 4, M.DEEP(), .5, 4)
    ex.location, ex.scale = (-6.4, 0, .1), (.8, 8, .5)
    sn = K.light("AREA", (-2, 0, 7), 1100, (1, .86, .48), 4, (0, 3, 0))
    sn.visible_glossy = False
    K.light("AREA", (3, -3, 2), 90, (.42, 1, .68), 2, (0, 3, .8)).visible_glossy = False
    NB = [(M.Neighbour(i * 5 + 1, (x, y, z_), r, 1.15), z_) for i, (x, y, z_, r) in enumerate(((-1.7, 2.2, 0, .3), (.2, 1.9, 0, -.2), (1.6, 2.5, 0, -.5), (-.7, 3.4, 0, .2), (2.7, 3.6, 0, -.6), (.95, 3.4, .0, 0)))]
    BA = K.prim("uv_sphere", "ba", R.mat("bal", (.62, .10, .015), .3, coat=1.), None, radius=.14, segments=36, ring_count=22)
    BB = W.Dots(140, (.80, 1, .84), .3, "bb")
    A = np.random.default_rng(3).random((140, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .42, .92))
        x0 = lerp(13.5, -1.5, k)
        LD.location = (x0, 4, 3.7)
        for o, x in RY:
            f = 1 - seg(k, .1 + .8 * (4 - x) / 8.5 - .08, .1 + .8 * (4 - x) / 8.5 + .08)
            o.scale = (f + 1e-3, f + 1e-3, 1)
        sn.data.energy = 1100 * (1 - .86 * k)
        up = seg(u, .45, .6)
        for i, (n, z_) in enumerate(NB):
            n.act(t, (.3 * math.sin(lt * 2 + i) * (1 - up) + .4 * up, .9 * up), .4 * (1 - up) + .7 * up, .22 * abs(math.sin(lt * 4 + i * 1.3)) * (1 - up))
        f = (lt * .8) % 1
        a, c = (Vector((-1.6, 2.0, .6)), Vector((.2, 1.75, .6))) if int(lt * .8) % 2 == 0 else (Vector((.2, 1.75, .6)), Vector((-1.6, 2.0, .6)))
        BA.location = a.lerp(c, f) + Vector((0, 0, 1.0 * math.sin(PI * f) * (1 - up))) - Vector((0, 0, .45 * up))
        g = (lt * .25 + A[:, 0]) % 1
        BB.set(np.column_stack([-5 + 10 * A[:, 1] + .1 * np.sin(g * 20), 1.2 + 5 * A[:, 2], 3.6 * g]), .012 + .03 * A[:, 3])
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.6, -2.1, u), lerp(.6, 1.0, u)), (lerp(-.2, .3, u), 3, lerp(1.0, 1.45, ease(u))), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_balcony(S, T):
    """Imagine! With the same neighbours... a million years! Two balconies over the street: the green rod beats a carpet, the dust falls on the red ball one floor below, who bangs with a broom against the floor; both already have beards down to the street."""
    vl = M.Village(12, 2.8, 4.5)
    b = M.burghi()
    H1 = K.empty("h1", (.35, 2.3, 0))
    V.lathe("h1", [(1.05, -.05), (1.1, 1.5), (1.0, 3.2), (1.15, 3.25), (.4, 4.1), (0, 4.3)], R.mat("hsm", (.32, .17, .055), .6, bump=.6, bscale=6), H1, n=60)
    NB = []
    for i, zz in ((1, 1.95), (0, .85)):
        K.prim("cylinder", "bl", vl.W, H1, loc=(0, -.98, zz + .32), rot=(PI / 2, 0, 0), scale=(1, 1.25, 1), radius=.33, depth=.10, vertices=50)
        V.lathe("bl", [(0, 0), (.52, 0), (.52, .06), (0, .06)], M.WOOD(), H1, n=50).location = (0, -1.15, zz - .06)
        for j in range(13):
            a = PI + PI * j / 12
            K.tube("bl", [(.48 * math.cos(a), -1.15 + .48 * math.sin(a), zz), (.48 * math.cos(a), -1.15 + .48 * math.sin(a), zz + .30)], .012, M.BRASS(), H1)
        K.tube("bl", [(.48 * math.cos(PI + PI * j / 12), -1.15 + .48 * math.sin(PI + PI * j / 12), zz + .30) for j in range(13)], .020, M.BRASS(), H1)
        n = M.Neighbour(i, (0, -1.12, zz), 0, 1.15)
        n.E.parent = H1
        g = R.mat("brd", (.46, .46, .36), .95, bump=1., bscale=30)
        BD = [K.tube("bd", [(0, 0, 0)] * 5, .045, g, H1, [1.2, 1.1, 1, .8, .3]) for _ in range(3)]
        NB.append((n, BD, zz))
    CP = K.mesh("cp", [(0, 0, 0)] * 100, [(j * 10 + i, j * 10 + i + 1, (j + 1) * 10 + i + 1, (j + 1) * 10 + i) for j in range(9) for i in range(9)], R.mat("cpt", (.42, .07, .012), .95, bump=.8, bscale=30, col2=(.55, .33, .05), cscale=5), H1)
    CP.modifiers.new("t", "SOLIDIFY").thickness = .02
    BT = K.empty("bt", (0, 0, 0), H1)
    K.tube("bt", [(0, 0, 0), (0, 0, .42)], .014, M.WOOD(), BT)
    K.prim("torus", "bt", M.WOOD(), BT, loc=(0, 0, .52), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.014, major_segments=36)
    BR = K.empty("br", (0, 0, 0), H1)
    K.tube("br", [(0, 0, -.5), (0, 0, .5)], .016, M.WOOD(), BR)
    K.prim("cylinder", "br", M.YEL(), BR, loc=(0, 0, -.58), radius=.09, depth=.18, vertices=26)
    DU = W.Dots(170, (.50, .44, .28), .1, "du")
    A = np.random.default_rng(3).random((170, 4))
    warm(1.1, 1.4)

    def anim(t, lt, u):
        vl.tick(lt)
        s, h = math.sin(lt * 8), max(0, math.sin(lt * 6))
        for (n, BD, zz), lk in zip(NB, ((.3, -.9), (.2, .9))):
            n.act(t, lk, .8 * abs(math.sin(lt * 7 + zz)), .03 * abs(math.sin(lt * 7)))
            L_ = zz - .02
            for i, c in enumerate(BD):
                x = -.09 + .09 * i
                for j, p in enumerate(c.data.splines[0].bezier_points):
                    f = j / 4
                    p.co = (x * (1 + .5 * f) + .11 * math.sin(lt * 2 + f * 5 + i) * f, -1.36 - .32 * min(1, f * 3), lerp(zz + .34 + (.22 if zz > 1.5 else 0) * 0, .36 if zz < 1.5 else 1.42, f) + .22 * (f == .25))
        v = []
        for j in range(10):
            for i in range(10):
                v.append((.10 + .42 * i / 9, -1.68 + .06 * s * (1 - j / 9) * math.sin(i) - .02, 2.30 - .75 * (1 - j / 9)))
        CP.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        CP.data.update()
        BT.location, BT.rotation_euler = (.24, -1.42, 2.42), (.9 + .7 * s, .2, 0)
        BR.location, BR.rotation_euler = (-.32, -1.45, 1.34 + .14 * h), (0, 0, 0)
        f = (lt * .8 + A[:, 0]) % 1
        DU.set(np.column_stack([.35 + .10 + .42 * A[:, 1] + .3 * (A[:, 2] - .5) * f, 2.3 - 1.75 - .3 * f * A[:, 3], 2.0 - 1.1 * f]), .022 * np.sin(PI * f) * A[:, 3])
        bu(T, t, lt, b, -1.15, .55, .55, look=(.5, .8), wide=1., brow=-.6, nod=-.10, tilt=.06 * math.sin(lt * 3), arms=(1.2, 1.2), blink=lt - 1.1)
        cam((lerp(-1.5, .4, ease(u)), lerp(-2.9, -2.4, u), lerp(.7, 1.6, u)), (lerp(-.35, .1, u), 1.2, lerp(1.35, 1.42, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_forest(S, T):
    """A scientist said: as if we had found a forest that nobody has seen for a million and a half years. In the ice wall a small door opens: behind it a forest of glowing trees, ferns like green lamps, golden fruit, seventeen pairs of eyes among the trunks; a woman scientist in a parka stands in the door, a black figure against the light."""
    K.world((.018, .035, .022), 1)
    H_.gradient((0, 24, -2), (60, 26), [(0, (.02, .08, .04)), (.35, (.10, .42, .16)), (.6, (.46, .55, .14)), (1, (.02, .12, .07))], 1.)
    K.terrain("gr", R.mat("moss", (.03, .17, .04), .95, bump=1.2, bscale=12, col2=(.08, .24, .05), cscale=2), (26, 26), 140, lambda x, y: .14 * K.fbm(x * .6, y * .6, 2, 4), None).location = (0, 12, -.02)
    tm = R.mat("trk", (.12, .07, .025), .9, bump=1., bscale=8)
    lv = [R.mat("lv%d" % i, c, .8, bump=.6, bscale=10, sss=.3) for i, c in enumerate(((.05, .30, .06), (.10, .36, .05), (.03, .24, .12)))]
    fr = K.pbr("frt", (.8, .35, .03), .3, emit=(1, .40, .03), es=1.8)
    q = random.Random(8)
    for i in range(26):
        x, y = q.uniform(-7, 7), q.uniform(4.6, 18)
        if abs(x) < .9 and y < 9:
            x += 1.6 * (1 if x > 0 else -1)
        h, b_ = q.uniform(2.2, 4.4), q.uniform(-.5, .5)
        K.tube("tr", [(x, y, -.1), (x + b_ * .4, y, h * .5), (x + b_, y, h)], .13, tm, None, [1.7, 1, .5])
        for j in range(4):
            a = q.uniform(0, 6.3)
            K.prim("ico_sphere", "lf", lv[i % 3], None, loc=(x + b_ + .5 * math.cos(a), y + .5 * math.sin(a), h + q.uniform(-.5, .3)), scale=(q.uniform(.5, .8), q.uniform(.5, .8), q.uniform(.30, .5)), subdivisions=3)
        for j in range(3):
            a = q.uniform(PI, 2 * PI)
            K.prim("uv_sphere", "fu", fr, None, loc=(x + b_ + .65 * math.cos(a), y + .65 * math.sin(a), h - q.uniform(.2, .7)), radius=.065, segments=16, ring_count=10)
    for i in range(40):
        x, y = q.uniform(-3.5, 3.5), q.uniform(3.7, 9)
        for j in range(5):
            a = q.uniform(0, 6.3)
            K.tube("fe", [(x, y, 0), (x + .15 * math.cos(a), y + .15 * math.sin(a), .28), (x + .40 * math.cos(a), y + .40 * math.sin(a), .22)], .022, lv[j % 3], None, [1, .8, .2])
    NB = [M.Neighbour(i, (q.uniform(.75, 3.2) * (-1) ** i, 4.4 + .32 * i, .0), q.uniform(-.3, .3), .95) for i in range(17)]
    ic = M.DEEP()
    n, m = 80, 24
    v = []
    for j in range(m):
        r0 = lerp(0, 5.5, (j / (m - 1)) ** 1.4)
        for i in range(n):
            a = 2 * PI * i / n
            c, s = math.cos(a), math.sin(a)
            d = min(.72 / max(1e-3, abs(c)), 1.25 / max(1e-3, abs(s)))
            x, z_ = (d + r0) * c, 1.18 + (d + r0) * s
            v.append((x, 2.6 - .45 * min(1, r0 * 2) + .30 * K.fbm(x * .8, z_ * .8, 3, 4) * min(1, r0 * 2), z_))
    K.mesh("wa", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], ic, None)
    DO = K.empty("do", (-.72, 2.45, 0))
    K.prim("cube", "do", M.WOOD(), DO, loc=(.70, 0, 1.18), scale=(.70, .05, 1.22), size=2, bevel=.02)
    for zz in (.5, 1.9):
        K.prim("cube", "do", M.BRASS(), DO, loc=(.55, -.06, zz), scale=(.55, .012, .05), size=2, bevel=.005)
    K.prim("uv_sphere", "do", M.BRASS(), DO, loc=(1.25, -.10, 1.1), radius=.055, segments=20, ring_count=12)
    P = M.Parka((0, 0, 0), PI, (.45, .07, .012))
    K.light("AREA", (0, 8, 6), 1100, (.80, 1, .42), 4, (0, 6, 0)).visible_glossy = False
    K.light("AREA", (0, 6.5, 2.2), 330, (1, .84, .40), 1.6, (0, 1.4, 1.)).visible_glossy = False
    K.light("AREA", (-2.5, -2.5, 3), 210, (.40, 1, .68), 2, (0, 2, 1.2)).visible_glossy = False
    FY = W.Dots(200, (1, .60, .10), 2.4, "fy")
    A = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        g = ease(seg(u, .06, .34))
        DO.rotation_euler.z = -1.9 * g
        y = lerp(.9, 2.3, ease(seg(u, .10, .55)))
        P.E.location = (.14, y, 0)
        P.z0 = 0
        P.walk(lt * 5, 1 - ease(seg(u, .45, .56)))
        P.H.rotation_euler.z = .3 * math.sin(lt * 1.2)
        k = ease(seg(u, .55, .7))
        P.arm(1, (lerp(.30, .42, k), -.12, lerp(.76, 1.25, k)))
        P.arm(-1, (lerp(-.30, -.42, k), -.12, lerp(.76, 1.25, k)))
        for i, n_ in enumerate(NB):
            n_.act(t, (-.4 * n_.E.location.x / 2, .3), .3, .05 * abs(math.sin(lt * 3 + i)))
        f = A[:, 0] * 6.3 + lt * (.5 + A[:, 3])
        FY.set(np.column_stack([-4 + 8 * A[:, 1] + .4 * np.sin(f), 3.6 + 7 * A[:, 2], .4 + 2.6 * A[:, 3] + .3 * np.cos(f * 1.3)]), .012 + .012 * np.sin(f * 3) ** 2)
        q_ = ease(u)
        cam((lerp(-.9, .25, q_), lerp(-3.4, .15, q_), lerp(1.2, 1.75, q_)), (lerp(0, .05, u), 5, lerp(1.2, 1.35, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_cup(S, T):
    """Neighbours! Do you know who won the cup? Burghi on the top of a street lamp, a scarf in his claw, a golden cup in the other; below him a dozen heads tilt all at once to the same side."""
    vl = M.Village(12, 2.8, 4.)
    b = M.burghi()
    K.tube("lm", [(0, 1.6, 0), (0, 1.6, 1.35)], .05, M.BRASS())
    V.lathe("lm", [(0, 1.30), (.30, 1.34), (.34, 1.42), (0, 1.44)], M.BRASS(), None, n=40).location = (0, 1.6, 0)
    CU = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.10, 0), (.10, .04), (.03, .07), (.025, .14), (.10, .20), (.14, .36), (.13, .36), (.09, .21), (0, .17)], K.pbr("gld", (.95, .58, .12), .14, 1.), CU, n=60)
    for s in (-1, 1):
        K.tube("cu", [(s * .12, 0, .33), (s * .21, 0, .32), (s * .19, 0, .23), (s * .09, 0, .20)], .012, K.pbr("gld", (.95, .58, .12), .14, 1.), CU)
    SC = K.mesh("sc", [(0, 0, 0)] * 48, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(23)], R.mat("scf", (.50, .07, .012), .95, bump=.8, bscale=30, col2=(.60, .36, .05), cscale=6), None)
    SC.modifiers.new("t", "SOLIDIFY").thickness = .02
    NB = [M.Neighbour(i, (1.75 * math.sin(a), 1.6 - 1.55 * math.cos(a) * r, 0), a * .4 + PI * 0, 1.05) for i, (a, r) in enumerate([(-1.25 + .28 * j, 1. - .22 * (j % 2)) for j in range(10)])]
    warm(1.4, 1.5)

    def anim(t, lt, u):
        vl.tick(lt)
        s = math.sin(lt * 7)
        bu(T, t, lt, b, 0, 1.6, .1, z=1.42, look=(.5 * math.sin(lt * 1.7), -.6), wide=.7, brow=.9, tilt=.08 * s, nod=.12, arms=(2.5 + .12 * s, 2.4 - .12 * s), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h, h2 = (bpy.data.objects["b_hand.%d" % q].matrix_world.translation for q in (1, -1))
        CU.location, CU.rotation_euler = h + Vector((0, 0, .02)), (0, .15 * s, lt)
        v = []
        for i in range(24):
            q = i / 23
            p = h2 + Vector((-.95 * q, .05 * math.sin(q * 8 - lt * 12) * q, -.28 * q * q + .10 * math.sin(q * 6 - lt * 10) * q))
            v += [p, p + Vector((0, 0, -.13))]
        SC.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        SC.data.update()
        k = ease(seg(u, .72, .80))
        for i, n in enumerate(NB):
            n.E.rotation_euler.z = PI + (n.E.location.x * -.45)
            n.act(t, (0, .9), .2)
            n.B.rotation_euler.y = .42 * k
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.7, -2.3, u), lerp(1.5, .75, u)), (0, 1.6, lerp(1.55, 1.42, u)), 23, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_portrait(S, T):
    """They do not know that man exists. Three neighbours study an old picture frame: in it stands Ziad, live, and waves; one turns the frame upside down, Ziad hangs head down in it; they shrug their shoulders."""
    vl = M.Village(12, 3.0, 4.)
    z = M.ziad((0, 0, 0), 0)
    FR = K.empty("fr", (0, 1.65, 1.10))
    for s, l_ in (((.62, .06, .06), (0, 0, .94)), ((.62, .06, .06), (0, 0, -.94)), ((.065, .062, .99), (-.60, 0, 0)), ((.065, .062, .99), (.60, 0, 0))):
        K.prim("cube", "fr", M.BRASS(), FR, loc=l_, scale=s, size=2, bevel=.025)
    K.prim("cube", "fr", R.mat("frb", (.50, .28, .05), .9, bump=.3, bscale=6), FR, loc=(0, .34, 0), scale=(.58, .02, .92), size=2)
    NB = [M.Neighbour(i, p, r, 1.35) for i, p, r in ((3, (-1.15, .95, 0), .85), (2, (1.18, 1.0, 0), -.85), (5, (.35, .35, 0), 2.7))]
    warm(1.2, 1.4)
    K.light("AREA", (0, .6, 2.6), 60, (1, .80, .46), .6, (0, 1.7, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        vl.tick(lt)
        k = ease(seg(u, .42, .62))
        a = PI * k
        FR.rotation_euler = (0, a + .03 * math.sin(lt * 5), 0)
        FR.location.z = 1.10 + .12 * math.sin(PI * k)
        w = math.sin(lt * 8)
        c, s_ = math.cos(FR.rotation_euler.y), math.sin(FR.rotation_euler.y)
        z.rotation_euler = (0, FR.rotation_euler.y, 0)
        z.location = (-.86 * s_, 1.80, FR.location.z - .86 * c)
        z.scale = (.93,) * 3
        zi(T, t, z, (.34 + .06 * w, -.16, 1.72, -.6, .7), None, 1., brows=.6 + .3 * k, blink=lt - 1.4)
        for i, n in enumerate(NB):
            g = math.sin(PI * seg(u, .76, .95))
            n.act(t, ((-.8, .8, 0)[i] * -1, .5), .3, .10 * g)
            n.B.rotation_euler.y += .25 * g * (-1) ** i
        cam((lerp(1.2, -.5, ease(u)), lerp(-2.7, -2.3, u), lerp(.8, 1.35, u)), (.02, 1.3, 1.02), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_party(S, T):
    """That is the best news they ever heard! The street dances: paper snakes in gold and green, a small band with a tuba, neighbours jump; Burghi spins in the middle with one of them on his cap."""
    vl = M.Village(12, 2.6, 3.6)
    b = M.burghi()
    NB = [M.Neighbour(i, (1.65 * math.sin(a), 1.5 - 1.15 * math.cos(a), 0), a, 1.1) for i, a in enumerate(np.linspace(-1.9, 1.9, 9))]
    TP = M.Neighbour(4, (0, 0, 0), 0, .62)
    TU = K.empty("tu", (-1.05, .25, .36))
    V.lathe("tu", [(.02, 0), (.05, .2), (.10, .34), (.24, .46), (.235, .47), (.08, .36), (.03, .2)], M.BRASS(), TU, n=50)
    K.prim("torus", "tu", M.BRASS(), TU, loc=(0, 0, .05), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.03, major_segments=40)
    TU.scale = (1.3,) * 3
    CO = [W.Dots(110, c, .1, "cf%d" % i) for i, c in enumerate(((.75, .42, .03), (.05, .36, .12), (.55, .07, .012)))]
    A = np.random.default_rng(3).random((3, 110, 4))
    SN = [K.tube("sn", [(0, 0, 0)] * 9, .018, (M.YEL(), R.mat("sng", (.05, .36, .12), .8))[i % 2]) for i in range(8)]
    warm(1.2, 1.6)

    def anim(t, lt, u):
        vl.tick(lt)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, 0, 1.45, .55 * math.sin(lt * 3), z=.08 * abs(s), look=(0, 0), wide=.7, brow=.9, tilt=.14 * s, arms=(2.3 + .3 * s, 2.3 - .3 * s), blink=lt - 1.0)
        bpy.context.view_layer.update()
        TP.E.location = bpy.data.objects["b_head"].matrix_world @ Vector((0, .02, .48))
        TP.act(t, (0, 0), 1., .05 * abs(s))
        for i, n in enumerate(NB):
            n.act(t, (0, .2), .8, .28 * abs(math.sin(lt * 4.5 + i)))
            n.E.rotation_euler.z = 1.9 * (-1 + i / 4) * .3 + .4 * math.sin(lt * 4 + i)
        TU.rotation_euler, TU.location = (.5, .15 * s, .3), (-1.15, .15, .42 + .05 * abs(s))
        for i, C_ in enumerate(CO):
            f = (lt * .45 + A[i, :, 0]) % 1
            C_.set(np.column_stack([-2.4 + 4.8 * A[i, :, 1] + .15 * np.sin(f * 15 + i), .1 + 3 * A[i, :, 2], 2.9 * (1 - f)]), .016 + .010 * A[i, :, 3])
        for i, c in enumerate(SN):
            f = (lt * .8 + i / 8) % 1
            a = -1.9 + 3.8 * i / 7
            for j, p in enumerate(c.data.splines[0].bezier_points):
                q = j / 8 * min(1, f * 2)
                p.co = (1.5 * math.sin(a) * (1 - q * .7) + .10 * math.cos(q * 20 + lt * 3), 1.4 - 1.0 * math.cos(a) * (1 - q * .7), .5 + 2.2 * q - 1.6 * f * q + .10 * math.sin(q * 20 + lt * 3))
        cam((lerp(-1.2, 1.1, ease(u)), lerp(-2.4, -2.0, u), lerp(.5, 1.5, u)), (0, 1.3, lerp(1.0, .95, u)), 23, roll=.10 * math.sin(lt * 2.2))
        return {}
    return anim
