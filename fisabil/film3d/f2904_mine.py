"""FILM 29, scene 4: the mine of Oklo in the forest of Gabon; the deeper, the fewer raisins; and the thief left ashes.

Lines: 0 Z we have arrived in Gabon; this is the mine of Oklo | 1 B I see no thief; I see dust, and a truck | 2 Z the deeper we went in this rock, the fewer the raisins | 3 B how many are left here? | 4 Z only 440! | 5 B he ate a lot and ran off without a bill! | 6 Z but he forgot something behind him: ashes! | 7 B ashes? a thief who steals... and then cooks? | 8 Z and these ashes are only made inside a nuclear reactor!"""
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
SOURCES = [(0, 0, "Scientific American"), (4, 4, "George Cowan, 1976"), (6, 6, "George Cowan, 1976"), (8, 8, "George Cowan, 1976")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_forest)), dict(t0=w(1) - .3, f=live(s_dust)), dict(t0=w(2) - .3, f=live(s_deeper)), dict(t0=w(3) - .3, f=live(s_left)), dict(t0=w(4) - .3, f=live(s_440)), dict(t0=w(5) - .3, f=live(s_bill)),
            dict(t0=w(6) - .3, f=live(s_ashes)), dict(t0=w(7) - .3, f=live(s_cooks)), dict(t0=w(8) - .3, f=live(s_only)), dict(t0=(w(8) + e(8)) / 2, f=live(s_zoom))]


RED = lambda: K.pbr("o_red", (.44, .165, .050), .95, bump=1., bscale=4, col2=(.32, .11, .035), cscale=1.5)


def mine(k=1., tgt=(0, 3, 1.), trees=46, truck=True):
    """An open pit of red earth in steps, on top a wall of deep green forest."""
    P.air("mud27", 1.05 * k, tgt)
    m = RED()
    n = 160
    for j in range(5):
        x = np.linspace(-26, 26, n)
        y0, z0 = 5.0 + 2.1 * j, 1.05 * j
        yy = y0 + .25 * np.sin(.7 * x + 2 * j) + .05 * x ** 2 * -.02 + .10 * np.sin(2.3 * x + j)
        V_ = np.concatenate([np.column_stack([x, yy, 0 * x + z0 - .04]), np.column_stack([x, yy + .35 + .08 * np.sin(5 * x), 0 * x + z0 + 1.05]), np.column_stack([x, yy + 2.8, 0 * x + z0 + 1.07])])
        K.mesh("stp", V_, U.grid(n, 3), m, None)
    a, b_ = np.meshgrid(np.linspace(-26, 26, 150), np.linspace(-6, 6.2, 60))
    K.mesh("grd", np.stack([a, b_, .05 * np.sin(1.3 * a + b_) * np.sin(1.1 * b_) - .03], -1).reshape(-1, 3), U.grid(150, 60), m, None)
    q = random.Random(3)
    lf = [K.pbr("o_lf%d" % i, c, .7, bump=1.2, bscale=7, sss=.1, col2=tuple(.55 * v for v in c), cscale=5) for i, c in enumerate(((.045, .20, .060), (.030, .15, .075), (.10, .25, .045), (.022, .12, .055)))]
    for i in range(trees):
        x, y = q.uniform(-20, 20), q.uniform(16.2, 21)
        h = q.uniform(2.2, 5.2)
        K.tube("tre", [(x, y, 5.2), (x + q.uniform(-.2, .2), y, 5.2 + h)], .13, O.WOOD(2), None, [1.3, .8])
        for c in range(4):
            K.prim("ico_sphere", "tre", lf[(i + c) % 4], None, loc=(x + q.uniform(-.8, .8), y + q.uniform(-.4, .4), 5.2 + h + q.uniform(-.5, .6)), scale=(q.uniform(.7, 1.3), .8, q.uniform(.5, .8)), subdivisions=3)
    K.light("AREA", (-3, -2.5, 4), 260 * k, (1, .82, .50), 1.4, tgt).visible_glossy = False


def lorry(s=1.):
    """A round ochre truck with a load of red earth. Faces -x. Returns (E, wheels)."""
    E = K.empty("lor", (0, 0, 0))
    E.scale = (s,) * 3
    oc = mat("o_oc", (.60, .33, .035), .25, coat=.9)
    K.prim("cube", "lor", oc, E, loc=(-1.15, 0, .95), scale=(.42, .55, .48), size=2, bevel=.14)
    K.prim("cube", "lor", K.pbr("o_wsc", (.06, .16, .12), .05, coat=1.), E, loc=(-1.50, 0, 1.12), scale=(.09, .46, .20), size=2, bevel=.05)
    K.prim("cube", "lor", G.INK(), E, loc=(.1, 0, .45), scale=(1.5, .42, .08), size=2)
    for s_ in (-1, 1):
        K.prim("cube", "lor", oc, E, loc=(.45, s_ * .58, .95), rot=(s_ * -.16, 0, 0), scale=(1.05, .04, .36), size=2, bevel=.02)
        K.prim("uv_sphere", "lor", K.pbr("o_hl", (1, .85, .5), .3, emit=(1, .8, .4), es=3), E, loc=(-1.57, s_ * .36, .72), radius=.085, segments=30, ring_count=20)
    K.prim("cube", "lor", oc, E, loc=(-.58, 0, 1.0), scale=(.04, .60, .42), size=2, bevel=.02)
    K.prim("ico_sphere", "lor", RED(), E, loc=(.48, 0, 1.12), scale=(.95, .52, .34), subdivisions=5)
    WH = []
    for x in (-1.1, .25, 1.0):
        for s_ in (-1, 1):
            w = K.empty("whl", (x, s_ * .52, .34), E)
            K.prim("cylinder", "lor", K.pbr("o_tyr", (.02, .022, .02), .85), w, rot=(PI / 2, 0, 0), radius=.34, depth=.24, vertices=60, bevel=.05)
            K.prim("cylinder", "lor", O.BRASS(), w, loc=(0, s_ * .12, 0), rot=(PI / 2, 0, 0), radius=.15, depth=.03, vertices=30)
            for j in range(5):
                a = 2 * PI * j / 5
                K.prim("uv_sphere", "lor", G.INK(), w, loc=(.09 * math.cos(a), s_ * .14, .09 * math.sin(a)), radius=.018, segments=12, ring_count=8)
            WH.append(w)
    return E, WH


def s_forest(S, T):
    """A forest at noon; a truck; a cloud of dust. We are in Gabon; this is the mine of Oklo. The camera falls from the tree tops over red steps down to the two on a barrow... on a rock."""
    mine()
    E, WH = lorry(.9)
    D_ = W.Dots(260, (.56, .30, .12), .12, "dst")
    q = np.random.default_rng(3).random((260, 4))
    z = P.ziad((-.35, 1.9, 0), .1)

    def anim(t, lt, u):
        x = 7.5 - 2.2 * lt
        E.location, E.rotation_euler = (x, 4.3, .02 * abs(math.sin(9 * t))), (0, .012 * math.sin(11 * t), 0)
        for w in WH:
            w.rotation_euler.y = 6.5 * lt
        a = (q[:, 0] + .5 * t) % 1
        D_.set(np.column_stack([x + 1.4 + 2.6 * a, 4.3 + (q[:, 1] - .5) * 1.4, .1 + .9 * a * q[:, 2]]), .055 * np.sin(PI * a) * (.4 + q[:, 3]))
        zi(T, t, z, (.50, -.10, lerp(1.0, 1.42, ease(seg(u, .5, .7))), -.9, .2), (-.30, -.14, .92, -.1, .6), 1, yaw=.15 * math.sin(lt), brows=.5, blink=lt - 2.2)
        cam((lerp(2.6, .0, ease(u)), lerp(-3.4, -.75, ease(u)), lerp(6.4, 1.50, ease(u))), (lerp(.6, .05, u), lerp(9, 3.0, ease(u)), lerp(4.6, 1.50, ease(u))), 22, roll=lerp(.07, -.03, u))
        return {}
    return anim


def s_dust(S, T):
    """I see no thief. I see dust, and a truck. The inspector is red with dust from hat to wheel; blinks: two clean eyes; the truck goes by behind, dust again."""
    mine(1., trees=20)
    E, WH = lorry(.9)
    b = U.burghi()
    D_ = W.Dots(420, (.56, .30, .12), .12, "dst")
    q = np.random.default_rng(5).random((420, 4))

    def anim(t, lt, u):
        x = lerp(3.6, -4.2, u)
        E.location = (x, 3.7, .02 * abs(math.sin(9 * t)))
        for w in WH:
            w.rotation_euler.y = 6.5 * lt
        a = (q[:, 0] + .45 * t) % 1
        D_.set(np.column_stack([x + 1.2 + 3.4 * a, 3.4 - 2.3 * a * q[:, 1], .1 + 1.7 * a * q[:, 2]]), .05 * np.sin(PI * a) * (.4 + q[:, 3]))
        c = math.sin(PI * seg(u, .55, .75))
        bu(T, t, lt, b, .05, 1.55, lerp(-.3, .1, u), look=(lerp(.7, -.7, seg(u, .15, .8)), .0), brow=-.3, wide=.2, tilt=.22 * c * math.sin(20 * lt), arms=(1.0 + c, 1.0), blink=lt - 1.0)
        cam((lerp(-.55, .25, u), lerp(-.80, -.60, u), lerp(1.05, 1.22, u)), (.05, 1.6, 1.15), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def cutrock(k=1.):
    E7.rock(3.0, .8 * k, (0, 2.6, 1.3))
    E7.lights(.75 * k)


def s_deeper(S, T):
    """The deeper we went in this rock, the fewer the raisins. A cage of brass goes down through the layers; in each layer amber raisins: many, some, few... Ziad inside with a lamp."""
    P.air("nite27", .9, (0, 3, 1.3))
    q = random.Random(9)
    ms = [K.pbr("c_ly%d" % i, c, .92, bump=1.1, bscale=5, col2=tuple(.65 * v for v in c), cscale=1.4) for i, c in enumerate(((.44, .165, .05), (.36, .23, .10), (.25, .10, .04), (.13, .16, .10), (.19, .13, .08)))]
    rm = K.pbr("o_tr", (.42, .12, .015), .35, coat=.8, emit=U.AMB, es=1.6)
    zz, i, n = 3.4, 0, 140
    while zz > -11:
        h = q.uniform(.6, 1.0)
        x = np.linspace(-6, 6, n)
        hi, lo = zz + .10 * np.sin(1.1 * x + i), zz - h + .10 * np.sin(1.1 * x + i + 1) - .1
        d = q.uniform(0, .16)
        K.mesh("lay", np.concatenate([np.column_stack([x, 3.1 - d + .04 * np.sin(3 * x + 2 * i), lo]), np.column_stack([x, 3.1 - d + .04 * np.sin(3.3 * x + i), hi]), np.column_stack([x, 0 * x + 3.5, hi])]), U.grid(n, 3), ms[i % 5], None)
        for j in range(max(1, int(26 - 2.1 * i))):
            K.prim("ico_sphere", "trl", rm, None, loc=(q.uniform(-2.6, 2.6), 2.93 - d, zz - h * q.uniform(.2, .8)), scale=(.055, .04, .036), rot=(0, 0, q.uniform(0, 3)), subdivisions=3)
        zz -= h
        i += 1
    C_ = K.empty("cge", (0, 0, 0))
    V.lathe("cge", [(.55, 0), (.60, .0), (.60, .06), (.55, .06), (0, .05), (0, 0), (.55, 0)], O.BRASS(), C_, n=60)
    for z_ in (.55, 1.0):
        K.prim("torus", "cge", O.BRASS(), C_, loc=(0, 0, z_), major_radius=.58, minor_radius=.014, major_segments=70)
    for j in range(12):
        a = 2 * PI * j / 12
        K.tube("cge", [(.58 * math.cos(a), .58 * math.sin(a), .05), (.58 * math.cos(a), .58 * math.sin(a), 1.0)], .010, O.BRASS(), C_)
    for j in range(4):
        a = 2 * PI * j / 4 + PI / 4
        K.tube("cge", [(.58 * math.cos(a), .58 * math.sin(a), 1.0), (.50 * math.cos(a), .50 * math.sin(a), 2.0), (0, 0, 2.5), (0, 0, 9)], .012, O.BRASS(), C_)
    z = P.ziad((0, 2.0, 0), .1)
    l = K.light("POINT", (0, 0, 0), 40, (1, .78, .42), .2)
    l2 = K.light("AREA", (0, 0, 0), 120, (1, .84, .56), 1.2, (0, 2, 0))
    l2.visible_glossy = False

    def anim(t, lt, u):
        zz_ = lerp(1.1, -8.6, u)
        C_.location, C_.rotation_euler = (0, 2.0, zz_), (0, .02 * math.sin(3 * t), .1 * t)
        l.location, l2.location = (.45, 1.4, zz_ + 1.6), (-1.5, -.9, zz_ + 2.4)
        z.location.z = zz_ + .06
        zi(T, t, z, (.42, -.24, 1.02, -.3, .4), (-.40, -.30, 1.30, -.7, .3), 1, yaw=lerp(-.35, .25, u), pitch=.05, brows=.4, blink=lt - 1.4)
        cam((lerp(-1.0, .35, u), lerp(-1.6, -1.2, u), zz_ + lerp(2.1, 1.35, u)), (0, 2.2, zz_ + 1.25), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_left(S, T):
    """How many are left here? The inspector's lens goes over black rock; behind it one single amber point, very lonely."""
    cutrock(.8)
    b = U.burghi()
    m = U.glass_(None, 1.15)
    r, rm = U.raisin(None, .42, (.52, 2.16, 1.28), 3)
    U.ES(rm, .9)

    def anim(t, lt, u):
        x = lerp(1.5, .52, ease(seg(u, .0, .5)))
        m.location, m.rotation_euler = (x, 1.95, 1.28 + .12 * math.sin(5 * u)), (0, -.4, 0)
        r.rotation_euler = (0, .2 * math.sin(5 * lt), .3 * math.sin(2 * lt))
        bu(T, t, lt, b, -.35, 1.85, .75, look=(.8, .05), brow=.2, wide=.3, tilt=.05, arms=(1.0, 1.75), blink=lt - .8)
        cam((lerp(-.35, .30, u), lerp(-.35, .15, ease(u)), 1.30), (.15, 2.0, 1.25), 23, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_440(S, T):
    """Only 440! Ziad holds a drill core, long and heavy; the brass counter on the lamp post rattles all the way down."""
    cutrock(.9)
    z = P.ziad((-.42, 1.75, 0), .15)
    co = K.empty("cor", (0, 0, 0))
    ms = [K.pbr("o_cr%d" % i, c, .8, bump=.8, bscale=9) for i, c in enumerate(((.36, .23, .10), (.25, .10, .04), (.05, .045, .035), (.13, .16, .10)))]
    x = -.62
    for i, h in enumerate((.30, .18, .34, .12, .30)):
        K.prim("cylinder", "cor", ms[i % 4], co, loc=(x + h / 2, 0, 0), rot=(0, PI / 2, 0), radius=.065, depth=h - .004, vertices=50)
        x += h
    A_ = [U.sign(p, .86, .38, None, (.68, 2.0, 1.62), O.BRASS()) for p in ("s29_720.png", "s29_717.png", "s29_440.png")]

    def anim(t, lt, u):
        j = 0 if u < .22 else (1 if u < .38 else 2)
        for i, a in enumerate(A_):
            a.scale = (1 if i == j else .001,) * 3
            a.rotation_euler.y = .06 * math.exp(-9 * max(0, u - .38)) * math.sin(60 * u) * (j == 2)
        co.location, co.rotation_euler = (-.36, 1.36, 1.02 + .02 * math.sin(3 * lt)), (0, -.10 + .03 * math.sin(2 * lt), .10)
        zi(T, t, z, (.26, -.42, 1.05, -.9, .3), (-.34, -.42, 1.0, -.9, .3), 1, yaw=lerp(.0, .30, seg(u, .3, .5)), brows=.8, blink=lt - .6)
        cam((lerp(-.25, .20, u), lerp(-.65, -.20, ease(u)), 1.42), (.10, 1.8, 1.36), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_bill(S, T):
    """He ate a lot, and ran off without a bill! A laid table in the red mine: a tablecloth, crumbs, one plate with a single raisin, the chair on its back; the inspector lifts an empty dish cover."""
    mine(1., trees=26)
    P.table(.35, 1.70, .63, .70)
    pl = U.plate(None, (.35, 1.55, .665), 1.15)
    q = random.Random(6)
    for i in range(34):
        a, r = q.uniform(0, 6.28), .55 * math.sqrt(q.random())
        K.prim("ico_sphere", "crb", U.SPONGE(), None, loc=(.35 + r * math.cos(a), 1.68 + r * math.sin(a), .675), radius=q.uniform(.008, .018), subdivisions=2)
    r, rm = U.raisin(None, .30, (.35, 1.55, .73), 5)
    dc = K.empty("dcv", (0, 0, 0))
    V.lathe("dcv", [(.30, 0), (.30, .01), (.28, .10), (.20, .20), (.08, .26), (.03, .27), (.03, .30), (.05, .33), (0, .35)], O.BRASS(), dc, n=80)
    ch = P.K.empty("chr", (1.55, 2.0, .20))
    for a, b_, c, d, e_, f in ((0, 0, 0, .22, .22, .025), (0, .22, .32, .22, .025, .30)):
        K.prim("cube", "chr", O.WOOD(1), ch, loc=(a, b_, c), scale=(d, e_, f), size=2, bevel=.01)
    for x in (-.19, .19):
        for y in (-.19, .19):
            K.tube("chr", [(x, y, 0), (x, y, -.42)], .02, O.WOOD(1), ch)
    ch.rotation_euler = (1.5, .2, .8)
    b = U.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .12, .34))
        dc.location, dc.rotation_euler = (.35 - .30 * k, 1.52, .68 + .55 * k), (0, -.5 * k, 0)
        r.rotation_euler.z = .4 * math.sin(3 * lt)
        bu(T, t, lt, b, -.62, 1.50, .55, look=(.8, lerp(-.3, .1, seg(u, .4, .6))), brow=lerp(.4, -.9, seg(u, .3, .45)), wide=.8 * (u > .34), tilt=.05 * math.sin(7 * lt), arms=(1.0 + .8 * (u > .5), 1.4 + .4 * k), blink=lt - .7)
        cam((lerp(.75, -.20, ease(u)), lerp(-1.15, -.85, u), lerp(1.45, 1.25, u)), (lerp(.10, -.05, u), 1.6, 1.0), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_ashes(S, T):
    """But he forgot something behind him: ashes! A brush sweeps the rock face; grey gold flakes fall and shine in Ziad's palm-light."""
    cutrock(.75)
    z = P.ziad((-.35, 1.75, 0), .55)
    q = np.random.default_rng(8).random((420, 4))
    A_ = W.Dots(420, (.75, .70, .52), .5, "ash")
    hp = K.prim("ico_sphere", "hep", K.pbr("o_ash", (.40, .37, .28), .95, bump=1.2, bscale=14, col2=(.20, .18, .13), cscale=7), None, loc=(.75, 2.0, .0), scale=(.62, .42, .32), subdivisions=5)
    l = K.light("POINT", (.70, 1.35, 1.0), 12, (1, .72, .36), .2)

    def anim(t, lt, u):
        a = (q[:, 0] + .28 * t) % 1
        A_.set(np.column_stack([.75 + .75 * (q[:, 1] - .5) + .10 * np.sin(4 * a + 9 * q[:, 2]), 2.05 - .35 * q[:, 2], 2.1 - 1.8 * a]), .011 * np.sin(PI * a) * (.4 + q[:, 3]))
        zi(T, t, z, (.42, -.36, 1.10 + .05 * math.sin(3 * lt), -.9, .15), (-.24, -.24, .98, -.3, .4), 1, yaw=.15, pitch=.10, brows=.7, blink=lt - 1.0)
        cam((lerp(-.55, .15, u), lerp(-.70, -.15, ease(u)), lerp(1.55, 1.35, u)), (lerp(.05, .20, u), 1.9, 1.18), 22, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_cooks(S, T):
    """Ashes? A thief who steals... and then cooks? The inspector tastes the air, a bite mark in his notebook; he draws: a man with a mask and a chef's hat."""
    cutrock(.9)
    b = U.burghi()
    bd = K.empty("brd", (.62, 1.75, 1.22))
    K.prim("cube", "brd", O.WOOD(1), bd, loc=(0, .03, 0), scale=(.42, .015, .50), size=2, bevel=.01)
    K.prim("cube", "brd", O.IVOR(), bd, loc=(0, .008, 0), scale=(.38, .008, .46), size=2)
    LN = []
    def ln(p, r=.010):
        LN.append((K.tube("drw", [(x, -.004, z_) for x, z_ in p], r, G.INK(), bd), len(LN)))
    c = lambda cx, cz, rx, rz, a0=0, a1=2 * PI, n=30: [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cz + rz * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    ln(c(0, -.08, .17, .19))
    ln([(-.16, .02), (.16, .02)]), ln([(-.17, -.08), (.17, -.08)]), ln(c(-.07, -.03, .035, .03)), ln(c(.07, -.03, .035, .03)), ln([(-.07, -.19), (0, -.21), (.07, -.18)])
    ln([(-.15, .10), (-.16, .20)] + c(0, .24, .22, .13, PI, 0)[0:] + [(.16, .20), (.15, .10)]), ln([(-.15, .13), (.15, .13)])

    def anim(t, lt, u):
        for o, i in LN:
            o.scale = (1,) * 3 if u > .10 + .07 * i else (.0001,) * 3
        bd.rotation_euler = (-.08, 0, -.12)
        bu(T, t, lt, b, -.42, 1.55, .45, look=(.8, .05), brow=lerp(.3, .9, u), wide=.3, tilt=.07, arms=(1.0, 1.75 + .2 * math.sin(14 * lt) * (u < .7)), blink=lt - 1.0)
        cam((lerp(-.55, .15, u), lerp(-.75, -.45, u), 1.30), (.10, 1.6, 1.20), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_only(S, T):
    """And these ashes are only made inside... Ziad whispers, near, amber from below."""
    cutrock(.45)
    z = P.ziad((.05, 1.55, 0), 0)
    l = K.light("POINT", (.35, .95, .95), 14, (1, .48, .10), .2)

    def anim(t, lt, u):
        l.data.energy = lerp(6, 26, u) * (.9 + .1 * math.sin(9 * t))
        zi(T, t, z, (.30, -.44, 1.12, -.9, .1), (-.26, -.40, 1.08, -.9, .1), 1, yaw=lerp(.10, -.06, u), pitch=.04, brows=.6, blink=lt - .8)
        cam((lerp(.30, .0, u), lerp(-.30, .0, u), 1.42), (.04, 1.5, 1.42), 24, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_zoom(S, T):
    """...a nuclear reactor! The camera flies through the rock wall: behind it a dark lens of ore wakes up, amber, and steam shoots out."""
    cutrock(.6)
    R_ = U.Ore((0, 2.72, 1.35), 1.75, .55, 1, 120)

    def anim(t, lt, u):
        p = ease(seg(u, .18, .50))
        R_.set(t, p, .5 * (1 - p), p)
        cam((lerp(-1.4, .25, ease(u)), lerp(-1.6, -.35, ease(u)), lerp(1.0, 1.45, u)), (lerp(-.3, .05, u), 2.6, 1.42), 21, roll=lerp(.10, -.06, u))
        return {}
    return anim
