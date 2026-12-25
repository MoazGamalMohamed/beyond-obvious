"""FILM 46, scene 13: the warm lamp.

Lines: 0 B a salute to the champion! turn all the lamps on him! | 1 Z put out the lamps, Burghi! he is getting tired! | 2 B tired?! he came out of an oven! | 3 Z he was dry and asleep! now he is wet and walks! | 4 B and what heat hurts him? | 5 Z thirty seven! like the heat of your body if you were a human! | 6 B a warm day... beats the champion of space?! | 7 Z one day like that... and half of them die! | 8 B bring him shade! quick! quick!"""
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
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(5, 5, "Scientific Reports"), (7, 7, "Scientific Reports")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lamps)), dict(t0=w(1) - .3, f=live(s_off)), dict(t0=w(2) - .3, f=live(s_oven)), dict(t0=w(3) - .3, f=live(s_two)),
            dict(t0=w(4) - .3, f=live(s_heat)), dict(t0=w(5) - .3, f=live(s_body)), dict(t0=w(6) - .3, f=live(s_ring)), dict(t0=w(7) - .3, f=live(s_half)),
            dict(t0=w(8) - .3, f=live(s_shade))]


def _lamp(par=None, loc=(0, 0, 0), yaw=0., s=1.):
    """A theatre lamp on a tripod; returns (root, head, disc on, light)."""
    E = K.empty("tlp", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, yaw)
    for i in range(3):
        a = 2.1 * i + .5
        K.tube("tlp", [(0, 0, .95), (.34 * math.cos(a), .34 * math.sin(a), 0)], .018, INK(), E)
    cyl(INK(), E, (0, 0, 1.10), .022, .45)
    H = K.empty("tlh", (0, 0, 1.42), E)
    V.lathe("tlh", [(.0, .30), (.14, .28), (.19, .12), (.25, -.12), (.24, -.12), (.17, .10)], INK(), H, n=50).rotation_euler = (-PI / 2, 0, 0)
    ON = cyl(glow("o_tlo", (1, .82, .44), 1.5), H, (0, -.10, 0), .225, .01, (PI / 2, 0, 0), n=50)
    OF = cyl(K.pbr("o_tlf", (.30, .20, .10), .3, coat=.6), H, (0, -.09, 0), .225, .01, (PI / 2, 0, 0), n=50)
    for q in (-1, 1):
        hb(INK(), H, (q * .30, -.16, 0), (.08, .008, .20), (0, 0, q * -.5), bevel=.004)
    return E, H, ON, OF


def _sweat(n=9):
    return [(ball(K.pbr("o_swt", (.40, .60, .48), .05, coat=1., sss=.4), None, (0, 0, -9), 1.), 2.4 * i, i / n) for i in range(n)]


def _drip(SW, t, c, a=1.):
    for o, g, p in SW:
        f = (.9 * t + p) % 1
        o.location = c + Vector((.34 * math.cos(g) * (1 + .5 * f), -.12 + .16 * math.sin(g), .30 + .16 * f - .75 * f * f))
        o.scale = (.026 * a + .0003, .026 * a + .0003, .036 * a + .0003)


def s_lamps(S, T):
    """Triumph: Dabdoub with a gold laurel on the drum; Burghi throws switch after switch, seven great lamps turn their heads and hit him, warm circles; the applause storm; a first drop on his forehead."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(56)
    cyl(S0.TOM(), None, (.55, 3.65, .24), .52, .46, n=70)
    for zz in (.03, .47):
        ring(CREAM(), None, (.55, 3.65, zz), .53, .028, (0, 0, 0))
    d = Dab()
    for i in range(12):
        a = PI * (.08 + .84 * i / 11)
        ball(GOLDF(), d.H, (.21 * math.cos(a), .02, .10 + .20 * math.sin(a)), (.050, .014, .024), (0, PI / 2 - a + .5, 0))
    LP = [_lamp(None, (x, y, 0), yw, 1.) for x, y, yw in ((-1.55, 4.5, .55), (-.55, 4.95, .35), (1.75, 4.9, -.4), (2.35, 4.2, -.7))]
    sp = spot(None, (.55, 3.65, .49), .50, .05)
    b = master()
    SB = K.empty("swb", (-1.15, 2.95, 0))
    hb(O.WOOD(0), SB, (0, 0, .45), (.26, .10, .45), bevel=.02)
    LV = []
    for i in range(4):
        E = K.empty("lev", (-.17 + .115 * i, -.09, .80), SB)
        cyl((S0.TOM(), MUST())[i % 2], E, (0, 0, .10), .018, .20)
        ball((S0.TOM(), MUST())[i % 2], E, (0, 0, .21), .034)
        LV.append(E)
    l = K.light("SPOT", (.55, 1.9, 3.2), 10, (1, .80, .44), .3)
    l.data.spot_size, l.rotation_euler = .7, (.62, 0, 0)
    l.visible_glossy = False
    SW = _sweat(6)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        n = 4 * seg(u, .12, .62)
        pu.put(t, .6 + .15 * n, 1.)
        for i, (E, H, ON, OF) in enumerate(LP):
            on = n >= i + .6
            ON.location.y, OF.location.y = (-.10, -.05) if on else (-.05, -.10)
            H.rotation_euler = (.25 - .5 * (1 - ease(seg(n, i, i + .6))), 0, 0)
            LV[i].rotation_euler = (lerp(-.7, .7, ease(seg(n, i + .2, i + .6))), 0, 0)
        l.data.energy = 60 * n
        sp.scale = (.25 * n + .001,) * 2 + (1,)
        d.put(t, (.55, 3.62, .48), -.12, up=.95, wave=1. - .7 * seg(u, .65, .85), look=(-.1, .1 + .3 * seg(u, .6, .8)), wide=lerp(1.2, .8, seg(u, .6, .85)), brow=.6, s=.80, blink=lt - 2.2)
        _drip(SW, t, Vector((.55, 3.40, 1.05)), seg(u, .66, .8))
        p = abs(math.sin(PI * n)) * (n < 4)
        bu(T, t, lt, b, -1.02, 3.35, lerp(.05, .55, seg(u, .62, .70)), look=(lerp(.0, .7, seg(u, .62, .70)), lerp(-.3, .1, seg(u, .62, .7))), wide=1.2, brow=.5, tilt=.06 * math.sin(4 * t), arms=(lerp(1.4 + .35 * p, 2.6, seg(u, .62, .7)), lerp(1.3 + .4 * p, 2.6, seg(u, .62, .7))), blink=lt - 1.2)
        dolly(u, (.40, -.05, 1.15), (-.25, .10, 1.40), (.0, 3.9, 1.12), (.05, 3.9, 1.15), 28, (-.05, .05))
        return {}
    return anim


def s_off(S, T):
    """Ziad jumps between lamp and bear, arms wide, squints; pulls plug after plug from the floor; behind him Dabdoub sways, sits down, tongue... paws hang."""
    P.air("tent46", 1.1)
    tent()
    LP = [_lamp(None, (x, y, 0), yw, 1.) for x, y, yw in ((-1.75, 4.3, .9), (1.95, 4.3, -.9))]
    d = Dab()
    z = C0.ziad()
    SW = _sweat(9)
    CB = [K.tube("cbl", [(q * 1.8, 4.2, .02), (q * 1.4, 3.4, .02), (q * .9, 3.2, .02), (q * .55, 2.7, .02)], .018, INK(), None) for q in (-1, 1)]
    PG = [K.empty("plg", (0, 0, 0)) for _ in range(2)]
    for E in PG:
        hb(S0.TOM(), E, (0, 0, 0), (.055, .04, .045), bevel=.015)
        for q in (-1, 1):
            cyl(O.BRASS(), E, (.08, q * .018, 0), .007, .06, (0, PI / 2, 0))
    ls = []
    for x in (-1.6, 1.8):
        l = K.light("SPOT", (x, 3.9, 1.6), 70, (1, .78, .40), .2)
        l.data.spot_size = 1.2
        l.rotation_euler = (0, (-1.1 if x < 0 else 1.1), 0)
        l.visible_glossy = False
        ls.append(l)
    assert CB
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .18))
        off = [ease(seg(u, .44, .48)), ease(seg(u, .72, .76))]
        for i, (E, H, ON, OF) in enumerate(LP):
            ON.location.y, OF.location.y = (-.10, -.05) if off[i] < .5 else (-.05, -.10)
            ls[i].data.energy = 80 * (1 - off[i]) + .1
        z.location = (lerp(-1.6, -.22, k), 3.10, 0)
        s = math.sin(PI * seg(u, .34, .50)) + math.sin(PI * seg(u, .62, .78))
        l_ = seg(u, .30, .38) * (1 - seg(u, .54, .60))
        r_ = seg(u, .58, .66)
        zi(T, t, z, (lerp(.56, .42, r_), -.20, lerp(1.45, 1.05 + .25 * s, r_), .1, .8 * (1 - r_) + .1), (lerp(-.56, -.42, l_), -.20, lerp(1.45, 1.05 + .25 * s, l_), -.1, .8 * (1 - l_) + .1), 1, yaw=lerp(-.35, -.15, k), brows=.2, blink=lt - .8)
        for i, E in enumerate(PG):
            q = seg(u, .40, .50) if i == 0 else seg(u, .68, .78)
            h = Vector(z.location) + Vector(((-1, 1)[i] * .44, -.26, 1.05 + .25 * math.sin(PI * q)))
            E.location = (Vector(((-1, 1)[i] * .55, 2.72, .04)) if q <= 0 else h)
            E.rotation_euler = (0, -1.2 * (q > 0), (PI if i == 0 else 0))
        si = ease(seg(u, .40, .80))
        d.put(t, (.82, 3.75, .02), -.25, up=lerp(.95, .35, si), wave=.0, look=(-.3, -.5), wide=lerp(.8, .5, si), brow=1.4, s=.92, tilt=.10 * math.sin(1.8 * t), nod=.20 * si, blink=lt - 1.1, jaw=.5)
        _drip(SW, t, Vector((.82, 3.45, 1.05 - .35 * si)), 1.)
        dolly(u, (-.35, -.15, 1.35), (.25, .15, 1.30), (-.02, 3.8, 1.12), (.12, 3.8, 1.08), 28, (.05, -.04))
        return {}
    return anim


def s_oven(S, T):
    """Burghi pushes in the old stove on a trolley as evidence, points at it, at the lamp, compares two thermometers, throws them over his shoulders."""
    P.air("tent46", 1.12)
    tent()
    pu = Public(56)
    E = K.empty("ovn", (0, 0, 0))
    im = K.pbr("o_irn", (.075, .060, .045), .45, coat=.35, bump=.3, bscale=14)
    hb(im, E, (0, .40, 1.02), (.62, .42, .72), bevel=.05)
    ring(O.BRASS(), E, (0, -.03, .98), .34, .035, (PI / 2, 0, 0))
    cyl(glow("o_ovg", (1, .30, .05), .8), E, (0, -.025, .98), .33, .03, (PI / 2, 0, 0), n=50)
    for i in range(4):
        cyl((S0.TOM(), MUST())[i % 2], E, (-.36 + .24 * i, -.04, 1.55), .055, .05, (PI / 2, 0, 0), n=30)
    cyl(im, E, (.30, .5, 1.95), .11, .55)
    hb(O.WOOD(1), E, (0, .40, .24), (.78, .50, .05), bevel=.015)
    WH = []
    for x in (-.55, .55):
        q = K.empty("whl", (x, -.12, .13), E)
        ring(PETR(), q, (0, 0, 0), .11, .022, (PI / 2, 0, 0))
        hb(CREAM(), q, (0, 0, 0), (.10, .012, .012), bevel=0)
        WH.append(q)
    b = master()
    TH = []
    for i, h in enumerate((.42, .12)):
        Q = K.empty("thm", (0, 0, 0))
        hb(CREAM(), Q, (0, 0, 0), (.075, .012, .32), bevel=.03)
        cyl(S0.TOM(), Q, (0, -.018, -.20 + h / 2), .014, h, n=16)
        ball(S0.TOM(), Q, (0, -.018, -.22), .036)
        U.number(("150", "37")[i], .075, INK(), Q, (0, -.018, .26), (PI / 2, 0, 0), ext=.002)
        TH.append(Q)
    keylight(1.2, (0, 2.8, 1.3))
    thr = .70

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        pu.put(t, .4, .8)
        k = ease(seg(u, .0, .28))
        x = lerp(2.9, .92, k)
        E.location = (x, 3.75, 0)
        for q in WH:
            q.rotation_euler = (0, x / .11, 0)
        bx = lerp(1.75, -.45, k)
        s = math.sin(3.2 * t)
        r_ = ease(seg(u, .30, .40))
        f = max(0, u - thr) * dur
        for i, Q in enumerate(TH):
            sd = (1, -1)[i]
            c = Vector((bx + sd * .46, 2.90, 1.22 + sd * .07 * s))
            Q.location = (c + Vector((sd * .9 * f, 1.2 * f, 2.4 * f - 2.8 * f * f)) if r_ > .5 else Vector((0, 0, -9)))
            Q.rotation_euler = (0, sd * 7 * f, 0)
        bu(T, t, lt, b, bx, 3.2, lerp(-.6, .10, r_), look=(.5 * s if u < thr else 0, -.2 if u < thr else .1), wide=1.4, brow=1.2, tilt=.05 * s, arms=(lerp(1.7, 2.0 - .1 * s, r_) + .6 * (f > 0), lerp(1.7, 2.0 + .1 * s, r_) + .6 * (f > 0)), blink=lt - 1.)
        dolly(u, (-.45, .10, 1.40), (.20, .25, 1.35), (.10, 3.9, 1.15), (.05, 3.9, 1.18), 28, (-.04, .05))
        return {}
    return anim


def s_two(S, T):
    """Two beds of a scale: on the left the dry barrel in a night cap, sleeps, a flame under it, nothing; on the right the wet walking one on a wheel like a hamster, under a small lamp, puffs; Ziad between, both hands."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    for x in (-.95, .95):
        cyl(O.WOOD(1), None, (x, 3.7, .30), .55, .60, n=70)
        ring(CREAM(), None, (x, 3.7, .59), .55, .022, (0, 0, 0))
    d1, d2 = Dab(bow=False), Dab()
    NC = K.empty("ncp", (0, 0, 0))
    K.tube("ncp", [(0, 0, 0), (.03, 0, .10), (.12, 0, .17), (.22, 0, .13)], .10, MUST(), NC, [1.2, .9, .5, .2])
    ball(PETR(), NC, (.24, 0, .12), .045)
    hb(PETR(), None, (-.95, 3.68, .64), (.44, .32, .05), bevel=.04)
    FM = [K.prim("cone", "flm", glow("o_fla%d" % (i % 2), ((1, .42, .07), (1, .64, .16))[i % 2], 1.2), None, loc=(-.95 + .55 * math.cos(2 * PI * i / 12), 3.7 + .52 * math.sin(2 * PI * i / 12), .68), radius1=.055, radius2=.003, depth=.26, vertices=10) for i in range(12)]
    WL = K.empty("hwl", (.95, 3.75, 1.22))
    for y in (-.20, .20):
        ring(O.BRASS(), WL, (0, y, 0), .58, .018, (PI / 2, 0, 0))
    for i in range(18):
        a = 2 * PI * i / 18
        cyl(CREAM(), WL, (.58 * math.cos(a), 0, .58 * math.sin(a)), .012, .40, (PI / 2, 0, 0), n=10)
    for q in (-1, 1):
        K.tube("hwl", [(.95, 3.75 + .24 * q, 1.22), (.95 + .3, 3.75 + .24 * q, .6)], .018, O.BRASS(), None)
    LP = K.empty("lmp", (.95, 3.75, 2.05))
    V.lathe("lmp", [(.05, .14), (.22, -.04), (.21, -.05), (.04, .12)], S0.TOM(), LP, n=40)
    ball(glow("o_blb", (1, .80, .42), 1.5), LP, (0, 0, -.02), .08)
    cyl(INK(), LP, (0, 0, 1.1), .010, 2.)
    SW = _sweat(7)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        br = 1 + .02 * math.sin(1.6 * t)
        d1.put(0, (-.95, 3.62, .68), 0, tun=1., s=.68 * br, rot=(0, 0, -1.2))
        NC.location, NC.rotation_euler = (-1.26, 3.52, .98), (0, -.5, 0)
        for i, o in enumerate(FM):
            o.scale = (1, 1, 1 + .5 * math.sin(14 * t + 2.3 * i))
        WL.rotation_euler = (0, 3.0 * t, 0)
        d2.put(1.5 * t, (.95, 3.75, .68), PI / 2, walk=1.5, look=(0, -.1), wide=.8, brow=1.2, s=.52, jaw=.5 + .3 * math.sin(7 * t), blink=lt - 1.4)
        _drip(SW, t, Vector((1.15, 3.55, .92)), seg(u, .3, .5))
        z.location = (.0, 4.1, 0)
        q = ease(seg(u, .46, .56))
        zi(T, t, z, (lerp(.24, .46, q), -.34, lerp(1.0, 1.35, q), .1, .5), (lerp(-.46, -.24, q), -.34, lerp(1.35, 1.0, q), -.1, .5), 1, yaw=lerp(-.4, .4, q), brows=.8, blink=lt - 1.1)
        dolly(u, (-.35, .0, 1.35), (.30, .10, 1.45), (-.08, 3.9, 1.18), (.08, 3.9, 1.20), 27, (.05, -.04))
        return {}
    return anim


def s_heat(S, T):
    """Burghi sits down at the bear's bench, puts a thermometer in his own mouth, reads: hot plate; then holds it carefully at a finger's distance to Dabdoub, fans him with his hat."""
    P.air("tent46", 1.0)
    tent()
    b = master(hat_=False)
    d = Dab()
    hb(O.WOOD(1), None, (.60, 3.55, .30), (.62, .26, .05), bevel=.015)
    for x in (.15, 1.05):
        hb(O.WOOD(0), None, (x, 3.55, .13), (.05, .22, .13), bevel=.01)
    HT = K.empty("hts", (0, 0, 0))
    tophat(HT, .9)
    TM = K.empty("thm", (0, 0, 0))
    V.lathe("thm", [(.0, -.20), (.020, -.18), (.020, .14), (.030, .15), (.030, .24), (0, .25)], CREAM(), TM, n=24)
    cyl(S0.TOM(), TM, (0, -.018, -.02), .008, .26, n=10)
    SW = _sweat(9)
    WD = [K.tube("wnd", [(0, 0, 0)] * 7, .010, CREAM(), None, [.2, .8, 1, 1, .8, .5, .2]) for _ in range(3)]
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        m = seg(u, .10, .16) * (1 - seg(u, .32, .38))
        c = Vector((-.34, 2.90, 1.24)) if m < .5 else Vector((-.44, 2.80, 1.38))
        k = ease(seg(u, .46, .60))
        TM.location, TM.rotation_euler = c.lerp(Vector((.12, 2.95, 1.10)), k), (0, lerp(.3 if m < .5 else 1.3, .9, k), 0)
        s = math.sin(8 * t)
        HT.location, HT.rotation_euler = (-.98, 2.95, 1.25 + .06 * s), (.0, .5 + .5 * s, .4)
        for i, o in enumerate(WD):
            f = (1.3 * t + i / 3) % 1
            A.pts(o, [(-.65 + 1.1 * f + .10 * j, 2.98, 1.0 + .10 * i + .03 * math.sin(2 * j + 6 * t) - 12 * (u < .5)) for j in range(7)])
        d.put(t, (.60, 3.50, .36), -.25, up=.80, look=(-.5, .0), wide=.75, brow=1.2, s=.78, wave=.0, tilt=.08 * math.sin(1.6 * t), nod=.10, blink=lt - 1.2, jaw=.4)
        _drip(SW, t, Vector((.60, 3.30, .92)), 1 - .5 * k)
        bu(T, t, lt, b, -.62, 3.2, .45, look=(lerp(.1, .7, seg(u, .36, .46)), lerp(-.4, -.1, seg(u, .36, .46))), wide=lerp(1., 1.3, k), brow=1.0, tilt=.06 * math.sin(2 * t), nod=.04, arms=(1.8 + .15 * s, lerp(1.9, 2.0, k)), blink=lt - 1.3)
        dolly(u, (.40, .15, 1.40), (-.05, .55, 1.25), (.0, 3.6, 1.10), (.05, 3.6, 1.05), 28, (-.04, .04))
        return {}
    return anim


def s_body(S, T):
    """A row of five: penguin... a child figure, a cat, a hen, a loaf, Burghi's kettle, all with thermometers: the one of the person says 37, the needle glows; Ziad puts a hand on his own forehead, then nods to the bear in a wet towel."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    SC = K.empty("scl", (.72, 4.6, 0))
    hb(O.WOOD(1), SC, (0, .05, 1.38), (.36, .05, 1.36), bevel=.06)
    hb(CREAM(), SC, (0, -.01, 1.42), (.27, .02, 1.18), bevel=.04)
    cyl(GLASS(.2), SC, (-.05, -.06, 1.45), .055, 1.95, n=30)
    ball(S0.TOM(), SC, (-.05, -.06, .42), .12)
    MC = cyl(S0.TOM(), SC, (-.05, -.065, .9), .040, 1., n=30)
    for i in range(11):
        hb(INK(), SC, (.10, -.035, .62 + .155 * i), (.055 if i % 5 == 0 else .032, .004, .006), bevel=0)
    NM = U.number("37", .52, S0.TOM(), None, (1.62, 4.4, 1.55), (PI / 2, 0, 0), ext=.04)
    AR = K.empty("arw", (1.22, 4.45, 1.72))
    K.prim("cone", "arw", S0.TOM(), AR, loc=(0, 0, 0), rot=(0, -PI / 2, 0), radius1=.10, radius2=.004, depth=.20, vertices=4)
    d = Dab()
    TW = [ball(PETR(), d.H, (.0, .0, .20), (.20, .17, .055)), ball(PETR(), d.H, (.12, .02, .25), (.09, .08, .05))]
    assert TW
    hb(O.WOOD(1), None, (-.02, 3.75, .20), (.42, .28, .20), bevel=.02)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .36))
        h = lerp(.25, 1.30, k) + .012 * math.sin(3 * t)
        MC.scale = (1, 1, h)
        MC.location = (-.05, -.065, .42 + h / 2)
        q = ease(seg(u, .32, .42))
        NM.scale = (q * (1 + .06 * math.sin(5 * t)) + .001,) * 3
        AR.scale, AR.location = (q + .001,) * 3, (1.18 + .04 * math.sin(6 * t), 4.45, 1.72)
        d.put(t, (-.02, 3.72, .40), -.1, up=.85, look=(.4, .2), wide=.9, brow=.9, s=.62, wave=.1, blink=lt - 1.4)
        z.location = (-.98, 3.25, 0)
        f = ease(seg(u, .56, .68))
        zi(T, t, z, (lerp(.46, .20, f), lerp(-.24, -.24, f), lerp(1.35, 1.62, f), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.55, .25, f), pitch=.05 * f, brows=.8, blink=lt - 1.1)
        dolly(u, (-.40, .0, 1.35), (.25, .15, 1.45), (.0, 4.0, 1.22), (.12, 4.0, 1.25), 27, (.04, -.04))
        return {}
    return anim


def s_ring(S, T):
    """A boxing ring: in one corner Dabdoub with a belt of small stars... frost, flame and rocket; in the other a smiling yellow day: a small round sun with a straw hat and slippers; it only waves; he falls on his back; Burghi as referee counts, drops the bell."""
    P.air("tent46", 1.12)
    tent()
    pu = Public(56)
    hb(CREAM(), None, (.10, 3.95, .14), (1.75, .95, .14), bevel=.02)
    hb(S0.TOM(), None, (.10, 2.985, .13), (1.75, .015, .13), bevel=0)
    for x in (-1.6, 1.8):
        for y in (3.08, 4.82):
            cyl(PETR(), None, (x, y, .75), .05, 1.0)
            ball(O.BRASS(), None, (x, y, 1.28), .07)
    for zz in (.62, .88, 1.14):
        cyl((MUST(), CREAM(), S0.TOM())[int((zz - .6) / .25)], None, (.10, 4.82, zz), .018, 3.4, (0, PI / 2, 0))
    d = Dab()
    BE = K.empty("blt", (0, .20, .26), d.B)
    ring(GOLDF(), BE, (0, 0, 0), .275, .032, (PI / 2, 0, 0))
    ball(GOLDF(), BE, (0, 0, .28), (.10, .08, .04))
    GL = [ball(S0.TOM(), J, (0, -.02, -.20), (.095, .10, .085)) for j, q, J in d.L if j == 0]
    assert GL
    SU = K.empty("sny", (0, 0, 0))
    ball(MUST(), SU, (0, 0, .62), .36)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cone", "sny", MUST(), SU, loc=(.47 * math.cos(a), .02, .62 + .47 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.075, radius2=.004, depth=.20, vertices=12)
    sy = Eyes(SU, (0, -.33, .72), .95)
    K.tube("sny", [(-.13, -.33, .54), (-.06, -.36, .49), (.06, -.36, .49), (.13, -.33, .54)], .014, INK(), SU)
    ST = K.empty("sth", (.03, 0, .93), SU)
    ST.rotation_euler = (-.1, .12, 0)
    V.lathe("sth", [(.36, .0), (.37, .015), (.18, .03), (.165, .16), (.10, .19), (0, .19)], K.pbr("o_stw", (.62, .42, .14), .9, bump=1., bscale=30), ST, n=50)
    ring(S0.TOM(), ST, (0, 0, .05), .175, .020, (0, 0, 0))
    HD = K.empty("snh", (-.40, -.10, .60), SU)
    K.tube("snh", [(0, 0, 0), (-.14, -.02, .08), (-.20, -.04, .24)], .035, MUST(), HD)
    ball(CREAM(), HD, (-.20, -.04, .28), .065)
    for q in (-1, 1):
        K.tube("sny", [(q * .12, 0, .30), (q * .13, 0, .10)], .035, MUST(), SU)
        ball(PETR(), SU, (q * .13, -.05, .05), (.075, .13, .05))
    b = master()
    keylight(1.2, (0, 2.8, 1.3))
    hit = .42

    def anim(t, lt, u):
        pu.put(t, .4 + .6 * (u > hit), .9)
        SU.location, SU.rotation_euler = (1.15, 3.55, .28 + .02 * abs(math.sin(4 * t))), (0, .05 * math.sin(2.5 * t), .25)
        w = seg(u, .24, .32)
        HD.rotation_euler = (0, .5 * math.sin(8 * t) * w, 0)
        sy.put(look=(-.5, .0), wide=1., brow=.3, blink=lt - 1.1)
        f = ease(seg(u, hit, hit + .18))
        j = abs(math.sin(7 * t)) * (u < hit)
        d.put(t, (-.35, 3.60, .28 + .06 * j), lerp(.45, .1, f), up=lerp(1., 1.62, f), look=(.5 * (1 - f), .1), wide=lerp(1.2, .45, f), brow=.8, s=.80, wave=.9 * (1 - f), jaw=.6 * f, blink=lt - 1.9)
        q = seg(u, .62, 1.)
        s = abs(math.sin(PI * 3 * q)) * (q > 0)
        bu(T, t, lt, b, .42, 4.35, lerp(0, -.45, f), z=.28, look=(lerp(.0, -.6, f), lerp(.1, -.4, f)), wide=lerp(1.1, 1.7, f), brow=lerp(.4, 1.4, f), nod=.15 * s, arms=(2.0 + .5 * s, 1.6), blink=lt - 1.5)
        dolly(u, (-.40, -.10, 1.25), (.20, .10, 1.40), (.12, 3.9, .98), (.12, 3.9, .95), 28, (-.05, .05))
        return {}
    return anim


def s_half(S, T):
    """A day in one shot: the Sun goes over a dry field from left to right; ten bears in a row fold down one after another, five at the end lie, five small shadows stay standing; Ziad has taken off the scarf."""
    P.air("eve46", 1.1)
    ground((.46, .28, .10), (.40, .22, .075))
    SU = ball(glow("o_su3", (1, .66, .18), 1.25), None, (0, 0, -9), 1.5)
    l = K.light("SUN", (0, 0, 6), 3.0, (1, .80, .50), .03)
    ds = [Dab(bow=False) for _ in range(10)]
    cloud_ = [C0.cloud(i) for i in range(3)]
    z = C0.ziad()
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(u)
        a = lerp(-1.15, 1.0, k)
        SU.location = (13 * math.sin(a), 26, 1.0 + 8.5 * math.cos(a))
        l.rotation_euler = (.55, a * .8, 0)
        for i, c in enumerate(cloud_):
            c.location, c.scale = (-6 + 4.6 * i + .25 * t, 15, 4.0 + .5 * (i % 2)), (1.2,) * 3
        OR = (3, 6, 1, 8, 4)
        for i, d in enumerate(ds):
            f = ease(seg(u, .20 + .13 * OR.index(i), .34 + .13 * OR.index(i))) if i in OR else 0.
            x, y = -.50 + .52 * (i % 5), 3.45 + .75 * (i // 5)
            d.put(t + i, (x + .26 * (i // 5), y, .02), -.15, up=.95 * (1 - f), look=(-.2, -.2 + .4 * f), wide=lerp(.85, .4, f), brow=1.3, s=.56, wave=.0, tilt=.08 * math.sin(1.5 * t + i) * (1 - f), nod=.15, jaw=.3, blink=0. if f > .9 else lt - 1.1 - .23 * i, rot=(0, 1.35 * f, -.15))
        z.location = (-1.25, 3.45, 0)
        zi(T, t, z, (.26, -.24, 1.0, .1, .2), (-.26, -.24, 1.0, -.1, .2), 1, yaw=.45, pitch=.14, brows=1.1, blink=lt - 1.3)
        dolly(u, (-.30, -.25, 1.65), (.25, .20, 1.40), (.08, 4.1, 1.05), (.20, 4.0, .85), 28, (.03, -.03))
        return {}
    return anim


def s_shade(S, T):
    """Alarm: Burghi races with hat, umbrella, a palm leaf, a whole tent cloth, the crowd passes buckets; a large green leaf comes down over the bear, drops of water; it gets quiet and cool; one paw moves."""
    P.air("tent46", 1.05)
    tent()
    pu = Public(56)
    d = Dab()
    hb(O.WOOD(1), None, (.62, 3.45, .10), (.75, .42, .10), bevel=.02)
    hb(GREEN(1), None, (.62, 3.45, .215), (.68, .36, .025), bevel=.02)
    b = master()
    n = 30
    a, f = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, n))
    LF = K.empty("lef", (0, 0, 0))
    K.mesh("bgl", np.stack([1.25 * (f - .45) * 1.5, .62 * a * np.sin(PI * np.clip(f, .02, .98)) ** .6, .16 * np.sin(PI * f) + .06 * a ** 2], -1).reshape(-1, 3), OK.grid(14, n), GREEN(1), LF).modifiers.new("s", "SOLIDIFY").thickness = .03
    K.tube("bgl", [(-.85, 0, .02), (-.2, 0, .13), (.5, 0, .13), (1.02, 0, .02)], .020, GREEN(0), LF)
    BK = []
    for i in range(5):
        E = K.empty("bkt", (0, 0, 0))
        V.lathe("bkt", [(0, 0), (.08, 0), (.115, .19), (.105, .19), (.10, .14), (0, .14)], (S0.TOM(), MUST())[i % 2], E, n=30)
        cyl(DROP(), E, (0, 0, .145), .10, .012, n=30)
        BK.append(E)
    RD = [(ball(K.pbr("o_swt", (.40, .60, .48), .05, coat=1., sss=.4), None, (0, 0, -9), .022), 2.4 * i, i / 26) for i in range(26)]
    l = K.light("SPOT", (.62, 3.0, 3.2), 90, (1, .72, .34), .3)
    l.data.spot_size = .8
    l.visible_glossy = False
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, .7 * (1 - seg(u, .6, .7)), 1.)
        run = 1 - ease(seg(u, .40, .50))
        s = math.sin(5.5 * t)
        bu(T, t, lt, b, lerp(-.48, -.70 + .55 * math.sin(4.2 * t), run), lerp(3.1, 3.2, run), lerp(.55, 1.2 * math.cos(4.2 * t), run), look=(.7 * (1 - run) + .3 * s * run, -.2), wide=lerp(1.2, 1.6, run), brow=1.3, tilt=.10 * s * run + .06, arms=(2.0 + .5 * s * run, lerp(2.35, 2.1 - .5 * s, run)), blink=lt - 1.)
        k = ease(seg(u, .36, .54))
        LF.location, LF.rotation_euler = Vector((-2.2, 3.2, 2.7)).lerp(Vector((.52, 3.30, 1.18 + .02 * math.sin(1.6 * t))), k), (-.10, .05 + .3 * (1 - k), .05)
        l.data.energy = 90 * (1 - k) + 5
        for i, E in enumerate(BK):
            g = (seg(u, .04, .46) * 2.2 + i / 5) % 1
            E.location, E.rotation_euler = (lerp(-2.4, 2.8, g), 4.55, .95 + .22 * abs(math.sin(5 * PI * g))), (0, .2 * math.sin(9 * t + i), 0)
        for o, g, p in RD:
            h = (.8 * t + p) % 1
            o.location = (.62 + .85 * math.sin(g) * .9, 3.40 + .25 * math.cos(g), 1.12 - .9 * h) if u > .52 else (0, 0, -9)
        q = ease(seg(u, .72, .88))
        d.put(t, (.62, 3.42, .24), -.55, walk=.25 * q, look=(-.3, .1), wide=lerp(.35, .8, q), brow=1.0, s=.82, nod=.28 * (1 - q), blink=0. if u < .72 else lt - 9, jaw=.2)
        dolly(u, (-.45, -.15, 1.45), (.15, .45, 1.10), (.05, 3.8, 1.05), (.18, 3.7, .85), 28, (-.05, .02))
        return {}
    return anim
