"""FILM 15, scene 1: the night after the asteroid.

Lines: (black ash falls like snow) 0 Z sixty-six million years ago the whole earth went dark | 1 B where is our sun? I see nothing! | 2 Z the dust of a huge meteor hid it; and this darkness lasted years | 3 B and where did the trees go? | 4 Z about half of the kinds of plants died |
5 B and the dinosaurs too? | 6 Z they have left too | 7 B does anyone hear me here?! | (silence; then pop, pop, pop) 8 B what is this?! is all this mushrooms?! | 9 Z they ate all that had died, and filled the earth | 10 B and who is this little one? |
11 Z this is a hungry ant... with an idea that changed everything!
"""
import math
import random

try:
    import ants as A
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
SOURCES = [(0, 6, "Smithsonian 2024"), (9, 9, "Smithsonian 2024"), (11, 11, "Science 2024")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ash)), dict(t0=w(1) - .3, f=live(s_sun)), dict(t0=w(2) - .3, f=live(s_dust)), dict(t0=w(3) - .3, f=live(s_lean)), dict(t0=w(4) - .3, f=live(s_half)), dict(t0=w(5) - .3, f=live(s_foot)),
            dict(t0=w(6) - .3, f=live(s_trail)), dict(t0=w(7) - .3, f=live(s_call)), dict(t0=T.we(7) + .5, f=live(s_pop)), dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_feast)), dict(t0=w(10) - .3, f=live(s_little)), dict(t0=w(11) - .3, f=live(s_idea))]


def ashland(k=1., h=None, trunks=26, clear=2.4, seed=1, fall=700, box=((-7, 7), (-3.2, 12), (0, 6)), glow=1., near=False):
    """A plain of black ash under a brown sky with one last ember strip; charred trunks like columns. Returns (h, fall(t))."""
    K.world((.020, .018, .012), 1)
    H_.gradient((0, 60, -30), (300, 110), [(0, (.02, .016, .010)), (.33, (.10, .050, .012)), (.375, (.62 * glow, .20 * glow, .015)), (.45, (.12, .070, .020)), (.62, (.030, .040, .026)), (1, (.008, .014, .012))], 1.)
    h = h or (lambda x, y: .30 * K.fbm(x * .25, y * .25, seed, 4) * min(1, .25 + math.hypot(x, y) * .12) + .05 * K.fbm(x * 1.6, y * 1.6, seed, 3))
    n = 190
    v = [(70 * (i / (n - 1) - .5) * (1 if near is False else .4), -9 + (60 if near is False else 24) * j / (n - 1)) for j in range(n) for i in range(n)]
    K.mesh("ash", [(x, y, h(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("ash", (.070, .066, .058), .95, bump=.8, bscale=14, col2=(.125, .115, .095), cscale=2.4))
    q = random.Random(seed)
    for i in range(trunks):
        y = q.uniform(2.5, 34)
        x = q.choice((-1, 1)) * (clear + q.random() * (2 + .5 * y))
        trunk((x, y, h(x, y) - .1), q.uniform(.7, 1.5), i, q.uniform(-.12, .12))
    K.light("SUN", (-5, 6, 2.2), .8 * k, (1, .46, .12), .1, (0, 0, 0))
    K.light("AREA", (3.8, -4.2, 4.4), 330 * k, (.62, 1, .72), 2.6, (0, .4, .8)).visible_glossy = False
    D = R.Drops(fall, box, (.30, .27, .21), .10, (.007, .018), .35, 3, "asf", rough=.9)
    return h, lambda t: D.set(t, .55, .35 * math.sin(t * .4))


def trunk(loc, s=1., seed=1, lean=0., par=None):
    """A charred trunk with broken arms."""
    q = random.Random(seed)
    E = K.empty("trk", loc, par)
    E.rotation_euler = (lean, q.uniform(-.08, .08), q.uniform(0, 6))
    m = K.mat_ if False else R.mat("chr", (.030, .024, .018), .9, bump=1.1, bscale=11, col2=(.075, .050, .028), cscale=3)
    H = q.uniform(3.2, 6.) * s
    K.tube("trk", [(0, 0, -.3), (.05, .04, H * .3), (-.06, .05, H * .65), (.05, 0, H)], .17 * s, m, E, [1.7, 1.05, .8, .30])
    for i in range(4):
        z, a = H * q.uniform(.45, .92), q.uniform(0, 6.3)
        ln = q.uniform(.5, 1.3) * s
        K.tube("trk", [(0, 0, z), (ln * .6 * math.cos(a), ln * .6 * math.sin(a), z + .25 * ln), (ln * math.cos(a), ln * math.sin(a), z + .75 * ln)], .055 * s, m, E, [1.4, .9, .2])
    return E


COLS = [((.90, .42, .035), (1, .40, .02)), ((.10, .62, .16), (.10, 1, .22)), ((.86, .62, .10), (1, .66, .08))]


class Shrooms:
    """Mushrooms that push up through the ash. P = [(x, y, z, size, kind)]. grow(k(i) -> 0..1)"""

    def __init__(self, P, es=.55, light=0):
        self.P, self.O = P, []
        pr = []
        for k, (c, e) in enumerate(COLS):
            E = []
            st = K.pbr("sst%d" % k, (.80, .72, .44), .6, sss=.3, bump=.3, bscale=20, emit=e, es=es * .18)
            cp = K.pbr("scp%d" % k, c, .35, coat=.6, sss=.3, bump=.15, bscale=9, col2=tuple(x * .6 for x in c), cscale=2, emit=e, es=es)
            E.append(V.lathe("ss", [(0, 0), (.15, 0), (.105, .12), (.090, .45), (.10, .74), (0, .78)], st, None, n=26))
            E.append(V.lathe("ss", [(.10, .70), (.40, .615), (.47, .62), (.44, .72), (.33, .87), (.17, .965), (0, .99)], cp, None, n=44, wave=.03, k=7))
            E.append(V.lathe("ss", [(.09, .72), (.25, .675), (.43, .635)], st, None, n=60, wave=.05, k=20))
            for o in E:
                o.location = (0, 0, -50)
            pr.append(E)
        for i, (x, y, z, s, k) in enumerate(P):
            E = K.empty("shr", (x, y, z))
            E.rotation_euler = (.12 * math.sin(i * 3.1), .12 * math.cos(i * 2.3), i * 1.7)
            for o in pr[k]:
                c = o.copy()
                bpy.context.scene.collection.objects.link(c)
                c.parent, c.location = E, (0, 0, 0)
            if i < light:
                l = K.light("POINT", (0, 0, .5), 16 * s * s, COLS[k][1], .08, None, E)
                l.visible_glossy = False
            self.O.append(E)

    def grow(self, f, t=0.):
        for i, (E, p) in enumerate(zip(self.O, self.P)):
            k = f(i)
            o = 1 + .22 * math.sin(PI * min(1, k * 1.0)) * (k < 1)
            E.scale = (max(1e-3, p[3] * k * (.75 + .25 * k)),) * 2 + (max(1e-3, p[3] * k * o * (1 + .02 * math.sin(t * 2 + i))),)


def field(n, seed=1, x=(-9, 9), y=(.5, 22), h=None, s=(.25, .9), clear=1.):
    q = random.Random(seed)
    P = []
    for _ in range(n * 6):
        a, b = q.uniform(*x), q.uniform(*y)
        if len(P) < n and (abs(a) > clear or b > 3.5):
            P.append((a, b, (h(a, b) if h else 0) - .04, q.uniform(*s) * (1 + .03 * b), q.choice((0, 0, 1, 2))))
    return P


def s_ash(S, T):
    """Black flakes fall without a sound. The last ember strip on the horizon goes out behind burnt trunks, and we glide forward through them."""
    h, fall = ashland(1.3, clear=1.5, trunks=34, fall=900)
    S_ = K.prim("uv_sphere", "sun", K.pbr("dsu", (.9, .12, .0), .6, emit=(1, .13, .0), es=.9), None, loc=(-3, 52, 4), radius=2.6, segments=60, ring_count=40)
    pl = K.prim("plane", "dsk", K.pbr("dsk", (.055, .036, .016), 1., alpha=.0), None, loc=(0, 50, 5), rot=(PI / 2, 0, 0), scale=(90, 40, 1), size=1)
    A_ = pl.active_material.node_tree.nodes["Principled BSDF"].inputs["Alpha"]

    def anim(t, lt, u):
        fall(t)
        k = seg(u, .15, .85)
        A_.default_value = .96 * k
        S_.location.z = 4.6 - 2.4 * k
        cam((lerp(-.9, .5, ease(u)), lerp(-4.6, 1.0, ease(u)), lerp(1.0, 1.7, u)), (lerp(-1.4, .1, u), 14, lerp(2.2, 2.0, u)), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_sun(S, T):
    """Where is our sun? I see nothing! His lamp clicks on, a cone full of black snow; he turns with it in a circle and looks up."""
    h, fall = ashland(.8, trunks=22)
    b = A.scout()
    z0 = h(0, 0)
    LM = bpy.data.objects["blamp"]

    def anim(t, lt, u):
        fall(t)
        on = seg(u, .08, .10) * (1 - .8 * (.13 < u < .16))
        LM.data.energy = 330 * on
        bu(T, t, lt, b, 0, 0, .75 * math.sin(lt * 1.6), z=z0, look=(.5 * math.sin(lt * 2.3), .7), wide=.8, brow=-.5, nod=-.22 * seg(u, .3, .5), arms=(1. + .3 * math.sin(lt * 4), 2.3 * ease(seg(u, .2, .4))), blink=lt - 1.1)
        cam((lerp(1.6, -.6, ease(u)), lerp(-3.0, -2.5, u), lerp(.9, 1.2, u)), (0, 0, lerp(1.05, 1.25, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_dust(S, T):
    """The dust of a huge meteor hid it. We are over the earth: a brown veil runs round the green ball and closes over the last lit window; the lights of the seas go out."""
    R.space(1.1, sun=(.4, 1.))
    R.stars()

    def land(c):
        f = K.fbm(c.x * 1.7 + 3, c.y * 1.7, c.z * 1.7, 6)
        if f > .06:
            return (*[lerp(a, b, min(1, (f - .06) * 4)) for a, b in zip((.06, .24, .04), (.22, .24, .05))], 0)
        return (.004, .10 + .05 * f, .12, 0)
    B = R.ball((0, 4, 0), 1.7, land, (.3, 0, 0), .0, 260, "eth", .5, (.2, .8, .6))
    m = K.pbr("dst", (.23, .125, .045), .95, bump=.8, bscale=4, col2=(.35, .20, .075), cscale=2.)
    nt = m.node_tree                                                                 # the veil grows out of one side along a ragged edge
    tc, n1, sx, ad, rm = (nt.nodes.new(x) for x in ("ShaderNodeTexCoord", "ShaderNodeTexNoise", "ShaderNodeSeparateXYZ", "ShaderNodeMath", "ShaderNodeMapRange"))
    n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value = 3.2, 7
    nt.links.new(tc.outputs["Object"], n1.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], sx.inputs[0])
    ad.operation = "MULTIPLY_ADD"
    nt.links.new(n1.outputs[0], ad.inputs[0])
    ad.inputs[1].default_value = 1.5
    nt.links.new(sx.outputs[0], ad.inputs[2])
    nt.links.new(ad.outputs[0], rm.inputs[0])
    rm.inputs[3].default_value, rm.inputs[4].default_value = 1., 0.
    nt.links.new(rm.outputs[0], nt.nodes["Principled BSDF"].inputs["Alpha"])
    V_ = [K.prim("uv_sphere", "dst", m, None, loc=(0, 4, 0), scale=(1.7 * s,) * 3, radius=1, segments=160, ring_count=90) for s in (1.035, 1.07)]
    K.light("AREA", (-4, -2, 3), 500, (1, .74, .40), 1.5, (0, 4, 0))

    def anim(t, lt, u):
        e = lerp(-.55, 1.75, ease(seg(u, .06, .80)))
        rm.inputs[1].default_value, rm.inputs[2].default_value = e - .16, e + .10
        B.rotation_euler.z = lt * .10
        for i, o in enumerate(V_):
            o.rotation_euler = (.1 * i, .05 * lt, 0)
        cam((lerp(-1.5, 1.3, ease(u)), lerp(-1.6, -.6, u), lerp(.9, .3, u)), (0, 4, 0), 32, roll=lerp(-.15, .06, u))
        return {}
    return anim


def s_lean(S, T):
    """And where did the trees go? He leans against a trunk to think; the trunk tips over with him, slowly, and hits the ash with a puff."""
    h, fall = ashland(1.3, trunks=18, clear=3.)
    z0 = h(0, 0)
    b = A.scout()
    E = K.empty("piv", (.55, .05, z0))
    trunk((0, 0, -.05), .85, 5, 0, E)
    M = L.Mist(12, (.30, .26, .19), .22, .02, 2)
    q = np.random.default_rng(2)
    a0 = q.uniform(0, 6.3, 12)

    def anim(t, lt, u):
        fall(t)
        f = seg(u, .58, .92) ** 2.2
        E.rotation_euler = (0, 1.50 * f, 0)
        bu(T, t, lt, b, lerp(-.10, .12, ease(seg(u, .05, .2))) + .55 * f, 0, .30, z=z0 + .10 * math.sin(PI * f) - .02, look=(.6 * math.sin(lt * 2) * (1 - f), .5 - f), wide=.5 + .5 * (f > .02), brow=lerp(.4, -.8, f > .02), tilt=.10 + .3 * f, arms=(lerp(1.2, 2.8, f), lerp(1.5, 2.9, f)), blink=lt - .9)
        b.rotation_euler.y = .10 + 1.05 * f
        g = seg(u, .90, 1.)
        M.set([(1.3 + 1.6 * i / 11 + .3 * math.cos(a) * g, .1 + .5 * math.sin(a) * g, z0 + .1 + .4 * g) for i, a in enumerate(a0)], [.05 + .55 * g] * 12 if g > 0 else [0] * 12, .6)
        cam((lerp(-1.2, .3, u), lerp(-3.4, -3.7, u), lerp(1.1, 1.4, u)), (lerp(.1, .7, u), 0, lerp(1.2, .95, u)), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def plant(kind, m, par, seed=1):
    """Ten kinds of living plants for the parade."""
    q = random.Random(seed)
    if kind == 0:                                                                    # fern
        for i in range(9):
            a = 2 * PI * i / 9
            K.tube("pl", [(0, 0, 0), (.25 * math.cos(a), .25 * math.sin(a), .5), (.62 * math.cos(a), .62 * math.sin(a), .42)], .035, m, par, [1.2, 1.5, .2])
            for k in range(6):
                r = .18 + .07 * k
                for s in (-1, 1):
                    p = Vector((r * math.cos(a), r * math.sin(a), .42 + .1 * math.sin(k * .5)))
                    K.tube("pl", [tuple(p), tuple(p + Vector((-s * .13 * math.sin(a) + .05 * math.cos(a), s * .13 * math.cos(a) + .05 * math.sin(a), -.02)))], .018, m, par, [1.2, .2])
    elif kind == 1:                                                                  # palm-like
        K.tube("pl", [(0, 0, 0), (.04, 0, .5), (0, 0, 1.0)], .075, m, par, [1.3, 1, .9])
        for i in range(10):
            a = 2 * PI * i / 10
            K.tube("pl", [(0, 0, 1.), (.3 * math.cos(a), .3 * math.sin(a), 1.25), (.62 * math.cos(a), .62 * math.sin(a), .98)], .045, m, par, [.8, 1.5, .1])
    elif kind == 2:                                                                  # cone tree
        K.tube("pl", [(0, 0, 0), (0, 0, .3)], .06, m, par)
        for i in range(5):
            K.prim("cone", "pl", m, par, loc=(0, 0, .36 + .22 * i), radius1=.38 - .065 * i, radius2=.02, depth=.36, vertices=26)
    elif kind == 3:                                                                  # flower
        K.tube("pl", [(0, 0, 0), (.05, 0, .4), (0, 0, .82)], .028, m, par)
        for i in range(7):
            a = 2 * PI * i / 7
            K.prim("uv_sphere", "pl", m, par, loc=(.16 * math.cos(a), .16 * math.sin(a), .86), scale=(.12, .12, .035), segments=20, ring_count=12)
        K.prim("uv_sphere", "pl", m, par, loc=(0, 0, .90), radius=.08, segments=20, ring_count=12)
    else:                                                                            # round bush
        for i in range(5):
            L.blob(par, (.2 * math.cos(i * 1.3), .2 * math.sin(i * 1.3), .22 + .09 * i), .24, m, seed + i, .85, .3, 3)


def s_half(S, T):
    """About half of the kinds of plants died. On the ash a parade of plants, each shining green in its own way; row by row every second one loses its light, turns to ash and sinks."""
    h, fall = ashland(1.2, trunks=0, h=lambda x, y: .06 * K.fbm(x * .8, y * .8, 1, 3) + .16 * max(0, y), fall=500)
    P = []
    for j in range(3):
        for i in range(6):
            x, y = -3.5 + 1.4 * i + .35 * (j % 2), .3 + 1.7 * j
            m = K.pbr("pl%d" % (6 * j + i), ((.06, .42, .06), (.22, .46, .05), (.05, .36, .16))[(i + j) % 3], .5, coat=.3, bump=.3, emit=((.05, 1, .10), (.45, 1, .05), (.05, 1, .35))[(i + j) % 3], es=.17)
            E = K.empty("plt", (x, y, h(x, y) - .02))
            plant((i * 2 + j) % 5, m, E, i + 7 * j)
            P.append((E, m.node_tree.nodes["Principled BSDF"].inputs, (i + j) % 2 == 0, i + 6 * j))
    c0 = [tuple(p[1]["Base Color"].default_value) for p in P]

    def anim(t, lt, u):
        fall(t)
        for (E, I, dies, k), c in zip(P, c0):
            f = seg(u, .28 + .025 * k, .40 + .025 * k) if dies else 0
            I["Emission Strength"].default_value = .17 * (1 - f) * (1 + .15 * math.sin(t * 2 + k))
            I["Base Color"].default_value = tuple(lerp(a, b, f) for a, b in zip(c, (.055, .050, .042, 1)))
            E.scale = (1.15 * (1 - .15 * f), 1.15 * (1 - .15 * f), 1.15 * (1 - .82 * ease(f)))
            E.rotation_euler = (.35 * f * math.sin(k), .35 * f * math.cos(k * 2) + .02 * math.sin(t + k), k)
        cam((lerp(-2.4, 1.2, ease(u)), lerp(-3.6, -4.6, u), lerp(1.0, 2.3, u)), (lerp(-.8, .2, u), 1.6, lerp(.75, .6, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def toes(x, y, s=1.):
    """0..1 inside a three-toed footprint at the origin that points along +y."""
    k = math.exp(-((x / .75) ** 2 + ((y + .4) / .8) ** 2) ** 2)
    for a in (-.62, 0, .62):
        for q in np.linspace(.2, 1.9 if a == 0 else 1.6, 7):
            k = max(k, math.exp(-(((x - q * math.sin(a)) ** 2 + (y - q * math.cos(a)) ** 2) / (.42 - .13 * q) ** 2) ** 2))
    return k


def s_foot(S, T):
    """And the dinosaurs too? He stands in a hollow, turns round in it, looks at its edge... it is a footprint, three toes, as long as a boat."""
    h, fall = ashland(1.3, h=lambda x, y: .06 * K.fbm(x * .8, y * .8, 1, 3) + .42 * (1 - toes(x, y - .3)) * 1. - .42 + .18 * math.exp(-((math.hypot(x, y - .6) - 2.1) / .5) ** 2) * (1 - toes(x, y - .3)), trunks=14, clear=5., near=True, fall=500)
    b = A.scout()

    def anim(t, lt, u):
        fall(t)
        bu(T, t, lt, b, 0, 0, lerp(-.6, .7, ease(seg(u, .1, .7))), z=h(0, 0) + .01, look=(.6 * math.sin(lt * 1.8), -.5), wide=.7, brow=-.6, nod=.18, arms=(1.2, 1.5), blink=lt - 1.3)
        cam((lerp(.9, -.8, ease(u)), lerp(-3.0, -3.4, u), lerp(1.3, 6.4, ease(u))), (0, lerp(0, .7, u), lerp(1.0, .0, ease(u))), 29, roll=lerp(.05, -.10, u))
        return {}
    return anim


def s_trail(S, T):
    """They have left too. The line of footprints goes on over the plain towards the dead horizon, each one fainter, filled with ash; there it simply ends."""
    PT = [(.9 * (-1) ** i + .3 * math.sin(i), 1.5 + 4.2 * i) for i in range(7)]

    def g(x, y):
        z = .10 * K.fbm(x * .4, y * .4, 1, 3)
        for i, (a, b) in enumerate(PT):
            if abs(x - a) < 2.6 and abs(y - b) < 3:
                z -= .50 * (1 - i / 7.5) * toes((x - a) / .85, (y - b) / .85)
        return z
    h, fall = ashland(1.4, h=g, trunks=10, clear=6.)
    z = A.ziad((-1.75, -1.0, g(-1.75, -1.)), -2.4, False)

    def anim(t, lt, u):
        fall(t)
        zi(T, t, z, None, (-.30, -.42, 1.16, -1.3, .4), ease(seg(u, .15, .4)), brows=.5, yaw=.25, pitch=.06, blink=lt - 1.)
        cam((lerp(-.5, .3, u), lerp(-4.6, -3.4, ease(u)), lerp(2.1, 3.1, ease(u))), (lerp(-.3, .1, u), 8, lerp(.6, .2, u)), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_call(S, T):
    """Does anyone hear me here?! We pull back and up until his lamp is one small spark on an endless black plain."""
    h, fall = ashland(.55, trunks=30, clear=3.4, fall=900)
    b = A.scout()
    z0 = h(0, 0)
    LM = bpy.data.objects["blamp"]

    def anim(t, lt, u):
        fall(t)
        LM.data.energy = 420
        bu(T, t, lt, b, 0, 0, .5 * math.sin(lt * 1.4), z=z0, look=(0, .4), wide=.9, brow=-.9, nod=-.18, arms=(2.75, 2.75), blink=9)
        e = ease(u) ** 1.4
        cam((lerp(-.6, 1.6, e), lerp(-2.4, -7.6, e), lerp(1.2, 4.2, e)), (0, lerp(0, 4, e), lerp(1.25, .8, e)), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_pop(S, T):
    """Silence. A crack in the ash; it bulges... pop: an amber hat. Pop, a green one. Pop, pop, pop: they come up everywhere and light the night."""
    h, fall = ashland(.55, trunks=20, clear=3.5, fall=500)
    P = [(.0, .0, h(0, 0) - .04, .75, 0), (.75, .35, h(.75, .35) - .04, .5, 1), (-.7, .25, h(-.7, .25) - .04, .58, 2)] + field(60, 3, (-6, 6), (.9, 13), h, (.35, .95), .4)
    M = Shrooms(P, .5, 9)
    M2 = [K.prim("uv_sphere", "blg", R.mat("ashb", (.09, .083, .07), .95, bump=1., bscale=14), None, loc=(p[0], p[1], p[2]), radius=1, segments=36, ring_count=20) for p in P[:3]]

    def anim(t, lt, u):
        fall(t)
        T_ = [.30, .42, .50] + [.55 + .006 * i for i in range(60)]
        M.grow(lambda i: seg(u, T_[i], T_[i] + .06), t)
        for i, o in enumerate(M2):
            k = seg(u, T_[i] - .26, T_[i]) * (1 - seg(u, T_[i], T_[i] + .05))
            o.scale = (.30 * (.4 + .6 * k), .30 * (.4 + .6 * k), .16 * k + 1e-3)
            o.location.x = P[i][0] + .012 * k * math.sin(lt * 40)
        cam((lerp(-.5, .5, ease(u)), lerp(-1.7, -3.1, ease(seg(u, .4, 1))), lerp(.55, 1.35, ease(seg(u, .4, 1)))), (0, lerp(0, 1.6, ease(seg(u, .4, 1))), lerp(.25, .5, u)), 30, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_what(S, T):
    """What is this?! Is all this mushrooms?! One comes up right under his wheel and lifts him, he rides on the hat like on a lift and looks over a shining forest."""
    h, fall = ashland(.6, trunks=20, clear=4, fall=500)
    P = [(0, 0, h(0, 0) - .1, 1., 0)] + field(80, 5, (-8, 8), (1.0, 16), h, (.5, 1.2), 1.5)
    M = Shrooms(P, .5, 10)
    b = A.scout()

    def anim(t, lt, u):
        fall(t)
        k = ease(seg(u, .10, .5))
        M.grow(lambda i: 1 if i else max(.05, k), t)
        M.O[0].scale = (1.5 * k + .02, 1.5 * k + .02, 1.25 * k + .02)
        bu(T, t, lt, b, .02 * math.sin(lt * 9) * k, 0, .3 + .5 * math.sin(lt * 1.5) * k, z=h(0, 0) - .1 + max(.1, 1.24 * k), look=(.6 * math.sin(lt * 2.2), -.3), wide=1., brow=.5, tilt=.12 * math.sin(lt * 5) * (1 - u), arms=(2.2 + .3 * math.sin(lt * 7), 2.2 - .3 * math.sin(lt * 7)), blink=lt - 1.7)
        cam((lerp(1.3, -.7, ease(u)), lerp(-3.2, -3.6, u), lerp(.8, 1.9, u)), (0, .3, lerp(1.1, 1.75, ease(u))), 28, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_feast(S, T):
    """They ate everything that had died, and filled the earth. Along a fallen giant trunk the hats spread like a wave; the camera follows it and rises: a plain of lights up to the horizon."""
    h, fall = ashland(.7, trunks=12, clear=7, fall=500)
    lg = R.mat("lg", (.055, .038, .022), .9, bump=1.2, bscale=6, col2=(.11, .07, .035), cscale=2)
    K.tube("lg", [(-5, 1.6, .35), (-1.5, 1.2, .5), (2, 1.5, .45), (6, 1.1, .3)], .62, lg, None, [1.2, 1.05, .95, .6])
    q = random.Random(4)
    P = []
    for i in range(46):
        x = -4.4 + 9.2 * i / 45
        a = q.uniform(-.2, PI * .75)
        P.append((x, 1.35 - .60 * math.cos(a) * 1, .42 + .56 * math.sin(a), q.uniform(.22, .5), q.choice((0, 1, 2))))
    n0 = len(P)
    P += field(170, 8, (-16, 16), (2.6, 34), h, (.5, 1.2), 0)
    M = Shrooms(P, .5, 0)
    K.light("AREA", (0, -1.2, 2.4), 60, (1, .60, .16), 2.5, (0, 1.4, .4)).visible_glossy = False

    def anim(t, lt, u):
        fall(t)
        M.grow(lambda i: seg(u, .02 + .40 * i / n0, .10 + .40 * i / n0) if i < n0 else seg(u, .30 + .014 * P[i][1], .40 + .014 * P[i][1]), t)
        e = ease(u)
        cam((lerp(-3.4, 1.0, e), lerp(-2.0, -4.6, e), lerp(1.0, 3.6, e)), (lerp(-2.2, .3, e), lerp(1.3, 9, e), lerp(.7, .6, e)), 28, roll=lerp(-.06, .04, u))
        return {}
    return anim


def close():
    """Near the ground: ash like dunes, one big mushroom, the first farmer."""
    h, fall = ashland(.9, trunks=14, clear=5, fall=350, near=True)
    P = [(.95, .35, h(.95, .35) - .04, 1.1, 0), (-1.5, .9, h(-1.5, .9) - .04, .8, 1), (1.9, 1.3, h(1.9, 1.3) - .04, .9, 2)] + field(40, 6, (-6, 6), (2, 12), h, (.5, 1.1), .5)
    M = Shrooms(P, .5, 6)
    M.grow(lambda i: 1)
    K.light("AREA", (-1.6, -2.2, 1.8), 46, (1, .72, .34), .7, (0, 0, .3)).visible_glossy = False
    return h, fall, M


def s_little(S, T):
    """And who is this little one? He bends down until his lamp lights a tiny ant; it stops, holds a feeler before the glare, and sneaks round his wheel."""
    h, fall, M = close()
    b = A.scout()
    a = A.Ant(.27, col=(.34, .13, .035))
    LM = bpy.data.objects["blamp"]
    LM.data.energy = 120

    def anim(t, lt, u):
        fall(t)
        k = ease(seg(u, .05, .3))
        bu(T, t, lt, b, .15, .75, -.15, z=h(.15, .75), look=(lerp(.3, -.4, u), -.9), wide=.9, brow=.6, nod=.42 * k, tilt=-.12 * k, arms=(1.4, 1.3), blink=lt - 1.6)
        b.rotation_euler.x = .30 * k
        s = seg(u, .0, .38) + .9 * seg(u, .68, 1.)
        x = lerp(-1.2, -.18, seg(u, 0, .38)) + .75 * seg(u, .68, 1.)
        a.put(x, -.35, h(x, -.35), -.25)
        w = 1 if (u < .38 or u > .68) else 0
        a.set(t, w, yaw=.9 * (1 - w), pitch=-.35 * (1 - w), wide=1 - w, brow=.6, blink=lt - 1.9)
        cam((lerp(-1.4, -.3, ease(u)), lerp(-2.5, -2.1, u), lerp(.45, .60, u)), (lerp(-.2, .05, u), .2, lerp(.45, .60, u)), 30, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_idea(S, T):
    """This is a hungry ant... with an idea that changed everything. She breaks off a crumb of the shining hat, tastes, stops, looks at us with big eyes... and instead of eating it carries it down into her hole, and out of the hole comes light."""
    h, fall, M = close()
    a = A.Ant(.62, col=(.42, .16, .035))
    cr = K.prim("ico_sphere", "crm", bpy.data.materials["scp0"], None, subdivisions=3, radius=.062)
    q = random.Random(2)
    for i in range(26):
        t_ = 2 * PI * i / 26
        L.blob(None, (-.75 + .34 * math.cos(t_), -.05 + .30 * math.sin(t_), h(-.75, 0) + .02), q.uniform(.06, .11), R.mat("ashb", (.09, .083, .07), .95, bump=1., bscale=14), i, .8, .2, 2)
    K.prim("cylinder", "hol", R.mat("hol", (.004, .003, .002), 1.), None, loc=(-.75, -.05, h(-.75, -.05) + .012), radius=.27, depth=.02, vertices=40)
    LI = K.light("POINT", (-.75, -.10, h(-.75, 0) + .12), 0, (1, .50, .06), .1)
    LI.visible_glossy = False

    def anim(t, lt, u):
        fall(t)
        k, d = ease(seg(u, .50, .78)), ease(seg(u, .78, .92))
        x = lerp(.38, -.46, k) - .30 * d
        a.put(x, -.10, h(x, -.1) - .75 * d, lerp(-.75, -PI, ease(min(1, k * 2.5))))
        a.E.rotation_euler.y = .9 * math.sin(PI * min(1, d * 1.2)) if d < 1 else .9
        a.set(t, 1. if .50 < u < .9 else 0, yaw=lerp(.5, -.75, ease(seg(u, .24, .32))) * (1 - seg(u, .46, .5)), pitch=-.12, jaw=.5 * abs(math.sin(lt * 7)) * (u < .22) + .15, wide=seg(u, .26, .32), brow=.8 * seg(u, .26, .32), blink=lt - 1.9, look=(0, .1))
        bpy.context.view_layer.update()
        cr.location = a.H.matrix_world @ Vector((.42, 0, -.07))
        cr.hide_render = u < .10
        LI.data.energy = 22 * seg(u, .88, 1.)
        cam((lerp(1.0, -.55, ease(u)), lerp(-1.75, -1.65, u), lerp(.60, .85, u)), (lerp(.35, -.55, ease(u)), 0, lerp(.38, .16, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim
