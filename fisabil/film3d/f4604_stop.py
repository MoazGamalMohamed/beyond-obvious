"""FILM 46, scene 4: the stop button.

Lines: 0 B Ziad... why does the water vanish? | 1 Z the forest has dried up! watch Dabdoub now! | 2 B he pulls in his legs... and his head! he became a barrel! | 3 Z he lost most of his water... and everything in him stopped! | 4 B no pulse! no movement! the star died before the show! | 5 Z he is not asleep... and not dead! he is stopped! | 6 B like a film in which they pressed the stop button! | 7 Z and the play button... is one drop of water! | 8 B he walks again! I want great applause!"""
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
SOURCES = [(2, 2, "Discover"), (3, 3, "Discover")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_vanish)), dict(t0=w(1) - .3, f=live(s_dry)), dict(t0=w(2) - .3, f=live(s_barrel)), dict(t0=w(3) - .3, f=live(s_stop)),
            dict(t0=w(4) - .3, f=live(s_pulse)), dict(t0=w(5) - .3, f=live(s_neither)), dict(t0=w(6) - .3, f=live(s_film)), dict(t0=w(7) - .3, f=live(s_drop)),
            dict(t0=w(8) - .3, f=live(s_walks))]


def _dry(seed=1, n=22, k=1.15, look="dry46"):
    P.air(look, k)
    ground((.40, .25, .085), (.30, .17, .05))
    return moss(n, seed, dry=True)


def _dust(n=40, seed=3):
    r = random.Random(seed)
    m = K.pbr("o_dst", (.62, .44, .18), .9)
    return [(ball(m, None, (0, 0, -9), r.uniform(.006, .020)), r.uniform(-3, 3), r.uniform(2.4, 6), r.uniform(.1, 2.6), r.uniform(.5, 1.4)) for _ in range(n)]


def _blow(DS, t):
    for i, (o, x, y, z, v) in enumerate(DS):
        o.location = ((x + v * t + 3.2) % 6.4 - 3.2, y, z + .10 * math.sin(2 * t + i))


def s_vanish(S, T):
    """Burghi lies in a drop of water as in a bath, with a duck and a cap; the drop shrinks under him, smaller, gone; he sits on the bare ground with the duck on his head."""
    M_ = _dry(1, 22, 1.2, "moss46")
    b = master()
    BA = ball(DROP(), None, (0, 0, -9), 1.)
    DU = K.empty("dck", (0, 0, 0))
    ball(MUST(), DU, (0, 0, 0), (.13, .10, .085))
    ball(MUST(), DU, (-.08, 0, .12), .070)
    K.prim("cone", "dck", S0.TOM(), DU, loc=(-.165, 0, .11), rot=(0, -PI / 2, 0), radius1=.03, radius2=.012, depth=.06, vertices=14)
    for q in (-1, 1):
        ball(INK(), DU, (-.125, q * .045, .145), .012)
    VP = Puffs(14, (.86, .80, .60), .28)
    keylight(1.2, (0, 2.9, 1.2))

    def anim(t, lt, u):
        for i, E in enumerate(M_):
            E.rotation_euler.x = .03 * math.sin(t + i)
        k = ease(seg(u, .12, .72))
        r = lerp(1.12, .001, k)
        BA.location, BA.scale = (0, 3.7, .45 * r + .02), (r * 1.15, r, .62 * r + .02 * math.sin(4 * t) * (1 - k))
        VP.put(.6 * t, (.55, 4.5, lerp(.9, .3, k)), (.1, 0, 1.2), .30 if u < .76 else 0.)
        q = ease(seg(u, .72, .80))
        bu(T, t, lt, b, .0, 3.7, .10, z=lerp(.36, .0, k), look=(.5 * math.sin(2 * t) * (1 - k), lerp(.1, -.8, seg(u, .2, .5)) if u < .78 else 0), wide=lerp(.75, 1.5, k), brow=lerp(.2, 1.1, k), tilt=lerp(.16 * math.sin(1.4 * t), 0, k), arms=(lerp(2.3, 1.2, q) + .1 * math.sin(3 * t), lerp(2.3, 1.2, q)), blink=lt - .7)
        DU.location = Vector((.70, 3.0, .62 * 1.1)).lerp(Vector((.62, 2.95, .10)), k) + Vector((.03 * math.sin(2 * t), 0, .02 * math.sin(5 * t) * (1 - k)))
        DU.rotation_euler = (0, .10 * math.sin(2.6 * t) * (1 - k) + 1.45 * q, .3)
        dolly(u, (.45, .10, 1.25), (-.10, .45, 1.05), (.05, 3.7, .95), (.05, 3.7, .80), 28, (.04, -.03))
        return {}
    return anim


def s_dry(S, T):
    """The same green forest turns brown in front of the eyes, leaves curl, the ground cracks open between Ziad's shoes; Dabdoub crawls slower, slower, over the crack."""
    P.air("dry46", 1.2)
    ground((.40, .25, .085), (.30, .17, .05))
    M1 = moss(18, 5)
    M2 = moss(18, 5, dry=True)
    s1, s2 = [Vector(E.scale) for E in M1], [Vector(E.scale) for E in M2]
    r = random.Random(4)
    CK = []
    for i in range(7):
        x, y = r.uniform(-1.6, 1.6), r.uniform(2.8, 4.4)
        p, a = [], r.uniform(0, 6)
        for j in range(9):
            p.append((x, y, .004))
            a += r.uniform(-.7, .7)
            x, y = x + .16 * math.cos(a), y + .12 * math.sin(a)
        CK.append((K.tube("crk", p, .020, K.pbr("o_crk", (.045, .022, .008), 1.), None, [.2, .8, 1.2, 1, 1.3, .9, 1, .6, .2]), i / 8))
    d = Dab()
    z = C0.ziad()
    DS = _dust()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        _blow(DS, t)
        for i, (E, F) in enumerate(zip(M1, M2)):
            k = ease(seg(u, .05 + .02 * i, .25 + .02 * i))
            E.scale = s1[i] * max(.001, 1 - k)
            F.scale = s2[i] * max(.001, k)
            F.rotation_euler.y = .10 * k * math.sin(i) + .02 * math.sin(3 * t + i)
        for o, f in CK:
            o.location.z = lerp(-.08, .004, seg(u, .10 + .4 * f, .16 + .4 * f))
        sp = 1 - ease(seg(u, .2, .9))
        d.put(t * (.35 + .65 * sp), (lerp(1.55, .55, 1 - (1 - u) ** 2), 3.25, .02), -.95, walk=.25 + .75 * sp, look=(-.4, -.2), wide=lerp(1.1, .7, u), brow=.9, blink=lt - .9, s=.95, nod=.10 * u)
        z.location = (-.95, 3.55, 0)
        zi(T, t, z, (.48, -.26, 1.08, .1, .8), (-.30, -.19, .98, 1.05, .35), 1, yaw=.5, pitch=.10, brows=.8, blink=lt - 1.1)
        dolly(u, (-.35, .15, 1.45), (.25, .35, 1.05), (-.10, 3.7, 1.05), (.05, 3.6, .80), 28, (-.04, .04))
        return {}
    return anim


def s_barrel(S, T):
    """Close: he folds in pair after pair of legs, then the head like a drawer; a wrinkled little barrel rolls a quarter turn, stops against Burghi's wheel; Burghi knocks: tok tok."""
    M_ = _dry(6, 18)
    b = master()
    d = Dab()
    DS = _dust(26, 6)
    keylight(1.25, (0, 2.8, 1.2))

    def anim(t, lt, u):
        _blow(DS, t)
        k = ease(seg(u, .14, .62))
        q = ease(seg(u, .66, .78))
        w = .10 * math.sin(20 * lt) * math.exp(-6 * max(0, u - .78)) * (u > .78)
        d.put(t * (1 - k), (lerp(.55, .30, q), 3.0, .02), 0, tun=k, look=(-.1, 0), wide=1., brow=.8, blink=9., s=1.25, rot=(0, -1.1 * q + w, -.75), turn=.0)
        bu(T, t, lt, b, -.72, 3.35, .50, look=(.7, -.55), wide=lerp(1.1, 1.55, k), brow=1., tilt=.14 * k, nod=.10, arms=(1.4, lerp(2.2, 1.2, ease(seg(u, .78, .84))) + .15 * math.sin(22 * t) * (u > .84)), blink=lt - .8)
        dolly(u, (.55, .75, 1.20), (.10, .95, .95), (.05, 3.3, 1.0), (-.10, 3.3, .95), 27, (.04, -.05))
        return {}
    return anim


def s_stop(S, T):
    """Inside the barrel, cut open: a clockwork of small brass wheels, a dripping tap; the last drop falls, the wheels go slower, tick... tick, stand still, dust settles; Ziad's lamp the only light."""
    P.air("dry46", .85)
    ground((.40, .25, .085))
    sk = HONEY()
    n, m = 60, 26
    a, f = np.meshgrid(np.linspace(.62, 2 * PI - .62, n), np.linspace(-1, 1, m))
    r = (1.02 - .12 * f ** 6) * (1 + .035 * np.cos(4 * PI * f)) * (1 + .02 * np.cos(17 * a))
    BR = K.empty("brl", (.30, 4.1, 1.10))
    BR.rotation_euler = (0, 0, 0)
    K.mesh("brl", np.stack([1.45 * f, -r * np.cos(a), r * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, m), sk, BR).modifiers.new("s", "SOLIDIFY").thickness = .07
    for q in (-1, 1):
        cyl(HON2(), BR, (q * 1.40, .06, 0), .90, .03, (0, PI / 2, 0), n=50)

    def gear(x, z_, r_, nt, m):
        E = K.empty("gea", (x, -.12, z_), BR)
        cyl(m, E, (0, 0, 0), r_, .09, (PI / 2, 0, 0), n=60)
        for i in range(nt):
            g = 2 * PI * i / nt
            hb(m, E, ((r_ + .035) * math.cos(g), 0, (r_ + .035) * math.sin(g)), (.045, .042, .030), (0, -g, 0), bevel=.006)
        for i in range(5):
            g = 2 * PI * i / 5
            cyl(LEATHER(), E, (.62 * r_ * math.cos(g), -.05, .62 * r_ * math.sin(g)), .16 * r_, .012, (PI / 2, 0, 0), n=24)
        cyl(CREAM(), E, (0, -.06, 0), .05, .05, (PI / 2, 0, 0), n=24)
        return E
    G_ = [(gear(-.72, .10, .42, 18, O.BRASS()), 1, .42), (gear(.05, -.28, .36, 16, S0.TOM()), -1, .36), (gear(.62, .22, .46, 20, O.BRASS()), 1, .46), (gear(-.10, .52, .26, 12, PETR()), 1, .26)]
    DR = ball(DROP(), None, (0, 0, -9), .07)
    z = C0.ziad()
    LA = K.empty("lan", (0, 0, 0))
    ball(glow("o_lan", (1, .72, .30), 1.5), LA, (0, 0, 0), (.07, .07, .09))
    for zz in (-.10, .10):
        cyl(O.BRASS(), LA, (0, 0, zz), .085, .02)
    l = K.light("POINT", (0, 0, 0), 26, (1, .74, .40), .1)
    l.visible_glossy = False
    keylight(.8, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = seg(u, .0, .68)
        a_ = 2.2 * (k - k * k / 2) * 3.
        a_ = a_ + .05 * math.sin(14 * lt) * math.exp(-5 * max(0, u - .68)) * (u > .68)
        for E, q, r_ in G_:
            E.rotation_euler = (0, q * a_ / r_ * .42, 0)
        f = seg(u, .30, .46)
        DR.location = (.35, 3.62, lerp(1.98, .52, f * f)) if f < 1 else (0, 0, -9)
        DR.scale = (.055, .055, .075)
        z.location = (-1.45, 3.05, 0)
        c = Vector(z.location) + Vector((.50, -.24, 1.28))
        LA.location, l.location = c, c + Vector((.12, -.25, .1))
        zi(T, t, z, (.50, -.22, 1.40, .1, .3), (-.24, -.28, 1.0, -.1, .4), 1, yaw=.55, pitch=.03, brows=.6, blink=lt - .9)
        dolly(u, (-.65, .05, 1.40), (.15, .55, 1.20), (-.25, 4.0, 1.15), (.0, 4.0, 1.08), 28, (-.04, .04))
        return {}
    return anim


def s_pulse(S, T):
    """Burghi as a doctor over the barrel, stethoscope, thermometer, he holds a feather: nothing moves; he takes the hat off, puts a sunflower on the barrel, blows his nose like a trumpet."""
    M_ = _dry(8, 18, 1.0)
    b = master()
    d = Dab()
    BX = O.WOOD(1)
    hb(BX, None, (.42, 3.35, .30), (.62, .34, .30), bevel=.02)
    hb(S0.TOM(), None, (.42, 3.33, .615), (.50, .30, .018), bevel=.01)
    ST = K.tube("stt", [(0, 0, 0)] * 10, .016, INK(), None)
    SC = cyl(O.BRASS(), None, (0, 0, 0), .06, .03)
    FL = K.empty("snf", (0, 0, 0))
    for i in range(14):
        g = 2 * PI * i / 14
        ball(MUST(), FL, (.13 * math.cos(g), 0, .13 * math.sin(g)), (.065, .014, .028), (0, -g, 0))
    cyl(LEATHER(), FL, (0, -.012, 0), .080, .03, (PI / 2, 0, 0), n=30)
    K.tube("snf", [(0, .02, -.05), (.02, .02, -.35), (0, .03, -.62)], .014, GREEN(1), FL)
    HK = K.mesh("hnk", np.zeros((400, 3)), OK.grid(20, 20), CREAM(), None)
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        d.put(0, (.42, 3.33, .62), 0, tun=1., s=1.05, rot=(0, 0, -1.3))
        q, h = ease(seg(u, .40, .52)), ease(seg(u, .66, .74))
        cl = Vector((lerp(.10, -.20, q), 3.02, lerp(1.06 + .02 * math.sin(8 * t), 1.0, q)))
        SC.location, SC.rotation_euler = cl, (.3, 0, 0)
        a, e = Vector((-.62, 3.15, 1.50)), cl
        A.pts(ST, [a.lerp(e, i / 9) + Vector((0, -.05, -.30 * math.sin(PI * i / 9))) for i in range(10)])
        FL.location = Vector((1.35, 2.9, 2.2)).lerp(Vector((.86, 3.02, 1.35)), ease(seg(u, .42, .58)))
        FL.rotation_euler = (0, .10 * math.sin(2 * t), 0)
        s = math.sin(30 * t) * h * (u > .76)
        g = np.linspace(-1, 1, 20)
        X, Y = np.meshgrid(g, g)
        c = Vector((-.62, 2.82, 1.42)) if h > .02 else Vector((0, 0, -9))
        A.put(HK, np.stack([c.x + .20 * h * X, c.y + .03 * np.sin(6 * X + 20 * t) * h + 0 * Y, c.z + .15 * h * Y + .02 * s * X], -1).reshape(-1, 3))
        bu(T, t, lt, b, -.66, 3.3, .35, look=(lerp(.6, .1, h), lerp(-.5, -.2, h)), wide=lerp(1.2, .85, q), brow=1.2, tilt=.10 * math.sin(1.6 * t) + .03 * s, nod=lerp(.05, .14, q), arms=(lerp(1.4, 2.3, h), lerp(1.9, 2.3, h)), blink=lt - 1.)
        dolly(u, (.35, .55, 1.30), (-.15, .35, 1.45), (-.05, 3.4, 1.05), (-.10, 3.4, 1.10), 28, (-.03, .04))
        return {}
    return anim


def s_neither(S, T):
    """Ziad beside two doors: one with a bed and a moon, one with a stone and flowers... the barrel rolls to neither, it stays on the line between them, a third small door opens: a clock without hands."""
    P.air("eve46", 1.15)
    ground((.44, .28, .10))
    CL = []
    for i, (x, m) in enumerate(((-1.15, PETR()), (1.55, S0.TOM()), (.20, MUST()))):
        E = K.empty("dor", (x, 4.6, 0))
        s = .72 if i == 2 else 1.
        E.scale = (s,) * 3
        for q in (-1, 1):
            hb(CREAM(), E, (q * .52, 0, 1.0), (.055, .07, 1.0), bevel=.01)
        hb(CREAM(), E, (0, 0, 2.03), (.58, .07, .055), bevel=.01)
        L = K.empty("dol", (-.47, -.02, 0), E)
        hb(m, L, (.47, 0, .99), (.46, .035, .97), bevel=.012)
        ball(O.BRASS(), L, (.84, -.06, .95), .04)
        SG = K.empty("sgn", (.47, -.05, 1.45), L)
        if i == 0:
            for j in range(3):
                U.number("z", .22 + .09 * j, CREAM(), SG, (-.22 + .20 * j, 0, -.10 + .13 * j), (PI / 2, 0, 0), ext=.01)
        elif i == 1:
            hb(CREAM(), SG, (0, 0, -.05), (.17, .012, .20), bevel=.05)
            for j in range(3):
                K.tube("sgn", [(-.10, -.02, .05 - .09 * j), (.10, -.02, .05 - .09 * j)], .010, INK(), SG)
            for j in range(3):
                ball(MUST(), SG, (-.14 + .14 * j, -.02, -.26), (.045, .02, .045))
        else:
            cyl(CREAM(), E, (0, .30, 1.25), .36, .03, (PI / 2, 0, 0), n=60)
            for j in range(12):
                g = 2 * PI * j / 12
                hb(INK(), E, (.30 * math.sin(g), .27, 1.25 + .30 * math.cos(g)), (.012, .004, .030), (0, g, 0), bevel=0)
            hb(K.pbr("o_dbk", (.20, .09, .03), .9), E, (0, .38, 1.0), (.50, .02, 1.0), bevel=0)
        CL.append(L)
    d = Dab()
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        x = .20 + 1.0 * math.sin(2 * PI * min(1, u / .56)) * (1 - .35 * u) if u < .56 else .20
        d.put(0, (x, 3.45, .04), 0, tun=1., s=.95, rot=(0, (x - .2) / .24, .0))
        op = ease(seg(u, .62, .78))
        CL[2].rotation_euler = (0, 0, -1.9 * op)
        for i in (0, 1):
            CL[i].rotation_euler = (0, 0, -.16 * max(0, math.sin(2 * PI * u + PI * i)) * (u < .6))
        z.location = (-.62, 3.15, 0)
        s = math.sin(2 * PI * u) * (u < .56)
        zi(T, t, z, (.50, -.22, 1.10 + .10 * s, .1, .7), (-.48, -.22, 1.10 - .10 * s, -.1, .7), 1, yaw=.15 + .3 * op, tilt=.10 * s, brows=.8, blink=lt - 1.0)
        dolly(u, (-.35, -.55, 1.30), (.25, .10, 1.25), (.15, 4.2, 1.10), (.15, 4.2, 1.05), 28, (.05, -.04))
        return {}
    return anim


def s_film(S, T):
    """A film strip runs through the picture, in its windows Dabdoub walks step by step; Burghi hits a red button as large as a table, everything stops: his own scarf in mid air, a falling popcorn bag too."""
    P.air("eve46", 1.1)
    ground((.36, .20, .075))
    SP = K.empty("stp", (0, 4.5, 1.62))
    fm = K.pbr("o_flm", (.050, .030, .016), .35, coat=.6)
    DD = []
    for i in range(7):
        E = K.empty("frm", (0, 0, 0), SP)
        for zz in (-.66, .66):
            hb(fm, E, (0, 0, zz), (.56, .02, .16), bevel=0)
            for j in range(5):
                hb(CREAM(), E, (-.44 + .22 * j, -.021, zz + (.06 if zz > 0 else -.06)), (.045, .004, .045), bevel=.01)
        hb(fm, E, (.53, 0, 0), (.035, .02, .52), bevel=0)
        hb(glow("o_fwn", (.92, .60, .24), .55), E, (0, .10, 0), (.53, .01, .52), bevel=0)
        DD.append((E, Dab(par=E)))
    BT = K.empty("btn", (.72, 3.0, 0))
    cyl(CREAM(), BT, (0, 0, .35), .36, .70, n=60)
    BB = V.lathe("btn", [(0, .16), (.20, .14), (.28, .06), (.29, 0)], S0.TOM(), BT, n=60)
    for q in (-1, 1):
        hb(CREAM(), BB, (q * .07, 0, .155), (.030, .10, .010), bevel=.004)
    PC = [(ball(CREAM(), None, (0, 0, -9), .035), i) for i in range(26)]
    r = random.Random(8)
    PQ = [(r.uniform(-.5, .5), r.uniform(-.25, .25), r.uniform(.7, 1.6), r.uniform(.6, 1.3)) for _ in range(26)]
    b = master()
    keylight(1.15, (0, 2.8, 1.3))
    hit = .52

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        tt = min(lt, hit * dur)
        for i, (E, d) in enumerate(DD):
            x = ((1.12 * i - .75 * tt) % 7.84) - 3.92
            E.location = (x, 0, .10 * math.sin(1.1 * x))
            E.rotation_euler = (0, -.10 * math.cos(1.1 * x), 0)
            d.put(.22 * i + tt * .4, (.05, .0, -.42), -.9, walk=1.4, s=.70, look=(0, 0), wide=1.)
        k = ease(seg(u, hit - .08, hit)) * (1 - ease(seg(u, hit + .10, hit + .2)))
        BB.location = (0, 0, .70 - .08 * k)
        for (o, i), (vx, vy, vz, p) in zip(PC, PQ):
            f = min(max(0, (u - .30) * dur), (hit - .30) * dur)
            o.location = (-1.35 + vx * f, 3.0 + vy * f, 1.1 + 1.9 * vz * f - 2.4 * f * f) if u > .30 else (0, 0, -9)
        bu(T, t, lt, b, -.12, 3.05, .30, z=.16 * math.sin(PI * seg(u, hit - .22, hit)), look=(lerp(.2, .8, seg(u, .3, .4)) if u < .62 else 0, lerp(.3, -.4, seg(u, .3, .4)) if u < .62 else .1), wide=1.25, brow=.6, tilt=.05 * math.sin(3 * t), arms=(1.6, lerp(2.7, 1.25, k) if u > .3 else 1.5), blink=lt - .7)
        dolly(u, (-.45, -.35, 1.35), (.35, -.15, 1.30), (.0, 4.0, 1.32), (.05, 4.0, 1.25), 28, (.05, -.04))
        return {}
    return anim


def s_drop(S, T):
    """Ziad with a pipette as long as his arm; one drop hangs, shines, lets go; ring waves run over the barrel, it drinks, wrinkles smooth out, a first claw."""
    M_ = _dry(9, 18, 1.1)
    d = Dab()
    z = C0.ziad()
    PP = K.empty("pip", (0, 0, 0))
    V.lathe("pip", [(.012, -.50), (.020, -.44), (.045, -.20), (.045, .22), (.05, .24)], GLASS(.22), PP, n=40)
    V.lathe("pip", [(.05, .22), (.062, .26), (.085, .34), (.080, .44), (.04, .50), (0, .51)], S0.TOM(), PP, n=40)
    WC = cyl(DROP(), PP, (0, 0, -.10), .038, .55)
    DR = ball(DROP(), None, (0, 0, -9), 1.)
    WT = ball(DROP(), None, (0, 0, -9), 1.)
    SPL = [ball(DROP(), None, (0, 0, -9), .03) for _ in range(14)]
    assert WC
    keylight(1.2, (0, 2.8, 1.2))
    hit = .50

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        tip = Vector((.38, 3.05, 1.45))
        PP.location, PP.rotation_euler = tip + Vector((-.16, 0, .47)), (0, -.33, 0)
        g = ease(seg(u, .10, .38))
        f = seg(u, .38, hit)
        c = tip + Vector((0, 0, -.06 - .05 * g - 1.0 * f * f))
        DR.location, DR.scale = (c if u < hit else (0, 0, -9)), (.10 * g + .005, .10 * g + .005, .13 * g + .005)
        q = ease(seg(u, hit, hit + .10))
        w = math.sin(12 * (u - hit) * dur) * math.exp(-2.5 * (u - hit) * dur) if u > hit else 0
        WT.location, WT.scale = ((.38, 3.05, .30) if u >= hit else (0, 0, -9)), (.72 * q + .01 + .05 * w, .55 * q + .01, .42 * q - .05 * w + .01)
        for i, o in enumerate(SPL):
            a, fl = 2 * PI * i / 14, (u - hit) * dur
            o.location = (.38 + .9 * fl * math.cos(a), 3.05 + .7 * fl * math.sin(a), .5 + 1.5 * fl - 3 * fl * fl) if 0 < fl < .55 else (0, 0, -9)
        k = 1 - .75 * ease(seg(u, hit + .10, 1.))
        d.put(t * (k < .95), (.38, 3.10, .02), 0, tun=k, s=1.0, rot=(0, 0, -.9), look=(-.2, .1), wide=.9, brow=.4)
        z.location = (-.62, 3.35, 0)
        zi(T, t, z, (.62, -.28, 1.82, .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=.10, brows=.7, blink=lt - 1.0)
        dolly(u, (-.25, .05, 1.50), (.35, .75, 1.00), (-.05, 3.4, 1.15), (.15, 3.3, .72), 28, (.04, -.04))
        return {}
    return anim


def s_walks(S, T):
    """The forest is green again behind him; Dabdoub walks towards us, shakes the water off like a dog, right over Burghi, who bows anyway; two snails and a beetle clap from a leaf."""
    P.air("moss46", 1.25)
    ground()
    M_ = moss(24, 11)
    D_ = drops(18, 12)
    b = master()
    d = Dab()
    r = random.Random(9)
    SH = [(ball(DROP(), None, (0, 0, -9), r.uniform(.015, .05)), r.uniform(0, 6.28), r.uniform(.4, 1.5), r.uniform(.5, 1.6), r.random()) for _ in range(60)]
    SN = [C0.snail("3", 1.0), C0.snail("8", .85)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, E in enumerate(M_):
            E.rotation_euler.x = .05 * math.sin(1.4 * t + i)
        for i, (o, p, q, f) in enumerate(D_):
            o.location = p + Vector((0, 0, .04 * math.sin(1.6 * t + i)))
        k = ease(seg(u, .0, .40))
        sh = seg(u, .44, .50) * (1 - seg(u, .72, .78))
        d.put(t, (lerp(.95, .48, k), lerp(4.6, 3.35, k), .02), -.12 + .10 * math.sin(38 * t) * sh, walk=1.2 * (1 - k) + .1, look=(-.2, .1), wide=1.15, brow=.5, blink=lt - .8, s=1.05, tilt=.22 * math.sin(38 * t) * sh, up=.9 * ease(seg(u, .80, .92)), wave=1., jaw=.5 * (u > .8))
        for o, a, v, w, p in SH:
            f = (2.2 * t + p) % 1 * .8
            o.location = (.48 + v * f * math.cos(a) * 1.5, 3.3 + .4 * f * math.sin(a), .55 + w * f - 1.6 * f * f) if sh > .4 else (0, 0, -9)
        for i, E in enumerate(SN):
            E.location, E.rotation_euler = (-1.55 + 3.35 * i, 4.0, .0), (0, -.35 - .12 * math.sin(7 * t + i), PI * i)
        q = ease(seg(u, .55, .70))
        bu(T, t, lt, b, -.68, 3.3, .20, look=(.7, -.1), wide=lerp(1.4, .5 if u < .74 else 1.1, sh), brow=lerp(1., .5, k), tilt=.10 * math.sin(3 * t), nod=.20 * q, arms=(lerp(2.6, 1.9, q) + .2 * math.sin(6 * t), lerp(2.6, 2.2, q) - .2 * math.sin(6 * t)), blink=lt - 1.0)
        dolly(u, (-.35, .25, .95), (.30, -.05, 1.25), (.05, 3.7, .92), (-.05, 3.6, .90), 28, (-.05, .04))
        return {}
    return anim
