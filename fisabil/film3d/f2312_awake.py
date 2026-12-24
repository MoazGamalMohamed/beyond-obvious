"""FILM 23, scene 12: good morning, groom.

Lines: (drops; a tiny breath) 0 B his eye shines! He sees me! | 1 Z he needs about a day, until his whole body comes back | 2 B a day? I need two days after every nap | 3 Z look: his leg moves | 4 B come on, groom! The suit is ready, and the cake... has melted | (the frog hops the other way, fast) 5 B where to?! The wedding is this way! |
6 Z let him. He has not been to the bathroom... since autumn! | 7 B all these months?! What a hero! | (a very long trickle behind a bush; a sigh) 8 Z and there is not one scratch in him. As if the winter had not been
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import store as I
    import taiga as A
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
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Forest Society"), (6, 6, "Forest Society"), (8, 8, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .52
    m4 = w(4) + (e(4) - w(4)) * .60
    m8 = w(8) + (e(8) - w(8)) * .48
    return [dict(t0=0, f=live(s_breath)), dict(t0=w(0) - .3, f=live(s_eye)), dict(t0=m0, f=live(s_sees)), dict(t0=w(1) - .3, f=live(s_day)), dict(t0=w(2) - .3, f=live(s_nap)), dict(t0=w(3) - .3, f=live(s_leg)), dict(t0=w(4) - .3, f=live(s_suit)), dict(t0=m4, f=live(s_melted)), dict(t0=e(4) + .1, f=live(s_off)),
            dict(t0=w(5) - .3, f=live(s_thisway)), dict(t0=w(6) - .3, f=live(s_let)), dict(t0=w(7) - .3, f=live(s_hero)), dict(t0=e(7) + .1, f=live(s_bush)), dict(t0=w(8) - .3, f=live(s_scratch)), dict(t0=m8, f=live(s_asif))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def flower(p, s=1., i=0):
    """A small spring flower of saffron or cream with a green stem."""
    E = K.empty("fw", p)
    E.scale, E.rotation_euler.z = (s,) * 3, i * 1.3
    K.tube("fw", [(0, 0, 0), (.01, 0, .06), (.0, -.01, .12)], .006, mat("fwg", (.10, .27, .04), .7), E)
    m = mat("fwp%d" % (i % 2), ((.86, .52, .04), (.86, .78, .50))[i % 2], .6, sss=.1)
    for j in range(6):
        a = j * PI / 3
        K.prim("uv_sphere", "fw", m, E, loc=(.026 * math.cos(a), -.012 + .026 * math.sin(a), .124), scale=(.018, .018, .006), segments=14, ring_count=8)
    K.prim("uv_sphere", "fw", mat("fwc", (.62, .30, .03), .7), E, loc=(0, -.012, .128), radius=.012, segments=12, ring_count=8)
    return E


def glade(seed=1, k=1., snow=6, look="spring", clear=2.0, near=3.4, trees=12, flowers=26):
    """The clearing in the first warm day: green ground, last patches of snow, small flowers."""
    h = X.wood("green", look, k, seed, trees=trees, clear=clear, near=near)
    q = random.Random(seed + 40)
    for i in range(snow):
        a, r = q.uniform(.2, 2.9), q.uniform(1.4, 3.4)
        x, y = r * math.cos(a), .6 + r * math.sin(a)
        X.patch(loc=(x, y, h(x, y)), scale=(q.uniform(.25, .6), q.uniform(.2, .4), .055), segments=40, ring_count=20)
    for i in range(flowers):
        a, r = q.uniform(0, 6.28), q.uniform(.75, 3.2)
        x, y = r * math.cos(a), .5 + r * math.sin(a)
        if y > -.75:
            flower((x, y, h(x, y)), q.uniform(.8, 1.4), i)
    return h


def bed(c, h, seed=4, n=36, r_=.42):
    q = random.Random(seed)
    for i in range(n):
        a, r = q.uniform(0, 6.28), .45 + .55 * q.random() ** .6
        x, y = c[0] + r_ * r * math.cos(a), c[1] + .8 * r_ * r * math.sin(a)
        X.leaf(None, (x, y, h(x, y) + .03 + .05 * q.random()), q.uniform(.09, .13), (0, 1, 3, 4)[i % 4], rot=(-.5 * math.sin(a), .5 * math.cos(a), a), seed=i)


DW = lambda: K.pbr("dpw", (.75, .88, .66), .02, coat=1., emit=(.8, .9, .6), es=.12)


def s_breath(S, T):
    """Drops run down him, the white leaves his skin from the front to the back, he is brown and wet and shines; and then the flanks lift, once, a tiny breath: a small cloud in the cold air."""
    h = glade(51, 1., 7)
    bed((0, .28), h, 5)
    F = X.Frog((0, .05, h(0, 0) + .02), .75, 1.0)
    DP = [K.prim("uv_sphere", "dp", DW(), None, segments=16, ring_count=10) for _ in range(16)]
    r_ = np.random.default_rng(3).random((16, 4))
    CL = [K.prim("uv_sphere", "cl", X.PUFF(.32), None, segments=26, ring_count=16) for _ in range(5)]
    X.thin(*CL)
    A.key(1.1, (0, .1, .35))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .75))
        b = seg(u, .74, .82) - seg(u, .84, .98)
        F.set(ice=lerp(.8, .22, k), breathe=0, squash=1 + .07 * b)
        for i, d in enumerate(DP):
            f = (lt * .7 + r_[i, 0]) % 1
            a = 6.28 * r_[i, 1]
            d.location = (.20 * math.cos(a), .05 + .20 * math.sin(a), h(0, 0) + .02 + .20 * (1 - f * f))
            s = .008 + .008 * r_[i, 2]
            d.scale = (s, s, s * 1.4)
        for i, o in enumerate(CL):
            f = seg(u, .82 + .015 * i, 1.0)
            dx = Vector((math.sin(.75), -math.cos(.75), .2))
            o.location = Vector((.21, -.17, h(0, 0) + .21)) + dx * (.05 + .30 * f + .03 * i) + Vector((0, 0, .10 * f))
            s = (.02 + .055 * f + .008 * i) * (1 - f) ** .4 if f > 0 else 1e-4
            o.scale = (s, s, s * .8)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.25, -.95, u), lerp(.60, .34, u)), (.03, .02, lerp(.18, .20, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_eye(S, T):
    """His eye shines! Very near: the pearl-white eye; in it a thread of gold, that grows from the middle outwards; the small light jumps into it; the pupil finds you."""
    h = glade(52, .95, 4)
    F = X.Frog((0, .35, h(0, .3)), .62, 2.7)
    X.leaf(None, (.42, .60, h(.4, .5) + .16), .40, 0, rot=(.5, .4, .4), seed=2)
    X.leaf(None, (-.55, .75, h(-.5, .7) + .10), .40, 1, rot=(.3, -.3, 2.), seed=5)
    A.key(1.1, (.1, 0, .7))
    LS = K.light("AREA", (.8, -1.8, 1.6), 50, (1, .86, .55), .4, (.2, 0, .6))
    LS.visible_glossy = True

    def anim(t, lt, u):
        k = ease(seg(u, .10, .60))
        F.set(ice=lerp(.52, .0, k), look=(lerp(0, -.12, seg(u, .7, .85)), .0), breathe=lt * 2)
        cam((lerp(1.05, .55, ease(u)), lerp(-1.35, -1.15, u), lerp(.95, .82, u)), (lerp(.30, .28, u), -.02, lerp(.66, .68, u)), 34, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_sees(S, T):
    """He sees me! From the frog's place: Burghi's huge face comes down from the sky, upside down almost, waves with a claw; behind it Ziad smiles."""
    h = glade(53, 1.05, 3)
    b = X.burghi(wool=False)
    z = X.ziad((0, 0, 0), 0, cap=False)
    for i, (x, a) in enumerate(((-.62, .5), (.66, 2.4), (.40, 1.2))):
        X.leaf(None, (x, -.55, h(x, -.5) + .08), .22, (0, 1, 3)[i], rot=(.6, .3, a), seed=i)
    A.key(1.05, (0, .2, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .22))
        g = math.sin(lt * 9)
        bu(T, t, lt, b, .08, .30, .05, z=h(0, .3) - .30, look=(-.05, -.45), wide=1.1, brow=1, tilt=lerp(-.25, .12, k) + .02 * g, arms=(lerp(1.0, 2.3, k) + .22 * g, 1.3), blink=lt - 1.)
        b.rotation_euler.x = lerp(.05, .24, k)
        z.location, z.rotation_euler = (-.75, 1.15, h(-.7, 1.1)), (0, 0, .35)
        zi(T, t, z, (.26, -.22, .98, .2, .3), (-.26, -.22, .98, .2, .3), 1, yaw=.1, pitch=.22, brows=.8, blink=9)
        cam((lerp(-.25, .18, u), lerp(-1.25, -1.15, u), .22), (lerp(-.05, .02, u), .3, lerp(.88, .82, u)), 21, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_day(S, T):
    """He needs about a day, until his whole body comes back. The clearing in quick time: the sun wheels over it, tree shadows sweep over the ground like clock hands, patches of snow shrink, flowers shoot up round the frog; he only breathes."""
    h = X.wood("green", "spring", .55, 54, trees=12, clear=2.2, near=3.6)
    F = X.Frog((0, .30, h(0, .3)), .35, .95)
    q = random.Random(3)
    FW, SP = [], []
    for i in range(34):
        a, r = q.uniform(0, 6.28), q.uniform(.42, 2.4)
        x, y = r * math.cos(a), .4 + .8 * r * math.sin(a)
        FW.append((flower((x, y, h(x, y)), 1, i), q.uniform(1.0, 1.7), q.uniform(.1, .7)))
    for i in range(12):
        a, r = q.uniform(0, 6.28), q.uniform(.8, 3.)
        x, y = r * math.cos(a), .5 + r * math.sin(a)
        SP.append((X.patch(loc=(x, y, h(x, y)), segments=36, ring_count=18), q.uniform(.3, .6)))
    SU = K.light("SUN", (0, 0, 10), 3.5, (1, .80, .48), .03, (0, 0, 0))
    b = X.burghi()

    def anim(t, lt, u):
        a = lerp(-1.15, 1.15, u)
        SU.rotation_euler = (.55, a, 0)
        SU.data.energy = 4.0 * math.cos(a) ** .6
        F.set(ice=lerp(.5, 0, seg(u, .1, .6)), breathe=lt * 6)
        for e, s, p in FW:
            e.scale = (max(.001, s * ease(seg(u, p, p + .25))),) * 3
        for o, s in SP:
            k = 1 - ease(seg(u, .05, .85))
            o.scale = (s * k + 1e-3, .7 * s * k + 1e-3, .06 * k + 1e-3)
        bu(T, t, lt, b, .75, .95, -.4 + .1 * math.sin(lt * 9), z=h(.7, .9), look=(-.4, -.3), wide=.4, brow=lerp(.6, -.4, u), tilt=.05 * math.sin(lt * 11), arms=(1.0 + .3 * math.sin(lt * 8), 1.0), blink=9)
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.9, -1.7, u), lerp(1.25, .85, u)), (.10, .5, lerp(.42, .44, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nap(S, T):
    """A day? I need two days after every nap. In a hammock of a scarf between two birches: Burghi, a sleeping mask of two leaves, one claw hanging; he lifts one leaf, looks out, lets it fall."""
    h = glade(55, 1., 4, near=4.4)
    for s in (-1, 1):
        X.birch((s * 1.22, .75, h(s * 1.2, .7)), 4.6, "green", 7 + s)
    sc = mat("scf", (.66, .24, .03), .95, bump=1.2, bscale=26)
    n, m = 40, 12
    HM = K.mesh("hm", [(0, 0, 0)] * (n * m), [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], sc, None)
    HM.modifiers.new("s", "SOLIDIFY").thickness = .02
    b = X.burghi(hat=False)
    HD = bpy.data.objects["b_head"]
    LV = [X.leaf(HD, (s * .125, -.32, .27), .15, (1, 0)[s > 0], rot=(PI / 2, s * .5, s * .10), seed=s + 3) for s in (-1, 1)]
    A.key(1.1, (0, .5, 1.0))

    def anim(t, lt, u):
        sw = .10 * math.sin(lt * 1.7)
        V_ = []
        for i in range(n):
            f = i / (n - 1)
            for j in range(m):
                g = j / (m - 1) - .5
                wd = .16 + .62 * math.sin(PI * f) ** .7
                zz = 1.42 - .78 * math.sin(PI * f) ** .8 + 1.1 * (g * wd) ** 2
                V_.append((-1.16 + 2.32 * f, .75 + g * wd + sw * math.sin(PI * f), zz))
        HM.data.vertices.foreach_set("co", np.array(V_, np.float32).ravel())
        HM.data.update()
        bu(T, t, lt, b, .42, .72 + sw, 0, z=.84, look=(-.2, -.1), wide=.3, brow=-.3, tilt=.0, arms=(.5, 1.5), blink=9)
        b.location = (.42, .66 + sw, .86)
        b.rotation_euler = (-.10, -1.18, 0)
        k = ease(seg(u, .25, .40)) - ease(seg(u, .72, .82))
        LV[0].rotation_euler = (PI / 2 - 1.3 * k, -.5, -.10)
        LV[0].location = (-.125, -.32 - .08 * k, .27 + .16 * k)
        cam((lerp(-.7, .4, ease(u)), lerp(-1.75, -1.55, u), lerp(1.45, 1.25, u)), (lerp(-.10, -.05, u), .7, lerp(.95, .92, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_leg(S, T):
    """Look: his leg moves. From behind and near: the long folded leg twitches; stretches, toe by toe, like somebody waking; pushes a leaf away; Ziad's finger draws back."""
    h = glade(56, 1., 4)
    bed((0, .30), h, 6)
    F = X.Frog((0, .20, h(0, .2) + .01), PI - .85, 1.5)
    LF = X.leaf(None, (0, 0, 0), .16, 1, seed=4)
    z = X.ziad((-.95, 1.05, h(-.9, 1.) - .52), .9, cap=False)
    A.key(1.1, (0, .1, .4))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .62)) * .55 + .10 * max(0, math.sin(24 * u)) * (u < .25)
        F.set(ice=0, breathe=lt * 4, leap=k)
        F.E.location = (0, .20, h(0, .2) + .01)
        LF.location = (-.30 - .22 * k * 2, -.12 - .10 * k, h(0, 0) + .06 + .10 * math.sin(PI * min(1, k * 1.8)))
        LF.rotation_euler = (3 * k, .3, .6)
        zi(T, t, z, (.16, -.44, lerp(.80, .98, ease(seg(u, .35, .5))), .1, .1), (-.24, -.24, .96, .2, .4), 1, yaw=-.1, pitch=.34, brows=1, blink=lt - 1.)
        cam((lerp(-.95, .15, ease(u)), lerp(-1.25, -1.35, u), lerp(.42, .62, u)), (lerp(-.12, -.05, u), .25, lerp(.24, .30, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_suit(S, T):
    """Come on, groom! The suit is ready. Burghi at an ironing board of bark: a steaming little iron of brass over a bow tie no longer than a finger; on a twig hanger behind him a jacket for a frog."""
    h = glade(57, 1.05, 4)
    b = X.burghi()
    K.prim("cube", "ib", X.WALN(), None, loc=(.15, -.05, .72), scale=(.52, .16, .018), size=2, bevel=.015)
    for s in (-1, 1):
        K.tube("ib", [(.15 + s * .30, -.05, .71), (.15 - s * .26, -.05, h(0, 0))], .018, X.BRASS(), None)
    X.tie(None, (.30, -.14, .765), .85, rot=(-PI / 2 + .5, 0, 0))
    IR = K.empty("ir", (0, 0, 0))
    K.prim("cone", "ir", X.BRASS(), IR, loc=(0, 0, .045), scale=(1.5, .75, 1), radius1=.075, radius2=.045, depth=.08, vertices=40, bevel=.006)
    K.tube("ir", [(-.05, 0, .09), (-.04, 0, .16), (.05, 0, .16), (.06, 0, .09)], .012, X.WALN(), IR)
    ST = [K.prim("uv_sphere", "stm", X.PUFF(.28), None, segments=22, ring_count=14) for _ in range(8)]
    X.thin(*ST)
    HG = K.empty("hg", (-.62, .55, 1.32))
    K.tube("hg", [(-1.2, .6, 1.62), (-.6, .55, 1.56), (.1, .6, 1.62)], .018, X.WALN(), None)
    K.tube("hg", [(0, 0, .24), (.02, 0, .16), (0, 0, .10), (-.14, 0, .02), (.14, 0, .02), (0, 0, .10)], .008, X.STEEL(), HG)
    jk = mat("jkt", (.045, .13, .085), .8, bump=.5, bscale=30)
    V.lathe("jk", [(.05, .06), (.12, .03), (.155, -.05), (.15, -.20), (.17, -.30)], jk, HG, n=44, sy=.45)
    for s in (-1, 1):
        K.tube("jk", [(s * .12, 0, .02), (s * .20, -.02, -.09), (s * .23, -.05, -.20)], .042, jk, HG, [1.1, 1, .9])
        K.mesh("jk", [(0, -.075, -.12), (s * .055, -.074, .05), (s * .085, -.068, -.03)], [(0, 1, 2)], X.CREAM(), HG, smooth=False)
    A.key(1.05, (0, .2, 1.))

    def anim(t, lt, u):
        g = math.sin(lt * 4)
        IR.location = (.02 + .16 * g - .10, -.12, .742)
        for i, o in enumerate(ST):
            f = (lt * .8 + i / 8) % 1
            o.location = (IR.location.x + .06 * math.sin(5 * f + i), -.12, .80 + .45 * f)
            s = (.02 + .05 * f) * (1 - f) + 1e-4
            o.scale = (s, s, s)
        HG.rotation_euler = (0, .08 * math.sin(lt * 2.2), .15 * math.sin(lt * 1.5))
        bu(T, t, lt, b, .02, .42, .05 + .05 * g, z=h(0, .4), look=(.1 * g, lerp(-.5, .1, seg(u, .5, .7))), wide=.7, brow=.9, tilt=.04 * g, arms=(1.35 + .12 * g, lerp(1.2, 2.2, ease(seg(u, .5, .7)))), blink=lt - .9)
        cam((lerp(.75, -.5, ease(u)), lerp(-1.7, -1.6, u), lerp(1.15, 1.3, u)), (lerp(.05, -.12, u), .3, lerp(1.02, 1.08, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_melted(S, T):
    """And the cake... has melted. The camera goes along his shocked look to the tree stump: a wide cream puddle, the top tier swims in it like an island with its two little figures; a snail drinks at the shore."""
    h = glade(58, 1.05, 4)
    b = X.burghi()
    K.prim("cylinder", "st", X.WALN(), None, loc=(.35, .0, h(.3, 0) + .22), radius=.46, depth=.46, vertices=80, bevel=.02)
    zt = h(.3, 0) + .455
    cr = K.pbr("bck2", (.76, .66, .42), .25, coat=.7, sss=.1)
    q = random.Random(3)
    for i in range(9):
        a = i * .7
        K.prim("uv_sphere", "pd", cr, None, loc=(.35 + .22 * math.cos(a), .22 * math.sin(a), zt), scale=(q.uniform(.18, .27), q.uniform(.16, .25), .022), segments=40, ring_count=18)
    for i in range(8):
        a = -2.8 + .36 * i
        l = q.uniform(.10, .34)
        K.tube("pd", [(.35 + .44 * math.cos(a), .44 * math.sin(a), zt + .005), (.35 + .475 * math.cos(a), .475 * math.sin(a), zt - .05), (.35 + .478 * math.cos(a), .478 * math.sin(a), zt - l)], .030, cr, None, [1, .9, 1.15])
    TP = K.empty("tp", (0, 0, 0))
    K.prim("cylinder", "tp", cr, TP, loc=(0, 0, .05), radius=.13, depth=.10, vertices=60, bevel=.03)
    G = X.Frog((0, 0, 0), 0, .24, simple=True)
    G.E.parent, G.E.location = TP, (0, 0, .10)
    SN = K.empty("snl", (.02, -.30, zt))
    K.tube("snl", [(-.10, 0, .015), (0, 0, .022), (.09, 0, .03), (.125, 0, .065)], .020, K.pbr("snb", (.42, .32, .14), .4, coat=.8, sss=.1), SN, [.4, 1, 1, .8])
    K.tube("snl", [(-.03 + (.055 - .0075 * j) * math.cos(j * .85), 0, .075 + (.055 - .0075 * j) * math.sin(j * .85)) for j in range(8)], .030, K.pbr("sns", (.50, .20, .035), .3, coat=.9), SN, [.7, .9, 1, 1, .9, .8, .7, .5])
    for s in (-1, 1):
        K.tube("snl", [(.125, 0, .07), (.15, s * .015, .11)], .004, X.WALN(), SN)
    A.key(1.1, (0, .1, .8))

    def anim(t, lt, u):
        TP.location = (.42 + .06 * math.sin(lt * .8), .06, zt + .012)
        TP.rotation_euler = (.10 * math.sin(lt * 1.3), .16 + .06 * math.sin(lt * 1.1), lt * .3)
        G.set(ice=0, look=(.3 * math.sin(lt), 0), breathe=lt * 3)
        SN.location.x = .02 + .05 * u
        g = math.sin(lt * 22) * .01
        bu(T, t, lt, b, -.42 + g, .42, .5, z=h(-.4, .4), look=(.5, -.4), wide=1.1, brow=lerp(.9, -.9, seg(u, .3, .6)), tilt=lerp(.0, .14, seg(u, .4, .7)), arms=(lerp(2.0, .7, seg(u, .35, .6)), lerp(2.0, .7, seg(u, .35, .6))), blink=9)
        cam((lerp(-.7, .55, ease(u)), lerp(-1.75, -1.45, u), lerp(1.35, 1.02, u)), (lerp(-.15, .18, ease(u)), .1, lerp(.95, .68, ease(u))), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_off(S, T):
    """The frog hops the other way, fast. Low, along the ground: hop, hop, hop, with ever longer leaps, over leaves, through a flower, past the arch of branches with the bow; the camera hardly keeps up."""
    h = glade(59, 1.05, 3, near=4.2, flowers=50)
    F = X.Frog((0, 0, 0), .9, .95)
    b = X.burghi()
    A.key(1.1, (.6, .1, .5))

    def anim(t, lt, u):
        n = 5
        k = (u * n) % 1
        i = int(u * n)
        x = lerp(-1.3, 2.4, (i + ease(seg(k, .12, .88))) / n)
        y = lerp(.55, -.25, u)
        fl = seg(k, .12, .88)
        F.E.location = (x, y, h(x, y) + .42 * 4 * fl * (1 - fl))
        F.E.rotation_euler = (lerp(-.35, .35, fl) * (0 < fl < 1), 0, 1.15)
        F.set(ice=0, leap=math.sin(PI * fl) ** .6, breathe=lt * 8)
        bu(T, t, lt, b, -1.35, 1.1, .9, z=h(-1.3, 1.1), look=(.6, -.1), wide=1.1, brow=1, tilt=.1, arms=(2.2, 2.4), blink=9)
        cam((x + lerp(-.2, .35, u), lerp(-1.45, -1.75, u), lerp(.30, .42, u)), (x + .05, y, h(x, y) + .28), 22, roll=.08 * math.sin(lt * 5))
        return {}
    return anim


def arch(c=(0, 1.4), h=None):
    """The wedding arch: two bent birch branches, leaves, a big bow, lanterns."""
    for s in (-1, 1):
        K.tube("ar", [(c[0] + s * .72, c[1], h(*c)), (c[0] + s * .74, c[1], 1.0), (c[0] + s * .52, c[1], 1.75), (c[0], c[1], 2.05)], .035, X.CREAM(), None, [1.2, 1, .9, .8])
    q = random.Random(5)
    for i in range(110):
        f = q.uniform(-1, 1)
        a = PI / 2 - f * 1.75
        x, z_ = .74 * math.cos(a), 1.32 + .74 * math.sin(a) if abs(f) < .9 else q.uniform(.3, 1.2)
        X.leaf(None, (c[0] + x + q.uniform(-.05, .05), c[1] + q.uniform(-.07, .07), z_), .085, (2, 2, 4, 0)[i % 4], rot=(q.uniform(-1, 1), q.uniform(-1, 1), a), seed=i)
    X.tie(None, (c[0], c[1] - .10, 2.02), 2.3)


def s_thisway(S, T):
    """Where to?! The wedding is this way! Burghi between the leaf arch and the empty road; he turns with both arms like a policeman, points into the arch, again, again, like a signpost in a storm."""
    h = glade(60, 1.05, 3)
    arch((-.35, 1.15), h)
    b = X.burghi()
    A.key(1.05, (0, .3, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 10)
        s = 1 if (lt * 1.2) % 1 < .5 else -1
        bu(T, t, lt, b, .22 + .02 * g, .20, .25 * s, z=h(.2, .2) + .03 * abs(g), look=(.6, -.2), wide=1.1, brow=1, tilt=.08 * g, arms=(2.0 + .45 * g, 1.6), blink=9)
        cam((lerp(.85, -.35, ease(u)), lerp(-1.95, -2.1, u), lerp(.65, .95, u)), (lerp(.0, -.05, u), .4, lerp(1.08, 1.12, u)), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_let(S, T):
    """Let him. He has not been to the bathroom since autumn! Ziad's hand on Burghi's shoulder; he bends and whispers it behind his other hand; behind them the frog storms through the picture from left to right."""
    h = glade(61, 1.05, 4)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0, cap=False)
    F = X.Frog((0, 0, 0), PI / 2, .85)
    A.key(1.05, (0, .2, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 1.8)
        z.location, z.rotation_euler = (-.34, .32, h(-.3, .3)), (0, .04, .30)
        zi(T, t, z, (.40, -.18, 1.12, .2, .3), (.06, -.34, lerp(1.10, 1.46, ease(seg(u, .25, .45))), .0, .2), 1, yaw=lerp(.35, .0, seg(u, .5, .7)), pitch=.06, tilt=.06, brows=.9, blink=lt - 1.3)
        bu(T, t, lt, b, .40, .30, -.15, z=h(.4, .3), look=(lerp(.5, -.45, seg(u, .2, .4)), .15), wide=lerp(.5, 1.15, seg(u, .55, .75)), brow=1, tilt=-.06 + .02 * g, arms=(1.1, 1.1), blink=lt - .8)
        k = (u * 4) % 1
        x = lerp(-2.6, 2.8, (int(u * 4) + k) / 4)
        F.E.location = (x, 1.5, h(x, 1.5) + 1.3 * k * (1 - k))
        F.set(ice=0, leap=math.sin(PI * k) ** .6)
        cam((lerp(-.55, .55, ease(u)), lerp(-1.75, -1.55, u), lerp(1.45, 1.30, u)), (lerp(-.02, .06, u), .3, lerp(1.24, 1.22, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hero(S, T):
    """All these months?! What a hero! Burghi takes off his top hat, presses it to his chest, his eyes shine; the hat brim trembles; one oil tear."""
    h = glade(62, 1.05, 4)
    b = X.burghi(hat=False)
    HT = K.empty("ht", (0, 0, 0))
    V.lathe("ht", [(.32, 0), (.33, .012), (.30, .025), (.205, .03), (.20, .07), (.215, .30), (.205, .32), (0, .32)], mat("htm", (.085, .040, .020), .85, bump=.5, bscale=40), HT, n=70)
    K.prim("cylinder", "ht", mat("htb", (.62, .24, .03), .8), HT, loc=(0, 0, .075), radius=.208, depth=.055, vertices=70)
    X.leaf(HT, (.17, -.12, .12), .10, 0, rot=(1.2, .3, .6), seed=2)
    TR = K.prim("uv_sphere", "tr", K.pbr("trm", (.30, .20, .06), .05, coat=1.), None, segments=18, ring_count=12)
    A.key(1.05, (0, .2, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .35))
        s = math.sin(lt * 24) * .008 * k
        bu(T, t, lt, b, .0, .42, .06, z=h(0, .4), look=(.25, .2), wide=.9, brow=1, tilt=.09 + s, arms=(lerp(1.0, .8, k), lerp(2.7, 1.42, k)), blink=lt - 1.5)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        a = hd @ Vector((0, .02, .33))
        c = Vector((.12, .06, h(0, .4) + .60))
        HT.location = a.lerp(c, k) + Vector((s, 0, .10 * math.sin(PI * k)))
        HT.rotation_euler = (.30 * k, .15 * k, 0)
        f = seg(u, .55, .95)
        TR.location = hd @ Vector((-.16, -.285 + .04 * f, lerp(.17, .03, f)))
        q = .016 * seg(u, .5, .58)
        TR.scale = (q + 1e-4, q + 1e-4, 1.4 * q + 1e-4)
        cam((lerp(.6, -.35, ease(u)), lerp(-1.55, -1.25, u), lerp(1.30, 1.38, u)), (lerp(.03, .0, u), .3, lerp(1.18, 1.24, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bush(S, T):
    """A very long trickle behind a bush. A round bush, very still; only two flowers in front of it tremble; Ziad and Burghi stand with their backs to it and study the sky; birds fall silent; over the bush a small sigh rises: a cloud."""
    h = glade(63, 1.05, 4, near=4.6)
    q = random.Random(7)
    for i in range(300):
        a, b_ = q.uniform(0, 6.28), math.asin(q.uniform(-.1, 1))
        r = q.uniform(.80, 1.0)
        X.leaf(None, (.05 + .52 * r * math.cos(a) * math.cos(b_), .95 + .36 * r * math.sin(a) * math.cos(b_), h(0, .9) + .06 + .56 * r * math.sin(b_)), .095, (2, 2, 2, 4)[i % 4], rot=(q.uniform(-1, 1), q.uniform(-1, 1), a), seed=i)
    K.prim("uv_sphere", "bs", mat("bsh", (.035, .085, .02), .95), None, loc=(.05, .95, h(0, .9) + .22), scale=(.46, .32, .38), segments=34, ring_count=22)
    FL = [flower((-.12, .42, h(0, .4)), 1.6, 0), flower((.22, .40, h(.2, .4)), 1.5, 1)]
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0, cap=False)
    SG = [K.prim("uv_sphere", "sg", X.PUFF(.32), None, segments=26, ring_count=16) for _ in range(5)]
    X.thin(*SG)
    A.key(1.05, (0, .4, .9))

    def anim(t, lt, u):
        g = math.sin(lt * 1.9)
        z.location, z.rotation_euler = (-1.02, .60, h(-1., .6)), (0, 0, -.25)
        zi(T, t, z, (.10, .20, .92, .2, .3), (-.10, .20, .92, .2, .3), 1, yaw=-.35 + .15 * g, pitch=-.24, brows=.9, blink=9)
        bu(T, t, lt, b, 1.02, .55, .35, z=h(1., .5), look=(.4 * g, .6), wide=.5, brow=.9, tilt=.08 * g, arms=(.7, .7), blink=lt - 1.6)
        tr = (u < .78)
        for i, f in enumerate(FL):
            f.rotation_euler = (.10 * math.sin(lt * 34 + i) * tr, .08 * math.sin(lt * 29 + 2 * i) * tr, i)
        for i, o in enumerate(SG):
            f = seg(u, .82 + .02 * i, 1.05)
            o.location = (.05 + .08 * math.sin(i * 2.), .95, h(0, .9) + .72 + .45 * f + .03 * i)
            s = (.05 + .10 * f) * (f > 0) + 1e-4
            o.scale = (s, s, s * .75)
        cam((lerp(-.6, .5, ease(u)), lerp(-1.75, -1.9, u), lerp(.62, .85, u)), (0, .7, lerp(.72, .82, u)), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_scratch(S, T):
    """And there is not one scratch in him. The groom on Ziad's flat hand, relieved, eyes half closed; Ziad turns the hand, light runs over his skin; Burghi with his watchmaker's glass looks into every fold."""
    h = glade(64, 1.05, 3)
    z = X.ziad((0, 0, 0), 0, cap=False)
    b = X.burghi()
    F = X.Frog((0, 0, 0), .3, .52)
    LN = K.empty("mg", (0, 0, 0))
    K.prim("torus", "mg", X.BRASS(), LN, rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.012, major_segments=50)
    X.thin(K.prim("cylinder", "mg", K.pbr("mgg", (.85, .95, .75), .02, coat=1., alpha=.12), LN, rot=(PI / 2, 0, 0), radius=.095, depth=.01, vertices=50))
    K.tube("mg", [(0, 0, -.10), (0, 0, -.26)], .014, X.WALN(), LN)
    A.key(1.1, (0, .1, 1.2))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.36, .38, h(-.3, .3)), (0, 0, .25)
        g = math.sin(lt * 1.6)
        zi(T, t, z, (.30, -.36, 1.17 + .015 * g, .0, .0), (-.24, -.26, 1.0, .2, .4), 1, yaw=.28, pitch=.16, brows=.7, blink=lt - 1.2)
        bpy.context.view_layer.update()
        P = z.matrix_basis @ Vector((.31, -.40, 1.215 + .015 * g))
        F.E.location, F.E.rotation_euler.z = P, .1 + .9 * math.sin(lt * .9)
        F.set(ice=0, lid=.55 + .45 * (math.sin(lt * 2.2) > .9), breathe=lt * 3)
        bu(T, t, lt, b, .56, .30, -.55, z=h(.5, .3), look=(-.4, .05), wide=.7, brow=.5, tilt=.04 * g, arms=(1.75, 1.0), blink=lt - 1.)
        bpy.context.view_layer.update()
        LN.location = claw(-1) + Vector((-.03, -.08, .22))
        cam((lerp(.55, -.45, ease(u)), lerp(-1.45, -1.25, u), lerp(1.35, 1.42, u)), (lerp(.06, .0, u), .1, lerp(1.25, 1.27, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_asif(S, T):
    """As if the winter had not been. The camera lifts from the hand with the small frog, back and up: the clearing, green, full of yellow flowers, the arch, the light in long beams; on a stone the last lump of snow slides off."""
    h = glade(65, 1.15, 2, near=4.2, trees=15, flowers=80)
    arch((.75, 1.9), h)
    z = X.ziad((-.30, .55, h(-.3, .5)), .1, cap=False)
    b = X.burghi()
    F = X.Frog((0, 0, 0), .1, .52)
    n = 110
    D_ = W.Dots(n, (1, .80, .36), .8, "pol")
    r_ = np.random.default_rng(4).random((n, 5))
    A.key(1.0, (0, .3, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 1.6)
        zi(T, t, z, (.26, -.42, 1.22 + .02 * g, .0, .0), (-.24, -.26, 1.0, .2, .4), 1, yaw=lerp(.2, -.1, u), pitch=lerp(.15, -.1, u), brows=.7, blink=lt - 1.2)
        P = z.matrix_basis @ Vector((.27, -.45, 1.262 + .02 * g))
        F.E.location = P
        F.set(ice=0, breathe=lt * 3, look=(.2 * g, .1))
        bu(T, t, lt, b, .62, .60, -.2, z=h(.6, .6), look=(-.3 + .6 * u, .3), wide=.8, brow=1, tilt=.06 * g, arms=(1.8, 1.8 + .3 * g), blink=lt - 1.5)
        D_.set(np.column_stack([6 * (r_[:, 0] - .5) + .2 * np.sin(lt + 9 * r_[:, 3]), 4 * r_[:, 1] - 1, .2 + 2.4 * ((r_[:, 2] + .05 * lt) % 1)]), .003 + .005 * r_[:, 4])
        cam((lerp(.15, -.9, ease(u)), lerp(-1.1, -3.2, ease(u)), lerp(1.35, 1.75, ease(u))), (lerp(-.02, .1, u), .6, lerp(1.22, 1.10, u)), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim
