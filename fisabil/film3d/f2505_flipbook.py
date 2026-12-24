"""FILM 25, scene 5: the flip book. Ten years in ten seconds: hotter, dimmer, one candle, gone."""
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
SOURCES = [(0, 0, "Simons Foundation"), (2, 2, "Simons Foundation"), (5, 5, "Simons Foundation"), (7, 7, "Simons Foundation")]


def glow(f):
    """How bright the star is at f = 0 .. 1 of the story: a rise, a hot hill, a long fall."""
    return (1 + .9 * math.exp(-((f - .32) / .10) ** 2)) * (1 - .985 * ease(seg(f, .40, .82)))


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_flip)), dict(t0=w(0) - .3, f=live(s_hot)), dict(t0=w(1) - .3, f=live(s_angry)), dict(t0=w(2) - .3, f=live(s_line)), dict(t0=g(2, .50), f=live(s_fade)), dict(t0=w(3) - .3, f=live(s_page)), dict(t0=w(4) - .3, f=live(s_lens)),
            dict(t0=w(5) - .3, f=live(s_candles)), dict(t0=g(5, .60), f=live(s_one)), dict(t0=w(6) - .3, f=live(s_notme)), dict(t0=w(7) - .3, f=live(s_square)), dict(t0=g(7, .58), f=live(s_street)), dict(t0=w(8) - .3, f=live(s_nobody))]


def s_flip(S, T):
    """The pages run: on every page the star; it swells, it whitens, it shrinks to a point; the wind of the paper blows the lamp shade about."""
    O.back(2.7, seed=81, k=.8)
    E, b_ = O.counter((0, .35, 0), 2.0, bell=False)
    B = O.Book((0, .30, .845), .98, 30, pics=lambda i: (.13 * (.25 + .75 * min(1.4, glow(i / 29) ** .5)), glow(i / 29)))

    def anim(t, lt, u):
        B.set(29.5 * ease(u))
        cam((lerp(-.45, .25, u), lerp(-.95, -.70, u), lerp(1.85, 1.75, u)), (.06, .33, .92), 24, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_hot(S, T):
    """Here, in the year 2014, it grew hotter. The star in the black, face to face: the gold goes to white honey, the crown of flames grows; the witness beside it steps back, his thermometer rises."""
    O.space()
    st = O.stars(900, 82)
    SR = O.Star((.35, 2.6, .05), .92, es=1.0)
    W1 = O.Witness((-1.25, 1.5, -.55), .45, .85)
    K.light('AREA', (-1.6, -.4, 1.4), 22, (1, .84, .55), .8, (-1.1, 1.5, -.4)).visible_glossy = False
    TH = K.empty("thm", (-.62, .95, -.35))
    gl = K.pbr("o_tg", (.85, 1, .85), .05, coat=1., alpha=.22)
    X.thin(K.prim("cylinder", "tm", gl, TH, loc=(0, 0, .22), radius=.040, depth=.52, vertices=40, bevel=.02))
    rd = K.pbr("o_tr", (.85, .16, .01), .3, emit=(1, .18, .0), es=.9)
    K.prim("uv_sphere", "tm", rd, TH, loc=(0, 0, -.06), radius=.065, segments=30, ring_count=20)
    co = K.prim("cylinder", "tm", rd, TH, radius=.018, depth=1., vertices=24)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .25, .9))
        SR.set(t * (1 + .5 * k), (-.2, .1), .3 * k, .1 + .3 * k, lt - .9, 1 + 1.1 * k, 1 + .5 * k, brow=-.6 * k)
        s = .92 * (1 + .10 * k)
        SR.E.scale = (s,) * 3
        W1.E.location.x = -1.25 - .30 * k
        W1.set(t, (.6, .2), 0, 0, -.08 * k, .1 + .3 * k, 9)
        h_ = lerp(.12, .46, k)
        co.location.z, co.scale.z = -.04 + h_ / 2, h_
        cam((lerp(-.5, .3, u), lerp(-2.0, -1.6, u), lerp(.35, .10, u)), (-.12, 1.6, .02), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_angry(S, T):
    """Something made it angry. The star with steam at both ears, brows down; in front, very small, Burghi with a paper fan."""
    O.back(4.6, seed=83, w=12, h=6, lamps=())
    SR = O.Star((.35, 3.0, 1.55), 1.15, es=.7)
    l = K.light("POINT", (.2, 1.6, 1.5), 45, (1, .5, .12), .5)
    b = O.burghi()
    D_ = W.Dots(110, (.92, .86, .66), .12, "o_stm")
    q = np.random.default_rng(5).random((110, 4))
    FN = K.empty("fan", (0, 0, 0))
    for i in range(9):
        K.prim("cube", "fn", O.IVOR() if i % 2 else O.EMER(), FN, loc=(.10 * math.sin(-1 + .25 * i), 0, .10 * math.cos(-1 + .25 * i)), rot=(0, -1 + .25 * i, 0), scale=(.022, .002, .09), size=2)

    def anim(t, lt, u):
        SR.set(t * 2, (-.5, -.7), .1, .5 + .4 * math.sin(20 * lt), 9, 1.2, 1.5, brow=-1.2, tilt=.03 * math.sin(33 * lt))
        a = (q[:, 0] + 1.3 * lt) % 1
        s = np.where(q[:, 1] < .5, -1, 1)
        D_.set(np.column_stack([.35 + s * (1.15 + 1.3 * a), 3.0 - .3 * a, 1.75 + .8 * a * a + .35 * a * (q[:, 2] - .5)]), .04 + .13 * a * (1 - a) * 2.6)
        bu(T, t, lt, b, -.72, .45, .55, z=.02, look=(.7, .6), wide=1, brow=-.3, tilt=.12, arms=(1.2, 2.1 + .5 * math.sin(15 * lt)), blink=lt - .7)
        bpy.context.view_layer.update()
        FN.location, FN.rotation_euler = O.claw(1) + Vector((.0, -.03, .03)), (.4 * math.sin(15 * lt), 0, .3)
        cam((lerp(-.35, .05, u), lerp(-1.9, -1.55, u), lerp(1.0, 1.25, u)), (.05, 1.5, 1.32), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_line(S, T):
    """It stayed hot for two years; then it began to fade. A washing line of prints through the dark aisle: we walk along it; on every print the star, brightest at the third peg, then less, and less."""
    O.office(seed=84, wide=3.0, k=.55)
    K.tube("wl", [(-7 + i, .9 + .02 * i, 1.72 - .06 * math.sin(PI * ((i * .5) % 1))) for i in range(15)], .006, O.IVOR())
    PR = []
    for i in range(11):
        x = -3.6 + .82 * i
        g_ = glow(.18 + .60 * i / 10)
        E = K.empty("prt", (x, .92, 1.68))
        K.prim("cube", "pr", O.IVOR(), E, loc=(0, 0, -.31), scale=(.31, .004, .30), size=2)
        K.prim("cube", "pr", mat("o_pk", (.006, .022, .018), .35, coat=.6), E, loc=(0, -.005, -.29), scale=(.28, .001, .25), size=2)
        S_ = O.Star((0, -.03, -.29), .045 + .095 * min(1.35, g_), es=.35 + .75 * g_, flames=14, par=E)
        S_.E.scale.y *= .25
        for q in (-.22, .22):
            K.prim("cube", "pg", O.WOOD(1), E, loc=(q, -.012, .0), scale=(.012, .014, .045), size=2, bevel=.003)
        PR.append((E, S_, g_, i))

    def anim(t, lt, u):
        for E, S_, g_, i in PR:
            E.rotation_euler = (.05 * math.sin(2 * t + i), 0, .04 * math.sin(1.4 * t + 2 * i))
            S_.set(t + i, (.3, -.1), 0, .1, 9 if g_ > .5 else .07, 1, min(1, g_), brow=-.3 if g_ > 1.3 else 0)
        x = lerp(-3.0, 2.6, u)
        cam((x - .25, -.85, lerp(1.35, 1.50, u)), (x + .30, .9, 1.42), 25, roll=.05 * math.sin(2 * u))
        return {}
    return anim


def s_fade(S, T):
    """...and less. The real star: it yawns, the flames lie down, gold turns copper, copper turns brown; its eyes close; the little stars round it look away."""
    O.space(.6)
    st = O.stars(900, 85)
    SR = O.Star((0, 2.7, 0), .95, es=1.1)

    def anim(t, lt, u):
        st(t)
        k = seg(u, .05, .95)
        g_ = (1 - k) ** 1.7 + .004
        SR.E.scale = (lerp(.95, .60, k),) * 3
        SR.set(t, (0, -.3 * k), 0, .1 + .9 * math.exp(-((u - .25) / .10) ** 2), 9 if u < .55 else .09, g_, max(.02, 1 - 1.3 * k), brow=.5 * k, tilt=.12 * k, nod=.10 * k)
        cam((lerp(.5, -.2, u), lerp(-1.6, -1.9, u), lerp(-.25, .15, u)), (0, 2.7, 0), 25, roll=lerp(.05, -.08, u))
        return {}
    return anim


def s_page(S, T):
    """And this page? There is nothing on it! He holds the open book over his head and shakes it: nothing falls out but one moth."""
    O.back(2.8, seed=86)
    b = O.burghi()
    B = O.Book((0, 0, 0), .62, 2, pics=lambda i: (0, 0))
    M_ = K.empty("mth", (0, 0, 0))
    wg = []
    for q in (-1, 1):
        e = K.empty("mtw", (0, 0, 0), M_)
        K.mesh("mt", [(0, -.02, 0), (q * .07, -.05, 0), (q * .075, .03, 0), (q * .03, .055, 0), (0, .03, 0)], [(0, 1, 2, 3, 4)], O.IVOR(), e, smooth=False)
        wg.append((e, q))
    K.prim("uv_sphere", "mt", O.WOOD(2), M_, scale=(.009, .035, .009), segments=14, ring_count=10)

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .45, .10, z=0, look=(.2, .9), wide=.8, brow=-.5, tilt=.06 * math.sin(9 * lt), nod=-.12, arms=(2.85, 2.85), blink=lt - 1.0)
        B.set(1.)
        B.E.location = (.02, .28, 1.62 + .035 * math.sin(15 * lt))
        B.E.rotation_euler = (PI - .55, .10 * math.sin(15 * lt), 0)
        a = max(0, lt - .35)
        M_.location = (.10 + .22 * math.sin(3.4 * a), .10 - .10 * a, 1.55 - .35 * a + .10 * math.sin(7 * a))
        M_.rotation_euler = (.5, 0, 2 * math.sin(2 * a))
        M_.scale = (1 if a > 0 else .001,) * 3
        for e, q in wg:
            e.rotation_euler.y = q * 1.1 * math.sin(34 * lt)
        cam((lerp(-.35, .25, u), lerp(-1.65, -1.45, u), lerp(1.05, 1.15, u)), (.02, .35, 1.26), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_lens(S, T):
    """There is. Look closely. The round glass comes over the black page: in the middle of the black, one spark, breathing."""
    A.air("office", .5, (0, 0, 1))
    K.prim("cube", "pg", mat("o_pg", (.010, .026, .022), .5), None, loc=(0, 0, -.01), scale=(1.5, 1.0, .01), size=2)
    K.prim("cube", "pg", O.IVOR(), None, loc=(0, 0, -.03), scale=(1.56, 1.06, .012), size=2)
    q = np.random.default_rng(3)
    D_ = W.Dots(90, (.60, .42, .20), .25, "o_gr")
    D_.set(np.column_stack([q.uniform(-1.4, 1.4, 90), q.uniform(-.9, .9, 90), np.full(90, .001)]), .0028)
    M_ = N.magnifier(None, 3.2)
    SP = K.prim("uv_sphere", "sp", O.AMB(9.), None, loc=(.10, .05, .004), radius=.012, segments=18, ring_count=12)
    l = K.light("POINT", (.10, .05, .10), .8, (1, .6, .2), .03)
    O.key(.55, (0, 0, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        M_.location, M_.rotation_euler = (lerp(1.2, .10, k), lerp(-.7, .05, k), .24), (-PI / 2 + .06, 0, .5)
        s = lerp(1, 3.6, seg(u, .45, .60)) * (1 + .18 * math.sin(6 * lt))
        SP.scale = (s, s, s * .4)
        l.data.energy = .8 * s
        cam((lerp(.35, .08, u), lerp(-.95, -.55, u), lerp(1.25, .72, ease(u))), (lerp(.0, .10, u), .04, 0), 27, roll=lerp(.16, -.05, u))
        return {}
    return anim


def candles(n=10000, y0=.6, y1=15., w=11.):
    """Ten thousand candles on a dark hill. Returns (positions of the flames, set(on))."""
    q = np.random.default_rng(7)
    x, y = q.uniform(-.5, .5, n), q.random(n)
    y = y0 + (y1 - y0) * y ** .75
    x = x * (5.0 + 2.6 * w * (y - y0) / (y1 - y0))
    y = y + 1.1 * np.sin(.9 * x) + .8 * np.sin(2.3 * x + 1) * (y / y1)
    z = -.05 + .012 * (y - y0) ** 1.75
    h = q.uniform(.07, .17, n)
    v, f = [], []
    a = 2 * PI * np.arange(5) / 5
    c, s = .016 * np.cos(a), .016 * np.sin(a)
    P = np.concatenate([np.stack([x[:, None] + c, y[:, None] + s, np.repeat(z[:, None] - .02, 5, 1)], -1), np.stack([x[:, None] + c, y[:, None] + s, np.repeat((z + h)[:, None], 5, 1)], -1)], 1).reshape(-1, 3)
    f = [(10 * i + j, 10 * i + (j + 1) % 5, 10 * i + 5 + (j + 1) % 5, 10 * i + 5 + j) for i in range(n) for j in range(5)] + [tuple(10 * i + 5 + j for j in range(5)) for i in range(n)]
    K.mesh("cnd", P, f, mat("o_wx", (.78, .60, .30), .5, sss=.4), None)
    F = np.column_stack([x, y, z + h + .030])
    D_ = W.Dots(n, (1, .40, .05), 2.0, "o_flm")
    D_.V[:, 2] *= 2.1
    ph = q.uniform(0, 6.28, n)

    def st(on, t):
        D_.set(F + np.column_stack([.004 * np.sin(9 * t + ph), 0 * ph, 0 * ph]), .0125 * np.clip(on, 0, 1) * (1 + .15 * np.sin(13 * t + ph)))
    return F, st


def s_candles(S, T):
    """It shone like ten thousand candles. A whole dark hillside of candles, a sea of gold; a black wave starts at the far end and runs towards us."""
    K.world((.0022, .0022, .0014), 1.)
    F, st = candles()
    K.terrain("hil", mat("o_hl", (.050, .034, .014), .95, bump=.8, bscale=6), (40, 40), 90, lambda x, y: -.06 + .012 * max(0, y - .6) ** 1.75)
    l = K.light("AREA", (0, 5, 3.2), 200, (1, .52, .14), 6, (0, 5, 0))
    l.visible_glossy = False
    b = O.burghi()

    def anim(t, lt, u):
        k = seg(u, .50, 1.02)
        r = np.hypot(F[:, 0] * .5, F[:, 1] - 17.5)
        on = 1 - np.clip((k * 19.5 - r) * 1.6, 0, 1)
        st(on, t)
        l.data.energy = 200 * (1 - k)
        cam((lerp(-1.2, .4, ease(u)), lerp(-1.3, -.9, u), lerp(.42, 1.35, ease(u))), (0, lerp(4, 5.5, u), lerp(.35, .25, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    b.location.z = -9
    return anim


def s_one(S, T):
    """To the eye one candle was left. Smoke stands over the dark hill like a forest; one flame, quite near, bends, and stays."""
    K.world((.0016, .0018, .0014), 1.)
    F, st = candles(3000)
    K.terrain("hil", mat("o_hl", (.050, .034, .014), .95, bump=.8, bscale=6), (40, 40), 90, lambda x, y: -.06 + .012 * max(0, y - .6) ** 1.75)
    st(np.zeros(len(F)), 0)
    c = K.prim("cylinder", "cd", mat("o_wx", (.78, .60, .30), .5, sss=.4), None, loc=(.05, .25, .07), radius=.030, depth=.28, vertices=30, bevel=.008)
    FL = K.empty("flm", (.05, .25, .235))
    K.prim("uv_sphere", "ff", O.AMB(7.), FL, loc=(0, 0, .035), scale=(.017, .017, .048), segments=24, ring_count=18)
    l = K.light("POINT", (.05, .20, .34), 7, (1, .60, .20), .03)
    q = np.random.default_rng(2)
    m = 1400
    i0 = q.integers(0, len(F), 40)
    j = q.integers(0, 40, m)
    a0, r0 = q.random(m), q.uniform(-1, 1, (m, 2))
    SM = W.Dots(m, (.46, .40, .26), .06, "o_smk")

    def anim(t, lt, u):
        a = (a0 + .16 * t) % 1
        B_ = F[i0[j]]
        SM.set(np.column_stack([B_[:, 0] + .10 * a * np.sin(7 * a + 3 * i0[j]) + .03 * a * r0[:, 0], B_[:, 1] + .03 * a * r0[:, 1], B_[:, 2] + 1.1 * a]), .006 + .016 * a * (1 - a) * 3)
        g_ = 1 - .55 * math.exp(-((u - .45) / .10) ** 2)
        FL.scale = (1, 1, g_ * (1 + .08 * math.sin(14 * t)))
        FL.rotation_euler = (.0, .5 * math.exp(-((u - .45) / .12) ** 2) + .06 * math.sin(5 * t), 0)
        l.data.energy = 7 * g_
        cam((lerp(.55, .12, ease(u)), lerp(-1.15, -.72, u), lerp(.55, .36, u)), (.05, .6, lerp(.30, .27, u)), 25, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_notme(S, T):
    """It was not me who blew it out! I was eating the sandwich. Crumbs on his mouth, the sandwich with a bite out of it in one claw, the dead candle in the other; a thread of smoke."""
    O.back(2.8, seed=87)
    b = O.burghi()
    SW = O.sandwich(None, .95, 2)
    c = K.prim("cylinder", "cd", mat("o_wx", (.78, .60, .30), .5, sss=.4), None, radius=.026, depth=.24, vertices=30, bevel=.008)
    H = bpy.data.objects["b_head"]
    q = np.random.default_rng(4)
    CR = W.Dots(16, (.66, .38, .13), .0, "o_crm", H)
    CR.set(np.column_stack([q.uniform(-.11, .11, 16), np.full(16, -.292) + q.uniform(0, .01, 16), q.uniform(.075, .125, 16)]), .009)
    SM = W.Dots(60, (.75, .68, .48), .10, "o_smk")
    p0 = q.random((60, 2))

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .45, .08 * math.sin(3 * lt), z=0, look=(-.5, 0) if u < .5 else (.0, .0), wide=1.0, brow=-.7, tilt=.09 * math.sin(6 * lt), arms=(1.95, 1.75), blink=lt - .9)
        bpy.context.view_layer.update()
        c.location = O.claw(-1) + Vector((0, -.04, .09))
        SW.location, SW.rotation_euler = O.claw(1) + Vector((.02, -.10, .0)), (.1, .1 * math.sin(6 * lt), .3)
        a = (p0[:, 0] + .5 * t) % 1
        SM.set(np.array(c.location) + np.column_stack([.05 * a * np.sin(8 * a + 2 * t), .02 * p0[:, 1], .13 + .55 * a]), .006 + .012 * a * (1 - a) * 3)
        cam((lerp(.30, -.10, u), lerp(-1.50, -1.25, u), 1.16), (0, .4, 1.15), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def town(seed=1, n=9, sq=2.6):
    """A small town square at night: tall narrow houses with lit windows. Returns the list of doors (x, y, rot)."""
    q = random.Random(seed)
    CO = [(.46, .22, .06), (.12, .22, .12), (.52, .36, .14), (.34, .10, .035), (.24, .20, .09)]
    B1, B2, DO = [], [], []
    for s in (-1, 1):
        for i in range(n):
            y, w, h_ = .6 + 1.5 * i, .72, q.uniform(2.6, 4.4)
            E = K.empty("hse", (s * sq, y, 0))
            E.rotation_euler.z = -s * PI / 2
            K.prim("cube", "hs", mat("o_hc%d" % (i % 5), CO[(i + (s > 0) * 2) % 5], .85, bump=.4, bscale=16), E, loc=(0, .8, h_ / 2), scale=(w, .8, h_ / 2), size=2, bevel=.01)
            v = [(-w - .06, -.06, h_), (w + .06, -.06, h_), (0, -.06, h_ + .75), (-w - .06, 1.7, h_), (w + .06, 1.7, h_), (0, 1.7, h_ + .75)]
            K.mesh("hs", v, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], mat("o_rf", (.24, .10, .03), .7), E, smooth=False)
            for z in np.arange(1.45, h_ - .3, .85):
                for x in (-.36, .36):
                    K.prim("cube", "hw", O.IVOR(), E, loc=(x, -.01, z), scale=(.17, .02, .25), size=2, bevel=.005)
                    on = q.random() < .75
                    K.prim("cube", "hw", K.pbr('o_wl', (1, .60, .22), .5, emit=(1, .46, .10), es=1.1) if on else mat("o_wd", (.01, .03, .03), .1, coat=1.), E, loc=(x, -.025, z), scale=(.14, .02, .22), size=2)
                    K.prim("cube", "hw", O.IVOR(), E, loc=(x, -.045, z), scale=(.007, .005, .22), size=2)
            K.prim("cube", "hd", O.AMB(1.3), E, loc=(-.28, -.02, .46), scale=(.20, .02, .46), size=2)
            K.prim("cube", "hd", O.EMER() if i % 2 else O.WOOD(1), E, loc=(-.52, -.18, .46), rot=(0, 0, 1.0), scale=(.20, .02, .46), size=2, bevel=.006)
            DO.append((s * (sq - .1), y + s * .28 * -1, -s * PI / 2))
    pv = mat("o_pv", (.15, .12, .07), .7, bump=1.6, bscale=16, coat=.2)
    K.prim("cube", "pv", pv, None, loc=(0, 7, -.03), scale=(sq + .2, 10, .03), size=2)
    return DO


def crowd(P, seed=1):
    """People who look up: P = list of (x, y, rot). Returns set(t, k)."""
    KD = ["mason", "clerk1", "clerk2", "miner2"]
    F = []
    for i, (x, y, r) in enumerate(P):
        f = O.scholar(i % 3 + 1, (x, y, 0), r, .95) if i % 2 else __import__("wire").Folk(KD[(i // 2) % 4], (x, y, 0), r, .95)
        F.append((f, i))

    def st(t, k=1.):
        for f, i in F:
            a = (.34, -.18, 1.28 + .04 * math.sin(6 * t + i)) if i % 3 else (.16, -.30, .92)
            b_ = (-.30, -.20, 1.22) if i % 4 == 1 else (-.10, -.32, .90)
            f.pose(t + i, look=(.3 * math.sin(i), .8), wide=1., brow=-.5, nod=-.30, yaw=.25 * math.sin(.8 * t + i), talk=.35 + .35 * math.sin(7 * t + 2 * i), a=a, b=b_, bob=.03 * abs(math.sin(6 * t + i)))
    return st


def s_square(S, T):
    """Imagine this happened to a star that you know yourself. A town at night, a big gold star over the roofs, everybody asleep; click: it is out, like a lamp."""
    O.space(.55)
    st = O.stars(800, 88, up=True)
    town(3)
    K.light("AREA", (0, 3, 6), 160, (.75, 1, .75), 3, (0, 4, 0)).visible_glossy = False
    SR = O.Star((.25, 26, 14.5), 1.6, face=False, es=2.2, flames=14)
    l = K.light("AREA", (.25, 12, 9), 500, (1, .66, .26), 1.2, (0, 2, 0))

    def anim(t, lt, u):
        st(t)
        on = u < .60
        SR.set(t, glow=1 if on else 0, fire=1)
        for o in O.under(SR.E):
            o.hide_render = not on
        l.data.energy = 500 * on
        cam((lerp(-.7, .3, u), lerp(-2.2, -1.2, u), lerp(1.0, 1.5, u)), (.05, 8, lerp(3.9, 4.6, u)), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_street(S, T):
    """The people would all run out into the streets! Doors fly open, everybody in slippers, with pots and candles, all fingers up at the empty place."""
    O.space(.55)
    st = O.stars(600, 88, up=True)
    town(3)
    K.light("AREA", (0, 0, 5), 150, (1, .85, .55), 3, (0, 3, 0)).visible_glossy = False
    K.light("AREA", (-2, -3, 3), 60, (1, .78, .46), 1.5, (0, 2, 1)).visible_glossy = False
    P = [(-1.45, 1.1, .5), (-.55, 2.4, .2), (.85, 1.6, -.4), (1.65, 2.9, -.6), (-1.7, 3.8, .5), (.25, 3.9, 0), (1.0, 5.1, -.3), (-.7, 5.6, .2)]
    st2 = crowd(P)
    b = O.burghi()

    def anim(t, lt, u):
        st(t)
        st2(t)
        bu(T, t, lt, b, .15, .55, PI + .5 * math.sin(3 * lt), z=0, look=(0, .8), wide=1, brow=-.5, nod=-.3, arms=(2.9, 1.2), blink=9)
        cam((lerp(.9, -.5, ease(u)), lerp(-1.6, -2.0, u), lerp(2.6, 1.5, ease(u))), (0, 3, lerp(.9, 1.25, u)), 19, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_nobody(S, T):
    """But it was far away... so nobody wept for it. Burghi at a round window, chin on his claws, one drop of oil runs from his eye; outside the small dark place."""
    O.space(.5)
    st = O.stars(900, 89, y=None)
    m = O.WOOD(1)
    n = 80
    v = []
    for i in range(n):
        a = 2 * PI * i / n
        k = 1 / max(abs(math.cos(a)) / 3.2, abs(math.sin(a)) / 2.4)
        v += [(.78 * math.cos(a), .75, 1.35 + .78 * math.sin(a)), (k * math.cos(a), .75, 1.35 + k * math.sin(a))]
    K.mesh("wl", v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)], m, None, smooth=False)
    K.prim("torus", "wf", O.BRASS(), None, loc=(0, .74, 1.35), rot=(PI / 2, 0, 0), major_radius=.78, minor_radius=.055, major_segments=90)
    K.prim("cube", "sl", O.WOOD(0), None, loc=(0, .60, .56), scale=(1.0, .20, .03), size=2, bevel=.01)
    b = O.burghi()
    D_ = K.prim("uv_sphere", "tr", mat("o_oi", (.60, .30, .02), .05, coat=1.), None, scale=(.016, .012, .024), segments=20, ring_count=14)
    K.light("AREA", (-1.4, -1.6, 2.0), 45, (1, .76, .42), .9, (0, .3, 1.1)).visible_glossy = False
    K.light("AREA", (1.6, 1.8, 2.6), 40, (.6, 1, .74), .8, (0, .3, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        bu(T, t, lt, b, .10, .30, .38, z=-.02, look=(.35, .35), wide=.2, brow=-.9, tilt=.16, nod=.02, yaw=.12, arms=(1.75, 1.75), blink=lt - 1.0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        s = seg(u, .35, .9)
        D_.location = H @ Vector((-.135, -.285 + .01 * s, .19 - .16 * s * s))
        D_.hide_render = s <= 0
        cam((lerp(-.65, -.30, u), lerp(-1.35, -1.10, u), 1.22), (.05, .4, lerp(1.18, 1.22, u)), 23, roll=lerp(-.03, .04, u))
        return {}
    return anim
