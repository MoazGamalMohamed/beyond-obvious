"""FILM 17, scene 14: a planet calls the doctor.

Lines: (a telephone rings) 0 B Burghi's hospital! Who is the patient? | 1 Z a whole planet: Mars | 2 B that one is red and cold as well! | 3 Z perhaps our robots went past balls like these and did not see them | 4 B why do we not send it the strong microscope? |
5 Z because it is not possible to send it there now | 6 B and under its ground... are there neighbours? | 7 Z nobody knows; but this ice has taught us something | 8 B what is it? | 9 Z that living things do not always need a window
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Johns Hopkins 2023"), (5, 5, "Johns Hopkins 2023")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_ring)), dict(t0=w(0) - .3, f=live(s_pick)), dict(t0=w(1) - .3, f=live(s_planet)), dict(t0=w(2) - .3, f=live(s_cold)), dict(t0=w(3) - .3, f=live(s_robot)), dict(t0=w(4) - .3, f=live(s_rocket)), dict(t0=w(5) - .3, f=live(s_scale)),
            dict(t0=w(6) - .3, f=live(s_under)), dict(t0=w(7) - .3, f=live(s_knock)), dict(t0=w(7) + .55 * (e(7) - w(7)), f=live(s_ice)), dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_window))]


def scope(par=None, loc=(0, 0, 0), s=1.):
    """The strong microscope: a steel column with green rings on a wooden desk with brass pipes, 3.5 tall at s = 1."""
    E = K.empty("sc", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "sc", M.WOOD(), E, loc=(0, 0, .45), scale=(1.05, .42, .45), size=2, bevel=.05)
    V.lathe("sc", [(.24, .9), (.16, .98), (.16, 1.5), (.24, 1.55), (.24, 1.75), (.15, 1.8), (.15, 2.2), (.24, 2.25), (.24, 2.45), (.15, 2.5), (.15, 2.9), (.20, 2.95), (.12, 3.4), (.05, 3.5), (0, 3.5)], M.STEEL(), E, n=50)
    for i in range(4):
        K.prim("torus", "sc", K.pbr("rgx", (.10, .6, .10), .3, emit=(.25, 1, .12), es=1.), E, loc=(0, 0, 2.63 - .42 * i), major_radius=(.17, .26, .17, .26)[i], minor_radius=.022, major_segments=50)
    for x in (-.85, -.65, -.45, .45, .65, .85):
        V.lathe("sc", [(0, .88), (.07, .95), (.07, 1.3 + abs(x)), (.055, 1.3 + abs(x)), (0, 1.25 + abs(x))], M.BRASS(), E, n=26).location = (x, 0, 0)
    return E


def marsmat():
    return R.mat("mars", (.52, .17, .030), .95, bump=.6, bscale=5, col2=(.34, .085, .018), cscale=1.1)


def mars(k=1., n=170, seed=5):
    """The plain of Mars at evening: orange dunes, dark stones, a green gold sky. Returns height(x, y)."""
    K.world((.060, .036, .014), 1)
    H_.gradient((0, 90, -20), (340, 110), [(0, (.55, .20, .04)), (.18, (.78, .38, .09)), (.30, (.62, .42, .14)), (.55, (.16, .22, .11)), (1, (.03, .08, .06))], 1.)

    def h(x, y):
        return .9 * K.fbm(x * .10, y * .10, seed, 4) * min(1, abs(y - 1) / 9) + .05 * math.sin(y * 3.2 + 2 * K.fbm(x * .4, y * .4, 2, 3)) + .06 * K.fbm(x, y, 7, 3)
    K.terrain("ma", marsmat(), (90, 90), n, h, None).location = (0, 30, 0)
    q = random.Random(seed)
    st = R.mat("mst", (.20, .060, .018), .95, bump=1., bscale=9)
    base = M.chunk(None, 1., 5, st, .6, 3)
    base.location = (0, -80, 0)
    for i in range(80):
        x, y = q.uniform(-16, 16), q.uniform(-1, 34)
        if abs(x) < 1.8 and y < 6:
            continue
        o = bpy.data.objects.new("ms", base.data)
        K.link(o)
        r = q.uniform(.05, .32) * (1 + .03 * y)
        o.location, o.scale, o.rotation_euler = (x, y, h(x, y - 30) + r * .2), (r, r * q.uniform(.7, 1.2), r), (0, 0, q.uniform(0, 6))
    K.light("SUN", (-9, 2, 6), 3.4 * k, (1, .72, .36), .04, (0, 6, 0))
    K.light("AREA", (6, -4, 7), 600 * k, (.42, 1, .70), 4, (0, 3, 1)).visible_glossy = False
    return lambda x, y: h(x, y - 30)


class Rover:
    """A small lonely robot on six wheels with a neck and two sleepy lens eyes; faces -y. roll(d), look(yaw, pitch)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("rv", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        cr, st = M.CREAM(), M.STEEL()
        K.prim("cube", "rv", cr, E, loc=(0, 0, .56), scale=(.40, .60, .14), size=2, bevel=.05)
        K.prim("cube", "rv", M.YEL(), E, loc=(0, 0, .56), scale=(.41, .61, .035), size=2, bevel=.03)
        K.prim("cube", "rv", K.pbr("cel", (.012, .075, .055), .15, coat=1.), E, loc=(0, .10, .72), scale=(.62, .48, .012), size=2, bevel=.008)
        for i in range(5):
            K.prim("cube", "rv", M.BRASS(), E, loc=(-.50 + .25 * i, .10, .733), scale=(.006, .47, .003), size=2)
        self.W = []
        for s_ in (-1, 1):
            K.tube("rv", [(s_ * .42, -.55, .40), (s_ * .50, -.2, .46), (s_ * .50, .25, .46), (s_ * .42, .55, .40)], .03, st, E)
            for y in (-.58, 0, .58):
                w = K.empty("rw", (s_ * .55, y, .20), E)
                K.prim("cylinder", "rv", M.BLACK(), w, rot=(0, PI / 2, 0), radius=.20, depth=.18, vertices=40, bevel=.03)
                K.prim("cylinder", "rv", M.BRASS(), w, rot=(0, PI / 2, 0), radius=.10, depth=.19, vertices=30)
                for j in range(10):
                    a = j * PI / 5
                    K.prim("cube", "rv", st, w, loc=(0, .20 * math.cos(a), .20 * math.sin(a)), rot=(a, 0, 0), scale=(.085, .012, .018), size=2)
                self.W.append(w)
                K.tube("rv", [(s_ * .50, y, .20), (s_ * .47, y * .95, .44)], .022, st, E)
        K.tube("rv", [(0, -.42, .68), (0, -.44, 1.18)], .035, st, E)
        N = self.N = K.empty("rn", (0, -.44, 1.22), E)
        K.prim("cube", "rv", cr, N, loc=(0, 0, .08), scale=(.23, .11, .10), size=2, bevel=.05)
        self.L = []
        for s_ in (-1, 1):
            K.prim("cylinder", "rv", M.BLACK(), N, loc=(s_ * .11, -.13, .08), rot=(PI / 2, 0, 0), radius=.085, depth=.08, vertices=40, bevel=.012)
            K.prim("uv_sphere", "rv", K.pbr("rle", (.03, .22, .12), .03, coat=1., emit=(.2, .9, .4), es=.25), N, loc=(s_ * .11, -.165, .08), scale=(.062, .022, .062), segments=36, ring_count=18)
            K.prim("uv_sphere", "rv", M.CREAM(), N, loc=(s_ * .11 - .02, -.186, .105), scale=(.014, .006, .014), segments=14, ring_count=8)
            self.L.append(K.prim("cube", "rv", cr, N, loc=(s_ * .11, -.15, .17), scale=(.09, .05, .014), size=2, bevel=.01))

    def roll(self, d):
        for w in self.W:
            w.rotation_euler.x = d / .20

    def look(self, yaw=0., pitch=0., lid=.3):
        self.N.rotation_euler = (pitch, 0, yaw)
        for o in self.L:
            o.location.z = .175 - .07 * lid


def s_ring(S, T):
    """The hospital tent is asleep; on a crate a red telephone suddenly rings and jumps; it hops to the edge of the crate, medicine bottles clink; Burghi's eyes open behind the bed."""
    tk = M.tent(.75)
    K.prim("cube", "ct", M.WOOD(), None, loc=(0, .25, .34), scale=(.52, .34, .34), size=2, bevel=.02)
    for zz in (.12, .34, .56):
        K.prim("cube", "ct", M.LEATH(), None, loc=(0, -.095, zz), scale=(.53, .008, .015), size=2)
    P = D.Phone((0, .2, .68), 1.45, .10)
    BT = [V.lathe("bo", [(0, 0), (.045, 0), (.05, .12), (.02, .16), (.02, .20), (0, .20)], K.pbr("bo%d" % i, c, .05, coat=1., alpha=.85), None, n=36) for i, c in enumerate(((.05, .34, .16), (.55, .18, .02), (.45, .04, .012)))]
    b = M.burghi(cap=False)

    def anim(t, lt, u):
        tk(t)
        P.ring(lt * 1.0, 1.)
        s = (math.sin(lt * 2 * PI * 1.1) > -.35)
        P.E.location = (-.16 + .20 * u, .2 - .10 * u, .68 + .016 * s * abs(math.sin(lt * 40)))
        P.E.rotation_euler.z = .10 + .25 * math.sin(lt * 2)
        for i, o in enumerate(BT):
            o.location = ((-.40, .34, .43)[i], (.28, .36, .12)[i], .68)
            o.rotation_euler = (.10 * s * math.sin(lt * 40 + i), .10 * s * math.cos(lt * 37 + i), 0)
        k = ease(seg(u, .45, .62))
        bu(T, t, lt, b, .55, 1.5, -.1, z=lerp(-.75, -.05, k), look=(-.5, -.5), wide=.9 * k, brow=.7, tilt=.05 * s * math.sin(lt * 30) * k, arms=(1.0, 1.0), blink=0 if k < .4 else 9)
        cam((lerp(-.95, .35, ease(u)), lerp(-1.25, -1.6, u), lerp(1.0, 1.25, u)), (.02, .35, lerp(.80, .92, u)), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_pick(S, T):
    """Burghi's hospital! Who is the patient? He jumps on the receiver with both claws, holds it the wrong way round, turns it over, and stands to attention."""
    tk = M.tent()
    P = D.Phone((0, 0, 0), 1.45, 0)
    K.prim("cube", "ct", M.WOOD(), None, loc=(.52, .55, .34), scale=(.34, .30, .34), size=2, bevel=.02)
    b = M.burghi()

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 5)
        g = ease(seg(u, .0, .16))
        f = ease(seg(u, .28, .40))
        bu(T, t, lt, b, -.15, .85, .15, z=.14 * math.sin(PI * seg(u, 0, .20)), look=(.1, .1), wide=.7, brow=.6, tilt=.12 * (1 - f) + .04 * s, arms=(2.05, 1.3 + .2 * s), blink=lt - 1.6)
        P.E.location = (.52, .5, .68)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((.40, -.12, .24))
        q = P.E.matrix_world.inverted() @ h
        P.lift(tuple(Vector((0, 0, .232)).lerp(q, g)), (0, lerp(1.2 - PI, 1.35, f) * g, .3 * g))
        cam((lerp(.75, -.45, ease(u)), lerp(-1.35, -1.6, u), lerp(1.15, 1.3, u)), (.08, .7, lerp(1.10, 1.05, u)), 25, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_planet(S, T):
    """A whole planet: Mars. The telephone cord flies out of the tent into the sky, past the stars, and ends at the ear of a round red planet that lies in a brass bed under a patched blanket, with a night cap and a thermometer in its mouth."""
    K.world((.018, .026, .018), 1)
    H_.gradient((0, 60, -40), (240, 110), [(0, (.02, .06, .04)), (.45, (.012, .030, .026)), (1, (.05, .035, .010))], .9)
    ST = W.Dots(300, (1, .86, .5), 2., "st")
    A = np.random.default_rng(3).random((300, 3))
    ST.set(np.column_stack([-45 + 90 * A[:, 0], 50 + 0 * A[:, 0], -28 + 60 * A[:, 1]]), .03 + .09 * A[:, 2] ** 3)
    E = K.empty("pb", (0, 2, 0))
    B_ = K.prim("ico_sphere", "pl", R.mat("marb", (.56, .15, .022), .85, bump=.9, bscale=3, col2=(.32, .065, .014), cscale=1.3), E, loc=(0, 0, .25), radius=1.35, subdivisions=6)
    for v in B_.data.vertices:
        c = v.co.normalized()
        v.co = v.co * (1 + .035 * K.fbm(c.x * 2.5, c.y * 2.5 + c.z * 2.5, 3, 4))
    lid = []
    for s in (-1, 1):
        K.prim("uv_sphere", "pl", M.CREAM(), E, loc=(s * .42, -1.17, .62), scale=(.30, .16, .32), segments=40, ring_count=24)
        K.prim("uv_sphere", "pl", M.BLACK(), E, loc=(s * .40, -1.31, .58), scale=(.12, .05, .14), segments=30, ring_count=18)
        lid.append(K.prim("uv_sphere", "pl", bpy.data.materials["marb"], E, loc=(s * .42, -1.18, .80), scale=(.33, .20, .26), segments=40, ring_count=24))
    K.tube("pl", [(-.20, -1.32, .10), (0, -1.35, .17), (.20, -1.32, .10)], .035, M.BLACK(), E)
    TH = K.empty("th", (.12, -1.36, .14), E)
    K.tube("th", [(0, 0, 0), (.35, -.35, .22)], .035, M.CREAM(), TH, [1, 1.3])
    K.tube("th", [(0, -.03, .0), (.16, -.20, .10)], .020, M.RED(), TH)
    CP = V.lathe("cp", [(1.02, 0), (.98, .22), (.72, .62), (.42, .98), (.20, 1.35), (0, 1.5)], R.mat("ncp", (.05, .27, .13), .9, bump=.4, bscale=30), E, n=60)
    CP.location, CP.rotation_euler = (0, .05, 1.20), (-.10, .28, 0)
    K.prim("torus", "cp", M.CREAM(), CP, loc=(0, 0, .02), major_radius=1.0, minor_radius=.12, major_segments=70)
    K.prim("uv_sphere", "cp", M.CREAM(), CP, loc=(0, 0, 1.55), radius=.18, segments=30, ring_count=18)
    for x in (-1.9, 1.9):
        K.tube("bd", [(x, 1.5, -1.6), (x, 1.5, .9)], .08, M.BRASS(), E)
        K.prim("uv_sphere", "bd", M.BRASS(), E, loc=(x, 1.5, 1.0), radius=.16, segments=30, ring_count=18)
    for i in range(7):
        K.tube("bd", [(-1.5 + .5 * i, 1.5, -1.0), (-1.5 + .5 * i, 1.5, .55 + .3 * math.sin(PI * i / 6))], .045, M.BRASS(), E)
    K.tube("bd", [(-1.9, 1.5, .5), (0, 1.5, 1.0), (1.9, 1.5, .5)], .06, M.BRASS(), E)
    cl = [R.mat("pa%d" % i, c, .95, bump=.4, bscale=40) for i, c in enumerate(((.05, .28, .14), (.62, .33, .03), (.60, .50, .26), (.42, .08, .015)))]
    BK = []
    for i in range(6):
        for j in range(4):
            BK.append((M.sheet("qu", 9, 9, lambda a, b_: (0, 0, 0), cl[(i * 3 + j * 2 + i // 2) % 4], E), i, j))
    CO = K.tube("co", [(0, 0, 0)] * 40, .035, M.BLACK(), None)
    HS = K.empty("hs", (0, 0, 0), E)
    K.tube("hs", [(-.42, 0, -.05), (-.3, 0, .05), (0, 0, .10), (.3, 0, .05), (.42, 0, -.05)], .06, M.REDB(), HS, [1.2, 1, .9, 1, 1.2])
    for s in (-1, 1):
        V.lathe("hs", [(0, .05), (.07, .04), (.15, -.06), (.15, -.11), (0, -.11)], M.REDB(), HS, n=36).location = (s * .45, 0, -.04)
    HS.location, HS.rotation_euler = (1.42, -.45, .42), (.2, 1.35, -.3)
    K.light("AREA", (-4, -5, 5), 900, (1, .74, .40), 2, (0, 2, 0)).visible_glossy = False
    K.light("AREA", (5, -2, 3), 420, (.40, 1, .64), 2, (0, 2, 0)).visible_glossy = False

    def anim(t, lt, u):
        br = .03 * math.sin(lt * 2.2)
        for i, o in enumerate(lid):
            o.location.z = .84 - .10 * (.5 + .5 * math.sin(lt * 1.5)) - .12 * (abs(lt - 1.9) < .12)
        for o, i, j in BK:
            v = []
            for b_ in range(9):
                for a in range(9):
                    p, q = (i + a / 8) / 6, (j + b_ / 8) / 4
                    x = -1.75 + 3.5 * p
                    f = math.sqrt(max(0, 1 - (x / 1.62) ** 2))
                    zz = -.28 - 1.25 * q
                    yy = -(1.44 * f + .12 + .42 * q + .05 * math.sin(p * 21 + q * 3) + br)
                    v.append((x * (1 + .10 * q), yy, zz + .10 * f * (1 - q) + .02 * math.sin(p * 17)))
            o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
            o.data.update()
        bpy.context.view_layer.update()
        a = HS.matrix_world @ Vector((.45, 0, -.10))
        for i, p in enumerate(CO.data.splines[0].bezier_points):
            q = i / 39
            p.co = a.lerp(Vector((-7, -7, -4.5)), q ** 1.2) + Vector((.9 * math.sin(q * 9 + lt) * q, 0, .7 * math.sin(q * 13 + lt * 1.4) * q)) + Vector((.13 * math.cos(i * 2.1), 0, .13 * math.sin(i * 2.1)))
        TH.rotation_euler = (.05 * math.sin(lt * 5), 0, .08 * math.sin(lt * 4))
        k = ease(seg(u, .0, .85))
        cam((lerp(-6.5, .7, k), lerp(-10.5, -6.6, k), lerp(-4.6, .9, k)), (lerp(-1.8, .0, k), 1.6, lerp(-.8, .45, k)), 25, roll=lerp(-.25, .03, k))
        return {}
    return anim


def s_cold(S, T):
    """That one is red and cold as well! Burghi lands with a parachute made of a bed sheet on a tiny Mars, no bigger than a hill; his breath freezes and falls down as a stone; he hops from foot to... wheel, and hugs himself."""
    K.world((.055, .035, .015), 1)
    H_.gradient((0, 70, -30), (260, 90), [(0, (.10, .06, .02)), (.35, (.45, .24, .06)), (.6, (.12, .20, .11)), (1, (.02, .06, .05))], 1.)
    PL = K.prim("ico_sphere", "pl", marsmat(), None, loc=(0, 1.6, -2.4), radius=2.45, subdivisions=7)
    for v in PL.data.vertices:
        c = v.co.normalized()
        v.co = v.co * (1 + .05 * K.fbm(c.x * 2.5, c.y * 2.5 + c.z * 2.5, 3, 4) - .035 * max(0, 1 - (c - Vector((.35, -.75, .56))).length / .28))
    b = M.burghi()
    n = 26
    SH = M.sheet("pc", n, n, lambda a, b_: (0, 0, 0), M.LINEN(), None)
    CR = [K.tube("cr", [(0, 0, 0)] * 2, .010, M.BLACK(), None) for _ in range(4)]
    PF = [M.chunk(None, .07, i, M.ICE(), .8, 3) for i in range(6)]
    K.light("AREA", (-3, -3.6, 4), 420, (1, .74, .40), 1.4, (0, 1, 1)).visible_glossy = False
    K.light("AREA", (3, -2, 3), 210, (.40, 1, .66), 1.4, (0, 1, 1)).visible_glossy = False

    def anim(t, lt, u):
        d = ease(seg(u, 0, .28))
        zz = lerp(1.6, .0, d) + .06 * abs(math.sin(lt * 9)) * (d >= 1)
        s = math.sin(lt * 26) * .02 * (d >= 1)
        bu(T, t, lt, b, s, 1.0, .0, z=zz, look=(.1, -.2), wide=.8, brow=-.6, tilt=s * 2, arms=(1.35, 1.35), blink=lt - 1.4)
        if d >= 1:
            for sd in (-1, 1):
                bpy.data.objects["b_arm.%d" % sd].rotation_euler.y = -sd * .35
        f = ease(seg(u, .26, .60))
        v = []
        for j in range(n):
            for i in range(n):
                p, q = -1 + 2 * i / (n - 1), -1 + 2 * j / (n - 1)
                r2 = (p * p + q * q) / 2
                up = Vector((p * 1.05, 1.05 + q * 1.05, zz + 2.75 - .75 * r2 + .05 * math.sin(p * 9 + lt * 9)))
                dn = Vector((.2 + p * 1.5, 2.3 + q * .9, .05 - .55 * p * p - .25 * (q + .3) ** 2 + .05 * math.sin(p * 11) * math.cos(q * 9)))
                v.append(up.lerp(dn, ease(max(0, min(1, f * 1.4 - .4 * r2)))))
        SH.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        SH.data.update()
        for i, c in enumerate(CR):
            pt = v[(0, n - 1, n * n - n, n * n - 1)[i]]
            c.data.splines[0].bezier_points[0].co = pt
            c.data.splines[0].bezier_points[1].co = Vector((0, 1.05, zz + .85)) if f < .15 else pt
        for i, o in enumerate(PF):
            g = (lt - .9 - .42 * i)
            o.scale = (1e-4,) * 3 if g < 0 else (1, 1, 1)
            y = .62 - .75 * min(g, .62)
            o.location = (.08 * math.sin(i * 5) * g + .10 * math.sin(i * 3), y, max(-.02 - .02 * i, 1.22 + .5 * g - 3.3 * g * g)) if g > 0 else (0, 0, -30)
            o.rotation_euler = (min(g, .7) * 6, i, 0)
        cam((lerp(-1.5, .8, ease(u)), lerp(-3.6, -2.1, ease(u)), lerp(.5, 1.5, u)), (0, 1.0, lerp(1.5, .92, ease(seg(u, 0, .4)))), 24, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_robot(S, T):
    """Perhaps our robots went past balls like these and did not see them. A small lonely robot rolls over the orange plain, its eyes on the far hills; right beside its wheel, in its own track, a row of golden balls that lie in the sand and wave after it."""
    h = mars()
    RV = Rover((0, 0, 0), .0)
    ib = R.mat("feb", (.50, .165, .015), .55, bump=.9, bscale=7, col2=(.36, .085, .010), cscale=1.6, coat=.4)
    BL = []
    q = random.Random(2)
    for i in range(13):
        x, y, r = 1.05 + q.uniform(-.25, .55), .2 + .42 * i, q.uniform(.07, .15)
        e = K.empty("bl", (x, y, h(x, y) + r * .7))
        K.prim("ico_sphere", "bl", ib, e, radius=r, subdivisions=4)
        for s in (-1, 1):
            K.prim("uv_sphere", "bl", M.CREAM(), e, loc=(s * r * .34, -r * .86, r * .22), scale=(r * .27, r * .16, r * .30), segments=22, ring_count=14)
            K.prim("uv_sphere", "bl", M.BLACK(), e, loc=(s * r * .34, -r * 1.0, r * .20), scale=(r * .11, r * .06, r * .13), segments=16, ring_count=10)
        a = K.tube("bl", [(r * .9, 0, 0), (r * 1.5, -.01, r * .5), (r * 1.7, -.01, r * 1.1)], r * .10, ib, e)
        BL.append((e, a, r))
    DS = W.Dots(260, (.70, .30, .07), .2, "ds")
    A = np.random.default_rng(3).random((260, 4))

    def anim(t, lt, u):
        y = lerp(6.2, -.2, u)
        z0 = h(0, y)
        RV.E.location = (0, y, z0 + .02)
        RV.E.rotation_euler = (.03 * math.sin(lt * 5), .03 * math.sin(lt * 4), 0)
        RV.roll(lt * 2.2)
        RV.look(-.75 + .35 * math.sin(lt * 1.3), -.12, .25)
        for i, (e, a, r) in enumerate(BL):
            e.rotation_euler.z = .5 * math.sin(lt * 1.2 + i) - .3
            for j, p in enumerate(a.data.splines[0].bezier_points):
                p.co.x = r * (.9, 1.5, 1.7)[j] + j * r * .35 * math.sin(lt * 8 + i)
        f = (lt * .8 + A[:, 0]) % 1
        s = np.where(A[:, 1] > .5, 1, -1)
        DS.set(np.column_stack([s * .55 + .5 * (A[:, 2] - .5) * f, y + .7 + 1.8 * f, z0 + .05 + .5 * f * A[:, 3]]), .022 * (1 - f) * A[:, 3])
        cam((lerp(2.5, 1.9, u), lerp(-3.2, -3.5, u), lerp(1.9, .75, ease(u))), (lerp(.35, .45, u), lerp(3.4, .4, u), lerp(.6, .62, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_rocket(S, T):
    """Why do we not send it the strong microscope? Burghi has tied the whole microscope, desk and pipes and all, on a small tin rocket with a rope; he lights the fuse; the rocket rises one hand's breadth, sighs, bends in the middle and sits down again."""
    M.air("eve")
    K.terrain("sn", M.SNOW(), (60, 60), 130, lambda x, y: .15 * K.fbm(x * .3, y * .3, 4, 4) + .02 * max(0, y - 4), None).location = (0, 14, -.05)
    RK = K.empty("rk", (.55, 2.2, 0))
    n, m_ = 40, 26
    pr = [(.02, 2.35), (.20, 2.05), (.34, 1.6), (.40, 1.1), (.38, .6), (.28, .30), (.24, .25)]
    zs = np.linspace(.25, 2.35, m_)
    rr = np.interp(zs, [p[1] for p in pr][::-1], [p[0] for p in pr][::-1])
    BO = K.mesh("rk", [(0, 0, 0)] * (n * m_), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m_ - 1) for i in range(n)], M.YEL(), RK)
    FN = []
    for i in range(3):
        a = i * 2 * PI / 3 + .5
        K.mesh("rf", [(.26 * math.cos(a), .26 * math.sin(a), .75), (.62 * math.cos(a), .62 * math.sin(a), .0), (.50 * math.cos(a), .50 * math.sin(a), .0), (.26 * math.cos(a), .26 * math.sin(a), .32)], [(0, 1, 2, 3)], M.REDB(), RK, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    WN = K.empty("wn", (0, 0, 0), RK)
    K.prim("torus", "wn", M.BRASS(), WN, rot=(PI / 2, 0, 0), major_radius=.14, minor_radius=.028, major_segments=44)
    K.prim("uv_sphere", "wn", K.pbr("wng", (.02, .16, .10), .04, coat=1.), WN, scale=(.13, .03, .13), segments=30, ring_count=18)
    SC = scope(None, (0, 0, 0), .62)
    RP = [K.tube("rp", [(0, 0, 0)] * 12, .018, M.WOOD(), None) for _ in range(3)]
    b = M.burghi()
    SM = W.Dots(420, (.80, .62, .34), .25, "sm")
    A = np.random.default_rng(3).random((420, 4))
    FL = K.light("POINT", (.55, 2.0, .1), 0, (1, .55, .12), .15)
    M.key(1., (0, 1.8, 1.2))

    def anim(t, lt, u):
        on = seg(u, .22, .30) * (1 - seg(u, .62, .72))
        up = .28 * ease(seg(u, .28, .48)) * (1 - ease(seg(u, .60, .70)))
        be = 1.15 * ease(seg(u, .52, .86))
        q = math.sin(lt * 50) * .012 * on
        zz = up
        RK.location = (.55 + q, 2.2, zz)

        def ax(z):                                                             # the axis of the tin tube bends sideways above z = .8
            f = max(0, z - .8) / 1.55
            a = be * f
            if be < .01:
                return Vector((0, 0, z)), 0
            R0 = 1.55 / be
            return (Vector((R0 * (1 - math.cos(a)), 0, .8 + R0 * math.sin(a))) if z > .8 else Vector((0, 0, z))), a
        v = []
        for zq, r in zip(zs, rr):
            c, a = ax(zq)
            for i in range(n):
                h = 2 * PI * i / n
                v.append((c.x + r * math.cos(h) * math.cos(a), r * math.sin(h), c.z - r * math.cos(h) * math.sin(a)))
        BO.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        BO.data.update()
        c, a = ax(1.45)
        WN.location, WN.rotation_euler = c + Vector((0, -.38, 0)), (0, a, 0)
        c, a = ax(2.2)
        SC.location = RK.location + c + Vector((.04 * math.sin(lt * 5) * on, 0, .06))
        SC.rotation_euler = (0, a + .05 * math.sin(lt * 6) * (1 + on), .1)
        for i, o in enumerate(RP):
            c0, a0 = ax(1.0 + .35 * i)
            for j, p in enumerate(o.data.splines[0].bezier_points):
                h = 2 * PI * j / 11
                rx = np.interp(1.0 + .35 * i, zs, rr) + .02
                p.co = RK.location + c0 + Vector((rx * math.cos(h) * math.cos(a0), rx * math.sin(h), .10 * math.sin(h) - rx * math.cos(h) * math.sin(a0)))
        bu(T, t, lt, b, -.85, 1.75, .45, look=(.7, .5), wide=.8, brow=lerp(.6, -.6, seg(u, .5, .7)), tilt=.06 * math.sin(lt * 4), nod=-.10, arms=(lerp(2.4, 1.0, seg(u, .55, .75)), 1.5), blink=lt - 2.2)
        f = (lt * .9 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        r = .25 + 1.7 * f
        SM.set(np.column_stack([.55 + r * np.cos(an), 2.2 + r * np.sin(an), .06 + .5 * f * A[:, 2]]), (.05 + .10 * A[:, 3]) * (1 - f) * on)
        FL.data.energy = 220 * on * (.7 + .3 * math.sin(lt * 40))
        cam((lerp(-2.2, .9, ease(u)), lerp(-3.6, -3.0, u), lerp(.8, 1.7, u)), (lerp(.0, .35, u), 2., lerp(1.9, 1.55, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_scale(S, T):
    """Because it is not possible to send it there now. A pair of golden scales as tall as a house on the ice: on one side the microscope sits heavy on the ground, on the other the rover flies up into the air and kicks its wheels; Ziad stands between and shrugs."""
    M.air("eve")
    K.terrain("sn", M.SNOW(), (60, 60), 130, lambda x, y: .15 * K.fbm(x * .3, y * .3, 9, 4) + .02 * max(0, y - 4), None).location = (0, 14, -.05)
    V.lathe("sl", [(.9, 0), (.8, .12), (.25, .22), (.12, .5), (.10, 3.4), (.16, 3.5), (.06, 3.7), (0, 3.75)], M.BRASS(), None, n=60).location = (0, 3.6, 0)
    BE = K.empty("be", (0, 3.6, 3.45))
    K.tube("be", [(-2.1, 0, .0), (-1, 0, .12), (0, 0, .16), (1, 0, .12), (2.1, 0, .0)], .06, M.BRASS(), BE)
    PN = []
    for s in (-1, 1):
        e = K.empty("pn", (0, 0, 0))
        V.lathe("pn", [(0, 0), (.7, .03), (.98, .16), (1.0, .18), (.96, .17), (.7, .06), (0, .04)], M.BRASS(), e, n=60)
        for a in (.5, .5 + 2 * PI / 3, .5 + 4 * PI / 3):
            K.tube("pn", [(.97 * math.cos(a), .97 * math.sin(a), .17), (0, 0, 1.9)], .012, M.STEEL(), e)
        PN.append((e, s))
    SC = scope(PN[1][0], (0, 0, .06), .50)
    RV = Rover((0, 0, 0), .5, .95)
    RV.E.parent = PN[0][0]
    RV.E.location = (0, 0, .06)
    z = M.ziad((.0, 2.0, 0), .0)
    M.key(1., (0, 2.6, 1.6))

    def anim(t, lt, u):
        a = lerp(-.10, .42, ease(seg(u, .0, .30))) + .05 * math.sin(lt * 5) * math.exp(-max(0, u - .30) * 7) * (u > .30)
        BE.rotation_euler.y = a
        for e, s in PN:
            e.location = BE.location + Vector((s * 2.1 * math.cos(a), 0, -s * 2.1 * math.sin(a) - 1.9))
            e.location.z = max(.02, e.location.z)
            e.rotation_euler = (.03 * math.sin(lt * 3 + s), .05 * math.sin(lt * 2.4 + s), .15 * math.sin(lt * .9))
        RV.roll(lt * 9 * seg(u, .3, .4))
        RV.look(.3 * math.sin(lt * 2), .25, .0)
        k = ease(seg(u, .30, .50))
        zi(T, t, z, (.42, -.34, lerp(.85, 1.22, k), -1.5, .3), (-.42, -.34, lerp(.85, 1.22, k), -1.5, .3), 1., brows=.5, tilt=.08 * k, lean=.03, blink=lt - 1.9)
        cam((lerp(1.6, -.9, ease(u)), lerp(-4.2, -3.6, u), lerp(1.0, 1.9, u)), (0, 3, lerp(1.85, 1.75, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_under(S, T):
    """And under its ground... are there neighbours? Burghi lies on his belly on the orange sand with the stethoscope in a crack; he hears something, puts a claw on his mouth; the robot beside him bends its neck and listens too."""
    h = mars()
    b = M.burghi()
    RV = Rover((1.05, 1.5, 0), .55, .85)
    ck = K.pbr("ckk", (.012, .004, .002), 1.)
    P = [(-1.9, .75), (-1.3, .52), (-.75, .60), (-.2, .38), (.3, .50), (.9, .28), (1.6, .42)]
    v = []
    for i, (x, y) in enumerate(P):
        w_ = .02 + .06 * math.sin(PI * i / 6)
        v += [(x, y - w_, h(x, y) + .012), (x, y + w_, h(x, y) + .012)]
    K.mesh("ck", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(6)], ck, None, smooth=False)
    DR = K.empty("dr", (-.2, .40, h(-.2, .4) + .02))
    K.prim("cylinder", "dr", M.STEEL(), DR, radius=.085, depth=.035, vertices=50, bevel=.01)
    K.prim("cylinder", "dr", M.CREAM(), DR, loc=(0, 0, .02), radius=.06, depth=.01, vertices=40)
    TB = K.tube("tb", [(0, 0, 0)] * 10, .014, M.BLACK(), None)
    l = K.light("POINT", (-.2, .42, -.05), 0, (1, .62, .20), .05)
    M.key(.8, (0, 1., .6))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        k = ease(seg(u, .55, .72))
        bu(T, t, lt, b, -.62, 1.1, .25, z=h(-.62, 1.1) + .01, look=(.6, -.9 + .9 * k), wide=.5 + .5 * k, brow=-.3 + .8 * k, nod=.10 - .35 * k, tilt=.16, arms=(1.3, lerp(1.2, 2.2, k)), blink=lt - 2.4)
        b.rotation_euler = (lerp(.62, .50, k), 0, .25)
        bpy.context.view_layer.update()
        a = bpy.data.objects["b_head"].matrix_world @ Vector((.34, -.04, .20))
        c = DR.location + Vector((0, 0, .03))
        for i, p in enumerate(TB.data.splines[0].bezier_points):
            q = i / 9
            p.co = a.lerp(c, q) + Vector((.10 * math.sin(PI * q), -.10 * math.sin(PI * q), -.10 * math.sin(PI * q)))
        RV.look(.55 + .1 * s, .45 + .10 * math.sin(lt * 1.7), .1)
        l.data.energy = 5 * (.5 + .5 * math.sin(lt * 7))
        cam((lerp(.9, -.5, ease(u)), lerp(-2.1, -1.75, u), lerp(.40, .75, u)), (.10, 1.0, lerp(.62, .72, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_knock(S, T):
    """Nobody knows. In the middle of the orange plain stands a door frame flat in the ground, a cellar door with a bell pull; Ziad knocks; we dive with the knock under the ground: a long dark stair of rock with doors left and right, all shut, a slit of light under only one... or is it only a stone that shines?"""
    K.world((.034, .036, .022), 1)
    rk = R.mat("rkm", (.20, .075, .025), .95, bump=1.1, bscale=4, col2=(.10, .045, .018), cscale=1.2)
    n, m_ = 60, 90
    v = []
    for j in range(m_):
        y = -4 + 26 * j / (m_ - 1)
        for i in range(n):
            a = 2 * PI * i / (n - 1)
            r = 1.75 + .35 * K.fbm(2.2 * math.cos(a) + 3, 2.2 * math.sin(a) + y * .5, 4, 4)
            v.append((r * 1.05 * math.sin(a), y, 1.35 + r * math.cos(a) * -1. - .16 * y))
    K.mesh("tn", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m_ - 1) for i in range(n - 1)], rk, None)
    DO = []
    wd = [R.mat("dw%d" % i, c, .55, bump=.5, bscale=12, coat=.3) for i, c in enumerate(((.05, .22, .11), (.40, .16, .03), (.30, .05, .015)))]
    for i in range(10):
        s, y = (-1, 1)[i % 2], 1.0 + 1.7 * i
        e = K.empty("do", (s * 1.30, y, -.16 * y))
        e.rotation_euler.z = s * 1.15
        K.prim("cube", "do", wd[i % 3], e, loc=(0, 0, .78), scale=(.42, .05, .74), size=2, bevel=.02)
        K.prim("cylinder", "do", wd[i % 3], e, loc=(0, 0, 1.52), rot=(PI / 2, 0, 0), radius=.42, depth=.10, vertices=50)
        K.tube("do", [(-.47, -.03, 0), (-.47, -.03, 1.52)] + [(-.47 * math.cos(a), -.03, 1.52 + .47 * math.sin(a)) for a in np.linspace(.2, PI - .2, 9)] + [(.47, -.03, 1.52), (.47, -.03, 0)], .05, M.BRASS(), e)
        K.prim("uv_sphere", "do", M.BRASS(), e, loc=(.30, -.09, .80), radius=.045, segments=24, ring_count=14)
        K.prim("cylinder", "do", M.CREAM(), e, loc=(0, -.055, 1.45), rot=(PI / 2, 0, 0), radius=.15, depth=.015, vertices=40)
        Q_ = [(.055, .045), (.035, .080), (-.010, .092), (-.050, .070), (-.055, .030), (-.020, .0), (.0, -.025), (.0, -.05)]
        K.tube("do", [(x_, -.068, 1.45 + z_) for x_, z_ in Q_], .010, M.BLACK(), e)
        K.prim("uv_sphere", "do", M.BLACK(), e, loc=(0, -.068, 1.45 - .085), radius=.013, segments=14, ring_count=8)
        DO.append(e)
    sl = K.pbr("slt", (1, .55, .12), .4, emit=(1, .50, .09), es=1.)
    K.prim("cube", "sl", sl, DO[4], loc=(0, -.07, .015), scale=(.40, .02, .016), size=2)
    l1 = K.light("POINT", (0, 0, 0), 60, (1, .55, .15), .08)
    l2 = K.light("SPOT", (0, 0, 0), 1700, (.72, 1, .60), .15, (0, 0, 0), None, 60, .8)
    z = M.ziad((.35, 1.4, -.22), PI - .3)

    def anim(t, lt, u):
        fk = .55 + .45 * math.sin(lt * 5) * math.sin(lt * 3.1)
        sl.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 * fk
        l1.location = DO[4].location + Vector((.35, -.45, .15))
        l1.data.energy = 60 * fk
        y = lerp(-3.3, 1.8, ease(u))
        l2.location = (.2, y - .3, 1.9 - .16 * y)
        l2.rotation_euler = (Vector((0, y + 7, .4 - .16 * (y + 7))) - l2.location).to_track_quat("-Z", "Y").to_euler()
        z.location = (.40, lerp(1.2, 4.2, u), -.16 * lerp(1.2, 4.2, u))
        zi(T, t, z, (.50, -.42, 1.30 + .03 * math.sin(lt * 9), -1.6, .3), None, 1., brows=.4, yaw=.5 * math.sin(lt * 1.5), blink=9)
        cam((lerp(-.7, -.35, u), y, 1.55 - .16 * y), (0, y + 6, 1.05 - .16 * (y + 6)), 21, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_ice(S, T):
    """But this ice has taught us something. Ziad holds a small clear piece of ice against the low sun; in it a tiny golden dot wakes, opens two eyes, looks out at us."""
    M.air("eve")
    G = M.Glacier(red=True)
    z = M.ziad((-.35, 1.5, 0), .15)
    IC = K.empty("ic", (0, 0, 0))
    o = M.chunk(IC, .15, 3, K.pbr("ic2", (.42, .88, .66), .04, coat=1., alpha=.20), .95, 3)
    NB = M.Neighbour(0, (0, 0, 0), 0, .33)
    NB.E.parent = IC
    NB.E.location = (0, -.02, -.10)
    l = K.light("POINT", (0, 0, 0), 5, (1, .68, .24), .05)
    M.key(1., (0, 1.4, 1.3))

    def anim(t, lt, u):
        G.flow(lt)
        k = ease(seg(u, .0, .28))
        P = Vector((.17, .92, lerp(1.0, 1.42, k)))
        IC.location, IC.rotation_euler = P, (0, .06 * math.sin(lt * 2), .25 * math.sin(lt * 1.1))
        w = ease(seg(u, .38, .55))
        NB.act(t, (.3 * math.sin(lt * 2), 0), .4 * w)
        for e, p in NB.L:
            e.scale.z = max(.06, w)
        l.location = P + Vector((0, -.05, .14))
        l.data.energy = lerp(1, 6, w)
        q = z.matrix_world.inverted() @ (P + Vector((-.05, .06, -.20)))
        zi(T, t, z, None, (q.x, q.y, q.z, -1.2, .9), 1., brows=.4, yaw=-.18, pitch=.05, blink=lt - 2.0)
        cam((lerp(.95, .22, ease(u)), lerp(-1.4, -.55, ease(u)), lerp(1.2, 1.48, u)), (lerp(-.10, .06, u), 1.1, lerp(1.32, 1.43, u)), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_what(S, T):
    """What is it? Burghi with his whole face against the piece of ice: through it one eye is as big as a plate."""
    M.air("eve")
    G = M.Glacier(red=True)
    b = M.burghi()
    IC = M.chunk(None, .24, 8, K.pbr("icl", (.42, .88, .66), .04, coat=1., alpha=.30), .95, 4)
    EY = K.empty("ey", (0, 0, 0))
    K.prim("uv_sphere", "ey", M.CREAM(), EY, scale=(.17, .03, .18), segments=44, ring_count=26)
    PU = K.prim("uv_sphere", "ey", M.BLACK(), EY, loc=(0, -.03, 0), scale=(.085, .02, .10), segments=36, ring_count=20)
    K.prim("uv_sphere", "ey", M.CREAM(), PU, loc=(-.3, -.8, .4), scale=(.2, .3, .2), segments=16, ring_count=10)
    M.key(1.1, (0, .9, 1.1))

    def anim(t, lt, u):
        G.flow(lt)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, 0, .85, .0, look=(-.4, .1), wide=1.1, brow=-.5, tilt=.10 * s, arms=(2.0, 1.2), blink=9)
        bpy.context.view_layer.update()
        HM = bpy.data.objects["b_head"].matrix_world
        IC.location = HM @ Vector((.115, -.50, .24))
        IC.rotation_euler = (0, 0, .4 * s)
        EY.location = HM @ Vector((.115, -.40, .27))
        PU.location = (.05 * math.sin(lt * 5), -.03, .03 * math.cos(lt * 4))
        cam((lerp(-.55, .45, ease(u)), lerp(-1.4, -1.0, u), lerp(1.10, 1.28, u)), (.03, .7, 1.16), 26, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_window(S, T):
    """That living things do not always need a window. From one warm little light deep in black rock, where a neighbour knits in an armchair, the camera pulls back and up, through stone and stone and ice, out of the ground: not a window anywhere; above it all the stars, and one of them is red."""
    K.world((.014, .020, .015), 1)
    H_.gradient((0, 60, 8), (240, 70), [(0, (.10, .20, .11)), (.25, (.03, .10, .07)), (1, (.006, .020, .018))], .9)
    ST = W.Dots(420, (1, .88, .55), 2.4, "st")
    A = np.random.default_rng(3).random((420, 3))
    ST.set(np.column_stack([-60 + 120 * A[:, 0], 56 + 0 * A[:, 0], 12 + 42 * A[:, 1]]), .03 + .11 * A[:, 2] ** 4)
    MA = K.prim("uv_sphere", "mar", K.pbr("mrs", (1, .22, .04), .5, emit=(1, .20, .03), es=2.4), None, loc=(6.5, 55, 25), radius=.42, segments=30, ring_count=18)
    ly = [R.mat("ly%d" % i, c, .95, bump=1., bscale=2.5, col2=tuple(.6 * q for q in c), cscale=.8) for i, c in enumerate(((.22, .15, .06), (.42, .19, .055), (.18, .23, .10), (.34, .14, .045)))]
    for k in range(4):                                                         # the cut rock: four layers with waves
        n = 110
        v = []
        for j in range(12):
            for i in range(n):
                x = -26 + 52 * i / (n - 1)
                t_, b_ = [(-3.0 * q + 1.1 * K.fbm(x * .12, q * 3., 5, 3)) if q else -.0 for q in (k, k + 1)]
                if k == 3:
                    b_ = -26
                v.append((x, 3 + .15 * K.fbm(x, j, k, 3), lerp(t_, b_, j / 11)))
        o = K.mesh("ly", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(11) for i in range(n - 1)], ly[k], None)
    K.terrain("ic", M.ICE(), (60, 40), 150, lambda x, y: 1.6 + 1.3 * K.fbm(x * .16, y * .16, 6, 4) + .03 * max(0, y), None).location = (0, 22.9, -.2)
    n = 110
    v = []
    for j in range(8):
        for i in range(n):
            x = -26 + 52 * i / (n - 1)
            v.append((x, 2.95, lerp(-.4, 1.6 + 1.3 * K.fbm(x * .16, -20 * .16, 6, 4) - .2, j / 7)))
    K.mesh("fc", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(7) for i in range(n - 1)], M.ICE(), None)
    CV = K.empty("cv", (0, 2.9, -7.6))
    HO = K.prim("cylinder", "cv", R.mat("cvw", (.34, .16, .04), .9, bump=.6, bscale=6), CV, loc=(0, .02, 0), rot=(PI / 2, 0, 0), radius=1.0, depth=.05, vertices=80)
    K.prim("torus", "cv", ly[1], CV, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=1.05, minor_radius=.16, major_segments=80)
    K.prim("cube", "cv", M.WOOD(), CV, loc=(0, -.15, -.72), scale=(.62, .28, .03), size=2, bevel=.01)
    K.prim("cube", "cv", R.mat("arm", (.05, .27, .13), .85), CV, loc=(-.05, -.12, -.52), scale=(.30, .20, .18), size=2, bevel=.08)
    K.prim("cube", "cv", R.mat("arm", (.05, .27, .13), .85), CV, loc=(-.05, .0, -.22), scale=(.30, .08, .34), size=2, bevel=.08)
    NB = M.Neighbour(5, (0, 0, 0), .15, .95)
    NB.E.parent = CV
    NB.E.location = (-.05, -.24, -.52)
    SC = M.sheet("kn", 14, 5, lambda a, b_: (0, 0, 0), R.mat("knt", (.62, .12, .015), .95, bump=.8, bscale=40), CV)
    ND = [K.tube("nd", [(0, 0, 0), (.1, 0, 0)], .010, M.BRASS(), CV) for _ in (0, 1)]
    V.lathe("lp", [(.06, 0), (.02, .03), (.02, .30), (0, .30)], M.BRASS(), CV, n=30).location = (.45, -.12, -.69)
    K.prim("uv_sphere", "lp", K.pbr("lpg", (1, .6, .15), .3, emit=(1, .52, .11), es=2.2), CV, loc=(.45, -.12, -.32), radius=.10, segments=30, ring_count=18)
    K.light("POINT", (.45, 2.5, -7.8), 46, (1, .62, .22), .10).visible_glossy = False
    K.light("SUN", (-6, -8, 9), 2.6, (.80, 1, .66), .1, (0, 6, 0))

    def anim(t, lt, u):
        NB.act(t, (.2 * math.sin(lt), -.8), .0)
        s = math.sin(lt * 9)
        for sd, c in zip((-1, 1), ND):
            p = c.data.splines[0].bezier_points
            p[0].co, p[1].co = (-.05 + sd * .16, -.52, -.14 + .02 * s * sd), (-.05 - sd * .03, -.56, -.20)
        v = []
        for j in range(5):
            for i in range(14):
                q = i / 13
                v.append((-.13 + .16 * j / 4 + .03 * math.sin(q * 5), -.56 - .10 * math.sin(PI * min(1, q * 1.2)) + .02 * math.sin(lt * 2 + q * 5) * q, -.20 - .50 * q))
        SC.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        SC.data.update()
        k = ease(seg(u, .10, 1))
        d = lerp(2.6, 25, k ** 1.5)
        cz = lerp(-7.75, 1.4, k ** 1.5)
        cam((lerp(.35, -1.2, k), 2.9 - d, lerp(-7.6, 3.0, k ** 1.3)), (lerp(0, .6, k), 3, cz), lerp(25, 24, k), roll=lerp(.05, -.03, u))
        return {}
    return anim
