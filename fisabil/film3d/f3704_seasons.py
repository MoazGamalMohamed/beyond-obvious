"""FILM 37, scene 4: the machine of seasons.

Lines: 0 Z they took young ones, fifteen years old, and put them under new trees | 1 B they kidnapped my stars?! who allowed it?! | 2 Z then they made the trees come into leaf twice in one year! | 3 B two springs in one year? and I turn the handle! | 4 Z first spring... then second spring... do you see what will happen? | 5 B they came out! a year before the date! | 6 Z yes! they did not count the years... they counted the springs! | 7 B and where do they keep the number? | 8 Z nobody knows to this day! | 9 B and I forget where I put my head!"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import band as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from band import Zeez, home, key, lawn
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (6, 6, "Scientific American"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_house)), dict(t0=w(1) - .3, f=live(s_kidnap)), dict(t0=w(2) - .3, f=live(s_machine)), dict(t0=w(3) - .3, f=live(s_handle)),
            dict(t0=w(4) - .3, f=live(s_springs)), dict(t0=w(5) - .3, f=live(s_out)), dict(t0=w(6) - .3, f=live(s_counted)), dict(t0=w(7) - .3, f=live(s_where)),
            dict(t0=w(8) - .3, f=live(s_nobody)), dict(t0=w(9) - .3, f=live(s_head))]


def glasshouse(k=1., deep=True, seed=1):
    """A warm glass house: iron ribs, cream bars, pots of ferns along the sides, a tiled floor."""
    P.air("gol37", .75 * k)
    fl = mat("n_til", (.34, .20, .090), .55, bump=.15, bscale=6, coat=.35)
    for i in range(13):
        for j in range(11):
            if (i + j) % 2 == 0:
                box(fl, None, (-3.6 + .6 * i, -.6 + .6 * j, -.02), (.585, .585, .04), bevel=.006)
            else:
                box(mat("n_ti2", (.62, .50, .28), .5, bump=.15, bscale=6, coat=.4), None, (-3.6 + .6 * i, -.6 + .6 * j, -.02), (.585, .585, .04), bevel=.006)
    c = mat("n_gfr", (.040, .16, .10), .4, coat=.6)
    for j in range(5):
        y = 1.0 + 1.25 * j
        K.tube("rib", [(-3.3, y, 0), (-3.3, y, 1.9), (-2.5, y, 3.0), (0, y, 3.75), (2.5, y, 3.0), (3.3, y, 1.9), (3.3, y, 0)], .045, c, None)
    for x, z in ((-3.3, 1.0), (-3.3, 1.9), (3.3, 1.0), (3.3, 1.9), (-2.5, 3.0), (2.5, 3.0), (0, 3.75), (-1.3, 3.45), (1.3, 3.45)):
        box(c, None, (x, 3.5, z), (.045, 5.2, .045), bevel=.004)
    for i in range(9):
        x = -3.3 + .825 * i
        box(c, None, (x, 6.0, 1.7), (.035, .04, 3.4 - .10 * abs(i - 4)), bevel=.004)
    for z in (.9, 1.8, 2.7):
        box(c, None, (0, 6.0, z), (6.6, .04, .04), bevel=.004)
    r = random.Random(seed)
    B_ = []
    for s in (-1, 1):
        for j in range(5):
            y = 1.9 + .85 * j
            V.lathe("pot", [(0, 0), (.13, 0), (.19, .30), (.21, .30), (.21, .36), (.17, .36), (.16, .30), (0, .30)], mat("n_pot", (.52, .20, .065), .7, bump=.2, bscale=12), None, n=40).location = (s * 2.75, y, 0)
            B_.append((s * 2.75, y, .75 + .15 * r.random(), .34))
    R.leaves(B_, 900, .26, seed, (.055, .19, .045), (.20, .36, .070), 0., .1)
    K.light("AREA", (-2.4, -1.7, 2.7), 80 * k, (1, .84, .56), 1., (0, 2.4, .9)).visible_glossy = False
    K.light("AREA", (2.7, 1.0, 1.9), 40 * k, (.50, 1, .74), 1., (0, 2.4, .9)).visible_glossy = False


class Seasons:
    """The machine: a drum of four painted seasons that turns round a small tree in a tub, a big brass crank. set(turn, green)."""

    def __init__(self, loc=(0, 3.4, 0), s=1.):
        E = self.E = K.empty("mch", loc)
        E.scale = (s,) * 3
        wd, g = O.WOOD(1), R.GOLD()
        box(wd, E, (0, .55, .16), (2.5, 2.6, .32), bevel=.03)
        for x in (-1.1, 0, 1.1):
            ball(g, E, (x, -.76, .16), (.045,) * 3)
        self.D = K.empty("drm", (0, .85, 1.25), E)
        cs = ((.10, .30, .045), (.86, .56, .09), (.40, .15, .035), (.60, .66, .52))            # spring, summer, autumn, winter
        n = 60
        for q, c in enumerate(cs):
            a = np.linspace(q * PI / 2, (q + 1) * PI / 2, 26)
            m = mat("n_ssn%d" % q, c, .75, bump=.2, bscale=16, col2=tuple(1.35 * v for v in c), cscale=2)
            v = [(1.05 * math.sin(b), 1.05 * math.cos(b), zz) for zz in (-.85, .95) for b in a]
            K.mesh("drm", v, [(i, i + 1, i + 27, i + 26) for i in range(25)], m, self.D)
            for j in range(5):                                             # little paper pictures on each quarter
                b = (q + .15 + .17 * j) * PI / 2
                p = (1.06 * math.sin(b), 1.06 * math.cos(b), -.35 + .25 * (j % 3) + .30 * (j % 2))
                if q == 0:
                    ball(R.CREAM(), self.D, p, (.06, .06, .06))
                elif q == 1:
                    ball(R.SAFF(), self.D, p, (.10, .10, .10))
                elif q == 2:
                    ball(R.TERRA(), self.D, p, (.05, .05, .08))
                else:
                    ball(mat("n_sno", (.90, .90, .78), .8), self.D, p, (.045,) * 3)
        for z in (-.88, .98):
            ring(g, self.D, (0, 0, z), 1.06, .035)
        V.lathe("tub", [(0, 0), (.26, 0), (.33, .36), (.36, .36), (.36, .42), (.30, .42), (0, .38)], mat("n_tub", (.40, .20, .065), .6, bump=.3, bscale=9), E, n=50).location = (0, -.42, .32)
        T_ = [(0, -.42, .68), (.03, -.42, 1.05), (-.02, -.42, 1.35)]
        K.tube("trk", T_, .050, R.bark(), E, [1.4, 1, .8])
        tips = []
        for i in range(8):
            a = 2 * PI * i / 8
            e = (.42 * math.cos(a), -.42 + .24 * math.sin(a), 1.62 + .22 * (i % 3))
            K.tube("trk", [(0, -.42, 1.15 + .04 * (i % 3)), (.22 * math.cos(a), -.42 + .14 * math.sin(a), 1.42 + .1 * (i % 3)), e], .022, R.bark(), E, [1.2, .8, .3])
            tips.append((*e, .17))
        self.L = R.leaves(tips + [(0, -.42, 1.95, .20)], 520, .14, 5, (.095, .27, .035), (.34, .50, .06), 0., .1)
        self.L.parent = E
        self.v = np.array([p.co for p in self.L.data.vertices]).reshape(-1, 6, 3)
        self.ph = np.random.default_rng(2).random(len(self.v))
        self.C = K.empty("crk", (1.32, -.35, .95), E)
        cyl(g, self.C, (0, 0, 0), .07, .20, (0, PI / 2, 0), bevel=.01)
        K.tube("crk", [(.10, 0, 0), (.10, 0, .36)], .032, g, self.C)
        cyl(wd, self.C, (.21, 0, .36), .045, .22, (0, PI / 2, 0), bevel=.012)
        K.tube("crk", [(0, 0, 0), (0, .35, 0)], .001, g, self.C)
        box(wd, E, (1.24, -.35, .60), (.10, .20, .65), bevel=.012)

    def set(self, turn, green, fall=0.):
        """turn: in quarters (0 = spring behind the tree). green 0..1; fall 0..1 the leaves drop."""
        self.D.rotation_euler.z = (turn + .5) * PI / 2 - PI
        self.C.rotation_euler.x = turn * PI * 1.5
        g = np.clip((green * 1.5 - self.ph * .5), 0, 1)[:, None, None]
        v = self.v[:, :1] + (self.v - self.v[:, :1]) * (g + .001)
        if fall:
            d = np.clip(fall * 1.6 - self.ph * .6, 0, 1)
            v = v.copy()
            v[..., 2] -= (np.clip(self.v[:, :1, 2] - .42, 0, 9) * d[:, None] ** 1.4)
            v[..., 0] += .22 * np.sin(6 * d + 9 * self.ph)[:, None] * d[:, None]
        A.put(self.L, v.reshape(-1, 3))

    def grip(self, turn):
        """World position of the handle."""
        a = turn * PI * 1.5
        s = self.E.scale[0]
        l = self.E.location
        return Vector((l.x + s * 1.53, l.y + s * (-.35 - .36 * math.sin(a)), l.z + s * (.95 + .36 * math.cos(a))))


def s_house(S, T):
    """They took young ones and put them under new trees: a row of glass boxes with earth; in each a sleeping young one; Ziad carries the last one like a cake."""
    glasshouse()
    tb = O.WOOD(1)
    box(tb, None, (.35, 3.0, .70), (3.4, .8, .07), bevel=.012)
    for x in (-1.2, 1.9):
        for y in (2.7, 3.3):
            box(tb, None, (x, y, .34), (.08, .08, .68), bevel=.01)
    gl = K.pbr("n_gls", (.70, .92, .74), .03, coat=1., alpha=.12)
    N = []

    def case(x, y, z):
        E = K.empty("cse", (x, y, z))
        box(mat("n_soi1", (.135, .066, .030), .95, bump=1., bscale=22), E, (0, 0, .09), (.56, .42, .16), bevel=.02)
        box(gl, E, (0, 0, .24), (.60, .46, .48), bevel=.01)
        for a in (-1, 1):
            for b_ in (-1, 1):
                box(R.GOLD(), E, (a * .30, b_ * .23, .24), (.018, .018, .48), bevel=.003)
        K.tube("sap", [(.10, .05, .15), (.12, .05, .40), (.09, .05, .62)], .016, R.bark(), E)
        return E
    for i in range(4):
        x = -.95 + .82 * i
        case(x, 3.0, .74)
        N.append((Zeez("nymph", .34, detail=0), x - .05))
    R.leaves([(-.86 + .82 * i, 3.05, 1.42, .13) for i in range(4)], 260, .11, 4, (.075, .22, .035), (.28, .44, .06), 0., .1)
    C_ = case(0, 0, 0)
    q5 = Zeez("nymph", .34, detail=0)
    z = R.ziad((-1.6, 2.2, 0), .4)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        x = lerp(-2.5, -1.50, k)
        z.location = (x, 2.15, 0)
        z.rotation_euler.z = lerp(1.2, .45, k)
        a = z.rotation_euler.z
        c = Vector((x + .46 * math.sin(a), 2.15 - .46 * math.cos(a), 1.02 + .012 * abs(math.sin(7 * t)) * (k < 1)))
        C_.location = c
        C_.rotation_euler.z = a
        q5.pose(t, (c.x - .03, c.y, c.z + .17), a, wide=.05, blink=.08)
        for i, (q, x_) in enumerate(N):
            q.pose(t + i, (x_, 2.96, .91), .2 * math.sin(i), wide=.9, look=(-.7, .2), blink=(lt + i * .8) % 3)
        zi(T, t, z, (.29, -.42, 1.02, .5, .2), (-.29, -.42, 1.02, .5, .2), 1, yaw=.18, brows=.5, blink=lt - 1.4)
        dolly(u, (.75, -1.2, 1.55), (.10, -1.1, 1.45), (-.2, 2.7, 1.05), (-.15, 2.7, 1.08), 22, (.04, -.03))
        return {}
    return anim


def s_kidnap(S, T):
    """They kidnapped my stars? Burghi presses his face to a glass box, breath on the pane; inside, the young one shrugs."""
    glasshouse(.95)
    b = R.burghi()
    R.bench((0, 1.65, 0), 1.9, .70, .53)
    box(mat("n_soi1", (.135, .066, .030), .95, bump=1., bscale=22), None, (0, 1.62, .60), (.74, .50, .14), bevel=.02)
    gl = K.pbr("n_gls", (.70, .92, .74), .03, coat=1., alpha=.12)
    box(gl, None, (0, 1.62, .82), (.80, .56, .58), bevel=.01)
    for a in (-1, 1):
        for c in (-1, 1):
            box(R.GOLD(), None, (a * .40, 1.62 + c * .28, .82), (.022, .022, .58), bevel=.003)
    q = Zeez("nymph", .46)

    def anim(t, lt, u):
        j = abs(math.sin(5 * t))
        k = seg(u, .55, .75)
        q.pose(t, (-.06, 1.62, .67), .15, stand=.8, wide=1.2, look=(.3, .7), nod=-.15, arms=((.06, 0, .24 * k), (-.06, 0, .24 * k)), blink=lt - 1.5)
        bu(T, t, lt, b, .18 * math.sin(2 * t), 2.30, .1 * math.sin(2 * t), z=.10 + .04 * j, look=(0, -.8), wide=1.4, brow=-1., nod=.12, tilt=.06 * math.sin(4 * t), arms=(1.8, 1.8), shake=.5, blink=9)
        dolly(u, (.65, -.65, 1.20), (-.10, -.50, 1.12), (0, 2.1, .98), (0, 2.1, .98), 23, (.05, -.05))
        return {}
    return anim


def s_machine(S, T):
    """Two times leaves in one year: the machine in the middle of the glass house: a drum of painted seasons round a small tree; Ziad claps his hand on it, the drum gives one jerk."""
    glasshouse()
    M_ = Seasons((.45, 3.5, 0), 1.0)
    z = R.ziad((-1.30, 2.45, 0), .40)

    def anim(t, lt, u):
        k = seg(u, .55, .75)
        M_.set(.06 * math.sin(20 * k) * (0 < k < 1), 0)
        zi(T, t, z, (.62, -.10 + .10 * seg(u, .5, .55), 1.30, .2, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.40, brows=.8, blink=lt - 1.3)
        dolly(u, (-.8, -1.7, 1.35), (.35, -1.55, 1.60), (0, 3.0, 1.35), (.15, 3.0, 1.32), 21, (-.05, .04))
        return {}
    return anim


def s_handle(S, T):
    """Two springs in one year? and I turn the handle! he hangs on the crank with both claws, his wheel leaves the floor; the seasons begin to turn."""
    glasshouse()
    M_ = Seasons((-.75, 3.3, 0), 1.0)
    b = R.burghi()

    def anim(t, lt, u):
        k = seg(u, .28, 1) ** 1.3 * 2.2
        M_.set(k, max(0, 1 - abs(k - .1) * 1.6) * seg(u, .3, .45))
        p = M_.grip(k)
        bu(T, t, lt, b, p.x + .42, p.y + .12, .55, z=max(0, p.z - 1.02) * .8, look=(-.6, .1), wide=1.3, brow=.9, tilt=.18 * math.sin(k * PI * 1.5), arms=(.9, 1.9 + .3 * math.sin(k * PI * 1.5)), shake=.3, blink=lt - 1.0)
        dolly(u, (1.0, -1.35, 1.25), (.35, -1.45, 1.55), (.20, 3.0, 1.10), (.05, 3.0, 1.18), 22, (.05, -.05))
        return {}
    return anim


def s_springs(S, T):
    """First spring... then second spring: the drum turns behind the little tree: green, leaves burst; sand and rust, they fall; pale winter; green, they burst again. Under the floor of the tub two eyes count."""
    glasshouse(.95)
    M_ = Seasons((0, 2.9, 0), 1.0)
    q = Zeez("nymph", .40)
    N = [U.number(x, .46, glow("n_num", (1, .52, .08), 1.25), None, (0, 0, -9)) for x in ("1", "2")]

    def anim(t, lt, u):
        a = [T.w(4) + .15, T.we(4) - .5]
        f = seg(t, a[0] - .2, T.we(4) + .3)
        turn = 4 * ease(seg(f, .22, .72))
        g1, fl, g2 = ease(seg(f, .0, .18)), seg(f, .26, .52), ease(seg(f, .66, .85))
        if f < .60:
            M_.set(turn, g1, fl)
        else:
            M_.set(turn, g2, 0)
        for i, o in enumerate(N):
            v = seg(f, .06 + .62 * i, .16 + .62 * i)
            o.location = (-1.25 + 2.5 * i, 2.35, 1.95 + .04 * math.sin(3 * t + i)) if v > 0 else (0, 0, -9)
            o.scale = (.2 + .8 * ease(v),) * 3
        q.pose(t, (-.70, 1.92, .02), .25, stand=.9, wide=.9 + .5 * g2 * (f > .6), look=(.4, .8), nod=-.25, arms=((.05, 0, .30 * g2 * (f > .6)), (-.05, 0, .30 * g2 * (f > .6))), blink=lt - 2.)
        dolly(u, (.9, -1.25, 1.55), (-.45, -1.15, 1.45), (0, 2.8, 1.35), (0, 2.8, 1.35), 22, (.05, -.05))
        return {}
    return anim


def s_out(S, T):
    """They came out! a year before the date: earth in the tub bursts, young ones climb over the rim, over Burghi, over the machine; an egg timer bell; he holds up a calendar with one leaf too many."""
    glasshouse()
    M_ = Seasons((.55, 3.5, 0), 1.0)
    b = R.burghi()
    N = [Zeez("nymph", .30 + .04 * (i % 3), detail=0) for i in range(8)]
    r = np.random.default_rng(3).random((90, 4))
    D = W.Dots(90, (.16, .08, .035), .02, "erd")

    def anim(t, lt, u):
        M_.set(4, 1)
        q = max(0, t - T.w(5))
        a = 2 * PI * r[:, 0]
        v = 1.4 + 1.2 * r[:, 1]
        D.set(np.column_stack([.55 + .8 * v * np.cos(a) * .5 * q, 3.3 + .5 * v * np.sin(a) * .5 * q, np.maximum(.03, .80 + 2.4 * v * .6 * q - 3.6 * q * q)]), .020 * (q > 0))
        for i, z_ in enumerate(N):
            k = ease(seg(u, .03 + .05 * i, .45 + .05 * i))
            a = -2.5 + .62 * i
            R0 = lerp(.25, 1.15 + .25 * (i % 2), k)
            x, y = .55 + R0 * math.cos(a) * 1.35, 3.30 + R0 * math.sin(a) * 1.1
            zz = lerp(.74, .02, seg(k, .35, .75)) + .45 * math.sin(PI * seg(k, .1, .6))
            if i == 5:
                x, y, zz = lerp(.6, -.98, k), lerp(3.2, 2.02, k), lerp(.74, 1.43, k) + .4 * math.sin(PI * k)
            z_.pose(t + i, (x, y, zz), a + PI / 2, stand=.0, wide=1.3, walk=lt * 1.3 + i, red=None, look=(0, .3))
        bu(T, t, lt, b, -.98, 2.15, .25, z=.02 + .05 * abs(math.sin(6 * t)), look=(.6 * math.sin(4 * t), .1), wide=1.4, brow=1., tilt=.08 * math.sin(6 * t), arms=(1.9, 1.9), blink=9)
        dolly(u, (.20, -1.45, 1.15), (-.25, -1.30, 1.45), (.05, 2.9, .95), (0, 2.9, 1.0), 21, (-.06, .05))
        return {}
    return anim


def s_counted(S, T):
    """They counted the springs: an abacus: on its wire not years but green leaves; Ziad pushes the last two together: click."""
    glasshouse(1.)
    z = R.ziad((-1.05, 2.45, 0), .32)
    wd = O.WOOD(1)
    for x in (-.45, 1.75):
        box(wd, None, (x, 2.55, 1.05), (.08, .10, 1.35), bevel=.012)
    box(wd, None, (.65, 2.55, .36), (2.5, .36, .08), bevel=.012)
    R.bench((.65, 2.55, 0), 2.6, .5, .33)
    LF = []
    for j in range(3):
        zz = 1.55 - .42 * j
        K.tube("wir", [(-.45, 2.55, zz), (1.75, 2.55, zz)], .010, R.GOLD(), None)
        for i in range(6 if j < 2 else 5):
            LF.append((j, i, GR.leaf(None, .155, (0, 0, -9), (.10, .28, .035))))
    box(wd, None, (.65, 2.55, 1.72), (2.28, .10, .08), bevel=.012)

    def anim(t, lt, u):
        n = 0
        for j, i, L_ in LF:
            last = j == 2 and i >= 3
            k = ease(seg(u, .32 + .16 * (i - 3), .44 + .16 * (i - 3))) if last else 1
            L_.location = (lerp(1.55 - .20 * (4 - i), -.28 + .235 * i, k), 2.50, 1.55 - .42 * j)
            L_.rotation_euler = (0, .12 * math.sin(3 * t + n) + .5 * (k * (1 - k)) * 4, .15 * math.sin(2 * t + n))
            n += 1
        zi(T, t, z, (.70, -.05, .98 + .10 * math.sin(2 * t), .2, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .1, .28)), yaw=.36, brows=.8, blink=lt - 1.9)
        dolly(u, (.95, -.75, 1.30), (.35, -.65, 1.35), (.15, 2.6, 1.12), (.20, 2.6, 1.15), 23, (.05, -.04))
        return {}
    return anim


def s_where(S, T):
    """Where do they keep the number? he turns a young one upside down gently, looks behind its wing pads, into its foot, with a torch."""
    glasshouse(.95)
    b = R.burghi()
    q = Zeez("nymph", .62)
    R.bench((0, 1.6, 0), 1.7, .7, .59)
    lp = K.light("SPOT", (0, 0, 0), 70, (1, .86, .56), .03, (0, 1.6, .8), angle=30, blend=.4)

    def anim(t, lt, u):
        a = 2 * PI * ease(seg(u, .10, .62))
        q.pose(t, (.0, 1.55, .62), a, wide=1.0, look=(.5 * math.sin(2 * t), .6), tilt=.2 * math.sin(3 * t), blink=(lt - .5) % 1.7)
        x = .20 * math.sin(2.2 * t)
        lp.location = (x + .30, 1.95, 1.30)
        lp.rotation_euler = (Vector((0, 1.55, .75)) - lp.location).to_track_quat("-Z", "Y").to_euler()
        bu(T, t, lt, b, x, 2.30, .0, z=.10, look=(-.3 * math.sin(2.2 * t), -.9), wide=1.1, brow=.7 * math.sin(2 * t), nod=.30, tilt=.16 * math.sin(2.2 * t), arms=(1.55, 1.2), blink=lt - 1.1)
        dolly(u, (-.65, -.45, 1.30), (.10, -.35, 1.25), (0, 2.0, .98), (0, 2.0, .98), 23, (-.05, .05))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody knows: Ziad opens his empty hands; the lamps of the glass house go out behind him, only the young one's eyes and a big question mark of small lights stay."""
    glasshouse(.8)
    z = R.ziad((-.55, 2.4, 0), .1)
    q = Zeez("nymph", .60)
    box(O.WOOD(1), None, (.62, 2.45, .40), (.62, .52, .80), bevel=.02)
    P_ = []
    for g in np.linspace(0, 1, 26):                                               # an Arabic question mark: open to the right, so the hook is mirrored
        a = lerp(PI, -PI * .5, g)
        P_.append((-.34 * math.cos(a) * 1. if g < 1 else 0, .34 * math.sin(a)))
    P_ += [(0, -.34 - .055 * i) for i in range(1, 5)] + [(0, -.78)]
    m = glow("n_qm", (1, .62, .16), .02)
    for x, y in P_:
        ball(m, None, (.62 + x, 3.1, 2.05 + y), (.036,) * 3 if y > -.7 else (.055,) * 3)

    def anim(t, lt, u):
        OK.ES(m, .02 + 5 * ease(seg(u, .25, .5)))
        q.pose(t, (.62, 2.35, .80), -.15, stand=.8, wide=1.2, look=(-.3, .8), tilt=.25 * math.sin(2 * t), arms=((.10, 0, .10), (-.10, 0, .10)), blink=lt - 1.3)
        zi(T, t, z, (.44, -.36, 1.12, .3, .2), (-.44, -.36, 1.12, .3, .2), ease(seg(u, .05, .25)), yaw=.18, tilt=.10, brows=.7, blink=lt - .9)
        dolly(u, (.35, -.95, 1.35), (-.10, -.80, 1.42), (.10, 2.6, 1.35), (.10, 2.6, 1.38), 23, (.04, -.04))
        return {}
    return anim


def s_head(S, T):
    """I forget where I put my head! he has taken it off and looks for it with outstretched claws; Zuzu sits in it like in a boat... no: on the bench the head itself talks to the body."""
    glasshouse(1.)
    b = R.burghi()
    box(O.WOOD(1), None, (-.62, 2.0, .36), (1.0, .7, .72), bevel=.02)
    H_ = bpy.data.objects["b_head"]
    q = Zeez("nymph", .42)

    def anim(t, lt, u):
        bu(T, t, lt, b, .62 + .10 * math.sin(3 * t), 2.25, .45 * math.sin(2.2 * t), z=.02, look=(.5, .0), wide=1.35, brow=.9, arms=(1.5 + .5 * math.sin(4 * t), 1.5 - .5 * math.sin(4 * t)), blink=lt - 1.)
        bpy.context.view_layer.update()
        w = b.matrix_world @ bpy.data.objects["b_body"].matrix_basis
        o = Vector((-.62, 1.95, .735 + .01 * abs(math.sin(7 * t))))
        import mathutils
        mw = mathutils.Matrix.Translation(o) @ mathutils.Euler((0, .08 * math.sin(4 * t), .35)).to_matrix().to_4x4()
        H_.matrix_local = (b.matrix_basis @ bpy.data.objects["b_body"].matrix_local).inverted() @ mw
        q.pose(t, (-1.02, 1.80, .73), .6, stand=.8, wide=1.2, look=(.7, .2), arms=((.10, 0, .26), (-.02, 0, .05)), blink=lt - 1.6)
        dolly(u, (.55, -.85, 1.15), (-.20, -.75, 1.20), (0, 2.1, .90), (-.05, 2.1, .92), 23, (.05, -.05))
        return {}
    return anim
