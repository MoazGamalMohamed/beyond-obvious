"""FILM 54, scene 7: who ate the door?

Lines: 0 Z somebody is eating the door of the shop! | 1 B it is a beaver, he says: this is my tail! | 2 Z let us see! the beaver's tail has scales, no hair! | 3 B and this tail has hair, like a carpet! | 4 Z and he keeps fat in it for hard days! | 5 B a fridge in the tail?! I want one! | 6 Z and with it he steers in the water, like a boat! | 7 B sorry, mister beaver, this is not your tail! | 8 Z but he ate the door, so all the neighbours came in!"""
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
SOURCES = [(3, 3, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "EarthSky")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_gnaw)), dict(t0=w(1) - .3, f=live(s_mister)), dict(t0=w(2) - .3, f=live(s_slate)), dict(t0=w(3) - .3, f=live(s_carpet)),
            dict(t0=w(4) - .3, f=live(s_larder)), dict(t0=w(5) - .3, f=live(s_icebox)), dict(t0=w(6) - .3, f=live(s_rudder)), dict(t0=w(7) - .3, f=live(s_sorry)),
            dict(t0=w(8) - .3, f=live(s_neigh))]


def _chips(n=30, seed=1):
    r = random.Random(seed)
    m = K.pbr("h_chp", (.62, .40, .17), .9, bump=.6, bscale=20)
    return [(hb(m, None, (0, 0, -30), (r.uniform(.02, .045), .008, r.uniform(.012, .025)), bevel=.003), r.uniform(-1, 1), r.uniform(.4, 1.3), r.random(), r.uniform(-9, 9)) for _ in range(n)]


def _fly(CH, t, c, on, k=1.):
    for o, x, v, p, w in CH:
        q = (1.5 * t + p) % 1
        o.location = Vector(c) + Vector((.75 * x * q * k, -.9 * q * v, 1.1 * v * q - 1.9 * q * q)) if on else (0, 0, -30)
        o.rotation_euler = (w * q, .7 * w * q, x)


def s_gnaw(S, T):
    """From inside: the closed door; a saw of orange teeth comes through the wood, a chip flies, then a line runs round like a stitch; crack: a round hole, in it two eyes and two teeth, a grin; the door's knob drops down and rolls to Ziad's foot."""
    P.air("shop54", 1.7)
    shop(1, 8.6, 71)
    DO = K.empty("dor", (.0, 7.6, 0))
    for q in (-1, 1):
        hb(O.WOOD(1), DO, (q * 1.12, 0, 1.55), (.10, .30, 1.6), bevel=.02)
    hb(O.WOOD(1), DO, (0, 0, 3.15), (1.26, .32, .12), bevel=.02)
    hb(glow("h_dor", (1, .66, .28), .8), DO, (0, .25, 1.55), (1.05, .02, 1.5), bevel=0)
    n = 64
    v, f = [], []
    cx, cz, R0 = .0, 1.15, .50
    for i in range(n):
        a = 2 * PI * i / n
        c, s = math.cos(a), math.sin(a)
        k = min(1.0 / abs(c) if abs(c) > 1e-6 else 9, (1.85 if s > 0 else 1.13) / abs(s) if abs(s) > 1e-6 else 9)
        rr = R0 + .022 * (-1) ** i
        v += [(cx + rr * c, 0, cz + rr * s), (cx + k * c, 0, cz + k * s)]
        j = (i + 1) % n
        f.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    K.mesh("dop", v, f, O.WOOD(2), DO, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .09
    PL = K.mesh("plg", [(cx + (R0 + .015 * (-1) ** i) * math.cos(2 * PI * i / n), 0, cz + (R0 + .015 * (-1) ** i) * math.sin(2 * PI * i / n)) for i in range(n)], [tuple(range(n))], O.WOOD(2), DO, smooth=False)
    PL.modifiers.new("s", "SOLIDIFY").thickness = .09
    CU = [ball(INK(), DO, (cx + .50 * math.cos(PI / 2 - 2 * PI * i / 40), -.055, cz + .50 * math.sin(PI / 2 - 2 * PI * i / 40)), (.030, .012, .030)) for i in range(40)]
    bv = Beaver()
    CH = _chips(34, 7)
    KB = ball(BRAS(), None, (0, 0, 0), (.065, .065, .065))
    z = ziad()
    PF = Puff(14, (.56, .40, .20), .5, 71)
    keylight(1.3, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = seg(u, .06, .56)
        for i, o in enumerate(CU):
            o.location.y = -.055 if i / 40 < g else .2
        a = PI / 2 - 2 * PI * g
        c = Vector((.50 * math.cos(a), 7.5, cz + .50 * math.sin(a)))
        _fly(CH, t, c, .04 < u < .56)
        op = seg(u, .58, .66)
        PL.location = (0, -.15 * op - .35 * op, .06 * op)
        PL.rotation_euler = (PI / 2 * op ** 2, 0, 0)
        PF.put(seg(u, .60, .85), (0, 6.7, .35), .6)
        pk = ease(seg(u, .64, .74))
        bv.put(t, (.0, 8.0 - .35 * pk, .42), 0, 1.0, (.4 * math.sin(2.5 * t), 0), .95, lt - 3.9, .1, chew=.8 * (u > .80), nod=.05)
        if u < .57:
            bv.E.location.z = -30
        d = seg(u, .70, .78)
        rl = ease(seg(u, .78, 1.0))
        KB.location = (.78 + .15 * rl, 7.45 - .5 * min(1, d * 2) - 1.75 * rl, max(.065, 1.15 - 1.1 * d * d)) if d > 0 else (.78, 7.45, 1.15)
        sh = math.exp(-12 * max(0, u - .66)) * (u > .66)
        z.location = (1.62, 5.7, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.56, -.26, 1.34 + .03 * math.sin(5 * t), -.6, .2) if u < .72 else (-.42, -.26, 1.05, -.2, .5), 1, yaw=-.35, pitch=.02 + .22 * rl, brows=.9, lean=-.05 * sh, blink=lt - 2.6)
        dolly(ease(u), (-.55, .85, 1.35), (.25, 1.95, 1.25), (.15, 6.5, 1.35), (.15, 6.5, 1.18), lerp(22, 27, u), (-.04, .04))
        return {}
    return anim


def s_mister(S, T):
    """The beaver has climbed on the table, a builder with a pencil behind the ear; he turns round, claps his flat tail on the wood: all spools jump; he points at the animal's tail, at his own, at the animal's; Burghi translates with both hands."""
    P.air("shop54", 1.8)
    shop(0, 8.4, 72)
    h = bench(.1, 5.5, 1.55, .6, .70, 1)
    bv = Beaver()
    PC = K.empty("pnc", (.20, -.02, .10), bv.H)
    cyl(K.pbr("h_pnl", (.76, .46, .055), .5), PC, (0, 0, 0), .014, .30, (PI / 2 - .2, 0, 0), n=8)
    p = Plat()
    b, TH = burghi()
    SPS = [(spool(None, (0, 0, 0), .26, i), i) for i in range(5)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        tn = ease(seg(u, .10, .22)) * (1 - ease(seg(u, .46, .56)))
        cl = [.26, .33, .40]
        k = max(math.exp(-((u - c) / .012) ** 2) for c in cl)
        lift = max(math.exp(-((u - c + .030) / .020) ** 2) for c in cl)
        j = max([math.exp(-5 * (u - c) * 5) * abs(math.sin(9 * (u - c) * 5)) if u > c else 0 for c in cl])
        ph = math.sin(6 * t)
        a = (.52, -.34, .60 + .10 * ph) if u > .58 and ph > 0 else (.17, -.30, .42)
        b_ = (-.10, -.40, .30) if u > .58 and ph <= 0 else (-.17, -.30, .42)
        bv.put(t, (-.55, 5.60, h), PI * .92 * tn, 1.15, (.6, -.2) if u > .5 else (0, 0), .9, lt - 3.4, -.7, chew=.8 * (u > .56), tail=.75 * lift * tn, a=a, b=b_, yaw=.25 * (u > .58) - .7 * tn * .4)
        for o, i in SPS:
            o.location = (-1.30 + .62 * i + (.4 if i > 1 else 0), 5.95, h + .28 * j * (.6 + .1 * i))
            o.rotation_euler = (0, .3 * j * math.sin(9 * t + i), 0)
        p.put(t, (.95, 5.35, h + .03 * j), -.95, 1.25, (-.8, .3), 1.0, lt - 2.4, .5, tail=.7, yaw=-.1)
        w = math.sin(7 * t)
        bu(T, t, lt, b, 2.05, 5.75, -.40, z=.02, look=(-.8, .1), wide=1.2, brow=.7, tilt=.08 * math.sin(3 * t), arms=(1.6 + .45 * w, 1.6 - .45 * w), blink=lt - 2.9)
        dolly(ease(u), (-.75, 1.05, 1.45), (.55, 1.15, 1.45), (-.10, 6, 1.18), (.35, 6, 1.18), lerp(25, 26, u), (.05, -.05))
        return {}
    return anim


def s_slate(S, T):
    """Two tails under a light like jewels: Ziad drives a tiny roller over the beaver's tail: rattle, rattle, over tiles; the camera glides just over the scales, a black shining roof in the evening; a small chimney sweep of felt sits on it and eats his bread."""
    P.air("eve54", 1.9)
    dk = K.pbr("h_bvt", (.060, .048, .032), .45, coat=.7, bump=.5, bscale=14)
    dk2 = K.pbr("h_bvt2", (.095, .072, .044), .45, coat=.7, bump=.5, bscale=14)
    v0, v1, f0, f1 = [], [], [], []

    def top(x, y):
        return 1.15 * math.sqrt(max(0, 1 - (x / 3.6) ** 2)) * math.sqrt(max(.02, 1 - ((y - 6.6) / 4.6) ** 2)) - .35
    for j in range(22):
        y = 2.4 + .36 * j
        for i in range(17):
            x = -3.3 + .41 * i + .205 * (j % 2)
            if abs(x) > 3.35:
                continue
            V_, F_ = (v0, f0) if (i * 5 + j * 3) % 4 else (v1, f1)
            k = len(V_)
            z0, z1 = top(x, y) + .10, top(x, y + .5) + .02
            for a, b_, zz in ((-.20, .46, z1), (.20, .46, z1), (.20, .10, z0 - .01), (.12, .0, z0), (0, -.05, z0 + .005), (-.12, .0, z0), (-.20, .10, z0 - .01)):
                V_.append((x + a, y + b_, zz + (top(x + a, y) - top(x, y)) * .8))
            F_.append(tuple(range(k, k + 7)))
    for V_, F_, m in ((v0, f0, dk), (v1, f1, dk2)):
        K.mesh("scl", V_, F_, m, None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .045
    f = M3.grandson(.80)
    V.lathe("cyl", [(.30, .33), (.20, .335), (.19, .66), (.21, .68), (0, .68)], K.pbr("f_blk", (.030, .028, .020), .25, coat=1.), f.H, n=50)
    BR = K.empty("brd", (0, 0, 0))
    hb(K.pbr("h_brd", (.56, .32, .11), .9, bump=.5, bscale=20), BR, (0, 0, 0), (.13, .05, .07), bevel=.03)
    LD = K.empty("ldr", (-1.75, 5.2, .55))
    for q in (-1, 1):
        cyl(O.WOOD(1), LD, (q * .16, 0, .55), .022, 1.7)
    for i in range(6):
        cyl(O.WOOD(1), LD, (0, 0, -.1 + .25 * i), .016, .32, (0, PI / 2, 0), n=16)
    RL = K.empty("rol", (0, 0, 0))
    cyl(FELT(1), RL, (0, 0, .13), .13, .42, (0, PI / 2, 0), n=40)
    for q in (-1, 1):
        cyl(BRAS(), RL, (q * .22, 0, .13), .145, .02, (0, PI / 2, 0), n=40)
    K.tube("rlh", [(.25, 0, .13), (.25, .1, .35), (0, .18, .42), (0, .55, 1.0)], .018, BRAS(), RL)
    z = ziad()
    patch(-1.6, 73, y=(9, 30), amp=.6, flat=9)
    button(None, (3.8, 24, 3.6), 1.5, 1)
    keylight(1.5, (0, 5, 1.5))

    def anim(t, lt, u):
        fx, fy = -.95, 5.6
        f.R.location, f.R.rotation_euler = (fx, fy, top(fx, fy) - .16), (0, 0, .35)
        bi = abs(math.sin(4 * t))
        f.pose(t, look=(.6, .1), wide=.9, brow=.4, nod=.06 * bi, blink=lt - 2.4, a=(.10, -.36, 1.02 + .08 * bi), b=(-.24, -.30, .72))
        BR.location = Vector(f.R.location) + Vector((.18, -.32, .86 + .065 * bi))
        x = lerp(2.0, .55, u)
        y = 4.9
        rt = .018 * abs(math.sin(24 * t))
        RL.location, RL.rotation_euler = (x - .05, y, top(x, y) + .10 + rt), (.12 * math.sin(24 * t), 0, .5)
        z.location = (x + .32, y + .75, top(x + .3, y + .75) + .05)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.26 + .02 * math.sin(24 * t), -.38, 1.02, -.3, .2), 1, yaw=-.30, pitch=.16, lean=.10, brows=.6, blink=lt - 3.0)
        dolly(ease(u), (-1.65, 1.05, 1.75), (.65, 1.35, 2.15), (-.55, 6, .98), (.15, 6, 1.35), lerp(24, 22, u), (.06, -.05))
        return {}
    return anim


def s_carpet(S, T):
    """The other tail, as large as a room: a brown shaggy carpet; Burghi beats it with a carpet beater, combs a parting, lies down on it, rolls to the left and to the right, wraps himself in it: only the thimble looks out; the tail wags once."""
    P.air("shop54", 1.8)
    shop(4, 8.8, 74)
    b, TH = burghi()
    fm = [K.pbr("h_fr%d" % i, c, .95) for i, c in enumerate(((.24, .125, .048), (.32, .18, .070), (.17, .088, .036)))]
    n = 26
    r = random.Random(5)
    v = [[], [], []]
    f = [[], [], []]
    L_ = []
    for i in range(3400):
        x, y = r.uniform(-2.5, 2.5), r.uniform(3.7, 7.2)
        e = ((x) / 2.5) ** 4 + ((y - 5.45) / 1.75) ** 4
        if e > 1:
            continue
        k = i % 3
        q = len(v[k])
        a = r.uniform(0, 6.28)
        l_ = r.uniform(.13, .22)
        hx, hy = .06 * math.cos(a), .06 * math.sin(a) - .05
        z0 = .20 * (1 - e ** 2)
        w = r.uniform(.012, .020)
        v[k] += [(x - w, y, z0), (x + w, y, z0), (x + hx, y + hy, z0 + l_)]
        f[k].append((q, q + 1, q + 2))
    PV = [K.mesh("crp", v[k], f[k], fm[k], None) for k in range(3)]
    B0 = [np.array(q) for q in v]
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 16))
    c = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .5
    s = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .5
    BS = np.stack([2.5 * q * c, 5.45 + 1.75 * q * s, .20 * (1 - q ** 8) + .0 * q], -1).reshape(-1, 3)
    BO = K.mesh("crb", BS, OK.grid(60, 16), fm[2], None)
    BT = K.empty("btr", (0, 0, 0))
    K.tube("btr", [(0, 0, 0), (0, 0, .55)], .016, O.WOOD(0), BT)
    for q_ in (-1, 1):
        K.tube("btr", [(0, 0, .52), (q_ * .16, 0, .66), (q_ * .14, 0, .84), (0, 0, .90), (-q_ * .07, 0, .76), (0, 0, .52)], .014, O.WOOD(0), BT)
    PF = [Puff(10, (.50, .40, .22), .5, 74 + i) for i in range(2)]
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        be = u < .34
        hi = abs(math.sin(7 * t)) if be else 0
        ly = ease(seg(u, .36, .46))
        ro = math.sin(PI * 2 * seg(u, .48, .84))
        wr = ease(seg(u, .84, .94))
        wv = .16 * math.sin(6 * t) * seg(u, .93, .97)
        for o, g in zip(PV, B0):
            w = g.copy()
            w[:, 2] += wv * np.sin(1.2 * g[:, 0]) + .015 * np.sin(2 * t + 3 * g[:, 0])
            cr = np.clip((g[:, 0] - 1.0 + 0) / 1.5, 0, 1) * wr
            w[:, 2] += 1.35 * np.sin(cr * PI * .8)
            w[:, 0] -= 1.55 * cr ** 1.3
            A.put(o, w)
        w = BS.copy()
        w[:, 2] += wv * np.sin(1.2 * BS[:, 0])
        cr = np.clip((BS[:, 0] - 1.0) / 1.5, 0, 1) * wr
        w[:, 2] += 1.35 * np.sin(cr * PI * .8)
        w[:, 0] -= 1.55 * cr ** 1.3
        A.put(BO, w)
        bu(T, t, lt, b, -.45 + .35 * ro, 5.35, .10 * (1 - ly), z=.22 + .04 * hi + .20 * ly, look=(.3, -.5) if ly < .5 else (0, .2), wide=1.2, brow=.8, tilt=0, nod=.10 * (1 - ly), arms=(1.4 + .8 * ly, 1.75 + .75 * hi), blink=.05 if .60 < u < .74 else lt - 2.0)
        b.rotation_euler.y = -1.35 * ly + .75 * ro * ly
        b.location.x += .75 * ly
        BT.location = (.12, 4.95, 1.05 + .30 * hi) if ly < .1 else (1.75, 4.1, .30)
        BT.rotation_euler = (.9 - 1.2 * hi, .5, 0) if ly < .1 else (0, PI / 2, .5)
        for i, p in enumerate(PF):
            p.put((2.2 * t + .5 * i) % 1 if be else 1, (.55, 4.9, .45), .32)
        dolly(ease(u), (-.75, .75, 1.75), (.45, .95, 1.55), (-.10, 6, .95), (.15, 6, .92), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_larder(S, T):
    """The tail as a cutaway: a pantry under the fur with shelves of golden butter, jars, cheeses in cloth; outside snow of cotton falls, the hill turns grey; the animal, thinner every second, takes a slice from his own tail; the shelf gets empty, the sun comes back."""
    P.air("day54", 1.6)
    h = patch(-.05, 75, amp=.45, flat=10, cols=(4, 2, 6, 4, 5, 3))
    E = K.empty("lrd", (.55, 6.4, 0))
    n, m = 70, 10
    fu = FUR()
    a, q = np.meshgrid(np.linspace(0, PI, n), np.linspace(0, 1, m))
    K.mesh("lrd", np.stack([2.35 * np.cos(a), -.55 + 1.6 * q, 2.55 * np.sin(a) ** .8], -1).reshape(-1, 3), OK.grid(n, m), fu, E).modifiers.new("s", "SOLIDIFY").thickness = .18
    K.tube("lrr", [(2.35 * math.cos(b_), -.58, 2.55 * math.sin(b_) ** .8) for b_ in np.linspace(0.001, PI - .001, 40)], .15, fu, E)
    hb(FELT(1), E, (0, 1.0, 1.2), (2.3, .04, 1.25), bevel=0)
    fa = K.pbr("h_but", (.86, .60, .17), .45, coat=.5, sss=.15)
    IT = []
    for j, z_ in enumerate((.10, .85, 1.60)):
        w = (2.15, 1.95, 1.45)[j]
        hb(O.WOOD(1), E, (0, .35, z_), (w, .45, .035), bevel=.01)
        k = int(2 * w / .52)
        for i in range(k):
            x = -w + .30 + .52 * i
            e = K.empty("btr", (x, .20, z_ + .04), E)
            if (i + j) % 3 == 0:
                hb(fa, e, (0, 0, .13), (.19, .14, .13), bevel=.03)
            elif (i + j) % 3 == 1:
                V.lathe("jar", [(0, 0), (.15, 0), (.17, .04), (.17, .28), (.12, .34), (.12, .38), (0, .38)], fa, e, n=40)
                cyl(FELT(0), e, (0, 0, .40), .13, .05)
            else:
                ball(fa, e, (0, 0, .15), (.19, .16, .15))
                ring(FELT(6), e, (0, 0, .15), .185, .018)
            IT.append(e)
    SN = []
    r = random.Random(7)
    ct = K.pbr("h_cot", (.78, .74, .62), .98, bump=1.2, bscale=30)
    for i in range(70):
        SN.append((ball(ct, None, (0, 0, -30), (.035,) * 3), r.uniform(-5, 5), r.uniform(3, 9), r.random(), r.uniform(.8, 1.4)))
    p = Plat()
    z = ziad()
    SU = button(None, (-5.4, 24, 3), 1.4, 1)
    FK = M3.fork(None, .55)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        wi = seg(u, .16, .24) * (1 - seg(u, .72, .80))
        N_ = len(IT)
        gone = int(N_ * .9 * seg(u, .22, .74))
        for i, e in enumerate(IT):
            k = N_ - 1 - i
            e.scale = (1, 1, 1) if k > gone else (1 - .999 * seg(u, .22 + .52 * k / N_ / .9 * .9, .26 + .52 * k / N_),) * 3
        for o, x, y, ph, v_ in SN:
            q = (.28 * v_ * t + ph) % 1
            o.location = (x + .3 * math.sin(3 * t + 9 * ph), y, 5.2 - 5.2 * q) if ph < wi else (0, 0, -30)
        SU.location.z = lerp(5.2, 1.0, ease(wi))
        th = 1 - .32 * seg(u, .22, .74)
        bi = abs(math.sin(5 * t)) * wi
        p.put(t, (-1.35, 5.0, .02), .75, 1.35, (.8, .3) if wi > .5 else (0, .2), .8, lt - 2.6, .2 + .5 * wi, open=.8 * bi, nod=-.05, tail=.1, cheek=.4 * bi)
        p.E.scale = (1.35 * th, 1.35, 1.35 * (1 - .5 * (1 - th)))
        FK.location, FK.rotation_euler = (-.72 - .10 * bi, 4.55, .55 + .10 * bi), (0, -.8 + .3 * bi, 0)
        z.location = (2.75, 5.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.50, -.30, 1.30 + .04 * math.sin(3 * t), -.7, .2), 1, yaw=-.45, pitch=.02, brows=.7, blink=lt - 2.9)
        dolly(ease(u), (-.85, .65, 1.55), (.75, .75, 1.55), (.05, 6, 1.35), (.35, 6, 1.32), lerp(20, 22, u), (.05, -.05))
        return {}
    return anim


def s_icebox(S, T):
    """Burghi has buckled on a tail of his own: a small mint fridge on wheels, tied to his back with the tape; proudly he drives his rounds; on the bend it tips, the door opens: a cake, a fish, three eggs, a lemon fly past him; he catches the cake with his mouth."""
    P.air("shop54", 1.8)
    shop(3, 8.6, 76)
    b, TH = burghi()
    F_ = K.empty("frg", (0, 0, 0))
    mt = K.pbr("h_mnt", (.16, .40, .24), .25, coat=1.)
    hb(mt, F_, (0, 0, .55), (.32, .28, .45), bevel=.10)
    for q in (-1, 1):
        for y in (-.18, .18):
            button(F_, (q * .30, y, .10), .10, 1, (0, PI / 2, 0))
    DR = K.empty("fdr", (-.32, -.29, .55), F_)
    hb(mt, DR, (.32, -.02, 0), (.31, .03, .43), bevel=.05)
    cyl(BRAS(), DR, (.56, -.07, .05), .018, .28, n=16)
    hb(IVOR(), F_, (0, -.285, .55), (.26, .01, .38), bevel=0)
    IT = []
    for i in range(6):
        e = K.empty("itm", (0, 0, 0))
        if i == 0:
            V.lathe("cak", [(0, 0), (.17, 0), (.17, .13), (.15, .15), (0, .15)], K.pbr("h_ck1", (.70, .46, .19), .8), e, n=40)
            V.lathe("cak", [(.175, .10), (.17, .16), (0, .17)], IVOR(), e, n=40)
            ball(FELT(0), e, (0, 0, .20), .035)
        elif i == 1:
            ball(FELT(2), e, (0, 0, 0), (.20, .05, .09))
            K.mesh("fin", [(.16, 0, 0), (.32, 0, .12), (.32, 0, -.12)], [(0, 1, 2)], FELT(2), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        elif i == 5:
            ball(K.pbr("h_lem", (.82, .60, .055), .4, coat=.4), e, (0, 0, 0), (.11, .08, .08))
        else:
            ball(IVOR(), e, (0, 0, 0), (.065, .065, .085))
        IT.append((e, i))
    TP = K.tube("tpe", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3)], .022, THR(1), None)
    keylight(1.4, (0, 1.6, 1.8))

    def at(k):
        a = lerp(1.15 * PI, -.42 * PI, k)
        return Vector((1.55 * math.cos(a), 5.75 + .85 * math.sin(a), 0)), a

    def anim(t, lt, u):
        k = ease(seg(u, .0, .74)) * .5 + .5 * seg(u, 0, .74)
        c, a = at(k)
        d = Vector((math.sin(a), -.55 * math.cos(a), 0))
        hd = math.atan2(d.x, -d.y)
        st = seg(u, .74, .80)
        rt = lerp(hd, .25, ease(st))
        bu(T, t, lt, b, c.x, c.y, rt, z=.02 + .02 * abs(math.sin(13 * t)) * (st == 0), look=(0, .1) if u < .72 else (.5, .4), wide=1.0 + .5 * (u > .7), brow=.7, nod=-.08, tilt=.06 * math.sin(6 * t) - .10 * (u > .6) * (st < 1), arms=(1.5, 1.5) if u < .78 else (2.2, 2.2), blink=lt - 2.0)
        c2, _ = at(max(0, k - .16))
        tp = ease(seg(u, .60, .70)) * (1 - ease(seg(u, .90, .97)))
        F_.location = (c2.x, c2.y + .1, .28 * math.sin(.5 * tp))
        F_.rotation_euler = (0, .55 * tp * (1 if c2.x > 0 else 1), rt * .4)
        DR.rotation_euler = (0, 0, -2.0 * ease(seg(u, .64, .70)))
        p0 = Vector((c.x, c.y, .75))
        p1 = Vector((c2.x, c2.y, .62))
        A.pts(TP, [p0, p0.lerp(p1, .33) + Vector((0, 0, -.10)), p0.lerp(p1, .66) + Vector((0, 0, -.12)), p1])
        for e, i in IT:
            q = seg(u, .66 + .012 * i, .82 + .012 * i)
            s = p1 + Vector((0, -.35, .1))
            if i == 0:
                g = Vector((c.x + .02, c.y - .42, 1.30))
                v_ = s.lerp(g, q) + Vector((0, -.1, .85 * math.sin(PI * q)))
            else:
                g = s + Vector(((-1.3, 1.0, .5, -.6, 1.5)[i - 1], -.9 + .1 * i, 0))
                v_ = s.lerp(g, q) + Vector((0, 0, 1.1 * math.sin(PI * min(1, q * .85 + .0))))
                v_.z = max(.08, v_.z - .62 * q)
            e.location = v_ if q > 0 else (0, 0, -30)
            e.rotation_euler = (0, (5 + i) * q * (i > 0), 0)
        dolly(ease(u), (-.65, .55, 1.55), (.55, .85, 1.45), (-.05, 6, 1.12), (.15, 6, 1.18), lerp(21, 24, u), (.05, -.05))
        return {}
    return anim


def s_rudder(S, T):
    """On the river of threads: the animal as a small ship; Ziad rides on his back in a paper boat hat, at the tail like at a helm: tail left, he curves left, round a spool like a buoy; tail right, round the next; a bow wave of cord on both sides."""
    P.air("day54", 1.9)
    h = patch(-.35, 77, y=(9.5, 28), amp=.55, flat=11)
    n, m = 90, 44
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(.6, 10, m))
    WT = K.mesh("wtr", np.stack([X, Y, 0 * X], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("h_wt2", (.050, .20, .155), .22, coat=.8, bump=.8, bscale=30), None)
    TL = [K.tube("wtl", [(0, 0, .1 * i) for i in range(40)], .030, THR((6, 2, 4, 2, 6)[j % 5]), None) for j in range(13)]
    BY = [(spool(None, (0, 0, 0), .80, i), x, y) for i, (x, y) in enumerate(((-1.35, 5.6), (1.25, 6.6)))]
    p = Plat()
    z = ziad(hat=False)
    HT = K.empty("pht", (0, 0, 0))
    K.mesh("pht", [(-.30, 0, .06), (.30, 0, .06), (0, 0, .34), (0, -.17, .0), (0, .17, .0)], [(0, 3, 2), (3, 1, 2), (1, 4, 2), (4, 0, 2)], PAPER(), HT, smooth=False)
    WK = [K.tube("wke", [(0, 0, .1 * i) for i in range(8)], .045, THR(4), None, [1.3, 1.2, 1.1, 1, .8, .6, .4, .2]) for _ in range(2)]
    keylight(1.4, (0, 1.6, 1.8))
    xs = np.linspace(-9, 9, 40)

    def wz(x, y, t):
        return .06 * np.sin(1.4 * x + 2 * t + y) + .035 * np.sin(2.6 * y - 1.6 * t + x)

    def at(k):
        return Vector((lerp(-2.7, 2.6, k), 5.75 - 1.05 * math.sin(2 * PI * k * .98), 0))

    def anim(t, lt, u):
        A.put(WT, np.stack([X, Y, wz(X, Y, t) - .03], -1).reshape(-1, 3))
        for j, o in enumerate(TL):
            y = 2.0 + .62 * j + .12 * np.sin(.9 * xs + j + .8 * t)
            A.pts(o, [Vector((a, b_, c_)) for a, b_, c_ in zip(xs, y, wz(xs, y, t) + .0)])
        for o, x, y in BY:
            o.location, o.rotation_euler = (x, y, -.16 + float(wz(x, y, t))), (.08 * math.sin(2 * t + x), .10 * math.sin(1.7 * t), 0)
        k = .04 + .92 * u
        c, c2, c0 = at(k), at(k + .02), at(k - .02)
        d = c2 - c0
        hd = math.atan2(d.x, -d.y)
        cv = (at(k + .04) - 2 * c + at(k - .04)).y * 40
        zz = float(wz(c.x, c.y, t))
        p.put(t, (c.x, c.y, -.02 + zz), hd, 2.0, (0, .1), .9, lt - 2.4, .4, swim=1.2, tail=0, roll=-.12 * max(-1, min(1, cv)))
        p.T.rotation_euler = (.05, 0, .85 * max(-1, min(1, cv)))
        bk = -d.normalized()
        s_ = c + bk * .10
        z.location = (s_.x, s_.y, .52 + zz - .52)
        z.rotation_euler = (0, .14 * max(-1, min(1, cv)), .35 * hd * .3)
        w = max(-1, min(1, cv))
        zi(T, t, z, (.36, -.10, 1.05 + .05 * w, -.2, .4), (-.36, -.10, 1.05 - .05 * w, -.2, .4), 1, yaw=.4 * math.sin(hd), pitch=.05, brows=.8, blink=lt - 2.9)
        z.location.z = .42 + zz
        HT.location = z.matrix_basis @ Vector((0, .0, 1.76))
        HT.rotation_euler = z.rotation_euler
        nz = c - bk * .95
        for q, o in zip((-1, 1), WK):
            sd = Vector((-bk.y, bk.x, 0)) * q
            A.pts(o, [nz + sd * (.10 + .16 * i) + bk * (.30 * i) + Vector((0, 0, .07 + zz + .03 * math.sin(6 * t - i))) for i in range(8)])
        dolly(ease(u), (-.75, .45, 1.75), (.65, .55, 2.05), (-.45, 6, 1.12), (.45, 6, 1.05), lerp(21, 22, u), (.06, -.06))
        return {}
    return anim


def s_sorry(S, T):
    """Burghi, very solemn, hands the beaver a certificate and a comb of consolation: no; the beaver looks at the paper, at him, at the paper, eats it; then the comb; then, slowly, the corner of the table; Burghi puts a napkin round his neck."""
    P.air("shop54", 1.8)
    shop(5, 8.4, 78)
    h = bench(.55, 5.5, 1.0, .5, .74, 3)
    bv = Beaver()
    V.lathe("stl", [(0, 0), (.32, 0), (.32, .05), (.10, .10), (.08, .30), (.32, .36), (.32, .42), (0, .42)], O.WOOD(1), None, n=50).location = (-.72, 5.55, 0)
    b, TH = burghi()
    PG = K.empty("pag", (0, 0, 0))
    hb(PAPER(), PG, (0, 0, 0), (.24, .006, .17), bevel=0)
    for i in range(3):
        K.tube("pgl", [(-.16 + .08 * k, -.010, .08 - .055 * i + .006 * math.sin(4 * k + i)) for k in range(5)], .004, INK(), PG)
    ball(RED(), PG, (.15, -.010, -.09), (.035, .006, .035))
    CM = K.empty("cmb", (0, 0, 0))
    hb(BRAS(), CM, (0, 0, .03), (.14, .012, .025), bevel=.006)
    for i in range(14):
        hb(BRAS(), CM, (-.13 + .02 * i, 0, -.03), (.005, .007, .04), bevel=0)
    TC = K.empty("tcn", (-.42, 5.02, h - .03))
    hb(O.WOOD(1), TC, (0, 0, 0), (.14, .13, .06), bevel=.012)
    NP = K.mesh("npk", [(-.17, -.17, .0), (.17, -.17, .0), (0, -.24, -.24)], [(0, 1, 2)], IVOR(), bv.E, smooth=False)
    NP.modifiers.new("s", "SOLIDIFY").thickness = .012
    CH = _chips(24, 78)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        mo = Vector((-.62, 5.12, 1.10))
        g1 = ease(seg(u, .06, .18))
        e1 = seg(u, .34, .46)
        g2 = ease(seg(u, .46, .52))
        e2 = seg(u, .54, .64)
        e3 = seg(u, .70, .96)
        ch = 1.0 if .34 < u < .46 or .54 < u < .64 or u > .70 else 0
        k = 1 if u < .22 else -1 if u < .28 else 1
        bv.put(t, (-.72, 5.55, .42), .30, 1.05, (.75 * (1 if k < 0 else .3), .3 if k < 0 else -.5) if u < .34 else (.7, .2), .8, lt - 3.0, -.5 + .4 * (u > .34), chew=ch, nod=.10 + .10 * (u > .70), yaw=.45 * (u > .68), a=(.22, -.40, .62), b=(-.17, -.36, .58))
        PG.location = Vector((.45, 5.05, 1.35)).lerp(Vector((-.60, 4.98, 1.00 + .12 * e1)), g1)
        PG.rotation_euler = (-.2, .1 * math.sin(3 * t), .1)
        s = 1 - e1
        PG.scale = (1, 1, max(.02, s)) if e1 < 1 else (1e-4,) * 3
        CM.location = Vector((.45, 5.05, 1.35)).lerp(mo + Vector((.05, -.12, -.06)), g2) if u > .44 else (0, 0, -30)
        CM.scale = (max(1e-4, 1 - e2),) + (1, 1) if e2 < 1 else (1e-4,) * 3
        TC.scale = (max(.02, 1 - e3), 1, 1)
        TC.location.x = -.42 + .14 * e3
        _fly(CH, t, mo + Vector((.15 * (u > .7), 0, -.05)), ch > 0, .7)
        NP.location.z = .60 if u > .82 else -30
        bw = ease(seg(u, .02, .08)) * (1 - ease(seg(u, .20, .26)))
        nk = seg(u, .76, .82)
        bu(T, t, lt, b, .55 - .15 * nk, 6.15 if u < .7 else lerp(6.15, 6.05, nk), -.55, z=.02, look=(-.8, -.1), wide=1.0 + .4 * (u > .36), brow=.9, tilt=.04 * math.sin(3 * t), nod=.05 + .12 * bw, arms=(1.75 + .2 * nk, 1.5), blink=lt - 2.2)
        dolly(ease(u), (.35, 1.35, 1.45), (-.45, 1.45, 1.35), (.10, 6, 1.18), (-.15, 6, 1.10), lerp(28, 28, u), (-.05, .05))
        return {}
    return anim


def s_neigh(S, T):
    """Where the door was there is only the frame with teeth marks; through it comes the whole quarter: the duck, a hen, an otter, a viper over the threshold, a frog, two scholars, a carousel hare; Ziad stands with outstretched arms and is carried along backwards by the crowd."""
    P.air("shop54", 1.8)
    shop(1, 8.8, 79)
    DO = K.empty("dor", (.0, 7.9, 0))
    r = random.Random(2)
    for q in (-1, 1):
        for i in range(10):
            hb(O.WOOD(1), DO, (q * (1.35 + r.uniform(-.05, .05)), 0, .16 + .32 * i), (.12 + r.uniform(-.04, .02), .30, .165), bevel=.03)
    hb(O.WOOD(1), DO, (0, 0, 3.32), (1.55, .32, .13), bevel=.02)
    hb(glow("h_dor", (1, .66, .28), .8), DO, (0, .32, 1.6), (1.3, .02, 1.6), bevel=0)
    d, hn, ot, vi = Duck(), Hen(), Otter(), Viper()
    T2 = thimble(d.T, (0, 0, -.095), .62)
    fr, fe, sac, mo = M3.frog(None, 1.2, 1)
    F = [prof(i, .98) for i in (1, 2)]
    bv = Beaver()
    z, p = ziad(), Plat()
    CH = _chips(20, 79)
    PF = Puff(18, (.50, .40, .22), .7, 79)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = ease(seg(u, .04, .92))

        def way(x, y, dl_, sp=10., k=1.):
            q = ease(min(1, max(0, (g * 1.35 - dl_))))
            c = Vector((x * .30, 9.0, 0)).lerp(Vector((x, y, 0)), q)
            return c + Vector((0, 0, .06 * abs(math.sin(sp * t + dl_ * 20)) * (0 < q < 1))), math.atan2(x * .7, 9 - y) * (1 - q) + (-.12 * x) * q, 0 < q < 1
        c, a, w = way(-1.55, 5.0, .0)
        d.put(t, c, a, 1.3, (.4, .2), .8, lt - 2.6, -.9, jaw=.6 * abs(math.sin(10 * t)), step=10 * t if w else None)
        c, a, w = way(-2.45, 5.9, .12)
        ot.put(t, c, a, 1.35, (.6, .1), .9, lt - 1.9, .5, a=(.30, -.30, .80 + .1 * math.sin(6 * t)))
        c, a, w = way(1.75, 5.0, .08)
        hn.put(t, c, a, 1.5, (-.5, .2), .9, lt - 2.3, .6, jaw=0, flap=.6 * w)
        c, a, w = way(2.55, 5.9, .16)
        vi.put(t, (c.x, c.y, .0), a, 1.25, .9, (-.5, 0), .9, lt - 3.0, .4, tongue=1)
        c, a, w = way(.95, 4.35, .10)
        fr.location, fr.rotation_euler = c + Vector((0, 0, .30 * abs(math.sin(5 * t)) * w)), (0, 0, a)
        fe.put((-.3, .3), 1.0, lt - 2.0, .4)
        for i, f in enumerate(F):
            c, a, w = way((-1.05, 1.15)[i], 6.8, .24 + .05 * i, 9)
            f.R.location, f.R.rotation_euler = c, (0, .05 * math.sin(9 * t + i) * w, a)
            f.pose(t, look=(.3 * (-1) ** i, 0), wide=1.0, brow=.6, talk=.5 * abs(math.sin(8 * t + 2 * i)), blink=lt - 1.5 - i, a=(.34, -.36, 1.05 + .15 * math.sin(7 * t + i)), b=(-.34, -.30, .95))
        bv.put(t, (-.65, 7.45, .02), .45, 1.05, (.2, .1), .8, lt - 3.3, .3, chew=1.0, a=(.20, -.36, .60), b=(-.20, -.36, .60))
        _fly(CH, t, (-.55, 6.95, .85), 1, .6)
        PF.put(seg(u, .02, .4), (0, 7.4, .8), .8)
        zy = lerp(6.6, 4.75, ease(seg(u, .12, .75)))
        sh = .03 * math.sin(17 * t)
        z.location = (.05 + sh, zy, .03 * abs(math.sin(10 * t)))
        zi(T, t, z, (.66, -.18, 1.36 + .06 * math.sin(6 * t), .0, .3), (-.66, -.18, 1.36 - .06 * math.sin(6 * t), .0, .3), 1, yaw=.35 * math.sin(2 * t), pitch=.0, lean=-.10, brows=1.0, blink=lt - 3.4)
        p.put(t, (.10, 3.85, -.02) if u > .6 else (0, 0, -30), .15, 1.0, (0, .6), 1.2, lt - 3.6, .9, tail=.5)
        dolly(ease(u), (-.45, .85, 1.95), (.35, .25, 1.75), (.0, 6, 1.35), (.05, 6, 1.20), lerp(24, 21, u), (.05, -.05))
        return {}
    return anim
