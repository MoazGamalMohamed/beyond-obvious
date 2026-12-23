"""FILM 14, scene 14: the quiet giant. Lake Kivu.

Lines: 0 B and are there other lakes like her? | 1 Z one, a very big one, its name is Kivu | 2 Z in it are about three hundred cubic kilometres of this gas | 3 B three hundred?! and here it was one! | 4 Z but it is stable today, and the scientists watch it |
5 B and what do they do with all this gas? | 6 Z in it is another gas that burns; they take it out and make electricity of it | 7 B a bomb that lights the lamps! | 8 Z what frightens us when we don't know it may serve us when we understand it | 9 B I will write this on my helmet!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 2, "Nature 2021"), (4, 4, "Nature 2021"), (6, 6, "Nature 2021")]
KIV = (.004, .10, .10)
NIGHTW = dict(moon=(12, 19), k=1.5)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sniff)), dict(t0=w(1) - .3, f=live(s_kivu)), dict(t0=w(2) - .3, f=live(s_cubes)), dict(t0=w(3) - .3, f=live(s_one)), dict(t0=w(4) - .3, f=live(s_calm)), dict(t0=w(5) - .3, f=live(s_pot)),
            dict(t0=w(6) - .3, f=live(s_platform)), dict(t0=w(7) - .3, f=live(s_city)), dict(t0=w(8) - .3, f=live(s_wise)), dict(t0=w(9) - .3, f=live(s_helmet))]


def lantern(loc, s=1., power=6):
    """A fishing lamp on a pole."""
    E = K.empty("lnt", loc)
    E.scale = (s,) * 3
    K.prim("cylinder", "ln", L.STEEL(), E, loc=(0, 0, .02), radius=.07, depth=.04, vertices=24)
    K.prim("uv_sphere", "ln", K.pbr("lng", (1, .74, .30), .3, emit=(1, .56, .14), es=5.), E, loc=(0, 0, .11), scale=(.055, .055, .075), segments=24, ring_count=16)
    K.prim("cone", "ln", L.STEEL(), E, loc=(0, 0, .22), radius1=.085, radius2=.02, depth=.06, vertices=24)
    if power:
        l = K.light("POINT", (0, -.14, .10), power, (1, .56, .18), .06, None, E)
        l.visible_glossy = False
    return E


def s_sniff(S, T):
    """And are there other lakes like her? He has become careful: in front of him three rain puddles, each already fenced in with small flags; he creeps on tiptoe round the last one and holds a magnifying glass over it."""
    W_ = L.Country("day", None, h=lambda x, y: .10 * K.fbm(x * .7, y * .7, 2., 3) + .09 * max(0, y - 3) ** 1.5, clear=((-2.6, 2.6), (-9, 4)), grass=900, trees=24, k=1.05)
    pm = K.pbr("pud", (.01, .20, .17), .04, coat=.4)
    fs = []
    for i, (x, y, r) in enumerate(((.62, .15, .40), (-1.35, 1.0, .34), (1.7, 1.7, .36))):
        o = K.prim("uv_sphere", "pud", pm, None, loc=(x, y, W_.h(x, y) + .012), scale=(r * 1.25, r * .8, .030), segments=60, ring_count=20)
        P = [(x + 1.5 * r * math.cos(a), y + 1.15 * r * math.sin(a), W_.h(x + 1.5 * r * math.cos(a), y + 1.15 * r * math.sin(a))) for a in np.linspace(0, 2 * PI, 7)]
        fs.append(L.flags(P, h=.24, n=3))
    b = L.burghi()
    MG = K.empty("mgl", (0, 0, 0))
    K.prim("torus", "mgl", L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20), MG, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.014, major_segments=50)
    K.prim("uv_sphere", "mgl", L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.16), MG, scale=(.125, .02, .125), segments=40, ring_count=24).visible_shadow = False
    K.prim("cylinder", "mgl", L.WOOD(), MG, loc=(0, 0, -.23), radius=.018, depth=.22, vertices=20)

    def anim(t, lt, u):
        W_.grass.set(t)
        for f in fs:
            if callable(f):
                f(t)
        st = abs(math.sin(lt * 5)) * (1 - seg(u, .5, .6))
        x = lerp(-.75, -.12, ease(seg(u, .0, .55)))
        k = ease(seg(u, .5, .66))
        h = W_.h(x, .1)
        bu(T, t, lt, b, x, .10, lerp(.95, .75, k), z=h + .05 * st, look=(.35, -.45), wide=.7, brow=.5, nod=.20 * k, tilt=.06 * math.sin(lt * 5) * (1 - k), arms=(1.0, 1.62), blink=lt - 1.1)
        L.visor(0)
        G.hold(b, MG, 1, (.02, -.05, .30), (.35, 0, .2))
        cam((lerp(1.5, .5, u), lerp(-3.3, -2.7, u), h + lerp(1.5, 1.7, u)), (lerp(-.2, .12, u), .1, h + lerp(.85, .95, u)), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_kivu(S, T):
    """One, a very big one, its name is Kivu. Night over a lake without end; hundreds of fishing boats, each with its lamp, a second starry sky on the water; behind it a volcano with a red glow."""
    W_ = L.Country("night", KIV, c=(0, 30), r=(44, 27), size=(130, 80), y0=-9, far=66, grass=900, trees=16, bush=14, clear=((-5, 5), (-9, 3)), moon=(17, 24), k=1.3, amp=.8)
    K.prim("cone", "vln", K.pbr("vln", (.012, .035, .028), 1.), None, loc=(-15, 60, 5), radius1=22, radius2=1.6, depth=13, vertices=70)
    K.prim("uv_sphere", "vgl", K.pbr("vgl", (.6, .09, .004), .6, emit=(1, .17, .004), es=.7), None, loc=(-15, 58.6, 11.6), scale=(1.5, .8, .5), segments=30, ring_count=20)
    q = random.Random(4)
    B0 = L.rowboat((0, 6, -.02), .3, 1.)
    lt0 = lantern((1.0, 6.3, .55), 1.5, 26)
    BT = [(B0, lt0, 0)]
    for i in range(46):
        x, y = q.uniform(-15, 15), 7 + 26 * q.random() ** 1.1
        if abs(x) < 1.6 and y < 9:
            continue
        e = L.copy(B0, (x, y, -.02), 1., q.uniform(-1.2, 1.2))
        l = L.copy(lt0, (x + .6, y, .55), 1.5, 0)
        BT.append((e, l, i))
    n = 420
    D = W.Dots(n, (1, .60, .18), 5., "lmp")
    qq = np.random.default_rng(3)
    y = qq.uniform(24, 52, n)
    D.set(np.stack([qq.uniform(-.75, .75, n) * y, y, np.full(n, .5)], 1), .0016 * y)

    def anim(t, lt, u):
        W_.wave(t=t * .8)
        W_.grass.set(t)
        for e, l, i in BT:
            s = .03 * math.sin(t * 1.3 + i)
            e.location.z, l.location.z = -.02 + s, .55 + s
        cam((lerp(-2.5, 2.0, ease(u)), lerp(-3.5, 1.4, ease(u)), lerp(4.2, 2.6, ease(u))), (lerp(-1.5, -1., u), 20, lerp(2.8, 3.2, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


CB = .52


def cubes(n, name="gcb"):
    m = K.pbr(name, (.95, .40, .03), .2, coat=.6, emit=(1, .34, .01), es=.16)
    e = L.mat("gce", (.95, .50, .04), .3, .6)
    o0 = Q.box((0, 0, 0), (CB * .44,) * 3, m, None, bev=.03)
    o0.visible_shadow = False
    O = [o0]
    for i in range(1, n):
        o = o0.copy()
        bpy.context.scene.collection.objects.link(o)
        O.append(o)
    return O


def s_cubes(S, T):
    """In it are about three hundred cubic kilometres of this gas. Out of the dark water of the night lake rise golden cubes, one for every cubic kilometre: ten, a hundred, three hundred; a glowing city block that lights the whole shore."""
    W_ = L.Country("night", KIV, c=(0, 16), r=(22, 14), size=(90, 60), grass=700, trees=22, bush=18, clear=((-5, 5), (-9, 2.5)), moon=(13, 18), k=1.3, amp=1.)
    O = cubes(300)
    P = [((i % 10 - 4.5) * CB, 12 + (i // 60) * 0 + ((i // 10) % 6 - 2.5) * CB, .28 + (i // 60) * CB) for i in range(300)]
    LI = K.light("AREA", (0, 6.6, 1.6), 10, (1, .56, .16), 4., (0, 0, .6))
    LI.visible_glossy = False
    b = L.burghi()
    b.location = (-1.0, 1.2, W_.h(-1.0, 1.2))

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = 310 * ease(seg(u, .04, .80))
        for i, (o, p) in enumerate(zip(O, P)):
            e = ease(seg(k - i, 0, 10))
            o.location = (p[0], p[1], p[2] - 3.6 * (1 - e) - .02 * math.sin(t * 1.4 + p[0]))
            o.hide_render = e <= 0
        LI.data.energy = 10 + 170 * seg(u, .04, .8)
        bu(T, t, lt, b, -1.05, 1.1, 2.75, z=W_.h(-1.05, 1.1), look=(0, .4), wide=.8, brow=.6, nod=-.18 * seg(u, .3, .8), arms=(1., 1.), blink=9)
        L.visor(0)
        cam((lerp(2.4, -1.6, ease(u)), lerp(-3.8, -5.0, u), lerp(1.7, 2.2, u)), (0, 12, lerp(1.1, 1.8, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_one(S, T):
    """Three hundred?! And here it was one! He stands before the glowing wall that fills the picture, one single small cube in his claw; looks up at the wall, looks at his cube, looks at us."""
    W_ = L.Country("night", None, h=lambda x, y: .04 * K.fbm(x * .7, y * .7, 2., 3), clear=((-9, 9), (-9, 9)), grass=700, trees=6, k=1.4, moon=(20, 26))
    O = cubes(151)
    q = random.Random(2)
    for i, o in enumerate(O[1:]):
        a, r = i % 15, i // 15
        o.location, o.scale = ((a - 7) * .80, 2.6 + .35 * math.cos((a - 7) * .35) * 0 + q.uniform(-.06, .06), .38 + .80 * r), (CB * .44 * 1.5,) * 3
    b = L.burghi()
    c = O[0]
    c.scale = (.105,) * 3
    LI = K.light("AREA", (0, 2.0, 2.2), 70, (1, .56, .16), 3.4, (0, -1, 1))
    LI.visible_glossy = False
    K.light("AREA", (-1.8, -3.2, 2.2), 90, (.45, 1, .72), 1.8, (0, 0, 1)).visible_glossy = False
    CL = K.light("POINT", (0, 0, 0), 5, (1, .56, .16), .1)
    CL.visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        a = 1 - ease(seg(u, .36, .48))
        d = ease(seg(u, .70, .80))
        bu(T, t, lt, b, -.15, .15, lerp(.25, 2.3, a), z=W_.h(-.15, .15), look=(.45 * (1 - d), lerp(-.35, .7, a) * (1 - d)), wide=.9, brow=.8, nod=-.25 * a + .06 * (1 - a) * (1 - d), arms=(1.0 + 1.4 * a, 1.62), blink=lt - 1.9)
        L.visor(0)
        G.hold(b, c, 1, (0, -.04, .16), (0, 0, lt * .8))
        p = c.location
        CL.location = p + Vector((0, -.18, .10))
        cam((lerp(1.3, -.4, u), lerp(-3.7, -2.7, ease(u)), W_.h(0, 0) + lerp(.7, 1.3, u)), (.05, 0, W_.h(0, 0) + lerp(1.45, 1.12, ease(u))), 29, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_calm(S, T):
    """But it is stable today, and the scientists watch it. Above, a white boat with the man in the straw hat and a lamp; under the surface dark even layers like a cake, not one bubble; the measuring line hangs through all of them, its lights are all green."""
    from f1406_inside import Sleeper
    L.under(k=.8, far=90)
    H_.gradient((0, 20, -24), (110, 40), [(0, (.001, .006, .006)), (.35, (.004, .045, .038)), (.58, (.012, .15, .12)), (.62, (.02, .20, .16)), (.66, (.006, .06, .06)), (1, (.003, .020, .030))], 1.)
    BO = L.rowboat((0, 0, 0), 0, 1.1)
    F = L.scientist((-.30, .12, .12), 0, 1.)
    lantern((1.05, 0, .52), 1.4, 30)
    K.light("AREA", (-1.5, -3.4, 2.6), 130, (.6, 1, .75), 1.6, (0, 0, .6)).visible_glossy = False
    LY = []
    for i in range(7):
        m = K.pbr("lay%d" % i, tuple(lerp(a, b, i / 6) for a, b in zip((.05, .60, .46), (.30, .20, .03))), .2, alpha=.55, emit=tuple(lerp(a, b, i / 6) for a, b in zip((.06, .8, .6), (1, .45, .03))), es=.03 + .015 * i)
        o = K.prim("cylinder", "lay", m, None, loc=(0, 2.0, -.75 - 1.05 * i), radius=2.3, depth=.10, vertices=90)
        o.visible_shadow = False
        LY.append(o)
    K.tube("lin", [(.42, -.55, .7), (.42, -.58, .2), (.42, -.58, -8)], .010, L.ROPE())
    GL = []
    for i in range(7):
        m = K.pbr("gl%d" % i, (.2, .8, .2), .5, emit=(.30, 1, .22), es=.1)
        K.prim("uv_sphere", "gl", m, None, loc=(.42, -.58, -.75 - 1.05 * i), radius=.085, segments=26, ring_count=18)
        GL.append(m)
    q = random.Random(4)
    SL = [Sleeper((q.uniform(-1.9, 1.9), 1.0 + 1.4 * q.random(), -7.75 + .5 * q.random()), q.uniform(.20, .32), i) for i in range(22)]

    def anim(t, lt, u):
        s = .02 * math.sin(lt * 1.5)
        BO.location.z = s
        F.pose(t, look=(.4, -.6), brow=-.1, yaw=.2, nod=.20, lean=.08, blink=lt - 1.2, a=(.42, -.42, .66), b=(.12, -.46, .62))
        for i, m in enumerate(GL):
            k = seg(u, .06 + .11 * i, .11 + .11 * i)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .05 + 3. * k
        for i, o in enumerate(LY):
            o.location.z = -.75 - 1.05 * i + .015 * math.sin(lt * .9 + i)
        for v in SL:
            v.set(t * .4)
        z = lerp(.45, -6.6, ease(seg(u, .16, .96)))
        cam((lerp(1.5, -1.0, u), lerp(-4.0, -6.2, u), z + .55), (.15, 0, z), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pot(S, T):
    """And what do they do with all this gas? In a row boat between the lamps he turns his empty cooking pot over and catches three bubbles from the water in it; looks under the rim; one slips out past his nose."""
    W_ = L.Country("night", KIV, c=(0, 12), r=(22, 14), size=(90, 60), grass=0, trees=20, bush=20, clear=((-9, 9), (-9, 2)), moon=(12, 18), k=1.5, amp=.9, h=lambda x, y: -1.2 + 2.2 * max(0, y - 13) ** 1.1 * .18)
    BO = L.rowboat((0, .9, .02), .12, 1.25)
    b, z = L.burghi(), L.ziad((.78, 1.0, .10), -.35)
    lantern((-1.05, .85, .62), 1.5, 34)
    K.light("AREA", (1.5, -3.2, 2.4), 120, (.5, 1, .74), 1.8, (0, 1, .8)).visible_glossy = False
    q = random.Random(3)
    F_ = []
    for i in range(16):
        F_.append((L.copy(BO, (q.uniform(-9, 9), 5 + 9 * q.random(), 0), .9, q.uniform(-1, 1)), i))
        lantern((F_[-1][0].location.x, F_[-1][0].location.y, .5), 1.5, 0)
    PT = K.empty("pot", (0, 0, 0))
    V.lathe("pt", [(0, .20), (.16, .19), (.20, .15), (.21, 0), (.225, 0), (.215, .16), (.17, .21), (0, .22)], L.mat("cop", (.62, .24, .07), .3, .9, bump=.25, bscale=18), PT, n=60)
    gm = K.pbr("gbb", (1, .70, .25), .05, coat=1., alpha=.5, emit=(1, .50, .08), es=.6)
    BB = [K.prim("uv_sphere", "gbb", gm, None, radius=r, segments=36, ring_count=24) for r in (.075, .06, .085)]

    def anim(t, lt, u):
        W_.wave(t=t)
        s = .02 * math.sin(lt * 1.4)
        BO.location.z = .02 + s
        BO.rotation_euler.x = .03 * math.sin(lt * 1.1)
        k = ease(seg(u, .55, .70))
        bu(T, t, lt, b, -.18, .75, .35, z=.10 + s, look=(.55, lerp(-.35, .15 + .6 * seg(u, .72, 1), k)), wide=.5 + .4 * k, brow=.6, nod=.12 * (1 - k), arms=(1.0, 1.62 + .1 * k), blink=lt - 1.)
        L.visor(0)
        z.location.z = .10 + s
        zi(T, t, z, (.32, -.30, 1.05, -.9, .4), None, .7, brows=.3, yaw=.25, pitch=.08, blink=lt - 1.6)
        PT.location, PT.rotation_euler = (.33, .12, .98 + .12 * k), (.25 * k, .10 * math.sin(lt * 2) - .30 * k, 0)
        for i, o in enumerate(BB):
            f = seg(u, .04 + .15 * i, .28 + .15 * i)
            z1 = 1.05 + .12 * k
            e = seg(u, .70, 1.) if i == 1 else 0
            o.location = (.33 + (.06 * (i - 1)) * f + .05 * math.sin(lt * 5 + i) * (1 - f) - .20 * e, .10 - .16 * e, lerp(.02, z1, f) + 1.0 * e)
            o.hide_render = f <= 0
        cam((lerp(1.2, -.3, u), lerp(-2.6, -2.2, u), lerp(1.25, 1.5, u)), (.12, .7, lerp(1.0, 1.24, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_platform(S, T):
    """In it is another gas that burns; they take it out and make electricity of it. A platform as big as a house stands lit on the night lake; from the depth glass pipes with golden bubbles climb to it, a small calm flame burns on its mast; a cable with running lights goes to the shore."""
    W_ = L.Country("night", KIV, c=(0, 20), r=(26, 17), size=(100, 66), grass=700, trees=20, bush=18, clear=((-5, 5), (-9, 2.5)), moon=(-15, 19), k=1.35, amp=1.)
    E = K.empty("plt", (0, 11, 0))
    yl, st = L.mat("pyl", (.90, .48, .03), .4, coat=.4), L.STEEL()
    cr = L.CREAM()
    for x in (-2.2, 0, 2.2):
        for y in (-1.2, 1.2):
            K.prim("cylinder", "pf", yl, E, loc=(x, y, .10), radius=.42, depth=1.0, vertices=40, bevel=.05)
    Q.box((0, 0, .72), (2.9, 1.8, .09), st, E, bev=.03)
    Q.box((-1.7, .3, 1.35), (.75, .85, .55), cr, E, bev=.05)
    Q.box((-1.7, .3, 2.25), (.55, .65, .33), yl, E, bev=.05)
    wn = K.pbr("pwn", (1, .7, .3), .4, emit=(1, .52, .14), es=2.4)
    for i in range(3):
        Q.box((-2.15 + .45 * i, -.56, 1.42), (.13, .02, .15), wn, E, bev=.005)
    Q.box((-1.7, -.36, 2.28), (.36, .02, .13), wn, E, bev=.005)
    for i, x in enumerate((-.25, .55, 1.35)):
        K.prim("cylinder", "pf", (cr, yl, cr)[i], E, loc=(x, .25, 1.75), radius=.30, depth=1.9, vertices=44, bevel=.08)
        for k in range(3):
            K.prim("torus", "pf", st, E, loc=(x, .25, 1.1 + .6 * k), major_radius=.31, minor_radius=.022, major_segments=44)
        K.tube("pf", [(x, .25, 2.68), (x, .25, 2.95), (x + .4, .25, 2.95), (x + .8, .25, 2.6)], .055, st, E)
    for s in (-1, 1):
        K.tube("pf", [(2.4 + .16 * s, 0, .8), (2.4 + .05 * s, 0, 4.4)], .03, yl, E)
    for i in range(7):
        K.tube("pf", [(2.26 + .018 * i, 0, 1. + .5 * i), (2.54 - .018 * i, 0, 1.25 + .5 * i)], .018, yl, E)
    fl = [K.prim("cone", "flm", K.pbr("flm", (1, .5, .08), .6, emit=(1, .34, .02), es=4., alpha=.85), E, loc=(2.4 + .05 * math.cos(i * 2.1), .05 * math.sin(i * 2.1), 4.72), radius1=.10, radius2=.006, depth=.62, vertices=24) for i in range(4)]
    LF = K.light("POINT", (2.4, -.4, 4.8), 60, (1, .48, .12), .2, None, E)
    LF.visible_glossy = False
    for x, z in ((-1.2, 1.9), (1.0, 2.4), (.2, .95)):
        K.light("POINT", (x, -1.7, z), 60, (1, .62, .24), .2, None, E).visible_glossy = False
    P = [(2.8, 10.4, .8), (4.6, 7.5, .55), (3.6, 3.8, .9), (2.4, 1.4, W_.h(2.4, 1.4) + .9), (1.3, -1.2, W_.h(1.3, -1.2) + 1.0), (-2.5, -4.8, 2.6)]
    q = np.linspace(0, 1, 60)
    PP = np.array(W.line(P, q))
    for i in range(3):
        PP[1:-1] = (PP[:-2] + PP[1:-1] * 2 + PP[2:]) / 4
    K.tube("cbl", [tuple(p) for p in PP[::3]], .040, L.mat("cbl", (.02, .035, .03), .5))
    K.prim("cylinder", "cbp", L.WOOD(), None, loc=(2.4, 1.4, W_.h(2.4, 1.4) + .40), radius=.05, depth=1.1, vertices=20)
    D = W.Dots(26, (1, .74, .22), 6., "rnl")
    n = 260
    G_ = W.Dots(n, (1, .64, .16), 3., "gsb")
    qq = np.random.default_rng(3)
    ga, gp, gx = qq.uniform(0, 6.3, n), qq.uniform(0, 1, n), qq.integers(0, 3, n)
    for i in range(3):
        K.prim("cylinder", "gpp", L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.14), E, loc=(-.25 + .8 * i, -1.5, .9), radius=.14, depth=2.2, vertices=30).visible_shadow = False

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        for i, o in enumerate(fl):
            o.scale = (1, 1, .8 + .5 * math.sin(t * (8 + i) + i * 2) ** 2)
            o.rotation_euler = (.12 * math.sin(t * 6 + i), .12 * math.cos(t * 5 + i), 0)
        s = (np.arange(26) / 26 + lt * .16) % 1
        X = np.array(W.line([tuple(p) for p in PP], s))
        D.set(X + np.array((0, 0, .05)), .062 * seg(u, .30, .45) * np.ones(26) + 1e-5)
        h = (gp + lt * .55) % 1
        G_.set(np.stack([-.25 + .8 * gx + .08 * np.cos(ga + lt * 3), 11 - 1.5 + .08 * np.sin(ga + lt * 3), -.2 + 2.2 * h], 1), .030)
        cam((lerp(-3.2, 2.6, ease(u)), lerp(-1.2, -3.4, u), lerp(1.6, 2.5, u)), (lerp(.0, .5, u), 11, lerp(1.9, 1.5, u)), lerp(33, 27, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_city(S, T):
    """A bomb that lights the lamps! A dark hill of houses at the lake; he pulls a lever as big as himself, and street after street, window after window the town comes on, up to the top."""
    hf = lambda x, y: .05 * K.fbm(x * .7, y * .7, 2., 3) + 3.9 * seg(y, 4.5, 17) - .02 * abs(x) * seg(y, 4.5, 17)
    W_ = L.Country("night", None, h=hf, trees=0, bush=26, grass=700, clear=((-9, 9), (-9, 18)), moon=(-14, 21), k=1.2)
    q = random.Random(9)
    HS = []
    cs = [K.pbr("hs%d" % i, c, .85, bump=.3, bscale=9) for i, c in enumerate(((.42, .19, .06), (.55, .36, .14), (.10, .24, .17), (.36, .26, .10)))]
    rf = [K.pbr("rf%d" % i, c, .8, bump=.5, bscale=14) for i, c in enumerate(((.24, .07, .015), (.04, .13, .10)))]
    wm = [K.pbr("cw%d" % i, (1, .7, .3), .4, emit=(1, .50, .12), es=.0) for i in range(9)]
    for r in range(9):
        y = 5.0 + 1.35 * r
        for i in range(-5, 6):
            x = i * 1.45 + (.7 if r % 2 else 0) + q.uniform(-.15, .15)
            if abs(x) < .45 and r < 1:
                continue
            H = q.uniform(.7, 1.25)
            z0 = hf(x, y) - .1
            Q.box((x, y, z0 + H / 2), (.50, .42, H / 2), cs[q.randrange(4)], None, bev=.02)
            o = K.prim("cone", "rof", rf[q.randrange(2)], None, loc=(x, y, z0 + H + .17), rot=(0, 0, PI / 4), radius1=.80, radius2=.04, depth=.36, vertices=4)
            for k in range(2):
                for j in range(2 if H > 1 else 1):
                    if q.random() < .85:
                        Q.box((x - .22 + .44 * k, y - .43, z0 + .42 + .42 * j), (.085, .015, .11), wm[r], None, bev=.004)
    LI = [K.light("AREA", (0, 4.2 + 1.35 * r * 1.0, hf(0, 5 + 1.35 * r) + 1.3), 0, (1, .54, .18), 5., (0, 6 + 1.35 * r, hf(0, 6 + 1.35 * r))) for r in range(0, 9, 2)]
    for l in LI:
        l.visible_glossy = False
    b = L.burghi()
    LV = K.empty("lev", (.55, .15, W_.h(.55, .15) + .25))
    Q.box((.55, .15, W_.h(.55, .15) + .16), (.22, .16, .18), L.mat("pyl", (.90, .48, .03), .4, coat=.4), None, bev=.03)
    K.prim("cylinder", "lv", L.STEEL(), LV, loc=(0, 0, .45), radius=.028, depth=.9, vertices=20)
    K.prim("uv_sphere", "lv", L.ORNG(), LV, loc=(0, 0, .93), radius=.075, segments=30, ring_count=20)

    def anim(t, lt, u):
        W_.grass.set(t)
        a = ease(seg(u, .10, .26))
        LV.rotation_euler = (lerp(-.35, .95, a), 0, 0)
        for r in range(9):
            k = seg(u, .24 + .065 * r, .27 + .065 * r)
            wm[r].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.2 * k * (.6 + .4 * (math.sin(lt * 60) > 0) if 0 < k < 1 else 1)
        for i, l in enumerate(LI):
            l.data.energy = 150 * seg(u, .26 + .13 * i, .32 + .13 * i)
        j = seg(u, .45, .55)
        bu(T, t, lt, b, .10, .05, lerp(.9, 2.5, ease(seg(u, .28, .42))), z=W_.h(.1, 0) + .10 * abs(math.sin(lt * 6)) * j, look=(.3, .4), wide=.7, brow=.6, nod=-.15 * j, arms=(lerp(1.0, 2.7, j), lerp(lerp(2.1, 1.2, a), 2.7, j)), blink=9)
        L.visor(0)
        cam((lerp(1.7, -1.2, ease(u)), lerp(-3.4, -4.6, u), W_.h(0, 0) + lerp(1.3, 1.9, u)), (0, lerp(1, 6, u), lerp(1.2, 2.35, ease(u))), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_wise(S, T):
    """What frightens us when we don't know it may serve us when we understand it. Ziad on the shore, in his hand a plain light bulb with one golden bubble inside; he breathes on it, the bubble becomes light, it shows his face and wakes a ring of moths."""
    W_ = L.Country("night", KIV, c=(0, 13), r=(16, 10.5), grass=900, trees=22, clear=((-3, 3), (-9, 2.2)), moon=(8, 15), k=1.35)
    h0 = W_.h(0, 0)
    z = L.ziad((0, 0, h0), .10)
    E = K.empty("blb", (0, 0, 0))
    V.lathe("bb", [(0, .155), (.045, .147), (.078, .115), (.088, .07), (.070, .015), (.042, -.03), (.034, -.06), (0, -.06)], L.mat("bgl", (.95, .95, .80), .02, coat=1., alpha=.15), E, n=50).visible_shadow = False
    K.prim("cylinder", "bb", L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20), E, loc=(0, 0, -.095), radius=.036, depth=.08, vertices=30, bevel=.006)
    gm = K.pbr("bgb", (1, .66, .2), .3, emit=(1, .52, .10), es=.4)
    g = K.prim("uv_sphere", "gg", gm, E, loc=(0, 0, .07), radius=.034, segments=30, ring_count=20)
    LI = K.light("POINT", (0, 0, 0), 1, (1, .62, .24), .05)
    LI.visible_glossy = False
    MO = []
    for i in range(5):
        e = K.empty("mth", (0, 0, 0))
        w = [K.mesh("mw", [(0, -.022, 0), (s * .055, -.045, .004), (s * .062, .012, .004), (s * .02, .038, 0), (0, .02, 0)], [(0, 1, 2, 3, 4)], L.mat("mtw", (.80, .62, .28), .7, emit=(1, .7, .3), es=.10), e, False) for s in (-1, 1)]
        K.prim("uv_sphere", "mw", L.WOOD(), e, scale=(.008, .030, .008), segments=14, ring_count=10)
        MO.append((e, w, i * 1.26))

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .46, .60))
        zi(T, t, z, (.25, -.42, 1.40 + .012 * math.sin(lt * 1.6), -1.35, .3), None, ease(seg(lt, 0, .3)), brows=lerp(-.05, .35, k), yaw=lerp(.16, .06, k), pitch=.03, blink=lt - 2.1)
        p = Vector((.215, -.47, h0 + 1.555 + .012 * math.sin(lt * 1.6)))
        E.location, E.rotation_euler = p, (0, .06, lt * .5)
        g.scale = (lerp(1, 1.7, k) * (1 + .05 * math.sin(lt * 7)),) * 3
        gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = lerp(.35, 6., k)
        LI.location, LI.data.energy = p + Vector((-.03, -.12, .10)), lerp(1.0, 11, k)
        for e, w, a in MO:
            x = a + lt * 2.1
            r = lerp(1.4, .24, ease(seg(u, .55, .85))) + .03 * math.sin(lt * 3 + a)
            e.location = p + Vector((r * math.cos(x), r * .8 * math.sin(x), .08 + .10 * math.sin(lt * 2.3 + a * 2)))
            e.rotation_euler = (.2, 0, x + PI)
            for o, s in zip(w, (-1, 1)):
                o.rotation_euler.y = -s * (.4 + .8 * math.sin(lt * 34 + a))
        cam((lerp(1.0, -.25, ease(u)), lerp(-2.3, -1.65, ease(u)), h0 + lerp(1.35, 1.55, u)), (.08, 0, h0 + 1.52), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_helmet(S, T):
    """I will write this on my helmet! He has taken it off, it lies before him; with a brush he paints a small golden lamp on the shell; the tongue-eyes follow the brush; he puts it on: crooked, with paint on his cheek, very proud."""
    W_ = L.Country("night", KIV, c=(0, 13), r=(16, 10.5), grass=900, trees=22, clear=((-3, 3), (-9, 2.2)), moon=(-8, 15), k=1.45)
    h0 = W_.h(0, 0)
    b = L.burghi()
    HT = bpy.data.objects["lhat"]
    HD = HT.parent
    for o in bpy.data.objects["lvis"].children_recursive:                              # the visor is off, he paints
        o.hide_render = True
    K.prim("cylinder", "stp", L.WOOD(), None, loc=(.42, -.42, h0 + .24), radius=.30, depth=.50, vertices=44, bevel=.03)
    lantern((-.95, -.35, h0 + .02), 2., 30)
    pm = K.pbr("pnt", (.004, .07, .055), .35, coat=.6)
    ST = []
    a = [(.0 + .062 * math.sin(x), .062 * -math.cos(x)) for x in np.linspace(.45, 2 * PI - .45, 15)]
    L_ = [[(x, .02 + z) for x, z in [(-p, q) for p, q in a]], [(-.030, -.055), (.030, -.055)], [(-.026, -.075), (.026, -.075)]] + [[(.085 * math.sin(c), .02 + .085 * math.cos(c)), (.115 * math.sin(c), .02 + .115 * math.cos(c))] for c in (-1.5, -.75, 0, .75, 1.5)]
    top = lambda x, z: (.185 + 1.05 * x, 1.05 * z - .06, .012 + .355 * math.sqrt(max(0, 1 - ((.185 + 1.05 * x) / .405) ** 2 - ((1.05 * z - .06) / .36) ** 2)))
    for s in L_:
        ST.append(K.tube("pnt", [top(x, z) for x, z in s], .015, pm, HT))
    BR = K.empty("bru", (0, 0, 0))
    K.prim("cylinder", "bru", L.WOOD(), BR, loc=(0, 0, .18), radius=.011, depth=.26, vertices=16)
    K.prim("cone", "bru", pm, BR, loc=(0, 0, .03), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.06, vertices=20)
    CH = K.prim("uv_sphere", "pnt", pm, bpy.data.objects["b_head"], loc=(.27, -.245, .10), rot=(0, 0, .75), scale=(.035, .010, .018), segments=20, ring_count=12)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = seg(u, .02, .58)
        d = ease(seg(u, .64, .80))
        n = len(ST)
        for i, o in enumerate(ST):
            o.data.bevel_factor_end = max(.02, seg(k * n, i, i + 1))
            o.hide_render = k * n <= i
        if d < 1:
            HT.parent = None
            HT.location = (lerp(.42, -.30, d), lerp(-.42, .02, d), h0 + lerp(.50, 1.62, d) + .25 * math.sin(PI * d))
            HT.rotation_euler = (.75 * (1 - d), 0, .10 * math.sin(lt * 1.2))
        else:
            HT.parent = HD
            HT.location, HT.rotation_euler = (0, .0, .20), (.30, .16, 0)
        i = min(n - 1, int(k * n))
        s = L_[i]
        f = (k * n - i) * (len(s) - 1)
        j = min(len(s) - 2, int(f))
        x, z = [lerp(p, q, min(1, f - j)) for p, q in zip(s[j], s[j + 1])]
        q = Matrix.Translation((.42, -.42, h0 + .50)) @ Matrix.Rotation(.75, 4, "X") @ Vector(top(x, z))
        BR.location, BR.rotation_euler = q + Vector((0, -.02, 0)) + Vector((.3, -.1, .1)) * d, (.9, -.5, 0)
        CH.hide_render = u < .5
        bu(T, t, lt, b, -.30, .02, lerp(.75, .12, d), z=h0, look=(lerp(.5, 0, d), lerp(-.45, .1, d)), wide=.4 + .3 * d, brow=.4 + .3 * d, nod=.16 * (1 - d), tilt=.10 * d, arms=(lerp(1.0, 1.5, d), 1.62 + .06 * math.sin(lt * 11) * (1 - d)), blink=lt - 1.4)
        L.visor(0)
        cam((lerp(1.0, .0, ease(u)), lerp(-3.5, -2.4, ease(u)), h0 + lerp(1.75, 1.45, u)), (lerp(.10, -.22, ease(u)), -.1, h0 + lerp(.95, 1.28, ease(u))), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim
