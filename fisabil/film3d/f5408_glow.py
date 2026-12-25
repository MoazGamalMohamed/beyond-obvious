"""FILM 54, scene 8: a coat that glows

Lines: 0 B this is an otter, and he wants his coat! | 1 Z put your hand on the fur, how many layers do you find? | 2 B two layers! one long, and under it one soft! | 3 Z so he stays warm in cold water! | 4 B and the otter has the same! whom do we believe? | 5 Z give me this strange lamp, and look! | 6 B it glows like a star, and its colour is green! | 7 Z this is light we cannot see, and his fur turns it into light we see! | 8 B and nobody knows why?! I want this coat!"""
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
SOURCES = [(2, 2, "EarthSky"), (6, 6, "Live Science"), (7, 7, "EarthSky")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_fitting)), dict(t0=w(1) - .3, f=live(s_forest)), dict(t0=w(2) - .3, f=live(s_layers)), dict(t0=w(3) - .3, f=live(s_ice)),
            dict(t0=w(4) - .3, f=live(s_twins)), dict(t0=w(5) - .3, f=live(s_lamp)), dict(t0=w(6) - .3, f=live(s_glow)), dict(t0=w(7) - .3, f=live(s_turn)),
            dict(t0=w(8) - .3, f=live(s_wish))]


def s_fitting(S, T):
    """The otter poses before a three-winged mirror, turns like a prince, strokes his whiskers; he taps the counter with a claw; on the hanger beside him hangs an empty tag; Burghi runs round him with the tape measure and gets himself wound up in it."""
    P.air("shop54", 1.8)
    shop(4, 8.6, 81)
    E = K.empty("mir", (.85, 7.1, 0))
    for k, (x, a) in enumerate(((-1.0, .55), (0, 0), (1.0, -.55))):
        e = K.empty("mrw", (x, -.25 * abs(k - 1), 0), E)
        e.rotation_euler = (0, 0, a)
        hb(O.WOOD(1), e, (0, 0, 1.35), (.50, .045, 1.25), bevel=.04)
        hb(K.pbr("h_mrr", (.62, .66, .50), .04, metal=1.), e, (0, -.05, 1.35), (.42, .008, 1.15), bevel=0)
    V.lathe("std", [(0, 0), (.62, 0), (.62, .05), (.55, .16), (0, .16)], O.WOOD(1), None, n=70).location = (.85, 5.75, 0)
    ot = Otter()
    hb(FELT(0), ot.E, (0, -.17, .765), (.05, .02, .03), bevel=.01)
    for q in (-1, 1):
        K.mesh("bow", [(0, -.18, .765), (q * .10, -.17, .81), (q * .10, -.17, .72)], [(0, 1, 2)], FELT(0), ot.E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
    b, TH = burghi()
    TP = ribbon("tpe", [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 5, 70)], .06)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        tw = .55 * math.sin(1.9 * t)
        st = .5 + .5 * math.sin(8 * t)
        ot.put(t, (.85, 5.75, .16), tw, 1.45, (.5 * math.sin(1.3 * t), .3), .72, lt - 2.5, -.5, yaw=-.4 * tw, nod=-.14, tilt=.04 * math.sin(2 * t), a=(.30, -.24, .92 + .04 * st) if u > .45 else (.18, -.22, .55), b=(-.18, -.20, .50))
        k = ease(seg(u, .04, .62))
        a = lerp(PI * 1.05, -1.15 * PI, k)
        cc = Vector((lerp(.85 + 1.35 * math.cos(a), -.60, ease(seg(u, .60, .70))), lerp(5.75 + .85 * math.sin(a), 5.25, ease(seg(u, .60, .70))), 0))
        run = 0 < k < 1
        sp = 9 * ease(seg(u, .66, .92))
        bu(T, t, lt, b, cc.x, cc.y, (math.atan2(math.sin(a), -math.cos(a) * .6) if run else .3) + sp, z=.02 + .03 * abs(math.sin(13 * t)) * run, look=(.5, .2), wide=1.2 + .3 * (u > .66), brow=.6, tilt=.12 * run + .05 * math.sin(9 * t) * (u > .7), arms=(1.6, 1.8) if u < .7 else (.5, .5), blink=lt - 2.1)
        wr = ease(seg(u, .62, .92))
        V_ = []
        for i in range(70):
            f = i / 69
            g1 = Vector((.85 + .50 * math.cos(a - 5.5 * f), 5.75 + .42 * math.sin(a - 5.5 * f), 1.0 - .35 * f + .04 * math.sin(9 * f + 5 * t)))
            g2 = Vector((cc.x + .40 * math.cos(18 * f + sp), cc.y + .36 * math.sin(18 * f + sp), .45 + .62 * f))
            q = g1.lerp(g2, wr)
            V_ += [tuple(q - Vector((0, 0, .03))), tuple(q + Vector((0, 0, .03)))]
        A.put(TP, np.array(V_))
        dolly(ease(u), (-.85, .85, 1.35), (.35, 1.25, 1.65), (.25, 6, 1.32), (.10, 6, 1.28), lerp(22, 25, u), (.05, -.05))
        return {}
    return anim


def _fur(n, x, y, z, h_, m, seed, w=(.03, .05), lean=.35):
    """A thicket of hairs, n of them, in one mesh; returns (object, base array, heights 0..1 per vertex)."""
    r = random.Random(seed)
    v, f, s_ = [], [], []
    for i in range(n):
        a, b = r.uniform(*x), r.uniform(*y)
        zz = z(a, b)
        l_, w_, d, e = r.uniform(*h_), r.uniform(*w), r.uniform(-lean, lean), r.uniform(-.2, .2)
        k = len(v)
        for s, q in ((0, 1.), (.35, .95), (.7, .65), (1, .04)):
            c = (a + d * s * s, b + e * s * s, zz + l_ * s)
            v += [(c[0] - w_ * q, c[1], c[2]), (c[0] + w_ * q, c[1], c[2])]
            s_ += [s, s]
        f += [(k + 2 * j, k + 2 * j + 1, k + 2 * j + 3, k + 2 * j + 2) for j in range(3)]
    return K.mesh("hai", v, f, m, None), np.array(v), np.array(s_)


def s_forest(S, T):
    """Inside the fur, as in a wood: brown trunks as thick as arms, between them fine golden undergrowth; Ziad with a lantern bends the hairs apart like reeds; from above comes Burghi's giant hand down through the tops like a crane and feels about: hello?"""
    P.air("eve54", 1.6)
    h = patch(-.05, 82, amp=.25, flat=9, cols=(5, 7, 5, 0, 5, 7), seams=False)
    fm = [K.pbr("h_fr%d" % i, c, .85, bump=.5, bscale=30) for i, c in enumerate(((.24, .125, .048), (.32, .18, .070), (.17, .088, .036)))]
    r = random.Random(8)
    TR = []
    for i in range(64):
        x, y = r.uniform(-6, 6), r.uniform(4.6, 13)
        if abs(x) < 1.7 and y < 6.4:
            continue
        w = r.uniform(.07, .13)
        l_ = r.uniform(-.4, .4)
        TR.append(K.tube("trk", [(x, y, -.2), (x + .1 * l_, y, 1.8), (x + .5 * l_, y, 3.8), (x + 1.2 * l_, y, 5.8), (x + 2.2 * l_, y, 7.5)], w, fm[i % 3], None, [1.2, 1.05, 1, .8, .5]))
    un = [K.pbr("h_und%d" % i, c, .9) for i, c in enumerate(((.56, .36, .13), (.44, .26, .09)))]
    UN = [_fur(700, (-6, 6), (3.8, 11), lambda a, b: float(h(np.float64(a), np.float64(b))), (.35, .85), un[i], 5 + i, (.012, .022), .25) for i in range(2)]
    z = ziad()
    LT = K.empty("ltn", (0, 0, 0))
    cyl(glow("h_win", (.98, .82, .42), .85), LT, (0, 0, 0), .055, .13, n=30)
    for z_ in (-.075, .075):
        cyl(BRAS(), LT, (0, 0, z_), .072, .02, n=30)
    ring(BRAS(), LT, (0, 0, .12), .04, .007, (PI / 2, 0, 0))
    LI = K.light("POINT", (0, 0, 1), 60, (1, .72, .38), .08)
    HN = K.empty("hnd", (0, 0, 0))
    wh = K.pbr("h_hnd", (.74, .68, .52), .35, coat=.8)
    og = K.pbr("h_hno", (.72, .26, .10), .35, coat=.8)
    ball(wh, HN, (0, 0, 0), (.62, .42, .50))
    cyl(og, HN, (0, 0, .62), .36, .34, n=60)
    cyl(STEEL(), HN, (0, 0, 2.3), .20, 3.2, n=40)
    FG = []
    for i in range(3):
        a = -.9 + .9 * i
        FG.append((i, K.tube("fng", [(0, 0, 0), (0, 0, -.1), (0, 0, -.2)], .17, wh, HN, [1.1, 1, .8]), a))
    keylight(1.2, (0, 5, 1.6))

    def anim(t, lt, u):
        g = seg(u, .0, .55)
        st = abs(math.sin(6 * t)) * (g < 1)
        x = lerp(-1.65, .15, g)
        z.location = (x, 5.35, .02 + .03 * st)
        z.rotation_euler = (0, 0, .75 * (1 - ease(seg(u, .5, .6))))
        dn = ease(seg(u, .42, .66))
        zi(T, t, z, (.46, -.34, 1.28 + .05 * math.sin(3 * t), -.7, .2), (-.52, -.26, 1.22, -.3, .5) if u < .6 else (-.30, -.19, .98, 1.05, .35), 1, yaw=.25 - .55 * dn, pitch=.05 - .20 * dn, brows=.6 + .4 * dn, blink=lt - 2.9)
        LT.location = z.matrix_basis @ Vector((.46, -.40, 1.12))
        LI.location = Vector(LT.location) + Vector((0, -.1, .15))
        for i, (o, b_, s_) in enumerate(UN):
            w = b_.copy()
            d = b_[:, 0] - x
            w[:, 0] += s_ ** 2 * (.05 * np.sin(1.6 * t + b_[:, 1] + i) + .35 * np.sign(d) * np.exp(-(d / .6) ** 2) * (np.abs(b_[:, 1] - 5.2) < 1.0))
            A.put(o, w)
        HN.location = (1.45 + .35 * math.sin(1.7 * t) * dn, 6.0, lerp(5.8, 1.75, dn) + .12 * math.sin(2.6 * t))
        HN.rotation_euler = (.1, .12 * math.sin(1.7 * t), 0)
        for i, o, a in FG:
            c = .22 * math.sin(4 * t + 1.3 * i)
            d = Vector((math.sin(a), 0, -math.cos(a) * .9 - .25))
            A.pts(o, [d * .42, d * .85 + Vector((.12 * a, -.05, 0)), d * 1.15 + Vector((-.10 * a, -.12 - c * .4, -.12 + c * .3))])
        dolly(ease(u), (-1.05, .85, 1.05), (.45, .95, 1.45), (-.55, 6, 1.25), (.45, 6, 1.45), lerp(22, 21, u), (-.05, .05))
        return {}
    return anim


def s_layers(S, T):
    """The coat of the animal as a cake: Burghi lifts the long guard hair like a lid of straw; under it is a second layer, short, thick and golden like wool; he blows on it: waves; he sinks into it up to the chin, sighs, counts on his fingers: one, two."""
    P.air("shop54", 1.8)
    shop(0, 8.6, 83)
    hb(O.WOOD(1), None, (.1, 5.6, .20), (1.95, .85, .20), bevel=.04)
    hb(K.pbr("h_sk2", (.44, .27, .13), .8), None, (.1, 5.6, .46), (1.85, .78, .07), bevel=.05)
    un = [K.pbr("h_und%d" % i, c, .95) for i, c in enumerate(((.62, .41, .16), (.50, .31, .11)))]
    UN = [_fur(3600, (-1.7, 1.9), (4.86, 6.34), lambda a, b: .52, (.20, .30), un[i], 15 + i, (.010, .018), .06) for i in range(2)]
    LD = K.empty("lid", (1.95, 5.6, .80))
    fm = [K.pbr("h_fr%d" % i, c, .85) for i, c in enumerate(((.24, .125, .048), (.32, .18, .070), (.17, .088, .036)))]
    hb(fm[2], LD, (-1.85, 0, .0), (1.80, .74, .022), bevel=.015)
    for i in range(3):
        o, *_ = _fur(1100, (-3.62, -.08), (-.72, .72), lambda a, b: .015, (.34, .62), fm[i], 25 + i, (.012, .022), .30)
        o.parent = LD
    b, TH = burghi()
    p = Plat()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        op = ease(seg(u, .08, .30))
        LD.rotation_euler = (0, 1.42 * op + .02 * math.sin(3 * t) * op, 0)
        bl = seg(u, .36, .42) * (1 - seg(u, .54, .60))
        for i, (o, b_, s_) in enumerate(UN):
            w = b_.copy()
            w[:, 0] += s_ ** 1.5 * (.018 * np.sin(2 * t + 3 * b_[:, 1]) + .15 * bl * (.6 + .4 * np.sin(5 * b_[:, 0] - 11 * t)))
            A.put(o, w)
        sk = ease(seg(u, .62, .76))
        cn = .5 + .5 * math.sin(7 * t)
        bu(T, t, lt, b, lerp(-1.95, -.35, sk), lerp(5.35, 5.6, sk), lerp(.75, .10, sk), z=lerp(.02, .02, sk) + .55 * math.sin(PI * sk) * .9 - .16 * sk, look=(.7, -.4) if sk < .3 else (.1, .1), wide=1.2 - .3 * sk, brow=.7, tilt=.05 * math.sin(2.5 * t), nod=.08 * (1 - sk), arms=(1.4, 1.75 + .35 * op * (u < .35)) if sk < .5 else (2.2 + .15 * cn, 1.2), blink=.05 if .78 < u < .86 else lt - 2.6)
        p.put(t, (1.45, 4.35, .0), -.55, 1.15, (-.4, .5), .8, lt - 3.0, .3, nod=-.12, tail=.4)
        dolly(ease(u), (-.75, .85, 1.75), (.35, 1.15, 1.55), (-.15, 6, 1.02), (.05, 6, 1.08), lerp(23, 26, u), (.05, -.05))
        return {}
    return anim


def s_ice(S, T):
    """A frozen river of glass beads: Ziad on the ice in three scarves and mittens, his teeth chatter; in the ice hole beside him the animal lies on his back in the water, a cup of cocoa on the belly, steam rises, he holds a hot-water bottle up to Ziad."""
    P.air("day54", 1.5)
    patch(-.02, 84, y=(9.2, 30), amp=.5, flat=11, cols=(4, 2, 4, 6, 4, 5))
    ic = K.pbr("h_ice", (.42, .55, .44), .12, coat=1., bump=.15, bscale=4, col2=(.58, .66, .50), cscale=1.2)
    n, m = 80, 20
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    hx, hy = .75, 5.15
    X = hx + (1.05 + 9 * q ** 1.6) * np.cos(a) * (1 + .05 * np.sin(5 * a) * (1 - q))
    Y = hy + (.62 + 9 * q ** 1.6) * np.sin(a) * (1 + .05 * np.sin(4 * a) * (1 - q))
    K.mesh("ice", np.stack([X, np.maximum(.4, Y), 0 * X], -1).reshape(-1, 3), OK.grid(n, m), ic, None).modifiers.new("s", "SOLIDIFY").thickness = .12
    WT = K.mesh("wtr", np.zeros((40 * 24, 3)), OK.grid(40, 24), K.pbr("h_wt2", (.050, .20, .155), .1, coat=1.), None)
    U_, V_ = np.meshgrid(np.linspace(-1.25, 1.25, 40), np.linspace(-.85, .85, 24))
    r = random.Random(3)
    for i in range(14):
        x, y = r.uniform(-4.5, 4.5), r.uniform(7.0, 10)
        K.prim("cone", "sno", K.pbr("h_cot", (.78, .74, .62), .98, bump=1.2, bscale=30), None, loc=(x, y, .10), radius1=r.uniform(.3, .7), radius2=.12, depth=.24, vertices=40)
    p = Plat()
    CU = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.055, 0), (.080, .12), (.070, .12), (.045, .012), (0, .012)], FELT(0), CU, n=30)
    cyl(K.pbr("h_coc", (.13, .055, .020), .3), CU, (0, 0, .105), .070, .008, n=30)
    WB = K.empty("wbt", (0, 0, 0))
    hb(FELT(1), WB, (0, 0, 0), (.13, .045, .17), bevel=.045)
    cyl(FELT(0), WB, (0, 0, .20), .035, .07, n=20)
    sm = K.pbr("h_stm", (.80, .78, .62), .9, alpha=.22)
    SM = [ball(sm, None, (0, 0, -30), .05) for _ in range(12)]
    z = ziad()
    for i in range(3):
        K.tube("scf", [(.13 * math.cos(b_), .02 + .13 * math.sin(b_), 0) for b_ in np.linspace(0, 2 * PI, 16)], .042, FELT((0, 6, 1)[i]), None).name = "scx%d" % i
    SC = [bpy.data.objects["scx%d" % i] for i in range(3)]
    MT = [ball(FELT(1), None, (0, 0, 0), (.062, .058, .080)) for _ in range(2)]
    SN = [(ball(K.pbr("h_cot", (.78, .74, .62), .98), None, (0, 0, -30), (.03,) * 3), r.uniform(-5, 5), r.uniform(2.6, 9), r.random()) for _ in range(60)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        A.put(WT, np.stack([hx + U_, hy + V_, -.10 + .02 * np.sin(5 * U_ + 2.4 * t) * np.cos(6 * V_)], -1).reshape(-1, 3))
        bo = .025 * math.sin(2 * t)
        of = ease(seg(u, .46, .60))
        p.put(t, (.80, 5.20, .08 + bo), .95, 1.45, (0, .2), .62, lt - 2.4, .2, roll=0, tail=.2, swim=.6, nod=-.05)
        CU.location, CU.rotation_euler = (.72, 5.20, .48 + bo), (0, .05 * math.sin(2 * t), 0)
        sh = .016 * math.sin(47 * t)
        z.location = (-.98 + sh, 5.65, .02)
        g = ease(seg(u, .62, .74))
        zi(T, t, z, (lerp(.10, .16, g) + sh, -.24, 1.15, -.9, .5), (-.10 - sh, -.24, 1.12, -.9, .5), 1, yaw=.40, pitch=.10, lean=.06, brows=.9 - .3 * g, tilt=.03 * math.sin(41 * t), blink=lt - 2.6)
        for i, o in enumerate(SC):
            o.location, o.rotation_euler = (-.98 + sh, 5.64, 1.395 + .055 * i), (.12, .1 * (-1) ** i, .5 * i)
        for q, o, x in zip((1, -1), MT, (lerp(.10, .16, g), -.10)):
            o.location = Vector(z.location) + Vector((x + q * .02, -.27, 1.17))
        s0 = Vector((.28, 4.92, .10))
        e0 = Vector(z.location) + Vector((.05, -.38, 1.12))
        WB.location = s0.lerp(Vector((-.15, 5.0, .75)), of).lerp(e0, g)
        WB.rotation_euler = (0, .6 * (1 - of) + .1 * math.sin(3 * t), .2)
        for i, o in enumerate(SM):
            q = (.5 * t + i / 12) % 1
            s = CU.location if i % 2 else WB.location
            o.location = Vector(s) + Vector((.06 * math.sin(6 * q + i), 0, .15 + .55 * q))
            o.scale = (.02 + .07 * q,) * 3
        for o, x, y, ph in SN:
            q = (.20 * t + ph) % 1
            o.location = (x + .25 * math.sin(2.5 * t + 9 * ph), y, 4.6 - 4.6 * q)
        dolly(ease(u), (.75, .95, 1.55), (-.45, 1.25, 1.45), (.15, 6, .98), (-.05, 6, 1.10), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def s_twins(S, T):
    """Two on a sofa under one patchwork blanket: at the left end looks out the otter's head, at the right end the animal's; both pull, the blanket slides to and fro like a flag of truce; Burghi between them with a lens compares hair by hair, his eyes cross."""
    P.air("shop54", 1.8)
    shop(3, 8.6, 85)
    E = K.empty("sof", (0, 6.25, 0))
    hb(FELT(6), E, (0, .42, .92), (1.95, .18, .52), bevel=.14)
    hb(FELT(6), E, (0, -.05, .36), (1.95, .55, .22), bevel=.10)
    for q in (-1, 1):
        hb(FELT(6), E, (q * 2.02, -.05, .55), (.18, .58, .42), bevel=.14)
        for y in (-.5, .35):
            ball(O.WOOD(1), E, (q * 1.85, y, .06), (.07, .07, .07))
    for i in range(7):
        button(E, (-1.5 + .5 * i, .225, 1.02), .05, 1)
    ot, p = Otter(), Plat()
    n, m = 60, 24
    BL = K.mesh("blk", np.zeros((n * m, 3)), OK.grid(n, m), FELT(0), None)
    for c in (1, 2, 4, 3, 7):
        BL.data.materials.append(FELT(c))
    r = random.Random(4)
    tb = {}
    for i, q in enumerate(BL.data.polygons):
        k = (i % (n - 1) // 6, i // (n - 1) // 6)
        tb.setdefault(k, r.randrange(6))
        q.material_index = tb[k]
    BL.modifiers.new("s", "SOLIDIFY").thickness = .035
    b, TH = burghi()
    LN = CB.lens(None, 1.9)
    A_, B_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        s = .32 * math.sin(4.2 * t)
        x = -1.45 + 2.9 * A_ + s
        body = .26 * np.exp(-((x + 1.35) / .5) ** 2) + .24 * np.exp(-((x - 1.25) / .6) ** 2)
        y = np.where(B_ < .5, 6.42 - 1.6 * B_, 5.62 - .10 * (B_ - .5))
        z_ = np.where(B_ < .5, .68 + body * np.sin(PI * np.clip(B_ * 1.6, 0, 1)), .68 - 1.05 * (B_ - .5)) + .03 * np.sin(9 * x + 3 * t) * (np.abs(x) < 1.0)
        A.put(BL, np.stack([x, y, np.maximum(z_, .08)], -1).reshape(-1, 3))
        ot.put(t, (-1.42, 6.12, .20), .20, 1.18, (.7, -.1), .8, lt - 2.3, -.7, yaw=.45, tilt=-.10 - .3 * s, a=(.24, -.40, .66), b=(-.10, -.42, .62))
        p.put(t, (1.25, 5.98, .62), -.35, 1.25, (-.8, .2), .9, lt - 3.0, -.4, yaw=-.35, nod=.1, open=.2 * (s > 0), tail=.2, roll=.2 * s)
        sd = 1 if math.sin(1.9 * t) > 0 else -1
        lx = lerp(-.62, .62, ease(.5 + .5 * math.sin(1.9 * t)))
        cr = u > .74
        bu(T, t, lt, b, -.02, 5.10, .35 * math.sin(1.9 * t), z=.02, look=(.8 * sd, .0) if not cr else (0, -.2), wide=1.3, brow=.4 + .5 * cr, tilt=.10 * math.sin(1.9 * t), nod=.04, arms=(1.8, 1.8), blink=lt - 3.6)
        LN.location, LN.rotation_euler = (lx, 4.62, 1.42), (0, .10 * math.sin(3 * t), 0)
        dolly(ease(u), (-.65, .75, 1.55), (.55, 1.05, 1.45), (-.05, 6, 1.10), (.05, 6, 1.14), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_lamp(S, T):
    """Ziad fetches a strange lamp from the top shelf: a brass owl with a dark glass eye; he pulls the ring; he turns down the oil lamp, one curtain after the other falls shut, it becomes night in the shop; only a click, and the owl's eye is there."""
    P.air("nite54", 1.7)
    shop(1, 8.6, 86)
    z, p = ziad(), Plat()
    ot = Otter()
    h = bench(.75, 5.6, 1.0, .5, .70, 6)
    OW = K.empty("owl", (0, 0, 0))
    V.lathe("owl", [(0, 0), (.13, 0), (.14, .03), (.10, .06), (.16, .18), (.17, .30), (.13, .42), (.15, .52), (.12, .60), (0, .63)], BRAS(), OW, n=60)
    ed = K.pbr("h_uve", (.030, .055, .060), .08, coat=1.)
    for q in (-1, 1):
        ring(BRAS(), OW, (q * .06, -.135, .50), .055, .014, (PI / 2, 0, 0))
        ball(ed, OW, (q * .06, -.13, .50), (.050, .025, .050))
        K.prim("cone", "ear", BRAS(), OW, loc=(q * .09, 0, .64), rot=(0, q * .3, 0), radius1=.035, radius2=.002, depth=.10, vertices=20)
    K.prim("cone", "bek", BRAS(), OW, loc=(0, -.16, .44), rot=(PI / 2 + .6, 0, 0), radius1=.022, radius2=.002, depth=.06, vertices=16)
    ey = [ball(glow("h_uvg", (.20, .62, .55), .9), OW, (q * .06, -.150, .50), (.030, .014, .030)) for q in (-1, 1)]
    CH = K.tube("chn", [(0, 0, 0), (0, 0, -.1), (0, 0, -.2)], .006, BRAS(), OW)
    LI = K.light("POINT", (-1.9, 5.6, 2.2), 90, (1, .72, .38), .10)
    LA = K.light("AREA", (0, 3.4, 4.4), 160, (1, .84, .58), 3.0)
    n, m = 50, 12
    CT = []
    for k in range(4):
        u_, v_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        CT.append((K.mesh("crt", np.zeros((n * m, 3)), OK.grid(n, m), FELT((2, 6)[k % 2]), None), u_, v_, -4.6 + 2.35 * k))
        CT[-1][0].modifiers.new("s", "SOLIDIFY").thickness = .02
    LP = K.empty("lmp", (-1.9, 5.85, 0))
    cyl(O.WOOD(1), LP, (0, 0, .85), .035, 1.7)
    V.lathe("oil", [(.13, 1.72), (.15, 1.80), (.09, 1.88), (.09, 2.25), (.07, 2.30)], K.pbr("h_gla", (.80, .88, .72), .03, coat=1., alpha=.2), LP, n=40)
    FLM = ball(glow("h_flm", (1, .66, .22), 1.2), LP, (0, 0, 2.02), (.03, .03, .07))
    keylight(.7, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for k, (o, u_, v_, x0) in enumerate(CT):
            q = ease(seg(u, .30 + .08 * k, .42 + .08 * k))
            A.put(o, np.stack([x0 + 2.3 * u_, 7.75 + .09 * np.sin(30 * u_ + k), 5.0 - 5.0 * v_ * q + 0 * u_], -1).reshape(-1, 3))
        dk = 1 - ease(seg(u, .26, .66))
        LI.data.energy = 90 * dk + 4
        LA.data.energy = 170 * dk + 7
        FLM.scale = (.03 * (.4 + .6 * dk), .03, .07 * (.25 + .75 * dk) * (1 + .1 * math.sin(20 * t)))
        gt = ease(seg(u, .02, .22))
        OW.location = Vector((-.30, 5.40, 2.35)).lerp(Vector((.35, 5.15, h)), gt)
        OW.rotation_euler = (0, 0, .35 + .15 * math.sin(2 * t) * (gt < 1))
        OW.scale = (1.15,) * 3
        pu = math.exp(-((u - .80) / .02) ** 2)
        A.pts(CH, [(.12, -.10, .12), (.14, -.13, .02 - .06 * pu), (.13, -.13, -.08 - .10 * pu)])
        for o in ey:
            o.location.y = -.150 if u > .80 else .05
        z.location = (-.62, 5.75, 0)
        if u < .22:
            hd = Vector(OW.location) - Vector(z.location)
            L_, R_ = (hd.x, hd.y - .02, hd.z + .2, -1.0, .2), (hd.x - .25, hd.y, hd.z + .15, -1.0, .2)
        else:
            L_ = (.62, -.62, lerp(1.20, .98, pu), -.5, .3)
            R_ = (-.62, -.10, 1.55, -.9, .3) if u < .66 else (-.18, -.30, 1.42, -1.2, .2)
        zi(T, t, z, L_, R_, 1, yaw=.35 * (u > .7) - .3 * (.24 < u < .6), pitch=.05, brows=.7, blink=lt - 3.0)
        p.put(t, (1.15, 5.45, h), -.55, 1.15, (-.6, .1), 1.0 + .3 * (u > .4), lt - 2.3, .5, tail=.3)
        ot.put(t, (2.35, 5.75, 0), -.40, 1.35, (-.6, .1), .9 + .3 * (u > .4), lt - 2.8, .3, a=(.10, -.26, .82), b=(-.10, -.26, .84))
        dolly(ease(u), (-.45, .95, 1.45), (.45, 1.45, 1.45), (.05, 6, 1.38), (.35, 6, 1.22), lerp(23, 27, u), (-.05, .05))
        return {}
    return anim


def s_glow(S, T):
    """Dark: the owl looks at the animal, and from the nose to the tail the fur begins to glow, sea green, soft, wave after wave; the light falls on all faces; Burghi's mouth stands open, he turns round himself, his hands before the light throw birds on the ceiling."""
    P.air("nite54", 1.5)
    shop(2, 8.8, 87)
    V.lathe("std", [(0, 0), (.95, 0), (.95, .06), (.85, .12), (.82, .40), (.90, .46), (.90, .52), (0, .52)], O.WOOD(1), None, n=80).location = (.15, 5.7, 0)
    p = Plat()
    b, TH = burghi()
    BK = [glow("h_gw%d" % g, (.17, .92, .34), .04 + .115 * g) for g in range(8)]
    r = random.Random(5)
    HA = []
    for i in range(360):
        a, y = r.uniform(-.25 * PI, 1.25 * PI), r.uniform(-.34, .60)
        rx, rz, z0 = .205, .155, .17
        if y > .40:
            k = (y - .40) / .20
            rx, rz, z0 = .135 * math.sqrt(max(.05, 1 - (2 * k - 1) ** 2)), .045, .155
            yy = y
        else:
            k = math.sqrt(max(.02, 1 - ((y - .05) / .40) ** 2))
            rx, rz = rx * k, rz * k
            yy = y
        c = Vector((rx * math.cos(a), yy, z0 + rz * math.sin(a)))
        d = Vector((math.cos(a), .9, math.sin(a) * .9)).normalized()
        o = K.tube("glh", [c, c + d * .035, c + d * .075 + Vector((0, .03, -.01))], .0085, BK[0], p.E, [1, .8, .2])
        o.material_slots[0].link = "OBJECT"
        HA.append((o, y, r.uniform(-.05, .05)))
    LI = K.light("POINT", (.15, 5.2, 1.55), 0, (.36, 1, .48), .5)
    L2 = K.light("AREA", (.15, 5.7, 2.6), 0, (.36, 1, .48), 1.2)
    OW = K.empty("owl", (1.85, 5.2, 0))
    cyl(O.WOOD(1), OW, (0, 0, .45), .28, .9, n=60)
    V.lathe("owl", [(0, .9), (.13, .9), (.14, .93), (.10, .96), (.16, 1.08), (.17, 1.20), (.13, 1.32), (.15, 1.42), (.12, 1.50), (0, 1.53)], BRAS(), OW, n=60)
    for q in (-1, 1):
        ball(glow("h_uvg", (.20, .62, .55), .9), OW, (q * .06 - .06, -.13, 1.40), (.045, .025, .045))
        ring(BRAS(), OW, (q * .06 - .06, -.14, 1.40), .052, .012, (PI / 2, 0, 0))
    BR = []
    for i in range(3):
        e = K.empty("bsh", (0, 0, 0))
        w = [K.mesh("bsw", [(0, 0, 0), (q * .35, 0, .16), (q * .72, 0, .02), (q * .34, 0, -.06)], [(0, 1, 2, 3)], K.pbr("h_shd", (.008, .016, .012), 1.), e, smooth=False) for q in (-1, 1)]
        BR.append((e, w, i))
    keylight(.75, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .06, .40))
        for o, y, j in HA:
            f = (y + .34) / .94
            on = min(1, max(0, (g * 1.3 - f + j) * 5))
            v = on * (.62 + .38 * math.sin(3.2 * t - 7 * f))
            m = BK[int(max(0, min(1, v)) * 7.4)]
            if o.material_slots[0].material is not m:
                o.material_slots[0].material = m
        LI.data.energy, L2.data.energy = 55 * g * (1 + .12 * math.sin(3.2 * t)), 70 * g
        p.put(t, (.15, 5.65, .52), -.85 + .15 * math.sin(.8 * t), 1.7, (.2, .1), .9, lt - 2.9, .5, tail=.25, nod=-.04)
        tn = ease(seg(u, .62, .80))
        w = math.sin(9 * t)
        bu(T, t, lt, b, -1.45, 5.35, .55 + 2 * PI * tn, z=.02, look=(.7, .1), wide=1.2 + .5 * g, brow=.9, tilt=.05 * math.sin(3 * t), nod=-.04, arms=(1.7 + .15 * w, 2.0 - .15 * w), blink=lt - 3.4)
        for e, ws, i in BR:
            q = (.22 * t + i / 3) % 1
            e.location = (lerp(-3.2, 3.4, q), 8.38, 3.0 + .35 * math.sin(5 * q + 2 * i)) if u > .5 else (0, 0, -30)
            for s, o in zip((-1, 1), ws):
                o.rotation_euler = (0, s * .45 * math.sin(8 * t + i), 0)
        dolly(ease(u), (.65, 1.05, 1.35), (-.35, 1.45, 1.65), (.25, 6, 1.12), (.0, 6, 1.22), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_turn(S, T):
    """How it goes, on a stage of cloth: from the owl's eye run small dark marbles over a rail; at every one Ziad must feel with his hand whether it is there; they fall into the fur as into a hedge, and out of the hedge each one jumps as a green lamp; he catches one in his cap."""
    P.air("nite54", 1.8)
    shop(5, 8.8, 88)
    HG = []
    fm = [K.pbr("h_fr%d" % i, c, .85) for i, c in enumerate(((.24, .125, .048), (.32, .18, .070), (.17, .088, .036)))]
    for i in range(3):
        HG.append(_fur(1100, (-.55, 1.25), (5.4, 6.3), lambda a, b: .30, (.55, .95), fm[i], 35 + i, (.014, .026), .22))
    hb(O.WOOD(1), None, (.35, 5.85, .16), (1.0, .55, .16), bevel=.03)
    OW = K.empty("owl", (-2.05, 5.95, 0))
    cyl(O.WOOD(1), OW, (0, 0, .75), .30, 1.5, n=60)
    V.lathe("owl", [(0, 1.5), (.17, 1.5), (.18, 1.54), (.13, 1.58), (.21, 1.74), (.22, 1.90), (.17, 2.05), (.20, 2.18), (.16, 2.28), (0, 2.32)], BRAS(), OW, n=60)
    ball(K.pbr("h_uve", (.030, .055, .060), .08, coat=1.), OW, (.14, -.12, 2.14), (.09, .07, .09))
    for q in (-1, 1):
        K.prim("cone", "ear", BRAS(), OW, loc=(q * .11, 0, 2.34), rot=(0, q * .3, 0), radius1=.045, radius2=.002, depth=.13, vertices=20)
    RP = [Vector((-1.85, 5.80, 2.12)), Vector((-1.25, 5.75, 1.92)), Vector((-.70, 5.75, 1.78)), Vector((-.20, 5.75, 1.70))]
    for q in (-1, 1):
        K.tube("ral", [p_ + Vector((0, q * .045, -.05)) for p_ in RP], .014, BRAS(), None)
    for x, z_ in ((-1.25, 1.85), (-.45, 1.68)):
        cyl(O.WOOD(1), None, (x, 5.75, z_ / 2), .025, z_)
    dm = K.pbr("h_drk", (.018, .030, .032), .15, coat=1.)
    N_ = 9
    MA = [ball(dm, None, (0, 0, -30), .055) for _ in range(N_)]
    GM = [ball(glow("h_grl", (.17, .92, .34), .95), None, (0, 0, -30), .070) for _ in range(N_)]
    LI = [K.light("POINT", (0, 0, -30), 12, (.36, 1, .48), .08) for _ in range(3)]
    z = ziad(hat=False)
    CP = K.empty("cap", (0, 0, 0))
    for k in range(6):
        a, v = np.meshgrid(np.linspace(2 * PI * k / 6, 2 * PI * (k + 1) / 6, 9), np.linspace(0, 1, 7))
        r_ = np.interp(v, [0, .35, .75, 1], [.168, .185, .125, 0])
        K.mesh("zcp", np.stack([r_ * np.cos(a), r_ * np.sin(a), -np.interp(v, [0, .35, .75, 1], [0, .075, .125, .135])], -1).reshape(-1, 3), OK.grid(9, 7), FELT((1, 2, 4, 1, 6, 4)[k]), CP)
    LA = K.light("AREA", (0, 3.4, 4.2), 45, (1, .84, .58), 3.0)
    keylight(.95, (0, 1.6, 1.9))
    c0 = Vector((1.62, 5.28, 1.05))

    def anim(t, lt, u):
        lit = []
        for i in range(N_):
            q = (.42 * t + i / N_) % 1
            if q < .46:
                s = q / .46 * 3
                j = min(2, int(s))
                v = RP[j].lerp(RP[j + 1], s - j)
                MA[i].location, GM[i].location = v, (0, 0, -30)
            elif q < .55:
                s = (q - .46) / .09
                MA[i].location, GM[i].location = RP[3].lerp(Vector((.30, 5.80, .85)), s) + Vector((0, 0, .15 * math.sin(PI * s))), (0, 0, -30)
            else:
                s = (q - .55) / .45
                e = c0 if i % 3 == 0 else Vector((.35 + 1.6 * math.sin(2.1 * i), 5.3 - .3 * (i % 3), 2.6 + .3 * (i % 2)))
                v = Vector((.40, 5.80, .95)).lerp(e, s) + Vector((0, 0, (1.35 if i % 3 == 0 else .5) * math.sin(PI * s)))
                MA[i].location, GM[i].location = (0, 0, -30), v
                lit.append(v)
        for o, v in zip(LI, lit + [Vector((0, 0, -30))] * 3):
            o.location = v
        for i, (o, b_, s_) in enumerate(HG):
            w = b_.copy()
            w[:, 0] += s_ ** 2 * .07 * np.sin(2.6 * t + 2 * b_[:, 1] + i)
            A.put(o, w)
        ct = u > .40
        z.location = (lerp(-1.15, 1.62, ease(seg(u, .30, .46))), lerp(5.05, 5.75, ease(seg(u, .30, .46))), 0)
        if not ct:
            hd = Vector((-1.0 + .10 * math.sin(3 * t), 5.62, 1.92)) - Vector(z.location)
            L_, R_ = (hd.x + .05, hd.y - .02, hd.z, -1.0, .3), (-.30, -.19, .98, 1.05, .35)
        else:
            bb = .05 * abs(math.sin(4 * t))
            L_, R_ = (.16, -.42, 1.03 - bb, -.2, .3), (-.16, -.42, 1.03 - bb, -.2, .3)
        CP.location = Vector(z.location) + Vector((0, -.46, 1.10 - .05 * abs(math.sin(4 * t)))) if ct else (0, 0, -30)
        zi(T, t, z, L_, R_, 1, yaw=-.2 if not ct else -.35, pitch=-.10 if not ct else .08, brows=.8, blink=lt - 3.1)
        dolly(ease(u), (-.75, .75, 1.45), (.55, 1.05, 1.65), (-.55, 6, 1.45), (.25, 6, 1.42), lerp(22, 23, u), (.05, -.05))
        return {}
    return anim


def s_wish(S, T):
    """A fashion show at night: down the long cloth walks Burghi in a coat of long hair down to the floor, which glows green in waves; he throws the collar up, turns; the lamps flash; on the last step he treads on the hem: the coat stays standing by itself, he falls out of it in front."""
    P.air("nite54", 1.7)
    shop(3, 9.4, 89)
    hb(FELT(0), None, (0, 5.2, .05), (.85, 3.9, .05), bevel=.02)
    stitches([[(q * .78, 1.6 + .2 * i, .106) for i in range(36)] for q in (-1, 1)], THR(1), .14, .09, .014, .010)
    CT = K.empty("cot", (0, 0, 0))
    n, m = 60, 20
    a, q = np.meshgrid(np.linspace(-PI * .5 + .42, PI * 1.5 - .42, n), np.linspace(0, 1, m))
    rr = .50 - .24 * q ** 1.3
    K.mesh("cot", np.stack([rr * np.cos(a), rr * np.sin(a), .05 + 1.02 * q], -1).reshape(-1, 3), OK.grid(n, m), FUR(), CT).modifiers.new("s", "SOLIDIFY").thickness = .035
    ring(FUR(), CT, (0, 0, 1.09), .25, .075)
    BK = [glow("h_gw%d" % g, (.17, .92, .34), .04 + .115 * g) for g in range(8)]
    r = random.Random(6)
    HA = []
    for i in range(420):
        b_, k = r.uniform(-PI * .5 + .45, PI * 1.5 - .45), r.uniform(.02, 1.0)
        R_ = .505 - .24 * k ** 1.3
        c = Vector((R_ * math.cos(b_), R_ * math.sin(b_), .05 + 1.02 * k))
        d = Vector((math.cos(b_), math.sin(b_), -.8)).normalized()
        o = K.tube("glh", [c, c + d * .05, c + d * .09 + Vector((0, 0, -.05))], .010, BK[0], CT, [1, .8, .2])
        o.material_slots[0].link = "OBJECT"
        HA.append((o, k))
    b, TH = burghi()
    F = [prof(i, .95) for i in (0, 2)]
    d, hn = Duck(), Hen()
    p = Plat()
    LI = K.light("POINT", (0, 5, 1.2), 40, (.36, 1, .48), .4)
    FLS = [K.light("POINT", (q * 1.7, 4.6, 1.7), 0, (1, .92, .74), .06) for q in (-1, 1)]
    K.light("AREA", (0, 3.0, 4.4), 50, (1, .84, .58), 3)
    keylight(.9, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = seg(u, .0, .70)
        y = lerp(8.2, 4.7, g)
        run = 0 < g < 1
        sw = math.sin(6 * t) * run
        tn = 2 * PI * ease(seg(u, .34, .52))
        fa = ease(seg(u, .76, .88))
        CT.location, CT.rotation_euler = (.06 * sw, y, .10 + .02 * abs(sw)), (0, .05 * sw, tn + .06 * sw)
        CT.scale = (1.12,) * 3
        for o, k in HA:
            v = .55 + .45 * math.sin(4 * t - 6 * k)
            m_ = BK[int(max(0, min(1, v)) * 7.4)]
            if o.material_slots[0].material is not m_:
                o.material_slots[0].material = m_
        LI.location = (0, y - .5, 1.0)
        bu(T, t, lt, b, .06 * sw, y - .85 * fa, tn, z=.12 + .02 * abs(sw) + .16 * fa, look=(0, .15) if fa < .1 else (0, .6), wide=.8 + .8 * fa, brow=-.2 + 1.2 * fa, nod=-.10 * (fa < .1), tilt=.06 * sw, arms=(1.35, 1.35) if fa < .1 else (2.7, 2.7), blink=lt - 2.4)
        b.rotation_euler.x = 1.05 * fa
        for i, f in enumerate(F):
            f.R.location, f.R.rotation_euler = ((-1.75, 1.75)[i], 5.6, 0), (0, 0, (.8, -.8)[i])
            cl = .5 + .5 * math.sin(16 * t + i)
            f.pose(t, look=((.3, -.3)[i], .1), wide=1.1, brow=.8, talk=.3, blink=lt - 1.5 - i, a=(.05 + .10 * cl, -.42, 1.12), b=(-.05 - .10 * cl, -.42, 1.12))
        d.put(t, (-1.75, 4.45, 0), .75, 1.25, (.5, .3), .8, lt - 2.8, -.9, jaw=.4 * (fa > .3), nod=-.05)
        hn.put(t, (1.70, 4.45, 0), -.75, 1.45, (-.5, .3), 1.0, lt - 2.0, .7, jaw=0, flap=.5 * (fa > .3))
        p.put(t, (2.55, 5.1, 0), -.8, 1.25, (-.7, .4), 1.0, lt - 3.0, .5, tail=.4)
        for i, o in enumerate(FLS):
            o.data.energy = 130 * max(0, math.sin(5 * t + 2.2 * i)) ** 40
        dolly(ease(u), (-.45, .65, 1.05), (.45, .55, 1.55), (.0, 6, 1.12), (.05, 6, 1.02), lerp(24, 22, u), (.05, -.05))
        return {}
    return anim
