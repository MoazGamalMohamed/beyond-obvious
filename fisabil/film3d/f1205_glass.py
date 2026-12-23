"""FILM 12, scene 5: HD 189733 b. The glass comes from the right.

Lines: 0 B how lovely! And why is it blue? | 1 Z the dust of its sky throws the blue light back | 2 B and where is the rain then? | 3 Z it is coming. From the right side | 4 B Ziad! It is raining glass! | 5 Z in this air there is dust like sand. And the heat makes glass of it | (the glass comes) |
6 B and how fast is the wind? | 7 Z eight thousand kilometres an hour! | 8 B my umbrella has become a sieve! | 9 Z and if it were upside down? | 10 B it would be a sieve upside down! | 11 Z then our customer is not here | 12 B neither are we! Let us go!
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
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_storm", "s_wind", "s_go")
SOURCES = [(1, 1, "NASA"), (4, 5, "NASA"), (7, 7, "Johns Hopkins University")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_lovely)), dict(t0=w(1) - .3, f=live(s_dust)), dict(t0=w(2) - .3, f=live(s_where)), dict(t0=w(3) - .3, f=live(s_coming)), dict(t0=w(4) - .3, f=live(s_storm)), dict(t0=w(5) - .3, f=live(s_grain)), dict(t0=T.we(5) + .2, f=live(s_hide)),
            dict(t0=w(6) - .3, f=live(s_speed)), dict(t0=w(7) - .3, f=live(s_wind)), dict(t0=w(8) - .3, f=live(s_sieve)), dict(t0=w(9) - .3, f=live(s_if)), dict(t0=w(10) - .3, f=live(s_flip)), dict(t0=w(11) - .3, f=live(s_nothere)), dict(t0=w(12) - .3, f=live(s_go))]


def blue(k=1., seed=0, far=True, key=(-2.4, -3.6, 2.6)):
    """The air of the blue world: cobalt haze with a pale teal light low down, banks of cloud."""
    K.world((.012, .055, .11), 1)
    G.H_.gradient((0, 60, -24), (330, 150), [(0, (.01, .08, .16)), (.24, (.10, .42, .56)), (.34, (.03, .20, .38)), (.55, (.010, .07, .19)), (1, (.003, .02, .07))], 1.)
    K.light("SUN", (0, 0, 9), 2.6 * k, (.75, .95, 1.), .03, None).rotation_euler = (-.7, -.8, 0)
    K.light("AREA", key, 125 * k, (1, .86, .62), 1.6, (0, 0, 1.2)).visible_glossy = False
    return R.clouds(((.008, .07, .18), (.26, .62, .74)), glow=.25, seed=seed, y=(7, 12, 19, 30), z=(-1.8, -1.6, -1.2, -.6), a=(.6, .9, 1.4, 2.2)) if far else []


def cushion(x=0, y=0, seed=1):
    """A small cloud he stands on."""
    m = K.pbr("cus", (.24, .54, .66), .95, bump=.6, bscale=3, sss=.3)
    q = random.Random(seed)
    E = K.empty("cus", (x, y, 0))
    for i in range(11):
        a = i * 2.4
        r = .75 * (i / 11) ** .5
        s = q.uniform(.30, .46)
        K.prim("ico_sphere", "cu", m, E, loc=(1.3 * r * math.cos(a), .8 * r * math.sin(a), -.36 - .12 * r), scale=(s * 1.3, s, s * .8), subdivisions=4)
    return E


def s_lovely(S, T):
    """How lovely! And why is it blue? The umbrella ship sinks between towers of cobalt cloud; on a small cloud of his own rolls the salesman, his new umbrella over his shoulder, a tourist in a dream."""
    CL = blue(1., 0)
    H = R.Ship((2.6, 5.5, .6), .62)
    b = R.burghi()
    E = cushion()
    U = R.Um(1)

    def anim(t, lt, u):
        R.drift(CL, t, .25)
        H.set(t)
        H.E.location.z = lerp(3.6, .5, ease(seg(u, 0, .8)))
        s = T.amp(t, "B")
        z0 = .05 * math.sin(lt * 1.8)
        x = lerp(-1.3, -.35, ease(u))
        E.location = (x, 0, z0)
        place(b, x, 0, z0, .25 + .2 * math.sin(lt * 1.7))
        C.act(t, s, look=(.3 * math.sin(lt * 2), .4), wide=.6, brow=.9, tilt=.10 * math.sin(lt * 3), nod=-.08, arms=(1.4, 1.9), blink=lt - 1.4)
        R.hold(b, U.E, 1, rot=(.35, -.2, lt * 1.6))
        cam((lerp(-1.6, .7, ease(u)), lerp(-4.2, -3.6, u), lerp(1.0, 1.5, u)), (lerp(-.4, .1, u), 0, lerp(1.5, 1.25, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_dust(S, T):
    """The dust of its sky throws the blue light back. In the bubble, Ziad's hand; before it a swarm of fine grains; warm light flies through, the blue bounces off every way."""
    CL = blue(1., 2)
    H = R.Ship((0, 0, 0))
    z = R.ziad((-.42, -.20, 0), .3)
    q = np.random.default_rng(3)
    n = 34
    G0 = np.stack([q.uniform(.15, 1.15, n), q.uniform(-1.0, -.55, n), q.uniform(.95, 1.75, n)], 1)
    GR = W.Dots(n, (.70, .52, .28), .12, "gr")
    WA = W.Dots(120, (1, .58, .12), 3., "wa")
    BU = W.Dots(150, (.06, .48, .82), 3.2, "bu")
    w0, i1, d1 = q.uniform(0, 1, (120, 3)), q.integers(0, n, 150), q.normal(0, 1, (150, 3))
    d1 /= np.linalg.norm(d1, axis=1)[:, None]
    p1 = q.uniform(0, 1, 150)

    def anim(t, lt, u):
        R.drift(CL, t, .3)
        H.set(t)
        hands(z, HANG, ((.52, -.30, 1.05, 1., .8), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, .0, .4)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.0)
        S3.wear(z)
        P = G0 + .03 * np.sin(lt * 1.3 + np.arange(n)[:, None] + np.array((0, 1, 2)))
        GR.set(P, .030)
        x = (w0[:, 0] - lt * .55) % 1
        WA.set(np.stack([-1.2 + 3.2 * x, -1.0 + .45 * w0[:, 1], .95 + .8 * w0[:, 2] + .25 * x], 1), .009)
        s = (p1 + lt * .9) % 1
        BU.set(P[i1] + d1 * (.03 + .55 * s)[:, None], .012 * (1 - s))
        cam((lerp(1.3, .1, ease(u)), lerp(-2.9, -2.6, u), lerp(1.2, 1.5, u)), (.25, -.3, 1.32), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_where(S, T):
    """And where is the rain then? Umbrella open, a claw held out flat for the first drop, he looks up; nothing; behind him, right at the edge of the picture, something glitters."""
    CL = blue(.95, 4)
    b = R.burghi()
    E = cushion(0, 0, 2)
    U = R.Um(1)
    SP = R.Shards(90, ((3.5, 9), (7, 13), (.5, 4)), (.80, .98, 1.), 1.6, (.03, .07), 3, "far", 1., .2)

    def anim(t, lt, u):
        R.drift(CL, t, .4)
        s = T.amp(t, "B")
        place(b, 0, 0, .04 * math.sin(lt * 2), .15)
        E.location.z = .04 * math.sin(lt * 2)
        C.act(t, s, look=(-.2, .9), wide=.4, brow=.2, nod=-.18, arms=(2.0, 1.6), tilt=-.08, blink=lt - 1.0)
        R.hold(b, U.E, 1, rot=(.0, .12, lt * .8))
        SP.set(t, 2.5, (-1, -.2, 0), seg(u, .25, .8))
        cam((lerp(-1.2, -.4, ease(u)), lerp(-3.1, -2.8, u), lerp(1.0, 1.25, u)), (.15, 0, 1.32), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_coming(S, T):
    """It is coming. From the right side. Ziad, behind the bubble, does not look up at all; he points sideways; and from there a white wall of sparks grows over the clouds."""
    CL = blue(1., 6)
    H = R.Ship((-.6, 0, 0))
    z = R.ziad((-.25, -.35, 0), .25)
    SP = R.Shards(700, ((4, 16), (4, 16), (-1, 6)), (.85, .99, 1.), 1.8, (.05, .13), 5, "wal", 1., .16)

    def anim(t, lt, u):
        R.drift(CL, t, .6)
        H.set(t)
        k = ease(seg(lt, .15, .55))
        hands(z, HANG, ((.72, -.10, 1.32, .0, .1), (-.36, -.10, 1.0, .2, .5)), k)
        K.face(z, brows=lerp(0, -.4, k), jaw=T.amp(t, "Z"), yaw=lerp(-.1, .55, k), blink=lt - .9)
        S3.wear(z)
        SP.o.location = (lerp(4, -2.5, ease(u)), 0, 0)
        SP.set(t, 7, (-1, -.15, -.03), seg(u, .05, .5))
        cam((lerp(-1.7, -.6, ease(u)), lerp(-3.2, -3.5, u), lerp(1.3, 1.2, u)), (lerp(.0, .9, ease(u)), 0, 1.35), 21, roll=lerp(-.04, .08, u))
        return {}
    return anim


GLASS = dict(col=(.62, .94, .98), es=.55, size=(.05, .15), alpha=.8, thin=.17)


def s_storm(S, T):
    """Ziad! It is raining glass! Everything lies on its side: the storm of splinters comes in flat from the right, the umbrella held against it like a shield, he pushed backwards over his cloud."""
    CL = blue(1., 1)
    b = R.burghi()
    E = cushion(0, 0, 3)
    U = R.Um(1, holes=5, seed=2)
    A = R.Shards(520, ((-5, 6), (-1.6, 5), (-.6, 4)), seed=2, name="gl", **GLASS)
    BIG = R.Shards(26, ((-4, 5), (-2.6, -1.2), (.2, 2.4)), (.70, .97, 1), .4, (.10, .22), 6, "gb", .55, .2)

    def anim(t, lt, u):
        R.drift(CL, t, 1.5)
        s = T.amp(t, "B")
        j = .03 * math.sin(t * 37)
        x = lerp(.25, -.45, ease(u))
        place(b, x, 0, .05 + j, 1.05)
        b.rotation_euler.x, b.rotation_euler.y = -.10, -.16 + j
        E.location.x = x
        C.act(t, s, look=(.4, 0), wide=1., brow=-1., yaw=-.5, tilt=-.1, arms=(1.9, 1.7), blink=9, shake=.9)
        U.E.location, U.E.rotation_euler = (x + .30, -.28, 1.00 + j), (0, 1.40 + j, t * 2)
        U.set(1., .12 + .10 * math.sin(t * 13))
        A.set(t, 13, (-1, -.05, -.07))
        BIG.set(t, 15, (-1, 0, -.04))
        cam((lerp(-.9, .3, ease(u)), lerp(-3.7, -3.1, u), lerp(1.0, 1.3, u)), (.05, 0, 1.18), 22, roll=lerp(.10, -.08, u) + .4 * j)
        return {}
    return anim


def s_grain(S, T):
    """In this air there is dust like sand. And the heat makes glass of it. Seen through a lens: brown grains swim in; they begin to glow, melt, run together, and become a clear blade that flies away."""
    K.world((.010, .05, .10), 1)
    G.H_.gradient((0, 20, -26), (110, 60), [(0, (.01, .10, .20)), (.4, (.05, .26, .42)), (1, (.004, .03, .10))], 1.)
    K.light("AREA", (-2, -3, 3), 130, (1, .88, .66), 1.6, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (2.5, 1.5, -1.5), 90, (.3, .85, 1.), 1.6, (0, 0, 0)).visible_glossy = False
    q = random.Random(2)
    ho = K.pbr("hot", (.40, .20, .07), .8, bump=.6, bscale=7, col2=(.36, .20, .08), cscale=3, emit=(1, .30, .03), es=.0)
    hi = ho.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    P = []
    for i in range(22):
        a, r = i * 2.4, .16 * (i + .5) ** .5
        o = R.rock(None, .17, i, sub=4)
        o.data.materials[0] = ho
        P.append((o, Vector((r * math.cos(a) * 1.5, q.uniform(-.2, .2), r * math.sin(a))), Vector((q.uniform(-4, 4), q.uniform(-1, 3), q.uniform(-3, 3))), q.random()))
    gm = K.pbr("gls", (.75, .97, .98), .02, coat=1., alpha=.42, emit=(.25, .75, .85), es=.35)
    v = [(-1.35, 0, -.10), (1.45, 0, .06), (.35, -.16, .34), (.25, -.16, -.36), (.30, .16, .02), (-.5, -.12, .10)]
    f = [(0, 5, 3), (0, 2, 5), (5, 2, 3), (2, 1, 3), (0, 4, 2), (4, 1, 2), (0, 3, 4), (3, 1, 4)]
    BL = K.mesh("bla", v, f, gm, None, smooth=False)
    BL.modifiers.new("b", "BEVEL").width = .012
    d = T.we(5) - T.w(5) + .4
    m = T.w(5, 6) - T.w(5) + .3 if len(T.lines[5]["words"]) > 6 else d * .6

    def anim(t, lt, u):
        k = ease(seg(lt, .0, m * .85))
        h = ease(seg(lt, m * .8, m + .5))
        g = ease(seg(lt, m + .45, m + .8))
        hi.default_value = 1.1 * h
        for o, p, a, r in P:
            o.location = a.lerp(p, k) * (1 - .25 * h) + Vector((0, 0, .02 * math.sin(lt * 3 + r * 6)))
            o.rotation_euler = (lt * (1 - k) * 2 + r * 6, lt * r, 0)
            o.scale = (max(.001, 1 - g),) * 3
        fly = seg(lt, d - .55, d)
        BL.scale = (max(.001, g),) * 3
        BL.location = (-9 * fly ** 2, -.3 * fly, .1)
        BL.rotation_euler = (lt * 1.2, .15 * math.sin(lt * 2), .1)
        cam((lerp(.9, -.6, ease(u)), lerp(-3.6, -3.1, u), lerp(.6, .1, u)), (0, 0, 0), 26, roll=lerp(-.2, .1, u))
        return {}
    return anim


def s_hide(S, T):
    """Not a word: the storm sings; he crouches behind an umbrella full of holes, and through every hole a ray and a splinter come."""
    CL = blue(1., 3)
    b = R.burghi()
    cushion(0, 0, 4)
    U = R.Um(1, .74, .86, holes=16, seed=5)
    A = R.Shards(620, ((-5, 6), (-1.0, 5), (-.6, 4)), seed=8, name="gl", **GLASS)

    def anim(t, lt, u):
        R.drift(CL, t, 1.5)
        j = .03 * math.sin(t * 41)
        place(b, -.35, 0, -.05 + j, .5)
        C.act(t, 0, look=(.9 * (1 if lt % .9 < .45 else -1), .2), wide=1., brow=-1., tilt=-.15, nod=.10, arms=(2.2, 2.2), blink=lt - .7, shake=1.)
        U.E.location, U.E.rotation_euler = (-.05, -.25, 1.05 + j), (0, 1.35 + j, t * 3)
        A.set(t, 14, (-1, -.05, -.05))
        cam((lerp(1.5, .9, ease(u)), lerp(-2.6, -2.3, u), lerp(1.7, 1.5, u)), (-.10, 0, 1.18), 21, roll=lerp(-.12, .06, u) + .3 * j)
        return {}
    return anim


def s_speed(S, T):
    """And how fast is the wind? The boater has flown off to the end of its string; he holds up a little toy windmill; at the question its wheel comes off and is gone."""
    CL = blue(1., 5)
    b = R.burghi()
    cushion(0, 0, 5)
    HT = bpy.data.objects["boater"]
    p0 = HT.location.copy()
    ST = [K.tube("sr", [(0, 0, 0), (-.4, 0, .1), (-.9, 0, .2)], .006, R.INK())]
    WM = K.empty("wm", (0, 0, 0))
    K.tube("wm", [(0, 0, -.1), (0, 0, .34)], .010, R.WOOD(), WM)
    WH = K.empty("ww", (0, 0, 0))
    for i in range(6):
        a = i * PI / 3
        K.mesh("ww", [(0, 0, 0), (.20 * math.cos(a), 0, .20 * math.sin(a)), (.16 * math.cos(a + .7), -.05, .16 * math.sin(a + .7))], [(0, 1, 2)], R.cloth((R.SAFF, R.VERM)[i % 2]), WH, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .006
    A = R.Shards(420, ((-5, 6), (-.9, 5), (-.6, 4)), seed=9, name="gl", **GLASS)
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        R.drift(CL, t, 1.6)
        s = T.amp(t, "B")
        j = .02 * math.sin(t * 39)
        place(b, .25, 0, j, .10)
        b.rotation_euler.y = -.12
        C.act(t, s, look=(.5, .3), wide=.8, brow=-.4, tilt=-.10 + j, arms=(1.3, 2.2), blink=lt - .8, shake=.7)
        HT.location = p0 + Vector((-.95 + 4 * j, 0, .26 + .08 * math.sin(t * 9)))
        HT.rotation_euler = (.2 * math.sin(t * 11), -.7 + .2 * math.sin(t * 7), 0)
        ST[0].location, ST[0].rotation_euler = (.0, 0, 1.45), (0, .05 * math.sin(t * 9), 0)
        R.hold(b, WM, 1, (0, -.06, .06), (0, -.2, .2))
        g = max(0, lt - d * .62)
        c = Vector(WM.location) + Vector((-.07, -.04, .34))
        WH.location = (c.x - 14 * g * g - 1.5 * g, c.y, c.z + 1.4 * g)
        WH.rotation_euler = (0, -t * 31, .2)
        A.set(t, 14, (-1, -.05, -.05))
        cam((lerp(-1.0, .4, ease(u)), lerp(-3.0, -2.7, u), lerp(1.1, 1.3, u)), (-.05, 0, 1.35), 22, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_wind(S, T):
    """Eight thousand kilometres an hour! We ride on a splinter: clouds, towers, the ship with Ziad at its rail, all rush past and are gone; the number grows out of the streaks."""
    CL = blue(1., 7)
    H = R.Ship((1.5, 9, 0), .9)
    z = R.ziad((0, 0, 0), .2)
    A = R.Shards(700, ((-3.2, 3.2), (0, 26), (-2.2, 4.4)), seed=11, name="gl", **GLASS)
    N = K.empty("nm", (0, 3.6, 1.30))
    V.digits("٨٠٠٠", K.pbr("nmm", (1, .62, .12), .4, emit=(1, .46, .04), es=.9), .95, .10, .02, N, (0, 0, -.32))
    d = T.we(7) - T.w(7) + .4

    def anim(t, lt, u):
        k = seg(lt, 0, d * .52)
        H.E.location = (1.3, lerp(15, -5, k), -.4)
        H.set(t)
        z.location = (H.E.location.x - .2, H.E.location.y - .5, H.E.location.z)
        z.scale = (.9,) * 3
        hands(z, HANG, UP, .7)
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=-.3)
        S3.wear(z)
        A.set(t, 26, (0.02, -1, 0))
        for i, o in enumerate(CL):
            o.location.y = (7, 12, 19, 30)[i] + 4 - 10 * ((lt * .55 + i * .25) % 1)
        g = ease(seg(lt, d * .40, d * .58))
        N.scale = (max(.001, g * 1.0),) * 3
        N.location.y = lerp(9, 3.6, g)
        cam((.15 * math.sin(lt * 5), -1.2, 1.25 + .06 * math.sin(lt * 7)), (.25 * (1 - g), 6, 1.2), 15, roll=.22 * math.sin(lt * 2.4) * (1 - g * .7))
        return {}
    return anim


def s_sieve(S, T):
    """My umbrella has become a sieve! The storm takes a breath; he holds it against the light, and through a hundred holes the blue shines on his face in spots."""
    CL = blue(1., 9)
    b = R.burghi()
    cushion(0, 0, 6)
    U = R.Um(1, .74, .86, holes=30, seed=7)
    A = R.Shards(160, ((-5, 6), (-.2, 5), (-.6, 4)), seed=12, name="gl", **GLASS)
    K.light("SPOT", (1.4, -2.4, 3.4), 420, (.55, .92, 1.), .03, (0, -.2, 1.2), angle=40).visible_glossy = False

    def anim(t, lt, u):
        R.drift(CL, t, .8)
        s = T.amp(t, "B")
        place(b, -.10, .05, .03 * math.sin(lt * 2), .10)
        C.act(t, s, look=(.3, .7), wide=.7, brow=-.7, nod=-.10, tilt=.05, arms=(1.2, 2.3), blink=lt - 1.0)
        U.E.location, U.E.rotation_euler = (.30, -.55, 1.18), (.62, .35, lt * .8)
        A.set(t, 6, (-1, -.05, -.12))
        cam((lerp(-.9, .5, ease(u)), lerp(-2.9, -2.6, u), lerp(1.0, 1.2, u)), (.08, 0, 1.42), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_if(S, T):
    """And if it were upside down? Ziad, warm behind the glass of the bubble, turns his palm over like a cook who turns a pan cake."""
    CL = blue(1., 11)
    H = R.Ship((0, 0, 0))
    z = R.ziad((.10, -.45, 0), -.05)
    A = R.Shards(260, ((-5, 6), (2.3, 7), (-.6, 4)), seed=13, name="gl", **GLASS)

    def anim(t, lt, u):
        R.drift(CL, t, .8)
        H.set(t)
        A.set(t, 9, (-1, -.05, -.06))
        k = ease(seg(lt, .5, .9))
        hands(z, HANG, ((.40, -.38, 1.20 + .10 * math.sin(PI * k), lerp(-.8, 1.3, k), .4), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=-.25, pitch=.03, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.0, -.2, ease(u)), lerp(-2.8, -2.5, u), lerp(1.3, 1.5, u)), (.10, -.2, 1.40), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_flip(S, T):
    """It would be a sieve upside down! He turns it, sets it on his head like a colander, and blue light falls through on his nose that he does not have."""
    CL = blue(1., 13)
    b = R.burghi()
    cushion(0, 0, 7)
    U = R.Um(1, .74, .86, holes=30, seed=7)
    A = R.Shards(140, ((-5, 6), (.4, 5), (-.6, 4)), seed=14, name="gl", **GLASS)

    def anim(t, lt, u):
        R.drift(CL, t, .8)
        s = T.amp(t, "B")
        k = ease(seg(lt, .25, .75))
        place(b, 0, .05, .04 * abs(math.sin(lt * 4)), .08 * math.sin(lt * 3))
        C.act(t, s, look=(0, lerp(.6, .9, k)), wide=.4, brow=lerp(0, 1., k), tilt=.08 * math.sin(lt * 4), arms=(2.5, 2.5), blink=lt - 1.2)
        U.E.location = (0, -.05, lerp(1.30, 2.66, k))
        U.E.rotation_euler = (PI * k, 0, lt * 1.4)
        A.set(t, 5, (-1, -.05, -.10))
        cam((lerp(.8, -.6, ease(u)), lerp(-3.5, -3.1, u), lerp(.9, 1.2, u)), (0, 0, lerp(1.35, 1.62, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_nothere(S, T):
    """Then our customer is not here. Ziad draws a line through the first world on a slate: three stay."""
    CL = blue(1., 15)
    H = R.Ship((0, 0, 0))
    z = R.ziad((-.42, -.30, 0), .35)
    SL = K.empty("sl", (.48, -.55, 1.28))
    SL.rotation_euler = (-.10, 0, -.15)
    K.prim("cube", "sl", R.WOOD(), SL, scale=(.42, .015, .34), size=2, bevel=.02)
    K.prim("cube", "sl", K.pbr("sla", (.02, .05, .045), .8), SL, loc=(0, -.010, 0), scale=(.385, .012, .305), size=2)
    for i, (f, x, zz) in enumerate(((R.cobalt, -.19, .13), (R.twoface, .19, .13), (R.lavaball, -.19, -.14), (lambda c: (*TB.mix((.70, .42, .12), (.95, .72, .34), seg(math.sin(c.z * 14), -1, 1)), .3), .19, -.14))):
        E = R.ball((x, -.03, zz), .10, f, name="sb%d" % i, seg_=80, glow=.7)
        E.parent = SL
        E.scale = (.10, .02, .10)
    ch = K.pbr("chk", (.95, .92, .80), .9, emit=(.9, .86, .7), es=.2)
    X = [K.tube("ck", [(-.31, -.06, .13 + a), (-.19, -.062, .13), (-.07, -.06, .13 - a)], .012, ch, SL) for a in (.11, -.11)]
    A = R.Shards(160, ((-5, 6), (2.3, 7), (-.6, 4)), seed=15, name="gl", **GLASS)

    def anim(t, lt, u):
        R.drift(CL, t, .8)
        H.set(t)
        A.set(t, 9, (-1, -.05, -.06))
        for i, o in enumerate(X):
            o.data.bevel_factor_end = seg(lt, .35 + .28 * i, .55 + .28 * i)
        k = seg(lt, .35, .55)
        hands(z, HANG, ((lerp(.50, .66, k), -.30, lerp(1.46, 1.30, k), .1, .2), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.1, jaw=T.amp(t, "Z"), yaw=lerp(.4, -.1, ease(seg(lt, 1.1, 1.5))), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.9, -2.5, u), lerp(1.25, 1.45, u)), (.12, -.3, 1.36), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_go(S, T):
    """Neither are we! Let us go! He jumps off the cloud, catches the crook of the ship as it shoots by, and hangs there with legs of one wheel, a tail of glass behind them."""
    CL = blue(1.1, 17)
    H = R.Ship((0, 0, 0), .8)
    b = R.burghi()
    z = R.ziad((0, 0, 0), .2)
    z.scale = (.8,) * 3
    A = R.Shards(520, ((-7, 8), (-1, 9), (-2, 6)), seed=16, name="gl", **GLASS)

    def anim(t, lt, u):
        R.drift(CL, t, 1.8)
        k = u ** 1.4
        c = Vector((lerp(-3.2, 4.6, k), lerp(3.2, 6.5, k), lerp(2.6, 5.6, k)))
        H.E.location, H.E.rotation_euler = c, (.0, .22 + .05 * math.sin(lt * 5), 0)
        H.set(t)
        s = T.amp(t, "B")
        bpy.context.view_layer.update()
        h = H.E.matrix_world @ Vector((.36, 0, -2.42))
        sw = .35 * math.sin(lt * 5)
        b.location = (h.x - .2 - .5 * math.sin(sw + .4), h.y - .1, h.z - 1.75)
        b.rotation_euler = (0, .45 + sw, .3)
        C.act(t, s, look=(.2, .4), wide=.9, brow=.4, arms=(1.2 + .5 * math.sin(lt * 13), 2.9), blink=lt - .8)
        q = H.E.matrix_world @ Vector((.1, -.6, 0))
        z.location, z.rotation_euler = q, (0, .22, .2)
        hands(z, HANG, ((.30, -.45, 1.0, .5, .8), (-.36, -.40, 1.0, .5, .8)), 1)
        K.face(z, brows=.8, jaw=.15, pitch=.25)
        S3.wear(z)
        A.set(t, 13, (-1, -.05, -.06))
        cam((lerp(-1.6, .6, ease(u)), lerp(-5.2, -4.6, u), lerp(.8, 1.4, u)), (lerp(-2.6, 3.4, k), 4, lerp(1.0, 3.7, k)), 25, roll=lerp(.12, -.10, u))
        return {}
    return anim
