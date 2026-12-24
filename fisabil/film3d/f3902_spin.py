"""FILM 39, scene 2: the spinning boat.

Lines: 0 Z this really happened! in Louisiana, in 1980! | 1 B and I am the one who did it! I shall go to prison! | 2 Z row first! and cry after that! | 3 B how deep is this lake? | 4 Z three metres, no more! | 5 B then where does all this water go?! | 6 Z good question! under the lake is something the fishermen do not see. | 7 B a monster?! say it's not a monster! | 8 Z no, a city... of salt!"""
import math
import random

try:
    import aqua as AQ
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
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (4, 4, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_true)), dict(t0=w(1) - .3, f=live(s_prison)), dict(t0=w(2) - .3, f=live(s_row)), dict(t0=w(3) - .3, f=live(s_depth)),
            dict(t0=w(4) - .3, f=live(s_three)), dict(t0=w(5) - .3, f=live(s_where)), dict(t0=w(6) - .3, f=live(s_under)), dict(t0=w(7) - .3, f=live(s_monster)),
            dict(t0=w(8) - .3, f=live(s_city))]


def ride(lk, c, z, b, T, t, lt, a, rad, k, at, zl=None, zr=None, zk=None, **bk):
    """The boat on the slope of the whirl at the angle a: it leans inwards."""
    x, y = at[0] + rad * math.cos(a), at[1] + rad * math.sin(a)
    h = lk.h(x, y, t, k)
    e = .35
    dn = (lk.h(at[0] + (rad + e) * math.cos(a), at[1] + (rad + e) * math.sin(a), t, k) - lk.h(at[0] + (rad - e) * math.cos(a), at[1] + (rad - e) * math.sin(a), t, k)) / (2 * e)
    L.pair(c, z, b, T, t, lt, x, y, a + PI / 2, zl, zr, zk, **bk)
    c.rotation_euler = (min(.35, dn * .7) + .04 * math.sin(5 * t), .05 * math.sin(4 * t), a + PI / 2)
    for o in (c, z, b):
        o.location.z += h
    return x, y, h


def bg(look="hol39", at=(0, 6, 0), r=2., **kw):
    Q.shore(look, 1., y=17., **kw)
    L.key(1.1, (at[0], 3.2, .9))
    return whirl(at, r, deep=1.6)


def spume(at, r, n=140, seed=1):
    """Drops that the whirl throws up along its rim."""
    D = W.Dots(n, (.80, .84, .60), .3, "g_sp%d" % seed)
    q = np.random.default_rng(seed).random((n, 5))

    def f(t, k=1.):
        v = (t * (.6 + q[:, 0]) + q[:, 1]) % 1
        a = 2 * PI * q[:, 2] + 1.9 * t
        d = r * (.4 + .9 * q[:, 3])
        D.set(np.column_stack([at[0] + d * np.cos(a), at[1] + d * np.sin(a), at[2] + .05 + 1.5 * v * (1 - v) * (.4 + q[:, 4])]), .012 * k * (.3 + q[:, 4]) * (1 - v))
    return f


def s_true(S, T):
    """Straight into it: the little boat races along the rim of the whirl towards us and past us; Ziad holds his hat, Burghi holds Ziad; the bank flies by behind."""
    at = (0, 6.2, 0)
    lk = bg(at=at, r=2.3)
    c, z, b = L.canoe(1.3, 1, False), Q.ziad(), Q.burghi()
    sp = spume(at, 2.3)

    def anim(t, lt, u):
        lk(t, 1.)
        sp(t)
        a = -2.55 + 1.55 * u
        ride(lk, c, z, b, T, t, lt, a, 2.5, 1., at, (.34, -.36, 1.15, .7, .3), (-.20, -.16, 1.86, 1.5, 0), dict(yaw=-.1 - .7 * (a + 1.6), brows=.9, blink=lt - 1.9), wide=1., look=(-.5, .3), brow=-.8, tilt=.15 * math.sin(3 * t), arms=(1.9, 1.7), rot=a + 1.55, blink=lt - .7)
        dolly(u, (-.9, -.4, 3.3), (1.1, -.5, 2.5), (-1.0, 4.6, .35), (.8, 4.3, .45), 23, (-.14, .14))
        return {}
    return anim


def s_prison(S, T):
    """Burghi looks at us through the bars of a crayfish trap: he already sits in his cell; a tear runs; the plug hangs on its chain at his neck like a medal of shame."""
    at = (0, 7.5, 0)
    lk = bg(at=at, r=2.)
    b = Q.burghi()
    c = L.canoe(1.3, 1, False)
    E = K.empty("trp", (0, 1.86, 1.0))
    for i in range(9):
        cyl(IRON(), E, (-.40 + .10 * i, 0, 0), .011, .74, n=16)
    for zz in (-.37, -.02, .37):
        cyl(IRON(), E, (0, 0, zz), .013, .86, (0, PI / 2, 0), 16)
    pl = Plug(.85, 40)
    tr = [ball(mat("g_tea2", (.75, .88, .62), .05, coat=1.), None, (0, 0, -9), (.017, .014, .024)) for _ in range(2)]

    def anim(t, lt, u):
        lk(t, .9)
        s = .02 * math.sin(3 * t)
        c.location, c.rotation_euler = (0, 2.5, .02 + s), (.06 * math.sin(2 * t), .04 * math.sin(1.7 * t), 0)
        bu(T, t, lt, b, 0, 2.5, .0, z=.09 + s, wide=.95, look=(.12 * math.sin(2 * t), .1), brow=-1., tilt=.10 * math.sin(1.4 * t), nod=.05, arms=(1.5, 1.5), blink=lt - 1.7)
        E.location, E.rotation_euler = (.0, 1.93, 1.02 + s), (0, .03 * math.sin(3 * t), 0)
        pl.E.location, pl.E.rotation_euler = (0, 2.04, .34 + s), (.2, .15 * math.sin(2.2 * t), 0)
        tp = pl.top()
        pl.chain([(-.20, 2.18, .60 + s), tuple(tp), (.20, 2.18, .60 + s)])
        for i, o in enumerate(tr):
            v = (.8 * lt + .5 * i) % 1
            o.location = ((-1 + 2 * i) * (.13 + .03 * v), 2.5 - .30, .92 + s - .26 * v)
        dolly(u, (.45, -.15, .95), (-.12, .15, .82), (0, 2.4, .96), (0, 2.4, .96), 27, (.10, -.08))
        return {}
    return anim


def s_row(S, T):
    """Ziad throws himself into the oars; spray over the bow; close from the side of the boat, low over the water."""
    at = (2.6, 7.8, 0)
    lk = bg(at=at, r=2.4)
    c, z, b = L.canoe(1.3, 1, False), Q.ziad(), Q.burghi()
    o1, o2 = L.oar(), L.oar()
    sp = [U.spray(90, 11 + i) for i in range(2)]

    def anim(t, lt, u):
        lk(t, 1.)
        ph = 5.2 * lt
        k, m = math.sin(ph), math.cos(ph)
        L.pair(c, z, b, T, t, lt, -.05, 3.0, .0, (.34, -.46 + .16 * k, 1.05 + .10 * m, .5, .3), (-.34, -.46 + .16 * k, 1.05 + .10 * m, .5, -.3), dict(yaw=.10, pitch=.10 - .08 * k, lean=.10 + .12 * k, brows=.2, blink=lt - 1.1), wide=.9, look=(-.4, .2), brow=-.9, tilt=.12 * math.sin(3 * t), rot=-.5, arms=(1.0, 1.9), blink=lt - .6)
        for o, sd in ((o1, 1), (o2, -1)):
            hx, hy, hz = c.location.x - .55 * 1. + sd * .34, 3.0 - .46 + .16 * k, .07 + 1.05 + .10 * m
            o.location, o.rotation_euler = (hx, hy, hz), (0, sd * 1.05, sd * (-.55 * k) - .25)
        for i, f in enumerate(sp):
            f((ph / (2 * PI) + .5 * i) % 1 * 1.2, (-1.5 + 1.9 * i, 2.35, .0), 1.8, .7, r=.02)
        dolly(u, (-1.5, -.15, .62), (-1.05, -.05, .95), (-.25, 3.0, .98), (-.30, 3.0, 1.10), 22, (.07, -.07))
        return {}
    return anim


def s_depth(S, T):
    """Burghi hangs over the edge and lets the plug down on its chain as a sounding lead, counts the beads with his lips; the reflection on the green water looks back."""
    at = (-3., 8.4, 0)
    lk = bg(at=at, r=2.)
    c, b = L.canoe(1.3, 1, False), Q.burghi()
    pl = Plug(1.1, 50)

    def anim(t, lt, u):
        lk(t, .9)
        s = lk.h(0, 2.6, t, 0)
        c.location, c.rotation_euler = (0, 2.75, .02 + s), (.16, .03 * math.sin(2 * t), .05)
        bu(T, t, lt, b, .05, 2.55, -.10, z=.06 + s, wide=.7, look=(.05, -1.), brow=.2, nod=.30, tilt=.08 * math.sin(1.6 * t), arms=(1.15, 1.30 + .12 * math.sin(5 * t)), blink=lt - 1.6)
        h = Q.hand(b, 1)
        z = lerp(.55, -.35, ease(u))
        pl.E.location = (h[0] - .02, h[1] - .06, z)
        pl.chain([(h[0] - .16, h[1] + .02, h[2] - .22), (h[0] - .02, h[1] - .03, h[2] + .02), tuple(pl.top())])
        dolly(u, (1.35, -.35, .34), (.85, -.35, .52), (.10, 2.5, .52), (.12, 2.45, .60), 25, (-.06, .06))
        return {}
    return anim


def s_three(S, T):
    """The lake cut open: a thin green slice of water; three brass rings on a post count the metres; the boat above almost touches the mud with its shadow; below, brown earth down out of the picture."""
    P.air("gry39", 1.05)
    key(1.1, (0, 3., .4))
    wt = mat("g_cut", (.040, .26, .145), .16, coat=.6, col2=(.025, .17, .10), cscale=.5)
    box(wt, None, (0, 4.4, -.62), (14, 3.4, 1.20), bevel=0)
    K.terrain("ctt", Q.LAKE(), (14, 3.4), 90, lambda x, y: .012 * math.sin(3 * x + y)).location = (0, 4.4, -.012)
    lay = ((.30, .19, .075), (.40, .26, .10), (.22, .13, .055), (.50, .36, .17))
    for i, col in enumerate(lay):
        n = 90
        v = []
        for j in range(n):
            x = -7 + 14 * j / (n - 1)
            for q in (0, 1):
                k = i + q
                v.append((x, 2.62, -1.22 - .85 * k + (.10 * K.fbm(x * .5, k * 3., 0, 3))))
        K.mesh("lyr", v, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n - 1)], mat("g_ly%d" % i, col, .95, bump=.8, bscale=9, col2=tuple(.7 * c for c in col), cscale=1.6), None)
    c, z, b = L.canoe(1.05, 1, False), Q.ziad(), Q.burghi()
    p = K.empty("pst", (1.75, 2.5, 0))
    cyl(O.WOOD(1), p, (0, 0, -.5), .05, 1.75, n=36)
    N = [U.number(str(i + 1), .26, GOLD(), p, (.22, -.02, -.22 - .40 * i)) for i in range(3)]
    R_ = [ring(GOLD(), p, (0, 0, -.40 - .40 * i + .0), .062, .018) for i in range(3)]
    f = [K.small_fish() for _ in range(0)]

    def anim(t, lt, u):
        L.pair(c, z, b, T, t, lt, -.10, 4.1, 0., (.62, -.46, 1.30, 1.1, .2), (-.30, -.22, 1.0, .1, .5), dict(yaw=.25, pitch=.12, brows=.6, blink=lt - 1.5), wide=.7, look=(.5, -.8), brow=.3, rot=.10, nod=.12, arms=(.3, .9), blink=lt - 1.)
        for i, (a, r) in enumerate(zip(N, R_)):
            k = ease(seg(lt, .30 + .28 * i, .55 + .28 * i))
            a.scale = (max(.001, k * (1 + .3 * math.sin(PI * k))),) * 3
            r.scale = (max(.001, k),) * 3
        dolly(u, (.9, -2.4, .55), (.45, -1.7, .10), (.30, 3.4, .20), (.45, 3.4, .02), 24, (-.02, .03))
        return {}
    return anim


def s_where(S, T):
    """We rise out of the funnel: walls of green water with foam spirals all round, high above at the rim the boat and Burghi, who shouts down into the hole: his hat almost falls to us."""
    at = (0, 5.0, 0)
    Q.shore("hol39", 1.1, y=17.)
    lk = whirl(at, 3.0, 190, deep=1.9, foam=12)
    K.light("AREA", (0, 5.0, 3.5), 260, (1, .88, .60), 2.5, at).visible_glossy = False
    c, b = L.canoe(1.3, 1, False), Q.burghi()
    sp = spume(at, 2.0, 160, 3)

    def anim(t, lt, u):
        lk(t, 1.)
        sp(t)
        s = lk.h(0, 7.6, t, 1.)
        c.location, c.rotation_euler = (.0, 7.6, s + .02), (-.38 + .05 * math.sin(4 * t), .06 * math.sin(3 * t), .10)
        bu(T, t, lt, b, .1, 7.35, 0, z=s + .05, wide=1., look=(0, -.9), brow=-.8, nod=.34, tilt=.10 * math.sin(3 * t), arms=(1.3, 1.3 + .3 * math.sin(6 * t)), blink=lt - 1.4)
        dolly(u, (.35, 3.6, -.55), (-.30, 2.7, .55), (.0, 7.2, .15), (.05, 7.3, .55), 23, (.16, -.12))
        return {}
    return anim


def s_under(S, T):
    """Ziad kneels at the bow, points down with one finger and lowers his voice; the honey light of the whirl's depth lies on his face from below."""
    at = (.6, 1.6, 0)
    Q.shore("hol39", .75, y=17.)
    lk = whirl(at, 1.6, 170, deep=1.6)
    c, z, b = L.canoe(1.3, 1, False), Q.ziad(), Q.burghi()
    K.light("AREA", (.5, 1.4, -.2), 60, (1, .66, .26), 1., (0, 3.2, 1.3)).visible_glossy = False
    L.key(.9)

    def anim(t, lt, u):
        lk(t, .8)
        k = ease(seg(lt, .2, .8))
        L.pair(c, z, b, T, t, lt, .25, 3.4, .03, (.40 - .06 * k, -.56, lerp(1.35, .92, k) + .03 * math.sin(6 * t) * k, .2, .2), (-.10, -.30, 1.47 , 1.0, -.5), dict(yaw=.12, pitch=.12, lean=.12, brows=.9 * seg(u, .4, .6), blink=lt - 2.1), wide=.8, look=(-.3, -.8), brow=-.2, rot=-.35, nod=.22, arms=(.4, .4), blink=lt - 1.)
        dolly(u, (.50, .10, .55), (.05, .55, .98), (-.25, 3.2, 1.15), (-.30, 3.2, 1.35), 24, (.05, -.05))
        return {}
    return anim


def s_monster(S, T):
    """Down in the dark of the funnel two round yellow eyes light up and come nearer, blink... Burghi ducks into his swim ring until only the hat is left."""
    at = (1.25, 5.4, 0)
    Q.shore("hol39", .8, y=17.)
    lk = whirl(at, 2.6, 180, deep=2.1, foam=10)
    c, b = L.canoe(1.3, 1, False), Q.burghi()
    K.light("AREA", (-2.0, .2, 2.6), 90, (1, .84, .56), 1.2, (-.9, 2.4, .7)).visible_glossy = False
    g = glow("g_eye", (1, .60, .12), 1.0)
    EY = [ball(g, None, (0, 0, -9), (.15, .15, .15)) for _ in range(2)]
    PU = [ball(mat("g_blk", (.004, .005, .004), .9), None, (0, 0, -9), (.055, .05, .10)) for _ in range(2)]

    def anim(t, lt, u):
        lk(t, 1.)
        d = ease(seg(lt, .7, 1.3))
        c.location, c.rotation_euler = (-1.15, 2.35, .0), (.10, .03 * math.sin(3 * t), .25)
        bu(T, t, lt, b, -1.05, 2.35, -.75 * (1 - d) + .1, z=.08 - .24 * d, wide=1., look=(.7 * (1 - d), -.4 * (1 - d)), brow=-1., nod=.15 + .20 * d, tilt=.1 * math.sin(9 * t), arms=(1.7, 1.7), shake=1., blink=lt - .9)
        k = ease(seg(lt, .1, 1.4))
        bl = 0 if .75 < lt < .88 or 1.9 < lt < 2.0 else 1
        for i, (o, p) in enumerate(zip(EY, PU)):
            x = at[0] + (-.30 + .60 * i) * (.7 + .3 * k)
            o.location, o.scale = (x, at[1] - .25, -1.0 + .55 * k), (.15, .15, .15 * max(.08, bl))
            p.location, p.scale = (x - .03, at[1] - .40, -.98 + .55 * k), (.055, .05, .10 * bl + .001)
        dolly(u, (-1.9, -.8, 2.1), (-1.5, -.45, 1.85), (.15, 3.9, -.10), (.05, 3.8, .0), 25, (.05, -.06))
        return {}
    return anim


def s_city(S, T):
    """Through the hole: we fall down a round shaft of earth, then rock, then salt that glitters, and out below us opens a street with lamps and a small lorry."""
    P.air("sal39", 1.)
    K.Fog(20, 80, (.10, .062, .026), .8)
    n, m = 90, 120
    v = []
    for j in range(m):
        zz = 4 - 26 * j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = 1.75 + .55 * K.fbm(math.cos(a) * 1.4, math.sin(a) * 1.4, zz * .55, 4)
            v.append((r * math.cos(a), 5 + r * math.sin(a), zz))
    F = lambda j0, j1: [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(j0, j1) for i in range(n)]      # noqa: E731
    for q, (a, b_, me) in enumerate(((0, 40, Q.MUD()), (40, 74, mat("g_rkk", (.28, .19, .10), .9, bump=1., bscale=6, col2=(.17, .115, .06), cscale=1.2)), (74, 119, Q.SALT(0)))):
        K.mesh("shf%d" % q, v, F(a, b_), me, None)
    z0 = -34
    K.terrain("flr", Q.SALT(0), (60, 60), 120, lambda x, y: .10 * K.fbm(x * .5, y * .5, 1, 3)).location = (0, 5, z0)
    for x in (-7, 7):
        for y in (-7, 5, 17):
            Q.pillar((x, y, z0), 4.2, 13, abs(int(x + y)))
    for i in range(12):
        box(mat("g_rdm", (.80, .60, .26), .8), None, (0, -9 + 2.6 * i, z0 + .12), (.22, 1.3, .02), bevel=0)
    for i in range(7):
        for x in (-2.7, 2.7):
            ball(glow("g_clp", (1, .74, .34), 3.6), None, (x, -9 + 4.4 * i, z0 + 5.), .22)
            if i % 2:
                K.light("POINT", (x, -9 + 4.4 * i, z0 + 5.), 520, (1, .74, .40), .5)
    for k in range(5):
        K.light("POINT", (0, 5, 1 - 5.2 * k), 34, (1, .80, .50), .4)
    e, wh = Q.lorry(1.3)
    dr = W.Dots(60, (.70, .80, .50), .4, "g_dr")
    q = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        e.location, e.rotation_euler = (1.3, 13 - 2.2 * lt, z0 + .1), (0, 0, PI / 2)
        for w_ in wh:
            w_.rotation_euler.y = 6 * lt
        z = lerp(1.0, -17.5, ease(u))
        a = 2 * PI * q[:, 0]
        dr.set(np.column_stack([1.2 * q[:, 1] ** .5 * np.cos(a), 5 + 1.2 * q[:, 1] ** .5 * np.sin(a), z - 1.5 - 9 * ((q[:, 2] - .35 * lt) % 1)]), .022 * (.4 + q[:, 3]))
        cam((.25 * math.sin(2 * u), 4.7, z), (.0, 5.3 + 1.2 * u, z - 6), 15, roll=lerp(0, 1.3, u))
        return {}
    return anim
