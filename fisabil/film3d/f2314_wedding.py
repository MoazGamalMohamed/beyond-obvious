"""FILM 23, scene 14: the wedding.

Lines: (a chorus: krak-krak-krak, more and more) 0 B what is this noise?! Where is the band that I paid for? | 1 Z this is the singing of the grooms. They are calling the brides! | 2 B but they sing like ducks! | 3 Z do not tell them. They are very proud | 4 B and where is the bride? | 5 Z there. And she too... spent the winter frozen | 6 B she too?! And I was afraid to tell her! |
(two small bells; the lanterns rise) 7 Z and in the water... a thousand eggs, like beads of glass! | 8 B a thousand?! I shall need chairs for children! | 9 B and when do the little ones grow up? | 10 Z before the ice comes back. They have one summer only | 11 B congratulations! I have crossed off the last line in my list | 12 Z not the last line. Read what is under it | 13 B who... woke... his heart?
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
try:
    from f2313_race import Hop, claw
except ImportError:
    pass
SOURCES = [(1, 2, "Missouri Department of Conservation"), (7, 7, "Missouri Department of Conservation"), (10, 10, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .38
    m5 = w(5) + (e(5) - w(5)) * .30
    m7 = w(7) + (e(7) - w(7)) * .34
    m10 = w(10) + (e(10) - w(10)) * .48
    return [dict(t0=0, f=live(s_chorus)), dict(t0=w(0) - .3, f=live(s_noise)), dict(t0=m0, f=live(s_band)), dict(t0=w(1) - .3, f=live(s_song)), dict(t0=w(2) - .3, f=live(s_ducks)), dict(t0=w(3) - .3, f=live(s_proud)), dict(t0=w(4) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_bride)), dict(t0=m5, f=live(s_winter)),
            dict(t0=w(6) - .3, f=live(s_relief)), dict(t0=e(6) + .1, f=live(s_vows)), dict(t0=m7, f=live(s_eggs)), dict(t0=w(8) - .3, f=live(s_chairs)), dict(t0=w(9) - .2, f=live(s_grow)), dict(t0=m10, f=live(s_leave)), dict(t0=w(11) - .3, f=live(s_list)), dict(t0=w(12) - .3, f=live(s_under)), dict(t0=w(13) - .3, f=live(s_read))]


ZW = .10


def feast(seed=1, k=1., c=(0, 3.0), rx=3.0, ry=1.9, lan=True, reeds=90, trees=12, near=None):
    """The pond of the wedding by night: black water, lanterns on strings between birches, small lights on the water. Returns (h, set(t, on))."""
    h = X.wood("green", "wnight", k, seed, trees=trees, clear=c[1] + 1.2, near=near or c[1] + 2.6)
    X.pond(c, rx, ry, z=ZW, col=(.012, .065, .050), reeds=reeds, seed=seed)
    L_ = []
    if lan:
        for a, b, n in (((-3.2, c[1] + 1.2, 2.5), (.2, c[1] + 1.9, 2.7), 6), ((.2, c[1] + 1.9, 2.7), (3.2, c[1] + 1.0, 2.4), 6), ((-3.3, 1.0, 2.3), (-3.2, c[1] + 1.2, 2.5), 4), ((3.2, c[1] + 1.0, 2.4), (3.4, .9, 2.3), 4)):
            L_.append(X.Lanterns(a, b, n=n, sag=.35, r=.13, seed=seed + n, watt=17))
    q = random.Random(seed)
    B_ = []
    for i in range(9):
        a, r = q.uniform(0, 6.28), q.uniform(.45, .85)
        E = K.empty("bt", (c[0] + rx * r * math.cos(a), c[1] + ry * r * math.sin(a), ZW))
        X.leaf(E, (0, 0, .012), .12, (0, 4, 1)[i % 3], rot=(0, 0, q.uniform(0, 6)), seed=i, curl=.25)
        K.prim("cylinder", "bt", X.CREAM(), E, loc=(0, 0, .035), radius=.022, depth=.05, vertices=20)
        K.prim("uv_sphere", "bt", K.pbr("flm", (1, .5, .08), .4, emit=(1, .46, .06), es=4.), E, loc=(0, 0, .078), scale=(.009, .009, .020), segments=14, ring_count=10)
        B_.append((E, q.uniform(0, 6)))
    GF = W.Dots(60, (1, .72, .20), 3., "glw")
    r_ = np.random.default_rng(seed).random((60, 4))

    def set_(t, on=1.):
        for l in L_:
            l.set(t, on)
        for e, p in B_:
            e.rotation_euler = (.05 * math.sin(t * 1.3 + p), .05 * math.cos(t * 1.1 + p), .3 * math.sin(t * .4 + p))
        GF.set(np.column_stack([7 * (r_[:, 0] - .5) + .3 * np.sin(t * .7 + 9 * r_[:, 3]), .6 + 4.4 * r_[:, 1], .4 + 1.6 * r_[:, 2] + .15 * np.sin(t + 7 * r_[:, 3])]), .008 * np.clip(np.sin(t * 1.6 + 20 * r_[:, 3]), .05, 1))
    return h, set_


class Singer:
    """A groom that floats or sits and calls: both sacs blow up with each krak. set(t)."""

    def __init__(self, loc, rot, s=.8, i=0, bow=False, simple=True):
        self.F, self.p, self.z = X.Frog(loc, rot, s, bow=bow, simple=simple, dark=i), i * 1.37, loc[2]
        self.R = [K.prim("torus", "rg", K.pbr("rgm3", (.25, .34, .20), .05, coat=1.), None, loc=(loc[0], loc[1], ZW + .006), major_radius=1., minor_radius=.02, major_segments=56, minor_segments=8) for _ in range(2)] if loc[2] < ZW + .02 else []
        self.s = s

    def set(self, t, look=(0, 0)):
        c = (t * 1.05 + self.p) % 1
        k = max(0, math.sin(PI * seg(c, .0, .16))) + max(0, math.sin(PI * seg(c, .20, .36))) + max(0, math.sin(PI * seg(c, .40, .58)))
        self.F.set(ice=0, sac=min(1, k), look=look, breathe=t * 5 + self.p)
        self.F.E.location.z = self.z + .010 * math.sin(t * 2 + self.p) + .008 * k
        for i, o in enumerate(self.R):
            f = (c + .5 * i) % 1
            o.scale = (self.s * (.28 + .5 * f),) * 2 + (.35 * (1 - f) + .01,)
        return k


def s_chorus(S, T):
    """Krak-krak-krak. The black pond full of lantern light, thirty small heads in it, each with two bubbles at the cheeks that glow in the light; rings cross rings; the camera glides over the water among them."""
    h, fe = feast(1, 1.1, c=(0, 2.6), rx=3.6, ry=2.4)
    q = random.Random(2)
    P = []
    while len(P) < 19:
        p = (q.uniform(-2.6, 2.6), q.uniform(.75, 4.2))
        if ((p[0]) / 3.1) ** 2 + ((p[1] - 2.6) / 2.0) ** 2 < 1 and all(math.hypot(p[0] - a, p[1] - b) > .55 for a, b in P) and abs(p[0] - .1) > .22:
            P.append(p)
    G = [Singer((x, y, ZW - .055), q.uniform(-1.1, 1.1), q.uniform(.75, .95), i, bow=i % 5 == 0) for i, (x, y) in enumerate(P)]
    A.key(.9, (0, 1.4, .3), warm=(1, .74, .38))
    LT = K.light("AREA", (-1.6, -.8, 1.8), 55, (1, .70, .34), .8, (0, 2, .1))
    LT.visible_glossy = False

    def anim(t, lt, u):
        fe(t)
        for g in G:
            g.set(t, look=(.2 * math.sin(t + g.p), .1))
        cam((lerp(-.7, .45, ease(u)), lerp(-.9, .15, ease(u)), lerp(.42, .52, u)), (lerp(-.1, .15, u), 2.8, lerp(.22, .28, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_noise(S, T):
    """What is this noise?! Burghi at the shore, both claws on his ears, eyes tight; the noise shakes him like a spoon in a glass; left and right on the moss frogs shout directly into his face."""
    h, fe = feast(2, 1.05, c=(0, 3.2))
    b = X.burghi()
    G = [Singer((-.62, .10, h(-.6, .1) + .42), .95, 1.05, 0, simple=False), Singer((.66, .16, h(.6, .1) + .34), -.95, 1.0, 1, simple=False), Singer((-1.15, .75, h(-1.1, .7) + .02), .8, .9, 2)]
    for x, y, z_, r in ((-.62, .12, .2, .24), (.66, .18, .16, .22)):
        K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(x, y, h(x, y) + z_), scale=(r * 1.2, r, z_ + .02), segments=44, ring_count=26)
    A.key(1.15, (0, .3, 1.), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        k = sum(g.set(t) for g in G)
        s = .035 * k * math.sin(lt * 47)
        bu(T, t, lt, b, s, .45, .10 * math.sin(lt * 3), z=h(0, .4), look=(.6 * math.sin(lt * 5), 0), wide=lerp(.3, 1.1, seg(u, .4, .55)), brow=lerp(-.8, .6, seg(u, .4, .55)), tilt=2 * s, arms=(2.42, 2.42), blink=.09 if u < .42 else 9)
        cam((lerp(.6, -.45, ease(u)), lerp(-1.75, -1.55, u) + s, lerp(1.0, 1.15, u)), (0, .35, lerp(.96, 1.02, u)), 22, roll=lerp(.06, -.05, u) + .4 * s)
        return {}
    return anim


def s_band(S, T):
    """Where is the band that I paid for? A bandstand of a tree stump under a lantern arch: a tiny double bass of a walnut, a drum of an acorn cap, three stools... empty; a moth sits on the drum."""
    h, fe = feast(3, 1.0, c=(0, 4.6), near=7.)
    K.prim("cylinder", "st", X.WALN(), None, loc=(.10, .30, h(0, .3) + .16), radius=.72, depth=.36, vertices=90, bevel=.02)
    zt = h(0, .3) + .34
    for i in range(3):
        K.prim("torus", "st", mat("rng", (.30, .17, .06), .8), None, loc=(.10, .30, zt + .001), major_radius=.18 + .19 * i, minor_radius=.006, major_segments=80, minor_segments=6)
    LN = X.Lanterns((-.75, .75, zt + 1.0), (.95, .75, zt + 1.0), n=5, sag=-.16, r=.075, watt=9)
    for x in (-.75, .95):
        K.tube("ps", [(x, .75, zt - .3), (x, .75, zt + 1.)], .018, X.CREAM(), None)
    wn = K.pbr("wal", (.42, .20, .055), .3, coat=.9, bump=.8, bscale=9)
    BS = K.empty("bs", (-.30, .38, zt))
    BS.rotation_euler = (-.12, .10, .3)
    K.prim("uv_sphere", "bs", wn, BS, loc=(0, 0, .15), scale=(.13, .055, .135), segments=44, ring_count=28)
    K.prim("uv_sphere", "bs", wn, BS, loc=(0, 0, .30), scale=(.095, .050, .095), segments=44, ring_count=28)
    K.tube("bs", [(0, -.02, .34), (0, -.03, .64)], .016, X.INK(), BS)
    K.prim("uv_sphere", "bs", X.INK(), BS, loc=(0, -.03, .66), scale=(.022, .022, .035), segments=16, ring_count=10)
    for i in range(4):
        x = -.018 + .012 * i
        K.tube("bs", [(x, -.060, .10), (x * .7, -.062, .24), (x * .5, -.048, .64)], .0022, X.BRASS(), BS)
    DR = K.empty("dr", (.16, .20, zt))
    V.lathe("dr", [(0, 0), (.10, .01), (.145, .06), (.15, .13), (0, .13)], K.pbr("acn", (.30, .17, .05), .6, bump=2., bscale=16), DR, n=60)
    K.prim("cylinder", "dr", X.CREAM(), DR, loc=(0, 0, .135), radius=.142, depth=.012, vertices=60)
    for x, y in ((-.05, .52), (.46, .42), (.42, .08)):
        K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(x, y, zt + .04), scale=(.09, .09, .06), segments=30, ring_count=18)
    TR = K.empty("tr", (.44, .10, zt + .12))
    K.tube("tr", [(-.12, 0, .02), (0, 0, .03), (.09, 0, .04), (.10, 0, .09), (0, 0, .10), (-.05, 0, .07)], .010, X.BRASS(), TR)
    V.lathe("tr", [(.012, 0), (.018, .04), (.05, .08), (.052, .082), (.016, .04)], X.BRASS(), TR, n=40).rotation_euler = (0, -PI / 2, 0)
    MO = K.empty("mo", (0, 0, 0))
    K.tube("mo", [(0, .03, .01), (0, 0, .015), (0, -.03, .012)], .009, mat("mob", (.42, .32, .18), .9), MO)
    wg = [K.mesh("mo", [(0, .02, 0), (s * .07, .035, 0), (s * .06, -.025, 0), (0, -.015, 0)], [(0, 1, 2, 3)], mat("mow", (.70, .55, .28), .8, sss=.2), MO, smooth=False) for s in (-1, 1)]
    A.key(1.1, (0, .3, .6), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        LN.set(t, 1.)
        k = ease(seg(u, .05, .45))
        MO.location = Vector((.9 - .74 * k + .05 * math.sin(9 * lt) * (1 - k), -.3 + .48 * k, zt + .15 + .5 * (1 - k) + .05 * math.sin(7 * lt) * (1 - k)))
        MO.rotation_euler.z = 1.2 - 1.6 * k
        a = .9 * abs(math.sin(lt * 24)) if k < .98 else .15 + .1 * math.sin(lt * 3)
        for s, o in zip((-1, 1), wg):
            o.rotation_euler.y = -s * a
        cam((lerp(-.75, .65, ease(u)), lerp(-1.35, -1.10, u), lerp(1.05, .82, u)), (lerp(.0, .10, u), .35, lerp(.62, .58, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_song(S, T):
    """This is the singing of the grooms. Close, on a mossy stone in the water, our groom with the bow tie: he draws breath, his flanks swell, both sacs blow up like glass bubbles with lantern light in them; behind him Ziad, elbows on his knees, smiles at him."""
    h, fe = feast(4, 1.05, c=(0, 1.6), rx=2.6, ry=1.6)
    K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(.10, .35, .02), scale=(.44, .32, .24), segments=60, ring_count=34)
    G = Singer((.10, .30, .245), .30, 1.25, 0, bow=True, simple=False)
    H = [Singer((x, y, ZW - .05), a, .8, i + 3) for i, (x, y, a) in enumerate(((-.95, 1.2, .6), (-.35, 1.9, .2), (.9, 1.5, -.5), (.45, 2.3, -.1)))]
    A.key(1.15, (0, .3, .5), warm=(1, .76, .42))
    LT = K.light("AREA", (.9, 1.2, .9), 22, (1, .66, .28), .4, (.1, .3, .4))
    LT.visible_glossy = False

    def anim(t, lt, u):
        fe(t)
        G.set(t, look=(.15 * math.sin(lt), .15))
        for g in H:
            g.set(t)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.05, -.90, u), lerp(.62, .50, u)), (.06, .4, lerp(.44, .46, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def duck(loc=(0, 0, 0), rot=0., s=1.):
    """A round duck: walnut back, cream breast, green head, amber bill. Faces -y. Returns (E, head, jaw)."""
    E = K.empty("dk", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    br, cr = K.pbr("dkb", (.20, .115, .045), .7, bump=1.2, bscale=22, col2=(.34, .22, .10), cscale=6), K.pbr("dkc", (.62, .52, .32), .8, bump=.8, bscale=26)
    gn, am = K.pbr("dkg", (.012, .16, .085), .22, coat=.9, bump=.4, bscale=30), K.pbr("dka", (.72, .36, .03), .35, coat=.6)
    K.prim("uv_sphere", "dk", br, E, loc=(0, .04, .10), rot=(.12, 0, 0), scale=(.20, .33, .155), segments=60, ring_count=36)
    K.prim("uv_sphere", "dk", cr, E, loc=(0, -.13, .08), scale=(.165, .19, .14), segments=50, ring_count=30)
    K.prim("cone", "dk", br, E, loc=(0, .38, .17), rot=(-1.15, 0, 0), scale=(1.5, .5, 1), radius1=.075, radius2=.01, depth=.20, vertices=30)
    for q in (-1, 1):
        K.prim("uv_sphere", "dk", br, E, loc=(q * .17, .08, .13), rot=(.12, 0, q * .12), scale=(.055, .25, .105), segments=40, ring_count=24)
    K.tube("dk", [(0, -.20, .16), (0, -.24, .28), (0, -.25, .38)], .072, gn, E, [1.25, .95, .95])
    K.prim("torus", "dk", X.CREAM(), E, loc=(0, -.225, .235), rot=(.25, 0, 0), major_radius=.072, minor_radius=.013, major_segments=44)
    H = K.empty("dkh", (0, -.26, .42), E)
    K.prim("uv_sphere", "dk", gn, H, scale=(.100, .118, .098), segments=50, ring_count=30)
    K.prim("uv_sphere", "dk", am, H, loc=(0, -.165, -.008), scale=(.052, .100, .020), segments=36, ring_count=18)
    J = K.empty("dkj", (0, -.09, -.030), H)
    K.prim("uv_sphere", "dk", am, J, loc=(0, -.065, 0), scale=(.045, .090, .014), segments=36, ring_count=16)
    for q in (-1, 1):
        K.prim("uv_sphere", "dk", X.CREAM(), H, loc=(q * .066, -.068, .036), scale=(.026, .022, .030), segments=24, ring_count=16)
        K.prim("uv_sphere", "dk", X.INK(), H, loc=(q * .076, -.088, .036), scale=(.012, .010, .016), segments=16, ring_count=10)
    return E, H, J


def s_ducks(S, T):
    """But they sing like ducks! A duck swims between the grooms, stops, listens, looks at them left, looks at them right; quack? Krak-krak-krak, they answer; it paddles away backwards."""
    h, fe = feast(5, 1.05, c=(0, 2.2), rx=3.2, ry=2.1)
    E, H, J = duck((0, 0, 0), 0, 1.25)
    G = [Singer((x, y, ZW - .05), a, .95, i, bow=i == 1) for i, (x, y, a) in enumerate(((-.85, .75, 1.2), (.95, .85, -1.2), (-.60, 1.9, .5), (.75, 2.0, -.5), (1.6, 1.5, -.9)))]
    A.key(1.15, (0, .9, .5), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        for g in G:
            g.set(t)
        k = ease(seg(u, .0, .35))
        bk = ease(seg(u, .80, 1.))
        E.location = (.05 + .02 * math.sin(lt * 2), lerp(2.4, 1.0, k) + .7 * bk, ZW - .02 + .012 * math.sin(lt * 3))
        E.rotation_euler = (.03 * math.sin(lt * 3), 0, .10 * math.sin(lt * 1.2))
        lk = .9 * (seg(u, .36, .42) - 2 * seg(u, .52, .58) + seg(u, .70, .75))
        H.rotation_euler = (.12 * seg(u, .7, .75), .22 * lk, lk)
        J.rotation_euler.x = .5 * max(0, math.sin(PI * seg(u, .62, .70)))
        cam((lerp(.8, -.55, ease(u)), lerp(-1.25, -1.05, u), lerp(.42, .62, u)), (.02, 1.0, lerp(.42, .46, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_proud(S, T):
    """Do not tell them. They are very proud. Ziad whispers, finger at his lips; on a moss cushion before him three grooms in a row, breast out, bow ties straight, chins up like opera singers."""
    h, fe = feast(6, 1.05, c=(0, 3.4))
    z = X.ziad((0, 0, 0), 0, cap=False)
    K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(.10, -.12, h(0, 0) + .30), scale=(.82, .30, .42), segments=70, ring_count=40)
    F = [X.Frog((-.38 + .46 * i, -.14, h(0, 0) + (.655, .71, .675)[i]), (.22, .0, -.22)[i], .82, dark=i) for i in range(3)]
    A.key(1.15, (0, .2, 1.1), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (.02, .62, h(0, .6)), (0, .02, -.05)
        zi(T, t, z, (.22, -.32, 1.10, .1, .3), (-.03, -.345, lerp(1.20, 1.52, ease(seg(u, .0, .2))), .05, .05), 1, yaw=.12 * g, pitch=.10, brows=.8, blink=lt - 1.1)
        for i, f in enumerate(F):
            f.set(ice=0, look=(0, .45), breathe=lt * 3 + i, lid=.5 + .3 * math.sin(lt * .9 + i), squash=1.05, sac=.12 + .1 * math.sin(lt * 3 + i))
            f.I.rotation_euler = (0, -.16, -PI / 2)
        cam((lerp(-.65, .5, ease(u)), lerp(-1.75, -1.55, u), lerp(1.15, 1.25, u)), (.03, .2, lerp(1.08, 1.12, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_where(S, T):
    """And where is the bride? Burghi goes along the shore with his list, lifts a leaf: a frog; lifts another: a snail; looks under his own hat: a frog."""
    h, fe = feast(7, 1.05, c=(0, 3.4))
    b = X.burghi(hat=False)
    HT = K.empty("ht", (0, 0, 0))
    V.lathe("ht", [(.32, 0), (.33, .012), (.30, .025), (.205, .03), (.20, .07), (.215, .30), (.205, .32), (0, .32)], mat("htm", (.085, .040, .020), .85, bump=.5, bscale=40), HT, n=70)
    K.prim("cylinder", "ht", mat("htb", (.62, .24, .03), .8), HT, loc=(0, 0, .075), radius=.208, depth=.055, vertices=70)
    F = X.Frog((0, 0, 0), .1, .72)
    SC, TK = X.scroll(None, .95, done=8)
    A.key(1.15, (0, .3, 1.1), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        k = ease(seg(u, .35, .55))
        g = math.sin(lt * 3)
        bu(T, t, lt, b, .04, .42, lerp(-.5, .05, seg(u, .25, .4)), z=h(0, .4), look=(lerp(.5 * g, 0, k), lerp(-.2, .7, k)), wide=lerp(.7, 1.1, k), brow=1, tilt=.04 * g, arms=(1.5, lerp(1.4, 2.7, k)), blink=9)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world
        a = hd @ Vector((0, .02, .33))
        HT.location = a.lerp(claw(1) + Vector((-.10, .02, .06)), k)
        HT.rotation_euler = (0, .8 * k, 0)
        F.E.location, F.E.rotation_euler.z = hd @ Vector((0, .02, .375)), .1 + .1 * g
        F.E.scale = (.72 * max(.02, seg(k, .15, .4)),) * 3
        F.set(ice=0, look=(.3 * g, .1), breathe=lt * 5)
        SC.location = claw(-1) + Vector((0, -.05, .02))
        SC.rotation_euler = (0, .05 * g, .2)
        cam((lerp(.7, -.4, ease(u)), lerp(-1.85, -1.65, u), lerp(1.05, 1.25, u)), (.02, .35, lerp(1.08, 1.22, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def lily(loc, r=.42):
    """A wide leaf on the water with a notch and small buds."""
    n = 60
    v = [(0, 0, .012)] + [(r * math.cos(a), r * math.sin(a), .012 + .020 * (1 + math.sin(5 * a)) * .5) for a in np.linspace(.18, 2 * PI - .18, n)]
    o = K.mesh("ly", v, [(0, i, i + 1) for i in range(1, n)], K.pbr("lyl", (.07, .22, .045), .35, coat=.6, bump=.5, bscale=9, sss=.1), None, loc=loc)
    o.modifiers.new("s", "SOLIDIFY").thickness = .008
    return o


def s_bride(S, T):
    """There. The reeds part like a curtain; on a round green leaf in the middle of the lights she sits: a wreath of leaves with pearls for a veil; she opens her eyes; small rings of light go out from her."""
    h, fe = feast(8, 1.1, c=(0, 1.8), rx=3.2, ry=2.0, reeds=60)
    lily((0, 1.25, ZW), .48)
    F = X.Frog((0, 1.22, ZW + .02), .15, 1.25, bow=False, veil=True)
    RD = []
    q = random.Random(4)
    g_ = mat("ms_r2", (.24, .34, .07), .7, sss=.1)
    for i in range(44):
        s = -1 if i % 2 else 1
        e = K.empty("re", (s * q.uniform(.03, .75), q.uniform(-.15, .12), -.05))
        l = q.uniform(.8, 1.4)
        K.tube("re", [(0, 0, 0), (.02, 0, l * .5), (q.uniform(-.1, .1), 0, l)], .017, g_, e, [1, .8, .15])
        RD.append((e, s, q.uniform(.85, 1.3)))
    LT = K.light("AREA", (.2, .6, 2.0), 40, (1, .78, .44), .5, (0, 1.2, .3))
    LT.visible_glossy = False
    A.key(.9, (0, 1.2, .5), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        k = ease(seg(u, .05, .50))
        for e, s, j in RD:
            e.rotation_euler = (.04 * math.sin(lt * 1.5 + 3 * j), s * k * .95 * j, 0)
        F.set(ice=0, lid=1 - ease(seg(u, .45, .62)), look=(.10 * math.sin(lt), .1), breathe=lt * 3)
        F.E.location.z = ZW + .02 + .008 * math.sin(lt * 1.6)
        cam((lerp(-.5, .30, ease(u)), lerp(-1.25, -.25, ease(u)), lerp(.62, .55, u)), (0, 1.2, lerp(.38, .34, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_winter(S, T):
    """And she too spent the winter frozen. The green runs out of the picture from left to right: snow, blue-green dusk; under two leaves, as white as sugar, sits the bride, with her small wreath of ice; next to her, a hand away under the next leaf, the groom; neither knew."""
    h = X.wood("snow", "wnight", 1., 84, trees=11, clear=2., near=3.6)
    SN = X.Fall(260, ((-3, 3), (-1.2, 5), 3.4), seed=4)
    q = random.Random(6)
    c = ((-.44, .10), (.46, .16))
    F = [X.Frog((*c[0], h(*c[0]) + .01), .25, .85, bow=False, veil=True), X.Frog((*c[1], h(*c[1]) + .01), -.25, .85)]
    for x, y in c:
        X.leaf(None, (x, y + .11, h(x, y) + .28), .26, 1, rot=(PI, .36, PI / 2 + .3), seed=3, curl=.10)
        for i in range(12):
            a = q.uniform(.2, 2.9)
            X.leaf(None, (x + .30 * math.cos(a), y + .26 * math.sin(a), h(x, y) + .04), .10, (0, 1, 3)[i % 3], rot=(q.uniform(-.4, .4), q.uniform(-.4, .4), a), seed=i)
        K.prim("uv_sphere", "hs", X.SNOWM(), None, loc=(x, y + .20, h(x, y) + .305), scale=(.17, .12, .035), segments=36, ring_count=18)
    K.light("AREA", (-1.4, -1.4, 1.6), 24, (1, .80, .50), .8, (0, .1, .2)).visible_glossy = False
    A.key(1.0, (0, .1, .3), cool=(.4, 1, .75))

    def anim(t, lt, u):
        SN(t, .9, .3)
        for f in F:
            f.set(ice=1)
        cam((lerp(-1.05, .35, ease(u)), lerp(-1.10, -1.45, u), lerp(.38, .55, u)), (lerp(-.38, .0, ease(u)), .15, lerp(.20, .22, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_relief(S, T):
    """She too?! And I was afraid to tell her! Burghi lets himself fall backwards into the reeds, arms wide, laughs up to the lanterns; a sheaf of unsent letters drops out of his hat."""
    h, fe = feast(9, 1.05, c=(0, 3.4))
    b = X.burghi()
    n = 22
    r_ = np.random.default_rng(4).random((n, 5))
    LT = [K.prim("cube", "lt", X.CREAM(), None, scale=(.075, .05, .003), size=2) for _ in range(n)]
    for o in LT:
        K.prim("uv_sphere", "lt", X.RUST(), o, loc=(0, 0, 1.4), scale=(.16, .24, 1.2), segments=16, ring_count=8)
    A.key(1.15, (0, .3, 1.), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        k = ease(seg(u, .38, .62))
        g = math.sin(lt * 9)
        bu(T, t, lt, b, .0, .42 + .15 * k, .08, z=h(0, .4) + .02 * abs(g) * (1 - k), look=(0, lerp(.1, .5, k)), wide=lerp(1.15, .8, k), brow=1, tilt=.05 * g * (1 - .6 * k), arms=(lerp(1.6, 2.3, k), lerp(1.6, 2.3, k)), blink=9 if u < .7 else (.09 if (lt * 1.4) % 1 < .5 else 9))
        b.rotation_euler.x = -.42 * k
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world @ Vector((0, .02, .62))
        for i, o in enumerate(LT):
            f = max(0, (u - .40 - .18 * r_[i, 0])) * (T.we(6) - T.w(6))
            a = 6.28 * r_[i, 1]
            p = hd + Vector(((.5 + .5 * r_[i, 2]) * f * math.cos(a), (.4 * r_[i, 3]) * f * math.sin(a) - .25 * f, 1.0 * f - 1.1 * f * f))
            zf = h(p.x, p.y) + .02 + .004 * i
            o.location = (p.x, p.y, max(zf, p.z)) if f > 0 else (0, 0, -5)
            o.rotation_euler = (3 * r_[i, 3] * f, 4 * r_[i, 4] * f, a) if p.z > zf else (0, 0, a)
        cam((lerp(-.7, .5, ease(u)), lerp(-1.95, -1.75, u), lerp(1.0, 1.2, u)), (0, .4, lerp(1.02, .98, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_vows(S, T):
    """Two small bells. Groom and bride face each other on the leaf, lanterns let go of their strings and rise, one after the other, a slow amber rain that falls upwards; Ziad and Burghi hold a string of flowers over the two."""
    h, fe = feast(10, 1.0, c=(0, 1.7), rx=3.0, ry=1.9, lan=False)
    lily((0, .95, ZW), .62)
    F = [X.Frog((-.27, .95, ZW + .02), 1.25, .95), X.Frog((.27, .95, ZW + .02), -1.25, .95, bow=False, veil=True)]
    q = random.Random(3)
    LS = []
    for i in range(34):
        r = q.uniform(.07, .12)
        m = K.pbr("rl%d" % (i % 3), ((.72, .30, .03), (.62, .22, .02), (.74, .42, .06))[i % 3], .6, emit=((1, .42, .06), (1, .32, .03), (1, .54, .10))[i % 3], es=1.6)
        o = K.prim("uv_sphere", "rl", m, None, scale=(r, r, r * 1.2), segments=34, ring_count=22)
        o.visible_shadow = False
        LS.append((o, q.uniform(-3.4, 3.4), q.uniform(.9, 5.5), q.uniform(0, 1), q.uniform(.7, 1.2)))
    LG = [K.light("POINT", (x, y, 1.6), 26, (1, .56, .20), .25) for x, y in ((-1.2, 2.2), (1.3, 2.0), (0, 1.0))]
    BL = []
    for s in (-1, 1):
        e = K.empty("bl", (s * .10, .93, .86))
        V.lathe("bl", [(0, .075), (.022, .072), (.034, .05), (.042, .012), (.060, -.012), (.056, -.014), (.036, .010), (0, .05)], X.BRASS(), e, n=40)
        K.prim("uv_sphere", "bl", X.INK(), e, loc=(0, 0, -.014), radius=.012, segments=14, ring_count=10)
        BL.append((e, s))
    K.tube("ar", [(-.62, .98, ZW), (-.60, .98, .50), (-.36, .98, .86), (0, .98, .95), (.36, .98, .86), (.60, .98, .50), (.62, .98, ZW)], .016, X.CREAM(), None)
    for i in range(46):
        a = PI * i / 45
        X.leaf(None, (.61 * math.cos(a) + q.uniform(-.03, .03), .98 + q.uniform(-.04, .04), .32 + .63 * math.sin(a)), .052, (2, 4, 0)[i % 3], rot=(q.uniform(-1, 1), q.uniform(-1, 1), a), seed=i)
    A.key(1.0, (0, .9, .4), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        for o, x, y, p, v in LS:
            f = max(0, lt * .30 * v - .25 * p)
            o.location = (x + .15 * math.sin(lt + 9 * p), y, .75 + 1.3 * p + 1.5 * f)
        for l in LG:
            l.location.z = 1.4 + .35 * lt
        for e, s in BL:
            e.rotation_euler = (0, .55 * math.sin(lt * 7 + s) * math.exp(-.35 * lt), 0)
        g = seg(u, .30, .60)
        F[0].set(ice=0, look=(0, .1 + .15 * math.sin(PI * g)), breathe=lt * 4, lid=.4 * g)
        F[1].set(ice=0, look=(0, .05), breathe=lt * 4 + 1, lid=1 if .35 < g < .5 else .1)
        F[0].E.location.x = -.27 + .035 * ease(g)
        F[1].E.location.x = .27 - .035 * ease(g)
        cam((lerp(.45, -.40, ease(u)), lerp(-.75, -1.45, ease(u)), lerp(.45, .75, u)), (0, 1.0, lerp(.45, .85, ease(u))), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_eggs(S, T):
    """And in the water a thousand eggs, like beads of glass! Under the surface: a great round cloud of clear beads, each with a dark grain; the lantern light from above breaks in every one; two frogs swim past."""
    K.world((.02, .06, .045), .9)
    H_.gradient((0, 40, -8), (120, 60), [(0, (.012, .035, .025)), (.4, (.03, .11, .075)), (.62, (.10, .24, .12)), (.75, (.36, .34, .11)), (1, (.60, .40, .10))], .9)
    n = 420
    q = np.random.default_rng(6)
    P = []
    while len(P) < n:
        p = q.normal(size=3)
        p = p / np.linalg.norm(p) * .56 * q.random() ** .34
        p[2] *= .78
        if all(np.linalg.norm(p - a) > .062 for a in P[-160:]):
            P.append(p)
    gl = K.pbr("egg", (.72, .86, .56), .03, coat=1., alpha=.24, emit=(.9, .8, .4), es=.05)
    EM = K.empty("em", (0, .9, .85))
    m = W.mat("egd", (.040, .024, .012), .5) if hasattr(W, "mat") else X.INK()
    E1 = []
    for i, p in enumerate(P):
        o = K.prim("uv_sphere", "eg", gl, EM, loc=tuple(p), radius=.045, segments=20, ring_count=14)
        E1.append(o)
        K.prim("uv_sphere", "eg", m, EM, loc=tuple(p), scale=(.014, .011, .012), segments=12, ring_count=8)
    X.thin(*E1)
    ST = K.tube("tg", [(-1.2, 1.1, -.4), (-.5, 1.0, .30), (.1, .95, .80), (.9, 1.05, 1.5)], .03, mat("twg", (.16, .10, .04), .9), None, [1.2, 1, .8, .5])
    F = [X.Frog((0, 0, 0), 0, .9), X.Frog((0, 0, 0), 0, .9, bow=False, veil=True)]
    K.light("AREA", (.4, .4, 3.0), 90, (1, .74, .36), 1., (0, .9, .8))
    K.light("AREA", (0, 3.2, 1.2), 70, (.6, 1, .7), 1.2, (0, .9, .8)).visible_glossy = False
    A.key(.8, (0, .9, .8), warm=(1, .76, .42))
    BB = W.Dots(60, (.80, .92, .60), .4, "bub")
    r_ = np.random.default_rng(4).random((60, 4))

    def anim(t, lt, u):
        EM.rotation_euler = (.05 * math.sin(lt * .8), .04 * math.sin(lt * .6), .25 * u)
        s = 1 + .010 * math.sin(lt * 2)
        EM.scale = (s, s, s)
        for i, f in enumerate(F):
            k = u * 1.15 - .18 * i
            f.E.location = (lerp(1.7, -1.7, k), 1.75 - .2 * i, .55 + .7 * math.sin(2.4 * k + .4) + .12 * i)
            f.E.rotation_euler = (.1, 0, -PI / 2 - .1)
            f.set(ice=0, leap=.5 + .5 * math.sin(lt * 5 + i), breathe=lt)
        BB.set(np.column_stack([3 * (r_[:, 0] - .5), 2.4 * r_[:, 1], 2 * ((r_[:, 2] + .15 * lt) % 1)]), .005 + .009 * r_[:, 3])
        cam((lerp(-.85, .45, ease(u)), lerp(-.85, -.45, u), lerp(.65, .95, u)), (0, .9, .85), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_chairs(S, T):
    """A thousand?! I shall need chairs for children! Burghi behind a tower of chairs no higher than a thumb; he puts another on top, another; the tower is taller than he; it waves."""
    h, fe = feast(12, 1.05, c=(0, 4.0))
    b = X.burghi()
    wd = [mat("ch%d" % i, c, .6, coat=.4) for i, c in enumerate(((.62, .28, .03), (.12, .30, .10), (.56, .44, .14)))]
    CH = []
    q = random.Random(4)

    def chair_(m, p, a, tip=0.):
        e = K.empty("cr", p)
        e.rotation_euler = (tip, 0, a)
        K.prim("cube", "cr", m, e, loc=(0, 0, .085), scale=(.052, .050, .007), size=2)
        K.prim("cube", "cr", m, e, loc=(0, .046, .145), scale=(.050, .006, .045), size=2)
        for x in (-.042, .042):
            for y in (-.042, .042):
                K.prim("cube", "cr", m, e, loc=(x, y, .04), scale=(.007, .007, .042), size=2)
        return e
    for i in range(40):
        x, y = q.uniform(-1.4, 1.5), q.uniform(-.35, .9)
        if abs(x + .35) > .4 or y < -.1:
            chair_(wd[i % 3], (x, y, h(x, y)), q.uniform(0, 6.28), q.choice((0, 0, 0, -PI / 2)))
    N_ = 15
    for i in range(N_):
        CH.append(chair_(wd[i % 3], (0, 0, 0), q.uniform(-.5, .5)))
    A.key(1.15, (0, .3, 1.), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        k = 9 + 5.99 * u
        x, z_, th = .42, h(.4, .1), 0
        for i, e in enumerate(CH):
            on = seg(k, i, i + .6)
            th += .016 * math.sin(lt * 2.3) * (1 + u)
            e.location = (x, .10, z_ + .5 * (1 - ease(on)))
            e.rotation_euler = (0, th, e.rotation_euler.z)
            e.scale = (max(.001, min(1, on * 3)),) * 3
            x, z_ = x + .115 * math.sin(th), z_ + .115 * math.cos(th)
        g = math.sin(lt * 9)
        bu(T, t, lt, b, -.36, .42, .35, z=h(-.3, .4) + .03 * abs(g), look=(.5, lerp(.0, .5, u)), wide=1.1, brow=1, tilt=.05 * g, arms=(2.0 + .3 * g, lerp(1.6, 2.5, u)), blink=9)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.85, -2.05, u), lerp(.55, 1.05, u)), (lerp(-.02, .06, u), .3, lerp(.90, 1.08, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def tad(s=1., k=0):
    """A tadpole. +x forward. Returns (E, tail, legs)."""
    E = K.empty("tdp", (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("tdm%d" % (k % 2), ((.10, .065, .025), (.16, .10, .035))[k % 2], .35, coat=.8, bump=.3, bscale=20, sss=.1)
    K.prim("uv_sphere", "td", m, E, scale=(.115, .082, .078), segments=34, ring_count=22)
    TL = K.tube("td", [(-.08 - .07 * i, 0, 0) for i in range(6)], .040, m, E, [1.2, 1.1, .9, .65, .4, .12])
    TL.scale.y = .45
    for q in (-1, 1):
        K.prim("uv_sphere", "td", K.pbr("x_ey", (.86, .50, .06), .12, coat=1., emit=(.9, .4, .03), es=.12), E, loc=(.070, q * .052, .040), radius=.020, segments=20, ring_count=14)
        K.prim("uv_sphere", "td", X.INK(), E, loc=(.080, q * .062, .046), radius=.012, segments=14, ring_count=10)
    LG = []
    for q in (-1, 1):
        e = K.empty("tl", (-.05, q * .06, -.03), E)
        K.tube("td", [(0, 0, 0), (-.05, q * .055, -.03), (-.01, q * .085, -.06), (.03, q * .10, -.06)], .015, m, e, [1.2, 1, .8, .7])
        LG.append(e)
    return E, TL, LG


def s_grow(S, T):
    """And when do the little ones grow up? Before the ice comes back. Under water in a shaft of sun: a swarm of tadpoles, round as commas, whirls round Burghi's diving bell head; with every turn they get bigger, legs, shorter tails; a school desk of a stone, a slate."""
    K.world((.05, .10, .06), 1.)
    H_.gradient((0, 40, -8), (120, 60), [(0, (.03, .06, .035)), (.4, (.06, .20, .11)), (.7, (.22, .44, .20)), (1, (.72, .72, .32))], 1.)
    K.terrain("bot", mat("mud2", (.17, .13, .06), .95, bump=.7, bscale=6, col2=(.10, .14, .05), cscale=1.6), (24, 20), 110, lambda x, y: .10 * K.fbm(x * .6, y * .6, 3, 4) - .02, None)
    g_ = K.pbr("wed", (.10, .27, .05), .5, coat=.4, sss=.15)
    q = random.Random(6)
    WD = []
    for i in range(40):
        x, y = q.uniform(-3.2, 3.2), q.uniform(1.4, 6)
        WD.append((K.tube("wd", [(x, y, -.05), (x, y, .5), (x, y, 1.), (x, y, 1.6)], .022, g_, None, [1, .9, .7, .1]), x, y, q.uniform(.8, 1.7)))
    n = 34
    G = [(*tad(q.uniform(.75, 1.0), i), q.uniform(.45, 1.25), q.uniform(0, 6.28), q.uniform(-.40, .50), q.uniform(.7, 1.1)) for i in range(n)]
    b = X.burghi(hat=False)
    BU_ = K.prim("uv_sphere", "hel", K.pbr("helm", (.80, .94, .70), .02, coat=1., alpha=.12), bpy.data.objects["b_head"], loc=(0, 0, .22), radius=.44, segments=60, ring_count=36)
    X.thin(BU_)
    BB = W.Dots(70, (.84, .95, .66), .4, "bub")
    r_ = np.random.default_rng(5).random((70, 4))
    SU = K.light("AREA", (-1.5, .5, 5.), 420, (1, .86, .52), 1.2, (0, .6, .6))
    A.key(1.0, (0, .4, 1.), warm=(1, .82, .5))

    def anim(t, lt, u):
        for o, x, y, l in WD:
            A.pts(o, [(x + .12 * f ** 1.5 * math.sin(lt * 1.3 + x + 3 * f), y, -.05 + l * f) for f in np.linspace(0, 1, 4)])
        k = ease(seg(u, .10, .95))
        for i, (E, TL, LG, r, a0, dz, v) in enumerate(G):
            a = a0 + lt * v * 1.5
            E.location = (r * 1.15 * math.cos(a), .45 + .8 * r * math.sin(a), .98 + dz + .06 * math.sin(3 * a))
            E.rotation_euler = (0, 0, a + PI / 2)
            s = (.55 + .75 * k) * (.8 + .3 * (i % 3) / 2)
            E.scale = (s, s, s)
            L_ = lerp(1., .42, k)
            A.pts(TL, [(-.08 - .07 * j * L_, .030 * j * .5 * math.sin(lt * 17 - j * .9 + i), 0) for j in range(6)])
            for e in LG:
                e.scale = (max(.01, seg(k, .35, .8) * 1.2),) * 3
        bu(T, t, lt, b, .0, .45, .4 * math.sin(lt * 1.8), z=.02, look=(.7 * math.sin(lt * 2.6), .3 * math.sin(lt * 1.7)), wide=.9, brow=.9, tilt=.08 * math.sin(lt * 2), arms=(1.8 + .2 * math.sin(lt * 3), 1.6), blink=lt - 1.4)
        BB.set(np.column_stack([4 * (r_[:, 0] - .5), 3 * r_[:, 1], 2.3 * ((r_[:, 2] + .2 * lt) % 1)]), .005 + .010 * r_[:, 3])
        cam((lerp(.85, -.65, ease(u)), lerp(-1.95, -1.75, u), lerp(.75, 1.15, u)), (0, .4, lerp(.95, 1.0, u)), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_leave(S, T):
    """They have one summer only. Gold evening: from the shrinking pond a parade of froglets no longer than a thumb nail climbs over the lens-high bank, each with a tiny leaf as umbrella; over them the first copper leaf falls."""
    h = X.wood("green", "gold", 1., 88, trees=12, clear=4.0, near=5.2)
    X.pond((0, 2.7), 2.4, 1.3, z=ZW, reeds=70)
    q = random.Random(8)
    G = []
    for i in range(24):
        f = X.Frog((0, 0, 0), 0, q.uniform(.34, .46), bow=False, simple=True, dark=i)
        um = K.empty("um", (.02, 0, .26), f.E)
        X.leaf(um, (0, 0, .10), .16, (2, 4, 2, 0)[i % 4], rot=(0, .1, q.uniform(0, 6)), seed=i, curl=-.15)
        K.tube("um", [(0, 0, -.06), (0, 0, .10)], .007, mat("stk", (.12, .25, .05), .7), um)
        G.append((f, q.uniform(-1.7, 1.7), q.random(), q.uniform(.8, 1.2)))
    FL = [(X.leaf(None, (0, 0, 0), .13, (1, 0, 1)[i % 3], seed=i), q.uniform(-2, 2), q.uniform(-.3, 2.4), q.random()) for i in range(9)]
    A.key(1.0, (0, .5, .3))

    def anim(t, lt, u):
        for f, x0, p, v in G:
            g = (p + lt * .20 * v) % 1
            n = 9
            i, r = int(g * n), (g * n) % 1
            j = seg(r, .3, .9)
            k = (i + ease(j)) / n
            x, y = x0 * (1 + .5 * k), lerp(2.0, -1.2, k)
            f.E.location = (x, y, max(h(x, y), ZW - .02 if y > 1.5 else -1) + .5 * j * (1 - j))
            f.E.rotation_euler.z = .25 * x0
            f.set(ice=0, leap=math.sin(PI * j) ** .7, breathe=t * 8)
        for o, x, y, p in FL:
            f = (p + lt * .22) % 1
            o.location = (x + .3 * math.sin(6 * f + 9 * p), y, 2.6 * (1 - f) + .05)
            o.rotation_euler = (3 * f + p, 2 * math.sin(5 * f), 9 * p + 2 * f)
        cam((lerp(-.7, .5, ease(u)), lerp(-1.65, -1.45, u), lerp(.32, .55, u)), (0, .6, lerp(.26, .24, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_list(S, T):
    """Congratulations! I have crossed off the last line in my list. Burghi with the long list in the light of the lanterns; the last box gets its tick with a flourish; he kisses the pencil, the frogs cheer."""
    h, fe = feast(13, 1.1, c=(0, 3.4))
    b = X.burghi()
    SC, TK = X.scroll(None, 1.15, done=8)
    TK[-1].data.bevel_factor_end = 0
    PN = K.empty("pn", (0, 0, 0))
    K.prim("cylinder", "pn", X.AMB(), PN, loc=(0, 0, .11), radius=.014, depth=.20, vertices=16)
    K.prim("cone", "pn", X.CREAM(), PN, loc=(0, 0, -.005), rot=(PI, 0, 0), radius1=.014, radius2=.002, depth=.035, vertices=16)
    G = [Singer((x, y, h(x, y) + .02), a, .8, i, bow=i % 2 == 0) for i, (x, y, a) in enumerate(((-1.05, .35, .7), (-.80, 1.1, .3), (1.0, .50, -.6), (.75, 1.25, -.2), (-.95, -.20, 1.0)))]
    A.key(1.15, (0, .3, 1.), warm=(1, .76, .42))

    def anim(t, lt, u):
        fe(t)
        for g in G:
            g.set(t)
            g.F.E.location.z += .10 * abs(math.sin(lt * 6 + g.p)) * seg(u, .55, .65)
        k = seg(u, .28, .48)
        TK[-1].data.bevel_factor_end = max(.001, ease(k))
        SC.location = (-.40, .02, h(-.3, 0) + 1.32)
        SC.rotation_euler = (.02, .04 * math.sin(lt * 1.6), .22)
        bpy.context.view_layer.update()
        P = SC.matrix_world @ Vector((lerp(.118, .088, k), -.03, -.62 * .90 + lerp(.0, .02, k)))
        up = ease(seg(u, .52, .66))
        PN.location = P.lerp(Vector((.42, .05, h(.4, 0) + 1.55)), up)
        PN.rotation_euler = (lerp(.5, .1, up), lerp(.5, .3, up), 0)
        g = math.sin(lt * 7)
        bu(T, t, lt, b, .06, .45, .05, z=h(0, .4) + .04 * abs(g) * up, look=(lerp(-.5, .1, up), lerp(-.3, .2, up)), wide=.9, brow=1, tilt=.06 * g * up, arms=(2.0, lerp(1.35, 2.5, up)), blink=lt - 1.3)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.55, -1.85, u), lerp(1.05, 1.15, u)), (lerp(-.16, .0, ease(u)), .25, lerp(.98, 1.02, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_under(S, T):
    """Not the last line. Read what is under it. Ziad's finger touches the lower roll of the list: it turns, a last piece of paper unrolls, still rolled in all the time; amber light through the paper."""
    h, fe = feast(14, 1.0, c=(0, 3.4))
    z = X.ziad((0, 0, 0), 0, cap=False)
    SC, TK = X.scroll(None, 1.15, done=9)
    b = X.burghi()
    pp = K.pbr("x_pap", (.76, .66, .42), .85, bump=.2, bscale=20, sss=.15)
    LW = K.empty("lw", (0, 0, 0))
    m = 24
    PP = K.mesh("pp", [(0, 0, 0)] * (2 * m), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(m - 1)], pp, None)
    RL = K.prim("cylinder", "rl", X.WALN(), None, radius=.022, depth=.42, vertices=30)
    A.key(1.15, (0, .2, 1.1), warm=(1, .76, .42))
    LP = K.light("AREA", (.25, .7, .7), 0, (1, .62, .24), .3, (.25, 0, .7))
    LP.visible_glossy = False

    def anim(t, lt, u):
        fe(t)
        SC.location, SC.rotation_euler = (.26, -.02, h(.2, 0) + 1.52), (0, 0, -.05)
        k = ease(seg(u, .35, .75))
        z0 = SC.location.z - .62 * 1.15 - .01
        L_ = .42 * k
        v = []
        for i in range(m):
            f = i / (m - 1)
            y = -.02 - .05 * f * math.sin(PI * f) + .012 * math.sin(9 * f + lt * 2)
            v += [(.26 - .172, y, z0 - L_ * f), (.26 + .172, y, z0 - L_ * f)]
        PP.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        PP.data.update()
        RL.location, RL.rotation_euler = (.26, -.02, z0 - L_ - .01), (0, PI / 2, 0)
        LP.data.energy = 10 * k
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-.38, .42, h(-.3, .4)), (0, 0, .30)
        zi(T, t, z, (.42, lerp(-.34, -.42, k), lerp(1.12, .92, ease(seg(u, .1, .35))) - .10 * k, .05, .05), (-.24, -.26, 1.02, .2, .4), 1, yaw=.35 - .2 * seg(u, .75, .9), pitch=.15, brows=.7, blink=lt - 1.2)
        bu(T, t, lt, b, .86, .62, -.45, z=h(.8, .6), look=(-.5, lerp(-.1, -.5, k)), wide=lerp(.7, 1.1, k), brow=.9, tilt=.04 * g, arms=(1.6, 1.0), blink=lt - .8)
        cam((lerp(.75, -.35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.30, 1.05, u)), (lerp(.08, .18, u), .2, lerp(1.12, .88, ease(u))), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_read(S, T):
    """Who... woke... his heart? The paper fills half the picture, the words on it in walnut ink, the light of the lantern beats behind it, once, like a heart; over its edge Burghi's two eyes, going from word to word."""
    h, fe = feast(15, .85, c=(0, 3.4))
    b = X.burghi()
    PL = K.empty("pl", (0, -.42, h(0, 0) + .90))
    n = 30
    pp = K.pbr("x_pap", (.76, .66, .42), .85, bump=.2, bscale=20, sss=.15)
    K.prim("cube", "pl", pp, PL, loc=(0, .008, -.02), scale=(.50, .005, .235), size=2)
    P, _ = D.picture("who", "s23_who.png", .94, .304, PL, .10, (0, -.004, .0))
    for z_ in (.225, -.265):
        K.prim("cylinder", "pl", X.WALN(), PL, loc=(0, 0, z_), rot=(0, PI / 2, 0), radius=.026, depth=1.10, vertices=30)
        for s in (-1, 1):
            K.prim("uv_sphere", "pl", X.BRASS(), PL, loc=(s * .57, 0, z_), radius=.036, segments=22, ring_count=14)
    LP = K.light("AREA", (0, -1.4, 1.5), 0, (1, .70, .34), .5, (0, -.4, .95))
    LP.visible_glossy = False
    A.key(.95, (0, 0, 1.1), warm=(1, .76, .42))
    w_, e_ = T.w(13), T.we(13)

    def anim(t, lt, u):
        fe(t, .8)
        k = seg(t, w_, e_)
        PL.rotation_euler = (.04 * math.sin(lt * 1.4), .015 * math.sin(lt * 1.1), .02 * math.sin(lt * .9))
        bu(T, t, lt, b, .0, .10, .0, z=h(0, .1) + .04, look=(lerp(.55, -.55, k), -.35), wide=lerp(.6, 1.05, k), brow=lerp(.2, 1, k), tilt=.03 * math.sin(lt * 1.6), arms=(1.5, 1.5), blink=9)
        d = max(0, t - e_ - .10)
        LP.data.energy = 14 + 40 * math.exp(-5 * d) * min(1, d * 14) + 30 * math.exp(-5 * max(0, d - .35)) * min(1, max(0, d - .35) * 14)
        cam((lerp(-.35, .15, ease(u)), lerp(-1.95, -1.70, u), lerp(1.30, 1.16, u)), (0, -.2, lerp(1.10, 1.12, u)), 27, roll=lerp(-.04, .03, u))
        return {}
    return anim
