"""FILM 8, scene 2: the wet track. He walked across the floor, two metres and a half, and went into a drain that nobody would try.

Lines: 0 Z this is his track. from the tank to the floor | 1 B he walked?! on the floor?! | 2 Z about two metres and a half | 3 B without water! how does he breathe? | 4 Z through his skin. while it is wet. and for minutes only | 5 B so he held his breath... like me now! | 6 Z and here... he vanished. into a pipe |
7 B it is only fifteen centimetres wide! | 8 Z and fifty metres long | 9 B and where does it go? | 10 Z to the sea | 11 B no. don't look at me like that | (2.2 s: gone)
The arm of Inky: comes out of the drain and takes the yellow hat (Burghi has no hat from here to the last scene).
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from mathutils.geometry import delaunay_2d_cdt
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_gone",)
SOURCES = [(0, 0, "National Geographic"), (2, 2, "NPR"), (4, 4, "Scientific American"), (7, 8, "NZ Herald"), (10, 10, "NPR")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_trail)), dict(t0=w(1) - .3, f=live(s_walked)), dict(t0=w(2) - .3, f=live(s_tape)), dict(t0=w(3) - .3, f=live(s_bowl)), dict(t0=w(4) - .3, f=live(s_skin)), dict(t0=w(5) - .3, f=live(s_hold)),
            dict(t0=w(6) - .3, f=live(s_vanish)), dict(t0=w(7) - .3, f=live(s_below)), dict(t0=w(8) - .3, f=live(s_fifty)), dict(t0=w(9) - .3, f=live(s_shout)), dict(t0=w(10) - .3, f=live(s_sea)), dict(t0=w(11) - .3, f=live(s_no)),
            dict(t0=T.we(11) + .2, f=live(s_gone))]


def path(k):
    """The track across the floor, k = 0 (the tank) .. 1 (the drain)."""
    return Vector((lerp(-1.55, 1.75, k), .45 + .55 * math.sin(k * 4.4) - .75 * k, 0))


def track(n=20, seed=3):
    q = random.Random(seed)
    P = []
    for i in range(n):
        k = i / (n - 1)
        p, d = path(k), path(min(1, k + .02)) - path(max(0, k - .02))
        d.normalize()
        s = 1 if i % 2 else -1
        P.append((p.x - d.y * .13 * s, p.y + d.x * .13 * s, q.uniform(.055, .095)))
    return P


def drain(loc=(1.95, -.35, 0), r=.24, open_=True):
    """A brass drain in the floor, its grate pushed aside."""
    E = K.empty("drn", loc)
    cp = K.pbr("hcp", (1, .50, .16), .25, 1.)
    K.prim("cylinder", "dr", K.pbr("blk", (.001, .002, .004), 1.), E, loc=(0, 0, .003), radius=r, depth=.004, vertices=50)
    K.prim("torus", "dr", cp, E, loc=(0, 0, .010), scale=(1, 1, .6), major_radius=r * 1.06, minor_radius=.030, major_segments=60)
    G = K.empty("grt", (r * 1.35, r * .75, .025) if open_ else (0, 0, .02), E)
    K.prim("torus", "dr", cp, G, scale=(1, 1, .6), major_radius=r, minor_radius=.016, major_segments=60)
    for i in range(7):
        x = r * (i - 3) / 3.6
        L = math.sqrt(r * r - x * x)
        K.prim("cube", "dr", cp, G, loc=(x, 0, 0), scale=(.012, L, .010), size=2, bevel=.003)
    if open_:
        G.rotation_euler = (.10, -.06, .3)
    return E, G


def moon(k=1.):
    """Moonlight from a high window: a bright ladder on the floor."""
    K.light("SPOT", (-3.6, 3.2, 5.2), 900 * k, (.62, .84, 1), .02, (.2, -.2, 0), angle=34, blend=.15)


def s_trail(S, T):
    """A camera at the height of a wet foot. Print after print lights up, and Ziad's boots follow them."""
    A.hall(.70, seed=21)
    moon()
    mv, LD, zt = A.tank(-2.9, 1.5, 1.2, 1.5, .16)
    P = track()
    show, n = A.marks(P)
    drain()
    z = A.ziad((-1.95, .10, 0), .9)
    d1 = T.w(1) - .3

    def anim(t, lt, u):
        mv(t)
        for i in range(n):
            show(i, ease(seg(lt, d1 * .8 * i / n, d1 * .8 * i / n + .18)))
        hands(z, HANG, ((.52, -.36, lerp(1.0, .98, u), .1, .8), (-.36, -.32, 1.02, .1, .6)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=.10, pitch=.28, lean=.16, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(.7, -.5, ease(u)), lerp(-2.0, -3.9, ease(u)), lerp(.22, 1.35, ease(u))), (lerp(-.4, -.35, u), .4, lerp(.30, .82, ease(u))), 26, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_walked(S, T):
    """So this is how: on tiptoe, all eight, very dignified. Burghi walks behind him and copies the step."""
    A.hall(.85, seed=22)
    moon()
    show, n = A.marks(track())
    I = Q.Octo(.85)
    b = A.burghi()

    def anim(t, lt, u):
        for i in range(n):
            show(i, 1.)
        x = lerp(-.2, 1.25, u)
        ph = lt * 9
        I.R.location, I.R.rotation_euler = (x, -.10, .20 + .03 * abs(math.sin(ph))), (0, 0, 1.05)
        ar = {}
        for i in range(8):
            q = math.sin(ph + PI * i)
            ar[i] = dict(up=.45, curl=-.40, first=-.9, len=.62, wave=.12, floor=False, side=.14 * q, az=I.AZ[i] + .18 * math.cos(ph + PI * i))
        I.pose(t, look=(-.8, .2), lid=.30, low=.2, tilt=.35 + .06 * math.sin(ph), arms=ar, blink=lt - .9, side=.05 * math.sin(ph))
        place(b, x - 1.45, -.18 + .05 * math.sin(ph), .05 * abs(math.sin(ph)), .95)
        C.act(t, T.amp(t, "B"), look=(.8, -.3), wide=1, brow=-.9, tilt=.12 * math.sin(ph), arms=(1.7 + .3 * math.sin(ph), 1.7 - .3 * math.sin(ph)), blink=lt - 1.0)
        cam((lerp(-.9, 1.1, ease(u)), lerp(-3.8, -4.1, u), lerp(.7, 1.0, u)), (lerp(-.2, .45, u), 0, lerp(.80, .76, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_tape(S, T):
    """A tape measure shoots across the hall: two and a half metres."""
    A.hall(.95, seed=23)
    moon(.7)
    mv, LD, zt = A.tank(-2.7, 1.3, 1.0, 1.4, .16)
    show, n = A.marks(track())
    drain((1.75, -.25, 0))
    ye = K.pbr("tpy", (1, .66, .04), .35, coat=.5)
    BX = K.empty("tpb", (-1.55, -.40, .16))
    K.prim("cylinder", "tp", K.pbr("tpr", A.PINK, .3, coat=.6), BX, rot=(PI / 2, 0, 0), radius=.15, depth=.09, vertices=50, bevel=.02)
    K.prim("cylinder", "tp", K.pbr("gol", (1, .66, .22), .22, 1.), BX, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), radius=.06, depth=.02, vertices=40, bevel=.006)
    TP = K.empty("tpt", (-1.45, -.40, .035))
    K.prim("cube", "tp", ye, TP, loc=(.5, 0, 0), scale=(.5, .075, .004), size=2)
    TK = [K.prim("cube", "tp", K.pbr("5k", (.01, .01, .02), .04, coat=1.), None, loc=(-1.45 + .125 * i, -.44 if i % 4 else -.42, .041), scale=(.006, .030 if i % 4 else .052, .002), size=2) for i in range(1, 26)]
    D = V.digits("2.5", K.pbr("tpd", (1, .50, .06), .3, .2, emit=(1, .35, .04), es=.25, coat=.6), .78, .09, .015, None, (.15, .25, .12))
    z = A.ziad((-.95, .55, 0), .4)

    def anim(t, lt, u):
        mv(t)
        for i in range(n):
            show(i, 1.)
        k = ease(seg(lt, .20, .62))
        over = 1 + .03 * math.sin(lt * 30) * math.exp(-max(0, lt - .62) * 7) * (lt > .62)
        L = 3.12 * k * over
        TP.scale = (L + .001, 1, 1)
        for i, o in enumerate(TK, 1):
            o.hide_render = .125 * i > L
        j = ease(seg(lt, .6, .95))
        D.scale = (j * (1 + .10 * math.sin(lt * 16) * math.exp(-max(0, lt - .9) * 5)) + .001,) * 3
        BX.rotation_euler = (0, 0, 0)
        hands(z, HANG, ((.48, -.40, 1.22, .1, .5), (-.40, -.36, .95, .1, .6)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.6, lids=.02, jaw=T.amp(t, "Z"), yaw=.35, pitch=.16, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.3, -4.0, u), lerp(.55, 1.35, u)), (lerp(-.5, .05, ease(u)), .1, lerp(.62, .76, u)), 26, roll=lerp(-.08, .03, u))
        return {}
    return anim


def s_bowl(S, T):
    """Without water? He tries the opposite: a goldfish bowl on his own head, goldfish included."""
    A.hall(1., seed=24)
    b = A.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    K.prim("uv_sphere", "bw", K.pbr("bwg", (.6, .92, 1), .02, coat=1., alpha=.16), H, loc=(0, 0, .06), segments=64, ring_count=40, radius=.52).visible_shadow = False
    wt = K.prim("uv_sphere", "bw", K.pbr("bww", (.08, .55, .75), .03, coat=1., alpha=.22), H, loc=(0, 0, .06), segments=64, ring_count=40, radius=.50)
    wt.visible_shadow = False
    K.keep(wt, lambda c: c.z < .22)
    K.prim("torus", "bw", K.pbr("wtr", (.85, .97, 1), .03, coat=1.), H, loc=(0, 0, .06 + .225), major_radius=.445, minor_radius=.007, major_segments=60)
    F = [A.fish(H, (1, .36, .03), (1, .80, .4), .72, i) for i in range(2)]
    mv, LD, zt = A.tank(1.9, 1.9, 1.2, 1.5, .16)

    def anim(t, lt, u):
        mv(t)
        place(b, 0, -.4, 0, lerp(.35, -.12, ease(u)))
        for i, (E, m) in enumerate(F):
            a = lt * (1.9 if i else -1.5) + i * 2.4
            E.location = (.40 * math.cos(a), .40 * math.sin(a), .02 + .10 * math.sin(lt * 2 + i * 2))
            E.rotation_euler = (0, 0, a - PI / 2 if i else a + PI / 2)
            m(t)
        C.act(t, T.amp(t, "B"), look=(.75 * math.cos(lt * 1.9 + 2.4), .1), wide=.7, brow=-.4, tilt=.08 * math.sin(lt * 3), arms=(1.9 + .2 * math.sin(lt * 5), 1.9 - .2 * math.sin(lt * 5)), blink=lt - 1.1)
        cam((lerp(1.5, -.5, ease(u)), lerp(-2.8, -3.1, u), lerp(1.0, 1.45, u)), (.08, -.1, lerp(1.18, 1.22, u)), 27, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_skin(S, T):
    """So close that his skin is a landscape: wet hills, and small bright balls of air that dive into them. A drop-shaped clock runs dry."""
    K.world((.01, .06, .09), 1)
    K.Fog(6, 22, (.02, .14, .18), .85)
    m, f = Q.skin("bigs", (.80, .13, .04), (.36, .02, .03), .75, .8, 3.6)
    n = 110

    def h(x, y):
        return .22 * math.sin(x * 1.1 + .4) * math.cos(y * .8) + .16 * K.fbm(x * .9, y * .9, 2., 4) + .05 * y
    o = K.terrain("big", m, (15, 11), n, h)
    o.location = (0, 2.2, 0)
    a = o.data.attributes.new("rest", "FLOAT_VECTOR", "POINT")
    a.data.foreach_set("vector", np.array([v.co for v in o.data.vertices], np.float32).ravel())
    air = K.pbr("air", (.55, .92, 1), .08, emit=(.20, .70, 1), es=.7, coat=1.)
    q = random.Random(5)
    B = [(K.prim("ico_sphere", "ar", air, None, subdivisions=4, radius=q.uniform(.05, .10)), q.uniform(-2.6, 2.6), q.uniform(-.6, 3.6), q.random(), q.uniform(.8, 1.3)) for _ in range(46)]
    rg = K.pbr("rpl", (.7, .95, 1), .05, coat=1.)
    RR = [K.prim("torus", "rp", rg, None, major_radius=1, minor_radius=.05, major_segments=40) for _ in B]
    z, b = A.ziad((-1.25, .25, h(-1.25, -1.95) + .02), .35), A.burghi()
    K.light("AREA", (-3, -3.5, 3.6), 210, (1, .86, .70), 1.6, (0, .4, .6))
    K.light("AREA", (3.4, -1.6, 3.6), 90, (.30, .85, 1), 2.4, (0, .8, .3))
    nw = len(T.lines[4]["words"])
    d2 = T.w(4, max(0, nw - 2)) - T.w(4) + .2

    def anim(t, lt, u):
        dry = ease(seg(lt, d2, d2 + .8))
        f(col=tuple(lerp(p, q_, dry * .75) for p, q_ in zip((.80, .13, .04), (.62, .34, .20))), rough=lerp(.36, .85, dry))
        for (o_, x, y, p, v), r in zip(B, RR):
            k = (lt * .55 * v + p) % 1
            z0 = h(x, y - 2.2)
            o_.location = (x + .15 * math.sin(k * 6 + p * 9), y, z0 + 2.4 * (1 - k * 1.15) ** 1 if k < .87 else z0 - .2)
            j = max(0, (k - .87) / .13)
            r.location, r.scale = (x + .15 * math.sin(.87 * 6 + p * 9), y, z0 + .03), (.04 + .24 * j, .04 + .24 * j, .25 * (1 - j) + .001)
            r.hide_render = j <= 0 or dry > .6
            o_.hide_render = dry > .3 + .6 * p
        hands(z, HANG, ((.42, -.40, 1.30, .1, .8), (-.36, -.34, 1.12, .1, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.02, jaw=T.amp(t, "Z"), yaw=.30, blink=lt - 1.3)
        S3.wear(z)
        place(b, 1.15, .15, h(1.15, -2.05) + .02, -.6)
        C.act(t, 0, look=(-.3, lerp(.7, -.7, dry)), wide=.7, brow=-.3 * dry, arms=(1.4, 1.4), blink=lt - .8)
        cam((lerp(1.4, -.7, ease(u)), lerp(-3.7, -4.3, u), lerp(1.1, 1.7, u)), (0, .3, lerp(.95, .98, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_hold(S, T):
    """He holds his breath as well. His head grows. His hat complains."""
    A.hall(1., seed=26)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    st = K.pbr("stm", (.92, .96, 1), .9, emit=(.8, .9, 1), es=.3, alpha=.75)
    PF = [(K.prim("ico_sphere", "pf", st, None, subdivisions=3, radius=.06), i) for i in range(12)]
    d2 = T.w(6) - .3 - T.w(5) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .2, d2 * .78))
        g = seg(lt, d2 * .82, d2)
        s = 1 + .34 * k * (1 - g) + .015 * math.sin(lt * 40) * k
        H.scale = (s, s, 1 + .16 * k * (1 - g))
        place(b, 0, -.35, .10 * k * (1 - g), lerp(-.3, .12, u))
        C.act(t, T.amp(t, "B") * .7, look=(.3 * math.sin(lt * 9), .2 + .5 * k), wide=.4 + .6 * k, brow=-.6 * k, tilt=.05 * math.sin(lt * 30) * k, arms=(1.2 + 1.2 * k, 1.2 + 1.2 * k))
        for o, i in PF:
            j = (lt * 1.6 + i / 12) % 1
            q = 1 if i % 2 else -1
            o.location = (q * (.38 * s + .5 * j), -.35, 1.25 + .12 * j + .10 * k + .05 * math.sin(i * 3))
            o.scale = (.4 + 1.5 * j,) * 3
            o.hide_render = k < .55 or j > .85
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.2, -2.7, u), lerp(.9, 1.35, u)), (0, 0, lerp(1.12, 1.22, u)), 27, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_vanish(S, T):
    """From above: the prints run in a curve, and stop at a round black mouth in the floor."""
    A.hall(.85, seed=27)
    moon(1.1)
    show, n = A.marks(track())
    E, G = drain((1.95, -.38, 0), .25)
    z, b = A.ziad((1.05, .55, 0), .75), A.burghi()
    d1 = T.w(7) - .3 - T.w(6) + .3

    def anim(t, lt, u):
        for i in range(n):
            show(i, 1.)
        hands(z, HANG, ((.50, -.42, .98, .1, .9), (-.36, -.32, 1.0, .1, .6)), ease(seg(lt, d1 * .4, d1 * .6)))
        K.face(z, brows=lerp(.1, .9, seg(lt, d1 * .4, d1 * .5)), lids=.02, jaw=T.amp(t, "Z"), yaw=.05, pitch=.30, lean=.14, blink=lt - .7)
        S3.wear(z)
        place(b, lerp(-1.2, .25, ease(seg(lt, 0, d1 * .6))), -.55, 0, 1.0)
        C.act(t, 0, look=(.5, -.9), wide=.8, brow=-.2, nod=.22, arms=(1.3, 1.3), blink=lt - 1.1)
        G.rotation_euler = (.10 + .03 * math.sin(lt * 16) * math.exp(-lt * 2), -.06, .3 + .5 * math.exp(-lt * 3))
        cam((lerp(.0, 1.9, ease(u)), lerp(-3.0, -3.2, u), lerp(3.7, 1.7, ease(u))), (lerp(.5, 1.25, ease(u)), lerp(.1, .0, u), lerp(.10, .62, ease(u))), 27, roll=lerp(-.12, .04, u))
        return {}
    return anim


def well(r=.62, L=4.6, n=9, z=1.15):
    """Inside the pipe, looking out of its mouth: bright rings that shrink to a round window."""
    E = K.empty("wl", (0, 0, z))
    E.rotation_euler = (PI / 2, 0, 0)                                                    # the mouth is at y = 0, we are deep inside (y < 0)
    V.lathe("wl", [(r * 1.02, 0), (r, L * .5), (r, L)], K.pbr("wlm", (.03, .20, .26), .30, coat=.6, bump=.15, bscale=9), E, n=80)
    for i in range(n):
        c = ((1, .45, .08), (.05, .75, .85))[i % 2]
        K.prim("torus", "wl", K.pbr("wlr%d" % (i % 2), c, .3, emit=c, es=.8), E, loc=(0, 0, L * (i + .3) / n), major_radius=r * .985, minor_radius=.022, major_segments=80)


def s_below(S, T):
    """From inside the pipe: a round piece of night, two heads in it, and a ruler that says fifteen."""
    A.hall(1., y=5.5, floor=False, seed=28)
    well()
    z, b = A.ziad((.30, .78, -.52), -.10), A.burghi()
    RL = K.empty("rl", (0, 0, 0))
    K.prim("cube", "rl", K.pbr("tpy", (1, .66, .04), .35, coat=.5), RL, scale=(.80, .010, .075), size=2, bevel=.004)
    dk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for i in range(16):
        K.prim("cube", "rl", dk, RL, loc=(-.60 + 1.20 * i / 15, -.011, .045 if i % 5 else .032), scale=(.005, .002, .026 if i % 5 else .040), size=2)
    D = V.digits("15", K.pbr("tpd", (1, .50, .06), .3, .2, emit=(1, .35, .04), es=.35, coat=.6), .40, .05, .012, None, (0, 0, 0))
    dr = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    DP = [(K.prim("uv_sphere", "dp", dr, None, segments=20, ring_count=12, radius=.02), i) for i in range(4)]
    K.light("AREA", (0, -1.6, 1.3), 24, (1, .85, .65), .5, (0, .6, 1.15))

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .40))
        place(b, lerp(-1.2, -.24, k), .52, -.02 + .02 * math.sin(lt * 5), lerp(.9, .15, k))
        C.act(t, T.amp(t, "B"), look=(.15 * math.sin(lt * 3), -.35), wide=.8, brow=-.6, tilt=.10 * math.sin(lt * 5), nod=.08, arms=(1.4, 1.4), blink=lt - .9)
        z.location.x = lerp(1.3, .34, ease(seg(lt, .15, .5)))
        hands(z, HANG, HANG, 1)
        K.face(z, brows=.8, lids=0, jaw=.1, pitch=.12, yaw=-.15, blink=lt - 1.2)
        S3.wear(z)
        j = ease(seg(lt, .35, .7))
        RL.location = (lerp(-1.6, 0, j), .02, .80)
        g = ease(seg(lt, .7, 1.0))
        D.location, D.scale = (0, -.10, .84), (g + .001,) * 3
        for o, i in DP:
            h = (lt * .55 + i / 4) % 1
            o.location, o.scale = (.3 * math.sin(i * 2), -4.4 * h * h, 1.15 + .25 * math.cos(i * 2)), (1, 1.7, 1)
        cam((.10 * math.sin(lt), lerp(-4.3, -1.9, ease(u)), 1.15 + .06 * math.sin(lt * 1.3)), (0, .3, 1.15), 27, roll=lerp(-.40, .08, ease(u)))
        return {}
    return anim


def s_fifty(S, T):
    """The city is cut open like a cake: hall, earth, pipe, and at the far end something blue. The camera runs along all of it."""
    K.world((.02, .035, .12), 1)
    ea = K.pbr("ert", (.30, .13, .055), .95, bump=.9, bscale=5, col2=(.17, .07, .04), cscale=1.4)
    top = K.pbr("grs", (.05, .26, .13), .9, bump=.6, bscale=18)
    o = K.prim("cube", "er", ea, None, loc=(10, 3, -2.0), size=2)
    for v in o.data.vertices:                                                             # real size, so that the earth is not stretched
        v.co = (v.co.x * 16, v.co.y * 1.6, v.co.z * 2)
    K.prim("cube", "er", top, None, loc=(10, 2.98, .03), scale=(16, 1.62, .05), size=2)
    q = random.Random(8)
    for i in range(46):                                                                   # stones, bones and a lost boot
        K.prim("ico_sphere", "er", K.pbr("ers%d" % (i % 3), ((.45, .40, .36), (.60, .46, .28), (.24, .20, .22))[i % 3], .9, bump=.6, bscale=9), None, loc=(q.uniform(-5, 24), 1.42, q.uniform(-3.6, -.2)), scale=(1.3, .5, .9), subdivisions=3, radius=q.uniform(.05, .20))
    gl = K.pbr("ppg", (.45, .90, 1), .05, coat=1., alpha=.13)
    PT = [Vector((-.6, 1.15, .1)), Vector((-.6, 1.15, -.9)), Vector((.6, 1.15, -1.45)), Vector((4, 1.15, -1.0)), Vector((8, 1.15, -1.9)), Vector((13, 1.15, -1.2)), Vector((18, 1.15, -2.0)), Vector((21.2, 1.15, -1.9))]
    K.tube("pp", PT, .23, gl)
    for i, c in enumerate(((1, .45, .08), (.05, .75, .85)) * 20):
        k = i / 39 * 6.999
        j = int(k)
        p = PT[j].lerp(PT[j + 1], k - j)
        d = (PT[j + 1] - PT[j]).to_track_quat("Z", "Y").to_euler()
        o = K.prim("torus", "pr", K.pbr("wlr%d" % (i % 2), c, .3, emit=c, es=1.0), None, loc=p, major_radius=.25, minor_radius=.022, major_segments=40)
        o.rotation_euler = d
    for i in range(7):                                                                    # houses asleep on top
        x = -3.4 + 3.3 * i
        c = ((.85, .40, .16), (.10, .40, .50), (.90, .66, .25), (.55, .14, .10))[i % 4]
        w, h = q.uniform(.55, .9), q.uniform(.8, 1.7)
        K.prim("cube", "hs", K.pbr("hsb%d" % (i % 4), c, .7), None, loc=(x, 2.6, h / 2 + .05), scale=(w, .6, h / 2), size=2, bevel=.03)
        K.prim("cone", "hs", K.pbr("hsr", (.20, .05, .06), .7), None, loc=(x, 2.6, h + .3), rot=(0, 0, PI / 4), radius1=w * 1.45, radius2=0, depth=.55, vertices=4)
        for s in (-1, 1):
            K.prim("cube", "hs", K.pbr("hsw", (1, .75, .3), .5, emit=(1, .60, .18), es=1.6), None, loc=(x + s * w * .45, 1.99, h * .55), scale=(.11, .02, .15), size=2)
    K.prim("cube", "se", K.pbr("sea8", (.02, .30, .48), .08, coat=1., emit=(.01, .20, .35), es=.3), None, loc=(27, 3, -1.4), scale=(5.6, 3, 1.4), size=2)
    I = Q.Octo(.34)
    D = V.digits("50", K.pbr("tpd", (1, .50, .06), .3, .2, emit=(1, .35, .04), es=.25, coat=.6), 1.5, .16, .03, None, (0, 1.0, 0))
    K.light("AREA", (4, -5, 5), 500, (1, .86, .70), 4, (6, 1.5, -1))
    K.light("AREA", (17, -5, 5), 500, (1, .86, .70), 4, (18, 1.5, -1))
    K.light("SUN", (0, 0, 9), .5, (.5, .7, 1), .05).rotation_euler = (.5, .4, 0)
    dur = T.w(9) - T.w(8)

    def pos(k):
        k = min(6.999, max(0, k * 7))
        j = int(k)
        return PT[j].lerp(PT[j + 1], k - j)

    def anim(t, lt, u):
        k = ease(min(1, u * 1.02))
        x = lerp(.3, 19.6, k)
        p = pos(seg(x, -.6, 21.2) * .86 + .13)
        I.R.location, I.R.rotation_euler = (p.x + .2, 1.05, p.z - .10), (0, 1.35, 0)
        I.pose(t, look=(.6, 0), lid=.3, tilt=.2, spread=.8, arms={i: dict(up=-.1, curl=.05 * math.sin(lt * 9 + i), first=-1.15, len=.9, wave=.5, floor=False) for i in range(8)})
        D.location = (x + .3 + 1.6 * (1 - ease(seg(lt, dur * .35, dur * .55))) * 3, .85, -.15)
        D.hide_render = lt < dur * .33
        cam((x - 1.0 * (1 - k), -4.4 - .6 * math.sin(PI * k), lerp(.4, -.2, k)), (x + .5, 1.2, -.72), 25, roll=.06 * math.sin(PI * 2 * k))
        return {}
    return anim


def s_shout(S, T):
    """Burghi asks the hole itself. His whole head is in it; the answer comes back three times."""
    A.hall(1., seed=30)
    moon()
    E, G = drain((0, -.2, 0), .36)
    show, n = A.marks([(p[0] - 1.9, p[1] + .2, p[2]) for p in track()])
    b = A.burghi(hat=False)
    z = A.ziad((1.25, .35, 0), -.55)
    rg = K.pbr("snr", (.25, .9, 1), .2, emit=(.10, .75, 1), es=1.6)
    R = [(K.prim("torus", "sr", rg, None, major_radius=.36, minor_radius=.012, major_segments=60), i) for i in range(4)]

    def anim(t, lt, u):
        for i in range(n):
            show(i, 1.)
        b.location, b.rotation_euler = (-.02, .52, .98), (2.55 + .05 * math.sin(lt * 6), 0, .06 * math.sin(lt * 4))   # upside down, head in the drain
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=.5, arms=(1.0 + .4 * math.sin(lt * 8), 1.0 - .4 * math.sin(lt * 8)))
        for o, i in R:
            k = (lt * 1.1 + i / 4) % 1
            o.location, o.scale = (0, -.2, .05 + 1.7 * k), (1 + .9 * k, 1 + .9 * k, 1)
            o.hide_render = k > .85 or T.amp(t, "B") < .1 and lt < .3
        hands(z, HANG, ((.24, -.34, 1.18, .3, 1.3), (-.24, -.34, 1.18, .3, 1.3)), .9)
        K.face(z, brows=.5, lids=.12, jaw=0, yaw=-.25, pitch=.18, blink=lt - .6)
        S3.wear(z)
        cam((lerp(-1.9, .3, ease(u)), lerp(-3.3, -3.8, u), lerp(1.7, .95, u)), (.30, 0, lerp(.72, .84, u)), 27, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_sea(S, T):
    """The other end: a round mouth in a harbour wall, a last drop, and all the water in the world."""
    K.world((.012, .035, .11), 1)
    K.Fog(14, 60, (.03, .10, .20), .9)
    st = K.pbr("hbr", (.30, .27, .30), .9, bump=.9, bscale=4)
    q = random.Random(4)
    for j in range(7):
        for i in range(-7, 5):
            if abs((i + .5 * (j % 2)) * .74 + .3) < .75 and 2 <= j <= 4 and abs(j - 3) < 1.6:
                continue
            K.prim("cube", "wb", st, None, loc=((i + .5 * (j % 2)) * .74 + .3 - 1.2 + 1.2, 1.6 + q.uniform(-.03, .03), -.6 + .42 * j), scale=(.35, .35, .195), size=2, bevel=.04)
    cp = K.pbr("hcp", (1, .50, .16), .25, 1.)
    K.prim("cylinder", "mo", K.pbr("blk", (.001, .002, .004), 1.), None, loc=(.0, 1.44, .66), rot=(PI / 2, 0, 0), radius=.50, depth=.10, vertices=64)
    K.prim("torus", "mo", cp, None, loc=(0, 1.34, .66), rot=(PI / 2, 0, 0), major_radius=.53, minor_radius=.075, major_segments=64)
    K.prim("cube", "mo", st, None, loc=(0, 1.75, .66), scale=(1.05, .30, .75), size=2)
    n = 70
    wa = K.pbr("seaw", (.01, .16, .26), .06, coat=1., bump=.25, bscale=5)
    W = K.mesh("sw", [(-9 + 18 * i / n, -7 + 8.7 * j / n, 0) for j in range(n + 1) for i in range(n + 1)], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], wa)
    XY = np.array([v.co for v in W.data.vertices])
    K.prim("cube", "wb", K.pbr("hbd", (.05, .045, .05), .95), None, loc=(0, 1.95, .6), scale=(9, .1, 2.6), size=2)
    I = Q.Octo(.62)
    f = A.bubbles(24, ((-.5, .5), (.3, 1.0), (-.5, .1)), 3, (.02, .05), .6)
    K.light("AREA", (-3, 1.0, 4), 240, (.60, .82, 1), 1.4, (0, .6, .3))
    K.light("AREA", (2.6, -3.4, 2.4), 160, (1, .72, .45), 1.4, (0, 1, .6))
    d = T.w(11) - T.w(10)

    def anim(t, lt, u):
        X = XY.copy()
        X[:, 2] = -.32 + .07 * np.sin(X[:, 0] * 1.5 + t * 2.0) * np.cos(X[:, 1] * .9 + t) + .035 * np.sin(X[:, 0] * 3.4 - t * 2.8 + X[:, 1] * 2)
        W.data.vertices.foreach_set("co", X.astype(np.float32).ravel())
        W.data.update()
        f(t)
        k = seg(lt, .15, d * .75)
        fall = ease(seg(k, .55, 1))
        y = lerp(1.6, .85, ease(seg(k, 0, .45))) - .45 * fall
        I.R.location, I.R.rotation_euler = (0, y, lerp(.46, .30, seg(k, 0, .5)) - 1.6 * fall * fall), (0, 0, 0)
        s = math.sin(PI * seg(k, 0, .5))
        I.R.scale = (.62 * (1 - .15 * s), .62, .62 * (1 - .25 * s))
        I.pose(t, look=(0, .3), wide=.6, lid=.1, low=.3, tilt=.5, arms={i: dict(up=.7 * fall, curl=.12, first=lerp(-.5, .3, fall), wave=.6, floor=False) for i in range(8)})
        cam((lerp(1.9, -.5, ease(u)), lerp(-2.9, -3.7, u), lerp(.55, 1.05, u)), (0, .9, lerp(.62, .48, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_no(S, T):
    """Ziad looks at the drain, then at Burghi, and smiles. Burghi walks backwards."""
    A.hall(1., seed=32)
    moon()
    drain((.35, -.55, 0), .30)
    z, b = A.ziad((1.05, .05, 0), -.45), A.burghi()

    def anim(t, lt, u):
        hands(z, HANG, ((.36, -.32, 1.05, .1, .6), (-.40, -.44, 1.16, .2, .9)), ease(seg(lt, .3, .7)))
        K.face(z, brows=.9, lids=.25, jaw=.12, yaw=lerp(.0, -.45, ease(seg(lt, .1, .4))), pitch=lerp(.25, -.02, seg(lt, .1, .4)), blink=lt - 1.0)
        S3.wear(z)
        place(b, lerp(-.55, -1.25, ease(seg(lt, .3, 1.5))), -.35 + .02 * math.sin(lt * 25), 0, lerp(.6, .8, u))
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=1, brow=-1, tilt=.09 * math.sin(lt * 17), arms=(2.1, 2.1), blink=lt - .9, yaw=.16 * math.sin(lt * 9))
        cam((lerp(.6, -.6, ease(u)), lerp(-3.5, -4.1, u), lerp(.7, 1.45, u)), (0, 0, lerp(1.02, 1.08, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_gone(S, T):
    """The drain burps. They turn into a noodle of blue, yellow and teal, and are gone. The hat stays, for a moment; then an orange arm collects it."""
    A.hall(1., seed=33)
    moon()
    E, G = drain((.2, -.3, 0), .32)
    z, b = A.ziad((.95, .10, 0), -.4), A.burghi(hat=False)
    HT = A.sou(None, 1.)
    L = Q.loose(None, r=.085, length=1.7)
    c = Vector((.2, -.3, 0))
    dur = T.dur - T.we(11) - .2

    def anim(t, lt, u):
        k = ease(seg(lt, .10, .80))
        for o, a0, r0, d in ((b, PI * .92, 1.05, 0.), (z, .45, .85, .12)):
            q = ease(seg(lt, .10 + d, .80 + d))
            a = a0 + 9 * q * q
            r = r0 * (1 - q)
            s = max(.001, 1 - q ** 1.5)
            o.location, o.rotation_euler = c + Vector((r * math.cos(a), r * math.sin(a), .9 * math.sin(PI * q) * (1 - q) - .4 * q)), (0, 1.0 * math.sin(PI * min(1, q * 1.3)), a * 1.5)
            o.scale = (s, s, s * (1 + 1.2 * math.sin(PI * q)))
        C.act(t, .8, look=(0, .3), wide=1, brow=-1, arms=(2.8, 2.8))
        hands(z, HANG, UP, ease(seg(lt, 0, .2)))
        K.face(z, brows=1, lids=0, jaw=.9)
        S3.wear(z)
        S3.HATS[z.name][0].scale = (max(.001, 1 - seg(lt, .4, .9)),) * 3
        j = seg(lt, .35, 1.05)                                                             # the hat spins down next to the drain
        g = ease(seg(lt, 1.25, 1.55))
        o_ = ease(seg(lt, 1.75, dur - .05))
        p = Vector((-.62, -.45, .12 + 1.3 * (1 - j * j)))
        wob = math.exp(-max(0, lt - 1.05) * 4) * .3
        HT.rotation_euler = (wob * math.sin(lt * 20), wob * math.cos(lt * 20), lt * 9 * (1 - j) + 2.6)
        up = c + Vector((-.05, 0, .55))
        tgt = Vector((-.40, -.45, .24))
        tip = (c + Vector((0, 0, -.6))).lerp(up, seg(g, 0, .4)).lerp(tgt, seg(g, .4, 1))
        if o_ > 0:
            tip = tgt.lerp(up, seg(o_, 0, .5)).lerp(c + Vector((0, 0, -.9)), ease(seg(o_, .45, 1)))
            p = tip + Vector((-.16 * (1 - o_), 0, -.10))
            HT.scale = (lerp(1, .55, ease(seg(o_, .4, .9))),) * 3
        HT.location = p
        L.set(*Q.reach(c + Vector((0, 0, -.9)), (0, 0, 1.4), tip, via=(tip.x * .5 + c.x * .5 + .05, tip.y, max(.2, tip.z + .75 * g * (1 - o_))), hook=.55, under=(0, 0, -1)))
        L.show(g > 0)
        cam((lerp(-1.2, -.3, ease(u)), lerp(-3.9, -3.2, ease(u)), lerp(1.7, 1.0, u)), (0, -.1, lerp(.95, .45, ease(seg(lt, .7, 1.4)))), 27, roll=lerp(.10, -.03, u))
        return {}
    return anim
