"""FILM 43, scene 8: a wig at sea.

Lines: 0 Z more than two hundred years ago... Hutton stepped into a boat! | 1 B and his friends wear borrowed hair! at sea! | 2 Z people thought the earth's age was six thousand years! | 3 B and I am three years old! I and the earth are one generation! | 4 Z then he showed them rocks that stand... and above them rocks that sleep! | 5 B rocks that stand?! and who woke them?! | 6 Z they slept, then were raised, then wiped, then a new sea slept on top! | 7 B how long does that take?! my head is spinning! | 8 Z that is what his friend wrote: my head turned... before the abyss of time!"""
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
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Smithsonian"), (2, 2, "Smithsonian"), (4, 4, "Wikipedia"), (8, 8, "Smithsonian")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_boat)), dict(t0=w(1) - .3, f=live(s_wig)), dict(t0=w(2) - .3, f=live(s_pram)), dict(t0=w(3) - .3, f=live(s_seesaw)),
            dict(t0=w(4) - .3, f=live(s_point)), dict(t0=w(5) - .3, f=live(s_nightcaps)), dict(t0=w(6) - .3, f=live(s_four)), dict(t0=w(7) - .3, f=live(s_spin)),
            dict(t0=w(8) - .3, f=live(s_abyss))]


OAK = (.30, .16, .062)


def _wig(F, style=0):
    """A gentleman's wig: rolls at the ears, a tail with a bow. Returns the empty."""
    E = K.empty("wig", (0, 0, 0), F.H if F else None)
    wg = mat("s_wig", (.70, .64, .50), .9, bump=1., bscale=24)
    for i in range(16):
        a = PI * i / 15
        ball(wg, E, (.215 * math.cos(a), .03, .25 + .13 * math.sin(a)), (.080, .19, .075))
    ball(wg, E, (0, .13, .24), (.21, .13, .20))
    for q in (-1, 1):
        for j in range(3 + style):
            cyl(wg, E, (q * .255, .03, .20 - .095 * j), .048, .19, (PI / 2, 0, 0), n=20)
    K.tube("wig", [(0, .24, .12), (0, .29, -.02), (0, .27, -.20)], .055, wg, E, [1.1, 1., .5])
    for q in (-1, 1):
        ball(S0.SHADE(), E, (q * .055, .30, .05), (.055, .02, .035))
    return E


def _gents(s=.82):
    """Three gentlemen: Hutton (green coat), Playfair, Hall."""
    out = []
    for i, k in enumerate(("clerk1", "clerk2", "expert1")):
        F = Z.folk(k, (0, 0, -9), 0, s)
        out.append((F, _wig(F, i % 2)))
    return out


def _boat(s=1.6):
    import lake
    return lake.rowboat((0, 0, 0), 0., s, OAK)


def _sea(a=.12, foam=300, y=(-4, 60), x=(-26, 26), n=(170, 150)):
    return U.Ocean(K.pbr("s_nsea", (.030, .115, .115), .07, coat=1., bump=.25, bscale=5, col2=(.055, .19, .165), cscale=1.4), x=x, y=y, n=n, foam=foam, dirs=((.35, 1, 1.5, 3.2), (.9, .6, 2.6, 3.6), (-.7, .9, 3.7, 4.4)))


def _gulls(n=5, seed=1):
    r = random.Random(seed)
    wm, tm = K.pbr("s_kiv", (.70, .64, .48), .75), K.pbr("s_gul", (.16, .19, .16), .8)
    G_ = []
    for i in range(n):
        E = K.empty("gul", (0, 0, 0))
        ball(wm, E, (0, 0, 0), (.075, .19, .070))
        ball(wm, E, (0, -.19, .045), (.055, .065, .055))
        K.prim("cone", "bek", GOLD(), E, loc=(0, -.28, .04), rot=(PI / 2, 0, 0), radius1=.020, radius2=.002, depth=.09, vertices=12)
        for q in (-1, 1):
            ball(S0.INK(), E, (q * .042, -.225, .065), .011)
        W_ = []
        for q in (-1, 1):
            g = K.empty("guw", (q * .05, 0, .03), E)
            ball(tm, g, (q * .20, .02, 0), (.21, .075, .014))
            h = K.empty("guv", (q * .38, .02, 0), g)
            ball(tm, h, (q * .15, .03, 0), (.17, .050, .010))
            W_.append((q, g, h))
        G_.append((E, W_, r.uniform(0, 6)))

    def put(i, t, loc, yaw, k=1., s=1.):
        E, W_, p = G_[i]
        E.location, E.rotation_euler, E.scale = loc, (0, 0, yaw), (s,) * 3
        f = math.sin(7 * t + p) * k
        for q, g, h in W_:
            g.rotation_euler = (0, -q * (.10 + .55 * f), 0)
            h.rotation_euler = (0, q * (.25 - .55 * math.sin(7 * t + p - .8) * k), 0)
    return put


def _row(F, t, p=0.):
    a = 2.6 * t + p
    F.pose(t + p, look=(.2, .1), wide=.7, brow=.4, yaw=0, nod=.05, tilt=0, lean=.12 * math.sin(a), talk=0, blink=(t + p) % 3.1 - 1., a=(.32, -.48 + .13 * math.cos(a), .74 + .07 * math.sin(a)), b=(-.32, -.48 + .13 * math.cos(a), .74 + .07 * math.sin(a)), bob=0)


def s_boat(S, T):
    """The wave from the last scene runs out as sea: a cold green sea at a cliffy coast; over the crest comes a rowing boat with three gentlemen in silk coats and wigs, one stands at the bow, a hand above his eyes; a gull sits on the oar."""
    P.air("sea43", 1.05)
    oc = _sea(foam=420)
    strata([(3.5, 40), (5, 22), (6.2, 13), (9, 9.5), (17, 8)], -1, 8.5, 16, 31, .4, 2., side=1, rough=.8, step=.9)
    B = _boat(1.75)
    G3 = _gents()
    gl = _gulls(4, 3)
    keylight(1.25, (0, 3.6, 1.2))
    OR = [K.empty("oar", (0, 0, 0)) for _ in range(2)]
    for E in OR:
        cyl(S0.WAL(2), E, (.55, 0, 0), .022, 1.9, (0, PI / 2, 0))
        ball(S0.WAL(2), E, (1.60, 0, 0), (.20, .070, .014))

    def anim(t, lt, u):
        oc.set(t, .26, foam=1.)
        x, y = lerp(-1.9, .55, u), lerp(6.3, 4.1, u)
        oc.ride(B, x, y, -.55, 1., .02)
        bpy.context.view_layer.update()
        for (F, w), q, r_ in zip(G3, (.92, .05, -.72), (.75, 0, 0)):
            F.R.location = B.matrix_world @ Vector((q, 0, .16))
            F.R.rotation_euler = (B.rotation_euler.x, B.rotation_euler.y, (.35, PI / 2 + .55 + PI, PI / 2 + .55 + PI)[(q < .5) + (q < 0)])
        F = G3[0][0]
        F.pose(t, look=(.5, .1), wide=.8, brow=.6, yaw=.15 * math.sin(t), nod=-.05, tilt=0, lean=-.06, talk=0, blink=lt - 1.2, a=(.16, -.36, 1.40), b=(-.30, -.10, .72), bob=0)
        for (F, w), p in zip(G3[1:], (0, .25)):
            _row(F, t, p)
        a = 2.6 * t
        for q, E in zip((-1, 1), OR):
            E.location = B.matrix_world @ Vector((-.15, q * .48, .56))
            E.rotation_euler = (0, .32 + .16 * math.sin(a), -.55 + q * PI / 2 + .35 * math.cos(a) * q)
        bpy.context.view_layer.update()
        gl(0, t, OR[0].matrix_world @ Vector((.75, 0, .10)), .3, .05, 1.)
        for i in range(1, 4):
            gl(i, t, (-2.5 + 2.2 * i + .8 * math.sin(.8 * t + i), 7 + i, 2.6 + .4 * i + .2 * math.sin(1.3 * t + i)), .8, .7, 1.2)
        dolly(u, (-1.5, -.65, .95), (.55, -.85, 1.35), (.2, 5.2, 1.25), (.25, 5., 1.15), 23, (-.09, .08))
        return {}
    return anim


def s_wig(S, T):
    """Beside the boat, in half a barrel, floats Burghi with his nose at gunwale height; a gull seizes the wig of the second gentleman and flies off with it; underneath a head shines like an egg; Burghi catches the wig: it fits."""
    P.air("sea43", 1.05)
    oc = _sea(foam=260)
    B = _boat(1.75)
    G3 = _gents()
    gl = _gulls(3, 5)
    TB = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(0, .02), (.42, .02), (.48, .10), (.53, .52), (.57, .53), (.57, .49), (.52, .10), (0, .08)], S0.WAL(1), TB, n=60)
    for zz, rr in ((.14, .50), (.40, .535)):
        ring(IRON(), TB, (0, 0, zz), rr, .016)
    W = G3[1][1]
    bl = K.pbr("s_bald", (.42, .24, .13), .35, coat=.4, sss=.2)
    HD = ball(bl, G3[1][0].H, (0, .02, .20), (.215, .205, .205))
    b = S0.burghi()
    keylight(1.3, (0, 3, 1.1))

    def anim(t, lt, u):
        oc.set(t, .18, foam=1.)
        oc.ride(B, -.75, 4.2, .15, 1., .02)
        oc.ride(TB, 1.35, 2.85, .3 * math.sin(t), .8, -.05)
        bpy.context.view_layer.update()
        for (F, w), q in zip(G3, (-.85, .05, .95)):
            F.R.location = B.matrix_world @ Vector((q, 0, .16))
            F.R.rotation_euler = (0, .05 * math.sin(1.3 * t), .15)
        k = seg(u, .26, .34)
        for i, (F, w) in enumerate(G3):
            up = (i == 1) * k
            F.pose(t + i, look=(.4 * (i == 0) - .4 * (i == 2), .1 + .8 * up), wide=.7 + .6 * k, brow=.4 + .7 * k, yaw=(.4, 0, -.4)[i] * k, nod=-.1 * up, tilt=.04 * math.sin(2 * t + i), lean=0, talk=0, blink=lt - 1. - .5 * i, a=(.20, -.20, 1.45) if up > .5 else (.26, -.34, .72), b=(-.20, -.20, 1.45) if up > .5 else (-.26, -.34, .72), bob=0)
        bpy.context.view_layer.update()
        h0 = G3[1][0].H.matrix_world.copy()
        g0 = h0.translation + Vector((0, 0, .52))
        g = Vector((-2.8, 5.5, 3.2)).lerp(g0, ease(seg(u, 0, .26)))
        f2 = seg(u, .30, .62)
        c1 = Vector((1.35, 2.75, 2.15))
        if u > .30:
            g = g0.lerp(c1, ease(f2)) + Vector((0, 0, .5 * math.sin(PI * f2)))
        if u > .62:
            g = c1.lerp(Vector((4.5, 5, 3.5)), ease(seg(u, .62, .95)))
        gl(0, t, g, 1.1 if u < .3 else .9, 1., 1.5)
        for i in (1, 2):
            gl(i, t, (-3 + 3 * i + .8 * math.sin(.8 * t + i), 8 + i, 2.6 + .2 * math.sin(1.3 * t + i)), .8, .7, 1.2)
        W.parent = None
        s = G3[1][0].R.scale.z
        zz = TB.location.z
        top = Vector((1.35, 2.83, zz + 1.42))
        if u < .30:
            W.location, W.rotation_euler = h0.translation, h0.to_euler()
        elif u < .62:
            W.location, W.rotation_euler = g + Vector((0, 0, -.45)), (0, .25 * math.sin(9 * t), .3)
        else:
            f = seg(u, .62, .72)
            W.location, W.rotation_euler = (c1 + Vector((0, 0, -.45))).lerp(top - Vector((0, 0, .18)), f * f), (0, .10 * math.sin(4 * t), -.25)
        W.scale = (s * (1 + .15 * seg(u, .62, .72)),) * 3
        dn = seg(u, .70, .76)
        bu(T, t, lt, b, 1.35, 2.85, lerp(.75, -.25, dn), z=zz + .10, look=(-.6 + .6 * dn, .5 - .4 * dn), wide=1.1, brow=.9, tilt=.10 * math.sin(3 * t) * dn, arms=(1.4 + .8 * dn, 1.4 + .8 * dn), blink=lt - 1.)
        dolly(u, (-1.4, -.65, 1.25), (.75, -.60, 1.35), (-.1, 4., 1.25), (.35, 3.8, 1.25), 24, (-.07, .06))
        return {}
    return anim


def _pram(par=None):
    E = K.empty("prm", (0, 0, 0), par)
    n, k = 40, 12
    le = K.pbr("s_lgr", (.030, .14, .085), .35, bump=.4, bscale=18, coat=.5)
    K.mesh("prm", [((.52 * f ** .5 + .02) * math.cos(a), (.30 * f ** .5 + .02) * math.sin(a), .42 + .34 * f) for f in np.linspace(0, 1, k) for a in np.linspace(0, 2 * PI, n)], OK.grid(n, k), le, E).modifiers.new("s", "SOLIDIFY").thickness = .02
    K.mesh("prh", [(.10 + (.46 * math.sin(p)) * math.cos(a), .32 * math.sin(a), .76 + .46 * math.cos(p) * math.cos(a) * 0 + .46 * math.cos(p)) for p in np.linspace(.0, PI / 2, 10) for a in np.linspace(-PI / 2, PI / 2, 24)], OK.grid(24, 10), le, E).modifiers.new("s", "SOLIDIFY").thickness = .02
    W_ = []
    for x in (-.32, .32):
        for y in (-.27, .27):
            g = K.empty("prw", (x, y, .20), E)
            ring(O.BRASS(), g, (0, 0, 0), .19, .014, (PI / 2, 0, 0))
            for i in range(6):
                cyl(O.BRASS(), g, (0, 0, 0), .005, .37, (0, PI * i / 6, 0), n=8)
            W_.append(g)
    K.tube("prm", [(-.48, 0, .72), (-.75, 0, .98), (-.80, 0, 1.0)], .016, O.BRASS(), E)
    cyl(S0.WAL(1), E, (-.80, 0, 1.0), .022, .42, (PI / 2, 0, 0))
    return E, W_


def _earthbaby(par=None, s=.30):
    """The earth as a baby: a globe with big eyes and a bonnet. Returns (E, eyes)."""
    E = K.empty("eab", (0, 0, 0), par)
    n, k = 80, 40
    v = []
    for j in range(k):
        la = -PI / 2 + PI * j / (k - 1)
        for i in range(n):
            lo = 2 * PI * i / n
            h = math.sin(2.2 * lo + 1.3 * math.sin(2 * la)) + .7 * math.sin(3.1 * lo * 1 + 2.4 * la) * 0 + .6 * math.sin(4 * la + lo)
            q = 1 + .030 * max(0, min(1, 3 * h)) - .03 * (h < 0)
            v.append((q * math.cos(la) * math.sin(lo), -q * math.cos(la) * math.cos(lo), q * math.sin(la)))
    K.mesh("eab", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], K.pbr("s_eag", (.10, .22, .070), .8, bump=.8, bscale=6, col2=(.42, .30, .11), cscale=2.), E)
    ball(K.pbr("s_sea", (.020, .10, .080), .18, coat=1., bump=.2, bscale=6), E, (0, 0, 0), .985)
    Y = S0.Eyes(E, (0, -.97, .12), 3.0, gap=.11, brow=S0.INK())
    bn = S0.CREAM()
    K.mesh("bon", [(1.10 * math.sin(p) * math.cos(a), 1.10 * math.sin(p) * math.sin(a) + .25, 1.10 * math.cos(p) + .02) for p in np.linspace(0, 1.45, 14) for a in np.linspace(-.35, PI + .35, 40)], OK.grid(40, 14), bn, E).modifiers.new("s", "SOLIDIFY").thickness = .04
    for i in range(15):
        a = PI * i / 14
        ball(bn, E, (1.12 * math.cos(a), -.42, 1.12 * math.sin(a) * .95 + .02), .15)
    E.scale = (s,) * 3
    return E, Y


def s_pram(S, T):
    """A park with clipped trees: a lady in a big hat pushes a pram; in it lies the whole earth with a bonnet and a dummy; on the pram a label with a small number: 6000; Ziad bends over it, and the earth winks."""
    P.air("day43", 1.2)
    K.mesh("lwn", [(x, y, .10 * math.sin(.5 * x) * math.cos(.4 * y) - .10) for y in np.linspace(-3, 60, 40) for x in np.linspace(-32, 32, 50)], OK.grid(50, 40), K.pbr("s_lwn", (.095, .17, .050), .95, bump=1., bscale=30, col2=(.17, .23, .07), cscale=1.), None)
    for i in range(16):
        hb(ROCK((3, 1, 0)[i % 3]), None, (-6 + .82 * i, 3.4 + .08 * math.sin(3 * i), -.02), (.38, .75, .04), (0, 0, .05 * math.sin(5 * i)), bevel=.03)
    r = random.Random(5)
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    for i in range(18):
        x, y = -14 + 1.7 * i, 7.5 + 1.2 * math.sin(2 * i) + 3 * (i % 2)
        cyl(S0.WAL(1), None, (x, y, .5), .09, 1.1)
        for j in range(3):
            ball(gr, None, (x, y, 1.15 + .62 * j), (.62 - .15 * j,) * 3)
    F = Z.folk("lady", (0, 0, 0), 0, 1.)
    PR, W_ = _pram()
    EB, Y = _earthbaby(PR, .27)
    EB.location = (.0, 0, .90)
    PC = ring(GOLD(), PR, (-.10, -.27, .80), .05, .012, (PI / 2 - .4, 0, 0))
    del PC
    hb(S0.CREAM(), PR, (.02, -.335, .60), (.21, .010, .085), (-.25, 0, 0), bevel=.006)
    U.number("6000", .135, S0.INK(), PR, (.02, -.352, .560), (PI / 2 - .25, 0, 0), .003)
    z = S0.ziad()
    keylight(1.4, (0, 3, 1.1))

    def anim(t, lt, u):
        x = lerp(-1.0, .45, u)
        PR.location = (x, 3.05, .02)
        for g in W_:
            g.rotation_euler = (0, 6 * x, 0)
        EB.rotation_euler = (-.12, .12 * math.sin(2 * t), .25 * math.sin(1.1 * t))
        Y.put((.4 * math.sin(1.6 * t), .2), 1., lt - .9, .8)
        F.R.location, F.R.rotation_euler = (x - 1.18, 3.10, .02 + .03 * abs(math.sin(4 * t))), (0, 0, PI / 2 - .35)
        F.pose(t, look=(.2, .1), wide=.7, brow=.5, yaw=-.35, nod=.05, tilt=.06 * math.sin(4 * t), lean=.05, talk=0, blink=lt - 1.3, a=(.18, -.46, .92), b=(-.18, -.46, .92), bob=.02)
        z.location = (1.42, 3.35, 0)
        zi(T, t, z, (.24, -.28, 1.05, .1, .1), (-.40, -.36, 1.28, -.3, .3), 1, yaw=-.55, pitch=.18, lean=.12, brows=.7, blink=lt - .8)
        dolly(u, (.9, -.10, 1.40), (-.25, -.35, 1.30), (.0, 3.2, .92), (.20, 3.2, .92), 26, (.05, -.05))
        return {}
    return anim


def s_seesaw(S, T):
    """Of the same age: Burghi, a bonnet on, and the earth sit on a seesaw; first he is up; then the earth remembers what it really weighs, and Burghi flies out of the picture."""
    P.air("day43", 1.2)
    K.mesh("lwn", [(x, y, .10 * math.sin(.5 * x) * math.cos(.4 * y) - .10) for y in np.linspace(-3, 60, 40) for x in np.linspace(-32, 32, 50)], OK.grid(50, 40), K.pbr("s_lwn", (.095, .17, .050), .95, bump=1., bscale=30, col2=(.17, .23, .07), cscale=1.), None)
    r = random.Random(7)
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    for i in range(20):
        x, y = r.uniform(-16, 16), r.uniform(8, 18)
        cyl(S0.WAL(1), None, (x, y, .5), .09, 1.1)
        ball(gr, None, (x, y, 1.6), (.8, .8, .9))
    K.prim("cone", "piv", S0.TOM(), None, loc=(0, 3.4, .24), radius1=.36, radius2=.05, depth=.50, vertices=4)
    PL = K.empty("plk", (0, 3.4, .52))
    hb(K.pbr("s_yel", (.62, .36, .045), .4, coat=1.), PL, (0, 0, 0), (1.75, .17, .035), bevel=.015)
    for q in (-1, 1):
        K.tube("plk", [(q * 1.05, -.12, .03), (q * 1.05, -.12, .30), (q * 1.05, .12, .30), (q * 1.05, .12, .03)], .018, O.BRASS(), PL)
    EB, Y = _earthbaby(None, .46)
    b = S0.burghi()
    BN = K.empty("bnn", (0, 0, 0))
    bn = S0.CREAM()
    K.mesh("bon", [(.33 * math.sin(p) * math.cos(a), .30 * math.sin(p) * math.sin(a) + .05, .31 * math.cos(p)) for p in np.linspace(0, 1.45, 12) for a in np.linspace(-.35, PI + .35, 36)], OK.grid(36, 12), bn, BN).modifiers.new("s", "SOLIDIFY").thickness = .012
    for i in range(13):
        a = PI * i / 12
        ball(bn, BN, (.33 * math.cos(a), -.08, .31 * math.sin(a)), .05)
    PF = [ball(frost.PUFF(.25), None, (0, 0, -9), .1) for _ in range(12)]
    keylight(1.4, (0, 3, 1.1))

    def anim(t, lt, u):
        h = .70
        a = .20 * math.sin(3.2 * lt) if u < h else lerp(.20 * math.sin(3.2 * lt), .27, seg(u, h, h + .04))
        PL.rotation_euler = (0, a, 0)
        ex, ez = 1.42 * math.cos(a), .52 - 1.42 * math.sin(a)
        EB.location = (ex, 3.35, ez + .48)
        EB.rotation_euler = (0, a, -.35 + .05 * math.sin(3 * t))
        Y.put((-.7, .1 + .7 * seg(u, h, h + .1)), 1. + .3 * seg(u, h, h + .05), lt - .9, .9)
        f = seg(u, h + .02, 1.)
        bx, bz = -1.42 * math.cos(a), .52 + 1.42 * math.sin(a) + 3.6 * f - .8 * f * f
        bx += .7 * f
        tl = 2.6 * f
        bu(T, t, lt, b, bx, 3.35, .35, z=bz, look=(.6, -.3 * seg(u, h, h + .1)), wide=1.1 + .3 * seg(u, h, h + .05), brow=1., tilt=tl, arms=(1.4 + 1.2 * f, 1.4 + 1.2 * f), blink=lt - 1.)
        BN.location = (bx + .02 + 1.15 * math.sin(tl), 3.33, bz + 1.17 * math.cos(tl))
        BN.rotation_euler = (0, tl, .35)
        for i, o in enumerate(PF):
            g = seg(u, h + .03, h + .24)
            w = 2 * PI * i / 12
            o.location = (1.42 + (.4 + .8 * g) * math.cos(w), 3.35 + .5 * (.4 + .8 * g) * math.sin(w), .10 + .15 * g) if 0 < g < 1 else (0, 0, -9)
            o.scale = (.20 * math.sin(PI * g) + .001,) * 3
        dolly(u, (-1.0, -.85, 1.10), (.35, -1.05, 1.35), (0, 3.4, 1.10), (0, 3.4, lerp(1.10, 1.45, seg(u, .7, 1))), 24, (-.05, .05))
        return {}
    return anim


def _point(y=8.5, seed=4):
    """Siccar Point: grey slabs that stand like books on a shelf; across their heads lie red layers, a little aslant."""
    r = random.Random(seed)
    gy = [K.pbr("s_gw%d" % i, c, .85, bump=1., bscale=6, col2=tuple(1.5 * q for q in c), cscale=2.) for i, c in enumerate(((.085, .095, .075), (.13, .135, .10), (.062, .070, .060)))]
    x = -4.2
    while x < 6.5:
        w = r.uniform(.10, .30)
        h = 2.1 + .30 * math.sin(.9 * x) + r.uniform(-.25, .25)
        hb(gy[r.randrange(3)], None, (x + w, y + r.uniform(-.35, .25), h / 2 - .5), (w * .93, .9, h / 2 + .5), (0, .06 + r.uniform(-.015, .015), 0), bevel=.03)
        x += 2 * w
    rd = [K.pbr("s_rs%d" % i, c, .85, bump=1., bscale=6, col2=tuple(1.35 * q for q in c), cscale=2.) for i, c in enumerate(((.30, .085, .040), (.38, .13, .055), (.24, .062, .032)))]
    zz = 2.15
    for j in range(7):
        h = r.uniform(.20, .34)
        a, c = np.meshgrid(np.linspace(-4.4 + .25 * j + r.uniform(-.1, .1), 6.6, 40), np.array([0, 1, 2, 3]))
        e = .10 * np.sin(2.3 * a + 2 * j) + .06 * np.sin(5.1 * a + j)
        yy = np.where((c == 1) | (c == 2), y - .75 + .10 * (j % 2) + e, y + 1.6)
        z_ = zz + .055 * a + np.where((c == 2) | (c == 3), h * .96, 0)
        K.mesh("red", np.stack([a, yy, z_], -1).reshape(-1, 3), OK.grid(40, 4), rd[j % 3], None, smooth=False).modifiers.new("b", "BEVEL").width = .02
        for xx, col in ((a[0, 0], 0),):
            K.mesh("ree", [(a[q, col], yy[q, col], z_[q, col]) for q in range(4)], [(0, 1, 2, 3)], rd[j % 3], None)
        zz += h
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    for i in range(60):
        xx = r.uniform(-2.4, 6.4)
        ball(gr, None, (xx, y + r.uniform(-.4, 1.2), zz + .055 * xx), (r.uniform(.2, .45), .3, .12))


def s_point(S, T):
    """The boat turns round the last rock, and there it is: below, grey slabs, upright, like books on a shelf; above, red layers, laid down flat; the waves beat against the standing ones; Hutton spreads his arms, the wigs of his friends stand on end."""
    P.air("sea43", 1.15)
    oc = _sea(foam=520, y=(-4, 9), x=(-14, 14), n=(180, 110))
    _point(8.6)
    B = _boat(1.6)
    G3 = _gents(.76)
    gl = _gulls(4, 9)
    r = random.Random(4)
    fo = mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16)
    SP = [(ball(fo, None, (0, 0, -9), r.uniform(.02, .06)), r.random(), r.uniform(-4, 6), r.uniform(.6, 1.5)) for _ in range(90)]
    keylight(1.25, (0, 4., 1.2))

    def anim(t, lt, u):
        oc.set(t, .18, foam=1.)
        oc.ride(B, lerp(-1.9, -.9, u), lerp(4.5, 5.0, u), .55, 1., .02)
        bpy.context.view_layer.update()
        for i, ((F, w), q) in enumerate(zip(G3, (.85, .0, -.75))):
            F.R.location = B.matrix_world @ Vector((q, 0, .15))
            F.R.rotation_euler = (0, .05 * math.sin(1.3 * t), (-.4, 2.5, 2.2)[i])
            k = seg(u, .25, .45)
            F.pose(t + i, look=(0, .3), wide=1.2, brow=.9, yaw=(.2 * math.sin(t), .3, -.2)[i], nod=-.15 * k * (i > 0), tilt=.05 * math.sin(2 * t + i), lean=0, talk=0, blink=lt - 1. - .5 * i, a=(.62, -.10, 1.25) if i == 0 else (.26, -.34, .72), b=(-.62, .05, 1.30 + .05 * math.sin(3 * t)) if i == 0 else (-.26, -.34, .72), bob=0)
            if i:
                w.location.z = .10 * k + .02 * math.sin(12 * t) * k
                w.scale = (1, 1, 1 + .35 * k)
        for o, p, x, v in SP:
            f = (p + .75 * lt) % 1
            o.location = (x + .2 * math.sin(9 * p), 7.55 - .25 * f, .10 + 2.4 * v * f - 2.7 * v * f * f)
        for i in range(4):
            gl(i, t, (-4 + 2.6 * i + .8 * math.sin(.8 * t + i), 7.6, 4.6 + .3 * math.sin(1.3 * t + i)), .8 - 1.6 * (i % 2), .7, 1.1)
        dolly(u, (-1.6, -.3, 1.05), (.85, -.15, 1.65), (.1, 8, 1.75), (.1, 8, 1.85), 22, (-.06, .05))
        return {}
    return anim


def s_nightcaps(S, T):
    """A dormitory of rocks: the red ones lie in a bunk bed in striped blankets and snore; the grey ones stand in a row like soldiers with eyes wide open and nightcaps on; Burghi with an alarm clock feels guilty."""
    P.air("lib43", .85)
    S0.flags((14, 11), 3.6)
    strata([(-9, -1), (-4.6, 3), (-3.8, 5.6), (0, 6.0), (3.8, 5.6), (4.6, 3), (9, -1)], 0, 4.6, 14, 35, .12, .20, rough=.06)
    for q in (-1, 1):
        S0.lamp(2.2 * q, 3.6, 2.8, 34, 1., 3.)
    r = random.Random(4)
    gy = [K.pbr("s_gw%d" % i, c, .85, bump=1., bscale=6, col2=tuple(1.5 * q for q in c), cscale=2.) for i, c in enumerate(((.11, .125, .095), (.17, .175, .13), (.085, .095, .080)))]
    ST = []
    for i in range(5):
        E = K.empty("std", (-2.05 + .56 * i, 4.15, 0))
        h = .92 + .16 * math.sin(2.3 * i)
        hb(gy[i % 3], E, (0, 0, h), (.20, .16, h), bevel=.05)
        Y = S0.Eyes(E, (0, -.18, 1.55 * h), .85, gap=.095, brow=S0.INK())
        c = K.pbr("s_yel", (.62, .36, .045), .6) if i % 2 else K.pbr("s_grc", (.035, .20, .11), .6)
        CP = K.empty("ncp", (0, 0, 2 * h), E)
        K.tube("ncp", [(0, 0, -.03), (0, 0, .10), (.06, 0, .24), (.20, 0, .28), (.31, 0, .16)], .185, c, CP, [1.05, .95, .62, .34, .10])
        ring(K.pbr("s_tea3", (.020, .15, .14), .7), CP, (0, 0, -.02), .185, .022)
        ball(K.pbr("s_tea3", (.020, .15, .14), .7), CP, (.33, 0, .11), .055)
        ST.append((E, Y, CP, i))
    BD = []
    for q in (-1, 1):
        for y in (3.55, 4.75):
            cyl(S0.WAL(0), None, (1.62 + q * 1.0, y, 1.05), .045, 2.1)
    rd = [K.pbr("s_rs%d" % i, c, .85, bump=1., bscale=6, col2=tuple(1.35 * q for q in c), cscale=2.) for i, c in enumerate(((.30, .085, .040), (.38, .13, .055), (.24, .062, .032)))]
    for j in range(3):
        zz = .30 + .68 * j
        hb(S0.WAL(1), None, (1.62, 4.15, zz), (1.02, .60, .035), bevel=.01)
        E = K.empty("slp", (1.62, 4.10, zz + .06), None)
        hb(rd[j], E, (0, 0, .10), (.86, .40, .10), bevel=.05)
        bl = K.empty("blk", (.22, 0, .0), E)
        for i in range(8):
            hb(S0.CREAM() if i % 2 else K.pbr("s_grc", (.035, .20, .11), .6), bl, (-.36 + .115 * i, 0, .13), (.057, .44, .13), bevel=.03)
        hb(S0.CREAM(), E, (-.72, 0, .06), (.18, .36, .06), bevel=.05)
        LI = []
        for q in (-1, 1):
            o = K.tube("lid", [(-.52 + q * .10 - .055, -.405, .13), (-.52 + q * .10, -.415, .105), (-.52 + q * .10 + .055, -.405, .13)], .012, S0.INK(), E)
            LI.append(o)
        BD.append((E, bl, j))
    ZZ = [(K.tube("zzz", [(-.06, 0, .07), (.06, 0, .07), (-.06, 0, -.07), (.06, 0, -.07)], .012, S0.CREAM(), None), i / 5, i % 3) for i in range(5)]
    b = S0.burghi()
    CK = K.empty("clk", (0, 0, 0))
    cyl(O.BRASS(), CK, (0, 0, 0), .12, .08, (PI / 2, 0, 0))
    cyl(S0.CREAM(), CK, (0, -.042, 0), .10, .01, (PI / 2, 0, 0))
    hb(S0.INK(), CK, (0, -.050, .03), (.006, .003, .035), bevel=0)
    hb(S0.INK(), CK, (.025, -.050, 0), (.028, .003, .006), bevel=0)
    for q in (-1, 1):
        ball(O.BRASS(), CK, (q * .075, 0, .125), .045)
    keylight(1.15, (0, 3, 1.1))

    def anim(t, lt, u):
        for E, Y, CP, i in ST:
            j = max(0, math.sin(5 * t + i)) * .03 * (u < .5)
            E.location.z = j
            E.rotation_euler = (0, .03 * math.sin(2 * t + 1.3 * i), 0)
            Y.put((.8 * math.sin(1.5 * t + .5 * i), .1), 1.2, lt - .5 - .35 * i, .7)
            CP.rotation_euler = (0, .06 * math.sin(3 * t + i), 0)
        for E, bl, j in BD:
            bl.scale = (1, 1, 1 + .22 * math.sin(2.0 * t + 1.2 * j))
        for o, p, j in ZZ:
            f = (p + .30 * lt) % 1
            o.location = (1.0 + .35 * f + .1 * math.sin(6 * f), 3.5, .62 + .68 * j + .65 * f)
            o.scale = (.6 + 1.1 * f,) * 3
            if f > .92:
                o.scale = (.0001,) * 3
        rg = 1 - seg(u, .40, .46)
        hd = ease(seg(u, .46, .60))
        bu(T, t, lt, b, .30, 2.65, lerp(-.35, .35, hd), look=(lerp(-.6, .1, hd), .1 - .5 * hd), wide=1.1, brow=1., tilt=.05 - .10 * hd, arms=(lerp(1.0, .5, hd), lerp(2.0, .7, hd)), blink=lt - 1.)
        CK.location = (lerp(.64, .52, hd) + .012 * math.sin(70 * lt) * rg, lerp(2.40, 2.75, hd), lerp(1.12, .60, hd))
        CK.rotation_euler = (0, .15 * math.sin(60 * lt) * rg, 0)
        dolly(u, (-1.1, -.65, 1.50), (.65, -.75, 1.35), (-.15, 3.8, 1.08), (.10, 3.8, 1.05), 23, (-.06, .05))
        return {}
    return anim


def s_four(S, T):
    """A little theatre on the walnut table, four turns of a crank: the layers lie; they fold together and stand up; a plane goes over their heads; water, and new layers lie down on them; Ziad turns the crank."""
    S0.library(1.0)
    hb(S0.WAL(0), None, (.25, 2.75, .70), (1.75, .62, .05), bevel=.02)
    hb(ROCK(3), None, (.25, 2.85, .33), (1.6, .5, .32), bevel=.03)
    X0, Y0, Z0 = .35, 2.72, .76
    hb(GOLD(), None, (X0, Y0 + .44, Z0 + .02), (1.30, .02, .02), bevel=.004)
    n, m = 90, 7
    gy = [K.pbr("s_gw%d" % i, c, .85, bump=1., bscale=6, col2=tuple(1.5 * q for q in c), cscale=2.) for i, c in enumerate(((.11, .125, .095), (.19, .195, .145), (.075, .085, .070)))]
    LA = [K.mesh("fla", np.zeros((n * 4, 3)), OK.grid(n, 4), gy[j % 3], None, smooth=False) for j in range(m)]
    EN = [K.mesh("fle", np.zeros((8, 3)), [(0, 1, 2, 3), (7, 6, 5, 4)], gy[j % 3], None) for j in range(m)]
    NW = [hb(K.pbr("s_rs%d" % i, c, .85, bump=1., bscale=6, col2=tuple(1.35 * q for q in c), cscale=2.), None, (0, 0, -9), (1.2, .38, .04), bevel=.008) for i, c in enumerate(((.30, .085, .040), (.38, .13, .055), (.24, .062, .032), (.40, .15, .06)))]
    PLN = K.empty("pln", (0, 0, -9))
    hb(S0.WAL(1), PLN, (0, 0, .07), (.26, .40, .06), bevel=.02)
    hb(K.pbr("s_stl", (.55, .56, .46), .15, metal=.9), PLN, (-.05, 0, .16), (.012, .30, .12), (0, .6, 0), bevel=.003)
    ball(O.BRASS(), PLN, (.17, 0, .17), .05)
    WT = hb(K.pbr("s_wtk", (.05, .26, .24), .03, coat=1., alpha=.30), None, (0, 0, -9), (1.24, .41, .1), bevel=0)
    WT.visible_shadow = False
    CR = [(ball(gy[i % 3], None, (0, 0, -9), .014), i / 40, (i * 37 % 40) / 40) for i in range(40)]
    CK = K.empty("crk", (X0 - 1.52, Y0 - .10, Z0 + .22))
    cyl(O.BRASS(), CK, (0, 0, 0), .10, .05, (PI / 2, 0, 0))
    hb(O.BRASS(), CK, (.10, -.04, 0), (.12, .012, .018), bevel=.005)
    cyl(S0.WAL(1), CK, (.20, -.10, 0), .025, .12, (PI / 2, 0, 0))
    z = S0.ziad()
    keylight(1.25, (0, 2.6, 1.2))

    def anim(t, lt, u):
        fo = ease(seg(u, .24, .46))
        cut = seg(u, .50, .66)
        wa = ease(seg(u, .68, .76))
        s = np.linspace(-1, 1, n)
        th = .055
        amp = .27 * fo
        W_ = 1.2
        xs = W_ * s * (1 - .0 * fo)
        ph = 3.0 * PI * s
        # tight folds: steep limbs that look like standing slabs
        cl = np.sin(ph) + .16 * np.sin(3 * ph)
        base = amp * cl
        dxd = np.gradient(base, xs)
        L_ = np.sqrt(1 + dxd ** 2)
        cx = lerp(-1.5, 1.5, cut)
        top = Z0 + .30 + .015 * np.sin(9 * xs)
        lim = np.where(xs < cx - .05, top, 9.) if cut > 0 else np.full(n, 9.)
        for j in range(m):
            q0, q1 = (j * th) * L_ ** .62, ((j + .97) * th) * L_ ** .62
            z0 = np.maximum(Z0, np.minimum(lim, Z0 + base + q0 - .10 * fo))
            z1 = np.maximum(Z0, np.minimum(lim, Z0 + base + q1 - .10 * fo))
            y0, y1 = np.full(n, Y0 - .38), np.full(n, Y0 + .38)
            A.put(LA[j], np.stack([np.stack([xs, y1, z0], -1), np.stack([xs, y0, z0], -1), np.stack([xs, y0, z1], -1), np.stack([xs, y1, z1], -1)], 0).reshape(-1, 3) + (X0, 0, 0))
            A.put(EN[j], np.array([(X0 + xs[i], y, zz) for i in (0, -1) for y, zz in ((y1[0], z0[i]), (y0[0], z0[i]), (y0[0], z1[i]), (y1[0], z1[i]))]))
        PLN.location = (X0 + cx + .1, Y0, Z0 + .30) if 0 < cut < 1 else (0, 0, -9)
        for o, p, q in CR:
            f = (p + 2.2 * lt) % 1
            o.location = (X0 + cx - .1 - .5 * f, Y0 - .3 + .5 * q - .3 * f, Z0 + .42 + .7 * f - 1.7 * f * f) if .02 < cut < 1 else (0, 0, -9)
        zz = Z0 + .30
        for i, o in enumerate(NW):
            k = seg(u, .74 + .055 * i, .80 + .055 * i)
            h = .085 * k
            o.scale.z = max(.0001, h / 2)
            o.location = (X0, Y0, zz + h / 2) if k > 0 else (0, 0, -9)
            zz += h
        WT.location, WT.scale.z = (X0, Y0, Z0 + .40 * wa), max(.0001, .40 * wa)
        if wa <= 0:
            WT.location.z = -9
        an = 2.4 * lt
        CK.rotation_euler = (0, an, 0)
        z.location = (-1.62, 3.20, 0)
        h = Vector((X0 - 1.52 + .20 * math.cos(an), Y0 - .20, Z0 + .22 - .20 * math.sin(an)))
        zi(T, t, z, (.42 + .10 * math.cos(an), -.50, h.z + .05, .2, .2), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.50, pitch=.14, brows=.6, blink=lt - .8)
        dolly(u, (.85, .10, 1.55), (-.30, -.05, 1.35), (.10, 2.9, 1.02), (.12, 2.9, 1.05), 27, (.05, -.05))
        return {}
    return anim


def s_spin(S, T):
    """Burghi's head turns on its spring, once, twice, five times, faster, like a top; the wig he has on flies in a ring round him; the boat turns with him, and the gentlemen hold on to each other."""
    P.air("sea43", 1.1)
    oc = _sea(foam=360)
    B = _boat(1.75)
    G3 = _gents()
    b = S0.burghi()
    HB = [o for o in b.children_recursive]
    W = _wig(None)
    r = random.Random(4)
    fo = mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16)
    FO = [(ball(fo, None, (0, 0, -9), r.uniform(.02, .05)), 2 * PI * i / 80, r.uniform(1.2, 1.9)) for i in range(80)]
    ST_ = [(K.prim("cone", "sta", glow("s_sta", (1, .66, .20), 2.5), None, radius1=.05, radius2=.05, depth=.012, vertices=5), 2 * PI * i / 6) for i in range(6)]
    del HB
    keylight(1.3, (0, 3.2, 1.2))

    def anim(t, lt, u):
        oc.set(t, .13, foam=1.)
        a = 6.5 * lt * (.35 + .65 * u)
        oc.ride(B, 0, 3.7, .35 * a, 1., .02)
        bpy.context.view_layer.update()
        for i, ((F, w), q) in enumerate(zip(G3[:2], (.95, -.95))):
            F.R.location = B.matrix_world @ Vector((q, 0, .16))
            F.R.rotation_euler = (0, .10 * math.sin(3 * t + i), .35 * a + (-PI / 2, PI / 2)[i])
            F.pose(t + i, look=(.8 * math.sin(4 * t), .3), wide=1.2, brow=1., yaw=0, nod=0, tilt=.14 * math.sin(4 * t + i), lean=0, talk=0, blink=9, a=(.42, -.42, 1.02), b=(-.42, -.42, 1.02), bob=0)
        G3[2][0].R.location = (0, 0, -9)
        zz = B.location.z + .16
        bu(T, t, lt, b, 0, 3.7, -a, z=zz, look=(.7 * math.sin(9 * t), .7 * math.cos(9 * t)), wide=1.35, brow=1.1, tilt=.16 * math.sin(6 * t), arms=(1.5, 1.5), blink=9)
        k = seg(u, .25, .45)
        w_ = 1.6 * a
        R_ = .95 * ease(k)
        W.location = (R_ * math.sin(w_), 3.7 - R_ * math.cos(w_), zz + 1.20 + .25 * k)
        W.rotation_euler = (.3 * k, .3 * k, w_)
        W.scale = (.95,) * 3
        for o, p in ST_:
            q = p - 5 * t
            o.location = (.42 * math.sin(q), 3.7 - .42 * math.cos(q), zz + 1.66 + .04 * math.sin(3 * q))
            o.rotation_euler = (PI / 2, 0, q)
            o.scale = (max(.001, k),) * 3
        for o, p, R2 in FO:
            q = p + 1.0 * a * .35
            o.location = (R2 * 1.1 * math.cos(q), 3.7 + R2 * math.sin(q), oc.at(R2 * math.cos(q), 3.7 + R2 * math.sin(q)) + .02)
        dolly(u, (-.9, -.45, 1.55), (.75, -.65, 1.95), (0, 3.8, 1.10), (0, 3.8, 1.08), 25, (-.10, .12))
        return {}
    return anim


def s_abyss(S, T):
    """The sea has a hole: the boat hangs with its bow over the edge of a round shaft that goes down through all the layers of the earth; pendulums swing in it, one below the other, slower and slower; at the bottom a tiny light; the friend holds his wig and looks down; Ziad holds him by the coat."""
    P.air("lib43", .85)
    n, m = 96, 44
    r = random.Random(4)
    z = -.05
    R0 = 2.6
    for j in range(m):
        h = .20 + .035 * j * r.uniform(.8, 1.2)
        q = R0 * (1 + .03 * r.uniform(-1, 1))
        a = np.linspace(0, 2 * PI, n)
        pr = [(q, z), (q - .06, z - .03), (q - .06, z - h + .03), (q, z - h)]
        K.mesh("sha", [(rr * (1 + .012 * math.sin(7 * b_ + j)) * math.cos(b_), 5.4 + rr * (1 + .012 * math.sin(7 * b_ + j)) * math.sin(b_), zz) for rr, zz in pr for b_ in a], OK.grid(n, 4), ROCK(r.randrange(8)) if j < 30 else SCHIST(j), None)
        z -= h
    bot = z
    ball(glow("s_btm", (1, .55, .16), 5.), None, (0, 5.4, bot), (1.2, 1.2, .1))
    for j in range(7):
        q = K.light("POINT", (0, 5.4, -1.5 - 3.6 * j), 90 + 60 * j, (1, .70, .36), .5)
        q.visible_glossy = False
    # the sea round the shaft pours over its lip
    a = np.linspace(0, 2 * PI, 140)
    wm = K.pbr("s_nsea", (.030, .115, .115), .07, coat=1., bump=.25, bscale=5, col2=(.055, .19, .165), cscale=1.4)
    SE = K.mesh("sea", np.zeros((140 * 26, 3)), OK.grid(140, 26), wm, None)
    fo = mat("s_foa", (.72, .74, .56), .9, bump=1., bscale=16)
    FO = [(ball(fo, None, (0, 0, -9), r.uniform(.02, .05)), r.uniform(0, 2 * PI), r.random()) for _ in range(150)]
    PN = []
    for j in range(6):
        E = K.empty("pen", (.9 * math.cos(2.4 * j), 5.4 + .7 * math.sin(2.4 * j), -.6 - 3.2 * j))
        L_ = 1.6 + .5 * j
        cyl(O.BRASS(), E, (0, 0, -L_ / 2), .018, L_)
        cyl(GOLD(), E, (0, 0, -L_), .26 + .03 * j, .06, (PI / 2, 0, 0))
        PN.append((E, j))
    B = _boat(1.6)
    F = Z.folk("clerk2", (0, 0, -9), 0, .86)
    W = _wig(F)
    z_ = S0.ziad()
    keylight(1.2, (0, 3, 1.2))
    f_ = np.linspace(0, 1, 26)

    def anim(t, lt, u):
        aa, ff = np.meshgrid(a, f_)
        R_ = np.where(ff < .3, R0 - .02 + .25 * (ff / .3), R0 + .23 + 26 * ((ff - .3) / .7) ** 2)
        zz = np.where(ff < .3, -1.4 * (1 - ff / .3) ** 2, 0) + .05 * np.sin(5 * aa - 3 * t + 3 * ff) * np.minimum(1, 4 * ff)
        A.put(SE, np.stack([R_ * np.cos(aa), 5.4 + R_ * np.sin(aa), zz], -1).reshape(-1, 3))
        for o, p, q in FO:
            g = (q + .5 * lt) % 1
            R2 = R0 + .28 - .30 * min(1, 3 * g)
            o.location = (R2 * math.cos(p), 5.4 + R2 * math.sin(p), .05 - 2.6 * max(0, g - .3) ** 2)
        for E, j in PN:
            E.rotation_euler = (0, .55 * math.sin(2.6 / (1 + .35 * j) * t + j), .5 * j)
        rk = .05 * math.sin(1.7 * t)
        B.location, B.rotation_euler = (-.10, 2.55, .06), (0, .14 + rk, PI / 2 - .12)
        bpy.context.view_layer.update()
        F.R.location = B.matrix_world @ Vector((.55, 0, .16))
        F.R.rotation_euler = (-.12, 0, PI - .35)
        F.pose(t, look=(0, -.8), wide=1.3, brow=1.1, yaw=.25, nod=.55, tilt=.10 * math.sin(2 * t), lean=.18, talk=0, blink=9, a=(.18, -.16, 1.45), b=(-.18, -.16, 1.45), bob=0)
        z_.location = B.matrix_world @ Vector((-.55, .18, .02))
        z_.location.z = .10
        zi(T, t, z_, (.34, -.48, 1.05, .2, .1), (-.24, -.40, 1.05, -.1, .1), 1, yaw=.2, pitch=.25, brows=.8, lean=-.08, blink=9)
        z_.rotation_euler.z = PI - .55
        dolly(u, (1.55, .35, 2.25), (.75, 1.15, 3.35), (.0, 4.6, .15), (.0, 5.2, -1.2), 20, (.08, -.10))
        return {}
    return anim
