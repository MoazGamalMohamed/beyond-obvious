"""FILM 47, scene 14: the bravest word.

Lines: 0 B we have found her! the princess is a cloud! put the shoe on her! | 1 Z slowly, Burghi! this is a good idea... and no proof! | 2 B then who is she? a princess from a far planet? | 3 Z we do not know that either! one time is not enough! | 4 B and what did the owner of the red pen say? | 5 Z first he said... maybe she is from Earth! then he said years later... maybe she is from there! | 6 B a great scientist... and he changes his mind?! | 7 Z that is science! and the bravest word in it... I do not know! | 8 B I do not know! I have said it... and I am still alive!"""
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
    import ballkit as B0
    from ballkit import BigEar, CAPE, Cloud, Comet, GILD, Guests, HERS, Lady, MARB, Oven, Pulsar, Sat, Scrap, Shoe, coach, column, crown, cushion, floor47, foot, palace, prince, printout, six, stairs
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dress)), dict(t0=w(1) - .3, f=live(s_brake)), dict(t0=w(2) - .3, f=live(s_veil)), dict(t0=w(3) - .3, f=live(s_once)),
            dict(t0=w(4) - .3, f=live(s_pen)), dict(t0=w(5) - .3, f=live(s_mind)), dict(t0=w(6) - .3, f=live(s_turn)), dict(t0=w(7) - .3, f=live(s_dive)),
            dict(t0=w(8) - .3, f=live(s_alive))]


def s_dress(S, T):
    """A wedding tailor's shop at night among the stars: Burghi has dressed the cloud: a crown, a veil of lace, a pearl chain, a bouquet; he tries to push the shoe onto it: his arm goes straight through and out on the other side; again; the cloud blushes."""
    P.air("ball47", 1.2)
    stars(260, 281)
    floor47()
    CL = Cloud(21, 34)
    ey = Eyes(None, (0, 0, 0), 1.0)
    CR = K.empty("crc", (0, 0, 0))
    crown(CR, .95)
    PE = [ball(CREAM(), None, (0, 0, -9), .035) for _ in range(15)]
    for q in (-1, 1):
        E = K.empty("dmy", (q * 2.05, 5.4, 0))
        V.lathe("dmy", [(0, 1.25), (.05, 1.22), (.07, 1.12), (.20, 1.02), (.14, .75), (.22, .55), (.20, .50), (0, .5)], (CAPE(), PETR())[q > 0], E, n=50)
        cyl(O.WOOD(0), E, (0, 0, .28), .025, .5)
        cyl(O.WOOD(0), E, (0, 0, .03), .18, .04)
        K.tube("tpe", [(.18, -.14, 1.04), (.10, -.24, .8), (.16, -.22, .45)], .016, MUST(), E)
    b = prince()
    sh = Shoe()
    BQ = K.empty("bqt", (1.35, 4.2, 1.05))
    for i in range(9):
        a = 2.4 * i
        ball((S0.TOM(), MUST(), CREAM())[i % 3], BQ, (.09 * math.cos(a) * (i / 9) ** .5, -.02, .09 * math.sin(a) * (i / 9) ** .5 + .05), .042)
        K.tube("bqs", [(.05 * math.cos(a), 0, .03), (0, 0, -.16)], .007, GREEN(i), BQ)
    PF = Puffs(8, (.24, .33, .26), .07)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = Vector((.62, 4.4, 1.22 + .03 * math.sin(2 * t)))
        CL.put(t, tuple(c), .66, .10 + .22 * seg(u, .55, .75))
        ey.E.location = c + Vector((0, -.56, .06))
        ey.put(look=(-.6, -.3), wide=1.1 + .4 * seg(u, .5, .6), blink=lt - 1.3, brow=1.0)
        CR.location, CR.rotation_euler = c + Vector((.02, -.10, .42)), (0, .08 * math.sin(3 * t), 0)
        for i, o in enumerate(PE):
            a = PI * (1.12 + .76 * i / 14)
            o.location = c + Vector((.52 * math.cos(a), -.60, .30 * math.sin(a) + .02))
        BQ.location = c + Vector((.62, -.42, -.10 + .03 * math.sin(4 * t)))
        k = (math.sin(PI * seg(u, .22, .44)) + math.sin(PI * seg(u, .48, .72)))
        bu(T, t, lt, b, lerp(-.78, -.42, k), 3.6, .85, look=(.6, -.2), wide=lerp(1.1, 1.6, seg(u, .72, .78)), brow=lerp(.8, 1.3, seg(u, .7, .78)), tilt=.14 * k + .04 * math.sin(4 * t), arms=(1.8, 1.95), blink=lt - 1.9)
        sh.put((lerp(-.18, .95, k), lerp(3.42, 3.72, k), lerp(1.0, .98, k)), (0, 0, -.6), .95, (3 * t) % 7)
        PF.put(t, (.62, 3.8, 1.0), (0, 0, .2), .25 * k)
        dolly(u, (-.35, .15, 1.15), (.20, -.35, 1.40), (.08, 4.2, 1.12), (.12, 4.2, 1.10), 27, (.05, -.05))
        return {}
    return anim


def s_brake(S, T):
    """The coach with the cloud on its roof races to the wedding: before it a barrier comes down, a red lamp, Ziad in a signalman's cap with a flag; the wheels dig in; the sign on the barrier: a balance with one pan empty; the coach stands on its nose, falls back."""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    hb(K.pbr("b_rod", (.40, .28, .13), .9, bump=.5, bscale=20), None, (0, 4.4, .02), (9, .75, .03), bevel=0)
    CT = K.empty("cht", (0, 0, 0))
    CT.rotation_euler = (0, 0, 0)
    E, WS = coach(CT, (0, 0, 0), 1.0)
    CL = Cloud(22, 26)
    CR = K.empty("crc", (0, 0, 0))
    crown(CR, .8)
    PO = K.empty("bar", (-.35, 3.85, 0))
    cyl(IRON(), PO, (0, 0, .50), .05, 1.0)
    cyl(STONE(), PO, (0, 0, .06), .15, .12)
    BM = K.empty("bbm", (0, -.02, .95), PO)
    for i in range(7):
        hb((S0.TOM(), CREAM())[i % 2], BM, (.0, .12 + .24 * i, 0), (.035, .12, .045), bevel=.004)
    lm = K.pbr("b_rl", (.40, .03, .01), .3, emit=(1, .10, .02), es=.001)
    ball(lm, PO, (0, -.03, 1.10), .075)
    BS = K.empty("bls", (-1.75, 4.9, 0))
    cyl(GILD(), BS, (0, 0, .55), .028, 1.1)
    cyl(GILD(), BS, (0, 0, .03), .22, .05)
    B2 = K.empty("bl2", (0, 0, 1.10), BS)
    cyl(GILD(), B2, (0, 0, 0), .018, .90, (0, PI / 2, 0))
    for q in (-1, 1):
        cyl(GILD(), B2, (q * .43, 0, -.32), .15, .02, n=50)
        for s in (-1, 1):
            K.tube("blc", [(q * .43 + s * .13, 0, -.32), (q * .43, 0, 0)], .004, GILD(), B2)
    ball(glow("b_nt1", (1, .70, .24), 2.2), B2, (-.43, 0, -.23), .07)
    b = prince()
    z = B0.ziad((-1.12, 3.40, 0))
    FL = K.empty("flg", (0, 0, 0))
    cyl(O.WOOD(0), FL, (0, 0, .14), .012, .50)
    hb(S0.TOM(), FL, (-.15, 0, .28), (.15, .004, .10), bevel=.002)
    PF = Puffs(16, (.62, .46, .24), .13)
    keylight(1.2, (0, 2.8, 1.3))
    assert E

    def anim(t, lt, u):
        k = seg(u, .0, .34)
        x = lerp(4.6, .92, 1 - (1 - k) ** 2)
        st = math.sin(PI * seg(u, .30, .54))
        CT.location, CT.rotation_euler = (x, 4.5, .05 * (1 - k) * abs(math.sin(14 * t)) + .10 * st), (0, -.30 * st, 0)
        for w_ in WS:
            w_.rotation_euler = (w_.rotation_euler[0], -x / .25, w_.rotation_euler[2])
        c = Vector((x + .12 - .42 * st, 4.5, 1.72 + .12 * st))
        CL.put(t, tuple(c), .40, .15)
        CR.location = c + Vector((-.25 * st, 0, .27 + .15 * st))
        bu(T, t, lt, b, x - .46 - .28 * st, 4.05, -.55, z=.62 + .10 * st, look=(-.5, 0), wide=1.2 + .5 * seg(u, .28, .36), brow=lerp(.6, 1.3, st), tilt=-.24 * st, arms=(2.0 + .6 * st, 2.0 + .5 * st), blink=lt - 2.4)
        BM.rotation_euler = (1.35 * (1 - ease(seg(u, .10, .24))) + .06 * math.sin(20 * t) * math.exp(-8 * max(0, u - .24)) * (u > .24), 0, 0)
        lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.4 * (math.sin(10 * t) > 0) * (u > .08)
        B2.rotation_euler = (0, -.22 + .03 * math.sin(3 * t), 0)
        PF.put(t, (x - .4, 4.2, .1), (-.3, 0, .15), .8 * st)
        g = seg(u, .58, .68)
        w = math.sin(9 * t) * (1 - g)
        zi(T, t, z, (lerp(.42, .30, g), lerp(-.16, -.30, g), lerp(1.42 + .10 * w, 1.02, g), .1, .3), (lerp(-.28, -.42, g), -.22, lerp(1.0, 1.22, g), -.1, .3), 1, yaw=lerp(.7, .25, g), brows=lerp(1.0, .6, g), blink=lt - 1.7)
        FL.location, FL.rotation_euler = Vector(z.location) + Vector((lerp(.44, .32, g), -.22, lerp(1.45 + .10 * w, 1.02, g))), (0, .5 * w, 0)
        dolly(u, (-.55, -.45, 1.05), (.15, -.65, 1.45), (.0, 4.2, 1.02), (-.02, 4.2, 1.05), 25, (.06, -.05))
        return {}
    return anim


def s_veil(S, T):
    """What Burghi dreams of: a far planet's balcony with three moons, a green princess with six arms and six golden shoes, one foot bare; she waves with all; he below with a rose, climbs a ladder of light; at the top: she is a cardboard figure."""
    P.air("nite47", 1.25)
    stars(360, 283)
    ground((.30, .22, .10), (.24, .16, .07), amp=.04)
    for x, zz, s, m in ((-1.9, 3.4, .42, CREAM()), (2.6, 4.2, .30, MUST()), (-.4, 4.6, .20, BRICK())):
        ball(m, None, (x, 12, zz), s)
    TW = K.empty("twr", (.75, 5.0, 0))
    V.lathe("twr", [(.75, 0), (.62, .5), (.58, 1.1), (.80, 1.22), (.82, 1.30), (0, 1.30)], MARB(1), TW, n=80)
    for i in range(16):
        a = 2 * PI * i / 16
        V.lathe("bls", [(.02, 0), (.045, .10), (.02, .2), (.04, .3)], GILD(), TW, n=16).location = (.72 * math.cos(a), .72 * math.sin(a), 1.30)
    ring(GILD(), TW, (0, 0, 1.62), .74, .030)
    PR = K.empty("grp", (0, .1, 1.30), TW)
    g = GREEN(1)
    dr = (S0.TOM(), GILD())
    v = [(0, 0), (.38, .0), (.30, .25), (.13, .58), (.17, .72), (.10, .82)]
    hb(K.pbr("b_crd", (.50, .34, .16), .9), PR, (0, .05, .55), (.05, .012, .55), bevel=.002)
    O1 = V.lathe("drs", v, dr[0], PR, n=60)
    O1.scale = (1, .08, 1)
    ball(g, PR, (0, -.02, 1.0), (.20, .025, .19))
    for q in (-1, 1):
        for j in range(3):
            K.tube("arm", [(q * .12, -.03, .72 - .07 * j), (q * (.32 + .05 * j), -.035, .84 - .20 * j), (q * (.44 - .02 * j), -.035, 1.02 - .28 * j)], .024, g, PR)
        ball(CREAM(), PR, (q * .07, -.05, 1.03), (.055, .008, .065))
        ball(INK(), PR, (q * .07 - .01, -.060, 1.02), (.022, .005, .028))
    K.tube("smi", [(-.06, -.052, .92), (0, -.054, .895), (.06, -.052, .92)], .010, S0.TOM(), PR)
    cr = K.empty("crp", (0, -.03, 1.16), PR)
    for i in range(5):
        K.prim("cone", "cpk", GILD(), cr, loc=(-.12 + .06 * i, 0, .05), radius1=.035, radius2=.002, depth=.12, vertices=8)
    b = prince()
    RS = K.empty("rse", (0, 0, 0))
    K.tube("rst", [(0, 0, 0), (.01, 0, .18), (0, 0, .32)], .008, GREEN(2), RS)
    ball(S0.TOM(), RS, (0, 0, .35), (.045, .045, .05))
    LD = [cyl(HERS(), None, (0, 0, -9), .020, .44, (0, PI / 2, 0)) for _ in range(8)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dp = .10 * math.sin(3 * t)
        turn = ease(seg(u, .74, .88))
        PR.rotation_euler = (0, .05 * math.sin(4 * t), dp + 1.35 * turn)
        k = ease(seg(u, .22, .70))
        for i, o in enumerate(LD):
            e = seg(u, .06 + .02 * i, .12 + .02 * i)
            o.location = (-.22 + .02 * i, 4.05 + .03 * i, .15 + .17 * i) if e > 0 else (0, 0, -9)
        n = 5 * k
        bu(T, t, lt, b, lerp(-.80, -.25, seg(u, .14, .26)), lerp(3.55, 3.95, k), lerp(.8, .85, k), z=.92 * k + .06 * abs(math.sin(PI * n)), look=(.6, lerp(.7, .1, k)), wide=lerp(1.0, 1.7, turn), brow=lerp(1.0, 1.4, turn), tilt=.06 * math.sin(3 * t), arms=(2.0, 2.4 - .5 * turn), blink=lt - 1.8)
        h = Vector(b.location) + Vector((.42, -.26, 1.18 - .12 * turn))
        RS.location, RS.rotation_euler = h, (0, .25 + 1.6 * turn, 0)
        dolly(u, (-.55, -.55, 1.05), (.15, -.15, 1.85), (.05, 4.6, 1.35), (.22, 4.6, 1.72), 26, (.05, -.05))
        return {}
    return anim


def s_once(S, T):
    """A darts hall: on the board's middle sticks one golden dart; Ziad draws with chalk through that one point: a line, a circle, a cat, a tree, a fish: all pass through it, all fit; he shrugs, the chalk crumbles; the board spins like a wheel."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    hb(K.pbr("b_kw3", (.60, .40, .15), .8, bump=.2, bscale=20), None, (0, 6.4, 1.8), (5, .06, 1.8), bevel=0)
    BD = K.empty("brd", (.55, 5.6, 1.42))
    cyl(K.pbr("b_sbd", (.035, .085, .060), .85, bump=.15, bscale=20), BD, (0, 0, 0), 1.05, .08, (PI / 2, 0, 0), n=140)
    ring(O.WOOD(0), BD, (0, -.02, 0), 1.06, .065, (PI / 2, 0, 0))
    ck = K.pbr("b_chk", (.86, .80, .62), .9, emit=(1, .9, .6), es=.15)
    y = -.058
    Q = np.linspace
    SH = [
        [[(-.85 + 1.7 * q, y, -.45 + .9 * q) for q in Q(0, 1, 12)]],
        [[(-.42 + .42 * math.cos(a), y, .42 * math.sin(a)) for a in Q(0, 2 * PI, 50)]],
        [[(.42 * math.cos(a), y, -.35 + .35 * math.sin(a)) for a in Q(0, 2 * PI, 50)], [(-.32, y, -.13), (-.34, y, .28), (-.08, y, -.01)], [(.08, y, -.01), (.34, y, .28), (.32, y, -.13)], [(-.16, y, -.28), (-.12, y, -.24)], [(.12, y, -.24), (.16, y, -.28)], [(-.12, y, -.48), (0, y, -.42), (.12, y, -.48)]],
        [[(0, y, -.75), (.01, y, -.35), (0, y, .0)], [(0 + (.36 + .05 * math.sin(7 * a)) * math.cos(a), y, .36 + (.36 + .05 * math.sin(7 * a)) * math.sin(a)) for a in Q(0, 2 * PI, 80)]],
        [[(-.62 + 1.0 * q, y, .28 * math.sin(PI * q) ** .8 + .0) for q in Q(0, 1, 30)], [(-.62 + 1.0 * q, y, -.28 * math.sin(PI * q) ** .8) for q in Q(0, 1, 30)], [(.38, y, 0), (.66, y, .24), (.66, y, -.24), (.38, y, 0)], [(-.42, y, .06), (-.38, y, .08)]]]
    TB = [[K.tube("chk", p, .014, ck, BD) for p in s] for s in SH]
    for s in TB:
        for o in s:
            o.data.bevel_factor_mapping_end = "SPLINE"
    DT = K.empty("drt", (0, -.06, 0), BD)
    cyl(GILD(), DT, (0, -.10, 0), .014, .22, (PI / 2, 0, 0))
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        hb(S0.TOM(), DT, (.035 * math.cos(a), -.22, .035 * math.sin(a)), (.035, .05, .003), (0, -a, 0), bevel=.001)
    z = B0.ziad()
    CK = cyl(CREAM(), None, (0, 0, 0), .016, .10)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = 5 * seg(u, .04, .76)
        i = int(min(4.99, q))
        f = q - i
        for j, s in enumerate(TB):
            for o in s:
                o.hide_render = j != i
                o.data.bevel_factor_end = max(.001, min(1, f / .62))
        sh = seg(u, .80, .88)
        BD.rotation_euler = (0, 2 * PI * ease(seg(u, .84, 1.)), 0)
        pt = SH[i][0][min(len(SH[i][0]) - 1, int(min(1, f / .62) * (len(SH[i][0]) - 1)))]
        z.location = (-.75, 4.85, 0)
        w = 1 if q < 5 and f < .62 and sh == 0 else 0
        hx = max(.36, min(.70, .55 + pt[0] - z.location[0] - .15))
        zi(T, t, z, (lerp(hx, .46, sh), lerp(.20, -.20, sh), lerp(1.28 + .30 * pt[2], 1.18, sh), .1, .3 + .5 * sh), (lerp(-.28, -.46, sh), -.24, lerp(1.0, 1.18, sh), -.1, .3 + .5 * sh), 1, yaw=lerp(1.0, .2, sh), brows=lerp(.6, 1.3, sh), tilt=.10 * sh, blink=lt - 2.1)
        CK.location = (z.location[0] + lerp(hx, .46, sh) + .03, z.location[1] + lerp(.25, -.22, sh), lerp(1.30 + .30 * pt[2], .05 if sh > .9 else 1.0, sh)) if w or sh > 0 else (z.location[0] + hx, 5.05, 1.25)
        dolly(u, (-.45, 1.05, 1.35), (.35, .85, 1.45), (.02, 5.3, 1.22), (.10, 5.3, 1.25), 27, (.05, -.05))
        return {}
    return anim


def s_pen(S, T):
    """Burghi on tiptoe through the kitchen of scene three, now older, evening: the red pen under a glass bell on the table like a relic; he lifts the bell, holds the pen to his ear like a telephone, listens, nods; it writes on his forehead: ?."""
    P.air("nite47", 1.0)
    hb(K.pbr("b_kfl", (.42, .24, .10), .4, coat=.4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(PETR(), None, (0, 6.2, 1.8), (5, .06, 1.8), bevel=0)
    for i in range(9):
        hb(GILD(), None, (-2.4 + .6 * i, 6.12, 2.0 + .22 * math.sin(2.1 * i)), (.17, .02, .21), bevel=.01)
        hb((MUST(), BRICK(), CREAM())[i % 3], None, (-2.4 + .6 * i, 6.095, 2.0 + .22 * math.sin(2.1 * i)), (.14, .01, .18), bevel=.004)
    cyl(O.WOOD(1), None, (.65, 4.1, .74), .62, .06, n=90)
    cyl(O.WOOD(0), None, (.65, 4.1, .37), .06, .74)
    ball(CAPE(), None, (.65, 4.1, .80), (.24, .24, .05))
    BL = K.empty("bel", (.65, 4.1, .79))
    V.lathe("bel", [(.24, 0), (.24, .38), (.17, .54), (0, .60)], GLASS(.09), BL, n=80)
    ball(GILD(), BL, (0, 0, .63), .03)
    PN = K.empty("pen", (0, 0, 0))
    red = K.pbr("b_red", (.62, .030, .012), .5, emit=(1, .06, .02), es=.10)
    cyl(red, PN, (0, 0, .22), .026, .30, n=30)
    cyl(CREAM(), PN, (0, 0, .055), .025, .04, n=30)
    K.prim("cone", "pen", INK(), PN, loc=(0, 0, .015), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.05, vertices=24)
    b = prince()
    spot(None, (.65, 4.1, .76), .45, .030)
    QM = U.number("?", .20, red, None, (0, 0, -9), ext=.006)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .24))
        l_ = ease(seg(u, .26, .38))
        g = ease(seg(u, .42, .54))
        wr = seg(u, .74, .86)
        x, y = lerp(-1.6, -.22, k), 3.65
        a = lerp(.95, .30, g)
        nd = .07 * math.sin(8 * t) * (g >= 1) * (wr == 0)
        bu(T, t, lt, b, x, y, a, z=.05 * abs(math.sin(5 * t)) * (k < 1), look=(lerp(.5, .55, g), lerp(-.3, .4, g) + .4 * wr), wide=lerp(1.0, .75, g) + .8 * wr, brow=lerp(.4, 1.0, g), tilt=.12 * g, nod=.05 + nd, arms=(lerp(1.8, 2.45, l_) - .5 * g, lerp(1.7, 2.65, g)), blink=lt - 1.6)
        BL.location = (lerp(.65, 1.15, l_), 4.1 + .15 * l_, .79 + .75 * math.sin(PI * l_ * .5) - (.75 - .0) * ease(seg(u, .5, .62)) * 1.)
        e = ease(seg(wr, 0, .25))
        p0, p1, p2 = Vector((.65, 4.02, .84)), Vector((x + .36, y - .10, 1.12)), Vector((x + .14, y - .46, 1.36))
        p = p0.lerp(p1, g) if wr == 0 else p1.lerp(p2, e) + Vector((.03 * math.sin(30 * wr), 0, .03 * math.cos(24 * wr))) * (wr < 1)
        PN.location, PN.rotation_euler = p, (lerp(1.35, 0, g) - .9 * e, lerp(.3, .15, g) + .5 * e, 0)
        QM.location, QM.rotation_euler, QM.scale = (Vector((x + .06, y - .30, 1.47)) if wr > .6 else (0, 0, -9)), (0, 0, a), (seg(wr, .6, 1.) + .01,) * 3
        dolly(u, (-.45, .35, 1.25), (.20, .15, 1.45), (.05, 4.0, 1.02), (.0, 3.9, 1.10), 27, (.05, -.05))
        return {}
    return anim


def s_mind(S, T):
    """A weather house of wood with two doors: out of the left comes the man in glasses with a small globe, behind him 1994's lamp; the works turn, he goes in; on the right he comes out grey-haired with a star on a stick; Ziad pulls the cord."""
    P.air("home47", 1.2)
    ground((.36, .18, .065), (.30, .15, .05))
    HO = K.empty("wth", (.55, 5.4, 0))
    hb(O.WOOD(1), HO, (0, .30, .95), (1.25, .05, .95), bevel=.01)
    hb(O.WOOD(0), HO, (0, 0, .06), (1.35, .55, .06), bevel=.02)
    for q in (-1, 1):
        hb(S0.TOM(), HO, (q * .72, -.05, 2.18), (.95, .50, .05), (0, q * .55, 0), bevel=.012)
        for i in range(5):
            ball(CREAM(), HO, (q * (.12 + .30 * i), -.56, 2.62 - .185 * i), .055)
        hb(INK(), HO, (q * .62, .24, .82), (.38, .02, .72), bevel=.01)
        ring(GILD(), HO, (q * .62, .22, 1.54), .37, .04, (PI / 2, 0, 0))
    hb(O.WOOD(0), HO, (0, -.02, 1.05), (.12, .12, .95), bevel=.02)
    ball(GILD(), HO, (0, -.15, 1.85), .11)
    TN = K.empty("trn", (0, -.10, .13), HO)
    hb(O.WOOD(1), TN, (0, 0, .02), (1.02, .09, .025), bevel=.008)
    f1, f2 = Z.folk("clerk1", (0, 0, 0)), Z.folk("curator", (0, 0, 0))
    GB = K.empty("glb", (0, 0, 0))
    ball(PETR(), GB, (0, 0, 0), .12)
    for i in range(5):
        a = 2.4 * i
        ball(GREEN(i), GB, (.085 * math.cos(a), .085 * math.sin(a), .07 * math.sin(3 * i)), (.055, .055, .035))
    SK = K.empty("sts", (0, 0, 0))
    cyl(O.WOOD(0), SK, (0, 0, -.05), .012, .50)
    for i in range(5):
        a = PI / 2 + 2 * PI * i / 5
        ball(glow("b_st0", (1, .78, .36), .85), SK, (.075 * math.cos(a), 0, .26 + .075 * math.sin(a)), (.06, .03, .045), (0, -a, 0))
    ball(glow("b_st0", (1, .78, .36), .85), SK, (0, 0, .26), (.08, .04, .08))
    CO_ = K.tube("crd", [(0, 0, 0)] * 6, .010, MUST(), None)
    z = B0.ziad((-1.22, 3.85, 0))
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .46, .60))
        a = lerp(.42, -.42, k) + .02 * math.sin(3 * t)
        TN.rotation_euler = (0, 0, a)
        for f, q in ((f1, -1), (f2, 1)):
            R_ = .78
            p = Vector((.55 + q * R_ * math.cos(a), 5.30 + q * R_ * math.sin(a), .17))
            f.R.location, f.R.rotation_euler = p, (0, 0, .15 * -q)
            f.pose(t, look=(-.2, .1), wide=1.1, brow=.6, tilt=.05 * math.sin(3 * t + q), talk=.0, blink=t + q, a=(.24, -.36, .80), b=(-.24, -.36, .80))
            if q < 0:
                GB.location, GB.rotation_euler = p + Vector((0, -.42, .84)), (0, 0, 2 * t)
            else:
                SK.location, SK.rotation_euler = p + Vector((-.24, -.40, .88)), (0, .08 * math.sin(4 * t), 0)
        pl = math.sin(PI * seg(u, .40, .56))
        h = Vector((-1.22 + .42, 3.85 - .10, 1.40 - .30 * pl))
        A.pts(CO_, [tuple(h.lerp(Vector((-.45, 5.2, 1.75)), q)) for q in np.linspace(0, 1, 6)])
        zi(T, t, z, (.42, -.10, 1.38 - .30 * pl, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, brows=lerp(.6, 1.0, k), blink=lt - 1.7)
        dolly(u, (-.35, .15, 1.25), (.35, .35, 1.35), (.0, 5.0, 1.15), (.15, 5.0, 1.12), 27, (.05, -.05))
        return {}
    return anim


def s_turn(S, T):
    """Burghi shocked tries out changing one's mind himself: he opens the lid of his head, takes out a small lamp, puts in another; turns green-eyed, laughs, puts the old one back; a row of lamps of all shapes on a shelf: old opinions; one says bzzt."""
    P.air("home47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    LB = []
    for j in range(2):
        hb(O.WOOD(0), None, (.2, 5.7, .75 + .75 * j), (2.6, .22, .03), bevel=.008)
        for i in range(10):
            m = K.pbr("b_op%d" % (i + 10 * j), (.50, .30, .08), .2, coat=1., emit=((1, .62, .18), (1, .40, .10), (.75, .85, .30))[(i + j) % 3], es=.35)
            x, zz = -2.2 + .53 * i, .78 + .75 * j
            s = (.12, .09, .15)[(i * 2 + j) % 3]
            ball(m, None, (x, 5.65, zz + .10 + s), (s, s, s * 1.15))
            cyl(IRON(), None, (x, 5.65, zz + .06), .05, .11)
            LB.append((m, i + 10 * j))
    b = prince(False)
    LM = []
    for i in range(2):
        E = K.empty("bul", (0, 0, 0))
        m = K.pbr("b_bu%d" % i, (.50, .30, .08), .2, coat=1., emit=((1, .60, .16), (.62, .90, .22))[i], es=.9)
        ball(m, E, (0, 0, .13), (.11, .11, .125))
        cyl(IRON(), E, (0, 0, .01), .045, .09)
        LM.append(E)
    sl = K.light("POINT", (0, 0, 0), 0, (.70, .95, .35), .1)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for m, i in LB:
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .35 + (.6 * (math.sin(40 * t) > 0) if i == 7 else 0)
        o1, i2 = ease(seg(u, .16, .30)), ease(seg(u, .36, .48))
        o2, i1 = ease(seg(u, .64, .74)), ease(seg(u, .80, .92))
        x, y = -.02, 3.6
        gr = i2 * (1 - o2)
        bu(T, t, lt, b, x, y, .08 * math.sin(2 * t), look=(.5 * math.sin(9 * t) * gr, .5 * (1 - gr) * seg(u, .1, .2)), wide=lerp(1.2, 1.7, gr) if u < .92 else 1.0, brow=lerp(.9, -.6, gr), tilt=.16 * gr * math.sin(8 * t), arms=(lerp(1.8, 2.75, o1), lerp(1.8, 2.75, i2) if u < .95 else 2.0), blink=lt - 1.2)
        top = Vector((x, y, 1.62))
        sd1, sd2 = Vector((x - .62, y - .15, 1.36)), Vector((x + .62, y - .15, 1.36))
        p1 = top.lerp(sd1, o1) if u < .78 else sd1.lerp(top, i1)
        p2 = sd2.lerp(top, i2) if u < .62 else top.lerp(sd2, o2)
        LM[0].location = p1 + Vector((0, 0, .22 * math.sin(PI * (o1 if u < .78 else i1))))
        LM[1].location = p2 + Vector((0, 0, .22 * math.sin(PI * (i2 if u < .62 else o2))))
        sl.location, sl.data.energy = (x, y - .4, 1.9), 22 * gr
        dolly(u, (.45, -.05, 1.35), (-.15, .25, 1.55), (.02, 4.2, 1.10), (.0, 4.2, 1.25), 27, (-.05, .05))
        return {}
    return anim


def s_dive(S, T):
    """A diving tower over a pool of night full of stars: Ziad climbs out on the board, all the guests hold their breath; he spreads his arms, bounces: jumps; no splash: he floats in the stars, rings of gold run out from him, he laughs, waves: come in!"""
    P.air("nite47", 1.25)
    stars(520, 291)
    Y0 = 5.2
    cyl(MARB(1), None, (.55, Y0, .10), 1.72, .20, n=140)
    cyl(K.pbr("b_npl", (.010, .022, .024), .06, coat=1.), None, (.55, Y0, .19), 1.55, .03, n=140)
    ring(GILD(), None, (.55, Y0, .20), 1.62, .05)
    r = random.Random(7)
    for i in range(80):
        a, q = r.uniform(0, 2 * PI), r.random() ** .5
        ball(glow("b_spk", (1, .76, .36), 2.2), None, (.55 + 1.5 * q * math.cos(a), Y0 + 1.5 * q * math.sin(a), .21), (r.uniform(.008, .022),) * 2 + (.004,))
    TW = K.empty("twr", (-1.62, Y0, 0))
    for q in (-1, 1):
        for w in (-1, 1):
            cyl(GILD(), TW, (q * .16, w * .20, .95), .028, 1.9)
    for i in range(8):
        cyl(GILD(), TW, (-.16, 0, .20 + .22 * i), .014, .40, (PI / 2, 0, 0))
    BD = K.empty("brd", (-.16, 0, 1.92), TW)
    hb(S0.TOM(), BD, (.65, 0, 0), (.66, .20, .025), bevel=.008)
    gs = Guests(16, 107, y=(6.9, 8.2), x=(.2, 3.2), s=.5)
    z = B0.ziad()
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (0, 0, 0)) for _ in range(5)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .40, .60)
        bn = math.sin(PI * 4 * seg(u, .22, .40)) if .22 < u < .40 else 0
        BD.rotation_euler = (0, .07 * abs(bn) + .12 * math.sin(30 * t) * math.exp(-14 * max(0, u - .40)) * (u > .40), 0)
        ex = -.62
        top = 1.95 - .06 * abs(bn)
        if u < .40:
            p = Vector((lerp(-1.35, ex, ease(seg(u, 0, .20))), Y0, top + .16 * max(0, -bn)))
        elif k < 1:
            p = Vector((lerp(ex, .55, k), Y0 - .1, lerp(1.95, -.38, k) + 1.3 * 4 * k * (1 - k) * .55))
        else:
            p = Vector((.55, Y0 - .1, -.38 + .05 * math.sin(2.4 * t)))
        z.location = p
        gs.put(t, .2 + 1.2 * seg(u, .62, .7), wide=1.3 + .4 * (u < .62))
        w = math.sin(8 * t)
        g = seg(u, .74, .82)
        s = .5 + .5 * k
        zi(T, t, z, (.50, -.10, lerp(1.10 + .25 * s, 1.45 + .10 * w, g), .1, .5), (-.50, -.10, 1.10 + .25 * s * (1 - g), -.1, .5), 1, yaw=lerp(.55, .05, k), brows=lerp(1.2, .8, seg(u, .6, .7)), tilt=.04 * w * g, blink=.05 if .02 < k < .5 else lt - 1.4)
        for i, o in enumerate(RG):
            e = (.35 * t + i / 5) % 1 if u > .68 else min(1, max(0, seg(u, .59, .78) * 1.4 - .1 * i))
            o.location, o.scale = ((.55, Y0, .215) if 0 < e < 1 else (0, 0, -9)), (.3 + 1.15 * e, .3 + 1.15 * e, 1)
        dolly(u, (-.75, -.75, 1.65), (.45, .35, 1.35), (-.25, 5.0, 1.85), (.42, 5.0, .85), 25, (.06, -.05))
        return {}
    return anim


def s_alive(S, T):
    """Burghi pinches himself, feels his bolts, looks into his own ear with a mirror: all there; he stamps on the words he has said: they lie on the floor as a heap of soft letters; bounces on it; higher, higher, throws his crown, catches it with his head."""
    palace(1.05, True)
    gs = Guests(22, 109)
    b = prince(True)
    TR = K.empty("trm", (.05, 3.95, 0))
    ring(GILD(), TR, (0, 0, .34), .80, .045)
    TM = K.mesh("mbr", np.zeros((20 * 40, 3)), OK.grid(40, 20), K.pbr("b_mem", (.06, .17, .125), .6, coat=.3), None)
    for i in range(8):
        a = 2 * PI * i / 8
        cyl(GILD(), TR, (.80 * math.cos(a), .80 * math.sin(a), .17), .022, .34)
    CR = K.empty("crx", (0, 0, 0))
    crown(CR, .98)
    mine = next(o for o in bpy.data.objects["b_head"].children if o.name.startswith("crw"))
    r = random.Random(6)
    CF = [(hb((MUST(), S0.TOM(), CREAM(), PETR())[i % 4], None, (0, 0, -9), (.035, .025, .003), bevel=0), r.uniform(-2.4, 2.4), r.uniform(3.2, 5.6), r.random()) for i in range(70)]
    R_, A_ = np.meshgrid(np.linspace(0, .80, 20), np.linspace(0, 2 * PI, 40), indexing="ij")
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .30, .36)
        gs.put(t, 1.5 * k + .2, wide=1.4)
        w = 4.4 * (t - T.w(8))
        amp = .10 + .50 * seg(u, .30, .75)
        s = math.sin(w)
        h = amp * abs(s) * k
        dip = .16 * k * math.exp(-(h / .10) ** 2)
        A.put(TM, np.stack([.05 + R_ * np.cos(A_), 3.95 + R_ * np.sin(A_), .34 - (dip + .03) * (1 - (R_ / .80) ** 2) ** 2], -1).reshape(-1, 3))
        pc = math.sin(PI * seg(u, .04, .16)) + math.sin(PI * seg(u, .18, .28))
        bu(T, t, lt, b, .05, 3.95, .20 + .5 * math.sin(.5 * w) * k * .4, z=.34 + h - dip, look=(.5 * pc * (1 if u < .17 else -1), -.4 * pc * (u < .17)), wide=lerp(1.3, 1.6, k), brow=1.1, tilt=.10 * pc + .08 * s * k, arms=(lerp(1.7, 2.3 + .5 * abs(s), k) + .4 * pc, lerp(1.9, 2.3 + .5 * abs(s), k)), blink=lt - 1.0)
        f = seg(u, .56, .76)
        CR.location = (.05 + .02, 3.95, .34 + h - dip + 1.62 + .9 * math.sin(PI * f)) if 0 < f < 1 else (0, 0, -9)
        CR.rotation_euler = (2 * PI * f, 0, 0)
        mine.scale = (.001,) * 3 if 0 < f < 1 else (.98,) * 3
        for o, x, y, p in CF:
            e = (p + .28 * t) % 1
            o.location, o.rotation_euler = (x + .1 * math.sin(6 * t + 9 * p), y, 2.6 * (1 - e)) if u > .34 else (0, 0, -9), (5 * t + 9 * p, 3 * t, 7 * p)
        dolly(u, (.45, -.45, 1.05), (-.15, -.65, 1.45), (.02, 4.0, 1.05), (.02, 4.0, 1.32), 26, (-.05, .05))
        return {}
    return anim
