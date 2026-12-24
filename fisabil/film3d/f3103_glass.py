"""FILM 31, scene 3: 1861, a lighthouse sixty metres above the sea: who broke the glass?

Lines: 0 Z come to this lighthouse, on a small island near Ireland | 1 B it is very high! | 2 Z it stands about sixty metres above the sea | 3 B only the birds reach us here! | 4 Z and on a noon in March... the glass broke, twenty three panes! | 5 B I did not play ball! | 6 Z and the water came down the stairs like a waterfall | 7 B water? above sixty metres?! | 8 Z and they could not open the door, so they drilled holes in it to let the sea out! | 9 B this is the best lie so far! | 10 Z Burghi... glass does not lie"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fly)), dict(t0=w(1) - .3, f=live(s_up)), dict(t0=w(2) - .3, f=live(s_sixty)), dict(t0=w(3) - .3, f=live(s_birds)),
            dict(t0=w(4) - .3, f=live(s_room)), dict(t0=g(4, .50), f=live(s_break)), dict(t0=w(5) - .3, f=live(s_ball)), dict(t0=w(6) - .3, f=live(s_stairs)),
            dict(t0=w(7) - .3, f=live(s_above)), dict(t0=w(8) - .3, f=live(s_door)), dict(t0=g(8, .55), f=live(s_drill)), dict(t0=w(9) - .3, f=live(s_best)),
            dict(t0=w(10) - .3, f=live(s_shard))]


def cliff(o=None, look="day31", h=9., foam=0):
    """The island: a high rock, the tower on it; the sea far below. Returns (ocean, tower parts, top z)."""
    P.air(look, 1.)
    s = U.Ocean(U.GLASSW(2), (-60, 60), (-6, 140), (200, 170), 0., foam, pw=1.8)
    U.skerry((1.5, 26, 0), 6.2, h, 2)
    U.skerry((-6, 38, -1), 4.0, 5., 5)
    L_ = U.lighthouse(None, (1.2, 25.5, h * 1.0 - .35), 1.15)
    return s, L_


def gulls(n=9, seed=3):
    """Small white birds as bent wings. set(t, c, r)."""
    q = np.random.default_rng(seed).random((n, 4))
    m = U.WHITE()
    B4 = []
    for i in range(n):
        e = K.empty("gul", (0, 0, 0))
        ball(m, e, s=(.16, .05, .05))
        W2 = []
        for s in (-1, 1):
            o = K.mesh("gul", [(-.05, 0, 0), (.09, 0, 0), (.05, s * .26, .02), (-.05, s * .24, .02), (-.10, s * .52, 0)], [(0, 1, 2, 3), (3, 2, 4)], m, e, smooth=False)
            o.modifiers.new("t", "SOLIDIFY").thickness = .012
            W2.append((o, s))
        B4.append((e, W2))

    def f(t, c, r=3., s=1.):
        for i, (e, W2) in enumerate(B4):
            a = 2 * PI * q[i, 0] + (.35 + .25 * q[i, 1]) * t
            R_ = r * (.6 + .8 * q[i, 2])
            e.location = (c[0] + R_ * math.cos(a), c[1] + .6 * R_ * math.sin(a), c[2] + r * .5 * (q[i, 3] - .5) + .15 * math.sin(1.3 * t + i))
            e.rotation_euler, e.scale = (.35, 0, a + PI / 2), (s,) * 3
            for o, w in W2:
                o.rotation_euler.x = w * (.25 + .5 * math.sin(7 * t + 2 * i))
    return f


def s_fly(S, T):
    """The camera flies low over blue swells towards a high rock; on it a cream tower with rust bands; birds round it."""
    s, L_ = cliff()
    g = gulls(10)

    def anim(t, lt, u):
        s.set(t, .8)
        L_[3].rotation_euler.z = 1.1 * t
        g(t, (1.2, 24, 12), 5., 1.5)
        dolly(u, (-9, -4, 1.4), (-4.5, 6, 4.2), (.6, 25, 6.0), (1., 25, 8.6), 21, (.10, -.04))
        return {}
    return anim


def s_up(S, T):
    """It is very high! From below, along the wall: Burghi in front of the door bends back until his hat nearly falls."""
    P.air("day31", 1.)
    U.lighthouse(None, (.35, 3.6, 0), 1.5)
    K.mesh("grd", [(-30, -5, 0), (30, -5, 0), (30, 40, 0), (-30, 40, 0)], [(0, 1, 2, 3)], K.pbr("r_grs", (.17, .19, .055), .95, bump=1.3, bscale=26, col2=(.28, .22, .09), cscale=5), None)
    b = U.burghi()
    g = gulls(6, 5)

    def anim(t, lt, u):
        g(t, (.6, 4, 7.4), 2.4, .8)
        k = ease(seg(u, .05, .6))
        bu(T, t, lt, b, -.85, 1.75, PI + .55, look=(0, 1), wide=.8 * k, brow=-.4, nod=-.55 * k, arms=(1.4 + .7 * k, 1.4 + .7 * k), blink=lt - .4)
        dolly(u, (-1.8, -.80, .30), (-1.35, -.55, .55), (-.15, 2.4, 1.6), (.1, 2.6, 3.3), 18, (.08, -.06))
        return {}
    return anim


def s_sixty(S, T):
    """About sixty metres above the sea: a side view of the rock; a rope with knots runs from the water up to the lamp; the camera climbs along it; Ziad leans over the rail on top."""
    s, L_ = cliff()
    K.tube("mrp", [(-3.4, 19.5, z) for z in np.linspace(0, 13.8, 30)], .035, U.SAFF())
    for i in range(7):
        ball(U.TERRA(), None, (-3.4, 19.5, 2.25 * i + .1), .13)
    U.number("60", 1.5, U.GOLD(), None, (-5.0, 19.5, 12.3), ext=.10)
    g = gulls(8, 7)

    def anim(t, lt, u):
        s.set(t, .8)
        L_[3].rotation_euler.z = 1.1 * t
        g(t, (-1, 22, 6 + 6 * u), 4., 1.2)
        k = ease(seg(u, .0, .9))
        cam((lerp(-3.4, -4.6, k), lerp(7.5, 3.5, k), lerp(1.2, 11.5, k)), (lerp(-2.4, -1.6, k), 22, lerp(1.5, 11.0, k)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_birds(S, T):
    """Only the birds reach us here! On the gallery at the top: Burghi at the rail, a white bird lands on his hat and looks into his face."""
    P.air("day31", 1.)
    s = U.Ocean(U.GLASSW(2), (-90, 90), (6, 200), (150, 130), -16., 0, pw=1.6)
    U.planks(-2, 2.3, 4, across=True)
    for i in range(13):
        K.tube("ral", [(-3.6 + .6 * i, 2.3, 0), (-3.6 + .6 * i, 2.3, .82)], .020, U.IRON())
    for z in (.45, .82):
        K.tube("ral", [(-4, 2.3, z), (4, 2.3, z)], .026, U.IRON())
    K.light("AREA", (-2.5, -1.8, 3), 90, (1, .86, .60), 1.2, (0, 1.6, 1.2)).visible_glossy = False
    b = U.burghi()
    g = gulls(7, 9)
    e = K.empty("brd", (0, 0, 0))
    ball(U.WHITE(), e, (0, 0, .10), (.075, .13, .075))
    ball(U.WHITE(), e, (0, -.12, .21), .058)
    K.tube("brd", [(0, -.17, .205), (0, -.25, .195)], .015, U.SAFF(), e, [1.2, .2])
    for q in (-1, 1):
        ball(O.INK(), e, (q * .044, -.145, .225), .012)
        K.tube("brd", [(q * .03, 0, .05), (q * .03, 0, 0)], .008, U.SAFF(), e)
        ball(K.pbr("r_wng", (.42, .44, .42), .8), e, (q * .072, .03, .11), (.016, .13, .05))

    def anim(t, lt, u):
        s.set(t, .8)
        g(t, (0, 9, 1.6), 3.5, .8)
        k = ease(seg(u, .25, .55))
        bu(T, t, lt, b, -.1, 1.72, .10, look=(.2 * math.sin(t), .2 + .8 * k), wide=.3 + .5 * k, brow=.5, arms=(1.3, 1.6), blink=lt - .6)
        e.location, e.rotation_euler = (lerp(1.7, -.10, k), 1.68, lerp(2.5, 1.70, k) + .02 * math.sin(3 * t)), (.45 * k, 0, -.25)
        dolly(u, (.70, -.95, 1.45), (-.30, -.65, 1.35), (0, 1.7, 1.30), (-.05, 1.7, 1.32), 21, (-.05, .05))
        return {}
    return anim


def s_room(S, T):
    """A noon in March: inside the lamp room, clean panes all round, the big glass lens turns quietly; far out on the sea a dark line."""
    P.air("day31", .9)
    s = U.Ocean(U.GLASSW(2), (-90, 90), (8, 200), (160, 150), -9., 300, pw=1.6)
    U.planks(-2, 2.6, 4, across=True)
    PN = K.pbr("r_pan", (.75, .90, .86), .04, alpha=.16, coat=1.)
    for i in range(7):
        x = -3. + 1. * i
        K.tube("frm", [(x, 2.6, 0), (x, 2.6, 3)], .035, U.IRON())
        for j in range(3):
            box(PN, None, (x + .5, 2.6, .5 + j), (.94, .012, .94), bevel=0)
            K.tube("frm", [(x, 2.6, j), (x + 1, 2.6, j)], .025, U.IRON())
    L_ = K.empty("lns", (.55, 1.7, 0))
    V.lathe("lns", [(0, 0), (.30, 0), (.26, .06), (.12, .12), (.10, .70), (.22, .78), (0, .78)], O.BRASS(), L_, n=60)
    gl = K.pbr("r_lng", (.80, .92, .86), .05, alpha=.30, coat=1.)
    for j in range(9):
        z = .88 + .10 * j
        V.lathe("lns", [(.30 - .010 * abs(j - 4) ** 1.6, z), (.36 - .012 * abs(j - 4) ** 1.6, z + .045), (.30 - .010 * abs(j - 4) ** 1.6, z + .09)], gl, L_, n=60)
    for i in range(6):
        a = PI / 3 * i
        K.tube("lns", [(.30 * math.cos(a), .30 * math.sin(a), .80), (.37 * math.cos(a), .37 * math.sin(a), 1.30), (.30 * math.cos(a), .30 * math.sin(a), 1.80)], .012, O.BRASS(), L_)
    ball(U.glow("r_lm2", (1, .70, .28), 5.), L_, (0, 0, 1.3), (.06, .06, .14))
    K.light("AREA", (-2, -1.6, 3), 70, (1, .86, .60), 1.2, (0, 1.6, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        s.set(t, .8, (lerp(.6, 5.2, ease(u)), lerp(110, 46, u), 7., 12., .15), .2)
        L_.rotation_euler.z = .5 * t
        dolly(u, (-1.15, -1.05, 1.45), (-.35, -.35, 1.52), (.1, 2.4, 1.35), (-.15, 2.4, 1.30), 21, (.05, -.02))
        return {}
    return anim


def s_break(S, T):
    """The glass broke, twenty three panes: outside, the tower head on; a hill of water leans over the rock, white fingers strike the lamp room, panes fly off as bright splinters."""
    P.air("sto31", 1.1)
    s = U.Ocean(U.GLASSW(1), (-40, 40), (-6, 80), (220, 190), 0., 700)
    U.skerry((.6, 14, -.2), 4.2, 3.4, 2)
    E, R_, pn, bm = U.lighthouse(None, (.4, 13.6, 3.0), .95)
    q = np.random.default_rng(4).random((60, 6))
    G_ = K.pbr("r_spl", (.80, .95, .88), .05, emit=(.60, .80, .72), es=.5, coat=1.)
    F_ = [K.mesh("spl", [(0, 0, 0), (.22 * a[0] + .08, 0, .05), (.08, 0, .24 * a[1] + .08)], [(0, 1, 2)], G_, None, smooth=False) for a in q]
    f = [U.spray(300, 6), U.spray(300, 7)]
    fl = U.lightning((-8, 30, 18), .4)

    def anim(t, lt, u):
        k = seg(u, .0, .42)
        s.set(t, 1.0, (lerp(4., 8.6, ease(k)) - 3. * ease(seg(u, .55, 1)), lerp(24, 15.4, ease(k)), 2.8, 6.), .55)
        h = lt - .38 * lt / max(u, 1e-3)
        top = (.4, 13.0, 7.9)
        for i, w in enumerate(f):
            w(h - .08 * i, top, 6.5, 5.5, (0, -3.), .11)
        fl(math.exp(-7 * abs(h)))
        for i, (e, g_, a) in enumerate(pn):
            g_.hide_render = h > .02 * i
        R_.rotation_euler.y = .03 * math.exp(-2 * max(0, h)) * math.sin(30 * h) * (h > 0)
        for i, o in enumerate(F_):
            if h <= 0:
                o.location = (0, -60, 0)
            else:
                a = 2 * PI * q[i, 2]
                o.location = (top[0] + (.5 + 5 * q[i, 3] * h) * math.cos(a), top[1] - (.3 + 4.5 * q[i, 4] * h), top[2] + (1 + 4 * q[i, 5]) * h - 4.9 * h * h)
                o.rotation_euler = (9 * h * q[i, 0], 7 * h, 8 * h * q[i, 1])
        dolly(u, (-4.2, -.5, 3.2), (-2.6, .8, 4.6), (.2, 14, 5.2), (.4, 13.6, 7.0), 21, (-.10, .09))
        return {}
    return anim


def s_ball(S, T):
    """I did not play ball! In the empty lamp room Burghi hides a ball behind his back; it slips away, bounces towards us, he looks after it."""
    P.air("day31", .8)
    U.planks(-3, 2.4, 4, across=True)
    for i in range(7):
        K.tube("frm", [(-3 + i, 2.4, 0), (-3 + i, 2.4, 3)], .035, U.IRON())
    for j in range(3):
        K.tube("frm", [(-3, 2.4, .05 + j), (3, 2.4, .05 + j)], .025, U.IRON())
    q = np.random.default_rng(6).random((26, 5))
    G_ = K.pbr("r_spl", (.80, .95, .88), .05, emit=(.60, .80, .72), es=.3, coat=1.)
    for a in q:
        o = K.mesh("spl", [(0, 0, 0), (.18 * a[0] + .06, 0, .03), (.06, .18 * a[1] + .06, .02)], [(0, 1, 2)], G_, None, smooth=False)
        o.location, o.rotation_euler.z = (4 * (a[2] - .5), .3 + 1.9 * a[3], .012), 6 * a[4]
    b = U.burghi()
    bl = K.empty("bll", (0, 0, 0))
    ball(U.TERRA(), bl, s=.13)
    for i in range(3):
        ring(U.CREAM(), bl, r=.128, w=.010, rot=(PI / 3 * i, .4, 0))
    K.light("AREA", (-2, -1.6, 3), 90, (1, .86, .60), 1.2, (0, 1.6, 1.)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .42, 1)
        x, y = lerp(.36, .95, k), lerp(1.95, .35, k)
        bl.location = (x, y, .13 + (.75 * (1 - k)) * abs(math.cos(PI * 2.2 * k ** .8)) if k > 0 else .80)
        bl.rotation_euler = (8 * k, 3 * k, 0)
        bu(T, t, lt, b, -.05, 1.62, lerp(-.10, .35, ease(k)), look=(lerp(-.8, .9, ease(seg(u, .42, .6))), lerp(.4, -.8, k)), wide=.4 + .6 * k, brow=lerp(.8, -.9, k), tilt=-.06, arms=(-.3, -.3 + 1.6 * k), blink=lt - .4)
        dolly(u, (-.75, -1.05, 1.10), (.10, -1.45, .72), (.05, 1.6, 1.0), (.30, 1.4, .72), 21, (.05, -.06))
        return {}
    return anim


def stairs(k=1.):
    """A round stair in a brick tower, seen from below the middle; steps go up round a pole."""
    P.air("har31", .8)
    n = 26
    m = K.pbr("r_brk", (.46, .33, .19), .9, bump=1.2, bscale=9, col2=(.32, .21, .11), cscale=2)
    V.lathe("twr", [(2.1, -1), (2.0, 7.5)], m, None, n=90).location = (0, 3, 0)
    cyl(U.IRON(), None, (0, 3, 3), .10, 9)
    P_ = []
    for i in range(n):
        a, z = -2.4 + .40 * i, .20 * i
        q = [(.1 * math.cos(a), .1 * math.sin(a)), (1.98 * math.cos(a), 1.98 * math.sin(a)), (1.98 * math.cos(a + .42), 1.98 * math.sin(a + .42)), (.1 * math.cos(a + .42), .1 * math.sin(a + .42))]
        o = K.mesh("stp", [(x, 3 + y, z) for x, y in q], [(0, 1, 2, 3)], O.WOOD(i % 3), None, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .06
        P_.append((a + .21, z))
    K.light("POINT", (.3, 1.6, 1.8), 40 * k, U.AMB, .3)
    K.light("POINT", (-.6, 3.2, 4.6), 60 * k, (.80, .95, .90), .4)
    return P_


def s_stairs(S, T):
    """The water came down the stairs like a waterfall: step by step a teal stream falls round the pole, lamps and a boot swim in it."""
    P_ = stairs(2.2)
    n, m = 400, 14
    s, r = np.meshgrid(np.linspace(0, 1, n), np.linspace(.18, 1.9, m))
    w = K.mesh("wfl", np.zeros((n * m, 3)), OK.grid(n, m), U.GLASSW(1), None)
    D = W.Dots(500, (.84, .93, .88), .25, "wfd")
    q = np.random.default_rng(3).random((500, 4))
    L_ = [U.Lantern((0, 0, 0), .8, 0, None, .0) for _ in range(3)]
    bt = K.empty("bot", (0, 0, 0))
    V.lathe("bot", [(.07, 0), (.085, .02), (.075, .16), (.09, .30), (.07, .30)], U.TERRA(), bt, n=40)
    ball(U.TERRA(), bt, (0, -.09, .04), (.075, .13, .05))

    def path(v):
        i = v * (len(P_) - 1)
        a = -2.4 + .40 * i
        return a, .20 * np.floor(i) + .20 * np.clip((i % 1 - .80) / .20, 0, 1)

    def anim(t, lt, u):
        a, z = path(1 - s)
        fr = seg(u, 0, .45) * 1.15
        on = np.clip((fr - s) * 9, 0, 1)
        A.put(w, np.stack([r * np.cos(a), 3 + r * np.sin(a), z + .05 + on * (.09 + .03 * np.sin(34 * s * 6 - 11 * t + 4 * r)) - .5 * (1 - on)], -1).reshape(-1, 3))
        j = (q[:, 0] + .30 * t * (.8 + .4 * q[:, 3])) % 1
        a, z = path(1 - j)
        rr = .3 + 1.5 * q[:, 1]
        D.set(np.column_stack([rr * np.cos(a), 3 + rr * np.sin(a), z + .17 + .10 * q[:, 2]]), .024 * (.3 + q[:, 3]) * (j < fr))
        for i, e in enumerate([x.E for x in L_] + [bt]):
            j = (.20 * i + .16 * t) % 1
            a, z = path(1 - np.array(j))
            on1 = j < fr
            e.location = (1.25 * math.cos(a), 3 + 1.25 * math.sin(a), float(z) + (.40 if i < 3 else .10) if on1 else -30)
            e.rotation_euler = (.5 * math.sin(3 * t + i), .5 * math.sin(2.3 * t + 2 * i), 2 * t)
        dolly(u, (-.75, 1.15, .75), (.65, 1.25, 1.35), (.1, 3.3, 2.0), (-.1, 3.3, 2.4), 16, (-.12, .10))
        return {}
    return anim


def s_above(S, T):
    """Water? Above sixty metres?! Burghi on the stair under a drip, wet, a small fish looks out of his hat brim."""
    stairs(1.6)
    b = U.burghi()
    f = U.Fish(.42, (0, 0, 0), base=False)
    f.E.parent = bpy.data.objects["swr"]
    f.E.location, f.E.rotation_euler = (.30, -.18, .02), (0, .5, 1.2)
    D = W.Dots(40, (.70, .90, .88), .2, "drp")
    q = np.random.default_rng(3).random((40, 3))
    K.light("AREA", (-.7, 1.9, 2.5), 34, (1, .80, .50), .6, (.45, 3.1, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        f.T.rotation_euler.z = .6 * math.sin(14 * t)
        j = (q[:, 0] + 1.1 * t) % 1
        D.set(np.column_stack([.48 + .36 * np.cos(9 * q[:, 1]), 3.0 + .33 * np.sin(9 * q[:, 1]), 1.55 - 1.3 * j * j]), .014 * (.4 + q[:, 2]))
        bu(T, t, lt, b, .48, 3.0, -.35 + .10 * math.sin(2 * t), z=.05, look=(.2, .9 - 1.0 * seg(u, .5, .7)), wide=1., brow=-1, tilt=.10 * math.sin(3 * t), arms=(1.2, 2.2 + .2 * math.sin(8 * t)), blink=lt - .8, shake=.6)
        dolly(u, (-.75, 1.55, 1.65), (.05, 1.42, 1.35), (.38, 3.0, 1.22), (.42, 3.0, 1.22), 17, (.06, -.06))
        return {}
    return anim


def door():
    """The foot of the tower from outside: brick, the oak door with iron bands, sand, evening."""
    P.air("day31", .8)
    m = K.pbr("r_lth", (.76, .68, .52), .75, bump=.5, bscale=16, col2=(.62, .53, .38), cscale=2)
    V.lathe("twr", [(2.6, -.2), (2.55, 1.), (2.4, 5)], m, None, n=120).location = (0, 4.6, 0)
    K.mesh("grd", [(-30, -5, 0), (30, -5, 0), (30, 40, 0), (-30, 40, 0)], [(0, 1, 2, 3)], K.pbr("r_grs", (.17, .19, .055), .95, bump=1.3, bscale=26, col2=(.28, .22, .09), cscale=5), None)
    d = K.empty("dor", (.35, 1.98, 0))
    for i in range(6):
        box(O.WOOD(i % 3), d, (-.50 + .20 * i, 0, 1.0), (.19, .10, 2.0), bevel=.012)
    for z in (.35, 1.65):
        box(U.IRON(), d, (0, -.055, z), (1.22, .02, .10), bevel=.006)
        for i in range(6):
            ball(U.IRON(), d, (-.5 + .2 * i, -.07, z), .022)
    ring(O.BRASS(), d, (.42, -.08, 1.05), .07, .013, (PI / 2, 0, 0))
    K.tube("dfr", [(-.68, 0, 0), (-.68, 0, 1.9), (-.40, 0, 2.16), (0, 0, 2.25), (.40, 0, 2.16), (.68, 0, 1.9), (.68, 0, 0)], .085, U.TERRA(), d)
    K.light("AREA", (-2.4, -1.8, 3), 80, (1, .84, .56), 1.2, (0, 1.8, 1.)).visible_glossy = False
    return d


def s_door(S, T):
    """They could not open the door: Ziad pulls the ring with both hands, his feet slide; thin jets of water already squirt out of the joints."""
    d = door()
    z = U.ziad((-.42, 1.35, 0), -.75)
    D = W.Dots(420, (.74, .90, .88), .22, "jet")
    q = np.random.default_rng(3).random((420, 4))

    def anim(t, lt, u):
        s = .5 + .5 * math.sin(6 * lt)
        d.rotation_euler.z = -.012 * s
        z.location = (-.42 - .05 * s, 1.35 - .10 * s, 0)
        zi(T, t, z, (.16, -.46, 1.08, .3, .3), (.02, -.48, 1.02, .3, .3), 1, yaw=.35 * seg(u, .5, .7), pitch=.12 * s, brows=-.7, blink=lt - .8)
        j = (q[:, 0] + 1.5 * t) % 1
        i = (q[:, 1] * 7).astype(int)
        x = np.where(i < 6, .35 - .60 + .20 * i, .35 + .1)
        z0 = np.where(i < 6, .15 + 1.7 * ((i * .37) % 1), .04)
        D.set(np.column_stack([x + .25 * j * (q[:, 2] - .5), 1.90 - (1.1 + .5 * u) * j, np.maximum(.01, z0 + .25 * j - 1.1 * j * j)]), .013 * (.4 + q[:, 3]))
        dolly(u, (-1.55, -.75, 1.15), (.35, -1.25, 1.30), (-.05, 1.7, 1.05), (.05, 1.7, 1.05), 21, (-.05, .05))
        return {}
    return anim


def s_drill(S, T):
    """So they drilled holes in it to let the sea out: Burghi turns a big hand drill, pulls it out... and a thick jet with a surprised fish shoots over his head."""
    d = door()
    b = U.burghi()
    r = K.empty("drl", (0, 0, 0))
    K.tube("drl", [(0, 0, 0), (0, -.30, 0)], .014, U.IRON(), r)
    K.tube("drl", [(0, -.30, 0), (0, -.36, 0), (0, -.38, .13), (0, -.50, .13), (0, -.52, 0), (0, -.60, 0)], .018, O.WOOD(1), r)
    ball(O.WOOD(0), r, (0, -.62, 0), .045)
    D = W.Dots(700, (.74, .90, .88), .22, "jet")
    q = np.random.default_rng(3).random((700, 4))
    f = U.Fish(.55, (0, 0, 0), base=False)

    def anim(t, lt, u):
        k = seg(u, .36, .44)
        x0, y0, z0 = .22, 1.92, 1.30
        r.location, r.rotation_euler = (x0 - .5 * k, y0 - .05 - .7 * k, z0 - .8 * k * k), (0, 9 * lt * (1 - k), 0)
        bu(T, t, lt, b, lerp(.10, -.62, ease(k)), 1.05, PI - .35 + 1.9 * ease(k), look=(.2, .3), wide=k, brow=lerp(.6, -.8, k), tilt=.04 * math.sin(18 * lt) * (1 - k), arms=(1.8, lerp(1.8, 2.5, k)), blink=9)
        j = (q[:, 0] + 1.3 * t) % 1
        v = 2.7
        D.set(np.column_stack([x0 + .30 * j * (q[:, 1] - .5) + .10 * j, y0 - v * j, np.maximum(.01, z0 + 1.0 * j - 2.2 * j * j + .28 * j * (q[:, 2] - .5))]), .030 * (.4 + q[:, 3]) * k * (j < 2.2 * (u - .36) / .64 + .05))
        j = seg(u, .55, .90)
        f.E.location = (x0 + .1 * j, y0 - v * j, z0 + 1.0 * j - 2.2 * j * j + .05) if 0 < j < 1 else (0, -40, 0)
        f.E.rotation_euler = (0, .9 * j, -PI / 2 - .3)
        f.T.rotation_euler.z = .7 * math.sin(20 * t)
        dolly(u, (1.75, -.85, 1.55), (.95, -1.55, 1.15), (-.0, 1.5, 1.1), (-.05, 1.3, 1.0), 21, (.06, -.06))
        return {}
    return anim


def s_best(S, T):
    """This is the best lie so far! Back on the stage: Burghi, a towel round his neck, writes a star on the score board; behind him two old stars."""
    c = U.Cafe("stage", .9)
    e = U.board((.45, 2.05, 0), 1.5, .95, -.10)
    b = U.burghi()
    K.tube("twl", [(-.24, -.10, .46), (-.27, .08, .53), (0, .18, .56), (.27, .08, .53), (.24, -.10, .46), (.22, -.28, .22)], .055, U.CREAM(), bpy.data.objects["b_body"])

    def star(x, z, r):
        a = np.linspace(PI / 2, PI / 2 + 4 * PI, 6)
        p = np.stack([x + r * np.cos(a), z + r * np.sin(a)], -1)
        return U.Chalk(np.concatenate([np.linspace(p[i], p[i + 1], 20) for i in range(5)]), e, .012)
    star(-.45, 1.42, .17).set(1)
    s = star(.10, 1.40, .26)

    def anim(t, lt, u):
        c.set(t)
        k = seg(u, .12, .62)
        s.set(k)
        bu(T, t, lt, b, -.45, 1.52, lerp(.75, .10, ease(seg(u, .65, .8))), look=(.8 - .8 * seg(u, .65, .8), .4), wide=.3, brow=.9, tilt=.05, arms=(1.3, 2.05 + .20 * math.sin(16 * lt) * (k < 1)), blink=lt - 1.6)
        dolly(u, (-.75, -1.0, 1.45), (.20, -.75, 1.30), (.10, 1.8, 1.15), (.05, 1.8, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_shard(S, T):
    """Glass does not lie: Ziad holds a splinter against a lantern; in it stands, small and green, the wave."""
    c = U.Cafe("window", .7, tgt=(0, 1.6, 1.3))
    z = U.ziad((-.42, 1.65, 0), .15)
    g = K.mesh("shd", [(-.15, 0, -.18), (.12, 0, -.12), (.17, 0, .10), (-.02, 0, .22)], [(0, 1, 2, 3)], K.pbr("r_shd", (.55, .85, .76), .03, alpha=.42, coat=1., emit=(.30, .55, .46), es=.35), None, smooth=False)
    g.modifiers.new("t", "SOLIDIFY").thickness = .012
    n = 60
    wv = K.mesh("swv", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("r_swv", (.010, .20, .16), .3, emit=(.01, .22, .17), es=.5), g, smooth=False)
    x = np.linspace(-.11, .125, n)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .05, .35))
        zi(T, t, z, (.42, -.40, lerp(1.0, 1.42, k), .1, .3), RR, 1, yaw=.42 - .35 * ease(seg(u, .6, .8)), pitch=.02, brows=.4, blink=lt - 1.4)
        g.location, g.rotation_euler = (.08, 1.22, lerp(1.14, 1.60, k)), (0, .10 * math.sin(1.2 * t), .25 * math.sin(.9 * t))
        h = -.10 + .012 * np.sin(60 * x + 5 * t) + .17 * ease(seg(u, .3, .8)) * np.exp(-((x - .01) / .045) ** 2)
        A.put(wv, np.concatenate([np.stack([x, 0 * x - .009, 0 * x - .115], -1), np.stack([x, 0 * x - .009, h], -1)]))
        dolly(u, (.55, -1.05, 1.45), (.12, -.55, 1.55), (-.05, 1.6, 1.38), (.0, 1.5, 1.50), 22, (.04, -.03))
        return {}
    return anim
