"""FILM 2, scene 10: through the floor. Under the city there is another one: amber caves full of worms and snails.

Lines: 0 B Ziad, the ground is splitting | 1 Z jump | 2 B we fell, where are we | 3 Z under the sea floor | 4 B and is anybody under the floor | 5 Z they thought nobody; then they lifted the rock | 6 B worms and snails, this is the lower storey |
7 Z under the city... a city | 8 B the water here drinks the rock | 9 Z what did you say | 10 B look, it goes in clean and comes out black | 11 Z it goes in with empty pockets and comes out with full ones | 12 Z Burghi, you are a genius | 13 B I know, but why
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import f205_snail as M5
    import f208_roses as M8
    import kit as K
    import sea5 as Z5
    import sea6 as Z6
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_jump", "s_fall")
SOURCES = [(5, 5, "Nature Communications (2024)"), (7, 7, "Nature Communications (2024)")]
AMB, JADE = (1, .50, .08), (.05, .85, .55)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_crack)), dict(t0=w(1) - .15, f=live(s_jump)), dict(t0=w(2) - .2, f=live(s_fall)), dict(t0=w(2, 1) - .15, f=live(s_heap)), dict(t0=w(3) - .25, f=live(s_cave)),
            dict(t0=w(4) - .25, f=live(s_echo)), dict(t0=w(5) - .25, f=live(s_nobody)), dict(t0=w(5, 4) - .25, f=live(s_lift)), dict(t0=w(6) - .25, f=live(s_there)), dict(t0=w(6, 2) - .25, f=live(s_flat)),
            dict(t0=w(7) - .3, f=live(s_double)), dict(t0=w(8) - .3, f=live(s_drinks)), dict(t0=w(9) - .25, f=live(s_what)), dict(t0=w(10) - .3, f=live(s_clean)), dict(t0=w(10, 3) - .25, f=live(s_black)),
            dict(t0=w(11) - .3, f=live(s_empty)), dict(t0=w(11, 3) - .25, f=live(s_full)), dict(t0=w(12) - .3, f=live(s_genius)), dict(t0=w(13) - .25, f=live(s_iknow))]


def cave(seed=51, k=1., tgt=(0, 0, 1.), top=3.3, near=6, far=26, flat=2.6, col=AMB):
    """A lava cave: dripping roof, honey light, jade pools. Returns floor height and sparks."""
    K.world((.030, .016, .006), 1)
    K.Fog(near, far, (.19, .085, .018), .85)
    V.glow("c1", col, .75 * k, (-5, 20, 2), (18, 1, 11))
    V.glow("c2", JADE, .30 * k, (8, 19, .5), (14, 1, 8))
    _, h = V.ground(seed, (50, 50), 190, (.11, .060, .030), (.36, .17, .05), 0, .7, flat)
    m = K.pbr("rf", (.13, .065, .030), .55, bump=.9, bscale=4, col2=(.42, .20, .05), cscale=1.2, coat=.25)
    N, L = 150, 24.
    r = random.Random(seed)
    D = [(r.uniform(-10, 10), r.uniform(-1.2, 14), r.uniform(.25, 1.5), r.uniform(.10, .30)) for _ in range(120)]
    cell = {}
    for d in D:
        for a in range(-2, 3):
            for b in range(-2, 3):
                cell.setdefault((int(d[0] // .6) + a, int(d[1] // .6) + b), []).append(d)
    v = []
    for j in range(N):
        for i in range(N):
            x, y = -L / 2 + L * i / (N - 1), -4 + L * j / (N - 1)
            z = top + .7 * K.fbm(x * .3, y * .3, seed) - .02 * y * 0
            for dx, dy, ln, w in cell.get((int(x // .6), int(y // .6)), ()):
                q = math.hypot(x - dx, y - dy) / (w * 2.2)
                if q < 1:
                    z -= ln * (1 - q) ** 1.7
            v.append((x, y, z))
    K.mesh("roof", v, [(j * N + i, (j + 1) * N + i, (j + 1) * N + i + 1, j * N + i + 1) for j in range(N - 1) for i in range(N - 1)], m, None)
    K.light("AREA", (-2.6, -3.4, 2.6), 200 * k, (1, .92, .80), 1.4, tgt)
    K.light("AREA", (3.4, 2.2, 1.0), 260 * k, AMB, 1.5, tgt)
    K.light("AREA", (-3.6, 3.0, 1.2), 170 * k, JADE, 1.5, tgt)
    return h, V.embers(80, ((-4.5, 4.5), (-2.5, 6), (0, 3.2)), 7, (1, .66, .16), (.005, .015), 5.)


def dust(E, t):
    V.ember_move(E, t, ((-4.5, 4.5), (-2.5, 6), (0, 3.2)), .10)


def slab(seed, x, y, z, r=1.4, th=.35, n=9):
    """One broken plate of sea floor."""
    rr = random.Random(seed)
    o = K.prim("cylinder", "slab", V.rock("slm", 2.), None, loc=(x, y, z), radius=r, depth=th, vertices=n, bevel=.05)
    for v in o.data.vertices:
        a = math.atan2(v.co.y, v.co.x)
        q = 1 + .22 * math.sin(a * 3 + seed) + .10 * math.sin(a * 5 + seed * 2)
        v.co.x, v.co.y = v.co.x * q, v.co.y * q
    return o


def shards(seed=61):
    """The floor as plates with lava light under them."""
    M1.mood(8, 34, (.06, .02, .02), M2.M1 and (.02, .45, .55), (1, .25, .02), 1.)
    lava = K.pbr("lv", (1, .3, .03), .5, emit=(1, .24, .015), es=2.6)
    K.prim("cube", "lv", lava, None, loc=(0, 0, -1.2), scale=(20, 20, .05), size=2)
    r = random.Random(seed)
    P = []
    for i in range(-3, 4):
        for j in range(-2, 6):
            x, y = i * 2.05 + (j % 2) * 1.0, j * 1.75
            P.append((slab(i * 10 + j, x, y, -.18, 1.12, .36, 7), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 1), Vector((x, y, -.18))))
    return P


def shake(P, k, t):
    for o, a, b, c, p in P:
        q = max(0, min(1, k * 1.6 - c * .6))
        o.location = p + Vector((0, 0, -.55 * q * q * (.4 + c) + .02 * math.sin(t * 40 + c * 9) * min(1, k * 3)))
        o.rotation_euler = (.30 * a * q, .30 * b * q, .2 * a * q)


def s_crack(S, T):
    """The plates part under six brass feet, orange light shoots up between them."""
    P = shards()
    B = M1.back_city(67, 11, 6)
    W, z, b = M2.ride()
    V.stow(W)
    K.light("AREA", (-2.6, -4, 4.2), 330, (1, .93, .85), 1.4, (0, 0, 1.6))
    K.light("AREA", (3.6, 2.5, 3), 240, (.1, .7, .8), 1.6, (0, 0, 1.6))
    K.light("AREA", (0, -1.8, .1), 90, (1, .28, .03), 2., (0, 0, 1.8))
    E = V.embers(120, ((-4, 4), (-2.5, 5), (-.4, 4)), 6, size=(.007, .022))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-4, 4), (-2.5, 5), (-.4, 4)), 1.6)
        shake(P, .15 + .75 * u, t)
        V.walk(W, t, 0, .3 + .15 * math.sin(t * 23))
        W["root"].rotation_euler = (.05 * math.sin(t * 17), .07 * math.sin(t * 13), 0)
        hands(z, GUARD, None, 1, 1)
        K.face(z, brows=1, lids=1, pitch=.30, yaw=.2, blink=9)
        C.act(t, T.amp(t, "B"), look=(.2, -.8), wide=1, brow=-1, nod=.2, shake=1, arms=(1.6, 1.6), blink=9)
        j = .03 * math.sin(t * 37)
        cam((lerp(-2.4, -.8, ease(u)) + j, lerp(-5.0, -5.6, u), lerp(.55, 1.5, u) + j), (0, 0, lerp(1.0, 1.4, u)), 26, roll=lerp(.12, -.10, u) + .02 * math.sin(t * 29))
        return {}
    return anim


def s_jump(S, T):
    """The machine leaps; what it stood on is no longer there. It hangs in the water and thinks about it."""
    P = shards(62)
    B = M1.back_city(68, 11, 6)
    W, z, b = M2.ride()
    V.stow(W)
    K.light("AREA", (-2.6, -4, 4.2), 330, (1, .93, .85), 1.4, (0, 0, 2.4))
    K.light("AREA", (3.6, 2.5, 3), 240, (.1, .7, .8), 1.6, (0, 0, 2.2))
    K.light("AREA", (0, -1.8, .1), 160, (1, .28, .03), 2.4, (0, 0, 2.4))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        shake(P, 1.0 + 1.4 * u, t)
        q = seg(lt, .0, .5)
        W["root"].location.z = 1.25 * math.sin(PI / 2 * min(1, q * 1.15)) - .9 * max(0, u - .72) ** 1.2 * 3
        V.walk(W, t * 3, 1., -.4, .8)
        W["root"].rotation_euler = (-.10, .12 * math.sin(t * 6), .1)
        hands(z, UP)
        K.face(z, brows=1, lids=1, jaw=T.amp(t, "Z"), pitch=-.05, blink=9)
        C.act(t, .5, look=(0, -.9), wide=1, brow=-1, arms=(2.8, 2.8), shake=1, blink=9)
        cam((lerp(1.8, .6, u), lerp(-5.2, -5.7, u), lerp(.4, .9, u)), (0, 0, lerp(1.7, 2.2, u)), 25, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_fall(S, T):
    """Down a shaft: bright rings of rock rush up past them."""
    K.world((.02, .01, .006), 1)
    K.Fog(4, 22, (.16, .06, .015), .85)
    V.glow("fl", (1, .42, .05), 1.4, (0, 15, 0), (12, 1, 12))
    m = V.rock("sh", 5.)
    N, M_ = 120, 220
    v = []
    for j in range(M_):
        for i in range(N):
            a = PI * .08 + PI * .84 * i / (N - 1)
            z = -9 + 18 * j / (M_ - 1)
            w = 2 * PI * j / (M_ - 1)                          # the wall repeats top and bottom, so it can roll for ever
            r = 3.3 + .55 * K.fbm(math.cos(a) * 1.6, math.cos(w) * 2.2, math.sin(w) * 2.2 + 5, 5) + .28 * abs(K.fbm(a * 3, math.cos(w) * 6, math.sin(w) * 6, 4))
            v.append((r * math.cos(a), r * math.sin(a), z))
    f = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M_ - 1) for i in range(N - 1)]
    A = [K.mesh("shaft", v, f, m, None) for _ in range(2)]
    W, z, b = M2.ride()
    V.stow(W)
    K.light("AREA", (-2.4, -4, 2.5), 300, (1, .92, .82), 1.4, (0, 0, .6))
    K.light("AREA", (1.8, -1, -3), 260, (1, .36, .04), 1.6, (0, 0, .6))
    K.light("AREA", (2.6, 1, 3.4), 160, JADE, 1.6, (0, 0, .6))
    F = M8.fizz(90, 5, ((-2.6, 2.6), (-2, 2.4), (-4, 4)), (.85, .97, 1), (.01, .05))

    def anim(t, lt, u):
        s = (t * 11) % 18
        A[0].location.z, A[1].location.z = s, s - 18
        for o, p, ph, vv in F:
            o.location = (p.x, p.y, -4 + (p.z + 4 + t * 9 * vv) % 8)
        W["root"].location = (.15 * math.sin(t * 5), 0, -.9)
        W["root"].rotation_euler = (.35 * math.sin(t * 3.1), lerp(-.5, .8, u), .3 * math.sin(t * 2.3))
        V.walk(W, t * 4, 1., -.6, .9)
        hands(z, UP, None, 1, 1)
        K.face(z, brows=1, lids=1, jaw=.9, blink=9)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(t * 14), .3), wide=1, brow=-1, arms=(3.0, 3.0), shake=1, blink=9)
        cam((lerp(-1.0, .8, u), -5.6, lerp(1.4, .2, u)), (0, 0, .5), 25, roll=lerp(-.35, .30, u))
        return {}
    return anim


def s_heap(S, T):
    """Landing: upside down, the peg leg in the air, dust and small stones still raining."""
    h, E = cave(52, tgt=(0, 0, .7))
    b = M5.footless()
    b.location, b.rotation_euler = (0, -.30, 1.47), (0, PI - .22, .15)
    St = [slab(i, -1.2 + .8 * i, .6 + .2 * (i % 2), .10 + .07 * i, .55, .22, 6) for i in range(4)]
    for i, o in enumerate(St):
        o.rotation_euler = (.3 * (-1) ** i, .25, i)
    N = Z6.nuggets(24, 3, 0)
    P = V.smoke(26, 71, (.20, .12, .05), (1, .7, .3), .45)

    def anim(t, lt, u):
        dust(E, t)
        for o, p, ph, vv in N:
            q = (p.z + t * .9 * vv) % 1
            o.location = (p.x * 1.6, p.y * .9, 3 * (1 - q * q))
        for i, (o, ph, a, w, s) in enumerate(P):
            k = .25 + .55 * min(1, lt * .9 + .2)
            o.location = (2.0 * k * math.cos(a) * (1 + w), 1.0 * math.sin(a) + .6, .15 + .35 * w * k)
            o.scale = (.42 * k * (1.2 - u * .6),) * 3
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 4), -.3), wide=.7, brow=-.5, yaw=.4 * math.sin(lt * 4), arms=(.6 + .1 * math.sin(t * 6), -.5), blink=lt - .6)
        b.rotation_euler = (0, PI - .22 + .08 * math.sin(t * 5) * (1 - .6 * u), .15)
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.3, -2.9, u), lerp(.5, .95, u)), (0, -.1, .80), 28, roll=lerp(.16, -.05, u))
        return {}
    return anim


def pool(x, y, r=1.):
    m = K.pbr("pl", (.02, .55, .42), .03, coat=1., emit=(.03, .75, .45), es=.35)
    o = K.prim("cylinder", "pool", m, None, loc=(x, y, .03), radius=r, depth=.03, vertices=64)
    o.scale = (1.5, .8, 1)
    return o


def s_cave(S, T):
    """The camera rises through hanging stone: a hall of honey light, and one tiny machine in it."""
    h, E = cave(53, 1.1, (0, 2, 1), 4.6, 9, 36, 3.)
    for x, y, r in ((-2.6, 2.4, 1.2), (3.0, 4.5, 1.5), (-.6, 7, 1.4)):
        pool(x, y, r)
    W, z, b = M2.ride()
    W["root"].location, W["root"].scale, W["root"].rotation_euler = (.7, 3.2, 0), (.62,) * 3, (0, 0, -.25)
    r = random.Random(4)
    G = [Z5.tubeworms(5, ((x - .4, x + .4), (y - .3, y + .3)), int(x * 9 + 40), (.5, 1.0), r=.045)[1] for x, y in ((-3.4, 1.6), (3.6, 2.6), (-1.6, 4.8), (2.6, 6.0))]

    def anim(t, lt, u):
        dust(E, t)
        for g in G:
            Z5.worm_sway(g, t)
        V.walk(W, t, 0)
        hands(z, HANG)
        K.face(z, brows=.8, lids=.8, jaw=T.amp(t, "Z"), pitch=-.2, yaw=.4 * math.sin(t * 1.4), blink=lt - .8)
        C.act(t, 0, look=(.5, .7), wide=.6, brow=.3, yaw=.4, nod=-.2, blink=lt - 1.1)
        cam((lerp(-2.6, .3, ease(u)), lerp(-3.8, -3.0, u), lerp(.7, 2.0, ease(u))), (lerp(.3, .5, u), 3, lerp(1.3, 1.5, u)), 23, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_echo(S, T):
    """Burghi shouts into a hole in the wall. From the hole, a row of eyes."""
    h, E = cave(54, .9, (0, 0, 1))
    rk = V.rock("hl", 1.5)
    o = K.prim("torus", "hole", rk, None, loc=(.75, .55, 1.0), rot=(PI / 2, 0, -.5), major_radius=.78, minor_radius=.36, major_segments=96, minor_segments=40)
    for v in o.data.vertices:
        v.co *= 1 + .16 * K.fbm(v.co.x * 2.2, v.co.y * 2.2, v.co.z * 2.2, 5)
    K.prim("uv_sphere", "blk", K.pbr("bk", (.004, .002, .002), 1.), None, loc=(.92, .95, 1.0), scale=(.72, .30, .72), segments=48, ring_count=32)
    r = random.Random(8)
    ey = []
    for x, z_ in ((-.30, .16), (.12, .30), (.32, -.06), (-.10, -.18)):
        e = K.empty("oe", (.85 + x, .58 + .18 * x, 1.0 + z_))
        e.rotation_euler = (0, 0, -.5)
        ey.append((e, Z5.eyes(e, .055, .068, 0, 0), r.uniform(.1, .5)))
    b = M5.footless()
    b.location, b.rotation_euler = (-.62, -.55, 0), (0, 0, 1.65)
    p = T.we(4) - T.w(4) + .1

    def anim(t, lt, u):
        dust(E, t)
        C.act(t, T.amp(t, "B"), look=(.2, .1), wide=.3, brow=.3, nod=.05, arms=(2.2, 2.2), blink=lt - .7)
        for e, y, d in ey:
            k = ease(seg(lt, p * .35 + d, p * .35 + d + .12))
            e.scale = (1, 1, max(.02, k))
            Z5.look(y, -.5, -.1, .055, (t + d * 5) % 2.1, .3)
        cam((lerp(-1.9, -.3, ease(u)), lerp(-3.2, -3.5, u), lerp(1.4, 1.1, u)), (lerp(-.1, .2, u), 0, 1.0), 28, roll=lerp(.08, -.07, u))
        return {}
    return anim


def lid_set(open_=False):
    """The sea floor seen from inside a hollow: warm mud below, a lid of black rock on top."""
    K.world((.012, .010, .010), 1)
    K.Fog(5, 20, (.06, .035, .015), .85)
    V.ground(55, (40, 40), 190, (.12, .065, .030), (.34, .17, .05), 0, .35, 2.4)
    m = V.rock("lid", 1.)
    ring = K.prim("torus", "rim", m, None, loc=(0, 0, 1.75), major_radius=2.9, minor_radius=.95, major_segments=120, minor_segments=48)
    for v in ring.data.vertices:
        v.co += v.co.normalized() * .30 * K.fbm(v.co.x * 1.3, v.co.y * 1.3, v.co.z * 1.3, 5)
    K.keep(ring, lambda c: c.y > -.9)                          # the near side is cut away for the camera
    lid = slab(3, 0, 0, 1.95, 2.35, .5, 11)
    return lid


def s_nobody(S, T):
    """What they believed: a hollow with nothing in it, not even light."""
    lid_set()
    l = K.light("SPOT", (0, -2.2, 1.0), 0, (1, .85, .6), .05, (0, 0, .2), None, 40, .4)
    l.visible_camera = False
    K.light("AREA", (0, 1.8, 1.0), 40, (.25, .35, .9), 1.5, (0, 0, .2))
    cw = K.pbr("cw", (.9, .9, .92), .6, alpha=.75)
    for i in range(7):                                          # one cobweb, the only tenant
        a = -.2 - i * .22
        K.tube("w", [(-1.8, .8, 1.35), (-1.8 + 1.0 * math.cos(a), .8, 1.35 + 1.0 * math.sin(a))], .005, cw)
    for j in range(1, 6):
        K.tube("w", [(-1.8 + .19 * j * math.cos(-.2 - i * .22), .8, 1.35 + .19 * j * math.sin(-.2 - i * .22)) for i in range(7)], .004, cw)

    def anim(t, lt, u):
        l.data.energy = 170 * (.8 + .2 * math.sin(t * 3))
        l.rotation_euler = (Vector((lerp(-1.5, 1.4, u), .6, .5)) - l.location).to_track_quat("-Z", "Y").to_euler()
        cam((lerp(-1.0, .8, ease(u)), lerp(-2.6, -2.2, u), lerp(1.2, .7, u)), (lerp(-.9, .6, u), .5, .75), 24, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_lift(S, T):
    """2023: an iron arm lifts the lid. Light falls in, and the whole household squints."""
    lid = lid_set()
    stl, yl = K.pbr("as", (.62, .65, .68), .22, 1.), K.pbr("ay", (1, .60, .03), .35, coat=.6)
    A = K.empty("arm", (0, 0, 0))
    for s in (-1, 1):
        K.tube("ac", [(s * .15, 0, 1.15), (s * .55, 0, .75), (s * .62, 0, .20), (s * .40, 0, -.05)], .085, stl, A, (1, 1, .9, .6))
    K.prim("uv_sphere", "aj", yl, A, loc=(0, 0, 1.2), scale=(.24,) * 3, segments=40, ring_count=28)
    K.tube("ab", [(0, 0, 1.2), (.7, .3, 2.4), (1.8, .8, 3.2)], .15, yl, A)
    sun = K.light("SPOT", (-.4, -.6, 7), 0, (.80, .95, 1), .3, (0, 0, 0), None, 40, .4)
    sun.visible_camera = False
    K.light("AREA", (-.6, -2.4, 1.6), 130, (1, .82, .55), 1.2, (0, 0, .4))
    N = Z5.snail()
    N["root"].location, N["root"].rotation_euler, N["root"].scale = (-.85, .1, .02), (0, 0, .4), (.62,) * 3
    G = Z5.tubeworms(9, ((-.2, 1.5), (.5, 1.2)), 9, (.6, 1.0), r=.06)[1]
    P = Z5.pompeii("pu")
    P["root"].location, P["root"].rotation_euler, P["root"].scale = (.55, -.45, .22), (-.35, 0, -.5), (.62,) * 3

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .75))
        lid.location = (1.7 * k, .9 * k, 1.95 + 1.5 * k)
        lid.rotation_euler = (.35 * k, .55 * k, .2 * k)
        A.location = lid.location + Vector((0, 0, .22))
        A.rotation_euler = lid.rotation_euler
        sun.data.energy = 7000 * k
        sq = 1 - ease(seg(lt, 1.0, 1.4))
        Z5.snail_move(N, t, 0, (.4, .9), .5 * (1 - sq), .09 if sq > .5 and k > .4 else 9, proud=.3 * k)
        Z5.worm_sway(G, t, lambda p, ph: lerp(1, .15, ease(seg(lt, .30 + .02 * ph, .45 + .02 * ph))) if lt < 1.0 else lerp(.15, 1, ease(seg(lt, 1.0 + .05 * ph, 1.5 + .05 * ph))))
        Z5.pomp_move(P, t, (.2, .8), .5, .09 if sq > .5 and k > .4 else 9, open_=.6 + .4 * (1 - sq))
        cam((lerp(1.2, -.3, ease(u)), lerp(-3.4, -3.0, u), lerp(.5, 1.15, u)), (0, 0, lerp(.6, 1.0, u)), 24, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_there(S, T):
    """They hang from everything: worms from the roof, snails up the wall, Burghi counting."""
    h, E = cave(56, 1., (0, 0, 1.2), 2.9)
    G = Z5.tubeworms(26, ((-3.2, 3.2), (.8, 4)), 21, (.6, 1.5), r=.06)[1]
    H = K.empty("top", (0, 1.2, 3.0))
    H.rotation_euler = (PI, 0, 0)
    G2 = Z5.tubeworms(16, ((-2.6, 2.6), (-1.4, 1.2)), 22, (.5, 1.0), H, .055)[1]
    N = []
    for i, (x, y, rz) in enumerate(((-1.5, -.1, .7), (1.45, .2, -.6), (.75, -.75, -.9))):
        n = Z5.snail("sn%d" % i)
        n["root"].location, n["root"].rotation_euler, n["root"].scale = (x, y, .02), (0, 0, rz), ((.55, .62, .36)[i],) * 3
        N.append(n)
    b = M5.footless()
    b.location = (-.2, -.35, 0)

    def anim(t, lt, u):
        dust(E, t)
        Z5.worm_sway(G, t, None, .08)
        Z5.worm_sway(G2, t, None, .10)
        for i, n in enumerate(N):
            Z5.snail_move(n, t + i, .8, (.6 * math.sin(t + i), .3), .2, (t + i) % 2.4)
        a = math.sin(lt * 5)
        C.act(t, T.amp(t, "B"), look=(.9 * a, .6), wide=.8, brow=.8, yaw=.5 * a, tilt=.12 * a, arms=(1.8 + .5 * a, 1.8 - .5 * a), blink=lt - .7)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.6, -3.2, u), lerp(1.9, 1.1, u)), (0, .2, 1.18), 26, roll=lerp(-.10, .08, u))
        return {}
    return anim


def rockwall(x0, x1, z0, z1, holes, seed=5, step=.035, hot=1.2):
    """A cut through the ground, face on, with rooms left open in it. holes = (cx, cz, half width, half height)."""
    m = V.rock("cut", hot, (.10, .055, .035), (.34, .15, .05))
    nx, nz = int((x1 - x0) / step), int((z1 - z0) / step)
    v, f, idx = [], [], {}

    def inside(x, z):
        for cx, cz, a, b in holes:
            q = 1 + .10 * math.sin(math.atan2(z - cz, x - cx) * 5 + cx * 3)
            if ((x - cx) / (a * q)) ** 4 + ((z - cz) / (b * q)) ** 4 < 1:
                return True
        return False
    ins = [[inside(x0 + step * i, z0 + step * j) for i in range(nx + 1)] for j in range(nz + 1)]

    def vid(i, j):
        if (i, j) not in idx:
            x, z = x0 + step * i, z0 + step * j
            idx[(i, j)] = len(v)
            top = .12 * K.fbm(x * 1.2, 3, seed) if j == nz else 0
            v.append((x, .13 * K.fbm(x * 1.1, z * 1.1, seed) + .05 * abs(K.fbm(x * 4, z * 4, seed)), z + top))
        return idx[(i, j)]
    for j in range(nz):
        for i in range(nx):
            if not (ins[j][i] and ins[j + 1][i] and ins[j][i + 1] and ins[j + 1][i + 1]):
                f.append((vid(i, j), vid(i + 1, j), vid(i + 1, j + 1), vid(i, j + 1)))
    o = K.mesh("cut", v, f, m, None)
    o.modifiers.new("s", "SOLIDIFY").thickness = -.45
    K.prim("cube", "cb", K.pbr("cbk", (.62, .30, .10), .9, bump=.5, bscale=6), None, loc=((x0 + x1) / 2, 1.5, (z0 + z1) / 2 - .1), scale=((x1 - x0) / 2, .05, (z1 - z0) / 2 - .1), size=2)
    K.prim("cube", "ct", m, None, loc=((x0 + x1) / 2, 2.2, z1 - .10), scale=((x1 - x0) / 2, 2.2, .10), size=2)
    return o


def bulb(x, z, e=16, y=.75):
    K.prim("uv_sphere", "bl", K.pbr("bl", (1, .85, .5), .2, emit=(1, .72, .30), es=1.6), None, loc=(x, y, z), scale=(.045,) * 3, segments=24, ring_count=16)
    K.tube("bw", [(x, y, z + .05), (x, y, z + .5)], .008, K.pbr("bw", (.02, .02, .02), .5), None)
    K.light("POINT", (x, y - .1, z - .08), e, (1, .70, .32), .06)


ROOMS = [(-1.55, -.95, .82, .52), (.45, -.95, .90, .52), (2.35, -1.0, .72, .55), (-.75, -2.25, .95, .52), (1.45, -2.30, 1.0, .52)]


def house(rooms=ROOMS, k=1.):
    """The lower storey, furnished."""
    rockwall(-4.2, 4.2, -3.3, 0, rooms, 5)
    red, wood, rug = K.pbr("fr", (.70, .05, .04), .6, coat=.2), K.pbr("fw", (.42, .18, .06), .45, coat=.4), K.pbr("fg", (.05, .40, .34), .8)
    A = []
    for i, (cx, cz, a, b) in enumerate(rooms):
        z = cz - b + .04
        bulb(cx + .45, cz + b - .20, 34 * k)
        K.prim("cylinder", "rg", rug, None, loc=(cx, .75, z), radius=a * .62, depth=.02, vertices=48).scale = (1, .55, 1)
        if i % 5 == 0:                                          # a snail in an armchair
            K.prim("cube", "f1", red, None, loc=(cx - .05, .85, z + .14), scale=(.34, .24, .10), bevel=.05, size=2)
            K.prim("cube", "f2", red, None, loc=(cx - .05, 1.08, z + .36), scale=(.34, .07, .30), bevel=.05, size=2)
            n = Z5.snail("hs")
            n["root"].location, n["root"].rotation_euler, n["root"].scale = (cx - .05, .62, z + .24), (0, 0, .35), (.44,) * 3
            A.append(lambda t, n=n: Z5.snail_move(n, t, 0, (.5 * math.sin(t), 0), .2, t % 2.6))
        elif i % 5 == 1:                                        # a worm in the bath
            K.prim("uv_sphere", "f3", K.pbr("bt", (.93, .93, .90), .15, coat=1.), None, loc=(cx, .75, z + .20), scale=(.46, .27, .20), segments=48, ring_count=32)
            p = Z5.pompeii("hp")
            p["root"].location, p["root"].rotation_euler, p["root"].scale = (cx - .10, .55, z + .58), (-.9, 0, .2), (.56,) * 3
            A.append(lambda t, p=p: Z5.pomp_move(p, t, (.4 * math.sin(t * 1.4), .2), .1, (t + 1) % 2.8, open_=1))
        elif i % 5 == 2:                                        # flowers that are not flowers, in a pot
            K.prim("cone", "f4", K.pbr("pt", (.70, .22, .07), .7), None, loc=(cx, .80, z + .13), radius1=.13, radius2=.20, depth=.26, vertices=40)
            H = K.empty("pot", (cx, .80, z + .20))
            g = Z5.tubeworms(5, ((-.16, .16), (-.08, .08)), 31, (.30, .58), H, .042)[1]
            A.append(lambda t, g=g: Z5.worm_sway(g, t, None, .1))
        elif i % 5 == 3:                                        # shrimps at a table
            K.prim("cylinder", "f5", wood, None, loc=(cx, .75, z + .30), radius=.32, depth=.04, vertices=48, bevel=.01)
            K.prim("cylinder", "f6", wood, None, loc=(cx, .75, z + .15), radius=.04, depth=.30, vertices=24)
            for s in (-1, 1):
                q = Z5.shrimp("hq%d" % s)
                q["root"].location, q["root"].rotation_euler, q["root"].scale = (cx + s * .52, .55, z + .50), (-.5, 0, s * -1.1), (.60,) * 3
                A.append(lambda t, q=q, s=s: Z5.shrimp_move(q, t, s, .5))
        else:                                                   # the crab dances for nobody
            y = Z5.yeti("hy", 6)
            y["root"].location, y["root"].scale = (cx, .55, z), (.62,) * 3
            A.append(lambda t, y=y: Z5.yeti_dance(y, t, 2., 1., 0, (0, .2), .2, t % 2.2, up=.4))
    return lambda t: [a(t) for a in A]


def s_flat(S, T):
    """The ground sliced like a cake: an apartment house of worms and snails, lamps on, somebody in the bath."""
    M1.mood(9, 40, (.05, .03, .03), JADE, AMB, .6)
    tick = house()
    K.light("AREA", (-2.4, -5.0, 1.2), 170, (1, .93, .84), 2.0, (0, .3, -1.6))
    K.light("AREA", (4.5, -3.5, -2.5), 120, (.3, .8, 1), 2., (0, .3, -1.6))

    def anim(t, lt, u):
        tick(t)
        q = ease(u)
        cam((lerp(-1.9, .3, q), lerp(-2.6, -4.7, q), lerp(-.8, -1.35, q)), (lerp(-1.4, .25, q), .4, lerp(-.95, -1.60, q)), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_double(S, T):
    """And back, and back: towers smoking on top, windows glowing below. Two cities, one roof."""
    M1.mood(12, 60, (.05, .025, .02), (.02, .50, .60), (1, .25, .03), 1.1)
    tick = house(k=1.6)
    m = V.rock("dt", 5.)
    P = []
    for i, (x, y, hh, r) in enumerate(((-2.7, .9, 2.3, .42), (-.7, 1.4, 3.4, .55), (1.5, 1.0, 2.0, .40), (3.1, 1.6, 2.9, .5))):
        _, mo = V.tower("dt%d" % i, hh, r, 90 + i, m, None, (x, y, -.05), 3, 60, 100)
        P.append((V.smoke(20, 90 + i), Vector((x, y, -.05)) + mo[0][0], mo[0][1]))
    B = M1.back_city(97, 12, 7, 4., -.2)
    G = Z5.tubeworms(16, ((.0, 3.2), (.25, .8)), 41, (.4, .8), r=.035)[1]
    N = Z5.snail()
    N["root"].location, N["root"].rotation_euler, N["root"].scale = (-1.7, .45, .0), (0, 0, .5), (.42,) * 3
    K.light("AREA", (-3.5, -6.0, 3.6), 620, (1, .93, .84), 2.4, (0, .5, -.3))
    K.light("AREA", (5, -3.5, 1.5), 260, (.2, .75, .9), 2.4, (0, .5, 0))

    def anim(t, lt, u):
        tick(t)
        M1.run_smoke(B, t)
        for i, (p, at, r) in enumerate(P):
            V.smoke_move(p, at, t + i * 2, r, 3.2, .22, 1.3, (.10, 0), i)
        Z5.worm_sway(G, t)
        Z5.snail_move(N, t, .6, (.4, .1), .2, t % 2.4)
        q = ease(u)
        cam((lerp(.5, -.4, q), lerp(-5.2, -9.0, q), lerp(-1.4, .8, q)), (lerp(.2, 0, q), .6, lerp(-1.5, .10, q)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def streams(n, col, y=0., r=.012):
    """Threads of water inside a crack."""
    m = K.pbr("sw", col, .03, coat=1., emit=col, es=.5, alpha=.8)
    b = K.prim("uv_sphere", "sw", m, None, segments=20, ring_count=14)
    return [b if i == 0 else K.link(bpy.data.objects.new("sw", b.data)) for i in range(n)]


def s_drinks(S, T):
    """Ear against the wall: behind it the blue water goes down a crack with small swallowing sounds."""
    h, E = cave(57, .8, (0, 0, 1))
    b = M5.footless()
    b.location, b.rotation_euler = (-.36, -.35, 0), (0, 0, -.35)
    wl = V.rock("wd", 2.2, (.12, .06, .03), (.42, .20, .05))
    N, M_ = 120, 110
    crack = lambda z: .62 + .16 * math.sin(z * 2.6) + .07 * math.sin(z * 7.1)
    v = []
    for j in range(M_):
        for i in range(N):
            x, z = .12 + 3.4 * max(0, i - 22) / (N - 23) - .10 * max(0, 22 - i) / 22, -.2 + 3.4 * j / (M_ - 1)
            d = abs(x - crack(z))
            v.append((x, -.42 + .10 * K.fbm(x * 1.5, z * 1.5, 4) + .32 * max(0, 1 - d / .11) ** .6 + .06 * max(0, 22 - i) + .25 * max(0, .25 - x) ** 1.0, z))
    K.mesh("wallb", v, [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M_ - 1) for i in range(N - 1)], wl, None)
    D = streams(60, (.12, .65, 1))
    K.light("POINT", (.62, -.55, 1.3), 10, (.2, .7, 1), .1)

    def anim(t, lt, u):
        dust(E, t)
        for i, o in enumerate(D):
            z = 3.0 - ((i / 60 * 3.2 + t * .8 + .10 * math.sin(i * 2.4)) % 3.2)
            o.location = (crack(z) + .035 * math.sin(i * 5.1), -.32 + .02 * math.sin(i * 3.3), z)
            s = .026 + .018 * math.sin(i * 1.7) ** 2
            o.scale = (s, s, s * 2.1)
        q = max(0, math.sin(lt * 7)) ** 4
        C.act(t, T.amp(t, "B"), look=(.9, .0), wide=.3 + .3 * q, brow=.5, yaw=.12, tilt=.26, nod=.0, arms=(.3, 1.3), blink=lt - 1.0)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.2, -2.7, u), lerp(1.3, 1.05, u)), (.18, -.3, 1.02), 29, roll=lerp(.09, -.07, u))
        return {}
    return anim


def in_cave_dome(seed, tgt=(0, 0, 2.1)):
    h, E = cave(seed, .55, tgt, 4.2)
    W = V.walker()
    V.stow(W)
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (0, 0, -.62)
    K.light("AREA", (-1.6, -2.8, 3.2), 135, (1, .92, .82), .9, tgt)
    return E, W, z


def s_what(S, T):
    """He stops in mid-shrug: whip pan onto a face that has just understood something."""
    E, W, z = in_cave_dome(58)

    def anim(t, lt, u):
        dust(E, t)
        V.walk(W, t, 0)
        k = ease(seg(lt, .05, .28))
        hands(z, HANG, ((.24, -.40, 1.52, -1.2, .5), (-.30, -.16, .98, 1.3, 0)), ease(seg(lt, .3, .6)))
        K.face(z, brows=lerp(0, 1, k), lids=lerp(0, .9, k), jaw=T.amp(t, "Z"), yaw=lerp(1.0, -.05, k), pitch=.04, lean=.10 * k, blink=lt - .02)
        cam((lerp(.9, -.1, ease(u)), lerp(-2.7, -1.75, ease(u)), 2.1), (0, -.1, 2.12), 33, roll=lerp(-.14, .04, ease(u)))
        return {}
    return anim


PIPE = [(-3.6, 1.45), (-2.6, 1.30), (-1.7, .75), (-.8, .20), (.2, .10), (1.1, .45), (1.75, 1.10), (2.1, 1.9), (2.2, 2.9)]


def pipe_at(q):
    x = q * (len(PIPE) - 1)
    i = min(int(x), len(PIPE) - 2)
    f = x - i
    p = [PIPE[max(0, min(len(PIPE) - 1, i + k))] for k in (-1, 0, 1, 2)]
    out = []
    for c in range(2):
        a, b, c_, d = (r[c] for r in p)
        out.append(.5 * (2 * b + (c_ - a) * f + (2 * a - 5 * b + 4 * c_ - d) * f * f + (3 * b - a - 3 * c_ + d) * f ** 3))
    return out


def bend_set(seed):
    """The water's road through the rock: in on the left, past the fire, out on the right."""
    M1.mood(7, 32, (.05, .03, .02), (.02, .5, .6), (1, .3, .03), .8)
    pts = [pipe_at(i / 160) for i in range(161)]
    m = V.rock("bs", 1.5, (.11, .06, .035), (.36, .17, .05))
    nx, nz, st = 200, 105, .04
    v = []
    for j in range(nz + 1):
        for i in range(nx + 1):
            x, z = -4 + st * i, -1.1 + st * j
            d = min((x - a) ** 2 + (z - b) ** 2 for a, b in pts[::4]) ** .5
            g = max(0, 1 - (d / .34) ** 2) ** .5
            v.append((x, .55 * g + .10 * K.fbm(x * 1.2, z * 1.2, seed) + .04 * abs(K.fbm(x * 5, z * 5, seed)), z))
    K.mesh("bsm", v, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)], m, None)
    lv = K.prim("uv_sphere", "lav", K.pbr("la", (1, .3, .03), .5, emit=(1, .26, .02), es=2.4, bump=.6, bscale=4), None, loc=(-.1, .15, -1.15), scale=(1.7, .35, .62), segments=64, ring_count=40)
    K.light("AREA", (-2.6, -4.0, 3.2), 300, (.9, .96, 1), 1.5, (-1, 0, .8))
    K.light("AREA", (2.5, -3.2, 2.8), 190, (1, .80, .55), 1.4, (1.4, 0, 1.0))
    K.light("POINT", (-.1, -.55, -.75), 60, (1, .3, .03), .4)
    return lv


def flow(D, t, v=.10):
    """Beads run along the road, blue before the fire, black after it."""
    for i, (o, a, b) in enumerate(D):
        q = (i / len(D) + t * v) % 1
        x, z = pipe_at(q)
        r = .11 * (.6 + .4 * math.sin(i * 2.3) ** 2) * (1 + .7 * max(0, q - .55))
        o.location = (x + .11 * math.sin(i * 4.1), .16 + .08 * math.sin(i * 1.9), z + .11 * math.cos(i * 5.3))
        o.scale = (r,) * 3
        m = a if q < .48 else b
        if o.data != m:
            o.data = m


def beads(n=130):
    a = K.prim("uv_sphere", "ba", K.pbr("ba", (.10, .60, 1), .03, coat=1., emit=(.05, .5, 1), es=.45, alpha=.88), None, segments=24, ring_count=16)
    b = K.prim("uv_sphere", "bb", K.pbr("bb", (.012, .010, .014), .25, coat=1.), None, segments=24, ring_count=16)
    da, db = a.data, b.data
    bpy.data.objects.remove(b)
    return [(a if i == 0 else K.link(bpy.data.objects.new("ba", da)), da, db) for i in range(n)]


def s_clean(S, T):
    """Left side of the picture: clear blue water strolls into the rock."""
    bend_set(71)
    D = beads()
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-3.0, -1.05, .02), (0, 0, .9), (.62,) * 3
    K.prim("cube", "sh", V.rock("shf", 1.), None, loc=(-3.0, -.9, -.32), scale=(.75, .6, .30), bevel=.06, size=2)

    def anim(t, lt, u):
        flow(D, t)
        C.act(t, T.amp(t, "B"), look=(.6, .4), wide=.2, brow=.6, yaw=.25, arms=(.3, 1.7 + .1 * math.sin(t * 5)), blink=lt - .7)
        q = ease(u)
        cam((lerp(-3.2, -1.2, q), lerp(-3.4, -4.3, u), lerp(1.5, .95, u)), (lerp(-2.6, -1.0, q), 0, lerp(1.0, .65, q)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_black(S, T):
    """Right side: the same water, black as a boot, shoots out of the chimney."""
    bend_set(71)
    D = beads()
    P = V.smoke(34, 77)
    at = Vector((2.2, .1, 2.75))
    V.tower("ch", 1.0, .55, 7, V.rock("chm", 4.), None, (2.2, .35, 2.2), 3, 60, 70, .45)

    def anim(t, lt, u):
        flow(D, t, .14)
        V.smoke_move(P, at + Vector((0, .2, .35)), t, .20, 4., .35, 1.4, (.05, 0))
        q = ease(u)
        cam((lerp(-.6, 1.5, q), lerp(-4.0, -4.6, u), lerp(.4, 2.2, q)), (lerp(.1, 1.7, q), 0, lerp(.25, 2.0, q)), 27, roll=lerp(.07, -.08, u))
        return {}
    return anim


def s_empty(S, T):
    """Meet the suspect: a drop in a mask turns out two empty pockets."""
    h, E = cave(59, 1., (0, 0, .7))
    D = Z6.drop()
    D["root"].scale = (1.35,) * 3
    D["root"].location = (0, -.2, .05)

    def anim(t, lt, u):
        dust(E, t)
        D["root"].location = (lerp(-1.6, 0, ease(seg(lt, 0, .8))), -.2, .06 + .10 * abs(math.sin(t * 6)) * (1 - seg(lt, .6, .9)))
        D["root"].rotation_euler = (0, 0, lerp(.9, .05, ease(seg(lt, .4, .9))))
        Z6.drop_act(D, t, 0, 0, (.7 * math.sin(t * 2.6), .1), .2, lt - 1.2, 0, (.2 - .5 * ease(seg(lt, .7, 1.0)),) * 2, 1 - seg(lt, .7, 1))
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.6, -2.7, u), lerp(.5, .95, u)), (lerp(-.4, 0, ease(u)), 0, .78), 29, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_full(S, T):
    """The same drop on the way out: black, hot, cheeks and pockets bulging, gold rolling off the sack."""
    h, E = cave(60, .9, (0, 0, .8), col=(1, .25, .03))
    D = Z6.drop()
    D["root"].scale = (1.35,) * 3
    N = Z6.nuggets(22, 5, .6)

    def anim(t, lt, u):
        dust(E, t)
        x = lerp(-.7, .75, u)
        y = abs(math.sin(t * 5))
        D["root"].location = (x, -.2, .05 + .16 * y)
        D["root"].rotation_euler = (0, .10 * math.sin(t * 5), .75)
        Z6.drop_act(D, t, .85, 1., (.8 * math.sin(t * 4), .2), .5, lt - .9, .2, (.9, .9), 1., .10 * (1 - y))
        for i, (o, p, ph, v) in enumerate(N):
            q = (t * .8 * v + p.z) % 1
            o.location = (x - .35 - 1.0 * q * (1 + .3 * p.x), .25 + .5 * p.y * q, max(.05, 1.35 + .7 * q - 2.6 * q * q))
            o.rotation_euler = (t * 5, t * 4 + ph, 0)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, .7, u)), (lerp(-.4, .35, u), 0, .88), 28, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_genius(S, T):
    """Ziad throws both arms up at the glass; the lamps of the machine flash like a photographer's."""
    E, W, z = in_cave_dome(61)
    b = C.robot()
    b.parent = W["body"]
    b.location, b.scale, b.rotation_euler = (-.55, -.30, .05), (.70,) * 3, (0, 0, .35)
    z.location = (.34, .10, -.62)
    L = K.light("AREA", (1.0, -2.8, 3.0), 0, (1, .95, .85), 1., (0, 0, 2.1))

    def anim(t, lt, u):
        dust(E, t)
        V.walk(W, t, 0, .15 * abs(math.sin(t * 7)))
        L.data.energy = 260 * max(0, 1 - abs(lt - .45) / .10) + 260 * max(0, 1 - abs(lt - .95) / .10)
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((.40, -.30, 1.78 + .04 * math.sin(t * 9), -1.3, 0), (-.40, -.30, 1.78 - .04 * math.sin(t * 9), -1.3, 0)), k)
        K.face(z, brows=1, lids=.6, jaw=max(.25 * k, T.amp(t, "Z")), yaw=-.55, pitch=.10, blink=lt - .8)
        C.act(t, 0, look=(.9, .4), wide=.5, brow=.9, yaw=.45, tilt=.08, arms=(.3, .5), blink=lt - .5)
        cam((lerp(1.2, -.3, ease(u)), lerp(-2.9, -2.5, u), lerp(1.7, 2.1, u)), (-.03, -.1, 2.02), 31, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_iknow(S, T):
    """He polishes his screw, looks away modestly, then stops: wait, why?"""
    E, W, z = in_cave_dome(62)
    b = C.robot()
    b.parent = W["body"]
    b.location, b.scale, b.rotation_euler = (-.10, -.42, .10), (.78,) * 3, (0, 0, .1)
    z.location = (.62, .42, -.62)
    p = T.w(13, 1) - T.w(13) + .15

    def anim(t, lt, u):
        dust(E, t)
        V.walk(W, t, 0)
        k = ease(seg(lt, p, p + .2))
        hands(z, HANG)
        K.face(z, brows=.3, yaw=-.6, blink=lt - .9)
        C.act(t, T.amp(t, "B"), look=(lerp(-.8, .3, k), lerp(.6, .0, k)), wide=.7 * k, brow=lerp(1, -.8, k), yaw=lerp(-.45, .10, k), nod=lerp(-.18, .05, k), tilt=lerp(-.12, .14, k), arms=(.2, lerp(2.7 + .12 * math.sin(t * 16), .6, k)), blink=lt - .2)
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.4, -1.9, u), lerp(2.15, 1.95, u)), (-.03, -.3, 1.95), 32, roll=lerp(-.08, .07, u))
        return {}
    return anim
