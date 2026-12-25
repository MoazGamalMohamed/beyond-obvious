"""FILM 51, scene 8: a cardboard box.

Lines: 0 Z in a small town in Morocco... a man opened a box of cardboard! | 1 B are there sweets in it? say that there are sweets in it! | 2 Z there are purple stones... with yellow lines on them! | 3 B these are sweets with grapes! | 4 Z and a flat bone... in its middle a white line! | 5 B and did Nizar recognise it? | 6 Z no! but he kept the white line in his memory! | 7 B and the man? what is his name? and his address? | 8 Z he did not ask him! all he remembers... is that he has a moustache!"""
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
SOURCES = [(0, 0, "National Geographic"), (2, 2, "National Geographic"), (4, 4, "National Geographic"), (8, 8, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_market)), dict(t0=w(1) - .3, f=live(s_sweets)), dict(t0=w(2) - .3, f=live(s_stones)), dict(t0=w(3) - .3, f=live(s_bite)),
            dict(t0=w(4) - .3, f=live(s_bone)), dict(t0=w(5) - .3, f=live(s_puzzled)), dict(t0=w(6) - .3, f=live(s_memory)), dict(t0=w(7) - .3, f=live(s_report)),
            dict(t0=w(8) - .3, f=live(s_tash))]


def lane(seed=1, y=9.):
    """A small desert town: walls of clay, blue-green doors, awnings, palms behind."""
    r = random.Random(seed)
    ms = [K.pbr("b_cl8%d" % i, c, .95, bump=.6, bscale=7) for i, c in enumerate(((.60, .33, .135), (.52, .25, .090), (.66, .42, .19)))]
    x = -8.5
    while x < 8.5:
        w, h = r.uniform(.8, 1.3), r.uniform(1.4, 2.4)
        yy = y + r.uniform(0, 1.2)
        hb(ms[r.randrange(3)], None, (x + w, yy, h), (w, .6, h), bevel=.03)
        for i in range(int(2 * w / .34)):                            # a crown of small steps along the roof
            hb(ms[2], None, (x + .17 + .34 * i, yy - .1, 2 * h + .07), (.09, .12, .08), bevel=.01)
        hb(PETR(), None, (x + w * r.uniform(.6, 1.4), yy - .61, .62), (.26, .02, .62), bevel=.01)
        for q in (.55, 1.45):
            hb(INK(), None, (x + w * q, yy - .61, 1.45 * h), (.11, .015, .17), bevel=0)
        x += 2 * w + .05
    for i in range(5):
        palm(None, (-7 + 3.4 * i, y + 2.2, 0), 2.6, .14, i)


def awning(x, y, w=1.3, z=2.35, c=0):
    """A striped awning on two poles."""
    for i in range(8):
        a, b_ = x - w + 2 * w * i / 8, x - w + 2 * w * (i + 1) / 8
        K.mesh("awn", np.array([(a, y + .9, z + .35), (b_, y + .9, z + .35), (b_, y - .3, z), (a, y - .3, z), (b_, y - .3, z - .16), (a, y - .3, z - .16)]), [(0, 1, 2, 3), (3, 2, 4, 5)], ((S0.TOM(), IVOR()), (MUST(), LEATHER()), (OLIV(), IVOR()))[c][i % 2], None, smooth=False)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (x + q * (w - .05), y - .28, z / 2), .028, z, n=16)


def s_market(S, T):
    """The square of a desert town at noon: carpets, brass pots, oranges; between them, on a rug, a man with the greatest moustache in the country; he sets a cardboard box before Nizar and folds up one lid, the other lid; everybody leans in."""
    P.air("sand51", 1.45)
    lane(3)
    hb(DUNE(), None, (0, 7, -.05), (14, 9, .05), bevel=0)
    awning(-3.2, 6.9, 1.5, 2.3, 0)
    awning(3.6, 7.2, 1.5, 2.5, 1)
    r = random.Random(5)
    for i in range(26):                                              # oranges in a pyramid, pots, rolled carpets
        a, q = divmod(i, 7)
        ball(K.pbr("b_org", (.80, .30, .030), .5, coat=.3, bump=.3, bscale=40), None, (-3.9 + .22 * q + .11 * (a % 2), 6.75 + .02 * a, .62 + .18 * a), (.11, .11, .11))
    hb(O.WOOD(1), None, (-3.2, 6.8, .26), (1.05, .35, .26), bevel=.01)
    for i in range(5):
        V.lathe("pot", [(0, 0), (.16, 0), (.22, .14), (.12, .30), (.15, .38), (.13, .38)], BRAS(), None, n=40).location = (2.75 + .45 * i, 7.0 + .1 * (i % 2), 0)
    for i in range(4):
        cyl((S0.TOM(), PETR(), MUST(), LEATHER())[i], None, (4.6 + .24 * i, 7.6, .7), .11, 1.4, n=30)
    hb(S0.TOM(), None, (.2, 5.4, .012), (1.55, .75, .012), bevel=0)
    for i in range(9):
        hb(MUST(), None, (-1.2 + .35 * i, 5.4, .026), (.05, .62, .003), (0, 0, .0), bevel=0)
    C, L = carton(None, 1.15)
    C.location = (.15, 5.35, .03)
    for i in range(7):
        purple(C, (-.18 + .06 * i, .05 * (-1) ** i, .12 + .04 * (i % 3)), .10, i)
    f = tashman(1.05)
    g_ = nizar(1.05)
    z = ziad((0, 0, 0))
    keylight(1.4, (0, 1.6, 1.9))
    del r

    def anim(t, lt, u):
        o = [ease(seg(u, .34, .46)), ease(seg(u, .46, .58))]
        for (e, q), k in zip(L, o):
            e.rotation_euler = (q * (2.3 * k), 0, 0)
        f.R.location, f.R.rotation_euler.z = (1.35, 5.75, .02), -.62
        h = .62 + .20 * math.sin(PI * seg(u, .34, .58) * 2) ** 2
        f.pose(t, (-.5, -.5), .4, .4, 0, .06, 0, .10, 0, lt - 1.8, a=(.36, -.32, .62), b=(-.50, -.46, h))
        f.mst.rotation_euler = (0, .10 * math.sin(6 * t), 0)
        ln = ease(seg(u, .5, .7))
        g_.R.location, g_.R.rotation_euler.z = (-1.15, 5.9, .02), .55
        g_.pose(t, (.5, -.5), .5 + .7 * ln, .5 + .4 * ln, 0, .10 * ln, 0, .16 * ln, 0, lt - 1.3, a=(.40, -.34, .72), b=(-.32, -.34, .74))
        z.location = (-2.35, 5.0, 0)
        zi(T, t, z, (.58, -.20, 1.22 + .05 * math.sin(2 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=.02, lean=.03, brows=1., blink=lt - 2.1)
        dolly(ease(u), (-1.5, -.7, 1.75), (.30, .75, 1.65), (.5, 7, 1.45), (.10, 5.6, .95), lerp(22, 25, ease(u)), (-.05, .05))
        return {}
    return anim


def s_sweets(S, T):
    """Burghi's wish: the box turns into a treasure of sweets, lollies, wrapped bonbons, a waterfall of them; he dives in head first, only the wheel looks out; pop: and it is a plain box again, and Burghi sits in it."""
    P.air("offi51", 1.45)
    shelves(8.4, -6, 6, seed=91)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    C, L = carton(None, 2.7)
    C.location = (.35, 5.7, 0)
    r = random.Random(6)
    ms = (S0.TOM(), MUST(), OLIV(), K.pbr("b_cd1", (.72, .30, .045), .3, coat=.8), PETR())
    SW = []
    for i in range(70):
        E = K.empty("swe", (0, 0, 0))
        m = ms[i % 5]
        k = i % 3
        if k == 0:                                                   # a wrapped one
            ball(m, E, (0, 0, 0), (.095, .075, .075))
            for q in (-1, 1):
                K.prim("cone", "swe", IVOR(), E, loc=(q * .13, 0, 0), rot=(0, -q * PI / 2, 0), radius1=.065, radius2=.012, depth=.09, vertices=12)
        elif k == 1:                                                 # a lolly
            cyl(m, E, (0, 0, .10), .12, .035, (PI / 2, 0, 0), n=40)
            K.tube("swe", [(.09 * (1 - q / 12) * math.cos(q * .9), -.02, .10 + .09 * (1 - q / 12) * math.sin(q * .9)) for q in range(12)], .010, IVOR(), E)
            cyl(IVOR(), E, (0, 0, -.12), .012, .22, n=10)
        else:
            ball(m, E, (0, 0, 0), (.08, .08, .08))
            ring(IVOR(), E, (0, 0, 0), .078, .010, (.4, .5, 0))
        a, q = r.uniform(0, 2 * PI), r.random() ** .5
        SW.append((E, .35 + .68 * q * math.cos(a), 5.7 + .48 * q * math.sin(a), .82 + .42 * (1 - q), r.random(), r.uniform(-1, 1)))
    b = clerk()
    b.rotation_mode = "XYZ"
    PF = [ball(IVOR(), None, (0, 0, -9), .1) for _ in range(14)]
    keylight(1.4, (0, 2.2, 1.6))

    def anim(t, lt, u):
        for e, q in L:
            e.rotation_euler = (q * 2.4, 0, 0)
        pop = seg(u, .74, .80)
        for E, x, y, zz, p, v in SW:
            a = seg(u, .02 + .22 * p, .14 + .22 * p)
            j = seg(u, .44, .66)
            if u < .74 and a > 0:
                E.location = (x + .9 * v * j * math.sin(PI * j), y - .5 * abs(v) * j * math.sin(PI * j), lerp(4.2, zz, a * a) + 1.0 * p * 4 * j * (1 - j))
                E.scale = (1.15,) * 3
            else:
                E.location = (0, 0, -9)
            E.rotation_euler = (3 * v + 4 * j * v, 2 * p, 6 * (1 - a) * v)
        d = ease(seg(u, .34, .46))
        x, y = lerp(-1.75, .35, d), lerp(5.0, 5.7, d)
        k = 9 * t
        if u < .77:
            bu(T, t, lt, b, x, y, .45, z=lerp(.02, 1.55, d) + 1.1 * math.sin(PI * d), look=(.7, -.1), wide=1.4, brow=1.0, tilt=0, arms=(2.0 + .4 * math.sin(k), 2.0 - .4 * math.sin(k)), blink=lt - 1.2)
            b.rotation_euler = (0, 2.95 * d + .12 * math.sin(13 * t) * (d >= 1), 0)
        else:
            bu(T, t, lt, b, .35, 5.55, .05, z=.40, look=(0, .1), wide=.85, brow=.2, tilt=.0, arms=(1.3, 1.3), blink=lt - 3.9)
            b.rotation_euler = (0, 0, 0)
        for i, o in enumerate(PF):
            a = i * 2 * PI / 14
            o.location = (.35 + 1.6 * pop * math.cos(a), 5.0, 1.3 + 1.1 * pop * math.sin(a)) if 0 < pop < 1 else (0, 0, -9)
            o.scale = (.42 * (1 - pop) + .01,) * 3
        dolly(ease(u), (-.7, .55, 1.55), (.35, .45, 1.75), (-.25, 5.7, 1.25), (.25, 5.7, 1.15), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_stones(S, T):
    """Close: the stones roll out and turn in the sun; plum-dark, with yellow veins like lightning; in one vein a whole small landscape; Ziad holds one before the sun, the light comes through at the edge."""
    P.air("sand51", 1.45)
    dunes(0, 41, (3.5, 26), (-13, 13), .12)
    hb(K.pbr("b_rg8", (.040, .13, .105), .95, bump=.6, bscale=50), None, (0, 4.6, .02), (3.6, 1.6, .02), bevel=0)
    for q in (-1, 1):
        hb(MUST(), None, (0, 4.6 + 1.42 * q, .045), (3.6, .05, .004), bevel=0)
    r = random.Random(8)
    ST = []
    for i in range(9):
        ST.append((purple(None, (0, 0, -9), r.uniform(.26, .46), 20 + i), -2.9 + .75 * i + r.uniform(-.1, .1), 4.4 + .8 * (i % 3) - .4, i, r.uniform(2, 5)))
    BG = purple(None, (0, 0, -9), .30, 44)
    RI = ring(glow("b_rim", (1, .74, .30), 1.6), None, (0, 0, -9), .30, .012, (PI / 2, 0, 0))
    ball(glow("b_sun", (1, .52, .16), 1.4), None, (1.9, 24, 6.4), 1.0)
    z = ziad((0, 0, 0))
    keylight(1.45, (0, 1.6, 1.8))

    def anim(t, lt, u):
        for o, x, y, i, v in ST:
            q = ease(seg(u, .02 + .04 * i, .30 + .04 * i))
            s = o.scale[2]
            o.location = (lerp(5.6 + .4 * i, x, q), y, .04 + s * .80 + .25 * abs(math.sin(3 * PI * q)) * (1 - q))
            o.rotation_euler = (.2 * i, -v * (1 - q) * 2, .25 * t * (1 if i % 2 else -1) * .4 + i)
        up = ease(seg(u, .46, .66))
        z.location = (-1.75, 5.7, .02)
        P1 = (lerp(.42, .56, up), -.32, lerp(1.02, 1.62, up))
        zi(T, t, z, P1 + (.1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=lerp(.05, -.22, up), lean=.02, brows=1., blink=lt - 1.4)
        p = Vector(z.location) + Vector((P1[0] + .02, P1[1] - .03, P1[2] + .24))
        BG.location, BG.rotation_euler = p, (0, .4 * t, .5 * t)
        RI.location = p + Vector((0, .05, 0)) if up > .9 else (0, 0, -9)
        dolly(ease(u), (.8, .75, .75), (-.35, .55, 1.45), (.45, 5.0, .55), (-.30, 5.4, 1.15), lerp(27, 23, ease(u)), (.05, -.05))
        return {}
    return anim


def s_bite(S, T):
    """Burghi, a napkin round his neck, at a set table, a purple stone on a silver plate; bites: a spring shoots out of his jaw, his eyes roll; the customer pushes him a glass of water politely; ink in it."""
    P.air("offi51", 1.4)
    shelves(8.2, -6, 6, seed=93)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    table(-.1, 5.55, 1.35, .55, .60)
    hb(IVOR(), None, (-.1, 5.55, .605), (1.28, .50, .006), bevel=0)
    for i in range(7):
        hb(S0.TOM(), None, (-1.2 + .37 * i, 5.55, .613), (.04, .50, .002), bevel=0)
    V.lathe("pla", [(0, 0), (.20, 0), (.34, .05), (.34, .06), (.19, .015), (0, .015)], STEEL(), None, n=60).location = (-.45, 5.35, .615)
    ST = purple(None, (0, 0, -9), .22, 51)
    b = clerk()
    BB = bpy.data.objects["b_body"]
    K.mesh("nap", np.array([(-.20, -.20, .44), (.20, -.20, .44), (.16, -.31, .20), (0, -.33, .08), (-.16, -.31, .20)]), [(0, 1, 2, 3, 4)], IVOR(), BB, smooth=False)
    SPG = K.tube("spg", [(0, 0, 0)] * 1 + [(.05 * math.cos(i * 1.3), .05 * math.sin(i * 1.3), .035 * i) for i in range(1, 26)], .010, STEEL(), None)
    TH = hb(IVOR(), None, (0, 0, -9), (.05, .03, .045), bevel=.012)
    GL = K.empty("gls", (0, 0, 0))
    V.lathe("gls", [(0, .01), (.085, .01), (.10, .28), (.09, .28)], K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.), GL, n=40)
    cyl(PETR(), GL, (0, 0, .11), .082, .18, n=40)
    Sp = Spino("croc", "short", "thin")
    r = random.Random(3)
    CR = [(ball(MUST(), None, (0, 0, -9), .02), r.uniform(-1, 1), r.uniform(.5, 1.2)) for _ in range(16)]
    keylight(1.4, (0, 2.2, 1.6))

    def anim(t, lt, u):
        g = ease(seg(u, .10, .30))
        c = seg(u, .30, .36)
        hd = Vector((-.55, 5.30, 1.42))
        ST.location = Vector((-.45, 5.35, .80)).lerp(hd, g) if u < .62 else (-.45, 5.35, .80)
        ST.rotation_euler = (0, .6 * t if u < .3 else 1.5, 0)
        sp = seg(u, .36, .46)
        L_ = ease(sp) * (1 + .25 * math.sin(16 * t) * math.exp(-3 * max(0, u - .46) * 4))
        A.pts(SPG, [(-.62 + .06 * math.cos(i * 1.3) + .012 * i * L_, 5.22 + .06 * math.sin(i * 1.3), 1.40 + .040 * i * L_) for i in range(26)] if sp > 0 else [(0, 0, -9 - .01 * i) for i in range(26)])
        TH.location = (-.62 + .012 * 26 * L_, 5.22, 1.44 + .040 * 26 * L_) if sp > 0 else (0, 0, -9)
        for o, x, v in CR:
            e = seg(u, .33, .60)
            o.location = (-.55 + 1.2 * x * e, 5.1, 1.42 + 1.6 * v * e - 3.4 * e * e) if 0 < e < 1 else (0, 0, -9)
        h = seg(u, .36, .42)
        bu(T, t, lt, b, -.95, 6.0, .30, z=.36 + .05 * abs(math.sin(9 * t)) * (u < .3), look=((.7 * math.cos(9 * t), .7 * math.sin(9 * t)) if .4 < u < .72 else (.5, -.5 * (1 - g))), wide=1.1 + .4 * h, brow=.7 + .5 * h, tilt=.10 * math.sin(13 * t) * h * (u < .74), nod=.20 * c * (1 - h), arms=(1.8 + .3 * h, 1.8 + .3 * g), blink=9)
        w = ease(seg(u, .56, .74))
        Sp.put(t, (2.85, 6.1, 0), PI, 1.38, .04 + .10 * w, (.60 + .14 * w, .34 - .14 * w, -.15 - .1 * w), 0, (-.5, -.3), 1.1, lt - 1.5, 1.1, .08, 0, None, ((.20 + .35 * w, -.22 + .05 * w), (.28, -.26)))
        GL.location = (lerp(1.05, .28, w), 5.30, .615)
        dolly(ease(u), (.55, .75, 1.35), (-.25, 1.05, 1.55), (.0, 5.7, 1.30), (.05, 5.7, 1.28), lerp(24, 25, u), (-.05, .05))
        return {}
    return anim


def s_bone(S, T):
    """The hand of the man lays the flat bone on the rug; round it everything grows dark; the white line in the middle lights up like a street at night; a small model of Ziad walks along it and reads it like a road on a map."""
    P.air("nite51", 1.5)
    hb(K.pbr("b_rg8", (.040, .13, .105), .95, bump=.6, bscale=50), None, (0, 6, -.05), (12, 7, .05), bevel=0)
    # the bone as a landscape: we stand on its broken face
    n, k = 90, 26
    X, V_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k))
    hh = .55 * np.sqrt(np.clip(1 - (V_ * .98) ** 2, 0, 1)) * (1 - .25 * X ** 4) + .02 * np.sin(17 * X + 5 * V_) * np.sin(13 * V_)
    K.mesh("bnl", np.stack([4.6 * X, 6.3 + 1.7 * V_ * (1 - .3 * X ** 2), hh - .02], -1).reshape(-1, 3), OK.grid(n, k), BONE(), None)
    r = random.Random(4)
    for i in range(130):                                             # the pores of the bone
        x, v = r.uniform(-.9, .9), r.uniform(-.8, .8)
        if abs(v) < .22:
            continue
        ball(K.pbr("b_por", (.22, .13, .055), .9), None, (4.6 * x, 6.3 + 1.7 * v * (1 - .3 * x * x), .55 * math.sqrt(1 - (v * .98) ** 2) * (1 - .25 * x ** 4) - .02), (r.uniform(.03, .08), r.uniform(.03, .06), .03))
    m = 60
    LN = K.mesh("wln", np.zeros((m * 2, 3)), OK.grid(m, 2), glow("b_wln", (1, .93, .74), 1.5), None)
    qx = np.linspace(-1, 1, m)
    yy = 6.0 + .16 * np.sin(4.5 * qx) + .06 * np.sin(13 * qx)
    zz = .55 * np.sqrt(np.clip(1 - ((yy - 6.3) / 1.7 * .98) ** 2, 0, 1)) * (1 - .25 * qx ** 4) + .012
    z = ziad((0, 0, 0))
    LI = K.light("POINT", (0, 5.8, 1.6), 10, (1, .88, .62), .3)
    LP = []
    for i in range(7):                                               # lamps along the road
        x = -3.4 + 1.15 * i
        q = int((x / 4.6 + 1) / 2 * (m - 1))
        E = K.empty("lpp", (x, yy[q] + .34, zz[q] - .04))
        cyl(INK(), E, (0, 0, .42), .014, .84, n=10)
        o = ball(glow("b_lpp", (1, .72, .30), 2.2), E, (0, 0, .88), .055)
        LP.append((o, i))
    keylight(1.05, (0, 1.6, 2.0))

    def anim(t, lt, u):
        g = ease(seg(u, .10, .50))
        w = .085 * (1 + .25 * np.sin(7 * qx + 1)) * np.clip((g * 1.2 - (qx + 1) / 2) / .15, .001, 1)
        A.put(LN, np.concatenate([np.stack([4.6 * qx, yy - w, zz], -1), np.stack([4.6 * qx, yy + w, zz + .002], -1)]).reshape(-1, 3))
        LI.data.energy = 130 * g
        for o, i in LP:
            o.scale = (.055 * max(.01, ease(seg(g, .10 + .11 * i, .18 + .11 * i))),) * 3
        x = lerp(-2.6, .35, ease(seg(u, .16, .92)))
        q = int((x / 4.6 + 1) / 2 * (m - 1))
        st = 6 * t
        z.location = (x, yy[q] - .02, zz[q] + .02 * abs(math.sin(st)))
        zi(T, t, z, (.42, -.26, 1.05 + .08 * math.sin(st), .1, .3), (-.40, -.26, 1.05 - .08 * math.sin(st), -.1, .3), 1, yaw=.45, pitch=.06, lean=.02, brows=.9, blink=lt - 1.6)
        dolly(ease(u), (-1.4, .6, 1.05), (.35, -.5, 2.85), (-1.6, 6.2, 1.05), (.10, 6.2, .75), lerp(25, 22, ease(u)), (.05, -.05))
        return {}
    return anim


def s_puzzled(S, T):
    """Nizar holds the bone upside down, sideways, against his ear, before his eye, over his head like a hat; behind him Burghi copies every pose with a baguette; the customer behind them jumps up and down: it is mine!"""
    P.air("sand51", 1.45)
    lane(7, 10.)
    hb(DUNE(), None, (0, 7, -.05), (14, 9, .05), bevel=0)
    f = nizar(1.12)
    SL = slab(None, (0, 0, 0), 1.35)
    b = clerk()
    BG = K.empty("bag", (0, 0, 0))
    o = K.tube("bag", [(-.42, 0, 0), (-.2, 0, .01), (.2, 0, .01), (.42, 0, 0)], .085, K.pbr("b_brd", (.62, .33, .095), .8, bump=.6, bscale=12), BG, [.45, 1, 1, .45])
    for i in range(4):
        hb(K.pbr("b_br2", (.82, .60, .28), .9), BG, (-.24 + .16 * i, -.075, .045), (.045, .008, .012), (0, .7, 0), bevel=0)
    del o
    Sp = Spino("croc", "short", "thin")
    keylight(1.45, (0, 1.8, 1.8))
    PO = (((0, -.44, .92), (0, 0)), ((0, -.44, 1.00), (0, 1.57)), ((-.42, -.08, 1.22), (0, 1.4)), ((.05, -.52, 1.24), (.0, .0)), ((0, -.10, 1.62), (0, 0)))

    def anim(t, lt, u):
        k = min(4, int(5 * seg(u, .02, .98)))
        f_ = ease(min(1, (5 * seg(u, .02, .98) - k) * 3.2))
        a, c = PO[max(0, k - 1)], PO[k]
        p = Vector(a[0]).lerp(Vector(c[0]), f_)
        ry = lerp(a[1][1], c[1][1], f_)
        f.R.location, f.R.rotation_euler.z = (.55, 5.4, .02), -.15
        hv = Vector((.24 * math.cos(ry), 0, -.24 * math.sin(ry)))
        f.pose(t, (p.x * .8, (p.z - 1.1) * 1.2), .3, .3 + .2 * math.sin(3 * t), 0, 0, .10 * math.sin(2 * t), 0, 0, lt - 1.7, a=tuple(p + hv + Vector((0, 0, -.03))), b=tuple(p - hv + Vector((0, 0, -.03))))
        bpy.context.view_layer.update()
        SL.matrix_world = f.B.matrix_world @ Matrix.Translation(p + Vector((0, -.02, 0))) @ Matrix.Rotation(ry, 4, "Y") @ Matrix.Scale(1.25, 4)
        up = seg(p.z, .92, 1.62)
        bu(T, t, lt, b, -1.45, 5.0, .30, z=0, look=(.7, .3 * up), wide=1.1, brow=.7, tilt=.10 * math.sin(2 * t), arms=(1.6 + .9 * up, 1.6 + .9 * up), blink=lt - 1.1)
        BG.location = (-1.45 + .55 * p.x, 4.78, .62 + .95 * (p.z - .9) + .42)
        BG.rotation_euler = (0, ry, .2)
        j = abs(math.sin(7 * t))
        Sp.put(t, (4.05, 7.6, .35 * j), PI, 1.45, .12 + .10 * j, (.55, .55, .05), .6 * j, (-.6, -.2), 1.4, lt - 2.4, 1.0, .2, 0, None, ((.40, .05 + .1 * j), (.46, .12 * j)))
        dolly(ease(u), (-.75, .15, 1.35), (.45, .35, 1.60), (.05, 6, 1.45), (.25, 6, 1.42), lerp(24, 24, u), (.05, -.05))
        return {}
    return anim


def s_memory(S, T):
    """Inside Nizar's head: a tidy little room with a thousand jars on shelves, each with a picture in it; a small Nizar puts in one more: in it only a white line, bright as a glow-worm; the lid, the label, the last free place."""
    P.air("rain51", 1.4)
    n, k = 60, 20                                                    # the inside of a round head
    a, v = np.meshgrid(np.linspace(PI * .02, PI * .98, n), np.linspace(0, 1, k))
    K.mesh("dom", np.stack([5.0 * np.cos(a) * np.cos(v * 1.45), 5.2 + 4.6 * np.sin(a) * np.cos(v * 1.45), 4.6 * np.sin(v * 1.45)], -1).reshape(-1, 3), OK.grid(n, k), K.pbr("b_dom", (.34, .17, .060), .95, bump=.5, bscale=6), None)
    hb(O.WOOD(0), None, (0, 6, -.06), (7, 6, .05), bevel=0)
    gm = K.pbr("b_gls", (.60, .74, .56), .05, alpha=.10, coat=1.)
    r = random.Random(5)
    cs = (S0.TOM(), MUST(), OLIV(), PETR(), LEATHER())

    def jar(par, loc, c=None):
        E = K.empty("jar", loc, par)
        V.lathe("jar", [(0, .01), (.105, .01), (.115, .05), (.115, .26), (.085, .31), (.085, .33)], gm, E, n=30)
        cyl(BRAS(), E, (0, 0, .345), .092, .035, n=30)
        if c is not None:
            q = r.randrange(4)
            if q == 0:
                ball(cs[c], E, (0, 0, .12), .07)
            elif q == 1:
                K.prim("cone", "jr", cs[c], E, loc=(0, 0, .13), radius1=.07, radius2=.01, depth=.17, vertices=16)
            elif q == 2:
                hb(cs[c], E, (0, 0, .11), (.05, .03, .07), bevel=.01)
            else:
                ring(cs[c], E, (0, 0, .14), .055, .018, (PI / 2, 0, 0))
        return E
    for j in range(5):
        zz = .45 + .56 * j
        hb(O.WOOD(1), None, (0, 8.0, zz - .02), (3.5 - .28 * max(0, j - 1), .20, .02), bevel=.005)
        m = 13 - j
        for i in range(m):
            x = (-3.2 + .22 * max(0, j - 1)) + (6.4 - .44 * max(0, j - 1)) * i / (m - 1)
            if j == 1 and i == 8:
                FREE = Vector((x, 7.95, zz))
                continue
            jar(None, (x, 7.95, zz), (i * 3 + j) % 5)
    J = jar(None, (0, 0, 0))
    J.scale = (1.35,) * 3
    LN = K.tube("jln", [(-.055, 0, .08), (-.02, 0, .15), (.02, 0, .17), (.055, 0, .25)], .020, glow("b_wln", (1, .93, .74), 2.2), J, [.5, 1.1, 1, .5])
    LI = K.light("POINT", (0, 0, 0), 38, (1, .88, .60), .1)
    f = nizar(.95, bag=False)
    # two round windows: his eyes, seen from the inside
    for q in (-1, 1):
        ring(BRAS(), None, (q * 1.35, 8.75, 3.95), .50, .05, (PI / 2 - .55, 0, 0))
        cyl(glow("b_eyw", (.95, .66, .30), .9), None, (q * 1.35, 8.80, 3.97), .48, .02, (PI / 2 - .55, 0, 0), n=50)
    K.light("POINT", (0, 5.6, 3.6), 480, (1, .82, .54), .5)
    keylight(1.15, (0, 1.8, 1.8))

    def anim(t, lt, u):
        w = ease(seg(u, .06, .52))
        x = lerp(-2.6, FREE.x - .10, w)
        f.R.location = (x, lerp(5.2, 6.95, w), .02 + .04 * abs(math.sin(8 * t)) * (w < 1) + .30 * ease(seg(u, .52, .62)))
        f.R.rotation_euler.z = lerp(.75, PI - .25, ease(seg(u, .30, .52)))
        p = ease(seg(u, .60, .78))
        f.pose(t, (0, .1), .5, .7, 0, 0, .03 * math.sin(4 * t), 0, 0, lt - 1.3, a=(.17, -.44 - .10 * p, .95), b=(-.17, -.44 - .10 * p, .95))
        bpy.context.view_layer.update()
        h = f.B.matrix_world @ Vector((0, -.50, .80))
        J.location = h.lerp(FREE, p)
        J.scale = (lerp(1.45, 1.05, p),) * 3
        LI.location = J.location + Vector((0, -.25, .25))
        LI.data.energy = 38 * (1 + .25 * math.sin(3 * t))
        LN.rotation_euler = (0, .10 * math.sin(2 * t), 0)
        dolly(ease(u), (-1.0, .1, 1.55), (.55, .75, 1.65), (-.8, 6.6, 1.35), (.45, 7.4, 1.35), lerp(23, 25, u), (-.04, .04))
        return {}
    return anim


def s_report(S, T):
    """At the counter: Burghi fires questions like a typewriter, every question a slip that lands on Ziad: on the head, on the shoulders, one on the nose; at the last one there is only a pair of eyes left between the slips."""
    P.air("offi51", 1.4)
    shelves(8.4, -6, 6, seed=97)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.7, 1.25, .72, -1.6, bell=True)
    b = clerk()
    z = ziad((0, 0, 0))
    r = random.Random(9)
    SL_ = []
    for i in range(30):
        E = K.empty("slp", (0, 0, 0))
        hb(IVOR() if i % 3 else MUST(), E, (0, 0, 0), (.13, .004, .10), bevel=0)
        # a mirrored question mark: the Arabic one
        K.tube("slp", [(.035, -.008, .035), (.0, -.008, .065), (-.035, -.008, .035), (-.012, -.008, .005), (0, -.008, -.022)], .010, S0.TOM() if i % 3 else INK(), E)
        ball(S0.TOM() if i % 3 else INK(), E, (0, -.008, -.055), .012)
        a = r.uniform(0, 2 * PI)
        tz = r.uniform(.30, 1.62)
        rr = .30 if tz < 1.25 else .17
        SL_.append((E, Vector((rr * math.cos(a) * .95, -abs(rr * .85 * math.sin(a)) - .08, tz)), .02 + .80 * i / 30, r.uniform(-.7, .7)))
    Sp = Spino("croc", "short", "thin")
    keylight(1.4, (0, 2.2, 1.7))

    def anim(t, lt, u):
        z.location = (1.15, 5.5, 0)
        fl = .06 * math.sin(9 * t)
        zi(T, t, z, (.48, -.26, 1.05 + fl, .1, .3), (-.48, -.30, 1.12 - fl, -.1, .3), 1, yaw=-.30, pitch=.0, lean=-.05, brows=1.1, blink=lt - 1.2)
        for E, p, a, q in SL_:
            e = seg(u, a, a + .09)
            goal = Vector(z.location) + p
            E.location = Vector((-.85, 5.1, 1.35)).lerp(goal, e) + Vector((0, 0, .35 * math.sin(PI * e))) if e > 0 else (0, 0, -9)
            E.rotation_euler = (0, q + 9 * (1 - e), .4 * p.x)
        s = math.sin(21 * t)
        bu(T, t, lt, b, -1.45, 6.15, .45, z=.42, look=(.75, .1), wide=1.25, brow=.7, tilt=.05 * s, arms=(1.7 + .4 * s, 1.95 - .4 * s), blink=lt - 1.8)
        Sp.put(t, (5.1, 7.2, 0), PI, 1.45, .05, (.60, .44, -.18), 0, (-.6 + .3 * math.sin(2 * t), -.2), 1.2, lt - 2.3, 1.0, .07)
        dolly(ease(u), (-.5, .55, 1.35), (.65, .95, 1.55), (-.05, 6, 1.35), (.45, 6, 1.35), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_tash(S, T):
    """Nizar's memory of that day as a painting: market, rug, box: everything fades from the edges like wet ink, the face too, until only the moustache hangs in the air, huge, and twitches; Burghi hangs it on the wall as a wanted picture."""
    P.air("inkp51", 1.35)
    hb(K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6), None, (0, 6, -.05), (12, 7, .05), bevel=0)
    f = tashman(1.42)
    r = random.Random(3)
    BT = []
    for i in range(5):                                               # paper scenery that falls away
        E = K.empty("bck", (-3.6 + 1.8 * i, 8.4 + .3 * (i % 2), 0))
        w, h = .75, 1.0 + .5 * ((i * 2) % 3) * .6
        hb((K.pbr("b_cl80", (.60, .33, .135), .95), K.pbr("b_cl81", (.52, .25, .090), .95))[i % 2], E, (0, 0, h), (w, .03, h), bevel=0)
        hb(PETR(), E, (.1, -.035, .45), (.18, .004, .45), bevel=0)
        BT.append((E, i))
    BIG = K.empty("big", (0, 0, 0))
    m = K.pbr("b_tas", (.040, .025, .014), .7, bump=1., bscale=40)
    SD = []
    for q in (-1, 1):
        e = K.empty("bgs", (0, 0, 0), BIG)
        K.tube("tas", [(0, 0, .010), (q * .10, -.030, .020), (q * .22, -.010, -.020), (q * .33, .020, .010), (q * .36, .025, .075), (q * .31, .015, .10)], .046, m, e, [1., 1.2, 1.05, .7, .45, .2])
        SD.append((e, q))
    DR = [(ball(INK(), None, (0, 0, -9), .03), r.uniform(-1.2, 1.2), r.random()) for _ in range(26)]
    b = clerk()
    FR = K.empty("frm", (0, 0, 0))
    for q in (-1, 1):
        hb(BRAS(), FR, (q * 1.45, 0, 0), (.06, .05, .72), bevel=.02)
        hb(BRAS(), FR, (0, 0, q * .68), (1.50, .05, .06), bevel=.02)
    z = ziad((0, 0, 0))
    keylight(1.35, (0, 1.6, 1.9))

    def anim(t, lt, u):
        fd = seg(u, .22, .56)
        for E, i in BT:
            g = ease(seg(u, .14 + .05 * i, .30 + .05 * i))
            E.rotation_euler = (1.5 * g, 0, 0)
            E.location.z = -1.5 * seg(u, .30 + .05 * i, .42 + .05 * i)
        f.R.location, f.R.rotation_euler.z = (.35, 6.4, -2.7 * ease(fd) ** 1.5), 0
        f.pose(t, (0, 0), .4, .4, .15 * math.sin(1.3 * t), 0, 0, 0, 0, lt - 1.2, a=(.40, -.30, .80), b=(-.40, -.30, .80))
        on = u > .22
        f.mst.scale = (.001 if on else 1,) * 3
        k = ease(seg(u, .30, .58))
        BIG.location = (.35, lerp(6.03, 5.6, k), lerp(1.45, 1.75, k) + .04 * math.sin(2 * t) * k) if on else (0, 0, -9)
        BIG.scale = (lerp(1.42, 3.5, k),) * 3
        for e, q in SD:
            e.rotation_euler = (0, q * (.10 * math.sin(6 * t) + .22 * max(0, math.sin(2.1 * t)) ** 8), 0)
        for o, x, p in DR:
            e = seg(u, .24 + .3 * p, .42 + .3 * p)
            o.location = (.35 + x, 6.0, 2.1 * (1 - e * e)) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.025, .02, .06)
        h = ease(seg(u, .66, .84))
        FR.location, FR.rotation_euler = (.35, 5.75, lerp(5.2, 1.78, h) + .04 * math.sin(2 * t) * (1 - h)), (0, .05 * math.sin(4 * t) * (1 - h), 0)
        bu(T, t, lt, b, -1.95, 5.0, lerp(.35, .6, h), z=.55 * h, look=(.7, .5), wide=1.2, brow=1.0, tilt=.06 * math.sin(3 * t), arms=(1.6, lerp(1.7, 2.3, h)), blink=lt - 1.7)
        z.location = (2.95, 5.4, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.40 + .06 * math.sin(2 * t), -.36, 1.30, -.1, .1), 1, yaw=-.38, pitch=-.08, lean=0, brows=.9, blink=lt - 2.5)
        dolly(ease(u), (-.5, -.25, 1.35), (.45, .25, 1.65), (.15, 6, 1.45), (.35, 6, 1.55), lerp(23, 23, u), (.04, -.05))
        return {}
    return anim
