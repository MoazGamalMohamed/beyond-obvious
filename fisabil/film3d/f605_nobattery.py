"""FILM 6, scene 5: two towns, one wire, no battery. The best telephone call of 1859.

Lines: 0 Z listen. this is the strangest talk in the history of wires | 1 Z Boston says: take the battery out | 2 B and the other town? | 3 Z it took it out. and now both of them are... without electricity | 4 B then... the talk is over |
5 Z no, it began! how do you hear me now? | 6 B and what did the other one say? | 7 Z he said: better than with the battery! | 8 B what?! a phone that needs no charger?! | 9 Z they talked for two hours. and the sky pays the bill! | 10 B I want this subscription! |
11 Z so what pushes the electricity? this is the riddle
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f601_key import desk, key, sparks, tap
    from f602_breakfast import clock
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 3, "NOAA Research"), (5, 5, "NOAA Research"), (7, 7, "National Academies"), (9, 9, "Science History Institute")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_listen)), dict(t0=w(1) - .3, f=live(s_boston)), dict(t0=w(2) - .3, f=live(s_wire)), dict(t0=w(3) - .3, f=live(s_out)), dict(t0=w(4) - .3, f=live(s_curtain)), dict(t0=w(5) - .3, f=live(s_began)),
            dict(t0=w(6) - .3, f=live(s_ear)), dict(t0=w(7) - .3, f=live(s_better)), dict(t0=w(8) - .3, f=live(s_phone)), dict(t0=w(9) - .3, f=live(s_bill)), dict(t0=w(10) - .3, f=live(s_plug)), dict(t0=w(11) - .3, f=live(s_riddle))]


class Room:
    """A town of one room: a house cut open like a doll's house, on its own piece of hill. The clerk inside is called F."""

    def __init__(self, loc, kind, col, rot=0., s=1., seed=1):
        self.E = E = K.empty("rm", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        wl, tr = K.pbr("rw%d" % seed, col, .7, bump=.4, bscale=7, col2=tuple(.6 * c for c in col), cscale=2), K.pbr("hst", (.62, .50, .34), .8, bump=.3, bscale=9)
        for i in range(9):
            K.prim("cube", "w0", wl, E, loc=(-1.2 + .3 * i, .95, 1.05), scale=(.145, .04, 1.05), bevel=.008, size=2)
        for q in (-1, 1):
            K.prim("cube", "w1", wl, E, loc=(q * 1.38, .25, 1.05), scale=(.05, .74, 1.05), bevel=.01, size=2)
            K.prim("cube", "w2", tr, E, loc=(q * 1.38, -.50, 1.05), scale=(.075, .05, 1.08), bevel=.012, size=2)
            K.prim("cube", "w3", tr, E, loc=(q * .78, .22, 2.50), rot=(0, q * .56, 0), scale=(1.0, .95, .05), bevel=.015, size=2)
        K.prim("cube", "w4", tr, E, loc=(0, .20, .02), scale=(1.45, .80, .05), bevel=.015, size=2)
        g = K.pbr("gr%d" % seed, (.20, .07, .12), .9, bump=.8, bscale=4, col2=(.10, .05, .16), cscale=1.2)
        o = K.prim("ico_sphere", "w5", g, E, loc=(0, .2, -.05), scale=(1.75, 1.15, 1.05), subdivisions=6)
        for v in o.data.vertices:
            v.co.z = min(v.co.z, 0) * (1 + .5 * K.fbm(v.co.x * 2 + seed, v.co.y * 2, 0, 3))
        self.D = desk((0, 0, .82), 1.0, .30)
        self.D.parent = E
        self.K, self.KA = key(self.D)
        self.K.location = (.25, -.02, 0)
        self.F = W.Folk(kind, (0, .52, .05), 0, 1.)
        self.F.R.parent = E
        self.L = K.light("AREA", (0, -.75, 1.95), 24 * s * s, (1, .68, .36), .7, (0, .4, .9), E)
        gl = K.pbr("bel", (.10, .75, .60), .06, coat=1., emit=(.05, .9, .6), es=.35)
        K.prim("cylinder", "w6", K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9), E, loc=(0, .4, 2.98), radius=.045, depth=.45, vertices=20)
        V.lathe("w7", [(.022, 0), (.075, .01), (.07, .05), (.05, .07), (.045, .11), (0, .125)], gl, E, n=30).location = (0, .4, 3.18)

    def top(self):
        bpy.context.view_layer.update()
        return self.E.matrix_world @ Vector((0, .4, 3.24))


def link(a, b, n=22, sag=.9, r=.016):
    """A wire from a to b that lights up from inside: f(t, on, dir)."""
    cu = K.pbr("cwr", (.95, .38, .12), .25, 1., emit=(1, .22, .04), es=.5)
    P = [Vector(a).lerp(Vector(b), i / n) + Vector((0, 0, -4 * sag * (i / n) * (1 - i / n))) for i in range(n + 1)]
    K.tube("lk", P, r, cu)
    B = [K.prim("ico_sphere", "pu", K.pbr("pul", (1, .8, .5), .4, emit=(1, .50, .14), es=5.), None, subdivisions=2, radius=.055) for _ in range(14)]

    def f(t, on=1., d=1, sp=.8):
        for i, o in enumerate(B):
            q = (t * sp * d + (i // 2 + (i % 2) * .35) / 7) % 1
            x = q * n
            j = min(int(x), n - 1)
            o.location = P[j].lerp(P[j + 1], x - j)
            o.scale = (on * (1 if i % 2 else 1.4) + 1e-4,) * 3
    return f, P


def s_listen(S, T):
    """His ear on the post, a finger up. The wire over him is full of small lights that hurry."""
    A = W.night(1.1, W.RED, (0, 0, 1.4), seed=31.)
    h = W.desert(31)
    L = W.Line((.50, .05, 0), (7, 26, 0), 8, 2.6, h)
    W.cactus((-3.0, 5.0, h(-3, 5)), 1., 3)
    z = W.ziad((-.05, .0, 0), .1)

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t, 1, .30)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.40, -.22, 1.52, .2, 1.2), (-.46, -.34, 1.36 + .03 * math.sin(lt * 6), .2, .9)), k)
        K.face(z, brows=.5 + .3 * math.sin(lt * 3), lids=.25, jaw=T.amp(t, "Z"), yaw=-.18, pitch=.02, lean=.0, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.5, .2, ease(u)), lerp(-1.7, -3.0, ease(u)), lerp(1.2, 1.35, u)), (lerp(.1, .2, u), .1, lerp(1.55, 1.75, ease(u))), 27, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_boston(S, T):
    """The first room: the clerk lifts the battery off the table with both arms and shows it to nobody."""
    A = W.night(1., W.RED, (0, 0, 1.2), seed=32.)
    R = Room((0, 0, 0), "clerk1", (.10, .26, .34), -.10, 1., 1)
    f, P = link(R.top(), (6.5, 1.5, 3.6))
    J = W.jars(None, 3)
    J.parent = R.F.B

    def anim(t, lt, u):
        A.move(t)
        f(t, 1, 1, .6)
        R.KA.rotation_euler.x = .085 * tap(lt)
        k = ease(seg(lt, .7, 1.4))
        zq = lerp(.86, 1.30, k)
        w = .02 * math.sin(lt * 17) * k
        J.location, J.rotation_euler, J.scale = (w, -.46, zq - .05), (0, w * 2, 0), (.9,) * 3
        R.F.pose(t, look=(0, lerp(-.6, .5, k)), wide=.2 + .4 * k, brow=-.4 * k, a=(.36, -.44, zq), b=(-.36, -.44, zq), lean=-.08 * k, blink=lt - .6)
        cam((lerp(-2.6, .9, ease(u)), lerp(-4.6, -3.7, u), lerp(2.1, 1.5, u)), (0, .1, lerp(1.45, 1.25, u)), 27, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_wire(S, T):
    """Burghi sits on the wire like a bird, exactly in the middle between two towns, and swings his wheel."""
    A = W.night(1.2, W.GREEN, (0, 0, 1.6), seed=33.)
    R1, R2 = Room((-3.6, 2.2, -.6), "clerk1", (.10, .26, .34), .35, .8, 1), Room((3.6, 2.2, -.6), "clerk2", (.42, .16, .10), -.35, .8, 2)
    a, b_ = R1.top(), R2.top()
    f, P = link(a, (0, 1.0, 1.72), 14, .10)
    g, P2 = link((0, 1.0, 1.72), b_, 14, .10)
    b = W.burghi()
    B1 = W.bird((-.95, .92, 1.76), 1.5, (.95, .50, .06), 1)

    def anim(t, lt, u):
        A.move(t)
        f(t, 1, 1, .7)
        g(t, 1, 1, .7)
        for R in (R1, R2):
            R.KA.rotation_euler.x = .085 * tap(lt)
        R1.F.pose(t, look=(.8, 0), a=(.30, -.42, .92), wide=.3, blink=lt - .5)
        R2.F.pose(t, look=(-.8, 0), b=(-.30, -.42, .92), wide=.3, blink=lt - .9)
        s = math.sin(lt * 3.2)
        place(b, .15, .95, 1.36 + .03 * s, .55)
        b.rotation_euler.y = .10 * s
        C.act(t, T.amp(t, "B"), look=(.9, .1), wide=.5, brow=.4, tilt=-.10 * s, arms=(1.5, 1.5), blink=lt - 1.0)
        B1[1](lt, 0, 0, (.8, .1), lt - .4)
        cam((lerp(-1.6, .6, ease(u)), lerp(-3.7, -5.0, u), lerp(1.8, 2.3, u)), (0, 1.0, lerp(2.15, 2.0, u)), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_out(S, T):
    """Both batteries fly out of both houses at the same moment. Then both lamps go out, too."""
    A = W.night(1., W.VIOLET, (0, 0, 1.2), seed=34.)
    R = [Room((-1.75, .4, 0), "clerk1", (.10, .26, .34), .12, 1., 1), Room((1.75, .4, 0), "clerk2", (.42, .16, .10), -.12, 1., 2)]
    f, P = link(R[0].top(), R[1].top(), 16, .35)
    J = [W.jars(None, 3) for _ in R]
    p = max(1.0, T.w(3, 1) - T.w(3) + .3)
    d = max(p + .7, T.we(3) - T.w(3) - .4)

    def anim(t, lt, u):
        A.move(t)
        off = seg(lt, d, d + .25)
        f(t, 1 - seg(lt, p, p + .3), 1, .7)
        k = seg(lt, p - .35, p)
        q = seg(lt, p, p + 1.15)
        for i, (r, j) in enumerate(zip(R, J)):
            s = -1 if i == 0 else 1
            r.L.data.energy = 24 * (1 - .93 * off)
            up = ease(k) * (1 - seg(lt, p + .1, p + .35))
            h = (s * (.20 - .3 * up), -.42, .90 + .30 * up)
            r.F.pose(t, look=(s * .5 * k, .2), wide=.3 + .6 * off, brow=-.3 - .5 * off, a=(h[0] + .20, h[1], h[2]), b=(h[0] - .20, h[1], h[2]), blink=lt - d - .4)
            x0 = s * 1.75 + h[0]
            j.location = (x0 + s * .15 * q * 3, lerp(0, -1.9, q), h[2] + .05 + 1.5 * q - 3.6 * q * q)
            j.rotation_euler = (4 * q, 3 * s * q, 0)
            r.KA.rotation_euler.x = .085 * tap(lt) * (lt < p)
        cam((lerp(.8, -.3, ease(u)), lerp(-6.2, -5.5, u), lerp(1.2, 1.9, u)), (0, .2, lerp(1.40, 1.35, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_curtain(S, T):
    """He pulls a red curtain across the picture. The talk is over, please go home."""
    K.world((.01, .006, .015), 1)
    b = W.burghi()
    rd = K.pbr("cur", (.55, .015, .03), .75, sss=.1, bump=.2, bscale=20)
    n, m = 90, 24
    CU = [K.mesh("cu", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], rd) for _ in range(2)]
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    FR = [K.prim("uv_sphere", "tf", go, None, scale=(.028, .028, .05), segments=16, ring_count=10) for _ in range(44)]
    fl = K.pbr("dkw", (.22, .08, .035), .35, coat=.5, bump=.4, bscale=5)
    for i in range(14):
        K.prim("cube", "fl", fl, None, loc=(-2.6 + .4 * i, 0, -.03), scale=(.195, 2.4, .03), bevel=.006, size=2)
    K.light("SPOT", (-.6, -4.2, 4.2), 900, (1, .90, .72), .1, (0, 0, 1.1), angle=26)
    K.light("AREA", (2.4, -2, 1.2), 40, (.5, .3, 1), 1.2, (0, 0, 1))
    K.light("AREA", (-2.8, -1.5, .6), 26, (1, .35, .12), 1., (0, 0, 1))

    def anim(t, lt, u):
        k = ease(seg(lt, .0, 1.5))
        g = 0
        for q, o in zip((-1, 1), CU):
            x1 = lerp(1.9, .0, k)                                                       # inner edge
            co = []
            for j in range(m + 1):
                z = 2.9 * (1 - j / m)
                for i in range(n + 1):
                    f = i / n
                    x = q * lerp(x1, 2.9, f)
                    a = f * 2 * PI * 9
                    co += (x + q * .05 * math.sin(lt * 4 + z * 2) * (1 - f) * (1 - z / 2.9), .75 + lerp(.13, .07, 1 - k) * math.sin(a + .3 * math.sin(z * 2 + lt * 3)) - .02, z)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
            for i in range(22):
                f = i / 21
                FR[g].location = (q * lerp(x1, 2.9, f), .75 + .10 * math.sin(f * 2 * PI * 9) - .03, .06)
                g += 1
        s = 1 - k
        place(b, lerp(-1.25, -.05, k), .05, .02 * abs(math.sin(lt * 9)) * s, lerp(.6, 0, k))
        C.act(t, T.amp(t, "B"), look=(0, lerp(.2, -.2, k)), wide=.1, brow=-.7, nod=.10 + .16 * ease(seg(lt, 1.5, 2.0)), arms=(lerp(2.0, .5, k), lerp(1.3, .5, k)), blink=lt - 1.5)
        cam((lerp(1.1, -.3, ease(u)), lerp(-3.4, -3.0, u), lerp(1.0, 1.25, u)), (lerp(-.25, 0, ease(u)), 0, lerp(1.1, 1.06, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_began(S, T):
    """From above the mountains: one light leaves a house, runs over hill after hill, and another window wakes."""
    A = W.night(1.4, W.RED, (0, 4, 1), seed=36.)
    h = W.desert(36, flat=0, size=(60, 60), n=220)
    R1, R2 = Room((-2.3, .2, .55), "clerk1", (.10, .26, .34), .30, .95, 1), Room((4.6, 9.0, 1.2), "clerk2", (.42, .16, .10), -.25, 1.1, 2)
    a, b_ = R1.top(), R2.top()
    L = W.Line((-.6, 1.4, 0), (3.4, 7.8, 0), 5, 2.5, h)
    P = [a] + [p for p in L.W[0]] + [b_]
    K.tube("lk", [a, a.lerp(P[1], .5) - Vector((0, 0, .15)), P[1]], .013, bpy.data.materials["cwr"])
    K.tube("lk", [P[-2], P[-2].lerp(b_, .5) - Vector((0, 0, .15)), b_], .013, bpy.data.materials["cwr"])
    B = [K.prim("ico_sphere", "pu", bpy.data.materials["pul"], None, subdivisions=3, radius=.09 - .008 * i) for i in range(9)]
    HL = K.light("POINT", (0, 0, 0), 30, (1, .55, .2), .1)
    go = max(.6, T.w(5, 1) - T.w(5) + .1)

    def anim(t, lt, u):
        A.move(t, 1.1)
        L.pulse(t, 0)
        on = lt > go
        R1.L.data.energy = 24 if on else 3
        q0 = seg(lt, go, go + 1.5)
        R2.L.data.energy = 60 if q0 >= 1 else 3
        for i, o in enumerate(B):
            x = max(0, q0 - .02 * i) * (len(P) - 1)
            j = min(int(x), len(P) - 2)
            o.location = P[j].lerp(P[j + 1], x - j)
            o.scale = (1 if on and q0 < 1 else 1e-4,) * 3
        HL.location, HL.data.energy = B[0].location + Vector((0, -.2, .1)), 40 * (on and q0 < 1)
        R1.KA.rotation_euler.x = .085 * tap(lt) * on
        R1.F.pose(t, look=(.2, -.5), wide=.5, brow=.3, a=(.27, -.42, .95 - .03 * tap(lt)), blink=lt - .5)
        R2.F.pose(t, look=(0, 0), wide=1 if q0 >= 1 else 0, brow=.8, a=(.42, -.2, 1.35) if q0 >= 1 else None, b=(-.42, -.2, 1.35) if q0 >= 1 else None, blink=.06 if q0 < 1 else 9)
        k = ease(u)
        cam((lerp(-3.6, .6, k), lerp(-3.4, -3.0, k), lerp(1.8, 3.6, k)), (lerp(-2.1, 2.4, k), lerp(.4, 6, k), lerp(1.7, 2.2, k)), lerp(27, 25, k), roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_ear(S, T):
    """A brass ear trumpet as big as himself, its mouth on the wire. He hears everything and shares nothing."""
    A = W.night(1.1, W.RED, (0, 0, 1.4), seed=37.)
    W.desert(37, flat=14)
    f, P = link((-5, .55, 1.45), (5, .55, 1.45), 26, .05, .014)
    b = W.burghi()
    HR = K.empty("hr")
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    o = V.lathe("h", [(.02, 0), (.03, .10), (.05, .30), (.10, .50), (.20, .64), (.34, .72), (.35, .735), (.33, .73), (.19, .655), (.085, .51), (.035, .30), (.015, .10)], go, HR, n=70)
    nt = W.notes(7, (.4, .9, 1))

    def anim(t, lt, u):
        A.move(t)
        f(t, 1, 1, .35)
        s = math.sin(lt * 5)
        place(b, -.42, -.05, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.7, .5 * math.sin(lt * 2)), wide=.6, brow=.6, tilt=.18 + .03 * s, arms=(1.0, 1.75), blink=lt - .7)
        HR.location, HR.rotation_euler = (-.12, -.02, 1.37), (0, 1.35 + .03 * s, .35)
        nt(lt, [(.45, .3, 1.35)], 1, .7)
        cam((lerp(1.7, .2, ease(u)), lerp(-2.0, -2.8, u), lerp(1.1, 1.4, u)), (lerp(.1, -.02, u), 0, lerp(1.35, 1.32, u)), 27, roll=lerp(.11, -.05, u))
        return {}
    return anim


def s_better(S, T):
    """The battery has eyes, a straw hat and a deck chair. It has retired."""
    A = W.night(1.2, W.RED, (0, 0, .9), seed=38.)
    W.desert(38, flat=14)
    W.cactus((-2.6, 3.4, 0), 1.0, 3, (.55, .10, .06))
    R = Room((2.0, 2.3, -.05), "clerk2", (.42, .16, .10), -.35, 1., 2)
    f, P = link(R.top(), (-7, 4, 3.6), 20, .3)
    CH = K.empty("ch", (-.25, -.15, 0))
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for q in (-1, 1):
        K.tube("c0", [(q * .36, -.62, .02), (q * .36, .50, .92)], .025, wd, CH)
        K.tube("c0", [(q * .36, .55, .02), (q * .36, -.45, .55)], .025, wd, CH)
    cl = [K.pbr("dc%d" % i, c, .8, sss=.2) for i, c in enumerate(((.95, .45, .05), (.92, .90, .84)))]
    for i in range(8):
        P0 = [((i - 3.5) * .085, lerp(-.50, .48, j / 8), .58 - .30 * math.sin(PI * min(1, j / 8 * 1.15)) + .34 * (j / 8) ** 2) for j in range(9)]
        K.tube("c1", P0, .040, cl[i % 2], CH).scale = (1, 1, 1)
    J = W.jars(CH, 1)
    J.location, J.rotation_euler, J.scale = (0, -.02, .42), (-.42, 0, 0), (2.4,) * 3
    e = Z5.eyes(J, .030, .036, -.092, .205)
    mo = K.tube("jm", [(-.030, 0, .008), (0, -.008, -.006), (.030, 0, .008)], .006, K.pbr("5k", (.01, .01, .02), .04, coat=1.), J)
    mo.location = (0, -.10, .145)
    W.cowhat(J, (0, 0, .35), .42, (.80, .62, .30))
    UM = K.empty("um", (.72, .35, 0))
    K.prim("cylinder", "u0", K.pbr("whs", (.95, .92, .85), .4), UM, loc=(0, 0, .95), radius=.02, depth=1.9, vertices=14)
    for i in range(12):                                                                 # the sunshade, wedge by wedge
        a = 2 * PI * i / 12
        v = [(0, 0, 1.98)] + [(.80 * r * math.cos(a + d), .80 * r * math.sin(a + d), 1.98 - .32 * r * r) for r in (.35, .7, 1) for d in (0, PI / 12, PI / 6)]
        K.mesh("u1", v, [(0, 1, 2), (0, 2, 3)] + [(1 + 3 * j + k, 4 + 3 * j + k, 5 + 3 * j + k, 2 + 3 * j + k) for j in range(2) for k in range(2)], cl[i % 2], UM)
    gl = V.lathe("gl", [(.0, 0), (.05, 0), (.065, .16), (.058, .16), (.045, .01)], K.pbr("lmn", (1, .75, .10), .1, coat=1., emit=(1, .5, .02), es=.3), None, n=36)
    gl.location = (.34, -.55, .40)
    K.prim("cylinder", "tb", wd, None, loc=(.34, -.55, .38), radius=.17, depth=.03, vertices=40)
    K.prim("cylinder", "tb", wd, None, loc=(.34, -.55, .19), radius=.025, depth=.38, vertices=16)
    K.tube("sw", [(.34, -.55, .42), (.36, -.55, .62), (.42, -.57, .67)], .008, K.pbr("trr", (.70, .03, .03), .35, coat=.6))

    def anim(t, lt, u):
        A.move(t)
        f(t, 1, -1, .5)
        R.KA.rotation_euler.x = .085 * (math.sin(lt * 24) > 0)
        s = math.sin(lt * 9)
        R.F.R.location.z = .05 + .06 * abs(s)
        R.F.pose(t, look=(-.4, .2), wide=.7, brow=.8, tilt=.12 * s, a=(.42, -.22, 1.22 + .10 * s), b=(-.42, -.22, 1.22 - .10 * s), talk=.6, blink=9)
        Z5.look(e, .3 * math.sin(lt * 1.5), .2, .030, .06 if .9 < lt % 2.4 < 1.5 else 9, 0)
        J.rotation_euler.y = .05 * math.sin(lt * 3)
        UM.rotation_euler.z = .15 * lt
        cam((lerp(-1.7, .5, ease(u)), lerp(-2.8, -3.2, u), lerp(.9, 1.3, u)), (.12, .1, lerp(.85, 1.0, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_phone(S, T):
    """He holds up a phone from another century. No cable. The sky charges it: the bar goes past the edge."""
    A = W.night(1.2, W.GREEN, (0, 0, 1.4), seed=39.)
    W.desert(39, flat=14)
    W.street(3, 6)
    b = W.burghi()
    PH = K.empty("ph")
    K.prim("cube", "p0", K.pbr("5k", (.01, .01, .02), .04, coat=1.), PH, scale=(.15, .015, .29), bevel=.03, size=2)
    K.prim("cube", "p1", K.pbr("scr", (.02, .06, .16), .2, coat=1., emit=(.03, .12, .40), es=.8), PH, loc=(0, -.016, 0), scale=(.135, .003, .272), bevel=.02, size=2)
    wh, gr = K.pbr("scw2", (1, 1, 1), .4, emit=(.8, .9, 1), es=1.2), K.pbr("scg", (.1, 1, .35), .4, emit=(.05, 1, .25), es=1.8)
    for x, z, a, c in ((0, .15, .075, .007), (0, -.09, .075, .007), (-.075, .03, .007, .127), (.075, .03, .007, .127), (0, .172, .03, .015)):
        K.prim("cube", "p2", wh, PH, loc=(x, -.022, z), scale=(a, .003, c), size=2)
    BR = [K.prim("cube", "p3", gr, PH, loc=(0, -.024, -.055 + .043 * i), scale=(.058, .003, .017), size=2) for i in range(5)]
    bo = W.bolts(3, (.2, 1, .5), 6., .010)
    L = K.light("POINT", (0, -.6, 1.5), 4, (.1, 1, .4), .1)

    def anim(t, lt, u):
        A.move(t)
        place(b, -.30, .1, 0, .15)
        C.act(t, T.amp(t, "B"), look=(.8, .4), wide=1, brow=-.7, tilt=.08, arms=(.6, 2.35), blink=lt - 1.2)
        bpy.context.view_layer.update()
        c = max((bpy.data.objects[q].matrix_world.translation for q in ('b_hand.1', 'b_hand.-1')), key=lambda v: v.z)
        PH.location, PH.rotation_euler = c + Vector((.02, -.05, .27)), (-.05, .10 + .04 * math.sin(lt * 4), .12)
        n = 1 + int(lt * 4) % 6
        for i, o in enumerate(BR):
            o.hide_render = i >= n
        for k in range(3):
            bo(k, (.36 + .7 * math.sin(k * 2 + int(lt * 6)), .3, 3.2), PH.location + Vector((0, 0, .30)), t, (int(lt * 12) + k) % 3 == 0, .10)
        L.data.energy = 3 + n
        cam((lerp(-.9, .5, ease(u)), lerp(-1.8, -2.6, u), lerp(1.2, 1.38, u)), (lerp(.15, .02, u), 0, lerp(1.38, 1.30, u)), 27, roll=lerp(-.11, .07, u))
        return {}
    return anim


def s_bill(S, T):
    """Two hours in ten seconds: the hands of the clock fly, the tea is drunk, and out of the sky falls a very long bill."""
    A = W.night(1.3, W.RED, (0, 0, 1.4), seed=40.)
    R = [Room((-2.15, .5, -.2), "clerk1", (.10, .26, .34), .22, .95, 1), Room((2.15, .5, -.2), "clerk2", (.42, .16, .10), -.22, .95, 2)]
    f, P = link(R[0].top(), R[1].top(), 16, .20)
    CK, hh, mm = clock(None, .55)
    CK.location = (0, .3, 1.15)
    tn = K.pbr("tin", (.55, .75, .85), .25, .6, coat=.5)
    CP = []
    for r in R:
        o = V.lathe("mg", [(0, 0), (.055, 0), (.065, .10), (.055, .10), (.045, .01)], tn, r.F.B, n=36)
        CP.append(o)
    o, lay = W.paper(150, .56)
    b0 = max(1.0, T.w(9, 1) - T.w(9) + .2)
    d = max(b0 + 1.4, T.we(9) - T.w(9) + .5)

    def anim(t, lt, u):
        A.move(t)
        f(t, 1, 1 if int(lt * 2) % 2 else -1, .6)
        q = ease(seg(lt, .2, d))
        mm.rotation_euler.y, hh.rotation_euler.y = q * 4 * PI, 2 * PI * (1 + 2 * q) / 12
        for i, (r, c) in enumerate(zip(R, CP)):
            s = math.sin(lt * 5 + i * PI)
            r.KA.rotation_euler.x = .085 * (s < 0) * tap(lt)
            hd = (.30, -.40, 1.0 + .13 * max(0, s))
            r.F.pose(t, look=(-.7 if i else .7, .1), wide=.3, brow=.5, a=hd, b=(-.32, -.42, .92 - .03 * tap(lt)), talk=max(0, -s) * abs(math.sin(lt * 14)), nod=-.10 * max(0, s), blink=lt - .8 - .5 * i)
            c.location = (hd[0], hd[1] - .06, hd[2])
        k = ease(seg(lt, b0, b0 + 1.1))
        lay(lambda p: (.10 * math.sin(p * 9 + lt * 2), -.75 + .07 * math.sin(p * 13 - lt * 3), 4.6 - 4.55 * p * 1.0), lambda p: (-1, .25 * math.sin(p * 7 + lt * 2), -.05), 0, max(.02, .86 * k))
        cam((lerp(-1.9, .7, ease(u)), lerp(-5.4, -6.0, u), lerp(1.0, 1.9, u)), (0, .2, lerp(1.30, 1.55, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_plug(S, T):
    """On the roof of the house he has put the wire into his own chest. He purrs. He glows."""
    A = W.night(1.3, W.RED, (0, 0, 1.2), seed=41.)
    W.desert(41, flat=14)
    L = W.Line((-6, 3.2, 0), (8, 4.6, 0), 4, 3.0, None)
    tr = K.pbr("hst", (.62, .50, .34), .8, bump=.3, bscale=9)
    for i in range(9):
        K.prim("cube", "rf", tr, None, loc=(-2.0 + .5 * i, .3, .40), scale=(.24, 1.3, .03), bevel=.012, size=2)
    b = W.burghi()
    cu = K.pbr("cwr3", (.95, .38, .12), .25, 1., emit=(1, .30, .06), es=.9)
    top = L.T[1][0]
    CB = K.empty("cb")
    n = 24
    TB = K.mesh("tb", [(0, 0, 0)] * (n * 8), [(j * 8 + q, j * 8 + (q + 1) % 8, (j + 1) * 8 + (q + 1) % 8, (j + 1) * 8 + q) for j in range(n - 1) for q in range(8)], cu)
    PL = K.empty("pl")
    K.prim("cube", "pg", K.pbr("trr", (.70, .03, .03), .35, coat=.6), PL, scale=(.06, .06, .05), bevel=.015, size=2)
    LT = [K.light("POINT", (0, 0, 0), 0, (1, .62, .25), .15)]
    ht = [K.prim("torus", "ho", K.pbr("hal", (1, .7, .2), .4, emit=(1, .45, .06), es=2.), None, rot=(PI / 2, 0, 0), major_radius=.42, minor_radius=.008, major_segments=80) for _ in range(3)]

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        s = math.sin(lt * 4)
        place(b, 0, .1, .46 + .02 * s, .10 * s)
        C.act(t, T.amp(t, "B"), look=(0, .3), wide=0, brow=.9, tilt=.12 * s, nod=-.10, arms=(1.9 + .2 * s, 1.9 - .2 * s), blink=.07 if 1.2 < lt < 1.9 else 9)
        pp = Vector((.27, -.10, .98))
        PL.location, PL.rotation_euler = pp, (0, .3, -.4)
        m = Vector((1.3, .2, .75 + .1 * s))
        for j in range(n):
            q = j / (n - 1)
            p = pp * (1 - q) ** 2 + m * 2 * q * (1 - q) + top * q * q
            for i in range(8):
                a = 2 * PI * i / 8
                TB.data.vertices[j * 8 + i].co = p + Vector((math.cos(a) * .6, .4 * math.sin(a), math.sin(a))) * .018
        TB.data.update()
        g = .5 + .5 * math.sin(lt * 9)
        LT[0].location, LT[0].data.energy = (0, -.45, 1.05), 8 + 8 * g
        for i, o in enumerate(ht):
            q = (lt * .9 + i / 3) % 1
            o.location, o.scale = (0, .25, 1.05), (.8 + 1.3 * q,) * 3
            o.hide_render = q > .85
        cam((lerp(1.4, -.4, ease(u)), lerp(-2.4, -3.2, u), lerp(1.2, 1.55, u)), (.10, 0, lerp(1.25, 1.38, u)), 27, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_riddle(S, T):
    """The loose wire in his hand bends itself into a question. The two of them look at it; it looks at the sky."""
    A = W.night(1.2, W.RED, (0, 0, 1.4), seed=42.)
    h = W.desert(42)
    L = W.Line((2.4, 1.6, 0), (-9, 22, 0), 7, 2.9, h)
    W.cactus((3.6, 7.0, h(3.6, 7)), 1.2, 2, (.1, .2, .4))
    z, b = W.ziad((-.72, .1, 0), .40), W.burghi()
    cu = K.pbr("cwr4", (1, .50, .16), .25, 1., emit=(1, .30, .06), es=1.6)
    Q0 = []                                                                              # the Arabic question mark opens to the right
    for i in range(24):
        a = lerp(-.15, 1.42 * PI, i / 23)
        Q0.append(Vector((.21 * math.cos(a) * 1 + 0, 0, .70 + .21 * math.sin(a))))
    Q0 = [Vector((.21 * math.cos(lerp(.10, 1.42 * PI, i / 23)), 0, .72 + .21 * math.sin(lerp(.10, 1.42 * PI, i / 23)))) for i in range(24)] + [Vector((.0, 0, .47)), Vector((.03, 0, .38)), Vector((.03, 0, .28))]
    N = len(Q0)
    o = K.mesh("qm", [(0, 0, 0)] * (N * 10), [(j * 10 + q, j * 10 + (q + 1) % 10, (j + 1) * 10 + (q + 1) % 10, (j + 1) * 10 + q) for j in range(N - 1) for q in range(10)], cu)
    dt = K.prim("uv_sphere", "qd", cu, None, segments=30, ring_count=20, radius=.045)
    HL = K.light("POINT", (.10, -.3, 1.6), 0, (1, .55, .2), .15)
    f = sparks(20, .008)
    p = T.w(11, 1) - T.w(11) + .3

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        k = ease(seg(lt, p - .5, p + .5))
        B0 = Vector((.12, -.20, .86 + .03 * math.sin(lt * 3)))
        pts = []
        for j, c in enumerate(Q0):
            r = 1 - j / (N - 1)
            w = Vector((.16 * math.sin(r * 9 + lt * 9), .05 * math.cos(r * 7 + lt * 7), .25 + .75 * r))
            pts.append(B0 + w.lerp(c, k) + Vector((.012 * math.sin(lt * 9 + j * .5), 0, 0)))
        for j, q in enumerate(pts):
            for i in range(10):
                a = 2 * PI * i / 10
                d = (pts[min(N - 1, j + 1)] - pts[max(0, j - 1)]).normalized()
                e1 = d.cross(Vector((0, 1, 0))).normalized()
                o.data.vertices[j * 10 + i].co = q + (e1 * math.cos(a) + Vector((0, 1, 0)) * math.sin(a)) * .026
        o.data.update()
        dt.location, dt.scale = B0 + Vector((.03, 0, .16)), (max(.001, k),) * 3
        HL.location, HL.data.energy = B0 + Vector((0, -.3, .7)), 10 * k + 2
        f(lt, B0 + Vector((.03, 0, .16)), k < .95, .3)
        hands(z, HANG, ((.36, -.40, 1.18, -.3, .8), (-.32, -.36, 1.10, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.1, jaw=T.amp(t, "Z"), yaw=.45, pitch=-.03, blink=lt - .9)
        S3.wear(z)
        place(b, .92, .0, 0, -.55)
        C.act(t, 0, look=(-.8, .4), wide=.8, brow=-.4, tilt=.14, arms=(.5, .5), blink=lt - 1.4)
        q = ease(u)
        cam((lerp(-1.3, .15, q), lerp(-2.6, -3.7, q), lerp(1.1, 1.0, q)), (lerp(.0, .08, q), .1, lerp(1.30, 1.55, q)), 27, roll=lerp(-.09, .04, u))
        return {}
    return anim
