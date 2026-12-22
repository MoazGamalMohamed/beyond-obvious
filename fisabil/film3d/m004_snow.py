"""FS-M001 «من على الباب؟», scene 4: it snows in the sea. Do not eat it.

Lines: 0 B snow! | 1 Z taste it | 2 B salty, what is it | 3 Z dead fish, and what they leave behind | 4 B my mouth was open | 5 Z weeks to fall | 6 Z the guests below | 7 B no dinner here, ever.
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    import m002_button as B2
    import sea
    import sea2 as Q
    from mathutils import Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_spit",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_snowfall)), dict(t0=w(1) - .3, f=live(s_cone)), dict(t0=w(2) - .55, f=live(s_taste)), dict(t0=w(3) - .25, f=live(s_flake)),
            dict(t0=w(4) - .25, f=live(s_spit)), dict(t0=w(5) - .3, f=live(s_journey)), dict(t0=w(6) - .25, f=live(s_guests)), dict(t0=w(7) - .3, f=live(s_brush))]


def flakes(n, box, seed=1, size=(.02, .07), col=(.95, .97, 1), es=.35):
    """Fluffy flakes: small clumps, each its own shape."""
    from mathutils import noise as N
    rnd = random.Random(seed)
    m = K.pbr("flk", col, .9, emit=(.65, .85, 1), es=es, sss=.3)
    out = []
    shapes = []
    for k in range(6):
        o = K.prim("ico_sphere", "fk", m, None, subdivisions=3)
        for v in o.data.vertices:
            v.co *= .7 + .9 * abs(N.noise(v.co * 1.9 + Vector((k * 7, 0, 0)))) + .4 * N.noise(v.co * 5)
        o.hide_render = True
        shapes.append(o.data)
    for i in range(n):
        o = bpy.data.objects.new("fl", rnd.choice(shapes))
        K.link(o)
        s = rnd.uniform(*size)
        o.scale = (s, s * rnd.uniform(.6, 1), s * rnd.uniform(.6, 1.2))
        p = Vector([rnd.uniform(-b, b) for b in box])
        out.append((o, p, rnd.uniform(0, 6), rnd.uniform(.7, 1.3)))
    return out


def fall(fl, t, box, speed=.45, at=(0, 0, 0)):
    for o, p, ph, v in fl:
        z = (p.z - speed * v * t + box[2]) % (2 * box[2]) - box[2]
        o.location = (at[0] + p.x + .25 * math.sin(t * .8 + ph), at[1] + p.y + .2 * math.cos(t * .7 + ph), at[2] + z)
        o.rotation_euler = (t * .5 * v + ph, t * .4 + ph, 0)


def s_snowfall(S, T):
    """A Christmas card one and a half kilometres down: warm window, slow white flakes, violet water."""
    K.world((.05, .02, .16), 1)
    K.Fog(10, 48, (.045, .02, .15), .35)
    sub = K.submarine()
    K.head_beams(sub, 900, .30, 8)
    b = C.robot()
    b.parent = sub
    b.location, b.scale = (0, -.72, -.62), (.62,) * 3
    K.light("POINT", (0, -.95, .55), 34, (1, .62, .25), .12, None, sub)
    K.light("AREA", (-5, -7, 6), 620, (.55, .55, 1), 4, (0, 0, 0))
    K.light("AREA", (6, 3, 2), 700, (1, .25, .6), 4, (0, 0, 0))
    box = (9, 9, 7)
    fl = flakes(620, box, 2, (.02, .085))

    def anim(t, lt, u):
        fall(fl, t, box)
        sub.location = (0, 0, .08 * math.sin(t * 1.3))
        sub.rotation_euler = (0, .03 * math.sin(t), -.15)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(t * 2.2), .5), wide=.8, brow=-.6, yaw=.3 * math.sin(t * 1.1), nod=-.12, arms=(1.8, 1.8 + .3 * math.sin(t * 8)), blink=lt - 2.4)
        e = ease(u)
        cam((lerp(-4.6, -.8, e), lerp(-8.2, -4.4, e), lerp(2.6, .45, e)), (0, -.8, lerp(.3, .12, e)), 32, roll=.05 * (1 - e))
        return {"depth": 2300}
    return anim


def cone_(parent=None):
    """A paper cone with a scoop of sea snow."""
    E = K.empty("cone", (0, 0, 0), parent)
    m = K.pbr("cn_p", (.98, .32, .10), .5, coat=.2)
    m2 = K.pbr("cn_s", (1, .95, .85), .5)
    for k in range(12):                                       # striped paper
        rr = [[(r * math.cos(2 * PI * (k + q) / 12), r * math.sin(2 * PI * (k + q) / 12), z) for q in (0, .5, 1.)] for r, z in ((.005, -.22), (.092, .0))]
        K.mesh("cn", rr[0] + rr[1], [(0, 1, 4, 3), (1, 2, 5, 4)], m if k % 2 else m2, E)
    sn = K.pbr("cn_w", (.93, .96, 1), .9, sss=.5, emit=(.7, .85, 1), es=.10, bump=.6, bscale=40)
    o = K.prim("uv_sphere", "sn", sn, E, loc=(0, 0, .045), segments=96, ring_count=64)
    for v in o.data.vertices:
        v.co *= .105 * (1 + .10 * noise.noise(v.co * 3) + .05 * noise.noise(v.co * 9))
    br = K.pbr("cn_b", (.55, .42, .30), .8)
    rnd = random.Random(3)
    for i in range(16):
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(0, 1))).normalized()
        K.prim("uv_sphere", "sp", br, E, loc=Vector((0, 0, .045)) + d * .107, scale=(rnd.uniform(.004, .010),) * 3, segments=10, ring_count=6)
    return E


def s_cone(S, T):
    """Ziad serves it like ice cream."""
    c = C.cabin()
    z, b = pair(c, .42, -.52, zy=-.1, by=-.15, zr=-.35, br=.4)
    K.light("AREA", (.3, -1.7, 2.2), 26, (1, .88, .72), .8, (0, -.3, 1.3))
    E = cone_()

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, .0, .7))
        R = K.mixp((-.30, -.20, 1.05, .5, .8), (-.24, -.52, 1.36, -.15, .9), k)
        K.arms(z, HANG[0], R)
        o = z.matrix_world @ Vector((R[0] + .02, R[1] - .13, R[2] + .05))
        E.location = o + Vector((0, 0, .10))
        E.rotation_euler = (.12 * math.sin(t * 3), .10 * math.sin(t * 2.2), t * .5)
        K.face(z, brows=.75, lids=.15, jaw=T.amp(t, "Z"), yaw=-.30, pitch=.05, blink=lt - 1.0)
        C.act(t, 0, look=(.8, .5), wide=.5 + .4 * k, brow=-.7, yaw=.55, nod=-.10, arms=(.8, 1.3 * k), blink=lt - .7)
        cam((lerp(.45, -.10, ease(u)), lerp(-1.88, -1.55, u), 1.34), (-.04, -.35, 1.32), 27, roll=.05 - .06 * u)
    return anim


def s_taste(S, T):
    """The gourmet at work. Very near."""
    c = C.cabin()
    b = C.robot()
    b.location, b.scale = (0, -.40, .02), (1.0,) * 3
    z = C.ziad((.62, .55, 0), -.5)
    K.light("AREA", (-.7, -1.8, 2.0), 30, (1, .88, .72), .8, (0, -.4, 1.2))
    E = cone_()
    E.scale = (1.15,) * 3
    sn = K.pbr("cr", (.93, .96, 1), .9, emit=(.7, .85, 1), es=.2)
    rnd = random.Random(8)
    cr = [(K.prim("ico_sphere", "cb", sn, None, scale=(rnd.uniform(.004, .011),) * 3, subdivisions=1), rnd.uniform(-.09, .09), rnd.uniform(0, 1), rnd.uniform(-.5, .5)) for _ in range(40)]
    w0 = .55

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, -.2, .25)) * (1 - ease(seg(lt, .9, 1.3)))
        m = bpy.data.objects["b_mouth"].matrix_world.translation
        E.location = (m.x + lerp(.24, .03, k), m.y - .16, m.z - lerp(.24, .10, k))
        E.rotation_euler = (.25 * k, -.35 * (1 - k), .4)
        ch = abs(math.sin(lt * 15)) if lt < 1.5 else 0       # chewing
        C.act(t, max(T.amp(t, "B"), .5 * ch), look=(.25 * math.sin(lt * 3), lerp(.7, .0, seg(lt, 1.2, 1.7))), wide=.0, brow=lerp(.1, -.6, ease(seg(lt, 1.6, 2.1))), tilt=.16 * math.sin(lt * 1.6), yaw=.10, arms=(1.3, 1.6), blink=lt - .55)
        for o, x, q, v in cr:
            a = (lt * 1.8 + q) % 1
            o.hide_render = lt > 1.7
            o.location = (m.x + x * .8 + v * a * .2, m.y - .06 - .1 * a, m.z - .02 - .5 * a * a)
        hands(z, HANG)
        K.face(z, brows=.9, lids=-.1, yaw=-.35, pitch=.06, blink=lt - 1.7)
        cam((lerp(.55, .05, ease(u)), lerp(-1.60, -1.42, u), lerp(1.02, 1.14, u)), (.05, -.45, 1.13), 31, roll=-.06 + .09 * u)
    return anim


def s_flake(S, T):
    """Into one single flake: scales like coins, a tiny skeleton, empty shells... and small round brown gifts."""
    K.world((.10, .02, .14), .8)
    K.Fog(9, 26, (.10, .03, .16), .25)
    rnd = random.Random(21)
    web = K.pbr("fw", (.80, .90, 1), .4, alpha=.5, sss=.5, emit=(.4, .55, 1), es=.10)
    for i in range(70):                                       # slime threads that hold it together
        a = Vector((rnd.gauss(0, 2.4), rnd.gauss(0, 2.0), rnd.gauss(0, 1.8)))
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized() * rnd.uniform(1.2, 3)
        K.tube("fw", [a, a + d * .5 + Vector((rnd.uniform(-.4, .4),) * 3), a + d], rnd.uniform(.008, .03), web, None, (.4, 1, .3))
    fluff = K.pbr("fw2", (.86, .90, .98), .9, sss=.6, bump=.9, bscale=9, alpha=.9)
    G = K.empty("G")
    for i in range(26):
        o = K.prim("ico_sphere", "ff", fluff, G, loc=(rnd.gauss(0, 2.2), rnd.gauss(.8, 1.6), rnd.gauss(0, 1.5)), subdivisions=5)
        s = rnd.uniform(.3, .8)
        for v in o.data.vertices:
            v.co *= s * (.8 + .6 * noise.noise(v.co * 1.7 + Vector((i, 0, 0))) + .22 * noise.noise(v.co * 6))
    cols = [K.pbr("sc%d" % i, c, .12, .75, coat=1.) for i, c in enumerate(((.35, .75, 1), (.95, .55, .95), (.45, 1, .75), (1, .85, .40)))]
    spin = []
    for i in range(34):                                       # scales
        E = K.empty("sc", (rnd.gauss(0, 1.9), rnd.uniform(-2.6, .6), rnd.gauss(0, 1.3)), G)
        r = rnd.uniform(.14, .30)
        o = K.prim("uv_sphere", "sc", rnd.choice(cols), E, scale=(r, r * .85, r * .10), segments=48, ring_count=16)
        for q in (.45, .7, .95):
            K.prim("torus", "sr", rnd.choice(cols), E, loc=(0, 0, r * .05), scale=(1, .85, .5), major_radius=r * q, minor_radius=.008, major_segments=40, minor_segments=6)
        spin.append((E, rnd.uniform(0, 6), rnd.uniform(.3, .9)))
    bone = K.pbr("bn", (.95, .92, .80), .35, sss=.3, coat=.4)
    B = K.empty("bones", (-.55, -2.1, .25), G)
    K.tube("bs", [(-.75, 0, .02), (-.2, 0, .06), (.4, 0, .02), (.85, 0, -.02)], .035, bone, B, (1.3, 1.1, .9, .5))
    for k in range(9):
        x = -.45 + .13 * k
        h = .30 * math.sin(PI * (k + 1.5) / 11.5)
        for s in (-1, 1):
            K.tube("br", [(x, 0, .05), (x + .06, .03, s * h * .6 + .04), (x + .12, 0, s * h + .02)], .014, bone, B, (1.2, 1, .3))
    K.prim("uv_sphere", "bh", bone, B, loc=(-.92, 0, .02), scale=(.25, .13, .20), segments=40, ring_count=24)
    K.prim("uv_sphere", "be", K.pbr("bk", (.01, .0, .02), .5), B, loc=(-.98, -.10, .06), scale=(.062, .05, .062), segments=24, ring_count=14)
    for s in (-1, 1):
        K.tube("bt", [(.85, 0, -.02), (1.0, 0, s * .12), (1.15, 0, s * .24)], .022, bone, B, (1, .8, .3))
    pel = K.pbr("pl", (.20, .085, .02), .35, coat=.8, col2=(.38, .20, .06), cscale=4, bump=.4, bscale=9)
    P = K.empty("pel", (1.5, -2.5, -.35), G)
    for i in range(9):                                        # the gifts
        a = i * 2.4
        o = K.prim("uv_sphere", "pp", pel, P, loc=(.24 * math.sqrt(i) * math.cos(a), .10 * math.sin(i * 3), .20 * math.sqrt(i) * math.sin(a)), rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), 0), scale=(.115, .115, .19), segments=32, ring_count=20)
    K.light("AREA", (-4, -6, 5), 420, (1, .93, .85), 2.5, (0, -1, 0))
    K.light("AREA", (5, -4, -3), 260, (.35, .55, 1), 3, (0, -1, 0))
    K.light("AREA", (2, 4, 4), 300, (1, .25, .55), 3, (0, 0, 0))
    p0 = T.w(3, 3) - T.w(3) + .25

    def anim(t, lt, u):
        for E, ph, v in spin:
            E.rotation_euler = (ph + t * v, .8 * math.sin(t * v + ph), ph)
        G.rotation_euler = (0, .06 * math.sin(t * .7), .05 * math.sin(t * .9))
        B.rotation_euler = (.25 * math.sin(t * 1.1), .1, .15 * math.sin(t * .8))
        P.rotation_euler = (.2, t * .4, .1)
        k = ease(seg(lt, p0 - .55, p0 + .15))
        dive = ease(seg(lt, 0, .9))
        P.scale = (1 + .18 * math.exp(-5 * max(0, lt - p0)) * (lt > p0),) * 3
        cam((lerp(-1.3, 1.25, k) + .15 * lt, lerp(-9.5, -5.3, dive), lerp(.7, -.15, k)), (lerp(-.55, 1.45, k), -2.2, lerp(.22, -.35, k)), 32, roll=.12 - .2 * u)
    return anim


def s_spit(S, T):
    """Realisation, then everything comes out."""
    c = C.cabin()
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.18, -.15, .02), (0, 0, .15), (1.0,) * 3
    z = C.ziad((.55, .25, 0), -.35)
    K.light("AREA", (.7, -1.8, 2.0), 30, (1, .85, .7), .8, (0, -.3, 1.2))
    E = cone_()
    rnd = random.Random(5)
    sn = K.pbr("cr", (.93, .96, 1), .9, emit=(.7, .85, 1), es=.2)
    cr = [(K.prim("ico_sphere", "cb", sn, None, scale=(rnd.uniform(.006, .022),) * 3, subdivisions=2), rnd.uniform(-.9, .9), rnd.uniform(-2.6, -1.1), rnd.uniform(-.2, 1.3), rnd.uniform(0, .5)) for _ in range(120)]
    s0 = T.we(4) - T.w(4) + .33

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, s0 - .12, s0))
        m = bpy.data.objects["b_mouth"].matrix_world.translation
        q = max(0, lt - s0)
        E.location = (m.x + .26 + .9 * q, m.y - .18 - .5 * q, m.z - .22 + 2.6 * q - 5 * q * q)
        E.rotation_euler = (9 * q, 5 * q, 0)
        C.act(t, max(T.amp(t, "B"), k * (q < .55)), look=(0, .1), wide=.9, brow=-1, tilt=.05 * math.sin(t * 40) * (1 - k), nod=lerp(-.05, .18, k) * (q < .6), arms=(1.6 + k, 1.6 + k), shake=.8)
        for o, vx, vy, vz, d in cr:
            a = q - d
            o.hide_render = a <= 0
            o.location = (m.x + vx * a, m.y - .05 + vy * a, m.z + vz * a - 2.4 * a * a)
        hands(z, HANG, GUARD, k)
        K.face(z, brows=1, lids=lerp(.2, -.8, k), yaw=-.35 + .6 * k, pitch=.05 + .1 * k, blink=9)
        cam((lerp(.30, .0, u), lerp(-1.55, -1.85, ease(seg(lt, s0, s0 + .4))), 1.22), (.02, -.2, 1.22), lerp(33, 25, ease(seg(lt, s0, s0 + .4))), roll=.05 * math.sin(lt * 5))
    return anim


def s_journey(S, T):
    """One flake falls through the whole sea, colour after colour, while day and night change places above it."""
    K.world((.02, .5, .75), 1)
    fog = K.Fog(9, 42, (.02, .4, .6), .3)
    big = flakes(1, (0, 0, 0), 9, (.62, .62), es=.55)[0]
    box = (10, 8, 8)
    fl = flakes(260, box, 4, (.015, .05))
    rnd = random.Random(6)
    fish = []
    fm = [K.pbr("jf%d" % i, c, .25, .3, coat=.8) for i, c in enumerate(((1, .75, .05), (1, .25, .1), (.1, .8, .95)))]
    for i in range(46):                                       # a bright school near the top
        o = K.prim("uv_sphere", "jf", fm[i % 3], None, scale=(.24, .07, .13), segments=20, ring_count=12)
        K.prim("cone", "jt", fm[i % 3], o, loc=(-1.25, 0, 0), rot=(0, PI / 2, 0), scale=(1, .5, 1), radius1=.9, radius2=.1, depth=.9, vertices=16)
        fish.append((o, rnd.uniform(-6, 6), rnd.uniform(-1, 6), rnd.uniform(-2.5, 1.5), rnd.uniform(1.0, 1.7)))
    js = [(C.jelly("y%d" % i, A.COLS[i % 5], rnd.uniform(.5, .9), i), Vector((rnd.choice((-1, 1)) * rnd.uniform(2.4, 5), rnd.uniform(1, 5), -13 - 4.2 * i)), rnd.uniform(0, 6)) for i in range(4)]
    S_ = Q.siphon("jsi", 24)
    S_[0].location = (4.5, 2.0, -38)
    key = K.light("AREA", (-3, -5, 6), 700, (1, 1, 1), 4, (0, 0, 0))
    key.data.use_shadow = True
    K.light("AREA", (4, -4, -3), 160, (.4, .6, 1), 3, (0, 0, 0))
    lights = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "AREA"]
    base = [o.location.copy() for o in lights]
    stops = [(0, (.02, .55, .72)), (.22, (.01, .28, .62)), (.42, (.02, .07, .34)), (.62, (.05, .015, .20)), (.85, (.012, .006, .05)), (1, (.004, .004, .02))]
    sun = K.prim("uv_sphere", "sun", K.pbr("sun", (0, 0, 0), .5, emit=(1, .9, .6), es=7), None, scale=(.7, .7, .7))
    moon = K.prim("uv_sphere", "moon", K.pbr("moon", (0, 0, 0), .5, emit=(.75, .85, 1), es=3), None, scale=(.5, .5, .5))

    def anim(t, lt, u):
        z = -44 * ease(u) ** 1.15
        big[0].location = (.3 * math.sin(lt * 1.3), 0, z)
        big[0].rotation_euler = (lt * .6, lt * .5, 0)
        fall(fl, t, box, .3, (0, 1, z))
        i = max(k for k in range(len(stops)) if stops[k][0] <= u)
        a, b = stops[i], stops[min(i + 1, len(stops) - 1)]
        q = 0 if a is b else (u - a[0]) / (b[0] - a[0])
        dn = .72 + .28 * math.sin(lt * 5.2)                   # days and nights race past
        dn = lerp(dn, 1, ease(seg(u, .3, .55)))
        fog.col(tuple(lerp(x, y, q) * dn for x, y in zip(a[1], b[1])))
        key.data.energy = lerp(900, 170, ease(seg(u, .1, .6))) * dn
        for o, p in zip(lights, base):
            o.location = p + Vector((0, 0, z))
        for k, o in enumerate((sun, moon)):
            g = lt * 2.6 + k * PI
            o.location = (5.5 * math.cos(g), 9, 1.4 + 5.0 * math.sin(g))
        for o, x, y, h, v in fish:
            o.location = ((x + v * 2.2 * lt + 8) % 16 - 8, y, h - 1.5 + .2 * math.sin(t * 2 + x))
        for j, p, ph in js:
            C.pulse(j, t, ph)
            j[0].location = p
        Q.siphon_pose(S_, t)
        cam((.9 * math.sin(lt * .5) + .3, -6.4, z + lerp(1.4, -.6, u)), (.4, 0, z + lerp(.5, .1, u)), 27, roll=.05 * math.sin(lt * .7))
        return {"depth": 11 + 4990 * ease(u) ** 1.15}
    return anim


def s_guests(S, T):
    """Down on the mud everybody waits with an open mouth, like children on a snow day."""
    K.world((.018, .035, .13), 1)
    K.Fog(9, 34, (.02, .035, .14), .25)
    mud = K.pbr("mud", (.36, .24, .17), .9, bump=.6, bscale=6, col2=(.24, .17, .20), cscale=1.4)
    K.terrain("mud", mud, (60, 50), 200, lambda x, y: .22 * K.fbm(x * .35, y * .35, 4.) + .5 * max(0, y - 6) * .12)
    rnd = random.Random(14)
    pal = [((.9, .15, .45), (1, .5, .6)), ((.35, .1, .8), (.7, .4, 1)), ((.95, .4, .05), (1, .75, .2)), ((.05, .55, .5), (.4, .95, .8)), ((.85, .08, .06), (1, .45, .3))]
    ck, ly, bs = [], [], []
    for i, (x, y, s) in enumerate(((-1.55, -.4, 1.05), (-.35, .1, 1.25), (.85, -.5, .95), (2.0, .6, 1.2), (-2.9, 1.2, 1.2), (3.3, 1.9, 1.3), (-1.2, 2.3, 1.2), (1.1, 2.7, 1.3), (-4.4, 3.2, 1.4), (5.1, 3.9, 1.4))):
        k = Q.cuke("g%d" % i, *pal[i % 5])
        k[0].location, k[0].scale = (x, y, .02), (s,) * 3
        ck.append((k, rnd.uniform(0, 6), s))
    for i, (x, y) in enumerate(((-2.3, 3.6), (.2, 4.4), (2.7, 3.4), (-5.2, 4.6), (4.2, 5.6), (-.9, 6.0))):
        l = Q.sea_lily("l%d" % i, ((1, .72, .05), (1, .30, .10), (.95, .35, .75))[i % 3])
        l[0].location, l[0].scale = (x, y, 0), (1.7,) * 3
        ly.append((l, rnd.uniform(0, 6)))
    for i, (x, y) in enumerate(((-.9, -1.5), (1.7, -1.2), (.4, -2.0), (-2.6, -.9))):
        b = Q.brittle("b%d" % i, ((1, .25, .05), (.95, .75, .1), (.8, .2, .6))[i % 3], (.95, .85, .75))
        b[0].location = (x, y, .04)
        bs.append((b, rnd.uniform(0, 6)))
    box = (8, 7, 4)
    fl = flakes(420, box, 7, (.02, .06), es=.5)
    K.light("AREA", (-4, -6, 7), 620, (1, .92, .8), 3, (0, 0, .5))
    K.light("AREA", (6, 2, 4), 420, (.35, .55, 1), 3, (0, 0, .5))
    K.light("AREA", (-6, 6, 3), 420, (.9, .2, .7), 3, (0, 1, .5))

    def anim(t, lt, u):
        fall(fl, t, box, .5, (0, 1.5, 3.4))
        for k, ph, s in ck:
            Q.cuke_move(k, t, ph)
            h = max(0, math.sin(t * 5.5 + ph))
            k[0].location.z = .02 + .13 * h                     # they hop with joy
            k[0].scale = (s * (1.04 - .06 * h), s * (1.04 - .06 * h), s * (.96 + .08 * h))
            k[0].rotation_euler = (-.18, .10 * math.sin(t * 2.7 + ph), .3 * math.sin(ph))
        for l, ph in ly:
            Q.lily_move(l, t, ph)
        for b, ph in bs:
            Q.brittle_move(b, t, ph, .7 + .3 * math.sin(t * 3 + ph))
        e = ease(u)
        cam((lerp(-2.6, 1.5, e), lerp(-5.0, -6.0, e), lerp(.7, 2.0, e)), (lerp(-.7, .5, e), 1.0, lerp(1.0, .95, e)), 28, roll=.05 - .08 * u)
        return {"depth": 5000}
    return anim


def s_brush(S, T):
    """A toothbrush, a lot of foam, a principle for life."""
    c = C.cabin()
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (.12, -.45, .02), (0, 0, -.15), (1.0,) * 3
    z = C.ziad((-.62, .15, 0), .5)
    K.light("AREA", (-.8, -1.8, 2.0), 30, (1, .9, .78), .8, (0, -.4, 1.2))
    H = K.empty("brush")
    hm, wm = K.pbr("bh", (1, .12, .30), .25, coat=.8), K.pbr("bw", (.95, .97, 1), .5)
    K.prim("cube", "bh", hm, H, loc=(.17, 0, 0), scale=(.20, .014, .010), bevel=.008, size=2)
    K.prim("cube", "bb", wm, H, loc=(.0, .022, 0), scale=(.042, .020, .012), bevel=.006, size=2)
    foam = K.pbr("foam", (.96, .98, 1), .35, sss=.4, coat=.6)
    rnd = random.Random(2)
    fo = [(K.prim("uv_sphere", "fo", foam, None, segments=20, ring_count=12), rnd.uniform(-.10, .10), rnd.uniform(-.05, .035), rnd.uniform(.012, .034), rnd.uniform(0, .5)) for _ in range(46)]
    air = K.pbr("bbl", (.8, .95, 1), .02, coat=1., alpha=.25)
    bu = [(K.prim("uv_sphere", "bu", air, None, scale=(q,) * 3, segments=24, ring_count=14), rnd.uniform(-.3, .3), rnd.uniform(0, 2.5), rnd.uniform(.2, .45)) for q in [rnd.uniform(.01, .032) for _ in range(26)]]

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = 1 - ease(seg(lt, T.we(7) - T.w(7) + .15, T.we(7) - T.w(7) + .4))
        s = math.sin(lt * 22) * k
        C.act(t, max(.35 * k, T.amp(t, "B")), look=(-.15, .05), wide=.0, brow=-.35, yaw=-.05 + .03 * s, tilt=.04 * s, arms=(1.0, 2.1 + .12 * s), blink=lt - 1.2 if lt < 2 else lt - 2.7)
        m = bpy.data.objects["b_mouth"].matrix_world.translation
        H.location = (m.x + .03 + .06 * s, m.y - .055, m.z + .01)
        H.rotation_euler = (0, .25, -.25)
        g = ease(seg(lt, .0, 1.4))
        for o, x, y, r, d in fo:
            q = r * ease(seg(g, d, d + .5)) * (1 + .1 * math.sin(t * 9 + x * 60))
            o.location, o.scale = (m.x + x, m.y - .018 - .02 * (1 - abs(x) * 8), m.z + y - .035 * g), (max(.0005, q),) * 3
        for o, x, d, v in bu:
            a = (lt + d) % 2.5
            o.location = (m.x + x * a + .03 * math.sin(t * 4 + d * 9), m.y - .1 - .05 * a, m.z + v * a)
        hands(z, HANG, ((.30, -.16, .98, 1.3, 0.), (-.10, -.26, 1.40, -.3, 1.7)), 1)
        K.face(z, brows=.4, lids=-.1, yaw=.40, pitch=.10, blink=lt - 1.9)
        cam((lerp(-.55, .25, ease(u)), lerp(-1.75, -1.58, u), lerp(1.36, 1.18, u)), (.02, -.42, 1.17), 29, roll=.05 - .07 * u)
        return {"fade": ease(seg(t, T.dur - .12, T.dur))}
    return anim


TITLE = None
SOURCES = [(3, 3, "NOAA Ocean Service"), (5, 6, "NOAA Ocean Service")]


# ---------- sound ----------
def music_moves(T):
    return [("lift", 0, T.we(0)), ("cut", T.w(3, 3) - .1, T.we(4) + .3), ("lift", T.w(5), T.we(6))]


def sfx(T):
    s0 = T.we(4) + .08
    return [("ding", .15, -8), ("ding", T.w(1), -10), ("riser", T.w(3) - .2, -10), ("boing", T.w(3, 3) + .05, -6), ("bubble", s0, 0), ("boing", s0, -5),
            ("bubble", T.w(5), -5), ("boing", T.w(6) + .1, -10), ("boing", T.w(6) + .5, -10), ("ding", T.w(6), -8), ("bubble", T.w(7), -6)]
