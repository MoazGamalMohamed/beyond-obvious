"""FILM 24, scene 15: night over the field. If a whole world lived down there, where else is one hiding? And who is knocking now?"""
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
SOURCES = [(2, 2, "Discover Magazine")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_night)), dict(t0=w(0) - .3, f=live(s_look)), dict(t0=w(1) - .3, f=live(s_bed)), dict(t0=w(2) - .3, f=live(s_rise)), dict(t0=g(2, .36), f=live(s_planet)), dict(t0=g(2, .66), f=live(s_under)), dict(t0=w(3) - .3, f=live(s_flat)), dict(t0=w(4) - .3, f=live(s_no)),
            dict(t0=w(5) - .3, f=live(s_joke)), dict(t0=g(5, .34), f=live(s_door)), dict(t0=w(6) - .3, f=live(s_follow)), dict(t0=g(6, .36), f=live(s_giant)), dict(t0=g(6, .74), f=live(s_gone)), dict(t0=w(7) - .3, f=live(s_lost)), dict(t0=e(7) + .1, f=live(s_tock)),
            dict(t0=w(8) - .3, f=live(s_pipes)), dict(t0=w(9) - .3, f=live(s_nopipes)), dict(t0=e(9) + .1, f=live(s_wave))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def stars(n=900, seed=3, low=.03, r=70., big=1., twinkle=True):
    """Stars over the field, some gold, some green white. Returns set(t)."""
    q = np.random.default_rng(seed)
    a, e_ = q.uniform(0, 6.283, n), np.arcsin(q.uniform(low, 1, n))
    P = r * np.column_stack([np.cos(e_) * np.cos(a), np.cos(e_) * np.sin(a), np.sin(e_)])
    s = big * (.035 + .11 * q.random(n) ** 5)
    ph = q.uniform(0, 6.283, n)
    k = q.random(n) < .35
    D1, D2 = W.Dots(int(k.sum()), (1, .70, .32), 5., "u_s1"), W.Dots(int((~k).sum()), (.86, 1, .84), 5., "u_s2")

    def f(t):
        z = s * (1 + .28 * np.sin(2.6 * t + ph) * twinkle)
        D1.set(P[k], z[k])
        D2.set(P[~k], z[~k])
    return f


def warm(loc, tgt, e_=30, size=.5):
    l = K.light("AREA", loc, e_, (1, .72, .38), size, tgt)
    l.visible_glossy = False
    return l


def night(seed, k=1., **kw):
    h = U.field("night24", k, seed, **kw)
    return h, stars(seed=seed)


def s_night(S, T):
    """Crickets. A wide field in the night; the whole sky is full; two small figures lie on a bale of straw, a lantern beside them, the lid at their feet."""
    h, st = night(31)
    z0 = h(0, .6)
    U.Lid((-.9, .2, h(-.9, .2)))
    bm = mat("u_bal", (.58, .38, .10), .95, bump=1.8, bscale=22, col2=(.40, .24, .06), cscale=7)
    K.prim("cylinder", "bal", bm, None, loc=(.45, 1.5, h(.4, 1.5) + .50), rot=(PI / 2, 0, PI / 2), radius=.58, depth=1.7, vertices=70, bevel=.07)
    z, b = U.ziad(), U.burghi()
    CL, LL, fl = X.candlelamp((-.15, .55, h(-.1, .5)), watt=60, s=1.1)
    warm((-.4, -.6, z0 + 1.2), (.4, 1.2, z0 + 1.0), 26)

    def anim(t, lt, u):
        st(t)
        z.location, z.rotation_euler = (.10, .98, h(0, .9) - .02), (-.16, 0, .08)
        zi(T, t, z, None, None, 1, yaw=.15, pitch=-.38, brows=.4, blink=lt - 1.2)
        bu(T, t, lt, b, .88, .95, -.10, z=h(.8, .9), look=(-.1, .8), wide=.6, brow=.5, nod=-.22, arms=(1.3, 1.3), blink=lt - .8)
        LL.data.energy = 60 * (1 + .08 * math.sin(17 * lt))
        cam((lerp(-1.9, -.6, ease(u)), lerp(-3.0, -2.5, u), lerp(2.4, 1.15, ease(u)) + z0), (.35, 1.0, lerp(2.4, 1.35, ease(u)) + z0), 19, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_look(S, T):
    """If a whole world lived here without the sun... where does another one hide? Ziad's face from below in lantern light, behind it nothing but stars; one of them falls."""
    h, st = night(32)
    z0 = h(0, .5)
    z = U.ziad()
    warm((.8, -1.0, z0 + .9), (0, .4, z0 + 1.5), 34)
    K.light("AREA", (-1.4, 1.2, z0 + 2.2), 40, (.55, 1, .72), .6, (0, .4, z0 + 1.5)).visible_glossy = False
    SH = K.tube("sho", [(0, 0, 0)] * 6, .05, K.pbr("u_sho", (1, .8, .4), .5, emit=(1, .78, .36), es=4), None, [.02, .15, .35, .6, 1, .3])

    def anim(t, lt, u):
        st(t)
        z.location, z.rotation_euler = (.05, .50, z0), (0, 0, lerp(.25, -.15, u))
        k = ease(seg(u, .12, .45))
        zi(T, t, z, (.34, -.28, lerp(.95, 1.62, k), -.3, .5), None, 1, yaw=lerp(.2, -.05, u), pitch=lerp(-.05, -.22, k), brows=.6, blink=lt - 1.3)
        f = seg(u, .48, .66)
        p = Vector((-22, 42, 34)).lerp(Vector((10, 44, 22)), f)
        d = Vector((32, 2, -12)).normalized()
        A.pts(SH, [tuple(p + d * 2.2 * (i - 5)) for i in range(6)])
        SH.hide_render = not 0 < f < 1
        cam((lerp(-.55, .15, ease(u)), lerp(-1.15, -.95, u), lerp(.98, 1.10, u) + z0), (.02, .5, lerp(1.50, 1.62, u) + z0), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_bed(S, T):
    """Under my bed? Burghi's bed in the middle of the night field; he hangs head down over the edge; from the dark below look eight, ten, twelve round eyes; they blink; he pulls up his feet."""
    h, st = night(33, 1.)
    z0 = h(0, .8)
    BD_ = K.empty("bed", (.05, 1.0, z0))
    w = U.WALN()
    K.prim("cube", "bd", w, BD_, loc=(0, 0, .55), scale=(1.05, .50, .05), size=2, bevel=.02)
    for x in (-1.0, 1.0):
        for y in (-.44, .44):
            K.prim("cylinder", "bd", w, BD_, loc=(x, y, .30), radius=.045, depth=.62, vertices=24)
        K.prim("cube", "bd", w, BD_, loc=(x, 0, .85 if x < 0 else .72), scale=(.03, .48, .30 if x < 0 else .18), size=2, bevel=.03)
    K.prim("cube", "bd", K.pbr("u_bsh", (.76, .68, .46), .9, bump=.4, bscale=6), BD_, loc=(0, 0, .70), scale=(1.0, .48, .11), size=2, bevel=.08)
    K.prim("cube", "bd", mat("u_blk", (.10, .28, .15), .9, bump=.6, bscale=26, col2=(.62, .36, .08), cscale=3), BD_, loc=(.32, 0, .79), scale=(.68, .52, .05), size=2, bevel=.05)
    K.prim("uv_sphere", "bd", K.pbr("u_plw", (.80, .72, .50), .9), BD_, loc=(-.74, 0, .86), scale=(.24, .36, .10), segments=40, ring_count=26)
    b = U.burghi()
    HT = bpy.data.objects["bhat"]
    HT.scale = (.001,) * 3
    EY = []
    q = random.Random(7)
    ge = K.pbr("u_gey", (.80, .84, .50), .3, emit=(.75, .90, .36), es=1.1)
    for i in range(7):
        x, y, z_, r = -.82 + .27 * i, .85 + .12 * (i % 2), z0 + (.20, .32, .16, .30, .22, .34, .18)[i], q.uniform(.034, .055)
        E = K.empty("eys", (x, y, z_))
        for s in (-1, 1):
            K.prim("uv_sphere", "es", ge, E, loc=(s * r * 1.15, 0, 0), radius=r, segments=24, ring_count=16)
            K.prim("uv_sphere", "es", U.INK(), E, loc=(s * r * 1.15 - .1 * r, -r * .82, 0), radius=r * .45, segments=16, ring_count=10)
        EY.append((E, q.uniform(0, 3)))
    warm((-.8, -1.2, z0 + 1.9), (.1, .8, z0 + .8), 46)
    U.key(.30, (0, .8, .9))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .10, .38)) * (1 - ease(seg(u, .70, .80)))
        bu(T, t, lt, b, -.18, .92, .0, z=z0 + .26 + .10 * seg(u, .70, .78), look=(.2 * math.sin(3 * lt), lerp(.1, -.9, k)), wide=lerp(.6, 1.3, seg(u, .4, .5)), brow=.8, tilt=.05, nod=.45 * k, arms=(1.3 + .7 * seg(u, .7, .8), 1.3 + .7 * seg(u, .7, .8)), blink=9)
        b.rotation_euler.x = .55 * k
        for i, (E, p) in enumerate(EY):
            bl = abs(math.sin(1.7 * lt + p)) ** .15
            on = seg(u, .22 + .05 * i, .26 + .05 * i)
            E.scale = (max(.001, on), max(.001, on), max(.001, on * min(1, 12 * abs(math.sin(1.3 * lt + p)))))
            E.location.x = -.82 + .27 * i + .02 * math.sin(2 * lt + p)
        cam((lerp(.55, -.25, ease(u)), lerp(-1.85, -1.55, u), lerp(.95, .55, u) + z0), (0, .8, lerp(.85, .72, u) + z0), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_rise(S, T):
    """A little further. Ziad's finger points up; the lens flies along it, over the two of them, into the sky, towards a small orange point that grows."""
    h, st = night(34)
    z0 = h(0, .5)
    z, b = U.ziad(), U.burghi()
    MR = K.prim("uv_sphere", "mrs", K.pbr("u_mrs", (1, .40, .08), .6, emit=(1, .34, .05), es=2.2), None, loc=(4.0, 58, 30), radius=.42, segments=40, ring_count=26)
    warm((.6, -1.1, z0 + 1.2), (0, .5, z0 + 1.4), 36)

    def anim(t, lt, u):
        st(t)
        z.location, z.rotation_euler = (-.30, .50, z0), (0, 0, .10)
        zi(T, t, z, (.42, -.16, 1.80, -.2, .7), None, 1, yaw=.05, pitch=-.28, brows=.6, blink=lt - .6)
        bu(T, t, lt, b, .58, .60, .10, z=h(.5, .6), look=(.0, .9), wide=.9, brow=.8, nod=-.2, arms=(1.3, 1.5), blink=lt - 1.)
        k = ease(seg(u, .30, 1.))
        tg = Vector((.05, .5, 1.35 + z0)).lerp(Vector((4.0, 58, 30)), k ** 2 if k < 1 else 1)
        lc = Vector((lerp(-.45, .10, ease(u)), lerp(-1.55, -1.1, u), 1.05 + z0)).lerp(Vector((.6, 3.0, 3.4 + z0)), k)
        MR.scale = (1 + 1.6 * k,) * 3
        cam(tuple(lc), tuple(tg), lerp(20, 34, k), roll=lerp(-.05, .08, u))
        return {}
    return anim


def marsmat():
    return mat("u_mar", (.56, .20, .040), .95, bump=.8, bscale=5, col2=(.32, .085, .018), cscale=1.2)


def s_planet(S, T):
    """...said a scientist who has studied this cave: search... Mars turns before us, big, orange, with scars and craters and a white cap of ice; a little probe like a beetle flies by, its searchlight only touches the surface."""
    K.world((.004, .006, .005), 1)
    st = stars(900, 8, low=-1, r=80, big=1.1)
    n, m = 240, 150
    v, c = [], []
    for j in range(m):
        th = PI * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            p = Vector((math.sin(th) * math.cos(a), math.sin(th) * math.sin(a), math.cos(th)))
            f, g_ = K.fbm(1.7 * p.x, 1.7 * p.y, 1.7 * p.z + 4, 5), K.fbm(4 * p.x + 3, 4 * p.y, 4 * p.z, 4)
            can = math.exp(-((p.z + .10 + .10 * math.sin(3 * a) + .06 * g_) / .035) ** 2) * (math.sin(a - .4) < -.15)
            r = 1.9 * (1 + .010 * g_ - .020 * can)
            v.append(tuple(p * r))
            dk = max(0, min(1, .5 + 3.2 * (f + .10)))
            cc = (np.array((.80, .33, .07)) * (1 - dk) + np.array((.20, .060, .016)) * dk) * (1 + 1.1 * g_)
            cc = cc * (1 - .75 * can)
            ice = max(0, min(1, (abs(p.z) - .955 + .02 * g_) * 40))
            c.append(cc * (1 - ice) + np.array((.86, .82, .66)) * ice)
    PL = K.mesh("mrs", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], U.vcol("u_mrv", .95, .25, 14), None)
    PL.location = (.35, 1.6, .1)
    q = np.random.default_rng(4)
    U.paint(PL, np.clip(np.array(c), .004, 1))
    K.light("SUN", (-5, -4, 3), 3.4, (1, .86, .62), .02, (0, 1.6, 0))
    PB = K.empty("prb", (0, 0, 0))
    K.prim("cube", "pb", U.BRASS(), PB, scale=(.085, .06, .06), size=2, bevel=.012)
    for s in (-1, 1):
        K.prim("cube", "pb", K.pbr("u_pnl", (.05, .14, .09), .2, .3, coat=1.), PB, loc=(s * .24, 0, 0), scale=(.13, .004, .055), size=2)
    V.lathe("pb", [(0, .0), (.05, .02), (.085, .06)], U.CREAM(), K.empty("dsh", (0, 0, .07), PB), n=36)
    SL = K.light("SPOT", (0, 0, 0), 60, (1, .92, .62), .02, (0, 1, 0), None, 16, .4)

    def anim(t, lt, u):
        st(t)
        PL.rotation_euler = (.25, .1, 1.2 + .22 * lt)
        x = lerp(-1.5, .85, u)
        PB.location, PB.rotation_euler = (x, -.75 + .1 * math.sin(2 * u), lerp(.75, .35, u)), (.2, .2 * math.sin(lt), .5 * lt)
        SL.location = PB.location
        SL.rotation_euler = (Vector((x * .8 + .1, .2, -.1)) - PB.location).to_track_quat("-Z", "Y").to_euler()
        cam((lerp(-.5, .35, ease(u)), lerp(-3.4, -2.7, u), lerp(.5, .2, u)), (lerp(.0, .25, u), 1.0, .08), 25, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_under(S, T):
    """...under the ground of Mars, not only above it. A cut through the red earth: on top a rover digs a tiny scratch; far below a dark bubble in which, perhaps, somebody has put out a lamp: two small lights go on. A question mark of dust."""
    K.world((.060, .036, .014), .7)
    H_.gradient((0, 60, 0), (120, 50), [(0, (.62, .26, .05)), (.12, (.80, .42, .11)), (.30, (.55, .40, .15)), (.6, (.14, .20, .11)), (1, (.03, .08, .06))], 1.)
    n, m = 150, 150
    X_, Z_ = np.meshgrid(np.linspace(-3.2, 3.2, n), np.linspace(-4.4, 0, m))
    ns = np.array([K.fbm(x * .9, 2., z * .9, 4) for x, z in zip(X_.ravel(), Z_.ravel())]).reshape(X_.shape)
    n2 = np.array([K.fbm(x * 2.6, 6., z * 2.6, 3) for x, z in zip(X_.ravel(), Z_.ravel())]).reshape(X_.shape)
    tp = np.array([.10 * K.fbm(x * .8, 5., 1., 3) for x in X_[0]])
    d = np.hypot((X_ - .15) / 1.15, (Z_ + 3.05) / .72) + .16 * n2
    Y_ = -.08 * ns + np.where(d < 1, 1.0 * np.sqrt(np.maximum(0, 1 - np.minimum(d, 1) ** 5)), 0)
    Z2 = Z_ + tp[None, :] * np.clip(1 + Z_ / 1.0, 0, 1)
    o = K.mesh("cut", [(x, y, z) for x, y, z in zip(X_.ravel(), Y_.ravel(), Z2.ravel())], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .9, 1.2, 7), None)
    b_ = .5 + .5 * np.sin(7 * Z_ + 2.2 * ns)
    c = np.array((.50, .17, .034)) * (1 - b_[..., None]) + np.array((.30, .085, .020)) * b_[..., None]
    c = c * (1 + .4 * ns[..., None]) * np.where(d < 1, .55, 1)[..., None]
    U.paint(o, np.clip(c, .004, 1).reshape(-1, 3))
    K.terrain("top", marsmat(), (7.5, 14), 60, lambda x, y: float(np.interp(x, X_[0], tp)) + .12 * K.fbm(x * .5, y * .5, 3, 3) * min(1, max(0, (y + 7) / 2)), None).location = (0, 7, 0)
    RV = K.empty("rov", (0, .35, 0))
    K.prim("cube", "rv", U.CREAM(), RV, loc=(0, 0, .30), scale=(.22, .14, .07), size=2, bevel=.02)
    K.prim("cylinder", "rv", U.BRASS(), RV, loc=(-.12, 0, .48), radius=.014, depth=.28, vertices=14)
    K.prim("cube", "rv", U.COPPER(), RV, loc=(-.12, -.02, .64), scale=(.055, .035, .035), size=2, bevel=.010)
    K.prim("uv_sphere", "rv", U.INK(), RV, loc=(-.12, -.058, .64), radius=.022, segments=18, ring_count=12)
    WL = []
    for x in (-.20, 0, .20):
        for y in (-.16, .16):
            WL.append(K.prim("cylinder", "rv", U.IRON(), RV, loc=(x, y, .09), rot=(PI / 2, 0, 0), radius=.085, depth=.055, vertices=10))
    AR = K.empty("arm", (.20, -.05, .30), RV)
    K.tube("rv", [(0, 0, 0), (.16, 0, .14), (.28, 0, -.10), (.28, 0, -.24)], .016, U.BRASS(), AR)
    K.prim("cone", "rv", U.IRON(), AR, loc=(.28, 0, -.27), rot=(PI, 0, 0), radius1=.03, radius2=.004, depth=.10, vertices=18)
    CS = [U.Cook((x, .10, -3.62), r, .62, i) for i, (x, r) in enumerate(((-.35, .3), (.55, -.4)))]
    LL = [K.light("POINT", (x, -.15, -3.15), 0, c_, .06) for x, c_ in ((-.35, (.60, 1, .34)), (.55, (1, .62, .20)))]
    K.light("AREA", (-2.0, -3.4, 1.8), 150, (1, .80, .50), 1.0, (0, 0, -.6)).visible_glossy = False
    L2 = K.light("AREA", (1.5, -3.2, -2.0), 40, (.62, .95, .66), 1.0, (0, 0, -3))
    L2.visible_glossy = False
    QM = K.pbr("u_qml", (1, .74, .30), .5, emit=(1, .66, .20), es=1.6)
    Q_ = K.tube("qm", [(.62, -.30, -2.55 + .30), (.60, -.30, -2.55 + .52), (.40, -.30, -2.55 + .66), (.17, -.30, -2.55 + .52), (.24, -.30, -2.55 + .34), (.38, -.30, -2.55 + .20), (.39, -.30, -2.55 + .02)][1:], .040, QM, None)
    QD = K.prim("uv_sphere", "qm", QM, None, loc=(.39, -.30, -2.71), radius=.055, segments=24, ring_count=16)

    def anim(t, lt, u):
        RV.location = (lerp(-.9, -.35, ease(seg(u, 0, .3))), .35, .04 + .01 * math.sin(20 * lt) * (u < .3))
        for o_ in WL:
            o_.rotation_euler.y = 4 * lt * (u < .3)
        AR.rotation_euler.y = .12 * math.sin(16 * lt) * (u > .3)
        k = ease(seg(u, .12, .72))
        for i, c_ in enumerate(CS):
            on = seg(u, .64 + .07 * i, .68 + .07 * i)
            LL[i].data.energy = 16 * on
            c_.set(t + i, talk=.6 * on, look=(.0, .7), L=(.21, -.04, .16 + .26 * on + .04 * math.sin(9 * lt)), R=(-.21, -.04, .16), hop=.4 * on * abs(math.sin(6 * lt)))
        g = ease(seg(u, .74, .92))
        Q_.data.bevel_factor_end = max(.001, g)
        Q_.hide_render, QD.hide_render = g <= 0, u < .92
        zc = lerp(.35, -3.12, k)
        L2.location.z = zc + .8
        cam((lerp(-.9, .35, ease(u)), lerp(-2.4, -3.3, ease(u)), zc + .30), (lerp(-.25, .15, u), 0, zc), 22, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_flat(S, T):
    """I have an excellent flat there! Mars, evening: the wooden board stuck into the red sand, Burghi with a glass bowl over the hat, keys, a folding chair; the tie floats upward."""
    K.world((.060, .036, .014), 1)
    H_.gradient((0, 90, -20), (340, 110), [(0, (.55, .20, .04)), (.18, (.78, .38, .09)), (.30, (.62, .42, .14)), (.55, (.16, .22, .11)), (1, (.03, .08, .06))], 1.)
    h = lambda x, y: .9 * K.fbm(x * .10, y * .10, 9, 4) * min(1, abs(y - 1) / 9) + .04 * math.sin(y * 3.2 + 2 * K.fbm(x * .4, y * .4, 2, 3)) + .05 * K.fbm(x, y, 7, 3)
    K.terrain("ma", marsmat(), (70, 70), 170, lambda x, y: h(x, y + 25), None).location = (0, 25, 0)
    rk = mat("u_mrk", (.24, .075, .020), .95, bump=1.2, bscale=6)
    q = random.Random(4)
    for i in range(46):
        x, y = q.uniform(-13, 13), q.uniform(1.6, 26)
        r = q.uniform(.06, .30) * (1 + .04 * y)
        K.prim("ico_sphere", "rk", rk, None, loc=(x, y, h(x, y) + .2 * r), scale=(1, q.uniform(.7, 1.2), .7), radius=r, subdivisions=2)
    E, P = U.board("s24_sale.png", (.62, .70, h(.6, .7) - .06), -.12, 1.15)
    b = U.burghi()
    TI = bpy.data.objects["btie"]
    BW = U.Bowl()
    U.key(.75, (0, .4, 1.1))

    def anim(t, lt, u):
        s = math.sin(5 * lt)
        H = .16 * abs(math.sin(2.2 * lt))
        bu(T, t, lt, b, -.42, .40, .25, z=h(-.4, .4) + H, look=(.4, .1), wide=.9, brow=1, tilt=.06 * s, arms=(1.4 + .3 * s, 2.0 + .2 * s), blink=lt - .9)
        bpy.context.view_layer.update()
        BW.set(bpy.data.objects["b_head"].matrix_world @ Vector((0, 0, -.02)), (-.5, 3., .4))
        TI.rotation_euler = (-2.0 + .2 * s, .3 * math.sin(3 * lt), 0)
        cam((lerp(-.70, .35, ease(u)), lerp(-2.05, -1.85, u), lerp(.95, 1.10, u)), (lerp(.0, .10, u), .4, lerp(1.0, 1.04, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_no(S, T):
    """Burghi! No! Two hands, two eyebrows, one word; the straw hat blows off him."""
    h, st = night(37)
    z0 = h(0, .5)
    z, b = U.ziad(), U.burghi()
    HT = bpy.data.objects["bhat"]
    r0 = HT.location.copy()
    warm((-.9, -1.1, z0 + 1.5), (.1, .5, z0 + 1.3), 44)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .30, .42))
        z.location, z.rotation_euler = (-.42, .55, z0), (.06 * k, 0, .55)
        zi(T, t, z, (.46, -.44, 1.22 + .10 * k, -.2, .5), (-.20, -.50, 1.22 + .10 * k, -.2, .5), k, yaw=.40, pitch=.05, brows=-.6 + .3 * k, lids=.1, blink=9)
        bu(T, t, lt, b, .60 + .10 * k, .55, -.75, z=h(.6, .5), look=(-.7, .3), wide=.7 + .5 * k, brow=1, tilt=.22 * k, arms=(1.3, 1.3), blink=lt - .4)
        HT.location = r0 + Vector((.55 * seg(u, .42, .9), .2 * k, .40 * math.sin(PI * min(1, .9 * seg(u, .42, .9)))))
        cam((lerp(.30, -.05, ease(u)), lerp(-1.45, -1.15, ease(u)), lerp(1.25, 1.32, u) + z0), (lerp(.05, .10, u), .4, lerp(1.25, 1.30, u) + z0), 23, roll=lerp(-.04, .07, u))
        return {}
    return anim


def s_joke(S, T):
    """I was joking. Burghi grins, sets the hat straight and comes close to the lens: and you?"""
    h, st = night(38)
    z0 = h(0, .5)
    b = U.burghi()
    warm((.7, -1.3, z0 + 1.5), (0, .4, z0 + 1.1), 40)
    K.light("AREA", (-1.3, 1.2, z0 + 1.9), 34, (.55, 1, .72), .6, (0, .4, z0 + 1.1)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .30, .75))
        bu(T, t, lt, b, .0, lerp(.75, .15, k), .10 * math.sin(3 * lt), z=z0, look=(.0, .05), wide=.6 + .3 * k, brow=.8, tilt=.08 * math.sin(3 * lt), nod=.06 * k, arms=(1.3, lerp(2.7, 2.1, k)), blink=lt - .6)
        cam((lerp(-.45, .10, ease(u)), lerp(-1.45, -1.25, u), lerp(1.05, 1.22, u) + z0), (0, .4, lerp(1.02, 1.14, u) + z0), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_door(S, T):
    """If you found a door, closed for millions of years... would you open it? In the middle of the night field stands an old stone door; warm light in the gap, moss, a ring; the lens comes nearer; the gap opens the width of a hand; something breathes."""
    h, st = night(39, lid_at=(0, 1.2), clear=1.0)
    z0 = h(0, 1.2)
    sm = mat("u_std", (.30, .27, .16), .9, bump=1.4, bscale=5, col2=(.12, .17, .07), cscale=2.2)
    for x in (-.78, .78):
        K.prim("cube", "std", sm, None, loc=(x, 1.35, z0 + .95), scale=(.20, .24, 1.05), size=2, bevel=.05)
    K.prim("cube", "std", sm, None, loc=(0, 1.35, z0 + 2.12), scale=(1.12, .28, .19), size=2, bevel=.06)
    DR = K.empty("dor", (.57, 1.30, z0))
    K.prim("cube", "std", mat("u_std2", (.36, .31, .18), .9, bump=1.0, bscale=7, col2=(.17, .20, .08), cscale=3), DR, loc=(-.57, 0, .97), scale=(.565, .07, .965), size=2, bevel=.03)
    K.prim("torus", "std", U.COPPER(), DR, loc=(-.92, -.10, .98), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.018, major_segments=50)
    for i in range(7):                                               # rings cut into the stone
        a = 6.283 * i / 7
        K.prim("torus", "std", mat("u_std3", (.14, .13, .06), .9), DR, loc=(-.52 + .26 * math.cos(a) * (i > 0), -.072, 1.42 + .26 * math.sin(a) * (i > 0)), rot=(PI / 2, 0, 0), major_radius=.07, minor_radius=.008, major_segments=36)
    G = K.light("AREA", (0, 2.3, z0 + 1.0), 320, (1, .66, .22), 1.0, (0, 1.2, z0 + .9))
    G2 = K.light("POINT", (-.40, 1.75, z0 + .8), 60, (.70, 1, .34), .2)
    HZ = U.Haze(7, ((-.7, -.35), (.5, 1.1), (z0 + .1, z0 + .9)), 4, a=.28, r=(.16, .34))
    warm((-1.0, -1.2, z0 + 1.8), (0, 1.2, z0 + 1.1), 30)

    def anim(t, lt, u):
        st(t)
        DR.rotation_euler.z = -.36 * ease(seg(u, .35, .85)) - .012 * math.sin(3 * lt)
        HZ.set(t)
        G2.data.energy = 60 * (.7 + .3 * math.sin(2.4 * lt))
        cam((lerp(1.1, -.32, ease(u)), lerp(-2.4, -.55, ease(u)), lerp(.75, 1.15, u) + z0), (lerp(.05, -.20, u), 1.3, lerp(1.10, 1.02, u) + z0), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_follow(S, T):
    """Answer us, and follow us. Ziad holds the lantern to the lens; Burghi behind him writes a big check mark into the dark with a glowing straw."""
    h, st = night(40)
    z0 = h(0, .5)
    z, b = U.ziad(), U.burghi()
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=16, s=.75)
    MK = K.tube("chk", [(.80, .02, z0 + 1.62), (.92, .02, z0 + 1.48), (1.22, .02, z0 + 1.90)], .022, K.pbr("u_chk", (1, .72, .25), .5, emit=(1, .62, .16), es=3), None)
    for p in MK.data.splines[0].bezier_points:
        p.handle_left_type = p.handle_right_type = "VECTOR"
    warm((.2, -1.3, z0 + 1.5), (0, .4, z0 + 1.3), 34)

    def anim(t, lt, u):
        st(t)
        z.location, z.rotation_euler = (-.36, .50, z0), (0, 0, .18)
        g = Vector((-.02, -.16, z0 + 1.20))
        zi(T, t, z, A.grip(z, g, -.5, .3), None, 1, yaw=.05, pitch=.0, brows=.5, blink=lt - .9)
        CL.location = g + Vector((0, -.01, -.33))
        CL.rotation_euler = (0, .10 * math.sin(3 * lt), 0)
        k = ease(seg(u, .25, .70))
        MK.data.bevel_factor_end = max(.001, k)
        MK.hide_render = k <= 0
        bu(T, t, lt, b, .48, .62, .10, z=h(.4, .6), look=(.6, .6), wide=.8, brow=.8, tilt=.05, arms=(1.3, lerp(1.9, 2.6, k)), blink=lt - 1.3)
        cam((lerp(.35, -.05, ease(u)), lerp(-1.65, -1.45, u), 1.25 + z0), (.08, .4, lerp(1.22, 1.28, u) + z0), 22, roll=lerp(-.04, .05, u))
        return {}
    return anim


def giant(r=3.2):
    """A red giant star: a boiling ball of orange and gold cells. Returns (object, light node value)."""
    m = bpy.data.materials.new("u_gst")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    tc, n1, n2, cr, em, out, mp, mx, lw, ad = N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB"), N("ShaderNodeEmission"), N("ShaderNodeOutputMaterial"), N("ShaderNodeMapping"), N("ShaderNodeMath"), N("ShaderNodeLayerWeight"), N("ShaderNodeMath")
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    for n_, s in ((n1, 1.1), (n2, 3.6)):
        n_.inputs["Scale"].default_value, n_.inputs["Detail"].default_value = s, 5
        n_.inputs["Distortion"].default_value = .9
        nt.links.new(mp.outputs[0], n_.inputs["Vector"])
    mx.operation, ad.operation = "MULTIPLY_ADD", "SUBTRACT"
    nt.links.new(n2.outputs[0], mx.inputs[0])
    mx.inputs[1].default_value = .45
    nt.links.new(n1.outputs[0], mx.inputs[2])
    lw.inputs[0].default_value = .25
    nt.links.new(mx.outputs[0], ad.inputs[0])
    k = N("ShaderNodeMath")
    k.operation, k.inputs[1].default_value = "MULTIPLY", .22
    nt.links.new(lw.outputs["Facing"], k.inputs[0])
    nt.links.new(k.outputs[0], ad.inputs[1])
    el = cr.color_ramp.elements
    el[0].position, el[0].color = .42, (.20, .018, .001, 1)
    el[1].position, el[1].color = 1, (1, .80, .30, 1)
    for p, c in ((.58, (.72, .10, .006, 1)), (.72, (1, .34, .03, 1))):
        el.new(p).color = c
    nt.links.new(ad.outputs[0], cr.inputs[0])
    nt.links.new(cr.outputs[0], em.inputs[0])
    nt.links.new(em.outputs[0], out.inputs[0])
    o = K.prim("uv_sphere", "gst", m, None, radius=r, segments=128, ring_count=80)
    return o, em.inputs[1], mp.inputs["Rotation"]


def s_giant(S, T):
    """A star, bigger than our sun. A boiling orange ball fills the sky; beside it, like a gold pea on a plate, our sun, which makes itself big; the giant only looks... no, it only boils."""
    K.world((.003, .005, .004), 1)
    st = stars(900, 12, low=-1, r=80, big=1.1)
    G, E_, R_ = giant(3.4)
    G.location = (1.6, 5.2, .7)
    SN = K.prim("uv_sphere", "snn", K.pbr("u_snn", (1, .82, .36), .5, emit=(1, .72, .22), es=2.6), None, radius=.115, segments=44, ring_count=28)
    PR = [K.tube("prm", [(0, 0, 0)] * 7, .07, K.pbr("u_prm", (1, .32, .03), .5, emit=(1, .28, .02), es=1.8), None, [.3, .8, 1, 1.1, 1, .8, .3]) for _ in range(4)]

    def anim(t, lt, u):
        st(t)
        E_.default_value = 1.55 + .15 * math.sin(3 * lt)
        R_.default_value = (.10 * lt, .06 * lt, .22 * lt)
        SN.location = (lerp(-1.35, -1.05, u), .9, lerp(-.15, .05, u) + .03 * math.sin(6 * lt))
        SN.scale = (1 + .18 * abs(math.sin(5 * lt)),) * 3
        for i, o in enumerate(PR):
            a = (2.4, 2.9, 1.9, 3.4)[i]
            hh = .55 * (.6 + .4 * math.sin(1.5 * lt + 2 * i))
            A.pts(o, [(1.6 + (3.36 + hh * math.sin(PI * j / 6)) * math.cos(a + .05 * (j - 3) * 1.4), 5.0, .7 + (3.36 + hh * math.sin(PI * j / 6)) * math.sin(a + .05 * (j - 3) * 1.4)) for j in range(7)])
        cam((lerp(-1.9, -.6, ease(u)), lerp(-1.6, -2.3, u), lerp(-.2, .25, u)), (lerp(-.6, .55, ease(u)), 3, lerp(.05, .45, u)), 22, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_gone(S, T):
    """It has vanished! And it did not explode! The giant flickers like a bulb, draws in, small, smaller, a dot; plop. Only a thin ring of red dust and a black place between the stars."""
    K.world((.003, .005, .004), 1)
    st = stars(1100, 13, low=-1, r=80, big=1.1)
    G, E_, R_ = giant(1.5)
    G.location = (0, 3.2, .1)
    n = 1500
    D_ = W.Dots(n, (1, .30, .05), 1.2, "u_dsr")
    q = np.random.default_rng(5).random((n, 4))

    def anim(t, lt, u):
        st(t)
        k = seg(u, .22, .52)
        s = max(.0005, (1 - k ** 2.2) * (1 + .05 * math.sin(30 * lt) * (u < .3)))
        G.scale = (s,) * 3
        G.hide_render = k >= 1
        E_.default_value = lerp(1.6, .5, k) * (1 - .55 * (math.sin(37 * lt) > .3) * (.10 < u < .50))
        R_.default_value = (0, 0, .5 * lt + 4 * k)
        a = 6.283 * q[:, 0] + (.5 + .4 * q[:, 1]) * lt
        g = ease(seg(u, .30, 1.))
        r = (1.15 + .9 * q[:, 1] ** 2) * (.55 + .55 * g)
        D_.set(np.column_stack([r * np.cos(a), 3.2 + r * np.sin(a) * .95, .1 + .30 * r * np.sin(a) + .05 * (q[:, 2] - .5)]), (.004 + .010 * q[:, 3]) * g + 1e-6)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.0, -.4, u), lerp(.9, 1.0, u)), (0, 3.2, .1), 25, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_lost(S, T):
    """A star... got lost? Who loses a star?! Burghi searches: behind the straw bale, under his hat, in his own body flap; he shines a lantern at the sky."""
    h, st = night(43)
    z0 = h(0, .5)
    b = U.burghi()
    HT = bpy.data.objects["bhat"]
    r0 = HT.location.copy()
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=22, s=.7)
    warm((-.6, -1.3, z0 + 1.4), (0, .4, z0 + 1.1), 34)
    U.Lid((.95, 1.1, h(.9, 1.1)))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .05, .16)) * (1 - ease(seg(u, .34, .42)))
        k2 = ease(seg(u, .50, .66))
        bu(T, t, lt, b, .0, .45, lerp(.35, -.15, ease(u)), z=z0, look=(lerp(.2 * math.sin(4 * lt), .2, k2), lerp(.6 * k, .8, k2)), wide=1.1, brow=.9, tilt=.09 * math.sin(3 * lt), nod=-.16 * k2, arms=(lerp(1.3, 2.75, k), lerp(1.4, 2.75, k2)), blink=lt - 1.6)
        HT.location = r0 + Vector((-.10 * k, 0, .24 * k))
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.0, -.04, -.31))
        CL.rotation_euler = (0, .15 * math.sin(4 * lt), 0)
        cam((lerp(-.55, .35, ease(u)), lerp(-1.65, -1.50, u), lerp(1.10, .85, u) + z0), (.02, .4, lerp(1.08, 1.18, u) + z0), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_tock(S, T):
    """Tock. Tock. Tock. Under the chain and the lock the iron lid trembles; the beetle on guard looks down between its feet; a green breath comes out of the gap."""
    h, st = night(44)
    z0 = h(0, .6)
    LD = U.Lid((0, .6, z0))
    LK = K.empty("lck", (0, .16, z0 + .30))
    K.prim("cube", "lk", U.BRASS(), LK, loc=(0, 0, -.09), scale=(.105, .045, .085), size=2, bevel=.02)
    K.prim("cylinder", "lk", U.INK(), LK, loc=(0, -.046, -.085), rot=(PI / 2, 0, 0), radius=.018, depth=.006, vertices=24)
    K.tube("lk", [(-.06, 0, -.02), (-.06, 0, .07), (0, 0, .12), (.06, 0, .07), (.06, 0, -.02)], .016, U.IRON(), LK)
    CHN = [K.prim("torus", "chn", U.IRON(), None, loc=(.30 * math.cos(.21 * i), .60 + .30 * math.sin(.21 * i), z0 + .235), rot=(PI / 2 * (i % 2), .3, .21 * i), major_radius=.036, minor_radius=.011, major_segments=26) for i in range(30)]
    zc = [o.location.z for o in CHN]
    BG = U.Bug((.10, .34, z0 + .155), .15, .85, bag=False)
    G = K.light("POINT", (0, .60, z0 + .02), 0, (.60, 1, .36), .25)
    HZ = U.Haze(5, ((-.45, .45), (.15, .30), (z0 + .05, z0 + .35)), 9, a=.22, r=(.10, .20))
    warm((-.9, -.9, z0 + 1.3), (0, .5, z0 + .2), 30)

    def anim(t, lt, u):
        st(t)
        d = lt / max(u, 1e-3)
        K_ = [d * f for f in (.16, .42, .68)]
        a = [lt - q for q in K_ if lt >= q]
        s = a[-1] if a else 9
        k = math.exp(-9 * s) * abs(math.cos(26 * s))
        LD.set(.05 * min(1, k * 1.5), k)
        G.data.energy = 34 * k + 3
        LK.location.z = z0 + .30 + .05 * k
        LK.rotation_euler = (-.55, .3 * k * math.sin(30 * s), 0)
        for o, z_ in zip(CHN, zc):
            o.location.z = z_ + .035 * k
        HZ.set(t)
        BG.set(t, None)
        BG.E.location.z = z0 + .155 + max(0, 1.1 * s - 4.6 * s * s)
        BG.E.rotation_euler = (.35 * (u > .45), 0, .15 + .4 * len(a))
        cam((lerp(.65, -.10, ease(u)), lerp(-.95, -.50, ease(u)), lerp(.55, .48, u) + z0), (0, .45, lerp(.18, .19, u) + z0), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_pipes(S, T):
    """Those are pipes... aren't they? Burghi does not turn round; only his eyes go over the shoulder, down, back to us; the grin hangs crooked."""
    h, st = night(45)
    z0 = h(0, .5)
    LD = U.Lid((.55, 1.15, h(.5, 1.1)))
    G = K.light("POINT", (.55, 1.15, z0 - .05), 20, (.60, 1, .36), .25)
    b = U.burghi()
    warm((-.7, -1.2, z0 + 1.4), (0, .3, z0 + 1.1), 36)

    def anim(t, lt, u):
        st(t)
        a = (lt % .62)
        k = math.exp(-9 * a) * abs(math.cos(26 * a))
        LD.set(.06 * min(1, 1.5 * k), k)
        G.data.energy = 40 * k + 4
        s = seg(u, .20, .32) * (1 - seg(u, .62, .72))
        bu(T, t, lt, b, -.10, .20, -.10, z=z0, look=(.85 * s, -.55 * s), wide=lerp(.6, 1.3, seg(u, .2, .5)), brow=.9, tilt=.05 + .02 * math.sin(40 * lt), arms=(1.2, 1.4), blink=lt - .3)
        cam((lerp(-.35, .0, ease(u)), lerp(-1.40, -1.12, u), lerp(1.12, 1.18, u) + z0), (.03, .3, lerp(1.02, 1.08, u) + z0), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_nopipes(S, T):
    """I told you. There are no pipes in it. Ziad is already ten steps away and walks faster; over his shoulder he says it quite calmly."""
    h, st = night(46)
    z0 = h(0, .5)
    z, b = U.ziad(), U.burghi()
    TI = bpy.data.objects["btie"]
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=26, s=.75)
    warm((.6, -1.4, z0 + 1.4), (0, .5, z0 + 1.2), 38)
    LD = U.Lid((-.9, 5.0, h(-.9, 5)))
    G = K.light("POINT", (-.9, 5.0, z0 + .2), 60, (.60, 1, .36), .3)

    def anim(t, lt, u):
        st(t)
        ph = 7.5 * lt
        s = math.sin(ph)
        y = lerp(1.5, .35, u)
        z.location, z.rotation_euler = (-.30, y, h(-.3, y) + .045 * abs(s)), (.05, .02 * s, .12 + .06 * s)
        g = Vector((.02, y - .40, z0 + 1.02 + .03 * s))
        zi(T, t, z, A.grip(z, g, -.5, .3), (-.32, -.05 + .20 * s, .92, -.2, .4), 1, yaw=lerp(.0, .45, ease(seg(u, .15, .3))) * (1 - ease(seg(u, .75, .9))), pitch=.0, brows=.3, blink=lt - .8)
        CL.location = g + Vector((0, -.01, -.33))
        CL.rotation_euler = (.15 * s, .1 * s, 0)
        f = seg(u, .45, 1.)
        yb = lerp(4.2, 1.0, f)
        bu(T, t, lt, b, .55, yb, .05, z=h(.5, yb) + .08 * abs(math.sin(2 * ph)), look=(-.2 * f, .1), wide=1.3, brow=1, tilt=.12 * math.sin(2 * ph), arms=(2.5 + .3 * s, 2.5 - .3 * s), blink=9)
        TI.rotation_euler = (-1.9, .3 * s, 0)
        G.data.energy = 60 * (.6 + .4 * math.sin(6 * lt))
        cam((lerp(.40, -.10, ease(u)), lerp(-1.55, -1.85, u), lerp(1.15, 1.25, u) + z0), (.05, .9, lerp(1.15, 1.18, u) + z0), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wave(S, T):
    """The field is empty. The lid lifts by a hand; two long feelers and a tiny crown come out, look left, look right, wave after them; and shut the door quite politely."""
    h, st = night(47)
    z0 = h(0, .6)
    LD = U.Lid((0, .6, z0))
    KG = U.King(1.5, .075, crown=True)
    G = K.light("POINT", (0, .62, z0 + .0), 0, (.62, 1, .38), .22)
    warm((-.9, -1.0, z0 + 1.2), (0, .5, z0 + .3), 26)
    z, b = U.ziad(), U.burghi()

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .06, .24)) * (1 - ease(seg(u, .80, .90)))
        LD.set(.46 * k, 0)
        G.data.energy = 30 * k
        up = ease(seg(u, .16, .36)) * (1 - ease(seg(u, .72, .84)))
        sw = .10 * math.sin(3.2 * lt)
        KG.lay(lambda s: ((.02 + sw * max(0, 1 - s / .5)), .42 - .22 * max(0, 1 - s / .35) * up, z0 - .55 + (.98 * up) - (.95 * s if s > .12 else .95 * .12 - .10 * (.12 - s))), t, 3 * lt)
        KG.H.rotation_euler.z += .5 * math.sin(2.4 * lt)
        for i, (o, x) in enumerate(((z, .9), (b, 1.7))):
            o.location = (x + 1.2 * u, 9 + 7 * u, h(x, 9))
            o.rotation_euler = (0, 0, PI - .2)
        zi(T, t, z, None, None, 1, yaw=0, blink=9)
        cam((lerp(-.75, .10, ease(u)), lerp(-1.25, -1.0, u), lerp(.70, .62, u) + z0), (lerp(.05, .0, u), .6, lerp(.42, .36, u) + z0), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim
