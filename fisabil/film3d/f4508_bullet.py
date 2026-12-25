"""FILM 45, scene 8: Quebec 1943, the dancing bullet.

Lines: 0 Z and in Canada the great ones met... and a man came in with two cubes! | 1 B an ordinary cube... and a secret cube! | 2 Z he fired a bullet at the first! | 3 B it broke to pieces! and the second? | 4 Z duck, Burghi! | 5 B the bullet bounced back! it is going round us! | 6 Z it went between their legs... like an angry bee! | 7 B and was anybody hit? | 8 Z they say it touched an admiral's trousers!"""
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
SOURCES = [(0, 0, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_enter)), dict(t0=w(1) - .3, f=live(s_cubes)), dict(t0=w(2) - .3, f=live(s_first)), dict(t0=w(3) - .3, f=live(s_dust)),
            dict(t0=w(4) - .3, f=live(s_duck)), dict(t0=w(5) - .3, f=live(s_round)), dict(t0=w(6) - .3, f=live(s_bee)), dict(t0=w(7) - .3, f=live(s_who)),
            dict(t0=w(8) - .3, f=live(s_trousers))]


def _room():
    """A panelled hall of a castle hotel: wood, two tall windows with snowy hills, a round lamp, a carpet."""
    hb(O.WOOD(1), None, (0, 4, -.05), (5, 4, .05), bevel=0)
    cyl(PETR(), None, (0, 4.2, .004), 2.5, .012, n=90)
    ring(MUST(), None, (0, 4.2, .012), 2.3, .02)
    hb(TOBA(), None, (0, 7.2, 1.9), (5, .05, 2.2), bevel=0)
    for i in range(13):
        hb(O.WOOD(0), None, (-3.6 + .6 * i, 7.12, .60), (.24, .03, .50), bevel=.02)
    hb(O.WOOD(1), None, (0, 7.08, 1.16), (5, .06, .035), bevel=.01)
    for x in (-1.75, 1.75):
        hb(K.pbr("i_sky", (.22, .42, .36), .9), None, (x, 7.14, 2.25), (.62, .01, .80), bevel=0)
        r = random.Random(int(x * 4))
        for i in range(4):
            ball(CREAM(), None, (x - .45 + .3 * i, 7.13, 1.50), (.28, .01, .25 + .3 * r.random()))
        for q in (-1, 0, 1):
            hb(O.BRASS(), None, (x + .62 * q, 7.09, 2.25), (.025, .02, .82), bevel=0)
        for z_ in (1.45, 2.25, 3.05):
            hb(O.BRASS(), None, (x, 7.09, z_), (.64, .02, .025), bevel=0)
        for q in (-1, 1):
            n = 24
            xx = np.linspace(0, .42, n)
            K.mesh("cur", np.concatenate([np.stack([x + q * (.55 + xx), 6.98 + .05 * np.sin(45 * xx), 0 * xx + z_], -1) for z_ in np.linspace(.2, 3.3, 5)]), OK.grid(n, 5), S0.TOM(), None)
    ring(O.BRASS(), None, (0, 4.6, 3.1), .7, .03)
    for i in range(10):
        a = i * PI / 5
        ball(glow("i_blb", (1, .72, .34), 1.6), None, (.7 * math.cos(a), 4.6 + .7 * math.sin(a), 3.16), .05)
    l = K.light("POINT", (0, 4.6, 2.8), 120, (1, .78, .45), .4)
    l.visible_glossy = False


def _pistol():
    """An old brass and wood service pistol, more toy than weapon. Muzzle towards -x at (-.24, 0, .07)."""
    E = K.empty("pst", (0, 0, 0))
    hb(O.BRASS(), E, (-.06, 0, .07), (.17, .022, .030), bevel=.012)
    cyl(INK(), E, (-.235, 0, .07), .012, .02, (0, PI / 2, 0))
    hb(O.WOOD(0), E, (.07, 0, -.02), (.035, .024, .085), (0, -.25, 0), .015)
    ring(O.BRASS(), E, (.005, 0, .02), .03, .006, (PI / 2, 0, 0))
    return E


def _bullet(s=1.):
    """A round little bullet with a face of its own: brass, big eyes. Flies towards -y."""
    E = K.empty("bul", (0, 0, 0))
    E.scale = (s,) * 3
    V.lathe("bul", [(0, -.10), (.055, -.10), (.055, .04), (.045, .09), (.02, .125), (0, .13)], O.BRASS(), E, n=40).rotation_euler = (PI / 2, 0, 0)
    ey = Eyes(E, (0, -.105, .03), .34)
    return E, ey


def s_enter(S, T):
    """Medals, moustaches, gold on the shoulders: a dozen important people round a table; the wings of the door fly open: in comes the officer with a tray, on it under a cloth two lumps; Ziad and Burghi are waiters."""
    P.air("warm45", .95)
    _room()
    ks = ("officer", "captain", "officer", "lady", "captain", "expert1", "officer", "captain")
    ff = []
    for i, k in enumerate(ks):
        f = Z.folk(k, (0, 0, 0), 0, .84)
        for j in range(3):
            cyl((O.BRASS(), S0.TOM(), MUST())[j % 3], f.R, (.09 + .05 * j, -.245, 1.02), .022, .01, (PI / 2, 0, 0))
        ff.append(f)
    m = Z.folk("officer", (0, 0, 0), 0, .92)
    TY = K.empty("try", (0, 0, 0))
    cyl(K.pbr("i_slv", (.62, .60, .46), .18, metal=.9), TY, (0, 0, 0), .40, .02, n=70)
    for q, w_ in ((-1, False), (1, True)):
        block(TY, (q * .18, 0, .15), (.12, .12, .13), w_)
    z = D0.ziad()
    keylight(1.1, (0, 3., 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .80))
        y = lerp(6.4, 3.65, k)
        st = math.sin(9 * t) * (k < 1)
        m.R.location, m.R.rotation_euler = (.05, y, .03 * abs(st)), (0, 0, 0)
        m.pose(t, look=(0, .1), wide=1.1, brow=.6, yaw=0, nod=0, tilt=.04 * st, lean=0, talk=0, blink=lt - 1.4, a=(.26, -.42, 1.02), b=(-.26, -.42, 1.02), bob=.01)
        TY.location, TY.rotation_euler = (.05, y - .55, .96 + .03 * abs(st)), (0, .03 * st, 0)
        for i, f in enumerate(ff):
            q = -1 if i % 2 else 1
            yy = 3.4 + .85 * (i // 2)
            x = q * (1.30 + .07 * (i // 2))
            a = math.atan2(.05 - x, -(y - yy)) if False else 0
            d = Vector((.05 - x, y - yy, 0))
            yaw = max(-1.1, min(1.1, math.atan2(d.x, -d.y)))
            f.R.location, f.R.rotation_euler = (x, yy, 0), (0, 0, -q * .55)
            f.pose(t, look=(max(-.8, min(.8, .8 * yaw)), 0), wide=1. + .2 * k, brow=.4 + .4 * (i % 2), yaw=.5 * yaw + q * .3, nod=0, tilt=.03 * math.sin(2 * t + i), lean=0, talk=.4 * (i % 3 == 0) * abs(math.sin(9 * t + i)) * (1 - k), blink=lt - .7 - .23 * i, a=(.22, -.32, 1.0 + .03 * math.sin(3 * t + i)), b=(-.24, -.28, .92), bob=.01)
        z.location = (-.72, 2.65, 0)
        zi(T, t, z, (.42, -.12, 1.28, .3, .8), (-.30, -.19, .98, 1.05, .35), 1, yaw=.75, brows=.8, blink=lt - .8)
        dolly(u, (-.65, -1.85, 1.65), (.25, -1.05, 1.50), (.0, 4.4, 1.18), (.02, 3.8, 1.12), 26, (-.05, .04))
        return {}
    return anim


def s_cubes(S, T):
    """Close: the two cubes on the silver: the ordinary one combs himself, all smiles; the secret one has hat and collar and looks to both sides; Burghi between them with the lid of the tray, whispering."""
    P.air("warm45", 1.15)
    _room()
    hb(O.WOOD(0), None, (0, 3.3, .78), (1.3, .55, .04), bevel=.02)
    cyl(K.pbr("i_slv", (.62, .60, .46), .18, metal=.9), None, (0, 3.15, .835), .78, .025, n=80)
    A1, A2 = K.empty("cu1", (-.36, 3.10, 1.06)), K.empty("cu2", (.36, 3.10, 1.06))
    block(A1, (0, 0, 0), (.20, .18, .20))
    block(A2, (0, 0, 0), (.20, .18, .20), True)
    e1, e2 = Eyes(A1, (0, -.20, .05), .9), Eyes(A2, (0, -.20, .05), .9)
    MO = K.tube("bmo", [(0, 0, 0)] * 7, .012, INK(), A1)
    hat(A2, (0, .02, .19), .72)
    CO = K.empty("cmb", (0, 0, 0), A1)
    hb(S0.TOM(), CO, (0, 0, 0), (.10, .012, .018), bevel=.005)
    for i in range(9):
        hb(S0.TOM(), CO, (-.09 + .0225 * i, 0, -.03), (.005, .008, .025), bevel=0)
    b, ts = agent()
    CV = K.empty("cov", (0, 0, 0))
    V.lathe("cov", [(.44, 0), (.45, .02), (.38, .24), (.20, .38), (0, .42)], K.pbr("i_slv", (.62, .60, .46), .18, metal=.9), CV, n=70)
    ball(O.BRASS(), CV, (0, 0, .46), .05)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .50, .60))
        w = math.sin(6 * t)
        e1.put(look=(.2 * w, .4), wide=1., blink=lt - 1.5, brow=.7)
        A.pts(MO, [(.09 * q, -.196, -.07 - .035 * (1 - q * q)) for q in np.linspace(-1, 1, 7)])
        CO.location, CO.rotation_euler = (.05 * w, -.10, .235), (0, .15 * w, 0)
        s = math.sin(4.2 * t)
        A2.rotation_euler = (0, 0, .45 * s * k)
        A2.location = (.36, 3.10, 1.06 + .02 * k * abs(math.sin(8 * t)))
        e2.put(look=(.8 * s, 0), wide=.62, blink=lt - 2.4, brow=-.3)
        bu(T, t, lt, b, 0, 4.0, .0, z=.08, look=(lerp(-.6, .6, k), -.35), wide=lerp(1.0, 1.35, k), brow=.7, tilt=lerp(-.12, .14, k), arms=(1.6, 2.3), blink=lt - 1.)
        ts.put(t, 0)
        CV.location, CV.rotation_euler = (-.62, 3.72, 1.62), (0, -.35 + .05 * w, 0)
        dolly(u, (-.45, -.25, 1.45), (.35, -.35, 1.42), (-.10, 3.4, 1.20), (.12, 3.4, 1.20), 28, (-.04, .04))
        return {}
    return anim


def _slow(o, m=None):
    return o


def s_first(S, T):
    """Slow time: the bullet with a face leaves the barrel in a smoke ring, whistling, legs stretched; the ordinary cube sees it, smiles, the smile gets smaller, sweat; one hair before the ice the picture stops."""
    P.air("warm45", 1.05)
    hb(TOBA(), None, (0, 7.0, 1.7), (6, .05, 2.4), bevel=0)
    hb(O.WOOD(0), None, (0, 3.6, .78), (2.4, .45, .04), bevel=.02)
    PS = _pistol()
    PS.scale = (2.2,) * 3
    PS.location = (1.42, 3.4, 1.0)
    CU = K.empty("cu1", (-.78, 3.45, 1.12))
    block(CU, (0, 0, 0), (.28, .26, .28))
    ey = Eyes(CU, (.03, -.285, .07), 1.2)
    MO = K.tube("bmo", [(0, 0, 0)] * 7, .016, INK(), CU)
    B_, be = _bullet(1.35)
    RG = [ring(K.pbr("i_smk", (.62, .56, .42), 1., alpha=.55), None, (0, 0, -9), .10, .028, (0, PI / 2, 0)) for _ in range(4)]
    SW = [ball(ICE(.8), CU, (0, 0, -9), (.018, .015, .03)) for _ in range(4)]
    TR = [K.tube("trl", [(0, 0, 0)] * 6, .006, CREAM(), None, [1, 1, .8, .6, .4, .1]) for _ in range(5)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .96))
        x = lerp(.86, -.36, k)
        zz = 1.17 + .03 * math.sin(9 * k)
        B_.location, B_.rotation_euler = (x, 3.38, zz), (.05 * math.sin(20 * t), 0, -PI / 2 + .62)
        be.put(look=(-.2, 0), wide=1.2, brow=-.7, blink=9)
        for i, o in enumerate(RG):
            q = seg(u, .05 + .06 * i, 1)
            o.location = (.80 - .22 * i - .10 * q, 3.4, 1.15 + .05 * q) if q > 0 else (0, 0, -9)
            o.scale = (.5 + 1.6 * q, .5 + 1.6 * q, 1)
        for i, o in enumerate(TR):
            a = i * 1.26
            y, h = 3.38 + .10 * math.cos(a), zz + .10 * math.sin(a)
            A.pts(o, [(x + .16 + .07 * j * (1 + .3 * math.sin(7 * t + i)), y, h) for j in range(6)])
        s = 1 - 2 * ease(seg(u, .35, .75))
        ey.put(look=(.8, .05), wide=lerp(.9, 1.6, seg(u, .3, .8)), brow=lerp(.4, 1.3, seg(u, .3, .8)), blink=lt - .5 if u < .4 else 9)
        A.pts(MO, [(.03 + .13 * q, -.275, -.11 - .06 * s * (1 - q * q)) for q in np.linspace(-1, 1, 7)])
        for i, o in enumerate(SW):
            f = (.8 * t + i / 4) % 1
            o.location = ((-.22, .24, -.16, .20)[i], -.285, .24 - .45 * f) if u > .45 else (0, 0, -9)
        CU.location.x = -.78 + .006 * math.sin(50 * t) * (u > .5)
        PS.rotation_euler = (0, .20 * math.exp(-6 * u), 0)
        dolly(u, (.75, -.55, 1.45), (-.35, -.05, 1.32), (.35, 3.4, 1.12), (-.48, 3.4, 1.14), 27, (.06, -.05))
        return {}
    return anim


def s_dust(S, T):
    """Paff: glittering hail over the medals; a general has an ice splinter as a monocle, a lady one in her tea; Burghi with an umbrella; all heads turn slowly to the second cube, who lifts his hat."""
    P.air("warm45", .95)
    _room()
    hb(O.WOOD(0), None, (0, 3.5, .78), (1.3, .45, .04), bevel=.02)
    D_ = Shards(150, WICE(), (.015, .06), 3)
    C2 = K.empty("cu2", (.62, 3.35, 1.02))
    block(C2, (0, 0, 0), (.20, .18, .20), True)
    e2 = Eyes(C2, (0, -.20, .05), .9)
    h2 = hat(None, (0, 0, 0), .72)
    ks = ("officer", "captain", "lady", "officer")
    ff = [Z.folk(k, (0, 0, 0), 0, .86) for k in ks]
    for f in ff:
        for j in range(3):
            cyl((O.BRASS(), S0.TOM(), MUST())[j % 3], f.R, (.09 + .05 * j, -.245, 1.02), .022, .01, (PI / 2, 0, 0))
    MC = cyl(ICE(.7), ff[1].H, (.088, -.27, .055), .085, .02, (PI / 2, 0, 0), n=7)
    b, ts = agent(hat_=False)
    UM = K.empty("umb", (0, 0, 0))
    V.lathe("umb", [(.62, 0), (.50, .16), (.28, .27), (0, .32)], MUST(), UM, n=10).modifiers.new("s", "SOLIDIFY").thickness = .008
    cyl(O.WOOD(1), UM, (0, 0, -.20), .014, .95)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        d = lt + .05
        D_.put(d, (-.45, 3.4, 1.15), 1.05, .83 if False else .03)
        k = ease(seg(u, .50, .66))
        for i, f in enumerate(ff):
            x = (-1.55, -.62, .45, 1.50)[i]
            f.R.location, f.R.rotation_euler = (x, 4.75, .02), (0, 0, 0)
            du = .16 * math.exp(-3 * d)
            y = math.atan2(.62 - x, 1.4) * k
            f.pose(t, look=(.7 * y, -.2 * k), wide=1.4, brow=1., yaw=.7 * y, nod=.05, tilt=0, lean=-du, talk=0, blink=lt - .9 - .3 * i, a=(.28, -.30, lerp(1.55, .98, k)), b=(-.28, -.30, lerp(1.55, .95, k)), bob=.005)
        bu(T, t, lt, b, -1.05, 2.95, .75, look=(.7 * k, .2 * (1 - k)), wide=1.3, brow=1., tilt=.05, arms=(1.0, 2.2), blink=lt - 1.2)
        ts.put(t, .4)
        UM.location, UM.rotation_euler = (-.86, 2.85, 1.88), (0, -.22 + .05 * math.sin(3 * t), .2)
        l = ease(seg(u, .72, .84))
        e2.put(look=(-.5, .1), wide=.75, blink=lt - 1.9, brow=.2 + .5 * l)
        h2.location, h2.rotation_euler = (.62 + .12 * l, 3.36, 1.215 + .22 * l), (-.16, .5 * l, 0)
        dolly(u, (-.55, -1.25, 1.55), (.35, -.95, 1.42), (-.15, 4.0, 1.18), (.15, 4.0, 1.14), 26, (-.05, .05))
        return {}
    return anim


def s_duck(S, T):
    """The officer aims again; Ziad sees the wall, the lamp, the door... and pulls Burghi's head down on its spring with both hands: boing; behind them all the great ones vanish under the table, one hat stays in the air."""
    P.air("warm45", 1.0)
    _room()
    ff = [Z.folk(k, (0, 0, 0), 0, .84) for k in ("officer", "captain", "lady", "officer", "captain")]
    hb(O.WOOD(0), None, (0, 5.0, .86), (2.2, .55, .04), bevel=.02)
    hb(S0.TOM(), None, (0, 4.50, .45), (2.2, .02, .44), bevel=0)
    CP = K.empty("cap", (0, 0, 0))
    V.lathe("cap", [(.23, 0), (.25, .10), (.30, .16), (.27, .20), (0, .21)], PETR(), CP, n=50)
    ring(O.BRASS(), CP, (0, 0, .04), .238, .012)
    b, ts = agent()
    z = D0.ziad()
    H_ = bpy.data.objects["b_head"]
    h0 = H_.location.copy()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, f in enumerate(ff):
            d = ease(seg(u, .14 + .06 * i, .36 + .06 * i))
            f.R.location, f.R.rotation_euler = (-1.7 + .85 * i, 5.6, -1.75 * d + .15 * math.sin(PI * d)), (0, 0, 0)
            f.pose(t, look=(0, -.2), wide=1.4, brow=1., yaw=0, nod=0, tilt=0, lean=0, talk=0, blink=9, a=(.32, -.2, 1.6), b=(-.32, -.2, 1.6), bob=0)
        q = max(0, u - .32) * lt / max(u, 1e-6)
        CP.location = (0, 5.5, min(1.72, max(.93, 1.72 + .75 * q - 1.3 * q * q)))
        CP.rotation_euler = (.3 * math.sin(5 * q), .2 * math.sin(4 * q), 0)
        k = ease(seg(u, .22, .36))
        bo = .05 * math.sin(26 * (lt)) * math.exp(-4 * max(0, u - .36)) * (u > .36)
        bu(T, t, lt, b, .52, 3.1, -.15, look=(-.5 * (1 - k), .8 * k), wide=lerp(1., 1.55, k), brow=lerp(.3, 1.1, k), tilt=.03 * math.sin(3 * t), arms=(1.2, 1.2), blink=lt - .6 if u < .2 else 9)
        H_.location.z = H_.location.z - .30 * k + bo
        ts.put(t, .8 * k)
        z.location = (-.28, 3.32, -.10 * k)
        hz = lerp(1.62, 1.36, k) + bo
        zi(T, t, z, (.62, -.24, hz, .4, .7), (.28, -.42, hz - .02, .2, .7), 1, yaw=.45, pitch=.12 * k, lean=.12 * k, brows=1., blink=9)
        dolly(u, (.45, -.95, 1.45), (-.15, -.75, 1.25), (.05, 3.8, 1.18), (.12, 3.8, 1.02), 27, (.05, -.05))
        return {}
    return anim


def s_round(S, T):
    """Ping! off the secret cube, ping off the lamp, ping off a helmet of an old armour, ping off a tray: the bullet with eyes draws a golden line through the hall; Burghi in the middle turns his head after it, faster, till it spins."""
    P.air("warm45", .95)
    _room()
    hb(O.WOOD(0), None, (.9, 3.4, .78), (.40, .34, .04), bevel=.02)
    cyl(O.WOOD(0), None, (.9, 3.4, .38), .05, .76)
    C2 = K.empty("cu2", (.9, 3.35, 1.02))
    block(C2, (0, 0, 0), (.20, .18, .20), True)
    e2 = Eyes(C2, (0, -.20, .05), .9)
    hat(C2, (0, .02, .19), .72)
    AR = K.empty("arm", (-1.35, 5.2, 0))
    ir = K.pbr("i_slv", (.62, .60, .46), .18, metal=.9)
    V.lathe("arm", [(.20, 0), (.16, .5), (.22, .75), (.32, 1.15), (.30, 1.35), (.12, 1.42), (.18, 1.50), (.20, 1.66), (.12, 1.80), (0, 1.84)], ir, AR, n=50)
    hb(INK(), AR, (0, -.19, 1.64), (.11, .02, .018), bevel=0)
    B_, be = _bullet(1.0)
    m = 90
    LN = K.tube("gld", [(0, 0, 0)] * m, .011, glow("i_gld", (1, .62, .16), 1.1), None, [float(f) for f in np.linspace(1.4, .05, m)])
    PT = [Vector(p) for p in ((2.6, 2.4, 1.2), (.80, 3.2, 1.08), (-.2, 4.6, 2.95), (-1.30, 5.0, 1.72), (-1.9, 3.4, 1.0), (.0, 2.5, .55), (1.9, 3.8, 1.5), (.62, 4.9, 2.6), (-1.0, 3.0, 1.9), (-1.30, 5.0, 1.30), (1.3, 5.2, .9), (.4, 2.5, 1.75), (-1.8, 4.2, 1.2), (1.6, 3.0, .7), (.0, 4.8, 2.9))]
    L = [0.]
    for a, b_ in zip(PT, PT[1:]):
        L.append(L[-1] + (b_ - a).length)
    SP = [ring(MUST(), None, (0, 0, -9), 1., .06) for _ in PT]
    b, ts = agent()
    H_ = bpy.data.objects["b_head"]
    keylight(1.1, (0, 3., 1.3))

    def at(s):
        s = max(0, min(L[-1] - 1e-3, s))
        i = int(np.searchsorted(L, s, side="right")) - 1
        return PT[i].lerp(PT[i + 1], (s - L[i]) / (L[i + 1] - L[i])), (PT[i + 1] - PT[i]).normalized()

    def anim(t, lt, u):
        s = L[-1] * u
        p, d = at(s)
        B_.location, B_.rotation_euler = p, (0, 0, math.atan2(d.x, -d.y))
        be.put(look=(.5 * math.sin(9 * t), 0), wide=1.3, brow=.6, blink=9)
        A.pts(LN, [at(s - .045 * i)[0] for i in range(m)])
        for o, q, l0 in zip(SP, PT, L):
            f = (s - l0) / 2.2
            o.location = q if 0 < f < 1 and l0 > 0 else (0, 0, -9)
            o.scale = (.02 + .22 * f,) * 3 if f > 0 else (.001,) * 3
        c = Vector((-.10, 3.35, 1.25))
        v = p - c
        an = math.atan2(v.x, -v.y)
        bu(T, t, lt, b, -.10, 3.35, 0, look=(.5 * math.sin(an), .5 * v.z), wide=1.5, brow=1., tilt=.08 * math.sin(7 * t), arms=(2.0 + .3 * math.sin(9 * t), 2.0 - .3 * math.sin(9 * t)), blink=9)
        H_.rotation_euler.z = an if u < .55 else an + 0
        ts.put(t, min(1, 2 * u))
        e2.put(look=(max(-.8, min(.8, p.x - .9)), .3), wide=.9, blink=lt - 1.7, brow=.4)
        dolly(u, (.55, -1.25, 1.65), (-.45, -1.35, 1.55), (.0, 3.9, 1.32), (.0, 3.9, 1.30), 25, (.06, -.06))
        return {}
    return anim


def s_bee(S, T):
    """At the height of the ankles: a forest of important trouser legs and polished shoes hops up one after the other as the bullet, now with bee stripes and wings, buzzes through between them in a slalom."""
    P.air("warm45", 1.05)
    hb(O.WOOD(1), None, (0, 6, -.05), (5, 6, .05), bevel=0)
    hb(TOBA(), None, (0, 11.5, 1.7), (6, .05, 2.4), bevel=0)
    r = random.Random(6)
    LG = []
    cm = (PETR(), K.pbr("i_tr1", (.16, .13, .06), .9), INK(), K.pbr("i_tr2", (.09, .13, .06), .9))
    for i in range(9):
        q = 1 if i % 2 else -1
        E = K.empty("leg", (q * (.42 + .10 * r.random()), 2.6 + .82 * i, 0))
        E.rotation_euler = (0, 0, r.uniform(-.3, .3) + q * .3)
        m = cm[i % 4]
        for g in (-1, 1):
            K.tube("leg", [(g * .16, 0, 3.), (g * .15, 0, 1.2), (g * .155, 0, .14)], .115, m, E, [1.3, 1.05, .95])
            ball(INK(), E, (g * .155, -.09, .075), (.085, .19, .072))
            ball(INK(), E, (g * .155, .05, .07), (.075, .10, .07))
            if i % 3 == 0:
                K.tube("stp", [(g * .275, -.01, 3), (g * .265, -.01, 1.2), (g * .262, -.01, .2)], .012, MUST(), E)
        LG.append((E, q))
    B_, be = _bullet(1.55)
    for j in range(3):
        ring(INK(), B_, (0, .055 - .045 * j, 0), .054, .012, (PI / 2, 0, 0))
    WG = [ball(K.pbr("i_wng", (.80, .86, .66), .1, coat=1., alpha=.45), B_, (0, 0, 0), (.09, .05, .008)) for _ in (0, 1)]
    n = 50
    TR = K.tube("dsh", [(0, 0, 0)] * n, .008, glow("i_gld", (1, .62, .16), 1.), None, [float(f) for f in np.linspace(1.4, .05, n)])
    keylight(1.1, (0, 4., .9))

    def pos(y):
        return Vector((.62 * math.sin(PI * (y - 2.6) / .82 + PI / 2) * -1 * .55, y, .42 + .12 * math.sin(3.1 * y)))

    def anim(t, lt, u):
        y = lerp(10.2, 1.5, u ** 1.1)
        p, p2 = pos(y), pos(y - .05)
        d = p2 - p
        B_.location, B_.rotation_euler = p, (0, .5 * math.sin(4 * y), math.atan2(d.x, -d.y))
        be.put(look=(0, 0), wide=1.0, brow=-1., blink=9)
        for q, o in zip((-1, 1), WG):
            o.location, o.rotation_euler = (q * .10, .03, .07), (0, -q * (.3 + .7 * math.sin(60 * t)), 0)
        A.pts(TR, [pos(min(10.5, y + .05 * i)) for i in range(n)])
        for E, q in LG:
            f = max(0, 1 - abs(E.location.y - y - .1) / .85)
            E.location.z = .34 * math.sin(PI / 2 * f)
            E.rotation_euler.x = .10 * f
        dolly(u, (.10, -.75, .55), (-.10, -.95, .72), (0, 5, .55), (0, 4, .58), 26, (.10, -.10))
        return {}
    return anim


def s_who(S, T):
    """Quiet; smoke; from under the table come eyes, one pair after another; Burghi counts them with his claw, feels himself all over, pulls a feather out of his collar; the bullet lies on a plate, hiccups."""
    P.air("warm45", .95)
    _room()
    hb(O.WOOD(0), None, (.2, 4.4, .86), (1.7, .55, .04), bevel=.02)
    for x in (-1.3, 1.7):
        cyl(O.WOOD(0), None, (x, 4.4, .42), .06, .84)
    ff = [Z.folk(k, (0, 0, 0), 0, .84) for k in ("officer", "captain", "lady", "officer")]
    b, ts = agent(hat_=False)
    H_ = bpy.data.objects["b_head"]
    HT = hat(H_)
    HL = [cyl(INK(), HT, (0, q * .285, .14), .035, .02, (PI / 2, 0, 0)) for q in (-1, 1)]
    PL = V.lathe("plt", [(0, 0), (.13, .005), (.20, .03)], CREAM(), None, n=50)
    PL.location = (.95, 4.05, .905)
    B_, be = _bullet(1.1)
    SM = Puffs(16, (.52, .48, .36), .25)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        SM.put(t, (.2, 3.9, 1.), (.1, 0, .4), .13)
        for i, f in enumerate(ff):
            k = ease(seg(u, .10 + .12 * i, .24 + .12 * i))
            f.R.location, f.R.rotation_euler = (-.75 + .62 * i, 5.25, lerp(-1.4, -.42, k)), (0, 0, 0)
            f.pose(t, look=(.5 * math.sin(3 * t + i), -.1), wide=1.4, brow=1., yaw=.2 * math.sin(3 * t + i), nod=0, tilt=0, lean=0, talk=0, blink=lt - .9 - .3 * i, a=(.22, -.34, 1.42), b=(-.22, -.34, 1.42), bob=.0)
        c = .16 * math.sin(7 * t) * (u < .7)
        q = ease(seg(u, .70, .80))
        bu(T, t, lt, b, -.95, 3.0, lerp(.75, .1, q), look=(lerp(.7, 0, q), lerp(-.1, .9, q)), wide=1.3, brow=.9, tilt=.05 * math.sin(2 * t), nod=0, arms=(1.2, lerp(1.75 + c, 2.7, q)), blink=lt - 1.)
        ts.put(t, 1)
        h = max(0, math.sin(5 * t)) ** 6
        B_.location, B_.rotation_euler = (.95, 4.0, 1.0 + .10 * h), (.3, .3, .3 + 2 * t * 0)
        be.put(look=(.4 * math.cos(6 * t), .4 * math.sin(6 * t)), wide=1.2, brow=.8, blink=9)
        dolly(u, (.45, -.95, 1.35), (-.35, -.85, 1.40), (.15, 4.2, 1.05), (-.10, 4.0, 1.12), 27, (.05, -.04))
        return {}
    return anim


def s_trousers(S, T):
    """The admiral, chest like a barrel, salutes; a draught; he feels behind him; on his trousers a round hole through which a coral dotted cloth shows; he sits down on a cushion at once; Ziad bites his lip, Burghi salutes the hole."""
    P.air("warm45", 1.0)
    _room()
    AD = Z.folk("captain", (0, 0, 0), 0, 1.02)
    for j in range(8):
        cyl((O.BRASS(), S0.TOM(), MUST())[j % 3], AD.R, (.07 + .05 * (j % 4), -.255 + .004 * (j % 4), 1.06 - .06 * (j // 4)), .022, .01, (PI / 2, 0, 0))
    for q in (-1, 1):
        ball(O.BRASS(), AD.R, (q * .30, 0, 1.24), (.10, .09, .03))
    PC = K.empty("pch", (.17, -.215, .42), AD.R)                                          # at the knee, on the front: nothing to be ashamed of
    cyl(INK(), PC, (0, 0, 0), .075, .012, (PI / 2, 0, 0), n=11)
    cyl(S0.TOM(), PC, (0, -.006, 0), .060, .012, (PI / 2, 0, 0), n=30)
    for a in range(5):
        cyl(CREAM(), PC, (.034 * math.cos(1.257 * a), -.013, .034 * math.sin(1.257 * a)), .011, .006, (PI / 2, 0, 0), n=16)
    SM = Puffs(8, (.52, .48, .36), .10)
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .17, .02, (PI / 2, 0, 0))
    cyl(O.WOOD(1), MG, (0, 0, -.30), .02, .26)
    b, ts = agent()
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .40, .52))
        AD.R.location, AD.R.rotation_euler = (.25, 4.05, 0), (0, 0, -.05)
        AD.pose(t, look=(0, lerp(.2, -.9, k)), wide=lerp(.9, 1.5, k), brow=lerp(-.4, 1.1, k), yaw=lerp(0, .15, k), nod=lerp(-.08, .30, k), tilt=0, lean=.08 * k, talk=0, blink=lt - 1.2, a=(lerp(.24, .30, k), lerp(-.20, -.34, k), lerp(1.58, .86, k)), b=(-.30, -.24, .88), bob=.01)
        SM.put(t, tuple(AD.R.matrix_world @ Vector((.17, -.24, .45))) if False else (.44, 3.80, .45), (.05, -.05, .3), .05)
        bu(T, t, lt, b, .98, 3.05, -.75, look=(-.7, lerp(0, -.6, k)), wide=1.1 + .3 * k, brow=.8, tilt=.06, nod=.14 * k, arms=(lerp(2.4, 1.0, k), 1.5), blink=lt - 1.)
        ts.put(t, 0)
        MG.location, MG.rotation_euler = (lerp(.62, .52, k), 2.72, lerp(1.25, .72, k)), (0, -.5, 0)
        z.location = (-.95, 3.2, 0)
        s = .02 * math.sin(30 * t) * k
        zi(T, t, z, (.16, -.34, lerp(1.0, 1.40, k), .1, .3), (-.26, -.26, 1.0 + s, -.1, .1), 1, yaw=.55, pitch=.10 * k + s, brows=1., blink=lt - .7 if u < .5 else (u - .7) * 5)
        dolly(u, (-.35, -1.05, 1.45), (.15, -.95, 1.15), (.10, 3.8, 1.18), (.15, 3.8, .95), 27, (-.04, .04))
        return {}
    return anim
