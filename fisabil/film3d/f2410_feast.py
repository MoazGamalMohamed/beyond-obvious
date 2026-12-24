"""FILM 24, scene 10: the banquet. Every plate has a guest, and every guest is a plate."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
SOURCES = [(1, 1, "BBC Wildlife"), (3, 3, "BBC Wildlife"), (7, 7, "Discover Magazine")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .45
    m1 = w(1) + (e(1) - w(1)) * .46
    m3 = w(3) + (e(3) - w(3)) * .42
    m7 = w(7) + (e(7) - w(7)) * .52
    m8 = w(8) + (e(8) - w(8)) * .52
    return [dict(t0=0, f=live(s_gong)), dict(t0=w(0) - .3, f=live(s_welcome)), dict(t0=m0, f=live(s_course)), dict(t0=w(1) - .3, f=live(s_worms)), dict(t0=m1, f=live(s_snail)), dict(t0=w(2) - .3, f=live(s_polite)), dict(t0=w(3) - .3, f=live(s_leech)), dict(t0=m3, f=live(s_noteat)),
            dict(t0=e(3) + .1, f=live(s_slurp)), dict(t0=w(4) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_second)), dict(t0=w(6) - .3, f=live(s_every)), dict(t0=w(7) - .3, f=live(s_tower)), dict(t0=m7, f=live(s_tumble)), dict(t0=w(8) - .3, f=live(s_third)), dict(t0=m8, f=live(s_shadow)),
            dict(t0=e(8) + .1, f=live(s_freeze)), dict(t0=w(9) - .3, f=live(s_lantern)), dict(t0=w(10) - .3, f=live(s_flee)), dict(t0=w(11) - .3, f=live(s_king))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def room(seed, k=1.05, doors=((-1.9, 1.4, .95), (2.0, 1.3, .85)), **kw):
    h = U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=seed, kind=3, k=k, doors=doors, puddles=0, stones=kw.pop("stones", 5), **kw)
    f = lambda x, y0, s: (x, y0 + .12 * math.sin(x + seed), 2.30 - s * (1 - (x / 2.3) ** 2))
    for y0, s, n in ((2.7, .42, 8), (1.75, .16, 5)):                  # paper lanterns for the feast
        K.tube("gar", [f(lerp(-2.3, 2.3, i / 12), y0, s) for i in range(13)], .009, U.WALN(), None)
        for i in range(n):
            x, y, z = f(lerp(-1.95, 1.95, i / (n - 1)), y0, s)
            c = ((1, .40, .03), (.16, .55, .05), (.90, .16, .01), (1, .60, .07))[(i + int(y0)) % 4]
            m = K.pbr("u_lan%d" % ((i + int(y0)) % 4), tuple(.7 * q for q in c), .8, emit=c, es=.55)
            K.prim("uv_sphere", "gar", m, None, loc=(x, y, z - .13), scale=(.105, .105, .088), segments=30, ring_count=18)
            for q in (-1, 1):
                K.prim("cylinder", "gar", U.WALN(), None, loc=(x, y, z - .13 + q * .083), radius=.042, depth=.016, vertices=20)
    return h


CLO = lambda: mat("u_clg", (.10, .28, .15), .85, bump=.3, bscale=40, col2=(.14, .36, .19), cscale=9)


def table(x, y, h, r=.40, z=.52, lamp=True):
    """A round table with a green cloth, a candle and a plate of cream. Returns (empty at the top, plate)."""
    E = K.empty("tbt", (x, y, h(x, y) + z))
    K.prim("cylinder", "tt", CLO(), E, loc=(0, 0, -.012), radius=r, depth=.024, vertices=70, bevel=.008)
    V.lathe("tt", [(r, -.006), (r + .012, -.09), (r + .010, -.17), (r + .03, -.22)], CLO(), E, n=100, wave=.05)
    V.lathe("tt", [(0, -.02), (.05, -.05), (.04, -.30), (.16, -z + .04), (.20, -z), (0, -z)], U.WALN(), E, n=40)
    P = K.empty("ttp", (0, -.08, .0), E)
    V.lathe("tt", [(0, .004), (.09, .004), (.10, .012), (.155, .034), (.158, .040), (.098, .020), (0, .014)], K.pbr("u_plt", (.72, .62, .40), .10, coat=1.), P, n=60)
    q = random.Random(int(x * 10 + y))
    for i in range(8):
        a, c = 2.4 * i, .032 * math.sqrt(i)
        K.prim("uv_sphere", "tt", U.CREM(), P, loc=(c * math.cos(a), c * math.sin(a), .035 + .07 * (1 - c / .09)), scale=(.045, .045, .036), segments=18, ring_count=12)
    if lamp:
        CL, LL, fl = X.candlelamp((x + .20, y + .16, h(x, y) + z), watt=9, s=.45)
    return E, P


def bib(par, loc, s=1.):
    return K.prim("uv_sphere", "bib", K.pbr("u_bib", (.78, .72, .50), .8, bump=.3, bscale=60, sss=.1), par, loc=loc, scale=(.10 * s, .03 * s, .11 * s), segments=30, ring_count=18)


def upworm(wm, x, y, z0, t, i, H=.62, lean=.0, dip=0.):
    """A worm that sits upright at table; dip = its head goes down to the plate (towards -y)."""
    P = []
    for j in range(11):
        f = j / 10
        P.append((x + (.13 * math.sin(2.2 * t + i + 6.0 * f) + .02) * min(1, 2.2 * f) + lean * f * f, y - .16 * f * f - .22 * dip * f ** 2, z0 + H * f * (1 - .42 * dip * f)))
    wm.set(P[::-1])


def s_gong(S, T):
    """A gong of copper in the hall; Burghi strikes it with a ladle; from all corners small feet, soft bellies and long bodies hurry to the tables."""
    h = room(151)
    for x, y in ((-1.1, 1.9), (.2, 2.4), (1.4, 1.9)):
        table(x, y, h)
    b = U.burghi(lamp=False)
    G_ = K.empty("gng", (.62, .55, h(.6, .5) + 1.32))
    V.lathe("gg", [(0, .0), (.12, .02), (.13, .0), (.40, -.01), (.44, .03), (.44, .06), (.40, .02), (0, .03)], K.pbr("u_gng", (.72, .40, .08), .30, .35, coat=.8, bump=.25, bscale=18), G_, n=90).rotation_euler.x = PI / 2
    for q in (-1, 1):
        K.prim("cylinder", "gf", U.WALN(), None, loc=(.62 + q * .54, .60, h(.6, .5) + .92), radius=.028, depth=1.85, vertices=24)
    K.prim("cylinder", "gf", U.WALN(), None, loc=(.62, .60, h(.6, .5) + 1.86), rot=(0, PI / 2, 0), radius=.030, depth=1.20, vertices=24)
    LA = K.empty("ldl", (0, 0, 0))
    K.tube("ld", [(0, 0, 0), (0, 0, .42)], .014, U.WALN(), LA)
    K.prim("uv_sphere", "ld", U.RUST(), LA, loc=(0, 0, .46), radius=.065, segments=26, ring_count=16)
    SN = [U.snail(.62) for _ in range(2)]
    WM = [U.Worm(.035) for _ in range(4)]
    SP = [U.Spider(s=.7), U.Spider(s=.55)]
    U.key(.5, (0, .5, 1.))

    def anim(t, lt, u):
        hit = seg(u, .12, .20)
        vib = math.exp(-2.2 * max(0, lt - .20 * lt / max(u, 1e-3))) if u > .20 else 0
        G_.rotation_euler = (.10 * vib * math.sin(24 * lt), 0, .05 * vib * math.sin(31 * lt))
        bu(T, t, lt, b, -.05, .35, -.55, z=h(0, .3), look=(.4, .3), wide=.9, brow=1, tilt=.03 * math.sin(40 * lt) * vib, arms=(1.4, lerp(1.6, 2.3, hit) - .4 * seg(u, .22, .35)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        LA.location = claw(1)
        LA.rotation_euler = (.1, lerp(-.5, .75, hit) - .8 * seg(u, .22, .35), 0)
        k = seg(u, .25, 1.)
        for i, (e, st) in enumerate(SN):
            s = (-1) ** i
            x = s * lerp(3.0, 1.75, k)
            e.location, e.rotation_euler = (x, 1.35 + .4 * i, h(x, 1.4)), (0, 0, PI if s > 0 else 0)
            st(t)
        for i, wm in enumerate(WM):
            s = (-1) ** i
            f = s * lerp(3.4, .7 + .45 * i, k)
            wm.set([(f + s * .12 * j, 1.35 + .25 * i + .07 * math.sin(1.6 * j - 9 * t), h(f, 1.4) + .035 + .05 * max(0, math.sin(1.6 * j - 9 * t))) for j in range(7)])
        for i, sp in enumerate(SP):
            s = (1, -1)[i]
            x = s * lerp(3.2, .9, k)
            sp.E.location, sp.E.rotation_euler = (x, 2.9, h(x, 2.9)), (0, 0, -s * PI / 2)
            sp.set(t, walk=12 * t, feel=.5)
        cam((lerp(-.8, .35, ease(u)), lerp(-1.9, -1.6, u), lerp(1.1, 1.45, u)), (lerp(.25, .15, u), .9, lerp(1.15, .95, u)), 19, roll=lerp(-.07, .05, u) + .01 * vib * math.sin(50 * lt))
        return {}
    return anim


def cloche():
    e = K.empty("clo", (0, 0, 0))
    V.lathe("cl", [(.235, 0), (.245, .015), (.225, .03), (.215, .10), (.17, .18), (.09, .225), (0, .235)], K.pbr("u_slv", (.70, .60, .38), .22, .35, coat=1.), e, n=80)
    K.prim("uv_sphere", "cl", U.BRASS(), e, loc=(0, 0, .262), radius=.030, segments=22, ring_count=14)
    return e


def s_welcome(S, T):
    """Please, sit down! Burghi as head waiter: a napkin over the arm, on the other claw a silver dome; he lifts it with a flourish."""
    h = room(152)
    for x, y in ((-1.3, 1.9), (1.3, 1.9)):
        table(x, y, h)
    b = U.burghi(lamp=False)
    TY = K.empty("try", (0, 0, 0))
    K.prim("cylinder", "ty", U.BRASS(), TY, radius=.27, depth=.014, vertices=70)
    q = random.Random(2)
    for i in range(16):
        a, c = 2.4 * i, .040 * math.sqrt(i)
        K.prim("uv_sphere", "ty", U.CREM(), TY, loc=(c * math.cos(a), c * math.sin(a), .04 + .13 * (1 - c / .17)), scale=(.062, .062, .05), segments=20, ring_count=14)
    CL_ = cloche()
    NP = K.mesh("nap", [(lerp(-.09, .09, i / 7), .015 * math.sin(4 * i / 7 * PI) * (j / 9), -.36 * j / 9) for j in range(10) for i in range(8)], [(j * 8 + i, j * 8 + i + 1, (j + 1) * 8 + i + 1, (j + 1) * 8 + i) for j in range(9) for i in range(7)], K.pbr("u_bib", (.78, .72, .50), .8, bump=.3, bscale=60, sss=.1), None)
    U.key(.62, (0, .3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .40, .62))
        bu(T, t, lt, b, .05, .45, -.05, z=h(0, .4), look=(-.2, .0), wide=.8, brow=.9, tilt=.06 * math.sin(3 * lt), nod=.05, arms=(1.85, lerp(1.7, 2.5, k)), blink=lt - 1.)
        bpy.context.view_layer.update()
        a, c = claw(-1), claw(1)
        TY.location = a + Vector((-.02, -.10, .06))
        p = TY.location + Vector((0, 0, .008))
        CL_.location = p.lerp(c + Vector((0, -.04, -.22)), k)
        CL_.rotation_euler = (0, .35 * k, 0)
        NP.location = c + Vector((.05, .03, .0)) if k < .02 else c + Vector((.10, .03, -.02))
        cam((lerp(.40, -.20, ease(u)), lerp(-1.70, -1.45, u), 1.25), (lerp(-.02, -.06, u), .3, lerp(1.05, 1.10, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_course(S, T):
    """The first course: cream with bacteria. On the plate a tower of cream; between the folds a tiny cook looks out, salutes, and goes under again."""
    h = room(153, .8)
    E, P = table(0, .35, h, .62, .60)
    TW = K.empty("twr", (0, .27, h(0, .3) + .62))
    TW.scale = (1.5,) * 3
    q = random.Random(5)
    for i in range(34):
        a, f = 2.4 * i, i / 33
        c = .17 * (1 - f) ** .8
        K.prim("uv_sphere", "tw", U.CREM(), TW, loc=(c * math.cos(a), c * math.sin(a), .03 + .26 * f), scale=(.060 * (1 - .4 * f), .060 * (1 - .4 * f), .046 * (1 - .3 * f)), segments=22, ring_count=14)
    CS = [U.Cook((x, y, z), r, .30, i, par=TW) for i, (x, y, z, r) in enumerate(((-.07, -.135, .05, .3), (.10, -.09, .13, -.4), (.0, -.03, .27, 0)))]
    U.key(.62, (0, .3, .9))

    def anim(t, lt, u):
        for i, c in enumerate(CS):
            f = max(0, math.sin(2.6 * lt + 2.1 * i)) ** .5
            c.z0 = (.05, .13, .27)[i] - .10 * (1 - f)
            c.set(t + i, talk=.5, look=(0, .3), R=(-.17, -.10, .42), hop=0)
        TW.rotation_euler.z = .5 * math.sin(.6 * lt)
        cam((lerp(-.45, .25, ease(u)), lerp(-.75, -.52, u), lerp(1.15, .98, u)), (0, .25, lerp(.82, .85, u)), 26, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_worms(S, T):
    """These are worms. Four of them, thin and white as noodles, sit upright round the table; one after the other bows and sucks the cream; one hiccups."""
    h = room(154)
    E, P = table(0, .75, h, .55, .52)
    WM = [U.Worm(.030, mouth=False) for _ in range(4)]
    XY = [(-.62, .98), (-.22, 1.22), (.24, 1.22), (.64, .98)]
    U.key(.62, (0, .6, .9))

    def anim(t, lt, u):
        for i, (wm, (x, y)) in enumerate(zip(WM, XY)):
            d = max(0, math.sin(3.2 * lt - 1.3 * i)) ** 2
            x_ = -.30 * math.copysign(1, x) * (abs(x) > .4) * d
            upworm(wm, x, y, h(x, y) + .02, t, 1.7 * i, .98 + .04 * (i == 2) * math.sin(20 * lt), x_, d)
        cam((lerp(-.75, .40, ease(u)), lerp(-1.10, -.85, u), lerp(1.05, 1.15, u)), (0, .85, lerp(.78, .82, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_snail(S, T):
    """And this is a snail. And their food is cream. The napkin round the soft neck, both feelers in the air, it scrapes its plate clean from the rim inwards."""
    h = room(155)
    E, st = U.snail(1.15)
    bb = bib(E, (.0, 0, 0), 1.)
    bb.hide_render = True
    PL = K.empty("plt", (-.62, .12, h(-.6, .1) + .03))
    V.lathe("pl", [(0, 0), (.15, .0), (.17, .012), (.26, .05), (.264, .058), (.165, .024), (0, .016)], K.pbr("u_plt", (.72, .62, .40), .10, coat=1.), PL, n=70)
    B_ = []
    for i in range(14):
        a, c = 2.4 * i, .048 * math.sqrt(i)
        B_.append((K.prim("uv_sphere", "pl", U.CREM(), PL, loc=(c * math.cos(a), c * math.sin(a), .03 + .05 * (1 - c / .2)), segments=20, ring_count=14), c * math.cos(a)))
    table(1.4, 2.2, h)
    U.key(.62, (0, .4, .6))

    def anim(t, lt, u):
        E.location, E.rotation_euler = (.12 - .03 * math.sin(5 * lt), .20, h(.1, .2)), (0, 0, PI + .22)
        st(t, 1.)
        for i, (o, x) in enumerate(B_):
            s = 1 - .9 * seg(u * 1.25 - (.2 - x) * 1.6 - .1, 0, .2)
            o.scale = (.070 * s, .070 * s, .055 * s)
        cam((lerp(-1.15, -.45, ease(u)), lerp(-1.25, -1.10, u), lerp(.62, .82, u)), (lerp(-.30, -.10, u), .18, .38), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def loom(le, t, x, y, z0, H=1.3, lean=(0, 0), k=0., sway=.08):
    """A leech that stands up on its tail and bends over: the lip looks to lean."""
    P = []
    for j in range(9):
        f = 1 - j / 8
        P.append((x + lean[0] * f ** 2.2 + sway * math.sin(1.7 * t + 2.6 * f) * f, y + lean[1] * f ** 2.2, z0 + H * (f - .28 * f ** 4)))
    le.set(P, k)


def s_polite(S, T):
    """Well-behaved customers. Burghi beams, folds his hands; behind him something tall and ringed rises, higher, bends over his hat and looks at the worms."""
    h = room(156, .95)
    E, P = table(-1.15, .95, h, .42)
    WM = [U.Worm(.027, mouth=False) for _ in range(2)]
    b = U.burghi(lamp=False)
    LE = U.Leech(.125, 1.6, 34)
    U.key(.60, (0, .4, 1.2))

    def anim(t, lt, u):
        for i, wm in enumerate(WM):
            d = max(0, math.sin(3.2 * lt - 1.6 * i)) ** 2
            upworm(wm, -1.45 + .60 * i, 1.32, h(-1.2, 1.3), t, i, .92, 0, d)
        k = ease(seg(u, .18, .75))
        loom(LE, t, .62, 1.35, h(.6, 1.3), lerp(.2, 2.35, k), (-.75 * k, -.55 * k))
        bu(T, t, lt, b, .22, .45, .15, z=h(.2, .4), look=(lerp(-.6, .5, seg(u, .62, .74)), lerp(-.1, .8, seg(u, .66, .78))), wide=lerp(.5, 1.1, seg(u, .66, .78)), brow=1, tilt=.05, arms=(1.7, 1.7), blink=lt - .8)
        cam((lerp(-.35, .10, ease(u)), lerp(-1.80, -2.05, u), 1.25), (lerp(-.15, .02, u), .6, lerp(1.05, 1.28, u)), 20, roll=lerp(.04, -.06, u))
        return {}
    return anim


def s_leech(S, T):
    """This is a leech. The portrait: thirty shining rings of honey and olive, a round lip, no eyes; it turns the lip slowly, left, right, and finds us."""
    h = room(157, .7, ((-1.6, 1.4, .9),))
    LE = U.Leech(.17, 1.6, 34)
    K.light("AREA", (-1.2, -1.4, 2.4), 70, (1, .80, .48), .5, (0, .3, 1.2)).visible_glossy = False
    K.light("AREA", (1.3, 1.4, 2.0), 90, (.62, 1, .62), .6, (0, .3, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        a = lerp(-.9, .25, ease(u)) + .12 * math.sin(2 * lt)
        loom(LE, t, .15, .75, h(0, .7), 1.62, (.75 * math.sin(a), -.72 * math.cos(a)), .1 + .1 * math.sin(2.4 * lt), .05)
        cam((lerp(-.55, .25, ease(u)), lerp(-1.75, -1.35, ease(u)), lerp(1.05, 1.25, u)), (lerp(-.05, .08, u), .3, lerp(1.02, 1.12, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_noteat(S, T):
    """And it does not eat cream. It has a napkin round its neck and a plate before it; it pushes the plate away with its lip; it turns to the neighbour's chair, where a fat worm is chewing."""
    h = room(158)
    E, P = table(0, .45, h, .62, .52)
    LE = U.Leech(.12, 1.5, 34)
    WM = U.Worm(.042, mouth=False)
    bb = bib(None, (0, 0, 0), 1.6)
    U.key(.62, (0, .5, .9))

    def anim(t, lt, u):
        p = ease(seg(u, .10, .32))
        a = ease(seg(u, .45, .70))
        L_ = (lerp(.55, -.60, a), lerp(-.62, -.10, a))
        loom(LE, t, -.70 + .0, 1.02, h(-.7, 1.), 1.40 - .18 * p * (1 - a), (L_[0] + 1.0 * a * .9, L_[1]), .05, .03)
        P.location = (lerp(-.25, .05, p), lerp(-.05, -.22, p), 0)
        d = max(0, math.sin(4 * lt)) ** 2
        upworm(WM, .72, .98, h(.7, .9), t, 1, 1.05, -.15 * d, .5 * d)
        bb.location = (-.62, .82, h(-.7, 1.) + .78)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.55, -1.35, u), lerp(1.25, 1.18, u)), (lerp(-.12, .06, u), .6, .90), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_slurp(S, T):
    """Slurp. A flash of rings across the table; the chair on the right rocks, empty; the leech sits as before, only thicker; a napkin floats down."""
    h = room(159)
    E, P = table(0, .45, h, .62, .52)
    LE = U.Leech(.12, 1.5, 34)
    WM = U.Worm(.042, mouth=False)
    CH = C_chair((.80, 1.0, h(.8, 1.)), -.5)
    NP = K.mesh("nap", [(lerp(-.12, .12, i / 7), lerp(-.12, .12, j / 7), .02 * math.sin(i) * math.cos(j)) for j in range(8) for i in range(8)], [(j * 8 + i, j * 8 + i + 1, (j + 1) * 8 + i + 1, (j + 1) * 8 + i) for j in range(7) for i in range(7)], K.pbr("u_bib", (.78, .72, .50), .8, bump=.3, bscale=60, sss=.1), None)
    U.key(.62, (0, .5, .9))

    def anim(t, lt, u):
        a = ease(seg(u, .16, .26)) * (1 - ease(seg(u, .34, .52)))
        fat = ease(seg(u, .30, .50))
        P0 = []
        for j in range(9):
            f = 1 - j / 8
            up = Vector((-.70 + .30 * f ** 2.2 + .03 * math.sin(1.7 * t + 2 * f), 1.02 - .35 * f ** 2.2, h(-.7, 1.) + 1.35 * (f - .28 * f ** 4)))
            st = Vector((-.70 + 1.44 * f, 1.02 - .06 * math.sin(PI * f), h(-.7, 1.) + .75 * math.sin(PI * min(1, f * 1.15) * .72) + .25 * f))
            P0.append(tuple(up.lerp(st, a)))
        LE.set(P0, .05 + .85 * fat)
        gone = seg(u, .25, .30)
        upworm(WM, .74, .98, h(.7, .9) - 4 * (gone > .5), t, 1, 1.05 * (1 - .5 * gone), 0, 0)
        CH.rotation_euler.x = .16 * math.exp(-2.4 * max(0, u - .28)) * math.sin(16 * u) * (u > .28)
        g = seg(u, .30, 1.)
        NP.location = (.70 + .22 * math.sin(7 * g), .85, lerp(1.45, .62, g))
        NP.rotation_euler = (.5 * math.sin(6 * g), .6 * math.cos(7 * g), 2 * g)
        NP.hide_render = g <= 0
        cam((lerp(-.25, .30, ease(u)), lerp(-1.65, -1.45, u), 1.15), (lerp(.0, .08, u), .6, .88), 21, roll=lerp(-.05, .06, u))
        return {}
    return anim


def C_chair(loc, rot):
    """A plain chair of dark wood."""
    e = K.empty("chr", loc)
    e.rotation_euler.z = rot
    w = U.WALN()
    K.prim("cube", "ch", w, e, loc=(0, 0, .40), scale=(.19, .19, .02), size=2, bevel=.012)
    for x in (-.16, .16):
        for y in (-.16, .16):
            K.prim("cylinder", "ch", w, e, loc=(x, y, .20), radius=.016, depth=.40, vertices=16)
        K.prim("cylinder", "ch", w, e, loc=(x, .17, .64), radius=.016, depth=.50, vertices=16)
    for z in (.60, .74, .86):
        K.prim("cube", "ch", w, e, loc=(0, .17, z), scale=(.16, .010, .026), size=2, bevel=.006)
    return e


def s_where(S, T):
    """Where has the customer gone?! Burghi looks under the table cloth, under the plate, under the napkin; on the chair only one crumb of cream."""
    h = room(160)
    E, P = table(-.50, .55, h, .50, .52)
    CH = C_chair((.95, 1.05, h(.9, 1.)), -.6)
    K.prim("uv_sphere", "crm", U.CREM(), CH, loc=(.02, -.03, .435), scale=(.04, .035, .02), segments=20, ring_count=12)
    b, z = U.burghi(lamp=False), U.ziad()
    CL_ = cloche()
    U.key(.62, (0, .5, 1.0))

    def anim(t, lt, u):
        s = seg(u, .45, .60)
        z.location, z.rotation_euler = (-1.05, 1.15, h(-1., 1.1)), (0, 0, .5)
        zi(T, t, z, None, None, 1, yaw=.35, pitch=.08, brows=.4, lids=-.15, blink=lt - .7)
        bu(T, t, lt, b, .28, .45, lerp(-.5, .6, s), z=h(.3, .4), look=(lerp(-.6, .6, s), lerp(-.6, -.2, s)), wide=1.1, brow=1, tilt=lerp(-.16, .12, s), nod=.10, arms=(lerp(2.1, 1.5, s), 1.5), blink=lt - 1.2)
        bpy.context.view_layer.update()
        CL_.location = claw(-1) + Vector((-.06, -.05, -.24))
        CL_.rotation_euler = (0, -.3, 0)
        cam((lerp(-.50, .30, ease(u)), lerp(-1.85, -1.60, u), 1.25), (lerp(-.08, .12, u), .6, lerp(.95, 1.0, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_second(S, T):
    """He became the second course. The leech lies on a silver tray, content, thick in the middle; in the middle something still moves: a small bulge wanders up, wanders down; a sprig of green at its side."""
    h = room(161, .9)
    E, P = table(0, .40, h, .80, .56, lamp=False)
    P.location.z = -9
    K.prim("cylinder", "ty", K.pbr("u_slv", (.70, .60, .38), .22, .35, coat=1.), None, loc=(0, .35, h(0, .4) + .575), scale=(1, .55, 1), radius=.68, depth=.018, vertices=90, bevel=.006)
    LE = U.Leech(.115, 1.2, 34)
    BG = K.prim("uv_sphere", "blg", bpy.data.materials["u_le1"], None, radius=1, segments=34, ring_count=22)
    lf = K.pbr("u_lef", (.12, .34, .04), .5)
    for i in range(9):
        a = .3 * i
        K.prim("uv_sphere", "prs", lf, None, loc=(.46 + .05 * math.cos(a * 3), .14 + .03 * i * .5, h(0, .4) + .61 + .012 * i), scale=(.045, .030, .012), rot=(.3 * math.sin(i), .4 * math.cos(i), i), segments=16, ring_count=10)
    CL, LL, fl = X.candlelamp((-.62, .72, h(0, .4) + .56), watt=12, s=.6)
    U.key(.62, (0, .3, .9))

    def anim(t, lt, u):
        z = h(0, .4) + .66
        P0 = [(lerp(-.44, .44, j / 8), .32 + .06 * math.sin(1.2 * j + 1.2 * t), z + .02 * math.sin(1.6 * t + j) + (.10 if j == 0 else 0)) for j in range(9)]
        LE.set(P0, .32 + .05 * math.sin(2 * lt))
        x = .26 * math.sin(2.1 * lt)
        BG.location = (x, .30, z + .055 + .015 * math.sin(6 * lt))
        BG.scale = (.105, .10, .125)
        cam((lerp(-.55, .35, ease(u)), lerp(-.95, -.78, u), lerp(1.25, 1.05, u)), (0, .32, lerp(.68, .70, u)), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_every(S, T):
    """Every customer here is a dish! He looks round the hall, and under each guest a plate shines: worm on a plate, snail on a plate, leech on a plate, spider on a plate."""
    h = room(162)
    b = U.burghi(lamp=False)
    pm = K.pbr("u_plt", (.72, .62, .40), .10, coat=1.)
    PL = []
    for x, y, r in ((-1.55, 1.05, .42), (-.72, 1.65, .50), (.95, 1.75, .46), (1.65, 1.05, .52)):
        e = K.empty("bpl", (x, y, h(x, y) + .02))
        V.lathe("bp", [(0, 0), (r * .60, .0), (r * .66, .02), (r, .09), (r * 1.01, .10), (r * .64, .035), (0, .025)], pm, e, n=90)
        PL.append(e)
    WM = U.Worm(.036, mouth=False)
    SE, st = U.snail(.62)
    LE = U.Leech(.09, 1.2, 30)
    SP = U.Spider(s=.78)
    U.key(.60, (0, .5, 1.0))

    def anim(t, lt, u):
        for i, e in enumerate(PL):
            k = ease(seg(u, .12 + .13 * i, .24 + .13 * i))
            e.scale = (max(.001, k * (1 + .12 * math.sin(14 * k) * (1 - k))),) * 3
        upworm(WM, -1.55, 1.15, h(-1.5, 1.) + .06, t, 0, .72, 0, .1)
        SE.location, SE.rotation_euler = (-.72, 1.65, h(-.7, 1.6) + .06), (0, 0, PI + .9)
        st(t)
        loom(LE, t, .98, 1.85, h(.9, 1.7) + .06, 1.0, (-.25, -.35), .1)
        SP.E.location, SP.E.rotation_euler = (1.65, 1.05, h(1.6, 1.) + .06), (0, 0, -.35)
        SP.set(t, feel=.8, wag=.5)
        bu(T, t, lt, b, .06, .42, lerp(.35, -.45, ease(u)), z=h(0, .4), look=(lerp(-.8, .8, ease(u)), .0), wide=1.1, brow=1, tilt=.05 * math.sin(4 * lt), arms=(1.5, 1.5), blink=lt - 1.4)
        cam((lerp(-.65, .60, ease(u)), lerp(-1.95, -2.05, u), lerp(1.45, 1.55, u)), (0, .9, lerp(.82, .78, u)), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def stack(z0=0.):
    """The tower of guests: cream, worms and snail, leech, spider."""
    CR_ = K.empty("bas", (0, .8, z0))
    q = random.Random(5)
    for i in range(46):
        a, c = 2.4 * i, .095 * math.sqrt(i)
        K.prim("uv_sphere", "bs", U.CREM(), CR_, loc=(c * math.cos(a), .8 * c * math.sin(a), .10 + .16 * (1 - c / .65)), scale=(.15, .15, .115), segments=22, ring_count=14)
    CS = [U.Cook((x, y, .16), r, .55, i, par=CR_) for i, (x, y, r) in enumerate(((-.38, -.40, .3), (.0, -.50, 0), (.38, -.40, -.3)))]
    SE, st = U.snail(.55)
    WM = [U.Worm(.027, mouth=False) for _ in range(3)]
    LE = U.Leech(.085, 1., 30)
    SP = U.Spider(s=.72)
    return CR_, CS, SE, st, WM, LE, SP


def s_tower(S, T):
    """And the whole bill begins with the cream. The guests make an acrobats' pyramid: at the bottom the cream with its cooks, on it snail and worms, on them the leech, on top the spider with both arms in the air."""
    h = room(163)
    z0 = h(0, .8)
    CR_, CS, SE, st, WM, LE, SP = stack(z0)
    U.key(.62, (0, .6, .9))

    def anim(t, lt, u):
        s = .02 * math.sin(2.6 * lt)
        for i, c in enumerate(CS):
            c.set(t + i, talk=.4, look=(0, .8), L=(.20, -.04, .42), R=(-.20, -.04, .42), hop=0)
        SE.location, SE.rotation_euler = (.16 + s, .80, z0 + .36), (0, 0, PI + .5)
        st(t)
        for i, wm in enumerate(WM):
            x = (-.42, -.26, .50)[i]
            wm.set([(x + s * (1 + f) + .06 * math.sin(3 * t + i + 7 * f) * min(1, 2 * f), .72, z0 + .32 + .50 * f) for f in [1 - j / 12 for j in range(13)]])
        LE.set([(lerp(-.55, .58, j / 8) + 2 * s, .75, z0 + .95 + .05 * math.sin(.9 * j + 1.6 * t)) for j in range(9)], .25)
        SP.E.location, SP.E.rotation_euler = (3 * s, .75, z0 + 1.02), (0, 2 * s, .0)
        SP.set(t, feel=1., wag=.6)
        cam((lerp(-.95, .30, ease(u)), lerp(-1.45, -2.05, ease(u)), lerp(.45, 1.15, ease(u))), (0, .75, lerp(.35, .85, ease(u)) + z0), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_tumble(S, T):
    """Without it, nobody is left. The cream is pulled away like a table cloth; for one moment they all hang in the air and look down; then everything falls."""
    h = room(164)
    z0 = h(0, .8)
    CR_, CS, SE, st, WM, LE, SP = stack(z0)
    U.key(.62, (0, .6, .9))

    def anim(t, lt, u):
        p = seg(u, .06, .22) ** 2
        CR_.location.x = 6 * p
        for i, c in enumerate(CS):
            c.set(t + i, talk=1., look=(.6, .3), hop=0)
        g = max(0, u - .42) * (lt / max(u, 1e-3))
        f_ = lambda z_, d: max(z0 + .06, z_ - 4.9 * max(0, g - d) ** 2)
        SE.location = (.16 + .7 * min(g, .45), .80, f_(z0 + .36, 0))
        SE.rotation_euler = (0, 2.2 * min(g, .45), PI + .5)
        st(t)
        for i, wm in enumerate(WM):
            x = (-.42, -.26, .50)[i] * (1 + 1.6 * min(g, .5))
            q = min(1, g / .35)
            wm.set([(x + .07 * math.sin(9 * t + i + 7 * f) + lerp(0, .5 * f * (-1) ** i, q), .72 - .3 * q * f, f_(z0 + .32 + .50 * f, .02 * i)) for f in [1 - j / 12 for j in range(13)]])
        LE.set([(lerp(-.55, .58, j / 8) - .3 * min(g, .5), .75 - .2 * min(g, .5), f_(z0 + .95 + .05 * math.sin(.9 * j + 1.6 * t), .05 + .02 * abs(j - 4))) for j in range(9)], .25)
        SP.E.location = (.3 * min(g, .6), .62, f_(z0 + 1.02, .12) + .02)
        SP.E.rotation_euler = (0, .5 * math.sin(6 * g) * (g > .1), .8 * g)
        SP.set(t, walk=20 * t if .42 > u > .22 or g > 0 else None, feel=.4)
        cam((lerp(.45, -.25, ease(u)), lerp(-1.75, -1.55, u), lerp(1.05, .75, u)), (.02, .7, lerp(.80, .42, ease(seg(u, .4, .8))) + z0), 21, roll=lerp(.05, -.09, u))
        return {}
    return anim


def s_third(S, T):
    """And the spider waits for the third course! She sits at her table, napkin on, and looks (without eyes) at the leech, which suddenly feels thin; Burghi makes himself flat between them."""
    h = room(165)
    b = U.burghi(lamp=False)
    SP = U.Spider(s=1.25)
    bb = bib(SP.B, (0, -.13, -.06), .8)
    LE = U.Leech(.10, 1.2, 32)
    E, P = table(-.98, .55, h, .40, .40, lamp=True)
    U.key(.62, (0, .5, 1.0))

    def anim(t, lt, u):
        SP.E.location, SP.E.rotation_euler = (-1.05, 1.20, h(-1., 1.2) + .10), (0, 0, .75)
        SP.set(t, feel=1., chew=1., crouch=.1 * math.sin(3 * lt))
        sh = .012 * math.sin(40 * lt)
        loom(LE, t, 1.05 + sh, 1.10, h(1., 1.1), 1.15, (.25, .05), .35 - .3 * u, .02)
        bu(T, t, lt, b, .15, .45, .0, z=h(.1, .4), look=(-.8 if (lt % 1.4) < .7 else .8, .1), wide=1.1, brow=1, tilt=.04 * math.sin(5 * lt), arms=(1.25, 1.25), blink=lt - 1.3)
        cam((lerp(.40, -.35, ease(u)), lerp(-1.95, -1.75, u), 1.20), (lerp(.05, -.06, u), .7, .92), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_shadow(S, T):
    """And who waits for the spider? Over the white spider a shadow slides, ring after ring, leg after leg; she lifts the front legs; they tremble."""
    U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=166, kind=2, k=.42, doors=(), puddles=0, stones=4)
    SP = U.Spider((0, .55, .04), .1, 1.35)
    KG = U.King(3.2, .16, crown=True)
    LS = K.light("SPOT", (-1.7, -2.2, 3.0), 900, (1, .76, .42), .04, (0, 1.2, .5), None, 58, .4)

    def anim(t, lt, u):
        f = lerp(-1.6, 2.6, ease(u))
        KG.lay(lambda s: (-1.05 + .5 * (f - s) * .55 - .35, -.95 + .10 * math.sin(1.7 * (f - s)), 1.95 + .06 * math.sin(3 * (f - s)) + .20 * (f - s) * .1), t, 16 * lt)
        SP.set(t, feel=1., crouch=.35 * ease(seg(u, .4, .7)) + .02 * math.sin(44 * lt))
        cam((lerp(-.35, .45, ease(u)), lerp(-1.15, -.90, u), lerp(.95, .72, u)), (0, .6, lerp(.40, .45, u)), 22, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_freeze(S, T):
    """All stop eating. A long silence at the tables; the cream in the bowls draws rings, tock, tock, tock, as if somebody heavy walked far away; many, many feet, slowly."""
    h = room(167, .8)
    E, P = table(0, .55, h, .70, .52, lamp=True)
    P.location.z = -9
    V.lathe("bw", [(0, .0), (.10, .0), (.19, .06), (.24, .15), (.25, .165), (.225, .155), (.18, .08), (0, .025)], U.COPPER(), K.empty("bwl", (0, .42, h(0, .5) + .52)), n=80)
    z0 = h(0, .5) + .52 + .125
    K.prim("cylinder", "crs", U.CREM(), None, loc=(0, .42, z0), radius=.212, depth=.012, vertices=80)
    RS = [K.prim("torus", "crr", U.CREM(), None, loc=(0, .42, z0 + .005), major_radius=1, minor_radius=.035, major_segments=80) for _ in range(5)]
    WM = [U.Worm(.030, mouth=False) for _ in range(3)]
    SE, st = U.snail(.60)
    U.key(.45, (0, .5, .9))

    def anim(t, lt, u):
        for i, o in enumerate(RS):
            f = (lt * 1.1 - .13 * i) % 1
            s = .02 + .19 * f
            o.scale = (s, s, .10 * (1 - f) + .001)
        for i, wm in enumerate(WM):
            x, y = ((-.72, .95), (-.28, 1.22), (.30, 1.22))[i]
            upworm(wm, x, y, h(x, y), 0, 1.7 * i, 1.0, 0, .15)
        SE.location, SE.rotation_euler = (.95, 1.05, h(.9, 1.) + .02), (0, 0, PI + .4)
        st(0, 0.)
        j = .006 * math.exp(-8 * ((lt * 1.1) % 1)) * math.sin(60 * lt)
        cam((lerp(-.35, .12, ease(u)), lerp(-1.15, -.45, ease(u)), lerp(1.15, .98, u) + j), (0, .5, lerp(.80, .66, u) + j), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_lantern(S, T):
    """Burghi... put out the lantern. Ziad, quite close, whispers; the light lies only on half of his face; his hand is already round the lamp's brass wheel."""
    h = room(168, .35)
    z, b = U.ziad(), U.burghi(lamp=False)
    CL, LL, fl = X.candlelamp((.12, -.06, h(0, 0) + .95), watt=20, s=1.0)
    LL.data.color = (1, .66, .30)
    U.key(.20, (0, .3, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.25, .48, h(-.2, .4)), (0, 0, .35)
        CL.location = (.14, -.06, h(0, 0) + .92 + .004 * math.sin(30 * lt))
        zi(T, t, z, A.grip(z, Vector((.10, -.04, h(0, 0) + 1.28)), -.6, .6), None, 1, yaw=lerp(-.35, .25, ease(seg(u, .3, .5))), pitch=.05, brows=.9, lids=.25, blink=lt - .4)
        bu(T, t, lt, b, .62, .62, -.6, z=h(.6, .6), look=(-.7, .1), wide=1.2, brow=1, tilt=.02 * math.sin(40 * lt), arms=(1.3, 1.3), blink=lt - 1.1)
        LL.data.energy = 20 * (1 + .1 * math.sin(17 * lt))
        cam((lerp(.35, -.05, ease(u)), lerp(-1.25, -1.0, u), 1.42), (.06, .3, lerp(1.36, 1.40, u)), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_flee(S, T):
    """Why have they all run away? One second: a storm of legs and bellies in all directions, plates in the air; then only Burghi with a tray in an empty hall."""
    h = room(169, .85)
    b = U.burghi(lamp=False)
    T1 = [table(x, y, h, .36, .46, lamp=False) for x, y in ((-1.3, 1.5), (1.3, 1.5))]
    SP = [U.Spider(s=.8), U.Spider(s=.65)]
    SN = [U.snail(.6) for _ in range(2)]
    WM = [U.Worm(.04) for _ in range(5)]
    PL = [K.empty("fpl", (0, 0, 0)) for _ in range(5)]
    for e in PL:
        V.lathe("fp", [(0, 0), (.09, .0), (.10, .010), (.165, .034), (.168, .040), (.098, .018), (0, .012)], K.pbr("u_plt", (.72, .62, .40), .10, coat=1.), e, n=50)
    TY = K.empty("try", (0, 0, 0))
    K.prim("cylinder", "ty", U.BRASS(), TY, radius=.22, depth=.014, vertices=60)
    U.key(.60, (0, .5, 1.0))

    def anim(t, lt, u):
        k = seg(u, .02, .45)
        for i, sp in enumerate(SP):
            s = (-1) ** i
            x = s * lerp(.5, 4.2, k)
            sp.E.location, sp.E.rotation_euler = (x, 1.0 + .5 * i, h(x, 1.)), (0, 0, s * PI / 2)
            sp.set(t, walk=30 * t, feel=.3)
        for i, (e, st) in enumerate(SN):
            s = (-1) ** i
            x = s * lerp(.9, 4.0, k ** 1.5)
            e.location, e.rotation_euler = (x, 2.0 + .3 * i, h(x, 2.)), (0, 0, 0 if s > 0 else PI)
            st(t)
        for i, wm in enumerate(WM):
            s = (-1) ** i
            f = s * lerp(.3, 4.4, k ** 1.2)
            wm.set([(f - s * .11 * j, .9 + .35 * i + .09 * math.sin(1.7 * j - 26 * t), h(f, 1.) + .04 + .12 * max(0, math.sin(1.7 * j - 26 * t))) for j in range(7)])
        for i, e in enumerate(PL):
            g = lt - .06 * i
            zz = .55 + 2.6 * g - 4.9 * g * g if g > 0 else .55
            e.location = ((-1.3, 1.3, -.9, 1.0, .5)[i] * (1 + .3 * min(g, 1.)), 1.3 + .2 * (i % 3), max(.03, zz))
            e.rotation_euler = (9 * min(g, .7), 6 * min(g, .7), i) if zz > .03 else (0, 0, i)
        s = seg(u, .45, .60)
        bu(T, t, lt, b, .05, .45, lerp(1.2, -.2, ease(seg(u, 0, .4))) if u < .4 else -.2 + .3 * math.sin(3 * lt), z=h(0, .4), look=(.8 * math.sin(4 * lt), .1), wide=1.1, brow=1, tilt=.06 * math.sin(3 * lt), arms=(2.0, 1.5), blink=lt - 1.9)
        bpy.context.view_layer.update()
        TY.location = claw(-1) + Vector((-.02, -.10, .06))
        cam((lerp(-.45, .35, ease(u)), lerp(-1.75, -2.0, u), 1.30), (0, .7, lerp(1.0, .98, u)), 19, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_king(S, T):
    """Because the king is hungry. The lamp goes out; in the opening at the end of the hall a last amber glow; before it two long feelers unfold, then a small crown, then legs, legs, legs."""
    h = U.hall((5.0, 4.6, 3.2), (0, 1.4), seed=170, kind=3, k=.16, doors=((0, 1.25, 1.35),), puddles=0, stones=5)
    KG = U.King(4.2, .20, crown=True)
    BK = K.light("POINT", (.1, 8.2, 1.5), 700, (1, .50, .12), .5)
    RM = K.light("AREA", (-1.8, 3.4, 2.7), 50, (1, .70, .34), .5, (0, 4.0, 1.0))
    RM.visible_glossy = False
    b, z = U.burghi(lamp=False), U.ziad()

    def anim(t, lt, u):
        f = lerp(-1.6, 1.7, ease(u))
        KG.lay(lambda s: (.45 * math.sin(1.3 * (f - s)), 5.6 - 1.35 * (f - s + 1.2), .30 + .95 * ease(seg(5.6 - 1.35 * (f - s + 1.2), 3.0, 4.3)) + .75 * max(0, 1 - s / .9) ** 1.5), t, 9 * lt, up=.3)
        BK.data.energy = 700 * (1 + .08 * math.sin(7 * lt))
        bu(T, t, lt, b, .62, .35, PI - .25, z=h(.6, .3) - .10, look=(0, 0), tilt=.02 * math.sin(44 * lt), arms=(1.3, 1.3), blink=9)
        z.location, z.rotation_euler = (-.65, .35, h(-.6, .3) - .10), (0, 0, PI + .25)
        zi(T, t, z, None, None, 1, yaw=0, blink=9)
        cam((lerp(-.12, .12, u), lerp(-1.55, -1.15, u), lerp(1.45, 1.35, u)), (0, 2.5, lerp(1.10, 1.02, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim
