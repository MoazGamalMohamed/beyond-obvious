"""FILM 37, scene 3: the museum of the soil.

Lines: 0 B and how did they know the date? where is their clock? | 1 Z no clock here and no calendar... not even a sun! | 2 B I found a clock! oh... it has been dead for years | 3 Z this question puzzled scientists for long. then they looked at the juice! | 4 B is the date written on it? | 5 Z almost! every spring the tree comes into leaf... and the taste of its juice changes | 6 B I tasted it! it tastes like... a green sneeze! | 7 Z whenever this taste comes, a year has gone by! | 8 B so they count with their tongues! | 9 Z so we think. and scientists tested it with a trick!"""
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
SOURCES = [(5, 5, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_museum)), dict(t0=w(1) - .3, f=live(s_nosun)), dict(t0=w(2) - .3, f=live(s_watch)), dict(t0=w(3) - .3, f=live(s_puzzle)),
            dict(t0=w(4) - .3, f=live(s_date)), dict(t0=w(5) - .3, f=live(s_spring)), dict(t0=w(6) - .3, f=live(s_sneeze)), dict(t0=w(7) - .3, f=live(s_ring)),
            dict(t0=w(8) - .3, f=live(s_tongues)), dict(t0=w(9) - .3, f=live(s_trick))]


def watch(par=None, r=.30, dead=True):
    """An old pocket watch, faces -y; the hands do not move. Returns (E, hand)."""
    E = K.empty("wch", (0, 0, 0), par)
    g = mat("n_wgd", (.62, .36, .085), .38, .9, bump=.5, bscale=30)
    cyl(g, E, (0, .02, 0), r, .07, (PI / 2, 0, 0), bevel=.02)
    ring(g, E, (0, -.02, 0), r * .95, r * .075, (PI / 2, 0, 0))
    cyl(mat("n_wfc", (.80, .72, .50), .5, bump=.3, bscale=6, col2=(.62, .52, .32), cscale=3), E, (0, -.018, 0), r * .88, .01, (PI / 2, 0, 0), bevel=0)
    for i in range(12):
        a = PI * i / 6
        box(R.IRON(), E, (r * .74 * math.sin(a), -.026, r * .74 * math.cos(a)), (.012 if i % 3 else .020, .004, r * .14), (0, a, 0), 0)
    h = K.empty("wch", (0, -.030, 0), E)
    box(R.IRON(), h, (0, 0, r * .25), (.020, .004, r * .55), bevel=.001)
    m = K.empty("wch", (0, -.034, 0), E)
    m.rotation_euler.y = 2.1
    box(R.IRON(), m, (0, 0, r * .32), (.013, .004, r * .72), bevel=.001)
    ball(g, E, (0, -.036, 0), (r * .06,) * 3)
    ring(g, E, (0, .02, r * 1.28), r * .16, r * .035, (PI / 2, 0, 0))
    K.tube("wch", [(0, .02, r * 1.05), (0, .02, r * 1.15)], r * .06, g, E)
    return E, h


def coin(loc, r=.12, rot=(PI / 2, 0, 0)):
    m = mat("n_coi", (.60, .33, .09), .4, .9, bump=.4, bscale=20)
    cyl(m, None, loc, r, .025, rot, bevel=.005)
    return ring(m, None, loc, r * .86, r * .07, rot)


def toycar(loc=(0, 0, 0), s=1., rot=(0, 0, 0)):
    E = K.empty("toy", loc)
    E.scale, E.rotation_euler = (s,) * 3, rot
    m = mat("n_toy", (.60, .12, .022), .4, coat=.6, bump=.2, bscale=14)
    box(m, E, (0, 0, .13), (.62, .28, .13), bevel=.05)
    box(m, E, (.03, 0, .24), (.32, .25, .13), bevel=.05)
    for x in (-.19, .20):
        for y in (-.14, .14):
            cyl(R.IRON(), E, (x, y, .075), .075, .05, (PI / 2, 0, 0), bevel=.01)
            cyl(R.GOLD(), E, (x, y * 1.18, .075), .035, .02, (PI / 2, 0, 0), bevel=.004)
    box(mat("n_twn", (.70, .66, .42), .2, coat=1.), E, (.03, 0, .25), (.33, .20, .07), bevel=.02)
    return E


def museum(k=1., seed=11, watch_=True, cells=((-2.75, 1.55, .60), (2.85, 1.65, .62))):
    """The wall of lost things, each in the earth with its small honey lamp. Returns the watch."""
    R.soil(cells, k, seed=seed)
    coin((-1.62, 3.12, 2.35), .15, (PI / 2 - .2, .3, 0))
    coin((-1.28, 3.14, 2.12), .11, (PI / 2 + .2, -.3, 0))
    toycar((1.50, 3.08, 2.10), .95, (0, .35, 0))
    ky = K.empty("oky", (-.25, 3.10, 2.52))
    ky.rotation_euler = (0, 1.1, 0)
    ring(R.GOLD(), ky, (0, 0, .13), .075, .018, (PI / 2, 0, 0))
    K.tube("oky", [(0, 0, .06), (0, 0, -.20)], .018, R.GOLD(), ky)
    box(R.GOLD(), ky, (.045, 0, -.17), (.07, .02, .035), bevel=.004)
    sp = K.empty("osp", (.62, 3.10, 2.62))
    sp.rotation_euler = (0, -.8, 0)
    ball(U.STEEL(), sp, (0, 0, .20), (.062, .018, .085))
    K.tube("osp", [(0, 0, .13), (0, 0, -.22)], .013, U.STEEL(), sp, [.8, 1.4])
    ball(mat("n_mrb", (.05, .40, .26), .06, coat=1.), None, (2.22, 3.08, 2.55), (.10,) * 3)
    for i in range(3):
        cyl(R.CREAM(), None, (-2.2 + .16 * i, 3.12, 2.78 - .03 * i), .055, .02, (PI / 2, 0, 0), bevel=.004)
    for x, z_ in ((-1.45, 2.75), (.20, 2.95), (1.5, 2.72)):
        K.light("SPOT", (x, 2.35, z_ + .5), 26 * k, (1, .76, .42), .05, (x, 3.2, z_ - .45), angle=52, blend=.6).visible_glossy = False
    if watch_:
        W_, h = watch(None, .30)
        W_.location, W_.rotation_euler = (.02, 3.08, 1.72), (.1, .25, 0)
        return W_


def s_museum(S, T):
    """Where is their clock? a gallery in the earth: coins, a toy car, a key, a spoon, each with a small lamp; Burghi walks past with a hand lamp and looks into every one."""
    museum(1., watch_=False)
    b = R.burghi()

    def anim(t, lt, u):
        x = lerp(-1.5, .75, ease(u))
        bu(T, t, lt, b, x, 2.15, .5 * math.sin(3 * u * PI), z=.0, look=(.5 * math.sin(3.4 * t), .6), wide=1.1, brow=.6 * math.sin(2 * t), nod=-.12, tilt=.08 * math.sin(2.6 * t), arms=(1.3 + .4 * math.sin(3 * t), .6), blink=lt - 1.3)
        dolly(u, (-1.7, -1.15, 1.45), (.65, -1.25, 1.55), (-1.05, 2.8, 1.45), (.70, 2.8, 1.55), 22, (-.04, .04))
        return {}
    return anim


def s_nosun(S, T):
    """No clock, no calendar, no sun: Ziad in the half dark, he blows out the lamps one after another; only the roots shine a little."""
    LT = R.soil(((-2.3, 1.5, .62), (1.55, 1.35, .72), (.2, 2.65, .50)), .75, seed=12)
    q = Zeez("nymph", .80)
    r = [(2.9, 3.0, 4.0), (2.3, 3.0, 2.6), (1.75, 3.05, 1.9), (1.72, 3.3, 1.2)]
    R.root(r, .10, 3, 12)
    s2 = R.Sap(r, 10, .03)
    z = R.ziad((-.62, 2.2, 0), .15)
    L0 = [l.data.energy for l in LT]

    def anim(t, lt, u):
        s2(t)
        for i, (l, e) in enumerate(zip(LT, L0)):
            l.data.energy = e * (1 - .92 * ease(seg(u, .28 + .20 * i, .34 + .20 * i)))
        q.pose(t, (1.50, 3.35, .82), -.2, stand=.4, wide=1.1, look=(-.6, .3), blink=(lt - .8) % 2.2)
        zi(T, t, z, (.46, -.34, 1.16, .3, .2), (-.46, -.34, 1.16, .3, .2), ease(seg(u, .05, .25)), yaw=.30 * math.sin(1.5 * t), brows=.7, blink=lt - 1.5)
        dolly(u, (.65, -1.0, 1.25), (-.10, -1.15, 1.45), (.10, 2.6, 1.20), (.25, 2.7, 1.35), 22, (.05, -.04))
        return {}
    return anim


def s_watch(S, T):
    """I found a clock! he pulls an old pocket watch out of the wall, earth rains down, holds it to his ear, shakes it: one screw falls out."""
    museum(1., 13, False, ((-2.75, 1.55, .60), (2.85, 1.65, .62)))
    b = R.burghi()
    W_, h = watch(None, .22)
    r = np.random.default_rng(4).random((60, 4))
    D = W.Dots(60, (.16, .08, .035), .02, "erd")
    sc = cyl(R.GOLD(), None, (0, 0, -9), .022, .06, (.4, .5, 0), bevel=.004)

    def anim(t, lt, u):
        k = ease(seg(u, .04, .20))
        e = ease(seg(u, .42, .56))
        j = math.sin(26 * t) * (.62 < u < .80)
        p = Vector((lerp(.30, .36, k) + .08 * e, lerp(3.05, 1.62, k) + .30 * e, lerp(1.70, 1.02, k) + .16 * e))
        W_.location = p + Vector((.02 * j, 0, .03 * j))
        W_.rotation_euler = (.1, .25 * (1 - k) + .25 * j, .1 - .8 * e)
        tt = np.maximum(0, t - T.w(2) - r[:, 0] * .5)
        D.set(np.column_stack([.30 + .5 * (r[:, 1] - .5), 2.85 - .4 * r[:, 2], np.maximum(.02, 1.8 + .3 * (r[:, 3] - .5) - 3.5 * tt ** 2)]), .018 * (tt > 0))
        f = seg(u, .80, .92)
        sc.location = (p.x, p.y - .05, max(.03, p.z - .25 - 1.0 * f ** 2)) if f > 0 else (0, 0, -9)
        sc.rotation_euler = (9 * f, 5 * f, 0)
        bu(T, t, lt, b, -.05, 2.15, .12 + .15 * e, z=.0, look=(.6, -.1 + .1 * e - .8 * (u > .82)), wide=1.4 - .5 * e, brow=1. - 1.6 * (u > .55), tilt=.22 * e, arms=(.5, 1.45 + .5 * e), shake=.6 * abs(j), blink=lt - 2.4)
        dolly(u, (.70, -.45, 1.25), (.05, -.10, 1.20), (.10, 2.3, 1.05), (.12, 2.2, 1.02), 24, (.05, -.05))
        return {}
    return anim


def s_puzzle(S, T):
    """It puzzled them for long, then they looked at the juice: Ziad's finger follows a glowing drop along the root, right across the wall, down to the mouth of the young one."""
    R.soil(((1.45, 1.35, .80), (-2.9, 2.4, .5)), .85, seed=14)
    r = [(-3.6, 2.95, 2.7), (-2.0, 2.9, 2.25), (-.6, 2.88, 2.30), (.7, 2.9, 2.35), (1.62, 3.0, 1.95), (1.60, 3.2, 1.45)]
    R.root(r, .11, 5, 20)
    s2 = R.Sap(r, 9, .026)
    big = ball(glow("n_bd", (1, .70, .18), 6), None, (0, 0, -9), (.075,) * 3)
    lp = K.light("POINT", (0, 0, 0), 9, (1, .72, .30), .05)
    q = Zeez("nymph", .88)
    z = R.ziad((-.95, 2.0, 0), .20)

    def anim(t, lt, u):
        s2(t)
        k = ease(seg(u, .20, .85))
        p = s2.at(k) + Vector((0, -.16, 0))
        big.location, lp.location = p, p + Vector((0, -.15, 0))
        q.pose(t, (1.35, 3.30, .78), .05, stand=.6, wide=.7 + .7 * k, look=(-.6 * (1 - k) + .3, .6), arms=((.10, -.08, .22), (-.04, -.08, .18)), talk=.7 * (k > .97), blink=lt - 1.1)
        hx = max(.10, min(.62, p.x + .95 - .20))
        zi(T, t, z, (hx, -.02, min(1.62, p.z - .55), .1, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.30 + .25 * k, pitch=-.12 * (1 - k), brows=.6, blink=lt - 2.)
        dolly(u, (-1.05, -1.15, 1.50), (.55, -1.05, 1.40), (-.75, 2.8, 1.60), (.70, 2.9, 1.38), 23, (-.04, .04))
        return {}
    return anim


def s_date(S, T):
    """Is the date written on it? Burghi holds a drop on his claw under a big magnifying glass: his eye grows as big as a plate."""
    R.soil(((-2.4, 1.6, .62), (2.5, 1.9, .6)), 1., seed=15)
    b = R.burghi()
    E = K.empty("mgl", (0, 0, 0))
    ring(R.GOLD(), E, (0, 0, 0), .235, .022, (PI / 2, 0, 0))
    K.tube("mgl", [(0, 0, -.24), (0, 0, -.52)], .026, O.WOOD(1), E)
    cyl(K.pbr("n_gls", (.70, .92, .74), .02, coat=1., alpha=.10), E, (0, 0, 0), .228, .012, (PI / 2, 0, 0), bevel=0)
    ey = K.empty("bge", (0, .03, 0), E)
    ball(mat("n_ew", (.96, .92, .80), .12, coat=1.), ey, (0, 0, 0), (.205, .03, .205))
    pp = ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), ey, (0, -.030, 0), (.095, .008, .105))
    gg = ball(mat("n_ew", (.96, .92, .80), .12, coat=1.), ey, (.035, -.040, .04), (.026, .004, .030))
    d = ball(glow("n_bd", (1, .70, .18), 5), None, (0, 0, 0), (.040, .040, .046))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .40))
        E.location = (lerp(.62, .105, k), 1.62, lerp(.92, 1.30, k))
        E.rotation_euler = (0, .10 * math.sin(2 * t), 0)
        ey.scale = (.02 + .98 * seg(k, .75, .95),) * 3
        pp.location = (.05 * math.sin(3 * t), -.030, -.06)
        gg.location = (.05 * math.sin(3 * t) + .035, -.040, -.02)
        d.location = (-.30, 1.55, .98 + .01 * math.sin(5 * t))
        bu(T, t, lt, b, 0, 2.15, -.05, z=.0, look=(-.2, -.6), wide=1.2, brow=.6, nod=.05, arms=(1.45, 1.5), blink=9)
        dolly(u, (-.35, -.25, 1.18), (.12, .10, 1.22), (0, 2.1, 1.08), (.02, 2.1, 1.10), 25, (-.05, .05))
        return {}
    return anim


def s_spring(S, T):
    """Every spring the tree comes into leaf and the taste changes: the picture climbs from the root up the trunk into the light; bare twigs burst into green, and a green wave runs back down into the earth."""
    P.air("gol37", 1.)
    n, m = 300, 90
    a, zz = np.meshgrid(np.linspace(-5, 5, n), np.linspace(-2.6, 0, m))
    K.mesh("cut", np.stack([a, 2.6 - .16 * CO.noise(a * .9, zz * .9, 4), zz], -1).reshape(-1, 3), OK.grid(n, m), mat("n_soi1", (.135, .066, .030), .95, bump=1., bscale=22, col2=(.21, .110, .050), cscale=3.2))
    K.mesh("top", [(-70, 2.5, 0), (70, 2.5, 0), (70, 90, 0), (-70, 90, 0)], [(0, 1, 2, 3)], mat("n_erd", (.050, .070, .022), .95, bump=.7, bscale=24))
    R.grass(11000, (-5, 5), (2.5, 6), (.05, .12), 3)
    R.oak((0, 3.1, 0), 4.6, .34, 3, 0)
    BL = [(1.1 * math.cos(2 * PI * i / 7), 3.1 + .8 * math.sin(2 * PI * i / 7), 3.5 + .35 * (i % 3), .75) for i in range(7)] + [(.1, 3.1, 4.4, .85)]
    LV = R.leaves(BL, 3000, .17, 3, (.085, .24, .030), (.30, .46, .055), 0., .25)
    v0 = np.array([p.co for p in LV.data.vertices]).reshape(-1, 6, 3)
    ph = np.random.default_rng(1).random(len(v0))
    RT_ = [[(0, 2.55, 0), (-.5, 2.40, -.6), (-1.3, 2.38, -1.1), (-1.9, 2.42, -1.9)], [(.05, 2.55, 0), (.5, 2.40, -.7), (1.1, 2.38, -1.3), (1.5, 2.42, -2.0)], [(0, 2.5, .0), (.05, 2.38, -.9), (-.10, 2.4, -1.7), (-.1, 2.4, -2.4)]]
    for i, r in enumerate(RT_):
        R.root(r, .10, i, 14)
    GS = [R.Sap(r, 16, .040, (.30, 1., .08), 1.4, .5) for r in RT_]
    Q = [Zeez("nymph", .55, detail=0) for _ in range(2)]
    K.light("AREA", (-1.8, -1.2, -.5), 60, (1, .74, .42), 1.2, (0, 2.4, -1.3)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .22, .58)
        g = np.clip((k * 1.5 - ph * .5) / .5, 0, 1)
        g = 1 - (1 - g) ** 3
        A.put(LV, (v0[:, :1] + (v0 - v0[:, :1]) * (g[:, None, None] + .001)).reshape(-1, 3))
        w = seg(u, .55, .70)
        for s in GS:
            s(t, w, (0, -.13, 0))
        for i, q in enumerate(Q):
            q.pose(t, ((-1.62, 2.30, -1.95) if i == 0 else (1.20, 2.30, -2.05)), .2 - .4 * i, stand=.5, wide=.6 + .8 * (u > .74 + .04 * i), look=(0, .5), talk=.6 * (u > .76), blink=9)
        q1 = ease(seg(u, .0, .22))
        q2 = ease(seg(u, .58, .84))
        zc = lerp(lerp(1.0, 3.6, q1), -1.15, q2)
        dolly(u, (.5, -1.6 - .6 * q1 * (1 - q2), zc - .1), (.3, -1.6 - .6 * q1 * (1 - q2), zc - .1), (0, 3.0, zc + .1), (0, 3.0, zc + .1), 21, (.03, -.03))
        return {}
    return anim


def s_sneeze(S, T):
    """I tasted it! his face goes green round the mouth, he holds it... holds it... a sneeze: a cloud of tiny leaves flies out."""
    R.soil(((-2.4, 1.6, .62), (2.5, 1.9, .6)), 1.05, seed=16)
    b = R.burghi()
    r = np.random.default_rng(8)
    n = 90
    LV = R.leaves([(0, 0, 0, .01)], n, .11, 2, (.12, .34, .035), (.34, .52, .06), .15)
    v0 = np.array([p.co for p in LV.data.vertices]).reshape(-1, 6, 3)
    v0 = v0 - v0[:, :1]
    d = np.column_stack([r.normal(0, .55, n), -r.uniform(.5, 1.5, n), r.normal(.25, .45, n)])

    def anim(t, lt, u):
        h = T.we(6) - .55
        q = t - h
        k = ease(seg(t, h - .8, h - .05)) * (q < 0)
        s = 1 - math.exp(-3.5 * max(0, q))
        p = np.array([0, 1.72, 1.08])[None] + d * s * 1.2
        p[:, 2] -= .35 * max(0, q) ** 2
        c, si = np.cos(4 * q + np.arange(n)), np.sin(4 * q + np.arange(n))
        v = v0 * (1. if q > 0 else 0.)
        v = np.stack([v[..., 0] * c[:, None] - v[..., 2] * si[:, None], v[..., 1], v[..., 0] * si[:, None] + v[..., 2] * c[:, None]], -1)
        A.put(LV, (p[:, None] + v).reshape(-1, 3))
        j = math.exp(-6 * q) if q > 0 else 0
        bu(T, t, lt, b, 0, 2.15 + .10 * j, .0, z=.0, look=(.4 * math.sin(5 * t) * (1 - k), .3 + .5 * k), wide=1.1 - .9 * k, brow=.8, nod=-.25 * k + .40 * j, tilt=.12 * math.sin(3 * t) * (1 - k), arms=(.8 + .8 * k, .8 + .8 * k), shake=.5 * k, blink=9 if q < 0 or q > .4 else .08)
        dolly(u, (.30, -.55, 1.20), (-.10, -.25, 1.12), (0, 2.1, 1.0), (0, 2.1, 1.02), 24, (.05, -.05))
        return {}
    return anim


def s_ring(S, T):
    """Whenever this taste comes, a year has gone by: seventeen glass bells hang in a row over the row of rooms; with each green drop one rings and lights up."""
    cs = [(-2.6 + 1.3 * i, 1.15, .52) for i in range(5)]
    R.soil(cs, .85, seed=17, stones=12)
    N = [Zeez("nymph", .55, detail=0) for _ in cs]
    BL = []
    for i in range(17):
        a = -1 + 2 * i / 16
        E = K.empty("gbl", (2.75 * a, 2.95, 2.42 + .28 * a * a))
        m = glow("n_gb%d" % i, (.40, 1., .10), .03)
        V.lathe("gbl", [(0, .14), (.045, .13), (.060, .07), (.085, .0), (.078, .0), (.052, .07), (0, .12)], m, E, n=30)
        K.tube("gbl", [(0, 0, .14), (0, 0, .42)], .006, R.IRON(), E)
        ball(R.GOLD(), E, (0, 0, -.02), (.018,) * 3)
        BL.append((E, m))
    R.root([(-3.6, 2.98, 2.95), (-1.5, 2.95, 2.80), (0, 2.95, 2.74), (1.5, 2.95, 2.80), (3.6, 2.98, 2.95)], .09, 6, 16)
    z = R.ziad((-.35, 1.85, -.05), .10)

    def anim(t, lt, u):
        for i, (E, m) in enumerate(BL):
            h = .10 + .045 * i
            on = seg(u, h, h + .02)
            OK.ES(m, .03 + .75 * on)
            E.rotation_euler.y = .35 * on * math.exp(-5 * max(0, u - h) * 3) * math.sin(16 * t)
        for i, (q, (x, zc, r)) in enumerate(zip(N, cs)):
            q.pose(t + i, (x, 3.35, zc - .36), .1, stand=.5, wide=1., look=(.4 * math.sin(2 * t + i), .7), blink=(lt + i * .7) % 2.6)
        zi(T, t, z, (.50, -.14, 1.55, .2, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .02, .2)), yaw=.30 * math.sin(1.2 * t), pitch=-.10, brows=.7, blink=lt - 1.4)
        dolly(u, (-1.1, -1.55, 1.25), (.75, -1.55, 1.45), (-.5, 2.9, 1.65), (.45, 2.9, 1.72), 21, (-.04, .04))
        return {}
    return anim


def s_tongues(S, T):
    """So they count with their tongues! Burghi puts his own out, a small brass spatula, and squints at it; beside him three young ones do the same with their straws."""
    R.soil(((-1.35, 1.35, .62), (1.40, 1.35, .62), (0, 2.6, .5)), 1.1, seed=18)
    b = R.burghi()
    N = [Zeez("nymph", .66, detail=0) for _ in range(2)]
    tg = K.tube("tng", [(0, 0, 0), (0, -.08, -.01), (0, -.17, -.07)], .030, mat("n_tng", (.66, .30, .06), .35, .6, coat=.5), bpy.data.objects["b_head"], [1., 1.1, .7])

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        tg.location = (0, -.27 + .20 * (1 - k), .115)
        tg.scale = (1.3, max(.02, k), 1)
        for i, q in enumerate(N):
            q.pose(t + i, (-1.35 + 2.75 * i, 3.30, .85), .35 - .7 * i, stand=.5, wide=1.2, look=(.6 - 1.2 * i, 0), tilt=.2 * math.sin(3 * t + i), talk=.5 * k, blink=(lt + i) % 2.1)
        bu(T, t, lt, b, 0, 2.05, 0, z=.0, look=(0, -.1 - .9 * k), wide=1.3, brow=.9, nod=.05 * k, tilt=.10 * math.sin(3 * t) * k, arms=(1.4, 1.4), blink=lt - .9)
        dolly(u, (-.40, -.85, 1.10), (.20, -.55, 1.18), (0, 2.4, 1.02), (0, 2.3, 1.02), 23, (-.05, .05))
        return {}
    return anim


def s_trick(S, T):
    """They tested it with a trick: Ziad closes one eye; behind him a curtain of roots opens: a shining green glass house at the end of the tunnel."""
    R.soil(((0, 1.45, 1.55),), .55, seed=19, lamp=False, stones=20)
    G_ = K.empty("ghs", (0, 4.30, .35))
    g = glow("n_ghs", (.34, .95, .16), .50)
    box(g, G_, (0, .05, .55), (1.5, .02, 1.1), bevel=0)
    K.mesh("ghs", [(-.75, .05, 1.1), (.75, .05, 1.1), (0, .05, 1.65)], [(0, 1, 2)], g, G_, smooth=False)
    for x in (-.75, -.25, .25, .75):
        box(R.CREAM(), G_, (x, 0, .55), (.045, .05, 1.1), bevel=.004)
    for zz in (0, .55, 1.1):
        box(R.CREAM(), G_, (0, 0, zz), (1.54, .05, .045), bevel=.004)
    for s in (-1, 1):
        box(R.CREAM(), G_, (s * .375, 0, 1.375), (.93, .05, .05), (0, s * .633, 0), .004)
    K.light("POINT", (0, 3.6, 1.2), 40, (.62, 1, .42), .2)
    RT_ = []
    for i in range(18):
        x = -1.5 + 3. * i / 17
        o = R.root([(x, 2.95, 3.4), (x + .05, 2.92, 2.3), (x - .04, 2.92, 1.2), (x + .03, 2.95, .1)], .055, i, 0)
        RT_.append((o, 1 if x > 0 else -1, abs(x)))
    z = R.ziad((-.85, 1.95, 0), .25)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .75))
        for o, s, a in RT_:
            o.location.x = s * k * (1.7 - .55 * a)
        zi(T, t, z, (.55, -.10, 1.30, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .22, .4)), yaw=.30, tilt=.12, brows=.9, blink=.08 if .80 < u < .92 else lt - 1.1)
        dolly(ease(u), (-.10, -1.0, 1.35), (.35, -.55, 1.38), (-.30, 2.6, 1.25), (-.02, 3.2, 1.22), 23, (-.04, .03))
        return {}
    return anim
