"""FILM 6, scene 13: 1989. A cold city, six million people, and a storm smaller than the first one.

Lines: 0 B all right. that was long ago. nobody sends telegrams now | 1 Z but the wires now... are in every house | 2 Z the year one thousand nine hundred eighty-nine. Canada | 3 Z a storm, smaller than that one   (click. click. click. click) |
4 B Ziad... who turned the city off? | 5 Z the Sun. in less than two minutes! | 6 B and how many people were left in the dark? | 7 Z six million | 8 B and the lift? | 9 Z it stopped. with people in it | 10 B and the ice cream?! | 11 Z it melted | 12 B this is not a storm. this is a crime!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f608_race import Elephant, sun
    from f609_sneeze import Rope
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    for k_, c_, p_, h_ in (("p1", (.80, .10, .06), (.05, .08, .2), 1.05), ("p2", (.95, .55, .04), (.12, .10, .09), .95), ("p3", (.04, .42, .40), (.03, .03, .05), 1.1), ("p4", (.45, .12, .55), (.06, .10, .22), .98), ("p5", (.10, .30, .75), (.10, .08, .07), 1.0)):
        W.KIND[k_] = dict(skin=((.84, .54, .42), (.45, .24, .15), (.72, .44, .32), (.30, .16, .10), (.88, .60, .48))[int(k_[1]) - 1], cloth=c_, pants=p_, hair=(.10, .05, .03), w=1.12, h=h_)
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_melted",)
SOURCES = [(2, 2, "NASA"), (3, 3, "NASA"), (5, 5, "NASA"), (7, 7, "Space.com"), (9, 9, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_museum)), dict(t0=w(1) - .3, f=live(s_house)), dict(t0=w(2) - .3, f=live(s_city)), dict(t0=w(3) - .3, f=live(s_small)), dict(t0=T.we(3) + .25, f=live(s_click)), dict(t0=w(4) - .3, f=live(s_who)), dict(t0=w(5) - .3, f=live(s_arm)),
            dict(t0=w(6) - .3, f=live(s_candle)), dict(t0=w(7) - .3, f=live(s_million)), dict(t0=w(8) - .3, f=live(s_shaft)), dict(t0=w(9) - .3, f=live(s_stuck)), dict(t0=w(10) - .3, f=live(s_cream)), dict(t0=w(11) - .3, f=live(s_melted)), dict(t0=w(12) - .3, f=live(s_crime))]


def modern(kind, loc=(0, 0, 0), rot=0., s=1., cap=(.9, .15, .1)):
    """Somebody in a winter jacket and a woollen hat."""
    F = W.Folk(kind, loc, rot, s)
    m, m2 = K.pbr("wo%.2f%.2f" % cap[:2], cap, .95, bump=.8, bscale=60, sss=.1), K.pbr("lin", (.92, .90, .86), .8, sss=.2)
    K.prim("ico_sphere", "bn", m, F.H, loc=(0, .02, .33), scale=(.235, .225, .175), subdivisions=5)
    K.prim("torus", "bn", m2, F.H, loc=(0, .01, .315), rot=(-.10, 0, 0), scale=(1, .97, 1.5), major_radius=.222, minor_radius=.030, major_segments=50)
    K.prim("ico_sphere", "bn", m2, F.H, loc=(0, .03, .53), subdivisions=4, radius=.062)
    K.prim("torus", "bn", m, F.B, loc=(0, -.02, .84 * F.h), scale=(1, .9, 1.3), major_radius=.15, minor_radius=.055, major_segments=40)
    return F


def glow(n, c, es):
    """A material whose light can be turned off: returns (material, set(k))."""
    m = K.pbr(n, tuple(x * .25 for x in c), .3, coat=.6, emit=c, es=es)
    b = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

    def f(k):
        b.default_value = es * k
    return m, f


NB = 6


class City:
    """A winter city of blocks in NB districts from left to right. on(i, k) lights a district."""

    def __init__(self, seed=1, x=11, y0=-1., y1=26., snow=True, low=0.):
        r = random.Random(seed)
        self.M = []
        dk, sn = K.pbr("cdk", (.035, .045, .09), .7), K.pbr("csn", (.62, .72, .90), .8, sss=.2, bump=.3, bscale=6)
        K.prim("cube", "gr", sn, None, loc=(0, 12, -.06), scale=(40, 40, .05), size=2)
        cs = ((1, .60, .20), (1, .76, .42), (.55, .78, 1), (1, .50, .28))
        VW = [[[], []] for _ in range(NB)]
        VB, FB, VS, FS = [], [], [], []
        LM = [[[], []] for _ in range(NB)]

        def box(V, F, a, b):
            k = len(V)
            V += [(a[0], a[1], a[2]), (b[0], a[1], a[2]), (b[0], b[1], a[2]), (a[0], b[1], a[2]), (a[0], a[1], b[2]), (b[0], a[1], b[2]), (b[0], b[1], b[2]), (a[0], b[1], b[2])]
            F += [tuple(k + q for q in f) for f in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7))]

        def quad(d, p, u, v):
            V, F = VW[d]
            k = len(V)
            V += [p, (p[0] + u[0], p[1] + u[1], p[2]), (p[0] + u[0], p[1] + u[1], p[2] + v), (p[0], p[1], p[2] + v)]
            F.append((k, k + 1, k + 2, k + 3))
        self.top = []
        yy = y0
        while yy < y1:
            xx = -x - .3 * yy
            while xx < x + .3 * yy:
                w, d = r.uniform(.42, .62), r.uniform(.42, .60)
                h = r.uniform(.5, 1.5) + (r.random() < .18) * r.uniform(.8, 2.2) * min(1, max(0, yy - 2) / 4) - low
                if r.random() < .06:
                    xx += 1.1
                    continue
                D = min(NB - 1, max(0, int((xx + x + .3 * yy) / (2 * x + .6 * yy) * NB)))
                a, b = (xx, yy, 0), (xx + w, yy + d, h)
                box(VB, FB, a, b)
                box(VS, FS, (a[0] - .02, a[1] - .02, h), (b[0] + .02, b[1] + .02, h + .045))
                if h > 2:
                    self.top.append((xx + w / 2, yy + d / 2, h))
                nz, nx = int(h / .17), int(w / .13)
                for j in range(nz):
                    for i in range(nx):
                        if r.random() < .55:
                            quad(D, (xx + .035 + i * (w - .03) / nx, yy - .004, .07 + j * .17), (.065, 0), .085)
                    for i in range(int(d / .13)):
                        if r.random() < .55:
                            sx = xx - .004 if xx > 0 else xx + w + .004
                            quad(D, (sx, yy + .035 + i * (d - .03) / int(d / .13), .07 + j * .17), (0, .065), .085)
                xx += w + r.uniform(.14, .34)
            # a street of lamps between the rows
            for i in range(int(2 * x / .8)):
                lx = -x + .8 * i + .2
                D = min(NB - 1, int((lx + x) / (2 * x) * NB))
                V, F = LM[D]
                box(V, F, (lx - .022, yy - .16, .20), (lx + .022, yy - .12, .245))
            yy += r.uniform(.95, 1.25)
        K.mesh("cb", VB, FB, dk, smooth=False)
        K.mesh("cs", VS, FS, sn, smooth=False)
        self.f = []
        for D in range(NB):
            m, f = glow("cw%d" % D, cs[D % 4], 3.2)
            m2, f2 = glow("cl%d" % D, (1, .55, .18), 9.)
            if VW[D][0]:
                K.mesh("cw", *VW[D], m, smooth=False)
            if LM[D][0]:
                K.mesh("cl", *LM[D], m2, smooth=False)
            self.f.append((f, f2))

    def on(self, i, k):
        for f in self.f[i]:
            f(k)


def flakes(n=160, box=((-5, 5), (-3, 9), (0, 5)), size=.014, seed=1):
    r = random.Random(seed)
    m = K.pbr("snf", (.95, .97, 1), .8, sss=.3, emit=(.8, .9, 1), es=.35)
    O = [(K.prim("ico_sphere", "f", m, None, subdivisions=1, radius=size * r.uniform(.6, 1.4)), [r.uniform(*b) for b in box], r.uniform(.4, .9), r.uniform(0, 6)) for _ in range(n)]
    h = box[2][1] - box[2][0]

    def f(t):
        for o, (x, y, z), v, p in O:
            o.location = (x + .3 * math.sin(t * .9 + p), y, box[2][0] + (z - box[2][0] - v * t) % h)
    return f


def key(par, s=1.):
    """The old telegraph key, brass on a plank."""
    E = K.empty("ky", (0, 0, 0), par)
    E.scale = (s,) * 3
    go, wd, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("cube", "k", wd, E, loc=(0, 0, .03), scale=(.34, .15, .03), bevel=.012, size=2)
    A = K.empty("ka", (.05, 0, .13), E)
    K.prim("cube", "k", go, A, scale=(.25, .022, .013), bevel=.006, size=2)
    K.prim("cylinder", "k", bk, A, loc=(-.24, 0, .045), radius=.062, depth=.03, vertices=40, bevel=.010)
    K.prim("cylinder", "k", go, A, loc=(-.24, 0, .01), radius=.018, depth=.06, vertices=20)
    for q in (-1, 1):
        K.prim("cube", "k", go, E, loc=(.05, q * .045, .10), scale=(.03, .010, .05), bevel=.005, size=2)
    for x in (-.19, .22):
        K.prim("cylinder", "k", go, E, loc=(x, 0, .08), radius=.028, depth=.05, vertices=26)
    return E, A


def s_museum(S, T):
    """A museum at night: the key under glass, a velvet rope, and Burghi who dusts it like a grandfather."""
    K.world((.012, .012, .03), 1)
    mb = K.pbr("msf", (.42, .40, .46), .16, coat=.8, bump=.05, bscale=5, col2=(.30, .28, .36), cscale=1.2)
    K.prim("cube", "f", mb, None, loc=(0, 1, -.05), scale=(8, 6, .05), size=2)
    wl, go = K.pbr("msw", (.05, .13, .20), .8, bump=.2, bscale=8), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "w", wl, None, loc=(0, 4.2, 2.5), scale=(8, .05, 3), size=2)
    for x in (-3.4, -1.7, 1.7, 3.4):
        V.lathe("c", [(.30, 0), (.30, .12), (.22, .18), (.20, 3.6), (.30, 3.8)], K.pbr("mar", (.80, .70, .66), .5, bump=.2, bscale=8), None, n=40).location = (x, 3.6, 0)
    K.prim("cube", "p", K.pbr("cld", (.10, .035, .018), .45, coat=.4), None, loc=(0, .2, .45), scale=(.46, .32, .45), bevel=.02, size=2)
    K.prim("cube", "p", K.pbr("dra2", (.55, .012, .04), .8, sss=.2), None, loc=(0, .2, .915), scale=(.42, .28, .018), bevel=.012, size=2)
    E, A = key(None, 1.05)
    E.location = (0, .2, .93)
    gl = K.pbr("gls", (.8, .95, 1), .02, coat=1., alpha=.10)
    K.prim("cube", "g", gl, None, loc=(0, .2, 1.24), scale=(.44, .30, .31), size=2)
    for x in (-.44, .44):
        for y in (-.10, .50):
            K.prim("cube", "g", go, None, loc=(x, y, 1.24), scale=(.010, .010, .32), size=2)
        K.prim("cube", "g", go, None, loc=(x, .2, 1.555), scale=(.010, .30, .010), size=2)
    for y in (-.10, .50):
        K.prim("cube", "g", go, None, loc=(0, y, 1.555), scale=(.44, .010, .010), size=2)
    PS = [(-1.25, -.75), (.75, -.95), (1.55, .1)]
    for x, y in PS:
        V.lathe("r", [(.17, 0), (.16, .03), (.03, .06), (.025, .85), (.05, .88), (.05, .95), (0, .98)], go, None, n=40).location = (x, y, 0)
    for (a, b), (c, d) in zip(PS, PS[1:]):
        K.tube("r", [(lerp(a, c, q), lerp(b, d, q), .86 - .30 * 4 * q * (1 - q)) for q in (i / 10 for i in range(11))], .032, K.pbr("dra2", (.55, .012, .04), .8, sss=.2), None)
    b = W.burghi()
    DS = K.empty("ds")
    K.prim("cylinder", "d", K.pbr("rkw", (.30, .10, .04), .5), DS, loc=(0, 0, .12), radius=.014, depth=.30, vertices=14)
    r = random.Random(4)
    fe = K.pbr("fea", (1, .35, .55), .9, sss=.3, bump=.6, bscale=30)
    for i in range(26):
        a, e = r.uniform(0, 6.28), r.uniform(-.3, 1.5)
        d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        K.prim("ico_sphere", "d", fe, DS, loc=Vector((0, 0, .33)) + d * .07, rot=d.to_track_quat("Z", "Y").to_euler(), scale=(.030, .030, .075), subdivisions=3)
    K.light("SPOT", (0, -.6, 4.2), 420, (1, .82, .58), .12, (0, .2, 1), angle=30)
    K.light("AREA", (-2.8, -2.8, 2.8), 85, (.45, .62, 1), 1.2, (0, 0, 1))
    K.light("AREA", (3, -1.6, 2.6), 70, (1, .55, .32), 1.2, (0, 0, 1))
    D = [(K.prim("ico_sphere", "du", K.pbr("dus", (1, .8, .5), .5, emit=(1, .75, .4), es=1.5), None, subdivisions=1, radius=.006), r.uniform(-.6, .6), r.uniform(-.4, .5), r.random()) for _ in range(50)]

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        place(b, -.72, -.25, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.5, -.1), wide=.2, brow=.5, tilt=.10 * math.sin(lt * 2), nod=.06, arms=(1.75 + .25 * s, .9), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[k].matrix_world.translation.copy() for k in ("b_hand.1", "b_hand.-1")), key=lambda p: p.z)
        DS.location, DS.rotation_euler = h, (.2, .9 + .35 * s, 0)
        for o, x, y, p in D:
            g = (lt * .35 + p) % 1
            o.location = (x + .2 * math.sin(t + 9 * p), y + .1, 1.58 + .5 * g)
            o.scale = (math.sin(PI * g),) * 3
        cam((lerp(1.5, .1, ease(u)), lerp(-2.3, -3.2, u), lerp(1.75, 1.45, u)), (lerp(-.1, -.12, u), .1, 1.12), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_house(S, T):
    """A little house without a front wall: wires run through it like glowing roots, up to the kettle and the cat's lamp."""
    K.world((.010, .016, .05), 1)
    snw = K.pbr("csn", (.62, .72, .90), .8, sss=.2, bump=.3, bscale=6)
    K.terrain("gr", snw, (30, 24), 90, lambda x, y: .10 * math.sin(x * .8) * math.sin(y * .7) - .05)
    bk, wl, fl = K.pbr("rbk", (.42, .10, .07), .9, bump=.6, bscale=14), (K.pbr("hw0", (.05, .34, .38), .85), K.pbr("hw1", (.80, .42, .10), .85), K.pbr("hw2", (.52, .10, .26), .85), K.pbr("hw3", (.16, .22, .50), .85)), K.pbr("flw", (.20, .08, .04), .5, coat=.3, bump=.5, bscale=6)
    X0, X1, H = -1.05, 2.05, 1.15
    for j in range(2):
        for i in range(2):
            K.prim("cube", "r", wl[2 * j + i], None, loc=(X0 + .775 + 1.55 * i, 1.55, .1 + H * (j + .5)), scale=(.775, .03, H / 2), size=2)
        K.prim("cube", "r", fl, None, loc=(.5, .8, .07 + H * j), scale=(1.58, .80, .035), bevel=.01, size=2)
    for x in (X0 - .03, .5, X1 + .03):
        K.prim("cube", "r", bk, None, loc=(x, .8, .1 + H), scale=(.04, .80, H), bevel=.01, size=2)
    for q in (-1, 1):
        K.prim("cube", "rf", K.pbr("rfd", (.20, .06, .05), .8, bump=.5, bscale=20), None, loc=(.5 + q * .85, .8, 2.86), rot=(0, q * .55, 0), scale=(1.08, .92, .04), bevel=.01, size=2)
        K.prim("cube", "rf", snw, None, loc=(.5 + q * .87, .8, 2.92), rot=(0, q * .55, 0), scale=(1.10, .94, .04), bevel=.03, size=2)
    st, wh, og = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("whs", (.95, .92, .85), .4), K.pbr("um0", (.95, .10, .08), .4, coat=.6)
    # kitchen: fridge and kettle; sitting room: a television and a cat; bedroom: a lamp; attic room: a train set
    K.prim("cube", "a", K.pbr("frg", (.25, .72, .70), .3, coat=.8), None, loc=(-.72, 1.2, .52), scale=(.22, .22, .42), bevel=.05, size=2)
    K.prim("cube", "a", st, None, loc=(-.88, .97, .62), scale=(.012, .012, .10), bevel=.005, size=2)
    K.prim("cube", "a", wh, None, loc=(.10, 1.2, .26), scale=(.32, .20, .16), bevel=.01, size=2)
    V.lathe("a", [(0, 0), (.09, 0), (.10, .05), (.06, .15), (.02, .17), (0, .19)], og, None, n=30).location = (.12, 1.15, .42)
    K.prim("cube", "a", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), None, loc=(1.62, 1.25, .28), scale=(.30, .16, .17), bevel=.01, size=2)
    K.prim("cube", "a", K.pbr("5k", (.01, .01, .02), .04, coat=1.), None, loc=(1.62, 1.2, .62), scale=(.24, .14, .17), bevel=.03, size=2)
    tv, ft = glow("tvs", (.25, .75, 1), 2.6)
    K.prim("cube", "a", tv, None, loc=(1.62, 1.05, .62), scale=(.19, .008, .125), bevel=.006, size=2)
    CT = K.empty("ct", (.95, .75, .13))
    ca = K.pbr("cat", (.95, .45, .08), .9, sss=.1, bump=.5, bscale=40)
    K.prim("ico_sphere", "c", ca, CT, loc=(0, 0, .11), scale=(.11, .10, .13), subdivisions=4)
    K.prim("ico_sphere", "c", ca, CT, loc=(.02, .02, .29), scale=(.09, .085, .08), subdivisions=4)
    for q in (-1, 1):
        K.prim("cone", "c", ca, CT, loc=(.02 + q * .05, .02, .37), radius1=.035, radius2=.002, depth=.07, vertices=14)
    TL = K.tube("c", [(-.05, .05, .04), (-.18, .02, .06), (-.22, -.02, .18), (-.17, -.02, .26)], .024, ca, CT)
    lm, fm = glow("lms", (1, .60, .18), 2.6)
    for x, z in ((-.25, 1.75), (1.35, 1.75)):
        K.prim("cylinder", "l", st, None, loc=(x, 1.1, z - .32), radius=.012, depth=.40, vertices=10)
        V.lathe("l", [(.13, 0), (.075, .16)], lm, None, n=36).location = (x, 1.1, z - .16)
        K.light("POINT", (x, 1.0, z - .05), 5, (1, .62, .26), .1)
    for x, z, c in ((-.3, 1.05, (1, .78, .5)), (1.3, 1.05, (.6, .8, 1))):
        K.light("POINT", (x, .8, z), 6, c, .1)
    K.prim("cube", "a", K.pbr("5b", (.10, .20, .55), .9, sss=.2), None, loc=(-.70, 1.05, 1.42), scale=(.30, .28, .10), bevel=.05, size=2)
    WR = [[(-1.6, .02, 3.4), (-1.0, .02, 2.45), (-.98, .02, 1.3), (-.98, .02, .20), (-.60, .02, .16), (-.60, 1.0, .40)], [(-.98, .02, 1.3), (-.60, .02, 1.25), (-.25, .3, 1.25), (-.25, 1.1, 1.28)], [(-.98, .02, .2), (.12, .02, .16), (.12, 1.0, .30), (.12, 1.1, .44)],
          [(-.98, .02, 1.3), (.5, .02, 1.30), (1.35, .02, 1.25), (1.35, 1.08, 1.28)], [(.5, .02, 1.30), (.52, .02, .22), (1.4, .02, .17), (1.62, .9, .45)], [(-1.0, .02, 2.45), (.5, .02, 2.40), (1.95, .02, 2.42), (2.0, .02, 1.4)]]
    wm = K.pbr("wrg", (1, .55, .10), .4, emit=(1, .42, .05), es=1.4)
    for P in WR:
        K.tube("w", P, .013, wm, None)
    hot = K.pbr("prt", (1, .8, .4), .4, emit=(1, .70, .25), es=7.)
    PU = [(K.prim("ico_sphere", "p", hot, None, subdivisions=2, radius=.030), i % len(WR), i / 18.) for i in range(18)]

    def along(P, q):
        L_ = [(Vector(b) - Vector(a)).length for a, b in zip(P, P[1:])]
        d = q * sum(L_)
        for a, b, l in zip(P, P[1:], L_):
            if d <= l:
                return Vector(a).lerp(Vector(b), d / l)
            d -= l
        return Vector(P[-1])
    z = W.ziad((-1.75, -.55, 0), .55)
    f = flakes(130, ((-5, 5), (-2.5, 6), (0, 5)))
    K.light("AREA", (-3, -3.2, 3), 60, (.50, .66, 1), 1.4, (0, 0, 1))
    K.light("AREA", (3.4, -2.6, 2.6), 45, (1, .65, .4), 1.4, (.3, .5, 1))

    def anim(t, lt, u):
        f(t)
        for o, i, p in PU:
            o.location = along(WR[i], (lt * .75 + p * 3.7) % 1)
        ft(.8 + .3 * math.sin(t * 13) * math.sin(t * 5))
        CT.rotation_euler.z = .1 * math.sin(lt * 2)
        TL.rotation_euler.x = .2 * math.sin(lt * 3)
        hands(z, HANG, ((.46, -.36, 1.32, .1, .7), (-.34, -.36, 1.08, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=.35, pitch=0, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-2.4, .5, ease(u)), lerp(-4.2, -5.0, u), lerp(1.0, 1.9, u)), (lerp(-.15, .12, u), .4, lerp(1.25, 1.38, u)), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


SEG7 = {"1": "bc", "9": "abcdfg", "8": "abcdefg"}


def neon(txt, h=.5, mat=None, par=None):
    """Digits bent from glass tube, facing -y."""
    E = K.empty("ne", (0, 0, 0), par)
    w, x = h * .52, 0
    for c in txt:
        S_ = SEG7[c]
        P = dict(a=((0, h), (w, h)), b=((w, h), (w, h / 2)), c=((w, h / 2), (w, 0)), d=((0, 0), (w, 0)), e=((0, h / 2), (0, 0)), f=((0, h), (0, h / 2)), g=((0, h / 2), (w, h / 2)))
        for s in S_:
            (a, b), (p, q) = P[s]
            K.tube("n", [(x + lerp(a, p, k), 0, lerp(b, q, k)) for k in (.04, .5, .96)], h * .055, mat, E)
        x += w + h * .26
    E.location.x = -(x - h * .26) / 2
    return E


def s_city(S, T):
    """Down through the snow clouds, on to a million windows; on one roof the year burns in neon."""
    K.world((.012, .022, .075), 1)
    K.Fog(9, 34, (.05, .09, .24), .85)
    c = City(3)
    for i in range(NB):
        c.on(i, 1)
    E = K.empty("sg", (0, .9, 0))
    K.prim("cube", "b", K.pbr("cdk", (.035, .045, .09), .7), E, loc=(0, .45, .8), scale=(.95, .35, .8), size=2)
    K.prim("cube", "b", K.pbr("csn", (.62, .72, .90), .8), E, loc=(0, .45, 1.62), scale=(.98, .38, .03), bevel=.02, size=2)
    st = K.pbr("rls", (.55, .56, .60), .25, 1.)
    for x in (-.8, -.27, .27, .8):
        K.tube("b", [(x, .30, 1.62), (x, .24, 2.45)], .014, st, E)
    m, fn = glow("nen", (1, .10, .22), 6.)
    N = K.empty("nn", (0, .2, 1.80), E)
    neon("1989", .62, m, N)
    L = K.light("POINT", (0, -.2, 2.1), 14, (1, .15, .25), .3, None)
    L.location = (0, .4, 2.2)
    f = flakes(220, ((-4, 4), (-5, 5), (0, 6)), .013)
    CL = [K.prim("ico_sphere", "cl", K.pbr("clw2", (.5, .58, .85), 1., sss=.4), None, loc=(random.Random(i).uniform(-4, 4), -2.6 + .4 * (i % 3), 5.2 + .3 * (i % 4)), scale=(1.4, .8, .5), subdivisions=4) for i in range(9)]
    K.light("SUN", (-5, -6, 8), .55, (.45, .60, 1), .1, (0, 0, 0))

    def anim(t, lt, u):
        f(t)
        k = 1 if lt > .9 else float(math.sin(lt * 37) > .1)
        fn(max(.05, k))
        L.data.energy = 14 * k
        q = ease(u)
        cam((lerp(-1.4, .25, q), lerp(-3.4, -3.9, q), lerp(7.4, 2.5, q)), (lerp(.2, 0, q), lerp(2.2, 1.6, q), lerp(.4, 1.75, q)), lerp(23, 27, q), roll=lerp(-.14, .04, q))
        return {}
    return anim


def pylon(par=None, s=1.):
    E = K.empty("py", (0, 0, 0), par)
    E.scale = (s,) * 3
    st = K.pbr("rls", (.55, .56, .60), .25, 1.)
    H = 3.4
    for q in (-1, 1):
        for p in (-1, 1):
            K.tube("p", [(q * .42, p * .42, 0), (q * .12, p * .12, 2.3), (q * .07, p * .07, H)], .022, st, E)
    for i in range(6):
        z0, z1 = i * .42, (i + 1) * .42
        w0, w1 = lerp(.42, .12, z0 / 2.4), lerp(.42, .12, z1 / 2.4)
        for q in (-1, 1):
            K.tube("p", [(-w0, q * w0, z0), (w1, q * w1, z1)], .012, st, E)
            K.tube("p", [(w0, q * w0, z0), (-w1, q * w1, z1)], .012, st, E)
    T_ = []
    for z, w in ((2.35, 1.0), (2.95, .75)):
        K.tube("p", [(-w, 0, z), (0, 0, z + .16), (w, 0, z)], .022, st, E)
        K.tube("p", [(-w, 0, z), (w, 0, z)], .018, st, E)
        for q in (-1, 1):
            for k in range(3):
                K.prim("cylinder", "p", K.pbr("ins", (.10, .55, .50), .15, coat=1.), E, loc=(q * w, 0, z - .07 - .06 * k), radius=.045, depth=.03, vertices=24)
            T_.append(Vector((q * w, 0, z - .24)))
    return E, T_


def s_small(S, T):
    """This time only the little elephant comes. On tiptoe. It still sits down on the line."""
    A = W.night(1.1, W.GREEN, (0, 0, 1.2), seed=133.)
    snw = K.pbr("csn", (.62, .72, .90), .8, sss=.2, bump=.3, bscale=6)
    K.terrain("gr", snw, (60, 50), 150, lambda x, y: K.ease(K.seg(math.hypot(x, y), 5, 18)) * 2.2 * K.fbm(x * .08, y * .08, 0, 4) - .02)
    r = random.Random(3)
    for i in range(26):
        x, y = r.uniform(-14, 14), r.uniform(5, 16)
        h = r.uniform(1.0, 2.0)
        for k in range(4):
            K.prim("cone", "tr", K.pbr("fir", (.02, .12, .10), .9), None, loc=(x, y, .35 + h * .22 * k + .3), radius1=.55 * (1 - .2 * k), radius2=.02, depth=h * .42, vertices=16)
            K.prim("cone", "tr", snw, None, loc=(x, y, .43 + h * .22 * k + .3), radius1=.42 * (1 - .2 * k), radius2=.02, depth=h * .36, vertices=16)
    PY = []
    for i, (x, y) in enumerate(((-3.1, 1.2), (1.3, 1.6), (6.5, 2.4))):
        E, P = pylon(None, .92)
        E.location = (x, y, 0)
        PY.append([Vector((x, y, 0)) + p * .92 for p in P])
    WR = [(K.tube("w", [(0, 0, k * .1) for k in range(13)], .012, K.pbr("cop", (.95, .40, .16), .25, 1.), None), a, b, i == 0) for A_, B_ in zip(PY, PY[1:]) for i, (a, b) in enumerate(zip(A_, B_))]
    e = Elephant((0, 0, 0), 0, .52)
    z = W.ziad((2.15, -.55, 0), -.45)
    f = flakes(150, ((-5, 5), (-2.5, 7), (0, 5)), seed=5)

    def anim(t, lt, u):
        A.move(t, 1.2)
        f(t)
        k = ease(seg(lt, .1, 1.5))
        s = ease(seg(lt, 1.6, 2.0))
        x = lerp(-3.2, -.75, k)
        e.R.location = (x, -.10, .05 * abs(math.sin(lt * 9)) * (1 - s))
        e.R.rotation_euler.z = lerp(1.1, .25, s)
        e.pose(t, run=.35 * (1 - s), look=(.3, .2), wide=.7, brow=.2, trunk=s, blink=lt - 1.2)
        for o, a, b, _ in WR:
            o.location.z = .02 * math.sin(lt * 5)
            q = [a.lerp(b, i / 12) - Vector((0, 0, (.30 + .10 * s * math.sin(lt * 16)) * 4 * (i / 12) * (1 - i / 12))) for i in range(13)]
            for p, v in zip(o.data.splines[0].points if o.type == "CURVE" and o.data.splines[0].type != "BEZIER" else (), q):
                p.co = (*v, 1)
            if o.type == "CURVE" and o.data.splines[0].type == "BEZIER":
                for p, v in zip(o.data.splines[0].bezier_points, q):
                    p.co = p.handle_left = p.handle_right = v
        hands(z, HANG, ((.36, -.36, 1.12, .2, .5), (-.50, -.32, .92, .1, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=-.40, pitch=.08, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(2.2, -.4, ease(u)), lerp(-4.2, -5.0, u), lerp(.8, 1.7, u)), (lerp(.5, .35, u), .4, lerp(1.1, 1.3, u)), 26, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_click(S, T):
    """Click. Click. Click. Click. The city goes out from the left to the right."""
    K.world((.010, .016, .05), 1)
    K.Fog(9, 36, (.03, .05, .16), .85)
    c = City(5, low=0)
    A = W.Aurora(((W.GREEN, W.RED, 40, 5, 14, .9), (W.RED, W.VIOLET, 46, 9, 16, .9)), n=160, x=60, seed=7.)
    f = flakes(160, ((-5, 5), (-5, 5), (0, 6)), .013, 8)
    K.light("SUN", (-5, -6, 8), .55, (.45, .60, 1), .1, (0, 0, 0))
    at = [.35 + .52 * i for i in range(NB)]

    def anim(t, lt, u):
        f(t)
        n = 0
        for i, a in enumerate(at):
            q = lt - a
            k = 1. if q < 0 else (.55 if .06 < q < .11 else 0.)
            c.on(i, k)
            n += q > 0
        A.move(t, .25 + 1.3 * n / NB)
        cam((lerp(-3.6, 2.6, ease(u)), lerp(-6.0, -6.8, u), lerp(4.6, 3.4, u)), (lerp(-1.2, .9, ease(u)), 4.5, lerp(.8, 1.9, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_who(S, T):
    """A torch under his chin, his other hand still on a light switch. It was not him. Was it?"""
    K.world((.006, .008, .025), 1)
    K.prim("cube", "w", K.pbr("wlb", (.10, .16, .30), .85, bump=.3, bscale=12), None, loc=(0, 1.0, 1.5), scale=(5, .05, 3), size=2)
    K.prim("cube", "w", K.pbr("whs", (.95, .92, .85), .4), None, loc=(.82, .92, 1.25), scale=(.13, .03, .19), bevel=.02, size=2)
    TG = K.prim("cube", "w", K.pbr("um0", (.95, .10, .08), .4, coat=.6), None, loc=(.82, .87, 1.25), scale=(.035, .05, .06), bevel=.012, size=2)
    b = W.burghi()
    TO = K.empty("to")
    bk, og = K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("um0", (.95, .10, .08), .4, coat=.6)
    K.prim("cylinder", "t", og, TO, loc=(0, 0, 0), radius=.045, depth=.24, vertices=30, bevel=.008)
    V.lathe("t", [(.045, .12), (.075, .18), (.075, .22)], bk, TO, n=36)
    K.prim("cylinder", "t", K.pbr("tol", (1, .9, .7), .3, emit=(1, .85, .55), es=7.), TO, loc=(0, 0, .215), radius=.068, depth=.01, vertices=36)
    L = K.light("SPOT", (0, -.6, .6), 60, (1, .84, .55), .05, (0, -.05, 1.5), angle=75)
    K.light("AREA", (-2.4, -2.2, 2.6), 20, (.25, .4, 1), 1., (0, 0, 1.2))
    K.light("AREA", (2.4, -.6, 2.8), 16, (.2, 1, .6), 1., (0, .4, 1.2))

    def anim(t, lt, u):
        k = seg(lt, .55, .7)
        place(b, .10, .15, 0, .1)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 4.5), .1), wide=1, brow=-.6, tilt=.08 * math.sin(lt * 6), nod=-.05, arms=(1.45, 1.0), shake=.25, blink=lt - .9)
        TG.rotation_euler.x = .5 - 1.0 * (int(lt / .5) % 2)
        bpy.context.view_layer.update()
        h = min((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda p: p.x)
        TO.location = h + Vector((.10, -.12, .02))
        d = Vector((.05, -.05, 1.6)) - TO.location
        TO.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        L.location = TO.location + d.normalized() * .25
        L.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        L.data.energy = 60 * (.4 if math.sin(lt * 31) > .93 else 1)
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.0, -2.7, u), lerp(1.0, 1.35, u)), (.15, 0, lerp(1.32, 1.28, u)), 28, roll=lerp(-.11, .08, u))
        return {}
    return anim


def s_arm(S, T):
    """A long arm of plasma reaches across space, round the Earth, and flips one switch. The Sun whistles."""
    from f608_race import space
    space(13)
    SU, look = sun((-3.6, 6.5, 2.4), 2.5, True)
    G = K.empty("gb", (1.55, .9, .95))
    oc, la = K.pbr("oce", (.01, .05, .20), .25, coat=.8), K.pbr("lan", (.05, .13, .10), .8, bump=.4, bscale=6)
    K.prim("ico_sphere", "g", oc, G, subdivisions=6, radius=1.05)
    r = random.Random(31)
    for i in range(11):
        d = Vector((r.uniform(-1, 1), r.uniform(-1, .2), r.uniform(-.8, .8))).normalized()
        o = K.prim("ico_sphere", "g", la, G, loc=d * .93, rot=d.to_track_quat("Z", "Y").to_euler(), scale=(r.uniform(.25, .5), r.uniform(.2, .4), .14), subdivisions=4)
    LT = []
    for i in range(6):
        m, f = glow("el%d" % i, (1, .65, .22), 7.)
        for k in range(16):
            d = Vector((-.55 + .22 * i + r.uniform(-.09, .09), -1, .15 + r.uniform(-.35, .5))).normalized()
            K.prim("ico_sphere", "l", m, G, loc=d * 1.07, subdivisions=2, radius=r.uniform(.010, .020))
        LT.append(f)
    SW = K.empty("sw", (1.25, -.55, 1.75))
    K.prim("cube", "s", K.pbr("whs", (.95, .92, .85), .4), SW, scale=(.24, .05, .33), bevel=.04, size=2)
    TG = K.empty("tg", (0, -.05, 0), SW)
    K.prim("cube", "s", K.pbr("um0", (.95, .10, .08), .4, coat=.6), TG, loc=(0, -.07, 0), scale=(.055, .09, .05), bevel=.02, size=2)
    K.tube("s", [(0, .03, -.3), (.02, .3, -.5), (.1, .6, -.55)], .025, K.pbr("5k", (.01, .01, .02), .04, coat=1.), SW)
    RP = [Rope(3, 90, (1, .30, .04), 2.2, .06, None, i) for i in range(1)]
    HN = K.empty("hn")
    pm = K.pbr("plh", (1, .45, .08), .5, emit=(1, .28, .03), es=1.5)
    K.prim("ico_sphere", "h", pm, HN, scale=(.12, .10, .11), subdivisions=4)
    K.tube("h", [(.05, -.02, .03), (.17, -.05, .05), (.27, -.05, 0)], .038, pm, HN)
    for q in (-1, 0, 1):
        K.tube("h", [(.05, .02, .04 * q - .03), (.13, -.06, .04 * q - .04), (.07, -.11, .04 * q - .04)], .032, pm, HN)
    K.light("AREA", (-3.5, .2, 3.2), 260, (1, .58, .22), 1.2, (1.4, .4, 1))
    K.light("AREA", (3.4, -2.6, 2.4), 60, (.3, .5, 1), 1.2, (1.4, .4, 1.1))
    a = max(1.0, T.w(5, 1) - T.w(5) + .1)

    def anim(t, lt, u):
        k = ease(seg(lt, .05, a))
        end = Vector((-2.2, 3.6, 1.6)).lerp(SW.location + Vector((-.32, -.22, .16)), k)
        c0, c1 = Vector((-2.4, 4.6, 1.2)), Vector((-1.6, .3, .1 + .5 * math.sin(lt * 1.5)))
        P = lambda q: c0 * (1 - q) ** 2 + c1 * 2 * q * (1 - q) + end * q * q
        RP[0].lay(P, turns=3 + lt, r=.10)
        dn = ease(seg(lt, a, a + .12))
        HN.location = end + Vector((0, 0, -.20 * dn))
        HN.rotation_euler = (0, .35 * dn, 0)
        TG.rotation_euler.x = lerp(-.55, .55, dn)
        for i, f in enumerate(LT):
            f(1. if lt < a + .15 + .14 * i else 0.)
        G.rotation_euler.z = .12 * math.sin(lt * .5)
        look(t, (.5, -.35), .1, lt - 1.0)
        cam((lerp(.3, .75, ease(u)), lerp(-5.4, -4.4, ease(u)), lerp(1.2, 1.9, u)), (lerp(-.5, .55, ease(u)), .5, lerp(1.45, 1.40, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def candle(par=None, h=.16, light=0.):
    E = K.empty("cn", (0, 0, 0), par)
    V.lathe("c", [(0, 0), (.032, 0), (.030, h - .01), (.024, h), (0, h - .006)], K.pbr("wax", (.95, .86, .66), .5, sss=.6), E, n=24)
    f = K.prim("ico_sphere", "c", K.pbr("wtr", (1, .55, .06), .3, emit=(1, .45, .04), es=3.), E, loc=(0, 0, h + .045), scale=(.018, .018, .042), subdivisions=3)
    L = K.light("POINT", (0, -.02, h + .08), light, (1, .55, .20), .03) if light else None
    if L:
        L.parent = E
    return E, f, L


def s_candle(S, T):
    """One candle, one robot. Behind him, in the dark, more and more eyes open."""
    K.world((.004, .005, .016), 1)
    b = W.burghi()
    E, fl, L = candle(None, .18, 14)
    r = random.Random(15)
    EY = []
    for i in range(34):
        x, y = -3.6 + 7.2 * ((i * .618) % 1), 1.2 + 3.2 * (i / 34)
        J = K.empty("ej", (x, y, r.uniform(.5, 2.2)))
        EY.append((J, Z5.eyes(J, .065 * r.uniform(.8, 1.3), .085, 0, 0), r.uniform(.15, 1.5), r.uniform(0, 3)))
    K.light("AREA", (2.6, .6, 2.6), 22, (.20, .35, 1), 1., (0, 0, 1.2))
    K.light("AREA", (-2.6, 1.6, 2.6), 16, (.1, .8, .6), 1., (0, 0, 1.2))

    def anim(t, lt, u):
        s = ease(seg(lt, .8, 1.4))
        place(b, 0, 0, 0, .1 + .25 * math.sin(lt * 1.8))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 2.4), .15), wide=.8, brow=.2, tilt=.08 * math.sin(lt * 2), nod=.02, arms=(1.15, 1.15), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = [bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")]
        E.location = h[1] + Vector((0, -.05, .04))                                       # always the same claw
        fl.scale = (.018, .018, .042 * (1 + .25 * math.sin(t * 21)))
        L.data.energy = 14 * (1 + .14 * math.sin(t * 17) + .08 * math.sin(t * 29))
        for J, e, a, p in EY:
            k = ease(seg(lt, a, a + .15))
            J.scale = (max(1e-3, k), 1, max(1e-3, k))
            Z5.look(e, -.12 * J.location.x, -.2, .065, (lt + p) % 3 - .4, .4)
        cam((lerp(-1.3, .4, ease(u)), lerp(-2.3, -3.6, ease(u)), lerp(1.65, 1.35, u)), (.05, .1, lerp(1.25, 1.28, u)), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_million(S, T):
    """The dark city again: in every window a candle is lit, till the ground looks like the sky."""
    K.world((.010, .016, .05), 1)
    K.Fog(10, 40, (.02, .03, .10), .8)
    c = City(9, x=12)
    A = W.Aurora(((W.GREEN, W.RED, 40, 5, 14, .9), (W.RED, W.VIOLET, 46, 9, 16, .9)), n=160, x=60, seed=9.)
    fm = K.pbr("cfl", (1, .55, .06), .3, emit=(1, .50, .08), es=9.)
    r = random.Random(6)
    me = K.prim("ico_sphere", "ff", fm, None, loc=(0, 0, -9), subdivisions=1, radius=1.).data
    FL = []
    for i in range(1700):
        y = -1.2 + 24 * r.random() ** 1.6
        o = bpy.data.objects.new("f", me)
        bpy.context.scene.collection.objects.link(o)
        x = r.uniform(-1, 1) * (8 + .5 * y)
        o.location = (x, y, r.uniform(.06, 1.5))
        FL.append((o, .1 + 1.6 * r.random() ** .7 * (.3 + .7 * min(1, math.hypot(x, y) / 12)), r.uniform(0, 6)))
    z = W.ziad((-1.0, -3.2, 2.35), .45)
    K.prim("cube", "rf", K.pbr("csn", (.62, .72, .90), .8), None, loc=(-1.0, -3.1, 2.28), scale=(1.0, .6, .06), bevel=.03, size=2)
    K.prim("cube", "rf", K.pbr("rbk", (.42, .10, .07), .9, bump=.6, bscale=14), None, loc=(-1.0, -3.1, 1.1), scale=(.95, .55, 1.15), size=2)
    E, fl, L = candle(None, .18, 9)
    K.light("AREA", (-3.6, -5.6, 5), 26, (.45, .6, 1), 1., (-1, -3.2, 3.4))
    K.light("SUN", (-5, -6, 8), .35, (.45, .60, 1), .1, (0, 0, 0))
    for i in range(NB):
        c.on(i, 0)

    def anim(t, lt, u):
        A.move(t, 1.2)
        for o, a, p in FL:
            k = ease(seg(lt, a, a + .12))
            s = .020 * k * (1 + .25 * math.sin(t * 15 + p))
            o.scale = (s + 1e-5, s + 1e-5, 1.8 * s + 1e-5)
        hands(z, HANG, ((.20, -.40, 1.20, .2, .3), (-.34, -.30, 1.04, .2, .5)), ease(seg(lt, .05, .3)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=.30, pitch=.03, blink=lt - 1.0)
        S3.wear(z)
        E.location = z.matrix_world @ Vector((.20, -.42, 1.24))
        L.data.energy = 9 * (1 + .14 * math.sin(t * 17))
        cam((lerp(.4, 1.0, ease(u)), lerp(-6.6, -7.6, u), lerp(4.6, 3.9, u)), (lerp(-.3, .1, u), 0, lerp(2.5, 2.75, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def liftbox(par, w=.80, h=1.75):
    go, wd, rd = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("clb", (.24, .085, .035), .4, coat=.5, bump=.4, bscale=6), K.pbr("wpm", (.45, .05, .09), .8, bump=.3, bscale=14)
    for z in (-.05, h + .05):
        K.prim("cube", "l", go, par, loc=(0, 0, z), scale=(w + .06, .62, .05), bevel=.015, size=2)
    K.prim("cube", "l", rd, par, loc=(0, .58, h / 2), scale=(w, .02, h / 2), size=2)
    K.prim("cube", "l", wd, par, loc=(0, .55, .35), scale=(w, .02, .35), size=2)
    K.tube("l", [(-w, .48, .85), (w, .48, .85)], .02, go, par)
    for q in (-1, 1):
        K.prim("cube", "l", wd, par, loc=(q * w, 0, h / 2), scale=(.03, .60, h / 2), size=2)


def s_shaft(S, T):
    """The house cut open: a cabin on a rope between two floors, a jolt, sparks, and it hangs."""
    K.world((.008, .010, .03), 1)
    K.Fog(6, 18, (.02, .04, .10), .8)
    bk, fl = K.pbr("rbk", (.42, .10, .07), .9, bump=.6, bscale=14), K.pbr("clf", (.30, .20, .14), .8)
    K.prim("cube", "s", K.pbr("shf", (.04, .05, .08), .9, bump=.5, bscale=9), None, loc=(0, 1.0, 1.5), scale=(1.1, .05, 6), size=2)
    for q in (-1, 1):
        K.prim("cube", "s", bk, None, loc=(q * 2.6, .55, 1.5), scale=(1.55, .60, 6), size=2)
        K.prim("cube", "s", K.pbr("rls", (.55, .56, .60), .25, 1.), None, loc=(q * .98, .2, 1.5), scale=(.03, .05, 6), size=2)
    for j in range(-1, 4):
        for q in (-1, 1):
            K.prim("cube", "s", K.pbr("win%d" % (j % 2), ((.10, .24, .30), (.30, .18, .08))[j % 2], .8), None, loc=(q * 2.5, -.055, .6 + 1.6 * j), scale=(.85, .02, .58), size=2)
            K.prim("cube", "s", fl, None, loc=(q * 2.5, -.12, -.03 + 1.6 * j), scale=(1.1, .10, .05), bevel=.01, size=2)
    CB = K.empty("cb", (0, .15, 0))
    CB.scale = (1, .85, .78)
    liftbox(CB)
    K.prim("cylinder", "r", K.pbr("rls", (.55, .56, .60), .25, 1.), CB, loc=(0, 0, 6), radius=.018, depth=8.2, vertices=12)
    P = [modern("p%d" % (1 + i), (-.48 + .32 * i, .12 * (i % 2), 0), 0, .60, c) for i, c in enumerate(((.05, .4, .8), (.9, .15, .1), (1, .6, .05), (.2, .6, .3)))]
    for p in P:
        p.R.parent = CB
        p.R.scale = (.80, .90, 1.0)
    L = K.light("POINT", (0, -.35, 1.5), 16, (1, .75, .42), .1)
    L.parent = CB
    b = W.burghi()
    sp = W.bolts(3, (.6, .8, 1), 8., .010)
    K.light("AREA", (-2.4, -3.2, 3), 50, (.4, .55, 1), 1.1, (0, 0, 1))
    K.light("AREA", (2.8, -2.4, .8), 40, (1, .55, .3), 1.1, (0, 0, 1))
    K.prim("cube", "s", fl, None, loc=(-1.95, -.75, -.06), scale=(.95, .75, .06), bevel=.01, size=2)

    def anim(t, lt, u):
        k = seg(lt, 0, .55)
        jo = math.exp(-5 * max(0, lt - .55)) * (lt > .55)
        CB.location.z = lerp(2.1, .72, k) + .14 * jo * math.sin((lt - .55) * 26)
        CB.rotation_euler.y = .05 * jo * math.sin(lt * 19)
        on = 1 if lt < .55 else (.9 if .75 < lt < .80 or .95 < lt < 1.0 else .10)
        L.data.energy = 16 * on
        for i, p in enumerate(P):
            j = max(0, math.sin((lt - .55) * 9)) * jo
            p.R.location.z = .25 * j
            p.pose(t, look=(.6 * math.sin(lt * 5 + i), .5 * (lt > .55)), wide=.4 + .6 * (lt > .55), brow=-.7 * (lt > .55), a=(.34, -.2, 1.0 + .4 * j), b=(-.34, -.2, 1.0 + .4 * j), blink=(lt - .9 - .2 * i))
        for q in (-1, 1):
            sp(0 if q > 0 else 1, (-.98, .1, CB.location.z + 1.45), (-.80, -.2, CB.location.z + 1.1 + .1 * q), t, on=.5 < lt < .95)
        place(b, -1.62, -.75, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.8, .3), wide=.9, brow=.4, tilt=.08 * math.sin(lt * 6), nod=-.12, arms=(1.0, 1.9), blink=lt - 1.0)
        cam((lerp(1.5, -.8, ease(u)), lerp(-4.4, -5.0, u), lerp(2.0, 1.2, u)), (-.42, 0, lerp(1.35, 1.25, u)), 27, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_stuck(S, T):
    """Inside: a cake with candles, a tuba, a dog, and four people who have nothing to say to each other."""
    K.world((.008, .008, .014), 1)
    CB = K.empty("cb")
    liftbox(CB, 1.05, 1.80)
    P = [modern("p1", (-.72, .05, 0), .25, .98, (.05, .4, .8)), modern("p2", (-.20, .22, 0), .05, .98, (.9, .15, .1)), modern("p3", (.33, .22, 0), -.05, .98, (1, .6, .05)), modern("p4", (.78, -.02, 0), -.3, .98, (.2, .6, .3))]
    CK = K.empty("ck", (-.20, -.33, .66))
    pk, wh = K.pbr("icg", (1, .45, .60), .4, sss=.4), K.pbr("whs", (.95, .92, .85), .4)
    V.lathe("k", [(0, 0), (.23, 0), (.24, .02), (0, .02)], K.pbr("rls", (.55, .56, .60), .25, 1.), CK, n=50)
    V.lathe("k", [(0, .02), (.18, .02), (.185, .15), (.17, .17), (0, .175)], pk, CK, n=50)
    CD = []
    for i in range(6):
        a = 2 * PI * i / 6
        E, f, L = candle(CK, .09, 1.6 if i % 2 == 0 else 0)
        E.location = (.11 * math.cos(a), .11 * math.sin(a), .17)
        E.scale = (.6, .6, 1)
        K.prim("ico_sphere", "k", wh, CK, loc=(.17 * math.cos(a + .5), .17 * math.sin(a + .5), .175), subdivisions=3, radius=.024)
        CD.append((f, L))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    TU = K.empty("tu", (.44, -.30, .55))
    V.lathe("t", [(.03, 0), (.05, .28), (.09, .44), (.17, .55), (.28, .60), (.27, .605), (.15, .56), (.07, .44)], go, TU, n=60)
    K.tube("t", [(0, 0, .02), (.02, 0, -.10), (.13, 0, -.13), (.19, 0, 0), (.15, 0, .22), (.05, -.04, .30), (-.10, -.04, .22), (-.13, -.02, .08), (-.06, 0, -.02)], .032, go, TU)
    DG = K.empty("dg", (.90, -.45, 0))                                                    # the dog is the calm one
    dm, d2 = K.pbr("dog", (.75, .52, .30), .9, sss=.1, bump=.6, bscale=40), K.pbr("doe", (.28, .13, .06), .9, sss=.1)
    K.prim("ico_sphere", "d", dm, DG, loc=(0, .06, .15), scale=(.12, .16, .15), subdivisions=5)
    DH = K.empty("dh", (0, -.05, .33), DG)
    K.prim("ico_sphere", "d", dm, DH, scale=(.10, .10, .095), subdivisions=5)
    K.prim("ico_sphere", "d", dm, DH, loc=(0, -.09, -.025), scale=(.055, .06, .042), subdivisions=4)
    K.prim("ico_sphere", "d", K.pbr("5k", (.01, .01, .02), .04, coat=1.), DH, loc=(0, -.145, -.010), scale=(.020, .014, .015), subdivisions=3)
    for q in (-1, 1):
        K.prim("ico_sphere", "d", d2, DH, loc=(q * .10, .0, -.02), rot=(0, q * .3, 0), scale=(.028, .05, .085), subdivisions=4)
        K.prim("ico_sphere", "d", dm, DG, loc=(q * .06, -.08, .05), scale=(.035, .045, .05), subdivisions=3)
    de = Z5.eyes(DH, .026, .040, -.075, .035)
    TL = K.tube("d", [(0, .2, .08), (.05, .30, .14), (.03, .34, .24)], .020, dm, DG)
    K.light("AREA", (-1.8, -3.0, 2.4), 24, (.45, .55, 1), 1., (0, 0, 1))
    K.light("AREA", (2.2, -2.2, .7), 16, (.2, .9, .6), .8, (0, 0, 1))

    def anim(t, lt, u):
        for f, L in CD:
            f.scale = (.018, .018, .042 * (1 + .25 * math.sin(t * 21 + id(f) % 7)))
            if L:
                L.data.energy = 1.8 * (1 + .15 * math.sin(t * 17 + id(f) % 5))
        n = int(lt / .9)
        g = ease(seg(lt - .9 * n, 0, .12))
        L_ = ((.9, .1), (0, .9), (-.7, .1), (.5, -.4))
        for i, p in enumerate(P):
            a, c = L_[(i + n - 1) % 4], L_[(i + n) % 4]
            p.pose(t, look=(lerp(a[0], c[0], g), lerp(a[1], c[1], g)), yaw=.25 * lerp(a[0], c[0], g), wide=.35, brow=(-.5, .4, -.2, .6)[i], nod=-.12 * (c[1] > .5), a=((.24, -.26, .74), (.22, -.34, .72), (.25, -.34, .82), (.20, -.26, .60))[i], b=((-.20, -.26, .62), (-.22, -.34, .72), (-.05, -.36, .60), (-.28, -.24, .74))[i], blink=(lt - .5 - .6 * i) % 3)
        Z5.look(de, .2 * math.sin(lt), .1, .026, lt - 1.2, .1)
        DH.rotation_euler = (0, .18 * math.sin(lt * 1.6), 0)
        TL.rotation_euler.y = .5 * math.sin(lt * 14)
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.9, -3.5, u), lerp(1.5, 1.05, u)), (lerp(-.05, .05, u), 0, lerp(.88, .92, u)), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim


def cone(par=None, r=.16, n=3, cols=((1, .45, .60), (.95, .88, .70), (.30, .14, .07))):
    """A wafer cone with n balls. Returns (E, [balls])."""
    E = K.empty("cy", (0, 0, 0), par)
    wa = K.pbr("waf", (.85, .50, .18), .7, bump=.8, bscale=26, sss=.2)
    V.lathe("w", [(0, 0), (.02, 0), (r * .82, r * 2.7), (r * .90, r * 2.9), (r * .78, r * 2.8), (0, r * 2.5)], wa, E, n=50)
    B = []
    for i in range(n):
        q = 1 - .13 * i
        m = K.pbr("ice%d" % i, cols[i % 3], .35, coat=.5, sss=.5, bump=.35, bscale=16)
        e = K.empty("bl", (0, 0, r * (3.35 + 1.28 * i)), E)
        K.prim("ico_sphere", "w", m, e, scale=(q, q, q * .92), subdivisions=5, radius=r)
        for k in range(9):
            a = 2 * PI * k / 9
            K.prim("ico_sphere", "w", m, e, loc=(r * q * .88 * math.cos(a), r * q * .88 * math.sin(a), -r * q * .45), scale=(1, 1, .7), subdivisions=3, radius=r * .30)
        B.append(e)
    return E, B


def s_cream(S, T):
    """A freezer in the dark shop. He throws himself on it like on a treasure chest."""
    K.world((.008, .014, .035), 1)
    tl = K.pbr("til", (.10, .30, .36), .2, coat=.8, col2=(.70, .80, .80), cscale=1.6)
    K.prim("cube", "f", tl, None, loc=(0, 1, -.05), scale=(6, 5, .05), size=2)
    K.prim("cube", "w", K.pbr("shw", (.30, .08, .22), .8), None, loc=(0, 2.4, 1.5), scale=(6, .05, 2.5), size=2)
    for j in range(3):
        K.prim("cube", "w", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), None, loc=(0, 2.2, .8 + .6 * j), scale=(3.4, .18, .025), size=2)
        for i in range(17):
            c = ((.95, .55, .05), (.1, .5, .7), (.85, .12, .15), (.25, .6, .25), (.9, .8, .6))[(i * 3 + j) % 5]
            K.prim(("cylinder", "cube")[(i + j) % 2], "w", K.pbr("bx%d" % ((i * 3 + j) % 5), c, .5), None, loc=(-3.2 + .4 * i, 2.15, .98 + .6 * j), **(dict(radius=.11, depth=.30) if (i + j) % 2 == 0 else dict(scale=(.11, .09, .15), size=2)))
    fr = K.pbr("frz", (.92, .95, .97), .3, coat=.8)
    for x, y, a, c in ((0, -.42, 1.15, .04), (0, .42, 1.15, .04), (-1.12, 0, .04, .42), (1.12, 0, .04, .42)):
        K.prim("cube", "z", fr, None, loc=(x, y, .42), scale=(a, c, .42), bevel=.02, size=2)
    for i in range(7):
        K.prim("cube", "z", K.pbr("um%d" % (i % 2), ((.95, .10, .08), (1, .93, .80))[i % 2], .5), None, loc=(-1.0 + .333 * i, -.465, .42), scale=(.165, .008, .30), size=2)
    CN = []
    for i in range(6):
        E, B = cone(None, .105, 3 if i % 2 else 2, (((1, .45, .60), (.95, .88, .70), (.30, .14, .07)), ((.35, .85, .60), (1, .62, .12), (.55, .25, .70)))[i % 2])
        E.location = (-.9 + .36 * i, .05 * (-1) ** i, .52)
        CN.append((E, B, i))
    b = W.burghi()
    K.light("AREA", (-2.4, -2.6, 2.6), 60, (1, .70, .45), 1., (0, 0, .9))
    K.light("AREA", (2.6, -1.4, 2.4), 60, (.25, .6, 1), 1., (0, 0, .9))
    L = K.light("POINT", (0, -.2, 1.0), 6, (.5, .85, 1), .3)
    DR = [K.prim("ico_sphere", "dr", K.pbr("ice0", (1, .45, .60), .35), None, subdivisions=2, radius=.020) for _ in range(8)]

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .35))
        place(b, lerp(-1.6, .12, k), .62, lerp(0, .18, k) + .25 * math.sin(PI * k), -.05)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 7), -.6), wide=1, brow=-.8, tilt=.14 * math.sin(lt * 7), nod=.22, arms=(1.0, 1.0), shake=.35, blink=lt - 1.0)
        for E, B, i in CN:
            E.rotation_euler = (.06 * math.sin(lt * 9 + i), .10 * math.sin(lt * 7 + i * 2), 0)
            for j, e in enumerate(B):
                e.rotation_euler.y = .14 * lt * (j + 1) * (-1) ** i
                e.location.x = .012 * lt * (j + 1) * (-1) ** i
        for j, o in enumerate(DR):
            g = (lt * 1.6 + j / 8) % 1
            o.location = (-.9 + .36 * (j % 6) + .07, -.12, .80 - .35 * g * g)
        cam((lerp(-1.4, .5, ease(u)), lerp(-2.5, -3.1, u), lerp(1.9, 1.45, u)), (.05, 0, lerp(.92, 1.02, u)), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_melted(S, T):
    """A cone with a face. It looks at us, sighs, and becomes a puddle with eyes."""
    K.world((.012, .02, .05), 1)
    tl = K.pbr("til", (.10, .30, .36), .2, coat=.8, col2=(.70, .80, .80), cscale=1.6)
    K.prim("cube", "f", tl, None, loc=(0, 1, -.05), scale=(8, 7, .05), size=2)
    E, B = cone(None, .30, 2, ((1, .45, .60), (.95, .88, .70), (.3, .14, .07)))
    pk, cr = K.pbr("ice0", (1, .45, .60), .35, coat=.5, sss=.5), K.pbr("ice1", (.95, .88, .70), .35, coat=.5, sss=.5)
    EJ = K.empty("ej")
    e = Z5.eyes(EJ, .085, .11, 0, 0)
    n = 80
    PD = [K.mesh("pd", [(0, 0, 0)] * (n * 5 + 1), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(4) for i in range(n)] + [(4 * n + i, 4 * n + (i + 1) % n, 5 * n) for i in range(n)], m) for m in (pk, cr)]
    ch = K.prim("ico_sphere", "ch", K.pbr("chy", (.70, .01, .03), .15, coat=1.), None, subdivisions=4, radius=.075)
    stm = K.tube("ch", [(0, 0, .06), (.02, 0, .13), (.06, 0, .19)], .007, K.pbr("stk", (.10, .30, .05), .8), ch)
    z = W.ziad((-1.35, .45, 0), .5)
    K.light("AREA", (-2.2, -2.8, 2.6), 90, (1, .75, .5), 1., (0, 0, .6))
    K.light("AREA", (2.6, -1.4, 2.4), 80, (.3, .6, 1), 1., (0, 0, .6))

    def anim(t, lt, u):
        k = ease(seg(lt, .25, 1.15))
        for i, b in enumerate(B):
            b.scale = (1 + .9 * k, 1 + .9 * k, max(.02, 1 - .98 * k))
            b.location.z = lerp(.30 * (3.35 + 1.28 * i), .30 * (1.0 + .1 * i) * (1 - k) + .02, k)
        E.rotation_euler = (0, 1.42 * ease(seg(lt, .75, 1.1)), 0)
        E.location = (.55 * ease(seg(lt, .75, 1.1)), .15 * k, .14 * k)
        for m, (o, R, h) in enumerate(zip(PD, (.98, .62), (.045, .075))):
            co = []
            for j, q in enumerate((1, .97, .88, .6, .3)):
                for i in range(n):
                    a = 2 * PI * i / n
                    rr = R * k * q * (1 + .14 * math.sin(3 * a + m) + .09 * math.sin(5 * a + 2 + m) + .05 * math.sin(9 * a))
                    co += (rr * math.cos(a), -.05 + .8 * rr * math.sin(a), (0, .5, .85, 1, 1)[j] * h * (1 if k > .01 else 0) - .002)
            co += (0, -.05, h)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        ez = lerp(.30 * 4.75, .13, k)
        EJ.location = (0, lerp(-.27, -.30, k), ez)
        Z5.look(e, .3 * math.sin(lt * 3), lerp(-.2, .7, k), .085, lt - 1.5, .1)
        ch.location = (.02, lerp(0, .12, k), lerp(1.72, .10, k))
        hands(z, HANG, ((.44, -.36, 1.06, .2, .6), (-.40, -.36, 1.06, .2, .6)), ease(seg(lt, .05, .4)))
        K.face(z, brows=.2, lids=.2, jaw=T.amp(t, "Z"), yaw=.42, pitch=.20, blink=lt - .7)
        S3.wear(z)
        cam((lerp(.9, -.2, ease(u)), lerp(-2.6, -3.3, u), lerp(.7, 1.35, u)), (lerp(-.1, -.35, u), 0, lerp(.95, .75, u)), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_crime(S, T):
    """Yellow tape, a chalk outline of an ice cream, a magnifying glass, and an inspector on one wheel."""
    K.world((.010, .012, .04), 1)
    K.Fog(5, 18, (.03, .05, .13), .7)
    tl = K.pbr("asp", (.055, .06, .085), .5, coat=.4, bump=.6, bscale=30)
    K.prim("cube", "f", tl, None, loc=(0, 1, -.05), scale=(9, 8, .05), size=2)
    for i in range(9):
        K.prim("cube", "h", K.pbr("rbk", (.42, .10, .07), .9, bump=.6, bscale=14), None, loc=(-4 + 1.02 * i, 4.6, 1.6), scale=(.50, .3, 1.8 + .3 * (i % 3)), bevel=.01, size=2)
    ck = K.pbr("chk", (.95, .95, .92), .9, emit=(.9, .9, 1), es=.5)
    cx, cy = .62, -.45
    P = [(cx + x, cy + y, .012) for x, y in ((0, -.42), (.24, .10), (.33, .12), (.36, .24), (.30, .34), (.27, .50), (.15, .64), (0, .68), (-.15, .64), (-.27, .50), (-.30, .34), (-.36, .24), (-.33, .12), (-.24, .10), (0, -.42))]
    K.tube("c", P, .016, ck, None)
    K.tube("c", [(cx - .26, cy + .11, .012), (cx, cy + .06, .012), (cx + .26, cy + .11, .012)], .012, ck, None)
    pk = K.pbr("ice0", (1, .45, .60), .35, coat=.5, sss=.5)
    r = random.Random(8)
    for i in range(7):
        K.prim("ico_sphere", "m", pk, None, loc=(cx + r.uniform(-.2, .2), cy + .3 + r.uniform(-.2, .2), .008), scale=(r.uniform(.08, .16), r.uniform(.08, .14), .016), subdivisions=4, radius=1)
    ye, bk = K.pbr("tpy", (1, .72, .02), .5, emit=(1, .65, .02), es=.25), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for x in (-2.3, 2.4):
        K.prim("cone", "cn", K.pbr("cno", (1, .28, .02), .5), None, loc=(x, .9, .30), radius1=.20, radius2=.03, depth=.6, vertices=30)
        K.prim("cylinder", "cn", K.pbr("whs", (.95, .92, .85), .4), None, loc=(x, .9, .34), radius=.125, depth=.10, vertices=30)
    TP = []
    for j, (y, z0) in enumerate(((.9, .95), (1.5, 1.35))):
        n = 60
        for m in range(2):
            v, f = [], []
            for i in range(n + 1):
                x = -3.4 + 6.8 * i / n
                v += [(x, y, z0 - .055), (x, y, z0 + .055)]
            f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n) if (i // 2) % 2 == m]
            TP.append((K.mesh("tp", v, f, (ye, bk)[m], smooth=False), n, y, z0))
    b = W.burghi()
    HD = bpy.data.objects["b_head"]
    for o in list(HD.children_recursive):
        if o.name.split(".")[0] in ("c0", "c1", "c2", "c3") and o.type == "MESH":
            o.hide_render = True
    tw = K.pbr("twd", (.42, .26, .12), .95, bump=.9, bscale=50, col2=(.25, .14, .07), cscale=9)
    K.prim("ico_sphere", "ht", tw, HD, loc=(0, .02, .37), scale=(.39, .37, .27), subdivisions=5)
    for q, y in ((-1, -.36), (1, .38)):
        K.prim("ico_sphere", "ht", tw, HD, loc=(0, y, .36), rot=(-q * .25, 0, 0), scale=(.22, .17, .025), subdivisions=4)
    K.prim("ico_sphere", "ht", tw, HD, loc=(0, .02, .65), subdivisions=3, radius=.035)
    MG = K.empty("mg")
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "g", go, MG, rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.018, major_segments=50)
    K.prim("cylinder", "g", K.pbr("gls", (.8, .95, 1), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.165, depth=.008, vertices=50)
    K.prim("cylinder", "g", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), MG, loc=(0, 0, -.30), radius=.022, depth=.26, vertices=20)
    bl = [K.light("SPOT", (0, 2.6, 3.2), 0, c, .1, (0, 0, .5), angle=70) for c in ((.1, .3, 1), (1, .08, .08))]
    K.light("AREA", (-2.4, -2.8, 2.8), 85, (1, .74, .48), 1., (0, 0, 1))
    K.light("AREA", (2.8, -1.4, 2.6), 50, (.3, .5, 1), 1., (0, 0, 1))

    def anim(t, lt, u):
        for i, l in enumerate(bl):
            l.data.energy = 500 * max(0, math.sin(lt * 7 + PI * i))
        for o, n, y, z0 in TP:
            co = []
            for i in range(n + 1):
                x = -3.4 + 6.8 * i / n
                s = .04 * math.sin(x * 3 + t * 4) - .10 * math.cos(x * .5)
                co += (x, y + .03 * math.sin(x * 5 + t * 6), z0 - .055 + s, x, y, z0 + .055 + s)
            o.data.vertices.foreach_set("co", co)
            o.data.update()
        k = ease(seg(lt, 1.1, 1.35))
        place(b, -.45, -.10, .08 * math.sin(PI * k), lerp(.45, .1, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.6, 0, k), lerp(-.5, .1, k)), wide=lerp(.3, .8, k), brow=-.8, tilt=.08 * math.sin(lt * 4), nod=lerp(.2, -.08, k), arms=(1.9, lerp(1.1, 2.5, k)), blink=lt - .9)
        bpy.context.view_layer.update()
        h = sorted((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda p: -p.x)
        MG.location, MG.rotation_euler = h[0] + Vector((.03, -.10, .22)), (0, .15 + .1 * math.sin(lt * 5), 0)
        cam((lerp(1.6, -.4, ease(u)), lerp(-2.6, -3.5, u), lerp(.7, 1.5, u)), (.05, 0, lerp(.95, 1.05, u)), 27, roll=lerp(.10, -.08, u))
        return {}
    return anim
