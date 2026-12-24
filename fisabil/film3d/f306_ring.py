"""FILM 3, scene 6: the stolen ring.

Lines: 0 B Ziad! I am standing on the water! In space! | 1 Z you are in Saturn's ring, and this moon is the one that makes it | 2 B this little one makes the ring? out of the leak? | 3 Z and in 2023 the Webb telescope looked at it |
4 Z and it saw a cloud of water nearly ten thousand kilometres long | 5 B this small moon! its cloud is twenty times longer than itself | 6 Z back to work | 7 B how do I come back? | 8 Z wait, the moon will pass by you in a while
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
    from f303_powder import field
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "NASA"), (3, 5, "ESA / Webb")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_surf)), dict(t0=w(0, 5) - .2, f=live(s_wide)), dict(t0=w(1) - .3, f=live(s_radio)), dict(t0=w(1, 4) - .3, f=live(s_brush)), dict(t0=w(2) - .3, f=live(s_tiny)),
            dict(t0=w(3) - .65, f=live(s_webb)), dict(t0=w(3, 2) - .2, f=live(s_mirror)), dict(t0=w(4) - .3, f=live(s_cloud)), dict(t0=w(5) - .3, f=live(s_flea)), dict(t0=w(5, 3) - .2, f=live(s_twenty)),
            dict(t0=w(6) - .3, f=live(s_work)), dict(t0=w(7) - .3, f=live(s_how)), dict(t0=w(8) - .3, f=live(s_stop)), dict(t0=w(8, 1) - .1, f=live(s_bus))]


def space(sat=None, r=9.):
    if sat:
        return S3.sky(sat, r)
    K.world((.010, .008, .034), 1)
    M14.stars()
    V.glow("w1", (.40, .08, .70), .28, (-10, 30, 6), (22, 2, 14))
    V.glow("w2", (.02, .35, .60), .22, (12, 32, -3), (18, 2, 14))


class Ice:
    """The E ring up close: a flat river of ice grains that slides past."""

    def __init__(s, n, box, seed=1, size=(.008, .03), big=0):
        r = np.random.default_rng(seed)
        s.b = box
        s.p = np.stack([r.uniform(a, b, n) for a, b in box], 1).astype(np.float32)
        s.z = r.uniform(*size, n) * (1 + 1.5 * (r.random(n) < .06))
        s.k = r.uniform(.8, 1.2, n)
        c = np.array([(1, .1, 0), (-1, 0, .2), (0, 1, .1), (.1, -1, 0), (0, .2, 1.2), (.1, 0, -1.1)], np.float32)
        t = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
        a = r.uniform(0, 2 * PI, n)
        R = np.stack([np.stack([np.cos(a), -np.sin(a), 0 * a], 1), np.stack([np.sin(a), np.cos(a), 0 * a], 1), np.stack([0 * a, 0 * a, 0 * a + 1], 1)], 1)
        s.c = np.einsum("nij,kj->nki", R, c) * s.z[:, None, None]
        s.o = K.mesh("icegr", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in f) for k in range(n) for f in t], K.pbr("ig", (.80, .94, 1), .15, coat=.8, emit=(.45, .75, 1), es=.35), None, smooth=False)

    def move(s, t, v=(1.2, 0, 0)):
        p = s.p.copy()
        for i in range(3):
            a, b = s.b[i]
            p[:, i] = a + (p[:, i] - a + t * v[i] * s.k) % (b - a)
        s.o.data.vertices.foreach_set("co", (p[:, None] + s.c).astype(np.float32).ravel())
        s.o.data.update()


def shard(r=.8, seed=1, flat=.35):
    """One slab of ring ice."""
    o = K.prim("ico_sphere", "slab", K.pbr("slb", (.62, .88, 1), .10, coat=1., sss=.3, bump=.15, bscale=5), None, scale=(1, 1, 1), subdivisions=2)
    q = random.Random(seed)
    for v in o.data.vertices:
        k = 1 + q.uniform(-.16, .16)
        v.co = (v.co.x * r * k, v.co.y * r * .55 * k, v.co.z * r * flat * k * (.35 if v.co.z > 0 else 1))
    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    return o


def s_surf(S, T):
    """He surfs on a slab of ice down a river of diamonds."""
    space((14, 40, 7), 13)
    b = S3.burghi()
    D = shard(.95, 3)
    G = Ice(9000, ((-9, 9), (-3.5, 26), (-1.6, .25)), 2)
    S3.lights(1.1, (0, 0, .9))
    K.light("AREA", (0, -1, -1.6), 160, (.3, .85, 1), 3, (0, 0, .5))

    def anim(t, lt, u):
        G.move(t, (-3.4, 0, 0))
        a = .16 * math.sin(t * 3.1)
        z = .10 * math.sin(t * 2.6)
        D.location, D.rotation_euler = (0, 0, z - .05), (0, a, .15)
        b.location, b.rotation_euler = (0, 0, z + .03), (0, a * .8, .5)
        q = math.sin(t * 6)
        C.act(t, T.amp(t, "B"), look=(-.4, .2 + .3 * q), wide=.9, brow=.8, tilt=-a, arms=(1.35 + .35 * q, 1.35 - .35 * q), blink=lt - .9)
        cam((lerp(-2.4, 1.0, ease(u)), lerp(-3.8, -3.0, u), lerp(.5, 1.5, u)), (0, 0, .80), 26, roll=lerp(-.16, .12, u))
        return {}
    return anim


def disc(R, r0, r1, col, a=.8, n=180, m=10, seed=3):
    """A wide soft ring of dust round Saturn (seen from outside)."""
    q = np.random.default_rng(seed)
    N = 42000
    w = np.clip(q.normal(.5, .20, N), 0, 1)
    rr, an = r0 + (r1 - r0) * w, q.uniform(0, 2 * PI, N)
    p = np.stack([rr * np.cos(an), rr * np.sin(an), q.normal(0, .035 * r0, N)], 1).astype(np.float32)
    sz = q.uniform(.007, .021, N) * r0 / 3
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], np.float32)
    t = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    v = (p[:, None] + c[None] * sz[:, None, None]).reshape(-1, 3)
    return K.mesh("ering", v.tolist(), [tuple(6 * k + j for j in f) for k in range(N) for f in t], K.pbr("er", col, .4, emit=col, es=a), R, smooth=False)


def s_wide(S, T):
    """Pull back from one robot on one grain until the whole blue ring lies round the gold planet."""
    space()
    R = K.empty("sat", (0, 0, 0))
    M14.saturn(R, 1.6)
    disc(R, 4.6, 8.4, (.12, .48, 1.), 1.5)
    R.rotation_euler = (.0, .10, 0)
    b = S3.burghi()
    b.scale = (.055,) * 3
    D = shard(.055, 3)
    K.light("SUN", (0, 0, 0), 3.6, (1, .95, .86), .02, (.75, .55, -.25))
    M14.matte()

    def anim(t, lt, u):
        a = -1.40 + .05 * t
        p = Vector((6.4 * math.cos(a), 6.4 * math.sin(a), .02 - .62 * math.cos(a)))
        b.location, b.rotation_euler = p, (0, 0, .4)
        D.location = p
        C.act(t, T.amp(t, "B"), look=(0, .6), wide=1., arms=(1.8, 1.8), blink=9)
        k = ease(seg(u, .05, 1.))
        c = p + Vector((lerp(-.10, -2.0, k), lerp(-.26, -9.5, k), lerp(.12, 5.2, k)))
        cam(tuple(c), tuple((p + Vector((0, 0, .05))).lerp(Vector((0, 0, -.2)), k)), lerp(28, 25, k), roll=lerp(-.20, .06, u))
        return {}
    return anim


def s_radio(S, T):
    """Ziad with a radio as big as a loaf and an aerial longer than he is."""
    g, h, F = field(21., sat=(-15, 50, 13))
    z = S3.ziad((0, 0, h(0, 0)), -.12)
    E = K.empty("radio")
    ye, dk, st = K.pbr("ry", (1, .62, .04), .35, coat=.8), K.pbr("rk", (.03, .04, .07), .4), K.pbr("rs", (.7, .72, .75), .2, 1.)
    K.prim("cube", "r0", ye, E, scale=(.13, .08, .22), bevel=.04, size=2)
    K.prim("cube", "r1", dk, E, loc=(0, -.082, .07), scale=(.09, .012, .07), bevel=.01, size=2)
    for i in range(3):
        K.prim("cylinder", "r2", K.pbr("rb%d" % i, ((1, .1, .04), (.05, .8, .4), (.1, .5, 1))[i], .3, emit=((1, .1, .04), (.05, .8, .4), (.1, .5, 1))[i], es=1.), E, loc=((i - 1) * .06, -.085, -.08), rot=(PI / 2, 0, 0), radius=.018, depth=.03, vertices=24)
    A = K.empty("ant", (.08, 0, .22), E)
    K.tube("r3", [(0, 0, 0), (0, 0, .8), (0, 0, 1.6)], .010, st, A)
    K.prim("uv_sphere", "r4", K.pbr("rl", (1, .1, .05), .3, emit=(1, .05, .02), es=5), A, loc=(0, 0, 1.62), scale=(.035,) * 3)
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, (HANG[0], (-.48, -.40, 1.28, -.3, .9)))
        E.location, E.rotation_euler = (-.42, -.46, h(0, 0) + 1.42), (.10, .10, .15)
        A.rotation_euler = (0, .10 * math.sin(t * 9) * math.exp(-lt), 0)
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=-.15, pitch=-.10, blink=lt - .7)
        S3.wear(z)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.1, -2.6, u), lerp(1.0, 1.4, u)), (-.08, 0, 1.55), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_brush(S, T):
    """The little moon goes round like a paintbrush: behind it the ring appears."""
    space()
    R = K.empty("sat", (0, 0, 0))
    M14.saturn(R, 1.7)
    N = 42000
    q = np.random.default_rng(4)
    a, w = np.sort(q.random(N)), q.normal(0, .26, N)
    sz = q.uniform(.008, .026, N)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], np.float32)
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    o = K.mesh("ring", [(0, 0, 0)] * (6 * N), [tuple(6 * k + j for j in e) for k in range(N) for e in f], K.pbr("er", (.12, .48, 1), .4, emit=(.12, .48, 1), es=1.6), None, smooth=False)
    zz = q.normal(0, .07, N)
    M = K.empty("mn")
    M14.moon(M, .42, face=True)
    K.light("SUN", (0, 0, 0), 3.6, (1, .95, .86), .02, (.55, .75, -.35))
    M14.matte()
    d = max(1.4, T.we(1) - T.w(1, 4))

    def anim(t, lt, u):
        A0 = -2.5
        A1 = A0 + 2 * PI * .93 * ease(seg(lt, .05, d + .1)) + .15
        L = A1 - A0
        an = A1 - a * 2 * PI
        on = (a * 2 * PI < L)
        age = np.clip(a * 2 * PI / 1.4, 0, 1)
        rr = 5.6 + w * (.25 + 1.6 * age ** .6)
        p = np.stack([rr * np.cos(an), rr * np.sin(an), zz * (.4 + age)], 1)
        o.data.vertices.foreach_set("co", (p[:, None] + c[None] * (sz * on)[:, None, None]).astype(np.float32).ravel())
        o.data.update()
        M.location = (5.6 * math.cos(A1), 5.6 * math.sin(A1), 0)
        M.rotation_euler = (0, .25 * math.sin(t * 8), .15 * math.sin(t * 4))
        cam((lerp(-3.5, 3.0, ease(u)), lerp(-13.5, -11.5, u), lerp(8.6, 6.4, u)), (0, -.3, -.2), 25, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_tiny(S, T):
    """He holds the whole moon between two fingers, one eye shut."""
    space()
    b = S3.burghi()
    b.rotation_euler.z = .10
    D = shard(.95, 5)
    G = Ice(6000, ((-9, 9), (1.0, 24), (-1.6, .1)), 6)
    M = K.empty("mn", (.50, -.95, 1.12))
    M14.moon(M, .10, face=True)
    P = K.prim("torus", "glo", K.pbr("gg", (.35, .85, 1), .4, emit=(.2, .7, 1), es=2.), None, major_radius=.17, minor_radius=.004, major_segments=80)
    P.hide_render = True
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        G.move(t, (-2.2, 0, 0))
        D.location, D.rotation_euler = (0, 0, -.05), (0, .08 * math.sin(t * 2), 0)
        C.act(t, T.amp(t, "B"), look=(.55, .05), wide=.3, brow=.9, yaw=.15, tilt=.18, nod=.05, arms=(1.0, 1.55), blink=lt - .2 if lt < .5 else lt - 1.4)
        M.location = (lerp(.50, .46, u), -.80, .98 + .03 * math.sin(t * 2.5))
        M.rotation_euler = (0, 0, .4 * math.sin(t * 2))
        cam((lerp(1.6, .2, ease(u)), lerp(-3.0, -2.5, u), lerp(.7, 1.15, u)), (.15, 0, .98), 30, roll=lerp(.12, -.10, u))
        return {}
    return anim


def webb(s=1.):
    """The gold honeycomb and its silver kite. Mirror faces -y."""
    E = K.empty("webb")
    go, dk, st = K.pbr("wg", (1, .62, .10), .07, 1., coat=1.), K.pbr("wk", (.05, .05, .07), .5), K.pbr("wt", (.7, .72, .75), .25, 1.)
    HX = K.empty("hx", (0, 0, 1.05), E)
    k = 0
    for q in range(-2, 3):
        for r in range(-2, 3):
            if max(abs(q), abs(r), abs(q + r)) > 2 or (q, r) == (0, 0):
                continue
            x, z = .335 * 1.5 * q * .60, .335 * math.sqrt(3) * (r + q / 2) * .60
            K.prim("cylinder", "h%d" % k, go, HX, loc=(x, .10 * (x * x + z * z) * -1, z), rot=(PI / 2, PI / 6, 0), radius=.192, depth=.045, vertices=6, bevel=.008).data.polygons.foreach_set("use_smooth", [False] * 0)
            k += 1
    for x, z in ((-.62, -.45), (.62, -.45), (0, .78)):
        K.tube("s", [(x, -.05, z), (0, -1.05, 0)], .014, dk, HX)
    K.prim("cylinder", "s2", go, HX, loc=(0, -1.05, 0), rot=(PI / 2, 0, 0), radius=.10, depth=.05, vertices=40)
    K.prim("cube", "bk", dk, HX, loc=(0, .20, 0), scale=(.42, .16, .42), bevel=.04, size=2)
    for i in range(5):
        c = (((.86, .62, .88)), (.80, .66, .90), (.74, .70, .92), (.70, .74, .94), (.66, .78, .96))[i]
        a, b_ = 1.0 - .05 * i, -.045 * i
        v = [(0, -2.1 * a, 0), (1.35 * a, -.55, 0), (1.0 * a, 1.35 * a, 0), (-1.0 * a, 1.35 * a, 0), (-1.35 * a, -.55, 0)]
        n, V_, F_ = 14, [], []
        K.mesh("k%d" % i, [(0, 0, b_ + .06)] + [(x, y, b_) for x, y, z in v], [(0, j + 1, (j + 1) % 5 + 1) for j in range(5)], K.pbr("kw%d" % i, c, .16, .75, coat=.6), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    K.prim("cylinder", "ps", dk, E, loc=(0, .35, .45), radius=.09, depth=.9, vertices=24)
    E.scale = (s,) * 3
    return E, HX


def s_webb(S, T):
    """A golden flower opens in the dark and turns its face."""
    space()
    E, H = webb(1.)
    K.light("AREA", (-3, -4, 4), 520, (1, .93, .80), 3, (0, 0, .7))
    K.light("AREA", (3, -3, .5), 260, (.55, .25, 1), 3, (0, 0, .7))
    K.light("AREA", (0, -5, 1.4), 120, (.3, .85, 1), 4, (0, 0, 1))

    def anim(t, lt, u):
        E.location = (0, 0, .05 * math.sin(t * 1.4) - .3)
        E.rotation_euler = (.10, .05, lerp(1.25, .20, ease(seg(u, 0, .9))))
        cam((lerp(-3.0, .8, ease(u)), lerp(-5.4, -4.2, u), lerp(-.3, 1.7, u)), (0, 0, .55), 30, roll=lerp(-.22, .08, u))
        return {}
    return anim


def s_mirror(S, T):
    """In the gold hexagons, eighteen times, one small white moon with a plume."""
    space()
    E, H = webb(1.)
    go = K.pbr("hg", (.9, .97, 1), .4, emit=(.75, .92, 1), es=2.2)
    bl = K.pbr("hb", (.25, .7, 1), .4, emit=(.15, .55, 1), es=2.)
    LS = []
    for c in list(H.children):
        if not c.name.startswith("h"):
            continue
        p = c.location
        X = K.empty("ix", (p.x, p.y, p.z), H)
        X.rotation_euler = (0, -.95, 0)
        o = K.prim("cylinder", "im", go, X, loc=(0, -.032, .085), rot=(PI / 2, 0, 0), radius=.026, depth=.006, vertices=40)
        q = K.prim("cone", "ip", bl, X, loc=(0, -.031, -.03), radius1=.052, radius2=.008, depth=.20, vertices=30)
        q.scale = (1, .05, 1)
        LS.append((o, q, p.x + p.z))
    K.light("AREA", (-3, -4, 3), 420, (1, .93, .80), 3, (0, 0, .8))
    K.light("AREA", (2.5, -3, .5), 200, (.55, .25, 1), 3, (0, 0, .8))

    def anim(t, lt, u):
        for o, q, a in LS:
            k = ease(seg(lt, .10 + .16 * (a + .8), .40 + .16 * (a + .8)))
            o.scale = (k + 1e-3, k + 1e-3, 1)
            q.scale = (k + 1e-3, .05, (k + 1e-3) * (1 + .12 * math.sin(t * 9 + a * 5)))
        cam((lerp(-1.2, .7, ease(u)), lerp(-2.6, -1.9, u), lerp(1.7, 1.15, u)), (lerp(-.15, .1, u), 0, 1.05), 30, roll=lerp(.18, -.12, u))
        return {}
    return anim


def plume(M, n=9000, L=8., w=.9, r=.2, seed=2, es=1.4):
    """The cloud: a long soft tongue of blue grains out of the south of the moon (towards -z of M's parent space)."""
    q = np.random.default_rng(seed)
    s = q.random(n) ** .8
    a, d = q.uniform(0, 2 * PI, n), np.sqrt(q.random(n))
    ph = q.random(n)
    sz = q.uniform(.4, 1.5, n)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], np.float32)
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    o = K.mesh("plume", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in e) for k in range(n) for e in f], K.pbr("plm", (.30, .78, 1), .4, emit=(.28, .75, 1), es=es), M, smooth=False)
    o.visible_shadow = False

    def move(t, k=1., size=.016):
        x = (ph + t * .16) % 1
        z = -r * .9 - x * L * k
        g = (r * .25 + w * x ** .8) * (.75 + .5 * np.sin(x * 9 + 2 * a) * .3)
        p = np.stack([np.cos(a) * d * g + .22 * w * np.sin(x * 5 + 1) * x, np.sin(a) * d * g, z], 1)
        o.data.vertices.foreach_set("co", (p[:, None] + c[None] * (sz * size * np.minimum(1, 12 * (1 - x)))[:, None, None]).astype(np.float32).ravel())
        o.data.update()
    return move


def s_cloud(S, T):
    """The picture widens, and widens: the tongue of water does not end."""
    space((-26, 60, 14), 11)
    M = K.empty("mn", (0, 0, 0))
    M14.moon(M, .50, face=False)
    P = plume(M, 14000, 19., 3.2, .5, es=1.2)
    M.rotation_euler = (0, -.95, 0)
    K.light("SUN", (0, 0, 0), 3.6, (1, .95, .86), .02, (.55, .75, -.35))
    M14.matte()
    d = max(1.5, T.we(4) - T.w(4) + .2)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, d))
        P(t, lerp(.12, 1., k), lerp(.014, .036, k))
        e = Vector((math.sin(.95), 0, -math.cos(.95))) * 9.
        c = Vector((0, 0, 0)).lerp(e, k)
        cam((c.x + lerp(-.8, 1.5, u), lerp(-3.4, -21, k), c.z + lerp(.5, 2.5, k)), tuple(c), 26, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_flea(S, T):
    """Burghi, both hands on his head."""
    space((-15, 40, 5), 11)
    b = S3.burghi()
    D = shard(.95, 7)
    G = Ice(6000, ((-9, 9), (1.0, 24), (-1.6, .1)), 8)
    S3.lights(1., (0, 0, .9))

    def anim(t, lt, u):
        G.move(t, (-2.2, 0, 0))
        D.location, D.rotation_euler = (0, 0, -.05), (0, .08 * math.sin(t * 2), 0)
        C.act(t, T.amp(t, "B"), look=(-.3, .5), wide=1., brow=-.5, yaw=-.15 + .10 * math.sin(lt * 5), nod=-.08, arms=(2.75, 2.75), blink=lt - .9)
        cam((lerp(-1.5, .4, ease(u)), lerp(-2.8, -2.2, u), lerp(1.5, 1.05, u)), (0, 0, 1.0), 30, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_twenty(S, T):
    """Twenty little moons line up along the cloud like beads on a tape measure."""
    space()
    N = 20
    MS = []
    for i in range(N):
        E = K.empty("b%d" % i)
        M14.moon(E, .30, face=(i == 0), seed=4 + i % 3)
        MS.append(E)
    M = K.empty("src", (-6.3, 0, 1.15))
    P = plume(M, 12000, 12.4, 1.15, .30, es=1.2)
    M.rotation_euler = (0, -PI / 2, 0)
    A = K.empty("a", (-6.6, 0, 1.15))
    M14.moon(A, .30, face=True)
    V.glow("jc", (.20, .65, 1), .16, (0, .9, 1.15), (6.4, 1, 1.0))
    TP = K.prim("cube", "tm", K.pbr("tmy", (1, .70, .05), .4, coat=.5), None, loc=(0, 0, -.95), scale=(6.3, .22, .03), size=2)
    for i in range(N + 1):
        K.prim("cube", "tk", K.pbr("tmk", (.03, .03, .04), .5), None, loc=(-6.3 + .63 * i, -.10 if i % 5 else 0, -.915), scale=(.018, .11 if i % 5 else .20, .008), size=2)
    K.light("SUN", (0, 0, 0), 3.2, (1, .95, .86), .02, (.45, .8, -.45))
    K.light("AREA", (0, -7, 4), 500, (1, .95, .9), 6, (0, 0, 0))
    M14.matte()
    d = max(1.1, T.we(5) - T.w(5, 3))

    def anim(t, lt, u):
        P(t, 1., .030)
        for i, E in enumerate(MS):
            t0 = .85 * d * i / N
            k = seg(lt, t0, t0 + .22)
            E.location = (-6.3 + .63 * (i + .5), 0, -.60 + 2.2 * (1 - k) ** 2 + .10 * math.sin(PI * min(1, seg(lt, t0 + .22, t0 + .42))))
            E.scale = (max(1e-3, min(1, k * 3)),) * 3
        x = lerp(-3.6, 1.0, ease(u))
        cam((x - 1.0, lerp(-6.5, -15.5, ease(seg(u, .1, 1.))), lerp(1.2, 3.0, u)), (lerp(-3.6, 0, ease(u)), 0, .2), 26, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_work(S, T):
    """Ziad, three words, no mercy."""
    g, h, F = field(23., sat=(15, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .1)
    W = S3.wrench(None, (0, 0, 0), (0, 0, 0), .9)
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, (HANG[0], (-.42, -.34, 1.22, .2, .9)))
        W.location, W.rotation_euler = (-.42, -.46, h(0, 0) + 1.38), (.1, -.25 + .5 * abs(math.sin(lt * 5)) * (lt < 1.3), 0)
        K.face(z, brows=-.6, lids=-.25, jaw=T.amp(t, "Z"), pitch=-.12, yaw=-.12, blink=lt - .6)
        S3.wear(z)
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.6, -2.1, u), lerp(1.75, 1.5, u)), (-.08, 0, 1.45), 30, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_how(S, T):
    """Very small, on a very small raft, in a very big ring."""
    space((10, 34, 6), 12)
    b = S3.burghi()
    b.scale = (.9,) * 3
    D = shard(.85, 9)
    G = Ice(14000, ((-14, 14), (-5, 34), (-1.3, .05)), 10, size=(.010, .045))
    S3.lights(1.1, (0, 0, .9))

    def anim(t, lt, u):
        G.move(t, (-.9, 0, 0))
        D.location, D.rotation_euler = (0, 0, -.05), (0, .06 * math.sin(t * 2), 0)
        C.act(t, T.amp(t, "B"), look=(.1, .1), wide=.4, brow=-.6, nod=.08, tilt=.15, arms=(.9, .9), blink=lt - .6)
        k = ease(u)
        cam((lerp(.6, -2.6, k), lerp(-3.0, -8.0, k), lerp(1.2, 2.8, k)), (0, lerp(0, 1.5, k), lerp(.95, .8, k)), 26, roll=lerp(-.06, .10, u))
        return {}
    return anim


def s_stop(S, T):
    """A bus stop on a slab of ice. The sign shows a round moon. He is already waiting."""
    space((-14, 40, 8), 12)
    b = S3.burghi()
    D = shard(1.7, 11, .25)
    P = K.empty("stop", (.75, .15, 0))
    st = K.pbr("ps", (.7, .72, .75), .3, 1.)
    K.prim("cylinder", "p0", st, P, loc=(0, 0, 1.1), radius=.035, depth=2.2, vertices=32)
    K.prim("cylinder", "p1", K.pbr("pb", (.02, .22, .62), .3, coat=.7), P, loc=(0, -.03, 2.05), rot=(PI / 2, 0, 0), radius=.36, depth=.05, vertices=80, bevel=.012)
    K.prim("torus", "p2", K.pbr("pw", (.95, .95, .95), .4), P, loc=(0, -.055, 2.05), rot=(PI / 2, 0, 0), major_radius=.32, minor_radius=.014, major_segments=80)
    M = K.empty("mi", (0, -.08, 2.05), P)
    M14.moon(M, .17, face=False)
    for i in range(4):
        K.tube("p4", [(.10 + .02 * i, -.075, 1.90 + .05 * i), (.27 - .02 * i, -.075, 1.93 + .05 * i)], .006, K.pbr("pw", (.95, .95, .95), .4), P)
    bn = K.pbr("bw", (.55, .26, .08), .5, coat=.4)
    for z in (.42, .75, .92):
        K.prim("cube", "b0", bn, None, loc=(-.25, .28 if z > .5 else .08, z), scale=(.62, .02 if z > .5 else .20, .06 if z > .5 else .03), bevel=.012, size=2)
    for x in (-.75, .25):
        K.prim("cube", "b1", st, None, loc=(x, .15, .22), scale=(.03, .16, .22), bevel=.01, size=2)
    G = Ice(7000, ((-10, 10), (1.6, 28), (-1.6, .1)), 12)
    S3.lights(1.1, (0, 0, 1.1))

    def anim(t, lt, u):
        G.move(t, (-1.2, 0, 0))
        D.location = (0, 0, -.12)
        b.location, b.rotation_euler = (-.35, -.42, 0), (0, 0, .15)
        C.act(t, 0, look=(-.9, .1), wide=.1, brow=.3, yaw=-.45, arms=(.15, .15), blink=lt - .3)
        cam((lerp(1.6, -.3, ease(u)), lerp(-4.4, -3.9, u), lerp(.8, 1.4, u)), (.1, 0, 1.20), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_bus(S, T):
    """The moon arrives like a bus, headlight smile first, and picks him up on its nose."""
    space((16, 60, 10), 14)
    b = S3.burghi()
    D = shard(1.0, 11, .25)
    M = K.empty("mn")
    M14.moon(M, 3.0, face=True)
    G = Ice(9000, ((-14, 14), (-3, 28), (-1.6, .1)), 13, size=(.008, .035))
    P = plume(M, 5000, 9., 2.2, 3.0, es=.9)
    K.light("SUN", (0, 0, 0), 2.8, (1, .95, .86), .02, (.45, .8, -.45))
    K.light("AREA", (2, -5, 3), 320, (1, .95, .9), 3, (0, 0, 1))
    M14.matte()
    d = T.S["dur"] if hasattr(T, "S") else 3.

    def anim(t, lt, u):
        G.move(t, (.8, 0, 0))
        k = seg(u, .0, .80)
        x = lerp(-13, -3.55, 1 - (1 - k) ** 2.2)
        hit = .78
        go = 5.5 * max(0, u - hit) ** 1.5 * 6
        M.location, M.rotation_euler = (x + go, .8, .55 + .06 * math.sin(t * 6)), (0, .03 * math.sin(t * 7), .55)
        P(t, 1., .05)
        D.location = (0, 0, -.12)
        q = math.exp(-5 * max(0, u - hit)) * (u > hit)
        b.location = (go, 0, .10 * q)
        C.act(t, 0, look=(-1, .4) if u < hit else (0, 1.), wide=lerp(.2, 1., seg(u, .4, .7)), brow=lerp(.4, -.8, seg(u, .5, .75)), yaw=-.55 * (1 - seg(u, hit, hit + .05)), tilt=-.4 * (u > hit), arms=(.2 + 2 * (u > hit), .2 + 2 * (u > hit)), blink=9)
        cam((lerp(2.8, 1.0, ease(u)), lerp(-7.0, -8.2, u), lerp(1.1, 2.0, u)), (lerp(-1.2, -1.0, u) + go * .5, 0, 1.0), 26, roll=lerp(-.07, .09, u))
        return {}
    return anim
