"""FILM 26, scene 1: night. Somebody in the house hums, and only one robot cannot sleep. The house is the Earth."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
    import island as N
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
SOURCES = [(5, 5, "UCL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_house)), dict(t0=max(1.1, w(0) - .9), f=live(s_wake)), dict(t0=w(1) - .3, f=live(s_sleepy)), dict(t0=w(2) - .3, f=live(s_pipe)), dict(t0=w(3) - .3, f=live(s_what)), dict(t0=w(4) - .3, f=live(s_floor)), dict(t0=w(5) - .3, f=live(s_glass)),
            dict(t0=w(6) - .3, f=live(s_how)), dict(t0=w(7) - .3, f=live(s_screws)), dict(t0=w(8) - .3, f=live(s_letter)), dict(t0=w(9) - .3, f=live(s_globe))]


def tower(seed=1):
    """The crooked house from outside: seven floors, each a little askew, one lit window that is ours (floor 4)."""
    q = random.Random(seed)
    E = K.empty("twr", (0, 6, -1.2))
    z, x = 0, 0
    P = []
    for i in range(7):
        w, h = q.uniform(1.15, 1.5), q.uniform(1.0, 1.25)
        x += q.uniform(-.28, .28)
        e = K.empty("flr", (x, 0, z), E)
        e.rotation_euler.y = q.uniform(-.06, .06)
        c = ((.26, .105, .040), (.19, .17, .065), (.34, .19, .060), (.055, .14, .095))[i % 4]
        K.prim("cube", "tw", mat("n_tw%d" % (i % 4), c, .9, bump=.9, bscale=8), e, loc=(0, 0, h / 2), scale=(w, .9, h / 2), size=2, bevel=.03)
        K.prim("cube", "tw", O.WOOD(2), e, loc=(0, 0, h), scale=(w + .10, 1.0, .05), size=2, bevel=.02)
        for j in range(3):
            lit = i == 4 and j == 1
            wx = (j - 1) * w * .62
            K.prim("cube", "tw", O.AMB(2.6) if lit else (O.AMB(.12) if q.random() < .25 else K.pbr("n_dkw", (.010, .030, .026), .15, coat=1.)), e, loc=(wx, -.91, h * .55), scale=(.17, .02, .27), size=2, bevel=.01)
            for a, b in ((.21, .02), (.02, .31)):
                K.prim("cube", "tw", G.IVOR(), e, loc=(wx, -.935, h * .55), scale=(a, .012, b), size=2)
            K.prim("cube", "tw", O.WOOD(1), e, loc=(wx, -.98, h * .55 - .31), scale=(.24, .06, .022), size=2, bevel=.006)
            if lit:
                P.append(E.location + Vector((x + wx, -1.0, z + h * .55)))
        K.tube("tw", [(w * .9, -.95, 0), (w * .9 + .05, -.97, h * .5), (w * .9 - .1, -.95, h)], .035, G.COP(), e)
        z += h
    for s in (-1, 1):
        K.prim("cube", "tw", G.RUST(), E, loc=(x + s * .62, 0, z + .42), rot=(0, s * .72, 0), scale=(.95, 1.1, .05), size=2, bevel=.02)
    K.prim("cube", "tw", O.WOOD(2), E, loc=(x + .75, .2, z + .75), rot=(0, .10, 0), scale=(.16, .16, .55), size=2, bevel=.02)
    return E, P[0], z


def s_house(S, T):
    """A tall crooked house in the night, all its windows dark but one. Its pipes tremble a little."""
    A.air("night26", 1.0, (0, 6, 3))
    st = O.stars(700, 260, up=True)
    E, p, z = tower(3)
    K.prim("uv_sphere", "mo", K.pbr("n_mo", (.9, .74, .40), .8, emit=(1, .72, .30), es=1.1, bump=.6, bscale=9), None, loc=(-7, 26, 11), radius=1.5, segments=60, ring_count=40)
    K.prim("cylinder", "gr", G.OLIV(), None, loc=(0, 8, -1.45), radius=16, depth=.5, vertices=120)
    K.light("POINT", p + Vector((0, -.5, 0)), 40, (1, .62, .24), .2)
    K.light("AREA", (-5, -4, 7), 700, (.62, 1, .70), 3, (0, 6, 3)).visible_glossy = False
    K.light("AREA", (5, 0, 3), 260, (1, .70, .36), 2, (0, 6, 3)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        E.rotation_euler.y = .004 * math.sin(33 * t)
        q = Vector((lerp(-2.6, p.x + .15, ease(u)), lerp(-5.5, 2.2, ease(u)), lerp(.4, p.z + .1, ease(u))))
        cam(q, (lerp(0, p.x, ease(u)), 5, lerp(3.4, p.z, ease(u))), lerp(24, 30, u), roll=lerp(-.08, .03, u))
        return {}
    return anim


def bedroom(k=1., seed=1):
    f = G.flat((.105, .125, .042), 0, 2.6, 10, k, seed, window=(1.75, 1.75), lamps=((-1.55, 1.2, 2.45),))
    return f


def s_wake(S, T):
    """Burghi shoots up in his brass bed, the patchwork flies, the cap stands on end: Ziad! Are you asleep?"""
    f = bedroom()
    B, bl = G.bed((-.1, 1.25, 0), 0, 1.0)
    b = G.burghi()
    G.glass((1.05, 1.1, .62), 1.2)
    K.prim("cylinder", "nt", O.WOOD(1), None, loc=(1.05, 1.1, .59), radius=.28, depth=.05, vertices=50, bevel=.01)
    K.tube("nt", [(1.05, 1.1, 0), (1.05, 1.1, .58)], .04, O.WOOD(1), None)

    def anim(t, lt, u):
        f(t, 1.)
        k = ease(seg(u, .10, .26))
        bl(t, 1 - .75 * k, .20 * (1 - k))
        bu(T, t, lt, b, -.1, lerp(1.7, 1.45, k), .10 * math.sin(3 * lt), z=lerp(.02, .38, k) + .05 * math.sin(PI * min(1, seg(u, .10, .40))), look=(.5 * math.sin(2.2 * lt), .1), wide=lerp(-.5, 1, k), brow=-.5, tilt=.10 * math.sin(4 * lt) * k, nod=lerp(-.9, 0, k), arms=(1.2 + 1.2 * k, 1.2 + 1.2 * k), blink=9)
        cam((lerp(1.0, .35, u), lerp(-1.75, -1.35, u), lerp(1.75, 1.55, u)), (lerp(.05, -.05, u), 1.4, lerp(1.0, 1.28, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_sleepy(S, T):
    """I was asleep. Ziad in the open door, blanket round the shoulders, one eye open, a candle in the hand."""
    f = G.flat((.105, .125, .042), 0, 2.6, 10, .8, 2, lamps=())
    D = G.Door((.05, 2.45, 0), (.07, .16, .10))
    D.set(1.)
    z = G.ziad()
    ca = K.empty("cdl", (0, 0, 0))
    V.lathe("cd", [(0, 0), (.07, 0), (.085, .02), (.03, .025), (.028, .05), (0, .05)], O.BRASS(), ca, n=40)
    K.prim("cylinder", "cd", O.IVOR(), ca, loc=(0, 0, .11), radius=.020, depth=.13, vertices=24)
    fl = K.prim("uv_sphere", "cd", O.AMB(6.), ca, loc=(0, 0, .205), scale=(.010, .010, .026), segments=18, ring_count=12)
    l = K.light("POINT", (0, -.04, .24), 26, (1, .60, .24), .05, None, ca)

    def anim(t, lt, u):
        f(t, .6)
        l.data.energy = 26 * (1 + .08 * math.sin(13 * t))
        fl.scale.z = .026 * (1 + .15 * math.sin(11 * t))
        z.location, z.rotation_euler = (0, 1.35, 0), (0, 0, .05)
        P = Vector((-.30, .98, 1.13 + .01 * math.sin(2 * lt)))
        zi(T, t, z, None, A.grip(z, P, -.2, .8), 1, yaw=.10, pitch=.10, brows=-.2, lids=lerp(.75, .35, u), tilt=.14 + .05 * math.sin(1.3 * lt), blink=lt - 1.0)
        ca.location = P + Vector((0, -.03, .02))
        cam((lerp(-.55, .10, u), lerp(-1.15, -.75, u), lerp(1.45, 1.40, u)), (-.02, 1.35, 1.36), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_pipe(S, T):
    """Our neighbour hums! He never stops, day or night! Burghi clings to the copper pipe with both claws, his ear on it; the pipe shakes him."""
    f = G.flat((.105, .125, .042), 0, 2.6, 10, 1., 3, pipe=6)
    b = G.burghi()
    K.tube("pp", [(.30, 1.05, 0), (.30, 1.05, 1.0), (.30, 1.05, 3.2)], .055, G.COP(), None)
    for z_ in (.35, 1.75, 2.4):
        K.prim("uv_sphere", "pp", O.BRASS(), None, loc=(.30, 1.05, z_), scale=(.095, .095, .10), segments=30, ring_count=18)

    def anim(t, lt, u):
        f(t, 1.4)
        s = .012 * math.sin(37 * t)
        bu(T, t, lt, b, -.30 + s, .95, .35, z=.12 + .05 * abs(math.sin(2.5 * lt)), look=(.75, .25 * math.sin(3 * lt)), wide=.5, brow=-.9, tilt=.24 + .5 * s, arms=(2.0, 1.75 + .2 * math.sin(9 * lt)), blink=lt - .9)
        cam((lerp(-.75, -.05, u), lerp(-1.25, -.85, u), lerp(.95, 1.30, u)), (-.02, .95, 1.15), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_what(S, T):
    """What neighbour? I hear nothing. Ziad holds a tea glass to the wall and his ear to the glass."""
    f = G.flat((.30, .115, .030), 1, 1.55, 10, 1., 4, lamps=((-.9, .3, 2.45),), pipe=3)
    z = G.ziad()
    GL = K.empty("tgl", (.34, 1.38, 1.54))
    GL.rotation_euler = (PI / 2, 0, 0)
    X.thin(V.lathe("tg", [(0, .002), (.036, .002), (.040, .12), (.043, .125)], K.pbr("n_gg", (.95, 1, .95), .02, coat=1., alpha=.2), GL, n=50))

    def anim(t, lt, u):
        f(t, .3)
        z.location, z.rotation_euler = (.12, 1.10, 0), (0, 0, .85)
        GL.location = (.335, 1.52, 1.50)
        zi(T, t, z, A.grip(z, Vector((.335, 1.40, 1.47)), .2, .9), None, 1, yaw=-.75, pitch=.02, brows=.4, lids=.2, tilt=-.10, blink=lt - .7)
        cam((lerp(-1.05, -.45, u), lerp(-.75, -.55, u), lerp(1.30, 1.48, u)), (.12, 1.15, 1.42), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_floor(S, T):
    """Put your ear to the floor. And now? Burghi lies with his head on the parquet, the cap has slipped over one eye."""
    f = bedroom(1., 5)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, 1.)
        b_ = .05 * math.sin(2.6 * lt)
        bu(T, t, lt, b, -.35, .75, .30, z=.0, look=(.2 + .6 * math.sin(2 * lt), -.2), wide=.4, brow=.6, arms=(1.0, 2.2 + .2 * math.sin(7 * lt)), blink=lt - 1.1)
        b.rotation_euler = (0, 1.42 + b_, .35)
        b.location = (-.62, .75, .30)
        cam((lerp(.75, .10, u), lerp(-1.25, -.95, u), lerp(.55, .28, u)), (lerp(.12, .20, u), .75, .30), 21, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_glass(S, T):
    """Nothing. This sound is lower than any ear can hear. But the water in the glass draws rings, again and again; behind it, large and bent, Ziad's face."""
    f = G.flat((.105, .125, .042), 0, 3.4, 10, .9, 6, lamps=((.9, 2.2, 2.3),))
    K.prim("cylinder", "tb", O.WOOD(1), None, loc=(0, .35, .97), radius=.75, depth=.05, vertices=90, bevel=.012)
    g_, L_ = G.glass((.17, .10, 1.0), 1.25)
    K.light("AREA", (-.8, -.3, 1.7), 9, (1, .80, .48), .4, (.17, .10, 1.1)).visible_glossy = True
    z = G.ziad()

    def anim(t, lt, u):
        f(t, .6)
        g_.location.x = .17 + .0012 * math.sin(47 * t)
        L_.set(t, 0, .035 * (.5 + .5 * math.sin(2.1 * t)) + .008)
        z.location, z.rotation_euler = (-.16, 1.30, -.30), (0, 0, .10)
        zi(T, t, z, None, None, 1, yaw=.15, pitch=.22, brows=.5, lids=.1, lean=.25, blink=lt - 1.4)
        cam((lerp(.42, .10, u), lerp(-.62, -.42, u), lerp(1.42, 1.30, u)), (.06, .45, lerp(1.19, 1.17, u)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_how(S, T):
    """Then how did I find out? Burghi upright again, a claw on his chest; the cap swings; he looks down at himself."""
    f = bedroom(1., 7)
    b = G.burghi()

    def anim(t, lt, u):
        f(t, .8)
        bu(T, t, lt, b, .15, .75, -.20, z=.05, look=(lerp(-.5, .0, u), lerp(.1, -.8, ease(seg(u, .5, .7)))), wide=.6, brow=.3, tilt=.12 * math.sin(2 * lt), nod=.16 * ease(seg(u, .5, .7)), arms=(1.6, 1.5 + .2 * math.sin(6 * lt)), blink=lt - .6)
        cam((lerp(-.75, -.20, u), lerp(-.95, -.70, u), lerp(1.15, 1.30, u)), (.12, .75, 1.22), 23, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_screws(S, T):
    """Your screws tremble. A row of loose screws on Burghi's belly plate, from very near: each one turns a little out of its hole and dances."""
    A.air("night26", .9, (0, 0, 1))
    pl = mat("n_tl", (.022, .36, .30), .32, coat=.7, bump=.1, bscale=20)
    K.mesh("bp", [(3 * (i / 39 - .5), .35 * (3 * (i / 39 - .5) / 1.5) ** 2 + .35 * (2 * (j / 29 - .5) / 1.) ** 2, 2 * (j / 29 - .5) + 1) for j in range(30) for i in range(40)], [(j * 40 + i, j * 40 + i + 1, (j + 1) * 40 + i + 1, (j + 1) * 40 + i) for j in range(29) for i in range(39)], pl, None)
    K.tube("bp", [(-1.6, .42, .36), (-.8, .16, .30), (0, .10, .28), (.8, .16, .30), (1.6, .42, .36)], .045, O.EMER(), None)
    SC = []
    for i in range(11):
        r_ = i % 2
        x, z = -1.0 + .2 * i, 1.22 if r_ else .82
        E = K.empty("scr", (x, .35 * (x / 1.5) ** 2 + .35 * (z - 1) ** 2, z))
        E.rotation_euler.x = PI / 2
        K.prim("cylinder", "sc", O.BRASS(), E, loc=(0, 0, -.06), radius=.034, depth=.30, vertices=30)
        for j in range(7):
            K.prim("torus", "sc", O.BRASS(), E, loc=(0, 0, .06 - .032 * j), rot=(.12, 0, 0), major_radius=.036, minor_radius=.007, major_segments=30)
        V.lathe("sc", [(0, .15), (.055, .145), (.085, .115), (.088, .085), (.03, .08)], O.GOLD(), E, n=50)
        K.prim("cube", "sc", O.DARK(), E, loc=(0, 0, .142), scale=(.062, .010, .014), size=2)
        SC.append((E, x, z, i))
    O.key(1.2, (0, 0, 1.0))
    K.light("AREA", (0, -1.6, 2.2), 30, (1, .80, .48), .8, (0, 0, 1)).visible_glossy = True

    def anim(t, lt, u):
        for E, x, z, i in SC:
            k = .5 + .5 * math.sin(1.7 * lt + 1.9 * i)
            E.location.y = .35 * (x / 1.5) ** 2 + .35 * (z - 1) ** 2 - .10 * k
            E.location.x = x + .004 * math.sin(51 * t + i)
            E.location.z = z + .004 * math.sin(57 * t + 2 * i)
            E.rotation_euler = (PI / 2 + .02 * math.sin(49 * t + i), .5 * i + 2.6 * k, 0)
        cam((lerp(-.75, .45, u), lerp(-1.10, -.85, u), lerp(.80, 1.22, u)), (lerp(-.30, .25, u), .05, 1.02), 26, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_letter(S, T):
    """I shall write a complaint to the owner of the building! A paper that runs from the desk through the whole room; he writes with a pencil as long as himself."""
    f = bedroom(1., 8)
    b = G.burghi()
    K.prim("cube", "dk", O.WOOD(1), None, loc=(.10, .30, .74), scale=(.62, .30, .03), size=2, bevel=.01)
    for x in (-.42, .62):
        K.prim("cube", "dk", O.WOOD(1), None, loc=(x, .30, .36), scale=(.03, .26, .36), size=2, bevel=.008)
    F_ = O.Form(.42, 90)
    PE = K.prim("cylinder", "pe", mat("o_pe", (.80, .30, .03), .4, coat=.6), None, radius=.020, depth=.62, vertices=6)

    def anim(t, lt, u):
        f(t, .8)
        L_ = lerp(.35, 1.0, ease(u))
        def P(v):
            s = v * L_
            if s < .2:
                return (.05, .56 - 2.9 * s, .775)
            else:
                q = (s - .2) / .8
                return (.05 + 1.1 * q ** 2 + .16 * math.sin(6 * q), -.02 - .35 * math.sin(min(PI, 3.2 * q)) - .5 * q, max(.02, .775 - 1.9 * q + .10 * math.sin(9 * q) * q) + .03 * math.sin(8 * q - 3 * t) * q)
        F_.set(P)
        a = 11 * lt
        bu(T, t, lt, b, -.12, .95, .02, z=.10, look=(-.2 + .3 * math.sin(a), -.7), wide=.0, brow=-1, tilt=.05 * math.sin(a), nod=.12, arms=(1.55 + .10 * math.sin(a), 1.2), blink=lt - 1.0)
        bpy.context.view_layer.update()
        c = O.claw(-1)
        PE.location, PE.rotation_euler = c + Vector((.02, -.05, .12)), (.35, -.35 + .10 * math.sin(a), 0)
        cam((lerp(.95, .40, u), lerp(-1.65, -1.40, u), lerp(1.55, 1.40, u)), (.10, .5, lerp(.90, .98, u)), 20, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_globe(S, T):
    """Burghi... this building is the Earth. The camera falls back from a small lit window: the house has bent round into a ball, full of doors, windows and chimneys, in the middle of the stars."""
    O.space()
    st = O.stars(900, 262)
    E = G.doorglobe((0, 5, 0), 1.6, n=60)
    O.key(1.3, (0, 4, 0))
    K.light("AREA", (-4, -1, 3), 380, (1, .82, .52), 1.5, (0, 5, 0)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        E.rotation_euler = (.35, 0, .3 + .35 * lt)
        E.location.x = .010 * math.sin(35 * t)
        k = ease(u)
        cam((lerp(.35, -.9, k), lerp(2.3, -2.6, k), lerp(.25, .9, k)), (lerp(.1, 0, k), 5, 0), lerp(26, 24, k), roll=lerp(.25, -.05, k))
        return {}
    return anim
