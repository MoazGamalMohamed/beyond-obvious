"""FILM 10, scene 4: the bottom of the sea. It is not snow. A million cubic kilometres of salt, three kilometres deep, the last green pools, and an egg.

Lines: 0 B Ziad! I have found snow! | 1 Z taste it first | 2 B salt! salt! my tongue! | 3 Z all this is salt: a million cubic kilometres | 4 B I need an egg, a very, very big one | 5 Z in some places it is three kilometres thick
6 B and what are these green pools? | 7 Z what is left of the sea, very salty water, like the Dead Sea | 8 B wonderful, I name it: Burghi's salty resort | 9 Z nobody swims here | 10 B and nobody drowns, that is an advantage!
11 Z and the summer here was hotter than today by about fifteen degrees | 12 B then the egg is ready!
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "CNRS 2024"), (5, 5, "CNRS 2024"), (11, 11, "Murphy et al. 2009")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_snow)), dict(t0=w(1) - .3, f=live(s_taste)), dict(t0=w(2) - .3, f=live(s_tongue)), dict(t0=w(3) - .3, f=live(s_cube)), dict(t0=w(4) - .3, f=live(s_egg)), dict(t0=w(5) - .3, f=live(s_thick)),
            dict(t0=w(6) - .3, f=live(s_pools)), dict(t0=w(7) - .3, f=live(s_left)), dict(t0=w(8) - .3, f=live(s_resort)), dict(t0=w(9) - .3, f=live(s_toe)), dict(t0=w(10) - .3, f=live(s_sofa)), dict(t0=w(11) - .3, f=live(s_summer)), dict(t0=w(12) - .3, f=live(s_fried))]


def desert(look="copper", seed=2, sunx=-10., scale=1.5, tgt=(0, 0, .8), h=7.):
    H_.air(look, tgt=tgt, sunx=sunx, y=60, z=-6)
    H_.salt(scale=scale)
    H_.walls(48, h, seed, 130)


def grains(n=90, seed=1, col=(1, .97, .88), s=.5):
    """Loose salt in the air: D.set by the caller."""
    q = random.Random(seed)
    return W.Dots(n, col, s, "grn"), np.array([(q.random(), q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(.5, 1.2)) for _ in range(n)])


def egg(s=1., col=(.96, .86, .66)):
    E = K.empty("egg", (0, 0, 0))
    o = K.prim("uv_sphere", "eg", K.pbr("egm", col, .45, coat=.2, bump=.08, bscale=60, sss=.15), E, segments=80, ring_count=50, radius=1.)
    for v in o.data.vertices:
        z = v.co.z
        v.co.x *= .76 * (1 - .13 * z)
        v.co.y *= .76 * (1 - .13 * z)
    E.scale = (s,) * 3
    return E


def s_snow(S, T):
    """Snow! He throws himself on his back and makes an angel; armfuls of white fly up; two crabs already build a man of it."""
    desert(seed=3, tgt=(0, 0, .5))
    b = H_.burghi()
    D, A = grains(160, 2)
    MN = K.empty("mn", (1.55, 1.2, 0))
    sm = K.pbr("smn", (.95, .92, .84), .9, bump=1., bscale=30, sss=.2)
    for z_, r in ((.26, .30), (.66, .21), (.95, .15)):
        K.prim("ico_sphere", "mn", sm, MN, loc=(0, 0, z_), subdivisions=5, radius=r)
    H_.Z5.eyes(MN, .030, .055, -.13, .98)
    CR = H_.crabs(2, (1.05, .75, 0), 1.4, towels=False)

    def anim(t, lt, u):
        k = seg(lt, .15, .62)
        v = max(0, lt - .62)
        w = math.sin(lt * 9) * (v > .15)
        place(b, lerp(-1.6, 0, k), 0, lerp(0, .30, k) + 1.1 * math.sin(PI * k), 0)
        b.rotation_euler = (-1.30 * ease(k), 0, .10)
        C.act(t, T.amp(t, "B"), look=(.2 * w, .3), wide=.6, brow=1., tilt=.1 * w, nod=.25, arms=(1.6 + .9 * w, 1.6 + .9 * w), blink=lt - 1.9)
        p = []
        for a, x, y, r in A:
            f = (v * 1.1 + a) % 1
            p.append((x * (.4 + 1.1 * f) * r, y * .5 - .2, .05 + (2.4 * f - 2.4 * f * f) * r * .9))
        D.set(p, [.017 * r * (v > 0) + .0001 for *_, r in A])
        for i, (E, mv, h) in enumerate(CR):
            mv(lt + i * .4, .9)
            E.rotation_euler.z = 2.4
        cam((lerp(-1.9, .5, ease(u)), lerp(-3.3, -3.6, u), lerp(.75, 1.9, u)), (lerp(-.1, .15, u), .2, lerp(.75, .55, u)), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_taste(S, T):
    """Taste it first. Ziad crouches, lets a handful run through his fingers; the grains are small cubes, and they glitter."""
    desert(seed=4, sunx=12, tgt=(0, 0, 1))
    z = H_.ziad((-.35, .15, 0), .25)
    b = H_.burghi()
    sm = K.pbr("slc", (.95, .93, .86), .15, coat=1., sss=.3)
    q = random.Random(5)
    CB = [(K.prim("cube", "cb", sm, None, size=2, scale=(q.uniform(.008, .020),) * 3), q.random(), q.uniform(-1, 1), q.uniform(-1, 1)) for _ in range(70)]
    HP = K.prim("cone", "hp", K.pbr("smn", (.95, .92, .84), .9, bump=1., bscale=30, sss=.2), None, loc=(.10, -.42, .04), radius1=.20, radius2=.02, depth=.10, vertices=40)

    def anim(t, lt, u):
        hands(z, ((.36, -.46, 1.24, .5, .2), (-.34, -.20, 1.02, .1, .7)), None, 1)
        K.face(z, brows=.4, lids=.3, jaw=T.amp(t, "Z"), yaw=.35, pitch=.12, blink=lt - .9)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.36, -.52, 1.18))
        for o, a, x, y in CB:
            f = (lt * 1.25 + a) % 1
            o.location = (h.x + x * (.015 + .05 * f), h.y + y * (.015 + .05 * f), h.z - 1.1 * f * f - .03)
            o.rotation_euler = (lt * 7 + a * 6, lt * 5, a * 9)
        HP.location = (h.x, h.y, .04)
        HP.scale = (1, 1, .5 + .5 * u)
        place(b, .78, .10, 0, -.55)
        C.act(t, 0, look=(-.7, -.1), wide=.4, brow=.5, yaw=-.1, arms=(1.2, 1.2), blink=lt - 1.3)
        cam((lerp(1.0, .0, ease(u)), lerp(-2.7, -2.0, ease(u)), lerp(.85, 1.25, u)), (lerp(.2, .1, u), 0, lerp(1.10, 1.15, u)), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_tongue(S, T):
    """Salt! Salt! A long rubber tongue shoots out on a spring, white all over; his eyes run in circles, the cap turns, steam leaves his ears."""
    desert(seed=5, tgt=(0, 0, 1.1))
    b = H_.burghi()
    HD = bpy.data.objects["b_head"]
    CP = bpy.data.objects["cap"]
    TG = K.empty("tg", (0, -.30, .12), HD)
    n, m = 30, 12
    TM = K.mesh("tg", [(0, 0, 0)] * (n * m), [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)] + [tuple(range((n - 1) * m, n * m))], K.pbr("tgm", (.80, .13, .05), .35, coat=.6, sss=.2), TG)
    SC = [K.prim("cube", "ts", K.pbr("slc", (.95, .93, .86), .15, coat=1., sss=.3), TG, size=2, scale=(.013,) * 3) for _ in range(34)]
    ST = [(K.prim("uv_sphere", "st", K.pbr("stm", (1, .98, .92), 1., alpha=.22), None, segments=20, ring_count=12), i / 16, (-1) ** i) for i in range(16)]
    q = random.Random(2)
    SQ = [(q.uniform(.15, .98), q.uniform(-1, 1), q.uniform(0, 6)) for _ in SC]

    def anim(t, lt, u):
        L = .75 * ease(seg(lt, .12, .32)) * (1 + .22 * math.sin(lt * 22) * math.exp(-1.2 * lt))
        def mid(s):
            return Vector((.09 * math.sin(lt * 11 + s * 5) * s, -L * s, -.34 * s * s * L + .05 * math.sin(lt * 17 + s * 7) * s))
        co = []
        for j in range(n):
            s = j / (n - 1)
            c = mid(s)
            w = (.060 + .035 * math.sin(PI * min(1, s * 1.02))) * (1 if s < .9 else math.sqrt(max(.02, 1 - ((s - .9) / .1) ** 2)))
            for i in range(m):
                a = 2 * PI * i / m
                co += (c.x + w * math.cos(a), c.y, c.z + .028 * math.sin(a) - .012 * math.exp(-(math.cos(a) / .25) ** 2) * (math.sin(a) > 0))
        TM.data.vertices.foreach_set("co", co)
        TM.data.update()
        for o, (s, x, a) in zip(SC, SQ):
            c = mid(s)
            o.location, o.rotation_euler = (c.x + .06 * x, c.y, c.z + .034), (a, a * 2, a * 3)
        place(b, .05 * math.sin(lt * 16), 0, .07 * abs(math.sin(lt * 11)), .15 * math.sin(lt * 6))
        r = lt * 11
        C.act(t, T.amp(t, "B"), look=(.8 * math.cos(r), .8 * math.sin(r)), wide=1.1, brow=-1., nod=-.05, arms=(2.4 + .5 * math.sin(lt * 19), 2.4 - .5 * math.sin(lt * 19)), blink=9, shake=1.)
        CP.rotation_euler.z = lt * 9
        CP.location.z = .435 + .05 * abs(math.sin(lt * 14))
        bpy.context.view_layer.update()
        for o, a, s in ST:
            f = (lt * 1.6 + a) % 1
            p = HD.matrix_world @ Vector((s * .36, 0, .24))
            o.location = (p.x + s * .55 * f ** .7, p.y, p.z + .25 * f * f)
            o.scale = (.02 + .10 * f,) * 3
        cam((lerp(1.2, -.5, ease(u)), lerp(-2.6, -2.2, u), lerp(.85, 1.25, u)), (0, -.1, lerp(1.10, 1.16, u)), 24, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_cube(S, T):
    """A million cubic kilometres: one block, a hundred kilometres long, wide and high. It comes down on the plain; the highest mountain of the world stands at its foot like a crumb."""
    H_.air("dusk", tgt=(0, -6, 2), sunx=-20, y=80, z=-6)
    H_.salt((200, 110), scale=.35)
    M = K.empty("cu", (0, 0, 0))
    o = K.prim("cube", "cu", K.pbr("cbm", (.96, .90, .76), .28, coat=.6, bump=.5, bscale=2.2, sss=.35, col2=(.86, .74, .54), cscale=.35), M, loc=(0, 0, 5.), scale=(5, 5, 5), size=2, bevel=.10)
    MT = K.terrain("mt", TB.painted("mtm", .95, .7, 6.), (1.7, 1.7), 90, lambda x, y: .88 * max(0, 1 - math.hypot(x, y) / .78) ** 1.15 * (1 + .5 * K.fbm(x * 3, y * 3, 2, 5)) - .03)
    TB.paint(MT, lambda c, n: TB.mix((.10, .16, .14), (.95, .93, .88), seg(c.z, .34, .55)))
    MT.location = (-3.0, -6.6, 0)
    FL = K.empty("fl", (-3.0, -6.6, .86))
    K.tube("fl", [(0, 0, 0), (0, 0, .15), (0, 0, .30)], .008, H_.GOLD(), FL)
    K.mesh("fl", [(0, 0, .30), (.16, 0, .25), (0, 0, .19)], [(0, 1, 2)], K.pbr("prt", H_.RED, .55), FL, smooth=False)
    import race as R
    DU = [R.Dust(30, (1, .92, .76), i, 1.5) for i in range(2)]
    K.light("SUN", (0, 0, 9), 1.6, (1, .70, .40), .05, None).rotation_euler = (.9, -.7, 0)
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        f = seg(lt, d * .30, d * .62)
        z_ = 26 * (1 - f * f)
        v = max(0, lt - d * .62)
        M.location = (1.6, 1.5, z_)
        M.scale = (1 + .03 * math.exp(-6 * v) * math.sin(18 * v) * (v > 0),) * 2 + (1 - .06 * math.exp(-6 * v) * math.sin(18 * v) * (v > 0),)
        for i, D in enumerate(DU):
            D.move(v, ((-3.6, 6.8)[i], -3.4), ((-1, 1)[i], 0), 1. * (v > 0) * math.exp(-.5 * v), .5)
        FL.rotation_euler.z = .5 * math.sin(lt * 6)
        sh = .10 * math.exp(-5 * v) * math.sin(50 * v) * (v > 0)
        k = ease(u)
        cam((lerp(-4.4, -2.2, k), lerp(-9.8, -15.0, k), lerp(.75, 1.6, k) + sh), (lerp(-2.9, .4, k), lerp(-5, 0, k), lerp(.7, 4.2, k) + sh), 23, roll=lerp(-.05, .04, u) + sh * .3)
        return {}
    return anim


def s_egg(S, T):
    """I need an egg. A big one, very big: over the horizon rolls an egg as high as a house; he holds a tiny egg cup out to it."""
    desert(seed=6, sunx=14, tgt=(0, 0, 1))
    b = H_.burghi()
    E = egg(2.1)
    EC = K.empty("ec", (0, 0, 0))
    V.lathe("ec", [(0, 0), (.055, 0), (.050, .012), (.016, .03), (.018, .07), (.055, .10), (.062, .15), (.055, .15), (.03, .10), (0, .09)], K.pbr("ecm", H_.TURQ, .2, coat=1.), EC, n=40)
    d = T.we(4) - T.w(4) + .3
    import race as R
    DU = R.Dust(24, (1, .92, .76), 4, .28)

    def anim(t, lt, u):
        k = 1 - (1 - seg(lt, .1, d * .85)) ** 2
        x = lerp(9.5, 1.75, k)
        a = -(x - 1.75) / 1.6
        rk = .10 * math.sin(max(0, lt - d * .85) * 5) * math.exp(-1.5 * max(0, lt - d * .85))
        E.location = (x, 2.3, 1.62 + .10 * math.sin(2 * a))
        E.rotation_euler = (0, PI / 2 + a + rk, 0)
        DU.move(t, (x + .8, 1.4), (1, 0), 1 - .9 * seg(lt, d * .8, d), 1.)
        place(b, -.85, -.10, .02 * abs(math.sin(lt * 7)), .35)
        C.act(t, T.amp(t, "B"), look=(.8, lerp(-.2, .7, k)), wide=lerp(.3, 1., k), brow=.9, yaw=.20, nod=-.10 * k, arms=(.8, lerp(1.0, 1.75, k)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        EC.location = (h.x + .03, h.y - .03, h.z + .03)
        cam((lerp(-2.2, -.6, ease(u)), lerp(-3.1, -4.4, u), lerp(.75, 1.1, u)), (lerp(-.5, .35, u), .3, lerp(1.05, 1.45, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_thick(S, T):
    """In some places three kilometres thick. A cut through the ground: two dots with hats stand on top; under them white, white, white, three clean kilometres, then the old brown floor."""
    K.world((.12, .10, .07), 1)
    H_.gradient((0, 9, 0), (60, 14), H_.SKY["copper"]["sky"], .95)
    n = 200
    xs = np.linspace(-26, 26, n)
    def band(zt, zb, m, y=0.):
        v = [(x, y, zt(x)) for x in xs] + [(x, y, zb(x)) for x in xs]
        K.mesh("bn", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, None, smooth=False)
    top = lambda x: .04 * K.fbm(x * 1.2, 0, 0, 3)
    K.mesh("tp", [(x, y, top(x)) for y in (0, 9) for x in xs], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], H_.saltmat(1.5), None, smooth=False)
    LV = [lambda x, k=k: -k * .90 + .16 * K.fbm(x * .16, k * .7, 1, 4) * k ** .4 + .03 * math.sin(x * 2 + k) for k in range(1, 11)]
    LV = [top] + LV
    wh = ((.96, .92, .82), (.88, .82, .68), (.98, .95, .88), (.84, .76, .60))
    for k in range(10):
        band(LV[k], LV[k + 1], K.pbr("sb%d" % (k % 4), wh[k % 4], .45, coat=.3, bump=.5, bscale=5, sss=.2, col2=tuple(.94 * c for c in wh[k % 4]), cscale=.8))
    band(LV[10], lambda x: -16, K.pbr("obm", (.34, .15, .06), .95, bump=1., bscale=3., col2=(.20, .08, .03), cscale=1.))
    q = random.Random(3)
    gy = H_.gypsum((1, .80, .46), .05, .8)
    for i in range(30):
        H_.crystal((q.uniform(-7, 7), -.02, q.uniform(-8.6, -.8)), q.uniform(.10, .30), q.uniform(.02, .05), (q.uniform(1.2, 1.9), q.uniform(-1.5, 1.5)), 0, gy)
    b = H_.burghi()
    z = H_.ziad((.34, .55, 0), -.15)
    z.scale = tuple(.42 * s for s in z.scale)
    b.scale = (.42,) * 3
    KM = []
    for i in range(3):                                                                    # three rods, one kilometre each
        E = K.empty("km", (1.55, -.12, -3.0 * i))
        K.tube("km", [(0, 0, -.06), (0, 0, -1.5), (0, 0, -2.94)], .035, K.pbr("kmr%d" % (i % 2), ((.80, .10, .02), (.02, .28, .27))[i % 2], .4, coat=.5), E)
        for z_ in (-.05, -2.95):
            K.prim("uv_sphere", "km", H_.GOLD(), E, loc=(0, 0, z_), radius=.085, segments=24, ring_count=14)
        P = K.empty("kn", (.42, 0, -1.65), E)
        V.digits("١٢٣"[i], K.pbr("knm", (.62, .05, .015), .4, coat=.4), 1.15, .03, .01, P, (0, 0, 0))
        KM.append(E)
    K.light("AREA", (-3, -6, 3), 420, (1, .84, .60), 3, (0, 0, -1)).visible_glossy = False
    L2 = K.light("AREA", (3, -6, 0), 520, (1, .92, .76), 4, (0, 0, -3))
    L2.visible_glossy = False
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .35, d * .95))
        cz = lerp(.75, -7.2, k)
        L2.location.z = cz
        hands(z, HANG, ((.40, -.34, 1.02, .1, .4), (-.36, -.24, 1.02, .1, .7)), 1)
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=-.2, pitch=.2, blink=lt - 1.)
        z.location.x = .34
        S3.wear(z)
        H = S3.HATS[z.name][0]
        place(b, -.34, .50, 0, .2)
        C.act(t, 0, look=(.3, -.9), wide=.8, brow=-.6, nod=.2, arms=(.8, .8), blink=lt - .7)
        for i, E in enumerate(KM):
            v = lt - (.45 + i * d * .24)
            E.scale = (1, 1, max(.001, min(1, v / .28)) if v > 0 else .001)
        cam((lerp(-1.2, .5, u), lerp(-3.0, -7.2, k), cz), (lerp(.0, .3, u), 0, cz - lerp(.15, -.8, k)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def pools(seed=1, near=True):
    q = random.Random(seed)
    P = [(0, 0, 1.7)] if near else []
    k = 0
    while len(P) < 16 and k < 4000:
        k += 1
        x, y, r = q.uniform(-16, 16), q.uniform(3 if near else -2, 34), q.uniform(.9, 2.6)
        if all(math.hypot(x - a, (y - b) * 1.6) > r + c + .5 for a, b, c in P):
            P.append((x, y, r))
    cs = ((.01, .32, .20), (.02, .42, .30), (.20, .42, .04), (.01, .24, .26))
    for i, (x, y, r) in enumerate(P):
        H_.pool((x, y, .012), r, cs[i % 4], seed * 20 + i)
    return P


def s_pools(S, T):
    """And what are these green pools? From high up: emerald and lime mirrors in white rims, scattered over the plain; one small robot rolls between them like a red pin."""
    H_.air("copper", tgt=(0, 4, 1), sunx=-14, y=70, z=-8)
    H_.salt((160, 90), scale=1.1)
    H_.walls(56, 8., 7, 150)
    pools(3, near=False)
    b = H_.burghi()
    b.scale = (1.35,) * 3

    def anim(t, lt, u):
        x = lerp(-1.7, .9, u)
        place(b, x, 1.6 + .5 * math.sin(lt * 1.6), 0, .9)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 3), -.4), wide=.6, brow=.4, yaw=.4 * math.sin(lt * 1.8), nod=.1, arms=(1.1, 1.9), blink=lt - 1.)
        k = ease(u)
        cam((lerp(-3.4, 1.2, k), lerp(-6.2, -4.6, k), lerp(6.8, 3.2, k)), (lerp(.0, .4, k), lerp(4.5, 3.8, k), lerp(-.4, .7, k)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_left(S, T):
    """What is left of the sea. Ziad kneels at the rim and pulls a branch out of the brine: in one breath crystals have grown on every twig."""
    desert("copper", 8, 12, tgt=(0, 0, .9))
    H_.pool((.45, -.35, .012), 1.75, (.02, .40, .28), 5)
    z = H_.ziad((-.85, .75, 0), .85)
    BR = K.empty("br", (0, 0, 0))
    wd, sl = K.pbr("brw", (.16, .07, .03), .8, bump=.6, bscale=12), K.pbr("slc", (.95, .93, .86), .15, coat=1., sss=.3)
    q = random.Random(6)
    TW = [[(0, 0, .55), (.02, 0, 0), (.0, 0, -.55)]] + [[(0, 0, .35 - .16 * i), (s * .12, .03, .25 - .16 * i), (s * .24, q.uniform(-.08, .08), .12 - .16 * i)] for i, s in enumerate((1, -1, 1, -1, 1, -1))]
    CR = []
    for p in TW:
        K.tube("br", p, .014, wd, BR, [1.2, 1, .5])
        a, m, c = (Vector(x) for x in p)
        for i in range(16):
            f = i / 15
            v = a * (1 - f) ** 2 + 2 * m * f * (1 - f) + c * f * f
            if v.z > .42:
                continue
            o = K.prim("cube", "cr", sl, BR, loc=v + Vector((q.uniform(-.02, .02), q.uniform(-.02, .02), 0)), rot=(q.random() * 3, q.random() * 3, 0), size=2, bevel=.08)
            CR.append((o, q.uniform(.012, .034), q.random()))
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .5, 1.2))
        hands(z, HANG, ((.34, -.50, lerp(.86, 1.40, k), .1, .2), (-.30, -.26, 1.04, .1, .7)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.6 * k, lids=.2, jaw=T.amp(t, "Z"), yaw=.12, pitch=lerp(.30, .02, k), blink=lt - 1.7)
        z.rotation_euler.x = .22 * (1 - k)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.34, -.58, lerp(.86, 1.40, k)))
        BR.location, BR.rotation_euler = (h.x, h.y, h.z - .42), (0, .10 * math.sin(lt * 3), .8 * lt)
        for o, s, a in CR:
            o.scale = (s * ease(seg(lt, .9 + a * d * .45, 1.3 + a * d * .45)) + .0004,) * 3
        cam((lerp(1.6, .2, ease(u)), lerp(-2.9, -2.4, u), lerp(.65, 1.15, u)), (lerp(-.1, -.12, u), .1, lerp(.95, 1.10, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def chair(loc=(0, 0, 0), rot=0., a=(.80, .16, .02), s=1.):
    """A deck chair with a striped cloth."""
    E = K.empty("chr", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    wd = K.pbr("chw", (.45, .22, .08), .6, bump=.4, bscale=9)
    for x in (-.34, .34):
        K.tube("ch", [(x, .55, 1.0), (x, 0, .42), (x, -.55, .02)], .024, wd, E)
        K.tube("ch", [(x, -.52, .46), (x, 0, .24), (x, .50, .02)], .024, wd, E)
    for y, z_ in ((.55, 1.0), (-.50, .45)):
        K.tube("ch", [(-.34, y, z_), (0, y, z_), (.34, y, z_)], .022, wd, E)
    P = [(lerp(.55, -.50, i / 14), lerp(1.0, .45, i / 14) - .30 * math.sin(PI * i / 14) ** .8) for i in range(15)]
    for k in range(8):
        x0, x1 = -.31 + .0775 * k, -.31 + .0775 * (k + 1)
        K.mesh("ch", [(x, y, z_) for y, z_ in P for x in (x0, x1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(14)], K.pbr("chc%d%.2f" % (k % 2, a[0]), (a, H_.CREAM)[k % 2], .85, bump=.3, bscale=60), E)
    return E


def s_resort(S, T):
    """I name it: Burghi's salty resort! In one breath parasols shoot up round the pool, deck chairs unfold, a red rope snaps across; he bows."""
    desert("day", 9, -12, tgt=(0, 0, 1.))
    H_.pool((0, 1.5, .012), 2.6, (.02, .42, .28), 9)
    PR = [(H_.parasol((x, y, 0), 2.0, .85, c), t_) for x, y, c, t_ in ((-2.1, .9, (.90, .52, .05), .4), (2.2, 1.1, H_.TURQ, .62), (-1.5, 3.1, (.80, .16, .02), .84), (1.4, 3.3, (.90, .52, .05), 1.02))]
    CH = [(chair((x, y, 0), r, c, .95), t_) for x, y, r, c, t_ in ((-1.55, .45, .5, (.80, .16, .02), .55), (1.65, .55, -.5, H_.TURQ, .75))]
    PO = []
    for x in (-.95, .95):
        K.tube("po", [(x, -.75, 0), (x, -.75, .4), (x, -.75, .80)], .028, H_.GOLD())
        K.prim("uv_sphere", "po", H_.GOLD(), None, loc=(x, -.75, .84), radius=.05, segments=20, ring_count=12)
        K.prim("cylinder", "po", H_.GOLD(), None, loc=(x, -.75, .015), radius=.13, depth=.03, vertices=40)
    RP = K.tube("rop", [(-.95, -.75, .74), (0, -.75, .50), (.95, -.75, .74)], .030, K.pbr("prt", H_.RED, .55))
    b = H_.burghi()
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        for E, a in PR:
            v = max(0, lt - a)
            E.scale = (max(.02, 1 - math.exp(-9 * v) * math.cos(14 * v)) if v else .001,) * 2 + (max(.001, min(1, v * 6)),)
        for E, a in CH:
            v = max(0, lt - a)
            E.scale = (.95,) * 2 + (.95 * max(.001, 1 - math.exp(-8 * v) * math.cos(15 * v)) if v else .001,)
        RP.scale.x = max(.001, seg(lt, 1.2, 1.4))
        bw = ease(seg(lt, d * .82, d * .92))
        place(b, .0, -.10, .05 * abs(math.sin(lt * 6)) * (1 - bw), .10 * math.sin(lt * 2))
        b.rotation_euler.x = .30 * bw
        w = math.sin(lt * 3.4)
        C.act(t, T.amp(t, "B"), look=(.3 * w, .0), wide=.6, brow=1., yaw=.2 * w * (1 - bw), nod=.15 * bw, arms=(lerp(1.7 + .5 * w, .7, bw), lerp(1.7 - .5 * w, 1.5, bw)), blink=lt - 1.6)
        cam((lerp(-2.4, .4, ease(u)), lerp(-3.9, -4.6, u), lerp(2.1, 1.35, u)), (lerp(-.1, .05, u), .6, lerp(.95, 1.02, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_toe(S, T):
    """Nobody swims here, Burghi. The first crab puts one leg into the brine; it comes out as a white stick; the family looks at it, turns round and leaves."""
    desert("day", 10, 12, tgt=(0, 0, .5))
    H_.pool((-.55, .10, .012), 1.15, (.02, .42, .28), 12)
    CR = H_.crabs(4, (.50, -.10, 0), 1.9)
    F = H_.Fish((1.9, 1.3, 0), -.5, 1.0)
    SK = K.empty("sk", (0, 0, 0))
    sl = K.pbr("slc", (.95, .93, .86), .15, coat=1., sss=.3)
    q = random.Random(7)
    for i in range(26):
        K.prim("cube", "sk", sl, SK, loc=(q.uniform(-.045, .045), q.uniform(-.045, .045), q.uniform(-.16, .13)), rot=(q.random() * 3, q.random() * 3, 0), scale=(q.uniform(.02, .045),) * 3, size=2)
    d = T.we(9) - T.w(9) + .6

    def anim(t, lt, u):
        dip = math.sin(PI * seg(lt, .25, .95))
        go = ease(seg(lt, d * .62, d))
        for i, (E, mv, p) in enumerate(CR):
            mv(lt * (1 + go) + i, .4 + .5 * (lt > 1.05) * abs(math.sin(lt * 9 + i)))
            E.location = (p[0] + 1.9 * go * (1 + .1 * i), p[1] - .3 * go, .06 * abs(math.sin(lt * 14 + i)) * go + .10 * math.sin(PI * seg(lt, 1.05, 1.3)))
            E.rotation_euler.z = lerp(-.7 if i == 0 else -.5, 1.2, seg(lt, d * .55, d * .68))
        E = CR[0][0]
        E.rotation_euler.y = -.25 * dip
        bpy.context.view_layer.update()
        a = E.matrix_world @ Vector((-.20, -.17, .20 - .12 * dip))
        SK.location = a if lt > .7 else (0, 0, -9)
        SK.scale = (1.1 * ease(seg(lt, .7, .9)) + .001,) * 3
        F.pose(t, look=(-.8, -.3), wide=.7 * seg(lt, 1., 1.2), yaw=-.3 + .3 * math.sin(lt * 5) * (lt > 1.3), blink=lt - 1.1)
        cam((lerp(-1.4, .4, ease(u)), lerp(-2.4, -2.9, u), lerp(.45, .95, u)), (lerp(.15, .75, u), .1, lerp(.28, .42, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_sofa(S, T):
    """And nobody drowns! He sits on the water as on a sofa, wheel up, reading the bill, and turns slowly in the middle of the pool; a crab sails past on a cork."""
    desert("day", 11, -12, tgt=(0, 0, .8))
    H_.pool((0, .6, .012), 3.6, (.02, .42, .28), 15)
    b = H_.burghi()
    BL, st = H_.bill(None, 5, 1.6)
    CR, mv = H_.A.crab(None, (.90, .14, .02), .95)
    CK = K.prim("cylinder", "ck", K.pbr("crk", (.62, .36, .15), .9, bump=1., bscale=16), None, radius=.17, depth=.12, vertices=40, bevel=.02)
    RG = [K.prim("torus", "rg", K.pbr("rgw", (.35, .75, .55), .05, coat=1., alpha=.55), None, major_radius=1, minor_radius=.010, major_segments=80) for _ in range(4)]

    def anim(t, lt, u):
        bobz = .03 * math.sin(lt * 2.4)
        a = -.5 + .35 * lt
        b.location, b.rotation_euler = (0, .35, .30 + bobz), (-1.02 + .05 * math.sin(lt * 2.4), 0, a * .5)
        C.act(t, T.amp(t, "B"), look=(.2, -.2), wide=.2, brow=1., nod=.65, tilt=.06 * math.sin(lt * 2), arms=(1.35, 1.35), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p, q = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        m = (p + q) / 2
        BL.location, BL.rotation_euler = (m.x, m.y - .02, m.z + .10), (.2, 0, a * .5)
        st(t, .62)
        x = lerp(-1.5, 1.6, u)
        CK.location = (x, -.55, .04 + .02 * math.sin(lt * 3))
        CR.location, CR.rotation_euler.z = (x, -.55, .10 + .02 * math.sin(lt * 3)), .5
        mv(lt, .9)
        for i, o in enumerate(RG):
            f = (lt * .35 + i / 4) % 1
            o.location, o.scale = (0, .35, .016), (.35 + 1.4 * f, (.35 + 1.4 * f) * .7, 1 - f + .01)
        cam((lerp(1.8, -.6, ease(u)), lerp(-3.4, -3.1, u), lerp(.65, 1.35, u)), (lerp(.05, 0, u), .2, lerp(.60, .66, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_summer(S, T):
    """Hotter than today by about fifteen degrees. The Sun fills half the sky; the air shivers; Ziad's hat smokes at the brim, he fans himself with it; behind him a lizard lifts its feet two by two."""
    H_.air("noon", tgt=(0, 0, 1), sunx=0, y=60, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(50, 4.6, 12, 130)
    SU = K.prim("uv_sphere", "sn", K.pbr("snm", (1, .74, .30), .5, emit=(1, .62, .16), es=3.4), None, loc=(5, 49, 14.5), scale=(9.5, .5, 9.5), segments=90, ring_count=50)
    HL = [K.prim("torus", "hl", K.pbr("hlm%d" % i, (1, .70, .26), .5, alpha=.20, emit=(1, .60, .16), es=1.2), None, loc=(5, 48.4, 14.5), rot=(PI / 2, 0, 0), major_radius=11 + 1.6 * i, minor_radius=.35, major_segments=90) for i in range(3)]
    z = H_.ziad((-.35, .10, 0), .15)
    import race as R
    LZ, LH, LA = R.lizard((.90, .42, .05), s=1.25)
    LZ.location = (.95, .45, 0)
    HZ = [(K.tube("hz", [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .012, K.pbr("hzm", (1, .90, .60), .3, alpha=.18, emit=(1, .8, .4), es=.3), None, [.2, 1, .1]), random.Random(i).uniform(-3, 3), random.Random(i + 30).uniform(1.2, 6), random.Random(i + 60).random()) for i in range(26)]
    FN = K.empty("fn", (0, 0, 0))                                                          # a paper fan
    for i in range(9):
        a = lerp(-1.1, 1.1, i / 8)
        K.mesh("fn", [(0, 0, 0), (.25 * math.sin(a - .14), .012 * (-1) ** i, .25 * math.cos(a - .14)), (.25 * math.sin(a + .14), -.012 * (-1) ** i, .25 * math.cos(a + .14))], [(0, 1, 2)], K.pbr("fnp%d" % (i % 2), (H_.CREAM, H_.TURQ)[i % 2], .8), FN, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
    SM = [(K.prim("uv_sphere", "st", K.pbr("smk", (.62, .56, .46), 1., alpha=.24), None, segments=18, ring_count=12), i / 9) for i in range(9)]

    def anim(t, lt, u):
        for i, o in enumerate(HL):
            s = 1 + .03 * math.sin(lt * 3 - i)
            o.scale = (s, s, 1)
        w = math.sin(lt * 15)
        hands(z, HANG, ((.30 + .05 * w, -.34, 1.40, .2, .3), (-.40, -.18, 1.02, .1, .7)), ease(seg(lt, .0, .4)))
        K.face(z, brows=-.3, lids=.4, jaw=T.amp(t, "Z"), yaw=.10 + .15 * math.sin(lt * 1.6), pitch=-.04, blink=lt - 2.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.30 + .05 * w, -.42, 1.44))
        FN.location, FN.rotation_euler = h, (.2, .5 * w - .2, .3)
        hd = z.matrix_world @ Vector((.12, -.02, 1.86))
        for o, a in SM:
            f = (lt * .55 + a) % 1
            o.location = (hd.x + .05 * math.sin(f * 9 + a * 6) + .12 * f, hd.y, hd.z + .55 * f)
            o.scale = ((.015 + .07 * f) * (1 - f) * 1.6 + .001,) * 3
        k = math.sin(lt * 6)
        LZ.rotation_euler = (0, .16 * k, -.25)
        LZ.location.z = .03 * abs(k)
        for i, a in enumerate(LA):
            a.rotation_euler = (0, (2 * i - 1) * (1.2 + .9 * k * (2 * i - 1)), 0)
        for o, x, y, a in HZ:
            o.location = (x + .04 * math.sin(lt * 5 + a * 9), y, .05 + .5 * ((lt * .5 + a) % 1))
            o.rotation_euler.y = .10 * math.sin(lt * 7 + a * 12)
            o.scale.z = .55 * math.sin(PI * ((lt * .5 + a) % 1)) + .01
        cam((lerp(-1.6, .4, ease(u)), lerp(-3.1, -2.9, u), lerp(.65, 1.0, u)), (lerp(-.05, .12, u), .2, lerp(1.22, 1.30, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_fried(S, T):
    """Then the egg is ready! The giant egg cracks over his tray: a fried egg as big as a carpet lies on the white ground and sizzles; the camel puts on a napkin."""
    desert("noon", 13, 10, tgt=(0, 0, .8))
    b = H_.burghi()
    CM = H_.Camel((2.0, 1.35, 0), -.65, .95, ring=False)
    NP = K.mesh("np", [(-.17, 0, 0), (.17, 0, 0), (0, -.03, -.34)], [(0, 1, 2)], K.pbr("npm", (.80, .10, .02), .9, bump=.5, bscale=50), CM.B, smooth=False, loc=(0, -.66, .42))
    NP.modifiers.new("t", "SOLIDIFY").thickness = .012
    pn = K.pbr("pan", (.030, .030, .034), .35, .6, coat=.4)
    V.lathe("pan", [(0, .0), (1.50, .0), (1.72, .16), (1.78, .17), (1.76, .13), (1.52, -.02), (0, -.02)], pn, None, n=90, sy=.66).location = (.1, -.15, .012)
    K.tube("pan", [(1.7, -.45, .14), (2.3, -.62, .22), (3.0, -.82, .26)], .09, pn, None, [.7, 1., 1.2])
    n, r = 110, 12
    WH = K.mesh("wh", [(0, 0, 0)] + [(0, 0, 0)] * (n * r), [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(r - 1) for i in range(n)], K.pbr("ewh", (.97, .94, .84), .25, coat=.8, sss=.3))
    YK = K.prim("uv_sphere", "yk", K.pbr("ylk", (1, .55, .02), .15, coat=1., sss=.3), None, segments=60, ring_count=36)
    SH = []
    for q in (-1, 1):                                                                      # the two halves of the shell
        E = egg(1.)
        o = E.children[0]
        K.keep(o, (lambda c: c.z > -.05 + .05 * math.sin(9 * math.atan2(c.y, c.x))) if q > 0 else (lambda c: c.z < -.05 + .05 * math.sin(9 * math.atan2(c.y, c.x))))
        o.modifiers.new("t", "SOLIDIFY").thickness = .03
        SH.append((E, q))
    BB = [(K.prim("uv_sphere", "bb", K.pbr("ewb", (.98, .92, .76), .1, coat=1., alpha=.7), None, segments=16, ring_count=10), random.Random(i).uniform(0, 6.28), random.Random(i + 20).random()) for i in range(30)]
    d = T.we(12) - T.w(12) + .3

    def anim(t, lt, u):
        op = ease(seg(lt, .15, .45))
        fa = seg(lt, .22, .55)
        sp = 1 - math.exp(-5 * max(0, lt - .5))
        for E, q in SH:
            E.location = (.1 + q * .85 * op, .55 + 1.6 * seg(lt, .8, 1.5), 2.3 + .15 * op)
            E.rotation_euler = (0, PI / 2 + q * .55 * op, 0)
            v = max(0, lt - .9)
            E.location.x += q * 1.0 * min(v, 1.1)
            E.location.z = max(.45, E.location.z - 4.9 * v * v * .6)
            E.rotation_euler.y += q * 1.5 * min(1, v * 1.2)
        co = [.1, -.15, .05]
        for j in range(r):
            for i in range(n):
                a = 2 * PI * i / n
                R_ = 1.32 * sp * (1 + .14 * math.sin(3 * a + 1) + .08 * math.sin(7 * a)) * (j + 1) / r
                co += (.1 + R_ * math.cos(a), -.15 + .72 * R_ * math.sin(a), .055 * (1 - ((j + 1) / r) ** 6) + .025 + .010 * math.sin(lt * 24 + i * .9 + j) * (j > r - 4) + .005)
        WH.data.vertices.foreach_set("co", co)
        WH.data.update()
        z_ = lerp(2.3, .12, fa * fa)
        j_ = .10 * math.sin(20 * max(0, lt - .55)) * math.exp(-5 * max(0, lt - .55)) if lt > .55 else 0
        YK.location, YK.scale = (.1, -.15, z_), (.42 * (1 + j_), .40 * (1 + j_), .25 * (1 - 1.5 * j_))
        for o, a, s in BB:
            f = (lt * 1.7 + s) % 1
            R_ = 1.12 * sp * (1 + .14 * math.sin(3 * a + 1))
            o.location = (.1 + R_ * math.cos(a), -.15 + .72 * R_ * math.sin(a), .05)
            o.scale = (.05 * math.sin(PI * f) * sp + .0005,) * 3
        place(b, -1.75, .15, .08 * abs(math.sin(lt * 9)), .65)
        C.act(t, T.amp(t, "B"), look=(.6, -.6), wide=.9, brow=1., yaw=.05, nod=.08, arms=(2.6 + .2 * math.sin(lt * 13), 2.6 - .2 * math.sin(lt * 13)), blink=lt - 1.1)
        CM.pose(t, look=(0, 0), nod=.35 * seg(lt, 1.1, 1.4) + .05 * math.sin(lt * 6), mouth=1.)
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.6, -3.3, u), lerp(1.15, 1.85, u)), (lerp(.0, .10, u), .2, lerp(.90, .72, u)), 25, roll=lerp(-.08, .06, u))
        return {}
    return anim
