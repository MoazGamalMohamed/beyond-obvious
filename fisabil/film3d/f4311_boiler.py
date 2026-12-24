"""FILM 43, scene 11: the boiler man of the world.

Lines: 0 B where are we going down to?! this lift is hot! | 1 Z under the continents! here is hot rock... it rises and sinks slowly! | 2 B like a soup in a big pot! | 3 Z a soup that raised the whole continent... so the rain began to wipe its pages! | 4 B and when did the scientists learn this? | 5 Z in November... of the year 2026! fresh news! | 6 B and the ice? was he innocent? | 7 Z without this lift... the ice would not have found a slope to push on! | 8 B Ziad! who pressed the button up?!"""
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
SOURCES = [(1, 1, "Live Science"), (3, 3, "Live Science"), (5, 5, "Live Science"), (7, 7, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lift)), dict(t0=w(1) - .3, f=live(s_hall)), dict(t0=w(2) - .3, f=live(s_soup)), dict(t0=w(3) - .3, f=live(s_raise)),
            dict(t0=w(4) - .3, f=live(s_ask)), dict(t0=w(5) - .3, f=live(s_news)), dict(t0=w(6) - .3, f=live(s_flat)), dict(t0=w(7) - .3, f=live(s_slope)),
            dict(t0=w(8) - .3, f=live(s_button))]


def HOT(k=.5):
    return K.pbr("s_hot%d" % int(100 * k), (.52, .105, .018), .5, bump=.8, bscale=4, col2=(.70, .24, .035), cscale=1.6, emit=(1, .27, .035), es=k)


def _cage(par=None, w=.95, d=.70, h=2.25):
    """An old lift: brass bars, a walnut floor, a folding gate, a lamp, a lever."""
    E = K.empty("cag", (0, 0, 0), par)
    hb(S0.WAL(1), E, (0, 0, .03), (w, d, .03), bevel=.01)
    hb(S0.WAL(0), E, (0, 0, h), (w + .04, d + .04, .05), bevel=.02)
    for x in (-w, w):
        for y in (-d, d):
            cyl(O.BRASS(), E, (x, y, h / 2), .030, h)
    for i in range(9):
        x = -w + 2 * w * (i + .5) / 9
        cyl(O.BRASS(), E, (x, d, h / 2), .010, h)
    for q in (-1, 1):
        for i in range(6):
            cyl(O.BRASS(), E, (q * w, -d + 2 * d * (i + .5) / 6, h / 2), .010, h)
        for zz in (.45, 1.1):
            hb(O.BRASS(), E, (q * w, 0, zz), (.010, d, .014), bevel=.004)
    for zz in (.45, 1.1):
        hb(O.BRASS(), E, (0, d, zz), (w, .010, .014), bevel=.004)
    hb(O.BRASS(), E, (0, -d, h - .10), (w, .02, .09), bevel=.01)
    ball(glow("s_blb", (1, .64, .24), 5.), E, (0, 0, h - .12), .07)
    return E


def _shaft(seed=3, n=46, step=.34, y=4.1, w=6.5):
    """The wall behind the lift: a loop of layers. Returns move(dz)."""
    r = random.Random(seed)
    S_ = []
    for i in range(n):
        h = step
        o = hb(ROCK(r.randrange(8)) if i % 5 else SCHIST(i), None, (0, y + r.uniform(-.08, .08), 0), (w, .5, h / 2 * .985), bevel=.05)
        S_.append((o, i * h))
    L_ = n * step
    BN = []
    for i in range(9):                                                                # bones and shells in the wall, and lamps
        g = K.empty("bon", (r.uniform(1.4, 3.2) * (-1) ** i, y - .62, 0))
        cr = S0.CREAM()
        if i % 3 == 0:
            K.tube("bon", [(.22 * math.cos(a) * (1 - a / 14), 0, .22 * math.sin(a) * (1 - a / 14)) for a in np.linspace(0, 11, 60)], .030, cr, g)
        elif i % 3 == 1:
            K.tube("bon", [(-.35, 0, 0), (0, 0, .06), (.35, 0, 0)], .022, cr, g)
            for j in range(6):
                K.tube("bon", [(-.25 + .10 * j, 0, .05), (-.23 + .10 * j, -.03, -.10), (-.25 + .10 * j, 0, -.22)], .011, cr, g)
        else:
            ball(glow("s_vn", (1, .50, .14), 2.), g, (0, 0, 0), (.5, .03, .03), (0, .4, 0))
        BN.append((g, L_ * i / 9))

    def move(dz):
        for o, z0 in S_ + BN:
            o.location.z = (z0 + dz) % L_ - 5.
    return move


def s_lift(S, T):
    """A rattling brass lift falls through the earth: layers, shells, bones shoot upwards; the pointer over the door runs past the last number and drops off; Burghi's lamp steams, sweat of oil runs down him."""
    P.air("hot43", .8)
    mv = _shaft()
    C = _cage()
    C.location = (0, 2.9, 0)
    DL = K.empty("dial", (0, 2.9 - .73, 2.17))
    V.lathe("dia", [(0, 0), (.16, 0), (.17, .02), (0, .02)], S0.CREAM(), DL, n=40).rotation_euler = (PI / 2, 0, 0)
    ND = K.empty("ndl", (0, -.035, 0), DL)
    hb(S0.TOM(), ND, (0, 0, .06), (.008, .004, .07), bevel=.002)
    for i in range(7):
        a = -1.4 + 2.8 * i / 6
        hb(S0.INK(), DL, (.125 * math.sin(a), -.025, .125 * math.cos(a)), (.005, .003, .014), (0, a, 0), bevel=0)
    b, z = S0.burghi(), S0.ziad()
    PF = [ball(frost.PUFF(.25), None, (0, 0, -9), .1) for _ in range(10)]
    HL = K.light("AREA", (0, 2.6, -1.8), 100, (1, .34, .08), 2.4, (0, 2.9, 1))
    HL.visible_glossy = False
    keylight(1.0, (0, 2.9, 1.2))

    def anim(t, lt, u):
        mv(5.5 * lt + .8 * lt * lt)
        sh = .012 * math.sin(47 * t)
        C.location = (sh, 2.9, .010 * math.sin(61 * t))
        C.rotation_euler = (0, .012 * math.sin(4 * t), 0)
        DL.location = (sh, 2.17, 2.17 + .010 * math.sin(61 * t))
        f = seg(u, .60, .78)
        ND.rotation_euler = (0, lerp(-1.4, 2.6, seg(u, 0, .60)) + 9 * f, 0)
        ND.location = (.5 * f, -.035 - .3 * f, .25 * math.sin(PI * f) - 1.9 * f * f) if f < 1 else (0, 0, -30)
        HL.data.energy = 60 + 240 * u
        lift = .05 * abs(math.sin(9 * t))
        z.location = (-.45, 3.05, .06 + lift)
        zi(T, t, z, (.42, -.30, 1.30, .4, .2), (-.42, .10, 1.25, -.4, .1), 1, yaw=.30, brows=.7, tilt=.04 * math.sin(5 * t), blink=lt - .8)
        bu(T, t, lt, b, .42 + sh, 2.75, -.15, z=.06 + .04 * abs(math.sin(9 * t + 1)), look=(-.2, -.7 + .5 * math.sin(2 * t)), wide=1.35, brow=1.1, tilt=.03 * math.sin(30 * t), arms=(2.1, 2.1), blink=lt - 1.)
        for i, o in enumerate(PF):
            q = (i / 10 + 1.0 * lt) % 1
            o.location = (.42 + .12 * math.sin(5 * i + 3 * q), 2.7, 1.50 + .55 * q)
            o.scale = (.03 + .10 * q * u,) * 3
        dolly(u, (-1.1, -.95, 1.60), (.85, -.80, 1.15), (0, 3., 1.12), (0, 3., 1.15), 24, (-.07, .07))
        return {}
    return anim


def _hall(k=1., seed=5):
    """The hall under the continents: pillars of warm rock, a ceiling that is the underside of a land, slow drops of glowing dough."""
    P.air("hot43", k)
    n, m = 90, 60
    x, y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-3, 40, m))
    r = np.random.default_rng(seed)
    p = r.uniform(0, 6, 6)
    K.mesh("flr", np.stack([x, y, -.02 + .10 * np.sin(.9 * x + p[0]) * np.cos(.7 * y + p[1]) * np.clip((np.abs(x) - 1.5) / 3 + (y > 5), 0, 1)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("s_hfl", (.115, .050, .028), .75, bump=1., bscale=4, col2=(.26, .090, .030), cscale=1.4), None)
    K.mesh("cei", np.stack([x, y, 6.2 + .55 * np.sin(.6 * x + p[2]) * np.cos(.5 * y + p[3]) + .25 * np.sin(1.7 * x + p[4])], -1).reshape(-1, 3), OK.grid(n, m), SCHIST(1), None)
    rr = random.Random(seed)
    for i in range(10):
        q = -1 if i % 2 else 1
        xx, yy = q * rr.uniform(4.2, 9.5), 5 + 2.6 * i
        V.lathe("pil", [(1.5, 0), (.75, .8), (.52, 2.2), (.55, 3.6), (.9, 5.2), (1.9, 6.6)], K.pbr("s_hpl", (.17, .070, .034), .8, bump=1., bscale=5, col2=(.34, .13, .045), cscale=2.), None, n=36).location = (xx, yy, 0)
    for i in range(5):
        q = K.light("AREA", ((-1) ** i * 4.5, 4 + 4 * i, .3), 90, (1, .36, .09), 1.6, (0, 4 + 4 * i, 3))
        q.visible_glossy = False


def s_hall(S, T):
    """The gate opens on a hall without end: as slow as honey big glowing drops rise to the ceiling, flatten under the continent, grow dark, and sink at the sides; in the middle the boiler man, a drop with a cap, wipes his forehead with a cloud."""
    _hall(1.05)
    H_ = S0.Heat((.55, 4.4, 0), 1.35)
    PL = []
    for i in range(4):
        PL.append((K.mesh("plu", np.zeros((40 * 30, 3)), OK.grid(40, 30), HOT(.7 if i % 2 == 0 else .4), None), (-3.6, 3.7, -1.6, 5.6)[i], (8.5, 9.5, 13, 14)[i], i / 4))
    SK = [(ball(K.pbr("s_cld", (.13, .055, .032), .8, bump=1., bscale=5), None, (0, 0, -9), (.5, .4, .6)), i / 6, (-1) ** i * (5.4 + .5 * (i % 3)), 7 + 1.4 * i) for i in range(6)]
    z, b = S0.ziad(), S0.burghi()
    CO_ = K.empty("cot", (0, 0, 0))
    for i in range(6):
        ball(frost.PUFF(.7), CO_, (.09 * math.cos(i), .03, .06 * math.sin(2 * i)), .08)
    keylight(1.15, (0, 3.2, 1.2))

    def anim(t, lt, u):
        for o, x, y, p in PL:
            f = (p + .11 * lt) % 1
            a, g = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 30))
            hd = lerp(.4, 5.2, ease(seg(f, 0, .7)))
            fl = seg(f, .55, .95)
            stem = .50 + 1.25 * np.exp(-(g / .16) ** 2) + .10 * np.sin(9 * g - 2 * t)
            head = (1.55 + 1.5 * fl) * np.sqrt(np.clip(1 - ((g - .84) / .17) ** 2, 0, 1))
            rr = np.maximum(stem * np.clip((1 - g) * 9, 0, 1), head)
            A.put(o, np.stack([x + rr * np.cos(a) + .12 * np.sin(4 * g + t), y + rr * np.sin(a), hd * np.where(g > .6, g - .10 * fl * (g - .6), g)], -1).reshape(-1, 3))
        for o, p, x, y in SK:
            f = (p + .10 * lt) % 1
            o.location = (x + .3 * math.sin(5 * f), y, 5.4 - 5.6 * f)
            o.scale = (.6 - .15 * f, .5, .45 + .6 * f)
        w = math.sin(2.2 * t)
        H_.put(t, None, -.10 + .15 * math.sin(.8 * t), look=(-.6, .1), wide=.6, brow=.5, blink=lt - .9, jaw=.3 + .3 * math.sin(3 * t), h=1.25 + .05 * w)
        CO_.location = (.55 + .30 * w, 3.72, 1.50 + .03 * math.cos(4.4 * t))
        z.location = (-1.45, 2.95, 0)
        zi(T, t, z, (.54, -.20, 1.42, .5, .4), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.45, brows=.8, blink=lt - .8)
        bu(T, t, lt, b, -.62, 2.60, .25, look=(.4 * math.sin(1.2 * t), .6), wide=1.3, brow=1., tilt=.05, arms=(1.2, 1.2), blink=lt - 1.)
        dolly(u, (1.35, -.95, .85), (-.35, -1.25, 1.65), (0, 4.6, 1.75), (.05, 4.8, 1.70), 21, (.07, -.06))
        return {}
    return anim


def s_soup(S, T):
    """A pot as wide as a square, of brass; in it the glowing dough turns over, up in the middle, down at the rim; Burghi with a chef's hat stirs with an oar, tastes, spoon first: the spoon is gone."""
    _hall(.95, 8)
    V.lathe("pot", [(0, .02), (.95, .02), (1.18, .20), (1.25, .62), (1.30, .95), (1.36, .97), (1.36, .93), (1.22, .60), (1.12, .25), (0, .10)], O.BRASS(), None, n=90).location = (.35, 3.6, 0)
    for q in (-1, 1):
        ring(IRON(), None, (.35 + q * 1.42, 3.6, .72), .16, .030, (0, 0, 0))
    n, m = 90, 34
    SU = K.mesh("sou", np.zeros((n * m, 3)), OK.grid(n, m), HOT(.75), None)
    BB = [(ball(HOT(.55), None, (0, 0, -9), .1), i / 11, 2 * PI * (i * .38 % 1), .25 + .8 * (i * .62 % 1)) for i in range(11)]
    VG = [(ball(SCHIST(i), None, (0, 0, -9), (.13, .10, .05)), 2 * PI * i / 9, (i * .37) % 1) for i in range(9)]
    b = S0.burghi()
    hb(ROCK(3), None, (-1.45, 3.05, .22), (.42, .42, .22), bevel=.04)
    HT = K.empty("cht", (0, 0, 0))
    V.lathe("cht", [(.17, 0), (.18, .10), (.16, .12)], S0.CREAM(), HT, n=40)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(S0.CREAM(), HT, (.11 * math.cos(a), .11 * math.sin(a), .19), .105)
    ball(S0.CREAM(), HT, (0, 0, .24), .13)
    OA = K.empty("oar", (0, 0, 0))
    cyl(S0.WAL(2), OA, (0, 0, .55), .022, 1.3)
    SPN = ball(S0.WAL(2), OA, (0, 0, -.18), (.09, .03, .16))
    PF = [(ball(frost.PUFF(.22), None, (0, 0, -9), .1), i / 14) for i in range(14)]
    keylight(1.2, (0, 3, 1.3))

    def anim(t, lt, u):
        a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        zz = .80 + .17 * np.exp(-(f / .45) ** 2) + .035 * np.sin(5 * f * 3 - 3 * t + 2 * np.sin(a)) + .02 * np.sin(6 * a + 2 * t) * f
        A.put(SU, np.stack([.35 + 1.27 * f * np.cos(a), 3.6 + 1.27 * f * np.sin(a), zz], -1).reshape(-1, 3))
        for o, p, w, r_ in BB:
            g = (p + .7 * lt) % 1
            o.location = (.35 + r_ * math.cos(w), 3.6 + r_ * math.sin(w), .86 + .08 * g)
            o.scale = (.13 * g + .001,) * 3 if g < .92 else (.0001,) * 3
        for o, w, p in VG:
            g = (p + .13 * lt) % 1
            r_ = .15 + 1.0 * g
            o.location = (.35 + r_ * math.cos(w + .4 * t), 3.6 + r_ * math.sin(w + .4 * t), .98 - .13 * g - .25 * seg(g, .88, 1))
            o.rotation_euler = (.2 * math.sin(3 * t + w), .2 * math.cos(3 * t + w), w)
        ts = ease(seg(u, .55, .68))
        st = 4.2 * lt
        tip = Vector((.10 + .45 * math.cos(st), 3.30 + .30 * math.sin(st), .95)).lerp(Vector((-1.10, 2.62, 1.42)), ts)
        hd = Vector((-1.06, 2.72, 1.38 + .05 * math.sin(st))).lerp(Vector((-.62, 2.45, .95)), ts)
        d = (hd - tip).normalized()
        OA.location = tip + d * .18
        OA.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        SPN.scale = (.09, .03, .16) if u < .56 else (.0001,) * 3
        ex = seg(u, .72, .78)
        bu(T, t, lt, b, -1.42, 3.05, lerp(.75, .30, ts), z=.44, look=(.6, lerp(-.5, .1, ts) - .5 * ex), wide=lerp(.8, 1.4, ex), brow=lerp(.4, 1.2, ex), tilt=.05 * math.sin(st), arms=(1.4, 1.9), blink=lt - 1.)
        HT.location = (-1.42 + .07 * math.sin(st), 3.05, .44 + 1.38 + .02)
        HT.rotation_euler = (0, .10 * math.sin(st), 0)
        for o, p in PF:
            g = (p + .5 * lt) % 1
            o.location = (.35 + math.sin(9 * p * 6) * .9 + .15 * math.sin(4 * g), 3.5, 1.05 + 1.4 * g)
            o.scale = ((.08 + .20 * g) * (1 - g) ** .5 + .001,) * 3
        dolly(u, (1.0, -.35, 2.30), (-.55, -.65, 1.85), (-.05, 3.3, 1.02), (-.25, 3.2, 1.08), 24, (.07, -.06))
        return {}
    return anim


def s_raise(S, T):
    """The boiler man puts his shoulder under a whole continent, blows himself up, and lifts: it goes up like a lid; above, in cut away daylight, the clouds bump into it, it rains, and page after page is washed off its top."""
    P.air("hot43", 1.)
    hb(K.pbr("s_hfl", (.115, .050, .028), .75, bump=1., bscale=4, col2=(.26, .090, .030), cscale=1.4), None, (0, 6, -.06), (12, 9, .06), bevel=0)
    H_ = S0.Heat((.2, 4.3, 0), 1.35)
    LD = K.empty("lnd", (0, 0, 0))
    r = random.Random(4)
    zz = 0
    SL = []
    for i in range(9):
        h = .115 + .02 * math.sin(3 * i)
        o = hb(SCHIST(i) if i < 3 else ROCK((3, 6, 0, 1, 5, 2)[i - 3]), LD, (r.uniform(-.03, .03), 0, zz + h / 2), (2.55 - .03 * i, .95, h / 2), bevel=.03)
        SL.append((o, zz, h, i))
        zz += h
    gr = mat("s_grs", (.13, .20, .060), .9, bump=1., bscale=20)
    TR = [(K.prim("cone", "pin", gr, LD, loc=(r.uniform(-2.3, 2.3), r.uniform(-.7, .7), 0), radius1=.06, radius2=.003, depth=.2, vertices=10), r.random()) for _ in range(34)]
    CL = [(ball(frost.PUFF(.65), None, (0, 0, 0), (r.uniform(.35, .6), .3, .2)), r.uniform(-2.8, 2.8), r.uniform(-.15, .15)) for _ in range(18)]
    dr = K.pbr("s_drp", (.55, .75, .60), .05, coat=1.)
    DR = [(ball(dr, None, (0, 0, -9), (.007, .007, .045)), r.random(), r.uniform(-2.5, 2.5), r.uniform(-.8, .8)) for _ in range(130)]
    CR = [(ball(ROCK(i), None, (0, 0, -9), r.uniform(.012, .04)), r.random(), (-1) ** i, r.uniform(-.8, .8)) for i in range(70)]
    z = S0.ziad()
    SK = K.light("AREA", (0, 2.5, 6.5), 260, (1, .88, .66), 3., (0, 4.4, 2.5))
    SK.visible_glossy = False
    GL = K.light("AREA", (.2, 2.9, .5), 60, (1, .34, .08), 1.2, (.2, 4.3, 1.6))
    GL.visible_glossy = False
    keylight(1.1, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .52))
        tr = .010 * math.sin(38 * t) * (0 < k < 1)
        h = lerp(.88, 1.42, k)
        H_.put(t, None, .05 * math.sin(t), look=(.2 * math.sin(2 * t), .6), wide=lerp(.3, .8, k), brow=lerp(-1., .3, k), blink=9, jaw=.15 + .3 * (k < 1), h=h, w=lerp(1.35, 1.05, k))
        zb = 1.35 * h * .985
        LD.location = (.2 + tr, 4.3, zb)
        LD.rotation_euler = (0, .035 * math.sin(2.1 * t) * (1 - .5 * k), 0)
        w = 5.2 * seg(u, .50, .98)
        top = 0
        for o, z0, hh, i in SL:
            g = seg(w, 8 - i, 9 - i)
            o.scale.z = max(.0001, hh / 2 * (1 - g))
            o.location.z = z0 + hh / 2 * (1 - g) if g < .999 else -40
            if g < .999:
                top = max(top, z0 + hh * (1 - g))
        for o, p in TR:
            o.location.z = top + .09
            o.scale = (max(.001, 1 - seg(u, .46 + .1 * p, .56 + .1 * p)),) * 3
        for o, x, dz in CL:
            o.location = (.2 + x + .1 * math.sin(t + x), 4.2, 3.95 + dz)
        for o, p, x, y in DR:
            f = (p + 1.8 * lt) % 1
            o.location = (.2 + x, 4.3 + y, lerp(3.9, zb + top, f)) if u > .46 else (0, 0, -9)
        for o, p, q, y in CR:
            f = (p + 1.1 * lt) % 1
            o.location = (.2 + q * (2.5 + .5 * f), 4.3 + y, max(.02, zb + top * (1 - .3 * p) - 3.2 * f * f)) if u > .52 else (0, 0, -9)
        z.location = (-1.55, 2.55, 0)
        zi(T, t, z, (.46, -.22, 1.30 + .15 * k, .4, .5), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.40, pitch=-.12 * k, brows=.8, blink=lt - .8)
        dolly(u, (1.35, -1.35, 1.15), (-.25, -1.55, 1.55), (.05, 4., 1.55), (.05, 4., 1.85), 22, (.05, -.05))
        return {}
    return anim


def s_ask(S, T):
    """Burghi leafs in an old thick reference book, page after page of dust, scratches his head; behind his back the boiler man already waves with a rolled-up newspaper that is still smoking."""
    _hall(1.1, 11)
    BK = S0.Book((-.15, 2.35, .92), .62, (.42, 0, 0))
    V.lathe("std", [(.30, 0), (.30, .04), (.06, .10), (.05, .80), (.14, .90), (0, .90)], S0.WAL(0), None, n=40).location = (-.15, 2.40, 0)
    H_ = S0.Heat((1.25, 4.0, 0), 1.25)
    AR = K.tube("har", [(0, 0, 0)] * 4, .11, HOT(.5), None, [1.3, 1.1, .9, .8])
    NP = K.empty("nwp", (0, 0, 0))
    cyl(S0.CREAM(), NP, (0, 0, .16), .045, .44)
    for zz in (.02, .16, .30):
        hb(S0.INK(), NP, (0, -.046, zz), (.028, .002, .010), bevel=0)
    ring(S0.TOM(), NP, (0, 0, .10), .047, .008)
    GV = [ball(S0.LEATHER(), None, (0, 0, -9), q) for q in ((.13, .12, .13), (.05, .06, .07))]
    CF = ring(O.BRASS(), None, (0, 0, -9), .10, .022)
    b = S0.burghi()
    PF = [(ball(frost.PUFF(.3), None, (0, 0, -9), .1), i / 12) for i in range(12)]
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        BK.set(1., 0., (2.2 * lt) % 1.0 if u < .62 else -1)
        bu(T, t, lt, b, -.15, 2.98, .0 + .9 * ease(seg(u, .78, .88)), z=.02, look=(.15 * math.sin(3 * t) + .6 * seg(u, .8, .88), -.75 * (1 - seg(u, .66, .72))), wide=.9 + .4 * seg(u, .8, .9), brow=-.2 + 1.1 * seg(u, .66, .72), tilt=.10 * math.sin(1.7 * t), arms=(1.35 + .2 * math.sin(9 * t), 2.4 + .15 * math.sin(14 * t)), blink=lt - 1.)
        w = math.sin(8 * lt)
        H_.put(t, None, -.25, look=(-.7, .1), wide=.9, brow=.8, blink=lt - .9, jaw=.3 + .3 * abs(w), h=1.25 + .05 * w)
        hd = Vector((1.95 + .18 * w, 3.55, 1.85 + .06 * abs(w)))
        A.pts(AR, [(1.66, 3.80, .95), (1.98, 3.62, 1.15), (2.02 + .08 * w, 3.56, 1.50), tuple(hd)])
        NP.location, NP.rotation_euler = hd, (0, .35 * w, 0)
        GV[0].location, GV[1].location, CF.location = hd, hd + Vector((-.10, -.06, .05)), hd - Vector((.0, 0, .13))
        for o, p in PF:
            g = (p + .8 * lt) % 1
            o.location = (hd.x + .25 * w * (1 - g) + .06 * math.sin(6 * g), 3.55, 2.20 + .7 * g)
            o.scale = (.03 + .10 * g,) * 3
        dolly(u, (-1.25, -.35, 1.65), (.35, -.65, 1.45), (.1, 3., 1.15), (.40, 3.2, 1.22), 25, (-.06, .05))
        return {}
    return anim


def s_news(S, T):
    """A printing press under the earth: cylinders of brass thunder, newspapers shoot out like a flight of birds; one lands in Ziad's hands: on the front page the picture of a continent on a red drop; 2026 stands over it, still wet."""
    _hall(.95, 13)
    PR = K.empty("prs", (.95, 4.35, 0))
    hb(K.pbr("s_grc", (.035, .20, .11), .35, coat=1., bump=.1), PR, (0, 0, .35), (1.25, .55, .35), bevel=.05)
    RL_ = [cyl((O.BRASS(), S0.INK(), S0.CREAM(), O.BRASS())[i], PR, ((-.72, -.12, .42, .92)[i], 0, (1.05, 1.15, 1.05, .95)[i]), (.30, .24, .28, .20)[i], 1.0, (PI / 2, 0, 0)) for i in range(4)]
    for q in (-1, 1):
        hb(IRON(), PR, (0, q * .56, 1.0), (1.2, .035, .10), bevel=.02)
        for x in (-1.0, 1.0):
            hb(IRON(), PR, (x, q * .56, .85), (.05, .035, .30), bevel=.02)
    SP = [K.empty("spk", (0, 0, 0)) for _ in range(4)]
    for i, E in enumerate(SP):
        E.location = (.95 + (-.72, -.12, .42, .92)[i], 4.35 - .60, (1.05, 1.15, 1.05, .95)[i])
        for j in range(5):
            hb(GOLD(), E, (0, 0, 0), ((.27, .21, .25, .17)[i], .012, .014), (0, PI * j / 5, 0), bevel=.004)
        ball(GOLD(), E, (0, -.02, 0), .045)
    pm = S0.CREAM()
    NW = [(K.mesh("nws", np.zeros((12 * 6, 3)), OK.grid(12, 6), pm, None), i / 12, (i * .37) % 1) for i in range(12)]
    for o, _, _ in NW:
        o.modifiers.new("s", "SOLIDIFY").thickness = .006
    # the front page
    FP = K.empty("frp", (0, 0, 0))
    hb(pm, FP, (0, .006, 0), (.36, .004, .46), bevel=.004)
    U.number("2026", .20, S0.INK(), FP, (0, -.006, .30), (PI / 2, 0, 0), .004)
    hb(S0.INK(), FP, (0, -.002, .24), (.32, .002, .006), bevel=0)
    hb(K.pbr("s_pic", (.60, .42, .17), .8), FP, (0, -.001, .02), (.31, .002, .18), bevel=0)
    for i in range(3):
        hb(ROCK((3, 6, 1)[i]), FP, (0, -.005, .10 - .035 * i), (.25, .003, .016), bevel=.004)
    ball(HOT(.7), FP, (0, -.004, -.05), (.10, .006, .085))
    ball(HOT(.7), FP, (0, -.004, -.12), (.04, .005, .05))
    for i in range(6):
        for q in (-1, 1):
            hb(S0.INK(), FP, (q * .165, -.002, -.21 - .036 * i), (.14 if i % 4 != 3 else .09, .002, .007), bevel=0)
    z = S0.ziad()
    r = random.Random(3)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, o in enumerate(RL_):
            o.rotation_euler = (PI / 2, 9 * t * (-1) ** i, 0)
        for i, E in enumerate(SP):
            E.rotation_euler = (0, 9 * t * (-1) ** i, 0)
        PR.location = (.95 + .008 * math.sin(50 * t), 4.35, .012 * abs(math.sin(25 * t)))
        for o, p, q in NW:
            f = (p + .62 * lt) % 1
            a, c = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(-1, 1, 6))
            fl = .55 * math.sin(11 * lt + 9 * p)
            x0, y0, z0 = .25 - 3.6 * f * (.5 + q), 4.0 - 2.4 * f + 1.2 * (q - .5) * f, 1.25 + 2.1 * f - 1.2 * f * f + .5 * q * f
            A.put(o, np.stack([x0 + .24 * a * math.cos(fl), y0 + .30 * c, z0 + .24 * np.abs(a) * math.sin(fl)], -1).reshape(-1, 3))
        k = ease(seg(u, .20, .40))
        z.location = (-.72, 2.75, 0)
        FP.location = Vector((.6, 3.9, 1.5)).lerp(Vector((-.52, 2.30, 1.10)), k)
        FP.rotation_euler = (lerp(1.2, -.16, k), 3 * (1 - k), lerp(0, .10, k))
        FP.scale = (lerp(.7, .92, k),) * 3
        zi(T, t, z, (.44, -.42, 1.12, .2, .2), (-.12, -.44, 1.10, -.1, .2), 1, yaw=.25, pitch=.22 * k, brows=.7, blink=lt - .8)
        dolly(u, (.95, -.45, 1.50), (-.35, -.05, 1.30), (.1, 3.3, 1.25), (-.35, 2.8, 1.18), 26, (.06, -.05))
        return {}
    return anim


def s_flat(S, T):
    """Down in the hall in a glass case, for the record: the Ice stands on a plain that is as flat as a table; he pushes and pushes, his feet spin; he slides nowhere; he shrugs with an innocent smile; Burghi eyes him through a magnifying glass."""
    _hall(1.0, 17)
    TB = K.empty("tab", (.45, 3.35, 0))
    hb(S0.WAL(0), TB, (0, 0, .30), (1.35, .62, .30), bevel=.03)
    for i in range(4):
        hb(ROCK((3, 6, 0, 1)[i]), TB, (0, 0, .63 + .06 * i), (1.30, .58, .03), bevel=.01)
    for x in (-1.32, 1.32):
        for y in (-.60, .60):
            hb(O.BRASS(), TB, (x, y, 1.35), (.016, .016, .75), bevel=.004)
        hb(O.BRASS(), TB, (x, 0, 2.10), (.016, .60, .016), bevel=.004)
    for y in (-.60, .60):
        hb(O.BRASS(), TB, (0, y, 2.10), (1.32, .016, .016), bevel=.004)
    ic = S0.Ice((0, 0, 0), .72)
    sm = ICE2 = K.pbr("s_ice", (.42, .60, .48), .12, coat=1.)
    FT = [ball(sm, None, (0, 0, -9), (.10, .12, .045)) for _ in range(2)]
    del ICE2
    b = S0.burghi()
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .20, .020, (PI / 2, 0, 0))
    GLS = cyl(K.pbr("s_gls", (.75, .80, .66), .02, coat=1., alpha=.18), MG, (0, 0, 0), .19, .01, (PI / 2, 0, 0))
    GLS.visible_shadow = False
    cyl(S0.WAL(0), MG, (0, 0, -.33), .022, .26)
    LL = K.light("SPOT", (.45, 2.6, 3.6), 500, (1, .85, .62), .3, (.45, 3.35, .8), angle=50, blend=.6)
    LL.visible_glossy = False
    keylight(1.15, (0, 2.8, 1.2))

    def anim(t, lt, u):
        wk = 1 - seg(u, .58, .64)
        x = .35 + .05 * math.sin(3 * lt) * wk
        ic.put(t, (x, 3.35, .90), .55 * wk, look=(.5 * wk - .4 * (1 - wk), .1), wide=lerp(1.1, .4, wk), brow=lerp(1.1, -.9, wk), blink=lt - .9, tilt=(.24 + .03 * math.sin(20 * lt)) * wk + .10 * (1 - wk) * math.sin(3 * t))
        for i, o in enumerate(FT):
            a = 22 * lt + PI * i
            o.location = (x - .06 + .15 * math.cos(a) * wk + .14 * (2 * i - 1) * (1 - wk), 3.18, .90 + .05 * max(0, math.sin(a)) * wk)
        bu(T, t, lt, b, -1.22, 2.60, .55, z=.0, look=(.6, .2), wide=1.0, brow=-.3 + .7 * (1 - wk), tilt=.05, arms=(1.0, 2.05), blink=lt - 1.)
        MG.location = (-.90, 2.12, 1.32 + .02 * math.sin(2 * t))
        MG.rotation_euler = (0, .15 * math.sin(1.4 * t), .45)
        dolly(u, (.95, -.65, 1.55), (-.45, -.85, 1.40), (.05, 3.1, 1.12), (.05, 3.1, 1.15), 25, (.05, -.05))
        return {}
    return anim


def s_slope(S, T):
    """The boiler man lifts the plain on one side: suddenly there is a slope: the Ice sits down in surprise and shoots off, scraping, all the pages before him like a snow plough; whee!; Ziad jumps aside."""
    _hall(1.05, 19)
    H_ = S0.Heat((-1.75, 4.2, 0), 1.0)
    PV = K.empty("pvt", (2.35, 4.2, .30))
    n = 7
    TP = []
    for i in range(n):
        o = hb(SCHIST(i) if i < 2 else ROCK((3, 6, 0, 1, 5)[i - 2]), PV, (-2.35, 0, -.24 + .065 * i), (2.45, .75, .031), bevel=.008)
        TP.append((o, i))
    ic = S0.Ice((0, 0, 0), .80, PV)
    r = random.Random(4)
    CH = [(hb(ROCK(i), None, (0, 0, -9), (r.uniform(.05, .16), r.uniform(.05, .12), .014), bevel=.004), r.random(), r.uniform(-1, 1), r.uniform(.4, 1.3)) for i in range(60)]
    z = S0.ziad()
    keylight(1.2, (0, 3, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .42))
        an = .36 * k
        PV.rotation_euler = (0, an, 0)
        H_.put(t, None, .15, look=(.6, .4), wide=lerp(.4, .8, k), brow=lerp(-.8, .5, k), blink=lt - .9, jaw=.4 * (1 - k) + .2, h=lerp(.30, 1.62, k), w=lerp(1.45, .95, k))
        g = seg(u, .40, .82) ** 1.7
        lx = lerp(-4.0, -.10, g)
        zt = -.24 + .065 * (n - .5)
        fly = seg(u, .82, 1.)
        cut = .13 * (g > 0)
        ic.put(t, (lx + 1.6 * fly, 0, zt - cut * min(1, 6 * g) + .7 * fly - .9 * fly * fly), .55, look=(.6, .3), wide=lerp(.5, 1.35, seg(u, .30, .42)), brow=lerp(-.2, 1.1, seg(u, .3, .42)), blink=9, tilt=-.35 * min(1, 5 * g) + .06 * math.sin(20 * t) * (g > 0))
        for o, i in TP:
            if i >= n - 2:                                                                       # the two top pages are scraped away behind him
                L0 = lerp(-4.8, .10, max(g, 0)) if g > 0 else -4.8
                a_, b_ = min(.08, L0), .10
                o.location.x, o.scale.x = (a_ + b_) / 2, max(.001, (b_ - a_) / 2)
        bpy.context.view_layer.update()
        for o, p, y, v in CH:
            f = (p + 1.8 * lt) % 1
            q = PV.matrix_world @ Vector((lx + .45 + .9 * v * f, .7 * y, zt + .9 * v * f - 1.5 * f * f))
            o.location = q if 0 < g < 1 else (0, 0, -9)
            o.rotation_euler = (6 * f * v, 5 * f, 9 * p)
        j = seg(u, .70, .84)
        z.location = (1.35 - 2.0 * ease(j) * 1.0, 2.55, .45 * math.sin(PI * j))
        zi(T, t, z, (.46, -.26, 1.15 + .35 * j, .4, .4), (-.46, -.26, 1.25 + .3 * j, -.3, .4), 1, yaw=-.45, brows=.9, tilt=-.12 * math.sin(PI * j), blink=lt - .8)
        dolly(u, (-1.05, -1.0, 1.25), (.55, -1.15, 1.55), (-.05, 3.8, 1.10), (.15, 3.8, 1.10), 22, (-.06, .07))
        return {}
    return anim


def s_button(S, T):
    """In the lift: Burghi leans against the wall, exactly on a big round button with an arrow; clack; the floor hits them in the knees, the layers now shoot downwards; both are pressed flat like pancakes; the boiler man waves from below, smaller and smaller."""
    P.air("hot43", .9)
    mv = _shaft(9)
    C = _cage()
    C.location = (0, 2.9, 0)
    PN_ = K.empty("pnl", (.80, 2.95, 1.05))
    hb(O.BRASS(), PN_, (.10, 0, 0), (.03, .20, .34), bevel=.01)
    BT = ball(K.pbr("s_btn", (.50, .12, .03), .3, coat=1., emit=(1, .32, .06), es=.4), PN_, (.05, 0, .10), (.035, .10, .10))
    K.prim("cone", "arw", S0.CREAM(), PN_, loc=(.012, 0, .115), rot=(0, 0, 0), radius1=.045, radius2=.001, depth=.07, vertices=3).scale = (.3, 1, 1)
    b, z = S0.burghi(), S0.ziad()
    GL = K.light("AREA", (0, 2.6, -2.2), 160, (1, .34, .08), 2.4, (0, 2.9, 1))
    GL.visible_glossy = False
    r = random.Random(3)
    SL = [(K.tube("spl", [(0, 0, -.5), (0, 0, .5)], .010, glow("s_spl", (1, .62, .24), 2.), None), r.uniform(-2.8, 2.8), r.random(), r.uniform(1.2, 3.8)) for _ in range(16)]
    keylight(1.05, (0, 2.9, 1.2))

    def anim(t, lt, u):
        h = .34
        go = max(0, lt - h * lt / max(u, 1e-6))
        sp = seg(u, h, h + .10)
        mv(-9.5 * go - 2.2 * go * go)
        sh = .016 * math.sin(53 * t) * sp
        C.location = (sh, 2.9, .015 * math.sin(67 * t) * sp)
        GL.data.energy = 190 * (1 - .9 * sp) + 8
        for o, x, p, y in SL:
            f = (p + 2.4 * lt) % 1
            o.location = (x if abs(x) > 1.2 else x + 2.0 * (1 if x > 0 else -1), y, 4.4 - 6.5 * f) if sp > 0 else (0, 0, -30)
        ln = ease(seg(u, .06, .28))
        BT.location.x = .05 + .035 * seg(u, .28, .32)
        sq = sp * (.80 + .08 * math.sin(9 * t))
        lx = lerp(.12, .47, ln)
        b.scale = (1 + .16 * sq, 1 + .16 * sq, 1 - .24 * sq)
        bu(T, t, lt, b, lx, 2.78, -.15, z=.06, look=(-.3 + .3 * sp, .1 + .7 * sp), wide=lerp(.6, 1.45, sp), brow=lerp(.1, 1.2, sp), tilt=.16 * ln * (1 - sp) + .02 * math.sin(40 * t) * sp, arms=(lerp(1.0, .35, sp), lerp(1.0, .35, sp)), blink=lt - 1. if u < h else 9)
        z.scale = (1 + .06 * sq, 1 + .06 * sq, 1 - .10 * sq)
        z.location = (-.48, 3.0, .06)
        zi(T, t, z, (.30 + .15 * sp, -.26, lerp(1.05, .85, sp), .2, 0), (-.30 - .15 * sp, -.26, lerp(1.05, .85, sp), -.2, 0), 1, yaw=.45, pitch=.10 * sp, brows=.5 + .4 * sp, blink=lt - .8)
        dolly(u, (.75, -.85, 1.55), (-.55, -.75, 1.15), (.05, 3., 1.10), (.05, 3., 1.12), 24, (.06, -.07))
        return {}
    return anim
