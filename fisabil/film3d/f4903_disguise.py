"""FILM 49, scene 3: the king of disguise.

Lines: 0 B I have a plan! I shall change my hat! | 1 Z useless! men and women wore the mask... old and young! | 2 B and their clothes? | 3 Z everything changed... except the face! and the crows knew it! | 4 B then I shall walk with my head down! | 5 Z they tried this too! they wore the mask upside down! | 6 B and nobody knew him! say that they did not know him! | 7 Z the crows turned their heads too... and screamed! | 8 B these are not birds... this is police!"""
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
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "NPR"), (3, 3, "NPR"), (5, 5, "NPR"), (7, 7, "NPR")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hats)), dict(t0=w(1) - .3, f=live(s_queue)), dict(t0=w(2) - .3, f=live(s_line)), dict(t0=w(3) - .3, f=live(s_dolls)),
            dict(t0=w(4) - .3, f=live(s_down)), dict(t0=w(5) - .3, f=live(s_upside)), dict(t0=w(6) - .3, f=live(s_beg)), dict(t0=w(7) - .3, f=live(s_turned)),
            dict(t0=w(8) - .3, f=live(s_police))]


def s_hats(S, T):
    """A hat machine like in a factory: on a round rail hats ride past, a plunger stamps one after another on Burghi's head: top hat, chef, fez-like pot, a lamp shade, a nest with eggs; from the last one a crow looks out."""
    P.air("room49", 1.1)
    room(1)
    ring(BRAS(), None, (0, 5.0, 2.55), 1.75, .030)
    for x in (-2.1, 2.1):
        cyl(PETR(), None, (x, 5.6, 1.5), .07, 3.0)
        K.tube("rls", [(x, 5.6, 2.9), (x * .9, 5.3, 2.75), (x * .83, 5.0, 2.55)], .035, PETR(), None)
    PG = K.empty("plg", (0, 3.6, 0))
    cyl(STEEL(), PG, (0, 0, .9), .045, 1.8)
    V.lathe("plg", [(0, .06), (.20, .05), (.24, 0), (.20, -.02), (0, -.02)], S0.TOM(), PG, n=50)
    cyl(BRAS(), None, (0, 3.6, 3.15), .13, .5)
    HT = [K.empty("hhh", (0, 0, 0)) for _ in range(6)]
    tophat(HT[0], .82)
    V.lathe("che", [(.24, 0), (.24, .16), (.36, .28), (.34, .46), (.18, .54), (0, .54)], IVOR(), HT[1], n=60, wave=.10)
    hat(HT[2], (0, 0, .02), .82, S0.TOM())
    V.lathe("shd", [(.42, -.04), (.22, .36), (.21, .36), (.41, -.04)], K.pbr("n_shd", (.78, .52, .20), .7, emit=(1, .66, .24), es=.45, bump=.2), HT[3], n=60)
    V.lathe("col", [(.30, 0), (.31, .10), (0, .13)], OLIV(), HT[4], n=60)
    for q in (-1, 1):
        ball(MUST(), HT[4], (q * .17, 0, .17), (.14, .05, .07), (0, q * .4, 0))
    r = random.Random(3)
    for i in range(60):
        a, h = r.uniform(0, 2 * PI), r.uniform(-.02, .13)
        K.tube("nst", [((.24 + .5 * h) * math.cos(a + d), (.24 + .5 * h) * math.sin(a + d), h + r.uniform(-.02, .02)) for d in (-.35, 0, .35)], .011, (BARK(), LEATHER())[i % 2], HT[5])
    C_ = Crow(0)
    b = fug()
    SC = K.empty("sck", (.0, 0, 0))
    assert SC
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        f = min(5.999, 6 * u)
        i, e = int(f), f - int(f)
        dn = ease(seg(e, .05, .28))
        rt = math.sin(30 * t) * math.exp(-7 * max(0, e - .28)) * (e > .28)
        sq = math.exp(-((e - .30) / .05) ** 2)
        bu(T, t, lt, b, .0, 3.75, .0, z=-.04 * sq, look=(.6 * math.sin(3 * t), .7 * (e < .3)), wide=1.0 + .5 * sq, brow=lerp(.2, 1.1, e), tilt=.10 * rt, nod=.0, arms=(1.7 + .5 * (e > .4), 1.7 + .5 * (e > .4)), blink=lt - 9)
        hz = 1.36
        for j, h in enumerate(HT):
            if j == i:
                off = seg(e, .86, 1.) if j < 5 else 0
                h.location = (2.4 * off, 3.70, lerp(2.45, hz, dn ** 2) + 1.0 * math.sin(PI * off) - .04 * sq)
                h.rotation_euler = (0, .10 * rt + 3 * off, 0)
                h.scale = (.94,) * 3
            else:
                a = -PI / 2 + (j - f) * PI / 3
                h.location = (1.75 * math.cos(a), 5.0 + 1.75 * math.sin(a) + (.4 if j < i else 0), 2.42)
                h.rotation_euler = (0, .15 * math.sin(4 * t + j), 0)
                h.scale = (.70,) * 3
        PG.location.z = lerp(2.75, hz + .58, dn ** 2) if e < .32 else lerp(hz + .58, 2.75, ease(seg(e, .32, .6)))
        up = ease(seg(e, .5, .8)) * (i == 5)
        hx = HT[5].location
        C_.put(t, (hx.x, hx.y, hx.z - .20 + .16 * up) if up > .01 else (0, 0, -9), 0, .85, (0, -.5), -1., .8 * (e > .85), 0, .2, 0, .4 * math.sin(3 * t), .8)
        dolly(u, (.55, .05, 1.25), (-.45, .25, 1.55), (.0, 3.9, 1.25), (.0, 3.9, 1.35), 27, (-.05, .05))
        return {}
    return anim


def s_queue(S, T):
    """The mask wanders along a line of people like a loaf of bread: a scientist, a woman, a smith, an old captain; each one turns to us with it on: the same grumpy face; above, on a wire, the crows' heads follow it from one to the next like at a tennis match."""
    P.air("park49", 1.1)
    ground((.24, .15, .055), (.17, .13, .045), amp=.04, seed=21)
    litter(70, 22)
    T0.street(9.5, 9, 6, -6.2, 1.5, .3, .03, 0)
    KN = ("curator", "lady", "mason", "captain", "clerk1", "clerk2")
    FK = [Z.folk(k, (-2.25 + .86 * i, 5.2, 0), 0, (1.0, .92, 1.08, .98, .80, 1.02)[i]) for i, k in enumerate(KN)]
    for f in FK:
        for o in list(f.H.children):
            if o.name.startswith("cph"):
                o.location.z = -90
    MK = mask("cave", None, (0, 0, 0), 1.2)
    n = 40
    WY = [(-3.6 + 7.2 * i / (n - 1), 6.2, 2.62 - .22 * (1 - ((i / (n - 1)) * 2 - 1) ** 2)) for i in range(n)]
    K.tube("wir", WY, .013, INK(), None)
    F_ = Flock(7, 0, (None, "specs", None, "cap", None, "bow", None))
    PL = [(x, 6.17, 2.64 - .22 * (1 - (x / 3.6) ** 2), 0) for x in (-2.4, -1.6, -.85, -.05, .75, 1.5, 2.3)]
    z = ziad((2.75, 4.4, 0), 0)
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = min(5., 6.2 * seg(u, .03, .97))
        i = min(4, int(g))
        k = ease(seg(g - i, .55, 1.))
        P0 = [Vector((f.R.location.x, 5.2 - .235 * f.R.scale.x, (1.03 + .20) * f.R.scale.x)) for f in FK]
        hd = [f.H.matrix_world.translation for f in FK]
        p = P0[i].lerp(P0[i + 1], k) + Vector((0, -.25 * math.sin(PI * k), .20 * math.sin(PI * k)))
        p.z = lerp(hd[i].z, hd[i + 1].z, k) + .20 + .15 * math.sin(PI * k)
        MK.location = p
        MK.rotation_euler = (0, .35 * math.sin(PI * k), .10 * math.sin(3 * t))
        for j, f in enumerate(FK):
            on = 1 - abs(g - j) if abs(g - j) < 1 else 0
            f.pose(t, (max(-1, min(1, 1.2 * (p.x - f.R.location.x))), 0), .8, .5, .08 * math.sin(2 * t + j), .0, blink=lt - .7 * j, a=(.32, -.36, 1.05 + .15 * on) if on > 0 else None, b=(-.32, -.36, 1.05 + .15 * on) if on > 0 else None, bob=.02 * abs(math.sin(7 * t)) * (on > .5))
        F_.put(t, PL, .95, gaze=tuple(p), jaw=lambda i_: .7 * abs(math.sin(8 * t + i_)) * (k < .1), nod=.15)
        zi(T, t, z, (.28, -.24, 1., .1, .3), (-.44, -.24, 1.14 + .05 * math.sin(4 * t), -.2, .5), 1, yaw=-.75, brows=.4, blink=lt - 1.6)
        dolly(u, (-.95, .15, 1.45), (.55, .15, 1.55), (-.75, 5.2, 1.42), (.65, 5.2, 1.45), 25, (.03, -.03))
        return {}
    return anim


def s_line(S, T):
    """A washing line between two roofs: shirts, a dress, a coat, socks; Burghi glides along behind the clothes and for a moment he is each one: his head over the dress, over the coat, over a baby's romper."""
    P.air("gold49", 1.1)
    roofs(9.5, 8, 7, -1.6, 1.5, .5)
    ridge(6.6, 6., -.10, 1)
    chimney((-2.6, 6.5, -.1), 1.7, .9)
    chimney((2.6, 6.5, -.1), 1.7, .9)
    n = 40
    K.tube("lin", [(-2.6 + 5.2 * i / (n - 1), 4.7, 1.32 - .10 * (1 - ((i / (n - 1)) * 2 - 1) ** 2)) for i in range(n)], .010, IVOR(), None)
    CL, m_ = [], (S0.TOM(), MUST(), PETR(), IVOR(), OLIV())
    KD = (("shirt", 0), ("dress", 1), ("coat", 2), ("romp", 3), ("shirt", 4))
    for i, (k, c) in enumerate(KD):
        x = -1.9 + .95 * i
        E = K.empty("wsh", (x, 4.7, 1.24))
        w, h, fl = dict(shirt=(.30, .62, .0), dress=(.22, .92, .24), coat=(.32, 1.0, .06), romp=(.20, .46, -.02))[k]
        nx, ny = 24, 16
        a, f = np.meshgrid(np.linspace(-1, 1, nx), np.linspace(0, 1, ny))
        ob = K.mesh("wsh", np.stack([a * (w + fl * f), .02 * np.sin(9 * a), -h * f], -1).reshape(-1, 3), OK.grid(nx, ny), m_[c], E)
        ob.modifiers.new("s", "SOLIDIFY").thickness = .02
        for q in (-1, 1):
            hb(m_[c], E, (q * (w + .10), 0, -.14), (.13, .018, .075), (0, q * .55, 0), bevel=.012)
            hb(O.WOOD(1), E, (q * w * .8, -.025, .04), (.014, .016, .06), bevel=.004)
        for j in range(3):
            if k != "dress":
                ball(BRAS(), E, (0, -.035, -.14 - .14 * j), (.020, .010, .020))
        if k == "dress":
            hb(S0.TOM(), E, (0, -.03, -.38), (.24, .012, .030), bevel=.008)
        CL.append((E, ob, a, f, w, h, fl))
    b = fug(False)
    C_ = Crow(3, hat="cap")
    LV = Leaves(24, 23, ((-4, 4), (3, 8), (-1, 3.6)))
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t, 1, .8)
        for i, (E, ob, a, f, w, h, fl) in enumerate(CL):
            wv = f * (.10 * np.sin(3.2 * t + 2.2 * a + i) + .05 * np.sin(7 * f - 5 * t + i))
            A.put(ob, np.stack([a * (w + fl * f) + .03 * f * math.sin(2 * t + i), .02 * np.sin(9 * a) + wv, -h * f], -1).reshape(-1, 3))
            E.rotation_euler = (0, .04 * math.sin(2.3 * t + i), 0)
        g = lerp(0, 4, ease(seg(u, .02, .98)))
        x = -1.9 + .95 * (int(g) + ease(seg(g - int(g), .45, 1.)))
        st = 1 - math.sin(PI * seg(g - int(g), .45, 1.))
        bu(T, t, lt, b, x, 5.05, .10, z=.34, look=(.0 + .8 * (1 - st), -.05), wide=1., brow=.9, tilt=.10 * math.sin(3 * t) * st + .12 * (1 - st), arms=(1.45, 1.45), blink=lt - 1.0)
        C_.put(t, (2.45, 6.35, 1.67), aim((2.45, 6.35, 1.67), 0, (x, 5, 1.6))[0] * .9, 1.0, (-.6, -.5), -1., .8 * (u > .7) * abs(math.sin(8 * t)), 0, .25, 0, -.3)
        dolly(u, (-.75, .35, 1.45), (.75, .45, 1.55), (-.75, 5, 1.10), (.75, 5, 1.15), 27, (.05, -.05))
        return {}
    return anim


def s_dolls(S, T):
    """A picture book cut in three strips: heads, bodies, legs: Ziad turns the lower pages: a cook, a knight, a ballerina, a diver; the uppermost page never turns: the cave man; a crow on the edge of the book pecks at the face each time."""
    P.air("room49", 1.1)
    room(3)
    hb(O.WOOD(1), None, (0, 4.6, .35), (2.4, .9, .05), bevel=.02)
    hb(LEATHER(), None, (.25, 4.75, 1.42), (.80, .05, 1.06), (0, 0, 0), bevel=.03)
    XB, YB = .25, 4.66
    pap = IVOR()
    hb(pap, None, (XB, YB, 2.02), (.70, .012, .40), bevel=.004)
    MK = mask("cave", None, (XB, YB - .08, 2.00), 1.45)
    m_ = dict(t=S0.TOM(), p=PETR(), o=OLIV(), y=MUST(), i=INK(), s=STEEL(), l=LEATHER(), w=K.pbr("n_wht", (.62, .56, .40), .8))
    TP = (("w", "i"), ("s", "s"), ("t", "y"), ("o", "l"), ("y", "p"))
    PG = []
    for k, (c, d) in enumerate(TP):
        up = K.empty("pgu", (XB - .70, YB - .012 * (5 - k) * .5, 1.28))
        hb(pap, up, (.70, 0, 0), (.69, .004, .315), bevel=0)
        hb(m_[c], up, (.70, -.010, -.02), (.24, .010, .26), bevel=.05)
        for q in (-1, 1):
            hb(m_[c], up, (.70 + q * .33, -.010, .04), (.13, .009, .065), (0, q * .7, 0), bevel=.03)
            ball(K.pbr("n_hnd", (.62, .36, .20), .7), up, (.70 + q * .43, -.012, -.07), (.05, .010, .05))
        if k == 0:
            hb(IVOR(), up, (.70, -.022, -.05), (.15, .006, .20), bevel=.01)
        elif k == 1:
            for j in range(4):
                hb(BRAS(), up, (.70, -.022, -.20 + .13 * j), (.22, .004, .012), bevel=0)
        elif k == 2:
            ball(BRAS(), up, (.70, -.022, .06), (.05, .008, .05))
        elif k == 3:
            for j in range(3):
                ball(BRAS(), up, (.70, -.022, .14 - .14 * j), (.030, .008, .030))
        else:
            hb(m_["t"], up, (.70, -.022, .0), (.05, .006, .24), bevel=.01)
        lo = K.empty("pgl", (XB - .70, YB - .012 * (5 - k) * .5, .66))
        hb(pap, lo, (.70, 0, 0), (.69, .004, .285), bevel=0)
        if k == 2:
            nn = 20
            K.mesh("tut", np.array([(.70 + .42 * math.cos(a), -.012, .28 + .30 * math.sin(a)) for a in np.linspace(PI, 2 * PI, nn)] + [(.70, -.012, .28)]), [(i, i + 1, nn) for i in range(nn - 1)], m_["y"], lo)
        for q in (-1, 1):
            hb(m_[d], lo, (.70 + q * .11, -.008, .05), (.065 if k != 2 else .035, .009, .23), bevel=.03)
            ball(m_["i"] if k != 1 else m_["s"], lo, (.70 + q * .15, -.012, -.20), (.10, .012, .045))
        PG.append((up, lo))
    for z_ in (1.62, .96):
        hb(INK(), None, (XB, YB - .02, z_), (.70, .002, .004), bevel=0)
    C_ = Crow(1)
    z = ziad((-1.25, 4.15, 0))
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        hx, hz = None, 1.2
        for k, (up, lo) in enumerate(PG):
            j = 4 - k                                                           # the nearest page turns first
            a_ = ease(seg(u, .10 + .18 * j, .20 + .18 * j)) if k > 0 else 0
            b_ = ease(seg(u, .15 + .18 * j, .25 + .18 * j)) if k > 0 else 0
            up.rotation_euler, lo.rotation_euler = (0, 0, -2.9 * a_), (0, 0, -2.9 * b_)
            up.location.y = lo.location.y = YB - .008 * (k + 1)
            if 0 < a_ < 1:
                hx = (XB - .70 + 1.2 * math.cos(2.9 * a_), 1.28)
            elif 0 < b_ < 1:
                hx = (XB - .70 + 1.2 * math.cos(2.9 * b_), .75)
        hx = hx or (XB - .30, 1.25)
        pk = max(0, math.sin(9 * t)) ** 3 * (u > .3)
        MK.rotation_euler = (0, .03 * pk * math.sin(40 * t), 0)
        C_.put(t, (1.22, 4.50, 1.98), -1.05, 1.1, (-.5, .1), -1., .8 * pk, 0, .25 * pk, 0, -.3)
        ball_x = min(1.05, max(-.95 + .3, hx[0] + 1.25))
        zi(T, t, z, (min(.52, ball_x), -.18, hx[1], .1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.75, pitch=.0, brows=.7, blink=lt - 2.2)
        dolly(u, (-.55, .15, 1.55), (.55, .05, 1.65), (-.05, 4.6, 1.32), (.10, 4.6, 1.42), lerp(25, 28, u), (-.04, .04))
        return {}
    return anim


def s_down(S, T):
    """Burghi rides over the park path upside down: on his head in a skate, the wheel in the air spins; the world is upside down for him and so is the camera for a moment; two snails look, an acorn falls up."""
    P.air("park49", 1.1)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=25)
    hb(K.pbr("n_pth", (.42, .31, .16), .95, bump=.8, bscale=12), None, (0, 4.4, .0), (9, .55, .012), bevel=0)
    litter(90, 26)
    for i in range(6):
        tree((-6.5 + 2.6 * i, 7.6 + .7 * (i % 2), 0), 1.35, 81 + i, 1.05, i)
    b = fug()
    SK = K.empty("skt", (0, 0, 0))
    hb(S0.TOM(), SK, (0, 0, .13), (.42, .13, .025), bevel=.025)
    WH = []
    for x in (-.28, .28):
        for y in (-.10, .10):
            w = K.empty("skw", (x, y, .055), SK)
            cyl(IVOR(), w, (0, 0, 0), .055, .05, (PI / 2, 0, 0))
            hb(INK(), w, (0, -.028, 0), (.040, .003, .008), bevel=0)
            WH.append(w)
    hb(MUST(), SK, (0, 0, .175), (.24, .12, .035), bevel=.03)
    SN = []
    for q in (0, 1):
        E = K.empty("snl", (0, 0, 0))
        ball(OLIV(), E, (0, 0, .03), (.13, .035, .030))
        ball(COPP(q), E, (.02, 0, .09), (.075, .05, .075))
        for y in (-.012, .012):
            K.tube("snl", [(-.10, y, .04), (-.13, y * 1.6, .12)], .006, OLIV(), E)
            ball(IVOR(), E, (-.13, y * 1.6, .125), .014)
        SN.append(E)
    C_ = Crow(4, hat="bow")
    LV = Leaves(26, 27)
    keylight(1.05, (0, 2.8, 1.4))

    def anim(t, lt, u):
        LV.put(t)
        x = lerp(-1.75, 1.15, u)
        w = .05 * math.sin(6 * t)
        bu(T, t, lt, b, x, 4.35, 0, z=.0, look=(.3, .3 * math.sin(3 * t)), wide=1.2, brow=.6, tilt=.0, arms=(1.4 + .5 * math.sin(7 * t), 1.4 - .5 * math.sin(7 * t)), blink=lt - 1.5)
        b.rotation_euler = (0, PI + w, 0)
        b.location = (x + 1.55 * math.sin(w) * .5, 4.35, 1.63)
        SK.location = (x, 4.35, .0)
        for k in WH:
            k.rotation_euler = (0, x / .055, 0)
        for i, E in enumerate(SN):
            E.location, E.scale = (.95 - .05 * t % 1 - .45 * i, 3.45 + .12 * i, .02), (1.2,) * 3
        C_.put(t, (lerp(-2.6, .35, u), 5.05, .02), .9, 1.05, (.3, .3), .4, 0, 1., 0, .35 * math.sin(2 * t), .2, .9)
        k = ease(seg(u, .30, .48)) * (1 - ease(seg(u, .72, .88)))
        dolly(u, (-.55, .15, 1.05), (.35, .35, 1.25), (x * .7, 4.4, .92), (x * .7, 4.4, .92), 25, (0, 0))
        bpy.context.scene.camera.rotation_euler.rotate_axis("Z", PI * k)
        return {}
    return anim


def s_upside(S, T):
    """In the changing tent of the scientists: a mirror with lamps; the mask is put on the wrong way round: chin up, hair down; the man under it looks for the eye holes; Ziad turns the clip board round too, to read it."""
    P.air("room49", 1.0)
    n, k = 60, 10
    a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    for i, m in enumerate((MUST(), OLIV())):
        K.mesh("tnt", np.stack([(4.4 * a), 7.0 - 1.2 * np.abs(a) ** 3 + .10 * np.sin(24 * a + i), 3.9 * f + .0 - .0 * a], -1).reshape(-1, 3), [q for j, q in enumerate(OK.grid(n, k)) if (j % (n - 1)) // 4 % 2 == i], m, None)
    hb(O.WOOD(0), None, (0, 3.6, -.06), (9, 3.6, .05), bevel=0)
    ring(BRAS(), None, (-.95, 6.0, 1.62), .72, .05, (PI / 2, 0, 0))
    cyl(K.pbr("n_mir", (.55, .58, .46), .06, metal=1.), None, (-.95, 6.02, 1.62), .70, .02, (PI / 2, 0, 0))
    BB = [ball(glow("n_blb", (1, .82, .46), 1.3), None, (-.95 + .86 * math.cos(2 * PI * i / 12), 5.95, 1.62 + .86 * math.sin(2 * PI * i / 12)), .055) for i in range(12)]
    hb(O.WOOD(1), None, (-.95, 5.9, .62), (.95, .28, .04), bevel=.02)
    for x in (-1.75, -.15):
        hb(O.WOOD(1), None, (x, 5.95, .3), (.04, .2, .3), bevel=.01)
    for i in range(4):
        V.lathe("jar", [(0, 0), (.06, 0), (.07, .10), (.05, .13), (0, .13)], (S0.TOM(), MUST(), IVOR(), PETR())[i], None, n=30).location = (-1.6 + .22 * i, 5.78, .66)
    fo = Z.folk("clerk2", (-.35, 4.9, 0), .0, 1.1)
    MK = mask("cave", None, (0, 0, 0), 1.38)
    z = ziad((1.15, 4.5, 0), 0)
    CB = K.empty("clp", (0, 0, 0))
    hb(O.WOOD(1), CB, (0, 0, 0), (.15, .008, .20), bevel=.01)
    hb(IVOR(), CB, (0, -.011, -.01), (.13, .003, .17), bevel=0)
    hb(BRAS(), CB, (0, -.018, .185), (.05, .012, .02), bevel=.006)
    ball(RUBB(), CB, (0, -.018, .03), (.055, .004, .070))
    ball(LEATHER(), CB, (0, -.020, .095), (.060, .004, .030))
    for j in range(3):
        hb(INK(), CB, (0, -.016, -.07 - .035 * j), (.09, .002, .005), bevel=0)
    keylight(1.05, (0, 2.8, 1.5))
    assert BB

    def anim(t, lt, u):
        on = ease(seg(u, .08, .30))
        tn = ease(seg(u, .06, .22))
        gr = seg(u, .36, .62) * (1 - seg(u, .70, .76))
        fo.pose(t, (.0, .2), 1.2, .8, .22 * math.sin(4 * t) * gr, .06, .05 * math.sin(3 * t), blink=lt - 9, a=(.30 + .10 * gr * math.sin(6 * t), -.38, lerp(1.0, 1.32, on)), b=(-.30 - .10 * gr * math.cos(5 * t), -.38, lerp(1.0, 1.32, on)))
        bpy.context.view_layer.update()
        h = fo.H.matrix_world.translation
        MK.location = Vector((h.x, lerp(4.25, h.y - .06, on), lerp(1.05, h.z + .20, on)))
        MK.rotation_euler = (0, PI * tn + .04 * math.sin(5 * t) * gr, .22 * math.sin(4 * t) * gr)
        cx = Vector((.98, 3.98, 1.18))
        cr = ease(seg(u, .56, .68))
        CB.location, CB.rotation_euler = cx, (-.35, PI * cr, -.12)
        zi(T, t, z, (.02, -.44, 1.08, .1, .3), (-.34, -.42, 1.10, -.1, .3), 1, yaw=-.55 * (1 - .6 * seg(u, .5, .6)), pitch=-.05, tilt=.22 * cr, brows=.7, blink=lt - 1.9)
        dolly(ease(u), (.65, .05, 1.45), (-.25, .45, 1.55), (.20, 4.9, 1.25), (.12, 4.9, 1.38), lerp(25, 29, u), (.05, -.04))
        return {}
    return anim


def s_beg(S, T):
    """Burghi on his knees (on his wheel) holds Ziad by the leg and slides after him over the polished floor, leaving a trail; Ziad walks on and says nothing; along the wall the portraits turn away one by one."""
    P.air("room49", 1.05)
    wl = K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6)
    hb(wl, None, (0, 6.4, 2.), (9, .08, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 6.32, .45), (9, .03, .45), bevel=0)
    hb(O.WOOD(1), None, (0, 3.2, -.06), (9, 3.4, .05), bevel=0)
    K.mesh("rug", np.array([(-9, 3.6, .003), (9, 3.6, .003), (9, 5.4, .003), (-9, 5.4, .003)]), [(0, 1, 2, 3)], K.pbr("n_rug", (.36, .070, .028), .95, bump=.5), None)
    PC, C_ = [], []
    for i in range(6):
        x = -3.4 + 1.36 * i
        hb(BRAS(), None, (x, 6.28, 1.92), (.40, .04, .50), bevel=.03)
        hb((K.pbr("n_pk1", (.30, .20, .07), .9), K.pbr("n_pk2", (.12, .20, .15), .9))[i % 2], None, (x, 6.235, 1.92), (.34, .01, .44), bevel=0)
        c = Crow(i, hat=("specs", "tie", "cap", "bow", None, "specs")[i])
        C_.append((c, x))
    b = fug()
    z = ziad()
    keylight(1.05, (0, 2.8, 1.4))

    def anim(t, lt, u):
        x = lerp(-1.35, 1.35, u)
        st = 5.2 * t
        z.location, z.rotation_euler = (x + .30, 4.7, .02 * abs(math.sin(st))), (0, .03 * math.sin(st), PI / 2 * .62)
        zi(T, t, z, (.30, -.10 + .10 * math.sin(st), .98, .1, .1), (-.30, -.10 - .10 * math.sin(st), .98, -.1, .1), 1, yaw=.10 - .5 * seg(u, .6, .7), pitch=.0, brows=.1, blink=lt - 1.3)
        bu(T, t, lt, b, x - .52, 4.45, -.75, z=-.10, look=(.6, .7), wide=1.6, brow=1.6, tilt=.14 * math.sin(5 * t), nod=-.20, arms=(1.75, 1.95 + .2 * math.sin(8 * t)), blink=lt - 9)
        b.rotation_euler = (0, .24 + .04 * math.sin(6 * t), -.75)
        for i, (c, cx) in enumerate(C_):
            k = ease(seg(x - cx, -.7, .2))
            c.put(t, (cx, 6.20, 1.52), 1.9 * k, .95, (lerp(max(-.8, min(.8, x - cx)), 0, k), -.4), lerp(-.8, .4, k), 0, 0, 0, 0, 0, .8)
        dolly(u, (-1.05, .15, 1.35), (.95, .25, 1.45), (x * .8, 4.9, 1.12), (x * .8, 4.9, 1.12), 26, (.04, -.04))
        return {}
    return anim


def s_turned(S, T):
    """What the man with the upside-down face sees: a bough, seven crows look, think; the first tilts by a quarter, by a half; click, click, click: seven heads hang upside down: AHA!; the scream, and the picture itself turns over and runs."""
    P.air("gold49", 1.05)
    ground((.20, .18, .060), (.25, .155, .050), amp=.05, seed=29)
    litter(60, 30)
    for i in range(5):
        tree((-6 + 3 * i, 9.5 + (i % 2), 0), 1.6, 91 + i, 1.1, i)
    K.tube("bgh", [(-4.2, 4.4, 1.05), (-1.5, 4.3, 1.20), (1.2, 4.3, 1.24), (3.8, 4.5, 1.42)], .085, BARK(), None, [1.5, 1.1, .8, .5])
    for x, z_ in ((-2.4, 1.0), (.4, 1.05), (2.2, 1.1)):
        ball(COPP(1), None, (x, 4.25, z_), (.13, .03, .09), (0, .6, 0))
    F_ = [Crow(i, i % 3 == 0, (None, "specs", None, "cap", None, "bow", None)[i]) for i in range(7)]
    LV = Leaves(30, 31)
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t, 1. if u > .7 else .5, 1.)
        sc = u > .70
        for i, c in enumerate(F_):
            x = -1.86 + .62 * i
            j = (3, 2, 4, 1, 5, 0, 6).index(i)
            a = .8 * ease(seg(u, .10 + .035 * j, .15 + .035 * j)) + (PI - .8) * ease(seg(u, .42 + .03 * j, .48 + .03 * j))
            c.put(t, (x, 4.26, 1.255 + .055 * (x + 1.9) / 1.9), -.18 * x, .98, (0, -.1), lerp(-.3, -1., seg(u, .4, .7)), .95 * sc * abs(math.sin(9 * t + i)), .8 * sc, 0, a, 0, .8 + .5 * sc)
        k = ease(seg(u, .72, .84))
        bb = .035 * abs(math.sin(7 * t))
        dolly(u, (-.25, -.15, 1.60 + bb), (.20, .95, 1.62 + bb), (.0, 4.3, 1.45), (.0, 4.3, 1.50), lerp(24, 27, u), (.03, -.03))
        bpy.context.scene.camera.rotation_euler.rotate_axis("Z", PI * k + .06 * math.sin(20 * t) * sc)
        return {}
    return anim


def s_police(S, T):
    """A crossing in the evening: seven crows with police caps, one on a box directs with two paddles, a small car with a tomato lamp on its roof and a crow at the wheel; Burghi with a false moustache stands against the wall in the beam, both hands up."""
    P.air("dusk49", .9)
    T0.cobbles()
    T0.street(7.4, 9, 9, -5.2, 1.25, 1.2, .02, 0)
    CA = Car(MUST())
    LA = K.empty("lam", (.08, 0, .80), CA.E)
    cyl(INK(), LA, (0, 0, -.03), .07, .04)
    ball(glow("n_red", (1, .22, .06), 2.6), LA, (0, 0, .03), (.055, .055, .070))
    li = K.light("SPOT", (0, 0, 0), 340, (1, .30, .08), .05, tgt=(-3, 0, .3), parent=LA, angle=50)
    hb(O.WOOD(1), None, (-.85, 4.6, .16), (.24, .20, .16), bevel=.02)
    F_ = [Crow(i, True, "cap") for i in range(7)]
    PD = []
    for q in (-1, 1):
        E = K.empty("pad", (0, 0, 0))
        cyl(IVOR(), E, (0, 0, 0), .013, .26)
        cyl(S0.TOM(), E, (0, 0, .22), .10, .02, (PI / 2, 0, 0))
        hb(IVOR(), E, (0, -.012, .22), (.065, .003, .015), bevel=0)
        PD.append(E)
    b = fug()
    H_ = bpy.data.objects["b_head"]
    MO = K.empty("mou", (0, -.315, .105), H_)
    for q in (-1, 1):
        ball(LEATHER(), MO, (q * .075, 0, 0), (.085, .025, .032), (0, q * .35, 0))
    BM = K.light("SPOT", (-1.6, 2.4, 2.3), 500, (1, .84, .52), .05, tgt=(.95, 4.9, .8), angle=24)
    keylight(.85, (0, 2.8, 1.4))
    assert BM and li

    def anim(t, lt, u):
        LA.rotation_euler = (0, 0, 7 * t)
        cx = lerp(4.2, 2.35, ease(seg(u, .0, .28)))
        CA.put(t, (cx, 5.35, 0), .12, 1.05, -cx / .15, .6 * math.exp(-((u - .30) / .03) ** 2))
        F_[0].put(t, (cx + .05, 5.02, .28), -.75, .95, (-.3, .1), -1., 0, 0, 0, 0, -.2)
        p = (-.85, 4.6, .32)
        g = math.sin(5 * t)
        F_[1].put(t, p, .35, 1.1, (.4, .2), -1., .9 * (int(3 * t) % 2), 0, .05, .06 * g, .3, .9, .55, .5 * g)
        for q, E in zip((-1, 1), PD):
            E.location = (p[0] + q * .40, p[1] - .10, p[2] + .28 + .12 * g * q)
            E.rotation_euler = (0, q * (.9 - .5 * g * q), 0)
        for i in range(2, 7):
            j = i - 2
            x, y_ = (-1.75, -.10, .32, 1.62, -2.35)[j], (5.0, 5.7, 3.95, 4.1, 4.5)[j]
            c = F_[i]
            yw, lk = aim((x, y_, 0), 0, (.92, 4.95, 1.1))
            c.put(t, (x + .10 * math.sin(2 * t + j), y_, 0), yw * .8, .92, (.3, .5), -1., .8 * abs(math.sin(7 * t + j)) * ((int(2 * t) + j) % 3 == 0), .4, 0, 0, 0)
        MO.rotation_euler = (0, .7 * ease(seg(u, .55, .62)), 0)
        MO.location.z = .105 - .05 * seg(u, .55, .62)
        bu(T, t, lt, b, .92, 4.95, -.08, z=-.01, look=(.8 * math.sin(4 * t), .0), wide=1.5, brow=1.4, tilt=.05 * math.sin(28 * t), arms=(2.75, 2.75), blink=lt - 9)
        dolly(u, (-.65, -.10, 1.35), (.45, .15, 1.65), (.35, 4.9, .92), (.45, 4.9, .98), 23, (-.05, .05))
        return {}
    return anim
