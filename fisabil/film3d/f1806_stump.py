"""FILM 18, scene 6: the stump at the bottom.

Lines: 0 B Ziad! I found a hole! and I found another! and tens of them! | 1 Z and Kulik was as glad as you; round holes filled with water | 2 B under the water the stone is hiding! take the water out! | 3 Z they dug and grew tired, until all the water had come out | (the last water goes down with a gurgle; something appears) |
4 B and what did they find at the bottom? | 5 Z they found... a stump of a tree! | 6 B a stump?! all this toil for a piece of wood? | 7 Z if a stone had fallen here, the stump would not have stayed; so this is an ordinary pool | 8 B so no hole, and no stone; the culprit struck and vanished! | 9 Z and here the strange stories began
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
from f1804_years import kulik, midges

SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "APS News 2018")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_hop)), dict(t0=w(1) - .3, f=live(s_plates)), dict(t0=w(2) - .3, f=live(s_snorkel)), dict(t0=w(3) - .3, f=live(s_chain)), dict(t0=e(3) + .1, f=live(s_gurgle)), dict(t0=w(4) - .3, f=live(s_peek)),
            dict(t0=w(5) - .3, f=live(s_stump)), dict(t0=w(6) - .3, f=live(s_toil)), dict(t0=w(7) - .3, f=live(s_proof)), dict(t0=w(8) - .3, f=live(s_empty)), dict(t0=w(9) - .3, f=live(s_tales))]


def basin(R0=1.9, dep=1.3, c=(0., 2.6), look="day", k=.85, seed=5, trees=150):
    """A round bog hole with a mossy rim. Returns h(x, y), the water (set its z)."""
    A.air(look, k)

    def h(x, y):
        r = math.hypot(x - c[0], y - c[1]) / R0
        return -dep * (1 - min(1, r) ** 3) + .16 * math.exp(-((r - 1.05) / .10) ** 2) + .07 * K.fbm(x * .9, y * .9, seed, 4)
    K.terrain("gd", A.MOSS(), (60, 60), 280, lambda a, b: h(a, b + 22), None).location = (0, 22, 0)
    w_ = R.mat("bogw", (.10, .085, .020), .04, coat=1.)
    WT = K.prim("cylinder", "wt", w_, None, loc=(c[0], c[1], -.10), radius=R0 * .985, depth=.02, vertices=100)
    A.Wood(trees, seed, (-20, 20, 7, 34), "bare", (3.4, 6), slim=1.2)
    A.Wood(40, seed + 1, (-20, 20, 6, 30), h=(1.2, 2.2))
    q = random.Random(seed)
    for i in range(70):
        a = q.uniform(0, 6.3)
        x, y = c[0] + R0 * 1.06 * math.cos(a), c[1] + R0 * 1.06 * math.sin(a)
        for j in range(4):
            K.tube("re", [(x + .02 * j, y, h(x, y)), (x + .02 * j + .02, y, h(x, y) + .2), (x + .02 * j + .07 * (j - 1.5), y, h(x, y) + q.uniform(.25, .42))], .008, A.LEAF() if i % 3 else A.WOOD(), None, [1, .8, .2])
    return h, WT


def stump(par=None, loc=(0, 0, 0), s=1.):
    E = K.empty("sj", loc, par)
    E.scale = (s,) * 3
    K.tube("sj", [(0, 0, -.1), (0, .01, .22), (.01, 0, .46)], .23, A.BARK(), E, [1.35, 1.05, 1])
    K.prim("cylinder", "sj", R.mat("spl", (.62, .36, .12), .8, bump=.6, bscale=30), E, loc=(.01, 0, .465), radius=.215, depth=.03, vertices=50)
    for r in (.05, .10, .15, .19):
        K.prim("torus", "sj", R.mat("spd", (.36, .18, .05), .8), E, loc=(.01, 0, .481), major_radius=r, minor_radius=.0035, major_segments=50)
    for i in range(7):
        a = i * .9 + .2
        K.tube("sj", [(.18 * math.cos(a), .18 * math.sin(a), .10), (.38 * math.cos(a), .38 * math.sin(a), .01), (.62 * math.cos(a + .15), .62 * math.sin(a + .15), -.05)], .070, A.BARK(), E, [1.2, .8, .3])
    return E


def s_hop(S, T):
    """I found a hole! And another! And tens! Burghi hops from the edge of one round pool to the next with little flags in his claw; the camera goes up with him: pools and pools like plates on a table."""
    A.air("day", .85)
    q = random.Random(6)
    PO = [(0., 1.7, .62), (1.55, 2.9, .75), (-1.5, 3.4, .8), (.4, 4.6, .85)]
    for _ in range(4000):
        if len(PO) > 44:
            break
        x, y, r = q.uniform(-13, 13), q.uniform(1.5, 26), q.uniform(.6, 1.6)
        if all(math.hypot(x - a, y - b) > r + c + .25 for a, b, c in PO):
            PO.append((x, y, r))

    def h(x, y):
        z = .05 * K.fbm(x * .8, y * .8, 4, 4)
        for a, b, c in PO:
            d = math.hypot(x - a, y - b) / c
            if d < 1.5:
                z += -.5 * (1 - min(1, d) ** 3) + .11 * math.exp(-((d - 1.08) / .12) ** 2)
        return z
    K.terrain("gd", A.MOSS(), (40, 40), 330, lambda a, b: h(a, b + 14), None).location = (0, 14, 0)
    for x, y, r in PO:
        K.prim("cylinder", "wt", R.mat("bogs", (.09, .13, .06), .03, coat=1.), None, loc=(x, y, -.09), radius=r * .98, depth=.02, vertices=60)
    A.Wood(80, 5, (-20, 20, 27, 48), "bare", (3.4, 6), slim=1.2)
    FG = []
    for i, (x, y, r) in enumerate(PO[:12]):
        e = K.empty("fg", (x - .1, y - r * 1.06, .08))
        K.tube("fg", [(0, 0, 0), (0, 0, .55)], .010, A.WOOD(), e)
        K.mesh("fg", [(0, 0, .55), (.24, 0, .47), (0, 0, .38)], [(0, 1, 2)], A.RUST(), e, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .006
        FG.append(e)
    b = A.burghi()
    ST = [(-.9, .95), (.0, .85), (1.35, 1.85), (-.9, 2.35), (.45, 3.5)]
    A.key(1.1, (0, 1.8, 1.2))

    def anim(t, lt, u):
        p = min(3.999, u * 4.1)
        i, f = int(p), p % 1
        k = ease(seg(f, .25, .85))
        x, y = lerp(ST[i][0], ST[i + 1][0], k), lerp(ST[i][1], ST[i + 1][1], k)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, x, y, .7 * (ST[i + 1][0] - ST[i][0]) * .6, z=.10 + .60 * math.sin(PI * k), look=(.3 * s, -.5), wide=1., brow=.1, tilt=.10 * s, arms=(2.2 + .3 * s, 2.2 - .3 * s), blink=9)
        for j, e in enumerate(FG):
            e.scale = (max(1e-3, ease(seg(u, .10 + .07 * j, .17 + .07 * j))),) * 3
            e.rotation_euler.y = .15 * math.sin(lt * 5 + j)
        cam((lerp(-1.0, .6, ease(u)), lerp(-1.7, -3.6, ease(u)), lerp(1.2, 4.6, ease(u))), (lerp(-.1, .1, u), lerp(1.4, 4.2, u), lerp(1.0, .2, u)), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_plates(S, T):
    """And Kulik was as glad as you. He kneels at the edge, measures the round pool with his walking stick; his face and the sky look back from the water; his smile gets as broad as his beard."""
    h, WT = basin(1.7, 1.0, (0, 2.5))
    WT.data.materials[0] = R.mat("bogm", (.16, .15, .05), .02, metal=.6, coat=1.)
    P = kulik((0, 0, 0), 0)
    P.sit(.30)
    HU = A.Man((1.75, 3.5, .1), -.5, coat=(.28, .15, .045), hat="ear", beard=None, skin=(.50, .27, .12))
    SK = K.tube("sk", [(0, 0, 0), (0, 0, .7), (0, 0, 1.4)], .020, A.WOOD(), None)
    RG = [K.prim("torus", "rg", R.mat("rgw", (.45, .42, .22), .1, coat=1.), None, major_radius=1, minor_radius=.005, major_segments=60) for _ in range(3)]
    A.key(1.2, (0, 2.0, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        P.E.location, P.E.rotation_euler = (-1.25, 1.65, -.28), (.10, 0, .9)
        P.look(.2, -.4, 1.1, .5)
        P.H.rotation_euler = (.22, .06 * s, .15)
        a = -.5 + 1.0 * ease(u)
        tip = Vector((-.55 + .8 * math.sin(a), 2.0 + .3 * math.cos(a), -.12))
        g = Vector((.24, -.44, 1.08))
        P.arm(1, g)
        P.arm(-1, (-.16, -.44, .92))
        bpy.context.view_layer.update()
        hh = P.E.matrix_world @ (g + Vector((0, -.03, 0)))
        A.pts(SK, [tip, tip.lerp(hh, .55), hh + (hh - tip) * .16])
        HU.look(-.6, -.2, 1)
        HU.H.rotation_euler = (.08, 0, .2 * s)
        for i, o in enumerate(RG):
            f = (lt * .7 + i / 3) % 1
            o.location, o.scale = (tip.x, tip.y, -.085), (.05 + .7 * f, .05 + .7 * f, 1 - .8 * f)
        cam((lerp(1.2, .0, ease(u)), lerp(-.8, -.4, u), lerp(1.9, 1.05, u)), (lerp(-.4, -.45, u), 2.0, lerp(.55, .75, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_snorkel(S, T):
    """Under the water the stone is hiding! Take the water out! Under water: green gold light, floating weeds; Burghi's round face behind diving goggles; he shouts bubbles; the bowler swims on the surface above him."""
    K.world((.05, .075, .02), 1)
    H_.gradient((0, 40, -20), (160, 70), [(0, (.02, .035, .008)), (.35, (.07, .10, .02)), (.55, (.20, .24, .05)), (1, (.42, .42, .12))], 1.)
    K.terrain("bd", R.mat("mud", (.13, .085, .025), 1., bump=1., bscale=7), (24, 24), 120, lambda x, y: .16 * K.fbm(x, y, 3, 4), None).location = (0, 5, 0)
    n = 70
    WS = M.sheet("ws", n, 50, lambda a, b_: (0, 0, 0), K.pbr("wsf", (.55, .55, .20), .08, coat=1., alpha=.55, emit=(.6, .56, .18), es=.35), None)
    X, Y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-1, 8, 50))
    q = random.Random(4)
    WE = []
    for i in range(46):
        x, y = q.uniform(-3.2, 3.2), q.uniform(1.9, 5)
        WE.append((K.tube("we", [(x, y, 0)] * 5, .022, A.LEAF() if i % 2 else R.mat("we2", (.30, .26, .03), .8), None, [1.3, 1.1, 1, .8, .2]), x, y, q.uniform(.7, 1.9), q.uniform(0, 6)))
    b = A.burghi()
    BW = bpy.data.objects["bow"]
    H = bpy.data.objects["b_head"]
    for s in (-1, 1):
        K.prim("torus", "gg", A.REDB(), H, loc=(s * .118, -.30, .26), rot=(PI / 2, 0, s * .12), scale=(1, 1.15, 1), major_radius=.130, minor_radius=.024, major_segments=60)
    K.tube("gg", [(-.02, -.325, .27), (.02, -.325, .27)], .022, A.REDB(), H)
    K.tube("gg", [(.16, -.30, .02), (.36, -.28, .05), (.40, -.10, .30), (.40, -.06, .95)], .026, R.mat("snk", (.62, .30, .02), .4, coat=.6), H)
    BU = W.Dots(240, (.62, .66, .34), .5, "bub")
    d = np.random.default_rng(3).random((240, 4))
    K.light("AREA", (.5, 1.2, 5), 700, (.95, 1, .42), 2.5, (0, 1.6, .8))
    K.light("AREA", (-2.4, -1.6, 1.8), 150, (1, .82, .42), 1.4, (0, 1.4, 1)).visible_glossy = False

    def anim(t, lt, u):
        sf = lambda x, y: 2.10 + .05 * np.sin(x * 2 + lt * 2) + .04 * np.sin(y * 3 + lt * 2.6)
        A.put(WS, np.column_stack([X.ravel(), Y.ravel(), sf(X, Y).ravel()]))
        for c, x, y, h, p in WE:
            A.pts(c, [(x + .16 * (j / 4) ** 1.5 * math.sin(lt * 1.6 + p + j * .6), y, h * j / 4) for j in range(5)])
        s = math.sin(lt * 2.2)
        bu(T, t, lt, b, .05 * s, 1.45, .10 * s, z=.22 + .06 * s, look=(.5 * math.sin(lt * 1.9), -.3), wide=1.1, brow=.6, tilt=.10 * s, arms=(1.7 + .5 * s, 1.7 - .5 * s), blink=9)
        bpy.context.view_layer.update()
        BW.matrix_world = Matrix.Translation((.30 + .1 * s, 1.55, float(sf(.3, 1.5)) - .03)) @ Matrix.Rotation(.12 * s, 4, "Y") @ Matrix.Scale(1., 4)
        f = (lt * .55 + d[:, 0]) % 1
        sp = np.array([.3 + .7 * (T.amp(t, "B") > .1)] * 240)
        BU.set(np.column_stack([.02 + .5 * (d[:, 1] - .5) * (.2 + f) + .05 * np.sin(f * 20 + 6 * d[:, 2]), 1.08 + .3 * (d[:, 2] - .5), 1.05 + 1.05 * f]), (.006 + .024 * d[:, 3] ** 2) * sp * (.4 + f))
        cam((lerp(.95, -.30, ease(u)), lerp(-.75, -.55, u), lerp(.85, 1.35, u)), (.03, 1.5, lerp(1.15, 1.30, u)), 22, roll=lerp(.12, -.09, u))
        return {}
    return anim


def s_chain(S, T):
    """They dug and grew tired. A chain of three men swings buckets, a hand pump squeaks, the spades fly: a ditch goes from the pool; the men get slower and slower and at the end they lie on their backs."""
    h, WT = basin(1.9, 1.2, (-.2, 3.2))
    PU = K.empty("pu", (1.25, 1.75, 0))
    V.lathe("pu", [(.13, 0), (.13, .05), (.085, .08), (.085, .85), (.12, .88), (.12, .95), (.03, 1.0), (.03, 1.12), (0, 1.12)], R.mat("pmp", (.06, .20, .09), .4, coat=.6), PU, n=40)
    K.tube("pu", [(0, -.05, .70), (0, -.30, .72), (0, -.34, .58)], .042, R.mat("pmp", (.06, .20, .09), .4, coat=.6), PU)
    HA = K.empty("ph", (0, 0, 1.05), PU)
    K.tube("pu", [(0, .12, .04), (0, -.05, .06), (.0, -.42, .16), (0, -.60, .06)], .022, A.BLACK(), HA)
    MN = [A.Man((-1.35 + .85 * i, 1.55, 0), .15 * (1 - i), coat=((.30, .16, .04), (.06, .15, .07), (.36, .12, .03))[i], hat=("cap", "ear", "cap")[i], beard=((.40, .26, .10), None, (.12, .05, .02))[i]) for i in range(3)]
    BK = []
    for i in range(3):
        o = V.lathe("bk", [(0, .0), (.10, 0), (.14, .24), (.15, .24), (.11, -.01), (0, -.01)], A.STEEL(), None, n=36)
        K.prim("cylinder", "bk", R.mat("bogw", (.10, .085, .020), .04, coat=1.), o, loc=(0, 0, .20), radius=.128, depth=.01, vertices=36)
        K.tube("bk", [(-.14, 0, .23), (-.09, 0, .38), (.09, 0, .38), (.14, 0, .23)], .008, A.BLACK(), o)
        BK.append(o)
    WD = W.Dots(500, (.34, .36, .14), .1, "wd")
    d = np.random.default_rng(3).random((500, 4))
    A.key(1.2, (0, 1.7, 1.1))
    ph = lambda u: 26 * (u - .42 * u * u)

    def anim(t, lt, u):
        p = ph(min(u, .80))
        dn = ease(seg(u, .80, .92))
        for i, P in enumerate(MN):
            a = math.sin(p + i * PI)
            fl = ease(seg(u, .78 + .04 * i, .88 + .04 * i))
            P.E.rotation_euler = (-1.42 * fl, 0, .15 * (1 - i) + .35 * a * (1 - fl))
            P.E.location = (-1.35 + .85 * i, 1.55 + .35 * fl, .14 * fl)
            hd = Vector((.26 * a, -.42, .92 + .12 * abs(a)))
            for s in (-1, 1):
                P.arm(s, (hd.x + s * .06, hd.y, hd.z) if fl < .3 else (s * .55, -.05, 1.10))
            P.look(.4 * a, -.3, lerp(.9, .1, fl), .4 + .5 * seg(u, .5, .8))
            bpy.context.view_layer.update()
            BK[i].location = P.E.matrix_world @ (hd - Vector((0, 0, .38))) if fl < .3 else (P.E.location.x + .32, 1.2, .02)
            BK[i].rotation_euler = (0, .25 * a * (1 - fl), 0) if fl < .3 else (PI / 2, 0, .5)
        HA.rotation_euler.x = .32 * math.sin(p * 1.3)
        WT.location.z = lerp(-.12, -.62, seg(u, 0, .85))
        f = (lt * 1.5 + d[:, 0]) % 1
        on = (u < .80) * max(0, math.sin(p * 1.3 + .6))
        WD.set(np.column_stack([1.25 + .05 * (d[:, 1] - .5) * (1 + 3 * f), 1.41 - .16 * f + .05 * (d[:, 2] - .5) * (1 + 3 * f), .58 - .58 * f * f]), (.010 + .014 * d[:, 3]) * on + 1e-5)
        cam((lerp(1.9, -.75, ease(u)), lerp(-1.6, -1.35, u), lerp(1.05, 1.75, u)), (lerp(.1, -.35, u), 1.8, lerp(.95, .60, ease(u))), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_gurgle(S, T):
    """The last water goes down: a whirl in the brown, narrower and narrower; plop; mud bubbles; something round and dark stands in the middle."""
    h, WT = basin(1.7, 1.15, (0, 2.3))
    WT.location = (0, 0, -30)
    n, m = 90, 40
    WS = M.sheet("ws", n, m, lambda a, b_: (0, 0, 0), R.mat("bogw", (.10, .085, .020), .04, coat=1.), None)
    A_, R_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(.0, 1, m))
    SJ = stump(None, (0, 2.3, -1.12), 1.1)
    MB = [K.prim("uv_sphere", "mb", R.mat("mudw", (.15, .09, .03), .1, coat=1.), None, segments=30, ring_count=18) for _ in range(9)]
    q = random.Random(4)
    PB = [(q.uniform(-.8, .8), 2.3 + q.uniform(-.8, .5), q.random()) for _ in MB]
    A.key(1.3, (0, 2.3, .6))

    def anim(t, lt, u):
        lv = lerp(-.35, -1.16, ease(seg(u, 0, .72)))
        k = 1 - seg(u, .5, .72)
        r = 1.72 * max(.02, 1 - min(1, -(lv + .02) / 1.15)) ** (1 / 3.)
        rr = R_ * r
        sp = A_ + 3.2 / (R_ + .25) - lt * 7
        z = lv - .20 * k * np.exp(-(R_ / .22) ** 2) + .016 * k * np.sin(3 * sp) * (R_ > .03)
        A.put(WS, np.column_stack([(rr * np.cos(A_)).ravel(), 2.3 + (rr * np.sin(A_)).ravel(), z.ravel()]))
        for o, (x, y, p) in zip(MB, PB):
            f = (lt * 1.3 + p) % 1
            s = .10 * math.sin(PI * min(1, f * 1.05)) * (u > .55)
            o.location, o.scale = (x, y, h(x, y) + .01), (s + 1e-4, s + 1e-4, s * .8 + 1e-4)
        cam((lerp(.7, -.35, ease(u)), lerp(-.3, .35, u), lerp(1.9, .95, ease(u))), (0, 2.25, lerp(-.5, -.75, u)), 23, roll=lerp(.25, -.10, ease(u)))
        return {}
    return anim


def s_peek(S, T):
    """And what did they find at the bottom? From the bottom up: against the bright sky four heads lean over the rim, one after the other; the last wears a bowler and still has the snorkel."""
    h, WT = basin(1.55, 1.5, (0, 1.6), trees=40)
    WT.location.z = -30
    P = [kulik((0, 0, 0), 0), A.Man((0, 0, 0), 0, coat=(.06, .15, .07), hat="ear", beard=None), A.Man((0, 0, 0), 0, coat=(.36, .12, .03), hat="cap", beard=(.12, .05, .02))]
    b = A.burghi()
    K.tube("gg", [(.16, -.30, .02), (.36, -.28, .05), (.40, -.10, .30), (.40, -.06, .95)], .026, R.mat("snk", (.62, .30, .02), .4, coat=.6), bpy.data.objects["b_head"])
    l = K.light("AREA", (0, .4, -.9), 140, (1, .82, .46), 1.0, (0, 2.6, 1.))
    l.visible_glossy = False

    def anim(t, lt, u):
        for i, Q in enumerate(P):
            k = ease(seg(u, .04 + .16 * i, .18 + .16 * i))
            a = (.45, -.62, 1.05)[i]
            x, y = 2.0 * math.sin(a) * .95, 1.6 + 1.75 * math.cos(a)
            Q.E.location = (x, y + .7 * (1 - k), -.42)
            Q.E.rotation_euler = (.62 * k, 0, -a * .9)
            for s in (-1, 1):
                Q.arm(s, (s * .32, -.34, .74))
            Q.look(.3 * math.sin(lt * 2 + i), -.6, 1.15, .4)
            Q.H.rotation_euler = (.28 * k, .08 * math.sin(lt * 2 + i), 0)
        k = ease(seg(u, .50, .68))
        bu(T, t, lt, b, -.05, 3.35 + .5 * (1 - k), 0, z=.05, look=(0, -.8), wide=1.1, brow=-.4, nod=.40 * k, tilt=.08 * math.sin(lt * 2), arms=(1.2, 1.2), blink=lt - 2.4)
        b.rotation_euler.x = .30 * k
        cam((lerp(-.35, .30, ease(u)), lerp(.45, .60, u), lerp(-1.12, -.85, u)), (lerp(.1, -.03, u), 2.9, lerp(1.0, 1.12, u)), 19, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_stump(S, T):
    """They found... a stump of a tree! In the wet mud, all alone, with a beam of light from above and a frog on it that says nothing."""
    h, WT = basin(1.8, 1.2, (0, 2.3), "dusk", 1.)
    WT.location.z = -30
    SJ = stump(None, (0, 2.2, -1.16), 1.25)
    fg = R.mat("frg", (.10, .26, .03), .25, coat=.8, bump=.3, bscale=30)
    F = K.empty("fr", (0, 2.12, -.56))
    BD = K.prim("uv_sphere", "fr", fg, F, loc=(0, 0, .055), scale=(.082, .10, .060), segments=40, ring_count=24)
    TH_ = K.prim("uv_sphere", "fr", R.mat("frt", (.62, .56, .18), .4, coat=.5), F, loc=(0, -.055, .035), scale=(.058, .050, .036), segments=34, ring_count=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "fr", fg, F, loc=(s * .040, -.045, .112), radius=.028, segments=24, ring_count=14)
        K.prim("uv_sphere", "fr", R.mat("owe", (.80, .42, .02), .05, coat=1.), F, loc=(s * .043, -.060, .114), radius=.022, segments=24, ring_count=14)
        K.prim("uv_sphere", "fr", A.BLACK(), F, loc=(s * .044, -.080, .114), scale=(.013, .006, .006), segments=18, ring_count=10)
        K.tube("fr", [(s * .06, .05, .04), (s * .13, .0, .055), (s * .12, .05, .0), (s * .15, -.05, .0)], .020, fg, F, [1.3, 1, .8, .7])
        K.tube("fr", [(s * .05, -.05, .03), (s * .075, -.085, .0)], .013, fg, F)
    K.light("SPOT", (.3, 1.6, 4.2), 420, (1, .84, .44), .05, (0, 2.2, -.8), None, 24, .5)
    DU = W.Dots(220, (1, .80, .40), .9, "du")
    d = np.random.default_rng(3).random((220, 4))
    K.light("AREA", (-2, 0, 1), 70, (1, .72, .34), 1.2, (0, 2.2, -.7)).visible_glossy = False

    def anim(t, lt, u):
        g = max(0, math.sin(lt * 5)) * (u > .45)
        TH_.scale = (.058 + .020 * g, .050 + .018 * g, .036 + .016 * g)
        BD.scale.z = .060 + .003 * math.sin(lt * 4)
        a = 2 * PI * d[:, 0]
        r = .75 * np.sqrt(d[:, 1])
        DU.set(np.column_stack([r * np.cos(a) + .05 * np.sin(lt + 6 * d[:, 2]), 2.2 + r * np.sin(a), -1 + (2.6 * d[:, 2] + .06 * lt) % 2.6]), .0025 + .004 * d[:, 3])
        k = ease(u)
        cam((lerp(.95, -.42, k), lerp(.35, 1.22, k), lerp(.60, -.34, k)), (0, 2.18, lerp(-.75, -.58, k)), lerp(24, 27, k), roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_toil(S, T):
    """All this toil for a piece of wood? Burghi full of mud in the pit; behind him buckets, spades, ladders, men lying about; he wrings out his tie: a frog falls out."""
    h, WT = basin(2.1, 1.0, (0, 2.6))
    WT.location.z = -30
    stump(None, (.78, 2.75, -.98), 1.)
    b = A.burghi()
    md = R.mat("mudw", (.15, .09, .03), .1, coat=1.)
    q = random.Random(3)
    for i in range(22):
        a, z_ = q.uniform(-1.4, 1.4), q.uniform(.10, .52)
        K.prim("uv_sphere", "md", md, bpy.data.objects["b_body" if i % 2 else "b_head"], loc=(.268 * math.sin(a), -.262 * math.cos(a), z_ - .08 * (i % 2 == 0) + .02), scale=(.034 * q.uniform(.6, 1.6), .012, .030 * q.uniform(.6, 1.6)), segments=16, ring_count=10)
    for x in (-.17, .17):
        K.tube("ld", [(-1.3 + x, 2.4, -1.0), (-1.55 + x, 3.6, 1.25)], .028, A.WOOD(), None)
    for i in range(8):
        f = (i + .5) / 8
        K.tube("ld", [(-1.47 - .25 * f, 2.4 + 1.2 * f, -1. + 2.25 * f), (-1.13 - .25 * f, 2.4 + 1.2 * f, -1. + 2.25 * f)], .020, A.WOOD(), None)
    MN = [A.Man((1.6 - .2 * i, 4.55 + .5 * i, .30), 2.0 + i, coat=((.30, .16, .04), (.06, .15, .07))[i], hat="cap", beard=((.40, .26, .10), None)[i]) for i in range(2)]
    for P in MN:
        P.E.rotation_euler = (-1.45, 0, P.E.rotation_euler.z)
    fg = R.mat("frg", (.10, .26, .03), .25, coat=.8, bump=.3, bscale=30)
    F = K.empty("fr", (0, 0, 0))
    K.prim("uv_sphere", "fr", fg, F, scale=(.06, .08, .045), segments=30, ring_count=18)
    for s in (-1, 1):
        K.prim("uv_sphere", "fr", R.mat("owe", (.80, .42, .02), .05, coat=1.), F, loc=(s * .034, -.045, .045), radius=.018, segments=18, ring_count=12)
        K.tube("fr", [(s * .04, .04, 0), (s * .11, .02, .02), (s * .12, .09, -.03)], .013, fg, F)
    A.key(1.2, (0, 2.3, .4))

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        bu(T, t, lt, b, -.28, 2.35, .10, z=-.98, look=(.7 * (u < .4), -.5 * (u < .4)), wide=.9, brow=1.0, tilt=.08 * s, arms=(1.9 + .3 * s, 1.9 - .3 * s), blink=lt - 1.6)
        g = (u - .50) * 3.2
        F.location = (-.28 + .55 * g, 1.90 - .15 * g, -.65 + 1.1 * g - 1.7 * g * g) if g > 0 else (0, -50, 0)
        F.rotation_euler = (0, 0, g * 3)
        cam((lerp(-.75, .40, ease(u)), lerp(.78, .88, u), lerp(.62, .30, u)), (0, 2.45, lerp(-.10, .04, u)), 21, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_proof(S, T):
    """If a stone had fallen here, the stump would not have stayed. Ziad shows it with a cake: a cherry stands on the cream, a pebble falls: the cherry is gone; next to it the other cake: the cherry still stands. An ordinary pool."""
    A.air("day", .85)
    A.ground((120, 120), 40, .06, 3)
    A.Wood(120, 5, (-18, 18, 6, 34), "bare", (3.4, 6), slim=1.2)
    K.prim("cube", "tb", A.WOOD(), None, loc=(.1, 1.2, .66), scale=(1.0, .42, .035), size=2, bevel=.012)
    for x in (-.75, .95):
        K.prim("cube", "tb", A.WOOD(), None, loc=(x, 1.2, .32), scale=(.05, .32, .32), size=2, bevel=.01)
    cr, ck = R.mat("crm", (.74, .60, .36), .5, bump=.2, bscale=14, sss=.2), R.mat("cke", (.26, .11, .035), .9, bump=.8, bscale=22)
    CK = []
    for x in (-.35, .48):
        e = K.empty("ck", (x, 1.12, .70))
        K.prim("cylinder", "ck", ck, e, loc=(0, 0, .09), radius=.26, depth=.18, vertices=70, bevel=.02)
        o = K.prim("cylinder", "ck", cr, e, loc=(0, 0, .19), radius=.275, depth=.05, vertices=70, bevel=.02)
        for i in range(12):
            a = i * PI / 6
            K.prim("uv_sphere", "ck", cr, e, loc=(.22 * math.cos(a), .22 * math.sin(a), .225), scale=(.045, .045, .035), segments=22, ring_count=14)
        c = K.empty("cy", (0, 0, .25), e)
        K.prim("uv_sphere", "cy", R.mat("chy", (.42, .012, .008), .08, coat=1.), c, radius=.045, segments=30, ring_count=18)
        K.tube("cy", [(0, 0, .03), (.02, 0, .10), (.05, 0, .15)], .005, A.LEAF(), c)
        CK.append((e, c))
    CRT = K.prim("uv_sphere", "ck", ck, CK[1][0], loc=(0, 0, .22), scale=(.13, .13, .03), segments=40, ring_count=20)
    ST = A.Rock((0, 0, 0), .085, 5, face=False)
    SP = W.Dots(160, (.72, .56, .30), .2, "sp")
    d = np.random.default_rng(3).random((160, 4))
    z = A.ziad((-.02, 1.95, 0), 0)
    b = A.burghi()
    A.key(1.2, (0, 1.4, 1.2))

    def anim(t, lt, u):
        f = seg(u, .20, .34)
        hit = f >= 1
        P = Vector((.48, 1.10, 1.72 - .78 * f * f))
        ST.E.location = P if not hit else (.48, 1.12, .925)
        CRT.scale = (.15, .15, .035) if hit else (1e-3,) * 3
        c = CK[1][1]
        g = (u - .34) * 4
        c.location = (0, 0, .25) if not hit else (.9 * g, -.35 * g, .25 + 1.3 * g - 1.9 * g * g)
        c.rotation_euler = (g * 5 * hit, g * 7 * hit, 0)
        k = np.clip(g * (.6 + d[:, 0]), 0, 1) * hit
        an = 6.283 * d[:, 1]
        SP.set(np.column_stack([.48 + (.08 + .5 * k) * np.cos(an), 1.12 + (.08 + .4 * k) * np.sin(an), .93 + .9 * k * (1 - k) * (1 + d[:, 2])]), (.003 + .007 * d[:, 3]) * (k > 0) * (k < 1) + 1e-5)
        pt = ease(seg(u, .55, .68))
        zi(T, t, z, A.grip(z, Vector((.46, 1.20, 1.80)) if f < .1 else Vector((.55, 1.35, 1.55)), -1.2, .7 * (f < .1)), A.grip(z, Vector((-.38, 1.22, lerp(1.05, 1.22, pt))), -1.4, .4) if pt > .02 else None, 1., brows=.4, yaw=.25 * pt - .2 * (1 - pt), pitch=.16, lean=.08, blink=lt - 2.5)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 1.12, 1.55, -.5, z=.05, look=(-.8, -.4), wide=.8 + .3 * hit, brow=-.4, tilt=.07 * s, arms=(1.4, 1.4), blink=lt - 1.9)
        cam((lerp(1.1, -.55, ease(u)), lerp(-1.25, -.85, u), lerp(1.65, 1.45, u)), (lerp(.25, -.02, u), 1.4, lerp(1.10, 1.12, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_empty(S, T):
    """So no hole and no stone. The culprit struck and vanished! Burghi puts his magnifying glass over his form: two boxes; he crosses both; the wind takes the form away through the poles."""
    A.air("dusk", 1.1)
    A.ground((160, 160), 45, .10, 6)
    A.Wood(130, 6, (-15, 15, 3.6, 34), "bare", (4.6, 7.2), slim=1.1)
    b = A.burghi()
    F = A.Form(.34, 60, 12)
    RK = A.Rock((0, 0, 0), .16, 7, face=False)
    HM = K.prim("torus", "hm", A.STONE(), None, major_radius=.17, minor_radius=.05, major_segments=50)
    CX = [K.empty("cx", (0, 0, 0)) for _ in (0, 1)]
    for e in CX:
        for s in (-1, 1):
            K.tube("cx", [(-.22, 0, -.22 * s), (.0, 0, .01), (.22, 0, .22 * s)], .034, A.REDB(), e, [.5, 1, .5])
    PF = W.Dots(300, (.55, .40, .20), .2, "pf")
    d = np.random.default_rng(3).random((300, 4))
    A.key(1.2, (0, 1.3, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        g = seg(u, .62, 1)
        bu(T, t, lt, b, -.05, 1.45, .1 + .5 * g, z=.05, look=(-.6 + 1.2 * (u > .22) - .6 * (u > .42), .3 * (u < .5)), wide=.6 + .5 * (u > .55), brow=.8 - 1.4 * (u > .55), tilt=.07 * s, arms=(2.0 - .5 * g, 2.0 + .4 * g), blink=lt - 2.6)
        for i, (o, x) in enumerate(((HM, -.72), (RK.E, .72))):
            p = ease(seg(u, .04 + .18 * i, .12 + .18 * i))
            q_ = seg(u, .52, .60)
            r = p * (1 - ease(q_))
            o.scale = ((.16 if i else 1) * r + 1e-4,) * 3
            o.location = (x, 1.15, 1.55 + .03 * math.sin(lt * 3 + i))
            o.rotation_euler = (PI / 2 * (1 - i) - .5, 0, lt * .6)
            CX[i].location = (x, .92, 1.55)
            CX[i].scale = (ease(seg(u, .13 + .18 * i, .18 + .18 * i)) * (1 - ease(q_)) + 1e-4,) * 3
        k = np.clip((u - .54) * 4 * (.5 + d[:, 0]), 0, 1)
        an = 6.283 * d[:, 1]
        sd = np.where(d[:, 2] < .5, -.72, .72)
        PF.set(np.column_stack([sd + .42 * k * np.cos(an), 1.15 + .2 * k * d[:, 3], 1.55 + .42 * k * np.sin(an)]), (.012 + .022 * d[:, 3]) * (k > 0) * (1 - k) + 1e-5)
        x0 = Vector((lerp(-.1, 1.6, g), lerp(1.02, 3.6, g), lerp(1.02, 2.6, g)))
        F.set(lambda q: (x0 + Vector((.55 * q * (.2 + g) + .06 * math.sin(q * 7 + lt * 5) * g, .5 * q * g, -.9 * q * (1 - g) + .14 * math.sin(q * 6 - lt * 6) * g)), Vector((1, .15, .3 * g))), Vector((0, -.005, 0)))
        cam((lerp(.85, -.50, ease(u)), lerp(-1.55, -1.35, u), lerp(1.15, 1.45, u)), (.02, 1.4, lerp(1.22, 1.35, u)), 23, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_tales(S, T):
    """And here the strange stories began. Night, camp fire; Ziad tells; the smoke takes shapes above the fire: a flying disc, a comet, a cloud with eyes; Burghi sits with his blanket pulled to his nose."""
    A.air("night", 1.2)
    A.ground((90, 90), 30, .10, 3)
    A.Wood(110, 3, (-16, 16, 4.6, 28), "bare", (4, 7), slim=1.2)
    q = np.random.default_rng(3).random((1500, 4))
    FI = W.Dots(900, (1, .36, .03), 1.6, "fi")
    for i in range(5):
        a = i * 1.26
        K.tube("fw", [(.3 * math.cos(a), 1.5 + .3 * math.sin(a), .05), (0, 1.5, .28)], .05, A.BARK(), None)
    l = K.light("POINT", (0, 1.2, .8), 130, (1, .50, .13), .15)
    SM = W.Dots(1500, (.40, .46, .26), .35, "sm")
    th = 2 * PI * q[:, 0]
    r = np.sqrt(q[:, 1])
    disc = np.column_stack([np.where(q[:, 2] < .7, .62 * r * np.cos(th), .26 * r * np.cos(th)), np.where(q[:, 2] < .7, .07 * r * np.sin(th), .06 + .22 * np.abs(r * np.sin(th)))])
    com = np.where((q[:, 2] < .4)[:, None], np.column_stack([-.34 + .20 * r * np.cos(th), -.10 + .20 * r * np.sin(th)]), np.column_stack([-.3 + .95 * q[:, 1], -.10 + .42 * q[:, 1] + .30 * (q[:, 0] - .5) * (.6 + q[:, 1])]))
    cc = np.array([(-.32, 0, .22), (0, .10, .28), (.32, 0, .22), (.0, -.10, .24)])
    ci = (q[:, 2] * 4).astype(int)
    clo = np.column_stack([cc[ci, 0] + cc[ci, 2] * r * np.cos(th), cc[ci, 1] + cc[ci, 2] * r * np.sin(th)])
    for x0 in (-.13, .13):
        clo[np.hypot(clo[:, 0] - x0, clo[:, 1] - .06) < .075] = (0, -.28)
    SH = [disc, com, clo]
    z = A.ziad((-1.0, 1.75, 0), .55)
    b = A.burghi()
    K.prim("uv_sphere", "bl", R.mat("blk", (.44, .12, .018), 1., bump=1., bscale=26), None, loc=(1.0, 1.72, .52), scale=(.40, .36, .60), segments=60, ring_count=30)
    A.key(.45, (0, 1.6, 1.2))

    def anim(t, lt, u):
        f = (lt * 1.1 + q[:900, 0]) % 1
        FI.set(np.column_stack([.36 * (q[:900, 1] - .5) * (1 - f) + .04 * np.sin(lt * 9 + f * 8), 1.5 + .36 * (q[:900, 2] - .5) * (1 - f), .15 + .8 * f * (.5 + q[:900, 3])]), .024 * (1 - f) ** 1.2 * (.4 + q[:900, 3]) + 1e-5)
        l.data.energy = 130 * (1 + .2 * math.sin(lt * 12) * math.sin(lt * 7))
        p = min(2.999, u * 3.0)
        i, g = int(p), p % 1
        a = SH[i]
        k = ease(seg(g, 0, .30)) if i else ease(seg(g, 0, .45))
        pv = SH[i - 1] if i else np.column_stack([.1 * (q[:, 0] - .5), -1.0 + 1.2 * q[:, 3]])
        sw = math.sin(PI * k) * .25
        X = pv + (a - pv) * k + sw * (q[:, 2:4] - .5)
        SM.set(np.column_stack([.02 + X[:, 0] + .02 * np.sin(lt * 3 + 9 * q[:, 1]), 1.75 + .10 * (q[:, 3] - .5), 2.02 + X[:, 1] + .02 * np.cos(lt * 2.4 + 8 * q[:, 0])]), .005 + .010 * q[:, 3])
        s = math.sin(lt * 3)
        zi(T, t, z, (.40, -.40, 1.46 - .08 * s, -1.9, .1), (-.36, -.44, 1.42 + .08 * s, -1.9, .1), 1., brows=.8, yaw=.1, pitch=-.12, blink=lt - 1.9)
        bu(T, t, lt, b, 1.0, 1.60, -.45, z=.16 - .08 * u, look=(-.6, .7), wide=1.15, brow=-.9, tilt=.04 * math.sin(lt * 22), arms=(.4, .4), blink=9)
        cam((lerp(-.75, .55, ease(u)), lerp(-2.1, -1.75, u), lerp(1.0, 1.35, u)), (.0, 1.6, lerp(1.32, 1.50, u)), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim
