"""FILM 48, scene 1: the inspector finds the sea switched on.

Lines: 0 B I am Burghi... inspector of electricity! no lamp escapes me! | 1 Z put out your lamp... and look at the sea! | 2 B what is this?! who left the sea on?! | 3 Z all of it shines... to the end of what your eyes can see! | 4 B no moon... no lamps! this is stolen light! | 5 Z above us a dark sky... below us a sea like milk! | 6 B I shall write a bill! name of the customer... Mister Sea! | 7 Z and who will pay it? nobody knows who lit it! | 8 B I shall find him... even if I have to read the meter of every fish!"""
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
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, OLIV, STEEL, Yacht, insp, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "PNAS"), (5, 5, "PNAS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_insp)), dict(t0=w(1) - .3, f=live(s_off)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_all)),
            dict(t0=w(4) - .3, f=live(s_stolen)), dict(t0=w(5) - .3, f=live(s_milk)), dict(t0=w(6) - .3, f=live(s_bill)), dict(t0=w(7) - .3, f=live(s_pay)),
            dict(t0=w(8) - .3, f=live(s_fish))]


def s_insp(S, T):
    """A dark sea, buoys with little lamps and meters; the inspector's boat putters by, Burghi leans out with his lamp and stamps a paper on every buoy: checked, checked; a seal with a torch in its mouth switches it off in time."""
    P.air("nite48", 1.1)
    stars(300, 11)
    Se = Milk()
    bt = Boat()
    b = insp()
    BY = []
    for i in range(5):
        E = K.empty("buo", (0, 0, 0))
        V.lathe("buo", [(0, -.2), (.22, -.12), (.26, .05), (.16, .22), (.05, .55), (0, .56)], (S0.TOM(), MUST())[i % 2], E, n=50)
        ball(glow("w_bl", (1, .70, .28), 1.6), E, (0, 0, .62), .055)
        m = Meter(E, (0, -.17, .22), .55, eyes=False)
        c = hb(IVOR(), E, (.10, -.27, .12), (.07, .004, .09), (.1, .2, 0), bevel=0)
        BY.append((E, m, c, i))
    pl = K.light("SPOT", (0, 0, 0), 0, (1, .78, .44), .06, angle=38)
    ST = K.empty("stm", (0, 0, 0))
    cyl(O.WOOD(1), ST, (0, 0, .09), .022, .10)
    cyl(S0.TOM(), ST, (0, 0, .02), .055, .04)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, [], k=.04)
        x = lerp(-1.3, .15, ease(u))
        z0 = Se.at(x, 3.8) + .06
        bt.put(t, (x, 3.8, z0), .0, 1., .5 + .4 * math.sin(3 * t))
        n = 2.2 * t
        h = max(0, math.sin(PI * (n % 2 - .5))) if n % 2 < 1.5 else 0
        bu(T, t, lt, b, x + .28, 3.76, .55, z=z0 + .10, look=(.6, -.3), wide=1.1, brow=.6, tilt=.10 + .06 * math.sin(2 * t), arms=(1.7, 1.9 + .7 * h), blink=lt - 2.1)
        ST.location, ST.rotation_euler = (x + .74, 3.42, z0 + .92 + .28 * h), (.3, .4 * h, 0)
        for E, m, c, i in BY:
            bx = -2.1 + 1.25 * i
            E.location, E.rotation_euler = (bx, 5.0 + .5 * (i % 2), Se.at(bx, 5) + .08), (.08 * math.sin(1.7 * t + i), .10 * math.sin(1.3 * t + 2 * i), 0)
            m.put(t, .3 + .3 * math.sin(4 * t + i))
            c.scale = (.14, .008, .18) if x + .5 > bx - .2 else (.0001,) * 3
        pl.location, pl.data.energy = (x + .55, 3.3, 1.3), 60
        pl.rotation_euler = (1.15, 0, -.5 + .35 * math.sin(1.6 * t))
        dolly(u, (-.65, -.55, 1.25), (.25, -.25, 1.45), (-.25, 4.3, .92), (.35, 4.3, .95), 26, (-.05, .04))
        return {}
    return anim


def s_off(S, T):
    """Ziad cups his hands round the boat's lamp and turns it down: all dark for a breath; then out of the dark, from below, the whole sea grows light, first under the boat, then to the edge of the world; both faces lit from under the chin."""
    P.air("nite48", .75)
    stars(380, 12)
    Se = Milk()
    bt = Boat(meter=False)
    z = Y0.ziad()
    b = insp()
    ll = K.light("AREA", (.0, 2.6, -.2), 0, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    kl = keylight(1.0, (0, 2.8, 1.3))
    SP = specks(50, .014, 1.8, 3)
    assert kl is None or kl

    def anim(t, lt, u):
        off = seg(u, .16, .26)
        k = ease(seg(u, .36, .80))
        Se.put(t, [(0, 3.8, 5 * k, .03 * (1 - k), .5)], k=max(.02, k))
        z0 = Se.at(-.3, 3.8) + .06
        bt.put(t, (.10, 3.8, z0), .0, 1 - off)
        ll.data.energy = 55 * k
        z.location = (-.62, 3.78, z0 + .06)
        d = seg(u, .28, .40)
        zi(T, t, z, (lerp(.02, .52, d), lerp(-.30, -.10, d), lerp(1.36, 1.10, d), .1, .3), (lerp(-.36, -.30, d), -.24, lerp(1.38, 1.02, d), -.1, .4), 1, yaw=lerp(-.35, .45, d), pitch=.10 * d, brows=lerp(.4, 1.3, k), blink=lt - 1.3)
        bu(T, t, lt, b, .62, 3.76, -.25, z=z0 + .10, look=(-.2, -.8 * k), wide=lerp(.8, 1.7, k), brow=lerp(.2, 1.4, k), tilt=.06 * math.sin(2 * t), nod=.16 * k, arms=(1.8 + .5 * k, 1.8 + .5 * k), blink=lt - 1.9)
        for o, p, q, r in SP:
            f = (.15 * t + p) % 1
            o.location = (-2.4 + 4.8 * q, 3.0 + 3 * r, .05 + .9 * f)
            o.scale = (.014 * k * math.sin(PI * f) + .0001,) * 3
        dolly(u, (.25, -.45, 1.35), (-.15, -.95, 1.55), (.0, 4.0, 1.08), (.0, 4.3, .98), 27, (.04, -.04))
        return {}
    return anim


def s_who(S, T):
    """His face from very near, lit from below, his eyes as large as plates, his cap jumps; the camera drops away behind: the little boat alone in the middle of light; the needle of his meter does not move by a hair; he knocks on it."""
    P.air("nite48", .75)
    stars(420, 13)
    Se = Milk()
    bt = Boat(lamp=False)
    b = insp()
    ll = K.light("AREA", (.0, 2.4, -.2), 48, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(.8, (0, 2.8, 1.3))
    C = bpy.data.objects["cap"] if "cap" in bpy.data.objects else None
    assert ll

    def anim(t, lt, u):
        Se.put(t, [(.1, 3.8, .7 + 2.2 * ((.5 * t + j / 3) % 1), .020, .10) for j in range(3)])
        z0 = Se.at(0, 3.8) + .06
        bt.put(t, (.05, 3.8, z0), .0, 0, 0)
        kn = max(0, math.sin(14 * t)) * seg(u, .55, .6) * (1 - seg(u, .85, .9))
        g = seg(u, .50, .58)
        bu(T, t, lt, b, lerp(-.05, .38, g), 3.72, lerp(.0, .55, g), z=z0 + .10, look=(.4 * g, -.3 - .4 * g), wide=1.75 - .4 * g, brow=lerp(1.5, -.5, g), tilt=.05 * math.sin(16 * t) * (1 - g), nod=.10 * g, arms=(lerp(2.6, 1.8, g), lerp(2.6, 1.9 + .3 * kn, g)), blink=lt - 2.4)
        if C:
            C.location.z = .245 + .16 * max(0, math.sin(PI * seg(u, .05, .18)))
        dolly(ease(seg(u, .0, .7)), (.0, 1.75, 1.45), (-.35, -1.05, 1.95), (.0, 3.8, 1.35), (.10, 4.4, .72), 27, (.0, -.05))
        return {}
    return anim


def s_all(S, T):
    """From high: a sea of light without an edge; the boat tiny as a seed, its shadow under it; the camera flies low over the slow swell towards it; Ziad stands on the bench, arms wide, turns round once; far out the back of a whale, dark on light."""
    P.air("nite48", .70)
    stars(520, 14)
    Se = Milk(n=(170, 190), y=(-6, 60))
    bt = Boat(meter=False, lamp=False)
    z = Y0.ziad()
    WH = K.empty("whl", (0, 0, 0))
    ball(K.pbr("w_whl", (.040, .075, .060), .4, bump=.2, bscale=5), WH, (0, 0, 0), (1.9, .7, .55))
    TL = K.empty("whe", (1.9, 0, .2), WH)
    for q in (-1, 1):
        ball(K.pbr("w_whl", (.040, .075, .060), .4, bump=.2, bscale=5), TL, (.12, q * .30, .55), (.16, .36, .05), (q * .3, 0, q * .5))
    K.tube("whe", [(-.6, 0, -.25), (-.1, 0, .10), (.10, 0, .52)], .15, K.pbr("w_whl", (.040, .075, .060), .4, bump=.2, bscale=5), TL, [1.6, 1, .6])
    ll = K.light("AREA", (.0, 2.6, -.2), 40, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(.9, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        f = (.22 * t) % 1.6
        Se.put(t, [(-3.4, 15, 1.2 + 4 * min(1, f), .10 * max(0, 1 - f), .5)])
        z0 = Se.at(0, 4.2) + .06
        bt.put(t, (.1, 4.2, z0), .35)
        z.location = (.0, 4.2, z0 + .20)
        a = ease(seg(u, .25, .95))
        zi(T, t, z, (.72, -.10, 1.42 + .05 * math.sin(2 * t), .1, .3), (-.72, -.10, 1.42 - .05 * math.sin(2 * t), -.1, .3), 1, yaw=lerp(-.6, .6, a), pitch=-.08, brows=1.1, blink=lt - 2.2)
        z.rotation_euler.z = lerp(-.5, .35, a)
        WH.location, WH.rotation_euler = (-3.6 + .5 * u, 15, -.30 + .28 * math.sin(.8 * t)), (0, .10 * math.cos(.8 * t), .25)
        e = ease(u)
        cam((lerp(-1.9, -.10, e), lerp(-6.5, -.75, e), lerp(4.6, 1.35, e)), (lerp(.2, .05, e), lerp(6.5, 4.6, e), lerp(.2, 1.05, e)), lerp(24, 27, e), roll=lerp(.10, -.03, e))
        return {}
    return anim


def s_stolen(S, T):
    """Burghi hangs over the rim head first and looks for the cable; pulls up a rope, hand over hand, faster: a boot, a kettle, a plug, a fish that holds the plug's other end; he looks at the plug, at the fish; the fish shrugs."""
    P.air("nite48", .75)
    stars(380, 15)
    Se = Milk()
    bt = Boat(meter=False, lamp=False)
    b = insp()
    RO = K.tube("rop", [(0, 0, 0)] * 14, .020, LEATHER(), None)
    BO = K.empty("boo", (0, 0, 0))
    ball(S0.TOM(), BO, (-.08, 0, 0), (.13, .055, .055))
    cyl(S0.TOM(), BO, (.02, 0, .10), .055, .20)
    PL = K.empty("plg", (0, 0, 0))
    hb(CREAM(), PL, (0, 0, 0), (.075, .055, .09), bevel=.025)
    for q in (-1, 1):
        cyl(BRAS(), PL, (q * .035, 0, -.13), .012, .10)
    F = Fish(napkin=False)
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    DR = specks(30, .018, 1.6, 4)
    keylight(.95, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t, [(-.55, 2.95, .15 + 1.4 * ((.8 * t + j / 3) % 1), .018, .06) for j in range(3)])
        z0 = Se.at(0, 3.8) + .06
        bt.put(t, (.15, 3.85, z0), .0, roll=.06)
        up = seg(u, .30, .72)
        dn = 1 - ease(seg(u, .20, .34))
        w = math.sin(11 * t) * (up > 0) * (up < 1)
        bu(T, t, lt, b, .22, 3.70, lerp(-.35, -.55, up), z=z0 + .10, look=(-.5, lerp(-.8, -.1, up)), wide=1.3, brow=lerp(-.6, .8, seg(u, .72, .8)), tilt=-.30 * dn, nod=.35 * dn, arms=(1.9 + .35 * w, 1.9 - .35 * w), blink=lt - 2.8)
        top = Vector((-.10, 3.22, z0 + .95))
        bot = Vector((-.62, 2.95, -.05))
        A.pts(RO, [tuple(top.lerp(bot, q) + Vector((0, 0, -.10 * math.sin(PI * q)))) for q in np.linspace(0, 1, 14)])
        for i, (E, a) in enumerate(((BO, .0), (PL, .45))):
            f = min(1, max(0, (up - a) / .5)) if i == 0 else min(.62, max(0, (up - a) / .5))
            p = bot.lerp(top, f)
            E.location = p + Vector((0, -.05, -.05)) if 0 < f < 1 or i else (0, 0, -9)
            E.rotation_euler = (0, .3 * math.sin(4 * t), .4)
        g = ease(seg(u, .66, .80))
        F.put(t, (-.95, 2.95, -.55 + 1.05 * g), (0, .25 * math.sin(3 * t), PI + .5), .72, .4 * abs(math.sin(5 * t)) * g, (-.5, .5))
        for o, p, q, r in DR:
            f = (1.4 * t + p) % 1
            o.location = (-.62 + .5 * (q - .5) * f, 2.9 - .2 * r * f, .7 * up * (1 - f) + .02)
            o.scale = (.018 * (0 < up < 1) * (1 - f) + .0001,) * 3
        dolly(u, (-.55, -.85, 1.05), (.15, -.65, 1.35), (-.15, 3.8, .72), (-.10, 3.8, .85), 27, (.05, -.05))
        return {}
    return anim


def s_milk(S, T):
    """Ziad kneels at the rim and lifts a glass out of the sea: it is full of small still lights; he holds it up against the dark sky with its stars: above and below the same; behind him Burghi dips a biscuit into the sea and thinks better of it."""
    P.air("nite48", .75)
    stars(560, 16)
    Se = Milk()
    bt = Boat(meter=False, lamp=False)
    z = Y0.ziad()
    b = insp(bag=False)
    GL = K.empty("gls", (0, 0, 0))
    V.lathe("gls", [(0, 0), (.055, 0), (.075, .20)], K.pbr("w_gls", (.7, .8, .6), .05, alpha=.18, coat=.6), GL, n=50)
    ring(CREAM(), GL, (0, 0, .20), .075, .006)
    q0 = random.Random(8)
    for i in range(36):
        a = 2.4 * i
        h = q0.uniform(.02, .15)
        ball(LUM(1.8), GL, ((.045 + .1 * h) * (i / 36) ** .5 * math.cos(a), (.045 + .1 * h) * (i / 36) ** .5 * math.sin(a), h), .0055)
    BI = cyl(K.pbr("w_bis", (.52, .28, .08), .8, bump=.4, bscale=30), None, (0, 0, 0), .10, .03, (PI / 2, 0, 0))
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(.95, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t, [(-1.2, 3.3, .1 + 1.1 * ((.6 * t + j / 2) % 1), .014, .06) for j in range(2)])
        z0 = Se.at(0, 3.8) + .06
        bt.put(t, (.0, 3.85, z0), .0)
        k = ease(seg(u, .14, .46))
        z.location = (-.55, 3.80, z0 + .05)
        hd = (lerp(.42, .40, k), lerp(-.40, -.36, k), lerp(.72, 1.62, k))
        zi(T, t, z, (*hd, .1, .3), (-.30, -.26, 1.02, -.1, .4), 1, yaw=.35, pitch=lerp(.25, -.22, k), lean=.10 * (1 - k), brows=.9, blink=lt - 2.4)
        GL.location = Vector(z.location) + Vector((hd[0] + .02, hd[1] - .08, hd[2] - .06))
        GL.rotation_euler = (0, .06 * math.sin(2 * t), .4 * t)
        d = math.sin(PI * seg(u, .30, .62))
        bu(T, t, lt, b, .70, 3.74, .10, z=z0 + .10, look=(.3, -.5 * d + .3 * (u > .62)), wide=1.1, brow=.5 + .6 * (u > .62), tilt=.10 * d, nod=.12 * d, arms=(1.8, 2.0 - .7 * d), blink=lt - 1.7)
        BI.location, BI.rotation_euler = (1.16, 3.40, z0 + 1.0 - .62 * d), (PI / 2, .3 + .5 * d, 0)
        dolly(u, (-.45, -.55, 1.15), (.15, -.35, 1.35), (-.05, 4.2, .98), (-.05, 4.2, 1.28), 27, (.05, -.05))
        return {}
    return anim


def s_bill(S, T):
    """The bill: Burghi licks the pencil, writes, the paper runs out of his bag, over the rim, over the water; he writes on; it lies on the light like a road; a hermit crab begins to walk on it."""
    P.air("nite48", .78)
    stars(300, 17)
    Se = Milk()
    bt = Boat(lamp=False)
    b = insp()
    BL = Bill(70, 34)
    PE = K.empty("pen", (0, 0, 0))
    cyl(MUST(), PE, (0, 0, .13), .014, .24)
    K.prim("cone", "pen", INK(), PE, loc=(0, 0, 0), rot=(PI, 0, 0), radius1=.013, radius2=.001, depth=.03, vertices=16)
    CB = K.empty("cra", (0, 0, 0))
    ball(S0.TOM(), CB, (0, 0, .05), (.09, .06, .05))
    V.lathe("crs", [(0, .15), (.05, .13), (.08, .07), (.06, .0), (0, 0)], MUST(), CB, n=30).location = (.05, .02, .05)
    for q in (-1, 1):
        ball(CREAM(), CB, (-.06, q * .025 - .03, .13), .020)
        ball(INK(), CB, (-.075, q * .025 - .035, .13), .011)
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        z0 = Se.at(.4, 3.8) + .06
        bt.put(t, (.45, 3.9, z0), .0, 0, 0)
        w = math.sin(17 * t)
        bu(T, t, lt, b, .45, 3.76, -.35, z=z0 + .10, look=(-.35, -.75), wide=.85, brow=-.4, tilt=.05 * math.sin(3 * t), nod=.14, arms=(1.95 + .08 * w, 1.95), blink=lt - 2.6)
        L_ = lerp(.35, 3.4, ease(seg(u, .05, .95)))
        p = [(.18, 3.30, z0 + 1.02), (.05, 3.26, z0 + .86), (-.06, 3.18, z0 + .55), (-.12, 3.08, .10)]
        for i in range(1, 22):
            f = L_ * i / 21
            x, y = -.14 - .95 * f + .10 * math.sin(2.2 * f), 3.04 - .16 * math.sin(1.4 * f) - .10 * f
            p.append((x, y, Se.at(x, y) + .035))
        BL.put(p, .13, (.12, 1., 0), (0, 0, 1))
        PE.location, PE.rotation_euler = (.08 + .05 * w, 3.20, z0 + .97), (-.4, .5 + .08 * w, 0)
        c = seg(u, .45, 1.)
        x = lerp(-2.4, -.9, c)
        CB.location, CB.scale = (x, 2.72, Se.at(x, 2.72) + .05 + .015 * abs(math.sin(16 * t))) if c > 0 and L_ > 2.0 else (0, 0, -9), (1.2,) * 3
        CB.rotation_euler = (0, 0, PI + .05 * math.sin(16 * t))
        dolly(u, (.45, -.65, 1.25), (-.45, -.75, 1.35), (.05, 3.8, .85), (-.25, 3.8, .72), 27, (.05, -.05))
        return {}
    return anim


def s_pay(S, T):
    """The bill goes from fin to fin: a row of fish and one whale's eye pass it on, everyone reads, shakes the head, gives it on; Ziad in the bow follows it with his eyes to the last one, who gives it back to him."""
    P.air("nite48", .75)
    stars(420, 18)
    Se = Milk()
    bt = Boat(meter=False, lamp=False)
    z = Y0.ziad()
    FS = [Fish(m1, m2, False) for m1, m2 in ((S0.TOM(), MUST()), (MUST(), PETR()), (PETR(), CREAM()), (OLIV(), S0.TOM()))]
    BI = K.empty("bi2", (0, 0, 0))
    hb(IVOR(), BI, (0, 0, 0), (.15, .006, .21), bevel=0)
    for i in range(6):
        hb(INK(), BI, (-.03 * (i % 2), -.010, .15 - .055 * i), (.10 - .03 * (i % 2), .003, .007), bevel=0)
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        n = 4.6 * seg(u, .04, .92)
        Se.put(t, [(.35 + .55 * j, 4.6, .3 + .5 * ((.7 * t + j / 4) % 1), .012, .05) for j in range(4)])
        z0 = Se.at(-.9, 3.8) + .06
        bt.put(t, (-1.15, 3.85, z0), .12)
        PS = [Vector((.35 + .58 * j, 4.9 - .30 * j, .40)) for j in range(4)]
        for j, F in enumerate(FS):
            on = math.exp(-((n - j - .5) / .45) ** 2)
            F.put(t, PS[j] + Vector((0, 0, .12 * on + .03 * math.sin(2 * t + j))), (0, -.55, .35 + .5 * on * math.sin(12 * t)), .62, .15 + .3 * on * abs(math.sin(9 * t)), (0, .3))
        i, f = min(3, int(n)), n % 1
        mv = ease(seg(f, .72, 1.))
        hm = Vector((-.42, 3.42, 1.22 + z0))
        a = PS[i] + Vector((-.32, -.22, .30))
        c = PS[i + 1] + Vector((-.32, -.22, .30)) if i < 3 else hm
        if n >= 4:
            a = c = hm
        BI.location = a.lerp(c, mv) + Vector((0, 0, .35 * math.sin(PI * mv)))
        BI.rotation_euler = (-.15, .10 * math.sin(5 * t) + 2 * PI * mv * (i == 3), .1)
        z.location = (-.90, 3.80, z0 + .06)
        g = seg(u, .74, .86)
        zi(T, t, z, (lerp(.32, .46, g), lerp(-.28, -.34, g), lerp(1.02, 1.16, g), .1, .3), (-.30, -.24, 1.0, -.1, .4), 1, yaw=lerp(.75, .35, g), pitch=.06, brows=.8, tilt=.10 * math.sin(PI * g), blink=lt - 2.3)
        dolly(u, (.45, -.45, 1.15), (-.35, -.75, 1.45), (.25, 4.4, .82), (.10, 4.4, .92), 26, (-.05, .05))
        return {}
    return anim


def s_fish(S, T):
    """Under the water, light everywhere: Burghi in a glass diving helmet over his cap swims from fish to fish with his meter, holds it to each belly, notes; the small fish stand in a queue; at the end of it a huge shy one."""
    P.air("deep48", 1.25)
    SP = specks(150, .013, 1.7, 9)
    b = insp()
    HE = ball(K.pbr("w_hel", (.75, .9, .66), .04, alpha=.09, coat=.5), None, (0, 0, 0), .46)
    me = Meter(None, (0, 0, 0), .75)
    FS = [(Fish(m1, m2, False), s) for m1, m2, s in ((MUST(), S0.TOM(), .42), (S0.TOM(), CREAM(), .46), (OLIV(), MUST(), .40), (MUST(), PETR(), .44), (PETR(), S0.TOM(), 1.5))]
    BU = [(ball(K.pbr("w_bub", (.8, .95, .7), .05, alpha=.25, coat=.6), None, (0, 0, -9), .03), i) for i in range(18)]
    keylight(1.3, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for o, p, q, r in SP:
            o.location = (-3.4 + 6.8 * ((p + .012 * t) % 1), 3.2 + 5 * r, -.7 + 3.6 * ((q + .02 * t * (r - .3)) % 1))
        n = 3.2 * u
        i, f = int(n), ease(seg(n % 1, .55, 1.))
        off = i + f
        x = -.75
        bu(T, t, lt, b, x, 3.6, .55, z=.22 + .06 * math.sin(2 * t), look=(.6, -.2), wide=1.1, brow=.4, tilt=.10 * math.sin(1.7 * t), nod=.05, arms=(1.7 + .15 * math.sin(3 * t), 1.95), blink=lt - 2.2)
        HE.location = (x, 3.6, 1.40 + .06 * math.sin(2 * t))
        me.E.location, me.E.rotation_euler = (x + .62, 3.24, .98 + .06 * math.sin(2 * t)), (0, .05, .15)
        me.put(t, .06 + .05 * math.sin(20 * t), look=(.6, 0), wide=1.0)
        for j, (F, s) in enumerate(FS):
            d = j - off
            fx = x + 1.05 + .82 * d + (1.0 if j == 4 else 0)
            out = max(0, -d)
            F.put(t + j, (fx + .3 * out, 3.9 + .15 * j - .2 * out, .95 + .05 * math.sin(2 * t + j) + 1.6 * out + (.15 if j == 4 else 0)), (0, .6 * out, 0), s, .3 * (abs(d) < .3) * abs(math.sin(8 * t)), (-.6, 0))
        for o, i_ in BU:
            f_ = (.35 * t + i_ / 18) % 1
            o.location = (x + .18 * math.sin(7 * f_ + i_), 3.5, 1.75 + 1.6 * f_)
            o.scale = (.018 + .03 * f_,) * 3
        dolly(u, (.35, -.45, 1.05), (-.15, -.75, 1.25), (.25, 4.2, 1.02), (.40, 4.2, 1.10), 26, (.06, -.06))
        return {}
    return anim
