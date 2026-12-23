"""FILM 7, scene 1: a victim almost five thousand years old. Burghi is sitting on it.

Lines: 0 B Ziad! we have a victim! | 1 Z how old? | 2 B about five thousand years! | 3 Z it was two thousand years old when Rome was built! | 4 B but... where is the body? | 5 Z you are sitting on it   (he looks down, very slowly, then jumps as high as the trees) |
6 B I am sorry, sir! | 7 Z this is not the body of a man. this is a tree | 8 B a tree?! I cried over it! | 9 B and who killed it?! | 10 Z a student. he wanted to know its age | 11 B he killed it... to ask it how old it is?!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_jump",)
SOURCES = [(2, 2, "U.S. National Park Service"), (7, 7, "U.S. National Park Service"), (10, 10, "NPS, Smithsonian")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_victim)), dict(t0=w(1) - .3, f=live(s_age)), dict(t0=w(2) - .3, f=live(s_cake)), dict(t0=w(3) - .3, f=live(s_rome)), dict(t0=w(4) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_sit)),
            dict(t0=T.we(5) + .15, f=live(s_look)), dict(t0=T.we(5) + 1.25, f=live(s_jump)), dict(t0=w(6) - .3, f=live(s_sorry)), dict(t0=w(7) - .3, f=live(s_ghost)), dict(t0=w(8) - .3, f=live(s_cried)), dict(t0=w(9) - .3, f=live(s_who)),
            dict(t0=w(10) - .3, f=live(s_student)), dict(t0=w(11) - .3, f=live(s_ask))]


def rope(r=1.55, n=9, lamps=True):
    """A red rope on nine pegs, small lanterns on it: nobody walks in here without a hat."""
    wd, rd = K.pbr("pg", (.50, .26, .10), .7), K.pbr("rrp", (.85, .05, .03), .6, bump=.4, bscale=60)
    P = []
    for i in range(n):
        a = 2 * PI * (i + .25) / n
        x, y = r * math.cos(a), r * math.sin(a)
        K.prim("cylinder", "p", wd, None, loc=(x, y, .26), rot=(.06 * math.sin(i * 3), .08 * math.cos(i * 5), 0), radius=.026, depth=.56, vertices=14)
        P.append(Vector((x, y, .47)))
    lm = K.pbr("lmp", (1, .55, .15), .4, emit=(1, .50, .12), es=5.)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        K.tube("r", [a.lerp(b, k / 6) + Vector((0, 0, -.36 * (k / 6) * (1 - k / 6))) for k in range(7)], .015, rd)
        if lamps and i % 2 == 0:
            K.prim("ico_sphere", "l", lm, None, loc=a + Vector((0, 0, .09)), subdivisions=3, radius=.042)
            K.light("POINT", tuple(a + Vector((0, 0, .22))), 5, (1, .50, .16), .06)


def torch(par=None):
    """A brass torch; the light looks along -y."""
    E = K.empty("tch", (0, 0, 0), par)
    br, bk = K.pbr("brs7", (.85, .48, .14), .28, 1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    q = K.empty("tq", (0, 0, 0), E)
    q.rotation_euler = (PI / 2, 0, 0)
    V.lathe("t", [(0, -.20), (.032, -.20), (.034, .02), (.068, .09), (.070, .12)], br, q, n=40)
    K.prim("cylinder", "t", K.pbr("tcl", (1, .85, .55), .2, emit=(1, .78, .42), es=7.), q, loc=(0, 0, .115), radius=.062, depth=.008, vertices=40)
    K.prim("torus", "t", bk, q, loc=(0, 0, -.05), major_radius=.036, minor_radius=.008, major_segments=30)
    bm = K.prim("cone", "tb", K.beam_mat("tbm", (1, .78, .45), .10), E, loc=(0, -1.9, 0), rot=(-PI / 2, 0, 0), radius1=.75, radius2=.06, depth=3.5, vertices=48)
    L = K.light("SPOT", (0, -.14, 0), 260, (1, .78, .48), .05, (0, -3, 0), E, angle=36, blend=.7)
    return E, bm, L


def scene(seed=1., k=1.):
    """The place: a high meadow with old pines round it and snow on the far peaks."""
    O.night(1.35 * k)
    O.litter(260, ((-6, 6), (-2.4, 7)), None, 3, .05, .75)
    h = O.ground(seed, 5., col=(.10, .085, .055), col2=(.17, .115, .05))
    O.peaks(3, 32, (.045, .10, .15), (.42, .62, .75))
    for i, (x, y, s, r) in enumerate(((-4.4, 4.6, 1.15, .4), (4.8, 5.4, 1.3, 2.), (-1.2, 8.6, 1.35, 3.2), (8.4, 9.5, 1.5, 1.), (-8.6, 9.2, 1.5, 4.))):
        O.bristle((x, y, h(x, y) - .05), s, i + 1, r, i != 2)
    q = random.Random(7)
    st = K.pbr("rk7", (.16, .19, .20), .9, bump=.9, bscale=5)
    for i in range(16):
        a, r = q.uniform(0, 6.3), q.uniform(2.6, 9)
        x, y = r * math.cos(a), r * math.sin(a)
        if y > -1.4:
            o = K.prim("ico_sphere", "rk", st, None, loc=(x, y, h(x, y)), scale=(1, .8, .6), subdivisions=4, radius=q.uniform(.12, .42))
            for v in o.data.vertices:
                v.co *= 1 + .25 * K.fbm(v.co.x * 4 + i, v.co.y * 4, v.co.z * 4, 3)
    return h


def s_victim(S, T):
    """Out of the dark: a rope, some lanterns, and a robot who has found something terrible."""
    scene(1.)
    O.stump((0, .1, 0))
    rope()
    b = O.burghi()
    E, bm, L = torch()
    K.light("AREA", (-1.6, -2.4, 1.6), 34, (1, .58, .26), .7, (0, 0, .9))

    def anim(t, lt, u):
        k = ease(seg(lt, 0, .35))
        place(b, 0, -.02, .43, .15 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 5), .1), wide=.9, brow=-.8, tilt=.09 * math.sin(lt * 4), arms=(2.3 + .2 * math.sin(lt * 11), 1.5), blink=lt - 1.2)
        p = O.hold(E, .02, 0, 1)
        E.rotation_euler = (-.10 + .10 * math.sin(lt * 3), 0, lerp(-.9, .75, ease(u)) + .1 * math.sin(lt * 7))
        cam((lerp(-3.0, .7, ease(u)), lerp(-3.4, -3.0, u), lerp(.30, 1.25, k * u)), (0, 0, lerp(.95, 1.12, u)), lerp(25, 29, u), roll=lerp(-.13, .06, u))
        return {}
    return anim


def s_age(S, T):
    """The detective arrives: first the hat, then the magnifying glass, then one enormous eye."""
    scene(2.)
    z = O.ziad((0, 0, 0), 0)
    G = O.glass(None, .135)
    K.light("AREA", (-1.8, -2.4, 1.5), 45, (1, .62, .30), .7, (0, 0, 1.5))
    m = K.prim("ico_sphere", "mo", K.pbr("moo", (.75, .92, 1), .6, emit=(.6, .88, 1), es=1.7), None, loc=(3.4, 26, 9.4), subdivisions=5, radius=2.1)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .6))
        hands(z, HANG, ((.16, -.38, 1.44, .0, .9), (-.36, -.26, 1.02, .2, .5)), k)
        K.face(z, brows=.5, lids=.15 * (1 - k), jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt * 1.5), pitch=lerp(.30, .02, k), blink=lt - 1.0)
        S3.wear(z)
        G.location = (lerp(.30, .075, k), lerp(-.42, -.40, k), lerp(1.1, 1.655, k))
        G.rotation_euler = (0, -.25, .1)
        cam((lerp(-.8, .55, ease(u)), lerp(-1.6, -1.9, u), lerp(.75, 1.15, u)), (0, 0, lerp(1.45, 1.63, u)), 30, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_cake(S, T):
    """Five thousand candles need a cake with a road on it."""
    O.night(.5)
    h = O.ground(3., 6., col=(.10, .085, .055), col2=(.17, .115, .05))
    O.peaks(3, 32, (.045, .10, .15), (.42, .62, .75))
    E = K.empty("ck", (0, 1.7, 0))
    ic = [K.pbr("ic%d" % i, c, .45, sss=.3, coat=.3) for i, c in enumerate(((.90, .42, .30), (.95, .80, .62), (.12, .42, .42), (.95, .60, .12)))]
    R = [(1.75, .0, .55), (1.38, .55, .50), (1.02, 1.05, .46), (.66, 1.51, .40)]
    for i, (r, z, hh) in enumerate(R):
        V.lathe("c", [(r, z), (r, z + hh - .05), (r - .06, z + hh), (0, z + hh)], ic[i], E, n=90)
        for j in range(int(r * 15)):
            a = 2 * PI * j / int(r * 15)
            K.prim("uv_sphere", "c", ic[(i + 1) % 4], E, loc=(r * math.cos(a), r * math.sin(a), z + hh - .07 - .05 * (j % 2)), scale=(.075, .075, .10 + .05 * (j % 2)), segments=16, ring_count=10)
    q = random.Random(4)
    v, f, fv, ff, FL = [], [], [], [], []
    for i, (r, z, hh) in enumerate(R):                                                   # the candles, one mesh; the flames, one mesh
        r2 = R[i + 1][0] if i < 3 else 0
        for j in range(int(330 * (r * r - r2 * r2) / 1.5) + 40):
            a, rr = q.uniform(0, 6.3), math.sqrt(q.uniform((r2 + .05) ** 2, (r - .08) ** 2))
            x, y, h1 = rr * math.cos(a), rr * math.sin(a), q.uniform(.10, .18)
            b = len(v)
            for zz in (0, h1):
                v += [(x + .011 * math.cos(2 * PI * k / 6), y + .011 * math.sin(2 * PI * k / 6), z + hh + zz) for k in range(6)]
            f += [(b + k, b + (k + 1) % 6, b + 6 + (k + 1) % 6, b + 6 + k) for k in range(6)]
            FL.append((x, y, z + hh + h1 + .008, q.random()))
    K.mesh("cn", v, f, K.pbr("cnd", (.96, .90, .80), .5, sss=.3), E)
    ico = [(0, 0, 0), (.014, 0, .018), (0, .014, .018), (-.014, 0, .018), (0, -.014, .018), (0, 0, .062)]
    fc = [(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (5, 1, 2), (5, 2, 3), (5, 3, 4), (5, 4, 1)]
    for x, y, z, _ in FL:
        b = len(fv)
        fv += [(x + p[0], y + p[1], z + p[2]) for p in ico]
        ff += [tuple(b + k for k in t) for t in fc]
    FM = K.mesh("fm", fv, ff, K.pbr("flm", (1, .6, .2), .5, emit=(1, .46, .10), es=6.), E)
    LL = [K.light("POINT", (1.5 * math.cos(a), 1.7 + 1.3 * math.sin(a), 1.7 + .5 * (i % 2)), 38, (1, .52, .18), .4) for i, a in enumerate((3.6, 4.7, 5.8, 1.2))]
    b = O.burghi()
    K.light("AREA", (.4, -2.6, 2.0), 30, (1, .60, .28), 1., (.8, -.8, .9))
    base = [c for p in fv for c in p]

    def anim(t, lt, u):
        co = list(base)
        for i, (x, y, z, p) in enumerate(FL):
            dx, dz = .012 * math.sin(t * 6 + x * 4 + p * 6), .75 + .35 * math.sin(t * 9 + p * 40)
            for k in range(1, 6):
                n = 3 * (i * 6 + k)
                co[n] += dx * (3 if k == 5 else 1)
                co[n + 2] = z + ico[k][2] * dz
        FM.data.vertices.foreach_set("co", co)
        FM.data.update()
        for i, l in enumerate(LL):
            l.data.energy = 38 * (1 + .15 * math.sin(t * 8 + i * 2))
        place(b, .95, -.95, .05 * abs(math.sin(lt * 6)), -.35 + .2 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(-.6, .6), wide=.7, brow=.2, tilt=.12 * math.sin(lt * 3), nod=-.12, arms=(1.7 + .5 * math.sin(lt * 6), 2.3), blink=lt - 1.)
        cam((lerp(2.6, -.3, ease(u)), lerp(-2.6, -5.0, ease(u)), lerp(.7, 2.0, u)), (lerp(.5, .15, u), .8, lerp(1.0, 1.12, u)), 26, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_rome(S, T):
    """The tree stands and waits while columns grow out of the grass beside it like mushrooms."""
    K.world((.75, .50, .32), .75)
    O.lights(1.1, (0, 0, 1))
    K.light("SUN", (-6, -4, 6), 2.6, (1, .78, .50), .04, (0, 0, 0))
    h = O.ground(4., 6., col=(.32, .22, .07), col2=(.46, .28, .07))
    O.peaks(5, 32, (.36, .26, .34), (.95, .80, .70))
    O.bristle((-1.25, .5, 0), 1.10, 2, .5)
    mb = K.pbr("mrb", (.88, .78, .66), .5, sss=.15, bump=.2, bscale=6)
    tl = K.pbr("rtl", (.70, .20, .08), .8, bump=.3, bscale=12)
    CO, BX = [], []
    for i in range(10):
        q = K.empty("co", (.55 + .42 * (i % 5), .35 + 1.15 * (i // 5), 0))
        V.lathe("c", [(.135, 0), (.135, .05), (.10, .07), (.088, 1.10), (.12, 1.16), (.14, 1.17), (.14, 1.22), (0, 1.22)], mb, q, n=36)
        CO.append((q, i))
    F = K.prim("cube", "fl", mb, None, loc=(1.39, .92, .03), scale=(1.10, .82, .06), size=2, bevel=.01)
    RF = K.empty("rf", (1.39, .92, 1.26))
    K.prim("cube", "r", mb, RF, loc=(0, 0, .07), scale=(1.08, .80, .07), size=2, bevel=.01)
    K.mesh("r", [(-1.15, -.86, .14), (1.15, -.86, .14), (0, -.86, .62), (-1.15, .86, .14), (1.15, .86, .14), (0, .86, .62)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (2, 1, 4, 5), (1, 0, 3, 4)], tl, RF, smooth=False)
    z = O.ziad((-.20, -1.05, 0), -.15)

    def anim(t, lt, u):
        F.scale.z = .06 * ease(seg(lt, .2, .5)) + 1e-3
        for q, i in CO:
            k = seg(lt, .4 + .09 * i, .75 + .09 * i)
            q.scale = (1, 1, max(1e-3, ease(k) * (1 + .22 * math.sin(PI * k) ** 2)))
        k = seg(lt, 1.45, 1.8)
        RF.location.z = 1.26 + 3.2 * (1 - k * k) + .05 * math.sin(PI * seg(lt, 1.8, 2.0))
        k = ease(seg(lt, .4, .8))
        hands(z, HANG, ((lerp(.36, .56, k), -.34, lerp(1.1, 1.42, k), .1, .8), (-.42, -.32, lerp(1.0, 1.25, k), .1, .7)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=.25 * k, pitch=-.03, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.6, -4.9, u), lerp(.65, 1.5, u)), (lerp(-.4, .20, u), .3, lerp(1.25, 1.30, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Straight down into the ring of lanterns: a stump, a robot on it, and he is looking everywhere but there."""
    scene(1.)
    O.stump((0, .1, 0))
    rope()
    b = O.burghi()
    E, bm, L = torch()
    K.light("AREA", (-1.8, -1.6, 3.0), 40, (1, .58, .26), .8, (0, 0, .4))

    def anim(t, lt, u):
        place(b, 0, .05, .43, 2.2 * math.sin(lt * 1.7))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 4), -.4), wide=.7, brow=-.7, nod=.16, tilt=.10 * math.sin(lt * 3), arms=(1.5, 1.5), blink=lt - .9)
        O.hold(E, .02, 0, 1)
        E.rotation_euler = (.42, 0, 2.2 * math.sin(lt * 1.7) + .3)
        a = lerp(-2.2, -1.2, u)
        r = lerp(1.5, 2.9, ease(u))
        cam((r * math.cos(a), r * math.sin(a), lerp(4.4, 2.6, ease(u))), (0, .1, lerp(.5, .95, u)), 27, roll=lerp(.30, -.05, ease(u)))
        return {}
    return anim


def s_sit(S, T):
    """Ziad says it kindly."""
    scene(1.)
    O.stump((.35, .1, 0))
    rope(1.9)
    b = O.burghi()
    z = O.ziad((-.62, -.25, 0), .42)
    K.light("AREA", (-2.0, -3.0, 2.0), 62, (1, .60, .28), .8, (0, 0, 1.1))

    def anim(t, lt, u):
        k = ease(seg(lt, .2, .55))
        place(b, .35, .05, .43, -.45)
        C.act(t, 0, look=(-.8, .4), wide=.4, brow=-.2, tilt=.06, arms=(.5, .5), blink=lt - .9)
        hands(z, HANG, ((lerp(.32, .44, k), lerp(-.3, -.42, k), lerp(1.0, 1.00, k), .2, .4), (-.34, -.28, 1.0, .2, .4)), ease(seg(lt, .05, .3)))
        K.face(z, brows=.2, lids=.25, jaw=T.amp(t, "Z"), yaw=.35, pitch=.10, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.0, -.25, ease(u)), lerp(-3.3, -3.6, u), lerp(1.75, 1.25, u)), (-.08, 0, lerp(1.18, 1.12, u)), 27, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_look(S, T):
    """Down go the eyes. Slowly. There are rings under him."""
    scene(1., .8)
    O.stump((0, .1, 0))
    b = O.burghi()
    K.light("AREA", (-1.4, -2.0, 1.7), 40, (1, .60, .28), .6, (0, 0, .9))

    def anim(t, lt, u):
        place(b, 0, .02, .43, 0)
        k = ease(seg(u, .2, .7))
        C.act(t, 0, look=(0, lerp(.1, -1, k)), wide=lerp(.1, 1, ease(seg(u, .7, .9))), brow=-lerp(0, 1, k), nod=lerp(0, .26, k), arms=(.35, .35), blink=9)
        cam((lerp(.35, -.15, u), lerp(-2.7, -2.2, ease(u)), lerp(1.75, 2.05, u)), (0, 0, lerp(1.42, 1.16, ease(u))), 30, roll=lerp(-.03, .05, u))
        return {}
    return anim


def s_jump(S, T):
    """Higher than the pines, past the moon, and his hat goes higher still."""
    scene(1.)
    O.stump((0, .1, 0))
    rope()
    b = O.burghi()
    hat = bpy.data.objects["stk"]
    h0 = hat.location.z
    K.prim("ico_sphere", "mo", K.pbr("moo", (.75, .92, 1), .6, emit=(.6, .88, 1), es=1.7), None, loc=(1.6, 24, 11.6), subdivisions=5, radius=2.6)
    K.light("AREA", (-1.8, -2.6, 2.0), 60, (1, .60, .28), .8, (0, 0, 1.6))
    D = K.light("AREA", (.8, -2.6, 3.0), 40, (1, .66, .36), .8, (0, 0, 3.4))

    def anim(t, lt, u):
        k = min(1, lt / 1.0)
        z = 3.1 * 4 * k * (1 - k) if k < 1 else 0
        z = 3.1 * math.sin(PI * min(1, u * 1.02))
        place(b, 0, -.02 - .5 * u, .43 + z, 7 * ease(u))
        C.act(t, 0, look=(0, -.8), wide=1, brow=-1, tilt=.25 * math.sin(lt * 14), nod=.1, arms=(2.6 + .4 * math.sin(lt * 30), 2.6 - .4 * math.sin(lt * 30)), blink=9)
        hat.location.z = h0 + .75 * math.sin(PI * min(1, u * 1.02)) ** 1.4
        cam((lerp(-1.6, .8, u), -4.4, lerp(.5, .9, u)), (0, 0, 1.1 + z * .72), 24, roll=lerp(-.12, .12, u))
        return {}
    return anim


def s_sorry(S, T):
    """A deep bow to a piece of wood, hat over his heart."""
    scene(1.)
    O.stump((-.45, .1, 0))
    rope(1.9)
    b = O.burghi()
    hat = bpy.data.objects["stk"]
    hat.parent = None
    K.light("AREA", (-1.8, -2.8, 1.8), 62, (1, .60, .28), .8, (0, 0, .8))

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .45)) - .55 * ease(seg(lt, .8, 1.1)) + .55 * ease(seg(lt, 1.15, 1.4))
        place(b, .55, -.35, 0, -.85)
        C.act(t, T.amp(t, "B"), look=(-.3, -.4), wide=.2, brow=-1, nod=.42 * k, tilt=.05, arms=(1.35, 1.05), blink=lt - .7)
        b.rotation_euler = (.34 * k, 0, -.85)
        bpy.context.view_layer.update()
        q = min((bpy.data.objects[n].matrix_world.translation.copy() for n in ("b_hand.1", "b_hand.-1")), key=lambda p: p.y)
        hat.location, hat.rotation_euler, hat.scale = q + Vector((-.10, .06, -.06)), (.7, .2, -.9), (.8,) * 3
        cam((lerp(-1.0, .4, ease(u)), lerp(-2.6, -3.1, u), lerp(.65, 1.15, u)), (.08, 0, lerp(.75, .72, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_ghost(S, T):
    """What stood here: drawn again in thin blue light, strand by strand."""
    scene(1.)
    O.stump((0, .3, 0))
    rope(1.9)
    n0 = set(bpy.data.objects)
    O.bristle((0, .3, .36), 1.02, 11, .3, False)
    gm = K.pbr("gho", (.35, .85, 1), .3, emit=(.25, .80, 1), es=1.6)
    G = []
    for o in set(bpy.data.objects) - n0:
        if o.type == "CURVE":
            for i, off in enumerate((-.75, 0, .75)):                                     # each strand becomes three hairs of light
                c = o.copy()
                c.data = o.data.copy()
                c.data.bevel_depth = .007
                c.data.materials.clear()
                c.data.materials.append(gm)
                a = 2.1 * i
                for p in c.data.splines[0].bezier_points:
                    p.co = p.co + Vector((math.cos(a), math.sin(a), 0)) * o.data.bevel_depth * .8 * p.radius
                bpy.context.scene.collection.objects.link(c)
                c.data.bevel_factor_mapping_end = "SPLINE"
                G.append((c, random.Random(len(G)).random()))
            o.hide_render = True
    z, b = O.ziad((-1.15, -.55, 0), .55), O.burghi()
    K.light("POINT", (0, .2, 1.7), 60, (.35, .85, 1), .5)
    K.light("AREA", (-2.2, -3.0, 1.9), 52, (1, .60, .28), .8, (-.4, 0, 1.0))

    def anim(t, lt, u):
        for c, q in G:
            c.data.bevel_factor_end = max(1e-3, ease(seg(lt, .1 + .5 * q, .9 + .9 * q)))
        gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 + .4 * math.sin(t * 5)
        k = ease(seg(lt, .3, .7))
        hands(z, HANG, ((lerp(.36, .52, k), -.36, lerp(1.05, 1.50, k), .0, .8), (-.32, -.28, 1.0, .2, .4)), ease(seg(lt, .05, .3)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.30, pitch=-.10, blink=lt - 1.3)
        S3.wear(z)
        place(b, 1.10, -.45, 0, -.55)
        C.act(t, 0, look=(-.5, lerp(-.5, 1, ease(u))), wide=.8, brow=-.5, nod=lerp(.1, -.32, ease(u)), arms=(.7, .7), blink=lt - 1.5)
        cam((lerp(-2.2, .7, ease(u)), lerp(-3.8, -5.0, u), lerp(.8, 1.5, u)), (0, .1, lerp(1.0, 1.55, ease(u))), 25, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_cried(S, T):
    """Tears, by the bucket, in two proud arcs."""
    scene(1.)
    O.stump((0, .55, 0))
    b = O.burghi()
    tm = K.pbr("ter", (.45, .85, 1), .05, coat=1., emit=(.3, .75, 1), es=.35)
    TR = [(K.prim("ico_sphere", "te", tm, None, scale=(1, 1, 1.35), subdivisions=3, radius=.030), s, i / 13) for s in (-1, 1) for i in range(13)]
    pd = K.prim("cylinder", "pd", K.pbr("pdl", (.10, .36, .42), .03, coat=1.), None, loc=(0, -.35, .035), radius=1, depth=.02, vertices=70)
    K.light("AREA", (-1.6, -2.6, 1.8), 55, (1, .60, .28), .8, (0, 0, .9))

    def anim(t, lt, u):
        place(b, 0, -.25, .02, .12 * math.sin(lt * 2.5))
        C.act(t, T.amp(t, "B"), look=(0, .5), wide=.5, brow=-1, nod=-.12, tilt=.10 * math.sin(lt * 5), arms=(2.0 + .3 * math.sin(lt * 9), 2.0 - .3 * math.sin(lt * 9)), blink=9)
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        for o, s, p in TR:
            q = (lt * 1.25 + p) % 1
            a = M @ Vector((.15 * s, -.22, .06))
            o.location = a + Vector((s * .85 * q, -.35 * q, 1.15 * q - 2.45 * q * q))
            o.hide_render = lt * 1.25 + p < 1 and q > lt * 1.25 + .02 or o.location.z < .03
        pd.scale = (.35 + .8 * u, .28 + .5 * u, 1)
        cam((lerp(1.3, -.6, ease(u)), lerp(-2.3, -2.9, u), lerp(1.0, 1.35, u)), (0, -.1, lerp(.98, .92, u)), 28, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_who(S, T):
    """Back to back, two beams of light, and the forest has eyes."""
    scene(5.)
    z, b = O.ziad((-.30, .12, 0), .5), O.burghi()
    E, bm, L = torch()
    E2, bm2, L2 = torch()
    em = K.pbr("owe", (1, .75, .15), .3, emit=(1, .62, .10), es=2.2)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    fe = K.pbr("owf", (.16, .10, .06), .9, bump=.6, bscale=18)
    q = random.Random(3)
    OW = []
    for i, (x, y, zz) in enumerate(((-2.6, 2.7, 1.9), (-1.2, 4.2, 2.6), (2.0, 3.0, 2.2), (3.0, 4.4, 2.9), (.5, 5.2, 3.2))):
        o = K.empty("ow", (x, y, zz))
        K.prim("uv_sphere", "o", fe, o, scale=(.17, .14, .23))
        for s in (-1, 1):
            K.prim("cone", "o", fe, o, loc=(.10 * s, 0, .22), rot=(0, .3 * s, 0), radius1=.05, radius2=0, depth=.13, vertices=14)
            K.prim("uv_sphere", "e", em, o, loc=(.075 * s, -.115, .08), scale=(.062, .03, .062))
            K.prim("uv_sphere", "p", bk, o, loc=(.075 * s, -.142, .08), scale=(.026, .012, .026))
        K.prim("cone", "o", K.pbr("gol", (1, .66, .22), .22, 1.), o, loc=(0, -.15, .02), rot=(PI / 2 + .5, 0, 0), radius1=.025, radius2=0, depth=.07, vertices=12)
        K.tube("b", [(x - .6, y + .02, zz - .30), (x, y + .02, zz - .24), (x + .8, y + .06, zz - .10)], .05, K.pbr("brw", (.50, .26, .12), .8, bump=.9, bscale=5), None, [.8, 1, .5])
        OW.append((o, i))
    K.light("AREA", (-1.4, -3.0, 1.9), 48, (1, .62, .32), .8, (0, 0, 1.1))

    def anim(t, lt, u):
        for o, i in OW:
            k = ease(seg(lt, .15 + .14 * i, .35 + .14 * i))
            o.rotation_euler = (0, .15 * math.sin(lt * 2 + i), lerp(PI, 0, k) + .1 * math.sin(lt * 1.3 + i))
        hands(z, HANG, ((.20, -.42, 1.28, .0, 1.1), (-.32, -.3, 1.05, .2, .5)), 1.)
        K.face(z, brows=.3, lids=.05, jaw=0, yaw=.35 * math.sin(lt * 1.8), pitch=0, blink=lt - .8)
        S3.wear(z)
        E2.location = Vector((-.30, .12, 0)) + Vector((.42, -.32, 1.30))
        E2.rotation_euler = (-.05, 0, .55 + .35 * math.sin(lt * 1.8))
        place(b, .55, .05, .03 * abs(math.sin(lt * 9)), -.35)
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 4), .2), wide=1, brow=-.9, tilt=.05 * math.sin(lt * 23), arms=(1.6, 1.6), blink=9)
        O.hold(E, .02, 0, 1)
        E.rotation_euler = (-.12, 0, -.6 + .6 * math.sin(lt * 2.4))
        cam((lerp(-1.7, 1.3, ease(u)), lerp(-3.2, -3.5, u), lerp(.8, 1.5, u)), (.10, .2, lerp(1.25, 1.35, u)), 26, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_student(S, T):
    """On the ridge, against the moon: a young man and a drill that is longer than he is."""
    O.night(.5)
    K.prim("ico_sphere", "mo", K.pbr("moo2", (1, .86, .62), .6, emit=(1, .74, .42), es=1.5), None, loc=(.6, 24, 6.8), subdivisions=5, radius=5.6)
    ink = K.pbr("ink7", (.010, .022, .030), .7)
    h = K.terrain("rg", ink, (26, 8), 120, lambda x, y: 1.05 * math.exp(-((x - .3) / 3.4) ** 2) - .32 * abs(y) + .14 * K.fbm(x * .8, y * .8, 2, 4))
    E = K.empty("sd", (.55, 0, 1.02))
    K.tube("s", [(-.10, 0, 0), (-.09, 0, .42), (0, 0, .82)], .075, ink, E, [.8, .9, 1])
    K.tube("s", [(.16, 0, 0), (.08, 0, .42), (0, 0, .82)], .075, ink, E, [.8, .9, 1])
    K.prim("uv_sphere", "s", ink, E, loc=(0, 0, 1.06), scale=(.19, .14, .34))
    hd = K.empty("sh", (.02, 0, 1.52), E)
    K.prim("uv_sphere", "s", ink, hd, scale=(.15, .15, .18))
    K.prim("cylinder", "s", ink, hd, loc=(0, 0, .10), rot=(0, .12, 0), radius=.27, depth=.02, vertices=40)
    K.prim("uv_sphere", "s", ink, hd, loc=(.02, 0, .15), scale=(.15, .15, .11))
    K.prim("uv_sphere", "s", ink, E, loc=(.20, 0, 1.10), scale=(.16, .15, .27))                                 # the rucksack
    DR = K.empty("dr", (-.42, 0, 1.12), E)
    K.prim("cylinder", "d", ink, DR, loc=(-.75, 0, 0), rot=(0, PI / 2, 0), radius=.028, depth=1.5, vertices=16)
    HX = K.tube("d", [(-.55 - .95 * i / 60, .06 * math.cos(i * .9), .06 * math.sin(i * .9)) for i in range(61)], .016, ink, DR)
    HN = K.prim("cylinder", "d", ink, DR, loc=(0, 0, 0), radius=.024, depth=.85, vertices=14)
    aL = K.tube("s", [(0, 0, 1.28), (-.2, 0, 1.1), (-.42, 0, 1.3)], .045, ink, E)
    aR = K.tube("s", [(0, 0, 1.28), (-.2, 0, 1.0), (-.42, 0, .9)], .045, ink, E)
    O.bristle((-2.15, .1, .72), 1.0, 11, .3)
    for m in bpy.data.materials:                                                         # everything on the ridge is ink
        if m.name.startswith(("brw", "brd", "brn")):
            b = m.node_tree.nodes["Principled BSDF"]
            for l in list(b.inputs["Base Color"].links):
                m.node_tree.links.remove(l)
            b.inputs["Base Color"].default_value = (.010, .022, .030, 1)
    LV = O.Leaves(26, ((-4, 4), (-1.2, 2.5), (.2, 5)), 3, .05)

    def anim(t, lt, u):
        LV.move(t, .5)
        x = lerp(2.0, .75, ease(seg(u, 0, .6)))
        E.location.x = x
        E.location.z = 1.02 * math.exp(-((x - .3) / 3.4) ** 2) + .02 + .03 * abs(math.sin(lt * 7)) * (u < .6)
        a = lt * 5
        HN.rotation_euler = (0, 0, 0)
        DR.rotation_euler = (a, .04 * math.sin(lt * 7), 0)
        for tb, s in ((aL, 1), (aR, -1)):
            P = tb.data.splines[0].bezier_points
            P[2].co = (-.42, -.38 * s * math.sin(a), 1.12 + .38 * s * math.cos(a))
            P[1].co = (-.22, -.12 * s * math.sin(a), 1.05 + .12 * s * math.cos(a))
        hd.rotation_euler = (0, -.10 + .06 * math.sin(lt * 3), 0)
        cam((lerp(1.8, -.6, u), lerp(-6.6, -5.4, ease(u)), lerp(1.1, 1.8, u)), (lerp(.2, -.35, u), 0, 2.05), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_ask(S, T):
    """He puts it to the stump itself. The stump has a leaf, and drops it."""
    scene(1.)
    O.stump((0, -.05, 0), .66)
    b = O.burghi()
    LV = O.Leaves(1, ((-.05, .05), (-.4, -.35), (.45, 2.4)), 5, .07, .9)
    z = O.ziad((-1.05, .55, 0), .45)
    K.light("AREA", (-1.8, -2.8, 1.6), 60, (1, .60, .28), .8, (.3, 0, .9))

    def anim(t, lt, u):
        LV.move(max(0, t), 0)
        k = ease(seg(u, .35, .55))
        place(b, .72, -.15, 0, lerp(-.95, -.25, k))
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, 0, k), lerp(-.5, .1, k)), wide=lerp(.5, 1, k), brow=-.9, tilt=.12 * math.sin(lt * 3), nod=lerp(.18, -.04, k), arms=(lerp(1.0, 2.0, k), lerp(1.3, 2.0, k)), blink=lt - 1.2)
        hands(z, HANG, ((.30, -.30, 1.0, .2, .4), (-.30, -.30, 1.0, .2, .4)), .6)
        K.face(z, brows=.1, lids=.3, jaw=0, yaw=.30, pitch=.14, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.6, .55, ease(u)), lerp(-2.7, -2.5, u), lerp(.65, 1.25, u)), (lerp(.0, .28, u), 0, lerp(.82, .95, u)), lerp(26, 29, u), roll=lerp(-.10, .06, u))
        return {}
    return anim
