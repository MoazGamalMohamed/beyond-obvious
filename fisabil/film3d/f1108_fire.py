"""FILM 11, scene 8: the king changes his clothes. A trunk dies, the wood burns, and out of the black ground come a thousand green spears.

Lines: 0 B Ziad! this trunk is dead! | 1 Z yes. A trunk lives about a hundred years | 2 B so Mister Pando is dead?! | 3 Z no. One shirt fell out of his shirts | 4 B fire! where are the firemen? | 5 Z a moment. And look at the ground | (the smoke clears; green spears shoot up) |
6 B buds! from under the ashes! | 7 Z fire burns what is above the ground. And the root laughs below it | 8 B I want a root like this! my wheel will burn one day!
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
    import sea5 as Z5
    import space3 as S3
    import vents as VT
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fire", "s_spears")
SOURCES = [(7, 7, "NPS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dead)), dict(t0=w(1) - .3, f=live(s_rings)), dict(t0=w(2) - .3, f=live(s_mourn)), dict(t0=w(3) - .3, f=live(s_shirt)), dict(t0=w(4) - .3, f=live(s_fire)), dict(t0=w(5) - .3, f=live(s_wait)),
            dict(t0=T.we(5) + .15, f=live(s_spears)), dict(t0=w(6) - .3, f=live(s_buds)), dict(t0=w(7) - .3, f=live(s_laugh)), dict(t0=w(8) - .3, f=live(s_want))]


def s_dead(S, T):
    """Ziad! This trunk is dead! He leans on a grey bare trunk as on a door: it gives way, creaks, tips slowly with him hanging on it and crashes into the leaves; dust; his eyes come up over it."""
    G.light("gold", 1)
    G.ground()
    G.rows(5, xs=(-3.4, -2.3, -1.2, 1.6, 2.7, 3.7), y=1.4)
    TR = K.empty("tr", (.35, .55, 0))
    gy = K.pbr("dth", (.40, .37, .32), .9, bump=.9, bscale=12, col2=(.22, .20, .17), cscale=5)
    K.tube("dt", [(0, 0, 0), (.02, 0, 1.6), (-.02, 0, 3.4), (.03, 0, 5.4)], .19, gy, TR, [1.25, 1, .8, .45])
    q = random.Random(4)
    for i in range(9):
        a, h = q.uniform(0, 6), 1.9 + .36 * i
        K.tube("dt", [(0, 0, h), (.35 * math.cos(a), .35 * math.sin(a), h + .15), (.6 * math.cos(a), .6 * math.sin(a), h + .10)], .035, gy, TR, [1, .7, .2])
    for i in range(9):
        a = -2.4 + i * .25
        K.prim("ico_sphere", "dt", G.INK(), TR, loc=(.185 * math.cos(a), .185 * math.sin(a), .5 + .33 * i), rot=(0, 0, a + PI / 2), scale=(.06, .012, .02), subdivisions=3)
    b = G.burghi()
    PF = S3.puff(60, 3, .14)
    BL = G.falling(30, 5)
    d = T.we(0) - T.w(0) + .6

    def anim(t, lt, u):
        BL(t)
        s = T.amp(t, "B")
        g = seg(lt, d * .22, d * .74)
        a = 1.50 * g ** 2.6
        bo = max(0, lt - d * .74)
        TR.rotation_euler = (0, a - .05 * math.exp(-6 * bo) * math.sin(bo * 22) * (bo > 0), .25)
        r = 1.45
        x, z = .35 + r * math.sin(a) - .42 * math.cos(a), r * math.cos(a) - 1.10 + .42 * math.sin(a)
        if bo <= 0:
            place(b, lerp(-.30, x, seg(g, 0, .3)), .30, max(0, z) if g > 0 else 0, lerp(.9, .3, g))
            b.rotation_euler.y = a * .8
        else:
            place(b, 1.35, .85, -.25 + .25 * ease(seg(bo, .15, .5)), -.1)
        C.act(t, s, look=(.3, .2), wide=lerp(.3, 1., min(1, g * 3)), brow=.8, yaw=.1, nod=-.05, arms=(lerp(1.5, 2.6, min(1, g * 2)), lerp(1.8, 2.6, min(1, g * 2))), blink=lt - .35, shake=g)
        PF((1.9, .3, .1), min(1, bo / .9), 1.9)
        cam((lerp(-1.1, .9, ease(u)), lerp(-3.4, -4.0, u), lerp(1.2, 1.6, u) + .04 * math.exp(-6 * bo) * math.sin(bo * 60) * (bo > 0)), (lerp(.1, .8, ease(u)), .3, lerp(1.35, 1.05, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_rings(S, T):
    """Yes. A trunk lives about a hundred years. The cut face of the trunk like a clock without numbers: ring after ring lights up from the middle outward; Ziad's hand runs along it."""
    G.light("gold", -1)
    G.ground()
    G.rows(9, xs=(-3.6, -2.5, 2.2, 3.4), y=2.2)
    E = K.empty("cut", (.35, .35, 1.02))
    E.rotation_euler = (PI / 2 - .10, 0, -.12)
    K.prim("cylinder", "cu", K.pbr("dth", (.40, .37, .32), .9, bump=.9, bscale=12, col2=(.22, .20, .17), cscale=5), E, loc=(0, 0, -1.6), radius=.88, depth=3.2, vertices=90)
    n, m = 90, 60
    T0 = K.mesh("cu", [(0, 0, .012)] + [(.86 * k / m * (1 + .02 * math.sin(3 * a)) * math.cos(a), .86 * k / m * (1 + .02 * math.sin(3 * a)) * math.sin(a), .012) for k in range(1, m + 1) for a in (2 * PI * i / n for i in range(n))],
                [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + (k - 1) * n + i, 1 + k * n + i, 1 + k * n + (i + 1) % n, 1 + (k - 1) * n + (i + 1) % n) for k in range(1, m) for i in range(n)], G.TB.painted("rng2", .7, .1, 20.), E)
    G.TB.paint(T0, lambda c, nn: G.TB.mix((.90, .68, .38), (.50, .26, .09), .5 + .5 * math.sin(math.hypot(c.x, c.y) * 150 + 2.2 * K.fbm(c.x * 3, c.y * 3, 1, 3))))
    RG = [K.prim("torus", "rg", K.pbr("rgl", (1, .62, .12), .5, emit=(1, .52, .06), es=1.6), E, loc=(0, 0, .014), major_radius=.043 * (i + 1), minor_radius=.0045, major_segments=80, minor_segments=6) for i in range(20)]
    z = G.ziad((-.88, .0, 0), .35)
    mv = G.falling(36, 9)
    d = T.we(1) - T.w(1) + .3

    def anim(t, lt, u):
        mv(t)
        k = seg(lt, d * .22, d * .92)
        for i, o in enumerate(RG):
            f = seg(k, i / 21, i / 21 + .04)
            o.scale = (f + .001,) * 3 if f < 1 else (1, 1, 1)
            o.hide_render = f <= 0
        h = (lerp(.42, .62, k), -.22, lerp(1.05, 1.30, k), .3, .2)
        hands(z, HANG, (h, (-.34, -.12, 1.0, .1, .6)), ease(seg(lt, .0, .4)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .30, ease(seg(lt, .4, .8))), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.2, .75, ease(u)), lerp(-3.0, -2.5, u), lerp(1.5, 1.25, u)), (lerp(-.2, .05, u), .2, lerp(1.22, 1.16, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_mourn(S, T):
    """So Mister Pando is dead?! Burghi with a black ribbon round the visor and a giant handkerchief, a wreath of golden leaves over his arm; two fountains of tears; the eyes in the trunk behind him look down in surprise."""
    G.light("dusk", -1)
    G.ground("dusk")
    G.rows(13, xs=(-3.2, -2.1, 1.9, 3.0), y=1.4)
    G.aspens([(.55, .75, 0, 11.5)], False, 3, 1.2)
    E = K.empty("tf", (.55, .44, 1.95))
    e = Z5.eyes(E, .098, .110, -.02, 0)
    b = G.burghi()
    HK = K.mesh("hk", [(lerp(-.24, .24, i / 14), 0, lerp(0, -.46, j / 14)) for j in range(15) for i in range(15)], [(j * 15 + i, j * 15 + i + 1, (j + 1) * 15 + i + 1, (j + 1) * 15 + i) for j in range(14) for i in range(14)], K.pbr("hky", (.95, .90, .76), .9, col2=(.86, .30, .06), cscale=9.), None)
    base = np.array([v.co[:] for v in HK.data.vertices])
    WR = K.empty("wr", (0, 0, 0))
    for i in range(22):
        a = i * 2 * PI / 22
        o = G.leaf(WR, .07, (.22 * math.cos(a), -.02 * (i % 2), .22 * math.sin(a)), veins=False)
        o.rotation_euler = (0, -a + 1.2, .3)
    TE = W.Dots(60, (.35, .92, .85), .4, "tea")
    q = random.Random(2)
    J = [(q.random(), q.choice((-1, 1)), q.uniform(.7, 1.2)) for _ in range(60)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.25, -.20, .02 * abs(math.sin(lt * 14)), .05 * math.sin(lt * 5))
        C.act(t, s, look=(0, -.35), wide=.2, brow=-1., nod=-.12 + .10 * math.sin(lt * 7), tilt=.12 * math.sin(lt * 3.5), arms=(2.35, 1.4), blink=lt - .9, shake=.6)
        G.hold(b, HK, 1, (-.04, -.08, .16), (0, .2 * math.sin(lt * 8), 0))
        P = base.copy()
        P[:, 1] = .05 * np.sin(P[:, 0] * 14 + lt * 9) * (-P[:, 2] / .46)
        HK.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        HK.data.update()
        G.hold(b, WR, -1, (-.02, -.06, -.10), (0, 0, 0))
        M = bpy.data.objects["b_head"].matrix_world
        pts = []
        for a, sd, w in J:
            f = (a + lt * 1.5) % 1
            pts.append(M @ Vector((sd * (.17 + .50 * f * w), -.30 - .10 * f, .24 + .75 * f * w - 1.7 * f * f)))
        TE.set(pts, .019)
        Z5.look(e, -.6 + .3 * math.sin(lt * 2), -.9, .098, lt - 1.2, .35)
        E.location.z = 1.95 + .02 * math.sin(lt * 3)
        cam((lerp(.9, -.6, ease(u)), lerp(-2.8, -2.5, u), lerp(1.1, 1.5, u)), (lerp(.10, .08, u), .1, lerp(1.38, 1.42, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def shirt(col, col2, par=None, s=1.):
    """A shirt on a hanger, checked."""
    E = K.empty("shi", (0, 0, 0), par)
    E.scale = (s,) * 3
    out = [(-.10, 0), (-.26, -.06), (-.46, -.34), (-.34, -.42), (-.24, -.28), (-.24, -.78), (.24, -.78), (.24, -.28), (.34, -.42), (.46, -.34), (.26, -.06), (.10, 0), (0, -.07)]
    f_, k_ = tuple(range(len(out))), len(out)
    v = [(x, -.045, z) for x, z in out] + [(x, .045, z) for x, z in out]
    m = K.pbr("sh%.2f%.2f" % (col[0], col[1]), col, .9, bump=.5, bscale=50, sss=.05)
    K.mesh("shi", v, [f_[::-1], tuple(i + k_ for i in f_)] + [(i, (i + 1) % k_, (i + 1) % k_ + k_, i + k_) for i in range(k_)], m, E, smooth=False).modifiers.new("b", "BEVEL").width = .02
    m2 = K.pbr("st%.2f%.2f" % (col2[0], col2[1]), col2, .9)
    for i in range(4):
        K.prim("cube", "shi", m2, E, loc=(-.17 + .113 * i, -.050, -.42), scale=(.012, .002, .345), size=2)
    for i in range(5):
        K.prim("cube", "shi", m2, E, loc=(0, -.051, -.16 - .14 * i), scale=(.232, .002, .012), size=2)
    for i in range(5):
        K.prim("cylinder", "shi", K.pbr("cre", G.CREAM, .6), E, loc=(0, -.056, -.12 - .14 * i), rot=(PI / 2, 0, 0), radius=.016, depth=.008, vertices=16)
    K.tube("shi", [(-.24, 0, -.05), (0, 0, .04), (.24, 0, -.05)], .012, G.WOOD(), E)
    K.tube("shi", [(0, 0, .04), (0, 0, .10), (.03, 0, .13), (.05, 0, .10)], .007, G.GOLD(), E)
    return E


def twin(E):
    """A copy of a shirt that shares its meshes (quick to build, light to draw)."""
    N = K.empty("shi", (0, 0, 0))
    N.scale = E.scale
    for c in E.children:
        o = c.copy()
        bpy.context.scene.collection.objects.link(o)
        o.parent = N
    return N


def s_shirt(S, T):
    """No. One shirt fell out of his shirts. A clothes rail runs through the wood from trunk to trunk without end, on it checked shirts in bark, leaf and rust; one lets go, sails down before Ziad; he catches it."""
    G.light("gold", 1)
    G.ground()
    q = random.Random(6)
    G.aspens([(s * 1.75 * (1 + .04 * (i % 3)), 1.2 + 1.5 * i, 0, q.uniform(5.6, 6.8)) for i in range(12) for s in (-1, 1)], True, 5, 1.)
    G.wood(77, 110, 17, 4, 34, (5, 8), lambda a, b: abs(a) < 2.3, .7)
    cs = (((.86, .80, .62), (.22, .18, .12)), ((.92, .50, .04), (.55, .20, .02)), ((.06, .34, .22), (.85, .60, .10)), ((.62, .14, .03), (.92, .80, .55)))
    SH, MD = [], [shirt(*c, None, .95) for c in cs]
    for E in MD:
        E.location = (0, 0, -9)
    for s in (-1, 1):
        K.tube("rl", [(s * .95, -.6, 2.42), (s * .95, 20, 2.42)], .022, G.GOLD(), None)
        for i in range(34):
            E = twin(MD[(i * 3 + (s > 0)) % 4])
            E.location, E.rotation_euler = (s * .95, .35 + .42 * i, 2.31), (0, 0, s * 1.15 + q.uniform(-.1, .1))
            SH.append((E, q.random() * 6))
    FA = shirt(*cs[0], None, .95)
    z = G.ziad((.0, .25, 0), 0)
    d = T.we(3) - T.w(3) + .3
    mv = G.falling(30, 9, ((-2, 2), (-1, 8), (0, 5)))

    def anim(t, lt, u):
        mv(t)
        for E, p in SH:
            E.rotation_euler.x = .06 * math.sin(lt * 2.4 + p)
        k = seg(lt, d * .22, d * .62)
        x = lerp(.62, .16, k) + .20 * math.sin(k * 9) * (1 - k)
        FA.location = (x, -.30, lerp(2.25, 1.30, k))
        FA.rotation_euler = (.25 * math.sin(k * 8) * (1 - k), .35 * math.sin(k * 9) * (1 - k), .1)
        c = ease(seg(lt, d * .35, d * .6))
        hands(z, HANG, ((lerp(.38, .42, c), lerp(-.16, -.36, c), lerp(1.02, 1.22, c), .4, .2), (lerp(-.38, -.10, c), lerp(-.16, -.36, c), lerp(1.02, 1.22, c), .4, .2)), 1)
        K.face(z, brows=lerp(.3, .7, c), jaw=T.amp(t, "Z"), yaw=.22 * (1 - c), pitch=lerp(-.12, .02, c), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-.75, .75, ease(u)), lerp(-2.9, -2.4, u), lerp(1.9, 1.5, u)), (0, lerp(1.6, .6, u), lerp(1.55, 1.42, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_fire(S, T):
    """Fire! Where are the firemen? A wall of flames eats its way through the golden wood toward us; sparks; Burghi races across the picture with a tiny watering can, back, drops it."""
    G.light("dusk", -1)
    G.ground("dusk")
    P = G.rows(19, xs=(-3.4, -2.3, -1.2, .1, 1.2, 2.3, 3.4), y=2.0)
    q = random.Random(5)
    FP = [(x + q.uniform(-.2, .2), y - .28 + q.uniform(-.1, .1), 0, q.uniform(1.2, 2.3)) for x, y, *_ in P for _ in range(2)] + [(q.uniform(-7, 7), q.uniform(2.6, 9), 0, q.uniform(1.6, 3.4)) for _ in range(46)] + [(x + q.uniform(-.3, .3), y - .2, q.uniform(1.6, 3.8), q.uniform(.8, 1.4)) for x, y, *_ in P for _ in range(3)]
    F = G.Flames(FP, 3, 520)
    em = G.embers(110, 4)
    b = G.burghi()
    CN = K.empty("cn", (0, 0, 0))
    V.lathe("cn", [(0, 0), (.09, 0), (.10, .13), (.07, .16), (.055, .155), (0, .15)], K.pbr("prt", G.RED, .55), CN, n=36)
    K.tube("cn", [(.08, 0, .05), (.17, 0, .12), (.22, 0, .19)], .016, K.pbr("prt", G.RED, .55), CN)
    K.tube("cn", [(-.07, 0, .14), (-.15, 0, .15), (-.09, 0, .03)], .010, G.GOLD(), CN)
    DR = W.Dots(18, (.25, .90, .80), .8, "drw")

    def anim(t, lt, u):
        s = T.amp(t, "B")
        F.set(t, [seg(lt, -.4 + .035 * abs(x) + .05 * max(0, 6 - y), .5 + .035 * abs(x) + .05 * max(0, 6 - y)) for x, y, *_ in FP])
        em(t, 1.6)
        c = math.sin(lt * 3.1 - .8)
        dx = math.cos(lt * 3.1 - .8)
        place(b, .85 * c, -.15, .04 * abs(math.sin(lt * 16)), .85 * dx)
        C.act(t, s, look=(.6 * dx, .1), wide=1., brow=.7, yaw=.25 * dx, tilt=.12 * dx, arms=(1.9 + .4 * math.sin(lt * 15), 2.5 + .2 * math.sin(lt * 17)), blink=lt - 1.4, shake=.6)
        G.hold(b, CN, 1, (.02, -.05, .0), (0, .6 + .5 * math.sin(lt * 15), 0))
        w = CN.location
        DR.set([(w[0] + .26 + .25 * ((i / 18 + lt * 2) % 1), w[1] - .05, w[2] + .12 - 1.0 * ((i / 18 + lt * 2) % 1) ** 2) for i in range(18)], .014)
        cam((lerp(-1.3, 1.2, ease(u)), lerp(-3.5, -3.0, u), lerp(1.0, 1.5, u)), (lerp(-.1, .1, u), .6, lerp(1.42, 1.50, u)), 20, roll=.07 * math.sin(lt * 1.7))
        return {}
    return anim


def burnt(seed=3, x=7, n=46):
    q = random.Random(seed)
    G.black()
    G.charred([(q.uniform(-x, x), q.uniform(1.5, 16), q.uniform(.5, 3.6)) for _ in range(n)], seed)


def s_wait(S, T):
    """A moment. And look at the ground. Smoke hangs low, embers glow in black poles; Ziad comes out of it, one hand holds back Burghi's bucket, the other points down."""
    G.light("dusk", 1)
    burnt(4)
    em = G.embers(60, 7)
    F = G.Flames([(-1.9, 2.2, .1, .5), (2.2, 2.6, .1, .45), (1.1, 3.6, .1, .6), (-3.0, 3.2, .1, .5)], 2, 60)
    SM = [VT.smoke(16, i + 2, (.10, .095, .09), (.95, .55, .24), .5) for i in range(3)]
    z = G.ziad((.28, .15, 0), -.05)
    b = G.burghi()

    def anim(t, lt, u):
        em(t)
        F.set(t, .9)
        for i, P in enumerate(SM):
            VT.smoke_move(P, ((-2.4, 1.6, 2.6)[i], (3.2, 3.8, 5.5)[i], 0), t + i * 3, .28, 4.5, .10, 1.4, (.25, 0), i)
        k = ease(seg(lt, .55, .95))
        place(b, -.72, -.05, 0, .55)
        C.act(t, 0, look=(lerp(.7, .1, k), lerp(.2, -.9, k)), wide=.7, brow=lerp(.6, -.2, k), yaw=.2, nod=.18 * k, arms=(1.6, 1.8), blink=lt - .8)
        hands(z, HANG, ((lerp(.36, .44, k), lerp(-.2, -.40, k), lerp(1.1, .86, k), .3, .2), (-.46, -.30, 1.28, .7, .2)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .0, k), pitch=lerp(.0, .18, k), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(1.1, -.5, ease(u)), lerp(-3.0, -2.6, u), lerp(1.6, 1.25, u)), (lerp(-.1, -.12, u), .1, lerp(1.28, lerp(1.24, .95, seg(u, .7, 1)), u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def spears(n=2600, seed=5, x=8., y=(-1.8, 15), clear=.42, h=(.18, .55)):
    q = random.Random(seed)
    P = []
    while len(P) < n:
        a, b = q.uniform(-x, x), lerp(y[0], y[1], q.random() ** 1.5)
        if math.hypot(a, b) > clear:
            P.append((a, b, 0, q.uniform(*h)))
    return G.Spears(P, seed)


def s_spears(S, T):
    """The smoke clears. A hand's breadth above the black ground: it cracks, one green spear, two, then a wave of thousands runs away from us to the horizon, between the charred poles; the sun comes out."""
    G.light("gold", 1)
    burnt(6)
    SP = spears(4200, 7, 9., (-2.2, 16), 0)
    d = T.w(6) - .3 - T.we(5) - .15
    SM = VT.smoke(20, 4, (.16, .15, .14), (.95, .6, .3), .4)

    def anim(t, lt, u):
        g = seg(lt, d * .08, d * .95) ** 1.5 * 22

        def f(x, y):
            r = math.hypot(x, y + 1.9)
            k = seg(g - r, 0, 2.2)
            return ease(k) * (1 + .22 * math.sin(PI * k))
        SP.set(t, f)
        VT.smoke_move(SM, (3.5 + 1.5 * lt, 7, 0), t, .4, 5, .12, 1.6, (.5, 0), 1)
        k = ease(seg(u, .12, 1.))
        cam((lerp(-.35, .8, k), lerp(-2.75, -4.6, k), lerp(.26, 2.0, k)), (lerp(0, .1, k), lerp(-1.6, 3.4, k), lerp(.20, .45, k)), lerp(24, 19, k), roll=lerp(-.12, .04, k))
        return {}
    return anim


def s_buds(S, T):
    """Buds! From under the ashes! Burghi, black with soot but for two white rings round the eyes, rises out of an ash heap; round him everywhere green; one shoot lifts the visor off his head."""
    G.light("gold", -1)
    burnt(8)
    SP = spears(1700, 9, 6.5, (-1.5, 11), .5)
    b = G.burghi()
    so = K.pbr("soot", (.035, .033, .032), .95, bump=.8, bscale=30, col2=(.10, .09, .085), cscale=6)
    q = random.Random(3)
    for par, n, r in (("b_body", 26, .30), ("b_head", 26, .335)):
        P = bpy.data.objects[par]
        for i in range(n):
            v = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(.2, 1))).normalized()
            if par == "b_head" and v.y < -.25 and abs(v.x) < .75:
                continue
            c = Vector((v.x * r, v.y * r * .92, v.z * r * .84 + (.13 if par == "b_head" else 0)))
            o = K.prim("ico_sphere", "so", so, P, loc=c, scale=(q.uniform(.05, .11), q.uniform(.05, .11), .012), subdivisions=3)
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    HP = [K.prim("ico_sphere", "ah", so, None, loc=(.42 * math.cos(a), .1 + .36 * math.sin(a), .03), scale=(.20, .17, .11), subdivisions=3) for a in np.linspace(0, 6.28, 14)[:-1]]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        SP.set(t, lambda x, y: ease(seg(lt + .9 - .08 * abs(y) - .05 * abs(x), 0, .9)))
        k = ease(seg(lt, .0, .4))
        place(b, 0, .1, lerp(-.75, -.05, k) + .10 * math.sin(PI * seg(lt, .4, .75)), .5 * math.sin(lt * 2.6))
        C.act(t, s, look=(.8 * math.sin(lt * 3.2), -.4), wide=1., brow=.9, yaw=.3 * math.sin(lt * 3.2), nod=.10, arms=(2.2 + .3 * math.sin(lt * 9), 2.2 - .3 * math.sin(lt * 9)), blink=lt - 1.0)
        cam((lerp(1.1, -.8, ease(u)), lerp(-2.6, -2.9, u), lerp(.6, 1.4, u)), (0, .1, lerp(.95, 1.02, u)), 21, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_laugh(S, T):
    """Fire burns what is above the ground. And the root laughs below it. The earth cut open: above, flames on black poles; below, in the cool, the great root with a round face, eyes shut with pleasure, a wide mouth, shakes with laughter."""
    G.light("dusk", -1)
    q = random.Random(4)
    Z = G.cut(.15, 5.4, [(-9, 3, 0, 1)], look="dusk", back=0)
    G.black((90, 40), 20.15)
    PO = [(q.uniform(-6, 6), .7 + 7 * q.random() ** 1.3, q.uniform(.7, 3.2)) for _ in range(34)]
    G.charred(PO, 3)
    F = G.Flames([(x, y - .1, .05, q.uniform(.6, 1.5)) for x, y, h in PO[:26]] + [(x, .45, .05, q.uniform(.4, .9)) for x in np.linspace(-5, 5, 13)], 3, 260)
    em = G.embers(60, 9, ((-5, 5), (.3, 4), (.1, 3.5)))
    rt = K.pbr("rtg", (.95, .52, .08), .5, emit=(1, .46, .04), es=.30)
    H = K.empty("rf", (.15, -.12, -1.50))
    K.prim("ico_sphere", "rf", rt, H, scale=(.62, .30, .52), subdivisions=5)
    for i in range(12):
        a = -PI - .3 + i * (PI + .6) / 11 * 1
        K.tube("rf", [(.5 * math.cos(a), .02, .42 * math.sin(a)), (.8 * math.cos(a + .1), .03, .72 * math.sin(a + .1)), (1.15 * math.cos(a - .05), .04, 1.05 * math.sin(a - .05))], .05, rt, H, [1.3, .8, .2])
    ink = K.pbr("inkk", (.05, .04, .035), .8)
    for s in (-1, 1):
        K.tube("rf", [(s * .30, -.275, .10), (s * .20, -.315, .17), (s * .10, -.31, .10)], .020, ink, H)
        K.prim("ico_sphere", "rf", K.pbr("chk", (.98, .32, .06), .7, emit=(1, .2, .02), es=.25), H, loc=(s * .36, -.225, -.06), scale=(.07, .03, .05), subdivisions=3)
    MO = K.empty("mo", (0, -.285, -.13), H)
    K.prim("ico_sphere", "rf", K.pbr("mth", (.14, .02, .01), .7), MO, scale=(.18, .035, .12), subdivisions=4)
    K.prim("ico_sphere", "rf", K.pbr("tng", (.85, .22, .08), .6), MO, loc=(0, -.012, -.055), scale=(.10, .03, .045), subdivisions=3)
    K.light("AREA", (-.6, -3.2, -1.0), 60, (.75, 1., .85), 1.4, (0, 0, -1.4)).visible_glossy = False
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        F.set(t, 1.)
        em(t, 1.4)
        k = ease(seg(lt, d * .42, d * .62))
        sh = abs(math.sin(lt * 13)) * k
        H.location.z = -1.50 + .035 * sh
        H.scale = (1 + .03 * sh, 1, 1 - .04 * sh)
        H.rotation_euler = (0, .07 * math.sin(lt * 6.5) * k, 0)
        MO.scale = (lerp(.7, 1.1, k), 1, .25 + .85 * sh + .2 * k)
        cam((lerp(-1.3, .7, ease(u)), lerp(-4.7, -3.8, u), lerp(1.5, -.7, k)), (lerp(-.2, .12, u), .1, lerp(1.0, -1.05, k)), lerp(20, 22, k), roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_want(S, T):
    """I want a root like this! My wheel will burn one day! He hugs his wheel like a child, blows on it, plants himself with it in the earth between the shoots and waits to grow; a small flame sits on the pencil behind his ear."""
    G.light("gold", 1)
    burnt(12)
    SP = spears(1500, 11, 6.5, (-1.5, 11), .62)
    b = G.burghi()
    er = K.pbr("ert", (.24, .10, .03), .95, bump=1., bscale=12)
    for a in np.linspace(0, 6.28, 12)[:-1]:
        K.prim("ico_sphere", "eh", er, None, loc=(.30 * math.cos(a), .02 + .26 * math.sin(a), .02), scale=(.14, .12, .10), subdivisions=3)
    F = G.Flames([(0, 0, 0, .17)], 2)
    CAN = K.empty("cn", (0, 0, 0))
    V.lathe("cn", [(0, 0), (.09, 0), (.10, .13), (.07, .16), (0, .15)], K.pbr("prt", G.RED, .55), CAN, n=36)
    K.tube("cn", [(.08, 0, .05), (.17, 0, .12), (.22, 0, .19)], .016, K.pbr("prt", G.RED, .55), CAN)
    DR = W.Dots(26, (.25, .90, .80), .8, "drw")
    d = T.we(8) - T.w(8) + 1.0

    def anim(t, lt, u):
        s = T.amp(t, "B")
        SP.set(t, lambda x, y: 1.)
        k = ease(seg(lt, d * .30, d * .42))
        gr = seg(lt, d * .80, d * .97)
        place(b, 0, 0, lerp(.02, -.30, k) + .06 * ease(gr), .12 * math.sin(lt * 2))
        C.act(t, s, look=(lerp(0, .2, k), lerp(-.7, .8 if gr > 0 else -.1, k)), wide=.7, brow=lerp(-.6, .9, k), nod=lerp(.15, -.08, k), tilt=.08 * math.sin(lt * 3), arms=(lerp(1., 2.35, k), 1.2), blink=lt - 1.2)
        G.hold(b, CAN, 1, (-.05, -.05, .05), (0, lerp(0, .75, k) * -1, PI))
        w = CAN.location
        DR.set([(w[0] - .24 - .10 * ((i / 26 + lt * 2) % 1), w[1] - .05, w[2] + .10 - .9 * ((i / 26 + lt * 2) % 1) ** 2) for i in range(26)], .013 * k + .0001)
        M = bpy.data.objects["b_head"].matrix_world
        F.P = [(*(M @ Vector((.33, -.14, .22))), .17)]
        F.set(t, 1. if lt < d * .9 else 0.02)
        cam((lerp(-1.0, .8, ease(u)), lerp(-2.4, -2.7, u), lerp(.8, 1.3, u)), (0, 0, lerp(.92, .98, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim
