"""FILM 52, scene 4: a gas that nobody sees.

Lines: 0 B Ziad! I see no gas at all! | 1 Z because it has no colour... and no smell! | 2 B but the gas in the kitchen smells of bad eggs! | 3 Z this smell is added by man! | 4 B what?! who puts in a bad smell with his own hand? | 5 Z we put it in so that we know... when the gas runs away from us! | 6 B a clever idea! I shall put it on my socks! | 7 Z socks? you have one wheel! | 8 B I have one sock... and its smell is enough!"""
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
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
SOURCES = [(1, 1, "EIA"), (3, 3, "EIA"), (5, 5, "EIA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_look)), dict(t0=w(1) - .3, f=live(s_jar)), dict(t0=w(2) - .3, f=live(s_kitchen)), dict(t0=w(3) - .3, f=live(s_lab)),
            dict(t0=w(4) - .3, f=live(s_pinch)), dict(t0=w(5) - .3, f=live(s_escape)), dict(t0=w(6) - .3, f=live(s_line)), dict(t0=w(7) - .3, f=live(s_wheel)),
            dict(t0=w(8) - .3, f=live(s_sock))]


def s_look(S, T):
    """Burghi searches with a magnifying glass bigger than himself: his eye in it is as big as a cart wheel; he looks at a stone, at the camel's nostril, at us; there is nothing in the air but a sign made of nothing."""
    P.air("dawn52", 1.7)
    dunes(0, 47, (1.2, 34), (-18, 18), .14)
    b = burghi()
    MG = K.empty("mag", (0, 0, 0))
    ring(BRAS(), MG, (0, 0, 0), .50, .045, (PI / 2, 0, 0))
    cyl(K.pbr("f_len", (.70, .72, .50), .03, coat=1., alpha=.10), MG, (0, 0, 0), .49, .02, (PI / 2, 0, 0), n=80)
    cyl(O.WOOD(2), MG, (.42, 0, -.62), .045, .62, (0, -.60, 0), n=30, bevel=.01)
    BE = Eyes(MG, (0, .12, 0), 3.9, .001, lid=None)                     # the eye behind the glass
    for q, w, p, h, li, br in BE.o:
        br.scale = (1e-4,) * 3
    C1 = Camel()
    keylight(1.35, (0, 1.9, 1.8))

    def anim(t, lt, u):
        a, c = ease(seg(u, .30, .42)), ease(seg(u, .66, .78))
        gx = lerp(lerp(-1.4, 1.25, a), -.35, c)
        gy = lerp(lerp(5.0, 5.4, a), 3.55, c)
        gz = lerp(lerp(.70, 1.55, a), 1.42, c)
        bu(T, t, lt, b, gx - .85, gy + .55, lerp(.35, .1, c), z=.02 + .05 * abs(math.sin(9 * t)) * (0 < a < 1 or 0 < c < 1), look=(.7, -.2), wide=1.2, brow=1., tilt=.08 * math.sin(3 * t), arms=(1.7, 1.6), blink=lt - 2.6)
        MG.location, MG.rotation_euler = (gx, gy, gz), (0, .08 * math.sin(3 * t), 0)
        BE.put((.8 * math.sin(3.4 * t), .5 * math.sin(2.3 * t)), 1.2, lt - 2.2, 0)
        for q, w, p, h, li, br in BE.o:
            br.scale = (1e-4,) * 3
            if q < 0:
                w.scale = p.scale = h.scale = (1e-4,) * 3
        C1.put(t, (3.05, 6.4, .02), PI, 1.2, None, -.35 + .2 * a, (-.6 * a, 0), lt - 1.3, .8, .7 + .6 * a, .4)
        dolly(ease(u), (-.75, .45, 1.45), (.10, .55, 1.50), (-.35, 6, 1.10), (.0, 6, 1.35), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_jar(S, T):
    """Ziad with two jars and labels: he shows the first to us: empty; the second: empty; he puts a paper windmill over the open one: it whirls; no colour, nothing to see, and still somebody blows."""
    P.air("stat52", 1.45)
    station(pole=(3.3, 6.9))
    table(.15, 5.3, 1.7, .55, .82, O.WOOD(1))
    gl = K.pbr("f_jar", (.60, .66, .44), .05, coat=1., alpha=.16)
    JR = []
    for x in (-.55, .75):
        E = K.empty("jar", (x, 5.2, .855))
        V.lathe("jar", [(0, 0), (.24, 0), (.26, .05), (.26, .46), (.20, .56), (.20, .62), (.185, .62), (.185, .56)], gl, E, n=70)
        LD = cyl(BRAS(), E, (0, 0, .645), .215, .05, n=60, bevel=.01)
        JR.append((E, LD))
    WM = K.empty("wml", (.75, 5.1, 2.02))
    WF = K.empty("wmf", (0, -.05, 0), WM)
    for i in range(6):
        a = 2 * PI * i / 6
        c, s = math.cos(a), math.sin(a)
        K.mesh("wmb", [(0, 0, 0), (.30 * c, -.02, .30 * s), (.30 * c - .13 * s, -.09, .30 * s + .13 * c), (.12 * c - .10 * s, -.05, .12 * s + .10 * c)], [(0, 1, 2, 3)], (S0.TOM(), MUST(), PETR())[i % 3], WF, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .006
    ball(BRAS(), WF, (0, -.03, 0), .035)
    cyl(O.WOOD(2), WM, (0, .02, -.30), .012, .60, n=12)
    z = B0.ziad()
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        op = ease(seg(u, .38, .48))
        JR[1][1].location = (.42 * op, -.05 * op, .645 + .35 * math.sin(PI * op) - .63 * op)
        JR[0][0].rotation_euler.z = .3 * math.sin(2 * t)
        w = seg(u, .46, 1.0)
        WF.rotation_euler = (0, 26 * w ** 1.6, 0)
        dn = ease(seg(u, .06, .20))
        WM.location = (.75, 5.1, lerp(2.8, 1.98, dn) + .015 * math.sin(20 * t) * (w > 0))
        g = ease(seg(u, .10, .24))
        z.location = (.12, 5.95, .02)
        zi(T, t, z, (lerp(.30, .60, g), lerp(-.19, -.60, g), lerp(.98, 1.45, g), lerp(1.05, -.4, g), .3), (lerp(-.30, -.58, g), lerp(-.19, -.52, g), lerp(.98, 1.18, g), lerp(1.05, .2, g), .3), 1, yaw=.25 * math.sin(1.6 * t), pitch=-.06, tilt=.03, lean=.03, brows=1.0, blink=lt - 2.2)
        dolly(ease(u), (-.55, 1.15, 1.75), (.45, 1.75, 1.55), (.05, 6, 1.45), (.15, 6, 1.48), lerp(26, 29, u), (-.05, .05))
        return {}
    return anim


def s_kitchen(S, T):
    """A small kitchen: an egg on a throne of eggs, green about the gills, waves; its smell crawls over the floor like a cat; the plant on the window sill faints, the clock holds its nose, Burghi climbs on the cupboard."""
    P.air("offi51", 1.6)
    wl = K.pbr("f_kwl", (.40, .33, .13), .9, bump=.3, bscale=20)
    hb(wl, None, (0, 7.6, 2.4), (8, .08, 2.6), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    hb(PETR(), None, (1.35, 7.05, .48), (1.45, .45, .48), bevel=.03)
    hb(IVOR(), None, (1.35, 7.0, .985), (1.50, .50, .03), bevel=.01)
    for x in (.55, 1.35, 2.15):
        hb(OLIV(), None, (x, 6.585, .48), (.36, .02, .38), bevel=.03)
        ball(BRAS(), None, (x + .26, 6.55, .60), .030)
    hb(O.WOOD(1), None, (-2.25, 7.1, .95), (.62, .42, .95), bevel=.03)
    EG = K.empty("egg", (1.25, 6.65, 1.02))
    em = K.pbr("f_egg", (.52, .50, .20), .6, bump=.4, bscale=9, col2=(.36, .40, .12), cscale=2.5)
    V.lathe("egg", [(0, 0), (.16, .04), (.24, .16), (.25, .28), (.19, .44), (.10, .53), (0, .55)], em, EG, n=60)
    ee = Eyes(EG, (0, -.235, .30), .95, .092, lid=em)
    K.tube("egm", [(-.07, -.245, .15), (-.02, -.255, .13), (.03, -.255, .155), (.08, -.245, .135)], .010, INK(), EG)
    HA = [K.tube("ega", [(0, 0, 0)] * 3, .022, em, EG) for _ in range(2)]
    for i in range(7):
        a = PI * i / 6
        V.lathe("eg2", [(0, 0), (.09, .03), (.13, .10), (.10, .22), (0, .29)], IVOR(), None, n=36).location = (1.25 + .46 * math.cos(a), 6.72 - .10 * math.sin(a), 1.015)
    sm = K.pbr("f_sml", (.36, .42, .09), .95, emit=(.40, .50, .08), es=.10, alpha=.42)
    RB = [K.mesh("sml", np.zeros((70 * 5, 3)), OK.grid(70, 5), sm, None) for _ in range(3)]
    S_, V_ = np.meshgrid(np.linspace(0, 1, 70), np.linspace(-1, 1, 5))
    CK = K.empty("clk", (-.45, 7.45, 2.35))
    cyl(BRAS(), CK, (0, 0, 0), .34, .08, (PI / 2, 0, 0), n=80, bevel=.02)
    cyl(IVOR(), CK, (0, -.045, 0), .29, .01, (PI / 2, 0, 0), n=80)
    ce = Eyes(CK, (0, -.07, .07), .72, .085)
    CH = [K.tube("ckh", [(0, 0, 0)] * 3, .018, INK(), CK) for _ in range(2)]
    PT = K.empty("pot", (2.55, 6.75, 1.02))
    V.lathe("pot", [(0, 0), (.10, 0), (.15, .20), (.13, .20), (0, .17)], S0.TOM(), PT, n=40)
    LF = K.tube("lea", [(0, 0, .1 * i) for i in range(5)], .016, OLIV(), PT)
    LV = [ball(OLIV(), PT, (0, 0, 0), (.09, .02, .045)) for _ in range(5)]
    b = burghi()
    keylight(1.35, (0, 2.0, 1.7))

    def anim(t, lt, u):
        EG.location.z = 1.02 + .015 * math.sin(4 * t)
        ee.put((-.4 * math.sin(1.4 * t), -.1), .9, lt - 2.0, -.6)
        for j, o in enumerate(HA):
            q = -1 if j == 0 else 1
            wv = .10 * math.sin(9 * t) * (q > 0)
            A.pts(o, [(q * .23, -.05, .22), (q * .34, -.08, .26 + .10 * (q > 0)), (q * .38 + wv, -.10, .16 + .30 * (q > 0))])
        gr = seg(u, .06, .70)
        for k, o in enumerate(RB):
            s = S_ * gr
            x = 1.1 - 3.2 * s + .16 * np.sin(6 * s + k)
            y = 6.3 - .9 * np.sin(PI * s) - .22 * k
            zt = 1.15 - 1.0 * np.clip(3 * s, 0, 1) ** 1.4 + .15 * np.sin(11 * s - 5 * t + 2 * k) + 1.35 * np.clip((s - .62) / .38, 0, 1) ** 1.5 + .15 * k
            A.put(o, np.stack([x, y, zt + .10 * V_ * np.sin(PI * np.clip(S_, .02, .98)) ** .5], -1).reshape(-1, 3))
        d = ease(seg(u, .20, .40))
        ce.put((.5, -.6), 1.2, .05 if d > .9 else 9, .8)
        for j, o in enumerate(CH):
            q = -1 if j == 0 else 1
            A.pts(o, [(q * .28, -.05, -.14), (q * .24, -.16, -.20 + .02 * d), (q * lerp(.36, .035, d), -.14, lerp(-.42, -.035, d))])
        f = ease(seg(u, .10, .34))
        ps = [(.42 * f * (i / 4) ** 1.5, -.05 * f, .18 + .42 * (i / 4) * (1 - f * .55 * i / 4) - .35 * f * (i / 4) ** 2) for i in range(5)]
        A.pts(LF, ps)
        for i, o in enumerate(LV):
            p = ps[min(4, i)]
            o.location = (p[0] + .06 * (-1) ** i, p[1] - .02, p[2] + .02)
            o.rotation_euler = (0, .5 * (-1) ** i + 1.0 * f, 0)
        c = ease(seg(u, .46, .60))
        bu(T, t, lt, b, lerp(-1.05, -2.25, c), lerp(5.7, 6.95, c), .4, z=lerp(.02, 1.92, c) + .5 * math.sin(PI * c), look=(.6, -.5 * c), wide=1.5, brow=1.2, tilt=.05 * math.sin(4 * t), arms=(2.0 + .3 * c, 1.7), blink=lt - 1.8)
        dolly(ease(u), (.75, .75, 1.55), (-.35, .15, 1.70), (.45, 6, 1.20), (-.05, 6, 1.62), lerp(26, 22, u), (.05, -.05))
        return {}
    return anim


def s_lab(S, T):
    """A pipe as long as a street; bubbles of gas roll through it on a belt; Ziad in a doorman's place puts one drop of something green on each head out of a tiny perfume bottle; the bubbles wrinkle, look at themselves, go on, offended."""
    P.air("film52", 1.6)
    hb(K.pbr("f_pla", (.46, .33, .145), .9, bump=.4, bscale=20), None, (0, 8.0, 2.4), (9, .08, 2.6), bevel=0)
    hb(TILE(), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    gp = K.pbr("f_pip", (.62, .62, .40), .05, coat=1., alpha=.12)
    o = cyl(gp, None, (0, 6.0, 1.05), .46, 13, (0, PI / 2, 0), n=90, bevel=0)
    for x in (-3.4, -.8, 2.6):
        ring(BRAS(), None, (x, 6.0, 1.05), .47, .045, (0, PI / 2, 0))
        hb(LEATHER(), None, (x, 6.0, .29), (.07, .30, .30), bevel=.02)
    cyl(BRAS(), None, (.55, 5.9, 1.58), .10, .20, n=40)
    ring(BRAS(), None, (.55, 5.9, 1.68), .105, .02)
    gm = [K.pbr("f_gb%d" % i, c, .15, emit=c, es=.20, coat=1.) for i, c in enumerate(((.44, .46, .20), (.40, .46, .10)))]
    G_ = []
    for i in range(12):
        E = K.empty("gas", (0, 0, 0))
        a = ball(gm[0], E, (0, 0, 0), .30)
        c = ball(gm[1], E, (0, 0, 0), .302)
        e = Eyes(E, (0, -.265, .05), .85, .088)
        MO = K.tube("gmo", [(-.07, -.285, -.09), (0, -.295, -.09), (.07, -.285, -.09)], .010, INK(), E)
        st_ = [K.tube("stk", [(.08 * (j - 1), -.05, .30), (.08 * (j - 1) + .03, -.05, .38), (.08 * (j - 1) - .03, -.05, .46), (.08 * (j - 1), -.05, .54)], .009, OLIV(), E) for j in range(3)]
        G_.append((E, a, c, e, MO, st_, i))
    FL_ = K.empty("fla", (0, 0, 0))
    ball(OLIV(), FL_, (0, 0, 0), (.085, .06, .085))
    cyl(BRAS(), FL_, (0, 0, .105), .028, .06, n=24)
    ball(S0.TOM(), FL_, (.10, 0, .125), (.055, .040, .040))
    DR = ball(OLIV(), None, (0, 0, -30), .03)
    z = B0.ziad()
    z.scale = (.95,) * 3
    keylight(1.35, (0, 2.0, 1.7))
    o.visible_shadow = False

    def anim(t, lt, u):
        per = .95
        for E, a, c, e, MO, st_, i in G_:
            q = (t / per + i) % 12
            f = q % 1
            step = int(q) + ease(min(1, f / .45))
            x = 4.6 - .82 * step
            E.location = (x, 5.9, .95 + .10 * abs(math.sin(PI * min(1, f / .45))))
            on = x < .42 or (x < .60 and f > .72)
            a.scale = (.30 if not on else 1e-4,) * 3
            c.scale = (.30 if on else 1e-4,) * 3
            e.put((-.5, .1) if not on else (-.1, -.6), 1.0 if not on else .75, t + .9 * i, .4 if not on else -1.0)
            g = -1 if on else 1
            A.pts(MO, [(-.075, -.285, -.10 + .02 * g), (0, -.297, -.10 - .015 * g), (.075, -.285, -.10 + .02 * g)])
            for j, s in enumerate(st_):
                s.scale = (1, 1, 1) if on else (1e-4,) * 3
                s.location.x = .015 * math.sin(6 * t + j)
        f = (t / per) % 1
        e = seg(f, .50, .74)
        DR.location = (.55, 5.86, lerp(1.98, 1.36, e ** 2)) if 0 < e < 1 else (0, 0, -30)
        sq = math.sin(PI * seg(f, .42, .62))
        z.location = (1.25, 6.85, .55)
        hb_ = (-.62, -.72, 1.36 + .02 * sq)
        zi(T, t, z, (.30, -.24, 1.02, .8, .3), hb_ + (-.2, .2), 1, yaw=-.35, pitch=-.14, lean=.05, brows=.9, blink=lt - 2.0)
        FL_.location, FL_.rotation_euler = (.58, 6.0, 2.06 - .02 * sq), (0, PI - .35, 0)
        dolly(ease(u), (.95, .55, 1.65), (-.65, .35, 1.75), (.75, 6, 1.45), (.05, 6, 1.40), lerp(25, 24, u), (.05, -.05))
        return {}
    return anim


def s_pinch(S, T):
    """Burghi with a clothes peg as big as a crocodile on his face; he holds his cup of tea against the light; the whole station: camel, spider, egg in a line, all with pegs; they turn their heads to somebody off the picture."""
    P.air("stat52", 1.45)
    station(pole=(-3.5, 6.9))
    b = burghi()
    H_ = bpy.data.objects["b_head"]

    def peg(par, s, loc):
        E = K.empty("peg", loc, par)
        E.scale = (s,) * 3
        for q in (-1, 1):
            hb(O.WOOD(2), E, (q * .045, -.16, .03 * 0), (.028, .22, .040), (0, 0, q * .10), bevel=.008)
        ring(STEEL(), E, (0, -.16, 0), .055, .010)
        return E
    peg(H_, 1.25, (0, -.27, -.02))
    C1 = Camel()
    peg(C1.H, .85, (.33, 0, -.01)).rotation_euler = (0, 0, PI / 2)
    f = tashman(.92)
    peg(f.H, .9, (0, -.26, .13))
    EG = K.empty("egg", (2.55, 5.35, .0))
    em = K.pbr("f_egg", (.52, .50, .20), .6, bump=.4, bscale=9, col2=(.36, .40, .12), cscale=2.5)
    V.lathe("egg", [(0, 0), (.16, .04), (.24, .16), (.25, .28), (.19, .44), (.10, .53), (0, .55)], em, EG, n=60)
    ee = Eyes(EG, (0, -.235, .32), .95, .092, lid=em)
    peg(EG, .72, (0, -.24, .19))
    keylight(1.45, (0, 2.0, 1.7))

    def anim(t, lt, u):
        tr = ease(seg(u, .55, .66))
        bu(T, t, lt, b, -1.35, 4.9, lerp(.05, .55, tr), z=.02, look=(lerp(0, .7, tr), .1), wide=1.55, brow=1.4, tilt=.08 * math.sin(3 * t) - .1 * tr, arms=(lerp(1.7, 2.15, seg(u, .1, .2)) + .05 * math.sin(9 * t), 2.0), blink=lt - 1.7)
        C1.put(t, (1.25, 7.0, .02), PI, 1.15, None, .15 + .15 * tr, (lerp(.2, -.9, tr), 0), lt - 2.2, 0, 1.1, .6)
        f.R.location = (.45, 5.7, .02)
        f.pose(t, look=(lerp(-.4, .8, tr), 0), wide=1.0, brow=1.0, yaw=lerp(-.2, .55, tr), tilt=.04 * math.sin(2 * t), blink=lt - 2.6)
        EG.location.z = .02 + .10 * abs(math.sin(5 * t)) * (u > .66)
        EG.rotation_euler = (0, .10 * math.sin(5 * t), lerp(0, .6, tr))
        ee.put((.6 * tr, .2), 1.2, lt - 1.4, .5)
        dolly(ease(u), (-1.15, 2.3, 1.45), (.10, .35, 1.50), (-1.25, 5, 1.28), (.35, 6, 1.18), lerp(28, 24, u), (-.05, .05))
        return {}
    return anim


def s_escape(S, T):
    """Night in the kitchen: a bubble of gas climbs out of the stove on tiptoe with a small bundle; behind it a green trail of smell; a bell nose on the wall wakes, sniffs, rings; lamps go on; the bubble stands in the light with raised hands."""
    P.air("moon52", 1.35)
    wl = K.pbr("f_kwn", (.17, .19, .105), .9, bump=.3, bscale=20)
    hb(wl, None, (0, 7.6, 2.4), (8, .08, 2.6), bevel=0)
    hb(O.WOOD(1), None, (0, 5, -.06), (9, 4, .05), bevel=0)
    hb(IVOR(), None, (2.25, 7.0, .60), (.72, .50, .60), bevel=.05)
    hb(INK(), None, (2.25, 6.49, .52), (.46, .02, .30), bevel=.03)
    for x in (1.95, 2.55):
        ring(LEATHER(), None, (x, 6.9, 1.225), .17, .028)
        cyl(BRAS(), None, (x - .05, 6.48, 1.02), .05, .05, (PI / 2, 0, 0), n=30)
    gm = K.pbr("f_gb1", (.40, .46, .10), .15, emit=(.40, .46, .10), es=.25, coat=1.)
    E = K.empty("gas", (0, 0, 0))
    ball(gm, E, (0, 0, .38), (.30, .28, .30))
    e = Eyes(E, (0, -.255, .44), .90, .09)
    LG = [K.tube("gle", [(0, 0, 0)] * 3, .022, gm, E) for _ in range(4)]
    BN = K.empty("bun", (0, 0, 0))
    ball(S0.TOM(), BN, (.20, 0, .36), .115)
    cyl(O.WOOD(2), BN, (.0, 0, .20), .013, .60, (0, .72, 0), n=12)
    sm = K.pbr("f_sml", (.36, .42, .09), .95, emit=(.40, .50, .08), es=.16, alpha=.42)
    RB = K.mesh("sml", np.zeros((90 * 5, 3)), OK.grid(90, 5), sm, None)
    S_, V_ = np.meshgrid(np.linspace(0, 1, 90), np.linspace(-1, 1, 5))
    NS = K.empty("nos", (-1.65, 7.35, 1.95))                                 # the alarm: a brass nose with a bell
    cyl(BRAS(), NS, (0, .12, 0), .40, .10, (PI / 2, 0, 0), n=70, bevel=.02)
    nz = [ball(BRAS(), NS, (0, -.10, .08), (.115, .13, .20)), ball(BRAS(), NS, (0, -.20, -.10), (.13, .14, .115)), ball(BRAS(), NS, (-.13, -.12, -.12), (.08, .09, .075)), ball(BRAS(), NS, (.13, -.12, -.12), (.08, .09, .075))]
    ne = Eyes(NS, (0, -.02, .27), .85, .13, lid=BRAS())
    BL = K.empty("bel", (0, 0, .52), NS)
    V.lathe("bel", [(.17, 0), (.145, .05), (.11, .17), (.05, .23), (0, .235)], S0.TOM(), BL, n=50)
    SP_ = K.light("SPOT", (.1, 2.5, 4.6), 0, (1, .84, .52), .12, (.35, 5.7, 0), None, 32, .3)
    RL_ = K.light("POINT", (-1.65, 6.6, 2.6), 0, (1, .50, .14), .1)
    b = burghi()
    keylight(1.0, (0, 2.0, 1.7))

    def anim(t, lt, u):
        g = seg(u, .02, .60)
        caught = u > .66
        x = lerp(2.15, .35, g)
        st = 11 * t if g < 1 else 0
        E.location = (x, 5.8, .03 + .05 * abs(math.sin(st)))
        e.put((-.7, .1) if u < .6 else (.0, .4), 1.0 + .6 * (u > .6), 9 if u > .6 else lt - 1.2, .2 + .9 * (u > .6))
        up = ease(seg(u, .66, .72))
        for j, o in enumerate(LG):
            q = -1 if j % 2 == 0 else 1
            if j < 2:
                w = .10 * math.sin(st + (0 if q < 0 else PI))
                A.pts(o, [(q * .10, -.02, .14), (q * .11 + .5 * w, -.05, .06), (q * .12 + w, -.09, .015 + max(0, .5 * w))])
            else:
                A.pts(o, [(q * .27, -.05, .38), (q * .38, -.10, lerp(.34, .52, up)), (q * lerp(.28, .36, up), -.22, lerp(.40, .78 + .03 * math.sin(25 * t), up))])
        d = seg(u, .66, .76)
        BN.location = (x + .15 + .25 * d, 5.75, .30 - .28 * d ** 2)
        BN.rotation_euler = (0, 1.4 * d, 0)
        s = S_ * max(.02, g)
        A.put(RB, np.stack([lerp(2.25, .7, 0) + (x + .35 - 2.25) * S_, 5.95 + .12 * np.sin(8 * s + t), .62 + .14 * np.sin(14 * s - 4 * t) + .09 * V_ + .25 * np.clip((s - .5) * 0, 0, 1)], -1).reshape(-1, 3))
        sn = seg(u, .34, .58)
        rg = u > .60
        q = .10 * math.sin(26 * t) * (0 < sn < 1)
        for i, o in enumerate(nz):
            o.rotation_euler = (0, q * (1 if i < 2 else 2), 0)
        NS.rotation_euler = (0, .10 * math.sin(30 * t) * rg, 0)
        BL.rotation_euler = (0, .7 * math.sin(27 * t) * rg, 0)
        ne.put((.7, -.6), 1.3 if sn > 0 else .4, .05 if sn == 0 else 9, .7)
        SP_.data.energy = 1500 * seg(u, .62, .65)
        RL_.data.energy = 300 * rg * (.5 + .5 * math.sin(16 * t))
        k = ease(seg(u, .70, .84))
        bu(T, t, lt, b, lerp(-4.4, -1.35, k), 5.5, .5, z=.02 + .06 * abs(math.sin(9 * t)) * (k < 1), look=(.7, -.2), wide=1.4, brow=1.2, arms=(2.1, 1.7), blink=9)
        dolly(ease(u), (.75, .65, 1.45), (-.35, .55, 1.50), (.65, 6, 1.05), (-.15, 6, 1.15), lerp(26, 25, u), (.05, -.05))
        return {}
    return anim


def s_line(S, T):
    """A washing line between two palms: one, two, three, nine, forty socks of all colours; Burghi runs along under them with a watering can of green smell; behind him the socks go stiff, and flies in little fire helmets arrive."""
    P.air("dawn52", 1.75)
    dunes(0, 48, (1.2, 34), (-18, 18), .14)
    for x, i in ((-3.5, 1), (3.6, 2)):
        palm(None, (x, 6.9, 0), 2.5, -.10 if x > 0 else .10, i)
    LI = K.tube("lin", [(-3.4 + 7 * i / 8, 6.6, 2.15 - .35 * math.sin(PI * i / 8)) for i in range(9)], .012, LEATHER(), None)
    del LI
    cs = (S0.TOM(), MUST(), PETR(), IVOR(), OLIV(), LAVA())
    SK_ = []
    for i in range(11):
        s = (i + .7) / 11.4
        E = K.empty("sok", (-3.4 + 7 * s, 6.55, 2.15 - .35 * math.sin(PI * s)))
        K.tube("sok", [(0, 0, 0), (0, 0, -.26), (.02, 0, -.40), (.16, 0, -.50), (.27, 0, -.51)], .088, cs[i % 6], E, [1., .95, 1.05, .95, .75])
        ring(cs[(i + 2) % 6], E, (0, 0, -.02), .085, .022)
        ring(cs[(i + 3) % 6], E, (0, 0, -.15), .088, .016)
        for q in (-1, 1):
            hb(O.WOOD(2), E, (q * .055, -.02, .05), (.012, .02, .060), bevel=.004)
        SK_.append((E, s))
    sm = K.pbr("f_sml", (.36, .42, .09), .95, emit=(.40, .50, .08), es=.10, alpha=.42)
    WV = [(K.tube("wvy", [(0, 0, .1 * j) for j in range(6)], .016, sm, None), i) for i in range(11)]
    b = burghi()
    CN = K.empty("can", (0, 0, 0))
    cyl(OLIV(), CN, (0, 0, 0), .15, .28, n=50, bevel=.02)
    K.tube("can", [(.13, 0, -.06), (.30, 0, .04), (.42, 0, .17)], .030, OLIV(), CN)
    DP = [(ball(sm, None, (0, 0, -30), .03), i / 20, (i * .618) % 1) for i in range(20)]
    FY = []
    for i in range(7):
        E = K.empty("fly", (0, 0, 0))
        ball(INK(), E, (0, 0, 0), (.050, .036, .036))
        for q in (-1, 1):
            ball(K.pbr("f_wng", (.75, .70, .45), .2, alpha=.45), E, (-.01, q * .045, .045), (.040, .030, .008), (q * .5, 0, 0))
        ball(RED(), E, (.045, 0, .030), (.034, .032, .026))
        FY.append((E, i))
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        x = lerp(-3.1, 2.4, seg(u, .06, .78))
        for E, s in SK_:
            wet = ease(seg((x + .55 - E.location.x), -.1, .5))
            E.rotation_euler = (.25 * math.sin(3 * t + 7 * s) * (1 - wet), (.16 * math.sin(2.4 * t + 5 * s)) * (1 - wet) + .55 * wet * (1 if s > .5 else 1), .4 * math.sin(2 * t + 9 * s) * (1 - wet))
        for o, i in WV:
            E, s = SK_[i]
            wet = seg((x - E.location.x), .3, 1.1)
            A.pts(o, [(E.location.x + .25 + .05 * math.sin(6 * j * .5 + 5 * t + i), 6.45, E.location.z - .35 + .11 * j * wet) for j in range(6)] if wet > 0 else [(0, 0, -30 - .1 * j) for j in range(6)])
        bu(T, t, lt, b, x, 5.75, .85, z=.02 + .07 * abs(math.sin(10 * t)), look=(.6, .6), wide=1.4, brow=1.0, tilt=.07 * math.sin(10 * t), arms=(2.35, 1.8), blink=lt - 2.4)
        n = Vector((x + .55, 5.6, 1.50))
        CN.location, CN.rotation_euler = n, (0, .25 + .1 * math.sin(10 * t), .3)
        for o, f, c in DP:
            e = (2.2 * t + f) % 1
            o.location = n + Vector((.36 + .28 * e + .10 * (c - .5), .1 + .8 * e, .22 + .85 * e - 1.1 * e * e)) if .06 < u < .80 else (0, 0, -30)
            o.scale = (.026,) * 3
        k = ease(seg(u, .60, .85))
        for E, i in FY:
            a = 2 * PI * i / 7 + 3.2 * t
            E.location = Vector((-4.8, 5.5, 3.0)).lerp(Vector((-1.7 + 1.2 * math.cos(a), 5.9 + .3 * math.sin(a), 1.75 + .35 * math.sin(1.7 * a))), k)
            E.rotation_euler = (0, .2 * math.sin(9 * t), a + PI / 2 if k == 1 else 0)
        dolly(ease(u), (-1.35, .25, 1.25), (.45, .15, 1.35), (-1.0, 6, 1.45), (.10, 6, 1.45), lerp(24, 21, u), (.05, -.05))
        return {}
    return anim


def s_wheel(S, T):
    """Ziad bends down, lifts the hem of the smoke: one wheel, nothing else; he counts on a chalk board: feet 0, wheel 1; Burghi looks at himself as if for the first time, rolls backwards and forwards."""
    P.air("dawn52", 1.75)
    dunes(0, 49, (1.2, 34), (-18, 18), .14)
    z, b = B0.ziad(), burghi()
    TP = K.empty("tap", (0, 0, 0))
    ring(MUST(), TP, (0, 0, 0), .30, .018, (PI / 2, 0, 0))
    SH = [K.empty("sho", (0, 0, 0)) for _ in range(5)]
    for i, E in enumerate(SH):
        m = (S0.TOM(), MUST(), PETR(), OLIV(), LEATHER())[i]
        K.tube("sho", [(-.12, 0, .06), (.05, 0, .06), (.20, 0, .045)], .062, m, E, [1, 1.1, .9])
        hb(INK(), E, (.04, 0, .008), (.18, .062, .012), bevel=.006)
        ring(IVOR(), E, (-.11, 0, .12), .05, .014)
    keylight(1.4, (0, 1.9, 1.7))

    def anim(t, lt, u):
        dn = ease(seg(u, .06, .20)) * (1 - ease(seg(u, .70, .84)))
        z.location = (-.80, 5.3, .02 - .16 * dn)
        zi(T, t, z, (lerp(.30, .62, dn), lerp(-.19, -.50, dn), lerp(.98, .72, dn), lerp(1.05, .6, dn), .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.30 * dn, lean=.24 * dn, brows=lerp(1.0, .2, dn), blink=lt - 2.2)
        r = .22 * math.sin(4.4 * t) * seg(u, .30, .36)
        bu(T, t, lt, b, .85 + r, 5.35, -.25 + .8 * r, z=.02, look=(-.1, -.9 + 1.2 * ease(seg(u, .74, .84))), wide=1.55, brow=1.0, tilt=-.35 * r + .12, nod=.18, arms=(2.0 + r, 2.0 - r), blink=lt - 1.5)
        TP.location = (.85 + r, 4.95, .22)
        TP.rotation_euler = (0, 5 * r, 0)
        TP.scale = (ease(seg(u, .16, .24)) + .001,) * 3
        for i, E in enumerate(SH):
            q = seg(u, .28 + .08 * i, .50 + .08 * i)
            E.location = (lerp(3.6, -3.8, q), 4.55 + .12 * (i % 2), .02 + .30 * abs(math.sin(PI * q * 4)))
            E.rotation_euler = (0, .4 * math.sin(PI * q * 8), PI)
        dolly(ease(u), (.65, .85, .85), (-.35, .95, 1.35), (.25, 6, .75), (.0, 6, 1.18), lerp(25, 27, u), (-.05, .05))
        return {}
    return anim


def s_sock(S, T):
    """Burghi pulls it out: one sock, striped, so stiff that it stands on its own; he sets it down; flowers lie down, the camel topples slowly on its side, the sun goes behind a dune by itself; the sock bows."""
    P.air("dusk51", 1.85)
    h = dunes(0, 50, (1.2, 34), (-18, 18), .16)
    b = burghi()
    SO = K.empty("sok", (0, 0, 0))
    K.tube("sok", [(0, 0, .84), (0, 0, .50), (.02, 0, .20), (.16, 0, .09), (.36, 0, .085)], .135, MUST(), SO, [1., .95, 1.08, .95, .78])
    for i in range(4):
        ring((S0.TOM(), PETR())[i % 2], SO, (.0, 0, .78 - .13 * i), .137 - .002 * i, .026)
    se = Eyes(SO, (.04, -.15, .56), .80, .085)
    K.tube("som", [(-.03, -.155, .36), (.05, -.165, .33), (.13, -.155, .36)], .011, INK(), SO)
    sm = K.pbr("f_sml", (.36, .42, .09), .95, emit=(.40, .50, .08), es=.12, alpha=.42)
    WV = [(K.tube("wvy", [(0, 0, .1 * j) for j in range(8)], .020, sm, None), i) for i in range(6)]
    C1 = Camel()
    SU = ball(glow("f_sun", (1, .56, .14), 1.4), None, (3.4, 30, 3.8), 1.8)
    FW = []
    for i in range(9):
        E = K.empty("flw", (-.6 + .42 * i + .1 * math.sin(4 * i), 6.4 + .45 * (i % 3), 0))
        E.location.z = float(h(E.location.x, E.location.y))
        K.tube("flw", [(0, 0, 0), (.02, 0, .18), (0, 0, .36)], .012, OLIV(), E)
        for j in range(6):
            ball((MUST(), S0.TOM(), LAVA())[i % 3], E, (.055 * math.cos(1.05 * j), -.01, .38 + .055 * math.sin(1.05 * j)), .032)
        ball(LEATHER(), E, (0, -.03, .38), .032)
        FW.append((E, i))
    keylight(1.35, (0, 1.9, 1.7))

    def anim(t, lt, u):
        p = ease(seg(u, .06, .22))
        d = ease(seg(u, .30, .42))
        bu(T, t, lt, b, -1.55, 5.3, .35, z=.02 + .04 * abs(math.sin(7 * t)) * (u < .3), look=(.7, .2 - .5 * d), wide=1.35, brow=1.0, tilt=.05 * math.sin(4 * t), arms=(lerp(1.6, 2.4, p) - .55 * d, 1.6 + .8 * seg(u, .6, .7)), blink=lt - 2.0)
        bw = ease(seg(u, .80, .88)) * (1 - ease(seg(u, .94, 1.0)))
        SO.location = (lerp(-1.02, .10, d), lerp(5.05, 4.95, d), lerp(lerp(.45, 1.15, p), .03, d) + .35 * math.sin(PI * d))
        SO.rotation_euler = (0, .10 * math.sin(20 * t) * (d < 1) + .55 * bw, lerp(-.3, .15, d))
        se.put((.0, .1), 1.1 if d == 1 else .5, lt - 1.4 if d == 1 else .05, .2)
        for o, i in WV:
            a = 2 * PI * i / 6
            q = seg(u, .36 + .04 * i, .70 + .04 * i)
            A.pts(o, [(.15 + (.35 + 1.9 * q * j / 7) * math.cos(a) * (1 + 0 * j), 5.0 + (.2 + .8 * q * j / 7) * math.sin(a), .75 + .10 * math.sin(1.3 * j - 6 * t + i) + .30 * q * j / 7) for j in range(8)] if q > 0 else [(0, 0, -30 - .1 * j) for j in range(8)])
        fl = ease(seg(u, .56, .80)) ** 2
        C1.put(t, (2.55, 7.4, float(h(2.55, 7.4)) + .15 * fl), PI, 1.15, None, .3 * (1 - fl), (.3, .1), .05 if fl > .9 else 9, 0, 1.3 - .7 * fl, .8)
        C1.E.rotation_euler = (1.45 * fl, 0, PI)
        for E, i in FW:
            k = ease(seg(u, .44 + .03 * i, .56 + .03 * i))
            E.rotation_euler = (0, 1.45 * k * (1 if i > 1 else -1), 0)
        SU.location = (3.4, 30, lerp(4.0, -2.2, ease(seg(u, .70, .98))))
        dolly(ease(u), (-.85, .55, 1.25), (.15, .85, 1.35), (-.55, 6, 1.15), (.35, 6, 1.02), lerp(25, 26, u), (-.05, .05))
        return {}
    return anim
