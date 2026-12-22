"""FILM 3, scene 14: goodbye, Cassini. The film goes quiet.

Lines: 0 B she died? the witness? | 1 Z her fuel had nearly run out, and the scientists feared she might fall on this moon | 2 Z so they sent her to Saturn, to burn | 3 B to protect the tap? |
4 Z to protect whoever may be in it | 5 Z and she went on sending to us, until the last moment | 6 B and what was the last letter? | 7 Z science. she went on measuring Saturn's air as she fell |
8 B even while she fell... she worked | 9 B my eye is leaking | 10 Z do not mend it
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
    from f303_powder import field, pair
    from f306_ring import space, plume
    from mathutils import Euler, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 7, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cap)), dict(t0=w(1) - .3, f=live(s_drip)), dict(t0=w(1, 3) - .3, f=live(s_drift)), dict(t0=w(2) - .3, f=live(s_turn)), dict(t0=w(2, 3) - .3, f=live(s_plunge)),
            dict(t0=w(3) - .3, f=live(s_ask)), dict(t0=w(4) - .3, f=live(s_guard)), dict(t0=w(5) - .3, f=live(s_send)), dict(t0=w(5, 3) - .3, f=live(s_line)), dict(t0=w(6) - .3, f=live(s_what)),
            dict(t0=w(7) - .3, f=live(s_clouds)), dict(t0=w(7, 5) - .3, f=live(s_fall)), dict(t0=w(8) - .3, f=live(s_star)), dict(t0=w(9) - .3, f=live(s_tear)), dict(t0=w(10) - .3, f=live(s_arm))]


def cap():
    """Burghi's cap, by itself."""
    E = K.empty("cap")
    rd = K.pbr("cpr", (.85, .05, .04), .5, coat=.3)
    o = K.prim("uv_sphere", "c0", rd, E, scale=(.27, .27, .20), segments=64, ring_count=44)
    K.keep(o, lambda c: c.z > -.05)
    K.prim("cylinder", "c1", rd, E, loc=(0, -.20, -.005), scale=(1, 1.15, 1), radius=.20, depth=.03, vertices=64, bevel=.012)
    K.prim("uv_sphere", "c2", rd, E, loc=(0, 0, .20), scale=(.03, .03, .02), segments=20, ring_count=14)
    return E


def bare_head():
    """Burghi with his cap in his claws. Returns (robot, cap)."""
    b = S3.burghi()
    for o in bpy.data.objects["b_head"].children:
        if o.name.split(".")[0] == "cap":
            for q in o.children_recursive:
                q.hide_render = True
    c = cap()
    c.scale = (.85,) * 3
    return b, c


def s_cap(S, T):
    """He takes off his cap."""
    g, h, F = field(141., sat=(17, 55, 14), r=11.)
    b, c = bare_head()
    b.location, b.rotation_euler = (0, 0, h(0, 0)), (0, 0, .1)
    S3.lights(.85, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .35, .95))
        p = Vector((0, .02, h(0, 0) + 1.50)).lerp(Vector((.02, -.50, h(0, 0) + .84)), k)
        p.z += .22 * math.sin(PI * k)
        p.y -= .15 * math.sin(PI * k)
        c.location, c.rotation_euler = p, (.95 * k, 0, .1)
        C.act(t, T.amp(t, "B") * .7, look=(.1, lerp(.4, -.2, k)), wide=.3, brow=-.8, nod=.10 * k, tilt=.08, arms=(lerp(1.9, 1.3, k),) * 2, blink=lt - 1.4)
        cam((lerp(-.9, .35, ease(u)), lerp(-2.9, -2.3, u), lerp(1.2, 1.15, u)), (0, 0, 1.12), 29, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_drip(S, T):
    """A glass gauge on gold foil: the last blue finger of fuel runs down."""
    space()
    X = S3.cassini(1.5)
    X["root"].location, X["root"].rotation_euler = (1.35, 1.6, -.3), (.35, .1, -.5)
    E = K.empty("tank", (-.35, -.2, 0))
    st = K.pbr("st", (.75, .77, .8), .18, 1.)
    gl = K.pbr("gt", (.75, .92, 1), .04, coat=1., alpha=.16)
    K.prim("cylinder", "g0", gl, E, radius=.34, depth=1.5, vertices=80)
    for z in (-.80, .80):
        K.prim("cylinder", "g1", st, E, loc=(0, 0, z), radius=.42, depth=.16, vertices=80, bevel=.03)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.prim("cylinder", "g2", st, E, loc=(.39 * math.cos(a), .39 * math.sin(a), 0), radius=.018, depth=1.6, vertices=16)
    for i in range(11):
        K.prim("cube", "tk", K.pbr("tkm", (.95, .95, .95), .4, emit=(1, 1, 1), es=.4), E, loc=(0, -.345, -.62 + .124 * i), scale=(.09 if i % 5 == 0 else .05, .004, .006), size=2)
    fu = K.pbr("fu", (.10, .55, 1), .04, coat=1., emit=(.03, .35, .9), es=.9)
    q = K.prim("cylinder", "fl", fu, E, radius=.31, depth=1., vertices=80)
    rd = K.pbr("rl", (1, .05, .02), .3, emit=(1, .03, .01), es=5)
    L = K.prim("uv_sphere", "wl", rd, E, loc=(0, -.10, .95), scale=(.09,) * 3, segments=30, ring_count=20)
    P = K.light("POINT", (-.35, -.6, 1.0), 20, (1, .08, .03), .1)
    K.light("AREA", (-3, -4, 3), 380, (1, .94, .84), 1.8, (0, 0, 0))
    K.light("AREA", (3, -2, -1), 120, (.45, .3, 1), 1.8, (0, 0, 0))

    def anim(t, lt, u):
        k = lerp(.22, .035, u)
        q.scale, q.location = (1, 1, 1.5 * k), (0, 0, -.72 + .75 * k)
        q.rotation_euler = (.04 * math.sin(t * 3), .05 * math.sin(t * 2.3), 0)
        on = .5 + .5 * math.sin(lt * 7)
        L.scale = (.08 + .02 * on,) * 3
        P.data.energy = 26 * on
        cam((lerp(-1.7, .8, ease(u)), lerp(-3.6, -2.8, u), lerp(.8, .1, u)), (lerp(-.1, -.2, u), 0, lerp(.1, -.15, u)), 28, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_drift(S, T):
    """What they feared: a tired ship tumbles, and the small moon with its fountains is exactly in the way."""
    space()
    X = S3.cassini(.55)
    M = K.empty("mn", (2.6, 7, -.6))
    M14.moon(M, 1.7)
    J = plume(M, 7000, 3.6, 1.2, 1.7, es=1.4)
    dt = K.pbr("dtm", (1, .25, .08), .4, emit=(1, .12, .03), es=2.6)
    D = [K.prim("uv_sphere", "dt", dt, None, scale=(.03,) * 3, segments=14, ring_count=10) for _ in range(16)]
    K.light("SUN", (0, 0, 0), 3.0, (1, .95, .86), .02, (.6, .7, -.4))
    K.light("AREA", (-3, -3, 3), 130, (1, .94, .84), 1.4, (-1, 0, 0))
    M14.matte()

    def anim(t, lt, u):
        J(t, 1., .028)
        p = Vector((lerp(-1.6, -.4, u), lerp(-.6, 1.2, u), lerp(1.2, .55, u)))
        X["root"].location = p
        X["root"].rotation_euler = (1.1 + lt * .5, .4 + lt * .35, lt * .4)
        e = Vector((2.3, 5.4, -.2))
        for i, o in enumerate(D):
            q = (i + (lt * 3) % 1) / 16
            o.location = p.lerp(e, .15 + .85 * q) + Vector((0, 0, .35 * math.sin(PI * q)))
        cam((lerp(-2.8, -1.0, ease(u)), lerp(-5.6, -4.8, u), lerp(.4, 1.6, u)), (lerp(.1, .7, u), 2, .2), 26, roll=lerp(.14, -.10, u))
        return {}
    return anim


def s_turn(S, T):
    """She turns her white dish slowly away from the moon, towards the gold."""
    S3.sky((8, 34, 2), 13)
    X = S3.cassini(1.)
    K.light("AREA", (-4, -4, 4), 420, (1, .94, .84), 2, (0, 0, .5))
    K.light("AREA", (3, 3, .5), 520, (1, .55, .15), 3, (0, 0, .5))
    f = K.pbr("fjt", (.6, .85, 1), .4, emit=(.35, .70, 1), es=4)
    FJ = [K.prim("cone", "fj", f, X["root"], loc=(x, 0, -1.02), rot=(PI, 0, 0), radius1=.05, radius2=.005, depth=.4, vertices=24) for x in (-.14, .14)]

    def anim(t, lt, u):
        k = ease(seg(u, .05, .9))
        X["root"].location = (lerp(-.4, .3, k), 0, .05 * math.sin(t))
        X["root"].rotation_euler = (lerp(.9, -.75, k), lerp(-.2, .35, k), lerp(-.6, .5, k))
        for i, o in enumerate(FJ):
            b = seg(lt, .1, .3) * (1 - seg(u, .6, .8))
            o.scale = (1, 1, b * (1 + .2 * math.sin(t * 50 + i)) + 1e-3)
        cam((lerp(-2.6, 1.0, ease(u)), lerp(-4.6, -5.6, u), lerp(1.0, 1.7, u)), (0, 0, .3), 26, roll=lerp(-.14, .06, u))
        return {}
    return anim


def trail(n=60, w=.10, col=(1, .45, .08), es=5.):
    m = K.pbr("trl", col, .4, emit=col, es=es)
    return K.mesh("trail", [(0, 0, 0)] * (n * 8), [(8 * i + j, 8 * i + (j + 1) % 8, 8 * (i + 1) + (j + 1) % 8, 8 * (i + 1) + j) for i in range(n - 1) for j in range(8)], m, None)


def trail_move(o, path, k0, k1, w, n=60):
    v = []
    for i in range(n):
        q = i / (n - 1)
        p, p2 = path(lerp(k0, k1, q)), path(lerp(k0, k1, q) + .004)
        d = (p2 - p).normalized()
        a = d.orthogonal().normalized()
        b = d.cross(a)
        r = w * q ** 1.4
        for j in range(8):
            t = 2 * PI * j / 8
            v.append(p + (a * math.cos(t) + b * math.sin(t)) * r)
    o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
    o.data.update()


def s_plunge(S, T):
    """One thin line of fire on the face of the giant."""
    space()
    R = K.empty("sat", (0, 6, 0))
    M14.saturn(R, 4.2)
    R.rotation_euler = (-.10, .22, 0)
    path = lambda q: Vector((lerp(-4.6, .9, q), lerp(-1.8, 2.05, q), lerp(2.9, .75, q) + .55 * math.sin(PI * q)))
    O, I = trail(col=(1, .35, .05), es=4.), trail(col=(1, .85, .55), es=9.)
    hd = K.prim("uv_sphere", "hd", K.pbr("hdm", (1, .95, .8), .3, emit=(1, .85, .6), es=16), None, segments=24, ring_count=16)
    L = K.light("POINT", (0, 0, 0), 60, (1, .6, .25), .1)
    K.light("SUN", (0, 0, 0), 2.4, (1, .92, .80), .02, (.75, .75, -.25))
    M14.matte()

    def anim(t, lt, u):
        k = lerp(.10, 1., u ** .9)
        trail_move(O, path, max(0, k - .55), k, .055)
        trail_move(I, path, max(0, k - .22), k, .030)
        hd.location = L.location = path(k)
        s = .055 * (1 + .25 * math.sin(t * 40)) * (1 - .4 * u)
        hd.scale = (s, s, s)
        L.location.y -= .3
        cam((lerp(-2.4, 1.0, ease(u)), lerp(-9.0, -7.8, u), lerp(1.2, .6, u)), (lerp(-.9, .2, u), 2, .55), 27, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_ask(S, T):
    """The cap goes round and round in his claws."""
    g, h, F = field(142., sat=(-16, 55, 14), r=11.)
    b, c = bare_head()
    b.location, b.rotation_euler = (0, 0, h(0, 0)), (0, 0, -.1)
    S3.lights(.85, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        c.location, c.rotation_euler = (.02, -.50, h(0, 0) + .84), (1.0, 0, lt * 1.6)
        C.act(t, T.amp(t, "B") * .7, look=(.4, .4), wide=.2, brow=-.7, tilt=-.12, nod=.04, arms=(1.3, 1.3), blink=lt - .7)
        cam((lerp(.9, -.3, ease(u)), lerp(-2.5, -2.1, u), lerp(1.0, 1.15, u)), (0, 0, 1.10), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_guard(S, T):
    """A glass bell over a very small moon, and Ziad's two white gloves round it like a candle in the wind."""
    g, h, F = field(143., sat=(15, 55, 13), r=11.)
    z = S3.ziad((0, 0, h(0, 0)), 0)
    M = K.empty("mn")
    M14.moon(M, .13)
    J = plume(M, 1800, .42, .12, .13, es=1.6)
    L = K.light("POINT", (0, -.62, h(0, 0) + 1.2), 9, (.35, .8, 1), .1)
    S3.lights(.8, (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        hands(z, ((.17, -.50, 1.08, .6, 1.), (-.17, -.50, 1.08, .6, 1.)))
        p = Vector((0, -.58, h(0, 0) + 1.20 + .02 * math.sin(t * 1.6)))
        M.location, M.rotation_euler = p, (0, 0, t * .4)
        J(t, 1., .0035)
        L.location = p + Vector((0, -.12, .12))
        K.face(z, brows=.4, lids=-.1, jaw=T.amp(t, "Z"), pitch=.18, yaw=0, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.6, -1.9, u), lerp(1.55, 1.4, u)), (0, -.1, 1.42), 29, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_send(S, T):
    """The dish glows red at its edge, the arm bends, and still ring after ring goes out towards home."""
    K.world((.10, .035, .010), 1)
    V.glow("wa", (1, .38, .05), .70, (0, 16, -4), (18, 2, 7))
    V.glow("wb", (.30, .06, .35), .50, (0, 18, 7), (20, 2, 6))
    X = S3.cassini(1.)
    rm = K.pbr("rg", (.4, .85, 1), .4, emit=(.25, .70, 1), es=4)
    RG = [K.prim("torus", "rg", rm, X["root"], major_radius=1., minor_radius=.012, major_segments=110) for _ in range(5)]
    ho = K.pbr("hot", (1, .3, .05), .4, emit=(1, .22, .02), es=3.5)
    K.prim("torus", "he", ho, X["root"], loc=(0, 0, 1.28), major_radius=1.0, minor_radius=.022, major_segments=110)
    n = 700
    r = np.random.default_rng(2)
    p0 = np.stack([r.uniform(-1.2, 1.2, n), r.uniform(-1.2, 1.2, n), r.random(n)], 1)
    sz = r.uniform(.008, .022, n)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 5), (0, 0, -5)], np.float32)
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    o = K.mesh("sp", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in e) for k in range(n) for e in f], K.pbr("spf", (1, .6, .2), .4, emit=(1, .40, .06), es=5), None, smooth=False)
    K.light("AREA", (0, -1.5, -3.4), 420, (1, .40, .08), 2, (0, 0, 0))
    K.light("AREA", (-3, -4, 4), 260, (1, .85, .75), 2, (0, 0, .5))

    def anim(t, lt, u):
        w_ = .02 + .03 * u
        X["root"].location = (w_ * math.sin(t * 51), 0, w_ * math.sin(t * 43))
        X["root"].rotation_euler = (.30 + .02 * math.sin(t * 37), .16 + .02 * math.sin(t * 29), .3 * math.sin(lt * .7))
        X["boom"].rotation_euler = (0, -.30 * u - .05 * math.sin(t * 33), 0)
        for i, q in enumerate(RG):
            k = (i / 5 + t * .6) % 1
            q.location = (0, 0, 1.7 + 5 * k)
            q.scale = (.3 + .9 * k,) * 2 + (1,)
        p = p0.copy()
        p[:, 2] = -1.4 + 5.5 * ((p0[:, 2] + t * 1.5) % 1)
        p[:, :2] *= (.6 + .22 * np.maximum(0, p[:, 2] + 1))[:, None]
        o.data.vertices.foreach_set("co", (p[:, None] + c[None] * sz[:, None, None]).astype(np.float32).ravel())
        o.data.update()
        cam((lerp(-2.6, 1.7, ease(u)), lerp(-5.6, -4.8, u), lerp(-.8, .9, u)), (0, 0, .75), 25, roll=lerp(.18, -.12, u))
        return {}
    return anim


def s_line(S, T):
    """On a dark screen a green heart line, beat after beat. Then it is straight."""
    K.world((.004, .008, .010), 1)
    K.prim("cube", "sc", K.pbr("scr", (.004, .020, .018), .25, coat=.7), None, loc=(0, .10, 0), scale=(2.4, .05, 1.35), bevel=.05, size=2)
    K.prim("cube", "fr", K.pbr("frm", (.10, .11, .13), .4, .3, coat=.4), None, loc=(0, .20, 0), scale=(2.6, .10, 1.55), bevel=.08, size=2)
    gd = K.pbr("gd", (.02, .16, .12), .5, emit=(.01, .12, .08), es=.8)
    for i in range(13):
        K.prim("cube", "g", gd, None, loc=(-2.2 + 4.4 * i / 12, .045, 0), scale=(.004, .004, 1.2), size=2)
    for i in range(8):
        K.prim("cube", "g", gd, None, loc=(0, .045, -1.15 + 2.3 * i / 7), scale=(2.25, .004, .004), size=2)
    n = 420
    o = K.mesh("wv", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("wvm", (.2, 1, .5), .4, emit=(.08, 1, .35), es=6), None, smooth=False)
    hd = K.prim("uv_sphere", "hd", K.pbr("hdg", (.8, 1, .9), .3, emit=(.6, 1, .75), es=14), None, scale=(.035,) * 3, segments=20, ring_count=14)
    G = V.glow("gg", (.05, .9, .4), .16, (0, .02, 0), (2.2, .05, .9))
    dk = K.pbr("dsk", (.05, .05, .06), .35, coat=.5)
    K.prim("cube", "ds", dk, None, loc=(0, -.9, -1.75), scale=(3.4, 1.1, .08), bevel=.03, size=2)
    cu = K.pbr("cm", (.95, .93, .86), .2, coat=.9)
    K.prim("cylinder", "cp", cu, None, loc=(1.75, -.8, -1.52), radius=.16, depth=.34, vertices=50, bevel=.02)
    K.light("AREA", (0, -.6, .1), 26, (.10, 1, .45), 1.6, (0, -2, -1.6))
    K.light("AREA", (-3, -3, 3), 60, (.6, .7, 1), 1.6, (0, 0, 0))
    e = T.we(5) - T.w(5, 3) + .1

    def beat(x):
        q = (x * 1.35) % 1
        return .13 * math.exp(-((q - .30) / .035) ** 2) - .22 * math.exp(-((q - .46) / .016) ** 2) + .95 * math.exp(-((q - .50) / .018) ** 2) - .34 * math.exp(-((q - .545) / .018) ** 2) + .17 * math.exp(-((q - .74) / .05) ** 2)

    def anim(t, lt, u):
        v = []
        z = 0
        for i in range(n):
            x = i / (n - 1)
            s = lt * .85 + x * 1.0 - .55                       # time along the paper
            z = beat(s + 5) * (1 if s < e * .85 else 0)
            v += [(-2.2 + 3.9 * x, .03, z * .85 - .012), (-2.2 + 3.9 * x, .03, z * .85 + .020)]
        o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        o.data.update()
        hd.location = (1.7, .02, z * .85)
        cam((lerp(-1.0, .5, ease(u)), lerp(-4.6, -3.6, u), lerp(.5, .1, u)), (lerp(-.1, .45, u), 0, -.08), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_what(S, T):
    """The question, very small, from a very small figure under a very big sky."""
    g, h, F = field(144., sat=(0, 60, 17), r=17.)
    z, b = pair(h, .42, 0, .15, 0)
    for o in b.children_recursive:
        o.hide_render = True
    b.hide_render = True
    z.location = (.45, 0, h(.45, 0))
    q, c = bare_head()
    q.location, q.rotation_euler = (-.42, .05, h(-.42, 0)), (0, 0, -.35)
    S3.lights(.85, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG)
        K.face(z, brows=.2, yaw=-.2, pitch=-.20, blink=lt - 1.)
        S3.wear(z)
        c.location, c.rotation_euler = (-.58, -.42, h(-.42, 0) + .84), (1.0, 0, -.3)
        C.act(t, T.amp(t, "B") * .7, look=(.6, .8), wide=.2, brow=-.6, nod=-.10, arms=(1.3, 1.3), blink=lt - .6)
        cam((lerp(-1.6, .4, ease(u)), lerp(-4.0, -5.2, u), lerp(.8, .9, u)), (0, 0, lerp(1.25, 1.75, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def cloudsea(seed=3):
    """The top of Saturn's air: rolling gold cloud under an amber sky."""
    K.world((.30, .11, .025), 1)
    V.glow("sk", (1, .50, .10), .85, (0, 60, 2), (70, 2, 10))
    V.glow("sk2", (.45, .10, .30), .55, (0, 64, 24), (70, 2, 16))
    m = K.pbr("clo", (1, .62, .26), .85, col2=(.78, .32, .10), cscale=1.2, sss=.4, bump=.3, bscale=2)
    o = K.terrain("clouds", m, (90, 90), 280, lambda x, y: 2.2 * K.fbm(x * .11, y * .16, seed, 6) + .9 * abs(K.fbm(x * .30, y * .38, seed + 4, 5)))
    o.location = (0, 30, -5.5)
    K.light("SUN", (0, 0, 0), 2.6, (1, .82, .55), .06, (.45, -.55, -.45))
    return o


def s_clouds(S, T):
    """Below her: a sea of golden cloud no eye had ever been so near to. She takes notes."""
    cl = cloudsea()
    X = S3.cassini(.8)
    path = lambda q: Vector((lerp(-5.5, 0, q), lerp(9., 0, q), lerp(4.4, 0, q)))
    O = trail(col=(1, .40, .06), es=4)
    K.light("AREA", (-3, -4, 4), 260, (1, .92, .80), 2, (0, 0, .3))
    K.light("POINT", (.3, -.6, -1.0), 50, (1, .45, .1), .3)

    def anim(t, lt, u):
        cl.location.x = -4 * u
        trail_move(O, path, .10, .93, .22)
        w_ = .025
        X["root"].location = (w_ * math.sin(t * 47), 0, w_ * math.sin(t * 41))
        X["root"].rotation_euler = (.55 + .02 * math.sin(t * 31), .35, lerp(-.4, .1, u))
        cam((lerp(2.8, -1.6, ease(u)), lerp(-4.8, -4.2, u), lerp(1.6, 1.0, u)), (0, 1, lerp(.2, .1, u)), 24, roll=lerp(-.16, .10, u))
        return {}
    return anim


def s_fall(S, T):
    """She comes apart gently, like a dandelion, and every piece is a spark."""
    cl = cloudsea(6.)
    X = S3.cassini(.42)
    r = random.Random(4)
    m = K.pbr("spk", (1, .85, .5), .3, emit=(1, .62, .18), es=9)
    SP = [(K.prim("uv_sphere", "sk", m, None, segments=10, ring_count=7), Vector((r.gauss(0, 1), r.gauss(0, .7), r.gauss(0, 1))), r.uniform(.012, .038), r.random()) for _ in range(130)]
    path = lambda q: Vector((lerp(-7, 0, q), lerp(8, 0, q), lerp(6.5, 0, q)))
    O = trail(col=(1, .50, .10), es=5)
    G = V.glow("hg", (1, .70, .35), .60, (0, .7, 0), (.9, .5, .9))
    d = max(.7, (T.we(7) - T.w(7, 5)) * .55)

    def anim(t, lt, u):
        k = seg(lt, d, d + 1.6)
        p = Vector((lerp(-1.0, .9, u), 0, lerp(1.0, -.9, u)))
        trail_move(O, lambda q: path(q) + p, .10, .97, .13 * (1 - .8 * k))
        X["root"].location = p
        X["root"].rotation_euler = (.6 + lt * .5, .4, lt * .8)
        X["root"].scale = (.42 * (1 - ease(k)) + 1e-3,) * 3
        G.location = p + Vector((0, .6, 0))
        for o, d_, s, ph in SP:
            o.location = p + d_ * (.10 + 1.5 * ease(k)) + Vector((-.6, .3, .55)) * k * (.4 + ph)
            o.scale = (s * seg(k, 0, .08) * (1 - seg(k, .45 + .4 * ph, 1)) + 1e-5,) * 3
        cam((lerp(-1.8, 1.3, ease(u)), lerp(-5.6, -5.0, u), lerp(.9, .4, u)), (lerp(-.4, .4, u), 0, lerp(.6, -.2, u)), 26, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_star(S, T):
    """Two backs. A thread of light goes out, high over the rings."""
    S3.sky((0, 60, 19), 17)
    g, h = S3.snow(145., amp=.8)
    F = S3.Flakes(400, ((-5, 5), (-3.5, 7), (0, 5)), 5)
    z = S3.ziad((.42, 0, h(.42, 0)), PI)
    b, c = bare_head()
    b.location, b.rotation_euler = (-.42, .05, h(-.42, 0)), (0, 0, PI)
    path = lambda q: Vector((lerp(-24, -3.0, q), 50, lerp(31, 21.5, q)))
    O = trail(col=(1, .62, .25), es=7)
    S3.lights(.7, (0, 0, 1.1))
    K.light("AREA", (0, 5, 5), 260, (1, .60, .25), 3, (0, 0, 1))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(u, 0, .7))
        trail_move(O, path, max(0, k - .5), k + .001, .26 * (1 - seg(u, .65, .95)) + 1e-4)
        hands(z, HANG)
        K.face(z, pitch=-.30)
        S3.wear(z)
        c.location, c.rotation_euler = (-.42, .48, h(-.42, 0) + .80), (-.9, 0, 0)
        C.act(t, T.amp(t, "B") * .6, look=(0, .8), nod=-.22, arms=(1.3, 1.3), tilt=.08)
        cam((lerp(-.7, .5, ease(u)), lerp(-4.2, -5.4, u), lerp(1.2, .95, u)), (0, 0, lerp(1.6, 2.15, u)), 24, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_tear(S, T):
    """One round blue drop at the edge of his eye. In this gravity it takes its time."""
    g, h, F = field(146., sat=(16, 55, 14), r=11.)
    b, c = bare_head()
    b.location = (0, 0, h(0, 0))
    wt = K.pbr("wt", (.30, .78, 1), .02, coat=1., emit=(.03, .28, .48), es=.8)
    D = K.prim("uv_sphere", "dr", wt, None, segments=40, ring_count=28)
    S3.lights(.85, (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        C.act(t, T.amp(t, "B") * .7, look=(-.1, -.1 - .3 * u), wide=.4, brow=-1., tilt=.10, nod=.05, arms=(.2, lerp(.2, 1.9, ease(seg(lt, .4, 1.)))), blink=lt - 1.2)
        q = seg(lt, .1, .9)
        f = max(0, lt - .9)
        D.location = (.205, -.36 - .03 * f, h(0, 0) + 1.13 - .10 * f - .05 * q)
        s = .045 * ease(q) + 1e-4
        D.scale = (s, s, s * (1.15 + .2 * f))
        cam((lerp(.8, .1, ease(u)), lerp(-1.9, -1.35, u), lerp(1.15, 1.2, u)), (.02, 0, 1.17), 31, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_arm(S, T):
    """Ziad's glove on his shoulder. Nobody says anything clever."""
    g, h, F = field(147., sat=(-5, 60, 16), r=15.)
    z = S3.ziad((.40, 0, h(.40, 0)), .12)
    b, c = bare_head()
    b.location, b.rotation_euler = (-.36, -.05, h(-.36, 0)), (0, 0, .10)
    S3.lights(.85, (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .7))
        hands(z, HANG, (HANG[0], (-.52, -.10, lerp(1.0, .98, k), .3, .2)), k)
        K.face(z, brows=.35, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.35, pitch=.12, blink=lt - .9)
        S3.wear(z)
        c.location, c.rotation_euler = (-.34, -.52, h(-.36, 0) + .82), (1.0, 0, .1)
        C.act(t, 0, look=(.5, .5), wide=.1, brow=-.5, tilt=.14 * k, arms=(1.3, 1.3), blink=lt - .5)
        cam((lerp(-.7, .3, ease(u)), lerp(-3.0, -3.8, u), lerp(1.2, 1.1, u)), (0, 0, lerp(1.2, 1.45, u)), 27, roll=lerp(.04, -.03, u))
        return {}
    return anim
