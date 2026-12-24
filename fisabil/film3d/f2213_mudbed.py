"""FILM 22, scene 13: a bed on the bottom of the sea.

Lines: (bang; silence) 0 B I have never heard a balloon like this! | 1 Z it fell on its back, into soft mud | 2 B and the mud covered it, like a blanket | 3 Z here is the secret of the skin: it was buried fast, and no one found it to eat it | 4 B and what is this, growing round it? (crystals) |
5 Z minerals from the water made round it a box of stone | 6 B a bed of mud... and a door of stone | 7 Z the riddle is solved: a river, a balloon, a sea, and mud! | 8 B and when does it wake? | 9 Z in a little... a hundred and ten million years | 10 B I will set the alarm clock
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(1, 1, "National Geographic"), (5, 5, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_bang)), dict(t0=1.0, f=live(s_silence)), dict(t0=w(0) - .3, f=live(s_never)), dict(t0=w(1) - .3, f=live(s_thud)), dict(t0=w(2) - .3, f=live(s_blanket)), dict(t0=w(3) - .3, f=live(s_buried)), dict(t0=w(4) - .3, f=live(s_what)),
            dict(t0=w(5) - .3, f=live(s_box)), dict(t0=w(6) - .3, f=live(s_door)), dict(t0=w(7) - .3, f=live(s_solved)), dict(t0=w(8) - .3, f=live(s_wake)), dict(t0=w(9) - .3, f=live(s_little)), dict(t0=w(10) - .3, f=live(s_alarm))]


def floor(z=0., k=1., look="jade", seed=1, hole=None):
    """The bottom of the sea: grey-gold mud in soft ripples, sea lilies, shells; light from above. Returns tick(t)."""
    tk = D.deep(k, look)
    m = mat("fl_m", (.30, .25, .135), .95, bump=.6, bscale=7, col2=(.20, .175, .10), cscale=1.2)
    n = 210
    v = []
    for i in range(n):
        x = -13 + 26 * i / (n - 1)
        for j in range(n):
            y = -4 + 22 * (j / (n - 1)) ** 1.3
            h = .05 * math.sin(y * 5.5 + .9 * math.sin(x * 1.3) + K.fbm(x, y, 2, 3) * 4) + .22 * K.fbm(x * .3, y * .3, seed, 4)
            if hole:
                hx, hy, hr, hd = hole
                d = math.hypot((x - hx) / hr, (y - hy) / (hr * .55))
                h = lerp(h, h * .3 - hd * (1 - seg(d, .55, 1.05)) + .16 * math.exp(-((d - 1.12) / .16) ** 2), 1 - seg(d, 1.3, 1.7))
            v.append((x, y, z + h))
    K.mesh("fl", v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], m, None)
    q = random.Random(seed)
    LI = []
    cl = [mat("li%d" % i, c, .6, sss=.2) for i, c in enumerate(((.66, .26, .05), (.60, .46, .16), (.12, .38, .22)))]
    for i in range(26):
        x, y = q.uniform(-7, 7), q.uniform(2.5, 12)
        if hole and math.hypot((x - hole[0]) / hole[2], (y - hole[1]) / hole[2]) < 1.3:
            continue
        e = K.empty("li", (x, y, z))
        h = q.uniform(.7, 1.6)
        K.tube("li", [(0, 0, -.1), (.05, 0, h * .5), (0, 0, h)], .022, cl[i % 3], e, taper=(1.3, 1, .9))
        c = K.empty("lc", (0, 0, h), e)
        for a in np.linspace(0, 2 * PI, 11)[:-1]:
            K.tube("li", [(0, 0, 0), (.10 * math.cos(a), .10 * math.sin(a), .14), (.17 * math.cos(a), .17 * math.sin(a), .34), (.10 * math.cos(a), .10 * math.sin(a), .48)], .014, cl[i % 3], c, taper=(1.2, 1, .8, .2))
        LI.append((e, q.uniform(0, 6)))
    for i in range(24):
        x, y = q.uniform(-4, 4), q.uniform(-.8, 5)
        if hole and math.hypot((x - hole[0]) / hole[2], (y - hole[1]) / hole[2]) < 1.2:
            continue
        s = q.uniform(.05, .11)
        K.tube("sh", [(x + s * (1 - f) * math.cos(12 * f), y + s * (1 - f) * math.sin(12 * f) * .8, z + .03 + .3 * s * f) for f in np.linspace(0, .95, 30)], s * .30, (Y.CREAM(), Y.AMB(), Y.HORN())[i % 3], None, taper=[1.2, .8, .2])

    def f(t):
        if callable(tk):
            tk(t)
        for e, p in LI:
            e.rotation_euler = (.08 * math.sin(t * .8 + p), .11 * math.sin(t * .7 + 2 * p), 0)
    return f


def fish(n=14, seed=2, c=(0, 4, 2.0), R0=2.4):
    q = random.Random(seed)
    fm = [mat("fs%d" % i, c_, .3, coat=.6) for i, c_ in enumerate(((.60, .30, .04), (.42, .44, .22), (.10, .30, .20)))]
    F_ = []
    for i in range(n):
        e = K.empty("fi", (0, 0, 0))
        K.prim("uv_sphere", "fi", fm[i % 3], e, scale=(.11, .028, .055), segments=20, ring_count=12)
        tl = K.empty("ft", (-.09, 0, 0), e)
        K.prim("cone", "fi", fm[i % 3], tl, loc=(-.04, 0, 0), rot=(0, PI / 2, 0), scale=(1, .25, 1), radius1=.055, radius2=.01, depth=.09, vertices=10)
        for s in (-1, 1):
            K.prim("uv_sphere", "fi", Y.INK(), e, loc=(.075, s * .022, .012), radius=.010, segments=10, ring_count=8)
        F_.append((e, tl, q.uniform(0, 6), q.uniform(.6, 1.3) * R0, q.uniform(-.7, .7)))

    def f(t, scare=0.):
        for e, tl, p, r, z in F_:
            a = p + t * .55
            r2 = r * (1 + 1.6 * scare)
            e.location = (c[0] + r2 * math.cos(a), c[1] + .6 * r2 * math.sin(a), c[2] + z + .1 * math.sin(t + p))
            e.rotation_euler = (0, 0, a + PI / 2)
            tl.rotation_euler.z = .5 * math.sin(t * 9 + p)
    return f


class Dead:
    """The giant on its back at the bottom; plates down."""

    def __init__(self, loc=(0, 3, 0), rot=-PI / 2, s=1.):
        self.E = K.empty("dd", loc)
        self.E.rotation_euler.z = rot
        self.N = Y.Nodo((0, 0, 1.35 * s), 0, s, par=self.E)
        self.N.E.rotation_euler = (0, PI, 0)
        self.N.set(0, lid=1.)
        for e, ph, q, z in self.N.LG:
            f = 1 if e.location.y < 0 else -1
            e.rotation_euler = (.55 * f, q * .55, 0)
        self.N.H.rotation_euler = (-.20, 0, .1)


def s_bang(S, T):
    """BANG. White-gold ring of spray over the sea; legs, spoon, pot, two small figures fly out in a star; bits of water like glass."""
    import island
    A.air("open", 1.15)
    r = island.sea(.2, (.018, .17, .135))
    n = 1500
    q = np.random.default_rng(3)
    a, th = q.uniform(0, 6.28, n), q.uniform(.1, 1.45, n)
    v = q.uniform(3, 9.5, n)
    D_ = W.Dots(n, (.86, .90, .72), .35, "sp")
    RG = K.prim("torus", "rg", K.pbr("rg_m", (1, .84, .46), .3, emit=(1, .74, .30), es=2.5), None, major_radius=1, minor_radius=.05, major_segments=100)
    BL = K.prim("uv_sphere", "bl", K.pbr("bl_m", (1, .92, .66), .3, emit=(1, .84, .50), es=5.), None, segments=50, ring_count=30)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    SP, LI = Y.spoon(), Y.lid()
    A.key(1.3, (0, 4, 2))
    L1 = K.light("POINT", (0, 4.5, 1.4), 0, (1, .82, .42), .5)

    def anim(t, lt, u):
        r[0](t)
        s = lt
        g = 1 - math.exp(-3.5 * s)
        zz = .3 + v * np.cos(th) * g * .8 - 1.6 * s * s
        D_.set(np.column_stack([v * np.sin(th) * np.cos(a) * g * .8, 5 + v * np.sin(th) * np.sin(a) * g * .8, zz]), .045 * (zz > 0) * (.4 + .6 * th / 1.45) + 1e-5)
        RG.location, RG.scale = (0, 5, .35), (6.5 * g + .1, 6.5 * g + .1, 2.5 * (1 - g) + .1)
        k = seg(s, 0, .16)
        BL.location, BL.scale = (0, 5, .8), (2.6 * math.sin(PI * min(1, .25 + k * .75)) + 1e-3,) * 3
        L1.data.energy = 3500 * math.exp(-7 * s)
        z.location, z.rotation_euler = (-1.9 * g - .3, 4.6 - 2.8 * g, 1.0 + 2.9 * g - 1.9 * s * s), (2.2 * s, 1.5 * s, .4)
        zi(T, t, z, (.6, -.2, 1.62, 0, 0), (-.6, -.2, 1.62, 0, 0), 1, yaw=0, pitch=-.2, brows=1., blink=9)
        bu(T, t, lt, b, 1.7 * g + .2, 4.6 - 3.0 * g, .4, z=1.1 + 2.7 * g - 1.9 * s * s, look=(0, 0), wide=1, brow=1, tilt=3.2 * s, arms=(2.6, 2.6), blink=9)
        SP.location, SP.rotation_euler = (.3 * g, 4.6 - 4.2 * g, 1.3 + 2.2 * g - 1.6 * s * s), (9 * s, 7 * s, 0)
        LI.location, LI.rotation_euler = (-.6 * g, 4.6 - 3.4 * g, 1.3 + 1.0 * g - 1.6 * s * s), (7 * s, 5 * s, 0)
        w_ = .10 * math.exp(-4 * s)
        cam((w_ * math.sin(lt * 60) - .4 + .3 * u, -2.6, 1.6 + w_ * math.cos(lt * 53)), (0, 5, 2.0), 19, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_silence(S, T):
    """Silence. Under water: deep green-gold; from above comes, slowly, turning, the giant, arms of light round it; a trail of last bubbles; small fishes make way."""
    tk = floor(-3.4, 1.15, "jade", 2)
    DD = Dead((0, 5.5, 0), -PI / 2 + .3, 1.15)
    FI = fish(18, 3, (0, 5.5, 1.2), 2.8)
    n = 90
    D_ = W.Dots(n, (.66, .95, .78), .3, "bb")
    r_ = np.random.default_rng(3).random((n, 4))
    K.light("AREA", (0, 5, 7), 700, (.86, 1, .70), 3., (0, 5.5, 0)).visible_glossy = False

    def anim(t, lt, u):
        tk(t), FI(t, .5 * math.sin(PI * u))
        z = lerp(2.4, -.9, u)
        DD.E.location = (.3 * math.sin(lt * .6), 5.5, z)
        DD.E.rotation_euler = (.16 * math.sin(lt * .8), .22 * math.sin(lt * .7 + 1), -PI / 2 + .3 + .16 * lt)
        f = (r_[:, 2] + lt * .3) % 1
        D_.set(np.column_stack([DD.E.location.x + .9 * (r_[:, 0] - .5) * (1 + f) + .1 * np.sin(6 * f + 9 * r_[:, 3]), 5.5 + 1.0 * (r_[:, 1] - .5), z + 1.2 + 3.6 * f]), .010 + .035 * r_[:, 3] * f)
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.4, -1.6, u), lerp(-1.2, -.3, u)), (0, 5, lerp(1.6, .0, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def _swim(z, b, T, t, lt, zp, bp, yaw=0., mood=.6, za=None, ba=(1.9, 1.9), blook=(0, 0), pit=.0, zr=.3, br=-.2, blk=9):
    """Both float: soft kicks, arms in the water."""
    s = math.sin(lt * 1.7)
    z.location, z.rotation_euler = (zp[0], zp[1], zp[2] + .05 * s), (.35 + .06 * s, .04 * s, zr)
    a = za or ((.52, -.26 - .10 * s, 1.24 + .08 * s, -.3, -.2), (-.52, -.26 + .10 * s, 1.24 - .08 * s, .3, -.2))
    zi(T, t, z, a[0], a[1], 1, yaw=yaw, pitch=-.28 + pit, brows=mood, blink=lt - 1.7)
    bu(T, t, lt, b, bp[0], bp[1], br, z=bp[2] + .06 * math.sin(lt * 1.5 + 1), look=blook, wide=.6, brow=.7, tilt=.14 * math.sin(lt * 1.3), arms=(ba[0] + .2 * s, ba[1] - .2 * s), blink=blk)


def s_never(S, T):
    """I have never heard a balloon like this! Under water: Burghi, his antenna bent into a spiral, a starfish on one eye; Ziad knocks water out of his ear."""
    tk = floor(-.9, 1.15, "jade", 3)
    BB = Q.bubbles(60, ((-2.5, 2.5), (-.5, 5), (-1, 3)), 4)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    SF = K.empty("sf", (0, 0, 0))
    m = mat("sf_m", (.70, .28, .04), .8, bump=1.2, bscale=60)
    for i in range(5):
        a = i * 2 * PI / 5
        K.tube("sf", [(0, 0, 0), (.07 * math.sin(a), 0, .07 * math.cos(a)), (.13 * math.sin(a), .012, .13 * math.cos(a))], .034, m, SF, taper=(1.2, .9, .3))
    A.key(1.2, (0, .2, 1.2))

    def anim(t, lt, u):
        tk(t), BB(t)
        s = math.sin(lt * 9) * (math.sin(lt * 2) > -.2)
        _swim(z, b, T, t, lt, (-.58, .55, -.15), (.35, .20, .15), yaw=.25, za=((.42, -.30, 1.20, -.3, .1), (-.24, -.06, 1.60 + .02 * s, .9, .1)), ba=(1.8, 2.0), blook=(.1, .3), blk=lt - 1.2)
        bpy.context.view_layer.update()
        SF.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((.14, -.315, .07)) @ Matrix.Rotation(.25 * math.sin(lt * 1.5), 4, "Y") @ Matrix.Rotation(.35, 4, "Z")
        cam((lerp(.8, -.35, ease(u)), lerp(-1.9, -1.55, u), lerp(1.0, 1.25, u)), (-.02, .3, lerp(1.10, 1.15, u)), 24, roll=lerp(-.07, .06, u) + .02 * math.sin(lt))
        return {}
    return anim


def s_thud(S, T):
    """It fell on its back, into soft mud. Thud: the giant touches down; the mud goes aside in a slow ring like cream; a cloud rises; the shells hop."""
    tk = floor(0, 1.15, "jade", 4, hole=(0, 3.6, 2.7, .42))
    DD = Dead((0, 3.6, 0), -PI / 2 + .12, 1.0)
    n = 1800
    q = np.random.default_rng(5)
    a, r1, h1, p1 = q.uniform(0, 6.28, n), q.random(n), q.random(n), q.random(n)
    D_ = W.Dots(n, (.42, .35, .20), .05, "md")
    K.light("AREA", (-1, 2, 6), 520, (.90, 1, .70), 2.5, (0, 3.6, 0)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        k = seg(u, 0, .30)
        s = max(0, u - .28) * 3.2
        DD.E.location.z = lerp(1.9, -.50, 1 - (1 - k) ** 1.6) + .05 * math.exp(-5 * s) * math.sin(14 * s) * (s > 0)
        DD.E.rotation_euler = (.10 * (1 - k), .12 * (1 - k), -PI / 2 + .12)
        g = 1 - math.exp(-1.5 * s)
        R1 = 1.2 + 2.4 * g * (.5 + r1)
        X = np.column_stack([1.35 * R1 * np.cos(a), 3.6 + .75 * R1 * np.sin(a), .05 + 1.5 * g * h1 * np.exp(-((r1 - .4) / .35) ** 2) + .1 * np.sin(6 * p1 + lt)])
        D_.set(X, .055 * (.4 + p1) * (s > 0) * math.exp(-.35 * s) + 1e-5)
        cam((lerp(-2.4, .3, ease(u)), lerp(-1.9, -2.3, u), lerp(1.1, 1.6, u)), (0, 3.2, lerp(.95, .35, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_blanket(S, T):
    """And the mud covered it, like a blanket. Soft flakes sink; a brown edge creeps up over flank, legs, chin; Burghi pulls the last bit up with both claws and pats it smooth."""
    tk = floor(0, 1.1, "jade", 5, hole=(0, 3.0, 2.6, .42))
    DD = Dead((0, 3.0, -.50), -PI / 2 + .12, 1.0)
    b = Y.burghi(False, False)
    m = mat("fl_m", (.30, .25, .135), .95, bump=.6, bscale=7, col2=(.20, .175, .10), cscale=1.2)
    n, k_ = 120, 70
    X, V_ = np.meshgrid(np.linspace(-3.3, 3.3, n), np.linspace(0, 1, k_), indexing="ij")
    nz = np.array([[K.fbm(x * .9, v * 3, 4, 4) for v in np.linspace(0, 1, k_)] for x in np.linspace(-3.3, 3.3, n)])
    BL = K.mesh("bk", np.zeros((n * k_, 3)), [(i * k_ + j, (i + 1) * k_ + j, (i + 1) * k_ + j + 1, i * k_ + j + 1) for i in range(n - 1) for j in range(k_ - 1)], m, None)
    ns = 420
    D_ = W.Dots(ns, (.46, .40, .24), .08, "sn")
    r_ = np.random.default_rng(3).random((ns, 4))
    A.key(1.1, (0, 1.5, .8))

    def anim(t, lt, u):
        tk(t)
        k = lerp(.10, .92, ease(seg(u, .05, .85)))
        body = .52 * np.exp(-((X - .1) / 1.5) ** 4) + .16
        Yv = 4.7 - 3.1 * V_ * k + .10 * nz
        c = np.clip(1 - ((Yv - 3.0) / 1.0) ** 2, 0, 1) ** .5
        Z = np.maximum(-.10, c * (body + .22) + .06 * nz + .02) + .02 - .5 * (V_ > .985)
        BL.data.vertices.foreach_set("co", np.stack([X, Yv, Z], -1).astype(np.float32).ravel())
        BL.data.update()
        f = (r_[:, 2] + lt * .10) % 1
        D_.set(np.column_stack([-4 + 8 * r_[:, 0], -.5 + 6 * r_[:, 1], 3 * (1 - f)]), .008 + .010 * r_[:, 3])
        s = math.sin(lt * 5) * seg(u, .6, .7)
        ey = 4.7 - 3.1 * k
        bu(T, t, lt, b, -.55, ey - .55, PI - .35, z=.10 + .03 * math.sin(lt * 1.5), look=(0, -.3), wide=.2, brow=.6, tilt=.05, nod=.12, arms=(1.35 + .15 * s, 1.35 - .15 * s), blink=9)
        cam((lerp(1.7, -1.3, ease(u)), lerp(-1.9, -1.7, u), lerp(1.7, 1.5, u)), (lerp(.1, -.2, u), 2.6, lerp(.5, .55, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_buried(S, T):
    """Here is the secret of the skin: it was buried fast, and no one found it to eat it. Cut through the ground: above a long hungry fish with a napkin noses along the mud and finds nothing; a hand's width under it lies the giant, whole, asleep."""
    D.deep(1.0, "jade")
    m = mat("fl_m", (.30, .25, .135), .95, bump=.6, bscale=7, col2=(.20, .175, .10), cscale=1.2)
    m2 = mat("cu_m", (.17, .125, .065), .95, bump=.8, bscale=8, col2=(.11, .080, .042), cscale=2)
    n = 120
    X = np.linspace(-9, 9, n)
    top = [1.25 + .05 * math.sin(x * 5) + .15 * math.exp(-(x / 1.8) ** 2) for x in X]
    K.mesh("cu", [(x, 2.0, -3) for x in X] + [(x, 2.0, h) for x, h in zip(X, top)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m2, None)
    K.mesh("cu", [(x, 2.0, h) for x, h in zip(X, top)] + [(x, 16, h) for x, h in zip(X, top)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, None)
    for j in range(5):
        z0 = -.9 + .38 * j
        K.tube("cu", [(x, 1.99, z0 + .06 * math.sin(x * .9 + j) + .5 * math.exp(-(x / 2) ** 2) * (-.4 if j < 3 else .2)) for x in np.linspace(-6, 6, 50)], .018, mat("cu_l", (.30, .22, .11), .95), None)
    DD = Dead((.1, 1.98, -.05), -PI / 2, .92)
    E = K.empty("sf", (0, 0, 0))
    sk = mat("sk_s", (.18, .26, .15), .4, coat=.6, bump=.4, bscale=20, col2=(.10, .16, .10), cscale=3)
    BO = K.tube("sk", [(0, 0, 0)] * 14, .22, sk, E, [.50, .85, 1., 1.05, 1.05, 1., .92, .82, .70, .58, .45, .34, .24, .15])
    H = K.empty("sh", (0, 0, 0), E)
    K.prim("uv_sphere", "sk", sk, H, loc=(-.06, 0, .0), scale=(.26, .145, .15), segments=36, ring_count=24)
    for q in (-1, 1):
        K.prim("uv_sphere", "sk", Y.CREAM(), H, loc=(-.14, q * .115, .075), radius=.045, segments=20, ring_count=14)
        K.prim("uv_sphere", "sk", Y.INK(), H, loc=(-.158, q * .142, .070), radius=.024, segments=16, ring_count=10)
    K.tube("sk", [(-.29, -.06, -.05), (-.20, -.13, -.075), (-.08, -.142, -.045)], .010, Y.INK(), H)
    FN = K.mesh("sk", [(0, 0, 0), (.24, 0, .34), (.30, 0, 0)], [(0, 1, 2)], sk, E, smooth=False)
    FN.modifiers.new("s", "SOLIDIFY").thickness = .03
    TL = K.empty("st", (0, 0, 0), E)
    K.mesh("sk", [(0, 0, 0), (.30, 0, .36), (.20, 0, .02), (.24, 0, -.24)], [(0, 1, 2, 3)], sk, TL, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    NP = K.mesh("np", [(-.12, -.145, -.10), (.10, -.15, -.10), (.02, -.17, -.36), (-.06, -.17, -.34)], [(0, 1, 2, 3)], mat("np_m", (.62, .16, .03), .9), H, smooth=False)
    K.light("AREA", (-1, -1.8, 3.0), 170, (1, .92, .62), 1.8, (0, 2, .5)).visible_glossy = False
    K.light("AREA", (.1, .2, -.8), 34, (1, .74, .38), 1.6, (0, 2, .1)).visible_glossy = False

    def anim(t, lt, u):
        x = lerp(2.4, -1.9, u)
        sn = .04 * math.sin(lt * 13) * (math.sin(lt * 2.2) > 0)
        P = [(x + .115 * i, 1.55 + .02 * i * math.sin(lt * 5 - i * .55), 1.78 + .012 * i) for i in range(14)]
        A.pts(BO, P)
        H.location, H.rotation_euler = P[0], (0, .30 + sn, 0)
        FN.location = Vector(P[4]) + Vector((0, 0, .16))
        TL.location, TL.rotation_euler = P[-1], (0, 0, .4 * math.sin(lt * 5 - 7.5))
        cam((lerp(1.5, -.8, ease(u)), lerp(-3.1, -2.5, u), lerp(1.7, .95, u)), (lerp(.5, -.15, u), 1.9, lerp(1.0, .72, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def _crystals(n=60, seed=1, R0=(1.9, .9), c=(0, 2.6, 0)):
    """Honey-brown crystals which grow out of the mud in a ring. Returns set(k)."""
    q = random.Random(seed)
    m = [K.pbr("cy%d" % i, a, .12, coat=1., alpha=.88, sss=.35, col2=b, cscale=3) for i, (a, b) in enumerate((((.72, .40, .07), (.46, .20, .03)), ((.80, .62, .22), (.58, .34, .08)), ((.40, .46, .20), (.22, .30, .12))))]
    L_ = []
    for i in range(n):
        a = 2 * PI * i / n + q.uniform(-.05, .05)
        w_ = q.uniform(.85, 1.2)
        x, y = c[0] + R0[0] * w_ * math.cos(a), c[1] + R0[1] * w_ * math.sin(a)
        e = K.empty("cy", (x, y, c[2]))
        e.rotation_euler = (q.uniform(-.35, .35) + .35 * math.sin(a), q.uniform(-.35, .35) + .35 * math.cos(a), q.uniform(0, 3))
        h, r = q.uniform(.25, .75), q.uniform(.05, .12)
        K.prim("cylinder", "cy", m[i % 3], e, loc=(0, 0, h / 2), radius=r, depth=h, vertices=6)
        K.prim("cone", "cy", m[i % 3], e, loc=(0, 0, h + r * .75), radius1=r, radius2=.001, depth=r * 1.5, vertices=6)
        L_.append((e, q.uniform(0, .6)))

    def f(k):
        for e, d in L_:
            s = ease(seg(k, d, d + .4))
            e.scale = (.3 + .7 * s, .3 + .7 * s, s + 1e-3)
    return f


def s_what(S, T):
    """And what is this, growing round it? A tinkling: out of the mud before Burghi's nose a small honey-coloured point grows, then ten; one lifts him up."""
    tk = floor(0, 1.1, "gold", 6)
    CY = _crystals(26, 3, (.75, .28), (.10, .10, -.02))
    b = Y.burghi(False, False)
    C1 = _crystals(3, 8, (.10, .08), (.05, .62, -.02))
    A.key(1.2, (0, .4, .9))

    def anim(t, lt, u):
        tk(t)
        CY(u * 1.1), C1(seg(u, .55, 1) * 1.2)
        k = seg(u, .62, .95)
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .05, .65, .1 * s, z=.05 + .32 * ease(k), look=(.4 * s, lerp(-.7, .2, k)), wide=lerp(.3, 1, k), brow=lerp(.3, 1, k), tilt=.05 * s + .12 * k, nod=.12 * (1 - k), arms=(1.3, 1.5), blink=lt - 1.)
        cam((lerp(-.9, .40, ease(u)), lerp(-1.8, -1.6, u), lerp(.45, .85, u)), (.05, .5, lerp(.62, .92, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_box(S, T):
    """Minerals from the water made round it a box of stone. Like frost on a window the crystals run round the sleeper, along the plates, meet above it; the light in them goes round once."""
    tk = floor(0, 1.05, "gold", 7, hole=(0, 3.0, 2.6, .30))
    N = Y.Nodo((-.2, 3.0, -.35), -PI / 2 + .05, 1., kind="stone")
    N.set(0, lid=1.)
    CY = _crystals(110, 4, (2.75, 1.15), (0, 3.0, -.10))
    C2 = _crystals(60, 6, (2.2, .75), (0, 3.4, .05))
    L1 = K.light("POINT", (0, 3, .6), 0, (1, .62, .18), .1)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1., (0, 1.8, .8))

    def anim(t, lt, u):
        tk(t)
        CY(u * 1.15), C2(u * 1.1 - .1)
        a = -2.4 + 5.2 * u
        L1.location = (3.0 * math.sin(a), 3.0 - 1.45 * math.cos(a), .45)
        L1.data.energy = 60 * seg(u, .1, .3)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (-1.35, .75, -.10 + .05 * g), (.22, 0, .75)
        zi(T, t, z, (.48, -.36, 1.28 + .06 * g, -.6, .1), (-.42, -.20, 1.10 - .05 * g, .3, -.2), 1, yaw=.2, pitch=-.08, brows=.8, blink=lt - 2.)
        cam((lerp(-1.9, .9, ease(u)), lerp(-2.2, -1.7, u), lerp(1.0, 1.5, u)), (lerp(-.35, .05, u), 2.4, lerp(.75, .55, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_door(S, T):
    """A bed of mud... and a door of stone. Burghi pushes a last flat slab of stone before the sleeper's face like a door, hangs a small sign: a drawn moon; and lays his claw before his mouth: sh."""
    tk = floor(0, 1.0, "gold", 8)
    N = Y.Nodo((.15, 3.2, -.28), .04, 1., kind="stone")
    N.set(0, lid=1., look=(0, .05))
    CY = _crystals(40, 5, (1.4, .5), (.1, 2.2, -.05))
    CY(9)
    SL = K.empty("sl", (0, 0, 0))
    o = K.prim("cube", "sl", Y.ROCK(), SL, loc=(0, 0, .72), scale=(.62, .09, .72), size=2, bevel=.05)
    SG = K.empty("sg", (0, -.115, .95), SL)
    K.prim("cube", "sg", Y.WALN(), SG, scale=(.19, .012, .13), size=2, bevel=.01)
    P = [(.075 * math.cos(a), .075 * math.sin(a)) for a in np.linspace(.9, 2 * PI - .9, 26)] + [(.035 + .060 * math.cos(a), .060 * math.sin(a)) for a in np.linspace(2 * PI - 1.35, 1.35, 22)]
    K.mesh("sg", [(x, -.016, y) for x, y in P], [tuple(range(len(P)))], K.pbr("bo_g", (1, .50, .08), .3, emit=(1, .42, .05), es=1.6), SG, smooth=False)
    K.tube("sg", [(-.15, 0, .13), (0, -.01, .25), (.15, 0, .13)], .006, Y.HORN(), SG)
    b = Y.burghi(False, False)
    A.key(1.1, (0, .8, .9))

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .02, .45))
        SL.location = (lerp(1.55, .30, k), 1.20, -.04)
        q = ease(seg(u, .55, .70))
        p = math.sin(lt * 8) * (u < .45)
        bu(T, t, lt, b, lerp(1.95, .95, k) - .55 * q + 0, lerp(1.1, .35, q), lerp(-1.25, -.05, q), z=.04, look=(lerp(-.2, .0, q), .05), wide=.3, brow=.7, tilt=lerp(.14, .0, q) + .02 * p, arms=(lerp(1.5, 1.0, q), lerp(1.5, 2.35, q)), blink=lt - 1.6)
        SG.rotation_euler.y = .12 * math.sin(lt * 4) * math.exp(-2 * max(0, u - .45))
        cam((lerp(-1.1, .15, ease(u)), lerp(-1.9, -1.6, u), lerp(1.2, 1.05, u)), (lerp(.35, .35, u), .9, lerp(.80, .92, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_solved(S, T):
    """The riddle is solved: a river, a balloon, a sea, and mud! Ziad, floating, deals four picture cards into the water; they stand still one after the other: wave, balloon, fish, blanket."""
    tk = floor(-.9, 1.15, "jade", 9)
    BB = Q.bubbles(40, ((-2.5, 2.5), (0, 5), (-1, 3)), 8)
    z = Y.ziad((0, 0, 0), 0)
    pa, ink, gold = Y.PAPER(), Y.INK(), mat("sv_g", (.70, .32, .03), .5)
    gn, bl = mat("sv_n", (.06, .26, .12), .6), mat("sv_b", (.04, .28, .24), .6)
    CD = []
    for i in range(4):
        e = K.empty("cd", (0, 0, 0))
        K.prim("cube", "cd", gold, e, loc=(0, .006, 0), scale=(.150, .006, .205), size=2, bevel=.012)
        K.prim("cube", "cd", pa, e, scale=(.138, .008, .193), size=2, bevel=.010)
        if i == 0:
            for j in range(4):
                K.tube("cd", [(x, -.012, .09 - .06 * j + .022 * math.sin(x * 48 + j)) for x in np.linspace(-.11, .11, 26)], .010, bl, e)
        elif i == 1:
            K.prim("uv_sphere", "cd", gold, e, loc=(0, -.010, .05), scale=(.075, .008, .090), segments=36, ring_count=20)
            K.tube("cd", [(0, -.012, -.04), (.02, -.012, -.09), (-.015, -.012, -.15)], .005, ink, e)
        elif i == 2:
            K.prim("uv_sphere", "cd", bl, e, loc=(-.015, -.010, .02), scale=(.080, .008, .045), segments=36, ring_count=20)
            K.mesh("cd", [(.05, -.014, .02), (.11, -.014, .07), (.11, -.014, -.03)], [(0, 1, 2)], bl, e, smooth=False)
            K.prim("uv_sphere", "cd", ink, e, loc=(-.055, -.018, .032), scale=(.009, .004, .009), segments=12, ring_count=8)
        else:
            P = [(-.115, -.03), (-.07, .04), (0, .065), (.07, .04), (.115, -.03), (.115, -.12), (-.115, -.12)]
            K.mesh("cd", [(x, -.012, y) for x, y in P], [tuple(range(7))], mat("fl_m", (.30, .25, .135), .95), e, smooth=False)
            for j in range(4):
                K.prim("cone", "cd", gold, e, loc=(-.06 + .04 * j, -.013, .075 + .008 * (1.5 - abs(j - 1.5))), scale=(1, .2, 1), radius1=.014, radius2=.002, depth=.035, vertices=10)
        CD.append(e)
    A.key(1.3, (0, .2, 1.2))

    def anim(t, lt, u):
        tk(t), BB(t)
        s = math.sin(lt * 1.7)
        i0 = min(3, int(seg(u, .14, .86) * 4))
        tx = -.30 + .32 * i0
        z.location, z.rotation_euler = (-.55, .55, -.15 + .04 * s), (.25, 0, .35)
        p = z.matrix_basis.inverted() @ Vector((min(tx + .02, .10), -.02, 1.02))
        zi(T, t, z, (min(p.x, .52), p.y, p.z, -.3, .3), (-.46, -.22, 1.14 - .06 * s, .3, -.2), 1, yaw=.28, pitch=-.08, brows=.9, blink=lt - 2.6)
        w_ = z.matrix_basis @ Vector((.30, -.45, 1.1))
        for i, e in enumerate(CD):
            f = ease(seg(u, .14 + .18 * i, .26 + .18 * i))
            tg = Vector((-.32 + .345 * i, -.10 + .03 * math.sin(i), 1.32 + .05 * math.sin(lt * 1.3 + i) + (.05 if i % 2 else 0)))
            e.location = w_.lerp(tg, f)
            e.rotation_euler = (.05 * math.sin(lt + i), .08 * math.sin(lt * 1.2 + i) + 0 * f, 2 * PI * (1 - f))
            e.scale = (max(f, .02),) * 3
        cam((lerp(-.6, .55, ease(u)), lerp(-1.95, -1.7, u), lerp(1.1, 1.25, u)), (lerp(.02, .14, u), .2, lerp(1.18, 1.22, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wake(S, T):
    """And when does it wake? Burghi lays his ear against the stone door; a small crab beside him does the same."""
    tk = floor(0, 1.0, "gold", 10)
    CY = _crystals(46, 7, (1.6, .5), (.9, 1.6, -.05))
    CY(9)
    K.prim("cube", "sl", Y.ROCK(), None, loc=(.88, .85, .72), scale=(.46, .12, .82), size=2, bevel=.06)
    b = Y.burghi(False, False)
    CB = K.empty("cb", (.36, .28, .06))
    CB.rotation_euler = (0, .0, .9)
    cm = mat("cb_m", (.60, .15, .025), .35, coat=.8)
    K.prim("uv_sphere", "cb", cm, CB, loc=(0, 0, .05), scale=(.085, .06, .045), segments=26, ring_count=18)
    for q in (-1, 1):
        K.tube("cb", [(q * .025, -.03, .08), (q * .03, -.04, .135)], .006, cm, CB)
        K.prim("uv_sphere", "cb", Y.INK(), CB, loc=(q * .03, -.045, .145), radius=.013, segments=14, ring_count=10)
        K.prim("uv_sphere", "cb", cm, CB, loc=(q * .10, -.05, .07), scale=(.030, .040, .022), segments=18, ring_count=12)
        for i in range(3):
            K.tube("cb", [(q * .06, -.02 + .025 * i, .05), (q * .12, -.03 + .035 * i, .08), (q * .145, -.03 + .04 * i, .0)], .008, cm, CB, [1.2, .9, .3])
    A.key(1.2, (0, .2, 1.))

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, .0, .30))
        s = math.sin(lt * 2)
        bu(T, t, lt, b, lerp(-.25, .02, k), .30, -.10, z=.03, look=(lerp(.5, -.3, k), lerp(0, .3, k)), wide=.3, brow=.8, tilt=.30 * k, arms=(.9, 1.7 * k + .7 * (1 - k)), blink=lt - 1.)
        CB.location.x = lerp(.25, .36, k)
        CB.rotation_euler.y = .3 * k
        cam((lerp(-.85, .25, ease(u)), lerp(-1.75, -1.5, u), lerp(.85, 1.0, u)), (.15, .3, lerp(.88, .92, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_little(S, T):
    """In a little... a hundred and ten million years. Ziad, hands behind his neck, swims on his back along; above him the light ring of the surface; the number of zeros goes away as a row of jellyfish: eight round bells."""
    tick = D.deep(1.15, "gold")
    z = Y.ziad((0, 0, 0), 0)
    JF = []
    gm = K.pbr("jf_m", (.92, .72, .34), .1, coat=1., alpha=.42, sss=.5, emit=(1, .62, .20), es=.35)
    for i in range(7):
        e = K.empty("jf", (0, 0, 0))
        B_ = K.empty("jb", (0, 0, 0), e)
        V.lathe("jf", [(.0, .16), (.08, .15), (.15, .10), (.185, .02), (.17, -.03), (.12, -.01), (.0, .03)], gm, B_, n=50)
        TN = [K.tube("jf", [(0, 0, 0)] * 8, .008, gm, e, [1.2, 1.1, 1, .9, .8, .6, .4, .2]) for _ in range(7)]
        JF.append((e, B_, TN))
    A.key(1.2, (0, .5, 1.))

    def anim(t, lt, u):
        if callable(tick):
            tick(t)
        s = math.sin(lt * 1.5)
        z.location, z.rotation_euler = (lerp(.2, -.1, u), .55, .15 + .05 * s), (.30, .10 * s, .15)
        k = seg(u, .42, .55)
        zi(T, t, z, (lerp(.46, .30, k), lerp(-.30, -.34, k), lerp(1.24 + .06 * s, 1.10, k), -.4, .1), (lerp(-.46, -.30, k), lerp(-.30, -.34, k), lerp(1.24 - .06 * s, 1.10, k), .4, .1), 1, yaw=-.25 * k, pitch=-.12, brows=lerp(.3, .9, k), blink=lt - 1.5)
        for i, (e, B_, TN) in enumerate(JF):
            p = math.sin(lt * 2.6 + i * .7)
            f = seg(u, .28 + .07 * i, .40 + .07 * i)
            e.location = (-1.55 + .52 * i, 1.6 + .4 * math.sin(i * 1.7), lerp(-1.0, 1.55 + .22 * math.sin(i * 1.3), ease(f)) + .05 * p)
            B_.scale = (1 - .12 * p, 1 - .12 * p, 1 + .14 * p)
            for j, tb in enumerate(TN):
                a = j * 2 * PI / 7
                A.pts(tb, [(.12 * (1 - .05 * h) * math.cos(a) + .04 * math.sin(lt * 2 - h + j), .12 * math.sin(a), -.02 - .085 * h) for h in range(8)])
        cam((lerp(-.8, .55, ease(u)), lerp(-2.2, -1.9, u), lerp(1.0, 1.25, u)), (lerp(.05, .0, u), .8, lerp(1.2, 1.32, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def clock():
    """An old alarm clock with two bells; hand empties for hour and minute."""
    E = K.empty("al", (0, 0, 0))
    K.prim("cylinder", "al", Y.COPPER(), E, loc=(0, 0, .17), rot=(PI / 2, 0, 0), radius=.15, depth=.10, vertices=70, bevel=.02)
    K.prim("cylinder", "al", Y.CREAM(), E, loc=(0, -.053, .17), rot=(PI / 2, 0, 0), radius=.128, depth=.006, vertices=70)
    for a in range(12):
        K.prim("cube", "al", Y.INK(), E, loc=(.108 * math.sin(a * PI / 6), -.058, .17 + .108 * math.cos(a * PI / 6)), rot=(0, a * PI / 6, 0), scale=(.004, .002, .010), size=2)
    HD = []
    for l, w_ in ((.060, .006), (.092, .004)):
        h = K.empty("ah", (0, -.062, .17), E)
        K.prim("cube", "al", Y.INK(), h, loc=(0, 0, l / 2), scale=(w_, .002, l / 2), size=2)
        HD.append(h)
    BL = []
    for q in (-1, 1):
        K.tube("al", [(q * .08, 0, .05), (q * .13, 0, -.005)], .014, Y.BRASS(), E)
        o = K.prim("uv_sphere", "al", Y.BRASS(), E, loc=(q * .085, 0, .335), scale=(.062, .062, .048), segments=30, ring_count=20)
        BL.append(o)
    HM = K.empty("hm", (0, 0, .31), E)
    K.tube("al", [(0, 0, 0), (0, 0, .07)], .006, Y.STEEL(), HM)
    K.prim("uv_sphere", "al", Y.STEEL(), HM, loc=(0, 0, .075), radius=.017, segments=16, ring_count=10)
    return E, HD, HM


def s_alarm(S, T):
    """I will set the alarm clock. Burghi winds a big old alarm clock under water, puts it on the stone; tick, tock; sand sinks on it; the camera draws back until it is a small point of copper in the deep."""
    tk = floor(0, 1.05, "gold", 11)
    CY = _crystals(60, 9, (1.5, .6), (.6, 1.9, -.05))
    CY(9)
    K.prim("cube", "sl", Y.ROCK(), None, loc=(.45, .75, .25), scale=(.38, .26, .28), size=2, bevel=.06)
    b = Y.burghi(False, False)
    AL, HD, HM = clock()
    AL.scale = (1.35,) * 3
    KL = A.key(1.2, (0, .4, .9))
    LS = [o for o in bpy.data.objects if o.type == "LIGHT"]
    E0 = [o.data.energy for o in LS]
    AL.location = (.45, .62, .52)

    def anim(t, lt, u):
        tk(t)
        w_ = seg(u, .0, .45)
        s = math.sin(lt * 9) * (w_ < 1)
        q = ease(seg(u, .50, .85))
        bu(T, t, lt, b, lerp(-.12, -.95, q), lerp(.35, .9, q), lerp(.65, .2, q), z=.03 + .4 * q, look=(.3, -.3), wide=.2, brow=.7, tilt=.05 * s, nod=.06, arms=(.9, lerp(1.45 + .12 * s, 1.0, q)), blink=lt - 1.2)
        AL.rotation_euler = (0, .03 * s, -.25)
        HD[1].rotation_euler.y, HD[0].rotation_euler.y = lt * (7 if w_ < 1 else .5) + 1, lt * (.6 if w_ < 1 else .05) + 2
        for o, e in zip(LS, E0):
            o.data.energy = e * lerp(1, .55, q)
        cam((lerp(-.55, .15, ease(u)), lerp(-1.6, -3.0, ease(seg(u, .3, 1))), lerp(1.05, 1.5, u)), (lerp(.18, .30, u), .5, lerp(.86, .70, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim
