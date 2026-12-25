"""FILM 51, scene 9: the white line.

Lines: 0 Z after a year... Nizar went to a museum in Italy! | 1 B and did he eat the pizza? | 2 Z no, he saw many bones... and long spines! | 3 B sir! stop! these are your spines! | 4 Z Nizar looked inside them... and saw a white line! | 5 B it is the same line! so they are from one dinosaur! | 6 Z perhaps! but from what place did they come? | 7 B the owner of the moustache knows! | 8 Z right! but how do you find a moustache... in a whole country?"""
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
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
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
SOURCES = [(0, 0, "National Geographic"), (2, 2, "National Geographic"), (4, 4, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tower)), dict(t0=w(1) - .3, f=live(s_pizza)), dict(t0=w(2) - .3, f=live(s_cellar)), dict(t0=w(3) - .3, f=live(s_yours)),
            dict(t0=w(4) - .3, f=live(s_inside)), dict(t0=w(5) - .3, f=live(s_match)), dict(t0=w(6) - .3, f=live(s_globe)), dict(t0=w(7) - .3, f=live(s_knows)),
            dict(t0=w(8) - .3, f=live(s_country))]


def s_tower(S, T):
    """A small blue-green three-wheeled van rattles along a wavy road between cypress trees; Nizar at the wheel, his rucksack on the roof; ahead the museum with columns and a big spine as a flag; the road rolls itself out before the van like a carpet."""
    P.air("rive51", 1.45)
    dunes(0, 51, (1.5, 26), (-14, 14), .14, K.pbr("b_it1", (.20, .26, .075), .95, bump=.8, bscale=9))
    r = random.Random(5)
    for i in range(15):
        x, y = -7 + 1.0 * i + r.uniform(-.3, .3), r.uniform(9, 14)
        s = r.uniform(.8, 1.3)
        V.lathe("cyp", [(0, 0), (.10, 0), (.10, .25), (.30, .40), (.36, .95), (.24, 1.9), (.06, 2.9), (0, 3.0)], (OLIV(), SKIN())[i % 2], None, n=26).location = (x, y, 0)
    M_ = K.empty("mus", (4.0, 9.4, 0))
    st = K.pbr("b_mrb", (.62, .52, .32), .7, bump=.3, bscale=14)
    hb(st, M_, (0, .4, 1.1), (1.7, .5, 1.1), bevel=.01)
    for i in range(5):
        cyl(IVOR(), M_, (-1.4 + .70 * i, -.25, 1.15), .11, 1.9, n=30)
    hb(IVOR(), M_, (0, -.1, 2.20), (1.85, .5, .10), bevel=.01)
    K.mesh("mus", np.array([(-1.9, -.55, 2.3), (1.9, -.55, 2.3), (0, -.55, 3.05)]), [(0, 1, 2)], S0.TOM(), M_, smooth=False)
    for i in range(3):
        hb(IVOR(), M_, (0, -.45 - .16 * i, .21 - .08 * i), (1.8 + .1 * i, .12, .04), bevel=.004)
    spine(M_, (0, -.2, 3.0), 1.3)
    n = 60
    RD = K.mesh("rod", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("b_rod", (.50, .36, .17), .95, bump=.5, bscale=14), None)
    q = np.linspace(0, 1, n)
    rx, ry = -6.0 + 9.6 * q, 5.3 + 2.4 * q ** 2 + .35 * np.sin(7 * q)
    VN = K.empty("van", (0, 0, 0))
    hb(PETR(), VN, (-.42, 0, .62), (.52, .38, .40), bevel=.05)
    hb(PETR(), VN, (.36, 0, .52), (.32, .36, .30), bevel=.08)
    hb(K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), VN, (.42, 0, .98), (.24, .34, .20), bevel=.05)
    hb(PETR(), VN, (.34, 0, 1.22), (.34, .38, .03), bevel=.02)
    hb(IVOR(), VN, (-.42, -.385, .62), (.36, .006, .16), bevel=0)
    for i in range(3):
        o = K.tube("van", [(-.62 + .20 * i, -.395, .50), (-.62 + .20 * i, -.395, .74)], .022, S0.TOM(), VN, [1.5, .9, .9])
        del o
    WH = [cyl(INK(), VN, p, .17, .09, (PI / 2, 0, 0), n=30) for p in ((-.62, -.34, .17), (-.62, .34, .17), (.44, 0, .17))]
    for w in WH:
        hb(BRAS(), w, (0, 0, .05), (.10, .02, .006), bevel=0)
    ball(glow("b_hlt", (1, .80, .44), 1.6), VN, (.69, 0, .60), (.05, .09, .09))
    ball(OLIV(), VN, (-.42, 0, 1.16), (.30, .20, .16))
    f = nizar(.62, bag=False)
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        v = lerp(.10, .84, ease(seg(u, -.1, 1.05)))
        hd = np.clip((v + .13 - q) / .10, 0, 1)
        lift = .55 * np.clip((q - v - .06) / .08, 0, 1) * (hd > 0)
        k = np.where(hd > 0, 1, 0)
        A.put(RD, np.concatenate([np.stack([np.where(k, rx, rx[max(0, int(k.sum()) - 1)]), ry + d, .20 + lift + .0 * q], -1) for d in (-.42, .42)]).reshape(-1, 3))
        i = min(n - 2, int(v * (n - 1)))
        x, y = np.interp(v, q, rx), np.interp(v, q, ry)
        an = math.atan2(ry[i + 1] - ry[i], rx[i + 1] - rx[i])
        j = abs(math.sin(9 * t))
        VN.location, VN.rotation_euler = (x, y, .22 + .04 * j), (.03 * math.sin(9 * t), .02 * math.sin(7 * t), an)
        for w in WH:
            w.rotation_euler = (PI / 2, 0, 0)
            w.rotation_euler.rotate_axis("Z", -6 * x)
        f.R.location, f.R.rotation_euler = (x + .33 * math.cos(an), y + .33 * math.sin(an), .42 + .04 * j), (0, 0, an + 1.0)
        f.pose(t, (.4, .1), .6, .6, 0, 0, .05 * math.sin(7 * t), .05, 0, lt - 1.6, a=(.16, -.34, .60), b=(-.16, -.34, .60))
        dolly(ease(u), (-2.2, -.4, 1.45), (1.0, .15, 1.75), (-2.3, 6, .95), (1.75, 7.6, 1.35), lerp(24, 23, u), (-.05, .05))
        return {}
    return anim


def s_pizza(S, T):
    """A pizza as big as a cartwheel flies through the picture, turning, cheese in long threads; Burghi under it with a knife and fork as tall as he is; on it olives, mushrooms and, on one slice, a tiny sail."""
    P.air("rain51", 1.45)
    room(3, 8.4, 5)
    b = clerk()
    BB = bpy.data.objects["b_body"]
    K.mesh("nap", np.array([(-.20, -.20, .44), (.20, -.20, .44), (.16, -.31, .20), (0, -.33, .08), (-.16, -.31, .20)]), [(0, 1, 2, 3, 4)], IVOR(), BB, smooth=False)
    PT_ = K.empty("pit", (0, 0, 0))
    PZ = K.empty("piz", (0, 0, 0), PT_)
    r = random.Random(4)
    crust, sauce, cheese = K.pbr("b_crs2", (.62, .33, .095), .8, bump=.6, bscale=12), K.pbr("b_sau", (.62, .12, .030), .5, coat=.4, bump=.3, bscale=9), K.pbr("b_che", (.86, .62, .20), .45, coat=.4, bump=.4, bscale=7)
    SLC = []
    for i in range(8):
        E = K.empty("slc", (0, 0, 0), PZ)
        a0, a1 = i * PI / 4 + .02, (i + 1) * PI / 4 - .02
        n = 10
        an = np.linspace(a0, a1, n)
        for m, R_, zz in ((crust, 1.0, 0.), (sauce, .90, .030), (cheese, .86, .045)):
            c = np.array([[0, 0, zz]])
            K.mesh("slc", np.concatenate([c, np.stack([R_ * np.cos(an), R_ * np.sin(an), 0 * an + zz], -1)]), [(0, j + 1, j + 2) for j in range(n - 1)], m, E, smooth=False)
        K.tube("slc", [(.96 * math.cos(q), .96 * math.sin(q), .03) for q in np.linspace(a0, a1, 5)], .065, crust, E)
        am = (a0 + a1) / 2
        for j in range(3):
            q, rr = am + r.uniform(-.22, .22), .30 + .20 * j
            if (i + j) % 3 == 0:
                ring(INK(), E, (rr * math.cos(q), rr * math.sin(q), .065), .045, .018)
            elif (i + j) % 3 == 1:
                cyl(S0.TOM(), E, (rr * math.cos(q), rr * math.sin(q), .060), .085, .02, n=30)
            else:
                ball(OLIV(), E, (rr * math.cos(q), rr * math.sin(q), .065), (.075, .035, .012), (0, 0, q))
        SLC.append((E, am))
    MN = Spino("croc", "short", "thin", par=SLC[5][0])
    TH = [K.tube("thr", [(0, 0, .1 * i) for i in range(5)], .016, cheese, None, [1.6, .8, .6, .8, 1.6]) for _ in range(5)]
    FK, KN = K.empty("frk", (0, 0, 0)), K.empty("knf", (0, 0, 0))
    K.tube("frk", [(0, 0, 0), (0, 0, .9)], .028, STEEL(), FK, [1.3, .8])
    hb(STEEL(), FK, (0, 0, .94), (.10, .014, .04), bevel=.01)
    for q in (-1, 0, 1):
        cyl(STEEL(), FK, (.085 * q, 0, 1.10), .012, .30, n=10)
    K.tube("knf", [(0, 0, 0), (0, 0, .55)], .032, O.WOOD(2), KN)
    hb(STEEL(), KN, (.02, 0, .88), (.055, .008, .36), bevel=.006)
    keylight(1.45, (0, 2.0, 1.7))

    def anim(t, lt, u):
        go = ease(seg(u, 0, .34))
        out = ease(seg(u, .80, .96))
        PT_.location = (lerp(-4.2, .55, go) + 5.5 * out, 5.8, 1.95 + .45 * math.sin(PI * go) + .06 * math.sin(3 * t) + .5 * out)
        PT_.rotation_euler, PZ.rotation_euler = (.95, .10 * math.sin(2 * t), 0), (0, 0, 1.3 * t + 2 * go)
        PT_.scale = (1.15,) * 3
        pl = ease(seg(u, .44, .58)) * (1 - out)
        for i, (E, am) in enumerate(SLC):
            k = pl if i == 5 else 0
            E.location = (.34 * k * math.cos(am), .34 * k * math.sin(am), .25 * k)
        MN.put(t, (.55 * math.cos(SLC[5][1]), .55 * math.sin(SLC[5][1]), .06), 0, .15, .05, (.5, .42, 0), 0, (0, 0), 1.1, lt - 1.9, 1.0, .1)
        bpy.context.view_layer.update()
        E, am = SLC[5]
        for i, o in enumerate(TH):
            q = am + .09 * (i - 2)
            a = E.matrix_world @ Vector((.45 * math.cos(q), .45 * math.sin(q), .045))
            c = PZ.matrix_world @ Vector((.40 * math.cos(q + (.45 if i > 2 else -.45)), .40 * math.sin(q + (.45 if i > 2 else -.45)), .045))
            A.pts(o, [a.lerp(c, j / 4) - Vector((0, 0, .16 * pl * math.sin(PI * j / 4))) for j in range(5)] if pl > .05 else [(0, 0, -9 - .1 * j) for j in range(5)])
        s = math.sin(8 * t)
        bu(T, t, lt, b, -1.35 + .3 * go, 5.0, .15, z=.0, look=(lerp(-.6, .6, go), .9), wide=1.35, brow=1.1, tilt=.07 * s, arms=(2.0 + .12 * s, 2.0 - .12 * s), blink=lt - 1.3)
        x = -1.35 + .3 * go
        FK.location, FK.rotation_euler = (x + .60, 4.80, .72 + .06 * s), (0, .12 + .06 * s, 0)
        KN.location, KN.rotation_euler = (x - .60, 4.80, .72 - .06 * s), (0, -.12 + .06 * s, 0)
        dolly(ease(u), (.35, -.1, 1.15), (-.35, .25, 1.55), (-.15, 5.6, 1.55), (.05, 5.6, 1.45), lerp(22, 23, u), (.06, -.06))
        return {}
    return anim


def s_cellar(S, T):
    """Down the stairs to the cellar: one lamp switches on, a second, a third; from the dark comes table after table, and on them lies the animal: ribs, jaws, toes; along the wall the spines lean like oars; Nizar's mouth falls open."""
    P.air("nite51", 1.5)
    hb(K.pbr("b_cew", (.070, .095, .065), .95, bump=.8, bscale=5), None, (0, 11, 2.4), (10, .05, 2.8), bevel=0)
    hb(K.pbr("b_cef", (.10, .075, .040), .5, coat=.4, bump=.5, bscale=6), None, (0, 6, -.06), (10, 7, .05), bevel=0)
    for i in range(7):                                               # arches of brick
        x = -5.4 + 1.8 * i
        K.tube("arc", [(x - .9, 10.6, 1.9), (x - .7, 10.6, 2.8), (x, 10.6, 3.3), (x + .7, 10.6, 2.8), (x + .9, 10.6, 1.9)], .12, K.pbr("b_brk", (.34, .13, .050), .95, bump=.8, bscale=9), None)
        cyl(K.pbr("b_brk", (.34, .13, .050), .95, bump=.8, bscale=9), None, (x - .9, 10.6, .95), .14, 1.9, n=20)
    LG = []
    for i, (x, y) in enumerate(((-2.2, 6.4), (.6, 7.4), (3.2, 8.6))):
        table(x, y, 1.1, .5, .66)
        hb(PETR(), None, (x, y, .665), (1.05, .46, .008), bevel=0)
        E = K.empty("lmp", (x, y, 2.45))
        K.prim("cone", "lmp", S0.SHADE(), E, radius1=.30, radius2=.06, depth=.20, vertices=50)
        gb = ball(glow("b_blb", (1, .78, .40), 2.6), E, (0, 0, -.09), .09)
        K.tube("lmp", [(0, 0, .1), (0, 0, 3)], .010, INK(), E)
        LG.append((E, gb, K.light("SPOT", (x, y - .2, 2.35), 1, (1, .80, .48), .12, (x, y, 0), angle=88), i))
    r = random.Random(4)
    for i in range(5):                                               # ribs on the first table
        x = -3.0 + .36 * i
        K.tube("rib", [(x, 6.15, .72), (x + .10, 6.4, .98), (x + .06, 6.7, .74)], .034, BONE(), None, [1.2, 1, .5])
    K.tube("jaw", [(-.4, 7.4, .76), (0, 7.35, .73), (.7, 7.35, .74), (1.35, 7.4, .78)], .085, BONE(), None, [1.2, 1, .7, .8])
    for i in range(10):
        K.prim("cone", "jaw", IVOR(), None, loc=(.10 + .11 * i, 7.33, .86), radius1=.024, radius2=.003, depth=.12, vertices=12)
    for i in range(9):
        ball(BONE(), None, (2.4 + .19 * i, 8.4 + .25 * (i % 2), .74), (.085, .07, .06))
    for i in range(8):
        spine(None, (-4.4 + .52 * i, 10.0, .02), 1.5 + .7 * math.sin(PI * (i + .6) / 8), (-.16, .05 * (-1) ** i, 0))
    f = nizar(1.1)
    keylight(.95, (0, 1.6, 1.8))
    del r

    def anim(t, lt, u):
        for E, gb, li, i in LG:
            a = .16 + .20 * i
            on = 0 if u < a else (.25 if (a + .02 < u < a + .035) else 1)
            li.data.energy = 520 * on
            gb.scale = ((.09,) * 3) if on else (.001,) * 3
            E.rotation_euler = (0, .05 * math.sin(2 * t + i), 0)
        x = lerp(-4.6, -.95, ease(seg(u, .02, .74)))
        w = seg(u, .02, .74) < 1
        f.R.location, f.R.rotation_euler.z = (x, 5.35, .04 * abs(math.sin(7 * t)) * w), .95 + .55 * ease(seg(u, .3, .7))
        ga = ease(seg(u, .50, .66))
        f.pose(t, (.5, .1), .4 + 1. * ga, .4 + .7 * ga, .3 * math.sin(1.1 * t), -.03, 0, .04, .8 * ga, lt - 1.3, a=(.38, -.34, lerp(.62, .92, ga)), b=(-.38, -.34, lerp(.62, .92, ga)))
        dolly(ease(u), (-1.6, .1, 1.95), (.75, -.3, 1.95), (-1.9, 7, 1.15), (.35, 8, 1.15), lerp(24, 22, u), (.05, -.04))
        return {}
    return anim


def s_yours(S, T):
    """The customer is dragged in on a leash of tape by Burghi, sees his own spines leaning on the wall, goes slowly closer; holds one against his paper sail: it fits exactly; a dry paper sob; he kisses it."""
    P.air("nite51", 1.6)
    hb(K.pbr("b_cew", (.070, .095, .065), .95, bump=.8, bscale=5), None, (0, 9, 2.4), (10, .05, 2.8), bevel=0)
    hb(K.pbr("b_cef", (.10, .075, .040), .5, coat=.4, bump=.5, bscale=6), None, (0, 6, -.06), (10, 7, .05), bevel=0)
    for i in range(5):
        spine(None, (-3.4 + .55 * i, 8.4, .02), 1.6 + .5 * math.sin(PI * (i + .6) / 5), (-.12, .05 * (-1) ** i, 0))
    SV = spine(None, (0, 0, 0), 1.18, m=K.pbr("b_bo2", (.86, .70, .42), .5, coat=.3, bump=.4, bscale=15))
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    LS = K.tube("lsh", [(0, 0, .1 * i) for i in range(9)], .014, MUST(), None)
    TE = [ball(INK(), None, (0, 0, -9), .03) for _ in range(3)]
    K.light("SPOT", (-.5, 2.6, 5.0), 900, (1, .82, .52), .3, (.8, 6.6, 1.2), angle=55)
    keylight(1.1, (0, 2.0, 1.7))

    def anim(t, lt, u):
        go = ease(seg(u, .0, .34))
        x = lerp(5.4, 2.0, go)
        fit = ease(seg(u, .46, .64))
        H_ = Sp.put(t, (x, 6.3, 0), PI, 1.50, .04, (lerp(.66, .44, fit), lerp(.40, .62, fit), lerp(-.08, -.25, fit)), 0, (lerp(-.7, .4, fit), lerp(.2, .1, fit)), lerp(1.4, .9, fit), lt - 3.6, 1.4, .06, 0, 7 * t if go < 1 else None)
        m = Sp.E.matrix_basis
        sl = m @ Vector((.52, -.10, .60 + .24))
        st = Vector((-1.75, 8.2, .05))
        SV.location = st.lerp(sl, fit) + Vector((0, 0, .7 * math.sin(PI * fit)))
        SV.rotation_euler = (0, lerp(.1, .0, fit) + 6.283 * fit, 0)
        SV.scale = (lerp(1.5, 1.12, fit),) * 3
        nk = m @ (H_ + Vector((-.16, -.05, -.26)))
        bx = lerp(2.4, -2.55, go)
        bu(T, t, lt, b, bx, 5.0, lerp(-.6, .55, seg(u, .30, .40)), z=0, look=(lerp(-.5, .8, seg(u, .3, .4)), .3), wide=1.2, brow=1.0, tilt=lerp(-.14, .06 * math.sin(3 * t), go), arms=(1.6 + .6 * fit, 1.95), blink=lt - 1.4)
        h = Vector((bx + .55, 4.85, 1.02))
        A.pts(LS, [h.lerp(nk, i / 8) - Vector((0, 0, (.05 + .30 * go) * math.sin(PI * i / 8))) for i in range(9)])
        for i, o in enumerate(TE):
            e = (.5 * t + i / 3) % 1
            w = m @ (H_ + Vector((.16 + .5 * e, -.065, .06 - .10 * e)))
            o.location = w - Vector((0, 0, 1.6 * max(0, e - .6))) if u > .66 else (0, 0, -9)
            o.scale = (.018, .012, .026)
        dolly(ease(u), (-.75, .15, 1.45), (.45, .75, 1.65), (.15, 6.4, 1.35), (.55, 6.4, 1.45), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_inside(S, T):
    """The broken face of a spine, huge as a cave mouth; Nizar with a loupe before his eye, an eye as big as a melon in it; out of the dark pores the white line wakes up, crackles, and shines on his face; Ziad behind him on tiptoe."""
    P.air("nite51", 1.55)
    hb(K.pbr("b_cef", (.10, .075, .040), .5, coat=.4, bump=.5, bscale=6), None, (0, 6, -.06), (10, 7, .05), bevel=0)
    n, k = 60, 16
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    rx, rz = 1.62 * (1 + .05 * np.sin(5 * a)), 1.02 * (1 + .06 * np.cos(4 * a))
    BF = K.empty("bfc", (1.65, 6.4, 1.32))
    BF.rotation_euler = (0, 0, -.30)
    K.mesh("bfc", np.stack([q * rx * np.cos(a), .12 * np.sin(6 * a) * q * (1 - q) - .05 * (1 - q), q * rz * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, k), BONE(), BF)
    K.mesh("bfs", np.stack([rx * np.cos(a) * (1 + .04 * np.sin(PI * q)), 2.2 * q, rz * np.sin(a) * (1 + .04 * np.sin(PI * q))], -1).reshape(-1, 3), OK.grid(n, k), BONE(), BF)
    r = random.Random(4)
    for i in range(120):
        aa, qq = r.uniform(0, 2 * PI), r.uniform(.25, .92)
        x, zz = 1.62 * qq * math.cos(aa), 1.02 * qq * math.sin(aa)
        if abs(zz) < .13:
            continue
        ball(K.pbr("b_por", (.22, .13, .055), .9), BF, (x, -.06, zz), (r.uniform(.03, .08), .03, r.uniform(.02, .05)))
    m = 40
    WL = K.mesh("wln", np.zeros((m * 2, 3)), OK.grid(m, 2), glow("b_wln", (1, .93, .74), 1.5), BF)
    qx = np.linspace(-1, 1, m)
    LI = K.light("POINT", (1.2, 5.2, 1.4), 10, (1, .88, .62), .2)
    f = nizar(1.12)
    LP = K.empty("lou", (0, 0, 0))
    ring(BRAS(), LP, (0, 0, 0), .17, .022, (PI / 2, 0, 0))
    BE = ball(CREAM(), LP, (0, .02, 0), (.155, .02, .155))
    IR = ball(LEATHER(), LP, (0, -.004, 0), (.075, .012, .075))
    PU = ball(INK(), LP, (0, -.014, 0), (.040, .008, .040))
    del BE
    K.tube("lou", [(0, 0, -.18), (0, 0, -.40)], .022, O.WOOD(2), LP)
    z = ziad((0, 0, 0))
    keylight(1.05, (0, 1.8, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .34, .66))
        w = .055 * (1 + .3 * np.sin(9 * qx + 3 * t)) * np.clip((g * 1.25 - np.abs(qx)) / .2, .001, 1)
        zz = .06 * np.sin(5 * qx) + .025 * np.sin(14 * qx)
        A.put(WL, np.concatenate([np.stack([1.42 * qx, 0 * qx - .13, zz - w], -1), np.stack([1.42 * qx, 0 * qx - .13, zz + w], -1)]).reshape(-1, 3))
        LI.data.energy = 130 * g * (1 + .10 * math.sin(11 * t))
        ap = ease(seg(u, .04, .28))
        f.R.location, f.R.rotation_euler.z = (lerp(-2.4, -1.15, ap), 5.5, .03 * abs(math.sin(7 * t)) * (ap < 1)), .95
        P1 = (.06, -.52, 1.16)
        f.pose(t, (.4, .1), .6 + .7 * g, .5 + .6 * g, 0, .04, .05 * math.sin(2 * t), .12 * ap, .5 * g, lt - 2.1, a=(.22, -.46, .86), b=(-.36, -.24, .60))
        bpy.context.view_layer.update()
        LP.matrix_world = f.B.matrix_world @ Matrix.Translation(P1) @ Matrix.Rotation(-.25, 4, "Z")
        IR.location, PU.location = (.05 + .02 * math.sin(3 * t), -.004, .01), (.055 + .02 * math.sin(3 * t), -.014, .01)
        PU.scale = (.040 + .025 * g, .008, .040 + .025 * g)
        z.location = (-2.65, 6.6, .12 * abs(math.sin(4 * t)) * g)
        zi(T, t, z, (.44, -.26, 1.12, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, pitch=-.05, lean=.10, brows=1.1, blink=lt - 1.2)
        dolly(ease(u), (-.95, .35, 1.35), (.15, .85, 1.55), (-.35, 6, 1.35), (.40, 6, 1.35), lerp(23, 25, u), (-.04, .05))
        return {}
    return anim


def s_match(S, T):
    """Two halves of a puzzle: the flat bone from the box flies in from the left, the spine from the cellar from the right; click; the white line runs through both without a gap; around it dotted lines draw the rest of him into the air; Burghi dances."""
    P.air("rain51", 1.4)
    room(0, 8.4, 9)
    A_ = slab(None, (0, 0, 0), 2.4)
    B_ = slab(None, (0, 0, 0), 2.4)
    JN = hb(glow("b_wln", (1, .93, .74), 1.5), None, (0, 0, -9), (.16, .012, .030), bevel=.01)
    b = clerk()
    z = ziad((0, 0, 0))
    r = random.Random(4)
    SPK = [(ball(glow("b_spk", (1, .80, .36), 2.4), None, (0, 0, -9), .02), r.uniform(0, 6.28), r.uniform(.5, 1.3)) for _ in range(34)]
    # his outline as a chain of dots
    DT = []
    ol = [(-2.6, .75), (-2.0, .92), (-1.4, 1.02), (-.95, 1.35), (-.6, 1.95), (0, 2.35), (.6, 2.15), (1.0, 1.55), (1.25, 1.35), (1.5, 1.75), (1.8, 2.02), (2.3, 1.90), (2.75, 1.78), (2.3, 1.62), (1.75, 1.60), (1.5, 1.15), (1.05, .75), (.75, .25), (.45, .65), (-.1, .60), (-.35, .10), (-.65, .70), (-1.4, .78), (-2.6, .75)]
    pts = []
    for (x0, z0), (x1, z1) in zip(ol, ol[1:]):
        for j in range(4):
            pts.append((lerp(x0, x1, j / 4), lerp(z0, z1, j / 4)))
    for i, (x, zz) in enumerate(pts):
        DT.append((ball(glow("b_dot", (1, .78, .36), 1.3), None, (0, 0, -9), .022), x, zz, i / len(pts)))
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        q = ease(seg(u, .04, .34))
        sh = .02 * math.sin(50 * t) * math.exp(-14 * max(0, u - .34)) * (u > .34)
        fl = .04 * math.sin(2 * t)
        A_.location, A_.rotation_euler = (lerp(-4.5, -.60, q), 5.7, 1.62 + fl + .7 * math.sin(PI * q) + sh), (0, 1.8 * (1 - q), 0)
        B_.location, B_.rotation_euler = (lerp(4.7, .60, q), 5.7, 1.62 + fl - .5 * math.sin(PI * q) - sh), (0, -2.1 * (1 - q), 0)
        JN.location = (0, 5.205, 1.62 + fl + .01) if u > .34 else (0, 0, -9)
        for o, a, v in SPK:
            e = seg(u, .33, .33 + .22 * v)
            o.location = (.02 + 1.6 * v * e * math.cos(a), 5.1, 1.64 + 1.4 * v * e * math.sin(a) - .5 * e * e) if 0 < e < 1 else (0, 0, -9)
        for o, x, zz, p in DT:
            k = seg(u, .44 + .34 * p, .47 + .34 * p)
            o.location = (.05 + 1.10 * x, 6.6, .55 + 1.05 * zz + fl) if k > 0 else (0, 0, -9)
            o.scale = (.022 + .02 * math.sin(PI * k),) * 3
        dn = ease(seg(u, .38, .46))
        s = math.sin(9 * t) * dn
        bu(T, t, lt, b, -2.55, 4.9, .3 + .6 * s, z=.16 * abs(s), look=(.7, .3), wide=1.35, brow=1.1, tilt=.16 * s, arms=(1.8 + .5 * dn + .3 * s, 1.8 + .5 * dn - .3 * s), blink=lt - 1.4)
        z.location = (2.65, 5.2, .05 * abs(s))
        zi(T, t, z, (lerp(.36, .52, dn), -.24, lerp(1.05, 1.52, dn) + .05 * s, .1, .1), (lerp(-.36, -.50, dn), -.26, lerp(1.05, 1.40, dn) - .05 * s, -.1, .1), 1, yaw=-.35, pitch=-.05, lean=0, brows=1.1, blink=lt - 1.9)
        dolly(ease(u), (.45, .75, 1.55), (-.25, -.05, 1.65), (0, 5.8, 1.55), (.05, 6, 1.60), lerp(25, 22, u), (.05, -.05))
        return {}
    return anim


def s_globe(S, T):
    """A globe under a lamp; the bones stand on it with little suitcases and shrug; the globe turns, a finger stops it: here? there? each time a small flag pops up with a question; Ziad balances on the axis."""
    P.air("nite51", 1.6)
    for x in (-3, 3):
        hb(O.WOOD(1), None, (x, 9, 2), (1.4, .1, 2.2), bevel=.02)
    hb(K.pbr("b_cew", (.070, .095, .065), .95, bump=.8, bscale=5), None, (0, 9.3, 2.4), (10, .05, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 6, -.06), (10, 7, .05), bevel=0)
    G_ = K.empty("glb", (.35, 6.0, 1.55))
    R_ = 1.12
    ball(PETR(), G_, (0, 0, 0), R_)
    r = random.Random(12)
    for i in range(9):                                               # lands: soft patches
        la, lo, s = r.uniform(-.9, 1.0), i * .70 + r.uniform(-.2, .2), r.uniform(.22, .46)
        n = 26
        a = np.linspace(0, 2 * PI, n, endpoint=False)
        rr = s * (1 + .22 * np.sin(3 * a + i) + .14 * np.sin(5 * a + 2 * i))
        c = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
        e1 = Vector((-math.sin(lo), math.cos(lo), 0))
        e2 = c.cross(e1)
        L_ = [c * 1.004]
        for j in range(5):
            for q in range(n):
                v = (c + (e1 * math.cos(a[q]) + e2 * math.sin(a[q])) * rr[q] * (j + 1) / 5).normalized()
                L_.append(v * 1.006)
        fc = [(0, 1 + q, 1 + (q + 1) % n) for q in range(n)] + [(1 + n * j + q, 1 + n * j + (q + 1) % n, 1 + n * (j + 1) + (q + 1) % n, 1 + n * (j + 1) + q) for j in range(4) for q in range(n)]
        K.mesh("lnd", np.array([tuple(v * R_) for v in L_]), fc, (MUST(), OLIV(), DUNE())[i % 3], G_)
    ring(BRAS(), None, (.35, 6.0, 1.55), 1.26, .035, (PI / 2, 0, 0))
    V.lathe("gst", [(0, 0), (.55, 0), (.50, .07), (.12, .14), (.07, .30), (0, .30)], BRAS(), None, n=50).location = (.35, 6.0, 0)
    FG = []
    for i, (la, lo) in enumerate(((.55, 0.), (.1, 2.1), (.7, 4.0))):
        d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
        E = K.empty("flg", d * R_, G_)
        E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        cyl(BRAS(), E, (0, 0, .20), .012, .40, n=10)
        hb(S0.TOM(), E, (.13, 0, .33), (.13, .006, .085), bevel=0)
        FG.append((E, i))
    b = clerk()
    z = ziad((0, 0, 0))
    keylight(1.2, (0, 1.8, 1.8))
    K.light("SPOT", (.3, 3.0, 5.2), 900, (1, .82, .52), .3, (.35, 6, 1.4), angle=46)

    def anim(t, lt, u):
        k = min(2, int(3 * seg(u, .05, .98)))
        f = (3 * seg(u, .05, .98) - k)
        AN = (-1.57, -1.57 - 2.1 + 6.283, -1.57 - 4.0 + 12.566)
        a0 = AN[k - 1] if k else -7.5
        ang = lerp(a0, AN[k], ease(min(1, f / .50)))
        G_.rotation_euler = (0, .20, ang)
        for E, i in FG:
            on = ease(min(1, max(0, (f - .55) / .12))) if i == k else 0
            E.scale = (1, 1, max(.001, on + .25 * math.sin(PI * min(1, on)) * (on < 1)))
        st = min(1, max(0, (f - .40) / .12))
        sn = math.sin(7 * t)
        bu(T, t, lt, b, -1.55, 5.1, .35, z=.12, look=(.7, .3), wide=1.15, brow=.8, tilt=.08 * sn, arms=(1.6 + .15 * sn, 1.75 + .35 * st), blink=lt - 1.2)
        z.location = (2.45, 5.6, 0)
        sg = .16 * max(0, math.sin(2.1 * t))
        zi(T, t, z, (.46, -.20, 1.10 + sg, .1, .1), (-.46, -.22, 1.10 + sg, -.1, .1), 1, yaw=-.40, pitch=.0, tilt=.10 * math.sin(2.1 * t), lean=0, brows=.9, blink=lt - 1.7)
        dolly(ease(u), (-.65, .35, 1.45), (.75, .55, 1.65), (.10, 6, 1.50), (.35, 6, 1.48), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_knows(S, T):
    """Burghi has a flash: he snaps a bulb over his head; with ink he paints a moustache on everything: on the lamp, the bust, the customer, on Ziad's face in the last moment; and his own: a mop."""
    P.air("offi51", 1.45)
    shelves(8.4, -6, 6, seed=101)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    m = K.pbr("b_tas", (.040, .025, .014), .7, bump=1., bscale=40)

    def tash(par, loc, s):
        E = K.empty("tsm", loc, par)
        E.scale = (.001,) * 3
        for q in (-1, 1):
            K.tube("tas", [(0, 0, .010), (q * .10, -.030, .020), (q * .22, -.010, -.020), (q * .33, .020, .010), (q * .36, .025, .075), (q * .31, .015, .10)], .046, m, E, [1., 1.2, 1.05, .7, .45, .2])
        return E, s
    # a bust on a plinth, a clock, and the customer
    V.lathe("bus", [(0, 0), (.30, 0), (.28, .08), (.20, .12), (.20, .92), (.28, 1.0), (0, 1.0)], K.pbr("b_mrb", (.62, .52, .32), .7, bump=.3, bscale=14), None, n=40).location = (-2.95, 6.2, 0)
    ball(IVOR(), None, (-2.95, 6.2, 1.55), (.21, .20, .26))
    V.lathe("bus", [(.10, 1.20), (.13, 1.12), (.30, 1.02), (0, 1.0)], IVOR(), None, n=40).location = (-2.95, 6.2, 0)
    ball(IVOR(), None, (-2.95, 6.0, 1.54), (.04, .05, .05))
    cyl(BRAS(), None, (2.75, 7.6, 2.75), .52, .12, (PI / 2, 0, 0), n=60)
    cyl(IVOR(), None, (2.75, 7.53, 2.75), .45, .02, (PI / 2, 0, 0), n=60)
    Eyes(None, (2.75, 7.48, 2.88), .75, .11)
    Sp = Spino("croc", "short", "thin")
    z = ziad((0, 0, 0))
    b = clerk()
    BH = bpy.data.objects["b_head"]
    L_ = [tash(None, (-2.95, 5.97, 1.44), .85), tash(None, (2.75, 7.48, 2.62), 1.25), tash(Sp.H, (.62, -.10, .06), .85)]
    TB_ = tash(BH, (0, -.30, -.02), 1.0)
    TZ = tash(None, (0, 0, 0), .42)
    BR = K.empty("brh", (0, 0, 0))
    K.tube("brh", [(0, 0, -.35), (0, 0, .30)], .022, O.WOOD(2), BR)
    ball(INK(), BR, (0, 0, .40), (.055, .055, .13))
    BU = K.empty("blb", (0, 0, 0))
    ball(glow("b_blb", (1, .78, .40), 2.6), BU, (0, 0, .10), (.13, .13, .15))
    cyl(BRAS(), BU, (0, 0, -.07), .06, .10, n=24)
    keylight(1.4, (0, 2.2, 1.7))

    def anim(t, lt, u):
        Sp.put(t, (4.2, 6.3, 0), PI, 1.42, .05, (.62, .44, -.10), 0, (-.4, lerp(0, -.7, seg(u, .5, .56))), 1.2, lt - 1.9, 1.0, .08)
        for i, ((E, s), a) in enumerate(zip(L_, (.20, .34, .48))):
            k = ease(seg(u, a, a + .05))
            E.scale = (max(.001, s * (k + .3 * math.sin(PI * k))),) * 3
            E.rotation_euler = (0, .10 * math.sin(6 * t + i), 0)
        k = ease(seg(u, .84, .89))
        TB_[0].scale = (max(.001, .95 * k),) * 3
        z.location = (-.35, 6.3, 0)
        sc = seg(u, .60, .66)
        zi(T, t, z, (lerp(.34, .40, sc), -.30, lerp(1.0, 1.42, sc), .1, .1), (lerp(-.34, -.40, sc), -.30, lerp(1.0, 1.42, sc), -.1, .1), 1, yaw=.0, pitch=.0, lean=-.06 * sc, brows=.7 + .5 * sc, blink=lt - 1.4)
        TZ[0].location = (-.35, 6.04, 1.475)
        kz = ease(seg(u, .68, .73))
        TZ[0].scale = (max(.001, .40 * kz),) * 3
        PA = ((.02, (-1.6, 5.0)), (.18, (-2.2, 5.0)), (.32, (1.35, 5.2)), (.46, (1.75, 5.2)), (.62, (.55, 5.1)), (.80, (1.05, 4.7)))
        x, y = PA[0][1]
        for a, (xx, yy) in PA:
            q = ease(seg(u, a, a + .07))
            x, y = lerp(x, xx, q), lerp(y, yy, q)
        s = math.sin(20 * t)
        bu(T, t, lt, b, x, y, .3 * math.sin(3 * t), z=.05, look=(.4 * math.sin(4 * t), .3), wide=1.3, brow=1.0, tilt=.08 * math.sin(5 * t), arms=(1.6, 2.2 + .2 * s * (.15 < u < .75)), blink=lt - 2.4)
        BR.location, BR.rotation_euler = (x + .66, y - .22, 1.42 + .10 * s * (.15 < u < .75)), (0, .5 + .25 * s, 0)
        f = seg(u, .02, .08)
        BU.location = (x, y, 2.05 + .10 * math.sin(3 * t)) if .02 < u < .20 else (0, 0, -9)
        BU.scale = (max(.01, ease(f)),) * 3
        dolly(ease(u), (-.75, .45, 1.45), (.45, .75, 1.55), (-.35, 6, 1.45), (.45, 6, 1.42), lerp(22, 24, u), (.05, -.06))
        return {}
    return anim


def s_country(S, T):
    """A map of Morocco's desert as a real landscape from above: dunes, small towns with lights; out of every door comes a man with a moustache: ten, a hundred; Nizar in the middle, tiny, turns round and round; the camera flies up."""
    P.air("sand51", 1.45)
    h = dunes(0, 61, (-2, 26), (-14, 14), .22)
    r = random.Random(6)
    cl = [K.pbr("b_cl8%d" % i, c, .95, bump=.6, bscale=7) for i, c in enumerate(((.60, .33, .135), (.52, .25, .090), (.66, .42, .19)))]
    for i in range(46):
        a, q = r.uniform(0, 2 * PI), 2.6 + 4.2 * r.random()
        x, y = q * math.cos(a) * 1.25, 8 + q * math.sin(a)
        if y < 2.6:
            continue
        w, hh = r.uniform(.18, .34), r.uniform(.14, .32)
        hb(cl[i % 3], None, (x, y, h(x, y) + hh), (w, w, hh), (0, 0, r.uniform(0, 1.5)), bevel=.02)
        hb(PETR(), None, (x, y - w - .012, h(x, y) + .11), (.05, .008, .11), bevel=0)
    m = K.pbr("b_tas", (.040, .025, .014), .7, bump=1., bscale=40)
    rb = [K.pbr("b_rb%d" % i, c, .9) for i, c in enumerate(((.44, .28, .085), (.050, .16, .125), (.50, .15, .045), (.62, .50, .28)))]
    sk = K.pbr("b_sk2", (.42, .22, .10), .6)
    MN = []
    for i in range(64):                                              # small men: a robe, a head, a moustache
        E = K.empty("mnn", (0, 0, 0))
        V.lathe("mnn", [(.13, 0), (.12, .16), (.07, .34), (0, .36)], rb[i % 4], E, n=16)
        ball(sk, E, (0, 0, .43), .088)
        for q in (-1, 1):
            K.tube("mnn", [(0, -.085, .415), (q * .06, -.092, .415), (q * .13, -.070, .425), (q * .14, -.065, .46)], .018, m, E, [1, 1.1, .8, .3])
        ball(rb[(i + 1) % 4], E, (0, .01, .49), (.075, .075, .045))
        a = 2 * PI * r.random()
        q = 1.1 + 3.2 * r.random() ** .7
        MN.append((E, q, a, r.random(), i))
    f = nizar(.42)
    keylight(1.4, (0, 1.6, 3.0))

    def anim(t, lt, u):
        for E, q, a, p, i in MN:
            e = ease(seg(u, .06 + .5 * p, .34 + .5 * p))
            rr = lerp(q + 2.4, q, e)
            aa = a + .10 * t * (1 if i % 2 else -1) * .5
            x, y = 1.2 * rr * math.cos(aa), 7.4 + rr * math.sin(aa)
            E.location = (x, y, h(x, y) + .05 * abs(math.sin(8 * t + i)))
            E.scale = (1.05 * max(.001, min(1, 4 * seg(u, .06 + .5 * p, .34 + .5 * p))),) * 3
            E.rotation_euler = (0, .08 * math.sin(8 * t + i), .5 * math.sin(aa))
        f.R.location, f.R.rotation_euler.z = (0, 7.4, h(0, 7.4)), 1.6 * math.sin(1.5 * t)
        f.pose(t, (.5 * math.sin(3 * t), .1), 1.2, 1.1, .4 * math.sin(2 * t), 0, 0, 0, 0, lt - 1.6, a=(.46, -.22, 1.02), b=(-.46, -.22, 1.02))
        q = ease(u)
        cam((lerp(-.5, .35, q), lerp(3.6, -.6, q), lerp(1.15, 5.9, q)), (0, 7.5, lerp(.45, .10, q)), lerp(26, 24, q), roll=lerp(-.08, .08, q))
        return {}
    return anim
