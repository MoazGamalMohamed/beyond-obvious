"""FILM 48, scene 11: the unknown appointment.

Lines: 0 B well... I shall wait for them here until they shine again! | 1 Z you will wait long! once or twice a year... and sometimes nothing! | 2 B and in which place? | 3 Z most of them in the Arabian Sea... near the island of Socotra! | 4 B and who tells them when to start? | 5 Z perhaps the winds... and the currents of the sea when they change! | 6 B do you have the phone number of the wind? | 7 Z the scientists collected the stories of the sailors... so that they know the next appointment! | 8 B so the old log books... have become a map!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from circus import Lens, spot, moss, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    import milky as Y0
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, Noct, OLIV, STEEL, Yacht, insp, room, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "PNAS"), (3, 3, "Colorado State"), (5, 5, "Colorado State"), (7, 7, "Colorado State")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wait)), dict(t0=w(1) - .3, f=live(s_long)), dict(t0=w(2) - .3, f=live(s_place)), dict(t0=w(3) - .3, f=live(s_socotra)),
            dict(t0=w(4) - .3, f=live(s_tells)), dict(t0=w(5) - .3, f=live(s_wind)), dict(t0=w(6) - .3, f=live(s_phone)), dict(t0=w(7) - .3, f=live(s_stories)),
            dict(t0=w(8) - .3, f=live(s_map))]


def dragon(loc, s=1., seed=1):
    """A dragon's blood tree of Socotra: a thick stem that forks and forks, on top a flat green umbrella."""
    E = K.empty("drg", loc)
    E.scale = (s,) * 3
    bk = K.pbr("w_bak", (.30, .19, .085), .85, bump=.6, bscale=9)
    K.tube("drg", [(0, 0, -.05), (.03, 0, .45), (0, 0, .85)], .13, bk, E, [1.25, 1, .9])
    r = random.Random(seed)
    for i in range(7):
        a = 2 * PI * i / 7 + .2
        p = (.30 * math.cos(a), .26 * math.sin(a), 1.22)
        K.tube("drg", [(0, 0, .80), (.14 * math.cos(a), .12 * math.sin(a), 1.02), p], .062, bk, E, [1.1, .9, .8])
        for q in (-.35, .35):
            K.tube("drg", [p, ((.55 + .1 * r.random()) * math.cos(a + q), (.50 + .1 * r.random()) * math.sin(a + q), 1.52)], .038, bk, E, [1, .7])
    V.lathe("drg", [(0, 1.50), (.55, 1.50), (.86, 1.60), (.92, 1.68), (.70, 1.84), (.35, 1.93), (0, 1.96)], K.pbr("w_lef", (.12, .24, .055), .8, bump=1.8, bscale=22, col2=(.20, .32, .08), cscale=9), E, n=60)
    return E


def s_wait(S, T):
    """Burghi has set himself up on the jetty: camp stool, thermos, umbrella, forty tins; time lapse: sun, moon, sun, moon go over him, a gull builds a nest on his cap, moss grows, the tins become fewer; he does not blink."""
    P.air("dawn48", 1.0)
    Se = Milk(amp=.6)
    for i in range(13):
        hb(O.WOOD(i % 2), None, (-2.6 + .40 * i, 4.2, .32), (.185, .85, .035), bevel=.012)
    for x in (-2.3, -.4, 1.5):
        cyl(O.WOOD(0), None, (x, 3.42, .1), .07, 1.1)
    K.tube("umb", [(.62, 4.55, .35), (.62, 4.55, 2.25)], .025, O.WOOD(1), None)
    for i in range(10):
        a0, a1 = 2 * PI * i / 10, 2 * PI * (i + 1) / 10
        V_ = [(.62 + 1.0 * f * math.cos(a), 4.55 + 1.0 * f * math.sin(a), 2.32 - .38 * f * f) for f in np.linspace(.02, 1, 6) for a in (a0, (a0 + a1) / 2, a1)]
        K.mesh("umb", V_, OK.grid(3, 6), (S0.TOM(), IVOR())[i % 2], None)
    TN = []
    for i in range(15):
        o = cyl((MUST(), PETR(), S0.TOM())[i % 3], None, (0, 0, -9), .07, .16)
        TN.append((o, (-1.72 + .15 * (i % 5) + .075 * (i // 5), 3.72, .44 + .165 * (i // 5))))
    b = insp()
    H_ = bpy.data.objects["b_head"]
    NS = K.empty("nst", (0, .02, .40), H_)
    r = random.Random(3)
    for i in range(16):
        a = 2.4 * i
        hb(O.WOOD(i % 2), NS, (.15 * math.cos(a), .15 * math.sin(a), .03 + .015 * (i % 4)), (.12, .010, .010), (r.uniform(-.2, .2), r.uniform(-.2, .2), a + 1.57), bevel=0)
    EG = [ball(IVOR(), NS, (.05 * math.cos(2.1 * i), .05 * math.sin(2.1 * i), .07), (.045, .045, .060)) for i in range(3)]
    MS = [ball(OLIV(), (H_, bpy.data.objects["b_body"])[i % 2], (.24 * math.cos(1.9 * i), -.10 + .08 * math.sin(3 * i), -.12 + .05 * (i % 5)), .001) for i in range(14)]
    SN, MN = ball(glow("w_sun", (1, .62, .18), 1.4), None, (0, 0, -30), .9), ball(IVOR(), None, (0, 0, -30), .7)
    sl = K.light("SUN", (0, 0, 5), 0, (1, .74, .42), .1)
    keylight(.95, (0, 2.8, 1.3))
    assert EG

    def anim(t, lt, u):
        ph = 3.5 * ease(seg(u, .25, 1)) * 2 * PI
        Se.put(t, k=.05)
        for o, p in ((SN, 0), (MN, PI)):
            a = ph + p + .9
            o.location = (-9 * math.cos(a), 26, 1.0 + 9.5 * math.sin(a))
        sl.data.energy = 1.6 * max(0, math.sin(ph + .9))
        sl.rotation_euler = (.7, 1.1 * math.cos(ph + .9), 0)
        k = seg(u, .25, .95)
        for i, (o, p) in enumerate(TN):
            o.location = p if i < 15 - 13 * k else (0, 0, -9)
        NS.scale = (max(.001, ease(seg(u, .45, .60))),) * 3
        for i, o in enumerate(MS):
            o.scale = (.05 * ease(seg(u, .5 + .02 * i, .75 + .02 * i)) + .001, .03 * k + .001, .035 * k + .001)
        bu(T, t, lt, b, -.05, 4.05, .05 * math.sin(20 * u), z=.355, look=(.0, .1), wide=1.15, brow=.1, tilt=.02 * math.sin(3 * t), arms=(1.65, 1.65), blink=9)
        dolly(u, (.75, -.75, 1.35), (-.35, -.35, 1.45), (-.05, 4.4, 1.12), (-.10, 4.4, 1.22), 24, (.05, -.05))
        return {}
    return anim


def s_long(S, T):
    """The year as a big wheel at the fair: twelve gondolas in the dark; Ziad turns it: only one lights up, green gold; next year two; the next year: he turns it and turns it: none; he shows the empty palms."""
    P.air("nite48", 1.0)
    stars(420, 111)
    ground((.15, .11, .050), (.12, .13, .050), amp=.04, seed=3)
    WH = K.empty("whe", (1.05, 6.4, 2.05))
    for y in (-.22, .22):
        ring(S0.TOM(), WH, (0, y, 0), 1.60, .045, (PI / 2, 0, 0))
        ring(MUST(), WH, (0, y, 0), .55, .030, (PI / 2, 0, 0))
        for i in range(12):
            a = PI * i / 6
            K.tube("whe", [(0, y, 0), (1.6 * math.cos(a), y, 1.6 * math.sin(a))], .018, IVOR(), WH)
    cyl(BRAS(), WH, (0, 0, 0), .15, .60, (PI / 2, 0, 0))
    for q in (-1, 1):
        for y in (-.36, .36):
            K.tube("whe", [(1.05, 6.4 + y, 2.05), (1.05 + q * .95, 6.4 + y, .0)], .05, PETR(), None)
    GN = []
    for i in range(12):
        E = K.empty("gon", (0, 0, 0))
        cyl(BRAS(), E, (0, 0, 0), .014, .44, (PI / 2, 0, 0))
        m = K.pbr("w_gon%d" % i, (.10, .13, .075), .4, coat=.4, emit=(.62, 1., .40), es=0.)
        V.lathe("gon", [(0, -.42), (.12, -.41), (.17, -.30), (.17, -.16), (.0, -.16)], m, E, n=30)
        K.prim("cone", "gon", MUST(), E, loc=(0, 0, -.04), radius1=.20, radius2=.01, depth=.12, vertices=24)
        GN.append((E, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], i))
    li = K.light("POINT", (1.05, 5.4, 2.2), 0, (.75, 1., .5), .4)
    z = Y0.ziad((-.85, 3.85, 0))
    HD = K.empty("hdl", (.05, 4.5, 0))
    cyl(O.WOOD(0), HD, (0, 0, .45), .05, .9)
    CR = K.empty("crk", (0, -.10, .92), HD)
    ring(S0.TOM(), CR, (0, 0, 0), .26, .030, (PI / 2, 0, 0))
    for i in range(2):
        cyl(BRAS(), CR, (0, 0, 0), .016, .5, (0, PI / 2 * i, 0))
    keylight(1.0, (0, 2.8, 1.4))

    def anim(t, lt, u):
        g = 2 * PI * (ease(seg(u, .02, .32)) + ease(seg(u, .34, .62)) + 1.6 * ease(seg(u, .64, .95)))
        WH.rotation_euler = (0, -g * .5, 0)
        CR.rotation_euler = (0, -2 * g, 0)
        tot = 0
        for E, es, i in GN:
            a = PI * i / 6 + g * .5
            E.location = (1.05 + 1.6 * math.cos(a), 6.4, 2.05 + 1.6 * math.sin(a))
            E.rotation_euler = (0, .16 * math.sin(2.4 * t + i), 0)
            y1 = (i == 7) * seg(u, .16, .20) * (1 - seg(u, .34, .37))
            y2 = (i in (2, 9)) * seg(u, .46 + .05 * (i == 9), .50 + .05 * (i == 9)) * (1 - seg(u, .64, .67))
            es.default_value = .02 + 1.3 * (y1 + y2)
            tot += y1 + y2
        li.data.energy = 20 * tot
        em = ease(seg(u, .82, .92))
        q = 2 * g
        h = Vector((.05 + .24 * math.sin(q), 4.36, .92 + .24 * math.cos(q))) - Vector(z.location)
        zi(T, t, z, (lerp(h.x, .52, em), lerp(h.y, -.22, em), lerp(h.z, 1.16, em), .2, .4), (lerp(-.26, -.52, em), -.24, lerp(1.0, 1.16, em), -.2, .4), 1, yaw=lerp(.75, .05, em), pitch=-.04, brows=.7 + .4 * em, blink=lt - 3.)
        dolly(u, (-.75, -.35, .95), (.25, -.95, 1.45), (.10, 5, 1.45), (.15, 5, 1.55), 22, (.05, -.05))
        return {}
    return anim


def s_place(S, T):
    """Burghi has spread the whole world under him: a globe as big as a balloon; he runs on it like a circus bear, his nose of a magnifying glass on it: here? here? a penguin shakes its head; here?"""
    P.air("nite48", 1.15)
    stars(420, 112)
    G = K.empty("glb", (0, 4.6, .15))
    ball(K.pbr("w_gsea", (.030, .12, .095), .35, coat=.5), G, (0, 0, 0), .96)
    r = random.Random(17)
    ld = (MUST(), HONEY(), OLIV(), S0.TOM(), LEATHER())
    for i in range(9):
        a, c = r.random() * 6.28, r.uniform(-.8, 1.1)
        for j in range(7):
            aa, cc = a + r.gauss(0, .22), max(-1.2, min(1.3, c + r.gauss(0, .16)))
            p = Vector((math.cos(cc) * math.cos(aa), math.cos(cc) * math.sin(aa), math.sin(cc)))
            o = ball(ld[i % 5], G, tuple(p * .925), (.20, .20, .055))
            o.rotation_mode, o.rotation_quaternion = "QUATERNION", p.to_track_quat("Z", "Y")
    for i in range(6):
        K.tube("mer", [(.965 * math.cos(q) * math.cos(PI * i / 6), .965 * math.cos(q) * math.sin(PI * i / 6), .965 * math.sin(q)) for q in np.linspace(0, 2 * PI, 50)], .0045, BRAS(), G)
    b = insp()
    LN = K.empty("mgl", (0, 0, 0))
    ring(BRAS(), LN, (0, 0, 0), .20, .020, (PI / 2, 0, 0))
    ball(GLASS(.08), LN, (0, 0, 0), (.19, .02, .19))
    cyl(O.WOOD(0), LN, (0, 0, -.33), .022, .28)
    PG = []
    for i in range(3):
        E = K.empty("png", (0, 0, 0))
        ball(PETR(), E, (0, 0, .16), (.105, .09, .16))
        ball(IVOR(), E, (0, -.035, .14), (.080, .065, .13))
        H1 = K.empty("pgh", (0, 0, .34), E)
        ball(PETR(), H1, (0, 0, 0), .080)
        K.prim("cone", "png", MUST(), H1, loc=(0, -.10, -.01), rot=(PI / 2, 0, 0), radius1=.022, radius2=.003, depth=.07, vertices=12)
        e = Eyes(H1, (0, -.060, .025), .32)
        PG.append((E, H1, e, i))
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        G.rotation_euler = (2.4 * t * .6, .25 * math.sin(.8 * t), .4 * t)
        w = math.sin(9 * t)
        x = .16 * math.sin(2.1 * t)
        bu(T, t, lt, b, x, 4.55, .5 * math.sin(1.7 * t), z=1.10 + .03 * abs(w), look=(.5 * math.sin(3 * t), -.7), wide=1.3, brow=.6, tilt=-.8 * x, nod=.16, arms=(2.35 - .2 * w * .3, 2.35 + .2 * w * .3), blink=lt - .9)
        LN.location, LN.rotation_euler = (x + .30 + .12 * math.sin(2.7 * t), 4.05, 1.86 + .05 * math.sin(4 * t)), (.0, .35, 0)
        for E, H1, e, i in PG:
            E.location = (-1.65 + 1.65 * i, 3.75 if i != 1 else 3.3, .02 + .05 * abs(math.sin(4 * t + i)))
            E.scale = (1.25,) * 3
            H1.rotation_euler = (0, 0, .5 * math.sin(8 * t + 1.3 * i))
            e.put((0, .5), .9, blink=lt - .7 - .4 * i, brow=.2)
        dolly(u, (.65, -.55, .95), (-.45, -.75, 1.45), (.0, 4.6, 1.15), (.0, 4.6, 1.25), 23, (-.07, .07))
        return {}
    return anim


def s_socotra(S, T):
    """The island: umbrella trees with red blood of resin on high cliffs, under them the sea begins to shine all round; Ziad sits in the crown of one like on a table, legs dangling, and points down with his toe... the camera goes round and shows how alone the island lies."""
    P.air("nite48", 1.15)
    stars(520, 113)
    Se = Milk(y=(3, 60), amp=.6, k=.40, z=-1.6)
    rk = K.pbr("w_rok", (.34, .22, .100), .9, bump=.9, bscale=4, col2=(.44, .32, .15), cscale=2)
    n, m = 90, 26
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    w = 1 + .10 * np.sin(3 * a + 1) + .07 * np.sin(7 * a) + .035 * np.sin(17 * a)
    R_ = np.where(f < .55, 2.75 * (f / .55), 2.75 + .85 * ((f - .55) / .45) ** .8)
    H = np.where(f < .55, .0 + .10 * np.sin(5 * a + 9 * f) * f, -2.1 * ((f - .55) / .45)) + .06 * np.sin(23 * a) * (f > .55)
    K.mesh("isl", np.stack([.35 + R_ * w * np.cos(a), 6.2 + .75 * R_ * w * np.sin(a), H], -1).reshape(-1, 3), OK.grid(n, m), rk, None)
    dragon((1.35, 5.9, .0), 1.0, 1)
    dragon((2.45, 6.9, .0), .72, 2)
    dragon((-.35, 7.3, .0), .82, 3)
    dragon((-1.55, 6.6, .0), .60, 4)
    dragon((-.80, 5.2, .0), 1.12, 5)
    for i in range(9):
        ball(OLIV(), None, (-1.8 + .5 * i, 5.0 + .35 * (i % 4), .04), (.12, .10, .08))
    WL = [(K.empty("gul", (0, 0, 0)), i) for i in range(5)]
    for E, i in WL:
        ball(IVOR(), E, (0, 0, 0), (.10, .035, .035))
    WG = [(K.mesh("glw", [(-.03, 0, 0), (.05, 0, 0), (-.01, q * .24, .05), (.01, q * .24, .05)], [(0, 1, 3, 2)], IVOR(), E), q, i) for E, i in WL for q in (-1, 1)]
    ll = K.light("AREA", (.3, 2.6, -1.2), 90, (.75, 1., .50), 4., tgt=(.2, 6, .6))
    z = Y0.ziad((-.80, 4.62, 1.02))
    keylight(1.0, (0, 2.6, 2.0))
    assert ll

    def anim(t, lt, u):
        Se.put(t, k=.25 + .75 * seg(u, .1, .5))
        z.location = (-.95, 4.55, 2.05)
        pt = seg(u, .45, .56)
        zi(T, t, z, (lerp(.32, .56, pt), lerp(-.26, -.20, pt), lerp(1.0, 1.02 - .1 * pt, pt), .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=.14, brows=.8, blink=lt - 3.3)
        for E, i in WL:
            g = .5 * t + 1.3 * i
            E.location = (.4 + 2.6 * math.cos(g), 6 + 1.6 * math.sin(g), 2.7 + .25 * math.sin(2 * g + i))
            E.rotation_euler = (0, 0, g + PI / 2)
        for o, q, i in WG:
            o.rotation_euler = (q * .55 * math.sin(7 * t + i), 0, 0)
        k = ease(u)
        dolly(k, (-.35, .15, 2.35), (.75, -4.1, 3.4), (-.55, 5, 2.25), (.25, 6.4, .55), lerp(27, 22, k), (.04, -.05))
        return {}
    return anim


def s_tells(S, T):
    """Burghi sits in the control tower of an air port for waves: head phones, twelve telephones, paddles: number four, please shine; nobody; in the pit below the rods lie in deck chairs with sleeping masks."""
    P.air("room48", .95)
    hb(O.WOOD(0), None, (0, 5, -.06), (8, 5.2, .05), bevel=0)
    hb(OLIV(), None, (0, 7.6, .7), (8, .08, .9), bevel=0)
    stars(240, 115)
    Se = Milk(y=(8, 60), amp=.6)
    for i in range(7):
        hb(BRAS(), None, (-4.5 + 1.5 * i, 7.5, 2.6), (.04, .05, 1.3), bevel=.01)
    hb(BRAS(), None, (0, 7.5, 3.9), (8, .06, .05), bevel=0)
    DS = K.empty("dsk", (.0, 3.85, 0))
    hb(PETR(), DS, (0, 0, .30), (1.35, .30, .30), bevel=.05)
    hb(MUST(), DS, (0, -.05, .63), (1.40, .36, .04), (-.18, 0, 0), bevel=.02)
    BT = []
    for i in range(24):
        BT.append((ball((S0.TOM(), LUM(.9), IVOR(), PETR())[(i * 7) % 4], DS, (-1.2 + .21 * (i % 12), -.20 + .18 * (i // 12), .665 + .033 * (i // 12)), (.045, .045, .028)), i))
    PH = []
    for q in (-1, 1):
        for j in range(2):
            E = K.empty("tel", (q * (.86 + .34 * j), .10, .70), DS)
            hb((S0.TOM(), IVOR())[j], E, (0, 0, .05), (.12, .09, .055), bevel=.03)
            h = K.empty("hnd", (0, 0, .14), E)
            hb((S0.TOM(), IVOR())[j], h, (0, 0, 0), (.15, .03, .022), bevel=.015)
            for w in (-1, 1):
                ball((S0.TOM(), IVOR())[j], h, (w * .13, 0, -.015), (.045, .045, .035))
            PH.append((E, h, q, j))
    b = insp(cap=False)
    H_ = bpy.data.objects["b_head"]
    K.tube("hdp", [(.355 * math.cos(a), .02, .20 + .35 * math.sin(a)) for a in np.linspace(-.1, PI + .1, 24)], .022, INK(), H_)
    for q in (-1, 1):
        cyl(S0.TOM(), H_, (q * .335, .02, .0), .11, .08, (0, PI / 2, 0))
    PD = []
    for q in (-1, 1):
        E = K.empty("pad", (0, 0, 0))
        cyl(S0.TOM(), E, (0, 0, .30), .17, .025, (PI / 2, 0, 0))
        cyl(IVOR(), E, (0, -.015, .30), .09, .01, (PI / 2, 0, 0))
        cyl(O.WOOD(1), E, (0, 0, .06), .018, .22)
        PD.append((E, q))
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        Se.put(t, k=.05)
        w = math.sin(5.5 * t)
        bu(T, t, lt, b, .0, 4.55, .22 * math.sin(2.7 * t), z=.10, look=(.6 * math.sin(2.7 * t), .0), wide=1.3, brow=.7, tilt=.08 * math.sin(5.5 * t), nod=.04, arms=(2.35 + .30 * w, 2.35 - .30 * w), blink=lt - 1.3)
        for E, q in PD:
            E.location = (q * .56, 4.20, 1.20 - q * .16 * w)
            E.rotation_euler = (0, q * .35 - .25 * w, 0)
        for o, i in BT:
            o.scale = (.045, .045, .028 if (int(5 * t) * 7 + i) % 11 else .012)
        for E, h, q, j in PH:
            rg = (int(1.6 * t) + j + (q > 0)) % 3 == 0
            h.location.z = .14 + (.05 * abs(math.sin(38 * t)) if rg else 0)
            h.rotation_euler = (0, .10 * math.sin(41 * t) if rg else 0, 0)
        dolly(u, (.55, -.35, 1.85), (-.45, -.15, 1.15), (.0, 4.2, 1.02), (.0, 4.2, 1.15), 25, (.05, -.05))
        return {}
    return anim


def s_wind(S, T):
    """The sea as a big carpet that is turned: from the left the wind blows with full cheeks (a cloud with eyes), from below the current wheels its band of colours; Ziad with the coat blown up holds on to the mast of a small weather vane; where the bands cross, green gold wakes up."""
    P.air("day48", .85)
    n, m = 100, 60
    CP = K.mesh("crp", np.zeros((n * m, 3)), OK.grid(n, m), PETR(), None)
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    BD = []
    for i, m_ in enumerate((S0.TOM(), MUST(), IVOR(), OLIV())):
        o = K.mesh("bnd", np.zeros((90 * 5, 3)), OK.grid(90, 5), m_, None)
        BD.append((o, i))
    qa, qf = np.meshgrid(np.linspace(0, 1, 90), np.linspace(-1, 1, 5))
    CD = K.empty("cld", (-2.3, 6.2, 2.65))
    r = random.Random(2)
    for i in range(12):
        ball(IVOR(), CD, (.62 * math.cos(2.4 * i) * (.4 + .06 * i), .12 * math.sin(3 * i), .30 * math.sin(2.4 * i) * (.5 + .05 * i)), .40 - .012 * i)
    ce = Eyes(CD, (.22, -.44, .16), 1.0, brow=LEATHER())
    MO = ring(LEATHER(), CD, (.66, -.34, -.12), .075, .030, (PI / 2, 0, .7))
    WD = [K.tube("wnd", [(0, 0, 0)] * 20, .012, CREAM(), None, [.2, 1, .2]) for _ in range(7)]
    SP = [(ball(LUM(2.0), None, (0, 0, -9), .03), r.random(), r.random(), r.random()) for _ in range(120)]
    VN = K.empty("vne", (.75, 4.1, .1))
    cyl(O.WOOD(0), VN, (0, 0, .85), .030, 1.7)
    AR = K.empty("arw", (0, 0, 1.75), VN)
    cyl(BRAS(), AR, (0, 0, 0), .018, .9, (0, PI / 2, 0))
    K.prim("cone", "arw", S0.TOM(), AR, loc=(.50, 0, 0), rot=(0, PI / 2, 0), radius1=.10, radius2=.004, depth=.20, vertices=4)
    hb(S0.TOM(), AR, (-.42, 0, 0), (.13, .008, .10), bevel=0)
    z = Y0.ziad((.35, 4.0, .16))
    keylight(1.0, (0, 2.8, 1.4))
    assert MO

    def hgt(x, y, t):
        return .08 * np.sin(1.4 * x - 2.2 * t) * np.cos(.9 * y) + .05 * np.sin(2.6 * x + 1.7 * y - 3 * t)

    def anim(t, lt, u):
        X, Y = -7 + 14 * a, 2.2 + 11 * f
        A.put(CP, np.stack([X, Y, hgt(X, Y, t)], -1).reshape(-1, 3))
        k = ease(seg(u, .0, .55))
        for o, i in BD:
            th = -.6 + (4.8 + .4 * i) * qa * k + .5 * t
            R_ = .55 + 2.9 * qa + .16 * i
            x = .55 + R_ * np.cos(th) + .05 * qf * np.cos(th)
            y = 6.4 + .72 * R_ * np.sin(th) + .05 * qf * np.sin(th)
            A.put(o, np.stack([x, y, hgt(x, y, t) + .035 + .006 * i], -1).reshape(-1, 3))
        bl = .5 + .5 * math.sin(2.1 * t)
        CD.scale = (1.0 + .08 * bl, 1, 1.0 + .10 * bl)
        CD.location = (-2.35 + .15 * math.sin(t), 6.2, 2.60 + .08 * math.sin(1.3 * t))
        ce.put((.8, -.4), 1.0 - .3 * bl, blink=lt - 2., brow=-.4)
        for i, o in enumerate(WD):
            e = (.8 * t + i / 7) % 1
            x0 = -1.6 + 4.6 * e
            A.pts(o, [(x0 + 1.1 * q, 5.6 - .15 * i, 2.35 - .13 * i - .35 * e + .10 * math.sin(6 * q + 4 * t + i)) for q in np.linspace(0, 1, 20)])
        w = seg(u, .55, .75)
        for i, (o, p, q, h) in enumerate(SP):
            rr, g = 2.2 * p ** .5, 6.28 * q
            x, y = .9 + rr * math.cos(g), 6.6 + .8 * rr * math.sin(g)
            on = max(0, min(1, (w * 2.6 - rr) * 2))
            o.location = (x, y, float(hgt(x, y, t)) + .07)
            o.scale = (.042 * on * (.6 + .4 * math.sin(3 * t + i)) + .0001,) * 3
        AR.rotation_euler = (0, 0, .25 * math.sin(5 * t) + .1)
        zi(T, t, z, (.36, .06, 1.26 + .02 * math.sin(9 * t), .2, .2), (lerp(-.36, -.62, w), lerp(-.30, -.20, w), lerp(1.12, 1.26, w), -.1, .5), 1, yaw=lerp(-.5, .1, w), pitch=.02, lean=.0, tilt=.05 * math.sin(6 * t), brows=.7 + .4 * w, blink=lt - 2.1)
        dolly(u, (-.65, -.65, 1.95), (.35, -.25, 2.45), (-.15, 5, 1.25), (.10, 5.4, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_phone(S, T):
    """Burghi in a telephone box in the middle of the sea: the receiver to his ear: a storm comes out of it and blows his cap off, his claws, his cheeks; he shouts: louder please!; hangs up; coins fall out; hail."""
    P.air("nite48", 1.05)
    stars(420, 117)
    Se = Milk(amp=.7)
    BX = K.empty("box", (0, 4.3, .0))
    for x in (-.62, .62):
        for y in (-.5, .5):
            hb(S0.TOM(), BX, (x, y, 1.2), (.05, .05, 1.2), bevel=.012)
    hb(S0.TOM(), BX, (0, 0, .04), (.68, .56, .06), bevel=.02)
    hb(S0.TOM(), BX, (0, 0, 2.42), (.70, .58, .10), bevel=.03)
    ball(S0.TOM(), BX, (0, 0, 2.50), (.62, .50, .14))
    hb(glow("w_can", (1, .70, .28), 1.2), BX, (0, -.585, 2.42), (.42, .01, .06), bevel=0)
    for z_ in (.55, 1.1, 1.65):
        hb(S0.TOM(), BX, (0, .5, z_), (.62, .02, .02), bevel=0)
        for q in (-1, 1):
            hb(S0.TOM(), BX, (q * .62, 0, z_), (.02, .5, .02), bevel=0)
    TL = K.empty("tel", (.40, .28, 1.25), BX)
    hb(INK(), TL, (0, 0, 0), (.15, .10, .24), bevel=.03)
    ring(BRAS(), TL, (0, -.105, .06), .075, .014, (PI / 2, 0, 0))
    b = insp(cap=False, bag=False)
    CP = K.empty("cp2", (0, 0, 0))
    V.lathe("cp2", [(.225, 0), (.232, .075), (.262, .135), (.250, .165), (.12, .195), (0, .198)], PETR(), CP, n=70)
    ring(MUST(), CP, (0, 0, .045), .231, .013)
    RC = K.empty("rcv", (0, 0, 0))
    K.tube("rcv", [(0, -.02, -.16), (.04, -.05, -.08), (.04, -.05, .08), (0, -.02, .16)], .030, INK(), RC)
    for q in (-1, 1):
        ball(INK(), RC, (-.02, -.02, q * .17), (.06, .05, .045))
    CO_ = K.tube("crd", [(0, 0, 0)] * 40, .009, INK(), None)
    r = random.Random(5)
    PA = [(hb((IVOR(), MUST(), S0.TOM())[i % 3], None, (0, 0, -9), (.05, .003, .035), bevel=0), r.random(), r.random(), r.random()) for i in range(34)]
    WD = [K.tube("wnd", [(0, 0, 0)] * 16, .010, CREAM(), None, [.2, 1, .2]) for _ in range(6)]
    pl = K.light("POINT", (0, 4.0, 2.2), 18, (1, .76, .42), .12)
    keylight(1.05, (0, 2.8, 1.4))
    assert pl

    def anim(t, lt, u):
        Se.put(t, k=.05)
        st = seg(u, .22, .30) * (1 - seg(u, .84, .88))
        j = .03 * math.sin(47 * t) * st
        BX.rotation_euler = (0, .02 * math.sin(33 * t) * st + .02 * math.sin(1.4 * t), 0)
        bu(T, t, lt, b, -.12 + j, 4.05, .10, z=.10, look=(lerp(.5, -.4, st), .0), wide=lerp(1.0, .35, st) + 1.0 * seg(u, .88, .92), brow=lerp(.6, -1.0, st), tilt=-.24 * st + .05 * math.sin(31 * t) * st, nod=0, arms=(1.9 + .5 * st, 2.45), blink=9)
        RC.location = (.30 + j - .10 * st, 3.86, 1.44)
        RC.rotation_euler = (0, .12 - .24 * st, .3)
        q = np.linspace(0, 1, 40)
        A.pts(CO_, [(.31 + j + .10 * s + .03 * math.cos(44 * s), 3.86 + .72 * s, 1.28 - .55 * math.sin(PI * s) - .10 * s + .03 * math.sin(44 * s)) for s in q])
        g = seg(u, .26, .62)
        CP.location = (-.12, 4.07, 1.62) if g == 0 else (-.12 - 3.0 * g, 3.9 - .4 * g, 1.62 + 1.5 * g - .6 * g * g)
        CP.rotation_euler = (3 * g, -5 * g, 0)
        for i, (o, p, qq, h) in enumerate(PA):
            e = (1.7 * t + p) % 1
            o.location = (.15 - 3.6 * e, 3.75 + .4 * (h - .5), 1.45 + 1.1 * (qq - .5) * (.2 + 1.3 * e) + .15 * math.sin(9 * e + i)) if st > .5 else (0, 0, -9)
            o.rotation_euler = (9 * t + i, 7 * t, i)
        for i, o in enumerate(WD):
            e = (1.9 * t + i / 6) % 1
            A.pts(o, [(.12 - 3.4 * e - .8 * s, 3.7, 1.45 + .22 * (i - 2.5) * (.3 + e) + .06 * math.sin(8 * s - 9 * t + i)) if st > .5 else (0, 0, -9 - s) for s in np.linspace(0, 1, 16)])
        dolly(u, (-.75, -.35, 1.25), (.25, -.65, 1.45), (-.15, 4.2, 1.28), (-.05, 4.2, 1.32), 24, (.06, -.06))
        return {}
    return anim


def s_stories(S, T):
    """A bar for old stories: sailors sit at a long table, each lays a sheet, a bottle, a page on it; two researchers with an ear trumpet write down; Ziad pins every story as a lamp into a big calendar wheel on the wall: a pattern begins to be seen."""
    P.air("room48", 1.05)
    room(2, y=7.6)
    hb(O.WOOD(1), None, (.0, 5.2, .60), (2.9, .55, .05), bevel=.02)
    for x in (-2.6, 0, 2.6):
        hb(O.WOOD(0), None, (x, 5.2, .29), (.06, .40, .29), bevel=.01)
    F_ = [Z.folk(k, (x, y, 0), 0., .92) for k, x, y in (("sailor", -1.0, 6.05), ("captain", -.05, 6.10), ("mason", .90, 6.05), ("expert1", 1.85, 6.05), ("lady", -1.95, 6.05))]
    for i in range(5):
        x = -2.1 + 1.0 * i
        if i % 2:
            hb(IVOR(), None, (x, 5.0, .655), (.17, .12, .004), (0, 0, .2 * (-1) ** i), bevel=0)
            for j in range(4):
                hb(INK(), None, (x, 4.94 + .045 * j, .661), (.11, .004, .001), (0, 0, .2 * (-1) ** i), bevel=0)
        else:
            V.lathe("bot", [(0, 0), (.07, 0), (.075, .18), (.03, .26), (.03, .34)], K.pbr("w_btl", (.12, .24, .07), .06, alpha=.45, coat=.7), None, n=30).location = (x, 5.05, .65)
            hb(IVOR(), None, (x, 5.05, .75), (.022, .022, .07), bevel=.01)
    WH = K.empty("whe", (1.05, 4.05, 1.55))
    WH.rotation_euler = (0, 0, -.12)
    cyl(O.WOOD(0), WH, (0, .03, 0), .92, .05, (PI / 2, 0, 0))
    for r_ in (.90, .62, .34):
        ring(BRAS(), WH, (0, -.005, 0), r_, .012, (PI / 2, 0, 0))
    for i in range(12):
        a = PI * i / 6
        hb(BRAS(), WH, (.62 * math.cos(a), -.004, .62 * math.sin(a)), (.28, .004, .004), (0, -a, 0), bevel=0)
    cyl(O.WOOD(0), None, (1.05, 4.15, .35), .05, .75)
    r = random.Random(8)
    PN = []
    for i in range(34):
        s_ = r.random()
        a = (r.gauss(1.75, .28) if s_ < .42 else r.gauss(4.65, .30) if s_ < .84 else 6.28 * r.random())
        q = r.uniform(.40, .85)
        PN.append((ball(LUM(1.8), WH, (q * math.cos(a), -.03, q * math.sin(a)), .030), i))
    z = Y0.ziad((-.18, 3.62, 0))
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        for i, f in enumerate(F_):
            sp = max(0, math.sin(1.6 * t + 1.7 * i))
            wr = i >= 3
            f.pose(t, look=(.4 * math.sin(1.1 * t + i), -.1 if not wr else -.6), wide=1.0 + .4 * sp, brow=.5 + .5 * sp, tilt=.08 * math.sin(2 * t + i), nod=.12 * wr, blink=lt - .8 - .5 * i, a=(.20, -.40, .92 + (.28 * sp if not wr else .02 * math.sin(20 * t))), b=(-.24, -.40, .90 + (.20 * max(0, math.sin(1.6 * t + 1.7 * i + 1)) if not wr else 0)))
        n_ = 34 * seg(u, .05, .92)
        for o, i in PN:
            k = max(0, min(1, n_ - i))
            o.scale = (.030 * (k + .5 * math.sin(PI * k)) + .0001,) * 3
        c = int(n_ * .5)
        p, p2 = (PN[min(33, 2 * j)][0].location for j in (c, c + 1))
        g = ease(n_ * .5 - c)
        h = Vector(p).lerp(Vector(p2), g)
        hl = Vector((1.05 + h.x, 3.92, 1.55 + h.z)) - Vector(z.location)
        d = min(1, .80 / max(.01, math.hypot(hl.x - .15, hl.z - 1.25)))
        zi(T, t, z, (.15 + (hl.x - .15) * d, lerp(.05, .18, .5), 1.25 + (hl.z - 1.25) * d, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.70, pitch=-.04, brows=.7, blink=lt - 2.8)
        dolly(u, (-.75, -.45, 1.55), (.40, -.30, 1.45), (-.05, 4.8, 1.10), (.30, 4.6, 1.22), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_map(S, T):
    """Burghi throws all the old log books into the air: the pages fly, and when they fall they lay themselves next to each other, edge to edge: coasts run from page to page, a big map, on which a trail of light points glimmers; he stands on it as a tiny compass needle and turns."""
    P.air("room48", 1.0)
    room(0, y=8.5)
    PG = []
    r = random.Random(11)
    nx, ny = 9, 6
    ct = [(-1.4, 5.0, .75), (1.6, 5.7, .80), (.7, 3.9, .42), (-2.4, 6.0, .5)]
    for i in range(nx):
        for j in range(ny):
            x, y = -2.8 + .70 * i, 3.35 + .56 * j
            E = K.empty("pge", (0, 0, 0))
            hb((IVOR(), K.pbr("w_iv2", (.68, .54, .30), .7, bump=.1, bscale=8))[(i + j) % 2], E, (0, 0, 0), (.345, .275, .004), bevel=0)
            for cx, cy, s in ct:
                q = [(s * (1 + .18 * math.sin(3 * a + cx) + .10 * math.sin(7 * a)) * math.cos(a) * 1.2 + cx, s * (1 + .18 * math.sin(3 * a + cx) + .10 * math.sin(7 * a)) * math.sin(a) + cy) for a in np.linspace(0, 2 * PI, 90)]
                sg = []
                for px, py in q + [(99, 99)]:
                    if abs(px - x) < .345 and abs(py - y) < .275:
                        sg.append((px - x, py - y, .010))
                    else:
                        if len(sg) > 2:
                            K.tube("cst", sg, .012, S0.TOM(), E)
                        sg = []
            PG.append((E, x, y, r.random(), r.random(), r.random()))
    TR = [(ball(LUM(1.8), None, (0, 0, -9), .035), i) for i in range(34)]
    b = insp()
    ND = K.empty("ndl", (.10, 4.7, .05))
    for q, m_ in ((1, S0.TOM()), (-1, IVOR())):
        K.mesh("ndl", [(-.11, 0, 0), (.11, 0, 0), (0, q * .95, 0)], [(0, 1, 2)], m_, ND).modifiers.new("s", "SOLIDIFY").thickness = .02
    li = K.light("AREA", (.1, 4.8, .3), 0, (.75, 1., .5), 2.5, tgt=(.1, 4.8, 3))
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        for E, x, y, p, q, h in PG:
            f = seg(u, .02 + .10 * p, .48 + .12 * q)
            k = ease(f)
            z0 = 3.4 * math.sin(PI * min(1, f * 1.0)) * (.5 + .6 * h)
            E.location = (lerp(.1 + .3 * (p - .5), x, k) + .5 * math.sin(6 * f + 9 * h) * (1 - f), lerp(4.3, y, k) + .3 * math.cos(5 * f + 9 * p) * (1 - f), .012 + max(0, z0))
            g = (1 - k)
            E.rotation_euler = (7 * g * (p - .3), 6 * g * (q - .5), 5 * g * (h - .5))
        for o, i in TR:
            q = i / 33
            on = seg(u, .62 + .22 * q, .66 + .22 * q)
            o.location = (-2.3 + 4.5 * q + .12 * math.sin(9 * q), 4.95 + .75 * math.sin(5.2 * q + .4), .045)
            o.scale = (.045 * on * (.8 + .2 * math.sin(4 * t + i)) + .0001,) * 3
        li.data.energy = 26 * seg(u, .62, .86)
        sp = ease(seg(u, .50, .62))
        ang = (1 - ease(seg(u, .50, .95))) * 9 + .35 + .10 * math.sin(5 * t)
        ND.rotation_euler, ND.scale = (0, 0, ang), (max(.001, sp),) * 3
        th = seg(u, .0, .10) * (1 - seg(u, .20, .35))
        bu(T, t, lt, b, .10, 4.7, lerp(0, ((ang + PI) % (2 * PI) - PI), sp) * .35, z=.05 * sp, look=(0, lerp(.9, -.6, seg(u, .3, .5))), wide=1.4, brow=1.0, tilt=.08 * math.sin(4 * t), nod=.12 * sp - .08 * th, arms=(lerp(2.0, 2.95, th), lerp(2.0, 2.95, th)), blink=lt - 2.4)
        k = ease(seg(u, .25, .95))
        dolly(k, (.35, -.05, 1.15), (-.15, .55, 4.4), (.05, 4.6, 1.15), (.05, 5.0, .15), lerp(26, 24, k), (.05, -.06))
        return {}
    return anim
