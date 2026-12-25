"""FILM 44, scene 1: where to, sir?

Lines: 0 B please, sir! where are we going? | 1 Z Burghi! do you know who got into your taxi?! | 2 B a huge passenger! he shakes like a drum! | 3 Z this is the loudest sound that history has recorded! | 4 B a sound?! does a sound pay the fare?! | 5 Z we are in 1883! and behind us is Krakatoa! | 6 B a pretty island! but why does smoke come out of it?! | 7 Z drive, Burghi! drive as fast as you can! | 8 B oh my! he has said one word... boom!"""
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
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Nautilus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_mirror)), dict(t0=w(2) - .3, f=live(s_drum)), dict(t0=w(3) - .3, f=live(s_record)),
            dict(t0=w(4) - .3, f=live(s_fare)), dict(t0=w(5) - .3, f=live(s_isle)), dict(t0=w(6) - .3, f=live(s_pretty)), dict(t0=w(7) - .3, f=live(s_drive)),
            dict(t0=w(8) - .3, f=live(s_boom))]


def s_where(S, T):
    """Morning over a green sea; the little taxi floats beside a smoking island; a shadow falls on it, it sinks to the wings: from behind, a gigantic trembling passenger has sat down; Burghi, without turning, pulls down the flag of the meter."""
    P.air("morn44", 1.25)
    sea, isl, c = Sea(), Isle((5.6, 20, -.3), 1.25), clouds()
    tr = Trip(T)
    keylight(1.2, (0, 3, 1.2))

    def anim(t, lt, u):
        c(t)
        k = ease(seg(u, .10, .30))
        d = seg(u, .28, .34) * math.exp(-5 * max(0, u - .30)) * math.sin(38 * max(0, u - .28))
        sea.put(t, [(0, 3.4, 5 * max(0, u - .28), .16 * (u > .28), .35)])
        isl.put(t, 1.)
        tr.put(t, lt, (0, 3.2, .18 - .12 * seg(u, .26, .32) + .10 * d), .16, .10 * d, 0, .10, km=0, puff=False, bm=dict(loc=(0, 1.05, .45 + 3.2 * (1 - k)), jaw=.1, look=(-.1, .1), wide=.7, brow=.8), b=dict(look=(.1, .2), wide=.8, arms=(1.25, 1.25 + .9 * seg(u, .5, .6))), zk=dict(yaw=-.9 * seg(u, .45, .6), pitch=-.1), zl=(.32, -.32, 1.06 + .3 * seg(u, .5, .7), .2, .2))
        dolly(u, (-1.5, -1.6, 1.15), (.35, -1.45, 1.65), (.2, 3.4, 1.25), (0, 3.4, 1.35), 24, (-.06, .05))
        return {}
    return anim


def s_mirror(S, T):
    """In the round driving mirror: nothing but one huge eye, and then the other; Burghi's face beside it, still friendly; Ziad behind his hand, whispering."""
    P.air("morn44", 1.2)
    sea, c = Sea(), clouds(9, 3)
    z, b = T0.ziad(), T0.burghi()
    M = K.empty("mir", (0, 0, 0))
    ring(O.BRASS(), M, (0, 0, 0), .56, .045, (PI / 2, 0, 0))
    cyl(K.pbr("t_mir", (.24, .38, .30), .5, coat=.2, emit=(.30, .42, .30), es=.35), M, (0, .03, 0), .56, .02, (PI / 2, 0, 0))
    bg = ball(K.pbr("t_bom2", (.84, .24, .045), .25, coat=.8, sss=.2), M, (0, .06, -.10), (.52, .06, .42))
    Y = Eyes(M, (0, -.03, .05), 2.4, gap=.105, brow=K.pbr("t_bbr", (.30, .065, .020), .7))
    cyl(O.BRASS(), M, (0, .05, -.95), .03, 1.0)
    keylight(1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .012 * math.sin(29 * t)
        M.location, M.rotation_euler = (.05 + q, 2.25, 1.55), (0, .05 * math.sin(1.4 * t), .1)
        bg.scale = (.52, .06, .42 + .012 * math.sin(23 * t))
        lk = -.8 if u < .35 else .8 if u < .6 else 0
        Y.put((lk, .1), 1.1, lt - 1.4, .8 * math.sin(2 * t))
        z.location = (-1.0, 2.55, .05 + .02 * math.sin(2 * t))
        zi(T, t, z, (.16, -.24, 1.50, .1, .9), (-.24, -.30, 1.10, -.1, .2), 1, yaw=.55, tilt=.10, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, 1.12, 2.6, -.35, z=.10, look=(-.3 * seg(u, .5, .7), 0), wide=lerp(.7, 1.4, seg(u, .7, .85)), brow=lerp(.4, 1.1, seg(u, .7, .85)), tilt=.04 * math.sin(3 * t), arms=(1.2, 1.2), blink=lt - 1.1)
        dolly(u, (-.75, -.55, 1.45), (.45, -.25, 1.60), (.05, 2.5, 1.32), (.05, 2.5, 1.42), 27, (-.05, .05))
        return {}
    return anim


def s_drum(S, T):
    """Burghi has turned round: nose to nose with a trembling belly as high as a house; the rings run over it; he lays a claw on it: his own arm, his head and the whole taxi begin to tremble; Ziad holds the wing."""
    P.air("morn44", 1.2)
    sea, c = Sea(), clouds(9, 5)
    bm = T0.Boom()
    b, z = T0.burghi(), T0.ziad()
    tx = Taxi(1.)
    b.parent = z.parent = tx.E
    keylight(1.25, (0, 3, 1.3))

    def anim(t, lt, u):
        c(t)
        sea.put(t, [(1.6, 3.6, (6 * lt + 1.5 * i) % 6, .07, .3) for i in range(3)])
        k = seg(u, .32, .40)
        q = .035 * k * math.sin(47 * t)
        tx.put(t, (-1.15 + q, 3.1, .22), 1.35, .02, q * .6, .10, puff=False)
        bm.put(t, (1.45, 3.7, -.05), 1.75, -.35, look=(-.7, -.4), wide=.9, brow=.9, jaw=.15, amp=1.6, blink=lt - 1.2, arms=(.1, .3))
        bu(T, t, lt, b, .10, -.42, -.35, z=.14 + q * .5, look=(.6, .5), wide=lerp(.8, 1.4, k), brow=lerp(-.3, 1., k), tilt=.8 * q, nod=-.15, arms=(1.2, 1.75), blink=lt - 1.)
        z.location, z.rotation_euler = (-.05, .55, .14), (0, 0, -1.2)
        zi(T, t, z, (.36, -.34, 1.10, .3, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.2, brows=.9, blink=lt - .8)
        dolly(u, (.9, -1.5, 1.05), (-.5, -1.55, 1.55), (.15, 3.4, 1.35), (.05, 3.4, 1.45), 23, (.06, -.05))
        return {}
    return anim


def s_record(S, T):
    """A stage of all that is loud: on a stair of ever higher drums stand a rooster, a fire bell, a steam engine's whistle; the uppermost step is so high that only the feet of the passenger can be seen; the picture tears upwards, and there he is, and bows."""
    P.air("nit44", 1.2)
    stars(150, 4)
    GR = [K.pbr("t_dr%d" % i, c, .5, coat=.4, bump=.2, bscale=12) for i, c in enumerate(((.42, .11, .035), (.50, .30, .055), (.035, .13, .10)))]
    X = (-1.75, -.80, .15)
    H_ = (.35, .70, 1.10)
    for i, (x, h) in enumerate(zip(X, H_)):
        cyl(GR[i], None, (x, 3.3, h / 2), .42, h, n=60)
        for q in (.03, h - .03):
            ring(O.BRASS(), None, (x, 3.3, q), .425, .022)
        cyl(CREAM(), None, (x, 3.3, h + .005), .40, .02, n=60)
    cyl(GR[0], None, (1.45, 3.7, 1.35), .85, 2.7, n=80)
    for q in (.04, 2.68):
        ring(O.BRASS(), None, (1.45, 3.7, q), .86, .035)
    # rooster, bell, whistle
    RO = K.empty("roo", (X[0], 3.3, H_[0]))
    ball(CREAM(), RO, (0, 0, .24), (.16, .20, .16))
    K.tube("roo", [(0, -.08, .30), (0, -.17, .46), (0, -.19, .56)], .070, CREAM(), RO, [1.3, 1., .9])
    for i in range(4):
        ball(S0.TOM(), RO, (0, -.23 + .05 * i, .635 + .012 * math.sin(i)), (.016, .030, .040))
    K.prim("cone", "roo", MUST(), RO, loc=(0, -.29, .555), rot=(PI / 2, 0, 0), radius1=.030, radius2=.003, depth=.09, vertices=14)
    for i in range(5):
        K.tube("roo", [(0, .16, .28), (.03 * (i - 2), .32, .50 + .03 * i), (.05 * (i - 2), .40, .30 + .07 * i)], .028, (S0.TOM(), PETR())[i % 2], RO, [.8, 1, .4])
    for q in (-1, 1):
        cyl(MUST(), RO, (q * .06, -.02, .05), .012, .12)
        ball(INK(), RO, (q * .058, -.215, .575), .014)
    BL = K.empty("bel", (X[1], 3.3, H_[1] + .62))
    V.lathe("bel", [(.0, 0), (.08, -.01), (.13, -.10), (.16, -.25), (.23, -.36), (.215, -.36), (.0, -.05)], O.BRASS(), BL, n=50)
    ball(IRON(), BL, (0, 0, -.35), .045)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (X[1] + q * .30, 3.3, H_[1] + .33), .022, .66)
    cyl(O.WOOD(1), None, (X[1], 3.3, H_[1] + .65), .022, .66, (0, PI / 2, 0))
    cyl(O.BRASS(), None, (X[2], 3.3, H_[2] + .22), .055, .42)
    cyl(O.BRASS(), None, (X[2], 3.3, H_[2] + .50), .105, .20)
    ball(O.BRASS(), None, (X[2], 3.3, H_[2] + .60), (.105, .105, .06))
    PF = Puffs(12)
    bm = T0.Boom()
    z = T0.ziad()
    keylight(1.25, (0, 3, 1.4))

    def anim(t, lt, u):
        a = [seg(u, .04 + .13 * i, .10 + .13 * i) for i in range(3)]
        RO.scale = (1, 1, 1 + .10 * a[0] * abs(math.sin(9 * t)))
        RO.rotation_euler = (-.12 * a[0], 0, .5)
        BL.rotation_euler = (0, .5 * a[1] * math.sin(11 * t), 0)
        PF.put(t, (X[2] + .08, 3.25, H_[2] + .45), (.5, -.1, .5), .15 * a[2])
        k = ease(seg(u, .44, .66))
        q = .02 * math.sin(41 * t) * k
        bm.put(t, (1.45 + q, 3.7, 2.72), 1.05, -.15, look=(-.4, -.6), wide=.9, brow=.7, jaw=.15 + .3 * seg(u, .8, .9), amp=1.3, blink=lt - 2.2, tilt=0)
        z.location = (-2.35 + .25, 2.35, 0)
        zi(T, t, z, (.46, -.24, 1.25 + .45 * k, .5, .4), (-.24, -.28, 1.05, -.1, .1), 1, yaw=.40, pitch=-.25 * k, brows=.8 + .3 * k, blink=lt - .8)
        dolly(ease(seg(u, .2, .8)), (-1.1, -1.5, 1.25), (.10, -2.2, 1.95), (-.45, 3.3, .98), (.0, 3.4, 2.05), 24, (.05, -.04))
        return {}
    return anim


def s_fare(S, T):
    """The passenger turns out his pockets of jelly: out come a ripple, a seashell, a whistle, nothing that jingles; Burghi holds out his claw, taps on the meter; the passenger offers him the shell; Burghi holds it to his ear, and his head rings."""
    P.air("morn44", 1.25)
    sea, c = Sea(), clouds(8, 6)
    tr = Trip(T)
    SH = K.empty("shl", (0, 0, 0))
    aa = np.linspace(0, 14, 80)
    K.tube("shl", [(.13 * math.exp(-.12 * a) * math.cos(a), .06 * a / 14, .13 * math.exp(-.12 * a) * math.sin(a)) for a in aa], .068, K.pbr("t_shl", (.70, .52, .28), .2, coat=1., col2=(.60, .26, .10), cscale=5.), SH, [math.exp(-.12 * a) for a in aa])
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        k = ease(seg(u, .30, .46))
        e = ease(seg(u, .56, .70))
        r = .07 * math.sin(33 * t) * seg(u, .72, .76)
        tr.put(t, lt, (.05, 3.0, .15), -.30, 0, 0, .08, km=0, puff=False, bm=dict(loc=(.05, 1.0, .5), s=1.15, look=(-.4, -.5), wide=.9, brow=1., jaw=.15, arms=(lerp(.2, .85, k), .2 + .25 * math.sin(7 * t) * (u < .3))),
               b=dict(look=(.5, .2), wide=lerp(1., 1.4, seg(u, .72, .78)), brow=lerp(-.6, 1., seg(u, .70, .78)), tilt=r, arms=(1.2, lerp(1.6 + .1 * math.sin(9 * t), 2.6, e))), bp=(-.36, -.16, 1.1 * (1 - e)), zk=dict(yaw=-.5))
        a = tr.x.E.matrix_basis @ Vector((-.78, .55, 1.62))
        b_ = tr.x.E.matrix_basis @ Vector((-.70, -.30, 1.22))
        SH.location = a.lerp(b_, e) if u > .28 else (0, 0, -9)
        SH.rotation_euler = (0, 2 * e + .1 * math.sin(3 * t), .5)
        dolly(u, (.95, -.95, 1.45), (-.70, -.70, 1.70), (0, 3.2, 1.35), (-.20, 3.1, 1.40), 26, (.05, -.05))
        return {}
    return anim


def s_isle(S, T):
    """The date: an old postcard as big as a sail turns over in the wind: on it the island with its three peaks, green and peaceful, a stamp with 1883; the wind carries it off and behind it stands the same island, and smokes."""
    P.air("morn44", 1.25)
    sea, isl, c = Sea(), Isle((1.9, 13.5, -.3), 1.35), clouds()
    CD = K.empty("crd", (0, 0, 0))
    n, m = 40, 24
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))
    pl = K.mesh("crd", np.zeros((n * m, 3)), OK.grid(n, m), CREAM(), CD)
    PC = K.empty("pic", (0, 0, 0), CD)
    hb(K.pbr("t_psk", (.90, .62, .26), .9), PC, (-.22, -.012, .10), (.98, .003, .60), bevel=0)
    hb(SEA44(), PC, (-.22, -.017, -.32), (.98, .003, .20), bevel=0)
    for x, h, w in ((-.72, .42, .30), (-.32, .52, .32), (.22, .85, .50)):
        K.mesh("pic", [(x - w, -.024, -.14), (x + w, -.024, -.14), (x + .05, -.024, -.14 + h), (x - .05, -.024, -.14 + h)], [(0, 1, 2, 3)], K.pbr("t_pgr", (.10, .18, .060), .9), PC, smooth=False)
    ball(K.pbr("t_psn", (.88, .30, .060), .9), PC, (-.85, -.020, .48), (.12, .003, .12))
    hb(K.pbr("t_ptm", (.44, .090, .035), .8), PC, (1.07, -.012, .52), (.20, .004, .15), bevel=0)
    U.number("1883", .165, CREAM(), PC, (1.07, -.020, .515), ext=.002)
    ring(INK(), PC, (.86, -.018, .34), .15, .008, (PI / 2, 0, 0))
    z = T0.ziad()
    keylight(1.25, (0, 2.6, 1.3))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        isl.put(t, .8 + .4 * u)
        k = seg(u, .56, .84) ** 1.6
        A.put(pl, np.stack([1.30 * X, .004 + .0 * X, .74 * Z_], -1).reshape(-1, 3))
        CD.location = (.55 + 3.6 * k, 2.6 + .5 * k, 1.42 + .03 * math.sin(2 * t) + 1.9 * k)
        CD.rotation_euler = (.05 * math.sin(3 * t) - .8 * k, .03 * math.sin(2 * t) + 1.3 * k, .10 * math.sin(1.6 * t) - .9 * k)
        z.location = (-1.28, 2.45, .10 + .03 * math.sin(2 * t))
        p = seg(u, .60, .72)
        zi(T, t, z, (.46, -.26, 1.28 + .20 * p, .4, .4), (-.24, -.30, 1.05, -.1, .1), 1, yaw=.35, brows=.8, blink=lt - .8)
        dolly(u, (-.45, -.95, 1.35), (.35, -1.15, 1.55), (.05, 3.0, 1.35), (.05, 3.2, 1.42), 25, (-.05, .05))
        return {}
    return anim


def s_pretty(S, T):
    """Burghi has set up a camera on a tripod on the wing; in its round glass the island smiles; click: a puff; the second time a cloud as black as ink rises behind it and grows, over the smile, over the sky, out of the picture; ash falls on his cap."""
    P.air("ash44", 1.3)
    sea, isl = Sea(), Isle((-2.4, 14., -.3), 1.35, face=True)
    b = T0.burghi()
    CA = K.empty("cam", (-.30, 2.35, 1.22))
    hb(O.WOOD(2), CA, (0, 0, 0), (.20, .16, .17), bevel=.02)
    for i in range(5):
        hb(INK(), CA, (0, .18 + .035 * i, 0), (.155 - .008 * i, .010, .13 - .006 * i), bevel=.004)
    cyl(O.BRASS(), CA, (0, .40, 0), .075, .12, (PI / 2, 0, 0))
    for a in (0, 2.1, 4.2):
        K.tube("cam", [(0, 0, -.15), (.30 * math.sin(a), .26 * math.cos(a), -1.15)], .020, O.WOOD(1), CA)
    hb(MUST(), None, (.1, 2.7, -.02), (1.9, .55, .06), bevel=.04)
    r = random.Random(4)
    AS = [(ball(LAVA(0), None, (0, 0, -9), r.uniform(.010, .024)), r.uniform(-2.5, 2.5), r.uniform(1.4, 5), r.random(), r.uniform(.6, 1.2)) for _ in range(130)]
    FL = K.light("POINT", (.25, 2.2, 1.9), 1, (1, .85, .55), .1)
    FL.visible_glossy = False
    keylight(1.2, (0, 2.6, 1.2))

    def anim(t, lt, u):
        sea.put(t)
        g = seg(u, .45, 1.)
        isl.put(t, .7 + 1.5 * g, look=(.4, -.1), wide=lerp(.8, 1.3, g), blink=lt - 1.2, brow=lerp(.8, -1.1, g), v=.20)
        f = max(math.exp(-60 * abs(u - .24)) * (u >= .24), math.exp(-60 * abs(u - .60)) * (u >= .60))
        FL.data.energy = 1 + 500 * f
        bu(T, t, lt, b, .72, 2.55, lerp(PI * .72, -.25, seg(u, .62, .72)), z=.06, look=(-.4, .1), wide=lerp(.9, 1.4, seg(u, .66, .74)), brow=lerp(.5, 1.1, seg(u, .66, .74)), tilt=.05 * math.sin(4 * t), arms=(1.9 + .3 * f, 1.0), blink=lt - 1.)
        for o, x, y, p, v in AS:
            h = (p + .30 * v * lt) % 1
            o.location = (x + .1 * math.sin(2 * t + 9 * p), y, 3.2 * (1 - h)) if p < 1.4 * g else (0, 0, -9)
        dolly(u, (.95, -.90, 1.55), (.15, -1.05, 1.35), (-.15, 3.2, 1.25), (-.20, 3.2, 1.42), 25, (.05, -.05))
        return {}
    return anim


def s_drive(S, T):
    """Ziad pulls his scarf tight and hits the bell; the propeller becomes a disc, the wings beat like a pigeon's; the taxi leaves the water, foam behind it, the sea flies away under it, and behind it the sky turns black."""
    P.air("ash44", 1.25)
    sea, isl = Sea(amp=1.4), Isle((-3.0, 21, -.3), 1.5)
    tr = Trip(T)
    r = random.Random(4)
    SP = [(ball(CREAM(), None, (0, 0, -9), r.uniform(.015, .045)), r.random(), r.choice((-1, 1)), r.uniform(.4, 1.2), r.uniform(.5, 1.5)) for _ in range(120)]
    keylight(1.2, (0, 3, 1.3))

    def anim(t, lt, u):
        sea.put(t * 1.6)
        isl.put(t, 1.7, v=.24)
        k = seg(u, .20, 1.) ** 1.4
        q = .02 * math.sin(37 * t) * (1 - k)
        P0 = (.35 - .5 * k + q, 4.6 - 1.7 * k, .12 + 1.15 * k)
        tr.put(t, lt, P0, .22 - .30 * k, -.22 * math.sin(PI * min(1, 1.3 * k)), .10 * math.sin(2 * t) * k, .55, km=int(40 * k * k * 10), speed=4., bm=dict(jaw=.25, look=(.3, .3), wide=1.1, brow=.8, amp=1.3, tilt=.10 * k), b=dict(look=(0, .1), wide=1.2, brow=-.4, tilt=.08 * math.sin(9 * t) * (1 - k)), zl=(.36, -.44, 1.22 + .12 * abs(math.sin(9 * t)) * (u < .3), .2, .2), zk=dict(yaw=-.25, brows=.9))
        for o, p, s, v, w in SP:
            f = (p + 1.6 * lt) % 1
            o.location = (P0[0] + s * (.5 + 1.2 * v * f), P0[1] + .6 + 2.2 * f, .05 + 1.0 * w * f * (1 - f) * 2) if u < .72 else (0, 0, -9)
        dolly(u, (-1.25, -1.6, .75), (.65, -1.75, 1.75), (.1, 4.2, 1.15), (0, 3.4, 1.95), 23, (-.09, .08))
        return {}
    return anim


def s_boom(S, T):
    """The passenger breathes in: his belly swells, the clouds are drawn to him; all is still; and he says it: a ring of air bursts out of his mouth, over the sea, through the clouds, through us; caps, scarf and wings fly back; behind them the island splits in light."""
    P.air("ash44", 1.2)
    sea, isl = Sea(), Isle((2.6, 17, -.3), 1.5)
    tr = Trip(T)
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.45, emit=(1, .72, .34), es=.9)
    RG = [ring(WM, None, (0, 0, -9), 1., .030) for _ in range(6)]
    r = random.Random(3)
    CL = [(ball(K.pbr("t_clw", (.66, .46, .24), 1., sss=.4), None, (0, 0, 0), .3), r.uniform(0, 2 * PI), r.uniform(1.8, 4.), r.uniform(4.5, 8), r.uniform(.2, .5)) for _ in range(34)]
    LL = K.light("POINT", (2.8, 13, 4), 1, (1, .55, .16), 1.)
    LL.visible_glossy = False
    keylight(1.2, (0, 3, 1.4))

    def anim(t, lt, u):
        c = .50
        i_ = ease(seg(u, .06, c - .03)) * (1 - seg(u, c, c + .02))
        o_ = seg(u, c, c + .02)
        d = max(0, u - c) * lt / max(u, 1e-6)
        rr_ = [9 * max(0, d - .22 * i) for i in range(6)]
        sea.put(t, [(0, 3.2, q, .22 * (q > 0), .5) for q in rr_[:3]])
        isl.put(t, .6 + 2.2 * o_, v=.18 + .02 * o_)
        LL.data.energy = 1 + 5200 * o_ * math.exp(-1.6 * d) + 300 * o_
        sh = .05 * math.sin(53 * t) * o_ * math.exp(-1.2 * d)
        tr.put(t, lt, (sh, 3.3, .75 + sh), .10, -.05 * o_, 0, .06 + .5 * o_ * math.exp(-2 * d), km=lerp(160, 900, seg(u, c, 1)), puff=False, bm=dict(loc=(0, 1.05, .55), s=1.15 * (1 + .16 * i_ + .05 * o_), jaw=.02 + .98 * o_, look=(0, .5 * i_), wide=lerp(.8, 1.4, i_) if o_ < .5 else .35, brow=lerp(.6, 1.1, i_) if o_ < .5 else -1., amp=.5 + 2.4 * o_, arms=(.3 + .4 * i_, .3 + .4 * i_), blink=9),
               b=dict(look=(.1, .1), wide=lerp(.9, 1.5, o_), brow=1.1 * o_, tilt=.10 * math.sin(41 * t) * o_, arms=(lerp(1.2, 2.7, o_),) * 2), zl=(lerp(.30, .20, o_), lerp(-.36, -.10, o_), lerp(1.10, 1.52, o_), .3, .9 * o_ + .1), zr=(lerp(-.24, -.20, o_), lerp(-.34, -.10, o_), lerp(1.04, 1.52, o_), -.3, .9 * o_ + .1), zk=dict(yaw=.1, brows=1., pitch=.12 * o_))
        for o, q in zip(RG, rr_):
            o.location = (0, 4.2 - .55 * q, 1.95) if q > .05 else (0, 0, -9)
            o.scale = (max(.01, .35 + .75 * q),) * 3
            o.rotation_euler = (PI / 2, 0, 0)
        for o, a, R_, y, s in CL:
            k = R_ * (1 - .55 * i_) + 7 * (1 - math.exp(-2.4 * d))
            o.location = (k * math.cos(a), y, 1.9 + .8 * k * math.sin(a) if 1.9 + .8 * k * math.sin(a) > .4 else -9)
            o.scale = (s * 1.3, s, s * .7)
        dolly(u, (-.55, -1.35, 1.55), (.30, -1.75, 1.65), (0, 3.4, 1.55), (.1, 3.5, 1.65), 24, (-.04, .05))
        return {}
    return anim
