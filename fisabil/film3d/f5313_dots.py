"""FILM 53, scene 13: dots in the sky

Lines: 0 B slowly! why did the lady not see them? | 1 Z they may fly up... up... up... so the eye does not see them! | 2 B small dots... in a big sky! | 3 Z then the wind scattered the pieces over the yard! | 4 B and how many vultures do we need for this rain? | 5 Z we need a big flock... in it tens of vultures! | 6 B and is this certain, inspector? | 7 Z this is the nearest explanation! and there is no last proof! | 8 B but the lady is lucky... she had soap!"""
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
SOURCES = [(1, 1, "Mental Floss"), (3, 3, "Scientific American"), (5, 5, "Mental Floss"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_peer)), dict(t0=w(1) - .3, f=live(s_storeys)), dict(t0=w(2) - .3, f=live(s_easel)), dict(t0=w(3) - .3, f=live(s_cheeks)),
            dict(t0=w(4) - .3, f=live(s_abacus)), dict(t0=w(5) - .3, f=live(s_flock)), dict(t0=w(6) - .3, f=live(s_halt)), dict(t0=w(7) - .3, f=live(s_jigsaw)),
            dict(t0=w(8) - .3, f=live(s_bubbles))]


def s_peer(S, T):
    """Mrs. Crouch shades her eyes and looks up: left, right, straight up; Burghi climbs onto the kettle, the cat onto Burghi, all look; nothing but sky; a drumstick comes down between them; they look at each other, then up again."""
    P.air("noon53", 1.7)
    yard(131, (4.7, 14), -.3, ((-5.6, 13.5, 1.5, 1),), ((-9, .8, 12),))
    f = crouch(1.0)
    KT = Kettle((.95, 5.6, 0), .95, False)
    b = burghi()
    CT = Cat()
    DR = steak(1, None, .9)
    CL = [cloud(None, s, k) for s, k in ((1.2, 1), (.9, 2))]
    keylight(1.4, (0, 1.4, 1.4))

    def anim(t, lt, u):
        KT.put(t, .3)
        lx = -.7 if u < .20 else .7 if u < .40 else .1
        hit = seg(u, .66, .72)
        aft = u > .72
        sm = lx if not aft or u > .90 else (.9 if u < .90 else 0)
        f.R.location = (-.85, 5.3, 0)
        f.pose(t, look=(sm, .9) if not aft or u > .90 else (.3, -.8), wide=1.0 + .5 * aft, brow=.8, yaw=.35 * lx * (not aft), nod=-.32 if not aft or u > .90 else .10, blink=lt - 1.5, a=(.14, -.36, 1.44) if not aft else (.34, -.14, .62), b=(-.34, -.14, .62))
        up = ease(seg(u, .04, .16))
        bu(T, t, lt, b, lerp(1.9, .95, up), 5.55, 0, z=.02 + .92 * up + .3 * math.sin(PI * up), look=(lx, .95) if not aft or u > .90 else (-.8, -.4), wide=1.1 + .5 * aft, brow=1.0, nod=-.26 if not aft or u > .90 else 0, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.4), blink=lt - 2.2)
        c = ease(seg(u, .22, .32))
        CT.put(t, (lerp(2.1, .95, c), lerp(5.0, 5.50, c), 2.98 * c + .5 * math.sin(PI * c)), 0, .82, (lx, .95) if not aft or u > .90 else (-.4, -.9), 1.1, lt - 2.9, .7, -.25 if not aft else .1, 0, 0, 0)
        DR.location = (.05, 4.75, lerp(5.2, .10, hit * hit)) if hit > 0 else (0, 0, -30)
        DR.rotation_euler = (-PI / 2 * hit, 5 * (1 - hit), .4)
        for i, o in enumerate(CL):
            o.location = ((-2.8, 3.4)[i] + .12 * t, 16 + 2 * i, (5.0, 5.9)[i])
        dolly(ease(u), (-.45, .95, .75), (.25, .75, 1.05), (.05, 6, 1.42), (.05, 6, 1.52), lerp(22, 21, u), (.03, -.03))
        return {}
    return anim


def s_storeys(S, T):
    """The camera rides upwards like in a tall house: below the yard as big as a tray; a swallow; a kite; a cloud with washing on a line; a balloon; still higher: the vultures with pilots' goggles at a round table of cloud, playing cards."""
    P.air("high53", 1.6)
    h = meadow(-1.2, 132, y=(3, 70), x=(-44, 44), amp=1.2)
    farmhouse((-1.8, 11, h(-1.8, 11)), 1.0, .3)
    for x, y, s, k in ((2.6, 12, 1.2, 1), (-5, 15, 1.4, 2), (5.6, 17, 1.5, 1)):
        tree((x, y, h(x, y)), s, k)
    KI = K.empty("kte", (1.35, 6.4, 3.2))
    K.mesh("kte", [(0, 0, .42), (.30, 0, .06), (0, 0, -.42), (-.30, 0, .06)], [(0, 1, 3), (1, 2, 3)], RED(), KI, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    KT_ = K.tube("ktt", [(0, 0, .1 * i) for i in range(8)], .012, IVOR(), None)
    CL1 = K.empty("cl1", (-.9, 7.0, 6.0))
    cloud(CL1, 1.1, 3)
    LN = K.tube("lin", [(-1.0, -.6, .62), (0, -.6, .50), (1.0, -.6, .62)], .009, IVOR(), CL1)
    for q in (-1, 1):
        cyl(O.WOOD(1), CL1, (q * 1.0, -.6, .38), .022, .62)
    WS = []
    for i, m in enumerate((RED(), IVOR(), PETR(), MUST())):
        e = K.empty("wsh", (-.62 + .42 * i, -.62, .53), CL1)
        K.mesh("wsh", [(-.13, 0, 0), (.13, 0, 0), (.15, 0, -.34), (.03, 0, -.34), (0, 0, -.12), (-.03, 0, -.34), (-.15, 0, -.34)] if i % 2 else [(-.10, 0, 0), (.10, 0, 0), (.10, 0, -.26), (.0, 0, -.30), (-.10, 0, -.26)], [tuple(range(7 if i % 2 else 5))], m, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
        WS.append(e)
    CL2 = K.empty("cl2", (.0, 6.9, 10.35))
    cloud(CL2, 1.75, 5)
    VS = []
    for i in range(3):
        W_ = Waiter(None, False, False)
        for q in (-1, 1):
            ring(BRAS(), W_.H, (q * .050, -.095, .070), .050, .012, (PI / 2, 0, 0))
        K.tube("gst", [(-.10, .0, .07), (0, .125, .075), (.10, .0, .07)], .012, LEATHER(), W_.H)
        CD = [hb(IVOR(), None, (0, 0, -30), (.045, .003, .065), bevel=.001) for _ in range(3)]
        VS.append((W_, CD))
    cyl(O.WOOD(1), CL2, (0, -.75, .62), .42, .035, n=60)
    cyl(O.WOOD(2), CL2, (0, -.75, .35), .04, .5)
    KC = [hb((RED(), IVOR())[i % 2], CL2, (-.12 + .12 * i, -.80, .645), (.045, .065, .002), (0, 0, .5 * i), bevel=0) for i in range(3)]
    SW = K.empty("swl", (0, 0, 0))
    ball(INK(), SW, (0, 0, 0), (.05, .13, .045))
    WG = []
    for q in (-1, 1):
        e = K.empty("sww", (0, 0, 0), SW)
        K.mesh("sww", [(0, -.05, 0), (q * .28, .06, 0), (q * .10, .06, 0), (0, .06, 0)], [(0, 1, 2, 3)], INK(), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .006
        WG.append((q, e))
    keylight(1.5, (0, 1.4, 6.0))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .74))
        cz = lerp(1.0, 11.45, k)
        KI.location = (1.35 + .15 * math.sin(1.6 * t), 6.4, 3.3 + .1 * math.sin(2.3 * t))
        KI.rotation_euler = (0, .25 * math.sin(2 * t), 0)
        A.pts(KT_, [Vector(KI.location) + Vector((.10 * math.sin(6 * t + i) * i / 7, 0, -.42 - .16 * i)) for i in range(8)])
        for i, e in enumerate(WS):
            e.rotation_euler = (.35 * math.sin(4 * t + i), 0, 0)
        for i, (W_, CD) in enumerate(VS):
            x, y, r_ = ((-.95, 6.55, .75), (0, 6.95, 0), (.95, 6.55, -.75))[i]
            z0 = 10.68
            sl = max(0, math.sin(5 * t + 2 * i)) * (u > .72)
            W_.put(t, (x, y, z0), r_, .92, (.4 * math.sin(1.7 * t + i), -.4), .8, lt - 1.6 - 1.1 * i, (-.3, .5, .1)[i], .3 * sl, 0, 0, 0, 0, None, wa=(.10, -.42, .50 + .05 * sl), wb=(-.18, -.42, .50))
            rt = Matrix.Rotation(r_, 3, "Z")
            for j, o in enumerate(CD):
                o.location = Vector((x, y, z0)) + .92 * (rt @ Vector((-.16 + .075 * j, -.54, .62)))
                o.rotation_euler = (0, .28 * (j - 1), r_)
        a = 2.2 * t
        SW.location = (.8 * math.cos(a) - .4, 5.6 + .5 * math.sin(a), 2.1 + .2 * math.sin(3 * t))
        SW.rotation_euler = (0, .4, a + PI)
        for q, e in WG:
            e.rotation_euler = (0, -q * (.2 + .7 * math.sin(20 * t)), 0)
        cam((lerp(.25, -.10, u), lerp(.55, 1.35, k), cz + .35), (lerp(-.10, 0, u), 6.6, cz - .45 + .05 * k), lerp(21, 24, k), roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_easel(S, T):
    """Burghi as a painter with a beret-like hat on, before a canvas as wide as a door: all sky; he holds a thumb up, sets one dot, a second, a third, steps back proudly; the dots grow wings and fly out of the picture; the cat catches one with a paw."""
    P.air("noon53", 1.6)
    yard(133, None, 0, ((5.8, 13.5, 1.5, 2), (-6.4, 14.5, 1.6, 1)), ((-9, 9, 12),))
    CV = K.empty("cnv", (.65, 6.0, 1.42))
    hb(O.WOOD(1), CV, (0, .03, 0), (1.18, .025, .86), bevel=.01)
    hb(K.pbr("g_cv1", (.28, .48, .38), .9, bump=.3, bscale=24, col2=(.44, .58, .40), cscale=.9), CV, (0, -.005, 0), (1.12, .012, .80), bevel=0)
    hb(K.pbr("g_cv2", (.24, .34, .075), .9, bump=.3, bscale=24), CV, (0, -.012, -.62), (1.12, .010, .18), bevel=0)
    for q in (-1, 1):
        K.tube("esl", [(.65 + q * .55, 6.1, 2.35), (.65 + q * .95, 5.95, 0)], .032, O.WOOD(2), None)
    hb(O.WOOD(2), None, (.65, 5.95, .52), (1.05, .06, .025), bevel=.005)
    b = burghi()
    BR = K.empty("brs", (0, 0, 0))
    K.tube("brs", [(0, 0, 0), (.0, 0, .30), (0, 0, .42)], .014, O.WOOD(1), BR, [1, 1.2, .8])
    ball(INK(), BR, (0, 0, .47), (.022, .022, .055))
    PA = K.empty("pal", (0, 0, 0))
    cyl(O.WOOD(2), PA, (0, 0, 0), .24, .016, (PI / 2, 0, 0), n=50)
    for i, m_ in enumerate((RED(), MUST(), PETR(), INK(), IVOR())):
        ball(m_, PA, (.14 * math.cos(1.1 * i + .5), -.018, .14 * math.sin(1.1 * i + .5)), (.038, .014, .034))
    DT = []
    pts = [(-.55, .38), (-.10, .50), (.35, .30), (.70, .52), (.10, .12), (-.30, .05), (.55, .02)]
    for i, (x, zz) in enumerate(pts):
        e = K.empty("dot", (0, 0, 0))
        ball(INK(), e, (0, 0, 0), (.026, .014, .022))
        ws = []
        for q in (-1, 1):
            w = K.empty("dtw", (0, 0, 0), e)
            K.mesh("dtw", [(0, 0, .012), (q * .13, 0, .055), (q * .09, 0, .0), (0, 0, -.012)], [(0, 1, 2, 3)], INK(), w, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
            ws.append((q, w))
        DT.append((e, ws, x, zz))
    CT = Cat()
    keylight(1.4, (0, 1.5, 1.8))

    def anim(t, lt, u):
        n_ = 7
        k = seg(u, .10, .56) * n_
        i0 = min(n_ - 1, int(k))
        c0 = Vector((.65, 5.96, 1.42))
        tgt = c0 + Vector((pts[i0][0], -.02, pts[i0][1]))
        pk = math.sin(PI * (k % 1)) if k < n_ else 0
        st = ease(seg(u, .58, .66))
        bx = lerp(-.55, -.95, st)
        bu(T, t, lt, b, bx + .30 * min(1, k / n_) * (1 - st), 5.15, .75 * (1 - st) + .55 * st, z=.02, look=(.6, .3), wide=(.7 if u < .10 else 1.0) + .5 * (u > .70), brow=.4 + .6 * (u > .70), tilt=.10 * math.sin(2.4 * t) + .10 * st, arms=(1.9 + .3 * pk * (1 - st), 1.6), blink=lt - 1.6)
        h = Vector((-.05, 5.0, 1.25))
        BR.location = h.lerp(tgt - Vector((.12, .12, .40)), pk) if u < .58 else (bx + .5, 4.9, 1.15)
        BR.rotation_euler = (-.2 * pk, .30, 0)
        PA.location, PA.rotation_euler = (bx - .52, 4.95, 1.02), (-.6, .1, .3)
        for i, (e, ws, x, zz) in enumerate(DT):
            on = u > .10 + .46 * (i + .5) / n_
            fl = seg(u, .70 + .025 * i, 1.10 + .025 * i)
            g = ease(seg(u, .64 + .02 * i, .72 + .02 * i))
            p0 = c0 + Vector((x, -.03, zz))
            p1 = p0 + Vector((-1.2 + .35 * i + .3 * math.sin(6 * fl + i), -1.8, .9 + .2 * (i % 3)))
            e.location = p0.lerp(p1, fl) + Vector((0, 0, .10 * math.sin(12 * fl))) if on else (0, 0, -30)
            e.scale = (1 + 1.6 * fl,) * 3
            for q, w in ws:
                w.scale = (max(1e-3, g),) * 3
                w.rotation_euler = (0, -q * .8 * math.sin(26 * t + i) * (fl > 0), 0)
        pw = seg(u, .84, .92)
        CT.put(t, (1.95, 4.75, .25 * math.sin(PI * pw)), -.5, 1.10, (-.4, .8), 1.1, lt - 2.4, .8, -.15, 0, 0, 0)
        dolly(ease(u), (-.75, .85, 1.35), (.35, 1.05, 1.55), (.05, 6, 1.28), (.10, 6, 1.32), lerp(24, 24, u), (.04, -.04))
        return {}
    return anim


def s_cheeks(S, T):
    """Seen from high above: the yard as big as a football pitch with house, fence and tiny lady; from the left a cloud with fat cheeks breathes in, blows: a swarm of pieces spreads like sown seed over the grass; the lady runs with a basket; the cat too, faster."""
    P.air("high53", 1.6)
    meadow(-.03, 134, y=(.8, 40), x=(-24, 24), amp=.05)
    farmhouse((2.9, 11.2, 0), 1.0, -.3)
    for a, bb, y in ((-5.5, 5.5, 13.4),):
        fence(a, bb, y, 13)
    for x, y, s, k in ((-4.9, 12.0, 1.1, 1), (4.9, 8.0, 1.1, 2)):
        tree((x, y, 0), s, k)
    CE = K.empty("cwd", (0, 0, 0))
    cm = K.pbr("g_cl2", (.80, .74, .56), .9, bump=.3, bscale=5)
    for x, zz, r_ in ((0, 0, .62), (-.55, -.05, .50), (.45, -.10, .46), (-.95, -.15, .34), (.0, .38, .46), (-.42, .32, .36), (.36, .28, .34)):
        ball(cm, CE, (x, 0, zz), (r_, r_ * .8, r_ * .85))
    ce = Eyes(CE, (.18, -.50, .22), .95, .14)
    CKS = [ball(cm, CE, (.18 + q * .26, -.44, -.06), .16) for q in (-1, 1)]
    MO = ball(K.pbr("f_mth", (.14, .020, .004), .7), CE, (.22, -.56, -.13), (.05, .04, .05))
    r = random.Random(6)
    IT = []
    for i in range(90):
        x, y = r.uniform(-3.7, 4.2), r.uniform(4.6, 12.6)
        if 1.4 < x and 9.6 < y:
            y -= 4
        IT.append((steak((3, 3, 0, 3, 1, 2)[i % 6], None, r.uniform(.36, .62)), x, y, r.uniform(.8, 1.6), r.uniform(-3, 3)))
    WI = [(K.tube("wnd", [(0, 0, .1 * i) for i in range(7)], .016, K.pbr("g_bnd", (.62, .66, .42), .3, alpha=.7), None, [.1, 1, 1, 1, 1, 1, .1]), r.random(), r.uniform(-1, 1), r.uniform(-1, 1)) for _ in range(14)]
    f, CT = crouch(.72), Cat()
    BA = V.lathe("bsk", [(0, 0), (.13, 0), (.18, .15), (.165, .15), (.12, .02), (0, .02)], O.WOOD(1), None, n=40)
    keylight(1.5, (0, 1.4, 3.5))

    def anim(t, lt, u):
        inn = ease(seg(u, .08, .30)) * (1 - ease(seg(u, .32, .38)))
        bl = seg(u, .32, .38) * (1 - seg(u, .80, .90))
        CE.location = (-2.35 + .06 * math.sin(2 * t) - .12 * inn, 4.9, 2.75 + .05 * math.sin(1.7 * t))
        CE.scale = (1 + .10 * inn, 1 + .1 * inn, 1 + .10 * inn)
        CE.rotation_euler = (0, .18 * bl - .12 * inn, .55)
        ce.put((.6, -.5), .9 - .4 * bl, lt - 1.4, .5 - 1.0 * bl)
        for o in CKS:
            o.scale = (.12 + .13 * inn + .06 * bl,) * 3
        MO.scale = (.04 + .05 * inn + .03 * bl, .05, .03 + .07 * inn + .03 * bl)
        src = Vector((-1.85, 4.4, 2.60))
        for i, (o, x, y, v, w) in enumerate(IT):
            q = seg(u, .34 + .30 * (i / 90), .34 + .30 * (i / 90) + .20)
            if q <= 0:
                o.location = (0, 0, -30)
                continue
            d = Vector((x, y, .06))
            o.location = src.lerp(d, q) + Vector((0, 0, .9 * v * math.sin(PI * q)))
            o.rotation_euler = (-PI / 2 * q + (1 - q) * 3 * w, 4 * w * (1 - q), w)
        for o, p, a, c in WI:
            q = (1.3 * t + p) % 1
            if bl > .1:
                A.pts(o, [src + Vector(((3.4 + a) * (q + .045 * i), (3.0 + 2.0 * c) * (q + .045 * i), -.9 * (q + .045 * i) + .25 * math.sin(7 * (q + .045 * i) + a * 5))) for i in range(7)])
            else:
                A.pts(o, [(0, 0, -30 - .1 * i) for i in range(7)])
        k = seg(u, .50, 1.0)
        a = 5.5 * k
        fx, fy = .4 + .9 * math.sin(a), 6.9 - .8 * math.cos(a)
        f.R.location, f.R.rotation_euler = (fx, fy, .04 * abs(math.sin(11 * t)) * (k > 0)), (0, .07 * math.sin(11 * t) * (k > 0), 1.2 * math.cos(a) * (k > 0))
        f.pose(t, look=(0, -.4) if k > 0 else (-.6, .6), wide=1.4, brow=1.1, blink=9, a=(.26, -.38, .88), b=(-.26, -.38, .88))
        BA.location = (fx + .1 * math.sin(a), fy - .36, .62)
        a2 = 7.5 * k + 1
        CT.put(t, (.2 + 1.9 * math.sin(a2), 6.6 - 1.5 * math.cos(a2), .06 * abs(math.sin(14 * t)) * (k > 0)), PI / 2 + (.0 if math.cos(a2) > 0 else PI), .72, (0, .1), 1.2, 9, .8, 0, .8, 0, 0)
        dolly(ease(u), (-.65, -.25, 4.9), (.45, .35, 4.2), (-.45, 6.6, .95), (.25, 7.0, .60), lerp(21, 22, u), (.05, -.05))
        return {}
    return anim


def s_abacus(S, T):
    """An abacus as wide as a bed: on the wires small vultures sit instead of beads; Burghi pushes them from left to right, click, click, loses count; one falls asleep, one flies off; smoke from his ears; he takes off his wheel cap and counts bolts."""
    P.air("labo53", 1.6)
    room(3, 7.8)
    fr = O.WOOD(1)
    for q in (-1, 1):
        hb(fr, None, (.35 + q * 1.55, 5.9, 1.30), (.055, .06, 1.02), bevel=.015)
    for zz in (.30, 2.30):
        hb(fr, None, (.35, 5.9, zz), (1.62, .06, .055), bevel=.015)
    hb(fr, None, (.35, 5.9, .12), (1.3, .30, .12), bevel=.02)
    ZZ = [.62, 1.06, 1.50, 1.94]
    for zz in ZZ:
        cyl(BRAS(), None, (.35, 5.9, zz), .014, 3.05, (0, PI / 2, 0))
    BD = []
    r = random.Random(3)
    for j, zz in enumerate(ZZ):
        for i in range(6):
            E = K.empty("vbd", (0, 0, 0))
            ball(FEA(0), E, (0, 0, .11), (.105, .095, .135))
            ball(FEA(2), E, (0, -.035, .10), (.070, .065, .10))
            for q in (-1, 1):
                ball(FEA(1), E, (q * .095, .01, .10), (.030, .075, .115), (0, q * .15, 0))
            ball(HEADR(), E, (0, -.05, .27), (.052, .058, .050))
            K.tube("vbk", [(0, -.09, .265), (0, -.14, .262), (0, -.155, .235)], .017, K.pbr("g_bek", (.80, .68, .42), .35, coat=.5), E, [1.2, 1, .3])
            for i2 in range(6):
                ball(FEA(2), E, (.052 * math.cos(i2), -.03 + .045 * math.sin(i2), .222), .026)
            ey = Eyes(E, (0, -.092, .290), .32, .036)
            BD.append((E, ey, j, i))
    b = burghi()
    SM = [(ball(K.pbr("g_smk2", (.62, .54, .37), .9, alpha=.62), None, (0, 0, -30), .05), i / 14) for i in range(14)]
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        n_ = 15
        k = seg(u, .06, .74) * n_
        order = [(3, i) for i in range(5, -1, -1)] + [(2, i) for i in range(5, -1, -1)] + [(1, i) for i in (5, 4, 3)]
        cur = order[min(n_ - 1, int(k))]
        for E, ey, j, i in BD:
            x0, x1 = .35 - 1.38 + .235 * i, .35 + 1.38 - .235 * (5 - i)
            q = 0
            if (j, i) in order:
                a = order.index((j, i))
                q = ease(min(1, max(0, (k - a) * 1.6)))
            E.location = (lerp(x0, x1, q), 5.90, ZZ[j] - .02)
            E.rotation_euler = (0, .25 * math.sin(PI * q) + .03 * math.sin(4 * t + i + j), .12 * math.sin(i + 2 * j))
            E.scale = (1.05,) * 3
            sl = (j, i) == (0, 2)
            ey.put((.6 * math.sin(1.3 * t + i + j), 0), .8 if not sl else .1, .05 if sl else (t + .37 * i + .9 * j) % 3.5, .4)
            if (j, i) == (0, 5):
                f_ = seg(u, .58, .84)
                if f_ > 0:
                    E.location = Vector((x0, 5.9, ZZ[0])) + Vector((2.6 * f_, -1.6 * f_, 2.6 * f_ + .1 * math.sin(30 * f_)))
                    E.rotation_euler = (0, .3 * math.sin(40 * f_), 0)
        ov = seg(u, .74, .80)
        fy = lerp(ZZ[cur[0]], 1.4, ov)
        bu(T, t, lt, b, -1.65, 5.05, .75, z=.02, look=(.7 * math.sin(3 * t) if ov > .5 else .6, .2), wide=1.0 + .6 * ov, brow=.2 + .9 * ov, tilt=.05 * math.sin(4 * t) + .15 * ov * math.sin(14 * t), arms=(1.6 + .5 * (fy - 1.0) + .1 * math.sin(PI * 2 * (k % 1)), 1.4 + .8 * ov), blink=lt - 1.8)
        for i, (o, p) in enumerate(SM):
            q = (1.2 * t + p) % 1
            s = -1 if i % 2 else 1
            o.location = (-1.65 + s * (.38 + .35 * q), 5.0, 1.65 + .6 * q) if ov > 0 else (0, 0, -30)
            o.scale = (.03 + .07 * q * (1 - q) * 4 * .5,) * 3
        dolly(ease(u), (.45, .65, 1.65), (-.25, .95, 1.45), (.05, 6, 1.30), (-.15, 6, 1.32), lerp(22, 24, u), (-.04, .04))
        return {}
    return anim


def s_flock(S, T):
    """Through a gate of golden clouds comes the flock: tens of birds in a slow spiral, near ones large, far ones like dust; Ziad stands in the hatch of the yellow van that hangs under two of them on ropes, and counts with a finger."""
    P.air("high53", 1.6)
    CL = [(cloud(None, s, 60 + i), x, y, zz) for i, (x, y, zz, s) in enumerate(((-4.6, 13, 1.0, 2.0), (4.8, 14, .6, 2.1), (-6.5, 20, 4.6, 2.4), (6.8, 21, 4.4, 2.3), (0, 24, -1.6, 2.6), (-2.4, 17, -1.2, 1.5), (2.8, 18, -.8, 1.4)))]
    FY = []
    r = random.Random(12)
    for i in range(26):
        FY.append((Flyer(None, "flk%d" % i, face=True), r.uniform(1.2, 5.2), r.uniform(-1.6, 3.6), r.uniform(.18, .34), r.uniform(0, 6.28)))
    VN = Van(.80)
    z = ziad()
    T1 = [Flyer(None, "tow%d" % i) for i in range(2)]
    RP = [K.tube("rop", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .014, K.pbr("g_rop", (.58, .42, .18), .95, bump=1., bscale=40), None) for _ in range(2)]
    keylight(1.5, (0, 1.3, 2.0))

    def anim(t, lt, u):
        for c, x, y, zz in CL:
            c.location = (x + .08 * t * (-1 if x < 0 else 1), y, zz + .05 * math.sin(t + x))
        for i, (F, r_, hh, w, p) in enumerate(FY):
            a = w * t * 1.4 + p
            y = 14.5 + 1.6 * r_ * math.sin(a) - 1.8 * u
            F.put(t, (r_ * math.cos(a), y, 2.3 + hh * .9 + .25 * math.sin(2 * a)), (.15, -.30, a + PI), 1.05, .20, .06 * math.sin(2.5 * t + i) * (i % 3 == 0) * 3, (0, 0), .7, (t + .31 * i) % 4)
        g = .10 * math.sin(1.1 * t)
        p = Vector((-.55 + .5 * u + g, 5.6, .20 + .06 * math.sin(1.7 * t)))
        VN.put(tuple(p), .12 * math.sin(.9 * t), t, 0, .05 * math.sin(1.1 * t), 0)
        z.location = p + Vector((-.22, .10, .52))
        zi(T, t, z, (.46, -.36, 1.60 + .06 * math.sin(6 * t), -1.2, .1), (-.34, -.28, 1.05, .6, .2), 1, yaw=.25 * math.sin(1.4 * t), pitch=-.10, brows=1.0, blink=lt - 1.9)
        for i, (F, o) in enumerate(zip(T1, RP)):
            q = -1 if i == 0 else 1
            c = p + Vector((q * 1.25 - .05, .30, 2.55 + .10 * math.sin(2.6 * t + 2 * i)))
            F.put(t, c, (.05, .10 * math.sin(2 * t + i), .25), 1.15, .20, .45 * math.sin(6 * t + 1.5 * i), (0, -.2), .8, lt - 2.2 - i, -.3)
            a_ = p + Vector((q * .62 - .15, .10, 1.10))
            A.pts(o, [a_, (a_ + c) / 2, c + Vector((0, 0, -.12))])
        dolly(ease(u), (-.45, -.15, 1.35), (.45, .15, 1.75), (.0, 6, 1.62), (.05, 6, 1.70), lerp(21, 21, u), (-.05, .06))
        return {}
    return anim


def s_halt(S, T):
    """Burghi lifts a stamp as big as himself over the file, runs up, jumps; Ziad holds a single finger under it: it stands still in the air, Burghi dangles from the handle; Ziad turns the stamp over: on its foot a question mark; Burghi slides down."""
    P.air("labo53", 1.6)
    room(0, 7.8)
    table(.35, 5.4, 1.0, .55, .56)
    PP = hb(L0.PAPR(), None, (.35, 5.25, .575), (.50, .36, .012), bevel=.002)
    for k in range(5):
        hb(INK(), None, (.35, 5.42 - .10 * k, .590), (.38 - .08 * (k == 4), .010, .001), bevel=0)
    SM = K.empty("smp", (0, 0, 0))
    V.lathe("smp", [(0, .22), (.20, .22), (.09, .30), (.06, .40), (.06, .56), (.13, .62), (.20, .72), (.20, .80), (.13, .90), (0, .93)], O.WOOD(1), SM, n=60)
    cyl(BRAS(), SM, (0, 0, .15), .36, .14, n=80, bevel=.02)
    cyl(RED(), SM, (0, 0, .05), .34, .06, n=80)
    q_ = V.digits("؟", IVOR(), .52, .012, .004, SM, (0, 0, 0))
    q_.rotation_euler = (PI, 0, 0)
    q_.location = (0, .18, .012)
    b, z = burghi(), ziad()
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        rn = seg(u, .06, .30)
        jp = seg(u, .30, .40)
        st = ease(seg(u, .58, .70))
        sl = seg(u, .60, .72)
        z0 = Vector((.25, 5.20, 1.14))
        if jp <= 0:
            bx, bz = lerp(-2.6, -1.15, rn), .02 + .04 * abs(math.sin(14 * t)) * (rn > 0)
            sp = Vector((bx + .25, 4.95, 1.75 + .03 * math.sin(14 * t)))
        else:
            bx = lerp(-1.15, -.30, ease(jp))
            bz = lerp(.02, .60, ease(jp)) + .55 * math.sin(PI * jp) + .03 * math.sin(6 * t) * (jp >= 1)
            sp = Vector((-.90, 4.95, 1.75)).lerp(z0, ease(jp)) + Vector((0, 0, .75 * math.sin(PI * jp)))
        if sl > 0:
            bz = lerp(.60, .02, ease(sl))
            bx = lerp(-.30, -1.05, ease(sl))
        SM.location = sp + Vector((0, 0, .32 * st))
        SM.rotation_euler = (-(PI / 2 + .10) * st, .06 * math.sin(6 * t) * (jp >= 1) * (1 - st) + .25 * (jp <= 0), 0)
        dg = (jp >= 1) * (1 - ease(sl))
        bu(T, t, lt, b, bx, 5.0 + .30 * dg, .5, z=bz, look=(.6, .1) if u < .4 else (.8, .3), wide=1.1 + .5 * (u > .42), brow=.6 + .5 * (u > .42), tilt=.18 * math.sin(6 * t) * dg, arms=(2.6 if u < .60 else 1.5, 2.6 if u < .60 else 1.5), blink=lt - 2.6)
        z.location = (1.50, 5.75, .02)
        tp = Vector((.62, 5.15, 1.15)) - Vector(z.location)
        up = ease(seg(u, .22, .32))
        tx = Vector((-.30, -.19, .98)).lerp(Vector((max(-.64, tp.x), -.46, 1.18)), up)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (tx.x, tx.y, tx.z, lerp(1.05, -.5, up), .1), 1, yaw=-.45 + .2 * st, pitch=.02, brows=.4 + .4 * st, blink=lt - 2.0)
        dolly(ease(u), (-.75, .75, 1.75), (.25, 1.15, 1.55), (-.25, 6, 1.28), (.10, 6, 1.30), lerp(22, 25, u), (.04, -.04))
        return {}
    return anim


def s_jigsaw(S, T):
    """A jigsaw as big as a carpet stands on the easel wall: vulture, sky, falling dinner; one hole in the middle; Ziad looks in the box, under the box, in his cap; everybody looks: the cat sits on the last piece and lifts her nose; Ziad smiles and shrugs."""
    P.air("labo53", 1.6)
    room(4, 8.0)
    X0, Z0, s = -.35, 1.72, .40
    nx, nz = 6, 5
    hb(O.WOOD(1), None, (X0, 7.05, Z0), (nx * s / 2 + .10, .04, nz * s / 2 + .10), bevel=.02)
    sky = [K.pbr("g_js%d" % i, c, .7, bump=.2, bscale=14) for i, c in enumerate(((.20, .44, .37), (.27, .50, .39), (.38, .55, .37), (.55, .60, .33), (.20, .32, .065)))]
    hole = (3, 2)

    def piece(par, m, x, zz, k):
        hb(m, par, (x, 0, zz), (s * .485, .020, s * .485), bevel=.014)
        if k & 1:
            cyl(m, par, (x + s * .50, .001, zz), s * .13, .040, (PI / 2, 0, 0), n=24)
        if k & 2:
            cyl(m, par, (x, .001, zz + s * .50), s * .13, .040, (PI / 2, 0, 0), n=24)
    JB = K.empty("jgs", (X0, 6.98, Z0))
    for i in range(nx):
        for j in range(nz):
            if (i, j) == hole:
                continue
            k = (1 if i < nx - 1 and (i + 1, j) != hole else 0) | (2 if j < nz - 1 and (i, j + 1) != hole and (i + j) % 2 else 0)
            piece(JB, sky[4 - j], (i - (nx - 1) / 2) * s, (j - (nz - 1) / 2) * s, k)
    # the picture: a bird over the hole, pieces of dinner below
    PIC = K.empty("pic", (0, -.026, 0), JB)
    fd = FEA(0)
    for q in (-1, 1):
        K.mesh("pwg", [(q * .06, 0, .50), (q * .50, 0, .74), (q * .98, 0, .66), (q * 1.02, 0, .58), (q * .80, 0, .56), (q * .55, 0, .48), (q * .10, 0, .32)], [tuple(range(7))], fd, PIC, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    ball(fd, PIC, (0, 0, .44), (.11, .010, .20))
    ball(HEADR(), PIC, (0, -.012, .66), (.065, .010, .060))
    for x, zz, k in ((-.62, -.30, 0), (-.10, -.62, 1), (.72, -.22, 3), (-.98, .02, 3), (.40, -.74, 0)):
        o = steak(k, PIC, .34)
        o.location, o.scale = (x, 0, zz), (.34, .05, .34)
    z, b = ziad(), burghi()
    CT = Cat()
    LP = K.empty("lpc", (0, 0, 0))
    piece(LP, sky[1], 0, 0, 1)
    BX = K.empty("bxx", (0, 0, 0))
    hb(MUST(), BX, (0, 0, .09), (.26, .20, .09), bevel=.01)
    hb(INK(), BX, (0, 0, .182), (.24, .18, .002), bevel=0)
    keylight(1.4, (0, 1.6, 2.1))

    def anim(t, lt, u):
        k = seg(u, .06, .34)
        tn = ease(seg(u, .28, .36)) * (1 - ease(seg(u, .46, .52)))
        lk = ease(seg(u, .52, .60))
        sh = ease(seg(u, .74, .82))
        z.location = (1.35, 5.4, .02)
        h = (.22, -.42, 1.10)
        zi(T, t, z, (.44, -.30, 1.16 + .04 * sh, .6, .1) if sh > .3 else h + (-.3, .1), (-.44, -.30, 1.16 + .04 * sh, .6, .1) if sh > .3 else (-.22, -.42, 1.10, -.3, .1), 1, yaw=-.25 * lk * (1 - sh), pitch=.22 * (1 - lk) + .18 * lk * (1 - sh), tilt=.08 * sh, brows=.4 + .7 * sh, blink=lt - 1.7)
        BX.location = Vector((1.35, 4.86, 1.06)) if u < .72 else Vector((1.35, 4.86, 1.06)).lerp(Vector((1.95, 4.5, .02)), ease(seg(u, .72, .80)))
        BX.rotation_euler = (PI * tn, .10 * math.sin(20 * t) * (.34 < u < .48), 0)
        bu(T, t, lt, b, -1.80, 5.4, .45, z=.02, look=(.5, .3) if u < .5 else (.6, -.7), wide=1.0 + .4 * lk, brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.5, 1.4), blink=lt - 2.3)
        no = seg(u, .62, .68)
        CT.put(t, (-.35, 4.85, .05), .12, 1.20, (.2 * math.sin(2 * t), 0) if u < .56 else (.5, .9), .9, lt - 2.8, .2 + .5 * no, -.22 * no, .7 * (u > .84), .1, .3 * no)
        LP.location, LP.rotation_euler = (-.25, 4.75, .025), (PI / 2, 0, .4)
        dolly(ease(u), (-.75, .55, 1.95), (.35, 1.15, 1.45), (-.35, 6, 1.38), (-.10, 6, 1.18), lerp(22, 24, u), (.04, -.04))
        return {}
    return anim


def s_bubbles(S, T):
    """Mrs. Crouch blows soap bubbles through a ring as big as a wheel; in every bubble floats a chop, a sausage, one with the cat inside; Burghi runs on his wheel under them with a soap beard; pop, pop; they bow to us out of the foam."""
    P.air("dusk53", 1.7)
    yard(139, (4.7, 14), -.3, ((-5.6, 13.5, 1.5, 1),), ((-9, .8, 12),))
    f = crouch(1.0)
    KT = Kettle((-1.75, 5.9, 0), .95, True)
    RG = K.empty("wnd", (0, 0, 0))
    ring(BRAS(), RG, (0, 0, .46), .30, .020, (PI / 2, 0, 0))
    cyl(O.WOOD(2), RG, (0, 0, -.02), .018, .36)
    sk = K.pbr("g_skn", (.80, .84, .58), .03, coat=1., alpha=.20)
    ball(sk, RG, (0, 0, .46), (.285, .006, .285))
    bm = K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22)
    r = random.Random(5)
    BB = []
    for i in range(9):
        e = K.empty("bbl", (0, 0, 0))
        R_ = r.uniform(.22, .40) if i != 4 else .56
        ball(bm, e, (0, 0, 0), R_)
        ball(glow("g_glt", (1, .95, .75), 1.2), e, (-R_ * .45, -R_ * .72, R_ * .48), R_ * .07)
        o = None
        if i != 4:
            o = steak((0, 2, 3, 1)[i % 4], e, R_ * 1.15)
        BB.append((e, o, i / 9, r.uniform(-.5, .5), R_))
    CT = Cat()
    b = burghi()
    FO = K.empty("foa", (0, 0, 0))
    for i in range(16):
        a = PI * (1.05 + .9 * i / 15)
        ball(K.pbr("g_foa", (.86, .78, .54), .35, coat=.6, sss=.1), FO, (.27 * math.cos(a), -.33 - .04 * math.sin(3 * i), .20 * math.sin(a) - .06), r.uniform(.055, .095))
    keylight(1.35, (0, 1.5, 1.9))

    def anim(t, lt, u):
        KT.put(t, .8, 1.5 * t)
        f.R.location, f.R.rotation_euler = (-.75, 5.3, 0), (0, 0, .35)
        bl = .5 + .5 * math.sin(3 * t)
        bow = math.sin(PI * seg(u, .82, .98))
        f.pose(t, look=(.6, .4), wide=.9, brow=.7, nod=.35 * bow, lean=.18 * bow, talk=.5 * bl, blink=lt - 1.8, a=(.22, -.42, 1.10), b=(-.34, -.14, .62))
        rt = Matrix.Rotation(.35, 3, "Z")
        w = Vector((-.75, 5.3, 0)) + rt @ Vector((.22, -.44, 1.14))
        RG.location, RG.rotation_euler = w, (0, .18 + .08 * math.sin(3 * t), .6)
        c0 = w + Vector((.08, 0, .46))
        for i, (e, o, p, y, R_) in enumerate(BB):
            q = (.16 * t + p) % 1 if i != 4 else seg(u, .10, 1.05)
            g = ease(min(1, q * 7))
            e.location = c0 + Vector((2.9 * q, y * q * 1.6 - .3 * q, .55 * math.sin(3.0 * q) + .5 * q + .08 * math.sin(3 * t + 5 * p)))
            e.scale = (max(1e-3, g * (1 + .04 * math.sin(8 * t + i))), max(1e-3, g), max(1e-3, g * (1 - .04 * math.sin(8 * t + i))))
            if o:
                o.rotation_euler = (0, .8 * t + i, .3)
            if i == 4:
                CT.put(t, Vector(e.location) + Vector((0, 0, -.40 * g)), -.2 + .3 * math.sin(t), .62 * max(.02, g), (0, 0), 1.4, 9, 1.0, 0, 0, 0, 0)
        k = .5 + .5 * math.sin(1.7 * t)
        x = lerp(.55, 1.55, k)
        bu(T, t, lt, b, x, 5.0, .1, z=.02 + .03 * abs(math.sin(9 * t)), look=(-.2, .6 - .7 * bow), wide=1.2, brow=1.0, tilt=.10 * math.cos(1.7 * t), nod=.35 * bow, arms=(2.1 + .3 * math.sin(6 * t), 2.1 - .3 * math.sin(6 * t)), blink=lt - 2.4)
        FO.location, FO.rotation_euler = (x + .02, 4.98 - .10 * bow, 1.60 - .10 * bow), (.35 * bow, .10 * math.cos(1.7 * t), .1)
        dolly(ease(u), (-.55, .45, 1.45), (.35, .75, 1.25), (-.10, 6, 1.35), (.15, 6, 1.32), lerp(21, 23, u), (.04, -.04))
        return {}
    return anim
