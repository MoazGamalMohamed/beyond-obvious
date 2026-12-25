"""FILM 46, scene 14: a gift from half a millimetre.

Lines: 0 B he moves his leg again! thank God! | 1 Z this is why the scientists fear for him... for the Earth gets warmer! | 2 B and what do they want from his secret? | 3 Z they dream of a vaccine that sleeps like him... and lives longer! | 4 B so it reaches the farthest village in the world! | 5 Z then it wakes up... with a drop of water! | 6 B a bear we do not see... may save a child we do not know! | 7 Z so never say of anyone... he is small! | 8 B and I am the one who said the ring is empty! shame on me!"""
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
SOURCES = [(1, 1, "Scientific Reports"), (3, 3, "Live Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_again)), dict(t0=w(1) - .3, f=live(s_warm)), dict(t0=w(2) - .3, f=live(s_secret)), dict(t0=w(3) - .3, f=live(s_dream)),
            dict(t0=w(4) - .3, f=live(s_village)), dict(t0=w(5) - .3, f=live(s_wake)), dict(t0=w(6) - .3, f=live(s_child)), dict(t0=w(7) - .3, f=live(s_small)),
            dict(t0=w(8) - .3, f=live(s_shame))]


def _flask(par=None, loc=(0, 0, 0), s=1., pill=True):
    """A small vaccine bottle: glass, coral cap, a cream label with a sleeping bear's head."""
    E = K.empty("flk", loc, par)
    E.scale = (s,) * 3
    V.lathe("flk", [(0, 0), (.16, .0), (.18, .03), (.18, .34), (.08, .43), (.08, .50)], GLASS(.16), E, n=50)
    cyl(S0.TOM(), E, (0, 0, .53), .10, .09, n=40)
    cyl(O.BRASS(), E, (0, 0, .475), .095, .025, n=40)
    if pill:
        ball(MUST(), E, (0, 0, .05), (.10, .10, .035))
    return E


def s_again(S, T):
    """Night after the show, one lamp; a paw under the green leaf twitches, twice; he pulls the leaf up like a blanket; Burghi sinks down on his hat box with relief, a tear of oil, presses the bow tie to his eyes."""
    P.air("tent46", .95)
    tent()
    hb(O.WOOD(1), None, (.62, 3.50, .10), (.75, .42, .10), bevel=.02)
    hb(CREAM(), None, (.62, 3.50, .24), (.68, .36, .05), bevel=.04)
    d = Dab()
    n = 30
    a, f = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, n))
    LF = K.empty("lef", (0, 0, 0))
    K.mesh("bgl", np.stack([1.25 * (f - .45), .50 * a * np.sin(PI * np.clip(f, .02, .98)) ** .6, .10 * np.sin(PI * f) - .24 * a ** 2], -1).reshape(-1, 3), OK.grid(14, n), GREEN(1), LF).modifiers.new("s", "SOLIDIFY").thickness = .03
    LP = K.empty("lan", (1.55, 3.75, 0))
    hb(O.WOOD(0), LP, (0, 0, .30), (.20, .18, .30), bevel=.02)
    ball(glow("o_lan", (1, .72, .30), 1.3), LP, (0, 0, .76), (.09, .09, .12))
    for zz in (.63, .89):
        cyl(O.BRASS(), LP, (0, 0, zz), .10, .025)
    l = K.light("POINT", (1.45, 3.45, .95), 26, (1, .72, .36), .15)
    l.visible_glossy = False
    TE = ball(K.pbr("o_oil", (.35, .19, .03), .06, coat=1.), None, (0, 0, -9), 1.)
    b = master()
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .52, .72))
        d.put(t, (.62, 3.52, .20), -.62, look=(-.4, .05), wide=lerp(.4, .85, k), brow=.6, s=.80, nod=.24 * (1 - k), blink=0. if u < .52 else lt - 9, jaw=.2 * k)
        for j, q, J in d.L:
            if j == 0 and q < 0:
                J.rotation_euler = (-.9 * math.sin(PI * seg(u, .10, .18)) - .9 * math.sin(PI * seg(u, .24, .34)) - .5 * k, .3, 0)
        LF.location, LF.rotation_euler = (lerp(.78, .70, k), 3.50, lerp(.72, .74, k)), (0, .06, lerp(.75, .85, k) - PI / 2 + .1)
        q = ease(seg(u, .20, .34))
        f_ = seg(u, .58, .86)
        TE.location, TE.scale = ((-.38 + .06 * f_, 2.93, 1.36 - .42 * f_ ** 2) if 0 < f_ < 1 else (0, 0, -9)), (.022, .022, .032)
        bu(T, t, lt, b, -.68, 3.3, .45, z=-.10 * q, look=(.7, -.4), wide=lerp(1.5, 1.05, q), brow=1.3, tilt=.05 + .03 * math.sin(2 * t), nod=lerp(.10, .02, q), arms=(lerp(2.4, 1.6, q), lerp(2.4, 1.7, q)), blink=lt - 1.6)
        dolly(u, (.30, .35, 1.35), (.0, .75, 1.15), (.0, 3.6, 1.0), (.02, 3.6, .92), 28, (-.03, .03))
        return {}
    return anim


def s_warm(S, T):
    """The Earth as a ball in Ziad's hands, wrapped in too thick a scarf, a thermometer in its mouth; he unwinds the scarf, blows on it; on the ground four lamps burn and a small island of moss turns from green to straw at its rim."""
    P.air("eve46", 1.15)
    stars(60)
    ground((.36, .20, .08), (.30, .16, .055))
    EA = K.empty("ear", (0, 0, 0))
    r = random.Random(3)
    ball(K.pbr("i_eb", (.020, .15, .20), .35, coat=.6), EA, (0, 0, 0), .62)
    for i in range(16):
        a, b_ = r.uniform(0, 6.28), r.uniform(-1.1, 1.3)
        if -.9 < math.atan2(math.sin(a + PI / 2), math.cos(a + PI / 2)) < .9 and abs(b_) < .45:
            continue
        ball(K.pbr("i_eg", (.09, .24, .05), .9) if i % 3 else CREAM(), EA, (.585 * math.cos(a) * math.cos(b_), .585 * math.sin(a) * math.cos(b_), .585 * math.sin(b_)), (.15, .15, .10))
    ey = Eyes(EA, (0, -.60, .14), 1.35)
    K.tube("ear", [(-.10, -.625, -.13), (0, -.635, -.10), (.10, -.625, -.13)], .016, INK(), EA)
    TM = K.empty("thm", (.06, -.62, -.12), EA)
    TM.rotation_euler = (1.2, .7, 0)
    V.lathe("thm", [(.0, -.05), (.018, -.03), (.018, .26), (.028, .27), (.028, .35), (0, .36)], CREAM(), TM, n=24)
    cyl(S0.TOM(), TM, (0, -.016, .13), .007, .22, n=10)
    SC = [ring((S0.TOM(), MUST(), S0.TOM(), MUST())[i], EA, (0, 0, -.42 + .115 * i), (.47, .535, .585, .61)[i], .075, (.05, .03, 0)) for i in range(4)]
    TA = K.tube("sct", [(0, 0, 0)] * 12, .065, MUST(), None, [1.1] * 11 + [.8])
    z = C0.ziad()
    SW = [(ball(K.pbr("o_swt", (.40, .60, .48), .05, coat=1., sss=.4), None, (0, 0, -9), .026), i / 6) for i in range(6)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        c = Vector((.55, 3.55, 1.12 + .03 * math.sin(1.4 * t)))
        EA.location, EA.rotation_euler = c, (0, .06 * math.sin(1.3 * t), .06 * math.sin(.9 * t))
        k = seg(u, .30, .90) * 4
        for i, o in enumerate(SC):
            g = ease(min(1, max(0, k - (3 - i))))
            o.scale = (1 + .0 * g,) * 3 if g < .98 else (.001,) * 3
            o.location = (-.3 * g, -.2 * g, -.42 + .115 * i + .08 * math.sin(PI * g))
        ey.put(look=(lerp(.0, -.5, seg(u, .28, .4)), .1), wide=lerp(.7, 1.15, seg(u, .4, .9)), brow=lerp(1.4, .5, u), blink=lt - 1.3)
        for o, p in SW:
            f = (.7 * t + p) % 1
            g = 2.4 * p * 6
            o.location = c + Vector((.62 * math.cos(g), -.35, .38 - .8 * f * f + .1 * f)) if u < .75 else (0, 0, -9)
        z.location = (-.75, 3.25, 0)
        w = math.sin(5 * t) * seg(u, .3, .36)
        h = Vector((.44, -.24, 1.05 + .10 * w))
        wp = Vector(z.location) + h
        A.pts(TA, [c.lerp(wp, min(1, j / 6)) + Vector((-.35 * (1 - j / 6), -.45 * (1 - j / 6), -.25)) if j <= 6 else wp + Vector((-.03 * (j - 6), -.02, -.13 * (j - 6))) for j in range(12)] if u > .28 else [(0, 0, -9 - .01 * j) for j in range(12)])
        zi(T, t, z, (h.x, h.y, h.z, .1, .2), (-.30, -.26, 1.1 - .1 * w, -.1, .4), 1, yaw=.50, brows=.9, blink=lt - 1.)
        dolly(u, (-.40, .0, 1.35), (.25, .15, 1.30), (-.02, 3.8, 1.15), (.10, 3.8, 1.15), 28, (.04, -.04))
        return {}
    return anim


def s_secret(S, T):
    """Burghi as a detective behind a curtain of the lab: five learned people in goggles bend with five lenses over one little barrel on a cushion, writing; he sneaks closer with a paper tube at his ear."""
    P.air("eve46", 1.15)
    ground((.34, .19, .07), (.28, .14, .05))
    hb(K.pbr("o_lbw", (.20, .36, .28), .9), None, (0, 6.3, 2.5), (7, .05, 3), bevel=0)
    for i in range(16):
        V.lathe("btl", [(0, 0), (.11, 0), (.11, .20), (.04, .30), (.04, .38), (0, .38)], (S0.TOM(), MUST(), PETR(), CREAM())[i % 4], None, n=24).location = (-3.2 + .43 * i, 6.0, 2.34)
    hb(O.WOOD(1), None, (0, 6.0, 2.30), (3.6, .22, .04), bevel=.01)
    cyl(O.WOOD(1), None, (.75, 3.85, .32), .72, .64, n=80)
    hb(S0.TOM(), None, (.75, 3.85, .68), (.26, .20, .06), bevel=.05)
    d = Dab()
    fs = [Z.folk(k, (0, 0, 0)) for k in ("expert1", "clerk2", "lady")]
    LS = []
    for i in range(3):
        E = K.empty("lss", (0, 0, 0))
        ring(O.BRASS(), E, (0, 0, 0), .17, .022, (PI / 2, 0, 0))
        ball(GLASS(.06), E, (0, 0, 0), (.16, .015, .16))
        cyl(O.WOOD(0), E, (0, 0, -.28), .022, .24)
        LS.append(E)
    n, m = 40, 12
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    K.mesh("ctn", np.stack([-2.5 + 1.0 * a, 3.55 + .07 * np.sin(40 * a), 3.2 * f], -1).reshape(-1, 3), OK.grid(n, m), S0.TOM(), None).modifiers.new("s", "SOLIDIFY").thickness = .015
    b = master()
    TU = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(.035, 0), (.13, .42), (.12, .42), (.03, .01)], CREAM(), TU, n=30)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        d.put(0, (.75, 3.85, .73), 0, tun=1., s=.42, rot=(0, 0, -1.1))
        for i, F in enumerate(fs):
            a_ = (.55, 1.55, 2.6)[i]
            F.R.location, F.R.rotation_euler = (.75 + 1.15 * math.cos(a_), 3.95 + .80 * math.sin(a_), 0), (0, 0, (-.75, 0, .75)[i])
            s = math.sin(1.7 * t + 2 * i)
            F.pose(t, look=((-.4, 0, .4)[i], -.6), wide=1.1, brow=.4, nod=.20 + .05 * s, tilt=.06 * s, blink=lt - .9 - .4 * i, a=(.12, -.42, 1.02), b=(-.24, -.24, .85))
            LS[i].location = (.75 + (.55, .0, -.52)[i], 3.62 + (.18, .42, .18)[i], 1.22 + .02 * s)
            LS[i].rotation_euler = (.5, 0, (-.6, 0, .6)[i])
        k = ease(seg(u, .06, .44))
        st = abs(math.sin(9 * t)) * (0 < k < 1)
        x = lerp(-2.1, -.72, k)
        c = Vector((x + .44, 2.98, 1.45))
        TU.location, TU.rotation_euler = c, (0, 1.25, .35)
        bu(T, t, lt, b, x, 3.2, .55, z=.03 * st, look=(.8, -.1), wide=lerp(1.0, 1.4, seg(u, .5, .6)), brow=.7, tilt=lerp(.02, .16, k), arms=(1.5 + .3 * st, 2.45), blink=lt - 1.4)
        dolly(u, (.35, .05, 1.45), (-.05, .30, 1.35), (.10, 3.9, 1.15), (.12, 3.9, 1.10), 28, (-.03, .04))
        return {}
    return anim


def s_dream(S, T):
    """A moon lit shelf: rows of small bottles in beds with blankets, asleep, each breathes; Ziad on tip toes with a finger on his lips tucks one in; a sheep of wool... clouds over them; a clock without hurry."""
    P.air("orb46", 1.1)
    stars(90)
    ground((.36, .20, .08), (.30, .16, .055))
    BD = []
    for j in range(2):
        hb(O.WOOD(1), None, (.60, 3.75 + .85 * j, .50 + .62 * j), (1.30, .34, .04), bevel=.012)
        hb(O.WOOD(1), None, (.60, 4.06 + .85 * j, .62 + .62 * j), (1.30, .02, .16), bevel=.01)
        for x in (-.62, 1.82):
            hb(O.WOOD(1), None, (x, 3.75 + .85 * j, .25 + .31 * j), (.05, .32, .25 + .31 * j), bevel=.01)
        for i in range(5):
            E = K.empty("bdd", (-.42 + .51 * i, 3.75 + .85 * j, .56 + .62 * j))
            hb(CREAM(), E, (0, 0, .03), (.21, .28, .035), bevel=.03)
            F = _flask(E, (0, .20, .15), .80)
            F.rotation_euler = (PI / 2 - .35, 0, 0)
            e = Eyes(F, (0, -.17 * 0 + 0, 0), .001)
            assert e
            FC = K.empty("fac", (0, .185, .24), F)
            for q in (-1, 1):
                K.tube("fac", [(q * .075 - .035, 0, .02), (q * .075, .01, .0), (q * .075 + .035, 0, .02)], .008, INK(), FC)
            Q = ball((S0.TOM(), MUST(), PETR())[(i + j) % 3], E, (0, -.09, .12), (.21, .22, .10))
            BD.append((E, F, Q))
    MO = ball(glow("o_mo2", (1, .86, .52), .95), None, (2.7, 12, 4.0), .62)
    assert MO
    z = C0.ziad()
    CL = [C0.cloud(i) for i in range(3)]
    ZS = [K.empty("zzz", (0, 0, 0)) for _ in range(5)]
    for E in ZS:
        U.number("z", .20, MUST(), E, (0, 0, 0), (PI / 2, 0, 0), ext=.012)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, (E, F, Q) in enumerate(BD):
            Q.scale.z = .10 * (1 + .16 * math.sin(1.7 * t + .5 * i))
        for i, c in enumerate(CL):
            c.location, c.scale = (-2.6 + 2.3 * i + .10 * t, 8.5, 2.7 + .3 * (i % 2)), (.9,) * 3
        for i, E in enumerate(ZS):
            f = (.30 * t + i / 5) % 1
            E.location, E.scale = (-.35 + .52 * i + .10 * math.sin(4 * f), 3.7 + .8 * (i % 2), 1.0 + .6 * (i % 2) + .75 * f), (.3 + .9 * math.sin(PI * f),) * 3
        k = ease(seg(u, .0, .30))
        z.location = (lerp(-1.7, -1.02, k), 3.12, .03 * abs(math.sin(5 * t)) * (k < 1))
        q = ease(seg(u, .40, .54)) * (1 - ease(seg(u, .78, .88)))
        zi(T, t, z, (lerp(.10, .56, q), lerp(-.26, .05, q), lerp(1.50, .92, q), .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.30, .60, q), pitch=.10 + .10 * q, lean=.08 * q, brows=.6, blink=lt - 1.2)
        dolly(u, (-.40, .05, 1.60), (.30, .30, 1.45), (.05, 3.9, 1.10), (.20, 3.9, 1.08), 28, (.04, -.03))
        return {}
    return anim


def s_village(S, T):
    """A camel? a mule? no: Burghi himself cycles over a high mountain path on his wheel, a wooden box on his back with the sleeping bear's sign, no ice; hot sun, hanging bridge; far down a small village with lights."""
    P.air("eve46", 1.25)
    r = random.Random(4)
    gm = [K.pbr("o_mt%d" % i, c, .95, bump=.8, bscale=2) for i, c in enumerate(((.42, .20, .075), (.34, .15, .055), (.50, .27, .10)))]
    for i in range(9):
        x = -9 + 2.3 * i
        K.prim("cone", "mtn", gm[i % 3], None, loc=(x, 14 + 2 * (i % 2), 1.2 + .4 * (i % 3)), radius1=2.6, radius2=.15, depth=5. + 1.2 * (i % 3), vertices=9)
        K.prim("cone", "mtn", CREAM(), None, loc=(x, 13.9 + 2 * (i % 2), 3.25 + .9 * (i % 3)), radius1=.66, radius2=.12, depth=1.15, vertices=9) if i % 3 == 2 else None
    for q in (-1, 1):
        K.prim("cone", "mtn", gm[1], None, loc=(q * 3.4, 4.2, -1.6), radius1=2.4, radius2=1.55, depth=3.6, vertices=14)
    PL = [hb(O.WOOD(i % 3), None, (0, 0, -9), (.085, .42, .022), bevel=.006) for i in range(26)]
    RP = [K.tube("rpe", [(0, 0, 0)] * 20, .020, LEATHER(), None) for _ in range(4)]
    VS = [K.tube("rpe", [(0, 0, 0)] * 3, .010, LEATHER(), None) for _ in range(20)]
    for i in range(7):
        house((-.9 + .62 * i, 9.2 + .7 * (i % 3), -1.15 + .12 * (i % 2)), .55, i % 3)
    ball(glow("o_sun", (1, .70, .18), 1.1), None, (4.6, 26, 7.2), 1.1)
    b = master()
    BX = K.empty("bxb", (0, .33, .05), bpy.data.objects["b_body"])
    hb(O.WOOD(1), BX, (0, .16, .10), (.27, .17, .27), bevel=.02)
    hb(S0.TOM(), BX, (0, .16, .10), (.275, .175, .045), bevel=.01)
    ball(CREAM(), BX, (-.28, .16, .10), (.012, .11, .11))
    for i in range(3):
        _flask(BX, (-.15 + .15 * i, .16, .36), .34)
    BI = [(K.empty("brd", (0, 0, 0)), i) for i in range(3)]
    for E, _ in BI:
        for q in (-1, 1):
            K.tube("brd", [(0, 0, 0), (q * .10, 0, .05), (q * .22, 0, .0)], .012, INK(), E)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        x = lerp(-1.9, 1.05, u)
        sag = lambda q: -.10 - .34 * (1 - (q / 2.2) ** 2) - .12 * math.exp(-((q - x) / .5) ** 2) + .03 * math.sin(2.4 * t + 2 * q)
        for i, o in enumerate(PL):
            q = -2.1 + 4.2 * i / 25
            o.location, o.rotation_euler = (q, 3.7, sag(q)), (.06 * math.sin(2.2 * t + q), -.30 * q / 2.2 * .5, 0)
        for j, o in enumerate(RP):
            y, up = 3.7 + (-.42, .42)[j % 2], (0, .62)[j // 2]
            A.pts(o, [(-2.2 + 4.4 * i / 19, y, sag(-2.2 + 4.4 * i / 19) + up) for i in range(20)])
        for i, o in enumerate(VS):
            q, y = -2. + 4. * (i // 2) / 9, 3.7 + (-.42, .42)[i % 2]
            A.pts(o, [(q, y, sag(q)), (q, y, sag(q) + .31), (q, y, sag(q) + .62)])
        s = math.sin(5 * t)
        bu(T, t, lt, b, x, 3.7, .95, z=sag(x) + .02 + .02 * abs(s), look=(.5, lerp(-.5, -.2, u)), wide=1.35, brow=.9, tilt=.10 * math.sin(2.2 * t), arms=(1.9 + .3 * s, 1.9 - .3 * s), blink=lt - 1.4)
        for E, i in BI:
            E.location = (-1.5 + 1.2 * i + .35 * t, 8, 2.9 + .3 * math.sin(.8 * t + i))
            for j, c in enumerate(E.children):
                c.rotation_euler = (0, (-1, 1)[j] * .4 * math.sin(7 * t + i), 0)
        dolly(u, (-.55, -.75, 1.95), (.25, -.35, 1.45), (-.25, 4.0, .75), (.35, 4.0, .72), 27, (-.05, .04))
        assert r
        return {}
    return anim


def s_wake(S, T):
    """The clay table of a village doctor: one bottle; Ziad lets one drop fall into it; the yellow pill inside unfolds: a light, a tiny bear of light stretches in the glass; the bottle opens its eyes."""
    P.air("eve46", 1.1)
    ground((.44, .26, .10), (.38, .21, .07))
    cw = K.pbr("o_cly", (.56, .33, .14), .95, bump=.5, bscale=5)
    hb(cw, None, (0, 6.0, 2.5), (7, .08, 3), bevel=0)
    hb(glow("o_dr2", (1, .74, .34), .8), None, (1.55, 5.90, 1.55), (.46, .01, .62), bevel=0)
    cyl(glow("o_dr2", (1, .74, .34), .8), None, (1.55, 5.90, 2.17), .46, .02, (PI / 2, 0, 0), n=50)
    for q in (-1, 1):
        hb(PETR(), None, (1.55 + q * .70, 5.86, 1.60), (.21, .03, .66), (0, 0, q * .3), bevel=.01)
    for i in range(5):
        V.lathe("jar", [(0, 0), (.14, 0), (.19, .12), (.14, .30), (.10, .33), (.12, .37), (0, .36)], (S0.TOM(), MUST(), cw)[i % 3], None, n=30).location = (-1.9 + .42 * i, 5.6, 1.72)
    hb(O.WOOD(0), None, (-1.05, 5.65, 1.70), (1.15, .22, .03), bevel=.01)
    cyl(O.WOOD(1), None, (.48, 3.6, .34), .85, .68, n=80)
    cyl(CREAM(), None, (.48, 3.6, .685), .60, .012, n=70)
    F = _flask(None, (.48, 3.5, .69), 1.75, pill=False)
    PI_ = ball(MUST(), F, (0, 0, .05), (.10, .10, .035))
    WT = cyl(DROP(), F, (0, 0, .10), .165, .02, n=50)
    LB = Dab(par=F, bow=False, m=K.pbr("o_lbr", (1, .66, .20), .5, emit=(1, .60, .16), es=.55))
    ey = Eyes(F, (0, -.185, .20), .62)
    DR = ball(DROP(), None, (0, 0, -9), 1.)
    SP = [ball(glow("o_spk", (1, .66, .18), 1.6), F, (0, 0, -9), .008) for _ in range(16)]
    PP = K.empty("pip", (0, 0, 0))
    V.lathe("pip", [(.010, -.42), (.018, -.36), (.040, -.15), (.040, .16), (.045, .18)], GLASS(.15), PP, n=40)
    V.lathe("pip", [(.045, .16), (.055, .20), (.070, .27), (.065, .36), (.03, .41), (0, .42)], S0.TOM(), PP, n=40)
    CP = K.empty("cap", (.48, 3.5, .69))
    z = C0.ziad()
    l = K.light("POINT", (.48, 3.2, 1.2), 2, (1, .70, .30), .2)
    l.visible_glossy = False
    for o in list(F.children):                                                              # the cap lies beside the bottle
        if o.type == "MESH" and abs(o.location.z - .53) < .01:
            o.parent, o.location, o.scale = CP, (.42, -.10, .07), (1.75,) * 3
    keylight(1.1, (0, 2.8, 1.3))
    hit = .34

    def anim(t, lt, u):
        up = ease(seg(u, .40, .52))
        tip = Vector((.48, 3.5, 2.02))
        PP.location, PP.rotation_euler = tip + Vector((0, 0, .42)) + Vector((-.55, -.1, .10)) * up, (0, -.05 - .3 * up, 0)
        q, f = ease(seg(u, .06, .22)), seg(u, .22, hit)
        DR.location, DR.scale = (tip + Vector((0, 0, -.04 - 1.10 * f * f)) if u < hit else (0, 0, -9)), (.06 * q + .003, .06 * q + .003, .08 * q + .003)
        w = ease(seg(u, hit, hit + .12))
        WT.scale, WT.location = (1, 1, .1 + 9 * w), (0, 0, .03 + .09 * w)
        k = ease(seg(u, hit + .06, hit + .30))
        PI_.scale = (.10 * (1 - k) + .0005, .10 * (1 - k) + .0005, .035 * (1 - k) + .0005)
        LB.put(t, (0, .02, .015), .0, tun=1 - k, up=.95 * k, wave=1., look=(0, .1), wide=1., brow=.4, s=.22 * k + .001, blink=lt - 3.4, jaw=.4 * k)
        l.data.energy = 1 + 16 * k
        ey.put(look=(-.3, .2), wide=1.1 * ease(seg(u, .70, .80)), brow=.4, blink=0. if u < .70 else lt - 9)
        for i, o in enumerate(SP):
            g = (.5 * t + i / 16) % 1
            o.location = (.13 * math.cos(2.4 * i) * (1 - .3 * g), .13 * math.sin(2.4 * i), .05 + .36 * g) if k > .3 else (0, 0, -9)
        z.location = (-.62, 3.35, 0)
        h = PP.location + Vector((-.03, -.02, .10)) - Vector(z.location)
        zi(T, t, z, (min(.66, h.x), max(-.3, min(.2, h.y)), min(1.85, h.z - .3), .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50, pitch=.04, brows=lerp(.6, 1.1, k), blink=lt - 1.3)
        dolly(u, (-.35, .05, 1.65), (.30, .75, 1.30), (.0, 3.7, 1.22), (.22, 3.7, 1.10), 28, (.04, -.03))
        return {}
    return anim


def s_child(S, T):
    """Evening before a clay house: a small girl in a mustard dress jumps a rope with a plaster on her arm and laughs; Burghi watches from behind a wall, sunk down small, hat in his hands; on his shoulder Dabdoub watches too."""
    P.air("eve46", 1.2)
    ground((.46, .28, .11), (.40, .22, .075))
    cw = K.pbr("o_cly", (.56, .33, .14), .95, bump=.5, bscale=5)
    hb(cw, None, (1.6, 6.6, 1.1), (1.5, .9, 1.1), bevel=.08)
    hb(cw, None, (-1.7, 7.4, .9), (1.2, .9, .9), bevel=.08)
    hb(glow("o_dr2", (1, .74, .34), .8), None, (1.4, 5.68, .72), (.34, .01, .72), bevel=.02)
    for x in (2.45, .45):
        hb(glow("o_dr2", (1, .74, .34), .8), None, (x, 5.68, 1.35), (.17, .01, .20), bevel=.01)
        for q in (-1, 1):
            hb(PETR(), None, (x + q * .28, 5.66, 1.35), (.09, .02, .22), bevel=.006)
    K.tube("pal", [(-2.6, 7.0, 0), (-2.5, 7.0, 1.4), (-2.3, 7.0, 2.8)], .12, LEATHER(), None, [1.2, .9, .8])
    for i in range(9):
        a = 2 * PI * i / 9
        K.tube("pal", [(-2.3, 7.0, 2.8), (-2.3 + .6 * math.cos(a), 7 + .6 * math.sin(a), 3.05), (-2.3 + 1.15 * math.cos(a), 7 + 1.15 * math.sin(a), 2.55)], .10, GREEN(i), None, [.5, 1.3, .1])
    ball(glow("o_sun", (1, .70, .18), 1.1), None, (4.2, 24, 3.0), 1.1)
    f = Z.folk("sailor", (0, 0, 0))
    HR = K.empty("hai", (0, 0, 0), f.H)
    hm = K.pbr("o_hai", (.050, .026, .014), .8, bump=.8, bscale=30)
    ball(hm, HR, (0, .04, .10), (.215, .20, .19))
    for q in (-1, 1):
        ball(hm, HR, (q * .22, .03, .02), (.085, .08, .10))
        ball(S0.TOM(), HR, (q * .185, .0, .10), .035)
    DS = V.lathe("drs", [(.13, .62), (.17, .46), (.27, .16), (.26, .15)], MUST(), f.R, n=40)
    for i in range(10):
        a = 2 * PI * i / 10
        ball(S0.TOM(), DS, (.255 * math.cos(a), .255 * math.sin(a), .21), .024)
    PLS = hb(CREAM(), f.R, (.20, -.09, .54), (.030, .012, .045), (0, .3, 0), bevel=.006)
    assert PLS
    RP = K.tube("rop", [(0, 0, 0)] * 22, .012, S0.TOM(), None)
    WL = hb(cw, None, (-.95, 3.02, .30), (.62, .14, .32), bevel=.05)
    assert WL
    b = master()
    d = Dab()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        w = 2 * PI * 1.05 * t
        h = .17 * max(0, -math.cos(w))
        R0 = Vector((.92, 4.35, h))
        f.R.location, f.R.rotation_euler, f.R.scale = R0, (0, 0, -.25), (.92,) * 3
        f.pose(t, look=(-.2, .1), wide=.95, brow=.7, tilt=.06 * math.sin(w / 2), blink=lt - 1.2, a=(.36, -.10, .62 + .03 * math.sin(w)), b=(-.36, -.10, .62 + .03 * math.sin(w)))
        P_ = []
        for i in range(22):
            q = i / 21
            r_ = .92 * math.sin(PI * q)
            P_.append((.92 + lerp(-.40, .40, q), 4.32 - r_ * math.sin(w) * .9 + .0, .60 - r_ * math.cos(w) * .92 if True else 0))
        A.pts(RP, [(x, y, max(.02, z_)) for x, y, z_ in P_])
        k = ease(seg(u, .30, .50))
        bu(T, t, lt, b, -.98, 3.45, .60, z=lerp(-.12, .0, k), look=(.8, .05), wide=lerp(1.2, .95, k), brow=1.1, tilt=.10, nod=.02, arms=(1.45, 1.45), blink=lt - 1.7)
        d.put(t, (-.44, 3.25, .62), -.0, up=.8, look=(.5, .2), wide=1.0, brow=.5, s=.36, wave=.5 * k, blink=lt - 1.3)
        dolly(u, (-.55, -.05, 1.45), (.10, .20, 1.30), (-.05, 3.9, 1.10), (.15, 4.0, 1.05), 28, (-.04, .04))
        return {}
    return anim


def s_small(S, T):
    """A plinth in the evening square with a statue five metres high: of Dabdoub? No: the plinth is huge and looks empty; Ziad gives us the lens: on top sits he, half a millimetre; the crowd all with lenses; a pigeon salutes."""
    P.air("eve46", 1.2)
    ground((.42, .25, .10), (.36, .20, .07))
    for i in range(9):
        house((-7 + 1.75 * i, 13 + 1.1 * (i % 3), -.1), 1.2, i % 3)
    st = K.pbr("o_ston", (.56, .42, .24), .9, bump=.7, bscale=6)
    hb(st, None, (.62, 4.2, .20), (.95, .75, .20), bevel=.04)
    hb(st, None, (.62, 4.2, .85), (.66, .52, .52), bevel=.03)
    hb(st, None, (.62, 4.2, 1.40), (.76, .62, .07), bevel=.02)
    for i in range(2):
        K.tube("lau", [(.62 + (1, -1)[i] * .30 * math.sin(a), 3.665, .85 - .28 * math.cos(a)) for a in np.linspace(.1, 2.5, 12)], .020, GOLDF(), None)
        for j in range(8):
            a = .25 + .30 * j
            ball(GOLDF(), None, (.62 + (1, -1)[i] * .30 * math.sin(a), 3.65, .85 - .28 * math.cos(a)), (.060, .012, .028), (0, (1, -1)[i] * (a + .4), 0))
    LE = Lens(back=K.pbr("o_lsk", (.70, .46, .20), .9, emit=(.8, .5, .2), es=.20))
    d = Dab(par=LE.I)
    hb(st, LE.I, (0, .05, -.72), (.80, .20, .24), bevel=.02)
    PG = K.empty("pgn", (1.10, 4.0, 1.47))
    ball(K.pbr("o_pgn", (.40, .36, .28), .8), PG, (0, 0, .13), (.17, .10, .11))
    ball(PETR(), PG, (-.13, 0, .27), (.065, .06, .065))
    K.prim("cone", "pgn", MUST(), PG, loc=(-.215, 0, .26), rot=(0, -PI / 2, 0), radius1=.02, radius2=.003, depth=.06, vertices=10)
    for q in (-1, 1):
        ball(CREAM(), PG, (-.165, q * .045, .29), .020)
        ball(INK(), PG, (-.178, q * .055, .29), .010)
        K.tube("pgn", [(0, q * .04, .04), (0, q * .04, -.01)], .010, S0.TOM(), PG)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .34, .60))
        LE.put(Vector((-1.9, 3.2, .9)).lerp(Vector((.52, 3.25, 1.62)), k), lerp(.45, .62, k), (0, .25 * (1 - k), 0))
        d.put(t, (.0, .05, -.48), .0, up=1., wave=1., look=(-.1, .1), wide=1.1, brow=.4, s=.88, blink=lt - 2.3, nod=-.05)
        PG.rotation_euler = (0, .18 * math.sin(PI * seg(u, .70, .90)), 0)
        z.location = (-.68, 3.45, 0)
        s = 1 - ease(seg(u, .28, .38))
        zi(T, t, z, (lerp(.52, .44, s), lerp(-.18, -.26, s), lerp(1.22, 1.40, s), .1, .3 + .4 * s), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.12, .50, s), pitch=-.02, brows=.8, blink=lt - 1.1)
        dolly(u, (-.35, -.35, 1.20), (.25, .25, 1.40), (.05, 4.0, 1.20), (.08, 4.0, 1.30), 28, (.04, -.04))
        return {}
    return anim


def s_shame(S, T):
    """Back in the ring: Burghi in the empty light, takes off the hat, hides his face in it, only the eyes come up over the rim; Dabdoub goes to him and pats his wheel; Burghi gives him the hat: far too large, it falls over him and walks off."""
    P.air("tent46", 1.05)
    tent()
    b = master(hat_=False)
    d = Dab()
    HT = K.empty("hts", (0, 0, 0))
    tophat(HT, 1.12)
    sp = spot(None, (-.20, 3.35, .02), 1.05, .03)
    assert sp
    keylight(1.15, (0, 2.8, 1.3))
    gv = .58

    def anim(t, lt, u):
        k = ease(seg(u, .04, .16))
        o = ease(seg(u, .34, .44))
        g = ease(seg(u, gv - .06, gv + .10))
        w = seg(u, gv + .14, 1.)
        fc = Vector((-.42, 2.86, 1.30 - .20 * o))
        a = Vector((-.45, 3.24, 1.72)).lerp(fc, k)
        dx = lerp(1.5, .42, ease(seg(u, .10, .40))) + .55 * w
        e = Vector((dx - .02, 3.10, .10 + .03 * abs(math.sin(9 * t)) * (w > 0)))
        HT.location = a.lerp(e, g) + Vector((0, 0, .25 * math.sin(PI * g)))
        HT.rotation_euler = (lerp(lerp(-.1, 1.15, k), 0, g), .10 * math.sin(9 * t) * (w > 0), 0)
        HT.scale = (lerp(1, 1.45, g),) * 3
        up = ease(seg(u, .38, .46)) * (1 - g)
        d.put(t, (dx, 3.12, .02), lerp(.95, .0, seg(u, .38, .46)), walk=1. if u < .40 or w > 0 else 0., up=.75 * up, wave=1. * up, look=(-.6, .3), wide=1.1, brow=.6, s=.62 * (1 - .15 * g), blink=lt - 1.6)
        bu(T, t, lt, b, -.45, 3.3, lerp(.0, .55, g), look=(lerp(.35, .7, g), lerp(.1, -.6, g)), wide=lerp(1.25, 1.0, g), brow=lerp(1.4, .5, g), tilt=.08, nod=lerp(.10, .06, g), arms=(lerp(2.1, 1.4, g), lerp(2.1, 1.7, g)), blink=lt - 1.2)
        dolly(u, (.35, .40, 1.40), (-.05, .70, 1.10), (-.02, 3.6, 1.05), (.08, 3.6, .95), 28, (-.04, .04))
        return {}
    return anim
