"""FILM 16, scene 10: who is he?

Lines: 0 B we must know first who he is! | 1 Z the scientists have more than one idea | 2 B is his voice broken? | 3 Z perhaps he was born different from the others | 4 Z and perhaps his mother was of one kind and his father of another | 5 B a wedding between two kinds of whales?! does this happen? |
6 Z yes! the blue whale and the fin whale | 7 Z and they examined thirty-one blue whales in the north Atlantic... | 8 B and what did they find? | 9 Z in every one of them a trace of the other kind! | 10 B then perhaps he sings with two accents!
"""
import math
import random

try:
    import bpy
    import cast as C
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 4, "Woods Hole 2005"), (6, 9, "Live Science 2024")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_board)), dict(t0=w(1) - .3, f=live(s_masks)), dict(t0=w(2) - .3, f=live(s_repair)), dict(t0=w(3) - .3, f=live(s_duck)), dict(t0=w(4) - .3, f=live(s_book)), dict(t0=w(5) - .3, f=live(s_wedding)), dict(t0=w(6) - .3, f=live(s_pair)),
            dict(t0=w(7) - .3, f=live(s_doctor)), dict(t0=w(8) - .3, f=live(s_glass)), dict(t0=w(9) - .3, f=live(s_mosaic)), dict(t0=w(10) - .3, f=live(s_duet))]


def paper(col, i=0):
    return R.mat("ppr%d" % i, col, .85, bump=.15, bscale=30)


OUT = [(-1., .02), (-.93, .10), (-.70, .17), (-.35, .20), (0, .19), (.30, .14), (.42, .20), (.46, .12), (.66, .07), (.80, .05), (.93, .20), (1.02, .22), (.90, .02), (1.0, -.12), (.92, -.12), (.78, -.01), (.5, -.05), (.2, -.11), (-.1, -.17), (-.28, -.18), (-.36, -.32), (-.46, -.30), (-.45, -.17), (-.75, -.13), (-.95, -.06)]


def cut(par, s=1., m=None, th=.02, loc=(0, 0, 0)):
    """A whale cut out of card, 2 long at s = 1, nose at -x, in the xz plane."""
    n = len(OUT)
    P = []
    for i in range(n):
        a, b = OUT[i], OUT[(i + 1) % n]
        P += [(a[0], a[1]), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)]
    o = K.mesh("cut", [(x * s, 0, z * s) for x, z in P], [tuple(range(len(P)))], m or paper((.10, .30, .22)), par, loc=loc, smooth=False)
    o.modifiers.new("t", "SOLIDIFY").thickness = th
    return o


def s_board(S, T):
    """We must know first who he is! A detective's cork board; a red thread from pin to pin: the lighthouse, a map, a tin of beans, a fish; in the middle a black whale of card with a big question mark; Burghi with a magnifier runs along the thread."""
    tk = D.studio(seed=10, sign=False, bench=False)
    BR = K.empty("brd", (0, 1.0, 1.42))
    K.prim("cube", "br", R.mat("crk", (.42, .25, .09), 1., bump=.9, bscale=40, col2=(.30, .17, .06), cscale=14), BR, scale=(1.42, .03, .82), size=2)
    for x, z, sx, sz in ((0, .84, 1.50, .045), (0, -.84, 1.50, .045), (-1.46, 0, .045, .80), (1.46, 0, .045, .80)):
        K.prim("cube", "br", D.WOOD(), BR, loc=(x, -.03 - .004 * (sx > 1), z), scale=(sx, .05, sz), size=2, bevel=.012)
    cut(BR, .42, paper((.020, .030, .022), 1), .012, (0, -.05, .02))
    QM = K.empty("qm", (0, -.075, .02), BR)
    gd = K.pbr("qmg", (.95, .55, .08), .3, emit=(1, .46, .05), es=.8)
    K.tube("qm", [(.09, 0, .12), (.06, 0, .20), (-.04, 0, .21), (-.09, 0, .13), (-.03, 0, .05), (0, 0, .0), (0, 0, -.06)], .020, gd, QM)
    K.prim("uv_sphere", "qm", gd, QM, loc=(0, 0, -.13), radius=.026, segments=20, ring_count=12)
    PT = [(-1.05, .45), (-.95, -.40), (-.35, -.52), (.45, .50), (1.05, .35), (.95, -.42), (0, .16)]
    q = random.Random(4)
    cs = [(.72, .64, .42), (.12, .34, .18), (.62, .38, .06)]
    for i, (x, z) in enumerate(PT[:6]):
        e = K.empty("pc", (x, -.045, z), BR)
        e.rotation_euler.y = q.uniform(-.15, .15)
        K.prim("cube", "pc", paper((.80, .74, .52), 5), e, scale=(.24, .004, .19), size=2)
        K.prim("cube", "pc", paper(cs[i % 3], 6 + i % 3), e, loc=(0, -.006, .02), scale=(.20, .003, .13), size=2)
        ink = R.mat("pik", (.05, .04, .02), .8)
        if i == 0:
            K.mesh("pc", [(-.05, 0, -.09), (.05, 0, -.09), (.03, 0, .06), (-.03, 0, .06)], [(0, 1, 2, 3)], ink, e, loc=(0, -.011, .02), smooth=False)
            K.prim("uv_sphere", "pc", gd, e, loc=(0, -.012, .10), scale=(.03, .004, .025), segments=20, ring_count=10)
        elif i == 1:
            K.tube("pc", [(-.15, -.012, -.03), (-.06, -.012, .07), (.02, -.012, -.01), (.09, -.012, .08), (.15, -.012, .02)], .006, gd, e)
        elif i == 2:
            for k, c in enumerate((ink, D.REDB(), ink)):
                K.prim("cube", "pc", c, e, loc=(0, -.012, -.04 + .055 * k), scale=(.055, .003, .026), size=2)
        elif i == 3:
            cut(e, .15, ink, .004, (0, -.012, .02))
        elif i == 4:
            for k in range(3):
                K.prim("torus", "pc", ink, e, loc=(0, -.012, .02), rot=(PI / 2, 0, 0), major_radius=.03 + .035 * k, minor_radius=.004, major_segments=40)
        else:
            for k in range(6):
                K.prim("cube", "pc", ink, e, loc=(-.14 + .056 * k, -.012, .02), scale=(.010, .002, (.03, .06, .11, .05, .09, .02)[k]), size=2)
    rd = R.mat("thr", (.60, .045, .02), .8)
    for i, (x, z) in enumerate(PT[:6]):
        K.prim("uv_sphere", "pn", D.REDB(), BR, loc=(x, -.075, z + .15), radius=.022, segments=18, ring_count=12)
        x2, z2 = PT[(i + 1) % 6]
        K.tube("th", [(x, -.075, z + .15), ((x + x2) / 2, -.075, (z + z2) / 2 + .11), (x2, -.075, z2 + .15)], .006, rd, BR)
    b = D.burghi()
    MG = K.empty("mag", (0, 0, 0))
    K.prim("torus", "mg", D.BRASS(), MG, loc=(0, 0, .22), rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.014, major_segments=60)
    K.tube("mg", [(0, 0, .09), (0, 0, -.12)], .017, D.LEATH(), MG)
    K.prim("uv_sphere", "mg", K.pbr("mgl", (.8, 1, .85), .02, coat=1., alpha=.10), MG, loc=(0, 0, .22), scale=(.125, .015, .125), segments=50, ring_count=20)

    def anim(t, lt, u):
        tk(t)
        x = lerp(-.95, .62, ease(u))
        bu(T, t, lt, b, x, .30, lerp(2.2, .35, ease(seg(u, .45, .8))), z=.02, look=(.4, .3), wide=.7, brow=-.3, tilt=.06 * math.sin(lt * 3), arms=(1.3, 1.95), blink=lt - 1.2)
        R.hold(b, MG, 1, (0, 0, .04), (0, .15 * math.sin(lt * 4), 0))
        QM.scale = (1 + .12 * math.sin(lt * 5),) * 3
        cam((lerp(.5, -.35, ease(u)), lerp(-2.3, -1.9, u), lerp(1.7, 1.42, u)), (lerp(-.25, .12, u), .8, 1.40), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_masks(S, T):
    """The scientists have more than one idea. In the dark five whales of card hang in a row under lamps, like in an identity parade; the lamps go on one by one; on each another riddle: a scarf, a crutch, two colours, spectacles, a crown."""
    K.world((.014, .022, .016), 1)
    K.prim("cube", "wl", R.mat("pwl", (.13, .22, .11), .9, bump=.2, bscale=3), None, loc=(0, 2.4, 1.8), scale=(6, .05, 2.4), size=2)
    for i in range(6):
        K.prim("cube", "wl", R.mat("pln", (.60, .50, .24), .9), None, loc=(0, 2.34, .55 + .42 * i), scale=(6, .004, .010), size=2)
    K.prim("cube", "wl", D.WOOD(), None, loc=(0, 1, -.05), scale=(6, 3, .05), size=2)
    CO = [(.10, .30, .24), (.52, .30, .06), (.12, .26, .10), (.42, .14, .03), (.55, .48, .25)]
    WH, LP = [], []
    for i in range(5):
        x = -2.7 + 1.35 * i
        e = K.empty("ph", (x, 1.3, 2.6))
        for s in (-.32, .32):
            K.tube("ph", [(s, 0, 0), (s, 0, -1.22)], .004, D.BLACK(), e)
        cut(e, .60, paper(CO[i], i), .02, (0, 0, -1.35))
        K.prim("uv_sphere", "ph", D.CREAM(), e, loc=(-.42, -.02, -1.32), scale=(.035, .008, .035), segments=20, ring_count=10)
        K.prim("uv_sphere", "ph", D.BLACK(), e, loc=(-.425, -.03, -1.32), scale=(.018, .006, .018), segments=16, ring_count=8)
        if i == 0:
            K.tube("ph", [(-.30, -.03, -1.23), (-.32, -.04, -1.35), (-.28, -.03, -1.47)], .035, D.REDB(), e)
            K.tube("ph", [(-.29, -.05, -1.42), (-.22, -.06, -1.62)], .030, D.REDB(), e)
        elif i == 1:
            K.tube("ph", [(-.05, -.04, -1.42), (-.05, -.04, -2.1)], .018, D.WOOD(), e)
            K.tube("ph", [(-.14, -.04, -1.42), (.04, -.04, -1.42)], .024, D.WOOD(), e)
        elif i == 2:
            K.mesh("ph", [(x_ * .6, 0, z * .6) for x_, z in OUT if x_ <= .05 and z <= .21], [tuple(range(len([1 for x_, z in OUT if x_ <= .05 and z <= .21])))], paper((.62, .40, .08), 9), e, loc=(0, -.014, -1.35), smooth=False)
            K.prim("uv_sphere", "ph", D.BLACK(), e, loc=(-.425, -.03, -1.32), scale=(.022, .006, .022), segments=16, ring_count=8)
        elif i == 3:
            for s in (-.05, .05):
                K.prim("torus", "ph", D.BRASS(), e, loc=(-.42 + s, -.04, -1.32), rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.007, major_segments=30)
        else:
            K.mesh("ph", [(-.12, 0, 0), (.12, 0, 0), (.15, 0, .14), (.06, 0, .07), (0, 0, .17), (-.06, 0, .07), (-.15, 0, .14)], [(0, 1, 2, 3, 4, 5, 6)], D.BRASS(), e, loc=(-.42, -.01, -1.26), smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
        WH.append(e)
        l = K.light("SPOT", (x, -.6, 3.4), 0, (1, .80, .48), .06, (x, 1.4, 1.1))
        l.data.spot_size, l.data.spot_blend = .62, .35
        l.visible_glossy = False
        LP.append(l)
    z = D.ziad((.1, .3, 0), .2)
    K.light("AREA", (-2.4, -2.4, 2.4), 95, (.45, 1, .70), 1.4, (0, .5, 1.1)).visible_glossy = False
    K.light("AREA", (2.2, -1.8, 2.0), 80, (1, .70, .34), 1., (0, .4, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        for i, (e, l) in enumerate(zip(WH, LP)):
            k = seg(u, .10 + .14 * i, .13 + .14 * i)
            l.data.energy = 900 * k * (1 if k == 1 else .4 + .6 * math.sin(lt * 60))
            e.rotation_euler.y = .05 * math.sin(lt * 1.6 + i)
            e.rotation_euler.z = .22 * math.sin(lt * 1.1 + i * 1.7)
        x = lerp(-1.3, 1.4, ease(u))
        zi(T, t, z, (.42, -.30, 1.38, -1.4, .4), None, 1., brows=.4, yaw=lerp(.5, -.3, u), blink=lt - 1.3)
        z.location.x = x
        cam((x + lerp(-1.2, .5, u), lerp(-3.2, -2.9, u), lerp(1.2, 1.5, u)), (x * .8, 1, 1.30), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_repair(S, T):
    """Is his voice broken? On the work bench lies the gold wave itself, a long bent wire of light; Burghi with a welding mask tries to beat it straight with a small hammer; it jumps back into its shape every time: boing."""
    tk = D.studio(seed=10, sign=False)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    V.lathe("msk", [(.36, 0), (.40, .10), (.41, .30), (.36, .44), (.20, .50), (0, .51)], R.mat("mskm", (.06, .26, .14), .35, .3, coat=.8), H, n=60).location = (0, 0, .34)
    VO = D.Voice(260)
    a = np.linspace(0, 1, 200)
    HM = K.empty("ham", (0, 0, 0))
    K.tube("hm", [(0, 0, -.06), (0, 0, .34)], .016, D.WOOD(), HM)
    K.prim("cylinder", "hm", D.STEEL(), HM, loc=(0, 0, .34), rot=(0, PI / 2, 0), radius=.045, depth=.17, vertices=30, bevel=.01)
    VS = K.empty("vis", (-.72, -.12, .83))
    K.prim("cube", "vi", D.STEEL(), VS, loc=(0, 0, .06), scale=(.05, .07, .07), size=2, bevel=.012)
    SP = W.Dots(50, (1, .60, .14), 3., "spk")
    q = np.random.default_rng(3).normal(0, 1, (50, 3))

    def anim(t, lt, u):
        tk(t, .1, .2)
        r = 2.6
        ph = (lt * r) % 1
        hit = math.exp(-ph * 5)
        dn = ph < .12 or ph > .80
        am = .085 * (1 - .85 * hit * math.cos(ph * 40))
        VO.set(np.column_stack([lerp(-.72, .62, a), -.14 + 0 * a, .93 + 0 * a]), t, abs(am), .020, 1., 26, 3)
        w = (1 - math.cos(2 * PI * ph)) / 2
        bu(T, t, lt, b, .28, .48, -.05, z=.02, look=(-.4, -.8), wide=.5, brow=-.4, nod=.14 - .05 * w, tilt=.05, arms=(1.4, 1.35 + .75 * w), blink=9)
        HM.location = (.02, -.10, 1.02 + .26 * w)
        HM.rotation_euler = (0, -1.45 + .75 * w, .5)
        f = ph / r
        c = np.array([-.28, -.15, .96])
        SP.set(c + q * (.9, .5, .6) * f * 2.2 + np.array([0, 0, 1.4]) * f - np.array([0, 0, 4.9]) * f * f, .009 * (ph < .85) * (1 - ph))
        cam((lerp(.75, -.45, ease(u)), lerp(-2.1, -1.8, u), lerp(1.55, 1.28, u)), (-.02, .1, 1.10), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_duck(S, T):
    """Perhaps he was born different from the others. In a green lagoon swims a file of small round whales, all humming green rings; the last one hums a gold one; all stop, turn round and look at him; he shrugs his fins."""
    tk = D.deep(1.2, "jade", 200, ((-7, 7), (-3, 10), (-3, 5)))
    D.key(2.8, (0, 1.2, .2))
    WH = [D.Whale(.118, D.BLUE, i + 1, (0, 0, 0), 0) for i in range(5)] + [D.Whale(.135, D.MIXED, 9, (0, 0, 0), 0)]
    gr = [(K.prim("torus", "rg", K.pbr("dg%d" % i, (.25, 1, .45) if i < 10 else (1, .46, .05), .4, emit=(.15, .9, .35) if i < 10 else (1, .46, .05), es=.7 if i < 10 else 1.6), None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.030, major_segments=50), i) for i in range(13)]

    def anim(t, lt, u):
        tk(t)
        st = ease(seg(u, .42, .55))
        go = lerp(0, 1.2, min(u / .5, 1) - .25 * min(u / .5, 1) ** 2)
        for i, w in enumerate(WH):
            x = -2.6 + 1.30 * i - go * .55 + (.30 if i == 5 else 0)
            y = 1.2 + .30 * math.sin(i * 1.4)
            w.E.location = (x, y, .12 * math.sin(lt * 2 - i * .8) + (.0 if i < 5 else -.12))
            w.E.rotation_euler = (0, .10 * math.cos(lt * 2 - i * .8) * (1 - st), (PI - .55) * st * (1 if i < 5 else 0) + (-.25 * st if i == 5 else 0))
            w.bend(lt * 5 - i, .35 * (1 - .6 * st))
            w.look(.3, 0, 0 if i < 5 else (1 if 0 < lt - 2.4 < .15 else .1), .5 * st)
        for r, i in gr:
            k = i // 2 if i < 10 else 5
            f = (lt * 1.1 + (i % 2) * .5 + (i // 10) * i * .33) % 1
            w = WH[k].E.location
            r.location = (w.x - 1.45 * (.118 if k < 5 else .135) * 3.7 - .30 * f, w.y, w.z)
            s = (.05 + .15 * f) * (1 if k == 5 else 1 - st) + 1e-4
            r.scale = (s, s, s)
        cam((lerp(-1.6, 1.9, ease(u)), lerp(-3.9, -3.3, u), lerp(.8, .4, u)), (lerp(-.5, 1.2, ease(u)), 1.2, 0), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_book(S, T):
    """And perhaps his mother was of one kind, and his father of another. A pop-up book opens: from the left page rises a large green paper whale, from the right page a slim ochre one; between them on the fold a small one that is half and half."""
    tk = D.studio(seed=10, sign=False)
    BK = K.empty("bok", (0, -.05, .85))
    pg, cv = paper((.80, .72, .48), 20), D.LEATH()
    PG = []
    for s in (-1, 1):
        h = K.empty("bh", (0, 0, 0), BK)
        K.prim("cube", "bo", cv, h, loc=(s * .52, 0, 0), scale=(.54, .42, .012), size=2, bevel=.008)
        K.prim("cube", "bo", pg, h, loc=(s * .50, 0, .022), scale=(.49, .39, .012), size=2, bevel=.006)
        for i in range(3):
            K.tube("bo", [(s * (.06 + .11 * k), -.33 + .10 * i, .037 + .010 * math.sin(k * 2.5 + i)) for k in range(9)], .006, paper((.10, .34, .20), 21), h)
        PG.append((h, s))
    A_, B_, C_ = (K.empty("pp", p, BK) for p in ((-.46, .10, .04), (.46, .10, .04), (0, -.10, .04)))
    cut(A_, .44, paper((.10, .32, .26), 22), .014, (0, 0, .28))
    cut(B_, .38, paper((.60, .36, .06), 23), .014, (0, 0, .27)).scale.x = -1
    cut(C_, .20, paper((.10, .32, .26), 22), .012, (0, 0, .16))
    lf = [(x, z) for x, z in OUT if x > .0]
    K.mesh("pp", [(x * .20, 0, z * .20) for x, z in [(.0, .19)] + lf + [(.0, -.14)]], [tuple(range(len(lf) + 2))], paper((.60, .36, .06), 23), C_, loc=(0, -.010, .16), smooth=False)
    for e, x, s in ((A_, -.33, 1), (B_, .285, 1), (C_, -.14, .7)):
        z_ = .30 if e is not C_ else .17
        K.prim("uv_sphere", "pp", D.CREAM(), e, loc=(x, -.018, z_), scale=(.024 * s, .005, .024 * s), segments=18, ring_count=10)
        K.prim("uv_sphere", "pp", D.BLACK(), e, loc=(x, -.024, z_), scale=(.012 * s, .005, .012 * s), segments=14, ring_count=8)
        for k in (-1, 1):
            K.mesh("pp", [(k * .12 * s - .02, 0, 0), (k * .12 * s + .02, 0, 0), (k * .12 * s + .02, 0, .22 * s), (k * .12 * s - .02, 0, .22 * s)], [(0, 1, 2, 3)], pg, e, loc=(0, .03, 0), smooth=False)
    HT = K.empty("hrt", (0, -.05, .62), BK)
    K.mesh("hr", [(.16 * math.sin(a) ** 3 * .8, 0, .010 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * .75) for a in np.linspace(0, 2 * PI, 41)[:-1]], [tuple(range(40))], D.REDB(), HT, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .02
    b = D.burghi()

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .02, .28))
        for h, s in PG:
            h.rotation_euler.y = -s * lerp(1.45, .06, k)
        for e, a, b_ in ((A_, .22, .40), (B_, .40, .58), (C_, .64, .80)):
            q = seg(u, a, b_)
            e.rotation_euler.x = lerp(1.5, 0, min(1, q * 1.3)) + .18 * math.sin(q * 14) * (1 - q)
            e.scale = (1, 1, max(.02, min(1, q * 2)))
        A_.rotation_euler.z, B_.rotation_euler.z = .10 * math.sin(lt * 2), -.10 * math.sin(lt * 2)
        q = seg(u, .80, .90)
        HT.scale = (max(1e-3, q * (1 + .12 * math.sin(lt * 9))),) * 3
        bu(T, t, lt, b, .0, .62, 0, z=.02, look=(lerp(-.6, .5, seg(u, .3, .6)), -.5), wide=.6 + .3 * k, brow=.6, nod=.08, tilt=.05 * math.sin(lt * 2), arms=(1.2, 1.2), blink=lt - 1.4)
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.0, -1.75, u), lerp(1.75, 1.42, u)), (0, .05, 1.12), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wedding(S, T):
    """A wedding between two kinds of whales?! Does this happen? Under water an arch of corals and shells, lanterns; the bride a blue whale with a veil as long as a street, the groom slim in a bow tie; in front Burghi as the photographer with a flash; rice of bubbles."""
    tk = D.deep(1.25, "jade", 200, ((-8, 8), (-3, 12), (-2, 6)))
    K.terrain("bed", R.mat("bed", (.26, .24, .12), .95, bump=.5, bscale=3, col2=(.14, .18, .08), cscale=.6), (50, 40), 110, lambda x, y: -1.9 + .4 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 8, 0)
    H1, H2 = D.Whale(.42, D.BLUE, 1, (-1.75, 5.2, .55), PI / 2 + .75), D.Whale(.36, D.FIN, 2, (1.75, 5.0, .5), PI / 2 - .75)
    q = random.Random(4)
    cm = [R.mat("cor%d" % i, c, .7, bump=.7, bscale=16) for i, c in enumerate(((.60, .16, .03), (.72, .44, .06), (.10, .40, .18), (.74, .66, .42)))]
    for i in range(64):
        a = PI * i / 63
        x, z = 3.4 * math.cos(a), -1.7 + 4.2 * math.sin(a)
        L.blob(None, (x + q.uniform(-.1, .1), 7.6 + q.uniform(-.2, .2), z), q.uniform(.22, .36), cm[q.randrange(4)], i, .9, .4, 3)
        if i % 5 == 2:
            K.prim("uv_sphere", "ln", D.AMBER(2.4), None, loc=(x * .90, 7.1, z * .92), scale=(.10, .10, .13), segments=24, ring_count=14)
    vm = K.pbr("vei", (.86, .82, .62), .8, alpha=.50, sss=.3)
    n, m = 16, 24
    VE = K.mesh("vei", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], vm, H1.E)
    I_, J_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    for i in range(9):
        a = lerp(-1.1, 1.1, i / 8)
        K.prim("uv_sphere", "crn", cm[3] if i % 2 else D.AMBER(1.), H1.E, loc=(-4.3 + .1 * abs(a), .75 * math.sin(a), .62 * math.cos(a) + .12), radius=.13, segments=20, ring_count=12)
    BT = K.empty("bt", (-4.7, 0, -.95), H2.E)
    for s in (-1, 1):
        K.prim("cone", "bt", D.REDB(), BT, loc=(0, s * .34, 0), rot=(s * PI / 2, 0, 0), radius1=.30, radius2=.05, depth=.62, vertices=24).scale.x = .4
    K.prim("uv_sphere", "bt", D.REDB(), BT, radius=.12, segments=20, ring_count=12)
    b = D.burghi()
    CA = K.empty("cam", (0, 0, 0))
    K.prim("cube", "ca", D.LEATH(), CA, scale=(.15, .10, .11), size=2, bevel=.02)
    K.prim("cylinder", "ca", D.BRASS(), CA, loc=(0, .14, 0), rot=(PI / 2, 0, 0), radius=.07, depth=.12, vertices=40)
    V.lathe("ca", [(.02, 0), (.13, .05), (.14, .05), (.02, -.01)], D.STEEL(), CA, n=40).location = (.17, .02, .16)
    FL = K.light("POINT", (0, 1.4, .8), 0, (1, .90, .68), .1)
    FL.visible_glossy = False
    K.light("AREA", (-4, -2, 5), 700, (1, .82, .50), 3, (0, 5, .3)).visible_glossy = False
    K.light("AREA", (5, 0, 5), 480, (.45, 1, .70), 3, (0, 5, .3)).visible_glossy = False
    BB = W.Dots(160, (1, .88, .58), .7, "ric")
    A = np.random.default_rng(3).random((160, 4))

    def anim(t, lt, u):
        tk(t)
        for i, H in enumerate((H1, H2)):
            H.bend(lt * 1.6 + i, .15)
            H.look(.2, 0, .15)
            H.E.location.z = (.55, .5)[i] + .08 * math.sin(lt * 1.4 + i * 2)
        X = -4.0 + 9.0 * J_
        VE.data.vertices.foreach_set("co", np.column_stack([X.ravel(), (I_ * (.85 + 1.2 * J_)).ravel(), (.95 - .35 * I_ ** 2 + .25 * np.sin(J_ * 7 - lt * 2 + I_) * J_ + .3 * J_).ravel()]).astype(np.float32).ravel())
        VE.data.update()
        f = (lt * .28 + A[:, 0]) % 1
        BB.set(np.column_stack([4.5 * (A[:, 1] - .5), 3 + 3 * A[:, 2], 3.6 - 5 * f + .2 * np.sin(f * 12 + A[:, 3] * 6)]), .022 + .025 * A[:, 3])
        fl = max(math.exp(-max(0, lt - c) * 9) if lt > c else 0 for c in (.9, 2.1, 3.3))
        FL.data.energy = 260 * fl
        s = math.sin(lt * 4)
        bu(T, t, lt, b, .15 + .15 * s, .2, PI - .25 + .35 * seg(u, .45, .6) * 2.2, z=-1.35 + .05 * abs(s), look=(.2, .4), wide=.9, brow=.9, tilt=.10 * s, arms=(1.7, 1.7), blink=9)
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        CA.location = M @ Vector((-.12, -.62, .18))
        CA.rotation_euler = (0, 0, b.rotation_euler.z + PI)
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-3.4, -2.8, u), lerp(-.2, .6, u)), (0, 4, lerp(.35, .55, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_pair(S, T):
    """Yes! The blue whale, and the fin whale. Seen from above and beside: two giants close together, one broad and stone-green with spots like rain, one slim and dark with a light lower jaw; between them, for scale, Ziad in a diver's bell."""
    tk = D.deep(1.2, "green", 240, ((-9, 9), (-4, 14), (-6, 6)))
    A_, B_ = D.Whale(.86, D.BLUE, 1, (0, 0, 0), 0), D.Whale(.74, D.FIN, 2, (0, 0, 0), 0)
    z = D.ziad((0, 0, 0), .5)
    GH = K.prim("uv_sphere", "hel", K.pbr("hel", (.7, 1, .85), .03, coat=.4, alpha=.03), None, radius=.24, segments=60, ring_count=36)
    K.light("AREA", (-4, -5, 6), 1500, (1, .84, .52), 3, (0, 4, 0)).visible_glossy = False
    K.light("AREA", (6, -2, 3), 700, (.45, 1, .72), 3, (0, 4, 0)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        r = .10 * math.sin(lt * .9)
        A_.E.location, A_.E.rotation_euler = (lerp(1.2, .4, u), 6.8, 1.35 + .1 * math.sin(lt)), (r + .25, .03, .06)
        B_.E.location, B_.E.rotation_euler = (lerp(.2, -.5, u), 4.6, -1.0 + .1 * math.sin(lt + 2)), (r - .05, -.02, -.04)
        A_.bend(lt * 1.6, .45)
        B_.bend(lt * 1.9 + 1, .45)
        A_.look(0, -.4)
        B_.look(0, .4)
        z.location = (lerp(-2.4, -2.1, u), 1.9, -1.05 + .06 * math.sin(lt * 1.6))
        z.rotation_euler.x = .12 * math.sin(lt * 1.3)
        zi(T, t, z, (.42, -.32, 1.55, -1.4, .5), (-.45, -.30, 1.05, -1.4, .5), 1., brows=.6, yaw=-.1, blink=lt - 1.4)
        bpy.context.view_layer.update()
        GH.location = z.matrix_world @ Vector((0, 0, 1.50))
        GH.scale = (1, 1, 1.15)
        cam((lerp(-3.4, .6, ease(u)), lerp(-4.6, -5.4, u), lerp(1.6, .4, u)), (lerp(-1.4, -.2, u), 4, .1), 24, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_doctor(S, T):
    """And they examined thirty-one blue whales in the north Atlantic... A waiting room under water: along a wall hang whales in a queue, each with a number on a string round its neck; Ziad with a clipboard ticks them off."""
    tk = D.deep(1.2, "jade", 160, ((-7, 7), (-3, 12), (-2, 5)))
    K.terrain("bed", R.mat("bed", (.20, .22, .11), .95, bump=.5, bscale=3, col2=(.10, .15, .07), cscale=.6), (50, 60), 110, lambda x, y: -1.6 + .3 * K.fbm(x * .2, y * .2, 5, 4), None).location = (0, 18, 0)
    WH = []
    P0 = D.Whale(.42, D.BLUE, 1, (0, 0, 0), 0)
    tg, bk = D.CREAM(), D.BLACK()
    for i in range(31):
        E = K.empty("wq", (0, 0, 0))
        if i == 0:
            P0.E.parent = E
        else:
            for o in P0.E.children_recursive:
                if o.type == "MESH":
                    c = o.copy()
                    bpy.context.scene.collection.objects.link(c)
                    c.parent = E
                    bpy.context.view_layer.update()
                    c.matrix_parent_inverse.identity()
                    c.matrix_basis = P0.E.matrix_basis @ (P0.E.matrix_world.inverted() @ o.matrix_world)
        g = K.empty("wt", (-1.42, -.40, -.40), E)
        K.prim("cylinder", "wt", tg, g, rot=(PI / 2, 0, 0), radius=.20, depth=.02, vertices=40)
        cu = bpy.data.curves.new("wn", "FONT")
        cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = str(i + 1), .24, .004, "CENTER", "CENTER"
        cu.materials.append(bk)
        o = bpy.data.objects.new("wn", cu)
        bpy.context.scene.collection.objects.link(o)
        o.parent, o.location, o.rotation_euler = g, (0, -.014, 0), (PI / 2, 0, 0)
        WH.append((E, g))
    z = D.ziad((-1.5, .7, -1.45), .45)
    CB = K.empty("clb", (0, 0, 0))
    K.prim("cube", "cb", D.WOOD(), CB, scale=(.13, .010, .18), size=2, bevel=.005)
    K.prim("cube", "cb", D.CREAM(), CB, loc=(0, -.012, -.01), scale=(.115, .003, .155), size=2)
    K.prim("cube", "cb", D.BRASS(), CB, loc=(0, -.016, .165), scale=(.05, .008, .020), size=2, bevel=.004)
    for i in range(6):
        K.prim("cube", "cb", D.BLACK(), CB, loc=(.01, -.016, .11 - .045 * i), scale=(.08, .001, .005), size=2)
    K.light("AREA", (-4, -4, 5), 900, (1, .84, .52), 3, (0, 3, 0)).visible_glossy = False
    K.light("AREA", (5, 2, 6), 900, (.45, 1, .72), 4, (0, 8, 0)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        P0.bend(lt * 2.2, .2)
        for i, (E, g) in enumerate(WH):
            r, c = divmod(i, 1)
            y = 2.0 + 1.15 * i
            x = 1.2 + .9 * math.sin(y * .22) - .9 * u
            E.location = (x, y, .0 + .16 * math.sin(lt * 1.3 + i * .9) + .035 * i)
            E.rotation_euler = (0, .04 * math.sin(lt + i), .05 * math.sin(lt * .8 + i))
            g.rotation_euler.y = .2 * math.sin(lt * 2 + i)
        s = math.sin(lt * 8)
        zi(T, t, z, (.20, -.42, 1.16, -1.2, .3), (-.10, -.44, 1.18 + .02 * s, -1.4, .2), 1., brows=.2, pitch=lerp(-.05, .2, seg(u, .4, .6)), yaw=.35, blink=lt - 1.7)
        bpy.context.view_layer.update()
        CB.location = z.matrix_world @ Vector((.13, -.50, 1.20))
        CB.rotation_euler = (-.5, 0, z.rotation_euler.z)
        cam((lerp(-3.6, -1.6, ease(u)), lerp(-3.6, -3.0, u), lerp(.4, 1.9, u)), (lerp(-.4, .3, u), 5, lerp(.2, .5, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_glass(S, T):
    """And what did they find? Burghi's eye at the wrong end of a brass microscope, squeezed flat and huge; he turns the wheel; light from below runs up through the tube on to his face."""
    tk = D.studio(seed=10, sign=False)
    b = D.burghi()
    M = K.empty("mic", (-.05, -.02, .83))
    K.prim("cylinder", "mc", D.BRASS(), M, loc=(0, 0, .015), radius=.17, depth=.03, vertices=60, bevel=.008)
    K.tube("mc", [(.12, .08, .02), (.16, .10, .20), (.12, .08, .36), (.02, .02, .40)], .024, D.BRASS(), M)
    K.prim("cylinder", "mc", D.BLACK(), M, loc=(0, 0, .13), radius=.09, depth=.012, vertices=40)
    TU = K.empty("tu", (0, 0, .16), M)
    V.lathe("mc", [(.018, 0), (.030, .03), (.032, .07), (.050, .09), (.050, .30), (.062, .32), (.062, .37), (.05, .38)], D.BRASS(), TU, n=50)
    KN = K.prim("cylinder", "mc", D.BRASS(), M, loc=(.17, .10, .22), rot=(0, PI / 2, 0), radius=.045, depth=.03, vertices=24, bevel=.006)
    K.prim("uv_sphere", "mc", D.AMBER(3.), M, loc=(0, 0, .06), scale=(.05, .05, .02), segments=30, ring_count=14)
    l = K.light("POINT", (-.05, -.18, 1.14), 6, (1, .66, .22), .03)
    l.visible_glossy = False
    E1 = K.empty("eye", (0, 0, 0))
    K.prim("uv_sphere", "ey", R.mat("r_ww", (.86, .80, .62), .15, coat=1.), E1, scale=(.17, .10, .13), segments=50, ring_count=30)
    PU = K.prim("uv_sphere", "ey", D.BLACK(), E1, loc=(0, -.085, -.02), scale=(.06, .03, .06), segments=30, ring_count=18)

    def anim(t, lt, u):
        tk(t, .1, .2)
        s = math.sin(lt * 5)
        TU.location.z = .16 + .015 * s
        KN.rotation_euler.x = lt * 4
        bu(T, t, lt, b, -.02, .34, -.08, z=.14, look=(0, -.9), wide=.4, brow=-.2, nod=.34, tilt=.10, arms=(1.4, 1.55 + .1 * s), blink=9)
        bpy.context.view_layer.update()
        E1.location = Vector((-.05, -.045, 1.41 + .015 * s))
        E1.scale = (1 + .06 * s,) * 3
        PU.location.x = .05 * math.sin(lt * 7)
        l.data.energy = 5 + 2 * math.sin(lt * 9)
        cam((lerp(.8, -.45, ease(u)), lerp(-1.5, -1.25, u), lerp(1.15, 1.38, u)), (-.04, .05, 1.26), 30, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_mosaic(S, T):
    """In every one of them a trace of the other kind! A whale put together of a thousand small tiles, all sea green; the wind goes over it, tiles turn over one by one, and here and there one of them is ochre: a few in the head, in the fin, in the tail."""
    tk = D.deep(.9, "green", 160, ((-7, 7), (-2, 10), (-3, 5)))
    D.key(4.0, (0, 1.8, .1))
    from mathutils import geometry
    pts = [Vector((x * 3.1, z * 3.6, 0)) for x, z in OUT]

    def inside(x, z):
        c = False
        n = len(pts)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            if (a.y > z) != (b.y > z) and x < (b.x - a.x) * (z - a.y) / (b.y - a.y) + a.x:
                c = not c
        return c
    d = .125
    q = random.Random(7)
    gm = [R.mat("mt%d" % i, c, .25, coat=1.) for i, c in enumerate(((.04, .24, .18), (.07, .32, .24), (.03, .18, .15)))]
    om = K.pbr("mto", (.90, .48, .06), .22, coat=1., emit=(1, .46, .05), es=.45)
    ms = []
    for m in gm + [om]:
        o = K.prim("cube", "tl", m, None, loc=(0, 0, -40), scale=(d * .46, .022, d * .46), size=2, bevel=.012)
        ms.append((o.data, o.scale.copy()))
    TI = []
    for i in range(int(6.8 / d)):
        for j in range(int(3 / d)):
            x, z = -3.3 + i * d, -1.3 + j * d
            if inside(x, z):
                g = q.random() < .075
                e = K.empty("te", (x, 1.8, z))
                me, sc = ms[q.randrange(3)]
                o = bpy.data.objects.new("tl", me)
                bpy.context.scene.collection.objects.link(o)
                o.parent, o.scale, o.location = e, sc, (0, -.022, 0)
                me, sc = ms[3] if g else ms[q.randrange(3)]
                o = bpy.data.objects.new("tl", me)
                bpy.context.scene.collection.objects.link(o)
                o.parent, o.scale, o.location = e, sc, (0, .022, 0)
                TI.append((e, x, z, q.uniform(0, .12), g))
    K.prim("uv_sphere", "mw", R.mat("r_ww", (.86, .80, .62), .15, coat=1.), None, loc=(-2.15, 1.72, -.02), scale=(.13, .05, .13), segments=30, ring_count=18)
    K.prim("uv_sphere", "mw", D.BLACK(), None, loc=(-2.17, 1.67, -.02), scale=(.065, .03, .065), segments=24, ring_count=14)
    z_ = D.ziad((-.2, .3, -1.55), .1)
    z_.scale = tuple(c * .62 for c in z_.scale)

    def anim(t, lt, u):
        tk(t)
        w = lerp(-3.6, 5.2, seg(u, .06, .75))
        for e, x, z, r, g in TI:
            f = ease(max(0, min(1, (w - x - r * 6) / 1.1)))
            e.rotation_euler.z = PI * f
            e.location = (x, 1.8 - .35 * math.sin(PI * f), z + .05 * math.sin(lt * 1.4 + x * .9))
        zi(T, t, z_, (.45, -.30, 1.50, -1.4, .5), None, 1., brows=.6, yaw=.1, blink=lt - 1.6)
        cam((lerp(-2.0, 1.1, ease(u)), lerp(-4.4, -5.2, u), lerp(.4, .1, u)), (lerp(-1.0, .1, u), 1.6, -.12), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_duet(S, T):
    """Then perhaps he sings with two accents! Burghi before two microphones, a different hat for each: left he sings low in a beret, turns, right he sings high in a straw hat, turns again; faster and faster until he is dizzy."""
    tk = D.studio(seed=10)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    M1, M2 = D.Mic((-.48, -.12, .83), .42), D.Mic((.48, -.12, .83), .42)
    A_ = K.empty("ber", (0, 0, .42), H)
    V.lathe("be", [(.24, 0), (.42, .06), (.40, .13), (.18, .18), (0, .185)], R.mat("brm", (.05, .22, .11), .95, bump=.5, bscale=50), A_, n=60).rotation_euler = (0, .16, 0)
    K.tube("be", [(.03, 0, .18), (.04, 0, .24)], .012, R.mat("brm", (.05, .22, .11), .95), A_)
    B_ = K.empty("str", (0, 0, .42), H)
    V.lathe("st", [(.50, 0), (.50, .02), (.27, .025), (.27, .17), (0, .175)], R.mat("stw", (.72, .52, .18), .85, bump=.7, bscale=60), B_, n=70)
    K.prim("torus", "st", D.REDB(), B_, loc=(0, 0, .06), major_radius=.272, minor_radius=.022, major_segments=60)
    VO = [D.Voice(160, (.20, .85, .35), .9, "v1"), D.Voice(160)]
    a = np.linspace(0, 1, 120)

    def anim(t, lt, u):
        tk(t, .4, .7)
        ph = 2.2 * lt + 1.2 * lt * lt * .55
        s = math.sin(ph)
        k = max(-1, min(1, s * 3))
        A_.scale = (max(1e-3, seg(-k, -.2, .2)),) * 3
        B_.scale = (max(1e-3, seg(k, -.2, .2)),) * 3
        bu(T, t, lt, b, .06 * k, .48, .70 * k, z=.02, look=(.3 * k, .1), wide=.5 + .5 * u, brow=.7, tilt=.10 * k, arms=(1.3 + .7 * (k < 0), 1.3 + .7 * (k > 0)), blink=9)
        for v, sd, on, wv in ((VO[0], -1, k < 0, 7), (VO[1], 1, k > 0, 22)):
            v.set(np.column_stack([sd * (.50 + 1.7 * a), -.15 - .5 * a, 1.28 + .55 * a]), t, .10, .022, lambda q: q * abs(k) if on else 0., wv, 7)
        cam((lerp(-.7, .6, ease(u)), lerp(-2.7, -2.3, u), lerp(1.45, 1.55, u)), (0, .15, 1.28), 28, roll=lerp(-.05, .07, u))
        return {}
    return anim
