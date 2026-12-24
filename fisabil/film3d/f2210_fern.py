"""FILM 22, scene 10: the restaurant of the burnt wood.

Lines: 0 B why does it come to a burnt wood? | 1 Z the fire passed through here, and after it grew new leaves, tender | 2 B at your service! I will be its waiter (it sniffs: no; then munches the fern) | 3 Z it is picky! It eats only one kind: fern | 4 B have you seen the bill? |
5 Z I have seen its stomach! Its last meal is still inside it, as big as a football | 6 B a lunch, millions of years old! | 7 Z in it chewed leaves, a little charcoal, and small stones that grind the food | 8 B like my cooking! | 9 Z and the rings of a twig say: it was summer | 10 B why are you sad? |
11 Z because it was its last meal. Only hours are left
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(1, 1, "Royal Society Open Science 2020"), (3, 3, "Royal Society Open Science 2020"), (5, 5, "Royal Society Open Science 2020"), (7, 7, "Royal Society Open Science 2020"), (9, 9, "Royal Society Open Science 2020"), (11, 11, "Royal Society Open Science 2020")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_burnt)), dict(t0=w(1) - .3, f=live(s_fire)), dict(t0=(w(1) + e(1)) / 2, f=live(s_sprout)), dict(t0=w(2) - .3, f=live(s_waiter)), dict(t0=e(2) + .1, f=live(s_no)), dict(t0=w(3) - .3, f=live(s_menu)), dict(t0=w(4) - .3, f=live(s_bill)),
            dict(t0=w(5) - .3, f=live(s_stomach)), dict(t0=w(6) - .3, f=live(s_lunch)), dict(t0=w(7) - .3, f=live(s_plate)), dict(t0=w(8) - .3, f=live(s_cook)), dict(t0=w(9) - .3, f=live(s_twig)), dict(t0=w(10) - .3, f=live(s_sad)), dict(t0=w(11) - .3, f=live(s_hours))]


def burnt(seed=1, n=26, green=70, k=1., clear=1.5):
    """The burnt wood: black trunks like organ pipes, ash like snow, and everywhere small coiled new ferns, bright green. Returns (Ferns, coils)."""
    A.air("burnt", k)
    g = mat("bu_g", (.16, .135, .090), .95, bump=.8, bscale=6, col2=(.060, .050, .032), cscale=.9)
    h = A.ground((70, 60), 18, .10, seed, g, 160)
    q = random.Random(seed)
    bk = mat("bu_t", (.030, .024, .018), .75, bump=1.6, bscale=16, col2=(.070, .055, .040), cscale=6)
    em = K.pbr("bu_e", (1, .30, .03), .5, emit=(1, .26, .02), es=4.)
    c = 0
    while c < n:
        x, y = q.uniform(-10, 10), q.uniform(2.6, 17)
        if abs(x) < clear + .04 * y:
            continue
        c += 1
        H_0 = q.uniform(2.6, 6.5)
        l = q.uniform(-.35, .35)
        K.tube("bu", [(x, y, -.2), (x + l * .3, y, H_0 * .5), (x + l, y, H_0)], q.uniform(.10, .21), bk, None, [1.4, .9, .35])
        for j in range(q.randint(1, 4)):
            z0, a = H_0 * q.uniform(.35, .85), q.uniform(0, 6.28)
            d = q.uniform(.35, .9)
            K.tube("bu", [(x + l * z0 / H_0, y, z0), (x + l * z0 / H_0 + d * .6 * math.cos(a), y + d * .6 * math.sin(a), z0 + .10), (x + l * z0 / H_0 + d * math.cos(a), y + d * math.sin(a), z0 + .35 * d)], .045, bk, None, [1, .7, .15])
        if c % 5 == 0:
            K.prim("uv_sphere", "bu", em, None, loc=(x + .06, y - .15, q.uniform(.2, 1.2)), scale=(.022, .014, .05), segments=12, ring_count=8)
    P = []
    while len(P) < green:
        x, y = q.uniform(-7, 7), q.uniform(.4, 13)
        if abs(x) < clear * .75:
            continue
        P.append((x, y, h(x, y) - .02, q.uniform(.22, .62), "f"))
    G = [K.pbr("bu_n%d" % i, a, .45, coat=.4, col2=b, cscale=2., sss=.25) for i, (a, b) in enumerate((((.10, .42, .04), (.22, .56, .06)), ((.20, .46, .03), (.36, .58, .07)), ((.05, .32, .06), (.12, .46, .08))))]
    F = Y.Ferns(P, seed, G)
    CO = []
    for i in range(26):
        x, y = q.uniform(-4, 4), q.uniform(-.6, 6)
        if abs(x) < clear * .6:
            x += math.copysign(clear * .7, x)
        s = q.uniform(.5, 1.1)
        a0 = q.uniform(0, 6)
        P_ = [(0, 0, 0), (.02, 0, .12), (.03, 0, .24)] + [(.03 - .055 + .055 * (1 - f) * math.cos(9 * f), 0, .27 + .055 * (1 - f) * math.sin(9 * f)) for f in np.linspace(0, .92, 16)]
        o = K.tube("co", [(s * a * math.cos(a0), s * a * math.sin(a0), s * c_) for a, _, c_ in P_], .012 * s, G[i % 3], None, [1.2] * 3 + [1.] * 8 + [.5] * 8)
        o.location = (x, y, h(x, y))
        CO.append(o)
    n_ = 160
    D_ = W.Dots(n_, (.46, .43, .35), .0, "as")
    r_ = np.random.default_rng(seed).random((n_, 4))

    def tick(t, k=1.):
        F.set(t, k)
        f = (r_[:, 2] + t * (.05 + .05 * r_[:, 3])) % 1
        D_.set(np.column_stack([-4 + 8 * r_[:, 0] + .3 * np.sin(t + 6 * r_[:, 3]), -1 + 6 * r_[:, 1], 3.2 * (1 - f)]), .006 + .006 * r_[:, 3])
    return tick, F, CO, bk


def s_burnt(S, T):
    """Why does it come to a burnt wood? Black columns, ash falls like snow; Burghi writes his name into the ash of a trunk: his claw is black; far off the copper giant walks between the columns."""
    tick, F, CO, bk = burnt(1)
    N = Y.Nodo((1., 8, 0), -.8)
    b = Y.burghi(False)
    A.key(1.2, (0, .5, 1.))

    def anim(t, lt, u):
        tick(t)
        N.E.location = (lerp(2.6, 1.2, u), lerp(8.4, 6.6, u), 0)
        N.set(t, walk=lt * 1.1, look=(.2, .2), lid=.3)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, lerp(-1.5, -.45, ease(seg(u, .0, .5))), .40, lerp(.8, .1, ease(seg(u, .4, .6))), look=(lerp(.5, 0, seg(u, .5, .6)), .2), wide=.5, brow=.7, tilt=.06 * s, arms=(1.0, 1.6 + .2 * s), blink=lt - 1.)
        cam((lerp(-2.4, -.4, ease(u)), lerp(-3.0, -2.5, u), lerp(1.8, 1.1, u)), (lerp(.4, .2, u), 2.5, lerp(1.35, 1.3, u)), 21, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_fire(S, T):
    """The fire passed through here: the same wood, some time before: a front of flames runs from the left to the right between the trunks, sparks fly; behind it it is black."""
    tick, F, CO, bk = burnt(2, 22, green=1)
    n = 34
    FM = []
    m1, m2 = K.pbr("fi1", (.05, .01, .001), .9, emit=(1, .15, .002), es=.62), K.pbr("fi2", (.05, .02, .001), .9, emit=(1, .42, .01), es=1.0)
    q = random.Random(4)
    for i in range(n):
        e = K.empty("fm", (0, 0, 0))
        for m, s in ((m1, 1.), (m2, .55)):
            prof = [(0, 0), (.16 * s, .05 * s), (.22 * s, .22 * s), (.16 * s, .52 * s), (.07 * s, .86 * s), (.0, 1.15 * s)]
            o = V.lathe("fm", prof, m, e, n=18)
            o.location = (0, -.05 * (s < 1), 0)
        FM.append((e, q.uniform(-1.6, 1.6), q.uniform(1.8, 7), q.uniform(.7, 1.9), q.uniform(0, 6)))
    n_ = 260
    D_ = W.Dots(n_, (1, .42, .06), 5., "sk")
    r_ = np.random.default_rng(3).random((n_, 4))
    LL = [K.light("POINT", (0, 3, 1.), 420, (1, .42, .08), .6) for _ in range(2)]

    def anim(t, lt, u):
        tick(t)
        X = lerp(-4.5, 5.0, u)
        for i, (e, dx, y, s, p) in enumerate(FM):
            f = .82 + .22 * math.sin(lt * 11 + p) + .1 * math.sin(lt * 19 + 2 * p)
            e.location = (X + dx * 1.3, y, -.05)
            e.scale = (s * (1.1 - .1 * f), s, s * f)
            e.rotation_euler = (0, .22 * math.sin(lt * 6 + p) + .16, p)
        f = (r_[:, 2] + lt * (.35 + .3 * r_[:, 3])) % 1
        D_.set(np.column_stack([X - 2 + 4 * r_[:, 0] - 1.6 * f + .3 * np.sin(6 * f + 9 * r_[:, 3]), 1.5 + 5 * r_[:, 1], .2 + 3.8 * f]), .012 * (1 - f) + 1e-4)
        for i, l in enumerate(LL):
            l.location = (X + (i - .5) * 2, 2.6, 1.1)
            l.data.energy = 380 * (1 + .25 * math.sin(lt * 14 + i))
        cam((lerp(-.9, .9, ease(u)), lerp(-2.9, -2.5, u), lerp(.8, 1.4, u)), (lerp(-.7, 1.0, u), 3, lerp(1.35, 1.5, u)), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_sprout(S, T):
    """And after it grew new leaves, tender: close over the ash: green coils push it up and roll out like party horns; one lifts a burnt twig."""
    tick, F, CO, bk = burnt(3, 18, green=26, clear=.6)
    G = [o for o in CO]
    q = random.Random(5)
    BG = []
    for i in range(13):
        e = K.empty("bg", (-1.2 + .2 * i + q.uniform(-.06, .06), .2 + .55 * abs(math.sin(i * 2.2)), 0))
        CV = K.tube("bg", [(0, 0, 0)] * 26, .020, CO[i % 3].data.materials[0], e, [1.2] * 8 + [.9] * 10 + [.35] * 8)
        BG.append((e, CV, q.uniform(.45, .85), q.uniform(0, .3), q.uniform(-.5, .5)))
    TW = K.tube("tw", [(-.16, 0, 0), (0, .01, .01), (.18, 0, .02)], .014, bk)
    A.key(1.3, (0, .4, .4))

    def anim(t, lt, u):
        tick(t)
        for i, (e, CV, H0, d, a) in enumerate(BG):
            k = ease(seg(u, d, d + .60))
            L0 = H0 * lerp(.12, 1, k)
            c = lerp(11, 1.6, k)
            p, th = np.zeros(2), PI / 2
            P = []
            for j in range(26):
                f = j / 25
                P.append((p[0] * math.cos(a), p[0] * math.sin(a), p[1] - .02))
                th -= (c * f ** 2.2 + .15) * (1 / 25) * 2.2
                p = p + L0 / 25 * np.array((math.cos(th), math.sin(th)))
            A.pts(CV, P)
            e.rotation_euler = (0, .05 * math.sin(lt * 2 + i), 0)
        k = ease(seg(u, BG[6][3], BG[6][3] + .6))
        TW.location, TW.rotation_euler = (BG[6][0].location.x + .04, BG[6][0].location.y, .03 + BG[6][2] * lerp(.12, .92, k)), (0, .15 * math.sin(lt * 3), .3)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.15, -.95, u), lerp(.18, .42, u)), (lerp(-.1, .05, u), .4, lerp(.16, .36, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def cloche():
    E = K.empty("clo", (0, 0, 0))
    V.lathe("cl", [(.20, 0), (.195, .06), (.165, .13), (.10, .175), (.02, .19), (0, .19)], K.pbr("cl_s", (.60, .57, .46), .12, .95), E, n=70)
    K.prim("uv_sphere", "cl", Y.BRASS(), E, loc=(0, 0, .215), radius=.026, segments=20, ring_count=14)
    return E


def tray():
    E = K.empty("tra", (0, 0, 0))
    V.lathe("tr", [(0, 0), (.24, 0), (.275, .018), (.27, .026), (.235, .010), (0, .010)], K.pbr("cl_s", (.60, .57, .46), .12, .95), E, n=70)
    return E


def bow():
    E = K.empty("bow", (0, 0, 0))
    m = mat("bow_m", (.06, .20, .10), .5, coat=.3)
    for q in (-1, 1):
        K.prim("cone", "bw", m, E, loc=(q * .055, 0, 0), rot=(0, -q * PI / 2, 0), radius1=.048, radius2=.012, depth=.10, vertices=24)
    K.prim("uv_sphere", "bw", m, E, radius=.022, segments=16, ring_count=10)
    return E


def s_waiter(S, T):
    """At your service! I will be its waiter: bow tie, a napkin over the arm, a table made of a stump with a cloth and a candle; he lifts the silver cover: under it lies one pine cone."""
    tick, F, CO, bk = burnt(4)
    N = Y.Nodo((.95, 3.6, 0), -.50)
    b = Y.burghi(False)
    TR, CL, BW = tray(), cloche(), bow()
    K.prim("cylinder", "tb", bk, None, loc=(.95, .55, .28), radius=.30, depth=.60, vertices=22)
    n, m = 60, 12
    v = [(.95 + r * math.cos(a), .55 + r * math.sin(a), .60 - (0 if j < 5 else .045 * (j - 4) ** 1.2) + .012 * math.sin(7 * a) * (j > 4)) for j, r in enumerate(np.r_[np.linspace(0, .33, 5), .345 + .018 * np.arange(7)]) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]
    K.mesh("tb", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("tb_c", (.36, .075, .012), .9), None)
    K.prim("cylinder", "tb", Y.CREAM(), None, loc=(1.05, .50, .70), radius=.026, depth=.19, vertices=24)
    FL = K.prim("uv_sphere", "tb", K.pbr("cd_f", (1, .62, .14), .4, emit=(1, .56, .10), es=8.), None, loc=(1.05, .50, .83), scale=(.013, .013, .034), segments=16, ring_count=12)
    K.light("POINT", (1.05, .40, .86), 5, (1, .60, .18), .02)
    CN = K.empty("cn", (0, 0, 0))
    for i in range(60):
        f = i / 59
        a = i * 2.4
        r = .055 * math.sin(PI * (.12 + .84 * f)) ** .8
        K.prim("uv_sphere", "cn", mat("cn_m", (.24, .12, .045), .8), CN, loc=(r * math.cos(a), r * math.sin(a), .02 + .15 * f), rot=(0, .9, a), scale=(.024, .017, .008), segments=12, ring_count=8)
    NP = K.mesh("np", [(-.075 + .15 * i / 7, .012 * math.sin(i), -.30 * j / 5) for i in range(8) for j in range(6)], [(i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1) for i in range(7) for j in range(5)], Y.CREAM())
    A.key(1.3, (0, .4, 1.1))

    def anim(t, lt, u):
        tick(t)
        N.set(t, look=(-.15, .12), jaw=.04, lid=.2, eye=(-.3, -.2))
        FL.scale.z = .034 * (1 + .15 * math.sin(lt * 17))
        s = math.sin(lt * 3)
        k = ease(seg(u, .55, .72))
        bow_ = math.sin(PI * seg(u, .18, .45))
        bu(T, t, lt, b, -.15, .20, .15, look=(lerp(-.1, .5, k), .1), wide=.3, brow=.4, tilt=.03 * s, nod=.35 * bow_, arms=(1.45, lerp(.9, 2.2, k)), blink=lt - 1.)
        bpy.context.view_layer.update()
        BW.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, -.17, -.29))
        h_ = bpy.data.objects["b_hand.-1"].matrix_world.translation
        TR.location = h_ + Vector((-.06, -.06, .05))
        CN.location = TR.location + Vector((0, 0, .008))
        c = TR.location + Vector((0, 0, .012))
        g = bpy.data.objects["b_hand.1"].matrix_world.translation
        CL.location = c.lerp(g + Vector((0, -.05, -.24)), k)
        CL.rotation_euler = (0, .35 * k, 0)
        NP.location = h_ + Vector((.13, -.03, .02))
        cam((lerp(-1.1, .25, ease(u)), lerp(-2.3, -2.0, u), lerp(1.2, 1.3, u)), (lerp(.1, .18, u), .4, lerp(1.0, 1.06, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_no(S, T):
    """The giant sniffs at the cone: pushes the tray away with its nose; turns its head slowly and munches the small green fern beside it with half-closed eyes."""
    tick, F, CO, bk = burnt(5)
    N = Y.Nodo((.55, 2.35, 0), -.22)
    TR = tray()
    CN = K.prim("uv_sphere", "cn", mat("cn_m", (.24, .12, .045), .8, bump=1.5, bscale=40), None, scale=(.05, .05, .085), segments=30, ring_count=20)
    K.prim("cylinder", "tb", bk, None, loc=(.25, .28, .26), radius=.30, depth=.54, vertices=22)
    F2 = Y.Ferns([(-.55, .55, 0, .62, "f"), (-.75, .95, 0, .5, "f")], 4, [K.pbr("bu_n0", (.10, .42, .04), .45, coat=.4, col2=(.22, .56, .06), cscale=2., sss=.25)] * 3)
    A.key(1.3, (0, .6, .9))

    def anim(t, lt, u):
        tick(t), F2.set(t, 1 + 2 * (u > .6))
        sn = math.sin(lt * 14) * .02 * (u < .28)
        p = ease(seg(u, .28, .44))
        k = ease(seg(u, .46, .66))
        N.set(t, look=(lerp(.12 + .20 * p, -.42, k), lerp(.10 + sn, .26, k)), jaw=Y.chew(t, 1.2) * (u > .62) + .03, lid=lerp(.15, .62, seg(u, .64, .74)), eye=(lerp(0, -.5, k), .1))
        f = seg(u, .34, .52)
        TR.location = (.25 + .70 * f, .24, .545 - 1.0 * seg(f, .45, 1) ** 2 * .5)
        TR.rotation_euler = (0, 1.2 * seg(f, .45, 1), 0)
        CN.location = TR.location + Vector((.45 * seg(f, .3, 1), 0, .05))
        CN.rotation_euler = (PI / 2, 3 * f, 0)
        cam((lerp(1.0, -.75, ease(u)), lerp(-1.55, -1.3, u), lerp(1.05, .85, u)), (lerp(.35, -.05, ease(u)), .7, lerp(.68, .62, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_menu(S, T):
    """It is picky! It eats only one kind: fern. Ziad opens a menu card as big as a door: on it five drawings: palm, cone, reed, horsetail: all crossed out with one stroke; the fern gets a golden ring."""
    tick, F, CO, bk = burnt(6)
    N = Y.Nodo((-1.4, 3.8, 0), .55)
    z = Y.ziad((0, 0, 0), 0)
    E = K.empty("me", (.42, .42, 1.18))
    E.rotation_euler = (-.08, 0, -.12)
    K.prim("cube", "me", mat("me_l", (.17, .055, .018), .6, bump=.5, bscale=40), E, loc=(0, .02, 0), scale=(.47, .015, .66), size=2, bevel=.02)
    K.prim("cube", "me", Y.PAPER(), E, scale=(.43, .012, .62), size=2, bevel=.01)
    ink = Y.INK()

    def dr(P, r=.0065, m=ink, tp=None):
        return K.tube("me", [(x, -.017, z_) for x, z_ in P], r, m, E, tp)
    c = (-.21, .36)                                                              # tree fern palm
    dr([(c[0], c[1] - .17), (c[0] + .01, c[1])], .010)
    for a in np.linspace(-1.5, 1.5, 7):
        dr([(c[0] + .01, c[1]), (c[0] + .01 + .09 * math.sin(a), c[1] + .07 * math.cos(a) + .02), (c[0] + .01 + .15 * math.sin(a), c[1] + .06 * math.cos(a) - .05)])
    c = (.21, .36)                                                               # cone
    for i in range(6):
        w_ = .085 * math.sin(PI * (.16 + .13 * i))
        dr([(c[0] - w_, c[1] - .13 + .05 * i), (c[0], c[1] - .16 + .05 * i), (c[0] + w_, c[1] - .13 + .05 * i)], .009)
    c = (-.21, -.02)                                                             # horsetail
    dr([(c[0], c[1] - .16), (c[0], c[1] + .16)], .008)
    for i in range(6):
        for q in (-1, 1):
            dr([(c[0], c[1] - .12 + .045 * i), (c[0] + q * (.10 - .012 * i), c[1] - .07 + .045 * i)], .005)
    c = (.21, -.02)                                                              # reed
    for d in (-.06, 0, .06):
        dr([(c[0] + d * .3, c[1] - .16), (c[0] + d, c[1] + .12)], .005)
        dr([(c[0] + d, c[1] + .05), (c[0] + d * 1.2, c[1] + .15)], .016)
    X_ = []
    for cx, cz in ((-.21, .36), (.21, .36), (-.21, -.02), (.21, -.02)):
        X_.append(dr([(cx - .15, cz - .13), (cx + .15, cz + .14)], .012, mat("y_ru", (.52, .085, .012), .35, coat=.7)))
    c = (0, -.40)                                                                # fern
    gn = mat("me_g", (.08, .30, .05), .6)
    dr([(c[0] - .17, c[1] - .10), (c[0], c[1] + .02), (c[0] + .20, c[1] + .06)], .008, gn)
    for i in range(12):
        f = i / 11
        x, y = lerp(-.14, .18, f), -.40 + lerp(-.075, .058, f) + .02 * math.sin(PI * f)
        for q in (-1, 1):
            l = .085 * (1 - .75 * f)
            dr([(x, y), (x + .3 * l, y + q * l)], .008, gn, [1.2, .2])
    RG = dr([(c[0] + .27 * math.cos(a), c[1] + .155 * math.sin(a)) for a in np.linspace(1.6, 7.9, 60)], .010, K.pbr("bo_g", (1, .50, .08), .3, emit=(1, .34, .02), es=.7))
    A.key(1.3, (0, .3, 1.2))

    def anim(t, lt, u):
        tick(t)
        N.set(t, look=(.1, .3), jaw=Y.chew(t), lid=.4)
        for i, o in enumerate(X_):
            o.data.bevel_factor_end = max(.001, seg(u, .16 + .09 * i, .22 + .09 * i))
        RG.data.bevel_factor_end = max(.001, ease(seg(u, .58, .80)))
        i = min(3, max(0, int((u - .14) / .09)))
        tx = [(-.21, .36), (.21, .36), (-.21, -.02), (.21, -.02)][i] if u < .55 else (.12, -.32)
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.52, .30, 0), (0, 0, .55)
        p = z.matrix_basis.inverted() @ (E.matrix_basis @ Vector((tx[0] - .12, -.10, tx[1])))
        zi(T, t, z, (min(p.x, .55), p.y, p.z, -.5, .1), (-.26, -.28, 1.06 + .02 * g, .3, .3), 1, yaw=.25, pitch=.06, brows=.8, blink=lt - 1.9)
        cam((lerp(-.85, .55, ease(u)), lerp(-2.1, -1.7, u), lerp(1.3, 1.25, u)), (lerp(.0, .16, u), .4, lerp(1.17, 1.12, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bill(S, T):
    """Have you seen the bill? A strip of bark rolls out of Burghi's claw, over the table, over the giant's back, away over the ash."""
    tick, F, CO, bk = burnt(7)
    N = Y.Nodo((1.55, 3.2, 0), -PI / 2 + .35)
    b = Y.burghi(False)
    BW = bow()
    n = 70
    P0 = [Vector((.02, -.10, 1.02)), Vector((.18, -.06, .72)), Vector((.45, .15, .12)), Vector((.85, .7, .05)), Vector((1.1, 1.6, .55)), Vector((1.3, 2.6, 1.66)), Vector((1.5, 3.6, 1.68)), Vector((1.6, 4.7, .5)), Vector((1.4, 6, .05)), Vector((.6, 8, .05))]
    s0 = np.r_[0, np.cumsum([(P0[i + 1] - P0[i]).length for i in range(9)])]
    X = np.linspace(0, s0[-1], n)
    C_ = np.stack([np.interp(X, s0, [p[i] for p in P0]) for i in range(3)], 1)
    for _ in range(6):
        C_[1:-1] = (C_[:-2] + 2 * C_[1:-1] + C_[2:]) / 4
    ST = K.mesh("bi", np.zeros((2 * n, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], mat("bi_p", (.72, .54, .30), .9, bump=.6, bscale=20))
    LN = mat("bi_l", (.12, .06, .025), .9)
    LL = [K.prim("cube", "bl", LN, None, scale=(1, 1, 1), size=1) for _ in range(26)]
    A.key(1.3, (0, .4, 1.1))

    def anim(t, lt, u):
        tick(t)
        N.set(t, look=(-.2, .25), jaw=Y.chew(t), lid=.45)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -.25, .20, .20, look=(.5, -.2), wide=.8, brow=1, tilt=.05 * s, arms=(.9, 1.75), blink=lt - .9)
        bpy.context.view_layer.update()
        BW.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, -.17, -.29))
        k = ease(seg(u, .08, .92)) * s0[-1]
        f = np.minimum(X, k)
        C = np.stack([np.interp(f, X, C_[:, i]) for i in range(3)], 1)
        h_ = np.array(bpy.data.objects["b_hand.1"].matrix_world.translation)
        w_ = np.exp(-X / .25)[:, None]
        C = C * (1 - w_) + (h_ + np.array([0, -.04, 0]) - np.array([0, 0, 1.]) * X[:, None]) * w_
        d = np.gradient(C, axis=0)
        sd = np.cross(d, [0, 0, 1.]) + np.array([1e-6, 0, 0])
        sd /= np.linalg.norm(sd, axis=1)[:, None] + 1e-9
        V_ = np.empty((2 * n, 3))
        V_[0::2], V_[1::2] = C - .11 * sd, C + .11 * sd
        ST.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        ST.data.update()
        for i, o in enumerate(LL):
            a = .12 + i * .16
            o.hide_render = a > k - .1
            if a < k:
                p = Vector([np.interp(a, X, C[:, j]) for j in range(3)])
                q = Vector([np.interp(a + .06, X, C[:, j]) for j in range(3)]) - p
                nz = Vector([np.interp(a, X, sd[:, j]) for j in range(3)])
                q.normalize()
                nn = nz.cross(q)
                M_ = Matrix((nz, q, nn)).transposed().to_4x4()
                o.matrix_world = Matrix.Translation(p + nn * .004) @ M_ @ Matrix.Diagonal((.13 + .03 * math.sin(i * 3), .02, .003, 1))
        cam((lerp(-1.0, .15, ease(u)), lerp(-1.9, -2.2, u), lerp(1.25, 1.8, u)), (lerp(.0, .45, u), lerp(.4, 1.6, u), lerp(1.02, .95, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def ball(loc, s=1.):
    """Its stomach: a grey clump of stones as big as a football. Returns the root."""
    E = K.empty("sto", loc)
    E.scale = (s,) * 3
    q = random.Random(2)
    K.prim("uv_sphere", "so", mat("so_m", (.13, .115, .075), .9, bump=1.2, bscale=14), E, scale=(.195, .155, .15), segments=50, ring_count=34)
    for i in range(150):
        a, c = q.uniform(0, 6.28), q.uniform(-1, 1)
        r = math.sqrt(1 - c * c)
        k = .018 + .018 * q.random()
        K.prim("uv_sphere", "so", mat("so%d" % (i % 4), ((.36, .28, .17), (.20, .19, .14), (.46, .36, .22), (.17, .11, .06))[i % 4], .5, coat=.3), E, loc=(.195 * r * math.cos(a), .155 * r * math.sin(a), .15 * c), scale=(k, k * .8, k * .7), segments=14, ring_count=10)
    return E


def s_stomach(S, T):
    """I have seen its stomach! Its last meal is still inside it, as big as a football. Ziad balances the grey clump on his finger like a ball; behind him the stone sleeper appears in the wood like a picture in smoke."""
    tick, F, CO, bk = burnt(8)
    z = Y.ziad((0, 0, 0), 0)
    B_ = ball((0, 0, 0))
    N = Y.Nodo((.9, 3.0, .0), -PI / 2 + .2, 1., kind="stone", front=True)
    N.set(0, lid=1.)
    A.key(1.3, (0, .2, 1.2))
    K.light("AREA", (.9, 1.0, 3.0), 120, (1, .74, .38), 1.2, (.9, 3, .6)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        g = math.sin(lt * 2.4)
        k = ease(seg(u, .05, .22))
        z.location, z.rotation_euler = (-.40, .25, 0), (0, 0, .35)
        h_ = Vector((lerp(.26, .42, k), lerp(-.30, -.42, k), lerp(1.05, 1.36, k) + .012 * g))
        j = abs(math.sin(lt * 2.7)) * .16 * seg(u, .45, .55) * (1 - seg(u, .85, .92))
        zi(T, t, z, (h_.x, h_.y, h_.z, 0, -1.2), (-.26, -.30, 1.10 + .04 * g, .4, .3), 1, yaw=.25, pitch=-.02, brows=.8, blink=lt - 2.2)
        B_.location = z.matrix_basis @ (h_ + Vector((.02, -.05, .24 + j)))
        B_.rotation_euler = (0, .1, lt * 2.2)
        cam((lerp(-1.0, .40, ease(u)), lerp(-2.0, -1.65, u), lerp(1.45, 1.4, u)), (lerp(.0, .08, u), .2, lerp(1.24, 1.30, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_lunch(S, T):
    """A lunch, millions of years old! Burghi opens his own lunch tin: cobweb, dust, a sandwich as hard as stone; he knocks with it: tock tock."""
    tick, F, CO, bk = burnt(9)
    b = Y.burghi(False)
    K.prim("cylinder", "tb", bk, None, loc=(0, -.38, .22), radius=.42, depth=.46, vertices=22)
    TN = K.pbr("ln_t", (.52, .20, .03), .25, .7, coat=.5)
    BX = K.empty("bx", (0, -.40, .46))
    for x, y, sx, sy in ((0, -.12, .20, .008), (0, .12, .20, .008), (-.20, 0, .008, .12), (.20, 0, .008, .12)):
        K.prim("cube", "ln", TN, BX, loc=(x, y, .055), scale=(sx, sy, .055), size=2, bevel=.004)
    LD = K.empty("ld", (0, .12, .11), BX)
    K.prim("cube", "ln", TN, LD, loc=(0, -.12, 0), scale=(.205, .125, .010), size=2, bevel=.008)
    SA = K.empty("sa", (0, 0, 0))
    for z_, m in ((-.028, mat("sa_b", (.50, .40, .22), .95, bump=1., bscale=40)), (0, mat("sa_g", (.16, .22, .09), .9)), (.028, mat("sa_b", (.50, .40, .22), .95, bump=1., bscale=40))):
        P = [(-.09, -.06), (.09, -.06), (.0, .10)]
        K.mesh("sa", [(x, z_ + d, y) for d in (-.013, .013) for x, y in P], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], m, SA, smooth=False)
    DU = Y.dust(260, (0, -.40, .62), (.30, .2, .3), 5, (.55, .50, .36))
    A.key(1.4, (0, .0, 1.))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .05, .25))
        LD.rotation_euler.x = -1.9 * k
        DU(lt - .25)
        q = ease(seg(u, .35, .52))
        kn = abs(math.sin(lt * 9)) * seg(u, .60, .64)
        bu(T, t, lt, b, 0, .20, .0, look=(-.15 * q, -.55 + .1 * q), wide=.5, brow=.9, tilt=.04 * math.sin(lt * 3), nod=.10, arms=(1.25 + .30 * q - .12 * kn, .9), blink=lt - 1.)
        bpy.context.view_layer.update()
        h_ = bpy.data.objects["b_hand.-1"].matrix_world.translation
        SA.location = Vector((0, -.40, .52)).lerp(h_ + Vector((.02, -.06, .0)), q)
        SA.rotation_euler = (0, .3 * q + .3 * kn, .15)
        cam((lerp(.65, -.45, ease(u)), lerp(-1.75, -1.5, u), lerp(1.25, 1.1, u)), (0, .0, lerp(.82, .88, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_plate(S, T):
    """In it chewed leaves, a little charcoal, and small stones that grind the food. Seen from above: three heaps on a silver tray: green shreds, black crumbs, round pebbles; then the pebbles roll in a ring and grind the green like a mill."""
    A.air("burnt", 1.)
    A.ground((12, 12), 3, .05, 2, mat("bu_g", (.16, .135, .090), .95, bump=.8, bscale=6, col2=(.060, .050, .032), cscale=.9))
    TR = tray()
    TR.scale = (4.2,) * 3
    TR.location = (0, .6, .02)
    q = np.random.default_rng(3)
    n = 260
    G = K.pbr("bu_n0", (.10, .42, .04), .45, coat=.4, col2=(.22, .56, .06), cscale=2., sss=.25)
    v, f = [], []
    LP = []
    for i in range(n):
        a, r = q.uniform(0, 6.28), abs(q.normal(0, .11))
        LP.append((-.42 + r * math.cos(a), .72 + r * math.sin(a), .085 + .13 * math.exp(-(r / .12) ** 2) * q.random(), q.uniform(0, 6.28), q.uniform(.03, .07), a))
        f.append(tuple(range(4 * i, 4 * i + 4)))
    LE = K.mesh("lp", np.zeros((4 * n, 3)), f, G, None, smooth=False)
    CO_ = [Y.stone((.44 + .10 * q.normal(), .72 + .09 * q.normal(), .10), .022 + .02 * q.random(), i, mat("co_k", (.018, .015, .012), .6, bump=1.2, bscale=60)) for i in range(20)]
    ST = []
    for i in range(16):
        o = K.prim("uv_sphere", "pb", mat("so%d" % (i % 4), ((.36, .28, .17), (.20, .19, .14), (.46, .36, .22), (.17, .11, .06))[i % 4], .35, coat=.6), None, scale=(.055 + .012 * (i % 3), .048, .042), segments=30, ring_count=20)
        ST.append((o, .0 + .13 * q.normal(), .30 + .10 * q.normal(), i * 2 * PI / 16))
    K.light("AREA", (-1.4, 1.8, 2.4), 60, (1, .80, .46), .7, (0, .6, 0)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        rot = 2.6 * max(0, u - .55) * 4
        V_ = np.empty((4 * n, 3))
        for i, (x, y, z_, th, l, a) in enumerate(LP):
            g = k
            r2 = .30 * ((i * .618) % 1) ** .5
            x2, y2 = r2 * math.cos(a + .5 * rot), .58 + r2 * math.sin(a + .5 * rot)
            X, Y0 = lerp(x, x2, g), lerp(y, y2, g)
            s = lerp(l, l * .45, g)
            Z = lerp(z_, .075, g)
            c, d = s * math.cos(th + rot), s * math.sin(th + rot)
            V_[4 * i:4 * i + 4] = [(X - c, Y0 - d, Z), (X - .3 * d, Y0 + .3 * c, Z + .012), (X + c, Y0 + d, Z + .02), (X + .3 * d, Y0 - .3 * c, Z + .008)]
        LE.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        LE.data.update()
        for i, (o, x, y, a) in enumerate(ST):
            R0 = .17 + .15 * (i % 2)
            o.location = (lerp(x, R0 * math.cos(a + rot * (1.4 - i % 2 * .6)), k), lerp(y, .58 + R0 * math.sin(a + rot * (1.4 - i % 2 * .6)), k), .115 + .01 * math.sin(lt * 20 + i) * k)
            o.rotation_euler = (3 * rot + i, 2 * rot, i)
        cam((lerp(-.55, .35, ease(u)), lerp(-.75, -.35, u), lerp(1.35, 1.55, u)), (lerp(-.12, .05, u), .55, .05), lerp(30, 28, u), roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_cook(S, T):
    """Like my cooking! Burghi stirs in his pot; out of it green steam; he puts a stone and a piece of charcoal in and salts."""
    tick, F, CO, bk = burnt(10)
    b = Y.burghi(False)
    SP = Y.spoon()
    PT = K.empty("p", (.05, -.42, .40))
    V.lathe("pt", [(0, 0), (.24, 0), (.27, .03), (.275, .22), (.29, .23), (.262, .235), (.25, .04), (0, .02)], Y.COPPER(), PT, n=80)
    SU = K.prim("cylinder", "pt", K.pbr("sp_g", (.12, .24, .035), .15, coat=1.), PT, loc=(0, 0, .17), radius=.255, depth=.01, vertices=60)
    for a in (0.2, 2.3, 4.4):
        Y.stone((.05 + .24 * math.cos(a), -.42 + .24 * math.sin(a), .10), .13, int(a * 3))
    for i in range(5):
        a = i * 1.26
        K.prim("cone", "fr", K.pbr("bu_e", (1, .30, .03), .5, emit=(1, .26, .02), es=4.), None, loc=(.05 + .09 * math.cos(a), -.42 + .09 * math.sin(a), .22), radius1=.05, radius2=.002, depth=.26, vertices=12)
    K.light("POINT", (.05, -.60, .20), 9, (1, .42, .08), .1)
    n = 60
    D_ = W.Dots(n, (.30, .46, .14), .15, "sm")
    r_ = np.random.default_rng(3).random((n, 4))
    ST = [Y.stone((0, 0, 0), .05, 3), Y.stone((0, 0, 0), .045, 9, mat("co_k", (.018, .015, .012), .6, bump=1.2, bscale=60))]
    A.key(1.4, (0, .0, 1.))

    def anim(t, lt, u):
        tick(t)
        a = lt * 4
        bu(T, t, lt, b, 0, .22, .0, look=(.05, -.45), wide=.2, brow=.4, tilt=.05 * math.sin(a), nod=.08, arms=(1.2, 1.35 + .1 * math.sin(a)), blink=lt - 1.2)
        SP.location, SP.rotation_euler = (.10 + .08 * math.cos(a), -.42 + .08 * math.sin(a), .56), (.25 * math.sin(a), PI - .25 * math.cos(a), 0)
        for i, o in enumerate(ST):
            f = seg(u, .18 + .22 * i, .42 + .22 * i)
            o.location = (lerp(-.35, .0, f), lerp(-.12, -.42, f), .95 + .25 * math.sin(PI * f * .9) - .45 * f * f)
            o.rotation_euler = (5 * f, 3 * f, 0)
            o.hide_render = f <= 0 or f >= 1
        f = (r_[:, 2] + lt * .45) % 1
        D_.set(np.column_stack([.05 + .16 * (r_[:, 0] - .5) * (1 + 2 * f) + .06 * np.sin(5 * f + 6 * r_[:, 3] + lt), -.42 + .16 * (r_[:, 1] - .5), .62 + .95 * f]), .020 * np.sin(PI * f) + 1e-5)
        cam((lerp(-.7, .45, ease(u)), lerp(-1.9, -1.65, u), lerp(1.3, 1.15, u)), (.02, .0, lerp(.82, .88, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_twig(S, T):
    """And the rings of a twig say: it was summer. The end of a twig, big as a table: ring after ring lights up from the middle; the last ring is only half: there it stops."""
    A.air("burnt", .75)
    A.ground((12, 12), 3, .05, 2, mat("bu_g", (.16, .135, .090), .95, bump=.8, bscale=6, col2=(.060, .050, .032), cscale=.9))
    E = K.empty("tw", (0, 1.0, .82))
    E.rotation_euler = (-.25, 0, 0)
    n = 160
    wob = [1 + .05 * math.sin(3 * a + 1) + .03 * math.sin(7 * a) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]
    ring = lambda r, y: [(r * wob[i] * math.cos(2 * PI * i / n), y, r * wob[i] * math.sin(2 * PI * i / n)) for i in range(n)]
    R_ = [.0, .10, .21, .31, .43, .53, .64, .735]
    lt_, dk = mat("tw_l", (.62, .40, .17), .8, bump=.6, bscale=30), mat("tw_d", (.30, .145, .045), .8, bump=.6, bscale=30)
    ML = []
    for i in range(1, len(R_)):
        for a, b_, m in ((R_[i - 1], lerp(R_[i - 1], R_[i], .74), lt_), (lerp(R_[i - 1], R_[i], .74), R_[i], dk)):
            if i == len(R_) - 1 and m is dk:
                continue
            v = ring(max(a, .002), 0) + ring(b_, 0)
            K.mesh("tw", v, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], m, E, smooth=False)
    rl = lerp(R_[-2], R_[-1], .74)
    GL = [K.tube("tw", ring(lerp(R_[i - 1], R_[i], .87) if i < len(R_) - 1 else rl - .012, -.012) + ring(lerp(R_[i - 1], R_[i], .87) if i < len(R_) - 1 else rl - .012, -.012)[:1], .012, K.pbr("bo_g", (1, .50, .08), .3, emit=(1, .34, .02), es=.7), E) for i in range(1, len(R_))]
    bk = mat("tw_b", (.070, .045, .025), .95, bump=1.6, bscale=12, col2=(.13, .075, .035), cscale=5)
    v = []
    for y in np.linspace(0, 4.5, 16):
        for i, p in enumerate(ring(rl + .05 + .02 * math.sin(y * 3), y)):
            v.append(p)
    K.mesh("tw", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(15) for i in range(n)], bk, E)
    v = ring(rl, -.0) + ring(rl + .06, -.02)
    K.mesh("tw", v, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], bk, E)
    K.light("AREA", (-1.6, -1.2, 2.4), 70, (1, .82, .5), .8, (0, 1, .8)).visible_glossy = False
    AN = []
    for i in range(3):
        e = K.empty("an", (0, 0, 0), E)
        am = mat("an_m", (.16, .045, .012), .3, coat=.8)
        for x, r in ((-.035, .026), (0, .017), (.032, .021)):
            K.prim("uv_sphere", "an", am, e, loc=(x, 0, .022), scale=(r * 1.2, r, r), segments=18, ring_count=12)
        for q in (-1, 1):
            for x in (-.012, .0, .012):
                K.tube("an", [(x, q * .012, .02), (x * 2.4, q * .035, .030), (x * 3.4, q * .055, .0)], .0035, am, e)
        AN.append(e)

    def anim(t, lt, u):
        for i, o in enumerate(GL):
            o.data.bevel_factor_end = max(.001, ease(seg(u, .08 + .10 * i, .20 + .10 * i))) * (1 if i < len(GL) - 1 else .5)
        for i, e in enumerate(AN):
            a = 1.2 * i + lt * .5
            r = R_[3 + i]
            e.location = (r * math.cos(a), -.004, r * math.sin(a))
            e.rotation_euler = (PI / 2, -(a + PI / 2), 0)
        cam((lerp(-.95, .30, ease(u)), lerp(-1.35, -1.05, u), lerp(1.35, 1.10, u)), (lerp(-.10, .0, u), 1.0, lerp(.80, .84, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_sad(S, T):
    """Why are you sad? Ziad sits on a black trunk and strokes a coiled fern; Burghi rolls up, lays his head aside; behind them the giant grazes in the late light."""
    tick, F, CO, bk = burnt(11, k=.85)
    N = Y.Nodo((1.2, 4.6, 0), -1.0)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False)
    K.tube("lg", [(-1.6, .62, .30), (-.4, .55, .33), (.6, .70, .30)], .20, bk)
    A.key(1.0, (-.2, .3, 1.))

    def anim(t, lt, u):
        tick(t, .7)
        N.set(t, look=(.1, .3), jaw=Y.chew(t), lid=.4)
        g = math.sin(lt * 1.4)
        z.location, z.rotation_euler = (-.55, .32, -.30), (0, 0, .15)
        zi(T, t, z, (.20, -.32, 1.00 + .01 * g, .1, .5), (-.20, -.32, .98 - .01 * g, -.1, .5), 1, yaw=lerp(.0, .35, seg(u, .7, .85)), pitch=.24 - .16 * seg(u, .7, .85), brows=.2, blink=lt - 1.1)
        k = ease(seg(u, .0, .45))
        bu(T, t, lt, b, lerp(1.0, .28, k), .15, -.65, look=(-.5, .1), wide=.3, brow=1., tilt=-.20 * k, arms=(lerp(.8, 1.35, seg(u, .5, .65)), .7), blink=lt - 1.4)
        cam((lerp(.75, -.30, ease(u)), lerp(-2.3, -1.95, u), lerp(1.1, 1.15, u)), (lerp(.0, -.08, u), .3, lerp(1.0, 1.04, u)), 24, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_hours(S, T):
    """Because it was its last meal. Only hours are left. The giant takes one more leaf, looks up; behind the black trunks a wall of dark clouds comes up; first drops make small craters in the ash."""
    tick, F, CO, bk = burnt(12, k=.85, clear=2.2)
    N = Y.Nodo((-.05, 2.9, 0), -.35)
    q = random.Random(4)
    CL = [(K.prim("uv_sphere", "cl", K.pbr("hr_c", (.060, .055, .045), 1., alpha=.9), None, scale=(q.uniform(2.5, 4.5), 1.5, q.uniform(1.1, 2.0)), segments=30, ring_count=20), q.uniform(-13, 13), q.uniform(0, 3)) for _ in range(18)]
    n = 120
    D_ = W.Dots(n, (.50, .58, .46), .05, "rn")
    r_ = np.random.default_rng(3).random((n, 4))
    LS = [o for o in bpy.data.objects if o.type == "LIGHT"]
    A.key(1.1, (0, 1, 1.))
    E0 = [o.data.energy for o in LS]

    def anim(t, lt, u):
        tick(t, lerp(1, 2.6, u))
        k = ease(seg(u, .30, .55))
        N.set(t, look=(lerp(.15, -.15, k), lerp(.26, -.22, k)), jaw=Y.chew(t) * (1 - k), lid=lerp(.4, .10, k), eye=(0, -.5 * k))
        for o, x, z_ in CL:
            o.location = (x, 26 - 6 * u, lerp(-1.5, 5.2, ease(u)) + z_)
        for o, e in zip(LS, E0):
            o.data.energy = e * lerp(1, .55, u)
        f = (r_[:, 2] + lt * 1.6) % 1
        on = r_[:, 3] < (u - .45) * 1.6
        D_.set(np.column_stack([-3 + 6 * r_[:, 0], -.6 + 5 * r_[:, 1], 4 * (1 - f)]), np.where(on, .012, 1e-5))
        cam((lerp(-1.35, .50, ease(u)), lerp(-1.9, -2.2, u), lerp(.75, .95, u)), (lerp(-.05, .0, u), 1.9, lerp(.92, 1.25, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim
