"""FILM 24, scene 14: who is the danger? A wheel track on a floor that nobody has walked on for five million years."""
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
SOURCES = [(3, 3, "BBC Wildlife")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_rush)), dict(t0=g(0, .40), f=live(s_spots)), dict(t0=w(1) - .3, f=live(s_tracks)), dict(t0=g(1, .55), f=live(s_guests)), dict(t0=w(2) - .3, f=live(s_feared)), dict(t0=g(2, .50), f=live(s_wheel)), dict(t0=w(3) - .3, f=live(s_spoil)), dict(t0=g(3, .44), f=live(s_locked)), dict(t0=g(3, .66), f=live(s_few)),
            dict(t0=e(3) + .1, f=live(s_wipe)), dict(t0=w(4) - .3, f=live(s_nosale)), dict(t0=w(5) - .3, f=live(s_price)), dict(t0=w(6) - .3, f=live(s_notmine)), dict(t0=e(6) + .1, f=live(s_tear)), dict(t0=e(6) + (w(7) - e(6)) * .55, f=live(s_shut)), dict(t0=w(7) - .3, f=live(s_blank)),
            dict(t0=w(8) - .3, f=live(s_not)), dict(t0=w(9) - .3, f=live(s_breathe)), dict(t0=w(10) - .3, f=live(s_ah))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def room(seed, k=.8, doors=((-1.9, 1.4, .95), (2.0, 1.3, .85)), kind=0, **kw):
    return U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=seed, kind=kind, k=k, doors=doors, puddles=0, stones=kw.pop("stones", 5), **kw)


def red(par, loc):
    """The red lamp of the mask tin; returns the light."""
    l = K.light("POINT", loc, 0, (1, .26, .05), .10)
    l.visible_glossy = False
    return l


def s_rush(S, T):
    """Alarm. Ziad and Burghi race through the hall towards the rope; red light jumps over the walls; breath like a bellows."""
    h = U.hall((3.4, 7.5, 3.2), (0, 2.6), seed=241, kind=0, k=.65, doors=((0, 1.4, 1.2),), puddles=0, stones=2)
    z, b = U.ziad(mask=True), U.burghi(lamp=False)
    TI = bpy.data.objects["btie"]
    LR = red(None, (0, -.6, 1.6))
    RP = U.Rope(.022)
    U.key(.5, (0, .5, 1.1))

    def anim(t, lt, u):
        ph = 12 * lt
        s = math.sin(ph)
        y = lerp(2.6, .55, ease(u))
        z.location, z.rotation_euler = (-.42, y, h(-.4, y) + .09 * abs(s)), (.18, .03 * s, .10 * s)
        zi(T, t, z, (.30, -.28 - .20 * s, 1.12 + .10 * s, -.3, .5), (-.30, -.28 + .20 * s, 1.12 - .10 * s, -.3, .5), 1, yaw=.1, pitch=.0, brows=.8, blink=9)
        bu(T, t, lt, b, .45, y + .25, .05, z=h(.4, y) + .07 * abs(math.sin(ph + 1)), look=(.3 * math.sin(3 * lt), -.1), wide=1.1, brow=1, tilt=.09 * math.sin(ph / 2), arms=(2.0 + .3 * s, 2.0 - .3 * s), blink=9)
        TI.rotation_euler = (-1.6 + .25 * math.sin(2 * ph), .3 * s, 0)
        LR.data.energy = 60 * (.5 + .5 * math.sin(11 * lt)) ** 2
        RP.set((1.02, .15, 4), (1.02 + .05 * math.sin(3 * lt), .10, .25))
        cam((lerp(.45, -.25, ease(u)), lerp(-2.05, -1.80, u), lerp(1.0, 1.15, u) + .02 * abs(s)), (0, .7, lerp(1.0, 1.05, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def trail(h, P, wd=.055, seed=1, n=160, dark=(.060, .036, .012)):
    """A wheel track of dark earth along the points P, with the pattern of the tyre, lying on the floor h."""
    x = np.linspace(0, 1, n)
    px, py = (np.interp(x, np.linspace(0, 1, len(P)), [p[i] for p in P]) for i in (0, 1))
    k = np.ones(15) / 15
    px, py = (np.convolve(np.pad(a, 7, mode="edge"), k, "valid") for a in (px, py))
    dx, dy = np.gradient(px), np.gradient(py)
    l = np.hypot(dx, dy) + 1e-6
    V_, F_ = [], []
    for i in range(n - 1):
        for s in (-1, 1):                                             # slanting lugs left and right
            if i % 2:
                continue
            a = len(V_)
            nx, ny, tx, ty = -dy[i] / l[i], dx[i] / l[i], dx[i] / l[i], dy[i] / l[i]
            st = l[i] * 1.25
            for u_, v_ in ((.08, 0), (1, .9), (1, 1.9), (.08, 1.)):
                qx, qy = px[i] + s * nx * wd * u_ + tx * st * v_, py[i] + s * ny * wd * u_ + ty * st * v_
                V_.append((qx, qy, h(qx, qy) + .008))
            F_.append((a, a + 1, a + 2, a + 3))
    return K.mesh("trk", V_, F_, mat("u_ert", dark, .95, bump=1., bscale=30), None, smooth=False)


def soles(h, P, dark=(.060, .036, .012)):
    """Shoe prints (x, y, rotation) of dark earth."""
    m = mat("u_ert", dark, .95, bump=1., bscale=30)
    for i, (x, y, r) in enumerate(P):
        s = (-1) ** i
        for cx, cy, a, b_ in ((0, .055, .040, .070), (s * .005, -.075, .032, .036)):
            V_ = []
            for j in range(26):
                q = 2 * PI * j / 26
                u_, v_ = cx + a * math.cos(q), cy + b_ * math.sin(q)
                X_, Y_ = x + u_ * math.cos(r) - v_ * math.sin(r), y + u_ * math.sin(r) + v_ * math.cos(r)
                V_.append((X_, Y_, h(X_, Y_) + .008))
            K.mesh("sol", V_, [tuple(range(26))], m, None, smooth=False)


def s_spots(S, T):
    """Faster!... Wait. What are these spots on the floor? He brakes; his lamp falls on the pale floor: a dark zigzag track runs from us, in a curve, right to his own wheel."""
    h = room(242, .75, kind=1, stones=3)
    trail(h, ((-1.6, -1.2), (-.9, -.5), (-1.1, .3), (-.3, .2), (.1, .55)))
    soles(h, [(1.3 - .28 * i, -.8 + .22 * i, 1.0) for i in range(6)])
    b = U.burghi(lamp=False)
    LS = K.light("SPOT", (.2, .1, 1.9), 130, (1, .82, .50), .05, (-.7, -.2, 0), None, 52, .4)
    U.key(.55, (0, .4, .9))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, 0, .18)) ** 3
        bu(T, t, lt, b, lerp(1.0, .10, k), .55, lerp(-.8, -.25, k), z=h(.1, .5), look=(-.6, lerp(.1, -.9, seg(u, .15, .3))), wide=1.1, brow=.8, tilt=lerp(.30, .02, k), nod=.20 * seg(u, .15, .35), arms=(1.6, 1.3), blink=lt - 1.2)
        cam((lerp(-.10, -.50, ease(u)), lerp(-1.55, -1.70, u), lerp(1.65, 1.45, u)), (lerp(.05, -.22, u), .25, lerp(.78, .66, u)), 19, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_tracks(S, T):
    """These are our tracks. Earth that we brought with us... Ziad kneels, puts one finger on the dark crumbs, lifts it into the light."""
    h = room(243, .8, kind=1, stones=3)
    trail(h, ((-1.8, .9), (-.9, .35), (.1, .10), (1.0, .2), (2.0, .7)))
    soles(h, [(-1.2 + .33 * i, -.35 + .04 * (-1) ** i, -PI / 2) for i in range(4)])
    z = U.ziad(mask=True)
    q = random.Random(3)
    m = mat("u_ert", (.060, .036, .012), .95, bump=1., bscale=30)
    for i in range(60):
        x, y = q.gauss(.1, .5), q.gauss(.12, .10)
        K.prim("ico_sphere", "crb", m, None, loc=(x, y, h(x, y) + .008), radius=q.uniform(.006, .020), subdivisions=1)
    U.key(.65, (0, .4, .9))
    LF = K.light("AREA", (.7, -1.0, 1.1), 24, (1, .84, .54), .5, (0, .4, .7))
    LF.visible_glossy = False

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.10, .68, h(0, .6) - .58), (.30, 0, .10)
        k = ease(seg(u, .35, .65))
        zi(T, t, z, None, (lerp(-.12, -.10, k), lerp(-.52, -.44, k), lerp(.72, 1.02, k), -.4, .5), 1, yaw=lerp(-.1, .05, k), pitch=lerp(.42, .18, k), brows=.5, lids=-.1, blink=lt - .9)
        cam((lerp(.60, -.15, ease(u)), lerp(-1.25, -1.05, u), lerp(.75, .82, u)), (lerp(.0, -.04, u), .35, lerp(.45, .68, ease(u))), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


GERM = (((.55, .30, .06), 0), ((.16, .38, .12), 1), ((.62, .20, .04), 2), ((.44, .42, .10), 3))


class Germ:
    """A tourist too small to see: a hairy bean, a sun hat, a camera or a suitcase. set(t)."""

    def __init__(self, loc, s=1., i=0, rot=0.):
        E = self.E = K.empty("grm", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        self.z, self.i = loc[2], i
        c, k = GERM[i % 4]
        m = K.pbr("u_grm%d" % k, c, .25, coat=1., sss=.3)
        B = self.B = K.empty("gmb", (0, 0, .16), E)
        K.prim("uv_sphere", "gm", m, B, scale=(.12, .11, .16) if k % 2 else (.14, .12, .13), segments=36, ring_count=24)
        q = random.Random(i)
        for j in range(18):
            a, b_ = q.uniform(0, 6.28), q.uniform(-.9, .5)
            r = .12 * math.cos(b_)
            if math.sin(a) > -.75:
                K.tube("gm", [(r * math.cos(a), r * math.sin(a), .13 * math.sin(b_)), (1.4 * r * math.cos(a), 1.4 * r * math.sin(a), .17 * math.sin(b_)), (1.65 * r * math.cos(a + .2), 1.65 * r * math.sin(a + .2), .16 * math.sin(b_) - .02)], .006, m, B, [1, .7, .3])
        for x in (-.045, .045):
            K.prim("uv_sphere", "gm", U.CREAM(), B, loc=(x, -.105, .035), radius=.034, segments=20, ring_count=14)
            K.prim("uv_sphere", "gm", U.INK(), B, loc=(x * .95, -.134, .037), radius=.014, segments=14, ring_count=8)
        K.tube("gm", [(-.035, -.125, -.035), (0, -.132, -.055), (.035, -.125, -.035)], .007, mat("x_drm", (.16, .03, .012), .5), B)
        if k in (0, 2):
            st = K.pbr("u_grh", (.70, .50, .18), .85, bump=.6, bscale=50)
            V.lathe("gm", [(.17, .095), (.165, .105), (.085, .115), (.08, .19), (0, .20)], st, B, n=40)
        if k in (1, 2):
            C_ = K.empty("gmc", (0, -.15, -.035), B)
            K.prim("cube", "gm", U.INK(), C_, scale=(.045, .022, .028), size=2, bevel=.006)
            K.prim("cylinder", "gm", U.BRASS(), C_, loc=(0, -.03, 0), rot=(PI / 2, 0, 0), radius=.018, depth=.025, vertices=20)
        else:
            C_ = K.empty("gmc", (.19, -.02, -.10), B)
            K.prim("cube", "gm", mat("u_bag", (.42, .17, .05), .6, bump=.4, bscale=30), C_, scale=(.030, .06, .05), size=2, bevel=.010)
            K.prim("torus", "gm", U.BRASS(), C_, loc=(0, 0, .06), rot=(0, PI / 2, 0), major_radius=.02, minor_radius=.005, major_segments=20)

    def set(self, t, k=1.):
        a = 7 * t + 1.7 * self.i
        self.E.location.z = self.z + .05 * k * abs(math.sin(a))
        self.B.rotation_euler = (0, .18 * k * math.sin(a), .25 * math.sin(1.3 * t + self.i))
        self.B.scale = (1 - .06 * k * math.sin(2 * a), 1 - .06 * k * math.sin(2 * a), 1 + .10 * k * math.sin(2 * a))


def s_guests(S, T):
    """...and in it guests that we cannot see. Between two clods of earth as high as houses: tourists. Hairy beans with sun hats, cameras, suitcases; they take photos of the cave."""
    U.hall((5.0, 4.6, 3.2), (0, 1.4), seed=244, kind=3, k=.75, doors=((0, 1.3, 1.1),), puddles=0, stones=2)
    m = mat("u_ert2", (.095, .052, .016), .95, bump=1.6, bscale=6, col2=(.045, .026, .010), cscale=2)
    q = random.Random(5)
    for x, y, r in ((-1.35, .9, .75), (1.45, 1.1, .85), (-.9, 2.1, .6), (.9, 2.3, .55), (0, 2.9, .7), (-1.0, .05, .20), (1.05, .10, .22)):
        o = K.prim("ico_sphere", "cld", m, None, loc=(x, y, r * .45), radius=r, subdivisions=5)
        p = np.array([v.co for v in o.data.vertices])
        o.data.vertices.foreach_set("co", (p * (1 + .22 * np.array([K.fbm(*(2.2 * a / r + x), 4) for a in p]))[:, None]).astype(np.float32).ravel())
    GR = [Germ((x, y, .02), s, i, r) for i, (x, y, s, r) in enumerate(((-.42, .30, 1.35, .3), (.05, .05, 1.2, -.1), (.50, .38, 1.4, -.4), (-.12, .85, 1.3, .1), (.42, 1.05, 1.2, .5), (-.62, .95, 1.1, -.2), (.95, .75, 1.1, -.6)))]
    FL = K.light("POINT", (.05, -.30, .35), 0, (1, .94, .74), .06)
    U.key(.68, (0, .5, .5))

    def anim(t, lt, u):
        for g in GR:
            g.set(t)
        FL.data.energy = 26 * sum(math.exp(-26 * (lt - a)) for a in (.7, 1.5, 1.9) if lt >= a)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.35, -1.05, u), lerp(.62, .45, u)), (lerp(-.10, .05, u), .4, lerp(.34, .32, u)), 22, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_feared(S, T):
    """I was afraid of them all the time. Now they sit together behind a stone and tremble: spider, snail, leech, two cooks; and all of them look at him."""
    h = room(245, .9, kind=3, stones=2)
    K.prim("uv_sphere", "stn", mat("u_rkk", (.34, .24, .09), .9, bump=1.2, bscale=8), None, loc=(.10, .72, .10), scale=(1.15, .36, .36), segments=60, ring_count=40)
    SP = U.Spider(s=1.0)
    SE, st = U.snail(.55)
    LE = U.Leech(.075, .9, 28)
    CS = [U.Cook((x, 1.02, .28), 0, .95, i) for i, x in enumerate((-.62, .30))]
    KG = U.King(1.4, .060, crown=True)
    U.key(.68, (0, .7, .7))

    def anim(t, lt, u):
        j = .008 * math.sin(55 * lt)
        SP.E.location, SP.E.rotation_euler = (-.16 + j, 1.10, .42), (0, 0, .1)
        SP.set(t, feel=.9, crouch=.25)
        SE.location, SE.rotation_euler = (.95 - j, 1.15, .34), (0, 0, PI + .55)
        st(t)
        LE.set([(-1.05 + j + .08 * math.sin(2 * t + 3 * f) * f, 1.10, .15 + .82 * f) for f in [1 - k / 8 for k in range(9)]], .15)
        for i, c in enumerate(CS):
            c.set(t + i, talk=.35, look=(0, .5), L=(.10, -.17, .16), R=(-.10, -.17, .16), hop=0, lean=.04 * math.sin(50 * lt + i))
        KG.lay(lambda s: (.62 + .03 * math.sin(6 * s + 3 * t) - j, .98 + .12 * s, .98 - .75 * s if s < .9 else .30), t, 2 * lt)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.10, -.85, u), lerp(.75, .85, u)), (lerp(.05, -.02, u), .95, lerp(.52, .58, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_wheel(S, T):
    """And the danger... was on my wheel? He sits down, turns the wheel up to his face: in the tyre thick earth, and on it they wave, tiny, with sun hats."""
    h = room(246, .85, kind=2, stones=3)
    b = U.burghi(lamp=False)
    WH = K.empty("whl", (0, 0, 0))
    K.prim("torus", "wh", K.pbr("u_tyr", (.035, .030, .022), .7, bump=.6, bscale=20), WH, rot=(0, PI / 2, 0), major_radius=.30, minor_radius=.085, major_segments=90, minor_segments=30)
    K.prim("cylinder", "wh", U.COPPER(), WH, rot=(0, PI / 2, 0), radius=.23, depth=.05, vertices=60, bevel=.01)
    K.prim("cylinder", "wh", U.BRASS(), WH, rot=(0, PI / 2, 0), radius=.05, depth=.12, vertices=30, bevel=.01)
    m = mat("u_ert2", (.095, .052, .016), .95, bump=1.6, bscale=16, col2=(.045, .026, .010), cscale=5)
    q = random.Random(4)
    for i in range(46):
        a = q.uniform(0, 6.283)
        x = q.uniform(-.06, .06)
        r = .375 - .9 * x * x
        K.prim("ico_sphere", "wh", m, WH, loc=(x, r * math.cos(a), r * math.sin(a)), scale=(1, 1, .8), rot=(a, 0, i), radius=q.uniform(.018, .042), subdivisions=2)
    GR = []
    for i in range(5):
        a = PI + .15 + .33 * (i - 1)
        g = Germ((0, 0, 0), .42, i)
        GR.append((g, a))
    U.key(.68, (0, .3, .9))
    LF = K.light("AREA", (-.6, -1.4, 1.5), 26, (1, .84, .54), .4, (.1, 0, .9))
    LF.visible_glossy = False

    def anim(t, lt, u):
        bu(T, t, lt, b, -.18, .62, .30, z=h(-.1, .6) - .02, look=(.55, -.45), wide=1.25, brow=.7, tilt=-.08, nod=.12, arms=(1.4, 1.8), blink=lt - 1.0)
        WH.location, WH.rotation_euler = (.36, .02, h(.3, 0) + .72), (0, 0, .12)
        for i, (g, a) in enumerate(GR):
            r = .40
            g.set(t + i, .8)
            g.E.location = WH.matrix_world @ Vector((.0, r * math.cos(a), -r * math.sin(a) + .0)) if False else Vector((.36 + .02 * math.sin(i), .02 + r * math.cos(PI / 2 + .40 * (i - 1.2)), h(.3, 0) + .72 + r * math.sin(PI / 2 + .40 * (i - 1.2)) + .02 * abs(math.sin(7 * t + i))))
            g.E.rotation_euler = (.40 * (i - 1.2), 0, .05)
        cam((lerp(.75, .10, ease(u)), lerp(-1.55, -1.10, ease(u)), lerp(1.20, 1.25, u)), (lerp(.05, .16, u), .15, lerp(.95, 1.02, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_spoil(S, T):
    """One foreign guest can spoil what has lived for millions of years. On the white mat a brown stain with a sun hat in it grows, runs, eats; the tiny cooks jump from floe to floe."""
    n = 150
    G_ = np.linspace(-1, 1, n)
    XX, YY = np.meshgrid(G_ * 2.2, G_ * 1.7 + .6)
    ns = np.array([[K.fbm(1.3 * a, 1.3 * b_, 3, 4) for a in G_ * 2.2] for b_ in G_ * 1.7 + .6])
    n2 = np.array([[K.fbm(3.4 * a, 3.4 * b_, 8, 3) for a in G_ * 2.2] for b_ in G_ * 1.7 + .6])
    o = K.mesh("mat", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], U.vcol("u_mat", .45, .5, 10), None)
    U.hall((6.4, 5.4, 3.2), (0, 1.4), seed=247, kind=2, k=.95, doors=((0, 1.5, 1.),), puddles=0, stones=0)
    g = Germ((-.35, .35, .10), 1.7, 0, .2)
    CS = [U.Cook((x, y, .08), r, .85, i) for i, (x, y, r) in enumerate(((.55, .15, -.5), (.95, .75, -.7), (.25, 1.25, -.1), (-1.05, 1.15, .6), (-.35, -.35, .1)))]
    A.air("harvest", .02)
    U.key(.7, (0, .5, .4))
    att = [None]

    def anim(t, lt, u):
        r = lerp(.12, 1.35, ease(u))
        d = np.hypot(XX + .35, (YY - .35) * 1.15) + .32 * ns + .12 * n2 - r
        k = 1 / (1 + np.exp(np.clip(d * 22, -40, 40)))
        z = .07 + .05 * ns + .02 * np.sin(3 * XX + 2 * t) * (1 - k) - .10 * k + .03 * n2 * k
        o.data.vertices.foreach_set("co", np.stack([XX, YY, z], -1).astype(np.float32).ravel())
        c = np.array((.80, .70, .46)) * (1 + .15 * ns[..., None]) * (1 - k[..., None]) + np.array((.13, .062, .016)) * (1 + .5 * n2[..., None]) * k[..., None]
        ed = np.exp(-(d / .06) ** 2)[..., None]
        c = np.clip(c * (1 - .6 * ed) + np.array((.42, .30, .03)) * .6 * ed, .004, 1)
        U.paint(o, c.reshape(-1, 3))
        o.data.update()
        g.set(t)
        for i, c_ in enumerate(CS):
            p = Vector(((.55, .95, .25, -1.05, -.35)[i], (.15, .75, 1.25, 1.15, -.35)[i], 0))
            v = p - Vector((-.35, .35, 0))
            far = max(v.length, r + .22)
            q = Vector((-.35, .35, 0)) + v.normalized() * far
            c_.z0 = .06
            c_.E.location.x, c_.E.location.y = q.x, q.y
            c_.set(t + i, talk=.9, look=(-.6, .2), L=(.21, -.04, .42), R=(-.21, -.04, .42), hop=abs(math.sin(9 * lt + i)) * 1.2)
        cam((lerp(.75, -.25, ease(u)), lerp(-1.65, -1.75, u), lerp(1.25, 1.65, u)), (lerp(-.05, .05, u), .5, lerp(.20, .10, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_locked(S, T):
    """That is why they closed the door. The lid falls shut, a chain runs through the wheel, a lock as big as a loaf snaps; on it sits the beetle as a guard, with folded arms."""
    h = U.field("harvest", 1., 21)
    z0 = h(0, .6)
    LD = U.Lid((0, .6, z0))
    CHN = [K.prim("torus", "chn", U.IRON(), None, major_radius=.036, minor_radius=.011, major_segments=26) for _ in range(26)]
    LK = K.empty("lck", (0, .05, z0 + .30))
    K.prim("cube", "lk", U.BRASS(), LK, loc=(0, 0, -.09), scale=(.105, .045, .085), size=2, bevel=.02)
    K.prim("cylinder", "lk", U.INK(), LK, loc=(0, -.046, -.085), rot=(PI / 2, 0, 0), radius=.018, depth=.006, vertices=24)
    K.prim("cube", "lk", U.INK(), LK, loc=(0, -.046, -.115), scale=(.007, .003, .022), size=2)
    SH = K.empty("shk", (0, 0, 0), LK)
    K.tube("lk", [(-.06, 0, -.02), (-.06, 0, .07), (0, 0, .12), (.06, 0, .07), (.06, 0, -.02)], .016, U.IRON(), SH)
    BG = U.Bug((.24, .30, z0 + .155), .2, .8, bag=False)
    U.key(.5, (0, .5, .4))

    def anim(t, lt, u):
        LD.set(1 - ease(seg(u, .0, .14)) if u < .14 else 0, .5 * math.exp(-9 * max(0, lt - .14 * lt / max(u, 1e-3))) if u > .14 else 0)
        k = ease(seg(u, .16, .55))
        for i, o in enumerate(CHN):
            f = i / 25
            a = -2.2 + 5.3 * f * k
            p = Vector((.30 * math.cos(a - PI / 2) * (1 + .1 * math.sin(4 * a)), .60 + .30 * math.sin(a - PI / 2), z0 + .235 + .012 * math.sin(5 * a)))
            st = Vector((1.9 + .06 * i, .2, z0 + .3 + .02 * math.sin(i)))
            o.location = st.lerp(p, ease(seg(u, .14 + .006 * i, .46 + .006 * i)))
            o.rotation_euler = (PI / 2 * (i % 2), .3, a)
        s = ease(seg(u, .50, .64))
        LK.location = Vector((.0, .16, lerp(z0 + 1.1, z0 + .30, s)))
        LK.rotation_euler = (-.55, .10 * math.exp(-8 * max(0, u - .64)) * math.sin(60 * u), 0)
        SH.location.z = .05 * (1 - seg(u, .68, .72))
        BG.set(t, None)
        BG.E.location.z = z0 + .155 + .12 * abs(math.sin(PI * seg(u, .70, .80)))
        cam((lerp(-.75, .20, ease(u)), lerp(-1.05, -.72, u), lerp(.82, .72, u) + z0), (.0, .42, lerp(.22, .20, u) + z0), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_few(S, T):
    """Only a few scientists may come in each year. A rope of brass posts before the lid, a long line of hats to the horizon; the beetle lets one in, one more; then the rope closes, and a hundred hats sigh."""
    h = U.field("harvest", 1., 22, clear=2.2)
    z0 = h(0, .6)
    LD = U.Lid((-.75, .95, z0), 1.1)
    LD.set(1.)
    G = K.light("POINT", (-.75, .95, z0 + .1), 14, (.60, 1, .40), .2)

    for i, x in enumerate((.05, .05)):
        y = (.45, 1.45)[i]
        V.lathe("pst", [(.13, 0), (.12, .03), (.03, .05), (.022, .62), (.045, .66), (.03, .72), (0, .74)], U.BRASS(), K.empty("pst", (x, y, h(x, y))), n=40)
    RP = K.tube("rpe", [(0, 0, 0)] * 6, .026, mat("u_crp", (.42, .055, .012), .95, bump=.8, bscale=60, col2=(.30, .035, .008), cscale=8), None)
    q = random.Random(5)
    HM = [K.pbr("u_ht%d" % i, c, .85, bump=.6, bscale=30) for i, c in enumerate(((.62, .44, .16), (.10, .24, .13), (.42, .15, .04), (.55, .50, .30), (.20, .13, .06)))]
    BM = [K.pbr("u_cb%d" % i, c, .85, bump=.3, bscale=40, sss=.05) for i, c in enumerate(((.66, .60, .42), (.16, .30, .20), (.50, .26, .08), (.30, .34, .12)))]
    PE = []
    for i in range(34):                                              # the line: wooden pegs with hats
        E = K.empty("peg", (0, 0, 0))
        hh = q.uniform(.62, .95)
        V.lathe("pg", [(0, 0), (.15, 0), (.17, .05), (.13, hh * .62), (.07, hh * .70), (.0, hh * .71)], BM[i % 4], E, n=30)
        K.prim("uv_sphere", "pg", K.pbr("u_pgh%d" % (i % 3), ((.58, .34, .16), (.24, .11, .045), (.70, .48, .28))[i % 3], .5, sss=.1), E, loc=(0, 0, hh * .82), radius=.115, segments=26, ring_count=18)
        V.lathe("pg", [(.20, hh * .88), (.20, hh * .895), (.115, hh * .91), (.10, hh * .99 + .06), (0, hh * 1.0 + .07)], HM[i % 5], E, n=36)
        PE.append((E, q.uniform(0, 6)))
    BG = U.Bug((.05, .20, h(0, .2)), .5, 1.6, bag=False)
    U.key(.55, (0, .8, .7))

    def anim(t, lt, u):
        op = ease(seg(u, .10, .18)) * (1 - ease(seg(u, .55, .63)))
        a, c = Vector((.05, .45, h(0, .4) + .66)), Vector((.05, 1.45 , h(0, 1.4) + .66))
        c2 = c.lerp(Vector((.05, .50, h(0, .4) + .10)), op)
        A.pts(RP, [tuple(a.lerp(c2, i / 5) - Vector((0, 0, .16 * math.sin(PI * i / 5)))) for i in range(6)])
        go = 2 * ease(seg(u, .16, .58))
        for i, (E, p) in enumerate(PE):
            s = i - go
            if i < 2:
                k = seg(u, .16 + .18 * i, .40 + .18 * i)
                x, y = lerp(.42 + .42 * i, -.75, ease(k)), .95
                z_ = h(x, y) + .06 * abs(math.sin(14 * k)) - 1.3 * seg(k, .82, 1.)
            else:
                f = .42 + .42 * s
                x, y = f + .3 * math.sin(.5 * f), .95 + .12 * max(0, f - 1.5) ** 1.5
                z_ = h(x, y) + .02 * abs(math.sin(6 * lt + p))
            sad = ease(seg(u, .64, .74)) * (i >= 2)
            E.location, E.rotation_euler = (x, y, z_), (.18 * sad, .05 * math.sin(3 * lt + p) * (1 - sad), PI / 2 + .3 * math.sin(p))
            E.scale = (1 + .06 * sad, 1 + .06 * sad, 1 - .12 * sad)
        BG.set(t, None)
        BG.E.rotation_euler.z = .5 + .3 * math.sin(4 * lt)
        cam((lerp(-1.25, -.30, ease(u)), lerp(-1.85, -2.25, u), lerp(1.05, 1.65, u) + z0), (lerp(-.25, .75, ease(u)), 1.1, lerp(.55, .50, u) + z0), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wipe(S, T):
    """Burghi stops. He goes back. With his beautiful orange tie he wipes the track from the floor, carefully, into a tin; the red lamp blinks; he wipes the last crumb too."""
    h = room(248, .85, kind=1, stones=3)
    b = U.burghi(lamp=False)
    TI = bpy.data.objects["btie"]
    TR = trail(h, ((-1.6, .0), (-.8, -.15), (.1, -.1), (1.1, .1), (1.9, .4)), .06)
    CLN = K.pbr("u_tie2", (.60, .26, .05), .7, bump=.5, bscale=40)
    RG = K.prim("uv_sphere", "rag", CLN, None, scale=(.13, .09, .035), segments=34, ring_count=20)
    TN = K.empty("tin", (0, 0, 0))
    V.lathe("tn", [(0, .01), (.12, .0), (.125, .16), (.132, .165), (.122, .17), (.115, .02), (0, .02)], U.COPPER(), TN, n=50)
    LR = red(None, (-1.2, -.2, 1.5))
    co = np.array([v.co for v in TR.data.vertices])
    U.key(.65, (0, .3, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .92))
        x = lerp(1.15, -1.0, k) + .12 * math.sin(11 * lt)
        c = co.copy()
        c[:, 2] -= .2 * (co[:, 0] > lerp(1.2, -1.4, k))
        TR.data.vertices.foreach_set("co", c.astype(np.float32).ravel())
        TR.data.update()
        y = -.10
        RG.location, RG.rotation_euler = (x, y, h(x, y) + .035), (0, 0, .4 * math.sin(11 * lt))
        bu(T, t, lt, b, x + .20, .42, -.05, z=h(x, .4) - .10, look=(-.2, -.8), wide=.5, brow=-.1, tilt=.05 * math.sin(11 * lt), nod=.34, arms=(1.15 + .1 * math.sin(11 * lt), 1.1), blink=lt - 1.3)
        TI.rotation_euler = (-.75, .25 * math.sin(11 * lt), 0)
        TN.location = (x + .62, .15, h(x + .6, .1) + .01)
        LR.data.energy = 26 * (.5 + .5 * math.sin(9 * lt)) ** 2
        cam((lerp(.55, -.55, ease(u)), lerp(-1.70, -1.50, u), lerp(1.05, .95, u)), (lerp(.45, -.35, ease(u)), .2, lerp(.55, .58, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nosale(S, T):
    """Ziad. I am not selling the house. Quite close, quite quiet; the straw hat in his claws; for the first time he does not wave with anything."""
    h = room(249, .75, kind=3, stones=3)
    b = U.burghi(lamp=False)
    HT = bpy.data.objects["bhat"]
    HT.hide_render = True
    for o in HT.children_recursive:
        o.hide_render = False
    r0, s0 = HT.location.copy(), HT.scale.copy()
    U.key(.65, (0, .3, 1.1))

    def anim(t, lt, u):
        bu(T, t, lt, b, .05, .45, -.12, z=h(0, .4), look=(lerp(0, .35, ease(seg(u, .10, .22))), lerp(-.5, .1, ease(seg(u, .05, .2)))), wide=.45, brow=-.45, tilt=.05, nod=.05, arms=(1.45, 1.45), blink=lt - 1.2)
        HT.location = Vector((0, -.42, -.42 + .01 * math.sin(3 * lt)))
        HT.rotation_euler = (.55, 0, .06 * math.sin(2 * lt))
        cam((lerp(-.35, .10, ease(u)), lerp(-1.55, -1.20, ease(u)), lerp(1.10, 1.20, u)), (.03, .35, lerp(1.02, 1.10, u)), 24, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_price(S, T):
    """And the new price? Ziad holds the tag with all the crossed out figures between two fingers; he smiles, because he knows the answer."""
    h = room(250, .8, kind=1, stones=3)
    z = U.ziad(mask=True)
    TG = U.Tag(None, (0, 0, 0), .8)
    TG.set(4)
    U.key(.68, (0, .4, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.10, .55, h(-.1, .5)), (0, 0, .08)
        g = Vector((.22, .02, h(0, 0) + 1.36))
        zi(T, t, z, A.grip(z, g, -.5, .6), None, 1, yaw=.12, pitch=.02, tilt=.06, brows=.55, blink=lt - .6)
        TG.E.location = g + Vector((.0, -.06, -.06))
        TG.E.rotation_euler = (0, .22 * math.sin(3.4 * lt), .15 * math.sin(2 * lt))
        cam((lerp(.40, .02, ease(u)), lerp(-1.25, -1.02, u), lerp(1.42, 1.48, u)), (lerp(.10, .04, u), .3, lerp(1.38, 1.42, u)), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_notmine(S, T):
    """It is not mine... to sell. He looks back into the hall: there they stand, all of them, spider, snail, worms, cooks, the tiny king on a stone, and wave him goodbye."""
    h = room(251, .95, kind=0, stones=2)
    b = U.burghi(lamp=False)
    SP = [U.Spider(s=.85), U.Spider(s=.6)]
    SE, st = U.snail(.5)
    WM = [U.Worm(.026) for _ in range(4)]
    LE = U.Leech(.06, .8, 26)
    CR = U.Crew([(-1.35, 1.25, .5, .9, 0), (-1.05, 1.75, .4, .85, 1), (-.60, 2.05, .2, .85, 2), (.55, 2.05, -.1, .9, 3), (1.0, 1.75, -.4, .85, 0), (1.35, 1.25, -.5, .9, 1)], h)
    K.prim("uv_sphere", "stn", mat("u_rkk", (.34, .24, .09), .9, bump=1.2, bscale=8), None, loc=(-.72, .95, .08), scale=(.30, .24, .20), segments=44, ring_count=28)
    KG = U.King(.62, .028, crown=True)
    U.key(.68, (0, .8, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .45))
        bu(T, t, lt, b, .30, .10, lerp(-.10, PI - .75, k) * 1, z=h(.3, .1), look=(lerp(0, .3, k), .05), wide=.4, brow=-.3, tilt=.05, arms=(1.2, lerp(1.2, 2.4 + .3 * math.sin(6 * lt), ease(seg(u, .55, .7)))), blink=lt - .7)
        CR.set(t, .4, look=(.2, .3), cheer=.8)
        SP[0].E.location, SP[0].E.rotation_euler = (-.05, 1.45, h(0, 1.4) + .02), (0, 0, .1)
        SP[1].E.location, SP[1].E.rotation_euler = (.85, 1.15, h(.8, 1.1) + .02), (0, 0, -.3)
        for i, s in enumerate(SP):
            s.set(t + i, feel=1., wag=.8)
        SE.location, SE.rotation_euler = (-.40, 1.15, h(-.4, 1.1) + .01), (0, 0, PI + .8)
        st(t)
        for i, wm in enumerate(WM):
            x, y = ((-1.65, 1.6), (-.30, 1.9), (.25, 1.85), (1.65, 1.55))[i]
            wm.set([(x + .10 * math.sin(5 * t + i + 5 * f) * f, y, h(x, y) + .02 + .75 * f) for f in [1 - j / 10 for j in range(11)]])
        LE.set([(1.25 + .12 * math.sin(4 * t + 3 * f) * f, .85, h(1.2, .8) + .02 + .70 * f) for f in [1 - j / 8 for j in range(9)]], .2)
        KG.lay(lambda s: (-.72 + .02 * math.sin(9 * s + 3 * t), .80 + .25 * s, .62 - .62 * s if s < .5 else .30), t, 2 * lt)
        cam((lerp(.85, -.10, ease(u)), lerp(-1.65, -1.85, u), lerp(1.05, 1.45, ease(u))), (lerp(.20, .0, u), 1.0, lerp(.90, .62, ease(u))), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_tear(S, T):
    """Paper tears. The sales contract goes into four, eight, sixteen pieces and snows over the straw hat; behind it an earnest, happy face."""
    h = U.field("harvest", 1., 23)
    z0 = h(0, .4)
    b = U.burghi()
    n = 90
    pm = K.pbr("u_ppr", (.80, .74, .54), .8)
    q = random.Random(6)
    PC = []
    for i in range(n):
        s = q.uniform(.02, .055)
        o = K.mesh("pc", [(-s, 0, -s * .8), (s * .8, 0, -s), (s, 0, s * .7), (-s * .7, 0, s)], [(0, 1, 2, 3)], pm, None, smooth=False)
        PC.append((o, q.uniform(-.16, .16), q.uniform(-.18, .18), q.uniform(-1, 1), q.uniform(-.5, .4), q.uniform(1.6, 3.), q.uniform(4, 12)))
    HF = [K.mesh("ct", [(0, 0, -.24), (.17, 0, -.24), (.17, 0, .24), (0, 0, .24), (.02, 0, .12), (-.015, 0, 0), (.02, 0, -.12)], [(0, 1, 2, 3, 4, 5, 6)], pm, None, smooth=False) for _ in range(2)]
    U.key(.68, (0, .3, 1.1))

    def anim(t, lt, u):
        d = lt / max(u, 1e-3)
        t1 = .34 * d
        g = lt - t1
        r = ease(seg(u, .12, .32))
        bu(T, t, lt, b, .0, .45, .05, z=z0, look=(0, -.2 if g < 0 else .5), wide=.8, brow=.9, tilt=.04 * math.sin(9 * lt), arms=(1.62 + .3 * r, 1.62 + .3 * r), blink=lt - .9)
        bpy.context.view_layer.update()
        for i, o in enumerate(HF):
            s = (1, -1)[i]
            c = claw(s)
            m = Vector((s * .02, -.12, z0 + .98)).lerp(c + Vector((-s * .10, -.10, 0)), r)
            o.location, o.rotation_euler = m, (0, s * .7 * r, 0 if s > 0 else PI)
            o.hide_render = g > 0
        for o, x, z_, vx, vy, vz, w_ in PC:
            o.hide_render = g <= 0
            if g > 0:
                f = min(g, .30)
                zz = z0 + 1.05 + z_ + vz * f - 3.2 * f * f - .75 * max(0, g - .30)
                o.location = (x + vx * f * 1.6 + .10 * math.sin(3 * g + w_), -.10 + vy * f * 1.5, max(z0 + .02, zz))
                o.rotation_euler = (w_ * g, 1.3 * w_ * g, w_)
        cam((lerp(-.40, .25, ease(u)), lerp(-1.65, -1.45, u), lerp(1.05, 1.15, u) + z0), (0, .3, lerp(1.0, 1.08, u) + z0), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_shut(S, T):
    """The iron lid falls, seen from inside: a round piece of evening sky gets narrow, a sickle, a hair of gold; boom; dust; green-gold dark, and somewhere a cook claps."""
    U.shaft(1.15, -9, .2, seed=12, k=.45, lamps=3)
    LD = U.Lid((0, 0, .1), 1.6)
    SK = K.prim("cylinder", "sky", K.pbr("u_sky9", (1, .62, .22), .9, emit=(1, .58, .18), es=1.3), None, loc=(0, 0, 9), radius=9, depth=.05, vertices=60)
    LS = K.light("SPOT", (.6, .3, 5.5), 2600, (1, .72, .34), .25, (0, 0, -4), None, 26, .4)
    n = 200
    D_ = W.Dots(n, (1, .80, .42), .7, "u_dsk")
    r_ = np.random.default_rng(4).random((n, 4))

    def anim(t, lt, u):
        k = seg(u, .12, .52) ** 2
        LD.set(1 - k, .8 * math.exp(-10 * max(0, u - .52)) if u > .52 else 0)
        g = max(0, u - .52)
        a = 6.283 * r_[:, 0] + .2 * t
        rr = .95 * np.sqrt(r_[:, 1])
        D_.set(np.column_stack([rr * np.cos(a), rr * np.sin(a), -.1 - 5 * r_[:, 3] * (.4 + 1.2 * g) - .4 * g]), (.004 + .009 * r_[:, 2]))
        z_ = lerp(-2.4, -4.0, ease(u))
        cam((.35 * math.sin(2.2 * u), -.45, z_), (0, .02, 0), 21, roll=lerp(-.35, .35, u))
        return {}
    return anim


def s_blank(S, T):
    """And what do we write on the sign? The board is empty; he has a brush behind his ear bolt, green paint on his nose, and waits for the word."""
    h = U.field("harvest", 1., 24)
    z0 = h(0, .4)
    E, P = U.board(None, (.42, .62, h(.4, .6)), -.10, 1.15)
    b = U.burghi()
    HD = bpy.data.objects["b_head"]
    gp = K.pbr("u_gpn", (.06, .30, .12), .2, coat=1.)
    K.prim("uv_sphere", "pnt", gp, HD, loc=(.05, -.30, .14), scale=(.05, .012, .04), segments=24, ring_count=14)
    BR = K.empty("brs", (0, 0, 0))
    K.prim("cylinder", "br", U.WALN(), BR, loc=(0, 0, -.02), radius=.014, depth=.30, vertices=18)
    K.prim("cylinder", "br", U.BRASS(), BR, loc=(0, 0, .15), radius=.018, depth=.05, vertices=20)
    V.lathe("br", [(.016, .17), (.026, .21), (.022, .26), (0, .31)], gp, BR, n=24)
    PT = K.empty("pot", (-.98, .05, h(-.9, 0)))
    V.lathe("pt", [(0, 0), (.13, 0), (.135, .20), (.145, .205), (.13, .21), (.125, .17), (0, .17)], U.COPPER(), PT, n=44)
    K.prim("cylinder", "pt", gp, PT, loc=(0, 0, .175), radius=.124, depth=.006, vertices=40)
    U.key(.7, (0, .4, 1.))

    def anim(t, lt, u):
        s = math.sin(3 * lt)
        bu(T, t, lt, b, -.45, .35, lerp(.45, .0, ease(seg(u, .30, .50))), z=z0, look=(lerp(.6, .1, seg(u, .3, .5)), .1), wide=.7, brow=.9, tilt=.09 * s, arms=(1.2, 2.1 + .12 * s), blink=lt - 1.1)
        bpy.context.view_layer.update()
        BR.location = claw(1) + Vector((.02, -.05, .08))
        BR.rotation_euler = (.1, -.35 + .2 * s, 0)
        cam((lerp(-.35, .15, ease(u)), lerp(-1.95, -1.70, u), lerp(1.0, 1.1, u) + z0), (lerp(-.08, .05, u), .4, lerp(1.0, 1.04, u) + z0), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_not(S, T):
    """Not for sale. And not for rent. He swings the board round: green letters, still wet, one drop runs; Ziad knocks in the last nail with his helmet."""
    h = U.field("harvest", 1., 25)
    z0 = h(0, .4)
    E, P = U.board("s24_not.png", (0, .50, h(0, .5)), 0., 1.25)
    z, b = U.ziad(), U.burghi()
    U.key(.72, (0, .4, 1.1))
    L_ = K.light("AREA", (0, -1.6, 1.9), 22, (1, .84, .56), .6, (0, .5, 1.2))
    L_.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .0, .30)
        P.rotation_euler.z = 2 * PI * (1 - (1 - k) ** 3) + .05 * math.sin(9 * lt) * math.exp(-3 * lt)
        z.location, z.rotation_euler = (-.98, .72, h(-.9, .7)), (0, 0, .35)
        hit = abs(math.sin(5 * lt)) * (u > .35) * (u < .75)
        zi(T, t, z, (.36, -.34, 1.30 + .12 * hit, -.2, .5), None, 1, yaw=.30, pitch=.04, brows=.4, blink=lt - .9)
        bu(T, t, lt, b, .98, .62, -.40, z=h(.9, .6), look=(-.6, .1), wide=.7, brow=.9, tilt=-.06, arms=(2.1, 1.2), blink=lt - 1.4)
        cam((lerp(.50, -.12, ease(u)), lerp(-2.05, -1.80, u), lerp(1.05, 1.18, u) + z0), (0, .4, lerp(1.10, 1.14, u) + z0), 21, roll=lerp(.05, -.02, u))
        return {}
    return anim


def s_breathe(S, T):
    """Breathe. This air that we never thank. Ziad has pushed the mask up; eyes shut, chest wide; the wind draws gold threads through the stubble and round his face; seeds fly."""
    h = U.field("harvest", 1.05, 26)
    z0 = h(0, .5)
    z = U.ziad()
    n = 170
    D_ = W.Dots(n, (1, .84, .48), .5, "u_see")
    r_ = np.random.default_rng(5).random((n, 4))
    TB = [K.tube("wnd", [(0, 0, 0)] * 12, .007, K.pbr("u_wnd", (1, .82, .44), .5, emit=(1, .74, .30), es=.7), None, [.1, .4, .7, .9, 1, 1, 1, 1, .9, .7, .4, .1]) for _ in range(7)]
    U.key(.7, (0, .4, 1.3))

    def anim(t, lt, u):
        br_ = math.sin(PI * seg(u, .05, .55))
        z.location, z.rotation_euler = (.0, .55, z0), (-.05 * br_, 0, lerp(.35, .10, u))
        zi(T, t, z, (.52, -.10, 1.02 + .10 * br_, -.1, .3), (-.52, -.10, 1.02 + .10 * br_, -.1, .3), 1, yaw=.05, pitch=-.16 * br_, brows=.3, blink=.11 if .08 < u < .55 else 9)
        for i, o in enumerate(TB):
            y, zz = -.25 + .22 * i, .55 + .20 * i
            f = (lt * .42 + .37 * i) % 1.4 - .2
            A.pts(o, [(lerp(-2.6, 2.6, f) + .13 * j, y + .12 * math.sin(1.4 * j + i), z0 + zz + .10 * math.sin(.7 * j + 2 * lt + i)) for j in range(12)])
        q = (r_[:, 0] + lt * (.10 + .10 * r_[:, 3])) % 1
        D_.set(np.column_stack([5.2 * (q - .5), -.8 + 3.5 * r_[:, 1], z0 + .2 + 1.8 * r_[:, 2] + .12 * np.sin(3 * t + 9 * r_[:, 3])]), .004 + .008 * r_[:, 3])
        cam((lerp(-.70, .30, ease(u)), lerp(-1.65, -1.25, u), lerp(1.15, 1.42, u) + z0), (lerp(.04, .0, u), .4, lerp(1.22, 1.40, u) + z0), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_ah(S, T):
    """Aah... air without a smell! He opens his whole body like a cupboard, lets the wind through, clacks shut and keeps some; how lovely it is!"""
    h = U.field("harvest", 1.05, 27)
    z0 = h(0, .5)
    b = U.burghi()
    HT, TI = bpy.data.objects["bhat"], bpy.data.objects["btie"]
    n = 120
    D_ = W.Dots(n, (1, .84, .48), .5, "u_see")
    r_ = np.random.default_rng(6).random((n, 4))
    BU = [U.Bug((0, 0, 0), 0, .45, bag=False) for _ in range(2)]
    U.key(.72, (0, .4, 1.1))

    def anim(t, lt, u):
        s = math.sin(2.6 * lt)
        k = math.sin(PI * seg(u, .0, .45))
        bu(T, t, lt, b, .0, .45, .15 * s, z=z0 + .10 * k, look=(.1, .6), wide=.4, brow=-.2, tilt=.10 * s, nod=-.22 * k, arms=(1.9 + .5 * k, 1.9 + .5 * k), blink=.09 if u < .5 else lt)
        TI.rotation_euler = (-1.1 - .3 * math.sin(5 * lt), .7 + .2 * math.sin(6 * lt), 0)
        q = (r_[:, 0] + lt * (.16 + .12 * r_[:, 3])) % 1
        D_.set(np.column_stack([5.2 * (q - .5), -.8 + 3. * r_[:, 1], z0 + .2 + 1.7 * r_[:, 2] + .12 * np.sin(3 * t + 9 * r_[:, 3])]), .004 + .009 * r_[:, 3])
        for i, g in enumerate(BU):
            a = 2.6 * lt + PI * i
            g.E.location = (.75 * math.cos(a), .35 + .5 * math.sin(a), z0 + 1.35 + .15 * math.sin(3 * a))
            g.E.rotation_euler = (0, 0, a + PI)
            g.set(t, 30 * t)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.55, -1.85, u), lerp(.85, 1.10, u) + z0), (0, .4, lerp(1.10, 1.06, u) + z0), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim
