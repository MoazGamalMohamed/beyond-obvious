"""FILM 54, scene 6: lunch without teeth

Lines: 0 B and where is the catch? his mouth is shut! | 1 Z in his cheeks! he gathers the food there, then he goes up! | 2 B then he chews it with his teeth! | 3 Z he has no teeth! he takes some gravel along! | 4 B he eats stones?! this is a cheap restaurant! | 5 Z no, he grinds the food with them, like a mill! | 6 B then all this goes down to the stomach! | 7 Z he has no stomach! the food goes straight to the gut! | 8 B no teeth and no stomach?! they forgot half the pieces!"""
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
    import club as CB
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
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, shrimp, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "EarthSky"), (3, 3, "EarthSky"), (5, 5, "EarthSky"), (7, 7, "EarthSky")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_boat)), dict(t0=w(1) - .3, f=live(s_bags)), dict(t0=w(2) - .3, f=live(s_denture)), dict(t0=w(3) - .3, f=live(s_pick)),
            dict(t0=w(4) - .3, f=live(s_menu)), dict(t0=w(5) - .3, f=live(s_mill)), dict(t0=w(6) - .3, f=live(s_lift)), dict(t0=w(7) - .3, f=live(s_slide)),
            dict(t0=w(8) - .3, f=live(s_parts))]


def _shore(seed=61, sky="day54", k=1.8, y=5.6, w=2.6):
    """The river of threads across the picture, patchwork hills behind, reeds of pins."""
    P.air(sky, k)
    h = patch(-.10, seed, amp=.45, flat=11)
    R_ = threadriver([(-8 + 1.0 * i, y + .35 * math.sin(.7 * i)) for i in range(17)], w, 22, seed, .06)
    r = random.Random(seed)
    for i in range(12):
        x = r.uniform(-5.5, 5.5)
        yy = y + (w / 2 + .5) + r.uniform(0, 1.2)
        pin(None, (x, yy, h(x, yy)), i, (r.uniform(-.1, .1), r.uniform(-.1, .1), 0), r.uniform(3.2, 5.5))
    return h, R_


def _tub():
    """Burghi's boat: a big thimble cut in half, on its side: a tub of brass."""
    E = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(0, .0), (.42, .0), (.56, .12), (.62, .36), (.66, .38), (.66, .42), (.58, .42), (.52, .14), (.40, .05), (0, .05)], BRAS(), E, n=80)
    for i in range(24):
        a = 2 * PI * i / 24
        for j in range(2):
            ball(INK(), E, ((.585 + .03 * j) * math.cos(a + .13 * j), (.585 + .03 * j) * math.sin(a + .13 * j), .18 + .09 * j), (.016, .016, .016))
    return E


def s_boat(S, T):
    """On the river of threads rocks a tub made of a giant thimble; the animal comes up beside it with a face like a hamster; Burghi knocks on the closed bill, looks under it, lifts it by the tip, puts his ear to the cheek: it hums like a beehive."""
    h, R_ = _shore(61)
    tb = _tub()
    b, TH = burghi()
    p = Plat()
    RP = [ring(THR(4), None, (0, 0, -30), 1., .020) for _ in range(4)]
    CL = [cloud(None, s, k, K.pbr("h_cld", (.70, .60, .40), .95, bump=1.6, bscale=20)) for s, k in ((1.2, 1), (.9, 2))]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        flow(R_, t)
        bo = .05 * math.sin(2.1 * t)
        ro = .06 * math.sin(1.7 * t)
        up = ease(seg(u, .02, .16))
        tb.location, tb.rotation_euler = (-.75, 5.35, .02 + bo), (0, ro, 0)
        kn = abs(math.sin(12 * t)) * (.22 < u < .42)
        li = ease(seg(u, .46, .54)) * (1 - ease(seg(u, .62, .68)))
        ea = ease(seg(u, .70, .80))
        p.put(t, (.72, 5.15, -.55 + .72 * up + .03 * math.sin(2 * t)), -1.05, 1.6, (-.8, .4), .95, lt - 2.4, .5 - .3 * ea, cheek=1.25 + .10 * math.sin(26 * t) * ea, nod=-.30 * li, open=0, tail=.3, swim=.6)
        bu(T, t, lt, b, -.72 + .16 * ea, 5.38, .62, z=.20 + bo, look=(.8, -.5), wide=1.2, brow=.4 + .4 * ea, nod=.10 + .10 * ea, tilt=ro + .34 * ea, arms=(1.4, 1.65 + .2 * kn + .25 * li), blink=.05 if ea > .9 and u < .92 else lt - 2.0)
        for i, o in enumerate(RP):
            q = (.7 * t + i / 4) % 1
            o.location = (.72 if i % 2 else -.75, 5.2, .10)
            o.scale = (.5 + .7 * q, .35 + .5 * q, max(.05, .6 - .6 * q))
        CL[0].location, CL[1].location = (-3.4 + .1 * t, 20, 5.2), (3.7 + .07 * t, 22, 6.2)
        dolly(ease(u), (.55, .85, 1.55), (-.25, 1.45, 1.35), (.05, 6, 1.10), (.05, 6, 1.05), lerp(23, 28, u), (-.05, .05))
        return {}
    return anim


def s_bags(S, T):
    """A look through the cheek as through a window with a curtain: inside a little store: a shrimp on a hook, worms like pasta over a line, a snail on a shelf, a tiny keeper writes everything down; a bell rings and the whole store rises like a lift; daylight falls in."""
    P.air("rivr54", 1.8)
    n, m = 60, 24
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    ck = K.pbr("h_chk", (.44, .20, .095), .7, bump=.6, bscale=12, coat=.3)
    E = K.empty("bag", (0, 0, 0))
    rr = 2.35 + .06 * np.cos(9 * a)
    K.mesh("bag", np.stack([rr * np.cos(a) * np.sin(PI * (.005 + .625 * q)), 6.6 + 1.9 * np.cos(PI * (.005 + .625 * q)), 1.65 + 1.55 * rr / 2.35 * np.sin(a) * np.sin(PI * (.005 + .625 * q))], -1).reshape(-1, 3), OK.grid(n, m), ck, E)
    ring(FUR(), E, (0, 5.95, 1.65), 2.25, .30, (PI / 2, 0, 0)).scale = (1, .70, 1)
    hb(O.WOOD(1), E, (0, 7.3, .62), (1.55, .30, .04), bevel=.01)
    hb(O.WOOD(1), E, (.85, 7.6, 1.75), (.75, .20, .03), bevel=.01)
    K.tube("lin", [(-1.75, 7.2, 2.35), (-.6, 7.2, 2.18), (.25, 7.2, 2.45)], .012, IVOR(), E)
    WM = [K.tube("pas", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3), (0, 0, .4)], .040, K.pbr("h_wrm", (.52, .25, .10), .6), E, [.5, 1, 1, 1, .5]) for _ in range(6)]
    HK = K.empty("hok", (1.65, 7.0, 2.75), E)
    K.tube("hok", [(0, 0, .5), (0, 0, 0), (.06, 0, -.08), (.12, 0, 0)], .016, STEEL(), HK)
    shrimp(HK, .85).location = (.06, 0, -.34)
    for i in range(3):
        c = K.empty("snl", (.45 + .42 * i, 7.55, 1.80), E)
        ball(FELT((0, 1, 6)[i]), c, (0, 0, .13), (.13, .09, .13))
        K.tube("sns", [((.11 - .0045 * j) * math.cos(.5 * j), -.088, .13 + (.11 - .0045 * j) * math.sin(.5 * j)) for j in range(24)], .008, IVOR(), c)
    f = M3.grandson(.78)
    BK = K.empty("bok", (0, 0, 0))
    hb(FELT(0), BK, (0, 0, 0), (.13, .015, .17), bevel=.005)
    hb(IVOR(), BK, (0, -.016, 0), (.115, .005, .155), bevel=0)
    BL = K.empty("bel", (-1.05, 7.0, .66), E)
    V.lathe("bel", [(.17, 0), (.16, .03), (.12, .12), (0, .16)], BRAS(), BL, n=40)
    ball(BRAS(), BL, (0, 0, .19), .03)
    LI = K.light("AREA", (0, 4.4, 4.6), 30, (.95, 1, .66), 1.4)
    K.light("POINT", (0, 6.4, 2.6), 40, (1, .76, .44), .2)
    keylight(1.2, (0, 6, 1.6))

    def anim(t, lt, u):
        up = seg(u, .55, 1.0)
        rg = math.exp(-14 * max(0, u - .50)) * math.sin(70 * u) * (u > .50)
        jo = .035 * math.sin(30 * t) * (.55 < u < .62)
        E.location = (0, 0, jo)
        BL.rotation_euler = (0, .35 * rg, 0)
        for i, o in enumerate(WM):
            x = -1.55 + .27 * i
            z_ = 2.33 - .11 * math.sin(PI * min(1, (x + 1.75) / 2))
            s = .05 * math.sin(3 * t + i) + .10 * up * math.sin(9 * t)
            A.pts(o, [(x - .03, 7.10, z_ - .42), (x - .02 + s * .5, 7.12, z_ - .16), (x, 7.2, z_ + .05), (x + .05 + s * .4, 7.28, z_ - .18), (x + .06 + s, 7.30, z_ - .50)])
        HK.rotation_euler = (0, .18 * math.sin(2.3 * t) + .1 * rg, 0)
        f.R.location, f.R.rotation_euler = (-.10, 6.75, .66 - .62 + jo), (0, 0, .15 * math.sin(1.4 * t))
        w = math.sin(16 * t)
        f.pose(t, look=(-.4 + .8 * (.5 + .5 * math.sin(1.6 * t)), .4) if u < .5 else (0, .8), wide=1.0, brow=.4 + .5 * (u > .5), nod=.05 - .22 * ease(seg(u, .52, .62)), blink=lt - 2.2, a=(.18 + .03 * w, -.36, 1.02), b=(-.20, -.38, 1.00))
        BK.location, BK.rotation_euler = Vector(f.R.location) + Vector((-.06, -.36, .82)), (-.7, 0, .1)
        LI.data.energy = 30 + 420 * up
        dolly(ease(u), (-.45, 1.05, 1.45), (.35, 1.75, 1.85), (-.05, 6.5, 1.55), (.05, 6.5, 1.72), lerp(20, 23, u), (.05, -.04))
        return {}
    return anim


def s_denture(S, T):
    """Burghi has brought something along: a set of clockwork teeth, large as a loaf; he winds the key, puts it on the bank: it chatters off, bites a pin, a button, the hem of the hill; the animal looks after it, opens his bill: nothing in it."""
    h, R_ = _shore(63, y=8.2, w=2.0)
    b, TH = burghi()
    p = Plat()
    TE = K.empty("tee", (0, 0, 0))
    gm = K.pbr("h_gum", (.50, .15, .060), .4, coat=.6)
    HV = []
    for q in (-1, 1):
        e = K.empty("jaw", (0, .20, 0), TE)
        K.tube("jaw", [(.27 * math.cos(a), -.22 - .25 * math.sin(a), q * .055) for a in np.linspace(0, PI, 14)], .070, gm, e)
        for i in range(10):
            a = PI * (i + .5) / 10
            hb(IVOR(), e, (.27 * math.cos(a), -.22 - .25 * math.sin(a) - .015, q * .000 - q * .012), (.038, .032, .055), (0, 0, a - PI / 2), bevel=.012)
        HV.append((q, e))
    KY = K.empty("key", (0, .24, 0), TE)
    cyl(BRAS(), KY, (0, .06, 0), .018, .14, (PI / 2, 0, 0), n=20)
    for q in (-1, 1):
        ring(BRAS(), KY, (q * .06, .14, 0), .05, .014, (PI / 2, 0, 0))
    for q in (-1, 1):
        ball(LEATHER(), TE, (q * .15, -.12, -.19), (.075, .12, .045))
    BT = [button(None, (.35, 4.75, .12), .13, 1, (1.0, 0, .3))]
    pn = pin(None, (-.35, 4.7, 0), 0, (0, 0, 0), 2.4)
    keylight(1.4, (0, 1.5, 1.8))

    def anim(t, lt, u):
        flow(R_, t)
        wd = seg(u, .02, .22)
        g = seg(u, .30, .86)
        ch = abs(math.sin(19 * t)) * (u > .26) * (u < .95)
        x, y = lerp(-1.10, 1.15, g), 4.75 - .55 * math.sin(PI * g)
        if u < .26:
            c, rt = Vector((-1.02, 4.62, .92)), .3
        else:
            c, rt = Vector((x, y, .24 + .05 * abs(math.sin(9.5 * t)) + .5 * (1 - seg(u, .26, .30)))), lerp(.9, 1.7, g)
        TE.location, TE.rotation_euler, TE.scale = c, (0, .10 * math.sin(9.5 * t) * (u > .3), rt), (1.15,) * 3
        for q, e in HV:
            e.rotation_euler = (-q * (.04 + .34 * ch), 0, 0)
        KY.rotation_euler = (0, 14 * wd - 16 * max(0, u - .26), 0)
        k1 = u > .30 + .56 * .34
        pn.location.z = -30 if k1 else 0
        BT[0].location.z = -30 if g > .66 else .12
        bu(T, t, lt, b, -1.45, 5.35, .35 + .15 * g, z=.02, look=(.4, -.4) if u < .28 else (.8, -.4), wide=1.1 + .3 * (u > .3), brow=.6, tilt=.06 * math.sin(3 * t) + .05 * math.sin(20 * t) * (0 < wd < 1), arms=(1.6, 1.75 + .15 * math.sin(20 * t) * (wd < 1)), blink=lt - 3.0)
        op = ease(seg(u, .80, .88))
        p.put(t, (1.75, 6.05, .02), -.35, 1.55, (lerp(-.8, -.1, g), -.3), 1.1, lt - 2.4, .6, open=1.5 * op, cheek=.9 * (1 - op), tail=.3, nod=-.12 * op, yaw=-.35 * (1 - g))
        dolly(ease(u), (-.65, .75, 1.25), (.55, 1.05, 1.15), (-.35, 6, 1.02), (.35, 6, .92), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_pick(S, T):
    """Ziad on the pebble beach like a jeweller: a lens in his eye, tongs, a velvet tray; he shows the animal small stones, one after the other: too large, too round; a wave of the bill: that one! he shovels up a whole bill full: rattle, rattle."""
    h, R_ = _shore(64, y=8.0, w=2.2)
    r = random.Random(4)
    sm = [K.pbr("h_stn%d" % i, c, .55, coat=.4, bump=.4, bscale=8) for i, c in enumerate(((.30, .30, .17), (.40, .30, .15), (.17, .23, .17), (.46, .19, .07)))]
    for i in range(170):
        x, y = r.uniform(-3.4, 3.4), r.uniform(3.0, 6.6)
        s = r.uniform(.03, .085)
        ball(sm[i % 4], None, (x, y, .02), (s * 1.2, s, s * .7), (0, 0, r.uniform(0, 3)))
    TY = K.empty("try", (.05, 4.95, .30))
    hb(O.WOOD(1), TY, (0, 0, 0), (.44, .26, .03), bevel=.01)
    hb(FELT(0), TY, (0, 0, .03), (.41, .23, .012), bevel=.005)
    for x in (-.35, .35):
        hb(O.WOOD(2), None, (x + .05, 4.95, .14), (.03, .2, .14), bevel=0)
    TS = [(ball(sm[i % 4], TY, (-.30 + .15 * i, .02, .075), (.055 + .012 * (i % 3), .05, .045)), i) for i in range(5)]
    z, p = ziad(), Plat()
    LU = K.empty("lup", (0, 0, 0))
    cyl(INK(), LU, (0, 0, 0), .035, .07, (PI / 2, 0, 0), n=30)
    cyl(BRAS(), LU, (0, -.035, 0), .038, .012, (PI / 2, 0, 0), n=30)
    TO = [K.tube("tng", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .008, STEEL(), None) for _ in range(2)]
    ST = ball(sm[3], None, (0, 0, -30), .05)
    FL = [(ball(sm[i % 4], None, (0, 0, -30), (.030, .028, .024)), r.random(), r.uniform(-1, 1)) for i in range(26)]
    keylight(1.4, (0, 1.5, 1.6))

    def anim(t, lt, u):
        flow(R_, t)
        k = 0 if u < .26 else 1 if u < .48 else 2
        a = (.04, .26, .48)[k]
        q = seg(u, a, a + .20)
        s0 = Vector((.05 - .30 + .15 * (k * 2), 4.97, .42))
        f = Vector((.42, 4.85, .98))
        c = s0.lerp(f, ease(min(1, q * 1.8)))
        if q >= 1 and k < 2:
            c = c + Vector((-.9 * (u - a - .20) * 14, 0, 0))
        sc = ease(seg(u, .68, .74))
        ST.location = c if u < .70 else (0, 0, -30)
        ST.scale = ((.115, .10, .085), (.075, .075, .075), (.055, .050, .042))[k]
        z.location = (-.95, 5.75, -.42)
        hd = c - Vector(z.location) + Vector((-.16, .12, .12))
        zi(T, t, z, (hd.x, hd.y, hd.z, -.5, .2), (-.34, -.34, 1.05, -.2, .3), 1, yaw=.40, pitch=.16, lean=.14, brows=.6, blink=9)
        hw = c + Vector((-.16, .10, .10))
        for q_, o in zip((-1, 1), TO):
            A.pts(o, [hw, hw.lerp(c, .5) + Vector((0, .025 * q_, .01)), c + Vector((0, .03 * q_, 0))])
        LU.location = Vector((-.80, 5.42, 1.235))
        LU.rotation_euler = (.16, 0, .4)
        no = math.sin(9 * t) * ((.12 < u < .26) or (.34 < u < .48))
        ye = (.56 < u < .68)
        p.put(t, (1.45, 5.35 - .25 * sc, .05), -.62 + .15 * sc, 1.65, (-.7, .5) if sc < .1 else (0, -.3), .9 + .3 * ye, lt - 3.1, .1 + .6 * ye, yaw=.28 * no, nod=.18 * abs(math.sin(8 * t)) * ye + .42 * sc * (1 - seg(u, .88, .95)), open=1.2 * sc * (.5 + .5 * math.sin(15 * t)) * (u < .92), cheek=.9 * seg(u, .74, .92), tail=.4)
        m_ = Vector((1.05, 4.35, .10))
        for o, ph, x in FL:
            q = (2.2 * t + ph) % 1
            o.location = m_ + Vector((.35 * x * (1 - q), -.25 * (1 - q) * ph, .42 * math.sin(PI * q))) + Vector((.1, .45, .12)) * q if .72 < u < .92 else (0, 0, -30)
        dolly(ease(u), (.45, 1.05, 1.25), (.05, 1.25, 1.15), (-.10, 6, .92), (.35, 6, .88), lerp(26, 27, u), (-.05, .05))
        return {}
    return anim


def s_menu(S, T):
    """A restaurant on the beach: the animal sits at a table with a candle and a napkin; Burghi as a waiter with a towel lifts a silver lid: on the plate one stone with a leaf; he bows; the bill comes: one button; he bites on the stone and all his springs come out."""
    h, R_ = _shore(65, "eve54", 1.8, 8.4, 2.2)
    M3.rtable((.35, 5.45, 0), .72, .66)
    p = Plat()
    b, TH = burghi()
    V.lathe("stl", [(0, 0), (.36, 0), (.36, .05), (.10, .10), (.08, .42), (.36, .48), (.36, .54), (0, .54)], O.WOOD(1), None, n=50).location = (1.45, 5.75, 0)
    cyl(IVOR(), None, (.70, 5.70, .78), .028, .22)
    fl = ball(glow("h_flm", (1, .66, .22), 1.2), None, (.70, 5.70, .94), (.022, .022, .045))
    LI = K.light("POINT", (.70, 5.55, 1.05), 14, (1, .66, .30), .06)
    M3.plate(None, 1.15).location = (.30, 5.25, .675)
    ST = ball(K.pbr("h_stn1", (.40, .30, .15), .55, coat=.4, bump=.4, bscale=8), None, (.30, 5.25, .80), (.15, .12, .10))
    K.mesh("lef", [(0, 0, 0), (.06, -.03, .05), (.15, -.02, .07), (.08, .03, .04)], [(0, 1, 2, 3)], FELT(6), ST, smooth=False).scale = (6, 6, 9)
    CLO = V.lathe("clo", [(.29, 0), (.28, .10), (.20, .22), (.05, .27), (0, .275)], STEEL(), None, n=70)
    ball(STEEL(), CLO, (0, 0, .30), .03)
    NP = K.mesh("npk", [(-.12, 0, .06), (.12, 0, .06), (0, -.02, -.20)], [(0, 1, 2)], IVOR(), p.H, smooth=False)
    NP.location = (0, -.10, -.10)
    TW = hb(IVOR(), None, (0, 0, 0), (.09, .035, .20), bevel=.02)
    SPR = [K.tube("spg", [(.05 * math.cos(.9 * i), .05 * math.sin(.9 * i), .012 * i) for i in range(30)], .008, STEEL(), None) for _ in range(5)]
    stars(40, 6, (24, 30))
    keylight(1.3, (0, 1.6, 1.7))

    def anim(t, lt, u):
        flow(R_, t)
        op = ease(seg(u, .12, .24))
        CLO.location = Vector((.30, 5.25, .69)).lerp(Vector((-.32, 5.05, 1.45)), op)
        CLO.rotation_euler = (0, -.5 * op, 0)
        fl.scale = (.022, .022, .045 + .008 * math.sin(19 * t))
        LI.data.energy = 14 + 3 * math.sin(17 * t)
        bi = seg(u, .60, .66)
        ST.location = Vector((.30, 5.25, .80)).lerp(Vector((-.42, 4.88, 1.42)), ease(seg(u, .46, .58))) + Vector((0, 0, .0))
        sp = seg(u, .66, .69)
        bw = ease(seg(u, .26, .34)) * (1 - ease(seg(u, .40, .46)))
        sh = .03 * math.sin(44 * t) * (.64 < u < .72)
        bu(T, t, lt, b, -.95 + sh, 5.45, .45, z=.02, look=(.7, -.2) if u < .5 else (.3, .2), wide=1.0 + .8 * sp, brow=.5 + .5 * sp, nod=.05 + .25 * bw, tilt=.05 * math.sin(3 * t) + .15 * sp * math.sin(6 * t), arms=(1.3, 1.75 + .5 * op * (u < .46) + .4 * (u > .5)), blink=lt - 2.6 if u < .6 else lt - 9)
        b.rotation_euler.x = .20 * bw
        TW.location, TW.rotation_euler = (-1.42, 5.15, .98), (0, .06 * math.sin(3 * t), 0)
        TH.location.z = .225 + .30 * sp * abs(math.sin(5 * t))
        for i, o in enumerate(SPR):
            q = seg(u, .66, .72)
            w = 1 + .25 * math.sin(14 * t + i) * q
            a = -1.2 + .6 * i
            o.location = (-.95 + .16 * math.sin(a), 5.36, 1.62) if q > 0 else (0, 0, -30)
            o.rotation_euler = (0, a, 0)
            o.scale = (1, 1, (.2 + 1.2 * q) * w)
        p.put(t, (1.42, 5.70, .60), -.78, 1.25, (-.6, .2), .95, lt - 2.9, .4, nod=.05, tail=.3, cheek=.4, open=.4 * (u > .72) * abs(math.sin(9 * t)))
        dolly(ease(u), (.45, .95, 1.35), (-.35, 1.35, 1.55), (.25, 6, 1.18), (.05, 6, 1.26), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_mill(S, T):
    """Inside: a mill of the size of a house; two broad horny plates like mill stones turn against each other, between them jumps gravel; from above fall snails and shrimps through a funnel, below runs a green porridge into a bucket; Ziad turns the crank and counts the time."""
    P.air("shop54", 1.7)
    shop(4, 9.0, 66, True)
    hn = K.pbr("h_hrn", (.38, .27, .11), .5, coat=.4, bump=.6, bscale=10)
    UP, LO_ = K.empty("up", (0, 6.0, 1.72)), K.empty("lo", (0, 6.0, 1.10))
    for e, q in ((UP, 1), (LO_, -1)):
        V.lathe("mil", [(0, -.17), (1.02, -.17), (1.10, -.10), (1.10, .10), (1.02, .17), (0, .17)], hn, e, n=90)
        for i in range(16):
            a = 2 * PI * i / 16
            hb(INK(), e, (1.085 * math.cos(a), 1.085 * math.sin(a), 0), (.05, .014, .13), (0, .0, a), bevel=.004)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        cyl(O.WOOD(1), None, (1.30 * math.cos(a), 6.0 + 1.0 * math.sin(a), 1.25), .07, 2.5)
    hb(O.WOOD(1), None, (0, 6.0, 2.52), (1.15, .95, .07), bevel=.02)
    hb(O.WOOD(1), None, (0, 6.0, .72), (1.15, .95, .07), bevel=.02)
    V.lathe("fun", [(.10, 2.55), (.12, 2.75), (.62, 3.30), (.66, 3.30), (.16, 2.72), (.14, 2.55)], BRAS(), None, n=70).location = (0, 5.7, 0)
    cyl(BRAS(), None, (1.45, 6.0, 1.72), .035, .9, (0, PI / 2, 0))
    CK = K.empty("crk", (1.90, 6.0, 1.72))
    K.tube("crk", [(0, 0, 0), (0, 0, .34), (.20, 0, .34)], .030, BRAS(), CK)
    r = random.Random(6)
    sm = [K.pbr("h_stn%d" % i, c, .55, coat=.4, bump=.4, bscale=8) for i, c in enumerate(((.30, .30, .17), (.40, .30, .15), (.17, .23, .17), (.46, .19, .07)))]
    GR = [(ball(sm[i % 4], None, (0, 0, 0), (.055, .05, .045)), r.uniform(0, 2 * PI), r.uniform(.55, 1.05), r.random()) for i in range(44)]
    FD = []
    for i in range(6):
        e = K.empty("fod", (0, 0, 0))
        if i % 2:
            ball(FELT((0, 1, 6)[i // 2]), e, (0, 0, 0), (.12, .08, .12))
            K.tube("sns", [((.10 - .0042 * j) * math.cos(.5 * j), -.08, (.10 - .0042 * j) * math.sin(.5 * j)) for j in range(24)], .008, IVOR(), e)
        else:
            shrimp(e, .55)
        FD.append((e, i))
    pg = K.pbr("h_pgr", (.24, .30, .070), .35, coat=.7)
    JT = K.tube("jet", [(0, 0, .1 * i) for i in range(6)], .06, pg, None, [1.1, 1, .9, .85, .9, 1.2])
    V.lathe("bkt", [(0, .02), (.26, .02), (.34, .44), (.36, .44), (.36, .47), (.32, .47), (.25, .05), (0, .05)], STEEL(), None, n=60).location = (-.62, 4.95, 0)
    PD = cyl(pg, None, (-.62, 4.95, .1), .27, .02, n=50)
    z = ziad()
    PF = Puff(14, (.46, .40, .24), .5, 66)
    keylight(1.4, (0, 1.7, 1.8))

    def anim(t, lt, u):
        a = 3.6 * t
        jt = .018 * math.sin(33 * t)
        UP.rotation_euler, LO_.rotation_euler = (0, 0, a), (0, 0, -.6 * a)
        UP.location.z = 1.74 + jt
        for o, p, r_, ph in GR:
            q = p + 1.3 * t * (1 if ph > .5 else .6)
            o.location = (r_ * math.cos(q), 6.0 + r_ * math.sin(q), 1.36 + .13 * abs(math.sin(11 * t + 9 * ph)))
            o.rotation_euler = (5 * t, 9 * ph, 0)
        CK.rotation_euler = (a, 0, 0)
        for e, i in FD:
            q = (.75 * t + i / 6) % 1
            e.location = (.35 * math.sin(3 * i) * (1 - q), 5.7, 4.6 - 1.85 * q * q - .1) if q < .98 else (0, 0, -30)
            e.rotation_euler = (0, 5 * q + i, 0)
            s = 1.25 * (1 - .7 * seg(q, .85, 1))
            e.scale = (s, s, s)
        A.pts(JT, [(-.42, 5.35, .92), (-.52, 5.12, .92), (-.60, 4.98, .80), (-.62 + .01 * math.sin(9 * t), 4.95, .60), (-.62, 4.95, .38), (-.62, 4.95, .10 + .28 * u)])
        PD.location.z = .08 + .30 * u
        PF.put((1.2 * t) % 1, (.9, 5.1, 1.4), .35)
        z.location = (2.45, 5.85, .0)
        h_ = Vector((2.12, 5.98 - .34 * math.sin(a), 1.72 + .34 * math.cos(a))) - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h_.x, h_.y - .10, h_.z, -.6, .2), 1, yaw=-.45, pitch=.02, lean=.06 * math.sin(a), brows=.6, blink=lt - 2.8)
        dolly(ease(u), (-.75, .65, 1.15), (.65, .95, 1.75), (.05, 6, 1.68), (.25, 6, 1.55), lerp(20, 22, u), (.05, -.05))
        return {}
    return anim


def s_lift(S, T):
    """Burghi, in a lift boy's jacket, stands in a lift with a pot of green porridge under his arm: next stop: stomach; the pointer over the door goes round, the doors open: a brick wall; he presses the button again: a brick wall with a picture of a stomach; again: a broom closet."""
    P.air("shop54", 1.8)
    shop(2, 8.8, 67)
    E = K.empty("lft", (.1, 7.0, 0))
    hb(O.WOOD(1), E, (-1.22, 0, 1.55), (.14, .30, 1.55), bevel=.02)
    hb(O.WOOD(1), E, (1.22, 0, 1.55), (.14, .30, 1.55), bevel=.02)
    hb(O.WOOD(1), E, (0, 0, 3.10), (1.40, .32, .26), bevel=.03)
    cyl(IVOR(), E, (0, -.33, 3.10), .22, .02, (PI / 2, 0, 0), n=50)
    ring(BRAS(), E, (0, -.34, 3.10), .22, .018, (PI / 2, 0, 0))
    ND = K.empty("ndl", (0, -.36, 3.10), E)
    hb(INK(), ND, (0, 0, .08), (.010, .004, .08), bevel=0)
    BK_ = []
    for k in range(3):
        e = K.empty("bac", (0, .45, 0), E)
        if k < 2:
            for j in range(12):
                for i in range(6):
                    hb(FELT((0, 7, 5)[(i * 7 + j * 3) % 3]), e, (-1.05 + .42 * i + .21 * (j % 2) - .1, 0, .13 + .24 * j), (.195, .05, .105), bevel=.02)
        if k == 1:
            hb(BRAS(), e, (0, -.08, 1.65), (.46, .02, .52), bevel=.01)
            hb(PAPER(), e, (0, -.10, 1.65), (.40, .02, .46), bevel=0)
            K.tube("sto", [(.10, -.13, 2.02), (.10, -.13, 1.86), (.16, -.13, 1.68), (.06, -.13, 1.50), (-.12, -.13, 1.52), (-.20, -.13, 1.44)], .085, FELT(0), e, [.45, .6, 1.2, 1.35, .8, .5])
        if k == 2:
            hb(FELT(5), e, (0, .15, 1.45), (1.1, .02, 1.45), bevel=0)
            for x, a in ((-.45, .10), (.30, -.12)):
                cyl(O.WOOD(0), e, (x, 0, 1.3), .025, 1.9, (0, a, 0))
                V.lathe("brm", [(.20, 0), (.17, .22), (.05, .42), (0, .42)], K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50), e, n=30).location = (x - 1.0 * a, 0, .05)
            V.lathe("bkt", [(0, .02), (.20, .02), (.26, .34), (.24, .34), (.18, .05), (0, .05)], STEEL(), e, n=50).location = (.72, -.1, 0)
        BK_.append(e)
    DR = [(q, hb(BRAS(), E, (0, -.12, 1.45), (.54, .03, 1.42), bevel=.01)) for q in (-1, 1)]
    PN = K.empty("pnl", (1.55, 6.85, 1.25))
    hb(BRAS(), PN, (0, 0, 0), (.12, .03, .20), bevel=.01)
    BT = [button(PN, (0, -.05, .09 - .18 * i), .06, i) for i in range(2)]
    b, TH = burghi()
    PT = K.empty("pot", (0, 0, 0))
    V.lathe("pot", [(0, 0), (.22, 0), (.26, .06), (.26, .30), (.28, .32), (.24, .32), (.23, .06), (0, .04)], K.pbr("h_pot", (.045, .17, .145), .3, coat=.8), PT, n=60)
    cyl(K.pbr("h_pgr", (.24, .30, .070), .35, coat=.7), PT, (0, 0, .27), .235, .03, n=40)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        k = 0 if u < .40 else 1 if u < .70 else 2
        a = (.10, .40, .70)[k]
        op = ease(seg(u, a + .08, a + .14)) * (1 - (ease(seg(u, a + .24, a + .29)) if k < 2 else 0))
        for q, o in DR:
            o.scale.x = .54 * (1 - .85 * op)
            o.location.x = q * (.54 + .50 * op)
        for j, e in enumerate(BK_):
            e.location.z = 0 if j == k else -30
        ND.rotation_euler = (0, -1.2 + 2.4 * ((3 * seg(u, a - .02, a + .08) + k) / 3 % 1.01) + .05 * math.sin(20 * t), 0)
        pr = max(math.exp(-((u - s) / .018) ** 2) for s in (.08, .39, .69))
        BT[0].location.y = -.05 + .03 * pr
        bu(T, t, lt, b, .65, 5.55, lerp(-.25, .3, pr), z=.02, look=(.8, .0) if pr > .3 else (-.2, .5) if op > .5 else (.0, .1), wide=1.1 + .4 * op, brow=.3 + .6 * op, tilt=.04 * math.sin(3 * t), nod=.02 - .06 * op, arms=(1.75, 1.7 + .55 * pr), blink=lt - 2.4)
        PT.location, PT.rotation_euler = (.12, 5.12, .84), (.05, .05 * math.sin(3 * t), 0)
        dolly(ease(u), (-.55, 1.05, 1.35), (.15, 1.15, 1.65), (.05, 6, 1.42), (.25, 6, 1.52), lerp(22, 24, u), (.04, -.04))
        return {}
    return anim


def s_slide(S, T):
    """A slide of rust-red cloth from the mouth, in two bold loops round a tower of spools, out at the end: a snail, a shrimp and Ziad whizz down without a stop; at the place of the stomach stands only a signpost with nothing on it; he waves as he flies past."""
    P.air("day54", 1.9)
    h = patch(-.05, 68, amp=.5, flat=10)
    for i in range(5):
        spool(None, (.2, 6.6, .92 * i), .94, (3, 1, 6, 0, 2)[i])
    n = 120
    CV = []
    for i in range(n):
        q = i / (n - 1)
        a = -.6 * PI + 4.6 * PI * q
        r_ = 1.35 + .55 * q
        c = Vector((.2 + r_ * math.cos(a), 6.6 + .72 * r_ * math.sin(a), 3.9 - 3.45 * q ** .92))
        if q > .90:
            k = (q - .90) / .10
            c = c.lerp(Vector((c.x + .3 * k, c.y - .5 * k, .32)), k)
        CV.append(c)
    v, m = [], 9
    for i, c in enumerate(CV):
        d = (CV[min(n - 1, i + 1)] - CV[max(0, i - 1)]).normalized()
        sd = d.cross(Vector((0, 0, 1))).normalized()
        for j in range(m):
            b_ = -PI * .5 + PI * j / (m - 1)
            v.append(c + sd * .40 * math.sin(b_) + Vector((0, 0, .30 * (1 - math.cos(b_)))))
    K.mesh("sld", v, OK.grid(m, n), FELT(0), None).modifiers.new("s", "SOLIDIFY").thickness = .05
    for j in (0, m - 1):
        stitches([[Vector(v[i * m + j]) + Vector((0, 0, .03)) for i in range(n)]], THR(1), .12, .08, .020, .014)
    SG = K.empty("sgn", (2.75, 5.6, 0))
    cyl(O.WOOD(1), SG, (0, 0, .75), .04, 1.5)
    hb(O.WOOD(0), SG, (0, -.05, 1.45), (.40, .025, .17), bevel=.01)
    z, (b, TH) = ziad(), burghi()
    sn = K.empty("snl", (0, 0, 0))
    ball(FELT(1), sn, (0, 0, .16), (.18, .12, .17))
    K.tube("sns", [((.15 - .006 * j) * math.cos(.5 * j), -.115, .16 + (.15 - .006 * j) * math.sin(.5 * j)) for j in range(24)], .010, IVOR(), sn)
    K.tube("snl", [(-.24, 0, .02), (.1, 0, .03), (.27, 0, .16)], .05, K.pbr("h_snb", (.50, .40, .16), .5, coat=.5), sn, [.3, 1, .8])
    sh = K.empty("shr", (0, 0, 0))
    shrimp(sh, .62).location = (0, 0, .15)
    keylight(1.4, (0, 1.6, 2.2))

    def at(q):
        q = min(.999, max(0, q)) * (n - 1)
        i = int(q)
        c = CV[i].lerp(CV[min(n - 1, i + 1)], q - i)
        d = CV[min(n - 1, i + 2)] - CV[max(0, i - 1)]
        return c, math.atan2(d.x, -d.y)

    def anim(t, lt, u):
        g = u * 1.05
        for o, dl_, s in ((sn, .10, 1.15), (sh, .20, 1.2)):
            c, a = at(g + dl_ - .05)
            o.location, o.rotation_euler, o.scale = c + Vector((0, 0, .06)), (0, .15 * math.sin(9 * t), a - PI / 2), (s,) * 3
        c, a = at(g - .06)
        z.location = c + Vector((0, 0, -.62))
        z.rotation_euler = (-.35, .10 * math.sin(3 * t), a)
        s = math.sin(8 * t)
        zi(T, t, z, (.46, -.10, 1.72 + .06 * s, -1.4, .1), (-.46, -.10, 1.72 - .06 * s, -1.4, .1), 1, yaw=-.2, pitch=.0, brows=1.0, blink=lt - 2.4)
        dz = Vector(z.location) - Vector((-2.05, 5.2, 0))
        bu(T, t, lt, b, -2.05, 5.2, .35, z=.0 + .04 * abs(math.sin(5 * t)), look=(max(-1, min(1, .4 * dz.x)), max(-.6, min(.9, .5 * (dz.z - .4)))), wide=1.3, brow=.9, tilt=.10 * math.sin(5 * t), arms=(1.6, 1.6 + .5 * abs(s)), blink=lt - 3.3)
        SG.rotation_euler = (0, .10 * math.sin(6 * t) * (u > .5), .05)
        dolly(ease(u), (-.85, .35, 2.65), (.65, .45, 1.25), (.05, 6, 2.35), (.25, 6, 1.35), lerp(19, 21, u), (.06, -.06))
        return {}
    return anim


def s_parts(S, T):
    """Burghi shakes out the tailor's box over the table: a row of teeth like buttons on a card, a stomach like a bagpipe, both still with a label; he holds one in every hand, looks at the animal, looks at the box: it is all left over! the animal shrugs with his whole body."""
    P.air("shop54", 1.8)
    shop(1, 8.4, 69)
    h = bench(-.10, 5.35, 1.45, .55, .72, 1)
    BX = carton(None, .95)[0]
    CD = K.empty("crd", (0, 0, 0))
    hb(PAPER(), CD, (0, 0, 0), (.20, .008, .27), bevel=.003)
    for j in range(4):
        for i in range(3):
            hb(IVOR(), CD, (-.11 + .11 * i, -.025, .17 - .115 * j), (.036, .020, .042), bevel=.014)
    ring(INK(), CD, (0, 0, .30), .03, .006, (PI / 2, 0, 0))
    SM = K.empty("stm", (0, 0, 0))
    K.tube("sto", [(.10, 0, .30), (.09, 0, .18), (.13, 0, .02), (.03, 0, -.14), (-.13, 0, -.13), (-.22, 0, -.20)], .085, FELT(0), SM, [.45, .6, 1.25, 1.45, .8, .5])
    stitches([[(.21, -.05, .10), (.20, -.07, -.05), (.12, -.10, -.18), (0, -.10, -.24)]], THR(4), .05, .035, .010, .008, SM)
    LB = [K.empty("lbl", (0, 0, 0)) for _ in range(2)]
    for e in LB:
        hb(FELT(4), e, (0, 0, -.09), (.05, .004, .075), bevel=.004)
        K.tube("lbl", [(0, 0, 0), (0, 0, .10)], .003, INK(), e)
    r = random.Random(9)
    IT = []
    for i in range(12):
        e = K.empty("itm", (0, 0, 0))
        if i % 3 == 0:
            spool(e, (0, 0, -.1), .24, i)
        elif i % 3 == 1:
            button(e, (0, 0, 0), .09, i, (.3, 0, 0))
        else:
            ball(FELT(i), e, (0, 0, 0), (.09, .08, .08))
        IT.append((e, r.uniform(-1, 1), r.uniform(-.8, .6), i))
    b, TH = burghi()
    p = Plat()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        po = ease(seg(u, .02, .12))
        bk = ease(seg(u, .32, .42))
        sk = .04 * math.sin(26 * t) * (.10 < u < .32)
        BX.location = Vector((-.55, 5.25, h + .95 + sk)).lerp(Vector((-1.15, 5.45, h)), bk)
        BX.rotation_euler = (2.6 * po * (1 - bk), 0, .15)
        for e, x, y, i in IT:
            q = max(0, (u - .10 - .012 * i) * 5)
            z0 = h + 1.0 - 4.2 * q * q
            zt = h + .10
            e.location = (-.55 + .62 * x * min(q, .5) * 2, 5.12 + .30 * y * min(q, .5) * 2, max(zt, z0) + (.10 * abs(math.sin(9 * q)) * math.exp(-4 * q) if z0 < zt else 0)) if q > 0 else (0, 0, -30)
            e.rotation_euler = (3 * min(q, .5), 5 * x * min(q, .5), i)
        up = ease(seg(u, .40, .54))
        bu(T, t, lt, b, .05, 6.05, .05 + .25 * math.sin(2.2 * t) * (u > .55), z=.05, look=(.8 * (1 if math.sin(2.2 * t) > 0 else -1), .1) if u > .55 else (-.3, -.7), wide=1.3, brow=.8, tilt=.08 * math.sin(3 * t), nod=.12 * (1 - up), arms=(1.6 + .55 * up, 1.6 + .55 * up), blink=lt - 2.5)
        w = .04 * math.sin(4 * t)
        CD.location, CD.rotation_euler = ((-.55, 5.45, 1.55 + w), (0, .1 + w, .1)) if up > .05 else ((-.35, 4.95, h + .03), (PI / 2, 0, .3))
        SM.location, SM.rotation_euler = ((.68, 5.45, 1.50 - w), (0, -.1 + w, -.1)) if up > .05 else ((.35, 5.0, h + .12), (1.3, 0, .3))
        LB[0].location, LB[1].location = Vector(CD.location) + Vector((.22, -.02, -.12)), Vector(SM.location) + Vector((.22, -.10, .05))
        if up <= .05:
            LB[0].location = LB[1].location = (0, 0, -30)
        LB[0].rotation_euler = LB[1].rotation_euler = (0, .3 * math.sin(5 * t), 0)
        sg = abs(math.sin(PI * 2 * seg(u, .72, .92)))
        p.put(t, (1.72, 5.05, .0), -.50, 1.5, (-.5, .7), 1.0, lt - 3.0, .3 + .6 * sg, bob=-.05 * sg, nod=-.18, tail=.3, swim=1.4 * sg, cheek=.2)
        dolly(ease(u), (-.75, .85, 1.45), (.55, 1.05, 1.45), (-.15, 6, 1.18), (.30, 6, 1.20), lerp(24, 25, u), (.05, -.05))
        return {}
    return anim
