"""FILM 53, scene 15: one star

Lines: 0 B I will write in the report: the kitchen was a vulture's belly! | 1 Z and write before it: perhaps! for we do not lie! | 2 B and how many stars do we give this restaurant? | 3 Z one star... because the delivery was fast! | 4 B and you... what do you want the sky to rain? | 5 Z come on! write to us... and follow us! | 6 B Ziad! a new parcel has come... and it is moving! | 7 Z a duck's bill... and a beaver's tail?! who sewed this animal?! | 8 B I see no threads, Ziad... it is looking at me!"""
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
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, phone, rig, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import skymeat as M3
    from skymeat import BONEW, FAT, HEADR, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_report)), dict(t0=w(1) - .3, f=live(s_word)), dict(t0=w(2) - .3, f=live(s_bagstars)), dict(t0=w(3) - .3, f=live(s_onestar)),
            dict(t0=w(4) - .3, f=live(s_wishes)), dict(t0=w(5) - .3, f=live(s_parade)), dict(t0=w(6) - .3, f=live(s_hopper)), dict(t0=w(7) - .3, f=live(s_twoends)),
            dict(t0=w(8) - .3, f=live(s_seams))]


class Plat:
    """The animal of the next film, .95 long, nose to -y: put(t, loc, rot, s, look, wide, blink, brow, tail, bob, open)."""

    def __init__(self, par=None):
        E = self.E = K.empty("plp", (0, 0, 0), par)
        fur = K.pbr("g_plf", (.20, .105, .040), .92, bump=1.4, bscale=46, col2=(.29, .16, .060), cscale=4)
        be = K.pbr("g_plb", (.56, .39, .17), .92, bump=1.2, bscale=46)
        bl = K.pbr("g_pbl", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
        ft = K.pbr("g_pft", (.42, .23, .070), .6, bump=.4, bscale=20)
        ball(fur, E, (0, .05, .17), (.205, .32, .155))
        ball(fur, E, (0, .26, .16), (.165, .17, .125))
        ball(be, E, (0, .02, .125), (.170, .27, .125))
        T_ = self.T = K.empty("plt", (0, .38, .15), E)
        ball(fur, T_, (0, .19, 0), (.135, .23, .042))
        for i in range(3):
            for q in (-1, 1):
                o = hb(bl, T_, (q * .035, .12 + .085 * i, .040 - .004 * i), (.050, .006, .003), (0, 0, q * .6), bevel=.001)
        H = self.H = K.empty("plh", (0, -.24, .215), E)
        ball(fur, H, (0, -.02, .015), (.135, .155, .115))
        ball(bl, H, (0, -.165, -.010), (.105, .060, .050))
        self.U = ball(bl, H, (0, -.255, -.012), (.115, .125, .024))
        self.J = K.empty("plj", (0, -.15, -.040), H)
        ball(bl, self.J, (0, -.09, 0), (.095, .115, .018))
        for q in (-1, 1):
            ball(INK(), H, (q * .030, -.335, .012), (.009, .009, .005))
        self.ey = Eyes(H, (0, -.105, .105), .62, .115)
        self.F = []
        for x, y in ((-1, -.13), (1, -.13), (-1, .22), (1, .22)):
            e = K.empty("plw", (x * .185, y, .05), E)
            K.mesh("plw", [(0, .02, 0), (x * .05, -.10, -.030), (x * .10, -.115, -.030), (x * .15, -.10, -.030), (x * .175, -.055, -.030), (x * .165, -.005, -.030), (x * .06, .035, 0)], [tuple(range(7))], ft, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .016
            for a, b in ((.05, -.10), (.10, -.115), (.15, -.10), (.175, -.055)):
                ball(bl, e, (x * a, b, -.030), (.010, .018, .008))
            self.F.append((x, y, e))

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=.2, tail=.3, bob=0., open=0., yaw=0., nod=0., pitch=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (pitch, 0, rot), (s,) * 3
        self.T.rotation_euler = (tail * math.sin(7 * t) + .12, 0, .1 * math.sin(3 * t))
        self.H.rotation_euler = (nod + .04 * math.sin(2.2 * t), 0, yaw)
        self.H.location.z = .215 + bob
        self.J.rotation_euler = (.55 * open, 0, 0)
        self.ey.put(look, wide, blink, brow)
        for x, y, e in self.F:
            e.rotation_euler = (0, 0, .10 * math.sin(3 * t + 3 * y))


def _box(par=None):
    """A parcel of cloth paper with string, holes and a red seal, .9 x .62 x .60, lid free. Returns (E, lid)."""
    E = K.empty("pbx", (0, 0, 0), par)
    pa = K.pbr("g_pkp", (.50, .31, .12), .88, bump=.5, bscale=16)
    hb(pa, E, (0, 0, .28), (.44, .30, .28), bevel=.02)
    hb(IVOR(), E, (0, 0, .28), (.022, .305, .285), bevel=.004)
    for i in range(3):
        cyl(INK(), E, (.18 + .09 * i, -.301, .40), .026, .006, (PI / 2, 0, 0), n=24)
        cyl(INK(), E, (-.18 - .09 * i, -.301, .40), .026, .006, (PI / 2, 0, 0), n=24)
    LI = K.empty("pbl", (0, 0, .56), E)
    hb(pa, LI, (0, 0, .03), (.46, .32, .035), bevel=.012)
    hb(IVOR(), LI, (0, 0, .035), (.024, .325, .036), bevel=.004)
    for q in (-1, 1):
        ring(IVOR(), LI, (q * .09, 0, .11), .075, .016, (PI / 2, 0, 0))
    ball(RED(), LI, (0, -.02, .085), (.055, .055, .022))
    return E, LI


def s_report(S, T):
    """A sheet as big as a sail lies on the floor of the archive; Burghi rides over it with a pen as long as an oar, his wheel draws the lines; the last line runs into a drawing by itself: a vulture with a cook's hat; the cat leaves a paw print as a seal."""
    P.air("labo53", 1.6)
    room(0, 9.6)
    X, Y_ = .10, 5.9
    hb(L0.PAPR(), None, (X, Y_, .020), (2.25, 1.75, .012), bevel=.004)
    LN = []
    r = random.Random(2)
    for i in range(5):
        y = Y_ + 1.35 - .42 * i
        x = X - 1.85
        while x < X + 1.65 - .5 * (i == 4):
            w_ = r.uniform(.10, .26)
            LN.append((hb(INK(), None, (x + w_, y, .035), (w_ * .86, .042, .004), bevel=.002), x, w_, i))
            x += 2 * w_ + .07
    pts = [(.18, 0), (.02, .16), (-.30, .10), (-.55, .34), (-.34, .34), (-.10, .28), (.06, .32), (.06, .46), (-.02, .56), (.02, .66), (.16, .68), (.24, .60), (.22, .52), (.36, .50), (.36, .42), (.24, .44), (.18, .32), (.30, .26), (.56, .34), (.36, .12), (.18, 0)]
    DW = K.tube("drw", [(X + 1.25 + .85 * a, 4.42 + .85 * b, .036) for a, b in pts], .016, RED(), None)
    b = burghi()
    PE = K.empty("pen", (0, 0, 0))
    cyl(PETR(), PE, (0, 0, .95), .055, 1.4)
    V.lathe("nib", [(0, 0), (.02, .05), (.06, .22), (.055, .26), (0, .27)], GOLDF(), PE, n=40)
    ring(GOLDF(), PE, (0, 0, .30), .057, .012)
    CT = Cat()
    PW = []
    for (x, y, r_) in ((0, 0, .10), (-.11, .10, .040), (-.04, .15, .042), (.05, .15, .042), (.12, .09, .040)):
        PW.append(ball(K.pbr("g_paw", (.42, .050, .020), .6), None, (X - 1.55 + x, 4.52 + y, .034), (r_, r_, .006)))
    keylight(1.4, (0, 1.5, 2.2))

    def anim(t, lt, u):
        n = len(LN)
        k = seg(u, .02, .72) * n
        i0 = min(n - 1, int(k))
        for j, (o, x, w_, i) in enumerate(LN):
            q = min(1, max(0, k - j))
            o.scale.x = max(1e-4, w_ * .86 * q)
            o.location.x = x + w_ * .14 + w_ * .86 * q
        _, x, w_, i = LN[i0]
        tip = Vector((x + 2 * w_ * (k - i0), Y_ + 1.35 - .42 * i, .04))
        dq = seg(u, .72, .92)
        m = len(pts)
        g = dq * (m - 1)
        A.pts(DW, [(X + 1.25 + .85 * a, 4.42 + .85 * b_, .036 if j <= g else -.05) for j, (a, b_) in enumerate(pts)])
        if dq > 0:
            j = min(m - 2, int(g))
            c = Vector(pts[j]).lerp(Vector(pts[j + 1]), g - j)
            tip = Vector((X + 1.25 + .85 * c.x, 4.42 + .85 * c.y, .04))
        PE.location = tip
        PE.rotation_euler = (-.30, .42 + .05 * math.sin(16 * t), 0)
        bu(T, t, lt, b, tip.x + .62, tip.y + .55, -.35 + .10 * math.sin(6 * t), z=.03, look=(-.6, -.6) if u < .92 else (0, .1), wide=.8 + .5 * (u > .72), brow=.2 + .7 * (u > .72), tilt=.08 * math.sin(7 * t), arms=(1.5, 2.0 + .15 * math.sin(16 * t)), blink=lt - 1.5)
        s_ = seg(u, .50, .60)
        CT.put(t, (X - 1.55 - .75 * ease(seg(u, .66, .80)), 4.62, .03 + .30 * math.sin(PI * s_)), .3, 1.0, (.7, .2), .8, lt - 2.6, .3, 0, 0, 0, 0)
        for o in PW:
            o.location.z = .034 if u > .64 else -.05
        dolly(ease(u), (-.65, .35, 2.75), (.35, .75, 2.35), (.05, 6, .72), (.25, 6, .62), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_word(S, T):
    """A crane hook brings one word as big as a sofa: «ربما»; Ziad guides it with two fingers, sets it down before the vulture model on the desk; at once the scales in the middle come level; Burghi polishes the word; the cat sleeps in the bowl of the last letter."""
    P.air("labo53", 1.6)
    room(4, 8.4)
    W_ = K.empty("wrd", (0, 0, 0))
    V.digits("ربما", MUST(), 1.05, .16, .02, W_, (0, 0, .28))
    CHN = [K.tube("chn", [(q * .55, 0, 4.0), (q * .55, 0, .85)], .012, IRON(), W_) for q in (-1, 1)]
    hb(IRON(), W_, (0, 0, 1.18), (.62, .04, .035), bevel=.01)
    # scales
    hb(O.WOOD(1), None, (0, 6.6, .10), (.60, .30, .10), bevel=.02)
    cyl(BRAS(), None, (0, 6.6, 1.15), .035, 2.0)
    BM = K.empty("bem", (0, 6.6, 2.15))
    hb(BRAS(), BM, (0, 0, 0), (1.30, .03, .035), bevel=.01)
    ball(BRAS(), BM, (0, 0, 0), .08)
    PN = []
    for q in (-1, 1):
        e = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.36, .02), (.42, .09), (.40, .09), (.34, .035), (0, .02)], BRAS(), e, n=60)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("pnl", [(.40 * math.cos(a), .40 * math.sin(a), .08), (0, 0, .95)], .006, IRON(), e)
        PN.append((q, e))
    w1 = Waiter(PN[0][1], True, False)
    WT = [cyl(IRON(), PN[1][1], (0, 0, .13), .17, .20, n=40, bevel=.02), cyl(IRON(), PN[1][1], (0, 0, .26), .06, .06, n=30)]
    z, b = ziad(), burghi()
    CT = Cat()
    keylight(1.4, (0, 1.6, 2.1))

    def anim(t, lt, u):
        d = ease(seg(u, .06, .42))
        sw = (1 - d) * .10 * math.sin(3 * t)
        W_.location = (.05 + .8 * (1 - d), 4.95, lerp(2.7, .02, d) + .10 * math.sin(PI * seg(u, .42, .50)))
        W_.rotation_euler = (0, sw, .12 * (1 - d))
        ti = .22 * (1 - ease(seg(u, .42, .52))) + .05 * math.sin(9 * t) * math.exp(-6 * max(0, u - .46)) * (u > .42)
        BM.rotation_euler = (0, -ti, 0)
        for q, e in PN:
            e.location = (q * 1.28 * math.cos(ti), 6.6, 2.15 + q * 1.28 * math.sin(ti) - .97)
        w1.put(t, (0, .02, .02), .15, .62, (.4, -.3), .9 + .4 * (u > .42), lt - 2.2, .6, 0, 0, .1 * math.sin(2 * t), 0, 0)
        z.location = (1.72, 5.35, .02)
        h = Vector((W_.location.x + .62, 4.95, W_.location.z + .62)) - Vector(z.location)
        rl = ease(seg(u, .46, .56))
        hh = Vector((max(-.60, h.x), max(-.46, h.y), min(1.62, max(.95, h.z)))).lerp(Vector((-.20, -.42, 1.34)), rl)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (hh.x, hh.y, hh.z, -.4, .1), 1, yaw=-.45 + .40 * rl, pitch=.04, brows=.5 + .3 * rl, blink=lt - 1.9)
        k = ease(seg(u, .56, .68))
        bu(T, t, lt, b, lerp(-1.95, -1.25, k), 4.85, .6, z=.02, look=(.6, .5 - .6 * k), wide=1.1, brow=.8, tilt=.04 * math.sin(6 * t), arms=(1.45 + .22 * math.sin(12 * t) * (k > .9), 1.4), blink=lt - 2.5)
        c = ease(seg(u, .70, .80))
        CT.put(t, (lerp(1.9, .42, c), lerp(4.5, 4.72, c), .03 + .4 * math.sin(PI * c)), .2, .62, (0, 0), .7 - .6 * (u > .86), .05 if u > .86 else 1., .2, 0, 0, 0, 0)
        dolly(ease(u), (.45, .25, 1.75), (-.35, .65, 1.45), (.05, 6, 1.32), (.02, 6, 1.05), lerp(20, 23, u), (-.04, .04))
        return {}
    return anim


def s_bagstars(S, T):
    """Night over the yard; Burghi pulls a sack of brass stars on a sledge and hangs them on the washing line, five, six, seven, a proud face; the line sags, bends, and shoots him over the roof like a bow."""
    P.air("dusk53", 1.5)
    yard(152, (4.6, 14), -.3, ((-5.6, 13.5, 1.5, 1),), ((-9, .8, 12),))
    for x in (-1.9, 2.0):
        cyl(O.WOOD(2), None, (x, 6.4, 1.15), .05, 2.3)
        hb(O.WOOD(2), None, (x, 6.4, 2.28), (.05, .30, .04), bevel=.01)
    LN = K.tube("wln", [(0, 0, .1 * i) for i in range(25)], .014, IVOR(), None)
    ST = [Star() for _ in range(8)]
    SK = K.empty("sak", (0, 0, 0))
    ball(K.pbr("g_sck", (.46, .32, .14), .95, bump=1., bscale=30), SK, (0, 0, .34), (.36, .32, .34))
    ring(K.pbr("g_sck", (.46, .32, .14), .95), SK, (0, 0, .66), .17, .05)
    ES = [Star(SK) for _ in range(4)]
    for i, s in enumerate(ES):
        s.put((.10 * (i - 1.5), .02 * i, .74 + .05 * (i % 2)), (.2, .4 * (i - 1.5), .3 * i), .55)
    b = burghi()
    CT = Cat()
    keylight(1.35, (0, 1.5, 2.0))

    def anim(t, lt, u):
        n_ = 7
        k = seg(u, .06, .64) * n_
        dn = min(n_, int(k + .35))
        sg = .10 + .055 * dn + .02 * math.sin(6 * t)
        sh = seg(u, .74, .80)
        if sh > 0:
            sg = lerp(.95, -.45, ease(sh)) if sh < 1 else -.20 * math.cos(22 * t) * math.exp(-10 * (u - .80))
        elif u > .64:
            sg = lerp(sg, .95, ease(seg(u, .64, .74)))

        def ln(x):
            v = (x + 1.9) / 3.9
            return Vector((x, 6.4 - .05, 2.26 - sg * 4 * v * (1 - v)))
        A.pts(LN, [ln(-1.9 + 3.9 * i / 24) for i in range(25)])
        fl = seg(u, .77, 1.02)
        for i, s in enumerate(ST[:n_]):
            x = -1.45 + .47 * i
            if i < dn:
                p = ln(x) + Vector((0, -.05, -.20))
                if fl > 0:
                    p = p + Vector(((x - .1) * 1.4 * fl, -.8 * fl, 2.6 * fl + .4 * math.sin(i) * fl))
                s.put(p, (0, .12 * math.sin(4 * t + i) + 7 * fl, 0), .78)
            else:
                s.put((0, 0, -30))
        i0 = min(n_ - 1, int(k))
        x = -1.45 + .47 * min(n_ - 1, k)
        pk = math.sin(PI * (k % 1)) if k < n_ else 0
        SK.location = (min(1.3, x) + .72, 5.55, .02)
        if u < .64:
            p, ar, tl = Vector((x, 5.75, .02 + .22 * pk)), (1.5 + 1.1 * pk, 1.5 + 1.1 * pk), .06 * math.sin(5 * t)
        elif fl <= 0:
            q = ease(seg(u, .64, .70))
            p, ar, tl = Vector((lerp(1.35, .05, q), lerp(5.75, 6.32, q), lerp(.02, 2.02 - sg + .2, q))), (2.3, 2.3), .1 * math.sin(9 * t)
        else:
            p, ar, tl = Vector((.05 - .4 * fl, 6.32 + 5 * fl, 1.3 + 7.0 * fl - 4.6 * fl * fl)), (2.9, 2.9), 6 * fl
        bu(T, t, lt, b, p.x, p.y, 0, z=p.z, look=(.1, .7) if u < .64 else (0, -.5), wide=1.0 + .5 * (u > .64), brow=.7 + .3 * (u > .64), tilt=tl, arms=ar, blink=lt - 1.6)
        CT.put(t, (-1.35, 4.95, .02), .2, 1.05, (.5, .8) if fl <= 0 else (.3, 1.), 1.0 + .4 * (fl > 0), lt - 2.4, .6, -.2, .6 * (fl > 0), 0, 0)
        dolly(ease(u), (.45, .35, 1.25), (-.35, .15, 1.45), (.15, 6, 1.42), (.05, 6, 1.72), lerp(21, 20, u), (.04, -.04))
        return {}
    return anim


def s_onestar(S, T):
    """The opening of a restaurant on a dead branch: a red carpet, two vulture waiters in a row, a third runs in with a tray, brakes, smokes from the feet; Ziad looks at a stop watch, nods, pins ONE star on his bow tie; he faints from joy into the arms of the others."""
    P.air("dusk53", 1.6)
    yard(153, None, 0, ((-5.2, 13.0, 1.5, 2), (5.6, 13.5, 1.6, 1)), ((-9, 9, 12),))
    hb(RED(), None, (0, 5.6, .06), (2.6, .55, .02), bevel=.004)
    for x in (-2.0, 2.0):
        cyl(BRAS(), None, (x, 6.6, 1.15), .05, 2.2)
        ball(BRAS(), None, (x, 6.6, 2.30), .09)
    n, m = 40, 8
    a, v = np.meshgrid(np.linspace(-2.0, 2.0, n), np.linspace(0, 1, m))
    K.mesh("awn", np.stack([a, 6.75 - .95 * v, 2.45 - .32 * v - .06 * np.abs(np.sin(PI * 1.5 * a)) * (v > .95)], -1).reshape(-1, 3), OK.grid(n, m), PETR(), None).modifiers.new("s", "SOLIDIFY").thickness = .02
    WS = [Waiter() for _ in range(3)]
    TR = K.empty("try", (0, 0, 0))
    V.lathe("try", [(0, 0), (.24, 0), (.26, .025), (.24, .02), (0, .012)], STEEL(), TR, n=60)
    V.lathe("clo", [(.20, .02), (.19, .12), (.10, .20), (.02, .225), (.025, .25), (0, .26)], STEEL(), TR, n=60)
    s1 = Star()
    z = ziad()
    WA = K.empty("wch", (0, 0, 0))
    cyl(BRAS(), WA, (0, 0, 0), .095, .035, (PI / 2, 0, 0), n=50)
    cyl(IVOR(), WA, (0, -.019, 0), .080, .004, (PI / 2, 0, 0), n=50)
    HN = hb(INK(), WA, (0, -.024, 0), (.006, .002, .055), bevel=0)
    PF = Puff(12, (.62, .52, .34), .55, 2)
    SP = [ball(glow("g_glt", (1, .95, .75), 1.2), None, (0, 0, -30), .012) for _ in range(12)]
    keylight(1.35, (0, 1.5, 2.0))

    def anim(t, lt, u):
        r_ = ease(seg(u, .04, .28))
        ft = ease(seg(u, .80, .92))
        x = lerp(-4.6, .25, r_)
        run = u < .26
        br = math.sin(PI * seg(u, .24, .36))
        W3 = WS[2]
        W3.put(t, (x - .28 * ft, 5.45, .08 + .06 * abs(math.sin(16 * t)) * run), .9 if run else .55 * (1 - ft), 1.05, (.6, .1) if u < .56 else (.3, -.7), 1.0 + .5 * (u > .56), lt - 3.6 if ft < .5 else .05, .8, .3 * (u > .62), .15 * run, 0, 0, -.25 * br - 1.0 * ft, 16 * t if run else None, wa=(.42, -.30, .72) if u < .80 else None)
        for i in range(2):
            WS[i].put(t, (-1.05 - .55 * i, 5.95 + .15 * i, .08), .5 - .1 * i, 1.0, (.7, 0) if u < .8 else (.6, -.3), .8 + .4 * (u > .56), lt - 1.7 - i, .5 + .4 * (u > .8), .3 * (u > .8), 0, 0, .12 * math.sin(8 * t + i) * (.62 < u < .80), 0, None, wa=(.42, -.24, .66) if ft > .1 else None)
        rt = Matrix.Rotation(.9 if run else .55, 3, "Z")
        TR.location = Vector((x, 5.45, .08)) + 1.05 * (rt @ Vector((.42, -.32, .78))) if u < .80 else Vector((.62, 4.85, .10))
        TR.rotation_euler = (0, .5 * br, 0)
        z.location = (1.62, 5.75, .08)
        pn = ease(seg(u, .46, .58)) * (1 - ease(seg(u, .66, .74)))
        zp = Vector((.25, 5.45, .08)) + 1.05 * (Matrix.Rotation(.55, 3, "Z") @ Vector((0, -.19, .875)))
        t_ = zp - Vector(z.location)
        hd = Vector((-.30, -.40, 1.12)).lerp(Vector((max(-.72, t_.x + .12), max(-.52, t_.y), t_.z)), pn)
        zi(T, t, z, (.34, -.42, 1.30, -.3, .1) if u < .44 else (.30, -.19, .98, 1.05, .35), (hd.x, hd.y, hd.z, -.4, .1), 1, yaw=(.15 if u < .40 else -.55), pitch=.06, lean=.10 * pn, brows=.4 + .5 * (u > .5), blink=lt - 2.0)
        WA.location = (1.62 + .30, 5.75 - .50, 1.46) if u < .44 else (1.62 + .30, 5.55, .98)
        HN.rotation_euler = (0, 2.2 * min(lt, 1.2), 0)
        st = u > .58
        if st:
            q = Vector((0, -.215, .905))
            M_ = Matrix.Rotation(W3.E.rotation_euler.z, 3, "Z")
            p = Vector(W3.E.location) + 1.05 * (M_ @ (Matrix.Rotation(-1.0 * ft, 3, "Y") @ (q - Vector((0, 0, .42))) + Vector((0, 0, .42))))
            s1.put(p, (0, -1.0 * ft, W3.E.rotation_euler.z), .48)
        else:
            s1.put(Vector(z.location) + Vector((hd.x, hd.y - .04, hd.z + .10)), (0, .3, 0), .48)
        c = Vector(s1.E.location)
        for i, o in enumerate(SP):
            a_ = 2 * PI * i / 12
            q = seg(u, .58, .74)
            o.location = c + Vector((.42 * q * math.cos(a_), -.08, .42 * q * math.sin(a_))) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.022 * math.sin(PI * q) + 1e-4,) * 3
        PF.put(seg(u, .24, .50), (.1, 5.3, .15), .9)
        dolly(ease(u), (-.75, .35, 1.35), (.45, .85, 1.35), (-.10, 6, 1.22), (.15, 6, 1.12), lerp(21, 24, u), (.05, -.04))
        return {}
    return anim


def s_wishes(S, T):
    """Burghi looks straight at us and holds out his cook's hat like a net; out of the sky come wishes: balls, balloons with baskets, cakes, socks, umbrellas, an armchair on a parachute, a piano key by key; the hat fills, his wheel sinks into the grass."""
    P.air("noon53", 1.7)
    yard(154, (-4.4, 14), .3, ((5.4, 13.5, 1.5, 2),), ((-9, 9, 12),))
    b = burghi()
    r = random.Random(54)
    IT = []
    cols = (RED(), MUST(), PETR(), IVOR(), OLIV(), COPP())
    for i in range(38):
        e = K.empty("wis", (0, 0, 0))
        k = i % 7
        c, c2 = cols[i % 6], cols[(i + 2) % 6]
        if k == 0:
            ball(c, e, (0, 0, 0), .15)
            ring(c2, e, (0, 0, 0), .150, .012, (.6, .3, 0))
        elif k == 1:
            cyl(c, e, (0, 0, 0), .17, .10, n=50, bevel=.015)
            cyl(IVOR(), e, (0, 0, .06), .172, .03, n=50, bevel=.012)
            for j in range(5):
                ball(RED(), e, (.11 * math.cos(1.26 * j), .11 * math.sin(1.26 * j), .095), .028)
        elif k == 2:
            K.tube("sok", [(0, 0, .16), (0, 0, .02), (0, -.03, -.06), (0, -.15, -.08)], .052, c, e, [1, 1, 1.1, .9])
            cyl(c2, e, (0, 0, .16), .058, .05, n=30)
        elif k == 3:
            ball(c, e, (0, 0, .26), (.17, .17, .20))
            hb(O.WOOD(1), e, (0, 0, -.12), (.06, .06, .045), bevel=.01)
            for q in (-1, 1):
                K.tube("bls", [(q * .05, 0, -.08), (q * .10, 0, .12)], .005, INK(), e)
        elif k == 4:
            hb(c, e, (0, 0, 0), (.13, .13, .11), bevel=.012)
            hb(c2, e, (0, 0, 0), (.024, .134, .114), bevel=.004)
            hb(c2, e, (0, 0, 0), (.134, .024, .114), bevel=.004)
        elif k == 5:
            hb(c, e, (0, 0, 0), (.17, .13, .035), bevel=.01)
            hb(IVOR(), e, (.01, 0, 0), (.165, .132, .026), bevel=0)
        else:
            K.tube("bnn", [(-.16, 0, .07), (-.08, 0, -.01), (.02, 0, -.03), (.13, 0, .04)], .040, MUST(), e, [.4, 1, 1, .4])
        IT.append((e, r.uniform(-2.5, 2.5), r.uniform(4.6, 9.0), r.uniform(0, 1), r.uniform(.24, .36), r.uniform(-1, 1), k))
    # an armchair on a parachute
    AC = K.empty("arm", (0, 0, 0))
    hb(COPP(), AC, (0, 0, .22), (.30, .26, .12), bevel=.05)
    hb(COPP(), AC, (0, .22, .50), (.30, .08, .32), bevel=.05)
    for q in (-1, 1):
        hb(COPP(), AC, (q * .33, 0, .32), (.07, .27, .20), bevel=.04)
        K.tube("pcl", [(q * .33, 0, .50), (q * .62, 0, 1.45)], .007, IVOR(), AC)
        K.tube("pcl", [(q * .20, .2, .78), (q * .25, .1, 1.50)], .007, IVOR(), AC)
    V.lathe("pch", [(.74, 1.42), (.62, 1.72), (.36, 1.95), (0, 2.03)], MUST(), AC, n=60)
    CT = Cat(AC)
    NT = K.empty("net", (0, 0, 0))
    V.lathe("net", [(0, 0), (.22, 0), (.27, .16), (.36, .34), (.35, .34), (.25, .15), (.20, .02), (0, .02)], IVOR(), NT, n=60)
    FI = [ball(cols[i % 6], NT, (.18 * math.cos(2.4 * i) * (1 - .05 * i), .18 * math.sin(2.4 * i) * (1 - .05 * i), .12 + .035 * i), .095) for i in range(11)]
    keylight(1.45, (0, 1.4, 1.8))

    def anim(t, lt, u):
        for i, (e, x, y, p, v, w, k) in enumerate(IT):
            sl = .45 if k == 3 else 1.
            q = (v * sl * t + p) % 1
            e.location = (x + .15 * math.sin(2 * t + i), y, 5.4 - 5.5 * q)
            e.rotation_euler = (1.6 * w * t * (k != 3), 1.2 * w * t * (k != 3) + .15 * math.sin(2 * t) * (k == 3), 2 * w)
        AC.location = (1.72 + .15 * math.sin(1.1 * t), 6.6, lerp(3.6, .62, ease(u)))
        AC.rotation_euler = (0, .12 * math.sin(1.3 * t), -.25)
        CT.put(t, (0, -.04, .34), 0, .62, (-.4, .1), .8, lt - 2.6, .3, 0, 0, .3, 0)
        nk = 11 * seg(u, .10, .92)
        sk = .05 * nk / 11
        bu(T, t, lt, b, -.35, 5.05, .02, z=.02 - sk, look=(0, .05 + .8 * (.45 < u < .62)), wide=1.2, brow=.8, tilt=.07 * math.sin(3 * t), nod=0, arms=(1.72, 1.72), blink=lt - 1.8)
        NT.location = (-.35 + .06 * math.sin(3 * t), 4.62, .92 - sk + .03 * math.sin(9 * t))
        NT.rotation_euler = (.06, .08 * math.sin(3 * t), 0)
        for i, o in enumerate(FI):
            o.scale = (.095 * min(1, max(1e-3, nk - i)),) * 3
        dolly(ease(u), (.55, .55, 1.65), (-.35, 1.15, 1.45), (.0, 6, 1.42), (-.10, 6, 1.32), lerp(21, 25, u), (-.05, .05))
        return {}
    return anim


def s_parade(S, T):
    """The yellow van rolls through the evening with everybody on it: Ziad in the hatch waves and writes in the air, the trapper and the postman on the roof, frogs in the windows, the bear runs behind with a sandwich, vultures pull a garland of paper letters."""
    P.air("dusk53", 1.7)
    yard(155, (4.8, 14.5), -.3, ((-5.8, 13.5, 1.5, 1), (.6, 15, 1.4, 2)), ((-9, 9, 12),))
    VN = Van(1.0)
    z = ziad()
    f1, f2 = trapper(.78), postman(.78)
    FG = [frog(None, .52, 0) for _ in range(2)]
    BE = bear(None, .82)
    CT = Cat()
    b = burghi()
    FY = [Flyer(None, "prd%d" % i, face=True) for i in range(3)]
    GA = K.tube("grl", [(0, 0, .1 * i) for i in range(20)], .012, IVOR(), None)
    EN = []
    for i in range(12):
        e = K.empty("env", (0, 0, 0))
        hb((IVOR(), MUST(), RED(), OLIV())[i % 4], e, (0, 0, -.12), (.125, .006, .085), bevel=.003)
        K.tube("enf", [(-.12, -.008, -.04), (0, -.008, -.13), (.12, -.008, -.04)], .006, INK(), e)
        EN.append(e)
    keylight(1.35, (0, 1.4, 2.0))

    def anim(t, lt, u):
        x = lerp(-.95, .25, u)
        bo = .025 * abs(math.sin(7 * t))
        p = Vector((x, 5.9, .02))
        VN.put(tuple(p), 0, t, -6 * t, .012 * math.sin(7 * t), bo)
        z.location = p + Vector((-.30, .12, .52 + bo))
        zi(T, t, z, (.44 + .10 * math.sin(6 * t), -.32, 1.62, -1.2, .1), (-.32, -.42, 1.10 + .05 * math.sin(9 * t), .1, .1), 1, yaw=.08 * math.sin(2 * t), pitch=0, tilt=.05 * math.sin(3 * t), brows=.8, blink=lt - 1.7)
        for i, f in enumerate((f1, f2)):
            f.R.location = p + Vector((.35 + .52 * i, .25, 1.62 + bo))
            f.R.rotation_euler = (0, .05 * math.sin(5 * t + i), 0)
            up = .5 + .5 * math.sin(7 * t + 2 * i)
            f.pose(t, look=(0, 0), wide=1.0, brow=.8, talk=.5 * up, blink=(t + i) % 3.2, a=(.42, -.12, 1.25 + .2 * up), b=(-.42, -.12, 1.45 - .2 * up))
        for i, g in enumerate(FG):
            g[0].location = p + Vector((1.10 + .42 * i, -.10 + .1 * i, .98 + bo + .05 * abs(math.sin(5 * t + i))))
            g[0].rotation_euler = (0, 0, .1)
            g[1].put((0, 0), .8, (t + 1.3 * i) % 3.3, .3)
        q = 9 * t
        BE[0].location = p + Vector((-1.75, -.10, .10 * abs(math.sin(q))))
        BE[0].rotation_euler = (.10, .07 * math.sin(q), .55)
        bear_arms(BE[4], (.42, -.42, 1.0 + .1 * math.sin(q)), (-.42, -.42, 1.0 - .1 * math.sin(q)))
        BE[2].put((.6, .1), 1.0, lt - 2.4, .6)
        CT.put(t, (x + .75, 4.75, .02 + .06 * abs(math.sin(11 * t))), 1.2, .95, (.2, 0), .9, lt - 2.9, .5, 0, 0, 0, 0)
        bu(T, t, lt, b, x - .55 - .35 * math.sin(1.3 * t), 4.80, .15, z=.02, look=(0, .05), wide=1.1, brow=.8, tilt=.12 * math.sin(4 * t), arms=(2.2 + .4 * math.sin(8 * t), 1.6 + .4 * math.cos(8 * t)), blink=lt - 2.1)
        hs = []
        for i, F in enumerate(FY):
            c = Vector((x - 1.9 + 1.95 * i, 6.7, 3.0 + .12 * math.sin(2.4 * t + i)))
            F.put(t, c, (.10, .06 * math.sin(2 * t + i), .45), .95, .20, .42 * math.sin(6.5 * t + i), (-.2, -.2), .9, (t + i) % 3.4, -.2)
            hs.append(c + Vector((0, -.1, -.12)))
        P_ = []
        for i in range(20):
            v = i / 19 * 2
            k = min(1, int(v))
            f_ = v - k
            P_.append(hs[k].lerp(hs[k + 1], f_) + Vector((0, 0, -.50 * 4 * f_ * (1 - f_) * .5)))
        A.pts(GA, P_)
        for i, e in enumerate(EN):
            j = 1 + int(i * 17 / 11)
            e.location = P_[j]
            e.rotation_euler = (.15 * math.sin(5 * t + i), .1 * math.sin(4 * t + 2 * i), 0)
        dolly(ease(u), (.55, .10, 1.35), (-.35, .45, 1.65), (.05, 6, 1.52), (.0, 6, 1.60), lerp(20, 21, u), (.05, -.05))
        return {}
    return anim


def s_hopper(S, T):
    """A parcel hops through the archive by itself: from the door, over a chair, over the cat, round Burghi; he throws himself on it, it gallops on with him like a pony; it stops short, he flies on; the lid lifts a crack: two shining eyes."""
    P.air("labo53", 1.6)
    room(0, 8.4)
    E, LI = _box()
    b = burghi()
    CT = Cat()
    hb(O.WOOD(1), None, (-1.75, 6.5, .45), (.26, .26, .03), bevel=.01)
    hb(O.WOOD(1), None, (-1.75, 6.75, .85), (.26, .03, .40), bevel=.02)
    for x, y in ((-1.97, 6.28), (-1.53, 6.28), (-1.97, 6.74), (-1.53, 6.74)):
        cyl(O.WOOD(2), None, (x, y, .22), .025, .44)
    gl = glow("g_eye", (1, .90, .55), 1.2)
    EY = [ball(gl, None, (0, 0, -30), .035) for _ in range(2)]
    BK = hb(INK(), E, (0, 0, .50), (.41, .27, .055), bevel=0)
    PF = Puff(10, (.60, .48, .28), .5, 9)
    keylight(1.35, (0, 1.6, 2.2))
    KP = [(0, (-3.3, 6.6)), (.10, (-1.75, 6.48)), (.20, (-.70, 5.7)), (.30, (.45, 5.3)), (.38, (1.45, 5.8)), (.46, (.75, 6.5)), (.54, (-.55, 6.3)), (.62, (-1.35, 5.5)), (.70, (-.35, 5.0)), (.76, (.35, 5.25))]

    def pos(u):
        for (a, p), (c, q) in zip(KP, KP[1:]):
            if u < c:
                k = (u - a) / (c - a)
                h = .50 * math.sin(PI * k)
                z0 = lerp(.48 if a == .10 else .02, .48 if c == .10 else .02, k)
                return Vector((lerp(p[0], q[0], k), lerp(p[1], q[1], k), z0 + h)), k, q[0] - p[0]
        return Vector((*KP[-1][1], .02)), 1, 0

    def anim(t, lt, u):
        p, k, dx = pos(u)
        st = u >= .76
        E.location = p
        sq = .12 * math.cos(2 * PI * k) * (not st) + .03 * math.sin(9 * t) * st
        E.scale = (1 + sq, 1 + sq, 1 - 1.2 * sq)
        E.rotation_euler = (0, (.22 if dx > 0 else -.22) * math.sin(PI * 2 * k) * (not st), .25 * math.sin(4 * u * PI) * (not st))
        op = ease(seg(u, .84, .92))
        LI.location = (0, 0, .56 + .12 * op + .05 * abs(math.sin(PI * k)) * (not st))
        LI.rotation_euler = (-.10 * op, .04 * math.sin(9 * t) * (not st), 0)
        for q, o in zip((-1, 1), EY):
            o.location = p + Vector((q * .11 + .04 * math.sin(3 * t), -.27, .605)) if op > .4 and (t % 1.7) > .12 else (0, 0, -30)
            o.scale = (.036, .02, .040)
        rd = .54 < u < .76
        if u < .46:
            bu(T, t, lt, b, -.05, 4.85, 0, z=.02 + .10 * abs(math.sin(8 * t)) * (u > .2), look=(max(-1, min(1, .6 * p.x)), .1), wide=1.4, brow=1.1, tilt=.10 * math.sin(8 * t) * (u > .2), arms=(2.0, 2.0), blink=lt - 1.9)
        elif u < .54:
            q = seg(u, .46, .54)
            c = Vector((-.05, 4.85, .02)).lerp(pos(.54)[0] + Vector((0, 0, .62)), q) + Vector((0, 0, .6 * math.sin(PI * q)))
            bu(T, t, lt, b, c.x, c.y, 0, z=c.z, look=(-.3, -.6), wide=1.5, brow=.4, tilt=-.35 * math.sin(PI * q), arms=(2.7, 2.7), blink=9)
        elif rd:
            bu(T, t, lt, b, p.x, p.y, 0, z=p.z + .62, look=(.5 * math.sin(9 * t), .3), wide=1.7, brow=1.2, tilt=.22 * math.sin(9 * t), arms=(2.6 + .3 * math.sin(11 * t), 2.6 - .3 * math.sin(11 * t)), blink=9)
        else:
            q = seg(u, .76, .84)
            c = Vector((.35, 5.25, .64)).lerp(Vector((1.75, 5.35, .02)), q) + Vector((0, 0, .5 * math.sin(PI * q)))
            bu(T, t, lt, b, c.x, c.y, -.65 * q, z=c.z, look=(-.8, -.3), wide=1.5, brow=1.1, tilt=6.28 * ease(q), arms=(1.6, 1.8), blink=lt - 4.6)
        CT.put(t, (.45, 4.60, .02) if u < .32 else (-1.75, 6.46, .48), .1, .85, (max(-1, min(1, .5 * p.x)), .5), 1.3, lt - 2.7, .9, -.1, 0, 0, 0)
        PF.put(seg(u, .74, .95), (.35, 5.1, .10), .7)
        dolly(ease(u), (-.45, .15, 1.55), (.35, 1.15, 1.35), (-.05, 6, 1.22), (.35, 6, .98), lerp(20, 24, u), (.05, -.05))
        return {}
    return anim


def s_twoends(S, T):
    """The parcel on the table: from the left hole comes a broad bill and quacks at Ziad's lens, from the right a flat tail that claps like a fly swatter; Ziad runs from one end to the other, measures; the cat pulls the tail, the bill opens; both vanish and change sides."""
    P.air("labo53", 1.6)
    room(1, 8.0)
    table(.0, 5.45, 1.30, .56, .55)
    E, LI = _box()
    E.location, E.scale = (0, 5.45, .56), (1.25,) * 3
    for q in (-1, 1):
        cyl(INK(), E, (q * .442, 0, .25), .155, .012, (0, PI / 2, 0), n=50)
    PL = Plat()
    P2 = Plat()
    b, z = burghi(), ziad()
    LE = K.empty("len", (0, 0, 0))
    ring(BRAS(), LE, (0, 0, 0), .15, .020, (PI / 2, 0, 0))
    ball(K.pbr("g_lnz", (.80, .86, .64), .03, coat=1., alpha=.12), LE, (0, 0, 0), (.14, .02, .14))
    cyl(O.WOOD(1), LE, (0, 0, -.27), .022, .24)
    CT = Cat()
    keylight(1.4, (0, 1.6, 2.1))

    def anim(t, lt, u):
        sw = u > .60                              # the two ends change sides
        o1 = ease(seg(u, .06, .16)) * (1 - ease(seg(u, .52, .58))) if not sw else ease(seg(u, .64, .72))
        o2 = ease(seg(u, .26, .34)) * (1 - ease(seg(u, .52, .58))) if not sw else ease(seg(u, .66, .74))
        s1 = 1 if sw else -1
        # head end: only the head looks out of the hole at x = s1 * .55
        PL.put(t, (s1 * lerp(.05, .52, o1), 5.45, .66), s1 * PI / 2, 1.15, (0, .1), 1.1, lt - 2.3, .5, 0, 0, (.5 + .5 * math.sin(10 * t)) * (o1 > .5), .25 * math.sin(2.5 * t) * o1, 0)
        P2.put(t, (-s1 * lerp(-.40, .04, o2), 5.45, .66), s1 * PI / 2, 1.15, (0, 0), .8, 9, 0, .55 * (o2 > .5))
        wb = .04 * math.sin(14 * t)
        E.rotation_euler = (0, wb * .4, 0)
        E.location.z = .56 + .02 * abs(math.sin(14 * t))
        LI.location.z = .56 + .02 * abs(math.sin(14 * t))
        k = ease(seg(u, .60, .72))
        zx = lerp(-1.55, 1.55, k)
        z.location = (zx, 5.75 + .9 * math.sin(PI * k), .02)
        s_ = 1 if k < .5 else -1
        h1, h2 = (s_ * .36, -.36, 1.05 + .03 * math.sin(3 * t), .2 * s_, .1), (-s_ * .30, -.19, .98, 1.05, .35)
        zi(T, t, z, h1 if s_ > 0 else h2, h2 if s_ > 0 else h1, 1, yaw=.50 * s_, pitch=.12, lean=.06, brows=1.0, blink=lt - 1.9)
        LE.location = (zx + s_ * .40, z.location.y - .42, 1.30)
        LE.rotation_euler = (0, .15 * s_, .5 * s_)
        bu(T, t, lt, b, lerp(1.62, .0, k), 5.0 + 1.4 * k, -.5 * (1 - k), z=.02, look=(-.6 + .9 * k, -.3), wide=1.5, brow=1.1, tilt=.06 * math.sin(5 * t), arms=(1.8, 1.8 + .3 * math.sin(7 * t)), blink=lt - 2.6)
        CT.put(t, (.98 if not sw else -.98, 5.05, .57), .8 * (1 if not sw else -1), .60, (-.3 * s1, .1), 1.2, lt - 3.0, .8, 0, .7 * (u > .72), 0, 0)
        dolly(ease(u), (-.55, 1.35, 1.65), (.45, 1.25, 1.45), (-.10, 6, 1.12), (.12, 6, 1.12), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_seams(S, T):
    """The animal sits on the table in the light, calm; Burghi goes along its back with a lens and a needle box, looks for a thread; nothing; the animal turns its head slowly, looks at him, at us; blinks one time; he slides under the table; it pats his hat with its tail."""
    P.air("labo53", 1.6)
    room(3, 8.0)
    table(.10, 5.35, 1.20, .60, .62)
    ball(RED(), None, (.10, 5.35, .66), (.72, .46, .055))
    PL = Plat()
    b = burghi()
    LE = K.empty("len", (0, 0, 0))
    ring(BRAS(), LE, (0, 0, 0), .15, .020, (PI / 2, 0, 0))
    ball(K.pbr("g_lnz", (.80, .86, .64), .03, coat=1., alpha=.12), LE, (0, 0, 0), (.14, .02, .14))
    cyl(O.WOOD(1), LE, (0, 0, -.27), .022, .24)
    SP = K.empty("spl", (-.95, 5.0, .64))
    for i, m in enumerate((RED(), MUST(), PETR())):
        cyl(m, SP, (.0 + .15 * i, .03 * i, .07), .050, .11, n=40)
        for zz in (.01, .13):
            cyl(O.WOOD(1), SP, (.15 * i, .03 * i, zz), .064, .018, n=40)
    z = ziad()
    CT = Cat()
    keylight(1.45, (.1, 1.5, 2.0))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .36))
        tn = ease(seg(u, .42, .56))
        us = ease(seg(u, .66, .76))
        dn = ease(seg(u, .72, .84))
        PL.put(t, (.10, 5.35, .70), .95, 1.55, (-.7 * tn * (1 - us), .25 * tn), .75 + .35 * tn, lt - 2.9 if u < .60 else (.05 if .88 < u < .91 else 1.), .3, .05 + .25 * (u > .86), 0, .15 * (u > .93), -.95 * us - .55 * tn * (1 - us), 0)
        x = lerp(.95, -.55, k)
        bu(T, t, lt, b, lerp(-1.05, -.95, k), 5.75, .55, z=.02 - .95 * dn, look=(.8, -.2 + .2 * tn), wide=1.0 + .8 * tn, brow=.4 + .8 * tn, nod=.10 * (1 - tn), tilt=.06 * math.sin(4 * t), arms=(2.0 - .2 * tn, 1.5 + .7 * tn), blink=lt - 1.8 if tn < .1 else 9)
        LE.location = (lerp(.55, -.35, k), 4.95, 1.38 + .03 * math.sin(5 * t)) if u < .44 else (-.55, 4.85, lerp(1.30, .80, ease(seg(u, .44, .52))))
        LE.rotation_euler = (.2, -.5 if u < .44 else -1.4, .2)
        z.location = (1.72, 6.05, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.16, -.40, 1.36, -.2, .1), 1, yaw=-.45 + .3 * us, pitch=.06, brows=.9, blink=lt - 2.2)
        CT.put(t, (1.02, 5.0, .64), -.4 + .2 * us, .66, (-.7, .2), 1.2, lt - 3.1, .7, 0, 0, 0, 0)
        dolly(ease(u), (.55, .75, 1.65), (-.10, 1.75, 1.35), (.0, 6, 1.12), (.05, 6, 1.02), lerp(23, 27, u), (-.04, .03))
        return {}
    return anim
