"""FILM 3, scene 2: the biggest customer in the business. He is wet, and he is angry.

Lines: 0 B all this is one customer | 1 Z Saturn; next to him the Earth is a grape | 2 B and what does he want | 3 Z he says: my moon has been wetting me for ages | 4 Z he has a small moon, its name is Enceladus, and it wets everything |
5 B Ence... what | 6 Z Enceladus | 7 B I will call it the tap | 8 Z five hundred kilometres wide, smaller than many countries | 9 B and why don't we let it leak | 10 Z because the customer is angry, look at his size |
11 B convinced; a pocket-size moon, I tie it up and we are back before lunch | 12 Z don't mention lunch
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f204_map as M4
    import f214_moon as M14
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import vents as V
    from f301_drop import WHEEL, drive
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "NASA"), (3, 3, "ESA, Herschel (2011)"), (8, 8, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fly)), dict(t0=w(0, 2) - .1, f=live(s_nose)), dict(t0=w(1) - .3, f=live(s_name)), dict(t0=w(1, 1) - .15, f=live(s_grape)), dict(t0=w(2) - .3, f=live(s_want)),
            dict(t0=w(3) - .3, f=live(s_umbrella)), dict(t0=w(4) - .3, f=live(s_orbit)), dict(t0=w(4, 5) - .2, f=live(s_socks)), dict(t0=w(5) - .3, f=live(s_what)), dict(t0=w(6) - .3, f=live(s_spell)),
            dict(t0=w(7) - .3, f=live(s_tap)), dict(t0=w(8) - .3, f=live(s_tape)), dict(t0=w(8, 3) - .2, f=live(s_earth)), dict(t0=w(9) - .3, f=live(s_why)), dict(t0=w(10) - .3, f=live(s_angry)),
            dict(t0=w(11) - .3, f=live(s_pinch)), dict(t0=w(12) - .35, f=live(s_bag))]


class Client:
    """Saturn with a face: two lamps of eyes, heavy golden brows. Faces -y."""

    def __init__(s, r=1., loc=(0, 0, 0), tilt=.30):
        s.r, s.root = r, K.empty("client", loc)
        s.ball = K.empty("cl_b", (0, 0, 0), s.root)
        s.ball.rotation_euler = (tilt, .16, 0)
        M14.saturn(s.ball, r)
        s.F = K.empty("cl_f", (0, 0, 0), s.root)
        s.E = Z5.eyes(s.F, .21 * r, .27 * r, -.90 * r, .30 * r)
        br = K.pbr("clb", (.36, .13, .02), .5, coat=.4)
        s.B = []
        for q in (-1, 1):
            e = K.empty("cl_w", (q * .27 * r, -1.02 * r, .60 * r), s.F)
            K.prim("uv_sphere", "clw", br, e, scale=(.23 * r, .06 * r, .055 * r), segments=48, ring_count=24)
            s.B.append((q, e))
        s.M = K.prim("uv_sphere", "clm", K.pbr("clmm", (.12, .02, .01), .4), s.F, loc=(0, -1.0 * r, -.16 * r), scale=(.16 * r, .05 * r, .05 * r), segments=48, ring_count=24)

    def pose(s, t, look=(0, 0), wide=0., angry=0., talk=0., blink=9.):
        Z5.look(s.E, look[0], look[1], .21 * s.r, blink, wide)
        for q, e in s.B:
            e.rotation_euler.y = q * lerp(.12, -.42, angry)
            e.location.z = (.62 - .06 * angry + .012 * math.sin(t * 2 + q)) * s.r
        s.M.scale = ((.17 - .04 * talk) * s.r, .05 * s.r, (.022 + .10 * talk) * s.r)


def bg(k=1.):
    S3.sky(None, violet=1.2 * k)
    K.light("SUN", (0, 0, 0), 3.6, (1, .95, .86), .02, (.55, 1., -.42))


def s_fly(S, T):
    """The van is a yellow crumb in front of a wall of gold."""
    bg()
    R = K.empty("sat", (3.5, 60, 4))
    R.rotation_euler = (.34, .20, 0)
    M14.saturn(R, 21)
    W = S3.van()
    S3.lights(1.3, (0, 0, 1))

    def anim(t, lt, u):
        S3.van_move(W, t, thrust=1.3)
        W["root"].location = (.10 * math.sin(t * 1.3), lerp(0, 7, u), .12 * math.sin(t * 2))
        W["root"].rotation_euler = (.03 * math.sin(t * 2), .05 * math.sin(t * 1.7), PI + .10)
        R.rotation_euler.z = .05 * t
        cam((lerp(3.4, -1.6, ease(u)), lerp(-6.4, -7.6, u), lerp(.5, 2.3, u)), (0, lerp(2, 9, u), lerp(1.6, 2.0, u)), lerp(24, 20, u), roll=lerp(-.12, .07, u))
        return {}
    return anim


def s_nose(S, T):
    """His nose, if he had one, would be flat on the glass."""
    K.world((.10, .05, .012), 1)
    c, z, b = drive(.05, .0)
    K.light("AREA", (0, -3.4, 1.4), 90, GOLD, 2.4, (0, 0, 1.2))
    M14.matte()

    def anim(t, lt, u):
        b.location = (-.50, -.12, -.02)
        C.act(t, T.amp(t, "B"), look=(.35 * math.sin(lt * 5), .35), wide=1., brow=.2, nod=-.08, arms=(2.2, 2.2), blink=lt - .5)
        hands(z, WHEEL)
        K.face(z, brows=.8, lids=.7, yaw=.15 * math.sin(lt * 2), pitch=-.1)
        S3.wear(z)
        cam((lerp(-1.0, .15, ease(u)), lerp(-2.2, -1.9, u), lerp(1.1, 1.35, u)), (-.12, .1, 1.24), 30, roll=lerp(.10, -.06, u))
        return {}
    return anim


GOLD = (1, .66, .28)


def bare(G, dots):
    """The Earth without film 2's stitches."""
    for o in bpy.data.objects:
        if o.parent == G and (o in dots or o.name.split('.')[0] in ("rl", "st")):
            o.hide_render = True


def s_name(S, T):
    """He turns round slowly, like the owner of everything."""
    bg()
    c = Client(1.6, (0, 0, 0))
    S3.lights(1., (0, 0, 0), (-3, -5, 4))

    def anim(t, lt, u):
        c.root.rotation_euler.z = lerp(1.1, .05, ease(seg(lt, 0, .55)))
        c.pose(t, (0, -.3 * u), .1, .5, blink=lt - .7)
        cam((lerp(1.8, -.6, ease(u)), lerp(-6.2, -5.2, u), lerp(-1.0, .8, u)), (0, 0, 0), 28, roll=lerp(.16, -.06, u))
        return {}
    return anim


def s_grape(S, T):
    """A bunch of grapes beside him. One of the grapes has seas on it."""
    bg()
    c = Client(1.5, (.95, 0, .9), .22)
    r = random.Random(8)
    gm = K.pbr("gp", (.30, .55, .05), .16, coat=1., sss=.5, col2=(.46, .62, .10), cscale=2)
    G = K.empty("bunch", (-1.75, -1.7, 2.15))
    g = K.prim("uv_sphere", "gp", gm, G, segments=40, ring_count=26)
    for i in range(34):
        o = g if i == 0 else K.link(bpy.data.objects.new("gp", g.data), G)
        q = i / 34
        a, w = i * 2.4, .40 * (1 - q) ** .7
        o.location = (w * math.cos(a), w * math.sin(a) * .8, .25 - 1.05 * q)
        o.scale = (.150, .150, .168)
    K.tube("gs", [(0, 0, .3), (.03, 0, .55), (-.05, 0, .80)], .025, K.pbr("gst", (.22, .13, .03), .7), G)
    lf = K.pbr("gl", (.10, .34, .03), .5, coat=.3)
    for s in (-1, 1):
        K.prim("uv_sphere", "glf", lf, G, loc=(s * .22, 0, .50), rot=(0, s * .5, 0), scale=(.26, .16, .02), segments=32, ring_count=16)
    E = K.empty("earth", (-.62, -1.5, .55))
    bare(E, M4.globe(E, .167))                                         # Saturn is nine Earths wide: 1.5 / 9
    S3.lights(1.3, (0, 0, .9), (-3, -4.4, 3))
    pop = T.w(1, 3) - T.w(1, 1) - .1

    def anim(t, lt, u):
        c.pose(t, (-.8, -.35), .3, .7, blink=lt - 1.2)
        G.rotation_euler = (0, .07 * math.sin(t * 2), .2 * t)
        k = ease(seg(lt, pop, pop + .4))
        E.location = tuple(Vector((-1.62, -2.1, 2.1)).lerp(Vector((-.80, -2.3, 1.75)), k))
        E.location.z += .25 * math.sin(PI * k)
        E.rotation_euler = (.3, 0, t * 1.4)
        cam((lerp(-2.2, -.6, ease(u)), lerp(-5.4, -6.0, u), lerp(2.6, 2.4, u)), (lerp(-1.1, -.15, ease(u)), 0, lerp(1.6, 1.15, u)), lerp(33, 27, u), roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_want(S, T):
    """Burghi has a notebook and a very small pencil."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .1)
    N = K.empty("note")
    K.prim("cube", "n0", K.pbr("np", (.93, .90, .80), .7), N, scale=(.11, .008, .145), size=2)
    K.prim("cube", "n1", K.pbr("nr", (.75, .04, .03), .4), N, loc=(0, .014, 0), scale=(.12, .008, .155), size=2)
    P = K.empty("pencil")
    K.prim("cylinder", "n2", K.pbr("ny", (1, .45, .02), .4), P, radius=.012, depth=.18, vertices=6)

    def anim(t, lt, u):
        C.act(t, T.amp(t, "B"), look=(.75, .4), wide=.5, brow=.4, yaw=.25, tilt=-.10, arms=(1.1, 1.1 + .1 * math.sin(lt * 20)), blink=lt - .4)
        N.location, N.rotation_euler = (-.86, -.26, 1.02), (-.35, 0, .2)
        P.location, P.rotation_euler = (-.40, -.36, 1.02 + .01 * math.sin(lt * 21)), (.5, .5, 0)
        hands(z, WHEEL)
        K.face(z, brows=.4, yaw=.2, blink=lt - .8)
        S3.wear(z)
        cam((lerp(.10, -.80, ease(u)), lerp(-2.1, -1.75, u), lerp(1.35, 1.22, u)), (-.52, .1, 1.18), 30, roll=lerp(-.09, .08, u))
        return {}
    return anim


def sprinkler(R, r):
    M = M14.moon(R, r)
    return M, M14.spray(420, 5)


def s_umbrella(S, T):
    """The planet under a tiny umbrella. The moon goes round and round, and rains on him."""
    bg()
    c = Client(1.45, (0, 0, -.15))
    U = K.empty("umb", (0, -.15, 1.65))
    n, m = 64, 16
    v = []
    for j in range(m + 1):
        a = .5 * PI * j / m
        for i in range(n):
            b = 2 * PI * i / n
            k = 1 - .05 * (j / m) ** 2 * (1 + math.cos(8 * b)) / 2
            v.append((.95 * k * math.sin(a) * math.cos(b), .95 * k * math.sin(a) * math.sin(b), .50 * math.cos(a)))
    ms = [K.pbr("u%d" % i, q, .45, coat=.4) for i, q in enumerate(((.85, .03, .05), (.95, .90, .80)))]
    f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)]
    o = K.mesh("uc", v, f, ms[0], U)
    o.data.materials.append(ms[1])
    for k, p in enumerate(o.data.polygons):
        p.material_index = (k % n) // 8 % 2
    K.tube("us", [(0, 0, .6), (0, 0, -.55)], .028, K.pbr("ust", (.35, .16, .05), .5), U)
    R = K.empty("en")
    M, P = sprinkler(R, .30)
    r = random.Random(4)
    b0 = K.prim("uv_sphere", "dr", K.pbr("drm", (.20, .70, .95), .05, coat=1., emit=(.05, .4, .8), es=.6), None, segments=16, ring_count=10)
    D = [(b0 if i == 0 else K.link(bpy.data.objects.new("dr", b0.data)), r.random(), r.uniform(-1, 1), r.uniform(-1, 1)) for i in range(120)]
    S3.lights(1.1, (0, 0, .3), (-3, -5, 4))

    def anim(t, lt, u):
        c.pose(t, (.7 * math.cos(lt * 2.1), .8), .1, -.5, T.amp(t, "Z") * .8, blink=lt - 1.1)
        U.rotation_euler = (.05 * math.sin(t * 5), .10 + .06 * math.sin(t * 4), t * .4)
        a = lt * 2.1
        R.location = (1.9 * math.cos(a), 1.0 * math.sin(a) - .3, 2.75)
        R.rotation_euler = (0, 0, t)
        bpy.context.view_layer.update()
        for o_, ph, x, y in D:
            q = (ph + t * 1.1) % 1
            aa = a - .5 * q
            o_.location = (1.9 * math.cos(aa) + x * .45, 1.0 * math.sin(aa) - .3 + y * .45, 2.5 - 2.6 * q * q - .2 * q)
            o_.scale = (.026, .026, .05)
        M14.spray_move(P, M["stripes"], R.matrix_world, t, h=.5, size=.016, sp=.8, spread=.5)
        cam((lerp(-2.6, 1.6, ease(u)), lerp(-6.0, -6.4, u), lerp(.2, 1.5, u)), (0, 0, .85), 28, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_orbit(S, T):
    """Down past the edge of the rings to a white ball, cracked and steaming."""
    S3.sky((-16, 30, 5), 11, n=300)
    R = K.empty("en", (0, 0, 0))
    M, P = sprinkler(R, 1.)
    S3.lights(.55, (0, 0, 0), (-3.4, -4.2, 2.4))

    def anim(t, lt, u):
        R.rotation_euler = (.55, .10, .35 * math.sin(lt * .5))
        bpy.context.view_layer.update()
        M14.spray_move(P, M["stripes"], R.matrix_world, t, h=1.7, size=.014, sp=.35, spread=.30)
        k = ease(u)
        cam((lerp(3.6, -1.6, k), lerp(-7.5, -3.4, k), lerp(3.2, -.7, k)), (0, 0, lerp(.3, -.30, k)), 29, roll=lerp(.25, -.10, k))
        return {}
    return anim


def s_socks(S, T):
    """The planet's washing: socks hang from the ring and never dry."""
    S3.sky((0, 26, -3.5), 12, tilt=.16)
    cr = K.pbr("rp", (.80, .62, .36), .7)
    f = lambda x: 1.75 - .16 * math.cos(x * .45)
    K.tube("rope", [(x, 0, f(x)) for x in (-5, -3, -1, 1, 3, 5)], .022, cr)
    cols = [(.85, .04, .05), (.02, .48, .50), (1, .45, .02), (.92, .90, .82), (.40, .12, .55)]
    K_ = []
    for i in range(9):
        x = -3.6 + i * .9
        E = K.empty("sk", (x, 0, f(x)))
        a, b = K.pbr("s1", cols[i % 5], .85, bump=.2, bscale=60), K.pbr("s2", cols[(i + 2) % 5], .85, bump=.2, bscale=60)
        K.tube("s", [(0, 0, -.02), (0, 0, -.45), (0, 0, -.78), (.08, 0, -.95), (.32, 0, -1.0)], .13, a, E, (1.0, 1.0, .95, 1.05, .85))
        for z in (-.15, -.32, -.49):
            K.prim("torus", "st", b, E, loc=(0, 0, z), major_radius=.128, minor_radius=.022, major_segments=40)
        K.prim("cube", "pg", K.pbr("pg", (.75, .48, .20), .6), E, loc=(0, 0, .02), scale=(.025, .04, .09), bevel=.01, size=2)
        K_.append((E, x))
    r = random.Random(6)
    b0 = K.prim("uv_sphere", "dr", K.pbr("drm", (.20, .70, .95), .05, coat=1., emit=(.05, .4, .8), es=.6), None, segments=20, ring_count=12)
    D = [(b0 if i == 0 else K.link(bpy.data.objects.new("dr", b0.data)), r.random(), r.randrange(9), r.uniform(0, .34)) for i in range(60)]
    S3.lights(1.1, (0, 0, 1.1), (-3, -4, 3))

    def anim(t, lt, u):
        for E, x in K_:
            E.rotation_euler = (.16 * math.sin(t * 2.2 + x * 2), .08 * math.sin(t * 1.7 + x), .1)
        for o, ph, k, x in D:
            q = (ph + t * .6) % 1
            o.location = (K_[k][1] + x, 0, f(K_[k][1]) - 1.12 - 1.9 * q * q)
            s = .028 * min(1, q * 6)
            o.scale = (s, s, s * (1 + q))
        cam((lerp(-2.6, 1.8, ease(u)), lerp(-3.6, -3.9, u), lerp(.6, 1.4, u)), (lerp(-.8, .6, u), 0, 1.05), 26, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_what(S, T):
    """The name does not fit in his mouth."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .1)
    z.location.x = .95

    def anim(t, lt, u):
        q = seg(lt, .55, .9)
        C.act(t, T.amp(t, "B"), look=(lerp(-.6, .8, q), .3), wide=lerp(.1, .8, q), brow=lerp(-.6, .7, q), yaw=lerp(-.2, .3, q), tilt=lerp(.22, -.22, ease(q)), arms=(.4, 1.8), blink=lt - .55)
        hands(z, WHEEL)
        K.face(z, brows=.2, yaw=.2)
        S3.wear(z)
        cam((lerp(-1.05, -.30, u), lerp(-1.75, -1.5, u), lerp(1.12, 1.32, u)), (-.52, .1, 1.2), 32, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_spell(S, T):
    """Ziad says it like the name of a king."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .3)

    def anim(t, lt, u):
        k = ease(seg(lt, 0, .5))
        hands(z, WHEEL, (WHEEL[0], (-.42, -.42, 1.52, -.2, .5)), k)
        K.face(z, brows=.8, lids=-.15, jaw=T.amp(t, "Z"), yaw=-.18, pitch=-.12)
        S3.wear(z)
        C.act(t, 0, look=(.9, .2), wide=.2, brow=-.4, yaw=.4, blink=lt - .4)
        cam((lerp(.95, .30, u), lerp(-1.7, -1.35, ease(u)), lerp(1.2, 1.38, u)), (.45, .1, 1.42), 31, roll=lerp(-.08, .06, u))
        return {}
    return anim


def tap(parent, loc, s=1.):
    """A garden tap the height of a mountain."""
    P = K.empty("tap", loc, parent)
    P.scale = (s,) * 3
    br, rd = K.pbr("tpb", (.95, .55, .12), .25, .85, coat=.5), K.pbr("tpr", (.85, .03, .03), .3, coat=.8)
    K.prim("cylinder", "a0", br, P, loc=(0, .05, 0), rot=(PI / 2, 0, 0), radius=.13, depth=.55, vertices=48, bevel=.02)
    K.prim("cylinder", "a1", br, P, loc=(0, .30, 0), rot=(PI / 2, 0, 0), radius=.24, depth=.08, vertices=48, bevel=.02)
    K.tube("a2", [(0, -.18, 0), (0, -.42, .03), (0, -.55, -.10), (0, -.56, -.26)], .115, br, P)
    K.prim("cylinder", "a3", br, P, loc=(0, -.12, .20), radius=.055, depth=.32, vertices=32)
    h = K.empty("tph", (0, -.12, .38), P)
    for a in (0, PI / 2):
        K.prim("cube", "a4", rd, h, rot=(0, 0, a), scale=(.24, .045, .035), bevel=.03, size=2)
    return P, h


def s_tap(S, T):
    """So he screws a tap on it, and lets it drip."""
    S3.sky((18, 46, 10), 9)
    R = K.empty("en")
    M = M14.moon(R, 1.)
    P, h = tap(R, (0, -1.0, .05), 1.15)
    b = S3.burghi()
    b.parent = R
    b.scale = (.62,) * 3
    b.location, b.rotation_euler = (0, -.12, .985), (0, 0, .1)
    d = K.prim("uv_sphere", "dp", K.pbr("dpm", (.15, .62, .95), .04, coat=1., emit=(.05, .4, .8), es=.6), None, segments=32, ring_count=20)
    S3.lights(1.1, (0, 0, .4), (-3, -4.4, 3))

    def anim(t, lt, u):
        R.rotation_euler = (.05 * math.sin(t * 1.3), .06 * math.sin(t), .22 + .1 * math.sin(t * .8))
        h.rotation_euler = (0, 0, -3 * ease(seg(lt, .2, .9)))
        C.act(t, T.amp(t, "B"), look=(.1, -.5), wide=.3, brow=.9, nod=.12, arms=(.4, 2.2 + .15 * math.sin(lt * 8)), blink=lt - .9)
        q = (lt * 1.3) % 1
        bpy.context.view_layer.update()
        p = R.matrix_world @ Vector((0, -1.0 - .56 * 1.15, .05 - .33 * 1.15))
        k = seg(q, 0, .4)
        d.location = (p.x, p.y, p.z - 2.2 * max(0, q - .4) ** 1.6)
        d.scale = (.075 * k + 1e-4, .075 * k + 1e-4, .10 * k + 1e-4)
        cam((lerp(-2.6, 1.5, ease(u)), lerp(-4.3, -4.6, u), lerp(.3, 1.2, u)), (0, 0, .42), 28, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_tape(S, T):
    """A tape measure from pole to pole, a van for scale."""
    S3.sky((-17, 46, 9), 9)
    R = K.empty("en")
    M = M14.moon(R, 1.25)
    P = M14.spray(300, 6)
    ye, dk = K.pbr("ty", (1, .62, .02), .45, coat=.4), K.pbr("tk", (.03, .03, .05), .5)
    TP = K.empty("tape", (0, -1.42, 0))
    K.prim("cube", "t0", ye, TP, scale=(1.25, .012, .10), size=2)
    for i in range(51):
        x = -1.25 + 2.5 * i / 50
        l = .075 if i % 10 == 0 else .05 if i % 5 == 0 else .03
        K.prim("cube", "t1", dk, TP, loc=(x, -.016, .10 - l), scale=(.005, .004, l), size=2)
    for s in (-1, 1):
        K.prim("cube", "t2", K.pbr("tr", (.80, .03, .03), .3, coat=.7), TP, loc=(s * 1.33, 0, 0), scale=(.10, .10, .17), bevel=.04, size=2)
    b = S3.burghi()
    b.scale = (.5,) * 3
    S3.lights(1.1, (0, 0, .1), (-3, -4.4, 3))
    end = max(.7, T.w(8, 2) - T.w(8) + .2)

    def anim(t, lt, u):
        R.rotation_euler = (.1, .1, .2 * t)
        bpy.context.view_layer.update()
        M14.spray_move(P, M["stripes"], R.matrix_world, t, h=1.0, size=.013, sp=.4, spread=.28)
        k = max(.02, ease(seg(lt, .1, end)))
        TP.scale = (k, 1, 1)
        TP.location.x = -1.25 * (1 - k)
        b.location = (-1.25 + 2.5 * k + .30, -1.42, -.42)
        b.rotation_euler = (0, 0, .9)
        C.act(t, 0, look=(.8, 0), wide=.3, brow=.6, arms=(1.5, 1.5), nod=.1 * math.sin(lt * 14), blink=9)
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-4.4, -5.0, u), lerp(-.5, .8, u)), (lerp(-.4, .15, u), 0, 0), 28, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_earth(S, T):
    """The same moon beside our world: a snowball that would sit on one country."""
    bg(.7)
    G = K.empty("globe")
    bare(G, M4.globe(G, 1.5))
    R = K.empty("en")
    M14.moon(R, 1.5 * 505 / 12742)
    S3.lights(.9, (0, 0, 0), (-3, -4.4, 3))
    d = Vector((-.12, -.80, .58)).normalized()

    def anim(t, lt, u):
        G.rotation_euler = (0, 0, math.radians(-100) + .05 * lt)
        k = ease(seg(lt, .05, .6))
        R.location = d * (1.5 * (1 + .04) + 1.6 * (1 - k) + .10 * abs(math.sin(lt * 5)) * (1 - seg(lt, .6, 1.4)) * k)
        R.rotation_euler = (0, 0, t)
        cam(tuple(d * lerp(5.6, 2.9, ease(u)) + Vector((lerp(-.8, .5, u), 0, lerp(-.3, .2, u)))), tuple(d * 1.2), 30, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_why(S, T):
    """A fair question from a robot who would like to go home."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .1)

    def anim(t, lt, u):
        s = ease(seg(lt, .3, .7))
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.3, brow=-.3, yaw=.2, tilt=.14 * math.sin(lt * 3), arms=(1.1 * s + .3, 1.1 * s + .3), blink=lt - .6)
        hands(z, WHEEL)
        K.face(z, brows=.3, yaw=.45, lids=-.1, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(.5, -.7, ease(u)), lerp(-2.3, -1.9, u), lerp(1.18, 1.36, u)), (-.25, .1, 1.24), 29, roll=lerp(.07, -.09, u))
        return {}
    return anim


def s_angry(S, T):
    """He rises behind the van like a sunrise with a complaint."""
    bg()
    c = Client(11, (4, 30, -3), .24)
    W = S3.van()
    S3.lights(1.2, (0, 0, 1), (-4, -4, 4))
    k2 = T.w(10, 3) - T.w(10)

    def anim(t, lt, u):
        S3.van_move(W, t, thrust=.3)
        W["root"].location = (-1.6 + .03 * math.sin(t * 37), 0, .05 * math.sin(t * 2) - .5)
        W["root"].rotation_euler = (0, .03 * math.sin(t * 31), .55)
        k = ease(seg(lt, .0, k2 + .5))
        c.root.location.z = lerp(-16, 5.0, k)
        c.pose(t, (0, -.75), .15, 1., .35 + .3 * math.sin(lt * 9), blink=9)
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-6.6, -7.8, u), lerp(1.8, .3, u)), (lerp(-1., .3, k), 3, lerp(1.0, 2.2, k)), lerp(27, 20, u), roll=lerp(-.06, .10, u))
        return {}
    return anim


def s_pinch(S, T):
    """One eye closed, two claws, one moon: it fits. In the pocket."""
    S3.sky((15, 50, 14), 10)
    b = S3.burghi()
    b.location = (-.25, 0, 0)
    R = K.empty("en")
    M = M14.moon(R, .13)
    P = M14.spray(160, 6)
    S3.lights(1., (0, 0, 1.), (-3, -4, 3))
    pk = T.w(11, 4) - T.w(11)

    def anim(t, lt, u):
        k = ease(seg(lt, pk, pk + .5))
        C.act(t, T.amp(t, "B"), look=(lerp(.7, .3, k), lerp(.25, -.8, k)), wide=.25, brow=.8, yaw=.12, tilt=-.10, nod=.12 * k, arms=(.5, lerp(2.45, .55, k)), blink=lt - .35 if lt < 1.2 else lt - 2.4)
        h = bpy.data.objects["b_hand.1"]
        bpy.context.view_layer.update()
        p = h.matrix_world @ Vector((0, -.01, -.17))
        R.location = p
        R.scale = (lerp(1, .55, k),) * 3
        R.rotation_euler = (.2, .1, t)
        bpy.context.view_layer.update()
        M14.spray_move(P, M["stripes"], R.matrix_world, t, h=.16, size=.0035, sp=.6, spread=.04)
        cam((lerp(1.35, -.55, ease(u)), lerp(-2.6, -2.2, u), lerp(1.25, 1.05, u)), (-.05, 0, lerp(1.0, .92, u)), 31, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_bag(S, T):
    """Ziad and his lunch have been through a lot together."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .35)
    L = K.empty("lun")
    C.lunch(L)
    L.scale = (.60,) * 3
    c["steer"].location = (.55, -.40, .86)

    def anim(t, lt, u):
        hands(z, WHEEL, ((.13, -.36, 1.34, .2, 1.3), (-.13, -.36, 1.26, .2, 1.3)), ease(seg(lt, .05, .35)))
        k = ease(seg(lt, .0, .35))
        L.location = (.55, lerp(-.3, -.06, k), lerp(.8, 1.06, k))
        L.rotation_euler = (0, .05 * math.sin(lt * 9), .15)
        K.face(z, brows=.1, lids=.1, jaw=T.amp(t, "Z"), yaw=-.28, pitch=.06, blink=lt - .8)
        S3.wear(z)
        C.act(t, 0, look=(.8, -.4), wide=.5, brow=-.5, yaw=.4, blink=lt - .5)
        cam((lerp(-.25, .75, ease(u)), lerp(-2.0, -1.55, u), lerp(1.45, 1.22, u)), (.42, .1, 1.24), 30, roll=lerp(-.10, .05, u))
        return {}
    return anim
