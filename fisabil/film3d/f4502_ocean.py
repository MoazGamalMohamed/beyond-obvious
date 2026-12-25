"""FILM 45, scene 2: the gap in the middle of the ocean.

Lines: 0 B and why do they hide behind the meat? | 1 Z because the world is at war... and the ships sink in the far sea! | 2 B and where are the planes that guard them? | 3 Z their fuel ends... before they reach the middle of the sea! | 4 B then let us build them an airport there! | 5 Z on the water, Burghi?! | 6 B well... we build it on a big ship! | 7 Z but iron is scarce! everybody wants iron! | 8 B a ship without iron?! that is madness!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "99% Invisible")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hide)), dict(t0=w(1) - .3, f=live(s_ships)), dict(t0=w(2) - .3, f=live(s_look)), dict(t0=w(3) - .3, f=live(s_fuel)),
            dict(t0=w(4) - .3, f=live(s_airport)), dict(t0=w(5) - .3, f=live(s_carpet)), dict(t0=w(6) - .3, f=live(s_crayon)), dict(t0=w(7) - .3, f=live(s_iron)),
            dict(t0=w(8) - .3, f=live(s_wood))]


def _boat(par=None, s=1., m=None):
    """A small cargo steamer, 1.9 long, bow at -x."""
    E = K.empty("stm", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, q_ = 40, 10
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, q_))
    hm = m or K.pbr("i_hul", (.085, .10, .070), .5, coat=.3)
    for sd in (-1, 1):
        w = .26 * np.sin(np.clip(.04 + 1.5 * a, 0, 1) * PI / 2) ** .7 * np.clip((1.02 - a) * 9, 0, 1) ** .5 * (.6 + .4 * f)
        K.mesh("stm", np.stack([-.95 - .10 * f * (1 - a) + 1.9 * a, sd * w, -.10 + .36 * f + .10 * f * (1 - a) ** 3], -1).reshape(-1, 3), OK.grid(n, q_), hm, E)
    hb(O.WOOD(1), E, (.02, 0, .21), (.84, .20, .012), bevel=0)
    hb(CREAM(), E, (.18, 0, .34), (.20, .14, .12), bevel=.02)
    hb(CREAM(), E, (.12, 0, .50), (.10, .12, .05), bevel=.01)
    cyl(S0.TOM(), E, (.30, 0, .56), .055, .26)
    cyl(INK(), E, (.30, 0, .69), .058, .05)
    for i in range(3):
        hb((O.WOOD(0), MUST(), O.WOOD(2))[i], E, (-.62 + .24 * i, 0, .27), (.10, .13, .055), bevel=.01)
    return E


def s_hide(S, T):
    """Burghi has disguised himself as a ham: net, label, hanging on a hook between the others; he turns slowly on his string and asks from there; the scholars drink tea and don't notice; Ziad pushes him with a finger: he spins."""
    P.air("cold45", 1.)
    cellar(6., 5.8, 3.3, lamps=((-1.4, 3.6), (1.4, 3.6)), power=70)
    HM = [(ham((x, 3.05, 2.45), .95, i), i) for i, x in enumerate((-1.75, -1.1, 1.05, 1.7))]
    b, ts = agent(hat_=False)
    B = bpy.data.objects["b_body"]
    for k in range(5):
        zz = .08 + .09 * k
        w = .235 * math.sin(PI * (.18 + .16 * k)) + .015
        ring(CREAM(), B, (0, 0, zz), w, .008)
    RP = K.tube("hok", [(0, 0, 0)] * 4, .016, O.BRASS(), None)
    TG = K.empty("tag", (0, 0, 0))
    hb(CREAM(), TG, (0, 0, 0), (.10, .004, .06), bevel=.003)
    for i in range(3):
        hb(INK(), TG, (0, -.006, .03 - .03 * i), (.07 - .015 * i, .002, .005), bevel=0)
    z = D0.ziad()
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        sp = max(0, u - .66) * lt / max(u, 1e-6)
        ro = .35 * math.sin(1.1 * t) + 9 * (1 - math.exp(-1.2 * sp))
        for h, i in HM:
            h(t + i, .04)
        bu(T, t, lt, b, -.05, 3.0, ro, z=.62, look=(.2 * math.sin(2 * t), -.1), wide=lerp(.9, 1.4, min(1, 8 * sp)), brow=.6, tilt=.06 * math.sin(1.6 * t), arms=(.55, .55), blink=lt - 1.2)
        ts.put(t, 0)
        A.pts(RP, [(-.05, 3.0, 3.1), (-.05, 3.0, 2.35), (-.02, 3.0, 2.20), (-.05, 3.02, 2.14)])
        TG.location, TG.rotation_euler = (-.05 + .22 * math.cos(ro - PI / 2), 3.0 + .22 * math.sin(ro - PI / 2), 1.05), (0, .1 * math.sin(3 * t), ro)
        z.location = (.62, 2.65, 0)
        p = ease(seg(u, .52, .64)) * (1 - ease(seg(u, .74, .84)))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.24, -.42, p), lerp(-.26, .05, p), lerp(1.0, 1.24, p), -.1, .4), 1, yaw=-.40, pitch=-.04, brows=.8, blink=lt - .8)
        dolly(u, (.35, -1.15, 1.45), (-.25, -1.05, 1.55), (-.02, 3.0, 1.35), (.05, 3.0, 1.35), 27, (.05, -.05))
        return {}
    return anim


def s_ships(S, T):
    """The far sea in grey light: a row of small steamers in the swell; one after another their lamps go out and only an oil drum, a hat, a life belt drift there; quiet, no hit is shown; the last captain keeps his lamp up."""
    P.air("sea45", .75)
    sea = Sea(SEA44(1), amp=1.5)
    BT = []
    for i in range(6):
        E = _boat(None, .85)
        l = ball(glow("i_lm%d" % i, (1, .66, .26), 3.), E, (-.02, -.15, .62), .035)
        BT.append((E, l, i))
    FL = []
    r = random.Random(5)
    for i in range(9):
        E = K.empty("flt", (0, 0, 0))
        k = i % 3
        if k == 0:
            cyl(K.pbr("i_drm", (.30, .11, .030), .6, bump=.6), E, (0, 0, 0), .09, .26, (0, PI / 2, .3))
        elif k == 1:
            ring(CREAM(), E, (0, 0, 0), .13, .035)
            for j in range(4):
                ball(S0.TOM(), E, (.13 * math.cos(j * PI / 2), .13 * math.sin(j * PI / 2), 0), (.045, .045, .038))
        else:
            hb(O.WOOD(1), E, (0, 0, 0), (.16, .05, .02), bevel=.005)
        FL.append((E, r.uniform(-1.7, 1.8), r.uniform(2.2, 4.6), r.uniform(0, 6)))
    fg = K.pbr("i_fog", (.60, .50, .30), 1., alpha=.05)
    for i in range(7):
        ball(fg, None, (-4 + 1.4 * i, 8 + 1.0 * (i % 3), .5), (2.4, .7, .7)).visible_shadow = False
    keylight(.9, (0, 3.5, 1.2))

    def anim(t, lt, u):
        sea.put(t)
        for E, l, i in BT:
            x, y = -2.4 + 1.05 * i + .06 * t, 4.4 + .75 * i
            q = ease(seg(u, .30 + .09 * i, .62 + .09 * i)) if i < 5 else 0
            E.location = (x, y, sea.at(x, y) + .02 - 1.0 * q)
            E.rotation_euler = (.05 * math.sin(1.4 * t + i), -.05 * math.sin(1.1 * t + 2 * i) - .25 * q, .15)
            l.scale = (.035 * (1 if u < .26 + .09 * i or i == 5 else 0) + .0001,) * 3
        for j, (E, x, y, w) in enumerate(FL):
            k = ease(seg(u, .45 + .03 * j, .60 + .03 * j))
            E.location = (x + .05 * math.sin(.7 * t + w), y, sea.at(x, y) + .02 - .5 * (1 - k))
            E.rotation_euler = (.25 * math.sin(1.3 * t + w), .25 * math.sin(1.1 * t + 2 * w), w + .1 * t)
        dolly(u, (-.65, -1.55, 1.25), (.25, -.95, 1.45), (.10, 5.0, .55), (.55, 5.0, .55), 27, (-.05, .04))
        return {}
    return anim


def s_look(S, T):
    """Burghi on a life raft with a pair of binoculars as big as two buckets: he searches the sky: a cloud, a gull with an aviator cap; through the glasses his eyes are gigantic; the gull shrugs."""
    P.air("sea45", 1.1)
    sea = Sea()
    c = clouds(8, 105)
    b, ts = agent()
    RF = K.empty("raf", (0, 0, 0))
    for i in range(6):
        cyl(O.WOOD(i % 3), RF, (-.62 + .25 * i, 0, 0), .115, 1.5, (PI / 2, 0, 0))
    hb(CREAM(), RF, (0, -.45, .10), (.75, .03, .02), bevel=.005)
    BN = K.empty("bin", (0, 0, 0))
    for q in (-1, 1):
        o = V.lathe("bin", [(.10, .0), (.105, .22), (.17, .30), (.175, .62), (.155, .62), (.15, .32), (.09, .22), (.085, 0)], INK(), BN, n=50)
        o.location, o.rotation_euler = (q * .165, 0, 0), (PI / 2, 0, 0)
        ring(O.BRASS(), BN, (q * .165, -.62, 0), .165, .014, (PI / 2, 0, 0))
        g = cyl(K.pbr("t_gls", (.80, .82, .62), .02, coat=1., alpha=.10), BN, (q * .165, -.58, 0), .155, .01, (PI / 2, 0, 0))
        g.visible_shadow = False
        ball(CREAM(), BN, (q * .165, -.50, 0), (.125, .05, .125))
    PU = [ball(INK(), BN, (q * .165, -.555, 0), (.06, .02, .06)) for q in (-1, 1)]
    hb(INK(), BN, (0, -.15, 0), (.08, .10, .035), bevel=.02)
    GU = K.empty("gul", (0, 0, 0))
    ball(CREAM(), GU, (0, 0, 0), (.20, .10, .10))
    ball(CREAM(), GU, (-.20, 0, .10), .085)
    V.lathe("gcp", [(.092, -.02), (.094, .03), (.06, .08), (0, .095)], LEATHER(), GU, n=30).location = (-.20, 0, .11)
    K.prim("cone", "gul", MUST(), GU, loc=(-.31, 0, .085), rot=(0, -PI / 2, 0), radius1=.028, radius2=.004, depth=.10, vertices=14)
    for q in (-1, 1):
        ball(INK(), GU, (-.255, q * .06, .115), .014)
    WG = []
    for q in (-1, 1):
        W_ = K.empty("gul", (0, q * .07, .04), GU)
        ball(K.pbr("i_gwg", (.44, .42, .32), .7), W_, (.03, q * .26, 0), (.09, .27, .014))
        WG.append((W_, q))
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        c(t)
        sea.put(t)
        z0 = sea.at(-.1, 2.9)
        RF.location, RF.rotation_euler = (-.15, 2.95, z0 + .10), (.04 * math.sin(1.3 * t), .05 * math.sin(1.6 * t), .1)
        a = lerp(-.55, .55, ease(seg(u, .08, .80)))
        bu(T, t, lt, b, -.15, 2.95, a, z=z0 + .20, look=(0, .2), wide=1., brow=.6, tilt=.04 * math.sin(2 * t), nod=-.10, arms=(2.0, 2.0), blink=9)
        ts.put(t, 0)
        p = Vector((-.15, 2.95, z0 + 1.32)) + Vector((.30 * math.sin(a), -.30 * math.cos(a), 0))
        BN.location, BN.rotation_euler = p, (-.12, .04 * math.sin(2 * t), a)
        for o, q in zip(PU, (-1, 1)):
            o.location = (q * .165 + .045 * math.sin(3 * t), -.555, .035 * math.sin(2.1 * t))
        k = seg(u, .25, .75)
        GU.location = (lerp(2.3, .85, ease(k)), 3.6, 2.02 + .06 * math.sin(3 * t))
        GU.rotation_euler = (0, .05 * math.sin(3 * t), .25)
        sh = seg(u, .80, .88)
        for W_, q in WG:
            W_.rotation_euler = (q * (.55 * math.sin(7 * t) * (1 - sh) + 1.0 * sh), 0, 0)
        dolly(u, (.35, -1.05, 1.25), (-.25, -.95, 1.45), (.05, 3.0, 1.32), (.15, 3.0, 1.40), 27, (.05, -.05))
        return {}
    return anim


def s_fuel(S, T):
    """A map as wide as a stage: left the old land, right the new; from each side a plane pulls a cord that ends too early: jerk, back; in the middle remains a dark hole of sea; Ziad walks there with a lamp and lights it: nobody."""
    P.air("noir45", 1.05)
    hb(O.WOOD(1), None, (0, 4.0, -.03), (3.4, 1.7, .05), bevel=.03)
    hb(PETR(), None, (0, 4.0, .025), (3.2, 1.5, .012), bevel=0)
    r = random.Random(3)
    gm = K.pbr("i_lnd", (.44, .33, .12), .9, bump=.8, bscale=8, col2=(.25, .27, .10), cscale=2)
    for q in (-1, 1):
        for i in range(16):
            s = r.uniform(.22, .5)
            ball(gm, None, (q * r.uniform(2.45, 3.2), r.uniform(2.7, 5.3), .03), (s, s * r.uniform(.7, 1.1), .10))
    dk = K.pbr("i_hol", (.004, .012, .011), .4)
    cyl(dk, None, (0, 4.0, .042), .95, .008, n=80).scale = (.80, 1.25, .004)
    PL = []
    for q in (-1, 1):
        e, pr = plane(None, (0, 0, 0), .95, 0, MUST() if q < 0 else S0.TOM())
        rp = K.tube("crd", [(0, 0, 0)] * 14, .012, CREAM(), None)
        cyl(O.BRASS(), None, (q * 2.35, 4.2, .16), .05, .32)
        PL.append((q, e, pr, rp))
    z = D0.ziad()
    LL = K.light("POINT", (0, 0, 0), 42, (1, .72, .36), .06)
    LL.visible_glossy = False
    LB = ball(glow("i_blb", (1, .72, .34), 3.), None, (0, 0, 0), .06)
    keylight(.95, (0, 3.4, 1.5))

    def anim(t, lt, u):
        for q, e, pr, rp in PL:
            k = ease(seg(u, .04, .34))
            d = max(0, u - .34) * lt / max(u, 1e-6)
            x = q * lerp(2.2, .82, k) + q * (.55 * (1 - math.exp(-3 * d)) + .10 * math.exp(-2 * d) * math.sin(12 * d))
            zz = .30 + .75 * math.sin(.5 * PI * k) - .25 * min(1, d) + .04 * math.sin(3 * t + q)
            e.location, e.rotation_euler = (x, 4.2, zz), (.12 * math.sin(9 * d) * math.exp(-2 * d), .06 * math.sin(2 * t), q * PI / 2 * -1 + PI)
            e.rotation_euler.z = -PI / 2 if q > 0 else PI / 2
            for p in pr:
                p.rotation_euler = (0, 16 * t, 0)
            a, b_ = Vector((q * 2.35, 4.2, .30)), Vector((x + q * .45, 4.2, zz + .12))
            sl = .5 * (1 - k) + .22 * min(1, d)
            A.pts(rp, [a.lerp(b_, f) - Vector((0, 0, sl * math.sin(PI * f))) for f in np.linspace(0, 1, 14)])
        g = ease(seg(u, .48, .74))
        z.location = (lerp(-.10, 0., g), lerp(2.3, 3.55, g), .04 + .03 * abs(math.sin(9 * t)) * (0 < g < 1))
        zi(T, t, z, (.38, -.30, 1.28, .2, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55 * math.sin(1.2 * t) * (g >= 1), brows=.9, blink=lt - .8)
        LB.location = z.location + Vector((.40, -.36, 1.12))
        LL.location = z.location + Vector((.40, -.42, 1.12))
        dolly(u, (-.35, -1.75, 2.25), (.25, -1.25, 2.05), (.0, 3.9, .70), (.0, 3.9, .80), 27, (-.04, .04))
        return {}
    return anim


def s_airport(S, T):
    """Burghi, building master with a rolled plan: with a paint roller he draws a runway straight over the waves; lamps left and right, a wind sock; behind him the waves simply eat it again; he paints faster."""
    P.air("sea45", 1.15)
    sea = Sea()
    b, ts = agent(hat_=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("hlm", [(.37, .0), (.35, .01), (.29, .02), (.285, .09), (.21, .19), (.09, .235), (0, .24)], MUST(), H_, n=60).location = (0, .03, .26)
    n, k = 60, 8
    u_, v_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, k))
    RW = K.mesh("rwy", np.zeros((n * k, 3)), OK.grid(n, k), K.pbr("i_asp", (.055, .055, .044), .8, bump=.5, bscale=30), None)
    DS = [hb(CREAM(), None, (0, 0, -9), (.16, .035, .006), bevel=0) for _ in range(9)]
    LM = [(ball(glow("i_rl", (1, .66, .22), 3.), None, (0, 0, -9), .035), i // 2, (-1) ** i) for i in range(18)]
    RO = K.empty("rol", (0, 0, 0))
    cyl(S0.TOM(), RO, (0, 0, .09), .09, .56, (PI / 2, 0, 0))
    K.tube("rol", [(0, .30, .09), (0, .34, .09), (0, .34, .26), (0, .0, .30), (0, .0, .95)], .014, O.BRASS(), RO)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        x1 = lerp(-1.4, 1.25, u) + .10 * math.sin(6 * t)
        x0 = lerp(-2.6, -.1, max(0, u - .12) / .88)
        X = x0 + (x1 - x0) * u_
        Y = 3.35 + .34 * v_
        A.put(RW, np.stack([X, Y, sea.f(X, Y) + .035 - .12 * np.clip((.16 - u_) / .16, 0, 1)], -1).reshape(-1, 3))
        for i, o in enumerate(DS):
            x = -2.4 + .45 * i
            o.location = (x, 3.35, sea.at(x, 3.35) + .05) if x0 + .3 < x < x1 - .1 else (0, 0, -9)
        for o, i, q in LM:
            x = -2.4 + .45 * i
            o.location = (x, 3.35 + .40 * q, sea.at(x, 3.35 + .4 * q) + .07) if x0 + .25 < x < x1 - .1 else (0, 0, -9)
        RO.location, RO.rotation_euler = (x1 + .02, 3.35, sea.at(x1, 3.35) + .03), (0, -.35, 0)
        bx = x1 - .55
        bu(T, t, lt, b, bx, 3.15, .55, z=sea.at(bx, 3.1) + .02, look=(.4 * math.sin(2 * t), -.2), wide=1.1, brow=.9, tilt=.10 * math.sin(6 * t), arms=(1.4, 1.7 + .15 * math.sin(6 * t)), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (-.65, -1.15, 1.65), (.45, -1.05, 1.55), (-.35, 3.2, .78), (.45, 3.2, .78), 26, (-.05, .05))
        return {}
    return anim


def s_carpet(S, T):
    """Ziad stands before it, up to his knees in the sea, arms folded... then open: a tiny plane comes in, lands on the painted strip: splash, only its tail fin; bubbles; a pilot no bigger than a thumb climbs on it and wrings his scarf."""
    P.air("sea45", 1.15)
    sea = Sea()
    z = D0.ziad()
    e, pr = plane(None, (0, 0, 0), .95)
    pt = K.empty("plt", (0, 0, 0))
    ball(LEATHER(), pt, (0, 0, .07), (.045, .035, .07))
    ball(K.pbr("i_skn", (.62, .38, .20), .7), pt, (0, 0, .17), .048)
    V.lathe("plt", [(.051, -.01), (.053, .02), (.03, .05), (0, .055)], LEATHER(), pt, n=24).location = (0, 0, .175)
    sc = K.tube("psc", [(0, 0, 0)] * 5, .014, MUST(), None)
    r = random.Random(4)
    DR = [(ball(K.pbr("t_drp", (.62, .72, .50), .04, coat=1., alpha=.7), None, (0, 0, -9), r.uniform(.012, .035)), r.uniform(0, 2 * PI), r.uniform(.4, 1.4), r.uniform(1., 2.6)) for _ in range(60)]
    BB = [(ball(K.pbr("t_bub", (.80, .80, .58), .04, coat=1., alpha=.35), None, (0, 0, -9), 1), r.uniform(-.3, .3), r.uniform(-.2, .2), r.random()) for _ in range(12)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = seg(u, .02, .42)
        d = max(0, u - .42) * lt / max(u, 1e-6)
        px, py = .75, 3.4
        sea.put(t, [(px, py, 1.6 * d - .5 * i, .10 * math.exp(-1.2 * d), .12) for i in range(3) if 1.6 * d - .5 * i > 0])
        z0 = sea.at(px, py)
        if d <= 0:
            e.location, e.rotation_euler = (lerp(3.6, px, k), lerp(4.6, py, k), lerp(2.6, z0, k ** .8)), (.0, .0, -1.15)
        else:
            q = min(1, 2.2 * d)
            e.location, e.rotation_euler = (px, py, z0 - .42 * q + .02 * math.sin(3 * t)), (.95 * q, .05 * math.sin(2 * t), -1.15)
        for p in pr:
            p.rotation_euler = (0, 16 * t if d <= 0 else 0, 0)
        for o, a, v, w in DR:
            q = Vector((px + v * d * math.cos(a), py + v * d * math.sin(a), z0 + w * d - 4.9 * d * d))
            o.location = q if 0 < d and q.z > z0 - .1 else (0, 0, -9)
        for o, x, y, p in BB:
            f = (1.2 * t + p) % 1
            o.location = (px - .3 + x, py + y, z0 + .02) if d > .4 else (0, 0, -9)
            o.scale = (.05 * f + .001,) * 3
        g = ease(seg(u, .62, .74))
        pt.location = (px + .32, py - .02, z0 + lerp(-.2, .22, g)) if u > .60 else (0, 0, -9)
        c = pt.location
        w = math.sin(8 * t)
        A.pts(sc, [(c.x - .07, c.y - .05, c.z + .13 + .01 * w), (c.x - .05, c.y - .08, c.z + .10), (c.x, c.y - .09, c.z + .11 + .01 * w), (c.x + .05, c.y - .08, c.z + .10), (c.x + .07, c.y - .05, c.z + .13 - .01 * w)] if u > .7 else [(0, 0, -9)] * 5)
        z.location = (-.62, 2.95, -.55)
        o_ = ease(seg(u, .12, .3))
        zi(T, t, z, (lerp(.20, .40, o_), -.28, 1.10, .2, .5 * o_), (lerp(-.20, -.42, o_), -.28, 1.10, -.2, .5 * o_), 1, yaw=.40, pitch=.05, brows=1., blink=lt - .8)
        dolly(u, (-.35, -1.05, 1.25), (.25, -.75, 1.25), (.10, 3.1, .62), (.15, 3.1, .60), 27, (-.05, .05))
        return {}
    return anim


def s_crayon(S, T):
    """On a school board with chalk: Burghi draws a boat; bigger; a boat bigger than the board: he goes on over the frame, over the wall, over Ziad's jumper; ends with a proud point on the camera."""
    P.air("warm45", 1.05)
    hb(BRICK(), None, (0, 4.6, 1.6), (4.2, .05, 1.8), bevel=0)
    hb(STONE(), None, (0, 3.2, -.05), (4.2, 2., .05), bevel=0)
    hb(O.WOOD(1), None, (0, 4.50, 1.45), (1.05, .035, .68), bevel=.02)
    hb(K.pbr("i_brd", (.030, .060, .045), .9), None, (0, 4.46, 1.45), (.98, .012, .61), bevel=0)
    ck = glow("i_chk", (.95, .88, .66), .7)
    P1 = [(-.45, 1.35), (-.30, 1.15), (.30, 1.15), (.45, 1.35), (-.45, 1.35), (0, 1.35), (0, 1.75), (.25, 1.45), (0, 1.45)]
    P2 = [(-2.6, 1.55), (-2.1, .45), (2.1, .45), (2.7, 1.62), (-2.6, 1.55), (-2.0, 1.60), (-2.0, 2.0), (-1.2, 2.0), (-1.2, 1.62), (1.2, 1.62), (1.2, 2.35), (1.9, 2.35), (1.9, 1.62)]

    def dens(P_, n):
        s = [0]
        for a, b_ in zip(P_, P_[1:]):
            s.append(s[-1] + math.dist(a, b_))
        o = []
        for i in range(n):
            f = s[-1] * i / (n - 1)
            j = min(len(P_) - 2, sum(1 for q in s[1:] if q < f))
            g = (f - s[j]) / max(1e-6, s[j + 1] - s[j])
            o.append((lerp(P_[j][0], P_[j + 1][0], g) + .008 * math.sin(3.1 * i), lerp(P_[j][1], P_[j + 1][1], g) + .008 * math.sin(2.3 * i + 1)))
        return o
    D1, D2 = dens(P1, 90), dens(P2, 170)
    T1, T2 = K.tube("chk", [(0, 0, 0)] * 90, .011, ck, None), K.tube("chk", [(0, 0, 0)] * 170, .018, ck, None)
    b, ts = agent()
    z = D0.ziad()
    CH = hb(CREAM(), None, (0, 0, 0), (.018, .05, .018), bevel=.004)
    keylight(1.2, (0, 2.8, 1.4))

    def anim(t, lt, u):
        k1, k2 = seg(u, .04, .28), seg(u, .32, .88)
        q1 = [D1[min(89, int(k1 * i))] for i in range(90)]
        q2 = [D2[min(169, int(k2 * i))] for i in range(170)]
        A.pts(T1, [(x, 4.43, zz) for x, zz in q1] if u < .32 or True else [(0, 0, -9)] * 90)
        A.pts(T2, [(x, 4.42 if abs(x) < 1.06 else 4.53, zz) for x, zz in q2] if k2 > 0 else [(0, 0, -9)] * 170)
        x, zz = (q2[-1] if k2 > 0 else q1[-1])
        CH.location = (x, 4.36, zz)
        bx = max(-2.2, min(2.1, x)) + .30
        bu(T, t, lt, b, bx, 3.85, lerp(2.5, .1, seg(u, .88, .94)), z=max(0, zz - 1.5) * .6, look=(-.2, .1), wide=1.1, brow=.6, tilt=.06 * math.sin(9 * t), arms=(1.2, 1.9 + .15 * math.sin(11 * t)), blink=lt - 1.)
        ts.put(t, 0)
        z.location = (-1.35, 3.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.6 * math.sin(.5 * x), brows=.9, blink=lt - .8)
        dolly(u, (.15, -.35, 1.45), (.0, -1.55, 1.45), (.0, 4.4, 1.40), (.0, 4.4, 1.35), 27, (.04, -.04))
        return {}
    return anim


def s_iron(S, T):
    """A counter of iron: one single small bolt on a velvet cushion; before it a queue with giant magnets, everybody pulls: a tank driver, a plane builder, a cook with a pan; the bolt flies here and there and sticks on Burghi's forehead."""
    P.air("warm45", 1.1)
    hb(STONE(), None, (0, 4., -.05), (5, 3., .05), bevel=0)
    hb(BRICK(), None, (0, 5.9, 1.6), (5, .05, 1.8), bevel=0)
    hb(O.WOOD(1), None, (0, 3.7, .40), (.62, .34, .40), bevel=.03)
    ball(K.pbr("i_vlv", (.32, .045, .015), .95), None, (0, 3.7, .84), (.24, .20, .07))
    im = K.pbr("i_irn", (.24, .25, .20), .3, metal=.9)
    BT = K.empty("blt", (0, 0, 0))
    cyl(im, BT, (0, 0, .05), .062, .04, n=6)
    cyl(im, BT, (0, 0, -.02), .028, .13)
    FK = [Z.folk(k, (0, 0, 0), 0, .88) for k in ("captain", "mason", "lady", "officer")]
    MG = []
    for f in FK:
        E = K.empty("mgn", (0, 0, 0))
        K.tube("mgn", [(.14, 0, .30), (.14, 0, .12)] + [(.14 * math.cos(a), 0, .10 - .14 * math.sin(a)) for a in np.linspace(0, PI, 12)] + [(-.14, 0, .12), (-.14, 0, .30)], .050, S0.TOM(), E)
        for q in (-1, 1):
            cyl(CREAM(), E, (q * .14, 0, .34), .051, .09)
        MG.append(E)
    b, ts = agent()
    z = D0.ziad()
    X_ = [(-1.55, 3.55, .55), (-.95, 4.55, .30), (.95, 4.55, -.30), (1.55, 3.55, -.55)]
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        r_ = [Vector((x * .55, y - .35 * (y > 4), 1.12)) for x, y, _ in X_]
        q = seg(u, .10, .78) * 7
        i = int(q)
        f = q - i
        seq = [Vector((0, 3.7, .97))] + [r_[k] for k in (0, 3, 1, 2, 0, 3)] + [Vector((.06, 2.62, 1.50))]
        p = seq[min(7, i)].lerp(seq[min(7, i + 1)], ease(min(1, 1.8 * f)))
        BT.location = p + Vector((0, 0, .15 * math.sin(PI * min(1, 1.8 * f))))
        BT.rotation_euler = (9 * q, 7 * q, 0) if u < .78 else (PI / 2, 0, 0)
        for k, (fo, E) in enumerate(zip(FK, MG)):
            x, y, ro = X_[k]
            pl = .5 + .5 * math.sin(5 * t + 2 * k)
            fo.R.location, fo.R.rotation_euler = (x + .05 * pl * (1 if x < 0 else -1), y, .02 * pl), (0, 0, ro)
            v = p - Vector((x, y, 1.1))
            fo.pose(t + k, look=(max(-1, min(1, .8 * v.x)), .1), wide=1.2, brow=-.5, yaw=.3 * max(-1, min(1, v.x)), nod=0, tilt=.06 * math.sin(5 * t + k), lean=.10 * pl, talk=.6 * abs(math.sin(8 * t + k)), blink=(t + k) % 3 - 1, a=(.16, -.50, 1.02), b=(-.16, -.50, 1.02), bob=.01)
            s = -1 if x > 0 else 1
            E.location = Vector((x + s * .30, y - .32, .92))
            E.rotation_euler = (0, s * .9 + .1 * math.sin(6 * t + k), 0)
        h = seg(u, .78, .80)
        bu(T, t, lt, b, .08, 2.90, .05, z=-.05, look=(0, lerp(.1, .6, h)), wide=lerp(.9, 1.4, h), brow=.8, tilt=-.10 * math.exp(-8 * max(0, u - .79)) * h, arms=(1.3, 1.3), blink=lt - 1.)
        ts.put(t, 0)
        z.location = (-2.15, 2.9, 0)
        zi(T, t, z, (.42, -.28, 1.15, .2, .6), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.6, brows=.8, blink=lt - .8)
        dolly(u, (.45, -1.25, 1.75), (-.15, -.95, 1.55), (-.10, 3.6, 1.05), (-.05, 3.5, 1.10), 26, (.05, -.05))
        return {}
    return anim


def s_wood(S, T):
    """Boats without iron pass in review: of bread, of cheese, of books, of a mattress; each sinks in its own way; Burghi, a bath hat on, crosses them off a long list; the pencil breaks."""
    P.air("sea45", 1.15)
    sea = Sea()
    BO = []
    bm = K.pbr("i_brd2", (.52, .27, .080), .8, bump=1., bscale=9, col2=(.68, .43, .16), cscale=2)
    cm = K.pbr("i_chs", (.76, .48, .080), .45, coat=.3, bump=.3)
    for i in range(4):
        E = K.empty("bot", (0, 0, 0))
        if i == 0:
            ball(bm, E, (0, 0, .05), (.62, .26, .20))
            for k in range(4):
                ball(K.pbr("i_brk2", (.74, .52, .24), .9), E, (-.36 + .24 * k, 0, .235), (.035, .17, .02), (0, 0, .4))
        elif i == 1:
            K.mesh("chs", [(-.6, 0, -.1), (.5, -.35, -.1), (.5, .35, -.1), (-.6, 0, .28), (.5, -.35, .28), (.5, .35, .28)], [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5), (3, 4, 5), (0, 2, 1)], cm, E)
            for x, y, zz in ((.1, -.23, .1), (.35, -.31, .2), (-.2, -.13, .15), (.25, -.27, .0)):
                ball(K.pbr("i_chd", (.46, .26, .035), .7), E, (x, y, zz), (.06, .02, .05))
        elif i == 2:
            for k in range(5):
                hb((LEATHER(), PETR(), S0.TOM(), MUST(), LEATHER())[k], E, (.03 * (-1) ** k, 0, -.06 + .085 * k), (.50 - .03 * k, .28, .032), (0, 0, .06 * (-1) ** k), .01)
                hb(CREAM(), E, (.03 * (-1) ** k + .012, -.010, -.06 + .085 * k), (.49 - .03 * k, .275, .024), (0, 0, .06 * (-1) ** k), 0)
        else:
            hb(CREAM(), E, (0, 0, .03), (.66, .34, .11), bevel=.08)
            for k in range(5):
                hb(MUST(), E, (-.5 + .25 * k, 0, .035), (.035, .345, .113), bevel=.03)
        cyl(O.WOOD(1), E, (0, 0, .60), .016, .75)
        K.mesh("sal", [(.02, 0, .35), (.02, 0, .97), (.44, .03, .42)], [(0, 1, 2)], (CREAM(), S0.TOM(), MUST(), PETR())[i], E)
        BO.append(E)
    b, ts = agent()
    LS = K.empty("lst", (0, 0, 0))
    hb(CREAM(), LS, (0, 0, 0), (.20, .008, .42), bevel=.003)
    LN = []
    for i in range(4):
        hb(INK(), LS, (-.01, -.010, .28 - .16 * i), (.12, .003, .012), bevel=0)
        LN.append(hb(S0.TOM(), LS, (0, -.014, .28 - .16 * i), (.155, .003, .010), (0, .18, 0), 0))
    hb(O.WOOD(1), None, (-1.15, 2.85, .0), (.62, .50, .06), bevel=.03)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        for i, E in enumerate(BO):
            q = u * 1.25 - .02 - .20 * i
            x = lerp(2.7, -.2, min(1, max(0, q / .55)))
            s = ease(seg(q, .26, .52))
            y = 3.9 - .12 * i
            E.location = (x, y, sea.at(x, y) + .08 - .85 * s) if -.02 < q else (0, 0, -9)
            E.rotation_euler = (.06 * math.sin(2 * t + i) + (.9 * s if i == 2 else 0), .06 * math.sin(1.7 * t + i) + ((.7, -.7, 0, .15)[i]) * s, .15)
            LN[i].scale = (.155 if s > .3 else .0001, .003, .010)
        w = math.sin(9 * t)
        bu(T, t, lt, b, -1.05, 2.85, .45, z=.06, look=(.5 + .3 * math.sin(2 * t), -.1), wide=1.1, brow=1., tilt=.07 * math.sin(2.4 * t), arms=(1.3, 1.95 + .10 * w), blink=lt - 1.)
        ts.put(t, 0)
        LS.location, LS.rotation_euler = (-.42, 2.55, 1.05), (-.15, .03 * w, .15)
        dolly(u, (.35, -1.15, 1.45), (-.15, -1.05, 1.45), (.15, 3.3, .85), (.10, 3.3, .85), 26, (.05, -.05))
        return {}
    return anim
