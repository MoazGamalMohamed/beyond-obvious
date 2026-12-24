"""FILM 36, scene 9: the breath nobody sees.

Lines: 0 Z come to the lab. I have two pieces of ice! | 1 B which one is strawberry? | 2 Z some said: ice of nitrogen, broken off a planet like Pluto | 3 B a broken planet?! and the second idea? | 4 Z ice of water, and inside it hydrogen locked up | 5 B who locked it up there? | 6 Z strong rays that fill space | 7 Z when it got warm at the Sun, the gas fled and pushed it | 8 B and nobody saw it? | 9 Z because it is a gas without colour. a breath not seen | 10 B so Mumu was sighing! | 11 Z maybe. the scientists do not agree to this day"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Space.com"), (4, 4, "Space.com"), (6, 6, "Space.com"), (7, 7, "Space.com")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lab)), dict(t0=w(1) - .3, f=live(s_taste)), dict(t0=w(2) - .3, f=live(s_nitro)), dict(t0=w(3) - .3, f=live(s_broken)),
            dict(t0=w(4) - .3, f=live(s_water)), dict(t0=w(5) - .3, f=live(s_who)), dict(t0=w(6) - .3, f=live(s_rays)), dict(t0=w(7) - .3, f=live(s_warm)),
            dict(t0=w(8) - .3, f=live(s_nobody)), dict(t0=w(9) - .3, f=live(s_breath)), dict(t0=w(10) - .3, f=live(s_sigh)), dict(t0=w(11) - .3, f=live(s_today))]


def lab(k=1., shelf=True):
    """The police laboratory: a cold store of brass and jade glass, frost on the floor."""
    P.air("blk36", .7)
    box(K.pbr("q_lfl", (.030, .10, .085), .18, bump=.2, bscale=6, coat=.6), None, (0, 3, -.03), (10, 12, .06))
    box(K.pbr("q_lwl", (.055, .15, .12), .6, bump=.15, bscale=12), None, (0, 4.6, 2), (10, .1, 4.2))
    for x in np.arange(-4.5, 4.6, 1.5):
        box(R.GOLD(), None, (x, 4.52, 2), (.05, .06, 4.2))
    if shelf:
        g = K.pbr("q_jar", (.10, .30, .22), .06, alpha=.28, coat=1.)
        r = random.Random(9)
        for j in range(3):
            box(R.GOLD(), None, (0, 4.38, 1.0 + .55 * j), (7, .26, .025))
            for i in range(18):
                x = -3.3 + .39 * i + r.uniform(-.05, .05)
                h = r.uniform(.16, .34)
                V.lathe("fl9", [(0, 0), (.075, 0), (.08, .02), (.08, h * .6), (.03, h * .8), (.03, h)], g, None, n=30).location = (x, 4.36, 1.015 + .55 * j)
                cyl(K.pbr("q_lq%d" % (i % 3), ((.55, .22, .03), (.06, .30, .16), (.30, .09, .03))[i % 3], .2, coat=1.), None, (x, 4.36, 1.03 + .55 * j + h * .2), .070, h * .4)
    K.light("AREA", (-2.4, -1.2, 2.9), 95 * k, (1, .84, .58), 1., (0, 2.4, 1.)).visible_glossy = False
    K.light("AREA", (2.8, .8, 2.4), 60 * k, (.45, 1, .82), 1., (0, 2.8, 1.2)).visible_glossy = False


def ice(kind=0, s=1., seed=3):
    """A block of ice. 0 = nitrogen, honey coloured with a rust skin; 1 = water, jade and clear, with bubbles inside."""
    E = K.empty("icb", (0, 0, 0))
    m = K.pbr("q_ic%d" % kind, ((.62, .44, .18), (.22, .52, .42))[kind], .10, bump=.5, bscale=5, coat=1., alpha=(.93, .50)[kind], sss=.2 if not kind else 0)
    o = K.prim("ico_sphere", "icb", m, E, subdivisions=5)
    v = np.array([p.co[:] for p in o.data.vertices])
    r = np.random.default_rng(seed)
    nn = r.normal(size=(15, 3))
    nn /= np.linalg.norm(nn, axis=1)[:, None]
    d = r.uniform(.72, .95, 15)
    q = v @ nn.T
    k = np.min(np.where(q > .05, d / np.maximum(q, .05), 9), axis=1)
    A.put(o, v * np.minimum(1, k)[:, None] * np.array([.42, .30, .32]))
    for p in o.data.polygons:
        p.use_smooth = False
    E.scale = (s,) * 3
    return E


def table(y=2.3, h=.72, w=2.6):
    box(R.GOLD(), None, (0, y, h - .02), (w, .8, .04), bevel=.01)
    for x in (-w / 2 + .1, w / 2 - .1):
        for d in (-.32, .32):
            cyl(R.IRON(), None, (x, y + d, h / 2 - .02), .022, h - .04)


def frost(n=300, seed=1):
    """Cold mist that sinks from the ice."""
    r = np.random.default_rng(seed).random((n, 4))
    return r, W.Dots(n, (.55, .85, .70), .35, "frs%d" % seed)


def s_lab(S, T):
    """Two pieces of ice: a heavy brass door swings open, cold mist rolls out, inside on two stands: a honey block and a jade block, lit from below."""
    lab(.9)
    dr = K.empty("ldr", (-1.30, 2.2, 0))
    box(R.GOLD(), dr, (.98, 0, 1.15), (1.96, .10, 2.3), bevel=.02)
    ring(R.IRON(), dr, (1.45, -.10, 1.15), .20, .025, (PI / 2, 0, 0))
    for a in range(3):
        box(R.IRON(), dr, (1.45, -.10, 1.15), (.40, .025, .03)).rotation_euler = (0, a * PI / 3, 0)
    IC = []
    for i, x in enumerate((-.05, .95)):
        V.lathe("std", [(0, 0), (.26, 0), (.24, .05), (.07, .10), (.07, .70), (.24, .78), (0, .78)], R.IRON(), None, n=50).location = (x, 3.2, 0)
        e = ice(i, .72, 3 + i)
        e.location = (x, 3.2, 1.02)
        IC.append(e)
        K.light("AREA", (x, 2.9, .5), 26, ((1, .74, .34), (.45, 1, .72))[i], .3, (x, 3.2, 1.05)).visible_glossy = False
    z = R.ziad((-.95, 3.1, 0), .55)
    r, D = frost(500)

    def anim(t, lt, u):
        k = ease(seg(u, .03, .45))
        dr.rotation_euler = (0, 0, -2.25 * k)
        for i, e in enumerate(IC):
            e.rotation_euler = (0, 0, .35 * t + i)
        q = (r[:, 0] + .18 * lt) % 1
        D.set(np.stack([-1.2 + 2.6 * r[:, 1], 3.0 - 2.4 * q, .05 + .16 * r[:, 2] + .12 * (1 - q)], -1), (.006 + .012 * r[:, 3]) * (1 - q) * k)
        zi(T, t, z, (.46, -.30, 1.30, .3, .1), (-.38, -.22, 1.05, .9, 0), seg(u, .35, .5), yaw=.35, brows=.7, blink=lt - 1.9)
        dolly(u, (.45, -.95, 1.20), (-.10, -.35, 1.25), (.05, 2.6, 1.10), (.15, 3.0, 1.10), 22, (.05, -.05))
        return {}
    return anim


def s_taste(S, T):
    """Which one is strawberry? Burghi with a napkin round the neck and a long spoon in front of the two blocks; he taps one: ting; the spoon freezes to it."""
    lab(1.)
    table()
    b = R.burghi()
    IC = [ice(i, .62, 3 + i) for i in range(2)]
    for e, x in zip(IC, (-.72, .68)):
        e.location = (x, 2.2, .90)
    sp = K.empty("spo", (0, 0, 0))
    K.tube("spo", [(0, 0, 0), (0, 0, .42)], .010, R.GOLD(), sp)
    ball(R.GOLD(), sp, (0, 0, .47), (.040, .015, .058))
    nk = K.mesh("npk", [(-.16, 0, .0), (.16, 0, 0), (0, -.02, -.24)], [(0, 1, 2)], R.CREAM(), None)

    def anim(t, lt, u):
        c = seg(u, .30, .36)
        sh = c * (1 - .0 * u)
        sp.location = (.34 + .015 * math.sin(26 * t) * sh, 2.02, .82 + .22 * (1 - c) + .008 * math.sin(31 * t) * sh)
        sp.rotation_euler = (.1, .55 + .25 * c, 0)
        nk.location = (-.02, 2.32, .98)
        bu(T, t, lt, b, -.02, 2.75, .05, z=.10, look=(.7 * (1 if u > .25 else -1), -.4), wide=.9 + .4 * sh, brow=.9 - 1.5 * sh, tilt=.10 + .02 * math.sin(26 * t) * sh, arms=(1.0, 1.45 + .03 * math.sin(26 * t) * sh), blink=lt - .8)
        dolly(u, (-.40, -.40, 1.25), (.30, -.25, 1.20), (0, 2.5, 1.03), (.05, 2.5, 1.03), 23, (.05, -.05))
        return {}
    return anim


def pluto(r=1., loc=(0, 0, 0), half=None):
    """A small far world of honey ice with a wide pale plain."""
    E = K.empty("plt", loc)
    o = K.prim("ico_sphere", "plt", K.pbr("q_plt9", (.40, .17, .055), .75, bump=.8, bscale=4, col2=(.72, .54, .26), cscale=1.1), E, subdivisions=6)
    v = np.array([p.co[:] for p in o.data.vertices])
    n = CO.noise(v[:, 0] * 2 + v[:, 2], v[:, 1] * 2 - v[:, 2], 4)
    A.put(o, v * (r * (1 + .025 * n))[:, None])
    for p in o.data.polygons:
        p.use_smooth = True
    return E, o


def s_nitro(S, T):
    """Ice of nitrogen, broken off a world like Pluto: a rock strikes the rim of the honey world: a wedge breaks out with splinters, it turns towards us and becomes long and thin."""
    P.air("blk36", .9)
    ST = O.stars(900, 32, 60, 1.3)
    E, o = pluto(1.55, (.75, 6.2, 1.2))
    K.light("AREA", (-4, .5, 3.5), 900, (1, .82, .54), 1.2, (.5, 6, 1.2)).visible_glossy = False
    K.light("AREA", (4, 3, -.5), 160, (.35, 1, .76), 1.2, (.5, 6, 1.2)).visible_glossy = False
    rk = K.prim("ico_sphere", "rk9", K.pbr("q_rk9", (.10, .07, .05), .9, bump=1., bscale=8), None, subdivisions=4)
    sh = ice(0, .9, 8)
    HP = Vector((-.45, 5.45, 1.75))
    n = 900
    r = np.random.default_rng(12).random((n, 5))
    D = W.Dots(n, (1, .72, .34), 1.3, "spl")
    CH = [ice(0, .10 + .10 * (i % 3) / 2, 20 + i) for i in range(12)]
    fl = K.light("POINT", HP + Vector((-.3, -.4, .1)), 0, (1, .62, .26), .1)
    fl.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        E.rotation_euler = (.2, .3, .04 * t)
        k = seg(u, .0, .22)
        rk.location = Vector((-4.2, 2.2, 3.4)).lerp(HP, k) if k < 1 else Vector((0, 0, -60))
        rk.scale = (.13,) * 3
        rk.rotation_euler = (3 * lt, 2 * lt, 0)
        q = seg(u, .22, 1.)
        e = 1 - (1 - q) ** 2.2
        fl.data.energy = 500 * (q > 0) * max(0, 1 - q * 7)
        d = np.stack([-.55 - .9 * r[:, 0], -.9 + 1.2 * r[:, 1], 1.5 * (r[:, 2] - .35)], -1)
        D.set(np.array(HP)[None] + d * e * (.4 + 1.6 * r[:, 3:4]), (.005 + .018 * r[:, 4] ** 3) * (q > 0) * (1 - .6 * q))
        for i, c in enumerate(CH):
            a = r[i]
            c.location = HP + Vector((-.5 - .9 * a[0], -.8 + .9 * a[1], 1.3 * (a[2] - .3))) * e * 1.7 if q > 0 else Vector((0, 0, -60))
            c.rotation_euler = (4 * lt * a[0], 3 * lt * a[1], i)
        sh.location = HP.lerp(Vector((-.40, 2.9, 1.30)), e) if q > 0 else Vector((0, 0, -60))
        w = ease(seg(q, .35, 1.))
        sh.scale = (lerp(.7, 1.15, w), lerp(.7, .50, w), lerp(.7, .32, w))
        sh.rotation_euler = (1.4 * lt, .3, .5 * lt)
        _, sz = M.shock(t, .03 * (q > 0) * (1 - seg(q, 0, .2)))
        dolly(u, (.35, -.55, 1.05), (-.30, -.75, 1.35), (.05, 5, 1.35 + sz), (.0, 4, 1.25 + sz), 23, (.05, -.05))
        return {}
    return anim


def s_broken(S, T):
    """A broken planet?! Burghi holds the wedge to the hole of a small honey globe on its stand; it does not fit; he glues it with a plaster."""
    lab(1.)
    table()
    b = R.burghi()
    E, o = pluto(.36, (.52, 2.2, 1.17))
    V.lathe("gst", [(0, 0), (.18, 0), (.17, .03), (.04, .06), (.03, .10), (.10, .14)], R.GOLD(), None, n=40).location = (.52, 2.2, .72)
    hl = ball(K.pbr("q_hl9", (.10, .035, .012), .9, bump=.6, bscale=12), E, (-.23, -.24, .13), (.13, .10, .12))
    sh = ice(0, .30, 8)
    PL = K.empty("pls", (0, 0, 0))
    for a in (.7, -.7):
        box(K.pbr("q_pls", (.62, .36, .16), .8, bump=.1, bscale=90), PL, (0, 0, 0), (.30, .010, .075), bevel=.004).rotation_euler = (0, a, 0)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        j = seg(u, .55, .60)
        tr = math.sin(PI * seg(u, .25, .50) * 3) * .05
        sh.location = Vector((-.20, 1.95, 1.02)).lerp(Vector((.27, 1.92, 1.30)), k) + Vector((-abs(tr), -abs(tr), 0))
        sh.rotation_euler = (.6 * math.sin(4 * t) * (u < .5), 1.2 * k, .5)
        PL.location = Vector((.24, 1.80, 1.30)) if j > 0 else Vector((0, 0, -60))
        PL.scale = (1.35 - .35 * j,) * 3
        PL.rotation_euler = (0, 0, -.55)
        E.rotation_euler = (0, 0, .0)
        bu(T, t, lt, b, -.42, 2.7, .30, z=.12, look=(.8, -.1), wide=1. + .2 * (u < .3), brow=.8 - .4 * j, tilt=.10 * math.sin(2 * t), yaw=.2, arms=(.8, 1.7), blink=lt - 1.5)
        dolly(u, (-.40, -.35, 1.40), (.35, -.25, 1.30), (.0, 2.4, 1.10), (.05, 2.4, 1.12), 23, (.05, -.05))
        return {}
    return anim


def s_water(S, T):
    """Ice of water with hydrogen locked in it: we go into the jade block: walls of clear facets, everywhere tiny honey bubbles that sit still in small cages."""
    P.air("nit36", .8)
    n = 420
    r = np.random.default_rng(21).random((n, 5))
    c = np.stack([-3.2 + 6.4 * r[:, 0], .9 + 8 * r[:, 1], -.6 + 3.8 * r[:, 2]], -1)
    D = W.Dots(n, (1, .64, .22), 2.0, "hyd")
    m = K.pbr("q_ice9", (.06, .30, .22), .05, bump=.3, bscale=3, coat=1., alpha=.34)
    rr = random.Random(4)
    SL = []
    for i in range(16):
        o = box(m, None, (rr.uniform(-2.8, 2.8), 2.0 + .5 * i, rr.uniform(0, 2.4)), (rr.uniform(.9, 2.2), .10, rr.uniform(.9, 2.2)), (rr.uniform(-.7, .7), rr.uniform(-.8, .8), rr.uniform(-.7, .7)), bevel=.02)
        SL.append((o, o.rotation_euler.copy(), rr.random()))
    CG = []
    for i in range(12):
        E = K.empty("cag", (-1.5 + 1.0 * (i % 4) + .3 * (i // 4 % 2), 2.6 + 1.1 * (i // 4), .55 + .65 * (i // 4) * .7 + .30 * (i % 2)))
        for a, b_ in (((-1, -1, -1), (1, 1, -1)), ((1, -1, -1), (-1, 1, -1)), ((-1, -1, 1), (1, 1, 1)), ((1, -1, 1), (-1, 1, 1)), ((-1, -1, -1), (-1, -1, 1)), ((1, 1, -1), (1, 1, 1)), ((1, -1, -1), (1, -1, 1)), ((-1, 1, -1), (-1, 1, 1))):
            K.tube("cag", [tuple(.14 * v for v in a), tuple(.14 * v for v in b_)], .008, K.pbr("q_cg9", (.10, .42, .30), .15, coat=1.), E)
        ball(glow("q_h29", (1, .60, .18), 2.6), E, (-.035, 0, 0), (.045,) * 3)
        ball(glow("q_h29", (1, .60, .18), 2.6), E, (.035, 0, 0), (.045,) * 3)
        CG.append(E)
    K.light("AREA", (-2.5, .4, 3.4), 220, (.55, 1, .76), 1.2, (0, 4, 1)).visible_glossy = True
    K.light("AREA", (2.8, 1.5, .0), 130, (1, .70, .34), 1.2, (0, 4, 1)).visible_glossy = True

    def anim(t, lt, u):
        j = .006 * np.sin(9 * t + 40 * r[:, :3])
        D.set(c + j, .008 + .012 * r[:, 3])
        for i, E in enumerate(CG):
            E.rotation_euler = (.25 * t + i, .3 * t, i)
        for o, e, p in SL:
            o.rotation_euler = (e.x + .05 * math.sin(t + 6 * p), e.y, e.z)
        dolly(u, (-.65, -.9, 1.5), (.55, .75, 1.05), (.1, 4, 1.05), (.15, 4.4, 1.05), 23, (.08, -.08))
        return {}
    return anim


def s_who(S, T):
    """Who locked it up there? Burghi holds a brass padlock before the jade block, looks through the keyhole: one great eye."""
    lab(1.)
    table()
    b = R.burghi()
    e = ice(1, .85, 4)
    e.location = (.55, 2.3, 1.02)
    PD = K.empty("pdl", (0, 0, 0))
    box(R.GOLD(), PD, (0, 0, 0), (.30, .10, .26), bevel=.03)
    K.tube("pdl", [(-.10, 0, .10), (-.10, 0, .24), (-.06, 0, .32), (.06, 0, .32), (.10, 0, .24), (.10, 0, .10)], .022, R.IRON(), PD)
    dk = K.pbr("q_drk", (.030, .016, .008), .9)
    cyl(dk, PD, (0, -.052, .02), .035, .01, (PI / 2, 0, 0))
    box(dk, PD, (0, -.052, -.04), (.026, .01, .09), bevel=0)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        PD.location = (lerp(.10, .02, k), 1.92, lerp(.92, 1.12, k))
        PD.rotation_euler = (0, .18 * math.sin(6 * t) * (1 - k), .3)
        bu(T, t, lt, b, -.25, 2.55, .25, z=.12, look=(.5, -.2), wide=.8 + .5 * k, brow=.8, tilt=.16 * k, yaw=.15, arms=(.7, 1.7 + .3 * k), blink=lt - .7)
        dolly(u, (.45, -.30, 1.25), (-.10, -.15, 1.20), (.05, 2.4, 1.08), (.05, 2.4, 1.09), 23, (-.05, .05))
        return {}
    return anim


def s_rays(S, T):
    """Strong rays that fill space: thin streaks from all sides go through the dark, through the stone; where one goes in, a small honey point stays and glows; soon the stone is full."""
    P.air("blk36", .9)
    ST = O.stars(800, 33, 60, 1.2)
    m = Mumu("cigar", .95)
    K.light("AREA", (-2.4, .4, 2.4), 190, (1, .82, .52), .8, (.1, 3.3, 1.2)).visible_glossy = False
    n = 34
    r = np.random.default_rng(16).random((n, 6))
    RY = [K.tube("ray", [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .008, glow("q_ray", (.42, 1, .66), 5), None, [.1, .7, 1]) for _ in range(n)]
    q = r[:, 0] * 2 - 1
    an = 2 * PI * r[:, 1]
    PT = np.stack([.86 * q, -.155 * np.sqrt(1 - q * q) * np.abs(np.cos(an)), .15 * np.sqrt(1 - q * q) * np.sin(an)], -1)
    PTS = [ball(glow("q_h29", (1, .60, .18), 2.6), m.E, tuple(p), (.020,) * 3) for p in PT]
    DR = r[:, 2:5] - .5
    DR[:, 1] -= .15
    DR /= np.linalg.norm(DR, axis=1)[:, None]

    def anim(t, lt, u):
        ST(t)
        m.E.location, m.E.rotation_euler = (.05, 3.3, 1.22), (.0, .10 * math.sin(t), .12 * math.sin(.8 * t) + .1)
        c = Vector(m.E.location)
        for i, o in enumerate(RY):
            t0 = .02 + .80 * i / n
            k = (u - t0) / .085
            hit = c + Vector(PT[i])
            d = Vector(DR[i])
            if 0 < k < 1:
                o.location = hit + d * 3.2 * (1 - k)
                o.rotation_euler = d.to_track_quat("Z", "X").to_euler()
            else:
                o.location = (0, 0, -60)
            PTS[i].scale = (.020 * (1 + 1.2 * max(0, 1 - 3 * (k - 1))) if k >= 1 else .0001,) * 3
        dolly(u, (-.65, -.35, 1.45), (.45, -.15, 1.10), (.0, 3.2, 1.20), (.08, 3.2, 1.20), 25, (.06, -.06))
        return {}
    return anim


def s_warm(S, T):
    """When it got warm, the gas fled and pushed it: the stone comes near the great lamp; from one side a trembling of the air, almost nothing; the stone leans away and goes faster."""
    P.air("blk36", 1.)
    ST = O.stars(900, 34, 60, 1.3)
    su = ball(R.sunmat(1.7), None, (-3.6, 7.5, 1.2), (2.1,) * 3)
    K.light("POINT", (-1.9, 4.4, 1.5), 700, (1, .60, .22), .8).visible_glossy = False
    K.light("AREA", (2.8, .5, 2.0), 60, (.4, 1, .78), 1., (.3, 3.4, 1.2)).visible_glossy = False
    m = Mumu("cigar", .62)
    n = 1500
    r = np.random.default_rng(23).random((n, 5))
    D = W.Dots(n, (.62, 1, .72), .55, "gsh")

    def anim(t, lt, u):
        ST(t)
        su.rotation_euler = (0, 0, .12 * t)
        x = -.55 + 1.55 * u ** 2.0
        c = np.array((x, 3.5, 1.20 + .25 * u))
        m.E.location, m.E.rotation_euler = c, (.5 * t, -.12, .35 + .15 * math.sin(t))
        q = (r[:, 0] + .5 * lt) % 1
        s = (r[:, 1] - .5) * 1.0
        k = ease(seg(u, .15, .45))
        D.set(np.stack([c[0] + s * .9 - .10 - 1.0 * q, c[1] + (r[:, 2] - .5) * (.2 + .7 * q), c[2] + (r[:, 3] - .5) * (.15 + .6 * q) + .03 * np.sin(9 * t + 8 * q)], -1), .0062 * r[:, 4] * (1 - q) * k)
        dolly(u, (.45, -.75, 1.05), (.15, -.45, 1.30), (-.15, 3.5, 1.22), (.10, 3.5, 1.28), 23, (-.06, .05))
        return {}
    return anim


def s_nobody(S, T):
    """And nobody saw it? Burghi with a magnifier as large as his face goes along a jar; his eye behind it is enormous."""
    lab(1.)
    table()
    b = R.burghi()
    g = K.pbr("q_jar", (.10, .30, .22), .06, alpha=.28, coat=1.)
    V.lathe("bj9", [(0, 0), (.20, 0), (.21, .02), (.21, .46), (.15, .52), (.16, .55)], g, None, n=60).location = (.62, 2.25, .72)
    cyl(O.WOOD(1), None, (.62, 2.25, 1.29), .15, .07)
    E = K.empty("mag", (0, 0, 0))
    ring(R.GOLD(), E, (0, 0, 0), .19, .022, (PI / 2, 0, 0))
    ball(K.pbr("q_len", (.55, .80, .66), .03, alpha=.16, coat=1.), E, (0, 0, 0), (.185, .03, .185))
    K.tube("mag", [(0, 0, -.19), (0, 0, -.48)], .022, O.WOOD(1), E)
    ball(R.CREAM(), E, (0, .035, 0), (.135, .02, .135))
    pu = ball(K.pbr("q_chr", (.018, .022, .020), .95), E, (0, .012, 0), (.055, .012, .055))

    def anim(t, lt, u):
        s = math.sin(1.6 * lt)
        E.location = (-.02 + .05 * s, 1.95, 1.30)
        E.rotation_euler = (0, .10 * s, .15)
        pu.location.x = .055 * math.sin(3 * t)
        pu.location.z = -.02 + .03 * math.cos(2 * t)
        bu(T, t, lt, b, -.18 + .05 * s, 2.5, .15, z=.12, look=(.8 * math.sin(3 * t), -.1), wide=1.1, brow=.8, tilt=.08 * s, arms=(.8, 1.65), blink=lt - 1.)
        dolly(u, (.35, -.35, 1.15), (-.25, -.20, 1.25), (.10, 2.4, 1.10), (.08, 2.4, 1.12), 23, (.05, -.05))
        return {}
    return anim


def s_breath(S, T):
    """A gas without colour, a breath not seen: Ziad breathes against a cold window: a small cloud of mist grows on the glass; he draws one line in it, it fades: nothing."""
    P.air("nit36", .9)
    ST = O.stars(700, 35, 60, 1.3)
    z = R.ziad((-.62, 2.2, 0), 1.05)
    key(.9, (-.5, 2.2, 1.3))
    wd = O.WOOD(1)
    for x, zc, a, c in ((.62, 2.28, 1.9, .09), (.62, .72, 1.9, .09), (-.30, 1.5, .09, 1.65), (1.55, 1.5, .09, 1.65)):
        box(wd, None, (x, 2.75, zc), (a, .10, c), bevel=.01)
    box(K.pbr("q_gls", (.05, .16, .13), .03, alpha=.16, coat=1.), None, (.62, 2.76, 1.5), (1.8, .01, 1.55), bevel=0)
    n = 1700
    r = np.random.default_rng(6).random((n, 4))
    a = 2 * PI * r[:, 0]
    q = np.sqrt(r[:, 1])
    P0 = np.stack([.42 + .40 * q * np.cos(a), np.full(n, 2.74), 1.52 + .27 * q * np.sin(a)], -1)
    D = W.Dots(n, (.62, .84, .70), .45, "mst")
    wv = 1.52 + .07 * np.sin(14 * (P0[:, 0] - .42))
    on = np.abs(P0[:, 2] - wv) > .028

    def anim(t, lt, u):
        ST(t)
        k = ease(seg(u, .08, .34))
        f = 1 - ease(seg(u, .72, .95))
        d = lerp(.10, .75, seg(u, .42, .66))
        live_ = (q < k * 1.05) & (on | (P0[:, 0] > d) | (u < .42))
        D.set(P0, (.006 + .012 * r[:, 2]) * live_ * np.clip(f * 1.6 - .6 * r[:, 3], 0, 1))
        h = ease(seg(u, .34, .42))
        x = max(.10, d)
        zi(T, t, z, (.36, -.20, 1.02, .8, 0), (lerp(-.36, .16, h), lerp(-.22, -.60, h), lerp(1.02, 1.42 + .05 * math.sin(14 * (x - .42)), h), .4, .1), 1, yaw=.10, pitch=-.02 + .06 * math.sin(PI * seg(u, 0, .3)), lean=.05, brows=.3, blink=lt - 2.6)
        dolly(u, (.55, -.35, 1.45), (.05, -.15, 1.50), (.05, 2.5, 1.38), (.12, 2.5, 1.40), 23, (-.04, .04))
        return {}
    return anim


def s_sigh(S, T):
    """So Mumu was sighing! Burghi sits with the stone on a pavement edge, arm round it; both sigh: up and down."""
    ST = O.stars(700, 36, 60, 1.4, up=True)
    road()
    key(1.05)
    box(K.pbr("q_krb", (.22, .17, .10), .9, bump=.4, bscale=20), None, (0, 3.0, .10), (5, 1.0, .20), bevel=.03)
    R.post((1.75, 3.3, .2), 2.2, 0, 90)
    b = R.burghi()
    m = Mumu("cigar", .62)

    def anim(t, lt, u):
        ST(t)
        s = math.sin(2 * PI * lt / 2.4)
        m.E.location = (.62, 2.75, .62 + .03 * s)
        m.E.rotation_euler = (.3, -1.15, .1)
        m.E.scale = (1, 1 + .06 * s, 1 + .06 * s)
        bu(T, t, lt, b, -.20, 2.75, .20, z=.20 + .03 * s, look=(.6, .3 + .3 * s), wide=.4, brow=-.45, tilt=.13, arms=(.3, 1.35), blink=lt - 1.1)
        dolly(u, (-.40, -.65, .95), (.30, -.75, 1.10), (.10, 2.8, .98), (.12, 2.8, 1.02), 22, (.04, -.04))
        return {}
    return anim


def s_today(S, T):
    """The scientists do not agree to this day: a round table of ten little lamps: each lights another picture on the ceiling dome: bread, pancake, ice, sail; Ziad in the middle shrugs; the pictures turn slowly."""
    P.air("blk36", .7)
    box(O.WOOD(0), None, (0, 4, -.03), (12, 14, .06))
    z = R.ziad((0, 3.1, 0), .0)
    key(1.0, (0, 3, 1.1))
    TH = [Mumu("cigar", .30), Mumu("cake", .42), Mumu("stone", .40)]
    X_ = [ice(0, .62, 8), ice(1, .62, 4)]
    n = 24
    a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    sl = K.mesh("sa9", np.stack([.26 * a, .08 * (1 - a * a) * (1 - b * b), .26 * b], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("q_sal", (.70, .40, .10), .28, metal=.75, bump=.12, bscale=30), None)
    IT = [m.E for m in TH] + X_ + [sl]
    LG = []
    for i in range(6):
        l_ = K.light("SPOT", (0, 0, 0), 40, ((1, .78, .42), (.50, 1, .74))[i % 2], .04, angle=40, blend=.6)
        l_.visible_glossy = False
        cp = V.lathe("tl9", [(.02, 0), (.05, .03), (.09, .12), (.08, .12)], R.GOLD(), None, n=30)
        LG.append((l_, cp))

    def anim(t, lt, u):
        for i, (o, (l_, cp)) in enumerate(zip(IT, LG)):
            an = 2 * PI * i / 6 + .28 * lt + .3
            k = ease(seg(u, .03 + .06 * i, .13 + .06 * i))
            p = Vector((1.45 * math.cos(an), 3.6 + 1.0 * math.sin(an), 1.55 + .06 * math.sin(2 * t + i)))
            o.location = p if k > 0 else Vector((0, 0, -60))
            o.scale = Vector((1, 1, 1)) * max(.001, k) * (.62 if 3 <= i < 5 else 1)
            o.rotation_euler = (.4 * t + i, .3 * t, .5 * t)
            l_.location = (p.x, p.y - .15, .25)
            l_.rotation_euler = (p - l_.location).to_track_quat("-Z", "Y").to_euler()
            l_.data.energy = 60 * k
            cp.location = (p.x, p.y - .15, .10)
        s = seg(u, .35, .5) * (1 - seg(u, .8, .95))
        zi(T, t, z, (.48, -.24, 1.02 + .20 * s, .2, .4 * s), (-.48, -.24, 1.02 + .20 * s, .2, .4 * s), 1, yaw=.4 * math.sin(.9 * t), pitch=-.05, tilt=.08 * s, brows=.8 * s, blink=lt - 1.4)
        dolly(u, (-.60, -.95, 1.05), (.50, -.80, 1.35), (0, 3.2, 1.12), (0, 3.2, 1.16), 22, (.05, -.05))
        return {}
    return anim
