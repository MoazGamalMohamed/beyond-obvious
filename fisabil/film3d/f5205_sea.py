"""FILM 52, scene 5: a sea under the sand.

Lines: 0 B and who put the gas under the sand? | 1 Z small creatures... that lived in an old sea! | 2 B a sea? here? in the middle of the desert?! | 3 Z yes! they died... and sank to the bottom! | 4 B and did somebody cover them with a blanket? | 5 Z the sand and the mud covered them... layer upon layer! | 6 B and after that? | 7 Z the earth cooked them for millions of years... and they became gas! | 8 B this is the slowest dish in the world!"""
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
SOURCES = [(1, 1, "EIA"), (3, 3, "EIA"), (5, 5, "EIA"), (7, 7, "EIA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_carpet)), dict(t0=w(1) - .3, f=live(s_ballet)), dict(t0=w(2) - .3, f=live(s_tide)), dict(t0=w(3) - .3, f=live(s_snow)),
            dict(t0=w(4) - .3, f=live(s_tuck)), dict(t0=w(5) - .3, f=live(s_layers)), dict(t0=w(6) - .3, f=live(s_then)), dict(t0=w(7) - .3, f=live(s_pot)),
            dict(t0=w(8) - .3, f=live(s_waiter))]


def s_carpet(S, T):
    """Burghi takes the desert by its hem and lifts it like a carpet: green light falls out, the tail of a fish, a wet wind; he lets go in fright, looks at us, lifts it again."""
    P.air("gold52", 1.6)
    n, m = 110, 70
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(5.4, 30, m))
    sm = DUNE()
    CP = K.mesh("cpt", np.zeros((n * m, 3)), OK.grid(n, m), sm, None)
    CP.modifiers.new("s", "SOLIDIFY").thickness = -.09
    hb(K.pbr("f_unf", (.30, .18, .075), .95, bump=.9, bscale=8), None, (0, 2.6, -.10), (9, 2.75, .10), bevel=0)
    FR = [K.tube("frg", [(0, 0, 0), (0, -.03, -.08), (0, -.02, -.17)], .012, S0.TOM(), None) for _ in range(60)]
    hb(K.pbr("f_dkw", (.015, .10, .07), .3, emit=(.10, .62, .36), es=.35), None, (0, 7.2, -.55), (4, 1.6, .02), bevel=0)
    LI = K.light("POINT", (.5, 6.4, .10), 0, (.40, 1, .60), .4)
    TA = K.empty("tal", (.95, 6.0, -.3))
    tm = K.pbr("f_tal", (.62, .30, .045), .35, coat=.7, col2=(.10, .30, .20), cscale=2)
    K.tube("tal", [(0, 0, -.2), (0, 0, .18)], .10, tm, TA, [1.2, .55])
    for q in (-1, 1):
        ball(tm, TA, (q * .13, 0, .34), (.075, .025, .20), (0, q * .62, 0))
    b, z = burghi(), B0.ziad()
    DP = [(ball(K.pbr("f_wat", (.10, .33, .24), .06, alpha=.8, coat=1.), None, (0, 0, -30), .03), i / 14, (i * .618) % 1) for i in range(14)]
    keylight(1.4, (0, 1.9, 1.7))

    def lift(u):
        return max(ease(seg(u, .10, .30)) * (1 - ease(seg(u, .46, .50))), .85 * ease(seg(u, .66, .80)))

    def anim(t, lt, u):
        q = lift(u)
        g = np.exp(-((X - .55) / 1.35) ** 2)
        w = np.clip((Y - 5.4) / 2.6, 0, 1)
        up = 1.45 * q * g * (1 - w) ** 1.8
        A.put(CP, np.stack([X, Y + .55 * q * g * (1 - w) ** 2, .02 + .16 * np.sin(.6 * X + .5 * Y) * np.clip((Y - 7.5) / 5, 0, 1) + up + .012 * np.sin(9 * X + 6 * t) * q * g * (1 - w)], -1).reshape(-1, 3))
        for i, o in enumerate(FR):
            x = -4.4 + .15 * i
            gg = math.exp(-((x - .55) / 1.35) ** 2)
            o.location = (x, 5.40 + .55 * q * gg, .0 + 1.45 * q * gg)
        LI.data.energy = 420 * q * (1 + .1 * math.sin(7 * t))
        f = q * ease(seg(u, .22, .30))
        TA.location = (1.05, 5.95, lerp(-.6, .30, f))
        TA.rotation_euler = (0, .55 * math.sin(11 * t) * f, 0)
        for o, p, c in DP:
            e = (1.2 * t + p) % 1
            o.location = (1.05 + 1.0 * (c - .5) * e * 2, 5.6 - .5 * e, .5 + 1.1 * e - 1.8 * e * e) if f > .6 else (0, 0, -30)
        fr = seg(u, .47, .54) * (1 - seg(u, .62, .68))
        bu(T, t, lt, b, -.72 - .35 * fr, 4.95, .55 - .5 * fr, z=.02 + .15 * math.sin(PI * seg(u, .47, .54)), look=(.7, -.5) if fr < .5 else (0, .1), wide=1.3 + .5 * fr, brow=1.2, tilt=.10 * q, arms=(1.55 + .85 * q, 1.6 + .8 * fr), blink=lt - 1.4)
        z.location = (2.75, 5.0, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.34, -.30, 1.15, .2, .4), 1, yaw=-.55, pitch=-.15 * q, brows=.9, blink=lt - 2.4)
        dolly(ease(u), (-.55, .35, 1.45), (.35, .55, 1.20), (-.10, 6, 1.10), (.25, 6, 1.00), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_ballet(S, T):
    """Down in the old sea: the small ones dance: suns with rays turn as wheels, boats of glass row in a ring, a shell plays the horn, beans swing their tails; shafts of light sweep over them like stage lamps."""
    P.air("seaa52", 1.9)
    dunes(-.6, 51, (2.2, 26), (-14, 14), .14, K.pbr("f_sbd", (.42, .36, .16), .95, bump=.8, bscale=9))
    r = random.Random(2)
    M_ = [Micro(i % 4, i) for i in range(18)]
    BG = [(ball(K.pbr("f_pk", (.50, .58, .26), .6, emit=(.45, .55, .22), es=.4), None, (r.uniform(-7, 7), r.uniform(5, 14), 0), r.uniform(.010, .028)), r.uniform(-1, 5), r.uniform(.05, .2)) for _ in range(150)]
    RY = []
    for i in range(6):
        o = V.lathe("ray", [(.18, 7.5), (.95, -1.2)], K.pbr("f_ray", (.80, .95, .55), 1., emit=(.75, .95, .5), es=.10, alpha=.055), None, n=40)
        o.location = (-3.6 + 1.5 * i, 9.5 + .5 * (i % 2), 0)
        RY.append(o)
    WD = [K.tube("wed", [(0, 0, .3 * j) for j in range(7)], .05, OLIV(), None, [1, 1, .9, .8, .6, .4, .15]) for _ in range(14)]
    WP = [(r.uniform(-6, 6), r.uniform(6.5, 11), r.uniform(.6, 1.3)) for _ in WD]
    keylight(1.3, (0, 2.0, 1.9))

    def anim(t, lt, u):
        for i, o in enumerate(RY):
            o.rotation_euler = (0, .22 * math.sin(.8 * t + 1.1 * i), 0)
        for o, z_, v in BG:
            o.location.z = -.5 + (z_ + v * t) % 6
        for o, (x, y, k) in zip(WD, WP):
            A.pts(o, [(x + .10 * j * math.sin(1.4 * t + x + .35 * j) * .6, y, -.6 + .30 * j * k) for j in range(7)])
        for i, m in enumerate(M_):
            if i < 8:                                                 # the ring
                a = 2 * PI * i / 8 + .75 * t
                p = (1.75 * math.cos(a), 6.4 + 1.1 * math.sin(a), 1.35 + .22 * math.sin(2 * a + 2 * t))
                m.put(p, (0, (1.6 * t if i % 4 == 0 else .35 * math.sin(3 * t + i)), .3 * math.sin(a)), .92, (.5 * math.cos(1.5 * t + i), .2), t + i, 1.2, .2)
            elif i == 8:
                k = 1 + .12 * abs(math.sin(4 * t))
                m.put((.0, 6.4, 1.45), (0, 2.2 * t, 0), 1.5 * k, (0, 0), t, 1.4, .3)
            else:                                                     # two rows that bow to each other
                j = i - 9
                q = 1 if j % 2 else -1
                c = .28 * math.sin(3 * t)
                m.put((q * (2.75 + .10 * (j // 2) + c), 5.6 + .75 * (j // 2), .55 + .42 * (j // 2) + .10 * math.sin(4 * t + j)), (0, q * .35 * math.sin(3 * t), 0), .85, (-.6 * q, 0), t + 2 * j, 1.1, .3)
        dolly(ease(u), (-1.05, .9, .75), (.75, 1.15, 1.75), (-.15, 6.4, 1.35), (.10, 6.4, 1.40), lerp(23, 25, u), (-.09, .07))
        return {}
    return anim


def s_tide(S, T):
    """Burghi on the hot dune with a swimming ring, flippers and a snorkel, reads a thermometer; behind him the ghost of the old sea comes up out of the sand, clear as glass, over his head; fish swim round the camel; it sinks again; he has noticed nothing."""
    P.air("gold52", 1.75)
    h = dunes(0, 52, (1.2, 34), (-18, 18), .14)
    n, m = 90, 60
    X, Y = np.meshgrid(np.linspace(-12, 12, n), np.linspace(5.9, 30, m))
    SE = K.mesh("sea", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("f_gho", (.10, .38, .26), .05, alpha=.42, coat=1.), None)
    FR = K.mesh("sef", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("f_gh2", (.10, .36, .24), .15, alpha=.30, emit=(.10, .42, .26), es=.10), None)
    F_ = [Micro(3, i) for i in range(7)]
    C1 = Camel()
    b = burghi()
    B = bpy.data.objects["b_body"]
    ring(S0.TOM(), B, (0, 0, .16), .345, .085)
    for i in range(6):
        a = 2 * PI * i / 6
        ball(IVOR(), B, (.345 * math.cos(a), .345 * math.sin(a), .165), (.075, .075, .088))
    H_ = bpy.data.objects["b_head"]
    K.tube("snk", [(.12, -.27, -.10), (.26, -.24, -.10), (.36, -.10, .06), (.37, -.06, .40), (.37, -.06, .56)], .026, MUST(), H_)
    TM = K.empty("trm", (0, 0, 0))
    hb(IVOR(), TM, (0, 0, .30), (.075, .015, .36), bevel=.03)
    ball(S0.TOM(), TM, (0, -.02, .02), .065)
    MC = cyl(S0.TOM(), TM, (0, -.022, 0), .018, 1., n=14)
    keylight(1.45, (0, 1.9, 1.7))

    def anim(t, lt, u):
        q = ease(seg(u, .12, .48)) * (1 - ease(seg(u, .74, .96)))
        lv = lerp(-.5, 2.55, q)
        zz = lv + .07 * np.sin(1.3 * X + 1.6 * t) + .05 * np.sin(1.7 * Y - 1.3 * t)
        A.put(SE, np.stack([X, Y, zz], -1).reshape(-1, 3))
        A.put(FR, np.concatenate([np.stack([X[0], Y[0], 0 * X[0] - .5], -1), np.stack([X[0], Y[0], zz[0]], -1)]))
        for i, f in enumerate(F_):
            a = .8 * t + 2 * PI * i / 7
            f.put((1.9 + 1.7 * math.cos(a), 7.3 + .8 * math.sin(a), min(lv - .4, .8 + .28 * i * .6) if lv > .6 else -30), (0, .1 * math.sin(5 * t + i), 0), .9, (.4, 0), t + i, 1.1)
        C1.put(t, (1.75, 7.6, float(h(1.75, 7.6)) + .10 * q), PI, 1.15, None, .4 * q, (.3, .4 * q), lt - 2.1, 1 - q, .7 + .5 * q, .3 * q)
        bu(T, t, lt, b, -1.05, 5.1, .20, z=.02 + .03 * abs(math.sin(6 * t)), look=(.45, -.1), wide=1.35, brow=.9, tilt=.07 * math.sin(3 * t), arms=(1.95, 1.75), blink=lt - 1.6)
        TM.location, TM.rotation_euler = (-.45, 4.75, 1.02), (0, .12, 0)
        ln = lerp(.15, .60, ease(seg(u, .05, .9)))
        MC.location.z, MC.scale = ln / 2 + .02, (1, 1, ln)
        dolly(ease(u), (.45, .35, 1.25), (-.35, .15, 1.55), (.15, 6, 1.35), (.35, 6, 1.40), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_snow(S, T):
    """Slowly, slowly: the lights go down; the small ones close their eyes and come down like snow, turning; on the ground they lie one on the other, soft hills of shells; one last one waves and lies down on top."""
    P.air("seaa52", 1.45)
    dunes(-.35, 53, (1.6, 26), (-14, 14), .10, K.pbr("f_sbd", (.42, .36, .16), .95, bump=.8, bscale=9))
    r = random.Random(3)
    M_ = []
    for i in range(34):
        x, y = r.gauss(0, 1.35), 6.2 + r.uniform(-.7, 1.1)
        M_.append((Micro(i % 4, i), x, y, -.18 + .62 * math.exp(-(x / 1.3) ** 2) * r.uniform(.3, 1.), r.uniform(0, 6.28), r.random(), r.uniform(-.9, .9)))
    BG = [(ball(K.pbr("f_sno", (.60, .56, .34), .8), None, (0, 0, -30), r.uniform(.010, .026)), r.uniform(-6, 6), r.uniform(4, 12), r.random(), r.uniform(.05, .11)) for _ in range(190)]
    WV = K.tube("hnd", [(0, 0, 0)] * 3, .018, MUST(), None)
    keylight(1.15, (0, 2.0, 1.9))

    def anim(t, lt, u):
        for o, x, y, p, v in BG:
            e = (v * t + p) % 1
            o.location = (x + .25 * math.sin(3 * e + 9 * p), y, lerp(4.5, -.4, e))
        for i, (m, x, y, zf, f, p, rt) in enumerate(M_):
            last = i == 0
            e = seg(u, .02 + .40 * p, .30 + .42 * p) if not last else seg(u, .34, .72)
            if last:
                x, y, zf, rt = 0., 5.75, .62, 0.
            ez = 1 - (1 - e) ** 1.6
            w = (1 - e)
            ey = .05 if (e > .5 if not last else u > .92) else 9
            m.put((x + .5 * w * math.sin(2.2 * t + f), y, lerp(4.2 + 1.3 * p, zf, ez)), (0, rt * e + w * 1.2 * math.sin(1.3 * t + f), 0), (.92 if not last else 1.2), (0, -.3 if not last else .2), ey, .8, 0)
        g = seg(u, .74, .78) * (1 - seg(u, .90, .94))
        wv = .10 * math.sin(11 * t)
        A.pts(WV, [(.24, 5.62, .62), (.36, 5.56, .74), (.40 + wv, 5.54, .92)] if g > 0 else [(0, 0, -30), (0, 0, -30.1), (0, 0, -30.2)])
        dolly(ease(u), (.65, .8, 2.45), (-.25, 1.75, .95), (.05, 6.2, 1.75), (.0, 6.2, .72), lerp(24, 27, u), (.07, -.05))
        return {}
    return anim


def s_tuck(S, T):
    """Burghi in the dark sea with a night lamp: he draws a patchwork blanket as wide as the valley over the hill of sleepers; a corner is too short, feet look out; he shakes a pillow, puts a finger to his mouth."""
    P.air("moon52", 1.5)
    dunes(-.25, 54, (1.6, 26), (-14, 14), .06, K.pbr("f_sbd", (.42, .36, .16), .95, bump=.8, bscale=9))
    r = random.Random(6)
    M_ = [(Micro(i % 4, i), .55 + r.gauss(0, .75), 6.0 + r.uniform(-.3, .5), r.uniform(-.8, .8)) for i in range(15)]
    n, m = 70, 40
    X, V_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    cs = (S0.TOM(), MUST(), PETR(), OLIV(), IVOR(), LAVA())
    BL = []
    for c in range(6):
        F = [f for k, f in enumerate(OK.grid(n, m)) if (((k % (n - 1)) // 10) * 2 + ((k // (n - 1)) // 8) * 3) % 6 == c]
        if F:
            o = K.mesh("bln", np.zeros((n * m, 3)), F, cs[c], None)
            o.modifiers.new("s", "SOLIDIFY").thickness = .035
            BL.append(o)
    b = burghi()
    LN = K.empty("lan", (2.65, 5.2, -.12))
    V.lathe("lan", [(.14, 0), (.15, .04), (.05, .10), (.04, .34)], BRAS(), LN, n=40)
    V.lathe("lan", [(.24, .32), (.13, .58), (0, .59)], K.pbr("f_shd", (.80, .56, .20), .9, emit=(1, .64, .22), es=.6), LN, n=50)
    K.light("POINT", (2.65, 4.95, .55), 130, (1, .76, .42), .12)
    PW = hb(IVOR(), None, (0, 0, -30), (.26, .10, .16), bevel=.08)
    keylight(1.05, (0, 2.0, 1.9))

    def anim(t, lt, u):
        q = ease(seg(u, .06, .56))
        br = .015 * math.sin(2.2 * t)
        for i, (o, x, y, a) in enumerate(M_):
            zf = -.10 + .52 * math.exp(-((x - .55) / .9) ** 2) * (.5 + .5 * math.sin(3 * i) ** 2)
            o.put((x, y - .1, zf + br), (0, a, 0), .95, (0, 0), .05, .8, 0)
        yb = lerp(8.6, 5.55, q)
        Yy = yb + V_ * 3.2
        hl = .72 * np.exp(-((X * 2.3) / 1.25) ** 2) * np.clip((Yy - 5.2) / .8, 0, 1) + .06
        A_ = np.stack([.55 + 2.35 * X, Yy, hl + br + .02 * np.sin(9 * X + 3 * Yy) - .18 + (.35 * (1 - q) * (1 - V_) ** 4)], -1).reshape(-1, 3)
        for o in BL:
            A.put(o, A_)
        sh = ease(seg(u, .72, .80))
        bx = lerp(-1.95, -1.45, q)
        bu(T, t, lt, b, bx, lerp(6.6, 5.3, q), lerp(.9, .25, q), z=.0 + .03 * abs(math.sin(7 * t)) * (q < 1), look=(.6, -.3) if sh < .5 else (.0, .0), wide=1.0, brow=.7, tilt=.06 * math.sin(3 * t), arms=(lerp(1.75, 1.5, sh), lerp(1.6, 2.55, sh)), blink=lt - 2.1)
        pl = seg(u, .56, .72)
        PW.location = (bx + .62, 4.9, .95 + .16 * abs(math.sin(9 * t))) if 0 < pl < 1 else ((lerp(bx + .6, .55, 1), 5.35, .12) if pl >= 1 else (0, 0, -30))
        PW.rotation_euler = (.3, .15 * math.sin(9 * t) * (pl < 1), 0)
        dolly(ease(u), (-.75, .65, 1.75), (.35, .95, 1.45), (-.10, 6, .80), (.25, 6, .72), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_layers(S, T):
    """Thump, thump, thump: slabs of sand and mud fall from above, each with another colour; the ground grows like a cake; Burghi and Ziad stand on top and are lifted by every slab; at the bottom, thin as a sheet, the dark layer of the sleepers."""
    P.air("gold52", 1.6)
    cs = [K.pbr("f_lr%d" % i, c, .95, bump=.9, bscale=9) for i, c in enumerate(((.56, .31, .095), (.23, .125, .055), (.66, .46, .18), (.33, .24, .095), (.46, .19, .060), (.52, .42, .22)))]
    SL = []
    H = [.34, .26, .42, .30, .36, .28, .38]
    for i, hh in enumerate(H):
        n = 60
        x = np.linspace(-3.1, 3.1, n)
        a = .05 * np.sin(2.1 * x + i) + .03 * np.sin(4.7 * x + 2 * i)
        b_ = .05 * np.sin(2.1 * x + i + 1) + .03 * np.sin(4.7 * x + 2 * i + 2)
        if i == 0:
            a = 0 * a
        V4 = np.concatenate([np.stack([x, 0 * x + y, z_], -1) for y, z_ in ((-1.0, a), (-1.0, hh + b_), (1.0, hh + b_), (1.0, a))])
        F = [(j * n + k, j * n + k + 1, ((j + 1) % 4) * n + k + 1, ((j + 1) % 4) * n + k) for j in range(4) for k in range(n - 1)] + [(0, n, 2 * n, 3 * n), (n - 1, 2 * n - 1, 3 * n - 1, 4 * n - 1)]
        SL.append(K.mesh("slb", V4, F, cs[i % 6], None, smooth=False))
    dk = K.pbr("f_drk", (.045, .040, .022), .7, bump=.6, bscale=20)
    hb(dk, None, (0, 6.6, -.93), (3.1, 1.0, .07), bevel=0)
    for i in range(16):
        o = Micro(i % 4, i, face=False)
        o.put((-2.8 + .37 * i, 5.62, -.92), (0, 1.3 * math.sin(5 * i), 0), .30)
    hb(cs[1], None, (0, 6.6, -1.35), (3.4, 1.1, .34), bevel=.04)
    z, b = B0.ziad(), burghi()
    r = random.Random(7)
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -30), .05), r.choice((-1, 1)), r.random(), r.random()) for _ in range(28)]
    keylight(1.4, (0, 1.9, 1.7))
    Z0 = [-.86 + sum(H[:i]) for i in range(8)]
    TM = [.04 + .115 * i for i in range(7)]

    def top(u):
        k, v = 0, 0.
        for i, a in enumerate(TM):
            if u > a + .07:
                k, v = i + 1, u - a - .07
        return Z0[k], k, v

    def anim(t, lt, u):
        for i, o in enumerate(SL):
            e = seg(u, TM[i], TM[i] + .07)
            o.location = (.0, 6.6 + .003 * i, lerp(5.0, Z0[i], e ** 2)) if e > 0 else (0, 6.6, 9)
        zt, k, v = top(u)
        hop = .42 * math.sin(PI * min(1, v / .055)) if k and v < .055 else 0
        nx = next((a for a in TM if a + .07 > u), None)
        fly = 0
        if nx is not None and u > nx:                                 # the next slab falls: they hop over it
            fly = seg(u, nx, nx + .07)
            zt = lerp(zt, zt + .9, math.sin(PI * fly * .75))
        s = .035 * math.sin(50 * t) * math.exp(-60 * v)
        z.location, z.scale = (.85, 6.2, zt + .07 + hop * .5), (.80,) * 3
        zi(T, t, z, (.56, -.24, 1.30 + .25 * (fly > 0), -.8, .3), (-.56, -.24, 1.30 + .25 * (fly > 0), -.8, .3), 1, yaw=-.2, brows=1.2, blink=lt - 2.0)
        b.scale = (.85,) * 3
        bu(T, t, lt, b, -.95, 6.2, .25, z=zt + .07 + hop, look=(.4, .6), wide=1.6, brow=1.2, tilt=.12 * math.sin(9 * t), arms=(2.4, 2.4), blink=9)
        for o, q, p, c in DU:
            e = v / .10
            on = k and 0 < e < 1
            o.location = (q * (3.1 + .9 * e * (.5 + p)), 5.6 + .5 * c, Z0[max(0, k - 1)] + .15 + .35 * e * c) if on else (0, 0, -30)
            o.scale = (.06 + .16 * math.sin(PI * min(1, e)) * (.5 + c),) * 3
        kq = ease(u)
        cam((lerp(-1.6, .9, kq) + s, lerp(-.7, -1.1, kq), lerp(.9, 2.3, kq) + s), (lerp(-.2, .05, kq), 6.5, lerp(.05, 1.15, kq)), lerp(23, 24, kq), roll=lerp(.05, -.05, u) + s)
        return {}
    return anim


def s_then(S, T):
    """Burghi sits on top of the finished cake of stone with a spoon round his neck and waits; an hourglass as big as a house turns over by itself; sand from it buries him to the nose; he looks at the hourglass, at us."""
    P.air("dusk51", 1.8)
    dunes(0, 55, (1.2, 34), (-18, 18), .16)
    HG = K.empty("hgl", (1.35, 6.8, 1.62))
    gl = K.pbr("f_jar", (.60, .66, .44), .05, coat=1., alpha=.16)
    V.lathe("hgl", [(.78, -1.38), (.86, -1.0), (.72, -.52), (.10, -.03), (.08, 0), (.10, .03), (.72, .52), (.86, 1.0), (.78, 1.38)], gl, HG, n=80)
    for q in (-1, 1):
        cyl(O.WOOD(1), HG, (0, 0, q * 1.46), 1.02, .14, n=80, bevel=.03)
        cyl(BRAS(), HG, (0, 0, q * 1.36), .84, .06, n=80)
    for i in range(4):
        a = PI / 4 + PI / 2 * i
        cyl(O.WOOD(1), HG, (.90 * math.cos(a), .90 * math.sin(a), 0), .045, 2.8, n=24)
    n, k = 60, 14
    a_, q_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    SA = [K.mesh("sad", np.zeros((n * k, 3)), OK.grid(n, k), DUNE(), None) for _ in range(2)]
    JT = cyl(DUNE(), None, (0, 0, -30), .035, 1.2, n=14)
    HP = K.mesh("hep", np.zeros((n * k, 3)), OK.grid(n, k), DUNE(), None)
    ST_ = [K.tube("stm", [(0, 0, 0)] * 6, .05, DUNE(), None)]
    b = burghi()
    keylight(1.35, (0, 1.9, 1.7))

    def rad(z_):
        return float(np.interp(z_, [-1.38, -1.0, -.52, -.03, .03, .52, 1.0, 1.38], [.74, .82, .68, .06, .06, .68, .82, .74]))

    def anim(t, lt, u):
        q = seg(u, .0, .92)
        up, lo = lerp(.95, .10, q), lerp(-1.36, -.62, q ** .6)
        for o, za, zb, sg in ((SA[0], .03, up, -1), (SA[1], -1.37, lo, 1)):
            z_ = np.where(q_ < .75, za + (zb - za) * q_ / .75, zb)
            R_ = np.vectorize(rad)(z_) * .985 * np.where(q_ < .75, 1, (1 - q_) / .25)
            z_ = z_ + np.where(q_ >= .75, sg * .16 * (q_ - .75) / .25, 0)
            A.put(o, np.stack([1.35 + R_ * np.cos(a_), 6.8 + R_ * np.sin(a_), 1.62 + z_], -1).reshape(-1, 3))
        JT.location = (1.35, 6.8, 1.62 - .62)
        g = ease(seg(u, .12, .85))
        R_ = 1.15 * (.5 + .5 * g) * q_
        A.put(HP, np.stack([-1.15 + R_ * np.cos(a_), 5.4 + R_ * np.sin(a_), -.02 + 1.18 * g * (1 - q_ ** 1.5)], -1).reshape(-1, 3))
        A.pts(ST_[0], [Vector((.42, 6.2, 2.7)).lerp(Vector((-1.10, 5.45, 1.25 * g)), i / 5) + Vector((0, 0, .55 * math.sin(PI * i / 5))) for i in range(6)])
        bu(T, t, lt, b, -1.15, 5.35, .15, z=.02, look=(lerp(.7, 0, ease(seg(u, .70, .80))), lerp(.4, .1, u)), wide=1.2, brow=lerp(.8, -.2, u), tilt=.05 * math.sin(2 * t), arms=(1.7, 1.7), blink=lt - 1.3)
        HG.rotation_euler = (0, .012 * math.sin(3 * t), 0)
        dolly(ease(u), (.55, .05, 1.25), (-.55, .75, 1.45), (.15, 6, 1.55), (-.25, 6, 1.35), lerp(21, 23, u), (.05, -.05))
        return {}
    return anim


def s_pot(S, T):
    """The earth as a kettle: a round pot of rock with a brass gauge; below it a red glow; Ziad in shirt sleeves turns the wheel of time, numbers of years as rings; inside, seen through a window, the sleepers shine, shiver, and pop into green bubbles; the lid dances."""
    P.air("pit52", 1.75)
    rk = K.pbr("f_rck", (.24, .135, .058), .95, bump=1.6, bscale=2.4, col2=(.13, .068, .030), cscale=1.1)
    hb(rk, None, (0, 9.6, 1.5), (9, .2, 5), bevel=0)
    hb(rk, None, (0, 5, -.10), (9, 4.6, .08), bevel=0)
    PO = K.empty("pot", (.75, 6.6, .55))
    pm = K.pbr("f_ptm", (.40, .24, .095), .8, bump=1.1, bscale=5, col2=(.24, .13, .050), cscale=2.)
    V.lathe("pot", [(0, 0), (.80, .0), (1.22, .35), (1.32, .85), (1.18, 1.38), (1.02, 1.55), (.94, 1.55), (1.05, 1.30)], pm, PO, n=90)
    LD = K.empty("lid", (.75, 6.6, 2.13))
    V.lathe("lid", [(1.08, 0), (1.05, .07), (.62, .24), (.16, .30), (.0, .31)], pm, LD, n=90)
    ball(BRAS(), LD, (0, 0, .40), .12)
    cyl(BRAS(), PO, (-.12, -1.10, .78), .60, .14, (PI / 2, 0, 0), n=90, bevel=.02)
    cyl(K.pbr("f_win", (.10, .16, .06), .2, emit=(.55, .50, .10), es=.16), PO, (-.12, -1.18, .78), .52, .02, (PI / 2, 0, 0), n=80)
    M_ = [Micro(i % 4, i) for i in range(9)]
    gm = K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6)
    BB = [ball(gm, None, (0, 0, -30), .1) for _ in range(9)]
    UP = [(ball(gm, None, (0, 0, -30), .1), i / 14, (i * .618) % 1) for i in range(14)]
    FL = Flames([(.75 + x, 6.2, .02, .42 + .1 * math.sin(5 * x)) for x in np.linspace(-.9, .9, 11)], 21)
    K.light("POINT", (.75, 5.6, .35), 130, (1, .48, .14), .4)
    GA = K.empty("gau", (1.78, 5.50, 1.55))
    cyl(BRAS(), GA, (0, .03, 0), .25, .07, (PI / 2, 0, 0), n=70, bevel=.01)
    cyl(IVOR(), GA, (0, -.01, 0), .21, .02, (PI / 2, 0, 0), n=70)
    ND = K.empty("ndl", (0, -.03, 0), GA)
    hb(S0.TOM(), ND, (0, 0, .085), (.014, .004, .09), bevel=0)
    for i in range(9):
        a = -2.1 + 4.2 * i / 8
        hb(INK(), GA, (.175 * math.sin(a), -.025, .175 * math.cos(a)), (.007, .003, .022), (0, a, 0), bevel=0)
    WH = K.empty("whe", (-1.45, 5.4, 1.12))
    ring(BRAS(), WH, (0, 0, 0), .36, .035, (PI / 2, 0, 0))
    for i in range(4):
        a = PI * i / 4
        K.tube("whe", [(-.35 * math.cos(a), 0, -.35 * math.sin(a)), (.35 * math.cos(a), 0, .35 * math.sin(a))], .018, BRAS(), WH)
        ball(S0.TOM(), WH, (.36 * math.cos(a), -.03, .36 * math.sin(a)), .05)
        ball(S0.TOM(), WH, (-.36 * math.cos(a), -.03, -.36 * math.sin(a)), .05)
    cyl(LEATHER(), None, (-1.45, 5.55, .55), .06, 1.15, n=24)
    z = B0.ziad()
    keylight(1.15, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        w = 3.4 * t
        WH.rotation_euler = (0, w, 0)
        z.location = (-2.15, 5.55, .0)
        c, s = math.cos(w), math.sin(w)
        zi(T, t, z, (.52 + .10 * c, -.42, 1.12 - .22 * s, -.3, .2), (.20 - .06 * c, -.42, 1.12 + .20 * s, -.3, .2), 1, yaw=.45, lean=.04 * s, brows=1.0, blink=lt - 2.2)
        ND.rotation_euler.y = lerp(-1.9, 1.9, ease(seg(u, .05, .85))) + .05 * math.sin(30 * t)
        for i, m in enumerate(M_):
            a = 2 * PI * i / 9
            r = .33 if i else 0
            p = (.63 + r * math.cos(a + .6 * t), 5.32, 1.33 + r * math.sin(a + .6 * t))
            q = seg(u, .30 + .055 * i, .36 + .055 * i)
            sh = .012 * math.sin(40 * t + i) * seg(u, .15 + .04 * i, .30 + .055 * i)
            m.put((p[0] + sh, p[1], p[2]), (0, .4 * math.sin(2 * t + i), 0), .42 * (1 + .25 * math.sin(PI * q)) * (q < 1), (0, 0), .05 if u < .2 else 9, 1.2, .4)
            BB[i].location = (p[0], 5.32, p[2]) if q >= 1 else (0, 0, -30)
            BB[i].scale = (.13 * (1 + .1 * math.sin(7 * t + i)),) * 3
        g = seg(u, .45, .6)
        LD.location.z = 2.13 + .12 * abs(math.sin(12 * t)) * g
        LD.rotation_euler = (0, .07 * math.sin(12 * t) * g, 0)
        for o, f, c_ in UP:
            e = (.7 * t + f) % 1
            sd = 1 if c_ > .5 else -1
            o.location = (.75 + sd * (1.05 + .5 * e + .3 * c_), 6.1, 2.15 + 1.7 * e) if g > 0 else (0, 0, -30)
            o.scale = (.04 + .10 * e,) * 3
        dolly(ease(u), (-.65, .35, 1.35), (.55, .55, 1.65), (-.25, 6, 1.30), (.05, 6, 1.45), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_waiter(S, T):
    """A table in the desert; a snail in a waiter's shirt comes with a covered dish, slower than grass; at the table waits a crab; then sits the big spinosaurus; then a skeleton; at last Burghi, with a napkin; the snail lifts the cover: one bubble, pop."""
    P.air("dusk51", 1.85)
    dunes(0, 56, (1.2, 34), (-18, 18), .14)
    TB = K.empty("tab", (.85, 5.6, 0))
    cyl(IVOR(), TB, (0, 0, .74), .62, .05, n=80, bevel=.02)
    V.lathe("tbc", [(.62, .74), (.66, .60), (.70, .42)], IVOR(), TB, n=90, wave=.06, k=12)
    cyl(O.WOOD(1), TB, (0, 0, .36), .06, .72, n=30)
    CB_ = Crab()
    Re = Spino("croc", "short", "oar", real=True)
    BN = Bones(None, 1.)
    b = burghi()
    B = bpy.data.objects["b_body"]
    K.mesh("nap", [(-.15, -.255, .44), (.15, -.255, .44), (.10, -.295, .30), (0, -.305, .22), (-.10, -.295, .30)], [(0, 1, 2, 3, 4)], S0.TOM(), B, smooth=False)
    SN = K.empty("sna", (0, 0, 0))
    bm = K.pbr("f_snb", (.52, .40, .17), .3, coat=.9, bump=.4, bscale=30)
    BO = K.tube("snb", [(0, 0, 0)] * 6, .13, bm, SN, [.35, .9, 1.05, 1.0, .85, .75])
    for i in range(15):
        a = .55 * i
        r = .05 + .021 * i
        ball(K.pbr("f_shl", (.46, .16, .035), .35, coat=.8, col2=(.62, .36, .08), cscale=5), SN, (-.12 + r * math.cos(a), .02, .48 + r * math.sin(a)), (.05 + .012 * i,) * 3)
    se = Eyes(SN, (.60, -.10, .94), .62, .10, lid=bm)
    ST = [K.tube("sns", [(.52, 0, .55), (.56, -.02, .75), (.60 + q * .06, -.06, .90)], .020, bm, SN) for q in (-1, 1)]
    del ST
    for q in (-1, 1):
        K.prim("cone", "bow", S0.TOM(), SN, loc=(.62, q * .05 - .14, .42), rot=(0, 0, 0) if q > 0 else (PI, 0, 0), radius1=.05, radius2=.01, depth=.09, vertices=20)
    DI = K.empty("dsh", (0, 0, 0))
    cyl(STEEL(), DI, (0, 0, 0), .24, .02, n=60)
    CV = V.lathe("cov", [(.21, 0), (.20, .09), (.12, .18), (0, .21)], STEEL(), DI, n=60)
    ball(BRAS(), CV, (0, 0, .235), .03)
    gm = K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6)
    BB = ball(gm, None, (0, 0, -30), .1)
    keylight(1.4, (0, 1.9, 1.7))

    def anim(t, lt, u):
        k = 0 if u < .20 else 1 if u < .40 else 2 if u < .56 else 3
        j = math.exp(-14 * (u - (0, .20, .40, .56)[k])) * .10
        CB_.put(t, (.85, 6.15, .80 + j) if k == 0 else (0, 0, -30), 0, 1.6, .5 + .4 * math.sin(9 * t), (-.6, 0))
        Re.put(t, (2.25, 7.1, .03 + j) if k == 1 else (0, 0, -30), PI, 1.15, .35, (.46, .44, -.25), .4 * abs(math.sin(5 * t)), (-.4, -.4), 1.2, lt - 3, .4, .08, 0, None, ((.36, -.18 + .1 * math.sin(9 * t)), (.44, -.16)))
        if k == 2:
            BN.put(t, {q: 1 for q in BN.g}, 0, (2.25, 7.1, .03 + j), PI, 1.15)
        else:
            BN.put(t, {q: 1 for q in BN.g}, 0, (0, 0, -30), PI, 1.15)
        s = seg(u, .0, .80)
        cr = .5 + .5 * math.sin(7 * t)
        x = lerp(-3.3, -.85, s)
        SN.location = (x, 5.35, .02)
        A.pts(BO, [(-.75 + .05 * cr, 0, .04), (-.45, 0, .10 + .04 * cr), (-.08, 0, .13), (.28, 0, .15 + .03 * cr), (.48, 0, .36), (.54, 0, .58)])
        se.put((.5, .0), .7, lt - 2.0, -.2)
        op = ease(seg(u, .82, .87))
        DI.location = (x + .98, 5.28, .80 + .015 * cr)
        CV.location = (.25 * op, 0, .55 * op)
        CV.rotation_euler = (0, .6 * op, 0)
        e = seg(u, .87, .96)
        BB.location = (x + .98, 5.2, .92 + .55 * e) if op > .2 and e < 1 else (0, 0, -30)
        BB.scale = (.07 + .05 * e,) * 3
        bu(T, t, lt, b, 1.55 if k == 3 else 0, 6.2, -.45, z=.12 + j if k == 3 else -30, look=(-.7, -.2), wide=1.4, brow=.9, tilt=.05 * math.sin(4 * t), arms=(2.0 + .15 * math.sin(10 * t), 2.0 - .15 * math.sin(10 * t)), blink=lt - 3.0)
        dolly(ease(u), (.65, .15, 1.45), (-.35, .45, 1.35), (.15, 6, 1.15), (.10, 6, 1.10), lerp(22, 24, u), (.05, -.05))
        return {}
    return anim
