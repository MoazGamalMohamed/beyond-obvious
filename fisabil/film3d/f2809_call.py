"""FILM 28, scene 9: midnight call: a telegram from a captain, no plane, one very cheeky telephone call.

Lines: 0 Z a telegram from a captain: we found a fish! in the Comoros islands! | 1 B come on! we take the first plane! | 2 Z no plane goes there. And the fish has been dead for days | 3 B and the heat does not wait! whom do we call? | 4 Z the prime minister | 5 B for a... fish?! | 6 Z and at eleven at night came the answer | 7 B he said: what is the doctor's number? | 8 Z no, he said: take a military plane!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
    import f2802_fin as E2
    import f2805_mummy as E5
    import f2806_telegram as E6
except ImportError:
    pass
SOURCES = [(0, 0, "SA Military History"), (4, 4, "Knysna Museums"), (6, 6, "SA Military History"), (8, 8, "SA Military History")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_dial)), dict(t0=w(0) - .3, f=live(s_captain)), dict(t0=g(0, .55), f=live(s_isles)), dict(t0=w(1) - .3, f=live(s_airport)), dict(t0=w(2) - .3, f=live(s_melted)), dict(t0=w(3) - .3, f=live(s_heat)),
            dict(t0=w(4) - .3, f=live(s_house)), dict(t0=w(5) - .3, f=live(s_fish)), dict(t0=e(5) + .1, f=live(s_rings)), dict(t0=w(6) - .3, f=live(s_eleven)), dict(t0=w(7) - .3, f=live(s_doctor)), dict(t0=w(8) - .3, f=live(s_plane))]


def tel(loc, s=1., rot=0.):
    return D.Phone(loc, s, rot, m=mat("c_tel", (.04, .22, .15), .2, coat=1.))


def den(k=1., look="nite27", tgt=(0, 1.8, 1.1)):
    """The professor's study at night: books up to the ceiling, a green lamp, a desk."""
    P.air(look, .6 * k, tgt)
    O.parquet(-4, 3, 7)
    K.prim("cube", "wal", mat("c_wlg", (.030, .17, .115), .8, bump=.3, bscale=12), None, loc=(0, 2.95, 2.), scale=(7, .05, 2.), size=2)
    q = random.Random(5)
    ms = [mat("c_bb%d" % i, c, .6) for i, c in enumerate(((.42, .09, .03), (.03, .20, .13), (.62, .42, .10), (.30, .17, .06), (.05, .12, .09)))]
    for j in range(6):
        K.prim("cube", "shf", O.WOOD(1), None, loc=(0, 2.76, .35 + .52 * j), scale=(3.6, .16, .022), size=2, bevel=.006)
        x = -3.5
        while x < 3.5:
            w, h = q.uniform(.025, .055), q.uniform(.13, .20)
            if q.random() < .93:
                K.prim("cube", "bk", ms[q.randrange(5)], None, loc=(x + w, 2.74, .372 + .52 * j + h), rot=(0, .12 * (q.random() < .1), 0), scale=(w * .94, .12, h), size=2, bevel=.005)
            x += 2 * w
    for i in range(5):
        K.prim("cube", "shf", O.WOOD(1), None, loc=(-3.6 + 1.8 * i, 2.75, 1.75), scale=(.03, .17, 1.75), size=2, bevel=.006)
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(0, 1.45, .70), scale=(1.15, .42, .035), size=2, bevel=.012)
    for x in (-.9, .9):
        K.prim("cube", "dsk", O.WOOD(1), None, loc=(x, 1.45, .33), scale=(.18, .36, .33), size=2, bevel=.012)
    V.lathe("glm", [(0, 0), (.09, 0), (.09, .02), (.015, .04), (.015, .34), (0, .34)], O.BRASS(), None, n=40).location = (.80, 1.60, .735)
    K.prim("cylinder", "glm", K.pbr("c_gls", (.03, .34, .16), .15, coat=1., emit=(.04, .50, .20), es=.5), None, loc=(.80, 1.52, 1.10), rot=(0, PI / 2, 0), radius=.075, depth=.34, vertices=50, bevel=.012)
    K.light("AREA", (.80, 1.50, 1.03), 20 * k, (1, .76, .38), .22, (.4, 1.4, 0)).visible_camera = False
    K.light("AREA", (-1.8, -1.2, 2.9), 90 * k, (1, .72, .36), .8, tgt).visible_glossy = False
    K.light("AREA", (2.0, -.8, 1.9), 26 * k, (.45, 1, .74), 1., tgt).visible_glossy = False


def s_dial(S, T):
    """A doorbell still hums; a telegram slides under the door; then a dial goes round: rrrt, click click click; the numbers light up as the finger of brass passes."""
    P.air("nite27", .7, (0, 2, 1))
    K.prim("cube", "dsk", O.WOOD(1), None, loc=(0, 1.6, .62), scale=(2., .8, .05), size=2, bevel=.02)
    p = tel((0, 1.45, .67), 2.6)
    b = CO.burghi()
    K.light("AREA", (-1.5, -.6, 2.6), 60, (1, .76, .40), .6, (0, 1.5, .9))
    K.light("AREA", (1.7, -.2, 1.5), 22, (.5, 1, .74), .8, (0, 1.5, .9))

    def anim(t, lt, u):
        c = (lt * 1.15) % 1
        a = 3.6 * (ease(seg(c, 0, .42)) - ease(seg(c, .48, .95)))
        p.R.rotation_euler.z = -a
        p.lift((-.30, .20, .40 + .01 * math.sin(4 * t)), (0, .9, .2))
        bu(T, t, lt, b, .62, 2.55, -.2, z=.35, look=(-.5, -.5), wide=.3, brow=.4, arms=(1.2, 1.0), blink=lt - .9)
        cam((lerp(-.75, .20, ease(u)), lerp(.0, .10, u), lerp(1.55, 1.25, u)), (lerp(.0, .08, u), 1.6, lerp(1.0, 1.05, u)), 24, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_captain(S, T):
    """A telegram from a captain: we found a fish! On the deck of a schooner in warm wind a sailor in shorts waves the paper; behind him a box of tin, tied with rope; it drips."""
    P.air("dusk27", 1., (0, 4, 1))
    sea = P.Sea(-1.2, y=(4, 170))
    B = K.empty("dck", (0, 0, 0))
    for i in range(20):
        K.prim("cube", "dk", O.WOOD(i % 2), B, loc=(-2.85 + .30 * i, 1.6, -.04), scale=(.145, 3.4, .04), size=2, bevel=.008)
    for x in (-3., 3.):
        K.prim("cube", "dk", O.IVOR(), B, loc=(x, 1.6, .28), scale=(.06, 3.4, .32), size=2, bevel=.02)
    K.prim("cube", "dk", O.IVOR(), B, loc=(0, 5.0, .28), scale=(3., .06, .32), size=2, bevel=.02)
    K.tube("dk", [(-1.4, 3.4, 0), (-1.4, 3.4, 6)], .085, O.WOOD(1), B)
    n = 40
    X_, Z_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n))
    SL = K.mesh("sal", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("c_sal", (.70, .30, .07), .9, bump=.4, bscale=40, sss=.15), B)
    F = CO.folk("clerk1", (.10, 2.2, 0), 0)
    F.R.parent = B
    e = K.empty("ltr", (0, 0, 0), B)
    E5.paper(e, .34, .24)
    for i in range(3):
        K.prim("cube", "ln", G.INK(), e, loc=(-.02 * (i % 2), -.012, .05 - .05 * i), scale=(.12 - .02 * i, .001, .006), size=2)
    K.prim("cube", "box", K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8), B, loc=(1.25, 2.6, .28), rot=(0, 0, -.15), scale=(.85, .28, .26), size=2, bevel=.03)
    for x in (.85, 1.65):
        K.prim("cube", "box", K.pbr("c_rop", (.50, .34, .14), .9), B, loc=(x, 2.6 - .15 * (x - 1.25), .28), rot=(0, 0, -.15), scale=(.030, .300, .280), size=2, bevel=.01)
    K.light("AREA", (-2.2, -1.4, 3.2), 120, (1, .78, .42), 1.2, (0, 2, 1))
    K.light("AREA", (2.4, -.8, 2.), 40, (.6, 1, .78), 1.2, (0, 2, 1))

    def anim(t, lt, u):
        sea.set(t, 1.)
        B.rotation_euler = (.02 * math.sin(1.2 * t), .055 * math.sin(.9 * t), 0)
        A.put(SL, np.stack([-1.4 + 3.6 * X_ * (1 - .25 * Z_), 3.4 + .75 * np.sin(PI * X_) * np.sin(PI * (.15 + .8 * Z_)) + .05 * np.sin(9 * X_ + 6 * t), 1.55 + 3.6 * Z_], -1).reshape(-1, 3))
        h = 1.55 + .10 * math.sin(9 * lt)
        F.pose(t, look=(0, .1), wide=.3, brow=.9, tilt=.06 * math.sin(4.5 * lt), a=(.42, -.10, h), b=(-.26, -.34, .90), blink=lt - 1.1, talk=.4 * abs(math.sin(9 * lt)))
        e.location, e.rotation_euler = (.55, 2.05, h + .12), (0, .3 * math.sin(9 * lt), 0)
        cam((lerp(-1.0, .40, ease(u)), lerp(-1.1, -.75, u), lerp(.95, 1.30, u)), (lerp(.10, .35, u), 2.3, 1.05), 20, roll=lerp(-.05, .07, u))
        return {}
    return anim


def island_(x, y, s, seed):
    """A volcano island with palms seen from the air."""
    n = 110
    X_, Y_ = np.meshgrid(np.linspace(-1.6, 1.6, n), np.linspace(-1.3, 1.3, n))
    r = np.hypot(X_ / 1.35, Y_) * (1 + .12 * np.sin(3 * np.arctan2(Y_, X_) + seed) + .07 * np.sin(7 * np.arctan2(Y_, X_) + 2 * seed))
    Z_ = 1.05 * np.exp(-(r / .42) ** 1.4) + .16 * np.clip(1 - r, -1, 1) + .035 * np.sin(9 * X_ + seed) * np.cos(8 * Y_) * (r < 1) - .20 * np.exp(-(r / .10) ** 2) - .06
    o = K.mesh("isl", np.stack([X_, Y_, Z_], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], U.vcol("c_isl", .8, .8, 9., .05), None)
    c = np.zeros((n * n, 3))
    z, rr = Z_.ravel(), r.ravel()
    for a, b, col in ((-9, .035, (.72, .56, .28)), (.035, .55, (.045, .17, .035)), (.55, .8, (.12, .13, .05)), (.8, 9, (.16, .09, .05))):
        c[(z >= a) & (z < b)] = col
    c[rr > 1.02] = (.10, .42, .30)
    U.paint(o, c)
    o.location, o.scale = (x, y, 0), (s,) * 3
    return o


def s_isles(S, T):
    """In the Comoros islands! We fly low over a turquoise sea towards four green volcanoes; a white lagoon ring; the telegram flies ahead of us like a paper bird."""
    P.air("sout27", 1., (0, 14, 0))
    sea = P.Sea(0., y=(-6, 170), col=K.pbr("c_trq", (.010, .17, .125), .07, coat=1., sss=.1))
    for i, (x, y, s) in enumerate(((-3.6, 15, 2.6), (2.6, 13, 1.7), (.4, 22, 2.2), (7.6, 21, 2.4))):
        island_(x, y, s, i + 1)
    e = K.empty("brd", (0, 0, 0))
    m = K.pbr("c_ppr2", (.86, .74, .50), .85)
    WG = []
    K.mesh("pb", [(0, -.42, .02), (.05, .30, 0), (0, .30, -.10), (-.05, .30, 0)], [(0, 1, 2), (0, 2, 3), (0, 3, 1)], m, e, smooth=False)
    for s in (-1, 1):
        w = K.empty("pw", (0, 0, 0), e)
        o = K.mesh("pb", [(0, -.40, .02), (s * .42, .30, .04), (s * .05, .30, 0)], [(0, 1, 2)], m, w, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .005
        for i in range(3):
            K.prim("cube", "pb", G.INK(), w, loc=(s * .17, .12 + .055 * i, .036), scale=(.085 - .012 * i, .006, .002), size=2)
        WG.append((w, s))

    def anim(t, lt, u):
        sea.set(t, .5)
        y = lerp(-2.5, 3.0, u)
        x = .5 * math.sin(1.6 * lt)
        e.location, e.rotation_euler = (x, y + 3.4, 1.9 + .15 * math.sin(2.3 * lt)), (.05, .35 * math.cos(1.6 * lt), PI)
        for w, s in WG:
            w.rotation_euler.y = -s * (.30 + .35 * math.sin(9 * t))
        cam((x * .5 - .6 * (1 - u), y, 2.55), (x * .6, y + 7, .95), 20, roll=.10 * math.cos(1.6 * lt))
        return {}
    return anim


def s_airport(S, T):
    """Come on! We take the first plane! Burghi, with goggles and three suitcases, sits already in a wheelbarrow with a propeller; he winds it up; it goes round once and falls off."""
    f = E2.port(1., (-4.5, 13))
    b = CO.burghi(snorkel=False)
    H = bpy.data.objects["b_head"]
    for s in (-1, 1):
        K.prim("torus", "gog", O.BRASS(), H, loc=(s * .155, -.27, .27), rot=(PI / 2 - .5, 0, 0), major_radius=.105, minor_radius=.024, major_segments=50)
        K.prim("cylinder", "gog", K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1., alpha=.35), H, loc=(s * .155, -.27, .27), rot=(PI / 2 - .5, 0, 0), radius=.10, depth=.012, vertices=40)
    C_ = K.empty("wbr", (0, 0, 0))
    m = mat("c_pbx", (.52, .10, .025), .3, coat=.9)
    K.mesh("wb", [(-.70, -.32, .34), (.52, -.24, .30), (.52, .24, .30), (-.70, .32, .34), (-.85, -.42, .70), (.75, -.34, .70), (.75, .34, .70), (-.85, .42, .70)], [(0, 3, 2, 1), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, C_, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    K.prim("torus", "wb", G.INK(), C_, loc=(.82, 0, .20), rot=(PI / 2, 0, 0), major_radius=.16, minor_radius=.05, major_segments=40)
    for s in (-1, 1):
        K.tube("wb", [(.82, s * .08, .20), (.4, s * .24, .30), (-.9, s * .30, .42), (-1.35, s * .30, .50)], .028, O.WOOD(1), C_)
        K.tube("wb", [(-.5, s * .26, .32), (-.62, s * .28, 0)], .028, O.WOOD(1), C_)
        K.prim("cube", "wb", O.WOOD(1), C_, loc=(.0, s * .95, .74), scale=(.18, .62, .015), size=2, bevel=.006)
    p = K.empty("prp", (0, 0, 0))
    for a in range(2):
        K.prim("cube", "pr", O.WOOD(1), p, loc=(0, 0, .19 * (-1) ** a), rot=(0, 0, .5 * (-1) ** a), scale=(.012, .045, .19), size=2, bevel=.01)
    K.prim("uv_sphere", "pr", O.BRASS(), p, radius=.045, segments=24, ring_count=16)
    for i in range(3):
        c = O.case(.55 - .08 * i, ((.42, .22, .05), (.05, .20, .13), (.50, .14, .03))[i])
        (c[0] if isinstance(c, tuple) else c).location = (-1.55 - .02 * i, 2.75, .30 * i)
    P.key(.6, (0, 2.2, 1.))

    def anim(t, lt, u):
        f(t)
        k = seg(u, .30, .62)
        fl = seg(u, .66, .84)
        j = .03 * math.sin(38 * lt) * (0 < k < 1)
        C_.location, C_.rotation_euler = (-.10, 2.2, j * .4), (0, j, .18)
        p.location = (.92 + .25 * fl, 2.32, .95 - .82 * fl * fl)
        p.rotation_euler = (28 * lt * (0 < k < 1) + .9, 1.45 * fl, .18)
        bu(T, t, lt, b, -.20, 2.05, .6, z=.36 + j, look=(.5, lerp(.2, -.5, fl)), wide=.2 + .5 * fl, brow=lerp(.9, -.8, fl), arms=(2.3 if u < .3 else 1.3, 1.3), blink=lt - 1.6)
        cam((lerp(.95, -.30, ease(u)), lerp(-1.1, -.85, u), lerp(1.05, 1.25, u)), (lerp(.0, .1, u), 2.2, .92), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_melted(S, T):
    """No plane goes there. And the fish has been dead for days. The tin box on a white beach under a boiling sun; salt runs out; the lid lifts; a cloud of flies comes out, takes off its hats and leaves again: too much even for them."""
    P.air("sout27", 1.1, (0, 3, .8))
    sea = P.Sea(-.12, y=(5.5, 170), col=K.pbr("c_trq", (.010, .17, .125), .07, coat=1., sss=.1))
    n = 90
    X_, Y_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 6.6, n))
    K.mesh("bch", np.stack([X_, Y_, .06 * np.sin(1.3 * X_) * np.cos(1.1 * Y_) - .10 * np.clip(Y_ - 4, 0, 9)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None)
    from f611_curtains import palm
    palm((-2.6, 4.2, 0), 1.5, 3)
    palm((2.9, 4.6, 0), 1.7, 5)
    tn = K.pbr("c_tin", (.42, .43, .34), .35, .8, bump=.2, bscale=8)
    B = K.empty("box", (0, 2.0, .0))
    for a, b_, c in (((0, -.36, .27), (.95, .015, .27), 0), ((0, .36, .27), (.95, .015, .27), 0), ((-.95, 0, .27), (.015, .36, .27), 0), ((.95, 0, .27), (.015, .36, .27), 0), ((0, 0, .02), (.95, .36, .02), 0)):
        K.prim("cube", "bx", tn, B, loc=a, scale=b_, size=2, bevel=.006)
    L_ = K.empty("lid", (0, .36, .55), B)
    K.prim("cube", "bx", tn, L_, loc=(0, -.36, .01), scale=(.98, .39, .015), size=2, bevel=.006)
    q = random.Random(4)
    for i in range(170):
        a = q.uniform(0, 6.3)
        K.prim("cube", "slt", K.pbr("c_slt", (.86, .82, .66), .4, sss=.3), None, loc=(1.02 * math.cos(a) * q.uniform(.95, 1.25), 2 + .45 * math.sin(a) * q.uniform(.9, 1.5), q.uniform(.02, .10)), rot=(q.uniform(0, 3), q.uniform(0, 3), 0), scale=(q.uniform(.015, .035),) * 3, size=2)
    F, act = CO.cola(None, 1.75)
    f1 = E5.flies(120, 5)
    z = P.ziad((1.45, 2.6, 0), -.5)
    P.key(.7, (0, 2.2, .8), warm=(1, .84, .50))

    def anim(t, lt, u):
        sea.set(t, .2)
        k = ease(seg(u, .15, .40))
        L_.rotation_euler.x = 1.25 * k * -1 if False else -1.25 * k
        F.location, F.rotation_euler = (0, 2.0, .34 + .05 * k), (-.5, 0, 0)
        act(.4, .05, .1, .1, (.2, -.8), -1, brow=1)
        g_ = ease(seg(u, .62, .9))
        f1(t, (.0 - 3.5 * g_, 2., 1.0 + .7 * g_), (1.0, .5, .35), k=k)
        zi(T, t, z, (.05, -.30, 1.52, .4, .2), (-.02, -.30, 1.50, -.4, .2), 1, yaw=-.35, pitch=.12, brows=-.7, blink=lt - .9)
        cam((lerp(-1.1, .30, ease(u)), lerp(-1.1, -.80, u), lerp(1.15, 1.55, u)), (lerp(.05, .35, u), 2.2, lerp(.72, .82, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_heat(S, T):
    """And the heat does not wait! Whom do we call? In the study: Burghi has the receiver at his ear hole upside down; the cord is wound three times round him."""
    den()
    p = tel((-.35, 1.40, .735), 1.25, .2)
    b = CO.burghi()
    pr = E6.prof((-.95, 2.05, 0), .25)
    CD = K.tube("crd", [(0, 0, 0)] * 40, .010, G.INK(), None)

    def anim(t, lt, u):
        w = lerp(1.2, 3.2, u)
        bu(T, t, lt, b, .42, 1.95, .35 * math.sin(1.3 * lt), look=(-.4 + .8 * math.sin(1.4 * lt), .2), wide=.3, brow=.3, tilt=.08, arms=(1.1, 2.0), blink=lt - 1.0)
        p.lift((-.35, .45, .40), (0, .8, 0))
        p.cu.hide_render = p.H.hide_render = True
        for o in p.H.children:
            o.hide_render = False
        p.lift(tuple((Vector((.78, 1.62, 1.38)) - Vector((-.35, 1.40, .735))) / 1.25), (0, 1.3, 0))
        for i, q in enumerate(CD.data.splines[0].bezier_points):
            f = i / 39
            a = 2 * PI * w * f + .6
            r = .33
            if f < .14:
                v = Vector((-.40, 1.42, .78)).lerp(Vector((.42 + r * math.cos(2 * PI * w * .14 + .6), 1.95 + r * math.sin(2 * PI * w * .14 + .6), .62)), f / .14)
            else:
                v = Vector((.42 + r * math.cos(a), 1.95 + r * math.sin(a), .62 + .55 * f))
            q.co = v
        pr.pose(t, look=(.7, .0), wide=.4, brow=-.6, yaw=.2, a=(.22, -.40, .92), b=(-.24, -.40, .92 + .05 * math.sin(7 * lt)), blink=lt - .8)
        cam((lerp(.85, -.25, ease(u)), lerp(-1.1, -.80, u), lerp(1.55, 1.35, u)), (lerp(.05, -.08, u), 1.8, 1.18), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_house(S, T):
    """The prime minister. A white house with columns on a hill at night, one window lit; the telephone wire runs to it; the camera flies along the wire, up the steps."""
    P.air("nite27", 1., (0, 12, 2))
    D.nightsky if False else None
    n = 110
    X_, Y_ = np.meshgrid(np.linspace(-16, 16, n), np.linspace(-5, 26, n))
    h = lambda x, y: 1.5 * np.exp(-((x) / 5.5) ** 2 - ((y - 13) / 6.) ** 2) + .10 * np.sin(1.1 * x) * np.cos(.8 * y)
    K.mesh("hil", np.stack([X_, Y_, h(X_, Y_)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], mat("c_hil2", (.085, .11, .035), .9, bump=.7, bscale=7, col2=(.17, .13, .045), cscale=.6), None)
    H = K.empty("hos", (0, 12.5, 1.35))
    iv = mat("c_hsw", (.70, .60, .40), .6, bump=.15, bscale=12)
    K.prim("cube", "ho", iv, H, loc=(0, 1.2, 1.3), scale=(3., 1.2, 1.3), size=2, bevel=.03)
    for i in range(6):
        V.lathe("ho", [(.20, 0), (.20, .08), (.15, .12), (.13, 2.15), (.19, 2.22), (.19, 2.30), (0, 2.30)], iv, H, n=40).location = (-1.9 + .76 * i, -.75, .15)
    K.prim("cube", "ho", iv, H, loc=(0, -.45, 2.50), scale=(2.25, .60, .09), size=2, bevel=.02)
    K.mesh("ho", [(-2.3, -1.05, 2.58), (2.3, -1.05, 2.58), (0, -1.05, 3.40), (-2.3, .3, 2.58), (2.3, .3, 2.58), (0, .3, 3.40)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], iv, H, smooth=False)
    for i in range(4):
        K.prim("cube", "ho", iv, H, loc=(0, -1.15 - .22 * i, .12 - .07 * i), scale=(2.1 + .10 * i, .12, .05), size=2, bevel=.01)
    lit = K.pbr("c_win", (1, .66, .24), .3, emit=(1, .58, .16), es=2.2)
    for x in (-2.55, -1.5, -.5, .5, 1.5, 2.55):
        for z in (.75, 1.85):
            K.prim("cube", "ho", lit if (x, z) == (.5, 1.85) else mat("c_wg", (.05, .12, .085), .08, coat=1.), H, loc=(x, -.01, z), scale=(.22, .02, .36), size=2, bevel=.01)
    from f611_curtains import palm
    for x, y in ((-4.4, 11), (4.6, 10.6), (-6.2, 14), (6.5, 14)):
        palm((x, y, float(h(np.array(x), np.array(y)))), 1.9, int(y * 3 + x))
    w_ = [(-1.2 + 1.7 * f, 3.5 + 8.8 * f, 2.6 + .7 * f - .5 * abs(math.sin(3 * PI * f))) for f in np.linspace(0, 1, 60)]
    K.tube("wir", w_, .014, G.INK(), None)
    BD = W.Dots(16, (1, .74, .24), 6., "bed")
    O.stars(500, up=True)
    mo = K.prim("uv_sphere", "moo", K.pbr("c_moo", (.80, .84, .62), .6, emit=(.70, .84, .56), es=.9, bump=.6, bscale=5), None, loc=(-15, 60, 21), radius=2.2, segments=50, ring_count=30)
    K.light("AREA", (-5, 3, 9), 700, (.70, 1, .74), 2.5, (0, 12, 2)).visible_camera = False

    def anim(t, lt, u):
        f = np.clip(seg(u, 0, .75) - .012 * np.arange(16), 0, 1) * 59
        i = np.minimum(58, f.astype(int))
        P_ = np.array(w_)
        BD.set(P_[i] + (P_[i + 1] - P_[i]) * (f - i)[:, None], .07 * (1 - .05 * np.arange(16)) * (u < .78))
        lit.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .02 if u < .78 else 2.4
        cam((lerp(-2.4, .3, ease(u)), lerp(-3.5, 3.6, ease(u)), lerp(1.3, 2.7, u)), (lerp(.0, .3, u), 12, lerp(2.9, 3.0, u)), 20, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_fish(S, T):
    """For a... fish?! Burghi's face very near; the receiver drops from his claw and swings on its cord."""
    den()
    p = tel((-.55, 1.35, .735), 1.25, .2)
    b = CO.burghi()

    def anim(t, lt, u):
        k = seg(u, .45, .58)
        bu(T, t, lt, b, .10, 1.75, 0, look=(0, .05), wide=ease(seg(u, .15, .4)), brow=lerp(.2, -1, ease(seg(u, .15, .4))), tilt=.10 * ease(u), arms=(1.0, lerp(1.9, 1.3, k)), blink=lt - .4)
        p.H.location = (.86, .0 + .08 * math.sin(5 * lt) * k, lerp(.42, -.10, k * k) + .05)
        p.lift((.86 + .06 * math.sin(6 * lt) * k, .0, lerp(.42, .02, k * k)), (0, 1.2 + .3 * math.sin(6 * lt) * k, 0))
        cam((lerp(-.35, .15, u), lerp(-.85, -.05, ease(u)), 1.26), (.09, 1.7, lerp(1.18, 1.27, ease(u))), 23, roll=lerp(-.03, .07, u))
        return {}
    return anim


def s_rings(S, T):
    """A telephone rings in a dark house, far away. On a night table: the phone jumps; a glass with teeth in it dances; a hand of sleep gropes and takes the glass first."""
    P.air("nite27", .55, (0, 1.6, .9))
    K.prim("cylinder", "ntb", O.WOOD(1), None, loc=(.25, 1.5, .62), radius=.55, depth=.05, vertices=70, bevel=.015)
    K.tube("ntb", [(.25, 1.5, 0), (.25, 1.5, .6)], .05, O.WOOD(1), None)
    p = tel((.05, 1.45, .645), 1.35, .15)
    e = K.empty("gls", (0, 0, 0))
    V.lathe("gl", [(0, 0), (.075, 0), (.085, .20), (.080, .20), (.070, .012), (0, .012)], K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1., alpha=.35), e, n=50)
    K.prim("cylinder", "gl", K.pbr("c_wtr", (.35, .72, .52), .03, coat=1., alpha=.35), e, loc=(0, 0, .075), radius=.072, depth=.125, vertices=40)
    for z_, r in ((.055, .3), (.095, -.2)):
        for i in range(9):
            a = PI + PI * i / 8
            K.prim("cube", "gl", O.IVOR(), e, loc=(.042 * math.cos(a), .035 * math.sin(a), z_), scale=(.0075, .0065, .014), size=2, bevel=.003)
        K.tube("gl", [(.042 * math.cos(PI + PI * i / 8), .033 * math.sin(PI + PI * i / 8), z_ + (.014 if z_ > .07 else -.014)) for i in range(9)], .009, P.RUST(), e)
    G.bed((-1.35, 2.2, 0), 0, 1.)
    F = CO.folk("mason", (-1.25, 2.15, .02), .25)
    nc = K.empty("ncp", (0, .02, .30), F.H)
    V.lathe("nc", [(.27, 0), (.28, .05), (.20, .18), (.10, .34), (.02, .46), (0, .47)], O.EMER(), nc, n=50)
    K.prim("ico_sphere", "nc", G.SAFF(), nc, loc=(0, 0, .48), radius=.055, subdivisions=3)
    K.light("AREA", (-1.6, -.6, 2.8), 48, (.62, 1, .76), .8, (0, 1.7, .9)).visible_glossy = False
    K.light("AREA", (1.6, .0, 1.7), 26, (1, .70, .34), .6, (0, 1.6, .9)).visible_glossy = False

    def anim(t, lt, u):
        p.ring(t, 1)
        e.location = (.45 + .012 * math.sin(50 * t), 1.38, .645 + .012 * abs(math.sin(43 * t)))
        k = ease(seg(u, .45, .85))
        F.pose(t, look=(.4, -.3), brow=-.6, tilt=-.10, lids=.8 if False else None, a=(lerp(.40, 1.05, k), lerp(-.30, -.42, k), lerp(.70, .62, k) + .03 * math.sin(7 * lt)), b=(-.24, -.30, .55), blink=.08 if u < .55 else 9) if False else F.pose(t, look=(.4, -.3), brow=-.6, tilt=-.10, a=(lerp(.40, .95, k), lerp(-.30, -.42, k), lerp(.70, .55, k) + .03 * math.sin(7 * lt)), b=(-.24, -.30, .55), blink=.08 if u < .55 else 9)
        cam((lerp(.95, -.05, ease(u)), lerp(-.05, -.35, u), lerp(1.10, 1.25, u)), (lerp(.22, -.30, ease(u)), 1.6, lerp(.80, .98, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_eleven(S, T):
    """And at eleven at night came the answer. The hands of a big clock jump to eleven; under it the three wait in the study; the phone rings and all three leap on it."""
    den(.9)
    p = tel((0, 1.30, .735), 1.25)
    c = K.empty("clk", (0, 2.50, 2.20))
    K.prim("cylinder", "cl", O.BRASS(), c, rot=(PI / 2, 0, 0), radius=.40, depth=.10, vertices=80, bevel=.02)
    K.prim("cylinder", "cl", O.IVOR(), c, loc=(0, -.045, 0), rot=(PI / 2, 0, 0), radius=.35, depth=.02, vertices=80)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cube", "cl", G.INK(), c, loc=(.29 * math.sin(a), -.06, .29 * math.cos(a)), rot=(0, a, 0), scale=(.010 + .006 * (i % 3 == 0), .004, .035), size=2)
    HH, MH = K.empty("hh", (0, -.065, 0), c), K.empty("mh", (0, -.075, 0), c)
    K.prim("cube", "cl", G.INK(), HH, loc=(0, 0, .09), scale=(.016, .004, .11), size=2, bevel=.003)
    K.prim("cube", "cl", G.INK(), MH, loc=(0, 0, .13), scale=(.010, .004, .15), size=2, bevel=.003)
    pr, b, z = E6.prof((-.95, 2.0, 0), .25), CO.burghi(), P.ziad((.92, 2.0, 0), -.25)

    def anim(t, lt, u):
        m = lerp(-1.6, 0, ease(seg(u, .0, .42)))
        MH.rotation_euler.y = 2 * PI * m
        HH.rotation_euler.y = 2 * PI * (11 + m) / 12
        r = u > .52
        p.ring(t, float(r))
        k = ease(seg(u, .60, .74))
        pr.pose(t, look=(.6, -.5 * k), wide=k, brow=lerp(-.7, .8, k), nod=.12 * k, a=(lerp(.22, .55, k), lerp(-.30, -.60, k), lerp(.70, .98, k)), b=(-.24, -.30, .70), blink=lt - .8)
        zi(T, t, z, (.28, -.14, .92, .1, .6), (lerp(-.30, -.62, k), lerp(-.14, -.58, k), lerp(.92, 1.0, k), -.2, .3), 1, yaw=-.25, pitch=.10 * k, brows=lerp(-.5, .8, k), blink=lt - 1.1)
        bu(T, t, lt, b, .0, 1.98, 0, z=.12 + .22 * math.sin(PI * seg(u, .55, .78)), look=(0, -.5), wide=k, brow=lerp(-.6, .8, k), arms=(lerp(.8, 1.3, k), lerp(.8, 1.3, k)), blink=lt - .5)
        cam((lerp(-.65, .25, u), lerp(-.95, -1.35, ease(u)), lerp(1.9, 1.40, ease(u))), (0, 2.0, lerp(1.95, 1.32, ease(seg(u, .1, .6)))), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_doctor(S, T):
    """He said: what is the doctor's number? Burghi plays the prime minister: a pillow as a belly, a lamp shade as a hat, very important."""
    den()
    b = CO.burghi(snorkel=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects.get("b_body") or bpy.data.objects["b_head"].parent
    K.prim("cylinder", "tph", G.INK(), H, loc=(0, .0, .52), radius=.20, depth=.36, vertices=70, bevel=.02)
    K.prim("cylinder", "tph", G.INK(), H, loc=(0, .0, .35), radius=.33, depth=.03, vertices=70, bevel=.01)
    K.prim("cylinder", "tph", G.SAFF(), H, loc=(0, .0, .40), radius=.205, depth=.06, vertices=70)
    for s in (-1, 1):
        K.tube("mst", [(0, -.40, -.13), (s * .10, -.41, -.12), (s * .20, -.38, -.17), (s * .28, -.35, -.10)], .032, O.IVOR(), H, [1, 1.2, .9, .2])
    p = tel((-.60, 1.35, .735), 1.25, .3)
    z = P.ziad((1.05, 2.1, 0), -.35)

    def anim(t, lt, u):
        p.lift((.55, .15, .52), (0, 1.25, 0))
        bu(T, t, lt, b, .05, 1.90, .10 * math.sin(2 * lt), look=(-.2, .5), brow=-.8, tilt=-.10, arms=(lerp(1.4, 1.6, u), 2.3 + .15 * math.sin(7 * lt)), blink=(lt - .5) % 1.3)
        zi(T, t, z, (.30, -.14, .92, .1, .6), (-.10, -.34, 1.36, -.3, .2), 1, yaw=-.35, brows=-.6, blink=lt - .8)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.0, -.75, u), lerp(1.10, 1.30, u)), (lerp(.10, .22, u), 1.9, 1.28), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_plane(S, T):
    """No: he said: take a military plane! Hangar doors slide open, warm light falls out, and the silver green plane with two propellers rolls towards us; Burghi in front of it, the coat blown flat, very small."""
    P.air("nite27", .8, (0, 8, 1.5))
    K.prim("plane", "apr", mat("c_apr", (.13, .12, .08), .45, coat=.35, bump=.4, bscale=22), None, size=90)
    dk = mat("c_hgr", (.09, .10, .06), .7, .3, bump=.4, bscale=16)
    for s in (-1, 1):
        K.prim("cube", "hg", dk, None, loc=(s * 8.0, 12, 3), scale=(1.6, .3, 3), size=2)
    K.prim("cube", "hg", dk, None, loc=(0, 12, 6.6), scale=(9.6, .3, .8), size=2)
    K.prim("cube", "hg", mat("c_hgi", (.45, .30, .13), .8, bump=.4, bscale=3), None, loc=(0, 23, 3.5), scale=(9.6, .2, 3.6), size=2)
    DR = [K.prim("cube", "hg", mat("c_dr1", (.030, .17, .125), .35, coat=.6, bump=.25, bscale=14), None, scale=(3.25, .10, 2.95), size=2, bevel=.02) for _ in (0, 1)]
    L1 = K.light("AREA", (0, 16, 6.2), 2600, (1, .70, .32), 3., (0, 11, 0))
    L1.visible_camera = False
    PL = X.Plane((0, 15, 0), 0, 1.05)
    b = CO.burghi()
    P.key(.45, (0, 2.6, 1.1))
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.visible_glossy = False
    q = np.random.default_rng(3).random((200, 3))
    DU = W.Dots(200, (.80, .66, .42), .05, "dst")

    def anim(t, lt, u):
        k = ease(seg(u, .02, .45))
        for s, o in zip((-1, 1), DR):
            o.location = (s * lerp(3.25, 8.3, k), 11.6, 2.95)
        PL.E.location.y = lerp(17, 8.8, ease(seg(u, .25, 1)))
        PL.set(t, seg(u, .2, .5), 1.4)
        v = seg(u, .3, .6)
        g_ = (q[:, 0] + 1.6 * t) % 1
        DU.set(np.column_stack([-3 + 6 * q[:, 1], 7 - 9 * g_, .1 + 1.4 * q[:, 2] * g_]), .014 * v * (1 - g_))
        bu(T, t, lt, b, .62, 2.7, lerp(PI, .3, ease(seg(u, .55, .72))) if u < .72 else .3, look=(0, .3), wide=1, brow=.9, tilt=.10 * math.sin(16 * t) * v, arms=(1.8, 1.8), blink=lt - 2.2)
        cam((lerp(-1.4, .15, ease(u)), lerp(-1.2, -.6, u), lerp(.75, 1.05, u)), (lerp(.2, .1, u), 6, lerp(1.5, 1.45, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim
