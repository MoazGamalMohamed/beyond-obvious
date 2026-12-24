"""FILM 31, scene 5: the guest who cannot lie, New Year's Day 1995.

Lines: 0 B who is this guest? he has one eye! | 1 Z this is a laser; it hangs under a platform in the North Sea | 2 B and what does he do there? | 3 Z he looks at the water and measures every wave | 4 B does he like to exaggerate? | 5 Z he does not know how; he is a machine | 6 B and on what day was this? | 7 Z on the first of January 1995 | 8 B the holiday! who works on a holiday? | 9 Z he alone... and the storm"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_rope)), dict(t0=w(1) - .3, f=live(s_rig)), dict(t0=g(1, .60), f=live(s_under)), dict(t0=w(2) - .3, f=live(s_what)),
            dict(t0=w(3) - .3, f=live(s_measure)), dict(t0=w(4) - .3, f=live(s_angler)), dict(t0=w(5) - .3, f=live(s_never)), dict(t0=w(6) - .3, f=live(s_day)),
            dict(t0=w(7) - .3, f=live(s_first)), dict(t0=w(8) - .3, f=live(s_party)), dict(t0=w(9) - .3, f=live(s_alone))]


def s_rope(S, T):
    """The guest comes down on a rope: a steel head, one round eye. Burghi shines a lantern into it; the eye shines back; both blink."""
    c = U.Cafe("stage", .75)
    x = U.laser(None, (.42, 1.62, 3.3), 1.5, beam=False)
    K.tube("rp1", [(.42, 1.62, 0), (.42, 1.62, 4)], .014, U.SAFF()).parent = x.E
    bpy.data.objects["rp1"].location = (-.28, -1.08, 0)
    b = U.burghi()
    l = U.Lantern((0, 0, 0), .8, 16, None, .1)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(lt, .1, 1.5))
        x.E.location.z = lerp(3.6, 2.05, k) + .02 * math.sin(3 * t)
        x.E.rotation_euler.y = .12 * math.exp(-.5 * lt) * math.sin(2.6 * lt)
        x.set(t, (-.7 * k, .2), 1. if (lt % 2.1) < .13 else 0., tilt=-1.15, yaw=-.55)
        l.E.location = (-.02, 1.28, 1.35 + .02 * math.sin(4 * t))
        l.E.rotation_euler.y = .1 * math.sin(3 * t)
        bu(T, t, lt, b, -.48, 1.68, .45, look=(.8, lerp(.9, .5, k)), wide=.4 + .5 * k, brow=-.4, tilt=.10 * math.sin(1.7 * t), arms=(1.3, 2.2), blink=lt - 2.2)
        dolly(u, (-.75, -1.15, 1.10), (.30, -.65, 1.40), (0, 1.65, 1.45), (.02, 1.65, 1.38), 21, (.05, -.05))
        return {}
    return anim


def s_rig(S, T):
    """A laser under a platform in the North Sea: rust red steel legs in a green grey sea, lamps in the haze, a fine orange line under the deck down to the water."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (-6, 120), (220, 190), 0., 0, pw=1.8)
    r = U.Rig((1.0, 20, .4), 1.15)
    K.light("AREA", (-9, 6, 12), 2600, (1, .84, .60), 4., (1, 20, 5)).visible_glossy = False
    rn = U.rain(420, ((-9, 9), (-1, 18), (-1, 12)))
    bt = Z.Boat(.9, False)

    def anim(t, lt, u):
        o.set(t, 1.15)
        rn(t)
        r.L.set(t, length=4.6)
        o.ride(bt.E, -4.6, 15, .5, .8, .05)
        dolly(u, (-7.5, -2.5, 2.4), (-4.0, 1.5, 4.0), (.2, 20, 4.4), (1.0, 20, 4.9), 21, (.07, -.04))
        return {}
    return anim


def s_under(S, T):
    """Down along the leg: the camera flies in under the deck; between the cross beams hangs the small steel head and stares straight down."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (-6, 90), (200, 170), 0., 0, pw=1.6)
    r = U.Rig((0, 8, 0), 1.)
    K.light("AREA", (-3, 2, 4), 200, (1, .80, .52), 1.5, (0, 7, 4.6)).visible_glossy = False

    def anim(t, lt, u):
        o.set(t, 1.0)
        r.L.set(t, (.3 * math.sin(2 * t), 0), 1. if (lt % 1.9) < .12 else 0., length=4.2)
        dolly(u, (-4.4, .6, 2.2), (-.85, 4.75, 3.85), (-.5, 7.5, 4.0), (0, 6.8, 4.42), 21, (-.10, .05))
        return {}
    return anim


def s_what(S, T):
    """What does he do there? Burghi in a small boat right under the eye, holds his hat on; the orange point runs over his hat, he tries to catch it."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-30, 30), (-5, 80), (200, 170), 0., 0, pw=1.6)
    r = U.Rig((0, 7.5, 0), 1.15)
    K.light("AREA", (-3, -.5, 4), 170, (1, .82, .56), 1.5, (0, 4.6, 1.2)).visible_glossy = False
    bt = Z.Boat(1.0, False)
    b = U.burghi()
    d = ball(U.glow("r_lzd", (1, .28, .04), 6.), None, s=(.035, .035, .012))

    def anim(t, lt, u):
        o.set(t, .55)
        x, y = -.15 + .15 * math.sin(.8 * t), 4.4
        o.ride(bt.E, x, y, .12, .5, .02)
        r.L.set(t, length=3.2)
        h = o.at(x, y)
        a = 2.4 * lt
        d.location = (x - .30 + .20 * math.cos(a), y - .18 + .14 * math.sin(a), h + 1.58 + .03 * math.cos(2 * a))
        bu(T, t, lt, b, x - .30, y - .05, .15, z=h + .30, look=(.5 * math.cos(a), .9), wide=.6, brow=-.3, tilt=.12 * math.cos(a), nod=-.12, arms=(2.5 + .3 * math.sin(a), 2.5 + .3 * math.cos(a)), blink=lt - .8)
        dolly(u, (1.4, .8, 1.0), (-.55, 1.0, 1.5), (-.15, 4.6, 1.45), (-.2, 4.6, 1.55), 21, (.06, -.06))
        return {}
    return anim


def s_measure(S, T):
    """He looks at the water and measures every wave: close, the waves run through under the orange line; on the right a drum with paper turns and a pen draws the same waves."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-30, 30), (-5, 80), (210, 180), -.4, 0, pw=1.6)
    x = U.laser(None, (-.85, 3.4, 3.1), 1.35)
    K.light("AREA", (-2.4, -1.8, 3.4), 130, (1, .82, .56), 1.3, (0, 2.6, 1.4)).visible_glossy = False
    e = K.empty("drm", (.85, 1.9, 1.25))
    pm = K.pbr("r_ppg", (.80, .70, .50), .95)
    cyl(pm, e, r=.40, h=.95, n=100, bevel=0)
    for q in (-1, 1):
        cyl(O.BRASS(), e, (0, 0, q * .49), .42, .035, n=80)
    K.tube("drm", [(.85, 1.9, .70), (.85, 1.9, -.6)], .05, U.IRON())
    K.light("AREA", (2.6, -1.6, 1.6), 70, (1, .88, .66), 1.4, (.85, 1.9, 1.1)).visible_glossy = False
    n = 200
    ink = K.mesh("ink", np.zeros((n * 2, 3)), OK.grid(n, 2), U.TERRA(), None, smooth=False)
    pen = K.empty("pen", (0, 0, 0))
    K.tube("pen", [(0, 0, 0), (-.10, -.06, .05), (-.62, -.10, .30)], .014, O.BRASS(), pen)

    def anim(t, lt, u):
        o.set(t, .95)
        h = o.at(-.85, 3.4)
        x.set(t, (.1 * math.sin(3 * t), 0), length=(3.1 - h) / 1.35 - .55)
        e.rotation_euler.z = -.45 * t
        s = np.linspace(0, 1, n)
        ts = t - 6.5 * s
        z = np.array([.38 * math.sin(1.15 * a + .3) + .16 * math.sin(2.2 * a + 1.7) for a in ts]) * .55
        a = -PI / 2 - .30 + 1.9 * s
        r = .404
        P_ = [np.stack([.85 + r * np.cos(a), 1.9 + r * np.sin(a), 1.25 + z + w], -1) for w in (-.011, .011)]
        A.put(ink, np.concatenate(P_))
        pen.location = (.85 + r * math.cos(a[0]), 1.9 + r * math.sin(a[0]), 1.25 + float(z[0]))
        dolly(u, (-.65, -1.25, 1.25), (.15, -.95, 1.55), (-.05, 2.5, 1.35), (.05, 2.5, 1.35), 21, (-.05, .05))
        return {}
    return anim


def s_angler(S, T):
    """Does he like to exaggerate? Burghi shows how anglers do it: a tiny fish between two claws, then arms wider and wider, and behind him its shadow on the sailcloth grows into a monster."""
    c = U.Cafe("stage", .75)
    b = U.burghi()
    f = U.Fish(.30, (0, 0, 0), base=False)
    m = K.pbr("r_shw", (.10, .022, .006), .95)
    n = 60
    th = np.linspace(0, 2 * PI, n)
    sx = np.where(np.cos(th) > -.75, .62 * np.cos(th), .62 * np.cos(th))
    sh = K.mesh("shw", [(a, 0, .30 * math.sin(q) * (1 + .15 * math.cos(q))) for a, q in zip(sx, th)] + [(.56, 0, 0), (.98, 0, .30), (.88, 0, 0), (.98, 0, -.30)], [tuple(range(n)), (n, n + 1, n + 2, n + 3)], m, None, smooth=False)
    te = K.mesh("sht", [(-.60 + .06 * i, 0, -.06 + (.05 if i % 2 else 0)) for i in range(7)] + [(-.24, 0, -.10), (-.60, 0, -.10)], [tuple(range(9))], K.pbr("r_sh2", (.60, .42, .22), .95), sh, smooth=False)
    te.location.y = -.01
    ey = ball(K.pbr("r_sh2", (.60, .42, .22), .95), sh, (-.32, -.01, .10), (.05, .01, .05))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .25, .80))
        f.E.location = (.03, 1.28, 1.02 + .02 * math.sin(5 * t))
        f.set(t, .8)
        q = lerp(.35, 1.75, k)
        sh.location, sh.scale = (.30, 2.62, lerp(1.30, 1.75, k)), (q, 1, q)
        sh.rotation_euler.y = .06 * math.sin(2 * t)
        ey.scale.z = .05 * (1 if (lt % 1.6) > .12 else .1)
        bu(T, t, lt, b, .02, 1.70, 0, look=(0, -.6 + 1.0 * k), wide=.3 + .6 * k, brow=.8, tilt=.05 * math.sin(4 * t), arms=(1.55 + .8 * k, 1.55 + .8 * k), blink=lt - .5)
        dolly(u, (-.55, -.65, 1.25), (.20, -1.55, 1.35), (0, 1.7, 1.12), (.08, 1.9, 1.32), 21, (.04, -.04))
        return {}
    return anim


def s_never(S, T):
    """He does not know how, he is a machine: Ziad has a ruler in front of the eye; the eye goes from one end to the other, tick, tick, and nods."""
    c = U.Cafe("window", .85)
    x = U.laser(None, (.55, 1.55, 2.02), 1.45, beam=False)
    z = U.ziad((-.42, 1.70, 0), .30)
    r = K.empty("rul", (0, 0, 0))
    box(U.SAFF(), r, size=(.95, .012, .085), bevel=.004)
    for i in range(19):
        box(O.INK(), r, (-.45 + .05 * i, -.008, .026 if i % 5 else .018), (.004, .004, .024 if i % 5 else .042), bevel=0)

    def anim(t, lt, u):
        c.set(t)
        q = math.floor(3.2 * lt) + ease(min(1., 2.6 * ((3.2 * lt) % 1)))
        v = 2 * abs((q / 6) % 2 - 1) - 1
        x.set(t, (.95 * v, -.35), 1. if (lt % 1.7) < .11 else 0., tilt=-1.0 + .10 * math.sin(6.4 * PI * lt / 2) * (lt > 2), yaw=-.15)
        zi(T, t, z, (.50, -.46, 1.12, .1, .3), RR, 1, yaw=.28, pitch=.05, brows=.3, blink=lt - 1.3)
        r.location, r.rotation_euler = (.42, 1.12, 1.16), (0, .02 * math.sin(2 * t), .04)
        dolly(u, (.75, -.85, 1.35), (-.05, -.75, 1.45), (.08, 1.6, 1.30), (.10, 1.6, 1.32), 21, (-.05, .05))
        return {}
    return anim


def s_day(S, T):
    """And on what day was this? Burghi tears leaves off a calendar as thick as a brick; they fly past the lens."""
    c = U.Cafe("stage", .9)
    b = U.burghi()
    e = K.empty("cal", (.48, 1.62, 1.12))
    box(O.WOOD(1), e, (0, .05, .05), (.60, .05, .78), bevel=.02)
    pg = K.pbr("r_ppg", (.80, .70, .50), .95)
    box(pg, e, (0, -.02, -.02), (.50, .12, .56), bevel=.004)
    box(U.TERRA(), e, (0, -.085, .21), (.50, .012, .13), bevel=0)
    for i in range(20):
        box(U.TEAL(), e, (-.18 + .09 * (i % 5), -.083, .09 - .09 * (i // 5)), (.045, .008, .045), bevel=0)
    PG = []
    for i in range(18):
        o = box(pg, None, (0, -9, 0), (.50, .003, .54), bevel=0)
        box(U.TERRA(), o, (0, -.8, .39), (1.99, .8, .24), bevel=0)
        PG.append(o)
    q = np.random.default_rng(7).random((18, 4))

    def anim(t, lt, u):
        c.set(t)
        for i, o in enumerate(PG):
            k = (lt - .22 * i) / 1.2
            if 0 < k < 1.6:
                o.location = (.48 + 2.6 * (.35 + q[i, 0]) * k * (1 if i % 4 else -1.1), 1.52 - 1.9 * k, 1.12 + 2.3 * (q[i, 1] + .15) * k - .3 * k * k)
                o.rotation_euler = (2.2 * k * q[i, 2], 3 * k * (q[i, 3] - .5), 2 * k * (q[i, 0] - .5))
            else:
                o.location = (0, -30, 0)
        bu(T, t, lt, b, -.34, 1.72, .35, look=(.8, .0), wide=.4, brow=.6, tilt=.05 * math.sin(14 * lt), arms=(1.4, 1.85 + .4 * abs(math.sin(11 * lt))), blink=lt - 1.)
        dolly(u, (-.65, -1.05, 1.30), (.25, -.90, 1.20), (.05, 1.65, 1.08), (.08, 1.65, 1.08), 21, (.05, -.05))
        return {}
    return anim


def s_first(S, T):
    """The first of January 1995: above the black sea at the platform one single rocket goes up from the deck, a small golden shower, and falls into the storm."""
    P.air("har31", .8)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (-6, 120), (210, 180), 0., 0, pw=1.8)
    r = U.Rig((1.2, 19, .4), 1.1)
    K.light("AREA", (-9, 4, 12), 1500, (.70, .92, .90), 4., (1, 19, 5)).visible_glossy = False
    D = W.Dots(420, (1, .60, .14), 4., "roc")
    q = np.random.default_rng(5).random((420, 4))
    l = K.light("POINT", (1.2, 16, 14), 0, (1, .66, .24), 1.)
    U.number("1995", 2.1, U.GOLD(), None, (-4.3, 17, 6.4), ext=.14)

    def anim(t, lt, u):
        o.set(t, 1.1)
        r.L.set(t, length=5.2)
        k = seg(u, .12, .42)
        h = lt * (1 - .42 / max(u, 1e-3))
        p = np.array([1.2 + .5 * k, 17.5, 8. + 5.2 * ease(k)])
        if h <= 0:
            j = q[:, 0] * .10
            D.set(np.column_stack([p[0] - 3 * j * .3 + .04 * q[:, 1], np.full(420, p[1]), p[2] - 9 * j * (k > 0)]), .030 * (k > 0) * (1 - 9 * j))
        else:
            a, c_ = 2 * PI * q[:, 0], 2 * q[:, 1] - 1
            v = 3.4 * (.6 + .4 * q[:, 2]) * (1 - math.exp(-1.5 * h)) / 1.5 * 1.5
            s = np.sqrt(1 - c_ * c_)
            D.set(np.column_stack([p[0] + v * s * np.cos(a), p[1] + v * s * np.sin(a), 13.2 + v * c_ - .55 * h * h]), .075 * np.exp(-.55 * h) * (.4 + q[:, 3]) * (np.sin(30 * t + 40 * q[:, 3]) > -.5))
        l.data.energy = 9000 * (math.exp(-1.3 * h) if h > 0 else 0)
        dolly(u, (-3.4, -1.5, 2.2), (-2.4, .5, 2.8), (-.8, 18, 5.6), (-.4, 18, 7.6), 20, (-.04, .05))
        return {}
    return anim


def s_party(S, T):
    """The holiday! Who works on a holiday? Burghi in a paper cone hat, streamers round him, with a slice of cake, on a sofa between two sleeping guests."""
    c = U.Cafe("stage", 1.)
    b = U.burghi()
    sw = bpy.data.objects["swr"]
    cn = K.empty("cnh", (0, .02, .56), bpy.data.objects["b_head"])
    V.lathe("cnh", [(.17, 0), (.0, .42)], U.TEAL(), cn, n=50)
    ball(U.SAFF(), cn, (0, 0, .43), .045)
    m = K.pbr("r_sof", (.30, .11, .03), .85, bump=.5, bscale=40)
    box(m, None, (0, 1.85, .28), (2.5, .85, .40), bevel=.10)
    box(m, None, (0, 2.25, .70), (2.5, .28, .85), bevel=.12)
    for q in (-1, 1):
        box(m, None, (q * 1.25, 1.80, .48), (.28, .9, .55), bevel=.10)
    F_ = [folk("mason", (-.76, 1.80, .30), .12, .78), folk("clerk2", (.78, 1.80, .30), -.12, .78)]
    st = []
    cols = (U.SAFF(), U.TERRA(), U.TEAL(), U.CREAM())
    for i in range(14):
        a = np.linspace(0, 1, 60)
        o = K.tube("srp", [(-2 + .3 * i + .10 * math.sin(26 * q + i), 1.0 + .13 * (i % 5), 3.1 - (1.3 + .5 * (i % 3)) * q) for q in a], .008, cols[i % 4])
        st.append(o)
    pl = P.plate((.30, 1.22, .78), .13)
    ck = K.mesh("cke", [(0, -.11, 0), (.10, .08, 0), (-.10, .08, 0), (0, -.11, .12), (.10, .08, .12), (-.10, .08, .12)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], K.pbr("r_cke", (.72, .42, .12), .8, bump=.6, bscale=40), None, smooth=False)
    ck.location = (.30, 1.22, .80)

    def anim(t, lt, u):
        c.set(t)
        sw.location.z = .300
        for i, f in enumerate(F_):
            f.pose(t + i, nod=.35 + .05 * math.sin(1.6 * t + i), tilt=(.35, -.35)[i], a=(.20, -.26, .60), b=(-.20, -.26, .60), blink=.09, talk=.25 * max(0, math.sin(1.6 * t + i)))
        for i, o in enumerate(st):
            o.rotation_euler.y = .03 * math.sin(1.3 * t + i)
        bu(T, t, lt, b, .02, 1.62, .0, z=.22 + .02 * math.sin(3 * t), look=(.7 * math.sin(1.5 * lt), .0), wide=.4, brow=.7, tilt=.06 * math.sin(3 * t), arms=(1.9, 1.6), blink=lt - .7)
        pl.location.z = .78 + .01 * math.sin(3 * t)
        dolly(u, (.65, -1.15, 1.45), (-.25, -.95, 1.25), (0, 1.7, 1.12), (0, 1.7, 1.10), 21, (-.05, .05))
        return {}
    return anim


def s_alone(S, T):
    """He alone, and the storm: a shot from the wave tops up: the small eye under the huge dark deck, rain, a lightning far off; it blinks and goes on looking."""
    P.air("sto31", .7)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (-6, 90), (210, 180), 0., 0, pw=1.6)
    r = U.Rig((0, 8.5, .6), 1.1)
    rn = U.rain(500, ((-5, 5), (.5, 9), (-1, 8)), slant=.6)
    fl = U.lightning((-14, 40, 16), 1.)
    K.light("AREA", (-2.6, 3, 3.2), 90, (1, .78, .50), 1.2, (0, 7.2, 5)).visible_glossy = False

    def anim(t, lt, u):
        o.set(t, 1.25 + .3 * u)
        rn(t, .8)
        r.L.set(t, (.2 * math.sin(1.4 * t), .1), 1. if (lt % 1.8) < .13 else 0., length=4.6)
        h = lt - 1.1
        fl(math.exp(-6 * h) * (1 if math.sin(50 * h) > -.3 else .2) if h > 0 else 0)
        dolly(u, (1.9, 2.1, 1.55), (.55, 3.9, 2.5), (.2, 7.4, 4.2), (0, 7.3, 4.75), 19, (.10, -.05))
        return {}
    return anim
