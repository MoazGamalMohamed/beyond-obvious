"""FILM 44, scene 2: the captain's log.

Lines: 0 Z there was a ship... sixty kilometres away! | 1 B I see it! the sailors are putting their hands on their ears! | 2 Z its captain wrote in his log: ear drums were torn! | 3 B whose ears?! I own nothing but two nails! | 4 Z the ears of more than half of his men, Burghi! | 5 B dear passenger! if you please... speak quietly! | 6 Z he cannot! and sound has a limit... when it crosses it, it becomes something else! | 7 B something else? and what does the sound become? | 8 Z a wall of air... that pushes everything before it!"""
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
SOURCES = [(0, 0, "Nautilus"), (2, 2, "Nautilus"), (4, 4, "Nautilus"), (6, 6, "Nautilus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ship)), dict(t0=w(1) - .3, f=live(s_ears)), dict(t0=w(2) - .3, f=live(s_log)), dict(t0=w(3) - .3, f=live(s_nails)),
            dict(t0=w(4) - .3, f=live(s_crew)), dict(t0=w(5) - .3, f=live(s_hush)), dict(t0=w(6) - .3, f=live(s_limit)), dict(t0=w(7) - .3, f=live(s_beads)),
            dict(t0=w(8) - .3, f=live(s_wall))]


def _ship(s=1., loc=(0, 0, 0), rot=0.):
    """A steamer with sails, 5 long, bow to +x: dark hull with a mustard stripe, one funnel, two masts. Returns (E, sails)."""
    E = K.empty("shp", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    n, m = 50, 12
    a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    w = .52 * (1 - np.clip(a, 0, 1) ** 2.4) * (1 - .55 * np.clip(-a, 0, 1) ** 5)
    for q in (-1, 1):
        o = K.mesh("hul", np.stack([2.45 * a + .22 * f * a, q * w * (.45 + .55 * f ** .5), -.25 + 1.05 * f + .16 * a ** 2 * f], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("t_hul", (.030, .045, .038), .5, coat=.5), E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .04
        K.tube("hul", [(2.6 * k, q * (.54 * (1 - max(0, k) ** 2.4) * (1 - .55 * max(0, -k) ** 5) + .02), .64 + .14 * k * k) for k in np.linspace(-1, 1, 24)], .035, MUST(), E)
    dk = [(2.55 * k, q * .52 * (1 - max(0, k) ** 2.4) * (1 - .55 * max(0, -k) ** 5), .62 + .14 * k * k) for k in np.linspace(-1, 1, 24) for q in (-1, 1)]
    K.mesh("dck", dk, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(23)], O.WOOD(1), E)
    hb(CREAM(), E, (-.35, 0, .86), (.55, .30, .24), bevel=.03)
    hb(O.WOOD(2), E, (-.35, 0, 1.12), (.62, .36, .025), bevel=.01)
    for i in range(4):
        cyl(O.BRASS(), E, (-.72 + .25 * i, -.31, .90), .065, .02, (PI / 2, 0, 0))
        cyl(glow("t_win", (1, .66, .24), 1.7), E, (-.72 + .25 * i, -.322, .90), .048, .01, (PI / 2, 0, 0))
    cyl(S0.TOM(), E, (.05, 0, 1.50), .17, .80)
    cyl(INK(), E, (.05, 0, 1.92), .18, .12)
    SL = []
    for x in (-1.45, 1.25):
        cyl(O.WOOD(1), E, (x, 0, 1.9), .045, 2.7)
        for zz, ww in ((2.85, .55), (1.95, .72)):
            cyl(O.WOOD(1), E, (x, 0, zz + .30), .022, 2 * ww, (PI / 2, 0, 0))
            c, d = np.meshgrid(np.linspace(-1, 1, 16), np.linspace(-1, 1, 12))
            SL.append((K.mesh("sal", np.zeros((16 * 12, 3)), OK.grid(16, 12), CANV(), E), x, zz, ww, c, d))
    K.tube("rig", [(2.6, 0, .95), (3.15, 0, 1.15)], .03, O.WOOD(1), E)
    for p, q in (((3.1, 0, 1.15), (1.25, 0, 3.2)), ((1.25, 0, 3.2), (-1.45, 0, 3.2)), ((-1.45, 0, 3.2), (-2.6, 0, .85))):
        K.tube("rig", [p, q], .008, INK(), E)

    def sails(t, k=.3):
        for o, x, zz, ww, c, d in SL:
            A.put(o, np.stack([x + .05 + k * (1 - c ** 2) * (1 - d ** 2) * (1 + .1 * math.sin(6 * t)) + .02 * np.sin(5 * d + 8 * t), ww * c, zz + .28 * d], -1).reshape(-1, 3))
    return E, sails


def s_ship(S, T):
    """The great ring runs over the sea, up to a steamer with sails: it lifts her like a carpet, the sails burst out with a bang, the bell rings by itself, and all hats fly off to the lee side."""
    P.air("ash44", 1.3)
    sea = Sea(amp=1.3)
    E, sails = _ship(.72)
    FK = [Z.folk(k, (x, -.18, .66), 0, .62) for k, x in (("captain", -1.55), ("sailor", .62), ("diver", 1.35))]
    for f in FK:
        f.R.parent = E
    PF = Puffs(14, (.20, .15, .10), .9)
    HT = [ball(CREAM(), None, (0, 0, -9), (.10, .10, .045)) for _ in range(5)]
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.40, emit=(1, .72, .34), es=.8)
    RG = [ring(WM, None, (0, 0, -9), 1., .0007) for _ in range(3)]
    keylight(1.15, (0, 3, 1.3))

    def anim(t, lt, u):
        c = .42
        d = max(0, u - c) * lt / max(u, 1e-6)
        rr_ = [8.0 * (u / c) - .9 * i + 7 * max(0, u - c) * 2 for i in range(3)]
        sea.put(t, [(-4.5, 14, q * 1.45, .22, 1.0) for q in rr_ if q > 0])
        for o, q in zip(RG, rr_):
            o.location = (-4.5, 14, .9) if q > .1 else (0, 0, -9)
            o.scale = (max(.01, 1.45 * q),) * 3
            o.rotation_euler = (0, 0, 0)
        hit = seg(u, c, c + .03)
        kick = hit * math.exp(-1.6 * d)
        E.location = (.35 + .35 * hit * (1 - math.exp(-2 * d)), 3.9, .05 + sea.at(.35, 3.9) + .25 * kick)
        E.rotation_euler = (-.30 * kick * math.cos(6 * d) + .03 * math.sin(1.5 * t), .10 * kick * math.sin(7 * d) + .03 * math.sin(1.9 * t), .80)
        sails(t, .16 + .42 * hit * (1 + .3 * kick * math.sin(30 * d)))
        PF.put(t, E.matrix_basis @ Vector((.05, 0, 2.0)), (-1.2 + 3.5 * hit, .2, .5), .26)
        for i, f in enumerate(FK):
            f.pose(t + i, look=(-.4 + .8 * hit, .2), wide=.7 + .7 * hit, brow=.3 + .8 * hit, yaw=-.3 * (1 - hit), nod=.05, tilt=.12 * kick * math.sin(20 * d + i), lean=0, talk=hit * .8, blink=9, a=(lerp(.30, .24, hit), lerp(-.3, -.12, hit), lerp(.8, 1.36, hit)), b=(lerp(-.30, -.24, hit), lerp(-.3, -.12, hit), lerp(.8, 1.36, hit)), bob=.01)
        for i, o in enumerate(HT):
            o.location = (-.9 + .6 * i + 2.8 * d, 3.6 - .2 * i, 1.55 + 1.5 * d - .9 * d * d + .2 * math.sin(3 * i)) if hit > 0 and 1.55 + 1.5 * d - .9 * d * d > .05 else (0, 0, -9)
            o.rotation_euler = (5 * d + i, 7 * d, 0)
        dolly(u, (-1.3, -1.5, 1.05), (.35, -1.1, 1.35), (.2, 3.9, 1.35), (.35, 3.9, 1.40), 23, (-.07, .07))
        return {}
    return anim


def s_ears(S, T):
    """Through Burghi's driving goggles: in both round glasses a row of sailors with their hands on their ears, mouths open, the pipe of one has fallen into the soup of another; Burghi pushes the goggles up and holds his own head."""
    P.air("ash44", 1.25)
    sea = Sea()
    hb(O.WOOD(1), None, (0, 4.2, .35), (3.4, .9, .06), bevel=.02)
    for i in range(12):
        cyl(O.WOOD(2), None, (-3.2 + .58 * i, 3.45, .70), .035, .70)
    cyl(O.WOOD(2), None, (0, 3.45, 1.06), .045, 6.8, (0, PI / 2, 0))
    FK = [Z.folk(k, (x, 4.15, .40), 0, .92) for k, x in (("sailor", -1.75), ("diver", -.85), ("captain", .05), ("mason", .95), ("sailor", 1.85))]
    b = T0.burghi()
    GG = K.empty("ggl", (0, 0, 0))
    for q in (-1, 1):
        ring(LEATHER(), GG, (q * .165, 0, 0), .150, .030, (PI / 2, 0, 0))
        g = cyl(K.pbr("t_ggl", (.80, .62, .28), .02, coat=1., alpha=.18), GG, (q * .165, 0, 0), .145, .01, (PI / 2, 0, 0))
        g.visible_shadow = False
    hb(LEATHER(), GG, (0, 0, 0), (.035, .02, .02), bevel=.005)
    PI_ = K.empty("pip", (0, 0, 0))
    cyl(O.WOOD(2), PI_, (0, 0, .03), .030, .07)
    K.tube("pip", [(0, 0, 0), (.08, 0, -.005), (.15, 0, .03)], .010, INK(), PI_)
    keylight(1.25, (0, 3, 1.4))

    def anim(t, lt, u):
        sea.put(t)
        for i, f in enumerate(FK):
            q = math.sin(9 * t + 1.7 * i)
            f.pose(t + i, look=(.5 * math.sin(3 * t + i), .3), wide=1.35, brow=1., yaw=.1 * math.sin(2 * t + i), nod=.05 * q, tilt=.10 * q, lean=.04 * q, talk=.6 + .4 * abs(q), blink=9, a=(.235, -.10, 1.38), b=(-.235, -.10, 1.38), bob=.02)
        f = seg(u, .15, .5)
        PI_.location = (-.62, 3.75, 1.75 - 1.0 * f * f)
        PI_.rotation_euler = (0, 7 * f, .3)
        up = ease(seg(u, .56, .70))
        bu(T, t, lt, b, .62, 2.0, .55 - .6 * up, z=.12, look=(-.4 * (1 - up), .2), wide=lerp(1., 1.4, up), brow=1. * up, tilt=.05 * math.sin(7 * t), arms=(lerp(2.3, 2.75, up), lerp(1.4, 2.75, up)), blink=lt - 1.)
        GG.location = Vector((-.15, 1.15, 1.42)).lerp(Vector((.56, 1.35, 1.98)), up)
        GG.rotation_euler = (0, .05 * math.sin(3 * t), .1)
        GG.scale = (1.9 - .9 * up,) * 3
        dolly(u, (-.35, -.60, 1.40), (.10, -.85, 1.50), (-.05, 3.0, 1.35), (.15, 3.0, 1.38), 25, (-.05, .05))
        return {}
    return anim


def s_log(S, T):
    """The captain's cabin: a lamp swings; an open log book, an ink pot that wanders over the table by itself; his pen writes line by line; a drop of ink falls, trembles in rings; Ziad stands behind him and reads along, holding his own ear."""
    P.air("town44", .8)
    for x in np.linspace(-6.4, 6.4, 33):
        hb(O.WOOD(1), None, (x, 5.0, 1.6), (.195, .04, 2.2), bevel=.012)
    for i in range(9):
        hb(O.WOOD(2), None, (0, -.6 + .7 * i, -.03), (6.5, .34, .03), bevel=.01)
    for x in (-1.75, 1.75):
        ring(O.BRASS(), None, (x, 4.93, 1.75), .36, .05, (PI / 2, 0, 0))
        cyl(glow("t_prt", (.95, .42, .12), .8), None, (x, 4.94, 1.75), .34, .02, (PI / 2, 0, 0))
    hb(O.WOOD(2), None, (0, 2.95, .74), (1.35, .55, .05), bevel=.02)
    hb(O.WOOD(1), None, (0, 3.5, .35), (.9, .05, .36), bevel=.02)
    BK = K.empty("log", (.05, 2.70, .80))
    BK.rotation_euler = (.12, 0, .06)
    hb(LEATHER(), BK, (0, 0, 0), (.56, .36, .015), bevel=.008)
    for q in (-1, 1):
        for j in range(4):
            hb(CREAM(), BK, (q * .27, 0, .018 + .008 * j), (.255 - .004 * j, .335, .004), (0, -q * .05, 0), .003)
    r = random.Random(4)
    for i in range(9):
        hb(INK(), BK, (-.27 + r.uniform(-.02, .02), .24 - .058 * i, .058), (r.uniform(.16, .21), .006, .001), bevel=0)
    LN = K.tube("wri", [(0, 0, 0)] * 260, .0045, INK(), BK)
    N = 260
    FU = []
    for i in range(N):
        f = i / (N - 1) * 3.999
        k, g = int(f), f - int(f)
        FU.append((.49 - .43 * g + .010 * math.sin(75 * g + k), .22 - .085 * k + .016 * math.sin(60 * g) * (.5 + .5 * math.sin(13 * g + 2 * k)), .060))
    cp = Z.folk("captain", (.10, 3.65, .02), 0, 1.0)
    z = T0.ziad()
    PN = K.empty("pen", (0, 0, 0))
    K.prim("cone", "pen", O.BRASS(), PN, loc=(0, 0, .03), rot=(PI, 0, 0), radius1=.010, radius2=.001, depth=.06, vertices=10)
    for i in range(7):
        ball(CREAM(), PN, (0, .006 * i, .09 + .045 * i), (.022 - .001 * i, .006, .034), (.15, 0, 0))
    IK = K.empty("ink", (0, 0, 0))
    V.lathe("ink", [(0, 0), (.075, 0), (.085, .05), (.045, .09), (.050, .11), (.032, .11), (.030, .06), (0, .05)], K.pbr("t_ing", (.05, .11, .085), .08, coat=1.), IK, n=40)
    LA = K.empty("lam", (0, 3.4, 3.2))
    cyl(O.BRASS(), LA, (0, 0, -.45), .012, .9)
    V.lathe("lam", [(.0, -.88), (.10, -.89), (.26, -1.02), (.25, -1.03), (0, -.92)], PETR(), LA, n=50)
    ball(glow("t_lmp", (1, .70, .30), 6.), LA, (0, 0, -1.02), .07)
    LL = K.light("POINT", (0, 0, -1.15), 95, (1, .72, .38), .10)
    LL.parent, LL.visible_glossy = LA, False
    keylight(.7, (0, 3, 1.2))

    def anim(t, lt, u):
        a = .16 * math.sin(1.9 * t)
        LA.rotation_euler = (.05 * math.sin(1.3 * t), a, 0)
        g = seg(u, .06, .92)
        k = max(2, int(g * (N - 1)))
        A.pts(LN, FU[:k] + [FU[k - 1]] * (N - k))
        p = BK.matrix_basis @ Vector(FU[k - 1])
        PN.location = p
        PN.rotation_euler = (-.55, .45 + .1 * math.sin(26 * t), 0)
        h = cp.R.matrix_basis.inverted() @ (p + Vector((.05, .12, .13)))
        cp.pose(t, look=(.1, -.8), wide=.7, brow=-.2, yaw=.05, nod=.22, tilt=.05 * math.sin(1.3 * t), lean=.12, talk=0, blink=lt - 1.1, a=tuple(h), b=(-.34, -.62, .86), bob=.005)
        IK.location = (-.82 + .10 * math.sin(1.9 * t - .4), 2.75, .79)
        z.location = (-1.02, 3.62, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.15, -.10, 1.60, .1, .9), 1, yaw=.45, pitch=.15, brows=.9, tilt=.06, blink=lt - .8)
        dolly(u, (.75, -.10, 1.75), (-.15, -.25, 1.95), (.05, 3.1, 1.12), (.02, 3.1, 1.15), 25, (.05, -.05))
        return {}
    return anim


def s_nails(S, T):
    """Burghi feels at the sides of his head: where others have ears he has two nails; he unscrews one, looks at it, holds it out towards us; without it a small spring jumps out, and he quickly plugs the hole with the nail again."""
    P.air("ash44", 1.25)
    sea, c = Sea(), clouds(8, 6, col=(.50, .36, .20))
    b = T0.burghi()
    H_ = bpy.data.objects["b_head"]
    NL = []
    for q in (-1, 1):
        E = K.empty("nal", (q * .31, .02, .03), H_)
        E.rotation_euler = (0, q * PI / 2, 0)
        cyl(IRON(), E, (0, 0, .0), .018, .16)
        cyl(IRON(), E, (0, 0, .085), .055, .018, n=30)
        NL.append(E)
    FR = K.empty("nlf", (0, 0, -9))
    cyl(IRON(), FR, (0, 0, 0), .018, .16)
    cyl(IRON(), FR, (0, 0, .085), .055, .018, n=30)
    K.prim("cone", "nlf", IRON(), FR, loc=(0, 0, -.11), rot=(PI, 0, 0), radius1=.018, radius2=.001, depth=.06, vertices=16)
    SG = K.tube("spr", [(0, 0, 0)] * 40, .009, O.BRASS(), H_)
    tx = Taxi(1.)
    b.parent = tx.E
    keylight(1.3, (0, 2.6, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        tx.put(t, (0, 2.75, .10 + .03 * math.sin(2 * t)), .12, 0, .03 * math.sin(1.7 * t), .12, puff=False, km=60)
        out = seg(u, .34, .42) * (1 - seg(u, .82, .88))
        NL[1].scale = (1 if out < .02 else .0001,) * 3
        if out >= .02:
            NL[1].location.x = 0
        else:
            NL[1].location.x = .31
        p0 = Vector((.42, 2.45, 1.55))
        p1 = Vector((.40, 1.35, 1.62))
        k = ease(seg(u, .40, .54)) * (1 - ease(seg(u, .72, .84)))
        FR.location = p0.lerp(p1, k) if out > .02 else (0, 0, -9)
        FR.rotation_euler = (.6 * k, PI / 2 + .3 * math.sin(4 * t), .4 * t)
        L_ = .30 * seg(u, .44, .47) * (1 + .3 * math.sin(30 * t) * math.exp(-8 * max(0, u - .46))) * (out > .02) + .001
        A.pts(SG, [(.27 + L_ * i / 39, .02 + .035 * math.cos(i * .95), .06 + .035 * math.sin(i * .95)) for i in range(40)])
        bu(T, t, lt, b, 0, -.16, -.08, z=.13, look=(.6 * out, 0), wide=lerp(.9, 1.4, out), brow=lerp(.2, 1.1, out), tilt=.06 * math.sin(3 * t) - .08 * out, arms=(2.7 - 1.2 * out, lerp(2.75, 2.0, k)), blink=lt - 1.)
        dolly(u, (.30, -.55, 1.55), (-.10, -.15, 1.62), (.02, 2.7, 1.42), (.05, 2.7, 1.45), 28, (.05, -.05))
        return {}
    return anim


def s_crew(S, T):
    """The sick bay under deck: a long row of hammocks; in every one a sailor with a cream bandage round the head like a nut; one shouts to the other, nobody understands; one plays a trumpet, and the neighbours smile; Ziad carries tea."""
    P.air("town44", .85)
    for x in np.linspace(-6.4, 6.4, 33):
        hb(O.WOOD(1), None, (x, 7.4, 1.6), (.195, .04, 2.6), bevel=.012)
    for i in range(8):
        hb(O.WOOD(2), None, (0, .8 + .85 * i, -.03), (6.5, .41, .03), bevel=.01)
    for y in (2.4, 4.2, 6.0):
        for q in (-1, 1):
            cyl(O.WOOD(2), None, (q * 1.95, y, 1.6), .07, 3.4)
            cyl(O.WOOD(2), None, (q * .28, y, 1.6), .06, 3.4)
    FK, HM = [], []
    kinds = ("sailor", "mason", "diver", "clerk1", "sailor", "mason")
    n = 0
    bd = K.pbr("t_bnd", (.74, .66, .46), .95, bump=.8, bscale=40)
    for y in (3.1, 4.9, 6.4):
        for q in (-1, 1):
            f = Z.folk(kinds[n], (0, 0, 0), 0, .80)
            for j in range(4):
                ring(bd, f.H, (0, .02, .02 + .055 * j), .275 - .012 * j, .040, (.10 * (-1) ** j, .06, 0))
            c, d = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(-1, 1, 12))
            h = K.mesh("ham", np.zeros((24 * 12, 3)), OK.grid(24, 12), CANV(), None)
            RP = [K.tube("rop", [(0, 0, 0)] * 2, .012, INK(), None) for _ in range(2)]
            FK.append((f, q, y, n))
            HM.append((h, c, d, RP))
            n += 1
    z = T0.ziad()
    TR = K.empty("tra", (0, 0, 0))
    hb(O.BRASS(), TR, (0, 0, 0), (.26, .17, .010), bevel=.005)
    for x in (-.15, 0, .15):
        V.lathe("cup", [(0, .01), (.035, .01), (.045, .08), (.040, .08), (.030, .02), (0, .02)], CREAM(), TR, n=24).location = (x, 0, 0)
    LM = K.light("POINT", (0, 3.9, 2.7), 60, (1, .70, .36), .15)
    LM.visible_glossy = False
    keylight(.9, (0, 3.4, 1.2))

    def anim(t, lt, u):
        for (f, q, y, i), (h, c, d, RP) in zip(FK, HM):
            sw = .10 * math.sin(1.7 * t + .3 * i)
            x = q * 1.12 + sw
            zz = .62
            A.put(h, np.stack([x + .78 * c, y + .34 * d + 0 * c, zz + .42 * c ** 2 + .14 * d ** 2], -1).reshape(-1, 3))
            for o, e in zip(RP, (-1, 1)):
                A.pts(o, [(x + .78 * e, y, zz + .42), (q * 1.12 + .84 * e, y, 1.75)])
            f.R.location = (x, y + .02, zz - .10)
            f.R.rotation_euler = (0, sw * .5, 0)
            g = math.sin(3 * t + 2.1 * i)
            f.pose(t + i, look=(-q * .7, 0), wide=.9 + .2 * g, brow=.6, yaw=-q * .5 * max(0, g), nod=.05, tilt=.08 * g, lean=0, talk=max(0, math.sin(8 * t + 2 * i)) * (g > 0), blink=(t + .7 * i) % 3 - 1, a=(.32, -.30, .70 + .30 * max(0, g)), b=(-.32, -.30, .66), bob=0)
        y = lerp(2.1, 2.7, u)
        z.location = (.02, y, 0)
        s_ = .05 * abs(math.sin(5 * lt))
        zi(T, t, z, (.26, -.46, 1.06 + s_ * .3, .0, 1.), (-.26, -.46, 1.06 + s_ * .3, .0, 1.), 1, yaw=.6 * math.sin(1.1 * t), brows=.9, blink=lt - .8)
        TR.location, TR.rotation_euler = (.02, y - .52, 1.09 + s_ * .3), (.03 * math.sin(4 * t), .04 * math.sin(3 * t), 0)
        dolly(u, (.55, -1.2, 1.75), (-.35, -.85, 1.55), (0, 4, 1.05), (0, 4, 1.10), 23, (.05, -.05))
        return {}
    return anim


def s_hush(S, T):
    """Burghi, very polite, a claw at his mouth, holds up a small cushion for the passenger to speak into; the passenger nods, takes breath most carefully, whispers: and the cushion shoots through the picture, all its feathers fall like snow on the taxi."""
    P.air("ash44", 1.3)
    sea, c = Sea(), clouds(8, 3, col=(.50, .36, .20))
    tr = Trip(T)
    CU = ball(K.pbr("t_cus", (.10, .22, .085), .8, bump=.4, bscale=22), None, (0, 0, 0), (.26, .10, .20))
    r = random.Random(4)
    FE = [(ball(CREAM(), None, (0, 0, -9), (.040, .008, .018)), r.uniform(-1.8, 1.8), r.uniform(1.4, 3.6), r.random(), r.uniform(0, 6)) for _ in range(90)]
    WM = K.pbr("t_wav", (1, .84, .52), .5, alpha=.45, emit=(1, .72, .34), es=.9)
    RG = [ring(WM, None, (0, 0, -9), 1., .035) for _ in range(3)]
    keylight(1.25, (0, 2.9, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        q = .68
        i_ = ease(seg(u, .40, q - .02)) * (1 - seg(u, q, q + .02))
        o_ = seg(u, q, q + .02)
        d = max(0, u - q) * lt / max(u, 1e-6)
        k = o_ * math.exp(-3 * d)
        tr.put(t, lt, (.1, 3.1, .22), -.12, -.10 * k, 0, .10, km=61, puff=False, bm=dict(loc=(.10, 1.0, .5), s=1.12 * (1 + .10 * i_), look=(-.5, -.4), wide=.9, brow=.9 - 1.4 * k, jaw=.02 + .30 * k, amp=.4 + 1.5 * k),
               b=dict(look=(.4, .5 * (1 - o_)), wide=lerp(.8, 1.45, o_), brow=lerp(.7, 1.1, o_), tilt=.10 * math.sin(2 * t) * (1 - o_) + .2 * k * math.sin(30 * d), arms=(lerp(2.35, 2.7, o_), lerp(2.3, 1.9, o_))), bp=(-.50, -.10, .75 - .9 * o_), zk=dict(yaw=-.45 * (1 - o_), brows=1.))
        a = Vector((-.12, 2.72, 1.62))
        CU.location = a if d == 0 else a + Vector((-1.6 * d, -4.6 * d, .9 * d))
        CU.rotation_euler = (9 * d, 6 * d, .1 * math.sin(3 * t))
        for i, o in enumerate(RG):
            e = max(0, d - .10 * i)
            o.location = (-.05, 2.6 - 2.4 * e, 1.66) if e > 0 else (0, 0, -9)
            o.scale = (.12 + 1.5 * e,) * 3
            o.rotation_euler = (PI / 2, 0, 0)
        for o, x, y, p, w in FE:
            f = max(0, d - .25 * p)
            o.location = (x * min(1, 1.6 * f) + .15 * math.sin(3 * t + w), y, 1.7 + 1.3 * min(1, 2 * f) * p + .5 - .75 * f) if f > 0 and 2.2 + 1.3 * p - .75 * f > .1 else (0, 0, -9)
            o.rotation_euler = (2 * t + w, 1.5 * math.sin(2 * t + w), w)
        dolly(u, (-.85, -1.0, 1.55), (.30, -1.15, 1.60), (.0, 3.2, 1.40), (.02, 3.2, 1.45), 26, (-.05, .05))
        return {}
    return anim


def s_limit(S, T):
    """On the wing Ziad has set up a glass tube as high as a man, filled with golden sand that jumps to the rhythm: low waves, higher ones, still higher; at a red mark the wave's trough touches the ground: there is nothing left to take away; the glass cracks."""
    P.air("nit44", 1.25)
    sea = Sea(SEA44(1))
    stars(120, 5)
    hb(MUST(), None, (.1, 3.0, -.02), (2.1, .6, .06), bevel=.04)
    n = 70
    BX = [(-.45 + 1.9 * i / (n - 1)) for i in range(n)]
    SA = [hb(K.pbr("t_snd", (.72, .44, .12), .6, coat=.3), None, (x, 2.95, .5), (.0128, .11, .4), bevel=0) for x in BX]
    g = hb(K.pbr("t_gls", (.72, .78, .58), .03, coat=1., alpha=.13), None, (.5, 2.95, 1.12), (1.02, .16, 1.06), bevel=.02)
    g.visible_shadow = False
    for zz in (.09, 2.18):
        hb(O.BRASS(), None, (.5, 2.95, zz), (1.06, .19, .035), bevel=.012)
    for q in (-1, 1):
        cyl(O.BRASS(), None, (.5 + q * 1.04, 2.95, 1.13), .035, 2.1)
    hb(glow("t_red", (1, .17, .030), 1.4), None, (.5, 2.77, 1.98), (1.02, .006, .012), bevel=0)
    CR = [K.tube("crk", [(1.05 + .10 * math.cos(a), 2.775, 1.45 + .10 * math.sin(a)), (1.05 + .30 * math.cos(a + .2), 2.775, 1.45 + .30 * math.sin(a + .2)), (1.05 + .55 * math.cos(a), 2.775, 1.45 + .55 * math.sin(a))], .008, CREAM(), None, [1, .7, .2]) for a in (.3, 1.3, 2.4, 3.5, 4.4, 5.5)]
    z = T0.ziad()
    bm = T0.Boom()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        am = lerp(.10, 1.0, seg(u, .08, .74) ** 1.3)
        for o, x in zip(SA, BX):
            h = .98 + .92 * am * math.sin(4.6 * x - 6 * t)
            h = max(.02, h)
            o.location.z = .12 + h / 2
            o.scale.z = h / 2
        on = seg(u, .76, .78)
        for o in CR:
            o.location = (0, 0, 0) if on > 0 else (0, 0, -30)
        z.location = (-1.30, 2.75, .05)
        zi(T, t, z, (.48, -.24, 1.05 + .65 * am, .4, .3), (-.24, -.30, 1.08, -.1, .1), 1, yaw=.45, pitch=-.12 * am, brows=.8 + .3 * on, lean=-.08 * on, blink=lt - .8)
        bm.put(t, (2.75, 5.2, .1), 1.5, -.45, look=(-.6, -.1), wide=.9, brow=.9, jaw=.6 * am, amp=1.6 * am, blink=lt - 1.6)
        dolly(u, (-.75, -1.0, 1.25), (.45, -.85, 1.50), (.10, 3., 1.18), (.12, 3., 1.22), 24, (-.05, .05))
        return {}
    return anim


def s_beads(S, T):
    """Burghi in front of an abacus as big as a door, whose beads are the air: he pushes the first gently: they nudge each other, knock, knock; he pushes with all his might: they stick together in one thick bar, jump off the wires and roll over him."""
    P.air("ash44", 1.25)
    sea = Sea()
    hb(MUST(), None, (0, 3.0, -.02), (2.4, .7, .06), bevel=.04)
    for x in (-1.75, 1.75):
        hb(O.WOOD(1), None, (x, 3.2, 1.10), (.07, .09, 1.10), bevel=.02)
    ROW = (.55, 1.05, 1.55, 2.02)
    for zz in ROW:
        cyl(O.BRASS(), None, (0, 3.2, zz), .014, 3.5, (0, PI / 2, 0))
    m = [K.pbr("t_bd%d" % i, c, .2, coat=1.) for i, c in enumerate(((.78, .25, .050), (.70, .42, .060), (.055, .22, .15), (.62, .52, .30)))]
    N = 11
    BD = [[ball(m[(i + j) % 4], None, (0, 3.2, zz), (.115, .17, .17)) for i in range(N)] for j, zz in enumerate(ROW)]
    b = T0.burghi()
    r = random.Random(4)
    V_ = [[(r.uniform(.4, 2.6), r.uniform(-3.4, -.8), r.uniform(.5, 2.4)) for _ in range(N)] for _ in ROW]
    keylight(1.3, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        q = .66
        d = max(0, u - q) * lt / max(u, 1e-6)
        for j, zz in enumerate(ROW):
            for i in range(N):
                x0 = -1.45 + .29 * i
                p = lt * 1.6 % 1.5 if u < .46 else 9
                wv = .13 * math.exp(-((x0 + 1.5 - 2.9 * p) / .30) ** 2)
                k = ease(seg(u, .48, q))                                                   # they stick together
                x = lerp(x0 + wv, .30 + .235 * (i - 3), k)
                o = BD[j][i]
                if d > 0:
                    vx, vy, vz = V_[j][i]
                    zq = zz + vz * d - 2.6 * d * d
                    o.location = (.30 + .235 * (i - 3) + vx * d * .5, 3.2 + vy * d, max(.12, zq) if 3.2 + vy * d > .4 else -9)
                else:
                    o.location = (x, 3.2, zz)
        ps = ease(seg(u, .48, q))
        hit = seg(u, q, q + .05)
        x = -2.05 + .55 * ps
        bu(T, t, lt, b, x, 2.65, lerp(.95, -.1, hit), z=.05, look=(.6 * (1 - hit), .1), wide=lerp(.9, 1.45, hit), brow=lerp(-.8 * ps, 1.1, hit), tilt=.16 * ps * (1 - hit) + .2 * hit * math.sin(20 * d) * math.exp(-2 * d), arms=(lerp(1.35, 2.7, hit), lerp(1.75 + .15 * math.sin(4.2 * lt * PI) * (ps == 0), 2.7, hit)), blink=lt - 1.)
        dolly(u, (.75, -1.2, 1.30), (-.35, -1.35, 1.55), (-.10, 3.1, 1.12), (-.10, 3.1, 1.15), 24, (.06, -.05))
        return {}
    return anim


def s_wall(S, T):
    """A wall comes over the sea, high as the picture and clear as glass, one can only see it because the sea bends behind it: before it roll chairs, a barrel, a boat, umbrellas, a cow in flight; the taxi before them all, flat on the water, and Ziad shouts over his shoulder."""
    P.air("ash44", 1.3)
    sea = Sea(amp=1.5)
    n, m = 60, 40
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    gm = K.pbr("t_awl", (.86, .66, .36), .05, coat=1., alpha=.16, emit=(1, .72, .34), es=.20, bump=.6, bscale=2)
    WL = [K.mesh("awl", np.zeros((n * m, 3)), OK.grid(n, m), gm, None) for _ in range(2)]
    for o in WL:
        o.visible_shadow = False
    ED = K.tube("awe", [(0, 0, 0)] * 40, .05, K.pbr("t_awe", (1, .84, .52), .5, alpha=.6, emit=(1, .72, .34), es=1.), None)
    tr = Trip(T)
    TH = []
    r = random.Random(6)
    for i in range(16):
        E = K.empty("thg", (0, 0, 0))
        k = i % 4
        if k == 0:                                                                         # a barrel
            V.lathe("brl", [(0, -.28), (.17, -.28), (.22, 0), (.17, .28), (0, .28)], O.WOOD(1), E, n=30)
            for h in (-.15, .15):
                ring(IRON(), E, (0, 0, h), .208, .014)
        elif k == 1:                                                                       # a chair
            hb(O.WOOD(2), E, (0, 0, 0), (.18, .18, .02), bevel=.01)
            hb(O.WOOD(2), E, (0, .17, .26), (.18, .02, .22), bevel=.01)
            for a in (-.15, .15):
                for c in (-.15, .15):
                    cyl(O.WOOD(2), E, (a, c, -.18), .02, .34)
        elif k == 2:                                                                       # an umbrella
            V.lathe("umb", [(.45, 0), (.36, .13), (.20, .22), (0, .26)], (S0.TOM(), PETR(), MUST())[i // 4 % 3], E, n=40, wave=.05, k=8)
            cyl(O.WOOD(1), E, (0, 0, -.12), .012, .70)
        else:                                                                              # a crate
            hb(O.WOOD(0), E, (0, 0, 0), (.20, .20, .20), bevel=.015)
        TH.append((E, r.uniform(-2.8, 2.8), r.uniform(.3, 2.6), r.uniform(0, 1.6), r.uniform(1, 5)))
    keylight(1.2, (0, 3, 1.4))

    def anim(t, lt, u):
        yw = lerp(14., 5.2, u ** .8)
        sea.put(t * 1.3, [(0, yw + 30, 30, .35, .9)])
        for q, o in enumerate(WL):
            y = yw + .5 * q + .35 * np.sin(2.3 * X + 1.2 * t) * Z_ + .9 * X ** 2
            A.put(o, np.stack([9.5 * X, y - 1.1 * np.sin(PI * Z_ ** 1.4) * .5, -.2 + 4.9 * Z_ + .12 * np.sin(5 * X + 4 * t) * Z_], -1).reshape(-1, 3))
        A.pts(ED, [(9.5 * a, yw + .35 * math.sin(2.3 * a + 1.2 * t) + .9 * a * a, 4.7 + .12 * math.sin(5 * a + 4 * t)) for a in np.linspace(-1, 1, 40)])
        for E, x, h, p, w in TH:
            E.location = (x + .3 * math.sin(2 * t + w), yw - 1.0 - p, .25 + h * abs(math.sin(1.4 * t + w)))
            E.rotation_euler = (3 * t + w, 2.2 * t, w)
        tr.put(t, lt, (.05 + .10 * math.sin(2 * t), 3.0, .32 + .12 * u), .05, -.05, .08 * math.sin(2.6 * t), .55, km=62 + 30 * u, speed=3.5, bm=dict(loc=(0, 1.0, .5), s=1.05, look=(.6, .3), wide=1.3, brow=1., jaw=.2, amp=1.2),
               b=dict(look=(0, .1), wide=1.35, brow=.9, tilt=.06 * math.sin(11 * t)), zl=(.36, -.10, 1.40, .5, .5), zk=dict(yaw=-.75 + .3 * u, brows=1.))
        dolly(u, (-.65, -1.5, 1.25), (.30, -1.55, 1.45), (0, 3.4, 1.35), (.05, 3.4, 1.60), 22, (-.08, .07))
        return {}
    return anim
