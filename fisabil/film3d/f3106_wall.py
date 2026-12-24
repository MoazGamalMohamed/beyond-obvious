"""FILM 31, scene 6: the green wall.

Lines: 0 Z these are big waves, about twelve metres | 1 B that is a lot! I want to get off! | 2 Z at about half past three... and the sea goes down | 3 B Ziad... why is the horizon higher than we are? | 4 Z because it is not the horizon... | 5 B a wave as high as a house! | 6 Z twenty five and a half metres! twice all that is around it! | 7 B the captain was telling the truth! | 8 Z and after moments... as if it had never been"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_deck)), dict(t0=w(1) - .3, f=live(s_off)), dict(t0=w(2) - .3, f=live(s_drain)), dict(t0=g(2, .55), f=live(s_down)),
            dict(t0=w(3) - .3, f=live(s_horizon)), dict(t0=w(4) - .3, f=live(s_not)), dict(t0=e(4) + .25, f=live(s_wall)), dict(t0=w(5) - .1, f=live(s_run)),
            dict(t0=e(5) + .30, f=live(s_strike)), dict(t0=w(6) - .3, f=live(s_twice)), dict(t0=w(7) - .3, f=live(s_truth)), dict(t0=w(8) - .3, f=live(s_gone))]


def deck(k=1., look="sto31", w=5., y=2.9, floor=True):
    """The edge of the platform deck: steel plates, a yellow rail, lamps; the sea far below and out to the horizon. Returns nothing."""
    P.air(look, 1.)
    if floor:
        box(K.pbr("r_dck", (.14, .15, .13), .6, bump=1.2, bscale=26, col2=(.20, .13, .07), cscale=1.5, coat=.5), None, (0, -.6, -.06), (2 * w, 2 * (y + .6), .12), bevel=0)
    for i in range(9):
        K.tube("ral", [(-w + w / 4 * i, y, 0), (-w + w / 4 * i, y, .95)], .028, U.SAFF())
    for z in (.50, .95):
        K.tube("ral", [(-w, y, z), (w, y, z)], .030, U.SAFF())
    K.light("AREA", (-2.4, -1.8, 3), 115 * k, (1, .80, .50), 1.2, (0, 1.7, 1.2)).visible_glossy = False
    K.light("AREA", (2.6, .6, 3.), 60 * k, (.60, .95, .85), 1.2, (0, 1.7, 1.2)).visible_glossy = False


def s_deck(S, T):
    """Big waves, about twelve metres: from the deck one looks over the rail into green valleys; the platform trembles, spray flies over the rail; Ziad holds on."""
    deck()
    o = U.Ocean(U.GLASSW(1), (-60, 60), (3.6, 160), (220, 200), -4.2, 0, pw=1.8)
    z = U.ziad((-.62, 2.05, 0), .25)
    rn = U.rain(420, ((-5, 5), (.0, 10), (-1, 6)), slant=.8)
    f = U.spray(280, 4)

    def anim(t, lt, u):
        o.set(t, 3.4)
        rn(t)
        f((lt + .9) % 1.9, (1.0, 3.3, -.6), 5.2, 1.6, (-.8, -1.2), .035)
        s = .012 * math.sin(23 * t)
        zi(T, t, z, (.44, -.30, 1.05, .1, .3), (-.36, -.30, 1.02, .1, .3), 1, yaw=.5 * math.sin(.7 * lt), pitch=.05, brows=-.3, blink=lt - 2.)
        dolly(u, (.85, -1.35, 1.75 + s), (-.35, -.75, 1.55 + s), (-.1, 2.6, 1.15), (-.1, 2.6, 1.15), 20, (-.10, .08))
        return {}
    return anim


def s_off(S, T):
    """That is a lot! I want to get off! Burghi hangs horizontally on the rail like a flag in the wind, his hat pulls at his chin."""
    deck()
    o = U.Ocean(U.GLASSW(1), (-60, 60), (3.6, 160), (200, 180), -4.2, 0, pw=1.8)
    b = U.burghi()
    rn = U.rain(420, ((-5, 5), (.0, 8), (-1, 6)), slant=1.3)

    def anim(t, lt, u):
        o.set(t, 3.4)
        rn(t)
        s = math.sin(13 * t)
        bu(T, t, lt, b, .35, 2.45, .25, z=.62 + .05 * s, look=(-.6, .2), wide=1., brow=-1, tilt=.10 * s, arms=(2.4, 2.5), blink=9, shake=1.)
        b.rotation_euler = (.0, 1.12 + .09 * s, .10)
        dolly(u, (-.95, -.75, 1.25), (.25, -.45, 1.45), (.45, 2.4, 1.05), (.55, 2.4, 1.05), 21, (.09, -.08))
        return {}
    return anim


def s_drain(S, T):
    """About half past three: the round clock on the crane mast, drops run over its glass; its hand jumps to the half hour; and suddenly it does not rain any more."""
    P.air("sto31", .9)
    U.Ocean(U.GLASSW(1), (-60, 60), (4, 160), (150, 130), -3., 0, pw=1.8).set(0, 1.2)
    e = K.empty("clk", (.12, 2.2, 1.55))
    e.scale = (1.25,) * 3
    K.tube("clk", [(0, .12, -3), (0, .12, 2.)], .09, U.STEEL(), e)
    cyl(U.STEEL(), e, r=.60, h=.16, rot=(PI / 2, 0, 0), n=100, bevel=.02)
    cyl(U.CREAM(), e, (0, -.085, 0), .54, .01, (PI / 2, 0, 0), 100, 0)
    ring(O.BRASS(), e, (0, -.09, 0), .55, .022, (PI / 2, 0, 0))
    for i in range(12):
        a = PI / 6 * i
        box(O.INK(), e, (.45 * math.sin(a), -.095, .45 * math.cos(a)), (.022 if i % 3 else .036, .008, .07 if i % 3 else .11), (0, a, 0), bevel=0)
    H1, H2 = K.empty("h1", (0, -.105, 0), e), K.empty("h2", (0, -.115, 0), e)
    box(O.INK(), H1, (0, 0, .12), (.036, .010, .28), bevel=0)
    box(U.TERRA(), H2, (0, 0, .18), (.022, .010, .42), bevel=0)
    cyl(O.BRASS(), e, (0, -.12, 0), .03, .02, (PI / 2, 0, 0))
    K.light("AREA", (-1.6, -1.6, 2.8), 90, (1, .80, .50), 1., (0, 2.2, 1.5)).visible_glossy = False
    rn = U.rain(420, ((-3, 3), (.2, 6), (-1, 5)), slant=.6)
    D = W.Dots(60, (.72, .86, .80), .15, "dro")
    q = np.random.default_rng(3).random((60, 3))

    def anim(t, lt, u):
        rn(t, 1 - seg(u, .55, .8))
        m = math.floor(3.0 * lt) / 60 + 25 / 60 - .012
        m = min(m, .5)
        H1.rotation_euler.y, H2.rotation_euler.y = 2 * PI * (3 + m) / 12, 2 * PI * m
        j = (q[:, 1] + .12 * t * (.5 + q[:, 2])) % 1
        x, z = 1.2 * (q[:, 0] - .5), .6 - 1.2 * j
        D.set(np.column_stack([.12 + x, np.full(60, 2.045), 1.55 + z]), .008 * (.5 + q[:, 2]) * (x * x + z * z < .42))
        dolly(u, (-.75, -.45, 1.15), (.05, .10, 1.50), (.08, 2.2, 1.50), (.12, 2.2, 1.55), 21, (-.06, .04))
        return {}
    return anim


def s_down(S, T):
    """And the sea goes down: at the steel leg the water sinks and sinks; mussels and weed that have never seen air stand bare; silence."""
    P.air("sto31", .95)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (-6, 120), (200, 180), 0., 0, pw=1.8)
    r = U.Rig((.6, 10, .4), 1.1, low=-16)
    K.light("AREA", (-4, 1, 4), 300, (1, .82, .56), 2., (0, 9, 0)).visible_glossy = False
    q = np.random.default_rng(4).random((260, 4))
    D = W.Dots(260, (.030, .045, .055), 0, "mus")
    a = 2 * PI * q[:, 0]
    sd = np.where(q[:, 3] > .5, 1, -1)
    D.set(np.column_stack([.6 + 2.64 * sd + .28 * np.cos(a), 10 - 1.76 + .28 * np.sin(a), -.6 - 6.5 * q[:, 1]]), .05 + .05 * q[:, 2])

    def anim(t, lt, u):
        k = ease(seg(u, .02, .95))
        o.z = lerp(-.1, -6.4, k)
        o.set(t, lerp(1.1, .35, k))
        r.L.set(t, length=4.6 - o.z / 1.1)
        dolly(u, (-2.2, .4, 2.0), (-1.7, 1.0, -.4), (.2, 10, 1.2), (.3, 10, -3.4), 20, (.05, -.05))
        return {}
    return anim


def s_horizon(S, T):
    """Why is the horizon higher than we are? Burghi and Ziad side by side at the rail from behind; in front of them a dark straight edge, and it is above their heads."""
    deck(.6)
    o = U.Ocean(U.GLASSW(1), (-90, 90), (3.6, 190), (230, 220), -9., 0, pw=1.5)
    b = U.burghi()
    z = U.ziad((.52, 2.2, 0), PI - .10)

    def anim(t, lt, u):
        o.set(t, .45, (lerp(14.5, 20.5, u), lerp(82, 62, u), 13., 26., .12), 0., 0.)
        bu(T, t, lt, b, -.42, 2.2, PI + .12 + .55 * ease(seg(u, .45, .7)), look=(.3, .5), wide=.8, brow=-1, nod=-.10, arms=(1.3, 1.3 + .9 * ease(seg(u, .2, .4))), blink=lt - 1.)
        zi(T, t, z, (.36, -.40, 1.02, .1, .3), (-.36, -.40, 1.02, .1, .3), 1, yaw=.0, pitch=-.12 * u, brows=.6, blink=9)
        dolly(u, (.35, -1.45, 1.35), (-.05, -.85, 1.28), (0, 4, 1.45), (0, 4, 1.62), 20, (-.02, .02))
        return {}
    return anim


def s_not(S, T):
    """Because it is not the horizon... close on Ziad's face from below, grey green light climbs over it; a drop hangs on his chin; his eyes go up, and up."""
    P.air("sto31", .7)
    z = U.ziad((0, 1.9, 0), .10)
    l = K.light("AREA", (1.8, -.6, .6), 45, (.35, 1, .78), 1.2, (0, 1.8, 1.5))
    K.light("AREA", (-1.7, -.8, 2.6), 34, (1, .78, .50), 1., (0, 1.8, 1.5)).visible_glossy = False
    for x in (.50, .95):
        K.tube("ral", [(-4, 1.25, x), (4, 1.25, x)], .030, U.SAFF())

    def anim(t, lt, u):
        l.location.z = lerp(-.4, 3.2, u)
        l.data.energy = lerp(18, 80, u)
        zi(T, t, z, (.30, -.50, 1.03, .1, .3), (-.30, -.50, 1.03, .1, .3), 1, yaw=-.12, pitch=lerp(.04, -.30, ease(u)), brows=.2 + .8 * u, blink=lt - .5)
        dolly(u, (.42, .35, 1.42), (.12, .52, 1.36), (.02, 1.85, 1.50), (0, 1.85, 1.53), 24, (.04, -.04))
        return {}
    return anim


def s_wall(S, T):
    """No word. The whole picture: the platform small on its thin legs, and behind it, over it, a wall of green glass with a white edge, with the last light shining through its top."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-70, 70), (-6, 110), (250, 240), 0., 1100, pw=1.5)
    r = U.Rig((3.4, 24, .4), .82)
    K.light("AREA", (-12, 8, 16), 4200, (1, .84, .58), 5., (0, 30, 6)).visible_glossy = False
    K.light("AREA", (6, 60, 16), 9000, (.55, 1, .72), 8., (0, 36, 9)).visible_glossy = False

    def anim(t, lt, u):
        o.set(t, 1.0, (lerp(11.5, 16.0, ease(u)), lerp(48, 35.5, u), 5.0, 14., .5), .62, 1.1)
        r.L.set(t, length=4.6)
        dolly(u, (-5.0, -3.0, 1.6), (-3.6, -.5, 1.15), (.8, 26, 5.4), (1.2, 26, 7.4), 19, (-.05, .07))
        return {}
    return anim


def s_run(S, T):
    """A wave as high as a house! Burghi runs over the deck towards us, the wall fills the whole sky behind him, his wheel slips on the wet steel."""
    deck(1.)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (3.6, 90), (230, 200), -8., 900, pw=1.5)
    K.light("AREA", (0, 40, 14), 5000, (.55, 1, .72), 7., (0, 14, 3)).visible_glossy = False
    b = U.burghi()

    def anim(t, lt, u):
        o.set(t, .8, (lerp(16.5, 20.5, u), lerp(29, 19, u), 4.6, 10., .3), .62, 1.1)
        s = math.sin(15 * t)
        bu(T, t, lt, b, .5 * math.sin(2.6 * lt), lerp(2.1, 1.0, u), .30 * math.sin(2.6 * lt + 1), z=.05 * abs(s), look=(.9 * math.sin(5 * lt), .5), wide=1., brow=-1, tilt=.14 * s, arms=(2.6 + .3 * s, 2.6 - .3 * s), blink=9, shake=.8)
        dolly(u, (-.55, -1.55, .55), (.25, -1.95, .75), (0, 1.9, 1.40), (0, 1.7, 1.55), 18, (.09, -.09))
        return {}
    return anim


def s_strike(S, T):
    """It strikes: white water shoots up the legs against the deck; everything shakes; for a moment there is only foam, and in the middle of it the orange line of the laser goes on."""
    P.air("sto31", 1.)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (-5, 100), (240, 220), 0., 900, pw=1.6)
    r = U.Rig((.4, 15, .8), 1.15)
    K.light("AREA", (-7, 4, 9), 1700, (1, .84, .58), 4., (0, 15, 5)).visible_glossy = False
    K.light("AREA", (6, 40, 14), 4200, (.55, 1, .72), 7., (0, 20, 6)).visible_glossy = False
    f = [U.spray(520, 11 + i) for i in range(4)]

    def anim(t, lt, u):
        y = lerp(25, 6.5, u)
        o.set(t, 1.0, (lerp(8.6, 5.6, seg(u, .5, 1)), y, 3.4, 7., .4), .5, 1.2)
        r.L.set(t, (.2 * math.sin(9 * t), 0), 0., length=3.4)
        for i, w in enumerate(f):
            w(lt - (.30 + .16 * i) * lt / max(u, 1e-3), ((-2.4, 2.9, .4, -.6)[i], 12.6 + .5 * (i % 2), 4.6), 8.5, 5.0, (0, -2.2), .13)
        s = .05 * math.exp(-1.5 * abs(u - .45) * 4)
        cam((lerp(-3.2, -1.9, u) + s * math.sin(47 * t), .2, lerp(2.8, 4.0, u) + s * math.sin(41 * t)), (.3, 15, lerp(5.6, 5.6, u)), 20, roll=lerp(.08, -.09, u) + .3 * s * math.sin(31 * t))
        return {}
    return anim


def s_twice(S, T):
    """Twenty five and a half metres, twice all that is round it: the sea as a paper model on the cafe stage: ten small waves of glass, one after another, and in the middle the giant; golden numbers 12 and 25.6 come up beside them; Ziad reaches only to its foot."""
    c = U.Cafe("stage", .75)
    x = np.linspace(-2.1, 2.1, 420)
    n = len(x)
    o = K.mesh("gls", np.zeros((n * 4, 3)), OK.grid(n, 4), K.pbr("r_gwv", (.012, .20, .15), .08, coat=1., sss=.1, col2=(.03, .34, .24), cscale=.8), None)
    box(O.WOOD(2), None, (0, 1.95, .16), (4.4, .62, .32), bevel=.02)
    N1 = U.number("12", .30, U.CREAM(), None, (-1.02, 1.52, 1.12), ext=.03)
    N2 = U.number("25.6", .42, U.GOLD(), None, (.95, 1.55, 2.05), ext=.04)
    z = U.ziad((-2.0, 1.25, 0), .5)
    L_ = K.tube("mrk", [(.42, 1.6, .34), (.42, 1.6, 2.32)], .010, U.GOLD())

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .05, .45))
        q = ease(seg(u, .30, .72))
        h = .10 + .42 * k * (.5 + .5 * np.sin(8.5 * x - 1.4 * t)) * (1 - .8 * np.exp(-(x / .45) ** 2)) + 1.86 * q * np.exp(-np.where(x < 0, (np.abs(x) / .20) ** 1.7, (np.abs(x) / .27) ** 1.9))
        A.put(o, np.concatenate([np.stack([x, 0 * x + a, .32 + b], -1) for a, b in ((1.70, 0 * x), (1.70, h), (2.18, h), (2.18, 0 * x))]))
        N1.scale = (ease(seg(u, .12, .25)) + .001,) * 3
        N2.scale = (ease(seg(u, .55, .68)) * (1 + .04 * math.sin(4 * t)) + .001,) * 3
        L_.scale.z = max(.001, q)
        zi(T, t, z, (.44, -.28, 1.40, .0, .2), RR, 1, yaw=.45, pitch=-.08 * q, brows=.8, blink=lt - 1.8)
        dolly(u, (-.95, -1.55, 1.05), (.15, -1.95, 1.35), (-.35, 1.8, 1.05), (-.05, 1.8, 1.30), 21, (.04, -.04))
        return {}
    return anim


def s_truth(S, T):
    """The captain was telling the truth! In the cafe Burghi, dripping, runs into the picture and hugs the captain, who still holds the fish; the fish spits water."""
    c = U.Cafe("stage", 1.)
    f = folk("captain", (.36, 1.85, 0), -.15, .98)
    g = U.Fish(.80, (.36, 1.42, .80), base=False)
    b = U.burghi()
    w = U.spray(130, 9, (.62, .88, .84))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .02, .28))
        s = math.sin(8 * t) * math.exp(-1.5 * max(0, lt - .8))
        f.pose(t, look=(-.6, .1), wide=.7, brow=.6, lean=.0, tilt=.10 * s, a=(.20, -.36, .80), b=(-.20, -.36, .80), blink=lt - 1.7)
        g.E.location = (.36 + .01 * s, 1.40, .84)
        g.set(t, .8, (.0, .3), .15)
        w((lt - .9) % 1.6 if lt > .9 else 0, (.12, 1.36, .85), 2.2, .25, (-1.0, -.4), .018)
        bu(T, t, lt, b, lerp(-1.9, -.28, k), 1.72, lerp(1.2, .55, k), z=.10 * abs(math.sin(9 * lt)) * (k < 1), look=(.7, .4 - .4 * seg(u, .6, .8)), wide=.6, brow=.2, tilt=-.12 * k, arms=(1.4 + .6 * k, 2.0), blink=lt - 1.2)
        dolly(u, (.75, -1.15, 1.35), (-.15, -.75, 1.25), (-.05, 1.75, 1.05), (.05, 1.75, 1.08), 21, (-.06, .05))
        return {}
    return anim


def s_gone(S, T):
    """As if it had never been: the grey sea rolls on in its old way, the platform stands; a single yellow rubber boot turns on the water where the giant was."""
    P.air("sto31", 1.1)
    o = U.Ocean(U.GLASSW(1), (-50, 50), (-5, 120), (230, 200), 0., 0, pw=1.8)
    r = U.Rig((3.8, 26, .4), 1.)
    K.light("AREA", (-4, -1, 5), 260, (1, .84, .58), 2., (0, 6, 0)).visible_glossy = False
    e = K.empty("bot", (0, 0, 0))
    V.lathe("bot", [(.13, 0), (.16, .04), (.14, .32), (.17, .62), (.15, .62), (.12, .32), (0, .30)], U.SAFF(), e, n=60)
    ball(U.SAFF(), e, (0, -.17, .08), (.14, .24, .10))

    def anim(t, lt, u):
        o.set(t, .9)
        r.L.set(t, length=4.7)
        o.ride(e, -.35, 5.2, .5 * lt, 1., -.08)
        e.rotation_euler.x += .35
        dolly(u, (-1.5, .8, .95), (-.75, 1.2, 1.35), (-.1, 6, .55), (.5, 12, 1.7), 21, (.05, -.03))
        return {}
    return anim
