"""FILM 37, scene 2: the back door.

Lines: 0 B I'm the manager of this concert! where is the back door? | 1 Z under the grass. less than one metre | 2 B deep darkness... and somebody drinks without manners! | 3 Z this is a small cicada. it drinks the tree's juice from its root | 4 B and what does it eat? | 5 Z nothing else! this is its food for seventeen years | 6 B seventeen years on one juice?! where is the pizza?! | 7 Z and it's a very thin juice, mostly water. that's why it grows slowly | 8 B it has the face of a star! I'll call it Zuzu! | 9 Z welcome, Zuzu. a big night is before you!"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_lift)), dict(t0=w(2) - .3, f=live(s_dark)), dict(t0=w(3) - .3, f=live(s_drink)),
            dict(t0=w(4) - .3, f=live(s_eat)), dict(t0=w(5) - .3, f=live(s_nothing)), dict(t0=w(6) - .3, f=live(s_pizza)), dict(t0=w(7) - .3, f=live(s_water)),
            dict(t0=w(8) - .3, f=live(s_star)), dict(t0=w(9) - .3, f=live(s_welcome))]


CE = ((-1.55, 1.30, .66), (1.55, 1.25, .70), (.05, 2.55, .52), (-3.1, 2.6, .5), (3.2, 2.7, .5))
RT = [[(-3.6, 3.15, 4.0), (-2.4, 3.0, 3.1), (-1.5, 3.05, 2.35), (-1.35, 3.25, 1.75)], [(4.0, 3.1, 4.1), (2.7, 3.0, 3.3), (1.75, 3.05, 2.5), (1.65, 3.3, 1.85)], [(.4, 3.1, 4.2), (.3, 3.05, 3.6), (.15, 3.2, 3.0)]]


def under(k=1., seed=1, cells=CE, **kw):
    lt = R.soil(cells, k, seed=seed, **kw)
    for i, r in enumerate(RT):
        R.root(r, .10, i, 12)
    return [R.Sap(r, 10, .030) for r in RT]


def s_door(S, T):
    """Where is the back door? Burghi walks over the lawn with the clipboard, knocks on the grass with a claw, lifts a corner of the lawn like a carpet: a wooden hatch with a gold star."""
    R.street(1., "eve37", (), 1, 26000, skip=lambda x, y: (np.abs(x + .35) < .52) & (np.abs(y - 1.75) < .42))
    key(.9, (0, 2.2, .7))
    b = R.burghi()
    c = R.clip(None, .9)
    HT = K.empty("hat", (-.35, 1.75, .012))
    for i in range(5):
        box(O.WOOD(1), HT, (-.36 + .18 * i, 0, 0), (.172, .74, .03), bevel=.006)
    for y in (-.25, .25):
        box(R.GOLD(), HT, (0, y, .02), (.90, .05, .012), bevel=.004)
    import radar as RD
    RD.star(HT, .13, R.GOLD(), (0, 0, .035), (-PI / 2, 0, 0))
    CP = K.empty("crp", (-.35, 2.17, .02))
    n = 20
    g = np.linspace(0, 1, n)
    o = K.mesh("crp", np.zeros((n * 2, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], mat("n_grs170", (.060, .170, .038), .6, bump=1., bscale=80, col2=(.16, .30, .060)), CP)
    o.modifiers.new("t", "SOLIDIFY").thickness = .035

    def anim(t, lt, u):
        k = ease(seg(u, .48, .74))
        a = PI * .80 * k
        s = .84 * g
        th = a * np.clip(g * 1.6, 0, 1)
        dx = np.cumsum(np.r_[0, np.diff(s)] * np.cos(th))
        dz = np.cumsum(np.r_[0, np.diff(s)] * np.sin(th))
        A.put(o, np.stack([np.stack([np.full(n, -.52), -dx, dz + .01], -1), np.stack([np.full(n, .52), -dx, dz + .01], -1)], 1).reshape(-1, 3))
        w = seg(u, .0, .28)
        x = lerp(2.0, .72, ease(w))
        kn = seg(u, .30, .46)
        bu(T, t, lt, b, x, 2.05, lerp(-.8, -.45, w), z=.02, look=(-.6, -.6), wide=.95, brow=.5 * math.sin(3 * t), nod=.12 + .10 * math.sin(20 * t) * (0 < kn < 1), arms=(.9, .7 + .6 * abs(math.sin(10 * t)) * (0 < kn < 1) + 1.2 * k), blink=lt - 1.2)
        c.location, c.rotation_euler = (x + .36, 1.78, .62), (-.35, 0, -.35)
        dolly(ease(u), (.65, -1.05, 1.35), (.10, -.80, 1.25), (.35, 2.2, .75), (0, 2.0, .42), 23, (-.04, .04))
        return {}
    return anim


def s_lift(S, T):
    """Less than a metre: a bucket lift of rope and planks goes down through the grass and the roots; the earth slides by; a gold ruler on the wall: twenty, forty, sixty."""
    n, m = 200, 260
    P.air("eve37", 1.)
    a, zz = np.meshgrid(np.linspace(-3.4, 3.4, n), np.linspace(-3.6, 0, m))
    K.mesh("shf", np.stack([a, 3.6 - .22 * CO.noise(a * 1.1, zz * 1.1, 4) - .10 * a ** 2 * .6, zz], -1).reshape(-1, 3), OK.grid(n, m), mat("n_soi1", (.135, .066, .030), .95, bump=1., bscale=22, col2=(.21, .110, .050), cscale=3.2))
    K.mesh("top", [(-9, 2.9, 0), (9, 2.9, 0), (9, 30, 0), (-9, 30, 0)], [(0, 1, 2, 3)], mat("n_erd", (.050, .070, .022), .95, bump=.7, bscale=24))
    R.grass(9000, (-3.4, 3.4), (2.95, 5), (.10, .22), 3, w=.020)
    R.home((-3.4, 9.4, 0), 1.05, .12, 0, 1.)
    for i in range(6):
        R.root([(-3 + 1.2 * i, 3.4, -.2), (-2.7 + 1.1 * i, 3.1, -1.0 - .2 * (i % 3)), (-3.0 + 1.25 * i, 3.2, -2.1), (-2.7 + 1.2 * i, 3.3, -3.2)], .06, i, 14)
    box(O.WOOD(1), None, (1.55, 3.0, -1.5), (.16, .05, 3.0), bevel=.01)
    for i in range(16):
        box(R.GOLD(), None, (1.55 - .03 * (i % 5 > 0), 2.97, -.18 * i - .05), (.14 if i % 5 == 0 else .08, .01, .016), bevel=0)
    for i, x in enumerate(("20", "40", "60")):
        U.number(x, .19, R.GOLD(), None, (1.86, 2.95, -.95 - .90 * i))
    L_ = K.empty("lft", (0, 2.4, 0))
    for i in range(7):
        box(O.WOOD(0), L_, (-.78 + .26 * i, 0, -.03), (.25, .95, .05), bevel=.008)
    for sx in (-.88, .88):
        for sy in (-.42, .42):
            K.tube("rpe", [(sx, sy, 0), (sx, sy, 4.6)], .018, mat("n_rop", (.62, .44, .18), .9, bump=1., bscale=60), L_)
    for sy in (.42,):
        box(O.WOOD(1), L_, (0, sy, .55), (1.76, .05, .06), bevel=.01)
    ball(glow("n_lmp", (1, .72, .30), 6), L_, (.0, .38, 1.75), (.07, .07, .09))
    K.light("POINT", (0, -.1, 1.8), 60, (1, .76, .42), .12, None, L_)
    lk = K.light("AREA", (-1.4, -1.5, 1.6), 45, (1, .80, .50), 1., (0, .2, .9), L_)
    lk.visible_glossy = False
    b, z = R.burghi(), R.ziad((-.42, 2.45, 0), .2)

    def anim(t, lt, u):
        d = -2.35 * ease(seg(u, .02, .95)) + .02 * math.sin(9 * t)
        L_.location.z = d
        z.location.z = d
        zi(T, t, z, (.44, -.30, 1.16, .4, .1), (-.40, -.10, 1.05, 1.1, .1), 1, yaw=.25, brows=.6, blink=lt - 1.)
        bu(T, t, lt, b, .45, 2.45, -.15, z=.02 + d, look=(.5 * math.sin(3 * t), -.2), wide=1.3, brow=.9, tilt=.06 * math.sin(9 * t), arms=(1.6, 1.4), shake=.3, blink=9)
        dolly(ease(u), (.35, -1.35, 1.35), (-.15, -1.25, -1.15), (.10, 2.6, .95), (.20, 2.6, -1.45), 21, (-.03, .03))
        return {}
    return anim


def s_dark(S, T):
    """Deep dark... Burghi with a small lamp on a stick; slurp! slurp! the sound has no face; the lamp finds a round room with a big shadow in it."""
    SP = under(.16, 2, lamp=False)
    b = R.burghi()
    q = Zeez("nymph", .85)
    lp = K.empty("lps", (0, 0, 0))
    K.tube("lps", [(0, 0, -.32), (0, 0, .05)], .014, O.WOOD(1), lp)
    ball(glow("n_lm2", (1, .74, .32), 7), lp, (0, 0, .11), (.055, .055, .07))
    K.light("POINT", (0, -.05, .12), 34, (1, .76, .42), .08, None, lp)

    def anim(t, lt, u):
        for s in SP:
            s(t, .8)
        k = ease(seg(u, .10, .60))
        x = lerp(-2.0, -.25, k)
        sl = max(0, math.sin(5 * t)) * .6
        q.pose(t, (1.55, 3.45, .72), .12, stand=.35, wide=.9 * (u > .72), look=(-.8, .1), nod=-.25, talk=sl, arms=((-.06, -.02, .22), (.06, -.02, .22)), blink=9 if u > .74 else .08)
        bu(T, t, lt, b, x, 2.1, .55, z=.0, look=(.7, .1), wide=1.2, brow=.9 * (u < .6) - .8 * (u > .6), tilt=-.05, arms=(.6, 1.7), blink=lt - 1.3)
        lp.location = (x + .40, 1.88, .98 + .02 * math.sin(6 * t))
        dolly(u, (-1.05, -1.25, 1.05), (.20, -1.25, 1.10), (-.5, 2.9, .95), (.55, 3.0, 1.0), 23, (.05, -.03))
        return {}
    return anim


def s_drink(S, T):
    """It drinks the juice of the tree from its root: very near: the young one hugs a root as thick as itself like a big glass, the straw is in, honey drops run down inside and vanish in it."""
    SP = under(.95, 3, ((.10, 1.35, 1.05), (-2.6, 2.4, .5), (2.7, 2.3, .55)))
    q = Zeez("nymph", 1.05)
    r = [(1.8, 2.7, 3.2), (.95, 2.55, 2.4), (.62, 2.55, 1.6), (.70, 2.7, .55)]
    R.root(r, .13, 9, 10)
    s2 = R.Sap(r, 12, .036, es=4., sp=.30)
    z = R.ziad((-1.25, 2.30, -.12), .55)

    def anim(t, lt, u):
        for s in SP + [s2]:
            s(t, 1., (0, -.14, 0))
        g = max(0, math.sin(5 * t)) * .6
        q.pose(t, (.10, 3.0, .70), .42, stand=1., wide=1., look=(.4 - .9 * seg(u, .5, .7), .2), nod=.08 * g, talk=g, arms=((.10, -.10, .28), (.42, -.12, .30)), blink=lt - 1.6)
        zi(T, t, z, (.56, -.18, 1.28, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.48, brows=.7, blink=lt - 1.)
        dolly(u, (-.60, -1.05, 1.35), (.05, -.85, 1.40), (-.15, 2.8, 1.18), (.05, 2.8, 1.22), 23, (-.05, .04))
        return {}
    return anim


def s_eat(S, T):
    """And what does it eat? Burghi with a silver dish cover, a napkin over his arm: he looks under the cover, hopeful."""
    SP = under(.95, 4)
    b = R.burghi()
    E = K.empty("cvr", (0, 0, 0))
    V.lathe("cvr", [(.20, 0), (.205, .012), (.19, .10), (.12, .175), (0, .20)], mat("n_cvr", (.62, .62, .50), .22, .55, coat=.6), E, n=60)
    ball(U.STEEL(), E, (0, 0, .215), (.022,) * 3)
    d = R.dish((0, 0, 0), 1.35)

    def anim(t, lt, u):
        for s in SP:
            s(t)
        k = ease(seg(u, .35, .62))
        bu(T, t, lt, b, .10, 2.15, -.08, z=.0, look=(-.4, -.2 - .5 * k), wide=1.1, brow=.8, nod=.20 * k, tilt=.10, arms=(1.35, 1.2 + .9 * k), blink=lt - .8)
        d.location = (-.34, 1.62, .84)
        E.location, E.rotation_euler = (-.34 - .05 * k, 1.66, .88 + .30 * k), (.7 * k, 0, 0)
        dolly(u, (.45, -.30, 1.10), (-.15, -.10, 1.18), (0, 2.1, .90), (-.05, 2.1, .92), 25, (.05, -.04))
        return {}
    return anim


def s_nothing(S, T):
    """Nothing else: Ziad sweeps his arm over a row of rooms, one above the other: in each a young one drinks; in every room the same glass."""
    cs = [(-2.45 + 1.22 * i + .35 * (j % 2), .72 + 1.12 * j, .47) for j in range(3) for i in range(5)]
    R.soil(cs, .95, seed=5, stones=14)
    N = []
    for i, (x, zc, r) in enumerate(cs):
        R.root([(x + .30, 3.30, zc + .80), (x + .24, 3.22, zc + .28), (x + .22, 3.40, zc - .15)], .05, i, 4)
        N.append((Zeez("nymph", .46, detail=0), (x - .04, 3.32, zc - .30), i * .37))
    z = R.ziad((-1.55, 1.75, -.05), .30)

    def anim(t, lt, u):
        for i, (q, p, f) in enumerate(N):
            g = max(0, math.sin(5 * t + 5 * f))
            q.pose(t + f, p, .35, stand=1., wide=.9, look=(.3 * math.sin(t + i), .2), talk=.6 * g, nod=.06 * g, arms=((.06, -.10, .26), (.30, -.10, .28)), blink=(lt + f * 3) % 2.8)
        zi(T, t, z, (.60, -.18, 1.0 + .55 * ease(seg(u, .05, .35)), .2, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.35, brows=.7, blink=lt - 1.7)
        dolly(u, (-1.05, -1.55, 1.15), (.35, -1.75, 1.75), (-.45, 3.0, 1.25), (.10, 3.1, 1.72), 21, (-.05, .04))
        return {}
    return anim


def s_pizza(S, T):
    """Where is the pizza? Burghi with a flat box; he opens it for the young ones; three heads come out of the wall, sniff, and go back to the root."""
    SP = under(1., 6)
    b = R.burghi()
    PZ = K.empty("pzz", (0, 0, 0))
    box(mat("n_box", (.52, .34, .15), .85, bump=.2, bscale=20), PZ, (0, 0, 0), (.62, .62, .05), bevel=.006)
    ld = K.empty("pzl", (0, .31, .03), PZ)
    box(mat("n_box", (.52, .34, .15), .85, bump=.2, bscale=20), ld, (0, -.31, .012), (.62, .62, .022), bevel=.004)
    cyl(mat("n_crs", (.72, .40, .10), .8, bump=.6, bscale=20), PZ, (0, 0, .040), .27, .035, bevel=.012)
    cyl(mat("n_chs", (.95, .62, .12), .45, bump=.5, bscale=14, col2=(.85, .40, .06), cscale=6, coat=.3), PZ, (0, 0, .056), .235, .014, bevel=.005)
    for i in range(9):
        cyl(mat("n_tom", (.62, .10, .020), .4, coat=.5), PZ, (.15 * math.cos(2.4 * i) * (1 + .4 * (i % 2)), .15 * math.sin(2.4 * i) * (1 + .4 * (i % 2)), .066), .034, .008, bevel=.002)
    Q = [Zeez("nymph", .72), Zeez("nymph", .66)]
    PP = ((-1.55, 3.45, .72), (1.55, 3.45, .70))

    def anim(t, lt, u):
        for s in SP:
            s(t)
        k = ease(seg(u, .18, .40))
        q2 = ease(seg(u, .72, .85))
        ld.rotation_euler.x = 0 - 1.9 * k
        PZ.location, PZ.rotation_euler = (0, 1.62, .90 + .012 * math.sin(5 * t)), (.28, 0, 0)
        for i, (q, p) in enumerate(zip(Q, PP)):
            f = k * (1 - q2)
            q.pose(t, (p[0] * (1 - .16 * f), p[1] - .35 * f, p[2]), (.5 if i == 0 else -.5) * f, stand=.35, wide=1.2 * f + .5, look=((.8 if i == 0 else -.8) * f, .2), nod=-.1, yaw=.0, blink=lt - 1.2 - .3 * i)
        bu(T, t, lt, b, .0, 2.15, .0, z=.0, look=(.7 * math.sin(2.6 * t), .1), wide=1.3, brow=.8 - 1.4 * q2, tilt=.08 * math.sin(4 * t), arms=(1.40, 1.40), blink=9)
        dolly(u, (.30, -1.0, 1.45), (-.20, -.85, 1.40), (0, 2.5, 1.0), (0, 2.5, 1.0), 23, (.05, -.05))
        return {}
    return anim


def s_water(S, T):
    """Mostly water, that is why it grows slowly: Ziad holds a drop as big as a melon before the lamp; in it only a few gold grains; behind, five suits in a row, from small to large, on hooks."""
    SP = under(.9, 7, ((-3.1, 2.6, .5), (3.2, 2.7, .5)), stones=18)
    z = R.ziad((-.95, 2.35, 0), .25)
    dr = ball(K.pbr("n_drp", (.62, .86, .62), .02, coat=1., alpha=.22), None, (0, 0, 0), (.23, .23, .25))
    r = np.random.default_rng(3).normal(size=(9, 3))
    D = W.Dots(9, (1, .62, .10), 5., "sgr")
    HK = [Zeez("husk", .24 + .13 * i, detail=0) for i in range(5)]
    K.tube("hkr", [(-.2, 3.05, 2.12), (2.75, 3.05, 2.12)], .022, R.GOLD(), None)
    K.light("POINT", (1.2, 2.2, 1.7), 26, (1, .78, .46), .1)

    def anim(t, lt, u):
        for s in SP:
            s(t)
        c = np.array([-.33, 1.85, 1.38 + .02 * math.sin(2 * t)])
        dr.location = c
        dr.scale = (.23 * (1 + .03 * math.sin(6 * t)), .23, .25 * (1 - .03 * math.sin(6 * t)))
        D.set(c + .14 * r / (1 + np.linalg.norm(r, axis=1))[:, None] + .02 * np.sin(2 * t + r * 5), .011)
        x = .0
        for i, h in enumerate(HK):
            x += .30 + .13 * i
            h.pose(t, (x - .15, 3.0, 1.80 - .62 * (.24 + .13 * i)), .15 * math.sin(1.6 * t + i), stand=1., wide=1.)
            h.E.location.z = 2.10 - 1.02 * (.24 + .13 * i)
        zi(T, t, z, (.60, -.42, 1.12, .1, .3), (-.38, -.22, 1.05, .9, 0), 1, yaw=.35 + .1 * math.sin(t), pitch=.02, brows=.6, blink=lt - 2.2)
        dolly(u, (-.40, -.95, 1.35), (.45, -1.05, 1.40), (-.10, 2.6, 1.22), (.45, 2.7, 1.32), 22, (-.04, .04))
        return {}
    return anim


def s_star(S, T):
    """It has the face of a star! he makes a frame of his claws; in the frame Zuzu, who blinks; a small gold star on a string is hung over the room."""
    SP = under(1.05, 8, ((.75, 1.40, .98), (-2.7, 2.4, .5), (2.9, 2.7, .45)))
    b = R.burghi()
    q = Zeez("nymph", 1.0)
    import radar as RD
    st = RD.star(None, .13, R.GOLD())
    K.light("SPOT", (-.4, .6, 2.9), 260, (1, .82, .48), .06, (.75, 3.0, 1.2), angle=30, blend=.5).visible_glossy = False

    def anim(t, lt, u):
        for s in SP:
            s(t)
        k = ease(seg(u, .40, .60))
        q.pose(t, (.78, 3.05, .74), -.30, stand=1., wide=1.2, look=(-.4, .1 + .3 * k), tilt=.12 * math.sin(2.2 * t), arms=((.04, -.08, .16 + .30 * k), (-.04, -.08, .16)), blink=(lt - .9) % 1.9)
        st.location = (.78, 2.75, lerp(3.3, 2.32, k) + .02 * math.sin(4 * t))
        st.rotation_euler = (0, .3 * math.sin(2.5 * t), 0)
        bu(T, t, lt, b, -.85, 2.25, .55, z=.0, look=(.8, .2), wide=1.35, brow=1., tilt=-.10 + .05 * math.sin(5 * t), arms=(1.6, 1.8), blink=9)
        dolly(u, (-.75, -1.0, 1.15), (.10, -.95, 1.35), (0, 2.7, 1.15), (.25, 2.7, 1.32), 23, (.05, -.04))
        return {}
    return anim


def s_welcome(S, T):
    """Welcome, Zuzu: the large digging hand lies in Ziad's hand; the camera goes round the two; far above, light falls through the grass."""
    SP = under(1., 9, ((.55, 1.45, 1.02), (-2.8, 2.4, .5), (2.9, 2.7, .45)))
    z = R.ziad((-.72, 2.45, -.10), .62)
    q = Zeez("nymph", 1.0)
    R.beam((1.6, 2.6, 4.2), (.4, 2.8, .6), .5, (.80, 1, .60), .05).scale = (1, 1, 1)

    def anim(t, lt, u):
        for s in SP:
            s(t)
        h = .03 * math.sin(7 * t) * (u > .25)
        q.pose(t, (.62, 2.95, .62), -.55, stand=1., wide=1.15, look=(-.7, .3), nod=.05, arms=((.0, -.05, .12), (-.22, -.16, .22 + h / 1.0)), blink=lt - 1.8)
        zi(T, t, z, (.66, -.28, 1.22 + h, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .02, .22)), yaw=.42, pitch=-.02, brows=.8, blink=lt - 1.1)
        dolly(u, (-1.05, -.65, 1.25), (.55, -.75, 1.40), (-.05, 2.7, 1.20), (.05, 2.7, 1.25), 23, (-.05, .05))
        return {}
    return anim
