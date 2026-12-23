"""FILM 9, scene 5: the dancer. 1948: is it a dust devil? She can dance, she can steal a cap; a stone she cannot lift.

Lines: 0 Z 1948. two scientists, and an idea | 1 B a dust devil! | 2 Z hot air rises and turns, like a small motor | 3 B she has stolen my cap! | 4 Z she carries dust and leaves. can she carry a stone? | 5 B come on, try to lift Lightning! | (she strains, and lifts Burghi) | 6 B I am not a stone! put me down! | 7 Z the tracks are long and smooth, but she dances everywhere | 8 B a beautiful dancer, but innocent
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
    from f902_valley import lizard_cool
    from f904_suspects import twister
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_strain", "s_down")
SOURCES = [(0, 0, "Smithsonian Magazine"), (7, 7, "PLOS ONE 2014")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_1948)), dict(t0=w(1) - .3, f=live(s_devil)), dict(t0=w(2) - .3, f=live(s_motor)), dict(t0=w(3) - .3, f=live(s_hat)), dict(t0=w(4) - .3, f=live(s_carry)), dict(t0=w(5) - .3, f=live(s_try)),
            dict(t0=T.we(5) + .15, f=live(s_strain)), dict(t0=w(6) - .3, f=live(s_down)), dict(t0=w(7) - .3, f=live(s_marks)), dict(t0=w(8) - .3, f=live(s_bow))]


class Dancer:
    """The dust devil as a lady: a turning column of grains, a hat of twigs, two big eyes. move(t, at, lean, k, look, wide)."""

    def __init__(self, h=2.9, seed=1, face=True):
        self.h, self.tw = h, twister(h, 14000, .10, .72, seed=seed)
        self.E = K.empty("ds", (0, 0, 0))
        q = random.Random(seed)
        wd = K.pbr("twg", (.30, .13, .04), .8)
        for i in range(30):
            a = q.uniform(0, 2 * PI)
            r = q.uniform(.30, .62)
            p = Vector((r * math.cos(a), r * math.sin(a), q.uniform(-.05, .10)))
            d = Vector((-math.sin(a), math.cos(a), q.uniform(-.2, .5))) * q.uniform(.12, .26)
            K.tube("tg", [p - d, p + Vector((0, 0, .04)), p + d], .010, wd, self.E, [.6, 1, .4])
            if i % 3 == 0:
                K.prim("uv_sphere", "tg", K.pbr("lfg%d" % (i % 2), ((.20, .34, .04), (.72, .24, .03))[i % 2], .6), self.E, loc=p + d, scale=(.045, .020, .010), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), segments=14, ring_count=8)
        self.F = K.empty("df", (0, 0, 0))
        self.P = []
        if face:
            for s in (-1, 1):
                e = K.empty("de", (s * .155, 0, 0), self.F)
                K.prim("uv_sphere", "de", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), e, scale=(.125, .07, .145), segments=36, ring_count=24)
                p = K.empty("dp", (0, -.062, 0), e)
                K.prim("uv_sphere", "de", K.pbr("5k", (.012, .012, .02), .3, coat=.6), p, scale=(.050, .020, .062), segments=24, ring_count=16)
                for j in range(3):
                    a = PI / 2 + s * (-.35 - .35 * j)
                    K.tube("de", [(.115 * math.cos(a), -.02, .138 * math.sin(a)), (.19 * math.cos(a), -.05, .215 * math.sin(a))], .009, K.pbr("lsh", (.03, .015, .01), .7), e, [1, .4])
                self.P.append((e, p))

    def move(self, t, at=(0, 0, 0), lean=.3, k=1., look=(0, 0), blink=9., squint=0.):
        self.tw(t, at, lean, k)
        s = .97
        self.E.location = (at[0] + lean * s ** 1.6 + .20 * s * math.sin(s * 5 - t * 2.4), at[1] + .14 * s * math.cos(s * 6 - t * 2.0), at[2] + self.h * s * k + .02)
        self.E.rotation_euler, self.E.scale = (.12 * math.sin(t * 3), .12 * math.cos(t * 3) + lean * .2, t * 5), (k,) * 3
        s = .74
        self.F.location = (at[0] + lean * s ** 1.6 + .20 * s * math.sin(s * 5 - t * 2.4), at[1] + .14 * s * math.cos(s * 6 - t * 2.0) - .56 * k, at[2] + self.h * s * k)
        self.F.rotation_euler.y = lean * .25
        c = 1. if not 0 <= blink < .18 else max(.06, abs(1 - blink / .09))
        for e, p in self.P:
            e.scale = (1, 1, c * (1 - .5 * squint))
            p.location = (look[0] * .055, -.062, look[1] * .055)


def hatted(par, col, hat, skin, rot=0.):
    """A geologist of 1948, half a head smaller than Ziad: hat, moustache, tie, shorts. Returns (root, head, arms)."""
    E = K.empty("geo", (0, 0, 0), par)
    c, sk, ht, bk = K.pbr("gc%.2f" % col[0], col, .8, bump=.3, bscale=50), K.pbr("gs%.2f" % skin[0], skin, .5, sss=.2), K.pbr("gh%.2f" % hat[0], hat, .75, bump=.3, bscale=60), K.pbr("wbo", (.14, .06, .02), .5)
    K.prim("uv_sphere", "ge", c, E, loc=(0, 0, .98), scale=(.21, .15, .33), segments=40, ring_count=26)
    K.prim("uv_sphere", "ge", K.pbr("gst", (.62, .40, .18), .8, bump=.3, bscale=50), E, loc=(0, 0, .68), scale=(.20, .15, .17), segments=36, ring_count=20)
    K.tube("ge", [(0, -.150, 1.18), (0, -.165, 1.05), (0, -.160, .90)], .022, K.pbr("wsc", R.RED, .6), E, [.6, 1, .4])
    for s in (-1, 1):
        K.tube("ge", [(s * .10, 0, .66), (s * .11, 0, .46)], .085, K.pbr("gst", (.62, .40, .18), .8, bump=.3, bscale=50), E)
        K.tube("ge", [(s * .11, 0, .50), (s * .11, 0, .10)], .050, sk, E)
        K.prim("uv_sphere", "ge", bk, E, loc=(s * .11, -.06, .06), scale=(.065, .13, .065), segments=24, ring_count=14)
    H = K.empty("gh", (0, -.01, 1.36), E)
    K.prim("uv_sphere", "ge", sk, H, loc=(0, 0, .10), scale=(.135, .140, .165), segments=40, ring_count=28)
    K.prim("uv_sphere", "ge", sk, H, loc=(0, -.150, .08), radius=.034, segments=18, ring_count=12)
    for s in (-1, 1):
        K.prim("uv_sphere", "ge", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), H, loc=(s * .052, -.118, .135), scale=(.032, .022, .037), segments=18, ring_count=12)
        K.prim("uv_sphere", "ge", K.pbr("5k", (.012, .012, .02), .3, coat=.6), H, loc=(s * .052, -.138, .135), radius=.014, segments=14, ring_count=10)
        K.tube("ge", [(0, -.145, .040), (s * .05, -.140, .030), (s * .09, -.110, .045)], .018, K.pbr("mst", (.12, .05, .02), .8, bump=.6, bscale=40), H, [1, 1, .4])
    V.lathe("ge", [(.0, .16), (.07, .165), (.115, .12), (.130, .03), (.24, .0), (.245, .012), (.135, .05)], ht, H, n=60).location = (0, .0, .19)
    K.prim("torus", "ge", K.pbr("5k", (.012, .012, .02), .3, coat=.6), H, loc=(0, 0, .235), scale=(1, 1, 1.6), major_radius=.129, minor_radius=.010, major_segments=50)
    AR = []
    for s in (-1, 1):
        a = K.empty("ga", (s * .19, 0, 1.17), E)
        K.tube("ge", [(0, 0, 0), (s * .06, -.02, -.20)], .055, c, a, [1.1, .9])
        K.tube("ge", [(s * .06, -.02, -.18), (s * .07, -.12, -.36)], .038, sk, a, [1, .8])
        K.prim("uv_sphere", "ge", sk, a, loc=(s * .07, -.14, -.40), radius=.050, segments=20, ring_count=14)
        AR.append(a)
    return E, H, AR


def s_1948(S, T):
    """1948. Two scientists, and an idea. The picture of the time: an old car with a trunk on the roof, a folding table, and two gentlemen with hats who follow the same small whirl of dust with their eyes."""
    R.lake("dusk", seed=50)
    gr, bk, st = K.pbr("jpg", (.10, .20, .05), .45, coat=.4), K.pbr("5k", (.012, .012, .02), .3, coat=.6), K.pbr("5s", (.75, .78, .80), .15, 1.)
    J = K.empty("jp", (-1.75, 1.7, 0))
    J.rotation_euler.z = .55
    K.prim("cube", "jp", gr, J, loc=(0, 0, .62), scale=(.95, .48, .20), size=2, bevel=.06)
    K.prim("cube", "jp", gr, J, loc=(.62, 0, .86), scale=(.36, .40, .07), size=2, bevel=.05)
    K.prim("cube", "jp", gr, J, loc=(-.34, 0, 1.10), scale=(.52, .45, .30), size=2, bevel=.10)
    K.prim("cube", "jp", K.pbr("jpw", (.03, .10, .10), .05, coat=1.), J, loc=(-.34, 0, 1.14), scale=(.40, .462, .17), size=2, bevel=.05)
    for x in (-.60, .60):
        for y in (-.46, .46):
            K.prim("torus", "jp", bk, J, loc=(x, y, .28), rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.075, major_segments=44)
            K.prim("cylinder", "jp", K.pbr("ckw", (1, .82, .50), .8), J, loc=(x, y, .28), rot=(PI / 2, 0, 0), radius=.11, depth=.10, vertices=36)
    for y in (-.28, .28):
        K.prim("uv_sphere", "jp", K.pbr("lng", (1, .74, .30), .1, emit=(1, .60, .16), es=3.), J, loc=(.98, y, .72), scale=(.05, .10, .10), segments=24, ring_count=16)
    K.prim("cube", "jp", K.pbr("trk", (.42, .15, .04), .5, coat=.3), J, loc=(-.34, 0, 1.52), scale=(.36, .28, .12), size=2, bevel=.02)
    for x in (-.52, -.16):
        K.prim("cube", "jp", K.pbr("gol", (1, .66, .22), .22, 1.), J, loc=(x, 0, 1.52), scale=(.018, .286, .126), size=2)
    G1, G2 = hatted(None, (.80, .60, .30), (.30, .14, .05), (.72, .42, .24)), hatted(None, (.05, .24, .20), (.60, .40, .18), (.86, .58, .38))
    G1[0].location, G2[0].location = (-.15, .55, 0), (.55, .75, 0)
    BO = K.empty("bo", (0, 0, 0))
    K.prim("cube", "bo", K.pbr("nbk", (.62, .10, .03), .6), BO, scale=(.10, .015, .13), size=2, bevel=.005)
    K.prim("cube", "bo", K.pbr("ppr", (1, .88, .64), .7), BO, loc=(0, .010, 0), scale=(.094, .014, .124), size=2)
    IB = K.empty("ib", (0, 0, 0))                                                        # the idea: a lamp over two hats
    K.prim("uv_sphere", "ib", K.pbr("blb", (1, .85, .45), .1, emit=(1, .66, .18), es=5), IB, loc=(0, 0, .10), scale=(.105, .105, .12), segments=30, ring_count=20)
    K.prim("cylinder", "ib", K.pbr("gol", (1, .66, .22), .22, 1.), IB, loc=(0, 0, -.05), radius=.052, depth=.10, vertices=30, bevel=.008)
    LI = K.light("POINT", (0, -.2, .1), 0, (1, .70, .25), .15, None, IB)
    tw = twister(1.0, 2400, .04, .26, seed=3)
    z = R.ziad((1.65, .30, 0), -.45)

    def anim(t, lt, u):
        x, y = lerp(1.3, -1.3, ease(seg(lt, .2, 4.2))), -.55
        tw(t, (x, y, 0), .16 * math.sin(lt * 2.4), 1.)
        for (E, H, AR), k in ((G1, 0), (G2, 1)):
            a = math.atan2(x - E.location.x, -(y - E.location.y))
            H.rotation_euler = (.14, .06 * math.sin(lt * 2 + k), max(-1.0, min(1.0, a)))
            E.rotation_euler.z = .35 * a
            AR[0].rotation_euler = (-.9 if k == 0 else -.3, 0, .3)
            AR[1].rotation_euler = (-.9 - .1 * math.sin(lt * 5) if k == 0 else -1.7 * seg(lt, 2.6, 2.9), 0, -.3 if k == 0 else 0)
        BO.location, BO.rotation_euler = G1[0].location + Vector((.02, -.42, 1.02)), (-.7, 0, 0)
        g = seg(lt, 2.7, 2.85)
        IB.location, IB.scale = (.22, .62, 2.08 + .03 * math.sin(lt * 5)), (g + .001,) * 3
        LI.data.energy = 40 * g
        hands(z, HANG, ((.30, -.40, 1.06, .1, .8), (-.46, -.38, 1.18, .1, .9)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.14, jaw=T.amp(t, "Z"), yaw=lerp(.35, -.25, seg(lt, .6, 1.2)), blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.6, .4, ease(u)), lerp(-3.9, -4.6, u), lerp(1.0, 1.4, u)), (lerp(-.25, .05, u), .5, lerp(1.0, 1.05, u)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_devil(S, T):
    """A dust devil! She does a pirouette in front of him, bats her lashes, and the sand sprays from her skirt."""
    R.lake("noon", seed=51, sunx=-6)
    DD = Dancer(2.7, 2)
    b = R.burghi()
    D = R.Dust(26, seed=7, size=.13)

    def anim(t, lt, u):
        at = (.75 + .25 * math.sin(lt * 2.1), .75 + .15 * math.cos(lt * 2.1), 0)
        DD.move(t, at, .35 * math.sin(lt * 2.3), 1. + .06 * math.sin(lt * 6), (-.7, -.4), lt - .9)
        D.move(t, (at[0], at[1] - .1), (.5 * math.cos(t * 4), -.8), 1, 1.3)
        place(b, -.80, -.10, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.7, .5), wide=.9, brow=-.3, yaw=.2, nod=-.08, arms=(1.2 + .3 * math.sin(lt * 9), 2.0), blink=lt - 1.4)
        cam((lerp(1.6, -.2, ease(u)), lerp(-3.2, -3.9, u), lerp(.45, 1.1, u)), (lerp(.15, .0, u), .3, lerp(1.35, 1.30, u)), 24, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_motor(S, T):
    """Hot air goes up and turns. The lake as a stove: the tiles glow, red arrows climb out of the ground, wind themselves round one another, and on top a pinwheel begins to run."""
    R.lake("dusk", seed=52)
    n = 60
    hm = K.pbr("htp", (.62, .10, .01), .8, emit=(1, .14, .01), es=.4)
    K.mesh("hp", [(.35, .6, .006)] + [(.35 + 1.05 * math.cos(2 * PI * i / n), .6 + .8 * math.sin(2 * PI * i / n), .006) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], R.mud((1, .10, .01), (.74, .26, .06), 6.), None, smooth=False)
    AR = []
    rd = [K.pbr("arr%d" % i, c, .4, emit=c, es=.04) for i, c in enumerate(((.95, .16, .02), (1, .42, .03), (.85, .06, .02)))]
    N = 26
    for i in range(6):
        o = K.tube("ar", [(0, 0, .1 * j) for j in range(N)], .034, rd[i % 3], None, [.3, 1, 1, 1, 1, .9])
        hd = K.prim("cone", "ah", rd[i % 3], None, radius1=.085, radius2=0, depth=.17, vertices=30)
        AR.append((o, hd, 2 * PI * i / 6))
    PW = K.empty("pw", (.35, .6, 2.62))
    for i in range(8):
        a = 2 * PI * i / 8
        E = K.empty("bl", (0, 0, 0), PW)
        E.rotation_euler.z = a
        K.mesh("pw", [(0, 0, 0), (.62, -.05, .0), (.60, .20, .12), (.22, .16, .05)], [(0, 1, 2, 3)], rd[i % 2 + (i % 2)] if i % 2 == 0 else K.pbr("ckw", (1, .82, .50), .8), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    K.prim("uv_sphere", "pw", K.pbr("gol", (1, .66, .22), .22, 1.), PW, radius=.075, segments=24, ring_count=16)
    LI = K.light("POINT", (.35, .5, .25), 22, (1, .34, .05), .5)
    z = R.ziad((-1.10, .15, 0), .45)

    def pos(s, a, t):
        r = .62 * (1 - s) ** 1.6 + .16 + .10 * s
        w = a + 6.5 * s ** 1.2 + t * 2.4
        return Vector((.35 + r * math.cos(w), .6 + .85 * r * math.sin(w), .02 + 2.35 * s))

    def anim(t, lt, u):
        for o, hd, a in AR:
            g = ((lt * .42 + a) % 1.35)
            e = min(1., g)
            s0 = max(0., g - .55)
            P = o.data.splines[0].bezier_points
            for j, p in enumerate(P):
                p.co = pos(lerp(s0, e, j / (N - 1)), a, lt)
            v = (pos(e, a, lt) - pos(e - .03, a, lt)).normalized()
            hd.location, hd.rotation_euler = pos(e, a, lt) + v * .05, v.to_track_quat("Z", "Y").to_euler()
        PW.rotation_euler = (.10, .06 * math.sin(lt * 2), 2.2 * lt * lt + lt)
        LI.data.energy = 22 + 6 * math.sin(lt * 9)
        w = lt * 3.2
        hands(z, HANG, ((.44 + .10 * math.cos(w), -.42 + .05 * math.sin(w), 1.24 + .10 * math.sin(w), .0, .9), (-.28, -.34, 1.06, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.6, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(.55, .20, u), pitch=-.06, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.4, -4.2, u), lerp(.6, 1.6, u)), (lerp(.15, -.05, u), .3, lerp(1.1, 1.22, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_hat(S, T):
    """She has stolen my cap! It goes round and round, always just out of reach; and it suits her."""
    R.lake("noon", seed=53, sunx=-6)
    DD = Dancer(2.6, 4)
    b = R.burghi(cap=False)
    H = K.empty("hat", (0, 0, 0))
    gr, cr = K.pbr("rcg", R.GRN, .55, coat=.2), K.pbr("rcc", (1, .74, .36), .5)
    K.keep(K.prim("uv_sphere", "c0", gr, H, scale=(.262, .250, .185), segments=72, ring_count=36), lambda c: c.z > -.05)
    K.prim("cylinder", "c1", cr, H, loc=(0, -.235, -.004), rot=(.16, 0, 0), radius=.17, depth=.016, vertices=64, bevel=.006)

    def anim(t, lt, u):
        at = (.55, .85, 0)
        DD.move(t, at, .22 * math.sin(lt * 2.2), 1., (-.6, .5 if lt > 1 else 0), lt - 1.2)
        k = ease(seg(lt, .15, .55))
        w = lt * 5.2
        r = lerp(0, .78, k)
        p = Vector((lerp(-.70, .55 + .15, k) + r * math.cos(w), lerp(-.05, .75, k) + r * .8 * math.sin(w), lerp(1.50, 1.75 + .15 * math.sin(lt * 3), k)))
        H.location, H.rotation_euler = p, (.3 * math.sin(lt * 6), .4 * k, w)
        j = abs(math.sin(lt * 5.5))
        place(b, -.72, -.10, .22 * j * k, .55)
        a = max(-1, min(1, (p.x + .7)))
        C.act(t, T.amp(t, "B"), look=(a, .7), wide=.8, brow=-1, yaw=.15, nod=-.14, arms=(2.5 + .3 * math.sin(lt * 11), 2.7), blink=9, shake=.4)
        cam((lerp(-1.5, .3, ease(u)), lerp(-3.3, -3.9, u), lerp(.9, 1.2, u)), (lerp(-.1, .08, u), .3, lerp(1.25, 1.32, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_carry(S, T):
    """She carries dust and leaves. We are inside her: a wall of grains turns round us, leaves, a letter, an umbrella; a lizard goes past in a deck chair, very satisfied."""
    R.lake("storm", seed=54, k=.9)
    import nerves as W
    q = random.Random(5)
    N = 9000
    A0 = np.array([(q.random(), q.uniform(0, 2 * PI), q.uniform(1.9, 3.4), q.choice((.004, .006, .010, .015))) for _ in range(N)])
    DT = [W.Dots(N // 2, c, .12, "in%d" % i) for i, c in enumerate(((.80, .36, .06), (.50, .18, .02)))]
    LF = []
    lm = [K.pbr("lfa%d" % i, c, .6) for i, c in enumerate(((.22, .40, .04), (.80, .26, .03), (.95, .60, .06)))]
    for i in range(26):
        LF.append((K.prim("uv_sphere", "lf", lm[i % 3], None, scale=(.085, .040, .006), segments=16, ring_count=8), q.uniform(0, 6.3), q.uniform(1.2, 2.2), q.random(), q.uniform(2, 6)))
    LT = K.prim("cube", "lt", K.pbr("ppr", (1, .88, .64), .7), None, scale=(.15, .10, .003), size=2)
    CH = K.empty("ch", (0, 0, 0))
    K.mesh("dc", [(-.22, -.34, .14), (.22, -.34, .14), (.22, .0, .08), (-.22, .0, .08), (.22, .27, .42), (-.22, .27, .42)], [(0, 1, 2, 3), (3, 2, 4, 5)], K.pbr("dcc", R.RED, .7), CH)
    L, LH, LA = lizard_cool((0, 0, 0), 1.25)
    L.parent, L.location, L.rotation_euler = CH, (0, .02, .11), (-.35, 0, 0)
    z = R.ziad((-.35, 1.0, -.25), .1)

    def anim(t, lt, u):
        s = (A0[:, 0] + t * .10) % 1
        w = A0[:, 1] + t * 2.3
        P = np.stack([A0[:, 2] * np.cos(w), .8 + A0[:, 2] * np.sin(w), 3.6 * s - .1], 1)
        near = P[:, 1] < -1.2                                                            # nothing right in front of the lens
        rr = np.where(near, .0001, A0[:, 3])
        for i, D in enumerate(DT):
            D.set(P[i::2][:N // 2], rr[i::2][:N // 2])
        for o, a, r, h, sp in LF:
            v = a + lt * 2.4
            o.location = (r * math.cos(v), .8 + r * math.sin(v) * .9, .3 + 2.2 * ((h + lt * .12) % 1))
            o.rotation_euler = (lt * sp, lt * sp * .7, v)
        v = 1.0 + lt * 2.0
        LT.location, LT.rotation_euler = (1.3 * math.cos(v), .8 + 1.2 * math.sin(v), 1.75 + .1 * math.sin(lt * 4)), (lt * 3, lt * 2, v)
        v = 3.5 + lt * 1.35
        CH.location, CH.rotation_euler = (1.25 * math.cos(v), .75 + 1.25 * math.sin(v), .75 + .16 * math.sin(lt * 2)), (.12 * math.sin(lt * 3), .14, .3)
        LH.rotation_euler.z = -.3
        LA[1].rotation_euler.y = .4 + .4 * math.sin(lt * 7)
        hands(z, HANG, ((.46, -.40, 1.20, .1, .9), (-.44, -.36, 1.24, .1, .9)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.8, lids=.12, jaw=T.amp(t, "Z"), yaw=.4 * math.sin(lt * 1.3), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-.6, .5, ease(u)), lerp(-1.75, -2.1, u), lerp(.8, 1.3, u)), (lerp(.08, -.06, u), .8, lerp(1.10, 1.18, u)), 22, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_try(S, T):
    """Come on! Try to lift Lightning! An arena, two corners: on the left a lady of dust who rolls up her sleeves, on the right a stone who does nothing whatever."""
    R.lake("dusk", seed=55)
    DD = Dancer(2.5, 6)
    ST = R.bolt(.33)
    ST.location, ST.rotation_euler.z = (.95, .15, 0), -.25
    b = R.burghi(cap=False)
    CW = R.Crowd(9, 2, (.3, 5.6, 0))
    BL = K.empty("bl", (0, 0, 0))
    V.lathe("bl", [(.0, .10), (.035, .095), (.055, .05), (.085, -.02), (.09, -.03)], K.pbr("gol", (1, .66, .22), .22, 1.), BL, n=40)

    def anim(t, lt, u):
        CW.move(t, .8, 0)
        DD.move(t, (-1.05 + .10 * math.sin(lt * 3), .85, 0), .25 + .15 * math.sin(lt * 4), 1., (.8, -.6), lt - .8, .6)
        place(b, .0, .55, .06 * abs(math.sin(lt * 7)), .0)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 3), 0), wide=.5, brow=.9, yaw=.35 * math.sin(lt * 2.4), arms=(2.0, 2.3 + .4 * math.sin(lt * 15)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        BL.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.06, .06))
        BL.rotation_euler.y = .5 * math.sin(lt * 15)
        cam((lerp(1.9, .1, ease(u)), lerp(-3.0, -4.0, u), lerp(.35, 1.0, u)), (lerp(.2, -.05, u), .3, lerp(.95, 1.15, u)), 25, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_strain(S, T):
    """She puts herself over the stone. She pulls. Her eyes come out; she turns dark red; the stone yawns. Then she slips off, takes a step back, and picks up the commentator."""
    R.lake("dusk", seed=56)
    DD = Dancer(2.6, 7)
    ST = R.bolt(.33)
    ST.location = (.35, .10, 0)
    b = R.burghi(cap=False)
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    D = R.Dust(30, seed=8, size=.12)
    d = T.w(6) - .3 - T.we(5) - .15
    SW = [K.prim("uv_sphere", "sw", K.pbr("swt", (.7, .95, 1), .04, coat=1., alpha=.7), None, segments=12, ring_count=8) for _ in range(8)]

    def anim(t, lt, u):
        v = lt / d
        k = ease(seg(v, .02, .16)) * (1 - ease(seg(v, .56, .66)))
        x = lerp(-.55, .35, ease(seg(v, .02, .14)))
        x = lerp(x, -1.05, ease(seg(v, .58, .76)))
        g = seg(v, .16, .55)
        DD.move(t * (1 + .0 * g), (x + .03 * math.sin(lt * 50) * g * (v < .57), .55, 0), .3 * math.sin(lt * 3) * (1 - k), 1 - .14 * k, (.3 * k - .5 * (v > .6), -.9 * k - .2), 9, .55 * k)
        for i, o in enumerate(SW):
            q = (lt * 1.6 + i / 8) % 1
            a = 2 * PI * i / 8
            o.location = (x + (.5 + .7 * q) * math.cos(a), -.05 + .3 * math.sin(a), 1.9 + .5 * q - .9 * q * q)
            o.scale = (.028 * k * (.16 < v < .57) + .0001,) * 3
        D.move(t, (x, .1), (.3 * math.sin(t * 5), -.6), 1, 1.5)
        up = ease(seg(v, .72, .92))
        w = lt * 4.6
        PV.location = (lerp(-1.25, -1.05 + .55 * math.cos(w), up), lerp(-.05, .35 + .35 * math.sin(w), up), 1.05 * up)
        PV.rotation_euler = (.5 * up * math.sin(w), .6 * up * math.cos(w), w * up)
        place(b, 0, 0, 0, .55 * (1 - up))
        C.act(t, 0, look=(.8 * (1 - up), .2), wide=lerp(.3, 1, up), brow=lerp(.7, -1, up), yaw=.2, arms=(lerp(1.6, 2.4, up), lerp(1.6, 2.4, up)), blink=9, shake=up)
        cam((lerp(1.5, -.3, ease(u)), lerp(-3.0, -4.1, u), lerp(.5, 1.25, u)), (lerp(.15, -.35, ease(u)), .2, lerp(.95, 1.25, u)), 25, roll=lerp(.05, -.08, u))
        return {}
    return anim


def s_down(S, T):
    """I am not a stone! Put me down! He turns with her, arms and wheel outwards, three metres above the lake."""
    R.lake("noon", seed=57, sunx=-6)
    DD = Dancer(3.4, 8, face=True)
    b = R.burghi(cap=False)
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    ST = R.bolt(.33)
    ST.location = (1.7, .3, 0)

    def anim(t, lt, u):
        at = (.0, 1.1, 0)
        DD.move(t, at, .2 * math.sin(lt * 2), 1., (0, -.3), lt - .7)
        w = -1.9 + lt * 2.7
        PV.location = (.95 * math.cos(w), 1.0 + .95 * math.sin(w), 1.25 + .15 * math.sin(lt * 3))
        PV.rotation_euler = (.35 * math.sin(lt * 5), .8 + .25 * math.sin(lt * 4), .3 * math.sin(lt * 3))
        place(b, 0, 0, -.4, 0)
        q = math.sin(lt * 12)
        C.act(t, T.amp(t, "B"), look=(.2 * q, -.6), wide=1, brow=-1, yaw=.2 * q, arms=(1.9 + .6 * q, 1.9 - .6 * q), blink=9, shake=1)
        cam((lerp(-.9, .8, ease(u)), lerp(-3.4, -3.8, u), lerp(.35, .8, u)), (lerp(-.1, .1, u), .9, lerp(1.75, 1.60, u)), 23, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_marks(S, T):
    """The tracks are long and smooth. But she dances everywhere. Two drawings in the mud, side by side: one line like a railway, and one like the first drawing of a child."""
    R.lake("noon", seed=58, sunx=-6, scale=4.6)
    R.groove([(x, 1.25 + .10 * math.sin(x * .7)) for x in np.linspace(-8, 1.6, 90)], .16)
    ST = R.stone(.24, 6, 4, R.YEL)
    ST.location = (1.7, 1.33, 0)
    C0 = lambda s: (-.1 + 1.25 * math.sin(s * 11) * math.cos(s * 4.1) + 1.0 * math.sin(s * 3), -.65 + .62 * math.sin(s * 9 + 1) * math.cos(s * 5.3))
    TR = R.Track(C0, .07, 420)
    tw = twister(1.15, 2600, .05, .32, seed=9)
    z = R.ziad((-2.05, .45, 0), .6)
    b = R.burghi(cap=False)
    d = T.w(8) - T.w(7)

    def anim(t, lt, u):
        s = lerp(.02, 1.0, seg(lt, .2, d - .2))
        TR.cut(s)
        p = C0(s)
        tw(t, (*p, 0), .2 * math.sin(lt * 3), 1.)
        place(b, 1.95, .15, 0, -.75)
        C.act(t, 0, look=(max(-1, min(1, p[0] - 1.0)), -.6), wide=.3, brow=.2, yaw=max(-.6, min(.3, (p[0] - 1.) * .3)), tilt=.12 * math.sin(lt * 1.7), arms=(.4, .4), blink=lt - 2.0)
        hands(z, HANG, ((.48, -.36, lerp(1.28, 1.05, seg(lt, 1.6, 2.2)), .1, .9), HANG[1]), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(.6, .35, u), pitch=.12, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.7, -4.3, u), lerp(1.8, 2.9, u)), (lerp(-.2, .05, u), .15, lerp(.55, .45, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bow(S, T):
    """A beautiful dancer. But innocent. He stands on his wheel again, more or less, with leaves in the antenna; she bows; the public throws flowers; she takes the cap with her."""
    R.lake("dusk", seed=59)
    DD = Dancer(2.5, 10)
    b = R.burghi(cap=False)
    CW = R.Crowd(9, 2, (.6, 5.2, 0))
    H = bpy.data.objects["b_head"]
    lm = [K.pbr("lfa%d" % i, c, .6) for i, c in enumerate(((.22, .40, .04), (.80, .26, .03), (.95, .60, .06)))]
    for i, (x, y, z_) in enumerate(((-.16, -.14, .43), (.05, -.12, .48), (.20, -.10, .40), (-.28, -.05, .36))):
        K.prim("uv_sphere", "lf", lm[i % 3], H, loc=(x, y, z_), rot=(.5 * i, .8, i), scale=(.075, .036, .006), segments=16, ring_count=8)
    q = random.Random(3)
    FL = []
    for i in range(14):
        E = K.empty("flw", (0, 0, 0))
        K.tube("fw", [(0, 0, -.16), (.01, 0, 0)], .007, K.pbr("stg", (.10, .30, .04), .7), E)
        for j in range(5):
            a = 2 * PI * j / 5
            K.prim("uv_sphere", "fw", K.pbr("ptl%d" % (i % 2), ((.86, .10, .02), (1, .58, .04))[i % 2], .6), E, loc=(.035 * math.cos(a), .035 * math.sin(a), .01), scale=(.028, .028, .012), segments=12, ring_count=8)
        FL.append((E, q.uniform(-.6, 1.8), q.uniform(-.6, .4), q.uniform(.2, 1.6), q.uniform(-6, 6)))

    def anim(t, lt, u):
        CW.move(t, 1, .1)
        k = ease(seg(lt, .5, 1.2)) * (1 - .4 * ease(seg(lt, 2.0, 2.6)))
        DD.move(t, (.90, .85, 0), -.15 - 1.0 * k, 1. - .22 * k, (-.5, -.3 * k), lt - 1.0, .3 * k)
        for E, x, y, t0, w in FL:
            v = max(0, min(1, (lt - t0) / .9))
            E.location = (lerp(x + .6, x, v), lerp(3.6, y, v), .03 + lerp(1.3, 0, v) + 1.4 * v * (1 - v) * 2)
            E.rotation_euler = (1.5 * v + w * (1 - v), w * (1 - v), w)
        place(b, -.85, -.15, 0, .40 + .15 * math.sin(lt * 2.2))
        b.rotation_euler.y = .10 * math.sin(lt * 2.2)
        C.act(t, T.amp(t, "B"), look=(.5 * math.cos(lt * 6), .5 * math.sin(lt * 6)) if lt < 1.1 else (.7, .3), wide=.3, brow=.4, yaw=.2, tilt=.16 * math.sin(lt * 2.2 + 1), arms=(1.9 + .3 * math.sin(lt * 12), 1.9 - .3 * math.sin(lt * 12)), blink=lt - 1.5)
        cam((lerp(1.4, -.2, ease(u)), lerp(-3.3, -4.0, u), lerp(.6, 1.15, u)), (lerp(.1, .0, u), .3, lerp(1.10, 1.12, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim
