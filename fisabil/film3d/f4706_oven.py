"""FILM 47, scene 6: mister oven.

Lines: 0 B o people! whoever fits the shoe, step forward! | 1 Z the first one has arrived! it is... a small oven?! | 2 B he says he fooled the scientists of the stars for years! | 3 Z he is telling the truth! in Australia strange signals used to arrive... at lunch time! | 4 B were the beings from space hungry?! | 5 Z no, the scientists were hungry! they opened the door of the oven before it was done! | 6 B come on! put your foot in, mister oven! | 7 Z it does not fit him! Wow moved along with the stars... and he never leaves the kitchen! | 8 B go back to your kitchen... and close your door well!"""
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
SOURCES = [(3, 3, "National Geographic"), (5, 5, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_herald)), dict(t0=w(1) - .3, f=live(s_door)), dict(t0=w(2) - .3, f=live(s_brag)), dict(t0=w(3) - .3, f=live(s_dish)),
            dict(t0=w(4) - .3, f=live(s_hungry)), dict(t0=w(5) - .3, f=live(s_early)), dict(t0=w(6) - .3, f=live(s_foot)), dict(t0=w(7) - .3, f=live(s_leash)),
            dict(t0=w(8) - .3, f=live(s_home))]


def _hall():
    palace(.95, True, garland=False)


def _dish(loc, s=1.):
    """A big white dish on a round tower, 1 wide at s = 1; the empty of the dish can be turned."""
    E = K.empty("dsh", loc)
    E.scale = (s,) * 3
    cyl(STONE(), E, (0, 0, .26), .20, .52, n=60)
    ring(CREAM(), E, (0, 0, .52), .20, .02)
    for i in range(6):
        a = 2 * PI * i / 6
        hb(PETR(), E, (.20 * math.cos(a), .20 * math.sin(a), .34), (.012, .035, .05), (0, 0, a), bevel=.004)
    H_ = K.empty("dsd", (0, 0, .60), E)
    V.lathe("dsd", [(0, .02), (.30, .07), (.60, .24), (.62, .24), (.30, .05), (0, -.02)], CREAM(), H_, n=100)
    for i in range(3):
        a = 2 * PI * i / 3 + .3
        K.tube("dsl", [(.42 * math.cos(a), .42 * math.sin(a), .13), (0, 0, .56)], .010, IRON(), H_)
    cyl(S0.TOM(), H_, (0, 0, .57), .05, .07, n=30)
    return E, H_


def s_herald(S, T):
    """Burghi on a drum in front of the palace unrolls a proclamation that never stops: it rolls down the steps, over the floor, past the camera; two trumpets left and right; the golden shoe on its cushion on a pillar."""
    _hall()
    sh, cu = Shoe(), cushion()
    cyl(MARB(1), None, (1.05, 4.1, .40), .20, .80, n=60)
    cyl(GILD(), None, (1.05, 4.1, .80), .25, .05, n=60)
    cyl(S0.TOM(), None, (-.35, 3.9, .20), .40, .40, n=80)
    for zz in (.02, .39):
        ring(GILD(), None, (-.35, 3.9, zz), .405, .025)
    b = prince()
    gs = Guests(16, 33)
    n = 90
    pm = K.pbr("b_pap", (.80, .70, .48), .9, bump=.05)
    PP = K.mesh("ppr", np.zeros((2 * n, 3)), OK.grid(n, 2), pm, None)
    TR = []
    for q in (-1, 1):
        E = K.empty("trp", (q * 1.72, 4.0, 1.15))
        V.lathe("trp", [(.02, 0), (.022, .5), (.05, .68), (.15, .80), (.13, .79), (.02, .6)], GILD(), E, n=40)
        TR.append((E, q))
    r0 = cyl(GILD(), None, (0, 0, -9), .02, .50, (0, PI / 2, 0))
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .8, look=(0, .1), wide=1.3)
        c = T.amp(t, "B")
        bu(T, t, lt, b, -.35, 3.9, .12, z=.41, look=(.1, -.1), wide=1.2, brow=.9, tilt=.05 * math.sin(4 * t), nod=.04, arms=(1.95 + .12 * c, 1.95 + .12 * c), blink=lt - 1.5)
        L_ = lerp(.35, 3.4, ease(seg(u, .10, .92)))
        P_ = []
        for i in range(n):
            d = L_ * i / (n - 1)
            if d < .98:
                P_.append((3.38 + .02 * math.sin(6 * d), 1.02 - d))
            else:
                e = d - .98
                P_.append((3.38 - e, .045 + .05 * abs(math.sin(4.2 * e)) + .01))
        A.put(PP, np.array([(-.35 + w + .10 * max(0, 3.38 - y) ** 2 * .3, y, zz) for w in (-.22, .22) for y, zz in P_]))
        r0.location = (-.35 + .03 * max(0, 3.38 - P_[-1][0]) ** 2, P_[-1][0], P_[-1][1] + .02)
        cu.location, cu.scale = (1.05, 4.1, .84), (.8,) * 3
        sh.put((1.05, 4.1, .925), (0, 0, -.6 + .3 * math.sin(t)), 1.0, (2 * t) % 7)
        for E, q in TR:
            E.rotation_euler = (.35, -q * .75 + .05 * math.sin(18 * t), 0)
        dolly(u, (.60, -.70, .75), (-.20, -.35, 1.45), (.10, 3.9, .95), (.15, 3.9, 1.05), 26, (.05, -.04))
        return {}
    return anim


def s_door(S, T):
    """The palace gate opens slowly in fog and light, a long shadow falls in, giant, with two horns; Ziad steps back; in the gate stands: a small oven with one striped sock, waving with its door."""
    P.air("nite47", 1.0)
    floor47()
    hb(CAPE(), None, (-2.2, 5.6, 2), (1.5, .12, 2.2), bevel=0)
    hb(CAPE(), None, (2.9, 5.6, 2), (1.5, .12, 2.2), bevel=0)
    hb(CAPE(), None, (.35, 5.6, 3.3), (1.1, .12, .9), bevel=0)
    K.tube("arc", [(.35 + 1.05 * math.cos(a), 5.46, 2.35 + 1.05 * math.sin(a)) for a in np.linspace(0, PI, 40)], .06, GILD(), None)
    hb(K.pbr("b_fog", (.50, .34, .16), .9, emit=(1, .60, .26), es=.22), None, (.35, 7.4, 1.4), (2.2, .02, 2.0), bevel=0)
    DR = []
    for q in (-1, 1):
        E = K.empty("dor", (.35 + q * 1.05, 5.52, 0))
        hb(O.WOOD(0), E, (-q * .52, 0, 1.2), (.52, .05, 1.2), bevel=.02)
        for j in range(3):
            hb(GILD(), E, (-q * .52, -.055, .45 + .75 * j), (.40, .012, .28), bevel=.02)
            hb(O.WOOD(1), E, (-q * .52, -.062, .45 + .75 * j), (.36, .012, .24), bevel=.02)
        DR.append((E, q))
    SD = K.mesh("shd", np.zeros((8, 3)), [(0, 1, 2, 3), (4, 5, 6, 7)], K.pbr("b_shd", (.030, .038, .024), .9), None)
    PF = Puffs(18, (.70, .52, .28), .22)
    ov = Oven()
    z = B0.ziad()
    L1 = K.light("SPOT", (.35, 7.0, 1.6), 0, (1, .70, .34), .2)
    L1.rotation_euler = (-1.25, 0, PI)
    keylight(.9, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .42))
        for E, q in DR:
            E.rotation_euler = (0, 0, q * 1.65 * k * 1.)
        L1.data.energy = 500 * k
        g = ease(seg(u, .50, .74))
        w, y0, y1 = .55 - .33 * g, 5.35, lerp(3.0, 4.3, g)
        A.put(SD, np.array([(.35 - .2, y0, .035), (.35 + .2, y0, .035), (.35 + w, y1, .035), (.35 - w, y1, .035), (.35 - w * .8, y1 + .02, .036), (.35 - w * .5, y1 + .02, .036), (.35 - w * .65, y1 - .5 * (1 - g), .036), (.35 - w * .65, y1 - .49 * (1 - g), .036)]) if k > .3 else np.full((8, 3), -9.))
        PF.put(.5 * t, (.35, 6.9, .05), (0, 0, .12), .35 * k)
        ov.put(t, (.35, lerp(6.6, 4.75, g), .0), .0, .55 * abs(math.sin(6 * t)) * seg(u, .72, .78), hop=.6 * (1 - seg(u, .74, .8)) + .15, look=(-.3, .1), wide=1.4, brow=.8, s=1.15, lift=0)
        ov.E.location.z += 0 if k > .3 else -9
        zi(T, t, z, (lerp(.30, .42, k), lerp(-.3, -.1, k), lerp(1.0, 1.28, k * (1 - .5 * g)), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.65, pitch=lerp(-.05, .16, g), brows=lerp(1.2, .8, g), blink=lt - 1.1)
        z.location = (lerp(-.75, -1.0, k), 3.75, 0)
        dolly(u, (.10, -.45, .85), (-.05, .55, 1.25), (.05, 5.0, 1.15), (-.05, 4.9, .88), 27, (.05, -.04))
        return {}
    return anim


def s_brag(S, T):
    """Mister Oven on a stage with an album: he turns its pages with his cable: pictures of big telescopes with question marks, astronomers who pull their hair; Burghi, chin in claw, sits as judge at a little desk with a gavel."""
    _hall()
    ov = Oven()
    b = prince()
    hb(O.WOOD(0), None, (-.95, 3.05, .30), (.48, .16, .30), bevel=.02)
    hb(GILD(), None, (-.95, 2.885, .30), (.38, .01, .20), bevel=.01)
    GV = K.empty("gvl", (0, 0, 0))
    cyl(O.WOOD(1), GV, (0, 0, 0), .05, .13, (0, PI / 2, 0))
    cyl(O.WOOD(1), GV, (0, -.13, 0), .012, .22, (PI / 2, 0, 0))
    AL = K.empty("alb", (1.32, 4.15, .62))
    hb(LEATHER(), AL, (0, .02, 0), (.52, .012, .34), bevel=.01)
    hb(CREAM(), AL, (-.255, 0, 0), (.24, .010, .31), bevel=.004)
    hb(CREAM(), AL, (.255, 0, 0), (.24, .010, .31), bevel=.004)
    for q in (-1, 1):
        E = K.empty("pic", (q * .255, -.014, 0), AL)
        hb((PETR(), MUST())[q > 0], E, (0, 0, 0), (.20, .004, .25), bevel=.002)
        if q < 0:
            V.lathe("pdd", [(0, 0), (.10, .03), (.15, .09), (.10, .025)], CREAM(), E, n=40).rotation_euler = (.6, .3, 0)
            cyl(CREAM(), E, (0, -.008, -.12), .018, .18)
        else:
            ball(BRICK(), E, (0, -.008, -.02), (.09, .02, .11))
            Eyes(E, (0, -.035, .02), .42, rot=(0, 0, 0)).put(look=(0, .6), wide=1.6, brow=1.4)
            for i in range(7):
                a = -.9 + .3 * i
                K.tube("har", [(.07 * math.sin(a), -.01, .06 + .02 * math.cos(a)), (.17 * math.sin(a), -.012, .10 + .10 * math.cos(a))], .006, INK(), E)
    CB = K.tube("cbl", [(0, 0, 0)] * 14, .013, S0.TOM(), None)
    PG = hb(CREAM(), AL, (0, 0, 0), (.24, .003, .31), bevel=0)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        ov.put(t, (.32, 4.05, 0), .35, .12 + .10 * abs(math.sin(7 * t)), hop=.5, look=(-.5, .1), wide=1.1, brow=.9, talk=abs(math.sin(9 * t)), blink=lt - 1.1, s=1.2)
        f = (1.05 * t) % 1
        a = PI * ease(f)
        PG.location, PG.rotation_euler = (.25 * math.cos(a), -.03 - .24 * math.sin(a), 0), (0, 0, -a)
        tip = Vector((1.32 + .46 * math.cos(a), 4.10 - .30 * math.sin(a), .42))
        p0 = Vector((.62, 4.2, .45))
        A.pts(CB, [tuple(p0.lerp(tip, q) - Vector((0, .1 * math.sin(PI * q), .22 * math.sin(PI * q)))) for q in np.linspace(0, 1, 14)])
        g = seg(u, .55, .7)
        bu(T, t, lt, b, -.95, 3.62, .45, z=.08, look=(.7, 0), wide=lerp(.8, 1.4, g), brow=lerp(-.4, 1.1, g), tilt=.12 * (1 - g), arms=(1.75, 2.25), blink=lt - 1.8)
        h = abs(math.sin(8 * t)) if u < .22 else 1.
        GV.location, GV.rotation_euler = (-.60, 3.08, .68 + .20 * h), (.5 * h, 0, .2)
        dolly(u, (-.55, -.15, 1.05), (.15, -.45, 1.35), (.05, 4.0, .75), (.12, 4.0, .85), 27, (-.05, .04))
        return {}
    return anim


def s_dish(S, T):
    """Australia at noon: the big dish among eucalyptus and sheep; a sun like a clock face jumps to twelve: from the kitchen window at the foot of the tower little waves hop up to the dish, it swings round after them, puzzled; Ziad counts on a blackboard."""
    P.air("day47", 1.2)
    ground((.52, .33, .12), (.44, .26, .085))
    E, H_ = _dish((.75, 6.4, 0), 2.15)
    hb(BRICK(), None, (-.35, 5.7, .30), (.42, .30, .30), bevel=.02)
    hb(S0.TOM(), None, (-.35, 5.7, .64), (.50, .38, .05), bevel=.02)
    hb(glow("b_wdw", (1, .64, .22), 1.0), None, (-.30, 5.39, .32), (.17, .01, .12), bevel=.01)
    for i, (x, y) in enumerate(((-2.9, 7.6), (2.9, 7.4), (-1.9, 9.6), (3.9, 9.8))):
        K.tube("euc", [(x, y, 0), (x + .1, y, .7), (x - .05, y, 1.5)], .07, CREAM(), None, [1.3, 1, .6])
        for j in range(5):
            ball(GREEN(j), None, (x + .5 * math.cos(1.3 * j), y + .3 * math.sin(1.3 * j), 1.55 + .2 * (j % 2)), (.42, .36, .20))
    SH = []
    for i in range(3):
        Q_ = K.empty("shp", (0, 0, 0))
        r = random.Random(i)
        for j in range(12):
            ball(CREAM(), Q_, (r.uniform(-.15, .15), r.uniform(-.08, .08), .24 + r.uniform(-.05, .06)), .09)
        hd = ball(LEATHER(), Q_, (-.24, -.02, .28), (.065, .06, .075))
        Eyes(Q_, (-.25, -.075, .31), .28)
        for x in (-.1, .1):
            cyl(LEATHER(), Q_, (x, 0, .08), .018, .16)
        SH.append((Q_, i))
        assert hd
    SU = K.empty("sun", (-1.15, 9.0, 3.25))
    cyl(glow("b_sun", (1, .72, .26), 1.0), SU, (0, 0, 0), .52, .04, (PI / 2, 0, 0), n=80)
    for i in range(12):
        a = 2 * PI * i / 12
        hb(S0.TOM(), SU, (.62 * math.sin(a), 0, .62 * math.cos(a)), (.025, .01, .06), (0, a, 0), bevel=.005)
        ball(INK(), SU, (.44 * math.sin(a), -.03, .44 * math.cos(a)), .022)
    HM, HH = K.empty("hnd", (0, -.04, 0), SU), K.empty("hnd", (0, -.05, 0), SU)
    hb(INK(), HM, (0, 0, .19), (.013, .006, .19), bevel=.003)
    hb(INK(), HH, (0, 0, .13), (.019, .006, .13), bevel=.003)
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .035, (0, 0, 0)) for _ in range(6)]
    z = B0.ziad((-1.25, 3.55, 0))
    keylight(1.15, (0, 2.8, 1.3))
    assert E

    def anim(t, lt, u):
        k = ease(seg(u, .10, .48))
        HM.rotation_euler, HH.rotation_euler = (0, -2 * PI * 2 * (1 - k), 0), (0, -.35 * PI * (1 - k), 0)
        on = seg(u, .50, .54)
        for i, o in enumerate(RG):
            f = (.7 * t + i / 6) % 1
            p = Vector((-.30, 5.35, .35)).lerp(Vector((.55, 6.0, 2.6)), f) + Vector((-.35 * math.sin(PI * f), 0, .2 * math.sin(PI * f)))
            o.location, o.rotation_euler = p if on else (0, 0, -9), (.3, .6, 0)
            o.scale = (.10 + .30 * f,) * 3
        g = seg(u, .56, .66)
        H_.rotation_euler = (lerp(.15, .75, ease(g)), lerp(.35, -.55, ease(g)) + .06 * math.sin(9 * t) * g, 0)
        for Q_, i in SH:
            Q_.location = (1.0 + .75 * i, 4.6 + .35 * i, .10 * on * abs(math.sin(9 * t + i)))
        zi(T, t, z, (lerp(.36, .48, on), -.16, lerp(1.1, 1.42, on), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=-.08, brows=lerp(.6, 1.3, on), blink=lt - 2.)
        dolly(u, (-.65, .15, .95), (.10, -.55, 1.45), (.0, 5.6, 1.45), (.05, 5.6, 1.40), 25, (.05, -.05))
        return {}
    return anim


def s_hungry(S, T):
    """Burghi imagines it: a flying saucer parks at a snack stall between the stars; small green ones with napkins round their necks and forks bang on the counter; Burghi in a cook's hat flips a burger as big as a planet with rings."""
    P.air("nite47", 1.1)
    stars(260, 52)
    ground((.62, .52, .32), (.55, .45, .27), amp=.03)
    hb(S0.TOM(), None, (.3, 4.6, .36), (1.35, .22, .36), bevel=.03)
    hb(CREAM(), None, (.3, 4.55, .74), (1.42, .32, .03), bevel=.01)
    for q in (-1, 1):
        cyl(GILD(), None, (.3 + q * 1.35, 4.75, 1.2), .025, 1.0)
    for i in range(10):
        hb((S0.TOM(), CREAM())[i % 2], None, (-1.08 + .307 * i, 4.55, 1.80), (.153, .42, .02), (.35, 0, 0), bevel=.005)
    U_ = K.empty("ufo", (0, 0, 0))
    V.lathe("ufo", [(0, .0), (.35, .02), (.95, .20), (1.0, .25), (.95, .30), (.45, .40), (0, .42)], PETR(), U_, n=100)
    ball(GLASS(.12), U_, (0, 0, .42), (.36, .36, .30))
    for i in range(12):
        a = 2 * PI * i / 12
        ball(glow("b_lmp", (1, .72, .30), 1.5), U_, (.93 * math.cos(a), .93 * math.sin(a), .25), .045)
    GM = [GREEN(1), GREEN(3)]
    AL = []
    for i in range(3):
        E = K.empty("aln", (0, 0, 0))
        g = GM[i % 2]
        ball(g, E, (0, 0, .20), (.13, .11, .20))
        ball(g, E, (0, 0, .52), (.20, .16, .17))
        for q in (-1, 1):
            K.tube("ant", [(q * .07, 0, .66), (q * .12, 0, .80)], .010, g, E)
            ball(MUST(), E, (q * .12, 0, .82), .03)
        ey = Eyes(E, (0, -.150, .55), .62)
        ball(K.pbr("o_mth", (.10, .025, .012), .5), E, (0, -.150, .43), (.055, .012, .032))
        hb(CREAM(), E, (0, -.115, .27), (.09, .010, .09), (0, PI / 4, 0), bevel=.004)
        F = K.empty("frk", (.20, -.12, .30), E)
        cyl(IRON(), F, (0, 0, .05), .009, .20)
        for q in (-1, 0, 1):
            cyl(IRON(), F, (q * .018, 0, .19), .005, .08)
        AL.append((E, ey, F, i))
    b = prince(False)
    CH = K.empty("chf", (0, 0, 0))
    ball(CREAM(), CH, (0, 0, .13), (.15, .13, .09))
    cyl(CREAM(), CH, (0, 0, .04), .105, .12, n=50)
    BG = K.empty("bgr", (0, 0, 0))
    ball(MUST(), BG, (0, 0, .06), (.21, .21, .12))
    cyl(LEATHER(), BG, (0, 0, .0), .22, .06, n=60)
    ring(GREEN(2), BG, (0, 0, .035), .215, .022)
    ball(MUST(), BG, (0, 0, -.05), (.20, .20, .06))
    ring(GILD(), BG, (0, 0, 0), .36, .012, (.35, .2, 0))
    PN = K.empty("pan", (0, 0, 0))
    cyl(IRON(), PN, (0, 0, 0), .22, .025, n=60)
    cyl(O.WOOD(0), PN, (-.32, 0, .01), .018, .24, (0, PI / 2, 0))
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .30))
        U_.location, U_.rotation_euler = (lerp(5.0, 3.0, k), 7.4, lerp(3.4, 1.35, k) + .05 * math.sin(3 * t)), (.05 * math.sin(3 * t), .20 * (1 - k), t)
        for E, ey, F, i in AL:
            x = .0 + .62 * i
            j = ease(seg(u, .20 + .07 * i, .36 + .07 * i))
            E.location = (lerp(2.4, x, j), lerp(6.2, 3.85, j), .40 * math.sin(PI * j) + .04 * abs(math.sin(9 * t + i)))
            E.rotation_euler = (0, .06 * math.sin(6 * t + i), .25)
            ey.put(look=(-.5, .5), wide=1.3, blink=t + i, brow=.5)
            F.rotation_euler = (.5 * abs(math.sin(9 * t + i)), 0, 0)
        bu(T, t, lt, b, -.82, 3.7, .45, look=(.5, .5), wide=1.3, brow=1.0, tilt=.06 * math.sin(4 * t), arms=(1.6, 2.1), blink=lt - 1.7)
        c = (1.1 * t) % 1
        PN.location = (-.18, 3.42, 1.05 + .05 * math.sin(2 * PI * c))
        BG.location, BG.rotation_euler = (-.18, 3.42, 1.13 + .85 * 4 * c * (1 - c) * .55), (2 * PI * c, .2, 0)
        CH.location, CH.rotation_euler = Vector(b.location) + Vector((0, 0, 1.50)), (0, .1 * math.sin(4 * t), 0)
        dolly(u, (.55, -.45, 1.15), (-.10, -.55, 1.45), (.30, 4.4, 1.20), (.12, 4.3, 1.08), 26, (-.05, .05))
        return {}
    return anim


def s_early(S, T):
    """The truth, in the kitchen under the dish: a scientist with a fork cannot wait for the bell: a sand clock still runs, he rips open the oven door: a spray of golden rings shoots out, through the roof, and blows his hair back; on the plate a bare potato."""
    P.air("home47", 1.15)
    hb(K.pbr("b_kfl2", (.10, .22, .16), .4, coat=.4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(K.pbr("b_kw2", (.62, .44, .16), .8, bump=.2, bscale=20), None, (0, 6.0, 1.8), (5, .06, 1.8), bevel=0)
    for i in range(24):
        cyl((CREAM(), PETR(), S0.TOM())[i % 3], None, (-2.7 + .48 * (i % 12), 5.92, 1.35 + .62 * (i // 12)), .15, .03, (PI / 2, 0, 0), n=50)
    hb(O.WOOD(0), None, (.65, 4.7, .42), (.95, .38, .42), bevel=.02)
    hb(CREAM(), None, (.65, 4.68, .86), (1.0, .42, .03), bevel=.01)
    ov = Oven()
    f = Z.folk("expert1", (0, 0, 0))
    HR = [(K.tube("har", [(0, 0, 0)] * 5, .013, INK(), None, [1, .9, .7, .3]), -1.1 + .27 * i) for i in range(9)]
    RG = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .035, (0, 0, 0)) for _ in range(10)]
    SG = K.empty("sgl", (1.42, 4.5, .89))
    for zz in (0, .30):
        cyl(O.WOOD(0), SG, (0, 0, zz), .09, .02)
    ball(GLASS(.10), SG, (0, 0, .08), .072)
    ball(GLASS(.10), SG, (0, 0, .22), .072)
    s1, s2 = ball(MUST(), SG, (0, 0, .20), (.05, .05, .035)), ball(MUST(), SG, (0, 0, .05), (.05, .05, .03))
    cyl(MUST(), SG, (0, 0, .12), .004, .13)
    PO = ball(K.pbr("b_pot", (.46, .28, .10), .9, bump=.6), None, (0, 0, -9), (.10, .07, .065))
    z = B0.ziad((-1.35, 3.6, 0))
    FK = K.empty("frk", (0, 0, 0))
    cyl(IRON(), FK, (0, 0, .05), .010, .24)
    for q in (-1, 0, 1):
        cyl(IRON(), FK, (q * .02, 0, .20), .006, .09)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        op = ease(seg(u, .52, .56))
        s1.scale, s2.scale = (.05, .05, .038 * (1 - .4 * u)), (.055, .055, .015 + .03 * u)
        ov.put(t, (.72, 4.62, .73), 0, 1.9 * op, look=(0, 0), wide=lerp(.6, 1.7, op), brow=lerp(-.2, 1.3, op), s=1.05)
        for q in ov.f:
            q.scale = (0, 0, 0)
        PO.location = (.62, 4.55, 1.12)
        x, y = -.42, 4.25
        g = seg(u, .53, .60)
        f.R.location, f.R.rotation_euler = (x - .10 * g, y, .05 * abs(math.sin(9 * t)) * (u < .5)), (0, -.10 * g, .75)
        f.pose(t, look=(.4, 0), wide=lerp(1.0, 1.8, g), brow=lerp(.2, 1.4, g), talk=.3 * g, tilt=-.10 * g, blink=9. if u > .5 else lt - 1.2, a=(lerp(.10, .34, seg(u, .42, .52)), -.50, 1.05), b=(-.24, -.34, 1.0 + .06 * math.sin(9 * t)))
        H0 = f.H.matrix_world.translation if hasattr(f.H, "matrix_world") else Vector((x, y, 1.5))
        H0 = Vector((x - .10 * g, y, 1.62))
        for o, a in HR:
            d = Vector((math.sin(a) * .5, .1, math.cos(a))).lerp(Vector((-1., .25, .35 + .4 * math.cos(3 * a))), g)
            d = d.normalized()
            A.pts(o, [tuple(H0 + Vector((.13 * math.sin(a), 0, .10 * math.cos(a) - .02)) + d * (.05 * q) + Vector((0, 0, .012 * math.sin(20 * t + 3 * a + q) * g * q))) for q in range(5)])
        FK.location, FK.rotation_euler = (x + .05, y - .42, 1.05 + .06 * math.sin(9 * t)), (0, .3, 0)
        for i, o in enumerate(RG):
            e = (1.2 * t + i / 10) % 1
            on = u > .54
            o.location = Vector((.60, 4.3, 1.15)).lerp(Vector((-.45, 3.6, 2.9)), e) if on else (0, 0, -9)
            o.rotation_euler = (.6, -.6, 0)
            o.scale = (.10 + .42 * e,) * 3
        zi(T, t, z, (.44, -.12, 1.15, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, lean=-.05 * g, brows=lerp(.4, 1.2, g), blink=lt - 2.2)
        dolly(u, (.65, .30, 1.45), (.10, .20, 1.40), (.10, 4.4, 1.05), (-.10, 4.4, 1.15), 27, (.05, -.06))
        return {}
    return anim


def s_foot(S, T):
    """The great trying on: Mister Oven on a velvet chair, Burghi kneels with a shoehorn as long as an oar, pushes, pulls, one sock in the golden shoe, it squeaks, gets stuck, then it pops off: the shoe flies up, lands on Burghi's crown."""
    _hall()
    gs = Guests(16, 44)
    ov = Oven()
    b = prince()
    sh = Shoe()
    CR = K.empty("chr", (.75, 4.25, 0))
    hb(CAPE(), CR, (0, 0, .34), (.42, .30, .07), bevel=.04)
    hb(CAPE(), CR, (0, .30, .85), (.42, .06, .52), bevel=.05)
    ring(GILD(), CR, (0, .24, 1.38), .30, .03, (PI / 2, 0, 0))
    for x in (-.36, .36):
        for y in (-.24, .24):
            cyl(GILD(), CR, (x, y, .14), .03, .28)
    HN = K.empty("shn", (0, 0, 0))
    o = V.lathe("shn", [(.0, 0), (.055, .05), (.045, .3), (.02, .5), (.02, .95), (.035, 1.0), (0, 1.02)], O.BRASS(), HN, n=30)
    o.scale = (1, .4, 1)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .4, look=(0, -.1), wide=1.4)
        k = seg(u, .70, .92)
        push = math.sin(9 * t) * seg(u, .12, .2) * (1 - seg(u, .68, .70))
        ov.put(t, (.75, 4.10, .41), .0, .15 * abs(push), hop=0., look=(-.3, -.5 if u < .7 else .8), wide=1.2 + .4 * seg(u, .1, .2), brow=1.1, talk=.5 + .5 * push, s=1.05, lift=1.0, blink=lt - 1.)
        ov.E.rotation_euler = (.04 * push, 0, 0)
        fx, fy = .75 + .18, 4.10 - .22
        P0 = Vector((fx - .02, fy - .16 + .05 * push, .52))
        P1 = Vector((-.30, 3.38, 1.60))
        p = P0.lerp(P1, k) + Vector((0, 0, 1.6 * 4 * k * (1 - k) * .5))
        sh.put(p, (.15 * push + 2 * PI * k, 0, .1), 1.05, 6.9 * seg(u, .6, .7) if u < .7 else (3 * t) % 7)
        bu(T, t, lt, b, lerp(-.10, -.30, seg(u, .68, .74)), 3.38, lerp(.85, .35, seg(u, .72, .8)), look=(.6, lerp(-.5, .9, seg(u, .70, .74))), wide=lerp(1.0, 1.6, k), brow=lerp(-.5, 1.2, k), tilt=.10 * push, arms=(1.7 + .2 * push, 1.55 + .2 * push), blink=lt - 2.)
        HN.location, HN.rotation_euler = (.50, 3.45, .62 + .04 * push), (-.95, 1.0 + .12 * push, .3)
        if k > .1:
            HN.location, HN.rotation_euler = (.55, 3.35, .05), (PI / 2, 0, .4)
        dolly(u, (-.20, .85, .75), (.10, -.35, 1.30), (.55, 4.0, .72), (.18, 4.0, 1.02), 28, (.06, -.04))
        return {}
    return anim


def s_leash(S, T):
    """Ziad shows why: a big sky wheel turns overhead with all its stars, the shoe rides along on it; down below Mister Oven runs after it, reaches the end of his cable, twang, is jerked back into his socket on the kitchen wall."""
    P.air("nite47", 1.15)
    ground((.36, .18, .065), (.30, .15, .05))
    WH = K.empty("whl", (.45, 6.8, .2))
    r = random.Random(3)
    for R_ in (2.2, 2.75):
        ring(GILD(), WH, (0, 0, 0), R_, .018, (PI / 2, 0, 0))
    for i in range(90):
        a, q = r.uniform(0, 2 * PI), r.uniform(1.2, 3.1)
        ball(glow("b_spk", (1, .76, .36), 2.2), WH, (q * math.cos(a), .1, q * math.sin(a)), r.uniform(.012, .035))
    for i in range(12):
        a = 2 * PI * i / 12
        K.tube("spk", [(2.2 * math.cos(a), 0, 2.2 * math.sin(a)), (2.75 * math.cos(a), 0, 2.75 * math.sin(a))], .010, GILD(), WH)
    sh = Shoe()
    ov = Oven()
    hb(K.pbr("b_kw2", (.62, .44, .16), .8, bump=.2, bscale=20), None, (-1.72, 5.0, .55), (.08, .7, .55), bevel=.02)
    cyl(CREAM(), None, (-1.62, 4.75, .42), .09, .03, (0, PI / 2, 0), n=50)
    CB = K.tube("cbl", [(0, 0, 0)] * 24, .016, S0.TOM(), None)
    z = B0.ziad((-.95, 3.45, 0))
    PF = Puffs(8, (.70, .55, .32), .08)
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        WH.rotation_euler = (0, .28 * t, 0)
        a = 2.35 - .28 * (t - T.w(7)) * 1.4
        sh.put((.45 + 2.47 * math.cos(a), 6.6, .2 + 2.47 * math.sin(a)), (0, .3, .5), 1.7, (3 * t) % 7)
        k = seg(u, .30, .62)
        j = ease(seg(u, .66, .74))
        x = lerp(lerp(-1.0, 1.35, k), -.95, j)
        run = 1. if .30 < u < .62 else 0.
        hz = .55 * math.sin(PI * j)
        ov.put(t, (x, 4.55, hz + .10 * run * abs(math.sin(13 * t))), .55 * (1 - j), .1, look=(.4, .6 * (1 - j)), wide=1.2 + .6 * seg(u, .62, .66), brow=1., hop=0, s=.95)
        ov.f[0].rotation_euler, ov.f[1].rotation_euler = (.7 * run * math.sin(13 * t), 0, 0), (-.7 * run * math.sin(13 * t), 0, 0)
        ov.E.rotation_euler = (0, -.45 * math.sin(PI * j), .55 * (1 - j))
        p0, p1 = Vector((-1.60, 4.75, .42)), Vector((x - .35, 4.75, hz + .45))
        L_ = 2.75
        d = (p1 - p0).length
        sag = max(0, L_ - d) * .42
        A.pts(CB, [tuple(p0.lerp(p1, q) + Vector((.06 * sag * math.sin(9 * q), -.25 * sag * math.sin(PI * q), 0)) - Vector((0, 0, min(.38, sag) * math.sin(PI * q)))) for q in np.linspace(0, 1, 24)])
        PF.put(t, (x, 4.6, .1), (0, 0, .3), .3 * math.sin(PI * seg(u, .72, .9)))
        g = seg(u, .26, .36)
        zi(T, t, z, (lerp(.30, .46, g), -.20, lerp(1.0, 1.55 - .3 * j, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50, pitch=-.08 * (1 - j), brows=.8, blink=lt - 2.3)
        dolly(u, (-.35, -.35, .95), (.35, -.75, 1.35), (.05, 5.0, 1.15), (.05, 5.0, 1.20), 25, (.05, -.05))
        return {}
    return anim


def s_home(S, T):
    """The farewell at the gate: Burghi ties the little door shut with a coral bow, gives him a lunch box and one push; Mister Oven waddles down the moonlit road between pumpkins, turns, wants to wave with his door... Burghi: no! the bow holds."""
    P.air("nite47", 1.25)
    stars(300, 63)
    ground((.12, .14, .055), (.085, .105, .045))
    K.mesh("rod", np.array([(.35 + .35 * math.sin(.6 * (y - 3)) + q * (.55 - .03 * (y - 3)), y, .045 + .004 * y) for q in (-1, 1) for y in np.linspace(2.4, 15, 60)]), OK.grid(60, 2), K.pbr("b_rod", (.40, .28, .13), .9, bump=.5, bscale=20), None)
    pm = K.pbr("b_pmk", (.72, .33, .045), .4, coat=.5, sss=.25)
    r = random.Random(4)
    for i in range(10):
        y = 4.2 + .8 * i
        x = .35 + .35 * math.sin(.6 * (y - 3)) + (-1) ** i * (.95 + r.random() * .5)
        s = r.uniform(.16, .30)
        for j in range(7):
            a = 2 * PI * j / 7
            ball(pm, None, (x + .5 * s * math.cos(a), y + .5 * s * math.sin(a), .75 * s), (.55 * s, .55 * s, .72 * s))
        cyl(C0.GREEN(0), None, (x, y, 1.55 * s), .10 * s, .35 * s)
    ball(glow("b_mn", (1, .84, .52), 1.0), None, (1.7, 15, 4.6), .60)
    house((-.6, 14.5, 0), 1.5, 1)
    ov = Oven()
    BW = K.empty("bow", (-.12, -.30, .48), ov.B)
    for q in (-1, 1):
        ball(S0.TOM(), BW, (q * .10, 0, .02), (.10, .03, .065), (0, q * .4, 0))
        K.tube("bwt", [(0, 0, 0), (q * .05, -.01, -.09), (q * .09, 0, -.18)], .016, S0.TOM(), BW)
    ball(S0.TOM(), BW, (0, -.01, 0), .038)
    LB = K.empty("lbx", (.46, -.05, .02), ov.B)
    hb(PETR(), LB, (0, 0, 0), (.09, .06, .07), bevel=.015)
    ring(GILD(), LB, (0, 0, .08), .045, .010, (PI / 2, 0, 0))
    b = prince()
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .24, .62))
        g = ease(seg(u, .64, .72))
        y = lerp(3.45, 5.9, k)
        x = .35 + .35 * math.sin(.6 * (y - 3))
        yaw = lerp(lerp(-.35, PI, seg(u, .20, .28)), .15 + 2 * PI * 0, g)
        w = 1 if .24 < u < .62 else 0
        ov.put(t, (x, y, .06 + .05 * w * abs(math.sin(9 * t))), yaw, .10 * abs(math.sin(8 * t)) * (u > .74) * (u < .86), hop=0, look=(-.4, .1), wide=lerp(1.0, 1.4, g), brow=lerp(.8, 1.2, g), s=1.05)
        ov.E.rotation_euler = (0, .10 * w * math.sin(9 * t), yaw)
        ps = seg(u, .20, .26) * (1 - seg(u, .30, .38))
        no = seg(u, .76, .82)
        bu(T, t, lt, b, -.72, 3.35, lerp(.85, .60, no), look=(.6, -.1), wide=lerp(1.0, 1.4, no), brow=lerp(.6, -.7, no), tilt=.05 * math.sin(3 * t) - .10 * ps, arms=(1.8, lerp(2.0 - .4 * ps, 2.5 + .25 * math.sin(10 * t), no)), blink=lt - 1.8)
        dolly(u, (-.35, .55, 1.0), (.25, -.45, 1.55), (.0, 4.2, .85), (.05, 5.4, 1.0), 27, (-.05, .04))
        return {}
    return anim
