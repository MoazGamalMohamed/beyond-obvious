"""FILM 40, scene 5: a moon that cooks.

Lines: 0 Z he reached Jupiter... and photographed his moons! | 1 B moons? stones and dust! I want something strange! | 2 Z so they thought! until an engineer (she) saw something odd. | 3 B what did she see? say it! quickly! | 4 Z behind the moon... a crescent of smoke! | 5 B a moon that cooks?! who forgot the pot on the fire?! | 6 Z a volcano! the first live volcano we saw outside the Earth! | 7 B and how far does its smoke reach? | 8 Z 270 kilometres... above the moon!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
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
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "NASA"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_family)), dict(t0=w(1) - .3, f=live(s_yawn)), dict(t0=w(2) - .3, f=live(s_desk)), dict(t0=w(3) - .3, f=live(s_shake)),
            dict(t0=w(4) - .3, f=live(s_crescent)), dict(t0=w(5) - .3, f=live(s_pot)), dict(t0=w(6) - .3, f=live(s_volcano)), dict(t0=w(7) - .3, f=live(s_tape)),
            dict(t0=w(8) - .3, f=live(s_tall))]


def plume(n=900, col=(1, .46, .10), es=.45, name="s_plm", seed=5):
    """An umbrella of grains: every grain flies up and falls back; set(centre, height, t, up vector angle)."""
    n *= 3
    d = W.Dots(n, col, es, name)
    g = np.random.default_rng(seed)
    a, v, f, s_ = g.uniform(0, 6.283, n), g.uniform(.35, 1, n) ** .5, g.random(n), g.uniform(.5, 1, n)

    def set_(c, h, t, tilt=0., r=.012, k=1.):
        q = (f + .28 * t) % 1
        z = 4 * q * (1 - q) * h * (.75 + .25 * s_)
        x = 1.05 * h * v * (q ** .8)
        X, Y, Z_ = x * np.cos(a), x * np.sin(a), z - .10 * h * q
        X, Z_ = X * math.cos(tilt) + Z_ * math.sin(tilt), -X * math.sin(tilt) + Z_ * math.cos(tilt)
        d.set(np.stack([c[0] + X, c[1] + Y, c[2] + Z_], 1), .50 * k * r * (.6 + s_) * (.7 + .8 * q))
    return set_


def s_family(S, T):
    """The giant as a father at the back; his moons run past the postman's nose like children; he turns the head and clicks: each click a flash."""
    st = S0.night(1000, 63)
    S0.sunlight((-.6, .72, -.22))
    J = S0.planet("jup", 6.0, (3.6, 15, .8), 560, 280, seed=7)
    J.rotation_euler = (.15, .08, 0)
    MO = [S0.planet("io", .55, (0, 0, 0), 240, 120, seed=3)]
    for i, (r_, c, c2) in enumerate(((.40, (.72, .62, .42), (.42, .20, .07)), (.72, (.36, .27, .16), (.62, .52, .36)), (.64, (.15, .10, .055), (.50, .38, .20)))):
        e = K.empty("mon", (0, 0, 0))
        ball(mat("s_mo%d" % i, c, .9, bump=.6, bscale=7, col2=c2, cscale=3), e, (0, 0, 0), r_)
        MO.append(e)
    keylight(1.3, (-1.1, 3.4, 1.1))
    v = Postman(True)
    fl = K.light("POINT", (0, 1.6, 1.8), 1, (1, .92, .7), .2)

    def anim(t, lt, u):
        st(t)
        J.rotation_euler.z = .10 * t
        v.E.location, v.E.rotation_euler = (-1.25 + .1 * u, 3.4, .10 + .06 * math.sin(2.2 * t)), (0, .04 * math.sin(3 * t), .12)
        for i, o in enumerate(MO):
            a = -2.6 + 1.05 * (lt * 1.15 - .62 * i)
            o.location = (1.2 + 3.6 * math.sin(a + 1.2) * 1.15, 6.6 - 1.6 * math.cos(a + 1.2), .55 + .55 * i - .25 * i * i * .5 + .12 * math.sin(4 * t + i))
            o.rotation_euler = (0, 0, 1.5 * t)
        k = (lt * 1.5) % 1
        fl.data.energy = 130 * max(0, 1 - k * 7) * (lt > .8)
        v.pose(t, go=5 * t, look=(.75 + .25 * math.sin(4 * t), .25), wide=.9, brow=.6, blink=9 if k > .15 else .0, smile=1.5)
        dolly(u, (-2.1, -1.0, 1.55), (.35, -1.2, 1.05), (-.1, 4, 1.35), (.35, 4, 1.35), 22, (-.07, .05))
        return {}
    return anim


def s_yawn(S, T):
    """Burghi in a deck chair on a small grey stone moon with one hole, juggling three dull stones; he lets them all fall and yawns; the stone moon rolls away under him."""
    st = S0.night(900, 64)
    S0.sunlight((-.5, .75, -.45), 3.2)
    keylight(.9, (0, 2.7, 1.2))
    m = mat("s_dul", (.30, .27, .20), .95, bump=1., bscale=4, col2=(.16, .14, .10), cscale=2)
    MN = K.empty("mon", (0, 3.0, -1.25))
    R.rock((0, 0, 0), (1.7, 1.7, 1.7), 21, (.32, .28, .20), (.17, .14, .10), MN)
    g = np.random.default_rng(3)
    for i in range(16):
        d = g.normal(size=3)
        d /= np.linalg.norm(d)
        e = ring(m, MN, tuple(1.66 * d), .10 + .14 * g.random(), .035)
        e.rotation_euler = Vector(d).to_track_quat("Z", "Y").to_euler()
    b = S0.burghi()
    J_ = [R.rock((0, 0, 0), (.10, .09, .085), 30 + i, (.36, .32, .24), (.20, .17, .12), K.empty("jst", (0, 0, 0))) for i in range(3)]
    H_ = [o.parent if o.parent else o for o in J_]

    def anim(t, lt, u):
        st(t)
        dr = seg(u, .50, .58)
        MN.rotation_euler = (0, .35 * t + 1.2 * seg(u, .7, 1), 0)
        wob = .05 * math.sin(4 * t) + .22 * math.sin(9 * t) * seg(u, .75, .9)
        ya = math.sin(PI * seg(u, .56, .84))
        for i, e in enumerate(H_):
            q = (1.3 * lt + i / 3) % 1
            x, z = .46 * math.cos(PI * q), 1.18 + .78 * math.sin(PI * q)
            e.location = (x, 2.15, lerp(z, -1.5, ease(dr)) if dr > 0 else z)
            e.rotation_euler = (3 * t, 5 * t, i)
        bu(T, t, lt, b, .0, 2.75, 0, z=.38, look=(.5 * math.sin(8 * t) * (1 - dr), .5 * (1 - dr) - .2), wide=.4 - .5 * ya, brow=-.3 + .9 * ya, tilt=wob, nod=-.22 * ya, arms=(1.1 + .3 * math.sin(8 * t) * (1 - dr) + .9 * ya, 1.1 - .3 * math.sin(8 * t) * (1 - dr) + .2 * ya), blink=lt - 9)
        dolly(u, (.95, -.55, .75), (-.35, -1.0, 1.45), (0, 2.7, 1.0), (0, 2.7, 1.15), 23, (.10, -.07))
        return {}
    return anim


def bigphoto(par, w=1.5, h=1.05, frame=True):
    """A night-black print pinned on a stand: returns its empty (faces -y)."""
    E = K.empty("pho", (0, 0, 0), par)
    if frame:
        hb(S0.CREAM(), E, (0, .02, 0), (w / 2 + .06, .012, h / 2 + .06), bevel=.006)
    hb(mat("s_phb", (.012, .022, .018), .4), E, (0, 0, 0), (w / 2, .012, h / 2), bevel=0)
    return E


def s_desk(S, T):
    """A dark room in 1979, one desk lamp: an engineer in a dressing of paper strips leans over the photo; her finger stops; she takes off her glasses, puts them on again."""
    M.people()
    P.air("arc40", .7)
    U.planks(-2, 5, 5., 0)
    hb(mat("s_hwl", (.11, .17, .10), .8), None, (0, 4.4, 1.6), (4, .05, 1.7), bevel=0)
    for i in range(7):
        for j in range(3):
            hb(S0.PAPER((i + j) % 3), None, (-1.9 + .62 * i + .05 * (j % 2), 4.32, 1.35 + .55 * j), (.24, .006, .20), (0, .05 * math.sin(3 * i + j), 0), .002)
            ball(U.SAFF(), None, (-1.9 + .62 * i + .05 * (j % 2), 4.30, 1.51 + .55 * j), .018)
    hb(S0.WALN(1), None, (0, 2.15, .86), (1.25, .45, .03), bevel=.01)
    for s in (-1, 1):
        hb(S0.WALN(0), None, (s * 1.0, 2.15, .43), (.18, .38, .41), bevel=.01)
    S0.lamp((-.62, 2.0, 2.05), 120, 1.2)
    keylight(.75, (0, 2.6, 1.3))
    CO.KINDS["engin"] = dict(skin=(.58, .34, .20), cloth=(.62, .30, .045), pants=(.09, .15, .10), hair=(.075, .035, .018), w=.92, h=1.06)
    L_ = folk("engin", (.10, 2.80, .30), 0)
    h_ = mat("s_ehr", (.075, .035, .018), .5, bump=.5, bscale=26)
    for q in (-1, 1):
        ball(h_, L_.H, (q * .215, .07, .10), (.075, .11, .20))
    ball(h_, L_.H, (0, .17, .20), (.20, .11, .28))
    GLS = K.empty("gls", (0, 0, 0), L_.H)
    for q in (-1, 1):
        ring(GOLD(), GLS, (q * .085, -.250, .165), .062, .008, (PI / 2, 0, 0))
    K.tube("gls", [(-.028, -.255, .170), (0, -.262, .178), (.028, -.255, .170)], .006, GOLD(), GLS)
    PH = bigphoto(None, .92, .60)
    PH.location, PH.rotation_euler = (.10, 1.98, .97), (-1.22, 0, 0)
    e = K.empty("mnp", (.05, -.016, -.02), PH)
    ball(mat("s_mnp", (.74, .44, .10), .8, bump=.5, bscale=8), e, (0, 0, 0), (.15, .010, .15))
    cr = K.tube("crs", [(-.18 + .15 * math.cos(a) * .55, -.022, .09 + .13 * math.sin(a)) for a in np.linspace(.75 * PI - .6, .75 * PI + 1.6, 16)], .012, glow("s_crs", (1, .70, .30), 1.1), PH, [.1] + [.8, 1, 1.2, 1.4, 1.5, 1.6, 1.6, 1.6, 1.6, 1.5, 1.4, 1.2, 1] + [.7, .1])
    MG = K.empty("mgn", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .105, .013)
    K.tube("mgn", [(.10, .03, 0), (.20, .06, .02), (.30, .09, .04)], .017, S0.WALN(1), MG)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .46))
        dbl = math.sin(PI * seg(u, .62, .84))
        f = (lerp(.50, -.10, k) + .02 * math.sin(5 * t) * (1 - k), lerp(1.80, 1.98, k), lerp(1.03, 1.11, k))
        MG.location, MG.rotation_euler = f, (.30, .1 * math.sin(3 * t), 0)
        L_.pose(t, look=(-.2, -.6), wide=.7 + .7 * seg(u, .46, .52), brow=.3 + .7 * seg(u, .46, .52), blink=lt - 1.1, talk=.35 * seg(u, .5, .55))
        GLS.location = (0, -.05 * dbl, .19 * dbl)
        dolly(u, (.75, .15, 1.85), (-.45, .35, 1.75), (.1, 2.6, 1.25), (.05, 2.4, 1.30), 25, (.07, -.05))
        return {}
    return anim


def s_shake(S, T):
    """Burghi shakes Ziad by the shoulders so hard that his scarf flies; stars, moon and picture shake with them."""
    st, LS = S0.office(1.2, seed=57, window=(-1.2, 1.2))
    b = S0.burghi()
    z = S0.ziad((.48, 2.5, 0), -.5)
    keylight(1., (0, 2.4, 1.3))
    r_ = [glow("s_dz", (1, .72, .26), 1.1)]
    SS = [G.starfish(r_[0], None, .06) if hasattr(G, "starfish") else ball(r_[0], None, (0, 0, 0), .035) for i in range(5)]

    def anim(t, lt, u):
        st(t)
        a = .11 * math.sin(17 * t) * (.4 + .6 * seg(u, .05, .3)) * (1 - seg(u, .82, .92))
        z.location, z.rotation_euler = (.48 + .4 * a, 2.5, 0), (0, a, -.5)
        zi(T, t, z, (.42 + a, -.10, .92 - a, .1, .4), (-.42 + a, -.10, .92 + a, .1, .4), 1, yaw=.5 * math.sin(17 * t + .6) * .5, tilt=.18 * math.sin(17 * t + 1.), brows=.8, blink=lt - .4)
        bu(T, t, lt, b, -.42 + .4 * a, 2.28, .75, z=.24 + .03 * abs(math.sin(8.5 * t)), look=(.8, .3), wide=1.3, brow=.9, tilt=.6 * a, arms=(1.45 + a, 1.45 - a), blink=9)
        for i, o in enumerate(SS):
            q = 5 * t + 2 * PI * i / 5
            o.location = (.48 + a * 2 + .32 * math.cos(q), 2.5 + .26 * math.sin(q), 1.98 + .04 * math.sin(3 * q))
            for p in O.under(o):
                p.hide_render = u < .55
        dolly(u, (-.75, -.35, 1.05), (.55, -.30, 1.55), (.02, 2.4, 1.15), (.08, 2.4, 1.32), 25, (-.08, .06))
        return {}
    return anim


def s_crescent(S, T):
    """The picture comes alive: a dark yellow ball, only its rim lit; behind the rim a second thin crescent wakes, pale gold; the small postman in front holds his breath."""
    st = S0.night(1200, 65, look="drk40")
    S0.sunlight((.86, -.36, .22), 5., (1, .86, .60))
    K.light("AREA", (-3, -1, 3), 60, (.60, 1, .70), 2., (0, 6, 1))
    I_ = S0.planet("io", 2.1, (.55, 8, 1.2), 520, 260, seed=9)
    pl = plume(1500, (1, .46, .10), .45)
    keylight(.5, (-1.6, 4.2, .4))
    v = Postman(True, s=.62)
    halo = K.mesh("hal", [(0, 0, 0)] * (24 * 14), OK.grid(24, 14), glow("s_hal", (1, .52, .12), .7), None)

    def anim(t, lt, u):
        st(t)
        I_.rotation_euler.z = .05 * t
        k = ease(seg(u, .18, .72))
        h = 1.15 * k + .001
        a0 = -.70
        c = (.55 + 2.05 * math.sin(a0), 8.7, 1.2 + 2.05 * math.cos(a0))
        pl(c, h, t, a0, .012, k)
        V_ = []
        for j in range(14):
            for i in range(24):
                q, w_ = -1 + 2 * i / 23, j / 13
                X, Z_ = 1.12 * h * q, h * (1.02 - .75 * q * q) * (1 - .10 * w_ * (1 - q * q))
                V_.append((c[0] + X * math.cos(a0) + Z_ * math.sin(a0), c[1] + .10, c[2] - X * math.sin(a0) + Z_ * math.cos(a0)))
        A.put(halo, V_)
        halo.hide_render = k < .02
        v.E.location, v.E.rotation_euler = (-1.75 + .25 * u, 4.2, -.10 + .05 * math.sin(2 * t)), (0, 0, .35)
        v.pose(t, go=2 * t, look=(.6, .7), wide=.6 + .8 * k, brow=.4 + .6 * k, blink=lt - .9, smile=-.3 + k, dish=(-.2 * k, 0))
        dolly(u, (.6, -1.5, .5), (-.55, -.7, 1.15), (.1, 7, 1.15), (-.35, 7, 1.7), 24, (.07, -.05))
        return {}
    return anim


def s_pot(S, T):
    """What Burghi sees: the moon IS a pot on a gas flame in space, the lid jumps and rattles, sauce runs over; he arrives with oven gloves and an apron, waving a ladle."""
    st = S0.night(900, 66)
    S0.sunlight((-.6, .72, -.35), 3.)
    keylight(1.2, (0, 2.9, 1.1))
    PT = K.empty("pot", (.62, 3.0, .30))
    import copy
    I_ = S0.planet("io", .82, (0, 0, .55), 300, 150, seed=9)
    I_.parent = PT
    I_.scale.z = .74
    LD = K.empty("lid", (0, 0, 1.02), PT)
    V.lathe("lid", [(0, .14), (.20, .13), (.44, .06), (.58, 0), (.60, -.02), (.57, -.03), (.42, .03), (0, .10)], TOM(), LD, n=90)
    ball(GOLD(), LD, (0, 0, .19), .065)
    ring(O.BRASS(), PT, (0, 0, 1.0), .555, .030)
    for s in (-1, 1):
        K.tube("hnd", [(s * .74, 0, .70), (s * .98, 0, .78), (s * .98, 0, .58), (s * .78, 0, .50)], .035, O.BRASS(), PT)
    FL_ = [K.tube("flm", [(0, 0, 0)] * 6, .055, glow("s_fl%d" % (i % 2), ((1, .30, .05), (1, .55, .12))[i % 2], 2.2), PT, [1, 1.3, 1.1, .8, .45, .05]) for i in range(14)]
    ring(IRON(), PT, (0, 0, -.32), .46, .045)
    sm = S0.Smoke(26, (.80, .62, .34), 3, "s_pts")
    b = S0.burghi()
    for s in (0,):
        pass
    AP = hb(U.SAFF(), None, (0, 0, 0), (.20, .012, .20), bevel=.01)
    LA = K.empty("lad", (0, 0, 0))
    cyl(O.BRASS(), LA, (0, 0, .28), .014, .56)
    V.lathe("lad", [(0, -.09), (.07, -.06), (.095, 0), (.085, 0), (.06, -.05), (0, -.075)], O.BRASS(), LA, n=40)

    def anim(t, lt, u):
        st(t)
        PT.rotation_euler = (0, .02 * math.sin(23 * t), .15 * math.sin(t))
        q = abs(math.sin(9 * t))
        LD.location.z, LD.rotation_euler = 1.04 + .20 * q * (.5 + .5 * math.sin(2.1 * t) ** 2), (.12 * math.sin(13 * t) * q, .20 * math.sin(11 * t) * q, 0)
        for i, o in enumerate(FL_):
            a = 2 * PI * i / 14
            l_ = .24 + .10 * math.sin(15 * t + 2.1 * i)
            A.pts(o, [((.44 + .03 * j) * math.cos(a), (.44 + .03 * j) * math.sin(a), -.28 + l_ * j / 5 + .0) for j in range(6)])
        n = 26
        P_, R_ = [], []
        for i in range(n):
            f = (i / n + .5 * t) % 1
            a = 2.4 * i
            P_.append((.62 + (.55 + .5 * f) * math.cos(a), 3.0 + (.45 + .4 * f) * math.sin(a), 1.36 + 1.0 * f))
            R_.append(.02 + .16 * f * (1 - f) * 2.4)
        sm.set(np.array(P_), np.array(R_))
        x = lerp(-1.9, -.72, ease(seg(u, 0, .28)))
        w_ = .5 * math.sin(10 * t)
        bu(T, t, lt, b, x, 2.45, .45, z=.22, look=(.8, .3), wide=1.3, brow=.95, tilt=.10 * math.sin(10 * t), arms=(1.9 + .3 * w_, 1.2), blink=lt - 1.3)
        AP.location, AP.rotation_euler = (x + .13, 2.19, .62), (0, 0, .45)
        LA.location, LA.rotation_euler = (x - .43, 2.25, 1.22 + .10 * w_), (.3, -.35 + .5 * w_, 0)
        dolly(u, (-.95, -1.0, 1.75), (.40, -1.05, 1.0), (.0, 2.8, 1.10), (.05, 2.8, 1.10), 22, (-.09, .06))
        return {}
    return anim


def s_volcano(S, T):
    """On the ground of Io: a yellow plain, a black lake of glowing lava, the fountain shoots up and opens to an umbrella as high as the sky; the giant hangs behind it; the postman cycles across the sky and waves."""
    st = S0.night(900, 67)
    S0.sunlight((.55, .60, -.40), 3.4)
    J = S0.planet("jup", 7., (-7., 24, 7.0), 460, 230)
    J.rotation_euler = (.2, .3, .6)
    g = np.random.default_rng(6)

    def hgt(x, y):
        d = math.hypot(x - .5, y - 7.5)
        return .12 * math.sin(1.3 * x) * math.cos(1.1 * y) + .9 * math.exp(-((d - 1.9) / .75) ** 2) - .15 * (d < 1.2) + .05 * math.sin(5 * x + 3 * y)
    K.terrain("iog", mat("s_iog", (.72, .50, .10), .95, bump=.8, bscale=5, col2=(.62, .23, .035), cscale=1.1), (26, 26), 150, hgt).location = (0, 8, -.2)
    for i in range(24):
        x, y = g.uniform(-5, 5), g.uniform(2.5, 14)
        if math.hypot(x - .5, y - 7.5) > 2.6:
            s = g.uniform(.06, .28)
            R.rock((x, y, hgt(x, y - 0) - .2), (s, s, s * .8), 40 + i, (.30, .20, .08), (.12, .07, .03), None)
    LV = ball(glow("s_lav", (1, .26, .005), .6), None, (.5, 7.5, .22), (1.25, 1.25, .05))
    lg = K.light("POINT", (.5, 7.3, 1.2), 120, (1, .42, .04), .8)
    jet = plume(900, (1, .26, .005), .5, "s_jet", 7)
    um = plume(2200, (1, .46, .10), .45, "s_umb", 8)
    v = Postman(True, s=.42)
    keylight(.8, (0, 4, 1.5))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .04, .40))
        jet((.5, 7.5, .2), 1.6 * k + .01, 2 * t, 0, .030, k)
        um((.5, 7.5, .2), 4.2 * k + .01, .8 * t, .05, .026, k)
        lg.data.energy = 120 * (.8 + .2 * math.sin(11 * t))
        w_ = .15 * math.sin(9 * t)
        v.E.location, v.E.rotation_euler = (lerp(-2.6, -1.0, u), 4.5, 1.75 + .08 * math.sin(2 * t)), (0, -.10, .1)
        v.pose(t, go=6 * t, look=(.7, .3), wide=1.1, brow=.9, blink=lt - 1.2, smile=1.6, hands=((.32, -.22, .99), (.30, -.15, 1.70 + w_)))
        dolly(u, (.9, -.9, .45), (-.35, -1.4, 1.15), (.2, 7, 1.2), (.0, 7, 2.05), 20, (-.08, .05))
        return {}
    return anim


def s_tape(S, T):
    """Burghi on the rim of the moon with a tape measure: he pulls it up along the plume, it goes higher and higher, he hangs on its hook and is carried off."""
    st = S0.night(900, 68)
    S0.sunlight((-.55, .70, -.42), 3.2)
    keylight(1.1, (0, 3., 1.4))
    I_ = S0.planet("io", 5.5, (0, 5.2, -5.35), 520, 260, seed=9)
    I_.rotation_euler = (.6, .3, 0)
    um = plume(1300, (1, .46, .10), .45, "s_umb", 8)
    TP = K.mesh("tap", [(0, 0, 0)] * 40, OK.grid(2, 20), U.SAFF(), None)
    MK = [hb(S0.INK(), None, (0, 0, -9), (.05 if i % 5 else .09, .003, .006), bevel=0) for i in range(60)]
    DR = K.empty("drm", (-.62, 2.55, .32))
    cyl(TOM(), DR, (0, 0, 0), .20, .13, (PI / 2, 0, 0), 60, .02)
    cyl(GOLD(), DR, (0, -.07, 0), .06, .03, (PI / 2, 0, 0), 40, .005)
    cr = K.empty("crk", (0, -.09, 0), DR)
    K.tube("crk", [(0, 0, 0), (.13, 0, 0), (.13, -.07, 0)], .014, O.BRASS(), cr)
    b = S0.burghi()

    def anim(t, lt, u):
        st(t)
        um((1.1, 4.4, -.05), 3.4, t, 0, .020, 1)
        top = lerp(1.5, 4.4, ease(u) ** 1.3)
        A.put(TP, [(-.42 + s * .10 + .02 * math.sin(3 * t + j * .4), 2.50, lerp(.32, top, j / 19)) for j in range(20) for s in (-1, 1)])
        for i, o in enumerate(MK):
            z = .4 + (i * .10 + 0 * t) + (top * 3 % .10)
            o.location = (-.46 + .02 * math.sin(3 * t + (z - .32) / (top - .32) * 7.6), 2.490, z if z < top - .02 else -9)
        cr.rotation_euler.y = 14 * t
        z_ = top - 1.62
        bu(T, t, lt, b, .02 + .05 * math.sin(3 * t), 2.55, -.25, z=max(.18, z_), look=(-.2, .9), wide=1.2, brow=.9, tilt=.10 * math.sin(4 * t), arms=(2.75, 1.5 + .5 * math.sin(7 * t) * (z_ > .2)), blink=lt - 1.1)
        dolly(u, (1.0, -.95, .55), (-.55, -1.05, .85), (.1, 2.9, 1.05), (.0, 2.9, 2.05), 21, (.09, -.06))
        return {}
    return anim


def s_tall(S, T):
    """The moon like a ball in the hand of Ziad, the umbrella opens on it, larger and larger; Ziad puts a real umbrella beside it: the plume is larger; grains rain on his hair."""
    st, LS = S0.office(1.1, seed=58, window=(-1.6, 1.0))
    I_ = S0.planet("io", .40, (.42, 2.05, 1.12), 300, 150, seed=9)
    um = plume(1500, (1, .46, .10), .45, "s_umb", 8)
    z = S0.ziad((-.50, 2.45, 0), .25)
    keylight(1., (-.3, 2.4, 1.3))
    lg = K.light("POINT", (.42, 1.9, 1.9), 14, (1, .6, .25), .2)
    gr = W.Dots(140, (1, .66, .26), .5, "s_grr")
    g = np.random.default_rng(4).random((140, 4))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .06, .62))
        I_.location.z = 1.12 + .02 * math.sin(2 * t)
        I_.rotation_euler.z = .4 * t
        um((.42, 2.05, 1.50 + .02 * math.sin(2 * t)), .10 + .60 * k, t, 0, .008, 1)
        f = (g[:, 0] + .55 * t) % 1
        gr.set(np.stack([-.45 + 1.7 * g[:, 1], 1.9 + .7 * g[:, 2], 2.55 - 2.3 * f], 1), .009 * (.5 + g[:, 3]) * (k > .6))
        zi(T, t, z, (.44, -.52, .80, 1.2, .9), (-.34 - .1 * k, -.32, 1.05 + .45 * k, 1.0, .9), ease(seg(lt, 0, .4)), yaw=.35, pitch=-.10 * k, brows=.4 + .5 * k, blink=lt - 1.4)
        dolly(u, (-.70, -.35, 1.05), (.45, -.55, 1.62), (.02, 2.3, 1.35), (.02, 2.3, 1.48), 24, (-.05, .05))
        return {}
    return anim
