"""FILM 2, scene 4: the hot seam round the planet.

Lines: 0 B has it sisters | 1 Z yes, hundreds, along the cracks of the sea floor | 2 B the earth has a seam like a football | 3 Z and at the seam fire comes out | 4 B shall we walk to all of them | 5 Z we jump, fasten your belt | 6 B I have no belt, they stole it
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import kit as K
    import numpy as np
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_jump",)
SOURCES = [(1, 1, "NOAA PMEL")]
# the real mid-ocean ridge, roughly: Atlantic, round Africa into the Indian Ocean, south of Australia, across the south Pacific and up its eastern side (lon, lat)
RIDGE = [[(-5, 82), (-8, 72), (-18, 66), (-30, 58), (-35, 52), (-29, 43), (-37, 34), (-45, 26), (-46, 15), (-38, 8), (-26, 0), (-13, -8), (-14, -20), (-14, -32), (-14, -45), (-2, -54), (14, -53), (28, -50),
          (40, -44), (54, -34), (66, -27), (70, -25), (78, -36), (88, -41), (102, -47), (118, -50), (135, -50), (150, -58), (165, -62), (180, -64), (195, -63), (210, -58), (222, -55), (238, -46), (247, -36), (248, -24), (247, -12), (256, 0), (256, 9), (252, 18), (251, 23)],
         [(70, -25), (68, -12), (67, -2), (62, 8), (58, 14), (50, 13), (44, 12)], [(256, 1), (264, 1), (274, 1)], [(231, 42), (230, 46), (231, 50)]]
VENTS = [(-45, 26), (-37, 34), (70, -25), (256, 9), (249, -23), (230, 46), (-30, 58), (-13, -8), (274, 1), (88, -41), (40, -44), (67, -2), (150, -58), (210, -58), (247, -36), (-8, 72), (-14, -32)]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_unfold)), dict(t0=w(1) - .25, f=live(s_globe)), dict(t0=w(2) - .3, f=live(s_ball)), dict(t0=w(3) - .3, f=live(s_seam)), dict(t0=w(4) - .3, f=live(s_walk)),
            dict(t0=w(5) - .3, f=live(s_belt)), dict(t0=w(6) - .3, f=live(s_nobelt)), dict(t0=T.we(6) + .10, f=live(s_jump))]


def xyz(lon, lat, r=1.):
    a, b = math.radians(lon), math.radians(lat)
    return Vector((r * math.cos(b) * math.cos(a), r * math.cos(b) * math.sin(a), r * math.sin(b)))


def globe(R, r=1.):
    """A small Earth of enamel: deep blue sea, raised land, and the ridge as glowing stitches."""
    sea = K.pbr("gs", (.004, .055, .16), .16, coat=1., bump=.05, bscale=5)
    K.prim("uv_sphere", "gl", sea, R, scale=(r,) * 3, segments=160, ring_count=96)
    land = K.pbr("gd", (.05, .30, .15), .55, bump=.3, bscale=14, col2=(.45, .30, .10), cscale=2.4, coat=.3)
    LAND = dict(
        africa=[(-17, 15), (-6, 35), (10, 37), (32, 31), (43, 12), (51, 11), (40, -3), (40, -16), (33, -28), (20, -35), (13, -20), (9, 2), (-8, 5)],
        europe=[(-9, 37), (-9, 43), (0, 49), (8, 57), (10, 62), (25, 71), (60, 69), (100, 77), (140, 73), (180, 67), (160, 60), (140, 55), (128, 40), (121, 30), (108, 20), (105, 9), (98, 15), (90, 22), (80, 8), (72, 20), (60, 25), (55, 17), (43, 13), (35, 30), (36, 36), (25, 38), (15, 42)],
        namer=[(-165, 65), (-130, 70), (-95, 72), (-80, 73), (-60, 55), (-66, 44), (-76, 35), (-81, 26), (-90, 30), (-97, 25), (-88, 16), (-80, 8), (-95, 16), (-106, 22), (-117, 33), (-124, 42), (-130, 53), (-150, 60)],
        samer=[(-80, 8), (-62, 10), (-50, 0), (-35, -7), (-40, -22), (-56, -36), (-66, -46), (-70, -54), (-74, -45), (-71, -20), (-81, -5)],
        aus=[(114, -22), (130, -12), (142, -11), (153, -27), (147, -38), (132, -32), (116, -34)], green=[(-55, 60), (-22, 70), (-20, 81), (-60, 81)],
        anta=[(k, -72) for k in range(-180, 180, 20)])
    for n, P in LAND.items():
        # fill each outline with a fan of small patches on the sphere
        pts = [xyz(a, b) for a, b in P]
        c = sum(pts, Vector()).normalized() if n != "anta" else Vector((0, 0, -1))
        m = len(pts)
        ring = 14
        v, f = [c * (r * 1.035)], []
        fine = []
        for i in range(m):
            for k in range(5):
                q = pts[i].lerp(pts[(i + 1) % m], k / 5).normalized()
                q = (q + .035 * Vector((K.fbm(q.x * 4, q.y * 4, q.z * 4, 4), K.fbm(q.y * 4, q.z * 4, 9 + q.x * 4, 4), K.fbm(q.z * 4, q.x * 4, 5 + q.y * 4, 4)))).normalized()
                fine.append(q)
        M = len(fine)
        for j in range(1, ring + 1):
            for q in fine:
                h = 1.035 if j < ring else .995
                v.append(c.lerp(q, min(1, j / (ring - 1))).normalized() * (r * h))
        for i in range(M):
            f.append((0, 1 + i, 1 + (i + 1) % M))
        for j in range(ring - 1):
            for i in range(M):
                f.append((1 + j * M + i, 1 + (j + 1) * M + i, 1 + (j + 1) * M + (i + 1) % M, 1 + j * M + (i + 1) % M))
        K.mesh(n, v, f, land, R)
    glow = K.pbr("rdg", (1, .25, .02), .3, emit=(1, .24, .015), es=5.)
    thread = K.pbr("thr", (1, .75, .30), .4, emit=(1, .55, .10), es=2.2)
    for L in RIDGE:
        K.tube("rl", [xyz(a, b, r * 1.006) for a, b in L], .011 * r, glow, R)
        pts = [xyz(a, b) for a, b in L]
        for p, q in zip(pts, pts[1:]):                         # stitches across the seam
            n_ = max(1, int((p - q).length / .055))
            for k in range(n_):
                c = p.lerp(q, (k + .5) / n_).normalized()
                s = (q - p).cross(c).normalized() * .042
                K.tube("st", [(c - s) * (r * 1.004), c * (r * 1.022), (c + s) * (r * 1.004)], .0065 * r, thread, R)
    dots = []
    dm = K.pbr("dot", (1, .8, .4), .3, emit=(1, .55, .12), es=16.)
    for a, b in VENTS:
        dots.append(K.prim("uv_sphere", "dt", dm, R, loc=xyz(a, b, r * 1.02), scale=(.022 * r,) * 3, segments=20, ring_count=14))
    return dots


def pulse(dots, t, lt, t0=0., r=1.):
    for i, o in enumerate(dots):
        q = seg(lt, t0 + .06 * i, t0 + .06 * i + .25)
        s = r * .022 * q * (1 + .8 * math.sin(PI * q)) * (1 + .25 * math.sin(t * 6 + i))
        o.scale = (max(1e-4, s),) * 3


def bench(tgt=(0, 0, 2.05)):
    """Both under the dome with a glowing globe that rises from the dashboard."""
    B, W, z, b, E = M2.two_shot(tgt)
    G = K.empty("globe", (0, -.78, 1.72))
    return B, W, z, b, E, G


def frame(B, E, W, t):
    M1.run_smoke(B, t)
    V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
    V.walk(W, t, .9, .05)


def s_unfold(S, T):
    """A ball of light grows out of the dashboard, and lights both faces."""
    B, W, z, b, E, G = bench()
    dots = globe(G)
    L = K.light("POINT", (0, -.80, 1.75), 0, (1, .62, .25), .25)

    def anim(t, lt, u):
        frame(B, E, W, t)
        q = ease(seg(lt, .15, .9))
        G.scale = (.23 * q + .0001,) * 3
        G.location.z = 1.40 + .26 * q
        G.rotation_euler = (.25, 0, t * .9 + 4 * (1 - q))
        L.data.energy = 10 * q
        pulse(dots, t, lt, .9)
        hands(z, HANG, ((.40, -.44, 1.22, .1, .7), (-.30, -.50, 1.05, .1, .7)), q)
        K.face(z, brows=.6, lids=.4, pitch=.10, yaw=-.10, blink=lt - 1.5)
        C.act(t, T.amp(t, "B"), look=(.6, -.1), wide=.6 * q, brow=.3, yaw=.45, arms=(.3, .8 * q), blink=lt - .8)
        cam((lerp(.9, -.35, ease(u)), lerp(-3.0, -2.5, u), lerp(2.3, 1.95, u)), (-.02, -.35, 1.93), 31, roll=lerp(-.08, .04, u))
        return {}
    return anim


def space():
    K.world((.002, .004, .010), 1)
    r = random.Random(3)
    m = K.pbr("sr", (1, 1, 1), .5, emit=(.8, .9, 1), es=3.)
    b = K.prim("ico_sphere", "sr", m, None, subdivisions=1)
    for i in range(420):
        o = b if i == 0 else K.link(bpy.data.objects.new("sr", b.data))
        a, q = r.uniform(0, 2 * PI), math.asin(r.uniform(-1, 1))
        o.location = Vector((math.cos(q) * math.cos(a), math.cos(q) * math.sin(a), math.sin(q))) * 60
        o.scale = (r.uniform(.03, .11),) * 3


def s_globe(S, T):
    """The whole planet, and the seam lights up from end to end, vent by vent."""
    space()
    G = K.empty("globe")
    dots = globe(G, 1.)
    K.light("AREA", (-3.4, -4, 2.8), 420, (1, .95, .88), 1.6, (0, 0, 0))
    K.light("AREA", (4, 1.5, -1), 260, (1, .32, .06), 1.6, (0, 0, 0))
    K.light("AREA", (-3, 3, 1.5), 260, (.08, .7, .8), 1.6, (0, 0, 0))

    def anim(t, lt, u):
        G.rotation_euler = (.15, 0, math.radians(lerp(-35, -205, ease(u) * .75 + .25 * u)))
        pulse(dots, t, lt, .35)
        cam((lerp(1.1, -.6, u), lerp(-5.4, -3.5, ease(u)), lerp(1.3, -.5, u)), (0, 0, 0), 35, roll=lerp(-.16, .10, u))
        return {}
    return anim


def s_ball(S, T):
    """It bounces like a football on the black floor, and the machine kicks it."""
    ctx = M1.set_out(111, (-2.2, 2.8))
    h = ctx[0]
    W = V.walker()
    W["root"].location, W["root"].rotation_euler = (1.5, 1.6, .05), (0, 0, .35)
    b = C.robot()
    b.parent = W["body"]
    b.location, b.scale = (0, -.05, .05), (.8,) * 3
    G = K.empty("globe")
    globe(G, 1.)
    G.scale = (.55,) * 3
    G.rotation_mode = "XYZ"
    k0 = T.w(2, 3) - T.w(2) + .3

    def anim(t, lt, u):
        M1.run(ctx, t)
        a = max(0, lt - k0)
        bo = abs(math.cos(min(lt, k0) * 4.4)) * .75 * (1 - .4 * seg(lt, 0, k0))
        G.location = (lerp(-.7, .25, min(1, lt / k0)) - 4.2 * a, -.6 - 3.4 * a, .58 + bo * (a == 0) + (2.2 * a - 1.4 * a * a) * (a > 0))
        G.rotation_euler = (t * 2.4 + 6 * a, .3, t * 1.4)
        V.walk(W, t, 0, .1)
        U, F, s, i = W["legs"][3]
        q = math.sin(PI * seg(lt, k0 - .35, k0 + .35))
        U.rotation_euler = (0, .2 * q, -1.1 * q + .5)
        C.act(t, T.amp(t, "B"), look=(-.5, -.5), wide=.6, brow=.6, yaw=-.35, nod=.15, arms=(1.8 * q, 1.8 * q), blink=lt - .6)
        cam((lerp(-2.7, -1.9, u), lerp(-4.4, -5.3, u), lerp(.45, 1.0, u)), (lerp(.0, .35, u), 0, lerp(1.1, 1.35, u)), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_seam(S, T):
    """Down on the seam: the floor pulls apart and fire breathes in the gap."""
    M1.mood(8, 50, (.12, .03, .008))
    hot = K.pbr("lv", (1, .20, .01), .5, emit=(1, .17, .008), es=2.0, bump=.6, bscale=2, col2=(.05, .01, .005), cscale=.9)
    L = K.terrain("lv", hot, (30, 60), 90, lambda x, y: -1.2 + .12 * K.fbm(x * .6, y * .6, 3.))
    m = V.rock("sm", 2.5)
    P = []
    for s in (-1, 1):
        def h(x, y, s=s):
            q = x + 9.                                         # x from the edge outward
            e = .55 * K.fbm(y * .45, s * 3., 1., 5) + .18 * K.fbm(y * 2.2, s * 7., 1., 4)
            d = q - e - .2
            return -3.2 + 3.5 * min(1, max(0, d * 1.6)) + .35 * K.fbm(x * .5, y * .5, s * 5.) * min(1, max(0, d))
        o = K.terrain("pl%d" % s, m, (18, 60), 240, h)
        o.scale = (s, 1, 1)
        P.append((o, s))
    B = [(V.smoke(22, 30 + k), Vector((x, y, -1.)), .5) for k, (x, y) in enumerate(((.2, 6), (-.3, 14), (.4, 23)))]
    E = V.embers(240, ((-2, 2), (-6, 24), (-1, 7)), 21, size=(.012, .045))
    for y in (-2, 6, 14):
        K.light("AREA", (0, y, -.8), 190, (1, .22, .02), 2.4, (0, y, 6))
    K.light("AREA", (-7, -5, 9), 900, (1, .86, .72), 3, (0, 3, 0))
    K.light("AREA", (8, 10, 8), 1200, (.06, .65, .65), 4, (0, 8, 0))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-2, 2), (-6, 24), (-1, 7)), 1.8, .3)
        g = .25 + .85 * ease(seg(lt, .1, 1.6))
        for o, s in P:
            o.location = (s * (9 + g), 6, 0 + .03 * math.sin(t * 23) * (lt < 1.6))
        cam((lerp(-1.6, .5, u) + .03 * math.sin(t * 37) * (lt < 1.6), lerp(-7.2, -3.4, ease(u)), lerp(4.4, 2.0, ease(u))), (0, lerp(2, 5, u), -.2), 25, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_walk(S, T):
    """Burghi counts the steps on his claws and gives up."""
    B, W, z, b, E = M2.two_shot((-.3, 0, 2.0))

    def anim(t, lt, u):
        frame(B, E, W, t)
        hands(z, HANG)
        K.face(z, brows=.3, yaw=-.3, blink=lt - .8)
        k = lt * 7
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 7), -.4), wide=.3, brow=-.6, yaw=.10, nod=.12, tilt=.12 * math.sin(lt * 3.5), arms=(1.9 + .25 * math.sin(k), 1.9 - .25 * math.sin(k)), blink=lt - .4)
        cam((lerp(.6, -.2, u), lerp(-2.15, -1.8, u), lerp(1.55, 1.9, u)), (-.38, -.1, lerp(1.88, 1.95, u)), 33, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_belt(S, T):
    """Ziad pulls a lever as long as his arm; everything on the machine lights up."""
    B, W, z, E = M1.in_dome()
    Lv = K.empty("lv", (-.36, -.62, 1.30))
    K.tube("ls", [(0, 0, 0), (0, 0, .42)], .022, K.pbr("lvs", (.6, .63, .67), .2, 1.), Lv)
    K.prim("uv_sphere", "lk", K.pbr("lvk", (.9, .04, .02), .2, coat=1.), Lv, loc=(0, 0, .46), scale=(.065,) * 3, segments=32, ring_count=20)
    g = K.light("POINT", (0, -.7, 1.5), 0, (.3, .9, 1), .3)
    p = T.w(5, 1) - T.w(5) + .25

    def anim(t, lt, u):
        frame(B, E, W, t)
        k = ease(seg(lt, p, p + .25))
        Lv.rotation_euler = (lerp(-.5, .65, k), 0, 0)
        a = lerp(-.5, .65, k)
        hands(z, HANG, ((.30, -.34, 1.12, .3, .6), (-.36, -.60 - .46 * math.sin(a), .80 + .46 * math.cos(a), -.1, 1.2)), 1)
        g.data.energy = 14 * k * (1 + .3 * math.sin(t * 27))
        K.face(z, brows=.8 * k, lids=.3, jaw=max(T.amp(t, "Z"), .1), yaw=.05, pitch=.05, lean=.10 * k, blink=lt - .4)
        cam((lerp(.8, -.55, ease(u)), lerp(-2.5, -2.2, u), lerp(1.7, 2.15, u)), (-.05, -.3, 1.93), 31, roll=lerp(-.10, .08, u) + .02 * k * math.sin(t * 31))
        return {}
    return anim


def s_nobelt(S, T):
    """He shows the bare loops where his belt was."""
    ctx = M1.set_out(117, (1.7, 1.6))
    b = C.robot()
    for o in list(bpy.data.objects):
        if o.name.startswith("belt"):
            bpy.data.objects.remove(o)
    b.location, b.rotation_euler = (0, -.6, ctx[0](0, -.6)), (0, 0, .1)
    dk = K.pbr("lp", (.95, .58, .17), .2, 1.)
    for k in range(7):
        a = -PI / 2 + (k - 3) * .45
        K.prim("torus", "loop", dk, bpy.data.objects["b_body"], loc=(.265 * math.cos(a), .232 * math.sin(a), .20), rot=(PI / 2, 0, a + PI / 2), major_radius=.026, minor_radius=.007, major_segments=28)
    p = T.w(6, 3) - T.w(6) + .2

    def anim(t, lt, u):
        M1.run(ctx, t)
        k = ease(seg(lt, p, p + .2))
        C.act(t, T.amp(t, "B"), look=(0, lerp(-1, .1, k)), wide=.2 + .7 * k, brow=-.8, yaw=.08, nod=lerp(.35, -.08, k), arms=(lerp(.45, 2.3, k), lerp(.45, 2.3, k)), blink=lt - .5)
        cam((lerp(-.6, .4, u), lerp(-2.3, -2.0, u), lerp(.55, .85, ease(u))), (0, -.6, lerp(.66, 1.05, ease(u))), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_jump(S, T):
    """The machine crouches, springs, and the seam of fire streaks by underneath."""
    M1.mood(14, 90)
    V.ground(9., (150, 150), 260, amp=1.4, flat=4., hot=3.)
    B = M2.city(15, 14, 8, 70, 18, smk=8)
    W, z, b = M2.ride()
    K.light("AREA", (0, 0, 12), 1500, (1, .90, .78), 4, (0, 6, 1), W["root"])
    K.light("AREA", (9, 20, 1), 2200, (1, .28, .04), 5, (0, 8, 3))
    K.light("AREA", (-9, 14, 9), 2200, (.06, .65, .65), 5, (0, 10, 4))
    E = V.embers(220, ((-9, 9), (-4, 34), (0, 12)), 23, size=(.012, .04))
    D = T.dur - T.we(6) - .10

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-9, 9), (-4, 34), (0, 12)), .6)
        c = ease(seg(lt, 0, .35 * D)) * (1 - seg(lt, .35 * D, .42 * D))
        f = max(0, lt / D - .38) / .62
        V.walk(W, t, 0, .9 * c - .5 * (f > 0))
        W["root"].location = (0, 2 + 34 * f * f, .05 - .30 * c + 9 * f)
        W["root"].rotation_euler = (-.35 * f, 0, PI)
        C.act(t, 0, look=(0, .4), wide=1, brow=-1, arms=(2.8, 2.8))
        hands(z, GUARD)
        cam((lerp(2.2, .9, u), lerp(-4.0, -5.0, u), lerp(.8, 2.0, u)), (0, 2 + 20 * f * f, 1.5 + 7.5 * f), 24, roll=lerp(-.05, .14, f))
        return {}
    return anim
