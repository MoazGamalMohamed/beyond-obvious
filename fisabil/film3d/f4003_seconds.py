"""FILM 40, scene 3: three seconds.

Lines: 0 B I want this postman's file! who hired him? | 1 Z he left in September 1977! | 2 B and how was the start? calm? | 3 Z it nearly failed! his rocket stopped before its time! | 4 B good heavens! and who saved him? | 5 Z another engine above it! it pushed and pushed... until its fuel nearly ran out! | 6 B how much was left? an hour? a minute? | 7 Z three seconds... and a bit! | 8 B three?! I need more than that to sneeze!"""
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
    from post import Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "NASA"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_file)), dict(t0=w(1) - .3, f=live(s_launch)), dict(t0=w(2) - .3, f=live(s_calm)), dict(t0=w(3) - .3, f=live(s_stop)),
            dict(t0=w(4) - .3, f=live(s_fall)), dict(t0=w(5) - .3, f=live(s_push)), dict(t0=w(6) - .3, f=live(s_gauge)), dict(t0=w(7) - .3, f=live(s_drops)),
            dict(t0=w(8) - .3, f=live(s_sneeze))]


def sky(look="daw40", k=1.1):
    P.air(look, k, (0, 6, 2))


def clouds(z=-1.2, n=60, seed=2, box_=((-14, 14), (3, 34)), r=(1., 2.6)):
    s = S0.Smoke(n, (.86, .64, .38), seed, "s_cld")
    q = s.r
    s.set(np.column_stack([lerp(*box_[0], q[:, 0]), lerp(*box_[1], q[:, 1]), z + .7 * q[:, 2]]), lerp(*r, q[:, 3]))
    for o in s.O:
        o.scale = (o.scale.x * 1.5, o.scale.y * 1.2, o.scale.z * .55)
    return s


def s_file(S, T):
    """The personnel drawer: Burghi pulls it out... and pulls and pulls: it is as long as a train; he runs backwards along it on his wheel towards us; at its end, one thin brown folder with a horn on it."""
    st, LS = S0.office(1.05, y=6.0, seed=41, w=9., lamps=((-1.4, 3.4, 2.7), (1.5, 1.6, 2.7)))
    b = S0.burghi()
    D = K.empty("drw", (0, 0, 0))
    hb(S0.WALN(1), D, (0, 3, 0), (.30, 3., .015), bevel=0)
    for s in (-1, 1):
        hb(S0.WALN(0), D, (s * .30, 3, .15), (.015, 3., .15), bevel=.004)
    hb(S0.WALN(0), D, (0, 0, .16), (.34, .025, .19), bevel=.012)
    V.lathe("knb", [(0, 0), (.02, 0), (.02, .03), (.045, .05), (.045, .075), (0, .09)], O.BRASS(), D, n=40).rotation_euler = (PI / 2, 0, 0)
    q = np.random.default_rng(3).random((70, 3))
    for i in range(70):
        hb(S0.PAPER(int(3 * q[i, 0])), D, (.02 * q[i, 1], .12 + .082 * i, .20 + .02 * q[i, 2]), (.25, .006, .16), (.10 * (q[i, 1] - .5), 0, 0), 0)
    fd = K.empty("fdr", (0, 0, 0))
    hb(S0.PAPER(1), fd, (0, 0, 0), (.21, .012, .27), bevel=.006)
    K.tube("fdr", [(.06 * math.cos(a), -.018, .04 + .06 * math.sin(a)) for a in np.linspace(.4, 2 * PI, 18)] + [(.11, -.018, .02)], .012, S0.TOM(), fd)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .02, .62))
        y = lerp(5.6, 1.5, k)
        D.location = (.25, y, 1.02)
        up = ease(seg(u, .66, .80))
        bu(T, t, lt, b, lerp(-.02, -.42, up), y - .55 + .25 * up, lerp(PI * .80, .35, ease(seg(u, .55, .68))), z=.22, look=(.5, .3), wide=.8, brow=.6 * up, tilt=.10 * math.sin(11 * t) * (1 - up), arms=(1.2, 1.2 + .5 * up), blink=lt - 2.0)
        fd.location = (.20, y - .02 - .30 * up, 1.02 + .20 + .42 * up)
        fd.rotation_euler = (0, .1 * math.sin(3 * t) * up, -.15 * up)
        dolly(u, (1.9, .6, 1.95), (.55, -1.25, 1.75), (.1, 4.0, 1.1), (-.05, 1.6, 1.32), 23, (.08, -.03))
        return {}
    return anim


def s_launch(S, T):
    """September 1977: out of the reeds of a red lagoon at dawn; on two pillars of fire the rocket climbs past the camera, smoke rolls over the water, a heron goes the other way."""
    sky()
    K.light("SUN", (0, 0, 0), 2.2, (1, .62, .30), .03, (-.65, .55, -.32))
    ob = K.terrain("lag", mat("s_lag", (.16, .085, .030), .08, coat=1.), (70, 60), 160, lambda x, y: .018 * K.fbm(x * 1.1, y * 1.6, 2, 3))
    ob.location = (0, 26, 0)
    L.reeds(90, ((-3.6, 3.8), (2.2, 5.0)), -.1, 7)
    K.terrain("isl", mat("s_isl", (.085, .070, .030), .95), (9, 4), 60, lambda x, y: .35 - .10 * (x * x / 5 + y * y)).location = (0, 17, 0)
    for i in range(3):                                                # the tower of girders
        for s in (-1, 1):
            cyl(S0.TOM(), None, (1.6 + .35 * s, 17 + .35 * (i % 2), 3), .035, 6)
    for j in range(12):
        K.tube("gir", [(1.25, 17, .5 * j), (1.95, 17, .5 * j + .5)], .020, S0.TOM(), None)
        K.tube("gir", [(1.95, 17, .5 * j), (1.25, 17, .5 * j + .5)], .020, S0.TOM(), None)
    rk = S0.Rocket(1.15)
    sm = S0.Smoke(110, (.86, .60, .34), 3)
    hl = K.light("POINT", (0, 15, 1), 1, (1, .60, .22), 1.)
    hr = L.heron() if hasattr(L, "heron") else None

    def anim(t, lt, u):
        h = .45 * lt + .85 * lt * lt
        rk.E.location, rk.E.rotation_euler = (0, 17, .55 + h), (0, .012 * math.sin(6 * t), 0)
        rk.fire(t, 1.25)
        hl.location, hl.data.energy = (0, 15.4, .4 + h), 5200
        q = sm.r
        a = 2 * PI * q[:, 0]
        k = np.clip(lt * .55 + .75 - 1.1 * q[:, 1], 0, 3)
        col = q[:, 4] > .55
        P_ = np.column_stack([np.where(col, .30 * np.sin(9 * q[:, 1]), np.cos(a) * 3.8 * np.sqrt(k)), 17 + np.where(col, 0, np.sin(a) * 1.8 * np.sqrt(k)), np.where(col, (h - .6) * q[:, 1], .35 + .5 * k * q[:, 2])])
        sm.set(P_, np.where(k > 0, (.25 + .55 * q[:, 3]) * np.minimum(1, k * 1.6), 0))
        s = .05 * math.sin(43 * t) * (1 - .5 * u)
        cam((-1.2 + .4 * u, -.6, .55 + .3 * u + .4 * s), l3((.4, 17, 2.6), (.2, 17, 7.2), ease(seg(u, .15, 1))), 23, roll=.02 * math.sin(31 * t) * .4 - .05)
        return {}
    return anim


def s_calm(S, T):
    """Calm? On the very nose of the climbing rocket Burghi has spread a check blanket: a basket, a cup of tea; the wind takes the cap, the cup, the blanket; he keeps smiling."""
    sky(k=1.1)
    K.light("SUN", (0, 0, 0), 2.6, (1, .70, .40), .03, (-.6, .5, -.4))
    clouds(-3.6, 60, 5, ((-12, 12), (1, 34)), (1.2, 2.8))
    rk = S0.Rocket(1.9)
    b = S0.burghi()
    n = 26
    g = np.linspace(-1, 1, n)
    ms = (S0.TOM(), S0.CREAM())
    BL = []
    for c in range(2):
        BL.append(K.mesh("blk", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1) if ((i // 5) + (j // 5)) % 2 == c], ms[c], None))
    cp = K.empty("tcp", (0, 0, 0))
    V.lathe("tcp", [(0, 0), (.035, 0), (.060, .05), (.064, .085), (.058, .085), (.050, .03), (0, .012)], S0.CREAM(), cp, n=50)
    bk = K.empty("bsk", (0, 0, 0))
    V.lathe("bsk", [(0, 0), (.14, 0), (.17, .16), (.18, .17), (.155, .16), (.13, .02), (0, .02)], mat("s_bsk", (.50, .28, .090), .8, bump=1., bscale=30), bk, n=50, sy=.8)
    K.tube("bsk", [(-.165, 0, .15), (-.13, 0, .32), (0, 0, .38), (.13, 0, .32), (.165, 0, .15)], .012, mat("s_bsk", (.50, .28, .090), .8), bk)
    cpE = next(o for o in bpy.data.objects if o.name.startswith("pcp") and o.type == "EMPTY")
    z0 = cpE.location.copy()
    ST = [K.tube("stk", [(0, 0, -.6), (0, 0, .6)], .006, S0.CREAM(), None, [.1, 1]) for _ in range(20)]
    q = np.random.default_rng(6).random((20, 4))

    def anim(t, lt, u):
        j = .012 * math.sin(47 * t)
        rk.E.location = (0, 2.8, -9.25 + j)
        rk.fire(t, 1)
        top = 1.0 + j
        w_ = seg(u, .35, .95)
        for c, o in enumerate(BL):
            A.put(o, [(.62 * a, 2.62 + .52 * b_, top + .03 - .42 * (a * a + b_ * b_) * (.75 + .1 * math.sin(17 * t + 5 * a)) + .02 * math.sin(23 * t + 6 * b_ + 4 * a) + 2.2 * max(0, w_ - .7) * (1 + a)) for b_ in g for a in g])
        bu(T, t, lt, b, .05, 2.75, .05, z=top + .04, look=(.1, .1), wide=.4 + .6 * w_, brow=.5, tilt=.05 * math.sin(19 * t), arms=(.4, 1.25 + .1 * math.sin(21 * t)), blink=lt - 1.2)
        e = w_ * w_
        cp.location = (.42 + 2.2 * e, 2.42 - .6 * e, top + .42 - 2.5 * e + .02 * math.sin(31 * t))
        cp.rotation_euler = (3 * e, 5 * e, 0)
        bk.location = (-.48, 2.55, top - .10 + j)
        c_ = seg(u, .55, 1.)
        cpE.location = (z0.x + .8 * c_ * c_, z0.y, z0.z + .7 * c_)
        cpE.rotation_euler = (-.12 + 2 * c_, .07 + 3 * c_, 0)
        for i, o in enumerate(ST):
            o.location = (-2.2 + 4.4 * q[i, 0], 2.0 + 3.5 * q[i, 1], 3.6 - (13 * t * (.7 + .6 * q[i, 2]) + 5 * q[i, 3]) % 5)
        dolly(u, (-1.05, -.75, 1.05), (.35, -.45, 1.75), (0, 2.7, 1.5), (.05, 2.7, 1.72), 23, (-.10 + j, .08 + j))
        return {}
    return anim


def s_stop(S, T):
    """High over the clouds the long stage burns... coughs, twice, and is out: a puff, silence; the rocket leans a little, hangs; the smoke train behind it ends like a cut thread."""
    sky("amb40", 1.3)
    st = O.stars(600, 45, 60., .9, up=True)
    K.light("SUN", (0, 0, 0), 3.4, (1, .74, .44), .02, (-.65, .5, -.25))
    clouds(-3.4, 70, 8, ((-16, 16), (4, 44)), (1.4, 3.6))
    rk = S0.Rocket(.95)
    sm = S0.Smoke(60, (.74, .50, .28), 5)
    pf = R.puff(40, 8, (.30, .20, .11))

    def anim(t, lt, u):
        st(t)
        c = 1. if u < .38 else (.8 * (math.sin(38 * t) > .1) if u < .52 else (.5 * (math.sin(60 * t) > .6) if u < .60 else 0))
        rk.fire(t, 0, 1.6 * c)
        le = .42 + .30 * ease(seg(u, .60, 1.))
        h = lerp(0, 1.5, 1 - (1 - min(1, u / .75)) ** 2) - .35 * seg(u, .8, 1.) ** 2
        rk.E.location, rk.E.rotation_euler = (-1.0 + .75 * h, 8.0, -1.4 + h), (0, le, .3)
        q = sm.r
        k = q[:, 1] * 6
        ax = np.array((math.sin(.42), 0, math.cos(.42)))
        on = k + 5.5 * max(0, u - .55) * 2 > 1.2 * (u > .55)
        P_ = np.array(rk.E.location)[None] - ax[None] * (k + .3 + 2.2 * max(0, u - .56) * 3)[:, None] + .5 * (q[:, 2:] - .5) * (.3 + .25 * k[:, None])
        sm.set(P_, np.where(on, .10 + .10 * k, 0) * (.7 + .5 * q[:, 0]))
        pf((rk.E.location.x - .25, 7.8, rk.E.location.z - .25), seg(u, .60, .95), .9)
        dolly(u, (1.4, .2, .9), (.2, .9, .4), (-.6, 8, .2), (-.1, 8, 1.1), 27, (.08, -.05))
        return {}
    return anim


def s_fall(S, T):
    """Good heavens! Burghi hangs with both claws on the cold nozzle of the upper stage; below him, slowly turning, the empty stage sinks into the clouds; he looks down, up, at us."""
    sky("amb40", 1.25)
    K.light("SUN", (0, 0, 0), 3.0, (1, .76, .46), .02, (-.6, .55, -.35))
    keylight(1., (0, 2.6, 1.2))
    clouds(-7.0, 70, 9, ((-14, 14), (1, 34)), (1.4, 3.4))
    rk = S0.Rocket(1.7)
    b = S0.burghi()

    def anim(t, lt, u):
        rk.fire(t)
        rk.E.location = (0, 2.9, -2.75)
        s = .10 * math.sin(1.9 * t)
        rk.up.location = (0, 0, 2.9)
        k = seg(u, 0, 1)
        rk.core.location = (.5 * k, .6 * k, -1.35 - 2.2 * k * k)
        rk.core.rotation_euler = (.15 * k, .35 * k, .4 * k)
        bu(T, t, lt, b, s * .4, 2.62, .05, z=.55 + .02 * math.sin(9 * t), look=(.2 * math.sin(2 * t), -.9 if u < .35 else (.8 if u < .6 else 0)), wide=1.5, brow=.95, tilt=s, arms=(2.75, 2.75), blink=lt - 1.0)
        b.rotation_euler.y = s
        dolly(u, (-.95, -.10, 2.35), (.65, -.35, 1.05), (0, 2.6, 1.0), (0, 2.6, 1.42), 24, (-.10, .07))
        return {}
    return anim


def s_push(S, T):
    """The engine above it lights: a needle of gold fire out of the small nozzle; it pushes, and pushes; the Earth's bent edge sinks, stars come out; Burghi rides behind on it like a boy on a broom."""
    P.air("nit40", 1.1)
    st = O.stars(1100, 47, 70., 1.1)
    er = N_earth(8.5, (-1.5, 17, -8.6))
    K.light("SUN", (0, 0, 0), 3.6, (1, .84, .58), .01, (.6, .55, -.35))
    keylight(1., (0, 4.6, 1.))
    rk = S0.Rocket(1.0)
    b = S0.burghi()
    for o in O.under(rk.core):
        o.hide_render = True
    q = np.random.default_rng(5).random((40, 4))
    D = W.Dots(40, (1, .70, .30), 3., "s_spk")

    def anim(t, lt, u):
        st(t)
        er.rotation_euler.z = .05 * t
        k = ease(seg(lt, .1, .5))
        rk.fire(t, 0, 0, 1.5 * k * (1 + .15 * math.sin(3 * t)))
        x = lerp(-1.5, .85, ease(u))
        a = .95
        rk.up.parent = None
        rk.up.rotation_euler = (0, a + .02 * math.sin(19 * t), .15)
        rk.up.location = (x - .8, 4.6, .50 + .55 * u)
        c = rk.up.location
        bu(T, t, lt, b, c.x + .30, 4.42, -.5, z=c.z + .62 - .18, look=(.8, .4), wide=1.2, brow=.7, tilt=-.15, arms=(1.6 + .2 * math.sin(9 * t), .9), blink=lt - 1.4)
        b.rotation_euler.y = .45
        f = (1.6 * t + q[:, 0]) % 1
        d = np.array((-math.sin(a), 0, -math.cos(a)))
        D.set(np.array(c)[None] + d[None] * (.3 + 3.2 * f)[:, None] + (q[:, 1:] - .5) * .5 * f[:, None], .016 * k * (1 - f))
        dolly(u, (.9, .6, .4), (-.7, .2, 1.5), (-.6, 4.6, .95), (.15, 4.6, 1.72), 21, (.08, -.06))
        return {}
    return anim


def N_earth(r, loc):
    return G.earth(loc, r, air=False)


def s_gauge(S, T):
    """The gauge, as large as a town clock: the red needle trembles towards the last mark; Burghi has braced both wheels... his one wheel against the rim and pulls at the needle: an hour? a minute?"""
    P.air("amb40", .8)
    keylight(1.2, (0, 2.7, 1.2))
    K.terrain("pnl", mat("s_pnw", (.052, .13, .075), .5, bump=.3, bscale=30, coat=.4), (14, 10), 20, lambda x, y: 0).rotation_euler = (PI / 2, 0, 0)
    bpy.data.objects["pnl"].location = (0, 3.4, 1.4)
    g_ = K.empty("gau", (0, 3.25, 1.25))
    V.lathe("gau", [(0, 0), (1.28, 0), (1.30, .05), (1.40, .06), (1.42, .02), (1.42, -.10)], S0.CREAM(), g_, n=110).rotation_euler = (PI / 2, 0, 0)
    ring(O.BRASS(), g_, (0, -.06, 0), 1.36, .06, (PI / 2, 0, 0))
    for i in range(25):
        a = PI * (1.15 - 1.3 * i / 24)
        l_ = .16 if i % 6 == 0 else .08
        m = S0.TOM() if i < 4 else S0.INK()
        hb(m, g_, ((1.14 - l_ / 2) * math.cos(a), -.018, (1.14 - l_ / 2) * math.sin(a)), (l_ / 2, .006, .014 if i % 6 == 0 else .008), (0, -a, 0), 0)
    pm = K.empty("pmp", (0, -.012, -.55), g_)                         # a small fuel pump
    for x, z, w_, h_ in ((-.04, 0, .11, .17), (-.04, -.20, .15, .025)):
        hb(S0.INK(), pm, (x, 0, z), (w_, .006, h_), bevel=0)
    hb(S0.CREAM(), pm, (-.04, -.008, .07), (.07, .006, .055), bevel=0)
    K.tube("pmp", [(.07, 0, .12), (.15, 0, .06), (.16, 0, -.10), (.11, 0, -.12)], .014, S0.INK(), pm)
    nd = K.empty("ndl", (0, -.06, 0), g_)
    K.mesh("ndl", [(-.05, -.02, -.045), (-.05, -.02, .045), (1.0, -.02, 0), (0, -.05, 0)], [(0, 2, 3), (1, 3, 2), (0, 3, 1)], S0.TOM(), nd, smooth=False)
    V.lathe("ndl", [(0, 0), (.10, 0), (.09, .05), (0, .07)], O.BRASS(), nd, n=50).rotation_euler = (PI / 2, 0, 0)
    b = S0.burghi()

    def anim(t, lt, u):
        a = PI * (1.15 - 1.3 * lerp(.24, .030, ease(seg(u, 0, .9)))) + .012 * math.sin(37 * t)
        nd.rotation_euler.y = -a
        r_ = .74
        x, z = r_ * math.cos(a), 1.25 + r_ * math.sin(a)
        bu(T, t, lt, b, x + .50, 2.75, .50, z=z - .52, look=(-.8, .1), wide=1.3, brow=.9, tilt=-.18 - .03 * math.sin(23 * t), arms=(1.55, 1.75), blink=lt - 1.3)
        b.rotation_euler.y = .22
        dolly(u, (1.35, -1.35, .70), (-.35, -.70, 1.25), (.05, 3.0, 1.30), (-.30, 3.0, 1.12), 24, (.10, -.06))
        return {}
    return anim


def s_drops(S, T):
    """Inside the tank: a round hall of brass; on its floor a last puddle of gold; Ziad kneels... stands beside it with a teaspoon and lifts it out: one drop falls, two, three; a small one after them."""
    P.air("drk40", 1.)
    tk = V.lathe("tnk", [(0, 0), (1.2, .10), (2.4, .55), (2.9, 1.3), (3.0, 2.4), (3.0, 5), (2.4, 6)], mat("s_tnk", (.46, .28, .085), .38, metal=.8, bump=.2, bscale=14), None, n=130)
    tk.location = (0, 3.2, 0)
    for z in (1.5, 2.5, 3.5):
        ring(O.BRASS(), None, (0, 3.2, z), 2.96, .035)
    K.light("AREA", (-1.6, 1.4, 3.6), 240, (1, .82, .54), 1.6, (0, 3, .6)).visible_glossy = False
    K.light("AREA", (1.9, 4.6, 3.4), 130, (.70, 1, .70), 1.4, (0, 3, .8)).visible_glossy = False
    keylight(1.5, (0, 3.1, 1.0))
    pd = OK.grid(60, 60)
    g = np.linspace(-1, 1, 60)
    pu = K.mesh("pud", [(0, 0, 0)] * 3600, pd, mat("s_fue", (.86, .46, .050), .05, coat=1.), None)
    z = S0.ziad((.62, 3.55, .06), -.35)
    sp = K.empty("tsp", (0, 0, 0))
    K.tube("tsp", [(0, 0, 0), (.10, 0, .015), (.26, 0, .06), (.34, 0, .06)], .010, GOLD(), sp, [.8, .7, 1, 1.6])
    V.lathe("tsp", [(0, -.030), (.035, -.022), (.052, 0), (.048, 0), (.030, -.016), (0, -.022)], GOLD(), sp, n=40, sx=1.35).location = (-.05, 0, .006)
    DR = [ball(mat("s_fue", (.86, .46, .050), .05, coat=1.), None, (0, 0, -9), .03) for _ in range(4)]

    def anim(t, lt, u):
        T0 = [.62 + .50 * i for i in range(3)] + [2.25]
        tip = (-.05, 2.98, 1.12)
        hit = [q + math.sqrt(2 * .95 / 9.8) * 1.3 for q in T0]

        def h(x, y):
            r = math.hypot(x, y)
            s = .10 - .10 * r * r
            for q in hit:
                d = lt - q
                if d > 0:
                    s += .022 * math.exp(-3 * d) * math.cos(26 * r - 22 * d) * math.exp(-1.5 * r)
            return s
        A.put(pu, [(tip[0] + .95 * a * math.sqrt(1 - b_ * b_ / 2), tip[1] + .15 + .85 * b_ * math.sqrt(1 - a * a / 2), .055 + h(a * .95, b_ * .85)) for b_ in g for a in g])
        k = ease(seg(lt, 0, .4))
        sp.location = (tip[0] + .06, tip[1], tip[2] + .05 + .008 * math.sin(4 * t))
        sp.rotation_euler = (0, -.18, .35)
        zi(T, t, z, (.34, -.20, .95, .4, .3), (-.44, -.42, 1.12, .6, .3), k, yaw=-.30, pitch=.32 - .3 * seg(u, .75, .9), lean=.10, brows=.7, blink=lt - 1.9)
        for i, o in enumerate(DR):
            d = lt - T0[i]
            r_ = .030 if i < 3 else .016
            if d < 0:
                g_ = seg(d, -.4, 0)
                o.location, o.scale = (tip[0], tip[1], tip[2] + .03 - .02 * g_), (r_ * g_ + .0005,) * 3
                o.hide_render = i > 0 and lt < T0[i - 1]
            else:
                zz = tip[2] - .5 * 9.8 / 1.7 * d * d
                o.location, o.scale = (tip[0], tip[1], zz if zz > .16 else -9), (r_ * .9, r_ * .9, r_ * 1.3)
        dolly(u, (-1.25, .75, .75), (-.40, 1.15, .62), (.1, 3.1, .85), (.10, 3.1, .78), 25, (-.05, .04))
        return {}
    return anim


def s_sneeze(S, T):
    """Three? He counts them on his claw, a feather of dust sinks past his nose... ah... aah... the sneeze empties four rows of pigeonholes; it rains letters."""
    st, LS = S0.office(1.05, seed=45)
    C_, bl = S0.counter((0, 1.9, 0), 2.6)
    b = S0.burghi()
    LB = Letters(40, 9, .8)
    q = np.random.default_rng(4).random((40, 5))
    f_ = K.tube("fth", [(-.08, 0, 0), (0, 0, .02), (.09, 0, 0)], .018, U.SAFF(), None, [.2, 1.2, .1])
    tz = [w.t0 if hasattr(w, "t0") else 0 for w in ()]

    def anim(t, lt, u):
        st(t)
        d = u - .80
        a = seg(u, .45, .79)
        n_ = a * (1 + .25 * math.sin(16 * a))
        bang = max(0, 1 - abs(d - .02) / .06) if d > -.02 else 0
        bu(T, t, lt, b, 0, 2.5, 0, z=.24, look=(.1, .7 * a if d < 0 else 0), wide=.9 * (1 - bang), brow=.7, tilt=.04 * math.sin(30 * t) * a, nod=-.30 * n_ * (d < 0) + .45 * bang, arms=(.9, 1.7 - .3 * a), blink=(lt - .9) if d < -.02 or d > .10 else 0)
        f_.location = (.10 * math.sin(3 * t), 2.05, lerp(2.0, 1.34, seg(u, .1, .5)))
        f_.hide_render = d > 0

        def fly(i, tt):
            k = max(0, d) * 5.2 + (tt - t)
            x0, z0 = -2.6 + 5.2 * q[i, 0], 1.0 + 2.2 * q[i, 1]
            return (x0 + (x0 * .5 + 1.2 * (q[i, 3] - .5)) * k, 3.1 - 3.2 * k * q[i, 2], z0 + 1.6 * k - 1.3 * k * k + .1 * math.sin(6 * tt + i))
        LB.set(t, fly, 1. if d > 0 else .001)
        s = .05 * bang * math.sin(70 * t)
        dolly(u, (.75, -.65, 1.20), (-.35, -1.15 - .4 * max(0, d), 1.45), (.05, 2.4, 1.25), (0, 2.4, 1.38 + s), 24, (.05, -.05 + s))
        return {}
    return anim
