"""FILM 9, scene 2: Death Valley. The hottest place on the map, and above it, between red mountains, a lake without water.

Lines: 0 Z welcome to Death Valley | 1 B why did we come? where is the Valley of Life? | 2 Z the highest air temperature on Earth was recorded here | 3 B how much? | 4 Z about 57 degrees | 5 B my head has become a frying pan. an egg? | 6 Z above the mountains a dry lake, about 5 km long | 7 Z its floor is mud, 300 m thick | 8 B a whole playing field of mud! | 9 Z that is why they named it the Racetrack | 10 B and I am the official commentator!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_57",)
SOURCES = [(2, 4, "US National Park Service"), (6, 7, "US National Park Service"), (9, 9, "US National Park Service")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_welcome)), dict(t0=w(1) - .3, f=live(s_life)), dict(t0=w(2) - .3, f=live(s_record)), dict(t0=w(3) - .3, f=live(s_howmuch)), dict(t0=w(4) - .3, f=live(s_57)), dict(t0=w(5) - .3, f=live(s_egg)),
            dict(t0=w(6) - .3, f=live(s_lake)), dict(t0=w(7) - .3, f=live(s_mud)), dict(t0=w(8) - .3, f=live(s_pitch)), dict(t0=w(9) - .3, f=live(s_track)), dict(t0=w(10) - .3, f=live(s_me))]


def valley(seed=3, k=1., flat=2.4, dunes=True):
    """The bottom of the valley at noon: waves of sand, red mountains, a sky like a hot plate."""
    R.lake("noon", k, seed=seed, sunx=-6)
    h = lambda x, y: 0.
    if dunes:
        def h(x, y):
            r = min(1, max(0, (math.hypot(x, y * .8) - flat) / 5))
            return .03 + r * (.9 * abs(K.fbm(x * .13 + seed, y * .16, 0, 3)) + .10) + .016 * math.sin(7 * x + 9 * K.fbm(x * .3, y * .3, seed, 2) + 3 * y)
        K.terrain("dn", K.pbr("dun", (.86, .40, .10), .95, bump=.25, bscale=30, col2=(.62, .24, .05), cscale=.9), (52, 38), 210, lambda x, y: h(x, y + 11)).location = (0, 11, 0)
    return h


def thermo(par=None, h=2.6, s=1.):
    """A thermometer as tall as a door. Returns set(level 0..1), top z."""
    E = K.empty("thm", (0, 0, 0), par)
    wd = K.pbr("tmw", (.02, .22, .18), .4, coat=.6)
    K.prim("cube", "th", wd, E, loc=(0, .10, h / 2 + .1), scale=(.34 * s, .05, h / 2 + .25), size=2, bevel=.04)
    K.prim("cube", "th", K.pbr("tmc", (1, .82, .50), .6), E, loc=(0, .045, h / 2 + .1), scale=(.29 * s, .02, h / 2 + .19), size=2, bevel=.03)
    rd = K.pbr("tmr", R.RED, .15, coat=1., emit=(1, .02, .003), es=.12)
    K.prim("uv_sphere", "th", rd, E, loc=(0, -.03, .22), radius=.15 * s, segments=40, ring_count=24)
    K.prim("cylinder", "th", K.pbr("tmg", (.9, 1, .97), .03, coat=1., alpha=.07), E, loc=(0, -.03, h / 2 + .2), radius=.075 * s, depth=h - .2, vertices=40)
    K.prim("uv_sphere", "th", K.pbr("tmg", (.9, 1, .97), .03, coat=1., alpha=.07), E, loc=(0, -.03, .22), radius=.19 * s, segments=40, ring_count=24)
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    for i in range(25):
        b = i % 5 == 0
        K.prim("cube", "th", bk, E, loc=(.20 * s - .03 * b, .018, .50 + (h - .8) * i / 24), scale=((.055 if b else .03) * s, .006, .007), size=2)
    M = K.prim("cylinder", "th", rd, E, loc=(0, -.03, .3), radius=.045 * s, depth=1, vertices=30)

    def set_(v):
        L = lerp(.12, h - .22, v)
        M.scale = (1, 1, L)
        M.location.z = .25 + L / 2
    set_(.3)
    return E, set_


def heat(n=16, seed=1, box=(3, .6), h=2.2):
    """Wavy threads of hot air."""
    m = K.pbr("hta", (1, .72, .30), .6, alpha=.16, emit=(1, .55, .12), es=.35)
    q = random.Random(seed)
    L = [(K.tube("ht", [(0, 0, .55 * j) for j in range(6)], .012, m, None, [.2, 1, 1, .8, .5, .1]), q.uniform(-box[0], box[0]), q.uniform(-box[1], box[1]), q.random()) for _ in range(n)]

    def move(t):
        for o, x, y, a in L:
            v = (t * .45 + a) % 1
            o.location = (x, y, h * v - .3)
            for j, p in enumerate(o.data.splines[0].bezier_points):
                p.co.x = .07 * math.sin(j * 1.6 - t * 5 + a * 6)
            o.scale.z = .30 + .3 * math.sin(PI * v)
    return move


def lizard_cool(loc, s=1.5, rot=0.):
    """A lizard with sunglasses."""
    E, H, AR = R.lizard((.05, .42, .34), s=s)
    E.location, E.rotation_euler.z = loc, rot
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    for q in (-1, 1):
        K.prim("uv_sphere", "sg", bk, H, loc=(q * .066, -.118, .108), scale=(.052, .012, .036), segments=30, ring_count=16)
    K.tube("sg", [(-.10, -.105, .125), (0, -.135, .128), (.10, -.105, .125)], .007, K.pbr("gol", (1, .66, .22), .22, 1.), H)
    return E, H, AR


def s_welcome(S, T):
    """Welcome. The sign bows; it is too hot to stand up straight. The road shimmers; a cone has lain down for a while."""
    h = valley(3)
    z = R.ziad((-.75, .15, .03), .25)
    b = R.burghi()
    HT = heat(18, 1, (3.2, 1.6))
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    SG = K.empty("sg", (1.25, .9, 0))
    n = 16
    g = K.tube("sg", [(0, 0, .16 * i) for i in range(n)], .05, wd, SG)
    BD = K.empty("bd", (0, 0, 2.2), SG)
    pl = K.mesh("bd", [((i / 20 - .5) * 1.5, -.06 + .12 * s, (j - .5) * .5) for s in (0, 1) for j in range(2) for i in range(21)], [(i, i + 1, 22 + i, 21 + i) for i in range(20)] + [(42 + i, 63 + i, 64 + i, 43 + i) for i in range(20)] + [(21 + i, 22 + i, 64 + i, 63 + i) for i in range(20)] + [(i, 42 + i, 43 + i, i + 1) for i in range(20)], K.pbr("sgp", (1, .56, .06), .5), BD, smooth=False)
    co = np.array([v.co[:] for v in pl.data.vertices])
    SK = K.empty("sk", (0, -.10, .02), BD)                                                # a sun that sweats
    dk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("cylinder", "sk", dk, SK, rot=(PI / 2, 0, 0), radius=.13, depth=.03, vertices=50)
    for i in range(10):
        a = 2 * PI * i / 10
        K.prim("cube", "sk", dk, SK, loc=(.19 * math.cos(a), 0, .19 * math.sin(a)), rot=(0, -a, 0), scale=(.035, .012, .012), size=2)
    CN = K.empty("cn", (-1.75, -.5, .04))
    q = K.prim("cone", "cn", K.pbr("cnr", (1, .22, .02), .5), CN, loc=(0, 0, .28), radius1=.17, radius2=.03, depth=.55, vertices=40)
    K.prim("torus", "cn", K.pbr("cnw", (1, .84, .56), .5), CN, loc=(0, 0, .30), scale=(1, 1, 2.2), major_radius=.100, minor_radius=.020, major_segments=40)
    K.prim("cube", "cn", K.pbr("cnr", (1, .22, .02), .5), CN, loc=(0, 0, .015), scale=(.20, .20, .015), size=2, bevel=.01)

    def anim(t, lt, u):
        HT(t)
        k = ease(seg(lt, .2, 2.2))
        P = g.data.splines[0].bezier_points
        for i, p in enumerate(P):                                                        # the post bends over
            a = 1.25 * k * (i / (n - 1)) ** 2
            s_ = .16 * i
            p.co = (-.55 * k * (i / (n - 1)) ** 2.6 * 1.6, 0, s_ * (1 - .16 * k * (i / (n - 1)) ** 2))
        BD.location = P[-1].co + Vector((-.05, 0, -.12))
        BD.rotation_euler.y = -.75 * k
        c = co.copy()
        c[:, 2] -= .35 * k * np.abs(c[:, 0]) ** 1.6
        pl.data.vertices.foreach_set("co", c.astype(np.float32).ravel())
        pl.data.update()
        CN.rotation_euler.y = -1.35 * ease(seg(lt, .8, 1.5))
        place(b, .22, -.25, .03, -.25)
        C.act(t, 0, look=(.5, .7), wide=.5, brow=-.5, yaw=.25, arms=(.4, .4), blink=lt - 1.2)
        hands(z, HANG, ((.52, -.34, 1.22, .1, .9), (-.50, -.32, 1.18, .1, .9)), ease(seg(lt, .1, .6)))
        K.face(z, brows=.6, lids=.15, jaw=T.amp(t, "Z"), yaw=.1, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.4, -4.2, u), lerp(.6, 1.35, u)), (lerp(-.1, .18, u), .2, lerp(1.0, 1.10, u)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_life(S, T):
    """Why are we here?! Where is the Valley of Life? The map has a very green corner, and it is very far away; and the map begins to smoke."""
    h = valley(5)
    b = R.burghi()
    HT = heat(10, 2, (2.4, .8))
    MP = K.empty("mp", (0, 0, 0))
    nx, nz = 84, 56
    v = [((i / nx - .5) * 1.0, 0, (j / nz - .5) * .66) for j in range(nz + 1) for i in range(nx + 1)]
    f = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]
    m = K.mesh("mp", v, f, K.pbr("mpp", (1, .80, .46), .8), MP)
    m.data.materials.append(K.pbr("mpg", (.10, .50, .10), .8))
    m.data.materials.append(K.pbr("mpr", (.82, .22, .04), .8))
    m.data.materials.append(K.pbr("mpb", (.02, .36, .42), .8))
    for p in m.data.polygons:
        x, z_ = p.center.x, p.center.z
        q = K.fbm(x * 4, z_ * 4, 3, 3)
        p.material_index = 1 if x > .22 + .2 * q and z_ > .02 + .2 * q else 3 if abs(x - .1 - .3 * z_ + .1 * q) < .025 and x > -.2 else 2 if q > .12 and x < .1 else 0
    V0 = np.array(v)
    PF = [K.prim("uv_sphere", "pf", K.pbr("pff", (.30, .22, .18), 1., alpha=.35), None, segments=16, ring_count=10) for _ in range(7)]

    def anim(t, lt, u):
        HT(t)
        place(b, .05, .05, .03, .15)
        j = math.sin(lt * 8)
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 4), -.3 if lt > 1.2 else .1), wide=.7, brow=-.8, yaw=.10 * math.sin(lt * 5), nod=.05, arms=(1.55 + .06 * j, 1.55 - .06 * j), blink=lt - 1.6)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % s].matrix_world.translation for s in (-1, 1))
        MP.location = (a + c) / 2 + Vector((0, -.12, -.22))
        MP.rotation_euler = (-.25, .10 * math.sin(lt * 8), .15 + .1 * math.sin(lt * 3))
        w = V0.copy()
        w[:, 1] = .05 * np.sin(w[:, 0] * 9 + lt * 6)
        m.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
        m.data.update()
        for i, o in enumerate(PF):
            q = (lt * .8 + i / 7) % 1
            o.location = MP.location + Vector((-.42 + .05 * math.sin(i * 3 + lt * 4), -.02, .30 + .7 * q))
            o.scale = (max(.001, .09 * (.3 + q) * math.sin(PI * q) * seg(lt, .6, 1.2)),) * 3
        cam((lerp(.9, -.5, ease(u)), lerp(-2.7, -3.0, u), lerp(.8, 1.15, u)), (lerp(.05, -.03, u), 0, lerp(.82, .88, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_record(S, T):
    """The highest air temperature ever recorded on Earth. The small white hut of the weather people, and on its roof somebody for whom this is just pleasant."""
    h = valley(7)
    HT = heat(14, 3, (3., 1.2))
    wt, dk = K.pbr("stw", (1, .86, .62), .55), K.pbr("std", (.20, .08, .03), .6)
    B = K.empty("st", (.75, .5, 0))
    for x in (-.32, .32):
        for y in (-.26, .26):
            K.prim("cube", "st", dk, B, loc=(x, y, .42), scale=(.035, .035, .42), size=2)
    K.prim("cube", "st", dk, B, loc=(0, .03, 1.22), scale=(.33, .27, .36), size=2)
    for i in range(11):
        K.prim("cube", "st", wt, B, loc=(0, -.28, .90 + .064 * i), rot=(.6, 0, 0), scale=(.36, .008, .036), size=2)
        for s in (-1, 1):
            K.prim("cube", "st", wt, B, loc=(s * .36, 0, .90 + .064 * i), rot=(0, s * .6, 0), scale=(.008, .28, .036), size=2)
    for x in (-.38, 0, .38):
        K.prim("cube", "st", wt, B, loc=(x, -.30, 1.22), scale=(.028, .025, .40), size=2)
    K.prim("cube", "st", wt, B, loc=(0, 0, 1.66), rot=(.07, 0, 0), scale=(.48, .42, .03), size=2, bevel=.01)
    CH = K.empty("dc", (.05, -.02, 1.72), B)                                               # a deck chair on the roof
    K.mesh("dc", [(-.16, -.25, .10), (.16, -.25, .10), (.16, .0, .06), (-.16, .0, .06), (.16, .20, .30), (-.16, .20, .30)], [(0, 1, 2, 3), (3, 2, 4, 5)], K.pbr("dcc", R.RED, .7), CH)
    L, H, AR = lizard_cool((0, 0, 0), .95)
    L.parent, L.location, L.rotation_euler = CH, (0, .02, .08), (-.35, 0, .1)
    CP = V.lathe("dg", [(0, 0), (.035, 0), (.045, .09), (.040, .09), (.032, .07), (0, .07)], K.pbr("dgk", (1, .62, .04), .1, coat=1., emit=(1, .4, .02), es=.3), AR[0], n=30)
    CP.location = (-.06, -.04, .15)
    z = R.ziad((-.70, .20, .03), .45)
    b = R.burghi()

    def anim(t, lt, u):
        HT(t)
        H.rotation_euler = (.1 * math.sin(lt * 2.5), 0, -.3 + .3 * math.sin(lt * 1.3))
        AR[0].rotation_euler = (-.3, .3 + .5 * ease(seg(lt, .8, 1.4)), 0)
        place(b, -1.75, .30, .03, .55)
        C.act(t, 0, look=(.8, .5), wide=.6, brow=-.4, yaw=.35, arms=(.4, .9), blink=lt - 1.8)
        hands(z, HANG, ((.50, -.38, 1.28, .0, 1.0), (-.26, -.36, 1.05, .1, .8)), ease(seg(lt, .3, .8)))
        K.face(z, brows=.6, lids=.18, jaw=T.amp(t, "Z"), yaw=lerp(.55, .15, u), pitch=-.06, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(1.7, -.2, ease(u)), lerp(-3.3, -4.1, u), lerp(1.9, 1.35, u)), (lerp(.45, .02, ease(u)), .3, lerp(1.45, 1.15, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_howmuch(S, T):
    """How much? He asks the thermometer, eye to eye."""
    h = valley(9)
    TM, st = thermo(None, 2.6)
    TM.location, TM.rotation_euler.z = (.55, .45, 0), -.25
    b = R.burghi()
    HT = heat(10, 5, (2.4, .8))

    def anim(t, lt, u):
        HT(t)
        st(lerp(.45, .70, ease(u)) + .01 * math.sin(lt * 9))
        place(b, -.35, -.05, .03, .70)
        C.act(t, T.amp(t, "B"), look=(.7, .7), wide=.5, brow=-.4, yaw=.35, nod=-.16, arms=(.7, 1.1), blink=lt - .9)
        cam((lerp(-1.1, .2, ease(u)), lerp(-2.7, -3.1, u), lerp(.5, .9, u)), (lerp(.0, .12, u), .1, lerp(1.0, 1.12, u)), 26, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_57(S, T):
    """About fifty-seven degrees. The red thread climbs, hesitates, and leaves the thermometer through the roof like a firework. The figures stand in the sand and glow."""
    h = valley(11)
    TM, st = thermo(None, 2.6)
    TM.location, TM.rotation_euler.z = (-.95, .8, 0), .15
    D = V.digits("٥٧", K.pbr("hot", (.90, .06, .005), .3, coat=.6, emit=(1, .05, .003), es=.25), 1.45, .13, .035, None, (.75, .75, .10))
    X = [K.prim("uv_sphere", "dr", K.pbr("tmr", R.RED, .15, coat=1., emit=(1, .02, .003), es=.12), None, segments=14, ring_count=10) for _ in range(46)]
    q = random.Random(5)
    XV = [(q.uniform(-1.1, 1.1), q.uniform(-.9, .3), q.uniform(3.0, 5.4), q.uniform(.018, .05), q.uniform(0, .5)) for _ in X]
    z = R.ziad((-.05, -.10, .03), .15)
    HT = heat(16, 6, (3, .5))
    d = T.w(5) - T.w(4)
    a = min(1.1, d * .45)

    def anim(t, lt, u):
        HT(t)
        k = ease(seg(lt, .05, a))
        st(lerp(.70, 1.0, k))
        TM.location.x = -.95 + .02 * math.sin(lt * 60) * seg(lt, a - .5, a) * (lt < a + .1)
        for o, (vx, vy, vz, r, t0) in zip(X, XV):
            v = lt - a - t0
            z_ = 2.75 + vz * v - 4.9 * v * v
            o.location = (-.95 + vx * max(0, v), .75 + vy * max(0, v), max(.03, z_))
            o.scale = ((r,) * 3 if z_ > .04 else (r * 1.7, r * 1.7, r * .3)) if v > 0 else (.0001,) * 3
        g = ease(seg(lt, a - .1, a + .25))
        D.location.z = lerp(-1.5, .08, g) + .06 * math.exp(-5 * max(0, lt - a - .25)) * math.sin(22 * lt)
        hands(z, HANG, ((.40, -.40, 1.10, .1, .9), (-.42, -.36, lerp(1.1, 1.34, g), .0, 1.)), ease(seg(lt, .1, .5)))
        K.face(z, brows=lerp(.3, 1, g), lids=lerp(.15, -.1, g), jaw=T.amp(t, "Z"), yaw=lerp(-.35, .1, u), pitch=-.05, blink=lt - .6)
        S3.wear(z)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.7, -4.3, u), lerp(.6, 1.05, u)), (lerp(-.35, .02, u), .3, lerp(1.35, 1.10, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_egg(S, T):
    """My head has become a pan. An egg? He has taken the cap off; on the enamel it hisses; the yolk looks at the sun."""
    h = valley(13)
    b = R.burghi(cap=False)
    H = bpy.data.objects["b_head"]
    q = random.Random(2)
    n = 44
    E = K.empty("eg", (0, -.02, .565), H)
    rr = [.165 * (1 + .22 * math.sin(i * 2 * PI / n * 3 + 1) + .10 * math.sin(i * 2 * PI / n * 7)) for i in range(n)]
    v = [(0, 0, .016)] + [(r * k * math.cos(2 * PI * i / n), r * k * math.sin(2 * PI * i / n), .016 - .055 * k * k) for k in (.5, .85, 1.) for i, r in enumerate(rr)]
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(2) for i in range(n)]
    o = K.mesh("eg", v, f, K.pbr("egw", (1, .95, .84), .25, coat=.6, sss=.2), E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .016
    o.modifiers.new("s", "SUBSURF").render_levels = 2
    Y = K.prim("uv_sphere", "eg", K.pbr("egy", (1, .50, .01), .12, coat=1., sss=.2), E, loc=(.02, -.03, .025), scale=(.062, .062, .045), segments=40, ring_count=24)
    PF = [K.prim("uv_sphere", "pf", K.pbr("stm", (1, .92, .80), 1., alpha=.20), None, segments=16, ring_count=10) for _ in range(10)]
    BB = [(K.prim("uv_sphere", "bb", K.pbr("egw", (1, .95, .84), .25, coat=.6), E, segments=12, ring_count=8), rr[(i * 5) % n] * .8, 2 * PI * ((i * 5) % n) / n, q.random()) for i in range(9)]
    PL = K.empty("pl", (0, 0, 0))
    V.lathe("pl", [(0, 0), (.13, .0), (.19, .025), (.185, .03), (.12, .012), (0, .012)], K.pbr("plt", (.02, .34, .30), .2, coat=1.), PL, n=60)
    K.prim("cube", "pl", K.pbr("5s", (.75, .78, .80), .15, 1.), PL, loc=(.02, 0, .03), rot=(0, 0, .5), scale=(.13, .008, .004), size=2)
    HT = heat(8, 8, (2., .6))

    def anim(t, lt, u):
        HT(t)
        place(b, 0, 0, .03, .12)
        C.act(t, T.amp(t, "B"), look=(.2, .75), wide=.35, brow=.9, yaw=.08 * math.sin(lt * 3), nod=.10, tilt=.04 * math.sin(lt * 4), arms=(1.50, .7), blink=lt - 1.5)
        Y.scale = (.062 + .004 * math.sin(lt * 13), .062 + .004 * math.sin(lt * 13), .045 - .004 * math.sin(lt * 13))
        for o_, r, a, p in BB:
            w = (lt * 2.2 + p) % 1
            o_.location = (r * math.cos(a), r * math.sin(a), .004)
            o_.scale = (.020 * math.sin(PI * w) + .001,) * 3
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.-1"].matrix_world.translation
        PL.location, PL.rotation_euler = c + Vector((0, -.12, .02)), (.35, .1 * math.sin(lt * 5), 0)
        p0 = E.matrix_world.translation
        for i, o_ in enumerate(PF):
            w = (lt * .7 + i / 10) % 1
            o_.location = p0 + Vector((.10 * math.sin(i * 2.4 + lt * 2), .05 * math.cos(i * 3), .06 + .55 * w))
            o_.scale = (.075 * math.sin(PI * w) * (.5 + w) + .001,) * 3
        cam((lerp(-.8, .5, ease(u)), lerp(-2.0, -2.4, u), lerp(2.05, 1.55, u)), (lerp(.02, -.02, u), 0, lerp(1.25, 1.12, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def massif(seed=4):
    """A model of the mountains seen from a plane: ridges, and between them a pale flat lake."""
    a, b = 3.0, 1.7

    def h(x, y):
        r = math.hypot(x / a, y / b)
        k = min(1, max(0, (r - 1) / .45))
        k = k * k * (3 - 2 * k)
        return k * (.55 + 1.5 * max(0, K.ridge(x * .22 + seed, y * .26, 2, 5) - .55)) * (1 + .5 * (y > 0) * min(1, y / 5))
    m = K.pbr("msf", (.62, .26, .09), .95, bump=.7, bscale=1.6, col2=(.26, .09, .05), cscale=.8)
    o = K.terrain("ms", m, (30, 22), 230, lambda x, y: h(x, y + 3))
    o.location = (0, 3, 0)
    n = 90
    K.mesh("lk", [(0, 0, .012)] + [(1.16 * a * math.cos(2 * PI * i / n), 1.16 * b * math.sin(2 * PI * i / n), .012) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], R.mud((.50, .28, .12), (1, .74, .42), 3.0), None, smooth=False)
    return h


def s_lake(S, T):
    """Up over the mountains, and between the red ridges lies a pale floor, flat as a table. About five kilometres. A tiny runner crosses it with a measuring tape."""
    R.lake("noon", .8, seed=4, key=.25)
    bpy.data.objects.remove(bpy.data.objects["pl"])
    h = massif()
    TP = K.pbr("tpe", (1, .56, .02), .4, emit=(1, .4, .01), es=.4)
    tape = K.prim("cube", "tp", TP, None, scale=(1, .035, .008), size=2)
    b = R.burghi()
    b.scale = (.16,) * 3
    fl = [R.Flag((x, 0, .01), .62, .5, R.RED, 1) for x in (-2.7, 2.7)]
    d = T.w(7) - T.w(6)

    def anim(t, lt, u):
        k = ease(seg(lt, .7, d - .4))
        x = lerp(-2.65, 2.45, k)
        tape.scale.x, tape.location = max(.01, (x + 2.7) / 2), ((x - 2.7) / 2, 0, .03)
        place(b, x + .05, 0, .02 + .015 * abs(math.sin(lt * 20)), PI / 2)
        b.scale = (.16,) * 3
        C.act(t, 0, look=(0, 0), wide=.5, brow=.4, arms=(-1.2, -1.2))
        for f in fl:
            f.move(t)
        q = ease(seg(lt, 0, 1.6))
        cam((lerp(-2.6, 1.2, ease(u)), lerp(-9.5, -5.2, q) - .4 * u, lerp(1.7, 4.0, q) - .6 * u), (lerp(-.6, .1, u), .6, lerp(1.0, .15, q)), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def tower(s=1.):
    """An iron tower with four legs, everybody knows it. Height 1.62 s, seen from the side."""
    E = K.empty("tw", (0, 0, 0))
    ir = K.pbr("twr", (.42, .15, .03), .4, .7)
    w = lambda z_: .30 * math.exp(-2.6 * z_) + .012
    Z = np.linspace(0, 1.5, 22)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.tube("tw", [(sx * w(z_) * s, sy * w(z_) * s, z_ * s) for z_ in Z], .011 * s, ir, E, [1.6, 1, .6])
    for i, (a, b) in enumerate(zip(Z, Z[1:])):
        for q in range(4):
            p = lambda z_, j: ((1, 1, -1, -1)[j % 4] * w(z_) * s, (1, -1, -1, 1)[j % 4] * w(z_) * s, z_ * s)
            if i > 3:
                K.tube("tw", [p(a, q), p(b, q + 1)], .0045 * s, ir, E)
                K.tube("tw", [p(a, q + 1), p(b, q)], .0045 * s, ir, E)
    for z_, k in ((.32, 1.30), (.66, 1.30), (1.40, 1.9)):
        K.prim("cube", "tw", ir, E, loc=(0, 0, z_ * s), scale=(w(z_) * k * s, w(z_) * k * s, .018 * s), size=2, bevel=.004)
    for q in range(4):
        a = PI / 2 * q
        K.tube("tw", [(.235 * s * (math.cos(a) * 1 - math.sin(a) * y), .235 * s * (math.sin(a) + math.cos(a) * y), (.06 + .20 * (1 - y * y)) * s) for y in np.linspace(-.8, .8, 9)], .010 * s, ir, E)
    K.tube("tw", [(0, 0, 1.45 * s), (0, 0, 1.62 * s)], .008 * s, ir, E)
    return E


def s_mud(S, T):
    """Its floor is mud. How deep? The lake is cut open like a cake, layer under layer; and an iron tower that everybody knows goes in, and in, and only its tip looks out."""
    R.lake("dusk", 1., seed=6)
    bpy.data.objects.remove(bpy.data.objects["pl"])
    cl = ((.88, .56, .28), (.62, .33, .14), (.78, .46, .20), (.50, .25, .11), (.70, .40, .18), (.42, .20, .09), (.60, .32, .14))
    n = 60
    z0 = 0.
    for i, c in enumerate(cl):
        z1 = z0 - (.10 if i == 0 else .34)
        a = lambda x, z_: z_ + (.03 * math.sin(x * 1.7 + i * 2) if z_ < 0 else 0)
        b_ = lambda x, z_: z_ + .03 * math.sin(x * 1.7 + (i + 1) * 2)
        xs = np.linspace(-9, 9, n)
        for x0, x1 in ((-9, -.62), (.62, 9)):
            X = np.linspace(x0, x1, n)
            K.mesh("ly", [(x, 0, a(x, z0)) for x in X] + [(x, 0, b_(x, z1)) for x in X] + [(x, 9, a(x, z0)) for x in X], [(j, n + j, n + j + 1, j + 1) for j in range(n - 1)] + ([(j, j + 1, 2 * n + j + 1, 2 * n + j) for j in range(n - 1)] if i == 0 else []), K.pbr("ly%d" % i, c, .9, bump=.6, bscale=9, col2=tuple(.8 * q for q in c), cscale=5), None, smooth=False)
        X = np.linspace(-.62, .62, 12)
        K.mesh("ly", [(x, .75, a(x, z0)) for x in X] + [(x, .75, b_(x, z1)) for x in X], [(j, 12 + j, 13 + j, j + 1) for j in range(11)], K.pbr("lb%d" % i, tuple(.45 * q for q in c), .95, bump=.6, bscale=9), None, smooth=False)
        for s in (-.62, .62):
            K.mesh("ly", [(s, 0, a(s, z0)), (s, .75, a(s, z0)), (s, .75, b_(s, z1)), (s, 0, b_(s, z1))], [(0, 1, 2, 3)], K.pbr("lc%d" % i, tuple(.6 * q for q in c), .95, bump=.6, bscale=9), None, smooth=False)
        z0 = z1
    q = random.Random(4)
    for i in range(16):
        o = R.stone(q.uniform(.03, .07), i, name="p%d" % i)
        o.location = (q.choice((-1, 1)) * q.uniform(.8, 3.4), -.01, q.uniform(-2.0, -.25))
    TW = tower(1.30)
    TW.location = (0, .36, 1.6)
    K.light("AREA", (-1.0, -3.6, .6), 120, (1, .82, .55), 1.6, (0, .3, -1.0))
    b = R.burghi()
    b.scale = (.22,) * 3
    z = R.ziad((-.9, .35, 0), .4)
    z.scale = (.22,) * 3
    D = R.Dust(18, seed=2, size=.05)
    d = T.w(8) - T.w(7)

    def anim(t, lt, u):
        k = ease(seg(lt, .4, d - .9))
        TW.location.z = lerp(1.2, -2.06, k) + .02 * math.sin(lt * 30) * (1 - k) * (k > .05)
        D.move(t, (0, .1), (0, -.2), 1 - seg(lt, d - .8, d - .4), 1.)
        place(b, .85, .30, .015 * abs(math.sin(lt * 9)), -.4)
        b.scale = (.22,) * 3
        C.act(t, 0, look=(-.7, lerp(.7, -.7, k)), wide=.8, brow=-.5, yaw=-.4, arms=(1.8, 1.8), blink=lt - 1.4)
        hands(z, HANG, ((.44, -.36, 1.24, .1, .9), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.8, lids=.1, jaw=T.amp(t, "Z"), yaw=.4, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.6, .9, ease(u)), lerp(-5.0, -5.6, u), lerp(1.4, .1, u)), (0, .2, lerp(.15, -.75, ease(u))), 30, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_pitch(S, T):
    """A whole playing field, of mud! He takes a run, slides on his belly over the whole penalty area, and comes to a stop at the post."""
    R.lake("noon", seed=8)
    wt = K.pbr("gpw", (1, .88, .66), .4)
    for a, c in (((-1.5, 2.6, 0), (-1.5, 2.6, 1.7)), ((-1.5, 2.6, 1.7), (1.5, 2.6, 1.7)), ((1.5, 2.6, 1.7), (1.5, 2.6, 0))):
        K.tube("gp", [a, c], .05, wt)
    nt = K.pbr("net", (1, .9, .7), .8, alpha=.7)
    for i in range(13):
        K.tube("nt", [(-1.5 + .25 * i, 2.6, 1.7), (-1.5 + .25 * i, 3.4, 1.2), (-1.5 + .25 * i, 3.7, 0)], .006, nt)
    for i in range(7):
        K.tube("nt", [(-1.5, 2.6 + .8 * min(1, i / 3) + .1 * max(0, i - 3), 1.7 - .16 * i - .12 * max(0, i - 3)), (1.5, 2.6 + .8 * min(1, i / 3) + .1 * max(0, i - 3), 1.7 - .16 * i - .12 * max(0, i - 3))], .006, nt)
    ln = K.pbr("lnw", (1, .84, .56), .8)
    for x, y, sx, sy in ((0, 2.6, 6, .04), (-2.6, 1.0, .04, 1.6), (2.6, 1.0, .04, 1.6), (0, -.6, 2.64, .04)):
        K.prim("cube", "ln", ln, None, loc=(x, y, .003), scale=(sx, sy, .002), size=2)
    F = [R.Flag((x, 2.6, 0), 1.2, .8, R.RED, x) for x in (-3.6, 3.6)]
    KP, KH, KA = R.lizard((.90, .40, .04), s=2.2)
    KP.location = (0, 2.35, 0)
    ST = R.bolt(.26)
    ST.location = (.75, .4, 0)
    b = R.burghi()
    D = R.Dust(26, seed=5, size=.12)
    d = 2.2

    def anim(t, lt, u):
        for f in F:
            f.move(t)
        k = ease(seg(lt, .1, 1.7))
        x, y = lerp(-3.0, .05, k), lerp(-1.6, .55, k)
        g = ease(seg(lt, .15, .5)) - ease(seg(lt, 1.7, 2.1))
        place(b, x, y, .02 + .04 * g, .75)
        b.rotation_euler.x = 1.15 * g
        C.act(t, T.amp(t, "B"), look=(.2, .3), wide=.8, brow=.8, yaw=.0, nod=-.55 * g, arms=(2.4 + .3 * math.sin(lt * 8), 2.5), blink=9)
        D.move(t, (x - .3, y - .25), (-1, -.6), 1 - seg(lt, 1.7, 2.3), 1.2)
        KP.location = (.5 * math.sin(lt * 2.4), 2.35, .06 * abs(math.sin(lt * 9)))
        for i, a in enumerate(KA):
            a.rotation_euler.y = (2 * i - 1) * (1.0 + .4 * math.sin(lt * 7))
        cam((lerp(1.4, -.5, ease(u)), lerp(-3.6, -3.4, u), lerp(.45, 1.0, u)), (lerp(-.7, .05, ease(u)), .8, lerp(.70, .82, u)), 25, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_track(S, T):
    """That is why they call it the Racetrack. A flag falls; along the lake lie the lanes, and in every lane a stone, with a number, ready."""
    R.lake("dusk", seed=10)
    R.checker((-.9, .7, .004), (.36, 5.2), (4, 58))
    ln = K.pbr("lnw", (1, .84, .56), .8)
    SS = []
    for i in range(6):
        y = -1.55 + .92 * i
        K.prim("cube", "ln", ln, None, loc=(7, y - .46, .003), scale=(8, .018, .002), size=2)
        s = R.stone(.21 + .03 * (i % 3), i + 3, i + 1, (R.RED, (.02, .40, .30), R.YEL)[i % 3], "s%d" % i)
        s.location = (-1.25, y, 0)
        s.rotation_euler.z = .5
        SS.append(s)
    z = R.ziad((-2.35, .75, 0), .55)
    F = R.Flag((0, 0, 0), 1.0, .9, None, 1)
    F.E.rotation_mode = "XYZ"
    CW = R.Crowd(9, 2, (2.2, 6.2, 0))

    def anim(t, lt, u):
        CW.move(t, .5, -.2)
        k = ease(seg(lt, 1.1, 1.5))
        hands(z, HANG, ((lerp(.30, .60, k), -.24, lerp(1.86, 1.15, k), lerp(-1.2, 0, k), .6), HANG[1]), ease(seg(lt, .1, .6)))
        K.face(z, brows=.7, lids=.08, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - .9)
        S3.wear(z)
        p = (z.matrix_world @ z.pose.bones["DEF-Hand.L"].matrix).translation if "DEF-Hand.L" in z.pose.bones else z.matrix_world @ Vector((lerp(.30, .60, k), -.24, lerp(1.86, 1.15, k)))
        F.E.location = p + Vector((0, 0, -.12))
        F.E.rotation_euler = (0, lerp(-.1, 1.5, k), .3)
        F.move(t)
        cam((lerp(-3.6, .6, ease(u)), lerp(-3.6, -4.8, u), lerp(.5, 1.7, u)), (lerp(-1.4, -.4, u), .4, lerp(.75, .72, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def horn(par, loc, s=1., rot=(0, 0, 0)):
    """A loudspeaker funnel, opening to -y."""
    E = K.empty("hn", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    V.lathe("hn", [(.03, 0), (.05, .10), (.09, .20), (.17, .30), (.28, .36), (.29, .365), (.27, .355), (.15, .28), (.03, .08)], K.pbr("hrn", (1, .50, .02), .3, coat=.7), E, n=50).rotation_euler = (PI / 2, 0, 0)
    K.prim("cylinder", "hn", K.pbr("5k", (.012, .012, .02), .3, coat=.6), E, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=.075, depth=.14, vertices=40, bevel=.01)
    return E


def s_me(S, T):
    """And I am the official commentator! A desk, four loudspeakers, one million watts. At the word 'official' the echo blows away his paper, his cup, and a lizard."""
    R.lake("dusk", seed=12)
    b = R.burghi()
    tb = K.pbr("dsk", (.02, .26, .22), .4, coat=.5)
    K.prim("cube", "ds", tb, None, loc=(0, -.42, .62), scale=(.95, .26, .035), size=2, bevel=.012)
    K.prim("cube", "ds", K.pbr("dsf", (1, .56, .06), .5), None, loc=(0, -.66, .33), scale=(.93, .02, .27), size=2, bevel=.01)
    for i in range(7):
        K.prim("cube", "ds", K.pbr("5k", (.012, .012, .02), .3, coat=.6), None, loc=(-.81 + .27 * i, -.684, .33), scale=(.045, .004, .25), rot=(0, .35, 0), size=2)
    HN = []
    for i, x in enumerate((-1.25, 1.25)):
        K.tube("pl", [(x, .25, 0), (x, .25, 2.0)], .035, K.pbr("fst", (.10, .13, .14), .4, .8))
        for j, z_ in enumerate((1.35, 1.95)):
            HN.append(horn(None, (x, .12, z_), .85, (0, 0, -.25 * (1 if x > 0 else -1))))
    CP = V.lathe("cp", [(0, 0), (.045, 0), (.055, .11), (.050, .11), (.040, .01), (0, .01)], K.pbr("cpp", R.RED, .3, coat=.8), None, n=40)
    PP = [K.prim("cube", "pp", K.pbr("ppr", (1, .88, .64), .7), None, scale=(.10, .14, .001), size=2) for _ in range(5)]
    L, LH, LA = R.lizard((.90, .40, .04), s=.8)
    w = T.lines[10]["words"]
    a = w[-1]["t0"] - T.w(10) + .3
    RG = [K.prim("torus", "rg", K.pbr("rgg", (1, .70, .25), .5, alpha=.22, emit=(1, .5, .1), es=.6), None, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.018, major_segments=80) for _ in range(8)]

    def anim(t, lt, u):
        v = max(0, lt - a)
        amp = T.amp(t, "B")
        place(b, 0, .05, .05, .0)
        C.act(t, amp, look=(0, .1), wide=.6 + .4 * (v > 0), brow=.9, yaw=.12 * math.sin(lt * 4), nod=-.06 - .1 * seg(lt, a, a + .2), arms=(1.5 + .4 * math.sin(lt * 6), 2.2), blink=lt - .5)
        for i, h in enumerate(HN):
            h.scale = (.85 * (1 + .12 * amp * (.5 + .5 * math.sin(t * 60 + i))),) * 3
        for i, o in enumerate(RG):
            q = (v * 1.3 + i / 8) % 1
            o.location = ((-1.25, 1.25)[i % 2], .0 - 1.6 * q, 1.65)
            o.scale = (.25 + .7 * q,) * 3
            o.hide_render = v <= 0
        CP.location, CP.rotation_euler = (.55 + .5 * v, -.42 - 2.6 * v, .655 + 1.8 * v - 3 * v * v), (9 * v, 4 * v, 0)
        for i, p in enumerate(PP):
            p.location, p.rotation_euler = (-.45 + .05 * i + (.3 * i - .6) * v, -.42 - (2 + .5 * i) * v, .662 + .004 * i + (1.6 + .3 * i) * v - 1.2 * v * v), (7 * v + i, 5 * v, i)
        L.location, L.rotation_euler = (.80 + .4 * v, -.45 - 2.2 * v, .655 + 2.6 * v - 3.2 * v * v), (-8 * v, 0, -.4)
        for i, o in enumerate(LA):
            o.rotation_euler.y = (2 * i - 1) * (1.5 - 1.4 * (v > 0))
        cam((lerp(-1.2, .3, ease(u)), lerp(-3.4, -4.4, ease(u)), lerp(.7, 1.1, u)), (lerp(-.06, .0, u), 0, lerp(1.10, 1.14, u)), 25, roll=lerp(-.06, .04, u) + .02 * math.sin(lt * 50) * (0 < v < .5))
        return {}
    return anim
