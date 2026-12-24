"""FILM 25, scene 12: wedding or funeral? Third idea: two stars danced too close and became one. Two teams of scholars, one gavel, and ten seconds of waiting."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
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
SOURCES = [(0, 0, "Scientific American"), (3, 3, "arXiv 2601.05774"), (5, 5, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_waltz)), dict(t0=g(0, .52), f=live(s_crash)), dict(t0=w(1) - .3, f=live(s_moved)), dict(t0=w(2) - .3, f=live(s_hush)), dict(t0=g(2, .45), f=live(s_teams)), dict(t0=w(3) - .3, f=live(s_cake)),
            dict(t0=w(4) - .3, f=live(s_jar)), dict(t0=w(5) - .3, f=live(s_dim)), dict(t0=w(6) - .3, f=live(s_wait)), dict(t0=e(6) + .15, f=live(s_web)), dict(t0=w(7) - .3, f=live(s_beard)), dict(t0=w(8) - .3, f=live(s_ten))]


def hat(par, h=.30, r=.20, col=(.030, .045, .032)):
    """A tall silk hat on a star."""
    E = K.empty("sht", (0, 0, 0), par)
    V.lathe("sh", [(r * 1.7, .0), (r * 1.75, .012), (r * 1.02, .020), (r, .03), (r * .96, h * .5), (r * 1.10, h), (0, h * 1.01)], mat("o_sh", col, .35, coat=.6), E, n=70)
    V.lathe("sh", [(r * 1.03, .03), (r * 1.05, .035), (r * 1.02, .10), (r * 1.0, .10)], O.EMER(), E, n=70)
    return E


def ballroom(k=1.):
    """A round floor of gold parquet in the middle of the stars, a ring of standing lamps."""
    O.space(.6)
    st = O.stars(900, 151)
    K.prim("cylinder", "bf", O.WOOD(0), None, loc=(0, 3, -.05), radius=2.5, depth=.10, vertices=120, bevel=.02)
    for r in (.8, 1.5, 2.2):
        K.prim("torus", "bf", O.GOLD(), None, loc=(0, 3, .002), major_radius=r, minor_radius=.014, major_segments=120)
    for i in range(24):
        a = 2 * PI * i / 24
        K.prim("cube", "bf", O.WOOD(2), None, loc=(1.5 * math.cos(a), 3 + 1.5 * math.sin(a), .001), rot=(0, 0, a), scale=(.68, .02, .002), size=2)
    for i in range(9):
        a = 2 * PI * i / 9 + .3
        x, y = 2.32 * math.cos(a), 3 + 2.32 * math.sin(a)
        K.tube("bl", [(x, y, 0), (x, y, .75)], .016, O.BRASS())
        K.prim("uv_sphere", "bl", O.AMB(2.4), None, loc=(x, y, .82), radius=.075, segments=28, ring_count=18)
        K.light("POINT", (x, y, .95), 9 * k, (1, .70, .34), .08)
    return st


def s_waltz(S, T):
    """And there is a third idea: perhaps they were two stars... Two gold stars, one with a tall hat and one with a wreath of leaves, waltz on a round floor in the middle of the night."""
    st = ballroom()
    A1, A2 = O.Star((0, 0, 0), .52, es=.55), O.Star((0, 0, 0), .40, es=.80)
    H = hat(A1.E, .55, .34)
    H.location, H.rotation_euler = (0, .02, .90), (0, .10, 0)
    for i in range(16):
        a = 2 * PI * i / 16
        o = K.prim("uv_sphere", "wr", O.EMER(), A2.E, loc=(.50 * math.cos(a), .50 * math.sin(a), .90 + .03 * (i % 2)), rot=(0, .5 * (-1) ** i, a + 1.2), scale=(.17, .06, .03), segments=20, ring_count=12)
        if i % 2:
            K.prim("uv_sphere", "wr", mat("o_br9", (.80, .30, .02), .4, coat=.6), A2.E, loc=(.54 * math.cos(a), .54 * math.sin(a), .97), radius=.055, segments=18, ring_count=12)

    def anim(t, lt, u):
        st(t)
        a = 2.3 * lt
        cx, cy = .55 * math.sin(.8 * lt), 3 + .40 * math.cos(.8 * lt)
        h = .10 * abs(math.sin(3.4 * lt))
        for s, q, r in ((A1, 1, .52), (A2, -1, .40)):
            s.E.location = (cx + q * .50 * math.cos(a), cy + q * .50 * math.sin(a), r * 1.30 + .02 + h)
        d = .5 * math.cos(a)
        A1.set(t, (-.6 * math.cos(a), 0), .1, .1, lt - .9, 1, 1, brow=.5, tilt=.12 * math.sin(3.4 * lt))
        A2.set(t, (.6 * math.cos(a), .1), .2, .15, lt - 1.3, 1, 1, brow=.6, tilt=-.12 * math.sin(3.4 * lt))
        cam((lerp(-1.6, .3, u), lerp(-1.0, -.6, u), lerp(1.9, 1.35, u)), (.0, 3, .68), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_crash(S, T):
    """...and they crashed, and became one. They step on each other's flames, tumble together: a splash of gold drops, plates; when it clears, one bigger star sits there with the hat and the wreath on top of each other, seeing double."""
    st = ballroom()
    A1, A2 = O.Star((0, 0, 0), .52, es=.55), O.Star((0, 0, 0), .40, es=.80)
    H = hat(None, .55 * .52, .34 * .52)
    WR = K.empty("wre", (0, 0, 0))
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("uv_sphere", "wr", O.EMER(), WR, loc=(.20 * math.cos(a), .20 * math.sin(a), .012 * (i % 2)), rot=(0, .5 * (-1) ** i, a + 1.2), scale=(.068, .024, .012), segments=20, ring_count=12)
    n = 900
    q = np.random.default_rng(3)
    d = q.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    v = q.random((n, 2))
    D_ = W.Dots(n, (1, .42, .04), 1.6, "o_sp")
    l = K.light("POINT", (0, 2.4, .9), 0, (1, .66, .26), .3)
    C_ = np.array([0, 3, .72])

    def anim(t, lt, u):
        st(t)
        k = seg(u, 0, .26)
        x = lerp(.95, .15, k ** 2)
        g_ = u > .27
        A1.E.location = (0 if g_ else -x, 3, .72)
        A2.E.location = (x, 3, .62 + .3 * k)
        for o in O.under(A2.E):
            o.hide_render = g_
        p = seg(u, .27, 1)
        w_ = math.exp(-5 * p) * math.sin(26 * p) * g_
        s = lerp(.52, .70, ease(seg(p, 0, .15)))
        A1.E.scale = (s * (1 + .22 * w_), s * (1 + .22 * w_), s * (1 - .22 * w_))
        A1.set(t, ((.8 * math.sin(6 * lt) * math.exp(-2 * p)) if g_ else .5, 0), .9 if g_ else .6, .5 * (1 - p) + .1, 9 if p < .75 else lt - 9, 1 + .8 * math.exp(-6 * p) * g_, 1, brow=-.5 if p < .7 else .4, tilt=.25 * w_ - 5 * (1 - k) * 0)
        A2.set(t, (-.5, 0), .8, .6, 9, 1, 1, brow=-.6)
        a = np.clip(p * 1.5 * (.6 + .4 * v[:, 0]), 0, 1)
        X_ = C_ + d * (.4 + 1.9 * v[:, :1]) * (1 - (1 - a[:, None]) ** 2)
        X_[:, 2] = np.maximum(.012, X_[:, 2] + .5 * a - 1.5 * a * a)
        D_.set(X_, (.010 + .020 * v[:, 1]) * g_ * (1 - .6 * a))
        l.data.energy = 220 * math.exp(-5 * p) * g_
        f = p - .22
        top = .72 + s * (1 - .22 * w_)
        hz = top - .03 if f > 0 else top + 4 * (f * f) * 6
        if g_:
            H.location, H.rotation_euler = (.02, 3, min(3.2, hz)), (6 * min(0, f), .12, 0)
            WR.location, WR.rotation_euler = (.03, 3, min(3.6, hz + (.10 if f > .1 else .10 + 5 * (f - .1) ** 2 * 6))), (0, .10 + 5 * min(0, f - .1), 0)
        else:
            H.location, WR.location = (-x, 3, .72 + .50), (x, 3, .62 + .3 * k + .37)
        cam((lerp(.8, -.2, u), lerp(-.6, -.1, u), lerp(1.0, 1.15, u)), (0, 3, lerp(.75, .90, u)), 22, roll=lerp(.07, -.05, u) + .01 * math.sin(50 * lt) * math.exp(-6 * p) * g_)
        return {}
    return anim


def s_moved(S, T):
    """So it is not lost. It got married and changed its address! A door in the wall of drawers with a new name plate; the big star squeezes out of it sideways with two cases; Burghi throws rice."""
    O.back(3.0, seed=152, w=12, h=6)
    SR = O.Star((0, 0, 0), .62, es=.55)
    hat(SR.E, .50, .30).location = (0, .02, .92)
    CS = [O.case(1.05, c) for c in ((.42, .22, .05), (.05, .22, .12))]
    b = O.burghi()
    R_ = W.Dots(160, (.90, .82, .58), .15, "o_ri")
    q = np.random.default_rng(3).random((160, 4))
    LG = [K.tube("lg", [(0, 0, 0)] * 5, .035, mat("o_br", (.46, .12, .008), .7, bump=.8, bscale=30)) for _ in range(2)]
    SH = [K.prim("uv_sphere", "lg", O.WOOD(2), None, scale=(.08, .12, .055), segments=24, ring_count=16) for _ in range(2)]

    def anim(t, lt, u):
        x = lerp(-.55, 1.35, u)
        ph = 12 * u
        z_ = 1.02 + .05 * abs(math.sin(ph))
        SR.E.location = (x, 1.6, z_)
        SR.set(t, (.5 * math.sin(2 * lt), -.1), .2, .2, lt - .9, 1, 1, brow=.8, tilt=.10 * math.sin(ph))
        for i, (o, s) in enumerate(zip(LG, SH)):
            g_ = (-1) ** i
            f_ = max(0, math.sin(ph + i * PI))
            F = Vector((x + g_ * .17 + .10 * math.cos(ph + i * PI), 1.56, .05 + .14 * f_))
            A_ = Vector((x + g_ * .17, 1.6, z_ - .55))
            A.pts(o, [tuple(A_.lerp(F, h / 4) + Vector((.05 * math.sin(PI * h / 4), -.03, 0))) for h in range(5)])
            s.location, s.rotation_euler = F + Vector((.03, -.04, 0)), (0, 0, .9)
        for i, c in enumerate(CS):
            c.location, c.rotation_euler = (x + (.86 if i else -.86), 1.45, z_ - .60 + .03 * math.sin(2 * ph + i)), (0, .12 * math.sin(ph + i), 0)
        bu(T, t, lt, b, -.72, .55, .55, z=.04 * abs(math.sin(8 * lt)), look=(.6, .3), wide=.6, brow=1, tilt=.10 * math.sin(8 * lt), arms=(1.4, 2.2 + .5 * math.sin(9 * lt)), blink=lt - .8)
        a = (q[:, 0] + .8 * lt) % 1
        R_.set(np.column_stack([-.45 + (1.4 + .8 * q[:, 1]) * a, .6 + 1.0 * a * q[:, 2], 1.35 + 1.9 * a * (.7 + .5 * q[:, 3]) - 2.6 * a * a]), .010 * (a < .98))
        cam((lerp(-.35, .20, u), lerp(-2.0, -1.8, u), lerp(1.05, 1.2, u)), (lerp(-.05, .25, u), 1.0, 1.10), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def gavel():
    E = K.empty("gvl", (0, 0, 0))
    K.prim("cylinder", "gv", O.WOOD(1), E, loc=(0, 0, .30), rot=(0, PI / 2, 0), radius=.065, depth=.20, vertices=40, bevel=.015)
    for s in (-1, 1):
        K.prim("cylinder", "gv", O.BRASS(), E, loc=(s * .075, 0, .30), rot=(0, PI / 2, 0), radius=.068, depth=.02, vertices=40)
    K.tube("gv", [(0, 0, -.10), (0, 0, .05), (0, 0, .30)], .018, O.WOOD(1), E, [1.4, 1, 1])
    return E


def s_hush(S, T):
    """Silence in the office! The gavel comes down on the desk: papers, pencil, bell and two little suns jump up as high as his eyes."""
    O.back(2.8, seed=153, w=11, h=6)
    O.counter((0, .30, 0), 2.0, bell=False)
    b = O.burghi()
    GV = gavel()
    BL = O.ring((.62, .22, .845))
    PP = [K.prim("cube", "pp", O.IVOR(), None, scale=(.10, .14, .002), size=2) for _ in range(12)]
    PE = K.prim("cylinder", "pe", mat("o_pe", (.80, .30, .03), .4, coat=.6), None, radius=.012, depth=.30, vertices=6)
    q = np.random.default_rng(4).random((14, 4))
    hits = (.62, 1.05)

    def anim(t, lt, u):
        h = max(0, *[1 - abs(lt - x) / .20 for x in hits])
        up = 1 - h
        bu(T, t, lt, b, 0, .88, 0, z=.14, look=(0, 0), wide=.5, brow=-1.2, tilt=.05 * math.sin(6 * lt), arms=(1.2, lerp(1.45, 2.5, up)), blink=9)
        bpy.context.view_layer.update()
        P = O.claw(1)
        GV.location, GV.rotation_euler = P + Vector((0, -.05, 0)), (lerp(1.35, -.2, up), 0, .10)
        last = max([x for x in hits if x <= lt] or [-9])
        a = lt - last
        j = max(0, 2.6 * a - 4.9 * a * a) if a < 2 else 0
        BL.set(t, [t - a])
        BL.E.location.z = .845 + .55 * j
        for o, p in zip(PP, q):
            o.location = (1.7 * (p[0] - .5), .10 + .35 * p[1], .85 + .012 * p[2] + (.5 + .9 * p[3]) * j)
            o.rotation_euler = (3 * j * (p[1] - .5), 3 * j * (p[2] - .5), 6 * p[0])
        PE.location, PE.rotation_euler = (-.45, .10, .86 + .9 * j), (PI / 2 + 7 * j, 0, .8)
        cam((lerp(-.45, .25, u), lerp(-1.65, -1.45, u), lerp(1.05, 1.20, u)), (0, .5, 1.14), 21, roll=lerp(.05, -.05, u) + .012 * math.sin(60 * lt) * math.exp(-8 * a))
        return {}
    return anim


def s_teams(S, T):
    """This is one opinion, and that is another. So who is right? Down the long table: on the left three scholars with a black ball, on the right three with a wedding wreath; they lean over at each other; the camera flies between them."""
    O.office(seed=154, wide=3.2, k=.9, lamps=4)
    K.prim("cube", "tb", O.EMER(), None, loc=(0, 2.6, .80), scale=(.55, 2.6, .03), size=2, bevel=.012)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, 2.6, .73), scale=(.50, 2.5, .05), size=2)
    for s in (-1, 1):
        for y in (.4, 4.8):
            K.prim("cylinder", "tb", O.WOOD(1), None, loc=(s * .40, y, .36), radius=.05, depth=.72, vertices=24)
    F = []
    KD = ["mason", "clerk1", "miner2"]
    for i in range(3):
        F.append((O.scholar(i + 1, (-1.02, 1.1 + 1.25 * i, .12), PI / 2, 1.), -1, i))
        F.append((O.scholar((i + 1) % 3 + 1, (1.02, 1.1 + 1.25 * i, .12), -PI / 2, 1.), 1, i))
    HO = O.Hole((-.28, 2.3, 1.05), .12, .2)
    WR = K.empty("wre", (.28, 2.3, .86))
    for i in range(18):
        a = 2 * PI * i / 18
        K.prim("uv_sphere", "wr", O.EMER(), WR, loc=(.17 * math.cos(a), .17 * math.sin(a), .012 * (i % 2)), rot=(0, .5 * (-1) ** i, a + 1.2), scale=(.060, .022, .012), segments=20, ring_count=12)
    for i in range(16):
        O.sheet(((-1) ** i * .30, .3 + .3 * i, .832), .20, .28, .2 * math.sin(5 * i), seed=i)

    def anim(t, lt, u):
        HO.set(t)
        for f, s, i in F:
            m = math.sin(4 * lt + 2.1 * i + (s > 0) * 1.5)
            f.pose(t + i, look=(.2 * m, -.05), wide=.6, brow=-.9, lean=.22 + .08 * m, talk=.5 + .5 * math.sin(11 * lt + 2 * i + s), nod=.05 * m, a=(.22, -.52, .98 + .10 * max(0, m)), b=(-.18, -.45, .92 + .25 * max(0, -m)))
        cam((lerp(-.10, .08, u), lerp(-2.2, .15, ease(u)), lerp(1.65, 1.42, u)), (0, 3.4, 1.22), 17, roll=lerp(-.10, .08, u))
        return {}
    return anim


def cake(loc=(0, 0, 0), s=1.):
    """A three storey cake with drops of gold sugar."""
    E = K.empty("cke", loc)
    E.scale = (s,) * 3
    c, g_ = mat("o_ck1", (.86, .74, .48), .6, sss=.3), mat("o_ck2", (.70, .30, .03), .3, coat=.8, sss=.2)
    z = 0
    for r, h in ((.40, .20), (.29, .18), (.19, .16)):
        K.prim("cylinder", "ck", c, E, loc=(0, 0, z + h / 2), radius=r, depth=h, vertices=90, bevel=.02)
        n = int(r * 60)
        for i in range(n):
            a = 2 * PI * i / n
            l = .05 + .03 * math.sin(3 * i)
            K.tube("ck", [((r + .004) * math.cos(a), (r + .004) * math.sin(a), z + h - .008), ((r + .012) * math.cos(a), (r + .012) * math.sin(a), z + h - l * .5), ((r + .006) * math.cos(a), (r + .006) * math.sin(a), z + h - l)], .018, g_, E, [1, 1, .9])
        K.prim("cylinder", "ck", g_, E, loc=(0, 0, z + h), radius=r + .012, depth=.022, vertices=90, bevel=.008)
        for i in range(int(r * 34)):
            a = 2 * PI * i / int(r * 34)
            K.prim("uv_sphere", "ck", O.EMER() if i % 2 else g_, E, loc=((r + .01) * math.cos(a), (r + .01) * math.sin(a), z + .02), radius=.022, segments=18, ring_count=12)
        z += h
    return E, z * s


def s_cake(S, T):
    """If it were a wedding, the new star would go on shining for tens of years. The star on the top of a cake; the camera goes round it, candle after candle is added, years; the star shines and shines."""
    O.back(3.4, seed=155, w=12, h=6, k=.7)
    V.lathe("ct", [(.62, .72), (.64, .735), (.62, .75), (.10, .75), (.07, .60), (.06, .10), (.34, .03), (.35, 0)], O.WOOD(1), K.empty("cte", (0, .8, 0)), n=70)
    E, h = cake((0, .8, .75), 1.0)
    SR = O.Star((0, .8, .75 + h + .20), .20, es=.75, flames=16)
    l = K.light("POINT", (0, .45, .75 + h + .30), 16, (1, .62, .22), .2)
    CN = []
    q = random.Random(2)
    for i in range(44):
        r, z = ((.345, .20), (.245, .38))[i % 2]
        a = 2.39996 * i
        e = K.empty("cnl", (r * math.cos(a), .8 + r * math.sin(a), .75 + z + .01))
        K.prim("cylinder", "cn", (O.IVOR(), O.EMER(), mat("o_ho", (.86, .42, .03), .6, sss=.1))[i % 3], e, loc=(0, 0, .045), radius=.0075, depth=.09, vertices=14)
        f = K.prim("uv_sphere", "cn", O.AMB(4.), e, loc=(0, 0, .108), scale=(.007, .007, .018), segments=14, ring_count=10)
        CN.append((e, f, i))

    def anim(t, lt, u):
        SR.set(t, (.2 * math.sin(lt), 0), .1, .15, lt - 1.1 if lt < 2 else lt - 2.6, 1.05 + .05 * math.sin(3 * t), 1, brow=.5)
        for e, f, i in CN:
            k = ease(seg(u, .05 + .85 * i / 44, .08 + .85 * i / 44))
            e.scale = (1, 1, max(.001, k))
            f.scale.z = .018 * (1 + .2 * math.sin(13 * t + i))
        a = lerp(-.9, .75, u)
        cam((1.85 * math.sin(a), .8 - 1.85 * math.cos(a), lerp(1.75, 1.60, u)), (0, .8, lerp(1.16, 1.20, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_jar(S, T):
    """And if it is a black hole? He holds a jam jar with the black ball in it as far from himself as his arm goes; the lid rattles; his head leans away."""
    O.back(2.8, seed=156)
    b = O.burghi()
    J = K.empty("jar", (0, 0, 0))
    X.thin(V.lathe("ja", [(0, -.15), (.12, -.15), (.135, -.13), (.135, .08), (.10, .13), (.10, .16)], K.pbr("o_gg", (.85, 1, .88), .03, coat=1., alpha=.16), J, n=60))
    LD = V.lathe("ja", [(.115, .14), (.118, .15), (.118, .185), (.108, .192), (0, .192)], O.BRASS(), K.empty("jal", (0, 0, 0), J), n=60)
    HO = O.Hole((0, 0, -.02), .042, .25, J)

    def anim(t, lt, u):
        HO.set(t)
        bu(T, t, lt, b, -.22, .45, .10, z=0, look=(.8, -.1), wide=.8, brow=-.6, tilt=-.22 + .03 * math.sin(4 * lt), arms=(1.2, 1.68), blink=lt - .8)
        bpy.context.view_layer.update()
        J.location, J.rotation_euler = O.claw(1) + Vector((.08, -.06, .10)), (0, .04 * math.sin(31 * lt), 0)
        LD.parent.location.z = .010 * abs(math.sin(27 * lt))
        cam((lerp(.55, .10, u), lerp(-1.45, -1.20, u), lerp(1.12, 1.08, u)), (.06, .35, 1.06), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dim(S, T):
    """Then it will fade more, and more. A long row of lamps down the dark aisle, each weaker than the one before; we walk along them till only a thread of red is left in the last glass."""
    O.space(.12)
    K.prim("cube", "sf", O.WOOD(1), None, loc=(0, 6, -.05), scale=(.42, 9, .05), size=2, bevel=.01)
    BU = []
    for i in range(12):
        y = .9 + 1.05 * i
        E = K.empty("blb", ((-1) ** i * .16, y, 0))
        V.lathe("bu", [(.13, 0), (.13, .03), (.06, .05), (.055, .12)], O.BRASS(), E, n=50)
        X.thin(V.lathe("bu", [(.055, .11), (.075, .16), (.155, .29), (.160, .36), (.12, .45), (.05, .49), (0, .495)], K.pbr("o_gg", (.95, 1, .92), .03, coat=1., alpha=.12), E, n=60))
        k = (1 - i / 11.5) ** 1.8
        m = K.pbr("o_fi%d" % i, (1, .5, .1), .4, emit=(1, lerp(.10, .50, k), lerp(.002, .10, k)), es=.5 + 9 * k)
        P = [(.045 * math.cos(1.9 * j) * (1 if 0 < j < 13 else .4), .045 * math.sin(1.9 * j) * (1 if 0 < j < 13 else .4), .17 + .014 * j) for j in range(14)]
        K.tube("bu", P, .0055, m, E)
        l = K.light("POINT", (0, 0, .28), 11 * k, (1, lerp(.25, .62, k), lerp(.03, .26, k)), .06, None, E)
        BU.append((m, l, k, i))

    def anim(t, lt, u):
        for m, l, k, i in BU:
            f = 1 + .08 * math.sin(9 * t + 2 * i)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = (.5 + 9 * k) * f
            l.data.energy = 11 * k * f
        y = lerp(-.9, 9.9, ease(u) * .55 + .45 * u)
        cam((lerp(-.55, .45, u), y, lerp(.75, .55, u)), (lerp(.05, -.05, u), y + 2.0, .28), 20, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_wait(S, T):
    """Then we wait! I am a clerk, and waiting is my trade. Wheel up on the desk, he knits a second sock for the lost one, very content."""
    O.back(2.8, seed=157, w=11, h=6)
    b = O.burghi()
    SK = O.Sock(None, .80)
    ND = [K.prim("cylinder", "nd", O.BRASS(), None, radius=.008, depth=.42, vertices=14) for _ in range(2)]
    BL = K.prim("uv_sphere", "wl", mat("o_wl9", (.84, .40, .035), .95, bump=1.6, bscale=30, sss=.08), None, loc=(.62, .20, .11), radius=.11, segments=44, ring_count=28)
    YN = K.tube("yn", [(0, 0, 0)] * 12, .006, mat("o_sk", (.84, .40, .035), .95, bump=1., bscale=70, sss=.08))
    CH = K.empty("chp", (0, .75, 0))
    K.prim("cube", "cx", mat("o_se9", (.030, .16, .085), .9, sss=.05), CH, loc=(0, 0, .34), scale=(.42, .36, .10), size=2, bevel=.06)
    K.prim("cube", "cx", mat("o_se9", (.030, .16, .085), .9, sss=.05), CH, loc=(0, .34, .78), rot=(-.12, 0, 0), scale=(.42, .08, .50), size=2, bevel=.07)
    for s in (-1, 1):
        K.prim("cube", "cx", mat("o_se2", (.022, .11, .060), .9, sss=.05), CH, loc=(s * .46, 0, .50), scale=(.08, .36, .22), size=2, bevel=.06)

    def anim(t, lt, u):
        k = math.sin(12 * lt)
        bu(T, t, lt, b, 0, .62, .05, z=.05, look=(.1 * k, lerp(-.5, .1, seg(u, .4, .6))), wide=.0, brow=.5, tilt=.05 * math.sin(2 * lt), arms=(1.55 + .08 * k, 1.55 - .08 * k), blink=lt - .8)
        bpy.context.view_layer.update()
        p, q = O.claw(-1), O.claw(1)
        c = (p + q) / 2 + Vector((0, -.10, .05))
        for o, a, s in zip(ND, (p, q), (-1, 1)):
            d = (c - a + Vector((0, 0, .03 * s * k))).normalized()
            o.location = a + d * .15 + Vector((0, -.02, 0))
            o.rotation_euler = d.to_track_quat("Z", "X").to_euler()
        SK.rest(t, .05)
        SK.E.location, SK.E.rotation_euler = c + Vector((0, -.01, 0)), (0, .04 * k, 0)
        A.pts(YN, [tuple(c.lerp(Vector((.62, .20, .20)), i / 11) + Vector((.05 * math.sin(i + lt), 0, -.20 * math.sin(PI * i / 11)))) for i in range(12)])
        BL.rotation_euler = (3 * lt, 2 * lt, 0)
        cam((lerp(.45, -.15, u), lerp(-1.60, -1.40, u), lerp(1.10, 1.0, u)), (.05, .45, lerp(.92, .90, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def web(P, Q, n=7, m=6, sag=.10):
    """A cobweb between a point and a spread of points."""
    wm = mat("o_wb", (.90, .84, .62), .5)
    Q = [Vector(q) for q in Q]
    P = Vector(P)
    for q in Q:
        K.tube("wb", [P, q], .0025, wm)
    for j in range(1, m + 1):
        f = j / m
        for a, b in zip(Q, Q[1:]):
            x, y = P.lerp(a, f), P.lerp(b, f)
            K.tube("wb", [x, x.lerp(y, .5).lerp(P, sag), y], .0022, wm)


def s_web(S, T):
    """The clock goes round and round; dust falls; a cobweb goes from his glasses to the lamp and from the lamp to the bell."""
    O.back(2.8, seed=158)
    O.counter((0, .15, 0), 2.0, bell=False)
    O.ring((.62, .05, .845))
    O.lamp((.95, .55, 1.95), 1.0, 30)
    b = O.burghi()
    import f2508_fall as f8
    E, H = f8.watch(.42)
    E.location, E.rotation_euler = (-.70, .02, 1.08), (-.05, 0, -.25)
    web((.90, .50, 1.98), [(.12, .40, 1.62), (.28, .42, 1.42), (.38, .40, 1.22), (.44, .30, 1.02), (.60, .08, .96), (.72, .05, .95)])
    web((-.42, .30, 1.35), [(-.66, .02, 1.36), (-.62, .02, 1.22), (-.52, .10, 1.05), (-.36, .20, .96)], m=5)
    DU = W.Dots(120, (.86, .74, .48), .3, "o_du9")
    q = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        H.rotation_euler.y = 14 * lt
        bu(T, t, lt, b, -.04, .72, .06, z=.08, look=(-.6, -.1) if u < .5 else (.5, .4), wide=.0, brow=.0, tilt=.06, arms=(1.0, 1.0), blink=lt - .8)
        a = (q[:, 0] + .07 * t) % 1
        DU.set(np.column_stack([2.6 * (q[:, 1] - .5) + .05 * np.sin(3 * t + 9 * q[:, 2]), -.2 + 1.2 * q[:, 2], 2.0 - 1.5 * a]), .0028 + .003 * q[:, 3])
        cam((lerp(-.65, .40, ease(u)), lerp(-1.35, -1.25, u), lerp(1.15, 1.35, u)), (lerp(-.20, .15, ease(u)), .4, lerp(1.12, 1.26, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_beard(S, T):
    """Ziad... have ten years gone by? He has a white beard down to the desk made of knitting wool, glasses on the tip, a trembling claw behind his ear."""
    O.back(2.8, seed=158)
    O.counter((0, .15, 0), 2.0, bell=False)
    b = O.burghi()
    H = bpy.data.objects["b_head"]
    m = mat("o_bea", (.42, .37, .24), .95, bump=1.4, bscale=40, sss=.15)
    q = random.Random(4)
    ST = []
    for i in range(46):
        a = lerp(-1.25, 1.25, i / 45)
        L_ = (.62 - .28 * abs(a)) * q.uniform(.85, 1.1)
        x, y = .27 * math.sin(a), -.245 * math.cos(a) - .02
        P = [(x, y, .06), (x * 1.02, y - .05, -.02), (x * .85, y - .09, -.02 - L_ * .5), (x * .55 + .02 * math.sin(3 * i), y - .08, -.02 - L_)]
        ST.append((K.tube("bea", P, .026, m, H, [.8, 1.2, 1, .25]), P, i))
    for s in (-1, 1):
        K.tube("bea", [(s * .02, -.29, .115), (s * .10, -.30, .13), (s * .20, -.27, .10), (s * .27, -.24, .13)], .026, m, H, [.7, 1.2, 1, .2])
        K.tube("bea", [(s * .06, -.265, .40), (s * .13, -.275, .43), (s * .22, -.24, .40)], .026, m, H, [.8, 1.2, .3])

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, .70, .16, z=.12, look=(-.6, .0), wide=-.1, brow=-.4, tilt=.05 * math.sin(2 * lt) + .008 * math.sin(30 * lt), nod=.05, arms=(1.1, 2.35 + .04 * math.sin(33 * lt)), blink=lt - .9)
        for o, P, i in ST:
            A.pts(o, [P[0], P[1], tuple(Vector(P[2]) + Vector((.012 * math.sin(2 * lt + i), 0, 0))), tuple(Vector(P[3]) + Vector((.03 * math.sin(2 * lt + .4 * i), 0, 0)))])
        cam((lerp(.45, -.15, u), lerp(-1.45, -1.10, u), lerp(1.20, 1.12, u)), (.0, .45, lerp(1.08, 1.10, u)), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_ten(S, T):
    """Ten seconds have gone by. Ziad beside the desk with the stop watch on his flat hand, quite calm; in front of him the long wool beard falls off a robot face, out of the picture."""
    O.back(2.8, seed=159)
    z, b = O.ziad(), O.burghi()
    import f2508_fall as f8
    E, H = f8.watch(.24)
    m = mat("o_bea", (.42, .37, .24), .95, bump=1.4, bscale=40, sss=.15)
    BE = K.empty("bea", (0, 0, 0))
    q = random.Random(4)
    for i in range(34):
        a = lerp(-1.25, 1.25, i / 33)
        L_ = (.62 - .28 * abs(a)) * q.uniform(.85, 1.1)
        x, y = .27 * math.sin(a), -.245 * math.cos(a) - .02
        K.tube("bea", [(x, y, .06), (x * 1.02, y - .05, -.02), (x * .85, y - .09, -.02 - L_ * .5), (x * .55 + .02 * math.sin(3 * i), y - .08, -.02 - L_)], .026, m, BE, [.8, 1.2, 1, .25])

    def anim(t, lt, u):
        H.rotation_euler.y = 2 * PI * 10 / 60 + .10 * lt
        z.location, z.rotation_euler = (.42, .55, 0), (0, 0, -.30)
        P = Vector((.16, .14, 1.20))
        zi(T, t, z, None, A.grip(z, P + Vector((0, .04, -.10)), -.8, .8), 1, yaw=lerp(.1, -.45, ease(seg(u, .4, .6))), pitch=.12, brows=.2, blink=lt - .8)
        E.location, E.rotation_euler = P, (-.12, 0, -.10)
        a = max(0, lt - 1.0)
        bu(T, t, lt, b, -.52, .60, .35, z=0, look=(.7, .2) if a <= 0 else (.0, -.6), wide=.5 if a <= 0 else 1, brow=-.3, tilt=-.05, arms=(1.0, 1.2), blink=9)
        bpy.context.view_layer.update()
        HM = bpy.data.objects["b_head"].matrix_world
        BE.location, BE.rotation_euler = HM.to_translation() + Vector((0, -.02, -2.6 * a * a)), (.8 * a, .5 * a, .35)
        cam((lerp(-.35, .15, u), lerp(-1.65, -1.40, u), lerp(1.30, 1.25, u)), (.0, .5, 1.20), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim
