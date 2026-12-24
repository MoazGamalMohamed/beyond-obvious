"""FILM 29, scene 3: Inspector Burghi and the suspects under the lamp: a friend, a spy, a spaceship, and the trail of the sacks.

Lines: 0 B I am Inspector Burghi. Where were you the night of the theft? | 1 Z with you, Burghi! | 2 B that is what every thief says | 3 Z they were very afraid: this amount is enough for six bombs! | 4 B a spy took it! I saw it in a film | 5 Z no; they suspected a mistake inside the factory and found none | 6 B then a spaceship that landed to fill its tank! | 7 Z they did say it once, at a conference; and they laughed | 8 B I am not laughing. What is the ship's number? | 9 Z they followed the sacks, step by step... to Africa"""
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
try:
    from f2902_scale import clerk, factory
except ImportError:
    pass
SOURCES = [(3, 3, "Scientific American"), (5, 5, "George Cowan, 1976"), (7, 7, "George Cowan, 1976"), (9, 9, "George Cowan, 1976")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_lamp)), dict(t0=w(1) - .3, f=live(s_me)), dict(t0=w(2) - .3, f=live(s_every)), dict(t0=w(3) - .3, f=live(s_afraid)), dict(t0=w(4) - .3, f=live(s_spy)), dict(t0=w(5) - .3, f=live(s_mistake)),
            dict(t0=w(6) - .3, f=live(s_ship)), dict(t0=w(7) - .3, f=live(s_laugh)), dict(t0=w(8) - .3, f=live(s_number)), dict(t0=w(9) - .3, f=live(s_trail)), dict(t0=g(9, .55), f=live(s_africa))]


def dark(k=1., lamp=(0, 1.35, 2.15)):
    """The interrogation room: bottle green boards, one lamp on a wire. Returns the lamp's empty (swing it round y)."""
    P.air("nite27", .55 * k, (0, 2, 1.2))
    K.light("AREA", (-1.7, -1.4, 1.9), 42 * k, (1, .74, .40), .8, (0, 1.7, 1.2)).visible_glossy = False
    K.light("AREA", (2.2, -.6, 1.5), 34 * k, (.46, 1, .72), .8, (0, 1.7, 1.2)).visible_glossy = False
    O.parquet(-4, 5, 8)
    for i in range(34):
        K.prim("cube", "brd", mat("o_bd%d" % (i % 3), ((.022, .095, .062), (.028, .115, .075), (.018, .080, .052))[i % 3], .55, coat=.3), None, loc=(-5 + .30 * i, 3.3 + .008 * (i % 2), 2.1), scale=(.147, .03, 2.2), size=2, bevel=.008)
    L_ = K.empty("lmp", (lamp[0], lamp[1], 4.2))
    d = lamp[2] - 4.2
    K.tube("lmp", [(0, 0, 0), (0, 0, d + .18)], .008, G.INK(), L_)
    V.lathe("lmp", [(.03, .20), (.06, .18), (.10, .10), (.26, .0), (.27, .0), (.25, .0), (.09, .08), (.03, .17)], mat("o_shd2", (.03, .22, .14), .25, coat=1.), L_, n=70).location = (0, 0, d)
    K.prim("uv_sphere", "lmp", K.pbr("o_blb", (1, .82, .5), .3, emit=(1, .78, .40), es=9), L_, loc=(0, 0, d + .03), radius=.055, segments=30, ring_count=20)
    l = K.light("SPOT", (0, 0, d + .02), 520 * k, (1, .78, .44), .08)
    l.parent, l.data.spot_size, l.data.spot_blend = L_, 2.0, .5
    return L_


def desk(y=1.35, w=.95):
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(0, y, .76), scale=(w, .34, .035), size=2, bevel=.012)
    for x in (-w + .12, w - .12):
        K.prim("cube", "dsk", O.WOOD(0), None, loc=(x, y, .37), scale=(.05, .30, .37), size=2)


def s_lamp(S, T):
    """A lamp swings, a chair creaks. I am Inspector Burghi. He comes out of the dark into the light, hat first, puts both claws on the desk."""
    L_ = dark()
    desk()
    b = U.burghi()

    def anim(t, lt, u):
        L_.rotation_euler.y = .16 * math.exp(-.35 * lt) * math.sin(2.6 * lt)
        k = ease(seg(u, .12, .38))
        bu(T, t, lt, b, .0, lerp(3.0, 1.95, k), .0, look=(.0, .05), brow=-.3, wide=.0, tilt=lerp(.0, .06, k), arms=(1.35, 1.35), blink=lt - 1.9)
        cam((lerp(.55, -.12, ease(u)), lerp(-1.05, -.35, ease(u)), lerp(1.05, 1.28, u)), (.0, 1.9, 1.20), 23, roll=lerp(.08, -.03, u))
        return {}
    return anim


def s_me(S, T):
    """I was with you, Burghi! Ziad on the suspect's chair, one hand on his chest, the lamp swings over his head."""
    L_ = dark(1., (0, 1.5, 2.25))
    z = P.ziad((.0, 1.85, 0), 0)

    def anim(t, lt, u):
        L_.rotation_euler.y = .13 * math.sin(2.6 * lt)
        k = ease(seg(u, .1, .35))
        zi(T, t, z, (lerp(.32, .10, k), lerp(-.20, -.27, k), lerp(.95, 1.28, k), -1.2 * k, .2), (-.34, -.34, lerp(.95, 1.16, k), -.5, .3), 1, yaw=.05, pitch=.03, brows=.9, blink=lt - .7)
        cam((lerp(-.40, .10, u), lerp(-.35, -.05, u), 1.36), (.0, 1.8, 1.36), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_every(S, T):
    """That is what every thief says. Burghi walks round the lamp with the magnifier over Ziad's shoulder; the duck sits on the table and writes it all down."""
    L_ = dark(1., (0, 1.4, 2.2))
    desk()
    b = U.burghi()
    d = O.duck(1.15)
    d.location, d.rotation_euler = (.55, 1.32, .80), (0, 0, -PI / 2 - .5)
    pc = K.empty("pnc", (0, 0, 0))
    K.tube("pnc", [(0, 0, 0), (.05, .02, .24)], .010, G.SAFF(), pc)
    sh = K.prim("cube", "ppr", O.IVOR(), None, loc=(.38, 1.16, .80), rot=(0, 0, .2), scale=(.12, .09, .003), size=2)

    def anim(t, lt, u):
        L_.rotation_euler.y = .09 * math.sin(2.4 * lt)
        pc.location = (.38 + .05 * math.sin(15 * lt), 1.16 + .015 * math.sin(4 * lt), .805)
        bu(T, t, lt, b, lerp(-.85, -.25, ease(u)), 1.95, lerp(.5, .1, u), look=(.3, .0), brow=.8, wide=0, tilt=-.10, arms=(1.0, 1.6), blink=lt - .8)
        cam((lerp(.60, .05, u), lerp(-.55, -.35, u), lerp(1.30, 1.22, u)), (lerp(.0, .08, u), 1.7, 1.12), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_afraid(S, T):
    """They were very afraid: this amount is enough for six bombs! On a table six round black bombs with thick strings, like in an old cartoon; a snail with a match comes... Ziad pinches the string."""
    L_ = dark(1.15, (.2, 1.3, 2.35))
    desk(1.45, 1.3)
    BB = []
    for i in range(6):
        x = -1.0 + .40 * i
        K.prim("uv_sphere", "bmb", K.pbr("o_bmb", (.018, .020, .018), .22, coat=1.), None, loc=(x, 1.42, .95), radius=.155, segments=60, ring_count=40)
        K.prim("cylinder", "bmb", O.BRASS(), None, loc=(x + .05, 1.42, 1.105), rot=(0, .35, 0), radius=.035, depth=.05, vertices=30)
        K.tube("bmb", [(x + .06, 1.42, 1.12), (x + .10, 1.41, 1.19), (x + .06, 1.40, 1.25)], .009, G.SAFF(), None)
        BB.append(x)
    z = P.ziad((.35, 2.20, 0), -.12)
    fl = K.prim("ico_sphere", "flm", K.pbr("o_fz", (1, .6, .1), .4, emit=(1, .52, .08), es=7), None, radius=.03, subdivisions=3)
    fk = K.light("POINT", (0, 0, 0), 5, (1, .55, .15), .05)

    def anim(t, lt, u):
        L_.rotation_euler.y = .06 * math.sin(2.4 * lt)
        i = min(5, int(6 * seg(u, .15, .80)))
        x = BB[i] + .06
        on = u < .84
        fl.location = (x, 1.40, 1.26 + .01 * math.sin(31 * t))
        fl.scale = (1 if on else .001,) * 3
        fk.location, fk.data.energy = (x, 1.30, 1.34), (5 + 2 * math.sin(23 * t)) * on
        zi(T, t, z, (.42, -.50, lerp(1.10, 1.20, seg(u, .7, .84)), -.3, .5), (-.42, -.44, 1.10, -.3, .5), 1, yaw=lerp(-.5, .3, seg(u, .1, .8)), pitch=.18, brows=.9, blink=lt - 1.6)
        cam((lerp(-1.15, .55, ease(u)), lerp(-.45, -.25, u), lerp(1.25, 1.42, u)), (lerp(-.30, .22, u), 1.7, 1.18), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_spy(S, T):
    """A spy took it! I saw it in a film. A newspaper with two holes and two eyes behind it; it sinks: it is the duck in dark spectacles."""
    dark(1., (0, 1.2, 2.3))
    b = U.burghi()
    d = O.duck(2.0)
    n = K.empty("nws", (0, 0, 0))
    for s in (-1, 1):
        o = K.prim("cube", "nws", K.pbr("o_nws", (.70, .60, .40), .95), n, loc=(s * .20, .03, 0), rot=(0, 0, s * .18), scale=(.20, .003, .27), size=2)
        for i in range(8):
            K.prim("cube", "nws", G.INK(), n, loc=(s * .20, .024, .20 - .055 * i), rot=(0, 0, s * .18), scale=(.15 - .03 * (i % 3 == 2), .002, .008), size=2)
    for s in (-1, 1):
        K.prim("cylinder", "nws", G.INK(), n, loc=(s * .075, .012, .10), rot=(PI / 2, 0, 0), radius=.045, depth=.006, vertices=40)
        K.prim("uv_sphere", "nws", O.IVOR(), n, loc=(s * .075 + .01, .008, .10), scale=(.016, .006, .016), segments=20, ring_count=12)
    gl = K.empty("sgl", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cylinder", "sgl", K.pbr("o_sun", (.01, .012, .01), .05, coat=1.), gl, loc=(s * .075, 0, 0), rot=(PI / 2, 0, 0), radius=.062, depth=.02, vertices=50)
    K.tube("sgl", [(-.03, 0, .01), (.03, 0, .01)], .008, G.INK(), gl)

    def anim(t, lt, u):
        k = ease(seg(u, .50, .68))
        n.location, n.rotation_euler = (.58, 1.15, 1.20 - .62 * k), (lerp(0, -.5, k), .05 * math.sin(2 * lt), .1)
        d.location, d.rotation_euler = (.60, 1.45, .92 + .02 * abs(math.sin(5 * lt))), (0, 0, -PI / 2)
        gl.location = (.60, 1.45 - .30, 1.27 + .02 * abs(math.sin(5 * lt)))
        bu(T, t, lt, b, -.55, 1.65, .35, look=(.8, .0), brow=.4, wide=.3 + .7 * k, tilt=.05, arms=(1.0, lerp(1.9, 1.4, k)), blink=lt - .9)
        cam((lerp(-.65, .25, u), lerp(-.75, -.55, u), 1.30), (lerp(-.05, .08, u), 1.5, 1.18), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_mistake(S, T):
    """No. They suspected a mistake inside the factory, and found none. Clerks crawl under drums, look into taps, turn a boot upside down; all shake their heads at once."""
    factory(.9, desk=False)
    F = [clerk((x, y, 0), r, .92) for x, y, r in ((-1.35, 2.6, .3), (-.45, 3.0, 0), (.50, 2.7, -.2), (1.40, 3.0, -.4))]
    G_ = [U.glass_(f.R, .7) for f in F]

    def anim(t, lt, u):
        n = seg(u, .66, .72)
        for i, f in enumerate(F):
            s = 1 - n
            f.pose(t, look=(.8 * math.sin(2.2 * lt + 2 * i) * s, -.4 * s), wide=.3, yaw=.7 * math.sin(1.9 * lt + 1.7 * i) * s + .55 * math.sin(9 * lt) * n, nod=.35 * s, lean=.25 * s, brow=-.4, a=U.hd(1, 1.2 * s + .3), b=U.hd(-1, 1.3 * s + .3), blink=lt - .8 - .3 * i)
            G_[i].location = (.30 * math.sin(1.9 * lt + i), -.42, lerp(.35, .80 + .10 * math.sin(2 * lt + i), s))
        cam((lerp(1.5, -.3, ease(u)), lerp(-1.15, -.85, u), lerp(1.75, 1.35, u)), (lerp(.2, .0, u), 2.7, 1.05), 20, roll=lerp(.06, -.04, u))
        return {}
    return anim


def saucer(s=1.):
    """A small jade spaceship with a glass hood and a fuel hose. Returns (E, rim lamps' material)."""
    E = K.empty("sau", (0, 0, 0))
    E.scale = (s,) * 3
    V.lathe("sau", [(0, -.10), (.25, -.10), (.60, -.02), (.62, .02), (.40, .12), (.24, .17), (0, .17)], K.pbr("o_sau", (.10, .32, .20), .18, .7, coat=.8), E, n=90)
    V.lathe("sau", [(.23, .16), (.22, .28), (.13, .38), (0, .41)], K.pbr("o_sag", (.6, 1, .75), .04, coat=1., alpha=.25), E, n=70)
    m = K.pbr("o_sal", U.AMB, .4, emit=U.AMB, es=3.)
    for i in range(14):
        a = 2 * PI * i / 14
        K.prim("uv_sphere", "sau", m, E, loc=(.56 * math.cos(a), .56 * math.sin(a), .035), radius=.028, segments=20, ring_count=14)
    K.prim("cylinder", "sau", O.BRASS(), E, loc=(.36, -.36, .02), radius=.05, depth=.08, vertices=30)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        K.tube("sau", [(.30 * math.cos(a), .30 * math.sin(a), -.08), (.46 * math.cos(a), .46 * math.sin(a), -.36)], .018, O.BRASS(), E)
    return E, m


def s_ship(S, T):
    """Then it was a spaceship that landed to fill its tank! At a brass petrol pump under the stars a little jade ship drinks; a raisin-coloured drop runs down the hose; the bell of the pump rings."""
    P.air("nite27", 1., (0, 3, 1.2))
    O.stars(600, 6, 50.)
    K.prim("cube", "grd", K.pbr("o_grd", (.09, .13, .07), .95, bump=.8, bscale=3), None, loc=(0, 8, -.05), scale=(30, 14, .05), size=2)
    E, m = saucer(1.25)
    V.lathe("pmp", [(0, 0), (.24, 0), (.24, .10), (.17, .14), (.17, 1.05), (.22, 1.10), (.22, 1.55), (.17, 1.62), (0, 1.62)], mat("o_pmp", (.55, .19, .03), .2, coat=1.), None, n=60).location = (1.0, 2.5, 0)
    K.prim("uv_sphere", "pmp", K.pbr("o_glb", (1, .85, .55), .4, emit=(1, .76, .36), es=2.5), None, loc=(1.0, 2.5, 1.80), radius=.17, segments=40, ring_count=26)
    K.prim("cylinder", "pmp", O.IVOR(), None, loc=(1.0, 2.29, 1.34), rot=(PI / 2, 0, 0), radius=.14, depth=.03, vertices=60)
    nd = K.empty("ndl", (1.0, 2.265, 1.34))
    K.tube("ndl", [(0, 0, -.02), (0, 0, .11)], .008, P.RUST(), nd)
    hz = [(.80, 2.42, .90), (.62, 2.25, .45), (.35, 2.15, .30), (.12, 2.18, .52), (.02, 2.3, .72)]
    K.tube("hos", hz, .030, G.INK(), None)
    b = U.burghi()
    U.lamplight(.55, (0, 2.3, 1.1))
    ps = [Vector(p) for p in hz]
    dr = [K.prim("ico_sphere", "drp", K.pbr("o_drp", U.AMB, .4, emit=U.AMB, es=2.), None, radius=.046, subdivisions=3) for _ in range(3)]

    def anim(t, lt, u):
        E.location, E.rotation_euler = (-.42, 2.75, .62 + .02 * math.sin(2 * t)), (0, .03 * math.sin(1.4 * t), .5 * t)
        nd.rotation_euler.y = 2.2 * t
        for i, o in enumerate(dr):
            k = ((lt * .7 + i / 3) % 1) * 4
            j = min(3, int(k))
            o.location = ps[j].lerp(ps[j + 1], k - j)
        bu(T, t, lt, b, -1.15, 1.75, .55, look=(.9, .1), brow=.7, wide=.5, tilt=.04, arms=(1.0, 2.1), blink=lt - .8)
        cam((lerp(.85, -.15, ease(u)), lerp(-1.25, -.90, u), lerp(.75, 1.15, u)), (lerp(.05, -.05, u), 2.4, lerp(1.10, 1.02, u)), 20, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_laugh(S, T):
    """They did say it once, at a conference; and they laughed. Rows of scholars; one at the desk holds up a tiny saucer on a wire; the whole hall shakes with laughter."""
    O.theatre(1., foot=False)
    E, m = saucer(.30)
    sp = CO.folk("expert1", (.0, 2.3, 0), 0, 1.)
    K.prim("cube", "lct", O.WOOD(1), None, loc=(0, 1.85, .45), scale=(.42, .20, .45), size=2, bevel=.02)
    A_ = [CO.folk(k, (x, y, z_), PI, .86) for k, x, y, z_ in (("mason", -.95, .85, -.25), ("clerk1", -.30, .75, -.30), ("clerk2", .38, .80, -.28), ("lady", 1.02, .85, -.25))]
    K.tube("wir", [(0, 0, 0), (0, 0, 1.6)], .003, G.INK(), E)

    def anim(t, lt, u):
        k = seg(u, .42, .52)
        E.location, E.rotation_euler = (.55, 2.0, 1.48 + .04 * math.sin(3 * lt)), (0, .2 * math.sin(2 * lt), 2 * t)
        sp.pose(t, look=(.6, .2), wide=.4, yaw=-.35 * (1 - k), nod=.05 * math.sin(16 * lt) * k, talk=.6, b=U.hd(-1, 2.2), a=U.hd(1, .8), blink=lt - 1.2)
        for i, f in enumerate(A_):
            f.pose(t, look=(0, 0), nod=.12 * math.sin(17 * lt + i) * k, lean=-.10 * k, tilt=.10 * math.sin(8 * lt + 2 * i) * k, bob=.02 * abs(math.sin(16 * lt + i)) * k, a=U.hd(1, .3 + 1.0 * k), b=U.hd(-1, .3 + 1.0 * k))
        cam((lerp(-.9, .25, ease(u)), lerp(-1.15, -.75, u), lerp(1.70, 1.45, u)), (lerp(.1, .08, u), 2.0, 1.15), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_number(S, T):
    """I am not laughing. What is the ship's number? Burghi with notebook, eye to eye with the little saucer, that hovers before his nose; its small lamp winks."""
    dark(1.1, (.0, 1.2, 2.4))
    b = U.burghi()
    E, m = saucer(.42)
    nb = K.empty("ntb", (0, 0, 0))
    K.prim("cube", "ntb", O.IVOR(), nb, scale=(.11, .006, .15), size=2)
    K.prim("cube", "ntb", G.SAFF(), nb, loc=(0, .010, 0), scale=(.12, .006, .16), size=2)

    def anim(t, lt, u):
        U.ES(m, 3 + 3 * (math.sin(9 * t) > 0))
        E.location, E.rotation_euler = (.62, 1.25, 1.30 + .05 * math.sin(2.7 * lt)), (.15, .12 * math.sin(2 * lt), 1.5 * t)
        nb.location, nb.rotation_euler = (-.62, 1.10, 1.0), (-.4, .1, .4)
        bu(T, t, lt, b, -.18, 1.60, .32, look=(.9, .1 * math.sin(2.7 * lt)), brow=-.9, wide=.0, tilt=lerp(0, .10, u), arms=(1.45, 1.0), blink=lt - .9)
        cam((lerp(-.45, .15, u), lerp(-.60, -.30, u), 1.30), (.08, 1.5, 1.22), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_trail(S, T):
    """They followed the sacks, step by step. A trail of raisins on the floor boards, out of the factory gate, over a quay; Ziad and Burghi bent double with the magnifier, follow it."""
    factory(.85, desk=False)
    b = U.burghi()
    z = P.ziad((-.75, 2.2, 0), .9)
    m = U.glass_(None, .9)
    q = random.Random(8)
    rm = K.pbr("o_tr", (.42, .12, .015), .35, coat=.8, emit=U.AMB, es=.5)
    PT = [(-1.6 + .19 * i, 1.55 + .10 * math.sin(.8 * i), .02) for i in range(22)]
    for p in PT:
        K.prim("ico_sphere", "trl", rm, None, loc=p, scale=(.040, .030, .026), rot=(0, 0, q.uniform(0, 3)), subdivisions=3)
    for i, x in enumerate((-2.0, 1.75, 2.35)):
        K.prim("ico_sphere", "sck", K.pbr("o_sck", (.46, .33, .15), .95, bump=.6, bscale=40), None, loc=(x, 2.7, .24), scale=(.34, .28, .28), subdivisions=5)

    def anim(t, lt, u):
        x = lerp(-.75, .95, u)
        bu(T, t, lt, b, x, 1.95, .55, look=(.4, -.7), brow=.3, tilt=.28, arms=(1.0, 1.35), blink=lt - .9)
        m.location, m.rotation_euler = (x + .30, 1.50, .42), (-.8, .2, 0)
        z.location.x = x - .85
        zi(T, t, z, (.20, -.42, .95, -.3, .5), (-.24, -.36, .92, -.3, .5), 1, yaw=.1, pitch=.35, lean=.18, brows=.2, blink=lt - 1.1)
        cam((lerp(-.2, .75, u), lerp(-1.45, -1.05, u), lerp(.55, .95, u)), (lerp(-.55, .55, u), 1.8, .85), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_africa(S, T):
    """...to Africa. The raisins run on over a turning globe, from France down to the green coast in the west of Africa, there they stop: a small amber light."""
    P.air("nite27", .8, (0, 3, 1.3))
    O.stars(500, 3, 50.)
    g = G.earth((0, 3.2, 1.35))
    g.scale = (1.2,) * 3
    a_, b_ = np.array(G.unit(4.7, 44.4)), np.array(G.unit(13.2, -1.4))
    rm = K.pbr("o_tr", (.42, .12, .015), .35, coat=.8, emit=U.AMB, es=2.)
    R_ = []
    for i in range(26):
        f = i / 25
        p = a_ * (1 - f) + b_ * f
        p = p / np.linalg.norm(p) * (1.012 + .05 * math.sin(PI * f))
        R_.append(K.prim("ico_sphere", "trl", rm, g, loc=tuple(p), scale=(.020,) * 3, subdivisions=3))
    K.light("AREA", (-2.6, -.8, 3.2), 300, (1, .82, .52), 1.2, (0, 3.2, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        n = 26 * ease(seg(u, .05, .75))
        for i, o in enumerate(R_):
            s = 0. if i > n else (.020 if i < 25 else .040 + .010 * math.sin(8 * t))
            o.scale = (max(.0001, s),) * 3
        G.aim(g, lerp(3, 12, ease(u)), lerp(38, 4, ease(u)))
        cam((lerp(-.5, .15, u), lerp(-1.2, -.05, ease(u)), 1.40), (0, 3.2, 1.36), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim
