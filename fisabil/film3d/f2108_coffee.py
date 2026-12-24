"""FILM 21, scene 8: the coffee bridge.

Lines: 0 B and this is the exam of courage: a bridge, and on it is coffee! | 1 Z he hates it: it tastes bitter and he takes it for a danger | 2 B he hates coffee? And he wants to work with us?! (a toe of slime touches the coffee; it jumps back) | 3 Z on the first day he hesitated for long | 4 B and on the second day? |
5 Z he hesitated less. And every day he discovers... that it does not harm him | 6 B and after six days? | 7 Z he crossed as if the coffee were not there! | 8 B wait. This is called... learning! | 9 Z yes! A creature learned that has not one brain cell in its body | 10 B and I forget the password every morning!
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
SOURCES = [(1, 1, "CNRS"), (3, 3, "CNRS"), (5, 5, "CNRS"), (7, 7, "CNRS"), (9, 9, "CNRS")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_bridge)), dict(t0=w(1) - .3, f=live(s_hates)), dict(t0=w(2) - .3, f=live(s_work)), dict(t0=e(2) + .15, f=live(s_toe)), dict(t0=w(3) - .3, f=live(s_day1)), dict(t0=w(4) - .3, f=live(s_day2)), dict(t0=w(5) - .3, f=live(s_less)),
            dict(t0=w(6) - .3, f=live(s_six)), dict(t0=w(7) - .3, f=live(s_cross)), dict(t0=w(8) - .3, f=live(s_learning)), dict(t0=w(9) - .3, f=live(s_nobrain)), dict(t0=w(10) - .3, f=live(s_password))]


Y.SKYS["cafe"] = ((.040, .022, .010), [(0, (1., .40, .07)), (.22, (.70, .24, .04)), (.42, (.20, .09, .03)), (.62, (.030, .055, .040)), (1, (.006, .035, .035))], (6, -5, 8), 1.0, (1, .74, .40))
A.SKY.update(Y.SKYS)


def COFFEE():
    return mat("y_cof", (.060, .024, .010), .85, bump=1., bscale=36, col2=(.11, .045, .016), cscale=8)


def deck(x):
    """The height of the bridge at x."""
    return 1.0 + .34 * (1 - (x / 3.2) ** 2)


class Bridge:
    """A bridge of brass and walnut from cliff to cliff, high over a warm glowing deep. The middle is thick with coffee powder; six lamps stand along the rail, one for every day: day(k)."""

    def __init__(self, coffee=True, lamps=True, front=True):
        A.air("cafe", 1.)
        for sd in (-1, 1):                                                            # the cliffs: towers of sugar cubes and biscuits
            q = random.Random(sd + 5)
            B = []
            for lv in range(15):
                for i in range(4):
                    for j in range(4):
                        B.append((sd * (3.75 + .56 * i) + q.uniform(-.05, .05), .55 + .56 * j + q.uniform(-.05, .05), .72 - .56 * lv, .265, .265, .265))
            Y.boxes("cl", B, mat("y_sug", (.80, .70, .50), .75, bump=.8, bscale=60), None, .05, 3, .04)
        q = random.Random(9)
        for i in range(12):                                                           # far towers in the haze
            x, y, h = q.uniform(-16, 16), q.uniform(8, 24), q.uniform(-2.5, 2.2)
            Y.boxes("ft", [(x + q.uniform(-.1, .1), y, h - .9 * k, .43, .43, .43) for k in range(12)], mat("y_sg2", (.38, .22, .09), .9), None, .08, i, .05)
        w_, g = Y.WALN(), Y.GOLD()
        X = np.linspace(-3.5, 3.5, 47)
        Y.boxes("br", [(x, 1.4, deck(x) - .035, .066, .52, .032) for x in X], w_, None, .02, 2, .008)
        for y in (.90, 1.90):
            K.tube("br", [(x, y, deck(x) - .09) for x in np.linspace(-3.5, 3.5, 9)], .045, g)
            if y < 1 and not front:
                continue
            K.tube("br", [(x, y, deck(x) + .36) for x in np.linspace(-3.5, 3.5, 9)], .018, g)
            for x in np.linspace(-3.3, 3.3, 12):
                K.prim("cylinder", "br", g, None, loc=(x, y, deck(x) + .15), radius=.012, depth=.42, vertices=16)
        K.tube("br", [(x, 1.4, deck(x) - .16 - .75 * (abs(x) / 3.5) ** 2) for x in np.linspace(-3.5, 3.5, 9)], .06, g)
        self.LM = []
        if lamps:
            for i in range(6):
                x = -2.5 + 1.0 * i
                K.prim("cylinder", "lm", Y.GREEN(), None, loc=(x, 1.98, deck(x) + .50), radius=.020, depth=1.05, vertices=20)
                m = K.pbr("y_dl%d" % i, (.60, .34, .10), .2, coat=.6, emit=(1, .56, .12), es=0)
                K.prim("uv_sphere", "lm", m, None, loc=(x, 1.98, deck(x) + 1.10), radius=.095, segments=30, ring_count=18)
                K.prim("cone", "lm", Y.GREEN(), None, loc=(x, 1.98, deck(x) + 1.23), radius1=.12, radius2=.02, depth=.09, vertices=40)
                l = K.light("POINT", (x, 1.86, deck(x) + 1.05), 0, (1, .66, .24), .08)
                self.LM.append((m, l))
        if coffee:
            n, m_ = 130, 40
            v = []
            for i in range(n):
                x = -2.1 + 4.2 * i / (n - 1)
                for j in range(m_):
                    y = .93 + .94 * j / (m_ - 1)
                    k = max(0, 1 - (x / 2.1) ** 6) * max(0, 1 - ((y - 1.4) / .47) ** 6)
                    v.append((x, y, deck(x) + k * (.035 + .040 * max(0, K.fbm(x * 2.2, y * 2.2, 3, 3) + .5) + .012 * K.fbm(x * 14, y * 14, 5, 2)) - .006 * (k <= 0)))
            self.C = K.mesh("cf", v, [(i * m_ + j, (i + 1) * m_ + j, (i + 1) * m_ + j + 1, i * m_ + j + 1) for i in range(n - 1) for j in range(m_ - 1)], COFFEE(), None)
        for x, y, zz, p in ((0, 2, -5, 1400), (-3, .2, -4, 500), (3, .2, -4, 500)):
            K.light("POINT", (x, y, zz), p, (1, .46, .10), 1.)

    def day(self, k):
        for i, (m, l) in enumerate(self.LM):
            a = max(0, min(1, k - i))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1. * a
            l.data.energy = 16 * a


def flake(x=3.95):
    return Y.oat(None, (x, 1.4, 1.10), .30, 2)


def s_bridge(S, T):
    """A bridge, and on it is coffee! The camera rises out of the glowing deep under the bridge; on it Burghi pours brown powder from a giant spoon."""
    G_ = Bridge()
    G_.day(0)
    flake()
    b = Y.burghi()
    SP = K.empty("sp", (0, 0, 0))
    V.lathe("sp", [(0, -.05), (.12, -.035), (.19, .015), (.182, .018), (.115, -.022), (0, -.036)], Y.STEEL(), SP, n=60, sy=.75)
    K.prim("ico_sphere", "sp", COFFEE(), SP, loc=(0, 0, .0), scale=(.15, .11, .06), subdivisions=5, radius=1)
    K.tube("sp", [(-.17, 0, .01), (-.35, 0, .06), (-.62, 0, .09)], .016, Y.STEEL(), SP)
    n = 260
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.10, .040, .014), .0, "du")
    A.key(1.3, (0, 1.4, 1.9))

    def anim(t, lt, u):
        g = math.sin(lt * 5)
        bu(T, t, lt, b, .35, 1.45, .10 * g, z=deck(.35) + .03, look=(-.3, -.4), wide=.4, brow=-.6 + .8 * (u > .5), tilt=.07 * g, arms=(1.65 + .08 * g, .6 + .9 * seg(u, .4, .5)), blink=lt - 2.)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        SP.location, SP.rotation_euler = h + Vector((-.45, -.05, .02)), (0, -.45 - .12 * g, 0)
        c = SP.location + Vector((-.16, 0, -.02))
        f = (q[:, 0] + lt * 1.5) % 1
        DU.set(np.column_stack([c.x + (q[:, 1] - .5) * .12 * (1 + f * 2), c.y + (q[:, 2] - .5) * .14 * (1 + f * 2), c.z - (c.z - deck(c.x) - .05) * f * f]), .006 + .009 * q[:, 3])
        k = ease(seg(u, 0, .7))
        cam((lerp(-2.8, -.7, k), lerp(-2.9, -2.0, k), lerp(-1.7, 2.0, k)), (lerp(.2, .10, k), 1.4, lerp(.8, 1.92, k)), lerp(20, 22, k), roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_hates(S, T):
    """He hates it: Ziad holds a spoon of coffee under the yellow one: it bends far away, one finger before its front; he sniffs it himself, shudders."""
    G_ = Bridge()
    G_.day(0)
    z = Y.ziad((0, 0, 0), 0)
    B = Y.Blob((-2.55, 1.2, deck(-2.5) + .0), None, True, 5, 2)
    SP = K.empty("sp", (0, 0, 0))
    V.lathe("sp", [(0, -.03), (.05, -.02), (.075, .008), (.070, .010), (.046, -.012), (0, -.02)], Y.STEEL(), SP, n=50, sy=.75)
    K.prim("ico_sphere", "sp", COFFEE(), SP, loc=(0, 0, .0), scale=(.058, .042, .030), subdivisions=5, radius=1)
    K.tube("sp", [(.07, 0, .005), (.15, 0, .03), (.27, 0, .045)], .008, Y.STEEL(), SP)
    A.key(1.35, (-2.2, 1.3, 1.9))

    def anim(t, lt, u):
        g = math.sin(lt * 6)
        a = ease(seg(u, .12, .32)) * (1 - ease(seg(u, .66, .78)))
        c = ease(seg(u, .70, .84))
        z.location, z.rotation_euler = (-1.75, 1.35, deck(-1.75) + .05), (0, 0, -.35)
        p = Vector((lerp(-.24, -.40, a), lerp(-.40, -.40, a), lerp(1.12, .72, a) + .30 * c))
        zi(T, t, z, (.30, -.26, 1.02 + .02 * g, .1, .2), (p.x + .06 * c, p.y + .08 * c, p.z, -.3, .9), 1, yaw=lerp(-.2, -.45, a) + .3 * c, pitch=lerp(.12, .24, a) - .2 * c, brows=.3 - 1.0 * c, blink=lt - 1.5)
        q = z.matrix_basis @ (p + Vector((.06 * c, .08 * c - .05, .03)))
        SP.location, SP.rotation_euler = q + Vector((-.22, -.04, 0)), (0, .05 * g, .35)
        ln = -.20 * a
        B.set(t, .23, .38 + .05 * a, (ln, .04 * a), ((lerp(-.26, -.40, a), -.10, lerp(.30, .50, a) + .02 * g), (lerp(.26, .10, a), lerp(-.10, -.18, a), lerp(.32, .40, a) + .03 * g * a)), .14, pw=3.)
        cam((lerp(-3.1, -1.6, ease(u)), lerp(-1.5, -1.2, u), lerp(1.75, 2.0, u)), (-2.08, 1.3, lerp(1.95, 2.02, u)), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_work(S, T):
    """He hates coffee? And he wants to work with us?! Burghi leans out of an enormous coffee cup as if it were a bath, a foam moustache, slaps the brown bath with his hand."""
    A.air("cafe", 1.)
    A.ground((50, 50), 10, .01, 3, Y.WALN())
    CU = A.CREAM()
    V.lathe("cu", [(0, .03), (.42, .03), (.50, .10), (.78, .55), (.88, 1.02), (.90, 1.04), (.92, 1.02), (.83, .52), (.55, .05), (.45, .0), (0, 0)], CU, None, n=110)
    V.lathe("cu", [(0, -.02), (1.0, -.02), (1.42, .10), (1.44, .12), (1.0, .02), (0, .02)], CU, None, n=110)
    K.prim("torus", "cu", Y.GREEN(), None, loc=(0, 0, 1.025), major_radius=.90, minor_radius=.020, major_segments=110)
    K.tube("cu", [(.82, .0, .90), (1.12, .0, .92), (1.26, 0, .70), (1.12, 0, .42), (.74, 0, .38)], .065, CU)
    n, j = 120, 30
    a, q_ = np.arange(n) * 2 * PI / n, np.linspace(0, 1, j)
    CF = K.mesh("cf", np.zeros((n * j, 3)), [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(j - 1) for k in range(n)], K.pbr("y_cf2", (.075, .026, .008), .08, coat=1.), None)
    b = Y.burghi()
    H = bpy.data.objects["b_head"]
    for s_ in (-1, 1):
        K.tube("ms", [(.01 * s_, -.335, .155), (.07 * s_, -.345, .185), (.15 * s_, -.32, .160)], .030, A.CREAM(), H, [.9, 1.1, .3])
    ST = [K.tube("sm", [(0, 0, 0)] * 5, .05, K.pbr("y_stm", (1, .84, .58), 1., alpha=.07), None, [.4, 1.3, 1.7, 1.4, .3]) for _ in range(5)]
    n2 = 60
    qq = np.random.default_rng(4).random((n2, 4))
    DR = W.Dots(n2, (.12, .042, .012), .0, "dr")
    A.key(1.35, (0, 0, 1.5))
    l = K.light("AREA", (-2.4, 1.6, 2.6), 90, (1, .66, .30), 1., (0, 0, 1.2))
    l.visible_glossy = False

    def anim(t, lt, u):
        g = math.sin(lt * 7)
        hit = max(0, math.sin(lt * 7))
        r = .865 * q_
        z_ = .93 + .012 * np.sin(q_[:, None] * 22 - t * 9) * np.ones(n)[None] * (1 - q_[:, None])
        A.put(CF, np.stack([np.outer(r, np.cos(a)), np.outer(r, np.sin(a)), z_], -1).reshape(-1, 3))
        bu(T, t, lt, b, .02, .05, .15 * math.sin(lt * 2.4), z=.44, look=(.4 * math.sin(lt * 2.4), -.1), wide=1., brow=-1, tilt=.09 * math.sin(lt * 4), nod=.05 * g, arms=(1.15 + .55 * hit, 1.15 + .55 * max(0, -g)), blink=lt - 1.1)
        f = (qq[:, 0] + lt * 1.2) % 1
        an = qq[:, 1] * 6.28
        DR.set(np.column_stack([(.30 + .55 * f) * np.cos(an), -.15 + (.30 + .5 * f) * np.sin(an), .95 + 1.7 * f * qq[:, 2] - 1.9 * f * f]), .006 + .014 * qq[:, 3])
        for i, o in enumerate(ST):
            x, y = .55 * math.cos(i * 1.3 + 1), .35 + .2 * math.sin(i * 2)
            A.pts(o, [(x + .10 * math.sin(k * 1.4 + lt * 2 + i), y, 1.0 + .34 * k) for k in range(5)])
        cam((lerp(1.2, -.6, ease(u)), lerp(-2.4, -2.1, u), lerp(1.5, 1.8, u)), (.05, 0, lerp(1.22, 1.32, u)), 22, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_toe(S, T):
    """Very close: a trembling yellow finger comes to the brown powder, touches one grain; everything jerks back; the grain stays on the tip and is shaken off."""
    G_ = Bridge(lamps=False, front=False)
    B = Y.Blob((-2.55, 1.38, deck(-2.5) + .0), None, True, 5, 2)
    n = 26
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.12, .045, .015), .0, "du")
    A.key(1.35, (-2.2, 1.3, 1.6))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .42))
        j = ease(seg(u, .46, .52))
        g = math.sin(lt * 26) * .008 * (1 - j) * k
        sh = math.sin(lt * 34) * .05 * seg(u, .55, .60) * (1 - seg(u, .82, .92))
        tip = (lerp(lerp(.20, .56, k), -.12, j) + sh, -.06 + g, lerp(lerp(.34, .17 + g, k), .62, j) + abs(sh))
        B.E.location.x = -2.55 - .22 * j
        B.set(t, .22, lerp(.30, .40, j), (lerp(.10 * k, -.16, j), 0), ((-.24, -.08, lerp(.28, .52, j)), tip), .14, pw=3.)
        f = np.clip((u - .50) * 2.2 + .0, 0, 1)
        x0 = -2.55 + .54
        DU.set(np.column_stack([x0 - .35 * f * q[:, 1] + .05 * (q[:, 2] - .5), 1.32 + .2 * (q[:, 2] - .5) * (1 + f), deck(-2.) + .10 + .9 * f * q[:, 3] - 1.2 * f * f]), (.006 + .008 * q[:, 0]) * (f > 0) + 1e-6)
        cam((lerp(-1.5, -2.1, ease(u)), lerp(.15, -.05, u), lerp(1.45, 1.62, u)), (-2.24, 1.36, lerp(1.32, 1.46, u)), 27, roll=lerp(.09, -.08, ease(seg(u, .3, .7))))
        return {}
    return anim


def s_day1(S, T):
    """On the first day he hesitated for long. The first lamp lights; the yellow one squats before the coffee, stretches, shrinks, stretches; Ziad sits on the rail beside him, chin in hand, waits, yawns."""
    G_ = Bridge()
    B = Y.Blob((-2.42, 1.32, deck(-2.4) + .0), None, True, 5, 2)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.3, (-2.2, 1.4, 1.8))

    def anim(t, lt, u):
        G_.day(ease(seg(u, .05, .18)))
        g = math.sin(lt * 3.2)
        r = max(0, g)
        B.set(t, .23, .30 - .05 * r, (.08 * g, 0), ((-.22, -.10, .24), (.24 + .16 * r, -.10, .32 - .10 * r)), .14, pw=3.)
        z.location, z.rotation_euler = (-1.62, 1.62, deck(-1.6) + .05), (0, 0, -.55)
        y = seg(u, .55, .65) * (1 - seg(u, .82, .92))
        zi(T, t, z, (lerp(.12, .10, y), lerp(-.24, -.30, y), lerp(1.32, 1.42, y), -1.2, 1.0), (-.10, -.30, 1.08 + .01 * g, -.1, .9), 1, yaw=-.25, pitch=lerp(.20, -.10, y), brows=-.3 + .9 * y, blink=lt - 1.1)
        cam((lerp(-3.4, -2.3, ease(u)), lerp(-1.0, -1.5, u), lerp(1.5, 1.95, u)), (lerp(-2.25, -2.0, u), 1.45, lerp(1.62, 1.85, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_day2(S, T):
    """And on the second day? Burghi creeps out of a sleeping bag on the bridge, nightcap over the kepi; the second lamp lights over his head and he blinks into it."""
    G_ = Bridge()
    b = Y.burghi()
    b_ = mat("y_bag", (.07, .22, .13), .85, bump=.5, bscale=14)
    n, m_ = 50, 40
    v = []
    for i in range(n):
        k = i / (n - 1)
        for j in range(m_):
            a = 2 * PI * j / m_
            r = (.34 + .03 * math.sin(k * 40)) * (1 - max(0, (k - .75) / .25) ** 3 * .95)
            v.append((-1.0 + 1.35 * k, 1.35 + r * math.cos(a), deck(-1.0 + 1.35 * k) + max(.03, .20 + r * .75 * math.sin(a))))
    K.mesh("bag", v, [(i * m_ + j, i * m_ + (j + 1) % m_, (i + 1) * m_ + (j + 1) % m_, (i + 1) * m_ + j) for i in range(n - 1) for j in range(m_)], b_, None).modifiers.new("s", "SOLIDIFY").thickness = .02
    NC = K.tube("nc", [(0, 0, 0)] * 5, .17, Y.SAFF(), None, [1.05, .95, .65, .35, .12])
    PB = K.prim("uv_sphere", "nc", A.CREAM(), None, radius=.055, segments=26, ring_count=16)
    B = Y.Blob((-2.35, 1.3, deck(-2.35)), None, True, 5, 2)
    A.key(1.3, (-1.4, 1.4, 1.9))

    def anim(t, lt, u):
        G_.day(1 + ease(seg(u, .20, .32)))
        g = math.sin(lt * 4)
        k = ease(seg(u, .0, .30))
        bu(T, t, lt, b, -1.05, 1.36, lerp(-.5, -.1, k), z=deck(-1.05) + lerp(-.35, -.02, k), look=(lerp(-.6, .1, k), lerp(-.3, .7, seg(u, .3, .4))), wide=lerp(-.5, .9, seg(u, .28, .36)), brow=lerp(-.3, 1, seg(u, .28, .36)), tilt=-.12 + .04 * g, arms=(1.2 + .5 * k, .5), blink=lt - .4 if u < .3 else lt - 1.7)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["phat"].matrix_world
        A.pts(NC, [tuple(M_ @ Vector(p)) for p in ((0, 0, .08), (0, 0, .20), (.08, .02, .32), (.22, 0, .34 + .02 * g), (.34, -.03, .20 + .04 * g))])
        PB.location = M_ @ Vector((.36, -.03, .15 + .05 * g))
        B.set(t, .22, .30, (.06 * g, 0), ((-.2, -.1, .22), (.34, -.08, .26 + .03 * g)), .14, pw=3.)
        cam((lerp(-.1, -1.5, ease(u)), lerp(-1.6, -1.3, u), lerp(1.75, 2.0, u)), (-1.2, 1.4, lerp(1.72, 1.92, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_less(S, T):
    """He hesitated less, and every day he discovers it does not harm him. We travel along the bridge: lamp three, four, five light one after the other; under each he gets further into the coffee, stops shorter; his road stays behind him."""
    G_ = Bridge()
    B = Y.Blob((-2.0, 1.32, 0), None, True, 5, 2)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.3, (0, 1.4, 1.8))
    TR = [K.prim("uv_sphere", "tr", K.pbr("y_glo", (.62, .36, .03), .12, coat=1., emit=(1, .52, .05), es=.55), None, segments=24, ring_count=12) for _ in range(40)]

    def anim(t, lt, u):
        d = 2 + 3 * seg(u, .02, .80)
        G_.day(d)
        st = [(0, -1.95), (.10, -1.95), (.24, -1.1), (.38, -1.1), (.54, .0), (.62, .0), (.86, 1.25), (1, 1.4)]
        x = float(np.interp(u, *zip(*st)))
        v_ = float(np.interp(u + .01, *zip(*st))) - x
        g = math.sin(lt * 5)
        go = min(1, v_ * 25)
        B.E.location = (x, 1.32, deck(x) + .05)
        B.set(t, .23 + .03 * go, .31 - .05 * go, (.12 * go + .04 * g * (1 - go), 0), ((lerp(-.20, -.24, go), -.12, .24), (.26 + .12 * go, -.10, .30 - .06 * go + .03 * g)), .14, pw=3.)
        for i, o in enumerate(TR):
            xx = -2.1 + .09 * i
            on = xx < x - .10
            o.location, o.scale = (xx, 1.32 + .03 * math.sin(i * 1.7), deck(xx) + .085), (.075 * on + 1e-4, (.11 + .02 * math.sin(i * 2.3)) * on + 1e-4, .014)
        zx = x + .95
        z.location, z.rotation_euler = (zx, 1.72, deck(zx) + .06 + .015 * abs(math.sin(lt * 8)) * go), (0, 0, -.75)
        zi(T, t, z, (.30, -.28, 1.04 + .02 * g, .1, .1), (-.34, -.40, 1.02 + .05 * g, .2, -.2), 1, yaw=-.25, pitch=.20, brows=.6, blink=lt - 2.4)
        cam((x + lerp(-.6, 1.1, ease(u)), lerp(-1.7, -1.5, u), deck(x) + lerp(.55, .85, u)), (x + .42, 1.4, deck(x) + lerp(.60, .68, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_six(S, T):
    """And after six days? Burghi's face close beside the sixth lamp, which has to be tapped once; it flares up and lights his big eyes."""
    G_ = Bridge()
    b = Y.burghi()
    A.key(1.2, (2.2, 1.4, 1.9))

    def anim(t, lt, u):
        fl = seg(u, .45, .48)
        G_.day(5 + fl * (.75 + .25 * math.sin(lt * 40) * (u < .6) + .25 * (u >= .6)))
        tp = max(0, math.sin(PI * seg(u, .28, .46)))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 2.02, 1.42, .35 - .2 * fl, z=deck(2.0) + .02, look=(.7 - .7 * seg(u, .6, .7), .25), wide=.3 + .7 * fl, brow=-.4 + 1.4 * fl, tilt=.08 * s, nod=-.05, arms=(.7, 1.9 + .55 * tp), blink=lt - .7)
        cam((lerp(1.1, 1.9, ease(u)), lerp(-.55, -.25, u), lerp(2.25, 2.40, u)), (2.20, 1.5, lerp(2.30, 2.36, u)), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_cross(S, T):
    """He crossed as if the coffee were not there! The yellow one shoots over the bridge like a sledge, coffee sprays left and right, straight at us, past us and onto the flake; Ziad throws his arms up."""
    G_ = Bridge()
    B = Y.Blob((-2.0, 1.36, 0), None, True, 5, 2)
    O = flake(3.75)
    z = Y.ziad((0, 0, 0), 0)
    n = 300
    q = np.random.default_rng(8).random((n, 5))
    DU = W.Dots(n, (.11, .040, .014), .0, "du")
    A.key(1.35, (1, 1.4, 1.7))

    def anim(t, lt, u):
        G_.day(6)
        k = seg(u, .02, .72)
        x = lerp(-3.0, 3.55, k ** 1.25)
        go = 1 - seg(u, .70, .76)
        g = math.sin(lt * 14)
        B.E.location = (x, 1.36 + .06 * math.sin(lt * 5) * go, deck(x) + .05 + .30 * math.sin(PI * seg(u, .64, .74)))
        B.set(t, .25, lerp(.42, .24, go), (.20 * go, 0), ((lerp(-.26, -.10, go), lerp(-.10, .30, go), lerp(.60, .34, go) + .03 * g), (lerp(.26, .46, go), -.12, lerp(.60, .24, go) - .03 * g)), .14, pw=3.)
        f = (q[:, 0] + lt * 1.6) % 1
        sd = np.where(q[:, 1] < .5, -1, 1)
        x0 = x - .10 - .7 * f
        ok = (np.abs(x0) < 2.1) * go
        DU.set(np.column_stack([x0, 1.36 + sd * (.18 + .9 * f * q[:, 2]), deck(x) + .08 + 2.0 * f * q[:, 3] - 2.2 * f * f]), (.008 + .016 * q[:, 4]) * ok + 1e-6)
        a = ease(seg(u, .68, .78))
        z.location, z.rotation_euler = (4.35, 1.75, .99), (0, 0, -.9)
        zi(T, t, z, (.40, -.10, lerp(1.15, 1.72, a) + .03 * g * a, -1.4, -.2), (-.40, -.10, lerp(1.15, 1.72, a) - .03 * g * a, -1.4, -.2), 1, yaw=-.3, pitch=.10 - .12 * a, brows=.5 + .5 * a, blink=lt - 1.)
        cam((lerp(1.0, 2.9, ease(u)), lerp(-.8, -1.7, ease(u)), lerp(1.45, 1.75, u)), (lerp(-1.4, 3.75, ease(seg(u, 0, .8))), 1.4, lerp(1.35, 1.72, u)), lerp(20, 21, u), roll=lerp(.14, -.05, ease(u)))
        return {}
    return anim


def s_learning(S, T):
    """Wait. This is called... learning! Burghi freezes on the bridge with one arm out, the camera circles him; at the word his cap jumps up and all six lamps blink."""
    G_ = Bridge()
    b = Y.burghi()
    HT = bpy.data.objects["phat"]
    h0 = HT.location.copy()
    A.key(1.35, (0, 1.4, 1.9))

    def anim(t, lt, u):
        k = seg(u, .60, .64)
        f = max(0, u - .60) / .32
        G_.day(6 if k < .5 or int(lt * 8) % 2 else 3)
        g = math.sin(lt * 9)
        HT.location = h0 + Vector((0, 0, .62 * math.sin(PI * min(1, f)))) if f > 0 else h0
        HT.rotation_euler.z = 6.28 * min(1, f)
        bu(T, t, lt, b, .15, 1.40, lerp(.7, 0, ease(seg(u, .5, .6))), z=deck(.15) + .04 + .10 * abs(math.sin(lt * 7)) * k, look=(lerp(.8, 0, k), .1), wide=lerp(-.1, 1, k), brow=lerp(-.7, 1, k), tilt=lerp(.12, .06 * g, k), arms=(lerp(.6, 2.2, k), lerp(1.8, 2.2, k)), blink=lt - .5)
        a = lerp(-.75, .35, ease(u))
        cam((.15 + 2.7 * math.sin(a), 1.4 - 2.7 * math.cos(a), lerp(1.75, 2.0, u)), (.15, 1.4, lerp(1.86, 2.05, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_nobrain(S, T):
    """A creature learned that has not one brain cell in its body. Ziad lifts the yellow one before the sixth lamp: the light shines through it: only branching rivers, nowhere a brain."""
    G_ = Bridge()
    z = Y.ziad((0, 0, 0), 0)
    m = K.pbr("y_thr", (1, .55, .07), .08, coat=1., alpha=.24, emit=(1, .46, .04), es=.04)
    B = Y.Blob((0, 0, 0), None, False, 5, 2, m)
    q = random.Random(4)
    VN = []
    for i in range(15):
        a = 2 * PI * i / 15 + q.uniform(-.15, .15)
        r = q.uniform(.13, .19)
        P = [(0, 0, .05), (.35 * r * math.cos(a), .2 * r * math.sin(a), .10 + .03 * q.random()), (.7 * r * math.cos(a + .2), .4 * r * math.sin(a), .16 + .06 * q.random()), (r * math.cos(a), .5 * r * math.sin(a), q.uniform(.08, .30))]
        VN.append(K.tube("vn", P, .011, Y.RUST(), B.E, [1.3, 1, .7, .25]))
        VN.append(K.tube("vn", [P[2], (P[2][0] * 1.2, P[2][1], P[2][2] + .04), (P[2][0] * 1.25, P[2][1], P[2][2] + .09)], .007, Y.RUST(), B.E, [1, .7, .2]))
    G = [K.prim("uv_sphere", "gr", Y.AMB(), B.E, radius=.0075, segments=12, ring_count=8) for _ in range(26)]
    gp = [(q.randrange(15), q.random(), q.uniform(.3, .6)) for _ in G]
    PP = [[bz.co.copy() for bz in v.data.splines[0].bezier_points] for v in VN[::2]]
    BL = K.light("POINT", (0, 0, 0), 4, (1, .66, .24), .10)
    A.key(1.2, (2.2, 1.4, 1.9))

    def anim(t, lt, u):
        G_.day(6)
        k = ease(seg(u, .05, .30))
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (1.95, 1.45, deck(1.95) + .05), (0, 0, .10)
        p = Vector((.0, -.42, lerp(.90, 1.00, k) + .01 * g))
        zi(T, t, z, (.20, -.40, p.z - .03, 1.3, .2), (-.20, -.40, p.z - .03, 1.3, .2), 1, yaw=.08 * g, pitch=.16, brows=.8, blink=lt - 2.)
        c = z.matrix_basis @ p
        B.E.location = c
        BL.location = c + Vector((.05, .20, .16))
        B.set(t, .21, .32, (.03 * g, 0), ((-.27, -.02, .24 + .04 * g), (.27, -.02, .24 - .04 * g)), .13, pw=3.)
        for o, (i, f, v_) in zip(G, gp):
            s_ = (f + v_ * math.sin(lt * 1.6)) % 1 * 2.99
            a, w_ = int(s_), s_ % 1
            o.location = PP[i][a].lerp(PP[i][a + 1], w_)
        cam((lerp(1.0, 2.25, ease(u)), lerp(-.75, .02, ease(u)), lerp(2.15, 2.52, u)), tuple(Vector((lerp(1.98, c.x, u), 1.25, lerp(2.28, 2.46, u)))), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_password(S, T):
    """And I forget the password every morning! A round vault door as big as a wall; Burghi hammers on the buttons; the door sticks out a brass tongue and puffs coffee powder in his face."""
    Y.office(clock=None, map_=False, window=False, desk=False, tgt=(0, 1.4, 1.2))
    g, st = Y.GOLD(), Y.STEEL()
    K.prim("cylinder", "vd", st, None, loc=(-.55, 2.75, 1.45), rot=(PI / 2, 0, 0), radius=1.15, depth=.34, vertices=120, bevel=.05)
    K.prim("torus", "vd", g, None, loc=(-.55, 2.58, 1.45), rot=(PI / 2, 0, 0), major_radius=.98, minor_radius=.035, major_segments=110)
    for i in range(16):
        a = i * PI / 8
        K.prim("cylinder", "vd", g, None, loc=(-.55 + 1.08 * math.cos(a), 2.57, 1.45 + 1.08 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.035, depth=.06, vertices=6)
    WH = K.empty("wh", (-.75, 2.48, 1.5))
    K.prim("torus", "vd", g, WH, rot=(PI / 2, 0, 0), major_radius=.34, minor_radius=.028, major_segments=80)
    for i in range(3):
        K.prim("cylinder", "vd", g, WH, rot=(0, i * PI / 3, 0), radius=.018, depth=.68, vertices=20)
    BT = []
    K.prim("cube", "vd", Y.GREEN(), None, loc=(.20, 2.52, 1.20), scale=(.19, .05, .25), size=2, bevel=.02)
    for i in range(12):
        o = K.prim("cube", "vd", Y.AMB() if i == 11 else A.CREAM(), None, loc=(.09 + .11 * (i % 3), 2.45, 1.36 - .105 * (i // 3)), scale=(.040, .022, .036), size=2, bevel=.010)
        BT.append(o)
    b = Y.burghi()
    n = 240
    q = np.random.default_rng(8).random((n, 5))
    DU = W.Dots(n, (.11, .040, .014), .0, "du")

    def anim(t, lt, u):
        g_ = math.sin(lt * 15)
        pf = seg(u, .66, .70)
        i = int(lt * 7) * 5 % 12
        for j, o in enumerate(BT):
            o.location.y = 2.45 + (.018 if j == i and u < .62 else 0)
        WH.rotation_euler.y = .25 * math.sin(lt * 12) * (u < .62)
        bu(T, t, lt, b, .48, 1.55, lerp(2.5, .25, ease(seg(u, .58, .68))) if u > .05 else 2.5, z=.12, look=(0, .1), wide=lerp(.2, 1, pf), brow=lerp(-1, 1, pf), tilt=.05 * g_ * (1 - pf), arms=(1.75 + .25 * g_ * (1 - pf), 1.75 - .25 * g_ * (1 - pf)), blink=9)
        f = np.clip((u - .66) * 3.2 * (.5 + q[:, 0]), 0, 1)
        an, r = q[:, 1] * 6.28, f * (.2 + .9 * q[:, 2])
        DU.set(np.column_stack([.30 + r * np.cos(an) * .9, 2.42 - 1.6 * f * q[:, 3], 1.22 + r * np.sin(an) * .8 - .5 * f * f]), (.008 + .018 * q[:, 4]) * (f > 0) * (1 - .6 * f) + 1e-6)
        cam((lerp(-1.0, 1.0, ease(u)), lerp(-1.2, -.7, u), lerp(1.2, 1.5, u)), (lerp(.0, .30, u), 1.9, lerp(1.22, 1.15, u)), 22, roll=lerp(-.06, .07, u))
        return {}
    return anim
