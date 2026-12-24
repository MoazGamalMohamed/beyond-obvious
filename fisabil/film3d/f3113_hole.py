"""FILM 31, scene 13: a hole in the sea; the lonely buoy near Canada (2020).

Lines: 0 B is there anything stranger than this? | 1 Z yes. a hole in the sea | 2 B now you are winning the fish! | 3 Z I am serious! sometimes the water goes down suddenly, as if the sea opened its mouth | 4 B I shall not swim after today | 5 Z and in 2020 there was a lonely buoy near Canada... | 6 B poor thing. and what did it see? | 7 Z a wave higher than her sisters... almost three times! | 8 B that is their big sister!"""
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
    import radio as D
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Live Science"), (7, 7, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_stranger)), dict(t0=w(1) - .3, f=live(s_hole)), dict(t0=w(2) - .3, f=live(s_wins)), dict(t0=w(3) - .3, f=live(s_down)),
            dict(t0=g(3, .55), f=live(s_mouth)), dict(t0=w(4) - .3, f=live(s_bath)), dict(t0=w(5) - .3, f=live(s_buoy)), dict(t0=g(5, .55), f=live(s_lonely)),
            dict(t0=w(6) - .3, f=live(s_poor)), dict(t0=w(7) - .3, f=live(s_three)), dict(t0=g(7, .55), f=live(s_ride)), dict(t0=w(8) - .3, f=live(s_sister))]


def s_stranger(S, T):
    """Is there anything stranger? A cabinet of wonders on the cafe wall: a fish with a hat, a boot with a sail, a bottle with a tiny storm; Burghi holds a jar with a wave that knocks on the lid."""
    c = U.Cafe("window", .95)
    b = U.burghi()
    box(O.WOOD(0), None, (.95, 2.35, 1.02), (1.35, .36, .05), bevel=.01)
    box(O.WOOD(0), None, (.95, 2.35, .50), (1.35, .36, .05), bevel=.01)
    for x in (.29, 1.61):
        box(O.WOOD(1), None, (x, 2.35, .72), (.05, .38, 1.45), bevel=.01)
    f = U.Fish(.55, (.60, 2.28, 1.10))
    V.lathe("cap", [(.0, .10), (.12, .095), (.17, .05), (.17, 0), (.20, -.005), (.17, .0)], U.TERRA(), f.E, n=60).location = (0, 0, .42)
    V.lathe("bot", [(.10, 0), (.12, .03), (.105, .22), (.125, .40), (.10, .40)], U.SAFF(), None, n=40).location = (1.22, 2.30, 1.05)
    K.tube("bot", [(1.22, 2.3, 1.4), (1.22, 2.3, 1.85)], .012, O.WOOD(1))
    K.mesh("bot", [(1.24, 2.3, 1.45), (1.55, 2.3, 1.5), (1.24, 2.3, 1.83)], [(0, 1, 2)], U.CREAM(), None, smooth=False)
    for i in range(3):
        U.skerry((.55 + .38 * i, 2.3, .52), .13, .20, 4 + i)
    w = U.Waveling(.42, 1)
    jr = K.empty("jar", (0, 0, 0))
    for z in (0, .42):
        ring(U.WHITE(), jr, (0, 0, z), .20, .012)
    for i in range(6):
        a = PI / 3 * i
        K.tube("jar", [(.20 * math.cos(a), .20 * math.sin(a), 0), (.20 * math.cos(a), .20 * math.sin(a), .42)], .006, U.WHITE(), jr)
    cyl(O.BRASS(), jr, (0, 0, .45), .21, .05)
    cyl(U.WHITE(), jr, (0, 0, -.01), .20, .02)

    def anim(t, lt, u):
        c.set(t)
        f.set(t, .4, (-.6, 0))
        k = abs(math.sin(7 * t)) * (math.sin(1.7 * t) > -.2)
        jr.location, jr.rotation_euler = (-.12, 1.34, .82 + .02 * k), (0, .06 * math.sin(14 * t) * k, 0)
        w.set(t, (.5 * math.sin(3 * t), .4), 1., (lt % 2.0), .10 * k)
        w.E.location = (-.12, 1.36, .84 + .05 * k)
        bu(T, t, lt, b, -.42, 1.72, .30, look=(.5, -.4 + .7 * seg(u, .5, .7)), wide=.5, brow=.4, tilt=.07 * math.sin(2.4 * t), arms=(1.5, 1.7), blink=lt - 1.2)
        dolly(u, (-.75, -1.15, 1.25), (.35, -.95, 1.25), (.05, 1.7, 1.05), (.18, 1.7, 1.08), 21, (.05, -.05))
        return {}
    return anim


class Pit:
    """A sea with a hole in it. set(t, depth, r, turn): a smooth funnel at (x, y)."""

    def __init__(self, m, c=(0, 12), x=(-20, 20), y=(-4, 50), n=(210, 210), a=.8):
        self.X, self.Y = np.meshgrid(np.linspace(*x, n[0]), y[0] + (y[1] - y[0]) * np.linspace(0, 1, n[1]) ** 1.35)
        self.c, self.a = c, a
        self.o = K.mesh("pit", np.zeros((n[0] * n[1], 3)), OK.grid(n[0], n[1]), m, None)

    def h(self, x, y, t, d, r):
        q = np.sqrt((x - self.c[0]) ** 2 + (y - self.c[1]) ** 2)
        w = self.a * (.30 * np.sin(.55 * x + .35 * y - 1.1 * t) + .22 * np.sin(-.6 * x + .75 * y - 1.4 * t + 1) + .10 * np.sin(1.7 * x + 1.1 * y - 2.2 * t))
        g = np.arctan2(y - self.c[1], x - self.c[0])
        return w * (1 - .8 * np.exp(-(q / r) ** 2)) - d * np.exp(-(q / r) ** 3.2) + .16 * d * np.exp(-((q - 1.45 * r) / (.42 * r)) ** 2) + .05 * min(1, d) * np.sin(3 * g + 5 * q / r - 5 * t) * np.exp(-((q - .8 * r) / (.5 * r)) ** 2)

    def set(self, t, d=0., r=2.2):
        A.put(self.o, np.stack([self.X, self.Y, self.h(self.X, self.Y, t, d, r)], -1).reshape(-1, 3))

    def at(self, x, y, t, d, r):
        return float(self.h(np.array(x, float), np.array(y, float), t, d, r))


def s_hole(S, T):
    """A hole in the sea: evening, the sea quite harmless; then the water in the middle sinks, a dark round pit with smooth walls; the camera flies over its edge and looks in."""
    P.air("har31", 1.2)
    p = Pit(U.GLASSW(0), (0, 10.5))
    K.light("AREA", (-5, 3, 6), 520, (1, .72, .38), 2.5, (0, 10, 0)).visible_glossy = False
    K.light("AREA", (4, 14, 5), 240, (.35, .95, .80), 2., (0, 10.5, -1.5)).visible_glossy = False

    def anim(t, lt, u):
        d = 4.2 * ease(seg(u, .08, .62))
        p.set(t, d, lerp(1.4, 2.5, ease(seg(u, .08, .7))))
        dolly(u, (-2.6, .4, 1.6), (-.6, 3.4, 4.4), (0, 11, .2), (0, 10.6, -1.6), 21, (.12, -.08))
        return {}
    return anim


def s_wins(S, T):
    """Now you are winning the fish! Burghi solemnly puts the Golden Fish into Ziad's arms and shakes his hand; the lamps throw golden confetti; Ziad is not amused."""
    c = U.Cafe("stage", 1.)
    b = U.burghi()
    z = U.ziad((.50, 1.75, 0), -.30)
    g = U.Fish(.80, (.40, 1.32, 1.0), base=False)
    D = W.Dots(150, (1, .62, .12), .6, "cnf")
    q = np.random.default_rng(4).random((150, 4))

    def anim(t, lt, u):
        c.set(t, .4)
        k = ease(seg(u, .02, .32))
        g.E.location = (lerp(-.25, .40, k), 1.26, lerp(.95, 1.02, k) + .1 * math.sin(PI * k))
        g.set(t, .3, (-.7, .3), .0)
        j = (q[:, 0] + .28 * t) % 1
        D.set(np.column_stack([3 * (q[:, 1] - .5) + .15 * np.sin(8 * j + 9 * q[:, 2]), 1.0 + 1.6 * q[:, 2], 2.9 - 2.9 * j]), .014 * (.6 + q[:, 3]) * (u > .25))
        zi(T, t, z, (.20, -.44, .98, .0, .8), (-.24, -.44, .98, .0, .8), 1, yaw=-.45 + .4 * seg(u, .6, .75), pitch=.08, brows=-.6, blink=lt - 1.)
        s = math.sin(13 * t)
        bu(T, t, lt, b, -.55, 1.65, .55, look=(.8, .3), wide=.5, brow=.8, tilt=.08 * s, arms=(2.1 + .3 * s, lerp(1.4, 2.0 + .3 * s, k)), blink=lt - .6)
        dolly(u, (-.65, -1.35, 1.25), (.35, -1.05, 1.35), (0, 1.7, 1.12), (.08, 1.7, 1.18), 21, (.05, -.05))
        return {}
    return anim


def s_down(S, T):
    """I am serious! the water goes down suddenly: a fishing boat rides happily; the sea drops away under it; for a breath it hangs in the air, the fisherman looks down, then up at us, and falls."""
    P.air("day31", 1.)
    p = Pit(U.GLASSW(2), (.3, 9.0), a=.6)
    bt = Z.Boat(.95, False)
    f = folk("sailor", (0, 0, 0), 0, .95)
    K.light("AREA", (-4, 1, 5), 420, (1, .84, .56), 2., (0, 9, .5)).visible_glossy = False

    def anim(t, lt, u):
        d = 3.0 * ease(seg(u, .20, .42))
        p.set(t, d, 2.6)
        h = p.at(.3, 9.0, t, d, 2.6)
        w = seg(u, .66, .86)
        zz = lerp(p.at(.3, 9., t, 0, 2.6) * .4 + .1, h + .15, w * w) if u > .2 else p.at(.3, 9., t, 0, 2.6) * .4 + .1
        sh = .02 * math.sin(30 * t) * (.42 < u < .66)
        bt.E.location, bt.E.rotation_euler = (.3 + sh, 9.0, zz), (.0, .06 * math.sin(2 * t), .15)
        f.R.location = (-.05 + sh, 8.95, zz + .30)
        f.pose(t, look=(0, -.9 if .42 < u < .56 else .1), wide=1. * (u > .40), brow=.9 * (u > .40), nod=.3 * (.42 < u < .56), a=(.30, -.20, .9 + .5 * (u > .56)), b=(-.30, -.20, .9 + .5 * (u > .56)), blink=9, bob=.0)
        dolly(u, (-2.3, .9, 2.4), (-1.3, 1.3, 3.0), (.1, 9, .9), (.25, 9, -.2), 21, (.05, -.05))
        return {}
    return anim


def s_mouth(S, T):
    """As if the sea opened its mouth: the pit gets lips of foam and two huge sleepy eyes above it; it yawns, a gull feather is sucked in; the mouth shuts with a splash."""
    P.air("har31", 1.25)
    p = Pit(U.GLASSW(0), (0, 9.5), a=.5)
    K.light("AREA", (-5, 1, 6), 560, (1, .72, .38), 2.5, (0, 9.5, 0)).visible_glossy = False
    Y = []
    for q in (-1, 1):
        e = K.empty("sey", (q * 1.35, 13.4, 1.4))
        ball(O.IVOR(), e, s=(.85, .40, .95))
        ld = ball(U.GLASSW(0), e, (0, -.05, .55), (.98, .52, .62))
        Y.append((e, ball(O.INK(), e, (0, -.36, -.12), (.32, .12, .38)), ld))
    D = W.Dots(560, (.80, .90, .85), .22, "lip")
    q = np.random.default_rng(3).random((560, 4))
    f = U.spray(420, 6)
    tg = ball(K.pbr("r_tng", (.40, .10, .025), .4, coat=.6, sss=.3), None, (0, 9.8, -3), (1.2, 1.5, .5))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .40)) * (1 - ease(seg(u, .74, .84)))
        r = .6 + 1.9 * k
        d = .4 + 3.4 * k
        p.set(t, d, r)
        a = 2 * PI * q[:, 0] + .4 * t
        rr = r * (1.22 + .34 * q[:, 1])
        x, y = rr * np.cos(a), 9.5 + rr * np.sin(a)
        D.set(np.column_stack([x, y, p.h(x, y, t, d, r) + .05]), .11 * (.4 + q[:, 2]) * min(1, k * 2 + .15))
        tg.location.z = -d + .75 + .10 * math.sin(3 * t)
        tg.scale = (1.0 * k + .001, 1.2 * k + .001, .45 * k + .001)
        for e, pu, ld in Y:
            e.location.z = 1.25 + .10 * math.sin(1.3 * t)
            pu.location = (.18 * math.sin(1.5 * t), -.36, -.15)
            ld.location.z = lerp(.40, .62, seg(u, .80, .88)) - .25 * k
        h = lt - .80 * lt / max(u, 1e-3)
        f(h, (0, 9.4, .1), 5.5, 1.6, (0, 0), .08)
        dolly(u, (-1.9, -1.2, 4.2), (.3, -.4, 5.0), (0, 10.5, .2), (0, 10.6, -.1), 20, (.06, -.05))
        return {}
    return anim


def s_bath(S, T):
    """I shall not swim after today: Burghi with swimming ring stands before a washing-up bowl, puts a claw tip in, takes it out again at once, and packs the ring away."""
    c = U.Cafe("window", .95)
    b = U.burghi()
    rg = ring(U.TERRA(), None, r=.34, w=.09)
    V.lathe("bwl", [(.0, .0), (.30, .0), (.42, .22), (.46, .23), (.44, .20), (.31, .03), (0, .03)], U.SAFF(), None, n=80).location = (.48, 1.45, .0)
    g, h = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 20))
    wt = K.mesh("bww", np.zeros((1200, 3)), OK.grid(60, 20), U.GLASSW(2), None)
    e = [K.empty("bwe", (.48 + q * .10, 1.18, .22)) for q in (-1, 1)]
    for y in e:
        ball(O.IVOR(), y, s=(.055, .03, .065))
        ball(O.INK(), y, (0, -.022, .008), (.022, .012, .027))

    def anim(t, lt, u):
        c.set(t)
        dp = math.sin(PI * seg(u, .15, .42))
        r = .405 * h
        A.put(wt, np.stack([.48 + r * np.cos(g), 1.45 + r * np.sin(g), .185 + .012 * np.cos(30 * r - 9 * t) * (.2 + dp)], -1).reshape(-1, 3))
        for y in e:
            y.scale.z = max(.05, ease(seg(u, .36, .46)))
        k = ease(seg(u, .46, .60))
        bu(T, t, lt, b, lerp(-.05, -.45, k), 1.55, .65, look=(.7, -.7 + .5 * k), wide=.3 + .7 * k, brow=.6, tilt=.12 * dp - .10 * k, nod=.10 * dp, arms=(1.3, 1.5 - .7 * dp + .8 * k), blink=lt - .5, shake=k * .5)
        rg.location, rg.rotation_euler = (lerp(-.05, -.45, k), 1.55, .66 + .02 * math.sin(3 * t)), (.05, .10 * math.sin(2 * t), 0)
        dolly(u, (-.85, -1.05, 1.35), (.35, -1.15, 1.05), (.05, 1.6, .82), (.05, 1.6, .85), 21, (.05, -.05))
        return {}
    return anim


def s_buoy(S, T):
    """A lonely buoy: grey sea to the horizon; one yellow dot; the camera glides over the swells to it; its bell rings; it looks left, right: nobody."""
    P.air("sto31", 1.35)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (-6, 110), (210, 190), 0., 0, pw=1.7)
    b = U.Buoy(1.15)
    K.light("AREA", (-3, 2.5, 4), 260, (1, .82, .54), 2., (0, 9, .5)).visible_glossy = False

    def anim(t, lt, u):
        o.set(t, .8)
        o.ride(b.E, .3, 9, .2, .7, .05)
        b.set(t, (.9 * math.sin(1.8 * t), .1), .2, 1., (lt - .8) % 2.6)
        cam((lerp(-3.0, -.8, u), lerp(-3.0, 4.3, ease(u)), lerp(3.4, 1.5, u)), (lerp(0, .25, u), 9, lerp(1.0, .75, u)), 22, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_lonely(S, T):
    """Near Canada: the globe on the cafe table, the coast in front; Ziad sticks a yellow pin in the blue; the pin has eyes."""
    c = U.Cafe("window", .85)
    U.barrel((.38, 1.55, 0), 1.1)
    e = G.earth((.38, 1.50, 1.30), .54)
    G.aim(e, -138, 38, (-.15, -1, .10))
    ring(O.BRASS(), None, (.38, 1.50, 1.30), .60, .014, (PI / 2, 0, 0))
    V.lathe("gst", [(.0, 0), (.24, .0), (.22, .04), (.05, .08), (.04, .12), (0, .14)], O.WOOD(0), None, n=60).location = (.38, 1.50, .705)
    z = U.ziad((-.45, 1.65, 0), .40)
    d = e.rotation_euler.to_matrix() @ G.unit(-133, 49)
    pt = np.array([.38, 1.50, 1.30]) + .54 * np.array(d)
    b = U.Buoy(.16)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .15, .50))
        p = pt + np.array([-.10, -.45, .10]) * (1 - k)
        b.E.location = p
        b.E.rotation_euler = (.35 * k, -.1 * k, 0)
        b.set(t, (.6 * math.sin(3 * t), .2), .5, 1., (lt - 1.2) % 2.)
        zi(T, t, z, (lerp(.42, .52, k), -.42, 1.42, 0, .2), RR, 1, yaw=.42, pitch=.02, brows=.3, blink=lt - 1.7)
        dolly(u, (-.65, -1.05, 1.45), (.40, -.45, 1.50), (.02, 1.6, 1.30), (.28, 1.45, 1.42), 22, (.05, -.05))
        return {}
    return anim


def s_poor(S, T):
    """Poor thing: Burghi rows over in a washing-up bowl and gives the buoy a scarf; the buoy bends towards him, a drop in its eye."""
    P.air("sto31", 1.45)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (-5, 90), (200, 180), -.10, 0, pw=1.7)
    b = U.Buoy(1.05)
    r = U.burghi()
    bw = K.empty("bwl", (0, 0, 0))
    V.lathe("bwl", [(.0, .0), (.36, .0), (.50, .26), (.54, .27), (.52, .24), (.37, .03), (0, .03)], U.TERRA(), bw, n=80)
    n = 50
    sc = K.mesh("scf", np.zeros((n * 2, 3)), OK.grid(n, 2), U.TERRA(), None)
    sc.modifiers.new("t", "SOLIDIFY").thickness = .015
    K.light("AREA", (-2.6, .6, 3.4), 190, (1, .82, .54), 1.4, (0, 5, .7)).visible_glossy = False
    dr = ball(K.pbr("r_tea", (.35, .75, .72), .05, coat=1.), None, s=(.030, .030, .040))

    def anim(t, lt, u):
        o.set(t, .40)
        o.ride(b.E, .75, 5.2, -.25, .4, .05)
        b.E.rotation_euler.y -= .20 * ease(seg(u, .35, .7))
        b.set(t, (-.8, .1), .5, 1., (lt - .8) % 2.2)
        k = ease(seg(u, .0, .35))
        x = lerp(-1.6, -.55, k)
        h = o.at(x, 5.0)
        bw.location, bw.rotation_euler = (x, 5.0, h - .10), (.05 * math.sin(2 * t), .06 * math.sin(1.7 * t), 0)
        bu(T, t, lt, r, x, 5.0, .70, z=h - .02, look=(.9, -.1), wide=.3, brow=.9, tilt=.08 * math.sin(1.7 * t), arms=(1.5, 1.8 + .3 * k), blink=lt - 1.)
        s = np.linspace(0, 1, n)
        a = 2 * PI * np.minimum(s * 1.6, 1.15) - 1.2
        w = ease(seg(u, .30, .55))
        c = np.array([.75, 5.2, o.at(.75, 5.2) + .50])
        rr = .34
        P0 = np.stack([c[0] + rr * np.cos(a) - .10, c[1] + rr * np.sin(a), c[2] + .02 * np.sin(7 * s) - .50 * np.clip(s - .72, 0, 1)], -1)
        P1 = np.stack([x + .35 + .30 * s, 4.75 + 0 * s, h + .85 - .5 * (s - .5) ** 2 + .03 * np.sin(9 * s + 5 * t)], -1)
        p = P1 + (P0 - P1) * w
        A.put(sc, np.concatenate([p - [0, 0, .055], p + [0, 0, .055]]))
        q = seg(u, .62, .95)
        dr.location = (.75 - .22, 4.68, c[2] - .30 - .35 * q * q) if q > 0 else (0, -30, 0)
        dolly(u, (-.9, .3, 1.45), (.30, .75, 1.20), (.0, 5, .72), (.12, 5, .72), 21, (-.06, .05))
        return {}
    return anim


def s_three(S, T):
    """Almost three times: bars of water in tall glasses on the counter: 6, 6, 6... and one as high as the lamp: 17.6; Ziad pours, it rises and rises."""
    c = U.Cafe("window", 1.)
    box(O.WOOD(1), None, (.1, 1.9, .36), (3.4, .62, .72), bevel=.02)
    z = U.ziad((-1.25, 1.62, 0), .75)
    X = (-.50, -.08, .34, .92)
    H = (.40, .36, .42, 1.18)
    WT = []
    for i, (x, h) in enumerate(zip(X, H)):
        for q in (0, 1):
            ring(U.WHITE(), None, (x, 1.85, .73 + (h + .12) * q), .15, .008)
        for j in range(4):
            a = PI / 4 + PI / 2 * j
            K.tube("gls", [(x + .15 * math.cos(a), 1.85 + .15 * math.sin(a), .73), (x + .15 * math.cos(a), 1.85 + .15 * math.sin(a), .85 + h)], .004, U.WHITE())
        w = V.lathe("wtr", [(0, 0), (.142, 0), (.142, 1.), (0, 1.)], U.GLASSW(2), None, n=60)
        w.location = (x, 1.85, .735)
        WT.append((w, h))
    U.number("6", .20, U.CREAM(), None, (-.08, 1.56, .50), ext=.02)
    N2 = U.number("17.6", .27, U.GOLD(), None, (.90, 1.56, .50), ext=.03)
    D = W.Dots(80, (.60, .90, .85), .15, "pou")
    q = np.random.default_rng(2).random((80, 3))
    jg = K.empty("jug", (0, 0, 0))
    V.lathe("jug", [(.0, 0), (.12, 0), (.15, .10), (.10, .24), (.12, .30), (.10, .29), (.08, .24), (0, .02)], U.TERRA(), jg, n=60)

    def anim(t, lt, u):
        c.set(t)
        for i, (w, h) in enumerate(WT):
            k = ease(seg(u, .0, .22)) if i < 3 else ease(seg(u, .20, .85))
            w.scale.z = max(.01, h * k * (1 + .01 * math.sin(6 * t + i)))
        s = ease(seg(u, .55, .7))
        N2.scale = (s + .001,) * 3
        top = .735 + 1.18 * ease(seg(u, .20, .85))
        on = .20 < u < .85
        jg.location, jg.rotation_euler = (.55, 1.82, 2.12), (0, lerp(.0, 1.25, ease(seg(u, .12, .24))) * (1 - ease(seg(u, .85, .95))), 0)
        j = (q[:, 0] + 1.6 * t) % 1
        D.set(np.column_stack([.86 + .06 * (q[:, 1] - .5) + .03 * j, 1.82 + .05 * (q[:, 2] - .5), 2.16 - (2.16 - top) * j]), .020 * on)
        zi(T, t, z, (.52, -.20, 1.18 + .3 * seg(u, .2, .6), 0, .3), RR, 1, yaw=.45, pitch=-.12 * u, brows=.7, blink=lt - 1.)
        dolly(u, (-.95, -1.35, 1.15), (.35, -1.45, 1.40), (-.10, 1.8, 1.08), (.15, 1.8, 1.25), 21, (.04, -.04))
        return {}
    return anim


def s_ride(S, T):
    """The buoy rides it: grey sea, the lonely buoy; a wall rises under it, lifts it high into the sky; with wide eyes it stands on the edge, rings its bell like mad and slides down behind."""
    P.air("sto31", 1.2)
    o = U.Ocean(U.GLASSW(1), (-46, 46), (-6, 90), (230, 240), 0., 500, pw=1.6)
    b = U.Buoy(1.5)
    K.light("AREA", (-7, 1, 9), 1300, (1, .82, .54), 3.5, (0, 11, 2)).visible_glossy = False
    K.light("AREA", (5, 34, 10), 2600, (.55, 1, .72), 6., (0, 14, 4)).visible_glossy = False

    def anim(t, lt, u):
        y = lerp(30, 6.5, u)
        o.set(t, .7, (5.6, y, 3.6, 5.5, .4), .0, .8)
        o.ride(b.E, .2, 12, .15, .55, .05)
        k = math.exp(-((y - 12) / 6.) ** 2)
        b.E.rotation_euler.y += .10 * math.sin(9 * t) * k
        b.set(t, (0, .6 - 1.4 * k), 1. * k, 1., 9)
        z = b.E.location.z
        cam((lerp(-2.4, -1.4, u), 1.6, lerp(1.6, 2.4, u) + .30 * z), (.15, 12, .75 + .85 * z), 21, roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_sister(S, T):
    """That is their big sister! A family photo on the pier: six small waves in a row, in the middle one three times as tall with a bow; Burghi under the black cloth of an old camera; flash."""
    P.air("day31", 1.05)
    o = U.Ocean(U.GLASSW(2), (-30, 30), (3.4, 80), (160, 140), -.30, 0, pw=1.6)
    U.planks(-3, 3.2, 6)
    K.light("AREA", (-2.4, -1.6, 3.4), 130, (1, .84, .56), 1.4, (0, 2.4, .9)).visible_glossy = False
    WV = [U.Waveling(.52, i) for i in range(6)]
    BG = U.Waveling(1.56, 0)
    bo = K.empty("bow", (.30, 0, .90), BG.E)
    bo.rotation_euler.z = PI / 2
    for q in (-1, 1):
        ball(U.TERRA(), bo, (q * .11, 0, .0), (.11, .035, .07), (0, q * .35, 0))
    ball(U.SAFF(), bo, (0, -.02, 0), (.04, .03, .04))
    b = U.burghi()
    cm = K.empty("cmr", (.98, .55, 0))
    cm.rotation_euler.z = PI - .42
    box(O.WOOD(0), cm, (0, 0, 1.08), (.26, .30, .26), bevel=.02)
    cyl(O.BRASS(), cm, (0, -.20, 1.08), .075, .12, (PI / 2, 0, 0))
    for a in (.4, 2.5, 4.6):
        K.tube("cmr", [(0, 0, .95), (.30 * math.cos(a), .30 * math.sin(a), 0)], .016, O.WOOD(1), cm)
    fl = K.light("POINT", (.7, .4, 1.6), 0, (1, .92, .75), .2)

    def anim(t, lt, u):
        o.set(t, .35)
        for i, w in enumerate(WV):
            x = (-1.62, -1.16, -.72, .72, 1.16, 1.62)[i]
            w.set(t, (.35, -.1), 1., (t + .6 * i) % 2.3, .05 * math.sin(6 * t + i))
            w.E.location = (x, 2.15, .02)
        BG.set(t, (.25, -.25), 1., (t + .3) % 2.6, .02 * math.sin(3 * t))
        BG.E.location = (0, 2.55, .02)
        h = lt - .62 * lt / max(u, 1e-3)
        fl.data.energy = 420 * math.exp(-9 * h) if h > 0 else 0
        bu(T, t, lt, b, 1.22, .18, PI - .42 + .9 * ease(seg(u, .72, .85)), look=(0, 0), wide=.3, brow=.6, tilt=.06 * math.sin(4 * t), arms=(1.9, 2.0), blink=9)
        dolly(u, (-.65, -2.05, 1.35), (.15, -2.3, 1.25), (.05, 2, .92), (.10, 2, .95), 21, (.04, -.04))
        return {}
    return anim
