"""FILM 2, scene 2: a city with no sun, and the first missing screw.

Lines: 0 B who built this city | 1 Z nobody, no engineer, no workers | 2 B and this tower? | 3 Z one like it stood in the Pacific, 15 storeys | 4 B what did they call it | 5 Z Godzilla | 6 B don't they know nice names |
7 Z the black smoke is not smoke, it is metals | 8 B my foot fell off | 9 Z fell off? | 10 B the screw is gone. There is a thief here!
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import kit as K
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 5, "WHOI"), (7, 7, "NOAA Ocean Service")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_reveal)), dict(t0=w(1) - .25, f=live(s_streets)), dict(t0=w(2) - .3, f=live(s_climb)), dict(t0=w(3, 4) - .3, f=live(s_storeys)), dict(t0=w(4) - .3, f=live(s_ask)),
            dict(t0=w(5) - .3, f=live(s_monster)), dict(t0=w(6) - .25, f=live(s_names)), dict(t0=w(7) - .3, f=live(s_metal)), dict(t0=w(8) - .3, f=live(s_foot)), dict(t0=w(9) - .25, f=live(s_down)),
            dict(t0=w(10) - .3, f=live(s_thief))]


def city(seed=3, n=15, y0=8, y1=46, half=17, hot=5., hole=None, smk=12):
    """Rows of towers with an avenue in the middle; every second one smokes."""
    r = random.Random(seed)
    m = V.rock("ct", hot)
    out = []
    for k in range(n):
        s = -1 if k % 2 else 1
        y = lerp(y0, y1, (k / n) ** 1.2)
        x = s * (r.uniform(3.6, half * .55) + y * .16)
        h = r.uniform(5, 14) * (1 + y * .012)
        _, mo = V.tower("ct%d" % k, h, r.uniform(.8, 1.6), seed * 7 + k, m, None, (x, y, -.3), 3, 40, 60)
        if k % 2 == 0 or k < 6:
            out.append((V.smoke(smk, seed + 60 + k), Vector((x, y, -.3)) + mo[0][0], mo[0][1]))
    return out


def ride(z0=0.):
    """The machine with both heroes under its dome."""
    W = V.walker()
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (.36, .10, -.62)
    b = C.robot()
    b.parent = W["body"]
    b.location, b.scale = (-.42, -.08, .05), (.74,) * 3
    return W, z, b


def s_reveal(S, T):
    """The machine walks out from behind a black wall, and the whole city opens."""
    M1.mood(9, 60)
    V.ground(9., (110, 110), 260, amp=1.1, flat=4.)
    B = city()
    W, z, b = ride()
    E = V.embers(170, ((-12, 12), (-2, 26), (0, 12)), 5, size=(.012, .040))
    K.light("AREA", (-7, -5, 9), 1500, (1, .88, .74), 3, (0, 2, 1))
    K.light("AREA", (8, 8, 2), 1700, (1, .28, .04), 4, (0, 6, 2))
    K.light("AREA", (-9, 14, 8), 2200, (.06, .65, .65), 5, (0, 10, 3))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-12, 12), (-2, 26), (0, 12)), .7)
        V.walk(W, t, 1.)
        W["root"].location, W["root"].rotation_euler = (lerp(-1.2, .3, u), lerp(.2, 3.4, u), .05), (0, 0, PI - .12)
        hands(z, HANG)
        K.face(z, brows=.7, lids=.5, yaw=.3 * math.sin(t), pitch=-.12)
        C.act(t, T.amp(t, "B"), look=(.4, .6), wide=.6, yaw=.3 * math.sin(t * 1.4))
        e = ease(u)
        cam((lerp(3.4, .6, e), lerp(-4.2, -8.4, e), lerp(.7, 3.6, e)), (lerp(.2, 0, e), lerp(4, 12, e), lerp(2.2, 4.4, e)), 24, roll=lerp(-.08, .0, u))
        return {}
    return anim


def s_streets(S, T):
    """No engineer, no workers: from above, the light cones sweep empty streets."""
    M1.mood(12, 60)
    V.ground(9., (110, 110), 260, amp=1.1, flat=3., hot=2.5)
    B = city(4, 13, 3, 34, 15)
    W, z, b = ride()
    E = V.embers(140, ((-10, 10), (0, 22), (0, 12)), 6, size=(.012, .036))
    K.light("AREA", (-7, -3, 14), 2600, (1, .84, .70), 4, (0, 8, 0))
    K.light("AREA", (9, 12, 3), 1500, (1, .28, .04), 4, (0, 8, 1))
    K.light("AREA", (-10, 18, 8), 1700, (.06, .65, .65), 5, (0, 10, 2))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-10, 10), (0, 22), (0, 12)), .7)
        V.walk(W, t, 1.)
        W["root"].location, W["root"].rotation_euler = (lerp(-.6, .8, u), lerp(5.5, 8.4, u), .05), (0, 0, PI - .35 + .3 * u)
        a = lerp(-1.1, -.55, u)
        cam((9.5 * math.cos(a), 6 + 10.5 * math.sin(a), lerp(10.5, 8.5, u)), (0, 8.2, 1.2), 26, roll=lerp(.10, -.03, u))
        return {}
    return anim


def giant(hot=7.):
    m = V.rock("gz", hot)
    o, mo = V.tower("gz", 24, 3.0, 13, m, None, (0, 9, -.6), 6, 110, 230, .45, 1.6)
    # a mushroom roof near the top, like the real one
    v, f, n = [], [], 96
    for j, (r, z) in enumerate(((1.6, 17.2), (3.8, 17.7), (4.7, 18.4), (4.5, 19.1), (3.0, 19.6), (1.2, 19.9))):
        for i in range(n):
            a = 2 * PI * i / n
            q = 1 + .22 * K.fbm(math.cos(a) * 2, math.sin(a) * 2, j * .3 + 4)
            v.append((r * q * math.cos(a), 9 + r * q * math.sin(a), z + .5 * K.fbm(math.cos(a) * 3, math.sin(a) * 3, j)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(5) for i in range(n)]
    K.mesh("roof", v, f, m)
    P = [(V.smoke(26, 70 + k), Vector((4.1 * math.cos(a), 9 + 4.1 * math.sin(a), 19.0)), .5) for k, a in enumerate((-1.9, -.9, .2))]
    P.append((V.smoke(34, 80), Vector((0, 9, -.6)) + mo[0][0], .9))
    return P


def s_climb(S, T):
    """One tower that does not end: the camera climbs it and the machine shrinks to a toy."""
    M1.mood(12, 70)
    V.ground(9., (110, 110), 240, amp=1.1, flat=5.)
    G = giant(5.)
    B = city(6, 8, 16, 44, 26, smk=9)
    W, z, b = ride()
    W["root"].location, W["root"].rotation_euler = (.8, 2.4, .05), (0, 0, PI + .2)
    E = V.embers(150, ((-8, 8), (-2, 14), (0, 24)), 7, size=(.014, .042))
    K.light("AREA", (-10, -8, 14), 3400, (1, .86, .72), 5, (0, 8, 9))
    K.light("AREA", (11, 5, 5), 1300, (1, .28, .04), 4, (0, 9, 9))
    K.light("AREA", (-10, 18, 14), 3400, (.06, .65, .65), 5, (0, 10, 12))

    def anim(t, lt, u):
        M1.run_smoke(G + B, t)
        V.ember_move(E, t, ((-8, 8), (-2, 14), (0, 24)), .9)
        V.walk(W, t, .3)
        C.act(t, T.amp(t, "B"), look=(.2, 1), wide=.8, nod=-.3)
        e = ease(u)
        cam((lerp(3.2, 6.8, e), lerp(-3.0, -7.0, e), lerp(1.2, 13.5, e)), (.4, lerp(6, 8.5, e), lerp(2.0, 12.4, e)), lerp(27, 21, e), roll=lerp(.05, -.09, u))
        return {}
    return anim


def s_storeys(S, T):
    """Fifteen storeys: rings of light count them up the tower, and a house for scale."""
    M1.mood(16, 80)
    V.ground(9., (110, 110), 240, amp=1.1, flat=5.)
    G = giant(4.)
    K.light("AREA", (-10, -8, 14), 4200, (1, .86, .72), 5, (0, 8, 9))
    K.light("AREA", (11, 5, 5), 1100, (1, .28, .04), 4, (0, 9, 9))
    K.light("AREA", (-12, 18, 14), 3400, (.06, .65, .65), 5, (0, 10, 12))
    wall, win, roof = K.pbr("hw", (.55, .42, .26), .7), K.pbr("hn", (1, .7, .25), .3, emit=(1, .58, .16), es=.8), K.pbr("hr", (.80, .10, .04), .5)
    F = []
    for k in range(15):                                       # a block of flats grows beside it, floor by floor
        e = K.empty("flr", (-7.2, 6.5, k * 1.5))
        K.prim("cube", "fl", wall if k % 2 else K.pbr("hw2", (.50, .24, .12), .7), e, loc=(0, 0, .72), scale=(1.7, 1.5, .70), bevel=.05, size=2)
        for x in (-1, 0, 1):
            K.prim("cube", "wi", win, e, loc=(x * 1.02, -1.51, .75), scale=(.28, .03, .36), bevel=.02, size=2)
        for y in (-.7, .7):
            K.prim("cube", "wi", win, e, loc=(1.71, y, .75), scale=(.03, .28, .36), bevel=.02, size=2)
        F.append(e)
    rf = K.prim("cone", "rf", roof, None, loc=(-7.2, 6.5, 0), rot=(0, 0, PI / 4), radius1=2.7, radius2=.1, depth=1.6, vertices=4)
    d0 = .15
    st = 1.35 / 15

    def anim(t, lt, u):
        M1.run_smoke(G, t)
        top = 0
        for k, e in enumerate(F):
            q = seg(lt, d0 + st * k, d0 + st * k + .22)
            b = ease(q) + .25 * math.sin(PI * q)
            e.scale = (max(.001, min(1.12, b)), max(.001, min(1.12, b)), max(.001, b))
            e.location.z = 1.5 * k
            top = max(top, 1.5 * (k + 1) * (q > 0))
        rf.location.z = top + .8
        rf.scale = (min(1, seg(lt, 0, .3)),) * 3
        cam((lerp(2, 7, u), lerp(-21, -23, u), lerp(3, 14, ease(u))), (-2.6, 8, lerp(6.5, 11.5, ease(u))), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def two_shot(tgt=(0, 0, 2.1)):
    M1.mood()
    V.ground(9., (60, 60), 200, amp=.7, flat=2.6)
    B = M1.back_city(51, 8, 6)
    W, z, b = ride()
    V.stow(W)
    K.light("AREA", (-1.8, -3.2, 3.3), 110, (1, .92, .82), .9, tgt)
    K.light("AREA", (2.4, .8, 1.6), 130, (1, .30, .05), 1., tgt)
    K.light("AREA", (-2.4, 1.8, 3.0), 90, (.10, .75, .70), 1.2, tgt)
    K.light("AREA", (0, -.75, 1.45), 5, (1, .6, .25), .5, tgt)
    E = V.embers(70, ((-3, 3), (-2.2, 4), (.6, 4)), 8, size=(.006, .018))
    return B, W, z, b, E


def s_ask(S, T):
    """Both under the dome, noses up; Burghi with a notebook face."""
    B, W, z, b, E = two_shot()

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        hands(z, HANG)
        K.face(z, brows=.6, lids=.2, pitch=-.16, yaw=-.25, blink=lt - .6)
        C.act(t, T.amp(t, "B"), look=(.5, .7), wide=.3, brow=.4, yaw=.25, nod=-.15, tilt=.10, arms=(.3, .9 * ease(seg(lt, .1, .4))), blink=lt - .9)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.7, -2.9, u), lerp(1.5, 1.8, u)), (-.08, -.2, lerp(2.05, 2.0, u)), 32, roll=lerp(.09, -.03, u))
        return {}
    return anim


def s_monster(S, T):
    """For one breath the tower looks like its name: two furnace eyes open and it roars smoke."""
    M1.mood(12, 60, (.12, .02, .01))
    V.ground(9., (110, 110), 240, amp=1.1, flat=5.)
    G = giant(12.)
    eye = K.pbr("gy", (1, .35, .03), .3, emit=(1, .30, .02), es=14)
    EY = []
    for s in (-1, 1):
        e = K.empty("ge", (s * 1.75, 4.55, 18.5))
        e.rotation_euler = (0, s * .32, 0)
        K.prim("uv_sphere", "gs", eye, e, scale=(.95, .45, .42), segments=48, ring_count=32)
        K.prim("uv_sphere", "gp", K.pbr("gp", (.01, .003, .002), .1, coat=1.), e, loc=(0, -.38, 0), scale=(.13, .14, .40), segments=32, ring_count=20)
        EY.append(e)
    J = V.smoke(40, 99, (.03, .012, .010), (1, .25, .02))
    K.light("AREA", (-9, -8, 9), 3600, (1, .72, .52), 4, (0, 8, 14))
    K.light("AREA", (0, 0, 2), 2600, (1, .22, .02), 4, (0, 8, 14))
    K.light("AREA", (-10, 16, 18), 3400, (.06, .65, .65), 5, (0, 10, 16))
    E = V.embers(170, ((-9, 9), (-6, 12), (2, 26)), 12, size=(.02, .06))

    def anim(t, lt, u):
        M1.run_smoke(G, t * 1.6)
        V.ember_move(E, t, ((-9, 9), (-6, 12), (2, 26)), 2.6)
        k = ease(seg(lt, .12, .32))
        for e in EY:
            e.scale = (1, 1, max(.02, k + .12 * math.sin(t * 31) * k))
        V.smoke_move(J, (0, 5.2, 16.2), t * 1.5, .55 * k + .01, 8, .5, 1.6, (0, -.6))
        sh = .10 * k * math.exp(-1.2 * max(0, lt - .3))
        cam((lerp(-3.4, 1.6, u) + sh * math.sin(t * 47), lerp(-9.5, -6.5, ease(u)), 7.5 + sh * math.sin(t * 39)), (0, 6, 16.8), 23, roll=lerp(.13, -.10, u))
        return {}
    return anim


def s_names(S, T):
    """Burghi is offended on behalf of all towers."""
    B, W, z, b, E = two_shot((-.3, 0, 2.0))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0)
        hands(z, HANG)
        K.face(z, brows=.1, lids=-.1, yaw=-.45, blink=lt - .9)
        C.act(t, T.amp(t, "B"), look=(-.1, .1), wide=.2, brow=-.7, yaw=-.12 + .12 * math.sin(lt * 5), tilt=.14 * math.sin(lt * 3.2), arms=(1.3 + .5 * math.sin(lt * 8), 1.3 - .5 * math.sin(lt * 8)), blink=lt - .4)
        cam((lerp(.35, -.65, ease(u)), lerp(-2.35, -1.95, u), lerp(2.15, 1.75, u)), (-.36, -.1, 1.93), 33, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_metal(S, T):
    """Into the smoke: it is not soot but a storm of tiny crystals: brass, copper, black iron."""
    K.world((.02, .010, .008), 1)
    K.Fog(4, 16, (.06, .045, .05), .8)
    r = random.Random(5)
    ms = [K.pbr("c0", (.95, .62, .18), .14, 1.), K.pbr("c1", (.85, .28, .10), .16, 1.), K.pbr("c2", (.45, .47, .52), .10, 1.), K.pbr("c3", (.40, .55, .60), .10, 1.)]
    base = []
    for m in ms:
        for kind in (0, 1):
            o = K.prim("cube", "cr", m, None, size=2, scale=(1, 1, 1)) if kind == 0 else K.prim("ico_sphere", "cr", m, None, subdivisions=1)
            o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
            base.append(o.data)
            bpy.data.objects.remove(o)
    Q = []
    for i in range(520):
        o = K.link(bpy.data.objects.new("cr", base[r.randrange(len(base))]))
        s = r.uniform(.03, .13) * (1.8 if i < 16 else 1)
        o.scale = (s, s * r.uniform(.6, 1), s * r.uniform(.6, 1.2))
        Q.append((o, r.uniform(0, 2 * PI), r.uniform(.25, 3.0), r.uniform(0, 7), r.uniform(.6, 1.5), r.uniform(-1, 1)))
    P = V.smoke(26, 6)
    K.light("AREA", (-2.2, -3.4, 2.5), 520, (1, .9, .78), 2.2, (0, 0, 0))
    K.light("AREA", (2.6, -2.2, -2.2), 620, (1, .32, .05), 1.4, (0, 0, 0))
    K.light("AREA", (2.6, -1.5, 2.6), 420, (.10, .8, .8), 2., (0, 0, 0))

    def anim(t, lt, u):
        V.smoke_move(P, (0, 2.8, -4), t, .9, 9, .35, 1.2)
        for o, a, rr, h, v, s in Q:
            z = -3.4 + (h + 1.9 * v * t) % 7
            q = a + (.9 * t + .3 * z) * (1 / (.5 + rr))
            o.location = (rr * math.cos(q), rr * math.sin(q) + .6, z)
            o.rotation_euler = (t * 2 * v + a, t * 1.6 * s, a)
        cam((lerp(1.0, -.7, u), lerp(-4.6, -2.7, ease(u)), lerp(-.8, .5, u)), (0, .5, lerp(.2, .1, u)), 30, roll=lerp(-.14, .16, u))
        return {}
    return anim


def s_foot(S, T):
    """His wheel rolls out of the picture by itself."""
    ctx = M1.set_out(43, (1.7, 1.4))
    b = C.robot()
    O = bpy.data.objects
    b.location = (0, -.4, ctx[0](0, -.4))
    W = K.empty("wh", (0, -.4, 0))
    for o in [o for o in b.children if o.name.startswith(("wheel", "axle"))]:
        o.parent = W
        o.location = (0, 0, 0)
    h = ctx[0]
    r0 = T.w(8, 1) - T.w(8) + .3

    def anim(t, lt, u):
        M1.run(ctx, t)
        q = max(0, lt - r0)
        x = .15 * q + .75 * q * q
        W.location = (0 + x * .55, -.4 - x * .8, h(x * .55, -.4 - x * .8) + .18)
        W.rotation_euler = (0, .10 * math.sin(q * 9), .60)
        for o in W.children:
            o.rotation_euler = (0, PI / 2, 0)
        sag = ease(seg(lt, r0 + .1, r0 + .3))
        b.location.z = h(0, -.4) - .18 * sag + .03 * math.sin(PI * seg(lt, r0 + .3, r0 + .5))
        b.rotation_euler = (0, .10 * sag * math.sin(t * 3), .12)
        k = ease(seg(lt, r0 - .1, r0 + .25))
        C.act(t, T.amp(t, "B"), look=(.35 * k, lerp(.1, -1, k)), wide=.7 * k, brow=-.8 * k, yaw=.25 * k, nod=.30 * k, arms=(.5 * k, .5 * k), blink=lt - .3)
        cam((lerp(1.3, .5, ease(u)), lerp(-3.0, -3.5, u), lerp(.55, .30, u)), (lerp(.0, .22, u), -.6, lerp(.85, .62, u)), 29, roll=lerp(.07, -.09, u))
        return {}
    return anim


def s_down(S, T):
    """Ziad presses his forehead to the glass to see."""
    B, W, z, E = M1.in_dome(-.30)

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .6)
        V.walk(W, t, 0, .25)
        hands(z, GLASS)
        K.face(z, brows=1, lids=.9, jaw=T.amp(t, "Z"), pitch=.32, yaw=.15, lean=.20, blink=9)
        cam((lerp(.6, -.25, u), lerp(-2.6, -2.2, u), lerp(.95, 1.35, ease(u))), (0, -.45, 1.78), 30, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_thief(S, T):
    """He holds up the empty hole like a detective's proof. Behind him, a dozen towers seem to look away."""
    M1.mood(8, 40)
    V.ground(9., (80, 80), 240, amp=.8, flat=2.6)
    B = city(9, 10, 6, 26, 14)
    b = C.robot()
    O = bpy.data.objects
    for o in [o for o in b.children if o.name.startswith(("wheel", "axle"))]:
        bpy.data.objects.remove(o)
    b.location = (0, -.5, -.10)
    K.light("AREA", (-2.4, -3.8, 3.0), 150, (1, .90, .78), 1.2, (0, -.5, 1))
    sp = K.light("SPOT", (1.4, -4.8, 2.4), 330, (1, .85, .6), .05, (0, -.5, .9), None, 30, .25)
    sp.visible_camera = False
    K.light("AREA", (3, 1.6, .8), 210, (1, .28, .04), 1.2, (0, -.5, 1))
    K.light("AREA", (-3, 2, 2.6), 180, (.08, .7, .66), 1.6, (0, -.5, 1))
    E = V.embers(90, ((-5, 5), (-2, 8), (0, 5)), 13, size=(.008, .024))
    k0 = T.w(10, 2) - T.w(10) + .2

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-5, 5), (-2, 8), (0, 5)), .6)
        k = ease(seg(lt, k0, k0 + .2))
        C.act(t, T.amp(t, "B") * 1.2, look=(lerp(.8 * math.sin(lt * 5), 0, k), .1), wide=lerp(.2, .9, k), brow=lerp(-.4, -1, k), yaw=lerp(.5 * math.sin(lt * 3), 0, k), arms=(lerp(.4, 2.5, k), lerp(.4, 2.5, k)), blink=lt - .5)
        cam((lerp(-.5, .15, u), lerp(-4.3, -1.95, ease(seg(u, .1, .95))), lerp(.6, .95, u)), (0, -.5, lerp(.9, 1.02, u)), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim
