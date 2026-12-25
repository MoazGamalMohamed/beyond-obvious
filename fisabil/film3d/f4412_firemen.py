"""FILM 44, scene 12: put out the sky!

Lines: 0 B fire! fire! the whole city's burning! | 1 Z the firemen came out running after the fire! | 2 B and whenever they got near it... it fled! | 3 Z because it was no fire! but a sunset! | 4 B and the moon, Ziad?! why's he turned blue? | 5 Z the grains of dust scatter the red light... so the blue stays! | 6 B and how big are they? like sand? | 7 Z finer than a hair... a hundred times! | 8 B I'm shivering! has somebody put out our sun?"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Natural History Museum"), (7, 7, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fire)), dict(t0=w(1) - .3, f=live(s_run)), dict(t0=w(2) - .3, f=live(s_flee)), dict(t0=w(3) - .3, f=live(s_sunset)),
            dict(t0=w(4) - .3, f=live(s_moon)), dict(t0=w(5) - .3, f=live(s_sieve)), dict(t0=w(6) - .3, f=live(s_sand)), dict(t0=w(7) - .3, f=live(s_hair)),
            dict(t0=w(8) - .3, f=live(s_cold))]


def _engine(loc=(0, 0, 0), s=1.):
    """A steam fire engine of 1883, 1.9 long, front to +x: boiler, hose reel, four spoked wheels. Returns (E, wheels, bell, top of the boiler)."""
    E = K.empty("eng", loc)
    E.scale = (s,) * 3
    hb(S0.TOM(), E, (0, 0, .42), (.92, .34, .06), bevel=.02)
    cyl(O.BRASS(), E, (-.45, 0, .92), .27, .90, n=60)
    V.lathe("bol", [(.27, 0), (.20, .12), (.11, .18), (.10, .52), (.15, .56), (.14, .56), (.08, .50)], O.BRASS(), E, n=60).location = (-.45, 0, 1.36)
    for zz in (.62, 1.0, 1.28):
        ring(S0.TOM(), E, (-.45, 0, zz), .275, .018)
    cyl(CREAM(), E, (-.45, -.28, 1.08), .075, .02, (PI / 2, 0, 0))
    hb(INK(), E, (-.44, -.295, 1.09), (.006, .003, .045), (0, .5, 0), 0)
    cyl(CANV(), E, (.12, 0, .74), .20, .50, (PI / 2, 0, 0))
    for q in (-1, 1):
        cyl(S0.TOM(), E, (.12, q * .27, .74), .27, .03, (PI / 2, 0, 0))
    hb(O.WOOD(1), E, (.62, 0, .72), (.18, .32, .04), bevel=.015)
    hb(O.WOOD(1), E, (.47, 0, .88), (.03, .32, .18), bevel=.015)
    WH = []
    for x, r_ in ((-.55, .34), (.60, .27)):
        for q in (-1, 1):
            W_ = K.empty("wen", (x, q * .43, r_), E)
            ring(S0.TOM(), W_, (0, 0, 0), r_ - .03, .032, (PI / 2, 0, 0))
            for k in range(5):
                cyl(MUST(), W_, (0, 0, 0), .014, 2 * r_ - .08, (0, k * PI / 5, 0), n=12)
            cyl(O.BRASS(), W_, (0, 0, 0), .055, .07, (PI / 2, 0, 0))
            WH.append((W_, r_))
    BL = K.empty("ebl", (.88, 0, 1.08), E)
    cyl(O.BRASS(), E, (.88, 0, .82), .016, .56)
    V.lathe("ebl", [(.11, -.17), (.095, -.15), (.06, -.03), (0, 0)], O.BRASS(), BL, n=40)
    return E, WH, BL


def _helmet(f):
    """A brass fireman's helmet on a folk head."""
    V.lathe("hlm", [(.36, .10), (.29, .13), (.275, .24), (.20, .36), (0, .41)], O.BRASS(), f.H, n=50)
    hb(O.BRASS(), f.H, (0, .02, .40), (.018, .20, .05), bevel=.012)


def s_fire(S, T):
    """A city against a sky in flames; from every window a head with a night cap, bells; Burghi rolls through the street with a bucket in each claw and one on his head, spills everything, pours the last drop over the window box flower."""
    P.air("sun44", 1.25)
    cobbles((14, 11), 5)
    street(6.4, 9, 71, -6.4, 1.6, lit=.9)
    r = random.Random(4)
    HD = []
    for i in range(9):
        f = Z.folk(("mason", "lady", "clerk1", "sailor", "expert1", "clerk2", "captain", "curator", "diver")[i], (-5.3 + 1.35 * i, 5.55, 1.0 + .85 * (i % 2)), 0, .62)
        V.lathe("ncp", [(.27, .10), (.25, .20), (.15, .36), (.05, .50), (0, .52)], (CREAM(), S0.TOM(), MUST())[i % 3], f.H, n=36)
        hb(O.WOOD(1), None, (-5.3 + 1.35 * i, 5.25, 1.28 + .85 * (i % 2)), (.33, .10, .035), bevel=.01)
        hb(O.WOOD(1), None, (-5.3 + 1.35 * i, 5.30, 1.12 + .85 * (i % 2)), (.30, .04, .16), bevel=.01)
        HD.append((f, r.uniform(0, 6)))
    b = T0.burghi(cap=False)
    BK = []
    for i in range(3):
        E = K.empty("bkt", (0, 0, 0))
        V.lathe("bkt", [(0, 0), (.13, 0), (.18, .28), (.165, .28), (.12, .02), (0, .02)], (S0.TOM(), PETR(), MUST())[i], E, n=40)
        K.tube("bkh", [(.17 * math.cos(a), 0, .28 + .16 * math.sin(a)) for a in np.linspace(0, PI, 14)], .010, INK(), E)
        BK.append(E)
    wm = K.pbr("t_wtr", (.10, .34, .27), .04, coat=1., alpha=.7)
    DR = [(ball(wm, None, (0, 0, -9), r.uniform(.018, .040)), r.uniform(-.8, .8), r.uniform(-.7, .2), r.uniform(.8, 1.9), r.random(), i % 2) for i in range(70)]
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        for f, w in HD:
            k = math.sin(7 * t + w)
            f.pose(t + w, look=(.6 * math.sin(2 * t + w), .3), wide=1.2, brow=1., yaw=.4 * math.sin(2 * t + w), nod=0, tilt=.08 * k, lean=0, talk=max(0, k), blink=9, a=(.42, -.22, 1.15 + .12 * k), b=(-.42, -.22, 1.15 - .12 * k), bob=.02)
        x = 1.15 * math.sin(1.7 * lt - .9)
        v = math.cos(1.7 * lt - .9)
        bu(T, t, lt, b, x, 2.75, .5 * v, z=.04 * abs(math.sin(9 * t)), look=(.5 * v, .5), wide=1.4, brow=1., tilt=-.14 * v, arms=(1.55 + .2 * math.sin(9 * t), 1.55 - .2 * math.sin(9 * t)), blink=9)
        P_ = [Vector((x - .62, 2.55, .56 + .06 * math.sin(9 * t))), Vector((x + .62, 2.55, .56 - .06 * math.sin(9 * t))), Vector((x, 2.75, 1.86))]
        for i, E in enumerate(BK):
            E.location = P_[i]
            E.rotation_euler = (0, (-.45 * v if i < 2 else -.16 * v) + .12 * math.sin(9 * t + i), 0)
        for o, vx, vy, vz, p, w in DR:
            f = (1.3 * lt + p) % 1
            zz = P_[w].z + .28 + vz * f - 2.6 * f * f
            o.location = (P_[w].x + vx * f - .3 * v * f, 2.55 + vy * f, zz) if zz > .02 else (0, 0, -9)
        dolly(u, (.55, -1.45, 1.35), (-.35, -1.25, 1.50), (.05, 3.6, 1.22), (.0, 3.6, 1.30), 24, (.06, -.06))
        return {}
    return anim


def s_run(S, T):
    """A fire engine with a steaming brass boiler, ringing, drawn by three bearded firemen themselves with big moustaches; the hose jumps behind like a snake; dog, baker, children run after it; Ziad sits on the back and points at the glow over the roofs."""
    P.air("sun44", 1.2)
    cobbles((22, 11), 5)
    HO = [house((-9 + 1.45 * i, 7.0, 0), 1.45, i * 3 % 7, 0, lit=.8)[0] for i in range(17)]
    E, WH, BL = _engine((0, 0, 0), 1.15)
    FK = []
    for i, k in enumerate(("mason", "sailor", "diver")):
        f = Z.folk(k, (0, 0, 0), PI / 2, .92)
        _helmet(f)
        FK.append(f)
    RP = K.tube("rop", [(0, 0, 0)] * 8, .020, CANV(), None)
    HS = K.tube("hos", [(0, 0, 0)] * 40, .050, CANV(), None)
    NZ = V.lathe("noz", [(.05, 0), (.05, .08), (.028, .26), (.036, .30), (0, .30)], O.BRASS(), None, n=30)
    DG = K.empty("dog", (0, 0, 0))
    dm = K.pbr("t_dog", (.34, .20, .085), .9)
    ball(dm, DG, (0, 0, .30), (.24, .11, .12))
    ball(dm, DG, (.26, 0, .44), .11)
    ball(dm, DG, (.37, 0, .41), (.08, .05, .045))
    ball(INK(), DG, (.44, 0, .43), .022)
    for q in (-1, 1):
        ball(INK(), DG, (.31, q * .085, .48), .018)
        ball(K.pbr("t_dg2", (.16, .085, .035), .9), DG, (.21, q * .11, .44), (.05, .02, .10))
    LG = [K.tube("dlg", [(0, 0, 0)] * 2, .030, dm, DG) for _ in range(4)]
    TL = K.tube("dtl", [(0, 0, 0)] * 6, .025, dm, DG)
    PF = Puffs(18, (.86, .74, .50), .8)
    z = T0.ziad()
    keylight(1.25, (0, 3.0, 1.4))

    def anim(t, lt, u):
        v = 3.4 * lt
        for i, h in enumerate(HO):
            h.location.x = (1.45 * i - v) % (1.45 * 17) - 12
        x = -.55 + .25 * math.sin(1.1 * t)
        hp = .05 * abs(math.sin(9 * t))
        E.location, E.rotation_euler = (x, 3.6, hp), (0, .03 * math.sin(9 * t), 0)
        for W_, r_ in WH:
            W_.rotation_euler = (0, v / (r_ * 1.15), 0)
        BL.rotation_euler = (0, .8 * math.sin(14 * t), 0)
        PF.put(t, (x - .52, 3.6, 2.2 + hp), (-2.6, .1, .9), .17)
        for i, f in enumerate(FK):
            s_ = math.sin(11 * t + 2.1 * i)
            f.R.location = (x + 1.75 + .55 * i, 3.45 + .25 * (i % 2), .08 * abs(s_))
            f.R.rotation_euler = (0, 0, PI / 2 - .25)
            f.pose(t + i, look=(.2, .4), wide=1.15, brow=.9, yaw=-.35, nod=-.05, tilt=.08 * s_, lean=.18, talk=.5 + .5 * math.sin(8 * t + i), blink=9, a=(.12, -.10 + .2 * s_, .86), b=(-.40, -.2 - .25 * s_, 1.05), bob=0)
        A.pts(RP, [(lerp(x + 1.0, x + 3.0, q), 3.35, .70 + .10 * math.sin(3 * q * PI + 9 * t) * (1 - q)) for q in np.linspace(0, 1, 8)])
        P_ = [(x - .95 - 2.9 * q, 3.45 + .25 * math.sin(7 * q - 8 * t) * q, .55 * (1 - q) ** 2 + .10 + .35 * abs(math.sin(5 * q - 9 * t)) * q) for q in np.linspace(0, 1, 40)]
        A.pts(HS, P_)
        NZ.location = P_[-1]
        NZ.rotation_euler = (0, -PI / 2 + .5 * math.sin(9 * t), 0)
        dx = x - 1.7 + .25 * math.sin(2 * t)
        g = math.sin(13 * t)
        DG.location, DG.rotation_euler = (dx, 2.65, .10 * max(0, g)), (0, .14 * g, 0)
        for i, o in enumerate(LG):
            fr = i < 2
            A.pts(o, [((.15 if fr else -.15), (.06 if i % 2 else -.06), .24), ((.15 if fr else -.15) + (.20 if fr else -.20) * g, (.06 if i % 2 else -.06), .02 + .05 * (1 - abs(g)))])
        A.pts(TL, [(-.22 - .16 * q, .08 * math.sin(16 * t) * q, .34 + .22 * q) for q in np.linspace(0, 1, 6)])
        z.location = (x + .30, 3.62, .52 * 1.15 + hp)
        zi(T, t, z, (.52, -.12, 1.55 + .04 * math.sin(9 * t), .1, .05), (-.20, -.36, 1.02, -.1, .1), 1, yaw=.45, pitch=-.15, brows=1., blink=lt - .8)
        dolly(u, (-.75, -1.75, 1.25), (.55, -1.65, 1.45), (-.05, 3.6, 1.18), (.35, 3.6, 1.28), 23, (.07, -.05))
        return {}
    return anim


def s_flee(S, T):
    """On a hill the sunset himself, with a round face, jogs ahead of them on short legs, looks over his shoulder; the firemen are small behind; he hides behind the next hill, only his glowing hair sticks out; they aim with an empty hose, three drops."""
    P.air("sun44", 1.2)
    n, q_ = 100, 40
    a, d = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.6, 24, q_))
    H_ = lambda x, y: .10 + .50 * np.exp(-((x + 1.6) / 1.1) ** 2 - ((y - 6.0) / 1.6) ** 2) + 1.05 * np.exp(-((x - 2.1) / 1.0) ** 2 - ((y - 6.5) / 1.2) ** 2) + .05 * np.sin(1.3 * x + y)  # noqa: E731
    K.mesh("hil", np.stack([a, d, H_(a, d)], -1).reshape(-1, 3), OK.grid(n, q_), K.pbr("t_hil", (.15, .20, .050), .95, bump=1., bscale=5, col2=(.24, .20, .060), cscale=.8), None)
    SU = K.empty("sun", (0, 0, 0))
    ball(glow("t_suf", (1, .46, .08), 1.0), SU, (0, 0, 0), .62)
    for i in range(16):
        c_ = i * PI / 8
        K.prim("cone", "ray", glow("t_su2", (1, .62, .20), 1.1), SU, loc=(.74 * math.cos(c_), .02, .74 * math.sin(c_)), rot=(0, PI / 2 - c_, 0), radius1=.095, radius2=.004, depth=.30, vertices=16)
    ey = Eyes(SU, (0, -.56, .12), 1.5)
    MO = ball(INK(), SU, (0, -.60, -.22), (.10, .04, .05))
    LG = [K.tube("slg", [(0, 0, 0)] * 3, .055, S0.TOM(), SU) for _ in range(2)]
    SH = [ball(PETR(), SU, (0, 0, 0), (.13, .16, .07)) for _ in range(2)]
    LL = K.light("POINT", (0, 0, 0), 130, (1, .56, .20), .5)
    LL.visible_glossy = False
    FK = []
    for i, k in enumerate(("mason", "sailor", "diver")):
        f = Z.folk(k, (0, 0, 0), PI / 2, .62)
        _helmet(f)
        FK.append(f)
    HS = K.tube("hos", [(0, 0, 0)] * 24, .040, CANV(), None)
    NZ = V.lathe("noz", [(.05, 0), (.05, .08), (.028, .26), (.036, .30), (0, .30)], O.BRASS(), None, n=30)
    wm = K.pbr("t_wtr", (.10, .34, .27), .04, coat=1.)
    DR = [ball(wm, None, (0, 0, -9), (.030, .030, .042)) for _ in range(3)]
    keylight(1.15, (0, 4.0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .56))
        x = lerp(-.55, 2.15, k)
        y = lerp(4.6, 7.9, ease(seg(u, .30, .56)))
        run = 1 - seg(u, .54, .58)
        s_ = math.sin(11 * t)
        g = float(H_(np.array(x), np.array(y)))
        z_ = g + .95 + .10 * abs(s_) * run + lerp(0, .02, 1 - run)
        SU.location = (x, y, z_)
        SU.rotation_euler = (0, .10 * s_ * run, .25 * run)
        ey.put(look=(-.8, .0), wide=1.15, blink=lt - 1.3, brow=.9)
        MO.scale = (.10, .04, .03 + .05 * abs(math.sin(9 * t)))
        for i, (o, h) in enumerate(zip(LG, SH)):
            w = s_ * (1 if i else -1) * run
            p = Vector(((i - .5) * .36 + .30 * w, -.02, -.90 + .16 * max(0, w)))
            A.pts(o, [((i - .5) * .30, 0, -.50), ((i - .5) * .33 + .10 * w, -.02, -.70), tuple(p)])
            h.location = p + Vector((.04, -.03, .0))
        LL.location = (x, y - 1.2, z_ + .4)
        x1 = lerp(-3.6, -.10, ease(seg(u, .06, .74)))
        for i, f in enumerate(FK):
            w = math.sin(12 * t + 2 * i) * (1 - seg(u, .72, .76))
            fx = x1 - .52 * i
            f.R.location = (fx, 4.0 + .2 * i, float(H_(np.array(fx), np.array(4.0 + .2 * i))) + .06 * abs(w))
            f.R.rotation_euler = (0, 0, PI / 2 - .35)
            f.pose(t + i, look=(.3, .3), wide=1.1, brow=.8 - 1.2 * seg(u, .86, .9), yaw=-.2, nod=-.05, tilt=.08 * w, lean=.12, talk=.4, blink=9, a=(.10, -.50, 1.02), b=(-.16, -.46, .96), bob=0)
        nx = x1 + .42
        P0 = Vector((nx, 3.82, float(H_(np.array(nx), np.array(4.0))) + .66))
        A.pts(HS, [P0.lerp(Vector((-4.6, 4.2, .25)), q) + Vector((0, 0, .10 * math.sin(9 * q + 6 * t) * min(1, 4 * q) * (1 - q))) for q in np.linspace(0, 1, 24)])
        NZ.location, NZ.rotation_euler = P0, (0, PI / 2 - .35, 0)
        for i, o in enumerate(DR):
            f = (u - .82 - .05 * i) * lt / max(u, 1e-6)
            o.location = P0 + Vector((.30 + .35 * f, 0, .10 + .1 * f - 1.9 * f * f)) if 0 < f < .6 else (0, 0, -9)
        dolly(u, (-.75, -1.05, 1.55), (.45, -1.15, 1.65), (-.15, 4.6, 1.12), (.55, 4.8, 1.25), 25, (-.05, .05))
        return {}
    return anim


def s_sunset(S, T):
    """The firemen sit side by side on the hose, helmets in their laps, and watch the sunset like cinema; one hands popcorn round; Dusty sits among them, bows; Ziad draws the curtain aside: the sky was a painting on a stage."""
    P.air("sun44", 1.3)
    sea = Sea(amp=.5)
    ball(glow("t_su3", (1, .42, .07), 1.2), None, (.35, 34, 4.2), 2.6)
    vm = K.pbr("t_cur", (.40, .055, .022), .85, bump=.3, bscale=30)
    CU = []
    c, d = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 1, 16))
    for q in (-1, 1):
        CU.append((K.mesh("cur", np.zeros((60 * 16, 3)), OK.grid(60, 16), vm, None), q))
    hb(O.BRASS(), None, (0, 7.0, 3.62), (4.8, .04, .05), bevel=.01)
    hb(O.WOOD(1), None, (0, 4.6, -.02), (4.6, 2.6, .06), bevel=.03)
    FK = []
    for i, (k, x) in enumerate((("mason", -1.45), ("sailor", -.72), ("diver", .92), ("mason", 1.65))):
        f = Z.folk(k, (x, 4.1, .06), 0, .86)
        FK.append(f)
        o = K.empty("hls", (x, 3.72, .80))
        V.lathe("hls", [(.31, 0), (.24, .03), (.23, .13), (.16, .24), (0, .28)], O.BRASS(), o, n=50)
    K.tube("hos", [(-2.3 + 4.8 * q, 4.45, .28 + .03 * math.sin(20 * q)) for q in np.linspace(0, 1, 40)], .20, CANV(), None)
    du = Dusty()
    PC = K.empty("pcn", (0, 0, 0))
    V.lathe("pcn", [(0, 0), (.09, 0), (.13, .22), (.12, .22), (0, .19)], S0.TOM(), PC, n=30)
    r = random.Random(3)
    for _ in range(22):
        ball(CREAM(), PC, (r.uniform(-.10, .10), r.uniform(-.10, .10), .23 + r.uniform(0, .05)), .030)
    z = T0.ziad()
    keylight(1.15, (0, 3.6, 1.6))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .10, .48))
        for o, q in CU:
            x0, x1 = q * 4.7, q * lerp(.0, 3.35, k)
            X = x1 + (x0 - x1) * c
            fo = .10 + .10 * k
            A.put(o, np.stack([X + .03 * np.sin(4 * d + 2 * t), 6.9 + fo * np.sin(2 * PI * 9 * c + 1.2 * d) * (1 + .3 * d), 3.6 - 3.55 * d], -1).reshape(-1, 3))
        for i, f in enumerate(FK):
            cw = max(0, math.sin(3 * t + 1.7 * i))
            f.R.rotation_euler = (0, 0, 0)
            f.pose(t + i, look=(.35 * math.sin(.9 * t + i), .35), wide=.9 + .25 * k, brow=.4 + .5 * k, yaw=.35 * math.sin(.8 * t + i), nod=0, tilt=.08 * math.sin(1.3 * t + i), lean=0, talk=.35 * cw, blink=(t + .8 * i) % 3 - 1, a=(.30, -.36, .78 + (.45 * cw if i == 1 else 0)), b=(-.30, -.36, .78), bob=.01)
        bw = max(0, math.sin(2.6 * lt - 1.2)) if u > .5 else 0
        du.put(t, (.12, 4.0, .06), 0, look=(.2 * math.sin(t), .1), wide=.46, brow=.2, blink=(t % 2.4) - .4, jaw=.05, step=0, arm=.2 + .4 * bw, s=1.05 - .08 * bw)
        PC.location = (-.40 + .05 * math.sin(2 * t), 3.52, .82)
        PC.rotation_euler = (0, .15 * math.sin(3 * t), 0)
        z.location = (lerp(-.95, -2.35, k), 3.0, .04)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.42, -.46, k), .02, 1.40, .4, .3), 1, yaw=.45, brows=.9, blink=lt - .8)
        dolly(u, (.55, -1.05, 1.55), (-.25, -1.25, 1.65), (-.05, 4.2, 1.18), (-.10, 4.2, 1.30), 24, (.05, -.05))
        return {}
    return anim


def s_moon(S, T):
    """Night: a big round blue-green moon with a scarf and a bucket of blue paint beside him, very embarrassed; Burghi on tiptoe on the taxi's bonnet wipes his cheek with a cloth: below it's still blue; he shows his claw: no colour comes off."""
    P.air("nit44", 1.25)
    stars(170, 74)
    sea = Sea(SEA44(1))
    MO = K.empty("moo", (0, 0, 0))
    mm = K.pbr("t_mob", (.055, .24, .50), .7, bump=.5, bscale=3, emit=(.05, .24, .55), es=.35)
    ball(mm, MO, (0, 0, 0), 1.05)
    r = random.Random(8)
    cm = K.pbr("t_moc", (.030, .15, .34), .8)
    for i in range(12):
        a, e = r.uniform(-1.3, 1.3), r.uniform(-1.2, 1.2)
        if abs(a) < .75 and abs(e) < .55:
            continue
        p = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
        o = ball(cm, MO, tuple(p * 1.02), (r.uniform(.08, .16),) * 2 + (.03,))
        o.rotation_euler = p.to_track_quat("Z", "Y").to_euler()
    ey = Eyes(MO, (0, -.96, .22), 2.1)
    MT = ball(INK(), MO, (0, -1.02, -.30), (.10, .04, .035))
    sm = K.pbr("t_scf", (.74, .44, .070), .95, bump=.6, bscale=40)
    ring(sm, MO, (0, 0, -.72), .82, .12)
    K.tube("scf", [(.35, -.78, -.74), (.42, -.88, -1.0), (.36, -.90, -1.25)], .11, sm, MO)
    tx = Taxi(1.)
    b = T0.burghi()
    CL = ball(CREAM(), None, (0, 0, 0), (.14, .05, .11))
    LL = K.light("POINT", (.55, 2.6, 2.0), 26, (.45, .75, 1), .4)
    LL.visible_glossy = False
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        sea.put(t)
        MO.location = (.72, 4.6, 1.75 + .04 * math.sin(1.4 * t))
        MO.rotation_euler = (0, .06 * math.sin(1.1 * t), 0)
        wp = seg(u, .14, .20) * (1 - seg(u, .58, .64))
        sh = seg(u, .66, .74)
        ey.put(look=(-.6, -.1 - .2 * wp), wide=.95 + .15 * sh, blink=lt - 1.2, brow=1.)
        MT.scale = (.10, .04, .035 + .04 * wp * abs(math.sin(10 * t)))
        tx.put(t, (-.75, 3.75, .15 + .03 * math.sin(1.7 * t)), .55, 0, .03 * math.sin(1.4 * t), .08, km=0, puff=False, speed=0)
        w = math.sin(12 * t) * wp
        bu(T, t, lt, b, -.62, 2.92, lerp(.75, .10, sh), z=.42, look=(lerp(.6, .1, sh), lerp(.2, .0, sh)), wide=1.05 + .3 * sh, brow=.7 + .3 * sh, tilt=.06 * w + .06, arms=(1.2, lerp(2.0 + .12 * w, 2.05, sh)), blink=lt - 1.)
        CL.location = Vector((.05 + .10 * w, 3.62, 1.58 + .10 * math.cos(12 * t) * wp)).lerp(Vector((-.02, 2.55, 1.62)), sh)
        dolly(u, (-.75, -1.15, 1.45), (.40, -.95, 1.60), (.02, 3.6, 1.45), (.02, 3.6, 1.50), 25, (-.05, .05))
        return {}
    return anim


def s_sieve(S, T):
    """A sorting machine in the air: a ray like a stream of warm balls, red, gold and blue; dust grains with arms as bouncers catch the red ones and throw them left and right; the blue ones slip through and paint a pale disc on the canvas; Ziad stands at the gate."""
    P.air("nit44", 1.2)
    stars(120, 75)
    hb(MUST(), None, (0, 3.5, -.02), (3.3, .85, .06), bevel=.04)
    gm = K.pbr("t_grn", (.30, .27, .18), .95, bump=1., bscale=14)
    GR = []
    for i, (x, zz) in enumerate(((-.15, 1.72), (.10, 1.18), (.55, 1.62), (.42, .98))):
        E = K.empty("gra", (0, 0, 0))
        ball(gm, E, (0, 0, 0), (.17, .15, .16))
        ey = Eyes(E, (0, -.13, .04), .55)
        AR = [K.tube("gar", [(0, 0, 0)] * 3, .024, gm, E) for _ in range(2)]
        GR.append((E, ey, AR, x, zz))
    r = random.Random(4)
    cs = (glow("t_bR", (1, .13, .022), 1.0), glow("t_bB", (.05, .30, .75), 1.0))
    BL = []
    for i in range(64):
        BL.append((ball(cs[1 if i % 3 == 0 else 0], None, (0, 0, -9), .058), i / 64, i % 3 == 0, r.uniform(-.16, .16), r.uniform(-.10, .10), r.choice((-1, 1)), r.uniform(.6, 1.4)))
    LP = K.empty("lmp", (-1.75, 3.6, 1.42))
    V.lathe("lmp", [(.30, .24), (.28, .20), (.16, .0), (.10, -.12), (0, -.14)], O.BRASS(), LP, n=50).rotation_euler = (0, PI / 2, 0)
    ball(glow("t_lmb", (1, .74, .36), 1.8), LP, (.12, 0, 0), .15)
    cyl(O.WOOD(1), None, (-1.85, 3.6, .68), .05, 1.4)
    ES = K.empty("scr", (1.85, 3.65, 1.42))
    ES.rotation_euler = (0, 0, -.55)
    cyl(CREAM(), ES, (0, 0, 0), .66, .04, (PI / 2, 0, 0), n=90)
    ring(O.WOOD(1), ES, (0, 0, 0), .67, .045, (PI / 2, 0, 0))
    DS = cyl(glow("t_dsk", (.06, .30, .70), .55), ES, (0, -.03, 0), .50, .02, (PI / 2, 0, 0), n=90)
    cyl(O.WOOD(1), None, (1.85, 3.75, .40), .05, .80)
    z = T0.ziad()
    keylight(1.15, (0, 2.9, 1.4))

    def anim(t, lt, u):
        for i, (E, ey, AR, x, zz) in enumerate(GR):
            k = math.sin(9 * t + 1.9 * i)
            E.location = (x + .05 * math.sin(3 * t + i), 3.55, zz + .05 * math.sin(4 * t + 2 * i))
            E.rotation_euler = (0, .16 * k, 0)
            ey.put(look=(-.5, .1 * k), wide=.9, blink=(t + .6 * i) % 2.6 - 1, brow=-.6)
            for q, o in zip((-1, 1), AR):
                A.pts(o, [(q * .14, -.04, .02), (q * .26, -.08, .08 + .10 * k * q), (q * .30, -.10, .20 * k * q)])
        for o, p, blue, dz, dy, sg, v in BL:
            f = (.42 * lt + p) % 1
            if lt * .42 < f and lt < 2.4:
                o.location = (0, 0, -9)
                continue
            x = -1.6 + 3.35 * f
            if blue or x < -.05:
                o.location = (min(x, 1.72), 3.5 + dy, 1.42 + dz * (1 + .4 * f))
            else:
                e = (x + .05) * .62
                o.location = (-.05 + .9 * e * sg * .8, 3.4 - 1.0 * e, 1.42 + dz + sg * v * 1.3 * e - 1.1 * e * e)
        q = seg(u, .20, .80)
        DS.scale = (max(.001, q), max(.001, q), 1)
        z.location = (-.95, 2.65, .04)
        s_ = .05 * math.sin(6 * t)
        zi(T, t, z, (.44, -.12, 1.20 + s_, .1, .3), (-.24, -.28, 1.04, -.1, .1), 1, yaw=.55, brows=.8, blink=lt - .8)
        dolly(u, (-.55, -1.35, 1.35), (.45, -1.15, 1.50), (.0, 3.4, 1.15), (.10, 3.4, 1.18), 25, (-.05, .05))
        return {}
    return anim


def s_sand(S, T):
    """Burghi with a beach bucket and spade: a grain of sand lies before him, big as a rock, he can't lift it; beside it Dusty lays one of his own grains on a white plate: nothing to be seen; Burghi puts magnifier on magnifier on magnifier: a dot that waves."""
    P.air("nit44", 1.15)
    stars(100, 76)
    hb(O.WOOD(1), None, (0, 3.2, .52), (1.9, .60, .06), bevel=.03)
    for x in (-1.6, 1.6):
        hb(O.WOOD(1), None, (x, 3.2, .24), (.07, .45, .28), bevel=.02)
    hb(PETR(), None, (0, 3.6, -.05), (3.0, 1.2, .06), bevel=.04)
    sm = K.pbr("t_sgr", (.66, .42, .14), .25, coat=.8, bump=1.2, bscale=3)
    RK = K.prim("ico_sphere", "sgr", sm, None, loc=(-.15, 3.2, .93), scale=(.42, .36, .37), subdivisions=2)
    V.lathe("plt", [(0, 0), (.20, 0), (.33, .05), (.32, .06), (.19, .015), (0, .015)], CREAM(), None, n=70).location = (.98, 3.05, .58)
    ball(S0.TOM(), None, (.98, 3.0, .615), .010)
    MG = []
    for i in range(3):
        E = K.empty("mag", (0, 0, 0))
        r_ = .15 + .055 * i
        ring(O.BRASS(), E, (0, 0, 0), r_, .016, (PI / 2, 0, 0))
        g = cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.05), E, (0, 0, 0), r_ - .004, .01, (PI / 2, 0, 0))
        g.visible_shadow = False
        cyl(O.WOOD(1), E, (.0, 0, -r_ - .12), .018, .22)
        MG.append(E)
    WV = K.empty("wvr", (0, 0, 0))
    ball(K.pbr("t_grn", (.30, .27, .18), .95, bump=1., bscale=14), WV, (0, 0, 0), .10)
    ey = Eyes(WV, (0, -.085, .02), .42)
    AR = K.tube("war", [(0, 0, 0)] * 3, .016, K.pbr("t_grn", (.30, .27, .18), .95, bump=1., bscale=14), WV)
    b = T0.burghi()
    du = Dusty()
    BK = V.lathe("bkt", [(0, 0), (.13, 0), (.19, .27), (.175, .27), (.12, .02), (0, .02)], S0.TOM(), None, n=40)
    BK.location = (-1.55, 3.05, .58)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        lf = seg(u, .06, .10) * (1 - seg(u, .32, .36))
        s_ = math.sin(22 * t) * lf
        RK.location = (-.15 + .010 * s_, 3.2, .93)
        RK.rotation_euler = (0, .03 * s_, .4)
        k = ease(seg(u, .38, .50))
        bu(T, t, lt, b, lerp(-.92, .38, k), 2.60, lerp(.75, .55, k), z=.0, look=(.6, lerp(-.3, -.4, k)), wide=1.05 + .35 * seg(u, .74, .78), brow=lerp(-.6 * lf, .9, k), tilt=.05 * s_ + .10 * k, nod=.06, arms=(1.35, 1.75), blink=lt - 1.)
        for i, E in enumerate(MG):
            q = ease(seg(u, .50 + .08 * i, .57 + .08 * i))
            E.location = Vector((.98 + 1.2 * (1 - q), 2.78 - .17 * i, .90 + .055 * i + .9 * (1 - q)))
            E.rotation_euler = (0, .5 * (1 - q), 0)
            if q == 0:
                E.location = (0, 0, -9)
        w = seg(u, .74, .78)
        WV.location = (.98, 2.40, 1.01) if w > 0 else (0, 0, -9)
        WV.scale = (1.25 * w + .001,) * 3
        ey.put(look=(-.2, .1), wide=1., blink=lt - 1.4, brow=.7)
        A.pts(AR, [(.08, -.03, .02), (.14, -.05, .06), (.16 + .03 * math.sin(12 * t), -.06, .15)])
        du.put(t, (1.92, 3.75, .0), -.40, look=(-.5, .1), wide=.44, brow=.0, blink=(t % 2.5) - .5, jaw=.03, step=0, arm=.35, s=1.25)
        dolly(u, (-.65, -.95, 1.55), (.55, -.65, 1.40), (-.05, 3.1, .98), (.45, 3.0, .98), 26, (-.05, .05))
        return {}
    return anim


def s_hair(S, T):
    """One of Ziad's hairs lies like a felled tree trunk through the picture, rings in its cut face; on the cut a hundred dust grains stand shoulder to shoulder, one after the other, and the last just reaches the other edge; Ziad at the edge looks on it, small, with a measuring tape."""
    P.air("town44", 1.15)
    hb(PETR(), None, (0, 4.6, -.06), (4.6, 2.6, .06), bevel=.04)
    hm = K.pbr("t_har", (.070, .040, .022), .55, coat=.3, bump=1., bscale=6)
    HA = K.empty("har", (.75, 4.7, 1.28))
    HA.rotation_euler = (0, 0, -.42)
    V.lathe("har", [(1.25, 0), (1.26, .9), (1.24, 1.8), (1.27, 2.7), (1.25, 7.)], hm, HA, n=100, wave=.012, k=23).rotation_euler = (-PI / 2, 0, 0)
    for i in range(7):
        ring(hm, HA, (0, .55 + .85 * i, 0), 1.262, .030, (PI / 2, 0, 0))
    cyl(K.pbr("t_hcu", (.40, .24, .115), .7, bump=.4, bscale=20), HA, (0, -.005, 0), 1.235, .03, (PI / 2, 0, 0), n=100)
    for i, r_ in enumerate((.98, .72, .30)):
        ring(hm, HA, (0, -.022, 0), r_, .010 + .004 * i, (PI / 2, 0, 0))
    gm = [K.pbr("t_gd%d" % i, c, .8, emit=c, es=.25) for i, c in enumerate(((.78, .25, .05), (.80, .56, .12), (.22, .40, .09)))]
    N = 100
    GD = [ball(gm[i % 3], HA, (0, 0, -30), .0125) for i in range(N)]
    z = T0.ziad()
    TP = K.tube("tap", [(0, 0, 0)] * 2, .012, MUST(), HA)
    keylight(1.2, (0, 2.9, 1.4))

    def anim(t, lt, u):
        g = seg(u, .12, .82)
        for i, o in enumerate(GD):
            f = seg(g, i / N * .92, i / N * .92 + .08)
            x = -1.2325 + 2.465 * (i + .5) / N
            o.location = (x, -.04 - .2 * (1 - f), .0 + .55 * math.sin(PI * f) * (1 - f)) if f > 0 else (0, 0, -30)
        x1 = -1.2325 + 2.465 * min(1, g)
        A.pts(TP, [(-1.2325, -.05, -.10), (x1, -.05, -.10)])
        z.location = (-1.55, 3.15, .0)
        zi(T, t, z, (.44, -.16, 1.24 + .03 * math.sin(3 * t), .1, .1), (-.24, -.28, 1.04, -.1, .1), 1, yaw=.55, pitch=.0, brows=.9, blink=lt - .8)
        dolly(u, (-.45, -1.25, 1.55), (.85, .35, 1.40), (-.15, 4.0, 1.18), (.72, 4.2, 1.26), 26, (-.05, .05))
        return {}
    return anim


def s_cold(S, T):
    """Burghi shivers till his screws rattle: a tea cosy on his head, a hot water bottle, two different socks on the wheel; the thermometer beside him loses one line and sneezes; above, the sun behind a milk glass pane; Dusty has opened a big umbrella up there."""
    P.air("grey44", 1.15)
    sea = Sea(amp=.7)
    hb(CANV(), None, (0, 3.2, -.02), (2.4, .85, .06), bevel=.04)
    ball(glow("t_suw", (1, .70, .36), .75), None, (1.7, 15, 5.0), .85)
    UM = K.empty("umb", (1.35, 11, 5.05))
    um = [K.pbr("t_um%d" % i, c, .8) for i, c in enumerate(((.42, .36, .22), (.30, .26, .16)))]
    for i in range(12):
        a0, a1 = i * PI / 6, (i + 1) * PI / 6
        v, F = [], []
        for j in range(8):
            q = j / 7
            for k in range(5):
                a = lerp(a0, a1, k / 4)
                R_ = 2.7 * q * (1 - .06 * math.sin(PI * k / 4) * q)
                v.append((R_ * math.cos(a), R_ * math.sin(a) * .5, 1.0 * (1 - q * q) - .06 * q * math.sin(PI * k / 4)))
        for j in range(7):
            for k in range(4):
                F.append((j * 5 + k, j * 5 + k + 1, j * 5 + k + 6, j * 5 + k + 5))
        K.mesh("umb", v, F, um[i % 2], UM)
    cyl(O.WOOD(1), UM, (0, 0, -.45), .05, 3.0)
    du = Dusty(box_=False)
    b = T0.burghi(cap=False)
    H_ = bpy.data.objects["b_head"]
    wm = K.pbr("t_cos", (.70, .19, .040), .98, bump=1.2, bscale=26)
    V.lathe("cos", [(.32, .06), (.33, .15), (.28, .32), (.15, .43), (0, .46)], wm, H_, n=70, wave=.04, k=18)
    ring(CREAM(), H_, (0, 0, .075), .315, .040)
    ball(CREAM(), H_, (0, 0, .49), .068)
    HW = K.empty("hwb", (0, 0, 0))
    hb(S0.TOM(), HW, (0, 0, 0), (.15, .055, .20), bevel=.05)
    cyl(INK(), HW, (0, 0, .24), .045, .08)
    TM = K.empty("thm", (.95, 3.0, 0))
    hb(CREAM(), TM, (0, 0, .98), (.20, .06, .92), bevel=.05)
    ball(glow("t_red", (1, .17, .030), 1.2), TM, (0, -.07, .28), .11)
    RD = cyl(glow("t_red", (1, .17, .030), 1.2), TM, (0, -.07, .9), .032, 1.)
    for i in range(9):
        hb(INK(), TM, (.12, -.062, .55 + .14 * i), (.045 if i % 2 else .07, .004, .006), bevel=0)
    ey = Eyes(TM, (0, -.075, 1.70), .70)
    PF = Puffs(12, (.80, .78, .62), .6)
    r = random.Random(4)
    SC = [(hb(O.BRASS(), None, (0, 0, -9), (.018, .018, .010), bevel=.003), r.uniform(-.6, .6), r.uniform(-.5, .1), r.random()) for _ in range(9)]
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        s_ = math.sin(46 * t)
        bu(T, t, lt, b, -.45 + .012 * s_, 2.75, .15, z=.04, look=(.3 * math.sin(1.7 * t), .5), wide=1.05, brow=1., tilt=.025 * s_, nod=.02 * math.sin(39 * t), arms=(1.75 + .06 * s_, 1.75 - .06 * s_), blink=lt - 1.)
        HW.location = (-.45 + .012 * s_, 2.33, .74)
        HW.rotation_euler = (.1, .05 * s_, 0)
        lv = lerp(1.05, .82, ease(seg(u, .30, .50)))
        RD.scale.z = lv
        RD.location.z = .30 + lv / 2
        sn = seg(u, .62, .70) - seg(u, .70, .72)
        d = max(0, u - .72) * lt / max(u, 1e-6)
        TM.rotation_euler = (-.12 * sn + .22 * math.exp(-5 * d) * (d > 0), .015 * s_, 0)
        ey.put(look=(-.3, .1), wide=.9 - .6 * (0 < d < .3), blink=9, brow=.8)
        PF.put(t, (.95, 2.85, 1.5) if 0 < d < .4 else (0, 0, -9), (-.3, -1.4, .2), .08)
        for o, vx, vy, p in SC:
            f = (1.2 * lt + p) % 1
            o.location = (-.45 + vx * f, 2.6 + vy * f, max(.05, .9 + .6 * f - 1.9 * f * f))
            o.rotation_euler = (9 * f, 7 * f, 0)
        UM.rotation_euler = (0, .08 * math.sin(1.2 * t), .3 * t)
        du.put(t, (1.35 + .05 * math.sin(1.2 * t), 9.4, 3.15), 0, look=(0, -.4), wide=.46, brow=.3, blink=(t % 2.4) - .4, jaw=.03, step=0, arm=.8, s=1.7)
        dolly(u, (-.55, -1.05, 1.25), (.35, -1.25, 1.35), (.12, 3.2, 1.25), (.18, 3.2, 1.55), 24, (-.05, .05))
        return {}
    return anim
