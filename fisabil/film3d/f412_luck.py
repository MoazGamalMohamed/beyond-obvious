"""FILM 4, scene 12: a fair at night. One throw.

Lines: 0 Z and the worst of it... it was luck | 1 B luck? | 2 Z it came down on the worst place. its rocks are full of oil and sulphur | 3 B is the whole Earth like that | 4 Z no. only thirteen per cent! | 5 B from the first throw... on the worst spot! |
6 Z had it fallen far away, perhaps they would have lived | 7 B and we? | 8 Z perhaps we would not have been (both look at their hands)
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import place
    from f404_charge import globe
    from f406_line import houses, warm
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_throw", "s_pop", "s_gone")
SOURCES = [(2, 2, "Scientific Reports (2017)"), (4, 4, "Scientific Reports (2017)"), (6, 6, "Scientific Reports (2017)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_throw)), dict(t0=w(1) - .3, f=live(s_candy)), dict(t0=w(2) - .3, f=live(s_yellow)), dict(t0=w(3) - .3, f=live(s_spin)), dict(t0=w(4) - .3, f=live(s_wall)),
            dict(t0=w(5) - .3, f=live(s_pop)), dict(t0=w(6) - .3, f=live(s_school)), dict(t0=w(7) - .3, f=live(s_us)), dict(t0=w(8) - .3, f=live(s_gone))]


BULB = ((1, .55, .14), (1, .12, .20), (.15, .65, 1), (.35, 1, .30))


class Fair:
    """A night fair: chains of bulbs, a big wheel with its cabins, striped tents."""

    def __init__(self, seed=1, wheel=(-3.4, 12., 4.6)):
        r = random.Random(seed)
        Q.dusk(top=(.006, .008, .05), mid=(.04, .02, .16), low=(.30, .08, .28), sun=None, k=1.)
        K.terrain("gr", K.pbr("fgr", (.11, .08, .10), .7, coat=.3, bump=.5, bscale=14, col2=(.17, .12, .12), cscale=1.5), (50, 40), 90, lambda x, y: .02 * K.fbm(x, y, 3, 3))
        self.BM = [K.pbr("blb%d" % i, c, .3, emit=c, es=4.) for i, c in enumerate(BULB)]
        pr = [K.prim("uv_sphere", "bp%d" % i, m, None, segments=14, ring_count=10) for i, m in enumerate(self.BM)]
        for o in pr:
            o.hide_render = True
        self.pr = pr
        wr = K.pbr("wir", (.05, .05, .06), .6)
        def bulb(p, i, s, par=None):
            o = bpy.data.objects.new("bu", pr[i % 4].data)
            bpy.context.scene.collection.objects.link(o)
            o.location, o.scale, o.parent = p, (s,) * 3, par
            return o
        self.bulb = bulb
        for y, z, x0, x1, sag in ((3.2, 3.7, -7, 7, .7), (5.0, 4.4, -9, 9, .9), (1.6, 3.5, -5, 5, .6)):
            n = 26
            P = [Vector((lerp(x0, x1, i / n), y, z - sag * (1 - (2 * ((i / n * 2) % 1) - 1) ** 2))) for i in range(n + 1)]
            K.tube("wr", P, .010, wr)
            for i, p in enumerate(P):
                bulb(p - Vector((0, 0, .08)), i + int(y), .060)
        self.W = W = K.empty("whl", wheel)
        st = K.pbr("whs", (.70, .72, .80), .3, .8)
        for q in (-.35, .35):
            K.prim("torus", "w0", st, W, loc=(0, q, 0), rot=(PI / 2, 0, 0), major_radius=3.6, minor_radius=.05, major_segments=80)
            for k in range(12):
                a = 2 * PI * k / 12
                K.prim("cylinder", "w1", st, W, loc=(1.8 * math.cos(a), q, 1.8 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius=.028, depth=3.6, vertices=10)
        for k in range(48):
            a = 2 * PI * k / 48
            bulb((3.6 * math.cos(a), -.42, 3.6 * math.sin(a)), k // 2, .085, W)
        self.CB = []
        for k in range(12):
            c = K.empty("cb", (0, 0, 0))
            m = K.pbr("cab%d" % (k % 4), tuple(.8 * x + .05 for x in BULB[k % 4]), .35, coat=.8)
            K.prim("uv_sphere", "c0", m, c, loc=(0, 0, -.42), scale=(.36, .30, .30), segments=30, ring_count=20)
            K.prim("cylinder", "c1", K.pbr("cbg", (1, .8, .5), .3, emit=(1, .6, .25), es=1.2), c, loc=(0, 0, -.35), radius=.34, depth=.16, vertices=30)
            self.CB.append((c, 2 * PI * k / 12))
        for x, y, c in ((3.9, 7.4, (.90, .08, .12)), (7.2, 8.2, (.08, .40, .80)), (-7.4, 7.6, (.98, .60, .05))):
            n = 16
            for k in range(n):
                a0, a1 = 2 * PI * k / n, 2 * PI * (k + 1) / n
                m = K.pbr("tn%.2f" % c[0], c, .8) if k % 2 else K.pbr("tnw", (.95, .92, .85), .8)
                K.mesh("tn", [(x, y, 3.7), (x + 1.9 * math.cos(a0), y + 1.9 * math.sin(a0), 2.0), (x + 1.9 * math.cos(a1), y + 1.9 * math.sin(a1), 2.0), (x + 1.75 * math.cos(a0), y + 1.75 * math.sin(a0), 0), (x + 1.75 * math.cos(a1), y + 1.75 * math.sin(a1), 0)], [(0, 1, 2), (1, 3, 4, 2)], m, None, smooth=False)
        self.L = [K.light("AREA", (-3, -3.6, 3.6), 330, (1, .72, .42), 1.5, (0, 0, 1.2)), K.light("AREA", (3.2, -1, 3), 230, (.95, .25, .60), 1.5, (0, 0, 1.2)), K.light("AREA", (-2, 3.5, 3.5), 260, (.25, .55, 1), 1.5, (0, 0, 1.2))]

    def move(self, t):
        a = t * .22
        self.W.rotation_euler.y = -a
        for c, p in self.CB:
            q = p + a
            c.location = self.W.location + Vector((3.6 * math.cos(q), 0, 3.6 * math.sin(q)))
            c.rotation_euler.y = .10 * math.sin(t * 1.3 + p)


def dart(col=(.95, .10, .08), s=1.):
    """Points to -z."""
    D = K.empty("dart")
    D.scale = (s,) * 3
    K.prim("cone", "d0", K.pbr("dt0", (.85, .87, .92), .12, 1.), D, loc=(0, 0, .05), rot=(PI, 0, 0), radius1=.010, radius2=.001, depth=.10, vertices=16)
    K.prim("cylinder", "d1", K.pbr("dt1", (1, .64, .16), .25, 1., bump=.6, bscale=90), D, loc=(0, 0, .18), radius=.022, depth=.17, vertices=28, bevel=.006)
    K.prim("cylinder", "d2", K.pbr("dt2", (.05, .05, .06), .4), D, loc=(0, 0, .32), radius=.010, depth=.13, vertices=16)
    m = K.pbr("dt3", col, .4, coat=.6)
    for k in range(4):
        a = PI / 2 * k
        c, s_ = math.cos(a), math.sin(a)
        K.mesh("d3", [(.008 * c, .008 * s_, .36), (.075 * c, .075 * s_, .42), (.075 * c, .075 * s_, .53), (.008 * c, .008 * s_, .55)], [(0, 1, 2, 3)], m, D, smooth=False)
    return D


def globe_stand(loc=(0, 0, 0), r=.62):
    E = K.empty("gst", loc)
    G = globe(E, r)
    G.location = (0, 0, 1.42)
    wd, br = K.pbr("gsw", (.40, .15, .05), .35, coat=.8, bump=.3, bscale=9), K.pbr("gsb", (1, .64, .18), .2, 1.)
    K.prim("torus", "s0", br, E, loc=(0, 0, 1.42), rot=(PI / 2, 0, 0), major_radius=r * 1.16, minor_radius=.022, major_segments=90)
    K.prim("cylinder", "s1", wd, E, loc=(0, 0, .40), radius=.055, depth=.62, vertices=32)
    K.prim("cylinder", "s2", wd, E, loc=(0, 0, .05), radius=.34, depth=.09, vertices=60, bevel=.025)
    K.prim("uv_sphere", "s3", br, E, loc=(0, 0, .70), scale=(.09, .09, .07), segments=30, ring_count=20)
    return E, G


def s_throw(S, T):
    """Step up, step up! One Earth, one throw."""
    F = Fair(1)
    E, G = globe_stand((1.15, .35, 0))
    z = Q.ziad((-.75, -.15, 0), .85)
    D = dart()
    k1 = T.w(0, 1) - T.w(0) + .55 + T.w(0) * 0
    k1 = max(k1, T.we(0) - .55)

    def anim(t, lt, u):
        F.move(t)
        G.rotation_euler = (.2, 0, lt * 2.2 if lt < k1 + .22 else (k1 + .22) * 2.2 + .5 * (1 - math.exp(-4 * (lt - k1 - .22))))
        w = ease(seg(lt, k1 - .7, k1 - .15))
        q = ease(seg(lt, k1 - .15, k1 + .02))
        A = ((.30, -.26, 1.50, .2, .7), HANG[1])
        B_ = ((.34, .10, 1.74, .2, .6), HANG[1])
        C_ = ((.26, -.52, 1.52, .1, .5), HANG[1])
        if q > 0:
            hands(z, B_, C_, q)
        else:
            hands(z, A, B_, w)
        K.face(z, brows=lerp(.1, -.2, w), lids=-.25 * w, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .05, w), pitch=0, blink=lt - .8)
        a, b = Vector((-.17, -.32, 1.56)), Vector((.66, -.08, 1.50))
        f = seg(lt, k1, k1 + .22)
        if f <= 0:
            p = Vector((lerp(-.34, -.58, w), lerp(-.12, .15, w), lerp(1.55, 1.80, w)))
            p = p.lerp(a, q)
        else:
            p = a.lerp(b, f)
        D.location = p + Vector((0, 0, .10 * math.sin(PI * f)))
        d = (b - a).normalized() + Vector((0, 0, .5 * math.cos(PI * f) * (0 < f < 1)))
        D.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        k = ease(seg(lt, k1 - .3, k1 + .5))
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.55, u)), (lerp(-.25, .35, k), .1, 1.42), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_candy(S, T):
    """The pink cloud was going to be his."""
    F = Fair(2, (3.6, 12, 4.4))
    b = Q.burghi(True)
    A = K.empty("cnd")
    K.prim("cone", "c0", K.pbr("cnc", (.96, .94, .88), .7), A, loc=(0, 0, -.16), rot=(PI, 0, 0), radius1=.045, radius2=.008, depth=.34, vertices=28)
    m = K.pbr("cny", (1, .30, .52), .95, bump=1., bscale=30, sss=.5, col2=(1, .55, .70), cscale=5)
    o = K.prim("ico_sphere", "c1", m, A, loc=(0, 0, .15), scale=(.22, .22, .24), subdivisions=6)
    for w in o.data.vertices:
        w.co *= 1 + .30 * K.fbm(w.co.x * 2.6, w.co.y * 2.6, w.co.z * 2.6, 6)

    def anim(t, lt, u):
        F.move(t)
        k = seg(lt, .28, .42)
        place(b, -.12, 0, 0, .10)
        C.act(t, T.amp(t, "B"), look=(.1, .1), wide=.9 * k, brow=lerp(.4, 1, k), tilt=.12 * k, arms=(.4, 1.8), blink=lt - .8)
        A.location, A.rotation_euler = (.30, -.46, 1.22), (0, .12 + .5 * ease(seg(lt, .5, .9)), lt)
        cam((lerp(.8, -.15, ease(u)), lerp(-2.0, -1.7, u), lerp(1.1, 1.35, u)), (.06, 0, 1.24), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_yellow(S, T):
    """Under that spot: a cave of yellow crystals, and black oil. Then the light comes in."""
    K.world((.05, .03, .02), .6)
    r = random.Random(5)
    rk = K.pbr("cvr", (.10, .07, .06), .9, bump=1., bscale=6, col2=(.18, .12, .09), cscale=2)
    n, m = 90, 70
    v = []
    for j in range(m + 1):
        for i in range(n):
            a = 2 * PI * i / n
            y = -4 + 16 * j / m
            q = 2.0 + .7 * K.fbm(math.cos(a) * 1.2, math.sin(a) * 1.2, y * .4, 5)
            v.append((q * 1.25 * math.cos(a), y, q * .85 * math.sin(a) + .9))
    K.mesh("cv", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)], rk, None, smooth=False)
    ym = [K.pbr("sul%d" % i, c, .12, coat=1., sss=.4, emit=c, es=.10) for i, c in enumerate(((1, .72, .02), (1, .86, .10), (.95, .55, .01)))]
    for i in range(150):
        a, y = r.uniform(0, 2 * PI), r.uniform(-1.5, 10)
        if math.sin(a) < -.75:
            continue
        q = 2.0 + .7 * K.fbm(math.cos(a) * 1.2, math.sin(a) * 1.2, y * .4, 5)
        p = Vector((q * 1.25 * math.cos(a), y, q * .85 * math.sin(a) + .9))
        for k in range(r.randrange(2, 5)):
            d = (Vector((0, y, .9)) - p).normalized() + Vector((r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(-.5, .5)))
            s = r.uniform(.20, .62)
            o = K.prim("cone", "sx", ym[r.randrange(3)], None, loc=p + d * s * .3, radius1=s * .30, radius2=.0, depth=s * 1.6, vertices=5)
            o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    ol = K.terrain("oil", K.pbr("oil", (.004, .003, .004), .03, coat=1., bump=.3, bscale=1.6), (6, 18), 100, lambda x, y: .02 * K.fbm(x * 1.5, y * 1.5, 2, 3))
    ol.location = (0, 4, -.38)
    BB = [(K.prim("uv_sphere", "ob", K.pbr("oil", (.004, .003, .004), .03, coat=1.), None, segments=24, ring_count=16), r.uniform(-1.4, 1.4), r.uniform(-1, 6), r.uniform(0, 1), r.uniform(.06, .16)) for _ in range(14)]
    La = K.light("AREA", (-.8, -2.6, 2.2), 300, (1, .82, .55), .8, (0, 3, .5))
    Lb = K.light("POINT", (.3, 9.5, 1.5), 60, (1, .30, .05), .5)
    K.light("POINT", (.4, 1.2, 1.7), 90, (1, .85, .5), .3)
    K.light("POINT", (.6, 4, 1.7), 220, (1, .85, .5), .3)

    def anim(t, lt, u):
        for o, x, y, a, s in BB:
            q = (lt * .7 + a) % 1
            o.location = (x, y, -.42 + .06 * q)
            k = s * math.sin(PI * q) + 1e-3
            o.scale = (k, k, k * .8)
        k = seg(u, .70, 1.) ** 2
        Lb.data.energy = 60 + 5200 * k
        Lb.location.y = lerp(9.5, 5.5, k)
        y = lerp(-2.3, 1.5, ease(u))
        cam((lerp(-.7, .5, u), y, lerp(.55, .80, u)), (lerp(.5, -.2, u), y + 3.5, lerp(.95, .62, u)), 23, roll=lerp(-.22, .16, u))
        return {}
    return anim


def s_spin(S, T):
    """He turns the ball and looks for more red marks."""
    F = Fair(4, (-3.8, 12, 4.4))
    E, G = globe_stand((.55, .10, .0), .66)
    b = Q.burghi(True)
    D = dart(s=.85)
    D.parent = G
    d = Vector((-.55, -.72, .42)).normalized()
    D.location = d * .66
    D.rotation_euler = d.to_track_quat("Z", "Y").to_euler()

    def anim(t, lt, u):
        F.move(t)
        q = .5 + .5 * math.sin(lt * 5)
        place(b, -.66, -.10, .0, .75)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=.35, brow=.6, yaw=-.1, arms=(.4, 1.55 + .35 * q), tilt=.10 * math.sin(lt * 2.5), blink=lt - .7)
        G.rotation_euler = (.12, 0, -.2 + lt * 1.9)
        cam((lerp(1.2, -.1, ease(u)), lerp(-2.7, -2.9, u), lerp(1.7, 1.4, u)), (-.02, 0, 1.30), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


BAD = {3, 11, 18, 27, 34, 42, 47, 56, 63, 71, 78, 85, 94}                             # thirteen of a hundred


def balloons(pop=None):
    """A wall of a hundred balloons, thirteen of them red."""
    bd = K.pbr("bwl", (.06, .05, .16), .8, bump=.2, bscale=30)
    K.prim("cube", "wall", bd, None, loc=(0, .42, 1.75), scale=(2.25, .05, 1.72), bevel=.03, size=2)
    bl = [K.pbr("bl%d" % i, c, .16, coat=1., sss=.35) for i, c in enumerate(((.02, .30, .75), (.03, .42, .80), (.02, .22, .62)))]
    rd = K.pbr("blr", (.92, .02, .04), .14, coat=1., sss=.3, emit=(1, .02, .02), es=.35)
    pr = {}
    for k, m in list(enumerate(bl)) + [("r", rd)]:
        o = K.prim("uv_sphere", "ba%s" % k, m, None, segments=40, ring_count=28)
        for w in o.data.vertices:                                                     # a balloon: narrower below, with a knot
            z = w.co.z
            f = 1 - .16 * max(0, -z) ** 1.5
            w.co.x *= f
            w.co.y *= f
            if z < -.97:
                w.co.z -= .16
        o.hide_render = True
        pr[k] = o
    O = []
    for i in range(100):
        x, z = -1.94 + .431 * (i % 10), .36 + .335 * (i // 10) * .92
        o = bpy.data.objects.new("bb", pr["r" if i in BAD else i % 3].data)
        bpy.context.scene.collection.objects.link(o)
        o.location = (x, .22, z)
        O.append((o, i in BAD, i))
    return O


def s_wall(S, T):
    """A hundred balloons. Count the red ones."""
    F = Fair(5, (4.6, 13, 5.2))
    O = balloons()
    z = Q.ziad((1.55, -.95, 0), -.75)
    k1 = T.w(4, 1) - T.w(4) + .2

    def anim(t, lt, u):
        F.move(t)
        n = 0
        for o, bad, i in O:
            q = 0
            if bad:
                a = max(0, lt - k1 - .055 * n)
                q = .32 * math.exp(-4 * a) * math.cos(16 * a) * (a > 0) + .20 * seg(a, 0, .25)
                n += 1
            s = .175 * (1 + q)
            o.scale = (s, s * .9, s * 1.05)
            o.location.y = .20 - .16 * (q > .02) * (.6 + q)
            o.rotation_euler = (0, .05 * math.sin(lt * 2 + i), 0)
        hands(z, HANG, (HANG[0], (-.52, -.12, 1.52, .6, .2)), ease(seg(lt, .1, .45)))
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.45, -.15, ease(seg(lt, .1, .5))), pitch=0, blink=lt - .7)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.6, -4.6, u), lerp(1.2, 1.8, u)), (.10, 0, 1.68), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_pop(S, T):
    """The dart takes its time. It has one chance in eight, and it is very happy."""
    F = Fair(6, (4.6, 13, 5.2))
    O = balloons()
    tgt = [o for o, bad, i in O if i == 56][0]
    b = Q.burghi(True)
    D = dart((1, .78, .08), 1.25)
    r = random.Random(3)
    pm = K.pbr("rub", (.92, .02, .04), .3, coat=.6)
    PC = []
    for _ in range(22):
        o = K.prim("ico_sphere", "rb", pm, None, subdivisions=1, radius=r.uniform(.02, .05))
        o.scale = (1, .2, r.uniform(.6, 1.6))
        PC.append((o, r.uniform(0, 6.28), r.uniform(.5, 1.3), r.uniform(-1, 1)))
    k1 = T.w(5, len(T.lines[5]["words"]) - 2) - T.w(5) + .2
    p1 = tgt.location + Vector((0, -.17, 0))
    p0 = p1 + Vector((-1.35, -3.0, -.12))

    def anim(t, lt, u):
        F.move(t)
        a = max(0, lt - k1)
        for o, bad, i in O:
            q = .10 * bad + .06 * math.exp(-4 * a) * math.sin(24 * a + i) * (a > 0)
            s = .175 * (1 + q)
            o.scale = (s, s * .9, s * 1.05)
            o.location.y = .20 - .10 * bad
        tgt.scale = (1e-4,) * 3 if a > 0 else tgt.scale
        k = seg(lt, 0, k1)
        e = lerp(k, ease(k), .4)
        d = (p1 - p0).normalized()
        D.location = p0.lerp(p1, e) + d * .22 * seg(a, 0, .05) + Vector((0, 0, .14 * math.sin(PI * e)))
        D.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        D.rotation_euler.rotate_axis("Z", lt * 4)
        for o, q, s, j in PC:
            h = min(a, 1.5)
            o.location = p1 + Vector((1.3 * s * h * math.cos(q), -1.0 * s * h, 1.3 * s * h * math.sin(q) - 2.2 * h * h))
            o.rotation_euler = (h * 9 * j, h * 7, q)
            v = 1 if a > 0 else 1e-3
            o.scale = (v, .2 * v, 1.2 * v)
        place(b, p0.x - .55, p0.y + .55, 0, 2.2)
        C.act(t, T.amp(t, "B"), look=(0, 0), arms=(.4, 1.6), blink=9)
        f = lerp(.62, .34, ease(seg(lt, 0, k1)))
        c = D.location - d * f * 1.7 + Vector((lerp(.45, .75, u), 0, lerp(.20, .34, u)))
        g = D.location.lerp(p1, .45)
        cam(tuple(c), tuple(g), 26, roll=lerp(-.16, .10, u))
        return {}
    return anim


def s_school(S, T):
    """The Monday that did not happen: the children on their way to school."""
    Q.dusk(top=(.04, .26, .62), mid=(.24, .60, .80), low=(1., .88, .66), sun=(.5, 1, .36))
    rd = K.pbr("asp", (.10, .10, .12), .85, bump=.5, bscale=40)
    K.prim("cube", "road", rd, None, loc=(0, 0, -.05), scale=(12, 2.2, .05), size=2)
    wh = K.pbr("zbr", (.95, .95, .92), .8, bump=.2, bscale=40)
    for i in range(-4, 5):
        K.prim("cube", "zb", wh, None, loc=(i * .62, 0, .003), scale=(.17, 1.7, .004), size=2)
    sw = K.pbr("sdw", (.66, .62, .56), .85, bump=.4, bscale=20)
    K.prim("cube", "sw", sw, None, loc=(0, 6.8, .03), scale=(12, 4.6, .08), bevel=.03, size=2)
    H = [houses((x, 7.4, .10), 4.6) for x in (-6.0, 0.2, 6.4)]
    TL = K.empty("tl", (2.55, 2.15, .10))
    bk = K.pbr("tlk", (.03, .035, .04), .4, coat=.6)
    K.prim("cylinder", "t0", bk, TL, loc=(0, 0, 1.2), radius=.05, depth=2.4, vertices=24)
    K.prim("cube", "t1", bk, TL, loc=(0, -.05, 2.55), scale=(.17, .12, .40), bevel=.04, size=2)
    for z, c, e in ((2.80, (.35, .02, .02), 0), (2.55, (.35, .22, .02), 0), (2.30, (.05, 1, .20), 3.5)):
        K.prim("uv_sphere", "t2", K.pbr("tl%.1f" % z, c, .2, emit=c if e else None, es=e), TL, loc=(0, -.16, z), scale=(.10, .05, .10), segments=30, ring_count=20)
    M, em = Q.trike((2.35, .55, 0), 1.25, .95)
    hb = K.pbr("hbg", (.85, .10, .35), .35, coat=.8)
    KD = []
    for i, c in enumerate(((.95, .15, .10), (.05, .45, .85), (.98, .68, .05), (.10, .62, .30))):
        R, e = Q.baby((0, 0, 0), 0, 1.0)
        R.rotation_euler.z = 1.25
        bg = K.pbr("bg%d" % i, c, .5, coat=.3)
        K.prim("cube", "g0", bg, R, loc=(0, .34, .52), scale=(.17, .09, .19), bevel=.06, size=2)
        K.prim("cube", "g1", K.pbr("bgp", (.98, .95, .88), .6), R, loc=(0, .435, .46), scale=(.11, .015, .075), bevel=.012, size=2)
        for q in (-1, 1):
            K.tube("g2", [(q * .13, .28, .70), (q * .17, .02, .76), (q * .17, -.14, .56), (q * .15, .24, .38)], .022, bg, R)
        KD.append((R, e, i))
    J = Q.Rex()
    J.R.location, J.R.scale, J.R.rotation_euler.z = (-3.0, 3.6, 3.42), (1.,) * 3, .55
    K.light("SUN", (0, 0, 0), 3.0, (1, .92, .78), .03, (.45, .7, -.70))
    K.light("AREA", (-3, -5, 4), 420, (1, .94, .86), 3., (0, 0, 1))

    def anim(t, lt, u):
        x0 = lerp(-.4, .75, u)
        M.location.x = x0 + 1.35
        M.location.z = .03 * abs(math.sin(lt * 4))
        for R, e, i in KD:
            R.location = (x0 - .30 - .72 * i, .35 - .10 * (i % 2), .075 * abs(math.sin(lt * 7 + i * 1.3)))
            R.rotation_euler = (0, .09 * math.sin(lt * 7 + i * 1.3), 1.25 - .8 * (i == 2) * math.sin(PI * seg(u, .3, .8)))
        J.pose(t, look=(.5, -.6), lids=.25, coo=.3 * max(0, math.sin(lt * 2)), pitch=.18, yaw=.1, arms=(.5, .8), blink=lt - 1.2)
        cam((lerp(-1.8, .4, ease(u)), lerp(-4.7, -5.4, u), lerp(1.1, 1.8, u)), (.05, .6, lerp(1.35, 1.55, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def pairlook(F, S, T):
    b = Q.burghi(True)
    z = Q.ziad((.48, 0, 0), -.20)
    return b, z


def s_us(S, T):
    F = Fair(8, (-3.0, 12, 4.8))
    b, z = pairlook(F, S, T)

    def anim(t, lt, u):
        F.move(t)
        place(b, -.45, -.05, 0, .25)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.4, brow=lerp(.5, .9, u), yaw=.15, tilt=.06, arms=(.3, .3), blink=lt - .8)
        hands(z, HANG)
        K.face(z, brows=.2, lids=0, jaw=0, yaw=lerp(.05, -.30, ease(seg(lt, .4, .8))), pitch=0, blink=lt - .5)
        cam((lerp(-.9, .15, ease(u)), lerp(-3.1, -2.7, u), lerp(1.2, 1.4, u)), (.04, 0, 1.32), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_gone(S, T):
    """The lights blink. For one breath there is nobody there."""
    F = Fair(8, (-3.0, 12, 4.8))
    b, z = pairlook(F, S, T)
    who = [z] + list(z.children_recursive) + [o for o in bpy.context.scene.objects if o.name.startswith("b_") or (o.parent and o.parent.name.startswith("b_"))]
    who += list(b.children_recursive) + [bpy.data.objects["wheel"]] + [o for o in bpy.context.scene.objects if o.parent and o.parent == bpy.data.objects["wheel"].parent]
    who += [o for p in list(who) for o in p.children_recursive]
    who = [o for o in {o.name: o for o in who}.values() if o.type not in ("EMPTY", "ARMATURE") and not o.hide_render]
    e0 = [l.data.energy for l in F.L]
    en = T.we(8) - T.w(8) + .3
    nd = [m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"] for m in F.BM]
    dome = bpy.data.objects.get("dome")

    def anim(t, lt, u):
        F.move(t)
        a, c = en + .30, en + .85
        off = (a - .10 < lt < a) or (c < lt < c + .10)
        gone = a <= lt <= c
        for o in who:
            o.hide_render = gone
        for l, e in zip(F.L, e0):
            l.data.energy = e * (.02 if off else 1)
        for n in nd:
            n.default_value = .05 if off else 4.
        k = ease(seg(lt, .5, 1.1))
        place(b, -.45, -.05, 0, .15)
        C.act(t, 0, look=(lerp(.5, .1, k), lerp(.2, -.8, k)), wide=.5, brow=.6, nod=.20 * k, arms=(.4 + 1.1 * k, .4 + 1.1 * k), blink=lt - .3)
        hands(z, HANG, ((.17, -.40, 1.20, .3, .5), (-.17, -.40, 1.20, .3, .5)), k)
        z.pose.bones["FK-Head"].rotation_euler.x = 0
        K.face(z, brows=.3, lids=-.1, jaw=T.amp(t, "Z"), yaw=lerp(-.25, 0, k), pitch=.24 * k, blink=lt - .9)
        cam((lerp(.6, .05, ease(u)), lerp(-3.0, -2.6, u), lerp(1.55, 1.42, u)), (.04, 0, 1.28), 28, roll=lerp(.05, -.02, u))
        return {}
    return anim
