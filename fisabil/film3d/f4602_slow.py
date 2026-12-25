"""FILM 46, scene 2: who he is, the one with the slow steps.

Lines: 0 Z we call him the water bear... and have known him for more than 250 years! | 1 B and what does his scientific name mean? the frightful beast? | 2 Z no, it means... the one with the slow steps! | 3 B and when does he get to the middle of the ring? | 4 Z he covers half his length in a second... so wait until morning! | 5 B why does he slip on the glass like that? | 6 Z because his claws love soft ground! | 7 B and where does this acrobat live? | 8 Z on the roof of your house! and in the forests... and on the bottom of the sea!"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Scientific American"), (6, 6, "Scientific American"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_name)), dict(t0=w(1) - .3, f=live(s_beast)), dict(t0=w(2) - .3, f=live(s_slow)), dict(t0=w(3) - .3, f=live(s_when)),
            dict(t0=w(4) - .3, f=live(s_morning)), dict(t0=w(5) - .3, f=live(s_slip)), dict(t0=w(6) - .3, f=live(s_moss)), dict(t0=w(7) - .3, f=live(s_where)),
            dict(t0=w(8) - .3, f=live(s_places))]


def s_name(S, T):
    """An old study by candle light, 1773: a scholar with a wig and an eye at a brass microscope; what he sees is thrown on the wall as a big round picture: a bear with eight legs waves; the wig jumps."""
    P.air("eve46", .75)
    hb(O.WOOD(0), None, (0, 5.6, 1.6), (5, .05, 2.4), bevel=0)
    for i in range(9):
        hb(O.WOOD(2), None, (-4 + i, 5.53, 1.6), (.02, .02, 2.4), bevel=0)
    hb(O.WOOD(1), None, (0, 4, -.05), (5, 3, .05), bevel=0)
    hb(O.WOOD(1), None, (-.85, 3.5, .70), (.95, .45, .035), bevel=.012)
    for x in (-1.7, .0):
        cyl(O.WOOD(0), None, (x, 3.4, .34), .04, .68)
    MI = K.empty("mic", (-.62, 3.35, .735))
    cyl(O.BRASS(), MI, (0, 0, .015), .13, .03)
    cyl(O.BRASS(), MI, (.09, 0, .18), .018, .34)
    cyl(O.BRASS(), MI, (0, 0, .34), .045, .26, (0, -.35, 0))
    cyl(INK(), MI, (-.055, 0, .475), .052, .035, (0, -.35, 0))
    cyl(GLASS(.5), MI, (.02, 0, .13), .08, .008)
    cyl(CREAM(), None, (-1.5, 3.3, .82), .035, .17)
    fl = ball(glow("o_flm", (1, .62, .20), 3.), None, (-1.5, 3.3, .95), (.018, .018, .045))
    l = K.light("POINT", (-1.45, 3.1, 1.1), 25, (1, .66, .30), .1)
    l.visible_glossy = False
    f = Z.folk("expert1", (0, 0, 0), 0, .92)
    WG = K.empty("wig", (0, 0, 0), f.H)
    for i in range(16):
        a = 2 * PI * i / 16
        for j in range(2):
            ball(CREAM(), WG, (.235 * math.cos(a), .03 + .22 * math.sin(a) * (1 if math.sin(a) > 0 else .35), .14 - .13 * j if math.sin(a) > -.3 else .20), (.075, .075, .07))
    ball(CREAM(), WG, (0, .03, .24), (.24, .23, .10))
    LB = cyl(K.pbr("o_wal", (.80, .62, .30), .9, emit=(.85, .66, .32), es=.35), None, (.95, 5.50, 1.62), .92, .02, (PI / 2, 0, 0), n=90)
    ring(O.WOOD(0), None, (.95, 5.48, 1.62), .93, .035, (PI / 2, 0, 0))
    d = Dab(bow=False)
    z = C0.ziad()
    keylight(.9, (0, 3., 1.3))

    def anim(t, lt, u):
        fl.scale = (.018, .018, .045 * (1 + .15 * math.sin(17 * t)))
        l.data.energy = 25 * (1 + .1 * math.sin(13 * t))
        k = ease(seg(u, .30, .40))
        d.put(t, (.95, 5.15, 1.02), lerp(1.2, .25, k), walk=1 - k, up=ease(seg(u, .50, .60)), wave=1., look=(-.4, -.2), wide=1.15, blink=lt - 1.9, s=.95, brow=.6)
        d.E.scale = (.95, .30, .95)
        jm = abs(math.sin(PI * seg(u, .58, .66)))
        f.R.location, f.R.rotation_euler = (-1.02, 3.95, 0), (0, 0, .55)
        f.pose(t, look=(.5, lerp(-.5, .5, k)), wide=lerp(.8, 1.4, k), brow=lerp(.1, 1., k), yaw=.1, nod=.22 * (1 - k), tilt=0, lean=.10, talk=0, blink=lt - 1.2, a=(.30, -.34, .95), b=(-.18, -.30, .95), bob=.004)
        WG.location = (0, 0, .30 * jm)
        WG.rotation_euler = (0, .4 * jm, 0)
        z.location = (2.02, 3.75, 0)
        zi(T, t, z, (.26, -.28, 1.0 + .03 * math.sin(3 * t), .1, .3), (-.46, -.16, lerp(1.05, 1.32, k), -.2, .8), 1, yaw=-.45, brows=.9, blink=lt - .8)
        dolly(u, (-.65, -.65, 1.40), (.35, -.95, 1.50), (-.20, 4.2, 1.15), (.38, 4.5, 1.32), 31, (.03, -.03))
        return {}
    return anim


def s_beast(S, T):
    """What Burghi imagines: a cardboard monster as tall as the tent with cut out teeth on wheels; from its mouth peers the little one, waves."""
    P.air("tent46", 1.05)
    tent()
    pu = Public(40)
    M = K.empty("mon", (.62, 4.7, 0))
    cb = K.pbr("o_crd", (.46, .29, .13), .9, bump=.8, bscale=30, col2=(.40, .24, .10), cscale=3.)
    pts = []
    for i in range(60):
        a = 2 * PI * i / 60
        r = 1.25 * (1 + .10 * math.cos(9 * a) * (math.sin(a) > -.2))
        pts.append((r * math.cos(a) * 1.0, 0, 1.55 + r * math.sin(a) * .95))
    K.mesh("mon", np.array(pts + [(0, 0, 1.55)]), [(i, (i + 1) % 60, 60) for i in range(60)], cb, M).modifiers.new("s", "SOLIDIFY").thickness = .05
    ball(K.pbr("o_mth", (.10, .025, .012), .5), M, (0, -.05, 1.12), (.70, .03, .42))
    for i in range(7):
        x = -.54 + .18 * i
        for q in (-1, 1):
            K.prim("cone", "tth", CREAM(), M, loc=(x, -.10, 1.12 + q * (.40 * math.sqrt(1 - (x / .72) ** 2) - .06)), rot=(PI if q > 0 else 0, 0, 0), radius1=.075, radius2=.004, depth=.19, vertices=4)
    ey = Eyes(M, (0, -.10, 1.98), 2.6, gap=.115)
    for q in (-1, 1):
        K.prim("cone", "hrn", S0.TOM(), M, loc=(q * .78, 0, 2.72), rot=(0, q * .45, 0), radius1=.16, radius2=.01, depth=.55, vertices=30)
        ring(INK(), M, (q * .70, -.02, .22), .17, .05, (PI / 2, 0, 0))
        cyl(O.WOOD(1), M, (q * .70, .02, .22), .15, .05, (PI / 2, 0, 0))
    d = Dab()
    b = master()
    keylight(1.15, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .3, .9)
        k = ease(seg(u, .10, .34))
        M.location = (lerp(3.4, .62, k), 4.7, 0)
        M.rotation_euler = (0, .05 * math.sin(6 * t) * (1 + (k < 1)), .05)
        ey.put(look=(-.6, -.5), wide=1.2, brow=-.9, blink=lt - 1.8)
        q = ease(seg(u, .55, .68))
        d.put(t, (.62 + .2 * (1 - q), 4.52 - .22 * q, lerp(.6, .92, q)), .20, up=.6, wave=1., look=(-.4, .0), wide=1.2, blink=lt - 1.3, s=.50 * q + .001, brow=.6)
        bu(T, t, lt, b, -.88, 3.35, .45, look=(.65, .35), wide=1.5, brow=1.1, tilt=.08 * math.sin(3 * t), arms=(2.0 + .2 * math.sin(5 * t), 2.2), blink=lt - .9)
        dolly(u, (-.45, -1.05, 1.15), (.15, -1.25, 1.55), (.05, 4.2, 1.35), (.0, 4.2, 1.25), 31, (-.05, .04))
        return {}
    return anim


def s_slow(S, T):
    """The letters are not needed: he walks. One paw... a yawn of the audience; second paw; a snail with a race number overtakes him, bows; Ziad sets a metronome slower."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    d = Dab()
    sn = C0.snail()
    ME = K.empty("met", (1.35, 3.5, 0))
    K.prim("cone", "met", O.WOOD(1), ME, loc=(0, 0, .30), rot=(0, 0, PI / 4), radius1=.24, radius2=.10, depth=.60, vertices=4)
    hb(CREAM(), ME, (0, -.135, .30), (.035, .006, .20), (.17, 0, 0), .004)
    PE = K.empty("pen", (0, -.20, .08), ME)
    cyl(O.BRASS(), PE, (0, 0, .26), .010, .52)
    hb(S0.TOM(), PE, (0, 0, .36), (.045, .012, .035), bevel=.008)
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.0))

    def anim(t, lt, u):
        pu.put(t, 0., .9 * max(0, math.sin(2 * t)))
        ph = 1.6 * t
        PE.rotation_euler = (0, .55 * math.sin(ph), 0)
        d.put(.32 * t, (-.10 + .10 * u, 3.55, .0), 1.15, walk=1.2, look=(-.3, .1), wide=.95, blink=lt - 1.1, s=.92, brow=.5)
        k = seg(u, .28, .95)
        sn.location = (lerp(-1.9, 1.05, k), 2.75, 0)
        sn.scale = (1 + .06 * math.sin(6 * t), 1, 1 - .04 * math.sin(6 * t))
        z.location = (1.95, 4.0, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.40, -.28, .92 + .03 * math.sin(3 * t), -.2, .6), 1, yaw=-.40, pitch=.12, brows=.6, blink=lt - .8)
        dolly(u, (-.75, -.15, .85), (.15, -.65, 1.05), (.15, 3.6, .62), (.20, 3.7, .74), 31, (.04, -.03))
        return {}
    return anim


def s_when(S, T):
    """Burghi with a stop watch as large as a plate; the shadow of a moustache... of a beard grows on his chin of spider's web; the middle of the ring is a flag at the horizon."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(48)
    b = master()
    d = Dab()
    FL = K.empty("flg", (1.35, 6.2, 0))
    cyl(CREAM(), FL, (0, 0, .55), .025, 1.10)
    fl = K.mesh("flg", np.zeros((40, 3)), OK.grid(20, 2), S0.TOM(), FL)
    for i in range(11):
        hb(CREAM(), None, (.85 + .045 * i, 3.4 + .26 * i, .012), (.04, .07, .004), (0, 0, -.17), 0)
    W_ = K.empty("wch", (0, 0, 0))
    ball(O.BRASS(), W_, (0, 0, 0), (.24, .045, .24))
    cyl(CREAM(), W_, (0, -.043, 0), .20, .012, (PI / 2, 0, 0))
    cyl(O.BRASS(), W_, (0, 0, .27), .035, .07)
    for i in range(12):
        hb(INK(), W_, (.165 * math.sin(i * PI / 6), -.052, .165 * math.cos(i * PI / 6)), (.006, .003, .016), (0, i * PI / 6, 0), 0)
    HD = K.empty("hnd", (0, -.056, 0), W_)
    hb(S0.TOM(), HD, (0, 0, .07), (.008, .003, .08), bevel=0)
    H_ = bpy.data.objects["b_head"]
    WB = [K.tube("web", [(-.17 + .034 * i, -.27 - .012 * math.sin(PI * i / 10), .0), (-.12 + .024 * i, -.28, -.09 - .02 * (i % 3)), (-.06 + .012 * i, -.27, -.20 - .03 * (i % 2))], .007, CREAM(), H_) for i in range(11)]
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, 0., .5)
        x = np.linspace(0, .46, 20)
        A.put(fl, np.concatenate([np.stack([x, .04 * np.sin(11 * x + 5 * t), 0 * x + q], -1) for q in (.80, 1.08)]))
        d.put(.4 * t, (.78, 3.25, 0), -2.6, walk=1., look=(0, .2), wide=1., s=.50, brow=.4)
        for o in WB:
            o.scale = (1, 1, max(.001, ease(seg(u, .35, .85))))
        HD.rotation_euler = (0, 5 * t, 0)
        W_.location, W_.rotation_euler = (-.10, 2.75, 1.28 + .02 * math.sin(4 * t)), (0, .1 * math.sin(2 * t), .25)
        bu(T, t, lt, b, -.72, 3.2, .35, look=(lerp(.7, .4, seg(u, .4, .5)), lerp(.0, .1, seg(u, .4, .5))), wide=1.1, brow=lerp(.6, -.3, seg(u, .4, .7)), tilt=.05 * math.sin(2 * t), arms=(1.6, 2.15), blink=(lt * 1.2) % 2. - 1.)
        dolly(u, (-.25, -.55, 1.55), (-.55, -.95, 1.25), (.10, 4.0, 1.02), (.22, 4.2, 1.00), 31, (-.03, .05))
        return {}
    return anim


def s_morning(S, T):
    """Through the open tent door the night runs by: Moon, stars, a yawning cock on a barrel, sun; the audience asleep on each other's shoulders under blankets; he is one step further on, proud."""
    P.air("tent46", .95)
    tent(k=.55)
    pu = Public(56)
    hb(K.pbr("o_dr1", (.015, .030, .034), .9), None, (0, 6.62, 1.25), (1.35, .02, 1.25), bevel=0)
    SK_ = K.pbr("o_dr2", (.95, .56, .18), .9, emit=(1, .56, .18), es=.5, alpha=1.)
    dn = hb(SK_, None, (0, 6.60, -2), (1.35, .012, 1.25), bevel=0)
    MO_ = ball(glow("o_mon", (.92, .86, .60), .9), None, (0, 6.5, -5), (.24, .03, .24))
    SU = ball(glow("o_sun", (1, .70, .18), 1.2), None, (0, 6.45, -5), (.34, .03, .34))
    ST = [ball(glow("i_str", (1, .96, .82), 1.2), None, (random.Random(i).uniform(-1.25, 1.25), 6.55, random.Random(i + 50).uniform(.5, 2.4)), (.016, .004, .016)) for i in range(26)]
    for q in (-1, 1):
        n = 20
        x, zz = np.meshgrid(np.linspace(0, .55, n), np.linspace(0, 2.7, 12))
        K.mesh("crt", np.stack([q * (1.0 + x * (1 - .35 * np.exp(-((zz - 1.2) / .3) ** 2))), 6.40 + .06 * np.sin(28 * x), zz], -1).reshape(-1, 3), OK.grid(n, 12), PETR(), None).modifiers.new("s", "SOLIDIFY").thickness = .015
        ring(O.BRASS(), None, (q * 1.22, 6.36, 1.2), .20, .02)
    d = Dab()
    z = C0.ziad()
    keylight(1.0, (0, 3., 1.0))

    def anim(t, lt, u):
        pu.put(.5 * t, 0., .3)
        for i, (E, H, mo, l, q) in enumerate(pu.o):
            H.rotation_euler = (.35, (.55 if i % 2 else -.55), .1)
        k = seg(u, .25, .95)
        MO_.location = (lerp(-1.6, 1.7, seg(k, 0, .55)), 6.5, .8 + 1.35 * math.sin(PI * seg(k, 0, .55)))
        day = ease(seg(k, .55, .8))
        dn.location.z = lerp(-1.4, 1.25, day)
        SU.location = (0, 6.45, lerp(-.5, 1.35, ease(seg(k, .60, 1.))))
        for o in ST:
            o.scale = (.016 * (1 - day) + .0001,) * 3
        d.put(.35 * t, (-.10 + .12 * u, 3.7, 0), .45, walk=1.1, look=(0, .1), wide=1.1, blink=lt - 1.4, s=.72, brow=lerp(.4, .9, u))
        z.location = (.98, 3.55, 0)
        c = seg(u, .7, .8)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.35, -.20, c), -.30, lerp(1.10, 1.42, c), -.1, .5), 1, yaw=-.35, pitch=.10 * c, brows=lerp(.8, .2, c), blink=lt - .8 if c <= 0 else (lt * 1.1) % 1.6 - .7)
        dolly(u, (.55, -.75, 1.05), (-.15, -.95, 1.30), (.15, 4.4, .90), (.10, 4.8, 1.05), 31, (.04, -.03))
        return {}
    return anim


def s_slip(S, T):
    """Dabdoub on a table of glass, all eight paws run at once and he does not move one inch: like a dog on ice; a turn on the belly, he slides past Burghi's nose, over the rim, plop, into a hat."""
    P.air("tent46", 1.1)
    tent()
    pu = Public(40)
    cyl(GLASS(.30), None, (0, 3.6, .86), 1.35, .05, n=100)
    ring(O.BRASS(), None, (0, 3.6, .86), 1.36, .028)
    for a in (.6, 2.5, 4.7):
        cyl(O.BRASS(), None, (.9 * math.cos(a), 3.6 + .9 * math.sin(a), .42), .03, .84)
    HT = K.empty("hh", (1.62, 3.2, .10))
    HT.rotation_euler = (PI, 0, 0)
    HT.location.z = .56
    tophat(HT, 1.05)
    d = Dab()
    b = master(False)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .3, .6)
        q = seg(u, .55, .80)
        w = min(1, 5 * seg(u, .0, .1))
        if q <= 0:
            d.put(2.1 * t, (-.05 + .05 * math.sin(3 * t), 3.35, .885), .9 + .35 * math.sin(2.1 * t), walk=1.7 * w, look=(0, -.4), wide=1.5, brow=1.1, s=.62, jaw=.4)
        else:
            e = seg(u, .80, .88)
            x = lerp(0, 1.52, ease(q))
            d.put(2.1 * t, (x + .1 * e, 3.35 - .15 * e, .885 - .62 * e * e), .9 + 9 * q, walk=1.5, look=(0, .3), wide=1.6, brow=1.2, s=lerp(.62, .42, e), jaw=.8)
        bu(T, t, lt, b, -1.12, 3.25, .55, look=(lerp(.5, .9, q), -.1), wide=lerp(1., 1.5, q), brow=.9, tilt=.10 * math.sin(3 * t), arms=(1.4, 1.9 + .3 * q), blink=lt - .9)
        dolly(u, (-.35, -.65, 1.60), (.35, -.75, 1.45), (.0, 3.7, 1.05), (.20, 3.6, .90), 31, (.05, -.05))
        return {}
    return anim


def s_moss(S, T):
    """Ziad rolls out a carpet of moss: the claws take hold, one by one, click; Dabdoub trots, faster and faster, like a small horse with eight hooves, tail end wagging."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    n = 34
    r = random.Random(3)
    bm = K.mesh("mct", np.zeros((60 * 2, 3)), OK.grid(60, 2), GREEN(2), None)
    bm.modifiers.new("s", "SOLIDIFY").thickness = .03
    TF = []
    for i in range(130):
        o = K.prim("cone", "tft", GREEN(i), None, loc=(0, 0, -9), rot=(r.uniform(-.35, .35), r.uniform(-.35, .35), 0), radius1=.030, radius2=.002, depth=r.uniform(.08, .16), vertices=5)
        TF.append((o, r.uniform(-1.9, 1.7), 3.55 + r.uniform(-.50, .50)))
    RO = cyl(GREEN(0), None, (0, 3.55, .14), .14, 1.06, (PI / 2, 0, 0))
    d = Dab()
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.1))

    def anim(t, lt, u):
        pu.put(t, .9 * seg(u, .5, .7), .6)
        k = ease(seg(u, .04, .34))
        x1 = lerp(-1.95, 1.75, k)
        x = np.linspace(-2.0, x1, 60)
        A.put(bm, np.concatenate([np.stack([x, 0 * x + yy, 0 * x + .022], -1) for yy in (3.03, 4.07)]))
        RO.location, RO.rotation_euler, RO.scale = (x1, 3.55, .16), (PI / 2, 8 * k, 0), (1.35 - .8 * k, 1.35 - .8 * k, 1)
        for o, xx, yy in TF:
            o.location = (xx, yy, .07) if xx < x1 - .05 else (0, 0, -9)
        q = seg(u, .36, 1.)
        d.put(lerp(.7, 1.9, q) * t, (lerp(-1.35, .95, q ** 1.3), 3.35, .045 + .03 * abs(math.sin(9 * t)) * q), 1.25, walk=1.4, look=(-.2, .1), wide=1.2, blink=lt - 2.2, s=.72, brow=.9, jaw=.6 * q)
        z.location = (lerp(-1.6, 1.62, k), 4.35, 0)
        zi(T, t, z, (.26, lerp(-.42, -.28, k), lerp(.72, 1.05, k), .1, .7), (-.26, lerp(-.42, -.28, k), lerp(.72, 1.05, k), -.1, .7), 1, yaw=lerp(.6, -.45, k), pitch=.20 * (1 - k), lean=.20 * (1 - k), brows=.9, blink=lt - .8)
        dolly(u, (-.65, -.25, .95), (.35, -.75, 1.15), (-.10, 3.7, .62), (.10, 3.8, .80), 31, (-.04, .04))
        return {}
    return anim


def s_where(S, T):
    """Burghi with a caravan model in his claw, a small bed with eight slippers beside it; Dabdoub tries them, two are missing."""
    P.air("tent46", 1.05)
    tent()
    pu = Public(40)
    b = master()
    d = Dab()
    CV = K.empty("crv", (0, 0, 0))
    hb(S0.TOM(), CV, (0, 0, .19), (.26, .13, .11), bevel=.03)
    V.lathe("crv", [(.0, 0), (.0, .001)], CREAM(), CV, n=8)
    ball(CREAM(), CV, (0, 0, .30), (.27, .14, .06))
    for q in (-1, 1):
        ring(O.BRASS(), CV, (q * .15, -.14, .07), .055, .015, (PI / 2, 0, 0))
    for x in (-.12, .08):
        hb(MUST(), CV, (x, -.135, .20), (.045, .006, .045), bevel=.004)
    BD = K.empty("bed", (.80, 3.6, 0))
    hb(O.WOOD(1), BD, (0, .1, .16), (.62, .34, .05), bevel=.02)
    hb(CREAM(), BD, (0, .1, .25), (.58, .31, .05), bevel=.04)
    hb(PETR(), BD, (.12, .1, .30), (.44, .32, .025), bevel=.02)
    ball(CREAM(), BD, (-.45, .1, .33), (.13, .22, .06))
    for x in (-.64, .64):
        hb(O.WOOD(0), BD, (x, .1, .30), (.03, .34, .28), bevel=.02)
    for i in range(6):
        for m, sx, dy in ((MUST(), 1., 0), (S0.TOM(), .8, .03)):
            ball(m, None, (.28 + .16 * i, 3.02 + dy, .035 + dy * .7), (.050 * sx, .080 * sx, .032))
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        pu.put(t, .1, .3)
        c = Vector((-.22, 2.72, 1.05 + .03 * math.sin(2.4 * t)))
        CV.location, CV.rotation_euler = c, (0, .06 * math.sin(3 * t), -.2 + .3 * math.sin(1.2 * t))
        bu(T, t, lt, b, -.78, 3.2, .35, look=(.5 + .3 * math.sin(2 * t), -.1), wide=1.15, brow=.7, tilt=.08 * math.sin(2 * t), arms=(1.6, 1.9), blink=lt - 1.)
        q = ease(seg(u, .20, .45))
        d.put(t, (lerp(1.7, 1.02, q), 2.98 + .5 * (1 - q), .03), lerp(-1.2, -.30, q), walk=1.2 * (1 - q) + .2, look=(-.4 + .9 * (math.sin(4 * t) > 0), -.7), wide=1.1, brow=lerp(.4, -.2, seg(u, .6, .7)), s=.50, blink=lt - 1.7, nod=.2)
        dolly(u, (-.45, -.65, 1.45), (.15, -.75, 1.20), (-.05, 3.4, .95), (.10, 3.5, .82), 31, (.04, -.04))
        return {}
    return anim


def s_places(S, T):
    """Three round windows open one after the other in the dark like portholes: a moss cushion on a roof with the evening sun, a forest floor with a mushroom, the sea bed with a slow fish; in every one there waves the same small bear in another hat."""
    P.air("orb46", .9)
    hb(K.pbr("o_vel", (.020, .060, .052), .9), None, (0, 7, 1.5), (7, .05, 4), bevel=0)
    PO = []
    for i, (x, zz, bk) in enumerate(((-1.45, 1.62, (.85, .46, .14)), (.10, 1.12, (.26, .38, .10)), (1.62, 1.66, (.020, .20, .17)))):
        E = K.empty("prt", (x, 4.4, zz))
        cyl(K.pbr("o_pb%d" % i, bk, .9, emit=bk, es=.35), E, (0, .55, 0), .78, .02, (PI / 2, 0, 0), n=90)
        V.lathe("prt", [(.79, -.56), (.79, 0)], K.pbr("o_ltb", (.30, .22, .10), .8), E, n=80).rotation_euler = (PI / 2, 0, 0)
        ring(O.BRASS(), E, (0, 0, 0), .80, .07, (PI / 2, 0, 0))
        for j in range(8):
            ball(O.BRASS(), E, (.80 * math.cos(j * PI / 4 + .4), -.07, .80 * math.sin(j * PI / 4 + .4)), .028)
        PO.append(E)
    e0, e1, e2 = PO
    for j in range(5):                                                                    # tiles and moss
        for i in range(5):
            hb(K.pbr("o_til", (.46, .15, .050), .8, bump=.5), e0, (-.52 + .26 * i + .13 * (j % 2), .16 + .07 * j, -.62 + .09 * j), (.12, .09, .025), (.5, 0, 0), .02)
    ball(K.pbr("o_sun", (1, .70, .18), .5, emit=(1, .70, .18), es=1.), e0, (.36, .50, .20), (.18, .02, .18))
    r = random.Random(4)
    for i in range(40):
        K.prim("cone", "tft", GREEN(i), e0, loc=(r.uniform(-.38, .34), r.uniform(.02, .16), -.50), rot=(r.uniform(-.4, .4), r.uniform(-.4, .4), 0), radius1=.035, radius2=.002, depth=r.uniform(.12, .22), vertices=5)
    ball(K.pbr("o_gnd2", (.12, .080, .030), .95, bump=1., bscale=14), e1, (0, .3, -.75), (.75, .3, .32))
    V.lathe("msh", [(.045, 0), (.04, .30)], CREAM(), e1, n=30).location = (.40, .22, -.46)
    V.lathe("msh", [(0, .36), (.14, .32), (.20, .22), (.19, .20), (0, .24)], S0.TOM(), e1, n=40).location = (.40, .22, -.40)
    for i in range(3):
        cyl(O.WOOD(2), e1, (-.5 + .34 * i, .48, .2), .05, 1.3)
    ball(SAND(), e2, (0, .3, -.78), (.76, .3, .30))
    for i in range(5):
        K.tube("wed", [(-.5 + .2 * i, .4, -.55), (-.46 + .2 * i, .4, -.25), (-.52 + .2 * i, .4, .0 + .06 * (i % 3))], .025, GREEN(i), e2, [1, 1, .3])
    fi = AQ.fish(e2, (.80, .42, .07), (.10, .08, .03), .30, 2)
    ds = [Dab(par=e0), Dab(hat_=True, par=e1), Dab(kid=True, par=e2)]
    z = C0.ziad()
    keylight(1.2, (0, 2.9, 1.3))
    n_ = K.light("POINT", (0, 2.6, 2.0), 40, (1, .84, .56), .6)
    n_.visible_glossy = False

    def anim(t, lt, u):
        for i, (E, d) in enumerate(zip(PO, ds)):
            k = ease(seg(u, (.06, .42, .66)[i], (.14, .50, .74)[i]))
            E.scale = (max(.001, k * (1 + .08 * math.sin(PI * k))),) * 3
            d.put(t + i, (-.08, .12, (-.42, -.47, -.50)[i]), (.3, -.2, -.35)[i], up=ease(seg(u, .25 + .22 * i, .33 + .22 * i)), wave=1., look=(0, -.2), wide=1.15, blink=lt - .8 - .5 * i, s=.55, brow=.6)
        fo = getattr(fi, "E", fi)
        if hasattr(fo, "location"):
            fo.location = (.45 * math.cos(.8 * t), .42, .34 + .03 * math.sin(3 * t))
        z.location = (-.62, 3.05, -.22)
        q = math.sin(2.2 * t)
        zi(T, t, z, (.42, -.22, 1.10 + .04 * q, .1, .8), (-.42, -.22, lerp(1.0, 1.30, seg(u, .1, .2)) + .03 * q, -.2, .8), 1, yaw=lerp(-.3, .45, ease(seg(u, .40, .70))), brows=.9, blink=lt - .8)
        dolly(u, (-.65, -.95, 1.45), (.35, -1.35, 1.45), (-.25, 4.0, 1.35), (.10, 4.2, 1.32), 31, (.04, -.03))
        return {}
    return anim
