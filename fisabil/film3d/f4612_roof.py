"""FILM 46, scene 12: he trained on my roof.

Lines: 0 Z then the bears laid eggs... and they hatched well! | 1 B children whose mother... is an astronaut! | 2 Z but who taught a small bear all these tricks? | 3 B did he come from another planet?! | 4 Z no! his home is a drop of water... and the drop dries! | 5 B so he learned to wait for the rain! | 6 Z and who bears dryness... bears many things! | 7 B he did not train in the space centre... but on the roof of my house! | 8 Z and his family is on Earth since five hundred million years!"""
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
SOURCES = [(0, 0, "Discover"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_eggs)), dict(t0=w(1) - .3, f=live(s_kids)), dict(t0=w(2) - .3, f=live(s_tricks)), dict(t0=w(3) - .3, f=live(s_ufo)),
            dict(t0=w(4) - .3, f=live(s_home)), dict(t0=w(5) - .3, f=live(s_rain)), dict(t0=w(6) - .3, f=live(s_shield)), dict(t0=w(7) - .3, f=live(s_roof)),
            dict(t0=w(8) - .3, f=live(s_family))]


def _egg(par=None, s=.10):
    em = K.pbr("o_egg", (.86, .54, .14), .35, sss=.5, emit=(.9, .5, .12), es=.12)
    E = K.empty("egg", (0, 0, 0), par)
    ball(em, E, (0, 0, 0), s * .98)
    for j in range(26):
        zz = 1 - 2 * (j + .5) / 26
        q = math.sqrt(1 - zz * zz)
        ball(em, E, (s * q * math.cos(2.4 * j), s * q * math.sin(2.4 * j), s * zz), s * .17)
    return E


def s_eggs(S, T):
    """A nest of moss under a big lamp; five golden eggs shake one after another like popcorn, pop, half shells fly up as caps, five bear cubs with shells on their heads; Ziad ducks."""
    P.air("moss46", 1.2)
    ground()
    M_ = moss(18, 21)
    NS = K.empty("nst", (.45, 3.5, 0))
    r = random.Random(3)
    for i in range(70):
        a = 2 * PI * i / 70 + r.uniform(-.05, .05)
        q = .72 + r.uniform(-.08, .08)
        K.tube("nst", [(q * math.cos(a), q * math.sin(a), .10 + r.uniform(0, .16)), (q * math.cos(a + .35), q * math.sin(a + .35), .16 + r.uniform(0, .14)), (q * math.cos(a + .7), q * math.sin(a + .7), .08 + r.uniform(0, .16))], .020, GREEN(i), NS)
    EG = [_egg(None, .22) for _ in range(5)]
    KD = [Dab(bow=False) for _ in range(5)]
    em = K.pbr("o_egg", (.86, .54, .14), .35, sss=.5, emit=(.9, .5, .12), es=.12)
    SH = []
    for i in range(5):
        o = V.lathe("shl", [(.21, .02), (.20, .10), (.14, .18), (0, .22)], em, None, n=40)
        SH.append(o)
    PS = [(-.42, .05), (-.12, -.32), (.02, .22), (.36, -.22), (.48, .18)]
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        for i, E in enumerate(M_):
            E.rotation_euler.x = .04 * math.sin(t + i)
        for i, (x, y) in enumerate(PS):
            tp = .26 + .11 * i
            p = Vector((.45 + x, 3.5 + y, .26))
            sh = math.sin(36 * t + i) * seg(u, tp - .10, tp) * (u < tp)
            EG[i].location, EG[i].rotation_euler = (p + Vector((0, 0, .03 * abs(sh))) if u < tp else (0, 0, -9)), (0, .25 * sh, i)
            f = max(0, u - tp) * dur
            k = ease(min(1, f * 3.5))
            jp = .5 * max(0, math.sin(PI * min(1, f / .55)))
            KD[i].put(t + i, p + Vector((0, 0, -.18 + jp)), -.4 + .2 * i, up=.95, wave=1., look=(.2 * math.sin(2 * t + i), .2), wide=1.25, brow=.7, s=.40 * k + .001, jaw=.6 * (f > 0), blink=lt - 2.4 - .1 * i)
            g = min(f, 1.2)
            h = 1.0 + 2.6 * g - 2.9 * g * g
            top = p + Vector((0, -.02, .42 + jp))
            SH[i].location = (Vector((p.x, p.y, max(top.z, h))) if f > 0 else Vector((0, 0, -9)))
            SH[i].rotation_euler = (0, (5.2 * g if h > top.z else 0) + .10, 0)
            SH[i].scale = (.62,) * 3
        z.location = (-.98, 3.3, 0)
        s = ease(seg(u, .26, .32)) * (1 - ease(seg(u, .72, .82)))
        zi(T, t, z, (.36, -.22, lerp(1.05, 1.62, s), .1, .8), (-.32, -.20, lerp(1.0, 1.62, s), -.1, .8), 1, yaw=.55, lean=.06 * s, pitch=.10, brows=1.1, blink=lt - .9)
        dolly(u, (-.40, .10, 1.45), (.30, .35, 1.20), (-.05, 3.7, 1.02), (.10, 3.7, .92), 28, (.05, -.04))
        return {}
    return anim


def s_kids(S, T):
    """A nursery row: five cubs on a bench look at a round photograph on the wall: mother with the Earth behind; Burghi as a teacher with a pointer, wipes an eye; the smallest one salutes the wrong way."""
    P.air("eve46", 1.2)
    ground((.42, .24, .09), (.34, .175, .06))
    hb(K.pbr("o_wlk", (.60, .36, .13), .9), None, (0, 6.2, 2.5), (6, .05, 3), bevel=0)
    for i in range(20):
        ball((S0.TOM(), MUST(), PETR())[i % 3], None, (-4.6 + .5 * i, 6.12, 3.3 - .10 * math.sin(PI * (i % 5) / 4)), (.10, .02, .12))
    FR = K.empty("frm", (.55, 6.05, 2.12))
    ring(O.BRASS(), FR, (0, -.03, 0), .92, .075, (PI / 2, 0, 0))
    cyl(K.pbr("o_nsk", (.010, .016, .022), .9), FR, (0, .02, 0), .92, .03, (PI / 2, 0, 0), n=80)
    for i in range(16):
        ball(glow("i_str", (1, .92, .66), 1.4), FR, (.85 * math.sin(2.4 * i) * math.sqrt(i / 16), -.01, .85 * math.cos(2.4 * i) * math.sqrt(i / 16)), .012)
    ball(K.pbr("i_eb", (.020, .15, .20), .35, coat=.6), FR, (.30, -.01, -.28), (.42, .03, .42))
    ball(K.pbr("i_eg", (.09, .24, .05), .9), FR, (.20, -.035, -.18), (.17, .01, .11))
    ball(K.pbr("i_eg", (.09, .24, .05), .9), FR, (.45, -.035, -.42), (.12, .01, .10))
    m_ = Dab(par=FR)
    hb(O.WOOD(1), None, (.62, 3.75, .30), (1.02, .20, .035), bevel=.01)
    for x in (-.25, 1.5):
        hb(O.WOOD(1), None, (x, 3.75, .13), (.035, .17, .14), bevel=.006)
    KD = [Dab(kid=(i == 2), bow=False) for i in range(5)]
    b = master()
    PO = K.empty("ptr", (0, 0, 0))
    cyl(O.WOOD(0), PO, (0, 0, .5), .014, 1.0)
    ball(S0.TOM(), PO, (0, 0, 1.0), .03)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        m_.put(t, (-.24, -.22, -.42), .1, up=.95, wave=1., look=(0, .1), wide=1.1, brow=.5, s=.78)
        for i, d in enumerate(KD):
            tu = ease(seg(u, .10 + .03 * i, .22 + .03 * i)) * (1 - ease(seg(u, .60 + .02 * i, .70 + .02 * i)))
            d.put(t + .7 * i, (-.18 + .40 * i, 3.72, .33 + .03 * abs(math.sin(5 * t + i)) * (u > .7)), lerp(.05, PI * .86, tu), up=.9, wave=1. if u > .70 else .1, look=(0, .3), wide=1.2, brow=.7, s=.42, blink=lt - 1.1 - .17 * i)
        k = ease(seg(u, .06, .18)) * (1 - ease(seg(u, .56, .66)))
        c = Vector((-.62, 2.98, 1.12))
        PO.location, PO.rotation_euler = c, (-.55 * k, lerp(.2, .85, k), 0)
        q = ease(seg(u, .62, .74))
        bu(T, t, lt, b, -1.02, 3.25, lerp(.45, .30, q), look=(lerp(.6, .3, q), lerp(.4, -.1, q)), wide=lerp(1.1, .8, q), brow=lerp(.5, 1.3, q), tilt=.06 + .05 * math.sin(3 * t), nod=.10 * q, arms=(lerp(1.4, 2.65, q), 1.95), blink=lt - 1.2)
        dolly(u, (.40, .10, 1.45), (-.10, .30, 1.35), (.05, 4.2, 1.35), (.10, 4.0, 1.12), 28, (-.04, .04))
        return {}
    return anim


def s_tricks(S, T):
    """A shelf of trophies like a wall: a block of ice, an oven glove, a cannon ball, a rocket, all with his picture; Ziad scratches his head, looks behind the shelf, a book: How to be a bear, one page, empty."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    hb(K.pbr("o_wlp", (.10, .26, .22), .9), None, (0, 6.2, 2.5), (6, .05, 3), bevel=0)
    for i in range(3):
        hb(O.WOOD(1), None, (.55, 4.6, .62 + .72 * i), (1.45, .24, .03), bevel=.01)
    for x in (-.92, 2.02):
        hb(O.WOOD(1), None, (x, 4.6, 1.2), (.04, .26, 1.2), bevel=.01)
    IT = []
    for i in range(8):
        x, zz = -.52 + .72 * (i % 4), .66 + .72 * (i // 4 + (0 if i < 4 else 0)) + (0 if i < 4 else 0)
        E = K.empty("itm", (x, 4.55, zz))
        hb(O.WOOD(0), E, (0, 0, .04), (.15, .13, .04), bevel=.01)
        k = i % 4
        if i in (0, 5):
            hb(K.pbr("o_brg", (.60, .72, .60), .25, coat=.7, sss=.4), E, (0, 0, .22), (.13, .11, .13), (0, .1, .2), bevel=.03)
        elif i in (1, 6):
            ball(S0.TOM(), E, (0, 0, .24), (.12, .06, .15))
            ball(S0.TOM(), E, (.12, 0, .20), (.05, .05, .08), (0, .5, 0))
            hb(CREAM(), E, (0, 0, .11), (.11, .065, .035), bevel=.015)
        elif i in (2, 7):
            ball(INK(), E, (0, 0, .20), .13)
            ball(glow("o_spk", (1, .66, .18), 1.6), E, (.05, 0, .37), .025)
            K.tube("itm", [(0, 0, .32), (.03, 0, .36)], .012, LEATHER(), E)
        else:
            V.lathe("itm", [(0, .10), (.07, .10), (.09, .26), (.06, .42), (0, .50)], CREAM(), E, n=30)
            for q in (-1, 1):
                hb(PETR(), E, (q * .10, 0, .15), (.04, .008, .07), (0, q * -.3, 0), bevel=.004)
        IT.append((E, k))
    d = Dab()
    BK = K.empty("bok", (0, 0, 0))
    L_, R_ = K.empty("bkl", (0, 0, 0), BK), K.empty("bkr", (0, 0, 0), BK)
    for q, E in ((-1, L_), (1, R_)):
        hb(MUST(), E, (q * .13, .012, 0), (.13, .008, .18), bevel=.004)
        hb(CREAM(), E, (q * .125, -.002, 0), (.12, .008, .17), bevel=.003)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, (E, k) in enumerate(IT):
            E.scale = (1 + .16 * math.sin(PI * seg(u, .04 + .045 * i, .14 + .045 * i)),) * 3
        d.put(t, (1.05, 4.52, 2.12), -.4, up=.6, look=(-.5, -.6), wide=1.0, brow=.3, s=.42, wave=.5, blink=lt - 1.2)
        z.location = (-.62, 3.35, 0)
        k = ease(seg(u, .46, .58))
        c = Vector(z.location) + Vector((.26, -.42, 1.12))
        BK.location, BK.rotation_euler = (c if k > .02 else Vector((0, 0, -9))), (-.5, 0, 0)
        o = ease(seg(u, .62, .72))
        L_.rotation_euler, R_.rotation_euler = (0, 0, 1.5 * (1 - o) + .15), (0, 0, -1.5 * (1 - o) - .15)
        s = .05 * math.sin(11 * t)
        zi(T, t, z, (lerp(.30, .40, k), lerp(-.18, -.40, k), lerp(1.80 + s, 1.05, k), .1, .3), (lerp(-.28, .10, k), lerp(-.26, -.40, k), 1.03, -.1, .4), 1, yaw=lerp(.75, .10, k), pitch=lerp(-.05, .16, k), brows=lerp(1., 1.3, o), blink=lt - 1.)
        dolly(u, (.35, .05, 1.60), (-.20, .55, 1.40), (.25, 4.0, 1.35), (-.15, 3.8, 1.25), 28, (.04, -.04))
        return {}
    return anim


def s_ufo(S, T):
    """Burghi in a tin foil... in a colander hat with two spoons as antennae at a homemade radio; a round golden saucer with a tent for a dome lands behind him; the lid opens: Dabdoub, shakes his head: no."""
    P.air("orb46", 1.1)
    stars(160)
    ground((.36, .20, .08), (.30, .16, .055))
    UF = K.empty("ufo", (0, 0, 0))
    V.lathe("ufo", [(0, -.18), (.45, -.14), (1.05, .06), (1.12, .10), (1.05, .15), (.55, .28), (.50, .28)], O.BRASS(), UF, n=90)
    LM = [ball(glow("o_lon", (1, .72, .24), 1.1), UF, (1.0 * math.cos(2 * PI * i / 12), 1.0 * math.sin(2 * PI * i / 12), .165), .055) for i in range(12)]
    LD = K.empty("ulh", (0, .48, .28), UF)
    n, m = 49, 12
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    P_ = np.stack([.50 * np.sin(PI / 2 * f) * np.cos(a), .50 * np.sin(PI / 2 * f) * np.sin(a) - .48, .56 * np.cos(PI / 2 * f)], -1).reshape(-1, 3)
    for g in range(2):
        K.mesh("ufd", P_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 6) % 2) == g], (S0.TOM(), CREAM())[g], LD).modifiers.new("s", "SOLIDIFY").thickness = .015
    d = Dab(par=UF)
    b = master(hat_=False)
    H_ = bpy.data.objects["b_head"]
    CO = K.empty("col", (0, .02, .22), H_)
    V.lathe("col", [(.33, 0), (.36, .01), (.30, .16), (.16, .25), (0, .27)], K.pbr("o_slv", (.72, .68, .56), .15, metal=.9), CO, n=60)
    for i in range(24):
        ball(INK(), CO, (.32 * math.cos(2.4 * i) * (.98 - .014 * i), .32 * math.sin(2.4 * i) * (.98 - .014 * i), .06 + .0065 * i), .014)
    for q in (-1, 1):
        K.tube("col", [(q * .14, 0, .20), (q * .22, 0, .42)], .012, O.BRASS(), CO)
        ball(O.BRASS(), CO, (q * .24, 0, .48), (.045, .018, .070), (0, q * .3, 0))
    RD = K.empty("rdo", (-1.05, 2.85, 0))
    hb(O.WOOD(1), RD, (0, 0, .32), (.32, .20, .32), bevel=.02)
    for i in range(3):
        cyl((S0.TOM(), MUST(), CREAM())[i], RD, (-.18 + .18 * i, -.21, .22), .055, .04, (PI / 2, 0, 0), n=30)
    cyl(CREAM(), RD, (0, -.205, .46), .10, .02, (PI / 2, 0, 0), n=40)
    K.tube("rdo", [(.22, 0, .64), (.36, 0, 1.05)], .010, O.BRASS(), RD)
    l = K.light("SPOT", (.95, 4.4, 2.2), 10, (1, .80, .46), .4)
    l.data.spot_size = 1.3
    l.visible_glossy = False
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .46))
        UF.location, UF.rotation_euler = (lerp(3.6, .85, k), lerp(9, 4.35, k), lerp(4.2, .46, k) + .04 * math.sin(3 * t) * (1 - k)), (.10 * math.sin(2 * t) * (1 - k), .10 * math.sin(1.7 * t) * (1 - k), .8 * t * (1 - k))
        for i, o in enumerate(LM):
            o.scale = (.055 if (int(6 * t) + i) % 3 else .025,) * 3
        l.location, l.data.energy = UF.location + Vector((0, 0, -.1)), 200 * math.sin(PI * seg(u, .2, .6))
        op = ease(seg(u, .54, .64))
        LD.rotation_euler = (-1.7 * op, 0, 0)
        no = .55 * math.sin(9 * t) * seg(u, .74, .78)
        d.put(t, (0, .05, .02 + .16 * op), 0, up=.95, look=(-.3, .0), wide=1.0, brow=.0, s=.62, turn=no, blink=lt - 2.4, wave=.0)
        q = ease(seg(u, .48, .58))
        s = .02 * math.sin(30 * t)
        bu(T, t, lt, b, -.52, 3.25, lerp(-.35, .55, q), look=(lerp(-.4, .7, q), lerp(-.2, .1, q)), wide=lerp(1.2, 1.7, q), brow=lerp(.4, 1.3, q), tilt=s * (1 - q) + .06 * q, arms=(lerp(1.35, 2.3, q), lerp(2.5, 2.3, q)), blink=lt - 1.)
        dolly(u, (-.45, -.10, 1.25), (.15, .10, 1.35), (-.05, 4.0, 1.18), (.10, 4.0, 1.12), 28, (-.05, .05))
        return {}
    return anim


def s_home(S, T):
    """A single drop on a leaf like a glass house: in it a sofa, a lamp, Dabdoub reads the paper; the Sun comes round the stalk, the walls draw in, he folds the paper, draws in his legs, click, light off."""
    P.air("moss46", 1.2)
    M_ = moss(16, 31)
    ground()
    n = 30
    a, f = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, n))
    LF = K.empty("lef", (.45, 3.7, .42))
    K.mesh("bgl", np.stack([2.1 * (f - .40) * 1.3, .80 * a * np.sin(PI * np.clip(f, .02, .98)) ** .6, .10 * np.sin(PI * f) + .06 * a ** 2], -1).reshape(-1, 3), OK.grid(14, n), GREEN(1), LF).modifiers.new("s", "SOLIDIFY").thickness = .04
    BA = ball(DROP(), None, (0, 0, -9), 1.)
    SO = K.empty("sof", (.50, 3.85, .53))
    hb(S0.TOM(), SO, (0, 0, .10), (.34, .16, .08), bevel=.05)
    hb(S0.TOM(), SO, (0, .15, .28), (.34, .05, .16), bevel=.05)
    for q in (-1, 1):
        hb(S0.TOM(), SO, (q * .35, 0, .18), (.05, .16, .13), bevel=.04)
    LP = K.empty("flp", (.98, 3.85, .53))
    cyl(O.BRASS(), LP, (0, 0, .28), .010, .56)
    cyl(O.BRASS(), LP, (0, 0, .01), .07, .02)
    ON = V.lathe("flp", [(.14, .50), (.07, .66)], glow("o_shd", (1, .70, .28), 1.0), LP, n=40)
    OFF = V.lathe("flp", [(.14, .50), (.07, .66)], MUST(), LP, n=40)
    d = Dab()
    NP = K.empty("nwp", (0, 0, 0))
    NQ = [hb(CREAM(), NP, (q * .11, 0, 0), (.11, .004, .15), (0, 0, q * .22), bevel=0) for q in (-1, 1)]
    for q in (-1, 1):
        for i in range(4):
            hb(INK(), NP, (q * .11, -.012, .09 - .05 * i), (.08, .002, .008), (0, 0, q * .22), bevel=0)
    assert NQ
    SU = ball(glow("o_sun", (1, .70, .18), 1.2), None, (0, 0, -9), .9)
    VP = Puffs(12, (.86, .82, .62), .25)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, E in enumerate(M_):
            E.rotation_euler.x = .03 * math.sin(t + i)
        k = ease(seg(u, .34, .86))
        SU.location = (lerp(-6.5, 3.4, ease(seg(u, .06, .60))), 18, 4.6)
        r_ = lerp(1., .02, k)
        BA.location, BA.scale = (.62, 3.85, .52 + .52 * r_), (.88 * r_ + .02 * math.sin(3 * t) * r_, .62 * r_, .66 * r_)
        VP.put(.6 * t, (.62, 3.9, 1.2), (.1, 0, 1.1), .14 * seg(u, .3, .4) * (1 - seg(u, .84, .92)))
        rd = 1 - ease(seg(u, .46, .54))
        tu = ease(seg(u, .56, .82))
        d.put(t * (1 - tu), (.50, 3.76, .66), 0, tun=tu, up=.8 * (1 - tu), look=(0, -.3 if rd > .5 else .3), wide=1., brow=lerp(.2, .8, 1 - rd), s=.42, blink=lt - 1.4)
        NP.location, NP.rotation_euler, NP.scale = (.50, 3.50, lerp(.72, .92, rd)), (-.35, 0, 0), (max(.05, rd), 1, 1)
        off = u > .84
        ON.location.z, OFF.location.z = (0, -9) if not off else (-9, 0)
        z.location = (-1.0, 3.2, 0)
        zi(T, t, z, (.48, -.24, 1.12 - .12 * k, .1, .7), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.08, brows=.8, blink=lt - 1.)
        dolly(u, (-.40, .20, 1.40), (.35, .75, 1.10), (.0, 3.8, 1.02), (.25, 3.8, .88), 29, (.04, -.04))
        return {}
    return anim


def s_rain(S, T):
    """A row of little barrels at a bus stop of twigs, with a sign: a drop; Burghi waits among them with a newspaper, years of dust; one drop on his nose: rain! all unfold, umbrellas shut, they dance in the puddles."""
    P.air("dry46", 1.15)
    ground((.40, .25, .085), (.30, .17, .05))
    moss(16, 41, dry=True)
    ds = [Dab(bow=(i == 1)) for i in range(4)]
    SG = K.empty("bst", (1.75, 3.9, 0))
    cyl(O.WOOD(0), SG, (0, 0, .85), .035, 1.7)
    cyl(CREAM(), SG, (0, -.03, 1.55), .28, .05, (PI / 2, 0, 0), n=50)
    ring(S0.TOM(), SG, (0, -.05, 1.55), .28, .030, (PI / 2, 0, 0))
    ball(PETR(), SG, (0, -.07, 1.49), (.10, .02, .10))
    K.prim("cone", "bst", PETR(), SG, loc=(0, -.07, 1.62), radius1=.085, radius2=.004, depth=.16, vertices=24).scale = (1, .2, 1)
    RD = [(cyl(DROP(), None, (0, 0, -9), .012, .22), random.Random(i)) for i in range(70)]
    RQ = [(r.uniform(-2.6, 2.8), r.uniform(2.6, 6), r.random()) for _, r in RD]
    SPL = [(ring(DROP(), None, (0, 0, -9), 1., .010, (0, 0, 0)), i) for i in range(18)]
    r = random.Random(9)
    SQ = [(r.uniform(-1.8, 2.), r.uniform(2.7, 4.4), r.random()) for _ in SPL]
    b = master()
    DU = [ball(K.pbr("o_dst", (.62, .44, .18), .9), bpy.data.objects["b_head"], (.20 * math.cos(2.4 * i), .20 * math.sin(2.4 * i), .33 + .02 * (i % 3)), (.06, .06, .025)) for i in range(14)]
    keylight(1.2, (0, 2.8, 1.3))
    hit = .40

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        rn = seg(u, hit + .06, hit + .16)
        for i, ((o, _), (x, y, p)) in enumerate(zip(RD, RQ)):
            f = (1.7 * t + p) % 1
            if i == 0 and u < hit:
                g = seg(u, hit - .10, hit)
                o.location = (-.62, 3.02, lerp(3.4, 1.35, g)) if g > 0 else (0, 0, -9)
            else:
                o.location = (x, y, 3.4 - 3.4 * f) if i / 70 < rn else (0, 0, -9)
        for (o, i), (x, y, p) in zip(SPL, SQ):
            f = (1.7 * t + p) % 1
            o.location, o.scale = ((x, y, .02) if i / 18 < rn else (0, 0, -9)), (.02 + .20 * f,) * 3
        for i, o in enumerate(DU):
            o.scale = (.06 * (1 - rn) + .001, .06 * (1 - rn) + .001, .025 * (1 - rn) + .001)
        for i, d in enumerate(ds):
            k = 1 - ease(seg(u, hit + .12 + .04 * i, hit + .30 + .04 * i))
            j = abs(math.sin(5.5 * t + i)) * (k < .05)
            d.put(t + i, (-.02 + .44 * i, 3.45 + .22 * (i % 2), .02 + .12 * j), lerp(-1.1, .3 * math.sin(3 * t + i), 1 - k), tun=k, up=.95 * (1 - k), wave=1., look=(0, .4), wide=1.2, brow=.7, s=.62, jaw=.6 * j, blink=lt - 3.)
        q = ease(seg(u, hit, hit + .06))
        s = math.sin(5.5 * t) * (1 if u > hit + .2 else 0)
        bu(T, t, lt, b, -.68, 3.3, .20 + .3 * s, z=.10 * abs(s), look=(lerp(.3, .0, q), lerp(-.4, .7, q) if u < hit + .2 else .3), wide=lerp(.6, 1.5, q), brow=lerp(-.2, .9, q), tilt=.10 * s, nod=lerp(.08, -.10, q), arms=(lerp(1.5, 2.6, q) + .2 * s, lerp(1.6, 2.6, q) - .2 * s), blink=lt - .9)
        dolly(u, (.40, .15, 1.15), (-.10, .0, 1.35), (.15, 3.8, 1.10), (.20, 3.8, 1.10), 28, (-.05, .05))
        return {}
    return anim


def s_shield(S, T):
    """Ziad puts a suit of armour of glass on a tailor's dummy... on the barrel: one layer named by pictures: a sun, takes off; behind it appear frost, flame, a star: one shield turns the arrows of all four; they bounce off and lie as a heap."""
    P.air("eve46", 1.15)
    ground((.40, .22, .08), (.33, .165, .055))
    cyl(S0.TOM(), None, (.55, 3.6, .22), .48, .44, n=70)
    ring(CREAM(), None, (.55, 3.6, .43), .49, .028, (0, 0, 0))
    d = Dab(bow=False)
    n = 60
    a = np.linspace(0, 2 * PI, n)
    SH = ball(K.pbr("o_shl", (.95, .62, .18), .05, coat=1., alpha=.16, emit=(.95, .55, .12), es=.10), None, (.55, 3.6, .95), (.80, .60, .72))
    IC = []
    for i in range(4):
        E = K.empty("icn", (0, 0, 0))
        m = (MUST(), PETR(), S0.TOM(), CREAM())[i]
        cyl(m, E, (0, 0, 0), .21, .06, (PI / 2, 0, 0), n=50)
        ring(O.BRASS(), E, (0, -.02, 0), .21, .020, (PI / 2, 0, 0))
        q = (INK(), CREAM(), CREAM(), INK())[i]
        if i == 0:
            ball(q, E, (0, -.04, 0), (.07, .015, .07))
            for j in range(8):
                hb(q, E, (.13 * math.cos(j * PI / 4), -.04, .13 * math.sin(j * PI / 4)), (.030, .006, .010), (0, -j * PI / 4, 0), bevel=0)
        elif i == 1:
            for j in range(3):
                hb(q, E, (0, -.04, 0), (.145, .008, .012), (0, j * PI / 3, 0), bevel=0)
        elif i == 2:
            ball(q, E, (0, -.04, -.03), (.075, .015, .085))
            K.prim("cone", "icn", q, E, loc=(0, -.04, .08), radius1=.05, radius2=.002, depth=.14, vertices=20).scale = (1, .25, 1)
        else:
            for j in range(5):
                hb(q, E, (.06 * math.sin(j * 1.257), -.04, .06 * math.cos(j * 1.257)), (.018, .008, .07), (0, j * 1.257, 0), bevel=.006)
        IC.append(E)
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))
    A0 = [(2.6, 3.4, 2.4), (-.9, 4.6, 3.3), (2.9, 3.6, .9), (.9, 4.8, 3.6)]

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        d.put(t, (.55, 3.6, .46), -.2, up=.0, look=(-.4, .2), wide=1.1, brow=.4, s=.82, walk=.1, blink=lt - 1.4)
        c = Vector((.55, 3.55, .95))
        gl = 0
        for i, E in enumerate(IC):
            t1 = .16 + .17 * i
            f = seg(u, t1 - .12, t1)
            a0 = Vector(A0[i])
            hp = c + (a0 - c).normalized() * .82 + Vector((0, -.15, 0))
            g = max(0, u - t1) * dur
            v = (hp - c).normalized()
            if g <= 0:
                E.location = a0.lerp(hp, f * f)
            else:
                p = hp + Vector((v.x * 1.3 * g, -.5 * g, 1.6 * g * abs(v.z) - 2.6 * g * g))
                rest = Vector((1.15 + .16 * i, 2.95 + .10 * (i % 2), .10 + .07 * i))
                E.location = p.lerp(rest, ease(min(1, g * 1.3)))
            E.rotation_euler = (1.2 * ease(min(1, g)), 5 * g if g < 1 else 5, 0)
            gl = max(gl, math.exp(-5 * g) if g > 0 else 0)
        SH.scale = (.80 * (1 + .05 * gl), .60 * (1 + .05 * gl), .72 * (1 + .05 * gl))
        z.location = (-.85, 3.25, 0)
        s = math.sin(PI * ((u * 5.9) % 1)) * (u < .75)
        zi(T, t, z, (.44, -.26, 1.15 + .20 * s, .1, .6), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50, brows=.8 + .2 * s, blink=lt - 1.1)
        dolly(u, (-.40, .10, 1.35), (.30, .30, 1.30), (.0, 3.8, 1.12), (.10, 3.8, 1.10), 28, (.05, -.05))
        assert len(a) == 60
        return {}
    return anim


def s_roof(S, T):
    """The red roof in the morning: the moss cushion is a gym: rings of hair, a weight of two seeds, a track; Burghi, huge, looks over the roof's edge with a whistle; Dabdoub jogs; the cat as the jury holds up a card: 10."""
    P.air("eve46", 1.25)
    tm = [K.pbr("o_tl%d" % i, c, .85, bump=.7, bscale=14) for i, c in enumerate(((.46, .15, .050), (.38, .115, .040), (.52, .20, .070)))]
    RF = K.empty("rof", (0, 3.9, .10))
    RF.rotation_euler = (.16, 0, 0)
    n = 18
    a = np.linspace(-1.45, 1.45, n)
    for j in range(5):
        for i in range(9):
            o = K.mesh("tle", np.concatenate([np.stack([.42 * np.sin(a), 0 * a + y, .22 * np.cos(a)], -1) for y in (-.60, .60)]), OK.grid(n, 2), tm[(i * 5 + j * 3) % 3], RF)
            o.modifiers.new("s", "SOLIDIFY").thickness = .05
            o.location, o.rotation_euler = (-3.3 + .82 * i, -1.3 + 1.02 * j, -.10 + .03 * j), (-.05, 0, 0)
    ball(glow("o_sun", (1, .70, .18), 1.1), None, (3.6, 22, 4.6), 1.2)
    for i in range(7):
        house((-7.5 + 2.5 * i, 15 + 1.2 * (i % 3), -1.7), 1.4, i % 3)
    CU = K.empty("cus", (.72, 3.55, .26))
    ball(GREEN(2), CU, (0, 0, 0), (.98, .72, .20))
    r = random.Random(3)
    for i in range(260):
        q, g = math.sqrt(r.random()), r.uniform(0, 6.28)
        x, y = .95 * q * math.cos(g), .70 * q * math.sin(g)
        if .42 < q < .78:
            continue
        K.prim("cone", "tft", GREEN(i), CU, loc=(x, y, .20 * math.sqrt(max(0, 1 - q * q)) + .04), rot=(r.uniform(-.3, .3), r.uniform(-.3, .3), 0), radius1=.022, radius2=.002, depth=r.uniform(.08, .20), vertices=5)
    for q in (-1, 1):
        cyl(O.WOOD(1), CU, (q * .24, .10, .48), .014, .62)
        cyl(CREAM(), CU, (q * .10, .10, .66), .005, .26)
        ring(MUST(), CU, (q * .10, .10, .49), .05, .010, (PI / 2, 0, 0))
    cyl(O.WOOD(1), CU, (0, .10, .79), .016, .52, (0, PI / 2, 0))
    d = Dab()
    b = master()
    WS = K.empty("wsl", (0, 0, 0))
    cyl(O.BRASS(), WS, (0, 0, 0), .055, .07, (0, PI / 2, 0))
    hb(O.BRASS(), WS, (.07, 0, .03), (.05, .025, .022), bevel=.006)
    CA = K.empty("cat", (1.85, 4.5, .45))
    cm = K.pbr("o_cat", (.13, .075, .035), .9, bump=1.2, bscale=40)
    ball(cm, CA, (0, 0, .30), (.26, .22, .34))
    ball(cm, CA, (-.05, -.10, .74), (.20, .18, .18))
    for q in (-1, 1):
        K.prim("cone", "cat", cm, CA, loc=(-.05 + q * .11, -.10, .94), radius1=.06, radius2=.005, depth=.13, vertices=10)
        ball(cm, CA, (q * .12, -.20, .05), (.07, .10, .06))
    ce = Eyes(CA, (-.05, -.265, .78), .58)
    K.tube("cat", [(.18, .10, .08), (.46, .06, .12), (.56, 0, .40), (.46, 0, .62)], .055, cm, CA, [1.2, 1, .9, .6])
    ball(K.pbr("o_ct2", (.52, .36, .17), .9), CA, (-.05, -.265, .66), (.085, .05, .055))
    ball(S0.TOM(), CA, (-.05, -.315, .69), (.022, .014, .016))
    for q in (-1, 1):
        for i in range(3):
            K.tube("cat", [(-.05 + q * .06, -.30, .66 + .015 * (i - 1)), (-.05 + q * .24, -.30, .66 + .05 * (i - 1))], .005, CREAM(), CA)
    CD = K.empty("crd", (-.36, -.28, .62), CA)
    hb(CREAM(), CD, (0, 0, 0), (.17, .010, .19), bevel=.02)
    U.number("10", .22, S0.TOM(), CD, (0, -.02, 0), (PI / 2, 0, 0), ext=.008)
    K.tube("cat", [(-.10, -.15, .35), (-.25, -.26, .38), (-.34, -.28, .46)], .045, cm, CA)
    keylight(1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        g = -PI / 2 + 2.4 * lt
        d.put(1.6 * t, (.72 + .60 * math.cos(g), 3.55 + .44 * math.sin(g), .40), g + PI, walk=1.6, look=(.2, .1), wide=1.1, brow=.5, s=.32, blink=lt - 1.5, jaw=.3 * abs(math.sin(6 * t)))
        p = seg(u, .30, .36) - seg(u, .42, .48)
        bu(T, t, lt, b, -.72, 3.5, .55, z=-.30, look=(.6 + .25 * math.cos(g), -.45), wide=1.1, brow=.5, tilt=.06 * math.sin(4 * t), arms=(1.6, 1.9 + .3 * p), blink=lt - 1.3)
        WS.location = (-.42, 2.98, .92 + .30 * p)
        k = ease(seg(u, .60, .70))
        CD.location = (-.36, -.28, lerp(-.2, .66, k))
        ce.put(look=(-.4, -.2), wide=.75, brow=-.2, blink=lt - 1.)
        dolly(u, (-.55, .20, 1.30), (.30, .15, 1.45), (.0, 3.8, .98), (.25, 3.9, .98), 28, (-.05, .04))
        return {}
    return anim


def s_family(S, T):
    """A portrait hall, back and back: Dabdoub's grandfathers in golden frames: with a wig, a helmet, a fern, then a trilobite hat... the last frame is stone; Ziad walks along with a candle; all of them wink."""
    P.air("eve46", 1.0)
    ground((.34, .16, .06), (.28, .12, .045))
    hb(K.pbr("o_wlp", (.10, .26, .22), .9), None, (2.5, 5.2, 2.5), (9, .05, 3), bevel=0)
    hb(O.WOOD(0), None, (2.5, 5.12, .35), (9, .05, .55), bevel=.01)
    hb(S0.TOM(), None, (2.5, 3.4, .005), (9, .62, .008), bevel=0)
    FR = []
    st = K.pbr("o_ston", (.40, .30, .17), .95, bump=1.2, bscale=8)
    for i in range(5):
        x = -.70 + 1.55 * i
        E = K.empty("frm", (x, 5.05, 1.78))
        gm = O.BRASS() if i < 4 else st
        for q in (-1, 1):
            hb(gm, E, (q * .56, -.02, 0), (.065, .05, .74), bevel=.02)
            hb(gm, E, (0, -.02, q * .70), (.62, .05, .065), bevel=.02)
            for p in (-1, 1):
                ball(gm, E, (q * .56, -.05, p * .70), .10)
        hb(K.pbr("o_can%d" % i, ((.34, .14, .06), (.10, .22, .20), (.20, .30, .07), (.42, .28, .09), (.34, .25, .14))[i], .9), E, (0, .02, 0), (.52, .02, .66), bevel=0)
        d = Dab(par=E, bow=(i == 0), m=(None if i < 4 else st))
        if i == 0:
            W = K.empty("wig", (0, .02, .12), d.H)
            for j in range(9):
                g = PI * j / 8
                ball(CREAM(), W, (.24 * math.cos(g), 0, .20 * math.sin(g) - .04), .075)
        elif i == 1:
            V.lathe("hlm", [(.25, .0), (.24, .10), (.14, .20), (0, .25)], K.pbr("o_slv", (.72, .68, .56), .15, metal=.9), d.H, n=40).location = (0, .02, .08)
        elif i == 2:
            for j in range(7):
                ball(GREEN(j), d.H, (.05 * (j - 3), .0, .30 + .05 * math.cos(j - 3)), (.03, .02, .14), (0, .22 * (j - 3), 0))
        elif i == 3:
            for j in range(7):
                ball(O.WOOD(0), d.H, (0, .02 + .0 * j, .24 + .035 * j), (.20 - .022 * j, .10, .030))
        FR.append((E, d, x))
    z = C0.ziad()
    CA = K.empty("cnd", (0, 0, 0))
    cyl(O.BRASS(), CA, (0, 0, 0), .09, .02, n=40)
    cyl(CREAM(), CA, (0, 0, .09), .030, .16, n=30)
    FL = ball(glow("o_flm2", (1, .62, .14), 1.9), CA, (0, 0, .215), (.022, .022, .048))
    l = K.light("POINT", (0, 0, 0), 26, (1, .70, .34), .1)
    l.visible_glossy = False
    kl = keylight(.85, (0, 2.8, 1.3))
    assert kl or True

    def anim(t, lt, u):
        x = lerp(-1.05, 4.10, u ** 1.15)
        z.location = (x, 3.35, 0)
        c = Vector((x + .44, 3.05, 1.28 + .015 * math.sin(6 * t)))
        CA.location, l.location = c, c + Vector((.05, .1, .30))
        FL.scale = (.022, .022, .048 * (1 + .12 * math.sin(19 * t)))
        l.data.energy = 26 + 2 * math.sin(17 * t)
        for i, (E, d, px) in enumerate(FR):
            near = abs(x + .2 - px)
            d.put(t if i < 4 else 0, (0, -.34, -.46), .15, up=.95, look=(max(-1, min(1, (x - px) * .9)), 0), wide=1.0, brow=.3, s=.82, wave=.4 * (near < .5), blink=0. if .45 < near < .60 and i < 4 else 9.)
            E.rotation_euler = (0, .03 * math.sin(4 * t) * math.exp(-near), 0)
        zi(T, t, z, (.44, -.28, 1.25, .1, .2), (-.28, -.18 + .06 * math.sin(5 * t), 1.0, -.1, .4), 1, yaw=.55, pitch=-.05, brows=.8, blink=lt - 1.)
        dolly(0, (x - .15, -.10, 1.45), (x, 0, 1.4), (x + .35, 4.2, 1.42), (x, 4, 1.4), 28, (.03, -.03))
        return {}
    return anim
