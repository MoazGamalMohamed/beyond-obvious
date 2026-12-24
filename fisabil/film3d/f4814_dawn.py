"""FILM 48, scene 14: when the dawn came.

Lines: 0 B Ziad! Ziad! the light is disappearing! I touched nothing! | 1 Z this is the dawn, Burghi! the light of the sun is stronger! | 2 B will it come back at night? | 3 Z perhaps for many nights... and perhaps not! | 4 B and what switches it off? | 5 Z we do not know! nor how it begins, exactly! | 6 B a secret of this size... and nobody has solved it?! | 7 Z the scientists dream that their ship arrives... on a night like this! | 8 B take me with you! I have a spoon!"""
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
SOURCES = [(3, 3, "Wikipedia"), (7, 7, "Colorado State")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fade)), dict(t0=w(1) - .3, f=live(s_sun)), dict(t0=w(2) - .3, f=live(s_return)), dict(t0=w(3) - .3, f=live(s_nights)),
            dict(t0=w(4) - .3, f=live(s_switch)), dict(t0=w(5) - .3, f=live(s_unknown)), dict(t0=w(6) - .3, f=live(s_secret)), dict(t0=w(7) - .3, f=live(s_dream)),
            dict(t0=w(8) - .3, f=live(s_take))]


def sky_dawn(k):
    """The sky from night (0) to morning (1): drives the world's background strength."""
    for n_ in bpy.context.scene.world.node_tree.nodes:
        if n_.type == "BACKGROUND":
            n_.inputs[1].default_value = k


def s_fade(S, T):
    """Burghi in his boat, hands up: the shine runs away from him, he scoops it with both claws, holds a hat full of it, it goes out; he shakes his lamp, knocks on the water; hands up: it was not me."""
    P.air("nite48", 1.0)
    stars(340, 141)
    Se = Milk(amp=.5, k=.42)
    bt = Boat(meter=True, lamp=False, s=1.1)
    b = insp()
    SPK = specks(46, .022, 1.8, seed=31)
    ll = K.light("AREA", (.2, 2.4, -.1), 60, (.75, 1., .50), 3., tgt=(0, 3.9, 1.3))
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = lerp(1., .22, ease(seg(u, .05, .95)))
        Se.put(t, k=k)
        ll.data.energy = 60 * k
        zz = .05 + .04 * math.sin(2.2 * t)
        bt.put(t, (-.10, 4.0, zz), .10)
        c = ease(seg(u, .16, .26)) * (1 - ease(seg(u, .48, .56)))
        h = ease(seg(u, .60, .68))
        s = math.sin(9 * t) * (1 - c) * (1 - h)
        bu(T, t, lt, b, -.12, 3.94, .10 + .35 * s, z=zz + .11, look=(.5 * s, lerp(-.4, .1, h) - .3 * c), wide=1.55, brow=1.4, tilt=.08 * math.sin(7 * t), nod=.16 * c, arms=(lerp(lerp(2.0, 1.5, c), 2.95, h) + .2 * s, lerp(lerp(2.0, 1.5, c), 2.95, h) - .2 * s), blink=lt - 4)
        for i, (o, p, q, g) in enumerate(SPK):
            e = seg(u, .22 + .10 * p, .52 + .16 * q)
            a = 2.4 * i
            r_ = .13 * math.sqrt(g)
            fall = max(0, e - .5) * 2
            o.location = (-.12 + r_ * math.cos(a), 3.50 + .6 * r_ * math.sin(a), zz + 1.02 + .10 * p - .55 * fall ** 2) if .20 < u < .72 else (0, 0, -9)
            o.scale = (.026 * (1 - e) * seg(u, .20, .25) + .0005,) * 3
        dolly(u, (-.75, -.15, 1.85), (.45, .15, 1.35), (.0, 4.0, 1.08), (-.05, 4.0, 1.18), 25, (.06, -.05))
        return {}
    return anim


def s_sun(S, T):
    """The sun climbs out of the sea behind Ziad: a road of honey runs over the water up to his shoes; the glowing patches shrink from it, polite as dancers when the lamps go on; he shades his eyes."""
    P.air("day48", .30)
    Se = Milk(amp=.5, k=.30)
    SU = ball(glow("w_sun", (1., .62, .18), 3.2), None, (2.4, 58, -4), 3.6)
    RY = [hb(glow("w_ray", (1., .60, .20), 1.4), None, (0, 0, -9), (1, .06, .004), bevel=0) for _ in range(40)]
    hb(O.WOOD(1), None, (-.8, 3.9, .06), (1.1, .8, .06), bevel=.02)
    for x in (-1.7, .1):
        cyl(O.WOOD(0), None, (x, 3.3, -.1), .06, .8)
    z = Y0.ziad((-.70, 3.85, .12))
    sl = K.light("AREA", (4.0, 9.5, 2.0), 0, (1., .66, .30), 3., tgt=(-.6, 3.9, 1.2))
    sl.visible_glossy = False
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .95))
        sky_dawn(lerp(.30, .95, k))
        Se.put(t, k=lerp(.85, .12, k))
        SU.location.z = lerp(-3.0, 4.2, k)
        sl.data.energy = 420 * k
        r = random.Random(4)
        for i, o in enumerate(RY):
            y = 5.0 + 34 * (i / 40) ** 1.5
            w_ = (.10 + .035 * y) * (.5 + .8 * r.random()) * (.7 + .3 * math.sin(4 * t + 1.7 * i))
            x = .55 + (2.4 - .55) * (y - 5) / 53 + .012 * y * math.sin(2.5 * t + 2.1 * i)
            on = seg(k, .25 + .5 * (1 - i / 40), .45 + .5 * (1 - i / 40))
            o.location, o.scale = (x, y, Se.at(x, y) + .035), (w_ * on + .001, .05 + .006 * y, .008)
        sh = ease(seg(u, .40, .56))
        zi(T, t, z, (lerp(.33, .16, sh), lerp(-.30, -.27, sh), lerp(1.0, 1.60, sh), .1, .3), (lerp(-.28, -.46, seg(u, .1, .2)), -.20, lerp(.98, 1.10, seg(u, .1, .2)), -.1, .4), 1, yaw=lerp(.30, .75, ease(seg(u, .3, .5))), pitch=-.05, brows=.7, blink=lt - 1.6)
        dolly(ease(u), (-.95, .45, 1.45), (.25, -.55, 1.75), (-.35, 4.1, 1.22), (.15, 5, 1.20), lerp(27, 23, u), (-.04, .04))
        return {}
    return anim


def s_return(S, T):
    """Pale morning; Burghi stands on the jetty like a child at a window, in his claws a small suitcase and a pillow: he will wait; he sets up a camping stool, sits, looks at the water; not a spark; his needle droops."""
    P.air("day48", .75)
    Se = Milk(amp=.45, k=.05)
    hb(O.WOOD(1), None, (0, 4.1, .06), (2.4, .85, .06), bevel=.02)
    for x in (-2.1, -.7, .7, 2.1):
        cyl(O.WOOD(0), None, (x, 3.32, .15), .07, 1.0)
        ball(MUST(), None, (x, 3.32, .66), .075)
    b = insp()
    SC = K.empty("suc", (0, 0, 0))
    hb(LEATHER(), SC, (0, 0, .20), (.28, .11, .20), bevel=.04)
    for q in (-1, 1):
        hb(BRAS(), SC, (q * .14, -.115, .22), (.022, .006, .20), bevel=.003)
    K.tube("suc", [(-.09, 0, .40), (-.07, 0, .47), (.07, 0, .47), (.09, 0, .40)], .014, BRAS(), SC)
    PI_ = hb(IVOR(), None, (0, 0, -9), (.24, .08, .15), bevel=.07)
    ST = K.empty("sto", (0, 0, -9))
    hb(S0.TOM(), ST, (0, 0, .26), (.22, .18, .015), bevel=.01)
    for q in (-1, 1):
        hb(O.WOOD(0), ST, (0, q * .15, .13), (.24, .014, .016), (0, .85 * q, 0), bevel=.004)
    GU = Fish(MUST(), OLIV(), napkin=False)
    K.light("SUN", (3, 9, 6), 1.6, (1, .80, .52), .05, tgt=(0, 4, 0))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, k=.05 * (1 - u))
        x = lerp(-1.9, .0, ease(seg(u, .0, .22)))
        sit = ease(seg(u, .40, .50))
        SC.location = (lerp(x - .48, .72, seg(u, .22, .28)), 3.82, .12 + (.35 if u < .22 else .35 * (1 - seg(u, .22, .28))))
        SC.rotation_euler = (0, .08 * math.sin(8 * t) * (u < .22), .2)
        ST.location = (.0, 4.0, .12) if u > .30 else (0, 0, -9)
        ST.scale = (1, 1, max(.01, seg(u, .30, .37)))
        bu(T, t, lt, b, x, 4.0, lerp(.6 * (u < .22), .15, seg(u, .22, .3)), z=.12 + .10 * sit, look=(.35 * math.sin(1.3 * t) * sit, lerp(.1, -.35, sit)), wide=1.2, brow=1.3, tilt=.14 * sit, nod=.06 + .08 * sit, arms=(lerp(1.4, 1.75, sit), lerp(1.4, 1.75, sit)), blink=lt - 2.2)
        PI_.location = (x, 3.55, .12 + .92 + .10 * sit)
        PI_.rotation_euler = (.2, .10 * math.sin(2 * t), 0)
        e = (u - .62) / .22
        GU.put(t, (lerp(1.9, 1.1, e), 5.4, .95 * math.sin(PI * e) - .1) if 0 < e < 1 else (0, 0, -9), (0, 1. * math.cos(PI * e) if 0 < e < 1 else 0, 0), .5, .2, (-.4, 0))
        dolly(u, (.65, -.15, 1.55), (-.45, .35, 1.25), (-.15, 4.0, 1.02), (.12, 4.0, 1.02), lerp(23, 26, u), (.04, -.04))
        return {}
    return anim


def s_nights(S, T):
    """A wheel of nights: thirty small seas in port holes turn past Ziad like a big wheel at a fair; many shine; then one is dark, then all the rest; he stops the wheel with one finger on a question: shines or not?"""
    P.air("room48", .95)
    room(1)
    WH = K.empty("whl", (.85, 5.0, 1.62))
    ring(BRAS(), WH, (0, 0, 0), 1.28, .035, (PI / 2, 0, 0))
    ring(BRAS(), WH, (0, 0, 0), .20, .030, (PI / 2, 0, 0))
    GN = []
    for i in range(12):
        a = PI * i / 6
        hb(BRAS(), WH, (.62 * math.cos(a + .26), 0, .62 * math.sin(a + .26)), (.62, .012, .012), (0, -a - .26, 0), bevel=.003)
        E = K.empty("wn", (1.28 * math.cos(a), -.08, 1.28 * math.sin(a)), WH)
        cyl(PETR(), E, (0, 0, 0), .24, .06, (PI / 2, 0, 0))
        ring(BRAS(), E, (0, -.03, 0), .24, .022, (PI / 2, 0, 0))
        n = 24
        v = [(.21 * math.cos(q), -.045, .21 * math.sin(q)) for q in np.linspace(PI, 2 * PI, n)] + [(.0, -.045, .02)]
        m = K.pbr("w_nt%d" % i, (.10, .22, .09), .5, emit=(.50, 1., .34), es=.0)
        K.mesh("wn", v, [tuple(range(n))], m, E)
        ball(IVOR(), E, (.08, -.045, .11), (.035, .006, .035))
        GN.append((E, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], a))
    for q in (-1, 1):
        K.tube("whs", [(.85, 5.0 + .12, 1.62), (.85 + q * .75, 5.2, .0)], .04, O.WOOD(0), None)
    AR = K.prim("cone", "arr", S0.TOM(), None, loc=(.85, 4.80, 3.12), rot=(PI, 0, 0), radius1=.10, radius2=.004, depth=.22, vertices=24)
    z = Y0.ziad((-.95, 4.2, 0))
    keylight(1.1, (0, 2.8, 1.5))
    assert AR

    def anim(t, lt, u):
        g = 2.4 * PI * (1 - (1 - min(1, u / .80)) ** 2.2)
        WH.rotation_euler = (0, g, 0)
        for i, (E, e, a) in enumerate(GN):
            E.rotation_euler = (0, -g, 0)
            off = seg(u, .46 + .025 * i, .49 + .025 * i)
            e.default_value = .85 * (1 - off) * (.8 + .2 * math.sin(3 * t + i)) + (.85 * (math.sin(16 * t) > 0) * off if i == 4 and u > .80 else 0)
        p = ease(seg(u, .72, .80))
        s = .5 + .5 * math.sin(6 * t)
        zi(T, t, z, (lerp(.44 + .06 * s, .52, p), -.24, lerp(1.10 + .20 * s, 1.22, p), .1, lerp(.5, .05, p)), (-.30, lerp(-.24, -.10, p), 1.0, -.1, .4), 1, yaw=lerp(.95, .55, p), pitch=-.10, brows=.5 + .5 * p, blink=lt - 1.8)
        dolly(u, (-.55, -.45, 1.35), (.45, -.15, 1.75), (.12, 4.6, 1.42), (.22, 4.6, 1.48), 23, (-.05, .05))
        return {}
    return anim


def s_switch(S, T):
    """Burghi under water with a torch looks for the switch: he turns a starfish like a knob, pulls a weed like a lamp cord, rings at a snail; each answers offended; at last he presses his own nose: his own lamp goes out."""
    P.air("deep48", 1.1)
    ground((.10, .12, .055), (.060, .095, .048), amp=.07, seed=19)
    for i in range(9):
        o = ball((OLIV(), PETR(), LEATHER())[i % 3], None, (-4.0 + 1.0 * i, 7.0 + .4 * (i % 2), .1), (.65, .5, .45 + .25 * (i % 3)))
    RK = hb(LEATHER(), None, (.95, 4.35, .35), (.42, .22, .40), (0, .1, -.1), bevel=.14)
    SF = K.empty("sfi", (.90, 4.08, .52))
    for i in range(5):
        a = 2 * PI * i / 5 + PI / 2
        K.tube("sfi", [(0, 0, 0), (.12 * math.cos(a), -.02, .12 * math.sin(a)), (.23 * math.cos(a), .0, .23 * math.sin(a))], .055, S0.TOM(), SF, [1.2, 1, .45])
    se = Eyes(SF, (0, -.06, .02), .36)
    WD = K.tube("wee", [(0, 0, 0)] * 12, .030, GREEN(), None, [1] * 11 + [2.2])
    SN = K.empty("sna", (-1.35, 3.75, 0))
    V.lathe("sna", [(0, 0), (.20, .03), (.24, .15), (.17, .28), (0, .36)], MUST(), SN, n=50).rotation_euler = (.0, .25, 0)
    ball(IVOR(), SN, (.18, -.02, .06), (.17, .09, .06))
    ne = Eyes(SN, (.27, -.05, .22), .32)
    b = insp()
    TO = K.empty("tor", (0, 0, 0))
    cyl(S0.TOM(), TO, (0, 0, 0), .035, .20, (PI / 2, 0, 0))
    K.prim("cone", "tor", BRAS(), TO, loc=(0, -.13, 0), rot=(PI / 2, 0, 0), radius1=.065, radius2=.035, depth=.07, vertices=40)
    LG = ball(glow("w_tl", (1, .86, .50), 2.), TO, (0, -.165, 0), (.055, .012, .055))
    tl = K.light("POINT", (0, 0, 0), 20, (1, .84, .50), .08)
    BU = [ball(K.pbr("w_bub", (.70, .85, .62), .05, alpha=.25, coat=1.), None, (0, 0, -9), .04) for _ in range(14)]
    keylight(1.05, (0, 2.8, 1.4))
    assert RK

    def anim(t, lt, u):
        a1, a2, a3, a4 = seg(u, .06, .24), seg(u, .28, .46), seg(u, .52, .66), seg(u, .76, .82)
        x = .25 * (1 - ease(seg(u, .24, .32))) - .62 * ease(seg(u, .46, .54)) * (1 - ease(seg(u, .68, .75)))
        SF.rotation_euler = (0, 1.2 * ease(a1) - 1.2 * ease(seg(u, .24, .28)), 0)
        se.put((-.6, .2), 1.0 + .7 * a1, blink=lt - 1, brow=-.9)
        pl = math.sin(PI * a2)
        A.pts(WD, [(-.55 + .10 * math.sin(2.2 * q + 1.5 * t) * (1 - pl) + .35 * pl * q, 4.35 - .25 * pl * q, .02 + (1.55 - .30 * pl) * q) for q in np.linspace(0, 1, 12)])
        ne.put((.6, .3), .9 + .6 * a3, blink=lt - 2, brow=-1.)
        SN.scale = (1, 1, 1 - .25 * math.sin(PI * a3))
        off = u > .80
        bu(T, t, lt, b, x, 4.05, lerp(.5 * (u < .26), -.35 * (.48 < u < .68), .5), z=.05, look=((.7 if u < .26 else -.5 if u < .7 else 0), lerp(-.2, -.5, a3 * (u < .7))), wide=1.3 + .4 * off, brow=.4 + .8 * off, tilt=.10 * math.sin(3 * t), nod=.05, arms=(2.2 if u < .26 else 1.6 if u < .72 else lerp(1.8, 2.5, a4), 1.8 if u < .28 else 2.4 if u < .47 else 1.7), blink=lt - 3)
        TO.location = (x + .33, 3.62, .98)
        TO.rotation_euler = (0, 0, .4 * math.sin(2 * t))
        tl.location = (x + .33, 3.35, 1.02)
        tl.data.energy = 0 if off else 16
        LG.scale = (.001,) * 3 if off else (.055, .012, .055)
        for i, o in enumerate(BU):
            e = (.5 * t + i / 14) % 1
            o.location, o.scale = (x + .06 * math.sin(7 * e + i), 3.8, 1.45 + 2 * e), (.018 + .035 * e,) * 3
        dolly(u, (.55, -.15, 1.25), (-.45, .25, 1.45), (.10, 4.1, .92), (-.05, 4.1, .98), 23, (.05, -.05))
        return {}
    return anim


def s_unknown(S, T):
    """An old chest of drawers as high as the wall: Ziad opens drawer after drawer: empty, a feather, a crab with a shrug; on the last one a big question mark hangs as a key; he shows his empty hands, and grins."""
    P.air("room48", 1.05)
    room(0)
    CH = K.empty("chs", (.55, 5.0, 0))
    hb(O.WOOD(0), CH, (0, .30, 1.35), (1.30, .30, 1.35), bevel=.03)
    DRW = []
    for i in range(12):
        E = K.empty("drw", (-.84 + .84 * (i % 3), 0, .35 + .66 * (i // 3)), CH)
        hb((MUST(), PETR(), OLIV(), S0.TOM())[(3 * i + i // 3) % 4], E, (0, -.03, 0), (.38, .025, .29), bevel=.012)
        ball(BRAS(), E, (0, -.075, 0), .040)
        hb(O.WOOD(1), E, (0, .22, -.24), (.35, .24, .012), bevel=0)
        for q in (-1, 1):
            hb(O.WOOD(1), E, (q * .35, .22, -.08), (.012, .24, .18), bevel=0)
        DRW.append(E)
    CR = K.empty("crb", (0, .12, -.02), DRW[7])
    ball(S0.TOM(), CR, (0, 0, .06), (.16, .11, .085))
    ce = Eyes(CR, (0, -.07, .19), .36)
    CL = []
    for q in (-1, 1):
        c = K.empty("crc", (q * .20, -.03, .12), CR)
        ball(S0.TOM(), c, (q * .05, 0, .08), (.065, .04, .085))
        CL.append((c, q))
    QU = K.empty("qum", (0, 0, 0))
    for d_ in (0, -.012):
        K.tube("qum", [(-.11 * math.cos(a), d_, .30 + .11 * math.sin(a)) for a in np.linspace(0, PI * 1.30, 16)] + [(.0, d_, .13)], .026, BRAS(), QU)
    ball(BRAS(), QU, (0, 0, .045), .034)
    z = Y0.ziad((-1.0, 4.1, 0))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for i, E in enumerate(DRW):
            j = [3, 6, 4, 7, 9, 0, 10, 5, 8, 1, 11, 2].index(i)
            E.location.y = -.42 * ease(seg(u, .05 + .045 * j, .11 + .045 * j))
        s = seg(u, .28, .36)
        ce.put((-.4, -.2), 1.2, blink=lt - 2, brow=.8)
        CR.location.z = -.18 + .20 * ease(s)
        for c, q in CL:
            c.rotation_euler = (0, q * .5 * math.sin(5 * t) * s, 0)
        QU.location = (.55 + .84, 4.25, lerp(3.4, 1.28, ease(seg(u, .60, .72))))
        QU.scale = (1.5,) * 3
        QU.rotation_euler = (0, .2 * math.sin(3 * t), .35 * math.sin(2 * t))
        k = ease(seg(u, .66, .78))
        w = .5 + .5 * math.sin(7 * t)
        zi(T, t, z, (lerp(.44, .48, k), lerp(-.30, -.22, k), lerp(1.05 + .30 * w, 1.22, k), .1, .4), (lerp(-.28, -.48, k), -.22, lerp(1.0, 1.22, k), -.1, .5), 1, yaw=lerp(.80, .25, k), pitch=-.04, tilt=.12 * k, brows=.5 + .6 * k, blink=lt - 2.0)
        dolly(u, (-.35, -.65, 1.85), (.35, -.25, 1.45), (.10, 4.5, 1.40), (.02, 4.5, 1.36), 23, (.05, -.05))
        return {}
    return anim


def s_secret(S, T):
    """How large is the secret? Burghi unrolls a map over the whole deck, lays his cap on it: far too small; his wheel; himself with spread claws; the shining patch still looks out on every side; a snail crosses it with a flag."""
    P.air("room48", 1.1)
    room(2)
    MP = K.empty("map", (0, 4.3, .06), None)
    hb(IVOR(), MP, (0, 0, 0), (2.05, 1.35, .012), bevel=0)
    hb(PETR(), MP, (0, 0, .014), (1.95, 1.25, .004), bevel=0)
    r = random.Random(8)
    a = np.linspace(0, 2 * PI, 90)
    rr = 1 + .13 * np.sin(3 * a + 1) + .07 * np.sin(5 * a) + .04 * np.sin(9 * a + 2)
    K.mesh("ptc", np.stack([1.45 * rr * np.cos(a), .92 * rr * np.sin(a), 0 * a + .022], -1), [tuple(range(90))], K.pbr("w_ptc", (.30, .55, .20), .6, emit=(.50, 1., .34), es=.35), MP)
    for q in (-1, 1):
        cyl(O.WOOD(0), MP, (q * 2.08, 0, .06), .07, 2.8, (PI / 2, 0, 0))
    for x, y, sx, sy in ((-1.7, .95, .22, .14), (1.65, -.95, .26, .13), (1.75, .9, .15, .2)):
        ball(MUST(), MP, (x, y, .018), (sx, sy, .008))
    b = insp()
    SN = K.empty("sna", (0, 0, 0))
    V.lathe("sna", [(0, 0), (.14, .02), (.17, .11), (.12, .20), (0, .26)], S0.TOM(), SN, n=50)
    ball(CREAM(), SN, (.13, 0, .04), (.13, .06, .04))
    ne = Eyes(SN, (.21, -.03, .16), .28)
    cyl(BRAS(), SN, (0, 0, .40), .008, .36)
    hb(MUST(), SN, (.09, 0, .52), (.09, .004, .05), bevel=0)
    z = Y0.ziad((-1.95, 5.6, 0))
    keylight(1.15, (0, 2.8, 1.5))
    assert r

    def anim(t, lt, u):
        ly = ease(seg(u, .34, .44)) * (1 - ease(seg(u, .76, .86)))
        x = lerp(-.9, .0, ease(seg(u, .10, .30)))
        w = math.sin(9 * t) * ly
        bu(T, t, lt, b, x, 4.55, .15, z=.08, look=(.3 * math.sin(3 * t), lerp(-.6, .3, ly)), wide=1.2 + .5 * seg(u, .5, .6), brow=1.2, tilt=0, nod=.14 * (1 - ly), arms=(lerp(1.9, 2.0, ly) + .5 * w, lerp(1.9, 2.0, ly) - .5 * w), blink=lt - 2.4)
        if ly > 0:
            b.location = (x, lerp(4.55, 3.75, ly), .08 + .22 * ly)
            b.rotation_euler = (-1.35 * ly, 0, .10 * w)
        SN.location = (lerp(1.65, .75, u), 3.55, .09)
        SN.rotation_euler = (0, 0, PI)
        ne.put((0, 0), .8, blink=lt - 1, brow=-.3)
        zi(T, t, z, (.30, -.30, 1.12, .1, .3), (-.20, -.33, 1.14, -.1, .3), .7, yaw=.6, pitch=.22, brows=.9, blink=lt - 1.2)
        dolly(ease(u), (.45, .25, 1.75), (-.35, .55, 3.25), (.0, 4.4, .72), (.0, 4.45, .40), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_dream(S, T):
    """The scientists sleep in a row of hammocks on the deck of their ship, one hand on the net; over them one dream for all: a small ship in a ring of light goes round; out of the port hole a real one shines, all by itself, and nobody sees it."""
    P.air("room48", .55)
    room(2, y=8.0)
    HM = []
    FO = []
    for i, k_ in enumerate(("expert1", "curator", "officer")):
        x = -1.55 + 1.35 * i
        E = K.empty("ham", (x, 5.0 + .25 * (i % 2), 1.02))
        n, m = 30, 10
        a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))
        o = K.mesh("ham", np.stack([.92 * a, .30 * f * (1 - .75 * a ** 4), .42 * a ** 2 + .12 * f ** 2 - .35], -1).reshape(-1, 3), OK.grid(n, m), (S0.TOM(), MUST(), OLIV())[i], E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        o.rotation_euler = (0, 0, .95)
        for q in (-1, 1):
            K.tube("rop", [(q * .92 * math.cos(.95), q * .92 * math.sin(.95), .05), (q * 1.05 * math.cos(.95), q * 1.05 * math.sin(.95), 1.0), (q * 1.12 * math.cos(.95), q * 1.12 * math.sin(.95), 2.6)], .012, IVOR(), E)
        HM.append(E)
        ball(IVOR(), E, (-.36, -.46, .02), (.20, .13, .09))
        hd = ball(K.pbr("w_sk%d" % i, ((.40, .22, .12), (.26, .14, .075), (.52, .32, .19))[i], .6, sss=.1), E, (-.33, -.44, .17), (.125, .135, .14))
        V.lathe("nit", [(.135, .02), (.12, .10), (.05, .24), (0, .27)], (PETR(), S0.TOM(), MUST())[i], E, n=40).location = (-.36, -.42, .22)
        for q in (-1, 1):
            K.tube("lid", [(-.33 + q * .045 - .022, -.572, .185), (-.33 + q * .045, -.580, .174), (-.33 + q * .045 + .022, -.572, .185)], .005, INK(), E)
        ball(K.pbr("w_sk%d" % i, (.4, .2, .1), .6), E, (-.33, -.585, .150), (.018, .018, .016))
        ball((OLIV(), CREAM(), PETR())[i], E, (.18, .12, .02), (.50, .22, .17), (0, 0, .95))
        FO.append(hd)
    DB = K.empty("drb", (.35, 5.6, 2.55))
    ball(K.pbr("w_drm", (.75, .82, .60), .1, alpha=.12, coat=.6), DB, (0, 0, 0), (.95, .3, .55))
    SH = K.empty("dsh", (0, -.05, -.05), DB)
    V.lathe("dsh", [(0, -.10), (.10, -.07), (.15, .0), (0, .0)], S0.TOM(), SH, n=30).scale = (1.5, .8, 1)
    cyl(INK(), SH, (0, 0, .12), .008, .24)
    K.mesh("dsh", [(.01, 0, .05), (.15, 0, .06), (.01, 0, .25)], [(0, 1, 2)], IVOR(), SH)
    RG = [ball(LUM(1.6), DB, (0, 0, 0), .020) for _ in range(40)]
    BB = [ball(K.pbr("w_drm", (.75, .82, .60), .1, alpha=.12), None, (0, 0, -9), .05) for _ in range(6)]
    PO = K.pbr("w_por", (.14, .36, .12), .5, emit=(.50, 1., .34), es=.0)
    cyl(PO, None, (-1.75, 7.70, 2.25), .42, .04, (PI / 2, 0, 0))
    ring(BRAS(), None, (-1.75, 7.66, 2.25), .44, .05, (PI / 2, 0, 0))
    pe = PO.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    li = K.light("AREA", (-1.75, 7.4, 2.25), 0, (.70, 1., .45), .7, tgt=(-.4, 4.8, .9))
    NT = K.empty("net", (1.85, 4.7, 0))
    cyl(O.WOOD(1), NT, (0, 0, .9), .02, 1.8, (0, .12, 0))
    ring(BRAS(), NT, (.12, 0, 1.95), .20, .012, (PI / 2, 0, 0))
    keylight(.85, (0, 3.2, 1.5))
    assert FO

    def anim(t, lt, u):
        for i, E in enumerate(HM):
            E.rotation_euler = (0, .07 * math.sin(1.5 * t + .3 * i), 0)
            E.scale = (1, 1, 1 + .02 * math.sin(2 * t + i))
        on = ease(seg(u, .06, .22))
        DB.scale = (max(.001, on),) * 3
        DB.location.z = 2.55 + .04 * math.sin(1.4 * t)
        g = 1.5 * t
        SH.location = (.42 * math.cos(g), -.05, -.10 + .10 * math.sin(g))
        for i, o in enumerate(RG):
            a = 2 * PI * i / 40
            o.location = ((.62 + .04 * math.sin(5 * a + 3 * t)) * math.cos(a), -.08, .30 * math.sin(a) - .05)
            o.scale = (.016 * (1 + .5 * math.sin(4 * t + 1.3 * i)),) * 3
        for i, o in enumerate(BB):
            e = i / 6
            o.location, o.scale = (lerp(-.4, .1, e) + .02 * math.sin(2 * t + i), 5.3, lerp(1.55, 2.12, e)), ((.03 + .05 * e) * on + .001,) * 3
        w = ease(seg(u, .58, .72))
        pe.default_value = 1.1 * w * (.9 + .1 * math.sin(2 * t))
        li.data.energy = 46 * w
        dolly(ease(u), (.55, .05, 2.05), (-.45, -.35, 1.75), (.20, 5.2, 1.62), (-.25, 5.6, 1.72), lerp(25, 22, u), (.04, -.04))
        return {}
    return anim


def s_take(S, T):
    """The ship casts off; Burghi races after it along the jetty with the giant spoon under his arm, takes it for a pole and vaults over the water: he sticks at the top, right in the middle, and tips over slowly, to the ship."""
    P.air("day48", 1.0)
    Se = Milk(amp=.5, k=.04)
    hb(O.WOOD(1), None, (-2.6, 4.1, .16), (1.9, .55, .06), bevel=.02)
    for x in (-4.0, -2.6, -1.0):
        cyl(O.WOOD(0), None, (x, 3.6, .1), .07, 1.2)
    SI = K.empty("shi", (0, 0, 0))
    HU = V.lathe("shi", [(0, -.45), (.45, -.40), (.80, -.05), (.92, .38), (.86, .38), (.75, .05), (0, .0)], S0.TOM(), SI, n=70)
    HU.scale = (1.75, .75, 1)
    ring(CREAM(), SI, (0, 0, .38), .89, .035).scale = (1.75, .75, 1)
    hb(IVOR(), SI, (.35, .05, .62), (.48, .34, .32), bevel=.05)
    for q in (-1, 0, 1):
        cyl(PETR(), SI, (.35 + .28 * q, -.30, .68), .085, .03, (PI / 2, 0, 0))
        ring(BRAS(), SI, (.35 + .28 * q, -.315, .68), .088, .012, (PI / 2, 0, 0))
    cyl(MUST(), SI, (.42, .05, 1.20), .17, .55)
    cyl(INK(), SI, (.42, .05, 1.48), .175, .08)
    hb(MUST(), SI, (.35, .05, .96), (.55, .40, .025), bevel=.012)
    FK = [Z.folk(k_, (0, 0, 0)) for k_ in ("sailor", "officer")]
    SM = [ball(K.pbr("w_smk", (.40, .37, .26), 1., alpha=.55), None, (0, 0, -9), .1) for _ in range(9)]
    SP = spoon(2.6)
    b = insp()
    SPL = [ball(K.pbr("w_spl", (.40, .60, .34), .1, coat=1.), None, (0, 0, -9), .04) for _ in range(20)]
    K.light("SUN", (3, 9, 6), 1.5, (1, .82, .54), .05, tgt=(0, 4, 0))
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, k=.04)
        sx = lerp(1.35, 1.75, ease(u))
        sz = .22 + .03 * math.sin(1.6 * t)
        SI.location, SI.rotation_euler = (sx, 5.0, sz), (0, .03 * math.sin(1.4 * t), 0)
        for i, f in enumerate(FK):
            f.R.location = (sx - .95 + .42 * i, 4.98, sz + .12)
            f.R.rotation_euler = (0, 0, -.6)
            f.R.scale = (.62,) * 3
            f.pose(t, (-.7, .2), 1.2, .8, 0, 0, blink=lt - 1.5 - i)
        run = seg(u, .0, .36)
        va = ease(seg(u, .36, .52)) * .5 + .5 * seg(u, .74, 1.) ** 2
        w = .03 * math.sin(11 * t) * (.50 < u < .78)
        px = -.62
        if u < .36:
            x, z_ = lerp(-3.6, -1.05, run ** 1.3), .22 + .05 * abs(math.sin(14 * t))
            SP.location, SP.rotation_euler = (x - .55, 3.95, z_ + .62), (0, 1.35 + .04 * math.sin(14 * t), 0)
            ro = .18
        else:
            th = lerp(-.62, .85, va) + w
            SP.location, SP.rotation_euler = (px, 4.15, -.15), (0, th, 0)
            L_ = 1.42
            x, z_ = px + L_ * math.sin(th) + .02, -.15 + L_ * math.cos(th) - .25
            ro = .8 * th
        bu(T, t, lt, b, x, 3.98, .45 * (u < .36), z=z_, look=(.6, lerp(.1, -.5, seg(u, .52, .58)) + .8 * seg(u, .78, .85)), wide=1.2 + .5 * seg(u, .52, .56), brow=lerp(-.4, 1.4, seg(u, .50, .56)), tilt=0, nod=0, arms=(2.2, 2.2), blink=lt - 9)
        b.rotation_euler = (0, ro, .45 * (u < .36))
        for i, o in enumerate(SM):
            e = (.45 * t + i / 9) % 1
            o.location, o.scale = (sx + .42 - .9 * e, 5.05, sz + 1.55 + 1.1 * e), (.08 + .20 * e,) * 3
        for i, o in enumerate(SPL):
            e = (u - .38) * 7
            a = 2.4 * i
            o.location = (px + .4 * e * math.cos(a), 4.15 + .3 * e * math.sin(a), .1 + (1.2 + .3 * (i % 3)) * e - 1.6 * e * e) if 0 < e < .9 else (0, 0, -9)
        dolly(ease(seg(u, 0, .6)), (-1.55, -.25, 1.25), (.15, -.65, 1.35), (-1.9, 4.2, 1.0), (.18, 4.6, 1.20), 22, (-.05, .05))
        return {}
    return anim
