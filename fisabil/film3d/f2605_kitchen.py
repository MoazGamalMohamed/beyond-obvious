"""FILM 26, scene 5: the volcano cooks and sneezes, the ice plays the organ, and a scholar's joke turns out to be as big as a tea pot."""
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
SOURCES = [(1, 1, "Quanta Magazine"), (5, 5, "Quanta Magazine"), (7, 7, "Quanta Magazine")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hot)), dict(t0=w(1) - .3, f=live(s_cook)), dict(t0=w(2) - .3, f=live(s_fly)), dict(t0=w(3) - .3, f=live(s_sneeze)), dict(t0=w(4) - .3, f=live(s_cold)), dict(t0=w(5) - .3, f=live(s_organ)),
            dict(t0=g(5, .52), f=live(s_under)), dict(t0=e(5) + .15, f=live(s_icicle)), dict(t0=w(6) - .25, f=live(s_tune)), dict(t0=w(7) - .3, f=live(s_monster)), dict(t0=g(7, .66), f=live(s_teapot)), dict(t0=w(8) - .3, f=live(s_hug))]


class Fire:
    """Glowing blobs that are thrown: set(t, c, k, wid)."""

    def __init__(self, n=160, seed=1, big=1., col=(1, .30, .0), es=.55):
        self.D = W.Dots(n, col, es, "n_fir")
        self.q, self.b = np.random.default_rng(seed).random((n, 5)), big

    def set(self, t, c, k=1., wid=.3, sp=.9, lean=(0, 0), on=1.):
        q = self.q
        f = (q[:, 0] + sp * t) % 1
        a = 6.283 * q[:, 1]
        r = wid * (.15 + q[:, 2]) * f
        P = np.column_stack([c[0] + r * np.cos(a) + lean[0] * f, c[1] + r * np.sin(a) + lean[1] * f, c[2] + k * 4 * (.55 + .45 * q[:, 3]) * f * (1 - f)])
        self.D.set(P, np.where(q[:, 4] < on, self.b * (.008 + .030 * q[:, 3] ** 3) * np.minimum(1, 6 * (1 - f)), 1e-5))


def s_hot(S, T):
    """This door is very hot. Light breaks out of every gap; an egg fries on the door knob; Burghi blows on his claw and hops."""
    f = G.flat((.30, .150, .042), 1, 2.6, 14, .9, 4, pipe=5, lamps=((-1.7, .9, 2.5),))
    D = G.Door((.35, 2.45, 0), (.62, .20, .022), 1.)
    G.sign(D.S, "volcano")
    gl = K.pbr("n_gap", (.9, .25, .02), .6, emit=(1, .20, .005), es=1.2)
    for p, c in (((.35, 2.52, .015), (.50, .02, .015)), ((-.135, 2.44, 1.08), (.010, .05, 1.08)), ((.838, 2.44, 1.08), (.010, .05, 1.08)), ((.35, 2.44, 2.165), (.49, .05, .010))):
        K.prim("cube", "gp", gl, None, loc=p, scale=c, size=2)
    LG = K.light("AREA", (.35, 2.2, .06), 50, (1, .36, .06), .9, (.2, 1.2, .6))
    V.lathe("egg", [(0, .0), (.10, .0), (.115, .008), (.09, .020), (0, .022)], G.IVOR(), K.empty("eg", (.735, 2.27, 1.075)), n=50)
    K.prim("uv_sphere", "eg", G.SAFF(), None, loc=(.735, 2.27, 1.10), scale=(.045, .045, .028), segments=26, ring_count=14)
    b = G.burghi()
    SM = W.Dots(70, (.62, .52, .34), .15, "n_smk")
    q = np.random.default_rng(2).random((70, 4))

    def anim(t, lt, u):
        f(t, .8)
        D.set(0, 0, .15 + .2 * abs(math.sin(5 * t)), t)
        LG.data.energy = 42 + 14 * math.sin(11 * t) * math.sin(5 * t)
        h = abs(math.sin(7 * lt)) * seg(u, .25, .35)
        bu(T, t, lt, b, -.45, 1.35, -.30, z=.03 + .16 * h, look=(.6, .1 - .4 * (u < .3)), wide=.5, brow=-.6, tilt=.12 * math.sin(7 * lt), arms=(1.2, 2.25), blink=lt - .9)
        bpy.context.view_layer.update()
        c = np.array(O.claw(1))
        g_ = (q[:, 0] + .8 * t) % 1
        P = c + np.column_stack([(q[:, 1] - .5) * .2 * g_ + .04 * np.sin(6 * g_ + 6 * q[:, 2]), (q[:, 3] - .5) * .1 * g_, .05 + .42 * g_])
        SM.set(P, (.006 + .022 * g_) * np.sin(PI * g_) + 1e-5)
        cam((lerp(1.05, -.10, u), lerp(-.55, -.40, u), lerp(1.30, 1.18, u)), (lerp(.40, .02, ease(u)), 1.8, lerp(1.18, 1.12, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def kitchen(k=1., tgt=(0, .8, 1.1), y=3.0, w=14, seed=5, wind=True):
    """The kitchen of the volcano: black iron stove with a red mouth, copper pans on a rail, terracotta tiles."""
    f = G.flat((.42, .23, .060), 2, y, w, k, seed, tgt=tgt, lamps=((-1.5, 1.2, 2.7), (1.9, 1.2, 2.7)), pipe=4)
    K.prim("cube", "st", G.IRON(), None, loc=(1.55, y - .55, .45), scale=(.62, .40, .45), size=2, bevel=.03)
    K.prim("cube", "st", K.pbr("n_sto", (.6, .10, .01), .6, emit=(1, .30, .0), es=.4), None, loc=(1.55, y - .955, .42), scale=(.36, .01, .18), size=2, bevel=.01)
    for i in range(5):
        K.tube("st", [(1.25 + .15 * i, y - .98, .22), (1.25 + .15 * i, y - .98, .62)], .012, G.IRON(), None)
    K.tube("pn", [(-3.4, y - .12, 2.05), (3.4, y - .12, 2.05)], .014, O.BRASS(), None)
    for i in range(9):
        x, s = -3.1 + .72 * i, .10 + .025 * ((i * 5) % 4)
        e = K.empty("pan", (x, y - .14, 2.03 - s - .16))
        V.lathe("pn", [(0, 0), (s, .0), (s * 1.08, .05), (s * 1.0, .05), (s * .93, .012), (0, .012)], (G.COP(), G.IRON(), O.EMER())[i % 3], e, n=50).rotation_euler = (PI / 2, 0, 0)
        K.tube("pn", [(0, -.02, s), (0, -.02, s + .17)], .012, G.COP(), e)
    return f


def pot(loc, s=1., col=None):
    """A great copper pot; returns (E, Liquid)."""
    E = K.empty("pot", loc)
    E.scale = (s,) * 3
    V.lathe("po", [(0, 0), (.26, 0), (.31, .04), (.325, .36), (.345, .365), (.345, .38), (.30, .38), (.295, .05), (0, .03)], G.COP(), E, n=90)
    for x in (-1, 1):
        K.prim("torus", "po", O.BRASS(), E, loc=(x * .36, 0, .28), rot=(PI / 2, 0, 0), major_radius=.065, minor_radius=.014, major_segments=40)
    return E, G.Liquid(.30, .05, .30, col or K.pbr("n_lvs", (.85, .20, .0), .35, emit=(1, .30, .0), es=.28, bump=.5, bscale=9), E)


def s_cook(S, T):
    """Here lives the volcano; some scholars thought it was he. The stout cook stirs a pot as big as a barrel with a paddle; the lava on his head bubbles along."""
    f = kitchen(1., (0, .9, 1.1))
    M_ = G.Tenant("volcano", (.35, 1.55, 0), -.12, 1.15)
    E, L_ = pot((.30, .62, .02), 1.25)
    F1, F2 = Fire(120, 1, .8), Fire(90, 2, .8)
    SP = K.empty("spn", (0, 0, 0))
    K.tube("sp", [(0, 0, -.30), (0, 0, .85)], .022, O.WOOD(0), SP)
    z, b = G.ziad(), G.burghi()

    def anim(t, lt, u):
        f(t, .8)
        a = 3.4 * t
        M_.set(t, (.25 * math.cos(a), -.5), .1, .3 + .3 * math.sin(3 * t), lt - 1.1, .5, .06, (.95 + .10 * math.sin(a), .95 + .1 * math.sin(a)), .05, .06 * math.sin(a))
        L_.set(t, .03 * math.sin(a), .012)
        SP.location, SP.rotation_euler = (.30 + .16 * math.cos(a), .62 + .16 * math.sin(a), .42), (.12 * math.sin(a) - .25, .14 * math.cos(a), 0)
        F1.set(t, (.35, 1.55, 1.60), .45, .35, .8)
        F2.set(t, (.30, .62, .42), .30, .30, 1.1)
        z.location, z.rotation_euler = (-.75, 1.25, 0), (0, 0, .45)
        zi(T, t, z, (.05, -.40, 1.15, -.2, .8), None, 1, yaw=.25, pitch=.02, brows=.35, blink=lt - .8)
        bu(T, t, lt, b, -1.18, .72, .75, z=.03, look=(.5, .2), wide=.4, brow=-.3, tilt=.06 * math.sin(3 * lt), arms=(1.2, 1.2), blink=lt - 1.5)
        cam((lerp(-1.25, .15, u), lerp(-1.85, -1.65, u), lerp(1.65, 1.30, u)), (lerp(-.35, -.10, u), 1.0, 1.10), 19, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_fly(S, T):
    """Your soup is flying through the window, sir! From outside in the night: the kitchen window, blob after blob comes in a bow over us; Burghi holds out an umbrella."""
    A.air("night26", 1., (0, 1.5, 1.6))
    st = O.stars(300, 71, up=True)
    K.prim("cube", "hw", mat("n_tw1", (.19, .17, .065), .9, bump=.9, bscale=8), None, loc=(0, 2.0, 2.6), scale=(9, .1, 4.2), size=2)
    K.prim("cylinder", "wi", K.pbr("n_wfl", (.9, .30, .03), .5, emit=(1, .30, .02), es=.7), None, loc=(.55, 1.93, 1.75), rot=(PI / 2, 0, 0), radius=.55, depth=.12, vertices=80)
    K.prim("torus", "wi", O.WOOD(1), None, loc=(.55, 1.87, 1.75), rot=(PI / 2, 0, 0), major_radius=.58, minor_radius=.06, major_segments=80)
    O.parquet(-3, 2.2, 9)
    M_ = G.Tenant("volcano", (.55, 2.10, .72), 0, .62)
    BL = []
    m = K.pbr("n_blb", (.85, .20, .0), .3, emit=(1, .30, .0), es=.25, bump=.5, bscale=9)
    q = random.Random(3)
    for i in range(16):
        o = K.prim("ico_sphere", "bb", m, None, radius=q.uniform(.05, .12), subdivisions=4)
        BL.append((o, i / 16, q.uniform(-1.5, 1.2), q.uniform(-.8, .9)))
    F1 = Fire(130, 4, .7)
    UM = K.empty("umb", (0, 0, 0))
    V.lathe("um", [(0, .30), (.16, .27), (.32, .17), (.42, .0), (.41, .0), (.31, .16), (0, .28)], O.EMER(), UM, n=8)
    K.tube("um", [(0, 0, -.42), (0, 0, .30)], .012, O.BRASS(), UM)
    b = G.burghi()
    K.light("POINT", (.55, 1.3, 1.8), 45, (1, .45, .12), .2)
    O.key(.9, (0, 1.2, 1.2))

    def anim(t, lt, u):
        st(t)
        M_.set(t, (-.4, -.2), .5, .8, 9, .8, .25, (1.7 + .3 * math.sin(9 * t), 1.7 - .3 * math.sin(9 * t)))
        for o, p, x, y in BL:
            g_ = (p + .62 * t) % 1
            o.location = (lerp(.55, x, g_), lerp(1.9, y - .5, g_), 1.75 + 2.6 * g_ * (1 - g_) - 1.7 * g_ ** 2)
            o.scale = (1 + .25 * math.sin(9 * t + 7 * p), 1, 1 - .25 * math.sin(9 * t + 7 * p))
        F1.set(t, (.55, 1.8, 1.75), .55, .9, .7, (0, -.7))
        bu(T, t, lt, b, -.62, .70, .35, z=.05 + .06 * abs(math.sin(6 * lt)), look=(.45, .5), wide=.6, brow=-.5, tilt=.06 * math.sin(5 * lt), arms=(1.2, 2.5), blink=lt - .9)
        bpy.context.view_layer.update()
        UM.location, UM.rotation_euler = O.claw(1) + Vector((0, 0, .42)), (.1, .12 * math.sin(7 * t), 0)
        cam((lerp(-1.35, -.30, u), lerp(-1.65, -1.45, u), lerp(.85, 1.15, u)), (lerp(-.12, .05, u), 1.1, 1.38), 18, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_sneeze(S, T):
    """He gurgles and he sneezes, but never keeps to one tone. The nose twitches, twitches... a sneeze, a column of golden sparks out of the hat, all pans dance."""
    f = kitchen(1., (0, 1.2, 1.4), seed=7)
    M_ = G.Tenant("volcano", (.0, 1.35, 0), 0, 1.15)
    F1 = Fire(420, 5, 1.0)
    z = G.ziad()

    def anim(t, lt, u):
        c = [(.34, .10), (.60, .06), (.76, .24)]
        s = sum(math.exp(-((u - a) / .035) ** 2) * (.5 + 2 * b_) for a, b_ in c)
        big = seg(u, .74, .78) * (1 - .4 * seg(u, .9, 1))
        pre = seg(u, .62, .73) * (u < .745)
        f(t, 1 + 10 * s)
        M_.set(t, (0, .3 * pre - .1), .6 * s + .1, .15 + .8 * min(1, s + big), 9 if pre + big < .1 else (.09 if big or pre > .4 else 9), .6 - 1.3 * pre, .03 + .5 * min(1.2, s), (.3 + .9 * pre + .5 * big,) * 2, -.18 * pre + .14 * big)
        F1.set(t, (0, 1.30, 1.62), .35 + 1.5 * big, .4 + .9 * big, 1.1, (0, -.3 * big), .25 + .75 * big)
        z.location, z.rotation_euler = (-1.10, 1.0, 0), (0, 0, .50)
        zi(T, t, z, (.22, -.32, 1.35 + .1 * big, -.4, .9), None, 1, yaw=.45, pitch=-.03 + .1 * big, brows=.3 + .5 * big, lids=.3 * big, lean=-.05 * big, blink=lt - .7)
        q = .03 * s
        cam((lerp(.95, .10, u) + q * math.sin(41 * t), lerp(-1.65, -1.55, u), lerp(1.05, 1.20, u) + q * math.sin(45 * t)), (lerp(-.35, -.20, u), 1.2, lerp(1.25, 1.42, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_cold(S, T):
    """And this door is cold. Icicles from the frame, frost over the brass; Burghi's claw freezes to the knocker, his cap stands stiff."""
    f = G.flat((.055, .135, .095), 1, 2.6, 14, .95, 6, pipe=5, lamps=((-1.7, .9, 2.5),), look="cold26")
    D = G.Door((.35, 2.45, 0), (.07, .30, .225), 1.)
    G.sign(D.S, "ice")
    q = random.Random(4)
    for i in range(26):
        h = q.uniform(.10, .55)
        K.prim("cone", "ic", G.ICE(), None, loc=(-.32 + 1.34 * i / 25, 2.33, 2.17 - h / 2), rot=(PI, 0, 0), radius1=q.uniform(.025, .05), radius2=.002, depth=h, vertices=9)
    for i in range(24):
        K.prim("ico_sphere", "sn", G.SNOW(), None, loc=(q.uniform(-.7, 1.4), q.uniform(2.05, 2.45), .02), scale=(q.uniform(.10, .26), q.uniform(.08, .2), q.uniform(.05, .13)), subdivisions=3)
    b, z = G.burghi(), G.ziad()
    FL = W.Dots(240, (.78, .84, .66), .35, "n_flk")
    Q_ = np.random.default_rng(5).random((240, 4))

    def anim(t, lt, u):
        f(t, .4)
        k = .04 * math.sin(38 * t)
        D.set(0, .25 + .2 * abs(math.sin(6 * lt)), .3, t)
        bu(T, t, lt, b, -.20 + .4 * k * .3, 1.62, -2.35, z=.12, look=(-.55, .0), wide=.45, brow=-.6, yaw=-.55, tilt=.08 + k, arms=(1.2, 2.3 + k), blink=lt - .8)
        z.location, z.rotation_euler = (-1.0, 1.55, 0), (0, 0, .6)
        zi(T, t, z, (.10, -.20, 1.28, -.6, .8), (-.10, -.22, 1.24, -.6, .8), 1, yaw=.3, pitch=.05, brows=.3, lids=.1, tilt=k * .6, blink=lt - 1.2)
        g_ = (Q_[:, 0] + .10 * t * (1 + Q_[:, 3])) % 1
        FL.set(np.column_stack([-2.4 + 4.8 * Q_[:, 1] + .1 * np.sin(5 * g_ + 6 * Q_[:, 2]), -.6 + 2.8 * Q_[:, 2], 2.9 * (1 - g_)]), .004 + .008 * Q_[:, 3])
        cam((lerp(1.30, .45, u), lerp(-.50, -.35, u), lerp(1.55, 1.25, u)), (lerp(-.10, -.18, u), 1.9, lerp(1.35, 1.25, u)), 19, roll=lerp(.09, -.05, u))
        return {}
    return anim


def icehall(k=1.2, tgt=(0, 1.2, 1.2)):
    """The hall of the ice: columns like frozen falls, a floor like a pond."""
    A.air("cold26", .8 * k, tgt)
    K.prim("cube", "fl", K.pbr("n_pnd", (.035, .25, .18), .06, coat=1., bump=.12, bscale=3), None, loc=(0, 3, -.05), scale=(8, 8, .05), size=2)
    dk = K.pbr("n_icd", (.020, .17, .125), .16, coat=1., sss=.2, bump=.5, bscale=3, col2=(.06, .30, .21), cscale=1.4)
    q = random.Random(8)
    for i in range(52):
        x = lerp(-10, 10, i / 51) + q.uniform(-.15, .15)
        y = 3.9 + .6 * math.sin(i * 1.7)
        P = [(x + q.uniform(-.1, .1), y, 5.4 - .9 * j) for j in range(7)]
        K.tube("cl", P, q.uniform(.22, .38), dk, None, [1.5, 1.1, .8, .7, .75, 1.0, 1.4])
    for i in range(30):
        h = q.uniform(.3, 1.1)
        K.prim("cone", "cl", G.ICE(), None, loc=(q.uniform(-3.6, 3.6), q.uniform(1.8, 3.2), 3.7 - h / 2), rot=(PI, 0, 0), radius1=.09, radius2=.004, depth=h, vertices=9)
    for x, c in ((-2.6, (1, .70, .34)), (2.6, (.55, 1, .68))):
        K.light("AREA", (x, -.6, 3.2), 120 * k, c, 1.2, tgt).visible_glossy = False
    K.light("POINT", (0, 3.0, .7), 70 * k, (.45, 1, .72), .4)


def s_organ(S, T):
    """Another idea: ice that rings like a bell. The thin organist of ice plays on frozen pipes with both hands, the hair chimes."""
    icehall()
    f = G.organ((.15, 1.75, 0), 1.15)
    M_ = G.Tenant("ice", (.15, .92, 0), PI, 1.0)
    M_.B.rotation_euler.z = 0

    def anim(t, lt, u):
        p = [7 + 5.5 * math.sin(2.3 * t), 7 + 5.5 * math.sin(3.1 * t + 2)]
        f(t, p)
        s = math.sin(2.1 * t)
        M_.set(t, (.4 * s, -.2), .1, .3, lt - 1., .4, 0, (.75 + .2 * math.sin(9 * t), .75 + .2 * math.sin(8 * t + 1)), .10 * s, .5 * math.sin(.9 * t))
        cam((lerp(-1.95, -.75, u), lerp(-.85, -1.35, u), lerp(1.05, 1.75, u)), (lerp(.0, .15, u), 1.5, 1.45), 19, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_under(S, T):
    """Or water that whistles underneath in pipes: the ice cut open; a green tube winds through it, the water shoots along it with bubbles, and Burghi comes with it."""
    A.air("cold26", .9, (0, .8, 1.))
    m = K.pbr("n_icw", (.10, .46, .34), .35, coat=.6, sss=.3, bump=1.1, bscale=1.6, col2=(.30, .70, .52), cscale=1.2)
    K.prim("cube", "ib", m, None, loc=(0, 2.2, 1.0), scale=(7, .6, 3.0), size=2)
    P = [Vector((-4.2 + .28 * i, 1.35 + .12 * math.sin(i * .9), 1.05 + .62 * math.sin(i * .55) + .25 * math.sin(i * .23 + 1))) for i in range(31)]
    X.thin(K.tube("pi", P, .34, K.pbr("n_pig", (.60, .96, .78), .04, coat=1., alpha=.16), None))
    for i in range(0, 31, 5):
        e = K.empty("rg", P[i])
        e.rotation_euler = (P[min(30, i + 1)] - P[max(0, i - 1)]).to_track_quat("Z", "Y").to_euler()
        K.prim("torus", "pi", O.BRASS(), e, major_radius=.355, minor_radius=.030, major_segments=60)
    D = W.Dots(900, (.55, .95, .72), .5, "n_wbb")
    q = np.random.default_rng(4).random((900, 5))
    A_ = np.array([tuple(p) for p in P])
    b = G.burghi()
    b.scale = (.55,) * 3
    K.light("AREA", (0, -1.4, 3.2), 170, (1, .82, .50), 1.6, (0, 1.3, 1.)).visible_glossy = False
    K.light("AREA", (2.5, -1, -.4), 90, (.5, 1, .7), 1.2, (0, 1.4, 1.)).visible_glossy = False

    def at(f):
        f = np.clip(f, 0, .9999) * 30
        i = f.astype(int)
        return A_[i] + (A_[np.minimum(30, i + 1)] - A_[i]) * (f - i)[:, None]

    def anim(t, lt, u):
        f = (q[:, 0] + (.25 + .20 * q[:, 1]) * t) % 1
        a, r = 6.283 * q[:, 2] + 6 * f, .27 * q[:, 3] ** .5
        D.set(at(f) + np.column_stack([0 * a, r * np.cos(a), r * np.sin(a)]), .005 + .020 * q[:, 4] ** 3)
        k = lerp(.18, .80, u)
        p = at(np.array([k]))[0]
        n = at(np.array([k + .02]))[0] - p
        bu(T, t, lt, b, p[0], p[1] - .02, 0, z=p[2] - .32, look=(.5, .2 * math.sin(8 * t)), wide=.9, brow=-.8, tilt=0, arms=(2.6 + .3 * math.sin(11 * t), 2.6 - .3 * math.sin(11 * t)), blink=9)
        b.rotation_euler = (0, .5 + 1.1 * math.atan2(-n[2], n[0]) + .15 * math.sin(6 * t), .1)
        cam((p[0] * .75 + lerp(-.5, .2, u), lerp(-1.55, -1.30, u), lerp(1.35, .95, u)), (p[0] * .85, 1.4, lerp(1.0, p[2], .55)), 21, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_icicle(S, T):
    """Burghi plays himself, coat tails thrown back, with great passion; above him an icicle works loose; it drops."""
    icehall()
    f = G.organ((.1, 1.75, 0), 1.0)
    b = G.burghi()
    I_ = K.prim("cone", "ici", G.ICE(), None, rot=(PI, 0, 0), radius1=.085, radius2=.004, depth=.62, vertices=10)
    K.prim("cube", "bn", G.SNOW(), None, loc=(.1, .85, .12), scale=(.36, .20, .12), size=2, bevel=.05)

    def anim(t, lt, u):
        f(t, [7 + 6 * math.sin(4.3 * t), 7 + 6 * math.sin(5.1 * t + 2)])
        h = math.sin(8 * lt)
        bu(T, t, lt, b, .1, .95, PI - .35, z=.22 + .03 * abs(h), look=(-.4, .2), wide=.1, brow=1, yaw=-.35, tilt=.22 * math.sin(4 * lt), arms=(1.75 + .5 * h, 1.75 - .5 * h), blink=9)
        k = seg(u, .62, .90)
        I_.location = (.1 + .012 * math.sin(50 * t) * (u < .62), .92, lerp(2.75, 1.98, k * k))
        cam((lerp(-1.25, -.55, u), lerp(-.65, -.95, u), lerp(1.0, 1.35, u)), (.05, 1.2, lerp(1.25, 1.60, u)), 18, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_tune(S, T):
    """A pretty tune. But not the tune of our neighbour. The icicle stands on his cap like a horn; he looks up at it slowly."""
    icehall()
    f = G.organ((-.2, 2.2, 0), 1.0)
    b = G.burghi()
    H = bpy.data.objects["b_head"]
    I_ = K.prim("cone", "ici", K.pbr("n_icd", (.020, .17, .125), .16, coat=1., sss=.2, bump=.5, bscale=3, col2=(.06, .30, .21), cscale=1.4), H, loc=(-.10, -.10, .86), radius1=.10, radius2=.004, depth=.66, vertices=10)

    def anim(t, lt, u):
        f(t, [7])
        k = ease(seg(u, .45, .65))
        bu(T, t, lt, b, 0, .8, .12, z=.05, look=(0, lerp(-.1, .95, k)), wide=lerp(.1, .6, k), brow=lerp(.6, -.6, k), tilt=lerp(.08, -.03, u), arms=(lerp(1.4, .6, k), lerp(1.2, .6, k)), blink=lt - .8)
        I_.rotation_euler = (PI + .03 * math.sin(20 * t), .05 * math.sin(17 * t) * math.exp(-2 * lt), 0)
        cam((lerp(.75, .10, u), lerp(-1.25, -.90, u), lerp(1.0, 1.25, u)), (0, .8, lerp(1.22, 1.42, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_monster(S, T):
    """One of them said as a joke: perhaps the monster of the sea! Out of green water in the lamp light rises a long neck with a tiny bowler hat, polite, hum hum."""
    F = G.Fjord(1, 1, "fjord26", .9, tgt=(0, 3, 1.))
    m = K.pbr("n_mon", (.030, .19, .115), .35, coat=.8, bump=.8, bscale=14, col2=(.12, .30, .07), cscale=5)
    E = K.empty("mon", (0, 0, 0))
    K.tube("mo", [(.9, 3.0, -.7), (.75, 2.9, .1), (.42, 2.75, .85), (.10, 2.6, 1.42), (-.18, 2.3, 1.62)], .24, m, E, [1.6, 1.25, .95, .75, .80])
    for x, r in ((1.75, .50), (2.75, .36)):
        K.prim("torus", "mo", m, E, loc=(x, 3.3, -.10), rot=(PI / 2, 0, .1), major_radius=r, minor_radius=r * .42, major_segments=70)
    H = K.empty("moh", (-.22, 2.15, 1.66), E)
    K.prim("ico_sphere", "mo", m, H, scale=(.25, .33, .21), subdivisions=5)
    K.prim("ico_sphere", "mo", m, H, loc=(0, -.26, -.05), scale=(.19, .20, .12), subdivisions=5)
    for x in (-1, 1):
        K.prim("uv_sphere", "mo", G.INK(), H, loc=(x * .06, -.45, .0), radius=.020, segments=16, ring_count=10)
    MO = K.prim("uv_sphere", "mo", G.INK(), H, loc=(0, -.435, -.085), scale=(.06, .02, .03), segments=24, ring_count=14)
    V.lathe("mo", [(.25, .0), (.26, .015), (.145, .02), (.15, .14), (.11, .20), (0, .215)], G.INK(), K.empty("mhat", (.02, .03, .175), H), n=60)
    ey = G.Z5.eyes(H, .070, .115, -.20, .10)

    def anim(t, lt, u):
        up = ease(seg(u, .0, .45))
        F.water(t, .03 * math.sin(2 * t), lambda x, y: .10 * np.sin(9 * np.hypot(x - .8, y - 3) - 7 * t) * np.exp(-np.hypot(x - .8, y - 3) * .8))
        E.location.z = lerp(-1.7, 0, up) + .03 * math.sin(2 * t)
        H.rotation_euler = (.08 * math.sin(2.2 * t) + .15, .08 * math.sin(1.7 * t), .25 * math.sin(1.1 * t))
        MO.scale.z = .012 + .035 * abs(math.sin(4 * t))
        G.Z5.look(ey, .3 * math.sin(t), -.2, .070, lt - 1.4, .2)
        cam((lerp(-.9, .15, u), lerp(-1.4, -.9, u), lerp(.45, .80, u)), (.25, 2.9, lerp(.75, 1.10, up)), 19, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_teapot(S, T):
    """... or a small dragon! On a scholar's desk the lid of the tea pot lifts: green, saffron wings, a small warm cloud."""
    f = G.flat((.105, .125, .042), 1, 2.4, 14, .9, 9, pipe=3, lamps=((-1.0, .9, 2.0),))
    K.prim("cube", "dk", O.WOOD(1), None, loc=(0, .6, .72), scale=(1.5, .6, .04), size=2, bevel=.015)
    P_ = K.empty("tpt", (.0, .55, .76))
    V.lathe("tp", [(0, 0), (.13, 0), (.22, .07), (.245, .16), (.20, .27), (.135, .31), (.12, .31), (.18, .26), (.22, .16), (0, .03)], G.RUST(), P_, n=80)
    K.tube("tp", [(-.21, 0, .12), (-.33, 0, .17), (-.38, 0, .28)], .040, G.RUST(), P_, [1.3, .9, .7])
    K.tube("tp", [(.20, 0, .24), (.34, 0, .25), (.35, 0, .12), (.22, 0, .08)], .022, G.RUST(), P_)
    L_ = K.empty("lid", (0, 0, 0))
    V.lathe("tp", [(.145, 0), (.13, .03), (.03, .065), (.03, .08), (.04, .10), (0, .115)], G.RUST(), L_, n=60)
    g_ = G.Dragonet((0, .55, .70), 1.0)
    for x, y, r in ((-.72, .42, .3), (.70, .38, -.4)):
        O.sheet((x, y, .765), .34, .44, r)

    def anim(t, lt, u):
        f(t, .3)
        k = ease(seg(u, .05, .40))
        g_.E.location.z = lerp(.44, .93, k)
        g_.set(t, seg(u, .55, .65), (.2 * math.sin(2 * t), 0), lt - .9)
        L_.location, L_.rotation_euler = (lerp(0, .06, k), .55 + .03 * k, lerp(1.07, 1.58, k) + .01 * math.sin(20 * t)), (0, .35 * k + .1 * math.sin(6 * t) * k, 0)
        cam((lerp(-.55, .20, u), lerp(-.75, -.55, u), lerp(1.10, 1.30, u)), (0, .5, lerp(1.08, 1.26, k)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_hug(S, T):
    """A small dragon! At last a scholar who understands me! Burghi dances in a circle with the dragon on his arm; it warms his cap."""
    f = G.flat((.105, .125, .042), 1, 2.6, 14, 1.05, 10, pipe=5, lamps=((-1.3, .9, 2.5), (1.4, .9, 2.5)))
    b = G.burghi()
    D = G.Dragonet((0, 0, 0), .80)

    def anim(t, lt, u):
        f(t, .5)
        a = .55 * math.sin(2.6 * lt)
        h = abs(math.sin(5.2 * lt))
        bu(T, t, lt, b, .05 + .18 * math.sin(2.6 * lt), .85, a, z=.05 + .12 * h, look=(.35, .15), wide=.4, brow=1, tilt=.12 * math.sin(5.2 * lt), arms=(2.3 + .2 * h, 1.75), blink=lt - 1.3)
        bpy.context.view_layer.update()
        m = O.claw(1)
        D.E.location, D.E.rotation_euler = m + Vector((.06, -.04, .04)), (0, .1 * math.sin(5 * lt), a + .95 + .3 * math.sin(2 * lt))
        D.set(t, max(0, math.sin(4 * lt)), (0, .2), lt - 1.7)
        cam((lerp(-.75, .30, u), lerp(-1.35, -1.05, u), lerp(1.25, 1.10, u)), (.04, .75, 1.12), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim
