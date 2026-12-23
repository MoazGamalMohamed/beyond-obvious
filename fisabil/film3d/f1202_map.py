"""FILM 12, scene 2: the map of the sky under a huge umbrella. Where is an umbrella good upside down?

Lines: 0 Z think, Burghi. Where is an umbrella useful upside down? | 1 B where the rain falls upwards! | 2 Z I do not know such a place. But I know a sky that rains sideways | 3 B sideways rain?! where? | 4 Z on a blue planet, very far | 5 B blue? then there is a sea and a beach! |
6 Z there is no sea at all | 7 B I will take all the umbrellas with me! | 8 Z take your strongest one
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
FULL = ("s_all",)
SOURCES = [(6, 6, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_think)), dict(t0=w(1) - .3, f=live(s_up)), dict(t0=w(2) - .3, f=live(s_dontknow)), dict(t0=w(2, 4) - .3, f=live(s_side)), dict(t0=w(3) - .3, f=live(s_where)), dict(t0=w(4) - .3, f=live(s_blue)), dict(t0=w(5) - .3, f=live(s_beach)),
            dict(t0=w(6) - .3, f=live(s_nosea)), dict(t0=w(7) - .3, f=live(s_all)), dict(t0=w(8) - .3, f=live(s_strong))]


def dome(seed=1, planets=True, lampz=.75, k=1., lampx=1.55):
    """We are under the big map umbrella: dark teal cloth with golden stars, circles and little planets, lit from a lamp on the ground. Returns (canopy, planets)."""
    K.world((.02, .035, .035), 1)
    R.sand("night", 5, (60, 40), 10, 6., 150)
    U = K.empty("map", (0, .6, 4.05))
    a, b = R.cloth((.006, .085, .095)), R.cloth((.008, .11, .115))
    n = 96
    P = R.canopy(1., 4.4, .10)
    P = P.reshape(11, 48, 3)
    o = K.mesh("mp", P.reshape(-1, 3), [(j * 48 + i, j * 48 + (i + 1) % 48, (j + 1) * 48 + (i + 1) % 48, (j + 1) * 48 + i) for j in range(10) for i in range(48)], a, U)
    o.data.materials.append(b)
    o.data.polygons.foreach_set("material_index", [i // 6 % 2 for j in range(10) for i in range(48)])
    md = o.modifiers.new("s", "SUBSURF")
    md.levels = md.render_levels = 1
    for i in range(8):
        K.tube("mp", [tuple(P[j, i * 6] - (0, 0, .03)) for j in range(11)], .022, R.GOLD(), U)
    K.tube("mp", [(0, 0, .05), (0, 0, -4.1)], .045, R.WOOD(), U)
    q = random.Random(seed)
    st = K.pbr("mst", (1, .78, .30), .4, emit=(1, .70, .22), es=1.6)
    sp = []
    for _ in range(150):
        j, i = q.uniform(1.5, 9.8), q.randrange(48)
        p = P[int(j), i] * (1 - j % 1) + P[min(10, int(j) + 1), i] * (j % 1) - (0, 0, .05)
        sp.append(p)
    D = W.Dots(150, (1, .72, .26), 1.6, "msd", U)
    D.set(np.array(sp), np.array([q.choice((.012, .018, .03)) for _ in sp]))
    for r in (1.2, 2.1, 3.0):
        c = [P[int(r / 4.4 * 10 * 1.05), i] - (0, 0, .035) for i in range(48)]
        K.tube("mp", [tuple(c[i % 48]) for i in range(0, 49, 2)], .006, st, U)
    L = []
    if planets:
        for i, (r, a_, s, f) in enumerate(((1.5, -2.2, .17, R.twoface), (2.2, -.9, .20, R.cobalt), (2.7, -1.7, .15, R.lavaball), (1.9, 3.0, .13, R.twoface))):
            j = int(r / 4.4 * 10)
            z_ = P[j, 0][2]
            L.append(R.ball((r * math.cos(a_), .6 + r * math.sin(a_), 4.05 + z_ - .28), s, f, name="mb%d" % i, seg_=80, glow=.8))
            K.tube("mp", [(r * math.cos(a_), .6 + r * math.sin(a_), 4.05 + z_ - .28), (r * math.cos(a_), .6 + r * math.sin(a_), 4.05 + z_)], .005, R.GOLD())
    lm = K.pbr("lam", (1, .74, .30), .4, emit=(1, .62, .20), es=5)
    K.prim("uv_sphere", "lp", lm, None, loc=(lampx, .1, lampz), scale=(.10, .10, .13), segments=30, ring_count=20)
    V.lathe("lp", [(.12, lampz - .16), (.13, lampz - .13), (.05, lampz - .11)], R.GOLD(), K.empty("lpe", (lampx, .1, 0)), n=30)
    K.prim("cylinder", "lp", R.WOOD(), None, loc=(lampx, .1, (lampz - .16) / 2), radius=.16, depth=lampz - .16, vertices=40)
    K.light("POINT", (lampx - .1, -.15, lampz + .05), 120 * k, (1, .72, .38), .16, None).visible_glossy = False
    K.light("AREA", (-2.0, -3.4, 2.4), 170 * k, (1, .84, .60), 1.6, (0, .2, 1.2)).visible_glossy = False
    K.light("AREA", (-1.5, 3.4, .5), 60 * k, (.40, .95, .85), 1.8, (0, .6, 2.6)).visible_glossy = False
    return U, L


def s_think(S, T):
    """Think, Burghi. From below: a whole sky under one umbrella, planets on golden threads; under it the two on the sand beside a lamp, Ziad's finger on his chin."""
    U, L = dome(1)
    b, z = R.burghi(), R.ziad((.52, .15, 0), -.25)
    X = R.Um(0)

    def anim(t, lt, u):
        U.rotation_euler.z = t * .05
        place(b, -.55, .0, 0, .3)
        C.act(t, 0, look=(.5, .8), wide=.3, brow=.3, nod=-.12, yaw=.2, arms=(1.2, 1.7), blink=lt - 1.4)
        R.hold(b, X.E, 1, rot=(PI, .1 * math.sin(lt * 2), lt))
        hands(z, HANG, ((.30, -.22, 1.02, .3, .6), (-.10, -.30, 1.42, .3, .2)), ease(seg(lt, .1, .7)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=-.25, pitch=-.05, blink=lt - .9)
        S3.wear(z)
        k = ease(u)
        cam((lerp(-1.9, .3, k), lerp(-3.4, -3.6, k), lerp(.45, .9, k)), (0, .4, lerp(1.9, 1.45, k)), lerp(17, 21, k), roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_up(S, T):
    """Where the rain falls upwards! He shows it: he hangs from the pole head down, the hat stays on, and drops rise from the puddle under him into his upside down umbrella."""
    dome(2)
    b = R.burghi()
    X = R.Um(1)
    D = R.Drops(140, ((-.9, .7), (-.6, .5), (0, 2.6)), (.55, .90, .86), .5, (.010, .018), 2.2, 3, "upd")
    D.box[2] = (2.6, 0.)
    R.puddle((-.1, -.1, .03), .9, 2)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        sw = .14 * math.sin(lt * 2.6)
        b.location, b.rotation_euler = (-.05 + sw, .15, 2.35), (0, PI + sw, 0)
        C.act(t, s, look=(.1, -.3), wide=.6, brow=.9, tilt=.10 * math.sin(lt * 5), arms=(2.6 + .2 * math.sin(lt * 7), 1.7), blink=lt - 1.1)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        X.E.location, X.E.rotation_euler = (p.x, p.y - .05, p.z + .05), (PI, .2 * math.sin(lt * 3), lt * 2)
        D.set(t, 1.7)
        cam((lerp(.8, -.6, ease(u)), lerp(-3.1, -2.8, u), lerp(1.5, 1.2, u)), (0, 0, lerp(1.35, 1.42, u)), 21, roll=lerp(.10, -.25, ease(u)))
        return {}
    return anim


def s_dontknow(S, T):
    """I do not know such a place. Ziad walks under the hanging planets and gives each a little push with a finger, one after the other."""
    U, L = dome(3)
    z = R.ziad((0, .0, 0), -.1)
    H = [K.empty("hg", (x, .25, 2.75)) for x in (-1.05, -.35, .45)]
    BL = []
    for h, f, i in zip(H, (R.lavaball, R.twoface, R.lavaball), range(3)):
        K.tube("hg", [(0, 0, 0), (0, 0, -1.10)], .006, R.GOLD(), h)
        e = R.ball((0, 0, -1.28), .19, f, name="hb%d" % i, seg_=90, glow=.8)
        e.parent = h
        BL.append(e)

    def anim(t, lt, u):
        U.rotation_euler.z = -t * .05
        for i, h in enumerate(H):
            g = max(0, lt - .25 - .35 * (2 - i))
            h.rotation_euler.y = .35 * math.exp(-.8 * g) * math.sin(g * 4) * (g > 0)
            BL[i].rotation_euler.z = lt
        x = lerp(.75, .20, ease(u))
        z.location = (x, .45, 0)
        hands(z, ((.36, -.36, 1.38, .1, .3), (-.34, -.10, 1.0, .1, .5)), ((-.05, -.42, 1.42, .1, .3), (-.36, -.10, 1.0, .1, .5)), ease(u))
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=-.35, blink=lt - .7)
        S3.wear(z)
        cam((lerp(.6, -.5, ease(u)), lerp(-2.5, -2.2, u), lerp(1.25, 1.4, u)), (.0, .3, 1.42), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_side(S, T):
    """But I know a sky that rains sideways. The cobalt ball on its thread, quite close, and across its face white scratches race from left to right; his eye behind it."""
    U, L = dome(4, False)
    B = R.ball((-.28, -.35, 1.45), .42, R.cobalt, name="cb", glow=1.0, seg_=240, air=(.08, .42, .58))
    K.tube("cb", [(-.28, -.35, 1.85), (-.28, -.35, 4.2)], .008, R.GOLD())
    H = R.Shards(160, ((-1.6, 1.6), (-1.0, -.72), (1.05, 1.9)), (.75, .97, .98), 1.4, (.03, .07), 4, "sds", .9, .07)
    z = R.ziad((.72, .05, 0), -.3)

    def anim(t, lt, u):
        U.rotation_euler.z = t * .05
        B.rotation_euler.z = lt * .8
        H.set(t, 6, (-1, 0, -.05), ease(seg(lt, .5, .8)))
        hands(z, HANG, ((.38, -.12, 1.02, .2, .5), (-.36, -.48, 1.36, .3, .3)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=-.35, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.7, -2.4, u), lerp(1.3, 1.5, u)), (.18, -.1, 1.45), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Sideways rain?! Where? Burghi lies in the air on his side, umbrella stretched out ahead like a shield, and tries it."""
    U, L = dome(5, lampx=-1.45)
    b = R.burghi()
    X = R.Um(4)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .1, .5))
        a = 1.25 * k
        b.location, b.rotation_euler = (-.45 + .5 * k, .1, .05 + .55 * k + .04 * math.sin(lt * 5)), (0, a, .15)
        C.act(t, s, look=(.4, .2), wide=.9, brow=-.5, tilt=-.35 * k, arms=(2.0, 2.0), blink=lt - .9)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        X.E.location, X.E.rotation_euler = p, (0, lerp(.1, 1.5, k), 0)
        cam((lerp(.4, -.3, u), lerp(-2.8, -3.1, u), lerp(1.2, 1.4, u)), (.15, 0, 1.05), 22, roll=lerp(-.05, .12, ease(u)))
        return {}
    return anim


def s_blue(S, T):
    """On a blue planet, very far. The camera climbs along a golden thread through the map, past world after world, to the blue one at the very rim."""
    K.world((.004, .012, .016), 1)
    R.space(.8)
    q = random.Random(4)
    P = [(0, -2, 1.3), (1.5, 6, 2.2), (-1.5, 14, 3.0), (.5, 24, 4.2)]
    K.tube("th", P, .02, K.pbr("mst", (1, .78, .30), .4, emit=(1, .70, .22), es=2.2))
    R.ball((2.6, 5, 1.4), .8, R.twoface, name="p1")
    R.ball((-3.0, 11, 3.6), 1.1, R.lavaball, name="p2")
    R.ball((3.6, 16, 5.0), .7, lambda c: (*TB.mix((.70, .42, .12), (.95, .72, .34), seg(math.sin(c.z * 14), -1, 1)), .3), name="p3")
    B = R.ball((.5, 26, 4.2), 1.7, R.cobalt, name="p4", air=(.08, .42, .58), glow=1.)
    U = R.Um(0, name="fly")

    def anim(t, lt, u):
        k = ease(u)
        B.rotation_euler.z = lt * .3
        p = W.line(P, np.array([min(1, .10 + .75 * k)]))[0]
        U.E.location, U.E.rotation_euler = tuple(p + (.0, .0, .02)), (-.8, .3 * math.sin(lt * 3), lt * 3)
        c = W.line(P, np.array([.75 * k]))[0]
        cam((c[0] + .5, c[1] - 1.8, c[2] + .7), tuple(p * (1 - k) + np.array((.5, 26, 4.2)) * k), lerp(22, 40, k), roll=lerp(.12, -.08, k))
        return {}
    return anim


def s_beach(S, T):
    """Blue? Then there is a sea and a beach! In a blink he sits in a deck chair under the lamp, sun glasses, feet in a tin tub, a tiny umbrella in a glass."""
    dome(7)
    b = R.burghi()
    H = bpy.data.objects["b_head"]
    bk = K.pbr("sgl", (.01, .015, .015), .05, coat=1.)
    GL = K.empty("gl", (0, -.30, .27), H)
    for s in (-1, 1):
        K.prim("cylinder", "gl", bk, GL, loc=(s * .125, 0, 0), rot=(PI / 2, 0, 0), radius=.112, depth=.03, vertices=50, bevel=.01)
    K.tube("gl", [(-.05, 0, .03), (0, -.01, .045), (.05, 0, .03)], .014, bk, GL)
    w = R.WOOD()
    for s in (-1, 1):
        K.tube("dc", [(s * .36, -.55, .06), (s * .36, .55, 1.25)], .024, w)
        K.tube("dc", [(s * .33, .55, .02), (s * .33, -.55, .72)], .024, w)
    n = 16
    v = [(x, lerp(-.50, .52, j / n), .72 - .42 * math.sin(PI * min(1, j / n * 1.15)) + .50 * (j / n) ** 2) for j in range(n + 1) for x in np.linspace(-.34, .34, 9)]
    o = K.mesh("dc", v, [(j * 9 + i, j * 9 + i + 1, (j + 1) * 9 + i + 1, (j + 1) * 9 + i) for j in range(n) for i in range(8)], R.cloth(R.TEAL))
    o.data.materials.append(R.cloth(R.CREAM))
    o.data.polygons.foreach_set("material_index", [i % 2 for j in range(n) for i in range(8)])
    V.lathe("tub", [(0, .02), (.34, .02), (.42, .26), (.44, .27), (.41, .25), (.40, .19), (0, .19)], mat := K.pbr("tin", (.52, .53, .50), .3, 1.), K.empty("tb", (0, -.95, 0)), n=60)
    K.prim("cylinder", "tub", K.pbr("wtr", (.01, .20, .20), .03, coat=1., bump=.1, bscale=9), None, loc=(0, -.95, .20), radius=.395, depth=.01, vertices=60)
    CU = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.05, 0), (.012, .02), (.012, .10), (.06, .16), (.075, .24)], K.pbr("gls", (.8, .95, .9), .03, coat=1., alpha=.3), CU, n=40)
    K.prim("cylinder", "cu", K.pbr("jui", (.98, .42, .03), .1, coat=1., emit=(1, .3, .01), es=.2), CU, loc=(0, 0, .185), radius=.058, depth=.07, vertices=40)
    R.Um(1, .12, .16, CU, (.02, 0, .17), (.2, .35, 0), name="mini", crook=False)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        b.location, b.rotation_euler = (0, -.02, .32), (-.42, 0, .02 * math.sin(lt * 3))
        C.act(t, s, look=(0, 0), wide=0, brow=1., tilt=.08 * math.sin(lt * 4), nod=.22, arms=(1.0, 1.9), blink=9)
        GL.location.z = lerp(.60, .27, ease(seg(lt, .15, .32)))
        GL.rotation_euler.x = .9 * (1 - ease(seg(lt, .15, .32)))
        R.hold(b, CU, 1, (0, -.03, -.03), (.1, 0, 0))
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.1, -2.9, u), lerp(1.2, 1.45, u)), (0, -.3, lerp(.95, 1.05, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_nosea(S, T):
    """There is no sea at all. Ziad holds the blue ball in his palm and blows: it is haze, blue dust that flies off his hand; nothing wet beneath."""
    dome(8)
    z = R.ziad((0, .1, 0), .1)
    B = R.ball((0, 0, 0), .17, R.cobalt, name="hb", seg_=120, glow=.9, air=(.08, .42, .58))
    D = W.Dots(420, (.10, .50, .70), 1.0, "hz")
    q = np.random.default_rng(3)
    N = q.normal(0, 1, (420, 3))
    N /= np.linalg.norm(N, axis=1)[:, None]
    V_ = q.normal(0, 1, (420, 3)) * (.25, .15, .2) + (.75, -.35, .15)
    T0 = q.uniform(0, .8, 420)
    d = T.we(6) - T.w(6) + .4

    def anim(t, lt, u):
        hands(z, HANG, ((.46, -.36, 1.06, 1., .9), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z") + .3 * seg(lt, d * .6, d * .7), yaw=.15, pitch=.10, blink=lt - .8)
        S3.wear(z)
        bpy.context.view_layer.update()
        c = z.matrix_world @ Vector((.46, -.44, 1.30))
        B.location = c
        B.rotation_euler.z = lt
        g = np.clip(lt - d * .45 - T0, 0, None)
        P = np.array(c) + N * .18 + V_ * (g + .6 * g * g)[:, None]
        D.set(P, np.where(g > 0, .0085 * np.exp(-.4 * g), .004))
        cam((lerp(.7, -.35, ease(u)), lerp(-2.4, -2.1, u), lerp(1.5, 1.6, u)), (.18, -.1, 1.40), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_all(S, T):
    """I will take all the umbrellas with me! A hill of umbrellas on two claws and a wheel comes rolling at us, wobbles, rains crooks; under it only his eyes."""
    R.light("evening", -1)
    R.sand("evening", 1)
    R.Stall((0, 3.2, 0), 0, 9)
    b = R.burghi()
    E = K.empty("pile", (0, 0, 0))
    q = random.Random(4)
    PL = R.many([(q.gauss(0, .30), q.gauss(.05, .16), 1.10 + .030 * i ** .92, PI / 2 + q.uniform(-.2, .2), q.uniform(-.3, .3), q.uniform(-.9, .9) + PI / 2 * (i % 2) * .4 + PI / 2, .95) for i in range(46)], 0., .62, E)
    base = [(o.location.copy(), o.rotation_euler.copy()) for o in PL]
    d = T.we(7) - T.w(7) + .5

    def anim(t, lt, u):
        s = T.amp(t, "B")
        y = lerp(1.6, -1.0, ease(seg(lt, 0, d * .8)))
        w = .10 * math.sin(lt * 5)
        place(b, .25 * math.sin(lt * 2.6), y, .03 * abs(math.sin(lt * 9)), .1 * math.sin(lt * 3))
        C.act(t, s, look=(.4 * math.sin(lt * 4), .2), wide=.7, brow=-.6, tilt=w, arms=(1.8, 1.8), blink=lt - 1.2)
        E.location, E.rotation_euler = (b.location.x, y - .30, .08 + b.location.z), (0, w * 1.2, 0)
        for i, (o, (p, r)) in enumerate(zip(PL, base)):
            a = d * .45 + .16 * (45 - i)
            g = max(0, lt - a)
            o.location = (p.x + g * .8 * (1 if i % 2 else -1), p.y - .3 * g, p.z - 3.2 * g * g)
            o.rotation_euler = (r.x + g * 3, r.y, r.z + g * 5)
        cam((lerp(-1.1, .5, ease(u)), lerp(-3.9, -4.1, u), lerp(.9, 1.3, u)), (0, 0, 1.45), 21, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_strong(S, T):
    """Take your strongest one. The last light: Ziad draws one umbrella out of the sand like a sword, opens it once, hard, and its shadow covers the dune."""
    R.light("evening", 1)
    R.sand("evening", 2)
    z = R.ziad((0, 0, 0), .15)
    U = R.Um(1)
    b = R.burghi()
    d = T.we(8) - T.w(8) + .8
    R.many([(-2.2 + 1.3 * i, 1.7 + .5 * (i % 2), .55, PI + .2 * math.sin(i * 3), .2 * math.cos(i), i, 1.) for i in range(4)], 0.)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .7))
        a = ease(seg(lt, d * .55, d * .55 + .16))
        hands(z, ((.34, -.32, 1.02, .8, .6), (-.36, -.10, 1.0, .2, .5)), ((.38, -.30, 1.50, .9, .6), (-.38, -.10, 1.0, .2, .5)), k)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(.2, -.25, k), pitch=-.05, blink=lt - .9)
        S3.wear(z)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((.38, -.36, lerp(1.02, 1.50, k)))
        U.set(a)
        U.E.location, U.E.rotation_euler = p, (0, .10 + .04 * math.sin(lt * 4), lt * .6)
        place(b, -.95, -.10, 0, .6)
        C.act(t, 0, look=(.7, .6), wide=.5 + .5 * a, brow=.5, nod=-.12, yaw=.3, arms=(1.2, 1.4 + .8 * a), blink=lt - 1.3)
        cam((lerp(-.9, .5, ease(u)), lerp(-3.4, -4.0, u), lerp(1.0, .85, u)), (-.12, 0, lerp(1.35, 1.5, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim
