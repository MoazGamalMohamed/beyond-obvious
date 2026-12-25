"""FILM 51, scene 7: a photograph in a drawer.

Lines: 0 B that is why he is of paper! | 1 Z yes! drawings... and words... and old photographs! | 2 B and where were the photographs? | 3 Z one stayed with Stromer's son... then he gave it to the museum! | 4 B after fifty years! and I have been looking for my sock since yesterday! | 5 Z and a child saw him in a book... and grew up dreaming of him! | 6 B a child who dreams of a monster? this is my friend! | 7 Z it is Nizar Ibrahim! he has become a dinosaur scientist! | 8 B did you hear, sir? there is somebody looking for you!"""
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
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import lostprop as L0
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "National Geographic"), (3, 3, "Scientific American"), (5, 5, "National Geographic"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fold)), dict(t0=w(1) - .3, f=live(s_pages)), dict(t0=w(2) - .3, f=live(s_drawers)), dict(t0=w(3) - .3, f=live(s_photo)),
            dict(t0=w(4) - .3, f=live(s_sock)), dict(t0=w(5) - .3, f=live(s_child)), dict(t0=w(6) - .3, f=live(s_dream)), dict(t0=w(7) - .3, f=live(s_grown)),
            dict(t0=w(8) - .3, f=live(s_news))]


def drawers(y=7.6, x0=-4.2, nx=8, nz=6, w=1.05, h=.55, z0=.35):
    """A wall of archive drawers; returns {(i, j): empty that slides towards us}."""
    hb(O.WOOD(0), None, (x0 + (nx - 1) * w / 2, y + .45, z0 + (nz - 1) * h / 2), (nx * w / 2 + .08, .40, nz * h / 2 + .08), bevel=.01)
    D = {}
    for i in range(nx):
        for j in range(nz):
            E = K.empty("drw", (x0 + w * i, y, z0 + h * j))
            hb(O.WOOD(1 + (i + j) % 2), E, (0, 0, 0), (w / 2 - .02, .03, h / 2 - .02), bevel=.012)
            ball(BRAS(), E, (0, -.06, -.06), (.05, .035, .035))
            hb(IVOR(), E, (0, -.034, .10), (.14, .004, .05), bevel=0)
            hb(INK(), E, (0, -.039, .10), (.09, .001, .008), bevel=0)
            D[i, j] = E
    return D


def photo(par=None, w=.62, h=.44):
    """An old photograph: brown, a jagged white edge; the row of spines on it."""
    E = K.empty("pho", (0, 0, 0), par)
    hb(IVOR(), E, (0, 0, 0), (w, .006, h), bevel=0)
    hb(K.pbr("b_sep", (.20, .125, .055), .6, coat=.4), E, (0, -.008, 0), (w - .05, .002, h - .05), bevel=0)
    lt = K.pbr("b_sp2", (.66, .47, .24), .6, coat=.4)
    for i in range(7):
        k = h * (.50 + .42 * math.sin(PI * (i + .8) / 8))
        x = (-.78 + .185 * i) * w
        o = K.tube("pho", [(x, -.012, -.62 * h), (x + .006, -.012, -.62 * h + .5 * k), (x, -.012, -.62 * h + k)], .024 * w / .62, lt, E, [1.5, .9, .9])
        o.scale.y, o.location.y = .1, -.011
    o = K.tube("pho", [(.46 * w, -.012, -.45 * h), (.66 * w, -.012, -.52 * h), (.84 * w, -.012, -.42 * h)], .045 * w / .62, lt, E, [1.2, .9, .6])
    o.scale.y, o.location.y = .1, -.011
    return E


def s_fold(S, T):
    """The customer shows how paper he is: he folds himself, sail, tail, neck, to a small square sheet; Burghi picks it up, puts it into his pocket; it kicks in there; out again it springs."""
    P.air("offi51", 1.35)
    shelves(8.2, -6, 6, seed=81)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    Sp = Spino("croc", "short", "thin")
    SQ = K.empty("sqr", (0, 0, 0))
    hb(PAPR(), SQ, (0, 0, .20), (.24, .03, .20), bevel=.004)
    for q in (-1, 1):
        hb(INK(), SQ, (0, -.034, .20 + .08 * q), (.22, .002, .004), (0, .2 * q, 0), bevel=0)
    e_ = Eyes(SQ, (0, -.06, .26), .55, .10)
    b = clerk()
    keylight(1.35, (0, 2.2, 1.6))

    def anim(t, lt, u):
        f = ease(seg(u, .06, .34))
        o = ease(seg(u, .74, .90))
        k = max(.02, 1 - f + o)
        Sp.put(t, (lerp(1.75, 1.15, f) + .6 * o, 5.7, 0), PI, 1.45, .04 + .5 * f * (1 - o), (.62 - .3 * f * (1 - o), .44 - .3 * f * (1 - o), -.10 - .9 * f * (1 - o)), 0, (-.3, .2), 1.2, 9, 1., .08)
        g = ease(min(1, f * 1.15)) * (1 - o)
        Sp.E.scale = (-1.45 * max(.03, 1 - g), 1.45, 1.45 * max(.03, 1 - g))
        if g > .97:
            Sp.E.location = (0, 0, -30)
        del k
        hop = .10 * abs(math.sin(11 * t))
        pick = ease(seg(u, .42, .54))
        SQ.location = Vector((1.15, 5.5, .02)).lerp(Vector((-.10, 4.85, .72)), pick) + Vector((0, 0, hop * (pick >= 1) * (o <= 0) + .25 * math.sin(PI * pick))) if g > .90 else (0, 0, -9)
        SQ.rotation_euler = (0, .25 * math.sin(11 * t) * (pick >= 1), 0)
        e_.put((-.3, .3), 1.2, lt - 1.9, .8)
        s = seg(u, .74, .80)
        bu(T, t, lt, b, -.95 - .35 * ease(s), 5.15, .35, z=.0 + .2 * math.sin(PI * s), look=(.7, lerp(.2, -.5, f) + .7 * o), wide=1.15 + .3 * o, brow=.9 + .4 * o, tilt=.06 * math.sin(3 * t), arms=(1.4 + .7 * s, lerp(1.6, 1.8, pick) + .5 * s), blink=lt - 1.2)
        dolly(ease(u), (.5, .55, 1.35), (-.35, .85, 1.45), (.25, 5.6, 1.35), (.15, 5.6, 1.15), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def s_pages(S, T):
    """A flying carpet of paper: sheets of drawings, letters, photographs pass under and over us like a flock, Ziad stands on the largest one as on a surfboard; on each a bone moves: a tooth snaps, a spine grows."""
    P.air("inkp51", 1.4)
    r = random.Random(7)
    n, k = 14, 8
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
    SH = []
    for i in range(26):
        E = K.empty("fly", (0, 0, 0))
        w, h = r.uniform(.34, .60), r.uniform(.26, .42)
        o = K.mesh("fly", np.zeros((n * k, 3)), OK.grid(n, k), (IVOR(), PAPR(), IVOR())[i % 3], E)
        c = i % 4
        if c == 0:
            for a in range(4):
                hb(INK(), E, (-.1 * w, .012 + .5 * h - .30 * h * a, .035), (.62 * w, .012, .002), bevel=0)
        elif c == 1:
            ph = photo(E, .75 * w, .72 * h)
            ph.rotation_euler, ph.location = (-PI / 2, 0, 0), (0, 0, .045)
        elif c == 2:
            q = K.tube("fly", [(-.5 * w, 0, .035), (-.1 * w, .06, .035), (.5 * w, -.04, .035)], .05, INK(), E, [1.2, .8, 1.1])
            q.scale.z, q.location.z = .1, .032
        else:
            K.mesh("fly", np.array([(-.16, -.5 * h, .04), (.10, -.5 * h, .04), (.05, .6 * h, .04)]), [(0, 1, 2)], INK(), E, smooth=False)
        SH.append((E, o, w, h, r.random(), r.uniform(-3.6, 3.6), r.uniform(5.5, 11), r.uniform(.2, 3.6), i))
    BG = K.empty("big", (0, 0, 0))
    bo = K.mesh("big", np.zeros((n * k, 3)), OK.grid(n, k), PAPR(), BG)
    BN = Bones(BG, .5)
    z = ziad((0, 0, 0))
    keylight(1.4, (0, 1.8, 2.0))

    def anim(t, lt, u):
        for E, o, w, h, p, x, y, zz, i in SH:
            e = (.16 * t + p) % 1
            E.location = (x + .8 * math.sin(3 * e + i), lerp(15, 1.6, e), zz + .4 * math.sin(5 * e + i) + (1.2 if abs(x) < 1.5 else 0))
            E.rotation_euler = (.75 + .3 * math.sin(4 * e + i), .35 * math.sin(2.2 * t + i), .4 * math.sin(i))
            A.put(o, np.stack([w * X, h * Y, .07 * np.sin(3 * X + 5 * t + i)], -1).reshape(-1, 3))
        h = 1.05 + .10 * math.sin(1.6 * t)
        BG.location, BG.rotation_euler = (.15 + .35 * math.sin(1.1 * t), 5.8, h), (.10, .10 * math.cos(1.1 * t), 0)
        A.put(bo, np.stack([1.75 * X, .95 * Y, .10 * np.sin(2.6 * X + 4 * t) * (np.abs(X) - .15)], -1).reshape(-1, 3))
        BN.put(t, dict.fromkeys(BN.g, seg(u, .25, .55)), 0, (.25, -.15, .06), 0, .42 * max(.001, seg(u, .25, .30)))
        z.location = (-.75 + .35 * math.sin(1.1 * t), 5.8, h + .03)
        z.rotation_euler = (0, .10 * math.cos(1.1 * t), 0)
        w = math.sin(2.4 * t)
        zi(T, t, z, (.58, -.16, 1.26 + .10 * w, .1, .1), (-.60, -.16, 1.30 - .10 * w, -.1, .1), 1, yaw=.25, pitch=.0, lean=.05, brows=1., blink=lt - 1.6)
        dolly(ease(u), (-.7, -.2, 1.1), (.65, .35, 2.3), (.0, 6, 1.75), (.0, 6, 1.55), lerp(22, 23, u), (.07, -.07))
        return {}
    return anim


def s_drawers(S, T):
    """A wall of drawers up to the clouds; Burghi opens one after the other: a trumpet honks out, a cloud of moths, a snoring owl, a slice of cake; the drawers go in and out like piano keys."""
    P.air("nite51", 1.6)
    D = drawers()
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 6, .05), bevel=0)
    b = clerk()
    # what lives in them
    TR = K.empty("trm", (0, 0, 0), D[2, 2])
    K.tube("trm", [(-.05, 0, 0), (-.02, -.30, .02), (0, -.55, .05), (0, -.70, .06)], .045, BRAS(), TR, [.7, 1, 1.6, 4.4])
    CK = K.empty("cak", (0, -.42, .22), D[6, 1])
    K.mesh("cak", np.array([(-.22, -.10, 0), (.22, -.14, 0), (.10, .20, 0), (-.22, -.10, .20), (.22, -.14, .20), (.10, .20, .20)]), [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5), (3, 4, 5)], S0.TOM(), CK, smooth=False)
    hb(IVOR(), CK, (0, -.125, .10), (.21, .004, .03), (0, 0, -.09), bevel=0)
    ball(MUST(), CK, (.0, -.02, .23), .05)
    OW = K.empty("owl", (0, -.30, .22), D[5, 3])
    ball(LEATHER(), OW, (0, 0, .22), (.19, .16, .25))
    ball(IVOR(), OW, (0, -.12, .16), (.12, .06, .15))
    oe = Eyes(OW, (0, -.15, .33), .85, .09, lid=LEATHER())
    K.prim("cone", "owl", MUST(), OW, loc=(0, -.20, .26), rot=(PI - .5, 0, 0), radius1=.03, radius2=.004, depth=.08, vertices=14)
    r = random.Random(4)
    MO = []
    for i in range(16):
        E = K.empty("mth", (0, 0, 0))
        w = [K.mesh("mth", np.array([(0, 0, -.03), (q * .11, 0, .06), (q * .09, 0, -.07)]), [(0, 1, 2)], MUST(), E, smooth=False) for q in (-1, 1)]
        MO.append((E, w, r.random(), r.uniform(-1, 1), r.uniform(.5, 1.5)))
    K.light("POINT", (.5, 4.2, 3.2), 170, (1, .78, .46), .3)
    keylight(1.1, (0, 1.8, 1.8))

    def anim(t, lt, u):
        for (i, j), E in D.items():
            w = max(0, math.sin(2.6 * t - .8 * i - .5 * j)) ** 6 * .34
            E.location.y = 7.6 - w * (1 if (i + 2 * j) % 3 == 0 else .15)
        for ij, a in (((2, 2), .08), ((3, 4), .30), ((5, 3), .50), ((6, 1), .70)):
            q = ease(seg(u, a, a + .05))
            D[ij].location.y = 7.6 - .62 * (q + .15 * math.sin(PI * q))
        TR.scale = (1 + .12 * math.sin(30 * t) * (.1 < u < .3),) * 3
        oe.put((0, -.2), .9 * seg(u, .55, .62), .03 if u < .55 else 9, .3)
        for E, w, p, q, v in MO:
            e = seg(u, .33 + .12 * p, .33 + .12 * p + .5)
            E.location = (D[3, 4].location.x + 1.8 * q * e + .15 * math.sin(20 * e), 7.0 - 1.3 * e, 2.6 + .9 * v * e + .1 * math.sin(26 * e + 9 * p)) if 0 < e < 1 else (0, 0, -9)
            for j, o in enumerate(w):
                o.rotation_euler = (0, 0, (.8 * math.sin(26 * t + 9 * p)) * (-1) ** j)
        px = lerp(-2.2, 1.35, ease(seg(u, .02, .72)))
        bu(T, t, lt, b, px, 5.9, .75 * math.sin(2.1 * t), z=.62 + .30 * math.sin(1.7 * t), look=(.5 * math.sin(3 * t), .3), wide=1.3, brow=1.0, tilt=.08 * math.sin(4 * t), arms=(1.8 + .5 * math.sin(7 * t), 1.8 - .5 * math.sin(7 * t)), blink=lt - 1.7)
        dolly(ease(u), (-1.6, .1, 1.5), (.95, -.35, 1.95), (-1.0, 7.4, 1.65), (.25, 7.4, 1.80), lerp(24, 22, u), (.05, -.05))
        return {}
    return anim


def s_photo(S, T):
    """One drawer opens by itself, warm light in it; an old hand takes out a brown photograph with a jagged edge, blows the dust off; the dust turns into gold; the photograph walks on its corners into a brass frame on a museum's wall."""
    P.air("rain51", 1.4)
    hb(K.pbr("b_mwl", (.12, .165, .095), .9, bump=.12, bscale=20), None, (0, 8.6, 3.0), (10, .05, 3.4), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (10, 6, .05), bevel=0)
    hb(O.WOOD(1), None, (-1.75, 6.6, .60), (.85, .45, .60), bevel=.02)
    DR = K.empty("dr1", (-1.75, 6.12, .78))
    hb(O.WOOD(2), DR, (0, 0, 0), (.62, .03, .20), bevel=.015)
    ball(BRAS(), DR, (0, -.06, 0), (.06, .04, .04))
    hb(O.WOOD(0), DR, (0, .38, -.16), (.58, .36, .015), bevel=0)
    GL = K.light("POINT", (-1.75, 6.2, 1.1), 1, (1, .76, .40), .1)
    f = person("curator", s=1.05)
    for q in (-1, 1):                                                # an old gentleman now
        ring(BRAS(), f.H, (q * .105, -.325, .185), .085, .010, (PI / 2, 0, 0))
    PH = photo(None, .52, .37)
    FR = K.empty("frm", (1.75, 8.44, 2.25))
    for q in (-1, 1):
        hb(BRAS(), FR, (q * .92, 0, 0), (.07, .06, .72), bevel=.02)
        hb(BRAS(), FR, (0, 0, q * .66), (.98, .06, .07), bevel=.02)
    hb(LEATHER(), FR, (0, .03, 0), (.88, .01, .62), bevel=0)
    K.light("SPOT", (1.75, 4.8, 4.6), 420, (1, .82, .52), .2, (1.75, 8.4, 2.2), angle=32)
    r = random.Random(3)
    DU = [(ball(glow("b_gdu", (1, .72, .28), 1.8), None, (0, 0, -9), .012), r.uniform(-1, 1), r.uniform(.3, 1), r.uniform(-1, 1)) for _ in range(60)]
    z = ziad((0, 0, 0))
    keylight(1.2, (0, 1.8, 1.9))

    def anim(t, lt, u):
        op = ease(seg(u, .02, .14))
        DR.location.y = 6.12 - .50 * op
        GL.data.energy = 60 * op
        tk = ease(seg(u, .16, .30))
        f.R.location, f.R.rotation_euler.z = (-.62, 5.75, .0), lerp(-.75, .15, tk)
        h = Vector((-1.75, 5.75, .95)).lerp(Vector((-.60, 5.12, 1.12)), tk)
        bl = seg(u, .32, .44)
        f.pose(t, (lerp(-.7, 0, tk), -.5), .5, .5, 0, .10 + .08 * math.sin(PI * bl), 0, 0, math.sin(PI * bl), lt - 1.3, a=(.32, -.40, .80), b=(-.32, lerp(-.42, -.40, tk), .80))
        wk = seg(u, .50, .84)
        g = ease(wk)
        P1 = h.lerp(Vector((1.75, 8.36, 2.25)), g)
        st = abs(math.sin(5 * PI * wk))
        PH.location = P1 + Vector((0, 0, .30 * st * (1 - g) + .5 * math.sin(PI * g)))
        PH.rotation_euler = (lerp(-.35, 0, g), .30 * math.sin(5 * PI * wk) * (1 - g ** 3), 0)
        PH.scale = (lerp(1, 1.62, g),) * 3
        for o, x, v, y in DU:
            e = seg(u, .34, .34 + .30 * v)
            o.location = (-.60 + .9 * x * e, 4.95 - .7 * e * v, 1.15 + .8 * e * v * (1 + .5 * y)) if 0 < e < 1 else (0, 0, -9)
        z.location = (3.35, 6.0, 0)
        c = seg(u, .84, .90)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.36, -.54, g), lerp(-.28, -.10, g), lerp(1.08, 1.46, g) + .04 * math.sin(20 * t) * (0 < c < 1), -.1, .3), 1, yaw=-.40, pitch=-.12 * g, lean=0, brows=.9, blink=lt - 2.4)
        dolly(ease(u), (-1.25, .75, 1.35), (.75, -.2, 1.75), (-1.1, 6.2, 1.10), (.75, 7.2, 1.62), lerp(26, 22, ease(u)), (.04, -.04))
        return {}
    return anim


def s_sock(S, T):
    """Burghi's own report: a washing line across the whole office with single socks, hundreds, all alone; he walks along with one sock in his hand and compares; the customer wears the missing one on his tail."""
    P.air("offi51", 1.35)
    shelves(8.6, -6, 6, seed=83)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    ms = (S0.TOM(), PETR(), MUST(), OLIV(), LEATHER(), IVOR())
    SK_ = []
    for j, (y, zz) in enumerate(((7.4, 2.9), (6.6, 2.35))):
        K.tube("lin", [(-5.5, y, zz + .25), (0, y, zz), (5.5, y, zz + .25)], .010, IVOR(), None)
        for i in range(17):
            x = -4.4 + .55 * i + .2 * j
            E = K.empty("sck", (x, y - .02, zz + .25 * (x / 5.5) ** 2))
            m = ms[(i * 5 + j) % 6]
            K.tube("sck", [(0, 0, -.02), (0, 0, -.30), (.03, 0, -.40), (.16, 0, -.43)], .062, m, E, [1, .95, 1.05, .8])
            for a in range(2):
                ring(ms[(i * 5 + j + 2) % 6], E, (0, 0, -.10 - .09 * a), .060, .012, (0, 0, 0))
            hb(O.WOOD(2), E, (0, -.01, .0), (.012, .015, .05), bevel=0)
            SK_.append((E, i + 3 * j))
    MS = []
    for _ in range(2):
        E = K.empty("mys", (0, 0, 0))
        K.tube("mys", [(0, 0, 0), (0, 0, -.32), (.03, 0, -.43), (.18, 0, -.46)], .075, S0.TOM(), E, [1, .95, 1.05, .8])
        for a in range(3):
            ring(MUST(), E, (0, 0, -.08 - .08 * a), .073, .016)
        MS.append(E)
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    keylight(1.35, (0, 2.0, 1.7))

    def anim(t, lt, u):
        for E, i in SK_:
            E.rotation_euler = (.06 * math.sin(2 * t + i), .12 * math.sin(1.7 * t + .6 * i), 0)
        x = lerp(-2.4, .15, ease(seg(u, .05, .75)))
        bu(T, t, lt, b, x, 5.3, lerp(.35, -.2, seg(u, .7, .8)), z=.0, look=(.5 * math.sin(3 * t), .7), wide=1.2, brow=1.2, tilt=.08 * math.sin(3 * t), arms=(1.4, 2.3 + .15 * math.sin(6 * t)), blink=lt - 1.6)
        MS[0].location, MS[0].rotation_euler = (x + .60, 5.05, 1.55 + .05 * math.sin(6 * t)), (0, .25 * math.sin(6 * t), 0)
        Sp.put(t, (1.75, 6.1, 0), 0, 1.15, .04, (.55, .46, .05), 0, (-.8, .1), 1.2, lt - 1.2, .8, .16, .5)
        p = Sp.E.matrix_basis @ Sp.T[0].data.splines[0].bezier_points[-2].co
        MS[1].location, MS[1].rotation_euler = (p[0] + .10, p[1] - .02, p[2] + .02), (0, 1.55 + .3 * math.sin(2.6 * t), 0)
        dolly(ease(u), (-1.3, .15, 1.55), (.55, .45, 1.45), (-1.0, 6, 1.65), (.55, 6, 1.45), lerp(23, 23, u), (-.05, .05))
        return {}
    return anim


def s_child(S, T):
    """A child's bed under a blanket tent; torch light; a boy with a huge book on his knees; out of the page rises the paper customer as a pop-up and bows; the boy grows with every page that turns: small, bigger, big, a beard."""
    P.air("nite51", 1.45)
    n, k = 40, 20
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    TN = K.mesh("tnt", np.stack([2.9 * X, 6.2 + 2.0 * Y, 3.15 - 2.7 * np.abs(X) ** 1.5 - .5 * Y + .05 * np.sin(9 * X)], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("b_bl7", (.42, .20, .050), .9, bump=.9, bscale=26), None)
    del TN
    hb(K.pbr("b_bw7", (.030, .070, .058), .95), None, (0, 9.4, 3), (10, .05, 4), bevel=0)
    hb(K.pbr("b_mat", (.060, .17, .135), .9, bump=.9, bscale=18), None, (0, 6.6, .16), (3.6, 1.7, .18), bevel=.10)
    ball(IVOR(), None, (-2.5, 7.2, .50), (.62, .40, .20))
    r = random.Random(4)
    for i in range(12):                                              # little stars sewn on the tent
        x = r.uniform(-1.7, 1.7)
        ball(glow("b_stw", (1, .74, .30), 1.2), None, (x, 6.12, 3.02 - 2.7 * (abs(x) / 2.9) ** 1.5 - r.uniform(.12, .5)), .022)
    f = nizar(1., bag=False)
    BD = [o for o in bpy.data.objects if o.name.startswith("nbd")]
    BK = K.empty("bok", (.62, 5.45, .52))
    BK.rotation_euler = (.30, 0, 0)
    hb(S0.TOM(), BK, (0, 0, -.03), (.92, .60, .02), bevel=.01)
    for q in (-1, 1):
        hb(IVOR(), BK, (q * .45, 0, .01), (.44, .56, .02), bevel=.004)
    n2, k2 = 12, 3
    X2, Y2 = np.meshgrid(np.linspace(0, 1, n2), np.linspace(-1, 1, k2))
    PG = [K.mesh("lef", np.zeros((n2 * k2, 3)), OK.grid(n2, k2), PAPR() if i % 2 else IVOR(), BK) for i in range(4)]
    Sp = Spino("box", "long", "thin")
    K.light("POINT", (.6, 4.9, 1.5), 95, (1, .78, .44), .15)
    TC = K.empty("trc", (-.55, 5.1, .50))
    cyl(BRAS(), TC, (0, 0, .10), .045, .22, n=24)
    cyl(glow("b_tlt", (1, .84, .52), 2.4), TC, (0, 0, .22), .06, .02, n=24)
    keylight(1.0, (0, 1.8, 1.7))

    def anim(t, lt, u):
        gr = ease(seg(u, .44, .90))
        s = lerp(.62, 1.02, gr)
        f.R.location, f.R.rotation_euler.z, f.R.scale = (-1.35, 6.2, .34 - .30 * gr * 0), .55, (s,) * 3
        f.pose(t, (.6, lerp(-.2, .1, gr)), 1.2 - .4 * gr, .8, 0, .06, .04 * math.sin(2 * t), .05, 0, lt - 1.4, a=(.40, -.40, .72), b=(-.34, -.36, .70))
        for o in BD:
            o.scale = (1, 1, 1) if gr > .82 else (.001,) * 3
            o.location.z = 0 if gr > .82 else .1
        up = ease(seg(u, .08, .26))
        Sp.put(t, (.42, 5.72, .60), 0, .66 * max(.01, up), .85 + .15 * math.sin(3 * t) * (.26 < u), (.40, .32, lerp(.1, -.35, seg(u, .3, .36) * (1 - seg(u, .42, .48)))), .3 * abs(math.sin(4 * t)) * (u > .5), (-.7, .2), 1.1, lt - 2.3, .4, .04, 0, None, ((.26, -.05), (.32, -.12)))
        for i, o in enumerate(PG):
            a = seg(u, .44 + .11 * i, .56 + .11 * i)
            th = PI * ease(a)
            A.put(o, np.stack([.86 * X2 * np.cos(th), .54 * Y2, .035 + .003 * i + .86 * X2 * abs(math.sin(th)) * np.cos(.5 * X2)], -1).reshape(-1, 3))
        dolly(ease(u), (.35, .35, 1.35), (-.25, .75, 1.65), (-.10, 6, 1.10), (-.25, 6, 1.35), lerp(25, 25, u), (-.04, .04))
        return {}
    return anim


def s_dream(S, T):
    """The boy's dream: a night of paper, a moon on a string; he rides through it on the paper customer as on a horse, a wooden sword of a ruler; Burghi flies beside with little cloth wings and cheers; stars are drawn with chalk."""
    P.air("nite51", 1.5)
    r = random.Random(12)
    st = glow("b_sts", (1, .80, .44), 1.3)
    for i in range(46):
        x, y, zz, s = r.uniform(-8, 8), r.uniform(12, 16), r.uniform(.2, 6.5), r.uniform(.03, .07)
        for q in range(2):                                           # four-pointed chalk stars
            hb(st, None, (x, y, zz), (s if q else s * .22, .004, s * .22 if q else s), bevel=0)
    MN = K.empty("moo", (-2.9, 11, 3.7))
    n = 30
    a = np.linspace(-1.9, 1.9, n)
    ou, inn = np.stack([.75 * np.cos(a), 0 * a, .75 * np.sin(a)], -1), np.stack([.62 * np.cos(a * .82) - .30, 0 * a, .60 * np.sin(a * .82)], -1)
    ou[0], ou[-1] = inn[0], inn[-1]
    K.mesh("moo", np.concatenate([ou, inn]), OK.grid(n, 2), glow("b_mo7", (1, .80, .42), 1.1), MN)
    K.tube("moo", [(.2, 0, .7), (.2, 0, 4)], .010, IVOR(), MN)
    CL = [(ball(PAPR(), None, (0, 0, 0), (r.uniform(.8, 1.5), .10, r.uniform(.22, .40))), i, r.uniform(7.4, 10), r.uniform(-.5, 1.6)) for i in range(9)]
    Sp = Spino("croc", "short", "thin")
    f = nizar(.60, bag=False)
    for o in [o for o in bpy.data.objects if o.name.startswith("nbd")]:
        o.scale = (.001,) * 3
        o.location.z = .1
    RL_ = hb(MUST(), None, (0, 0, 0), (.018, .008, .30), bevel=0)
    b = clerk()
    WG = []
    for q in (-1, 1):
        E = K.empty("wng", (0, 0, 0))
        for i in range(4):
            ball(IVOR(), E, (q * (.12 + .10 * i), .02 * i, .05 - .05 * i), (.07, .015, .20 - .03 * i), (0, q * (.5 + .2 * i), 0))
        WG.append((E, q))
    keylight(1.35, (0, 1.8, 1.9))

    def anim(t, lt, u):
        for o, i, y, zz in CL:
            e = (.10 * t + i / 9) % 1
            o.location = (7 - 14 * e, y, zz + .1 * math.sin(2 * t + i))
        MN.rotation_euler = (0, .08 * math.sin(1.3 * t), 0)
        bo = .16 * math.sin(3.6 * t)
        Sp.put(t, (-.55 + .3 * math.sin(.9 * t), 5.9, .65 + bo), 0, 1.45, .06 + .08 * math.cos(3.6 * t), (.60, .46, .10), .4 * abs(math.sin(2 * t)), (.5, .2), 1.2, lt - 1.8, .2, .22, 0, 7.2 * t)
        w = Sp.E.matrix_basis @ Vector((1.02, -.08, .60 + .14))
        f.R.location, f.R.rotation_euler = (w.x - .10, w.y - .12, w.z - .28), (0, -.10 * math.cos(3.6 * t), .85)
        f.pose(t, (.6, .2), 1.2, .9, 0, -.05, 0, .10, 0, lt - 1.2, a=(.36, -.36, .72), b=(-.34, -.20, 1.32 + .06 * math.sin(7 * t)))
        bpy.context.view_layer.update()
        p = f.B.matrix_world @ Vector((-.34, -.24, 1.36 + .06 * math.sin(7 * t)))
        RL_.location, RL_.rotation_euler = p + Vector((0, 0, .20)), (0, -.35 + .25 * math.sin(7 * t), 0)
        bx, bz = 2.75 + .12 * math.sin(2 * t), 1.15 + .22 * math.sin(4.4 * t)
        bu(T, t, lt, b, bx, 5.4, -.45, z=bz, look=(-.7, .1), wide=1.2, brow=.8, tilt=.08 * math.sin(4.4 * t), arms=(2.2 + .3 * math.sin(8 * t), 2.2 - .3 * math.sin(8 * t)), blink=lt - 2.1)
        for E, q in WG:
            E.location, E.rotation_euler = (bx + q * .16, 5.62, bz + .62), (0, -q * (.35 + .55 * math.sin(13 * t)), 0)
            E.scale = (1.5,) * 3
        dolly(ease(u), (.6, -.2, 1.25), (-.35, .15, 1.75), (.15, 6, 1.75), (.35, 6, 1.70), lerp(22, 23, u), (.06, -.06))
        return {}
    return anim


def s_grown(S, T):
    """A wide desert morning: over the ridge a tall young man with a rucksack; behind him his shadow on the rock is not his: it is the animal with the sail; he waves with a brush; Ziad beside a signpost of bones shakes his hand."""
    P.air("sand51", 1.4)
    dunes(0, 31, (1.5, 9.0), (-13, 13), .06)
    hb(K.pbr("b_clf", (.62, .34, .12), .95, bump=1.1, bscale=5, col2=(.48, .22, .070), cscale=.8), None, (0, 10.5, 2.0), (12, .8, 2.3), bevel=.10)
    for i in range(6):
        hb(K.pbr("b_cl%d" % (i % 2), ((.46, .20, .060), (.70, .44, .17))[i % 2], .95, bump=.8, bscale=8), None, (0, 9.72, .5 + .72 * i), (12, .06, .10), bevel=.03)
    sm = K.pbr("b_shw", (.17, .075, .024), .98)
    SHD = Spino("croc", "short", "thin", sail=sm, m=sm)
    SHD.ey.E.scale = (.001,) * 3
    f = nizar(1.12)
    BRU = K.empty("bru", (0, 0, 0))
    K.tube("bru", [(0, 0, -.12), (0, 0, .10)], .018, O.WOOD(2), BRU)
    hb(MUST(), BRU, (0, 0, .17), (.045, .020, .07), bevel=.008)
    PO = K.empty("pst", (-3.1, 6.6, 0))
    cyl(O.WOOD(0), PO, (0, 0, .9), .05, 1.8, n=16)
    for i, q in enumerate((1, -1)):
        o = K.tube("pst", [(-.42 * q, -.07, 1.55 - .32 * i), (0, -.07, 1.53 - .32 * i), (.42 * q, -.07, 1.55 - .32 * i)], .065, BONE(), PO, [1.6, .8, 1.6])
        del o
    z = ziad((0, 0, 0))
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        w = seg(u, .0, .52)
        x = lerp(4.6, .55, ease(w))
        st = 8.5 * t * (w < 1)
        f.R.location, f.R.rotation_euler.z = (x, 5.9, .03 + .05 * abs(math.sin(st))), lerp(-.75, -.45, w)
        sh = seg(u, .66, .72)
        wv = math.sin(9 * t)
        A_ = (.48 + .08 * wv, -.18, 1.38) if sh < .5 else (.36, -.20, .80)
        B_ = (-.40, -.24, .70) if sh <= 0 else (-.62, -.30, .86 + .06 * math.sin(14 * t))
        f.pose(t, (-.5, 0), .6, .7, 0, 0, .04 * math.sin(st), .04, 0, lt - 1.7, a=A_, b=B_)
        bpy.context.view_layer.update()
        BRU.location, BRU.rotation_euler = f.B.matrix_world @ Vector((A_[0], A_[1] - .04, A_[2] + .05)), (0, .3 * wv, 0)
        SHD.put(t, (x + 1.65, 9.55, .25), PI, 1.72, .05, (.60, .42, -.05), 0, (0, 0), 1, 9, 0, .08, 0, st if w < 1 else None)
        z.location = (-.95, 5.6, .02)
        zi(T, t, z, (lerp(.40, .58, sh), lerp(-.30, -.20, sh), lerp(1.10, 1.02, sh) + .06 * math.sin(14 * t) * (sh >= 1), .1, .3), (-.52, -.20, 1.26 + .06 * math.sin(3 * t), -.1, .2), 1, yaw=.45, pitch=-.06, lean=.02, brows=1., blink=lt - 1.3)
        dolly(ease(u), (-.6, -.7, 1.15), (.55, -.35, 1.65), (.55, 7, 1.75), (.25, 7, 1.62), lerp(22, 23, u), (.04, -.04))
        return {}
    return anim


def s_news(S, T):
    """The office: Burghi whispers it into the customer's ear-hole through a funnel; the paper ears stand up, the sail unfolds with a flap, the tail wags so hard that shelves fall like dominoes; Burghi hangs a bow of hope on him: a small copper bell."""
    P.air("offi51", 1.4)
    hb(K.pbr("b_wal", (.13, .080, .032), .85, bump=.3, bscale=6), None, (0, 9.4, 2.6), (9, .05, 2.9), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    SV = []
    for i in range(5):
        E = K.empty("shp", (.6 + 1.15 * i, 8.0, 0))
        shelves(0., -.50, .48, (.35, .95, 1.55, 2.15), 85 + i, False, E)
        SV.append(E)
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    HN = K.empty("hrn", (0, 0, 0))
    n, k = 30, 8
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    rr = .03 + .17 * q ** 1.6
    K.mesh("hrn", np.stack([.62 * q, rr * np.cos(a), rr * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, k), S0.TOM(), HN).modifiers.new("s", "SOLIDIFY").thickness = .010
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        jo = ease(seg(u, .44, .56))
        H_ = Sp.put(t, (1.05, 5.9, .12 * abs(math.sin(9 * t)) * jo), PI, 1.42, lerp(.02, .10, jo), (.60, lerp(.18, .60, jo), lerp(-.35, .12, jo)), .5 * jo, (lerp(-.4, .3, jo), lerp(0, .4, jo)), lerp(.8, 1.5, jo), lt - 1.1, lerp(1.4, .4, jo), lerp(.03, .42, jo))
        Sp.B.scale = (1, 1, lerp(.86, 1.0, jo))
        w = Sp.E.matrix_basis @ (H_ + Vector((-.02, -.08, .02)))
        hz = lerp(w.z, w.z, 1)
        bu(T, t, lt, b, lerp(-2.15, -2.35, jo), 5.05, .55, z=.10, look=(.8, .1), wide=1.1 + .3 * jo, brow=.8, tilt=.18 * (1 - jo), arms=(1.6 + .5 * jo, 2.0), blink=lt - 1.6)
        HN.location, HN.rotation_euler = (lerp(-1.62, -1.75, jo), 5.0, lerp(1.35, 1.10, jo)), (0, lerp(PI, PI + .8, jo) + 0 * hz, 0)
        HN.location.x += .55
        for i, E in enumerate(SV):
            g = seg(u, .58 + .055 * i, .70 + .055 * i)
            E.rotation_euler = (0, .42 * g * g, 0)
            E.location.z = .02 * math.sin(40 * t) * (g >= 1) * math.exp(-9 * max(0, u - .70 - .055 * i))
        dolly(ease(u), (-.75, .65, 1.25), (.55, -.05, 1.65), (-1.0, 5.8, 1.30), (.35, 6.0, 1.45), lerp(28, 22, ease(u)), (.05, -.05))
        return {}
    return anim
