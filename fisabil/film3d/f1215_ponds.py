"""FILM 12, scene 15: a thousand umbrellas, a thousand ponds, and a sea creature that grows young.

Lines: 0 B a thousand umbrellas... and a thousand ponds! | 1 Z we saw all those skies. And this one alone rains life | 2 B and how much did I earn today? | 3 Z you earned a happy customer | 4 B and his family too! And it is very big! | 5 Z and you, which rain would you have liked to see? |
6 B tell us in the comments! And follow us, before the ponds dry out! | 7 Z and in the next film... a creature that lives in the sea. When it is hurt or grows old, it becomes a child again! | 8 B a child again?! Then when does it die? | 9 Z that is the question!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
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
SOURCES = [(7, 7, "Natural History Museum, London")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_thousand)), dict(t0=w(1) - .3, f=live(s_skies)), dict(t0=w(1, 4) - .3, f=live(s_life)), dict(t0=w(2) - .3, f=live(s_earned)), dict(t0=w(3) - .3, f=live(s_happy)), dict(t0=w(4) - .3, f=live(s_family)), dict(t0=w(5) - .3, f=live(s_you)),
            dict(t0=w(6) - .3, f=live(s_tell)), dict(t0=w(6, 3) - .3, f=live(s_follow)), dict(t0=w(7) - .3, f=live(s_next)), dict(t0=w(7, 7) - .3, f=live(s_young)), dict(t0=w(8) - .3, f=live(s_when)), dict(t0=w(9) - .3, f=live(s_question))]


def dusk(k=1., key=(-2.4, -3.4, 2.6), seed=1, far=70, big=False):
    """After the rain: deep teal night, a gold rim on the horizon, a sky full of stars."""
    K.world((.018, .045, .045), 1)
    G.H_.gradient((0, far, -14 * far / 70), (far * 5, 90 * far / 70), [(0, (.30, .16, .05)), (.165, (.62, .36, .12)), (.21, (.30, .30, .16)), (.32, (.05, .18, .17)), (.6, (.012, .075, .085)), (1, (.004, .028, .034))], 1.)
    R.stars(700, 9, (45, 65), True)
    if big:
        R.sand("night", seed, (150, 130), 45, n=300)
    else:
        R.sand("night", seed)
    K.light("SUN", (0, 0, 9), .75 * k, (.45, .90, .82), .1, None).rotation_euler = (.7, -.5, 0)
    K.light("AREA", key, 95 * k, (1, .76, .44), 1.5, (0, 0, 1.0)).visible_glossy = False
    K.light("AREA", (2.8, 2.6, 2.2), 80 * k, (.25, .90, .82), 1.5, (0, 0, 1.)).visible_glossy = False


def ponds(n=1000, r=(1.6, 34), seed=3, gap=1.1, clear=lambda x, y: False, glow=.10):
    """n umbrellas upside down, each full of water, on the dunes. Returns their places."""
    q = random.Random(seed)
    P, C = [], {}
    tries = 0
    while len(P) < n and tries < 60000:
        tries += 1
        a, d = q.uniform(0, 2 * PI), r[0] + (r[1] - r[0]) * q.random() ** .62
        x, y = d * math.cos(a), d * math.sin(a) + r[1] * .42
        if clear(x, y) or y < -2.4:
            continue
        c = (int(x // gap), int(y // gap))
        if any((x - X) ** 2 + (y - Y) ** 2 < gap ** 2 for i in (-1, 0, 1) for j in (-1, 0, 1) for X, Y in C.get((c[0] + i, c[1] + j), ())):
            continue
        C.setdefault(c, []).append((x, y))
        P.append((x, y, R.dune(x, y, 1.), q.uniform(.85, 1.15), q.uniform(0, 6)))
    R.many([(x, y, z + .84 * s, PI, 0, a, s) for x, y, z, s, a in P], 1., .62, None, True)
    m = K.pbr("wtn", (.010, .10, .10), .02, coat=1., bump=.02, bscale=5, emit=(1, .62, .20), es=glow)
    d_ = K.prim("cylinder", "pw", m, None, radius=.445, depth=.004, vertices=40)
    d_.hide_render = True
    for x, y, z, s, a in P:
        o = bpy.data.objects.new("pw", d_.data)
        K.link(o)
        o.location, o.scale = (x, y, z + .19 * s), (s,) * 3
    return P


def s_thousand(S, T):
    """A thousand umbrellas... and a thousand ponds! Night. From his hat we rise and rise: umbrella by umbrella, upside down, each with stars in it, over dune after dune to the edge of the world."""
    dusk(1.1, big=True, far=95)
    ponds(1000, (1.5, 40), clear=lambda x, y: math.hypot(x, y) < 1.3)
    b = R.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 0, .06 * abs(math.sin(lt * 5)), lerp(.2, 2.6, ease(seg(u, .15, .5))))
        C.act(t, s, look=(.2, .4), wide=.8, brow=.9, tilt=.08 * math.sin(lt * 4), arms=(2.6, 2.6), blink=lt - 1.0)
        k = ease(u)
        cam((lerp(-.8, 1.5, k), lerp(-2.8, -9.0, k), lerp(1.4, 6.6, k)), (0, lerp(0, 12, k), lerp(1.4, .4, k)), lerp(22, 21, k), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_skies(S, T):
    """We saw all those skies. Over the dark dunes, one behind the other like lanterns on a string, hang the worlds of the journey: the blue one, the two-faced one, the glowing one, Venus, Titan, Neptune. Ziad small below, his head back."""
    dusk(.9, big=True, far=120)
    ponds(260, (2.0, 26), 5, clear=lambda x, y: math.hypot(x, y) < 1.6)
    z = R.ziad((-.6, .2, 0), 2.7)
    fn = [(R.cobalt, 5.2, .5), (R.twoface, 4.6, .5), (R.lavaball, 5.0, .7), (lambda c: (*TB.mix((.80, .62, .30), (.95, .84, .55), seg(K.fbm(c.x * 2, c.y * 2, c.z * 5, 3), -.5, .5)), .3), 4.4, .4), (lambda c: (.92, .48, .10, .3), 3.6, .5), (lambda c: (*TB.mix((.01, .20, .26), (.04, .50, .52), seg(math.sin(c.z * 9), -1, 1)), .3), 5.0, .5)]
    P = []
    for i, (f, r, g) in enumerate(fn):
        a = lerp(-.62, .62, i / 5)
        P.append((r, R.ball((75 * math.sin(a), 75 * math.cos(a), 19 + 7 * math.cos(a * 2.4)), r, f, name="w%d" % i, seg_=130, glow=g)))

    def anim(t, lt, u):
        hands(z, HANG, ((.46, -.30, 1.30, -.6, .3), (-.42, -.12, 1.0, .2, .5)), ease(seg(lt, .1, .7)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), pitch=-.2, blink=lt - .8)
        S3.wear(z)
        for i, (r, o) in enumerate(P):
            o.rotation_euler.z = lt * .12 + i
            o.scale = (r * lerp(.02, 1, ease(seg(lt, .06 * i, .35 + .06 * i))),) * 3
        cam((lerp(2.2, -1.6, ease(u)), lerp(-4.6, -5.0, u), lerp(1.0, 1.3, u)), (0, 20, lerp(6.6, 7.2, u)), 17, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_life(S, T):
    """And this one alone rains life. Down into one single pond: the drops of the last cloud still fall in, and everything in it wriggles; the star light sits on every back."""
    dusk(1.1, (-1.4, -2.0, 1.8), seed=2)
    P = R.Pond((0, 0, 0), 0, 2.2, 0, .03, .39)
    ponds(120, (2.4, 20), 7, clear=lambda x, y: math.hypot(x, y) < 1.9)
    for o in P.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    mv = R.tadpoles(80, 4, ((-.70, .70), (-.70, .70)), .548, .024)
    D = R.Drops(16, ((-.8, .8), (-.7, .7), (.53, 3)), (.55, .95, .88), .5, (.012, .018), 3, 4, "wtr")
    RG = G.Rings(14, (.7, 1, .9), .5)
    TD = R.Toad((.60, .78, .66), 1.0)

    def anim(t, lt, u):
        mv(t * 1.2)
        D.set(t, 3.4)
        L = []
        for i in range(14):
            g = (t * .8 + i / 14 * 3.1) % 1
            j = int(t * .8 + i / 14 * 3.1)
            a, r = (i * 2.4 + j * 1.7), .75 * ((i * .37 + j * .61) % 1) ** .5
            L.append(((r * math.cos(a), r * math.sin(a), .546), .02 + .20 * g, .004 * (1 - g), 0))
        RG.set(L)
        TD.pose(t, look=(-.5, -.8), yaw=-.65, blink=lt - .9)
        cam((lerp(1.3, -.4, ease(u)), lerp(-2.7, -1.6, u), lerp(2.5, 1.7, u)), (0, .15, .55), 24, roll=lerp(.14, -.08, u))
        return {}
    return anim


def s_earned(S, T):
    """And how much did I earn today? He turns the cash box upside down over the counter: out comes, slowly, a little sand and one button."""
    dusk(1.1, seed=3)
    R.Stall((0, .10, 0), 0, 0, back=False)
    ponds(160, (3.2, 26), 9, clear=lambda x, y: abs(x) < 2.6 and y < 3.2)
    b = R.burghi()
    BX = K.empty("bx", (0, 0, 0))
    K.prim("cube", "bx", K.pbr("bxr", R.VERM, .35, coat=.6), BX, scale=(.17, .12, .08), size=2, bevel=.015)
    LI = K.empty("li", (0, .12, .08), BX)
    K.prim("cube", "bx", R.GOLD(), LI, loc=(0, -.12, .01), scale=(.175, .125, .012), size=2, bevel=.008)
    BT = K.empty("bt", (0, 0, 0))
    K.prim("cylinder", "bt", K.pbr("btn", R.TEAL, .3, coat=.8), BT, radius=.035, depth=.012, vertices=40, bevel=.004)
    for a in range(4):
        K.prim("cylinder", "bt", R.BLACK(), BT, loc=(.010 * math.cos(a * PI / 2), .010 * math.sin(a * PI / 2), .004), radius=.004, depth=.008, vertices=14)
    GR = W.Dots(90, (.90, .55, .17), .25, "gr")
    q = np.random.default_rng(3)
    N, p = q.normal(0, 1, (90, 2)), q.uniform(0, 1, 90)
    d = T.we(2) - T.w(2) + .5

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.18, .62, .30, .10)
        C.act(t, s, look=(.4, -.5), wide=.5, brow=-.2, nod=.08, tilt=.10, arms=(1.5, 2.15), blink=lt - .9)
        k = ease(seg(lt, .15, .5))
        BX.location, BX.rotation_euler = (.40, .02, 1.42 + .02 * math.sin(lt * 30) * k), (0, PI * k, 0)
        LI.rotation_euler.x = -1.9 * k
        g = lt - .6
        z = np.clip(1.32 - 1.3 * np.clip(g - .6 * p, 0, 9) ** 2, .875, 9)
        GR.set(np.stack([.40 + N[:, 0] * .035, .02 + N[:, 1] * .03, z], 1), np.where(g > .6 * p, .0065, 0))
        h = lt - d * .55
        zb = 1.32 - 2.2 * h * h if h > 0 else 9
        if h > .44:
            zb = .885 + .10 * abs(math.sin((h - .44) * 11)) * math.exp(-5 * (h - .44))
        BT.location, BT.rotation_euler = (.40, -.02, zb), (h * 5 if h < .44 else .0, 0, 0)
        cam((lerp(-.6, .5, ease(u)), lerp(-2.5, -2.2, u), lerp(1.45, 1.4, u)), (.10, .2, 1.32), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_happy(S, T):
    """You earned a happy customer. The toad in his pond like in a bath tub, arms on the rim, the eyes half shut; Ziad lays a leaf over his head as a parasol."""
    dusk(1.15, seed=4)
    ponds(160, (3.0, 26), 11, clear=lambda x, y: math.hypot(x, y) < 2.2)
    P = R.Pond((.30, -.35, 0), 1, 1.35, 0, .04, .39)
    for o in P.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    TD = R.Toad((.30, -.32, .27), 1.15)
    z = R.ziad((-.62, .15, 0), .55)
    LF = K.empty("lf", (0, 0, 0))
    K.prim("uv_sphere", "lf", K.pbr("lea2", (.20, .42, .06), .6, bump=.3, bscale=10), LF, scale=(.24, .19, .012), segments=50, ring_count=20)
    K.tube("lf", [(.20, 0, .012), (0, 0, .018), (-.36, 0, .06)], .009, K.pbr("cag", (.05, .24, .07), .7), LF)
    RG = G.Rings(3, (.7, 1, .9), .5)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .8))
        hands(z, HANG, ((.44, -.42, lerp(1.0, 1.16, k), .5, .3), (-.38, -.12, 1.0, .2, .5)), 1.)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.20, pitch=.14, blink=lt - 1.2)
        S3.wear(z)
        LF.location, LF.rotation_euler = (lerp(-.1, .24, k), -.20, lerp(1.10, .82, k) + .01 * math.sin(lt * 3)), (0, .12 * math.sin(lt * 2), .1)
        TD.pose(t * .7, look=(-.4, .3), lids=.45 + .2 * math.sin(lt * 1.4), yaw=-.10, arms=.35, squash=.03 * math.sin(lt * 2))
        RG.set([((.30, -.20, .336), .28 + .28 * ((lt * .5 + i / 3) % 1), .006 * (1 - (lt * .5 + i / 3) % 1), 0) for i in range(3)])
        cam((lerp(.9, -.2, ease(u)), lerp(-3.0, -2.6, u), lerp(1.3, 1.2, u)), (-.02, 0, lerp(.86, .84, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_family(S, T):
    """And his family too! And it is very big! Out of every pond around him hop toads as small as thumbs, hundreds, over his wheel, up his apron, into his hat."""
    dusk(1.15, seed=5)
    ponds(130, (1.9, 22), 13, clear=lambda x, y: math.hypot(x, y) < 1.7)
    b = R.burghi()
    TD = R.Toad((0, 0, -9), 1.)
    TD.pose(0, look=(.1, .2))
    bpy.context.view_layer.update()
    bs = [o for o in TD.R.children_recursive if o.type in ("MESH", "CURVE") and not o.hide_render]
    I = TD.R.matrix_world.inverted()
    co = bpy.data.collections.new("mint")
    dg = bpy.context.evaluated_depsgraph_get()
    for o in bs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        n = bpy.data.objects.new("mt", me)
        n.matrix_world = I @ o.matrix_world
        co.objects.link(n)
    TD.R.location.z = -20
    q = random.Random(6)
    M = []
    for i in range(210):
        o = bpy.data.objects.new("mi", None)
        o.instance_type, o.instance_collection = "COLLECTION", co
        K.link(o)
        a = q.uniform(0, 2 * PI)
        M.append((o, a, q.uniform(.55, 2.6), q.random(), q.uniform(.16, .28), q.uniform(1.6, 2.6)))
    ON = [(-.10, -.02, 1.77, .22), (.16, .05, 1.75, .19), (.02, -.20, 1.73, .2)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 0, 0, .15 * math.sin(lt * 3))
        C.act(t, s, look=(.7 * math.sin(lt * 4), -.7), wide=.9, brow=.8, nod=.05, tilt=.05 * math.sin(lt * 8), arms=(2.3, 2.3), blink=lt - 1.0)
        for i, (o, a, r, p, sc, f) in enumerate(M):
            k = lt * f + p
            h = 4 * (k % 1) * (1 - k % 1)
            d = r + .25 * math.sin(int(k) * 1.7 + ease(k % 1) + i)
            aa = a + .10 * (int(k) + ease(k % 1)) * (1 if i % 2 else -1)
            x, y = d * math.cos(aa), d * math.sin(aa) * .8 - .2
            if y < -1.4:
                y = -1.4 + .3 * math.sin(i)
            o.location = (x, y, .03 + .22 * h * (.6 + p))
            o.rotation_euler = (0, 0, aa * 1.0 + PI / 2 + math.sin(i))
            o.scale = (sc,) * 3
        for (x, y, z, sc), (o, *_) in zip(ON, M):
            o.location, o.rotation_euler, o.scale = (x, y, z + .06 * abs(math.sin(lt * 9 + x * 20))), (0, 0, x * 3), (sc,) * 3
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.6, -3.1, u), lerp(.65, 1.1, u)), (0, 0, lerp(.90, .98, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_you(S, T):
    """And you, which rain would you have liked to see? Ziad comes out of the dark between the ponds and holds an umbrella out to us, crook first."""
    dusk(1.15, seed=6)
    ponds(240, (2.4, 28), 15, clear=lambda x, y: math.hypot(x, y) < 1.4)
    z = R.ziad((0, .4, 0), .05)
    U = R.Um(4, .62, .80, o=0)

    def anim(t, lt, u):
        k = ease(seg(lt, .7, 1.3))
        z.location = (lerp(-.35, 0, ease(u)), lerp(.7, .0, ease(u)), 0)
        hands(z, HANG, ((lerp(.40, .26, k), lerp(-.20, -.56, k), lerp(1.0, 1.26, k), .8, .2), (-.38, -.12, 1.0, .2, .5)), 1.)
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=-.04, blink=lt - 1.5)
        S3.wear(z)
        bpy.context.view_layer.update()
        U.set(0)
        U.E.location = z.matrix_world @ Vector((lerp(.42, .28, k), lerp(-.26, -.66, k), lerp(.94, 1.24, k)))
        U.E.rotation_euler = (lerp(PI, 2.2, k), 0, .2)
        cam((lerp(.6, -.1, ease(u)), lerp(-3.0, -2.6, u), lerp(1.35, 1.45, u)), (.05, 0, lerp(1.36, 1.38, u)), 22, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_tell(S, T):
    """Tell us in the comments! He bangs his bell, a row of small umbrellas pops open above his head one after the other, each a different sky."""
    dusk(1.2, seed=7)
    ponds(160, (2.8, 26), 17, clear=lambda x, y: math.hypot(x, y) < 2.0)
    b = R.burghi()
    U = [R.Um(i, .34, .50, name="tu%d" % i, o=0) for i in range(5)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 0, .10 * abs(math.sin(lt * 8)), .06 * math.sin(lt * 6))
        C.act(t, s, look=(.05, .1), wide=.4, brow=1., tilt=.10 * math.sin(lt * 8), arms=(2.6, 2.6 + .2 * math.sin(lt * 14)), blink=lt - .9)
        for i, x in enumerate(U):
            k = seg(lt, .10 + .14 * i, .30 + .14 * i)
            x.set(ease(k))
            a = lerp(-1.05, 1.05, i / 4)
            x.E.location = (1.02 * math.sin(a), .25, 1.42 + .78 * math.cos(a) + .05 * math.sin(lt * 4 + i))
            x.E.rotation_euler = (0, a * .7, lt * 3)
            x.E.scale = (max(1e-4, min(1, k * 2)),) * 3
        cam((lerp(-.6, .3, ease(u)), lerp(-3.7, -3.4, u), lerp(1.0, 1.2, u)), (0, 0, lerp(1.48, 1.52, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_follow(S, T):
    """And follow us, before the ponds dry out! He sits in a pond umbrella and rows it over the wet sand like a boat with two folded umbrellas, a tail of small toads behind him."""
    dusk(1.15, seed=8)
    R.puddle((0, 0, .03), 3.6, 7, (.010, .09, .09))
    P = ponds(150, (4.4, 28), 19, clear=lambda x, y: math.hypot(x, y) < 3.6)
    b = R.burghi()
    BO = R.Um(1, .95, .86, name="boa", crook=False)
    for o in BO.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    U = [R.Um(i + 2, .40, .95, name="oa%d" % i, o=0) for i in range(2)]
    TD = [R.Toad((0, 0, 0), .42 - .05 * i, "k%d" % i) for i in range(4)]
    RG = G.Rings(8, (.7, 1, .9), .5)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        x = lerp(-1.0, .55, u)
        rw = math.sin(lt * 7)
        place(b, x, 0, .05 + .02 * rw, .45)
        b.rotation_euler.y = .06 * rw
        C.act(t, s, look=(.0, .1), wide=.4, brow=.9, tilt=.06 * rw, yaw=-.2, arms=(1.5 + .35 * rw, 1.5 + .35 * rw), blink=lt - 1.2)
        BO.E.location, BO.E.rotation_euler = (x, 0, .90 + .02 * rw), (PI, .06 * rw, .4)
        for k, sd in zip(U, (-1, 1)):
            R.hold(b, k.E, sd, (0, -.05, 0), (PI + .5 + .25 * rw, sd * .9, 0))
        L = []
        for i, D in enumerate(TD):
            f = (lt * 1.8 + i * .3) % 1
            D.R.location = (x - .95 - .42 * i, .05 * math.sin(i * 2), .04 + .55 * f * (1 - f))
            D.pose(t, look=(.5, .2), yaw=1.0)
            L.append(((x - .95 - .42 * i, 0, .036), .05 + .25 * f, .008 * (1 - f), 0))
        for i in range(4):
            f = (lt * .9 + i * .25) % 1
            L.append(((x - .3, 0, .036), .7 + .9 * f, .012 * (1 - f), 0))
        RG.set(L)
        cam((lerp(-.9, .3, ease(u)), lerp(-3.9, -3.5, u), lerp(1.0, 1.25, u)), (lerp(-.5, .1, u), 0, lerp(.95, 1.02, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def sea(k=1.):
    """Open water at night, lit from above in teal."""
    K.world((.010, .05, .055), 1)
    G.H_.gradient((0, 40, -30), (220, 90), [(0, (.002, .015, .020)), (.35, (.006, .07, .085)), (.62, (.02, .22, .24)), (1, (.08, .55, .50))], 1.)
    K.light("AREA", (-2.4, -2.8, 3.0), 110 * k, (.65, 1., .90), 1.6, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (2.6, 2.4, -1.2), 90 * k, (1, .62, .22), 1.4, (0, 0, 0)).visible_glossy = False
    P = np.random.default_rng(5)
    D = W.Dots(260, (.60, 1, .85), .7, "pl")
    X, r = P.uniform(-1, 1, (260, 3)) * (5, 5, 4) + (0, 3, 0), P.uniform(.004, .014, 260)
    return lambda t: D.set(X + .12 * np.sin(t * .6 + X[:, ::-1] * 3), r)


class Jelly:
    """A small bell jelly with a deep orange heart and many fine arms. set(t, pulse, age 0..1): with age it droops and folds into itself."""

    def __init__(self, s=1.):
        E = self.E = K.empty("jel", (0, 0, 0))
        E.scale = (s,) * 3
        g = K.pbr("jbell", (.10, .60, .46), .08, coat=.5, alpha=.17, emit=(.02, .60, .36), es=.20)
        self.n, self.k = 72, 26
        n, k = self.n, self.k
        self.B = K.mesh("jb", [(0, 0, 0)] * (n * k), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], g, E)
        # the stomach: a low cross of four round lobes, ruby red
        N, M = 72, 36
        hv = []
        for a_ in range(M):
            th = PI * a_ / (M - 1)
            for c_ in range(N):
                ph = 2 * PI * c_ / N
                r_ = math.sin(th) * (1 + .36 * math.cos(4 * ph) * math.sin(th) ** 2)
                hv.append((r_ * math.cos(ph), r_ * math.sin(ph), math.cos(th) * (.62 + .38 * math.sin(th) ** 2 * (.5 + .5 * math.cos(4 * ph)))))
        self.H = K.mesh("jh", hv, [(a_ * N + c_, (a_ + 1) * N + c_, (a_ + 1) * N + (c_ + 1) % N, a_ * N + (c_ + 1) % N) for a_ in range(M - 1) for c_ in range(N)], K.pbr("jhe", (.40, .002, .0), .55, emit=(1, .002, .0), es=.10), E)
        self.H.location = (0, 0, .13)
        self.m = 64
        t_ = K.pbr("jten", (.95, .60, .14), .4, emit=(.95, .52, .07), es=.55, alpha=.85)
        self.L = 20
        L, m = self.L, self.m
        self.T = K.mesh("jt", [(0, 0, 0)] * (m * L * 3), [(i * L * 3 + j * 3 + c, i * L * 3 + j * 3 + (c + 1) % 3, i * L * 3 + (j + 1) * 3 + (c + 1) % 3, i * L * 3 + (j + 1) * 3 + c) for i in range(m) for j in range(L - 1) for c in range(3)], t_, E)
        self.T.visible_shadow = self.B.visible_shadow = False
        q = np.random.default_rng(2)
        self.l, self.p = q.uniform(.55, 1.0, m), q.uniform(0, 6.28, m)

    def set(self, t, pulse=0., age=0.):
        n, k = self.n, self.k
        p = .5 + .5 * math.sin(t * 3.4) if pulse is None else pulse
        s = np.linspace(0, 1, k)
        th = s * (1.72 + .22 * p - .5 * age)
        R0 = (.46 - .05 * p) * (1 - .45 * age)
        r = R0 * np.sin(th) * (1 + .10 * s)
        z = .40 * (1 - .35 * age) * np.cos(th) * (1 + .15 * p) + .05
        a = np.arange(n) * 2 * PI / n
        rr = r[:, None] * (1 + (.015 + .10 * age) * s[:, None] ** 2 * np.sin(a * 8 + age * 3)[None])
        V_ = np.stack([rr * np.cos(a), rr * np.sin(a), np.repeat(z[:, None], n, 1) - age * .12 * s[:, None] ** 2 * (1 + .5 * np.sin(a * 3))], 2)
        self.B.data.vertices.foreach_set("co", V_.reshape(-1, 3).astype(np.float32).ravel())
        self.B.data.update()
        m, L = self.m, self.L
        b = np.arange(m) * 2 * PI / m
        j = np.linspace(0, 1, L)
        len_ = self.l * (1 - .72 * age)
        x0 = rr[-1].mean()
        out = np.sin(j[None] * 2.6 - t * 3.4 + self.p[:, None] * .25) * .10 * j[None] + .16 * j[None] * (1 - p) - .10 * age * j[None]
        rad = x0 * (1 - .25 * j[None]) + out
        zz = z[-1] - j[None] * len_[:, None]
        w = b[:, None] + .10 * np.sin(j[None] * 4 + t * 1.3 + self.p[:, None])
        C_ = np.stack([rad * np.cos(w), rad * np.sin(w), np.broadcast_to(zz, rad.shape)], 2)
        q = .0075 * (1 - .75 * j)[None, :, None]
        O = np.stack([np.array((math.cos(c), math.sin(c), 0)) for c in (0, 2.1, 4.2)])
        T_ = C_[:, :, None, :] + q[..., None] * O[None, None]
        self.T.data.vertices.foreach_set("co", T_.reshape(-1, 3).astype(np.float32).ravel())
        self.T.data.update()
        self.H.scale = (.175 * (1 - .3 * age), .175 * (1 - .3 * age), .155 * (1 + .10 * p) * (1 - .4 * age))


class Polyp:
    """What it turns into: a child again, a small stalk with a crown of arms, on a stone."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None):
        E = self.E = K.empty("pol", loc, par)
        E.scale = (s,) * 3
        m = K.pbr("polm", (.90, .62, .30), .35, coat=.6, sss=.3, emit=(.9, .5, .18), es=.18)
        K.tube("po", [(0, 0, 0), (.015, 0, .16), (-.01, 0, .32)], .020, m, E, [1.6, .8, 1.])
        V.lathe("po", [(0, .32), (.05, .33), (.10, .40), (.105, .47), (.07, .54), (.03, .57), (0, .58)], m, E, n=40)
        self.A = []
        for i in range(14):
            A = K.empty("pa", (0, 0, .48), E)
            A.rotation_euler.z = i * 2 * PI / 14
            B = K.empty("pa", (.09, 0, 0), A)
            K.tube("po", [(0, 0, 0), (.10, 0, .05), (.20, 0, .07), (.28, 0, .04)], .012, m, B, [1.1, .9, .7, .8])
            self.A.append(B)

    def set(self, t):
        for i, B in enumerate(self.A):
            B.rotation_euler.y = -.35 + .30 * math.sin(t * 2.2 + i * .9)


def s_next(S, T):
    """And in the next film... a creature that lives in the sea. A bell of glass with a red-orange heart, no bigger than a finger nail and now as big as the picture, pulses up out of the dark."""
    mv = sea()
    J = Jelly(1.5)

    def anim(t, lt, u):
        mv(t)
        ph = t * 3.4
        J.set(t, None, 0)
        J.E.location = (lerp(.5, 0, ease(u)), 0, lerp(-2.0, .15, ease(u)) - .05 * math.cos(ph))
        J.E.rotation_euler = (.12 * math.sin(lt * .9), lerp(-.35, .12, ease(u)), lt * .2)
        cam((lerp(-1.5, .8, ease(u)), lerp(-4.2, -3.3, u), lerp(1.0, -.2, u)), (0, 0, lerp(-.5, -.05, ease(u))), 24, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_young(S, T):
    """When it is hurt or grows old, it becomes a child again! It loses its strength, its arms draw in, the bell folds, it sinks onto a stone as a small lump; and out of the lump stretches a stalk, and a crown of young arms opens."""
    mv = sea()
    J = Jelly(1.3)
    k_ = R.rock(None, 1.0, 12, (.10, .16, .14), sub=5)
    k_.location, k_.scale = (0, .1, -1.45), (1.7, 1.2, .75)
    P = Polyp((0, -.25, -.78), .001)
    LP = K.prim("uv_sphere", "lmp", K.pbr("polm", (.90, .62, .30), .35), None, loc=(0, -.25, -.72), scale=(.0001,) * 3, segments=60, ring_count=40)
    GL = K.light("POINT", (0, -.8, -.3), 0, (1, .66, .28), .1)
    GL.visible_glossy = False

    def anim(t, lt, u):
        mv(t)
        a = ease(seg(u, .05, .42))
        f = ease(seg(u, .28, .48))
        J.set(t * lerp(1, .4, a), .5 + .5 * math.sin(t * 3.4) * (1 - a), a)
        J.E.location = (lerp(.15, 0, a), -.25 * a, lerp(.55, -.62, ease(seg(u, .05, .46))))
        J.E.rotation_euler = (.25 * a, .5 * math.sin(a * 3), lt * .3)
        J.E.scale = (max(1e-4, 1.3 * (1 - f)),) * 3
        g = ease(seg(u, .36, .48)) * (1 - .55 * ease(seg(u, .56, .74)))
        w = 1 + .05 * math.sin(lt * 8)
        LP.scale = (.20 * g * w + 1e-4, .20 * g * w + 1e-4, .13 * g / w + 1e-4)
        p = ease(seg(u, .56, .86))
        P.E.scale = (max(1e-4, 1.35 * p),) * 3
        P.E.location = (0, -.25, -.76)
        P.set(t)
        GL.data.energy = 9 * p
        cam((lerp(1.0, -.5, ease(u)), lerp(-3.7, -2.7, u), lerp(.3, -.1, u)), (0, 0, lerp(.05, -.42, ease(u))), 24, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_when(S, T):
    """A child again?! Then when does it die? Burghi with a round glass bowl on his head like a diver, eyes at the polyp in it, no: the polyp sits in the bowl of an umbrella pond, and he looks through the water at it with one huge eye."""
    dusk(1.15, seed=9)
    ponds(150, (2.8, 26), 21, clear=lambda x, y: math.hypot(x, y) < 2.0)
    b = R.burghi()
    GB = K.empty("gb", (.30, -.62, .86))
    V.lathe("gb", [(0, -.24), (.14, -.24), (.25, -.12), (.27, .04), (.20, .18), (.17, .20), (.18, .21)], K.pbr("glb2", (.8, 1, .95), .02, coat=1., alpha=.13), GB, n=70)
    K.prim("uv_sphere", "gw", K.pbr("wtg", (.10, .55, .50), .03, coat=1., alpha=.22, emit=(.05, .45, .40), es=.3), GB, loc=(0, 0, -.03), scale=(.245, .245, .20), segments=60, ring_count=40)
    P = Polyp((0, 0, -.22), .58, GB)
    K.prim("cylinder", "sto", R.WOOD(), None, loc=(.30, -.62, .31), radius=.17, depth=.62, vertices=50, bevel=.02)
    K.light("POINT", (.30, -.95, 1.15), 5, (1, .72, .36), .1).visible_glossy = False

    def anim(t, lt, u):
        s = T.amp(t, "B")
        P.set(t)
        place(b, -.30, .0, .03 * abs(math.sin(lt * 9)), .35)
        C.act(t, s, look=(.75, -.6), wide=1., brow=lerp(-.2, .8, seg(lt, .8, 1.)), nod=.12, tilt=.12 * math.sin(lt * 5), arms=(2.2 + .2 * math.sin(lt * 10), 1.9), blink=lt - 1.0)
        cam((lerp(.8, .0, ease(u)), lerp(-2.8, -2.3, u), lerp(1.2, 1.25, u)), (.02, -.1, lerp(1.06, 1.08, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_question(S, T):
    """That is the question! Ziad shuts an umbrella over us: it opens towards the lens, the stars turn in its water; and in the last pond, very small, the glass bell swims."""
    dusk(1.1, big=True, far=95)
    ponds(420, (1.9, 34), 23, clear=lambda x, y: math.hypot(x, y) < 1.8)
    z = R.ziad((-.45, .3, 0), .25)
    PO = R.Pond((.42, -.35, 0), 4, 1.5, 0, .04, .39)
    for o in PO.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    J = Jelly(.24)
    GL = K.light("POINT", (.42, -.35, .75), 5, (.45, 1., .85), .1)
    GL.visible_glossy = False

    def anim(t, lt, u):
        hands(z, HANG, ((.44, -.34, 1.12, -.5, .3), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=lerp(.0, .3, ease(seg(u, .45, .6))), pitch=.06, blink=lt - .9)
        S3.wear(z)
        J.set(t, None, 0)
        J.E.location = (.42, -.35, .56 + .14 * ease(u) - .010 * math.cos(t * 3.4))
        J.E.rotation_euler.z = lt * .4
        k = ease(seg(u, .35, 1.))
        cam((lerp(-.6, .55, ease(u)), lerp(-3.4, -4.6, k), lerp(1.35, 2.1, k)), (0, lerp(0, 2.5, k), lerp(1.12, .95, k)), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim
