"""FILM 31, scene 10: the suspects.

Lines: 0 B who made this wave? bring the suspects! | 1 Z is it the whale? | 2 B the whale says: I was asleep | 3 Z nor is it an earthquake wave; in the deep sea nobody feels that one | 4 B who is left then? | 5 Z it is the wind! mother of all these waves | 6 B but the wind makes ordinary waves! | 7 Z right. and the secret is what happens... when they meet!"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "NOAA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_detective)), dict(t0=w(1) - .3, f=live(s_whale)), dict(t0=w(2) - .3, f=live(s_asleep)), dict(t0=w(3) - .3, f=live(s_quake)),
            dict(t0=g(3, .55), f=live(s_nobody)), dict(t0=w(4) - .3, f=live(s_bench)), dict(t0=w(5) - .3, f=live(s_wind)), dict(t0=g(5, .50), f=live(s_mother)),
            dict(t0=w(6) - .3, f=live(s_ordinary)), dict(t0=w(7) - .3, f=live(s_secret)), dict(t0=g(7, .60), f=live(s_meet))]


def wall(k=1., w=9.):
    """The police wall: cream plaster with dark lines and heights, a lamp above."""
    K.world((.020, .018, .014), 1)
    box(K.pbr("r_plw", (.52, .40, .22), .9, bump=.4, bscale=20, col2=(.44, .32, .17), cscale=1.4), None, (0, 3.0, 2), (w, .10, 5), bevel=0)
    U.planks(-3, 2.98, 6)
    for i in range(6):
        box(O.INK(), None, (0, 2.945, .45 + .45 * i), (w, .006, .014 if i % 2 else .026), bevel=0)
    K.light("SPOT", (0, .2, 4.2), 420 * k, (1, .78, .46), .25, (0, 2.4, 1.0)).data.spot_size = 1.35
    K.light("AREA", (-2.8, -1.5, 2.4), 46 * k, (.45, .92, .82), 1.4, (0, 2.2, 1.)).visible_glossy = False
    K.light("AREA", (2.4, -1.6, 2.2), 44 * k, (1, .74, .42), 1.4, (0, 2.2, 1.)).visible_glossy = False


def s_detective(S, T):
    """Bring the suspects! Burghi in a long coat collar, a lamp swings over his head; he slaps a file onto the barrel, dust flies."""
    wall(.9)
    b = U.burghi()
    U.barrel((.62, 1.45, 0), 1.05)
    m = K.pbr("r_cot", (.30, .19, .075), .9, bump=.5, bscale=60)
    cb = K.empty("cot", (0, 0, .82), b)
    V.lathe("cot", [(.10, .06), (.21, .02), (.30, -.10), (.33, -.30), (.32, -.42), (.30, -.42), (.30, -.28), (.20, -.02)], m, cb, n=60, wave=.0)
    V.lathe("col", [(.17, -.02), (.27, .15), (.25, .16), (.15, .0)], m, cb, n=60)
    fl = K.empty("fil", (0, 0, 0))
    box(K.pbr("r_fil", (.66, .36, .08), .8), fl, size=(.42, .30, .05), bevel=.006)
    box(U.CREAM(), fl, (.01, .01, .0), (.40, .29, .035), bevel=0)
    box(U.TERRA(), fl, (0, -.02, .028), (.18, .05, .004), bevel=0)
    l = U.Lantern((.1, 1.6, 2.75), 1.1, 34, None, .7)
    D = W.Dots(120, (.80, .64, .40), .1, "dst")
    q = np.random.default_rng(1).random((120, 4))

    def anim(t, lt, u):
        l.E.rotation_euler.y = .34 * math.sin(2.1 * t)
        k = seg(u, .30, .38) ** 2
        fl.location, fl.rotation_euler = (.60, 1.38, lerp(1.25, .70, k)), (0, lerp(-.3, 0, k), .15)
        h = lt - .38 * lt / max(u, 1e-3)
        a = 2 * PI * q[:, 0]
        r = .25 + (1 - math.exp(-3 * max(0, h))) * .6 * q[:, 1]
        D.set(np.column_stack([.60 + r * np.cos(a), 1.38 + .7 * r * np.sin(a), .72 + .22 * q[:, 2] * min(1, max(0, h) * 2)]), .020 * (.4 + q[:, 3]) * (h > 0) * math.exp(-1.4 * max(0, h)))
        bu(T, t, lt, b, -.22, 1.62, .22, look=(.4, -.2 + .4 * seg(u, .5, .7)), wide=.2, brow=-1, tilt=.05 * math.sin(2 * t), arms=(1.3 + .8 * seg(u, .5, .7), 2.2 - .7 * k), blink=lt - 1.)
        dolly(u, (.85, -1.25, 1.45), (-.05, -.95, 1.15), (.12, 1.6, 1.08), (.08, 1.6, 1.08), 21, (-.07, .06))
        return {}
    return anim


def s_whale(S, T):
    """Is it the whale? The door opens: a head as big as a bus pushes into the police room; the height chart is much too small; the wall bends."""
    wall(1.05, 12)
    w = D.Whale(.42, loc=(1.6, 1.95, 1.18), rot=0.)
    z = U.ziad((-1.95, 1.50, 0), .75)
    K.light("AREA", (-1.2, -1.4, 2.6), 70, (1, .80, .50), 1.2, (0, 1.8, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        w.E.location = (lerp(5.2, 1.75, k), 1.95, 1.22 + .02 * math.sin(2 * t))
        w.bend(1.6 * t, .05)
        w.look(.0, -.1)
        zi(T, t, z, (.46, -.26, 1.18, 0, .4), RR, 1, yaw=.45, pitch=-.06, brows=.9, blink=lt - .6)
        dolly(u, (-.85, -2.0, 1.15), (.15, -2.45, 1.35), (-.6, 2, 1.12), (-.25, 2, 1.15), 21, (.04, -.05))
        return {}
    return anim


def s_asleep(S, T):
    """I was asleep, says the whale: under water in a teal light, the whale stands upright asleep like a tower, a striped nightcap on its nose; Burghi in a glass helmet writes down what it says."""
    import mathutils
    K.world((.012, .110, .115), 1)
    w = D.Whale(.62, loc=(.55, 6.2, 1.2), rot=0.)
    cp = K.empty("ncp", (0, 0, 0))
    for i in range(6):
        V.lathe("ncp", [(.70 * (1 - i / 6.6), .22 * i), (.70 * (1 - (i + 1) / 6.6), .22 * (i + 1))], (U.TERRA(), U.CREAM())[i % 2], cp, n=60)
    ball(U.SAFF(), cp, (0, 0, 1.36), .17)
    b = U.burghi()
    hd = bpy.data.objects["b_head"]
    ring(O.BRASS(), hd, (0, 0, -.20), .30, .026)
    nt = K.empty("nte", (0, 0, 0))
    box(U.CREAM(), nt, size=(.22, .02, .28), bevel=0)
    K.light("AREA", (-3.4, .0, 6.0), 1500, (.35, 1, .85), 2.4, (0, 5.5, 1.2)).visible_glossy = False
    K.light("AREA", (-2.2, -1.6, 1.6), 70, (1, .72, .40), 1.2, (-.6, 2.4, .9)).visible_glossy = False
    Bb = CO.Bub(60, 5., .05, .5, 4)
    q = np.random.default_rng(2).random((60, 3))

    def anim(t, lt, u):
        s = math.sin(1.1 * t)
        w.E.rotation_euler = (0, PI / 2 + .04 * s, .30)
        w.E.location = (.75, 5.2, 1.0 + .10 * s)
        w.bend(.9 * t, .04)
        w.look(0, 0, 1.)
        top = w.E.matrix_basis @ mathutils.Vector((-5.85, 0, 0))
        cp.location, cp.rotation_euler = (top.x, top.y, top.z - .20), (0, .35 + .05 * s, 0)
        bu(T, t, lt, b, -.95, 2.6, .55, z=.45 + .06 * math.sin(1.5 * t), look=(.6 - .9 * (math.sin(5 * t) > 0), .3), wide=.2, brow=-.6, tilt=.08 * s, arms=(1.4, 1.9), blink=lt - .9)
        nt.location, nt.rotation_euler = (-.62, 2.30, 1.28 + .06 * math.sin(1.5 * t)), (-.3, 0, .3)
        Bb.set(t, (-.9, 2.5, 1.9))
        dolly(u, (-.95, -1.55, 1.15), (.05, -2.0, 1.55), (-.1, 4, 1.75), (.0, 4, 1.95), 20, (-.05, .05))
        return {}
    return anim


def cut(k=.0):
    """The sea as a cut block in a glass tank: deep blue water, sea floor, a little boat on top. Returns (water mesh setter, floor mesh setter)."""
    n = 260
    x = np.linspace(-3.4, 3.4, n)
    m = K.pbr("r_wtk", (.010, .17, .20), .12, coat=1., sss=.1, col2=(.02, .26, .25), cscale=.7)
    f = K.pbr("r_flr", (.34, .17, .05), .95, bump=1.2, bscale=8, col2=(.22, .10, .03), cscale=1.5)
    o = K.mesh("tnk", np.zeros((n * 4, 3)), OK.grid(n, 4), m, None)
    b = K.mesh("tnf", np.zeros((n * 4, 3)), OK.grid(n, 4), f, None)

    def put(top, bot):
        A.put(o, np.concatenate([np.stack([x, 0 * x + yy, zz], -1) for yy, zz in ((1.60, bot), (1.60, top), (2.7, top), (2.7, bot))]))
        A.put(b, np.concatenate([np.stack([x, 0 * x + yy, zz], -1) for yy, zz in ((1.58, 0 * x), (1.58, bot), (2.72, bot), (2.72, 0 * x))]))
    return put, x


def s_quake(S, T):
    """Nor is it an earthquake wave: a cut through the deep sea on the cafe stage; the floor jumps, one side drops; on top the water lifts itself hardly a finger's width, over the whole length."""
    c = U.Cafe("stage", .8)
    put, x = cut()
    b = K.empty("bte", (0, 0, 0))
    U.papership(b, .55)
    q = np.random.default_rng(3).random((160, 4))
    Du = W.Dots(160, (.55, .34, .14), .1, "dst")

    def anim(t, lt, u):
        c.set(t)
        d = lt / max(u, 1e-3)
        h = lt - .30 * d
        k = ease(seg(h, 0, .35))
        bot = .42 + .05 * np.sin(5 * x) + .03 * np.sin(11 * x + 1) + .22 * k / (1 + np.exp(-22 * (x - .3))) - .13 * k / (1 + np.exp(22 * (x - .3)))
        if 0 < h < 1.2:
            bot = bot + .02 * math.sin(50 * t) * math.exp(-3 * h)
        s = max(h, 0)
        top = 1.62 + .010 * np.sin(7 * x + 2 * t) + .055 * min(1, s * 3) * (np.exp(-((x - .3 - 1.7 * s) / .9) ** 2) + np.exp(-((x - .3 + 1.7 * s) / .9) ** 2))
        put(top, bot)
        i = int(np.argmin(np.abs(x + .9)))
        b.location, b.rotation_euler = (-.9, 1.95, float(top[i]) - .02), (0, -1.0 * float(top[i + 4] - top[i - 4]) / float(x[i + 4] - x[i - 4]), 0)
        Du.set(np.column_stack([.3 + 1.6 * (q[:, 0] - .5) * (.3 + min(1, s)), 1.56 + 0 * s * q[:, 1], .55 + .35 * q[:, 2] * min(1, 2 * s)]), .020 * (.4 + q[:, 3]) * (h > 0) * math.exp(-1.1 * s))
        j = .02 * math.sin(43 * t) * math.exp(-3 * s) * (h > 0)
        cam((lerp(-.9, .45, u) + j, lerp(-1.55, -2.15, u), 1.45 + j), (lerp(-.35, .05, u), 2, 1.12), 21, roll=lerp(.05, -.04, u) + j)
        return {}
    return anim


def s_nobody(S, T):
    """Nobody feels it: a fisherman asleep in his boat on the open sea; the earthquake wave goes under him, long and low; the tea in his cup does not even tremble."""
    P.air("day31", 1.)
    o = U.Ocean(U.GLASSW(2), (-50, 50), (-6, 110), (200, 170), 0., 0, pw=1.6)
    bt = Z.Boat(1.1, False)
    f = folk("diver", (0, 0, 0), .25, .95)
    hp = P.cup((0, 0, 0), .8)
    K.light("AREA", (-3, .5, 3.2), 150, (1, .82, .54), 1.6, (0, 4.8, .8)).visible_glossy = False

    def anim(t, lt, u):
        y0 = lerp(34, -10, u)
        o.set(t, .13, (.9, y0, 11., 11., 0.), 0., 0.)
        x, y = 0, 4.9
        o.ride(bt.E, x, y, .18, .3, .02)
        h = o.at(x, y)
        f.R.location, f.R.rotation_euler.z = (x - .35, y, h + .16), .35
        f.pose(t, nod=.30 + .05 * math.sin(1.5 * t), tilt=.22, lean=-.08, a=(.17, -.26, .62), b=(-.17, -.26, .62), blink=.09, talk=.35 * max(0, math.sin(1.5 * t)))
        hp.location = (x + .48, y - .10, h + .46)
        dolly(u, (1.7, .65, 1.05), (.45, .95, 1.35), (.05, 4.8, .75), (.0, 4.8, .85), 21, (-.05, .05))
        return {}
    return anim


def s_bench(S, T):
    """Who is left then? The suspects' bench: a sleeping whale plush, a cracked piece of sea floor with eyes; between them an empty place; there the scarf of nobody flutters."""
    wall(.95)
    b = U.burghi()
    box(O.WOOD(1), None, (.55, 2.45, .42), (2.5, .42, .07), bevel=.02)
    for x in (-.55, 1.65):
        box(O.WOOD(0), None, (x, 2.45, .20), (.09, .36, .40), bevel=.01)
    w = D.Whale(.085, loc=(-.18, 2.40, .56), rot=0.)
    r = K.empty("rck", (1.38, 2.42, .46))
    for s in (-1, 1):
        g = ball(K.pbr("r_flr", (.34, .17, .05), .95, bump=1.2, bscale=8, col2=(.22, .10, .03), cscale=1.5), r, (s * .15, 0, .17), (.16, .19, .20 + .02 * s), (0, s * .1, 0))
        y = ball(O.IVOR(), r, (s * .11, -.17, .24), (.065, .04, .075))
        ball(O.INK(), r, (s * .11 - .01, -.205, .24), (.026, .016, .032))
    n = 60
    sc = K.mesh("scf", np.zeros((n * 2, 3)), OK.grid(n, 2), U.SAFF(), None)
    sc.modifiers.new("t", "SOLIDIFY").thickness = .012

    def anim(t, lt, u):
        w.bend(1.2 * t, .02)
        r.rotation_euler.y = .05 * math.sin(6 * t)
        s = np.linspace(0, 1, n)
        sx = .56 + .20 * np.cos(2 * PI * np.minimum(1, s * 1.9)) + .75 * np.clip(s - .53, 0, 1) * 1.3
        sy = 2.36 - .20 * np.sin(2 * PI * np.minimum(1, s * 1.9))
        sz = .96 + .05 * np.sin(2 * PI * s) + .09 * np.sin(9 * s - 8 * t) * np.clip(s - .5, 0, 1) * 2
        A.put(sc, np.concatenate([np.stack([sx, sy, sz - .055], -1), np.stack([sx, sy, sz + .055], -1)]))
        k = lerp(-.75, .05, ease(seg(u, .05, .7)))
        bu(T, t, lt, b, k - .85, 1.65, PI - .75, look=(.5, -.2), wide=.4 + .5 * seg(u, .6, .75), brow=-.6, tilt=.06 * math.sin(3 * t), arms=(1.4, 2.0), blink=9)
        dolly(u, (.7, -1.45, 1.35), (.05, -1.15, 1.15), (.10, 2.2, .85), (.25, 2.2, .82), 21, (-.05, .05))
        return {}
    return anim


def s_wind(S, T):
    """It is the wind! The doors of the cafe fly open: curtains, papers, hats fly; a lady made of ribbons of air sweeps through the room round Ziad."""
    c = U.Cafe("stage", 1.)
    z = U.ziad((-.35, 1.75, 0), .20)
    n = 90
    RB = []
    q = np.random.default_rng(5).random((14, 5))
    for i in range(14):
        o = K.mesh("rib", np.zeros((n * 2, 3)), OK.grid(n, 2), mat("r_rb%d" % (i % 3), ((.74, .82, .72), (.30, .62, .56), (.86, .60, .22))[i % 3], .5, emit=((.74, .82, .72), (.30, .62, .56), (.86, .60, .22))[i % 3], es=.12), None)
        RB.append(o)
    HT = [V.lathe("cap", [(.0, .10), (.12, .095), (.17, .05), (.17, 0), (.20, -.005), (.17, .0)], (U.NAVY(), U.TEAL(), U.TERRA(), U.SAFF())[i], None, n=60) for i in range(4)]
    PG = [box(U.CREAM(), None, (0, 0, 0), (.24, .003, .18), bevel=0) for _ in range(10)]

    def path(v, j):
        a = 2.2 * PI * v + 2 * PI * q[j, 0]
        r = .75 + .9 * q[j, 1] + .35 * np.sin(3 * a)
        return np.stack([-.1 + 1.25 * r * np.cos(a), 1.75 + .55 * r * np.sin(a), .45 + 1.7 * q[j, 2] + .35 * np.sin(2 * a + 5 * q[j, 3])], -1)

    def anim(t, lt, u):
        g = ease(seg(u, .02, .25))
        c.set(t, 0, wind=1. * g)
        for j, o in enumerate(RB):
            v = (.55 * t + q[j, 4]) + np.linspace(-.24, 0, n)
            p = path(v, j)
            w = .045 * np.sin(np.linspace(0, PI, n))[:, None] * np.array([0, .2, 1.]) * g
            A.put(o, np.concatenate([p - w, p + w]))
        for i, o in enumerate(HT + PG):
            p = path(np.array([.42 * t + .31 * i]), i % 14)[0]
            o.location = p if g > .3 else (0, -30, 0)
            o.rotation_euler = (3 * t + i, 2.3 * t + 2 * i, 1.7 * t)
        zi(T, t, z, (.46, -.26, 1.32 + .06 * math.sin(5 * t), 0, .5), (-.44, -.24, 1.24 + .06 * math.sin(4 * t), 0, .5), 1, yaw=.4 * math.sin(1.4 * t), pitch=-.10, brows=.8, blink=lt - 1.3)
        dolly(u, (-.75, -1.45, 1.05), (.45, -1.25, 1.45), (-.05, 1.8, 1.15), (-.05, 1.8, 1.18), 20, (.10, -.09))
        return {}
    return anim


def s_mother(S, T):
    """Mother of all these waves: high above the evening sea a big soft face of cloud with full cheeks blows; under her breath flat water gets ripples, then little waves with eyes that wake up one after the other."""
    P.air("har31", 1.2)
    o = U.Ocean(U.GLASSW(0), (-40, 40), (-4, 90), (210, 190), 0., 0, pw=1.6)
    m = K.pbr("r_cdd", (.62, .56, .44), 1., bump=1.1, bscale=5, sss=.3)
    e = K.empty("mum", (-3.6, 14, 5.6))
    e.rotation_euler.z = .55
    for x, y, zz, r in ((0, 0, 0, 1.7), (-1.5, .4, .3, 1.2), (1.3, .5, .5, 1.1), (-.7, .5, 1.3, 1.2), (.7, .4, 1.35, 1.1), (-2.3, .8, -.3, .8), (1.9, .8, -.2, .7), (0, .3, -1.0, 1.0)):
        ball(m, e, (x, y, zz), (r, r * .8, r))
    CK = [ball(m, e, (q * .78, -1.15, -.38), (.55, .45, .50)) for q in (-1, 1)]
    LD = []
    for q in (-1, 1):
        y = K.empty("mye", (q * .55, -1.38, .42), e)
        ball(O.IVOR(), y, s=(.26, .12, .30))
        ball(O.INK(), y, (.05, -.10, -.10), (.11, .05, .13))
        K.tube("mbr", [(-.28, -.05, .42), (0, -.10, .52), (.28, -.05, .44)], .05, K.pbr("r_brw", (.30, .16, .05), .9), y)
    mo = ring(U.TERRA(), e, (.05, -1.52, -.58), .20, .07, (PI / 2, 0, 0))
    n = 70
    q = np.random.default_rng(5).random((16, 4))
    RB = [K.mesh("rib", np.zeros((n * 2, 3)), OK.grid(n, 2), mat("r_rb%d" % (i % 3), ((.74, .82, .72), (.30, .62, .56), (.86, .60, .22))[i % 3], .5, emit=((.74, .82, .72), (.30, .62, .56), (.86, .60, .22))[i % 3], es=.12), None) for i in range(16)]
    WV = [U.Waveling(.62, i) for i in range(7)]

    def anim(t, lt, u):
        g = ease(seg(u, .08, .35))
        o.set(t, .12 + .75 * g)
        e.location.z = 5.6 + .12 * math.sin(1.4 * t)
        for c in CK:
            c.scale = (.55 * (1 + .16 * math.sin(4 * t)), .45 * (1 + .16 * math.sin(4 * t)), .50)
        mo.scale = (1 + .12 * math.sin(4 * t + 2),) * 3
        p0, p1 = np.array([-2.7, 12.4, 5.0]), np.array([5.0, 7.5, .9])
        for j, r in enumerate(RB):
            v = ((.65 * t + q[j, 0]) % 1.35) + np.linspace(-.30, 0, n)
            v = np.clip(v, 0, 1)
            p = p0 + (p1 - p0) * v[:, None]
            a = 6 * v + 6 * q[j, 1] + 2 * t
            p = p + np.stack([.2 * np.cos(a), .5 * np.sin(a), (.3 + 1.0 * v) * (2 * q[j, 2] - 1) * v * 1.4 + .15 * np.sin(a)], -1)
            w = .06 * np.sin(np.linspace(0, PI, n))[:, None] * np.array([.2, 0, 1.])
            A.put(r, np.concatenate([p - w, p + w]))
        for i, w in enumerate(WV):
            k = ease(seg(u, .30 + .06 * i, .42 + .06 * i))
            x, y = -1.6 + 1.0 * i, 7.4 + 1.1 * (i % 2)
            w.set(t, (-.6, .8), k * 1., (t + .7 * i) % 2.3)
            w.E.location = (x + .15 * math.sin(2 * t + i), y, o.at(x, y) - .10)
        dolly(u, (-1.6, -2.2, 2.0), (.2, -1.4, 1.6), (-.7, 12, 3.6), (.1, 12, 3.0), 20, (.05, -.05))
        return {}
    return anim


def s_ordinary(S, T):
    """But the wind makes ordinary waves! A class of small waves in a row, all the same height; Burghi walks along the row with a ruler: ordinary, ordinary, ordinary."""
    P.air("day31", 1.)
    o = U.Ocean(U.GLASSW(2), (-30, 30), (2.6, 80), (150, 130), -.30, 0, pw=1.6)
    U.planks(-3, 2.6, 5)
    K.light("AREA", (-2.4, -1.9, 3.1), 100, (1, .84, .56), 1.2, (0, 1.6, .8)).visible_glossy = False
    WV = [U.Waveling(.74, i) for i in range(6)]
    b = U.burghi()
    r = K.empty("rul", (0, 0, 0))
    box(U.SAFF(), r, (0, 0, .42), (.07, .014, .84), bevel=.003)
    for i in range(14):
        box(O.INK(), r, (.012 if i % 5 else 0, -.009, .06 + .058 * i), (.035 if i % 5 else .06, .003, .005), bevel=0)

    def anim(t, lt, u):
        o.set(t, .4)
        x = lerp(-1.5, 1.45, u)
        for i, w in enumerate(WV):
            xi = -1.60 + .66 * i
            nr = math.exp(-((x + .28 - xi) / .3) ** 2)
            w.set(t, (np.clip((x - xi) * 1.4, -1, 1), .9), 1., (t + .77 * i) % 2.6, .10 * nr + .03 * math.sin(5 * t + i))
            w.E.location = (xi, 1.95, .0)
        r.location, r.rotation_euler = (x + .30, 1.60, .02 + .05 * abs(math.sin(4.7 * PI * u))), (0, .05 * math.sin(6 * t), 0)
        bu(T, t, lt, b, x - .12, 1.12, .60, z=.02 * abs(math.sin(9 * t)), look=(.8, -.6), wide=.2, brow=-.5, tilt=.07 * math.sin(5 * t), arms=(1.4, 1.6), blink=lt - .9)
        dolly(u, (-1.05, -1.75, 1.25), (.70, -1.55, 1.10), (-.55, 1.8, .80), (.45, 1.8, .80), 21, (.05, -.05))
        return {}
    return anim


def s_secret(S, T):
    """Right. And the secret is...: Ziad blows out the candle... with his finger on his lips; behind him in the window two waves come from two sides."""
    c = U.Cafe("window", .8, sea=False)
    P.air("har31", 1.1)
    o = U.Ocean(U.GLASSW(0), (-26, 26), (4.0, 60), (220, 150), .15, 0, pw=1.6)
    z = U.ziad((-.35, 1.70, 0), .18)
    U.barrel((.55, 1.50, 0), 1.0)
    cyl(U.CREAM(), None, (.55, 1.50, .76), .05, .24)
    f = ball(glow("r_cnd", (1, .55, .14), 7.), None, (.55, 1.50, .93), (.018, .018, .045))
    l = K.light("POINT", (.55, 1.40, 1.0), 9, (1, .56, .20), .1)

    def anim(t, lt, u):
        c.set(t)


        o.set(t, .5)
        g = 1 + .25 * math.sin(13 * t)
        f.scale.z = .045 * g
        l.data.energy = 9 * g
        q = ease(seg(u, .15, .35))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.36, -.05, q), lerp(-.22, -.42, q), lerp(1.0, 1.50, q), .3, .9), 1, yaw=.10, pitch=.02, brows=.7, blink=lt - 1.4)
        dolly(u, (.65, -.95, 1.35), (-.15, -.55, 1.45), (.0, 1.7, 1.25), (-.18, 1.7, 1.36), 21, (.05, -.05))
        return {}
    return anim


def s_meet(S, T):
    """When they meet! From above: two trains of waves with eyes run at each other over the evening sea; in the last moment both open their eyes wide; black."""
    P.air("har31", 1.2)
    o = U.Ocean(U.GLASSW(0), (-24, 24), (-6, 50), (190, 180), 0., 0, pw=1.6)
    K.light("AREA", (-5, 1, 7), 420, (1, .74, .42), 2.4, (0, 8, .5)).visible_glossy = False
    WV = [U.Waveling(1.5, i).side(-1 if i < 4 else 1) for i in range(8)]

    def anim(t, lt, u):
        o.set(t, .40)
        for i, w in enumerate(WV):
            s = -1 if i < 4 else 1
            j = i % 4
            x = s * (lerp(4.4, .75, ease(u)) + 1.7 * j)
            y = 8 + .25 * math.sin(3 * j + s)
            w.set(t, (0, .1), 1. + .15 * u, 9, .14 * math.sin(8 * t + 1.5 * j))
            w.E.location = (x, y, o.at(x, y) - .12 + .12 * abs(math.sin(5 * t + j)))
            w.E.rotation_euler.z = (0 if s < 0 else PI)
            for e, p in w.Y:
                e.scale = (1 + .4 * seg(u, .7, .9),) * 3
        dolly(u, (-3.0, .2, 4.2), (.2, 1.4, 2.0), (0, 8, .7), (0, 8, .9), 21, (.10, -.05))
        return {}
    return anim
