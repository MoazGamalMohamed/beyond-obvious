"""FILM 2, scene 7: suspect three, the worm with its head in the fridge and its tail in the oven. One picture, two worlds: orange and ice.

Lines: 0 B the wall has hair | 1 Z the Pompeii worm, its house is in the oven wall | 2 B why did she put her head out | 3 Z head in pleasant water, tail in eighty degrees | 4 B half in the fridge, half in the oven |
5 Z no animal we know stands more | 6 B does she steal screws | 7 Z with what? no hand, no foot | 8 B still I will write her name, I did not like her hair
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import f205_snail as M5
    import kit as K
    import sea5 as Z5
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "WHOI"), (5, 5, "WHOI")]
ICE = (.12, .55, 1)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_wall)), dict(t0=w(1) - .25, f=live(s_pop)), dict(t0=w(1, 3) - .3, f=live(s_house)), dict(t0=w(2) - .3, f=live(s_nose)), dict(t0=w(3) - .3, f=live(s_cut)),
            dict(t0=w(4) - .3, f=live(s_fridge)), dict(t0=w(5) - .3, f=live(s_podium)), dict(t0=w(6) - .25, f=live(s_lamp)), dict(t0=w(7) - .25, f=live(s_nohand)), dict(t0=w(8) - .3, f=live(s_write))]


def wall_scene(seed=161, n=26, k=1., hot=4.):
    """The side of a chimney, face on (y = 0, looking from -y): pits with worms in them."""
    K.world((.006, .012, .025), 1)
    K.Fog(6, 26, (.02, .05, .12), .7)
    m = V.rock("wl", hot)
    r = random.Random(seed)
    N, M_ = 210, 150
    v = []
    for j in range(M_):
        for i in range(N):
            x, z = -5 + 10 * i / (N - 1), -1 + 6 * j / (M_ - 1)
            y = .35 * K.fbm(x * .6, z * .6, seed, 6) + .16 * abs(K.fbm(x * 2, z * 2, seed + 4, 4)) + .03 * x * x
            v.append((x, y, z))
    K.mesh("wall_", v, [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M_ - 1) for i in range(N - 1)], m)
    f = lambda x, z: .35 * K.fbm(x * .6, z * .6, seed, 6) + .16 * abs(K.fbm(x * 2, z * 2, seed + 4, 4)) + .03 * x * x
    K.light("AREA", (-2.6, -4.2, 4.4), 230 * k, (.92, .96, 1), 1.4, (0, 0, 1.5))
    K.light("AREA", (3.4, -2.6, .2), 150 * k, (1, .35, .06), 1.4, (0, 0, 1.5))
    K.light("AREA", (-4, -1.5, 1.), 120 * k, ICE, 1.5, (0, 0, 1.5))
    E = V.embers(70, ((-4, 4), (-3, -.3), (-.5, 5)), 6, (1, .45, .06), (.005, .015))
    tube_ = K.pbr("pt", (.62, .56, .50), .7, bump=.5, bscale=9)
    return f, r, E, tube_


def nest(f, tube_, x, z, s=1., seed=1):
    """A paper tube in the wall with a worm inside."""
    y = f(x, z)
    R = K.empty("nest", (x, y, z))
    R.scale = (s,) * 3
    o = K.prim("cone", "tu", tube_, R, loc=(0, -.10, 0), rot=(PI / 2, 0, 0), radius1=.24, radius2=.30, depth=.55, vertices=40, end_fill_type="NOTHING")
    for p in o.data.vertices:
        p.co *= 1 + .14 * K.fbm(p.co.x * 7, p.co.y * 7, p.co.z * 7 + seed, 3)
    o.modifiers.new("s", "SOLIDIFY").thickness = .035
    P = Z5.pompeii("pw%d" % seed)
    P["root"].parent = R
    return R, P


def etick(E, t):
    V.ember_move(E, t, ((-4, 4), (-3, -.3), (-.5, 5)), .8)


def s_wall(S, T):
    """Burghi leans a hand on a wall. The wall is woolly, and it moves."""
    f, r, E, tu = wall_scene(161)
    N = [nest(f, tu, x, z, .8, i) for i, (x, z) in enumerate([(-1.6, 1.9), (-.4, 2.3), (.5, 1.7), (1.5, 2.2), (1.2, 1.0), (-1.0, .9), (2.4, 1.4)])]
    b = M5.footless()
    b.location, b.rotation_euler = (-.30, -1.55, .10), (0, 0, .95)

    def anim(t, lt, u):
        etick(E, t)
        k = ease(seg(lt, .3, .8))
        for i, (R, P) in enumerate(N):
            q = .15 + .10 * math.sin(t * 2 + i) + .55 * ease(seg(lt, .8 + .12 * i, 1.4 + .12 * i))
            P["root"].location = (0, -.25 - .28 * q, 0)
            Z5.pomp_move(P, t + i, (0, 0), 0, 9, open_=q)
        C.act(t, T.amp(t, "B"), look=(.9, .4), wide=.3 + .7 * k, brow=-.8 * k, yaw=.5 * k, arms=(.3, 1.6), shake=k, blink=lt - .4)
        cam((lerp(-2.6, -1.1, ease(u)), lerp(-4.2, -4.6, u), lerp(.8, 1.5, u)), (lerp(.2, .3, u), -.6, lerp(1.2, 1.5, u)), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_pop(S, T):
    """Pop: a crimson crown opens like an umbrella."""
    f, r, E, tu = wall_scene(162)
    R, P = nest(f, tu, 0, 1.5, 1.25, 3)
    R2 = [nest(f, tu, x, z, .75, 5 + i) for i, (x, z) in enumerate([(-1.7, 2.3), (1.8, 2.0), (1.5, .6)])]

    def anim(t, lt, u):
        etick(E, t)
        q = ease(seg(lt, .1, .4)) + .12 * math.sin(PI * seg(lt, .35, .6))
        P["root"].location = (0, .10 - .62 * q, .02 * math.sin(t * 2))
        P["root"].rotation_euler = (.0, 0, .15 * math.sin(t * 1.5))
        Z5.pomp_move(P, t, (.2 * math.sin(t * 2), 0), .4, lt - .8, open_=min(1, q))
        for i, (a, p) in enumerate(R2):
            p["root"].location = (0, -.42, 0)
            Z5.pomp_move(p, t + i * 2, (0, 0), 0, (t + i) % 2, open_=.9)
        cam((lerp(1.0, -.5, ease(u)), lerp(-3.4, -2.7, u), lerp(1.2, 1.7, u)), (0, -.3, 1.55), 31, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_house(S, T):
    """The wall is an oven: behind its red door the fire, and in the bricks the lady's front door with a number."""
    f, r, E, tu = wall_scene(163, k=.8, hot=9.)
    R, P = nest(f, tu, -.75, 1.75, 1.1, 3)
    brs, red, dk = K.pbr("ob", (.95, .58, .17), .2, 1.), K.pbr("or", (.70, .03, .02), .3, coat=.6), K.pbr("od", (.02, .015, .015), .5)
    O = K.empty("oven", (.95, -.25, 1.1))
    K.prim("cube", "o1", dk, O, scale=(.72, .22, .58), bevel=.06, size=2)
    K.prim("cube", "o2", K.pbr("of", (1, .35, .03), .3, emit=(1, .26, .02), es=1.1), O, loc=(0, -.21, 0), scale=(.60, .02, .46), bevel=.03, size=2)
    D = K.empty("odoor", (0, -.26, -.50), O)
    K.prim("cube", "o3", red, D, loc=(0, 0, .50), scale=(.70, .035, .52), bevel=.05, size=2)
    K.prim("cylinder", "o4", brs, D, loc=(0, -.09, .86), rot=(0, PI / 2, 0), radius=.032, depth=1.0, vertices=24, bevel=.01)
    for i in range(3):
        K.prim("cylinder", "ok", brs, O, loc=(-.4 + .4 * i, -.24, .72), rot=(PI / 2, 0, 0), radius=.075, depth=.08, vertices=32, bevel=.015)
    L = K.light("AREA", (.95, -.62, 1.1), 0, (1, .32, .04), .9, (.4, -3, 1.4))

    def anim(t, lt, u):
        etick(E, t)
        k = ease(seg(lt, .35, .8))
        D.rotation_euler = (1.35 * k, 0, 0)
        L.data.energy = 40 * k * (1 + .2 * math.sin(t * 21))
        P["root"].location = (0, -.45, 0)
        P["root"].rotation_euler = (0, 0, .45 * k)
        Z5.pomp_move(P, t, (.8 * k, -.2), .3 * k, lt - .5, open_=1)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.7, -3.9, u), lerp(1.9, 1.4, u)), (lerp(-.2, .2, u), -.2, 1.45), 29, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_nose(S, T):
    """Nose to nose, except neither has one."""
    f, r, E, tu = wall_scene(164)
    R, P = nest(f, tu, .55, 1.35, 1.2, 3)
    b = M5.footless()
    b.location, b.rotation_euler = (-.55, -1.15, .22), (0, 0, 1.35)

    def anim(t, lt, u):
        etick(E, t)
        k = ease(seg(lt, .1, .9))
        b.location.x = lerp(-.95, -.50, k)
        C.act(t, T.amp(t, "B"), look=(.3, .2), wide=.4, brow=.4, yaw=.25, nod=.06, tilt=.10 * math.sin(t * 2), arms=(.8, .4), blink=lt - .8)
        P["root"].location = (0, -.55, 0)
        P["root"].rotation_euler = (0, 0, -.75)
        Z5.pomp_move(P, t, (-.6, .0), .4, (lt - .8) if lt < 1.3 else 9, open_=1)
        cam((lerp(1.6, .5, ease(u)), lerp(-3.5, -3.2, u), lerp(1.7, 1.4, u)), (lerp(.1, -.05, u), -.8, 1.33), 30, roll=lerp(.09, -.06, u))
        return {}
    return anim


def split(k=1.):
    """The worm lying across the picture: tail end in a glowing oven, head end in blue ice."""
    K.world((.01, .015, .03), 1)
    V.glow("hot", (1, .24, .02), .95, (5.2, 8, 0), (8.5, 1, 9))
    V.glow("cold", (.10, .50, 1), .75, (-5.2, 8.6, 0), (8.5, 1, 9))
    P = Z5.pompeii("pm")
    P["root"].rotation_euler = (0, 0, -PI / 2)                 # head to the left
    P["root"].scale = (1.35,) * 3
    K.light("AREA", (-3.2, -4.2, 2.8), 210 * k, (.72, .88, 1), 1.4, (-1, 0, 0))
    K.light("AREA", (3.6, -3.0, -1.2), 330 * k, (1, .30, .04), 1.6, (1.6, 0, 0))
    K.light("AREA", (.2, 3.0, 3.4), 170 * k, (1, .9, .8), 1.4, (0, 0, 0))
    return P


def s_cut(S, T):
    """A cut through the wall: snowflakes on one side, sparks on the other, one animal in both."""
    P = split()
    rk = V.rock("cr", 0)
    for z0, s in ((-1.75, 1), (1.75, -1)):                      # the wall of the tube around the body
        o = K.prim("cube", "rk", rk, None, loc=(1.6, .3, z0), scale=(1.9, 1.0, 1.05), size=2)
        md = o.modifiers.new("s", "SUBSURF")
        md.subdivision_type, md.render_levels = "SIMPLE", 6
        t_ = bpy.data.textures.new("n", "CLOUDS")
        t_.noise_scale = .55
        d = o.modifiers.new("d", "DISPLACE")
        d.texture, d.strength = t_, .45
    E = V.embers(120, ((.9, 4.6), (-1.4, 1.2), (-2.2, 2.2)), 4, (1, .40, .04), (.008, .024))
    fl = K.pbr("fl", (.85, .95, 1), .2, emit=(.6, .85, 1), es=.7)
    r = random.Random(9)
    F = []
    for i in range(46):
        e = K.empty("fk", (r.uniform(-4.4, -.5), r.uniform(-1.2, 1.6), r.uniform(-2.2, 2.2)))
        for q in range(3):
            K.prim("cylinder", "f", fl, e, rot=(PI / 2 * 0, PI * q / 3, 0), radius=.010, depth=.17, vertices=6)
        F.append((e, e.location.copy(), r.uniform(0, 7), r.uniform(.5, 1.3)))
    # a thermometer under each half
    TM = []
    for x, col, h in ((-2.0, (.05, .45, 1), .24), (2.6, (1, .10, .02), .92)):
        e = K.empty("th", (x, -1.15, -1.15))
        K.prim("cylinder", "g", K.pbr("tg", (.92, .97, 1), .05, coat=1., alpha=.18), e, loc=(0, 0, .42), radius=.085, depth=.95, vertices=40, bevel=.03)
        c = K.pbr("tq%d" % (x > 0), col, .2, coat=.8, emit=col, es=1.1)
        K.prim("uv_sphere", "gb", c, e, loc=(0, 0, -.12), scale=(.15,) * 3, segments=36, ring_count=24)
        q = K.prim("cylinder", "gc", c, e, radius=.045, depth=1, vertices=28)
        TM.append((q, h, x))
    p1, p2 = T.w(3) - T.w(3) + .3, T.w(3, 4) - T.w(3) + .3

    def anim(t, lt, u):
        V.ember_move(E, t, ((.9, 4.6), (-1.4, 1.2), (-2.2, 2.2)), 1.2)
        for e, p, ph, v in F:
            e.location = p + Vector((.12 * math.sin(t * v + ph), 0, -((t * .18 * v) % .8)))
            e.rotation_euler = (t * v, t * .7 * v, ph)
        P["root"].location = (-1.25, 0, .04 * math.sin(t * 1.8))
        Z5.pomp_move(P, t, (0, .1), .1, lt - 1.2, open_=1)
        for (q, h, x), p in zip(TM, (p1, p2)):
            k = ease(seg(lt, p, p + .7)) * h * .85 + .03
            q.scale = (1, 1, k)
            q.location = (0, 0, -.03 + k / 2)
        x = lerp(-1.7, 1.2, ease(seg(lt, p1 + .3, p2 + .8)))
        cam((x, lerp(-6.0, -6.6, u), lerp(.5, .15, u)), (x * .55 + .15, 0, -.08), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fridge(S, T):
    """His version: a real kitchen, a worm between two appliances."""
    K.world((.16, .13, .09), 1)
    wall, flo, wh, red, stl = (K.pbr("kw", (.95, .60, .24), .8), K.pbr("kf", (.06, .28, .30), .4, coat=.4), K.pbr("kr", (.80, .92, .94), .22, coat=.8), K.pbr("ko", (.80, .06, .03), .25, coat=.8), K.pbr("ks", (.6, .63, .67), .2, 1.))
    K.prim("cube", "w", wall, None, loc=(0, 2.1, 2), scale=(8, .1, 4), size=2)
    K.prim("cube", "f", flo, None, loc=(0, 0, -.1), scale=(8, 6, .1), size=2)
    for x in range(-8, 9):
        K.prim("cube", "ti", K.pbr("ti", (.98, .90, .74), .3, coat=.6), None, loc=(x * .55, 1.98, .55), scale=(.26, .03, .26), bevel=.02, size=2)
    K.prim("cube", "fr", wh, None, loc=(-2.0, .9, 1.45), scale=(.72, .60, 1.45), bevel=.12, size=2)
    K.prim("cube", "fi", K.pbr("fi", (.10, .45, .85), .3, emit=(.15, .55, 1), es=1.4), None, loc=(-1.30, .55, 1.3), scale=(.03, .42, .70), bevel=.03, size=2)
    fd = K.empty("fd", (-1.27, .30, 1.3))
    K.prim("cube", "fd", wh, fd, loc=(.06, -.55, 0), scale=(.05, .55, .85), bevel=.04, size=2)
    K.prim("cube", "ov", red, None, loc=(2.0, .9, .85), scale=(.75, .62, .85), bevel=.08, size=2)
    K.prim("cube", "oi", K.pbr("oi", (1, .35, .03), .3, emit=(1, .25, .02), es=3.), None, loc=(1.24, .60, .95), scale=(.03, .42, .42), bevel=.03, size=2)
    for i in range(4):
        K.prim("cylinder", "kn", stl, None, loc=(1.5 + .32 * i, .26, 1.50), rot=(PI / 2, 0, 0), radius=.07, depth=.08, vertices=32, bevel=.015)
    P = Z5.pompeii("pm")
    P["root"].rotation_euler, P["root"].scale = (0, 0, -PI / 2), (1.30,) * 3
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.10, -.45, .0), (0, 0, 0), (.80,) * 3
    K.light("AREA", (-1.5, -3.8, 4.0), 260, (1, .93, .82), 1.6, (0, .5, 1))
    K.light("POINT", (-1.0, .2, 1.4), 30, (.2, .6, 1), .3)
    K.light("POINT", (1.0, .2, 1.0), 42, (1, .3, .03), .3)

    def anim(t, lt, u):
        fd.rotation_euler = (0, 0, -.35 + .08 * math.sin(t * 2))
        P["root"].location = (-1.35, .55, 1.12 + .05 * math.sin(t * 3))
        Z5.pomp_move(P, t, (.2, -.1), .7, lt - .6, open_=1)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 3.3), -.5), wide=.5, brow=.6, yaw=.35 * math.sin(lt * 3.3), arms=(1.7, 1.7), blink=lt - 1.1)
        cam((lerp(-.9, .7, ease(u)), lerp(-4.6, -4.9, u), lerp(1.4, 1.75, u)), (0, .6, 1.18), 27, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_podium(S, T):
    """The hottest animal on record, on a podium of basalt, crown and all."""
    K.world((.012, .014, .03), 1)
    K.Fog(7, 26, (.10, .035, .01), .7)
    V.glow("h1", (1, .30, .03), 1.2, (0, 11, 1.6), (10, 1, 8))
    rk = V.rock("pd", 5.)
    for x, h, r in ((0, 1.15, .72), (-1.45, .70, .66), (1.45, .48, .66)):
        o = K.prim("cylinder", "pd", rk, None, loc=(x, 0, h / 2 - .3), radius=r, depth=h + .6, vertices=8, bevel=.04)
    V.ground(3., (40, 40), 160, amp=.2)
    gd = K.pbr("gd", (1, .68, .16), .12, 1.)
    P = Z5.pompeii("pm")
    P["root"].scale = (1.15,) * 3
    P["root"].rotation_euler = (-.95, 0, .10)
    cr = K.empty("crown", (0, .02, .20), P["root"])
    cr.rotation_euler = (.55, 0, 0)
    K.prim("torus", "c0", gd, cr, major_radius=.115, minor_radius=.018, major_segments=48)
    for k in range(7):
        a = 2 * PI * k / 7
        K.prim("cone", "c1", gd, cr, loc=(.115 * math.cos(a), .115 * math.sin(a), .06), radius1=.032, radius2=.004, depth=.11, vertices=20)
        K.prim("uv_sphere", "c2", K.pbr("ru", (.9, .02, .05), .1, coat=1.), cr, loc=(.115 * math.cos(a), .115 * math.sin(a), .125), scale=(.016,) * 3, segments=16, ring_count=10)
    N = Z5.snail()
    N["root"].location, N["root"].rotation_euler, N["root"].scale = (-1.45, -.05, .70), (0, 0, .3), (.55,) * 3
    Y = Z5.yeti()
    Y["root"].location, Y["root"].scale = (1.45, -.05, .48), (.62,) * 3
    E = V.embers(150, ((-4, 4), (-2, 4), (0, 5)), 5, (1, .62, .10), (.008, .022))
    K.light("AREA", (-2.6, -4, 4), 260, (1, .93, .84), 1.4, (0, 0, 1.2))
    K.light("AREA", (3, 2, 2), 260, (1, .35, .05), 1.6, (0, 0, 1.2))
    K.light("AREA", (-3, 2.5, 1.5), 170, ICE, 1.6, (0, 0, 1.2))

    def anim(t, lt, u):
        V.ember_move(E, t, ((-4, 4), (-2, 4), (0, 5)), 1.1)
        q = ease(seg(lt, .0, .5))
        P["root"].location = (0, -.25, lerp(.6, 2.05, q) + .03 * math.sin(t * 2))
        Z5.pomp_move(P, t, (.4 * math.sin(t), .2), .2, lt - 1.1, open_=q)
        Z5.snail_move(N, t, .1, (.8, .8), .5, 9, proud=.2)
        Z5.yeti_dance(Y, t, 2.4, .8, 0, (-.7, .8), .4, 9, up=.8)
        a = lerp(-2.0, -1.25, u)
        cam((4.6 * math.cos(a), 4.6 * math.sin(a), lerp(.9, 1.9, ease(u))), (0, 0, lerp(1.2, 1.55, u)), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_lamp(S, T):
    """Interrogation: he turns a lamp on her."""
    f, r, E, tu = wall_scene(166, k=.35, hot=2.)
    R, P = nest(f, tu, .50, 1.35, 1.2, 3)
    b = M5.footless()
    b.location, b.rotation_euler = (-.75, -1.25, .20), (0, 0, 1.05)
    lp = K.empty("lamp", (-.05, -1.75, 2.15))
    K.prim("cone", "lc", K.pbr("lc", (.05, .30, .16), .3, coat=.8), lp, radius1=.24, radius2=.07, depth=.26, vertices=48, end_fill_type="NOTHING")
    K.prim("uv_sphere", "lb", K.pbr("lb", (1, .9, .7), .1, emit=(1, .82, .5), es=6), lp, loc=(0, 0, -.06), scale=(.07,) * 3, segments=24, ring_count=16)
    K.tube("lt", [(0, 0, .12), (-.10, -.05, .8), (-.3, -.1, 1.6)], .02, K.pbr("ls", (.6, .6, .65), .2, 1.), lp)
    s_ = K.light("SPOT", (0, 0, -.06), 420, (1, .84, .55), .05, None, lp, 58, .3)
    s_.visible_camera = False

    def anim(t, lt, u):
        etick(E, t)
        q = ease(seg(lt, .05, .4))
        lp.rotation_euler = (lerp(0, -.35, q), lerp(1.5, -.70, q) + .05 * math.sin(t * 4), 0)
        C.act(t, T.amp(t, "B"), look=(.5, .1), wide=.1, brow=.9, yaw=.15, nod=.10, arms=(.5, 1.6), blink=lt - .9)
        P["root"].location = (0, -.55, 0)
        P["root"].rotation_euler = (0, 0, -.35)
        Z5.pomp_move(P, t, (.6 * math.sin(t * 5), .2), .8, 9, open_=lerp(1, .55, q))
        cam((lerp(1.3, -.2, ease(u)), lerp(-4.0, -3.5, u), lerp(1.0, 1.4, u)), (.0, -.8, 1.38), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_nohand(S, T):
    """The accused pulls herself all the way out: a carpet with a face, and not one finger."""
    f, r, E, tu = wall_scene(167)
    R, P = nest(f, tu, .9, 1.9, 1.15, 3)

    def anim(t, lt, u):
        etick(E, t)
        q = ease(seg(lt, .1, 1.1))
        P["root"].location = (0, lerp(-.45, -1.7, q), -.12 * q)
        P["root"].rotation_euler = (.10 * q, .10 * math.sin(t * 6) * q, lerp(0, -.75, q) + .06 * math.sin(t * 5))
        Z5.pomp_move(P, t, (-.2, 0), .6, lt - .7, open_=1)
        cam((lerp(-1.9, -1.2, u), lerp(-4.6, -4.2, u), lerp(1.2, 1.9, u)), (lerp(.7, .35, q), -1.0, 1.75), 29, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_write(S, T):
    """He scratches her name down anyway, glaring at the hairdo, which turns its back on him."""
    f, r, E, tu = wall_scene(168)
    R, P = nest(f, tu, .95, 1.7, 1.15, 3)
    b = M5.footless()
    b.location, b.rotation_euler = (-.35, -1.3, .20), (0, 0, .35)
    pap = K.empty("pap", (0, 0, 0), bpy.data.objects["b_hand.-1"])
    K.prim("cube", "pa", K.pbr("pa", (.93, .84, .62), .8), pap, loc=(0, -.08, -.10), rot=(.4, 0, 0), scale=(.12, .008, .16), bevel=.004, size=2)
    for k in range(4):
        K.prim("cube", "ln", K.pbr("ln", (.15, .08, .04), .7), pap, loc=(.01 * (k % 2), -.105 + .012 * k * 0, -.02 - .05 * k), rot=(.4, 0, 0), scale=(.075 - .012 * (k % 3), .003, .006), size=2)
    p = T.w(8, 4) - T.w(8) + .2

    def anim(t, lt, u):
        etick(E, t)
        k = ease(seg(lt, p, p + .3))
        w = (1 - k) * math.sin(t * 22)
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, .9, k), lerp(-.7, .4, k)), wide=.1, brow=lerp(.2, .9, k), yaw=lerp(-.2, .5, k), nod=lerp(.2, -.05, k), arms=(1.35, 1.25 + .12 * w), blink=lt - .5)
        q = ease(seg(lt, p + .5, p + .9))
        P["root"].location = (0, -.50 + .45 * q, 0)
        P["root"].rotation_euler = (0, 0, -.45 * (1 - q) + .5 * q)
        Z5.pomp_move(P, t, (-.7, -.2), 0, lt - 1.0, open_=1 - .6 * q)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.9, -3.7, u), lerp(1.1, 1.6, u)), (.12, -.8, 1.38), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim
