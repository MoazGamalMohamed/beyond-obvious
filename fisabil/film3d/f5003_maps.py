"""FILM 50, scene 3: on all the maps.

Lines: 0 B impossible! it is drawn on the great maps! | 1 Z yes, and on the maps of scientists too! | 2 B and on the computer screen, a large dark spot! | 3 Z larger than Manhattan by one and a half times! | 4 B how can all these maps lie together?! | 5 Z that is the question! an island that lived on paper more than a hundred years! | 6 B I want my money! or I want the accused! | 7 Z good! we look for who drew it first! | 8 B and I carry the chair with me! perhaps we find it on the way!"""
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
SOURCES = [(1, 1, "CSIRO"), (2, 2, "CSIRO"), (3, 3, "NPR"), (5, 5, "Eos")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(1) - .3, f=live(s_science)), dict(t0=w(2) - .3, f=live(s_screen)), dict(t0=w(3) - .3, f=live(s_city)),
            dict(t0=w(4) - .3, f=live(s_choir)), dict(t0=w(5) - .3, f=live(s_years)), dict(t0=w(6) - .3, f=live(s_refund)), dict(t0=w(7) - .3, f=live(s_thread)),
            dict(t0=w(8) - .3, f=live(s_walk))]


def s_hall(S, T):
    """A hall of maps: charts roll down one after another from the ceiling, right and left, each with the tomato island; Burghi drives down the middle and points at every one, faster and faster."""
    P.air("room50", 1.3)
    hb(O.WOOD(0), None, (0, 9, -.06), (6, 10, .05), bevel=0)
    for i in range(7):
        ring(BRAS(), None, (0, 4.6 + 1.9 * i, 3.9), .5, .035)
        ball(glow("a_lmp", (1, .74, .36), 1.6), None, (0, 4.6 + 1.9 * i, 3.75), .16)
    for q in (-1, 1):
        hb(K.pbr("a_hw", (.16, .085, .035), .85, bump=.3, bscale=5), None, (q * 3.5, 9, 2.5), (.08, 10, 2.6), bevel=0)
    hb(K.pbr("a_hw", (.16, .085, .035), .85, bump=.3, bscale=5), None, (0, 18.5, 2.5), (4, .1, 2.6), bevel=0)
    CS = [(Chart(2.0, 1.5, 0, i + 1), (-1 if i % 2 == 0 else 1), 4.9 + 1.25 * i, i) for i in range(9)]
    BG = Chart(3.4, 2.5, 0, 12)
    b = owner()
    CH = Chair()
    keylight(1.2, (0, 2.6, 2.2))

    def anim(t, lt, u):
        for c, q, y, i in CS:
            o = O.pop(seg(u, .06 + .075 * i, .20 + .075 * i)) if hasattr(O, "pop") else ease(seg(u, .06 + .075 * i, .18 + .075 * i))
            c.put((q * 2.05, y, 1.95), (0, .03 * math.sin(5 * t + i), -q * .72), 1.0, max(0, 1 - o))
        BG.put((0, 18.2, 2.3), (0, 0, 0), 1., 1 - ease(seg(u, .60, .80)))
        y = lerp(4.0, 8.2, ease(seg(u, .05, .85)))
        s = math.sin(5.5 * t)
        bu(T, t, lt, b, .15 * math.sin(2.7 * t), y, PI * seg(u, .0, .06) + .55 * s * (u < .85), z=.05 * abs(math.sin(9 * t)), look=(s, .5), wide=1.3, brow=1.1, tilt=.12 * s, arms=(1.4 + 1.1 * max(0, s), 1.4 + 1.1 * max(0, -s)), blink=lt - 1.9)
        CH.put((.15 * math.sin(2.7 * t), y - .33, .95), PI / 2, .95, .85, (0, -PI / 2 - .1))
        dolly(ease(u), (.0, .15, 1.1), (.25, 2.7, 1.75), (0, 6.2, 1.5), (0, 12, 1.75), lerp(23, 21, u), (.05, -.05))
        return {}
    return anim


def s_science(S, T):
    """The observatory of the sea: a globe of brass and paper the size of a house opens like an orange; every slice holds the same little island; three scientists hold up their slices, one after another, then all look at each other."""
    P.air("nite50", 1.7)
    room(0, 8.4, 4)
    G_ = K.empty("glo", (0, 6.3, 2.15))
    SL = []
    n = 6
    for k in range(n):
        E = K.empty("sli", (0, 0, 0), G_)
        a, f = np.meshgrid(np.linspace(-PI / n, PI / n, 9), np.linspace(-1.45, 1.45, 24))
        R_ = 1.18
        K.mesh("sli", np.stack([R_ * np.cos(f) * np.sin(a), -R_ * np.cos(f) * np.cos(a), R_ * np.sin(f)], -1).reshape(-1, 3), OK.grid(9, 24), CHRT(), E).modifiers.new("s", "SOLIDIFY").thickness = .05
        for q in (-1, 1):
            K.tube("sli", [(R_ * 1.005 * math.cos(f_) * math.sin(q * PI / n), -R_ * 1.005 * math.cos(f_) * math.cos(PI / n), R_ * 1.005 * math.sin(f_)) for f_ in np.linspace(-1.45, 1.45, 24)], .016, BRAS(), E)
        aa, r = M0.coast(0, 40)
        p = [(.62 * r[i] * math.cos(aa[i]), .30 * r[i] * math.sin(aa[i]) + .15) for i in range(40)]
        p3 = [(1.03 * R_ * math.sin(x) * math.cos(z), -1.03 * R_ * math.cos(x) * math.cos(z), 1.03 * R_ * math.sin(z)) for x, z in p]
        K.mesh("sli", np.array(p3), [tuple(range(40))], SND(), E, smooth=False)
        K.tube("sli", p3 + [p3[0]], .018, S0.TOM(), E)
        SL.append((E, 2 * PI * k / n))
    ball(glow("a_core", (1, .66, .24), 1.3), G_, (0, 0, 0), .55)
    cyl(BRAS(), None, (0, 6.3, .45), .06, .9)
    cyl(O.WOOD(1), None, (0, 6.3, .05), .7, .12)
    fs = [folk("expert1", (-1.75, 5.2, 0), .3, 1.), folk("lady", (1.75, 5.2, 0), -.3, 1.)]
    z = ziad((-.55, 4.75, 0))
    L_ = K.light("POINT", (0, 4.6, 2.6), 55, (1, .80, .46), .2)
    keylight(1.0, (0, 2.6, 1.6))
    assert L_

    def anim(t, lt, u):
        op = ease(seg(u, .10, .40))
        G_.rotation_euler = (.12, 0, .55 * t * (1 - .75 * op))
        for i, (E, a) in enumerate(SL):
            E.rotation_euler = (0, 0, a)
            d = .62 * op * (1 + .10 * math.sin(3 * t + i))
            E.location = (d * math.sin(a), -d * math.cos(a), 0)
        for i, f in enumerate(fs):
            q = 1 - 2 * i
            on = ease(seg(u, .35 + .1 * i, .5 + .1 * i))
            f.pose(t, (q * .7, lerp(.8, .1, on)), 1.0 + .3 * on, .6 + .4 * on, q * .3, 0, .06 * math.sin(2 * t + i), .05, blink=lt - 1.3 * i, a=hnd(1, lerp(.5, 2.0 - i * .9, on), -.25), b=hnd(-1, lerp(.5, 1.1 + i * .9, on), -.25))
        z.location = (-.35, 4.55, 0)
        zi(T, t, z, (.46, -.26, 1.44 + .04 * math.sin(3 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45 * math.sin(1.2 * t), pitch=-.10, lean=.02, brows=.7, blink=lt - 1.4)
        dolly(u, (.95, .2, .95), (-.65, -.1, 1.55), (.0, 5.6, 1.6), (.0, 5.6, 1.55), lerp(22, 23, u), (-.05, .04))
        return {}
    return anim


def s_screen(S, T):
    """An old brass computer with a glowing sea on its screen: a dark spot grows on it; Burghi wipes the glass with a cloth, then with his whole body; the spot stays; he looks at us through the glass from behind."""
    P.air("room50", 1.05)
    room(3, 7.8, 8)
    hb(O.WOOD(1), None, (0, 5.9, .42), (2.6, .6, .05), bevel=.02)
    for x in (-2.3, 2.3):
        hb(O.WOOD(1), None, (x, 5.9, .20), (.06, .5, .2), bevel=.01)
    M_ = K.empty("mon", (-.35, 5.9, 1.55))
    hb(BRAS(), M_, (0, .28, 0), (1.42, .30, 1.02), bevel=.14)
    sc = glow("a_scn", (.10, .52, .36), .75)
    hb(sc, M_, (0, -.045, .04), (1.22, .02, .82), bevel=.01)
    for i in range(1, 8):
        hb(glow("a_scl", (.34, .80, .50), .8), M_, (-1.22 + .305 * i, -.068, .04), (.004, .002, .82), bevel=0)
    for i in range(1, 5):
        hb(glow("a_scl", (.34, .80, .50), .8), M_, (0, -.068, -.78 + .328 * i), (1.22, .002, .004), bevel=0)
    F = K.empty("spt", (.10, -.085, .10), M_)
    F.rotation_euler = (PI / 2, 0, 0)
    a, r = M0.coast(0, 60)
    SP_ = K.mesh("spt", np.stack([1.35 * r * np.cos(a), .72 * r * np.sin(a), 0 * a], -1), [tuple(range(60))], K.pbr("a_spk", (.012, .022, .016), .9), F, smooth=False)
    for k in range(3):
        cyl(S0.TOM() if k == 1 else MUST(), M_, (1.05 - .18 * k, -.05, -.90), .045, .05, (PI / 2, 0, 0))
    hb(BRAS(), None, (-.35, 5.35, .50), (.85, .20, .03), (.12, 0, 0), bevel=.02)
    KY = [hb((IVOR(), IVOR(), S0.TOM(), PETR())[(i * 7 + j) % 4], None, (-1.05 + .14 * i, 5.24 + .11 * j, .555 - .013 * (1 - j)), (.052, .042, .02), (.12, 0, 0), bevel=.008) for i in range(11) for j in range(3)]
    b = owner()
    CL = hb(MUST(), None, (0, 0, 0), (.15, .02, .12), bevel=.02)
    keylight(1.05, (0, 2.6, 1.6))

    def anim(t, lt, u):
        g = ease(seg(u, .06, .36))
        k = g * (1 + .03 * math.sin(4 * t))
        SP_.scale = (max(.001, k), max(.001, k), 1)
        for i, o in enumerate(KY):
            o.location.z = .555 - .013 * (1 - i % 3) - .014 * (math.sin(9 * t + 2.4 * i) > .8)
        w = seg(u, .40, .46)
        s = math.sin(10 * t)
        x = lerp(1.65, .55, ease(seg(u, .28, .44)))
        bu(T, t, lt, b, x + .16 * s * w, 4.75, lerp(-.5, PI * .72, ease(seg(u, .32, .46))) - 1.9 * ease(seg(u, .84, .94)), z=.10 * abs(math.sin(5 * t)), look=(-.6, .6), wide=1.3, brow=.9, tilt=.10 * s * w, arms=(lerp(1.5, 2.3 + .3 * s, w), lerp(1.5, 2.3 - .3 * s, w)), blink=lt - 1.3)
        CL.location = (x - .42 + .30 * s * w, 5.30, 1.45 + .12 * math.cos(10 * t)) if w > .5 else (x - .5, 4.6, .9)
        CL.rotation_euler = (.1, .5 * s, 0)
        dolly(u, (.95, .55, 1.65), (-.55, .95, 1.35), (.10, 5.4, 1.38), (.05, 5.4, 1.38), lerp(23, 26, u), (.04, -.05))
        return {}
    return anim


def s_city(S, T):
    """The size of it: a paper Manhattan of towers folds up out of a long narrow slab on the water; next to it the sandy island pushes out of the sea, longer and longer, one and a half times; Ziad stands between them like a judge with a brass rule."""
    P.air("eve50", 1.3)
    SK = mapsky(24., 5, warm=True)
    Se = Sea(.45, (1.5, 22), (-14, 14))
    r = random.Random(9)
    C = K.empty("cty", (-1.9, 7.2, .02))
    hb(PAP(), C, (0, 0, 0), (1.55, .42, .07), bevel=.03)
    TW = []
    for i in range(40):
        x, y = -1.38 + .069 * i, r.uniform(-.27, .27)
        h = r.uniform(.30, .75) * (1 + 1.3 * math.exp(-((x + .75) / .30) ** 2) + 1.0 * math.exp(-((x - .35) / .36) ** 2))
        E = K.empty("twr", (x, y, .07), C)
        hb((IVOR(), MUST(), OLIV(), COPP(1), PETR())[i % 5], E, (0, 0, h / 2), (.045, .045, h / 2), bevel=.004)
        for j in range(int(h / .11)):
            hb(glow("a_win", (1, .72, .34), .9), E, (0, -.047, .07 + .11 * j), (.028, .002, .018), bevel=0)
        if i % 9 == 4:
            K.prim("cone", "spr", BRAS(), E, loc=(0, 0, h + .10), radius1=.03, radius2=.002, depth=.22, vertices=16)
        TW.append((E, i / 40))
    a, rr = M0.coast(0, 60)
    f = np.linspace(0, 1, 10)
    R_ = np.outer(1 - f ** 1.6, rr) / .46
    I_ = K.mesh("isl", np.stack([2.32 * R_ * np.cos(a), .62 * R_ * np.sin(a), np.repeat(1.0 * np.sin(PI / 2 * f)[:, None], 60, 1) - .06], -1).reshape(-1, 3), [(j * 60 + i, j * 60 + (i + 1) % 60, (j + 1) * 60 + (i + 1) % 60, (j + 1) * 60 + i) for j in range(9) for i in range(60)], SND(), None)
    PM = [palm(I_, (q, .0, .62), .62, .2 * (-1) ** i, i) for i, q in enumerate((-1.5, -.2, .4, 1.6))]
    B_ = Y0.Boat(False, False)
    z = ziad((0, 0, 0))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        C.location.z = .06 + .02 * math.sin(1.5 * t)
        for E, p in TW:
            q = ease(seg(u, .05 + .22 * p, .16 + .22 * p))
            E.rotation_euler = (-(1 - q) * PI / 2, 0, 0)
            E.scale = (1, 1, max(.01, q))
        g = ease(seg(u, .36, .72))
        I_.location, I_.scale = (lerp(1.4, 2.6, g), 6.9, .04 + .02 * math.sin(1.5 * t + 1)), (max(.02, g), max(.02, .5 + .5 * g) * (g > .01), max(.02, g))
        for i, o in enumerate(PM):
            o.scale = (.62 / max(.05, g) * g * ease(seg(u, .60 + .04 * i, .72 + .04 * i)) + .001,) * 3
        h = float(Se.h(0, 4.7, t))
        B_.put(t, (-.35, 4.7, h + .02), .06, 1, 0, .04)
        z.location = (-.40, 4.65, h + .13)
        zi(T, t, z, (lerp(.34, .60, g), -.30, 1.10 + .10 * g, .1, .3), (-.52, -.30, 1.22, -.1, .3), 1, yaw=lerp(-.5, .55, ease(seg(u, .30, .5))), pitch=.02, lean=.02, brows=.9, blink=lt - 1.6)
        dolly(u, (-.75, -.2, 1.7), (.75, -.6, 1.9), (-.6, 6.2, 1.05), (.7, 6.2, .95), lerp(22, 21, u), (.04, -.04))
        return {}
    return anim


def s_choir(S, T):
    """The maps as a choir on three steps: large and small, all with eyes, all shake their heads in time and look away innocently; Burghi conducts in front of them with rage; the smallest one blushes and rolls itself up."""
    P.air("room50", 1.35)
    room(1, 8.6, 9)
    CS = []
    for j in range(3):
        hb(O.WOOD(1), None, (0, 5.6 + .75 * j, .14 + .30 * j), (3.6, .38, .15 + .30 * j), bevel=.02)
        for i in range(4 if j < 2 else 5):
            n = 4 if j < 2 else 5
            s = (.72, .86, 1.0)[j] * (1 + .12 * ((i * 5 + j) % 3 - 1))
            c = Chart(1.12, .92, 0, 3 * j + i + 2)
            e = Eyes(c.B, (0, -.05, .16), 1.0, .12)
            m = ball(K.pbr("a_mou", (.16, .035, .018), .6), c.B, (0, -.03, -.24), .1)
            CS.append((c, e, m, (i - (n - 1) / 2) * (1.42 if j < 2 else 1.35) * (.92 + .06 * j), 5.6 + .75 * j, .28 + .60 * j, s, i + 4 * j))
    b = owner()
    BT = K.tube("btn", [(0, 0, 0), (0, 0, .42)], .014, IVOR(), None)
    keylight(1.2, (0, 2.6, 1.8))

    def anim(t, lt, u):
        no = seg(u, .22, .30)
        for c, e, m, x, y, z_, s, i in CS:
            k = math.sin(8 * t + .3 * i)
            sm = i == 1
            rl = ease(seg(u, .66, .90)) if sm else 0
            c.put((x, y + .1, z_ + .48 * s + .03 * abs(k)), (0, .06 * k, .30 * k * no), s, rl)
            e.put((.9 * math.sin(2.1 * t + 2 * i) if no < .5 else -math.copysign(.8, x), .7 * no), .9, lt - .37 * i, .8)
            m.scale = (.07, .03, .02 + .05 * abs(math.sin(8 * t + i)) * (1 - no))
        q = math.sin(8 * t)
        bu(T, t, lt, b, 0, 4.25, PI + .35 * math.sin(4 * t), z=.09 * abs(q), look=(.4 * q, .5), wide=1.2, brow=-.9, tilt=.12 * q, arms=(1.9 + .6 * q, 1.9 - .6 * q), blink=lt - 1.1)
        BT.location = (.50, 4.45, 1.15 + .22 * q)
        BT.rotation_euler = (.5, .6 * q, 0)
        dolly(u, (.85, .1, 1.05), (-.75, .35, 1.75), (0, 5.8, 1.35), (0, 5.8, 1.35), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_years(S, T):
    """A very long chart unrolls through a tunnel of time: along it the tomato island drives on as if on rails, past a sailing ship, a steam engine, an aeroplane, a rocket, all of paper; it gets a birthday candle with each of them."""
    P.air("map50", 1.2)
    SK = mapsky(24., 17)
    hb(CHRT(), None, (6, 4.9, -.03), (18, 2.1, .02), bevel=0)
    for q in (-2.75, 1):
        hb(PAP(), None, (6, 5.9 + q * 1.15, -.02), (18, .10, .03), bevel=.01)
    for i in range(26):
        for q in (-2.4, -1.6, -.7, 0, .7):
            x = -10 + 1.25 * i + .4 * q
            K.tube("wav", [(x - .12, 5.9 + q, 0), (x - .06, 5.94 + q, 0), (x, 5.9 + q, 0), (x + .06, 5.94 + q, 0), (x + .12, 5.9 + q, 0)], .008, IVOR(), None)
    I_ = isle(None, (0, 5.9, .06), .85, 1)
    for i in range(5):
        cyl(O.WOOD(1), I_, (-.9 + .45 * i, -.45, .02), .09, .04, (PI / 2, 0, 0))
    CN = []
    for i in range(4):
        E = K.empty("cnd", (.18 + .15 * i, -.12 + .06 * (i % 2), .24), I_)
        cyl((S0.TOM(), MUST(), PETR(), IVOR())[i], E, (0, 0, .09), .026, .18)
        ball(glow("a_fl", (1, .70, .26), 2.4), E, (0, 0, .23), (.020, .020, .040))
        CN.append(E)
    H1 = Hull("old")
    H1.put((-.5, 7.2, -.05), 0, .85)
    X = [2.6, 5.7, 8.8]
    G1 = K.empty("trn", (X[0], 7.2, 0))
    cyl(PETR(), G1, (0, 0, .55), .34, 1.3, (0, PI / 2, 0))
    hb(S0.TOM(), G1, (-.75, 0, .72), (.36, .36, .52), bevel=.03)
    cyl(BRAS(), G1, (.45, 0, 1.05), .10, .5)
    for q in (-.75, -.1, .5):
        ring(BRAS(), G1, (q, -.36, .26), .22, .04, (PI / 2, 0, 0))
    G2 = K.empty("aer", (X[1], 7.2, 1.35))
    PL_ = plane(G2, (0, 0, 0), 1.6, 1.2)
    G3 = K.empty("rkt", (X[2], 7.2, .2))
    V.lathe("rkt", [(0, 0), (.24, 0), (.34, .5), (.34, 1.1), (.20, 1.7), (0, 2.05)], IVOR(), G3, n=50)
    for k in range(3):
        a = 2 * PI * k / 3 - PI / 2
        hb(S0.TOM(), G3, (.40 * math.cos(a), .40 * math.sin(a), .22), (.16, .02, .26), (0, 0, a), bevel=.01)
    cyl(PETR(), G3, (0, -.33, 1.15), .12, .05, (PI / 2, 0, 0))
    PF = [(ball(IVOR(), None, (0, 0, -9), .1), i / 8) for i in range(8)]
    keylight(1.2, (0, 2.8, 1.8))
    assert PL_

    def anim(t, lt, u):
        SK(t)
        x = lerp(-1.4, 8.4, ease(u) * .4 + u * .6)
        I_.location = (x, 5.55, .10 + .03 * abs(math.sin(7 * t)))
        I_.rotation_euler = (0, .04 * math.sin(7 * t), 0)
        for i, E in enumerate(CN):
            g = seg(x, (-.6, 2.0, 5.0, 7.6)[i], (-.2, 2.4, 5.4, 8.0)[i])
            E.scale = (max(.001, math.sin(PI / 2 * g) * (1 + .4 * math.sin(PI * g))),) * 3
        H1.put((-.5, 7.2, .1 + .05 * math.sin(2 * t)), 0, .85, (.06 * math.sin(2 * t), 0))
        G1.location.x = X[0] + .3 * math.sin(1.2 * t)
        for o, p in PF:
            e = (.8 * t + p) % 1
            o.location = (G1.location.x + .45 - .6 * e, 7.2, 1.35 + 1.0 * e)
            o.scale = (.08 + .16 * e * (1.2 - e),) * 3
        G2.location.z = 1.45 + .12 * math.sin(2.2 * t)
        G2.rotation_euler = (.12 * math.sin(1.7 * t), 0, 0)
        G3.location.z = .10 + .10 * abs(math.sin(6 * t))
        cam((x + lerp(-.9, .9, u), .75, 1.45), (x + lerp(.35, -.15, u), 6.1, .78), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_refund(S, T):
    """A shop counter in the middle of the sea; nobody behind it but a brass bell and a little sign on a spring; Burghi hammers the bell, slaps the deed on the counter; the bell answers with a jump each time; a crab comes out of the drawer and shrugs."""
    P.air("sea50", 1.2)
    SK = mapsky(23., 19)
    Se = Sea(.6, (1.6, 20), (-12, 12))
    CO_ = K.empty("ctr", (.25, 5.7, 0))
    hb(O.WOOD(1), CO_, (0, 0, .42), (1.45, .34, .46), bevel=.03)
    hb(O.WOOD(0), CO_, (0, -.02, .92), (1.55, .42, .04), bevel=.02)
    for i in range(4):
        hb(BRAS(), CO_, (-1.05 + .70 * i, -.35, .42), (.28, .012, .30), bevel=.02)
        hb(O.WOOD(1), CO_, (-1.05 + .70 * i, -.36, .42), (.25, .012, .27), bevel=.02)
    for q in (-1, 1):
        cyl(MUST(), CO_, (q * 1.3, .1, 1.75), .035, 1.7)
    for k in range(9):
        hb((S0.TOM(), IVOR())[k % 2], CO_, (-1.32 + .33 * k, -.25, 2.62), (.166, .52, .02), (.42, 0, 0), bevel=.005)
    BL = K.empty("bll", (.62, -.10, .96), CO_)
    V.lathe("bll", [(.14, 0), (.14, .015), (.11, .07), (.05, .10), (0, .105)], BRAS(), BL, n=50)
    cyl(INK(), BL, (0, 0, .125), .016, .04)
    DW = K.empty("drw", (-.80, -.36, .80), CO_)
    hb(BRAS(), DW, (0, 0, 0), (.27, .05, .10), bevel=.01)
    cr = Crab()
    D = deed(None, (0, 0, 0), .75)
    b = owner()
    CH = Chair()
    z = ziad((0, 0, 0))
    B_ = Y0.Boat(False, False)
    keylight(1.2, (0, 2.6, 1.6))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        CO_.location.z = .06 + .03 * math.sin(1.5 * t)
        CO_.rotation_euler = (0, .02 * math.sin(1.2 * t), 0)
        hm = abs(math.sin(7 * t))
        BL.location.z = .96 + .10 * max(0, math.cos(14 * t)) * (u < .8)
        h = float(Se.h(.9, 4.6, t))
        bu(T, t, lt, b, .95, 4.75, PI - .55 + 2.1 * ease(seg(u, .55, .70)), z=.28 + .10 * hm, look=(-.3, -.1), wide=1.2, brow=-1.0, tilt=.10 * math.sin(7 * t), arms=(lerp(1.4, 2.6, hm), 1.5), blink=lt - 1.3)
        CH.put((1.55, 4.9, .62 + .10 * hm), PI / 2, .95, .85, (0, -PI / 2 + .15))
        D.location = (.05, 5.42, CO_.location.z + .985)
        D.rotation_euler = (-PI / 2 + .06 * hm, 0, .1)
        o = ease(seg(u, .42, .55))
        DW.location.y = -.36 - .30 * o
        cr.put(t, (-.55, 5.0, CO_.location.z + lerp(.55, .92, o)), .1, 1.35 * max(.02, o), .9 * o, (.8, .2), 0)
        B_.put(t, (-1.9, 5.4, h + .02), .3, 1, 0, .04)
        z.location = (-1.65, 5.2, h + .13)
        zi(T, t, z, (.36, -.36, 1.10, .1, .3), (-.24, -.26, 1.38, -.1, .3), 1, yaw=.60, pitch=.08, tilt=.08, lean=.04, brows=.5, blink=lt - 1.)
        dolly(u, (-.8, .15, 1.2), (.75, .45, 1.55), (.0, 5.3, 1.22), (.10, 5.3, 1.22), lerp(22, 24, u), (-.05, .05))
        return {}
    return anim


def s_thread(S, T):
    """Ziad pulls at a red thread that hangs out of the island on a chart: the thread runs through chart after chart, back and back in time, each one browner than the one before; all of them flap as the thread goes taut."""
    P.air("room50", 1.3)
    hb(O.WOOD(0), None, (0, 9, -.06), (20, 10, .05), bevel=0)
    CS = [Chart(1.7, 1.2, 0, i + 20) for i in range(8)]
    PS = [Vector((1.05 + .55 * i * (.9 if i % 2 else .45) * (1 if i % 2 else -1) * .8, 5.6 + 1.35 * i, 1.55 + .22 * i)) for i in range(8)]
    TH = K.tube("thr", [(0, 0, k * .1) for k in range(60)], .016, glow("a_thr", (.92, .14, .035), .7), None)
    for i in range(8):
        ball(glow("a_lmp", (1, .74, .36), 1.5), None, ((-1) ** i * 2.9, 5.0 + 1.5 * i, 2.9), .12)
    hb(K.pbr("a_hw", (.16, .085, .035), .85, bump=.3, bscale=5), None, (0, 17.8, 5), (20, .1, 6), bevel=0)
    z = ziad((0, 0, 0))
    b = owner()
    CH = Chair()
    keylight(1.2, (0, 2.6, 1.8))

    def anim(t, lt, u):
        pl = .5 + .5 * math.sin(4.2 * t)
        for i, c in enumerate(CS):
            sh = max(0, math.sin(4.2 * t - .5 * i))
            c.put(tuple(PS[i]), (0, .05 * math.sin(3 * t + i), (.25 if i % 2 else -.25) + .10 * sh), 1.0, 0)
        z.location = (-.95, 4.9, 0)
        hx, hz = lerp(.40, .16, pl), lerp(1.34, 1.18, pl)
        zi(T, t, z, (hx, -.38, hz, .1, .3), (lerp(-.02, -.30, pl), -.36, lerp(1.10, 1.02, pl), -.1, .3), 1, yaw=.62 - .3 * u, pitch=.0, lean=-.06 - .08 * pl, brows=.8, blink=lt - 1.2)
        p0 = Vector((-.95 + hx, 4.50, hz + .02))
        P_ = [Vector((-.95 + lerp(-.02, -.30, pl), 4.52, lerp(1.10, 1.02, pl))), p0]
        Q = [tuple(P_[0]), tuple(p0)]
        for i in range(8):
            a = Q[-1]
            d = PS[i] + Vector((.20, -.08, .10))
            n = 7
            for k in range(1, n + 1):
                e = k / n
                Q.append(tuple(Vector(a).lerp(d, e) + Vector((0, 0, -.16 * (1 - pl) * math.sin(PI * e)))))
        Q = Q[:60] + [Q[-1]] * (60 - len(Q))
        A.pts(TH, Q)
        bu(T, t, lt, b, 1.75, 4.55, -.5, z=.06 * abs(math.sin(5 * t)), look=(-.6, .6), wide=1.2, brow=1., tilt=.08 * math.sin(3 * t), arms=(1.3, 2.0 + .3 * math.sin(8 * t)), blink=lt - 1.9)
        CH.put((2.15, 4.8, .74), PI / 2, .95, .85, (0, -PI / 2 + .15))
        dolly(ease(u), (-.35, .35, 1.25), (.45, 1.3, 2.0), (.25, 5.6, 1.40), (.45, 7.6, 1.75), lerp(24, 23, u), (-.04, .05))
        return {}
    return anim


def s_walk(S, T):
    """They wander over a land of folded maps, up a paper hill and down again, small against a huge paper sun: Ziad with the thread, Burghi with the chair on his head like a hat; the chair opens, he sits, it slides down the hill with him."""
    P.air("eve50", 1.3)
    SK = mapsky(24., 23, warm=True)
    cyl(glow("a_bsn", (1, .56, .18), 1.05), None, (.6, 21, 3.4), 3.6, .1, (PI / 2, 0, 0), n=100)
    n = 80
    X, Y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-1, 17, 40))

    def hh(x, y):
        return 1.15 * np.exp(-((x - .4) / 2.0) ** 2) * np.exp(-((y - 7) / 4.5) ** 2) + .10 * np.abs(((x + .4 * y) / 1.6) % 2 - 1) + .10 * np.abs(((x - .5 * y) / 2.1) % 2 - 1) - .05

    K.mesh("mpl", np.stack([X, Y, hh(X, Y)], -1).reshape(-1, 3), OK.grid(n, 40), K.pbr("a_mpl", (.62, .50, .28), .9, col2=(.34, .36, .18), cscale=.35, bump=.3, bscale=22), None, smooth=False)
    for k in range(9):
        y = 4.2 + 1.3 * k
        xs = np.linspace(-9, 9, 90)
        K.tube("mpl", [tuple(v) for v in np.stack([xs, y + .35 * np.sin(.9 * xs + k), hh(xs, y + .35 * np.sin(.9 * xs + k)) + .015], -1)], .012, (PETR(), S0.TOM(), OLIV())[k % 3], None)
    for i in range(5):
        x = (-3.6, -2.6, 2.9, 3.8, 4.6)[i]
        palm(None, (x, 8.2 + .5 * (i % 2), float(hh(x, 8.2)) - .02), 1.0 + .2 * (i % 3), .18 * (-1) ** i, i)
    z = ziad((0, 0, 0))
    b = owner()
    CH = Chair()
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        SK(t)
        zx = lerp(-2.2, 1.75, ease(seg(u, 0, .55)))
        z.location = (zx, 6.6, float(hh(zx, 6.6)))
        s = math.sin(7 * t)
        zi(T, t, z, (.30, -.10 - .18 * s, .86, .1, .1), (-.30, -.10 + .18 * s, .86, -.1, .1), 1, yaw=.35 - .9 * seg(u, .6, .75), pitch=-.02, lean=.04, brows=.7, blink=lt - 1.2)
        st = ease(seg(u, .52, .60))
        dn = seg(u, .62, 1.0) ** 1.6
        bx = lerp(-3.1, .10, ease(seg(u, 0, .52))) + 3.0 * dn
        by = 5.5 - .7 * dn
        g = float(hh(bx, by))
        sl = float(hh(bx + .2, by) - hh(bx - .2, by)) / .4
        bu(T, t, lt, b, bx, by, .5 * (1 - st) - .1, z=g + .05 * abs(math.sin(8 * t)) * (1 - st) + .20 * st, look=(.4, .3), wide=1.1 + .4 * dn, brow=1.1, tilt=.1 * s * (1 - st) + .5 * sl * st, arms=(lerp(2.7, 2.4 + .3 * math.sin(11 * t), st), lerp(2.7, 2.4 - .3 * math.sin(11 * t), st)), blink=lt - 2.1)
        CH.put((bx, by + .05, g + lerp(1.75, .03, st)), .1, .95, .9 * (1 - st), (0, -math.atan(sl) * st))
        dolly(u, (-1.4, .4, 1.5), (1.5, .1, 1.2), (-.7, 6.4, 1.35), (.9, 6.2, 1.15), lerp(23, 25, u), (.05, -.04))
        return {}
    return anim
