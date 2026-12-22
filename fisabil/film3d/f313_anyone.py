"""FILM 3, scene 13: is anybody there?

Lines: 0 B does... anyone live here? | 1 Z nobody knows | 2 B hello? we are the plumbers! | 3 Z maybe nobody. and maybe smaller than we can see | 4 B I shall leave him a sandwich |
5 Z no! do not touch anything | 6 B it is only a sandwich! | 7 Z it carries germs of the Earth. if it falls here we shall never know: is it them, or us? |
8 B your sandwich spoils the biggest question in the world | 9 Z and that is why Cassini died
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
    from f312_under import ceiling, deep
    from mathutils import Euler, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 3, "NASA"), (7, 7, "NASA / COSPAR"), (9, 9, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dark)), dict(t0=w(1) - .3, f=live(s_ziad)), dict(t0=w(2) - .3, f=live(s_hello)), dict(t0=w(2, 1) - .1, f=live(s_echo)), dict(t0=w(3) - .3, f=live(s_empty)),
            dict(t0=w(3, 3) - .3, f=live(s_small)), dict(t0=w(4) - .3, f=live(s_gift)), dict(t0=w(5) - .3, f=live(s_dive)), dict(t0=w(6) - .3, f=live(s_only)), dict(t0=w(7) - .3, f=live(s_germs)),
            dict(t0=w(7, 3) - .3, f=live(s_fall)), dict(t0=w(7, 8) - .3, f=live(s_twins)), dict(t0=w(8) - .3, f=live(s_guilty)), dict(t0=w(9) - .3, f=live(s_why))]


def swim(h_=0.):
    """Light for two heroes in black water."""
    K.light("AREA", (-2.2, -3.2, 3.0 + h_), 190, (1, .92, .80), 1.3, (0, 0, .9 + h_))
    K.light("AREA", (1.8, 1.8, 2.2 + h_), 130, (.10, .50, 1), 1.5, (0, 0, .9 + h_))


def sandwich(par=None, s=1.):
    """Bread, lettuce, tomato, cheese, bread: a triangle."""
    E = K.empty("sw", (0, 0, 0), par)
    br, cr = K.pbr("sb", (.93, .74, .44), .9, bump=.5, bscale=40), K.pbr("sc", (.52, .24, .07), .8)
    tri = lambda k: [(-.5 * k, -.27 * k), (.5 * k, -.27 * k), (0, .33 * k)]

    def slab(nm, k, z, th, m, bv=.02):
        n = 3
        o = K.mesh(nm, [(x, y, z) for x, y in tri(k)], [(0, 1, 2)], m, E, smooth=False)
        o.modifiers.new("s", "SOLIDIFY").thickness = th
        q = o.modifiers.new("b", "BEVEL")
        q.width, q.segments = bv, 3
    slab("b0", .98, .00, .09, br)
    slab("b1", .98, .24, .09, br)
    slab("c0", 1.00, .005, .06, cr)
    slab("c1", 1.00, .235, .06, cr)
    slab("ch", 1.05, .085, .025, K.pbr("sch", (1, .60, .05), .4, coat=.4), .006)
    slab("to", .97, .115, .03, K.pbr("sto", (.88, .06, .03), .15, coat=1.), .008)
    gr = K.pbr("sg", (.18, .62, .06), .4, coat=.4, sss=.3)
    P = tri(1.06)
    for (a, b) in zip(P, P[1:] + P[:1]):
        K.tube("le", [(lerp(a[0], b[0], q) + .02 * math.sin(q * 60), lerp(a[1], b[1], q) + .02 * math.cos(q * 47), .150 + .022 * math.sin(q * 40)) for q in np.linspace(0, 1, 26)], .024, gr, E)
    E.scale = (s,) * 3
    return E


def s_dark(S, T):
    """Two small lamps in a cathedral of black water. The question makes ripples."""
    mv = deep(n=240, seed=21, box=((-12, 12), (-6, 18), (-7, 5)))
    ceiling(5.2, 1.0)
    z, b = S3.ziad((0, 0, 0), 0), S3.burghi()
    K.light("AREA", (-2.2, -3.2, 3.0), 150, (1, .92, .80), 1.3, (0, 0, .9))
    K.light("AREA", (0, 5, 4), 900, (.08, .42, 1), 5, (0, 6, 6))
    K.light("AREA", (1.8, 1.8, 2.2), 130, (.10, .50, 1), 1.5, (0, 0, .9))

    def anim(t, lt, u):
        mv(t)
        q = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (.55, 0, .06 * math.sin(t * 1.4)), (.06 * math.sin(t), .08, -.15)
        hands(z, ((.60, -.20, 1.35 + .12 * q, -.5, .2), (-.60, -.20, 1.35 + .12 * q, -.5, .2)))
        K.face(z, brows=.4, yaw=-.3 * q, blink=lt - 1.)
        S3.wear(z)
        b.location, b.rotation_euler = (-.50, -.05, .16 + .08 * math.sin(t * 1.7)), (.08 * math.sin(t * 1.3), -.08, .25)
        C.act(t, T.amp(t, "B") * .8, look=(.5 * q, .3), wide=.7, brow=.4, yaw=.25 * q, arms=(1.4 + .3 * q, 1.4 - .3 * q), blink=lt - .7)
        c = ease(u)
        cam((lerp(3.4, -.4, c), lerp(-9.0, -3.8, c), lerp(-1.4, 1.2, c)), (0, 0, 1.15), 25, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_ziad(S, T):
    """For once he has no footnote."""
    mv = deep(seed=22)
    z = S3.ziad((0, 0, 0), .05)
    swim(.4)

    def anim(t, lt, u):
        mv(t)
        z.location.z = .05 * math.sin(t * 1.5)
        q = math.sin(lt * 2.2)
        hands(z, ((.58, -.25, 1.30 + .1 * q, -.8, .2), (-.58, -.25, 1.30 + .1 * q, -.8, .2)))
        K.face(z, brows=.7, lids=.1, jaw=T.amp(t, "Z"), yaw=.10, pitch=-.06, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-.8, .3, ease(u)), lerp(-2.3, -1.7, u), lerp(1.3, 1.55, u)), (0, 0, 1.52), 31, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_hello(S, T):
    """Claws to his mouth like a trumpet."""
    mv = deep(seed=23)
    b = S3.burghi()
    swim()

    def anim(t, lt, u):
        mv(t)
        k = seg(lt, .2, .4)
        b.location, b.rotation_euler = (0, .15 * k, .07 * math.sin(t * 1.6)), (-.15 * k, 0, .25)
        C.act(t, max(T.amp(t, "B"), .1), look=(0, .3), wide=.3, brow=.7, nod=-.16, arms=(1.95, 1.95), blink=lt - .9)
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.4, -2.0, u), lerp(.7, 1.1, u)), (0, 0, 1.08), 29, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_echo(S, T):
    """The rings of his voice go out over a dark hall. They come back alone."""
    mv = deep(n=260, seed=24, box=((-14, 14), (-6, 26), (-7, 5)))
    ceiling(5.0, 1.3)
    K.terrain("flr", K.pbr("flr", (.10, .16, .24), .9, bump=.4, bscale=3), (70, 70), 170, lambda x, y: -7 + 1.6 * K.fbm(x * .16, y * .16, 30, 6))
    b, z = S3.burghi(), S3.ziad((.95, .2, -.1), -.2)
    m = K.pbr("rgw", (.4, .85, 1), .4, emit=(.15, .60, 1), es=2.2)
    RG = [K.prim("torus", "rg", m, None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.012, major_segments=120) for _ in range(6)]
    swim()
    K.light("AREA", (0, 9, 4), 1600, (.08, .42, 1), 7, (0, 10, 0))

    def anim(t, lt, u):
        mv(t)
        b.location, b.rotation_euler = (0, 0, .07 * math.sin(t * 1.6)), (-.1, 0, PI - .2)
        C.act(t, T.amp(t, "B"), arms=(1.95, 1.95), nod=-.1)
        z.rotation_euler.z = PI + .3
        hands(z, ((.5, -.2, 1.3, -.5, .2), (-.5, -.2, 1.3, -.5, .2)))
        K.face(z)
        S3.wear(z)
        for i, o in enumerate(RG):
            q = (i / 6 + lt * .38) % 1
            o.location = (.1, 1 + 22 * q, 1.0 - .6 * q)
            s = .3 + 5.2 * q
            o.scale = (s, s, 1 + 2 * q)
            o.hide_render = q > .96
        cam((lerp(-1.6, 1.9, ease(u)), lerp(-3.0, -7.0, ease(u)), lerp(1.6, 2.6, u)), (.1, 6, lerp(.6, .2, u)), 23, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_empty(S, T):
    """A lamp beam sweeps over bare white chimneys. Nobody's washing."""
    mv = deep((.001, .010, .040), 160, 25, ((-9, 9), (-3, 16), (0, 8)))
    K.terrain("flr", K.pbr("flr", (.30, .34, .36), .9, bump=.4, bscale=4, col2=(.12, .20, .26), cscale=2), (60, 60), 200, lambda x, y: .9 * K.fbm(x * .22, y * .22, 33, 6))
    pa = K.pbr("pal", (.80, .84, .80), .7, bump=.5, bscale=5, col2=(.45, .60, .62), cscale=2.5, sss=.2)
    for i, (x, y, hh, rr) in enumerate(((-3.0, 7, 3.6, .7), (2.2, 6, 4.8, .8), (5.4, 9, 5.8, .9), (-6.0, 10, 5.0, .9))):
        V.tower("pt%d" % i, hh, rr, 41 + i, pa, None, (x, y, -.4), spires=3)
    L = K.light("SPOT", (0, -3, 3.4), 5200, (1, .88, .62), .08, (0, 7, 1.6), angle=26, blend=.5)
    K.light("AREA", (0, 14, 8), 1500, (.06, .32, 1), 8, (0, 6, 1))
    TG = K.empty("tg", (0, 7, 1.6))
    for c in list(L.constraints):
        L.constraints.remove(c)
    c = L.constraints.new("TRACK_TO")
    c.target, c.track_axis, c.up_axis = TG, "TRACK_NEGATIVE_Z", "UP_Y"

    def anim(t, lt, u):
        mv(t)
        TG.location = (lerp(-5, 5, ease(u)), 7, 1.8 + .6 * math.sin(lt * 2))
        cam((lerp(-1.2, 1.4, ease(u)), lerp(-4.5, -3.4, u), lerp(3.4, 2.4, u)), (lerp(-1.4, 1.4, ease(u)), 6, 2.1), 24, roll=lerp(.10, -.10, u))
        return {}
    return anim


def bug(par, seed, col):
    """A possible somebody: a jelly bean with hairs and one shy eye."""
    E = K.empty("bug", (0, 0, 0), par)
    r = random.Random(seed)
    m = K.pbr("bg%d" % seed, col, .15, coat=1., sss=.6, emit=col, es=.55)
    K.prim("uv_sphere", "g0", m, E, scale=(.34, .20, .21), segments=48, ring_count=32)
    HR = []
    for i in range(13):
        a = 2 * PI * i / 13
        q = K.empty("hr", (.30 * math.cos(a), .02, .18 * math.sin(a)), E)
        q.rotation_euler = (0, PI / 2 - a, 0)
        K.tube("g1", [(0, 0, 0), (.02, 0, .08), (0, 0, .17)], .010, m, q, (1, .8, .3))
        HR.append((q, PI / 2 - a, i))
    s = .10
    wh, bk = K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    e = K.empty("ey", (.13, -.17, .05), E)
    K.prim("uv_sphere", "ew", wh, e, scale=(s, s * .7, s * 1.1), segments=36, ring_count=24)
    p = K.empty("pu", (0, -s * .55, 0), e)
    K.prim("uv_sphere", "ep", bk, p, scale=(s * .5, s * .26, s * .56), segments=28, ring_count=18)
    K.prim("uv_sphere", "eg", wh, p, loc=(s * .15, -s * .2, s * .2), scale=(s * .13, s * .07, s * .13), segments=14, ring_count=9)
    return E, HR, (e, p)


def s_small(S, T):
    """Through a round glass: if anyone is there, he might look like this, and be just as shy. A guess, so it is drawn like a dream."""
    K.world((.004, .030, .045), 1)
    V.glow("w1", (.03, .80, .55), .55, (-2, 8, 1), (6, 1, 4))
    V.glow("w2", (.70, .15, .70), .35, (3, 9, -1), (6, 1, 4))
    B = [bug(None, i, c) + (x, y, z, s) for i, (c, x, y, z, s) in enumerate((((.15, .95, .55), -.75, 0, .20, 1.), ((1, .35, .55), .85, .4, -.25, .85), ((1, .75, .15), .15, 1.2, .75, .7), ((.35, .55, 1), -.25, .8, -.75, .75)))]
    r = random.Random(3)
    m = K.pbr("mt", (.6, 1, .8), .4, emit=(.3, 1, .7), es=1.2)
    MT = [(K.prim("uv_sphere", "mt", m, None, segments=10, ring_count=7), r.uniform(-2, 2), r.uniform(-.6, 2), r.uniform(-1.4, 1.4), r.uniform(.008, .022), r.uniform(0, 6)) for _ in range(90)]
    n = 96
    v = [(q * math.cos(2 * PI * i / n), 0, q * math.sin(2 * PI * i / n)) for q in (1.24, 9.) for i in range(n)]
    K.mesh("mask", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], K.pbr("mk", (.004, .004, .008), .9), None).location = (0, -1.2, 0)
    K.prim("torus", "mr", K.pbr("mb2", (.95, .55, .16), .2, 1.), None, loc=(0, -1.22, 0), rot=(PI / 2, 0, 0), major_radius=1.26, minor_radius=.05, major_segments=140)
    K.light("AREA", (-2, -3.4, 2.8), 150, (1, .95, .88), 1.2, (0, 0, 0))
    K.light("AREA", (2, 1.5, -1), 120, (.1, .9, .7), 1.4, (0, 0, 0))

    def anim(t, lt, u):
        for i, (E, HR, ey, x, y, z, s) in enumerate(B):
            E.location = (x + .14 * math.sin(t * 1.1 + i * 2), y, z + .10 * math.sin(t * 1.5 + i))
            E.rotation_euler = (0, .35 * math.sin(t * .9 + i * 1.7), .25 * math.sin(t + i))
            w_ = 1 + .07 * math.sin(t * 5 + i)
            E.scale = (s * w_, s, s / w_)
            for q, a, k in HR:
                q.rotation_euler = (0, a + .45 * math.sin(t * 9 - k * .9), 0)
            e, p = ey
            bl = (lt + i * .37) % 1.5
            e.scale = (1, 1, 1 if not 0 <= bl < .18 else max(.06, abs(1 - bl / .09)))
            p.location = (.04 * math.sin(lt * 2 + i), -.055, .03)
        for o, x, y, z, s, ph in MT:
            o.location = (x + .2 * math.sin(t * .4 + ph), y, z + .15 * math.sin(t * .5 + ph * 2))
            o.scale = (s, s, s)
        cam((lerp(.35, -.25, u), lerp(-6.4, -5.2, ease(u)), lerp(.2, -.1, u)), (0, 0, 0), 32, roll=lerp(-.16, .14, u))
        return {}
    return anim


def s_gift(S, T):
    """He takes the sandwich out from under his belt, with a small ribbon round it."""
    mv = deep(seed=26)
    b = S3.burghi()
    W = sandwich(None, .62)
    rb = K.pbr("rb", (.05, .25, .95), .4, coat=.6)
    K.tube("rb0", [(0, -.30, .14), (0, -.31, .32), (0, .0, .34), (0, .33, .32), (0, .35, .14), (0, .33, -.06), (0, 0, -.07), (0, -.30, -.05), (0, -.30, .14)], .022, rb, W)
    for s in (-1, 1):
        K.prim("uv_sphere", "rb1", rb, W, loc=(s * .09, 0, .40), rot=(0, s * .7, 0), scale=(.10, .035, .055), segments=28, ring_count=18)
    swim()

    def anim(t, lt, u):
        mv(t)
        b.location, b.rotation_euler = (0, 0, .06 * math.sin(t * 1.6)), (0, .05 * math.sin(t * 1.2), -.10)
        k = ease(seg(lt, .05, .5))
        C.act(t, T.amp(t, "B"), look=(.1, lerp(-.8, .2, k)), wide=.3, brow=.9, tilt=.12, nod=.06, arms=(lerp(.2, 1.35, k),) * 2, blink=lt - .8)
        W.location = (.02, lerp(-.45, -.62, k), lerp(.45, .86, k) + .02 * math.sin(t * 3))
        W.rotation_euler = (.9, .06 * math.sin(t * 2), .1 + .3 * u)
        cam((lerp(1.2, -.6, ease(u)), lerp(-2.8, -2.3, u), lerp(1.6, 1.2, u)), (0, 0, 1.02), 29, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_dive(S, T):
    """Ziad comes flying through the water, flat as a goalkeeper."""
    mv = deep(seed=27)
    z, b = S3.ziad((0, 0, 0), 0), S3.burghi()
    W = sandwich(None, .5)
    BB = [K.prim("uv_sphere", "bb", K.pbr("bbm", (.75, .95, 1), .05, coat=1., emit=(.2, .6, .9), es=.5), None, segments=16, ring_count=12) for _ in range(50)]
    r = random.Random(4)
    Q = [(r.random(), r.uniform(-.3, .3), r.uniform(-.3, .3), r.uniform(.012, .04)) for _ in BB]
    swim()

    def anim(t, lt, u):
        mv(t)
        x = lerp(3.4, .25, ease(seg(lt, 0, .75)))
        z.rotation_euler = (0, -PI / 2 + .25, 0)
        z.location = (x + 1.15, -.15, .85 + .1 * math.sin(lt * 3))
        w_ = .12 * math.sin(lt * 20)
        hands(z, ((.18 + w_, -.10, 2.30, -1, .1), (-.18 + w_, -.10, 2.30, -1, .1)))
        K.face(z, brows=1., lids=1., jaw=T.amp(t, "Z"), yaw=0, pitch=0, blink=9)
        S3.wear(z)
        b.location, b.rotation_euler = (-1.05, 0, .06 * math.sin(t * 1.6)), (0, -.12 * seg(lt, .5, .8), .5)
        C.act(t, 0, look=(.8, .1), wide=1., brow=-.6, arms=(1.45, 1.45), yaw=.2, blink=9)
        W.location, W.rotation_euler = (-.70, -.58, .90), (.9, 0, .4)
        for o, (ph, y, zz, s) in zip(BB, Q):
            q = (ph + lt * .9) % 1
            o.location = (x + .6 + 3.2 * q, -.15 + y, 1.0 + zz + .8 * q)
            o.scale = (s, s, s)
        cam((lerp(1.0, -.6, ease(u)), lerp(-4.2, -3.5, u), lerp(1.7, 1.2, u)), (.05, 0, 1.08), 27, roll=lerp(.22, -.14, u))
        return {}
    return anim


def s_only(S, T):
    """He holds it to his chest."""
    mv = deep(seed=28)
    b = S3.burghi()
    W = sandwich(None, .5)
    swim()

    def anim(t, lt, u):
        mv(t)
        b.location, b.rotation_euler = (0, 0, .06 * math.sin(t * 1.6)), (0, .05 * math.sin(t * 1.2), .15)
        C.act(t, T.amp(t, "B"), look=(-.5, .4), wide=.5, brow=-.9, tilt=-.14, arms=(1.2, 1.2), blink=lt - .6)
        W.location, W.rotation_euler = (.0, -.47, .74), (1.2, .05 * math.sin(t * 2), -.1)
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.6, -2.1, u), lerp(1.3, 1.15, u)), (0, 0, 1.03), 30, roll=lerp(.10, -.09, u))
        return {}
    return anim


def s_germs(S, T):
    """On the bread, under the glass: a holiday camp. Sunshades, a towel, a little hat."""
    K.world((.05, .025, .012), 1)
    V.glow("w1", (1, .55, .15), .55, (0, 12, 3), (12, 1, 6))
    br = K.pbr("sb2", (.93, .74, .44), .95, bump=.8, bscale=8, sss=.2)
    r = random.Random(7)
    H = [(r.uniform(-4, 4), r.uniform(-2, 6), r.uniform(.3, .8)) for _ in range(34)]

    def hz(x, y):
        z = .25 * K.fbm(x * .9, y * .9, 3, 5)
        for a, b, q in H:
            d = math.hypot(x - a, y - b) / q
            if d < 1:
                z -= .45 * q * (1 - d * d)
        return z
    K.terrain("bread", br, (14, 12), 230, hz).location = (0, 2, 0)
    hz2 = lambda x, y: hz(x, y - 2)
    B = []
    for i, (c, x, y, s) in enumerate((((.25, .85, .15), -1.3, -.4, 1.2), ((.95, .25, .30), .35, -.7, 1.25), ((.35, .45, 1), 1.75, .1, 1.1), ((1, .65, .08), -.45, 1.0, 1.1), ((.80, .25, .95), 1.1, 1.6, 1.0), ((.1, .8, .8), -2.4, 1.3, 1.0))):
        B.append(bug(None, 10 + i, c) + (x, y, hz2(x, y) + .28 * s, s))
    # a sunshade and a hat
    U = K.empty("us", (.95, .5, hz2(.95, .5)))
    K.prim("cylinder", "u0", K.pbr("us", (.9, .9, .9), .4), U, loc=(0, 0, .7), radius=.025, depth=1.4, vertices=20)
    for k in range(8):
        a0, a1 = 2 * PI * k / 8, 2 * PI * (k + 1) / 8
        K.mesh("u1", [(0, 0, 1.62), (.85 * math.cos(a0), .85 * math.sin(a0), 1.28), (.85 * math.cos((a0 + a1) / 2), .85 * math.sin((a0 + a1) / 2), 1.26), (.85 * math.cos(a1), .85 * math.sin(a1), 1.28)], [(0, 1, 2), (0, 2, 3)], K.pbr("u%d" % (k % 2), (.90, .06, .05) if k % 2 else (.96, .95, .92), .6), U, smooth=False)
    ht = K.empty("ht", (-.05, 0, .19), B[0][0])
    st = K.pbr("sth", (.92, .72, .28), .8, bump=.5, bscale=50)
    K.prim("cylinder", "h0", st, ht, radius=.26, depth=.02, vertices=48)
    K.prim("uv_sphere", "h1", st, ht, loc=(0, 0, .02), scale=(.14, .14, .12), segments=32, ring_count=20)
    K.light("AREA", (-4, -4, 6), 900, (1, .90, .72), 2.5, (0, 0, 0))
    K.light("AREA", (4, 4, 3), 300, (1, .45, .2), 2.5, (0, 0, 0))

    def anim(t, lt, u):
        for i, (E, HR, ey, x, y, z, s) in enumerate(B):
            j = abs(math.sin(t * 4.5 + i * 1.3))
            E.location = (x, y, z + .16 * j)
            E.rotation_euler = (0, .18 * math.sin(t * 4.5 + i), .3 * math.sin(t * 1.3 + i))
            E.scale = (s * (1.06 - .12 * j), s, s * (.94 + .12 * j))
            for q, a, k in HR:
                q.rotation_euler = (0, a + .5 * math.sin(t * 9 - k * .9), 0)
            bl = (lt + i * .31) % 1.4
            ey[0].scale = (1, 1, 1 if not 0 <= bl < .18 else max(.06, abs(1 - bl / .09)))
        cam((lerp(-1.9, 1.3, ease(u)), lerp(-5.4, -4.6, u), lerp(1.4, 2.1, u)), (lerp(-.3, .3, u), .3, .55), 27, roll=lerp(-.12, .11, u))
        return {}
    return anim


def s_fall(S, T):
    """The sandwich sinks. From it a green cloud spreads, and the clean blue is not clean any more."""
    mv = deep(n=120, seed=29, box=((-7, 7), (-3, 9), (-4, 5)))
    W = sandwich(None, 1.3)
    n = 4200
    r = np.random.default_rng(5)
    d = r.normal(0, 1, (n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    rr, sz = r.random(n) ** .5, r.uniform(.010, .034, n)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], np.float32)
    f = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    o = K.mesh("cl", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in e) for k in range(n) for e in f], K.pbr("clg", (.35, .95, .10), .4, emit=(.25, .85, .05), es=1.4), None, smooth=False)
    G = V.glow("gg", (.25, .85, .08), .30, (0, 1.6, .5), (3.4, 1, 2.6))
    K.light("AREA", (-3, -4, 4), 380, (1, .93, .82), 2, (0, 0, .5))
    K.light("AREA", (2.4, 1.8, -1), 200, (.10, .50, 1), 2, (0, 0, .5))

    def anim(t, lt, u):
        mv(t)
        z = lerp(2.4, -.5, ease(seg(u, 0, 1)))
        W.location = (.25 * math.sin(lt * 1.6), 0, z)
        W.rotation_euler = (.9 + .4 * math.sin(lt * 1.3), .5 * math.sin(lt * 1.1), lt * .7)
        k = .25 + 2.6 * ease(seg(u, .1, 1.))
        p = d * (rr * k)[:, None] * np.array([1.35, 1., .85]) + np.array([W.location.x, .1, z + .35 * k])
        p += .10 * np.sin(p[:, ::-1] * 3 + t)
        o.data.vertices.foreach_set("co", (p[:, None] + c[None] * sz[:, None, None]).astype(np.float32).ravel())
        o.data.update()
        G.location.z = z + .4
        cam((lerp(-1.6, 1.6, ease(u)), lerp(-4.2, -6.8, u), lerp(1.6, .5, u)), (0, 0, lerp(1.6, .35, u)), 27, roll=lerp(.18, -.14, u))
        return {}
    return anim


def s_twins(S, T):
    """Two shy beans under one lamp, alike as two peas. Which of them came with the bread?"""
    K.world((.010, .012, .040), 1)
    V.glow("w1", (.05, .55, .60), .45, (0, 9, .5), (7, 1, 4))
    L_, R_ = bug(None, 1, (.25, .90, .30)), bug(None, 1, (.25, .90, .30))
    K.prim("cylinder", "pd", K.pbr("pd", (.06, .07, .16), .25, coat=.8), None, loc=(0, 0, -.62), radius=2.0, depth=.2, vertices=100, bevel=.03)
    K.light("SPOT", (0, -2.2, 4.4), 1300, (1, .94, .82), .25, (0, 0, 0), angle=40, blend=.4)
    K.light("AREA", (-2.6, -2.6, 1.4), 70, (.6, .7, 1), 1.2, (0, 0, 0))
    ye = K.pbr("qy", (1, .62, .04), .3, coat=.6, emit=(1, .5, .02), es=.8)
    Q = K.empty("q", (0, .55, .62))
    # an Arabic question mark: its hook opens to the right
    K.tube("qm", [(-.24 * math.cos(a), 0, .22 + .24 * math.sin(a)) for a in np.linspace(PI, -.35, 18)] + [(-.02, 0, -.10), (0, 0, -.24)], .055, ye, Q)
    K.prim("uv_sphere", "qd", ye, Q, loc=(0, 0, -.44), scale=(.075,) * 3, segments=28, ring_count=18)

    def anim(t, lt, u):
        for (E, HR, ey), s in ((L_, -1), (R_, 1)):
            j = abs(math.sin(lt * 4 + (s > 0) * 1.5))
            E.location = (s * .80, -.2, -.18 + .10 * j)
            E.scale = (1.35 * s * -1, 1.35, 1.35)
            E.rotation_euler = (0, .10 * math.sin(lt * 4), s * -.25)
            for q, a, k in HR:
                q.rotation_euler = (0, a + .4 * math.sin(t * 9 - k * .9), 0)
            ey[1].location = (.035 * math.sin(lt * 3), -.055, .03)
            bl = (lt - .5) if s < 0 else (lt - .8)
            ey[0].scale = (1, 1, 1 if not 0 <= bl < .18 else max(.06, abs(1 - bl / .09)))
        Q.rotation_euler = (0, .12 * math.sin(lt * 3), .3 * math.sin(lt * 1.4))
        Q.scale = (ease(seg(lt, .2, .5)) + 1e-3,) * 3
        cam((lerp(1.6, -1.0, ease(u)), lerp(-4.8, -3.9, u), lerp(.9, .4, u)), (0, 0, .18), 29, roll=lerp(.10, -.10, u))
        return {}
    return anim


def s_guilty(S, T):
    """Face to face with a sandwich. It has never looked so dangerous."""
    mv = deep(seed=30)
    b = S3.burghi()
    W = sandwich(None, .55)
    GL = K.prim("uv_sphere", "dome", K.pbr("dm", (.8, .95, 1), .03, coat=1., alpha=.14), None, scale=(.36, .30, .32), segments=64, ring_count=40)
    swim()

    def anim(t, lt, u):
        mv(t)
        b.location, b.rotation_euler = (-.30, .1, .06 * math.sin(t * 1.6)), (0, .05, .55)
        k = seg(lt, 1.0, 1.4)
        C.act(t, T.amp(t, "B"), look=(.6, -.3), wide=.6, brow=lerp(-.6, .5, k), tilt=.10, nod=.08, yaw=.10, arms=(.6, 1.75), blink=lt - 1.1)
        W.location, W.rotation_euler = (.48, -.45, .92 + .03 * math.sin(t * 2)), (.8, 0, t * .5)
        GL.location = (.48, -.45, .97 + .03 * math.sin(t * 2))
        cam((lerp(1.2, -.9, ease(u)), lerp(-3.0, -2.5, u), lerp(1.0, 1.3, u)), (.06, 0, 1.08), 29, roll=lerp(-.11, .10, u))
        return {}
    return anim


def s_why(S, T):
    """He says it to the water, not to Burghi. Far above, through the ice, one small star moves."""
    mv = deep(n=160, seed=31)
    ceiling(4.6, .8)
    z = S3.ziad((.35, 0, 0), -.35)
    st = K.prim("ico_sphere", "sx", K.pbr("sxm", (1, .85, .5), .3, emit=(1, .70, .28), es=30), None, scale=(.045,) * 3, subdivisions=3)
    V.glow("sg", (1, .65, .25), .30, (-1.0, 3.4, 3.2), (.5, 1, .5))
    swim(.4)

    def anim(t, lt, u):
        mv(t)
        z.location.z = .05 * math.sin(t * 1.3)
        q = math.sin(lt * 1.8)
        hands(z, ((.45, -.22, 1.12 + .05 * q, .1, .2), (-.45, -.22, 1.12 + .05 * q, .1, .2)))
        K.face(z, brows=.35, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.15, pitch=lerp(.10, -.30, ease(seg(u, .3, .9))), blink=lt - .7)
        S3.wear(z)
        st.location = (lerp(-1.6, -.6, u), 3.0, 3.1)
        st.scale = (.045 * (1 + .3 * math.sin(t * 9)),) * 3
        cam((lerp(1.3, .3, ease(u)), lerp(-2.6, -3.4, u), lerp(1.5, .9, u)), (lerp(.2, -.1, u), 0, lerp(1.5, 1.85, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim
