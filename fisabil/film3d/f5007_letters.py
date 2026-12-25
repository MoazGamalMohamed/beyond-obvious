"""FILM 50, scene 7: two small letters.

Lines: 0 B did nobody doubt it?! | 1 Z oh yes! beside it they wrote two small letters! | 2 B this is a secret! what do the two letters say? | 3 Z they say: its existence is doubtful! | 4 B and the seller told me nothing! | 5 Z then pilots from France searched for it, and did not find it! | 6 B and so its story ended! | 7 Z they wiped it from the charts of the ships... and forgot the other maps! | 8 B a whole island lives because somebody forgot to wipe it out!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, ziad
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "Boating NZ"), (3, 3, "Boating NZ"), (5, 5, "Wikipedia"), (7, 7, "phys.org")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_shout)), dict(t0=w(1) - .3, f=live(s_letters)), dict(t0=w(2) - .3, f=live(s_secret)), dict(t0=w(3) - .3, f=live(s_doubt)),
            dict(t0=w(4) - .3, f=live(s_smallprint)), dict(t0=w(5) - .3, f=live(s_pilots)), dict(t0=w(6) - .3, f=live(s_end)), dict(t0=w(7) - .3, f=live(s_eraser)),
            dict(t0=w(8) - .3, f=live(s_survivor))]


def s_shout(S, T):
    """A canyon between two walls of rolled-up maps, a hundred paper mouths; Burghi stands at the bottom with a brass funnel and shouts his question up; the rolls lean out one by one, and shut themselves again; an echo of paper."""
    P.air("room50", 1.45)
    hb(O.WOOD(0), None, (0, 8, -.06), (5, 9, .05), bevel=0)
    RL_ = []
    r = random.Random(17)
    cs = (PAP(), IVOR(), MUST(), PAP(), OLIV(), PAP())
    for q in (-1, 1):
        for i in range(11):
            for j in range(11):
                y, z_ = 4.2 + .92 * i, .28 + .46 * j
                E = K.empty("rol", (q * 2.35, y + .2 * (j % 2), z_))
                m = cs[r.randrange(6)]
                cyl(m, E, (0, 0, 0), .19, .9, (0, PI / 2, 0), n=24)
                cyl(INK(), E, (-q * .455, 0, 0), .115, .012, (0, PI / 2, 0), n=20)
                ring(m, E, (-q * .455, 0, 0), .15, .035, (0, PI / 2, 0))
                RL_.append((E, q, i, j, r.random()))
    for q in (-1, 1):
        hb(K.pbr("a_hw", (.16, .085, .035), .85, bump=.3, bscale=5), None, (q * 3.1, 9, 2.6), (.3, 6.5, 2.8), bevel=0)
    ball(glow("a_far", (1, .74, .36), 1.0), None, (0, 16.5, 4.2), 1.5)
    b = owner()
    FN = K.empty("fun", (0, 0, 0))
    K.prim("cone", "fun", BRAS(), FN, loc=(0, 0, .26), radius1=.05, radius2=.22, depth=.44, vertices=50)
    CH = Chair()
    keylight(1.3, (0, 2.6, 2.4))

    def anim(t, lt, u):
        w = lt * 6.5
        for E, q, i, j, p in RL_:
            d = i * .6 + j
            k = max(0, 1 - abs(w - 3 - d) / 2.2) if u < .7 else 0
            k += max(0, 1 - abs((u - .72) * 40 - (10 - j)) / 2.) * .5
            E.location.x = q * (2.35 - .34 * k)
            E.rotation_euler = (0, 0, .25 * k * math.sin(9 * t + 6 * p))
        sh = seg(u, .02, .12)
        bu(T, t, lt, b, .1, 5.4, .5 * math.sin(1.4 * t), z=.06 * abs(math.sin(6 * t)), look=(.2, .95), wide=1.3, brow=1.0, tilt=.08 * math.sin(3 * t), nod=-.25 * sh, arms=(2.2, 1.3), blink=lt - 1.9)
        FN.location = (.02, 5.02, 1.12 + .06 * abs(math.sin(6 * t)))
        FN.rotation_euler = (.55 + .06 * math.sin(20 * t) * (T.amp(t, "B") > .1), .25 * math.sin(1.4 * t), 0)
        CH.put((.12, 5.75, .85), PI / 2, .95, .85, (0, -PI / 2 - .1))
        dolly(u, (.35, 1.3, 3.6), (-.35, 1.0, 1.0), (.05, 5.8, 1.45), (.05, 6.4, 2.05), lerp(24, 20, u), (.06, -.06))
        return {}
    return anim


def s_letters(S, T):
    """A brass microscope as tall as a lighthouse slides along the coast of the paper island: in the circle of its lens two little letters stand up, E and D, stretch, dust themselves off and bow; Ziad turns the wheel."""
    P.air("map50", 1.2)
    SK = mapsky(24., 67)
    hb(CHRT(), None, (0, 7.6, -.04), (8, 5, .03), bevel=0)
    for i in range(10):
        hb(PETR(), None, (-7.2 + 1.6 * i, 7.6, -.008), (.008, 5, .002), bevel=0)
    Land(None, (-1.55, 8.1, 0), 4.6, 3.2, 0, lines=3)
    MS = K.empty("mic", (0, 0, 0))
    ring(BRAS(), MS, (0, 0, .95), 1.02, .085)
    cyl(K.pbr("a_len", (.90, .92, .74), .03, alpha=.07, coat=1.), MS, (0, 0, .95), 1.0, .03, n=80)
    for k in range(3):
        a = 2 * PI * k / 3 + .5
        K.tube("mil", [(1.05 * math.cos(a), 1.05 * math.sin(a), .95), (1.25 * math.cos(a), 1.25 * math.sin(a), 0)], .045, O.WOOD(1), MS)
    K.tube("mit", [(-1.02, .3, .95), (-1.35, .5, 1.6), (-1.0, .4, 2.5), (-.3, .1, 2.75)], .07, BRAS(), MS)
    cyl(BRAS(), MS, (-.10, 0, 2.55), .24, .62, (0, .25, 0), n=50)
    cyl(LEATHER(), MS, (-.03, 0, 2.82), .20, .28, (0, .25, 0), n=50)
    LT = []
    for i, c in enumerate("ED"):
        E = K.empty("let", (0, 0, 0))
        U.number(c, .62, S0.TOM(), E, (0, 0, .33), ext=.07)
        e = Eyes(E, (0, -.11, .50), .62, .09)
        am = [K.tube("lar", [(q * .20, 0, .30), (q * .34, -.02, .20), (q * .36, -.04, .08)], .018, INK(), E) for q in (-1, 1)]
        ball(S0.TOM(), None, (0, 0, -9), .03)
        LT.append((E, e, am, i))
    DT = [ball(S0.TOM(), None, (0, 0, -9), .045) for _ in range(2)]
    z = ziad((0, 0, 0))
    WL = K.empty("wll", (0, 0, 0))
    ring(S0.TOM(), WL, (0, 0, 0), .20, .025, (PI / 2, 0, 0))
    for k in range(4):
        hb(BRAS(), WL, (0, 0, 0), (.19, .012, .012), (0, PI * k / 4, 0), bevel=0)
    keylight(1.2, (0, 2.8, 1.8))

    def anim(t, lt, u):
        SK(t)
        x = lerp(-2.4, .55, ease(seg(u, 0, .34)))
        MS.location = (x, 6.5, 0)
        up = ease(seg(u, .36, .54))
        bw = math.sin(PI * seg(u, .74, .90))
        for E, e, am, i in LT:
            E.location = (.25 + .62 * i, 6.35, .0)
            E.rotation_euler = (-(1 - up) * 1.45 + .55 * bw, .10 * math.sin(7 * t + i) * seg(u, .54, .6) * (1 - bw), 0)
            E.scale = (1, 1, 1 + .18 * math.sin(PI * seg(u, .54, .66)))
            e.put((.3 - .6 * i, .4 * (1 - bw)), .9 * max(.1, up) + .1, lt - .6 * i, .8)
            DT[i].location = (.52 + .62 * i, 6.30, .05)
        zx = x - 1.75
        z.location = (zx, 5.5, 0)
        s = 5 * t * (u < .4)
        zi(T, t, z, (.42 + .12 * math.sin(s), -.32, 1.12 + .12 * math.cos(s), .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=.10, lean=.10, brows=.8, blink=lt - 1.3)
        WL.location, WL.rotation_euler = (zx + .44, 5.12, 1.12), (0, -s, 0)
        dolly(u, (-1.35, .9, 2.2), (.55, 1.35, 1.75), (-1.35, 6.2, 1.05), (.45, 6.2, .62), lerp(23, 34, u), (.04, -.05))
        return {}
    return anim


def s_secret(S, T):
    """A spy scene: a street lamp in a harbour at night, two silhouettes with turned-up collars; the letters E and D themselves in little hats stand under it; Burghi creeps from barrel to barrel, his chair as a screen before him, and holds an ear funnel to them."""
    P.air("nite50", 1.5)
    stars(150, 41, (20, 32))
    cobbles((12, 10), 3.0, (.17, .15, .09))
    street(9.4, 9, 11, -5.6, 1.25, 1.1)
    cyl(INK(), None, (.75, 6.6, 1.35), .045, 2.7)
    K.tube("lmp", [(.75, 6.6, 2.7), (.70, 6.5, 2.9), (.45, 6.3, 2.92)], .035, INK(), None)
    ball(glow("a_lm3", (1, .76, .38), 2.2), None, (.42, 6.28, 2.80), .12)
    L_ = K.light("SPOT", (.42, 6.2, 2.75), 420, (1, .78, .42), .1)
    L_.data.spot_size, L_.data.spot_blend = 1.5, .6
    LT = []
    for i, c in enumerate("ED"):
        E = K.empty("let", (0, 0, 0))
        U.number(c, .85, (S0.TOM(), MUST())[i], E, (0, 0, .46), ext=.09)
        e = Eyes(E, (0, -.13, .68), .72, .10)
        H_ = K.empty("lht", (0, 0, .93), E)
        cyl(INK(), H_, (0, 0, 0), .27, .02, n=40)
        cyl(INK(), H_, (0, 0, .10), .17, .18, n=40)
        for q in (-.12, .12):
            K.tube("lgg", [(q, 0, .12), (q, 0, .02)], .022, INK(), E)
        LT.append((E, e, H_, i))
    for x, y in ((-2.6, 5.3), (-1.35, 5.0)):
        V.lathe("brl", [(0, 0), (.27, 0), (.35, .34), (.27, .70), (0, .70)], O.WOOD(1), None, n=30).location = (x, y, 0)
        for h in (.14, .56):
            ring(BRAS(), None, (x, y, h), .32, .016)
    b = owner()
    CH = Chair()
    EF = K.empty("efn", (0, 0, 0))
    K.prim("cone", "efn", BRAS(), EF, rot=(0, PI / 2, 0), radius1=.02, radius2=.16, depth=.40, vertices=40)
    keylight(.95, (0, 2.6, 1.8))

    def anim(t, lt, u):
        s = seg(u, .04, .56)
        st = min(1, 2 * s) if s < .5 else 1 + min(1, 2 * (s - .5))
        k = ease(min(1, st)) + ease(max(0, st - 1))
        x = lerp(-3.3, -.55, k / 2)
        hop = abs(math.sin(PI * k))
        for E, e, H_, i in LT:
            q = 1 - 2 * i
            no = seg(u, .72, .78)
            E.location = (.30 + .85 * i, 6.35, .03 * abs(math.sin(4 * t + i)))
            E.rotation_euler = (0, q * .12 * (1 - no) + .02 * math.sin(3 * t), 0)
            e.put((q * .7 * (1 - no) - .8 * no, .0), .7 + .5 * no, lt - .9 * i, -.3 + 1.2 * no)
            H_.location.z = .93 + .12 * math.sin(PI * seg(u, .72, .80))
        lo = 1 - seg(u, .52, .60)
        bu(T, t, lt, b, x, 5.65, .55, z=-.0 + .05 * hop, look=(.85, .2), wide=1.0 + .3 * hop, brow=.3 + .7 * (1 - lo), tilt=.20 * (1 - lo), arms=(1.7, 1.5), blink=lt - 1.7)
        CH.put((x + .52 - .1 * (1 - lo), 5.35, .02), .1, .95, .92 - .1 * (1 - lo), (0, -PI / 2 + .1))
        EF.location = (x + .40, 5.55, 1.15) if lo < .5 else (0, 0, -9)
        dolly(u, (-1.4, .75, .85), (.35, .95, 1.35), (-.95, 5.9, .95), (.15, 5.9, 1.02), lerp(23, 26, u), (-.06, .04))
        return {}
    return anim


def s_doubt(S, T):
    """Ziad pulls a string: the two letters unfold like a banner; in the same moment the paper island behind them becomes see-through, flickers like a bad lamp, puts up its shoulders; its palm is only a dashed line now."""
    P.air("eve50", 1.35)
    SK = mapsky(24., 71, warm=True)
    Se = Sea(.7, (1.5, 22), (-13, 13))
    I_ = isle(None, (.95, 7.8, 0), 1.9, 2, False)
    a, r = M0.coast(2, 60)
    DS = []
    pr = []
    for k in range(2):
        pr += [((-.30, .42)[k] * 1.9 + .95 + 1.9 * .16 * (i / 9) ** 2, 7.75, 1.9 * (.20 + .92 * i / 9)) for i in range(10)]
    pr += [(.95 + 1.9 * 2.2 * r[i] * math.cos(a[i]), 7.8 + 1.9 * .62 * 2.2 * r[i] * math.sin(a[i]), .10) for i in range(0, 60, 2)]
    pr += [(.95 + 1.35 * math.cos(PI * i / 12), 7.75, .05 + .55 * math.sin(PI * i / 12)) for i in range(1, 12)]
    for p in pr:
        DS.append((ball(glow("a_dsh", (1, .20, .05), 1.2), None, p, .040), p))
    EY = Eyes(None, (.95, 6.55, .42), 1.35, .16)
    z = ziad((0, 0, 0))
    B_ = Y0.Boat(False, False)
    LT = []
    for i, c in enumerate("ED"):
        E = K.empty("let", (0, 0, 0))
        U.number(c, .85, S0.TOM(), E, (0, 0, .27), ext=.06)
        LT.append((E, i))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        fl = seg(u, .30, .42)
        on = 1 if fl <= 0 else (math.sin(23 * t) + math.sin(37 * t) > 0) if u < .62 else 0
        I_.location.z = .0 if on else -9
        for o, p in DS:
            o.location = (p[0], p[1], p[2] + .02 * math.sin(3 * t + p[0])) if fl > 0 else (0, 0, -9)
        EY.E.location = (.95, 6.60, .46 + .04 * math.sin(2 * t) + .10 * seg(u, .62, .70))
        EY.put((-.7, .3 * math.sin(2 * t)), .8 + .4 * fl, lt - 1., 1.0)
        h = float(Se.h(-1.6, 5.0, t))
        B_.put(t, (-1.55, 5.0, h + .02), .08, 1, 0, .05)
        z.location = (-1.75, 4.95, h + .13)
        pl = ease(seg(u, .16, .30))
        zi(T, t, z, (.44, -.34, lerp(1.45, 1.10, pl), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60 - .5 * seg(u, .74, .82), pitch=.0, lean=.03, brows=.9, blink=lt - 1.5)
        for E, i in LT:
            q = ease(seg(u, .08 + .05 * i, .22 + .05 * i))
            E.location = (-.45 + .72 * i, 5.6, 1.62 + .06 * math.sin(3 * t + i) + 1.2 * (1 - q))
            E.rotation_euler = (0, .10 * math.sin(4 * t + i), 0)
            E.scale = (max(.01, q),) * 3
        dolly(u, (-.95, .15, 1.0), (.75, .35, 1.55), (-.25, 6.2, 1.05), (.10, 6.2, 1.02), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_smallprint(S, T):
    """The deed grows: Burghi pulls at its lower edge, and out comes more paper, with smaller and smaller lines, metre after metre, down the stairs, round a lamp, over a sleeping cat; at the very end the two letters, tiny."""
    P.air("map50", 1.2)
    SK = mapsky(24., 73)
    ST = [hb(O.WOOD(i % 2), None, (0, 9.2 - .75 * i, 1.55 - .28 * i), (3.4, .40, .14), bevel=.02) for i in range(6)]
    hb(PAP(), None, (0, 4, -.06), (7, 2.4, .05), bevel=0)
    D = deed(None, (0, 0, 0), 1.25)
    n = 60
    PA = K.mesh("ppr", np.zeros((n * 2, 3)), OK.grid(n, 2), IVOR(), None)
    LN = [hb(INK(), None, (0, 0, -9), (1, 1, 1), bevel=0) for _ in range(54)]
    b = owner()
    CT = K.empty("cat", (-.95, 4.75, .02))
    ball(COPP(1), CT, (0, 0, .15), (.34, .22, .17))
    ch = K.empty("cth", (-.30, -.05, .20), CT)
    ball(COPP(1), ch, (0, 0, 0), (.15, .14, .13))
    for q in (-1, 1):
        K.prim("cone", "cer", COPP(1), ch, loc=(q * .085, 0, .13), radius1=.05, radius2=.005, depth=.10, vertices=16)
        hb(INK(), ch, (q * .055, -.135, .02), (.028, .004, .005), (0, q * .3, 0), bevel=0)
    TL = K.tube("ctl", [(0, 0, 0)] * 2 + [(0, 0, .1 * k) for k in range(6)], .045, COPP(1), CT)
    EE = K.empty("edd", (0, 0, 0))
    U.number("E.D.", .13, S0.TOM(), EE, (0, 0, 0), (0, 0, 0), ext=.006)
    keylight(1.2, (0, 2.8, 1.8))
    assert ST and D

    def path(s):
        """The paper hangs from the deed at the top of the stairs and runs down: s 0..1 -> (x, y, z)."""
        y = lerp(8.55, 3.85, s)
        i = (9.2 + .375 - y) / .75
        j = min(5, int(i))
        f = i - j
        z_ = 1.55 - .28 * j + .165 + (.28 * (1 - seg(f, .04, .14)) if j else 0) if y > 5.02 else max(.02, .31 * (1 - seg(5.02 - y, .0, .12)))
        return (.55 * math.sin(2.6 * s * PI) * s + .15, y, z_ + .02)

    def anim(t, lt, u):
        SK(t)
        e = ease(seg(u, .12, .82))
        q = np.linspace(0, max(.02, e), n)
        P_ = np.array([path(k) for k in q])
        w = .34
        A.put(PA, np.stack([np.concatenate([P_[:, 0] - w, P_[:, 0] + w]), np.tile(P_[:, 1], 2), np.tile(P_[:, 2], 2)], -1))
        for i, o in enumerate(LN):
            s = (i + .5) / 54
            if s < e:
                p = path(s)
                k = 1 - .75 * s
                o.location = (p[0] - .03 * (i % 3), p[1], p[2] + .012)
                o.scale = (.29 * (1 - .25 * ((i * 7) % 3) / 2), .016 * k, .002)
            else:
                o.location = (0, 0, -9)
        p = path(max(.02, e - .01))
        EE.location = (p[0], p[1] + .10, p[2] + .02) if u > .78 else (0, 0, -9)
        bx, by = lerp(1.0, 1.35, u), max(4.4, p[1] - .1)
        D.location = (.15, 8.55, 2.28)
        bu(T, t, lt, b, bx, by, -.65, z=max(0, p[2] - .05) * (by > 4.9), look=(-.6, -.75), wide=1.2 + .2 * u, brow=lerp(.4, -.9, seg(u, .3, .5)), tilt=.12 * math.sin(9 * t) * (u < .82), arms=(1.4, 1.6 + .3 * math.sin(9 * t) * (u < .82)), blink=lt - 1.2)
        ch.rotation_euler = (0, 0, .10 * math.sin(1.5 * t))
        CT.scale = (1, 1, 1 + .05 * math.sin(2 * t))
        A.pts(TL, [(.30 + .10 * k * (1 - .06 * k), .03 * k, .08 + .012 * k * k + .05 * math.sin(2 * t + .6 * k)) for k in range(8)])
        cam((lerp(.6, -.35, u), lerp(1.6, .7, u), lerp(3.2, 2.0, u)), (.2, lerp(7.4, 4.9, ease(u)), lerp(1.75, .42, ease(u))), lerp(24, 26, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pilots(S, T):
    """Three paper aeroplanes with mustard wings fly in a line over the sea; their pilots with scarves and goggles look down, left, right; below, the tomato outline of the island lies on the water; the first plane drops a buoy into the middle: plop, only water."""
    P.air("sea50", 1.25)
    SK = mapsky(24., 79)
    Se = Sea(.7, (1, 22), (-14, 14), (100, 70), K.pbr("a_wtc", (.045, .20, .165), .35, bump=.4, bscale=9, coat=.3))
    a, r = M0.coast(0, 100)
    LN = K.tube("lin", [(0, 0, k * .01) for k in range(101)], .045, S0.TOM(), None)
    PL_ = []
    for i in range(3):
        G_ = K.empty("pln", (0, 0, 0))
        plane(G_, (0, 0, 0), (1.7, 1.25, 1.25)[i], 0.)
        PL_.append((G_, i))
    BY = K.empty("buy", (0, 0, 0))
    ball(S0.TOM(), BY, (0, 0, 0), .16)
    ring(IVOR(), BY, (0, 0, 0), .158, .022)
    cyl(BRAS(), BY, (0, 0, .24), .012, .26)
    hb(MUST(), BY, (.08, 0, .33), (.08, .005, .045), bevel=.003)
    RI = [ring(IVOR(), None, (0, 0, -9), .3, .010) for _ in range(3)]
    b = owner()
    CH = Chair()
    B_ = Y0.Boat(False, False)
    keylight(1.2, (0, 2.8, 2.4))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        x, y = .7 + 3.6 * r * np.cos(a) / .46 * .6, 7.4 + 1.75 * r * np.sin(a) / .46 * .8
        p = [tuple(v) for v in np.stack([x, y, Se.h(x, y, t) + .035], -1)]
        A.pts(LN, p + [p[0]])
        for G_, i in PL_:
            q = lerp(-4.6, 5.2, u) - (0, 2.1, 2.3)[i]
            G_.location = (q, (6.6, 8.2, 5.7)[i], 2.35 + .12 * math.sin(1.8 * t + i) + .35 * (i == 1))
            G_.rotation_euler = (.16 * math.sin(1.5 * t + i), 0, 0)
        d = seg(u, .50, .66)
        h = float(Se.h(.75, 7.0, t))
        BY.location = (.75, 6.7, lerp(2.15, h + .05, d * d)) if d > 0 else (0, 0, -9)
        BY.rotation_euler = (0, .25 * math.sin(3 * t) if d >= 1 else 0, 0)
        for i, o in enumerate(RI):
            e = (.7 * t + i / 3) % 1
            o.location = (.75, 6.7, h + .02) if d >= 1 else (0, 0, -9)
            o.scale = (.5 + 2.2 * e, .5 + 2.2 * e, 1 - e)
        hb_ = float(Se.h(-1.5, 4.7, t))
        B_.put(t, (-1.75, 4.8, hb_ + .02), .15, 1, 0, .05)
        bu(T, t, lt, b, -1.35, 4.7, -.5 + .9 * u, z=hb_ + .15, look=(lerp(-.6, .7, u), .9), wide=1.3, brow=1.1, tilt=.08 * math.sin(3 * t), arms=(2.5 + .25 * math.sin(9 * t), 1.6), blink=lt - 2.1)
        CH.put((-1.85, 5.0, hb_ + .70), PI / 2, .95, .85, (0, -PI / 2 - .15))
        dolly(u, (-.95, .1, 1.35), (.65, -.15, 2.05), (-.75, 6.5, 1.65), (.55, 6.5, 1.25), lerp(22, 21, u), (.06, -.05))
        return {}
    return anim


def s_end(S, T):
    """A tiny theatre: tomato curtains close over the island, the word END in brass lights; Burghi in the front row claps, wipes an eye, folds his chair and wants to leave; behind the curtain two feet of a palm still show."""
    P.air("nite50", 1.4)
    hb(O.WOOD(0), None, (0, 7.6, .26), (3.4, 1.6, .30), bevel=.02)
    hb(O.WOOD(1), None, (0, 4, -.06), (8, 3, .05), bevel=0)
    hb(PETR(), None, (0, 9.4, 2.2), (6, .1, 2.6), bevel=0)
    for q in (-1, 1):
        hb(BRAS(), None, (q * 3.1, 6.2, 1.9), (.18, .18, 1.9), bevel=.05)
    hb(BRAS(), None, (0, 6.2, 3.62), (3.3, .20, .26), bevel=.05)
    for i in range(15):
        ball(glow("a_bul", (1, .76, .38), 1.8), None, (-2.94 + .42 * i, 5.98, 3.62), .05)
    I_ = isle(None, (0, 7.6, .56), 1.6, 2, True)
    ga, gz = np.meshgrid(np.linspace(0, 1, 50), np.linspace(0, 1, 6))
    CU = [K.mesh("cur", np.zeros((300, 3)), OK.grid(50, 6), S0.TOM(), None) for _ in range(2)]
    for c in CU:
        c.modifiers.new("s", "SOLIDIFY").thickness = .02
    b = owner()
    CH = Chair()
    for i in range(5):
        hb(LEATHER(), None, (-2.6 + 1.3 * i + (.0 if i < 3 else .3), 3.9, .30), (.40, .10, .42), bevel=.08)
    TR = palm(None, (.55, 6.32, .56), .55, .14, 4)
    keylight(1.0, (0, 2.6, 2.))
    L_ = K.light("SPOT", (0, 4.2, 4.2), 380, (1, .84, .54), .2)
    L_.rotation_euler = (.72, 0, 0)
    assert I_ and TR

    def anim(t, lt, u):
        c = ease(seg(u, .04, .50))
        for q, o in zip((-1, 1), CU):
            w = lerp(.75, 3.05, c)
            x = q * (3.0 - w * (1 - ga))
            y = 6.45 + .09 * np.sin(ga * (26 - 6 * c)) + .03 * np.sin(5 * ga + 3 * t)
            A.put(o, np.stack([x, y, .56 + 2.85 * gz], -1).reshape(-1, 3))
        cl = u < .62
        s = math.sin(16 * t)
        lv = ease(seg(u, .66, .92))
        bu(T, t, lt, b, lerp(-.75, -2.2, lv), 4.75, lerp(PI * .80, PI * .5, lv) + .2 * math.sin(2 * t), z=.08 * abs(math.sin(6 * t)) * (not cl) + .02, look=(.3, .5), wide=1.0, brow=.8, tilt=.08 * math.sin(3 * t) - .12 * lv, arms=(1.7 + .22 * s * cl, 1.7 + .22 * s * cl), blink=lt - 1.1)
        CH.put((lerp(-.75, -1.85, lv), 4.55, .75), PI / 2, .95, .85, (0, -PI / 2 + .1))
        TR.rotation_euler = (0, .10 * math.sin(6 * t) * (u > .6), 0)
        dolly(u, (.75, .75, 1.35), (-.45, 1.05, 1.65), (.05, 6.0, 1.55), (-.10, 6.0, 1.50), lerp(24, 23, u), (.05, -.04))
        return {}
    return anim


def s_eraser(S, T):
    """A giant eraser of cream rubber on wheels rolls over the ship's chart and takes the island away, crumbs fly; Ziad drives it like a street roller; on the tables behind, a dozen other charts hide their islands behind their corners and whistle."""
    P.air("room50", 1.35)
    room(1, 9.2, 47)
    hb(CHRT(), None, (0, 6.0, .02), (3.1, 1.35, .02), bevel=0)
    hb(PAP(), None, (0, 6.0, .005), (3.25, 1.5, .02), bevel=0)
    a, r = M0.coast(0, 60)
    IS = K.mesh("isl", np.zeros((60, 3)), [tuple(range(60))], SND(), None, smooth=False)
    OL = K.tube("iol", [(0, 0, k * .1) for k in range(61)], .022, S0.TOM(), None)
    ER = K.empty("era", (0, 0, 0))
    hb(IVOR(), ER, (0, 0, .55), (.62, .72, .34), bevel=.10)
    hb(PETR(), ER, (-.26, 0, .55), (.30, .74, .36), bevel=.04)
    cyl(IVOR(), ER, (.48, 0, .25), .24, 1.40, (PI / 2, 0, 0), n=50)
    for q in (-1, 1):
        ring(INK(), ER, (-.38, q * .74, .20), .16, .05, (PI / 2, 0, 0))
    cyl(BRAS(), ER, (-.05, -.1, 1.06), .022, .5, (0, .35, 0))
    ring(BRAS(), ER, (.04, -.1, 1.30), .17, .020, (0, .35, 0))
    z = ziad((0, 0, 0))
    CB = [(ball(IVOR(), None, (0, 0, -9), .03), i) for i in range(34)]
    CS = []
    for i in range(6):
        c = Chart(1.15, .85, 0, i + 50)
        e = Eyes(c.B, (0, -.05, .20), .95, .12)
        fl = hb(PAP(), c.B, (.10, -.035, -.02), (.36, .006, .21), bevel=0)
        CS.append((c, e, fl, -3.4 + 1.36 * i, i))
    keylight(1.25, (0, 2.6, 2.))

    def anim(t, lt, u):
        x = lerp(-2.9, 2.3, seg(u, .02, .62))
        ec = x + .50
        X, Y = .35 + 1.75 * r * np.cos(a) / .46, 6.0 + .82 * r * np.sin(a) / .46
        Xc = np.maximum(X, ec)
        fa = ec > .35 + 1.75 * r.max() / .46
        A.put(IS, np.stack([Xc, Y, 0 * a + (.048 if not fa else -9)], -1))
        A.pts(OL, [tuple(v) for v in np.stack([np.append(Xc, Xc[0]), np.append(Y, Y[0]), np.full(61, .055 if not fa else -9.)], -1)])
        ER.location = (x, 6.0, .02 + .01 * abs(math.sin(20 * t)) * (u < .62))
        zb = .72
        z.location = (x - .28, 5.98, zb + .15)
        zi(T, t, z, (.30, -.14, .62 + .02 * math.sin(20 * t), .1, .1), (-.02, -.20, .62 + .02 * math.sin(20 * t), .1, .1), 1, yaw=.55 - .7 * seg(u, .66, .76), pitch=.10, lean=.05, brows=.7, blink=lt - 1.5)
        for o, i in CB:
            rr = random.Random(i)
            e = (1.1 * t + rr.random()) % 1
            o.location = (ec - .1 - .8 * e * rr.random(), 5.3 + 1.4 * rr.random() - .5 * e, .06 + .9 * e - 1.0 * e * e) if u < .62 else (rr.uniform(-1.6, 2.0), 5.0 + 2 * rr.random(), .05)
            o.scale = (.018 + .022 * rr.random(), .015, .014)
        for c, e, fl, cx, i in CS:
            hi = seg(u, .60 + .02 * i, .68 + .02 * i)
            c.put((cx, 8.4, 1.25 + .25 * (i % 2) + .04 * abs(math.sin(5 * t + i)) * hi), (0, .05 * math.sin(3 * t + i), -.05 * cx), 1.)
            e.put((max(-1, min(1, .5 * (x - cx))) * (1 - hi) + (.9 if i % 2 else -.9) * hi, -.4 + 1.2 * hi), 1.1 - .3 * hi, lt - .7 * i, 1.0)
            fl.scale = (max(.001, hi), 1, 1)
        dolly(u, (-.95, .55, 1.85), (.75, .75, 2.25), (-.75, 6.3, .95), (.35, 6.9, 1.05), lerp(23, 21, u), (.05, -.05))
        return {}
    return anim


def s_survivor(S, T):
    """On the empty sea of paper one last small island peeps out from under a coffee cup; Burghi lifts the cup: it blinks into the light, waves a palm leaf, and slips under his hat; he looks left, right, whistles."""
    P.air("map50", 1.25)
    SK = mapsky(24., 83)
    hb(CHRT(), None, (0, 8, -.04), (9, 6, .03), bevel=0)
    for i in range(12):
        hb(PETR(), None, (-7.7 + 1.4 * i, 8, -.008), (.007, 6, .002), bevel=0)
    for i in range(8):
        hb(PETR(), None, (0, 3 + 1.4 * i, -.008), (9, .007, .002), bevel=0)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(.40, 0), (.44, .02), (.42, .50), (.30, .78), (.26, .82), (0, .82)], IVOR(), CP, n=70)
    ring(S0.TOM(), CP, (0, 0, .10), .435, .02)
    K.tube("cup", [(.41, 0, .18), (.62, 0, .22), (.62, 0, .48), (.38, 0, .54)], .045, IVOR(), CP)
    I_ = isle(None, (0, 0, 0), .42, 1)
    EY = Eyes(I_, (0, -.72, .30), 1.7, .17)
    b = owner(hat=False)
    HT = K.empty("hat", (0, 0, 0))
    m = K.pbr("a_stw", (.62, .42, .16), .9, bump=2., bscale=26)
    V.lathe("sth", [(.40, -.01), (.40, .01), (.225, .025), (.205, .17), (.18, .19), (0, .195)], m, HT, n=70)
    V.lathe("sth", [(.228, .02), (.235, .03), (.222, .085), (.21, .085)], S0.TOM(), HT, n=70)
    CH = Chair()
    keylight(1.2, (0, 2.8, 1.7))

    def anim(t, lt, u):
        SK(t)
        li = ease(seg(u, .20, .36))
        jp = seg(u, .56, .72)
        wh = seg(u, .76, .82)
        CP.location = (lerp(.75, 1.25, li), 5.0 + .2 * li, .02 + .75 * math.sin(PI * min(1, li * .9)) * (li < .98) + .10 * (li >= .98) * 0)
        CP.rotation_euler = (0, .55 * math.sin(PI * li), 0)
        bx = -.45
        tp = Vector((bx + .02, 4.95, 1.42))
        p0 = Vector((.75, 5.0, .03))
        q = p0.lerp(tp, ease(jp)) + Vector((0, 0, 1.0 * math.sin(PI * jp)))
        I_.location = q + Vector((0, 0, .02 * abs(math.sin(6 * t)) * (li > .5) * (jp <= 0)))
        s = .42 * (1 - .25 * jp) if li > .0 else .36
        I_.scale = (s, s, s * (1 + .15 * math.sin(9 * t) * (0 < jp < 1)))
        I_.rotation_euler = (0, .12 * math.sin(7 * t) * (li > .6), 0)
        if jp >= 1 and wh >= .3:
            I_.location = (0, 0, -9)
        EY.put((-.5, .5 * li), 1.2, lt - .2 if li > .9 else 0.05, 1.0)
        no = .7 * math.sin(3.4 * t) * wh
        b_z = .02
        bu(T, t, lt, b, bx, 4.95, .35 * (1 - wh) + .5 * no, z=b_z, look=(lerp(.8, 0, wh) + .9 * no, lerp(-.4 + .9 * jp, .6, wh)), wide=1.2, brow=lerp(.8, 1.2, wh), tilt=.05 * math.sin(3 * t), arms=(lerp(1.4, 2.0, li) - .6 * jp, lerp(1.4, 2.7, seg(u, .44, .56)) - 1.3 * wh), blink=lt - 2.4)
        up = ease(seg(u, .46, .56)) - ease(seg(u, .74, .80))
        HT.location = (bx - .02 - .42 * up, 4.95 + .02, b_z + 1.51 + .42 * up)
        HT.rotation_euler = (-.06, .10 - .8 * up, .35 * (1 - wh) + .5 * no)
        CH.put((bx - .48, 5.2, .76), PI / 2, .95, .85, (0, -PI / 2 - .15))
        dolly(u, (.85, .65, 1.05), (-.35, .85, 1.45), (.20, 5.0, .75), (-.10, 5.0, 1.05), lerp(26, 29, u), (-.04, .04))
        return {}
    return anim
