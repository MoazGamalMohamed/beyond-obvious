"""FILM 11, scene 7: the end of the ice age. A mammoth, a wall of ice that melts, and one seed smaller than a peppercorn, on Burghi's nose.

Lines: 0 Z we go back to the end of the ice age | 1 B my God! an elephant that wears a carpet! | 2 Z this is a mammoth. And look at this seed | 3 B where is it? I see nothing! | 4 Z on your nose | 5 B this dot?! it is smaller than a peppercorn! | 6 Z it fell once. And sprouted once |
7 B and the mammoth stepped on it?! | 8 Z it passed beside it. And left. And she stayed | 9 B since when? | 10 Z perhaps for twelve thousand years. And perhaps much longer | 11 B there is no box for this age in my form!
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
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(10, 10, "eLife 2026")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_plain)), dict(t0=w(1) - .3, f=live(s_carpet)), dict(t0=w(2) - .3, f=live(s_mammoth)), dict(t0=w(3) - .3, f=live(s_where)), dict(t0=w(4) - .3, f=live(s_nose)), dict(t0=w(5) - .3, f=live(s_dot)),
            dict(t0=w(6) - .3, f=live(s_sprout)), dict(t0=w(7) - .3, f=live(s_foot)), dict(t0=w(8) - .3, f=live(s_stay)), dict(t0=w(9) - .3, f=live(s_when)), dict(t0=w(10) - .3, f=live(s_years)), dict(t0=w(11) - .3, f=live(s_box))]


def snowfall(n=140, seed=3, box=((-5, 5), (-2, 9), (0, 5))):
    q = random.Random(seed)
    D = W.Dots(n, (1, .98, .94), .5, "snw")
    P = [(q.uniform(*box[0]), q.uniform(*box[1]), q.random(), q.uniform(.6, 1.6)) for _ in range(n)]

    def mv(t):
        D.set([(x + .5 * math.sin(t * w + a * 7) + .6 * ((a + t * .10 * w) % 1), y, lerp(box[2][1], box[2][0], (a + t * .10 * w) % 1)) for x, y, a, w in P], .016)
    return mv


TK = ((0, -.36, -.08), (0, -.80, -.45), (0, -.72, -1.05), (0, -.95, -1.35))


def trunk(k, g=0.):
    """k 0 hangs .. 1 raised."""
    return tuple((lerp(a[0], b[0], k) + g * i * .10, lerp(a[1], b[1], k), lerp(a[2], b[2], k)) for i, (a, b) in enumerate(zip(TK, ((0, -.36, -.08), (0, -.95, -.10), (0, -1.35, .45), (0, -1.10, 1.05)))))


def s_plain(S, T):
    """We go back to the end of the ice age. Pages of a calendar and golden leaves blow past us backwards, become snow; behind it opens a plain: a wall of ice as high as a town, brooks of meltwater, a herd of mammoths; Ziad in the wind."""
    G.iceage("winter", 1)
    M = [G.Mammoth((x, y, 0), a, s) for x, y, a, s in ((3.6, 9, 1.2, 1.25), (6.8, 13, 1.35, 1.35))]
    z = G.ziad((-.35, .2, 0), .1)
    sn = snowfall()
    PP = [(G.sheet(.30, .40, lines=4) if i % 2 else G.leaf(None, .09, veins=False), i * .037 % 1, 1.8 * math.sin(i * 2.4), .8 + 1.6 * abs(math.sin(i * 1.7))) for i in range(26)]

    def anim(t, lt, u):
        sn(t)
        for E, a, x, h in PP:
            g = lt * 1.5 - a * .9
            E.location = (x + g * 1.2, -4.2 + 7 * g, h + .3 * math.sin(g * 8)) if 0 < g < 1.7 else (0, 0, -30)
            E.rotation_euler = (g * 7, g * 5, a * 9)
        for i, m in enumerate(M):
            m.E.location.x = (3.6, 6.8)[i] - .35 * lt
            m.pose(t, walk=lt * 2.6 + i, trunk=trunk(.25 + .2 * math.sin(lt * 1.2 + i), .4 * math.sin(lt + i)))
        hands(z, HANG, ((.56, -.20, 1.14, .8, .5), (-.36, -.18, 1.04, .1, .6)), ease(seg(lt, .5, .9)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .3, ease(u)), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.6, 1.2, ease(u)), lerp(-2.6, -4.0, u), lerp(1.7, 1.9, u)), (lerp(-.1, .5, u), 3, lerp(1.45, 1.5, u)), 20, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_carpet(S, T):
    """My God! An elephant that wears a carpet! A brown curtain of hair fills the picture; Burghi parts it with both claws like a carpet dealer, looks out; the camera goes back: the curtain is a leg, and above it a giant looks down."""
    G.iceage("winter", -1)
    M = G.Mammoth((1.25, 2.1, 0), -.35, 1.5)
    b = G.burghi()
    sn = snowfall(seed=5)

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        k = ease(seg(u, .22, .75))
        place(b, lerp(-.62, -1.45, k), lerp(-.15, -.45, k), 0, lerp(2.2, .3, ease(seg(u, .10, .30))))
        C.act(t, s, look=(lerp(.2, .8, k), lerp(0, .8, k)), wide=1., brow=.9, nod=lerp(0, -.22, k), yaw=.2 * k, tilt=.06 * math.sin(lt * 5), arms=(2.0 + .3 * math.sin(lt * 7), 1.7), blink=lt - 1.2)
        M.pose(t, trunk=trunk(.15, .8 * math.sin(lt * 1.5)), look=(-.4, -.8), nod=.24 * k)
        cam((lerp(-1.3, 1.1, k), lerp(-1.7, -5.4, k), lerp(1.2, 1.5, k)), (lerp(-.3, .35, k), .4, lerp(1.25, 1.95, k)), lerp(24, 21, k), roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_mammoth(S, T):
    """This is a mammoth. And look at this seed. Ziad pats the hairy trunk, it blows warm steam; then he points with one finger into the air: there sails a single tuft of silk, shining against the ice."""
    G.iceage("winter", 1)
    M = G.Mammoth((1.55, 2.3, 0), -.45, 1.4)
    z = G.ziad((-.35, .15, 0), .1)
    SD = G.seed(None, (0, 0, 0), .16)
    sn = snowfall(90, 7)
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(lt, d * .45, d * .62))
        M.pose(t, trunk=trunk(.35, -.8), look=(-.5, -.4), nod=.10)
        hands(z, HANG, ((lerp(.55, .42, k), lerp(-.10, -.40, k), lerp(1.20, 1.42, k), .4, .2), (-.34, -.18, 1.02, .1, .6)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(.4, .1, k), pitch=lerp(-.05, 0, k), blink=lt - 1.2)
        S3.wear(z)
        SD.location = (lerp(1.5, .10, ease(seg(lt, d * .35, d))), -.75 + .1 * math.sin(lt * 2), 1.72 + .10 * math.sin(lt * 3) - .1 * u)
        SD.rotation_euler = (.3 * math.sin(lt * 2), .3 * math.cos(lt * 1.7), lt)
        cam((lerp(-1.4, .7, ease(u)), lerp(-3.2, -2.5, u), lerp(1.2, 1.6, u)), (lerp(.35, .1, k), .3, lerp(1.50, 1.52, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Where is it? I see nothing! He turns over stones, looks under his wheel, into the trunk of the mammoth; all the while the tuft hovers right behind his head and follows each turn."""
    G.iceage("winter", -1)
    M = G.Mammoth((1.45, 1.8, 0), -.35, 1.3)
    b = G.burghi()
    SD = G.seed(None, (0, 0, 0), .15)
    sn = snowfall(90, 9)

    def anim(t, lt, u):
        sn(t)
        s = T.amp(t, "B")
        a = 1.5 * math.sin(lt * 3.4)
        place(b, -.35 + .10 * math.sin(lt * 3.4), -.15, .02 * abs(math.sin(lt * 10)), a * .7)
        b.rotation_euler.x = .10 * abs(math.sin(lt * 3.4))
        C.act(t, s, look=(.8 * math.sin(lt * 3.4), -.5), wide=.7, brow=-.6, yaw=.35 * math.sin(lt * 3.4), nod=.12, arms=(1.9 + .3 * math.sin(lt * 7), 1.9 - .3 * math.sin(lt * 7)), blink=lt - .8)
        g = a * .7 + .35 * math.sin(lt * 3.4)
        SD.location = (-.35 - .52 * math.sin(g), -.15 + .52 * math.cos(g) * .4 - .28, 1.86 + .05 * math.sin(lt * 5))
        SD.rotation_euler = (.3 * math.sin(lt * 2), .3 * math.cos(lt * 1.7), lt)
        M.pose(t, trunk=trunk(.45 + .1 * math.sin(lt * 2), -1.4), look=(-.6 + .3 * math.sin(lt * 3.4), -.5), nod=.12)
        cam((lerp(.9, -.9, ease(u)), lerp(-2.8, -3.0, u), lerp(1.1, 1.6, u)), (lerp(.0, .10, u), 0, lerp(1.32, 1.38, u)), 21, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_nose(S, T):
    """On your nose. Ziad's finger comes slowly, slowly into the picture and stops before Burghi's face; both his eyes go crosswise: there sits the tuft."""
    G.iceage("winter", 1)
    b = G.burghi()
    z = G.ziad((.92, .10, 0), -.85)
    SD = G.seed(None, (0, 0, 0), .15)
    sn = snowfall(80, 11)

    def anim(t, lt, u):
        sn(t)
        k = ease(seg(lt, .0, .6))
        hands(z, HANG, ((.36, -.14, 1.0, .1, .6), (lerp(-.30, -.16, k), lerp(-.30, -.54, k), lerp(1.10, 1.34, k), .2, .1)), 1)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=-.05, pitch=.10, blink=lt - .8)
        S3.wear(z)
        place(b, -.25, -.20, 0, .12)
        x = seg(lt, .55, .75)
        C.act(t, 0, look=(0, -.55 * x), wide=lerp(.3, 1., x), brow=lerp(-.3, .8, x), nod=.02, arms=(1.1, 1.1), blink=lt - .35)
        bpy.context.view_layer.update()
        SD.location = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.42, .23 + .012 * math.sin(lt * 4)))
        SD.rotation_euler = (.2 * math.sin(lt * 2), .2 * math.cos(lt * 1.7), .3 * lt)
        cam((lerp(-1.0, .25, ease(u)), lerp(-2.1, -1.9, u), lerp(1.25, 1.42, u)), (lerp(.05, .0, u), 0, lerp(1.32, 1.36, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_dot(S, T):
    """This dot?! It is smaller than a peppercorn! In giant size: on a leaf stands a black wrinkled peppercorn like a boulder, beside it the seed, a small brown bead in silk; Burghi's eye behind, as big as the moon."""
    K.world((.10, .13, .12), 1)
    G.H_.gradient((0, 16, -10), (60, 30), [(0, (.98, .72, .34)), (.35, (.96, .72, .40)), (.55, (.30, .62, .58)), (1, (.04, .30, .36))], 1.)
    K.light("SUN", (0, 0, 9), 3.4, (1, .84, .58), .05, None).rotation_euler = (-.7, -.7, 0)
    K.light("AREA", (1.6, -3.0, 2.4), 120, (1, .90, .72), 1.6, (0, 0, .8)).visible_glossy = False
    L = G.leaf(None, 2.6, (.2, .7, .05), (.95, .60, .05))
    L.rotation_euler = (-1.42, 0, .5)
    n = 90
    q = random.Random(3)
    v = []
    for j in range(46):
        for i in range(n):
            a, p = 2 * PI * i / n, PI * j / 45
            d = Vector((math.sin(p) * math.cos(a), math.sin(p) * math.sin(a), math.cos(p)))
            r = .62 * (1 - .16 * abs(K.fbm(d.x * 2.6 + 4, d.y * 2.6 + d.z * 2.1, 5, 3)) ** .6 + .05 * K.fbm(d.x * 7, d.y * 7 + d.z * 5, 2, 3))
            v.append(tuple(d * r))
    K.mesh("pep", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(45) for i in range(n)], K.pbr("ppc", (.075, .045, .03), .55, bump=.9, bscale=6, col2=(.03, .02, .015), cscale=3, coat=.2), None).location = (-.62, .30, .72)
    SD = G.seed(None, (.62, .05, .42), 1.7, 90)
    b = G.burghi()
    b.scale = (4.6,) * 3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        SD.rotation_euler = (.12 * math.sin(lt * 2.4), .12 * math.cos(lt * 2), .25 * lt)
        SD.location.z = .42 + .03 * math.sin(lt * 3)
        place(b, .15, 5.6, -4.2, 0)
        C.act(t, s, look=(.5 * math.sin(lt * 2.6), -.7), wide=1., brow=.6, nod=.12, tilt=.06 * math.sin(lt * 2), arms=(1., 1.), blink=lt - 1.2)
        cam((lerp(-1.7, 1.2, ease(u)), lerp(-3.4, -3.0, u), lerp(1.0, 1.7, u)), (0, .8, lerp(1.10, 1.18, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_sprout(S, T):
    """It fell once. And sprouted once. At the height of moss: the tuft lands between two drops of dew, the bead cracks, a white thread goes down, a green one up, two leaves open like hands in the sun."""
    G.light("winter", -1, 70)
    o = K.terrain("ms", K.pbr("msm", (.20, .34, .05), .95, bump=1.6, bscale=22, col2=(.40, .34, .08), cscale=3), (26, 26), 200, lambda x, y: .16 * K.fbm(x * 1.1, y * 1.1, 3, 5) * seg(math.hypot(x, y + 9), .3, 1.6))
    o.location = (0, 9, 0)
    q = random.Random(5)
    ms = [K.pbr("mst%d" % i, c, .7, sss=.3) for i, c in enumerate(((.24, .42, .05), (.42, .46, .08), (.10, .34, .10)))]
    for i in range(420):
        x, y = q.uniform(-3.2, 3.2), q.uniform(-1.0, 4.5)
        if math.hypot(x, y + .1) < .30:
            continue
        h = q.uniform(.08, .30)
        K.tube("mb", [(x, y, 0), (x + q.uniform(-.05, .05), y, h * .6), (x + q.uniform(-.10, .10), y + q.uniform(-.05, .05), h)], .016, ms[i % 3], None, [1.2, 1, .3])
        if i % 9 == 0:
            K.prim("ico_sphere", "dw", K.pbr("dew", (.80, 1, .95), .02, coat=1., alpha=.45), None, loc=(x, y - .02, h + .03), radius=q.uniform(.03, .06), subdivisions=3)
    SD = G.seed(None, (0, 0, 2.4), .75, 70)
    sg = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    ST = K.empty("st", (0, -.05, .05))
    K.tube("st", [(0, 0, 0), (.02, 0, .30), (0, 0, .62)], .026, sg, ST, [1.2, 1, .8])
    LV = []
    for s in (-1, 1):
        A = K.empty("la", (0, 0, .62), ST)
        E = G.leaf(A, .17, (0, 0, .24), (.34, .60, .05))
        LV.append((A, s))
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        f = seg(lt, 0, d * .34)
        g = ease(seg(lt, d * .48, d * .90))
        SD.location = (.5 * (1 - f) * math.cos(f * 7), -.05 + .3 * (1 - f) * math.sin(f * 7), lerp(1.7, .10, f ** 1.2))
        SD.rotation_euler = (.3 * math.sin(lt * 3) * (1 - f), .3 * math.cos(lt * 3) * (1 - f), lt * 1.5 * (1 - f))
        SD.scale = (lerp(1, .55, g),) * 3
        ST.scale = (lerp(.4, 1, g), lerp(.4, 1, g), g + .001)
        ST.rotation_euler = (0, .25 * math.sin(lt * 4) * (1 - g), 0)
        for A, s in LV:
            A.rotation_euler = (0, s * lerp(.05, 1.0, ease(seg(g, .45, 1.))), 0)
        cam((lerp(-1.1, .8, ease(u)), lerp(-2.4, -2.0, u), lerp(1.0, .55, u)), (0, 0, lerp(lerp(.75, .30, f), .52, g)), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_foot(S, T):
    """And the mammoth stepped on it?! From below, beside the small green sprout: a foot like a millstone comes out of the sky, shadow grows; Burghi throws himself before it, arms wide."""
    G.iceage("winter", 1, stones=14)
    M = G.Mammoth((.35, 2.4, 0), 0, 1.75)
    SH, LV = G.shoot((-.62, -.55, 0), .34, 3)
    b = G.burghi()
    d = T.we(7) - T.w(7) + .35

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, 0, d * .9))
        M.pose(t, trunk=trunk(.55, .6 * math.sin(lt * 2)), look=(-.2, -.9), nod=.28)
        M.legs[0].rotation_euler.x = -.95 * k
        M.legs[0].location.z = -.10 + .42 * math.sin(PI * min(1, .25 + .6 * k))
        G.shiver([(SH, LV)], t)
        r = ease(seg(lt, d * .18, d * .42))
        place(b, lerp(1.4, .02, r), lerp(-.6, -.35, r), .10 * math.sin(PI * r), lerp(1.2, .0, r))
        C.act(t, s, look=(lerp(-.6, .1, r), lerp(0, .9, r)), wide=1., brow=-.9, nod=-.20 * r, arms=(lerp(1.6, 2.1, r), lerp(1.6, 2.1, r)), blink=lt - 1.0, shake=.5)
        cam((lerp(-1.6, -.9, ease(u)), lerp(-2.6, -2.9, u), lerp(.28, .55, u)), (lerp(.0, .05, u), .2, lerp(1.0, 1.25, u)), 18, roll=lerp(-.12, .07, u))
        return {}
    return anim


def s_stay(S, T):
    """It passed beside it. And left. And she stayed. A round footprint full of blue sky, on its very edge the sprout, untouched; behind it the mammoth goes away along the ice, smaller and smaller, its tail swings."""
    G.iceage("winter", -1)
    SH, LV = G.shoot((-.10, -.35, .02), .46, 3)
    SH.scale = (1.3, 1.3, 1.1)
    n = 60
    K.mesh("fp", [(.62 + .46 * math.cos(2 * PI * i / n), -.05 + .36 * math.sin(2 * PI * i / n), .035) for i in range(n)], [tuple(range(n))], K.pbr("mlt", (.03, .36, .38), .04, coat=1., emit=(.01, .22, .22), es=.2), None, smooth=False)
    e_ = K.pbr("ert", (.24, .10, .03), .95, bump=1., bscale=12)
    q = random.Random(3)
    for i in range(34):
        a = i * 2 * PI / 34
        K.prim("ico_sphere", "fr", e_, None, loc=(.62 + .50 * math.cos(a), -.05 + .40 * math.sin(a), .02), scale=(.085 * q.uniform(.7, 1.3), .07, .055 * q.uniform(.7, 1.5)), subdivisions=3)
    M = G.Mammoth((1.6, 5, 0), PI - .15, 1.4)
    z = G.ziad((-1.15, .55, 0), .35)
    sn = snowfall(80, 13)
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        sn(t)
        G.shiver([(SH, LV)], t, .8)
        M.E.location = (1.5 + .25 * lt, 4.2 + 1.9 * lt, 0)
        M.pose(t, walk=lt * 4.2, trunk=trunk(.1, .5 * math.sin(lt * 2)))
        k = ease(seg(lt, .3, .8))
        hands(z, HANG, ((.44, -.34, lerp(1.0, .92, k), .4, .3), (-.34, -.10, 1.0, .1, .6)), k)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.35, .20, k), pitch=lerp(-.02, .22, seg(lt, d * .6, d * .8)), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(1.0, -.35, ease(u)), lerp(-3.0, -2.5, u), lerp(1.4, .65, ease(u))), (lerp(.1, -.10, u), .6, lerp(1.0, .72, u)), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_when(S, T):
    """Since when? He lies in front of the sprout as before a very small lady, visor in the neck, pencil ready."""
    G.iceage("spring", 1, snowy=.2)
    SH, LV = G.shoot((.42, -.62, .02), .62, 5)
    SH.scale = (1.4, 1.4, 1.1)
    b = G.burghi()
    PG = G.sheet(.26, .35)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        G.shiver([(SH, LV)], t, .9)
        place(b, -.42, -.15, -.05, .75)
        b.rotation_euler.x = .32
        C.act(t, s, look=(.4, -.5), wide=.6, brow=.8, yaw=.1, nod=.18, tilt=.12 * math.sin(lt * 2.5), arms=(1.3, 1.6), blink=lt - .7)
        G.hold(b, PG, -1, (0, -.05, .18), (-.2, 0, 0))
        cam((lerp(1.0, .1, ease(u)), lerp(-2.3, -2.5, u), lerp(.55, .85, u)), (lerp(.05, .0, u), -.2, lerp(.78, .84, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_years(S, T):
    """Perhaps for twelve thousand years. And perhaps much longer. Time runs: the ice wall sinks, the snow becomes green, then gold, round the sprout one trunk after another shoots up; the sun races over them; at the end the whole golden wood stands around Ziad."""
    G.light("gold", 1, 90)
    G.ground()
    nx, nz = 150, 24
    v = [(lerp(-50, 50, i / (nx - 1)), 30 + 1.6 * K.fbm(i * .17, j * .12, 6, 4), -.3 + (8 + 3 * K.fbm(i * .05, 2, 8, 3)) * j / (nz - 1)) for j in range(nz) for i in range(nx)]
    IW = K.mesh("iw", v, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], G.TB.painted("iwm", .25, .4, 3., .5), None)
    G.TB.paint(IW, lambda c, n: (*G.TB.mix((.16, .62, .66), (.95, 1., .97), .20 + .75 * seg(c.z, .5, 8) + .8 * K.fbm(c.x * .5, c.z * 1.2, 3, 4)), .42))
    q = random.Random(9)
    TR = []
    for i in range(46):
        a, r = q.uniform(-.2, PI + .2), 1.5 + 11 * (i / 46) ** .9
        a0 = set(bpy.data.objects)
        x, y = r * math.cos(a) * 1.0, .9 + r * math.sin(a)
        G.aspens([(0, 0, 0, q.uniform(5, 7))], True, i, 1.1)
        E = K.empty("tr", (x, y, 0))
        for o in set(bpy.data.objects) - a0:
            if o != E:
                o.parent = E
        TR.append((E, i / 46, q.uniform(.8, 1.)))
    z = G.ziad((-.05, .10, 0), .05)
    SN = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
    W0 = [K.prim("ico_sphere", "sn", K.pbr("snwp", (.94, .95, .91), .8, sss=.2), None, loc=(q.uniform(-9, 9), q.uniform(1, 18), 0), scale=(q.uniform(.6, 2), q.uniform(.5, 1.4), .10), subdivisions=4) for _ in range(26)]
    d = T.we(10) - T.w(10) + .3
    fl = G.falling(40, 6)

    def anim(t, lt, u):
        g = seg(lt, d * .12, d * .92)
        fl(t)
        IW.scale = (1, 1, max(.001, 1 - 1.35 * g))
        for o in W0:
            o.scale.z = .10 * max(.001, 1 - 2.2 * g)
            o.hide_render = g > .45
        for E, a, s in TR:
            f = ease(seg(g, .15 + a * .65, .30 + a * .70))
            E.scale = (s * (.25 + .75 * f), s * (.25 + .75 * f), s * f) if f > 0 else (.001,) * 3
        SN.rotation_euler = (-.66, .95 * math.sin(lt * 5.2) * (1 - seg(g, .85, 1)) + .75 * seg(g, .85, 1), 0)
        k = ease(seg(lt, d * .50, d * .65))
        hands(z, HANG, ((lerp(.40, .58, k), -.22, lerp(1.06, 1.14, k), .4, .5), (lerp(-.40, -.58, k), -.22, lerp(1.06, 1.14, k), .4, .5)), ease(seg(lt, .1, .4)))
        K.face(z, brows=lerp(.3, .9, k), jaw=T.amp(t, "Z"), yaw=.15 * math.sin(lt * 1.3), blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.5, 1.3, ease(u)), lerp(-2.7, -4.4, u), lerp(1.3, 1.9, u)), (0, .8, lerp(1.42, 1.60, u)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_box(S, T):
    """There is no box for this age in my form! The form lies on the ground, he glues sheet to sheet to sheet for more zeros, wound up to the neck in paper like a mummy; only the visor and two eyes look out."""
    G.light("gold", -1)
    G.ground()
    G.rows(71)
    b = G.burghi()
    n, m = 260, 4
    RL = K.mesh("rl", [(0, 0, 0)] * (n * m), [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], G.PAPER(), None)
    RL.modifiers.new("t", "SOLIDIFY").thickness = .004
    SQ = [K.prim("cube", "sq", K.pbr("frb", (.10, .30, .26), .8), None, scale=(.045, .003, .045), size=2) for _ in range(26)]
    mv = G.falling(40, 17)

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        place(b, 0, 0, .0, .15 * math.sin(lt * 4))
        C.act(t, s, look=(.4 * math.sin(lt * 5), -.1), wide=1., brow=-.9, yaw=.15 * math.sin(lt * 4), nod=.03, tilt=.06 * math.sin(lt * 6), arms=(2.6, 2.6), blink=lt - 1.3, shake=.4)
        co = []
        k = seg(lt, -.3, 1.4)
        f = lambda g, w: (lambda a, r, h: (r * math.cos(a), r * math.sin(a), h + w))(g * 34 + lt * 1.2, .40 + .07 * math.sin(g * 21 + lt) + (.9 * max(0, .10 - g) * 10) ** 2 * .3, lerp(.06, 1.02, g) + .02 * math.sin(g * 90))
        for i in range(n):
            g = i / (n - 1) * k
            for j in range(m):
                co += f(g, lerp(-.075, .075, j / (m - 1)))
        RL.data.vertices.foreach_set("co", co)
        RL.data.update()
        for i, o in enumerate(SQ):
            g = (i + .5) / 26 * k
            p, p2 = Vector(f(g, 0)), Vector(f(g + .002, 0))
            r = Vector((p.x, p.y, 0)).normalized()
            o.location = p + r * .006
            o.rotation_euler = (0, 0, math.atan2(r.y, r.x) + PI / 2)
        cam((lerp(-1.0, .8, ease(u)), lerp(-2.9, -2.4, u), lerp(1.0, 1.5, u)), (0, 0, lerp(1.0, 1.15, u)), 22, roll=lerp(.09, -.05, u))
        return {}
    return anim
