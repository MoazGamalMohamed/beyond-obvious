"""FILM 53, scene 5: meat in the post

Lines: 0 B and how do we know the kitchen? do we ask the cat? | 1 Z no! they put the pieces into jars and sent them to the scholars! | 2 B meat in the post?! poor postman! | 3 Z and big newspapers wrote about it! | 4 B and what did the scholars say? did they agree? | 5 Z no! each one said something else! | 6 B we need a menu... I mean a list of suspects! | 7 Z I have three kitchens: jelly... frogs... and a planet! | 8 B a planet?! I want a table by the window!"""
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
    from firehole import Blaze, Camel, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, phone, rig, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import skymeat as M3
    from skymeat import BONEW, FAT, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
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
SOURCES = [(1, 1, "Scientific American"), (3, 3, "Atlas Obscura"), (5, 5, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lamp)), dict(t0=w(1) - .3, f=live(s_train)), dict(t0=w(2) - .3, f=live(s_post)), dict(t0=w(3) - .3, f=live(s_press)),
            dict(t0=w(4) - .3, f=live(s_doorp)), dict(t0=w(5) - .3, f=live(s_tug)), dict(t0=w(6) - .3, f=live(s_menu)), dict(t0=w(7) - .3, f=live(s_pots)),
            dict(t0=w(8) - .3, f=live(s_window))]


def s_lamp(S, T):
    """A dark room, one lamp on a cord, a table: Burghi as a detective questions the cat; she licks her paw; she taps the lamp: it swings round and shines into his own face; he puts up both hands."""
    P.air("spac53", 1.7)
    room(0, 7.6)
    table(0, 4.8, .85, .42, .66)
    LM = K.empty("lmp", (0, 4.9, 3.4))
    K.tube("lcd", [(0, 0, 0), (0, 0, -1.05)], .012, INK(), LM)
    V.lathe("lsh", [(.045, -1.0), (.07, -1.06), (.27, -1.26), (.285, -1.27), (.26, -1.255), (.05, -1.05)], PETR(), LM, n=60)
    ball(glow("g_blb", (1, .80, .40), 1.6), LM, (0, 0, -1.22), .075)
    LI = K.light("SPOT", (0, 4.9, 2.1), 150, (1, .80, .46), .12)
    LI.data.spot_size, LI.data.spot_blend = 1.35, .5
    CT = Cat()
    b = burghi()
    cyl(O.WOOD(2), None, (.95, 5.15, .30), .24, .60, n=40)
    NB = hb(L0.PAPR(), None, (-.25, 4.66, .672), (.13, .09, .010), (0, 0, .2), bevel=.002)
    keylight(.55, (0, 1.4, 1.8))

    def anim(t, lt, u):
        k = seg(u, .56, 1.0)
        sw = .10 * math.sin(2.2 * t) * (1 - min(1, 5 * k)) + (-.62 * ease(seg(u, .56, .70)) + .10 * math.sin(9 * t) * math.exp(-6 * k) * (k > 0))
        LM.rotation_euler = (0, -sw, 0)
        d = Matrix.Rotation(-sw, 3, "Y") @ Vector((0, 0, -1.25))
        LI.location = Vector((0, 4.9, 3.4)) + d
        LI.rotation_euler = (0, -sw * 1.2, 0)
        tp = math.sin(PI * seg(u, .50, .62))
        CT.put(t, (.95, 5.12, .60), -.35, 1.30, (-.6, .1), .85, lt - 1.6, .2 + .5 * (u > .6), -.05, 0 if .45 < u < .66 else .8 * (u < .45), 0, -.25 + .1 * tp)
        ov = ease(seg(u, .60, .70))
        bu(T, t, lt, b, -.95 - .12 * ov, 5.15, .45, z=.02, look=(.8, -.1) if u < .6 else (.3, .5), wide=.85 + .8 * ov, brow=-.6 + 1.7 * ov, tilt=.10 * math.sin(2 * t) * (1 - ov), nod=.10 * (1 - ov) - .15 * ov, arms=(1.4 + 1.5 * ov, 1.4 + 1.5 * ov), blink=lt - 1.2)
        dolly(ease(u), (-.55, .95, 1.45), (.35, .85, 1.70), (0, 5.5, 1.32), (0, 5.5, 1.28), lerp(24, 26, u), (.06, -.05))
        return {}
    return anim


def _train(par=None):
    """A small steam engine, 1.5 long, runs to +x. Returns (E, wheels, chimney point)."""
    E = K.empty("trn", (0, 0, 0), par)
    g, bk = K.pbr("g_eng", (.040, .170, .135), .3, coat=1.), K.pbr("g_irn", (.045, .042, .034), .55, .35, bump=.6, bscale=30)
    hb(bk, E, (0, 0, .24), (.74, .22, .05), bevel=.01)
    cyl(g, E, (.20, 0, .50), .22, .90, (0, PI / 2, 0), n=60)
    cyl(bk, E, (.68, 0, .50), .205, .08, (0, PI / 2, 0), n=60)
    ball(glow("g_blb", (1, .80, .40), 1.6), E, (.74, 0, .56), .055)
    for x in (-.12, .22, .52):
        ring(BRAS(), E, (x, 0, .50), .222, .012, (0, PI / 2, 0))
    V.lathe("chm", [(.075, .68), (.065, .95), (.11, 1.10), (.12, 1.12), (.09, 1.12)], bk, E, n=40).location.x = .50
    ball(BRAS(), E, (.08, 0, .74), (.10, .10, .12))
    hb(MUST(), E, (-.52, 0, .58), (.21, .24, .30), bevel=.02)
    hb(g, E, (-.52, 0, .91), (.27, .29, .035), bevel=.02)
    for q in (-1, 1):
        hb(INK(), E, (-.52, q * .238, .68), (.11, .008, .11), bevel=.004)
    K.mesh("cow", [(.74, -.24, .06), (.74, .24, .06), (.74, 0, .30), (.98, 0, .06)], [(0, 3, 2), (1, 2, 3), (0, 1, 3)], RED(), E, smooth=False)
    WH = []
    for x, r in ((.50, .13), (.14, .19), (-.34, .19)):
        for q in (-1, 1):
            e = K.empty("whl", (x, q * .25, r), E)
            ring(RED(), e, (0, 0, 0), r - .02, .022, (PI / 2, 0, 0))
            for k in range(3):
                hb(RED(), e, (0, 0, 0), (r - .03, .010, .012), (0, PI * k / 3, 0), bevel=0)
            WH.append((e, r))
    return E, WH


def _rails(y, w=.25, x=14, z=0.):
    for q in (-1, 1):
        hb(STEEL(), None, (0, y + q * w, z + .02), (x, .018, .022), bevel=0)
    for i in range(int(x * 4)):
        hb(O.WOOD(1), None, (-x + .25 + .5 * i, y, z - .005), (.055, w + .13, .02), bevel=.004)


def s_train(S, T):
    """A small steam train runs through the yard; on every open wagon stand jars with a piece in honey-coloured spirit; Ziad presses the last cork in and puts the jar on the passing wagon; the steam makes rings; the cat travels on the last wagon, nose at the glass."""
    P.air("yard53", 1.6)
    h = yard(51, (-4.6, 13.5), .3, ((4.8, 12.5, 1.4, 1), (7.2, 15, 1.6, 2)), ((-9, 9, 10.8),))
    _rails(5.3)
    E, WH = _train()
    WG = []
    for i in range(4):
        w = K.empty("wgn", (-1.35 - 1.12 * i, 0, 0), E)
        hb(O.WOOD(1 + i % 2), w, (0, 0, .26), (.48, .26, .035), bevel=.01)
        hb(O.WOOD(0), w, (-.56, 0, .22), (.09, .03, .02), bevel=0)
        for x in (-.30, .30):
            for q in (-1, 1):
                e = K.empty("whl", (x, q * .25, .11), w)
                ring(RED(), e, (0, 0, 0), .09, .018, (PI / 2, 0, 0))
                hb(RED(), e, (0, 0, 0), (.08, .010, .012), bevel=0)
                WH.append((e, .11))
        js = []
        if i < 3:
            for j, x in enumerate((-.28, .04, .34)):
                if i == 1 and j == 1:
                    continue
                J_, p = mjar((i + j) % 4, w, 1.0)
                J_.location = (x, 0, .295)
                js.append((J_, p))
        WG.append((w, js))
    JZ, pz = mjar(0, None, 1.0, lid=False)
    CK = V.lathe("crk", [(0, .335), (.095, .335), (.105, .40), (0, .405)], K.pbr("g_crk", (.52, .34, .15), .9, bump=1.2, bscale=40), None, n=40)
    CT = Cat(WG[3][0])
    PF = [Puff(9, (.78, .70, .48), .55, 20 + i) for i in range(6)]
    z = ziad()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        x = lerp(-1.2, 4.9, u)
        E.location = (x, 5.3, .03 + .008 * abs(math.sin(16 * t)))
        for e, r_ in WH:
            e.rotation_euler = (0, x / r_, 0)
        for i, (w, js) in enumerate(WG):
            for j, (J_, p) in enumerate(js):
                J_.rotation_euler = (0, .05 * math.sin(17 * t + 2 * i + j), 0)
                p.rotation_euler = (.2 * math.sin(3 * t + j), .3 * math.sin(2 * t + i + j), t * .5)
        CT.put(t, (.05, 0, .30), PI / 2, .80, (.0, .1), 1.2, lt - 2.2, .8, .1 * math.sin(5 * t), 0, 0, 0)
        for i, p in enumerate(PF):
            q = (u * 2.6 + i / 6) % 1
            born = u - q / 2.6
            p.put(q, (lerp(-1.2, 4.9, born) + .50, 5.3, 1.35 + .9 * q), .40, 1.)
        z.location = (.85, 6.15, .02)
        tgt = Vector((x - 1.35 - 1.12 + .04, 5.3, .33))
        up = Vector((.55, 5.72, 1.02))
        u1 = .58
        xs = lerp(-1.2, 4.9, u1) - 2.43
        gv = ease(seg(u, u1 - .12, u1))
        p = up.lerp(Vector((xs, 5.3, .33)), gv) + Vector((0, 0, .22 * math.sin(PI * gv))) if u < u1 else tgt
        JZ.location = p
        ck = ease(seg(u, .10, .20))
        CK.location = p + Vector((.0, 0, .32 * (1 - ck))) if u > .02 else p + Vector((0, 0, .32))
        a, c = p - Vector(z.location), Vector(CK.location) + Vector((0, 0, .42)) - Vector(z.location)
        if u < u1:
            zi(T, t, z, (a.x + .15, a.y - .02, a.z + .15, -.4, .1), (c.x - .02, c.y - .03, c.z + .02, -.9, .1), 1, yaw=-.20, pitch=.12, lean=.10 * gv, brows=.7, blink=lt - 1.6)
        else:
            zi(T, t, z, (.42, -.30, 1.62 + .06 * math.sin(9 * t), -.6, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, pitch=-.02, brows=.9, blink=lt - 3.2)
        dolly(ease(u), (-.65, .75, 1.25), (.35, 1.15, 1.45), (-.05, 6, .92), (.25, 6, .95), lerp(22, 25, u), (-.04, .04))
        return {}
    return anim


def s_post(S, T):
    """The postman walks along with a peg on his nose and a jar under his arm; behind him in step come five cats of different size; he stops, they stop and look at the clouds; he walks on, they walk on."""
    P.air("noon53", 1.6)
    yard(52, None, 0, ((-5.4, 12.5, 1.4, 2), (6.2, 14, 1.5, 1), (1.6, 17, 1.7, 2)), ((-14, 14, 9.6),))
    for i in range(26):
        ball(STONE9(), None, (-8 + .62 * i, 5.0 + .22 * math.sin(3.1 * i), -.01), (.24, .16, .035))
    f = postman(1.0)
    PG = K.empty("peg", (.0, -.30, .16), f.H)
    for q in (-1, 1):
        hb(MUST(), PG, (q * .028, -.02, -.03), (.014, .085, .020), (0, 0, q * .15), bevel=.004)
    J_, p = mjar(0, None, .95)
    CS = [(Cat(), s, d) for s, d in ((1.05, .95), (.85, 1.62), (1.15, 2.40), (.62, 3.05), (.78, 3.62))]
    keylight(1.4, (0, 1.4, 1.7))

    def anim(t, lt, u):
        stop = seg(u, .44, .50) * (1 - seg(u, .70, .74))
        x = lerp(-.1, .75, seg(u, 0, .47)) + lerp(0, 1.0, seg(u, .72, 1.0))
        mv = 1 - stop
        f.R.location = (x, 5.0, .02 + .04 * abs(math.sin(7 * t)) * mv)
        f.R.rotation_euler = (0, .05 * math.sin(7 * t) * mv, .95 * (1 - .9 * stop))
        f.pose(t, look=(.1, .0) if stop < .5 else (-.95, .0), wide=1.0 + .3 * stop, brow=.9 - 1.2 * stop, yaw=-.7 * stop, blink=lt - 1.5, a=(.36, -.36, .80), b=(-.36, -.10 - .2 * math.sin(7 * t) * mv, .56))
        J_.location = Vector(f.R.location) + Matrix.Rotation(f.R.rotation_euler.z, 3, "Z") @ Vector((.34, -.46, .74))
        J_.rotation_euler = (0, .1 * math.sin(7 * t) * mv, .6)
        p.rotation_euler = (0, .4 * math.sin(6 * t), t)
        for i, (c, s, d) in enumerate(CS):
            c.put(t, (x - d, 5.05 + .12 * (i % 2), .05 * abs(math.sin(8 * t + i)) * mv), PI / 2 * mv + .1 * (i - 2) * stop, s, (.1, .3) if stop < .5 else (.5 * (-1) ** i, .95), 1.1, lt - 2 - .3 * i, .3 + .6 * stop, .0 if stop < .5 else -.18, 0, .1 * (i == 2), .2 * (-1) ** i * stop)
        dolly(ease(u), (-.95, .25, 1.05), (.15, .45, 1.35), (-.95, 6, .82), (-.35, 6, .88), lerp(21, 22, u), (.03, -.03))
        return {}
    return anim


def s_press(S, T):
    """A printing press as high as a house: a wheel turns, paper runs like a river over the rollers; on every page a chop and a big exclamation mark; pages fly off, one lands on Ziad's face; the boy on a pile of papers shouts and waves."""
    P.air("labo53", 1.7)
    room(3, 8.2)
    bk, g = K.pbr("g_irn", (.045, .042, .034), .55, .35, bump=.6, bscale=30), K.pbr("g_eng", (.040, .170, .135), .3, coat=1.)
    X, Y_ = -.75, 6.2
    for q in (-1, 1):
        hb(g, None, (X, Y_ + q * .62, 1.05), (1.05, .07, 1.05), bevel=.05)
    RO = []
    for x, z_, r_ in ((-.55, .62, .30), (.35, .95, .34), (-.45, 1.55, .32), (.45, 1.90, .16)):
        e = K.empty("rol", (X + x, Y_ - .02, z_))
        cyl(BRAS(), e, (0, 0, 0), r_, 1.10, (PI / 2, 0, 0), n=60)
        for k in range(5):
            hb(INK(), e, (r_ * .6 * math.cos(1.257 * k), -.72, r_ * .6 * math.sin(1.257 * k)), (.03, .012, .03), bevel=0)
        cyl(bk, e, (0, -.74, 0), r_ * .9, .06, (PI / 2, 0, 0), n=50)
        RO.append((e, r_))
    FW = K.empty("fwh", (X - 1.25, Y_ - .75, 1.05))
    ring(RED(), FW, (0, 0, 0), .72, .055, (PI / 2, 0, 0))
    for k in range(3):
        hb(RED(), FW, (0, 0, 0), (.70, .025, .035), (0, PI * k / 3, 0), bevel=.004)
    pp = K.pbr("g_npp", (.80, .72, .50), .9, bump=.2, bscale=30)
    n, m = 60, 3
    pa = K.mesh("pap", np.zeros((n * m, 3)), OK.grid(n, m), pp, None)

    def page(s=1.):
        e = K.empty("pag", (0, 0, -30))
        e.scale = (s,) * 3
        hb(pp, e, (0, 0, 0), (.27, .004, .35), bevel=0)
        for k in range(5):
            hb(INK(), e, (0, -.0055, -.10 - .042 * k), (.21 - .05 * (k == 4), .001, .006), bevel=0)
        hb(INK(), e, (0, -.0055, .29), (.22, .001, .020), bevel=0)
        q = steak(0, e, .42)
        q.location, q.scale = (-.04, -.012, .10), (.42, .10, .42)
        hb(RED(), e, (.17, -.008, .13), (.016, .002, .070), bevel=0)
        cyl(RED(), e, (.17, -.008, .02), .018, .004, (PI / 2, 0, 0), n=24)
        return e
    PG = [page(1.) for _ in range(9)]
    f = grandson(.80)
    for i in range(7):
        hb(pp, None, (1.95 + .02 * math.sin(3 * i), 5.05, .05 + .095 * i), (.34, .26, .045), (0, 0, .07 * math.sin(5 * i)), bevel=.01)
    pw = page(.9)
    z = ziad()
    keylight(1.4, (0, 1.6, 2.2))

    def anim(t, lt, u):
        for i, (e, r_) in enumerate(RO):
            e.rotation_euler = (0, (-1) ** i * 1.2 * t / r_, 0)
        FW.rotation_euler = (0, 3 * t, 0)
        s = np.linspace(0, 1, n)
        kx = np.interp(s, [0, .2, .4, .6, .8, 1], [-1.0, -.25, .05, -.15, .45, 1.55])
        kz = np.interp(s, [0, .2, .4, .6, .8, 1], [.25, .62, 1.0, 1.55, 2.08, 1.25]) + .02 * np.sin(20 * s - 9 * t)
        ys = np.linspace(-.46, .46, m)
        A.put(pa, np.array([[X + kx[i], Y_ + ys[j], kz[i]] for j in range(m) for i in range(n)]))
        hit = seg(u, .52, .60)
        z.location = (.85, 5.45, .02)
        for i, e in enumerate(PG):
            q = (1.15 * u * 2.4 + i / 9) % 1
            a = PI * (.15 + .7 * ((i * .37) % 1))
            v = Vector((X + 1.55, Y_, 1.35)) + Vector((2.6 * q * math.cos(a), -2.4 * q * math.sin(a), 1.25 * math.sin(PI * q) + .4 * q))
            e.location = v if .02 < q < .98 else (0, 0, -30)
            e.rotation_euler = (1.2 * math.sin(4 * q + i), 1.5 * math.sin(3 * q + 2 * i), .6 * math.sin(5 * q + i))
            if i == 0:
                if u > .52:
                    e.location = Vector((X + 1.55, Y_ - .3, 1.4)).lerp(Vector((.85, 5.10, 1.56)), hit) if u < .80 else Vector((.85, 5.10, 1.56 - 1.1 * seg(u, .80, .88)))
                    e.rotation_euler = (.0, .8 * (1 - hit), 0)
                else:
                    e.location = (0, 0, -30)
        gr = ease(seg(u, .62, .70))
        zi(T, t, z, (.30 - .06 * gr, -.19 - .20 * gr, .98 + .52 * gr, 1.05 - 1.6 * gr, .35), (-.30 + .06 * gr, -.19 - .20 * gr, .98 + .52 * gr, 1.05 - 1.6 * gr, .35), 1, yaw=-.25 * (1 - hit), pitch=-.05 * hit, brows=.9, blink=lt - 1.5)
        f.R.location, f.R.rotation_euler = (1.95, 5.05, .70 + .06 * abs(math.sin(7 * t))), (0, 0, -.25)
        f.pose(t, look=(-.2, .1), wide=1.1, brow=.9, talk=.9 * abs(math.sin(9 * t)), blink=lt - 2.4, a=(.34, -.22, .95), b=hnd(-1, 2.3 + .3 * math.sin(8 * t)))
        pw.location = Vector(f.R.location) + .8 * Vector((hnd(-1, 2.3 + .3 * math.sin(8 * t)))) + Vector((-.02, -.10, .32))
        pw.rotation_euler = (0, .3 * math.sin(8 * t), 0)
        dolly(ease(u), (.65, .45, 1.95), (-.25, .85, 1.45), (.10, 6, 1.35), (.35, 6, 1.28), lerp(22, 24, u), (.04, -.04))
        return {}
    return anim


def s_doorp(S, T):
    """A high door with a brass plate; Burghi listens with a soup ladle at the wood; behind it is a quarrel: the door swells, books, a wig, a shoe and a goldfish-shaped cork fly out at the top; the door opens a hand wide: three noses; it shuts again."""
    P.air("labo53", 1.6)
    room(0, 7.4)
    DR = K.empty("drp", (.55, 7.0, 0))
    hb(O.WOOD(2), None, (.55, 7.18, 1.35), (.98, .10, 1.36), bevel=.03)
    hb(glow("g_gap", (1, .74, .30), 1.0), None, (.55, 7.07, 1.28), (.80, .02, 1.24), bevel=0)
    HG = [K.empty("hge", (.55 + q * .80, 6.98, 0)) for q in (-1, 1)]
    for q, e in zip((-1, 1), HG):
        hb(PETR(), e, (-q * .395, 0, 1.28), (.390, .04, 1.24), bevel=.02)
        for z_ in (.62, 1.80):
            hb(O.WOOD(1), e, (-q * .395, -.045, z_), (.27, .012, .42), bevel=.02)
        ball(BRAS(), e, (-q * .70, -.10, 1.18), .045)
    ST_ = Puff(14, (.62, .52, .30), .5, 3)
    IT = []
    for i in range(6):
        e = K.empty("flt", (0, 0, -30))
        if i % 3 == 0:
            hb((RED(), MUST())[i // 3], e, (0, 0, 0), (.16, .035, .20), bevel=.01)
            hb(IVOR(), e, (.012, 0, 0), (.155, .027, .185), bevel=0)
        elif i % 3 == 1:
            for k in range(9):
                ball(K.pbr("g_wol", (.80, .70, .48), .95, bump=1.2, bscale=18), e, (.13 * math.cos(.7 * k), .13 * math.sin(.7 * k), .05 * (k % 2)), .07)
        else:
            K.tube("sho", [(0, 0, .14), (0, 0, 0), (.10, 0, -.02), (.20, 0, -.03)], .055, LEATHER(), e, [1, 1.1, 1, .8])
        IT.append(e)
    fs = [prof(i, .80) for i in range(3)]
    b = burghi()
    LD = ladle(None, 1.1)
    CT = Cat()
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        bg = seg(u, .20, .55) * (1 - seg(u, .60, .64))
        op = ease(seg(u, .64, .70)) * (1 - ease(seg(u, .90, .94)))
        for q, e in zip((-1, 1), HG):
            e.rotation_euler = (0, 0, q * (1.05 * op + .05 * bg * (1 + math.sin(26 * t))))
            e.location.y = 6.98 - .03 * bg * abs(math.sin(19 * t))
        for i, e in enumerate(IT):
            q = seg(u, .20 + .055 * i, .46 + .055 * i)
            s = -1 if i % 2 else 1
            e.location = Vector((.55 + s * (.1 + 1.5 * q), 6.85 - 1.3 * q, 2.55 + 1.6 * q - 3.8 * q * q)) if 0 < q < 1 else (.55 + s * 1.6, 5.55, .10) if q >= 1 else (0, 0, -30)
            e.location.z = max(.10, e.location.z)
            e.rotation_euler = (5 * q, 7 * q * s, 3 * q)
        for i, f in enumerate(fs):
            f.R.location = (.55, 7.42 - .30 * op, (.95, .30, -.35)[i] - .0) if op > .05 else (0, 0, -30)
            f.R.rotation_euler = (.12, .10 * (i - 1), 0)
            f.pose(t, look=(-.7, -.2 + .2 * (2 - i) * 0), wide=1.2, brow=-.6 if i else .9, blink=lt - 3.0 - .2 * i, a=(.26, -.12, .55), b=(-.26, -.12, .55))
        ST_.put(seg(u, .92, 1.1), (.55, 6.6, .3), 1.2, 1.)
        b1 = ease(seg(u, .62, .67))
        bx = -.72 - .25 * b1
        bu(T, t, lt, b, bx, 6.05, 1.0 * (1 - .45 * b1), z=.02 + .04 * abs(math.sin(19 * t)) * bg, look=(.8, .3) if u < .62 else (.95, .4), wide=1.0 + .7 * b1 + .3 * bg, brow=.5 + .6 * b1, tilt=.18 * (1 - b1), arms=(1.9 - .5 * b1, 1.3), blink=lt - 1.4)
        LD.location, LD.rotation_euler = (lerp(-.28, -.55, b1), 6.45 - .4 * b1, lerp(1.32, 1.05, b1)), (0, PI / 2 * (1 - b1) + .2, .5)
        CT.put(t, (1.85, 5.35, 0), .55, 1.05, (-.5, .6), 1.1 + .4 * bg, lt - 2.3, .8, -.12, 0, 0, .3)
        dolly(ease(u), (-.75, 1.75, 1.45), (.05, 1.55, 1.40), (.10, 7, 1.40), (.25, 7, 1.40), lerp(24, 25, u), (-.04, .04))
        return {}
    return anim


def s_tug(S, T):
    """Three scholars on a round stage pull at one chop on three ropes; over each stands his own picture on a stick: jelly, frog, planet; the stage turns; all three talk; the chop tears: three men sit on the floor, each with a piece."""
    P.air("labo53", 1.7)
    room(0, 8.6)
    G_ = K.empty("stg", (0, 5.6, 0))
    cyl(O.WOOD(1), G_, (0, 0, .10), 1.75, .20, n=90, bevel=.02)
    ring(BRAS(), G_, (0, 0, .20), 1.75, .022)
    fs = []
    for i in range(3):
        f = prof(i, .88)
        f.R.parent = G_
        E = K.empty("sgn", (0, 0, 0), f.R)
        cyl(O.WOOD(2), E, (-.42, .12, 1.45), .018, 1.3)
        cyl(IVOR(), E, (-.42, .10, 2.15), .33, .03, (PI / 2, 0, 0), n=60)
        ring(BRAS(), E, (-.42, .08, 2.15), .33, .018, (PI / 2, 0, 0))
        if i == 0:
            J_ = Jelly(E, 2)
            J_.put(0, (-.42, .05, 1.98), .55, 1., (0, 0), .8, 9.)
        elif i == 1:
            F_, e_, _s, _m = frog(E, .62)
            F_.location = (-.42, .05, 1.97)
            e_.put((0, 0), .9, 9., .5)
        else:
            ball(K.pbr("g_pla", (.62, .30, .07), .6, bump=.5, bscale=6, col2=(.80, .55, .18), cscale=3), E, (-.42, .02, 2.15), .155)
            o = ring(MUST(), E, (-.42, .02, 2.15), .245, .020, (.35, .3, 0))
        rp = K.tube("rop", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .016, K.pbr("g_rop", (.58, .42, .18), .95, bump=1., bscale=40), G_)
        fs.append((f, rp, steak((0, 3, 3)[i], G_, .50)))
    SK = steak(0, G_, 1.0)
    PF = Puff(16, (.62, .50, .28), .5, 9)
    keylight(1.4, (0, 1.4, 2.1))

    def anim(t, lt, u):
        G_.rotation_euler.z = .55 * t
        br = seg(u, .66, .72)
        fl = ease(br)
        for i, (f, rp, pc) in enumerate(fs):
            a = 2 * PI * i / 3 + .4
            pl = .06 * math.sin(6 * t + 2.1 * i)
            r_ = 1.05 + pl + .28 * fl
            d = Vector((math.cos(a), math.sin(a), 0))
            f.R.location = d * r_ + Vector((0, 0, .20 - .38 * fl + .25 * math.sin(PI * br)))
            f.R.rotation_euler = (-.22 * (1 - fl) - .15 * fl, 0, a - PI / 2)
            f.pose(t, look=(0, .0) if u < .7 else (0, -.6), wide=1.0 + .5 * fl, brow=-.9 + 1.8 * fl, nod=.05 * math.sin(7 * t + i), talk=.9 * abs(math.sin(9 * t + 2 * i)) * (1 - fl), blink=lt - 1.5 - .8 * i, a=(.10, -.44, .80), b=(-.10, -.40, .80))
            h1 = d * (r_ - .42) + Vector((0, 0, .92 - .30 * fl))
            c = d * (.18 + .55 * fl) + Vector((0, 0, .92 - .30 * fl + .3 * math.sin(PI * br)))
            A.pts(rp, [h1, (h1 + c) / 2 - Vector((0, 0, .02 + .10 * fl)), c])
            pc.location = c if br > 0 else (0, 0, -30)
            pc.rotation_euler = (0, .5 * i, a - PI / 2)
        SK.location = (.03 * math.sin(9 * t), .03 * math.sin(11 * t), .92) if br <= 0 else (0, 0, -30)
        SK.rotation_euler = (0, .2 * math.sin(6 * t), .3)
        SK.scale = (1.0 + .10 * math.sin(6 * t), 1.0, 1.0 - .08 * math.sin(6 * t))
        PF.put(seg(u, .68, 1.0), (0, 5.4, .4), 1.6, .8)
        dolly(ease(u), (-.45, .65, 1.75), (.45, .95, 2.05), (0, 6, 1.30), (0, 6, 1.22), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def s_menu(S, T):
    """Burghi opens a menu: it falls open, leaf after leaf like an accordion, over the table, down to the floor, along the floor to us; on it pictures: chop, jelly, frog, planet, ... the last leaf stops before the cat: empty, with a question mark; she puts her paw on it."""
    P.air("kitc53", 1.6)
    room(4, 7.6)
    b = burghi()
    table(0, 5.9, .80, .40, .62)
    n = 9
    lf = [K.empty("mlf", (0, 0, 0)) for _ in range(n)]
    pp = K.pbr("g_mnu", (.82, .73, .48), .85, bump=.2, bscale=30)
    for i, e in enumerate(lf):
        hb(pp, e, (0, 0, -.17), (.30, .006, .168), bevel=.002)
        for q in (-1, 1):
            hb((RED(), PETR())[i % 2], e, (q * .285, -.007, -.17), (.012, .002, .165), bevel=0)
        if i in (1, 5):
            p = steak(0 if i == 1 else 1, e, .34)
            p.location = (-.10, -.02, -.17)
            p.scale = (.34, .08, .34)
        elif i == 2:
            ball(K.pbr("g_jlf", (.20, .30, .040), .3, coat=.6), e, (-.10, -.010, -.18), (.095, .012, .070))
        elif i == 3:
            ball(K.pbr("g_frg0", (.16, .30, .045), .35, coat=.7, bump=.3, bscale=26), e, (-.10, -.010, -.19), (.090, .012, .060))
            for q in (-1, 1):
                ball(K.pbr("g_frg0", (.16, .30, .045), .35, coat=.7, bump=.3, bscale=26), e, (-.10 + q * .05, -.012, -.12), (.028, .012, .028))
        elif i == 4:
            ball(MUST(), e, (-.10, -.010, -.17), (.065, .012, .065))
            ring(RED(), e, (-.10, -.016, -.17), .100, .006, (PI / 2 - .9, .3, 0))
        elif i in (0, 6, 7):
            for k in range(3):
                hb(INK(), e, (0, -.008, -.09 - .07 * k), (.18 - .03 * k, .001, .010), bevel=0)
        if 1 <= i <= 5:
            for k in range(3):
                hb(INK(), e, (.13, -.008, -.11 - .055 * k), (.085 - .02 * k, .001, .007), bevel=0)
    V.digits("؟", RED(), .34, .004, .002, lf[-1], (0, -.010, -.28))
    CT = Cat()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        bu(T, t, lt, b, 0, 6.55, 0, z=.02, look=(0, -.4 - .4 * seg(u, .3, .7)), wide=1.0 + .6 * seg(u, .2, .5), brow=.6 + .5 * seg(u, .2, .5), tilt=.04 * math.sin(3 * t), nod=.12 * seg(u, .3, .6), arms=(1.75, 1.75), blink=lt - 1.3)
        P0, d0 = Vector((0, 6.05, 1.22)), None
        path = [P0]
        # over the table edge, down to the floor, along the floor towards us
        an = [1.05, 1.35, 1.35, .10, .10, 1.45, 1.52, 1.52, 1.52]
        for i in range(n):
            o_ = ease(seg(u, .06 + .055 * i, .14 + .055 * i))
            a = an[i]
            z0 = path[-1]
            zig = (-1) ** i * (1 - o_) * 1.45
            d = Vector((0, -math.sin(a), -math.cos(a)))
            if o_ < 1:
                d = Vector((0, -math.sin(a) * o_ - .05, -math.cos(a) * o_ - .02 * (-1) ** i)).normalized() if o_ > 0 else Vector((0, -.12, .0 + .99 * (-1) ** i)).normalized()
            e = lf[i]
            e.location = z0
            e.rotation_euler = (math.atan2(-d.y, -d.z) * -1, 0, 0)
            L_ = .336 if o_ > 0 else 0
            nx = z0 + d * L_
            nx.z = max(nx.z, .02)
            path.append(nx)
            if o_ <= 0:
                e.location = (0, 0, -30)
        pw = seg(u, .74, .80)
        CT.put(t, (.62, 3.75, 0), .35 + .3, .95, (-.6, -.3), 1.0 + .3 * (u > .7), lt - 2.0, .6, .16 * pw, 0, 0, -.25)
        dolly(ease(u), (.45, 1.95, 1.55), (-.45, .55, 1.65), (0, 6, 1.05), (0, 6, .72), lerp(27, 23, ease(seg(u, .2, .9))), (-.03, .03))
        return {}
    return anim


def s_pots(S, T):
    """A long stove with three brass pots; the lids jump one after the other: out of the first looks a sleepy jelly, out of the second springs a frog and sits on the lid, out of the third rises a small planet with a ring and goes round Ziad's head."""
    P.air("kitc53", 1.7)
    room(4, 7.8)
    hb(K.pbr("g_irn", (.045, .042, .034), .55, .35, bump=.6, bscale=30), None, (-.25, 5.4, .36), (1.75, .42, .36), bevel=.03)
    hb(BRAS(), None, (-.25, 4.965, .66), (1.70, .012, .018), bevel=.004)
    for x in (-1.35, -.25, .85):
        hb(glow("g_ovn", (1, .42, .08), .9), None, (x, 4.978, .34), (.24, .004, .12), bevel=0)
        for k in range(4):
            hb(INK(), None, (x - .18 + .12 * k, 4.970, .34), (.012, .006, .12), bevel=0)
    X = (-1.35, -.25, .85)
    LD = []
    for x in X:
        V.lathe("pot", [(0, .72), (.27, .72), (.30, .76), (.30, 1.08), (.32, 1.10), (.30, 1.11), (.28, 1.08), (.27, .78), (0, .75)], COPP(), None, n=70).location = (x, 5.4, 0)
        for q in (-1, 1):
            K.tube("pth", [(q * .30, 0, 1.00), (q * .40, 0, 1.0), (q * .40, 0, .92), (q * .30, 0, .92)], .016, BRAS(), None).location = (x, 5.4, 0)
        e = K.empty("lid", (x, 5.4, 1.10))
        V.lathe("lid", [(.32, 0), (.31, .02), (.16, .07), (0, .085)], COPP(), e, n=60)
        ball(BRAS(), e, (0, 0, .115), .035)
        LD.append(e)
    J_ = Jelly(None, 3)
    F_, fe, sac, _m = frog(None, .95)
    PL = K.empty("pln", (0, 0, 0))
    ball(K.pbr("g_pla", (.62, .30, .07), .6, bump=.5, bscale=6, col2=(.80, .55, .18), cscale=3), PL, (0, 0, 0), .16)
    ring(MUST(), PL, (0, 0, 0), .27, .018, (.4, .3, 0))
    ring(BRAS(), PL, (0, 0, 0), .32, .008, (.4, .3, 0))
    PF = [Puff(10, (.78, .70, .48), .45, 30 + i) for i in range(3)]
    z = ziad()
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        o = [seg(u, a, a + .10) for a in (.34, .52, .72)]
        for i, e in enumerate(LD):
            j = ease(o[i])
            rat = .012 * abs(math.sin(23 * t + i)) * (o[i] <= 0)
            if i == 1:
                e.location = (X[1], 5.4, 1.10 + rat + .55 * math.sin(PI * o[1] * .5) * (1 - seg(u, .62, .68)) + .0)
                e.rotation_euler = (0, 0, 0)
            else:
                e.location = (X[i] - .34 * j, 5.4 + .02, 1.10 + rat + .10 * j + .35 * math.sin(PI * o[i]))
                e.rotation_euler = (0, -1.15 * j, 0)
            PF[i].put(seg(u, (.34, .52, .72)[i], (.34, .52, .72)[i] + .22), (X[i], 5.3, 1.35), .7, 1.)
        jj = ease(o[0])
        J_.put(t, (X[0], 5.36, 1.10 - .50 * (1 - jj) - .02), .72, 1., (.5, .1), .8, lt - 3.6, .1, .7 + 1.2 * math.exp(-10 * seg(u, .44, 1)) * (jj >= 1))
        fz = LD[1].location.z + .10
        jf = seg(u, .52, .68)
        F_.location = (X[1], 5.36, .80 if jf <= 0 else fz)
        F_.location = (0, 0, -30) if jf <= 0 else F_.location
        F_.scale = (.95 * min(1, 4 * jf + .01),) * 3
        fe.put((.3, .2), 1.2, lt - 4.5, .5)
        sv = .5 + .5 * math.sin(6 * t)
        sac.scale = (.02 + .10 * sv,) * 3
        sac.location = (0, -.185 - .05 * sv, .225)
        z.location = (1.95, 5.65, .02)
        pp = seg(u, .74, 1.0)
        a = -2.6 + 4.6 * pp
        PL.location = Vector((X[2], 5.4, 1.2)).lerp(Vector((1.95 + .62 * math.cos(a), 5.65 + .55 * math.sin(a), 1.90 + .08 * math.sin(2 * a))), ease(seg(u, .72, .84))) if u > .72 else (0, 0, -30)
        PL.rotation_euler = (0, 0, 2 * t)
        q = 0 if u < .5 else 1 if u < .70 else 2
        sh = (-.55, -.40, -.20)[q]
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.34, 1.18 + .05 * math.sin(5 * t), -.5, .2), 1, yaw=sh + .4 * seg(u, .8, .95), pitch=.06 - .16 * seg(u, .8, .9), brows=.9, blink=lt - 2.1)
        dolly(ease(u), (-.95, .95, 1.55), (.65, .75, 1.75), (-.55, 6, 1.20), (.50, 6, 1.35), lerp(24, 25, u), (.04, -.04))
        return {}
    return anim


def s_window(S, T):
    """Burghi sits at a table with a candle at a round window; stars and a planet with a ring pass by outside; he ties his napkin, lifts a glass; then the window tips over with a bang: it is a painted card; behind it the meadow, and the cat who turned the crank."""
    P.air("noon53", 1.6)
    yard(53, (4.6, 14.5), -.3, ((-5.6, 13.5, 1.4, 1),), ((-9, .6, 11.5),))
    WL = K.empty("wal", (0, 6.6, 0))
    n = 64
    v, fc = [], []
    for j, r_ in enumerate((.88, 9.)):
        for i in range(n):
            a = 2 * PI * i / n
            x, z_ = r_ * math.cos(a), r_ * math.sin(a)
            v.append((max(-2.75, min(2.75, x)), 0, 1.65 + max(-1.62, min(1.55, z_))))
    fc = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    w = K.mesh("wal", v, fc, K.pbr("g_wl5", (.16, .10, .050), .7, coat=.2, bump=.3, bscale=8), WL, smooth=False)
    w.modifiers.new("s", "SOLIDIFY").thickness = .05
    ring(BRAS(), WL, (0, -.04, 1.65), .90, .055, (PI / 2, 0, 0))
    for k in range(12):
        ball(BRAS(), WL, (1.03 * math.cos(PI * k / 6), -.05, 1.65 + 1.03 * math.sin(PI * k / 6)), .030)
    SC = K.empty("scr", (0, .10, 1.65), WL)
    cyl(K.pbr("g_nig", (.012, .022, .022), .9), WL, (0, .30, 1.65), 1.0, .02, (PI / 2, 0, 0), n=80)
    r = random.Random(5)
    SR = [(ball(glow("t_str", (1, .92, .66), 2.2), WL, (0, 0, -30), r.uniform(.008, .020)), r.uniform(0, 2.4), r.uniform(-.8, .8)) for _ in range(46)]
    PL = K.empty("pln", (0, 0, 0), WL)
    ball(K.pbr("g_pla", (.62, .30, .07), .6, bump=.5, bscale=6, col2=(.80, .55, .18), cscale=3), PL, (0, 0, 0), .24)
    ring(MUST(), PL, (0, 0, 0), .37, .020, (.4, .3, 0))
    rtable((0, 5.35, 0), .60, .66)
    CN = K.empty("cnd", (.26, 5.25, .665))
    cyl(IVOR(), CN, (0, 0, .13), .028, .20)
    cyl(BRAS(), CN, (0, 0, .02), .08, .03, n=40)
    FL_ = Flames([(0, 0, .24, .08)], 3, CN)
    pl = plate(None, .8)
    pl.location = (-.12, 5.18, .665)
    b = burghi()
    NK = K.mesh("nap", [(-.15, 0, .06), (.15, 0, .06), (0, -.05, -.20)], [(0, 1, 2)], K.pbr("g_npk", (.60, .16, .045), .9), None, smooth=False)
    NK.modifiers.new("s", "SOLIDIFY").thickness = .012
    CT = Cat()
    CR = K.empty("crk", (.95, 8.0, .75))
    ring(BRAS(), CR, (0, 0, 0), .22, .022, (PI / 2, 0, 0))
    cyl(O.WOOD(1), None, (.95, 8.05, .38), .05, .76)
    PF = Puff(20, (.55, .44, .24), .5, 5)
    keylight(1.3, (0, 1.4, 1.7))

    def anim(t, lt, u):
        FL_.put(t)
        fa = seg(u, .66, .78)
        WL.rotation_euler = (-(PI / 2 - .03) * fa ** 2.2, 0, 0)
        for o, x0, z_ in SR:
            x = 1.2 - (x0 + .35 * min(t, 9e9)) % 2.4
            o.location = (x, .24, 1.65 + z_) if math.hypot(x, z_) < .93 else (0, 0, -30)
        x = lerp(1.25, -.75, seg(u, .0, .60))
        PL.location = (x, .26, 1.80) if abs(x) < .72 else (0, 0, -30)
        PL.rotation_euler = (0, .2, t)
        ba = seg(u, .76, .80)
        bu(T, t, lt, b, -.05, 5.95, .0, z=.02, look=(.3 * math.sin(2 * t), .5) if u < .6 else (.0, .1) if u < .8 else (.7, .2), wide=1.0 + .7 * ba, brow=.8, tilt=-.10 * math.sin(2.4 * t) * (1 - ba) + .06 * math.sin(30 * t) * (.76 < u < .84), nod=-.08 + .1 * ba, arms=(1.5, 1.9 + .2 * math.sin(3 * t)), blink=lt - 1.6)
        NK.location = (-.05, 5.60, .98)
        CR.rotation_euler = (0, -5 * t * (u < .80), 0)
        CT.put(t, (1.55, 7.8, 0), -.5 if u < .82 else .25, 1.2, (-.5, .2) if u < .86 else (-.2, -.1), 1.0 + .7 * (u > .82), lt - 5, .4 + .6 * (u > .82), 0, 0, 0, 0)
        PF.put(seg(u, .76, 1.0), (0, 8.2, .15), 2.4, .6)
        dolly(ease(u), (.55, 1.35, 1.35), (-.35, .75, 1.65), (.0, 6, 1.42), (.15, 6, 1.18), lerp(27, 23, ease(seg(u, .5, .9))), (.04, -.04))
        return {}
    return anim
