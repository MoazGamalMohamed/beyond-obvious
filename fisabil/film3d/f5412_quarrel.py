"""FILM 54, scene 12: eighty years of quarrel

Lines: 0 B and did the scholars believe that it is an egg? | 1 Z they quarrelled about it eighty years! | 2 B eighty years?! over an egg?! | 3 Z one said: impossible! and another said: possible! | 4 B and why did they not ask the people of the country? | 5 Z they knew, and nobody believed them! | 6 B what a loss! one question was enough! | 7 Z then a young scholar travelled, and found the egg himself! | 8 B I shall write in the shop: ask before you quarrel!"""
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
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, shrimp, spool, stitches, thimble, threadriver, ziad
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
SOURCES = [(1, 1, "History Today"), (3, 3, "History Today"), (5, 5, "History Today"), (7, 7, "History Today")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_panel)), dict(t0=w(1) - .3, f=live(s_years)), dict(t0=w(2) - .3, f=live(s_dust)), dict(t0=w(3) - .3, f=live(s_seesaw)),
            dict(t0=w(4) - .3, f=live(s_phone)), dict(t0=w(5) - .3, f=live(s_ears)), dict(t0=w(6) - .3, f=live(s_library)), dict(t0=w(7) - .3, f=live(s_boat)),
            dict(t0=w(8) - .3, f=live(s_sampler))]


def _book(par, loc, s=1., i=0, rot=(0, 0, 0), th=.07):
    E = K.empty("bok", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    hb(FELT(i), E, (0, 0, 0), (.20, th, .27), bevel=.012)
    hb(PAPER(), E, (.015, 0, 0), (.195, th * .82, .255), bevel=0)
    hb(THR((i + 3) % 8), E, (-.203, 0, .10), (.004, th * .8, .025), bevel=0)
    return E


def _shore(seed=61, sky="day54", k=1.8, y=5.6, w=2.6):
    """The river of threads across the picture, patchwork hills behind, reeds of pins."""
    P.air(sky, k)
    h = patch(-.10, seed, amp=.45, flat=11)
    R_ = threadriver([(-8 + 1.0 * i, y + .35 * math.sin(.7 * i)) for i in range(17)], w, 22, seed, .06)
    r = random.Random(seed)
    for i in range(12):
        x = r.uniform(-5.5, 5.5)
        yy = y + (w / 2 + .5) + r.uniform(0, 1.2)
        pin(None, (x, yy, h(x, yy)), i, (r.uniform(-.1, .1), r.uniform(-.1, .1), 0), r.uniform(3.2, 5.5))
    return h, R_


def _egg_on(par, loc, s=1.):
    e = egg(par, s)
    e.location = loc
    return e


def s_panel(S, T):
    """The three scholars around a table under a lamp, the egg on a silver plate; they all bend over it with lenses at the same moment: six huge eyes; they straighten up, look at each other, and all three shake their heads, each in his own rhythm; the egg rolls half a turn, offended."""
    P.air("muse54", 1.6)
    shop(5, 8.6, 121)
    h = bench(.25, 5.7, 1.3, .55, .78, 6)
    V.lathe("plt", [(0, .01), (.20, .01), (.30, .05), (.30, .06), (.19, .025), (0, .02)], STEEL(), None, n=60).location = (.25, 5.35, h)
    e = _egg_on(None, (.25, 5.35, h + .10), 1.15)
    PR = [prof(i, 1.05) for i in range(3)]
    LN = [CB.lens(None, 2.0) for _ in range(3)]
    LP = K.empty("lmp", (.25, 5.7, 3.0))
    V.lathe("lmp", [(.02, .34), (.07, .30), (.36, .0), (.34, .0), (.05, .27)], FELT(0), LP, n=60)
    cyl(INK(), LP, (0, 0, 1.0), .008, 1.4, n=8)
    ball(glow("h_blb", (1, .82, .46), 1.0), LP, (0, 0, .06), (.09, .09, .09))
    LI = K.light("SPOT", (.25, 5.6, 2.95), 160, (1, .80, .48), .1)
    b, TH = burghi()
    keylight(1.1, (0, 1.6, 1.8))

    def anim(t, lt, u):
        bn = ease(seg(u, .10, .24)) * (1 - ease(seg(u, .54, .64)))
        no = seg(u, .66, .70)
        for i, f in enumerate(PR):
            x = -.72 + .97 * i
            f.R.location, f.R.rotation_euler = (x, 6.45, .02), (0, 0, (.25, 0, -.25)[i])
            hx = .25 + (x - .25) * .55
            f.pose(t, (((.25 - x) * .4, -.6) if no < .5 else (.6 * math.sin(2 * t + 2 * i), 0)), 1.0 + .3 * bn, (.4, -.3, .5)[i], yaw=(.45 * math.sin((7, 5.2, 8.6)[i] * t) if no > .5 else 0), nod=.30 * bn, lean=.30 * bn, talk=0, blink=lt - 4.5 - .2 * i, a=(.25, -.42, 1.05 + .15 * bn), b=(-.25, -.36, .95))
            LN[i].location = (hx, 5.55, h + .62 + .03 * math.sin(3 * t + i)) if bn > .3 else (0, 0, -30)
            LN[i].rotation_euler = (0, .1 * math.sin(2 * t + i), 0)
            LN[i].scale = (2.0 * max(.01, bn),) * 3
        rl = ease(seg(u, .72, .90))
        e.location.x = .25 + .10 * rl
        e.rotation_euler = (.0, 1.4 * rl, 0)
        LP.rotation_euler = (0, .05 * math.sin(1.7 * t), 0)
        LI.rotation_euler = (0, .05 * math.sin(1.7 * t), 0)
        bu(T, t, lt, b, -1.75, 4.95, .55, z=.02, look=(.7, .1) if u < .85 else (0, 0), wide=1.0, brow=.3 + .5 * (u > .7), tilt=.05 * math.sin(3 * t), arms=(1.5, 1.65), blink=lt - 2.7)
        dolly(ease(u), (-.55, 1.25, 1.35), (.65, 1.45, 1.55), (-.05, 6, 1.18), (.12, 6, 1.25), lerp(24, 27, u), (.05, -.05))
        return {}
    return anim


def s_years(S, T):
    """The quarrel through a rushing time: three scholars point at each other over the egg while behind them the wall changes: curtains, lamps, pictures, colours run by; their hair turns to snow, beards grow to the floor and round the table legs; cobwebs of thread; the egg stays as it is."""
    P.air("shop54", 1.7)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, 5, -.06), (9, 5.2, .05), bevel=0)
    WL = []
    for k in range(6):
        E = K.empty("wal", (0, 8.8, 0))
        hb(FELT((2, 7, 6, 1, 5, 0)[k]), E, (0, 0, 2.6), (3.0, .06, 2.7), bevel=0)
        for i in range(9):
            if k % 3 == 0:
                hb(THR((4, 1)[i % 2]), E, (-2.7 + .68 * i, -.07, 2.6), (.03, .012, 2.7), bevel=0)
            elif k % 3 == 1:
                for j in range(6):
                    button(E, (-2.7 + .68 * i, -.08, .5 + .75 * j), .10, i + j)
            else:
                hb(THR((0, 4, 3)[i % 3]), E, (-2.7 + .68 * i, -.07, 2.6), (.20, .012, .20), (0, PI / 4, 0), bevel=0)
        hb(O.WOOD(k % 3), E, (0, -.10, .12), (3.0, .05, .14), bevel=.01)
        hb(O.WOOD((k + 1) % 3), E, (0, -.12, 2.35), (.62, .05, .48), bevel=.02)
        hb(IVOR(), E, (0, -.16, 2.35), (.52, .03, .38), bevel=0)
        ball(FELT(k + 3), E, (0, -.20, 2.35), (.20 + .03 * k, .02, .16))
        for q in (-1, 1):
            cyl(BRAS(), E, (q * 1.7, -.16, 2.25), .025, .4)
            ball(glow("h_blb", (1, .82, .46), 1.0), E, (q * 1.7, -.16, 2.52), (.08, .06, .11))
        WL.append((E, k))
    h = bench(.1, 5.7, 1.15, .5, .78, 0)
    _egg_on(cushion(None, (.1, 5.5, h), .8, 2, 0), (0, 0, .28), 1.1)
    PR = [prof(i, 1.05) for i in range(3)]
    BE = []
    wm = K.pbr("h_whb", (.62, .54, .40), .95, bump=1.2, bscale=30)
    n = 14
    for i in range(3):
        BE.append((K.tube("bed", [(0, 0, -.1 * j) for j in range(n)], .10, wm, None, [.8, 1.1, 1.2, 1.2, 1.2, 1.1, 1.1, 1, 1, .9, .8, .7, .5, .2]), i))
    WBS = [(K.tube("web", [(0, 0, .1 * j) for j in range(8)], .006, IVOR(), None), i) for i in range(7)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        sc = 14 * ease(seg(u, .06, .92))
        for E, k in WL:
            x = (6.0 * k - 6.0 * sc / 2.6) % 36 - 12
            E.location.x = x
        k_ = seg(u, .10, .90)
        for i, f in enumerate(PR):
            x = (-1.25, .15, 1.50)[i]
            y = (5.7, 6.75, 5.7)[i]
            f.R.location, f.R.rotation_euler = (x, y, .02), (0, 0, (.9, 0, -.9)[i])
            s = max(0, math.sin(4.2 * t + 2.1 * i))
            f.pose(t, ((.5, 0), (.7 * math.sin(3 * t), -.1), (-.5, 0))[i], 1.0, -.9, yaw=.15 * math.sin(4 * t + i), nod=.10 * s, lean=.12 * s, talk=s, blink=lt - 2.0 - .7 * i, a=(.20, -.30 - .18 * s, 1.0 + .25 * s), b=(-.20, -.30, .92))
        for o, i in BE:
            L_ = 2.9 * ease(k_)
            x, y = (-1.25, .15, 1.50)[i], (5.7, 6.75, 5.7)[i]
            d = Vector(((.78, -.30, 0), (0, -1, 0), (-.78, -.30, 0))[i])
            s = Vector((x, y, 1.22)) + d * .20
            P_ = []
            for j in range(n):
                q = j / (n - 1) * L_
                if q < 1.12:
                    c = s + d * (.10 * min(1, q)) + Vector((0, 0, -q))
                else:
                    e = q - 1.12
                    c = s + d * (.10 + .75 * e) + Vector((.14 * math.sin(4 * e + i), -.12 * e, -1.12 + .02))
                P_.append(c + Vector((.02 * math.sin(3 * t + j), 0, 0)))
            A.pts(o, P_)
        for o, i in WBS:
            g = seg(u, .5 + .05 * i, .75 + .05 * i)
            a, c = Vector((-.95 + .33 * i, 5.25, h - .02)), Vector((-.6 + .28 * i, 5.42, h + .62 - .08 * (i % 3)))
            A.pts(o, [a.lerp(c, j / 7 * max(g, .001)) + Vector((0, 0, -.06 * math.sin(PI * j / 7))) for j in range(8)] if g > 0 else [Vector((0, 0, -30 - .01 * j)) for j in range(8)])
        dolly(ease(u), (-.45, 1.05, 1.25), (.55, 1.25, 1.55), (.0, 6, 1.12), (.12, 6, 1.18), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_dust(S, T):
    """Burghi has listened to them: he stands there grey with dust, a bird's nest on his thimble; a flick: a cloud; behind the cloud a calendar as high as a house, eighty leaves; it falls on him leaf by leaf; only his two eyes look out of the heap of paper, and the egg on top."""
    P.air("shop54", 1.8)
    shop(0, 8.8, 123)
    b, TH = burghi()
    PF = Puff(20, (.44, .38, .26), .6, 123)
    NS = K.empty("nst", (0, 0, .33), TH)
    for i in range(3):
        ring(K.pbr("h_bsk", (.52, .32, .11), .8, bump=1.2, bscale=26), NS, (0, 0, .03 * i), .13 + .015 * i, .025)
    CA = K.empty("cal", (.75, 7.8, 0))
    hb(O.WOOD(1), CA, (0, .10, 1.9), (1.05, .05, 1.75), bevel=.03)
    hb(FELT(0), CA, (0, -.02, 3.35), (.98, .07, .22), bevel=.03)
    for i in range(5):
        ring(BRAS(), CA, (-.7 + .35 * i, -.06, 3.55), .07, .016, (0, PI / 2, 0))
    hb(PAPER(), CA, (0, .0, 1.75), (.92, .03, 1.38), bevel=0)
    LV = []
    r = random.Random(5)
    for i in range(34):
        e = K.empty("lev", (0, 0, -30))
        hb(PAPER(), e, (0, 0, 0), (.30, .004, .38), bevel=0)
        for a in range(4):
            for c in range(4):
                hb(INK(), e, (-.18 + .12 * a, -.007, .22 - .13 * c), (.028, .002, .010), bevel=0)
        a = r.uniform(0, 6.28)
        rr = r.uniform(.12, .75)
        LV.append((e, i, Vector((-.35 + rr * math.cos(a), 5.05 + .55 * rr * math.sin(a) - .10, .05 + .75 * max(0, 1 - rr / .8) * i / 34 + .012 * i)), r.uniform(-1, 1), r.uniform(0, 3)))
    eg = egg(None, 1.0)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        fk = seg(u, .16, .20)
        n_ = 34 * seg(u, .30, .84)
        dn = .62 * ease(seg(u, .45, .88))
        bu(T, t, lt, b, -.35, 5.25, .10, z=.02 - dn, look=(0, .2) if u < .28 else (.4 * math.sin(3 * t), .3), wide=.8 + .6 * (u > .22), brow=-.2 + 1.0 * (u > .22), tilt=.14 * math.sin(40 * t) * (.14 < u < .22) + .04 * math.sin(3 * t), arms=(1.4 + .8 * (.14 < u < .5), 1.4 + .8 * (.24 < u < .5)), blink=lt - 9 if u > .2 else lt - .6)
        PF.put(seg(u, .17, .50), (-.35, 4.95, 1.1), .9)
        for e, i, g, a, c in LV:
            q = min(1, max(0, (n_ - i) / 5))
            if q <= 0:
                e.location = (0, 0, -30)
                continue
            s = Vector((.75, 7.65, 1.75))
            k = ease(q)
            e.location = s.lerp(g, k) + Vector((.5 * math.sin(4 * q + c) * (1 - q) * q * 3, 0, 1.3 * math.sin(PI * q)))
            e.rotation_euler = (lerp(0, PI / 2 + .25 * a, k), .8 * math.sin(6 * q + i) * (1 - q), lerp(0, c, k))
        tp = ease(seg(u, .84, .93))
        eg.location = Vector((-.35, 5.15, 2.9)).lerp(Vector((-.35, 5.12, 1.78)), tp) if u > .84 else (0, 0, -30)
        dolly(ease(u), (-.85, 1.65, 1.35), (.35, 1.05, 1.15), (-.35, 6, 1.35), (-.05, 6, 1.12), lerp(27, 23, u), (-.05, .05))
        return {}
    return anim


def s_seesaw(S, T):
    """A seesaw made of a ruler over a thimble: on one end one scholar: no! down he goes; on the other end the other: yes! down he goes; faster and faster; in the middle, the egg wobbles; in the end both stand still in balance and the third one sits asleep under it."""
    P.air("day54", 1.9)
    h = patch(-.05, 124, amp=.42, flat=10)
    button(None, (4.0, 24, 6.4), 1.15, 1)
    tree((-5.0, 11.5, 0), 1.5, 1)
    thimble(None, (.15, 5.9, 0), 2.1)
    BD = K.empty("ssw", (.15, 5.9, .76))
    hb(FELT(1), BD, (0, 0, 0), (1.95, .24, .035), bevel=.015)
    for i in range(37):
        hb(INK(), BD, (-1.8 + .1 * i, -.243, .012), (.006, .004, .020 if i % 5 else .034), bevel=0)
    A1, A2, SL = prof(1, .95), prof(2, .95), prof(0, .95)
    ne = K.empty("cup", (0, 0, .035), BD)
    ring(O.WOOD(0), ne, (0, 0, .03), .07, .025)
    eg = egg(ne, 1.1)
    PF = [Puff(8, (.40, .36, .20), .3, 124 + q) for q in (0, 1)]
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        ph = 3.0 * lt + 1.5 * lt * lt * .18
        st = 1 - ease(seg(u, .76, .84))
        a = .27 * math.sin(ph) * st
        a = max(-.24, min(.24, a * 1.3))
        BD.rotation_euler = (0, a, 0)
        for f, q, b_ in ((A1, -1, -.9), (A2, 1, .7)):
            g = max(0, q * a) / .24
            c = BD.matrix_basis @ Vector((q * 1.55, 0, .035))
            f.R.location = c + Vector((0, 0, .10 * max(0, -q * a) / .24))
            f.R.rotation_euler = (0, a * .6, -q * .35)
            f.pose(t, (-q * .6, .0), 1.0 + .2 * g, b_ if st > .5 else .1, yaw=(.35 * math.sin(15 * t) if q < 0 else 0) * g, nod=(.25 * math.sin(15 * t) if q > 0 else 0) * g, talk=.9 * g, blink=lt - 2.6 - q, a=(.22 + .15 * (1 - g), -.32, 1.0 + .45 * (1 - g)), b=(-.22 - .15 * (1 - g), -.32, 1.0 + .45 * (1 - g)))
        eg.location = (.012 * math.sin(9 * t) * st, 0, .11)
        eg.rotation_euler = (0, -a * 1.2 + .10 * math.sin(9 * t) * st, 0)
        SL.R.location, SL.R.rotation_euler = (.75, 4.75, -.02), (0, .10 * math.sin(1.3 * t), .2)
        SL.pose(t, (0, -.6), .06, .2, nod=.35 + .04 * math.sin(2 * t), tilt=.18, talk=0, blink=.05, a=(.14, -.24, .66), b=(-.14, -.24, .66))
        for p_, q in zip(PF, (-1, 1)):
            p_.put((ph / (2 * PI) - .25 * q) % 1 * 1.6 if st > .5 else 1.2, (.15 + q * 1.55, 5.7, .12), .35)
        dolly(ease(u), (.65, .65, .95), (-.45, .95, 1.35), (.25, 6, 1.12), (.10, 6, 1.12), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_phone(S, T):
    """Burghi drags in a telephone as big as a cupboard, puts the receiver in the hand of a scholar: ask! the scholar holds it the wrong way round; Burghi turns it; he puts it to his knee; Burghi draws an arrow to the ear; the cord leads out of the window over all hills to a far away river."""
    P.air("shop54", 1.8)
    shop(4, 8.8, 125)
    PH = K.empty("phn", (0, 0, 0))
    te = K.pbr("h_phn", (.040, .20, .17), .25, coat=1.)
    V.lathe("phn", [(0, 0), (.62, 0), (.64, .06), (.48, .40), (.34, .62), (.30, .66), (0, .67)], te, PH, n=70)
    cyl(BRAS(), PH, (0, -.44, .36), .25, .03, (PI / 2 - .55, 0, 0), n=60)
    for i in range(10):
        a = 2 * PI * i / 12 + .6
        cyl(INK(), PH, (.17 * math.cos(a), -.455 - .17 * math.sin(a) * .52, .365 + .17 * math.sin(a) * .85), .030, .035, (PI / 2 - .55, 0, 0), n=20)
    for q in (-1, 1):
        cyl(BRAS(), PH, (q * .22, 0, .74), .03, .18)
        K.tube("frk", [(q * .22, -.12, .86), (q * .22, 0, .80), (q * .22, .12, .86)], .028, BRAS(), PH)
    RC = K.empty("rcv", (0, 0, 0))
    K.tube("rcv", [(-.24, 0, 0), (-.12, 0, .06), (0, 0, .075), (.12, 0, .06), (.24, 0, 0)], .042, te, RC)
    for q in (-1, 1):
        V.lathe("rce", [(.0, -.08), (.095, -.08), (.10, -.05), (.05, .02), (0, .03)], (BRAS(), te)[q > 0], RC, n=40).location = (q * .25, 0, -.02)
    n = 22
    CD = K.tube("cor", [(0, 0, .1 * i) for i in range(n)], .014, INK(), None)
    C2 = K.tube("cor", [(0, 0, -30 - .01 * i) for i in range(14)], .018, INK(), None)
    f = prof(2, 1.1)
    AW = K.empty("arw", (0, 0, 0))
    K.mesh("arw", [(-.26, 0, .04), (.04, 0, .04), (.04, 0, .10), (.20, 0, 0), (.04, 0, -.10), (.04, 0, -.04), (-.26, 0, -.04)], [(0, 6, 5, 4, 3, 2, 1)], FELT(0), AW, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    b, TH = burghi()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .0, .24))
        px = lerp(-3.3, -.45, g)
        PH.location, PH.rotation_euler = (px, 5.9, .0), (0, .03 * math.sin(20 * t) * (0 < g < 1), .15)
        bx = px - 1.05
        bu(T, t, lt, b, bx + .15 * ease(seg(u, .26, .34)), 5.15, .75, z=.02, look=(.8, .1), wide=1.1, brow=.1 + .7 * math.sin(2.4 * t) * (u > .4), tilt=.08 * math.sin(5 * t), arms=(1.5, 1.8 + .3 * (u > .28)), blink=lt - 2.9)
        fx, fy = 1.35, 5.45
        f.R.location, f.R.rotation_euler = (fx, fy, .02), (0, 0, -.20)
        k = 0 if u < .46 else (1 if u < .64 else 2)
        ear = Vector((fx - .28, fy - .16, 1.42))
        kn = Vector((fx - .16, fy - .30, .50))
        up_ = Vector((fx - .22, fy - .40, 1.12))
        cr = Vector((px, 5.88, .92))
        if u < .28:
            c, ro = cr, (0, 0, .15)
        else:
            q0, q1, q2 = ease(seg(u, .28, .36)), ease(seg(u, .48, .56)), ease(seg(u, .72, .80))
            c = cr.lerp(up_, q0).lerp(kn, q1).lerp(ear, q2) + Vector((0, 0, .35 * math.sin(PI * seg(u, .28, .36))))
            ro = (PI * q0 * (1 - seg(u, .40, .45)), 1.2 * q2, .15 - .2 * q0)
        RC.location, RC.rotation_euler = c, ro
        hv = c - Vector((fx, fy, .02))
        f.pose(t, (-.5, -.3 if u < .72 else .1), 1.0 + .2 * (u > .8), .4 if u < .8 else .9, yaw=-.25, nod=.10 * (k == 1), tilt=-.12 * (u > .78), talk=0, blink=lt - 3.6, a=(.25, -.32, .95), b=(hv.x / 1.1 - .02, hv.y / 1.1, hv.z / 1.1 - .03) if u > .33 else (-.25, -.32, .95))
        s0 = Vector((px + .35, 5.7, .25))
        e0 = c + (RC.rotation_euler.to_matrix() @ Vector((.25, 0, -.08)))
        A.pts(CD, [s0.lerp(e0, i / (n - 1)) + Vector((.045 * math.sin(2.2 * i), .045 * math.cos(2.2 * i), -.35 * math.sin(PI * i / (n - 1)))) for i in range(n)])
        A.pts(C2, [Vector((px - .3 - .02 * i, 6.3 + .14 * i, .05 if i < 9 else .05 + .32 * (i - 8))) for i in range(14)])
        aw = seg(u, .66, .70)
        AW.location = Vector((fx - .98 + .05 * math.sin(10 * t), fy - .30, 1.52)) if aw > 0 else (0, 0, -30)
        dolly(ease(u), (-.95, .95, 1.25), (.85, 1.15, 1.55), (-.35, 6, 1.02), (.45, 6, 1.18), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_ears(S, T):
    """On the far bank people of the country sit round a small fire with the platypus, calm, and draw an egg into the sand; one writes a letter with an egg on it; the letter flies as a bird over the threads of the sea into the study of a scholar, who has pulled a tea cosy over both ears; the letters pile up at his door."""
    P.air("eve54", 1.7)
    h = patch(-.05, 126, amp=.40, flat=10, cols=(3, 5, 6, 3, 7, 5))
    hb(O.WOOD(1), None, (2.35, 6.6, .03), (1.35, 1.2, .05), bevel=.02)
    hb(FELT(2), None, (2.35, 7.75, 1.35), (1.35, .05, 1.35), bevel=.02)
    for i in range(3):
        hb(O.WOOD(2), None, (2.35, 7.60, .75 + .62 * i), (1.15, .14, .02), bevel=.005)
        for j in range(11):
            hb(FELT((i * 3 + j * 2) % 8), None, (1.38 + .185 * j, 7.58, .95 + .62 * i), (.065, .11, .16 + .02 * ((i + j) % 3)), bevel=.01)
    f = prof(0, 1.0)
    CO_ = K.empty("coz", (0, 0, 0))
    V.lathe("coz", [(.36, -.30), (.38, -.26), (.37, .0), (.30, .20), (.14, .32), (0, .34)], FELT(0), CO_, n=60)
    ball(FELT(1), CO_, (0, 0, .38), (.08, .08, .08))
    ring(FELT(1), CO_, (0, 0, -.27), .37, .045)
    M3._kinds()
    PL = [folk("grand", (0, 0, 0), 0, .98), folk("crouc", (0, 0, 0), 0, .92)]
    p = Plat()
    for i in range(5):
        a = 2 * PI * i / 5
        cyl(O.WOOD(1), None, (-1.45 + .12 * math.cos(a), 5.3 + .12 * math.sin(a), .10), .035, .36, (1.1 * math.sin(a), -1.1 * math.cos(a), 0), n=14)
    FI = [(ball(glow("h_fir%d" % (i % 2), ((1, .42, .08), (1, .68, .18))[i % 2], .95), None, (0, 0, 0), .1), i) for i in range(6)]
    LI = K.light("POINT", (-1.45, 5.0, .5), 30, (1, .56, .22), .15)
    a = np.linspace(0, 2 * PI, 30)
    K.tube("snd", [(-1.35 + .24 * math.cos(x), 4.45 + .15 * math.sin(x), .015) for x in a], .016, THR(4), None)
    LT = []
    for i in range(7):
        e = K.empty("ltr", (0, 0, -30))
        hb(IVOR(), e, (0, 0, 0), (.17, .11, .006), bevel=0)
        ball(FELT(7), e, (0, -.0, .008), (.035, .045, .004))
        W_ = []
        for q in (-1, 1):
            w = K.empty("lwg", (q * .16, 0, .005), e)
            K.mesh("lwg", [(0, -.09, 0), (0, .09, 0), (q * .22, .03, .02), (q * .16, -.09, .01)], [(0, 1, 2, 3)], IVOR(), w, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
            W_.append((q, w))
        LT.append((e, W_, i))
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for o, i in FI:
            k = .5 + .5 * math.sin(9 * t + 1.7 * i)
            o.location = (-1.45 + .06 * math.sin(2.1 * i), 5.3, .20 + .035 * i + .05 * k)
            o.scale = (.085 - .010 * i, .07 - .008 * i, .11 + .04 * k)
        LI.data.energy = 30 + 8 * math.sin(11 * t)
        for k, (g, x, y, ro) in enumerate(((PL[0], -2.45, 5.55, .75), (PL[1], -.70, 5.95, -.35))):
            g.R.location, g.R.rotation_euler = (x, y, h(x, y) + .03), (0, 0, ro)
            g.pose(t, ((.4, -.2), (-.3, -.3))[k], .9, .3, yaw=.10 * math.sin(1.5 * t + k), nod=.10 + .05 * math.sin(3 * t + k), talk=.6 * max(0, math.sin(5 * t)) * (k == 0) * (u < .4), blink=lt - 2.4 - k, a=(.25, -.30 - .08 * math.sin(2 * t), .92), b=(-.22, -.34, .95 + .10 * math.sin(2.4 * t)))
        p.put(t, (-1.85, 4.55, .02), .55, 1.15, (.3, .2), .8, lt - 3.1, .5, tail=.4, nod=-.1)
        f.R.location, f.R.rotation_euler = (2.45, 6.55, .08), (0, 0, -.45)
        f.pose(t, (-.2, .7) if u < .8 else (0, .8), .8, -.5, yaw=.08 * math.sin(2 * t), nod=-.08, talk=0, blink=lt - 3.9, a=(.30, -.06, 1.42), b=(-.30, -.06, 1.42))
        cz = ease(seg(u, .02, .14))
        hh = f.R.matrix_basis @ Vector((0, .0, 1.60))
        CO_.location = hh + Vector((0, 0, .35 * (1 - cz) + .02))
        for e, W_, i in LT:
            a_ = .06 + .105 * i
            q = seg(u, a_, a_ + .28)
            s, g = Vector((-.95, 5.3, 1.0)), Vector((1.45 + .10 * (i % 3), 5.95 - .06 * (i % 2), .12 + .028 * i))
            if q <= 0:
                e.location = (0, 0, -30)
                continue
            e.location = s.lerp(g, q) + Vector((0, -.3 * math.sin(PI * q), 1.25 * math.sin(PI * q) + .05 * math.sin(16 * t) * (q < 1)))
            e.rotation_euler = (.5 * (1 - q), .15 * math.sin(6 * t) * (q < 1), .4 * i if q == 1 else .2)
            for sg, w in W_:
                w.rotation_euler = (0, -sg * .8 * math.sin(18 * t + i) * (q < 1) + sg * .1, 0)
        dolly(ease(u), (-1.25, .75, 1.05), (.95, .95, 1.55), (-1.05, 6, .92), (.95, 6, 1.12), lerp(24, 23, u), (-.05, .05))
        return {}
    return anim


def s_library(S, T):
    """Eighty years of books: a corridor of shelves on both sides, books like walls; Burghi rolls through it and pulls one out: empty; the next: empty; the last one is open on a stand: only a question mark in thread; he takes it and hangs it as an earring on his ear."""
    P.air("muse54", 1.7)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, 7, -.06), (9, 8, .05), bevel=0)
    hb(FELT(0), None, (.0, 7, -.005), (.75, 7, .006), bevel=0)
    r = random.Random(7)
    for q in (-1, 1):
        for y0 in (3.4, 5.6, 7.8, 10.0):
            hb(O.WOOD(2), None, (q * 2.35, y0 - 1.06, 2.0), (.36, .05, 2.05), bevel=.015)
            for z_ in (.05, .72, 1.39, 2.06, 2.73, 3.40):
                hb(O.WOOD(1), None, (q * 2.35, y0, z_), (.34, 1.05, .03), bevel=.005)
                if z_ < 3.3:
                    y = y0 - .98
                    while y < y0 + .90:
                        w = r.uniform(.045, .085)
                        a = r.uniform(.20, .28)
                        hb(FELT(r.randrange(8)), None, (q * 2.28, y + w, z_ + .03 + a), (.24, w * .92, a), (r.uniform(-.05, .05), 0, 0), bevel=.012)
                        y += 2 * w + (r.random() < .08) * .15
    hb(FELT(3), None, (0, 12.4, 2.6), (3, .05, 2.7), bevel=0)
    cyl(glow("h_snw", (1, .76, .36), .8), None, (0, 12.3, 2.3), 1.05, .04, (PI / 2, 0, 0), n=60)
    ring(O.WOOD(1), None, (0, 12.25, 2.3), 1.07, .08, (PI / 2, 0, 0))
    ST = K.empty("std", (.85, 5.7, 0))
    cyl(O.WOOD(0), ST, (0, 0, .5), .05, 1.0)
    cyl(O.WOOD(0), ST, (0, 0, .03), .26, .06)
    TB = K.empty("stb", (0, 0, 1.05), ST)
    TB.rotation_euler = (.85, 0, 0)
    for q in (-1, 1):
        hb(FELT(0), TB, (q * .25, 0, 0), (.26, .02, .33), (0, 0, q * .12), bevel=.01)
        hb(PAPER(), TB, (q * .245, -.03, 0), (.235, .012, .30), (0, 0, q * .12), bevel=0)
    QM = K.empty("qmk", (0, 0, 0))
    K.tube("qmk", [(.11, 0, .10), (.09, 0, .20), (0, 0, .25), (-.09, 0, .20), (-.10, 0, .11), (-.04, 0, .04), (0, 0, -.01), (0, 0, -.08)], .026, THR(0), QM)
    ball(THR(0), QM, (0, 0, -.18), (.035, .03, .035))
    BK = [_book(None, (0, 0, 0), 1.25, (1, 2)[i], (0, 0, 0)) for i in range(2)]
    b, TH = burghi()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        q0, q1, q2 = ease(seg(u, .02, .20)), ease(seg(u, .30, .44)), ease(seg(u, .56, .68))
        x = lerp(lerp(-1.5, -.95, q0), -.05, q2)
        y = lerp(lerp(8.2, 6.6, q0), 5.35, q2) - .5 * q1 * (1 - q2)
        bu(T, t, lt, b, x, y, lerp(-.9, .75, q2) if u > .1 else -.6, z=.02, look=(-.6, .2) if q2 < .3 else (.7, .1), wide=1.0 + .4 * (u > .66), brow=.3 + .6 * (u > .4), tilt=.05 * math.sin(4 * t), arms=(1.5, 1.7) if q2 > .5 else (2.0, 1.4), blink=lt - 3.3)
        for i, e in enumerate(BK):
            a = .16 + .20 * i
            p_ = ease(seg(u, a, a + .06))
            f_ = seg(u, a + .10, a + .17)
            s = Vector((-2.05, y - .15, 1.45))
            c = s.lerp(Vector((x - .55, y - .45, 1.30)), p_)
            c = c + Vector((-.25 * f_, -.5 * f_, .5 * math.sin(PI * f_) - 1.15 * f_ * f_))
            e.location = c if u > a else (0, 0, -30)
            e.rotation_euler = (2.6 * f_, .3 * p_, .9 - 1.5 * p_)
            if f_ >= 1:
                e.location = (-.95 - .15 * i, 5.35 - .9 * i, .08)
                e.rotation_euler = (PI / 2, 0, .5 + i)
        tk = ease(seg(u, .72, .84))
        eh = Vector((x + .46, y - .22, 1.30 + .02 * math.sin(4 * t)))
        QM.location = (ST.matrix_basis @ (TB.matrix_basis @ Vector((-.24, -.07, .0)))).lerp(eh, tk) + Vector((0, 0, .25 * math.sin(PI * tk)))
        QM.rotation_euler = (.85 * (1 - tk), .25 * math.sin(6 * t) * (tk == 1), 0)
        s = 1.0 - .25 * tk
        QM.scale = (s,) * 3
        dolly(ease(u), (.15, .55, 1.55), (-.25, 1.35, 1.45), (-.15, 6, 1.42), (.20, 6, 1.15), lerp(20, 24, u), (.06, -.05))
        return {}
    return anim


def s_boat(S, T):
    """The travel: on a sea of blue green threads sails a ship folded from a map of cloth, a young scholar at the helm, two buttons as islands; it lands at the river; he lies on his belly, looks into a burrow with a candle; his face: joy; he comes out, the egg in both hands, and dances; the platypus at his feet covers his ears."""
    h, R_ = _shore(128, "day54", 1.9, 8.4, 3.6)
    er = K.pbr("h_ert", (.25, .125, .045), .95, bump=.9, bscale=14, col2=(.34, .18, .070), cscale=2.2)
    ball(er, None, (1.55, 6.35, -.05), (1.05, .75, .95))
    for i in range(16):
        a = PI * i / 15
        ball(FELT((3, 6, 3)[i % 3]), None, (1.55 + 1.02 * math.cos(a), 6.35, .02 + .95 * math.sin(a)), (.17, .62, .10), (0, PI / 2 - a, 0))
    ball(K.pbr("h_erd", (.085, .044, .018), .95, bump=.5, bscale=14), None, (1.45, 5.70, .28), (.36, .16, .34))
    SH = K.empty("shp", (0, 0, 0))
    m1 = K.pbr("h_map", (.62, .46, .22), .9, bump=.4, bscale=40, col2=(.70, .56, .32), cscale=2)
    K.mesh("hul", [(-1.0, 0, .55), (1.0, 0, .55), (-.55, -.30, .52), (.55, -.30, .52), (-.55, .30, .52), (.55, .30, .52), (-.55, 0, 0), (.55, 0, 0)], [(0, 2, 6), (2, 3, 7, 6), (3, 1, 7), (0, 6, 4), (4, 6, 7, 5), (5, 7, 1)], m1, SH, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    cyl(O.WOOD(1), SH, (.05, 0, .95), .025, 1.5, n=12)
    K.mesh("sai", [(.10, 0, .75), (.10, 0, 1.68), (.80, -.10, .80)], [(0, 1, 2)], FELT(4), SH, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
    stitches([[(.16 + .08 * i, -.03 - .012 * i, .80) for i in range(8)]], THR(0), .07, .05, .014, .010, SH)
    M3._kinds()
    f = folk("tast1", (0, 0, 0), 0, 1.0)
    ht = K.empty("hht", (0, .01, .30), f.H)
    st = K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50)
    V.lathe("hht", [(0, .20), (.17, .19), (.22, .13), (.24, .03), (.40, .01), (.40, -.01), (.23, .0)], st, ht, n=50)
    ring(FELT(6), ht, (0, 0, .045), .24, .022)
    e = egg(None, 1.25)
    p = Plat()
    GL = [(ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03), i) for i in range(7)]
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        flow(R_, t)
        g = ease(seg(u, .0, .34))
        sx = lerp(-4.6, -1.35, g)
        SH.location = (sx, 7.75, .08 + .06 * math.sin(3 * t))
        SH.rotation_euler = (0, .07 * math.sin(2.6 * t), 0)
        j = seg(u, .34, .42)
        c0 = Vector((sx - .38, 7.72, .40 + .06 * math.sin(3 * t)))
        w = ease(seg(u, .42, .54))
        c = c0.lerp(Vector((-.45, 5.65, .02)), j) + Vector((0, 0, .7 * math.sin(PI * j)))
        c = c.lerp(Vector((.85, 5.0, .02)), w)
        ln = ease(seg(u, .54, .60)) * (1 - ease(seg(u, .72, .77)))
        dn = seg(u, .77, .80)
        f.R.location = c + Vector((-.15 * dn, -.15 * dn, .10 * abs(math.sin(9 * t)) * dn + .05 * abs(math.sin(11 * t)) * (0 < w < 1)))
        f.R.rotation_euler = (1.05 * ln, 0, lerp(.5, 1.9, w) * (1 - dn) + dn * (.15 + .5 * math.sin(4.5 * t)) if ln < .01 or dn > 0 else 1.9)
        f.pose(t, (.3, 0) if u < .5 else (0, -.2 + .4 * dn), 1.0 + .4 * (u > .62), .5 + .4 * dn, yaw=.1 * math.sin(3 * t), talk=.9 * dn, blink=lt - 3.3, a=(.10 + .12 * (1 - dn), -.34, .95 + .75 * dn), b=(-.10 - .12 * (1 - dn), -.34, .95 + .75 * dn))
        e.location = f.R.matrix_basis @ Vector((0, -.36, 1.86)) if dn > .3 else (0, 0, -30)
        for o, i in GL:
            a = 2 * PI * i / 7 + 1.2 * t
            q = (1.1 * t + i / 7) % 1
            o.location = Vector(e.location) + Vector((math.cos(a) * (.18 + .25 * q), -.05, math.sin(a) * (.18 + .25 * q))) if dn > .5 else (0, 0, -30)
            o.scale = (.020 * (1 - q) + 1e-4,) * 3
        cv = seg(u, .80, .84)
        p.put(t, (1.85, 4.75, .02), -.55, 1.25, (-.6, .6) if cv < .5 else (0, 0), .9 * (1 - cv) + .04, lt - 9 if cv < .5 else .05, -.5, tail=.4, nod=.15)
        dolly(ease(u), (-1.65, .75, 1.35), (.85, .95, 1.25), (-1.35, 6, 1.15), (.65, 6, 1.05), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_sampler(S, T):
    """Burghi at the embroidery frame sews a sign for the shop with an enormous needle: a question mark next to two quarrelling heads; he hangs it over the door; it falls on his head."""
    P.air("shop54", 1.8)
    shop(1, 8.8, 129)
    FR = K.empty("frm", (.0, 0, 0))
    for q in (-1, 1):
        hb(O.WOOD(1), FR, (q * 1.02, 0, 0), (.06, .05, .70), bevel=.015)
        hb(O.WOOD(1), FR, (0, 0, q * .66), (1.08, .05, .06), bevel=.015)
    hb(FELT(4), FR, (0, .02, 0), (.97, .012, .61), bevel=0)
    QP = [(.42 + .22 * math.cos(PI * x), -.02, .18 + .22 * math.sin(PI * x)) for x in np.linspace(1.0, -.35, 12)] + [(.42, -.02, -.10), (.42, -.02, -.20)]
    SQ = [hb(THR(0), FR, p_, (.040, .014, .040), (0, .6 * i, 0), bevel=.01) for i, p_ in enumerate(QP)]
    SQ.append(ball(THR(0), FR, (.42, -.02, -.36), (.055, .022, .055)))
    for q in (-1, 1):
        ball(FELT((2, 7)[q > 0]), FR, (-.42 + q * .23, -.01, .02), (.17, .02, .20))
        ball(FELT((2, 7)[q > 0]), FR, (-.42 + q * .03, -.012, .0), (.05, .02, .035))
        ball(IVOR(), FR, (-.42 + q * .17, -.03, .08), (.035, .01, .04))
        ball(INK(), FR, (-.42 + q * .155, -.040, .08), (.016, .006, .02))
    K.tube("zzz", [(-.42 + (-.04 if i % 2 else .04), -.03, .20 + .07 * i) for i in range(5)], .014, THR(0), FR)
    ND = needle(None, (0, 0, 0), .55)
    TH2 = K.tube("trd", [(0, 0, .1 * i) for i in range(8)], .009, THR(0), None)
    EZ = K.empty("ezl", (.95, 6.05, 0))
    for q in (-1, 1):
        cyl(O.WOOD(2), EZ, (q * .75, .12, .60), .03, 1.35, (-.1, 0, 0), n=14)
    hb(O.WOOD(2), EZ, (0, 0, .52), (.95, .05, .03), bevel=.01)
    b, TH = burghi()
    z = ziad()
    PF = Puff(12, (.44, .36, .22), .4, 129)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        n_ = len(SQ) * seg(u, .04, .52)
        for i, o in enumerate(SQ):
            o.location.y = -.02 if i < n_ else 30
        up = ease(seg(u, .56, .68))
        dn = seg(u, .76, .81) ** 2
        c = Vector((.95, 5.98, 1.24)).lerp(Vector((-.05, 6.0, 2.62)), up)
        c = c.lerp(Vector((-.30, 5.02, 1.18)), dn)
        FR.location = c
        FR.rotation_euler = (-.08 * (1 - up), .05 * math.sin(9 * t) * (up == 1) * (1 - dn) + .10 * math.sin(16 * t) * math.exp(-10 * max(0, u - .81)) * (dn == 1), 0)
        k = min(len(QP) - 1, int(n_))
        w = c + Vector((QP[k][0], -.12 - .20 * abs(math.sin(PI * n_)), QP[k][2]))
        ND.location = w if u < .54 else (0, 0, -30)
        ND.rotation_euler = (1.2 + PI, 0, .4)
        s0 = Vector((-.35, 4.95, .80))
        A.pts(TH2, [s0.lerp(w + Vector((0, -.25, .1)), i / 7) + Vector((0, 0, -.18 * math.sin(PI * i / 7))) for i in range(8)] if u < .54 else [Vector((0, 0, -30 - .01 * i)) for i in range(8)])
        bx, by = lerp(-.42, -.30, up), lerp(5.35, 5.25, up)
        bu(T, t, lt, b, bx, by, .75 * (1 - up), z=.02 - .05 * math.sin(PI * seg(u, .80, .88)), look=(.8, .1) if up < .5 else ((0, .8) if dn < .5 else (0, 0)), wide=1.0 + .4 * (u > .78), brow=-.2 + .9 * (u > .7), tilt=.06 * math.sin(4 * t), arms=(1.6, 1.8 + .3 * abs(math.sin(PI * n_))) if up < .2 else ((2.8, 2.8) if u < .74 else (1.35, 1.35)), blink=lt - 9 if u > .8 else lt - 2.1)
        PF.put(seg(u, .80, 1.05), (-.30, 4.9, 1.0), .5)
        z.location = (2.15, 5.65, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.12, -.40, 1.36 if u > .82 else 1.02, -1.2, .1), 1, yaw=-.45, pitch=.03, brows=.6 + .3 * (u > .8), blink=lt - 2.8)
        dolly(ease(u), (.75, 1.35, 1.25), (-.15, .95, 1.45), (.45, 6, 1.12), (.25, 6, 1.32), lerp(27, 23, u), (.05, -.05))
        return {}
    return anim
