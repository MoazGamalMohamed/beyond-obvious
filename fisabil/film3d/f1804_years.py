"""FILM 18, scene 4: nineteen years.

Lines: 0 Z nobody went; nineteen years passed! | 1 B nineteen years?! even my company is faster than that! | 2 Z the place was very far; then a scholar came whose name was Leonid Kulik | 3 B and did he get there easily? | 4 Z the first time he never arrived! | 5 B so he went home |
6 Z he went home, then he came back after six years, and hunters of the place showed him the way | 7 B and what was he looking for? | 8 Z for a big hole, and in it iron from the sky | 9 B iron from the sky? perhaps it was my uncle!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "APS News 2018"), (2, 2, "APS News 2018"), (4, 4, "APS News 2018"), (6, 6, "APS News 2018"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_leaves)), dict(t0=w(1) - .3, f=live(s_web)), dict(t0=w(2) - .3, f=live(s_far)), dict(t0=w(2) + .55 * (e(2) - w(2)), f=live(s_kulik)), dict(t0=w(3) - .3, f=live(s_mud)), dict(t0=w(4) - .3, f=live(s_snow)),
            dict(t0=w(5) - .3, f=live(s_back)), dict(t0=w(6) - .3, f=live(s_guide)), dict(t0=w(6) + .5 * (e(6) - w(6)), f=live(s_raft)), dict(t0=w(7) - .3, f=live(s_map)), dict(t0=w(8) - .3, f=live(s_dream)), dict(t0=w(9) - .3, f=live(s_uncle))]


def kulik(loc=(0, 0, 0), rot=0., hat=None):
    return A.Man(loc, rot, coat=(.33, .26, .10), hat=hat, beard=(.16, .09, .04), glasses=True, pants=(.16, .10, .045))


def office():
    """An abandoned office: green wall, tall window, a desk."""
    A.air("dusk", .7)
    wl = R.mat("wlg", (.085, .20, .10), .85, bump=.3, bscale=30, col2=(.055, .14, .075), cscale=2)
    K.prim("cube", "wl", wl, None, loc=(0, 3.2, 1.6), scale=(5, .05, 1.9), size=2)
    K.prim("cube", "wl", A.WOOD(), None, loc=(0, 3.12, .45), scale=(5, .04, .5), size=2, bevel=.01)
    for i in range(14):
        K.prim("cube", "fl", R.mat("flo", (.24, .12, .045), .6, bump=.4, bscale=14, coat=.3), None, loc=(-3.6 + .56 * i, 1.0, -.03), scale=(.27, 3.2, .03), size=2, bevel=.006)
    return wl


def s_leaves(S, T):
    """Nobody went. Nineteen years passed! A calendar on the wall loses its leaves like a tree; through the window behind it the seasons race: snow, green, amber; a pile of paper grows on the empty chair."""
    office()
    K.prim("cube", "cb", A.WOOD(), None, loc=(-.35, 3.08, 1.72), scale=(.42, .03, .56), size=2, bevel=.012)
    K.prim("cube", "cb", A.REDB(), None, loc=(-.35, 3.03, 2.08), scale=(.36, .02, .10), size=2, bevel=.008)
    BK = K.prim("cube", "cb", A.PAPER(), None, loc=(-.35, 3.03, 1.62), scale=(.35, .03, .33), size=2)
    for r in range(5):
        for c in range(6):
            K.prim("cube", "cd", A.INK(), None, loc=(-.61 + .105 * c, 2.99, 1.85 - .11 * r), scale=(.030, .002, .022), size=2)
    # window
    wp = K.pbr("wpn", (.5, .6, .3), .4, emit=(.6, .7, .3), es=1.)
    K.prim("cube", "wn", wp, None, loc=(1.15, 3.12, 1.78), scale=(.52, .02, .76), size=2)
    for x in (.62, 1.15, 1.68):
        K.prim("cube", "wn", A.WOOD(), None, loc=(x, 3.08, 1.78), scale=(.035, .04, .80), size=2, bevel=.008)
    for z_ in (1.0, 1.78, 2.56):
        K.prim("cube", "wn", A.WOOD(), None, loc=(1.15, 3.08, z_), scale=(.56, .04, .035), size=2, bevel=.008)
    TR = K.tube("tr", [(1.35, 3.09, 1.0), (1.32, 3.09, 1.6), (1.38, 3.09, 2.3)], .035, A.BARK(), None, [1.2, 1, .4])
    CR = [M.chunk(None, .16, i, None, .9, 3) for i in range(6)]
    lf = R.mat("sls", (.1, .3, .05), .9, bump=.6)
    for i, o in enumerate(CR):
        o.data.materials[0] = lf
        o.location = (1.35 + .16 * math.cos(i * 1.9), 3.07, 1.95 + .09 * i)
    lw = K.light("AREA", (1.15, 2.9, 1.8), 60, (1, .9, .5), .9, (0, 0, .5))
    K.prim("cube", "ds", A.WOOD(), None, loc=(.15, 1.9, .74), scale=(.95, .42, .04), size=2, bevel=.015)
    for x in (-.7, 1.0):
        K.prim("cube", "ds", A.WOOD(), None, loc=(x, 1.9, .36), scale=(.10, .38, .36), size=2, bevel=.012)
    n = 72
    LV = [K.prim("cube", "lf", A.PAPER(), None, scale=(.17, .002, .15), size=2) for _ in range(n)]
    q = np.random.default_rng(4).random((n, 6))
    A.key(.8, (0, 2.2, 1.3))
    cl = ((.62, .70, .55), (.30, .62, .16), (.50, .70, .14), (.85, .42, .06))
    cc = ((.45, .47, .36), (.12, .32, .05), (.06, .20, .03), (.52, .20, .015))

    def anim(t, lt, u):
        y = lt * 3.4
        k, f = int(y) % 4, ease(y % 1)
        mix = lambda C_: tuple(lerp(a, b, f) for a, b in zip(C_[k], C_[(k + 1) % 4]))
        c = mix(cl)
        b = wp.node_tree.nodes["Principled BSDF"].inputs
        b["Emission Color"].default_value = (*c, 1)
        lw.data.color = c
        for nd in lf.node_tree.nodes:
            for i in nd.inputs:
                if i.type == "RGBA" and i.name in ("Base Color", "A", "B", "Color1", "Color2") and not i.is_linked:
                    i.default_value = (*mix(cc), 1)
        for i, o in enumerate(LV):
            s = (i / n) * .94
            g = max(0, (u - s) * T_)
            if g <= 0:
                o.location = (0, -40, 0)
                continue
            h = .80 + .0045 * i if abs(-.35 + (q[i, 0] - .3) * 1.5) < 1 else .01
            x = -.35 + (q[i, 0] - .30) * 1.5 * min(1, g / 1.1) + .16 * math.sin(g * 6 + 6 * q[i, 1]) * (g < 1.1)
            zz = max(h, 1.62 - .1 * g - .75 * g * g)
            o.location = (x, max(1.65 + .5 * q[i, 2], 3.0 - 1.2 * g), zz)
            lie = zz <= h
            o.rotation_euler = (PI / 2, 0, q[i, 3] * 3) if lie else (g * 4 * (q[i, 4] - .3), g * 3 * (q[i, 5] - .5), .4 * math.sin(g * 5))
        BK.scale.y = .03 * (1 - .8 * u)
        cam((lerp(-1.0, .5, ease(u)), lerp(-.1, -.55, u), lerp(1.85, 1.45, u)), (lerp(-.15, .25, u), 2.6, lerp(1.62, 1.42, u)), 23, roll=lerp(.09, -.05, u))
        return {}
    T_ = T.w(1) - .3
    return anim


def s_web(S, T):
    """Nineteen years?! Even my company is faster than that! In the office of Burghi: he sits at the counter with cobwebs from his bowler to the lamp, a mouse sleeps in the file tray; he wakes, blows the dust from himself and gets offended."""
    office()
    K.prim("cube", "ds", A.WOOD(), None, loc=(0, 1.0, .72), scale=(1.1, .36, .05), size=2, bevel=.015)
    D.picture("shop", "s18_shop.png", 1.5, .33, None, .1, (0, 3.02, 2.35))
    b = A.burghi()
    LM = K.empty("lm", (.72, 1.0, .77))
    K.tube("lm", [(0, 0, 0), (0, .05, .30), (-.1, .0, .50)], .018, A.BRASS(), LM)
    V.lathe("lm", [(.15, 0), (.10, .09), (.03, .13), (0, .13)], R.mat("lms", (.03, .20, .08), .4, coat=.6), LM, n=40).location = (-.12, -.02, .42)
    K.light("POINT", (.60, .95, 1.14), 9, (1, .66, .28), .05)
    wb = R.mat("web", (.62, .60, .42), .8)
    for i in range(7):
        a = Vector((.52, .98, 1.26 - .035 * i))
        b_ = Vector((.20 - .02 * i, 1.12 - .04 * i, 1.72 - .10 * i))
        K.tube("wb", [a, a.lerp(b_, .5) - Vector((0, 0, .07)), b_], .0028, wb, None)
        for j in range(1, 5):
            if i:
                p = a.lerp(b_, j / 5) - Vector((0, 0, .07 * 4 * (j / 5) * (1 - j / 5)))
                o0 = Vector((.52, .98, 1.26 - .035 * (i - 1))).lerp(Vector((.20 - .02 * (i - 1), 1.12 - .04 * (i - 1), 1.72 - .10 * (i - 1))), j / 5) - Vector((0, 0, .07 * 4 * (j / 5) * (1 - j / 5)))
                K.tube("wb", [p, (p + o0) / 2 - Vector((0, 0, .01)), o0], .002, wb, None)
    TY = K.empty("ty", (-.65, .92, .78))
    for x in (-.17, .17):
        K.prim("cube", "ty", A.WOOD(), TY, loc=(x, 0, .05), scale=(.012, .14, .06), size=2, bevel=.004)
    K.prim("cube", "ty", A.WOOD(), TY, loc=(0, 0, .01), scale=(.18, .14, .010), size=2)
    for i in range(5):
        K.prim("cube", "ty", A.PAPER(), TY, loc=(0, 0, .024 + .012 * i), rot=(0, 0, .04 * (-1) ** i), scale=(.15, .12, .005), size=2)
    ms = R.mat("mou", (.36, .20, .09), .9, bump=.7, bscale=40)
    MO = K.prim("uv_sphere", "ms", ms, TY, loc=(0, 0, .13), scale=(.085, .060, .055), segments=36, ring_count=22)
    K.prim("uv_sphere", "ms", ms, TY, loc=(-.085, -.02, .12), scale=(.045, .038, .036), segments=28, ring_count=18)
    for s in (-1, 1):
        K.prim("uv_sphere", "ms", A.RUST(), TY, loc=(-.075, -.02 + s * .035, .155), scale=(.012, .022, .024), segments=20, ring_count=12)
    K.prim("uv_sphere", "ms", A.BLACK(), TY, loc=(-.130, -.02, .118), radius=.008, segments=12, ring_count=8)
    K.tube("ms", [(.08, 0, .11), (.13, -.05, .10), (.08, -.10, .095), (.0, -.09, .10)], .007, A.RUST(), TY, [1, .9, .7, .3])
    DU = W.Dots(420, (.55, .45, .27), .15, "du")
    q = np.random.default_rng(3).random((420, 4))
    A.key(1.1, (0, 1.2, 1.2))

    def anim(t, lt, u):
        wk = ease(seg(u, .16, .24))
        s = math.sin(lt * 8)
        MO.scale.z = .055 + .006 * math.sin(lt * 4)
        bu(T, t, lt, b, 0, 1.45, .05 * s * wk, z=.02 + .05 * wk, look=(.2, 0), wide=.2 + .7 * wk, brow=1.0 * wk, nod=.35 * (1 - wk) - .05 * wk, tilt=.05 * s * wk, arms=(1.2 + .6 * wk, 1.2 + .4 * wk * abs(s)), blink=9 if wk > .3 else .06)
        g = np.clip((u - .17) * 2.4 * (.5 + q[:, 0]), 0, 1)
        an = 2 * PI * q[:, 1]
        DU.set(np.column_stack([(.3 + .8 * g) * np.cos(an), 1.40 + (.3 + .6 * g) * np.sin(an), 1.0 + .75 * q[:, 2] + .25 * g]), (.004 + .013 * q[:, 3]) * (g > 0) * (1 - g) + 1e-5)
        cam((lerp(-1.15, .25, ease(u)), lerp(-.75, -.95, u), lerp(1.1, 1.45, u)), (lerp(-.12, .08, u), 1.2, 1.16), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_far(S, T):
    """The place was very far. A train as long as a caterpillar on a map made of cloth: it crawls over stitched mountains; the rails end; then a cart; then a pair of boots; then only dots."""
    A.air("dawn", .8)
    h = lambda x, y: .10 * K.fbm(x * .6, y * .6, 4, 4) + .5 * math.exp(-((x + 1.5) / .5) ** 2) * (.7 + .3 * math.sin(y * 3)) * .6
    K.terrain("cl", R.mat("clt", (.38, .30, .11), 1., bump=1., bscale=26, col2=(.24, .25, .08), cscale=.6), (16, 10), 200, h, None).location = (0, 3, 0)
    hh = lambda x, y: h(x, y - 3)
    pth = lambda x: 2.4 + .5 * math.sin(x * .9)
    st = R.mat("sti", (.62, .20, .03), .8)
    for i in range(90):
        x = -5 + .115 * i
        if i % 2 == 0:
            K.tube("st", [(x, pth(x), hh(x, pth(x)) + .015), (x + .09, pth(x + .09), hh(x + .09, pth(x + .09)) + .015)], .016, st, None)
    q = random.Random(5)
    for i in range(130):
        x, y = q.uniform(-5, 6.5), q.uniform(.2, 7)
        if abs(y - pth(x)) < .30:
            continue
        K.prim("cone", "bt", A.LEAF(), None, loc=(x, y, hh(x, y) + .12), radius1=.07, radius2=.0, depth=.30, vertices=9)
    CR = []
    for i in range(7):
        e = K.empty("cr", (0, 0, 0))
        K.prim("cube", "cr", (A.BLACK() if i == 0 else R.mat("wg%d" % (i % 2), ((.42, .12, .02), (.05, .20, .10))[i % 2], .5, coat=.5)), e, loc=(0, 0, .10), scale=(.085, .045, .055), size=2, bevel=.012)
        for a in (-1, 1):
            K.prim("cylinder", "cr", A.BRASS(), e, loc=(a * .05, 0, .035), rot=(PI / 2, 0, 0), radius=.032, depth=.10, vertices=20)
        if i == 0:
            K.prim("cylinder", "cr", A.BLACK(), e, loc=(.045, 0, .18), radius=.018, depth=.08, vertices=16)
        CR.append(e)
    CT = K.empty("ct", (0, 0, 0))
    K.prim("cube", "ct", A.WOOD(), CT, loc=(0, 0, .11), scale=(.10, .06, .025), size=2, bevel=.008)
    for a in (-1, 1):
        K.prim("torus", "ct", A.WOOD(), CT, loc=(0, a * .075, .075), rot=(PI / 2, 0, 0), major_radius=.065, minor_radius=.010, major_segments=30)
    BO = [K.prim("uv_sphere", "bo", A.LEATH(), None, scale=(.075, .032, .035), segments=26, ring_count=14) for _ in (0, 1)]

    def anim(t, lt, u):
        x0 = lerp(-3.6, .9, seg(u, 0, .60))
        for i, e in enumerate(CR):
            x = x0 - .20 * i
            y = pth(x)
            e.location = (x, y, hh(x, y) + .02)
            e.rotation_euler = (0, -math.atan((hh(x + .08, pth(x + .08)) - hh(x - .08, pth(x - .08))) / .16), math.atan(.45 * math.cos(x * .9)))
        k = seg(u, .52, .80)
        x = lerp(1.0, 2.4, k)
        CT.location, CT.rotation_euler = (x, pth(x), hh(x, pth(x)) + .01), (0, .10 * math.sin(lt * 14), math.atan(.45 * math.cos(x * .9)))
        f = seg(u, .72, 1)
        for j, o in enumerate(BO):
            s = f * 7 + j * .5
            x = 2.5 + .22 * (math.floor(s) + ease(s % 1))
            y = pth(x) + (-1) ** j * .055
            o.location = (x, y, hh(x, y) + .04 + .10 * math.sin(PI * (s % 1)))
        cx = lerp(-2.4, 2.9, ease(u))
        cam((cx - .7, lerp(.2, .75, u), lerp(1.1, .95, u)), (cx + .2, 2.5, .15), 24, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_kulik(S, T):
    """Then a scholar came whose name was Leonid Kulik. A pair of round glasses comes up over a pile of books; then the man: khaki coat, rucksack, butterfly net, hammer and a magnet as big as a horseshoe."""
    office()
    q = random.Random(6)
    for i in range(3):
        for j in range(7):
            c = ((.05, .18, .08), (.42, .14, .02), (.30, .04, .015), (.52, .34, .08))[(i + j) % 4]
            K.prim("cube", "bk", R.mat("bk%d" % ((i + j) % 4), c, .6, coat=.3), None, loc=(-.62 + .62 * i + q.uniform(-.03, .03), 1.15, .05 + .096 * j), rot=(0, 0, q.uniform(-.2, .2)), scale=(.26, .19, .046), size=2, bevel=.012)
            K.prim("cube", "bk", A.CREAM(), None, loc=(-.62 + .62 * i, 1.14, .05 + .096 * j), scale=(.25, .19, .038), size=2)
    P = kulik((0, 1.75, 0))
    K.prim("cube", "rk", R.mat("ruk", (.18, .15, .05), .9, bump=.6, bscale=30), P.E, loc=(0, .26, 1.02), scale=(.20, .12, .25), size=2, bevel=.06)
    MG = K.tube("mg", [(-.10, 0, -.10), (-.11, 0, .04), (0, 0, .15), (.11, 0, .04), (.10, 0, -.10)], .034, A.REDB(), None)
    for s in (-1, 1):
        K.prim("cylinder", "mg", A.STEEL(), MG, loc=(s * .10, 0, -.12), radius=.036, depth=.05, vertices=30)
    CL = []
    for i in range(9):
        CL.append(K.prim("torus" if i % 2 else "cylinder", "clp", A.STEEL(), None, **(dict(major_radius=.022, minor_radius=.004, major_segments=20) if i % 2 else dict(radius=.007, depth=.06, vertices=10))))
    A.key(1.2, (0, 1.6, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .30))
        P.E.location.z = lerp(-1.0, .0, k)
        P.look(.4 * math.sin(lt * 2), .1, .12 if .42 < u < .46 else 1.1, .0)
        P.H.rotation_euler = (.05, 0, .12 * math.sin(lt * 1.6))
        m = ease(seg(u, .34, .52))
        h = Vector((.34, 1.40, lerp(.7, 1.44, m) + P.E.location.z * (1 - m)))
        loc = P.E.matrix_basis.inverted() @ h
        P.arm(1, (loc.x, loc.y, loc.z))
        P.arm(-1, (-.30, -.24, .98))
        MG.location, MG.rotation_euler = h + Vector((0, -.03, .10)), (0, .1 * math.sin(lt * 5), 0)
        for i, o in enumerate(CL):
            f = ease(seg(u, .50 + .035 * i, .62 + .035 * i))
            a = Vector((-.7 + .20 * i, 1.12, .75))
            b_ = MG.location + Vector((.10 * (-1) ** i, -.04 - .01 * (i % 3), -.17 - .02 * (i // 3)))
            o.location = a.lerp(b_, f) + Vector((0, -.12 * math.sin(PI * f), .2 * math.sin(PI * f)))
            o.rotation_euler = (i + 5 * f, i * 2 + 3 * f, 0)
        cam((lerp(.95, -.35, ease(u)), lerp(-.75, -.45, u), lerp(.80, 1.55, ease(u))), (.05, 1.6, lerp(.95, 1.32, ease(u))), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def bog(look="day", k=.8, seed=5):
    """A wet land: water with moss hummocks, thin trees."""
    A.air(look, k)
    h = A.ground((120, 120), 40, .42, seed)
    K.prim("cube", "wt", A.WATER(), None, loc=(0, 40, -.06), scale=(60, 60, .02), size=2)
    A.Wood(190, seed, (-24, 24, 5, 40), h=(1.8, 3.6))
    return h


def midges(n=260):
    q = np.random.default_rng(3).random((n, 4))
    D_ = W.Dots(n, (.05, .04, .02), 0., "mg")

    def act(lt, c, r=.6, s=.007):
        a = lt * (2 + 4 * q[:, 0]) + 6 * q[:, 1]
        D_.set(np.column_stack([c[0] + r * np.cos(a) * (.4 + q[:, 2]) + .06 * np.sin(lt * 23 + 9 * q[:, 3]), c[1] + r * np.sin(a) * (.4 + q[:, 2]), c[2] + r * .7 * np.sin(a * 1.3 + 5 * q[:, 3]) + .05 * np.sin(lt * 31 + 7 * q[:, 1])]), s * (.6 + q[:, 3]))
    return act


def s_mud(S, T):
    """And did he get there easily? A swamp: Kulik wades up to the belly through brown green water, holds the rucksack over his head; round his head a cloud of midges in the shape of a second, bigger head; Burghi sails past in his own case."""
    bog()
    K.prim("cube", "wt", A.WATER(), None, loc=(0, 1.5, .52), scale=(6, 3.2, .01), size=2)
    P = kulik((-.25, 1.8, -.10), .1)
    RK = K.prim("cube", "rk", R.mat("ruk", (.18, .15, .05), .9, bump=.6, bscale=30), P.E, loc=(0, -.02, 2.02), scale=(.26, .16, .17), size=2, bevel=.06)
    act = midges(420)
    b = A.burghi()
    CS = K.prim("cube", "cs", A.LEATH(), None, scale=(.40, .28, .13), size=2, bevel=.04)
    for i in range(16):
        a = i * 2.4
        x, y = 2.1 * math.cos(a), 2.0 + 1.3 * math.sin(a)
        for j in range(5):
            K.tube("re", [(x + .03 * j, y, .45), (x + .03 * j + .03, y, .95), (x + .03 * j + .10 * (j - 2), y, 1.25 + .06 * j)], .009, A.LEAF(), None, [1, .8, .2])
    RG = [K.prim("torus", "rg", R.mat("rgw", (.45, .42, .22), .1, coat=1.), None, major_radius=1, minor_radius=.006, major_segments=60) for _ in range(6)]
    A.key(1.2, (0, 1.7, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 3.2)
        P.E.location = (lerp(-.55, -.1, u), 1.8 - .25 * u, -.10 + .03 * s)
        P.E.rotation_euler = (0, .06 * s, .1)
        for q_ in (-1, 1):
            P.arm(q_, (q_ * .24, -.05, 1.90))
        P.look(.5 * math.sin(lt * 5), .5, .25 + .7 * (math.sin(lt * 6) > 0), .5)
        P.H.rotation_euler = (0, 0, .25 * math.sin(lt * 4))
        act(lt, (P.E.location.x, 1.62, 1.55), .42)
        x = lerp(1.7, .72, ease(u))
        bu(T, t, lt, b, x, 1.45, -.45, z=.42 + .03 * math.sin(lt * 2.3), look=(-.6, .1), wide=.7, brow=.3, tilt=.09 * math.sin(lt * 2.3), arms=(1.5 + .4 * s, 1.2), blink=lt - 1.0)
        CS.location, CS.rotation_euler = (x, 1.45, .60 + .03 * math.sin(lt * 2.3)), (0, .09 * math.sin(lt * 2.3), -.2)
        for i, o in enumerate(RG):
            f = (lt * .6 + i / 3) % 1
            c = P.E.location if i < 3 else CS.location
            o.location, o.scale = (c.x, c.y, .535), (.28 + .9 * f, .28 + .7 * f, 1 - .8 * f)
        cam((lerp(-1.1, .7, ease(u)), lerp(-1.4, -1.2, u), lerp(.80, 1.35, u)), (lerp(-.1, .25, u), 1.7, 1.16), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_snow(S, T):
    """The first time he never arrived! Snow falls faster than he walks; at every step he slides two steps back; only the net, then the hat, look out of the drift."""
    A.air("night", 3.4)
    sn = R.mat("snw", (.62, .66, .52), .75, bump=.5, bscale=10, sss=.1)
    A.ground((120, 120), 40, .35, 6, sn)
    A.Wood(150, 6, (-22, 22, 5, 38), h=(2.4, 4.6))
    P = kulik((0, 1.9, 0), -PI / 2, "ear")
    K.prim("cube", "rk", R.mat("ruk", (.18, .15, .05), .9, bump=.6, bscale=30), P.E, loc=(0, .26, 1.02), scale=(.20, .12, .25), size=2, bevel=.06)
    DR = K.prim("uv_sphere", "dr", sn, None, loc=(.2, 1.9, -.45), scale=(3.4, 1.3, .5), segments=100, ring_count=50)
    for v in DR.data.vertices:
        v.co.z += .05 * K.fbm(v.co.x * 3, v.co.y * 3, 1, 3)
    q = np.random.default_rng(3).random((1500, 4))
    SN = W.Dots(1500, (.80, .84, .66), .35, "sn")
    K.light("AREA", (-3, -2, 4), 420, (1, .74, .40), 1.6, (0, 1.9, 1)).visible_glossy = False

    def anim(t, lt, u):
        st = lt * 1.5
        k = st % 1
        x = -.35 + .35 * ease(min(1, k / .55)) - .42 * ease(max(0, (k - .55) / .45)) + .25 * u
        dp = -.95 * ease(seg(u, .35, .95))
        P.walk(st * 2 * PI, 1.2 * (k < .55))
        P.E.location = (x, 1.9, dp + P.E.location.z)
        P.E.rotation_euler = (0, .20 if k < .55 else -.12, -PI / 2)
        P.arm(1, (.30, -.34 - .1 * math.sin(st * 6), 1.0 + .6 * (u > .6)))
        P.arm(-1, (-.30, -.34 + .1 * math.sin(st * 6), 1.0 + .6 * (u > .6)))
        P.look(0, .2, .6, .4 * (k > .55))
        DR.scale.z = .5 + .36 * ease(seg(u, .25, 1))
        a = (lt * (.55 + .4 * q[:, 0]) + q[:, 1]) % 1
        SN.set(np.column_stack([5 - 10 * a + .3 * np.sin(a * 9 + 6 * q[:, 3]), -.6 + 6.4 * q[:, 2], (3.6 - 4.2 * a + 4 * q[:, 3]) % 4]), .006 + .014 * q[:, 0] ** 2)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.1, -1.6, u), lerp(1.0, 1.35, u)), (lerp(.0, -.1, u), 1.9, lerp(1.0, .92, u)), 24, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_back(S, T):
    """So he went home. A stove, a chair, his feet in a wash tub that steams; Burghi in the second tub, with a towel round the bowler; the lid of the kettle nods."""
    A.air("night", .6)
    lg = R.mat("log", (.30, .15, .055), .9, bump=.9, bscale=9, col2=(.18, .085, .032), cscale=2)
    for i in range(14):
        K.tube("lw", [(-4, 3.4, .1 + .24 * i), (4, 3.4, .1 + .24 * i)], .125, lg, None)
    for i in range(14):
        K.prim("cube", "fl", R.mat("flo", (.24, .12, .045), .6, bump=.4, bscale=14, coat=.3), None, loc=(-3.6 + .56 * i, 1.0, -.03), scale=(.27, 3.2, .03), size=2, bevel=.006)
    V.lathe("sv", [(.40, 0), (.40, .06), (.33, .10), (.36, .5), (.33, .95), (.38, 1.0), (.38, 1.05), (0, 1.05)], A.BLACK(), None, n=60).location = (.05, 2.75, 0)
    K.prim("cylinder", "sv", A.BLACK(), None, loc=(.05, 2.85, 2.2), radius=.09, depth=2.3, vertices=30)
    K.prim("cube", "sv", A.AMBER(4.), None, loc=(.05, 2.40, .50), scale=(.15, .02, .11), size=2, bevel=.03)
    for i in range(4):
        K.prim("cube", "sv", A.BLACK(), None, loc=(-.06 + .075 * i, 2.37, .50), scale=(.010, .012, .12), size=2)
    l = K.light("POINT", (.05, 2.1, .60), 60, (1, .48, .12), .12)
    tn = R.mat("tub", (.44, .25, .09), .8, bump=.6, bscale=12)
    for x in (-.55, .62):
        V.lathe("tb", [(0, .03), (.30, .03), (.36, .34), (.39, .34), (.33, 0), (0, 0)], tn, None, n=50).location = (x, 1.35 if x < 0 else 1.6, 0)
        K.prim("cylinder", "tb", A.WATER(), None, loc=(x, 1.35 if x < 0 else 1.6, .29), radius=.345, depth=.01, vertices=50)
        for z_ in (.09, .27):
            K.prim("torus", "tb", A.BRASS(), None, loc=(x, 1.35 if x < 0 else 1.6, z_), major_radius=.325 + .19 * (z_ - .05), minor_radius=.012, major_segments=60)
    K.prim("cube", "ch", A.WOOD(), None, loc=(-.60, 2.02, .44), scale=(.26, .24, .03), size=2, bevel=.012)
    K.prim("cube", "ch", A.WOOD(), None, loc=(-.60, 2.26, .85), scale=(.26, .025, .40), size=2, bevel=.02)
    P = kulik((-.58, 1.98, -.22), .25)
    P.sit(.48)
    K.prim("uv_sphere", "bl", R.mat("blk", (.44, .12, .018), 1., bump=1., bscale=26), P.E, loc=(0, .02, 1.12), scale=(.32, .26, .30), segments=60, ring_count=30)
    b = A.burghi()
    TW_ = K.empty("tw", (0, .0, .43), bpy.data.objects["b_head"])
    bpy.data.objects["bow"].scale = (.001,) * 3
    K.tube("tw", [(.27 * math.cos(a), .25 * math.sin(a), .05 * math.sin(a * 2)) for a in np.linspace(0, 2 * PI, 14)], .075, R.mat("twl", (.66, .54, .30), 1., bump=1., bscale=40), TW_)
    K.prim("uv_sphere", "tw", R.mat("twl", (.66, .54, .30), 1., bump=1., bscale=40), TW_, loc=(0, 0, .02), scale=(.24, .22, .13), segments=40, ring_count=20)
    ST = W.Dots(420, (.8, .72, .52), .2, "stm")
    q = np.random.default_rng(3).random((420, 4))
    A.key(.9, (0, 1.7, 1.2))

    def anim(t, lt, u):
        l.data.energy = 60 * (1 + .18 * math.sin(lt * 11) * math.sin(lt * 7.3))
        P.look(.5, .2, .55, 0)
        P.H.rotation_euler = (.06 + .05 * math.sin(lt * 2), 0, .1)
        P.arm(-1, (-.16, -.34, 1.02))
        P.arm(1, (.16, -.34, 1.02))
        s = math.sin(lt * 2)
        bu(T, t, lt, b, .62, 1.60, -.25, z=.10 + .02 * s, look=(-.5, -.1), wide=.45, brow=-.2, tilt=.06 * s, arms=(1.0, 1.9 + .2 * s), blink=lt - 1.2)
        f = (lt * .35 + q[:, 0]) % 1
        x = np.where(q[:, 1] < .5, -.55, .62)
        y = np.where(q[:, 1] < .5, 1.35, 1.6)
        ST.set(np.column_stack([x + .55 * (q[:, 2] - .5) + .10 * np.sin(f * 8 + 6 * q[:, 3]), y + .45 * (q[:, 3] - .5), .32 + 1.2 * f]), .010 * (1 - f) * (.5 + q[:, 2]) + 1e-5)
        cam((lerp(.7, -.45, ease(u)), lerp(-1.4, -1.15, u), lerp(1.55, 1.15, u)), (.04, 1.8, lerp(1.0, 1.05, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_guide(S, T):
    """Then he came back after six years, and hunters of the place showed him the way. A hunter with a fur cap goes in front on a reindeer, points through the wood without a word; behind him the glasses of Kulik."""
    A.air("dawn")
    h = A.ground((160, 160), 45, .12, 8)
    A.Wood(260, 8, (-22, 22, 4.4, 44), h=(3., 5.2))
    fu, fl = R.mat("rdf", (.27, .16, .075), 1., bump=1., bscale=24, col2=(.16, .09, .04), cscale=3), R.mat("rdl", (.52, .40, .22), 1., bump=.8, bscale=24)
    RD = []
    for k in range(2):
        E = K.empty("rd", (0, 0, 0))
        K.prim("uv_sphere", "rd", fu, E, loc=(0, 0, .86), scale=(.26, .56, .27), segments=60, ring_count=34)
        K.tube("rd", [(0, -.42, .92), (0, -.62, 1.10), (0, -.74, 1.32)], .15, fl, E, [1.2, .95, .75])
        H = K.empty("rh", (0, -.76, 1.40), E)
        K.prim("uv_sphere", "rd", fu, H, loc=(0, -.04, .02), scale=(.11, .15, .11), segments=36, ring_count=22)
        K.prim("uv_sphere", "rd", fl, H, loc=(0, -.20, -.06), scale=(.07, .15, .068), segments=32, ring_count=20)
        K.prim("uv_sphere", "rd", A.BLACK(), H, loc=(0, -.335, -.05), scale=(.034, .022, .026), segments=20, ring_count=12)
        for s in (-1, 1):
            K.prim("uv_sphere", "rd", A.BLACK(), H, loc=(s * .088, -.10, .05), radius=.022, segments=18, ring_count=12)
            K.prim("uv_sphere", "rd", fu, H, loc=(s * .14, .04, .07), rot=(0, s * .5, 0), scale=(.075, .025, .035), segments=22, ring_count=12)
            K.tube("rd", [(s * .05, .02, .10), (s * .16, .12, .30), (s * .26, .10, .55), (s * .20, -.06, .78)], .022, A.WOOD(), H, [1.2, 1, .8, .4])
            K.tube("rd", [(s * .17, .12, .32), (s * .15, -.05, .42), (s * .13, -.16, .50)], .016, A.WOOD(), H, [1, .8, .3])
            K.tube("rd", [(s * .26, .10, .54), (s * .36, .14, .66), (s * .38, .10, .76)], .014, A.WOOD(), H, [1, .7, .3])
        LG = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                LG.append((K.tube("rl", [(0, 0, 0)] * 3, .060, fu, E, [1.3, .75, .65]), sx, sy))
        RD.append((E, H, LG))
    HU = A.Man((0, 0, 0), 0, coat=(.28, .15, .045), hat="ear", beard=None, skin=(.50, .27, .12))
    HU.sit(.44)
    P = kulik((0, 0, 0), 0)
    K.prim("cube", "rk", R.mat("ruk", (.18, .15, .05), .9, bump=.6, bscale=30), P.E, loc=(0, .26, 1.02), scale=(.20, .12, .25), size=2, bevel=.06)
    A.key(1.1, (0, 1.6, 1.5))

    def anim(t, lt, u):
        for k, (E, H, LG) in enumerate(RD[:1]):
            y = lerp(2.6, 1.35, u)
            E.location, E.rotation_euler = (lerp(.42, .10, u), y, .02), (0, 0, -.35)
            H.rotation_euler = (.06 * math.sin(lt * 5), 0, .15 * math.sin(lt * 1.3))
            for c, sx, sy in LG:
                f = math.sin(lt * 5 + (sx * sy > 0) * PI)
                up = max(0, math.cos(lt * 5 + (sx * sy > 0) * PI)) * .10
                A.pts(c, [(sx * .15, sy * .34, .80), (sx * .15, sy * .36 - .06 * f, .42 + up * .5), (sx * .15, sy * .34 - .14 * f, .03 + up)])
            HU.E.location = Vector((E.location.x, E.location.y + .02, .36 + .02 * math.sin(lt * 10)))
            HU.E.rotation_euler.z = -.35
        RD[1][0].location = (0, -60, 0)
        pt = ease(seg(u, .30, .48))
        HU.arm(1, (.30 + .15 * pt, -.28 - .28 * pt, lerp(.95, 1.36, pt)))
        HU.arm(-1, (-.16, -.36, .95))
        HU.look(.5 * pt, 0, .1 if .2 < u < .23 else .9)
        HU.H.rotation_euler.z = .4 * pt
        P.E.location = (lerp(-.75, -.72, u), lerp(3.1, 2.0, u), 0)
        P.walk(lt * 5.5, .8)
        P.look(.4, .4, 1.1, .3 * pt)
        P.H.rotation_euler = (0, 0, .5 * pt)
        cam((lerp(-1.3, 1.05, ease(u)), lerp(-1.6, -1.75, u), lerp(.75, 1.35, u)), (lerp(.0, -.05, u), 1.7, lerp(1.35, 1.45, u)), 22, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_raft(S, T):
    """A raft of logs on a wild brown green river; Kulik clings to the mast, Burghi stands in front like a figurehead; foam, rocks, both screaming."""
    A.air("day")
    A.ground((160, 160), 45, .5, 9)
    A.Wood(240, 9, (-26, 26, 7, 46), h=(3, 5))
    n = 90
    WT = M.sheet("wt", n, 60, lambda a, b_: (0, 0, 0), A.WATER(), None)
    X, Y = np.meshgrid(np.linspace(-7, 7, n), np.linspace(-3.5, 6.2, 60))
    wv = lambda x, y, t: .85 + .13 * np.sin(x * 1.7 + t * 5) + .09 * np.sin(x * 3.1 - y * 1.4 + t * 6.2) + .06 * np.sin(y * 3 + t * 4)
    RF = K.empty("rf", (0, 0, 0))
    for i in range(9):
        K.tube("rf", [(-1.15, -.56 + .14 * i, 0), (1.15 + .06 * (i % 3), -.56 + .14 * i, 0)], .075, A.BARK(), RF)
    for x in (-.75, .75):
        K.tube("rf", [(x, -.66, .09), (x, .66, .09)], .045, A.WOOD(), RF)
    K.tube("rf", [(-.35, .1, .05), (-.35, .1, 1.95)], .045, A.WOOD(), RF)
    SL = M.sheet("sl", 14, 10, lambda a, b_: (-.35 + .02 - .85 * a, .1 + .16 * math.sin(PI * a), 1.05 + .85 * b_), R.mat("sai", (.60, .44, .20), .9, bump=.5, bscale=40), RF)
    P = kulik((0, 0, 0), 0)
    b = A.burghi()
    q = np.random.default_rng(3).random((900, 4))
    FO = W.Dots(900, (.74, .74, .52), .3, "fo")
    for i in range(6):
        M.chunk(None, .42, i, A.STONE(), .8, 4).location = (-5 + 2.1 * i, 3.4 + .7 * (i % 2), .85)
    A.key(1.2, (0, 1.4, 1.8))

    def anim(t, lt, u):
        A.put(WT, np.column_stack([X.ravel(), Y.ravel(), wv(X, Y, lt).ravel()]))
        z_ = float(wv(0, 1.4, lt)) + .05
        RF.location = (.15 * math.sin(lt * 1.7), 1.4, z_)
        RF.rotation_euler = (.10 * math.sin(lt * 4.3), .17 * math.sin(lt * 3.6), .12 * math.sin(lt * 2.1))
        bpy.context.view_layer.update()
        M_ = RF.matrix_world
        P.E.location = M_ @ Vector((-.35, -.10, .03))
        P.E.rotation_euler = RF.rotation_euler
        P.arm(-1, (-.10, .22, 1.20))
        P.arm(1, (.10, .22, 1.05))
        P.look(.5 * math.sin(lt * 7), .3, 1.4, .9)
        P.H.rotation_euler = (-.1, .15 * math.sin(lt * 5), 0)
        c = M_ @ Vector((.68, -.12, .05))
        bu(T, t, lt, b, c.x, c.y, .7 + .1 * math.sin(lt * 3), z=c.z, look=(.5, .1), wide=1.1, brow=-.6, tilt=RF.rotation_euler.y, arms=(2.3 + .3 * math.sin(lt * 9), 2.3 - .3 * math.sin(lt * 9)), blink=9)
        f = (lt * (.8 + .5 * q[:, 0]) + q[:, 1]) % 1
        x = 1.6 - 5 * f + (q[:, 2] - .5)
        sd = np.where(q[:, 3] < .5, -1, 1)
        y = 1.4 + sd * (.75 + .35 * f * q[:, 2])
        FO.set(np.column_stack([x, y, wv(x, y, lt) + .02 + .5 * f * (1 - f) * q[:, 0] * (f < .5)]), .006 + .014 * q[:, 0] * (1 - f))
        cam((lerp(1.5, -.6, ease(u)), lerp(-2.0, -1.8, u), lerp(1.35, 2.05, u)), (.10, 1.4, z_ + .85), 22, roll=.12 * math.sin(lt * 2.4))
        return {}
    return anim


def s_map(S, T):
    """And what was he looking for? At a camp fire at night: Kulik unrolls a map on a trunk; Burghi pushes his head under his arm to see."""
    A.air("night")
    A.ground((90, 90), 30, .10, 3)
    A.Wood(110, 3, (-16, 16, 4.6, 28), h=(3, 5.5))
    P = kulik((.38, 1.85, -.22), -.25)
    P.sit(.44)
    K.tube("lg", [(-.6, 2.05, .24), (1.5, 1.95, .24)], .20, A.BARK(), None)
    K.tube("lg", [(-.9, 1.05, .30), (1.0, 1.0, .32)], .22, A.BARK(), None)
    MP = M.sheet("mp", 40, 20, lambda a, b_: (-.55 + 1.1 * a, .82 + .42 * b_, .55 + .012 * math.sin(a * 20)), R.mat("mpp", (.62, .46, .22), .9, bump=.3, bscale=30), None)
    for i in range(3):
        K.tube("mr", [(-.5 + .33 * k, .92 + .12 * i + .04 * math.sin(k * 2 + i), .575) for k in range(4)], .007, A.LEAF() if i % 2 else R.mat("a_bk2", (.30, .10, .02), .8), None)
    K.prim("torus", "mr", A.REDB(), None, loc=(.22, 1.05, .575), major_radius=.075, minor_radius=.009, major_segments=40)
    for s in (-.55, .55):
        K.tube("mr", [(s, .80, .58), (s, 1.26, .58)], .030, R.mat("mpp", (.62, .46, .22), .9, bump=.3, bscale=30), None)
    FI = W.Dots(900, (1, .36, .03), 1.6, "fi")
    q = np.random.default_rng(3).random((900, 4))
    for i in range(5):
        a = i * 1.26
        K.tube("fw", [(-1.05 + .3 * math.cos(a), .75 + .3 * math.sin(a), .05), (-1.05, .75, .28)], .05, A.BARK(), None)
    l = K.light("POINT", (-1.0, .55, .75), 120, (1, .50, .13), .15)
    b = A.burghi()
    A.key(.45, (0, 1.4, 1.2))

    def anim(t, lt, u):
        f = (lt * 1.1 + q[:, 0]) % 1
        FI.set(np.column_stack([-1.05 + .34 * (q[:, 1] - .5) * (1 - f) + .04 * np.sin(lt * 9 + f * 8), .75 + .34 * (q[:, 2] - .5) * (1 - f), .15 + .75 * f * (.5 + q[:, 3])]), .022 * (1 - f) ** 1.2 * (.4 + q[:, 3]) + 1e-5)
        l.data.energy = 120 * (1 + .2 * math.sin(lt * 12) * math.sin(lt * 7))
        k = ease(seg(u, .05, .35))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, lerp(-1.3, -.40, k), lerp(1.9, 1.55, k), .1, z=.14, look=(.6, -.6 + 1.0 * (u > .6)), wide=.9, brow=.1, tilt=.18 * k + .04 * s, nod=.10, arms=(1.3, 1.6 + .2 * s), blink=lt - 1.1)
        P.arm(-1, (-.28 - .05 * s, -.52, .84))
        P.arm(1, (.22, -.48, .86))
        P.look(-.4, -.7, .9)
        P.H.rotation_euler = (.22, 0, -.1)
        cam((lerp(1.0, -.25, ease(u)), lerp(-.65, -.75, u), lerp(1.15, 1.65, u)), (-.02, 1.4, lerp(1.05, 1.0, u)), 24, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_dream(S, T):
    """For a big hole, and in it iron from the sky. What Kulik dreams: a crater like a giant bowl in golden light; at its bottom a black shining lump as large as a house; he slides down the wall on his rucksack with open arms."""
    A.air("dawn", 1.1)
    R0 = 7.
    h = lambda x, y: (-2.6 * (1 - min(1, math.hypot(x, y) / R0) ** 2) + .9 * math.exp(-((math.hypot(x, y) - R0) / 1.1) ** 2)) + .10 * K.fbm(x, y, 3, 3)
    K.terrain("cr", R.mat("crt", (.34, .18, .065), 1., bump=1., bscale=7, col2=(.20, .11, .045), cscale=1.2), (60, 60), 240, h, None).location = (0, 9, 0)
    IR = M.chunk(None, 1.35, 4, R.mat("irn", (.10, .085, .06), .22, coat=.8, bump=.8, bscale=4), .85, 5)
    IR.location = (0, 9, -1.9)
    GL = W.Dots(160, (1, .74, .28), 2.4, "gl")
    q = np.random.default_rng(3).random((160, 4))
    K.light("SPOT", (-6, 2, 10), 5200, (1, .80, .42), .4, (0, 9, -1.8), None, 24, .6)
    P = kulik((0, 0, 0), PI + .5)
    P.sit(.40)
    A.key(.9, (0, 3.2, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .95))
        x, y = -.9, lerp(2.1, 6.6, k)
        P.E.location = (x, y, h(x, y - 9) - .62)
        P.E.rotation_euler = (-.28, 0, PI + .15 + .25 * math.sin(lt * 3))
        up = seg(u, .1, .3)
        for s in (-1, 1):
            P.arm(s, (s * (.34 + .22 * up), -.18, lerp(.95, 1.62, up) + .08 * math.sin(lt * 9 + s)))
        P.look(0, .2, 1.3, .9)
        tw = np.maximum(0, np.sin(lt * (2 + 3 * q[:, 0]) + 6 * q[:, 1])) ** 6
        a, b_ = 2 * PI * q[:, 2], np.arccos(np.clip(q[:, 3], 0, 1))
        GL.set(np.column_stack([1.4 * np.sin(b_) * np.cos(a), 9 + 1.4 * np.sin(b_) * np.sin(a) - .1, -1.9 + 1.3 * np.cos(b_)]), .035 * tw + 1e-5)
        cam((lerp(1.6, .3, ease(u)), lerp(-.9, 2.2, ease(u)), lerp(2.5, 1.6, u)), (lerp(-.3, -.15, u), 7.5, lerp(-.3, -.9, u)), 22, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_uncle(S, T):
    """Iron from the sky? Perhaps it was my uncle! Burghi draws a family picture from his case: a row of screws, nuts and springs in frames, with an iron uncle in the middle who wears a moustache; he salutes."""
    A.air("dawn")
    A.ground((90, 90), 30, .10, 3)
    A.Wood(110, 3, (-18, 18, 5, 28), h=(3, 5.5))
    b = A.burghi()
    F = K.empty("fr", (0, 0, 0))
    K.prim("cube", "fr", R.mat("frb", (.10, .20, .085), .9), F, scale=(.40, .015, .30), size=2)
    A.frame([(-.40, -.01, -.30), (.40, -.01, -.30), (.40, -.01, .30), (-.40, -.01, .30), (-.40, -.01, -.30)], .032, A.BRASS(), F)
    # the uncle: a big bolt with a face
    U = K.empty("un", (0, -.03, -.02), F)
    K.prim("cylinder", "un", A.STEEL(), U, loc=(0, 0, .13), radius=.115, depth=.09, vertices=6, bevel=.01)
    K.prim("cylinder", "un", A.STEEL(), U, loc=(0, 0, -.06), radius=.075, depth=.30, vertices=40)
    for i in range(7):
        K.prim("torus", "un", A.STEEL(), U, loc=(0, 0, -.20 + .030 * i), rot=(.10, 0, 0), major_radius=.075, minor_radius=.009, major_segments=36)
    for s in (-1, 1):
        K.prim("uv_sphere", "un", A.CREAM(), U, loc=(s * .036, -.070, .055), scale=(.028, .018, .030), segments=24, ring_count=14)
        K.prim("uv_sphere", "un", A.BLACK(), U, loc=(s * .034, -.086, .052), radius=.010, segments=14, ring_count=10)
        K.tube("un", [(0, -.085, .015), (s * .045, -.09, .022), (s * .085, -.08, .045)], .013, A.BARK(), U, [1, .9, .3])
    for i, x in enumerate((-.27, .27)):
        K.prim("torus" if i else "cylinder", "un", A.BRASS(), F, loc=(x, -.04, -.10), rot=(PI / 2, 0, 0), **(dict(major_radius=.06, minor_radius=.024, major_segments=40) if i else dict(radius=.07, depth=.04, vertices=6)))
        for s in (-1, 1):
            K.prim("uv_sphere", "un", A.CREAM(), F, loc=(x + s * .022, -.075, -.03), scale=(.018, .012, .020), segments=20, ring_count=12)
            K.prim("uv_sphere", "un", A.BLACK(), F, loc=(x + s * .021, -.087, -.03), radius=.007, segments=12, ring_count=8)
    A.key(1.2, (0, 1.2, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .34))
        s = math.sin(lt * 3)
        sal = ease(seg(u, .55, .66))
        bu(T, t, lt, b, -.12, 1.45, .10, z=.12, look=(.5 * (u < .5), -.4 * (u < .5) + .5 * sal), wide=.7, brow=-.3, tilt=.06 * s, nod=-.08 * sal, arms=(1.3, lerp(1.3, 2.75, sal)), blink=lt - 1.3)
        F.location, F.rotation_euler = (.42, lerp(1.0, .92, k), lerp(.35, 1.12, k)), (.05, .04 * s, -.12)
        cam((lerp(-.8, .35, ease(u)), lerp(-1.15, -.95, u), lerp(1.45, 1.25, u)), (.12, 1.2, lerp(1.08, 1.18, u)), 25, roll=lerp(.09, -.06, u))
        return {}
    return anim
