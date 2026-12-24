"""FILM 29, scene 11: sixteen kitchens; how strong they were, what they ate; and the thief is the kitchen itself.

Lines: 0 Z and it was not alone; they found sixteen reactors there! | 1 B a chain of restaurants! and how strong is this oven? | 2 Z enough to run dozens of toasters | 3 B all this... for toast?! | 4 Z a quiet fire, but it ate about six tons! | 5 B six tons of raisins?! | 6 Z and it gave what a large plant gives in four years | 7 B I found the thief! it is the kitchen itself! | 8 Z case closed, Mr Inspector"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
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
import f2903_suspects as E3
import f2904_mine as E4
import f2908_recipe as E8
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (4, 4, "George Cowan, 1976"), (6, 6, "George Cowan, 1976")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_lids)), dict(t0=w(0) - .3, f=live(s_sixteen)), dict(t0=w(1) - .3, f=live(s_strong)), dict(t0=w(2) - .3, f=live(s_toasters)), dict(t0=w(3) - .3, f=live(s_toast)), dict(t0=w(4) - .3, f=live(s_ate)),
            dict(t0=w(5) - .3, f=live(s_tons)), dict(t0=w(6) - .3, f=live(s_plant)), dict(t0=w(7) - .3, f=live(s_thief)), dict(t0=w(8) - .3, f=live(s_closed))]


def s_lids(S, T):
    """Sixteen copper pots in a ring in the dark: one lid jumps, and the next, and the next, right round us like a drum roll."""
    P.air("nite27", .55, (0, 3, 1))
    K.prim("cube", "flr", O.WOOD(1), None, loc=(0, 3, -.05), scale=(6, 6, .05), size=2)
    U.lamplight(1.3, (0, 2.6, .5))
    PT = [U.Pot((2.0 * math.cos(2 * PI * i / 16), 3.0 + 1.45 * math.sin(2 * PI * i / 16), 0), .72, seed=i) for i in range(16)]
    l = K.light("POINT", (0, 0, .9), 30, U.AMB, .2)

    def anim(t, lt, u):
        a = 17.5 * seg(u, .05, .95)
        for i, p in enumerate(PT):
            d = a - ((i + 11) % 16)
            k = math.exp(-1.1 * d) if d > 0 else 0.
            p.set(t, .15, .9 * k)
            p.L.location.z = .335 + .55 * k * abs(math.sin(5 * max(0, d)))
            p.L.rotation_euler = (0, .7 * k * math.sin(7 * max(0, d)), 0)
        j = 2 * PI * ((a + 5) % 16) / 16
        l.location = (1.6 * math.cos(j), 2.8 + 1.1 * math.sin(j), .9)
        cam((lerp(-.8, .5, ease(u)), lerp(-.6, -.2, u), lerp(1.2, 1.9, u)), (0, 2.9, .32), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_sixteen(S, T):
    """And it was not alone; they found sixteen reactors there! The cut rock, wide: one lens lights up, another, another: sixteen, at different depths, like windows of a town at night; Ziad on a rope between them."""

    E7.rock(4.2, .42, (0, 2.6, 1.6))
    q = random.Random(7)
    O_ = []
    for i in range(4000):
        x, zz = q.uniform(-2.5, 2.5), q.uniform(.15, 3.1)
        if math.hypot((x + .15) / .45, (zz - 1.35) / .95) < 1:
            continue
        if all(((x - a) / 1.15) ** 2 + ((zz - c) / .46) ** 2 > 1 for a, c in O_):
            O_.append((x, zz))
        if len(O_) == 16:
            break
    OR = [U.Ore((x, 3.0, zz), q.uniform(.34, .50), q.uniform(.11, .16), 20 + i, 14, zz + .6) for i, (x, zz) in enumerate(O_)]
    z = P.ziad((-.15, 1.95, .35), .10)
    K.tube("rpe", [(-.02, 1.95, 1.2), (-.02, 1.95, 5)], .012, O.WOOD(1), None)
    K.prim("cube", "swg", O.WOOD(0), None, loc=(-.15, 1.95, .33), scale=(.32, .16, .02), size=2, bevel=.008)
    for s in (-1, 1):
        K.tube("rpe", [(-.15 + .30 * s, 1.95, .33), (-.02, 1.95, 2.9)], .009, O.WOOD(1), None)

    def anim(t, lt, u):
        for i, o in enumerate(OR):
            k = seg(u, .16 + .042 * i, .20 + .042 * i)
            p = k * (.65 + .35 * math.sin(4 * t + 1.7 * i))
            o.set(t, p, 0, .5 * p)
        h = seg(u, .25, .7)
        zi(T, t, z, (lerp(.30, .52, h), -.30, lerp(1.0, 1.32, h), -.8, .4), (lerp(-.30, -.52, h), -.30, lerp(1.0, 1.28, h), -.8, .4), 1, yaw=lerp(-.3, .4, u), brows=.8, blink=lt - 1.0)
        cam((lerp(-.5, .35, ease(u)), lerp(-.35, -1.55, ease(u)), lerp(1.65, 1.55, u)), (lerp(-.15, .0, u), 2.4, 1.52), 18, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_strong(S, T):
    """A chain of restaurants! And how strong is this oven? The chef on the scooter of his one wheel between a row of stone ovens, all alight; feels the arm muscle of the last oven."""
    E8.cavekitchen(.7, False)
    OV = [U.Oven((-2.1 + 1.05 * i, 2.75 - .10 * (i % 2), 0), .95, 0, i + 1, 13) for i in range(5)]
    b = U.burghi("chef")

    def anim(t, lt, u):
        for i, o in enumerate(OV):
            o.heat(.35 + .65 * U.cycle(lt + .5 * i, .6, 2.0))
        k = ease(seg(u, 0, .50))
        bu(T, t, lt, b, lerp(-1.5, .12, k), 1.60, lerp(-.9, .2, k), look=(lerp(.8, .1, k), 0), brow=.8, wide=.6, tilt=-.16 * math.sin(PI * k), arms=(1.6 + .6 * (u > .5), 1.8 + .5 * math.sin(8 * lt) * (u > .5)), blink=lt - .9)
        cam((lerp(-1.0, .25, ease(u)), lerp(-1.15, -.75, u), lerp(1.0, 1.32, u)), (lerp(-.75, .08, k), 1.9, 1.08), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_toasters(S, T):
    """Enough to run dozens of toasters. Toasters in a stand like an orchestra, rows behind rows; Ziad the conductor lifts his stick: the bread jumps in waves."""
    P.air("mud27", .8, (0, 3, 1))
    K.prim("cube", "flr", O.WOOD(1), None, loc=(0, 4, -.05), scale=(8, 6, .05), size=2)

    cs = ((.60, .18, .035), (.05, .28, .18), (.62, .42, .10), (.10, .34, .30))
    TS = []
    for r in range(4):
        K.prim("cube", "stp", O.WOOD(0), None, loc=(0, 3.0 + .55 * r, .10 + .12 * r), scale=(2.9, .27, .10 + .12 * r), size=2, bevel=.02)
        n = 9 + r
        for i in range(n):
            x = (i - (n - 1) / 2) * .52
            E, s = U.toaster((x, 3.0 + .55 * r, .20 + .24 * r), 1.0, -.12 * x, cs[(i + r) % 4])
            TS.append((s, x, r))
    U.lamplight(1.1, (0, 2.8, .8))
    z = P.ziad((-.05, 1.55, 0), PI)


    def anim(t, lt, u):
        for s, x, r in TS:
            ph = (1.5 * lt - .28 * (x + 2.6) / 2 - .10 * r) % 1
            s.location.z = .34 * math.sin(PI * min(1, ph / .55)) ** .8 if u > .12 else 0
            s.rotation_euler.z = 1.2 * math.sin(PI * min(1, ph / .55)) if u > .12 else 0
        w_ = 1.5 * 2 * PI * lt
        zi(T, t, z, (.46 + .14 * math.sin(w_), -.38, 1.30 + .12 * math.cos(w_), -.8, .3), (-.46 - .14 * math.sin(w_), -.38, 1.30 + .12 * math.cos(w_), -.8, .3), 1, brows=.7, blink=9)
        cam((lerp(-1.35, .75, ease(u)), lerp(-1.0, -.45, u), lerp(1.55, 1.95, u)), (lerp(.05, .0, u), 2.9, .85), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_toast(S, T):
    """All this... for toast?! One slice lands on his head; he bites it; crumbs; looks at us, chewing."""
    E8.cavekitchen(1.)
    b = U.burghi("chef")
    tm = K.pbr("o_tst", (.50, .27, .08), .9, bump=1.2, bscale=22, col2=(.68, .46, .18), cscale=3)
    s_ = K.empty("sls", (0, 0, 0))
    K.prim("cube", "sls", tm, s_, scale=(.19, .022, .17), size=2, bevel=.02)
    for x in (-.09, .09):
        K.prim("uv_sphere", "sls", tm, s_, loc=(x, 0, .15), scale=(.115, .024, .085), segments=40, ring_count=24)
    D_ = W.Dots(60, (.62, .38, .12), 0, "crm")
    Q_ = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        f = seg(u, 0, .20)
        k = ease(seg(u, .34, .50))
        z0 = 1.86 + 1.2 * (1 - f * f)
        s_.location = (lerp(.0, .40, k), lerp(1.40, 1.02, k), lerp(z0, 1.20, k) + .04 * abs(math.sin(9 * lt)) * (k == 1))
        s_.rotation_euler = (lerp(-1.3, -.1, k), .2 * k, 0)
        c = np.clip((lt * 1.4 + Q_[:, 0]) % 1, 0, 1)
        D_.set(np.column_stack([.08 + .5 * (Q_[:, 1] - .5) * c, 1.10 - .2 * Q_[:, 2] * c, 1.12 + .10 * c - .9 * c * c]), .010 * (u > .6) * (.4 + Q_[:, 3]))
        bu(T, t, lt, b, .0, 1.50, .05, z=-.05 * math.sin(PI * seg(u, .19, .30)), look=(lerp(0, .5, k), lerp(.8, -.1, k)), brow=lerp(-.2, .7, k), wide=.7 - .4 * k, tilt=.06 * math.sin(6 * lt) * k, arms=(1.0, 1.0 + .8 * k), blink=lt - .55)
        cam((lerp(-.40, .20, u), lerp(-.80, -.45, u), lerp(1.15, 1.28, u)), (.05, 1.4, lerp(1.32, 1.20, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_ate(S, T):
    """A quiet fire, but it ate about six tons! Ziad shovels; a stone mouth, soft glow, eats raisin after raisin from an endless belt and licks its lips; the pile outside sinks."""
    E8.cavekitchen(.75, False)
    ov = U.Oven((.85, 2.35, 0), 1.75, -.55, 9, 40)
    U.lamplight(.7, (0, 1.9, .9))
    q = random.Random(6)
    for i in range(70):
        a, d = q.uniform(0, 6.28), .55 * math.sqrt(q.random())
        U.raisin(None, .62, (-1.35 + d * math.cos(a), 2.05 + .6 * d * math.sin(a), .10 + .55 * max(0, .55 - d) * q.random() * 1.6), i)
    FL = [U.raisin(None, .60, (0, 0, 0), 100 + i)[0] for i in range(14)]
    z = P.ziad((-.55, 1.85, 0), -.25)

    def anim(t, lt, u):
        ov.heat(.55 + .45 * abs(math.sin(4.5 * lt)))
        c = 2.2 * lt
        for i, r in enumerate(FL):
            k = (.55 * lt + i / 14) % 1
            r.location = (lerp(-1.1, .72, k), lerp(1.75, 1.95, k), .35 + 1.75 * k * (1 - k) * 2 + .1 * k)
            r.rotation_euler = (5 * k + i, 7 * k, 0)
            r.scale = (.60 * min(1, 9 * k) * (1 - seg(k, .92, 1)),) * 3
        s = math.sin(c)
        zi(T, t, z, (.40 + .10 * s, -.42, 1.05 + .16 * s, -.4, .8), (.02 + .14 * s, -.44, 1.0 + .16 * s, -.4, .8), 1, yaw=.10 + .25 * s, pitch=.05, brows=.5, blink=lt - 1.1)
        cam((lerp(-.80, .40, ease(u)), lerp(-1.2, -.80, u), lerp(1.55, 1.25, u)), (lerp(-.15, .10, u), 2.0, 1.0), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tons(S, T):
    """Six tons of raisins?! The balance: in one pan a truck, in the other nothing but raisins to the ceiling; Burghi is under them, only the chef's hat and two eyes look out."""
    E7.rock(3.6, .9, (0, 2.6, 1.3))
    U.lamplight(1.0, (0, 1.9, 1.))
    b = U.burghi("chef")
    q = random.Random(8)
    R_ = []
    for i in range(210):
        a, h = q.uniform(0, 2 * PI), q.random() ** 1.3
        r = 1.65 * (1 - .72 * h) * math.sqrt(q.random())
        p = (.0 + r * math.cos(a), 2.15 + .55 * r * math.sin(a), .10 + 1.05 * h)
        if p[1] < 1.95 and abs(p[0]) < .42 and p[2] > .85:
            continue
        R_.append((U.raisin(None, .82, p, i)[0], p, q.uniform(0, 6)))

    def anim(t, lt, u):
        j = .02 * math.sin(26 * lt) * (seg(u, .2, .3) - seg(u, .5, .6))
        for i, (r, p, f) in enumerate(R_):
            d = max(0, seg(u, .15, .15 + .5 * ((i * .37) % 1)))
            r.location = (p[0] + j * math.sin(f), p[1], p[2] + .03 * abs(math.sin(5 * lt + f)))
            r.rotation_euler = (.3 * math.sin(2 * t + f), f, .2 * math.sin(3 * t + f))
        bu(T, t, lt, b, .0, 1.95, .05, z=lerp(-.62, -.10, ease(seg(u, .10, .42))), look=(.4 * math.sin(4 * lt), .0), brow=-.7, wide=1., tilt=.06 * math.sin(8 * lt), arms=(1.6, 1.6), blink=lt - 1.0)
        cam((lerp(.75, -.20, ease(u)), lerp(-1.25, -.75, u), lerp(1.35, 1.25, u)), (.0, 1.95, 1.02), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_plant(S, T):
    """And it gave what a large plant gives in four years. A model: two cooling towers and a dome on the slab beside the small stone oven; four calendars fall past the plant; both light the same row of lamps."""
    E8.cavekitchen(.7, False)
    E8.slab(1.75, 1.75, .74)
    iv = mat("o_twr", (.55, .50, .36), .6, coat=.2)
    for x, s in ((.55, .9), (1.10, 1.)):
        o = V.lathe("twr", [(.26, 0), (.20, .22), (.165, .42), (.175, .58), (.19, .66), (.178, .66), (.155, .42), (.19, .2), (.25, 0)], iv, None, n=70)
        o.location, o.scale = (x, 1.85, .74), (s, s, s)
    K.prim("uv_sphere", "dme", mat("o_dme", (.05, .28, .19), .25, coat=.8), None, loc=(.80, 1.52, .86), radius=.15, segments=50, ring_count=30)
    K.prim("cylinder", "dme", mat("o_dme", (.05, .28, .19), .25, coat=.8), None, loc=(.80, 1.52, .80), radius=.15, depth=.13, vertices=60)
    ov = U.Oven((-1.05, 1.80, .74), .62, .2, 3, 9)
    st = W.Dots(180, (.74, .72, .58), .2, "twd")
    Q_ = np.random.default_rng(2).random((180, 4))
    LM = []
    for i in range(12):
        x = -1.35 + .245 * i

        g_ = K.pbr("o_lm%d" % i, (.95, .75, .35), .2, coat=1., emit=(1, .66, .18), es=0.)
        K.tube("lms", [(x, 1.95, 1.95 + .05 * math.cos(1.2 * x)), (x, 1.95, 1.86 + .05 * math.cos(1.2 * x))], .006, G.INK(), None)
        K.prim("ico_sphere", "lms", g_, None, loc=(x, 1.95, 1.80 + .05 * math.cos(1.2 * x)), scale=(.045, .045, .06), subdivisions=4)
        LM.append(g_)
    K.tube("lms", [(-1.7, 1.95, 1.92), (0, 1.95, 2.0), (1.7, 1.95, 1.92)], .007, G.INK(), None)
    CL = []
    for i in range(4):
        c = K.empty("cal", (0, 0, 0))
        K.prim("cube", "cal", mat("o_pp", (.72, .62, .40), .8), c, scale=(.10, .035, .12), size=2, bevel=.006)
        K.prim("cube", "cal", P.RUST(), c, loc=(0, 0, .095), scale=(.102, .037, .026), size=2, bevel=.006)
        for r in range(3):
            for k in range(5):
                K.prim("cube", "cal", G.INK(), c, loc=(-.068 + .034 * k, -.037, .035 - .045 * r), scale=(.009, .002, .011), size=2)
        CL.append(c)
    z = P.ziad((-.10, 2.45, 0), 0)

    def anim(t, lt, u):
        for i, c in enumerate(CL):
            k = seg(u, .30 + .13 * i, .42 + .13 * i)
            c.location = (.36 + .29 * i, 1.38, .86 + 1.6 * (1 - k * k) + .05 * math.sin(PI * seg(u, .42 + .13 * i, .48 + .13 * i)))
            c.rotation_euler = (0, .12 * (-1) ** i + 1.4 * (1 - k), .1 * i - .15)
        ov.heat(.6 + .4 * math.sin(5 * t))
        a = (Q_[:, 0] + .4 * t) % 1
        s = np.where(Q_[:, 1] < .5, .55, 1.10)
        st.set(np.column_stack([s + .30 * a * (Q_[:, 2] - .3) + .10 * (Q_[:, 1] - .5), 1.85 + .1 * Q_[:, 2], 1.36 + .55 * a]), .030 * np.sin(PI * a) * (.4 + Q_[:, 3]))
        for i, g_ in enumerate(LM):
            U.ES(g_, 1.6 * seg(u, .08 + .05 * i, .12 + .05 * i))
        zi(T, t, z, (lerp(.30, .48, seg(u, .3, .5)), -.32, lerp(1.10, 1.36, seg(u, .3, .5)), -.7, .4), (-.48, -.32, 1.34, -.7, .4), 1, yaw=lerp(-.5, .5, seg(u, .15, .45)), pitch=.04, brows=.6, blink=lt - 1.0)
        cam((lerp(-1.05, .45, ease(u)), lerp(-.90, -.75, u), lerp(1.55, 1.40, u)), (lerp(-.40, .20, ease(u)), 1.9, 1.20), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_thief(S, T):
    """I found the thief! It is the kitchen itself! Inspector's coat again; he claps one orange cuff round the arch of the oven; the oven looks guilty: two eyes over the mouth."""
    E8.cavekitchen(.9, False)
    ov = U.Oven((.62, 2.05, 0), 1.55, -.25, 4, 24)
    EY = []
    for s in (-1, 1):
        K.prim("uv_sphere", "ove", O.IVOR(), ov.E, loc=(s * .13, -.40, .68), radius=.085, segments=40, ring_count=26)
        i = K.empty("ovi", (s * .13, -.40, .68), ov.E)
        K.prim("uv_sphere", "ove", G.INK(), i, loc=(0, -.066, 0), radius=.034, segments=30, ring_count=20)
        EY.append(i)
    b = U.burghi("sleuth")
    cf = K.empty("cff", (0, 0, 0))
    for x in (0, .30):
        K.prim("torus", "cff", O.BRASS(), cf, loc=(x, 0, 0), rot=(PI / 2, 0, 0), major_radius=.095, minor_radius=.016, major_segments=60)
    for i in range(4):
        K.prim("torus", "cff", O.BRASS(), cf, loc=(.115 + .024 * i, 0, 0), rot=((PI / 2) * (i % 2), 0, 0), major_radius=.016, minor_radius=.005, major_segments=24)

    def anim(t, lt, u):
        ov.heat(.8 - .5 * seg(u, .45, .6))
        k = ease(seg(u, .30, .46))
        cf.location, cf.rotation_euler = (lerp(-.30, -.22, k), 1.02, lerp(1.42, .92, k)), (0, lerp(-.5, .10, k), 0)
        for i in EY:
            i.rotation_euler = (.35 * k, 0, lerp(.0, -.7, k) + .5 * math.sin(3 * lt) * (1 - k))
        bu(T, t, lt, b, -.62, 1.60, .50, look=(.8, -.1), brow=.9, wide=.4, tilt=lerp(-.06, .08, k), arms=(1.2 + .8 * (u > .55), lerp(2.2, 1.5, k)), blink=lt - .9)
        cam((lerp(-.65, .20, ease(u)), lerp(-1.10, -.75, u), lerp(1.12, 1.25, u)), (.0, 1.75, 1.05), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_closed(S, T):
    """Case closed, Mr Inspector. Ziad shuts the thick file and a great stamp comes down on it: closed; dust; two hands shake."""
    E3.dark(.95)
    E3.desk(1.25, 1.1)
    z = P.ziad((-.35, 1.85, 0), .12)
    b = U.burghi("sleuth")
    K.prim("cube", "fle", K.pbr("o_fle", (.52, .33, .12), .8, bump=.4, bscale=20), None, loc=(.0, 1.10, .79), scale=(.36, .24, .045), size=2, bevel=.012)
    sg = U.sign("s29_closed.png", .52, .22, None, (0, 1.08, .842), rot=(-PI / 2, 0, 0))
    st = K.empty("stp", (0, 0, 0))
    K.prim("cube", "stp", O.WOOD(0), st, loc=(0, 0, .04), scale=(.29, .15, .04), size=2, bevel=.015)
    V.lathe("stp", [(0, .40), (.06, .38), (.065, .32), (.028, .24), (.03, .12), (.07, .08), (0, .08)], O.WOOD(1), st, n=40)
    D_ = W.Dots(90, (.72, .60, .38), 0, "dst")
    Q_ = np.random.default_rng(3).random((90, 4))

    def anim(t, lt, u):
        k = seg(u, .16, .24)
        up = ease(seg(u, .36, .55))
        st.location = (lerp(0, .10, up), 1.08, .855 + .85 * (1 - k * k) + .70 * up)
        st.rotation_euler = (0, .35 * up, 0)
        sg.hide_render = u < .24
        for c in sg.children_recursive:
            c.hide_render = u < .24
        f = seg(u, .24, .7)
        D_.set(np.column_stack([(.35 + .6 * f) * np.cos(6.28 * Q_[:, 0]), 1.08 + (.2 + .4 * f) * np.sin(6.28 * Q_[:, 0]), .84 + .25 * f * Q_[:, 1]]), .016 * (f > 0) * (1 - f) * (.4 + Q_[:, 3]))
        h = seg(u, .16, .24) - up
        zi(T, t, z, (.40, -.58, lerp(1.62, 1.22, max(0, min(1, k - up))), -.5, .3), (-.26, -.40, .98, -.3, .6), 1, yaw=.25, pitch=.12 - .10 * up, brows=.5, blink=lt - 1.0)
        bu(T, t, lt, b, .72, 1.75, -.30, look=(-.7, lerp(-.5, .1, up)), brow=.9, wide=.3, tilt=.07 * math.sin(6 * lt) * up, arms=(1.5, 1.9 + .3 * math.sin(9 * lt) * up), blink=lt - .7)
        cam((lerp(.45, -.10, u), lerp(-.75, -.55, u), lerp(1.75, 1.50, u)), (.12, 1.4, 1.08), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim
