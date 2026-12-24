"""FILM 28, scene 6: the professor opens the letter, his face goes white, his telegram comes too late.

Lines: 0 Z at last Professor Smith opened her letter | 1 B why did his face turn the colour of paper? | 2 Z because he knew this shape; he had seen it before, in the rocks! | 3 B like one who finds a dinosaur in the fish market! | 4 Z he sent a telegram: very important! keep the skeleton and the gills! | 5 B does he mean her gills... those that we threw away? | 6 Z yes, those | 7 B we search in the rubbish! | 8 Z the town used to throw its rubbish into the sea | 9 B that means... she went home"""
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
try:
    import f2802_fin as E2
    import f2803_taxi as E3
    import f2805_mummy as E5
except ImportError:
    pass
SOURCES = [(0, 0, "PBS NOVA"), (2, 2, "PBS NOVA"), (4, 4, "PBS NOVA"), (8, 8, "PBS NOVA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_open)), dict(t0=w(0) - .3, f=live(s_prof)), dict(t0=w(1) - .3, f=live(s_pale)), dict(t0=w(2) - .3, f=live(s_match)), dict(t0=w(3) - .3, f=live(s_market)), dict(t0=w(4) - .3, f=live(s_key)), dict(t0=g(4, .45), f=live(s_wires)),
            dict(t0=w(5) - .3, f=live(s_gulp)), dict(t0=w(6) - .3, f=live(s_yes)), dict(t0=w(7) - .3, f=live(s_dig)), dict(t0=w(8) - .3, f=live(s_sea)), dict(t0=w(9) - .3, f=live(s_home))]


def porch(k=1.):
    """A wooden veranda over a lagoon at evening, a wicker table, a palm."""
    P.air("dusk27", k, (0, 2, 1))
    sea = P.Sea(-1.3, y=(5, 170))
    for i in range(16):
        K.prim("cube", "pdk", O.WOOD(i % 2), None, loc=(0, -2.4 + .40 * i, -.04), scale=(5, .19, .04), size=2, bevel=.01)
    for x in (-2.4, -.8, .8, 2.4):
        K.prim("cube", "prl", O.IVOR(), None, loc=(x, 3.6, .48), scale=(.045, .045, .48), size=2, bevel=.012)
    for z in (.45, .95):
        K.prim("cube", "prl", O.IVOR(), None, loc=(0, 3.6, z), scale=(3.4, .035, .03), size=2, bevel=.01)
    K.prim("cylinder", "tbl", O.WOOD(1), None, loc=(.55, 1.45, .62), radius=.42, depth=.04, vertices=70, bevel=.012)
    K.tube("tbl", [(.55, 1.45, 0), (.55, 1.45, .6)], .04, O.WOOD(1), None)
    K.light("AREA", (-2.4, -1.4, 3.), 100 * k, (1, .74, .40), 1.2, (0, 1.6, 1.))
    K.light("AREA", (2.6, -.8, 2.), 36 * k, (.6, 1, .78), 1.2, (0, 1.6, 1.))
    return sea


def prof(loc=(0, 0, 0), rot=0.):
    """Professor Smith: grey blond hair that stands up, sand coloured jacket, a small moustache."""
    F = CO.folk("expert1", loc, rot)
    ha = K.pbr("fhexpert1", CO.KINDS["expert1"]["hair"], .6, bump=.6, bscale=36, coat=.15)
    for s in (-1, 1):
        K.tube("pms", [(0, -.245, .135), (s * .06, -.250, .130), (s * .115, -.225, .105)], .022, ha, F.H, [1, 1.1, .4])
    return F


def letter(par, s=1., sk=True):
    e = K.empty("ltr", (0, 0, 0), par)
    E5.paper(e, .40 * s, .30 * s)
    if sk:
        E5.sketch(e, .28 * s)
    return e


def s_open(S, T):
    """A brass knife runs along an envelope: krrr; a shaving of paper curls; out of the slit looks a corner with ink on it."""
    sea = porch()
    e = K.empty("env", (.45, 1.30, .655))
    e.rotation_euler = (0, 0, .15)
    K.prim("cube", "ev", K.pbr("c_en0", (.86, .74, .50), .85), e, scale=(.26, .16, .006), size=2, bevel=.003)
    K.tube("ev", [(-.25, .155, .008), (0, -.01, .012), (.25, .155, .008)], .002, G.INK(), e)
    K.prim("uv_sphere", "ev", mat("c_pbx", (.52, .10, .025), .3, coat=.9), e, loc=(0, -.01, .008), scale=(.034, .034, .008), segments=30, ring_count=16)
    k_ = K.empty("knf", (0, 0, 0))
    K.prim("cube", "kn", O.BRASS(), k_, loc=(.14, 0, 0), scale=(.15, .016, .003), size=2, bevel=.002)
    K.prim("cube", "kn", O.WOOD(1), k_, loc=(.34, 0, 0), scale=(.07, .018, .012), size=2, bevel=.008)
    lt_ = letter(e, .9)
    lt_.rotation_euler = (-PI / 2, 0, 0)
    P.cup((.80, 1.52, .64), .9)

    def anim(t, lt, u):
        sea.set(t, .3)
        k = seg(u, .12, .58)
        k_.location = (.45 + lerp(-.24, .22, k), 1.30 + .155 + .035 * (k - .5), .672)
        k_.rotation_euler = (0, -.12, .5)
        o = ease(seg(u, .64, .95))
        lt_.location = (0, lerp(.01, .24, o), .0 + .010 * o)
        cam((lerp(.05, .60, u), lerp(.55, .75, u), lerp(1.05, 1.25, u)), (.45, 1.36, .66), 24, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_prof(S, T):
    """At last Professor Smith opened her letter. In a wicker chair, bare feet on the rail, he unfolds the sheet with one hand, tea in the other."""
    sea = porch()
    F = prof((-.05, 1.75, 0), .12)
    l = letter(None, 1.1)
    c = P.cup((0, 0, 0), .9)
    K.prim("cube", "chr", O.WOOD(1), None, loc=(-.05, 2.12, .72), scale=(.40, .035, .50), size=2, bevel=.05)
    z = P.ziad((-1.05, 2.3, 0), .5)

    def anim(t, lt, u):
        sea.set(t, .3)
        k = ease(seg(u, .15, .5))
        F.pose(t, look=(-.1, -.4), brow=.2, nod=.12, a=(.32, -.36, .72), b=(-.16, -.50, lerp(.70, .92, k)), blink=lt - 1.1)
        l.location, l.rotation_euler = (-.18, 1.12, lerp(.80, 1.04, k)), (-.35, 0, .1)
        l.scale = (1, 1, lerp(.45, 1, k))
        c.location = (.30, 1.32, .76)
        zi(T, t, z, (.40, -.32, 1.10, -.6, .5), (-.30, -.10, .92, -.2, .6), 1, yaw=.25, brows=.4, blink=lt - .7)
        cam((lerp(.95, -.25, ease(u)), lerp(-.85, -.65, u), lerp(1.45, 1.30, u)), (lerp(-.20, -.15, u), 1.7, 1.08), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_pale(S, T):
    """Why did his face go the colour of paper? Close: his eyes grow, the colour runs out of the face from top to chin; the cup in his hand tips slowly; the tea runs out; Burghi holds a glass under it."""
    sea = porch(.9)
    F = prof((.10, 1.75, 0), 0)
    c = P.cup((0, 0, 0), 1.0, full=False)
    b = CO.burghi()
    sk = F.sk.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    q = np.random.default_rng(2).random((60, 3))
    TE = W.Dots(60, (.42, .15, .02), 0., "tea")

    def anim(t, lt, u):
        sea.set(t, .3)
        k = ease(seg(u, .10, .55))
        sk.default_value = (*(lerp(a, b_, k) for a, b_ in zip(CO.KINDS["expert1"]["skin"], (.86, .78, .60))), 1)
        F.pose(t, look=(0, -.1), wide=k, brow=.9 * k, a=(.40, -.44, .92), b=(-.20, -.48, .80), blink=9, talk=.5 * k)
        c.location, c.rotation_euler = (.50, 1.25, 1.00), (0, 1.5 * ease(seg(u, .35, .6)), 0)
        g_ = (u > .5)
        f = (q[:, 0] + 2.2 * t) % 1
        TE.set(np.column_stack([.62 + .02 * q[:, 1] + .03 * f, 1.25 + .02 * q[:, 2], .98 - .52 * f * f]), .013 * g_)
        bu(T, t, lt, b, .82, 1.15, -.55, z=-.30, look=(-.6, .8), wide=.4, brow=-.4, arms=(1.3, .8), blink=lt - .8)
        cam((lerp(-.75, .05, u), lerp(-.75, -.45, u), lerp(1.30, 1.38, u)), (lerp(.12, .30, u), 1.7, lerp(1.18, 1.10, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_match(S, T):
    """Because he knew this shape. He had seen it before... in the rocks! The sheet with the drawing glides over a slab with the stone fish: line on fin, line on fan: it fits; light runs along the outline."""
    P.air("nite27", .9, (0, 1.6, 1))
    sl = K.prim("cube", "slb", K.pbr("g_slb", (.075, .05, .026), .9, bump=1., bscale=7, col2=(.12, .08, .04), cscale=3), None, loc=(0, 1.87, 1.0), scale=(4, .10, 2.4), size=2, bevel=.05)
    import f2807_album as E7
    F, act = CO.cola(None, 1.9, stone=True)
    E7.pale(F)
    F.location = (-.05, 1.70, 1.0)
    F.scale = (1.9, 1.3, 1.9)
    act(0, 0, 0)
    e = K.empty("ltr", (0, 0, 0))
    m = K.pbr("c_ptr", (.95, .80, .48), .8, alpha=.10)
    K.prim("cube", "ptr", m, e, scale=(1.05, .002, .56), size=2)
    SK = E5.sketch(e, 1.9)
    gl = K.pbr("c_glo", (1, .62, .10), .4, emit=(1, .55, .06), es=0.)
    for o, f in SK:
        o.data.materials.clear()
        o.data.materials.append(gl)
    K.light("AREA", (-1.8, -.2, 2.6), 95, (1, .80, .46), .5, (0, 1.8, 1))
    K.light("AREA", (2.0, .4, .6), 16, (.5, 1, .75), .8, (0, 1.8, 1))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .52))
        e.location = (lerp(-1.9, -.03, k), 1.40, lerp(1.7, 1.0, k))
        e.rotation_euler = (0, lerp(.7, 0, k), 0)
        n = gl.node_tree.nodes["Principled BSDF"].inputs
        n["Emission Strength"].default_value = 1.7 * seg(u, .54, .60) * (.8 + .2 * math.sin(9 * lt))
        n["Base Color"].default_value = (*(lerp(a, b_, seg(u, .5, .6)) for a, b_ in zip((.03, .02, .012), (1, .62, .10))), 1)
        cam((lerp(.8, -.25, ease(u)), lerp(-1.4, -.95, u), lerp(1.45, 1.05, u)), (0, 1.8, 1.0), 23, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_market(S, T):
    """As if you find a dinosaur in the fish market! A stall with a striped awning, baskets of fish on ice, and in the middle, on the scale, a small three horned one that looks just as surprised; the fishmonger wraps it in paper."""
    E3.town(seed=12, y=(4.6, 5.0))
    K.prim("cube", "stl", O.WOOD(1), None, loc=(0, 1.9, .34), scale=(1.45, .46, .34), size=2, bevel=.02)
    ice = K.pbr("c_iceb", (.36, .70, .56), .06, coat=1., sss=.4, emit=(.10, .40, .28), es=.18, bump=.15, bscale=3)
    q = random.Random(3)
    for i in range(160):
        K.prim("cube", "icc", ice, None, loc=(q.uniform(-1.4, 1.4), q.uniform(1.5, 2.3), .69 + q.uniform(0, .05)), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), scale=(.035,) * 3, size=2, bevel=.006)
    import aqua as AQ
    for i in range(18):
        x = -1.30 + .15 * i
        if abs(x) < .50:
            continue
        F, mv = AQ.fish(None, *E2.FCOL[i % 5], 1.25, i)
        F.location, F.rotation_euler = (x, 1.75 + .22 * (i % 3), .80), (1.35, 0, PI / 2 + .2 * (i % 2))
    aw = K.empty("awn", (0, 1.75, 1.95))
    for i in range(12):
        K.prim("cube", "aw", O.IVOR() if i % 2 else P.RUST(), aw, loc=(-1.49 + .27 * i, 0, 0), rot=(.30, 0, 0), scale=(.134, .62, .014), size=2)
    for x in (-1.5, 1.5):
        K.tube("awp", [(x, 1.3, 0), (x, 1.3, 1.80)], .03, O.WOOD(1), None)
        K.tube("awp", [(x, 2.3, 0), (x, 2.3, 2.1)], .03, O.WOOD(1), None)
    import os
    d = np.load(os.path.join(os.path.dirname(os.path.abspath(K.__file__)), "assets", "trike.npz"))
    v = d["v"]
    E = K.empty("trk", (0, 1.72, .98))
    s = 1.0 / float((v[:, 0].max() - v[:, 0].min()) if (v[:, 0].max() - v[:, 0].min()) > (v[:, 1].max() - v[:, 1].min()) else (v[:, 1].max() - v[:, 1].min()))
    K.mesh("tr", (v - np.array([(v[:, 0].max() + v[:, 0].min()) / 2, (v[:, 1].max() + v[:, 1].min()) / 2, v[:, 2].min()])) * s, [tuple(x) for x in d["f"]], K.pbr("c_trk", (.14, .24, .08), .7, bump=.7, bscale=14, col2=(.36, .25, .08), cscale=4), E)
    V.lathe("scl", [(0, .86), (.45, .88), (.56, .96), (.57, .96), (.46, .86), (0, .84)], O.BRASS(), None, n=70).location = (0, 1.72, 0)
    K.tube("scl", [(0, 1.72, .66), (0, 1.72, .86)], .05, O.BRASS(), None)
    M_ = CO.folk("miner2", (.0, 2.60, .10), 0)
    b = CO.burghi()
    P.key(.5, (0, 1.8, 1.))

    def anim(t, lt, u):
        E.rotation_euler = (0, .04 * math.sin(6 * t), lerp(.3, 1.0, ease(u)) + .06 * math.sin(3 * t))
        E.scale = (1, 1, 1 + .02 * math.sin(8 * t))
        M_.pose(t, look=(0, -.5), brow=.3, nod=.1, a=(.40, -.30, .95 + .03 * math.sin(8 * lt)), b=(-.40, -.30, .95 - .03 * math.sin(8 * lt)), blink=lt - 1.0)
        bu(T, t, lt, b, -.95, .95, .55, look=(.7, .4), wide=1, brow=.7, tilt=-.1, arms=(1.0, 1.8 + .1 * math.sin(6 * lt)), blink=lt - 1.3)
        cam((lerp(.95, -.35, ease(u)), lerp(-1.6, -1.3, u), lerp(1.45, 1.25, u)), (lerp(.0, -.12, u), 1.8, 1.08), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_key(S, T):
    """So he sent a telegram: very important! The brass key of the telegraph hammers; small sparks; his sleeve; the paper tape runs into waves."""
    P.air("nite27", .8, (0, 1.4, .9))
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(0, 1.6, .62), scale=(1.8, .7, .05), size=2, bevel=.02)
    K.prim("cube", "tky", O.WOOD(0), None, loc=(0, 1.45, .69), scale=(.34, .15, .025), size=2, bevel=.012)
    lv = K.empty("lev", (.04, 1.45, .81))
    K.tube("tky", [(-.28, 0, .01), (0, 0, 0), (.26, 0, 0)], .018, O.BRASS(), lv)
    K.prim("cylinder", "tky", G.INK(), lv, loc=(-.27, 0, .035), radius=.055, depth=.022, vertices=50, bevel=.006)
    for x in (-.10, .04, .22):
        K.tube("tky", [(x, 1.45, .70), (x, 1.45, .79 if x == .04 else .755)], .020, O.BRASS(), None)
    F = prof((-.05, 2.35, 0), 0)
    sp = W.Dots(40, (1, .80, .30), 4., "spk")
    q = np.random.default_rng(3).random((40, 3))
    lm = K.light("POINT", (-.06, 1.34, .82), 0, (1, .75, .35), .03)
    n = 90
    tp = K.mesh("tap", np.zeros((2 * n, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("c_ppr2", (.86, .74, .50), .85), None)
    K.light("AREA", (-1.6, -.2, 2.4), 60, (1, .76, .42), .7, (0, 1.6, .8))
    K.light("AREA", (2., .2, 1.4), 18, (.5, 1, .75), .9, (0, 1.6, .8))

    def anim(t, lt, u):
        p = 1 if (int(lt * 11) * 7919) % 5 > 1 and (lt * 11) % 1 < .62 else 0
        lv.rotation_euler.y = -.085 * p
        a = (lt * 11) % 1
        an = 2 * PI * q[:, 0]
        sp.set(np.column_stack([-.06 + .16 * a * np.cos(an) * q[:, 1], 1.43 - .02 * q[:, 2], .775 + .16 * a * np.sin(an) * q[:, 1] - .05 * a * a]), .004 * (1 - a) * p)
        lm.data.energy = 2.2 * p
        F.pose(t, look=(-.1, -.6), wide=.7, brow=.6, nod=.18, a=(.30, -.55, .80), b=(-.22, -.72, .82 - .03 * p), blink=lt - 1.1)
        s = np.linspace(0, 1, n)
        x = .32 + .9 * s
        z_ = .68 + .16 * s * np.abs(np.sin(9 * s - 5 * lt)) + .02
        y = 1.42 + .10 * np.sin(5 * s - 3 * lt) * s
        A.put(tp, np.stack([np.repeat(x, 2), np.repeat(y, 2) + np.tile([-.022, .022], n), np.repeat(z_, 2)], -1))
        cam((lerp(-.9, .15, ease(u)), lerp(.0, .15, u), lerp(1.02, 1.28, u)), (lerp(-.10, .10, u), 1.6, lerp(.85, .92, u)), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_wires(S, T):
    """...keep the skeleton and the gills! Poles over the hills at night, three wires; bright beads of light race along them towards the town by the sea; we race with them."""
    P.air("dusk27", .7, (0, 12, 2))
    n = 130
    X_, Y_ = np.meshgrid(np.linspace(-24, 24, n), np.linspace(-6, 60, n))
    h = lambda x, y: .7 * np.sin(.23 * x + .5) * np.cos(.17 * y) + .35 * np.sin(.6 * x + .35 * y)
    K.mesh("hil", np.stack([X_, Y_, h(X_, Y_)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], mat("c_hil2", (.085, .11, .035), .9, bump=.7, bscale=7, col2=(.17, .13, .045), cscale=.6), None)
    PL = [(1.4 * math.sin(.5 * i), -3 + 4.2 * i) for i in range(14)]
    TP = []
    for x, y in PL:
        z0 = float(h(np.array(x), np.array(y)))
        K.tube("pol", [(x, y, z0 - .2), (x, y, z0 + 3.0)], .055, O.WOOD(0), None)
        K.tube("pol", [(x - .55, y, z0 + 2.75), (x + .55, y, z0 + 2.75)], .045, O.WOOD(0), None)
        TP.append((x, y, z0 + 2.86))
    P_ = []
    for k in (-.5, 0, .5):
        l = []
        for a, b in zip(TP, TP[1:]):
            for f in np.linspace(0, 1, 18, endpoint=False):
                l.append((lerp(a[0], b[0], f) + k, lerp(a[1], b[1], f), lerp(a[2], b[2], f) - 1.0 * f * (1 - f)))
        K.tube("wir", l[::3] + [l[-1]], .010, G.INK(), None)
        P_.append(np.array(l))
    N_ = len(P_[0])
    BD = W.Dots(180, (1, .70, .20), 6., "bed")

    def anim(t, lt, u):
        out, sz = [], []
        for w_ in range(3):
            for j in range(60):
                g_ = j // 5
                f = ((lt * .55 + g_ / 12 + .21 * w_) % 1) * (N_ - 6) - .55 * (j % 5)
                f = max(0, f)
                i = int(f)
                p = P_[w_][i] * (1 - f % 1) + P_[w_][min(N_ - 1, i + 1)] * (f % 1)
                out.append(p)
                sz.append(.050 * (1 - .16 * (j % 5)) * (.6 + .4 * ((g_ * 7) % 3 > 0)))
        BD.set(np.array(out), np.array(sz))
        y = lerp(-4.5, 9.5, u)
        x = 1.4 * math.sin(.5 * (y + 3) / 4.2)
        cam((x - 1.4, y, 3.4 + .3 * math.sin(2 * u)), (1.4 * math.sin(.5 * (y + 12) / 4.2) + .2, y + 9, 2.4), 19, roll=.10 * math.sin(3 * u))
        return {}
    return anim


def s_gulp(S, T):
    """Does he mean her gills... those that we threw away? Burghi reads the telegram, reads it again, looks slowly at the tin bin; the lid moves a little."""
    E5.room()
    b = CO.burghi()
    e = K.empty("ltr", (0, 0, 0))
    E5.paper(e, .34, .24)
    for i in range(3):
        K.prim("cube", "ln", G.INK(), e, loc=(-.02 * (i % 2), -.012, .05 - .05 * i), scale=(.12 - .02 * i, .001, .006), size=2)
    tn = K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8)
    V.lathe("bin", [(0, .02), (.28, .02), (.29, .05), (.33, .80), (.36, .82), (.36, .85), (.20, .92), (0, .93)], tn, None, n=70).location = (.78, 1.7, 0)

    def anim(t, lt, u):
        k = ease(seg(u, .48, .66))
        bu(T, t, lt, b, -.25, 1.45, lerp(-.05, .55, k), look=(lerp(-.1, .8, k), lerp(-.5, -.1, k)), wide=lerp(.3, 1, k), brow=-.9, arms=(1.0, 1.45), blink=lt - 1.2)
        e.location, e.rotation_euler = (-.12, .98, .98 + .01 * math.sin(18 * t) * k), (-.35, .03 * math.sin(30 * t) * k, 0)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.0, -.95, u), lerp(1.30, 1.20, u)), (lerp(-.18, .20, ease(u)), 1.5, .98), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_yes(S, T):
    """Yes. Those. Ziad, eyes closed, nods; a fish scale falls off his shoulder."""
    E5.room()
    z = P.ziad((.10, 1.6, 0), 0)
    s_ = K.prim("uv_sphere", "scl", K.pbr("c_scl", (.05, .22, .24), .1, coat=1.), None, scale=(.035, .010, .035), segments=24, ring_count=14)

    def anim(t, lt, u):
        n = .22 * math.sin(PI * seg(u, .15, .55))
        zi(T, t, z, None, None, 0, yaw=.0, pitch=.06 + n, brows=-.8, lids=lerp(.2, .9, seg(u, .05, .2)), blink=9)
        k = seg(u, .30, .9)
        s_.location, s_.rotation_euler = (.32 + .06 * math.sin(9 * k), 1.35, lerp(1.36, .5, k * k)), (5 * k, 0, 7 * k)
        cam((lerp(-.30, .10, u), lerp(-.55, -.25, u), 1.50), (.10, 1.5, 1.46), 25, roll=lerp(.04, -.03, u))
        return {}
    return anim


JUNK = 260


def junk(n=JUNK, c=(0, 2.6), r=1.9, h=1.35, seed=3):
    """A hill of rubbish: boxes, bottles, papers, boots, tins, a clock. Returns the empties."""
    q = random.Random(seed)
    K.prim("ico_sphere", "jkc", mat("c_jkc", (.15, .11, .055), .9, bump=1., bscale=6), None, loc=(c[0], c[1], 0), scale=(r * .92, r * .72, h * .88), subdivisions=5)
    L_ = []
    ms = [mat("c_jk%d" % i, k, .7) for i, k in enumerate(((.60, .40, .16), (.05, .22, .15), (.52, .14, .03), (.72, .60, .36), (.30, .20, .09)))]
    for i in range(n):
        a, f = q.uniform(0, 2 * PI), q.random() ** .5
        e = K.empty("jnk", (c[0] + r * f * math.cos(a), c[1] + r * .8 * f * math.sin(a), h * math.sqrt(max(0, 1 - f * f)) * .96 + .02))
        e.rotation_euler = [q.uniform(0, 6) for _ in range(3)]
        k = q.randrange(5)
        if k == 0:
            K.prim("cube", "jk", ms[q.randrange(5)], e, scale=(q.uniform(.06, .15), q.uniform(.05, .11), q.uniform(.04, .09)), size=2, bevel=.008)
        elif k == 1:
            V.lathe("jk", [(0, 0), (.045, 0), (.05, .02), (.05, .14), (.018, .19), (.018, .25), (0, .25)], K.pbr("c_btl", (.22, .085, .012), .06, coat=1., sss=.2) if i % 2 else K.pbr("c_btg", (.04, .24, .12), .06, coat=1.), e, n=24)
        elif k == 2:
            K.prim("cylinder", "jk", K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8), e, radius=.055, depth=.12, vertices=30, bevel=.006)
        elif k == 3:
            K.prim("ico_sphere", "jk", E5.NEWS(i), e, scale=(.10, .09, .07), subdivisions=2)
        else:
            K.tube("jk", [(0, .02, .17), (0, .02, .05), (0, -.05, .0), (0, -.15, .0)], .048, P.LEAT(), e, [1.1, 1, 1, .8])
        L_.append(e)
    return L_


def s_dig(S, T):
    """We search in the rubbish! Burghi dives head first into the hill of rubbish; only the wheel looks out and turns; tins, boots and bottles fly; he comes up with a lamp shade on his head."""
    P.air("sout27", 1., (0, 2.4, 1))
    K.prim("plane", "std", mat("c_str", (.40, .285, .15), .85, bump=.6, bscale=26, col2=(.31, .21, .10), cscale=2), None, size=120)
    J = junk()
    b = CO.burghi()
    P.key(.5, (0, 2, 1.))
    q = random.Random(2)
    FL = [(J[i], q.uniform(-1.6, 1.6), q.uniform(.7, 1.5), q.uniform(0, 1)) for i in range(26)]
    V.lathe("lsh", [(.16, .26), (.34, 0), (.335, 0), (.155, .26)], G.SAFF(), bpy.data.objects["b_head"], n=60).location = (0, .02, .17)
    ls = bpy.data.objects["b_head"].children[-1]

    def anim(t, lt, u):
        up = ease(seg(u, .66, .84))
        ls.hide_render = up <= 0
        k = ease(seg(u, .0, .16))
        bu(T, t, lt, b, .10, 1.55, .0, z=lerp(1.2, .75, k) if up <= 0 else lerp(.2, .62, up), look=(0, .3), wide=.5, brow=.7, arms=(1.8, 1.8), blink=lt - 2.)
        b.rotation_euler = ((PI * .93 * k + .12 * math.sin(16 * lt)), .15 * math.sin(11 * lt), 0) if up <= 0 else (0, .1 * math.sin(6 * lt), 0)
        if up <= 0:
            b.location.z = lerp(1.6, 1.75, k)
        for e, vx, vz, f in FL:
            a = (lt * .95 + f) % 1
            e.location = (.1 + vx * a, 1.6 - 1.1 * a * f, 1.0 + 2.3 * vz * a - 3.0 * a * a)
            e.rotation_euler = (7 * a + f, 5 * a, 6 * f)
        cam((lerp(-1.1, .55, ease(u)), lerp(-1.9, -1.5, u), lerp(.85, 1.25, u)), (.05, 1.9, lerp(1.10, 1.08, u)), 21, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_sea(S, T):
    """The town used to throw its rubbish into the sea. At the end of the quay a cart tips up: the whole hill slides down with a rumble into the green water."""
    f = E2.port(1., None)
    J = junk(150, (0, 0), 1.0, .8, 5)
    core = bpy.data.objects["jkc"]
    core.scale = (.001,) * 3
    H0 = [(o.location.copy(), o.rotation_euler.copy()) for o in J]
    C_ = K.empty("crt", (.2, 4.7, .62))
    K.prim("cube", "ct", O.WOOD(1), C_, loc=(-.75, 0, .02), scale=(.85, .62, .035), size=2, bevel=.012)
    for y in (-.62, .62):
        K.prim("cube", "ct", O.WOOD(1), C_, loc=(-.75, y, .20), scale=(.85, .025, .18), size=2, bevel=.01)
        K.prim("torus", "ct", O.WOOD(0), None, loc=(-.45, 4.7 + y * 1.12, .42), rot=(PI / 2, 0, 0), major_radius=.38, minor_radius=.04, major_segments=50)
        for a in range(4):
            K.tube("ct", [(-.45 - .37 * math.cos(a * PI / 4), 4.7 + y * 1.12, .42 - .37 * math.sin(a * PI / 4)), (-.45 + .37 * math.cos(a * PI / 4), 4.7 + y * 1.12, .42 + .37 * math.sin(a * PI / 4))], .018, O.WOOD(0), None)
    q = np.random.default_rng(3).random((200, 4))
    SP = W.Dots(200, (.60, .88, .70), .2, "spl")
    z = P.ziad((-1.55, 4.3, 0), .7)
    P.key(.5, (0, 4, .8))

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .08, .40))
        C_.rotation_euler.y = .72 * k
        for i, (o, (p, r)) in enumerate(zip(J, H0)):
            s = max(0, seg(u, .22, 1.0) * 1.9 - .55 * ((i * 37) % 100) / 100)
            x0, z0 = -.75 + .62 * p.x, .10 + .55 * p.z
            a = .72 * k
            X = .2 + x0 * math.cos(a) + z0 * math.sin(a)
            Z = .62 - x0 * math.sin(a) + z0 * math.cos(a)
            X += 2.6 * s
            Z -= 1.9 * s * s
            o.location = (X, 4.7 + .55 * p.y + .9 * s, Z)
            o.rotation_euler = (r[0] + 4 * s, r[1] + 3 * s, r[2])
        j = (q[:, 0] + 1.3 * lt) % 1
        SP.set(np.column_stack([1.6 + 1.4 * q[:, 1] + .3 * j, 6.0 + 1.2 * q[:, 2], -.95 + 1.6 * j - 1.9 * j * j]), .035 * q[:, 3] * (u > .42))
        zi(T, t, z, (.42, -.38, 1.16, -.6, .5), (-.30, -.10, .92, -.2, .6), 1, yaw=.3, brows=-.3, blink=lt - .8)
        cam((lerp(-2.6, 1.2, ease(u)), lerp(.3, 1.2, u), lerp(1.0, 1.9, u)), (lerp(-.4, .9, ease(u)), 4.9, lerp(.7, .1, u)), 20, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_home(S, T):
    """That means... she went home. Deep green water; a tin, a boot and a comb of gills sink slowly down; from the dark, one pair after the other, golden eyes watch."""
    D.deep(.55, "green", 240)
    J = junk(16, (0, 0), 1.0, .5, 8)
    bpy.data.objects["jkc"].scale = (.001,) * 3
    gm = K.pbr("c_gil", (.50, .13, .05), .35, coat=.6, sss=.3)
    g_ = K.empty("gil", (0, 0, 0))
    K.tube("gl", [(-.20, 0, .10), (-.05, 0, .20), (.14, 0, .14), (.20, 0, -.05)], .022, O.IVOR(), g_, [.6, 1, 1, .5])
    for i in range(15):
        f = i / 14
        a = lerp(2.5, -.2, f)
        K.tube("gl", [(.20 * math.cos(a), 0, .02 + .18 * math.sin(a)), (.30 * math.cos(a) + .01, .01, .02 + .29 * math.sin(a)), (.37 * math.cos(a), .02, .34 * math.sin(a))], .010, gm, g_, [1.2, 1, .4])
    L_ = []
    for i, (x, y, zz, s) in enumerate(((-1.7, 5.2, .75, 2.2), (1.5, 5.8, 1.5, 2.2), (.1, 7.0, .45, 2.4))):
        F, act = CO.cola(None, s)
        F.location, F.rotation_euler = (x, y, zz), (0, 0, (.9, 2.2, 1.6)[i])
        L_.append((F, act, x))
    q = random.Random(4)
    H0 = [(q.uniform(-1.6, 1.6), q.uniform(2.2, 3.8), q.uniform(-.2, 2.4), q.uniform(0, 6)) for _ in J]
    K.light("AREA", (0, 2.4, 5.0), 150, (.60, 1, .74), 1.4, (0, 3, 1.))
    K.light("AREA", (-1.4, 1.4, 2.2), 26, (1, .76, .40), .7, (0, 3, 1.))

    def anim(t, lt, u):
        for o, (x, y, z_, p) in zip(J, H0):
            o.location = (x + .10 * math.sin(t + p), y, (z_ - .22 * lt + .6) % 2.8 - .3)
            o.rotation_euler = (.5 * t + p, .4 * t, p)
        g_.location, g_.rotation_euler = (.05 + .08 * math.sin(1.4 * lt), 2.3, lerp(1.85, .95, u)), (.2 * math.sin(lt), .25 * math.sin(1.4 * lt + 1), .5 * lt)
        for i, (F, act, x) in enumerate(L_):
            k = ease(seg(u, .15 + .15 * i, .45 + .15 * i))
            F.location.y = (5.2, 5.8, 7.0)[i] - 1.0 * k
            act(t + i, .5, 1, 0, (.4, .1), (lt - 1.0 - .4 * i))
        cam((lerp(-.55, .35, u), lerp(-.8, -.2, u), lerp(1.7, 1.05, u)), (0, 3.2, lerp(1.35, .95, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim
