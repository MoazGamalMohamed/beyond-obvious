"""FILM 48, scene 12: a book by the light of the sea.

Lines: 0 Z the sailors say... one can read a book by this light! | 1 B give me my book! once upon a time... Burghi the brave! | 2 Z you are holding it upside down! | 3 B that is why the hero walked on his head! | 4 Z and who saw it said... it is a soft light that does not tire the eye! | 5 B I want one for my room! | 6 Z light without fire... and without smoke... and without a wire! | 7 B and without a bill?! | 8 Z and without a bill, Burghi!"""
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
    import milky as Y0
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, Noct, OLIV, STEEL, Yacht, insp, room, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Colorado State"), (4, 4, "PNAS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_read)), dict(t0=w(1) - .3, f=live(s_brave)), dict(t0=w(2) - .3, f=live(s_upside)), dict(t0=w(3) - .3, f=live(s_head)),
            dict(t0=w(4) - .3, f=live(s_soft)), dict(t0=w(5) - .3, f=live(s_room)), dict(t0=w(6) - .3, f=live(s_nofire)), dict(t0=w(7) - .3, f=live(s_nobill)),
            dict(t0=w(8) - .3, f=live(s_free))]


def book(col, par=None, s=1.):
    """An open book, facing the reader (+y side is the cover). Returns (E, leaves)."""
    E = K.empty("bko", (0, 0, 0), par)
    E.scale = (s,) * 3
    for q in (-1, 1):
        hb(col, E, (q * .155, .018, 0), (.155, .008, .205), (0, 0, q * .16), bevel=.004)
        hb(IVOR(), E, (q * .148, -.002, 0), (.143, .010, .190), (0, 0, q * .16), bevel=.003)
        for j in range(8):
            hb(INK(), E, (q * .150 - .012 * (j % 3 == 2), -.0135, .14 - .04 * j), (.105 - .012 * (j % 3), .0015, .004), (0, 0, q * .16), bevel=0)
    return E


def s_read(S, T):
    """Ziad lies in the boat with crossed legs on the sail bag, reads; no lamp far and wide; the light comes from below over the rim onto the page and his face; he turns a leaf; a moth lands on the word: from above, slowly nearer."""
    P.air("nite48", .85)
    Se = Milk(amp=.45, k=.42)
    bt = Boat(meter=False, lamp=False, s=1.25)
    z = Y0.ziad()
    BK = book(S0.TOM(), s=1.25)
    LF = K.mesh("lef", np.zeros((8 * 6, 3)), OK.grid(8, 6), IVOR(), BK)
    MO = K.empty("mth", (0, 0, 0))
    ball(LEATHER(), MO, (0, 0, 0), (.014, .034, .014))
    WG = [ball(MUST(), MO, (q * .035, 0, .006), (.036, .030, .003)) for q in (-1, 1)]
    ll = K.light("AREA", (.4, 2.5, .15), 60, (.75, 1., .50), 2.6, tgt=(0, 4.1, 1.3))
    keylight(.90, (0, 2.8, 1.5))
    a, f = np.meshgrid(np.linspace(0, 1, 8), np.linspace(-1, 1, 6))
    assert ll

    def anim(t, lt, u):
        zz = Se.at(0, 4.2) * .5 + .05
        Se.put(t)
        bt.put(t, (.05, 4.2, zz), .10, roll=.035)
        z.location = (-.05, 4.25, zz + .12)
        ro = .035 * math.sin(1.4 * t)
        tr = ease(seg(u, .40, .60))
        zi(T, t, z, (lerp(.26, .10, math.sin(PI * tr)), -.44, 1.10, .1, .2), (-.22, -.44, 1.08, -.1, .2), 1, yaw=.16 * math.sin(.9 * t), pitch=.26, brows=.6, blink=lt - 2.2)
        BK.location, BK.rotation_euler = (-.03, 3.70, zz + 1.30 + .3 * ro), (-.62, ro, 0)
        th = lerp(.16, PI - .16, tr)
        A.put(LF, np.stack([.28 * a * math.cos(th), -.020 - .28 * a * math.sin(th) - .05 * np.sin(PI * a) * math.sin(th), .185 * f], -1).reshape(-1, 3))
        k = ease(seg(u, .62, .80))
        MO.location = Vector((.9, 3.3, 2.2)).lerp(Vector((.13, 3.62, zz + 1.36)), k) + Vector((.12 * math.sin(9 * t), 0, .08 * math.sin(11 * t))) * (1 - k)
        MO.rotation_euler = (.9, 0, .3)
        for q, o in zip((-1, 1), WG):
            o.rotation_euler = (0, q * (.7 * math.sin(38 * t) if k < 1 else .25 * math.sin(3 * t)), 0)
        dolly(u, (1.55, .35, 3.25), (.35, 1.25, 2.05), (-.05, 4.1, .85), (-.02, 3.9, 1.30), lerp(25, 30, u), (.08, -.04))
        return {}
    return anim


def s_brave(S, T):
    """Story time: a paper theatre pops out of Burghi's book: he himself as a knight made of paper on a snail, with a spoon as his lance, against a dragon with a plug as its tail; he reads with a deep voice and moves the figures with his breath."""
    P.air("nite48", 1.0)
    stars(360, 122)
    Se = Milk(amp=.5)
    hb(O.WOOD(1), None, (0, 3.7, .06), (3.6, .95, .06), bevel=.01)
    for i in range(10):
        hb(O.WOOD(0), None, (0, 2.85 + .19 * i, .122), (3.6, .006, .002), bevel=0)
    b = insp()
    BK = K.empty("bok", (.52, 3.25, .70))
    hb(O.WOOD(0), None, (.52, 3.3, .38), (.52, .26, .26), bevel=.03)
    for q in (-1, 1):
        hb(S0.TOM(), BK, (q * .42, 0, 0), (.42, .30, .014), (0, q * .10, 0), bevel=.005)
        hb(IVOR(), BK, (q * .41, 0, .025), (.40, .285, .014), (0, q * .10, 0), bevel=.004)

    def flat(pts, m, par, y=0., th=.012):
        o = K.mesh("ppr", [(x, y, z_) for x, z_ in pts], [tuple(range(len(pts)))], m, par)
        o.modifiers.new("s", "SOLIDIFY").thickness = th
        return o
    HL = K.empty("hil", (0, .12, .04), BK)
    flat([(-.75, 0), (.75, 0), (.75, .16)] + [(.75 - 1.5 * q, .16 + .12 * math.sin(7 * q) ** 2) for q in np.linspace(0, 1, 18)], OLIV(), HL)
    KN = K.empty("kni", (0, 0, .04), BK)
    flat([(.16 * math.cos(a) - .02, .10 + .16 * math.sin(a)) for a in np.linspace(0, 2 * PI, 26, endpoint=False)], MUST(), KN, .0)
    K.tube("ppr", [(-.02 + .02 * q * math.cos(2.4 * q), -.02, .10 + .02 * q * math.sin(2.4 * q)) for q in np.linspace(0, 6.5, 40)], .006, LEATHER(), KN)
    flat([(-.22, -.05), (.30, -.05), (.36, .03), (.33, .10), (.26, .05), (-.22, .0)], HONEY(), KN, -.015)
    PT = K.pbr("w_brg", (.030, .36, .33), .5)
    flat([(-.02 + .075 * math.cos(a), .33 + .075 * math.sin(a)) for a in np.linspace(0, 2 * PI, 20, endpoint=False)], PT, KN, -.01)
    flat([(-.02 + .10 * math.cos(a), .50 + .075 * math.sin(a)) for a in np.linspace(0, 2 * PI, 20, endpoint=False)], PT, KN, -.012)
    for q in (-1, 1):
        flat([(-.02 + q * .042 + .034 * math.cos(a), .51 + .036 * math.sin(a)) for a in np.linspace(0, 2 * PI, 16, endpoint=False)], CREAM(), KN, -.026, .006)
        flat([(-.01 + q * .042 + .013 * math.cos(a), .51 + .016 * math.sin(a)) for a in np.linspace(0, 2 * PI, 12, endpoint=False)], INK(), KN, -.034, .004)
    flat([(-.10, .56), (.06, .56), (.0, .68), (-.04, .68)], S0.TOM(), KN, -.02)
    K.tube("ppr", [(-.10, -.04, .30), (.34, -.04, .38)], .010, STEEL(), KN)
    ball(STEEL(), KN, (.38, -.04, .39), (.050, .008, .032))
    DR = K.empty("drg", (.40, .02, .04), BK)
    flat([(-.10, 0), (.24, 0), (.27, .18), (.20, .36), (.08, .42), (.10, .56), (.02, .64), (-.16, .58), (-.18, .50), (-.04, .48), (-.06, .34), (-.12, .16)], S0.TOM(), DR)
    for i in range(4):
        flat([(.10 + .045 * i, .58 - .10 * i), (.20 + .045 * i, .60 - .09 * i), (.15 + .04 * i, .48 - .10 * i)], MUST(), DR, .012)
    flat([(-.02 + .022 * math.cos(a), .57 + .022 * math.sin(a)) for a in np.linspace(0, 2 * PI, 12, endpoint=False)], CREAM(), DR, -.012, .006)
    K.tube("ppr", [(.24, 0, .05), (.36, 0, .06), (.40, 0, .16)], .012, S0.TOM(), DR)
    hb(INK(), DR, (.40, 0, .20), (.030, .012, .030), bevel=.004)
    for q in (-1, 1):
        hb(BRAS(), DR, (.40 + q * .014, 0, .25), (.005, .004, .025), bevel=0)
    FI = [flat([(-.05, 0), (.05, -.03), (.05, .03)], (MUST(), HONEY())[i % 2], None) for i in range(5)]
    ll = K.light("AREA", (.4, 2.3, .2), 34, (.75, 1., .50), 2.6, tgt=(0, 3.7, 1.3))
    keylight(1.05, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        up = ease(seg(u, .12, .28))
        for E, d in ((HL, 0), (KN, .04), (DR, .08)):
            k = ease(seg(u, .12 + d, .26 + d))
            E.rotation_euler = (-1.45 * (1 - k), 0, 0)
            E.scale = (1, 1, max(.02, k))
        ch = seg(u, .52, .72)
        KN.location.x = -.42 + .24 * ch + .02 * math.sin(6 * t)
        KN.location.z = .04 + .03 * abs(math.sin(7 * t)) * up
        DR.location.x = .40 + .10 * seg(u, .70, .80)
        DR.rotation_euler = (DR.rotation_euler[0], -.12 * math.sin(4 * t) * up + .55 * seg(u, .72, .84), 0)
        for i, o in enumerate(FI):
            e = (2.2 * t + i / 5) % 1
            on = .34 < u < .70
            o.location = (.52 + .22 - .30 * e, 3.22, 1.30 + .05 * math.sin(5 * e + i)) if on else (0, 0, -9)
            o.scale = (1.2 * (1 - .6 * e),) * 3
        w = math.sin(5 * t)
        bu(T, t, lt, b, -.62, 3.70, .55, z=.12, look=(.7, -.6), wide=1.1 + .3 * (u > .7), brow=-.4 + .9 * seg(u, .7, .8), tilt=.10 * w, nod=.12, arms=(2.0 + .3 * w, 2.15 + .10 * w), blink=lt - 1.6)
        dolly(u, (.75, -.05, 1.55), (.20, .75, 1.25), (.05, 3.6, .95), (.20, 3.5, 1.02), 27, (-.05, .05))
        return {}
    return anim


def s_upside(S, T):
    """The camera itself stands on its head: Burghi, sea and stars hang from above, only the letters in the book stand upright; Ziad puts his head into the picture (upside down too), takes the book, turns it: with it the whole world turns round."""
    P.air("nite48", 1.0)
    stars(520, 123, y=(24, 40))
    Se = Milk(amp=.5)
    bt = Boat(meter=False, lamp=False, s=1.2)
    b = insp()
    z = Y0.ziad()
    BK = book(S0.TOM(), s=1.5)
    ll = K.light("AREA", (.4, 2.3, .2), 50, (.75, 1., .50), 2.6, tgt=(0, 3.9, 1.3))
    keylight(1.05, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        zz = .05 + .02 * math.sin(1.5 * t)
        bt.put(t, (0, 4.1, zz), .05)
        k = ease(seg(u, .46, .72))
        ro = PI * (1 - k)
        BK.location, BK.rotation_euler = (.30, 3.52, zz + 1.10), (-.35, PI * k, 0)
        bu(T, t, lt, b, .30, 4.05, 0, z=zz + .10, look=(-.5 * seg(u, .2, .3), lerp(-.5, -.3, k)), wide=lerp(1.0, 1.5, seg(u, .44, .54)), brow=.6, tilt=.05 * math.sin(2 * t), nod=.12, arms=(2.1, 2.1), blink=lt - 1.2)
        z.location = (-.62, 4.15, zz + .10)
        r_ = ease(seg(u, .32, .46)) * (1 - ease(seg(u, .74, .84)))
        zi(T, t, z, (lerp(.34, .62, r_), lerp(-.26, -.52, r_), lerp(1.02, 1.16, r_), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, pitch=.10, brows=.7, blink=lt - 2.4)
        cam((.10 * math.sin(t), lerp(.95, .35, u), 1.45 + .1 * k), (-.08, 4, lerp(1.08, 1.02, k)), lerp(27, 25, u), roll=ro + .04 * math.sin(1.3 * t))
        return {}
    return anim


def s_head(S, T):
    """The pictures of his story as he had read it: the knight Burghi rides through a land on his head: his wheel turns in the air, his cap ploughs the sand, he fights bravely against a cloud under his feet; a cactus greets."""
    P.air("day48", 1.05)
    ground((.36, .22, .070), (.42, .27, .085), amp=.07, seed=14)
    for i in range(6):
        x, y = -4.6 + 1.8 * i, 7.4 + .7 * (i % 3)
        E = K.empty("cac", (x, y, 0))
        K.tube("cac", [(0, 0, -.05), (0, 0, 1.0 + .3 * (i % 2))], .17, OLIV(), E, [1, 1, .85])
        for q in (-1, 1):
            K.tube("cac", [(q * .10, 0, .45), (q * .38, 0, .50), (q * .40, 0, .85)], .095, OLIV(), E)
        ball(S0.TOM(), E, (0, 0, 1.18 + .3 * (i % 2)), .08)
    CL = K.empty("cld", (.85, 4.6, 2.55))
    for i in range(9):
        ball(IVOR(), CL, (.45 * math.cos(2.4 * i) * (.4 + .07 * i), .10 * math.sin(3 * i), .18 * math.sin(2.4 * i)), .27 - .012 * i)
    ce = Eyes(CL, (-.05, -.28, .02), .8, brow=LEATHER())
    b = insp(bag=False)
    C_ = K.mesh("cap", np.zeros((12 * 14, 3)), OK.grid(12, 14), S0.TOM(), None)
    a, f = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(0, 1, 14))
    sp = spoon(1.4)
    DS = [(ball(HONEY(), None, (0, 0, -9), .05), i) for i in range(14)]
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        x = lerp(-1.6, .75, ease(u))
        hop = .10 * abs(math.sin(5 * t))
        bu(T, t, lt, b, x, 4.0, 0, z=1.62 + hop, look=(.6, .3), wide=1.3, brow=-.3, tilt=.06 * math.sin(5 * t), arms=(2.0 + .3 * math.sin(9 * t), 2.3), blink=lt - 1.4)
        b.rotation_euler = (0, PI + .10 * math.sin(5 * t), .2 * math.sin(2 * t))
        w = .34 + .20 * f
        A.put(C_, np.stack([x + .10 + w * a * .8, 4.32 + .25 * f + .05 * np.sin(5 * a + 6 * t), .95 + hop - .85 * f + .06 * np.sin(4 * f + 7 * t)], -1).reshape(-1, 3))
        th = seg(u, .55, .95)
        st = math.sin(9 * t) * (u > .5)
        sp.location, sp.rotation_euler = (x + .52, 3.80, 1.55 + hop + .12 * st), (PI + .1, -.35 - .2 * st, 0)
        CL.location = (lerp(1.7, 1.45, u) + .3 * th, 4.5, 2.45 + .08 * math.sin(2 * t) + .15 * th)
        ce.put((-.7, -.6), 1.2 + .4 * th, blink=lt - 2.1, brow=.8)
        for o, i in DS:
            e = (1.7 * t + i / 14) % 1
            o.location, o.scale = (x - .2 - .9 * e, 3.9 + .1 * (i % 3), .06 + .22 * e * (1 - .5 * e)), (.04 + .10 * e * (1 - e) * 2,) * 3
        dolly(u, (-.65, -.45, .75), (.35, -.65, 1.05), (-.35, 4.4, 1.22), (.35, 4.4, 1.30), 24, (-.06, .06))
        return {}
    return anim


def s_soft(S, T):
    """What the light is like: a harsh street lamp makes a turtle squint, Ziad switches it off with a click; now only the sea: it lies on the faces like milk on cocoa; turtles, a seal, a gull, all of them open their eyes and breathe out."""
    P.air("nite48", .85)
    stars(480, 125)
    ground((.20, .155, .075), (.17, .13, .065), amp=.05, seed=15)
    Se = Milk(y=(6.2, 60), amp=.45, k=.42, z=-.03)
    LP = K.empty("lam", (.25, 5.0, 0))
    cyl(INK(), LP, (0, 0, 1.45), .035, 2.9)
    K.tube("lam", [(0, 0, 2.85), (.10, -.05, 3.05), (.45, -.15, 3.05)], .035, INK(), LP)
    V.lathe("lam", [(.24, -.14), (.10, .04), (0, .06)], INK(), LP, n=40).location = (.50, -.18, 3.0)
    lb = K.pbr("w_lmb", (.9, .85, .7), .3, emit=(1, .93, .74), es=2.)
    ball(lb, LP, (.50, -.18, 2.88), .10)
    ls = lb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    sl = K.light("SPOT", (.75, 4.7, 2.8), 700, (1, .95, .82), .05, tgt=(.7, 4.1, 0))
    BX = K.empty("swb", (.25, 4.94, 1.10))
    hb(S0.TOM(), BX, (0, 0, 0), (.085, .05, .12), bevel=.015)
    SW = hb(IVOR(), BX, (0, -.06, 0), (.022, .03, .040), (.4, 0, 0), bevel=.008)
    TU = []
    sh = (OLIV(), GREEN(1), OLIV())
    for i, (x, y, s) in enumerate(((.95, 3.95, 1.25), (1.65, 4.35, .95), (.55, 3.35, .75))):
        E = K.empty("tur", (x, y, .03))
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, (-.2, .25, .1)[i])
        V.lathe("tur", [(.27, .05), (.29, .09), (.22, .20), (.10, .26), (0, .27)], sh[i], E, n=8)
        ball(HONEY(), E, (0, 0, .07), (.25, .25, .05))
        for q in (-1, 1):
            ball(HONEY(), E, (q * .27, -.12, .04), (.12, .055, .02), (0, 0, -q * .7))
            ball(HONEY(), E, (q * .22, .20, .04), (.08, .045, .02), (0, 0, q * .7))
        H1 = K.empty("tuh", (0, -.32, .15), E)
        ball(HONEY(), H1, (0, 0, 0), (.085, .10, .080))
        TU.append((E, H1, Eyes(H1, (0, -.075, .030), .44)))
    z = Y0.ziad((-.72, 4.25, .0))
    ll = K.light("AREA", (.3, 3.0, .1), 0, (.75, 1., .50), 3.2, tgt=(0, 4.3, 1.0))
    keylight(.80, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t, k=.55 + .45 * seg(u, .3, .5))
        of = seg(u, .28, .30)
        fk = 1 if of == 0 else 0
        ls.default_value, sl.data.energy = 2.0 * fk + .02, 700 * fk
        ll.data.energy = 62 * ease(seg(u, .30, .50))
        SW.rotation_euler = (.4 - .8 * of, 0, 0)
        p = ease(seg(u, .08, .24)) * (1 - ease(seg(u, .34, .46)))
        op = ease(seg(u, .34, .56))
        z.location = (-.30, 4.55, 0)
        zi(T, t, z, (lerp(.34, .50, p), lerp(-.26, .20, p), lerp(1.0, 1.14, p), .1, .3), (lerp(-.28, -.45, op), -.26, lerp(1.0, 1.16, op), -.1, .4), 1, yaw=lerp(.35, .60, p), pitch=lerp(.05, -.06, op), brows=.6 + .3 * op, blink=lt - 3.4)
        for i, (E, H1, e) in enumerate(TU):
            br = math.sin(1.7 * t + i)
            H1.location = (0, -.32 - .03 * op, .15 + .05 * op + .008 * br)
            H1.rotation_euler = (-.25 * op, .10 * math.sin(1.2 * t + i), 0)
            e.put((-.2 * (1 - op), .5 * op), lerp(.12, 1.0, op), blink=lt - 3 - .4 * i, brow=lerp(-.9, .5, op))
            E.location.z = .03 + .006 * br
        dolly(ease(u), (.65, -.25, 1.75), (.15, .35, .95), (.25, 4.6, 1.30), (.35, 4.4, .72), lerp(24, 27, u), (.05, -.04))
        return {}
    return anim


def s_room(S, T):
    """Burghi's bedroom of the future: a bed as a boat, the sea in the bath tub instead of a night lamp; he draws it into the room on a trolley; it laps over; he lies on his pillow, the ceiling shines in waves; a rubber duck goes by the bed."""
    P.air("room48", .55)
    hb(O.WOOD(0), None, (0, 5, -.06), (6, 4.2, .05), bevel=0)
    wl = K.pbr("w_bwl", (.10, .15, .095), .8, bump=.2, bscale=5)
    hb(wl, None, (0, 7.6, 2.2), (6, .08, 2.4), bevel=0)
    for i in range(26):
        ball(MUST(), None, (-4.4 + .74 * (i % 13), 7.50, 1.5 + 1.1 * (i // 13) + .3 * (i % 2)), (.05, .01, .05))
    n, m = 50, 30
    a, f = np.meshgrid(np.linspace(-4.5, 4.5, n), np.linspace(0, 1, m))
    cm = K.pbr("w_ceil", (.10, .16, .085), .8, emit=(.60, 1., .40), es=.0)
    CE = K.mesh("cei", np.zeros((n * m, 3)), OK.grid(n, m), cm, None)
    cs = cm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    CA = [K.tube("cau", [(0, 0, 0)] * 40, .020, LUM(.9), None) for _ in range(7)]
    BD = K.empty("bed", (-.62, 4.9, 0))
    hb(S0.TOM(), BD, (0, 0, .26), (.52, .92, .16), bevel=.06)
    hb(IVOR(), BD, (0, -.02, .46), (.50, .88, .10), bevel=.08)
    hb(O.WOOD(1), BD, (0, .95, .62), (.58, .05, .60), bevel=.04)
    hb(CREAM(), BD, (0, .62, .64), (.34, .20, .09), (.35, 0, 0), bevel=.08)
    QL = K.mesh("qlt", np.zeros((20 * 20, 3)), OK.grid(20, 20), MUST(), BD)
    qx, qy = np.meshgrid(np.linspace(-1, 1, 20), np.linspace(-1, 1, 20))
    TB = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(0, .20), (.40, .20), (.52, .30), (.60, .66), (.66, .68), (.64, .70), (.57, .68), (.0, .62)], IVOR(), TB, n=80, sy=.72)
    for q in (-1, 1):
        for w in (-1, 1):
            ball(BRAS(), TB, (q * .34, w * .22, .13), (.055, .055, .12))
    WT = K.mesh("wtb", np.zeros((50 * 12, 3)), OK.grid(50, 12), K.pbr("w_wtb", (.10, .26, .12), .2, emit=(.50, 1., .34), es=.75, coat=.5), TB)
    wa, wf = np.meshgrid(np.linspace(0, 2 * PI, 50), np.linspace(0, 1, 12))
    DK = K.empty("dck", (0, 0, 0), TB)
    ball(MUST(), DK, (0, 0, .06), (.11, .075, .070))
    ball(MUST(), DK, (-.07, 0, .16), .055)
    ball(S0.TOM(), DK, (-.13, 0, .15), (.030, .028, .012))
    for q in (-1, 1):
        ball(INK(), DK, (-.10, q * .036, .175), .010)
    b = insp(cap=False, bag=False)
    K.tube("slp", [(0, .02, .20), (.0, .02, .38), (.12, .0, .52), (.30, -.04, .50), (.42, -.05, .36)], .20, S0.TOM(), bpy.data.objects["b_head"], [1.35, 1.1, .7, .4, .15])
    li = K.light("POINT", (.9, 4.1, 1.1), 0, (.72, 1., .45), .35)
    keylight(.80, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .36))
        x = lerp(3.4, .95, k)
        TB.location = (x, 4.35, 0)
        sl_ = .05 * math.sin(6 * t) * (1 - .7 * seg(u, .4, .6))
        A.put(WT, np.stack([.60 * wf * np.cos(wa), .43 * wf * np.sin(wa), .655 + sl_ * wf * np.cos(wa) + .01 * np.sin(9 * wf - 5 * t)], -1).reshape(-1, 3))
        DK.location, DK.rotation_euler = (.25 * math.sin(.9 * t), .12 * math.cos(1.1 * t), .655 + .015 * math.sin(4 * t)), (0, .10 * math.sin(4 * t), .4 * math.sin(.7 * t))
        li.location, li.data.energy = (x, 3.9, 1.25), 22 * k + 2
        cs.default_value = .03 * k
        A.put(CE, np.stack([a, 2.5 + 5.1 * f, np.full_like(a, 3.25)], -1).reshape(-1, 3))
        for i, o in enumerate(CA):
            A.pts(o, [(-4 + 8 * q, 5.6 + .28 * i + .16 * math.sin(5 * q * PI + 1.4 * t + 1.9 * i), (3.18 if 5.6 + .28 * i < 7.3 else 3.0)) if k > .5 else (0, 0, -9 - q) for q in np.linspace(0, 1, 40)])
        ly = ease(seg(u, .46, .62))
        yy = .5 + .5 * math.sin(1.7 * t)
        A.put(QL, np.stack([.56 * qx, -.32 + .56 * qy, .60 + .20 * ly * np.exp(-(qx / .5) ** 2) * (1 + .06 * yy) - .22 * np.abs(qx) ** 7 + .02 * np.sin(6 * qy + 4 * qx)], -1).reshape(-1, 3))
        if ly < .5:
            bu(T, t, lt, b, x - .85, 4.05, .55 * k, look=(.6, -.2), wide=1.2, brow=.9, tilt=.10 * math.sin(6 * t) * (1 - k), arms=(1.9, 2.15), blink=lt - 1.5)
        else:
            bu(T, t, lt, b, -.62, 4.35, 0, look=(.35, .4), wide=.9 - .5 * seg(u, .85, 1), brow=.9, arms=(1.3, 1.3), blink=9)
            b.rotation_euler = (-1.18, 0, 0)
            b.location = (-.62, 4.30, .52)
        dolly(u, (.75, -.35, 1.85), (-.25, -.05, 1.65), (.35, 4.8, .95), (.05, 5, 1.02), 24, (.05, -.05))
        return {}
    return anim


def s_nofire(S, T):
    """Three old lamps queue up at the shore: a candle with a hot head, a coughing oil lamp, a bulb on a lead like a dog; Ziad shows each the sea; the candle blows itself out in awe, the oil lamp swallows its smoke, the bulb pulls its own plug."""
    P.air("nite48", 1.0)
    stars(480, 127)
    ground((.20, .155, .075), (.17, .13, .065), amp=.05, seed=16)
    Se = Milk(y=(6.4, 60), amp=.5, k=.42, z=-.03)
    CD = K.empty("cnd", (.15, 4.35, 0))
    V.lathe("cnd", [(0, .05), (.17, .05), (.17, .80), (.14, .84), (.0, .80)], IVOR(), CD, n=50)
    V.lathe("cnd", [(0, 0), (.27, .01), (.31, .07), (.28, .07), (.0, .04)], BRAS(), CD, n=50)
    for i in range(5):
        ball(IVOR(), CD, (.165 * math.cos(1.3 * i + .4), .165 * math.sin(1.3 * i + .4), .70 - .08 * (i % 3)), (.028, .028, .09))
    FL = ball(glow("w_can", (1, .70, .28), 2.4), CD, (0, 0, .96), (.055, .055, .13))
    e1 = Eyes(CD, (0, -.165, .52), .62)
    l1 = K.light("POINT", (.15, 4.0, 1.05), 12, (1, .72, .36), .05)
    OL = K.empty("oil", (.85, 4.45, 0))
    V.lathe("oil", [(0, 0), (.22, 0), (.25, .06), (.10, .14), (.24, .30), (.24, .42), (.10, .50), (0, .50)], S0.TOM(), OL, n=50)
    V.lathe("oil", [(.10, .50), (.17, .66), (.13, .82), (.075, .98)], K.pbr("w_ogl", (.74, .66, .42), .06, alpha=.22, coat=.7), OL, n=50)
    F2 = ball(glow("w_can", (1, .70, .28), 2.4), OL, (0, 0, .62), (.035, .035, .08))
    e2 = Eyes(OL, (0, -.225, .36), .60)
    SM = [ball(K.pbr("w_smk", (.30, .27, .18), 1., alpha=.35), None, (0, 0, -9), .1) for _ in range(9)]
    BU = K.empty("bul", (1.62, 4.35, 0))
    gb = K.pbr("w_blb", (.80, .62, .26), .2, alpha=.85, coat=.6, emit=(1, .74, .30), es=1.0)
    ball(gb, BU, (0, 0, .66), (.24, .24, .26))
    cyl(BRAS(), BU, (0, 0, .36), .115, .20)
    for i in range(3):
        ring(INK(), BU, (0, 0, .30 + .06 * i), .117, .010, (0, 0, 0))
    ge = gb.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    e3 = Eyes(BU, (0, -.225, .68), .62)
    LEG = [K.tube("leg", [(q * .06, 0, .28), (q * .09, -.02, .12), (q * .09, -.07, .0)], .018, INK(), BU) for q in (-1, 1)]
    CO_ = K.tube("crd", [(0, 0, 0)] * 30, .016, INK(), None)
    PLG = K.empty("plg", (0, 0, 0))
    hb(INK(), PLG, (0, 0, 0), (.06, .04, .05), bevel=.015)
    for q in (-1, 1):
        hb(BRAS(), PLG, (q * .025, 0, .08), (.007, .006, .035), bevel=0)
    SO = K.empty("soc", (2.35, 4.75, .30))
    hb(IVOR(), SO, (0, 0, 0), (.13, .04, .13), bevel=.03)
    cyl(O.WOOD(0), SO, (0, .06, -.05), .05, .7)
    z = Y0.ziad((-.85, 4.05, 0))
    ll = K.light("AREA", (.3, 3.0, .1), 20, (.75, 1., .50), 3.2, tgt=(0, 4.3, 1.0))
    keylight(.95, (0, 2.8, 1.3))
    assert LEG
    q3 = [T.w(6, min(k, len(T.lines[6]["words"]) - 1)) for k in (2, 4, 6)]          # fire, smoke, wire

    def anim(t, lt, u):
        Se.put(t)
        a1, a2, a3 = (min(1, max(0, (t - q - .25) / .30)) for q in q3)
        f1 = (1 + .10 * math.sin(17 * t)) * (1 - a1)
        FL.scale = (.055 * max(.01, 1 - a1), .055 * max(.01, 1 - a1), .13 * max(.01, f1))
        l1.data.energy = 12 * f1
        e1.put((-.4, .3), 1.0 + .5 * a1, blink=lt - .8, brow=.4 + .8 * a1)
        CD.scale = (1 + .05 * math.sin(PI * a1), 1, 1 - .08 * math.sin(PI * a1))
        F2.scale = (.035 * max(.01, 1 - a2), .035 * max(.01, 1 - a2), .08 * max(.01, 1 - a2))
        cg = .04 * abs(math.sin(9 * t)) * (1 - a2)
        OL.scale = (1 + .10 * math.sin(PI * a2), 1, 1 + cg)
        e2.put((-.4, .3), lerp(.7, 1.4, a2) - 4 * cg, blink=lt - 1.7, brow=lerp(-.6, 1.0, a2))
        for i, o in enumerate(SM):
            e = (.7 * t + i / 9) % 1
            o.location, o.scale = (.85 + .12 * math.sin(5 * e + i), 4.45, 1.0 + 1.3 * e) if a2 < .5 else (0, 0, -9), (.04 + .13 * e,) * 3
        ge.default_value = 1.0 * (1 - a3) + .03
        BU.location.z = .05 * abs(math.sin(5 * t))
        e3.put((-.4, .3) if a3 < .5 else (.6, -.3), 1.0 + .5 * a3, blink=lt - 2.4, brow=.4 + .6 * a3)
        PLG.location = Vector((2.35, 4.66, .30)).lerp(Vector((1.95, 4.2, .42)), ease(a3))
        PLG.rotation_euler = (-PI / 2 + 1.2 * a3, .8 * a3, 0)
        p0, p1 = Vector((1.62, 4.45, .30 + BU.location.z)), Vector(PLG.location)
        A.pts(CO_, [tuple(p0.lerp(p1, q) + Vector((0, 0, -.24 * math.sin(PI * q)))) for q in np.linspace(0, 1, 30)])
        ll.data.energy = 20 + 14 * (a1 + a2 + a3)
        k = ease(seg(u, .08, .22))
        zi(T, t, z, (lerp(.32, .58, k), lerp(-.26, .02, k), lerp(1.0, 1.24 + .04 * math.sin(3 * t), k), .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.02, brows=.8, blink=lt - 3.1)
        dolly(u, (-.45, -.25, 1.15), (.45, .05, 1.05), (.15, 4.6, .92), (.45, 4.6, .80), 25, (-.05, .05))
        return {}
    return anim


def s_nobill(S, T):
    """Burghi with the bill book in the claw: his whole life is in it; the book closes by itself and shivers; the thousand bills of the office behind him turn into paper boats; he asks very quietly, his cap in his hands."""
    P.air("nite48", .95)
    stars(420, 128)
    Se = Milk(amp=.55, k=.42)
    hb(O.WOOD(1), None, (0, 3.7, .06), (1.7, .85, .06), bevel=.02)
    for x in (-1.5, 1.5):
        for y in (3.0, 4.4):
            cyl(O.WOOD(0), None, (x, y, -.1), .06, 1.0)
    b = insp(cap=False)
    CP = K.empty("cp2", (0, 0, 0))
    V.lathe("cp2", [(.225, 0), (.232, .075), (.262, .135), (.250, .165), (.12, .195), (0, .198)], PETR(), CP, n=70)
    ring(MUST(), CP, (0, 0, .045), .231, .013)
    BO = []
    r = random.Random(4)
    for i in range(22):
        E = K.empty("ppb", (0, 0, 0))
        K.mesh("ppb", [(-.34, 0, .20), (.34, 0, .20), (0, -.13, .12), (0, .13, .12), (-.16, 0, 0), (.16, 0, 0), (0, 0, .40)], [(0, 2, 5, 4), (2, 1, 5), (0, 4, 5, 3), (3, 5, 1), (0, 2, 6), (2, 1, 6), (1, 3, 6), (3, 0, 6)], (IVOR(), IVOR(), MUST())[i % 3], E)
        for j in range(3):
            hb(INK(), E, (-.02 + .02 * j, -.085 + .02 * j, .20 + .045 * j), (.10 - .025 * j, .003, .006), (.55, 0, 0), bevel=0)
        BO.append((E, r.uniform(-3.8, 3.8), 5.2 + 6 * r.random() ** 1.3, r.random() * 6))
    ll = K.light("AREA", (.4, 2.3, -.1), 50, (.75, 1., .50), 3., tgt=(0, 3.8, 1.3))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        for i, (E, x, y, p) in enumerate(BO):
            on = ease(seg(u, .02 + .02 * i, .14 + .02 * i))
            xx = x + .35 * math.sin(.4 * t + p)
            E.location = (xx, y, Se.at(xx, y) + .02 + 1.3 * (1 - on))
            E.rotation_euler = (.08 * math.sin(1.7 * t + p) + 2 * (1 - on), .08 * math.sin(1.4 * t + p), .5 * math.sin(.5 * t + p))
            E.scale = (max(.001, 1.15 * on),) * 3
        k = seg(u, .0, .2)
        bu(T, t, lt, b, .0, 3.65, .20 * math.sin(1.2 * t), z=.12, look=(.15, .35), wide=1.5, brow=1.3, tilt=.16 * math.sin(1.6 * t) * k, nod=-.03, arms=(1.95, 1.95), blink=lt - 1.0)
        CP.location, CP.rotation_euler = (.0, 3.18, .90 + .01 * math.sin(3 * t)), (.55, .06 * math.sin(4 * t), 0)
        dolly(u, (.45, -.35, 1.35), (-.05, .65, 1.32), (.0, 4.0, 1.05), (.0, 3.9, 1.12), lerp(24, 29, u), (.05, -.03))
        return {}
    return anim


def s_free(S, T):
    """Ziad gives him a push: arms wide: free of charge; Burghi throws the bills over his shoulder, both slide on their bellies on the shining sea like penguins, leave two dark ribbons that close again; from high above: two dots writing a loop."""
    P.air("nite48", 1.05)
    stars(520, 129)
    Se = Milk(amp=.40, k=.42)
    b = insp(cap=True, bag=False)
    z = Y0.ziad()
    TR = [[ball(K.pbr("w_drk", (.010, .040, .034), .15, coat=.6), None, (0, 0, -9), .1) for _ in range(46)] for _ in (0, 1)]
    SP = [(ball(LUM(1.8), None, (0, 0, -9), .03), i) for i in range(60)]
    PA = [(hb(IVOR(), None, (0, 0, -9), (.09, .003, .12), bevel=0), i) for i in range(18)]
    ll = K.light("AREA", (.2, 2.0, -.1), 60, (.75, 1., .50), 3.4, tgt=(0, 5, 1.0))
    keylight(1.05, (0, 2.8, 1.6))
    assert ll

    def way(k, u):
        g = 2.1 * PI * u + (.0 if k else PI)
        return Vector((.15 + 1.75 * math.sin(g), 6.0 + 1.15 * math.sin(2 * g) * .8 + (.25 if k else -.25), 0))

    def anim(t, lt, u):
        Se.put(t)
        v = .10 + .90 * u
        p, p2 = way(1, v), way(1, v + .01)
        hd = math.atan2(p2.x - p.x, -(p2.y - p.y))
        z0 = Se.at(p.x, p.y)
        zi(T, t, z, (.62, -.16, 1.30, .3, .5), (-.62, -.16, 1.30, -.3, .5), 1, pitch=-.45, brows=1.1, blink=lt - 1.4)
        z.rotation_euler = (1.42, 0, hd)
        z.location = (p.x - .85 * math.sin(hd), p.y + .85 * math.cos(hd), z0 + .16 + .03 * math.sin(6 * t))
        q, q2 = way(0, v), way(0, v + .01)
        hb_ = math.atan2(q2.x - q.x, -(q2.y - q.y))
        z1 = Se.at(q.x, q.y)
        bu(T, t, lt, b, q.x, q.y, hb_, look=(0, .7), wide=1.4, brow=1.1, nod=-.55, arms=(2.6 + .2 * math.sin(9 * t), 2.6 - .2 * math.sin(9 * t)), blink=lt - 2.)
        b.rotation_euler = (1.35, 0, hb_)
        b.location = (q.x - .75 * math.sin(hb_), q.y + .75 * math.cos(hb_), z1 + .30 + .03 * math.sin(7 * t))
        for k in (0, 1):
            for i, o in enumerate(TR[k]):
                w = way(1 - k, v - .006 * i - .03)
                f = 1 - i / 46
                o.location = (w.x, w.y, Se.at(w.x, w.y) - .012)
                o.scale = (.20 * f ** .7 + .001, .17 * f ** .7 + .001, .030 * f + .001)
        for o, i in SP:
            k = i % 2
            e = (2.2 * t + i / 60) % 1
            w = way(k, v - .015)
            g = 2.4 * i
            o.location = (w.x + .55 * e * math.cos(g), w.y + .45 * e * math.sin(g), .08 + 1.4 * e * (1 - e) * (.4 + .6 * ((i * 7) % 5) / 5))
            o.scale = (.026 * (1 - e) + .001,) * 3
        for o, i in PA:
            e = u * 1.3 - .02 * i
            w = way(0, .10 + .02 * i)
            o.location = (w.x + .3 * math.sin(3 * i + 3 * e), w.y + .2, .8 + 1.6 * e * (1.4 - e) + .02 * i) if 0 < e < 1.3 else (0, 0, -9)
            o.rotation_euler = (3 * t + i, 2 * t, i)
        k = ease(seg(u, .10, .90))
        dolly(k, (.25, .55, 1.25), (-.55, .35, 4.9), (.15, 5.6, .55), (.15, 6.0, .0), lerp(26, 23, k), (-.05, .09))
        return {}
    return anim
