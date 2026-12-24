"""FILM 32, scene 13: two halves of a biscuit.

Lines: 0 Z this is not enough. we need a proof | 1 B a test! we test the mother and her son! | 2 Z yes. we compare a stone from inside the Moon with a stone from her | 3 B the Moon has a stone! it has kept it since it was born! | 4 Z but nobody can dig down to here | 5 B and when will we know then? | 6 Z when we go back to the Moon and bring a stone from its south | (quiet) 7 B one moment! did you hear that? | (three slow knocks) 8 Z she is the one who knocks!"""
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
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_need)), dict(t0=w(1) - .3, f=live(s_lab)), dict(t0=w(2) - .3, f=live(s_halves)), dict(t0=w(3) - .3, f=live(s_kept)),
            dict(t0=w(4) - .3, f=live(s_nobody)), dict(t0=w(5) - .3, f=live(s_when)), dict(t0=w(6) - .3, f=live(s_south)), dict(t0=e(6) + .25, f=live(s_quiet)),
            dict(t0=w(7) - .3, f=live(s_hear)), dict(t0=e(7) + .10, f=live(s_knocks)), dict(t0=w(8) - .3, f=live(s_she))]


def key(tgt=(0, 2, 1), k=1.):
    K.light("AREA", (-2.3, -1.7, 2.8), 75 * k, (1, .84, .58), 1.2, tgt).visible_glossy = False


def halfstone(s, par=None, seed=1):
    """Half of one stone: a rough outside, the broken side towards the other half: honey bands that fit."""
    E = K.empty("hst", (0, 0, 0), par)
    n, k = 60, 60
    a, b = np.meshgrid(np.linspace(-PI / 2, PI / 2, n), np.linspace(0, PI, k))
    D = np.stack([np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b)], -1)
    f = 1 + .07 * np.sin(5 * D[..., 1] + 3 * D[..., 2]) + .05 * np.sin(8 * D[..., 2] + 1)
    P_ = .30 * D * f[..., None]
    zz = .035 * np.sin(17 * P_[..., 2]) + .02 * np.sin(23 * P_[..., 1])
    P_[..., 0] = s * P_[..., 0]
    K.mesh("hst", P_.reshape(-1, 3), OK.grid(n, k), H.CLAYM() if s > 0 else H.GARNET(), E)
    y, z = np.meshgrid(np.linspace(-1, 1, 50), np.linspace(-1, 1, 50))
    r = np.hypot(y, z)
    kk = np.where(r > 1, 1 / np.maximum(r, 1e-6), 1)
    y, z = y * kk * .30, z * kk * .30
    f = 1 + .07 * np.sin(5 * y / .3 + 3 * z / .3) + .05 * np.sin(8 * z / .3 + 1)
    y, z = y * f, z * f
    x = -s * .001 + (.030 * np.sin(17 * z) + .018 * np.sin(23 * y)) * np.clip(1 - np.hypot(y, z) / .30, 0, 1) ** .5
    o = K.mesh("hsf", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(50, 50), H.CE.vcol("t_hsf", .5, .5, 14, .6), E)
    w = (.5 + .5 * np.sin(48 * np.hypot(y - .05, z + .04) + 1.2 * np.sin(18 * y)))[..., None]
    H.CE.paint(o, (np.array((.60, .22, .035)) * w + np.array((.16, .045, .016)) * (1 - w)).reshape(-1, 3))
    return E


def s_need(S, T):
    """Not enough: Ziad wipes a chalk board of black slate clean with his sleeve: drawings of meat ball, crown, medal go; the paper crown is taken from the meat ball; Burghi's trumpet droops."""
    g = H.Giant(10.0, 1.)
    g.light(.55)
    z = H.ziad((-.62, 2.2, .02), .3)
    b = H.burghi()
    box(O.WOOD(1), None, (.55, 2.95, 1.12), (1.5, .06, 1.05), bevel=.01)
    box(mat("t_slt", (.030, .034, .024), .8, bump=.2, bscale=30), None, (.55, 2.91, 1.12), (1.38, .04, .93), bevel=0)
    for x in (0., 1.1):
        K.tube("brd", [(x, 3.0, 0), (x + .02, 2.98, 1.6)], .03, O.WOOD(1))
    ck = U.CREAM()
    D = [ring(ck, None, (.55, 2.88, 1.12), .20, .012, (PI / 2, 0, 0))]
    for i in range(8):
        a = 2 * PI * i / 8
        D.append(K.tube("chk", [(.55 + .26 * math.cos(a), 2.88, 1.12 + .26 * math.sin(a)), (.55 + .36 * math.cos(a), 2.88, 1.12 + .36 * math.sin(a))], .010, ck))
    D += [K.tube("chk", [(.02 + .08 * i, 2.88, .74 + .02 * (i % 2)), (.08 + .08 * i, 2.88, .74 - .02 * (i % 2))], .008, ck) for i in range(12)]
    SW = [.75] + [.55 + .31 * math.cos(2 * PI * i / 8) for i in range(8)] + [.05 + .08 * i for i in range(12)]
    DS = W.Dots(90, (.92, .84, .66), .4, "dst")
    q = np.random.default_rng(3).random((90, 4))
    key((0, 2.3, 1), 1.4)

    def anim(t, lt, u):
        g.set(t, .7)
        k = seg(u, .12, .62)
        X = lerp(-.1, 1.2, k)
        for o, x in zip(D, SW):
            o.hide_render = bool(X > x)
        zi(T, t, z, (lerp(.35, .72, k), -.10 + .5 * 0, 1.35 + .12 * math.sin(12 * u * PI), .3, .3), RR, 1, yaw=.70, pitch=0, brows=-.3, blink=lt - 1.)
        z.location.x = lerp(-.72, -.10, k)
        z.location.y = 2.45
        a = (q[:, 0] + .8 * t) % 1
        DS.set(np.stack([X + .3 * (q[:, 1] - .5), 2.80 - .2 * a, 1.35 + .5 * (q[:, 2] - .5) - .9 * a * a], -1), .010 * (.4 + q[:, 3]) * (0 < k < 1))
        bu(T, t, lt, b, 1.35, 2.2, -.5, look=(-.6, .1), wide=.8, brow=-.6, tilt=-.08, arms=(1.1, .9), blink=lt - .7)
        dolly(u, (-.35, -1.35, 1.15), (.35, -1.25, 1.25), (.10, 2.5, 1.0), (.38, 2.5, 1.02), 21, (-.05, .05))
        return {}
    return anim


def s_lab(S, T):
    """A test! Burghi in a laboratory of kitchen things: jars, funnels, copper coils, goggles; pours honey light from one jar into another, foam; the Moon sits on the kitchen scales, afraid of the spoon."""
    c = U.Cafe("stage", .85)
    b = H.burghi()
    m = H.Moon(.21)
    box(O.WOOD(1), None, (.15, 1.75, .36), (2.6, .7, .72), bevel=.015)
    gl = K.pbr("t_gls", (.60, .80, .74), .02, alpha=.14, coat=1.)
    for x, s, cc in ((-.95, 1., (.10, .50, .36)), (.10, .9, (.90, .40, .04)), (.38, 1.2, (.45, .10, .02))):
        V.lathe("jar", [(0, 0), (.13 * s, 0), (.16 * s, .05), (.15 * s, .16), (.05 * s, .27), (.05 * s, .38), (.065 * s, .39)], gl, None, n=50).location = (x, 1.65, .73)
        V.lathe("jrl", [(0, .01), (.12 * s, .01), (.148 * s, .05), (.142 * s, .14), (0, .14)], K.pbr("t_j%d" % int(100 * s), cc, .1, coat=1., emit=cc, es=.5), None, n=50).location = (x, 1.65, .73)
    K.tube("coi", [(.62 + .07 * math.cos(q), 1.72 + .07 * math.sin(q), .80 + .02 * q) for q in np.linspace(0, 26, 130)], .012, H.COPPER())
    K.tube("coi", [(.38, 1.65, 1.17), (.40, 1.68, 1.42), (.62, 1.72, 1.45), (.69, 1.72, 1.32)], .012, H.COPPER())
    cyl(U.IRON(), None, (.98, 1.70, .79), .20, .12)
    cyl(U.GOLD(), None, (.98, 1.70, .87), .24, .025)
    FM = W.Dots(90, (1, .84, .52), .9, "foa")
    q = np.random.default_rng(1).random((90, 4))
    gg = K.empty("gog", (0, 0, 0))
    key((.1, 1.9, 1.), 1.2)

    def anim(t, lt, u):
        c.set(t)
        bu(T, t, lt, b, -.40, 2.25, .3, z=.28, look=(.6, -.3), wide=1.1, brow=.8, tilt=.08 * math.sin(5 * t), arms=(1.4 + .2 * math.sin(5 * t), 1.7 + .3 * math.sin(7 * t)), blink=lt - .8)
        a = (q[:, 0] + .7 * t) % 1
        FM.set(np.stack([.10 + .30 * (q[:, 1] - .5) * a, 1.62 + .2 * (q[:, 2] - .5) * a, 1.10 + .55 * a], -1), .018 * a * (1 - a) * 3 * (.4 + q[:, 3]))
        m.set(t, (.98, 1.70, 1.09 + .012 * math.sin(26 * t)), (-.7, .1), 1.3, lt - 1.1, .5, .3, sq=.03 * math.sin(8 * t))
        dolly(u, (.55, -1.35, 1.25), (-.10, -1.25, 1.35), (.10, 1.9, 1.02), (.12, 1.9, 1.05), 22, (.05, -.05))
        return {}
    return anim


def s_halves(S, T):
    """Compare a stone of the Moon with a stone of her: two halves: a pale one from the left, a dark one from the right glide towards each other, their broken sides turn to us... to each other: bands meet bands... just before they touch: stop, a gap; Ziad between."""
    H.under((.020, .012, .007))
    g = H.Giant(16, 1.)
    g.light(.45)
    A1, B1 = halfstone(1), halfstone(-1)
    z = H.ziad((0, 2.7, .02), 0)
    key((0, 2.2, 1.2), 1.4)
    K.light("AREA", (1.6, -.6, 1.2), 40, (1, .56, .16), .8, (0, 1.6, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        g.set(t, .7)
        k = ease(seg(u, .10, .80))
        d = lerp(.95, .10, k) + .012 * math.sin(3 * t)
        r = lerp(1.15, .22, k)
        A1.location, A1.rotation_euler = (d, 1.55, 1.15 + .02 * math.sin(2.2 * t)), (0, 0, r)
        B1.location, B1.rotation_euler = (-d, 1.55, 1.15 + .02 * math.sin(2 * t + 1)), (0, 0, -r)
        w = d + .16
        zi(T, t, z, (min(.62, w), -.52, 1.0, .1, .5), (-min(.62, w), -.52, 1.0, .1, .5), 1, yaw=.25 * math.sin(2 * t), pitch=.16, brows=.8, blink=lt - 1.)
        dolly(u, (-.35, -1.15, 1.35), (.10, -.55, 1.25), (0, 2.0, 1.18), (0, 1.9, 1.20), 22, (-.05, .04))
        return {}
    return anim


def s_kept(S, T):
    """The Moon has a stone: it opens a little door in its back... turns: from a crater it rolls out a small honey stone, polishes it, holds it up like a tooth; Burghi melts away."""
    g = H.Giant(11, 1.)
    g.light(.6)
    m = H.Moon(.33)
    b = H.burghi()
    s_ = K.empty("sto", (0, 0, 0))
    o = K.prim("ico_sphere", "sto", K.pbr("t_kep", (.62, .30, .06), .35, coat=.8, bump=.6, bscale=12, col2=(.30, .10, .025), cscale=3), s_, subdivisions=4, radius=.085)
    for v in o.data.vertices:
        v.co = v.co * (1 + .10 * math.sin(31 * v.co.x + 2) + .10 * math.sin(37 * v.co.z))
    D = W.Dots(14, (1, .80, .36), 5., "twk")
    q = np.random.default_rng(3).random((14, 4))
    key((.1, 2, .7), 1.3)

    def anim(t, lt, u):
        g.set(t, .7)
        k = ease(seg(u, .15, .45))
        X = np.array((.42, 1.85, .36 + .02 * abs(math.sin(5 * t))))
        m.set(t, tuple(X), (lerp(-.3, -.6, k), .2 - .5 * k), 1.1, lt - 1.2, .1 * (1 - k), .35, roll=.25 * math.sin(PI * k), smile=1)
        a = lerp(1.9, PI + .35, k)
        P_ = X + np.array((.42 * math.cos(a), -.18 - .10 * k, .36 * math.sin(a) + .30 * k * 1.0))
        s_.location, s_.rotation_euler = tuple(P_), (0, 5 * k + .4 * math.sin(3 * t), 0)
        f = 6.28 * q[:, 0] + t
        D.set(P_ + np.stack([.17 * np.cos(f), -.03 + 0 * f, .17 * np.sin(f)], -1), .010 * np.abs(np.sin(4 * t + 9 * q[:, 1])) ** 3 * k)
        bu(T, t, lt, b, -.55, 2.15, .55, look=(.8, -.2), wide=1.1, brow=1, tilt=.14, nod=.08, arms=(1.8, 1.8), blink=lt - .9)
        dolly(u, (-.25, -1.25, .95), (.18, -.95, .85), (.0, 2.0, .75), (.06, 2.0, .72), 21, (-.05, .05))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody can dig down to here: from the giant's shoulder a look up: very far above a thread-thin shaft ends in the ceiling with a tiny drill that turns in vain and a very small light; Ziad with a tape measure that hangs in the empty dark."""
    H.under((.024, .013, .007))
    n, m_ = 150, 110
    x, y = np.meshgrid(np.linspace(-12, 12, n), np.linspace(-2, 22, m_))
    K.mesh("rof", np.stack([x, y, 9.5 + 1.2 * CO.noise(.4 * x, .4 * y, 5)], -1).reshape(-1, 3), OK.grid(n, m_), H.GREENROCK(), None)
    gx, gy = np.meshgrid(np.linspace(-9, 9, 120), np.linspace(-3, 14, 110))
    K.mesh("shd", np.stack([gx, gy, .30 * CO.noise(.7 * gx, .7 * gy, 8) * np.clip(np.hypot(gx, gy - 2) - .9, 0, 1) - .03], -1).reshape(-1, 3), OK.grid(120, 110), H.GARNET(), None)
    dr = K.empty("drl", (.9, 6.5, 8.2))
    K.tube("drl", [(0, 0, 0), (0, 0, 2.6)], .045, U.IRON(), dr)
    K.prim("cone", "drl", U.GOLD(), dr, loc=(0, 0, -.12), rot=(PI, 0, 0), radius1=.11, radius2=.01, depth=.26, vertices=20)
    ball(glow("t_ltn", (1, .66, .26), 3.), dr, (.16, -.05, .10), .05)
    K.light("POINT", (.9, 6.1, 7.9), 60, (1, .72, .36), .1).visible_glossy = False
    z = H.ziad((-.45, 2.2, 0), .25)
    tp = K.tube("tap", [(0, 0, 0), (.02, .3, 1.0), (.10, 1.4, 2.6), (.4, 2.6, 4.2)], .012, U.SAFF())
    K.light("AREA", (-2.4, -1.7, 2.6), 200, (1, .84, .58), 1.2, (-.2, 2.2, 1.2)).visible_glossy = False
    K.light("AREA", (0, 6, 1.0), 800, (1, .50, .14), 3., (0, 8, 9)).visible_glossy = False

    def anim(t, lt, u):
        dr.rotation_euler.z = 9 * t
        zi(T, t, z, (.42, -.20, 1.62, .1, .2), RR, 1, yaw=.25, pitch=-.42, brows=.5, blink=lt - 1.1)
        tp.location, tp.rotation_euler = (-.05, 2.0, 1.66), (.04 * math.sin(3 * t), .05 * math.sin(2.2 * t), 0)
        dolly(u, (.30, -1.1, .75), (-.10, -1.6, .45), (.05, 2.6, 1.6), (.20, 4.5, 3.2), 20, (.05, -.05), 17)
        return {}
    return anim


def s_when(S, T):
    """When will we know? Burghi sits on a stone with an hourglass as tall as himself; the sand runs upwards... slowly; he taps it; the Moon counts grains."""
    g = H.Giant(11, 1.)
    g.light(.6)
    b = H.burghi()
    m = H.Moon(.21)
    E = K.empty("hrg", (.42, 2.0, .62))
    gl = K.pbr("t_gls", (.60, .80, .74), .02, alpha=.14, coat=1.)
    V.lathe("hrg", [(.24, -.52), (.25, -.30), (.12, -.07), (.025, 0), (.12, .07), (.25, .30), (.24, .52)], gl, E, n=70)
    for z in (-.55, .55):
        cyl(O.WOOD(1), E, (0, 0, z), .31, .06)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        K.tube("hrg", [(.27 * math.cos(a), .27 * math.sin(a), -.55), (.27 * math.cos(a), .27 * math.sin(a), .55)], .018, U.GOLD(), E)
    sd = mat("t_hsd", (.90, .52, .10), .8, bump=.5, bscale=60)
    up = V.lathe("hsu", [(0, .02), (.10, .07), (.215, .26), (.19, .30), (0, .27)], sd, E, n=60)
    lo = K.prim("cone", "hsl", sd, E, loc=(0, 0, -.42), radius1=.225, radius2=.0, depth=.20, vertices=50)
    st = cyl(sd, E, (0, 0, -.22), .008, .45, (0, 0, 0), 10, 0)
    key((0, 2, .8), 1.3)

    def anim(t, lt, u):
        g.set(t, .7)
        tap = math.exp(-((lt % 1.1 - .5) / .06) ** 2)
        E.rotation_euler = (0, .03 * tap, 0)
        bu(T, t, lt, b, -.42, 2.1, .5, look=(.8, -.1), wide=.8, brow=-.4, tilt=.10, arms=(1.0, 1.5 + .4 * tap), blink=lt - 1.)
        m.set(t, (1.05, 1.85, .22), (-.7, .3 * math.sin(6 * t)), 1.1, lt - .7, .2, .2, nod=.10 * math.sin(6 * t))
        dolly(u, (.45, -1.25, .85), (.0, -1.2, 1.05), (.05, 2.05, .80), (.08, 2.05, .80), 21, (.05, -.05))
        return {}
    return anim


def s_south(S, T):
    """Back to the Moon, a stone from its south: long shadows at the Moon's south pole, honey sun low at the horizon; a small gold lander, Ziad in a saffron space suit... with a bubble helmet lifts a stone with tongs; the green Earth hangs at the rim."""
    P.air("spc32", .8)
    O.stars(700, big=2.4)(0)
    n, m_ = 210, 170
    x, y = np.meshgrid(np.linspace(-22, 22, n), np.linspace(-4, 50, m_))
    h = .14 * CO.noise(.9 * x, .9 * y, 3)
    q = random.Random(4)
    for i in range(46):
        a, b, r = q.uniform(-14, 14), q.uniform(3.4, 40), q.uniform(.4, 2.6)
        d = np.hypot(x - a, y - b) / r
        h = h - .30 * r * np.exp(-(d / .75) ** 4) + .12 * r * np.exp(-((d - 1) / .2) ** 2)
    h = h * np.clip(np.hypot(x, y - 2.2) - .8, 0, 1) + 3.4 * np.clip((y - 26) / 20, 0, 1) * (.4 + CO.noise(.16 * x, .1 * y, 6))
    K.mesh("mon", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(n, m_), K.pbr("t_mnd", (.42, .36, .26), .95, bump=1., bscale=7, col2=(.30, .25, .17), cscale=1.2), None)
    e = G.earth((4.6, 30, 6.2), 2.4)
    s = K.light("SUN", (0, 0, 9), 4.2, (1, .82, .52), .01, (26, 12, -4.5))
    s.visible_glossy = False
    LD = K.empty("lnd", (2.1, 6.4, .0))
    gd = K.pbr("t_foil", (.75, .42, .07), .3, metal=1., bump=1.4, bscale=9)
    cyl(gd, LD, (0, 0, 1.0), .62, .55, n=8)
    cyl(U.CREAM(), LD, (0, 0, 1.55), .42, .6, n=8)
    ball(O.INK(), LD, (-.10, -.39, 1.62), (.13, .05, .13))
    for i in range(4):
        a = PI / 4 + PI / 2 * i
        K.tube("lnd", [(.5 * math.cos(a), .5 * math.sin(a), .95), (1.05 * math.cos(a), 1.05 * math.sin(a), .06)], .035, U.GOLD(), LD)
        cyl(U.GOLD(), LD, (1.05 * math.cos(a), 1.05 * math.sin(a), .04), .15, .04)
    z = H.ziad((-.42, 2.2, .0), .35)
    hm = ball(K.pbr("t_hlm", (.80, .72, .50), .02, alpha=.12, coat=1.), None, (0, 0, 0), .25)
    rg = ring(U.GOLD(), None, (0, 0, 0), .17, .025)
    bp = box(U.CREAM(), None, (-.42, 2.45, 1.15), (.42, .22, .55), bevel=.05)
    tn = K.empty("tng", (0, 0, 0))
    for s_ in (-1, 1):
        K.tube("tng", [(0, 0, .30), (.05 * s_, 0, .02), (.055 * s_, 0, -.22), (.02 * s_, 0, -.30)], .010, U.IRON(), tn)
    st = K.prim("ico_sphere", "sto", K.pbr("t_kep", (.62, .30, .06), .35, coat=.8, bump=.6, bscale=12, col2=(.30, .10, .025), cscale=3), None, subdivisions=3, radius=.075)
    K.light("AREA", (-2.0, -1.4, 2.6), 60, (1, .84, .58), 1.2, (-.3, 2.1, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        G.aim(e, 25 + 4 * t, 12)
        k = ease(seg(u, .20, .62))
        X = np.array((.10, 1.68, lerp(.42, 1.32, k)))
        zi(T, t, z, (.46, -.44, X[2] + .28 - .12, .1, .2), RR, 1, yaw=.40, pitch=lerp(.35, -.02, k), brows=.8, blink=lt - 1.)
        hm.location = (-.42, 2.15, 1.62)
        rg.location = (-.42, 2.18, 1.42)
        tn.location = tuple(X + (0, 0, .28))
        st.location, st.rotation_euler = tuple(X), (t, .5 * t, 0)
        dolly(u, (.85, -1.55, 1.05), (.20, -1.15, 1.30), (.15, 3, 1.05), (.20, 3, 1.35), 21, (.05, -.05))
        return {}
    return anim


def s_quiet(S, T):
    """A long quiet: all three sit in a row on a rock before the giant, seen from the front, look at their feet; nothing; a small stone rolls down... the ground jumps once; three heads go up."""
    g = H.Giant(9.0, 1.)
    g.light(.6)
    z = H.ziad((-.75, 2.4, .02), .12)
    b = H.burghi()
    m = H.Moon(.24)
    st = ball(H.GARNET(), None, (0, 0, 0), .05)
    key((0, 2.3, .9), 1.3)

    def anim(t, lt, u):
        j = sum(math.exp(-12 * (u - a)) * (u >= a) for a in (.62,))
        g.set(t, .3, knock=.10 * j)
        up = seg(u, .66, .72)
        zi(T, t, z, (.26, -.26, .95, .1, .4), (-.26, -.26, .95, .1, .4), 1, yaw=.15 * (1 - up), pitch=lerp(.45, -.05, up), brows=lerp(-.5, 1., up), blink=lt - .9)
        bu(T, t, lt, b, .05, 2.45, 0, z=.02 + .06 * j, look=(0, lerp(-.8, .2, up)), wide=lerp(.5, 1.3, up), brow=lerp(-.8, 1, up), nod=lerp(.18, 0, up), arms=(.8, .8), blink=lt - 1.2)
        m.set(t, (.78, 2.2, .26 + .08 * j), (0, lerp(-.7, .4, up)), lerp(.8, 1.35, up), 9, lerp(1, .2, up), lerp(.05, .5, up))
        v = seg(u, .1, .5)
        st.location = (lerp(1.7, .95, v), 1.75, .05 + .30 * abs(math.sin(4 * PI * v)) * (1 - v))
        dolly(u, (.12, -1.75, 1.05), (.0, -1.15, 1.0), (0, 2.4, .92), (0, 2.4, .95), 21, (.02, -.02))
        return {}
    return anim


def s_hear(S, T):
    """One moment! did you hear that? Burghi flat on the ground... bent low, a funnel at his ear on the rock; eyes wide, one claw up: psst; the hat lamp flickers."""
    g = H.Giant(7.6, 1.)
    g.light(.5)
    b = H.burghi()
    fn = K.empty("fnl", (0, 0, 0))
    V.lathe("fnl", [(.16, 0), (.05, .16), (.03, .30), (.02, .30), (.04, .16), (.15, 0)], H.COPPER(), fn, n=50)
    m = H.Moon(.20)
    key((0, 2.1, .8), 1.4)

    def anim(t, lt, u):
        g.set(t, .3)
        bu(T, t, lt, b, -.10, 2.1, .25, look=(.9 * math.sin(4 * t), .1), wide=1.35, brow=1, tilt=.30 + .02 * math.sin(20 * t) * seg(u, .5, .7), nod=.05, arms=(2.6, 1.5), blink=9)
        fn.location, fn.rotation_euler = (.50, 2.0, .96), (0, 1.9, 0)
        m.set(t, (-.85, 1.8, .22), (.8, .4), 1.35, lt - 1., .2, .5)
        dolly(u, (.35, -1.15, 1.15), (.02, -.75, 1.12), (.0, 2.1, .92), (.05, 2.1, 1.02), 22, (-.05, .07))
        return {}
    return anim


def s_knocks(S, T):
    """Three slow knocks from inside: only rock fills the picture: boom... a bump rises in it, dust springs off, cracks glow honey; boom; boom; the camera goes back each time by a step."""
    H.under((.020, .012, .007))
    n, k = 190, 130
    x, z_ = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-1.5, 6, k))
    f = .55 * CO.noise(.7 * x, .7 * z_, 5) + .18 * CO.noise(2.2 * x, 2.2 * z_, 8)
    V0 = np.stack([x, 5.2 - f, z_], -1).reshape(-1, 3)
    o = K.mesh("wal", V0, OK.grid(n, k), H.GARNET(), None)
    r = np.hypot(V0[:, 0], V0[:, 2] - 1.7)
    q = random.Random(9)
    cg = glow("t_ckg", (1, .36, .02), .0)
    for i in range(9):
        a = 2 * PI * i / 9 + q.uniform(-.2, .2)
        p = []
        for j in range(9):
            d = .12 + .22 * j
            a += q.uniform(-.16, .16)
            X, Z_ = d * math.cos(a), 1.7 + d * math.sin(a)
            ii = np.argmin((V0[:, 0] - X) ** 2 + (V0[:, 2] - Z_) ** 2)
            p.append((X, V0[ii, 1] - .012, Z_))
        K.tube("crk", p, .022, cg, None, [1, .7, .1])
    D = W.Dots(300, (1, .64, .28), .8, "dst")
    w4 = np.random.default_rng(4).random((300, 4))
    K.light("AREA", (-3.0, .4, 4.2), 300, (1, .84, .58), 1.2, (0, 5, 1.6)).visible_glossy = False
    K.light("AREA", (3.0, 1., .6), 90, (.52, .92, .74), 1.2, (0, 5, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        N = [.12, .42, .72]
        pu = sum(math.exp(-7 * (u - a)) * (u >= a) for a in N)
        c = sum(ease(seg(u, a, a + .05)) for a in N)
        w = V0.copy()
        w[:, 1] -= .75 * pu * np.exp(-(r / .95) ** 2) + .05 * pu * np.sin(9 * r - 40 * u) * np.exp(-r / 2)
        A.put(o, w)
        H.power(cg, .5 * c + 3.5 * pu)
        P_, S_ = np.zeros((300, 3)), np.zeros(300)
        for j, a in enumerate(N):
            i = slice(100 * j, 100 * j + 100)
            v = max(0, u - a) * 2.4
            g = 6.28 * w4[i, 0]
            rr = .4 + 1.6 * v * (.4 + w4[i, 1])
            P_[i] = np.stack([rr * np.cos(g), 4.4 - 1.7 * v * w4[i, 2], 1.7 + rr * np.sin(g) - 2.6 * v * v], -1)
            S_[i] = .030 * (.3 + w4[i, 3]) * (v > 0) * max(0, 1 - v)
        D.set(P_, S_)
        y = -.2 - .55 * c
        cam((.15 * math.sin(2 * u) + .02 * pu * math.sin(60 * u), y, 1.5 + .02 * pu * math.sin(71 * u)), (0, 5, 1.65), 21, roll=.05 - .03 * c)
        return {}
    return anim


def s_she(S, T):
    """She is the one who knocks! The giant slowly opens one eye... both: honey light falls on three small figures; the Moon flies up with joy; end of the scene on the big look."""
    g = H.Giant(13.5, 1.)
    g.light(.85)
    z = H.ziad((-1.0, 4.4, .02), PI - .5)
    b = H.burghi()
    m = H.Moon(.27)
    l = K.light("AREA", (0, 8, 4.6), 0, (1, .70, .30), 3., (0, 4, .5))
    l.visible_glossy = l.visible_camera = False

    def anim(t, lt, u):
        k = ease(seg(u, .25, .70))
        g.set(t, .8, open_=.85 * k, look=(0, -.75), blink=lt - 9)
        l.data.energy = 190 * k
        zi(T, t, z, (.44, -.26, 1.35, .1, .9), (-.44, -.26, 1.35, .1, .9), 1, yaw=0, pitch=-.28, blink=9)
        bu(T, t, lt, b, .02, 4.7, PI + .1, z=.02, look=(0, .8), wide=1.3, nod=-.2, arms=(2.2 * k + .8, 2.2 * k + .8), blink=9)
        m.set(t, (.95, 4.4, .30 + 1.1 * ease(seg(u, .45, 1.)) + .08 * math.sin(6 * t)), (0, .5), 1.2, 9, 0, .5 + .5 * k, yaw=PI)
        dolly(u, (.5, -2.3, .7), (-.15, -2.6, 1.1), (0, 9, 2.7), (0, 9, 3.3), 21, (.04, -.03))
        return {}
    return anim
