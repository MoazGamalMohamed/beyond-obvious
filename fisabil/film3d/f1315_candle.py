"""FILM 13, scene 15: one candle.

Lines: (dawn on the sea floor: the stalk trembles, one bell) 0 B Ziad! She is opening! One, two... no, very many! | 1 Z they are all copies of her | 2 B so which one is our guest? | 3 Z all of them are | 4 B all of them?! I need hundreds of chairs! | 5 B all right! The club of the very old opens its door to children! |
6 Z and how many candles do we put on the cake? | 7 B only one. And we light it every time! | 8 Z and you, if you became a child again, what would you do first? | 9 B tell us in the comments! And follow us, there is a new guest in every film! |
10 Z Burghi... you never told me, how old are you? | 11 B three years. Do not tell the manager! | 12 Z and in the next film... a very quiet lake. And in one night something came out of it that cannot be seen! | 13 B something that cannot be seen?! And where did it go? | 14 Z to the sleeping villages
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import grove as G
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dawn)), dict(t0=w(0) - .3, f=live(s_many)), dict(t0=w(1) - .3, f=live(s_copies)), dict(t0=w(2) - .3, f=live(s_which)), dict(t0=w(4) - .3, f=live(s_chairs)), dict(t0=w(5) - .3, f=live(s_gate)), dict(t0=w(6) - .3, f=live(s_howmany)),
            dict(t0=w(7) - .3, f=live(s_one)), dict(t0=w(8) - .3, f=live(s_child)), dict(t0=w(9) - .3, f=live(s_follow)), dict(t0=w(10) - .3, f=live(s_age)), dict(t0=w(11) - .3, f=live(s_three)), dict(t0=w(12) - .3, f=live(s_lake)), dict(t0=w(12, 5) - .3, f=live(s_out)),
            dict(t0=w(13) - .3, f=live(s_torches)), dict(t0=w(14) - .3, f=live(s_village))]


def morning(k=1.):
    """Sunrise over the sea floor: golden light from above falls in beams through green water. Returns set(t)."""
    K.world((.05, .075, .045), 1)
    G.H_.gradient((0, 40, -30), (220, 90), [(0, (.01, .10, .09)), (.34, (.03, .28, .23)), (.44, (.30, .52, .30)), (.58, (.92, .66, .22)), (1, (1, .80, .40))], 1.)
    q = np.random.default_rng(3)
    n = 110
    xs = np.linspace(-1, 1, n)
    v = [(9 * a, 5 + 9 * b, .16 * K.fbm(9 * a * .5, 9 * b * .5, 4., 4) + .02 * math.sin(9 * a * 5 + 3 * math.sin(9 * b))) for b in xs for a in xs]
    K.mesh("snd", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], Q.mat("sndm", (.60, .42, .16), .9, bump=.4, bscale=14))
    for i in range(7):
        o = K.prim("ico_sphere", "stn", Q.mat("stn", (.16, .14, .07), .9, bump=.6, bscale=5, col2=(.10, .20, .08), cscale=2), None, loc=(q.uniform(-5, 5), q.uniform(2.6, 7), .05), subdivisions=4, radius=q.uniform(.25, .7))
        o.scale = (1.3, 1, .7)
    BM = []
    bm = K.pbr("sbm", (1, .85, .45), 1., alpha=.045, emit=(1, .74, .30), es=.5)
    for i in range(6):
        o = K.prim("cone", "sbm", bm, None, loc=(-3.2 + 1.3 * i, 2.5 + .7 * (i % 3), 3.4), rot=(0, .28, 0), radius1=.75, radius2=.18, depth=8.5, vertices=40)
        o.visible_shadow = False
        BM.append(o)
    K.light("AREA", (-2.4, -3.2, 3.4), 170 * k, (1, .82, .48), 1.5, (0, 0, .8)).visible_glossy = False
    K.light("AREA", (2.6, 2.6, 2.8), 210 * k, (.35, 1, .72), 1.5, (0, 0, .8)).visible_glossy = False
    S_ = K.light("SUN", (3, 3, 8), 1.3 * k, (1, .82, .46), .1, (0, 0, 0))
    bb = Q.bubbles(40, ((-3, 3), (-1, 3), (0, 3.6)), 5, .3)

    def f(t):
        bb(t)
        for i, o in enumerate(BM):
            o.rotation_euler.y = .28 + .04 * math.sin(t * .5 + i)
    return f


def swarm(n, seed=1, r=(.16, .30)):
    """n real bells. Returns [(jelly, size, phase)]."""
    q = random.Random(seed)
    return [(Pd.Jelly(.2), q.uniform(*r), q.uniform(0, 6.28)) for _ in range(n)]


def s_dawn(S, T):
    """The first sun falls through the water on the stone with the small stalk. It trembles; at its side a bud swells, glows red, and with a small jump the first bell swims free."""
    bb = morning()
    K.prim("ico_sphere", "stn", Q.mat("stn", (.16, .14, .07), .9, bump=.6, bscale=5, col2=(.10, .20, .08), cscale=2), None, loc=(0, 0, .08), subdivisions=5, radius=.36).scale = (1.3, 1, .7)
    P = Pd.Polyp((0, 0, .30), 1.5)
    J = Pd.Jelly(.3)
    B = K.prim("uv_sphere", "bud", K.pbr("budm", (.95, .55, .16), .3, coat=.8, sss=.4, alpha=.75, emit=(1, .3, .03), es=.25), None, radius=.09, segments=40, ring_count=26)

    def anim(t, lt, u):
        bb(t)
        P.set(t)
        g = ease(seg(u, .08, .55))
        f = seg(u, .58, 1)
        w = .05 * math.sin(lt * 26) * seg(u, .3, .55) * (1 - seg(f, 0, .1))
        P.E.rotation_euler = (0, w, 0)
        B.location, B.scale = (.13 + w, -.10, .62), (max(1e-3, g * 1.35 * (f <= .02)),) * 3
        J.set(t, None, 0)
        J.E.scale = (max(1e-3, lerp(.22, .42, ease(f)) * (f > .02)),) * 3
        J.E.location = (.13 + .35 * ease(f), -.12 - .3 * f, .62 + 1.1 * ease(f) + .05 * math.sin(lt * 3.4))
        J.E.rotation_euler = (0, .35 * (1 - f), lt)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.4, -3.4, u), lerp(.65, 1.2, u)), (lerp(.05, .15, u), 0, lerp(.72, 1.12, u)), 31, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_many(S, T):
    """One, two... no, very many! Out of the stalk they come as out of a fountain, in a spiral that gets wider and wider; he counts on his claws, then with the wheel, then gives up."""
    bb = morning(1.05)
    K.prim("ico_sphere", "stn", Q.mat("stn", (.16, .14, .07), .9, bump=.6, bscale=5, col2=(.10, .20, .08), cscale=2), None, loc=(.65, .2, .08), subdivisions=5, radius=.36).scale = (1.3, 1, .7)
    P = Pd.Polyp((.65, .2, .30), 1.2)
    JL = swarm(26, 4, (.16, .27))
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        P.set(t * 1.5)
        for i, (J, s, p) in enumerate(JL):
            t0 = .06 + (.13 * i if i < 3 else .32 + .018 * (i - 3))
            k = seg(u, t0, t0 + .62)
            a = i * 2.4 + 3.4 * k + .4 * lt
            r = .10 + 1.75 * k ** .8
            J.set(t + p, None, 0)
            J.E.scale = (max(1e-3, s * ease(seg(k, 0, .15))),) * 3
            J.E.location = (.65 + r * math.cos(a) * 1.0, .4 + r * math.sin(a) * .75, .85 + 1.9 * k + .06 * math.sin(lt * 3.4 + p))
            J.E.rotation_euler = (.25 * math.sin(a), .3 * math.cos(a), lt + p)
        c = seg(u, .45, .6)
        bu(T, t, lt, b, -.75, -.15, .45, look=(.6 + .3 * math.sin(lt * 5), lerp(.2, .8, c)), wide=lerp(.4, 1, c), brow=.7, nod=-.12 * c, arms=(lerp(1.4 + .5 * (math.sin(lt * 5) > 0), 2.8, c), lerp(1.8, 2.8, c)), blink=lt - 1.)
        cam((lerp(.9, -.6, u), lerp(-3.4, -4.6, ease(u)), lerp(1.0, 1.35, u)), (lerp(.1, .15, u), 0, lerp(1.12, 1.52, u)), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_copies(S, T):
    """All copies of her. Seven rings of bells, one behind the other, all exactly alike, turn and beat at the same moment like a kaleidoscope; in the middle, tiny, Ziad."""
    bb = Pd.sea(1.05)
    JL = []
    for j, (r, n, y) in enumerate(((1.35, 8, .3), (2.35, 12, 2.0))):
        for i in range(n):
            JL.append((Pd.Jelly(.36 if j == 0 else .42), r, 2 * PI * i / n, y, j))
    n = 1200
    D = W.Dots(n, (1, .02, .001), .45, "hrt")
    k = np.arange(n)
    ring = k % 5
    A0, R0, Y0 = k * 2 * PI / 240 * 1.0, 3.6 + 1.15 * ring, 5 + 2.2 * ring
    z = Q.ziad((0, .9, -.42), 0)
    z.scale = tuple(.45 * c for c in z.scale)

    def anim(t, lt, u):
        bb(t)
        p = .5 + .5 * math.sin(t * 3.4)
        for J, r, a, y, j in JL:
            a = a + lt * .35 * (-1) ** j
            J.set(t, None, 0)
            J.E.location = (r * math.cos(a), y, .15 + r * math.sin(a))
            J.E.rotation_euler = (0, PI / 2 - a, 0)
        a = A0 + lt * .22 * np.where(ring % 2, -1, 1)
        D.set(np.stack([(R0 + .12 * p) * np.cos(a), Y0, .15 + (R0 + .12 * p) * np.sin(a)], 1), .060 + .02 * p)
        z.location = (0, .9, -.42 + .04 * math.sin(lt * 1.6))
        zi(T, t, z, (.55, -.30, 1.40, -1., .3), (-.55, -.30, 1.40, -1., .3), ease(seg(lt, .05, .4)), brows=.6, blink=lt - 1.)
        cam((lerp(.3, -.3, u), lerp(-3.0, -4.4, ease(u)), lerp(.35, .15, u)), (0, 0, .15), 38, roll=lerp(-.25, .20, u))
        return {}
    return anim


def s_which(S, T):
    """Which one is our guest? Five bells in a row like at an identity parade before a wall with height marks; he goes along with her card and the lens; each of them bows; Ziad shrugs: all of them."""
    bb = Q.hall(1., 3.2, xs=(-3.4, 3.4))
    Q.box((.1, 1.6, 1.35), (1.9, .03, 1.35), Q.IVORY(), bev=0)
    for i in range(6):
        Q.box((.1, 1.55, .45 + .40 * i), (1.9, .012, .008 + .010 * (i % 2)), Q.BLACK(), bev=0)
    JL = [(Pd.Jelly(.42), -1.0 + .55 * i) for i in range(5)]
    b, z = Q.burghi(), Q.ziad((1.75, .10, 0), -.45)
    LN = Q.lens(None, 1.4)

    def anim(t, lt, u):
        bb(t)
        x = lerp(-1.65, .80, ease(seg(u, .02, .58)))
        for i, (J, x0) in enumerate(JL):
            J.set(t, None, 0)
            n_ = math.exp(-((x + .42 - x0) / .28) ** 2)
            J.E.location = (x0, .85, 1.42 + .05 * math.sin(lt * 3.4))
            J.E.rotation_euler = (.55 * n_, .10 * math.sin(lt * 1.3 + i), 0)
        q = seg(u, .60, .68)
        bu(T, t, lt, b, x, -.10, lerp(1.25, .35, q) if u < .6 else lerp(1.25, .9, q), look=(.8 * (1 - q) + .7 * q, .2), wide=.3 + .7 * q, brow=lerp(-.5, .9, q), nod=.03, arms=(1.2, 2.1), blink=lt - 1.1)
        LN.location, LN.rotation_euler = (x + .34, -.02, 1.50), (0, .3, .5)
        zi(T, t, z, (.46, -.30, 1.22, -1.3, .2), (-.46, -.30, 1.22, -1.3, .2), ease(seg(u, .55, .68)), .3, brows=.6, yaw=-.35, blink=lt - 1.7)
        cam((lerp(-1.1, .8, u), lerp(-4.0, -3.8, u), lerp(1.5, 1.4, u)), (lerp(-.2, .25, u), 0, 1.28), 32, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_chairs(S, T):
    """All of them?! I need hundreds of chairs! He carries a tower of velvet chairs up to the ceiling, it bends to the left, to the right; bells already sit on some of them."""
    bb = Q.hall(1.05, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    b = Q.burghi()
    C_ = [Q.chair((0, 0, 0), .4 * math.sin(i * 2.1), .62) for i in range(7)]
    J = [Pd.Jelly(.17) for _ in range(4)]
    q = random.Random(4)
    for i in range(12):
        x = (-1) ** i * q.uniform(1.4, 3.1)
        o = Q.chair((x, q.uniform(.4, 2.6), 0), q.uniform(-.8, .8), .85)

    def anim(t, lt, u):
        bb(t)
        w = math.sin(lt * 2.6) * lerp(.5, 1.25, u)
        x = .16 * math.sin(lt * 2.6 - .5)
        bu(T, t, lt, b, x, -.10, .10 * w, look=(.2 * w, .9), wide=1, brow=.8, nod=-.10, arms=(2.55, 2.55), blink=lt - 1.2)
        p, a = Vector((x + .02, -.22, 1.62)), 0
        for i, o in enumerate(C_):
            a = .055 * w * (i + 1) * .55
            o.location, o.rotation_euler.y = tuple(p), a
            if i in (1, 3, 4, 6):
                j = J[(1, 3, 4, 6).index(i)]
                j.set(t + i, None, 0)
                j.E.location = p + Vector((.42 * math.sin(a), 0, .50))
                j.E.rotation_euler = (0, a, 0)
            p = p + Vector((.34 * math.sin(a), 0, .34 * math.cos(a)))
        cam((lerp(-1.2, .8, u), lerp(-3.4, -5.6, ease(u)), lerp(1.2, 1.5, u)), (0, 0, lerp(1.35, 2.05, ease(u))), 33, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_gate(S, T):
    """The club of the very old opens its door to children! Morning before the great shell gate; both wings fly open, warm light pours out; over the red carpet a whole kindergarten of bells streams in; the lobster bows, Burghi has unhooked the rope."""
    bb = Q.seabed(1.15, 2., rocks=5)
    D = Q.Door()
    Q.carpet(-7, 2.2)
    RP = Q.Rope()
    b = Q.burghi()
    L = Q.Lobster((1.35, .2, 0), .9, -.5)
    JL = swarm(22, 9, (.17, .28))
    K.light("AREA", (-2.5, -4.5, 4), 230, (1, .82, .48), 2, (0, .5, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .04, .30))
        D.set(1.15 * k)
        RP.set(ease(seg(u, .05, .18)), t)
        for i, (J, s, p) in enumerate(JL):
            q = (lt * .30 + i / 22 * 1.3) - .30
            q = max(0, min(1, q)) if q < 1 else (q % 1)
            J.set(t + p, None, 0)
            J.E.scale = (max(1e-3, s * seg(q, 0, .08) * (1 - seg(q, .93, 1))),) * 3
            J.E.location = (.55 * math.sin(p * 3 + q * 4) * (1 - .4 * q), lerp(-4.4, 2.4, q), .95 + .45 * math.sin(p * 2) * (1 - q * .4) + .07 * math.sin(lt * 3.4 + p))
            J.E.rotation_euler = (-.5, .2 * math.sin(lt + p), p)
        bu(T, t, lt, b, -1.35, .1, .5, look=(.5, -.1), wide=.6, brow=.6, tilt=.08 * math.sin(lt * 4), arms=(2.6 + .2 * math.sin(lt * 7), 1.9), blink=lt - 1.1)
        L.set(t, (.6 + .3 * math.sin(lt * 6), -.3), (.5, 0), bow=.35 * abs(math.sin(lt * 1.8)), tail=.3, look=-.5)
        cam((lerp(1.5, -.8, ease(u)), lerp(-6.8, -5.8, u), lerp(1.2, 2.1, u)), (0, 0, lerp(1.6, 1.75, u)), 33, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_howmany(S, T):
    """And how many candles do we put on the cake? Ziad stands behind a cake of many floors with a whole bunch of candles like flowers in his arm; bells look over the edge of the table."""
    bb = Q.hall(1.05, 3.2, xs=(-3., 3.))
    Q.table((.25, -.15, 0), .62, .72)
    E, F = Q.cake((.25, -.15, .72), 1.25, None, 0)
    z = Q.ziad((-.62, .10, 0), .35)
    BN = K.empty("bun", (0, 0, 0))
    q = random.Random(4)
    for i in range(17):
        a, r = q.uniform(0, 6.28), .07 * math.sqrt(q.random())
        o = K.prim("cylinder", "cnd", Q.mat("cn%d" % (i % 3), ((.95, .84, .58), (.72, .16, .04), (.16, .48, .36))[i % 3], .6, sss=.2), BN, loc=(r * math.cos(a) * 1.4, r * math.sin(a), .10 + .03 * (i % 3)), radius=.016, depth=.34, vertices=14, bevel=.003)
        o.rotation_euler = (-r * math.sin(a) * 4, r * math.cos(a) * 4, 0)
    K.prim("torus", "bun", Q.VELV(), BN, loc=(0, 0, .02), scale=(1.4, 1, 2), major_radius=.066, minor_radius=.010)
    JL = swarm(6, 12, (.17, .24))

    def anim(t, lt, u):
        bb(t)
        E.rotation_euler.z = lt * .4
        for i, (J, s, p) in enumerate(JL):
            a = -.2 + 1.05 * i + .25 * math.sin(lt * .7 + p)
            J.set(t + p, None, 0)
            J.E.scale = (s,) * 3
            J.E.location = (.25 + .95 * math.cos(a), -.05 + .70 * math.sin(a), 1.12 + .22 * math.sin(p) + .05 * math.sin(lt * 3.4 + p))
        BN.location, BN.rotation_euler = (-.28, -.32, 1.22), (.1, .35 + .04 * math.sin(lt * 3), 0)
        zi(T, t, z, (.38, -.28, 1.16, -.6, .5), (-.30, -.34, 1.12, -.6, .5), ease(seg(lt, .05, .3)), brows=.6, yaw=.30, pitch=.05, blink=lt - 1.)
        cam((lerp(.9, -.5, u), lerp(-3.4, -3.0, u), lerp(1.7, 1.45, u)), (.02, 0, 1.18), 32, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_one(S, T):
    """Only one. And we light it every time! The hall goes dark; one flame; all blow; it goes out, a thread of smoke, and lights up again by itself; all the guests of the evening in the glow."""
    bb = Q.hall(.36, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.table((0, -.20, 0), .55, .66)
    E, F = Q.cake((0, -.20, .66), .95, None, 1)
    r, fl, li = F[0]
    f0 = tuple(fl.scale)
    b = Q.burghi()
    L = Q.Lobster((1.15, .55, 0), .95, -.5, False)
    M = Q.Clam((-1.55, .55, .95), .72, .45)
    Q.table((-1.55, .6, 0), .4, .76)
    JL = swarm(8, 21, (.17, .26))
    SM = [K.prim("uv_sphere", "smk", K.pbr("smk", (.75, .80, .70), 1., alpha=.16), None, radius=.03, segments=20, ring_count=14) for _ in range(12)]

    def anim(t, lt, u):
        bb(t)
        off = seg(u, .44, .47) * (1 - seg(u, .62, .65))
        k = (1 - off) * (1 + .12 * math.sin(lt * 15)) * (1 + .8 * math.exp(-((u - .67) / .03) ** 2))
        fl.scale = tuple(max(1e-3, c * k) for c in f0)
        fl.rotation_euler = (0, .7 * seg(u, .38, .44) * (1 - off), 0)
        li.data.energy = 46 * k
        for i, o in enumerate(SM):
            q = seg(u, .46 + .008 * i, .72 + .008 * i)
            o.location = (.05 * math.sin(q * 8 + i * .4), -.20, 1.35 + .75 * q)
            o.scale = (max(1e-3, (1 + 2.5 * q) * (1 - q) * (q > 0)),) * 3
        bl = seg(u, .34, .42) * (1 - seg(u, .46, .52))
        bu(T, t, lt, b, -.52, -.05, .60, look=(.6, -.2), wide=.5 + .5 * seg(u, .62, .66), brow=.7, nod=.06 + .14 * bl, arms=(1.0, 1.3 + 1.0 * seg(u, .64, .7)), blink=lt - 1.)
        L.set(t, (.2, .2), (.2, .2), bow=.18 * bl, look=-.6)
        M.set(.4, (.8, .2))
        for i, (J, s, p) in enumerate(JL):
            a = 2 * PI * i / 8 + .25 * lt
            J.set(t + p, None, 0)
            J.E.scale = (s,) * 3
            J.E.location = (1.0 * math.cos(a), .15 + .55 * math.sin(a), 1.62 + .16 * math.sin(p) + .05 * math.sin(lt * 3.4 + p))
        cam((lerp(-.9, .6, u), lerp(-3.1, -3.7, u), lerp(1.4, 1.6, u)), (.02, 0, 1.18), 31, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_child(S, T):
    """And you, if you became a child again, what would you do first? Ziad walks along the columns, talking to us; behind one of them he disappears for a step, and out comes a Ziad half as big, who pulls a wooden duck on a string."""
    bb = Q.hall(1.05, 3.0, xs=(-3.2, 3.2))
    Q.column(0, -.35, 5, .34)
    z = Q.ziad((0, 0, 0), 0)
    s0 = tuple(z.scale)
    DK = K.empty("dck", (0, 0, 0))
    ye, og = Q.mat("dky", (.95, .56, .05), .5, coat=.4), Q.mat("dko", (.80, .18, .02), .5, coat=.4)
    K.prim("uv_sphere", "dk", ye, DK, loc=(0, 0, .15), scale=(.13, .085, .085), segments=40, ring_count=24)
    K.prim("uv_sphere", "dk", ye, DK, loc=(.11, 0, .28), radius=.065, segments=30, ring_count=20)
    K.prim("cone", "dk", og, DK, loc=(.19, 0, .275), rot=(0, PI / 2, 0), scale=(.6, 1, 1), radius1=.032, radius2=.012, depth=.05, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "dk", Q.BLACK(), DK, loc=(.135, s * .055, .30), radius=.012, segments=14, ring_count=10)
    WH = []
    for x in (-.08, .08):
        for s in (-1, 1):
            WH.append(K.prim("cylinder", "dk", og, DK, loc=(x, s * .10, .055), rot=(PI / 2, 0, 0), radius=.055, depth=.025, vertices=24))
    ST = K.prim("cylinder", "str", Q.IVORY(), None, radius=.005, depth=1, vertices=8)

    def anim(t, lt, u):
        bb(t)
        k = lerp(-1.25, 1.25, u)
        small = k > 0
        s = .56 if small else 1.
        z.scale = tuple(s * c for c in s0)
        z.location = (k, .25 if abs(k) < .6 else lerp(.25, -.05, seg(abs(k), .6, 1.1)), .02 * abs(math.sin(lt * 6)))
        z.rotation_euler.z = lerp(.75, .1, seg(abs(k), .35, .9))
        h = (.35, -.35, 1.25, -1., .4)
        zi(T, t, z, h if not small else None, (-.38, -.20, .92, -.3, .3) if small else None, 1, .3, brows=.6, yaw=-.1, blink=lt - 1.3)
        DK.location = (k - .72, -.10, 0)
        DK.rotation_euler.y = .05 * math.sin(lt * 9)
        DK.scale = (1 if k > .40 else 1e-3,) * 3
        a, b_ = Vector((k - .22, -.06, .52)), Vector((k - .56, -.10, .20))
        ST.location, ST.scale.z = (a + b_) / 2, (a - b_).length if k > .40 else 1e-3
        ST.rotation_euler = (a - b_).to_track_quat("Z", "Y").to_euler()
        cam((lerp(-.7, .7, u), lerp(-3.9, -3.3, u), lerp(1.4, .95, ease(u))), (lerp(-.45, .50, u), 0, lerp(1.22, .80, ease(seg(u, .4, .9)))), 32, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_follow(S, T):
    """Tell us in the comments, and follow us: a new guest in every film! He rolls out a red carpet towards the camera, bows, and points to a free velvet chair with the little sign; it is for you."""
    bb = Q.hall(1.1, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.chair((.55, .55, 0), -.1, 1.3)
    P = K.empty("sg", (.55, .33, .92))
    Q.box((0, .012, 0), (.19, .008, .095), Q.IVORY(), P, (-.2, 0, 0), .003)
    o = Q.tag_plane("sg", Q.IMG + "/s13_seat.png", .18, .085, P)
    o.rotation_euler.x = -.2
    CP = Q.box((0, 0, .012), (.42, 1, .010), Q.VELV(), bev=0)
    RL = K.prim("cylinder", "rl", Q.VELV(), None, rot=(0, PI / 2, 0), radius=.2, depth=.86, vertices=50)
    b = Q.burghi()
    JL = swarm(5, 31, (.16, .22))
    SP = K.light("SPOT", (.55, -.6, 4.4), 330, (1, .84, .54), .12, (.55, .5, .5), None, 24)
    SP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .03, .40))
        y = lerp(.0, -3.4, k)
        CP.location.y, CP.scale.y = y / 2, max(.01, -y / 2)
        CP.location.x = RL.location.x = .30
        r = lerp(.20, .05, k)
        RL.location.y, RL.location.z, RL.scale = y, r, (r / .2, r / .2, 1)
        RL.rotation_mode, RL.rotation_euler = "ZYX", (0, PI / 2, y / .15)
        c = ease(seg(u, .42, .55))
        bu(T, t, lt, b, -.72, lerp(-.2, .0, c), .15, look=(lerp(.2, .1, c), 0), wide=.6, brow=.6, nod=.02 + .20 * math.sin(PI * seg(u, .40, .55)), arms=(.8, lerp(1.0, 1.85, c) + .15 * math.sin(lt * 6) * c), blink=lt - 1.2)
        for i, (J, s, p) in enumerate(JL):
            J.set(t + p, None, 0)
            J.E.scale = (s,) * 3
            J.E.location = (1.2 + .45 * math.cos(p + lt * .5), .7 + .3 * math.sin(p), 1.35 + .20 * i + .06 * math.sin(lt * 3.4 + p))
        cam((lerp(-.9, .6, u), lerp(-4.4, -3.7, ease(u)), lerp(1.7, 1.4, u)), (.10, 0, 1.12), 32, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_age(S, T):
    """Burghi... you never told me, how old are you? Late; most lamps out, chairs on the tables; the two sit side by side on the edge of the stage; one bell asleep on Burghi's hat."""
    bb = Q.hall(.5, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    Q.box((0, .45, .14), (1.5, .50, .14), Q.MARB(), bev=.02)
    for x, y in ((-1.9, 1.5), (1.9, 1.6)):
        Q.table((x, y, 0), .42, .66)
        c = Q.chair((x, y, 1.30), .5, .7)
        c.rotation_euler = (PI, 0, .5)
    b, z = Q.burghi(), Q.ziad((.42, .30, .28), -.25)
    J = Pd.Jelly(.24)
    KL = K.light("SPOT", (-.5, -2.0, 3.8), 260, (1, .80, .48), .3, (0, 0, 1.), None, 38)
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        bu(T, t, lt, b, -.45, .25, .25, z=.28, look=(lerp(-.2, .7, seg(u, .3, .4)), lerp(-.3, .1, seg(u, .3, .4))), wide=.2 + .8 * seg(u, .72, .8), brow=.2, tilt=.05 * math.sin(lt), arms=(.6, .7), blink=lt - 1.)
        J.set(t * .6, None, 0)
        J.E.location = (-.44, .27, 2.22 + .02 * math.sin(lt * 2))
        J.E.rotation_euler = (0, .25, 0)
        zi(T, t, z, (.30, -.32, 1.00, -.6, .5), (-.34, -.34, 1.18, -.8, .5), ease(seg(lt, .1, .5)), .2, brows=.5, yaw=-.45, blink=lt - 1.4)
        cam((lerp(.7, -.5, u), lerp(-3.4, -2.9, u), lerp(1.4, 1.5, u)), (-.02, 0, 1.38), 32, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_three(S, T):
    """Three years. Do not tell the manager! He looks left, looks right, comes up close and lifts his hat a crack: under it a tiny cake with three candles; he claps it down again."""
    bb = Q.hall(.62, 3.4, xs=(-3.4, 3.4))
    b = Q.burghi()
    H = bpy.data.objects["dhat"]
    E, F = Q.cake((0, .02, .40), .34, H.parent, 3)
    f0 = [tuple(f.scale) for _, f, _ in F]
    for _, f, l in F:
        l.data.energy = 3

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .20, .36)) * (1 - seg(u, .62, .68))
        H.location = (.02 - .20 * k, .02 + .05 * k, .425 + .46 * k)
        H.rotation_euler = (-.07, .09 - .75 * k, 0)
        E.scale = (.34 if .16 < u < .68 else 1e-3,) * 3
        for (r, f, l), s in zip(F, f0):
            f.scale = tuple(c * (1 + .12 * math.sin(lt * 16)) for c in s)
        q = seg(u, .02, .18)
        bu(T, t, lt, b, .02, lerp(.35, -.10, ease(seg(u, .0, .3))), .05 + .30 * math.sin(q * 2 * PI) * (q < 1), look=(math.sin(q * 2 * PI) if q < 1 else .1, .05), wide=.4, brow=lerp(.5, -.5, seg(u, .5, .6)), tilt=.06, arms=(lerp(.8, 2.75, k), lerp(1.0, 2.1, seg(u, .55, .65)) + .12 * math.sin(lt * 12) * (u > .6)), blink=lt - 1.6)
        cam((lerp(-.6, .4, u), lerp(-2.8, -2.4, u), 1.5), (.02, 0, lerp(1.42, 1.50, u)), 31, roll=lerp(-.04, .05, u))
        return {}
    return anim


# ---------------------------------------------------------------- the quiet lake
def lakeside(moon=1.):
    """Night in green hills: a round dark lake as smooth as glass between steep slopes, a low moon, thin mist. Returns (water, set mist)."""
    K.world((.010, .022, .020), 1)
    G.H_.gradient((0, 60, -30), (260, 110), [(0, (.004, .02, .02)), (.30, (.02, .13, .11)), (.42, (.05, .24, .17)), (.62, (.012, .10, .11)), (1, (.003, .025, .040))], 1.)
    n = 120
    xs = np.linspace(-1, 1, n)
    v = []
    for b in xs:
        for a in xs:
            x, y = 26 * a, 14 + 26 * b
            r = math.hypot(x / 7.2, (y - 6.5) / 6.2)
            g = min(1, max(0, (y - .5) / 4))
            h = g * (1.5 * max(0, r - 1) ** .8 + .9 * K.fbm(x * .16, y * .16, 5., 4) * min(1, max(0, r - .95) * 2.5)) - .5 * (1 - g)
            v.append((x, y, h if r > .9 else -.5))
    K.mesh("hls", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], Q.mat("hls", (.035, .13, .035), .95, bump=.8, bscale=5, col2=(.09, .16, .03), cscale=.7))
    m = 130
    WA = K.mesh("lkw", [((i / (m - 1) - .5) * 18, -2 + 17 * j / (m - 1), 0) for j in range(m) for i in range(m)], [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(m - 1) for i in range(m - 1)], K.pbr("lkw", (.004, .045, .045), .03, coat=1.))
    K.prim("uv_sphere", "moo", K.pbr("moo2", (.95, .85, .55), .8, emit=(1, .82, .46), es=2.2), None, loc=(-6, 52, 12), radius=2.1, segments=60, ring_count=40)
    q = np.random.default_rng(2)
    ST = W.Dots(260, (.85, .95, .75), 2., "sta")
    ST.set(np.stack([q.uniform(-50, 50, 260), np.full(260, 56.), q.uniform(9, 40, 260)], 1), q.uniform(.03, .10, 260))
    K.light("SUN", (-5, -3, 7), 1.0 * moon, (.80, 1, .78), .03, (0, 0, 0))
    K.light("AREA", (4, -4, 5), 620 * moon, (.30, .90, .66), 3, (0, 5, 0)).visible_glossy = False
    return WA, m


def ripple(WA, m, f):
    X, Y = np.meshgrid((np.arange(m) / (m - 1) - .5) * 18, -2 + 17 * np.arange(m) / (m - 1))
    WA.data.vertices.foreach_set("co", np.stack([X, Y, f(X, Y)], 2).ravel().astype(np.float32))
    WA.data.update()


def hut(loc, s=1., rot=0., lit=True, m=None):
    """A round clay house with a thatched roof and one warm window. Returns the window material."""
    E = K.empty("hut", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    K.prim("cylinder", "hu", Q.mat("huw", (.42, .19, .07), .9, bump=.4, bscale=10), E, loc=(0, 0, .40), radius=.52, depth=.80, vertices=50)
    n, k = 70, 12
    v = []
    for j in range(k):
        q = j / (k - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .76 * (1 - q) ** .9 * (1 + .025 * math.sin(a * 19 + j * 2)) + .015
            v.append((r * math.cos(a), r * math.sin(a), .70 + .78 * q))
    K.mesh("hu", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], Q.mat("hur", (.40, .27, .08), .95, bump=1., bscale=26), E)
    Q.box((-.14, -.50, .30), (.13, .04, .30), Q.mat("hud", (.10, .035, .012), .8), E, bev=.01)
    w = m or K.pbr("huw%d" % id(E), (1, .6, .2), .5, emit=(1, .46, .10), es=3. if lit else 0)
    Q.box((.24, -.465, .48), (.085, .03, .085), w, E, (0, 0, .47), .005)
    return w


def s_lake(S, T):
    """The next film: a very quiet lake. Night, green mountains, a moon in water like glass, one empty canoe; nothing moves but the picture itself, which glides nearer."""
    WA, m = lakeside()
    CN = K.empty("cno", (1.0, 2.6, .02))
    n = 30
    v = []
    for i in range(n):
        x = -1 + 2 * i / (n - 1)
        w = .20 * (1 - abs(x) ** 2.4) + .004
        for j in range(9):
            a = PI * j / 8
            v.append((1.05 * x, w * math.cos(a), .16 + .12 * abs(x) ** 3 - .20 * (1 - abs(x) ** 4) * math.sin(a)))
    K.mesh("cno", v, [(i * 9 + j, (i + 1) * 9 + j, (i + 1) * 9 + j + 1, i * 9 + j + 1) for i in range(n - 1) for j in range(8)], Q.mat("cnm", (.24, .10, .035), .7, bump=.5, bscale=9), CN).modifiers.new("t", "SOLIDIFY").thickness = .03

    def anim(t, lt, u):
        ripple(WA, m, lambda X, Y: .004 * np.sin(X * 3 + lt) * np.sin(Y * 2.3 - lt * .7))
        CN.rotation_euler = (.02 * math.sin(lt * 1.1), 0, .5 + .05 * math.sin(lt * .5))
        cam((lerp(-1.6, .4, u), lerp(-3.6, -2.0, u), lerp(1.7, .95, ease(u))), (lerp(-.4, .2, u), 6, lerp(1.6, 1.35, u)), 36, roll=lerp(-.02, .02, u))
        return {}
    return anim


def s_out(S, T):
    """And in one night something came out of it that cannot be seen. In the middle the water starts to boil without heat, rises to a white dome; the moon in it breaks; then a wave of bent grass runs over the bank towards us, and nobody is there."""
    WA, m = lakeside(1.1)
    q = np.random.default_rng(6)
    n = 900
    D = W.Dots(n, (.70, 1, .85), .25, "fom")
    A, R0, V0, P0 = q.uniform(0, 2 * PI, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(.5, 1., n), q.uniform(0, 1, n)
    # grass on the near bank
    k = 700
    gx, gy, gh, gp = q.uniform(-3.4, 3.4, k), q.uniform(-2.6, .0, k), q.uniform(.25, .60, k), q.uniform(0, 6, k)
    GR = K.mesh("grs", [(0, 0, 0)] * (k * 5), [f for i in range(k) for f in ((i * 5, i * 5 + 1, i * 5 + 3, i * 5 + 2), (i * 5 + 2, i * 5 + 3, i * 5 + 4))], Q.mat("grs", (.07, .24, .04), .7, sss=.1))
    K.prim("uv_sphere", "bnk", Q.mat("hls", (.035, .13, .035), .95, bump=.8, bscale=5), None, loc=(0, -2.2, -1.25), scale=(7, 2.6, 1.35), segments=70, ring_count=40)

    def anim(t, lt, u):
        g = ease(seg(u, .06, .40))
        dome = lambda X, Y: np.exp(-((X - .2) ** 2 + (Y - 5.2) ** 2) / (1.1 + 1.4 * g))
        ripple(WA, m, lambda X, Y: .95 * g * dome(X, Y) * (1 + .10 * np.sin(X * 7 + lt * 9) * np.sin(Y * 6 - lt * 8)) + .06 * g * np.sin(np.hypot(X - .2, Y - 5.2) * 4 - lt * 7) * np.exp(-np.hypot(X - .2, Y - 5.2) / 4))
        r = R0 * (1.0 + .9 * g)
        x, y = .2 + r * np.cos(A), 5.2 + r * np.sin(A)
        ph = (P0 + lt * V0) % 1
        z = .95 * g * np.exp(-(r ** 2) / (1.1 + 1.4 * g)) + .55 * g * ph * (1 - ph) * 2.2
        D.set(np.stack([x, y, z], 1), .040 * g * (1 - .5 * ph) + 1e-4)
        front = lerp(.6, -3.4, seg(u, .50, .95))
        b = np.exp(-np.maximum(0, gy - front) * 1.1) * (gy > front) * (u > .5)
        lean = np.stack([.10 * np.sin(lt * 1.7 + gp) * (1 - b), -.95 * b - .06 * np.sin(lt * 23 + gp) * b], 1)
        zb = -1.25 + 1.35 * np.sqrt(np.maximum(.01, 1 - (gx / 7) ** 2 - ((gy + 2.2) / 2.6) ** 2)) - .03
        co = np.zeros((k, 5, 3))
        for i, (h, w) in enumerate(((0, -.016), (0, .016), (.55, -.012), (.55, .012), (1, 0))):
            co[:, i, 0] = gx + w + lean[:, 0] * h ** 2 * gh * 2
            co[:, i, 1] = gy + lean[:, 1] * h ** 1.6 * gh
            co[:, i, 2] = zb + gh * h * (1 - .55 * b * h)
        GR.data.vertices.foreach_set("co", co.ravel().astype(np.float32))
        GR.data.update()
        cam((lerp(1.1, -.5, u), lerp(-4.6, -5.1, u), lerp(2.3, 1.9, u)), (.1, 3, lerp(.75, .62, u)), 34, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_torches(S, T):
    """Something that cannot be seen?! And where did it go? Along the path stand burning torches; one after the other goes out, from the far end towards him; the last one is in Burghi's claw."""
    K.world((.008, .018, .016), 1)
    G.H_.gradient((0, 60, -30), (260, 110), [(0, (.004, .02, .02)), (.30, (.02, .13, .11)), (.42, (.05, .22, .15)), (.62, (.012, .10, .11)), (1, (.003, .025, .040))], 1.)
    n = 90
    v = [(24 * (i / (n - 1) - .5), -5 + 24 * j / (n - 1), .14 * K.fbm(i * .2, j * .2, 3, 4) + .10 * max(0, abs(24 * (i / (n - 1) - .5)) - 2.2)) for j in range(n) for i in range(n)]
    K.mesh("pth", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], Q.mat("pth", (.05, .14, .04), .95, bump=.7, bscale=8, col2=(.20, .12, .05), cscale=1.2))
    b = Q.burghi()
    TR = []
    PS = [(s * (1.15 + .05 * i), 9.5 - 1.75 * i) for i in range(6) for s in (-1, 1)]
    for x, y in PS:
        K.tube("trc", [(x, y, -.1), (x, y, 1.15)], .035, G.WOOD())
        r, f, l = V.candle((x, y, 1.02), .02, None, 30)
        f.scale = (4.5, 4.5, 4.0)
        TR.append((f, l))
    HL = K.empty("hld", (0, 0, 0))
    K.tube("trc", [(0, 0, -.35), (0, 0, .05)], .030, G.WOOD(), HL)
    r, f, l = V.candle((0, 0, -.06), .02, HL, 34)
    f.scale = (4., 4., 3.6)
    KL = K.light("AREA", (-2.2, -3.0, 2.8), 46, (.45, 1, .74), 1.4, (0, 0, 1.1))
    KL.visible_glossy = False

    def anim(t, lt, u):
        for i, (f_, l_) in enumerate(TR):
            k = 1 - seg(u, .10 + .055 * i, .13 + .055 * i)
            w = 1 + .15 * math.sin(lt * 17 + i * 2)
            f_.scale = (max(1e-3, 4.5 * k * w), max(1e-3, 4.5 * k * w), max(1e-3, 4. * k))
            f_.rotation_euler = (.5 * (1 - k), 0, 0)
            l_.data.energy = 30 * k * w
        k = 1 - seg(u, .86, .90)
        f.scale = (max(1e-3, 4 * k), max(1e-3, 4 * k), max(1e-3, 3.6 * k))
        l.data.energy = 34 * k * (1 + .12 * math.sin(lt * 19))
        q = seg(u, .45, .6)
        bu(T, t, lt, b, -.10, -.15, lerp(.1, .55, q) if u < .9 else .5, look=(lerp(0, .9, q), .1), wide=1, brow=.9, arms=(1.2, 2.0), shake=.5 * seg(u, .6, .8), blink=lt - 1.)
        HL.location = (.34, -.52, 1.36)
        cam((lerp(-.9, .5, u), lerp(-3.2, -3.0, u), lerp(1.5, 1.4, u)), (.08, 0, 1.24), 34, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_village(S, T):
    """To the sleeping villages. From the hill: round houses with thatched roofs in the moonlight, in each one a small warm window; the grass bends down towards them; the first window goes dark."""
    K.world((.008, .018, .016), 1)
    G.H_.gradient((0, 60, -30), (260, 110), [(0, (.004, .02, .02)), (.30, (.02, .13, .11)), (.42, (.05, .24, .17)), (.62, (.012, .10, .11)), (1, (.003, .025, .040))], 1.)
    n = 110
    H = lambda x, y: .9 * K.fbm(x * .10, y * .10, 8., 3) + .10 * max(0, -y) ** 1.5 + .035 * max(0, y - 9) ** 1.7
    v = [(40 * (i / (n - 1) - .5), -5 + 34 * j / (n - 1), H(40 * (i / (n - 1) - .5), -5 + 34 * j / (n - 1))) for j in range(n) for i in range(n)]
    K.mesh("vlg", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], Q.mat("vlg", (.035, .13, .035), .95, bump=.8, bscale=6, col2=(.14, .11, .04), cscale=.8))
    WN = []
    for i, (x, y, s) in enumerate(((-2.1, 3.2, 1.), (.1, 4.4, 1.1), (2.3, 3.4, 1.), (-3.8, 6.0, 1.05), (-1.4, 7.2, 1.), (1.5, 7.0, 1.), (4.1, 6.2, 1.1), (3.0, 9.4, 1.), (-3.0, 9.8, 1.), (.3, 10.2, 1.05))):
        m = K.pbr("vw%d" % i, (1, .6, .2), .5, emit=(1, .46, .10), es=3.)
        hut((x, y, H(x, y) - .05), s, .3 * math.sin(i * 2), True, m)
        l = K.light("POINT", (x + .28, y - .75 * s, H(x, y) + .5), 9, (1, .56, .20), .08)
        l.visible_glossy = False
        WN.append((m, l))
    K.prim("uv_sphere", "moo", K.pbr("moo2", (.95, .85, .55), .8, emit=(1, .82, .46), es=2.2), None, loc=(12, 52, 14), radius=2.0, segments=60, ring_count=40)
    K.light("SUN", (5, -2, 7), .8, (.80, 1, .78), .03, (0, 0, 0))
    K.light("AREA", (-4, -4, 6), 560, (.30, .90, .66), 3, (0, 4, 0)).visible_glossy = False
    q = np.random.default_rng(5)
    k = 800
    gx, gy, gh, gp = q.uniform(-4, 4, k), q.uniform(-2.8, 1.2, k), q.uniform(.22, .5, k), q.uniform(0, 6, k)
    gz = np.array([H(a, b) for a, b in zip(gx, gy)]) - .02
    GR = K.mesh("grs", [(0, 0, 0)] * (k * 3), [(i * 3, i * 3 + 1, i * 3 + 2) for i in range(k)], Q.mat("grs", (.07, .24, .04), .7, sss=.1))

    def anim(t, lt, u):
        front = lerp(-3.4, 1.8, seg(u, .05, .65))
        b = (gy < front) * np.exp(-np.maximum(0, front - gy) * .5)
        co = np.zeros((k, 3, 3))
        for i, (h, w) in enumerate(((0, -.016), (0, .016), (1, 0))):
            co[:, i] = np.stack([gx + w + .06 * np.sin(lt * 1.5 + gp) * h, gy + .8 * b * gh * h + .02 * np.sin(lt * 21 + gp) * b * h, gz + gh * h * (1 - .55 * b)], 1)
        GR.data.vertices.foreach_set("co", co.ravel().astype(np.float32))
        GR.data.update()
        for i, (m, l) in enumerate(WN):
            e = 1 - seg(u, .62 + .07 * i, .66 + .07 * i) if i < 3 else 1
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3. * e
            l.data.energy = 9 * e
        cam((lerp(.9, -.4, u), lerp(-4.4, -3.4, ease(u)), lerp(2.6, 2.2, u)), (0, 4, lerp(1.1, .95, u)), 36, roll=lerp(-.03, .03, u))
        return {}
    return anim
