"""FILM 21, scene 2: a railway without rails.

Lines: 0 B one day before... I was a happy manager! | 1 Z manager of a train company... without rails? | 2 B a small detail! But the first train arrives tomorrow! | 3 Z in how many hours? | 4 B twenty six. And time is running! | 5 Z and where are the engineers? | 6 B they jumped from my window when they saw my map |
7 Z this is not a map. This is a plate of noodles! | 8 B so I wrote an advertisement: we want an engineer who works all night and does not complain! | 9 Z and the pay? | 10 B a bag of oats! That is all we have left (three wet knocks) | 11 Z and did anybody come? | 12 B a box came. And the box... is breathing!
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_phone)), dict(t0=w(0) - .3, f=live(s_happy)), dict(t0=w(1) - .3, f=live(s_norails)), dict(t0=w(2) - .3, f=live(s_detail)), dict(t0=w(3) - .3, f=live(s_clock)), dict(t0=w(5) - .3, f=live(s_where)), dict(t0=w(6) - .3, f=live(s_window)),
            dict(t0=w(7) - .3, f=live(s_noodles)), dict(t0=w(8) - .3, f=live(s_advert)), dict(t0=w(9) - .3, f=live(s_pay)), dict(t0=e(10) + .1, f=live(s_knock)), dict(t0=w(11) - .3, f=live(s_anyone)), dict(t0=w(12) - .3, f=live(s_box))]


def phone(loc=(0, 0, 0), s=1.):
    """A brass and black candlestick telephone; returns the empties of the foot and of the ear piece."""
    E = K.empty("ph1", loc)
    E.scale = (s,) * 3
    V.lathe("te", [(0, 0), (.10, 0), (.105, .02), (.06, .04), (.025, .06), (.020, .24), (.030, .26), (0, .27)], A.BLACK(), E, n=50)
    K.prim("cone", "te", Y.GOLD(), E, loc=(0, -.055, .27), rot=(PI / 2, 0, 0), radius1=.045, radius2=.018, depth=.08, vertices=40)
    H = K.empty("ear", (0, 0, 0))
    K.prim("cylinder", "te", A.BLACK(), H, radius=.022, depth=.14, vertices=30)
    K.prim("cone", "te", Y.GOLD(), H, loc=(0, 0, .085), radius1=.022, radius2=.045, depth=.04, vertices=40)
    return E, H


def papers(n=26, seed=1, box=((-1.6, 1.6), (-.3, 2.2)), par=None):
    q = random.Random(seed)
    O = []
    for i in range(n):
        o = K.prim("cube", "pp", Y.PAPER(), par, loc=(q.uniform(*box[0]), q.uniform(*box[1]), 0), scale=(.105, .148, .001), size=2)
        O.append((o, q.uniform(0, 6.28), q.uniform(.5, 1.1), q.uniform(0, 3)))

    def f(t, z0=0., z1=3.2, k=1.):
        for i, (o, a, v, d) in enumerate(O):
            z = z1 - ((t + d) * v * .55) % (z1 - z0)
            o.location.z = z
            o.rotation_euler = (.6 * math.sin(t * 2.2 * v + a), .6 * math.cos(t * 1.8 * v + a), a + .5 * t)
            o.hide_render = i >= len(O) * k
    return f


def s_phone(S, T):
    """The telephone dances on the desk, papers rain, the countdown shows 26; behind the desk a green cap rises, then two big eyes."""
    O = Y.office(clock=(26,), tgt=(0, .3, 1.1))
    O["clock"].set(26)
    b = Y.burghi()
    E, H = phone((.45, .20, .80), 1.25)
    F = papers(34, 2)

    def anim(t, lt, u):
        F(t)
        r = math.sin(lt * 46) * (math.sin(lt * 4.4) > -.2)
        E.rotation_euler = (.03 * r, .06 * r, 0)
        E.location.z = .80 + .012 * abs(r)
        H.location, H.rotation_euler = (.53, .20, 1.03 + .03 * abs(r)), (0, .25 * r, 0)
        k = ease(seg(u, .35, .6))
        bu(T, t, lt, b, -.35, 1.10, .12, z=lerp(-.75, .0, k), look=(.5 * math.sin(lt * 3), .2), wide=.7, brow=-.5, tilt=.06 * math.sin(lt * 5), arms=(.3, .3), blink=lt - 1.8)
        cam((lerp(1.4, -.2, ease(u)), lerp(-1.6, -2.1, u), lerp(1.05, 1.45, u)), (lerp(.25, -.15, ease(u)), .8, lerp(.98, 1.22, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_happy(S, T):
    """One day before... I was a happy manager! Burghi leans back in a green leather chair, wheel on the desk, a toy train goes round his cap."""
    Y.office(clock=(26,), tgt=(0, .6, 1.1))["clock"].set(26)
    b = Y.burghi()
    V.lathe("ch", [(.0, 0), (.36, .02), (.40, .12), (.30, .18), (0, .19)], Y.GREEN(), None, n=60).location = (0, 1.25, .42)
    K.prim("uv_sphere", "ch", Y.GREEN(), None, loc=(0, 1.62, 1.02), scale=(.46, .15, .56), segments=50, ring_count=30)
    TR = Y.Train((0, 0, 0), .062, 2, None, 0)
    TR.L.data.energy = 0
    A.key(.4, (0, .8, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        b.location, b.rotation_euler = (0, 1.05, .52), (-.42 + .04 * s, 0, .10 * s)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 1.6), .5), wide=.2, brow=1., nod=.18, tilt=.10 * s, arms=(2.75 + .05 * s, 2.75 - .05 * s), blink=lt - 1.)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["b_head"].matrix_world
        for i, U in enumerate(TR.C):
            a = -lt * 1.9 + i * .52 * 1.0
            c = M_ @ Vector((.03 + .315 * math.cos(a), .315 * math.sin(a), .405))
            d = M_ @ Vector((.03 + .315 * math.cos(a - .1), .315 * math.sin(a - .1), .405)) - c
            U.matrix_world = Matrix.Translation(c) @ d.to_track_quat("-Y", "Z").to_matrix().to_4x4() @ Matrix.Scale(.062, 4)
        cam((lerp(-1.2, .6, ease(u)), lerp(-1.7, -1.5, u), lerp(1.75, 1.45, u)), (0, 1.1, lerp(1.35, 1.42, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_norails(S, T):
    """Ziad pulls the blind up: outside in the yard stands a whole station with lamps and platforms, and between the platforms grass, a cow, and not one rail."""
    A.air("plain", 1.6)
    A.ground()
    z = Y.ziad((0, 0, 0), 0)
    for s in (-1, 1):
        K.prim("cube", "pf", mat("y_pf", (.36, .26, .15), .8, bump=.4, bscale=5), None, loc=(s * 3.1, 9, .16), scale=(1.15, 11, .18), size=2, bevel=.03)
        for i in range(5):
            y = 2 + 3.6 * i
            K.prim("cylinder", "pf", Y.GREEN(), None, loc=(s * 2.7, y, 1.4), radius=.05, depth=2.4, vertices=30)
            V.lathe("pf", [(.05, .12), (.26, 0), (.265, -.01), (.05, .05)], Y.GREEN(), None, n=50).location = (s * 2.45, y, 2.52)
            K.prim("uv_sphere", "pf", Y.AMB(), None, loc=(s * 2.45, y, 2.50), radius=.085, segments=24, ring_count=14)
            K.light("POINT", (s * 2.4, y, 2.35), 90, (1, .70, .32), .1)
        K.prim("cube", "pf", Y.RUST(), None, loc=(s * 3.4, 9, 2.75), rot=(0, s * .12, 0), scale=(1.1, 10.4, .05), size=2, bevel=.02)
    q = random.Random(3)
    GR = [A.CREAM]
    v, f = [], []
    for i in range(2600):
        x, y, h, a = q.uniform(-1.9, 1.9), q.uniform(.6, 20), q.uniform(.10, .26), q.uniform(0, 6.28)
        n = len(v)
        v += [(x - .014 * math.cos(a), y - .014 * math.sin(a), 0), (x + .014 * math.cos(a), y + .014 * math.sin(a), 0), (x + .06 * math.sin(a), y + .06 * math.cos(a), h)]
        f.append((n, n + 1, n + 2))
    K.mesh("grs", v, f, mat("y_gs", (.09, .20, .025), .8, sss=.2), None)
    G = H_.Goat((.55, 5.0, 0), .9, 1.2) if hasattr(H_, "Goat") else None
    A.key(1.2, (0, .4, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.62, .60, 0), (0, 0, lerp(-2.0, .30, ease(seg(u, .22, .48))))
        s = math.sin(lt * 2.4)
        zi(T, t, z, (.46, -.20, 1.14 + .04 * s, -.2, .1), (-.46, -.20, 1.14 - .04 * s, -.2, .1), ease(seg(u, .35, .55)), yaw=.25, brows=.9, blink=lt - 1.9)
        cam((lerp(-.2, .5, ease(u)), lerp(-3.0, -1.9, ease(u)), lerp(1.9, 1.35, u)), (lerp(.1, -.1, u), 2., lerp(1.0, 1.20, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_detail(S, T):
    """A small detail! Burghi shows between two claws how small; then he remembers: a poster unrolls from the ceiling behind him with the train, and knocks his cap over his eyes."""
    O = Y.office(clock=(26,), map_=False, tgt=(0, .5, 1.2))
    O["clock"].set(26)
    b = Y.burghi()
    PO = K.empty("pst", (.10, 2.2, 3.0))
    P = K.mesh("pst", [(-.8, 0, -1.7), (.8, 0, -1.7), (.8, 0, 0), (-.8, 0, 0)], [(0, 1, 2, 3)], Y.PAPER(), PO, smooth=False)
    K.prim("cylinder", "pst", Y.WALN(), PO, loc=(0, 0, 0), rot=(0, PI / 2, 0), radius=.035, depth=1.75, vertices=30)
    RL = K.prim("cylinder", "pst", Y.WALN(), PO, loc=(0, 0, -1.7), rot=(0, PI / 2, 0), radius=.035, depth=1.75, vertices=30)
    TR = Y.Train((0, 0, 0), .46, 0, PO, 0)
    TR.E.location, TR.E.rotation_euler = (0, -.06, -1.35), (0, 0, .35)
    TR.E.scale = (.46, .20, .46)
    TR.L.data.energy = 0
    HT = bpy.data.objects["phat"]

    def anim(t, lt, u):
        k = seg(u, .50, .60)
        d = lerp(.05, 1.7, ease(k)) + .07 * math.sin(lt * 14) * math.exp(-max(0, u - .6) * 16) * (k >= 1)
        P.scale.z = d / 1.7
        RL.location.z = -d
        for o in [TR.E] + list(TR.E.children_recursive):
            o.hide_render = k < .97
        s = math.sin(lt * 4)
        q = seg(u, .60, .64)
        HT.location.z = .400 - .13 * q
        HT.rotation_euler = (-.05 + .30 * q, .12, 0)
        bu(T, t, lt, b, .05, .95 + .10 * q, .08, z=.03, look=(0, .1), wide=.3 + .6 * q, brow=1. - 1.6 * q, nod=.16 * q + .04 * s, tilt=.06 * s, arms=(lerp(1.5, 2.6, ease(seg(u, .55, .7))), 1.5 + 1.1 * ease(seg(u, .55, .7))), blink=lt - .9)
        cam((lerp(.9, -.5, ease(u)), lerp(-1.4, -2.2, ease(u)), lerp(1.2, 1.5, u)), (.05, 1.0, lerp(1.12, 1.42, ease(u))), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_clock(S, T):
    """In how many hours? The brass countdown fills the picture: 26; Burghi sits on top of it, pushes against the hand of a giant stop watch and is carried along."""
    A.air("dawn21", .8)
    Y.boxes("tl", [(i * .165 + (j % 2) * .08, 1.6, j * .165 - .6, .076, .02, .076) for j in range(26) for i in range(-24, 25)], Y.TILE(), None, .03, 4, .010)
    W_ = K.empty("wt", (0, 1.15, 1.35))
    V.lathe("wt", [(0, 0), (1.0, 0), (1.10, .04), (1.12, .12), (1.05, .15), (1.0, .10)], Y.GOLD(), W_, n=120).rotation_euler.x = PI / 2
    K.prim("cylinder", "wt", A.CREAM(), W_, loc=(0, -.06, 0), rot=(PI / 2, 0, 0), radius=1.0, depth=.03, vertices=120)
    for i in range(26):
        a = PI / 2 - 2 * PI * i / 26
        K.prim("cube", "wt", Y.INK() if i % 2 else Y.RUST(), W_, loc=(.88 * math.cos(a), -.08, .88 * math.sin(a)), rot=(0, -a, 0), scale=(.06 if i % 2 else .09, .008, .012), size=2)
    V.digits("26", Y.RUST(), .62, .02, .008, W_, (0, -.09, -.62))
    HD = K.empty("hd", (0, -.11, 0), W_)
    K.tube("wt", [(0, 0, -.18), (0, 0, .4), (0, 0, .84)], .026, Y.INK(), HD, [1.4, 1.2, .3])
    K.prim("uv_sphere", "wt", Y.GOLD(), W_, loc=(0, -.12, 0), radius=.07, segments=30, ring_count=18)
    b = Y.burghi()
    b.scale = (.55,) * 3
    A.key(1.4, (0, .8, 1.3))

    def anim(t, lt, u):
        a = lerp(-.15, 1.25, ease(seg(u, .3, 1))) + .03 * math.sin(lt * 12)
        HD.rotation_euler.y = a
        p = Vector((math.sin(a - .28) * .46, .78, 1.35 + math.cos(a - .28) * .46 - .42))
        b.location, b.rotation_euler = p, (0, a * .7, -.6)
        C.act(t, T.amp(t, "B"), look=(.7, .3), wide=.8, brow=-.8, tilt=.05 * math.sin(lt * 9), arms=(1.4, 1.5), shake=.6, blink=lt - 1.3)
        cam((lerp(-.7, .55, ease(u)), lerp(-1.9, -1.6, u), lerp(1.0, 1.55, u)), (.05, 1., lerp(1.35, 1.42, u)), 24, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_where(S, T):
    """And where are the engineers? Ziad walks past a row of empty drawing tables with lamps on, warm tea, one spinning stool."""
    O = Y.office(map_=False, clock=None, desk=False, tgt=(0, .5, 1.1))
    z = Y.ziad((0, 0, 0), 0)
    ST = []
    for i, x in enumerate((-2.1, -.75, .75, 2.2)):
        K.prim("cube", "dt", Y.WALN(), None, loc=(x, 2.05, .98), rot=(.55, 0, 0), scale=(.50, .34, .02), size=2, bevel=.01)
        K.prim("cube", "dt", Y.PAPER(), None, loc=(x, 2.03, 1.005), rot=(.55, 0, .04 * (i - 1)), scale=(.40, .26, .003), size=2)
        for s in (-1, 1):
            K.tube("dt", [(x + s * .42, 2.0, 0), (x + s * .42, 2.05, .95)], .022, Y.GOLD())
        K.tube("dt", [(x + .40, 2.25, 1.15), (x + .30, 2.2, 1.55), (x + .05, 1.95, 1.60)], .014, Y.GOLD())
        V.lathe("dt", [(.02, .06), (.10, 0), (.105, -.005), (.02, .03)], Y.GREEN(), None, n=40).location = (x + .05, 1.94, 1.56)
        K.light("POINT", (x + .05, 1.90, 1.48), 26, (1, .72, .36), .06)
        E = K.empty("sto", (x, 1.45, 0))
        K.prim("cylinder", "dt", Y.GREEN(), E, loc=(0, 0, .62), radius=.17, depth=.06, vertices=50, bevel=.02)
        K.prim("cylinder", "dt", Y.GOLD(), E, loc=(0, 0, .30), radius=.022, depth=.6, vertices=20)
        for a in range(4):
            K.tube("dt", [(0, 0, .10), (.20 * math.cos(a * PI / 2), .20 * math.sin(a * PI / 2), .02)], .016, Y.GOLD(), E)
        ST.append(E)
    CAP = Y.kepi(ST[2])
    CAP.location = (0, 0, .65)

    def anim(t, lt, u):
        for i, E in enumerate(ST):
            E.rotation_euler.z = 9 * math.exp(-lt * .5) * (i in (1, 2)) * (1 if i == 1 else -.7) + i
        x = lerp(-1.6, .35, ease(u))
        j = lt * 6.5 * (u < .8)
        z.location, z.rotation_euler = (x, .75, .018 * abs(math.sin(j))), (0, 0, lerp(.95, .15, ease(seg(u, .6, .85))))
        k = ease(seg(u, .55, .75))
        zi(T, t, z, (.46, -.20, 1.16, -.2, .1), (-.46, -.20, 1.16, -.2, .1), k, yaw=lerp(-.7, .3, ease(seg(u, .3, .8))), brows=.6, blink=lt - 1.)
        cam((lerp(-1.6, .9, ease(u)), lerp(-1.9, -2.2, u), lerp(1.55, 1.25, u)), (lerp(-1.1, .25, ease(u)), 1.1, 1.15), 23, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_window(S, T):
    """They jumped from my window. From outside at night: the lit window in the green wall, out of it hangs a rope of knotted plans; rolled papers and one shoe still fall; Burghi leans out with a lantern."""
    A.air("plain", 1.5)
    w = mat("y_br", (.30, .115, .050), .85, bump=.5, bscale=12)
    B = []
    for j in range(40):
        for i in range(-16, 17):
            x, z = i * .30 + (j % 2) * .15, j * .12 - 1.9
            if abs(x) < .92 and .55 < z < 2.35:
                continue
            B.append((x, 1.2, z, .142, .06, .052))
    Y.boxes("bk", B, w, None, .012, 5, .008)
    K.prim("cube", "in", K.pbr("y_in", (1, .60, .22), .6, emit=(1, .48, .12), es=.9), None, loc=(0, 3.0, 1.4), scale=(2.2, .02, 1.6), size=2)
    A.frame([(-.80, 1.12, .60), (.80, 1.12, .60), (.80, 1.12, 2.30), (-.80, 1.12, 2.30), (-.80, 1.12, .60)], .05, Y.GOLD())
    K.prim("cube", "sl", A.CREAM(), None, loc=(0, 1.05, .52), scale=(.98, .20, .05), size=2, bevel=.015)
    b = Y.burghi()
    RP = K.tube("rp", [(.45, 1.0, .60), (.50, .84, .40), (.52, .86, -.3), (.50, .86, -1.1), (.54, .86, -1.9)], .040, Y.PAPER())
    KN = [K.prim("uv_sphere", "rp", Y.PAPER(), None, scale=(.075, .075, .060), segments=24, ring_count=14) for _ in range(5)]
    q = random.Random(4)
    F = [(K.prim("cylinder", "ro", Y.PAPER(), None, radius=.030, depth=.42, vertices=24), q.uniform(-1.4, 1.2), q.uniform(.2, .8), q.uniform(0, 4), q.uniform(-4, 4)) for _ in range(12)]
    A.key(1.2, (0, .8, 1.3))
    K.light("POINT", (0, 1.8, 1.9), 70, (1, .66, .28), .3)

    def anim(t, lt, u):
        sw = .10 * math.sin(lt * 2.6)
        P = [(.45, 1.0, .60), (.50, .84, .40), (.52 + .3 * sw, .86, -.3), (.50 + .7 * sw, .86, -1.1), (.54 + sw, .86, -1.9)]
        A.pts(RP, P)
        for o, i in zip(KN, range(5)):
            a, c = Vector(P[min(i, 3)]), Vector(P[min(i, 3) + 1])
            o.location = a.lerp(c, .55) if i < 4 else c
        for o, x, y, d, r in F:
            o.location = (x, y, 2.6 - ((lt + d) * 1.5) % 5.)
            o.rotation_euler = (r * lt, 1.2 + r * .6 * lt, r)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.18, .98, .12, z=.52, look=(.4 * s, -.9), wide=.6, brow=-.6, nod=.42, tilt=.10 * s, arms=(1.0, 1.7 + .1 * s), blink=lt - 1.5)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.4, -2.0, u), lerp(.0, 1.2, ease(u))), (.05, 1., lerp(1.05, 1.25, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_noodles(S, T):
    """This is not a map, this is a plate of noodles! Ziad twists a fork in the red wool on the wall map; the whole knot turns round the fork and pins pop out."""
    Y.office(map_=False, clock=None, window=False, desk=False, tgt=(0, 1.2, 1.4))
    w, h = 1.35, .85
    E = K.empty("kn", (0, 1.7, 1.55))
    K.prim("cube", "kt", Y.PAPER(), E, scale=(w, .012, h), size=2)
    A.frame([(-w, -.02, -h), (w, -.02, -h), (w, -.02, h), (-w, -.02, h), (-w, -.02, -h)], .045, Y.GOLD(), E)
    q = random.Random(8)
    G = K.empty("kg", (.25, -.05, .02), E)
    WL = []
    for i in range(18):
        P = [(q.uniform(-1.2, 1.0), -.02 - .004 * i, q.uniform(-.75, .7))]
        for _ in range(5):
            a = q.uniform(0, 6.28)
            P.append((.42 * math.cos(a) * q.uniform(.4, 1), -.02 - .005 * i, .36 * math.sin(a) * q.uniform(.4, 1)))
        P.append((q.uniform(-1.2, 1.0), -.02 - .004 * i, q.uniform(-.75, .7)))
        WL.append((K.tube("kt", P, .011, (Y.WOOL(), Y.WOOL(), Y.SAFF(), Y.GREEN())[i % 4], G), P))
    FK = K.empty("fk", (.25, -.10, .02), E)
    K.tube("fk", [(0, -.75, -.10), (0, -.45, -.04), (0, -.16, 0)], .014, Y.GOLD(), FK)
    for x in (-.045, -.015, .015, .045):
        K.tube("fk", [(x * .3, -.17, 0), (x, -.12, 0), (x, .03, 0)], .0075, Y.GOLD(), FK)
    z = Y.ziad((0, 0, 0), 0)
    A.key(.6, (0, 1, 1.5))

    def anim(t, lt, u):
        a = lt * 2.6 * seg(u, .10, .2)
        FK.rotation_euler.y = a
        k = .35 * seg(u, .1, 1)
        for i, (c, P) in enumerate(WL):
            R_ = []
            for x, y, zz in P:
                r = math.hypot(x, zz)
                b_ = -a * math.exp(-r * 1.9) * .55
                q_ = 1 - k * math.exp(-r * 1.0)
                R_.append(((x * math.cos(b_) - zz * math.sin(b_)) * q_, y - .05 * math.exp(-r * 3), (x * math.sin(b_) + zz * math.cos(b_)) * q_))
            A.pts(c, R_)
        z.location, z.rotation_euler = (-.42, .62, 0), (0, 0, 2.35 - 1.6 * ease(seg(u, .5, .68)))
        bpy.context.view_layer.update()
        hd = E.matrix_world @ Vector((.25, -.82, -.10))
        g = A.grip(z, hd + Vector((.03 * math.sin(a), 0, .03 * math.cos(a))), -.2, .8)
        zi(T, t, z, None if u > .5 else g, g if u > .5 else None, 1. if .5 < u else ease(seg(u, 0, .06)), yaw=-.3 + .2 * math.sin(u * 5), brows=.8, blink=lt - 1.8)
        cam((lerp(1.2, .75, ease(u)), lerp(-1.6, -1.3, u), lerp(1.9, 1.5, u)), (lerp(.15, -.05, u), 1.2, lerp(1.52, 1.45, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_advert(S, T):
    """The advertisement: Burghi on a ladder pastes a giant sheet onto the station door, one line with a broom; he sticks to it himself."""
    A.air("plain", 1.5)
    K.prim("cube", "dr", Y.WALN(), None, loc=(0, 1.6, 1.8), scale=(3.4, .08, 2.2), size=2)
    Y.boxes("pn", [(-2.7 + 1.08 * i, 1.5, .55 + 1.25 * j, .44, .03, .52) for i in range(6) for j in range(3)], Y.WALN(), None, 0, 1, .03)
    P, _ = D.picture("job", "s21_job.png", 2.2, .53, None, .0, (.18, 1.40, 1.75))
    K.prim("cube", "jb", Y.PAPER(), None, loc=(.18, 1.43, 1.55), scale=(1.18, .010, .62), size=2)
    D.picture("jk", "s21_ok.png", .01, .01, None, 0, (.18, 1.5, 1.2))
    for i, x in enumerate((-.35, .20, .72)):                                   # three oat flakes as the pay, drawn small
        Y.oat(None, (x, 1.40, 1.20), .10, i, (PI / 2, .3 * i, 0))
    b = Y.burghi()
    BR = K.empty("br", (0, 0, 0))
    K.tube("br", [(0, 0, -.65), (0, 0, .0), (0, 0, .25)], .018, Y.WOOD(), BR)
    K.prim("cube", "br", A.CREAM(), BR, loc=(0, 0, .32), scale=(.17, .035, .07), size=2, bevel=.02)
    for s in (-1, 1):
        K.tube("ld", [(-.95 + s * .20, .95, 0), (-.95 + s * .20, 1.30, 2.6)], .024, Y.GOLD())
    for i in range(8):
        K.tube("ld", [(-1.15, .95 + .044 * i, .2 + .32 * i), (-.75, .95 + .044 * i, .2 + .32 * i)], .015, Y.GOLD())
    K.light("POINT", (-.4, -.2, 2.9), 90, (1, .72, .36), .2)
    A.key(1.7, (0, 1, 1.5))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = seg(u, .0, .8)
        bu(T, t, lt, b, -.86, .93, .55, z=.72, look=(.6, .2), wide=.4, brow=1., tilt=.06 * s, arms=(1.2, 2.0 + .25 * s), blink=lt - 1.6)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        tp = Vector((-.55 + 1.0 * k, 1.30, 1.75 + .22 * s))
        BR.location = hd
        BR.rotation_euler = (tp - hd).to_track_quat("Z", "Y").to_euler()
        P.rotation_euler = (0, .012 * s, 0)
        cam((lerp(1.5, -.2, ease(u)), lerp(-1.9, -2.3, u), lerp(1.0, 1.75, u)), (lerp(.3, -.05, ease(u)), 1.2, lerp(1.5, 1.55, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_pay(S, T):
    """And the pay? A bag of oats! Burghi turns the safe upside down: a moth, a button, and one sack of oat flakes that bursts over his head."""
    Y.office(map_=True, clock=None, window=False, tgt=(0, .5, 1.1))
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)
    SF = K.empty("sf", (.62, 1.7, 0))
    K.prim("cube", "sf", mat("y_sf", (.05, .06, .045), .4, .6), SF, loc=(0, .05, .55), scale=(.42, .36, .55), size=2, bevel=.03)
    K.prim("cube", "sf", A.BLACK(), SF, loc=(0, -.30, .55), scale=(.35, .02, .46), size=2)
    DR = K.empty("sd", (-.38, -.33, .55), SF)
    K.prim("cube", "sf", mat("y_sf", (.05, .06, .045), .4, .6), DR, loc=(.38, 0, 0), scale=(.38, .04, .50), size=2, bevel=.02)
    K.prim("torus", "sf", Y.GOLD(), DR, loc=(.38, -.07, 0), rot=(PI / 2, 0, 0), major_radius=.11, minor_radius=.015)
    SK = V.lathe("sk", [(0, 0), (.17, .01), (.22, .10), (.21, .26), (.12, .36), (.05, .39), (.10, .45), (0, .46)], mat("y_sk", (.50, .33, .15), .95, bump=.7, bscale=50), None, n=60, wave=.0)
    q = random.Random(6)
    FL = [(Y.oat(None, (0, 0, 0), q.uniform(.028, .042), i), q.uniform(-.5, .5), q.uniform(-.5, .25), q.uniform(0, 1.)) for i in range(90)]

    def anim(t, lt, u):
        DR.rotation_euler.z = -1.9
        s = math.sin(lt * 4)
        k = ease(seg(u, .25, .42))
        bu(T, t, lt, b, -.25, .98, .20, z=.03, look=(.0, .5 * k), wide=.4, brow=1. - .8 * k, tilt=.06 * s, nod=-.10 * k, arms=(lerp(1.2, 2.75, k), lerp(1.2, 2.75, k)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        m = (a + c) / 2
        SK.location = m + Vector((0, -.02, .06))
        SK.rotation_euler = (2.6 * ease(seg(u, .45, .56)), 0, .2)
        for o, x, y, d in FL:
            f = lt - .52 * T_len[0] - d * .8
            o.hide_render = f < 0
            zz = m.z + .02 - 2.2 * max(0, f) ** 2
            g = .87 + .010 * (hash((x, y)) % 5) if abs(m.x + x) < 1.05 and m.y + y - .1 < .78 else .02
            o.location = (m.x + x * min(1, .25 + f * 1.6), m.y - .12 + y * min(1, .25 + f * 1.6), max(g, zz))
            o.rotation_euler = (d * 9 + 5 * f, x * 9, y * 9) if zz > g else (d * .3, x * .3, y * 9)
        z.location, z.rotation_euler = (-1.25, 1.05, 0), (0, 0, .75)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), None, ease(seg(u, .02, .12)) * (1 - ease(seg(u, .3, .4))), yaw=.35, brows=.7, blink=lt - .6)
        cam((lerp(-1.1, .7, ease(u)), lerp(-2.2, -1.9, u), lerp(1.5, 1.25, u)), (lerp(-.45, -.15, u), .9, lerp(1.10, 1.22, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    T_len = [T.w(11) * 0 + (T.we(10) + .1) - (T.w(9) - .3)]
    return anim


def s_knock(S, T):
    """Three wet knocks. The door from inside: at every knock yellow drops squeeze through the keyhole and the letter slot; both heroes stare with their backs to us."""
    A.air("plain", 1.3)
    Y.boxes("tl", [(i * .165 + (j % 2) * .08, 2.4, j * .165, .076, .02, .076) for j in range(20) for i in range(-20, 21) if abs(i * .165) > .80 or j > 14], Y.TILE(), None, .03, 4, .010)
    DR = K.empty("do", (0, 2.4, 0))
    K.prim("cube", "do", Y.WALN(), DR, loc=(0, .06, 1.15), scale=(.72, .05, 1.15), size=2, bevel=.02)
    Y.boxes("do", [(-.33, 0, .55, .26, .03, .38), (.33, 0, .55, .26, .03, .38), (-.33, 0, 1.65, .26, .03, .48), (.33, 0, 1.65, .26, .03, .48)], Y.WALN(), DR, 0, 1, .03)
    K.prim("cube", "do", Y.GOLD(), DR, loc=(0, -.02, 1.06), scale=(.16, .02, .045), size=2, bevel=.01)
    K.prim("uv_sphere", "do", Y.GOLD(), DR, loc=(.58, -.06, 1.05), radius=.048, segments=30, ring_count=18)
    DP = [K.prim("uv_sphere", "dp", Y.SLIME(), None, segments=30, ring_count=18) for _ in range(5)]
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)
    K.light("POINT", (0, 1.2, 2.5), 60, (1, .70, .34), .1)
    A.key(1.0, (0, 1.6, 1.2))

    def anim(t, lt, u):
        kn = sum(math.exp(-max(0, u - a) * 26) * (u >= a) for a in (.16, .38, .60))
        DR.location.y = 2.4 - .03 * kn * abs(math.cos(lt * 40))
        n = sum(u >= a for a in (.16, .38, .60))
        for i, o in enumerate(DP):
            a = (.16, .38, .60, .38, .60)[i]
            f = ease(seg(u, a, a + .25))
            r = (.050, .065, .085, .040, .050)[i] * f + 1e-4
            o.location = ((-.10, .02, .12, .56, .60)[i], 2.33 - .02 * f, (1.05, 1.05, 1.05, .93, .93)[i] - .35 * seg(u, a + .1, 1.) ** 1.5 * (i + 1) / 4 - r * .3)
            o.scale = (r, r * .7, r * (1 + .8 * seg(u, a + .1, a + .4)))
        j = .05 * kn
        bu(T, t, lt, b, .62, .75, 2.75, z=.03 + j, look=(0, 0), wide=1., brow=-1, tilt=.05, arms=(.5 + kn, .5 + kn), shake=.4, blink=9)
        z.location, z.rotation_euler = (-.62, .85, .5 * j), (0, 0, PI - .3)
        zi(T, t, z, None, None, 0, yaw=-.15, brows=1., blink=lt - .8)
        cam((lerp(-.5, .25, ease(u)), lerp(-1.9, -.7, ease(u)), lerp(1.7, 1.35, u)), (.05, 2.2, lerp(1.20, 1.06, u)), 24, roll=lerp(-.05, .05, u) + .01 * kn)
        return {}
    return anim


def s_anyone(S, T):
    """And did anybody come? Ziad whispers over his shoulder close to us; behind him Burghi hides under the desk with a lamp shade on his head."""
    Y.office(clock=None, tgt=(0, .5, 1.2))
    z = Y.ziad((0, 0, 0), 0)
    b = Y.burghi()

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.55, -.30, 0), (0, 0, lerp(.9, .25, ease(seg(u, .1, .5))))
        zi(T, t, z, (.22, -.36, 1.38, -1.4, .9), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .06, .3)), yaw=.30, pitch=.04, brows=1., blink=lt - .5)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, .10, .55, .1, z=-.42 + .04 * abs(s), look=(-.5, .3), wide=1., brow=-1, tilt=.05 * s, arms=(.4, .4), shake=.8, blink=9)
        b.location.z = -.02
        b.location.x, b.location.y = .75, 1.05
        cam((lerp(.6, -.1, ease(u)), lerp(-2.1, -1.9, u), lerp(1.35, 1.5, u)), (lerp(-.1, -.25, u), 0, lerp(1.28, 1.36, u)), 25, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_box(S, T):
    """A box came. And the box... breathes! The crate on the desk swells and sinks, light the colour of yolk in its gaps; Burghi lays his ear on it and it lifts him."""
    Y.office(clock=None, tgt=(0, .5, 1.1))
    E, LD = Y.crate(None, (.32, .32, .81), 1.0)
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)
    IN = K.prim("uv_sphere", "gl", K.pbr("y_gw", (1, .55, .02), .5, emit=(1, .50, .02), es=1.4), E, loc=(0, 0, .22), scale=(.30, .25, .20), segments=40, ring_count=24)
    L_ = K.light("POINT", (.32, -.30, 1.0), 20, (1, .66, .10), .2)

    def anim(t, lt, u):
        br = .5 + .5 * math.sin(lt * 3.2)
        n = T.lines[12]["words"][-1]["t0"]
        g = 1 + .6 * seg(t, n - .2, n + .3)
        E.scale = (1.0 * (1 + .07 * br * g), 1.0 * (1 + .05 * br * g), 1.0 * (1 + .11 * br * g))
        LD.rotation_euler.x = -.10 * br * g
        L_.data.energy = 8 + 26 * br * g
        bu(T, t, lt, b, -.42, .55, .95, z=.03 + .05 * br * g, look=(.7, -.1), wide=.6 + .5 * (g > 1.2), brow=-.6, tilt=.24, nod=.05, arms=(1.0, 1.35), blink=lt - 1.1)
        z.location, z.rotation_euler = (1.10, 1.05, 0), (0, 0, -.55)
        zi(T, t, z, (.30, -.30, 1.20, -.8, .6), (-.30, -.30, 1.20, -.8, .6), ease(seg(u, .45, .6)), yaw=-.35, pitch=.10, brows=1., blink=lt - 2.)
        cam((lerp(1.1, -.3, ease(u)), lerp(-1.9, -1.55, u), lerp(1.55, 1.20, u)), (.05, .45, lerp(1.10, 1.12, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim
