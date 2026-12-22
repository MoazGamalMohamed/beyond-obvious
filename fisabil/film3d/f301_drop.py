"""FILM 3 «القمر الذي يتسرب», scene 1: a drop of water hits the windscreen of a plumber's van. In space.

Lines: 0 B Ziad, water, on the glass | 1 Z we are in space, there is no rain | 2 B then who sprays us | 3 Z look at that moon | 4 B the moon leaks | 5 Z 300 litres in every second | 6 B that fills the bath at home |
7 Z it fills the Olympic pool, in two hours | 8 Z (phone) this is Space Plumbing, we fix everything | 9 B who is calling | 10 Z he says he is... Saturn
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import space3 as S3
    import vents as V
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(5, 5, "ESA, Webb (2023)"), (7, 7, "ESA, Webb (2023)")]
WHEEL = ((.23, -.50, 1.34, .2, 1.3), (-.23, -.50, 1.34, .2, 1.3))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_hit)), dict(t0=w(0, 1) - .1, f=live(s_two)), dict(t0=w(1) - .3, f=live(s_norain)), dict(t0=w(2) - .25, f=live(s_pelt)), dict(t0=w(3) - .3, f=live(s_moon)),
            dict(t0=w(4) - .25, f=live(s_leaks)), dict(t0=w(5) - .3, f=live(s_bottles)), dict(t0=w(6) - .3, f=live(s_bath)), dict(t0=w(7) - .3, f=live(s_pool)), dict(t0=T.we(7) + .25, f=live(s_ring)),
            dict(t0=w(8) - .3, f=live(s_answer)), dict(t0=w(9) - .25, f=live(s_who)), dict(t0=w(10) - .3, f=live(s_he)), dict(t0=w(10, 2) - .35, f=live(s_cable))]


def drive(zy=-.1, by=.15):
    """The two of them behind the dashboard."""
    c = S3.cab()
    z, b = S3.ziad((.55, .25, -.22), zy), S3.burghi()
    b.location, b.rotation_euler = (-.55, .22, -.02), (0, 0, by)
    return c, z, b


def s_hit(S, T):
    """From the driver's seat: Saturn far away, silence, and SPLAT: a drop that turns into a star of frost."""
    S3.sky((13, 52, 9), 7)
    dk, ye = K.pbr("hd", (.05, .05, .07), .6), K.pbr("hy", (1., .38, 0), .35, coat=.7)
    K.prim("cube", "h0", ye, None, loc=(0, 1.0, -.80), scale=(2.4, .5, .30), bevel=.18, size=2)
    for x in (-1.75, 1.75):
        K.prim("cube", "h1", ye, None, loc=(x, 1.3, .3), rot=(0, x * .10, 0), scale=(.10, .08, 1.6), bevel=.05, size=2)
    b = K.empty("bob", (.55, .95, -.30))                             # a duck on the dashboard, he sees it first
    yb = K.pbr("hk", (1, .62, .02), .3, coat=.8)
    K.prim("uv_sphere", "k0", yb, b, scale=(.15, .19, .12), segments=48, ring_count=30)
    K.prim("uv_sphere", "k1", yb, b, loc=(0, .10, .17), scale=(.10,) * 3, segments=40, ring_count=24)
    K.prim("cone", "k2", K.pbr("hb", (1, .20, .02), .4), b, loc=(0, .22, .16), rot=(-PI / 2, 0, 0), radius1=.045, radius2=.01, depth=.09, vertices=24)
    d = K.prim("uv_sphere", "drop", K.pbr("dr", (.25, .70, .95), .03, coat=1., emit=(.1, .45, .8), es=.5), None, segments=64, ring_count=40)
    f = S3.frost((-.25, 1.18, .30), .62)
    K.light("AREA", (-1.6, -1.6, 1.8), 60, (1, .92, .8), 1., (0, 1, 0))
    K.light("AREA", (2, 1.9, 1.6), 40, (.4, .7, 1), 1., (0, 1, .1))
    M14.matte()
    hit = max(.5, T.w(0) - .55)

    def anim(t, lt, u):
        q = seg(lt, hit - .62, hit)
        k = seg(lt, hit, hit + .30)
        d.location = (lerp(-2.4, -.25, q), lerp(16, 1.20, q), lerp(2.6, .30, q))
        s = .14 if q < 1 else .14 + .22 * ease(k)
        d.scale = (s * (1 + .10 * math.sin(lt * 30)), .16 if q < 1 else max(.004, .14 * (1 - k) ** 2), s * (1 - .10 * math.sin(lt * 30)))
        d.hide_render = k >= 1
        f(ease(seg(lt, hit + .10, hit + .55)))
        b.rotation_euler = (.12 * math.sin(lt * 5) + .5 * math.exp(-6 * max(0, lt - hit)) * (lt > hit), 0, .4)
        j = .05 * math.exp(-7 * max(0, lt - hit)) * math.sin(lt * 60) * (lt > hit)
        cam((lerp(.35, -.10, u) + j, lerp(-1.7, -1.15, ease(u)), lerp(.25, .32, u) + j), (lerp(.2, -.18, ease(u)), 1.2, .18), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_two(S, T):
    """Both noses at the glass, the frozen star between them and us."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.25, .3)
    S3.frost((-.10, -1.05, 1.32), .20)(1)

    def anim(t, lt, u):
        c["steer"].rotation_euler.z = .1 * math.sin(t * 3)
        C.act(t, T.amp(t, "B"), look=(.5, .1), wide=1., brow=-.7, nod=.05, tilt=.10 * math.sin(lt * 9), arms=(1.5 + .2 * math.sin(lt * 12), .3), blink=9)
        hands(z, WHEEL)
        K.face(z, brows=.9, lids=.8, jaw=.15, yaw=.35, pitch=.05, blink=lt - .7)
        S3.wear(z)
        cam((lerp(.75, -.55, ease(u)), lerp(-2.9, -2.35, u), lerp(1.15, 1.42, u)), (-.02, 0, 1.22), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_norain(S, T):
    """Ziad, one hand on the wheel, looks up for clouds that are not there."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(.1, .2)

    def anim(t, lt, u):
        hands(z, WHEEL, (WHEEL[0], (-.52, -.46, 1.50, -1.3, .1)), ease(seg(lt, .5, 1.)))
        K.face(z, brows=.5, lids=.25, jaw=T.amp(t, "Z"), yaw=-.30, pitch=-.16 * math.sin(PI * min(1, u * 1.4)), blink=lt - 1.1)
        S3.wear(z)
        C.act(t, 0, look=(.8, .5), wide=.4, brow=-.2, yaw=.35, blink=lt - .7)
        cam((lerp(-.65, .60, ease(u)), lerp(-1.9, -1.65, u), lerp(1.55, 1.42, u)), (.45, .1, 1.45), 32, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_pelt(S, T):
    """Outside: the van flies through a shower, every drop rings like a bell on the roof."""
    S3.sky((16, 50, 11), 10)
    W = S3.van()
    W["root"].rotation_euler = (0, 0, .75)
    r = random.Random(5)
    m = K.pbr("pb", (.30, .75, .95), .04, coat=1., emit=(.15, .5, .85), es=.6)
    b = K.prim("uv_sphere", "pb", m, None, segments=24, ring_count=16)
    P = [(b if i == 0 else K.link(bpy.data.objects.new("pb", b.data)), r.random(), r.uniform(-3.2, 3.2), r.uniform(-2.0, 3.6), r.uniform(.5, 1.3)) for i in range(150)]
    S3.lights(1.5, (0, 0, 1.1))
    dv = Vector((-1.0, .92, -.25)).normalized()

    def anim(t, lt, u):
        S3.van_move(W, t)
        W["root"].location = (.05 * math.sin(t * 9), 0, .10 * math.sin(t * 2.4))
        W["root"].rotation_euler = (.05 * math.sin(t * 2), .06 * math.sin(t * 2.7), .75)
        for o, ph, x, z, k in P:
            q = (ph + t * .75 * k) % 1
            p = Vector((4.2, -4.6, z + .9)) + Vector((.92, 1.0, 0)) * x + dv * q * 11
            o.location, o.scale = p, (.055 * k, .055 * k, .055 * k)
            o.rotation_euler = (0, 0, 0)
        cam((lerp(3.6, .6, ease(u)), lerp(-6.4, -6.0, u), lerp(.4, 2.3, u)), (0, 0, 1.0), 28, roll=lerp(.14, -.08, u))
        return {}
    return anim


def far_moon(r=1.6, loc=(0, 9, 1.6)):
    R = K.empty("en", loc)
    R.rotation_euler = (.15, .25, 0)
    M = M14.moon(R, r)
    return R, M, M14.spray(420, 4)


def s_moon(S, T):
    """Over their shoulders and out through the glass: a small white moon with a wet beard."""
    S3.sky((-20, 52, 12), 11)
    R, M, P = far_moon()
    ye = K.pbr("hy", (1., .38, 0), .35, coat=.7)
    K.prim("cube", "h0", ye, None, loc=(0, .2, -.62), scale=(2.6, .5, .26), bevel=.16, size=2)
    z = S3.ziad((.80, -.55, -1.42), PI + .15)
    K.light("AREA", (-1.6, -2.8, 1.6), 50, (1, .85, .65), 1., (.4, -.5, .2))
    M14.matte()

    def anim(t, lt, u):
        R.rotation_euler = (.15, .25, .12 * t)
        bpy.context.view_layer.update()
        M14.spray_move(P, M["stripes"], R.matrix_world, t, h=2.3, size=.020, sp=.30, spread=.30)
        k = ease(seg(lt, .15, .6))
        hands(z, HANG, ((.30, -.62, 1.62, 0., .2), HANG[1]), k)
        K.face(z, brows=.5, jaw=0)
        S3.wear(z)
        cam((lerp(-.7, .1, ease(u)), lerp(-3.4, -2.6, u), lerp(.55, .42, u)), (lerp(.35, .05, u), 9, 1.25), lerp(26, 34, ease(u)), roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_leaks(S, T):
    """Burghi fills the picture, and a tiny leaking moon is in each of his eyes."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(0, 0)
    z.location.x = 1.0

    def anim(t, lt, u):
        C.act(t, T.amp(t, "B"), look=(.1 * math.sin(lt * 7), .15), wide=1., brow=-.9, nod=.04 * math.sin(lt * 14), tilt=.07 * math.sin(lt * 10), arms=(1.9 + .3 * math.sin(lt * 15), 1.9 - .3 * math.sin(lt * 15)), blink=9)
        hands(z, WHEEL)
        K.face(z, brows=.9, lids=.7, yaw=.3)
        S3.wear(z)
        cam((lerp(-.15, -.62, u), lerp(-2.3, -1.35, ease(u)), lerp(1.0, 1.24, u)), (-.52, .1, 1.22), 30, roll=lerp(.13, -.07, u))
        return {}
    return anim


def bottle():
    pr = [(.0, 0), (.040, 0), (.044, .012), (.044, .16), (.034, .20), (.016, .235), (.016, .275), (.0, .275)]
    n = 20
    v = [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z) for r, z in pr for i in range(n)]
    return K.mesh("bt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)], K.pbr("btm", (.02, .30, .62), .05, coat=1., emit=(.0, .16, .40), es=.25), None)


def s_bottles(S, T):
    """Tick: three hundred litre bottles. Tick: three hundred more. They march away over the ice to the horizon."""
    S3.sky((12, 52, 14), 10)
    g, h = S3.snow(flat=0, amp=.10, size=(34, 34), n=160)
    b = bottle()
    cap = K.prim("cylinder", "cp", K.pbr("cpm", (.95, .10, .03), .3, coat=.6), None, radius=.020, depth=.03, vertices=20)
    B = []
    for j in range(15):
        for i in range(20):
            B.append((b if not B else K.link(bpy.data.objects.new("bt", b.data)), cap if not B else K.link(bpy.data.objects.new("cp", cap.data)), (i - 9.5) * .21, j * .24, (i * 7 + j * 13) % 20 / 20))
    S3.lights(1.2, (0, 1.6, .3), (-3, -3, 3))
    beat = T.w(5, 2)

    def anim(t, lt, u):
        for o, c, x, y, k in B:
            q = min(1, max(0, (t - (beat - .75) - k * .55) / .20))
            z = h(x, y) + .04 + .55 * (1 - q) ** 2
            s = 1.45 * (q + .35 * math.sin(PI * q)) + 1e-4
            o.location, o.scale = (x, y, z), (s, s, s)
            c.location, c.scale = (x, y, z + .285 * s), (s, s, s)
        a = lerp(-.6, .5, ease(u))
        cam((3.5 * math.sin(a), 1.2 - lerp(3.4, 4.6, u) * math.cos(a), lerp(.55, 1.9, u)), (0, 1.3, .25), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def tub():
    """Claw-foot bath, white outside in, brass feet, filled over the edge."""
    E = K.empty("tub")
    wh, br = K.pbr("tw", (.95, .93, .90), .12, coat=1.), K.pbr("tb", (.95, .60, .18), .2, 1.)
    n, m = 72, 22
    v = []
    for j in range(m + 1):
        a = PI / 2 * j / m
        for i in range(n):
            b = 2 * PI * i / n
            f = math.sin(a) ** .45
            v.append((1.05 * f * math.cos(b), .58 * f * math.sin(b), .85 - .62 * math.cos(a) ** .55 + (.10 * (math.cos(b) ** 2) if j == m else 0)))
    o = K.mesh("t0", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], wh, E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .06
    for x in (-.62, .62):
        for y in (-.34, .34):
            K.tube("tf", [(x, y, .35), (x * 1.12, y * 1.2, .16), (x * 1.18, y * 1.25, .03)], .045, br, E, (1.3, .8, 1.2))
    K.tube("tp", [(1.05, 0, .55), (1.18, 0, 1.15), (1.02, 0, 1.32), (.84, 0, 1.22)], .04, br, E)
    w = K.prim("uv_sphere", "tww", K.pbr("twt", (.10, .60, .85), .04, coat=1., emit=(.02, .3, .5), es=.25), E, loc=(0, 0, .80), scale=(1.0, .54, .10), segments=80, ring_count=30)
    return E, w


def s_bath(S, T):
    """His idea of a lot of water: a bath in the middle of space, a brush, a duck, foam that floats off."""
    S3.sky((-15, 50, 10), 9)
    E, w = tub()
    b = S3.burghi()
    b.location = (-.25, 0, .10)
    r = random.Random(3)
    fm = K.pbr("fo", (.93, .96, 1), .15, coat=1., sss=.2)
    f = K.prim("uv_sphere", "fo", fm, None, segments=28, ring_count=18)
    F = [(f if i == 0 else K.link(bpy.data.objects.new("fo", f.data)), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.05, .15), r.uniform(0, 1), i % 3 == 0) for i in range(120)]
    S3.lights(1.2, (0, 0, .9), (-3, -3.6, 3))

    def anim(t, lt, u):
        E.rotation_euler = (.06 * math.sin(t * 1.4), .07 * math.sin(t * 1.1), 0)
        b.rotation_euler = (.06 * math.sin(t * 1.4), .07 * math.sin(t * 1.1), .1)
        q = math.sin(lt * 9)
        C.act(t, T.amp(t, "B"), look=(.2, .3), wide=.6, brow=.7, tilt=.10 * q, arms=(2.3 + .3 * q, .8), blink=lt - .8)
        for o, x, y, s, ph, up in F:
            k = (ph + t * .22) % 1 if up else 0
            o.location = (x * .86, y * .44 * math.sqrt(max(0, 1 - x * x)), .88 + s * .3 + 1.7 * k + .012 * math.sin(t * 2 + ph * 9))
            o.scale = (s * (1 - k) + 1e-4,) * 3
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-3.7, -3.2, u), lerp(1.9, 1.25, u)), (0, 0, 1.0), 28, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_pool(S, T):
    """The Olympic pool, afloat in space: lanes, blocks, and the water climbs to the brim while the clock runs two hours."""
    S3.sky((20, 60, 13), 12)
    R = K.empty("pool")
    tl, wh = K.pbr("pt", (.30, .80, .90), .25, coat=.8), K.pbr("pw", (.92, .92, .90), .3, coat=.5)
    L, B, D = 5., 2.5, .55                                      # 50 x 25 x ~2.7 m at one tenth
    K.prim("cube", "p0", tl, R, loc=(0, 0, -D - .05), scale=(L / 2, B / 2, .05), size=2)
    for s in (-1, 1):
        K.prim("cube", "p1", wh, R, loc=(0, s * (B / 2 + .06), -D / 2), scale=(L / 2 + .12, .06, D / 2 + .08), bevel=.03, size=2)
        K.prim("cube", "p2", wh, R, loc=(s * (L / 2 + .06), 0, -D / 2), scale=(.06, B / 2 + .12, D / 2 + .08), bevel=.03, size=2)
    for k in range(8):
        y = -B / 2 + B * (k + .5) / 8
        K.prim("cube", "p3", K.pbr("pl", (.02, .08, .30), .4), R, loc=(0, y, -D + .004), scale=(L / 2 - .25, .022, .004), size=2)
        K.prim("cube", "p4", K.pbr("pb", (1, .35, .02), .3, coat=.6), R, loc=(-L / 2 - .16, y, .11), scale=(.10, .085, .06), bevel=.02, size=2)
    ro = []
    r1, r2 = K.pbr("r1", (.9, .05, .04), .35, coat=.6), K.pbr("r2", (.95, .95, .92), .35, coat=.6)
    q0 = K.prim("uv_sphere", "ro", r1, R, segments=14, ring_count=8)
    q1 = K.prim("uv_sphere", "ro", r2, R, segments=14, ring_count=8)
    for k in range(1, 8):
        y = -B / 2 + B * k / 8
        for i in range(64):
            o = K.link(bpy.data.objects.new("ro", (q0 if i // 4 % 2 else q1).data), R)
            o.location, o.scale = (-L / 2 + L * (i + .5) / 64, y, 0), (.030, .020, .020)
            ro.append(o)
    q0.hide_render = q1.hide_render = True
    n = 90
    wa = K.pbr("pwa", (.02, .40, .68), .04, coat=1., alpha=.80, emit=(.0, .16, .30), es=.35)
    wt = K.mesh("pwt", [(-L / 2 + L * i / (n - 1), -B / 2 + B * j / (n - 1), 0) for j in range(n) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], wa, R)
    c = np.array([v.co[:] for v in wt.data.vertices], np.float32)
    J = S3.Jets(1500, [(3.6, .2, 3.2)], h=1., r0=.05, r1=.05, size=.03, glow_=0)
    CL = K.empty("clock", (-1.75, 1.7, .85))                      # a big round stopwatch behind the pool
    K.prim("cylinder", "c0", wh, CL, rot=(PI / 2, 0, 0), radius=.62, depth=.10, vertices=96, bevel=.03)
    K.prim("torus", "c1", K.pbr("cb", (.95, .60, .18), .2, 1.), CL, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), major_radius=.62, minor_radius=.05, major_segments=96)
    for k in range(12):
        a = k * PI / 6
        K.prim("cube", "c2", K.pbr("ck", (.03, .03, .05), .5), CL, loc=(.50 * math.sin(a), -.06, .50 * math.cos(a)), rot=(0, a, 0), scale=(.014, .006, .05), size=2)
    H = [K.empty("ch%d" % i, (0, -.075 - .01 * i, 0), CL) for i in range(2)]
    for h_, l, w_ in ((H[0], .28, .026), (H[1], .44, .015)):
        K.prim("cube", "c3", K.pbr("cr", (.85, .03, .03), .4), h_, loc=(0, 0, l / 2), scale=(w_, .006, l / 2), size=2)
    S3.lights(1.5, (0, 0, 0), (-3, -4, 4.5))
    t1 = max(T.w(7, 3), T.we(7) - .2) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .1, t1))
        z = lerp(-D + .02, -.03, k)
        v = c.copy()
        v[:, 2] = .018 * np.sin(c[:, 0] * 7 + t * 5) + .016 * np.sin(c[:, 1] * 9 - t * 4) + .05 * np.exp(-((c[:, 0] - 1.2) ** 2 + (c[:, 1]) ** 2) * 3) * np.sin(t * 19)
        wt.data.vertices.foreach_set("co", v.ravel())
        wt.data.update()
        wt.location.z = z
        for o in ro:
            o.location.z = z + .01
        # the stream arrives in an arc from the moon side
        s = (J.ph + t * 1.1) % 1
        p = np.stack([3.6 - 2.4 * s + J.d[:, 0] * .09, .2 - .2 * s + J.d[:, 1] * .09, 3.0 - .7 * s - (2.3 - z) * s * s], 1)
        vv = p[:, None, :] + J.c[None] * J.sz[:, None, None]
        J.o.data.vertices.foreach_set("co", vv.astype(np.float32).ravel())
        J.o.data.update()
        H[0].rotation_euler = (0, 2 * PI * 2 * k / 12, 0)
        H[1].rotation_euler = (0, 2 * PI * 2 * k, 0)
        R.rotation_euler = (0, 0, 0)
        cam((lerp(-3.3, 2.2, ease(u)), lerp(-4.4, -4.9, u), lerp(1.2, 2.9, u)), (0, 0, lerp(.15, -.05, u)), 26, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_ring(S, T):
    """The red telephone jumps on the dashboard like a fish."""
    K.world((.02, .015, .05), 1)
    S3.cab()
    P = S3.phone(None, (-.10, -.66, .98))
    r = [K.prim("torus", "rg%d" % i, K.pbr("rg", (1, .55, .1), .3, emit=(1, .45, .08), es=2.6), None, loc=(-.10, -.66, 1.18), rot=(PI / 2, 0, 0), major_radius=.3, minor_radius=.012, major_segments=64) for i in range(3)]

    def anim(t, lt, u):
        k = abs(math.sin(lt * 17))
        P["root"].location.z = .98 + .05 * k
        P["root"].rotation_euler = (0, .10 * math.sin(lt * 34), .1)
        P["set"].location.z = .20 + .07 * k
        P["set"].rotation_euler = (0, .16 * math.sin(lt * 37), 0)
        for i, o in enumerate(r):
            q = (lt * 1.6 + i / 3) % 1
            o.scale = (.6 + 1.6 * q,) * 3
            o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.2
            o.scale.z = max(1e-3, 1.2 * (1 - q))
        cam((lerp(-.65, .35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.55, 1.18, u)), (-.10, -.5, 1.10), 32, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_answer(S, T):
    """Ziad answers like a man who owns a very large company."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .35)
    P = S3.phone(None, (-.10, -.66, .98))
    H = P["set"]
    H.parent = None

    def anim(t, lt, u):
        hands(z, (WHEEL[0], (-.44, -.16, 1.62, -1.1, .3)), ((.52, -.50, 1.60, -1.2, .1), (-.44, -.16, 1.62, -1.1, .3)), ease(seg(lt, .9, 1.4)))
        K.face(z, brows=.7, lids=.2, jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt * 2), pitch=-.06, blink=lt - 1.)
        S3.wear(z)
        H.location = (.55 - .40, .25 - .12, -.22 + 1.60)
        H.rotation_euler = (0, PI / 2 + .15, .2)
        C.act(t, 0, look=(.9, .3), wide=.3, brow=.8, yaw=.45, tilt=.08, arms=(.2, 1.7), blink=lt - .6)
        cam((lerp(.95, -.35, ease(u)), lerp(-2.0, -2.35, u), lerp(1.10, 1.40, u)), (lerp(.45, .15, u), .1, 1.32), 29, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """Burghi leans into the picture from the side."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(.0, .25)

    def anim(t, lt, u):
        k = ease(seg(lt, 0, .3))
        b.location.x = lerp(-1.1, -.50, k)
        C.act(t, T.amp(t, "B"), look=(.8, .35), wide=.5, brow=.5, tilt=lerp(.5, .20, k), yaw=.25, arms=(.5, 1.1), blink=lt - .5)
        hands(z, WHEEL)
        K.face(z, brows=.8, lids=.5, yaw=.3)
        S3.wear(z)
        cam((lerp(-.95, -.35, u), lerp(-2.0, -1.65, ease(u)), 1.28), (-.42, .1, 1.18), 30, roll=lerp(-.12, .04, u))
        return {}
    return anim


def s_he(S, T):
    """Ziad's face loses its colour of a director."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .35)
    P = S3.phone(None, (-.10, -.66, .98))
    H = P["set"]
    H.parent = None

    def anim(t, lt, u):
        hands(z, (WHEEL[0], (-.44, -.16, 1.62, -1.1, .3)))
        K.face(z, brows=lerp(.3, 1., u), lids=lerp(.2, 1., u), jaw=T.amp(t, "Z"), yaw=.12, pitch=.03, blink=lt - .5)
        S3.wear(z)
        H.location = (.15, .13, 1.38)
        H.rotation_euler = (0, PI / 2 + .15, .2)
        C.act(t, 0, look=(.9, .3), wide=.6, yaw=.45, blink=9)
        cam((lerp(.15, .42, u), lerp(-1.75, -1.15, ease(u)), lerp(1.30, 1.44, u)), (.50, .1, 1.45), 33, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_cable(S, T):
    """The curly cable leaves by the window, crosses the whole sky and is plugged into the planet."""
    sat = Vector((10, 40, 8))
    S3.sky(tuple(sat), 11)
    W = S3.van()
    W["root"].location, W["root"].rotation_euler = (-1.6, 3.2, -1.2), (0, 0, PI - .35)
    a, b = Vector((-.9, 2.9, .4)), sat + Vector((-3.0, -9.6, .6))
    pts = []
    for k in range(320):
        q = k / 319
        p = a.lerp(b, q) + Vector((0, 0, -3.2 * math.sin(PI * q)))
        r = .12 + .35 * q
        pts.append(p + Vector((math.cos(k * .95) * r, 0, math.sin(k * .95) * r)))
    cu = bpy.data.curves.new("cbl", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", .032, 3
    sp = cu.splines.new("NURBS")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1)
        sp.points[i].radius = 1 + 2.2 * i / len(pts)
    sp.use_endpoint_u = True
    cu.materials.append(K.pbr("cbm", (.85, .02, .02), .3, coat=.8, emit=(.5, .01, .01), es=.4))
    K.link(bpy.data.objects.new("cbl", cu))
    K.prim("cylinder", "plg", K.pbr("plm", (.85, .02, .02), .3, coat=.8), None, loc=b, rot=(PI / 2, 0, 0), radius=.9, depth=.7, vertices=48, bevel=.15)
    S3.lights(1.2, (-1.4, 3, 0), (-5, -3, 3))

    def anim(t, lt, u):
        S3.van_move(W, t, thrust=.4)
        W["root"].location.z = -1.2 + .08 * math.sin(t * 2)
        k = ease(u)
        cam((lerp(-3.6, 1.4, k), lerp(-2.6, 1.0, k), lerp(-.4, 2.6, k)), tuple(Vector((-1.2, 3.2, -.3)).lerp(sat, ease(min(1, u * 1.35)))), lerp(24, 27, u), roll=lerp(-.14, .08, u))
        return {}
    return anim
