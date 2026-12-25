"""FILM 47, scene 2: the castle with an ear.

Lines: 0 Z first question... where did she appear? | 1 B in the castle of the Big Ear! whose ear? | 2 Z it is a telescope that hears the stars! larger than three football fields! | 3 B and how do they turn an ear of this size? | 4 Z they do not turn it! planet Earth turns with it! | 5 B so every star passes before it... like a train before a window! | 6 Z and stays before it for 72 seconds... no more! | 7 B that is exactly how long she danced! | 8 Z yes! she came as a whisper... then rose... then faded! as if she passed with the stars!"""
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
    import ballkit as B0
    from ballkit import BigEar, CAPE, Cloud, Comet, GILD, Guests, HERS, Lady, MARB, Oven, Pulsar, Sat, Scrap, Shoe, coach, column, crown, cushion, floor47, foot, palace, prince, printout, six, stairs
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Big Ear"), (4, 4, "Big Ear"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_map)), dict(t0=w(1) - .3, f=live(s_ear)), dict(t0=w(2) - .3, f=live(s_wide)), dict(t0=w(3) - .3, f=live(s_push)),
            dict(t0=w(4) - .3, f=live(s_turn)), dict(t0=w(5) - .3, f=live(s_train)), dict(t0=w(6) - .3, f=live(s_glass)), dict(t0=w(7) - .3, f=live(s_same)),
            dict(t0=w(8) - .3, f=live(s_hill))]


def _wheat(n=260, seed=1, box_=((-5, 5), (3.2, 7)), clear=None):
    """Grass at the edge of the field; returns sway(t)."""
    r = random.Random(seed)
    O_ = []
    for i in range(n):
        x, y = r.uniform(*box_[0]), r.uniform(*box_[1])
        if clear and clear(x, y):
            continue
        h = r.uniform(.25, .60)
        O_.append((K.prim("cone", "grs", GREEN(i), None, loc=(x, y, h / 2 - .03), rot=(0, 0, r.random() * 6), radius1=.020, radius2=.003, depth=h, vertices=4), x, r.uniform(-.12, .12)))

    def put(t):
        for o, x, a in O_:
            o.rotation_euler = (a, a + .16 * math.sin(1.7 * t + x), o.rotation_euler.z)
    return put


def s_map(S, T):
    """Night drive: the pumpkin coach bounces over a big paper map like over hills, a red thread runs in front of its wheels from the palace to a pin; Ziad on the box points at it; Burghi hangs out of the window with a magnifying glass."""
    P.air("home47", 1.15)
    n, m = 90, 60
    a, f = np.meshgrid(np.linspace(-4.2, 4.2, n), np.linspace(1.2, 7.6, m))
    hz = lambda x, y: .16 * np.sin(1.1 * x + .5) * np.cos(.9 * y) + .10 * np.sin(2.2 * x - y)
    K.mesh("map", np.stack([a, f, hz(a, f)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("b_map", (.70, .56, .32), .9, bump=.2, bscale=5, col2=(.60, .46, .25), cscale=1.2), None)
    r = random.Random(6)
    for i in range(9):                                                                    # drawn lakes and woods
        x, y = r.uniform(-3.6, 3.6), r.uniform(3.6, 7.2)
        for j in range(5):
            xx, yy = x + r.uniform(-.3, .3), y + r.uniform(-.2, .2)
            K.prim("cone", "mtr", (C0.GREEN(j) if i % 3 else PETR()), None, loc=(xx, yy, float(hz(xx, yy)) + .10), radius1=.09, radius2=.004, depth=.24, vertices=7)
    way = [(lerp(-3.4, 2.3, q), 3.1 + .55 * math.sin(5 * q)) for q in np.linspace(0, 1, 60)]
    TH = K.tube("thr", [(x, y, float(hz(x, y)) + .02) for x, y in way], .022, S0.TOM(), None)
    assert TH
    PN = K.empty("pin", (2.3, 3.1 + .55 * math.sin(5), float(hz(2.3, 2.6))))
    cyl(IRON(), PN, (0, 0, .22), .012, .44)
    ball(S0.TOM(), PN, (0, 0, .48), .085)
    for q in (-1, 1):                                                                     # the pin has ears
        ball(MUST(), PN, (q * .10, 0, .50), (.050, .02, .070))
    E, WH = coach(None, (0, 0, 0), .62)
    b = prince(False)
    b.scale = (.42,) * 3
    z = B0.ziad()
    z.scale = tuple(.42 * q for q in z.scale)
    keylight(1.3, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = lerp(.10, .62, ease(u))
        x, y = lerp(-3.4, 2.3, q), 3.1 + .55 * math.sin(5 * q)
        s = float(hz(x + .2, y) - hz(x - .2, y)) / .4
        zz = float(hz(x, y)) + .03 * abs(math.sin(9 * t))
        E.location, E.rotation_euler = (x, y, zz), (0, -s, PI + .10)
        for W_ in WH:
            W_.rotation_euler = (0, -8 * t, 0)
        z.location = (x + .42, y - .02, zz + .18)
        zi(T, t, z, (.42, -.38, 1.22, .1, .2), (-.24, -.34, 1.0, -.1, .2), 1, yaw=.35, brows=.8, blink=lt - .9)
        bu(T, t, lt, b, x - .12, y - .24, .3, z=zz + .32, look=(.6, -.3), wide=1.3, brow=.8, tilt=-.22 + .06 * math.sin(6 * t), arms=(2.0, 2.4), blink=lt - 1.4)
        dolly(u, (x - .9, y - 2.3, 1.05), (x - .3, y - 2.6, 1.35), (x + .25, y + .2, .55), (x + .35, y + .2, .55), 27, (.06, -.04))
        return {}
    return anim


def s_ear(S, T):
    """Dawn over a green field: over the edge of a hill rise two gigantic ears... they are ears drawn by Burghi's fear; the mist goes, they are walls of metal; he pulls his own ear flaps, a sheep looks at him."""
    P.air("dawn47", 1.15)
    ground((.30, .30, .075), (.17, .24, .050))
    B = BigEar((.9, 9.6, .0), 1.25, -.30)
    assert B
    sw = _wheat(200, 2, ((-4, 4), (3.6, 6)))
    EA = []
    for q in (-1, 1):                                                                    # what he imagines
        E = K.empty("fea", (0, 0, 0))
        m = K.pbr("b_ghe", (.62, .40, .20), .6, sss=.4)
        o = ball(m, E, (0, 0, 1.2), (.75, .18, 1.25))
        ball(K.pbr("b_gh2", (.46, .24, .10), .6, sss=.4), E, (-q * .05, -.12, 1.15), (.48, .12, .90))
        assert o
        EA.append((E, q))
    b = prince()
    SH = K.empty("shp", (1.55, 3.7, 0))
    for i in range(14):
        ball(CREAM(), SH, (.20 * math.cos(1.7 * i) * (.5 + .5 * (i % 3)), .13 * math.sin(1.7 * i), .38 + .11 * math.sin(2.3 * i)), .125)
    ball(LEATHER(), SH, (-.30, -.06, .46), (.085, .075, .11), (0, .5, 0))
    for x in (-.13, .13):
        for y in (-.07, .07):
            cyl(LEATHER(), SH, (x, y, .13), .022, .26)
    se = Eyes(SH, (-.33, -.12, .52), .34, rot=(0, 0, -.5))
    PF = Puffs(16, (.86, .72, .48), .10)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sw(t)
        k = ease(seg(u, .0, .18)) * (1 - ease(seg(u, .56, .70)))
        for E, q in EA:
            E.location, E.scale, E.rotation_euler = (.75 + q * 1.35, 8.0, lerp(-2.6, -.10, k)), (1, 1, 1), (0, q * (.22 + .05 * math.sin(4 * t)), 0)
        PF.put(.8 * t, (.7, 7.4, .3), (.10, 0, .25), .85 * seg(u, .52, .62) * (1 - seg(u, .85, 1.)))
        se.put(look=(-.7, .1), wide=1.0, blink=t)
        SH.rotation_euler = (0, .02 * math.sin(3 * t), 0)
        g = seg(u, .70, .80)
        bu(T, t, lt, b, -.75, 3.0, lerp(.85, .3, g), look=(lerp(.7, .5, g), lerp(.6, 0, g)), wide=lerp(1.6, 1.1, g), brow=1.2, tilt=.05 * math.sin(3 * t), arms=(lerp(2.5, 1.8, g), lerp(2.7, 2.0, g)), blink=lt - 2.3)
        dolly(u, (-.35, -.35, 1.05), (.10, -.55, 1.55), (.15, 4.5, 1.25), (.25, 5.0, 1.15), 27, (-.05, .05))
        return {}
    return anim


def s_wide(S, T):
    """The whole machine: the camera flies along the leaning wall; on the metal floor three football matches of very small players run at the same time; Ziad on the edge measures with steps, a ball hits the horn: dong."""
    P.air("day47", 1.05)
    ground((.36, .30, .085), (.20, .26, .055))
    B = BigEar((0, 7.2, 0), 1.35, 0)
    assert B
    PL = []
    r = random.Random(3)
    for g_ in range(3):
        cy = 7.2 + (g_ - 1) * 2.0
        ln = CREAM()
        for s_ in ((0, .88, 1.7, .012), (0, -.88, 1.7, .012)):
            hb(ln, None, (0.0, cy + s_[1], .062), (1.55, .012, .003), bevel=0)
        for x in (-1.55, 0, 1.55):
            hb(ln, None, (x, cy, .062), (.012, .88, .003), bevel=0)
        for i in range(10):
            E = K.empty("ply", (0, 0, 0))
            ball(((S0.TOM(), MUST()), (PETR(), CREAM()), (MUST(), PETR()))[g_][i % 2], E, (0, 0, .11), (.040, .035, .065))
            ball(K.pbr("o_sk%d" % (i % 4), ((.60, .34, .17), (.42, .21, .095), (.72, .47, .27), (.27, .13, .060))[i % 4], .55, sss=.25), E, (0, 0, .20), .036)
            PL.append((E, r.uniform(-1.3, 1.3), cy + r.uniform(-.7, .7), r.random() * 7, cy))
    BL = [ball(CREAM(), None, (0, 0, 0), .030) for _ in range(3)]
    z = B0.ziad((-1.35, 2.7, 0))
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for g_, o in enumerate(BL):
            o.location = (1.2 * math.sin(1.3 * t + g_), 7.2 + (g_ - 1) * 2.0 + .5 * math.sin(2.1 * t + 2 * g_), .09 + .25 * abs(math.sin(4 * t + g_)))
        for i, (E, x, y, p, cy) in enumerate(PL):
            o = BL[i // 10]
            xx = x + .45 * math.sin(1.1 * t + p) + .25 * o.location.x
            yy = y + .25 * math.cos(1.6 * t + p)
            E.location, E.rotation_euler = (xx, yy, .06 + .025 * abs(math.sin(12 * t + p))), (.1 * math.sin(12 * t + p), .1 * math.sin(12 * t + p), 0)
        z.location = (lerp(-1.55, -.80, ease(u)), 2.7, .03 * abs(math.sin(5 * t)) * (u < .8))
        zi(T, t, z, (.62, -.12, 1.32, .1, .5), (-.46, -.20, 1.15, -.1, .5), 1, yaw=.35, brows=.8, blink=lt - 1.1)
        dolly(u, (-.6, -.55, 1.25), (.7, -.95, 3.3), (.1, 5.0, .95), (.1, 6.8, .35), 26, (.05, -.05))
        return {}
    return anim


def s_push(S, T):
    """Burghi tries to turn it himself: he pushes the metal wall with both arms, wheel spins, grass flies; nothing; he puts a handle on it, winds; the handle comes off in his claw; the sheep chews."""
    P.air("day47", 1.1)
    ground((.36, .30, .085), (.20, .26, .055))
    mt = K.pbr("b_msh", (.52, .43, .27), .45, metal=.35, bump=.3, bscale=30)
    W_ = K.empty("wal", (.95, 4.0, 0))
    for i in range(3):
        hb(mt, W_, (.0 + .06 * i, .2 + .9 * i, 1.7), (.05, .43, 1.75), (0, .10, 0), bevel=.015)
        cyl(IRON(), W_, (.55, .2 + .9 * i, .85), .035, 2.0, (0, -.62, 0))
    HA = K.empty("hdl", (.78, 3.72, 1.02))
    cyl(O.BRASS(), HA, (0, 0, 0), .040, .16, (0, PI / 2, 0))
    CR_ = K.empty("hdc", (-.08, 0, 0), HA)
    cyl(O.BRASS(), CR_, (0, 0, .14), .020, .30)
    cyl(S0.TOM(), CR_, (-.09, 0, .28), .036, .18, (0, PI / 2, 0))
    b = prince()
    GR = [(hb(GREEN(i), None, (0, 0, -9), (.008, .003, .05), bevel=0), random.Random(i).random(), random.Random(i + 50).uniform(-1, 1)) for i in range(30)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        p = seg(u, .02, .10) * (1 - seg(u, .44, .50))
        c = seg(u, .54, .58)
        off = seg(u, .80, .82)
        sh_ = .02 * math.sin(33 * t) * p
        W_.location = (.95 + .3 * sh_, 4.0, 0)
        for o, q, v in GR:
            f = (1.6 * t + q) % 1
            o.location = (-.35 - 1.1 * f, 3.1 + .4 * v, .08 + 1.6 * f * (1 - f)) if p > .3 else (0, 0, -9)
            o.rotation_euler = (9 * f, 5 * f, q * 6)
        a = -5.5 * t * (1 - off)
        d = ease(seg(u, .82, .90))
        HA.location = (lerp(.78, .30, d), lerp(3.72, 3.02, d), lerp(1.02, 1.22, d))
        CR_.rotation_euler = (a if c > .5 else 0, 0, 0)
        bu(T, t, lt, b, lerp(lerp(.08, .10, p), -.15, d) + sh_, 3.35, lerp(1.25, .25, d), look=(lerp(.5, .55, d), lerp(0, .1, d)), wide=1.3, brow=lerp(-.8, 1.1, d), tilt=.18 * p, nod=.10 * p, arms=(lerp(1.5, 1.55 + .35 * math.sin(5.5 * t) * c, c), lerp(1.5, 2.1, d)), blink=lt - 2.6)
        dolly(u, (-1.05, .25, 1.15), (-.45, .45, 1.45), (.25, 3.7, 1.05), (.20, 3.7, 1.15), 27, (.05, -.06))
        return {}
    return anim


def s_turn(S, T):
    """From far out: the Earth as a slow ball, on its edge the tiny telescope like a snail with two feelers; its thin beam of hearing sweeps over the stars like a broom, and every star it touches jingles; Ziad rides on the globe and holds on."""
    P.air("orb46", 1.15)
    stars(120, 5)
    E = K.empty("ert", (.55, 5.2, -.55))
    ball(K.pbr("i_eb", (.020, .15, .20), .35, coat=.6), E, (0, 0, 0), 1.55)
    r = random.Random(4)
    for i in range(46):
        a, b = r.uniform(0, 2 * PI), r.uniform(-1.3, 1.3)
        ball(K.pbr("i_eg", (.09, .24, .05), .9) if i % 2 else CREAM(), E, (1.50 * math.cos(a) * math.cos(b), 1.50 * math.sin(a) * math.cos(b), 1.50 * math.sin(b)), (.24, .24, .10 if i % 2 else .03), (0, PI / 2 - b, a))
    TE = K.empty("tte", (0, 0, 0), E)
    TI = K.empty("tti", (0, 0, 1.55), TE)
    BE = BigEar((0, 0, 0), .15)
    BE.E.parent, BE.E.location = TI, (0, 0, .0)
    bm = K.pbr("b_plb", (1, .80, .40), 1., alpha=.045, emit=(1, .76, .34), es=.8)
    V.lathe("bem", [(.03, .05), (.08, 1.2), (.17, 3.0)], bm, TI, n=40)
    SR = []
    for i in range(17):
        a = -1.25 + 2.5 * i / 16
        SR.append((ball(glow("b_gs%d" % (i % 3), ((1, .80, .42), (1, .60, .20), (.98, .42, .12))[i % 3], .55), None, (.55 + 3.4 * math.sin(a), 5.2 + .4 * math.sin(3 * a), -.55 + 3.4 * math.cos(a) + .15 * math.sin(7 * i)), .055), a))
    z = B0.ziad()
    z.scale = tuple(.62 * q for q in z.scale)
    keylight(.8, (0, 2.8, 1.3))

    def anim(t, lt, u):
        a = lerp(-1.0, 1.0, u)
        E.rotation_euler = (0, .0, .25 * t)
        TE.rotation_euler = (0, a, -.25 * t)
        for o, q in SR:
            k = math.exp(-((q - a) / .09) ** 2)
            o.scale = (.055 + .10 * k,) * 3
        z.location = (.55 + 1.60 * math.sin(a - .42), 5.0, -.60 + 1.58 * math.cos(a - .42))
        z.rotation_euler = (0, a - .42, 0)
        zi(T, t, z, (.44, -.26, 1.35, .1, .4), (-.44, -.24, 1.25, -.1, .4), 1, yaw=.2, brows=.9, blink=lt - 1.5)
        dolly(u, (-.35, -1.35, 1.35), (.35, -1.05, 1.15), (.45, 5.2, .95), (.65, 5.2, 1.05), 27, (-.10, .10))
        return {}
    return anim


def s_train(S, T):
    """A night train of stars: Burghi sits at a window as in a railway carriage, chin on his claw; outside carriage after carriage goes by, in every one a star that reads, sleeps, brushes its rays; one waves with a handkerchief; he waves back too late."""
    P.air("nite47", 1.05)
    stars(200, 8)
    wd = O.WOOD(0)
    y = 3.7
    for l_, h in (((0, y, .42), (2.6, .08, .42)), ((0, y, 2.72), (2.6, .08, .42)), ((-1.95, y, 1.6), (.75, .08, .9)), ((2.35, y, 1.6), (.75, .08, .9))):
        hb(wd, None, l_, h, bevel=.02)
    for x in (-1.22, 1.62):
        hb(GILD(), None, (x, y - .09, 1.58), (.035, .02, .76), bevel=.008)
    for zz in (.84, 2.31):
        hb(GILD(), None, (.2, y - .09, zz), (1.45, .02, .035), bevel=.008)
    n, m = 30, 10
    for x0, x1 in ((-1.20, -.86), (1.24, 1.60)):
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        K.mesh("crt", np.stack([x0 + (x1 - x0) * a, y - .16 + .03 * np.sin(24 * a), 2.30 - 1.46 * f], -1).reshape(-1, 3), OK.grid(n, m), CAPE(), None).modifiers.new("s", "SOLIDIFY").thickness = .012
    hb(wd, None, (.2, y - .32, .82), (1.35, .24, .03), bevel=.012)
    CA = []
    for i in range(6):
        E = K.empty("car", (0, 0, 0))
        hb((PETR(), S0.TOM(), MUST())[i % 3], E, (0, .25, .30), (.86, .03, .30), bevel=.03)
        hb((PETR(), S0.TOM(), MUST())[i % 3], E, (0, .25, 1.48), (.86, .03, .12), bevel=.03)
        for q in (-1, 1):
            hb((PETR(), S0.TOM(), MUST())[i % 3], E, (q * .74, .25, .95), (.12, .03, .5), bevel=.03)
            ring(GILD(), E, (q * .5, .18, .02), .15, .025, (PI / 2, 0, 0))
        hb(glow("b_win", (.92, .42, .10), .25), E, (0, .62, .95), (.70, .02, .48), bevel=0)
        c = ((1, .80, .42), (1, .60, .20), (.98, .42, .12))[i % 3]
        g = glow("b_gs%d" % (i % 3), c, .55)
        ball(g, E, (0, .42, .92), (.24, .14, .24))
        for j in range(5):
            a = PI / 2 + 2 * PI * j / 5
            ball(g, E, (.22 * math.cos(a), .42, .92 + .22 * math.sin(a)), .075)
        ey = Eyes(E, (0, .27, .95), .62)
        pr = hb(CREAM(), E, (-.26, .22, .86), (.10, .012, .075), (0, .3, .3), bevel=.004) if i % 2 == 0 else None
        assert pr or True
        CA.append((E, ey, i))
    b = prince()
    keylight(1.2, (0, 2.8, 1.3))
    K.light("POINT", (.3, 3.0, 1.9), 25, (1, .78, .46), .3)

    def anim(t, lt, u):
        for E, ey, i in CA:
            x = ((1.55 * t + 1.95 * i) % 11.7) - 5.8
            E.location = (x, 4.6, .72 + .015 * math.sin(14 * t + i))
            ey.put(look=(-.5 * x, -.1), wide=(.4 if i % 3 == 1 else 1.0), blink=t + i)
        g = seg(u, .62, .72)
        bu(T, t, lt, b, -.42, 3.0, .85, look=(.55 * math.sin(1.55 * t * 1.3), .10), wide=1.2, brow=.7, tilt=lerp(.14, .02, g), arms=(1.8, lerp(2.0, 2.65 + .25 * math.sin(9 * t), g)), blink=lt - 1.9)
        dolly(u, (.55, .55, 1.45), (.05, .35, 1.50), (.10, 3.8, 1.42), (.15, 3.8, 1.42), 27, (.03, -.03))
        return {}
    return anim


def s_glass(S, T):
    """A sand glass as tall as Ziad: every grain is a star; while it runs the light of one star walks over the rim of a big ear trumpet, is loud in the middle, and out at the other rim; on the glass's foot 72 small lamps go off one after another."""
    P.air("nite47", 1.05)
    stars(240, 12)
    floor47()
    G = K.empty("sgl", (.75, 4.0, .0))
    V.lathe("sgl", [(.42, .22), (.44, .40), (.36, .70), (.10, .98), (.045, 1.06), (.10, 1.14), (.36, 1.42), (.44, 1.72), (.42, 1.90)], GLASS(.07), G, n=100)
    for zz in (.16, 1.96):
        cyl(O.WOOD(0), G, (0, 0, zz), .52, .10, n=80)
        ring(GILD(), G, (0, 0, zz), .525, .022)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        cyl(GILD(), G, (.49 * math.cos(a), .49 * math.sin(a), 1.06), .022, 1.72)
    sd = glow("b_snd", (1, .60, .16), .8)
    T1, T2 = ball(sd, G, (0, 0, 1.4), .3), ball(sd, G, (0, 0, .3), .3)
    FA = [(ball(sd, G, (0, 0, 0), .012), i) for i in range(16)]
    LP = [(ball(glow("b_lon", (1, .74, .32), 1.8), None, (0, 0, -9), .02), i) for i in range(36)]
    TR = K.empty("trm", (-.35, 4.9, 1.15))
    V.lathe("trm", [(.05, -.6), (.07, -.2), (.16, .1), (.46, .40), (.48, .41), (.44, .39), (.14, .08), (.03, -.2)], GILD(), TR, n=70)
    TR.rotation_euler = (.35, 0, 0)
    SR = ball(glow("b_gs1", (1, .60, .20), 1.0), None, (0, 0, 0), .10)
    z = B0.ziad((-1.25, 3.4, 0))
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = u
        q1, q2 = (1 - k) ** .5, k ** .5
        T1.location, T1.scale = (0, 0, 1.16 + .22 * q1), (.36 * q1 + .001, .36 * q1 + .001, .28 * q1 + .001)
        T2.location, T2.scale = (0, 0, .24 + .15 * q2), (.38 * q2 + .02, .38 * q2 + .02, .26 * q2 + .01)
        for o, i in FA:
            f = (1.4 * t + i / 16) % 1
            o.location = (.008 * math.sin(9 * i), 0, 1.08 - .65 * f)
        for o, i in LP:
            a = 2 * PI * i / 36
            o.location = (.75 + .60 * math.cos(a), 4.0 + .60 * math.sin(a), .055) if i / 36 > k else (0, 0, -9)
        x = lerp(-1.35, .60, u)
        lo = math.exp(-((x + .35) / .32) ** 2)
        SR.location, SR.scale = (x, 5.05, 2.05 + .12 * math.sin(2.2 * u * PI)), (.055 + .13 * lo,) * 3
        zi(T, t, z, (lerp(.30, .44, seg(u, .2, .4)), -.28, lerp(1.05, 1.30, seg(u, .2, .4)), .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.06, brows=.8, blink=lt - 1.6)
        dolly(u, (.35, -.05, 1.15), (-.25, .10, 1.50), (-.12, 4.0, 1.15), (-.10, 4.0, 1.18), 27, (-.04, .04))
        return {}
    return anim


def s_same(S, T):
    """Burghi's head goes like a scale: on the left claw a small sand glass, on the right the golden shoe that sings its hill of six notes; both stop in the same blink; he claps, both fall, he catches the shoe with his crown."""
    P.air("day47", 1.05)
    ground((.36, .30, .085), (.20, .26, .055))
    B = BigEar((.4, 11, 0), 1.3, -.2)
    assert B
    sw = _wheat(240, 7, ((-4, 4), (4.2, 7)))
    b = prince()
    sh = Shoe()
    G = K.empty("sg2", (0, 0, 0))
    V.lathe("sg2", [(.10, 0), (.11, .06), (.02, .17), (.11, .28), (.10, .34)], GLASS(.10), G, n=50)
    for zz in (0, .34):
        cyl(O.WOOD(0), G, (0, 0, zz), .125, .025, n=40)
    s1, s2 = ball(glow("b_snd", (1, .60, .16), .8), G, (0, 0, .24), .07), ball(glow("b_snd", (1, .60, .16), .8), G, (0, 0, .05), .07)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sw(t)
        k = seg(u, .05, .55)
        w = math.sin(3.2 * t) * (1 - seg(u, .5, .58))
        f = seg(u, .72, .86)
        s1.scale, s2.scale = (.075 * (1 - k) + .001,) * 3, (.075 * k + .001, .075 * k + .001, .05 * k + .001)
        G.location = (-.62, 2.62, max(.02, 1.22 + .10 * w - 4.5 * f * f))
        G.rotation_euler = (0, 2.2 * f, 0)
        hp = .55 * math.sin(PI * f)
        sh.put((lerp(.60, .02, f), lerp(2.62, 2.95, f), lerp(1.22 - .10 * w, 1.80, f) + hp), (0, 0, -.9 + 6.28 * f), .95, 6 * k if k < 1 else -9)
        bu(T, t, lt, b, .0, 3.0, 0., look=(.8 * w, .0 + .8 * f), wide=1.2 + .4 * f, brow=.6 + .5 * f, tilt=.10 * w, arms=(lerp(1.95 + .15 * w, 2.5, f), lerp(1.95 - .15 * w, 2.5, f)), blink=lt - 1.2)
        dolly(u, (.45, .15, 1.30), (-.10, .10, 1.45), (.0, 3.2, 1.22), (.0, 3.2, 1.36), 27, (.04, -.05))
        return {}
    return anim


def s_hill(S, T):
    """The hill of sound, built of night: a range of thin golden columns rises out of the meadow in the shape of her song, small, taller, tall, small; the lady of light walks over their tops and sinks with the stars behind the metal wall; Ziad looks after her."""
    P.air("nite47", 1.15)
    stars(320, 14)
    ground((.12, .14, .055), (.085, .105, .045))
    B = BigEar((2.2, 12, 0), 1.2, -.5)
    assert B
    n = 31
    hg = lambda x: 1.55 * math.exp(-(x / .85) ** 2) + .10
    PP = [(cyl(HERS(), None, (0, 0, -9), .045, 1., n=24), -2.0 + 4.0 * i / (n - 1), i) for i in range(n)]
    ld = Lady(60)
    z = B0.ziad((-1.15, 3.0, 0))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        x0 = lerp(-2.2, 2.4, seg(u, .06, .94))
        for o, x, i in PP:
            k = ease(min(1, max(0, (x0 - x + .35) / .5)))
            h = hg(x) * k + .001
            o.location, o.scale = (x + .5, 5.2, h / 2), (1, 1, h)
        lo = math.exp(-(x0 / .95) ** 2)
        ld.put(t, (x0 + .5, 5.2, hg(x0)), .55, lerp(.15, 1., lo), turn=1.2 * t, arms=.6)
        zi(T, t, z, (.36, -.30, 1.08 + .15 * lo, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.25, .85, u), pitch=-.10 * lo, brows=.9, blink=lt - 2.1)
        dolly(u, (.05, -.35, 1.15), (.45, -.65, 1.50), (.10, 4.6, 1.20), (.35, 4.8, 1.22), 27, (.05, -.04))
        return {}
    return anim
