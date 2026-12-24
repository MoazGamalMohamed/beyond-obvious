"""FILM 31, scene 9: two hours without an engine (2001, two ships far in the south).

Lines: 0 Z and in 2001, in the far south, two ships | 1 B I see beautiful windows | 2 Z a thirty metre wave broke them! | 3 B again?! who sells them this glass? | 4 Z in one of them the engine stopped, two whole hours! | 5 B in the middle of the storm?! | 6 Z then the engine came back, and the people went home | 7 B give the engine a fish!"""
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
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "ESA"), (2, 2, "ESA"), (4, 4, "ESA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_two)), dict(t0=g(0, .55), f=live(s_second)), dict(t0=w(1) - .3, f=live(s_windows)), dict(t0=w(2) - .3, f=live(s_thirty)),
            dict(t0=g(2, .56), f=live(s_crash)), dict(t0=w(3) - .3, f=live(s_seller)), dict(t0=w(4) - .3, f=live(s_engine)), dict(t0=g(4, .56), f=live(s_twohours)),
            dict(t0=w(5) - .3, f=live(s_adrift)), dict(t0=w(6) - .3, f=live(s_wakes)), dict(t0=g(6, .52), f=live(s_home)), dict(t0=w(7) - .3, f=live(s_fishfor))]


def icebergs(n=4, seed=3, y=(16, 46), x=(-16, 16)):
    q = np.random.default_rng(seed).random((n, 6))
    m = K.pbr("r_ice", (.40, .62, .62), .35, bump=.8, bscale=5, sss=.4, coat=.4, col2=(.62, .74, .70), cscale=1.2)
    for i in range(n):
        g = np.linspace(-1, 1, 46)
        X_, Y_ = np.meshgrid(g, g)
        r = np.maximum(np.abs(X_), np.abs(Y_))
        h = (1.1 + .7 * q[i, 0]) * np.clip((1 - r) * 5, 0, 1) * (1 + .30 * np.sin(3 * X_ + 6 * q[i, 1]) + .22 * np.sin(5 * Y_ + 5 * q[i, 2])) - .3
        s = 1.6 + 1.6 * q[i, 3]
        xx = x[0] + (x[1] - x[0]) * (i + .5 * q[i, 4]) / n
        K.mesh("ibg", np.stack([xx + s * X_, y[0] + (y[1] - y[0]) * q[i, 5] + s * Y_, s * .8 * h], -1).reshape(-1, 3), OK.grid(46, 46), m, None)


def s_two(S, T):
    """In the far south: the globe from below, the white land of the south in the middle; two little lights creep along the edge of the ice."""
    P.air("spc31", 1.)
    e = G.earth((0, 5, 1.1), 1.75, clouds=.35)
    O.stars(500, big=2.6)(0)
    K.light("SUN", (-6, -6, 5), 2.6, (1, .84, .60), .03, (0, 4, 1))
    B4 = [ball(glow("r_ldt%d" % i, ((1, .50, .12), (1, .72, .28))[i], 7.), None, s=(.030,) * 3) for i in range(2)]


    def anim(t, lt, u):
        G.aim(e, lerp(-75, -48, ease(u)), lerp(-28, -62, ease(u)))
        M = e.rotation_euler.to_matrix()
        for i, b in enumerate(B4):
            d = M @ G.unit((-62, -40)[i] + 5 * u, (-56, -53)[i])
            b.location = (1.775 * d[0], 5 + 1.775 * d[1], 1.1 + 1.775 * d[2])
            b.scale = (.030 * (1 + .35 * math.sin(6 * t + 2 * i)),) * 3
        dolly(u, (-.9, -2.4, 1.9), (.25, -.6, 1.25), (0, 5, 1.1), (.05, 5, 1.1), 22, (-.08, .06))
        return {}
    return anim


def s_second(S, T):
    """Two ships: a white liner with a rust band, behind her a second one with a blue band, between blue green icebergs in grey swells."""
    P.air("sto31", 1.3)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (-6, 110), (210, 180), 0., 0, pw=1.7)
    icebergs(6, 3, (24, 44), (-20, 18))
    a, b = U.liner((0, 0, 0), .62, 0, 0), U.liner((0, 0, 0), .62, 0, 1)
    K.light("AREA", (-8, 3, 9), 1900, (1, .82, .56), 4., (0, 13, 1)).visible_glossy = False

    def anim(t, lt, u):
        o.set(t, .8)
        o.ride(a, lerp(-1.6, -.4, u), 10.5, -.18, .40, .30)
        o.ride(b, lerp(2.4, 3.4, u), 17.5, -.12, .40, .35)
        dolly(u, (-4.4, .8, 1.4), (-2.6, 1.2, 2.4), (-.2, 12, 1.7), (.9, 12, 1.6), 21, (.07, -.05))
        return {}
    return anim


def bridge(k=1., look="sto31", pane=True, w=3.4):
    """The bridge of a ship from the inside: a slanted row of windows, a wooden wheel desk, brass levers; the sea outside. Returns (ocean, panes, wheel)."""
    P.air(look, 1.)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (4., 110), (190, 180), -4.2, 0, pw=1.7)
    m = U.WHITE()
    box(m, None, (0, 3.1, .45), (2 * w, .12, .92), bevel=.01)
    box(m, None, (0, 3.1, 2.55), (2 * w, .16, .50), bevel=.01)
    box(K.pbr("r_dkb", (.16, .070, .022), .5, coat=.5, bump=.3, bscale=14), None, (0, 1.0, -.05), (2 * w, 4.4, .10), bevel=0)
    n = 7
    pw_ = 2 * w / n
    for i in range(n + 1):
        box(m, None, (-w + pw_ * i, 3.1, 1.6), (.11, .14, 1.46), bevel=.01)

    PN = []


    box(m, None, (0, .9, 2.86), (2 * w + .2, 4.6, .12), bevel=0)
    for q in (-1, 1):
        box(m, None, (q * (w + .05), .9, 1.4), (.12, 4.6, 2.9), bevel=0)
    box(O.WOOD(1), None, (0, 2.25, .42), (1.5, .50, .86), bevel=.03)
    wl = K.empty("whl", (0, 1.93, 1.10))
    ring(O.WOOD(0), wl, r=.30, w=.030, rot=(PI / 2, 0, 0))
    for i in range(8):
        a = PI / 4 * i
        K.tube("whl", [(0, 0, 0), (.41 * math.cos(a), 0, .41 * math.sin(a))], .016, O.WOOD(1), wl)
    cyl(O.BRASS(), wl, r=.055, h=.08, rot=(PI / 2, 0, 0))
    for i, x in enumerate((-.55, .55)):
        cyl(O.BRASS(), None, (x, 2.15, .93), .10, .16)
        K.tube("lvr", [(x, 2.15, 1.0), (x + .06, 2.05, 1.26)], .014, O.BRASS())
        ball(U.TERRA(), None, (x + .06, 2.05, 1.28), .034)
    K.light("AREA", (-1.6, -.9, 2.7), 62 * k, (1, .78, .48), 1.1, (0, 2., 1.1)).visible_glossy = False
    K.light("AREA", (0, 4.2, 2.6), 90 * k, (.60, .95, .85), 2., (0, 1.6, 1.)).visible_glossy = False
    return o, PN, wl


def s_windows(S, T):
    """I see beautiful windows: on the bridge; Burghi polishes the pane with a cloth and admires himself; behind it the sea grows."""
    o, _, wl = bridge()
    b = U.burghi()
    r = ball(U.SAFF(), None, s=(.09, .03, .075))

    def anim(t, lt, u):
        o.set(t, 1.6)
        wl.rotation_euler.y = .4 * math.sin(.9 * t)
        a = 5.5 * t
        r.location = (-.62 + .16 * math.cos(a), 2.98, 1.62 + .14 * math.sin(a))
        bu(T, t, lt, b, -1.05, 2.45, 2.35, z=.10, look=(.4, .4), wide=.3, brow=.7, tilt=.07 * math.sin(2 * t), arms=(1.5, 2.3 + .2 * math.sin(a)), blink=lt - .7)
        dolly(u, (.95, -.65, 1.35), (.25, -.35, 1.62), (-.35, 2.8, 1.35), (-.50, 2.8, 1.45), 20, (.06, -.05))
        return {}
    return anim


def s_thirty(S, T):
    """A thirty metre wave: over the bow of the liner; the ship climbs a slope as steep as a roof; the crest above her, white; tiny lit windows."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-60, 60), (-6, 100), (240, 230), 0., 1000, pw=1.6)
    l = U.liner((0, 0, 0), .56, 0, 0)
    K.light("AREA", (-10, 4, 13), 3600, (1, .84, .58), 5., (0, 18, 4)).visible_glossy = False
    K.light("AREA", (5, 46, 14), 6500, (.55, 1, .72), 7., (0, 24, 7)).visible_glossy = False

    def anim(t, lt, u):
        o.set(t, .9, (lerp(8.5, 11.5, u), lerp(31, 25, u), 4.0, 11., .5), .6, 1.1)
        x, y = .4, 15.5
        o.ride(l, x, y, 1.15, .0, .1)
        l.rotation_euler = (.10 * math.sin(2 * t), -lerp(.10, .52, ease(u)), 1.15)
        l.location.z += .5 * ease(u)
        dolly(u, (-5.0, -1.2, 1.8), (-3.6, .4, 1.4), (.4, 17, 3.6), (.6, 17, 5.0), 19, (-.10, .08))
        return {}
    return anim


def s_crash(S, T):
    """Broke them! From the inside: water and bright splinters burst through the front windows; Burghi with an open umbrella in front of it."""
    o, _, wl = bridge(1.1)
    b = U.burghi()
    f = [U.spray(260, 21 + i) for i in range(5)]
    q = np.random.default_rng(9).random((70, 6))
    SH = [K.mesh("shd", [(0, 0, .09 * a), (.08 * b_, 0, -.05), (-.07, 0, -.04 * c_)], [(0, 1, 2)], K.pbr("r_shd", (.45, .72, .66), .05, coat=1.), None, smooth=False) for a, b_, c_ in q[:, :3] + .5]
    um = K.empty("umb", (0, 0, 0))
    n = 8
    V.lathe("umb", [(.0, .30), (.18, .27), (.36, .17), (.48, .0), (.475, -.01), (.35, .15), (.0, .28)], U.TERRA(), um, n=8)
    K.tube("umb", [(0, 0, .30), (0, 0, -.55)], .012, O.WOOD(0), um)

    def anim(t, lt, u):
        o.set(t, 1.6)
        d = lt / max(u, 1e-3)
        h = lt - .10 * d
        for i, w in enumerate(f):
            x = -2.6 + 1.3 * i
            w((h - .05 * i) if h > .05 * i else 0, (x, 2.95, 1.45), 2.4, 2.6, (-.2 * x, -4.6), .036)
        for o_, k in zip(SH, q):
            if h > 0:
                o_.location = (5.6 * (k[0] - .5) * (1 + .4 * h), 3.0 - (2.4 + 3 * k[1]) * h, 1.3 + .7 * k[2] + 2.2 * k[3] * h - 4.9 * h * h * .55)
                o_.rotation_euler = (9 * h * k[4], 8 * h * k[5], 7 * h * k[0])
            else:
                o_.location = (0, -30, 0)
        wl.rotation_euler.y = 2.6 * max(0, h)
        k = ease(seg(u, .10, .30))
        s = .02 * math.sin(31 * t)
        bu(T, t, lt, b, -.35, 1.15 - .35 * k, PI - .35 + .5 * k, look=(0, .3), wide=1., brow=-1, tilt=-.12 * k + s, arms=(2.0, 2.2), blink=9, shake=.8)
        um.location, um.rotation_euler = (-.15, 1.32 - .35 * k, 1.35), (-1.05 - .15 * k, .10, 0)
        cam((lerp(.75, .15, u) + s, lerp(-1.55, -1.75, u), 1.30 - s), (-.15, 2., 1.25), 19, roll=lerp(-.05, .12, u) + s)
        return {}
    return anim


def s_seller(S, T):
    """Who sells them this glass? A travelling glass man with a tray on his back, panes of all sizes; Burghi taps one with a claw: clink; it breaks; the man shrugs."""
    P.air("har31", 1.15)
    U.Ocean(U.GLASSW(0), (-24, 24), (2.8, 70), (120, 110), -.35, 0).set(0, .4)
    U.planks(-3, 2.7, 5)
    U.Lantern((-1.35, 2.2, 2.25), 1.2, 16)
    K.light("AREA", (-2.4, -1.9, 3.1), 120, (1, .76, .42), 1.2, (0, 1.6, 1.)).visible_glossy = False
    f = folk("clerk1", (.55, 1.75, 0), -.30, 1.)
    b = U.burghi()
    bx = K.empty("trg", (.72, 2.15, 1.05))
    box(O.WOOD(1), bx, (0, 0, -.35), (1.10, .30, .06), bevel=.01)
    for s in (-1, 1):
        box(O.WOOD(1), bx, (s * .54, 0, 0), (.05, .30, .75), bevel=.01)
    gm = K.pbr("r_shd", (.45, .72, .66), .05, coat=1.)
    for i, (x, w, h) in enumerate(((-.30, .40, .70), (.02, .34, .95), (.32, .36, .60))):
        box(gm, bx, (x, .04 - .05 * i, -.32 + h / 2), (w, .012, h), (.06, 0, .04 * i), bevel=0)
    p = K.empty("pne", (.05, 1.28, 1.02))
    q = np.random.default_rng(4)
    C = [(-.20, -.26), (.20, -.26), (.20, .26), (-.20, .26)]
    c0 = (.03, .05)
    ed = [(-.20, -.26), (.0, -.26), (.20, -.26), (.20, .0), (.20, .26), (.02, .26), (-.20, .26), (-.20, .02)]
    PC = []
    for i in range(8):
        a, d = ed[i], ed[(i + 1) % 8]
        g = (np.array(a) + d + c0) / 3
        o = K.mesh("pne", [(v[0] - g[0], 0, v[1] - g[1]) for v in (a, d, c0)], [(0, 1, 2)], gm, p, smooth=False)
        PC.append((o, g, q.random(3)))

    def anim(t, lt, u):
        h = max(0, lt - .42 * lt / max(u, 1e-3))
        for o, g, r in PC:
            zz = g[1] - 4.9 * h * h
            o.location = (g[0] + .25 * (r[0] - .5) * h, -.4 * r[1] * h, max(-1.0, zz))
            o.rotation_euler = (min(1.45, 3 * h * (1 + r[2])), 4 * min(h, .45) * (r[1] - .5), 0)
        k = ease(seg(u, .55, .75))
        f.pose(t, look=(-.7, .1 - .5 * seg(u, .42, .5)), wide=.5 * k, brow=.6, tilt=.16 * k, a=(.26 + .22 * k, -.34, .98 + .12 * k), b=(-.30 - .12 * k, -.34, .98 + .12 * k), blink=lt - 1.4)
        tp = max(0, math.sin(PI * seg(u, .28, .46)))
        bu(T, t, lt, b, -.62, 1.55, .75, look=(.9, .1), wide=.3 + .6 * k, brow=-.8 + 1.2 * k, tilt=.05, arms=(1.3, 1.6 + .5 * tp), blink=lt - .4)
        dolly(u, (-.75, -1.25, 1.35), (.25, -1.05, 1.15), (.0, 1.6, 1.10), (.05, 1.6, 1.05), 21, (.05, -.05))
        return {}
    return anim


def engine(k=1.):
    """The heart of the ship: six brass and steel cylinders in a row, rods, a big flywheel, pipes, a round pressure eye. Returns (set(t, speed phase), eyes, lamp)."""
    K.world((.022, .020, .016), 1)
    box(K.pbr("r_egf", (.10, .080, .055), .6, bump=.6, bscale=30, coat=.4), None, (0, 3, -.05), (14, 10, .10), bevel=0)
    for i in range(10):
        box((U.NAVY(), U.IRON())[i % 2], None, (-6 + 1.32 * i, 5.4, 2.), (1.30, .12, 4.4), bevel=.03)
    box(U.TEAL(), None, (0, 3.4, .45), (4.6, 1.2, .90), bevel=.06)
    PS = []
    for i in range(5):
        x = -1.75 + .80 * i
        cyl(U.STEEL(), None, (x, 3.4, 1.25), .30, .75, bevel=.03)
        ring(O.BRASS(), None, (x, 3.4, 1.60), .305, .03)
        ring(O.BRASS(), None, (x, 3.4, .95), .305, .03)
        p = K.empty("pst", (x, 3.4, 1.75))
        cyl(O.BRASS(), p, (0, 0, .05), .10, .55)
        ball(U.TERRA(), p, (0, 0, .36), .13)
        PS.append(p)
    fw = K.empty("fwl", (2.55, 3.05, 1.15))
    ring(U.TERRA(), fw, r=.80, w=.10, rot=(PI / 2, 0, 0))
    for i in range(6):
        a = PI / 3 * i
        K.tube("fwl", [(0, 0, 0), (.78 * math.cos(a), 0, .78 * math.sin(a))], .045, U.SAFF(), fw)
    cyl(O.BRASS(), fw, r=.15, h=.3, rot=(PI / 2, 0, 0))
    for z, r, m in ((2.7, .09, O.BRASS()), (3.0, .07, U.STEEL()), (2.45, .05, U.SAFF())):
        K.tube("ppe", [(-6, 4.9, z), (6, 4.9, z)], r, m)
    E = []
    for q in (-1, 1):
        y = K.empty("ege", (q * .26 - .15, 2.77, .55))
        ball(O.IVOR(), y, s=(.21, .09, .22))
        E.append((y, ball(O.INK(), y, (0, -.075, 0), (.085, .035, .095))))
    K.light("AREA", (-2.4, -.8, 3.4), 270 * k, (1, .74, .42), 1.4, (0, 3.2, .9)).visible_glossy = False
    K.light("AREA", (3.6, 1.5, 2.8), 130 * k, (.45, .95, .85), 1.2, (1.6, 3.2, 1.)).visible_glossy = False

    def f(a):
        for i, p in enumerate(PS):
            p.location.z = 1.72 + .17 * math.sin(a + 2.5 * i)
        fw.rotation_euler.y = a
    return f, E


def s_engine(S, T):
    """In one of them the engine stopped: the engine with big eyes works hard, tock tock, slower... slower... one last puff; the lids fall."""
    f, E = engine()
    D = W.Dots(60, (.62, .56, .46), .1, "pff")
    q = np.random.default_rng(1).random((60, 4))

    def anim(t, lt, u):
        v = 1 - seg(u, .30, .82)
        d = lt / max(u, 1e-3)
        a = 9 * d * (min(u, .30) + .52 * (1 - (1 - seg(u, .30, .82)) ** 2) / 2)
        f(a)
        for i, (y, p) in enumerate(E):
            y.scale.z = max(.07, ease(1 - seg(u, .55, .88)))
            p.location = (.05 * math.sin(2 * t) * v, -.075, -.04 * (1 - v))
        h = lt - .84 * d
        D.set(np.column_stack([-.15 + .4 * (q[:, 0] - .5) * (1 + 3 * max(h, 0)), 3.0 + .3 * q[:, 1], 1.9 + 1.1 * max(h, 0) * (.4 + q[:, 2])]), .07 * (.4 + q[:, 3]) * (h > 0) * math.exp(-1.3 * max(h, 0)))
        s = .010 * v * math.sin(33 * t)
        cam((lerp(-1.7, -.35, u), lerp(-1.1, -.35, u), 1.65 + s), (lerp(.5, .15, u), 3.2, 1.10 + s), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_twohours(S, T):
    """Two whole hours! An hourglass as tall as Ziad stands in the engine room, two of them; sand runs, runs; the lamp swings; Ziad leans between them and waits."""
    f, E = engine(.55)
    f(1.)
    for y, p in E:
        y.scale.z = .07
    HG = []
    for j, x in enumerate((-.85, .85)):
        e = K.empty("hgl", (x, 1.9, 0))
        for z in (.05, 1.55):
            cyl(O.WOOD(0), e, (0, 0, z), .34, .08)
        for i in range(3):
            a = PI / 6 + 2 * PI * i / 3
            K.tube("hgl", [(.29 * math.cos(a), .29 * math.sin(a), .05), (.29 * math.cos(a), .29 * math.sin(a), 1.55)], .020, O.BRASS(), e)
        up = V.lathe("snd", [(.0, 0), (.03, 0), (.12, .12), (.20, .30), (.21, .52), (0, .54)], K.pbr("r_snd", (.88, .50, .10), .9, bump=.4, bscale=90), e, n=50)
        dn = V.lathe("snd", [(.22, 0), (.21, .06), (.10, .30), (0, .42)], K.pbr("r_snd", (.88, .50, .10), .9, bump=.4, bscale=90), e, n=50)
        for s in (-1, 1):
            ring(K.pbr("r_shd", (.45, .72, .66), .05, coat=1.), e, (0, 0, .80 + s * .70), .235, .012)
        g = K.tube("snl", [(0, 0, .80), (0, 0, .12)], .010, K.pbr("r_snd", (.88, .50, .10), .9), e)
        HG.append((up, dn))
    z = U.ziad((0, 2.05, 0), .05)
    l = U.Lantern((0, 1.6, 3.1), 1.2, 40, None, .8)
    K.light("AREA", (-1.2, -1.2, 2.6), 52, (1, .74, .42), 1., (0, 2, 1)).visible_glossy = False

    def anim(t, lt, u):
        l.E.rotation_euler = (0, .30 * math.sin(1.7 * t), 0)
        for j, (up, dn) in enumerate(HG):
            k = lerp(.15, .85, (u + .25 * j) % 1.3 / 1.3)
            up.location.z, up.scale = .82, (1 - .35 * k, 1 - .35 * k, max(.05, 1 - k))
            dn.location.z, dn.scale = .10, (1, 1, max(.05, 1.3 * k))
        zi(T, t, z, (.44, -.16, 1.06, 0, .2), (-.44, -.16, 1.06, 0, .2), 1, yaw=.5 * math.sin(.8 * lt), pitch=-.05, brows=-.3, blink=lt - 1.2)
        dolly(u, (-.65, -1.25, 1.15), (.35, -1.35, 1.45), (0, 2, 1.08), (0, 2, 1.12), 21, (-.09, .09))
        return {}
    return anim


def s_adrift(S, T):
    """In the middle of the storm: from above, the ship without a light lies across the swells, rolls; nothing but waves to every side; lightning shows how small she is."""
    P.air("sto31", .8)
    o = U.Ocean(U.GLASSW(1), (-30, 30), (-8, 46), (230, 220), 0., 0, pw=1.7)
    l = U.liner((0, 0, 0), .50, 0, 0)
    U.ES(glow("r_lwn", (1, .66, .26), 1.3), .02)
    rn = U.rain(500, ((-9, 9), (0, 18), (0, 12)), slant=.5)
    K.light("AREA", (-9, 6, 12), 1300, (.75, .95, .85), 5., (0, 12, 0)).visible_glossy = False
    fl = K.light("SUN", (7, 20, 12), 0, (.85, 1, .90), .05, (0, 10, 0))

    def anim(t, lt, u):
        o.set(t, 1.9)
        rn(t)
        o.ride(l, .3, 11.5, .5 + .12 * u, 1., .05)
        l.rotation_euler.x += .22 * math.sin(1.6 * t)
        h = lt - .30 * lt / max(u, 1e-3)
        fl.data.energy = 9 * (math.exp(-7 * h) * (1 if math.sin(45 * h) > -.4 else .2) if h > 0 else 0)
        dolly(u, (-3.2, .8, 7.5), (1.2, -1.6, 11.5), (.2, 11, .6), (.4, 11.5, .4), 22, (.18, -.10))
        return {}
    return anim


def s_wakes(S, T):
    """Then the engine came back: a claw oils it; one lid opens, then the other; it sneezes smoke and everything runs."""
    f, E = engine(1.15)
    b = U.burghi()
    D = W.Dots(90, (.62, .56, .46), .1, "pff")
    q = np.random.default_rng(1).random((90, 4))
    cn = K.empty("oil", (0, 0, 0))
    V.lathe("oil", [(.0, 0), (.09, 0), (.09, .10), (.03, .16), (.02, .18)], U.SAFF(), cn, n=50)
    K.tube("oil", [(0, 0, .16), (.10, .03, .22), (.30, .10, .24)], .010, O.BRASS(), cn)

    def anim(t, lt, u):
        d = lt / max(u, 1e-3)
        g = seg(u, .45, .75)
        f(1. + 11 * d * max(0, u - .45) * (g * .5 + .5) * (u > .45))
        for i, (y, p) in enumerate(E):
            y.scale.z = max(.07, ease(seg(u, .30 + .16 * i, .40 + .16 * i)) * 1.08)
            p.location = (lerp(-.07, .0, g) + .03 * math.sin(3 * t), -.075, .02)
        h = lt - .52 * d
        D.set(np.column_stack([-.15 + .5 * (q[:, 0] - .5) * (1 + 5 * max(h, 0)), 2.6 - 1.1 * max(h, 0) * q[:, 1], .95 + 1.3 * max(h, 0) * (.3 + q[:, 2])]), .08 * (.4 + q[:, 3]) * (h > 0) * math.exp(-1.9 * max(h, 0)))
        k = ease(seg(u, .35, .6))
        bu(T, t, lt, b, -1.15 - .25 * k, 2.15, 1.05 - .5 * k, look=(.9, 0), wide=.3 + .6 * k, brow=.2 + .6 * k, tilt=.08 * math.sin(3 * t), arms=(1.4 + .9 * k, 1.8 + .8 * k), blink=lt - .4)
        cn.location, cn.rotation_euler = (-.90 - .25 * k, 1.95, 1.05 + .42 * k), (0, .25 * (1 - k), .4)
        dolly(u, (.75, -.85, 1.25), (-.55, -1.25, 1.55), (-.35, 2.9, .95), (-.25, 3.0, 1.05), 21, (.05, -.05))
        return {}
    return anim


def s_home(S, T):
    """And the people went home: morning; the liner comes into the harbour; on the pier folk with wide arms run together and hug."""
    P.air("daw31", 1.1)
    o = U.Ocean(U.GLASSW(2), (-40, 40), (3.0, 90), (180, 150), -.45, 0, pw=1.6)
    U.planks(-3, 2.9, 7)
    l = U.liner((0, 0, 0), .60, 0, 0)
    K.light("AREA", (2.6, -1.9, 3.2), 130, (1, .80, .50), 1.4, (0, 1.6, .8)).visible_glossy = False
    PR = [(folk(a, (0, 0, 0), 0, .92), folk(b, (0, 0, 0), 0, .92), x, y) for a, b, x, y in (("sailor", "clerk1", -.75, 1.75), ("mason", "expert1", .85, 2.0))]

    def anim(t, lt, u):
        o.set(t, .35)
        o.ride(l, lerp(4.6, 1.2, ease(u)), 10.5, PI - .16, .4, .05)
        for i, (a, b, x, y) in enumerate(PR):
            k = ease(seg(u, .0 + .10 * i, .50 + .10 * i))
            d = lerp(1.15, .24, k)
            s = math.sin(13 * t) * (1 - k)
            for f, w in ((a, -1), (b, 1)):
                f.R.location = (x + w * d, y, .05 * abs(s))
                f.R.rotation_euler.z = lerp(-w * 1.0, -w * .95, k)
                f.pose(t + i, look=(0, .1), brow=.6, wide=.4 * (1 - k), tilt=w * .10 * k, a=(.42 - .20 * k, -.34, 1.12 - .08 * k), b=(-.42 + .20 * k, -.34, 1.12 - .08 * k), blink=.09 if k > .9 else lt - .5, bob=.012 * math.sin(3 * t))
        dolly(u, (-.95, -1.55, .95), (.35, -1.35, 1.20), (0, 2.6, .98), (.1, 2.6, 1.02), 21, (.05, -.04))
        return {}
    return anim


def s_fishfor(S, T):
    """Give the engine a fish! Burghi pins a small golden fish on the steel like a medal, salutes; the engine blushes and lets off a whistle of steam."""
    f, E = engine(1.2)
    b = U.burghi()
    g = U.Fish(.46, (0, 0, 0), base=False)
    ck = [ball(K.pbr("r_chk2", (.55, .10, .03), .9), None, (-.15 + q * .52, 2.79, .36), (.12, .03, .07)) for q in (-1, 1)]
    D = W.Dots(80, (.70, .66, .56), .1, "stm")
    q = np.random.default_rng(8).random((80, 4))

    def anim(t, lt, u):
        f(8 * t)
        k = ease(seg(u, .10, .42))
        g.E.location = (lerp(.62, .72, k), lerp(1.75, 2.74, k), lerp(1.10, .72, k))
        g.set(t, .2)
        c = ease(seg(u, .45, .62))
        for i, (y, p) in enumerate(E):
            y.scale.z = .08 if (lt % 2.1) < .12 else 1 - .25 * c
            p.location = (.09 * (1 - .3 * c), -.075, lerp(.02, -.05, c))
            ck[i].scale = (max(.001, .12 * c), .03, max(.001, .07 * c))
        j = (q[:, 0] + 1.3 * t) % 1
        D.set(np.column_stack([-1.75 + .5 * (q[:, 1] - .5) * j, 3.4 + 0 * j, 2.1 + 1.5 * j]), .07 * (.3 + j) * (1 - j) * (c > .2))
        s = ease(seg(u, .55, .68))
        bu(T, t, lt, b, .98, 1.95, -.75 + .25 * s, look=(-.8, .1), wide=.3, brow=.5, tilt=-.05, arms=(lerp(1.9, 1.3, s), 1.5 + 1.3 * s), blink=lt - 1.)
        dolly(u, (-.95, -.95, 1.25), (.10, -.65, 1.15), (.15, 2.7, .90), (.25, 2.7, .92), 21, (.05, -.05))
        return {}
    return anim
