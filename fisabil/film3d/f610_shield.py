"""FILM 6, scene 10: the shield nobody sees. The elephant hits it, the whole planet rings like a bell, and the writer has a name.

Lines: 0 Z the tissue exists. and it is around us now | 1 B where? I can't see it! | 2 Z the Earth has a shield that is not seen. of magnetism | 3 B who put it there? | 4 Z the heart of the Earth. iron that melts and turns   (BONG) | 5 B it held! the shield held! |
6 Z it held... but it trembled | 7 Z and when magnetism trembles, electricity is born in the wires! | 8 B so... the writer is the Sun! | 9 Z the Sun struck the bell. and the wires heard | 10 B take down the picture of the pigeon! she is innocent!
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f601_key import desk, key, sparks, tap
    from f603_wanted import poster, wall
    from f606_chase import globe
    from f608_race import Elephant, lights, space, sun
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_bong",)
SOURCES = [(2, 2, "NASA Space Place"), (4, 4, "NASA"), (6, 6, "NOAA NESDIS"), (7, 7, "NOAA SWPC"), (9, 9, "NOAA SWPC")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_around)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_shield)), dict(t0=w(3) - .3, f=live(s_who)), dict(t0=w(4) - .3, f=live(s_core)), dict(t0=T.we(4) + .3, f=live(s_bong)),
            dict(t0=w(5) - .3, f=live(s_held)), dict(t0=w(6) - .3, f=live(s_wobble)), dict(t0=w(7) - .3, f=live(s_born)), dict(t0=w(8) - .3, f=live(s_writer)), dict(t0=w(9) - .3, f=live(s_bell)), dict(t0=w(10) - .3, f=live(s_free))]


class Field:
    """The lines of the Earth's magnet, squeezed on the side of the Sun and drawn out on the other. The Sun is at -x."""

    def __init__(self, r=1., nl=7, nm=9, rad=.010, col=(.10, .45, 1), es=1.5, seed=0):
        self.r, self.n, self.L = r, 46, []
        m = K.pbr("fld%d" % seed, col, .4, emit=col, es=es)
        m2 = K.pbr("fle%d" % seed, (.35, .15, 1), .4, emit=(.35, .15, 1), es=es)
        self.m = (m, m2)
        for a in range(nm):
            for s in range(nl):
                o = K.mesh("fl", [(0, 0, 0)] * (self.n * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(self.n - 1) for q in range(6)], m if s % 2 else m2)
                o.visible_shadow = False
                self.L.append((o, 2 * PI * a / nm, 1.35 + .52 * s))
        self.rad = rad

    def move(self, t, c=(0, 0, 0), k=1., hit=0., shake=0., press=.35):
        """k = how much of it is there; hit pushes in the day side; shake makes it ring."""
        c = Vector(c)
        for o, a, L in self.L:
            co = []
            pts = []
            for j in range(self.n):
                th = lerp(.0, PI, j / (self.n - 1))
                lm = lerp(math.asin(min(1, math.sqrt(1 / L))), PI - math.asin(min(1, math.sqrt(1 / L))), j / (self.n - 1))
                R = L * math.sin(lm) ** 2
                x, y, z = R * math.sin(lm) * math.cos(a), R * math.sin(lm) * math.sin(a), R * math.cos(lm)
                w = max(0, R - 1)
                if x < 0:
                    x *= 1 - (press + hit) * min(1, w / 2.2)
                else:
                    x *= 1 + .55 * min(1.6, w / 2)
                g = shake * .07 * w * math.sin(t * 31 - w * 5 + a * 2)
                pts.append(c + Vector((x * (1 + g), y * (1 + g), z * (1 + g * .6))) * self.r)
            for j, p in enumerate(pts):
                d = (pts[min(self.n - 1, j + 1)] - pts[max(0, j - 1)]).normalized()
                e1 = d.cross(Vector((.3, 1, .2))).normalized()
                e2 = d.cross(e1)
                q0 = self.rad * k * (1 + .5 * math.sin(t * 5 + j * .4 + a)) + 1e-5
                for q in range(6):
                    b = PI / 3 * q
                    co += tuple(p + (e1 * math.cos(b) + e2 * math.sin(b)) * q0)
            o.data.vertices.foreach_set("co", co)
            o.data.update()


def s_around(S, T):
    """Over the hill, over the wires, over them both: fine blue arches that nobody notices. Ziad draws one with his hand."""
    A = W.night(1., W.RED, (0, 0, 1.4), seed=101.)
    h = W.desert(101)
    L = W.Line((3.0, 3.0, 0), (-8, 20, 0), 6, 2.8, h)
    W.cactus((-3.0, 4.2, h(-3, 4.2)), 1.1, 5, (.1, .2, .4))
    z, b = W.ziad((-.45, .0, 0), .10), W.burghi()
    N = 60
    m = K.pbr("fld9", (.10, .50, 1), .4, emit=(.08, .42, 1), es=2.2)
    AR = [K.mesh("ar", [(0, 0, 0)] * (N * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(N - 1) for q in range(6)], m) for _ in range(7)]

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        g = ease(seg(lt, .5, max(1.6, T.we(0) - .5)))
        for i, o in enumerate(AR):
            co = []
            R = 2.6 + .75 * i
            for j in range(N):
                q = min(j / (N - 1), g)
                a = PI * (1 - q)
                p = Vector((R * 1.25 * math.cos(a), 1.2 + 1.1 * i, R * .82 * math.sin(a) * (1 + .02 * math.sin(t * 3 + i)) - .1))
                r = .012 * (1 + .6 * math.sin(t * 6 - j * .3 + i))
                for s in range(6):
                    b_ = PI / 3 * s
                    co += (p.x + r * math.cos(a) * math.cos(b_), p.y + r * math.sin(b_), p.z + r * math.sin(a) * math.cos(b_))
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        a = lerp(2.5, .5, g)
        hands(z, HANG, ((lerp(.34, .52, g), -.36, 1.15 + .95 * math.sin(PI * min(1, g * .9)), -.2, .2), (-.36, -.36, 1.10, .2, .6)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.3, .3, g), pitch=-.10, blink=lt - .9)
        S3.wear(z)
        place(b, .62, -.10, 0, -.35)
        C.act(t, 0, look=(-.6, .1), wide=.5, brow=-.2, arms=(.5, .5), tilt=.06, blink=lt - 1.2)
        cam((lerp(1.2, -.1, ease(u)), lerp(-3.0, -4.6, ease(u)), lerp(1.2, 1.0, u)), (0, .3, lerp(1.3, 1.85, ease(u))), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """He looks under a stone, into a bucket and under his own cap. A lizard points up."""
    A = W.night(1.1, W.RED, (0, 0, 1.), seed=102.)
    W.desert(102, flat=14)
    W.cactus((2.4, 3.2, 0), 1., 3)
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    for o in list(HD.children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True
    CP = W.cap(None)
    CP.scale = (.95,) * 3
    ro = K.pbr("rck", (.24, .09, .09), .95, bump=1., bscale=5)
    ST = K.prim("ico_sphere", "st", ro, None, scale=(.34, .26, .22), subdivisions=6)
    for v in ST.data.vertices:
        v.co *= 1 + .2 * K.fbm(v.co.x * 2, v.co.y * 2, v.co.z * 2, 3)
    gm = K.pbr("liz", (.15, .60, .12), .5, coat=.4, bump=.3, bscale=30)                       # the lizard
    LZ = K.empty("lz", (.85, -.10, .06))
    K.tube("l", [(-.26, 0, -.03), (-.12, 0, 0), (0, 0, .02), (.10, 0, .04)], .040, gm, LZ, taper=(.15, .9, 1.2, .8))
    K.prim("ico_sphere", "l", gm, LZ, loc=(.16, 0, .06), scale=(.068, .048, .042), subdivisions=4)
    for x in (-.07, .07):
        for q in (-1, 1):
            K.tube("l", [(x, q * .03, .0), (x + .02, q * .09, -.01), (x + .03, q * .11, -.055)], .013, gm, LZ)
    AM = K.empty("am", (.09, -.05, .04), LZ)
    K.tube("l", [(0, 0, 0), (.02, -.02, .10), (.01, -.02, .20)], .014, gm, AM)
    for q in (-1, 0, 1):                                                                 # three fingers, the middle one no longer than the others
        K.tube("l", [(.01, -.02, .19), (.01 + q * .035, -.022, .225 - .008 * abs(q))], .009, gm, AM)
    e = Z5.eyes(LZ, .020, .026, -.052, .09)
    LZ.scale = (1.7,) * 3

    def anim(t, lt, u):
        A.move(t)
        q = (lt / 1.0) % 2
        a = ease(seg(lt, .05, .35)) * (1 - ease(seg(lt, .8, 1.1)))
        ST.location, ST.rotation_euler = (-.05 - .1 * a, -.50, .16 + .55 * a), (0, .5 * a, 0)
        k = ease(seg(lt, 1.0, 1.3))
        place(b, -.35, .05, 0, lerp(.35, -.1, k))
        b.rotation_euler.x = .22 * a
        C.act(t, T.amp(t, "B"), look=(.4 * (1 - k), lerp(-.9, .7, k)), wide=.7, brow=-.3, nod=.25 * a - .1 * k, tilt=.10 * math.sin(lt * 4), arms=(1.3 + .4 * a, 2.0 + .5 * k), blink=lt - 1.5)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[n].matrix_world.translation.copy() for n in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        CP.location, CP.rotation_euler = h + Vector((0, -.04, .03)), (.5 + .3 * math.sin(lt * 9), .4, .2)
        AM.rotation_euler = (.10 * math.sin(lt * 12), .12 * math.sin(lt * 12), 0)
        Z5.look(e, -.6, .1, .020, lt - 1.0, .1)
        cam((lerp(1.6, .0, ease(u)), lerp(-2.0, -2.9, u), lerp(.55, 1.05, u)), (lerp(.2, .05, u), 0, lerp(.72, .95, u)), 28, roll=lerp(.11, -.07, u))
        return {}
    return anim


def s_shield(S, T):
    """Lights out, X-ray on: the Earth inside a blue onion of lines, pressed flat on the side of the Sun."""
    space(103)
    E, f = sun((-15.5, 14, 1.0), 4.4)
    G = globe((0, 0, 0), .86)
    F = Field(.86, 6, 9, .011)
    K.light("AREA", (-4.5, -2.4, 1.8), 330, (1, .74, .42), 1.6, (0, 0, 0))
    K.light("AREA", (4, -1.5, 2), 170, (.25, .40, 1), 1.8, (0, 0, 0))
    WN = [(K.prim("ico_sphere", "wn", K.pbr("wnd", (1, .55, .15), .4, emit=(1, .42, .06), es=3.), None, subdivisions=2, radius=.028), random.Random(i).uniform(-2.2, 2.2), random.Random(i + 99).uniform(-1.6, .6), random.Random(i + 7).random()) for i in range(80)]

    def anim(t, lt, u):
        f(t)
        k = ease(seg(lt, .1, 1.3))
        G.rotation_euler = (.3, 0, .3 * lt)
        F.move(t, (0, 0, 0), k, 0, 0)
        for o, z, y, p in WN:                                                         # the wind of the Sun goes round it
            q = (lt * .30 + p) % 1
            x = lerp(-5.5, 6.0, q)
            b = 1.9 * math.exp(-((x + .7) / 1.5) ** 2) if x < -.7 else 1.9 + .28 * (x + .7) ** .7
            zz = z + math.copysign(max(0, b - abs(z)) * min(1, k), z)
            o.location = (x, y, zz)
        cam((lerp(-2.6, 1.6, ease(u)), lerp(-5.4, -7.6, ease(u)), lerp(.6, 1.8, u)), (.35, 0, 0), 27, roll=lerp(-.14, .08, u))
        return {}
    return anim


def s_who(S, T):
    """Burghi on a step ladder, on a very small planet, knocks at a sky of glass. It answers: tock tock."""
    space(104)
    lights((0, 0, 1.2), 1.4)
    G = globe((0, .1, -2.0), 2.0)
    G.rotation_euler = (.4, .3, 1.0)
    gl = K.pbr("dgl", (.25, .60, 1), .03, coat=1., alpha=.16, emit=(.08, .35, 1), es=.18)
    o = K.prim("uv_sphere", "gd", gl, None, loc=(0, .1, -2.0), segments=120, ring_count=70, radius=4.10)
    o.visible_shadow = False
    RG = [K.prim("torus", "rg", K.pbr("rgg", (.2, .8, 1), .4, emit=(.10, .55, 1), es=1.8), None, major_radius=1, minor_radius=.012, major_segments=90, minor_segments=8) for _ in range(4)]
    b = W.burghi()
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for q in (-1, 1):
        K.tube("ld", [(-.12 + q * .26, .16, -.02), (-.12 + q * .18, .10, .52)], .022, wd)
        K.tube("ld", [(-.12 + q * .26, .52, -.04), (-.12 + q * .18, .14, .52)], .022, wd)
    for z in (.16, .33, .50):
        K.prim("cube", "ld", wd, None, loc=(-.12, .14, z), scale=(.24, .06, .015), bevel=.006, size=2)

    def anim(t, lt, u):
        kn = max(0, math.sin(lt * 11)) ** 3 * (lt % 1.6 < .9)
        place(b, -.12, .10, .52, .05)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 2), .8 if lt < 1.1 else -.1), wide=.7, brow=-.3, nod=-.15 if lt < 1.1 else 0, tilt=.10 * math.sin(lt * 3), arms=(.7, 2.65 + .25 * kn), blink=lt - 1.2)
        for i, r in enumerate(RG):
            q = (lt * 1.5 + i / 4) % 1
            r.location, r.scale = (.30, -.25, 2.07 - .02 * q), (.05 + 1.0 * q,) * 3
            r.hide_render = q > .75
        cam((lerp(-1.6, .6, ease(u)), lerp(-3.0, -4.1, u), lerp(.7, 1.3, u)), (.0, 0, lerp(1.35, 1.25, u)), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_core(S, T):
    """The planet opens like a fruit: rind, orange flesh, and in the middle a heart of liquid iron that turns and beats."""
    space(105)
    n, m = 96, 60
    HF = K.empty("hf")
    rs = ((1.6, (.015, .14, .42), 0, .3), (1.55, (.35, .12, .05), .0, .8), (1.42, (.60, .10, .03), .25, .7), (.86, (1, .34, .04), .9, .5))

    def cut(r, mat, a0=.62, a1=2 * PI - .62):
        """A ball with a slice taken out (the slice looks at -y)."""
        v = [(r * math.sin(PI * j / m) * math.sin(lerp(a0, a1, i / n)), -r * math.sin(PI * j / m) * math.cos(lerp(a0, a1, i / n)), r * math.cos(PI * j / m)) for j in range(m + 1) for i in range(n + 1)]
        return K.mesh("ct", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], mat, HF)
    cut(1.6, K.pbr("gsea", (.015, .14, .42), .18, coat=1., emit=(.01, .10, .4), es=.12))
    ln = K.pbr("glnd", (.16, .36, .08), .85, bump=.6, bscale=9, col2=(.42, .30, .12), cscale=2.2)
    o = cut(1.6, ln)
    for v in o.data.vertices:
        d = v.co.normalized()
        v.co = d * 1.6 * (1 + max(-.03, min(.045, .22 * (K.fbm(d.x * 1.7 + 4, d.y * 1.7, d.z * 1.7 + 2, 5) - .06))))
    LY = ((1.60, 1.52, (.42, .22, .10), .0), (1.52, 1.12, (.62, .09, .025), .10), (1.12, .80, (.95, .20, .03), .22), (.80, .52, (.35, .03, .01), .10))
    for q in (-1, 1):                                                                  # the two faces of the cut
        for i, (r1, r0, c, es) in enumerate(LY):
            mm = K.pbr("ly%d" % i, c, .7, bump=.5, bscale=5, emit=c, es=es, col2=tuple(.65 * x for x in c), cscale=2.5)
            v = [(r_ * math.sin(PI * j / 48) * math.sin(q * .62), -r_ * math.sin(PI * j / 48) * math.cos(.62), r_ * math.cos(PI * j / 48)) for r_ in (r0, r1) for j in range(49)]
            K.mesh("lf", v, [(j, j + 1, 49 + j + 1, 49 + j) for j in range(48)], mm, HF, smooth=False)
    CO = K.empty("co", (0, 0, 0))
    HT = K.pbr("irn2", (1, .42, .08), .25, .4, emit=(1, .32, .03), es=.8, coat=.6)
    IN = K.prim("ico_sphere", "in", HT, CO, subdivisions=6, radius=.42)
    N = 60
    SW = [K.mesh("sw", [(0, 0, 0)] * (N * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(N - 1) for q in range(6)], K.pbr("swr%d" % (i % 2), ((1, .75, .25), (1, .25, .03))[i % 2], .4, emit=((1, .62, .15), (1, .18, .02))[i % 2], es=2.4)) for i in range(8)]
    F = Field(1.6, 3, 7, .013, seed=5)
    K.light("AREA", (-3.6, -4, 3), 260, (1, .80, .58), 1.4, (0, 0, 0))
    K.light("AREA", (3.6, -2, 2.4), 200, (.3, .45, 1), 1.8, (0, 0, 0))
    HL = K.light("POINT", (0, -1.0, 0), 40, (1, .5, .15), .3)

    def anim(t, lt, u):
        op = ease(seg(lt, .1, .8))
        be = math.exp(-4 * (lt % .85)) * 1.
        CO.scale = (1 + .10 * be,) * 3
        CO.rotation_euler.z = 1.6 * lt
        HL.data.energy = 9 + 12 * be
        for i, o in enumerate(SW):                                                      # streams of iron around the heart
            co = []
            z0 = (i - 3.5) * .13
            for j in range(N):
                a = 1.9 * lt * (1 if i % 2 else 1.3) + j / N * 4.4 + i * 1.3
                r = (.56 + .07 * math.sin(3 * a + i) + .03 * be) * math.sqrt(max(.15, 1 - (z0 / .75) ** 2))
                p = Vector((r * math.cos(a), r * math.sin(a), z0 + .06 * math.sin(2 * a + t * 2 + i)))
                rr = .030 * math.sin(PI * j / (N - 1)) + .001
                for q in range(6):
                    b = PI / 3 * q
                    co += (p.x + rr * math.cos(b) * math.cos(a), p.y + rr * math.cos(b) * math.sin(a), p.z + rr * math.sin(b))
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        F.move(t, (0, 0, 0), ease(seg(lt, 1.0, 2.2)), 0, .25 * be)
        HF.rotation_euler.z = lerp(2.2, .0, op)
        cam((lerp(-2.4, .9, ease(u)), lerp(-4.2, -5.6, ease(seg(lt, .6, max(2.2, lt / max(u, 1e-3))))), lerp(1.7, .9, u)), (0, 0, 0), 27, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_bong(S, T):
    """Full gallop, ears back, and then: a bell of blue lines. The elephant is flat as a coin. The planet rings."""
    space(106)
    E, f = sun((-19, 17, 3.0), 5.0)
    G = globe((2.4, 0, .9), .95)
    F = Field(.95, 6, 9, .013, es=1.8, seed=6)
    EL = Elephant((-6, 0, -.6), PI / 2, .85)
    lights((0, 0, .9), 1.7)
    HL = K.light("POINT", (-.2, -1.2, 1.0), 0, (.5, .75, 1), .5)
    sp = [sparks(60, .028, c) for c in ((1, .35, .08), (.25, .6, 1))]
    RG = [K.prim("torus", "rg", K.pbr("rgg", (.2, .8, 1), .4, emit=(.10, .55, 1), es=1.8), None, major_radius=1, minor_radius=.010, major_segments=120, minor_segments=8) for _ in range(5)]
    a = .75

    def anim(t, lt, u):
        f(t)
        q = max(0, lt - a)
        on = lt > a
        x = lerp(-6.2, -.95, (lt / a) ** 1.4) if not on else -.95 - .9 * ease(seg(q, .55, 1.4))
        sq = math.exp(-2.2 * q) * on * (1 if q > .0 else 0)
        EL.R.location = (x, 0, -.72 + .25 * ease(seg(q, .6, 1.3)))
        EL.pose(t, lt * 2.3 if not on else 0, look=(0, 0) if not on else (.5 * math.sin(lt * 19), .5 * math.cos(lt * 19)), wide=.3 + .7 * on, brow=-.9 if not on else .8, trunk=.5 * (1 - on) + .9 * sq, nod=.15 * (1 - on), blink=9)
        EL.R.scale = (.85 * (1 + .45 * sq), .85 * (1 - .68 * sq), .85 * (1 + .30 * sq))
        F.move(t, (2.4, 0, .9), 1, .30 * math.exp(-3 * q) * on, 1.5 * math.exp(-1.1 * q) * on)
        G.rotation_euler = (.3, .10 * math.sin(q * 30) * math.exp(-1.5 * q), .3 * lt)
        G.location.x = 2.4 + .10 * math.sin(q * 34) * math.exp(-1.6 * q) * on
        for i, s in enumerate(sp):
            s(lt * .8, (-.15, -.1 + .1 * i, .95), on and q < 1.2, 1.6 * math.exp(-.7 * q))
        HL.data.energy = 420 * math.exp(-6 * q) * on
        for i, r in enumerate(RG):
            g = q * 1.3 - .22 * i
            r.location, r.rotation_euler, r.scale = (2.4, 0, .9), (PI / 2, 0, 0), (1.3 + max(0, g) * 3,) * 3
            r.hide_render = g <= 0 or g > 1.6
        k = math.exp(-3.5 * q) * on
        cam((lerp(-1.8, 1.2, ease(u)) + .07 * k * math.sin(lt * 57), lerp(-6.6, -7.6, u), lerp(1.0, 1.9, u) + .07 * k * math.sin(lt * 51)), (lerp(-.6, .7, ease(u)), 0, .8), 27, roll=lerp(-.10, .06, u) + .05 * k * math.sin(lt * 45))
        return {}
    return anim


def s_held(S, T):
    """A supporter: scarf, a shield as big as himself, he jumps on the North Pole."""
    space(107)
    lights((0, 0, 1.2), 1.4)
    G = globe((0, .15, -2.05), 2.05)
    G.rotation_euler = (.2, .5, 2.2)
    F = Field(2.05, 3, 11, .018, seed=7)
    b = W.burghi()
    HD = bpy.data.objects["b_body"] if "b_body" in bpy.data.objects else b
    FM = K.empty("fm")                                                                  # a round blue shield with a golden rim
    bl, gd = K.pbr("fmb", (.03, .22, .95), .45, .3, coat=.6), K.pbr("fmg", (1, .66, .22), .25, 1.)
    K.prim("cylinder", "f", bl, FM, loc=(0, 0, .36), rot=(PI / 2, 0, 0), bevel=.02, radius=.34, depth=.06, vertices=96)
    K.prim("torus", "f", gd, FM, loc=(0, -.03, .36), rot=(PI / 2, 0, 0), major_radius=.33, minor_radius=.030, major_segments=96)
    K.prim("torus", "f", gd, FM, loc=(0, -.035, .36), rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.014, major_segments=80)
    K.prim("uv_sphere", "f", gd, FM, loc=(0, -.035, .36), scale=(.085, .06, .085))
    r = random.Random(4)
    CF = [(K.prim("cube", "cf", K.pbr("cf%d" % (i % 4), ((1, .7, .05), (.05, .45, 1), (1, .1, .15), (.1, .85, .35))[i % 4], .6, emit=((1, .7, .05), (.05, .45, 1), (1, .1, .15), (.1, .85, .35))[i % 4], es=.25), None, scale=(.022, .002, .034), size=2), r.uniform(-1.6, 1.6), r.uniform(-.8, .9), r.random()) for i in range(70)]

    def anim(t, lt, u):
        j = abs(math.sin(lt * 8))
        F.move(t, (0, .15, -2.05), 1, 0, .5)
        place(b, 0, .1, .22 * j, .20 * math.sin(lt * 4))
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(lt * 4), .1), wide=.8, brow=.9, tilt=.14 * math.sin(lt * 8), arms=(2.3, 2.5 + .2 * math.sin(lt * 8)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[n].matrix_world.translation.copy() for n in ("b_hand.1", "b_hand.-1")), key=lambda v: v.x)
        FM.location, FM.rotation_euler = h + Vector((0, 0, -.06)), (0, .25 + .35 * math.sin(lt * 8), 0)
        for o, x, y, p in CF:
            q = (lt * .45 + p) % 1
            o.location, o.rotation_euler = (x + .15 * math.sin(lt * 3 + p * 9), y, 2.8 - 2.9 * q), (lt * 6 + p * 9, lt * 4, p * 7)
        cam((lerp(-1.3, .6, ease(u)), lerp(-2.7, -3.7, u), lerp(.8, 1.35, u)), (.08, 0, lerp(1.2, 1.28, u)), 28, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_wobble(S, T):
    """Close to the lines: they swing like the strings of a harp somebody has kicked. Ziad puts a finger on one."""
    space(108)
    lights((0, 0, 1.2), 1.8)
    G = globe((2.5, 7.5, .2), 2.6)
    N = 50
    cs = ((.10, .50, 1), (.35, .20, 1))
    ST = [K.mesh("st", [(0, 0, 0)] * (N * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(N - 1) for q in range(6)], K.pbr("hst%d" % (i % 2), cs[i % 2], .4, emit=cs[i % 2], es=2.2)) for i in range(12)]
    z = W.ziad((-.55, .1, 0), .40)
    pl = K.pbr("trk7", (.05, .035, .11), .22, coat=.8)
    K.prim("cylinder", "pl", pl, None, loc=(-.45, .1, -.06), radius=.75, depth=.12, vertices=80, bevel=.03)
    K.prim("torus", "pl", K.pbr("te3", (.10, .5, 1), .4, emit=(.08, .42, 1), es=1.6), None, loc=(-.45, .1, 0), major_radius=.75, minor_radius=.022, major_segments=90)
    p = T.w(6, 1) - T.w(6) + .3

    def anim(t, lt, u):
        G.rotation_euler = (.3, 0, .2 * lt)
        k = ease(seg(lt, p - .2, p + .2))
        for i, o in enumerate(ST):
            x0 = .12 + .22 * i
            am = (.02 + .13 * k) * (1 - .04 * i)
            co = []
            for j in range(N):
                q = j / (N - 1)
                s = math.sin(PI * q)
                x = x0 + am * s * math.sin(lt * (29 + 2.3 * i) + i) * math.cos(2 * PI * q * (1 + i % 3)) + .5 * s * (i / 12)
                zz = lerp(-1.2, 3.8, q)
                y = -.05 + .16 * i
                r = .013
                for c in range(6):
                    b = PI / 3 * c
                    co += (x + r * math.cos(b), y + r * math.sin(b), zz)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        hands(z, HANG, ((.44, -.40, 1.38 + .02 * k * math.sin(lt * 40), -.1, .1), (-.34, -.36, 1.10, .2, .5)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.7, lids=-.05, jaw=T.amp(t, "Z"), yaw=.35 - .2 * k, pitch=0, lean=-.05 * k, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.4, .4, ease(u)), lerp(-2.4, -3.2, u), lerp(1.1, 1.35, u)), (.12, .1, lerp(1.35, 1.30, u)), 28, roll=lerp(-.10, .09, u))
        return {}
    return anim


def s_born(S, T):
    """The blue strings sweep over the telegraph line; wherever they cross the copper, a spark is born and runs."""
    A = W.night(1., W.RED, (0, 0, 1.6), seed=109.)
    h = W.desert(109)
    W.cactus((-2.6, 5.4, h(-2.6, 5.4)), 1.2, 4, (.1, .2, .4))
    L = W.Line((-8, 1.2, 0), (8, 1.2, 0), 5, 2.2, None, .16)
    N = 44
    cs = ((.10, .50, 1), (.35, .20, 1))
    ST = [K.mesh("st", [(0, 0, 0)] * (N * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(N - 1) for q in range(6)], K.pbr("hst%d" % (i % 2), cs[i % 2], .4, emit=cs[i % 2], es=2.4)) for i in range(9)]
    F = [sparks(16, .012) for _ in range(9)]
    b, z = W.burghi(), W.ziad((-1.15, -.25, 0), .35)
    HL = K.light("POINT", (0, .5, 2.1), 0, (1, .55, .2), .3)

    def anim(t, lt, u):
        A.move(t, .8)
        k = ease(seg(lt, .6, 1.8))
        L.pulse(t, k, .7)
        HL.data.energy = 30 * k * (.8 + .2 * math.sin(lt * 37))
        for i, o in enumerate(ST):
            x0 = -4.2 + 1.05 * i + .75 * math.sin(lt * 3.2 + i * .35)
            co = []
            for j in range(N):
                q = j / (N - 1)
                x = x0 + .20 * math.sin(q * 7 + lt * 5 + i)
                y = 1.05 + .25 * math.sin(q * 5 + lt * 3)
                zz = lerp(.4, 6.0, q)
                r = .014 * math.sin(PI * min(1, q * 6 + .05)) + .002
                for c in range(6):
                    a = PI / 3 * c
                    co += (x + r * math.cos(a), y + r * math.sin(a), zz)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
            F[i](lt + i * .13, (x0, .8, 2.02), k > .3 and math.sin(lt * 9 + i * 2) > -.3, .32)
        hands(z, HANG, ((.44, -.30, 1.62, .1, .8), (-.34, -.36, 1.12, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=0, jaw=T.amp(t, "Z"), yaw=.20, pitch=-.06, blink=lt - 1.0)
        S3.wear(z)
        place(b, .95, -.35, 0, -.35)
        C.act(t, 0, look=(-.4, .9), wide=1, brow=.5, nod=-.15, tilt=.08 * math.sin(lt * 3), arms=(1.4, 1.4), blink=lt - 1.4)
        cam((lerp(1.7, -.1, ease(u)), lerp(-3.6, -4.8, u), lerp(.8, 1.25, u)), (0, .4, lerp(1.45, 1.55, u)), 27, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_writer(S, T):
    """Behind the desk of the telegraph office sits the Sun, with the cap of the station, and hammers the lever with a loop of fire."""
    from f601_key import office
    A = office(1.1, .9)
    D = desk((.35, .0, .80), 1.15, .40)
    E, KA = key(D)
    E.scale, E.location = (1.5,) * 3, (.05, 0, 0)
    SE, f = sun((.35, .95, 1.42), .62, eyes=True)
    smile(SE, .62)
    c = W.cap(SE, (.35, .03, .03))
    c.location, c.scale = (0, 0, .50), (1.1,) * 3
    L = K.light("POINT", (.35, .1, 1.6), 26, (1, .50, .14), .4)
    from f609_sneeze import Rope
    HR = [Rope(3, 40, (1, .28, .04), 1.2, .030, None, 8 + i) for i in range(2)]
    o, lay = W.paper(240, .07)
    b = W.burghi()

    def anim(t, lt, u):
        A.move(t)
        f(t, look=(-.4 * (lt > 1.1), -.6 if lt < 1.1 else .1), wide=.0, blink=lt - .8)
        SE.location.z = 1.42 + .02 * math.sin(lt * 9)
        d = tap(lt)
        KA.rotation_euler.x = .085 * d
        for i, r in enumerate(HR):
            s = -1 if i == 0 else 1
            tip = Vector((.40, -.24, 1.0 - .05 * d)) if i == 0 else Vector((1.10, -.05, .90 + .10 * math.sin(lt * 5)))
            r.lay(lambda q, s=s, tip=tip: Vector((.35 + s * .55, .85, 1.35)).lerp(tip, q) + Vector((s * .30 * math.sin(PI * q), -.10 * math.sin(PI * q), .16 * math.sin(PI * q))), 3, .035)
        lay(lambda q: (.75 + .5 * q + .06 * math.sin(q * 15 + lt * 4), -.10 - .35 * min(1, 2 * q), .84 + .10 * math.sin(q * 13 - lt * 5) * (1 - q) + .02 - 1.1 * max(0, q - .5)), lambda q: (.3, 1, .1))
        place(b, -.85, -.35, .03 * abs(math.sin(lt * 9)), .70)
        C.act(t, T.amp(t, "B"), look=(.8, .1), wide=1, brow=-.7, tilt=-.06, arms=(.6, 1.7), blink=lt - 1.0)
        cam((lerp(-1.9, .1, ease(u)), lerp(-2.6, -3.2, u), lerp(1.2, 1.35, u)), (lerp(-.2, .02, u), .2, lerp(1.2, 1.22, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def smile(E, r):
    from f609_sneeze import smile as sm
    return sm(E, r)


def s_bell(S, T):
    """A bell as big as a house hangs between the stars; the Sun swings against it; every post of the wire on the Earth rings its own small bell."""
    space(111)
    E, f = sun((-3.6, 2.6, 1.7), .95, eyes=True)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    BL = K.empty("bl", (.55, 2.6, 3.2))
    V.lathe("b", [(0, 0), (.30, -.02), (.52, -.16), (.62, -.50), (.70, -1.10), (.92, -1.62), (1.18, -1.88), (1.20, -1.98), (1.10, -1.98), (.62, -1.10), (0, -.5)], go, BL, n=110)
    for z, r in ((-.42, .615), (-1.45, .86), (-1.52, .885)):
        K.prim("torus", "b", K.pbr("gol2", (.55, .30, .10), .3, 1.), BL, loc=(0, 0, z), major_radius=r, minor_radius=.022, major_segments=100)
    K.prim("torus", "b", go, BL, loc=(0, 0, .12), rot=(PI / 2, 0, 0), major_radius=.16, minor_radius=.045)
    CL = K.empty("cl", (0, 0, -.3), BL)
    K.prim("cylinder", "b", go, CL, loc=(0, 0, -.85), radius=.03, depth=1.7, vertices=16)
    K.prim("uv_sphere", "b", go, CL, loc=(0, 0, -1.74), scale=(.17,) * 3)
    G = globe((.0, 1.2, -4.35), 4.4)
    G.rotation_euler = (.5, .2, .4)
    L = W.Line((-3.2, -.2, -.45), (3.6, -.2, -.55), 5, 1.15, None, .10, .75)
    EA = []
    for i in range(5):                                                                  # a small bell under every post
        J = K.empty("ej", (-3.2 + 1.7 * i, -.30, .40))
        V.lathe("sb", [(0, 0), (.06, -.005), (.10, -.03), (.12, -.10), (.14, -.21), (.19, -.31), (.23, -.35), (.21, -.355), (.12, -.21), (0, -.10)], go, J, n=60)
        K.prim("uv_sphere", "sb", go, J, loc=(0, 0, -.36), scale=(.04,) * 3)
        EA.append((J, 1, i))
    RG = [K.prim("torus", "rg", K.pbr("rge", (1, .75, .25), .4, emit=(1, .6, .12), es=1.8), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.010, major_segments=120, minor_segments=8) for _ in range(6)]
    lights((0, 1, 1.5), 2.2)
    a = .7

    def anim(t, lt, u):
        q = lt - a
        on = q > 0
        x = lerp(-4.6, -1.35, ease(seg(lt, .0, a)) ** 2) if not on else -1.35 - 2.2 * ease(seg(q, 0, .8))
        E.location = (x, 2.6, 1.75 + .5 * seg(q, 0, .8))
        E.scale = (1 - .22 * math.exp(-9 * max(0, q)) * on, 1, 1 + .15 * math.exp(-9 * max(0, q)) * on)
        f(t, look=(.8, 0), wide=.2 if not on else -.8 * math.exp(-3 * q) + .1, blink=9)
        sw = .30 * math.sin(max(0, q) * 5.5) * math.exp(-.45 * max(0, q))
        BL.rotation_euler.y = -sw
        CL.rotation_euler.y = sw * 1.8 + .1 * math.sin(max(0, q) * 9)
        L.pulse(t, ease(seg(q, .1, .5)), .8)
        k = ease(seg(q, .1, .4))
        for J, s, i in EA:
            g = ease(seg(q, .1 + .08 * i, .35 + .08 * i))
            J.scale = (lerp(.8, 1.15, g),) * 3
            J.rotation_euler = (0, .45 * g * math.sin(lt * 17 + i), 0)
        for i, r in enumerate(RG):
            g = (q * 1.1 - .16 * i)
            g = g % 1.25 if g > 0 else -1
            r.location, r.scale = (.55, 2.5, 1.9), (max(.01, .9 + 3.2 * g),) * 3
            r.hide_render = g < 0 or g > 1.05
        j = .05 * math.exp(-4 * max(0, q)) * on
        cam((lerp(1.5, -.4, ease(u)) + j * math.sin(lt * 53), lerp(-5.6, -6.4, u), lerp(.8, 1.6, u) + j * math.sin(lt * 47)), (lerp(-.4, -.2, u), 1.2, lerp(1.45, 1.40, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_free(S, T):
    """The poster comes down, the pigeon comes out from behind it with a medal, and bows to left and right."""
    wall(1.1)
    fl = K.pbr("flw", (.20, .08, .04), .7, bump=.5, bscale=6)
    K.prim("cube", "fl", K.pbr("bxw", (.45, .24, .10), .7, bump=.5, bscale=7), None, loc=(.45, -.15, .42), scale=(.42, .26, .42), bevel=.015, size=2)
    P = poster()
    R, PC, e = Q.dove((.45, -.18, .84), 0, 1.5)
    MD = K.empty("md", (0, 0, 0))
    K.prim("cylinder", "m", K.pbr("gol", (1, .66, .22), .22, 1.), MD, rot=(PI / 2, 0, 0), radius=.070, depth=.018, vertices=40, bevel=.005)
    for q in (-1, 1):
        K.tube("m", [(0, 0, .06), (q * .05, .02, .16), (q * .08, .06, .24)], .016, K.pbr("trr", (.70, .03, .03), .35, coat=.6), MD)
    b = W.burghi()
    r = random.Random(4)
    CF = [(K.prim("cube", "cf", K.pbr("cf%d" % (i % 4), ((1, .7, .05), (.05, .45, 1), (1, .1, .15), (.1, .85, .35))[i % 4], .6), None, scale=(.018, .002, .030), size=2), r.uniform(-1.4, 1.4), r.uniform(-.9, 0), r.random()) for i in range(50)]

    def anim(t, lt, u):
        k = seg(lt, .35, 1.1)
        P.location = (.45 - 1.2 * k * .4, .045 - .55 * math.sin(PI * min(1, k)) * .5, 1.50 + .1 * k - 2.2 * k * k)
        P.rotation_euler = (.6 * k, -.9 * k, .4 * k)
        s = math.sin(lt * 3.4)
        R.rotation_euler = (.28 * max(0, math.sin(lt * 5)), 0, .4 * s)
        PC.scale = (.012 + .02 * abs(math.sin(lt * 4)),) * 3
        Z5.look(e, .4 * s, .2, .019, .06 if 1.4 < lt < 1.6 else 9, .1)
        bpy.context.view_layer.update()
        MD.location = R.matrix_world @ Vector((0, -.17, .20))
        MD.rotation_euler = (0, .10 * math.sin(lt * 6), .4 * s)
        place(b, -.55, -.35, .04 * abs(math.sin(lt * 8)), .65)
        C.act(t, T.amp(t, "B"), look=(.8, .2), wide=.8, brow=.5, tilt=.10 * math.sin(lt * 4), arms=(2.2, 2.3 - .8 * seg(lt, .3, .6)), blink=lt - 1.1)
        for o, x, y, p in CF:
            q = lt * .5 + p - .5
            o.location, o.rotation_euler = (x + .12 * math.sin(lt * 3 + p * 9), y, 2.7 - 2.4 * max(0, q)), (lt * 6 + p * 9, lt * 4, p * 7)
            o.hide_render = lt < .4
        cam((lerp(1.2, -.2, ease(u)), lerp(-2.4, -3.0, u), lerp(1.5, 1.35, u)), (lerp(.2, .0, u), 0, lerp(1.25, 1.15, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim
