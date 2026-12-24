"""FILM 21, scene 5: the exam of the maze.

Lines: 0 B this is the first exam: a maze! Nobody will get out of it! | 1 Z we put oats at both doors (a wet creeping in many alleys at once) | 2 B this is cheating! He went into all the alleys at once! | 3 Z be patient. Look at the blocked ways | 4 B he is pulling himself out of them! | 5 Z and one way is left. Do you know which way? |
6 B the most beautiful way? | 7 Z no, the shortest way! | 8 B perhaps he was lucky! | 9 Z they repeated the experiment, and he always chose the shorter alley | 10 B and I am still looking for the way out! (a stamp: thump)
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
SOURCES = [(7, 7, "Nature 2000"), (9, 9, "Nature 2000")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_maze)), dict(t0=w(1) - .3, f=live(s_doors)), dict(t0=e(1) + .15, f=live(s_flood)), dict(t0=w(2) - .3, f=live(s_cheat)), dict(t0=w(3) - .3, f=live(s_blocked)), dict(t0=w(4) - .3, f=live(s_pull)), dict(t0=w(5) - .3, f=live(s_left)),
            dict(t0=w(6) - .3, f=live(s_beautiful)), dict(t0=w(7) - .3, f=live(s_shortest)), dict(t0=w(8) - .3, f=live(s_lucky)), dict(t0=w(9) - .3, f=live(s_again)), dict(t0=w(10) - .3, f=live(s_exit)), dict(t0=e(10) + .1, f=live(s_stamp))]


def yard(k=1.):
    """The yard of the exams: night, tall amber lamps round the table of the maze."""
    A.air("plain", 1.4 * k)
    A.ground((80, 80), 14, .02, 3, Y.AGAR())


def s_maze(S, T):
    """The camera flies over brass walls that gleam in lamp light: a maze as big as a garden; on its far wall stands Burghi with arms wide like a circus director."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3)
    M_.slime(0)
    b = Y.burghi()
    for x in (-5.2, 5.2):
        for y in (0, 6):
            K.tube("lp", [(x, y, 0), (x, y, 1.6), (x, y, 3.0)], .05, Y.GREEN())
            K.prim("uv_sphere", "lp", Y.AMB(), None, loc=(x, y, 3.1), radius=.16, segments=30, ring_count=18)
            K.light("POINT", (x * .95, y, 3.0), 260, (1, .70, .34), .16)
    A.key(1.2, (0, 5.5, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .2, 6.5, .0, z=.64, look=(0, -.2), wide=.4, brow=1., tilt=.08 * s, nod=.05 * s, arms=(2.1 + .2 * s, 2.1 - .2 * s), blink=lt - 1.4)
        k = ease(seg(u, 0, .85))
        cam((lerp(-3.6, .6, k), lerp(-3.4, 3.9, k), lerp(4.6, 1.95, k)), (lerp(.6, .2, k), lerp(2.4, 6.5, k), lerp(0, 1.50, k)), lerp(22, 25, k), roll=lerp(-.14, .04, u))
        return {}
    return anim


def s_doors(S, T):
    """We put oats at both doors. Ziad steps over the wall with a flake under his arm like a mattress, lays it in the door, dusts his hands; the applicant waits in the middle of the maze."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3)
    M_.slime(0)
    p = M_.at(0)
    z = Y.ziad((0, 0, 0), 0)
    O = Y.oat(None, (0, 0, 0), .36, 2)
    B = Y.Blob((p.x + 1.9, p.y + 1.0, .03), None, True, 5, 2)
    K.light("POINT", (p.x - 1.2, -1.2, 2.6), 160, (1, .72, .36), .2)
    A.key(1.3, (p.x, 0, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .55))
        z.location, z.rotation_euler = (p.x - .95, -.55, 0), (0, 0, lerp(.9, .5, k))
        bpy.context.view_layer.update()
        a = z.matrix_basis @ Vector((.05, -.48, 1.05))
        b_ = Vector((p.x, p.y - .55, .10))
        O.location = a.lerp(b_, k) + Vector((0, 0, .25 * math.sin(PI * k)))
        O.rotation_euler = (lerp(1.2, .05, k), .1, .3)
        s = math.sin(lt * 8)
        d = seg(u, .62, .70)
        zi(T, t, z, (.24, -.40, lerp(1.05, 1.12 + .04 * s, d), lerp(.1, -.3, d), .9), (-.20, -.40, lerp(1.05, 1.12 - .04 * s, d), lerp(.1, -.3, d), .9), 1, yaw=.15, pitch=.20 - .15 * d, brows=.6, blink=lt - 1.6)
        B.set(t, .24, .38, (-.04, 0), ((-.30, -.06, .40 + .08 * math.sin(lt * 9)), (.28, -.06, .28)), .1, pw=3.)
        cam((p.x + lerp(1.7, .2, ease(u)), lerp(-3.0, -2.7, u), lerp(1.1, 1.7, u)), (p.x + lerp(-.2, .15, u), -.1, lerp(.80, .70, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_flood(S, T):
    """From above and low at once: the camera runs behind the yellow front through the alleys, corner by corner; at every fork it divides."""
    yard(.8)
    M_ = Y.Maze(9, 7, 1., .62, 3, r=.20)
    q = [K.light("POINT", (x, y, 1.6), 60, (1, .70, .32), .15) for x in (-3, 0, 3) for y in (1, 5)]
    A.key(1., (0, 3, 0))

    def anim(t, lt, u):
        M_.slime(lerp(.05, 1.05, u), 0, t)
        k = ease(u)
        n = M_.at(lerp(0, 5, k))
        cam((lerp(n.x - .2, .3, k), lerp(n.y - 1.6, 2.2, k), lerp(1.0, 8.6, k ** 1.5)), (lerp(n.x + .2, .0, k), lerp(n.y + .6, 3.0, k), 0), lerp(21, 24, k), roll=lerp(-.20, .10, u))
        return {}
    return anim


def s_cheat(S, T):
    """This is cheating! Burghi with a whistle in the middle of the maze; yellow looks out of all four alleys round him and waves a finger from each."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3)
    c = M_.P[31]
    b = Y.burghi()
    WS = K.empty("ws", (0, 0, 0))
    K.prim("cylinder", "ws", Y.GOLD(), WS, rot=(0, PI / 2, 0), radius=.035, depth=.05, vertices=40, bevel=.006)
    K.prim("cube", "ws", Y.GOLD(), WS, loc=(0, .05, .015), scale=(.018, .05, .016), size=2, bevel=.005)
    BL = [Y.Blob((c[0] + x, c[1] + y, .03), None, False, 3 + i, 1) for i, (x, y) in enumerate(((-.95, .0), (.95, .05), (-.55, 1.0), (.62, .95)))]
    K.light("POINT", (c[0], c[1] - .8, 2.6), 90, (1, .72, .36), .2)
    A.key(1.3, (c[0], c[1], .9))

    def anim(t, lt, u):
        M_.slime(1.05, 0, t)
        s = math.sin(lt * 10)
        bu(T, t, lt, b, c[0], c[1], .5 * math.sin(lt * 2.2), z=.03, look=(.7 * math.sin(lt * 4), -.1), wide=.8, brow=1. if u < .5 else -.6, nod=.05 * s, tilt=.05 * s, arms=(1.4 + .5 * abs(s), 2.1), blink=lt - 1.1)
        bpy.context.view_layer.update()
        WS.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, -.08))
        for i, B in enumerate(BL):
            d = B.E.location - Vector((c[0], c[1], 0))
            B.set(t, .20, .22, (0, 0), [(-.10 * d.x, -.05, .52 + .06 * math.sin(lt * 7 + i * 1.6))], .15)
            B.AR[0][1].location.x += .06 * math.sin(lt * 7 + i * 1.6)
        cam((c[0] + lerp(-1.3, 1.0, ease(u)), c[1] + lerp(-2.4, -2.1, u), lerp(1.7, 1.25, u)), (c[0], c[1] + .2, lerp(.72, .80, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_blocked(S, T):
    """Be patient. Look at the blocked ways. Ziad on his belly on the wall top, chin on his fist, the other hand points down into a dead end that begins to get thinner."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3)
    z = Y.ziad((0, 0, 0), 0)
    K.light("POINT", (-1.0, -.2, 2.4), 90, (1, .72, .36), .2)
    A.key(1.3, (0, 2.0, 1.2))

    def anim(t, lt, u):
        M_.slime(1.05, lerp(0, .30, ease(seg(u, .4, 1))), t)
        z.location, z.rotation_euler = (-.05, 3.0, .05), (0, 0, .25)
        s = math.sin(lt * 2.4)
        a = ease(seg(u, .35, .5))
        zi(T, t, z, (lerp(.12, .46, a), lerp(-.34, -.36, a), lerp(1.36, .98, a) + .02 * s, lerp(-1.4, .4, a), lerp(.9, .3, a)), (-.30, -.26, 1.02 + .02 * s, .1, .5), ease(seg(u, 0, .12)), yaw=.25 * a, pitch=.10 + .10 * a, brows=.5, blink=lt - .9)
        cam((lerp(1.2, .2, ease(u)), lerp(.5, .1, u), lerp(1.55, 2.5, ease(u))), (lerp(.1, .15, u), lerp(2.9, 2.6, u), lerp(1.05, .60, ease(u))), 23, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_pull(S, T):
    """He pulls himself out! One dead end close: the yellow tongue lets go of the brass wall, plop, and slides back round the corner like spaghetti; Burghi holds its end and is pulled along."""
    yard()
    b = Y.burghi()
    g = Y.GOLD()
    Y.boxes("al", [(-2.6, .55, .5, 2.6, .05, .5), (.25, 2.0, .5, 3.2, .05, .5), (3.4, 1.0, .5, .05, 1.0, .5), (.05, -.6, .5, .05, 1.2, .5)], g, None, 0, 1, .012)
    TN = K.tube("tn", [(0, 0, 0)] * 6, .16, Y.SLIME(), None, [1.2, 1.1, 1., .85, .7, .9])
    TP = K.prim("uv_sphere", "tn", Y.SLIME(), None, segments=36, ring_count=22)
    K.light("POINT", (1.2, .2, 2.4), 90, (1, .72, .36), .2)
    A.key(1.35, (.8, .9, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .95))
        x = lerp(3.15, .6, k)
        w = .08 * math.sin(lt * 7)
        P = [(-3, 1.3, .14), (-1.6, 1.25 + w * .5, .14), (-.4, 1.35 - w * .5, .15), (lerp(1.0, .0, k), 1.25 + w, .16), (lerp(2.2, .3, k), 1.3 - w, .17), (x, 1.25, .30)]
        A.pts(TN, P)
        r = .15 * (1 + .5 * math.sin(PI * seg(u, .16, .30)))
        TP.location, TP.scale = P[-1], (r * 1.2, r, r)
        q = math.sin(lt * 12)
        bu(T, t, lt, b, x + .55, 1.22, -1.15, z=.03 + .02 * abs(q), look=(-.6, -.3), wide=.9, brow=-.7, tilt=-.14 - .10 * k, nod=.05 * q, arms=(1.5, 1.5), shake=.6, blink=lt - 1.2)
        cam((lerp(2.4, .2, ease(u)), lerp(-1.6, -1.9, u), lerp(1.5, 1.15, u)), (lerp(2.8, .75, ease(u)), 1.2, lerp(.62, .68, u)), 23, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_left(S, T):
    """And one way is left. From straight above, turning slowly: all the thin ends go out like glow wires; one fat golden line stays; at the side Ziad's face, small, looks up."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3, r=.19)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.1, (0, 3, 0))
    for x in (-5, 5):
        K.light("POINT", (x, 3, 3.6), 260, (1, .74, .38), .3)

    def anim(t, lt, u):
        M_.slime(1.05, lerp(.25, 1.08, ease(seg(u, 0, .75))), t, .25)
        z.location, z.rotation_euler = (5.6, 1.2, 0), (0, 0, -.6)
        zi(T, t, z, None, (-.50, -.16, 1.30, -.5, .1), ease(seg(u, .5, .7)), yaw=-.3, pitch=-.15, brows=.9, blink=lt - 1.2)
        a = lerp(-.5, .2, ease(u))
        cam((5.5 * math.sin(a) + 1.0, 3. - 6.8 * math.cos(a), lerp(8.2, 6.0, u)), (lerp(.2, 1.0, u), 3.0, .1), 23, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_beautiful(S, T):
    """The most beautiful way? Burghi strews flower petals and hangs a paper garland across an alley; the yellow line passes on the other side of the wall."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3)
    M_.slime(0)
    b = Y.burghi()
    GR = [(-2.4, 1.6, 1.4), (-1.2, 1.7, 1.10), (0, 1.75, 1.05), (1.2, 1.7, 1.12), (2.4, 1.6, 1.4)]
    K.tube("ga", GR, .008, A.CREAM())
    for i in range(17):
        x = -2.2 + .275 * i
        zz = 1.05 + .062 * x * x
        o = K.mesh("ga", [(-.09, 0, 0), (.09, 0, 0), (0, 0, -.20)], [(0, 1, 2)], (Y.SAFF, Y.RUST, Y.GREEN)[i % 3](), None, smooth=False, loc=(x, 1.72 - .02 * x * x, zz))
        o.modifiers.new("s", "SOLIDIFY").thickness = .006
    q = random.Random(5)
    PT = [(K.prim("uv_sphere", "pt", (Y.SAFF, Y.RUST, A.CREAM)[i % 3](), None, scale=(.045, .030, .006), segments=16, ring_count=10), q.uniform(-1.1, 1.1), q.uniform(-.9, .5), q.uniform(0, 1), q.uniform(0, 6)) for i in range(46)]
    B = Y.Blob((1.5, 2.75, .0), None, False, 6, 1)
    K.light("POINT", (-.6, -.2, 2.5), 90, (1, .72, .36), .2)
    A.key(1.35, (0, 1.0, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -.05, 1.05, .15 + .25 * s, z=.03 + .03 * abs(s), look=(.3 * s, .3), wide=.3, brow=1., tilt=.12 * s, nod=-.04, arms=(1.2 + .8 * max(0, s), 1.2 + .8 * max(0, -s)), blink=lt - .8)
        for o, x, y, d, a in PT:
            f = ((lt * .5 + d) % 1)
            o.location = (x * (.3 + .7 * f) - .05, 1.0 + y * f, max(.02, 1.75 - 1.9 * f + .06 * math.sin(a + lt * 5)))
            o.rotation_euler = (a + lt * 3 * (f < .9), a * 2 + lt * 2 * (f < .9), a)
        B.E.location.x = lerp(1.9, .9, u)
        B.set(t, .22, .50, (0, 0), [(-.30, -.08, .95 + .10 * math.sin(lt * 8))], .12, pw=3.)
        cam((lerp(-1.1, .6, ease(u)), lerp(-1.5, -1.3, u), lerp(1.0, 1.25, u)), (.05, 1.2, lerp(.88, .94, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_shortest(S, T):
    """No, the shortest way! Ziad stretches a red string through the maze and holds it against the yellow line: the same; the camera shoots along it from door to door."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3, r=.17)
    n = len(M_.path)
    P = [M_.at(k, .42) for k in np.linspace(0, n - 1, 3 * n)]
    for a, b_ in zip(P, P[1:]):
        K.tube("st", [tuple(a), tuple((a + b_) / 2), tuple(b_)], .016, Y.WOOL())
    FL = K.prim("uv_sphere", "fl", Y.AMB(), None, radius=.05, segments=20, ring_count=12)
    LL = K.light("POINT", (0, 0, 0), 26, (1, .74, .36), .1)
    A.key(1.1, (0, 3, .2))
    for x in (-5, 5):
        K.light("POINT", (x, 3, 3.6), 220, (1, .74, .38), .3)

    def anim(t, lt, u):
        M_.slime(1.05, 1.1, t, .2)
        k = ease(seg(u, .0, .95)) * (n - 1)
        p, a = M_.at(k + .9, .42), M_.at(k - .9, .42)
        m = sum((np.array(M_.at(k + d, .42)) for d in (-1.2, -.6, 0, .6, 1.2)), np.zeros(3)) / 5
        FL.location, LL.location = p + Vector((0, 0, .03)), p + Vector((0, 0, .25))
        c = Vector(m)
        cam((c.x * .75 + lerp(-1., 1., u), c.y - lerp(2.2, 2.6, u), lerp(1.9, 2.4, u)), tuple(c + Vector((0, .4, -.2))), 22, roll=lerp(-.12, .12, u))
        return {}
    return anim


def s_lucky(S, T):
    """Perhaps he was lucky! Burghi sits on the wall with a horseshoe, a four leaf clover on his cap, and rubs a dice; both roll away."""
    yard()
    M_ = Y.Maze(9, 7, 1., .62, 3)
    b = Y.burghi()
    HS = K.tube("hs", [(.10 * math.cos(a), 0, .12 * math.sin(a)) for a in np.linspace(-.9, PI + .9, 13)], .018, Y.STEEL())
    CL = K.empty("cl", (.08, -.17, .17), bpy.data.objects["phat"])
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.prim("uv_sphere", "cl", mat("y_cl", (.05, .38, .04), .6, sss=.1), CL, loc=(.045 * math.cos(a), 0, .045 * math.sin(a) + .10), scale=(.040, .010, .040), segments=24, ring_count=14)
    K.tube("cl", [(0, 0, 0), (.01, 0, .05), (0, 0, .10)], .006, mat("y_cl", (.05, .38, .04), .6), CL)
    DC = []
    for i in range(2):
        E = K.empty("dc", (0, 0, 0))
        K.prim("cube", "dc", A.CREAM(), E, scale=(.06, .06, .06), size=2, bevel=.016)
        for ax, n in ((0, 1), (1, 2), (2, 3)):
            for sd, nn in ((1, n), (-1, 7 - n)):
                for x, y in {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[nn]:
                    v = [x * .028, y * .028]
                    v.insert(ax, sd * .0605)
                    K.prim("uv_sphere", "dc", Y.INK(), E, loc=v, radius=.010, segments=12, ring_count=8)
        DC.append(E)
    K.light("POINT", (.6, 1.6, 2.4), 90, (1, .72, .36), .2)
    A.key(1.35, (0, 2.4, 1.3))

    def anim(t, lt, u):
        M_.slime(1.05, 1.1, t, .2)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .0, 2.5, .12, z=.62, look=(.3 * s, .2 - .6 * seg(u, .55, .7)), wide=.3, brow=1. - 1.4 * seg(u, .6, .7), tilt=.09 * s, arms=(2.0 + .1 * s, 1.35), blink=lt - 1.)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        HS.location, HS.rotation_euler = a + Vector((0, -.04, .08)), (0, .15 * s, .2)
        for i, E in enumerate(DC):
            f = max(0, lt - .9 - .1 * i)
            zz = c.z - .02 + 1.1 * f - 4.9 * f * f
            fl = .08
            E.location = (c.x + (.05 if i else -.05) + .35 * f * (1 if i else .4), c.y - .10 - .35 * f, max(fl, zz) if f > 0 else c.z)
            sp = min(f, .62) * 13
            E.rotation_euler = (sp + i, sp * .7, i + sp * .3)
        cam((lerp(1.1, -.6, ease(u)), lerp(.2, .45, u), lerp(1.25, 1.65, u)), (.02, 2.45, lerp(1.28, 1.34, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_again(S, T):
    """They repeated the experiment, and he always chose the shorter alley. Six small mazes as trays on a long table, each another way, each with one golden line that thins out at the same time; Ziad walks along and ticks."""
    Y.office(clock=None, map_=False, window=False, desk=False, tgt=(0, .6, 1.))
    K.prim("cube", "tb", Y.WALN(), None, loc=(0, .55, .74), scale=(3.4, .60, .04), size=2, bevel=.02)
    MZ = []
    for i in range(6):
        E = K.empty("tr", (-2.6 + 1.04 * i, .06, .80))
        E.rotation_euler.x = 0
        E.scale = (.125,) * 3
        MZ.append(Y.Maze(7, 7, 1., .42, 11 + i, 3 + i % 2, E, r=.20))
    z = Y.ziad((0, 0, 0), 0)
    BD = K.empty("bd", (0, 0, 0))
    K.prim("cube", "bd", Y.WALN(), BD, scale=(.13, .008, .17), size=2, bevel=.006)
    K.prim("cube", "bd", Y.PAPER(), BD, loc=(0, -.010, -.01), scale=(.11, .002, .14), size=2)
    TK = [K.tube("tk", [(-.02, -.016, 0), (-.005, -.016, -.018), (.03, -.016, .03)], .005, Y.GREEN(), BD) for _ in range(6)]
    for i, o in enumerate(TK):
        o.location = (-.05 + .10 * (i % 2), 0, .08 - .075 * (i // 2))

    def anim(t, lt, u):
        for i, m in enumerate(MZ):
            m.slime(1.05, 1.08 * ease(seg(u, .06 + .11 * i, .24 + .11 * i)), t, .3)
            TK[i].hide_render = u < .24 + .11 * i
        x = lerp(-2.4, 1.9, u)
        z.location, z.rotation_euler = (x, 1.55, .015 * abs(math.sin(lt * 6))), (0, 0, .25)
        bpy.context.view_layer.update()
        c = z.matrix_basis @ Vector((.12, -.44, 1.20))
        BD.location, BD.rotation_euler = c, (.5, 0, .25 + PI)
        BD.rotation_euler = (-.5, 0, .25)
        zi(T, t, z, (.28, -.38, 1.16, -.2, .8), (-.06, -.42, 1.22 + .02 * math.sin(lt * 9), -.4, .9), 1, yaw=-.1, pitch=.22 - .2 * (u > .8), brows=.6, blink=lt - 1.9)
        cam((x + lerp(.9, -.5, ease(u)), lerp(-1.5, -1.3, u), lerp(1.95, 1.75, u)), (x + .1, .8, lerp(.98, 1.02, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_exit(S, T):
    """And I am still looking for the way out! From high above: between tall brass walls a tiny green cap runs left, runs right, bumps; the camera dives down to his face at a dead end."""
    yard()
    M_ = Y.Maze(9, 7, 1., 1.25, 5, 2)
    M_.slime(0)
    c = Vector((*M_.P[30], 0))
    b = Y.burghi()
    b.scale = (.62,) * 3
    for x in (-4, 0, 4):
        K.light("POINT", (x, 3.2, 3.4), 170, (1, .74, .38), .3)
    A.key(1.2, (c.x, c.y, .6))

    def anim(t, lt, u):
        s = math.sin(lt * 4.2)
        x = c.x + .22 * s
        q = math.cos(lt * 4.2)
        bu(T, t, lt, b, x, c.y, .9 * q * (1 - seg(u, .7, .8)), z=.03, look=(.6 * q, .4), wide=1., brow=-1, tilt=.12 * q, arms=(.8 + .6 * abs(s), .8 + .6 * abs(s)), shake=.4, blink=lt - 1.6)
        k = ease(seg(u, .05, .85))
        cam((c.x + lerp(1.5, .15, k), c.y + lerp(-2.6, -1.0, k), lerp(9.5, 2.05, k)), (c.x, c.y + lerp(.2, .1, k), lerp(0, .62, k)), lerp(24, 21, k), roll=lerp(.5, -.05, ease(u)))
        return {}
    return anim


def s_stamp(S, T):
    """Thump: the giant stamp falls on the paper: accepted; dust, the oat flake on the desk jumps, the applicant jumps too."""
    Y.office(clock=None, map_=False, window=False, tgt=(0, .3, 1.))
    K.prim("cube", "pp", Y.PAPER(), None, loc=(-.10, .15, .807), rot=(0, 0, .06), scale=(.34, .24, .002), size=2)
    ST = Y.Stamp((-.10, .15, .812), 1.35)
    B = Y.Blob((.62, .35, .805), None, True, 5, 2)
    O = Y.oat(None, (-.62, .10, .82), .07, 3)
    n = 80
    q = np.random.default_rng(3)
    DU = W.Dots(n, (.80, .66, .40), .05, "du")
    a, v = q.uniform(0, 6.28, n), q.uniform(.5, 1, n)

    def anim(t, lt, u):
        k = seg(u, .12, .26) ** 3
        up = ease(seg(u, .55, .85))
        ST.hit(k * (1 - up), after=u > .26)
        f = max(0, u - .26)
        j = .10 * math.sin(PI * min(1, f / .22)) if f > 0 else 0
        O.location.z, O.rotation_euler.x = .82 + j * 1.6, 6 * min(1, f / .22)
        B.E.location.z = .805 + j
        B.set(t, .23, .36 + .10 * (j > 0) * j * 6, (0, 0), ((-.30, -.06, .30 + 1.8 * j), (.30, -.06, .30 + 1.8 * j)), .1, pw=3.)
        r = .20 + .45 * (1 - math.exp(-f * 8)) * v
        DU.set(np.column_stack([-.10 + r * np.cos(a), .15 + r * np.sin(a) * .8, .82 + .10 * f * v]), .014 * (f > 0) * max(0, 1 - f * 1.6) + 1e-6)
        sh = .02 * math.sin(lt * 70) * math.exp(-f * 22) * (f > 0)
        cam((lerp(-.7, .35, ease(u)) + sh, lerp(-1.1, -1.3, u), lerp(1.75, 1.55, u) + sh), (.10, .25, lerp(.95, .92, u)), 25, roll=lerp(-.08, .04, u) + sh)
        return {}
    return anim
