"""FILM 52, scene 10: the neighbours of the bottom.

Lines: 0 B did he find anybody down there? | 1 Z he brought a handful of soil up with him... and they looked at it closely! | 2 B burnt soil! what could be in it? | 3 Z very small beings... alive, and not afraid of the heat! | 4 B do they live in an oven?! who are the neighbours? | 5 Z nobody! they were not found outside the hole! | 6 B this is the strangest village in the world! | 7 Z and perhaps they tell us... about life on hot planets! | 8 B I will send them a fridge!"""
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
    import firehole as B0
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "National Geographic"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_knock)), dict(t0=w(1) - .3, f=live(s_scoop)), dict(t0=w(2) - .3, f=live(s_shake)), dict(t0=w(3) - .3, f=live(s_dive)),
            dict(t0=w(4) - .3, f=live(s_oven)), dict(t0=w(5) - .3, f=live(s_fence)), dict(t0=w(6) - .3, f=live(s_bigtoe)), dict(t0=w(7) - .3, f=live(s_worlds)),
            dict(t0=w(8) - .3, f=live(s_fridge))]


def s_knock(S, T):
    """The bottom of the hole: Burghi goes from stone to stone with a door bell under the arm and knocks on each: nobody; behind his back two eyes on short stalks open in the crack of a stone."""
    P.air("pit52", 1.95)
    dunes(-.02, 111, (1.2, 24), (-14, 14), .05, SCORCH())
    X, V_ = np.meshgrid(np.linspace(-11, 11, 90), np.linspace(0, 1, 24))
    K.mesh("wal", np.stack([X, 12.8 + .3 * np.sin(1.7 * X + 4 * V_), -.2 + 6 * V_], -1).reshape(-1, 3), OK.grid(90, 24), SCORCH(), None)
    r = random.Random(16)
    FL = Flames([(r.uniform(-7, 7), r.uniform(9, 12.4), -.03, r.uniform(.5, 1.1)) for _ in range(70)], 51)
    K.light("POINT", (1, 8.4, 1.2), 340, (1, .48, .14), .7)
    st = K.pbr("f_rck", (.20, .105, .045), .95, bump=1.2, bscale=5)
    ST = []
    for x, y, s in ((-1.75, 6.2, .52), (-.15, 6.5, .62), (1.55, 6.1, .56)):
        o = K.prim("ico_sphere", "rck", st, None, loc=(x, y, s * .72), scale=(s, s * .75, s * .85), subdivisions=5)
        ST.append((o, x, y, s))
        hb(K.pbr("f_dor", (.045, .20, .15), .5, coat=.4), None, (x, y - .75 * s, .30), (.13, .03, .22), (-.16, 0, 0), bevel=.02)
        ball(BRAS(), None, (x + .08, y - .75 * s - .045, .30), .018)
    EY = K.empty("pee", (0, 0, -9))
    pe = Eyes(EY, (0, 0, .16), .62, .085)
    for q in (-1, 1):
        K.tube("pee", [(q * .05, .02, 0), (q * .06, .02, .12)], .020, K.pbr("f_gr0", (.52, .36, .050), .3, coat=.8, sss=.25), EY)
    DG = [ring(K.pbr("f_ech", (.72, .55, .20), .6, emit=(1, .7, .25), es=.35, alpha=.65), None, (0, 0, -30), .1, .010, (PI / 2, 0, 0)) for _ in range(3)]
    b = burghi()
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        i = min(2, int(u / .30))
        w = (u - .30 * i) / .30 if u < .90 else 1
        X_ = [-1.25, .42, 1.02]
        x = lerp([-2.9, -1.25, .42][i], X_[i], ease(seg(w, 0, .4)))
        kn = seg(w, .45, .80)
        tr = ease(seg(u, .90, .97))
        lookx = -.6 if i < 2 else .7
        bu(T, t, lt, b, x, 5.05, .1, z=.02 + .05 * abs(math.sin(9 * t)) * (w < .4), look=(lookx * (1 - 1.8 * tr), -.3), wide=1.35, brow=1.0, tilt=(-.10 if i < 2 else .10) * (kn > 0), arms=(1.7, 2.0 + .30 * math.sin(24 * lt) * (0 < kn < 1)) if i < 2 else (2.0 + .30 * math.sin(24 * lt) * (0 < kn < 1), 1.7), blink=lt - 3.1)
        o, sx, sy, s = ST[i]
        for j, g in enumerate(DG):
            e = (2.2 * kn + j / 3) % 1 if 0 < kn < 1 else 0
            g.location = (sx, sy - .75 * s - .14, .42) if e > 0 else (0, 0, -30)
            g.scale = (1 + 3 * e, 1 + 3 * e, 1)
        up = ease(seg(u, .52, .60)) - ease(seg(u, .89, .92))
        EY.location = (-1.80, 5.98, lerp(.55, .84, up))
        pe.put((.9, -.1), .8 + .4 * up, lt - 2.9, .3)
        dolly(ease(u), (-.75, .35, 1.05), (.35, .75, 1.35), (-.65, 6, .82), (.05, 6, .85), lerp(25, 25, u), (-.05, .05))
        return {}
    return anim


def s_scoop(S, T):
    """A hand in a silver glove as big as a bucket lifts a shovel of glowing soil into a jar; the jar rides up the rope; on the rim Ziad takes it with kitchen gloves: hot! from hand to hand; he blows."""
    P.air("nite52", 1.9)
    stars(140, 112, (24, 44))
    n, m = 120, 70
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.0, 26, m))
    ho = np.clip(1 - np.hypot((X - 1.55) / 1.55, (Y - 6.6) / 1.15), 0, 1)
    Z_ = -3.4 * np.clip(ho * 6, 0, 1) + .03 * np.sin(3 * X + 2 * Y) + .015 * np.sin(8 * X - 3 * Y)
    K.mesh("dun", np.stack([X, Y, Z_], -1).reshape(-1, 3), OK.grid(n, m), SCORCH(), None)
    K.light("POINT", (1.55, 6.4, .25), 210, (1, .48, .14), .4)
    r = random.Random(3)
    FL = Flames([(1.55 + 1.2 * math.cos(a), 6.75 + .7 * math.sin(a), -.75, r.uniform(.8, 1.2)) for a in np.linspace(.0, PI, 14)], 52)
    JR = K.empty("jar", (0, 0, 0))
    V.lathe("jar", [(0, 0), (.13, 0), (.15, .03), (.15, .30), (.12, .35), (.12, .39)], GLASS(), JR, n=60)
    V.lathe("jsl", [(0, .015), (.13, .015), (.138, .04), (.138, .18), (.08, .22), (0, .23)], K.pbr("f_emb", (.20, .055, .012), 1., emit=(1, .24, .02), es=.35, bump=1.6, bscale=18), JR, n=60)
    hb(O.WOOD(0), JR, (0, 0, .41), (.10, .10, .03), bevel=.02)
    RP_ = K.tube("rop", [(0, 0, 0)] * 2, .020, MUST(), None)
    for i, (x, z_) in enumerate(((1.0, 1.35), (2.1, 1.35))):
        K.tube("tri", [(x, 6.0, 0), (1.55, 6.35, 2.55)], .045, O.WOOD(1), None)
    K.tube("tri", [(1.55, 7.9, 0), (1.55, 6.35, 2.55)], .045, O.WOOD(1), None)
    PU = cyl(BRAS(), None, (1.55, 6.25, 2.42), .12, .06, (PI / 2, 0, 0), n=50)
    z, C1 = B0.ziad(), Camel()
    GL_ = [ball(S0.TOM(), None, (0, 0, 0), (.095, .085, .11)) for _ in range(2)]
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 9, (i * .618) % 1) for i in range(9)]
    keylight(1.3, (0, 1.9, 1.7))

    def anim(t, lt, u):
        FL.put(t)
        up = ease(seg(u, .06, .36))
        tk = ease(seg(u, .38, .48))
        z.location = (-.42, 5.55, .02)
        jg = seg(u, .50, .82)
        sd = math.sin(2 * PI * 2.0 * jg)
        a = Vector((.36, -.40, 1.12))
        if u < .5:
            tg = Vector((1.05, .30, 1.38))
            h1 = a.lerp(tg, ease(seg(u, .22, .38)) * (1 - tk))
            h2 = Vector((-.30, -.40, 1.12))
        else:
            h1 = a + Vector((0, 0, .06 - .06 * sd))
            h2 = Vector((-.30, -.40, 1.12 + .06 * sd))
        zi(T, t, z, (h1.x, h1.y, h1.z, 0, .3), (h2.x, h2.y, h2.z, 0, .3), 1, yaw=.35 * (1 - tk), pitch=.18 * tk, lean=.04, brows=1.0 + .3 * (jg > 0), blink=lt - 2.6)
        w1, w2 = Vector(z.location) + h1, Vector(z.location) + h2
        GL_[0].location, GL_[1].location = w1, w2
        jp = Vector((1.55, 6.2, lerp(-1.6, 1.30, up)))
        if tk > 0:
            jp = jp.lerp(w1 + Vector((0, -.04, .06)), tk)
        if 0 < jg < 1:
            q = .5 + .5 * math.cos(2 * PI * 2.0 * jg)
            jp = w2.lerp(w1, q) + Vector((0, -.04, .06 + .42 * math.sin(PI * q)))
        elif jg >= 1:
            jp = (w1 + w2) / 2 + Vector((0, -.05, .0))
        JR.location, JR.rotation_euler = jp, (0, .35 * sd * (0 < jg < 1), 0)
        tp = Vector((1.55, 6.2, 2.42))
        A.pts(RP_, [tp, jp + Vector((0, 0, .42)) if tk <= 0 else tp + Vector((0, 0, -.6))])
        PU.rotation_euler = (PI / 2, 6 * up, 0)
        for o, p, c in SM:
            e = (.7 * t + p) % 1
            o.location = jp + Vector((.10 * (c - .5), 0, .45 + .5 * e))
            o.scale = (.02 + .055 * math.sin(PI * e),) * 3
        C1.put(t, (-2.35, 6.3, .02), .15, 1.05, None, .05 * math.sin(2 * t), (.6, .1), lt - 1.8, .5, 1.2, .5)
        dolly(ease(u), (.75, .65, 1.45), (-.45, .85, 1.45), (.75, 6, 1.02), (.0, 6, 1.18), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_shake(S, T):
    """Burghi at a kitchen table: he sifts the soil through a sieve on his white cap: out come a stone, a spoon, a sock; he smells a pinch, his nose glows; he sneezes: a black star on the wall and he looks at us."""
    P.air("film52", 1.6)
    hb(TILE(), None, (0, 7.6, 1.0), (9, .08, 2.0), bevel=0)
    for i in range(13):
        hb(K.pbr("f_grt", (.03, .10, .075), .8), None, (-6 + i, 7.515, 1.0), (.012, .004, 2.0), bevel=0)
    for i in range(4):
        hb(K.pbr("f_grt", (.03, .10, .075), .8), None, (0, 7.515, .6 + .8 * i), (9, .004, .012), bevel=0)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 7.6, 4.0), (9, .08, 1.0), bevel=0)
    hb(O.WOOD(1), None, (0, 5.7, .70), (2.3, .62, .06), bevel=.03)
    so = K.pbr("f_soi", (.060, .030, .014), 1., bump=1.4, bscale=14)
    HP = K.prim("ico_sphere", "hep", so, None, loc=(.70, 5.6, .77), scale=(.50, .32, .20), subdivisions=5)
    SV = K.empty("siv", (0, 0, 0))
    V.lathe("siv", [(.30, 0), (.32, .0), (.32, .15), (.30, .15), (.30, .0)], O.WOOD(0), SV, n=70)
    for i in range(13):
        q = -.27 + .045 * i
        l = math.sqrt(max(0, .30 ** 2 - q * q))
        for e in (0, 1):
            cyl(BRAS(), SV, (0, q, .01) if e == 0 else (q, 0, .01), .004, 2 * l, (0, PI / 2, 0) if e == 0 else (PI / 2, 0, 0), n=6)
    IT = []
    E = K.empty("itm", (0, 0, 0))
    ball(STONE9(), E, (0, 0, 0), (.10, .08, .07))
    IT.append(E)
    E = K.empty("itm", (0, 0, 0))
    ball(STEEL(), E, (-.13, 0, 0), (.065, .045, .02))
    cyl(STEEL(), E, (.05, 0, 0), .012, .26, (0, PI / 2, 0), n=12)
    IT.append(E)
    E = K.empty("itm", (0, 0, 0))
    K.tube("sok", [(0, 0, .18), (0, 0, .04), (.02, -.02, -.02), (.14, -.03, -.04)], .055, S0.TOM(), E, [1.1, 1, 1.05, .8])
    ring(IVOR(), E, (0, 0, .12), .058, .014)
    IT.append(E)
    GR_ = [(ball(so, None, (0, 0, -30), .02), i / 60, (i * .618) % 1, (i * .414) % 1) for i in range(60)]
    b = burghi()
    HT = K.empty("cht", (0, 0, 0))
    V.lathe("cht", [(.30, 0), (.31, .12), (.30, .16)], IVOR(), HT, n=60)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(IVOR(), HT, (.19 * math.cos(a), .19 * math.sin(a), .26), (.16, .16, .15))
    ball(IVOR(), HT, (0, 0, .33), (.17, .17, .13))
    SP_ = []
    r = random.Random(12)
    for i in range(70):
        a, d = r.uniform(0, 2 * PI), abs(r.gauss(0, 1))
        SP_.append((ball(so, None, (0, 0, -30), .1), a, d, r.uniform(.02, .09)))
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        sh = seg(u, .02, .55)
        sv = Vector((.75 + .10 * math.sin(16 * lt) * (0 < sh < 1), 5.35, 1.32))
        SV.location, SV.rotation_euler = sv, (0, .06 * math.sin(16 * lt) * (0 < sh < 1), 0)
        for o, p, c, d in GR_:
            e = (1.6 * lt + p) % 1
            on = 0 < sh < .97
            o.location = (sv.x + .5 * (c - .5), sv.y + .4 * (d - .5), sv.z - .5 * e * e) if on else (0, 0, -30)
            o.scale = (.012 + .012 * c,) * 3
        HP.scale = (.50 + .06 * sh, .32 + .03 * sh, .14 + .10 * sh)
        for i, E in enumerate(IT):
            q = seg(u, .10 + .13 * i, .24 + .13 * i)
            en = Vector((-.10 - .42 * i, 5.42, .83 + .06 * (i == 2)))
            E.location = sv.lerp(en, q) + Vector((0, 0, .05 + .75 * math.sin(PI * q))) if q > 0 else (0, 0, -30)
            E.rotation_euler = (0, 6 * q if q < 1 else 0, .3 * i)
        sm = seg(u, .58, .72)
        sn = seg(u, .80, .84)
        nod = -.14 * ease(sm) * (sn <= 0) + .22 * math.sin(PI * seg(u, .80, .92))
        bu(T, t, lt, b, -.55, 6.45, .15, z=.30, look=(.6, -.6) if u < .74 else (0, 0), wide=1.35 if u < .72 or sn > 0 else .35, brow=1.0, tilt=.04 * math.sin(8 * t), nod=nod, arms=(2.2 + .1 * math.sin(16 * lt) * (0 < sh < 1), 1.8), blink=lt - 2.2)
        M_ = b.matrix_basis
        HT.location, HT.rotation_euler = M_ @ Vector((0, -.02 - .10 * nod, 1.36)), (nod, .05 * math.sin(8 * t), .15)
        for o, a, d, s in SP_:
            q = seg(u, .815, .84)
            o.location = Vector((-.1, 6.0, 1.45)).lerp(Vector((1.35 + .42 * d * math.cos(a), 7.50, 2.0 + .40 * d * math.sin(a) - .25 * seg(u, .86, 1) * (s > .06))), q) if q > 0 else (0, 0, -30)
            o.scale = (s, .012 if q >= 1 else s, s * (1 + 2 * seg(u, .86, 1) * (s > .06)))
        dolly(ease(u), (-.55, .75, 1.65), (.45, .95, 1.55), (.30, 6, 1.15), (.20, 6, 1.32), lerp(25, 24, u), (-.05, .05))
        return {}
    return anim


def _village(k=0):
    """The land inside one grain: hills of soil like dark sponge, glowing cracks."""
    sm = K.pbr("f_spo", (.085, .042, .016), .95, bump=2.2, bscale=7, col2=(.20, .085, .025), cscale=3.)
    n, m = 150, 90
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.4, 20, m))
    Z_ = .10 * np.sin(2.1 * X + Y) + .07 * np.sin(4.3 * X - 2 * Y) + .25 * np.clip((Y - 8.5) / 4, 0, 2) * (1 + np.sin(1.1 * X + .6 * Y)) - .10 * np.exp(-((Y - 5.8) / 1.0) ** 2)
    K.mesh("vil", np.stack([X, Y, Z_ - .05], -1).reshape(-1, 3), OK.grid(n, m), sm, None)
    r = random.Random(20 + k)
    for i in range(16):
        x = r.uniform(-7.5, 7.5)
        y = r.uniform(9.5, 15)
        s = r.uniform(.6, 1.5)
        K.prim("ico_sphere", "vlr", sm, None, loc=(x, y, .3), scale=(s, s * .8, s * r.uniform(.8, 1.5)), rot=(0, 0, r.uniform(0, 3)), subdivisions=4)


def s_dive(S, T):
    """Through the eyepiece into the grain: the picture opens like a door, soil hills, and down there somebody dances: four sausages with short legs do gymnastics between small flames; one wears sun glasses and fans himself with a leaf of ash."""
    P.air("germ52", 1.9)
    _village(0)
    r = random.Random(4)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.0, 11.5), .05, r.uniform(.45, 1.0)) for _ in range(46)], 53)
    K.light("POINT", (.5, 7.6, 1.2), 260, (1, .48, .14), .7)
    GE = [Germ(i % 4, i == 1) for i in range(5)]
    PO = ((-2.0, 5.9, 1.45), (-.75, 5.3, 1.65), (.75, 6.2, 1.45), (2.05, 5.5, 1.55), (.15, 7.3, 1.3))
    FN = K.empty("fan", (0, 0, 0))
    K.mesh("fan", [(0, 0, 0)] + [(.22 * math.sin(a), .0, .06 + .24 * math.cos(a)) for a in np.linspace(-.9, .9, 12)], [(0, i, i + 1) for i in range(1, 12)], OLIV(), FN).modifiers.new("s", "SOLIDIFY").thickness = .012
    n = 90
    a = np.linspace(0, 2 * PI, n)
    IR = K.mesh("iri", np.zeros((2 * n, 3)), OK.grid(n, 2), INK(), None)
    RI = ring(BRAS(), None, (0, 0, -30), 1., .035, (PI / 2, 0, 0))
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        for i, G_ in enumerate(GE):
            x, y, s = PO[i]
            h_ = .22 * abs(math.sin(4.2 * t + PI * (i % 2))) * (i != 1)
            G_.put(t, (x, y, .02), .25 * math.sin(2 * t + i), s, (.4 * math.sin(1.7 * t + i), .1), lt - 1.1 - .45 * i, h_, .5 + .5 * math.sin(8.4 * t + PI * (i % 2)) if i != 1 else .55, 1.15, .4)
        FN.location = (-.75 - .38 * 1.65, 5.3 - .26, .82)
        FN.rotation_euler = (0, -.2 + .5 * math.sin(9 * t), 0)
        q = ease(seg(u, .0, .26))
        R_ = .18 + 3.4 * q
        yy = 2.6
        A.put(IR, np.concatenate([np.stack([R_ * np.cos(a), 0 * a + yy, 1.05 + R_ * np.sin(a)], -1), np.stack([12 * np.cos(a), 0 * a + yy, 1.05 + 12 * np.sin(a)], -1)]) if q < 1 else np.zeros((2 * n, 3)) - 30)
        RI.location = (0, yy - .02, 1.05) if q < .98 else (0, 0, -30)
        RI.scale = (R_, R_, 1)
        dolly(ease(u), (-.55, .10, 1.05), (.55, .55, 1.35), (-.1, 6, 1.02), (.15, 6, .78), lerp(20, 24, u), (-.06, .06))
        return {}
    return anim


def s_oven(S, T):
    """Burghi opens the door of the oven in the kitchen: inside a sitting room: a sausage in an armchair reads by the light of the grill, a second bakes biscuits in the fire place, a picture hangs crooked; they look at him: shut the door, it is cold! the door shuts itself."""
    P.air("film52", 1.45)
    hb(TILE(), None, (0, 8.6, 1.6), (9, .08, 2.8), bevel=0)
    hb(TILE(), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    im = K.pbr("f_ovn", (.40, .10, .035), .3, coat=.7)
    x0 = .75
    hb(im, None, (x0 - 1.42, 6.9, 1.2), (.14, .95, 1.2), bevel=.03)
    hb(im, None, (x0 + 1.42, 6.9, 1.2), (.14, .95, 1.2), bevel=.03)
    hb(im, None, (x0, 6.9, 2.26), (1.42, .95, .22), bevel=.03)
    hb(im, None, (x0, 6.9, .24), (1.42, .95, .24), bevel=.03)
    hb(K.pbr("f_ovi", (.16, .070, .025), .8, bump=.4, bscale=12), None, (x0, 7.85, 1.25), (1.42, .04, 1.0), bevel=0)
    hb(IRON(), None, (x0, 6.9, 2.54), (1.60, 1.02, .05), bevel=.02)
    for i in range(5):
        cyl(BRAS(), None, (x0 - 1.0 + .5 * i, 5.90, 2.27), .075, .07, (PI / 2, 0, 0), n=40, bevel=.01)
    for i in range(8):
        cyl(FM(1), None, (x0, 6.35 + .19 * i, 1.98), .020, 2.5, (0, PI / 2, 0), n=12)
    LI = K.light("AREA", (x0, 6.4, 1.92), 60, (1, .62, .28), 1.4, (x0, 6.8, .5))
    AC = K.empty("arm", (x0 - .58, 6.75, .48))
    am = K.pbr("f_arm", (.050, .24, .17), .8, bump=.5, bscale=30)
    hb(am, AC, (0, 0, .13), (.34, .26, .10), bevel=.05)
    hb(am, AC, (0, .24, .40), (.34, .08, .32), bevel=.06)
    for q in (-1, 1):
        hb(am, AC, (q * .34, -.02, .26), (.07, .26, .15), bevel=.05)
    G1, G2 = Germ(0, True), Germ(2)
    PP = hb(IVOR(), None, (x0 - .58, 6.28, .86), (.19, .008, .12), (-.2, 0, 0), bevel=0)
    for i in range(4):
        hb(INK(), PP, (0, -1.3, .55 - .35 * i), (.75, .1, .05), bevel=0)
    FP = Flames([(x0 + .72 + .11 * i, 7.35, .48, .30 + .08 * (i % 2)) for i in range(5)], 54)
    for q in (-1, 1):
        hb(STONE9(), None, (x0 + .92 + q * .36, 7.4, .72), (.07, .16, .24), bevel=.02)
    hb(STONE9(), None, (x0 + .92, 7.4, 1.0), (.46, .20, .05), bevel=.02)
    PC = K.empty("pic", (x0 + .10, 7.78, 1.45))
    hb(BRAS(), PC, (0, 0, 0), (.26, .025, .20), bevel=.015)
    hb(K.pbr("f_pcl", (.10, .27, .20), .9), PC, (0, -.03, 0), (.22, .006, .16), bevel=0)
    ball(K.pbr("f_pcs", (.70, .36, .05), .8), PC, (.06, -.04, .04), (.06, .006, .06))
    PC.rotation_euler = (0, .16, 0)
    TR_ = hb(IRON(), None, (0, 0, 0), (.20, .12, .012), bevel=.004)
    BC = [ball(K.pbr("f_bis", (.50, .27, .070), .8, bump=.7, bscale=20), None, (0, 0, 0), (.05, .05, .022)) for _ in range(6)]
    DR = K.empty("dor", (x0 - 1.30, 5.92, 0))
    hb(im, DR, (1.30, 0, 1.25), (1.30, .05, .80), bevel=.03)
    hb(K.pbr("f_dgl", (.10, .040, .012), .08, coat=1.), DR, (1.30, -.052, 1.20), (.90, .012, .50), bevel=.02)
    cyl(BRAS(), DR, (1.30, -.14, 1.88), .032, 2.0, (0, PI / 2, 0), n=24)
    b = burghi()
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 60 * (1 + .1 * math.sin(14 * t))
        FP.put(t)
        op = ease(seg(u, .08, .24)) * (1 - ease(seg(u, .88, .95)))
        DR.rotation_euler = (0, 0, -1.75 * op)
        s1 = seg(u, .44, .50)
        G1.put(t, (x0 - .58, 6.70, .60), 0, 1.05, (-.7 * s1, -.6 * (1 - s1)), lt - 2.0, 0, .55 + .5 * s1 * abs(math.sin(7 * t)) * (u < .72), 1, -.5 * s1)
        PP.location.z = .86 - .10 * s1
        wk = math.sin(2.2 * t)
        G2.put(t, (x0 + .42 + .10 * wk, 6.75, .48), -.2, .95, (-.8 * s1 + .3, 0), lt - 1.4, .03 * abs(math.sin(8 * t)), .75, 1, .5 - .8 * s1)
        TR_.location = (x0 + .42 + .10 * wk, 6.42, .98)
        for i, o in enumerate(BC):
            o.location = (TR_.location.x - .12 + .12 * (i % 3), 6.36 + .12 * (i // 3), 1.005)
        k = ease(seg(u, .06, .22))
        bk = ease(seg(u, .86, .94))
        bu(T, t, lt, b, lerp(-.30, -1.55, k) - .25 * bk, 5.15, .55, z=.02, look=(.8, .1), wide=1.3 + .35 * k, brow=1.0 + .3 * k, tilt=.05 * math.sin(3 * t) - .1 * bk, arms=(2.05, 1.7), blink=lt - 3.0)
        dolly(ease(u), (-.95, .25, 1.35), (.35, .35, 1.45), (-.05, 6, 1.18), (.35, 6, 1.22), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_fence(S, T):
    """Cut through the edge of the hole: right the warm village with little lamps, left cold sand to the horizon: a border post with a barrier; the sausage with a suitcase puts one leg over: brr! ice on its foot; it goes home; Ziad looks through a magnifier on the cold side: nothing."""
    P.air("nite52", 1.85)
    stars(160, 113, (24, 44))
    n, m = 140, 60
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.2, 26, m))
    H = .03 * np.sin(3 * X + 2 * Y) + .05 * np.sin(1.1 * X - Y)
    i0 = n // 2 + 1
    K.mesh("dun", np.stack([X[:, :i0], Y[:, :i0], H[:, :i0]], -1).reshape(-1, 3), OK.grid(i0, m), SANDN(), None)
    K.mesh("dun", np.stack([X[:, i0 - 1:], Y[:, i0 - 1:], H[:, i0 - 1:]], -1).reshape(-1, 3), OK.grid(n - i0 + 1, m), SCORCH(), None)
    r = random.Random(8)
    FL = Flames([(r.uniform(.5, 7), r.uniform(7.2, 11), 0, r.uniform(.45, 1.1)) for _ in range(46)], 55)
    K.light("POINT", (2.4, 6.6, 1.2), 230, (1, .48, .14), .6)
    for i, (x, y, s) in enumerate(((1.75, 7.0, .42), (2.75, 6.6, .50), (3.7, 7.2, .45))):
        ball(K.pbr("f_rck", (.20, .105, .045), .95, bump=1.2, bscale=5), None, (x, y, .30 * s), (s, s * .8, s * .95))
        hb(glow("f_yw", (1, .62, .20), 1.4), None, (x, y - .78 * s, .55 * s), (.06, .02, .06), bevel=.01)
    PB = K.empty("bar", (.28, 5.7, .0))
    cyl(MUST(), PB, (0, 0, .42), .06, .84, n=30)
    BR_ = K.empty("brr", (0, -.09, .70), PB)
    for i in range(8):
        cyl((RED(), IVOR())[i % 2], BR_, (-.12 - .22 * i, 0, 0), .040, .22, (0, PI / 2, 0), n=24)
    ball(RED(), BR_, (.20, 0, 0), (.13, .07, .10))
    G1 = Germ(0)
    SC = K.empty("sui", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, .12), (.15, .07, .11), bevel=.03)
    K.tube("sui", [(-.05, 0, .23), (0, 0, .28), (.05, 0, .23)], .012, LEATHER(), SC)
    IC_ = [ball(K.pbr("f_ice", (.42, .52, .42), .1, coat=1.), None, (0, 0, -30), (.07, .07, .05)) for _ in range(5)]
    z = B0.ziad()
    LN = K.empty("mag", (0, 0, 0))
    ring(BRAS(), LN, (0, 0, .26), .17, .020, (PI / 2, 0, 0))
    cyl(GLASS(), LN, (0, 0, .26), .16, .012, (PI / 2, 0, 0), n=50)
    cyl(O.WOOD(0), LN, (0, 0, -.02), .024, .22, n=20)
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        w1, ov, bk = ease(seg(u, .0, .22)), ease(seg(u, .26, .38)), ease(seg(u, .56, .82))
        up = ease(seg(u, .14, .24)) * (1 - ease(seg(u, .70, .80)))
        BR_.rotation_euler = (0, 1.25 * up, 0)
        x = lerp(2.3, .85, w1) - .52 * ov + 1.7 * bk
        shv = .02 * math.sin(38 * t) * (.38 < u < .60)
        G1.put(t, (x + shv, 5.05, .02), 0, 1.55, (-.8 + 1.6 * bk, -.2 * ov), lt - 2.0, .05 * abs(math.sin(9 * t)) * (w1 < 1 or 0 < bk < 1), .3 + .7 * (.40 < u < .60), 1.1 + .4 * (.38 < u < .6), .3 + .6 * (.38 < u < .6))
        SC.location = (x + (.62 if bk <= 0 else -.62), 4.85, .10)
        for i, o in enumerate(IC_):
            q = seg(u, .36 + .02 * i, .42 + .02 * i) * (1 - seg(u, .66, .74))
            o.location = (x - .26 + .075 * (i % 3) + shv, 4.93 - .04 * (i // 3), .05 + .06 * (i // 3)) if q > 0 else (0, 0, -30)
            o.scale = (.08 * q + .001, .07 * q + .001, .06 * q + .001)
        z.location = (-1.75, 5.7, .02)
        h1 = Vector((.34 + .16 * math.sin(1.5 * t), -.52, .92))
        zi(T, t, z, (h1.x, h1.y, h1.z, -.4, .15), (-.30, -.19, .98, 1.05, .35), 1, yaw=.10 * math.sin(1.5 * t) - .1, pitch=.24, lean=.12, brows=1.0, blink=lt - 2.6)
        LN.location, LN.rotation_euler = Vector(z.location) + h1 + Vector((0, -.05, .02)), (-.25, .3, 0)
        dolly(ease(u), (.65, .55, 1.25), (-.35, .65, 1.45), (.15, 6, .92), (-.10, 6, 1.0), lerp(24, 25, u), (.05, -.05))
        return {}
    return anim


def s_bigtoe(S, T):
    """The village square: a lamp, a well, a baker; everybody waves; then the light goes, and from above comes a black tyre as big as a house: Burghi has parked; the sausages lift it with a jack and hang their washing on the spokes."""
    P.air("germ52", 1.95)
    _village(1)
    r = random.Random(14)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.5, 11.5), .05, r.uniform(.45, 1.0)) for _ in range(40)], 56)
    K.light("POINT", (-.5, 7.8, 1.3), 260, (1, .48, .14), .7)
    for i, (x, y, s, c) in enumerate(((-2.7, 7.0, .72, 0), (-1.2, 7.9, .80, 1), (2.75, 7.2, .78, 0), (3.9, 6.4, .62, 1))):
        ball(K.pbr("f_hs%d" % c, ((.36, .20, .065), (.12, .22, .09))[c], .9, bump=1., bscale=8), None, (x, y, .30 * s), (s * .85, s * .8, s))
        hb(PETR(), None, (x, y - .78 * s, .28 * s), (.13, .05, .22), (-.2, 0, 0), bevel=.03)
        for q in (-1, 1):
            hb(glow("f_yw", (1, .62, .20), 1.4), None, (x + q * .36 * s, y - .70 * s, .62 * s), (.06, .03, .07), (-.4, 0, q * .3), bevel=.01)
        cyl(STONE9(), None, (x + .25 * s, y, 1.22 * s), .06, .32, n=20)
    WH = K.empty("whl", (0, 0, 0))
    K.prim("torus", "whl", K.pbr("f_tyr", (.022, .017, .013), .85, bump=1., bscale=10), WH, rot=(PI / 2, 0, 0), major_radius=1.55, minor_radius=.42, major_segments=120, minor_segments=40)
    for i in range(44):
        a = 2 * PI * i / 44
        hb(K.pbr("f_tyr", (.022, .017, .013), .85), WH, (1.96 * math.cos(a), 0, 1.96 * math.sin(a)), (.035, .30, .055), (0, -a, 0), bevel=.012)
    cyl(BRAS(), WH, (0, 0, 0), .26, .46, (PI / 2, 0, 0), n=50, bevel=.04)
    for i in range(12):
        a = PI * i / 6
        K.tube("whl", [(.2 * math.cos(a), 0, .2 * math.sin(a)), (1.25 * math.cos(a), 0, 1.25 * math.sin(a))], .022, STEEL(), WH)
    GE = [Germ(i % 4, i == 3) for i in range(5)]
    PO = [(-1.75, 5.0, 1.15), (-.75, 5.6, 1.05), (.55, 4.8, 1.15), (1.9, 5.3, 1.1), (2.9, 5.7, 1.05)]
    LNE = K.tube("lin", [(0, 0, 0)] * 9, .010, IVOR(), None)
    WS = []
    for i in range(5):
        E = K.empty("wsh", (0, 0, -30))
        c = (S0.TOM(), MUST(), OLIV(), PETR(), IVOR())[i]
        if i % 2:
            hb(c, E, (0, 0, -.14), (.09, .010, .14), bevel=.01)
        else:
            K.tube("wsh", [(0, 0, 0), (0, 0, -.14), (-.02, 0, -.20), (-.10, 0, -.22)], .045, c, E, [1, 1, 1.1, .8])
        WS.append(E)
    keylight(1.4, (0, 1.9, 1.9))

    def anim(t, lt, u):
        FL.put(t)
        dn = seg(u, .30, .40)
        zz = lerp(8, 1.95, dn ** 2) + .10 * math.sin(PI * seg(u, .40, .46))
        WH.location, WH.rotation_euler = (.55, 7.0, zz), (0, .05 * math.sin(2 * t), 0)
        jmp = math.sin(PI * seg(u, .39, .47))
        dk = seg(u, .22, .32)
        for i, G_ in enumerate(GE):
            x, y, s = PO[i]
            G_.put(t, (x, y, .02), (.5 - .25 * i) * .4, s, (0 if dk <= 0 else (.55 - x) * .25, .1 + .9 * dk * (1 - dn)), lt - 1.2 - .4 * i, .45 * jmp + .04 * abs(math.sin(7 * t + i)), (.6 + .4 * math.sin(9 * t + i)) if u < .24 or u > .55 else .1, 1.1 + .5 * dk * (u < .55), .3 + .5 * dk * (u < .55))
        li = ease(seg(u, .56, .68))
        p0, p1 = Vector((-.95, 6.45, 1.55)), Vector((2.05, 6.45, 1.70))
        A.pts(LNE, [p0.lerp(p0.lerp(p1, i / 8), li) + Vector((0, 0, -.18 * math.sin(PI * i / 8) * li)) if li > 0 else Vector((0, 0, -30)) for i in range(9)])
        for i, E in enumerate(WS):
            q = seg(u, .68 + .04 * i, .72 + .04 * i)
            f = (i + 1) / 6
            E.location = p0.lerp(p1, f) + Vector((0, -.03, -.18 * math.sin(PI * f))) if q > 0 else (0, 0, -30)
            E.scale = (max(.001, q),) * 3
            E.rotation_euler = (.15 * math.sin(3 * t + i), .10 * math.sin(2.4 * t + i), 0)
        sh = .03 * math.exp(-14 * max(0, u - .40)) * math.sin(60 * lt) * (u > .40)
        k = ease(u)
        cam((lerp(-.65, .45, k), lerp(-.10, .35, k), lerp(.95, 1.25, k) + sh), (lerp(-.2, .35, k), 6, lerp(.95, 1.15, k) + sh), lerp(23, 23, k), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_worlds(S, T):
    """A sky full of small glowing worlds like fruit on a tree; on a rocket of a tin can ride three sausages in goggles from one to the next; Ziad plucks one, warms his hands on it and hangs it back."""
    P.air("nite52", 1.75)
    stars(380, 114, (24, 44))
    dunes(-.02, 115, (1.2, 20), (-14, 14), .08, SCORCH())
    r = random.Random(17)
    K.tube("trk", [(1.9, 7.6, -.1), (1.7, 7.6, 1.0), (1.95, 7.6, 1.9), (1.6, 7.6, 2.8)], .15, BARK(), None, [1.6, 1.1, .9, .5])
    BRN = ((1.70, 1.3, -.9, 2.2), (1.85, 1.7, 3.6, 2.5), (1.9, 2.0, .2, 3.0), (1.7, 2.5, 3.0, 3.3), (1.6, 2.7, 1.1, 3.55))
    WO = []
    for i, (x0, z0, x1, z1) in enumerate(BRN):
        K.tube("brn", [(x0, 7.6, z0), ((x0 + x1) / 2, 7.55, (z0 + z1) / 2 + .18), (x1, 7.5, z1)], .06, BARK(), None, [1.2, .8, .35])
        for q in (.62, 1.0):
            WO.append((lerp(x0, x1, q), 7.45, lerp(z0, z1, q) - .32 + .1 * (q < 1), r.uniform(.17, .27)))
    COL = ((.50, .11, .015), (.60, .30, .035), (.16, .10, .045), (.34, .045, .015), (.44, .20, .05))
    WM = []
    for i, (x, y, z_, s) in enumerate(WO):
        c = COL[i % 5]
        o = ball(K.pbr("f_wl%d" % (i % 5), c, .8, bump=1.2, bscale=3.4, emit=tuple(min(1, 2 * v) for v in c), es=.30, col2=tuple(.45 * v for v in c), cscale=2.4), None, (x, y, z_), s)
        K.tube("stm", [(x, y, z_ + s), (x, y, z_ + s + .12)], .008, OLIV(), None)
        if i % 4 == 1:
            g = ring(K.pbr("f_rg", (.62, .46, .20), .8), o, (0, 0, 0), 1.55, .16, (.4, .3, 0))
            g.scale.z = .08
        WM.append(o)
    CN = K.empty("can", (0, 0, 0))
    cyl(STEEL(), CN, (0, 0, 0), .20, .75, (0, PI / 2, 0), n=60, bevel=.02)
    for q in (-1, 0, 1):
        ring(STEEL(), CN, (.17 * q, 0, 0), .203, .008, (0, PI / 2, 0))
    cyl(S0.TOM(), CN, (0, 0, 0), .206, .28, (0, PI / 2, 0), n=60)
    K.prim("cone", "can", S0.TOM(), CN, loc=(-.53, 0, 0), rot=(0, -PI / 2, 0), radius1=.20, radius2=.02, depth=.32, vertices=50)
    FC = Flames([(0, 0, 0, .30), (0, 0, 0, .22), (0, 0, 0, .22)], 57)
    GE = [Germ((0, 2, 3)[i], True, CN) for i in range(3)]
    z = B0.ziad()
    HW = ball(K.pbr("f_wlh", (.60, .24, .030), .8, bump=1.2, bscale=3.4, emit=(1, .42, .05), es=.40, col2=(.30, .07, .015), cscale=2.4), None, (0, 0, 0), .20)
    LI = K.light("POINT", (0, 0, 0), 14, (1, .55, .18), .1)
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        a = lerp(-.5, 5.4, u)
        p = Vector((1.1 + 2.1 * math.cos(a), 6.6 - .75 * math.sin(a), 3.02 + .30 * math.sin(1.7 * a)))
        d = Vector((-math.sin(a), 0, 0)).x
        CN.location = p
        CN.scale = (.85 if d < 0 else -.85, .85, .85)
        CN.rotation_euler = (0, .20 * math.cos(1.7 * a), 0)
        for i, G_ in enumerate(GE):
            G_.put(t, (-.26 + .26 * i, 0, .16), 0, .62, (-.4, .1), lt - 1.3 - .5 * i, .02 * abs(math.sin(9 * t + i)), .6 + .4 * math.sin(8 * t + i), 1, .4)
        e = p + Vector((.40 if d < 0 else -.40, 0, -.04))
        for i in range(3):
            FC.P[i, :3] = (e.x + (.10 * i if d < 0 else -.10 * i), e.y, e.z - .10 + .05 * (i % 2))
        FC.put(t, 1)
        for i, o in enumerate(WM):
            o.rotation_euler = (0, 0, .5 * t + i)
        g, bk = ease(seg(u, .12, .28)), ease(seg(u, .78, .92))
        k = g * (1 - bk)
        z.location = (-.95, 6.1, .02)
        hi, lo = Vector((.55, .10, 1.92)), Vector((.15, -.44, .98))
        h1 = hi.lerp(lo, k)
        r1 = ease(seg(u, .0, .10))
        h1 = Vector((.30, -.19, .98)).lerp(h1, r1)
        wb = .02 * math.sin(6 * t) * k
        zi(T, t, z, (h1.x, h1.y, h1.z + wb, -.3 + .3 * k, .3), (lerp(-.30, -.13, k), lerp(-.19, -.42, k), lerp(.98, .97, k) - wb, 1.05 - k, .35), 1, yaw=.30 * (1 - k), pitch=lerp(-.25, .20, k), brows=1.0, blink=lt - 2.5)
        hp = Vector(z.location) + Vector((.0, -.47, 1.15))
        HW.location = Vector((-.36, 6.15, 2.08)).lerp(hp, k)
        HW.rotation_euler = (0, 0, 1.2 * t)
        LI.location = HW.location + Vector((0, -.35, .05))
        dolly(ease(u), (-.75, .35, 1.55), (.45, .65, 1.75), (.30, 6, 1.75), (.45, 6, 1.80), lerp(22, 23, u), (.06, -.05))
        return {}
    return anim


def s_fridge(S, T):
    """A fridge on a parachute of a table cloth sinks into the village; Burghi rides on it with a ribbon; it lands, the door opens, a small snowstorm comes out: everybody runs; one sausage in a scarf goes in, closes the door from inside and turns the light off."""
    P.air("germ52", 1.95)
    _village(2)
    r = random.Random(24)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.3, 11.5), .05, r.uniform(.45, 1.0)) for _ in range(40)], 58)
    K.light("POINT", (.5, 7.6, 1.3), 260, (1, .48, .14), .7)
    FR = K.empty("fri", (0, 0, 0))
    fm = K.pbr("f_frg", (.62, .50, .27), .2, coat=.9)
    hb(fm, FR, (-.50, .30, .95), (.05, .38, .95), bevel=.03)
    hb(fm, FR, (.50, .30, .95), (.05, .38, .95), bevel=.03)
    hb(fm, FR, (0, .30, 1.87), (.50, .38, .05), bevel=.03)
    hb(fm, FR, (0, .30, .07), (.50, .38, .07), bevel=.03)
    hb(IVOR(), FR, (0, .64, .95), (.48, .03, .88), bevel=0)
    for z_ in (.62, 1.18):
        hb(GLASS(), FR, (0, .32, z_), (.45, .30, .010), bevel=0)
    for i in range(3):
        ball((S0.TOM(), OLIV(), MUST())[i], FR, (-.26 + .26 * i, .25, 1.28), (.09, .09, .095))
        cyl((MUST(), PETR(), S0.TOM())[i], FR, (-.26 + .26 * i, .30, .75), .07, .24, n=30, bevel=.01)
    LF = K.light("POINT", (0, .10, 1.60), 0, (1, .92, .72), .05)
    LF.parent = FR
    DR = K.empty("frd", (-.52, -.09, 0), FR)
    hb(fm, DR, (.52, -.03, .96), (.53, .045, .93), bevel=.04)
    hb(BRAS(), DR, (.95, -.10, 1.05), (.022, .03, .22), bevel=.01)
    b = burghi()
    PA = K.mesh("par", np.zeros((40 * 10, 3)), OK.grid(40, 10), S0.TOM(), None)
    PA.modifiers.new("s", "SOLIDIFY").thickness = .02
    A2, Q2 = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 10))
    CO_ = [K.tube("cor", [(0, 0, 0)] * 2, .010, IVOR(), None) for _ in range(6)]
    GE = [Germ(i % 4, i == 2) for i in range(4)]
    SF = ring(OLIV(), None, (0, 0, -30), .2, .05)
    SN = [(ball(IVOR(), None, (0, 0, -30), .03), r.uniform(-1, 1), r.random(), r.uniform(-1, 1), r.random()) for _ in range(70)]
    keylight(1.4, (0, 1.9, 1.9))

    def anim(t, lt, u):
        FL.put(t)
        dn = seg(u, .0, .34)
        zz = lerp(3.0, .02, dn) + .05 * math.sin(PI * seg(u, .34, .40))
        sw = .07 * math.sin(2.2 * t) * (1 - seg(u, .30, .36))
        fx = .45
        FR.location, FR.rotation_euler = (fx, 6.1, zz), (0, sw, 0)
        op = ease(seg(u, .44, .52)) * (1 - ease(seg(u, .82, .88)))
        DR.rotation_euler = (0, 0, -1.9 * op)
        LF.data.energy = 16 * op if u < .90 else 0
        top = Vector((fx + 1.9 * math.sin(sw), 6.3, zz + 1.92))
        bu(T, t, lt, b, top.x, 6.05, 0, z=top.z, look=(0, -.4) if u < .8 else (0, 0), wide=1.35, brow=1.0, tilt=sw + .04 * math.sin(3 * t), arms=(2.5 - .5 * seg(u, .4, .5), 2.5 - .5 * seg(u, .4, .5) + .2 * math.sin(8 * t)), blink=lt - 2.7)
        fo = ease(seg(u, .34, .48))
        cz = lerp(top.z + 1.95, .5, fo)
        cx = top.x + 1.9 * fo
        R_ = 1.25 * (1 - .2 * fo)
        A.put(PA, np.stack([cx + R_ * Q2 * np.cos(A2) * (1 + .04 * np.sin(8 * A2)), 6.5 + .8 * fo + .8 * R_ * Q2 * np.sin(A2), cz + (.62 * (1 - .75 * fo)) * (1 - Q2 ** 2) + .04 * np.sin(6 * A2 + 3 * t) * Q2 - .42 * fo], -1).reshape(-1, 3))
        for i, o in enumerate(CO_):
            a = 2 * PI * i / 6
            A.pts(o, [(cx + R_ * math.cos(a), 6.5 + .8 * R_ * math.sin(a), cz), (top.x + .35 * (1 if math.cos(a) > 0 else -1), 6.4, top.z - .1)] if fo <= 0 else [(0, 0, -30), (0, 0, -31)])
        rn = ease(seg(u, .52, .62))
        for i, G_ in enumerate(GE):
            x, y, s = ((-2.2, 5.2, 1.2), (-1.0, 5.7, 1.1), (2.15, 5.3, 1.2), (1.75, 4.7, 1.0))[i]
            if i < 3:
                G_.put(t, (x + (-1.5 if x < 0 else 1.5) * rn, y, .02), 0, s, ((fx - x) * .3 * (1 - rn), .8 * (1 - dn)), lt - 1.2 - .5 * i, .05 * abs(math.sin(9 * t + i)) + .06 * abs(math.sin(14 * t)) * (0 < rn < 1), .7 + .3 * math.sin(8 * t + i), 1.1 + .4 * rn, .5)
            else:
                w = ease(seg(u, .58, .76))
                q = Vector((2.9, 4.6, .02)).lerp(Vector((.45, 5.1, .02)), min(1, w * 1.6)) if w < .625 else Vector((.45, 5.1, .02)).lerp(Vector((.45, 6.15, .15)), (w - .625) / .375)
                G_.put(t, q, 0, .95, (-.6 * (w < .6), 0), lt - 3.0, .05 * abs(math.sin(10 * t)) * (0 < w < 1), .2, 1, .2)
                SF.location = (q.x, q.y - .02, q.z + .20)
                SF.scale = (.95, .80, .75)
        for o, a, p, c, d in SN:
            e = (1.1 * lt + p) % 1
            on = .50 < u < .84
            o.location = (fx + (.3 + 1.7 * e) * a, 5.7 - 1.3 * e * d, .5 + 1.2 * d + .25 * math.sin(5 * e + 6 * c) - .5 * e * e) if on else (0, 0, -30)
            o.scale = (.016 + .018 * d,) * 3
        k = ease(u)
        cam((lerp(-.65, .45, k), lerp(-.30, .55, k), lerp(1.75, 1.25, k)), (lerp(.25, .35, k), 6, lerp(2.15, 1.35, k)), lerp(21, 23, k), roll=lerp(-.05, .05, u))
        return {}
    return anim
