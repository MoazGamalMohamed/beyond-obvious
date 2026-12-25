"""FILM 54, scene 10: an egg on the chair

Lines: 0 B the customer's sister came and left this on the chair! | 1 Z it is an egg! small as a grape! | 2 B an egg?! but he is not a bird! | 3 Z he nurses his young, but they come out of an egg! | 4 B and here is a hen, and she wants her egg! | 5 Z her egg has a hard shell, and this one is soft! | 6 B how does the mother warm it? she has no feathers! | 7 Z she holds it between belly and tail, ten days! | 8 B the hen fell asleep on my head, what do I do?"""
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
SOURCES = [(1, 1, "EarthSky"), (3, 3, "BBC Science Focus"), (5, 5, "BBC Science Focus"), (7, 7, "EarthSky")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_chair)), dict(t0=w(1) - .3, f=live(s_grape)), dict(t0=w(2) - .3, f=live(s_ladder)), dict(t0=w(3) - .3, f=live(s_book)),
            dict(t0=w(4) - .3, f=live(s_claim)), dict(t0=w(5) - .3, f=live(s_shells)), dict(t0=w(6) - .3, f=live(s_socks)), dict(t0=w(7) - .3, f=live(s_burrow)),
            dict(t0=w(8) - .3, f=live(s_nap))]


def _nest(par, loc, s=1.):
    """A sewing basket with felt scraps as a nest."""
    E = K.empty("nst", loc, par)
    E.scale = (s,) * 3
    st = K.pbr("h_bsk", (.52, .32, .11), .8, bump=1.2, bscale=26)
    for i in range(4):
        ring(st, E, (0, 0, .04 + .06 * i), .22 + .03 * i, .036)
    ball(FELT(1), E, (0, 0, .13), (.24, .24, .07))
    for i in range(9):
        a = 2 * PI * i / 9
        ball(FELT(i), E, (.20 * math.cos(a), .20 * math.sin(a), .19), (.09, .06, .045), (0, 0, a))
    return E


def s_chair(S, T):
    """A tiptoe shadow with a handbag leaves by the door; on a huge velvet armchair a tiny egg rolls slowly to the edge; Burghi, on his way with a pile of cloth, sees it, throws everything in the air and catches it with his hat a hand above the floor."""
    P.air("shop54", 1.8)
    shop(0, 8.8, 101)
    vm = FELT(2)
    cx, cy = .85, 5.9
    for q in (-1, 1):
        hb(vm, None, (cx + q * .62, cy, .42), (.15, .52, .42), bevel=.13)
        for y_ in (-.4, .4):
            ball(O.WOOD(1), None, (cx + q * .55, cy + y_, .05), (.06, .06, .06))
    hb(vm, None, (cx, cy + .42, .90), (.62, .16, .82), bevel=.15)
    hb(FELT(1), None, (cx, cy - .08, .50), (.47, .46, .14), bevel=.11)
    for i in range(3):
        for j in range(2):
            button(None, (cx - .32 + .32 * i, cy + .25, 1.12 + .30 * j), .035, 1)
    hb(O.WOOD(2), None, (-3.05, 8.55, 1.35), (.62, .06, 1.35), bevel=.02)
    hb(glow("h_dor", (1, .66, .28), .8), None, (-3.05, 8.48, 1.30), (.52, .02, 1.25), bevel=0)
    sis = Plat()
    HB = K.empty("hbg", (0, 0, 0))
    hb(FELT(0), HB, (0, 0, 0), (.12, .05, .09), bevel=.03)
    ring(BRAS(), HB, (0, 0, .12), .07, .012, (PI / 2, 0, 0))
    e = egg(None, 1.0)
    b, TH = burghi()
    CL = [(hb(FELT(i), None, (0, 0, -30), (.30, .22, .045), bevel=.03), i) for i in range(6)]
    hat = thimble(None, (0, 0, -30), 1.)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        k = abs(math.sin(6 * t))
        sis.put(t, (lerp(-1.75, -3.05, seg(u, 0, .34)), 8.0, .02 + .05 * k), -1.2, 1.5, (.6, .1), .8, 9, .3, tail=.4, swim=.6, pitch=-.7)
        if u >= .36:
            sis.E.location = (0, 0, -30)
        HB.location = Vector(sis.E.location) + Vector((-.45, -.30, .55 + .03 * k)) if u < .36 else (0, 0, -30)
        rl = ease(seg(u, .18, .56))
        fl = max(0, seg(u, .56, .68))
        x = lerp(.95, .72, rl)
        y = lerp(5.72, 5.30, rl) - .22 * fl
        zz = .72 - (.30 * fl * fl) if fl < 1 else .42
        ct = seg(u, .68, .70)
        bx = lerp(-2.6, -1.25, ease(seg(u, .05, .40)))
        dv = ease(seg(u, .52, .67))
        bx = lerp(bx, .02, dv)
        th = seg(u, .50, .54)
        bu(T, t, lt, b, bx, 5.05 + .1 * dv, .7, z=.02, look=(.7, -.2), wide=1.0 + .6 * th, brow=.3 + .7 * th, tilt=-.20 * dv * (1 - seg(u, .74, .84)), nod=.12 * dv, arms=(1.5, 1.35 if th < .5 else 1.15), blink=lt - 6.0)
        for o, i in CL:
            q = (u - .52) * 5.5
            base = Vector((bx + .42, 4.72, .66 + .09 * i))
            if q <= 0:
                o.location, o.rotation_euler = base, (0, .05 * math.sin(7 * t + i), .4)
            else:
                b0 = Vector((-.83, 4.72, .66 + .09 * i))
                z_ = b0.z + (2.0 + .35 * i) * q - 2.4 * q * q
                o.location = (b0.x - .28 * (i - 1.5) * min(q, 1.6), b0.y - .06 * i * q, max(.05 + .01 * i, z_))
                o.rotation_euler = (2 * min(q, 1.3) + i, 1.4 * min(q, 1.3), .4 + q) if z_ > .05 else (0, 0, .4 * i)
        hc = Vector((.68, 4.98, .28 + .55 * ease(seg(u, .76, .90))))
        TH.scale = (1e-3,) * 3 if u > .54 else (.95,) * 3
        hat.location = Vector((bx + .5, 4.85, .9)).lerp(hc, ease(seg(u, .54, .66))) if u > .54 else (0, 0, -30)
        hat.rotation_euler = (PI, 0, 0)
        e.location = (x, y, zz) if ct < 1 else hat.location + Vector((0, .0, .10))
        e.rotation_euler = (PI / 2, 0, 14 * rl * .3)
        dolly(ease(u), (-.95, .95, 1.65), (.55, 1.25, .95), (-.35, 6, 1.15), (.25, 6, .72), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_grape(S, T):
    """A brass balance on the counter: a grape in one pan, the egg in the other: they stand level; Ziad and Burghi's eyes on both sides at the height of the pans; a second grape rolls in, the egg flies up, Ziad catches it between two fingers."""
    P.air("shop54", 1.7)
    shop(1, 8.6, 102)
    h = bench(.1, 5.3, 1.35, .5, .74, 2)
    BA = K.empty("bal", (.1, 5.15, h))
    cyl(BRAS(), BA, (0, 0, .03), .16, .06)
    cyl(BRAS(), BA, (0, 0, .36), .022, .66)
    ball(BRAS(), BA, (0, 0, .72), (.045,) * 3)
    AR = K.empty("arm", (0, 0, .68), BA)
    K.tube("arm", [(-.52, 0, 0), (-.26, 0, .035), (0, 0, .02), (.26, 0, .035), (.52, 0, 0)], .018, BRAS(), AR)
    PN = []
    for q in (-1, 1):
        e = K.empty("pan", (0, 0, 0), BA)
        V.lathe("pan", [(0, 0), (.16, .02), (.21, .055), (.20, .06), (.15, .03), (0, .012)], BRAS(), e, n=50)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("chn", [(.20 * math.cos(a), .20 * math.sin(a), .055), (0, 0, .38)], .005, BRAS(), e)
        PN.append((q, e))
    gm = K.pbr("h_grp", (.20, .34, .050), .2, coat=1., sss=.2)
    G1 = ball(gm, None, (0, 0, 0), (.080, .080, .092))
    G2 = ball(gm, None, (0, 0, 0), (.080, .080, .092))
    TW = K.tube("twg", [(-.95, 5.10, h + .02), (-1.05, 5.05, h + .12), (-1.22, 5.1, h + .16)], .012, O.WOOD(1), None)
    for i in range(9):
        ball(gm, None, (-1.05 + .10 * (i % 3) - .05 * (i // 3 % 2), 5.02 + .11 * (i // 3), h + .08 + .10 * (i // 5)), (.075, .075, .085))
    e = egg(None, 1.0)
    z, (b, TH) = ziad(), burghi()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        j = seg(u, .56, .62)
        fl = seg(u, .62, .74)
        a = .05 * math.sin(3.2 * t) * (1 - j) * (1 - .5 * u) - .26 * ease(j) + .05 * math.sin(14 * t) * math.exp(-10 * max(0, u - .62)) * (j == 1)
        AR.rotation_euler = (0, a, 0)
        for q, o in PN:
            o.location = (q * .52 * math.cos(a), 0, .68 - q * .52 * math.sin(a) - .39)
        pl, pr = [Vector((.1, 5.15, h)) + Vector(o.location) for _, o in PN]
        G1.location = pl + Vector((-.06, .02, .11))
        s = Vector((-1.35, 4.95, h + .55))
        G2.location = s.lerp(pl + Vector((.09, -.04, .11)), j) + Vector((0, 0, .30 * math.sin(PI * j))) if j > 0 else (0, 0, -30)
        hand = Vector((.98, 4.92, 1.62))
        p0 = pr + Vector((0, 0, .11))
        e.location = p0 if fl == 0 else p0.lerp(hand + Vector((-.03, -.05, .08)), fl) + Vector((0, 0, .42 * math.sin(PI * fl)))
        e.rotation_euler = (.3, 9 * fl, .2 * math.sin(2 * t))
        z.location = (1.42, 5.35, 0)
        r_ = ease(seg(u, .58, .72))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.18, -.42, r_), -.40, lerp(1.02, 1.60, r_), -.6, .3), 1, yaw=-.35, pitch=.10 - .2 * r_, lean=.05, brows=.7, blink=lt - 2.6)
        bu(T, t, lt, b, -1.55, 5.55, .65, z=.02, look=(.7, -.1 + .6 * fl), wide=1.2 + .3 * fl, brow=.7, tilt=.05 * math.sin(3 * t), arms=(1.4, lerp(1.6, 2.2, j)), blink=lt - 3.1)
        dolly(ease(u), (-.45, 1.75, 1.35), (.65, 1.45, 1.55), (-.05, 6, 1.18), (.35, 6, 1.32), lerp(30, 25, u), (.05, -.05))
        return {}
    return anim


def s_ladder(S, T):
    """Burghi compares with a chart on the wall: a row of birds of felt, a gap, a row of furry animals; he hangs the platypus on the side of the birds: he slides down; on the side of the furry ones: he slides down; in the middle the chart tears in two and he sits on the edge, swinging his feet."""
    P.air("shop54", 1.8)
    shop(3, 8.9, 103)
    CH = []
    for q in (-1, 1):
        E = K.empty("cht", (.35 + q * .86, 7.2, 1.75))
        hb(FELT((4, 5)[q > 0]), E, (0, 0, 0), (.84, .025, 1.05), bevel=.02)
        hb(O.WOOD(1), E, (0, 0, 1.07), (.88, .05, .045), bevel=.015)
        for i in range(3):
            for j in range(2):
                c = (-.40 + .78 * j, -.05, .62 - .62 * i)
                f = FELT((0, 2, 6, 1, 7, 3)[(2 * i + j) % 6])
                ball(f, E, c, (.17, .03, .12))
                ball(f, E, (c[0] - .14, c[1] - .01, c[2] + .12), (.075, .03, .07))
                ball(IVOR(), E, (c[0] - .16, c[1] - .045, c[2] + .14), (.020, .008, .020))
                ball(INK(), E, (c[0] - .163, c[1] - .053, c[2] + .14), (.010, .005, .010))
                if q < 0:
                    K.mesh("bek", [(c[0] - .20, c[1], c[2] + .15), (c[0] - .20, c[1], c[2] + .08), (c[0] - .30, c[1], c[2] + .11)], [(0, 1, 2)], K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
                    K.mesh("wng", [(c[0] - .04, c[1] - .035, c[2] + .06), (c[0] + .13, c[1] - .035, c[2] + .03), (c[0] + .04, c[1] - .035, c[2] - .07)], [(0, 1, 2)], FELT(1), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
                    for k in (-.04, .05):
                        cyl(BRAS(), E, (c[0] + k, c[1], c[2] - .17), .008, .12, n=10)
                else:
                    for k in (-.10, -.03, .06, .12):
                        cyl(f, E, (c[0] + k, c[1], c[2] - .13), .020, .11, n=14)
                    for k in (-.17, -.10):
                        ball(f, E, (c[0] + k, c[1], c[2] + .20), (.018, .02, .05))
                    K.tube("tlx", [(c[0] + .16, c[1], c[2] + .02), (c[0] + .24, c[1], c[2] + .08), (c[0] + .22, c[1], c[2] + .17)], .013, f, E)
        CH.append((q, E))
    p = Plat()
    b, TH = burghi()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        rp = ease(seg(u, .60, .74))
        for q, E in CH:
            E.location = (.35 + q * (.86 + .22 * rp), 7.2, 1.75 - .02 * rp)
            E.rotation_euler = (0, q * .10 * rp + .01 * math.sin(20 * t) * (.52 < u < .62), 0)
        c = [(-.52, .06, .28), (1.22, .30, .54)]
        if u < .58:
            for x, a, e_ in c:
                if u < e_ or x > 0:
                    up = ease(seg(u, a, a + .06))
                    sl = seg(u, a + .10, e_)
                    pz = lerp(.6, 1.95, up) - 1.55 * sl ** 2
                    px, py = x, lerp(6.2, 6.85, up)
                    break
            p.put(t, (px, py, pz), .12 * math.sin(7 * t) * sl, 1.30, (0, -.6 * sl), 1.0 + .3 * sl, lt - 9, .9, tail=.5, swim=.8 * sl, pitch=-1.0)
        else:
            k = ease(seg(u, .60, .76))
            p.put(t, (.35, 6.75, lerp(.62, 1.42, k) + .02 * math.sin(3 * t)), .0, 1.30, (-.3 + .6 * (u > .86), .0), .85, lt - 4.4, .2, tail=.6, swim=.55, pitch=-1.0)
        sm = Vector((lerp(-.98, -.35, seg(u, .26, .34)), 5.75, 0))
        bu(T, t, lt, b, sm.x - .85, sm.y, .85 - .5 * (u > .80), z=.02, look=(.7, .3) if u < .8 else (0, 0), wide=1.0 + .4 * (u > .62), brow=.5, tilt=.06 * math.sin(3 * t), arms=(1.5, 2.3 if (.04 < u < .14 or .28 < u < .38) else 1.6), blink=lt - 3.4)
        dolly(ease(u), (-.55, .85, 1.45), (.65, 1.15, 1.75), (-.15, 6, 1.42), (.32, 6, 1.52), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_book(S, T):
    """A pop-up book as large as a table; page one: the egg stands up from the paper and cracks; page two: a small one falls out; page three: it lies at its mother's fur and drinks; Ziad turns the pages with both hands, the platypus looks in from the side and wipes one eye."""
    P.air("eve54", 1.6)
    shop(5, 9.0, 104)
    h = bench(.1, 5.5, 1.65, .75, .55, 6)
    hb(O.WOOD(2), None, (.1, 5.4, h + .02), (1.32, .55, .022), bevel=.01)
    for q in (-1, 1):
        for i in range(4):
            hb(PAPER(), None, (.1 + q * .64, 5.4, h + .05 + .012 * i), (.62 - .008 * i, .50, .006), bevel=0)
    pg = K.pbr("h_pag", (.72, .58, .34), .9)
    PG = []
    for i in range(3):
        e = K.empty("pge", (.1, 5.4, h + .105 + .002 * i))
        hb(pg, e, (.61, 0, 0), (.60, .49, .003), bevel=0)
        PG.append(e)
    P1, P2, P3_ = [K.empty("pop", (.1, 5.4, h + .115)) for _ in range(3)]
    e1 = ball(K.pbr("h_egg", (.78, .62, .40), .6, coat=.25, bump=.3, bscale=30, sss=.12), P1, (0, 0, .34), (.25, .22, .33))
    K.tube("crk", [(-.17, -.17, .42), (-.09, -.215, .36), (-.03, -.225, .43), (.04, -.225, .35), (.10, -.205, .42), (.17, -.165, .37)], .012, INK(), P1)
    for q in (-1, 1):
        V.lathe("shl", [(.02, 0), (.18, .04), (.25, .15), (.26, .22), (.245, .22), (.235, .15), (.17, .06), (0, .02)], K.pbr("h_egg", (.78, .62, .40), .6, coat=.25, bump=.3, bscale=30, sss=.12), P2, n=40).location = (q * .55, 0, .0)
    BB, bt = baby(P2, 2.0)
    m = Plat(P3_)
    B3, b3 = baby(P3_, .85)
    for i in range(7):
        x = -1.05 + .35 * i
        for P_, y_ in ((P1, .34), (P2, .36), (P3_, .38)):
            K.mesh("grs", [(x - .15, y_, 0), (x + .15, y_, 0), (x + .04 * (-1) ** i, y_, .30 + .08 * (i % 3))], [(0, 1, 2)], FELT((6, 3, 2)[i % 3]), P_, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
    z = ziad()
    p = Plat()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        q1, q2 = ease(seg(u, .26, .38)), ease(seg(u, .56, .68))
        for e, q in zip(PG, (0, q2, q1)):
            e.rotation_euler = (0, -PI * q * .985, 0)
        s1 = ease(seg(u, .02, .12)) * (1 - ease(seg(u, .26, .32)))
        s2 = ease(seg(u, .34, .44)) * (1 - ease(seg(u, .56, .62)))
        s3 = ease(seg(u, .64, .76))
        for P_, s in ((P1, s1), (P2, s2), (P3_, s3)):
            P_.scale = (1, 1, max(.002, s * (1 + .12 * math.sin(9 * s) * (1 - s))))
            P_.location.z = h + .115 if s > .01 else -30
        P1.rotation_euler = (0, .05 * math.sin(16 * t) * (u > .14), 0)
        BB.location, BB.rotation_euler = (0, -.05, .02 + .05 * abs(math.sin(4 * t))), (0, .1 * math.sin(4 * t), .5 * math.sin(1.5 * t))
        bt.rotation_euler = (0, 0, .5 * math.sin(8 * t))
        m.put(t, (.10, .10, .02), .9, 1.05, (-.3, -.5), .6, lt - 5.2, .2, tail=.3)
        B3.location, B3.rotation_euler = (.05, -.26, .0), (.05 * math.sin(9 * t), 0, PI + .2)
        z.location = (.35, 6.65, 0)
        tn = max(math.sin(PI * seg(u, .25, .39)), math.sin(PI * seg(u, .55, .69)))
        zi(T, t, z, (.42 - .75 * seg(u, .25, .39) * (u < .5) - .75 * seg(u, .55, .69) * (u > .5), -.50, 1.05 + .25 * tn, -.4, .2) if tn > .02 else (.30, -.42, 1.02, -.3, .3), (-.30, -.40, 1.02, -.3, .3), 1, yaw=.10 * math.sin(1.4 * t), pitch=.18, brows=.6, blink=lt - 3.1)
        p.put(t, (-1.95, 5.55, .02), .95, 1.75, (.6, .2), .9, lt - 2.4, .8, tail=.3, pitch=-.55, nod=.35)
        dolly(ease(u), (-.65, 1.55, 1.55), (.45, 1.75, 1.45), (-.25, 6, .98), (.12, 6, 1.02), lerp(26, 29, u), (.05, -.05))
        return {}
    return anim


def s_claim(S, T):
    """A hen in a shawl marches in as if through the door of a police station, jumps on the counter, taps with her beak on the wood, spreads a photograph of an egg, looks at every egg in the shop through a magnifying glass; Burghi hides the small egg under his hat."""
    P.air("shop54", 1.8)
    shop(2, 8.6, 105)
    h = bench(.45, 5.6, 1.35, .55, .74, 0)
    hn = Hen()
    e = egg(None, 1.0)
    PH = K.empty("pho", (0, 0, 0))
    hb(IVOR(), PH, (0, 0, 0), (.15, .005, .19), bevel=0)
    hb(FELT(2), PH, (0, -.007, .02), (.125, .003, .145), bevel=0)
    ball(K.pbr("h_shl", (.60, .32, .13), .35, coat=.5), PH, (0, -.012, .02), (.075, .006, .098))
    LN = CB.lens(None, 1.6)
    b, TH = burghi()
    BL = K.empty("cbl", (1.35, 5.45, h))
    V.lathe("cbl", [(0, .0), (.10, .01), (.10, .03), (.13, .035), (.12, .10), (.06, .15), (0, .16)], BRAS(), BL, n=40)
    PF = Puff(10, (.44, .36, .22), .35, 105)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .0, .24))
        j = seg(u, .24, .34)
        c = Vector((lerp(3.1, 1.35, g), lerp(4.7, 4.75, g), .03 * abs(math.sin(11 * t)) * (0 < g < 1)))
        if j > 0:
            c = Vector((1.35, 4.75, 0)).lerp(Vector((.72, 5.45, h)), j) + Vector((0, 0, .45 * math.sin(PI * j)))
        tp = max(0, math.sin(13 * t)) * (.36 < u < .48)
        hn.put(t, c, lerp(-1.15, -.75, j) if u < .74 else -.95, 1.45, (-.3, .1), 1.0, lt - 2.9, -.8, nod=.75 * tp, flap=1.0 * (0 < j < 1), yaw=-.2 + .3 * math.sin(2 * t) * (u > .5))
        PF.put(seg(u, .32, .56), (.72, 5.3, h + .05), .4)
        ph = ease(seg(u, .48, .58))
        PH.location = Vector((.42, 5.15, lerp(h + .02, h + .32, ph))) if u > .47 else (0, 0, -30)
        PH.rotation_euler = (-.12, .06 * math.sin(4 * t), .1)
        lo = ease(seg(u, .66, .76))
        LN.location = Vector((.40, 4.98, h + .55 + .03 * math.sin(3 * t))).lerp(Vector((.05, 4.9, h + .62)), seg(u, .8, 1)) if u > .66 else (0, 0, -30)
        LN.rotation_euler = (0, .1 * math.sin(2 * t), .15)
        LN.scale = (1.6 * max(.01, lo),) * 3
        hd = ease(seg(u, .40, .54))
        bu(T, t, lt, b, -1.05, 5.25, .35, z=.02, look=(.8, 0) if u < .40 or u > .72 else (.2, .7), wide=1.2, brow=.8, tilt=.04 * math.sin(4 * t), arms=(lerp(1.5, 2.75, hd) if u < .62 else 1.6, 1.6), blink=lt - 2.4)
        s = Vector((-1.50, 4.90, 1.05))
        e.location = s.lerp(Vector((-1.12, 5.05, 1.88)), hd) if u < .56 else (0, 0, -30)
        dolly(ease(u), (.65, .95, 1.15), (-.45, 1.25, 1.35), (.45, 6, .95), (-.05, 6, 1.18), lerp(22, 25, u), (.05, -.05))
        return {}
    return anim


def s_shells(S, T):
    """A test like in the kitchen: the hen's egg under a spoon: tock, the spoon bends; the small egg under a thimble: it gives way like leather and springs back, the thimble hops off; again and again, faster, until the thimble flies over the counter and lands on the hen's head."""
    P.air("shop54", 1.6)
    shop(4, 8.7, 106)
    h = bench(.15, 5.3, 1.45, .55, .72, 5)
    hb(FELT(6), None, (.15, 5.05, h + .01), (1.1, .33, .012), bevel=.008)
    for i, x in enumerate((-.45, .60)):
        V.lathe("cup", [(0, 0), (.10, 0), (.10, .015), (.030, .04), (.030, .09), (.09, .12), (.115, .19), (.105, .19), (.08, .13), (0, .115)], (BRAS(), O.WOOD(0))[i], None, n=50).location = (x, 5.0, h + .02)
    e1 = ball(K.pbr("h_shl", (.60, .32, .13), .35, coat=.5), None, (-.45, 5.0, h + .27), (.115, .115, .145))
    e2 = egg(None, 1.35)
    SPN = K.empty("spn", (0, 0, 0))
    ball(STEEL(), SPN, (0, 0, 0), (.075, .10, .028))
    HD = K.tube("spn", [(0, .08, 0), (0, .24, .02), (0, .42, .03), (0, .60, .04)], .014, STEEL(), SPN)
    th = thimble(None, (0, 0, 0), .55)
    hn = Hen()
    z = ziad()
    SK_ = [ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03) for _ in range(6)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        kn = max(0, math.sin(PI * seg(u, .08, .16)), math.sin(PI * seg(u, .22, .30)))
        SPN.location = (-.45, 4.98, h + .44 + .22 * (1 - kn) if u < .36 else h + .75)
        SPN.rotation_euler = (-.4 + .4 * kn, 0, .5)
        bd = seg(u, .26, .30)
        A.pts(HD, [(0, .08, 0), (0, .24, .02 + .13 * bd), (0, .42, .03 + .10 * bd), (0, .60, .04 - .16 * bd)])
        ph = 0
        for i, a in enumerate((.42, .50, .57, .63, .68)):
            ph = max(ph, math.sin(PI * seg(u, a, a + .055 - .004 * i)))
        k = ph
        fl = seg(u, .735, .86)
        e2.location = (.60, 5.0, h + .235 - .040 * k)
        e2.scale = (.108 * (1 + .30 * k), .108 * (1 + .30 * k), .132 * (1 - .42 * k))
        top = e2.location.z + e2.scale[2]
        a = Vector((.60, 5.0, top + .02 + .28 * (1 - k) * (.38 < u)))
        hc = Vector((1.62, 5.45, h + .98))
        th.location = a if fl == 0 else a.lerp(hc, fl) + Vector((0, 0, .75 * math.sin(PI * fl)))
        th.rotation_euler = (0, 2 * PI * fl * (fl < 1), 0)
        for i, o in enumerate(SK_):
            q = max(seg(u, .12, .20) * (u < .20), seg(u, .26, .34) * (u < .34))
            an = PI * i / 5
            o.location = Vector((-.45, 4.9, h + .42)) + Vector((math.cos(an), 0, math.sin(an))) * (.12 + .22 * q) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.020 * (1 - q) + 1e-4,) * 3
        hn.put(t, (1.62, 5.55, h), -.75, 1.35, (-.5, -.3) if u < .72 else (0, .8 * (fl < 1)), 1.0 + .3 * (u > .72), lt - 2.6, -.5 + 1.2 * (u > .70), nod=.15 * k, flap=.7 * (fl == 1) * (u < .95), yaw=-.15)
        z.location = (-.05, 6.05, 0)
        zi(T, t, z, (.42, -.50, 1.18 - .10 * k if u > .38 else 1.02, -.4, .2), (-.26, -.50, 1.15 - .12 * kn if u < .38 else 1.02, -.4, .2), 1, yaw=(-.35 if u < .38 else .35), pitch=.20, brows=.6, blink=lt - 3.0)
        dolly(ease(u), (-.95, 1.55, 1.35), (.85, 1.35, 1.45), (-.35, 6, .98), (.55, 6, 1.12), lerp(28, 25, u), (-.05, .05))
        return {}
    return anim


def s_socks(S, T):
    """Burghi tries to keep the egg warm with everything the shop has: a knitted cap, three scarves, a tea cosy, a hot iron that he holds near it: it smokes; the pile grows to the ceiling; at the very top sits the tiny egg like a cherry."""
    P.air("shop54", 1.7)
    shop(1, 8.9, 107)
    PL = []
    r = random.Random(7)
    for i in range(9):
        E = K.empty("pil", (0, 0, 0))
        m = FELT((0, 1, 2, 6, 7, 3, 0, 2, 1)[i])
        rr = .56 - .035 * i
        if i % 3 == 0:
            for j in range(3):
                ring(m, E, (0, 0, .06 + .08 * j), rr - .06 * j * .5, .075)
            ball(m, E, (0, 0, .12), (rr, rr, .10))
        elif i % 3 == 1:
            ball(m, E, (0, 0, .12), (rr, rr, .15))
            for j in range(10):
                a = 2 * PI * j / 10
                ball(FELT(4), E, (rr * .96 * math.cos(a), rr * .96 * math.sin(a), .10), (.05, .05, .05))
        else:
            for j in range(16):
                a = 2 * PI * j / 16
                ball(m, E, (rr * .72 * math.cos(a), rr * .72 * math.sin(a), .12), (.15, .08, .12), (0, 0, a))
            ball(m, E, (0, 0, .12), (rr * .8, rr * .8, .11))
        PL.append((E, r.uniform(-.05, .05), r.uniform(-.04, .04)))
    e = egg(None, 1.15)
    IR = K.empty("irn", (0, 0, 0))
    V.lathe("irn", [(0, 0), (.16, 0), (.17, .03), (.13, .11), (0, .12)], STEEL(), IR, n=3)
    hb(STEEL(), IR, (0, .02, .05), (.10, .16, .05), bevel=.03)
    K.tube("irh", [(0, -.12, .11), (0, -.11, .22), (0, .02, .25), (0, .15, .22), (0, .16, .11)], .024, O.WOOD(0), IR)
    PF = Puff(14, (.44, .36, .22), .35, 107)
    b, TH = burghi()
    p = Plat()
    LA_ = K.empty("ldr", (-1.12, 5.95, 0))
    for q in (-1, 1):
        cyl(O.WOOD(1), LA_, (q * .22, 0, 1.0), .03, 2.0, n=16)
    for i in range(6):
        cyl(O.WOOD(1), LA_, (0, 0, .25 + .30 * i), .022, .44, (0, PI / 2, 0), n=14)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        n_ = seg(u, .04, .72) * 9
        z_ = 0.
        sw = .05 * math.sin(2.6 * t)
        for i, (E, dx, dy) in enumerate(PL):
            q = min(1, max(0, n_ - i))
            top = .235 * i
            E.location = (.55 + dx + sw * (top / 2) ** 2 * .8, 5.75 + dy, top + 1.6 * (1 - q) ** 2) if q > 0 else (0, 0, -30)
            E.rotation_euler = (0, sw * .3 * i * .2, .4 * i)
            sq = 1 - .16 * math.exp(-((n_ - i - 1.1) / .25) ** 2)
            E.scale = (1, 1, sq)
            if q > 0:
                z_ = top + .235
        zt = .235 * min(9, n_) + .06
        e.location = (.55 + sw * (zt / 2) ** 2 * .8, 5.62, zt + .10 + .06 * abs(math.sin(PI * n_)))
        up = ease(seg(u, .10, .66))
        bu(T, t, lt, b, -.92 + .03 * math.sin(6 * t), 5.55, .75, z=lerp(.02, .95, up), look=(.7, .3), wide=1.1 + .3 * (u > .8), brow=.6, tilt=.06 * math.sin(5 * t), arms=(1.4, 1.75 + .3 * abs(math.sin(PI * n_)) * (u < .72)), blink=lt - 2.5)
        LA_.location = (-1.02, 5.95, 0)
        ir = u > .76
        IR.location = (-.20, 5.10, 2.12 + .02 * math.sin(9 * t)) if ir else (0, 0, -30)
        IR.rotation_euler = (.1, 0, -.9)
        PF.put(seg(u, .78, 1.15), (.02, 5.1, 2.25), .5)
        p.put(t, (1.62, 5.05, .02), -.55, 1.5, (-.5, .7), .9, lt - 2.9, .5, tail=.3, nod=-.35)
        dolly(ease(u), (.75, .85, .75), (-.45, 1.05, 2.05), (.45, 6, .85), (.12, 6, 1.75), lerp(25, 24, u), (.05, -.05))
        return {}
    return anim


def s_burrow(S, T):
    """The bank cut open like a cake of cloth: a long sewn tunnel, at its end a room with a bed of leaves; the mother lies curled, her tail pressed up to the belly, two eggs between; over the bank sun and moon change like a spinning coin, ten buttons light up in the earth one after the other."""
    P.air("day54", 1.9)
    er = K.pbr("h_ert", (.25, .125, .045), .95, bump=.9, bscale=14, col2=(.34, .18, .070), cscale=2.2)
    dk = K.pbr("h_erd", (.085, .044, .018), .95, bump=.5, bscale=14)
    hb(er, None, (0, 7.6, -.35), (7, .9, 2.45), bevel=.05)
    for i in range(24):
        x = -5.7 + .5 * i
        ball(FELT((3, 6, 3)[i % 3]), None, (x, 7.0, 2.13 + .04 * math.sin(2 * i)), (.32, .55, .12))
    TN = [(-3.4, 6.66, 1.55), (-2.6, 6.66, 1.15), (-1.7, 6.66, .95), (-.8, 6.66, .98), (.1, 6.66, .92)]
    K.tube("tnl", TN, .24, dk, None)
    ball(dk, None, (1.05, 6.72, .98), (1.18, .10, .68))
    stitches([[(1.05 + 1.24 * math.cos(a), 6.62, .98 + .74 * math.sin(a)) for a in np.linspace(-PI * .93, PI * .93, 40)], [(x, 6.60, z_ + .30) for x, _, z_ in TN[:-1]], [(x, 6.60, z_ - .30) for x, _, z_ in TN[:-1]]], THR(4), .10, .07, .016, .012)
    r = random.Random(8)
    for i in range(46):
        a = r.uniform(0, 6)
        ball(FELT((6, 3, 7, 5)[i % 4]), None, (1.05 + r.uniform(-.85, .85), 6.45 + r.uniform(-.25, .1), .47 + r.uniform(0, .12)), (.13, .035, .022), (0, r.uniform(-.3, .3), a))
    m = Plat()
    ta = ball(K.pbr("h_fd", (.16, .075, .028), .95, bump=1.6, bscale=36), None, (0, 0, 0), (.24, .10, .10))
    E2 = [egg(None, 1.05) for _ in range(2)]
    for i in range(10):
        button(None, (-2.95 + .46 * i, 6.62, .22), .13, 5)
    MB = [(button(None, (-2.95 + .46 * i, 6.57, .22), .11, 1, (PI / 2, 0, 0), 2, glow("h_blt", (.96, .62, .14), .85)), i) for i in range(10)]
    B0 = Vector(MB[0][0].scale)
    SM = K.empty("sun", (2.6, 14, 4.2))
    cyl(glow("h_sn1", (1, .68, .16), .95), SM, (0, -.03, 0), .75, .05, (PI / 2, 0, 0), n=60)
    cyl(glow("h_sn2", (.66, .74, .50), .75), SM, (0, .03, 0), .75, .05, (PI / 2, 0, 0), n=60)
    LI = K.light("POINT", (.7, 5.7, 1.5), 22, (1, .70, .36), .2)
    z = ziad()
    b, TH = burghi()
    keylight(1.3, (0, 1.6, 1.8))

    def anim(t, lt, u):
        br = .02 * math.sin(2.2 * t)
        m.put(t, (.98, 6.35, .60), 1.05, 2.0 * (1 + .3 * br), (-.2, -.5), .30, 9, .1, tail=.1, nod=.30, pitch=-.05)
        for i, e in enumerate(E2):
            e.location = (1.30 + .19 * i, 6.02 - .03 * i, .70 + br * .5)
            e.rotation_euler = (.2, .3 * i, 0)
        ta.location, ta.rotation_euler = (1.46, 6.00 + .02, .56 + br * .4), (0, -.25, .1)
        ta.scale = (.30, .11, .075)
        dy = seg(u, .16, .90) * 10
        SM.rotation_euler = (0, 0, PI * dy)
        for o, i in MB:
            on = dy > i + .5
            o.location.z = .22 if on else -30
            s = 1 + .5 * math.exp(-((dy - i - .7) / .25) ** 2)
            o.scale = B0 * s
        z.location = (-1.55, 7.0, 2.16)
        zi(T, t, z, (.30, -.38, .72, -.3, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=.42, lean=.25, brows=.5, blink=lt - 2.6)
        bu(T, t, lt, b, -2.75, 7.0, .5, z=2.14, look=(.7, -.6), wide=1.1, brow=.6, nod=.25, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.6), blink=lt - 3.2)
        dolly(ease(u), (-1.15, .15, 2.35), (1.05, 1.95, 1.25), (-.55, 6, 1.65), (.85, 6, .92), lerp(23, 27, u), (-.06, .04))
        return {}
    return anim


def s_nap(S, T):
    """The whole shop holds its breath: the hen sleeps on Burghi's head, sunk in like a cap; he may not move, only his eyes wander; Ziad comes on tiptoe and lays a finger on his lips; the hen's snore makes a spool roll."""
    P.air("eve54", 1.6)
    shop(5, 8.8, 109)
    h = bench(1.55, 5.7, .75, .5, .72, 0)
    b, TH = burghi()
    TH.location.z = -30
    hn = Hen()
    SP_ = spool(None, (1.5, 5.4, h + .13), .42, 2, (0, PI / 2, 0))
    BB_ = ball(K.pbr("h_snr", (.62, .74, .42), .05, coat=1., alpha=.35), None, (0, 0, -30), .08)
    z = ziad()
    FT = [K.tube("ftr", [(0, 0, -.06), (0, .01, .0), (0, 0, .08)], .016, FELT(5 + i % 2), None, [.4, 1, .3]) for i in range(4)]
    keylight(1.3, (0, 1.6, 1.7))

    def anim(t, lt, u):
        sn = math.sin(2.4 * t)
        lk = (.8 * math.sin(1.6 * t), .75) if u < .62 else (0, 0)
        bu(T, t, lt, b, -.35, 5.0, 0, z=.02, look=lk, wide=1.35, brow=.9, tilt=.02 * math.sin(1.2 * t), arms=(1.35, 1.35), blink=lt - 2.6)
        hn.put(t, (-.35, 5.02, 1.78 + .012 * sn), .35, 1.35 * (1 + .012 * sn), (0, 0), .02, .05, .1, nod=.45 + .05 * sn, sit=1)
        ph = (.38 * t) % 1
        s = .13 * math.sin(PI * min(1, ph * 1.05)) + 1e-4
        BB_.scale = (s,) * 3
        BB_.location = (-.60 - s * .6, 4.52, 2.18 + s * .7)
        rl = .16 * math.sin(2.4 * t)
        SP_.location.x = 1.5 + rl
        SP_.rotation_euler = (rl / .10, PI / 2, 0)
        g = ease(seg(u, .10, .36))
        k = abs(math.sin(5 * t)) * (0 < g < 1)
        z.location = (lerp(2.55, 1.05, g), lerp(4.6, 4.55, g), .03 * k)
        sh = ease(seg(u, .40, .50))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.26, -.045, sh), lerp(-.22, -.335, sh), lerp(1.0, 1.36, sh), -1.35, .1), 1, yaw=-.55 + .55 * (u > .52), pitch=.02, lean=.10 * (1 - g), brows=.8, blink=lt - 3.2)
        for i, o in enumerate(FT):
            q = (.16 * t + i / 4) % 1
            o.location = (-1.1 + .5 * i + .25 * math.sin(5 * q + i), 4.65 + .1 * i, 2.4 - 2.3 * q)
            o.rotation_euler = (1.0 * math.sin(6 * q + i), .8, i)
        dolly(ease(u), (.55, 1.15, 1.05), (-.15, .85, 1.65), (-.05, 6, 1.05), (.10, 6, 1.42), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim
