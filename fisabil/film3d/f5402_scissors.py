"""FILM 54, scene 2: scissors in the museum

Lines: 0 Z more than two hundred years ago, in a museum in London! | 1 B and how did it get there? | 2 Z it came from Australia, a dry skin with a drawing! | 3 B so the scholar opened the box and laughed a lot! | 4 Z no, he doubted! he thought it was a trick! | 5 B then he took the scissors like me! | 6 Z and looked for the stitches round the bill, and found not one! | 7 B and is there still a trace of the scissors? | 8 Z yes! the marks are on the skin to this day!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    import club as CB
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(0, 0, "History Today"), (2, 2, "BBC Science Focus"), (4, 4, "Atlas Obscura"), (6, 6, "Atlas Obscura"), (8, 8, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_london)), dict(t0=w(1) - .3, f=live(s_sail)), dict(t0=w(2) - .3, f=live(s_skin)), dict(t0=w(3) - .3, f=live(s_open)),
            dict(t0=w(4) - .3, f=live(s_doubt)), dict(t0=w(5) - .3, f=live(s_snip)), dict(t0=w(6) - .3, f=live(s_round)), dict(t0=w(7) - .3, f=live(s_drawer)),
            dict(t0=w(8) - .3, f=live(s_marks))]


def _hall(seed=1, y=8.4):
    """The museum of cloth: olive walls, tall glass cases with stuffed toys of felt, a gallery, columns of spools."""
    P.air("muse54", 1.8)
    r = random.Random(seed)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, y / 2, -.06), (9, y / 2 + .1, .05), bevel=0)
    for i in range(12):
        for j in range(7):
            if (i + j) % 2:
                hb(FELT(3), None, (-6 + 1.1 * i, .9 + 1.1 * j, -.0085), (.55, .55, .003), bevel=0)
    hb(K.pbr("h_wlm", (.12, .15, .075), .9, bump=.4, bscale=40), None, (0, y + .1, 2.8), (9, .08, 3.0), bevel=0)
    hb(O.WOOD(1), None, (0, y - .02, 3.62), (9, .20, .06), bevel=.02)
    for i in range(12):
        x = -5.5 + i
        cyl(BRAS(), None, (x, y - .15, 3.90), .018, .5, n=16)
    cyl(BRAS(), None, (0, y - .15, 4.15), .03, 12, (0, PI / 2, 0), n=16)
    for k, x in enumerate((-4.5, -2.4, 2.4, 4.5)):
        hb(O.WOOD(2), None, (x, y - .35, .28), (.82, .32, .28), bevel=.02)
        hb(O.WOOD(2), None, (x, y - .35, 2.95), (.86, .36, .08), bevel=.02)
        for a in (-1, 1):
            cyl(BRAS(), None, (x + a * .78, y - .64, 1.72), .022, 2.35, n=16)
        hb(FELT((0, 2, 5, 6)[k]), None, (x, y - .03, 1.7), (.78, .02, 1.15), bevel=0)
        for z_ in (.60, 1.40, 2.20):
            hb(O.WOOD(1), None, (x, y - .35, z_ - .03), (.78, .28, .02), bevel=.005)
            for j in range(3):
                c = (x - .5 + .5 * j, y - .35, z_)
                q, i = r.randrange(4), r.randrange(8)
                if q == 0:
                    ball(FELT(i), None, (c[0], c[1], c[2] + .20), (.15, .12, .13))
                    ball(FELT(i), None, (c[0] + .12, c[1] - .02, c[2] + .36), (.09, .08, .085))
                    for a in (-.08, .08):
                        cyl(FELT(i + 1), None, (c[0] + a, c[1], c[2] + .05), .022, .12, n=16)
                elif q == 1:
                    spool(None, c, .46, i)
                elif q == 2:
                    ball(FELT(i), None, (c[0], c[1], c[2] + .17), (.17, .07, .11))
                    K.mesh("fin", [(c[0] + .13, c[1], c[2] + .17), (c[0] + .27, c[1], c[2] + .29), (c[0] + .27, c[1], c[2] + .05)], [(0, 1, 2)], FELT(i + 2), None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
                else:
                    cushion(None, c, .62, i, 7)
    for x in (-3.45, 3.45):
        for i in range(4):
            spool(None, (x, y - .45, .98 * i), 1., (3, 1)[i % 2])


def _shaw(s=1.):
    """The museum scholar: white side whiskers, spectacles, a pin cushion on the arm."""
    f = prof(0, s)
    cushion(f.B, (-.30, -.05, .82), .32, 5, 8)
    return f


def _skin(par=None, s=1.):
    """The dry skin: flat, stiff, with the bill; lies in x-y, nose to -y."""
    E = K.empty("skn", (0, 0, 0), par)
    E.scale = (s,) * 3
    pts = [(0, -.34), (.10, -.33), (.13, -.22), (.12, -.13), (.24, -.16), (.29, -.10), (.19, -.02), (.21, .16), (.31, .20), (.29, .28), (.17, .28), (.11, .36), (.13, .50), (.10, .64), (0, .67)]
    pts = pts + [(-x, y) for x, y in reversed(pts[1:-1])]
    o = K.mesh("skn", [(x, y, .012 * math.sin(9 * x + 5 * y)) for x, y in pts], [tuple(range(len(pts)))], FUR(), E, smooth=False)
    o.modifiers.new("s", "SOLIDIFY").thickness = .035
    bl = K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
    ball(bl, E, (0, -.41, .01), (.125, .135, .024))
    ball(bl, E, (0, -.31, .012), (.115, .05, .045))
    for q in (-1, 1):
        ball(INK(), E, (q * .032, -.49, .030), (.010, .010, .006))
        ball(INK(), E, (q * .060, -.235, .026), (.016, .016, .008))
    return E


def _drawing(par=None, s=1.):
    """The old drawing of the animal from above, ink on yellowed paper; stands up, faces -y."""
    E = K.empty("drw", (0, 0, 0), par)
    E.scale = (s,) * 3
    hb(PAPER(), E, (0, 0, 0), (.42, .006, .30), bevel=.002)
    pts = [(-.32, .01), (-.24, .05), (-.17, .045), (-.12, .075), (.02, .10), (.15, .075), (.20, .045), (.32, .055), (.35, 0)]
    pts = pts + [(x, -y) for x, y in reversed(pts[1:-1])] + pts[:1]
    K.tube("drw", [(x, -.010, y) for x, y in pts], .005, INK(), E)
    K.tube("drw", [(-.17, -.010, .045), (-.155, -.010, 0), (-.17, -.010, -.045)], .004, INK(), E)
    for x in (-.08, .13):
        for q in (-1, 1):
            K.tube("drw", [(x, -.010, q * .08), (x - .03, -.010, q * .15), (x + .03, -.010, q * .15), (x + .03, -.010, q * .085)], .004, INK(), E)
    for q in (-1, 1):
        ball(INK(), E, (-.145, -.010, q * .025), (.007, .003, .007))
    for i in range(16):
        x = -.10 + .019 * i
        K.tube("drw", [(x, -.009, .055 * math.sin(3 * i)), (x + .02, -.009, .055 * math.sin(3 * i) + .004)], .0025, INK(), E)
    for i in range(3):
        K.tube("drw", [(-.32 + .1 * k, -.009, -.20 - .028 * i + .004 * math.sin(5 * k + i)) for k in range(6)], .0025, INK(), E)
    return E


def s_london(S, T):
    """A town of cloth in brown mist: roofs of felt, chimneys of spools with woollen smoke, a dome like a thimble, a great clock with a button for a face; two carriages of sewing boxes roll over the bridge of tape; the camera flies through the smoke to a house with columns of spools."""
    P.air("muse54", 2.0)
    r = random.Random(12)
    patch(-.08, 12, amp=.2, flat=16)
    for i in range(34):
        x, y = -8 + (i % 12) * 1.45 + r.uniform(-.2, .2), 9.5 + 2.4 * (i // 12) + r.uniform(-.3, .3)
        if abs(x - .4) < 1.9 and y < 13:
            continue
        w, h = r.uniform(.48, .70), r.uniform(1.0, 1.9) + .35 * (i // 12)
        hb(FELT((5, 3, 4, 7, 2)[r.randrange(5)]), None, (x, y, h / 2), (w, .5, h / 2), bevel=.04)
        K.mesh("rof", [(x - w - .08, y - .58, h), (x + w + .08, y - .58, h), (x + w + .08, y + .58, h), (x - w - .08, y + .58, h), (x - w * .3, y, h + .55), (x + w * .3, y, h + .55)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], FELT((0, 7, 6)[r.randrange(3)]), None, smooth=False)
        for a in (-.25, .25):
            for b_ in np.arange(.45, h - .2, .5):
                hb(glow("h_win", (.98, .82, .42), .85), None, (x + a, y - .505, b_), (.09, .02, .13), bevel=.01)
        spool(None, (x + w * .5, y, h + .30), .40, r.randrange(8))
    M_ = K.empty("mus", (.4, 10.6, 0))
    hb(FELT(4), M_, (0, 0, 1.0), (1.65, .6, 1.0), bevel=.03)
    for i in range(5):
        spool(M_, (-1.3 + .65 * i, -.78, .20), 1.55, 1).scale = (.62, .62, 1.55)
    hb(O.WOOD(1), M_, (0, -.55, .10), (1.85, .55, .10), bevel=.02)
    K.mesh("ped", [(-1.85, -1.1, 1.92), (1.85, -1.1, 1.92), (0, -1.1, 2.75), (-1.85, .5, 1.92), (1.85, .5, 1.92), (0, .5, 2.75)], [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], FELT(1), M_, smooth=False)
    button(M_, (0, -1.13, 2.22), .22, 0)
    TB = K.empty("tow", (-3.2, 9.0, 0))
    hb(FELT(7), TB, (0, 0, 1.75), (.40, .40, 1.75), bevel=.03)
    button(TB, (0, -.42, 2.95), .33, 4)
    K.mesh("tpk", [(-.5, -.5, 3.5), (.5, -.5, 3.5), (.5, .5, 3.5), (-.5, .5, 3.5), (0, 0, 4.4)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], FELT(6), TB, smooth=False)
    HD = [K.tube("hnd", [(0, 0, 0), (0, 0, .24)], .018, INK(), TB) for _ in range(2)]
    thimble(None, (4.2, 11.5, 1.6), 4.6)
    hb(FELT(4), None, (4.2, 11.5, .8), (1.25, 1.0, .85), bevel=.04)
    SM = [(ball(K.pbr("h_wol", (.42, .38, .26), .95, bump=2., bscale=16), None, (0, 0, -30), .2), r.uniform(-5, 5.5), r.uniform(8.6, 13), r.random()) for _ in range(34)]
    CR = []
    for i in range(2):
        e = K.empty("car", (0, 0, 0))
        hb(FELT((0, 2)[i]), e, (0, 0, .42), (.36, .20, .20), bevel=.05)
        hb(glow("h_win", (.98, .82, .42), .85), e, (0, -.205, .48), (.13, .01, .08), bevel=0)
        for q in (-1, 1):
            button(e, (q * .24, -.24, .17), .17, 1)
        spool(e, (-.62, 0, .12), .40, 7, (0, PI / 2, 0))
        CR.append(e)
    ribbon("brg", [(x, 6.9, .18 + .22 * math.sin(PI * (x + 6) / 12)) for x in np.linspace(-6, 6, 60)], .85)
    keylight(1.3, (0, 7, 2))

    def anim(t, lt, u):
        for i, (o, x, y, p) in enumerate(SM):
            q = (.10 * t + p) % 1
            o.location = (x + .5 * q, y, 2.1 + 2.4 * q)
            s = .10 + .26 * q
            s *= 1 - .98 * max(0, q - .80) / .20
            o.scale = (s * 1.2, s, s * .9)
        for i, o in enumerate(HD):
            o.location, o.rotation_euler = (0, -.50, 2.95), (0, (6, .5)[i] * lt, 0)
            o.scale = (1, 1, (1, .65)[i])
        for i, e in enumerate(CR):
            x = (-4.6 + 1.6 * lt) if i == 0 else (4.8 - 1.3 * lt)
            z_ = .18 + .22 * math.sin(PI * min(1, max(0, (x + 6) / 12)))
            e.location, e.rotation_euler = (x, 6.75 + .35 * i, z_ + .01 * math.sin(20 * t)), (0, .03 * math.sin(12 * t), 0 if i == 0 else PI)
        dolly(ease(u), (-1.6, .35, 3.4), (.35, 3.7, 1.55), (-.3, 8, 1.75), (.40, 10, 1.45), lerp(20, 22, u), (.06, -.03))
        return {}
    return anim


def s_sail(S, T):
    """The sea of blue-green ribbons: a ship of a wooden shoe tree with sails of shirt cloth climbs the waves; Burghi in the crow's nest, a thimble on his head, looks through a spool; on deck a box with a string hops at every wave."""
    P.air("day54", 1.8)
    n, m = 60, 9
    RW = []
    for j in range(16):
        RW.append((K.mesh("wav", np.zeros((n * 3, 3)), OK.grid(n, 3), THR((2, 6, 2, 3)[j % 4]), None), 3.0 + .55 * j))
    X = np.linspace(-9, 9, n)

    def sea(x, y, t):
        return .22 * np.sin(1.1 * x + 1.7 * t + .9 * y) + .10 * np.sin(2.3 * x - 1.2 * t + 2 * y)
    E = K.empty("shp", (0, 0, 0))
    v = []
    for a in np.linspace(0, 1, 26):
        w = .52 * math.sin(PI * min(1, .12 + .88 * a ** .8)) ** .6 * (1 if a < .97 else .6)
        for b_ in np.linspace(-1, 1, 11):
            v.append((-1.6 + 3.1 * a, w * math.sin(b_ * PI / 2), .10 - .10 * a + .62 * abs(b_) ** 2.2 + .28 * (2 * a - 1) ** 2))
    K.mesh("hul", v, OK.grid(11, 26), O.WOOD(1), E).modifiers.new("s", "SOLIDIFY").thickness = .05
    hb(O.WOOD(0), E, (0, 0, .50), (1.35, .40, .02), bevel=0)
    for x, h_ in ((-.75, 2.2), (.55, 2.6)):
        needle(E, (x, 0, .3), h_, (0, .02, 0))
    SL = [K.mesh("sal", np.zeros((108, 3)), OK.grid(12, 9), FELT(c), E) for c in (4, 1, 0)]
    for o in SL:
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
    V.lathe("cro", [(0, 0), (.24, 0), (.30, .28), (.27, .28), (.22, .03), (0, .03)], O.WOOD(2), E, n=40).location = (.55, 0, 2.35)
    b, _ = burghi()
    SP = spool(None, (0, 0, 0), .42, 1)
    BX = carton(None, .55)[0]
    for y in (-1, 1):
        CL = cloud(None, 1.5, 3 + y, K.pbr("h_cld", (.70, .60, .40), .95, bump=1.6, bscale=20))
        CL.location = (4.2 * y, 24, 5.6 + y)
    button(None, (-4.6, 26, 5.2), 1.3, 1)
    keylight(1.3, (0, 5.5, 1.9))

    def anim(t, lt, u):
        for o, y in RW:
            z = sea(X, y, t)
            A.put(o, np.stack([np.repeat(X[None], 3, 0), np.stack([np.full(n, y - .32), np.full(n, y), np.full(n, y + .32)]), np.stack([z - .14, z + .05, z - .14])], -1).reshape(-1, 3))
        x = lerp(-1.7, .55, u)
        c = .55 * float(sea(x, 5.7, t))
        ro = -.16 * math.sin(1.7 * t + 1.1 * x)
        E.location, E.rotation_euler = (x, 5.9, .10 + c), (.05 * math.sin(1.3 * t), ro, .12)
        A_, B_ = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(0, 1, 9))
        for i, (o, x0, z0, w, h_) in enumerate(zip(SL, (-.75, .55, .55), (.95, .95, 1.75), (.55, .62, .48), (1.15, .75, .55))):
            f = .24 * np.sin(PI * B_) * (1 - .5 * A_ ** 2) * (1 + .15 * math.sin(3 * t + i))
            A.put(o, np.stack([x0 + f + .06, A_ * w * (1 - .2 * B_), z0 + h_ * B_], -1).reshape(-1, 3))
        from_ = E.matrix_basis @ Vector((.55, 0, 2.25))
        bu(T, t, lt, b, from_.x, from_.y, .5 * math.sin(1.4 * t) + .3, z=from_.z - .30, look=(.4, .1), wide=1.1, brow=.6, tilt=-ro + .05 * math.sin(3 * t), arms=(1.4, 2.0), blink=lt - 2.6)
        b.scale = (.62,) * 3
        SP.location = from_ + Vector((.30, -.52, .62))
        SP.rotation_euler = (PI / 2 + .2, 0, .5)
        hp = abs(math.sin(1.7 * t + 1))
        BX.location = E.matrix_basis @ Vector((-.15, -.05, .52 + .20 * hp))
        BX.rotation_euler = (0, ro + .15 * math.sin(3.4 * t), .4)
        dolly(ease(u), (-1.2, .15, 1.25), (.75, .35, 1.85), (-.45, 6, 1.45), (.25, 6, 1.55), lerp(22, 21, u), (.08, -.08))
        return {}
    return anim


def s_skin(S, T):
    """The box on the table opens by itself: straw flies, up comes a dry flat skin like a stiff shirt on a hanger, and beside it the drawing unrolls; on its paper the inked animal blinks and swims from one edge to the other."""
    _hall(2)
    h = bench(0, 5.5, 1.75, .6, .74, 2)
    BX = K.empty("bxx", (-.72, 5.5, h))
    w = O.WOOD(0)
    for q in (-1, 1):
        hb(w, BX, (0, q * .30, .17), (.46, .02, .17), bevel=.006)
        hb(w, BX, (q * .46, 0, .17), (.02, .30, .17), bevel=.006)
    LD = K.empty("lid", (0, .30, .35), BX)
    hb(w, LD, (0, -.30, .015), (.48, .32, .018), bevel=.006)
    r = random.Random(4)
    sm = K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50)
    ST = [(K.tube("stw", [(-.08, 0, 0), (0, 0, .015), (.08, 0, 0)], .006, sm, None), r.uniform(-1, 1), r.uniform(-.7, .7), r.uniform(.6, 1.3), r.uniform(-6, 6)) for _ in range(46)]
    SK = _skin(None, 1.25)
    HG = K.tube("hgr", [(-.30, 0, .0), (0, 0, .13), (.30, 0, .0)], .016, O.WOOD(1), None)
    DR = _drawing(None, 1.55)
    IK = K.empty("ink", (0, 0, 0), DR)
    z = ziad()
    for x in (.55, 1.45):
        spool(None, (x, 5.85, h), .30, 0)
    keylight(1.3, (0, 1.5, 1.8))

    def anim(t, lt, u):
        op = ease(seg(u, .06, .16))
        LD.rotation_euler = (-1.95 * op, 0, 0)
        BX.rotation_euler = (0, .05 * math.sin(30 * t) * (u < .08), 0)
        for i, (o, x, y, v, w_) in enumerate(ST):
            q = max(0, u * 6 - .7 - .01 * i)
            z_ = .30 + 2.0 * v * q - 1.7 * q * q
            o.location = (-.72 + .9 * x * q, 5.5 + .7 * y * q, max(h + .01, h + z_)) if q > 0 else (-.72 + .4 * x, 5.5 + .3 * y, h + .26)
            if h + z_ < h and q > .3:
                qe = (2 * v + math.sqrt(4 * v * v + 4 * 1.7 * .3)) / 3.4
                o.location = (-.72 + .9 * x * qe, 5.5 + .7 * y * qe, h + .01)
            o.rotation_euler = (w_ * min(q, 1), w_ * .5 * min(q, 1), w_)
        up = ease(seg(u, .14, .34))
        sw = .12 * math.sin(3 * t) * math.exp(-1.2 * max(0, lt - 1))
        SK.location, SK.rotation_euler = (-.72, 5.42, h - .10 + 1.15 * up), (-PI / 2 + .06, sw, .0)
        if up <= .01:
            SK.location = (0, 0, -30)
        HG.location, HG.rotation_euler = Vector(SK.location) + Vector((0, .03, .52)), (0, sw, 0)
        d = ease(seg(u, .44, .60))
        DR.location, DR.rotation_euler = (.62, 5.30, h + .52), (-.12, 0, -.06)
        DR.scale = (1.55 * max(.02, d), 1.55, 1.55)
        z.location = (1.75, 5.95, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.46, -.34, 1.18 + .04 * math.sin(3 * t), -.5, .2) if u > .42 else (-.30, -.19, .98, 1.05, .35), 1, yaw=-.40, pitch=.10, brows=.7, blink=lt - 3.0)
        dolly(ease(u), (-.95, 1.45, 1.75), (.45, 1.55, 1.45), (-.45, 6, 1.18), (.35, 6, 1.22), lerp(27, 27, u), (-.04, .04))
        return {}
    return anim


def s_open(S, T):
    """What Burghi believes: the scholar lifts the lid, his cheeks blow up, he bursts with laughter, beats on the table, his spectacles jump, tears like buttons roll over the floor; even the toys in the cases shake."""
    _hall(3)
    h = bench(.15, 5.35, 1.35, .5, .74, 0)
    f = _shaw(1.05)
    BX = carton(None, .85)[0]
    b, _ = burghi()
    SK = _skin(None, .9)
    BT = [(button(None, (0, 0, -30), .06, i), i) for i in range(12)]
    for i in range(3):
        spool(None, (1.15, 5.5 - .1 * i, h + .0), .24, i) if i == 0 else None
    keylight(1.4, (0, 1.5, 1.8))

    def anim(t, lt, u):
        puff = seg(u, .22, .36)
        la = seg(u, .36, .40)
        j = abs(math.sin(9 * t)) * la
        BX.location = (.55, 5.35, h + .02 * j)
        f.R.location = (.15, 6.15, .06 * j)
        be = .5 + .5 * math.sin(9 * t)
        f.pose(t, look=(.3, -.6) if la < .5 else (0, .3), wide=1.0 - .75 * la, brow=.9, nod=.15 * (1 - la) - .22 * la + .08 * j, tilt=.10 * math.sin(4.5 * t) * la, talk=1.1 * la * (.4 + .6 * j), blink=.05 if la > .8 else lt - 1.0, a=(.40, -.44, .95 + .30 * be * la), b=(-.34, -.44, .95 + .30 * (1 - be) * la) if la > .1 else (-.10, -.36, 1.12))
        SK.location, SK.rotation_euler = (-.42, 5.20, h + .04 + .10 * j), (0, 0, .5)
        for o, i in BT:
            q = (1.1 * t + i / 6) % 1.6
            sd = 1 if i % 2 else -1
            s = Vector((.15 + sd * .12, 5.82, 1.52))
            if la < .5:
                o.location = (0, 0, -30)
                continue
            v = s + Vector((sd * .55 * q, -.65 * q, .55 * q - 2.6 * q * q))
            zt = h + .03 if abs(v.x - .15) < 1.3 and v.y > 4.9 else .03
            o.location = (v.x, v.y, max(zt, v.z))
            o.rotation_euler = (PI / 2, 9 * q, i)
        bu(T, t, lt, b, -1.55, 5.25, .45, z=.02 + .05 * j, look=(.7, .2), wide=.9, brow=.9, tilt=.12 * math.sin(4.5 * t + 1), nod=-.05, arms=(1.5 + .5 * j, 1.8), blink=lt - 2.6)
        dolly(ease(u), (.75, 1.25, 1.45), (-.35, 1.05, 1.55), (.35, 6, 1.25), (-.15, 6, 1.25), lerp(26, 23, u), (-.05, .05))
        return {}
    return anim


def s_doubt(S, T):
    """The laughter is gone: twilight, one lamp on a cord over the table; the scholar narrows one eye, walks round the lamp, his shadow with the whiskers grows over the wall; he smells the skin, holds it to the light, raises one finger: hm."""
    _hall(4)
    h = bench(0, 5.35, 1.35, .5, .74, 6)
    f = _shaw(1.08)
    SK = _skin(None, 1.05)
    LP = K.empty("lmp", (0, 5.3, 2.75))
    V.lathe("lmp", [(.40, 0), (.38, .02), (.10, .24), (.05, .32), (0, .32)], FELT(1), LP, n=60).modifiers.new("s", "SOLIDIFY").thickness = .01
    ball(glow("h_win", (.98, .82, .42), .85), LP, (0, 0, .04), .075)
    K.tube("lmc", [(0, 0, .3), (0, 0, 2.6)], .010, INK(), LP)
    LI = K.light("POINT", (0, 5.25, 2.65), 90, (1, .74, .40), .06)
    z = ziad()
    GL = CB.lens(None, 1.25)
    K.light("AREA", (-2, 1.5, 3), 40, (1, .85, .6), 1.5)

    def anim(t, lt, u):
        sw = .12 * math.sin(1.9 * t)
        LP.rotation_euler = (0, sw, 0)
        LI.location = (-.30 * sw * 0 + .1 * math.sin(1.9 * t), 5.2, 2.62)
        g = ease(seg(u, .08, .62))
        x = lerp(-1.15, .15, g)
        f.R.location, f.R.rotation_euler = (x, 6.05, .02 * abs(math.sin(6 * t)) * (0 < g < 1)), (0, .04 * math.sin(6 * t) * (0 < g < 1), .35 * (1 - g))
        sm = seg(u, .60, .66) * (1 - seg(u, .74, .78))
        fi = ease(seg(u, .78, .86))
        k = Vector((.36, -.46, 1.10 + .24 * sm))
        f.pose(t, look=(.4, -.4 + .3 * fi), wide=.48, brow=-.9, nod=.10 + .16 * sm - .1 * fi, yaw=.12 * math.sin(1.5 * t), blink=lt - 2.6, a=tuple(k), b=(-.34, -.30, 1.05) if fi < .1 else (-.34, -.30, 1.05 + .50 * fi))
        SK.location = Vector(f.R.location) + 1.08 * k + Vector((.02, -.06, .10))
        SK.rotation_euler = (-1.15, .10 * math.sin(2 * t), .15)
        GL.location, GL.rotation_euler = Vector(f.R.location) + Vector((-.36, -.42, 1.40)) if fi < .1 else (0, 0, -30), (0, .15, 0)
        z.location = (1.72, 5.6, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.30, 1.42, -1.1, .3), 1, yaw=-.35, pitch=.02, brows=-.2, blink=lt - 2.0)
        dolly(ease(u), (-.55, 1.35, 1.15), (.35, 1.65, 1.55), (-.35, 6, 1.35), (.25, 6, 1.42), lerp(24, 27, u), (.06, -.03))
        return {}
    return anim


def s_snip(S, T):
    """The scholar and Burghi stand side by side like mirror images: both reach behind them, both draw scissors, both snip twice in the air, both look at each other, both nod."""
    _hall(5)
    h = bench(0, 5.2, 1.0, .45, .74, 0)
    f = _shaw(1.05)
    b, _ = burghi()
    S1, S2 = Sciss(None, 6), Sciss(None, 0)
    SK = _skin(None, .95)
    SK.location, SK.rotation_euler = (0, 5.2, h + .03), (0, 0, 0)
    keylight(1.5, (0, 1.5, 1.8))

    def anim(t, lt, u):
        dr = ease(seg(u, .12, .26))
        sn = abs(math.sin(PI * 2 * seg(u, .30, .56)))
        lk = ease(seg(u, .60, .66))
        nd = math.sin(PI * 2 * seg(u, .72, .94)) ** 2
        f.R.location, f.R.rotation_euler = (.80, 5.85, .0), (0, 0, -.12)
        hu = Vector((.26, -.38, lerp(.60, 1.35, dr)))
        f.pose(t, look=(-1.0 * lk, .15 * (1 - lk)), wide=.9, brow=-.4 + .8 * lk, yaw=-.45 * lk, nod=.22 * nd, blink=lt - 1.9, a=tuple(hu), b=(-.32, -.30, .95))
        S1.put(Vector(f.R.location) + 1.05 * hu + Vector((.0, -.05, .26)), (.1, .12, 0), .92, sn)
        S1.E.location.z -= 30 * (dr < .3)
        bu(T, t, lt, b, -.85, 5.75, .12 + .35 * lk, z=.02, look=(1.0 * lk, .15 * (1 - lk)), wide=1.1, brow=-.4 + .9 * lk, nod=.02 + .20 * nd, tilt=.03 * math.sin(3 * t), arms=(.9 + 1.25 * dr, 1.4), blink=lt - 1.9)
        S2.put((-1.42, 5.32, 1.70), (.1, -.12, 0), .92, sn)
        S2.E.location.z -= 30 * (dr < .3)
        dolly(ease(u), (-.35, 1.65, 1.15), (.30, 1.05, 1.45), (0, 6, 1.18), (0, 6, 1.32), lerp(25, 24, u), (.04, -.04))
        return {}
    return anim


def s_round(S, T):
    """We are as small as pins: the bill lies before us like a dark hill, the fur behind it a forest; the scissors come down from the sky like two towers and lift the edge; under it no thread, only skin; a tiny Ziad with a lantern walks along the border, looks up, shrugs."""
    P.air("muse54", 1.8)
    bl = K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
    n, k = 90, 40
    X, Y = np.meshgrid(np.linspace(-7, 7, n), np.linspace(1.0, 6.4, k))
    K.mesh("bil", np.stack([X, Y, .10 + .55 * np.clip((Y - 1) / 5.4, 0, 1) ** 1.5 + .035 * np.sin(3 * X + 2 * Y) * np.sin(2.6 * Y)], -1).reshape(-1, 3), OK.grid(n, k), bl, None)
    r = random.Random(6)
    for i in range(130):
        x, y = r.uniform(-6, 6), r.uniform(1.3, 6.0)
        z_ = .10 + .55 * ((y - 1) / 5.4) ** 1.5
        ball(INK(), None, (x, y, z_ + .01), (.045, .045, .018))
    EG = K.mesh("edg", np.zeros((120, 3)), OK.grid(60, 2), bl, None)
    EG.modifiers.new("s", "SOLIDIFY").thickness = .14
    hb(K.pbr("h_sk2", (.44, .27, .13), .8, bump=.8, bscale=18), None, (0, 7.4, .35), (8, 1.4, .30), bevel=.05)
    fm = [K.pbr("h_fr%d" % i, c, .85) for i, c in enumerate(((.20, .105, .040), (.27, .145, .055), (.14, .075, .030)))]
    FR = []
    for j in range(3):
        v, f_ = [], []
        for i in range(420):
            x, y = r.uniform(-8, 8), r.uniform(8.1, 13)
            h_, w, lx = r.uniform(1.3, 2.5), r.uniform(.035, .06), r.uniform(-.35, .35)
            q = len(v)
            for s_, a in ((0, 1.), (.4, .9), (.75, .6), (1, .05)):
                v += [(x + lx * s_ * s_ - w * a, y, .6 + h_ * s_), (x + lx * s_ * s_ + w * a, y, .6 + h_ * s_)]
            f_ += [(q + 2 * m, q + 2 * m + 1, q + 2 * m + 3, q + 2 * m + 2) for m in range(3)]
        FR.append(K.mesh("frs", v, f_, fm[j], None))
    SC = Sciss(None, 6)
    z = ziad()
    LT = K.empty("ltn", (0, 0, 0))
    cyl(glow("h_win", (.98, .82, .42), .85), LT, (0, 0, 0), .055, .13, n=30)
    for z_ in (-.075, .075):
        cyl(BRAS(), LT, (0, 0, z_), .072, .02, n=30)
    ring(BRAS(), LT, (0, 0, .12), .04, .007, (PI / 2, 0, 0))
    LI = K.light("POINT", (0, 0, 1), 26, (1, .74, .40), .08)
    keylight(1.2, (0, 5, 1.6))
    X1 = np.linspace(-6.5, 6.5, 60)

    def anim(t, lt, u):
        up = ease(seg(u, .20, .42))
        l_ = up * .95 * np.exp(-((X1 - .9) / 1.25) ** 2)
        z0 = .72 + .035 * np.sin(3 * X1)
        A.put(EG, np.stack([np.stack([X1, X1]), np.stack([np.full(60, 6.15), 7.0 - .25 * l_]), np.stack([z0 - .10, z0 + .05 + l_])], -1).reshape(-1, 3))
        SC.put((.9 + .3 * math.sin(.8 * t), 7.3, lerp(6.6, 4.05, ease(seg(u, .02, .24)))), (0, PI + .10 * math.sin(1.1 * t), 0), 4.4, .10 + .22 * up * (.7 + .3 * math.sin(4 * t)))
        g = seg(u, .0, .55)
        x = lerp(-1.95, -.25, g)
        st = abs(math.sin(8 * t)) * (g < 1)
        y = 5.0
        zf = .10 + .55 * ((y - 1) / 5.4) ** 1.5
        z.location = (x, y, zf + .03 * st)
        sh = ease(seg(u, .66, .74))
        L_ = (.44, -.34, 1.42 + .02 * math.sin(3 * t), -.9, .1)
        R_ = (-.30, -.19, .98, 1.05, .35) if sh < .1 else (-.56, -.20, 1.12 + .06 * sh, -.3, 1.0)
        zi(T, t, z, L_, R_, 1, yaw=.55 * (1 - sh), pitch=-.10 * (1 - sh), brows=.9, tilt=.10 * sh, blink=lt - 2.8)
        LT.location = Vector(z.location) + Vector((.46, -.40, 1.26))
        LI.location = Vector(LT.location) + Vector((.1, .1, .1))
        for i, o in enumerate(FR):
            o.location.x = .06 * math.sin(1.1 * t + 2 * i)
        dolly(ease(u), (-1.45, 1.25, 1.35), (.25, 1.05, 1.75), (-.65, 6, 1.75), (.35, 6, 1.65), lerp(21, 23, u), (-.05, .05))
        return {}
    return anim


def s_drawer(S, T):
    """Two hundred years later: the same hall, dusty; Burghi pulls a drawer out of a cupboard, it is longer and longer, ten steps long, he runs backwards with it; toys, buttons, a boot, a sleeping postman's cap; at the very end lies the flat skin."""
    _hall(6)
    hb(O.WOOD(1), None, (2.6, 6.2, 1.1), (.75, .62, 1.1), bevel=.03)
    for i in range(4):
        if i != 1:
            hb(O.WOOD(2), None, (1.835, 6.2, .38 + .50 * i), (.02, .54, .21), bevel=.01)
            button(None, (1.80, 6.2, .38 + .50 * i), .07, 1, (0, -PI / 2, 0))
    D = K.empty("drw", (0, 0, 0))
    Ln = 3.9
    hb(O.WOOD(2), D, (0, 0, 0), (.03, .50, .20), bevel=.01)
    button(D, (-.05, 0, .02), .08, 1, (0, -PI / 2, 0))
    hb(O.WOOD(0), D, (Ln / 2, 0, -.16), (Ln / 2, .46, .02), bevel=0)
    hb(O.WOOD(0), D, (Ln / 2, .46, -.03), (Ln / 2, .02, .14), bevel=0)
    hb(O.WOOD(0), D, (Ln / 2, -.46, -.08), (Ln / 2, .02, .09), bevel=0)
    r = random.Random(9)
    for i in range(16):
        x, y = .25 + .13 * i, r.uniform(-.3, .3)
        q = i % 4
        if q == 0:
            spool(D, (x, y, -.13), .26, i)
        elif q == 1:
            ball(FELT(i), D, (x, y, -.03), (.10, .09, .10))
        elif q == 2:
            button(D, (x, y, .0), .10, i, (1.2, 0, r.uniform(-.5, .5)))
        else:
            cushion(D, (x, y, -.13), .40, i, 6)
    SK = _skin(D, 1.0)
    SK.location, SK.rotation_euler = (2.95, .0, -.06), (.12, 0, PI / 2)
    b, _ = burghi()
    PF = Puff(20, (.46, .40, .26), .5, 8)
    keylight(1.4, (0, 1.5, 1.7))

    def anim(t, lt, u):
        g = ease(seg(u, .06, .66))
        x = lerp(1.80, -1.78, g)
        D.location = (x, 6.2, .88)
        run = 0 < g < 1
        st = abs(math.sin(13 * t)) * run
        fr = seg(u, .72, .78)
        bu(T, t, lt, b, x - .55 if fr < .5 else lerp(x - .55, -.15, ease(seg(u, .72, .90))), 5.75 if fr < .5 else lerp(5.75, 5.0, ease(seg(u, .72, .90))), .95 if fr < .5 else .35, z=.02 + .05 * st, look=(.7, -.2), wide=1.1 + .4 * fr, brow=-.4 * run + .8 * fr, tilt=-.16 * run + .03 * math.sin(9 * t) * run, nod=.10, arms=(1.75, 1.75) if fr < .5 else (1.4, 2.0), blink=lt - 3.0)
        PF.put(seg(u, .05, .45), (1.6, 5.9, 1.05), .6)
        dolly(ease(u), (1.05, .95, 1.75), (.15, 1.15, 2.05), (1.0, 6, 1.12), (.05, 6, .98), lerp(23, 24, u), (.05, -.04))
        return {}
    return anim


def s_marks(S, T):
    """The skin under a glass dome, lit from below; the camera glides along the border of the bill: small cuts, one beside the other, like the bites of a mouse; from each a small gold thread of light rises; Ziad's and Burghi's faces, huge and bent, on the other side of the glass."""
    _hall(7)
    V.lathe("pst", [(0, 0), (.62, 0), (.62, .08), (.46, .14), (.42, .66), (.58, .74), (.58, .80), (0, .80)], O.WOOD(1), None, n=80).location = (0, 5.3, 0)
    cyl(FELT(6), None, (0, 5.3, .81), .53, .02, n=70)
    SK = _skin(None, 1.15)
    SK.location, SK.rotation_euler = (0, 5.36, 1.18), (-1.05, 0, 0)
    cyl(BRAS(), None, (0, 5.44, .98), .012, .34, n=14)
    N_ = 11
    CT = []
    M_ = Matrix.Translation(SK.location) @ Matrix.Rotation(-1.05, 4, "X") @ Matrix.Scale(1.15, 4)
    for i in range(N_):
        a = -1.25 + 2.5 * i / (N_ - 1)
        p0 = Vector((.105 * math.sin(a), -.285 + .02 * math.cos(a), .050))
        d = Vector((math.sin(a) * .25, .055, 0))
        CT.append(K.tube("cut", [M_ @ (p0 - d * .3), M_ @ (p0 + d)], .0065, INK(), None))
    GT = [K.tube("gld", [(0, 0, .1 * k) for k in range(6)], .0035, glow("h_gld", (1, .72, .24), 1.1), None) for _ in range(N_)]
    V.lathe("dom", [(.50, .82), (.51, 1.25), (.46, 1.62), (.30, 1.86), (0, 1.96)], K.pbr("h_gla", (.80, .88, .72), .03, coat=1., alpha=.10), None, n=80).location = (0, 5.3, 0)
    ball(BRAS(), None, (0, 5.3, 1.99), .045)
    K.light("POINT", (0, 5.05, .90), 10, (1, .78, .44), .08)
    z, (b, _) = ziad(), burghi()
    keylight(1.3, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for i, o in enumerate(GT):
            q = seg(u, .28 + .03 * i, .50 + .03 * i)
            a = -1.25 + 2.5 * i / (N_ - 1)
            c = M_ @ Vector((.105 * math.sin(a), -.29 + .02 * math.cos(a), .06))
            P_ = []
            for k in range(6):
                s = q * k / 5
                P_.append(c + Vector((.10 * math.sin(a) * s * 2 + .02 * math.sin(5 * s + 3 * t + i) * s, -.05 * s, .50 * s)))
            A.pts(o, P_ if q > 0 else [Vector((0, 0, -30 - .01 * k)) for k in range(6)])
        z.location = (.88, 5.95, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.36, 1.10, -.5, .2), 1, yaw=-.45, pitch=.16, lean=.10, brows=.7, blink=lt - 2.4)
        bu(T, t, lt, b, -.98, 5.75, .55, z=.02, look=(.7, -.2), wide=1.25, brow=.6, nod=.12, tilt=.05 * math.sin(2.5 * t), arms=(1.4, 1.8), blink=lt - 3.0)
        dolly(ease(u), (-.30, 3.75, 1.50), (.15, 1.75, 1.75), (.02, 5.4, 1.22), (.0, 6, 1.40), lerp(33, 28, ease(u)), (-.05, .03))
        return {}
    return anim
