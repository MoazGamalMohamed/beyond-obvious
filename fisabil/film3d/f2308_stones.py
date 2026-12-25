"""FILM 23, scene 8: which stone is the groom?

Lines: (snow falls from a branch) 0 B the groom is lost! | 1 Z where did you put him? | 2 B in a safe place! Among these stones! | 3 Z Burghi... every stone here looks like him! (tock, tock, tock) | 4 B this is a stone. And this is a stone. And this is... a stone with a bow tie! |
5 Z careful, do not break him! More than half of his water has become ice | 6 B half of my groom is ice cubes! (sniff, a red tail) | 7 Z do not move. There is a fox... and it is hungry | 8 B O fox! This is not food! This is a groom! | 9 Z put him under the leaves and sit on him |
10 B I shall sit on him until spring! | 11 Z and how much do you weigh? | 12 B that is a question one does not ask!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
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
SOURCES = [(5, 5, "Journal of Experimental Biology")]


def shots(T):
    w, e = T.w, T.we
    m2 = w(2) + (e(2) - w(2)) * .5
    m4 = w(4) + (e(4) - w(4)) * .52
    m5 = w(5) + (e(5) - w(5)) * .42
    return [dict(t0=0, f=live(s_scream)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_safe)), dict(t0=m2, f=live(s_field)), dict(t0=w(3) - .3, f=live(s_every)), dict(t0=e(3) + .1, f=live(s_tock)), dict(t0=m4, f=live(s_tie)), dict(t0=w(5) - .3, f=live(s_careful)),
            dict(t0=m5, f=live(s_half)), dict(t0=w(6) - .3, f=live(s_cubes)), dict(t0=e(6) + .1, f=live(s_tail)), dict(t0=w(7) - .3, f=live(s_fox)), dict(t0=w(8) - .3, f=live(s_notfood)), dict(t0=w(9) - .3, f=live(s_under)), dict(t0=w(10) - .3, f=live(s_sit)), dict(t0=w(11) - .3, f=live(s_weight))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def morn(seed=1, k=1., clear=1.7, near=3., trees=13):
    h = X.wood("snow", "wmorn", .74 * k, seed, trees=trees, clear=clear, near=near)
    S_ = X.Fall(150, ((-4, 4), (-1.2, 6), 4.), seed=seed)
    return h, S_


STM = lambda i=0: K.pbr("stn%d" % i, ((.27, .27, .20), (.33, .31, .22), (.21, .24, .19))[i % 3], .6, coat=.3, bump=.5, bscale=9, col2=((.36, .36, .28), (.25, .25, .19), (.31, .33, .26))[i % 3], cscale=3)


def rock(loc, s=.24, i=0, cap=True):
    """A round stone of the frog's size with a small snow cap."""
    K.prim("uv_sphere", "rk", STM(i), None, loc=(loc[0], loc[1], loc[2] + s * .42), rot=(0, 0, i * 1.3), scale=(s, s * (.74 + .06 * (i % 3)), s * (.56 + .06 * (i % 2))), segments=40, ring_count=26)
    if cap:
        K.prim("uv_sphere", "rk", X.SNOWM(), None, loc=(loc[0], loc[1], loc[2] + s * .74), scale=(s * .72, s * .55, s * .30), segments=30, ring_count=18)


class Fox:
    """A red fox. E faces -y; set(t, walk=phase or None, look=(yaw, pitch), jaw=0..1, sit=0..1, sniff=0..1, ear=0..1)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("fox", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        rd = K.pbr("fx_r", (.50, .150, .022), .85, bump=1.3, bscale=34, col2=(.40, .10, .014), cscale=5, sss=.05)
        wh, dk = K.pbr("fx_w", (.80, .72, .52), .9, bump=1.2, bscale=34), K.pbr("fx_d", (.045, .024, .014), .8, bump=.8, bscale=30)
        B = self.B = K.empty("fxb", (0, 0, 0), E)
        K.tube("fx", [(0, -.40, .52), (0, -.22, .52), (0, .10, .50), (0, .36, .49), (0, .46, .46)], .15, rd, B, [.80, 1.05, 1., 1.05, .6])
        K.prim("uv_sphere", "fx", rd, B, loc=(0, -.36, .53), scale=(.150, .150, .165), segments=44, ring_count=28)
        K.prim("uv_sphere", "fx", rd, B, loc=(0, .36, .485), scale=(.150, .165, .165), segments=44, ring_count=28)
        K.prim("uv_sphere", "fx", wh, B, loc=(0, -.36, .44), scale=(.115, .12, .15), segments=36, ring_count=24)
        self.LG = []
        for q, y in ((-1, -.32), (1, -.32), (-1, .34), (1, .34)):
            o = K.tube("fx", [(0, 0, 0)] * 4, .046, rd, B, [1.5, 1, .8, .75])
            p = K.tube("fx", [(0, 0, 0)] * 3, .034, dk, B, [1.05, 1, 1.1])
            f = K.prim("uv_sphere", "fx", dk, B, scale=(.040, .062, .026), segments=20, ring_count=12)
            self.LG.append((q, y, o, p, f))
        self.TL = K.tube("fx", [(0, 0, 0)] * 6, .105, rd, B, [.50, .80, 1.05, 1.15, 1.10, .85])
        self.TT = K.tube("fx", [(0, 0, 0)] * 3, .090, wh, B, [1.12, .85, .10])
        N = self.N = K.empty("fxn", (0, -.40, .60), B)
        K.tube("fx", [(0, .06, -.06), (0, -.04, .06), (0, -.08, .13)], .10, rd, N, [1.1, .9, .8])
        H = self.H = K.empty("fxh", (0, -.10, .17), N)
        K.prim("uv_sphere", "fx", rd, H, loc=(0, 0, .02), scale=(.128, .125, .108), segments=44, ring_count=28)
        for q in (-1, 1):
            K.prim("uv_sphere", "fx", wh, H, loc=(q * .070, -.055, -.022), rot=(0, 0, q * .3), scale=(.066, .075, .060), segments=30, ring_count=20)
            K.prim("cone", "fx", rd, H, loc=(q * .078, .02, .150), rot=(-.10, q * .20, 0), scale=(1, .45, 1), radius1=.060, radius2=.004, depth=.15, vertices=30)
            K.prim("cone", "fx", dk, H, loc=(q * .079, .001, .150), rot=(-.10, q * .20, 0), scale=(1, .30, 1), radius1=.040, radius2=.003, depth=.11, vertices=30)
            K.prim("uv_sphere", "fx", K.pbr("fx_e", (.78, .44, .05), .1, coat=1., emit=(.9, .5, .05), es=.12), H, loc=(q * .056, -.103, .036), scale=(.025, .016, .022), segments=24, ring_count=16)
            K.prim("uv_sphere", "fx", X.INK(), H, loc=(q * .056, -.1165, .036), scale=(.008, .006, .017), segments=14, ring_count=10)
        K.tube("fx", [(0, -.07, .005), (0, -.15, -.010), (0, -.235, -.022)], .058, rd, H, [1.1, .75, .38])
        self.NO = K.prim("uv_sphere", "fx", X.INK(), H, loc=(0, -.252, -.010), scale=(.024, .020, .018), segments=20, ring_count=14)
        J = self.J = K.empty("fxj", (0, -.06, -.045), H)
        K.tube("fx", [(0, 0, 0), (0, -.08, -.010), (0, -.150, -.006)], .036, wh, J, [1.2, .8, .4])
        K.prim("uv_sphere", "fx", mat("fx_t", (.50, .10, .035), .4, coat=.6), J, loc=(0, -.09, .018), scale=(.022, .062, .008), segments=20, ring_count=12)
        self.set(0)

    def set(self, t, walk=None, look=(0, 0), jaw=0., sit=0., sniff=0., crouch=0.):
        dz = -.16 * crouch
        self.B.rotation_euler = (.55 * sit, 0, 0)
        self.B.location = (0, .10 * sit, lerp(0, -.04, sit) + dz + (.015 * abs(math.sin(walk)) if walk is not None else 0))
        for i, (q, y, o, p, f) in enumerate(self.LG):
            ph = (walk or 0) + PI * ((i + (i > 1)) % 2)
            st = .15 * math.sin(ph) if walk is not None else 0
            up = .07 * max(0, math.cos(ph)) if walk is not None else 0
            if sit and i > 1:
                a = [(q * .10, .30, .42), (q * .16, .16, .24), (q * .15, .30, .06), (q * .14, .12, .02)]
                a = [tuple(Vector(v).lerp(Vector((v[0], v[1] + .02, v[2] + .02)), 1)) for v in a]
            else:
                c, sn = math.cos(-.55 * sit), math.sin(-.55 * sit)
                g = Vector((q * .095, y - st, .02 + up - dz))
                k = Vector((q * .100, y + (.05 if i > 1 else -.01) - st * .4, .26 + up * .6 - dz * .5))
                a = [(q * .09, y, .46), tuple(k), tuple(k.lerp(g, .5)), tuple(g)]
            A.pts(o, [a[0], tuple(Vector(a[0]).lerp(Vector(a[1]), .6)), a[1], a[2]])
            A.pts(p, [a[2], tuple(Vector(a[2]).lerp(Vector(a[3]), .6)), a[3]])
            f.location = (a[3][0], a[3][1] - .025, a[3][2])
        w_ = math.sin(t * 2.2)
        T_ = [(.10 * w_ * f_, .44 + .62 * f_, .46 + .20 * math.sin(2.6 * f_) - .10 * f_) for f_ in np.linspace(0, 1, 6)]
        A.pts(self.TL, T_)
        e, d = Vector(T_[-1]), Vector(T_[-1]) - Vector(T_[-2])
        A.pts(self.TT, [tuple(Vector(T_[-2]).lerp(e, .45)), tuple(e), tuple(e + d * .9)])
        self.N.rotation_euler = (lerp(0, -.35, sit) + .5 * look[1], 0, look[0] * .4)
        self.H.rotation_euler = (look[1] * .7, 0, look[0] * .7)
        self.J.rotation_euler = (.45 * jaw, 0, 0)
        self.NO.location = (.004 * math.sin(t * 23) * sniff, -.252, -.010 + .005 * math.sin(t * 31) * sniff)


def s_scream(S, T):
    """A white morning; a bird; a heap of snow slides from a branch, plop; under it stands Burghi, only two eyes in a snow man. The groom is lost! The snow flies off him in all directions."""
    h, SN = morn(1)
    b = X.burghi(wool=True)
    SM = [K.prim("uv_sphere", "sm", X.SNOWM(), None, segments=44, ring_count=28) for _ in range(3)]
    n = 420
    D_ = W.Dots(n, (.90, .92, .80), .25, "fl")
    r_ = np.random.default_rng(3).random((n, 5))
    A.key(.95, (0, .3, 1.2))
    w0 = T.w(0)

    def anim(t, lt, u):
        SN(t, .5)
        k = seg(t, w0 - .05, w0 + .55)
        s = math.sin(lt * 9) * (k > .3)
        bu(T, t, lt, b, .05, .35, .05, z=h(0, .35), look=(.7 * math.sin(lt * 5) * (k > .5), .1), wide=1, brow=1, tilt=.07 * s, arms=(lerp(.8, 2.3, ease(k)) + .1 * s, lerp(.8, 2.3, ease(k)) - .1 * s), blink=9)
        fall = seg(t, .35, .75)
        for i, o in enumerate(SM):
            z0, r = ((.32, .52), (.92, .44), (1.42, .40))[i]
            q = lerp(3.6, 0, fall ** 2) if fall < 1 else 0
            o.location = (.05, .40, h(0, .35) + z0 + q)
            kk = 1 - ease(seg(k, 0, .3))
            o.scale = (max(.001, r * kk), max(.001, r * .92 * kk), max(.001, r * .9 * kk))
        a = 6.28 * r_[:, 0]
        v = .7 + 1.6 * r_[:, 1]
        f = k * 1.0
        D_.set(np.column_stack([.05 + (.3 + v * f) * np.cos(a), .35 + (.3 + v * f) * np.sin(a) * .8, h(0, .3) + .2 + 1.3 * r_[:, 2] + 1.4 * f * r_[:, 3] - 2.2 * f * f]), (.012 + .035 * r_[:, 4]) * (0 < k < 1) + 1e-6)
        cam((lerp(-.9, .35, ease(u)), lerp(-2.8, -2.2, u), lerp(1.0, 1.15, u)), (lerp(-.05, .05, u), .3, lerp(1.10, 1.12, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Where did you put him? Ziad with steaming cup, lets the cup sink; behind him Burghi throws snow like a dog that digs."""
    h, SN = morn(2)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)
    CU = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.036, 0), (.043, .02), (.045, .085), (.040, .085), (.036, .02), (0, .015)], X.RUST(), CU, n=50)
    K.prim("torus", "cu", X.RUST(), CU, loc=(.055, 0, .045), rot=(PI / 2, 0, 0), major_radius=.022, minor_radius=.007)
    st = W.Dots(40, (.84, .86, .72), .2, "st")
    r_ = np.random.default_rng(1).random((40, 4))
    D_ = W.Dots(160, (.90, .92, .80), .25, "fl")
    q_ = np.random.default_rng(2).random((160, 4))
    A.key(.95, (0, .3, 1.3))

    def anim(t, lt, u):
        SN(t, .5)
        g = math.sin(lt * 1.7)
        k = ease(seg(u, .30, .6))
        z.location, z.rotation_euler = (-.42, .10, h(-.4, .1)), (0, 0, lerp(-.15, .35, k))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.10, -.20, k), lerp(-.34, -.36, k), lerp(1.36, 1.12, k) + .006 * g, .0, .3), 1, yaw=lerp(0, .45, k), pitch=.03, brows=lerp(.2, .9, k), blink=lt - .5)
        bpy.context.view_layer.update()
        CU.location = z.matrix_world @ Vector((lerp(-.10, -.20, k) + .01, lerp(-.34, -.36, k) - .055, lerp(1.36, 1.12, k) - .02))
        f = (r_[:, 0] + lt * .5) % 1
        c = CU.location
        st.set(np.column_stack([c.x + .05 * (r_[:, 1] - .5) * (1 + 3 * f), c.y + .04 * (r_[:, 2] - .5), c.z + .09 + .22 * f]), .008 * np.sin(PI * f) * r_[:, 3] + 1e-6)
        s = math.sin(lt * 13)
        bu(T, t, lt, b, .80, 1.55, PI - .5, z=h(.8, 1.5) - .25, look=(0, -.3), wide=.8, brow=1, tilt=.14 * s, arms=(1.2 + .6 * s, 1.2 - .6 * s), blink=9)
        f = (q_[:, 0] + lt * 1.5) % 1
        D_.set(np.column_stack([.80 + 1.0 * (q_[:, 1] - .5) * (1 + f), 1.35 - .9 * f, h(.8, 1.4) + .2 + 2.6 * f * (.5 + .5 * q_[:, 2]) - 2.6 * f * f]), (.010 + .024 * q_[:, 3]) * (1 - f) + 1e-6)
        cam((lerp(-.9, .15, ease(u)), lerp(-1.7, -1.45, u), lerp(1.35, 1.40, u)), (lerp(-.25, .02, u), .3, lerp(1.28, 1.25, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_safe(S, T):
    """In a safe place! Burghi pops out of the snow with a proud face and both claws wide, a snow cone on his cap."""
    h, SN = morn(3)
    b = X.burghi(wool=True)
    HD = bpy.data.objects["b_head"]
    K.prim("cone", "hp", X.SNOWM(), HD, loc=(.02, 0, .60), radius1=.17, radius2=.02, depth=.22, vertices=40)
    q = random.Random(2)
    for i in range(16):
        a = q.uniform(0, 6.28)
        rock((.1 + q.uniform(.7, 1.5) * math.cos(a), .7 + q.uniform(.5, .9) * math.sin(a), h(0, .5) - .02), q.uniform(.18, .26), i)
    A.key(1., (0, .3, 1.2))

    def anim(t, lt, u):
        SN(t, .5)
        k = 1 - (1 - seg(u, 0, .3)) ** 3
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .05, .55, .05, z=h(0, .5) + lerp(-1.5, -.04, k) + .10 * math.sin(PI * seg(u, .15, .4)), look=(-.2, .1), wide=.3, brow=.9, tilt=.05 * s, arms=(1.5 + .5 * k, 1.5 + .5 * k), blink=lt - 1.)
        cam((lerp(.6, -.25, ease(u)), lerp(-1.9, -1.6, u), lerp(.85, 1.15, u)), (0, .4, lerp(1.0, 1.12, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_field(S, T):
    """Among these stones! The camera climbs back over his head: a clearing with a hundred round grey stones with snow caps, all of a size, all alike, up to the edge of the wood."""
    h, SN = morn(4, near=8., clear=4.)
    b = X.burghi(wool=True)
    q = random.Random(5)
    P = []
    base = []
    for i in range(170):
        for _ in range(30):
            x, y = q.uniform(-5.5, 5.5), q.uniform(-1.2, 8.5)
            if min([math.hypot(x - a, y - c) for a, c in P] + [9]) > .50 and math.hypot(x - .1, y - 1.4) > .5:
                break
        P.append((x, y))
        rock((x, y, h(x, y) - .02), q.uniform(.17, .25), i)
    X.Frog((1.25, 1.05, h(1.2, 1.) - .01), .8, .62).set(ice=1)
    A.key(.8, (0, 1.4, 1.2))

    def anim(t, lt, u):
        SN(t, .6)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, .1, 1.4, lerp(-.3, .4, u), z=h(.1, 1.4), look=(.3 * s, .3), wide=.6, brow=.8, tilt=.05 * s, arms=(2.0, 2.0), blink=lt - 1.)
        cam((lerp(.4, -.8, ease(u)), lerp(-.6, -3.2, ease(u)), lerp(1.5, 3.9, ease(u))), (0, lerp(1.6, 2.6, u), lerp(1.1, .3, u)), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def stones(h, seed=7, n=22, c=(0, .6), r=(.55, 1.6), hole=()):
    q = random.Random(seed)
    P = list(hole)
    for i in range(n):
        for _ in range(40):
            a, d = q.uniform(0, 6.28), q.uniform(*r)
            x, y = c[0] + 1.3 * d * math.cos(a), c[1] + .8 * d * math.sin(a)
            if min([math.hypot(x - p[0], y - p[1]) for p in P] + [9]) > .47:
                break
        else:
            continue
        P.append((x, y))
        rock((x, y, h(x, y) - .02), q.uniform(.18, .25), i)
    return P


def s_every(S, T):
    """Burghi... every stone here looks like him! Ziad kneels with one stone in each hand, turns them, compares; between both, on the ground, the true groom, unseen."""
    h, SN = morn(5, near=4.5)
    z = X.ziad((0, 0, 0), 0, cap=True)
    stones(h, 6, 22, hole=((0, -.35), (0, .3), (0, .7)))
    F = X.Frog((.02, -.42, h(0, -.4) - .01), .3, .60)
    HS = []
    for i in range(2):
        E = K.empty("hs", (0, 0, 0))
        K.prim("uv_sphere", "rk", STM(i), E, scale=(.13, .10, .08), segments=40, ring_count=26)
        K.prim("uv_sphere", "rk", X.SNOWM(), E, loc=(0, 0, .055), scale=(.08, .06, .035), segments=26, ring_count=16)
        HS.append(E)
    A.key(.9, (0, .1, .9))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        s = math.sin(lt * 2.6)
        z.location, z.rotation_euler = (.0, .38, h(0, .4) - .62), (.10, 0, .02)
        zi(T, t, z, (.32, -.38, 1.24 + .05 * s, .0, .6), (-.32, -.38, 1.24 - .05 * s, .0, .6), 1, yaw=.45 * s, pitch=.10, brows=.8, blink=lt - 1.6)
        bpy.context.view_layer.update()
        for i, E in enumerate(HS):
            q = 1 if i == 0 else -1
            E.location = z.matrix_world @ Vector((q * .32, -.44, 1.33 + q * .05 * s))
            E.rotation_euler = (0, 0, lt * q)
        cam((lerp(.75, -.20, ease(u)), lerp(-1.95, -1.65, u), lerp(1.0, .75, u)), (0, .1, lerp(.62, .54, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_tock(S, T):
    """Tock. Tock. Tock. This is a stone. And this is a stone. Burghi rolls along the row with a small hammer of a pine cone... and listens each time with his head on the stone."""
    h, SN = morn(6, near=4.)
    b = X.burghi(wool=True)
    for i in range(7):
        rock((-1.5 + .62 * i, -.05 + .05 * math.sin(i * 2), h(-1.5 + .62 * i, 0) - .02), .235, i)
    stones(h, 9, 14, c=(0, 2.3), r=(.4, 1.6))
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, -.14), (0, 0, .14)], .013, X.WALN(), HM)
    K.prim("uv_sphere", "hm", mat("hm_c", (.30, .13, .04), .8, bump=1.8, bscale=30), HM, loc=(0, 0, .17), scale=(.10, .055, .055), segments=30, ring_count=20)
    A.key(.95, (0, .2, .9))
    a0, a1 = T.we(3) + .1, T.w(4) + (T.we(4) - T.w(4)) * .52

    def anim(t, lt, u):
        SN(t, .5)
        n = 3
        f = min(n - .001, u * n)
        i, p = int(f), f % 1
        x = lerp(-1.25 + .62 * i, -1.25 + .62 * (i + 1), ease(seg(p, .68, 1)))
        hit = max(0, 1 - abs(p - .28) * 9)
        bu(T, t, lt, b, x + .12, .42, -.25, z=h(x, .4) - .18, look=(-.3, -.5), wide=.7, brow=.6, tilt=-.28 * math.sin(PI * seg(p, .30, .68)), arms=(1.55 - .55 * hit, 1.2), blink=9)
        bpy.context.view_layer.update()
        HM.location = claw(-1) + Vector((-.02, -.05, .04))
        HM.rotation_euler = (lerp(.3, 1.5, hit), 0, .2)
        cam((x + lerp(.55, -.35, u), lerp(-1.95, -1.7, u), lerp(.70, .95, u)), (x + .08, .2, lerp(.66, .70, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tie(S, T):
    """And this is... a stone with a bow tie! Down at the ground: the third stone has eyes like pearls and a rust-red tie; Burghi's face comes into the picture, very wide."""
    h, SN = morn(7, near=4.)
    b = X.burghi(wool=True)
    F = X.Frog((.05, -.30, h(0, -.3) - .01), .15, .80)
    for x, y, i in ((-.62, -.18, 1), (.70, -.22, 2), (-.95, .3, 0), (1.05, .35, 1)):
        rock((x, y, h(x, y) - .02), .26, i)
    A.key(1., (0, .0, .5))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        k = ease(seg(u, .22, .45))
        s = math.sin(lt * 8) * (u > .5)
        bu(T, t, lt, b, .12, .48, .0, z=h(0, .5) - lerp(1.2, .55, k), look=(-.05, -.6), wide=lerp(.5, 1.1, seg(u, .4, .5)), brow=1, tilt=.06 * s, arms=(1.8, 1.8), blink=9)
        cam((lerp(-.65, .15, ease(u)), lerp(-1.35, -1.25, u), lerp(.30, .52, u)), (lerp(.0, .03, u), .0, lerp(.22, .46, ease(u))), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_careful(S, T):
    """Careful, do not break him! Burghi throws the groom up for joy; Ziad jumps, both hands out; the frog turns in the air like a frozen chicken; caught."""
    h, SN = morn(8)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)
    F = X.Frog((0, 0, 0), 0, .60)
    stones(h, 11, 12, c=(0, 2.4), r=(.4, 1.6))
    A.key(1., (0, .2, 1.3))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        s = math.sin(lt * 7)
        k = seg(u, .12, .72)
        bu(T, t, lt, b, .62, .35, -.35, z=h(.6, .3), look=(-.4, lerp(.1, .5, math.sin(PI * k))), wide=.8, brow=.9, tilt=.05 * s, arms=(lerp(1.4, 2.5, seg(u, .08, .16)), lerp(1.4, 2.5, seg(u, .08, .16))), blink=9)
        q = ease(seg(u, .25, .7))
        z.location, z.rotation_euler = (lerp(-1.0, -.52, q), lerp(.45, .25, q), h(-.5, .3) + .22 * math.sin(PI * seg(u, .45, .78))), (.0, .0, .45)
        zi(T, t, z, (lerp(.30, .22, q), lerp(-.30, -.46, q), lerp(1.2, 1.40, q), .0, .4), (lerp(-.30, -.02, q), lerp(-.30, -.50, q), lerp(1.2, 1.40, q), .0, .4), 1, yaw=.1, pitch=-.10, brows=1, blink=9)
        bpy.context.view_layer.update()
        p0 = (claw(-1) + claw(1)) / 2 + Vector((0, -.15, .05))
        p1 = z.matrix_world @ Vector((.10, -.50, 1.46))
        F.E.location = p0.lerp(p1, k) + Vector((0, 0, 1.9 * k * (1 - k)))
        F.E.rotation_euler = (4 * PI * ease(k), 0, .4)
        cam((lerp(.5, -.10, ease(u)), lerp(-2.5, -2.1, u), lerp(1.1, 1.3, u)), (lerp(.05, -.05, u), .3, lerp(1.42, 1.38, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_half(S, T):
    """More than half of his water has become ice. The frog as clear glass on the snow: filled with small balls of water; from the skin inwards more than half turn to white cubes; the rest holds round the heart, amber."""
    h = X.wood("snow", "wnight", .75, 9, trees=11, clear=1.8, near=3.6)
    SN = X.Fall(110, ((-4, 4), (-1.2, 6), 4.), seed=9)
    F = X.Frog((0, .15, h(0, .1)), .7, 1.5)
    for m in {s.material for o in F.E.children_recursive for s in o.material_slots if s.material and not any(k in s.material.name for k in ("x_wh", "x_gl"))}:
        p = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs
        p["Alpha"].default_value, p["Subsurface Weight"].default_value = .16, 0
    am = K.pbr("hw", (.76, .38, .05), .08, coat=1., emit=(1, .50, .06), es=.35)
    ic = K.pbr("hi", (.70, .88, .74), .12, coat=1., bump=.2, bscale=20, emit=(.4, .8, .6), es=.12)
    q = np.random.default_rng(5)
    P = []
    while len(P) < 110:
        p = q.uniform((-.24, -.13, .04), (.20, .13, .23))
        if ((p[0] + .02) / .215) ** 2 + (p[1] / .118) ** 2 + ((p[2] - .135) / .095) ** 2 < 1 and all(np.linalg.norm(p - a) > .034 for a in P):
            P.append(p)
        elif len(P) > 75 and q.random() < .0008:
            break
    ed = sorted(P, key=lambda p: -(((p[0] - .05) / .2) ** 2 + (p[1] / .118) ** 2 + ((p[2] - .11) / .095) ** 2))
    N = len(ed)
    O = []
    for i, p in enumerate(ed):
        a = K.prim("uv_sphere", "hw", am, F.I, loc=tuple(p), radius=.0175, segments=20, ring_count=12)
        c = K.prim("cube", "hi", ic, F.I, loc=tuple(p), rot=(i, i * 2., i * 3.), scale=(.0155,) * 3, size=2, bevel=.003)
        O.append((a, c, i / N))
    K.light("AREA", (-2.0, -1.6, 2.2), 60, (1, .82, .50), 1.2, (0, .1, .3)).visible_glossy = False
    A.key(.7, (0, .1, .4))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=.35)
        k = .62 * ease(seg(u, .10, .80))
        for a, c, f in O:
            q_ = seg(k - f, 0, .03)
            a.scale = (max(.01, 1 - q_),) * 3
            v = max(.01, q_ * (1 + .35 * math.sin(PI * seg(k - f, 0, .06))))
            c.scale = (.0155 * v,) * 3
        cam((lerp(-.75, .45, ease(u)), lerp(-1.35, -1.15, u), lerp(.80, .60, u)), (0, .12, lerp(.25, .24, u)), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_cubes(S, T):
    """Half of my groom is ice cubes! Burghi holds him to his ear and shakes him gently: he rattles... like a glass of lemonade; Burghi holds quite still."""
    h, SN = morn(10)
    b = X.burghi(wool=True)
    F = X.Frog((0, 0, 0), 0, .60)
    stones(h, 13, 12, c=(0, 2.4), r=(.4, 1.6))
    GL = K.empty("gl", (.80, .55, h(.8, .5) + .30))
    K.prim("cylinder", "gl", X.WALN(), None, loc=(.80, .55, h(.8, .5) + .13), radius=.22, depth=.32, vertices=50)
    K.prim("cylinder", "gl", K.pbr("gg", (.8, .92, .74), .03, coat=1., alpha=.15), GL, loc=(0, 0, .14), radius=.085, depth=.26, vertices=50)
    K.prim("cylinder", "gl", K.pbr("gll", (.74, .56, .06), .06, coat=1., alpha=.6), GL, loc=(0, 0, .10), radius=.078, depth=.17, vertices=50)
    CB = [X.cube(GL, .055, (.03 * math.cos(2 * i), .03 * math.sin(2 * i), .16 + .02 * i), (i, i, i), X.ICE()) for i in range(3)]
    A.key(1.05, (0, .3, 1.3))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        k = seg(u, .1, .15) * (1 - seg(u, .62, .66))
        s = math.sin(lt * 24) * k
        bu(T, t, lt, b, -.10, .45, .05, z=h(0, .4), look=(-.45, .15), wide=lerp(.6, 1.1, seg(u, .62, .68)), brow=lerp(.7, 1, u), tilt=.14, arms=(2.35 + .10 * s, 1.2), blink=9)
        bpy.context.view_layer.update()
        F.E.location = claw(-1) + Vector((-.01, -.06, .03))
        F.E.rotation_euler = (0, .15 * s, .4)
        GL.rotation_euler = (0, .02 * s, 0)
        for i, o in enumerate(CB):
            o.location.z = .165 + .02 * i + .012 * s * (-1) ** i
        cam((lerp(-.75, .30, ease(u)), lerp(-1.55, -1.35, u), lerp(1.30, 1.25, u)), (lerp(-.12, .05, u), .4, lerp(1.22, 1.18, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_tail(S, T):
    """Sniff, sniff. Between two white trunks a red brush of a tail; behind the next trunk a black nose, a white breath; two amber eyes."""
    h, SN = morn(11, near=6.5)
    for x in (-.75, .55):
        X.birch((x, 1.2, h(x, 1.2) - .05), 5.2, "bare", 3 + int(x > 0), 1.)
    FX = Fox((0, 2.2, 0), -PI / 2, 1.1)
    D_ = W.Dots(60, (.88, .92, .80), .25, "br")
    r_ = np.random.default_rng(1).random((60, 4))
    A.key(.9, (0, 1.2, .6))

    def anim(t, lt, u):
        SN(t, .6)
        x = lerp(1.1, -.75, ease(seg(u, .0, .85)))
        FX.E.location = (x, 1.95, h(x, 1.9))
        mv = 1 - seg(u, .80, .88)
        FX.set(t, walk=lt * 6 * mv if mv > 0 else None, look=(lerp(0, .75, seg(u, .7, .85)), .18 * mv), sniff=1, crouch=.25)
        bpy.context.view_layer.update()
        p = FX.NO.matrix_world.translation
        f = (r_[:, 0] + lt * .8) % 1
        D_.set(np.column_stack([p.x - .30 * f + .12 * f * (r_[:, 1] - .5), p.y - .05 - .1 * f, p.z + .10 * f + .1 * f * (r_[:, 2] - .5)]), .016 * np.sin(PI * f) * r_[:, 3] + 1e-6)
        cam((lerp(.45, -.35, ease(u)), lerp(-1.5, -1.0, u), lerp(.55, .75, u)), (lerp(.35, -.25, ease(u)), 1.8, lerp(.62, .72, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fox(S, T):
    """Do not move. There is a fox... and it is hungry. In front the two backs, frozen in the middle of a step, the frog between; behind them, ten steps away, the fox sits in the snow and licks its nose."""
    h, SN = morn(12, near=6., clear=2.4)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)
    F = X.Frog((0, 0, 0), 0, .60)
    FX = Fox((0, 3.0, h(0, 3)), 0, 1.35)
    A.key(.95, (0, 1., 1.1))

    def anim(t, lt, u):
        SN(t, .6)
        F.set(ice=1)
        FX.set(t, look=(.10 * math.sin(lt * 1.5), .05 - .12 * math.sin(PI * seg(u, .5, .8))), sit=1, sniff=1, jaw=.9 * math.sin(PI * seg(u, .50, .80)))
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-.75, .30, h(-.7, .3)), (0, 0, .15)
        zi(T, t, z, (.42, -.30, 1.22 + .004 * g, .0, .9), (-.38, -.24, 1.12, .1, .5), 1, yaw=.25, pitch=.02, brows=1, blink=lt - 2.)
        bu(T, t, lt, b, .72, .35, -.2, z=h(.7, .3), look=(-.65, .0), wide=1.1, brow=1, tilt=-.03, arms=(1.65, 1.3), blink=9)
        bpy.context.view_layer.update()
        F.E.location, F.E.rotation_euler.z = claw(-1) + Vector((-.02, -.05, .04)), .2
        cam((lerp(-.55, .25, ease(u)), lerp(-2.4, -2.0, u), lerp(1.05, 1.20, u)), (0, 1.0, lerp(.98, 1.0, u)), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_notfood(S, T):
    """O fox! This is not food! This is a groom! Burghi, trembling, in front of the fox's nose, holds up the bow tie, then the whole list; the fox sniffs at the frog, licks him once: its tongue freezes fast; it pulls it off, sneezes, shakes its head."""
    h, SN = morn(13, near=5.)
    b = X.burghi(wool=True)
    F = X.Frog((0, 0, 0), 0, .60)
    FX = Fox((0, 0, 0), 0, 1.25)
    E, TK = X.scroll(None, .9, 7, 3, .5)
    A.key(1.05, (0, .4, .9))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        s = math.sin(lt * 21) * .02
        k = ease(seg(u, .30, .52)) * (1 - ease(seg(u, .72, .84)))
        n_ = math.sin(lt * 26) * seg(u, .80, .84) * (1 - seg(u, .95, 1))
        FX.E.location = (lerp(-1.62, -1.38, k), .30, h(-1.4, .3))
        FX.E.rotation_euler.z = PI / 2
        FX.set(t, look=(.10 + .5 * n_, .10 + .05 * math.sin(lt * 6)), jaw=.7 * k, sniff=1)
        bu(T, t, lt, b, .55, .40, -.55, z=h(.5, .4), look=(-.75, -.15), wide=1.1, brow=1, tilt=s * 2, arms=(1.45 + s, 2.0), blink=9)
        bpy.context.view_layer.update()
        F.E.location, F.E.rotation_euler.z = claw(-1) + Vector((-.06, -.03, .03)), -PI / 2 + .3
        E.location = claw(1) + Vector((.02, -.06, .04))
        E.rotation_euler = (-.1, s, .1)
        cam((lerp(.45, -.55, ease(u)), lerp(-2.15, -1.9, u), lerp(1.0, .95, u)), (lerp(-.10, -.28, u), .3, lerp(.95, .92, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_under(S, T):
    """Put him under the leaves and sit on him. Ziad lifts an armful of dry leaves; the groom lies in the hollow like an egg in a nest; leaves rain on him; the fox tilts its head."""
    h, SN = morn(14, near=4.6)
    z = X.ziad((0, 0, 0), 0, cap=True)
    F = X.Frog((.10, -.25, h(.1, -.2) - .02), .4, .66)
    q = random.Random(3)
    LF = [(X.leaf(None, (0, 0, 0), q.uniform(.08, .12), (0, 1, 3, 4)[i % 4], seed=i), q.uniform(0, 6.28), q.random(), q.random(), q.random()) for i in range(46)]
    FX = Fox((1.35, 1.8, h(1.3, 1.8)), .35, 1.2)
    A.key(1., (0, .1, .8))

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        FX.set(t, look=(-.3, .05), sit=1, sniff=.5)
        FX.H.rotation_euler.y = .35 * ease(seg(u, .4, .55))
        k = seg(u, .12, .85)
        g = math.sin(lt * 5) * (k < 1)
        z.location, z.rotation_euler = (-.30, .42, h(-.3, .4) - .60), (.15, 0, .25)
        zi(T, t, z, (.24, -.46, 1.20 - .10 * k + .02 * g, .0, .5), (-.16, -.50, 1.20 - .10 * k - .02 * g, .0, .5), 1, yaw=.1, pitch=.20, brows=.6, blink=lt - 1.)
        for i, (o, a, r1, r2, r3) in enumerate(LF):
            f = seg(k * 1.35 - .35 * r1, 0, 1)
            x0, y0, z0 = .10 + .22 * math.cos(a) * r2, -.22 + .10 * math.sin(a) * r2, h(0, 0) + .72 + .10 * r3
            x1, y1 = .10 + .34 * math.cos(a) * (.3 + .7 * r2), -.22 + .28 * math.sin(a) * (.3 + .7 * r2)
            z1 = h(0, -.2) + .04 + .17 * (1 - r2) + .02 * r3
            o.location = (lerp(x0, x1, f) + .05 * math.sin(9 * f + a), lerp(y0, y1, f), lerp(z0, z1, f ** 1.5))
            o.rotation_euler = (5 * f * r3 * (f < 1), .3 * math.cos(a) + 4 * (1 - f) * r1, a)
        cam((lerp(-.80, .30, ease(u)), lerp(-1.85, -1.55, u), lerp(.85, .75, u)), (lerp(.0, .12, u), .1, lerp(.52, .46, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sit(S, T):
    """I shall sit on him until spring! Burghi, a cushion of moss under him, arms crossed, sits on the leaf heap like a hen on an egg; the fox lies down opposite with a sigh and curls into its tail."""
    h, SN = morn(15, near=4.6)
    b = X.burghi(wool=True)
    FX = Fox((-1.25, .75, h(-1.2, .7)), .9, 1.1)
    q = random.Random(4)
    for i in range(70):
        a, r = q.uniform(0, 6.28), q.random() ** .6
        X.leaf(None, (.35 + .52 * r * math.cos(a), .35 + .42 * r * math.sin(a), h(.3, .3) + .03 + .26 * (1 - r * r)), q.uniform(.09, .13), (0, 1, 3, 4)[i % 4], rot=(-.6 * r * math.sin(a), .6 * r * math.cos(a), a), seed=i)
    K.prim("uv_sphere", "ms", mat("msq", (.12, .20, .035), .95, bump=1.6, bscale=26, col2=(.24, .22, .05), cscale=4), None, loc=(.35, .38, h(.3, .3) + .30), scale=(.30, .24, .08), segments=40, ring_count=24)
    A.key(1.05, (0, .4, 1.1))

    def anim(t, lt, u):
        SN(t, .7)
        k = ease(seg(u, .05, .22))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .35, .38, -.15, z=h(.3, .3) + lerp(.55, .02, k) + .03 * math.sin(20 * u) * math.exp(-10 * max(0, u - .2)) * (u > .2), look=(-.45, lerp(.1, -.1, seg(u, .5, .7))), wide=.35, brow=lerp(.2, -.5, seg(u, .4, .5)), tilt=.04 * s, arms=(1.25, 1.25), blink=lt - 1.5)
        FX.set(t, look=(.35, lerp(.0, .35, ease(seg(u, .5, .8)))), sit=1, sniff=.3)
        cam((lerp(.9, -.15, ease(u)), lerp(-2.2, -2.0, u), lerp(.95, 1.05, u)), (lerp(.0, -.20, u), .5, lerp(.98, .92, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_weight(S, T):
    """And how much do you weigh? (That is a question one does not ask!) Ziad squats and looks at the leaf heap, that sinks slowly; Burghi puffs himself up, pulls his cap down; the fox covers its eyes with its tail."""
    h, SN = morn(16, near=4.6)
    b = X.burghi(wool=True)
    z = X.ziad((0, 0, 0), 0, cap=True)
    FX = Fox((1.55, 1.35, h(1.5, 1.3)), -.5, 1.1)
    q = random.Random(4)
    LF = []
    for i in range(70):
        a, r = q.uniform(0, 6.28), q.random() ** .6
        o = X.leaf(None, (.35 + .52 * r * math.cos(a), .35 + .42 * r * math.sin(a), 0), q.uniform(.09, .13), (0, 1, 3, 4)[i % 4], rot=(-.6 * r * math.sin(a), .6 * r * math.cos(a), a), seed=i)
        LF.append((o, r))
    A.key(1.05, (0, .3, 1.1))
    w12 = T.w(12)

    def anim(t, lt, u):
        SN(t, .7)
        k = ease(seg(u, .0, .5))
        a_ = seg(t, w12 - .15, w12 + .15)
        for o, r in LF:
            o.location.z = h(.3, .3) + .03 + lerp(.26, .13, k) * (1 - r * r)
        s = math.sin(lt * 9) * a_
        bu(T, t, lt, b, .35, .38, lerp(-.15, -.45, a_), z=h(.3, .3) + lerp(.03, -.09, k) + .06 * abs(s), look=(-.55, .1), wide=lerp(.5, 1, a_), brow=lerp(.6, -1, a_), tilt=.05 * s, arms=(lerp(1.2, 1.9, a_), lerp(1.2, 1.9, a_)), blink=lt - .9)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (-.60, .35, h(-.6, .3) - .22), (0, 0, .50)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.12, -.30, 1.27 + .006 * g, .0, .8), 1, yaw=.25, pitch=lerp(.18, .02, a_), brows=.8, blink=lt - 2.)
        FX.set(t, look=(.2, .25 * a_), sit=1)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.95, -1.65, u), lerp(1.0, 1.15, u)), (lerp(-.08, .05, u), .4, lerp(1.02, 1.06, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim
