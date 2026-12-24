"""FILM 28, scene 5: a mummy in newspapers, a letter with a drawing, no answer.

Lines: 0 Z one way was left: a sheet, newspapers, and a medicine that keeps a body | 1 B a mummy! we made a fish mummy! | 2 Z Marjorie wrote a letter to a professor who knows fish, and drew her for him | 3 B let me see... I draw better | 4 Z this is a duck, Burghi | 5 B all my drawings are ducks | 6 Z days went by, no answer; the professor was travelling | 7 B the mummy walks! no... those are flies! | 8 Z so they kept only her skin, and threw away all that was inside"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "PBS NOVA"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_fly)), dict(t0=w(0) - .3, f=live(s_wrap)), dict(t0=g(0, .60), f=live(s_drops)), dict(t0=w(1) - .3, f=live(s_mummy)), dict(t0=w(2) - .3, f=live(s_letter)), dict(t0=g(2, .62), f=live(s_draw)),
            dict(t0=w(3) - .3, f=live(s_better)), dict(t0=w(4) - .3, f=live(s_duck)), dict(t0=w(5) - .3, f=live(s_all)), dict(t0=w(6) - .3, f=live(s_days)), dict(t0=g(6, .50), f=live(s_box)), dict(t0=e(6) + .1, f=live(s_band)),
            dict(t0=w(7) - .3, f=live(s_walks)), dict(t0=w(8) - .3, f=live(s_skin)), dict(t0=g(8, .55), f=live(s_bin))]


NEWS = lambda i=0: K.pbr("c_nws%d" % i, ((.68, .56, .35), (.60, .48, .28), (.76, .66, .46))[i % 3], .9, bump=.3, bscale=30, col2=(.40, .32, .19), cscale=22)


def room(k=1., win=1.45, look="sout27", tgt=(0, 1.4, 1.), shelves=True):
    """The back room of the small museum: honey plaster, a green rail, shelves with shells, bones, jars; a window with the hot sun."""
    P.kitchen(k, win=win, look=look, tgt=tgt) if False else None
    P.air(look, .55 * k, tgt)
    O.parquet(-4, 3, 9)
    w = mat("c_wl.60", (.60, .42, .17), .85, bump=.3, bscale=12)
    y = 2.6
    for a, b, p, q_ in ((-7, win - .6, 0, 4.6), (win + .6, 7, 0, 4.6), (win - .6, win + .6, 0, 1.05), (win - .6, win + .6, 2.35, 4.6)):
        K.prim("cube", "rwl", w, None, loc=((a + b) / 2, y + .06, (p + q_) / 2), scale=((b - a) / 2, .06, (q_ - p) / 2), size=2)
    K.prim("cube", "rwl", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(0, y - .02, .42), scale=(7, .03, .42), size=2)
    K.prim("cube", "rwl", O.WOOD(1), None, loc=(0, y - .04, .87), scale=(7, .05, .03), size=2, bevel=.01)
    for s in (-1, 0, 1):
        K.prim("cube", "rwf", O.WOOD(1), None, loc=(win + s * .6, y - .02, 1.7), scale=(.045 if s else .02, .09, .70), size=2, bevel=.01)
    for z in (1.05, 1.7, 2.35):
        K.prim("cube", "rwf", O.WOOD(1), None, loc=(win, y - .03, z), scale=(.68, .11 if z != 1.7 else .06, .04 if z != 1.7 else .02), size=2, bevel=.01)
    if shelves:
        q = random.Random(3)
        for j, z in enumerate((1.45, 2.0)):
            K.prim("cube", "shf", O.WOOD(1), None, loc=(-1.75, y - .16, z), scale=(1.35, .15, .022), size=2, bevel=.008)
            for i in range(7):
                x = -2.95 + .40 * i
                k_ = (i + 2 * j) % 4
                if k_ == 0:
                    V.lathe("shj", [(0, 0), (.09, 0), (.095, .02), (.095, .24), (.06, .27), (.06, .30), (0, .30)], K.pbr("c_jr", (.28, .30, .06), .08, coat=1., sss=.2), None, n=40).location = (x, y - .16, z + .022)
                elif k_ == 1:
                    K.tube("shs", [(x + .11 * (1 - f / 26) * math.cos(f * .75), y - .16 + .03 * f / 26, z + .13 + .11 * (1 - f / 26) * math.sin(f * .75)) for f in range(24)], .040, mat("c_shl", (.80, .56, .28), .35, coat=.6), None, [1.2, .9, .6, .2])
                elif k_ == 2:
                    K.prim("ico_sphere", "shb", mat("c_bne", (.78, .68, .46), .6), None, loc=(x, y - .17, z + .10), scale=(.10, .07, .075), subdivisions=4)
                    for s in (-1, 1):
                        K.prim("uv_sphere", "shb", G.INK(), None, loc=(x + s * .035, y - .235, z + .105), radius=.020, segments=16, ring_count=10)
                else:
                    for s in range(3):
                        K.prim("cube", "shk", mat("c_bk%d" % s, ((.42, .09, .03), (.03, .20, .13), (.62, .42, .10))[s], .6), None, loc=(x - .05 + .05 * s, y - .16, z + .13), scale=(.021, .09, .11), size=2, bevel=.004)
    K.light("AREA", (win, y + .9, 2.5), 160 * k, (1, .72, .34), 1.2, (win - 1.3, .4, .7)).visible_camera = False
    K.light("AREA", (-2.2, -2.0, 3.4), 110 * k, (1, .82, .54), 1.5, tgt).visible_glossy = False
    K.light("AREA", (2.4, -1.5, 2.4), 40 * k, (.62, 1, .78), 1.4, tgt).visible_glossy = False


def bench(y=1.45, z=.62, w=1.35):
    K.prim("cube", "bnc", O.WOOD(1), None, loc=(0, y, z - .03), scale=(w, .40, .03), size=2, bevel=.012)
    for x in (-w + .12, w - .12):
        for d in (-.30, .30):
            K.prim("cube", "bnc", O.WOOD(1), None, loc=(x, y + d, z / 2 - .03), scale=(.04, .04, z / 2 - .03), size=2, bevel=.008)


def mummy(par=None, s=1., feet=False):
    """The fish, wrapped in strips of newspaper; only the golden eyes, the tail fan and the tips of the fins look out. Returns (E, act of the fish)."""
    E = K.empty("mum", (0, 0, 0), par)
    F, act = CO.cola(E, s)
    X_ = np.linspace(-.475, .43, 30)
    for i, x in enumerate(X_[:-1]):
        if -.425 < x < -.36:
            continue
        h, w, z0 = (float(np.interp(x, CO.XS, q)) for q in (CO.HS, CO.WS, CO.ZS))
        a = np.linspace(0, 2 * PI, 40)
        t_ = .35 * math.sin(i * 1.9)
        d = .040
        V_, n = [], 40
        for q in (0, 1):
            V_ += [(x + d * q + .035 * t_ * math.sin(b), (w + .009) * math.cos(b), z0 + (h + .009) * math.sin(b)) for b in a]
        K.mesh("mu", V_, [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], NEWS(i), F).modifiers.new("t", "SOLIDIFY").thickness = .005
    act(0, 0, 0)
    return E, F, act


def flies(n=40, seed=5):
    q = np.random.default_rng(seed).random((n, 4))
    D_ = W.Dots(n, (.035, .07, .025), 0., "fly%d" % seed)

    def f(t, c, r=(.9, .35, .35), k=1., sp=1.):
        a = 2 * PI * q[:, 0] + (2.5 + 3 * q[:, 1]) * t * sp
        D_.set(np.column_stack([c[0] + r[0] * (.4 + .6 * q[:, 1]) * np.cos(a), c[1] + r[1] * np.sin(a), c[2] + r[2] * (q[:, 2] - .3) + .06 * np.sin(8 * t + 9 * q[:, 3])]), (.009 + .006 * q[:, 3]) * (q[:, 0] < k))
    return f


def bigfly(s=1.):
    """One fly you can talk to. act(t)."""
    E = K.empty("bfl", (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("c_fly", (.030, .085, .040), .25, coat=.9)
    K.prim("uv_sphere", "bf", m, E, loc=(0, .06, 0), scale=(.055, .085, .055), segments=30, ring_count=20)
    K.prim("uv_sphere", "bf", m, E, loc=(0, -.05, .01), radius=.045, segments=30, ring_count=20)
    for s_ in (-1, 1):
        K.prim("uv_sphere", "bf", P.RUST(), E, loc=(s_ * .033, -.078, .025), scale=(.028, .022, .032), segments=24, ring_count=16)
        for j in range(3):
            K.tube("bf", [(s_ * .03, -.03 + .04 * j, -.03), (s_ * .09, -.04 + .05 * j, -.03), (s_ * .10, -.05 + .06 * j, -.09)], .005, G.INK(), E)
    WG = []
    for s_ in (-1, 1):
        w = K.empty("bfw", (s_ * .025, .02, .045), E)
        K.prim("uv_sphere", "bf", K.pbr("c_wng", (.80, .86, .60), .15, alpha=.45, coat=1.), w, loc=(s_ * .075, .05, 0), rot=(0, 0, s_ * -.5), scale=(.085, .038, .004), segments=24, ring_count=12)
        WG.append((w, s_))

    def act(t):
        for w, s_ in WG:
            w.rotation_euler.y = s_ * (.5 + .7 * math.sin(70 * t))
    return E, act


def s_fly(S, T):
    """A sheet tears: riiip; the paper rustles. A single fly lands on the bench, rubs its hands, looks at us; behind it five more land."""
    room()
    bench()
    F, act = CO.cola(None, 2.1)
    F.location, F.rotation_euler = (0, 1.55, .82), (-.35, 0, .05)
    FL = [bigfly(1.15 if i == 0 else .8) for i in range(6)]

    def anim(t, lt, u):
        act(.7, .05, .1, 0, (.4, .4))
        for i, (e, a) in enumerate(FL):
            k = ease(seg(u, .02 + (.45 + .07 * i) * (i > 0), .28 + (.45 + .07 * i) * (i > 0)))
            tx = (-.35, 1.10, .735) if i == 0 else (-.55 + .28 * i, 1.12 + .10 * (i % 2), .71)
            e.location = (lerp(tx[0] + 1.6 * (-1) ** i, tx[0], k), lerp(.4, tx[1], k), lerp(1.9, tx[2], k) + .10 * math.sin(20 * lt) * (1 - k))
            e.rotation_euler = (0, 0, .25 * math.sin(3 * lt + i) + (0 if i else -.1))
            a(t if k < 1 else 0)
        cam((lerp(-1.1, -.15, ease(u)), lerp(-.15, .05, u), lerp(1.15, .98, u)), (lerp(-.35, .0, u), 1.3, lerp(.78, .82, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_wrap(S, T):
    """One way was left: a sheet, and newspapers... Marjorie at the head, Ziad at the tail; the big cloth sinks over her in slow waves."""
    room()
    bench()
    F, act = CO.cola(None, 2.1)
    F.location, F.rotation_euler = (0, 1.42, .84), (-.35, 0, .0)
    M_ = CO.folk("lady", (-.75, 2.12, 0), 0)
    z = P.ziad((.72, 2.15, 0), 0)
    n = 70
    X_, Y_ = np.meshgrid(np.linspace(-1.05, 1.05, n), np.linspace(-.42, .42, n))
    CL = K.mesh("sht", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("c_lin", (.74, .64, .42), .9, bump=.5, bscale=60, sss=.1), None)

    def anim(t, lt, u):
        act(.7, .05, .1, 0, (.2, .5))
        k = ease(seg(u, .10, .85))
        hb = np.where(np.abs(X_) < 1.0, .30 * np.sqrt(np.clip(1 - (X_ / 1.02) ** 2, 0, 1)) * np.exp(-(Y_ / .26) ** 2), 0)
        Z_ = lerp(1.62, .66, k) + hb * seg(k, .55, 1) + .07 * np.sin(5 * X_ - 5 * t) * (1 - k) + .04 * np.sin(9 * Y_ + 4 * t) * (1 - k)
        Z_ = np.maximum(Z_, .645)
        A.put(CL, np.stack([X_, 1.42 + Y_, Z_], -1).reshape(-1, 3))
        h = lerp(1.32, .80, k)
        M_.pose(t, look=(.3, -.5), brow=.3, nod=.15, a=(.22, -.46, h), b=(-.24, -.46, h), blink=lt - 1.1)
        zi(T, t, z, (.26, -.50, h + .1, -.5, .5), (-.26, -.50, h + .1, -.5, .5), 1, yaw=-.12, pitch=.22, brows=.3, blink=lt - .8)
        cam((lerp(.95, -.25, ease(u)), lerp(-1.0, -.75, u), lerp(1.75, 1.45, u)), (0, 1.7, lerp(1.10, .98, u)), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_drops(S, T):
    """...and a medicine that keeps the body. From a brown bottle heavy drops fall on the paper; each makes a dark round spot; a line of print swims."""
    room(.7, None if False else 1.45)
    bench()
    E, F, act = mummy(None, 2.6)
    E.location, E.rotation_euler = (.55, 1.40, .90), (-.3, 0, .15)
    b = K.empty("btl", (0, 0, 0))
    V.lathe("bt", [(0, -.02), (.085, -.02), (.10, .0), (.10, .22), (.035, .30), (.035, .38), (.045, .39), (.045, .41), (0, .41)], K.pbr("c_btl", (.22, .085, .012), .06, coat=1., sss=.2), b, n=50)
    K.prim("cube", "bt", O.IVOR(), b, loc=(0, -.098, .11), scale=(.055, .008, .05), size=2, bevel=.003)
    DR = [K.prim("uv_sphere", "drp", K.pbr("c_med", (.80, .62, .16), .03, coat=1., alpha=.75), None, radius=.026, segments=26, ring_count=18) for _ in range(3)]

    def anim(t, lt, u):
        act(.5, 0, 0, 0, (.2, .6 * math.sin(2 * lt)), lt - 1.0)
        b.location, b.rotation_euler = (.42, 1.05, 1.62 + .01 * math.sin(4 * t)), (.25, -2.15, 0)
        for i, o in enumerate(DR):
            k = (lt * 1.15 + i / 3) % 1
            o.location = (.085, 1.13, lerp(1.40, 1.17, k * k))
            o.scale = (1 - .2 * k, 1 - .2 * k, 1 + .7 * k)
        cam((lerp(-.75, .05, u), lerp(-.15, .05, u), lerp(1.75, 1.45, u)), (lerp(.05, .12, u), 1.35, lerp(1.15, 1.22, u)), 24, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_mummy(S, T):
    """A mummy! We made a fish mummy! Ta-da: Burghi pulls away the lamp: the parcel stands on its tail against the wall, two golden eyes between the strips."""
    room()
    E, F, act = mummy(None, 1.75)
    b = CO.burghi()
    K.light("SPOT", (-.4, -1.0, 3.2), 330, (1, .80, .44), .15, (.42, 1.9, 1.0)).data.spot_size = .7

    def anim(t, lt, u):
        E.location, E.rotation_euler = (.45, 1.95, .98), (0, 1.38 + .02 * math.sin(2 * t), PI / 2 - .55)
        act(t, 0, .15, 0, (.6, -.2), lt - 1.5)
        bu(T, t, lt, b, -.55, 1.35, lerp(.45, .1, seg(u, .4, .6)), z=.06 * abs(math.sin(5 * lt)), look=(lerp(.7, .1, seg(u, .4, .6)), .2), wide=.7, brow=.9, tilt=-.1, arms=(1.9 + .1 * math.sin(6 * lt), 1.9 - .1 * math.sin(6 * lt)), blink=lt - 1.0)
        cam((lerp(-.85, .15, u), lerp(-1.45, -1.05, u), lerp(1.15, 1.30, u)), (lerp(-.10, .02, u), 1.65, 1.02), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def paper(par, w=.34, h=.44):
    n = 24
    V_ = [((i / n - .5) * w, .010 * math.sin(3 * i / n), (j / n - .5) * h) for j in range(n + 1) for i in range(n + 1)]
    K.mesh("ppr", V_, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], K.pbr("c_ppr2", (.86, .74, .50), .85), par).modifiers.new("t", "SOLIDIFY").thickness = .003


def sketch(E, s=1., y=-.014):
    """The outline of the fish as ink lines with an order: returns [(object, start 0..1)] so that it can be drawn."""
    u_ = [(-.50, -.02), (-.44, .07), (-.30, .125), (-.12, .145), (.05, .14), (.20, .115), (.34, .085), (.42, .07)]
    d_ = [(-.50, -.02), (-.46, -.06), (-.34, -.10), (-.16, -.13), (.04, -.13), (.20, -.10), (.34, -.075), (.42, -.06)]
    L_ = [u_, d_, [(-.12, .14), (-.13, .26), (-.05, .25), (-.02, .14)], [(.14, .13), (.18, .24), (.25, .22), (.24, .11)], [(-.20, -.12), (-.20, -.25), (-.10, -.26), (-.12, -.13)], [(.04, -.13), (.07, -.24), (.15, -.23), (.12, -.12)],
          [(.22, -.10), (.27, -.21), (.33, -.18), (.30, -.08)], [(.42, .07), (.55, .19), (.62, .10), (.58, .03)], [(.42, -.06), (.55, -.19), (.62, -.10), (.58, -.03)], [(.58, .03), (.68, .03), (.68, -.03), (.58, -.03)],
          [(-.25, .10), (-.21, .0), (-.25, -.10)], [(-.50, -.02), (-.43, -.035), (-.38, -.03)]]
    out = []
    for i, l in enumerate(L_):
        m = 14
        pts = [np.array(l[min(len(l) - 1, int(f * (len(l) - 1)))]) * (1 - (f * (len(l) - 1)) % 1) + np.array(l[min(len(l) - 1, int(f * (len(l) - 1)) + 1)]) * ((f * (len(l) - 1)) % 1) for f in np.linspace(0, 1, m)]
        for a in range(m - 1):
            out.append((K.tube("skt", [(pts[a][0] * s, y, pts[a][1] * s), (pts[a + 1][0] * s, y, pts[a + 1][1] * s)], .0045 * s * 1.3, G.INK(), E), (i + a / m) / len(L_)))
    out.append((K.prim("uv_sphere", "skt", G.INK(), E, loc=(-.40 * s, y, .03 * s), scale=(.014 * s, .004, .014 * s), segments=16, ring_count=10), .97))
    return out


def desk():
    room(1., 1.45)
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(0, 1.55, .66), scale=(1.1, .45, .04), size=2, bevel=.012)
    for x in (-.9, .9):
        K.prim("cube", "dsk", O.WOOD(1), None, loc=(x, 1.55, .32), scale=(.14, .38, .31), size=2, bevel=.012)
    V.lathe("ink", [(0, 0), (.055, 0), (.06, .02), (.05, .07), (.025, .08), (.025, .10), (0, .10)], K.pbr("c_btl", (.22, .085, .012), .06, coat=1., sss=.2), None, n=40).location = (.55, 1.42, .70)


def s_letter(S, T):
    """And Marjorie wrote a letter to a professor who knows the fishes. At the desk in evening sun, the pen dances; the parcel looks over her shoulder."""
    desk()
    M_ = CO.folk("lady", (-.05, 2.10, .10), 0)
    e = K.empty("ltr", (0, 1.50, .719))
    e.rotation_euler = (-PI / 2, 0, .06)
    paper(e)
    for i in range(7):
        K.prim("cube", "ln", G.INK(), e, loc=(-.02 * (i % 3), -.013, .16 - .045 * i), scale=(.13 - .02 * (i % 3), .001, .0035), size=2)
    p = K.empty("pen", (0, 0, 0))
    K.tube("pn", [(0, 0, 0), (.02, .03, .10), (.05, .07, .24)], .008, O.GOLD(), p, [.4, 1, .9])
    K.tube("pn", [(.05, .07, .24), (.09, .10, .36), (.17, .12, .46)], .022, O.IVOR(), p, [.3, 1.2, .1])
    E, F, act = mummy(None, 1.5)

    def anim(t, lt, u):
        x = -.12 + .24 * ((lt * .8) % 1)
        zz = 1.60 - .06 * (int(lt * .8) % 5)
        p.location = (x, zz - .05, .712 + .008 * abs(math.sin(18 * lt)))
        M_.pose(t, look=(-.1, -.8), brow=.2, nod=.30, tilt=.06 * math.sin(2 * lt), a=(x + .10, -.53, .66), b=(-.28, -.50, .64), blink=lt - 1.0)
        E.location, E.rotation_euler = (.62, 2.25, 1.22 + .01 * math.sin(2 * t)), (0, 1.0, PI / 2 + .55)
        act(t, 0, .1, 0, (.8, -.5), lt - 1.9)
        cam((lerp(-.95, .35, ease(u)), lerp(-.35, -.10, u), lerp(1.65, 1.40, u)), (lerp(.0, .10, u), 1.85, lerp(1.0, 1.06, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_draw(S, T):
    """And drew her for him. Close, from above: the line runs over the paper by itself, back, fins, fan, eye; the drawing blinks."""
    desk()
    e = K.empty("ltr", (0, 1.50, .719))
    e.rotation_euler = (-PI / 2, 0, .06)
    paper(e, .80, .52)
    SK = sketch(e, .56)
    p = K.empty("pen", (0, 0, 0))
    K.tube("pn", [(0, 0, 0), (.02, .03, .10), (.05, .07, .24)], .008, O.GOLD(), p, [.4, 1, .9])
    K.tube("pn", [(.05, .07, .24), (.09, .10, .36), (.17, .12, .46)], .022, O.IVOR(), p, [.3, 1.2, .1])
    bpy.context.view_layer.update()
    PT = []
    for o, f in SK:
        c = o.data.splines[0].bezier_points[0].co if o.type == "CURVE" else o.location
        PT.append((f, e.matrix_world @ Vector(c)))
    PT.sort(key=lambda q: q[0])

    def anim(t, lt, u):
        k = seg(u, .04, .86) * 1.0
        for o, f in SK:
            o.hide_render = f > k
        q = [a for a in PT if a[0] <= max(k, .001)] or PT[:1]
        p.location = q[-1][1] if u < .88 else q[-1][1] + Vector((.3, .1, .3)) * seg(u, .88, 1)
        cam((lerp(-.35, .20, u), lerp(.72, .85, u), lerp(1.32, 1.62, u)), (lerp(-.10, .02, u), 1.50, .70), 24, roll=lerp(-.14, .06, u))
        return {}
    return anim


def s_better(S, T):
    """Let me see the drawing... I draw better. Burghi pushes her pen away, tongue of the pen in the claw, elbows out; ink on his beak."""
    desk()
    b = CO.burghi()
    e = K.empty("ltr", (.05, 1.45, .719))
    e.rotation_euler = (-PI / 2, 0, -.10)
    paper(e, .60, .46)
    p = K.empty("pen", (0, 0, 0))
    K.tube("pn", [(0, 0, 0), (.02, .03, .10), (.05, .07, .24)], .008, O.GOLD(), p, [.4, 1, .9])
    K.tube("pn", [(.05, .07, .24), (.09, .10, .36), (.17, .12, .46)], .022, O.IVOR(), p, [.3, 1.2, .1])
    M_ = CO.folk("lady", (-.80, 2.15, 0), .35)
    for x, z_ in ((.03, -.05), (-.05, .02)):
        K.prim("uv_sphere", "spt", G.INK(), bpy.data.objects["b_head"], loc=(x * 4, -.335, z_ - .02), scale=(.022, .010, .022), segments=16, ring_count=10)

    def anim(t, lt, u):
        bu(T, t, lt, b, .08, 2.02, 0, z=.18, look=(.1, -.8), brow=.8, tilt=.12 * math.sin(3 * lt), arms=(1.1 + .2 * math.sin(9 * lt), 1.1), blink=lt - 1.4)
        p.location = (.08 + .10 * math.cos(7 * lt), 1.42 + .07 * math.sin(7 * lt), .712)
        M_.pose(t, look=(.8, -.2), brow=-.6, yaw=.2, a=(.20, -.34, .62), b=(-.20, -.34, .62), blink=lt - .9)
        cam((lerp(.75, -.25, u), lerp(-.10, .05, u), lerp(1.55, 1.38, u)), (lerp(-.02, -.08, u), 1.9, 1.10), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def ducksketch(E, s=1., y=-.014):
    L_ = [[(-.30, -.02), (-.22, -.14), (0, -.17), (.22, -.12), (.32, .08), (.16, .02), (.04, .04)], [(.04, .04), (-.02, .10), (-.02, .20), (-.10, .27), (-.20, .24), (-.24, .15), (-.20, .06), (-.28, .02), (-.30, -.02)], [(-.23, .17), (-.36, .15), (-.35, .11), (-.23, .11)], [(-.02, -.05), (.10, -.09), (.18, -.02)]]
    for l in L_:
        K.tube("dsk_", [(a * s, y, b * s) for a, b in l], .0055 * s * 1.3, G.INK(), E)
    K.prim("uv_sphere", "dsk_", G.INK(), E, loc=(-.15 * s, y, .19 * s), scale=(.016 * s, .004, .016 * s), segments=16, ring_count=10)


def s_duck(S, T):
    """This is a duck, Burghi. Ziad holds the sheet up to the light: yes, a duck."""
    room()
    z = P.ziad((.05, 1.7, 0), 0)
    e = K.empty("ltr", (0, 0, 0))
    paper(e, .60, .46)
    ducksketch(e, .72)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .35))
        zi(T, t, z, (.36, -.46, lerp(1.0, 1.24, k), -.4, .5), (-.24, -.46, lerp(1.0, 1.24, k), -.4, .5), 1, yaw=lerp(0, -.2, k), pitch=.14, brows=lerp(.2, .8, k), blink=lt - .7)
        e.location, e.rotation_euler = (.12, 1.16, lerp(.98, 1.22, k)), (-.15, .05 * math.sin(3 * t), 0)
        cam((lerp(-.55, .25, u), lerp(-.95, -.65, u), lerp(1.45, 1.36, u)), (.08, 1.4, 1.34), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_all(S, T):
    """All my drawings are ducks. A wall full of framed ducks; Burghi in front of it like a painter at his own exhibition; the rubber duck nods."""
    P.air("mud27", .5, (0, 1.6, 1.2))
    O.parquet(-4, 3, 7)
    K.prim("cube", "wal", mat("c_wlg", (.030, .17, .115), .8, bump=.3, bscale=12), None, loc=(0, 2.72, 2.), scale=(7, .05, 2.), size=2)
    q = random.Random(4)
    for i in range(5):
        for j in range(3):
            if j == 0 and i in (1, 2):
                continue
            s = q.uniform(.40, .56)
            e = K.empty("frm", (-1.75 + .86 * i + q.uniform(-.05, .05), 2.62, .72 + .72 * j))
            e.rotation_euler.y = q.uniform(-.07, .07)
            K.prim("cube", "fr", O.GOLD(), e, loc=(0, .02, 0), scale=(s * .72, .03, s * .56), size=2, bevel=.012)
            K.prim("cube", "fr", K.pbr("c_ppr2", (.86, .74, .50), .85), e, loc=(0, -.002, 0), scale=(s * .62, .02, s * .47), size=2)
            ducksketch(e, s * 1.25, -.026)
    b = CO.burghi()
    d = O.duck(1.5)
    K.light("AREA", (-1.8, -1.4, 3.2), 110, (1, .80, .48), 1.2, (0, 2, 1.2))
    K.light("AREA", (2.2, -1.0, 2.0), 36, (.6, 1, .78), 1.2, (0, 2, 1.2))

    def anim(t, lt, u):
        bu(T, t, lt, b, -.45, 1.55, .15 * math.sin(1.5 * lt), look=(.1, .2), brow=.8, tilt=.10, arms=(1.9, .6), blink=lt - .9)
        d.location, d.rotation_euler = (.62, 1.5, .03 * abs(math.sin(5 * lt))), (0, .16 * math.sin(5 * lt), -PI / 2 - .5)
        cam((lerp(-1.1, .45, u), lerp(-1.35, -1.05, u), lerp(1.05, 1.35, u)), (lerp(-.15, .05, u), 2.0, lerp(1.10, 1.18, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def postbox(loc=(0, 0, 0), s=1.):
    E = K.empty("pbx", loc)
    E.scale = (s,) * 3
    m = mat("c_pbx", (.52, .10, .025), .3, coat=.9)
    V.lathe("pb", [(.30, 0), (.30, .08), (.26, .10), (.26, 1.10), (.31, 1.13), (.31, 1.18), (.22, 1.28), (0, 1.34)], m, E, n=70)
    K.prim("cube", "pb", G.INK(), E, loc=(0, -.256, .92), scale=(.13, .02, .018), size=2, bevel=.006)
    K.tube("pb", [(-.16, -.25, .97), (0, -.30, .98), (.16, -.25, .97)], .014, O.BRASS(), E)
    return E


def s_days(S, T):
    """And the days went by... and no answer. The parcel sits on the sill at the window; outside sun and moon run past like balls; the light in the room swings."""
    room(.35, .15)
    P.key(.18, (0, 1.6, 1.2))
    E, F, act = mummy(None, 1.5)
    z = P.ziad((-.95, 2.0, 0), .9)
    su = K.prim("uv_sphere", "sun", K.pbr("c_sun", (1, .66, .16), .3, emit=(1, .58, .10), es=3.), None, radius=.55, segments=50, ring_count=30)
    mo = K.prim("uv_sphere", "moo", K.pbr("c_moo", (.80, .84, .62), .6, emit=(.70, .84, .56), es=.7, bump=.6, bscale=5), None, radius=.42, segments=50, ring_count=30)
    lm = K.light("AREA", (0, 3.6, 3.), 100, (1, .72, .34), .8, (0, 1.2, .6))
    lm.visible_camera = False

    def anim(t, lt, u):
        a = 2.3 * lt
        su.location = (.15 + 3.4 * math.cos(a), 11, 1.35 + 2.4 * math.sin(a))
        mo.location = (.15 - 3.4 * math.cos(a), 11, 1.35 - 2.4 * math.sin(a))
        d = max(0, math.sin(a))
        lm.location.x, lm.data.energy = 1.6 * math.cos(a), 30 + 190 * d
        lm.data.color = (1, .72, .34) if d > 0 else (.6, 1, .78)
        E.location, E.rotation_euler = (.42, 2.10, 1.20), (0, 1.0, PI / 2 + .35)
        act(t, 0, .1, 0, (.3 * math.cos(a), .6), (lt - .8) % 1.6)
        zi(T, t, z, (.26, -.30, .95, -.4, .5), (-.28, -.12, .92, -.3, .6), 1, yaw=.4, pitch=-.1 + .15 * u, brows=-.4, blink=(lt - .5) % 1.3)
        cam((lerp(-.6, .35, u), lerp(-1.0, -.6, u), lerp(1.35, 1.55, u)), (lerp(-.12, .08, u), 2.1, 1.38), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_box(S, T):
    """The professor was travelling. In front of his door letters pile up over the mat, over the milk bottles; one more falls out of the slot and slides down the hill of paper; on it the drawing."""
    P.air("sout27", .8, (0, 2, 1))
    K.prim("cube", "stp", mat("c_qu1", (.50, .37, .20), .75, bump=.5, bscale=9), None, loc=(0, 1.4, -.05), scale=(4, 1.4, .05), size=2, bevel=.02)
    K.prim("cube", "wal", mat("c_wlw", (.56, .33, .13), .85, bump=.4, bscale=9), None, loc=(0, 2.75, 2.), scale=(6, .05, 2.), size=2)
    m = mat("c_dr1", (.030, .17, .125), .35, coat=.6, bump=.25, bscale=14)
    K.prim("cube", "dor", m, None, loc=(0, 2.62, 1.1), scale=(.55, .06, 1.1), size=2, bevel=.012)
    for x in (-.24, .24):
        for z0, hh in ((1.62, .38), (.55, .36)):
            K.prim("cube", "dor", m, None, loc=(x, 2.55, z0), scale=(.18, .02, hh), size=2, bevel=.012)
    for x in (-.62, .62):
        K.prim("cube", "dor", O.WOOD(1), None, loc=(x, 2.60, 1.15), scale=(.07, .10, 1.2), size=2, bevel=.012)
    K.prim("cube", "dor", O.BRASS(), None, loc=(0, 2.535, 1.08), scale=(.19, .02, .045), size=2, bevel=.01)
    K.prim("cube", "dor", G.INK(), None, loc=(0, 2.515, 1.08), scale=(.15, .01, .018), size=2)
    q = random.Random(7)
    pm = [K.pbr("c_en%d" % i, c, .85) for i, c in enumerate(((.86, .74, .50), (.70, .52, .26), (.80, .66, .38)))]
    sl = mat("c_pbx", (.52, .10, .025), .3, coat=.9)
    for i in range(230):
        a, f = q.uniform(PI, 2 * PI), q.random() ** .6
        x, y, z_ = 1.0 * f * math.cos(a), 2.45 + .85 * f * math.sin(a), .55 * max(0, 1 - f) ** 1.1 + .01 + .02 * q.random()
        e = K.empty("env", (x, y, z_))
        e.rotation_euler = (.55 * (1 - f) * -math.sin(a) + q.uniform(-.2, .2), .45 * math.cos(a) * (1 - f) + q.uniform(-.2, .2), q.uniform(0, 6))
        K.prim("cube", "ev", pm[i % 3], e, scale=(.13, .085, .004), size=2, bevel=.002)
        K.prim("cube", "ev", sl, e, loc=(.09, .05, .005), scale=(.018, .022, .001), size=2)
    e = K.empty("ltr", (0, 0, 0))
    ee = K.empty("ltr2", (0, 0, 0), e)
    ee.rotation_euler = (-PI / 2, 0, 0)
    paper(ee, .40, .27)
    sketch(ee, .27)
    P.key(.6, (0, 2.2, .8))
    K.light("AREA", (-2.2, -.6, 3.2), 120, (1, .80, .46), .8, (0, 2.3, .5))

    def anim(t, lt, u):
        a = ease(seg(u, .12, .34))
        k = seg(u, .34, .52)
        s = ease(seg(u, .52, .84))
        e.location = (lerp(0, .06, s), lerp(lerp(2.72, 2.40, a), 1.62, s) - .06 * k, lerp(lerp(1.08, .60, k * k), .14, s))
        e.rotation_euler = (lerp(0, .75, k) - .45 * s, .15 * math.sin(9 * lt) * k * (1 - s), .15 * s)
        cam((lerp(.95, .10, ease(u)), lerp(-.25, .30, u), lerp(1.45, 1.05, u)), (0, lerp(2.4, 2.0, u), lerp(.85, .35, ease(u))), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_band(S, T):
    """The flies have made a small orchestra: on the edge of the bench six flies in a row, one with a stick on a thimble in front, a tiny brass horn, a bass made of a match box."""
    room(.9)
    bench()
    E, F, act = mummy(None, 2.1)
    E.location, E.rotation_euler = (0, 1.62, .84), (-.35, 0, .0)
    FL = [bigfly(1.0) for _ in range(6)]
    XY = [(-.50, 1.20), (-.30, 1.24), (-.10, 1.26), (.12, 1.26), (.32, 1.24), (.0, 1.08)]
    V.lathe("thb", [(.05, 0), (.045, .06), (.03, .085), (0, .09)], O.BRASS(), None, n=40).location = (0, 1.08, .62)
    st = K.tube("stk", [(0, 0, 0), (0, -.02, .11)], .004, O.WOOD(1), K.empty("ste", (.07, 1.0, .78)))
    hr = K.empty("hrn", (-.30, 1.13, .70))
    K.tube("hr", [(0, 0, .02), (0, -.05, .0), (0, -.08, .02), (0, -.05, .05), (0, -.10, .055)], .009, O.BRASS(), hr, [.6, .8, 1, 1, 3.2])
    mb = K.empty("mbx", (.32, 1.14, .67))
    K.prim("cube", "mb", O.WOOD(1), mb, scale=(.045, .022, .055), size=2, bevel=.004)
    K.tube("mb", [(0, -.01, .05), (0, -.01, .16)], .008, O.WOOD(1), mb)
    for i in (-1, 0, 1):
        K.tube("mb", [(i * .010, -.026, -.04), (i * .005, -.022, .15)], .0015, O.BRASS(), mb)

    def anim(t, lt, u):
        act(t, 0, .1, 0, (.3, -.8), (lt - .6) % 1.5)
        for i, (e, a) in enumerate(FL):
            b = abs(math.sin(5 * lt + .4 * i))
            e.location = (XY[i][0], XY[i][1], (.70 if i < 5 else .80) + .012 * b)
            e.rotation_euler = (-.75, .18 * math.sin(5 * lt + .4 * i), 0 if i < 5 else PI)
            a(0)
        st.parent.rotation_euler = (.3, .8 * math.sin(10 * lt), 0)
        cam((lerp(-.55, .20, u), lerp(.32, .42, u), lerp(1.02, .88, u)), (lerp(-.12, .04, u), 1.3, .77), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_walks(S, T):
    """Ziad... the mummy walks! No... those are flies! The parcel rises a hand's width from the bench and glides away under a buzzing black cloud; Burghi hangs on the tail."""
    room()
    bench()
    E, F, act = mummy(None, 2.0)
    b = CO.burghi()
    f1, f2 = flies(150, 5), flies(110, 6)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .95))
        x = lerp(-.35, .35, k)
        E.location, E.rotation_euler = (x, 1.45, lerp(.84, 1.30, k) + .03 * math.sin(6 * t)), (-.2, .05 * math.sin(4 * t), .06 * math.sin(3 * t))
        act(t, 0, .8, 0, (.4, .3), lt - 1.2, brow=0)
        f1(t, (x, 1.45, E.location.z + .28), (1.0, .28, .22))
        f2(t, (x, 1.35, E.location.z - .25), (1.0, .30, .10))
        bu(T, t, lt, b, x + .95 - .2 * k, 1.05, .55, z=.26 * k + .03 * math.sin(7 * t), look=(-.7, .5), wide=1, brow=-.8, tilt=.2 * math.sin(5 * t) * k, arms=(1.0, 1.7), blink=lt - 1.0)
        cam((lerp(-.85, .15, u), lerp(-1.35, -1.15, u), lerp(1.0, 1.25, u)), (lerp(-.05, .28, u), 1.5, lerp(.98, 1.12, u)), 21, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_skin(S, T):
    """So they kept only her skin. She stands on a varnished board, stuffed, shining, one eye of glass a little bit wrong; Marjorie dusts her with a feather; she looks proud and very surprised."""
    room()
    K.prim("cube", "brd", O.WOOD(1), None, loc=(0, 1.55, .72), scale=(.85, .18, .03), size=2, bevel=.012)
    K.prim("cube", "brd", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(0, 1.55, .34), scale=(.70, .28, .34), size=2, bevel=.02)
    K.prim("cube", "brd", O.BRASS(), None, loc=(0, 1.36, .72), scale=(.20, .008, .018), size=2, bevel=.003)
    F, act = CO.cola(None, 1.75)
    for x in (-.35, .30):
        K.tube("brd", [(x, 1.55, .74), (x, 1.55, 1.02)], .015, O.BRASS(), None)
    M_ = CO.folk("lady", (-1.32, 1.95, 0), .40)
    fe = K.empty("fea", (0, 0, 0))
    for i in range(9):
        a = -.7 + 1.4 * i / 8
        K.tube("fe", [(0, 0, 0), (.09 * math.sin(a), 0, .10), (.17 * math.sin(a), .02 * (-1) ** i, .20)], .018, (O.IVOR(), G.SAFF())[i % 2], fe, [.4, 1.2, .3])
    K.tube("fe", [(0, 0, 0), (0, 0, -.16)], .010, O.WOOD(1), fe)

    def anim(t, lt, u):
        F.location, F.rotation_euler = (0, 1.55, 1.18), (0, 0, .10)
        act(.75, .25, .9, .12, (.35, .5))
        x = .56 + .12 * math.sin(6 * lt)
        fe.location, fe.rotation_euler = (-1.32 + x, 1.50, 1.50), (.2, 2.6 + .5 * math.sin(6 * lt), 0)
        M_.pose(t, look=(.6, -.1), brow=.4, yaw=.25, a=(x - .10, -.46, 1.10), b=(-.24, -.30, .62), blink=lt - .9)
        cam((lerp(-.95, .25, ease(u)), lerp(-.70, -.55, u), lerp(1.05, 1.35, u)), (lerp(-.30, -.12, u), 1.7, lerp(1.08, 1.15, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bin(S, T):
    """...and threw away all that was inside. A tin bin in the yard; plop, plop, the lid bangs shut; Ziad looks at the bin, then slowly at us."""
    P.air("sout27", .9, (0, 2, 1))
    K.prim("cube", "stp", mat("c_qu1", (.50, .37, .20), .75, bump=.5, bscale=9), None, loc=(0, 1.4, -.05), scale=(7, 4, .05), size=2)
    K.prim("cube", "wal", mat("c_wlw", (.56, .33, .13), .85, bump=.4, bscale=9), None, loc=(0, 3.0, 2.), scale=(7, .05, 2.), size=2)
    tn = K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8)
    V.lathe("bin", [(0, .02), (.28, .02), (.29, .05), (.33, .80), (.35, .82), (.33, .84)], tn, None, n=70).location = (.42, 1.6, 0)
    for z_ in (.25, .55):
        K.prim("torus", "bin", tn, None, loc=(.42, 1.6, z_), major_radius=.305 + .03 * z_, minor_radius=.012, major_segments=70)
    L_ = K.empty("lid", (0, 0, 0))
    V.lathe("ld", [(.36, 0), (.36, .03), (.20, .09), (0, .10)], tn, L_, n=70)
    K.tube("ld", [(-.08, 0, .09), (-.07, 0, .15), (.07, 0, .15), (.08, 0, .09)], .014, tn, L_)
    z = P.ziad((-.45, 1.75, 0), .25)
    PC = [K.prim("ico_sphere", "pcl", NEWS(i), None, radius=.10, subdivisions=3) for i in range(3)]
    P.key(.6, (0, 1.6, 1.))
    K.light("AREA", (-2.2, -1.2, 3.2), 110, (1, .80, .46), 1.0, (0, 1.6, .8))
    f1 = flies(30, 9)

    def anim(t, lt, u):
        for i, o in enumerate(PC):
            k = seg(u, .02 + .11 * i, .20 + .11 * i)
            o.location = (lerp(-.10, .42, k), lerp(1.45, 1.6, k), 1.25 + 1.2 * k - 2.0 * k * k)
            o.rotation_euler = (5 * k, 4 * k + i, 0)
            o.hide_render = not 0 < k < 1
        h = seg(u, .46, .54)
        L_.location = (lerp(.95, .42, ease(h)), 1.6, lerp(1.35, .845, h * h) + .03 * abs(math.sin(30 * (u - .54))) * math.exp(-30 * max(0, u - .54)) * (u > .54))
        L_.rotation_euler = (0, .7 * (1 - h), 0)
        q = ease(seg(u, .68, .80))
        zi(T, t, z, (.34, -.36, 1.10 - .16 * h, -.5, .5), (-.32, -.12, .92, -.2, .6), 1, yaw=lerp(.35, -.25, q), pitch=lerp(.25, .02, q), brows=lerp(.1, -.8, q), blink=lt - .6)
        f1(t, (.42, 1.55, 1.15), (.35, .25, .25))
        cam((lerp(.85, .05, u), lerp(-1.15, -.85, u), lerp(1.45, 1.35, u)), (.0, 1.7, lerp(.95, 1.08, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim
