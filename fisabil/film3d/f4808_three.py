"""FILM 48, scene 8: one, two, three.

Lines: 0 B but why does it not shine every night? | 1 Z because a single one does not light her lamp alone! | 2 B is she shy? | 3 Z no, she asks first! she sends a message in the water... I am here! | 4 B and her neighbour says... and I am here! | 5 Z and when the messages become many... she knows that she is no longer alone! | 6 B and then what? and then what?! | 7 Z one... two... three... light up! | 8 B this is the largest surprise party in the world!"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_single)), dict(t0=w(2) - .3, f=live(s_shy)), dict(t0=w(3) - .3, f=live(s_ask)),
            dict(t0=w(4) - .3, f=live(s_answer)), dict(t0=w(5) - .3, f=live(s_many)), dict(t0=w(6) - .3, f=live(s_what)), dict(t0=w(7) - .3, f=live(s_three)),
            dict(t0=w(8) - .3, f=live(s_party))]


def letter(par=None):
    """A message: a small bubble with a note folded in it. Returns its empty."""
    E = K.empty("let", (0, 0, 0), par)
    ball(GLASS(.10), E, (0, 0, 0), .105)
    hb(IVOR(), E, (0, 0, 0), (.058, .005, .040), bevel=0)
    K.tube("let", [(-.056, -.008, .038), (0, -.008, -.002), (.056, -.008, .038)], .0035, S0.TOM(), E)
    return E


def rooms(nx=5, nz=3, x0=-1.92, dx=.96, z0=.12, dz=.98, y=5.0):
    """A house front of the sea: little round rooms, each with a window seat. Returns the list of seats (x, z)."""
    hb(PETR(), None, (0, y + .55, 1.6), (6.2, .06, 2.6), bevel=0)
    Q_ = []
    for j in range(nz + 1):
        for i in range(-2, nx + 2):
            x, z_ = x0 + dx * i, z0 + dz * j
            ring((S0.TOM(), MUST(), OLIV(), BRAS())[(i + 2 * j) % 4], None, (x, y, z_ + .42), .41, .045, (PI / 2, 0, 0))
            cyl(K.pbr("w_nic%d" % ((i + j) % 2), ((.060, .042, .018), (.030, .050, .030))[(i + j) % 2], .8), None, (x, y + .46, z_ + .42), .40, .02, (PI / 2, 0, 0))
            hb(O.WOOD(1), None, (x, y + .20, z_ + .085), (.27, .22, .018), bevel=.008)
            if 0 <= i < nx and j < nz:
                Q_.append((x, z_ + .105))
    return Q_


def s_why(S, T):
    """The sea on an ordinary night is black: Burghi stands with a ringing alarm clock over the rail of the boat, looks at his calendar as long as a towel, all days crossed out; he knocks on the water with the spoon like on a door."""
    P.air("nite48", .95)
    stars(480, 81)
    Se = Milk(amp=.5)
    bt = Boat(meter=False)
    b = insp()
    sp = spoon(1.25)
    CP = K.mesh("cal", np.zeros((8 * 30, 3)), OK.grid(8, 30), IVOR(), None)
    a, f = np.meshgrid(np.linspace(-1, 1, 8), np.linspace(0, 1, 30))
    XS = [(hb(S0.TOM() if (i * 7) % 5 else MUST(), None, (0, 0, -9), (.022, .003, .022), bevel=0), i) for i in range(48)]
    keylight(1.05, (0, 2.8, 1.3))

    def pt(q, s, t, u):
        L_ = 1.65
        d = q * L_
        if d < .62:
            return (-.98 + .17 * s, 3.18 - .02 * math.sin(5 * d - 3 * t), 1.36 - d)
        return (-.98 + .17 * s, 3.18 - (d - .62) * .85, .74 - .0 * d - (d - .62) * .42 + .03 * math.sin(7 * d - 3 * t))

    def anim(t, lt, u):
        kn = (u > .55) * abs(math.sin(9 * t)) ** 3
        kk = ease(seg(u, .45, .56))
        rg = [(.95, 3.05, (t * 9 / PI + .5) % 1 * 1.6, .06 * kk, .14)] if kk > .9 else []
        Se.put(t, rg, k=.03)
        z0 = .05 + .02 * math.sin(1.5 * t)
        bt.put(t, (0, 4.0, z0), .06)
        A.put(CP, np.array([pt(q, s, t, u) for q, s in zip(f.ravel(), a.ravel())]))
        for o, i in XS:
            c, r_ = i % 4, i // 4
            q = .06 + r_ * .075
            p = pt(q, -.66 + .44 * c, t, u)
            o.location = (p[0], p[1] - .012, p[2])
            o.rotation_euler = (0, PI / 4, 0)
        bu(T, t, lt, b, .05, 3.95, lerp(-.40, .45, kk), z=z0 + .10, look=(lerp(-.7, .6, kk), lerp(-.3, -.8, kk)), wide=1.2, brow=.9, tilt=.10 * math.sin(2.2 * t), nod=.08 + .10 * kk, arms=(2.25, lerp(1.8, 1.9 + .2 * kn, kk)), blink=lt - 1.9)
        sp.location = (lerp(.62, .95, kk), lerp(3.55, 3.10, kk), lerp(.75, .20 + .24 * (1 - kn), kk))
        sp.rotation_euler = (.35 * kk, -.45 * kk, 0)
        dolly(u, (-1.5, .4, 1.55), (.55, -.15, 1.05), (-.35, 3.8, .92), (.15, 3.8, .88), 26, (-.05, .05))
        return {}
    return anim


def s_single(S, T):
    """One rod floats all alone in an endless dark blue green, a tiny lamp cord in her hand; pulls half, stops, looks round, there is nobody; the camera goes away from her and away: a grain in nothing."""
    P.air("deep48", .70)
    M_ = Bac()
    CO_ = K.tube("crd", [(0, 0, 0)] * 8, .009, BRAS(), None)
    KB = ball(S0.TOM(), None, (0, 0, 0), .030)
    SK = specks(170, .012, .55, seed=12)
    RY = []
    for i in range(5):
        o = V.lathe("ray", [(.10, 0), (.65, -6.5)], K.pbr("w_ray", (.55, .85, .45), 1., emit=(.5, .9, .4), es=.05, alpha=.05), None, n=40)
        o.location = (-3 + 1.5 * i, 8 + .6 * (i % 2), 6.6)
        RY.append(o)
    z = Y0.ziad()
    keylight(.85, (0, 2.8, 1.5))
    K.light("SPOT", (.5, 1.5, 5.0), 160, (.80, 1., .55), .3, tgt=(.35, 4, 1.4))

    def anim(t, lt, u):
        pl = .10 * math.sin(PI * seg(u, .16, .40))
        lk = math.sin(7 * (u - .42) * PI) if .42 < u < .85 else 0
        p = Vector((.75 + .05 * math.sin(.9 * t), 3.9, 1.28 + .07 * math.sin(1.2 * t)))
        M_.put(t, tuple(p), 1.05, (0, .12 * math.sin(1.1 * t), 0), .10 * (.16 < u < .40), (.9 * lk, .1), 1.2, .1 + .3 * pl, .9)
        A.pts(CO_, [(p.x + .17 + .02 * math.sin(3 * q + t), p.y - .02, p.z + .62 - pl - (.42) * q) for q in np.linspace(0, 1, 8)])
        KB.location = (p.x + .17 + .02 * math.sin(3 + t), p.y - .02, p.z + .19 - pl)
        for i, o in enumerate(RY):
            o.rotation_euler = (.05, .12 * math.sin(.4 * t + i), 0)
        for i, (o, a, q, h) in enumerate(SK):
            o.location = (9 * (a - .5) + .15 * math.sin(.4 * t + i), 2.6 + 11 * q, 5.5 * h - 1.2 + .15 * math.sin(.5 * t + 2 * i))
        z.location = (-.62, 4.2, .05 + .05 * math.sin(.9 * t))
        zi(T, t, z, (lerp(.34, .52, ease(seg(u, .05, .2))), -.24, 1.16, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, pitch=.06, brows=.8, blink=lt - 2.5)
        k = ease(seg(u, .30, 1))
        dolly(k, (.55, 1.05, 1.35), (-.45, -3.2, 2.2), (.35, 4, 1.32), (.15, 4.6, 1.30), lerp(27, 24, k), (.04, -.06))
        return {}
    return anim


def s_shy(S, T):
    """A garden party for one: the rod hides behind a sea weed; Burghi comes from the other side with a bunch of flowers, politely takes off his cap; she draws the weed closed like a curtain, one eye looks out."""
    P.air("deep48", 1.25)
    ground((.10, .13, .055), (.055, .11, .050), amp=.10, seed=8)
    WD = []
    for i in range(9):
        o = K.mesh("wed", np.zeros((5 * 26, 3)), OK.grid(5, 26), (OLIV(), GREEN(0), GREEN(1))[i % 3], None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .015
        WD.append((o, .62 + .11 * i + (.0 if i % 2 else .03), 4.15 - .10 * (i % 3), 1.5 + .35 * ((i * 7) % 5) / 4))
    BG = []
    for i in range(14):
        o = K.mesh("wed", np.zeros((5 * 26, 3)), OK.grid(5, 26), (OLIV(), GREEN(0))[i % 2], None)
        BG.append((o, -4.6 + .72 * i, 7.0 + .5 * (i % 3), 2.4 + .5 * (i % 4)))
    a, f = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(0, 1, 26))
    M_ = Bac()
    b = insp(cap=False)
    CP = K.empty("cp2", (0, 0, 0))
    V.lathe("cp2", [(.225, 0), (.232, .075), (.262, .135), (.250, .165), (.12, .195), (0, .198)], PETR(), CP, n=70)
    ring(MUST(), CP, (0, 0, .045), .231, .013)
    FL = K.empty("bou", (0, 0, 0))
    r = random.Random(4)
    K.prim("cone", "bou", IVOR(), FL, loc=(0, 0, .02), rot=(PI, 0, 0), radius1=.13, radius2=.02, depth=.30, vertices=24)
    for i in range(7):
        x, y, zz = .10 * math.cos(2.4 * i) * (i > 0), .08 * math.sin(2.4 * i) * (i > 0), .25 + .05 * r.random()
        for j in range(5):
            ball((S0.TOM(), MUST())[i % 2], FL, (x + .042 * math.cos(1.257 * j), y - .02, zz + .042 * math.sin(1.257 * j)), (.030, .012, .030))
        ball(LEATHER(), FL, (x, y - .035, zz), .020)
    BU = [ball(GLASS(.12), None, (0, 0, -9), .05) for _ in range(9)]
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        cl = ease(seg(u, .52, .66))
        for i, (o, x, y, h) in enumerate(WD):
            xx = x + (.24 * (1 if i > 4 else -1)) * (1 - cl)
            A.put(o, np.stack([xx + .085 * a * (1 - f) ** .4 + .10 * f * np.sin(1.5 * t + 3 * f + i), y + .06 * f * np.cos(1.2 * t + i) + .02 * np.sin(12 * f), h * f - .02], -1).reshape(-1, 3))
        for i, (o, x, y, h) in enumerate(BG):
            A.put(o, np.stack([x + .16 * a * (1 - f) ** .4 + .22 * f * np.sin(1.1 * t + 3 * f + i), y + .1 * f * np.cos(t + i), h * f - .1], -1).reshape(-1, 3))
        pk = ease(seg(u, .74, .84))
        M_.put(t, (1.05 - .42 * pk, 4.42 - .1 * pk, .22 + .04 * math.sin(1.6 * t)), 1.8, (0, -.30 * pk, 0), .10 + .12 * math.sin(3 * t) ** 2, (-.7, .2), .9 + .5 * pk, .0, .9)
        k = ease(seg(u, .0, .26))
        bw = math.sin(PI * seg(u, .26, .56))
        bu(T, t, lt, b, lerp(-1.5, -.62, k), 3.85, .55, z=.06, look=(.8, -.1), wide=1.15, brow=.8, tilt=.06 * math.sin(4 * t), nod=.05 + .28 * bw, arms=(2.35, 2.1), blink=lt - 1.3)
        CP.location, CP.rotation_euler = (lerp(-1.5, -.62, k) - .60, 3.75, 1.42 - .1 * bw), (.3, -.7, 0)
        FL.location, FL.rotation_euler = (lerp(-1.5, -.62, k) + .56, 3.42, 1.02 + .03 * math.sin(4 * t)), (.2, .30, 0)
        for i, o in enumerate(BU):
            e = (.28 * t + i / 9) % 1
            o.location, o.scale = (-2.2 + .6 * i + .1 * math.sin(6 * e), 4.8, .1 + 3.2 * e), (.02 + .05 * e,) * 3
        dolly(u, (-.75, -.15, .72), (.45, .30, 1.25), (.05, 4, .95), (.25, 4, .98), 26, (.05, -.05))
        return {}
    return anim


def s_ask(S, T):
    """The sea as a house with round rooms: a rod leans out, folds a note, breathes it into a bubble and lets it float: past the snoring neighbours, past a shrimp who reads the paper, up through three floors; Ziad as the postman of the water blows it on its way."""
    P.air("deep48", 1.25)
    Q_ = rooms()
    RD = [Bac() for _ in Q_]
    L_ = letter()
    TR = [ball(GLASS(.10), None, (0, 0, -9), .02) for _ in range(10)]
    z = Y0.ziad()
    PG = K.empty("pag", (0, 0, 0))
    hb(LEATHER(), PG, (0, 0, 0), (.13, .05, .10), bevel=.02)
    hb(IVOR(), PG, (.02, 0, .10), (.08, .02, .05), (0, .2, 0), bevel=0)
    keylight(1.0, (0, 2.8, 1.5))
    hero = 1

    def anim(t, lt, u):
        go = seg(u, .26, 1)
        s0 = Q_[hero]
        way = [Vector((s0[0] + .05, 4.35, s0[1] + .40)), Vector((-.35, 4.2, 1.15)), Vector((.25, 4.15, 1.75)), Vector((.05, 4.2, 2.35)), Vector((.55, 4.25, 2.95))]
        k = go * 3.999
        i = int(k)
        p = way[i].lerp(way[i + 1], k - i)
        p.x += .16 * math.sin(3 * go * PI)
        gr = ease(seg(u, .10, .26))
        L_.location, L_.scale = p, (max(.001, 1.25 * gr + .10 * math.sin(6 * t) * (gr < 1)),) * 3
        L_.rotation_euler = (.2 * math.sin(1.7 * t), .3 * math.sin(1.3 * t), 0)
        for j, (c, (x, zz)) in enumerate(zip(RD, Q_)):
            h = j == hero
            near = math.exp(-((x - p.x) ** 2 + (zz + .4 - p.z) ** 2) / .35)
            up = near > .35 and not h
            c.put(t, (x + (.10 if h else 0), 4.98 - .16 * h, zz + .13 + .02 * math.sin(2 * t + j)), 1.25 if h else 1.12, (0, (.12 * math.sin(2 * t) if h else .35 * (0 if up else 1) * (-1) ** j), 0), .10 * h, ((p.x - x) * .8, (p.z - zz - .4) * .8) if (h or up) else (0, 0), 1.1 if h else 1.2 if up else .06, .8 * (h and .08 < u < .30), .8)
        z.location = (1.45, 3.75, .20 + .05 * math.sin(1.1 * t))
        bl = seg(u, .38, .50) * (1 - seg(u, .70, .80))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.34, -.24, bl), lerp(-.28, -.42, bl), lerp(1.12, 1.44, bl), -.1, .4), 1, yaw=-.62, pitch=lerp(.0, -.16, go), brows=.8, blink=lt - 3.2)
        PG.location = Vector(z.location) + Vector((.22, -.18, .82))
        for j, o in enumerate(TR):
            e = (.9 * t + j / 10) % 1
            o.location = (p.x + .10 * math.sin(7 * j), 4.2, p.z - .15 - .45 * e) if gr >= 1 else (0, 0, -9)
            o.scale = (.022 * (1 - e) + .002,) * 3
        dolly(ease(u), (-.95, 1.15, .85), (.45, -.65, 1.75), (-.85, 4.6, .72), (.15, 4.6, 1.55), lerp(26, 23, u), (.05, -.05))
        return {}
    return anim


def s_answer(S, T):
    """A string telephone of shells: Burghi with a shell at each ear between two windows; from the left a bubble comes in, from the right a second one; he plays the neighbour herself: head scarf, he leans out of a window and calls back with his whole mouth."""
    P.air("deep48", 1.3)
    Q_ = rooms(5, 3)
    b = insp(cap=False, bag=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("scf", [(.30, -.10), (.315, .02), (.29, .16), (.20, .27), (.0, .31)], S0.TOM(), H_, n=70).location = (0, .06, .02)
    for i in range(16):
        ball(MUST(), H_, (.30 * math.cos(2.4 * i) * (.4 + .5 * ((i * 5) % 7) / 7), -.02 + .20 * math.sin(2.4 * i) * .4, .20 + .08 * ((i * 3) % 4) / 4), (.022, .022, .012))
    hb(O.WOOD(0), None, (.0, 3.95, .52), (.78, .06, .05), bevel=.02)
    for q in (-1, 1):
        hb(OLIV(), None, (q * 1.12, 4.0, 1.18), (.30, .03, .68), (0, 0, q * .5), bevel=.02)
        for j in range(7):
            hb(PETR(), None, (q * 1.12, 3.955, .72 + .15 * j), (.22, .012, .018), (0, 0, q * .5), bevel=0)
    for i in range(6):
        ball(OLIV(), None, (-.60 + .24 * i, 3.86, .58), (.09, .06, .07))
        ball((MUST(), S0.TOM())[i % 2], None, (-.60 + .24 * i, 3.82, .68), (.045, .03, .045))
    RD = [Bac() for _ in range(8)]
    ID = [0, 1, 3, 4, 5, 9, 10, 14]
    LT = [letter() for _ in range(5)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        cu = seg(u, .30, .40) * (1 - seg(u, .80, .92))
        bu(T, t, lt, b, .0, 4.20, .12 * math.sin(2.5 * t), z=.02, look=(.5 * math.sin(2.5 * t), .15), wide=1.3, brow=1.0, tilt=.12 * math.sin(3.4 * t), nod=-.05 * cu, arms=(lerp(1.9, 2.5, cu), lerp(1.9, 2.5, cu)), blink=lt - 1.2)
        for j, (c, i) in enumerate(zip(RD, ID)):
            x, zz = Q_[i]
            k = seg(u, .25 + .06 * j, .32 + .06 * j)
            c.put(t, (x, 4.95, zz + .13 + .08 * abs(math.sin(6 * t + j)) * k), 1.15, (0, .3 * (1 - k) * (-1) ** j + .1 * math.sin(5 * t + j) * k, 0), .08 * k, (-.5 * x, .3), .06 + 1.15 * k, .8 * k * abs(math.sin(8 * t + j)), .8)
        for j, E in enumerate(LT):
            if j == 0:
                e = seg(u, .0, .28)
                E.location, E.scale = (lerp(-2.4, -.45, e), 3.75, 1.75 + .15 * math.sin(5 * e)), ((1.3 if e < 1 else .001),) * 3
            else:
                e = (u - .36 - .11 * j) / .40
                a = (-.9, -.35, .45, .95)[j - 1]
                E.location = (.10 + 2.6 * a * e, 3.70, 1.32 + 1.5 * e) if 0 < e < 1 else (0, 0, -9)
                E.scale = (1.3 * min(1, 6 * max(0, e)) + .001,) * 3
            E.rotation_euler = (.2 * math.sin(2 * t + j), .3 * math.sin(1.7 * t + j), 0)
        dolly(u, (.85, .55, 1.05), (-.45, -.15, 1.50), (.0, 4.2, 1.15), (.0, 4.4, 1.32), lerp(27, 24, u), (-.05, .05))
        return {}
    return anim


def s_many(S, T):
    """Now the notes come like snow upwards: every window full of heads, letters by the hundred; one rod counts them on an abacus of sea snails, her eyes grow; she looks left, right: they are all there, hands (tails) on their cords; Ziad amid the snow of letters."""
    P.air("deep48", 1.25)
    Q_ = rooms(7, 3, x0=-2.88)
    RD = [Bac() for _ in Q_]
    r = random.Random(7)
    LT = [(letter(), r.random(), r.random(), r.random()) for _ in range(46)]
    z = Y0.ziad()
    keylight(1.0, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for j, (c, (x, zz)) in enumerate(zip(RD, Q_)):
            k = seg(u, .02 + .5 * ((j * 5) % 21) / 21, .12 + .5 * ((j * 5) % 21) / 21)
            al = seg(u, .72, .80)
            c.put(t, (x, 4.95 - .14 * k, zz + .10 + .10 * abs(math.sin(6 * t + j)) * k * (1 - al)), 1.0 + .15 * k, (0, .30 * (1 - k) * (-1) ** j, 0), .10 * k + .10 * al, (.8 * math.sin(5 * t + j) * (1 - al), .1 + .3 * al), .06 + 1.1 * k + .4 * al, .5 * k * abs(math.sin(9 * t + j)) * (1 - al), .7 + .5 * al)
        f = seg(u, .0, .5)
        for i, (E, p, q, h) in enumerate(LT):
            e = ((.20 + .12 * h) * t + p) % 1
            on = h < .15 + f
            E.location = (6.6 * (q - .5) + .15 * math.sin(4 * e + i), 3.1 + 1.45 * p, 3.6 * e - .2) if on else (0, 0, -9)
            E.scale = (1.0 + .3 * p,) * 3
            E.rotation_euler = (.4 * math.sin(2 * t + i), .5 * math.sin(1.7 * t + i), 0)
        z.location = (.05, 3.95, .12 + .06 * math.sin(1.1 * t))
        o_ = ease(seg(u, .25, .55))
        zi(T, t, z, (lerp(.32, .74, o_), lerp(-.28, -.10, o_), lerp(1.0, 1.34, o_), .3, .5), (lerp(-.32, -.74, o_), lerp(-.28, -.10, o_), lerp(1.0, 1.34, o_), -.3, .5), 1, yaw=.25 * math.sin(1.3 * t), pitch=-.10 * o_, brows=.7 + .4 * o_, blink=lt - 3.4)
        dolly(ease(u), (-2.7, 1.75, 1.25), (-2.9, .15, 2.35), (.25, 4.3, 1.35), (.25, 4.6, 1.30), lerp(25, 23, u), (.06, -.06))
        return {}
    return anim


def s_what(S, T):
    """Burghi cannot bear it: he hangs head down out of the top of the picture, his cap falls, he winds himself up on a spring, comes nearer to the camera with each question till only his eyes fill the picture."""
    P.air("deep48", 1.1)
    RD = swim(24, seed=9)
    WD = [(ball(GLASS(.10), None, (0, 0, -9), .1), i) for i in range(16)]
    b = insp(cap=True, bag=False)
    SPR = K.tube("spr", [(0, 0, 0)] * 90, .026, BRAS(), None)
    keylight(1.15, (0, 2.4, 1.4))

    def anim(t, lt, u):
        k = seg(u, .08, .30) * .45 + seg(u, .45, .66) * .55
        y = lerp(4.1, 1.72, ease(k))
        jx = .10 * math.sin(9 * t) * (1 - k)
        bz = .10 * math.sin(11 * t) * math.exp(-4 * ((u * 2) % 1))
        zz = lerp(.05, .02, k) + bz
        bu(T, t, lt, b, jx, y, .10 * math.sin(6 * t) * (1 - k), z=zz, look=(.3 * math.sin(8 * t) * (1 - k), 0), wide=1.5 + .5 * k, brow=1.2, tilt=.16 * math.sin(7 * t) * (1 - .6 * k), nod=.0, arms=(2.6 + .2 * math.sin(13 * t), 2.6 - .2 * math.sin(13 * t)), blink=9)
        A.pts(SPR, [(jx * (1 - q) + .10 * math.cos(2 * PI * 9 * q), lerp(y + .30, 4.9, q), .62 + zz * (1 - q) + .10 * math.sin(2 * PI * 9 * q)) for q in np.linspace(0, 1, 90)])
        for j, (c, x, yy, z_, p) in enumerate(RD):
            s_ = 1 if x > 0 else -1
            c.put(t, (s_ * (.75 + 2.4 * abs(x)), 5.2 + 1.6 * yy, 1.5 + 1.7 * z_ + .06 * math.sin(2 * t + p)), 1.2 + .5 * (yy < 0), (0, .25 * math.sin(1.5 * t + p) + .03 * math.sin(30 * t + j), 0), .16 + .06 * math.sin(6 * t + j), (-.6 * s_, .0), 1.3, .3, 1.1)
        for o, i in WD:
            e = (.4 * t + i / 16) % 1
            o.location, o.scale = (-3.6 + .48 * i + .1 * math.sin(6 * e + i), 4.6 + .2 * (i % 5), -.4 + 4 * e), (.03 + .09 * e,) * 3
        dolly(u, (.20, -.35, 1.35), (-.10, -.05, 1.38), (.0, 4, 1.22), (.0, 4, 1.34), lerp(25, 27, u), (.09, -.09))
        return {}
    return anim


def s_three(S, T):
    """Ziad conducts: one finger: a drum; two fingers; three: his arms fly up: the light runs like a wave from room to room over the whole front, the rings shine, the dark behind becomes green gold; bubbles shoot up."""
    P.air("deep48", .80)
    Q_ = rooms(9, 3, x0=-3.84)
    RD = [Bac() for _ in Q_]
    z = Y0.ziad((0, 3.75, .05))
    BT_ = K.empty("bat", (0, 0, 0))
    K.tube("bat", [(0, 0, 0), (0, 0, .42)], .011, CREAM(), BT_, [1.3, .6])
    HD = cyl(LEATHER(), None, (0, 3.75, .02), .42, .06)
    SPK = specks(90, .018, 1.8, seed=14)
    li = K.light("AREA", (0, 4.6, 1.6), 0, (.72, 1., .45), 5, tgt=(0, 2, 1.3))
    l2 = K.light("AREA", (0, 2.2, 2.2), 0, (.80, 1., .55), 3, tgt=(0, 5, 1.4))
    keylight(.95, (0, 2.8, 1.5))
    assert HD
    ks = [q["t0"] for q in T.lines[7]["words"]][:4]                      # one, two, three, light up

    def anim(t, lt, u):
        n_ = sum(t >= q - .05 for q in ks)
        go = t - ks[3]
        up = min(1, max(0, go / .22 + .3))
        bt_ = max(math.exp(-6 * max(0, t - q)) * (t >= q) for q in ks)
        for j, (c, (x, zz)) in enumerate(zip(RD, Q_)):
            d = math.hypot(x, (zz - 1.) * 1.1)
            on = min(1, max(0, (go - .16 * d) / .12))
            c.put(t, (x, 4.90, zz + .10 + (.16 * abs(math.sin(7 * t + j)) if on > .5 else .05 * bt_)), 1.12 + .12 * on, (0, .16 * math.sin(7 * t + j) * on, 0), on * (.92 + .08 * math.sin(9 * t + j)), (-.2 * x, .0), 1.2 + .3 * on, .9 * on, 1.0)
        a_ = min(1, max(0, go / .5))
        li.data.energy, l2.data.energy = 150 * a_, 30 * a_
        s_ = 1 if n_ % 2 else -1
        if go < 0:
            L_ = (.40, -.34, 1.28 - .14 * bt_, .1, .3)
            R_ = (-.36, -.34, 1.18 + .10 * bt_, -.1, .3)
        else:
            L_ = (lerp(.40, .74, up), lerp(-.34, -.06, up), lerp(1.28, 1.78, up), .3, .5)
            R_ = (lerp(-.36, -.74, up), lerp(-.34, -.06, up), lerp(1.18, 1.78, up), -.3, .5)
        zi(T, t, z, L_, R_, 1, yaw=.12 * s_ * (go < 0), pitch=-.06 - .12 * up * (go > 0), brows=.7 + .6 * (go > 0), blink=lt - 9)
        BT_.location = Vector(z.location) + Vector((L_[0] + .02, L_[1] - .03, L_[2] + .02))
        BT_.rotation_euler = (.3 - .6 * bt_, .25, 0)
        for i, (o, p, q, h) in enumerate(SPK):
            e = (go * (.5 + .4 * h) - .35 * p)
            o.location = (6 * (q - .5), 4.3 - .8 * p, .2 + 2.9 * (e % 1)) if e > 0 else (0, 0, -9)
        dolly(u, (.55, .65, 1.05), (-.25, -1.95, 1.65), (.05, 4.0, 1.32), (.0, 4.6, 1.50), lerp(27, 22, ease(u)), (-.05, .05))
        return {}
    return anim


def s_party(S, T):
    """The whole street of rooms celebrates: garlands of shells, a cake of coral as high as Burghi out of which he jumps in the middle, party horn; rods with paper hats swing on their cords; the light goes on up to the surface like a star field."""
    P.air("deep48", 1.05)
    Q_ = rooms(7, 3, x0=-2.88)
    RD = []
    for j, _ in enumerate(Q_):
        c = Bac()
        K.prim("cone", "pht", (S0.TOM(), MUST(), PETR())[j % 3], c.E, loc=(0, 0, .47), radius1=.075, radius2=.004, depth=.17, vertices=24)
        ball(IVOR(), c.E, (0, 0, .56), .020)
        RD.append(c)
    for j in range(3):
        K.tube("gar", [(-3.4 + 6.8 * q, 4.45, 1.15 + 1.0 * j - .16 * abs(math.sin(4 * PI * q))) for q in np.linspace(0, 1, 60)], .010, BRAS(), None)
        for i in range(25):
            q = (i + .5) / 25
            K.prim("cone", "gar", (S0.TOM(), MUST(), OLIV(), IVOR())[i % 4], None, loc=(-3.4 + 6.8 * q, 4.44, 1.08 + 1.0 * j - .16 * abs(math.sin(4 * PI * q))), rot=(PI, 0, 0), radius1=.07, radius2=.004, depth=.13, vertices=3)
    CK = K.empty("cke", (0, 3.75, 0))
    for r_, z0, m_ in ((.74, .0, IVOR()), (.54, .30, S0.TOM())):
        cyl(m_, CK, (0, 0, z0 + .15), r_, .30)
        for i in range(18):
            a = PI * i / 9
            ball(MUST(), CK, (r_ * math.cos(a), r_ * math.sin(a), z0 + .29), .055)
    TP = K.empty("top", (0, 0, .60), CK)
    cyl(IVOR(), TP, (0, 0, .03), .50, .06)
    for i in range(9):
        a = 2 * PI * i / 9
        cyl(MUST(), TP, (.36 * math.cos(a), .36 * math.sin(a), .15), .020, .18)
        ball(LUM(2.), TP, (.36 * math.cos(a), .36 * math.sin(a), .28), (.022, .022, .040))
    b = insp(bag=False)
    HO = K.tube("hor", [(0, 0, 0)] * 14, .028, MUST(), None)
    CF = [(hb((S0.TOM(), MUST(), OLIV(), IVOR())[i % 4], None, (0, 0, -9), (.032, .003, .020), bevel=0), random.Random(i).random(), random.Random(i + 99).random()) for i in range(70)]
    K.light("AREA", (0, 4.5, 1.6), 95, (.72, 1., .45), 5, tgt=(0, 2, 1.3))
    keylight(1.0, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for j, (c, (x, zz)) in enumerate(zip(RD, Q_)):
            c.put(t, (x + .08 * math.sin(4 * t + j), 4.88, zz + .10 + .14 * abs(math.sin(6 * t + j))), 1.12, (0, .22 * math.sin(4 * t + j), 0), .85 + .15 * math.sin(8 * t + 2 * j), (.4 * math.sin(3 * t + j), .1), 1.1, .8 * abs(math.sin(7 * t + j)), .9)
        j_ = seg(u, .14, .24)
        h = lerp(-.95, .52, ease(j_)) + .35 * math.sin(PI * seg(u, .20, .36)) + .05 * abs(math.sin(6 * t)) * (u > .36)
        bu(T, t, lt, b, 0, 3.75, .12 * math.sin(3 * t), z=h if j_ > 0 else -9, look=(.3 * math.sin(4 * t), .1), wide=1.4, brow=1.1, tilt=.14 * math.sin(6 * t), arms=(2.7 + .15 * math.sin(12 * t), 2.7 - .15 * math.sin(12 * t)), blink=lt - 2.6)
        f = seg(u, .13, .40)
        TP.location = (1.25 * f, -.2 * f, .60 + 1.7 * f - 2.2 * f * f) if f < 1 else (0, 0, -9)
        TP.rotation_euler = (0, 2.2 * f, 0)
        ho = .5 + .5 * math.sin(9 * t)
        A.pts(HO, [(0 + .02 * math.sin(3 * t), 3.75 - .28 - .55 * ho * q, h + 1.18 + .06 * math.sin(9 * q)) if j_ > .9 else (0, 0, -9 - q) for q in np.linspace(0, 1, 14)])
        for i, (o, p, q) in enumerate(CF):
            e = (u - .16) * 2.0 - .25 * p
            a = 6.28 * q
            o.location = (1.9 * math.cos(a) * min(1, 1.6 * e) * (.4 + p), 3.6 + .5 * math.sin(a), .9 + 2.6 * e * (1.5 - e)) if 0 < e < 1.5 else (0, 0, -9)
            o.rotation_euler = (5 * t + i, 4 * t, i)
        dolly(u, (.45, .15, 1.15), (-.35, -1.45, 1.75), (.0, 4.0, 1.10), (.0, 4.4, 1.42), lerp(26, 22, ease(u)), (.06, -.06))
        return {}
    return anim
