"""FILM 48, scene 7: the smallest culprit.

Lines: 0 B whole countries! the culprit must be a huge monster! | 1 Z come to the microscope... and greet the monster! | 2 B I see nothing but grains of rice that swim! | 3 Z they are bacteria... they make the light by themselves! | 4 B these?! they do not reach the button of the lamp! | 5 Z in their body there is a substance that helps them... and out comes light! | 6 B and how many are enough so that a sea shines? | 7 Z numbers that nobody imagines! | 8 B I shall need a larger bill book!"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_monster)), dict(t0=w(1) - .3, f=live(s_scope)), dict(t0=w(2) - .3, f=live(s_rice)), dict(t0=w(3) - .3, f=live(s_self)),
            dict(t0=w(4) - .3, f=live(s_button)), dict(t0=w(5) - .3, f=live(s_inside)), dict(t0=w(6) - .3, f=live(s_howmany)), dict(t0=w(7) - .3, f=live(s_dune)),
            dict(t0=w(8) - .3, f=live(s_book))]


def s_monster(S, T):
    """A shadow theatre: Burghi in front of a lamp makes a monster with his own claws; the shadow on the sail behind him grows horns, teeth, a tail, becomes larger than he likes; he turns round, sees it and hides under his cap."""
    P.air("nite48", 1.0)
    stars(200, 71)
    hb(O.WOOD(1), None, (0, 5, -.05), (6, 4, .05), bevel=0)
    K.mesh("bsl", [(-3.6, 7.0, .3), (3.9, 7.0, .3), (3.7, 7.1, 4.6), (-3.4, 7.1, 4.6)], [(0, 1, 2, 3)], K.pbr("w_bsl", (.62, .46, .20), .8, emit=(1, .72, .32), es=.34, bump=.2, bscale=5), None)
    SH = K.pbr("w_shd", (.085, .050, .018), .9)
    M_ = K.empty("mst", (.95, 6.9, .2))
    n = 70
    BD = K.mesh("mst", np.zeros((n * 2, 3)), OK.grid(n, 2), SH, M_)
    HO = [K.tube("mst", [(0, 0, 0)] * 8, .10, SH, M_, [1, .9, .7, .4, .1]) for _ in (0, 1)]
    AR = [K.tube("mst", [(0, 0, 0)] * 8, .13, SH, M_, [1, .9, .8, .8, .7]) for _ in (0, 1)]
    CL = [K.prim("cone", "mst", SH, M_, loc=(0, 0, -9), radius1=.05, radius2=.004, depth=.30, vertices=10) for _ in range(6)]
    EY = [ball(K.pbr("w_bsl", (1, 1, 1)), M_, (0, 0, -9), (.13, .01, .10)) for _ in (0, 1)]
    TH = [K.prim("cone", "mst", K.pbr("w_bsl", (1, 1, 1)), M_, loc=(0, 0, -9), rot=(PI, 0, 0), radius1=.075, radius2=.004, depth=.16, vertices=4) for _ in range(6)]
    b = insp()
    LA = K.empty("lan", (-.85, 2.95, .03))
    cyl(BRAS(), LA, (0, 0, .03), .12, .05)
    ball(glow("w_can", (1, .70, .28), 2.4), LA, (0, 0, .15), (.05, .05, .07))
    K.light("POINT", (-.85, 3.0, .35), 26, (1, .72, .36), .06)
    keylight(.55, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = lerp(.55, 1.30, ease(seg(u, .05, .72)))
        sn = ease(seg(u, .72, .80))
        sh = .03 * math.sin(9 * t)
        M_.scale = (g, 1, g * (1 + .05 * math.sin(3 * t)))
        q = np.linspace(0, 1, n)
        w = .62 * np.sin(PI * np.clip(.10 + .86 * q, 0, 1)) ** .55 * (1 - .16 * np.cos(9 * q)) + .05 * np.abs(np.sin(40 * q))
        A.put(BD, np.stack([np.concatenate([-w, w]) + sh, np.zeros(2 * n), np.concatenate([2.45 * q, 2.45 * q])], -1))
        for s_, o in zip((-1, 1), HO):
            A.pts(o, [(s_ * (.30 + .35 * k + .10 * math.sin(3 * k)) + sh, -.01, 2.20 + .75 * k * k + .1 * k) for k in np.linspace(0, 1, 8)])
        e = []
        for s_, o in zip((-1, 1), AR):
            wv = .16 * math.sin(4 * t + s_)
            pt = [(s_ * (.5 + 1.0 * k) + sh, -.01, 1.35 + .95 * k ** 1.5 + wv * k) for k in np.linspace(0, 1, 8)]
            A.pts(o, pt)
            e.append((pt[-1], s_))
        for i, o in enumerate(CL):
            p, s_ = e[i // 3]
            a = (i % 3 - 1) * .5 + s_ * .35
            o.location, o.rotation_euler = (p[0] + .16 * math.sin(a), -.01, p[2] + .16 * math.cos(a)), (0, a, 0)
        for s_, o in zip((-1, 1), EY):
            o.location = (s_ * .22 + sh, -.02, 1.98)
            o.scale = (.13, .01, .10 if (t % 2.1) > .12 else .01)
        for i, o in enumerate(TH):
            o.location = (-.30 + .12 * i + sh, -.02, 1.66 - .05 * abs(math.sin(5 * t)))
        dk = seg(u, .84, .92)
        bu(T, t, lt, b, -.85, 3.85, lerp(0, 1.5, sn) if u < .84 else lerp(1.5, .1, dk), look=(.2 * math.sin(3 * t), .1) if u < .72 else (.5 - .8 * dk, .5), wide=lerp(1.0, 1.9, sn), brow=lerp(-.7, 1.4, sn), tilt=.06 * math.sin(4 * t), nod=.10 * dk, z=-.10 * dk, arms=(lerp(2.6 + .15 * math.sin(4 * t), 2.9, dk), lerp(2.6 - .15 * math.sin(4 * t), 2.9, dk)), blink=lt - 1.6)
        dolly(u, (.55, -.75, .75), (-.35, -.35, .95), (.08, 4.9, 1.35), (.08, 4.9, 1.62), 24, (.05, -.05))
        return {}
    return anim


def s_scope(S, T):
    """The microscope is as high as a crane: brass tube, wheels, a mirror as a stage; Ziad turns the wheel at the ground with both arms and the tube comes down, floor by floor; Burghi is lifted up by the tube's eye end, hanging from the eyepiece."""
    P.air("room48", 1.1)
    room(2)
    MI = K.empty("mic", (.55, 5.2, 0))
    V.lathe("mic", [(0, 0), (1.05, 0), (1.10, .06), (1.0, .16), (.30, .22), (0, .22)], PETR(), MI, n=80)
    K.tube("mic", [(.62, .30, .15), (.98, .36, 1.0), (1.02, .36, 1.9), (.70, .30, 2.6)], .13, BRAS(), MI)
    hb(PETR(), MI, (0, 0, .78), (.62, .52, .05), bevel=.03)
    hb(K.pbr("w_sld", (.60, .80, .52), .05, alpha=.35, emit=(.6, 1, .4), es=.18, coat=1.), MI, (0, -.05, .84), (.52, .20, .012), bevel=.004)
    MR = K.empty("mir", (0, 0, .42), MI)
    cyl(CREAM(), MR, (0, 0, 0), .26, .03)
    ring(BRAS(), MR, (0, 0, 0), .265, .028, (0, 0, 0))
    TB = K.empty("tub", (0, 0, 0), MI)
    V.lathe("mic", [(.05, 0), (.10, .02), (.12, .30), (.19, .36), (.19, 1.45), (.23, 1.47), (.23, 1.56), (.14, 1.58), (.14, 1.95), (.20, 1.97), (.20, 2.05), (.10, 2.07)], BRAS(), TB, n=70)
    for z_ in (.55, 1.05, 1.35):
        ring(S0.TOM(), TB, (0, 0, z_), .195, .018, (0, 0, 0))
    WH = K.empty("whl", (-.98, -.62, .92), MI)
    ring(S0.TOM(), WH, (0, 0, 0), .34, .04, (PI / 2, 0, 0))
    for i in range(3):
        cyl(BRAS(), WH, (0, 0, 0), .018, .66, (0, PI * i / 3, 0))
    cyl(O.WOOD(0), WH, (.26, -.08, .20), .028, .14, (PI / 2, 0, 0))
    cyl(BRAS(), MI, (-.55, -.50, .92), .035, .9, (0, PI / 2, 0))
    ll = K.light("POINT", (.55, 4.8, .65), 10, (.75, 1., .5), .15)
    z = Y0.ziad((-.95, 3.78, 0))
    b = insp()
    keylight(1.15, (0, 2.8, 1.5))
    assert ll

    def anim(t, lt, u):
        g = 3.4 * t
        dn = ease(seg(u, .12, .85))
        zz = lerp(1.95, .98, dn)
        TB.location.z = zz
        WH.rotation_euler = (0, g, 0)
        MR.rotation_euler = (.5 + .1 * math.sin(t), .2 * math.sin(.8 * t), 0)
        h = Vector((.55 - .98 + .33 * math.sin(g + .9), 4.50, .92 + .33 * math.cos(g + .9))) - Vector(z.location)
        zi(T, t, z, (h.x, h.y + .06, h.z, .1, .3), (h.x - .20, h.y - .02, h.z + .05, -.1, .3), 1, yaw=.75, pitch=.0, lean=.12 + .08 * math.sin(g), brows=.7, blink=lt - 2.4)
        top = zz + 2.05
        sw = .10 * math.sin(2.6 * t)
        bu(T, t, lt, b, .55 + sw, 4.98, .15 * math.sin(2 * t), z=top - 1.30, look=(-.3, -.7), wide=1.6, brow=1.2, tilt=.5 * sw, arms=(2.95, 2.95), blink=lt - 1.4)
        dolly(u, (.95, -.65, .55), (-.35, -.95, 1.35), (.15, 5, 1.85), (.10, 5, 1.55), 22, (.07, -.05))
        return {}
    return anim


def s_rice(S, T):
    """Through the eyepiece: a round bright window, pale rods wriggle through it like rice in soup; two huge chopsticks come in and try to catch one; it slips away each time and pulls a face."""
    P.air("deep48", 1.2)
    LN = Lens(K.pbr("w_lbk", (.24, .34, .13), .8, emit=(.40, .62, .22), es=.30))
    LN.put((0, 4.6, 1.35), 1.28)
    Q_ = swim(17, seed=6)
    HR = Bac()
    CS = []
    for i in (0, 1):
        E = K.empty("csk", (0, 0, 0))
        K.tube("csk", [(0, 0, 0), (0, 0, 2.6)], .030, S0.TOM(), E, [.55, 1.3])
        for z_ in (1.7, 1.8, 1.95):
            ring(BRAS(), E, (0, 0, z_), .036, .006, (0, 0, 0))
        CS.append(E)
    keylight(1.0, (0, 2.6, 1.4))

    def anim(t, lt, u):
        for i, (bc, x, y, z_, p) in enumerate(Q_):
            g = .5 * t + p
            xx, zz = 1.02 * x + .16 * math.sin(g), 1.35 + .95 * z_ + .16 * math.cos(1.2 * g)
            r_ = math.hypot(xx, zz - 1.35)
            if r_ > 1.08:
                xx, zz = xx * 1.08 / r_, 1.35 + (zz - 1.35) * 1.08 / r_
            bc.put(t, (xx, 4.72 + .16 * y, zz), .62 + .2 * abs(y), (0, 1.2 * math.sin(.7 * g) + 3 * x, 0), .04, (.4 * math.sin(g), .2), .7)
        tr = [.30, .55, .80]
        d = min(abs(u - c) for c in tr)
        cl = ease(max(0, 1 - d / .06))
        js = sum(seg(u, c - .01, c + .05) for c in tr)
        X = [(-.25, 1.15), (.35, 1.55), (-.15, 1.75), (.45, 1.05)]
        i = min(2, int(js))
        f = js - i
        hx, hz = lerp(X[i][0], X[i + 1][0], ease(f)), lerp(X[i][1], X[i + 1][1], ease(f)) + .22 * math.sin(PI * f)
        HR.put(t, (hx, 4.15, hz - .2), 1.15, (0, .35 * math.sin(3 * t) + 2.4 * math.sin(PI * f), 0), .10 + .3 * f * (1 - f), (.5, .5), 1.3 + .5 * cl, .5 * cl, 1.1)
        k = min(2, sum(u > c + .08 for c in tr))
        tx, tz = X[k]
        cx, cz = lerp(tx + .25, tx, ease(seg(u, .05, .2))), tz + .06
        op = lerp(.26, .10, cl)
        for q, E in zip((-1, 1), CS):
            E.location = (cx + q * op, 4.05, cz + .02 * math.sin(6 * t))
            E.rotation_euler = (.42, .50 + q * .07 - .03 * cl * q, 0)
        cam((.05 * math.sin(t), -.45 + .35 * u, 1.35 + .05 * math.cos(.9 * t)), (.10, 4.6, 1.33), lerp(32, 37, u), roll=lerp(-.08, .10, u))
        return {}
    return anim


def s_self(S, T):
    """A small stage for the smallest star: a rod with a bow tie comes out before a curtain, breathes in, presses, goes red in the face of effort... and lights up all by itself; in the front row the other rods gasp; no plug, no wire: it lifts its foot to show."""
    P.air("room48", .60)
    hb(O.WOOD(1), None, (0, 5.6, .25), (3.4, 1.4, .25), bevel=.03)
    for i in range(19):
        ball(S0.TOM(), None, (-3.6 + .40 * i, 6.7, 2.1), (.22, .15, 2.4))
    for i in range(9):
        E = K.empty("shl", (-2.4 + .60 * i, 4.22, .50))
        V.lathe("shl", [(.0, 0), (.13, .02), (.17, .12), (.15, .13), (.0, .06)], BRAS(), E, n=30)
    M_ = Bac()
    TI = K.empty("tie", (0, -.125, .125), M_.E)
    for q in (-1, 1):
        K.prim("cone", "tie", S0.TOM(), TI, loc=(q * .045, 0, 0), rot=(0, -q * PI / 2, 0), radius1=.038, radius2=.010, depth=.08, vertices=16)
    ball(MUST(), TI, (0, -.008, 0), .016)
    CR = [Bac() for _ in range(7)]
    li = K.light("POINT", (0, 4.4, 1.4), 0, (.75, 1., .5), .2)
    fl = K.light("SPOT", (.6, 1.8, 4.6), 260, (1, .82, .50), .15, tgt=(0, 5.4, .8))
    SPK = specks(40, .014, 1.7, seed=5)
    keylight(.60, (0, 2.8, 1.3))

    def anim(t, lt, u):
        go = ease(seg(u, .0, .16))
        br = seg(u, .20, .34) * (1 - seg(u, .44, .48))
        pr = seg(u, .36, .46) * (1 - seg(u, .47, .50))
        on = seg(u, .46, .50)
        ft = seg(u, .70, .78) * (1 - seg(u, .90, .97))
        jt = .02 * math.sin(60 * t) * pr
        x = lerp(-2.2, 0, go) + jt
        M_.put(t, (x, 5.0, .80 + .08 * abs(math.sin(9 * t)) * (go < 1) + .25 * ft + .10 * math.sin(PI * seg(u, .46, .56))), 1.9 * (1 + .10 * br - .05 * pr), (0, .14 * math.sin(5 * t) * (go < 1) + .35 * ft, 0), on * (.92 + .08 * math.sin(7 * t)), (.0, -.2), 1.0 + .5 * on - .8 * pr, .3 + .5 * on, .5 + .6 * on - 1.6 * pr)
        li.data.energy = 60 * on
        fl.data.energy = 260 * (1 - .65 * on)
        for i, c in enumerate(CR):
            j = abs(math.sin(5 * t + i)) * on
            c.put(t, (-1.65 + .55 * i, 3.55 + .05 * (i % 2), .02 + .10 * j), 1.15, (0, .08 * math.sin(2 * t + i), PI * .0), .0, (.5 * (-(-1.65 + .55 * i)), .6), .9 + .8 * on, .8 * on)
        for i, (o, p, q, h) in enumerate(SPK):
            e = (.35 * t + p) % 1
            o.location = (2.6 * (q - .5) * (.4 + e), 4.9 - .3 * h, 1.0 + 1.6 * e) if on > .9 else (0, 0, -9)
            o.scale = (.014 * math.sin(PI * e) + .0001,) * 3
        dolly(u, (.35, .05, 1.55), (-.25, .75, 1.35), (.0, 5, 1.0), (.0, 5, 1.12), lerp(24, 29, u), (-.05, .04))
        return {}
    return anim


def s_button(S, T):
    """A wall with a light switch as high as a house: a rod jumps for it, far too low; two on each other, three, four in a swaying tower with one on its toes: a hand's breadth missing; Burghi stands by with a tape measure; the tower tips over."""
    P.air("room48", 1.1)
    hb(HONEY(), None, (0, 6.0, 2.8), (9, .08, 3.0), bevel=0)
    for i in range(24):
        hb(IVOR(), None, (-6.0 + .52 * i, 5.91, 3.4), (.10, .008, 2.2), bevel=0)
    hb(O.WOOD(1), None, (0, 5.88, .55), (9, .06, .55), bevel=.02)
    hb(O.WOOD(0), None, (0, 5.82, 1.12), (9, .09, .05), bevel=.02)
    hb(O.WOOD(0), None, (0, 3, -.05), (9, 3.2, .05), bevel=0)
    SW = K.empty("swi", (.75, 5.78, 2.85))
    hb(CREAM(), SW, (0, 0, 0), (.46, .07, .60), bevel=.06)
    hb(MUST(), SW, (0, -.10, -.02), (.20, .10, .30), (.22, 0, 0), bevel=.05)
    for z_ in (-.47, .47):
        cyl(BRAS(), SW, (0, -.075, z_), .035, .02, (PI / 2, 0, 0))
    TW = [Bac() for _ in range(5)]
    b = insp()
    TP = K.mesh("tpe", [(-.035, 0, 0), (.035, 0, 0), (.035, 0, 1), (-.035, 0, 1)], [(0, 1, 2, 3)], MUST(), None)
    TK = [hb(INK(), None, (0, 0, -9), (.018, .003, .004), bevel=0) for _ in range(20)]
    keylight(1.25, (0, 2.8, 1.5))

    def anim(t, lt, u):
        fa = seg(u, .80, .97)
        n_ = [0, .16, .30, .44, .56]
        sw = .10 * math.sin(2.7 * t) * seg(u, .3, .6) + .55 * fa ** 2
        for i, c in enumerate(TW):
            k = ease(seg(u, n_[i], n_[i] + .11))
            z_ = .03 + .43 * i
            x = .75 + sw * (i / 4) ** 1.4 * (1 + 1.6 * fa)
            if i == 0 and u < .15:
                z_ += .45 * abs(math.sin(9 * t))
            x0 = -.6 - .35 * i
            hp = math.sin(PI * k)
            zz = lerp(.03, z_, k) + .5 * hp * (0 < k < 1)
            if fa > 0:
                zz = max(.03, z_ - 2.3 * fa * fa * i / 4)
                x += .5 * fa * fa * i
            st = 1.12 if i == 4 and .67 < u < .80 else 1
            c.put(t, (lerp(x0, x, k), 5.15, zz), 1.05 * st, (0, sw * .5 + fa * 1.6 * (i > 0) + .15 * math.sin(6 * t + i) * (k < 1), 0), .05, (.1, .7), 1.2 + .5 * fa, .6 * fa, .9)
        bu(T, t, lt, b, -.85, 4.05, .35, look=(.7, .7 - .8 * fa), wide=1.1 + .5 * fa, brow=.8, tilt=.06 * math.sin(3 * t), nod=-.05, arms=(1.8, 2.3), blink=lt - 2.1)
        h = lerp(.5, 2.4, seg(u, .1, .6))
        TP.location, TP.scale = (-.18, 4.4, .05), (1, 1, h)
        for i, o in enumerate(TK):
            o.location = (-.18 + .012, 4.394, .15 + .115 * i) if .15 + .115 * i < h else (0, 0, -9)
        dolly(u, (-.15, -.95, .85), (.35, -.55, 1.25), (.05, 5, 1.45), (.10, 5, 1.62), 25, (-.05, .05))
        return {}
    return anim


def s_inside(S, T):
    """Inside a rod as in a tiny glass workshop: a round helper with a notch like a mouth takes a red grain and a mustard grain from the belt, closes, chews: pling, a green gold bubble of light; Ziad stands at the belt in an apron and puts the next grains on."""
    P.air("deep48", 1.15)
    n, m = 60, 24
    a, f = np.meshgrid(np.linspace(-1.95, 1.95, n), np.linspace(-1, 1, m))
    hb(K.pbr("w_cfl", (.11, .20, .070), .6, bump=.4, bscale=5), None, (0, 5.4, -.06), (6, 3.4, .05), bevel=0)
    SK = K.mesh("cel", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("w_cel", (.12, .24, .09), .5, bump=.35, bscale=3, emit=(.32, .58, .20), es=.06), None)
    A.put(SK, np.stack([5.2 * f, 6.0 + 4.0 * np.cos(a), 1.9 + 2.9 * np.sin(a)], -1).reshape(-1, 3))
    for i in range(5):
        q = -3.4 + 1.7 * i
        ring(OLIV(), None, (q, 6.0, 1.9), 3.3, .07, (0, PI / 2, 0))
    TW_ = [K.tube("dna", [(3.4 * q, 7.6 + .24 * math.cos(9 * q + p), 3.0 + .24 * math.sin(9 * q + p)) for q in np.linspace(-1, 1, 60)], .045, m_, None) for p, m_ in ((0, S0.TOM()), (PI, MUST()))]
    BE = K.empty("blt", (.05, 4.35, 0))
    hb(INK(), BE, (0, 0, .62), (1.55, .20, .03), bevel=.02)
    RO = [cyl(BRAS(), BE, (-1.4 + .40 * i, 0, .55), .055, .42, (PI / 2, 0, 0)) for i in range(8)]
    for x in (-1.3, 1.3):
        hb(O.WOOD(0), BE, (x, 0, .28), (.05, .15, .28), bevel=.01)
    HP = K.empty("hlp", (.95, 4.35, 1.30))
    q_, w_ = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(-PI / 2, PI / 2, 30))
    HB = K.mesh("hlp", np.zeros((60 * 30, 3)), OK.grid(60, 30), K.pbr("w_hlp", (.62, .30, .055), .4, bump=.25, bscale=6, coat=.4), HP)
    he = Eyes(HP, (-.10, -.42, .28), .95)
    GN = [(ball((S0.TOM(), MUST())[i % 2], None, (0, 0, -9), .075), i) for i in range(8)]
    BB = [ball(LUM(1.5), None, (0, 0, -9), .1) for _ in range(5)]
    li = K.light("POINT", (.95, 3.7, 1.9), 0, (.75, 1., .5), .25)
    z = Y0.ziad((-1.05, 3.72, 0))
    bw = K.empty("box", (-1.75, 4.05, .0))
    hb(O.WOOD(1), bw, (0, 0, .32), (.24, .22, .32), bevel=.02)
    for i in range(9):
        ball((S0.TOM(), MUST())[i % 2], bw, (-.14 + .14 * (i % 3), -.12 + .12 * (i // 3), .67), .075)
    keylight(1.0, (0, 2.6, 1.4))
    assert TW_

    def anim(t, lt, u):
        pr = 1.15
        ph = (lt / pr) % 1
        k = int(lt / pr)
        jaw = .55 * (seg(ph, .0, .12) * (1 - seg(ph, .40, .50))) + .10 * abs(math.sin(16 * ph)) * (.5 < ph < .8)
        for o in RO:
            o.rotation_euler = (PI / 2, -4 * t, 0)
        cut = np.maximum(0, np.cos(q_ - PI)) ** 2
        r_ = .44 * (1 + .03 * np.sin(5 * q_ + 2 * t) * np.cos(w_))
        X, Y, Z_ = r_ * np.cos(w_) * np.cos(q_), r_ * np.cos(w_) * np.sin(q_), r_ * np.sin(w_)
        op = jaw * cut * .30 * np.sign(Z_) * (1 - np.abs(np.sin(w_))) + 0
        A.put(HB, np.stack([X + .20 * cut * jaw * np.exp(-(Z_ / .16) ** 2), Y, Z_ + op], -1).reshape(-1, 3))
        fl = max(0, 1 - abs(ph - .84) / .12)
        HP.scale = (1 + .06 * fl, 1 + .06 * fl, 1 + .05 * math.sin(2 * PI * ph))
        HP.location.z = 1.18
        he.put((-.5, -.3), 1.0 - .5 * (.5 < ph < .8), blink=lt - 1.9, brow=.5 + .7 * fl)
        li.data.energy = 45 * fl
        for o, i in GN:
            d = (i // 2) - ph
            x = .50 - .62 * d + (.09 if i % 2 else -.09)
            if d < 0 and ph > .12:
                f_ = seg(ph, .12, .40)
                o.location = (lerp(.41 + (.09 if i % 2 else -.09), .72, f_), 4.10, lerp(.73, 1.18, f_)) if f_ < .98 else (0, 0, -9)
            else:
                o.location = (x, 4.35, .73) if x > -1.45 else (0, 0, -9)
        for i, o in enumerate(BB):
            j = k - 1 - i
            e = (lt - (j + .84) * pr) / 2.2
            o.location = (1.0 + .35 * math.sin(3 * e + j), 3.95, 1.45 + 1.9 * e) if j >= 0 and 0 < e < 1 else (0, 0, -9)
            o.scale = (.06 + .10 * min(1, 4 * max(0, e)) * (1 - .4 * e),) * 3
        g = .5 + .5 * math.sin(2 * PI * ph)
        zi(T, t, z, (lerp(-.35, .28, g), -.0, lerp(.92, .98, g), .1, .3), (lerp(-.40, .05, g), -.05, .98, -.1, .3), 1, yaw=lerp(.1, .75, g), pitch=.12, brows=.6 + .4 * fl, blink=lt - 2.2)
        dolly(u, (.45, -.55, 1.55), (-.35, -.15, 1.35), (.05, 4.6, 1.15), (.10, 4.6, 1.22), 25, (.05, -.05))
        return {}
    return anim


def s_howmany(S, T):
    """Burghi on the edge of the world with a dropper: one drop into the black ocean: one spark, gone; two drops: nothing; he shakes a whole pepper pot of rods; nothing; he looks into the dark sea, then into the camera, scratches his cap."""
    P.air("nite48", .95)
    stars(480, 77)
    Se = Milk(amp=.7)
    hb(STONE(), None, (-.70, 4.1, .05), (.95, .75, .22), bevel=.06)
    hb(STONE(), None, (-1.45, 4.3, .30), (.50, .55, .16), bevel=.05)
    b = insp()
    DP = K.empty("drp", (0, 0, 0))
    V.lathe("drp", [(.008, 0), (.018, .10), (.045, .14), (.045, .42), (.03, .44)], K.pbr("w_bkg", (.62, .74, .56), .08, alpha=.16, coat=.6), DP, n=40)
    V.lathe("drp", [(.05, .43), (.075, .50), (.07, .62), (0, .66)], S0.TOM(), DP, n=40)
    cyl(LUM(1.2), DP, (0, 0, .24), .030, .18)
    PP = K.empty("ppp", (0, 0, 0))
    V.lathe("ppp", [(0, 0), (.13, 0), (.10, .20), (.13, .36), (.15, .38), (.12, .50), (0, .54)], O.WOOD(1), PP, n=50)
    r = random.Random(3)
    DR = [ball(LUM(1.8), None, (0, 0, -9), .03) for _ in range(3)]
    PE = [(ball(LUM(1.8), None, (0, 0, -9), .012), r.random(), r.random(), r.random()) for _ in range(60)]
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        rg = []
        for i, o in enumerate(DR):
            c = .12 + .09 * i
            e = (u - c) / .07
            o.location = (.55, 3.62, lerp(1.0, .05, e * e)) if 0 < e < 1 else (0, 0, -9)
            q = (u - c - .07) * 6
            if 0 < q < 1.6:
                rg.append((.55, 3.62, 2.2 * q, .09 * math.exp(-1.5 * q), .16))
        Se.put(t, rg, k=.03)
        ch = ease(seg(u, .38, .44))
        sk = seg(u, .44, .48) * (1 - seg(u, .68, .72))
        en = ease(seg(u, .74, .82))
        w = math.sin(22 * t) * sk
        bu(T, t, lt, b, -.42, 3.95, lerp(.45, .0, en), z=.27, look=(lerp(.7, .0, en), lerp(-.8, .0, en)), wide=lerp(1.0, 1.4, en), brow=lerp(.4, 1.2, en), tilt=.04 * math.sin(2 * t) + .14 * en, nod=.12 * (1 - en), arms=(lerp(1.7, 2.7 + .1 * math.sin(9 * t), en), 2.15 + .15 * w), blink=lt - 2.8)
        hd = Vector((.32, 3.62, 1.10))
        DP.location, DP.rotation_euler = (.55, 3.62, 1.02) if ch < .5 else (0, 0, -9), (0, 0, 0)
        PP.location, PP.rotation_euler = hd + Vector((.02 + .05 * w, 0, .22 + .05 * w)) if ch >= .5 else (0, 0, -9), (0, 2.5 - .9 * en, 0)
        for o, p, q, h in PE:
            e = ((1.9 * t + p) % 1)
            on = .46 < u - .02 * p < .72
            o.location = (.68 + .5 * (q - .5) * (.3 + e), 3.62 + .3 * (h - .5), 1.15 - 1.12 * e * e) if on else (0, 0, -9)
        dolly(u, (.75, -.75, 1.75), (.05, .05, 1.35), (.10, 4.2, .85), (-.15, 4.0, 1.12), lerp(23, 28, u), (.05, -.05))
        return {}
    return anim


def s_dune(S, T):
    """Ziad on a dune of shining grains, he lets a handful run through his fingers; the picture opens: the dune is only the smallest, behind it others, higher and higher, mountains of grains up to the stars; down below he is only a dot in mustard."""
    P.air("nite48", 1.0)
    stars(520, 78, y=(48, 70))
    n = 130
    x, y = np.meshgrid(np.linspace(-24, 24, n), np.linspace(1.5, 48, n))
    h = .55 * np.exp(-((x + .1) / 1.9) ** 2 - ((y - 5.2) / 1.5) ** 2) - .15
    for cx, cy, s, hh in ((-5.5, 13, 4.2, 2.4), (5.5, 17, 5.2, 3.7), (-3.5, 25, 6.5, 5.6), (9.5, 31, 8., 7.4), (-13, 33, 8., 7.0), (1.5, 41, 8.5, 9.8)):
        d = np.sqrt(((x - cx) / s) ** 2 + ((y - cy) / (s * .75)) ** 2 + .02)
        h = np.maximum(h, hh * np.maximum(0, 1 - d) ** 1.05 - .15 + .05 * np.sin(2.2 * x + 1.3 * y))
    h = h + .02 * np.sin(7 * x + 3 * y)
    m = K.pbr("w_dun", (.16, .28, .10), .8, bump=1.2, bscale=60, emit=(.44, .92, .28), es=.30, col2=(.34, .44, .15), cscale=70)
    K.mesh("dun", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(n, n), m, None)
    r = random.Random(5)
    GN = []
    ms = [K.pbr("w_gr%d" % i, c, .4, emit=(.6, 1., .36), es=e) for i, (c, e) in enumerate((((.40, .52, .20), .25), ((.55, .58, .22), .6), ((.24, .40, .14), .12)))]
    for i in range(420):
        gx, gy = r.gauss(-.05, 1.1), r.uniform(2.6, 5.4)
        gz = .55 * math.exp(-((gx + .1) / 1.9) ** 2 - ((gy - 5.2) / 1.5) ** 2) - .15 + .02 * math.sin(7 * gx + 3 * gy)
        o = ball(ms[i % 3], None, (gx, gy, gz + .012), (.022, .022, .045), (r.random() * 3, r.random() * 3, 0))
        GN.append(o)
    FA = [(ball(LUM(1.3), None, (0, 0, -9), .016), r.random(), r.random()) for _ in range(46)]
    z = Y0.ziad((-.10, 4.9, .33))
    keylight(.85, (0, 2.8, 1.5))

    def anim(t, lt, u):
        L_ = (.40, -.30, 1.28 + .03 * math.sin(2 * t))
        up = ease(seg(u, .35, .60))
        zi(T, t, z, (*L_, .1, .3), (lerp(.30, -.52, up), lerp(-.36, -.05, up), lerp(1.10, 1.42, up), -.1, .5), 1, yaw=lerp(.40, -.25, up), pitch=lerp(.18, -.15, up), brows=.7 + .5 * up, blink=lt - 2.3)
        for o, p, q in FA:
            e = (1.1 * t + p) % 1
            o.location = Vector(z.location) + Vector((L_[0] + .05 + .07 * (q - .5), L_[1] - .04, L_[2] - .02 - 1.15 * e * e))
        k = ease(seg(u, .10, 1))
        dolly(k, (.15, 1.35, 1.35), (.65, -5.6, 3.1), (.10, 4.9, 1.35), (.45, 14, 3.4), lerp(27, 22, k), (.03, -.03))
        return {}
    return anim


def s_book(S, T):
    """A crane in the yard of the electric company lets a bill book as big as a barn down on its hook; Burghi directs it with two flags; it lands, the ground hops, a dust ring; the cover opens by its own weight and falls open with a gust that blows his cap straight up."""
    P.air("dawn48", 1.0)
    ground((.20, .15, .070), (.16, .13, .060), amp=.04)
    for i in range(9):
        hb((OLIV(), S0.TOM(), PETR())[i % 3], None, (-6 + 1.5 * i, 11.5, .9 + .3 * (i % 2)), (.62, .5, .9 + .3 * (i % 2)), bevel=.03)
        hb(BRAS(), None, (-6 + 1.5 * i, 10.98, 1.1), (.40, .02, .30), bevel=.01)
    for x in (-3.4, 3.9):
        for i in range(7):
            hb(MUST(), None, (x, 8.5, .35 + .75 * i), (.05, .05, .38), bevel=0)
        cyl(MUST(), None, (x, 8.5, 2.7), .06, 5.4)
    hb(MUST(), None, (.2, 8.5, 5.4), (4.2, .12, .12), bevel=.02)
    BK = K.empty("bbk", (.75, 5.2, 0))
    hb(IVOR(), BK, (0, 0, .30), (1.18, .84, .26), bevel=.01)
    for i in range(6):
        hb(LEATHER(), BK, (0, -.845, .10 + .075 * i), (1.17, .004, .005), bevel=0)
    hb(S0.TOM(), BK, (0, 0, .02), (1.25, .90, .035), bevel=.02)
    hb(S0.TOM(), BK, (1.23, 0, .30), (.035, .90, .30), bevel=.02)
    CV = K.empty("cvr", (1.23, 0, .58), BK)
    hb(S0.TOM(), CV, (-1.23, 0, 0), (1.25, .90, .035), bevel=.02)
    hb(BRAS(), CV, (-1.23, 0, .045), (.50, .30, .010), bevel=.01)
    K.mesh("blt", [(-1.18 + .10, .20, .058), (-1.18 - .16, -.04, .058), (-1.18 - .02, -.04, .058), (-1.18 - .10, -.24, .058), (-1.18 + .18, .02, .058), (-1.18 + .04, .02, .058)], [(0, 1, 2, 5), (2, 3, 4, 5)], S0.TOM(), CV)
    RO = [K.tube("rop", [(0, 0, 0), (0, 0, 1)], .022, INK(), None) for _ in range(4)]
    HK = K.tube("rop", [(0, 0, 0), (0, 0, 1)], .03, INK(), None)
    DS = [(ball(CREAM(), None, (0, 0, -9), .1), 2 * PI * i / 22) for i in range(22)]
    b = insp()
    FG = []
    for q in (-1, 1):
        E = K.empty("flg", (0, 0, 0))
        cyl(O.WOOD(1), E, (0, 0, .20), .014, .44)
        hb((MUST(), S0.TOM())[q > 0], E, (q * .13, 0, .32), (.12, .006, .09), bevel=0)
        FG.append((E, q))
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        d = seg(u, .0, .50)
        z_ = lerp(3.4, 0, d ** 1.6)
        ld = seg(u, .50, .54)
        BK.location = (.75 + .10 * math.sin(1.9 * t) * (1 - d), 5.2, z_ + .10 * math.sin(PI * ld))
        BK.rotation_euler = (0, .05 * math.sin(1.9 * t) * (1 - d), 0)
        c = BK.location
        for i, o in enumerate(RO):
            p = (c.x + (1.15 if i % 2 else -1.15), 5.2 + (.8 if i > 1 else -.8), z_ + .62)
            A.pts(o, [p, (c.x, 5.2, z_ + 1.7)] if u < .52 else [(0, 0, -9), (0, 0, -9.1)])
        hz = z_ + 1.7 if u < .52 else lerp(1.7, 4.6, seg(u, .52, .75))
        A.pts(HK, [(c.x, 5.2, hz), (c.x, 5.2, 7.5)])
        op = seg(u, .60, .86)
        ang = 2.95 * op ** 2.2
        CV.rotation_euler = (0, ang, 0)
        for o, a in DS:
            e = (u - .51) / .22
            o.location = (.75 + (1.2 + 1.3 * e) * math.cos(a), 5.2 + (.9 + 1.0 * e) * math.sin(a), .08 + .15 * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.16 * math.sin(PI * e) + .001,) * 3 if 0 < e < 1 else (.001,) * 3
        hop = .16 * math.sin(PI * seg(u, .50, .56))
        w = 5.5 * t
        mad = seg(u, .56, .62)
        gx = -1.15
        bu(T, t, lt, b, gx, 4.55, lerp(.55, .1, mad), z=hop, look=(.6, .5 - .6 * d), wide=1.1 + .5 * mad, brow=.9, tilt=.05 * math.sin(w), arms=(2.3 + .5 * math.sin(w) * (1 - mad), 2.3 - .5 * math.sin(w) * (1 - mad)), blink=lt - 1.7)
        for E, q in FG:
            E.location = (gx + q * .50, 4.30, 1.02 + hop + .16 * q * -math.sin(w) * (1 - mad))
            E.rotation_euler = (0, q * (.5 - .5 * math.sin(w) * q * (1 - mad)), 0)
        dolly(u, (.55, -1.35, .75), (-.35, -1.75, 1.75), (.0, 5, 1.55), (.0, 5, 1.05), 22, (.05, -.05))
        return {}
    return anim
