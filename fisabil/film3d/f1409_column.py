"""FILM 14, scene 9: an explosion without fire. The night once more, seen from the hill.

Lines: 0 B what is this sound? | 1 Z one bubble... then a thousand... then a billion | (the lake swells, a white column stands up) 2 B a column of water! Higher than a tower! | 3 Z it reached about a hundred metres |
4 Z and with it came about one cubic kilometre of a gas that cannot be seen | 5 B and it walked down to the valley... | 6 Z it walked with the speed of a car, and came more than twenty kilometres far | 7 B and why did the water become red? |
8 Z at the bottom there was dissolved iron; it came out into the air and rusted | 9 B a whole lake has rusted! This is the worst of my nightmares!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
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
SOURCES = [(3, 3, "EARTH Magazine"), (4, 4, "Nature 2021"), (6, 6, "EARTH Magazine"), (8, 8, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sound)), dict(t0=w(1) - .3, f=live(s_many)), dict(t0=T.we(1) + .15, f=live(s_column)), dict(t0=w(2) - .3, f=live(s_tower)), dict(t0=w(3) - .3, f=live(s_far)), dict(t0=w(4) - .3, f=live(s_cube)),
            dict(t0=w(5) - .3, f=live(s_walk)), dict(t0=w(6) - .3, f=live(s_speed)), dict(t0=w(7) - .3, f=live(s_dip)), dict(t0=w(8) - .3, f=live(s_iron)), dict(t0=w(9) - .3, f=live(s_rust))]


class Jet:
    """The great column: a white trunk of water and foam with a crown that opens and falls back. set(t, H, k): H = height, k = width."""

    def __init__(self, at, n=2600, seed=1):
        q = np.random.default_rng(seed)
        self.at, self.n = np.array(at, float), n
        self.D = W.Dots(n, (.88, 1, .92), .42, "jet")
        self.D.o.visible_shadow = False
        self.a, self.r, self.p, self.h, self.s = q.uniform(0, 6.3, n), np.sqrt(q.uniform(0, 1, n)), q.uniform(0, 1, n), q.uniform(.5, 1.08, n), q.uniform(.5, 1.3, n)
        self.m = 110
        self.M = L.Mist(self.m, (.84, 1, .92), .085, .20, 11, 3.)
        self.b = q.uniform(0, 1, (self.m, 4))
        self.F = L.Mist(50, (.80, .98, .88), .06, .12, 12, 3.)

    def set(self, t, H=5., k=1.):
        u = (self.p + t * .42) % 1
        z = H * self.h * np.where(u < .5, 1 - (1 - 2 * u) ** 2.2, 1 - (2 * u - 1) ** 2.4)
        r = k * self.r * (.16 + .10 * z / max(H, .1) + 1.15 * np.maximum(0, u - .42) ** 1.35)
        self.D.set(self.at + np.stack([r * np.cos(self.a), r * np.sin(self.a), np.maximum(0, z)], 1), .034 * k ** .5 * self.s * (1 if H > .05 else 0) + 1e-5)
        P, R_ = [], []
        for i in range(self.m):
            a, b, c, d = self.b[i]
            q = (a + t * .5) % 1
            up = i < self.m * .62
            if up:
                zz, rr = H * q, .16 * k * c
                s = k * (.16 + .13 * q) * (.8 + .4 * d)
            else:
                zz, rr = H * (1.0 - .75 * q ** 1.6), k * (.18 + .95 * q) * (.6 + .4 * c)
                s = k * (.20 + .22 * q) * (1 - q) ** .5
            P.append(tuple(self.at + np.array((rr * math.cos(6.3 * b), rr * math.sin(6.3 * b), zz))))
            R_.append(max(1e-3, s * (H > .1)))
        self.M.set(P, R_, 1.15)

    def foot(self, t, k):
        """The gas that runs away from the foot of the column over the water."""
        P, R_ = [], []
        for i in range(50):
            a, b, c, d = self.b[i]
            q = (a + t * .16) % 1
            P.append(tuple(self.at + np.array((5.5 * k * q * math.cos(6.3 * b), 4.6 * k * q * math.sin(6.3 * b), .12))))
            R_.append(max(1e-3, k * (.35 + 1.1 * q) * min(1, (1 - q) * 3)))
        self.F.set(P, R_, .32)


def lake(k=1.3, moon=(-8, 16), grass=700, **a):
    a = dict(dict(c=(0, 11), r=(10.5, 8.6), trees=26, amp=1.4, clear=((-3.4, 3.4), (-9, 2.4)), seed=14.), **a)
    return L.Country("night", L.INK, grass=grass, moon=moon, k=k, **a)


def s_sound(S, T):
    """What is this sound? The hill over the lake in the night; both hold still; on the black water the moon's road breaks into a thousand pieces."""
    W_ = lake()
    b, z = L.burghi(), L.ziad((.42, .10, W_.h(.42, .1)), .35)

    def anim(t, lt, u):
        k = seg(u, .15, .7)
        W_.wave(lambda X, Y: .006 * np.sin(X * 2 + t) + .020 * k * np.sin(X * 9 + lt * 20) * np.sin(Y * 8 - lt * 17))
        W_.grass.set(t)
        bu(T, t, lt, b, -.42, -.05, lerp(.3, .75, seg(u, .3, .5)), z=W_.h(-.42, -.05), look=(.6, .1), wide=.8, brow=.6, tilt=.12, arms=(1., 2.3), blink=lt - 1.6)
        L.visor(0)
        zi(T, t, z, (.28, -.40, 1.02, -.7, .3), None, ease(seg(lt, .3, .8)), brows=.5, yaw=-.3 + .6 * seg(u, .5, .7), blink=lt - .9)
        h0 = W_.h(0, 0)
        cam((lerp(-1.4, .5, u), lerp(-3.4, -3.0, u), h0 + lerp(1.6, 1.4, u)), (0, 0, h0 + 1.16), 29, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_many(S, T):
    """One bubble... then a thousand... then a billion. In the black deep one single silver bubble rises past us; then a string; then the whole dark is full of them and they race."""
    L.under(k=1.)
    H_.gradient((0, 24, -10), (90, 46), [(0, (.001, .008, .010)), (.5, (.003, .035, .032)), (1, (.02, .16, .12))], 1.)
    K.light("AREA", (-2.6, -2.6, 2.6), 160, (.75, 1, .85), 1.6, (0, 0, .5)).visible_glossy = False
    K.light("AREA", (2.6, -1.0, -1.6), 90, (1, .62, .25), 1.4, (0, 0, .5)).visible_glossy = False
    m = K.pbr("bbm", (.80, 1, .92), .05, coat=1., alpha=.40, emit=(.65, 1, .85), es=.22)
    B1 = K.prim("uv_sphere", "bb1", m, None, radius=1, segments=60, ring_count=40)
    n = 5200
    D = W.Dots(n, (.72, 1, .86), .50, "bbs")
    q = np.random.default_rng(6)
    x, y, p, v, o = q.uniform(-4.6, 4.6, n), q.uniform(-1.6, 6, n), q.uniform(0, 1, n), q.uniform(.7, 1.4, n), np.sort(q.uniform(0, 1, n))
    s = q.uniform(.018, .062, n) * np.where(q.uniform(0, 1, n) > .97, 2.2, 1)

    def anim(t, lt, u):
        k = seg(u, 0, .34)
        B1.location = (.16 * math.sin(lt * 4), -.8, lerp(-1.4, 3.4, k ** 1.3))
        w = .10 * math.sin(lt * 9)
        r = .20 + .12 * k
        B1.scale = (r * (1.12 + w), r * (1.12 - w), r * (.88))
        c = np.clip((u - .30) / .70, 0, 1) ** 3.2                                    # how many are awake
        z = (p + lt * v * (.18 + .55 * u)) % 1 * 7.2 - 3.4
        on = np.clip((c - o) * 60, 0, 1)
        D.set(np.stack([x + .06 * np.sin(z * 5 + p * 9), y, z], 1), s * on + 1e-5)
        cam((lerp(-.5, .4, u), lerp(-3.4, -3.0, u), lerp(-.5, .35, u)), (0, 0, lerp(.1, .6, u)), 28, roll=lerp(-.05, .08, u) + .012 * c * math.sin(lt * 40))
        return {}
    return anim


def s_column(S, T):
    """No word. The black lake swells in the middle like a back; the skin tears; a white column stands up, slowly, and higher, and higher, until it is over the hills and the moon is behind it."""
    W_ = lake(1.5, (3.6, 17), grass=500)
    J = Jet((0, 11, 0), 3000)
    LI = K.light("AREA", (0, 3.5, 3.0), 0, (.62, 1, .80), 3., (0, 11, 4))
    LI.visible_glossy = False

    def anim(t, lt, u):
        a = ease(seg(u, .02, .26))
        up = ease(seg(u, .20, .92))
        W_.wave(lambda X, Y: 1.05 * a * (1 - .75 * seg(u, .24, .5)) * np.exp(-((X / 2.6) ** 2 + ((Y - 11) / 2.3) ** 2)) + .05 * a * np.sin(2.4 * np.hypot(X, Y - 11) - lt * 7) + .02 * a * np.sin(X * 7 + lt * 15) * np.sin(Y * 6))
        W_.grass.set(t, lambda x, y: (0 * x, -.5 * up + 0 * y))
        J.set(t, 9.4 * up, .35 + 1.25 * up)
        J.foot(t, seg(u, .45, 1.))
        LI.data.energy = 900 * up
        sh = .02 * up * (1 - .5 * u)
        cam((lerp(-2.6, 1.2, u) + sh * math.sin(lt * 37), lerp(-5.8, -7.4, u), lerp(1.7, 2.2, u) + sh * math.sin(lt * 31)), (0, 10, lerp(.9, 5.0, ease(seg(u, .2, .95)))), 29, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_tower(S, T):
    """A column of water! Higher than a tower! From below, past Burghi's helmet: the white trunk goes up and up out of the picture; drops rain on his visor."""
    W_ = lake(1.6, (-6, 20), grass=500, c=(1.2, 9.5), r=(9.5, 7.4))
    J = Jet((1.4, 9.5, 0), 3000, 2)
    b = L.burghi()
    K.light("AREA", (0, 2.5, 3.0), 800, (.62, 1, .80), 3., (1.4, 9.5, 4)).visible_glossy = False
    h0 = W_.h(-.75, 0)

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .06 * np.sin(2.4 * np.hypot(X - 1.4, Y - 9.5) - lt * 7) + .02 * np.sin(X * 7 + lt * 15) * np.sin(Y * 6))
        W_.grass.set(t, lambda x, y: (0 * x, -.5 + 0 * y))
        J.set(t, 10.5, 1.7)
        J.foot(t, 1.)
        bu(T, t, lt, b, -.75, 0, 2.55, z=h0, look=(0, .8), wide=1., brow=.8, nod=-.30, arms=(2.3 + .1 * math.sin(lt * 9), 2.3), blink=9)
        L.visor(0)
        cam((lerp(-1.9, -.7, u), lerp(-2.7, -3.0, u), h0 + lerp(1.15, .45, u)), (lerp(.05, .35, u), 4, lerp(1.6, 3.3, ease(u))), 24, roll=lerp(-.06, .06, u) + .008 * math.sin(lt * 33))
        return {}
    return anim


def s_far(S, T):
    """It reached about a hundred metres. From far and high: hills like a dark sea, in one bowl the thin white column with its crown in the moonlight, higher than every tree and every hill."""
    W_ = L.Country("night", L.INK, c=(0, 17), r=(7, 6), grass=0, moon=(10, 19), trees=70, bush=50, amp=1.7, rise=.9, clear=((-1, 1), (-9, -2)), seed=15., k=1.7)
    J = Jet((0, 17, 0), 2600, 3)
    K.light("AREA", (0, 9, 6.0), 1300, (.62, 1, .80), 4., (0, 17, 4)).visible_glossy = False

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .06 * np.sin(2.4 * np.hypot(X, Y - 17) - lt * 6))
        J.set(t, 9.0, 1.35)
        J.foot(t, 1.15)
        cam((lerp(-5.5, 3.5, ease(u)), lerp(-5.5, -6.5, u), lerp(7.2, 6.4, u)), (0, 16, lerp(3.4, 3.9, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_cube(S, T):
    """One cubic kilometre of a gas that cannot be seen. Over the lake grows a cube of thin light, so big that the hills fit in; in it the pale breath fills up to the top; then the light goes out and one sees... nothing."""
    W_ = L.Country("night", L.INK, c=(0, 16), r=(4.4, 3.7), grass=0, moon=(-13, 17), trees=80, bush=50, amp=1.5, rise=.8, clear=((-1, 1), (-9, -2)), seed=15., k=1.7)
    m = K.pbr("cbe", (1, .7, .2), .4, emit=(1, .56, .08), es=3.)
    A = 5.6
    C_ = [Vector((x * A, 16 + y * A, z * 2 * A * .86 - .3)) for z in (0, 1) for y in (-1, 1) for x in (-1, 1)]
    ED = [(0, 1), (0, 2), (1, 3), (2, 3), (0, 4), (1, 5), (2, 6), (3, 7), (4, 5), (4, 6), (5, 7), (6, 7)]
    O = [K.tube("cbe", [tuple(C_[a]), tuple(C_[b])], .045, m) for a, b in ED]
    n = 240
    M = L.Mist(n, (.72, .92, .60), .050, .08, 9, 3.5)
    q = np.random.default_rng(4)
    x, y, z, s = q.uniform(-.9, .9, n), q.uniform(-.9, .9, n), np.sort(q.uniform(0, 1, n)), q.uniform(.9, 1.7, n)

    def anim(t, lt, u):
        W_.wave(t=t)
        for (a, b), o in zip(ED, O):
            lo = min(a, b) < 4 and max(a, b) >= 4
            k = seg(u, .04, .16) if max(a, b) < 4 else seg(u, .14, .32) if lo else seg(u, .30, .42)
            p = o.data.splines[0].bezier_points
            p[0].co, p[1].co = C_[a], C_[a].lerp(C_[b], max(.001, k))
            p[0].handle_left_type = p[0].handle_right_type = p[1].handle_left_type = p[1].handle_right_type = "VECTOR"
            o.hide_render = k <= 0
        off = 1 - seg(u, .80, .93)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3. * off
        f = seg(u, .26, .74)
        P = [(A * x[i], 16 + A * y[i], .3 + z[i] * 2 * A * .80 * min(1, f * 1.15)) for i in range(n)]
        M.set(P, s * np.clip((f * 1.2 - z) / .1, 0, 1) * max(1e-3, off), .8)
        cam((lerp(6.5, -4.5, ease(u)), lerp(-5.5, -6.5, u), lerp(8.4, 7.0, u)), (0, 15, lerp(3.6, 4.0, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def glen(x, y):
    """A dark winding valley."""
    c = 2.0 * math.sin(y * .20)
    return min(5.0, .16 * max(0, abs(x - c) - 1.9) ** 1.5) + .35 * K.fbm(x * .3, y * .3, 6., 4) - .055 * y


def front(M, S_, t, y1, d=1., y0=-6.):
    """Mist lies in the glen up to the front y1."""
    s, e, r = S_
    P, R_ = [], []
    for i in range(len(s)):
        y = y0 + (s[i] * 1.0) * (y1 - y0)
        k = min(1, (y1 - y) / 4.)
        x = 2.0 * math.sin(y * .20) + e[i] * (1.0 + 1.3 * k) + .15 * math.sin(t + i)
        P.append((x, y + .2 * math.sin(t * .8 + i), glen(x, y) + .10 + .14 * k))
        R_.append(r[i] * (.45 + .75 * k) * d)
    M.set(P, R_, .40)


def s_walk(S, T):
    """And it walked down to the valley... No people, only the night: between the trunks the pale cloud comes along the ground towards us, without a sound; before it the grass bows."""
    W_ = L.Country("night", None, h=lambda x, y: glen(x, -y) + 0, grass=1500, trees=36, clear=((-2.2, 2.2), (-9, 16)), moon=(7, 16), k=1.4, bush=26)
    n = 260
    M = L.Mist(n, (.76, .94, .84), .055, .08, 4, 3.5)
    q = np.random.default_rng(4)
    s, e, r = q.uniform(0, 1, n), q.uniform(-1, 1, n), q.uniform(.7, 1.4, n)

    def anim(t, lt, u):
        yf = lerp(9.5, -1.2, ease(u))
        W_.grass.set(t, lambda x, y: (0 * x, -.85 * np.clip((y - yf + 1.3) / 1.3, 0, 1)))
        P, R_ = [], []
        for i in range(n):
            y = yf + 13 * s[i] ** 1.3
            k = min(1, (y - yf) / 3.5)
            x = -2.0 * math.sin(y * .20) + e[i] * (1.2 + 1.7 * k) + .15 * math.sin(t + i)
            P.append((x, y, glen(x, -y) + .10 + .16 * k))
            R_.append(r[i] * (.40 + .75 * k))
        M.set(P, R_, .40)
        cam((lerp(-1.0, .6, u), lerp(-4.2, -4.6, u), lerp(1.2, 1.75, u)), (0, 4, lerp(.75, .55, u)), 30, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_speed(S, T):
    """With the speed of a car, more than twenty kilometres. We fly along with the front over the winding valley, round every bend, tree crowns shoot past below."""
    W_ = L.Country("night", None, h=glen, size=(60, 100), n=260, y0=-10, grass=0, trees=170, clear=((0, 0), (0, 0)), moon=None, k=1.7, bush=60)
    n = 330
    M = L.Mist(n, (.76, .94, .84), .060, .10, 4, 3.5)
    q = np.random.default_rng(4)
    S_ = q.uniform(0, 1, n) ** .8, q.uniform(-1, 1, n), q.uniform(.8, 1.5, n)
    for E in W_.trees:                                                                 # keep the river bed free of trunks
        x, y, z = E.location
        c = 2.0 * math.sin(y * .20)
        if abs(x - c) < 2.4:
            E.location.x = c + math.copysign(2.6 + (abs(x) % 1.5), x - c)
            E.location.z = glen(E.location.x, y) - .08

    def anim(t, lt, u):
        yf = lerp(2, 26, u)
        front(M, S_, t, yf, 1.05, yf - 17)
        cy = yf - lerp(9.5, 8.0, u)
        c = 2.0 * math.sin(cy * .20)
        gx = 2.0 * math.sin((yf + 1) * .20)
        d = 2.0 * .20 * math.cos(yf * .20)
        cam((c * .8, cy, glen(c, cy) + lerp(4.4, 3.8, u)), (gx, yf + 1.5, glen(gx, yf) + .2), 27, roll=-.16 * d)
        return {}
    return anim


def s_dip(S, T):
    """And why did the water become red? Morning again. Burghi dips one claw into the lake, holds it up: from the white ball run red drops."""
    W_ = L.Country("dawn", c=(.4, 9.6), r=(10, 9), seed=2., grass=700, clear=((-2, 2), (-9, 1.2)), k=1.05)
    b = L.burghi()
    h0 = W_.h(-.1, .05)
    D = [K.prim("ico_sphere", "drr", K.pbr("drr", (.40, .035, .004), .08, coat=1.), None, radius=.020, subdivisions=3) for _ in range(7)]
    HN = [o for o in bpy.data.objects if o.name.startswith("b_hand") or "claw" in o.name.lower()]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .10, .34))
        bu(T, t, lt, b, -.1, .05, .22, z=h0, look=(.55, lerp(-.5, .3, k)), wide=.5, brow=.5, tilt=.08, arms=(1.0, lerp(.7, 2.05, k)), blink=lt - 1.7)
        L.visor(0)
        for i, o in enumerate(D):
            q = (lt * .9 + i / 7) % 1
            o.location = (.44, -.22, h0 + 1.02 - 1.0 * q * q - .04)
            s = max(1e-3, k * min(1, q * 6))
            o.scale = (s, s, s * (1 + .6 * q))
        cam((lerp(-1.0, .6, u), lerp(-3.0, -2.6, u), h0 + lerp(1.0, 1.3, u)), (.08, 0, h0 + 1.05), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_iron(S, T):
    """At the bottom there was dissolved iron; it came out into the air and rusted. Ziad draws bottom water into a tall glass: clear as air. Then he shakes the glass open: threads of rust grow through it from the top, and the glass is as red as the lake."""
    W_ = L.Country("day", c=(1, 11), r=(11, 9), seed=2., grass=800, clear=((-2.4, 2.4), (-9, 2.2)))
    h0 = W_.h(-.55, .2)
    z = L.ziad((-.62, .25, h0), .45)
    G_ = K.empty("gls", (.18, -.55, h0 + 1.0))
    G_.scale = (1.25,) * 3
    V.lathe("gg", [(0, 0), (.10, 0), (.115, .012), (.125, .20), (.135, .42)], L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.14), G_, n=60).visible_shadow = False
    a_, b_ = (.42, .82, .62), (.42, .045, .005)
    n = 12
    WT = []
    for i in range(n):
        m = K.pbr("gw%d" % i, a_, .06, coat=.2, alpha=.50, emit=a_, es=.10)
        WT.append((m, K.prim("cylinder", "gw", m, G_, loc=(0, 0, .025 + .029 * i), radius=.112 + .0011 * i, depth=.0285, vertices=50)))
        WT[-1][1].visible_shadow = False
    q = np.random.default_rng(3)
    N_ = 260
    D = W.Dots(N_, (.60, .10, .012), .25, "rst", G_)
    a, r, p, v = q.uniform(0, 6.3, N_), np.sqrt(q.uniform(0, 1, N_)), q.uniform(0, 1, N_), q.uniform(.6, 1.2, N_)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = seg(u, .36, .86)
        for i, (m, o) in enumerate(WT):
            e = ease(seg(k * 1.5 - .5 * (1 - i / (n - 1)), 0, 1))
            c = [lerp(x, y, e) for x, y in zip(a_, b_)]
            s = m.node_tree.nodes["Principled BSDF"].inputs
            s["Base Color"].default_value = s["Emission Color"].default_value = (*c, 1)
            s["Alpha"].default_value = lerp(.35, .80, e)
        f = np.clip((k * 1.35 - p * .5) * v, 0, 1)
        zz = .35 - .33 * f
        D.set(np.stack([.10 * r * np.cos(a + 3 * f), .10 * r * np.sin(a + 3 * f), zz], 1), np.where(k > p * .4, .0045 + .004 * f, 1e-5))
        sw = .05 * math.sin(lt * 9) * seg(u, .26, .34) * (1 - seg(u, .55, .65))
        G_.rotation_euler = (0, sw, 0)
        zi(T, t, z, (.46, -.62, 1.02, -.2, .8), (-.28, -.36, 1.02, -.7, .4), ease(seg(lt, 0, .3)), brows=.4, yaw=.25, pitch=.10, blink=lt - 1.7)
        e = ease(seg(u, .20, .55))
        cam((lerp(-.9, .75, u), lerp(-3.1, -2.35, e), h0 + lerp(1.25, 1.35, u)), (lerp(-.16, .05, e), 0, h0 + lerp(1.22, 1.24, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_rust(S, T):
    """A whole lake has rusted! The worst of his nightmares: he looks down at himself; a brown spot on the arm, one on the belly, on the helmet, he rusts from the wheel to the ears, stands stiff... blinks: only a dream; he is clean and jumps back from the water."""
    W_ = L.Country("dusk", c=(.2, 10), r=(10, 9), seed=2., grass=700, clear=((-2, 2), (-9, 1.2)), k=1.9)
    b = L.burghi()
    h0 = W_.h(0, 0)
    ru = K.pbr("rus", (.34, .10, .020), .95, bump=1.4, bscale=26, col2=(.15, .045, .015), cscale=7)
    PT = []

    def walk(o):
        for c in o.children:
            if c.type == "MESH" and not c.name.startswith(("vi", "ey")) and "eye" not in c.name.lower() and "pup" not in c.name.lower():
                PT.append(c)
            walk(c)
    walk(b)
    keep = [(o, [s.material for s in o.material_slots]) for o in PT]
    bpy.context.view_layer.update()
    ZZ = [o.matrix_world.translation.z - b.location.z + .15 * math.sin(i * 7.) for i, o in enumerate(PT)]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        g = seg(u, .16, .60)
        back = u > .78
        for (o, ms), z in zip(keep, ZZ):
            on = not back and g > 0 and z < g * 2.1 - .1
            for s, m in zip(o.material_slots, ms):
                w = ru if on else m
                if s.material != w:
                    s.material = w
        st = 1 - g * (not back)
        j = seg(u, .78, .90)
        bu(T, t, lt, b, 0, .10 - .35 * ease(j), .10 + .10 * math.sin(lt * 7) * st, z=h0 + .30 * math.sin(PI * j), look=(.4 * st * math.sin(lt * 5), -.5 * st + .1), wide=1., brow=.95, shake=.7 * st, arms=(lerp(1.3, 2.2, g), lerp(1.9, 1.2, g)) if not back else (2.5, 2.5), blink=lt - (T.we(9) - T.w(9)) * .8 if back else 9)
        L.visor(0)
        cam((lerp(.9, -.55, u), lerp(-3.1, -2.7, u), h0 + lerp(1.3, 1.1, u)), (0, 0, h0 + 1.02), 30, roll=lerp(-.05, .06, u))
        return {}
    return anim
