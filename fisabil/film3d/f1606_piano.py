"""FILM 16, scene 6: the strange note.

Lines: 0 B is he a human being? or a machine? or ice? | 1 Z no; the scientists think that he is a whale | 2 B a whale? then he has a family and friends! | 3 Z here is the problem; imagine that the voices are a great piano | 4 B and I play! | 5 Z the great whales sing here, at the very left end |
6 B this is very deep! I can hardly hear it! | 7 Z but he... sings over there; alone | 8 B and what is the name of this note? | 9 Z fifty-two hertz | 10 B he has a number... and has no name?! | 11 Z and the scientists did not find a note like it in any place
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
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
SOURCES = [(1, 1, "Woods Hole 2005"), (5, 11, "Woods Hole 2005")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_guess)), dict(t0=w(1) - .3, f=live(s_eye)), dict(t0=w(2) - .3, f=live(s_family)), dict(t0=w(3) - .3, f=live(s_canyon)), dict(t0=w(4) - .3, f=live(s_play)), dict(t0=w(5) - .3, f=live(s_giants)), dict(t0=w(6) - .3, f=live(s_belly)),
            dict(t0=w(7) - .3, f=live(s_alone)), dict(t0=w(8) - .3, f=live(s_brush)), dict(t0=w(9) - .3, f=live(s_number)), dict(t0=w(10) - .3, f=live(s_tag)), dict(t0=w(11) - .3, f=live(s_jars))]


class Keys:
    """A piano on the sea floor: n white keys, 1 wide and 5 deep, with dark ones between, along x from x0. press(i, k) sinks key i; glow(i, k) lights it."""

    def __init__(self, n=40, x0=-20., glow=()):
        self.n, self.x0 = n, x0
        w, d = R.mat("kyw", (.70, .64, .44), .22, coat=1.), R.mat("kyd", (.020, .035, .022), .25, coat=1.)
        self.K, self.G = [], {}
        for i in range(n):
            e = K.empty("key", (x0 + i + .5, 2.5, 0))
            m = w
            if i in glow:
                m = K.pbr("kyg%d" % i, (.80, .56, .18), .25, coat=1., emit=(1, .46, .05), es=0.)
                self.G[i] = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            K.prim("cube", "ky", m, e, loc=(0, -2.5, -.35), scale=(.485, 2.5, .35), size=2, bevel=.05)
            self.K.append(e)
            if i % 7 not in (2, 6) and i < n - 1:
                K.prim("cube", "kb", d, None, loc=(x0 + i + 1, 1.35, .22), scale=(.28, 1.6, .22), size=2, bevel=.05)

    def press(self, i, k):
        self.K[i].rotation_euler.x = -.075 * k * -1

    def glow(self, i, k):
        self.G[i].default_value = k


def walls(seed=3, k=1.):
    """Canyon walls behind the keys and a wooden rail."""
    m = R.mat("cnw", (.050, .13, .085), .9, bump=.8, bscale=2.2, col2=(.11, .15, .055), cscale=.5)
    nx, nz = 230, 60
    v = [(lerp(-95, 95, i / (nx - 1)), 15 + 4.5 * K.fbm(lerp(-95, 95, i / (nx - 1)) * .11, j * .07, seed, 5) + .10 * j, -1 + .40 * j) for j in range(nz) for i in range(nx)]
    K.mesh("cnw", v, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], m, None)
    K.prim("cube", "ral", D.WOOD(), None, loc=(0, 3.15, .45), scale=(62, .22, .55), size=2, bevel=.06)
    K.terrain("cnf", R.mat("cns", (.10, .12, .06), .95, bump=.5, bscale=3), (130, 40), 100, lambda x, y: -1.0 + .5 * K.fbm(x * .2, y * .2, 1, 4) - .04 * max(0, -y), None)


def ring(col=(1, .48, .06), es=1.2, r=.012):
    return K.prim("torus", "rg", K.pbr("rgk", col, .4, emit=col, es=es), None, major_radius=1, minor_radius=r, major_segments=110)


def s_guess(S, T):
    """A human being? A machine? Ice? A round sheet, lit from behind, and on it, one after the other like a magic lantern, three shadows sit at a telephone: a man, a robot, a mountain; in front of it Burghi's round head from behind."""
    tk = D.studio(seed=7, sign=False, bench=False)
    SC = K.pbr("she", (.80, .62, .30), .9, emit=(1, .56, .14), es=.62)
    K.prim("cylinder", "she", SC, None, loc=(0, 1.35, 1.55), rot=(PI / 2, 0, 0), radius=.86, depth=.02, vertices=120)
    K.prim("torus", "she", D.WOOD(), None, loc=(0, 1.33, 1.55), rot=(PI / 2, 0, 0), major_radius=.88, minor_radius=.035, major_segments=120)
    SH = K.pbr("shw", (.010, .030, .018), 1.)
    G_ = [K.empty("sg", (0, 1.31, 1.55)) for _ in range(3)]

    def ph(g):
        K.prim("cube", "sh", SH, g, loc=(.30, 0, -.36), scale=(.15, .004, .07), size=2)
        K.tube("sh", [(.10, 0, -.20), (.16, 0, -.24), (.44, 0, -.24), (.50, 0, -.20)], .035, SH, g)
        K.prim("cube", "sh", SH, g, loc=(0, 0, -.62), scale=(.62, .004, .19), size=2)
    for g in G_:
        ph(g)
    a, b_, c = G_
    K.prim("uv_sphere", "sh", SH, a, loc=(-.22, 0, .18), scale=(.17, .006, .21), segments=40, ring_count=24)
    K.prim("uv_sphere", "sh", SH, a, loc=(-.25, 0, -.32), scale=(.30, .006, .34), segments=40, ring_count=24)
    K.prim("cone", "sh", SH, a, loc=(-.04, 0, .15), rot=(0, PI / 2, 0), radius1=.05, radius2=.0, depth=.10, vertices=16).scale.y = .1
    K.prim("cube", "sh", SH, b_, loc=(-.22, 0, .16), scale=(.22, .004, .17), size=2)
    K.prim("cube", "sh", SH, b_, loc=(-.25, 0, -.28), scale=(.27, .004, .24), size=2)
    K.tube("sh", [(-.22, 0, .30), (-.22, 0, .50)], .012, SH, b_)
    GR = K.empty("gr", (-.22, 0, .54), b_)
    for i in range(8):
        K.prim("cube", "sh", SH, GR, loc=(.085 * math.cos(i * PI / 4), 0, .085 * math.sin(i * PI / 4)), rot=(0, -i * PI / 4, 0), scale=(.022, .004, .020), size=2)
    K.prim("torus", "sh", SH, GR, rot=(PI / 2, 0, 0), major_radius=.065, minor_radius=.020, major_segments=40)
    K.mesh("sh", [(-.62, 0, -.45), (-.50, 0, .02), (-.40, 0, .10), (-.30, 0, .52), (-.20, 0, .30), (-.10, 0, .36), (0, 0, -.02), (.06, 0, -.45)], [(0, 1, 2, 3, 4, 5, 6, 7)], SH, c, smooth=False)
    b = D.burghi()

    def anim(t, lt, u):
        tk(t, .1, .2)
        for i, g in enumerate(G_):
            k = ease(seg(u, .02 + .32 * i, .10 + .32 * i)) * (1 - ease(seg(u, .32 + .32 * i, .36 + .32 * i)) if i < 2 else 1)
            g.scale = (max(1e-3, k),) * 3 if k > 0 else (1e-4,) * 3
            g.rotation_euler.y = .04 * math.sin(lt * 5 + i)
        GR.rotation_euler.y = lt * 3
        bu(T, t, lt, b, .72, .15, 2.5, z=.02, look=(.3, .1), wide=.7, brow=.4, tilt=.08 * math.sin(lt * 2.6), arms=(1.2, 1.8), blink=lt - 1.3)
        cam((lerp(-.9, .3, ease(u)), lerp(-2.4, -1.8, u), lerp(1.7, 1.45, u)), (.15, 1.0, 1.42), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_eye(S, T):
    """The scientists think that he is a whale. Black green water, nothing; then the nothing opens an eye: gold, calm, as big as a plate, a few steps before us; a flank like a street wall slides past."""
    tk = D.deep(.75, "green", 220, ((-7, 7), (-3, 9), (-3, 4)))
    H = D.Whale(1., D.FIN, 1, (0, 4.2, 0), 0)
    K.light("AREA", (-2.5, -3.5, 3.5), 260, (1, .74, .36), 1.5, (-3, 3, .2)).visible_glossy = False
    K.light("AREA", (5, -1, 5), 420, (.45, 1, .70), 3, (0, 4, .5)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        H.E.location = (lerp(1.6, -1.0, u), 3.3, -.1 + .08 * math.sin(lt))
        H.bend(lt * 1.4, .15)
        H.look(lerp(-.2, .5, u), -.1, 1 - ease(seg(u, .22, .42)))
        bpy.context.view_layer.update()
        e = H.E.matrix_world @ Vector(H.eye(-1))
        cam((e.x + lerp(-1.2, .3, ease(u)), e.y + lerp(-3.6, -1.9, ease(u)), e.z + lerp(.6, .1, u)), (e.x + lerp(.7, .1, u), e.y, e.z), 30, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_family(S, T):
    """Then he has a family and friends! A family portrait under water: a papa with a moustache of weed, a mama with a hat, two small ones, an uncle; in the front row between them Burghi with his bow tie; one place in the frame is empty."""
    tk = D.deep(1.1, "jade", 160, ((-5, 5), (-1, 9), (-2, 4)))
    D.key(2.2, (0, 2, .6))
    WH = []
    for i, (x, y, z, s, c) in enumerate(((-2.6, 6.2, .75, .62, D.BLUE), (1.0, 7.4, 1.75, .62, D.FIN), (-1.55, 3.4, -.05, .24, D.MIXED), (3.3, 5.6, .85, .50, D.BLUE), (1.55, 3.2, .0, .21, D.FIN))):
        w = D.Whale(s, c, i + 1, (x, y, z), PI / 2 + (.62 if x > 0 else -.62))
        WH.append((w, x, y, z))
    hm = R.mat("hat", (.55, .34, .05), .8, bump=.5, bscale=40)
    HT = K.empty("hat", (-4.2, 0, .50), WH[1][0].E)
    HT.scale = (2.6,) * 3
    V.lathe("ha", [(.42, 0), (.43, .02), (.22, .03), (.20, .22), (0, .25)], hm, HT, n=60)
    K.prim("torus", "ha", D.REDB(), HT, loc=(0, 0, .06), major_radius=.215, minor_radius=.025, major_segments=50)
    b = D.burghi()
    FR = K.empty("fra", (0, .2, .85))
    for x, z, sx, sz in ((0, 1.30, 2.12, .10), (0, -1.02, 2.12, .10), (-2.04, .14, .10, 1.24), (2.04, .14, .10, 1.24)):
        K.prim("cube", "fr", D.BRASS(), FR, loc=(x, 0, z), scale=(sx, .07, sz), size=2, bevel=.04)
        pass
    for x in (-2.04, 2.04):
        for z in (1.30, -1.02):
            K.prim("cube", "fr", D.BRASS(), FR, loc=(x, 0, z), scale=(.125, .085, .125), size=2, bevel=.03)

    def anim(t, lt, u):
        tk(t)
        for i, (w, x, y, z) in enumerate(WH):
            w.E.location = (x, y, z + .05 * math.sin(lt * 1.6 + i))
            w.bend(lt * 2.4 + i, .18)
            w.look(0, .1, 1. if 0 < lt - .7 - .3 * i < .14 else 0)
        bu(T, t, lt, b, .02, 1.3, 0, z=-.28 + .02 * math.sin(lt * 3), look=(.5 * math.sin(lt * 2), .4), wide=.4, brow=.8, tilt=.05 * math.sin(lt * 4), arms=(2.4, 2.4), blink=lt - 1.)
        FR.rotation_euler = (0, .012 * math.sin(lt), 0)
        cam((lerp(-1.1, .5, ease(u)), lerp(-3.7, -3.2, u), lerp(1.5, 1.05, u)), (0, 1, .95), 27, roll=lerp(.05, -.03, u))
        return {}
    return anim


def sea_piano(k=1., glow=(), n=40, x0=-20.):
    tk = D.deep(1.15 * k, "jade", 220, ((-14, 14), (-6, 9), (0, 8)))
    K.light("AREA", (-9, -5, 9), 2300 * k, (1, .78, .42), 5, (-2, 1, 0)).visible_glossy = False
    K.light("AREA", (12, -2, 7), 1500 * k, (.42, 1, .70), 5, (4, 2, 0)).visible_glossy = False
    walls()
    return tk, Keys(n, x0, glow)


def s_canyon(S, T):
    """Imagine that the voices are a great piano. In a canyon under the sea lies a piano as long as the canyon itself; the camera flies along the keys, on one of them stands Ziad, no bigger than a chess piece."""
    tk, KY = sea_piano()
    z = D.ziad((-3.5, .6, 0), .15)

    def anim(t, lt, u):
        tk(t)
        zi(T, t, z, None, None, 1., brows=.4, yaw=lerp(.4, -.4, u), blink=lt - 1.9)
        k = ease(u)
        cam((lerp(-17, -1.5, k), lerp(-3.6, -3.4, k), lerp(5.2, 1.9, k)), (lerp(-7, -3.3, k), lerp(2.2, .9, k), lerp(.6, 1.0, k)), lerp(24, 27, k), roll=lerp(-.12, .04, u))
        return {}
    return anim


def s_play(S, T):
    """And I play! Burghi rolls at full speed over the keys, arms wide like an aeroplane; behind him key after key goes down and lights up in gold and comes back."""
    ks = tuple(range(8, 28))
    tk, KY = sea_piano(1., ks)
    b = D.burghi()

    def anim(t, lt, u):
        tk(t)
        x = lerp(-9.0, 4.5, u)
        for i in ks:
            kx = KY.x0 + i + .5
            d = x - kx
            k = math.exp(-max(0, d) * 1.1) if d > -.4 else 0
            KY.press(i, k)
            KY.glow(i, 1.1 * k)
        j = abs(math.sin(x * PI))
        bu(T, t, lt, b, x, .9 + .35 * math.sin(x * .9), 1.25, z=.02 + .07 * j, look=(.2, .3), wide=.5, brow=.9, tilt=.12 * math.sin(lt * 4), arms=(1.75 + .2 * j, 1.75 + .2 * j), blink=9)
        cam((x + lerp(2.6, .9, u), lerp(-3.9, -3.5, u), lerp(1.0, 2.1, u)), (x - lerp(.2, .8, u), 1, .85), 25, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_giants(S, T):
    """The great whales sing here, at the very left end. Over the last keys on the left, in the darkest corner of the canyon, hang three giants with shut eyes; under each a key glows dark gold and wide slow rings go out."""
    tk, KY = sea_piano(.62, (1, 3, 5), 26, -4.)
    WH = [D.Whale(s, c, i + 1, (0, 0, 0), r) for i, (s, c, r) in enumerate(((.62, D.BLUE, .55), (.55, D.FIN, .35), (.50, D.BLUE, .15)))]
    PO = [(-1.6, 5.4, 4.6), (1.4, 3.6, 3.0), (4.6, 5.2, 4.9)]
    RG = [(j, i, ring((1, .44, .05), .9 - .2 * i, .010)) for j in range(3) for i in range(3)]
    LT = [K.light("POINT", (KY.x0 + (1, 3, 5)[j] + .5, 0, 1.1), 40, (1, .50, .10), .4) for j in range(3)]
    z = D.ziad((5.4, .1, 0), -.9)

    def anim(t, lt, u):
        tk(t)
        for j, (w, p) in enumerate(zip(WH, PO)):
            w.E.location = (p[0], p[1], p[2] + .25 * math.sin(lt * .9 + j * 2))
            w.bend(lt * 1.2 + j, .35)
            w.look(0, 0, 1)
            k = .5 + .5 * math.sin(lt * 2.2 + j * 2)
            KY.press((1, 3, 5)[j], k)
            KY.glow((1, 3, 5)[j], .25 + .75 * k)
            LT[j].data.energy = 20 + 60 * k
        for j, i, r in RG:
            f = (lt * .35 + j / 3 + i / 3) % 1
            r.location = (KY.x0 + (1, 3, 5)[j] + .5, .8, .25 + 3.0 * f)
            s = .4 + 2.6 * f
            r.scale = (s, s * .7, 1 - .7 * f)
        zi(T, t, z, (.40, -.40, 1.42, -1.5, .4), None, 1., brows=.3, yaw=.2, pitch=-.15, blink=lt - 1.8)
        cam((lerp(8.6, 4.4, ease(u)), lerp(-5.2, -4.6, u), lerp(1.2, 1.9, u)), (lerp(2.6, 1.4, u), 2.2, lerp(1.9, 2.3, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_belly(S, T):
    """This is very deep! I can hardly hear it! Burghi lies with his ear on the deepest key; the key shakes slowly, everything on him goes up and down with it, his eyes in circles, his bow tie in waves."""
    tk, KY = sea_piano(.95, (2, 3), 18, -3.)
    b = D.burghi()

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 11)
        for i in (2, 3):
            KY.press(i, .5 + .5 * s)
            KY.glow(i, .45 + .35 * s)
        C.act(t, T.amp(t, "B"), look=(.8 * math.cos(lt * 11), .8 * math.sin(lt * 11)), wide=1.1, brow=.2, tilt=.10 * s, arms=(1.6 + .3 * s, 1.6 - .3 * s), blink=9)
        b.location = (.15, -.10, .42 + .05 * s)
        b.rotation_euler = (.10 * s, 1.22 + .05 * s, .30)
        bpy.data.objects["b_head"].scale = (1 + .05 * s, 1 + .05 * s, 1 - .06 * s)
        cam((lerp(-.6, 1.5, ease(u)), lerp(-3.2, -2.7, u), lerp(.9, 1.5, u)), (.75, .1, .40), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_alone(S, T):
    """But he... sings over there; alone. Very far to the right, past a hundred silent keys, one single key glows; one thin column of light over it, one thread of gold; no whale beside it, nothing, only dark water."""
    tk, KY = sea_piano(.34, (24,), 40, -10.)
    x = KY.x0 + 24.5
    BM = K.prim("cone", "bem", K.beam_mat("bma", (1, .66, .20), .30, 1.2), None, loc=(x, .6, 4.0), radius1=.75, radius2=.35, depth=8, vertices=60)
    BM.visible_shadow = False
    l = K.light("POINT", (x, -.4, 1.6), 120, (1, .54, .12), .2)
    l.visible_glossy = False
    VO = D.Voice(260)
    a = np.linspace(0, 1, 160)

    def anim(t, lt, u):
        tk(t)
        k = .5 + .5 * math.sin(lt * 4)
        KY.press(24, k)
        KY.glow(24, .7 + .7 * k)
        l.data.energy = 90 + 80 * k
        h = a * 5.5 * ease(seg(u, .08, .9))
        VO.set(np.column_stack([x + .35 * np.sin(h * 1.6 + lt) * np.minimum(1, h), .5 + .25 * np.cos(h * 1.3 + lt) * np.minimum(1, h), .1 + h]), t, .06, .030, 1., 20, 8)
        cam((lerp(1.0, 9.5, ease(u)), lerp(-5.0, -5.6, u), lerp(1.3, 2.5, u)), (lerp(8, x - .3, ease(u)), 1, lerp(1.0, 1.7, u)), 24, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_brush(S, T):
    """And what is the name of this note? Burghi brushes sand off the front of the glowing key with a little broom, like someone who digs out a tomb; under the sand there is brass."""
    tk, KY = sea_piano(.7, (4,), 9, -4.5)
    b = D.burghi()
    PL = K.empty("plt", (0, -2.56, -.33))
    K.prim("cube", "pl", D.BRASS(), PL, scale=(.36, .02, .20), size=2, bevel=.015)
    n = 900
    q = np.random.default_rng(5)
    A = np.column_stack([q.uniform(-.40, .40, n), q.uniform(-.24, .24, n)])
    SA = W.Dots(n, (.52, .38, .16), .02, "san")
    BR = K.empty("bro", (0, 0, 0))
    K.tube("br", [(0, 0, 0), (0, 0, .30)], .018, D.WOOD(), BR)
    K.prim("cube", "br", D.WOOD(), BR, loc=(0, 0, -.02), scale=(.10, .025, .03), size=2, bevel=.008)
    for i in range(14):
        K.tube("br", [(-.09 + .0138 * i, 0, -.04), (-.095 + .0146 * i, 0, -.14)], .006, D.MUST(), BR)
    l = K.light("POINT", (0, -3.4, .5), 26, (1, .60, .18), .2)
    l.visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        KY.glow(4, .5 + .2 * math.sin(lt * 4))
        xb = lerp(-.45, .45, u) + .16 * math.sin(lt * 11)
        zb = -.33 + .10 * math.sin(lt * 3)
        gone = np.clip((lerp(-.6, .62, u) - A[:, 0]) * 8, 0, 1)
        SA.set(np.column_stack([A[:, 0] + .25 * gone, -2.60 - .15 * gone, -.33 + A[:, 1] - 1.1 * gone ** 2]), .020 * (1 - .95 * gone))
        bu(T, t, lt, b, xb * .6 - .15, -1.35, -.05, z=.02, look=(xb, -.9), wide=.5, brow=.2, nod=.34, tilt=.06 * math.sin(lt * 5.5), arms=(1.3, 1.2), blink=lt - .9)
        BR.location, BR.rotation_euler = (xb, -2.72, zb + .12), (.25, .35 * math.sin(lt * 11), 0)
        cam((lerp(.9, -.4, ease(u)), lerp(-5.7, -5.1, u), lerp(.15, .35, u)), (0, -2.2, .28), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_number(S, T):
    """Fifty-two hertz. Out of the key rises a tuning fork of brass, as high as a house; between its prongs hangs the number 52 in gold; the fork swings and the water rings round it."""
    tk, KY = sea_piano(.6, (4,), 9, -4.5)
    F = K.empty("frk", (0, 1.0, 0))
    PR = []
    for s in (-1, 1):
        e = K.empty("prg", (0, 0, 1.3), F)
        K.tube("fk", [(0, 0, 0), (s * .55, 0, .10), (s * .92, 0, .50), (s * .95, 0, 1.1), (s * .95, 0, 3.6)], .115, D.BRASS(), e, [1.1, 1, 1, 1, .95])
        PR.append((e, s))
    K.tube("fk", [(0, 0, -.2), (0, 0, 1.35)], .125, D.BRASS(), F)
    cu = bpy.data.curves.new("n52", "FONT")
    cu.body, cu.size, cu.extrude, cu.bevel_depth, cu.align_x, cu.align_y = "52", 1.5, .09, .022, "CENTER", "CENTER"
    N_ = bpy.data.objects.new("n52", cu)
    bpy.context.scene.collection.objects.link(N_)
    cu.materials.append(K.pbr("n5m", (.95, .52, .08), .22, .6, coat=1., emit=(1, .42, .04), es=.42))
    N_.rotation_euler = (PI / 2, 0, 0)
    RG = [ring((1, .48, .06), 1. - .16 * i, .007) for i in range(5)]
    l = K.light("POINT", (0, -.6, 3.2), 90, (1, .56, .14), .3)
    l.visible_glossy = False
    K.light("AREA", (-3, -4.5, 5), 420, (1, .82, .50), 1.6, (0, 1, 2.6)).visible_glossy = False

    def anim(t, lt, u):
        tk(t)
        k = ease(seg(u, 0, .34))
        F.location.z = lerp(-5.2, 0, k)
        s = .035 * math.sin(lt * 60) * k
        for e, sd in PR:
            e.rotation_euler.y = sd * s
        q = ease(seg(u, .22, .45))
        N_.location = (0, .95, lerp(.5, 3.15, q))
        N_.scale = (max(.01, q) * (1 + .3 * abs(s)),) * 3
        N_.rotation_euler = (PI / 2, 0, .25 * math.sin(lt * 1.3))
        KY.glow(4, 1.0)
        for i, r in enumerate(RG):
            f = (lt * .6 + i / 5) % 1
            r.location, r.rotation_euler = (0, 1.1, 3.1), (PI / 2, 0, 0)
            r.scale = ((.9 + 4 * f) * q + 1e-4,) * 3
        cam((lerp(-2.6, 1.3, ease(u)), lerp(-6.6, -5.6, u), lerp(.8, 2.2, u)), (0, 1, lerp(1.6, 2.75, ease(u))), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_tag(S, T):
    """He has a number... and has no name?! Burghi with a cloakroom tag of brass on a string, '52' on it; he turns it over: the back is empty; he looks at us, then he puts it on his own chest, near the heart."""
    tk = D.studio(seed=7, sign=False)
    b = D.burghi()
    TG = K.empty("tag", (0, 0, 0))
    K.prim("cylinder", "tg", D.BRASS(), TG, rot=(PI / 2, 0, 0), radius=.13, depth=.02, vertices=70, bevel=.005)
    K.prim("torus", "tg", D.BRASS(), TG, loc=(0, 0, .145), rot=(PI / 2, 0, 0), major_radius=.026, minor_radius=.007, major_segments=30)
    K.tube("tg", [(0, 0, .16), (.03, 0, .26), (0, 0, .36)], .005, D.LEATH(), TG)
    cu = bpy.data.curves.new("n52", "FONT")
    cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = "52", .17, .006, "CENTER", "CENTER"
    N_ = bpy.data.objects.new("n52", cu)
    bpy.context.scene.collection.objects.link(N_)
    cu.materials.append(D.BLACK())
    N_.parent, N_.location, N_.rotation_euler = TG, (0, -.012, 0), (PI / 2, 0, 0)

    def anim(t, lt, u):
        tk(t)
        f = ease(seg(u, .36, .52))
        k = ease(seg(u, .72, .92))
        bu(T, t, lt, b, .05, .46, -.05, z=.02, look=(-.5 * (1 - f), lerp(-.5, 0, f) - .3 * k), wide=.4 + .4 * f, brow=lerp(.4, -.7, f), nod=.10 * (1 - f), tilt=.10 * f, arms=(1.45, 1.75 - .3 * k), blink=lt - 1.2)
        TG.location = Vector((-.26, -.24, 1.22)).lerp(Vector((-.03, .02, .98)), k)
        TG.rotation_euler = (0, .16 * math.sin(lt * 4) * (1 - k), PI * f)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.75, -1.45, u), lerp(1.42, 1.28, u)), (-.04, .2, 1.20), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_jars(S, T):
    """The scientists did not find a note like it in any place. An archive as deep as a street: shelves full of jars, in every jar a small green wave of a voice, in twos, in tens, in hundreds; on one shelf of its own, one jar, one gold wave."""
    K.world((.030, .042, .024), 1)
    K.prim("cube", "arf", D.WOOD(), None, loc=(0, 10, -.05), scale=(4, 16, .05), size=2)
    H_.gradient((0, 27, 0), (30, 16), [(0, (.02, .03, .015)), (.55, (.10, .20, .09)), (1, (.02, .06, .04))], 1.)
    gl = K.pbr("jgl", (.7, 1, .82), .04, coat=1., alpha=.14)
    wv = K.pbr("jwv", (.12, .60, .30), .4, emit=(.10, .85, .35), es=.75)
    J0 = V.lathe("ja", [(.085, 0), (.095, .02), (.095, .20), (.065, .235), (.068, .26)], gl, None, n=30)
    W0 = K.tube("jw", [(-.07 + .14 * i / 23, 0, .115 + .035 * math.sin(i * .95) * math.sin(PI * i / 23)) for i in range(24)], .006, wv)
    C0 = K.prim("cylinder", "jc", D.WOOD(), None, loc=(0, 0, .27), radius=.062, depth=.03, vertices=24)
    ds = [(J0.data, 0), (W0.data, 0), (C0.data, .27)]
    for o in (J0, W0, C0):
        o.location = (0, 0, -30)
    q = random.Random(6)
    for s in (-1, 1):
        for j in range(5):
            K.prim("cube", "sh", D.WOOD(), None, loc=(s * 1.55, 10.5, .12 + .55 * j), scale=(.22, 11, .02), size=2)
            for i in range(66):
                for m, dz in ds:
                    o = bpy.data.objects.new("jr", m)
                    bpy.context.scene.collection.objects.link(o)
                    o.location, o.rotation_euler = (s * (1.50 + .06 * (i % 2)), .1 + .32 * i, .14 + .55 * j + dz), (0, 0, s * -1.0)
        for i in range(8):
            K.prim("cube", "sh", D.WOOD(), None, loc=(s * 1.55, .0 + 3 * i, 1.4), scale=(.24, .04, 1.45), size=2, bevel=.01)
    for i in range(5):
        K.light("POINT", (0, 1.5 + 4.2 * i, 2.7), 34, (1, .72, .36), .2).visible_glossy = False
    TB = K.empty("ped", (0, 2.7, 0))
    V.lathe("pe", [(.26, 0), (.26, .05), (.07, .12), (.06, .80), (.20, .88), (.20, .92), (0, .92)], D.BRASS(), TB, n=60)
    o = bpy.data.objects.new("jr", J0.data)
    bpy.context.scene.collection.objects.link(o)
    o.location, o.scale = (0, 2.7, .92), (1.7,) * 3
    VO = D.Voice(120)
    l = K.light("POINT", (0, 2.45, 1.15), 5, (1, .54, .12), .05)
    l.visible_glossy = False
    z = D.ziad((.72, 3.1, 0), -.75)
    a = np.linspace(-1, 1, 60)

    def anim(t, lt, u):
        k = .5 + .5 * math.sin(lt * 4)
        l.data.energy = 4 + 5 * k
        VO.set(np.column_stack([.125 * a, 2.70 + 0 * a, 1.12 + 0 * a]), t, .045, .012, lambda q: math.sin(PI * q), 14, 8)
        zi(T, t, z, (.36, -.40, 1.16, -1.4, .4), None, 1., brows=.1, pitch=.22, yaw=.05, blink=lt - 1.6)
        cam((lerp(-.95, .25, ease(u)), lerp(-1.2, .55, ease(u)), lerp(2.1, 1.35, u)), (.08, 2.9, lerp(1.1, 1.26, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim
