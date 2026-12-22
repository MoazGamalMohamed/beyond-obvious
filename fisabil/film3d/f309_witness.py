"""FILM 3, scene 9: the witness.

Lines: 0 Z this is Cassini, a ship with no people. it went round Saturn for thirteen years | 1 B and what did it see? | 2 Z at first nothing. but its compass shivered | 3 B ghosts! | 4 Z something bends the magnetic field round the moon |
5 Z so the scientists said: go nearer | 6 B do NOT go nearer! this is how horror films begin | 7 Z it went near, and saw the fountains. then it flew INTO them | 8 B into the leak? with no umbrella? | 9 Z and it tasted the water |
10 B and how did it taste? | 11 Z salty | 12 B salty... like the sea? | 13 Z because it IS a sea. under our feet
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import vents as V
    from f303_powder import field, pair
    from f306_ring import space, plume
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "NASA"), (2, 4, "NASA / Dougherty 2006"), (7, 7, "NASA"), (11, 13, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ship)), dict(t0=w(0, 5) - .3, f=live(s_loops)), dict(t0=w(1) - .3, f=live(s_notes)), dict(t0=w(2) - .3, f=live(s_needle)), dict(t0=w(3) - .3, f=live(s_ghost)),
            dict(t0=w(4) - .3, f=live(s_lines)), dict(t0=w(5) - .3, f=live(s_dish)), dict(t0=w(6) - .3, f=live(s_cinema)), dict(t0=w(7) - .3, f=live(s_near)), dict(t0=w(7, 3) - .2, f=live(s_into)),
            dict(t0=w(8) - .3, f=live(s_umbrella)), dict(t0=w(9) - .3, f=live(s_taste)), dict(t0=w(10) - .3, f=live(s_lean)), dict(t0=w(11) - .2, f=live(s_salt)), dict(t0=w(12) - .3, f=live(s_shell)),
            dict(t0=w(13) - .3, f=live(s_down))]


def s_ship(S, T):
    """Gold foil, a white dish, a very long arm: Cassini goes past so near that you can count the bolts."""
    S3.sky((5, 30, -3), 10)
    X = S3.cassini(1.)
    K.light("AREA", (-4, -4, 5), 650, (1, .94, .84), 2, (0, 0, .5))
    K.light("AREA", (3, 1.5, -2), 260, (1, .55, .15), 3, (0, 0, .5))
    K.light("AREA", (2, 4, 3), 200, (.45, .25, 1), 2, (0, 0, .5))

    def anim(t, lt, u):
        X["root"].location = (lerp(.9, -.4, u), 0, 0)
        X["root"].rotation_euler = (.75 + .1 * u, .15 * math.sin(t * .8), lerp(-.7, .5, u))
        cam((lerp(-2.0, 1.8, ease(u)), lerp(-3.4, -4.6, u), lerp(-.6, 1.5, u)), (0, 0, .45), 26, roll=lerp(-.25, .12, u))
        return {}
    return anim


def s_loops(S, T):
    """Thirteen years in two seconds: thirteen loops of light round Saturn, each tilted another way."""
    space()
    R = K.empty("sat")
    M14.saturn(R, 1.5)
    R.rotation_euler = (.0, .16, 0)
    N = 13
    LP = []
    for i in range(N):
        a, e, inc, w_ = 4.0 + 1.3 * math.sin(i * 2.3), .35, .75 * math.sin(i * 1.7), i * .48
        P = []
        for k in range(97):
            f = 2 * PI * k / 96
            r = a * (1 - e * e) / (1 + e * math.cos(f))
            p = Vector((r * math.cos(f), r * math.sin(f), 0))
            p.rotate(__import__("mathutils").Euler((inc, 0, w_)))
            P.append(p)
        c = [(1, .45, .05), (1, .75, .25), (.3, .8, 1)][i % 3]
        LP.append((K.tube("lp", P, .014, K.pbr("lp%d" % (i % 3), c, .4, emit=c, es=3.)), P))
    X = S3.cassini(.20)
    K.light("SUN", (0, 0, 0), 3.4, (1, .95, .86), .02, (.6, .7, -.35))
    M14.matte()
    d = max(1.2, T.we(0) - T.w(0, 5) + .2)

    def anim(t, lt, u):
        s = min(N - 1e-3, N * ease(seg(lt, .05, d)))
        for i, (o, P) in enumerate(LP):
            o.data.bevel_factor_end = max(.0005, min(1, s - i))
            o.hide_render = s < i
        i = int(s)
        q = (s - i) * 96
        P = LP[i][1]
        k = min(95, int(q))
        X["root"].location = P[k].lerp(P[k + 1], q - k)
        X["root"].rotation_euler = (t * 2, 0, t * 3)
        cam((lerp(-5, 4, ease(u)), lerp(-12.5, -11, u), lerp(2.0, 6.5, u)), (0, 0, 0), 25, roll=lerp(.16, -.12, u))
        return {}
    return anim


def s_notes(S, T):
    """The reporter leans in with a notebook, a pencil behind the ear he has not got."""
    g, h, F = field(61., sat=(15, 50, 13))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    N, P = K.empty("nb"), K.empty("pn")
    K.prim("cube", "n0", K.pbr("nbk", (.80, .10, .06), .5), N, scale=(.15, .012, .20), bevel=.01, size=2)
    K.prim("cube", "n1", K.pbr("nbp", (.94, .92, .84), .8), N, loc=(0, .014, 0), scale=(.14, .006, .19), size=2)
    for i in range(7):
        K.prim("torus", "n2", K.pbr("nbs", (.7, .72, .75), .2, 1.), N, loc=(-.12 + .04 * i, .005, .20), rot=(0, PI / 2, 0), major_radius=.020, minor_radius=.004, major_segments=24)
    K.prim("cylinder", "p0", K.pbr("pny", (1, .62, .04), .4), P, radius=.014, depth=.24, vertices=6)
    K.prim("cone", "p1", K.pbr("pnw", (.8, .55, .3), .6), P, loc=(0, 0, -.14), rot=(PI, 0, 0), radius1=.014, radius2=.002, depth=.04, vertices=12)
    S3.lights(1., (0, 0, 1.))

    def anim(t, lt, u):
        F.move(t)
        b.rotation_euler = (0, 0, lerp(-.35, -.05, u))
        C.act(t, T.amp(t, "B"), look=(.3, .2 - .8 * (.5 + .5 * math.sin(lt * 5))), wide=.3, brow=.8, tilt=-.12, arms=(1.5, 1.4), nod=.05, blink=lt - .6)
        N.location, N.rotation_euler = (.12, -.52, h(0, 0) + .90), (.7, 0, .1)
        P.location, P.rotation_euler = (-.05 + .05 * math.sin(lt * 17), -.62, h(0, 0) + 1.08 + .02 * math.sin(lt * 31)), (.5, -.5, 0)
        cam((lerp(-1.1, .6, ease(u)), lerp(-2.4, -2.0, u), lerp(1.6, 1.25, u)), (.03, 0, 1.05), 30, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_needle(S, T):
    """A brass compass as big as a table. The needle sleeps... and shivers."""
    space()
    br, wh, gl = K.pbr("cb", (.95, .58, .16), .2, 1.), K.pbr("cw", (.93, .88, .74), .5), None
    R = K.empty("cmp")
    K.prim("cylinder", "c0", br, R, loc=(0, 0, -.12), radius=1.5, depth=.30, vertices=120, bevel=.05)
    K.prim("cylinder", "c1", wh, R, loc=(0, 0, .035), radius=1.32, depth=.02, vertices=120)
    K.prim("torus", "c2", br, R, loc=(0, 0, .06), major_radius=1.40, minor_radius=.08, major_segments=140)
    dk = K.pbr("ck", (.03, .05, .12), .5)
    for i in range(72):
        a = 2 * PI * i / 72
        L = .16 if i % 18 == 0 else .10 if i % 6 == 0 else .05
        K.prim("cube", "tk", dk, R, loc=((1.24 - L / 2) * math.cos(a), (1.24 - L / 2) * math.sin(a), .048), rot=(0, 0, a), scale=(L / 2, .010 if i % 6 else .018, .003), size=2)
    for i in range(8):
        a = 2 * PI * i / 8
        r = .95 if i % 2 == 0 else .55
        for s in (-1, 1):
            K.mesh("rs", [(0, 0, .050), (r * math.cos(a), r * math.sin(a), .050), (.20 * math.cos(a + s * PI / 8), .20 * math.sin(a + s * PI / 8), .050)], [(0, 1, 2) if s > 0 else (0, 2, 1)], K.pbr("r%d" % s, (.02, .30, .55) if s > 0 else (.80, .60, .30), .5), R, smooth=False)
    N = K.empty("ndl", (0, 0, .16), R)
    for s, c in ((1, (.90, .04, .03)), (-1, (.05, .08, .16))):
        K.mesh("nd", [(0, -.10, 0), (0, .10, 0), (s * 1.12, 0, 0), (0, 0, .07)], [(0, 2, 3), (2, 1, 3), (1, 0, 3), (0, 1, 2)], K.pbr("n%d" % s, c, .25, coat=.8), N, smooth=False)
    K.prim("uv_sphere", "np", br, N, loc=(0, 0, .06), scale=(.10, .10, .07), segments=40, ring_count=24)
    K.light("AREA", (-2.5, -3, 4), 420, (1, .93, .82), 1.6, (0, 0, 0))
    K.light("AREA", (3, 1, 2), 260, (.40, .25, 1), 1.6, (0, 0, 0))
    d = T.w(2, 4) - T.w(2) + .2

    def anim(t, lt, u):
        k = seg(lt, d, d + .25)
        N.rotation_euler = (0, .03 * k * math.sin(lt * 70), .6 + .02 * math.sin(lt * 2) + k * (.35 * math.sin(lt * 23) * math.exp(-1.0 * max(0, lt - d)) + .10 * math.sin(lt * 61)))
        N.location.z = .16 + .012 * k * math.sin(lt * 80)
        R.rotation_euler = (.0, 0, lerp(-.3, .3, u))
        cam((lerp(-1.9, 1.2, ease(u)), lerp(-3.6, -2.5, u), lerp(3.2, 1.35, ease(u))), (0, lerp(0, .1, u), .05), 29, roll=lerp(-.18, .12, u))
        return {}
    return anim


def s_ghost(S, T):
    """A handkerchief of snow with two holes rises behind him. It is only the wind. There is no wind here."""
    g, h, F = field(62., sat=(-16, 50, 12))
    b = S3.burghi()
    b.location, b.rotation_euler = (-.35, -.2, h(-.35, -.2)), (0, 0, .2)
    n, m = 90, 50
    gm = K.pbr("gh", (.90, .95, 1), .6, sss=.4, emit=(.35, .55, 1), es=.25)
    G = K.mesh("ghost", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], gm, None)
    dk = K.pbr("gk", (.01, .01, .03), .5)
    EY = [K.prim("uv_sphere", "ge", dk, None, scale=(.09, .05, .14), segments=36, ring_count=24) for _ in range(2)]
    MO = K.prim("uv_sphere", "gm", dk, None, scale=(.09, .05, .12), segments=36, ring_count=24)
    S3.lights(1., (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .0, .5))
        cx, cy, cz = .70, .75, h(.7, .75) + lerp(-1.6, .35, k) + .06 * math.sin(t * 4)
        v = []
        for j in range(m):
            q = j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                r = .48 * math.sin(min(1, q * 2.2) * PI / 2) + .20 * max(0, q - .4) + .07 * max(0, q - .3) * math.sin(a * 7 + t * 5) * 1.6
                z = 1.75 - (.50 * (1 - math.cos(min(1, q * 2.2) * PI / 2))) - 1.25 * max(0, q - .30) / .7 + .07 * q * q * math.sin(a * 7 + t * 5 + 1)
                v.append((cx + r * math.cos(a), cy + r * math.sin(a), cz + z))
        G.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        G.data.update()
        for s, o in zip((-1, 1), EY):
            o.location = (cx + s * .17, cy - .43, cz + 1.36)
        MO.location = (cx, cy - .50, cz + 1.10)
        MO.scale.z = .10 + .05 * math.sin(t * 11)
        C.act(t, T.amp(t, "B"), look=(.9, .4), wide=1., brow=-1., shake=1.6, yaw=.3, arms=(2.6, 2.6), blink=9)
        cam((lerp(1.0, -1.2, ease(u)), lerp(-3.5, -3.0, u), lerp(.8, 1.3, u)), (.12, 0, 1.18), 28, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_lines(S, T):
    """Saturn's field: long violet strings, straight as a harp, and one small moon that pushes them aside."""
    space()
    V.glow("w3", (.02, .35, .60), .25, (0, 14, 0), (10, 2, 7))
    M = K.empty("mn")
    M14.moon(M, .75)
    P = plume(M, 7000, 3.4, .9, .75, es=1.3)
    LN = []
    r = random.Random(2)
    for j in range(3):
        for i in range(17):
            c = [(.55, .12, 1), (.85, .15, .9), (.25, .35, 1)][(i + j) % 3]
            LN.append((K.mesh("fl", [(0, 0, 0)] * 180, [(3 * k + a, 3 * k + (a + 1) % 3, 3 * (k + 1) + (a + 1) % 3, 3 * (k + 1) + a) for k in range(59) for a in range(3)], K.pbr("fl%d" % ((i + j) % 3), c, .4, emit=c, es=2.4), None), -5.2 + .65 * i, -.9 + 1.0 * j))
    K.light("SUN", (0, 0, 0), 3.0, (1, .95, .86), .02, (.6, .7, -.35))
    M14.matte()

    def anim(t, lt, u):
        P(t, 1., .020)
        q = ease(seg(lt, 0, .9))
        for o, x0, y0 in LN:
            z = np.linspace(-5.5, 5.5, 60)
            # the plume, south of the moon, holds the lines back: they bulge and drape round it
            d2 = x0 * x0 + y0 * y0
            push = q * 1.5 * np.exp(-((z + .9) / 1.5) ** 2) * math.exp(-d2 / 3.5)
            s = math.copysign(1, x0 if abs(x0) > .01 else 1)
            x = x0 + s * push + .05 * np.sin(z * 2 - t * 9 + x0) * (.3 + push)
            y = y0 + np.zeros(60) - .5 * push
            v = np.stack([np.stack([x + .013 * math.cos(a), y + .013 * math.sin(a), z], 1) for a in (0, 2.1, 4.2)], 1)
            o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
            o.data.update()
        cam((lerp(-3.4, 2.6, ease(u)), lerp(-7.6, -6.6, u), lerp(1.4, -.4, u)), (0, 0, -.45), 25, roll=lerp(.16, -.14, u))
        return {}
    return anim


def s_dish(S, T):
    """On Earth, at dusk, a white ear as high as a house turns and whispers a beam into the sky."""
    K.world((.05, .03, .13), 1)
    M14.stars(half=True)
    V.glow("du", (1, .28, .10), .75, (0, 40, -1), (40, 2, 7))
    V.glow("d2", (.75, .10, .45), .40, (0, 42, 6), (44, 2, 10))
    gr = K.pbr("gr", (.030, .028, .050), .9, bump=.4, bscale=2)
    K.terrain("hills", gr, (80, 60), 160, lambda x, y: 1.6 * K.fbm(x * .08, y * .08, 3, 5) + (.10 * max(0, y - 6)) * (.6 + .8 * K.fbm(x * .1, 1, 6, 4)) - .6).location = (0, 14, 0)
    wh, st = K.pbr("dw", (.93, .93, .95), .4, coat=.4), K.pbr("ds", (.45, .47, .52), .4, .6)
    B = K.empty("base", (0, 0, 0))
    for a in range(4):
        q = PI / 4 + a * PI / 2
        K.tube("b0", [(1.5 * math.cos(q), 1.5 * math.sin(q), -.4), (.5 * math.cos(q), .5 * math.sin(q), 2.3)], .07, st, B)
    K.prim("cylinder", "b1", wh, B, loc=(0, 0, 2.4), radius=.62, depth=.5, vertices=48, bevel=.04)
    K.prim("cube", "b2", wh, B, loc=(0, 0, .5), scale=(.8, .8, .8), bevel=.05, size=2)
    K.prim("cube", "b3", K.pbr("wn", (1, .7, .3), .3, emit=(1, .55, .15), es=6), B, loc=(-.2, -.81, .6), scale=(.18, .02, .14), size=2)
    D = K.empty("dish", (0, 0, 3.1))
    n, k = 96, 16
    v = [(2.4 * j / k * math.cos(2 * PI * i / n), 2.4 * j / k * math.sin(2 * PI * i / n), .75 * (j / k) ** 2) for j in range(k + 1) for i in range(n)]
    K.mesh("ds", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n)], wh, D).modifiers.new("s", "SOLIDIFY").thickness = .05
    for a in (0, 2.1, 4.2):
        K.tube("d1", [(1.5 * math.cos(a), 1.5 * math.sin(a), .3), (.08 * math.cos(a), .08 * math.sin(a), 2.0)], .030, st, D)
    K.prim("cylinder", "d2", wh, D, loc=(0, 0, 2.0), radius=.20, depth=.25, vertices=40)
    rm = K.pbr("rg", (1, .75, .25), .4, emit=(1, .60, .12), es=4)
    RG = [K.prim("torus", "rg", rm, D, major_radius=1., minor_radius=.018, major_segments=110) for _ in range(6)]
    K.light("AREA", (-6, -7, 5), 900, (.55, .60, 1), 4, (0, 0, 2.6))
    K.light("AREA", (4, 7, 2.5), 1200, (1, .40, .15), 4, (0, 0, 3))

    def anim(t, lt, u):
        D.rotation_euler = (lerp(.95, .60, ease(seg(u, 0, .6))), 0, lerp(-.9, -.35, ease(seg(u, 0, .7))))
        for i, o in enumerate(RG):
            q = (i / 6 + t * .55) % 1
            o.location = (0, 0, 1.8 + 9 * q)
            o.scale = (.35 + 1.0 * q,) * 2 + (1,)
            o.hide_render = q > .97
        cam((lerp(-5.2, 1.6, ease(u)), lerp(-9.5, -8.6, u), lerp(.6, 1.2, u)), (lerp(0, .5, u), 0, lerp(2.7, 3.7, u)), 24, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_cinema(S, T):
    """A red velvet seat, a bucket of popcorn, a robot who watches between his claws."""
    K.world((.020, .004, .010), 1)
    rv, go = K.pbr("rv", (.48, .012, .025), .75, sss=.1, bump=.15, bscale=30), K.pbr("go", (.95, .58, .16), .25, 1.)
    for j in range(3):
        for i in range(-3, 4):
            if j == 0 and i == 0:
                x = 0
            E = K.empty("seat", (i * 1.02 + (.5 if j % 2 else 0), .55 + 1.15 * j, .28 * j))
            K.prim("cube", "s0", rv, E, loc=(0, .16, .85), rot=(-.12, 0, 0), scale=(.43, .10, .55), bevel=.10, size=2)
            K.prim("cube", "s1", rv, E, loc=(0, -.25, .38), scale=(.40, .36, .10), bevel=.08, size=2)
            K.prim("cube", "s2", K.pbr("bk", (.03, .01, .012), .5), E, loc=(.50, -.15, .60), scale=(.055, .36, .05), bevel=.03, size=2)
    K.prim("cube", "fl", K.pbr("cf", (.05, .012, .018), .6), None, loc=(0, 2, -.06), scale=(9, 6, .05), size=2)
    b = S3.burghi()
    b.location, b.rotation_euler = (0, -.05, .22), (0, 0, .02)
    PC = K.empty("pop", (0, -.52, .82))
    K.prim("cone", "p0", K.pbr("pc0", (.95, .94, .90), .5), PC, radius1=.15, radius2=.21, depth=.32, vertices=64)
    for i in range(8):
        a = 2 * PI * i / 8
        K.tube("p1", [(.153 * math.cos(a), .153 * math.sin(a), -.155), (.212 * math.cos(a), .212 * math.sin(a), .155)], .020, K.pbr("pc1", (.85, .04, .03), .5), PC)
    r = random.Random(3)
    co = K.pbr("pco", (1, .88, .52), .8, sss=.2)
    KR = []
    for i in range(46):
        o = K.prim("ico_sphere", "pk", co, None, scale=(.040,) * 3, subdivisions=2)
        for v in o.data.vertices:
            v.co *= 1 + .35 * K.fbm(v.co.x * 2, v.co.y * 2, i, 2)
        KR.append((o, r.uniform(0, 2 * PI), r.uniform(0, .17), r.uniform(0, .06), r.uniform(.5, 1.4)))
    L = K.light("AREA", (0, -4.2, 2.4), 300, (.55, .75, 1), 2.2, (0, 0, .9))
    V.glow("bm", (.45, .65, 1), .10, (0, 4.4, 3.4), (3.4, 1, 1.2))
    K.light("AREA", (2.6, 1.4, 3), 110, (1, .2, .1), 1.6, (0, 0, 1))
    j = .75

    def anim(t, lt, u):
        L.data.energy = 300 * (1 + .45 * math.sin(t * 13) * math.sin(t * 5.3))
        k = seg(lt, j, j + .10)
        jp = .22 * math.sin(PI * seg(lt, j, j + .35))
        b.location.z = .22 + jp
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=1., brow=-1., shake=1.2, nod=-.05, arms=(1.75 + .2 * k, 1.75 + .2 * k), blink=9)
        PC.location.z = .82 + jp * 1.2
        PC.rotation_euler = (0, .10 * math.sin(t * 9), 0)
        for o, a, d, z, v in KR:
            q = max(0, lt - j)
            o.location = (d * math.cos(a) * (1 + 5 * q * v), -.52 + d * math.sin(a) * (1 + 3 * q * v), 1.00 + z + jp + (2.9 * v * q - 2.9 * q * q if q > 0 else 0))
            o.rotation_euler = (q * 9 * v, q * 7, 0)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.5, -2.7, u), lerp(1.0, 1.45, u)), (0, 0, 1.12), 28, roll=lerp(.09, -.12, u))
        return {}
    return anim


def s_near(S, T):
    """Nearer. The moon fills the sky, and out of its foot come the fountains."""
    space()
    M = K.empty("mn", (1.2, 6, -.4))
    M14.moon(M, 3.2)
    P = plume(M, 12000, 6.5, 2.6, 3.2, es=1.3)
    X = S3.cassini(.42)
    K.light("SUN", (0, 0, 0), 3.0, (1, .95, .86), .02, (.75, .45, -.35))
    K.light("AREA", (-3, -4, 3), 160, (1, .94, .84), 1.5, (-1, 0, 0))
    M14.matte()

    def anim(t, lt, u):
        P(t, 1., .045)
        X["root"].location = (lerp(-2.8, .7, ease(u)), lerp(-1.6, 1.0, u), lerp(1.4, -1.6, ease(u)))
        X["root"].rotation_euler = (.6, .8 + .4 * u, lerp(-.6, .4, u))
        cam((lerp(-2.4, -.3, u), lerp(-7.2, -6.2, u), lerp(1.2, -.2, u)), (lerp(-.6, .7, u), 1, lerp(.2, -1.1, u)), 25, roll=lerp(-.18, .10, u))
        return {}
    return anim


def s_into(S, T):
    """Straight through the white wall at the speed of a bullet; droplets streak past the lens."""
    space()
    X = S3.cassini(.55)
    n = 9000
    r = np.random.default_rng(3)
    p0 = np.stack([r.uniform(-7, 7, n), r.uniform(-6, 26, n), r.uniform(-5, 5, n)], 1)
    sz = r.uniform(.012, .034, n)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], np.float32)
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    o = K.mesh("sp", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in e) for k in range(n) for e in f], K.pbr("spm", (.6, .9, 1), .2, emit=(.5, .85, 1), es=1.7), None, smooth=False)
    G = V.glow("fg", (.35, .80, 1), .30, (0, 9, 0), (9, 1, 6))
    K.light("AREA", (-3, -4, 4), 420, (1, .94, .84), 2, (0, 0, 0))
    K.light("AREA", (0, 5, 0), 500, (.35, .85, 1), 4, (0, 0, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .4))
        p = p0.copy()
        p[:, 1] = -6 + (p0[:, 1] + 6 - t * 16) % 32
        p[:, 2] = -5 + (p0[:, 2] + 5 + t * 5) % 10
        s = c[None] * (sz * np.clip((p[:, 1] + 2.4) / 2, 0, 1))[:, None, None] * k
        s = s * np.array([1, 7., 2.4])[None, None]
        o.data.vertices.foreach_set("co", (p[:, None] + s).astype(np.float32).ravel())
        o.data.update()
        w = .04 * k
        X["root"].location = (w * math.sin(t * 43), lerp(-.6, .4, u), w * math.sin(t * 37))
        X["root"].rotation_euler = (1.15 + .06 * math.sin(t * 9), .12 * math.sin(t * 7), lerp(-.35, .3, u))
        cam((lerp(-2.2, 1.4, ease(u)), lerp(-4.6, -3.6, u), lerp(1.0, -.4, u)), (0, .3, .1), 24, roll=lerp(.25, -.22, u))
        return {}
    return anim


def s_umbrella(S, T):
    """His own umbrella shows him what it thinks: it turns inside out."""
    g, h, F = field(63., sat=(16, 50, 12))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    U = K.empty("umb")
    n, m = 80, 16
    ca = K.pbr("um", (1, .62, .04), .5, coat=.4)
    o = K.mesh("um", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], ca, U)
    o.modifiers.new("s", "SOLIDIFY").thickness = .008
    K.prim("cylinder", "us", K.pbr("us", (.35, .10, .03), .4, coat=.6), U, loc=(0, 0, -.55), radius=.016, depth=1.15, vertices=24)
    K.tube("uh", [(0, 0, -1.10), (0, 0, -1.20), (.05, 0, -1.26), (.10, 0, -1.20)], .022, K.pbr("us", (.35, .10, .03), .4, coat=.6), U)
    S3.lights(1., (0, 0, 1.3))
    J = S3.Jets(900, [(-.2, .9, -1.4)], h=6, size=.022, r0=.6, r1=1.7, glow_=0)
    d = max(.6, T.w(8, 3) - T.w(8) + .2)

    def anim(t, lt, u):
        F.move(t)
        J.move(t, 1., 1.3)
        k = ease(seg(lt, d, d + .18))
        k += .15 * math.sin((lt - d) * 26) * math.exp(-5 * (lt - d)) * (lt > d)
        v = []
        for j in range(m):
            q = j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                r = .74 * q * (1 - .06 * (1 - abs(math.cos(4 * a))) * q)
                z = lerp(-.42 * q * q, .40 * q ** 1.4, k) + .03 * abs(math.sin(4 * a)) * q
                v.append((r * math.cos(a), r * math.sin(a), z))
        o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        o.data.update()
        U.location = (.42, -.36, h(0, 0) + 1.78 + .10 * k)
        U.rotation_euler = (.10, .18 + .05 * math.sin(t * 15) * k, 0)
        C.act(t, T.amp(t, "B"), look=(.3, lerp(.1, .9, k)), wide=lerp(.4, 1., k), brow=lerp(.6, -.8, k), nod=-.05, arms=(.8, 1.5), blink=lt - .4)
        cam((lerp(1.4, -.9, ease(u)), lerp(-3.8, -3.3, u), lerp(.8, 1.2, u)), (.12, 0, 1.38), 27, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_taste(S, T):
    """Three fat drops land on a silver spoon that the ship puts out from under its foil."""
    space()
    X = S3.cassini(1.15)
    X["root"].location, X["root"].rotation_euler = (1.45, 1.1, .1), (.4, .1, -.4)
    sv = K.pbr("sv", (.85, .87, .9), .08, 1.)
    SP = K.empty("spoon")
    b = K.prim("uv_sphere", "s0", sv, SP, scale=(.42, .30, .16), segments=72, ring_count=48)
    K.keep(b, lambda c: c.z < .02)
    b.modifiers.new("s", "SOLIDIFY").thickness = .10
    K.tube("s1", [(.38, 0, .0), (.75, .06, .10), (1.2, .30, .16), (1.7, .7, .10)], .035, sv, SP, (.7, 1, 1, 1.3))
    wt = K.pbr("wt", (.30, .78, 1), .03, coat=1., emit=(.03, .28, .48), es=.7)
    L = K.prim("uv_sphere", "lq", wt, SP, loc=(0, 0, -.01), scale=(.36, .25, .05), segments=60, ring_count=30)
    D = [K.prim("uv_sphere", "dr", wt, None, segments=40, ring_count=26) for _ in range(9)]
    r = random.Random(4)
    Q = [(r.uniform(-.16, .16), r.uniform(-.08, .08)) for _ in D]
    K.light("AREA", (-3, -3.5, 4), 420, (1, .94, .84), 1.8, (0, 0, 0))
    K.light("AREA", (.5, -2.5, -2), 140, (.35, .85, 1), 1.5, (0, 0, 0))

    def anim(t, lt, u):
        SP.location = (-.35, -.6, lerp(-.02, .0, u) + .02 * math.sin(t * 3))
        SP.rotation_euler = (0, .03 * math.sin(t * 2), 0)
        f = seg(u, .1, .9)
        L.scale = (.10 + .26 * f, .08 + .17 * f, .02 + .05 * f)
        for i, o in enumerate(D):
            q = (lt * 1.7 - i / 3) / 1.
            q = q % 3
            z = 1.9 - 2.0 * q * q
            o.location = (-.35 + Q[i][0], -.6 + Q[i][1], max(-.05, z))
            s = .09 if z > .0 else .001
            o.scale = (s, s, s * 1.3)
        cam((lerp(-1.6, .3, ease(u)), lerp(-3.0, -2.3, u), lerp(1.3, .7, u)), (.10, 0, .16), 28, roll=lerp(-.16, .12, u))
        return {}
    return anim


def s_lean(S, T):
    """The gourmet has tied a napkin round his neck spring."""
    g, h, F = field(64., sat=(-15, 50, 13))
    b = S3.burghi()
    b.location, b.rotation_euler = (0, 0, h(0, 0)), (0, 0, .1)
    n = 30
    na = K.terrain("nap", K.pbr("np", (.95, .95, .93), .85, sss=.1), (.40, .36), n, lambda x, y: .02 * math.sin(x * 22), None)
    fk = K.empty("fork")
    sv = K.pbr("sv", (.85, .87, .9), .12, 1.)
    K.prim("cylinder", "f0", sv, fk, loc=(0, 0, -.12), radius=.012, depth=.30, vertices=20)
    for i in range(4):
        K.tube("f1", [(0, 0, .03), ((i - 1.5) * .026, 0, .07), ((i - 1.5) * .026, 0, .18)], .007, sv, fk)
    S3.lights(1., (0, 0, 1.))

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B"), look=(.2, .3), wide=.4, brow=1., tilt=.14 * math.sin(lt * 3), nod=lerp(0, .10, u), arms=(1.3, 1.75), blink=lt - .7)
        na.location, na.rotation_euler = (0, -.355, h(0, 0) + .72), (1.32, 0, .03 * math.sin(t * 3))
        fk.location, fk.rotation_euler = (.60, -.38, h(0, 0) + 1.15), (0, .12 * math.sin(lt * 6), 0)
        cam((lerp(-.9, .5, ease(u)), lerp(-2.6, -2.0, u), lerp(1.0, 1.25, u)), (.05, 0, 1.08), 30, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_salt(S, T):
    """An avalanche from a glass salt cellar as big as a lighthouse. Burghi's tongue would be out, if."""
    K.world((.010, .05, .10), 1)
    V.glow("w1", (.02, .55, .65), .60, (0, 12, 2), (12, 2, 8))
    gl = K.pbr("sg", (.80, .93, .97), .05, coat=1., alpha=.25)
    X = K.empty("cel", (0, .4, 3.0))
    K.prim("cylinder", "g0", gl, X, loc=(0, 0, -.5), radius=.85, depth=2.4, vertices=8, bevel=.06)
    st = K.pbr("sv", (.85, .87, .9), .14, 1.)
    cp = K.prim("uv_sphere", "g1", st, X, loc=(0, 0, .70), scale=(.90, .90, .55), segments=80, ring_count=50)
    K.keep(cp, lambda c: c.z > -.02)
    for i in range(7):
        a = 2 * PI * i / 6
        q = (0, 0) if i == 6 else (.38 * math.cos(a), .38 * math.sin(a))
        K.prim("cylinder", "g2", K.pbr("hk", (.01, .01, .02), .5), X, loc=(q[0], q[1], .70 + .55 * math.sqrt(1 - (q[0] ** 2 + q[1] ** 2) / .81)), radius=.07, depth=.03, vertices=24)
    sa = K.pbr("sa", (.97, .98, 1), .25, coat=.5, sss=.3)
    K.prim("cylinder", "g3", sa, X, loc=(0, 0, -.35), radius=.78, depth=1.9, vertices=8)
    n = 2600
    r = np.random.default_rng(1)
    c = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], np.float32)
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    a = r.uniform(0, 2 * PI, (n, 2))
    R = np.stack([np.stack([np.cos(a[:, 0]), -np.sin(a[:, 0]), 0 * a[:, 0]], 1), np.stack([np.sin(a[:, 0]) * np.cos(a[:, 1]), np.cos(a[:, 0]) * np.cos(a[:, 1]), -np.sin(a[:, 1])], 1), np.stack([np.sin(a[:, 0]) * np.sin(a[:, 1]), np.cos(a[:, 0]) * np.sin(a[:, 1]), np.cos(a[:, 1])], 1)], 1)
    sz = r.uniform(.018, .040, n)
    cc = np.einsum("nij,kj->nki", R, c) * sz[:, None, None]
    o = K.mesh("cr", [(0, 0, 0)] * (8 * n), [tuple(8 * k + j for j in e) for k in range(n) for e in f], sa, None, smooth=False)
    ph, th, ra = r.random(n), r.uniform(0, 2 * PI, n), np.sqrt(r.random(n))
    pile = K.terrain("pile", sa, (40, 40), 260, lambda x, y: 1.15 * math.exp(-math.hypot(x, y) / 1.1) + .03 * K.fbm(x * 6, y * 6, 2))
    K.light("AREA", (-3.5, -4, 5), 620, (1, .95, .88), 2, (0, 0, 1.4))
    K.light("AREA", (3, 1, 2), 260, (.05, .8, .9), 2, (0, 0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(lt, 0, .28))
        sh = .10 * math.sin(lt * 26)
        X.location = (.55, .4, 3.35 + sh)
        X.rotation_euler = (0, -2.45 * k - .12 * math.sin(lt * 26), 0)
        q = (ph + t * 1.1) % 1
        on = (k > .9) * 1.
        x = -.25 + ra * np.cos(th) * (.35 + .5 * q)
        y = .4 + ra * np.sin(th) * (.35 + .5 * q)
        z = 2.75 - 2.4 * q * q - .2 * q
        o.data.vertices.foreach_set("co", (np.stack([x, y, z], 1)[:, None] + cc * on).astype(np.float32).ravel())
        o.data.update()
        pile.location = (-.25, .4, -.1)
        pile.scale = (.6 + .5 * u, .6 + .5 * u, .15 + .85 * ease(u))
        cam((lerp(-2.6, 1.2, ease(u)), lerp(-7.0, -6.0, u), lerp(.7, 1.6, u)), (0, 0, 2.0), 25, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_shell(S, T):
    """A seashell to the ear. He hears it. His eyes go round."""
    g, h, F = field(65., sat=(15, 50, 14))
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    E = K.empty("shell")
    N = 260
    ro, a_ = [], []
    m = 28
    v = []
    for i in range(N):
        q = i / (N - 1)
        th = q * 2 * PI * 4.2
        s = math.exp(.17 * th) / math.exp(.17 * 2 * PI * 4.2)
        cx, cy, cz = .20 * s * math.cos(th), .20 * s * math.sin(th), .42 * (1 - s)
        for j in range(m):
            p = 2 * PI * j / m
            w_ = .165 * s * (1 + .07 * math.cos(8 * th) * (math.sin(p) > 0))
            v.append((cx + w_ * math.cos(p) * math.cos(th), cy + w_ * math.cos(p) * math.sin(th), cz + w_ * 1.15 * math.sin(p)))
    K.mesh("sh", v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(N - 1) for j in range(m)], K.pbr("shm", (1, .55, .36), .22, coat=.9, col2=(1, .88, .72), cscale=9, sss=.3), E)
    wv = K.pbr("wv", (.20, .75, 1), .3, emit=(.05, .50, .9), es=1.6)
    WV = [K.tube("wv", [(x, 0, .05 * math.sin(x * 26)) for x in np.linspace(-.17, .17, 20)], .013, wv) for _ in range(4)]
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B"), look=(.2, .3), wide=lerp(.1, .9, ease(seg(lt, .5, 1.0))), brow=.7, tilt=.20, yaw=-.05, arms=(.2, 1.95), blink=lt - .4)
        E.location = (.60, -.10, h(0, 0) + 1.34)
        E.rotation_euler = (PI / 2 + .1, .5 + .04 * math.sin(t * 6), .15)
        for i, o in enumerate(WV):
            q = (i / 4 + t * .5) % 1
            o.location = (.80 + .75 * q, -.2, h(0, 0) + 1.40 + .5 * q + .04 * math.sin(t * 5 + i))
            s = math.sin(PI * q) + 1e-3
            o.scale = (s, s, s)
            o.rotation_euler = (0, -.4, 0)
        cam((lerp(1.5, -.4, ease(u)), lerp(-2.9, -2.3, u), lerp(1.4, 1.2, u)), (.20, 0, 1.15), 29, roll=lerp(.10, -.09, u))
        return {}
    return anim


def s_down(S, T):
    """Two small figures on top. The camera sinks through a wall of ice, and sinks, until there is only blue."""
    S3.sky((15, 60, 15), 13)
    ic = K.pbr("ic", (.05, .26, .62), .14, coat=.8, sss=.25, bump=.55, bscale=1.6, col2=(.30, .72, .95), cscale=.7)
    n = 160
    top = lambda x, y: .18 * K.fbm(x * .5, y * .5, 66, 5)
    K.terrain("tp", K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15), (40, 26), n, lambda x, y: top(x, y + 12.5)).location = (0, 12.5, 0)
    v = []
    nz = 170
    for j in range(nz):
        z = -13. * j / (nz - 1)
        for i in range(n):
            x = -15 + 30 * i / (n - 1)
            v.append((x, -.5 + .35 * K.fbm(x * .5, z * .22, 3, 6) + .12 * K.ridge(x * .9, z * .12, 5) + (.0 if j else 0), z + (top(x, -.5) if j == 0 else 0)))
    K.mesh("cl", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(nz - 1) for i in range(n - 1)], ic)
    st = K.pbr("sst", (.75, .95, 1), .3, emit=(.25, .75, 1), es=.9)
    for k in range(11):
        z = -.9 - 1.05 * k
        K.tube("sr", [(x, -.5 + .35 * K.fbm(x * .5, z * .22, 3, 6) + .12 * K.ridge(x * .9, z * .12, 5) - .02, z + .18 * math.sin(x * .7 + k)) for x in np.linspace(-9, 9, 90)], .018 + .022 * (k % 3), st)
    z_, b = S3.ziad((.45, .25, top(.45, .25)), .15), S3.burghi()
    b.location = (-.45, .25, top(-.45, .25))
    V.glow("deep", (.01, .16, .70), .7, (0, 2.0, -21), (18, 1, 8.2))
    K.prim("cube", "dk", K.pbr("dkm", (.002, .010, .05), .9), None, loc=(0, 6, -26), scale=(40, .1, 13), size=2)
    r = random.Random(4)
    BB = [(K.prim("uv_sphere", "bb", K.pbr("bbm", (.55, .90, 1), .05, coat=1., emit=(.10, .55, .9), es=.8), None, segments=20, ring_count=14), r.uniform(-6, 6), r.uniform(-3, 1), r.random(), r.uniform(.03, .11)) for _ in range(46)]
    S3.lights(.8, (0, 0, .8), (-5, -3, 4))
    K.light("AREA", (-9, -5, -6), 420, (.65, .85, 1), 5, (0, 0, -6))
    K.light("AREA", (0, -2, -17), 700, (.05, .35, 1), 6, (0, 0, -12))
    d = max(.9, T.w(13, 2) - T.w(13) + .2)

    def anim(t, lt, u):
        hands(z_, HANG)
        K.face(z_, brows=.2, jaw=T.amp(t, "Z"), yaw=-.1, pitch=.38 * ease(seg(lt, .5, 1.)), blink=lt - .6)
        S3.wear(z_)
        C.act(t, 0, look=(0, lerp(.1, -1, seg(lt, .6, 1.))), wide=seg(lt, .6, 1.), nod=.25 * seg(lt, .6, 1.), arms=(.5, .5), blink=9)
        for o, x, y, ph, s in BB:
            q = (ph + t * .10) % 1
            o.location = (x + .2 * math.sin(t + ph * 20), y - 1.5, -22 + 8.5 * q)
            o.scale = (s, s, s)
        k = ease(seg(lt, d - .4, S_end))
        cam((lerp(-.8, .5, u), lerp(-4.2, -6.6, k), lerp(1.2, -17.0, k)), (0, 0, lerp(1.05, -17.6, k)), 26, roll=lerp(-.06, .08, u))
        return {}
    S_end = T.we(13) - T.w(13) + .9
    return anim
