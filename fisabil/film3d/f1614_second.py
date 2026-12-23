"""FILM 16, scene 14: the second line.

Lines: 0 Z this is the strangest thing in the story | 1 Z in the year 2010 devices near California heard a call like his | 2 B and what is odd about that? | 3 Z the devices were very far from each other | 4 B and a whale is not in two places! | 5 Z well done; so what does this mean? |
6 B it means... that they are two?! | 7 Z perhaps two; and perhaps more | 8 B not lonely! not lonely! | 9 Z this is not proven yet; but it is possible | 10 B I will connect the two lines! talk, my friends! |
(he plugs one line into the other; two low voices; a pause; an answer)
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
SOURCES = [(1, 3, "Smithsonian 2015"), (7, 9, "Smithsonian 2015")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_dust)), dict(t0=w(1) - .3, f=live(s_coast)), dict(t0=w(2) - .3, f=live(s_odd)), dict(t0=w(3) - .3, f=live(s_far)), dict(t0=w(4) - .3, f=live(s_split)), dict(t0=w(5) - .3, f=live(s_scale)), dict(t0=w(6) - .3, f=live(s_mirrors)),
            dict(t0=w(7) - .3, f=live(s_dolls)), dict(t0=w(8) - .3, f=live(s_dance)), dict(t0=w(9) - .3, f=live(s_maybe)), dict(t0=w(10) - .3, f=live(s_board)), dict(t0=e(10) + .25, f=live(s_answer))]


def plug(par=None, loc=(0, 0, 0), m=None):
    """A brass jack plug, points to +y, .16 long, with a coloured sleeve."""
    e = K.empty("plg", loc, par)
    K.prim("cylinder", "pl", m or D.REDB(), e, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), radius=.026, depth=.10, vertices=30, bevel=.008)
    K.prim("cylinder", "pl", D.BRASS(), e, loc=(0, .03, 0), rot=(PI / 2, 0, 0), radius=.012, depth=.07, vertices=24)
    K.prim("uv_sphere", "pl", D.BRASS(), e, loc=(0, .07, 0), radius=.015, segments=18, ring_count=12)
    return e


def s_dust(S, T):
    """This is the strangest thing in the story. Ziad blows the dust off the second telephone: a gold cloud; under it the red shines; it rings in his hands."""
    tk = D.studio(seed=4, sign=False)
    P = D.Phone((.15, -.02, .80), 1.35, -.15)
    z = D.ziad((.10, .92, 0), .0)
    DU = W.Dots(500, (1, .80, .44), .35, "dus")
    A = np.random.default_rng(3).random((500, 4))
    D.key(1.6, (.1, .4, 1.3))

    def anim(t, lt, u):
        tk(t)
        b = seg(u, .16, .26)
        k = math.sin(PI * seg(u, .10, .36))
        zi(T, t, z, (.30, -.55, 1.02, -1.4, .6), (-.26, -.55, 1.02, -1.4, .6), 1., brows=.5 * (1 - k), lean=.16 + .12 * k, pitch=.10 + .1 * k, blink=lt - 2.1)
        P.ring(lt, .9 * (u > .5))
        f = np.clip((lt - 1.0 - .5 * A[:, 0]) * .8, 0, 1)
        r = f ** .5
        DU.set(np.column_stack([.15 + (A[:, 1] - .5) * (.3 + 1.7 * r), -.05 - 1.1 * r * A[:, 2], .92 + .25 * A[:, 3] + .5 * r * A[:, 3] - .25 * f * f]), .009 * (1 - f) * (f > 0) + .0055 * (f == 0))
        cam((lerp(.95, -.4, ease(u)), lerp(-1.9, -1.5, u), lerp(1.15, 1.45, u)), (.12, .35, lerp(1.10, 1.18, u)), 30, roll=lerp(-.06, .05, u))
        return {}
    return anim


def coast(low=False):
    """A stretch of golden coast from above, sea on the left; two devices on buoys. Returns (Sea, [A, B lamps])."""
    K.world((.055, .070, .045), 1)
    H_.gradient((0, 120, -50), (420, 160), [(0, (.02, .08, .06)), (.34, (.75, .52, .16)), (.45, (.30, .40, .20)), (1, (.02, .15, .12))], 1.)
    K.light("SUN", (-8, -6, 11), 2.6, (1, .84, .54), .05, (0, 0, 0))
    SE = D.Sea(.35, (.016, .14, .105), x=60, y1=80)

    def h(x, y):
        e = x - 4.2 - 1.6 * math.sin(y * .33) - .7 * math.sin(y * .9 + 1)
        return (-1.2 + 1.1 * ease(seg(e, -1.2, .4)) + 1.1 * ease(seg(e, .3, 3)) + (K.fbm(x * .45, y * .45, 3, 5) * 1.7 + .6) * seg(e, 1.5, 6))
    g = K.terrain("cst", R.mat("cst", (.46, .33, .11), .95, bump=.5, bscale=3, col2=(.13, .26, .08), cscale=.8), (34, 60), 170, h, None)
    g.location = (12, 24, 0)
    g = [o for o in ()]
    return SE


def s_coast(S, T):
    """In the year 2010 devices near California heard a call like his. The camera comes over the sea along a gold coast in the morning; on the water two yellow listening devices rock, one near and one very far; a gold ring passes the first: its lamp goes on."""
    SE = coast()
    BS = [D.buoy() for _ in range(2)]
    PO = [(-.9, 3.2), (-3.4, 24)]
    gm = K.pbr("grg", (.95, .5, .08), .4, emit=(1, .48, .05), es=1.2)
    RG = [K.prim("torus", "rg", gm, None, major_radius=1, minor_radius=.022, major_segments=100) for _ in range(6)]

    def anim(t, lt, u):
        SE.tick(t)
        for i, (B, (x, y)) in enumerate(zip(BS, PO)):
            B[0].location = (x, y, SE.h(x, y, t))
            B[0].scale = ((.95, 1.7)[i],) * 3
            B[0].rotation_euler = (.08 * math.sin(lt * 1.6 + i), .08 * math.cos(lt * 1.3 + i), 0)
            on = u > (.25, .55)[i]
            for k in range(3):
                f = (lt * .5 + k / 3) % 1
                r = RG[3 * i + k]
                r.location = (x, y, .16 + .1 * i)
                s = (.3 + 2.6 * f) * (1, 2.4)[i] * on + 1e-4
                r.scale = (s, s, 1 - f + .01)
        cam((lerp(-4.2, .6, ease(u)), lerp(-4.6, -3.0, u), lerp(2.0, 3.6, u)), (lerp(.4, -.8, u), 9, lerp(.9, .3, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_odd(S, T):
    """And what is odd about that? Burghi, a receiver at each ear, the two cords wound round his neck, shrugs; the receivers nearly fall."""
    tk = D.studio(seed=4, sign=False)
    b = D.burghi()
    P1, P2 = D.Phone((-.45, -.02, .80), 1.1, .3), D.Phone((.45, -.02, .80), 1.1, -.3)
    CO = K.tube("cot", [(.24 * math.cos(a), .24 * math.sin(a), .008 * a) for a in np.linspace(0, 6 * PI, 60)], .013, D.REDB())
    D.key(1.6, (0, .4, 1.3))

    def anim(t, lt, u):
        tk(t)
        s = ease(seg(u, .25, .4)) * (1 - ease(seg(u, .7, .85)))
        bu(T, t, lt, b, 0, .85, .08 * math.sin(lt * 1.6), look=(.6 * math.sin(lt * 2.4), .1), wide=.5, brow=.8 * s, tilt=.14 * s, arms=(1.75 + .35 * s, 1.75 + .35 * s), blink=lt - .8)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        for P, sd in ((P1, -1), (P2, 1)):
            p = P.E.matrix_world.inverted() @ (H @ Vector((sd * .53, -.10, .20)))
            P.lift(p, (0, 1.25 * sd, 0))
        CO.location = H @ Vector((0, 0, -.30))
        cam((lerp(-.8, .6, ease(u)), lerp(-2.0, -1.7, u), lerp(1.5, 1.35, u)), (0, .5, 1.28), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_far(S, T):
    """The devices were very far from each other. A long wooden table with a sea chart that never ends; Ziad pulls a brass measuring tape from one yellow device: he runs, runs, gets smaller and smaller, the tape sings; the other device is a dot."""
    K.world((.040, .036, .018), 1)
    H_.gradient((0, 60, -20), (160, 70), [(0, (.02, .06, .045)), (.42, (.36, .25, .07)), (.6, (.05, .15, .10)), (1, (.015, .07, .06))], .9)
    K.prim("cube", "tb", D.WOOD(), None, loc=(0, 25, -.15), scale=(2.3, 30, .12), size=2, bevel=.03)
    ch = R.mat("cht", (.62, .54, .30), .9, bump=.15, bscale=10)
    K.prim("cube", "tb", ch, None, loc=(0, 25, -.02), scale=(1.95, 30, .012), size=2)
    gm = K.pbr("chl", (.08, .30, .19), .9)
    for i in range(30):
        K.tube("cl", [(-1.9 + .25 * j, 1 + 1.5 * i + .3 * math.sin(j * .7 + i), .004) for j in range(16)], .012, gm)
        K.prim("cube", "cl", D.WOOD(), None, loc=(1.78, 1 + 1.5 * i, .004), scale=(.14 if i % 5 else .26, .02, .004), size=2)
    BS = [D.buoy() for _ in range(2)]
    for B, (x, y) in zip(BS, ((-.9, 1.0), (-.6, 47))):
        B[0].location, B[0].scale = (x, y, .02), (.42,) * 3
    z = D.ziad((0, 0, 0), PI)
    z.scale = (.42,) * 3
    TP = K.mesh("tp", [(0, 0, 0)] * 4, [(0, 1, 3, 2)], K.pbr("tpe", (.95, .62, .08), .4, .3, emit=(1, .5, .05), es=.25), None)
    TM = K.mesh("tm", [(0, 0, 0)] * 240, [(4 * i, 4 * i + 1, 4 * i + 3, 4 * i + 2) for i in range(60)], D.BLACK(), None)
    K.light("AREA", (-4, -3, 6), 900, (1, .80, .46), 3, (0, 4, 0)).visible_glossy = False
    K.light("AREA", (4, 14, 8), 1700, (.55, 1, .70), 4, (0, 16, 0)).visible_glossy = False
    K.light("AREA", (-4, 34, 9), 2600, (1, .82, .48), 5, (0, 36, 0)).visible_glossy = False

    def anim(t, lt, u):
        y = 1.5 + 34 * ease(seg(u, .05, 1)) ** 1.4
        s = math.sin(lt * 13)
        z.location = (-.35, y, .06 * abs(s))
        z.rotation_euler = (0, .05 * s, PI)
        zi(T, t, z, (.30, -.25 - .25 * s, 1.15, -1.2, .5), (-.30, -.25 + .25 * s, 1.15, -1.2, .5), 1., brows=.4, lean=.12, blink=9)
        h = .42
        y0, y1 = 1.05, y - .05
        TP.data.vertices.foreach_set("co", np.array([(-.80, y0, h - .07), (-.80, y0, h + .0), (-.42, y1, h - .02), (-.42, y1, h + .05)], np.float32).ravel())
        TP.data.update()
        V_ = []
        for i in range(60):
            q = (i + 1) * .6 / max(.1, y1 - y0)
            q = min(q, 1)
            x, yy, zz = lerp(-.80, -.42, q) + .004, lerp(y0, y1, q), lerp(h - .035, h + .015, q)
            hh = (.030 if i % 5 == 4 else .015) * (q < 1)
            V_ += [(x, yy - .008, zz - hh), (x, yy - .008, zz + hh), (x, yy + .008, zz - hh), (x, yy + .008, zz + hh)]
        TM.data.vertices.foreach_set("co", np.array(V_, np.float32).ravel())
        TM.data.update()
        cam((lerp(.9, 1.25, u), lerp(-1.3, .2, ease(u)), lerp(.75, 1.7, u)), (-.25, lerp(2.2, 9, ease(u)), lerp(.42, .1, u)), 25, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_split(S, T):
    """And a whale is not in two places! Burghi tries to pull one plush whale to both ends of the desk at once: it becomes long as a sausage, longer, and springs back round his face."""
    tk = D.studio(seed=4, sign=False)
    b = D.burghi()
    n, m = 44, 28
    pl = R.mat("plu", (.10, .42, .36), .95, bump=.7, bscale=26, col2=(.16, .52, .40), cscale=2)
    W_ = K.mesh("plw", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)], pl, None)
    ey = [K.empty("pe", (0, 0, 0)) for _ in range(2)]
    for e in ey:
        K.prim("uv_sphere", "pe", D.CREAM(), e, scale=(.05, .035, .05), segments=30, ring_count=18)
        K.prim("uv_sphere", "pe", D.BLACK(), e, loc=(0, -.026, 0), scale=(.026, .018, .026), segments=24, ring_count=14)
    TA = K.empty("pt", (0, 0, 0))
    for s in (-1, 1):
        K.prim("uv_sphere", "pt", pl, TA, loc=(.07, s * .10, .02), rot=(0, 0, s * .6), scale=(.06, .13, .03), segments=30, ring_count=16)
    D.key(1.6, (0, .3, 1.2))

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .06, .62))
        r = seg(u, .66, .70)
        w = math.exp(-max(0, u - .70) * 14) * math.cos((u - .7) * 70) if u > .7 else 0
        L_ = lerp(.42, 1.42, k) * (1 - r) + .42 * r + .16 * w * r
        th = .19 * (.42 / L_) ** .55
        V_ = []
        zc, yc = 1.12, .22
        for j in range(n):
            q = j / (n - 1)
            x = lerp(-L_, L_, q)
            p = max(.02, math.sin(PI * min(1, q * .88 + .07))) ** .55 * (1 - .55 * q)
            sag = -.10 * (1 - k) * 0 - .05 * math.sin(PI * q) * (1 - k)
            for i in range(m):
                a = 2 * PI * i / m
                V_.append((x, yc + th * p * 1.2 * math.cos(a), zc + sag + th * p * 1.35 * math.sin(a) + .02 * math.sin(lt * 40 + q * 9) * k * (1 - r)))
        W_.data.vertices.foreach_set("co", np.array(V_, np.float32).ravel())
        W_.data.update()
        for e, s in zip(ey, (0, 1)):
            e.location = (-L_ * .70, yc - th * 1.10 + (0 if s == 0 else 2 * th * 1.10), zc + .035)
        TA.location = (L_, yc, zc)
        tr = .02 * math.sin(lt * 40) * k * (1 - r)
        bu(T, t, lt, b, tr, .88, 0, look=(math.sin(lt * 5) * .8 * (1 - r), -.2), wide=.4 + .7 * k, brow=-.4 + 1.2 * r, tilt=.10 * math.sin(lt * 4) * (1 - r) + .25 * w, arms=(1.5 + .25 * k, 1.5 + .25 * k), blink=9)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.5, -2.2, u), lerp(1.35, 1.5, u)), (0, .4, 1.2), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_scale(S, T):
    """Well done; so what does this mean? Ziad holds a balance: on the left pan one toy whale; on the right pan the two red telephones; the left side flies up; he waits for the answer and raises one eyebrow."""
    tk = D.studio(seed=4, sign=False)
    z = D.ziad((.0, .95, 0), 0)
    br = D.BRASS()
    BE = K.empty("bm", (0, .26, 1.66))
    K.tube("bm", [(-.78, 0, 0), (-.4, 0, .035), (0, 0, .05), (.4, 0, .035), (.78, 0, 0)], .022, br, BE, [.6, 1, 1.4, 1, .6])
    K.tube("po", [(0, .30, .80), (0, .30, 1.72)], .028, br)
    K.prim("cylinder", "po", br, None, loc=(0, .30, .82), radius=.17, depth=.05, vertices=60, bevel=.015)
    K.prim("uv_sphere", "po", D.REDB(), None, loc=(0, .30, 1.76), radius=.045, segments=30, ring_count=18)
    PN = []
    for s in (-1, 1):
        e = K.empty("pn", (0, 0, 0))
        V.lathe("pn", [(0, -.05), (.15, -.045), (.25, .0), (.26, .01), (.24, .008), (.14, -.03), (0, -.035)], br, e, n=60)
        for a in (0, 2 * PI / 3, 4 * PI / 3):
            K.tube("pn", [(.25 * math.cos(a + .5), .25 * math.sin(a + .5), 0), (0, 0, .46)], .005, br, e)
        PN.append((e, s))
    H = D.Whale(.050, D.MIXED, 1, (0, 0, .055), .3)
    H.E.parent = PN[0][0]
    for i, (x, r) in enumerate(((-.10, .5), (.11, -.3))):
        P = D.Phone((x, .02 * i, -.02), .62, r)
        P.E.parent = PN[1][0]
    D.key(1.6, (0, .4, 1.3))

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .05, .30))
        a = lerp(-.08, .30, k) + .07 * math.sin(lt * 5) * math.exp(-max(0, lt - 1) * .9)
        BE.rotation_euler.y = a
        for e, s in PN:
            p = BE.matrix_basis @ Vector((0, 0, 0))
            e.location = (.78 * s * math.cos(a), .26, 1.66 - .78 * s * math.sin(a) - .46)
            e.rotation_euler.y = .03 * math.sin(lt * 4 + s)
        zi(T, t, z, (.34, -.30, 1.02, -1.0, .8), None, 1., brows=.7 * seg(u, .4, .5), tilt=.10 * seg(u, .4, .55), blink=lt - 1.7)
        cam((lerp(-1.1, .7, ease(u)), lerp(-2.2, -1.9, u), lerp(1.35, 1.6, u)), (0, .5, 1.38), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_mirrors(S, T):
    """It means... that they are two?! The camera flies out of the window over the night sea: left on the horizon a gold tower of light goes up out of the water, and after a breath, very far to the right, a second one; under each of them the back of a whale."""
    import f1601_phone as F1
    SE = F1.night(.5, (0, 14))
    WH = [D.Whale(.8, D.MIXED, i, (x, y, -.62), r) for i, (x, y, r) in enumerate(((-4.6, 9, .5), (6.2, 15, PI - .4)))]
    SP = [W.Dots(420, (1, .74, .34), 1.6, "sp%d" % i) for i in range(2)]
    A = np.random.default_rng(3).random((420, 4))
    LI = []
    for x, y in ((-5.8, 8.4), (7.9, 14.6)):
        l = K.light("POINT", (x, y - .5, 2.4), 1, (1, .62, .20), .4)
        l.visible_glossy = True
        LI.append(l)

    def anim(t, lt, u):
        SE.tick(t)
        for i, (H, s) in enumerate(zip(WH, SP)):
            k = lt - (.35, 1.25)[i]
            H.E.location.z = -.75 + .30 * math.exp(-((k - .5) / .7) ** 2)
            H.bend(lt * 1.5 + i, .1)
            o = H.E.matrix_basis @ Vector((-3.4, 0, .75))
            f = np.clip((k - .55 * A[:, 0]) / 1.5, 0, 1)
            r = .10 + .75 * f * A[:, 1]
            an = 2 * PI * A[:, 2]
            zz = (3.6 + 1.2 * A[:, 3]) * (1.9 * f - 1.35 * f * f)
            s.set(np.column_stack([o.x + r * np.cos(an), o.y + r * np.sin(an), np.maximum(-.3, .1 + zz)]), (.022 + .045 * A[:, 1]) * (f > 0) * (1 - f) ** .5)
            LI[i].data.energy = 500 * math.exp(-((k - .7) / .6) ** 2) + .1
        cam((lerp(-1.6, .9, ease(u)), lerp(-4.6, -3.0, u), lerp(1.3, 3.4, u)), (lerp(-1.6, .9, u), 11, lerp(1.5, 1.3, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_dolls(S, T):
    """Perhaps two; and perhaps more. A wooden nesting whale on the desk: Ziad lifts the lid; in it is another whale; he lifts its lid: another one; at last a small one that peeps."""
    tk = D.studio(seed=4, sign=False)
    z = D.ziad((.0, 1.0, 0), 0)
    D.key(1.8, (0, .3, 1.1))
    DO = []
    cs = [((.06, .34, .28), (.90, .62, .14)), ((.66, .30, .04), (.92, .80, .48)), ((.10, .40, .16), (.92, .56, .10)), ((.66, .10, .02), (.95, .78, .36))]
    for i, (c, c2) in enumerate(cs):
        s = 1 - .235 * i
        m, g = R.mat("dl%d" % i, c, .22, coat=1.), R.mat("dg%d" % i, c2, .25, .3, coat=1.)
        lo, up = K.empty("lo", (0, 0, 0)), K.empty("up", (0, 0, 0))
        lo.scale = up.scale = (s,) * 3
        V.lathe("dl", [(0, -.26), (.12, -.26), (.24, -.20), (.31, -.08), (.32, 0), (.30, 0), (.28, -.08), (.2, -.17), (0, -.2)], m, lo, n=70)
        V.lathe("dl", [(.32, 0), (.31, .09), (.25, .21), (.13, .30), (0, .33), (0, .30), (.12, .27), (.23, .19), (.29, .08), (.30, 0)], m, up, n=70)
        K.prim("torus", "dl", g, lo, loc=(0, 0, -.012), major_radius=.318, minor_radius=.012, major_segments=80)
        V.lathe("dl", [(.316, -.09), (.29, -.13), (.23, -.205), (.14, -.258), (.14, -.262), (.24, -.21), (.30, -.13), (.322, -.09)], g, lo, n=70)
        for sd in (-1, 1):
            K.prim("uv_sphere", "dl", D.CREAM(), up, loc=(sd * .115, -.272, .10), scale=(.055, .03, .055), segments=30, ring_count=18)
            K.prim("uv_sphere", "dl", D.BLACK(), up, loc=(sd * .110, -.298, .10), scale=(.028, .012, .028), segments=24, ring_count=14)
            K.prim("uv_sphere", "dl", m, lo, loc=(sd * .34, -.05, -.05), rot=(0, sd * .7, 0), scale=(.13, .06, .025), segments=30, ring_count=16)
            K.prim("uv_sphere", "dl", m, lo, loc=(sd * .09, .33, -.10), rot=(.4, 0, sd * .5), scale=(.12, .07, .02), segments=30, ring_count=16)
        K.tube("dl", [(.12 * math.cos(a), -.315 + .02 * abs(math.cos(a)), .005 + .035 * math.sin(a)) for a in np.linspace(PI + .2, 2 * PI - .2, 10)], .006, D.BLACK(), up)
        DO.append((lo, up, s))

    def anim(t, lt, u):
        tk(t)
        base = .80
        hx = None
        for i, (lo, up, s) in enumerate(DO):
            z0 = base + .26 * s + .012 * i
            rise = ease(seg(u, .08 + .22 * (i - 1), .20 + .22 * (i - 1))) if i else 1.
            zc = z0 + (.22 * (1 - .235 * (i - 1)) * rise if i else 0)
            lo.location = (0, .15, zc)
            f = ease(seg(u, .08 + .22 * i, .26 + .22 * i)) if i < 3 else 0
            sd = 1 if i % 2 == 0 else -1
            p = Vector((0, .15, zc)).lerp(Vector((sd * (.75 + .05 * i), .12, base + .02)), ease(seg(f, .35, 1)))
            up.location = p + Vector((0, 0, .42 * math.sin(PI * min(1, f * 1.0))))
            up.rotation_euler = (0, sd * .25 * math.sin(PI * f), 0)
            if i < 3 and 0 < f < 1:
                hx = (up.location, sd)
        ws = seg(u, .74, .80) * math.sin(lt * 16) * .10
        DO[3][0].rotation_euler.z = DO[3][1].rotation_euler.z = ws
        P = (.38, -.42, 1.10)
        Q = (-.38, -.42, 1.10)
        if hx:
            q = hx[0] - z.location + Vector((0, -.06, .33))
            if hx[1] > 0:
                P = (max(.05, q.x + .03), q.y, min(1.6, q.z))
            else:
                Q = (min(-.05, q.x - .03), q.y, min(1.6, q.z))
        zi(T, t, z, P + (-1.3, .5), Q + (-1.3, .5), 1., brows=.6, pitch=.12, blink=lt - 2.2)
        cam((lerp(-.9, .7, ease(u)), lerp(-1.95, -1.6, u), lerp(1.45, 1.65, u)), (0, .3, 1.22), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_dance(S, T):
    """Not lonely! Not lonely! Burghi rides on the chair with wheels through the studio, scarf flying, throws all his paper hearts and letters into the air; a tin on each claw; he spins."""
    tk = D.studio(seed=4, sign=True, bench=False)
    b = D.burghi()
    CH = K.empty("cha", (0, 0, 0))
    K.prim("cylinder", "ca", D.LEATH(), CH, loc=(0, 0, .30), radius=.40, depth=.10, vertices=60, bevel=.03)
    K.tube("ca", [(0, 0, .26), (0, 0, .10)], .03, D.BRASS(), CH)
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("ca", [(0, 0, .12), (.34 * math.cos(a), .34 * math.sin(a), .07)], .02, D.BRASS(), CH)
        K.prim("uv_sphere", "ca", D.BLACK(), CH, loc=(.34 * math.cos(a), .34 * math.sin(a), .035), radius=.035, segments=16, ring_count=10)
    q = random.Random(2)
    PA = []
    ms = [D.CREAM(), D.MUST(), D.REDB(), R.mat("pgr", (.10, .42, .18), .8)]
    for i in range(70):
        e = K.prim("cube", "pa", ms[i % 4], None, scale=(q.uniform(.03, .07), .002, q.uniform(.03, .05)), size=2)
        PA.append((e, q.uniform(0, 2 * PI), q.uniform(.3, 1.7), q.uniform(0, 1), q.uniform(1.6, 2.9)))
    D.key(1.8, (0, .6, 1.2))

    def anim(t, lt, u):
        tk(t, on=1.)
        a = lt * 4.6
        x, y = .45 * math.sin(lt * 2.2), .75 + .18 * math.sin(lt * 4.4)
        CH.location, CH.rotation_euler = (x, y, 0), (0, 0, a)
        fa = .9 * math.sin(lt * 2.6)
        bu(T, t, lt, b, x, y, fa, z=.36 + .05 * abs(math.sin(lt * 9)), look=(.3, .5), wide=.8, brow=.9, tilt=.16 * math.sin(lt * 9), arms=(2.3 + .4 * math.sin(lt * 9), 2.3 - .4 * math.sin(lt * 9)), blink=9)
        for e, an, r, p, h in PA:
            f = (lt * .42 + p) % 1
            e.location = (r * math.cos(an) * (.4 + .6 * f) * 1.1, .7 + .8 * r * math.sin(an) * (.4 + .6 * f), .8 + h * (1.9 * f - 1.75 * f * f))
            e.rotation_euler = (lt * 5 + an, lt * 3 + p * 9, an)
        cam((lerp(1.2, -1.2, ease(u)), lerp(-3.4, -2.8, u), lerp(1.2, 1.9, u)), (0, .6, 1.25), 26, roll=lerp(.09, -.09, u))
        return {}
    return anim


def s_maybe(S, T):
    """This is not proven yet; but it is possible. Ziad catches one of the falling sheets out of the air, and holds a round glass before his eye that makes the eye as big as a saucer; behind him Burghi hangs head down over the chair and listens."""
    tk = D.studio(seed=4, sign=False)
    z = D.ziad((-.12, .75, 0), .0)
    b = D.burghi()
    GL = K.empty("gls", (0, 0, 0))
    K.prim("torus", "gl", D.BRASS(), GL, rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.012, major_segments=70)
    K.tube("gl", [(0, 0, -.11), (0, 0, -.30)], .014, D.WOOD(), GL)
    EY = K.empty("bey", (0, .012, 0), GL)
    K.prim("uv_sphere", "gl", D.CREAM(), EY, scale=(.098, .018, .098), segments=50, ring_count=24)
    IR = K.empty("iri", (0, -.015, 0), EY)
    K.prim("uv_sphere", "gl", R.mat("iri", (.30, .14, .03), .3, coat=1.), IR, scale=(.050, .012, .050), segments=40, ring_count=20)
    K.prim("uv_sphere", "gl", D.BLACK(), IR, loc=(0, -.007, 0), scale=(.026, .010, .026), segments=30, ring_count=16)
    LDI = K.prim("uv_sphere", "gl", R.mat("lid", (.20, .095, .045), .6), EY, loc=(0, -.006, .085), scale=(.100, .024, .045), segments=40, ring_count=20)
    D.key(1.7, (0, .5, 1.4))
    PA = K.prim("cube", "pa", D.CREAM(), None, scale=(.09, .002, .12), size=2)

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .10, .28))
        zi(T, t, z, (.20, -.36, lerp(1.0, 1.40, k), -1.7, .4), (-.42, -.30, 1.25, -1.6, .4), 1., brows=.5, yaw=.05, tilt=-.05, blink=9)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.055, -.24, lerp(1.2, 1.585, k)))
        GL.location, GL.rotation_euler = h, (0, .5 - .45 * k, 0)
        IR.location = (.030 * math.sin(lt * 2.3), -.015, -.01)
        LDI.location.z = .085 - .08 * math.exp(-((lt - 2.2) / .09) ** 2)
        PA.location, PA.rotation_euler = z.matrix_world @ Vector((-.44, -.36, 1.40)), (.15, .1 * math.sin(lt * 2), .2)
        C.act(t, 0., look=(.4, .3), wide=.5, brow=.6, arms=(1.9, 1.9), blink=lt - 1.4)
        b.location, b.rotation_euler = (.80, 1.35, 0), (0, .10 * math.sin(lt * 2), -.3)
        cam((lerp(.85, -.15, ease(u)), lerp(-1.6, -1.15, u), lerp(1.45, 1.6, u)), (.06, .5, lerp(1.42, 1.50, u)), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def panel():
    """The switchboard: a tall wooden wall with six rows of brass holes, small lamps over them; two bells. Returns lamps' strengths, hole(i, j) position."""
    K.prim("cube", "pn", R.mat("pnm", (.24, .11, .035), .5, bump=.2, bscale=10, coat=.4), None, loc=(0, 1.2, 1.35), scale=(1.5, .06, .95), size=2, bevel=.02)
    for z in (.37, 2.33):
        K.prim("cube", "pn", D.WOOD(), None, loc=(0, 1.13, z), scale=(1.58, .14, .06), size=2, bevel=.02)
    K.prim("cube", "pn", D.WOOD(), None, loc=(0, .85, .72), scale=(1.55, .36, .035), size=2, bevel=.015)
    LM = []
    for j in range(5):
        for i in range(11):
            x, z = -1.25 + .25 * i, 1.0 + .26 * j
            K.prim("torus", "ho", D.BRASS(), None, loc=(x, 1.135, z), rot=(PI / 2, 0, 0), major_radius=.034, minor_radius=.012, major_segments=30)
            K.prim("cylinder", "ho", D.BLACK(), None, loc=(x, 1.137, z), rot=(PI / 2, 0, 0), radius=.03, depth=.01, vertices=24)
            m = K.pbr("lm%d%d" % (i, j), (.5, .30, .06), .3, emit=(1, .52, .07), es=.1)
            K.prim("uv_sphere", "ho", m, None, loc=(x, 1.13, z + .085), radius=.018, segments=16, ring_count=10)
            LM.append(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    return LM, lambda i, j: Vector((-1.25 + .25 * i, 1.08, 1.0 + .26 * j))


def s_board(S, T):
    """I will connect the two lines! Talk, my friends! An old switchboard, a hundred holes and lamps; Burghi, cords round his neck, pulls the left plug out and the right plug out, runs left, runs right, and brings the two brass plugs together."""
    K.world((.030, .026, .015), 1)
    K.prim("cube", "wl", R.mat("wlb", (.035, .15, .095), .9, bump=.2, bscale=6), None, loc=(0, 1.8, 2), scale=(6, .1, 3), size=2)
    K.prim("cube", "fl", D.WOOD(), None, loc=(0, 1, -.05), scale=(6, 5, .05), size=2)
    LM, HO = panel()
    b = D.burghi()
    P1, P2 = plug(), plug(m=R.mat("plg2", (.06, .40, .16), .3, coat=1.))
    CB = [K.tube("cb", [(0, 0, 0)] * 7, .014, m) for m in (D.REDB(), R.mat("plg2b", (.06, .40, .16), .5))]
    for x, c in ((-2.0, 1), (2.0, 2)):
        D.Phone((x * .62, .82, .75), .9, .3 if x < 0 else -.3)
    K.light("AREA", (-2.2, -1.8, 3.1), 130, (1, .78, .44), 1.4, (0, .8, 1.2)).visible_glossy = False
    K.light("AREA", (2.4, -1.4, 2.6), 70, (.45, 1, .70), 1.3, (0, .8, 1.2)).visible_glossy = False
    q = np.random.default_rng(5).random(55) * 6

    def anim(t, lt, u):
        for i, e in enumerate(LM):
            e.default_value = .12 + 2.6 * (math.sin(lt * 3.1 + q[i]) > .86)
        k = ease(seg(u, .42, .80))
        x = .55 * math.sin(seg(u, 0, .42) * 2 * PI) * (1 - k)
        s = abs(math.sin(lt * 10)) * (1 - k)
        y = .02
        bu(T, t, lt, b, x, y, lerp(0, .0, k), z=.10 + .04 * s, look=(math.sin(lt * 4) * (1 - k), -.3 * k), wide=.6 + .4 * k, brow=.6, tilt=.08 * math.sin(lt * 10) * (1 - k), arms=(lerp(1.9, 1.45, k), lerp(1.9, 1.45, k)), blink=lt - 2.6)
        g = lerp(.42, .085, k)
        for P, c, sd, hx in ((P1, CB[0], -1, -1.25), (P2, CB[1], 1, 1.25)):
            tr = .006 * math.sin(lt * 45 + sd) * k
            P.location = (x + sd * g, y - .50, lerp(1.22, .96, k) + .10 * (1 - k) * math.sin(lt * 7 + sd) + tr)
            P.rotation_euler = (0, 0, -sd * PI / 2)
            e_ = P.location + Vector((sd * .10, 0, 0))
            h = Vector((hx, .75, .80))
            for i, bp in enumerate(c.data.splines[0].bezier_points):
                a = i / 6
                bp.co = e_.lerp(h, a) + Vector((0, -.12 * math.sin(PI * a), -.30 * math.sin(PI * a)))
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.0, -2.0, u), lerp(1.6, 1.25, u)), (lerp(.1, 0, u), .2, lerp(1.25, 1.10, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_answer(S, T):
    """Two low voices; a pause; an answer. The brass plugs touch: click, a gold spark; two threads of gold run towards each other over the dark sea, and where they meet, they begin to swing together; Burghi and Ziad, small, at the window, do not breathe."""
    import f1601_phone as F1
    SE = F1.night(.10, (0, 15))
    LH, bm = D.lighthouse()
    LH.location, LH.scale = (-3.8, 12, 0), (.62,) * 3
    V1, V2 = D.Voice(300), D.Voice(300, (1, .30, .05))
    a = np.linspace(0, 1, 240)
    WH = [D.Whale(.7, D.MIXED, i, (x, y, -.60), r) for i, (x, y, r) in enumerate(((-9.6, 14, PI - .3), (9.6, 14, .3)))]
    l = K.light("POINT", (0, 7.5, 1.4), 1, (1, .62, .20), .3)

    def anim(t, lt, u):
        SE.tick(t * .5)
        bm(lt * .6, 1.)
        s1, s2 = seg(u, .02, .40), seg(u, .42, .72)
        m = ease(seg(u, .72, .9))
        h1 = lerp(.02, .60, s1)
        h2 = lerp(.02, .60, s2)
        y = 11 - 3.5 * np.sin(a * PI * .5)
        zz = .55 + 1.05 * np.sin(a * PI * .5)
        V1.set(np.column_stack([lerp(-7.6, 1.2, a), y, zz]), t, .16, .034, lambda q: 1 / (1 + math.exp((q - h1 * 1.75) / .02)), 22, 7)
        V2.set(np.column_stack([lerp(7.6, -1.2, a), y, zz + .02]), t, .16, .034, lambda q: 1 / (1 + math.exp((q - h2 * 1.75) / .02)), 22, 7)
        l.data.energy = 1 + 420 * m * (.8 + .2 * math.sin(lt * 8))
        for i, H in enumerate(WH):
            H.E.location.z = -.60 + .16 * math.sin(lt * 1.1 + 2 * i)
            H.bend(lt * 1.4 + i, .1)
        cam((lerp(-2.4, .8, ease(u)), lerp(-5.0, -3.4, u), lerp(1.2, 2.4, u)), (0, 9, lerp(1.5, 1.6, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim
