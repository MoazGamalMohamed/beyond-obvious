"""FILM 53, scene 7: the kitchen of the frogs

Lines: 0 B I hear croaking! is this the kitchen of the frogs? | 1 Z yes! a chemist said: this is dried frog spawn! | 2 B eggs? and how did they go up into the sky? | 3 Z the wind carried them from a far pond! | 4 B and does the wind carry a frog? | 5 Z sometimes! fish and frogs came down after strong storms! | 6 B and I am waiting for a rain of macaroni! | 7 Z but frogs' eggs do not look like kebab! | 8 B we beg your pardon, frogs! you are innocent!"""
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
SOURCES = [(1, 1, "Mental Floss"), (3, 3, "Mental Floss"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_choir)), dict(t0=w(1) - .3, f=live(s_line)), dict(t0=w(2) - .3, f=live(s_ladder)), dict(t0=w(3) - .3, f=live(s_wind)),
            dict(t0=w(4) - .3, f=live(s_fan)), dict(t0=w(5) - .3, f=live(s_storm)), dict(t0=w(6) - .3, f=live(s_pasta)), dict(t0=w(7) - .3, f=live(s_scale)),
            dict(t0=w(8) - .3, f=live(s_sorry))]


def _pads(n=9, seed=1, box=((-4, 4), (4.2, 9)), z=.0):
    """Lily pads with a cut; returns their empties."""
    r = random.Random(seed)
    out = []
    for i in range(n):
        E = K.empty("pad", (r.uniform(*box[0]), r.uniform(*box[1]), z))
        s = r.uniform(.28, .52)
        k = 40
        a0 = r.uniform(0, 6)
        v = [(0, 0, .012)] + [(s * math.cos(a0 + .25 + (2 * PI - .5) * j / k), .85 * s * math.sin(a0 + .25 + (2 * PI - .5) * j / k), .022 + .012 * math.sin(3 * j)) for j in range(k + 1)]
        K.mesh("pad", v, [(0, j, j + 1) for j in range(1, k + 1)], K.pbr("g_pad%d" % (i % 2), ((.10, .23, .050), (.17, .27, .055))[i % 2], .4, coat=.5, bump=.3, bscale=9), E).modifiers.new("s", "SOLIDIFY").thickness = .016
        if i % 3 == 0:
            for q in range(10):
                a = 2 * PI * q / 10
                ball(IVOR(), E, (.09 * math.cos(a), .09 * math.sin(a), .07), (.055, .025, .045), (0, -.5, a))
            ball(MUST(), E, (0, 0, .07), .045)
        out.append(E)
    return out


def _pond(seed=1, reeds=True):
    """A pond in the evening: water, far banks, reeds with brown heads."""
    P.air("pond53", 1.6)
    w = K.pbr("g_pnd", (.030, .085, .048), .10, coat=1., bump=.12, bscale=3, col2=(.060, .115, .050), cscale=.6)
    hb(w, None, (0, 14, -.10), (24, 14, .08), bevel=0)
    meadow(.30, seed, y=(13.5, 34), amp=.4)
    for v in next(o for o in bpy.data.objects if o.name.startswith("dun")).data.vertices:   # the bank goes down into the water
        if v.co.y < 15.2:
            v.co.z -= 1.6 * ((15.2 - v.co.y) / 1.7) ** 1.3
    r = random.Random(seed)
    if reeds:
        g, br = K.pbr("g_red", (.16, .24, .060), .8), K.pbr("g_ctl", (.18, .080, .030), .95, bump=.8, bscale=40)
        for i in range(70):
            x = r.choice((-1, 1)) * r.uniform(3.0, 8.5)
            y, h = r.uniform(6.5, 12.5), r.uniform(1.2, 2.5)
            b = r.uniform(-.25, .25)
            K.tube("red", [(x, y, -.1), (x + b * .3, y, h * .6), (x + b, y, h)], .022, g, None, [1, .8, .3])
            if i % 3 == 0:
                cyl(br, None, (x + b * .8, y, h * .93), .050, .28, (0, b * .5, 0), n=20, bevel=.03)
    for x, y, s, k in ((-7, 16, 1.9, 1), (6.6, 17, 2.1, 2), (1.2, 20, 1.8, 1)):
        tree((x, y, .1), s, k)


def _eggs(par=None, n=26, s=.30, seed=2):
    """A lump of spawn: clear beads with a dark dot."""
    r = random.Random(seed)
    E = K.empty("egg", (0, 0, 0), par)
    for i in range(n):
        a, d = r.uniform(0, 2 * PI), s * math.sqrt(r.random())
        p = (d * math.cos(a), .7 * d * math.sin(a), .05 + (s - d) * r.uniform(.0, .8))
        ball(K.pbr("g_egg", (.70, .74, .46), .05, coat=1., alpha=.42), E, p, .070)
        ball(INK(), E, p, .026)
    return E


def _croak(t, F, ph=0., k=1.):
    E, ey, sac, mo = F
    v = k * max(0, math.sin(6 * t + ph))
    sac.scale, sac.location = (.02 + .12 * v,) * 3, (0, -.185 - .06 * v, .225)
    return v


def s_choir(S, T):
    """A choir on lily pads: small frogs in rows, a fat one with a baton of reed conducts; throats swell in turn, three voices; between them Burghi's head comes up out of the water with a lily on his cook's hat; all stop; they go on."""
    _pond(71)
    _pads(8, 3, ((-4.5, 4.5), (4.0, 5.2)))
    FR = []
    for i in range(9):
        x, y = -1.55 + .62 * (i % 6 if i < 6 else 0) if i < 6 else -.95 + .95 * (i - 6), 6.3 if i < 6 else 7.1
        z_ = .05 if i < 6 else .42
        if i >= 6:
            ball(STONE9(), None, (x, y + .05, .10), (.42, .34, .30))
        else:
            cyl(K.pbr("g_pad0", (.10, .23, .050), .4, coat=.5, bump=.3, bscale=9), None, (x, y, .02), .30, .03, n=40)
        F = frog(None, .95 if i < 6 else 1.10, i)
        F[0].location = (x, y, z_)
        FR.append((F, x, y, z_, i))
    C_ = frog(None, 1.35, 1)
    C_[0].location, C_[0].rotation_euler = (1.95, 5.1, .05), (0, 0, -1.15)
    cyl(K.pbr("g_pad0", (.10, .23, .050), .4, coat=.5, bump=.3, bscale=9), None, (1.95, 5.1, .02), .46, .03, n=50)
    BT = K.empty("btn", (0, 0, 0))
    K.tube("btn", [(0, 0, 0), (0, 0, .45)], .014, IVOR(), BT, [1.3, .5])
    AR = K.tube("arm", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .036, K.pbr("g_frg1", (.30, .33, .050), .35, coat=.7, bump=.3, bscale=26), None)
    b = burghi()
    LY = K.empty("lly", (0, 0, 0))
    for q in range(10):
        a = 2 * PI * q / 10
        ball(IVOR(), LY, (.09 * math.cos(a), .09 * math.sin(a), .04), (.065, .028, .05), (0, -.5, a))
    ball(MUST(), LY, (0, 0, .04), .05)
    RG = [ring(K.pbr("g_rpl", (.42, .50, .28), .1, coat=1., alpha=.4), None, (-.15, 5.1, .0), 1., .010) for _ in range(3)]
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        up = ease(seg(u, .40, .54))
        hush = seg(u, .54, .58) * (1 - seg(u, .76, .80))
        for F, x, y, z_, i in FR:
            v = _croak(t, F, 2.1 * (i % 3), 1 - hush)
            F[0].location = (x, y, z_ + .03 * v)
            F[1].put((.7, .1) if hush < .5 else (max(-1, min(1, (-.15 - x))), -.4), .9 + .5 * hush, lt - 1.3 - .2 * i, .3 + .6 * hush)
        a = 1.0 * math.sin(6 * t) * (1 - hush)
        h = Vector((1.72 - .10 * abs(a), 4.92, .62 + .16 * a))
        A.pts(AR, [(1.80, 5.0, .34), (1.70, 4.90, .48), h])
        BT.location, BT.rotation_euler = h, (0, -.7 + .5 * a, 0)
        C_[1].put((-.2, .1), .8 + .4 * hush, lt - 2.2, -.4 + .5 * (1 - hush))
        _croak(t, C_, 0, .4 * (1 - hush))
        bz = lerp(-1.95, -.72, up)
        bu(T, t, lt, b, -.15, 5.1, .0, z=bz, look=(.8 * math.sin(2.2 * t), .1), wide=1.2, brow=1.0, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.4), blink=lt - 3.0)
        LY.location, LY.rotation_euler = (-.02, 5.02, bz + 1.96), (.1, .25 + .05 * math.sin(3 * t), 0)
        for i, o in enumerate(RG):
            q = (.8 * t + i / 3) % 1
            o.scale = (.3 + .7 * q,) * 2 + (1,) if up > .05 else (1e-3,) * 3
            o.location.z = .0 - .02 * q
        dolly(ease(u), (-.75, 1.05, 1.15), (.45, 1.25, .95), (-.25, 6, .72), (.10, 6, .78), lerp(23, 25, u), (-.04, .04))
        return {}
    return anim


def s_line(S, T):
    """The chemist (goatee, spectacles) in a rowing boat hangs frogs' eggs with pegs on a washing line between two reeds; he bites one like a pearl and nods; a frog mother in a head scarf paddles past and takes them down again behind him."""
    _pond(72)
    _pads(9, 5, ((-4.5, 4.5), (4.0, 5.0)))
    f = prof(1, .95)
    BO = K.empty("bot", (0, 0, 0))
    n, m = 40, 9
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    K.mesh("bot", np.stack([1.05 * v ** .5 * np.cos(a) * (1 + .06 * v), .42 * v ** .5 * np.sin(a), .36 * v ** 3 + .10 * np.abs(np.cos(a)) ** 3 * v ** 3 - .06], -1).reshape(-1, 3), OK.grid(n, m), O.WOOD(1), BO).modifiers.new("s", "SOLIDIFY").thickness = .035
    hb(O.WOOD(2), BO, (-.55, 0, .20), (.12, .36, .02), bevel=.004)
    for x in (-2.1, 2.1):
        cyl(O.WOOD(1), None, (x, 6.0, .95), .045, 2.0)
    L_ = K.tube("lin", [(-2.1, 6, 1.86), (-1, 6, 1.76), (0, 6, 1.73), (1, 6, 1.76), (2.1, 6, 1.86)], .010, IVOR(), None)
    zl = lambda x: 1.73 + .13 * (x / 2.1) ** 2
    HG = []
    for i in range(7):
        e = K.empty("hng", (-1.6 + .50 * i, 6.0, zl(-1.6 + .5 * i)))
        for k in range(4):
            ball(K.pbr("g_egg", (.70, .74, .46), .05, coat=1., alpha=.42), e, (.012 * (-1) ** k, 0, -.13 - .115 * k), .062)
            ball(INK(), e, (.012 * (-1) ** k, 0, -.13 - .115 * k), .024)
        for q in (-1, 1):
            hb(O.WOOD(2), e, (q * .010, -.012, -.02), (.007, .012, .055), (0, q * .08, 0), bevel=.002)
        HG.append(e)
    M_ = frog(None, 1.25, 0)
    K.tube("scf", [(-.16, .02, .40), (-.12, -.0, .54), (0, .0, .60), (.12, 0, .54), (.16, .02, .40)], .045, MUST(), M_[0], [.7, 1, 1, 1, .7])
    BK = V.lathe("bsk", [(0, 0), (.16, 0), (.21, .16), (.19, .16), (.15, .02), (0, .02)], O.WOOD(1), M_[0], n=40)
    BK.location = (0, .30, .12)
    PE = ball(K.pbr("g_egg", (.70, .74, .46), .05, coat=1., alpha=.42), None, (0, 0, -30), .050)
    keylight(1.3, (0, 1.6, 1.9))

    def anim(t, lt, u):
        x = lerp(-1.0, .85, ease(seg(u, .05, .70)))
        BO.location, BO.rotation_euler = (x, 5.45, .06 + .02 * math.sin(2 * t)), (0, .04 * math.sin(2.3 * t), 0)
        f.R.location, f.R.rotation_euler = (x, 5.45, .08 + .02 * math.sin(2 * t)), (0, .04 * math.sin(2.3 * t), -.15)
        ta = seg(u, .74, .80) * (1 - seg(u, .84, .88))
        f.pose(t, look=(.2, .7) if u < .72 else (0, -.3), wide=.9, brow=.4 + .4 * ta, yaw=0, nod=-.10 * (u < .72) + .14 * math.sin(9 * t) * (u > .86), talk=.5 * (.80 < u < .9), blink=lt - 1.6, a=(.40, -.10, 1.42) if u < .72 else (.12, -.40, 1.10 + .10 * ta), b=(-.36, -.14, 1.34) if u < .72 else (-.34, -.14, .62))
        PE.location = Vector(f.R.location) + .95 * Vector((.08, -.46, 1.16 + .10 * ta)) if .73 < u < .82 else (0, 0, -30)
        mx = x - 1.35 - .25 * seg(u, .1, .5)
        M_[0].location, M_[0].rotation_euler = (lerp(-2.6, -.2, seg(u, .25, 1)), 5.7, -.02 + .04 * abs(math.sin(5 * t))), (0, 0, .75)
        mx = M_[0].location.x
        M_[1].put((.4, .8), 1.0, lt - 2.4, -.7)
        for i, e in enumerate(HG):
            hx = -1.6 + .5 * i
            tk = seg(u, .25 + .75 * (hx - .05 + 2.6) / 2.4, .25 + .75 * (hx - .05 + 2.6) / 2.4 + .05)
            on = x + .42 > hx
            e.location = Vector((hx, 6.0, zl(hx))).lerp(Vector((mx - .22, 5.9, .62)), ease(tk)) if on and tk < 1 else (0, 0, -30)
            e.rotation_euler = (0, .12 * math.sin(4 * t + i), 0)
        dolly(ease(u), (-.75, .95, 1.35), (.25, 1.15, 1.20), (-.45, 6, 1.12), (.0, 6, 1.10), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_ladder(S, T):
    """From a lily pad a ladder goes up into a cloud; frogs with small suitcases climb one after another; the last one drags a lump of eggs on a string; the cloud sinks under the weight; the ladder folds up; they all sit in the cloud like in cotton wool."""
    _pond(73)
    _pads(9, 6, ((-4.5, 4.5), (4.0, 5.4)))
    CL = K.empty("cld", (.35, 6.3, 2.9))
    cloud(CL, 1.25, 3)
    LA = K.empty("lad", (0, 0, 0))
    RU = [(K.tube("ldr", [(0, 0, 0), (0, 0, 1)], .030, O.WOOD(2), None), q) for q in (-1, 1)]
    SP = [cyl(O.WOOD(1), None, (0, 0, -30), .020, .46, (0, PI / 2, 0)) for _ in range(11)]
    FR = []
    for i in range(5):
        F = frog(None, .92, i)
        c = K.empty("cas", (.27, -.05, .16), F[0])
        hb((RED(), PETR(), MUST(), LEATHER(), OLIV())[i], c, (0, 0, 0), (.045, .12, .085), bevel=.015)
        K.tube("cah", [(0, -.05, .085), (0, -.04, .13), (0, .04, .13), (0, .05, .085)], .010, INK(), c)
        FR.append(F)
    EG = _eggs(None, 22, .24)
    ST_ = K.tube("str", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .009, IVOR(), None)
    b = burghi()
    BO = K.empty("bbo", (-1.45, 5.35, 0))
    V.lathe("tub", [(0, -.05), (.40, -.05), (.52, .26), (.55, .27), (.50, .28), (.40, .0), (0, .0)], O.WOOD(1), BO, n=60)
    keylight(1.35, (0, 1.6, 2.2))

    def anim(t, lt, u):
        sk = ease(seg(u, .66, .84))
        fold = ease(seg(u, .64, .76))
        top = lerp(2.75, 1.15, sk) + .03 * math.sin(2 * t)
        CL.location = (.35 + .1 * math.sin(.8 * t), 6.3, top + .10)
        x0, y0 = .35, 5.65
        bow = .75 * fold
        def pt(k, q=0):
            return Vector((x0 + q * .23 + bow * math.sin(PI * k) * 1.0, y0 + .45 * k, lerp(.03, top, k)))
        for (o, q) in RU:
            o.location = pt(0, q) if fold < 1 else (0, 0, -30)
            d = pt(1, q) - pt(0, q)
            o.scale = (1, 1, d.length)
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        for i, o in enumerate(SP):
            o.location = (pt((i + .5) / 11, -1) + pt((i + .5) / 11, 1)) / 2 - Vector((bow * math.sin(PI * (i + .5) / 11), 0, 0)) if fold < 1 else (0, 0, -30)
        for i, F in enumerate(FR):
            k = seg(u, -.36 + .15 * i, .20 + .115 * i)
            hop = abs(math.sin(9 * t + i)) * (0 < k < 1)
            seat = Vector((-.55 + .45 * i, 5.75 - .1 * (i % 2), top + .22 + .05 * math.sin(3 * t + i)))
            p = pt(min(1, k)) - Vector((bow * math.sin(PI * k), .12, -.05 - .05 * hop)) if k > 0 else Vector((x0 - .75 * (1 - seg(u, .2, .4)) - .1 * i, y0 - .35, .05))
            F[0].location = p.lerp(seat, ease(seg(u, .20 + .115 * i, .24 + .115 * i)))
            F[0].rotation_euler = (0, .10 * math.sin(9 * t + i) * (0 < k < 1), 0)
            F[1].put((0, .7) if k < 1 else (.4 * math.sin(2 * t + i), -.5), 1.0 + .3 * fold, lt - 1.1 - .7 * i, .6)
        lp = Vector(FR[4][0].location)
        EG.location = lp + Vector((.42 + .05 * math.sin(5 * t), -.05, -.18 if lp.z > .4 else 0))
        A.pts(ST_, [lp + Vector((.1, -.15, .15)), lp + Vector((.3, -.12, .10)), Vector(EG.location) + Vector((0, 0, .16))])
        BO.rotation_euler = (0, .05 * math.sin(2.4 * t), 0)
        bu(T, t, lt, b, -1.45, 5.35, .35, z=.05 + .02 * math.sin(2.4 * t), look=(.7, .8 - .9 * sk), wide=1.2, brow=1.0, nod=-.22 * (1 - sk), tilt=.05 * math.sin(2.4 * t), arms=(1.6, 2.1 - .5 * sk), blink=lt - 2.1)
        dolly(ease(u), (-.95, .85, .95), (.25, .65, 1.55), (-.25, 6, 1.15), (-.10, 6, 1.45), lerp(21, 22, u), (.05, -.04))
        return {}
    return anim


def s_wind(S, T):
    """A whirl of wind takes the pond with it: a tall turning funnel of water with lily pads, eggs, a boot and three frogs who hold hands; it walks over the meadow; Ziad holds on to a tree and lies in the air like a flag."""
    P.air("yard53", 1.5)
    yard(74, None, 0, ((-5.4, 13.5, 1.4, 1), (5.8, 14, 1.5, 2)), ((-9, 9, 12),))
    n, m = 90, 40
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    FN = K.mesh("fnl", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("g_fnl", (.30, .42, .26), .15, coat=1., alpha=.42, bump=.5, bscale=7), None)
    r = random.Random(6)
    BD = [(K.tube("bnd", [(0, 0, .1 * i) for i in range(9)], r.uniform(.018, .040), K.pbr("g_bnd", (.62, .66, .42), .3, alpha=.7), None, [.1] + [1] * 7 + [.1]), r.random(), r.uniform(0, 6.28)) for _ in range(12)]
    IT = []
    for i in range(12):
        e = K.empty("fly", (0, 0, 0))
        if i % 4 == 0:
            cyl(K.pbr("g_pad0", (.10, .23, .050), .4, coat=.5, bump=.3, bscale=9), e, (0, 0, 0), .26, .03, n=30)
        elif i % 4 == 1:
            for k in range(7):
                p = (.08 * math.cos(k), .08 * math.sin(k), .05 * (k % 2))
                ball(K.pbr("g_egg", (.70, .74, .46), .05, coat=1., alpha=.42), e, p, .070)
                ball(INK(), e, p, .026)
        elif i % 4 == 2:
            K.tube("sho", [(0, 0, .26), (0, 0, .05), (.06, 0, -.03), (.20, 0, -.04)], .075, LEATHER(), e, [1.1, 1, 1, .8])
        else:
            for k in range(3):
                ball(MEAT(), e, (.04 * k, 0, 0), .02)
            K.tube("lly", [(0, 0, 0), (0, 0, -.35)], .012, K.pbr("g_gb0", (.13, .24, .045), .8), e)
            ball(IVOR(), e, (0, 0, .03), (.10, .10, .06))
        IT.append((e, r.uniform(.15, .95), r.uniform(0, 6.28)))
    FR = [frog(None, .85, i) for i in range(3)]
    TR = K.empty("trk", (-1.75, 5.4, 0))
    K.tube("trk", [(0, 0, 0), (.03, 0, 1.0), (-.02, 0, 2.2), (.05, 0, 3.4)], .13, K.pbr("g_tnk", (.24, .13, .055), .95, bump=1., bscale=14), TR, [1.5, 1, .9, .7])
    for i in range(12):
        aa = 2 * PI * i / 12
        ball(GRASS(), TR, (.75 * math.cos(aa), .6 * math.sin(aa), 3.2 + .3 * (i % 3)), (.55, .5, .42))
    z = ziad(hat=False)
    HT = K.empty("hat", (0, 0, 0))
    cap(HT)
    keylight(1.3, (0, 1.6, 2.0))

    def anim(t, lt, u):
        cx = lerp(1.9, 1.0, u)
        cx += .25 * math.sin(1.5 * t)
        rad = lambda q: .22 + 1.15 * q ** 1.6
        mid = lambda q: (cx + .30 * np.sin(3 * q - 2.5 * t) * q, 6.6)
        R_ = rad(v) * (1 + .05 * np.sin(5 * a - 11 * t + 9 * v))
        c = mid(v)
        A.put(FN, np.stack([c[0] + R_ * np.cos(a), c[1] + R_ * np.sin(a), .02 + 3.7 * v], -1).reshape(-1, 3))
        for o, p, f in BD:
            q0 = (p + .25 * t) % 1
            ps = []
            for i in range(9):
                q = min(1, q0 * .92 + .010 * i)
                an = f - 7 * t + .28 * i
                ps.append((mid(q)[0] + 1.06 * rad(q) * math.cos(an), 6.6 + 1.06 * rad(q) * math.sin(an), .02 + 3.7 * q))
            A.pts(o, ps)
        for i, (e, q, f) in enumerate(IT):
            q = (q + .06 * t) % 1
            an = f - 4.2 * t
            e.location = (mid(q)[0] + 1.22 * rad(q) * math.cos(an), 6.6 + 1.22 * rad(q) * math.sin(an), .1 + 3.6 * q)
            e.rotation_euler = (2 * t + i, 3 * t, i)
        for i, F in enumerate(FR):
            an = -3.2 * t + .62 * i
            F[0].location = (mid(.55)[0] + 1.10 * math.cos(an), 6.6 + 1.10 * math.sin(an), 1.75 + .12 * math.sin(4 * t + i))
            F[0].rotation_euler = (0, .4 * math.sin(3 * t + i), .5 * math.sin(an))
            F[1].put((0, 0), 1.6, 9, 1.0)
        k = ease(seg(u, .05, .25))
        z.location = (-1.52 + .1 * k, 4.95, .02 + .95 * k)
        zi(T, t, z, (-.02, -.32, 1.60, -.3, .1), (-.26, -.28, 1.42, -.3, .1), 1, yaw=.25, pitch=-.1, brows=1.3, blink=lt - 2.2)
        z.rotation_euler = (0, -1.18 * k + .07 * math.sin(11 * t) * k, 0)
        hq = seg(u, .30, .60)
        HT.location = Vector((-.2, 4.9, 1.9)).lerp(Vector((cx + .2, 5.4, 2.8)), hq) + Vector((0, 0, .4 * math.sin(PI * hq)))
        HT.rotation_euler = (4 * hq, 7 * hq, 2 * hq)
        dolly(ease(u), (-.35, .35, 1.05), (.25, .55, 1.45), (.10, 6, 1.50), (-.05, 6, 1.60), lerp(21, 21, u), (-.05, .06))
        return {}
    return anim


def s_fan(S, T):
    """Burghi's test: a fan as high as a man, a frog with a cape on a stool in front of it; he turns the lever to 3: the cape flies, the frog sits like a stone and yawns; Burghi himself flies away, hangs on the lever, then lands in the curtain of leaves."""
    P.air("noon53", 1.6)
    yard(75, None, 0, ((5.6, 13.5, 1.4, 1), (-6.2, 14.5, 1.6, 2)), ((-9, 9, 12),))
    FA = K.empty("fan", (-1.95, 5.6, 1.35))
    cyl(PETR(), None, (-2.05, 5.6, .55), .07, 1.0)
    cyl(PETR(), None, (-2.05, 5.6, .05), .42, .09, n=60, bevel=.02)
    ring(BRAS(), FA, (.10, 0, 0), .86, .030, (0, PI / 2, 0))
    for k in range(14):
        K.tube("grl", [(.14, .10 * math.cos(2 * PI * k / 14), .10 * math.sin(2 * PI * k / 14)), (.20, .5 * math.cos(2 * PI * k / 14 + .4), .5 * math.sin(2 * PI * k / 14 + .4)), (.10, .86 * math.cos(2 * PI * k / 14 + .7), .86 * math.sin(2 * PI * k / 14 + .7))], .008, BRAS(), FA)
    BL = K.empty("bld", (0, 0, 0), FA)
    for k in range(4):
        e = K.empty("blq", (0, 0, 0), BL)
        e.rotation_euler = (PI * k / 2, 0, 0)
        ball(MUST(), e, (0, 0, .42), (.03, .20, .36), (0, 0, .45))
    ball(BRAS(), BL, (0, 0, 0), .11)
    cyl(O.WOOD(1), None, (.35, 5.1, .30), .26, .60, n=50)
    F = frog(None, 1.25, 0)
    F[0].location = (.35, 5.1, .60)
    CP = K.mesh("cap", np.zeros((9 * 14, 3)), OK.grid(14, 9), RED(), None)
    CP.modifiers.new("s", "SOLIDIFY").thickness = .010
    ST_ = [(K.tube("wnd", [(0, 0, .1 * i) for i in range(5)], .010, K.pbr("g_bnd", (.62, .66, .42), .3, alpha=.7), None, [.1, 1, 1, 1, .1]), random.Random(i).random(), .3 + 1.9 * random.Random(i + 9).random()) for i in range(12)]
    LV = K.empty("lev", (-1.35, 5.25, .0))
    hb(STEEL(), LV, (0, 0, .35), (.10, .10, .35), bevel=.02)
    ARM = K.empty("lva", (0, -.08, .66), LV)
    cyl(BRAS(), ARM, (0, 0, .18), .018, .36)
    ball(RED(), ARM, (0, 0, .38), .055)
    b = burghi()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        on = ease(seg(u, .16, .30))
        BL.rotation_euler = (-(2 + 22 * on) * t, 0, 0)
        ARM.rotation_euler = (0, -.7 + 1.4 * on, 0)
        a, v = np.meshgrid(np.linspace(0, 1, 14), np.linspace(-1, 1, 9))
        L_ = .75
        lift = on
        x = .47 + L_ * a * lift + .10 * a * (1 - lift)
        zz = 1.03 - L_ * a * (1 - lift) * .8 + .07 * lift * np.sin(9 * a - 22 * t) * a
        A.put(CP, np.stack([x, 5.12 + v * (.13 + .10 * a) + .03 * np.sin(7 * a + 15 * t) * a * lift, zz], -1).reshape(-1, 3))
        yw = math.sin(PI * seg(u, .52, .72))
        F[1].put((-.5, .1), .9 - .7 * yw, lt - 1.6, .1 + .5 * yw)
        F[2].scale = (.02 + .05 * yw,) * 3
        F[3].scale = (1, 1, 1)
        for o, p, z_ in ST_:
            q = (1.6 * t + p) % 1
            A.pts(o, [(-1.7 + 5.0 * q + .18 * i, 5.2 + .3 * math.sin(p * 9), z_ + .05 * math.sin(5 * q + i)) for i in range(5)]) if on > .3 else A.pts(o, [(0, 0, -30 - .1 * i) for i in range(5)])
        fl = ease(seg(u, .30, .44))
        go = seg(u, .74, .90)
        hx, hz = -1.35 + .28, 1.0
        bx = lerp(-.85, -.42, fl) + 4.2 * go ** 1.5
        z0 = .02 + .62 * fl + .5 * math.sin(PI * go)
        bu(T, t, lt, b, bx + .0, 5.0 - .1 * fl, .1, z=z0, look=(-.4, .1) if go <= 0 else (.0, .0), wide=1.1 + .6 * fl, brow=1.0, tilt=.0, arms=(1.8 + .3 * math.sin(20 * t) * fl, 1.5), blink=lt - 1.1)
        b.rotation_euler = (0, 1.05 * fl + .08 * math.sin(17 * t) * fl + 5 * go, .1)
        dolly(ease(u), (.25, .45, 1.25), (-.10, .75, 1.35), (-.35, 6, 1.12), (.05, 6, 1.18), lerp(22, 23, u), (.04, -.04))
        return {}
    return anim


def _fish(par=None, s=1., m=0):
    E = K.empty("fsh", (0, 0, 0), par)
    E.scale = (s,) * 3
    c = K.pbr("g_fsh%d" % (m % 3), ((.36, .46, .40), (.66, .40, .10), (.16, .30, .27))[m % 3], .2, metal=.3, coat=1., bump=.6, bscale=30)
    ball(c, E, (0, 0, 0), (.24, .065, .11))
    K.mesh("ftl", [(.20, 0, 0), (.38, 0, .12), (.33, 0, 0), (.38, 0, -.12)], [(0, 1, 2), (0, 2, 3)], c, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .016
    K.mesh("ffn", [(-.06, 0, .10), (.10, 0, .10), (.08, 0, .19)], [(0, 1, 2)], c, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    for q in (-1, 1):
        ball(IVOR(), E, (-.145, q * .050, .025), .026)
        ball(INK(), E, (-.150, q * .070, .025), .014)
    return E


def s_storm(S, T):
    """After the storm in a village street: fish and frogs fall on roofs, slide down, jump off umbrellas; a lady has a frog on her hat; the cat lies on her back in the middle with open paws, in paradise; Ziad catches a fish with his cap."""
    P.air("yard53", 1.5)
    meadow(-.03, 76)
    hb(STONE9(), None, (0, 6.5, -.05), (6.5, 2.9, .06), bevel=.01)
    for x, r_ in ((-3.3, .35), (3.5, -.35), (.4, .05)):
        farmhouse((x, 10.2 + .6 * (abs(x) < 1), 0), 1.35, r_)
    r = random.Random(9)
    IT = []
    for i in range(26):
        if i % 4 == 3:
            F = frog(None, .62, i)
            F[1].put((0, 0), 1.4, 9, .8)
            e = F[0]
        else:
            e = _fish(None, r.uniform(.75, 1.15), i)
        IT.append((e, r.uniform(-3.4, 3.4), r.uniform(4.3, 8.2), r.random(), r.uniform(0, 6), i % 4 == 3))
    f = crouch(.95)
    UM = K.empty("umb", (0, 0, 0))
    n, m = 64, 8
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .66 * v * (1 - .05 * (1 - np.abs(np.cos(4 * a))) * v)
    K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), .80 - .30 * v ** 2], -1).reshape(-1, 3), OK.grid(n, m), RED(), UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    cyl(STEEL(), UM, (0, 0, .36), .012, .90)
    BF = _fish(None, 1.0, 1)
    CT = Cat()
    CF = [_fish(None, .8, i) for i in range(4)]
    z = ziad(hat=False)
    HT = K.empty("hat", (0, 0, 0))
    cap(HT)
    ZF = _fish(None, .9, 0)
    keylight(1.4, (0, 1.4, 1.9))

    def anim(t, lt, u):
        for e, x, y, p, w, fr in IT:
            q = (.62 * t + p) % 1
            if q < .55:
                k = q / .55
                e.location = (x, y, 5.6 * (1 - k * k) + .08)
                e.rotation_euler = (w + 3 * k * (not fr), (1.2 + .3 * w) * (not fr), w if not fr else 0)
            else:
                k = (q - .55) / .45
                e.location = (x + .5 * k * math.cos(w), y, .08 + .45 * abs(math.sin(2 * PI * k)) * (1 - k))
                e.rotation_euler = (PI / 2 * (not fr), .5 * math.sin(20 * t), w if not fr else 0)
        f.R.location, f.R.rotation_euler = (-1.55, 5.9, .02), (0, 0, .25)
        f.pose(t, look=(.3, .8), wide=1.2, brow=1.0, nod=-.06, talk=.4 * abs(math.sin(7 * t)), blink=lt - 1.7, a=(.34, -.28, 1.02), b=(-.34, -.14, .62))
        UM.location = Vector((-1.55, 5.9, .02)) + .95 * (Matrix.Rotation(.25, 3, "Z") @ Vector((.34, -.28, 1.12)))
        k = (.9 * t) % 1
        BF.location = Vector(UM.location) + Vector((.2 + .7 * k, -.1, .85 + 1.0 * k - 1.9 * k * k + .1))
        BF.rotation_euler = (0, 7 * k, .4)
        CT.put(t, (.35, 4.55, .16), .0, 1.15, (0, .9), 1.1 + .2 * math.sin(3 * t), lt - 2.6, .9, 0, 0, .8, 0)
        CT.E.rotation_euler = (-.95, .10 * math.sin(4 * t), .15)
        for i, o in enumerate(CF):
            q = (.8 * t + i / 4) % 1
            o.location = Vector((.35 + .25 * math.sin(3 * i), 4.35, lerp(3.4, .62, q))) if q < 1 else (0, 0, -30)
            o.rotation_euler = (0, -PI / 2 + .3 * math.sin(9 * t + i), .4)
        z.location = (1.60, 5.4, .02)
        c = seg(u, .30, .62)
        xx = 1.60 + .18 * math.sin(4 * t)
        h = Vector((xx - .30, 4.98, 1.40))
        zi(T, t, z, (h.x - 1.60 + .38, -.40, 1.36, -.8, .2), (h.x - 1.60 - .06, -.40, 1.36, -.8, .2), 1, yaw=-.10, pitch=-.14, lean=.03, brows=1.1, blink=lt - 2.3)
        HT.location, HT.rotation_euler = h + Vector((.10, -.05, .10)), (PI, 0, 0)
        q = seg(u, .34, .60)
        ZF.location = Vector((h.x + .1, 4.93, lerp(4.4, 1.50, q))) + Vector((0, 0, .10 * math.sin(12 * t) * (q >= 1)))
        ZF.rotation_euler = (0, 1.4 + .4 * math.sin(14 * t), .3)
        dolly(ease(u), (-.45, .15, 1.95), (.35, .65, 1.25), (-.10, 6, 1.25), (.05, 6, 1.12), lerp(21, 23, u), (-.04, .05))
        return {}
    return anim


def s_pasta(S, T):
    """Burghi in the field with the biggest bowl in the world, a sieve on his head, a fork over his shoulder; he looks up; a single noodle comes down, slowly, winds round his nose; then a hundred, then a ball of tomato: plop; it was only a dream: he wakes on the bowl, empty."""
    P.air("high53", 1.7)
    yard(77, (-5.0, 15), .3, ((5.6, 13.5, 1.5, 2),), ((-9, 9, 12.6),))
    V.lathe("bwl", [(0, .06), (.55, .06), (.62, .0), (.68, .06), (1.12, .52), (1.16, .56), (1.10, .56), (.62, .14), (0, .12)], IVOR(), None, n=90).location = (.15, 4.9, 0)
    ring(RED(), None, (.15, 4.9, .50), 1.105, .022)
    b = burghi()
    SV = K.empty("siv", (0, 0, 0))
    V.lathe("siv", [(.34, 0), (.36, .02), (.30, .16), (.14, .25), (0, .27)], STEEL(), SV, n=60)
    for k in range(18):
        for z_, rr in ((.08, .343), (.16, .306)):
            aa = 2 * PI * (k + .5 * (z_ > .1)) / 18
            ball(INK(), SV, (rr * math.cos(aa), rr * math.sin(aa), z_), .014)
    FK = fork(None, 1.5)
    r = random.Random(3)
    pm = K.pbr("g_pst", (.86, .62, .20), .45, coat=.5, sss=.1)
    NO = [(K.tube("pst", [(0, 0, .1 * i) for i in range(7)], .022, pm, None), r.uniform(-1.0, 1.0), r.uniform(-.75, .75), r.random(), r.uniform(0, 6)) for _ in range(52)]
    HP = [ (K.tube("pst", [(0, 0, .1 * i) for i in range(9)], .024, pm, None), r.uniform(0, 6), r.uniform(.2, .8), r.uniform(.2, .55)) for _ in range(30)]
    N1 = K.tube("pst", [(0, 0, .1 * i) for i in range(10)], .022, pm, None)
    TB = ball(RED(), None, (0, 0, -30), .26)
    SU = ball(K.pbr("g_tmo", (.42, .050, .010), .3, coat=.8), None, (.15, 4.9, .40), .1)
    CT = Cat()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        wk = seg(u, .86, .90)
        dr = 1 if wk < .5 else 0
        k1 = seg(u, .06, .36)
        c = Vector((lerp(.5, .02, k1), 4.98, lerp(4.0, 1.52, k1)))
        ps = []
        for i in range(10):
            a = .75 * i
            w = seg(u, .34, .42)
            ps.append(c + Vector((lerp(.05 * math.sin(3 * t + i), .10 * math.cos(a), w), lerp(0, -.10 - .08 * math.sin(a), w), lerp(.09 * i, .012 * i - .05, w))))
        A.pts(N1, ps) if dr else A.pts(N1, [(0, 0, -30 - .01 * i) for i in range(10)])
        fa = seg(u, .42, .50)
        fill = ease(seg(u, .46, .80)) * dr
        for i, (o, x, y, p, w) in enumerate(NO):
            q = (.75 * t + p) % 1
            on = i < 52 * fa and u < .84
            A.pts(o, [(.15 + x + .05 * math.sin(7 * t + w + j), 4.9 + y, lerp(4.6, .5, q) + .10 * j) if on else (0, 0, -30 - .01 * j) for j in range(7)])
        for i, (o, a0, d, l_) in enumerate(HP):
            on = i < 30 * fill
            A.pts(o, [(.15 + (d + .16 * math.cos(.8 * j + i)) * math.cos(a0 + .16 * j), 4.9 + (d + .16 * math.cos(.8 * j + i)) * math.sin(a0 + .16 * j) * .9, .20 + l_ * fill * (1 - .5 * d) + .05 * math.sin(j + i)) if on else (0, 0, -30 - .01 * j) for j in range(9)])
        tb = seg(u, .70, .80)
        TB.location = (.15, 4.72, lerp(4.6, .72, tb * tb)) if tb > 0 and dr else (0, 0, -30)
        sp = seg(u, .80, .84) * dr
        SU.scale, SU.location = (.62 * sp + 1e-4, .55 * sp + 1e-4, .16 * sp + 1e-4), (.15, 4.85, .52) if sp > 0 else (0, 0, -30)
        bz = .10 if dr else .10
        bu(T, t, lt, b, .15, 5.55, 0, z=.02, look=(0, .95) if dr else (0, -.6), wide=1.2 if dr else 1.0, brow=1.0 if dr else -.2, nod=-.20 if dr else .22, tilt=.05 * math.sin(3 * t), arms=(1.9 + .3 * math.sin(5 * t) * (fa > 0) * dr, 1.9 + .3 * math.sin(5 * t + 1) * (fa > 0) * dr) if dr else (1.1, 1.1), blink=lt - 1.2)
        SV.location, SV.rotation_euler = (.15, 5.56, 1.84), (-.2 if dr else .22, 0, 0)
        FK.location, FK.rotation_euler = (.88, 5.45, .75), (0, .22, .1)
        CT.put(t, (-1.55, 4.9, 0), .5, 1.1, (.5, .8) if dr else (.6, .1), 1.2, lt - 2.0, .8, -.15 if dr else 0, 0, 0, .2)
        dolly(ease(u), (.55, .45, 1.05), (-.35, .85, 1.45), (.05, 6, 1.35), (.05, 6, 1.02), lerp(21, 25, u), (.04, -.04))
        return {}
    return anim


def s_scale(S, T):
    """A great brass balance: Ziad puts frogs' eggs in one pan and a kebab on a skewer in the other; between them an owl-like frog mother in a head scarf compares with a lorgnette, is hurt to the heart, takes her eggs out and the pan with the kebab goes down with a bang on Burghi's wheel."""
    P.air("labo53", 1.6)
    room(4, 7.8)
    table(0, 5.0, 1.55, .55, .60)
    V.lathe("bal", [(0, .60), (.30, .60), (.28, .65), (.06, .70), (.04, 1.0), (.05, 1.6), (.035, 1.72), (0, 1.74)], BRAS(), None, n=60).location = (0, 5.05, 0)
    BM = K.empty("bam", (0, 5.05, 1.62))
    K.tube("bam", [(-1.05, 0, 0), (-.5, 0, .07), (0, 0, .03), (.5, 0, .07), (1.05, 0, 0)], .028, BRAS(), BM, [.7, 1, 1.4, 1, .7])
    PN = []
    for q in (-1, 1):
        e = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, 0), (.22, .015), (.34, .07), (.35, .08), (.22, .035), (0, .02)], BRAS(), e, n=60)
        th = [K.tube("pth", [(0, 0, 0), (0, 0, .1)], .006, BRAS(), None) for _ in range(3)]
        PN.append((q, e, th))
    EG = _eggs(None, 26, .22)
    KB = K.empty("kbb", (0, 0, 0))
    cyl(STEEL(), KB, (0, 0, 0), .009, 1.0, (0, PI / 2, 0))
    for i in range(7):
        x = -.30 + .10 * i
        if i % 2 == 0:
            hb(K.pbr("g_kbb", (.23, .085, .032), .5, coat=.6, bump=.8, bscale=20), KB, (x, 0, 0), (.045, .070, .065), (.3 * i, 0, 0), bevel=.02)
        else:
            cyl((OLIV(), RED(), OLIV())[i // 2 % 3], KB, (x, 0, 0), .070, .025, (0, PI / 2, 0), n=24)
    M_ = frog(None, 1.20, 0)
    K.tube("scf", [(-.16, .02, .40), (-.12, -.0, .54), (0, .0, .60), (.12, 0, .54), (.16, .02, .40)], .045, MUST(), M_[0], [.7, 1, 1, 1, .7])
    LG = K.empty("lrg", (0, 0, 0), M_[0])
    for q in (-1, 1):
        ring(BRAS(), LG, (q * .105, -.185, .450), .085, .010, (PI / 2, 0, 0))
    K.tube("lrh", [(.19, -.185, .43), (.26, -.18, .28)], .010, BRAS(), LG)
    TR = [ball(K.pbr("g_rdr", (.62, .74, .60), .05, coat=1., alpha=.45), None, (0, 0, -30), .022) for _ in range(6)]
    z, b = ziad(), burghi()
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        pe, pk = ease(seg(u, .04, .14)), ease(seg(u, .20, .30))
        off = ease(seg(u, .74, .82))
        a = .16 * pe - .24 * pk - .0 + .05 * math.sin(6 * t) * math.exp(-5 * seg(u, .3, 1)) - .10 * off
        a = max(-.34, a)
        BM.rotation_euler = (0, -a, 0)
        ps = {}
        for q, e, th in PN:
            tip = Vector((q * 1.05 * math.cos(a), 5.05, 1.62 + q * 1.05 * math.sin(a)))
            e.location = tip - Vector((0, 0, .66))
            for i, o in enumerate(th):
                w = 2 * PI * i / 3 + PI / 2
                A.pts(o, [tip, tip - Vector((.32 * math.cos(w), .32 * math.sin(w), .58))])
            ps[q] = Vector(e.location)
        ml = Vector((-.02, 4.70, .60))
        ep = Vector((1.05, 4.6, 1.8)).lerp(ps[1] + Vector((0, 0, .03)), pe)
        EG.location = ep.lerp(ml + Vector((.0, -.30, .10)), off)
        KB.location = Vector((-.8, 4.6, 2.0)).lerp(ps[-1] + Vector((0, 0, .10)), pk) if pk > 0 else (0, 0, -30)
        KB.rotation_euler = (0, .1, .35)
        cp = seg(u, .36, .74)
        lk = -.9 if cp < .4 else .9
        sad = seg(u, .62, .70)
        M_[0].location, M_[0].rotation_euler = ml, (0, 0, .35 * (-1 if lk < 0 else 1) * (cp > 0) * (1 - off))
        M_[1].put((lk * .8 * (cp > 0), .3), 1.0, lt - 1.4, .2 - 1.2 * sad)
        LG.location = (0, 0, 0) if u < .70 else (.15, -.05, -.25)
        for i, o in enumerate(TR):
            q = seg(u, .68 + .03 * i, .80 + .03 * i)
            o.location = Vector((-.02 + (.14 if i % 2 else -.14), 4.46, 1.10)) + Vector(((.25 if i % 2 else -.25) * q, -.1 * q, .25 * q - 1.0 * q * q)) if 0 < q < 1 else (0, 0, -30)
        z.location = (1.78, 5.75, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.42, 1.30 - .15 * pe, -.6, .1), 1, yaw=-.40, pitch=.08, brows=.6 + .5 * sad, blink=lt - 2.1)
        hit = math.sin(PI * seg(u, .80, .92))
        bu(T, t, lt, b, -1.85, 5.65, .45, z=.02 + .10 * hit, look=(.7, -.1), wide=1.1 + .5 * hit, brow=.9, tilt=.05 * math.sin(3 * t) + .15 * hit, arms=(1.6 + .6 * hit, 1.5), blink=lt - 2.7)
        dolly(ease(u), (.45, .85, 1.65), (-.25, 1.25, 1.45), (.05, 6, 1.25), (-.05, 6, 1.20), lerp(22, 24, u), (.04, -.04))
        return {}
    return anim


def s_sorry(S, T):
    """Burghi on his knee in a tub brings a cake with flies on it as a peace offering; the frog mother looks for a long time, then kisses him on the cheek: a small brass crown lands on his hat; all frogs jump on the tub; it sinks with trumpets."""
    _pond(78)
    _pads(9, 8, ((-4.6, 4.6), (3.9, 4.9)))
    cyl(K.pbr("g_pad0", (.10, .23, .050), .4, coat=.5, bump=.3, bscale=9), None, (.95, 5.2, .02), .52, .03, n=50)
    M_ = frog(None, 1.45, 0)
    K.tube("scf", [(-.16, .02, .40), (-.12, -.0, .54), (0, .0, .60), (.12, 0, .54), (.16, .02, .40)], .045, MUST(), M_[0], [.7, 1, 1, 1, .7])
    b = burghi()
    TU = K.empty("tub", (0, 0, 0))
    V.lathe("tub", [(0, -.10), (.44, -.10), (.58, .30), (.61, .31), (.56, .32), (.44, -.04), (0, -.04)], O.WOOD(1), TU, n=60)
    ring(BRAS(), TU, (0, 0, .16), .545, .016)
    CK = K.empty("cke", (0, 0, 0))
    cyl(K.pbr("g_cak", (.40, .20, .070), .8, bump=.5, bscale=30), CK, (0, 0, .06), .17, .12, n=50, bevel=.01)
    cyl(IVOR(), CK, (0, 0, .135), .175, .04, n=50, bevel=.015)
    FL_ = []
    for i in range(7):
        e = K.empty("fly", (0, 0, 0))
        ball(INK(), e, (0, 0, 0), (.020, .032, .018))
        for q in (-1, 1):
            ball(K.pbr("g_flw", (.70, .74, .56), .2, alpha=.5), e, (q * .026, .012, .014), (.024, .013, .004), (0, 0, q * .5))
        FL_.append(e)
    CR = K.empty("crw", (0, 0, 0))
    n = 40
    vv = []
    for j in range(2):
        for i in range(n):
            aa = 2 * PI * i / n
            zz = 0 if j == 0 else .10 + .07 * abs(math.sin(2.5 * aa))
            vv.append(((.13 + .02 * j) * math.cos(aa), (.13 + .02 * j) * math.sin(aa), zz))
    K.mesh("crw", vv, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], BRAS(), CR, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    FR = [(frog(None, .85, i), i) for i in range(5)]
    RG = [ring(K.pbr("g_rpl", (.42, .50, .28), .1, coat=1., alpha=.4), None, (-.45, 5.2, .0), 1., .010) for _ in range(3)]
    keylight(1.3, (0, 1.6, 1.8))

    def anim(t, lt, u):
        ks = math.sin(PI * seg(u, .46, .62))
        sk = seg(u, .80, 1.0)
        tz = .05 + .02 * math.sin(2.4 * t) - .62 * sk ** 1.5
        TU.location, TU.rotation_euler = (-.45, 5.2, tz), (0, .05 * math.sin(2.4 * t), 0)
        bu(T, t, lt, b, -.45, 5.2, .55 * (1 - .5 * seg(u, .6, .7)), z=tz - .08, look=(.8, -.2) if u < .46 else (.8, -.1) if u < .64 else (.0, .6), wide=1.1 + .5 * (u > .5), brow=1.0, nod=.12 * (u < .4), tilt=.05 * math.sin(2.4 * t) + .10 * ks, arms=(1.9, 1.9) if u < .5 else (1.5, 1.5), blink=lt - 1.5)
        M_[0].location = (.95 - .52 * ks, 5.10, .04 + .62 * ks)
        M_[0].rotation_euler = (0, 0, -.65)
        M_[1].put((-.5, .2), .85 + .2 * (u > .3) - .8 * (.52 < u < .58), lt - 1.9, -.9 + 1.4 * seg(u, .30, .42))
        _croak(t, M_, 0, .6 * (u > .7))
        CK.location = (.02, 4.72, tz + .92) if u < .66 else (.62, 4.72, .06)
        if .60 < u < .66:
            CK.location = Vector((.02, 4.72, tz + .92)).lerp(Vector((.62, 4.72, .06)), ease(seg(u, .60, .66)))
        c = Vector(CK.location)
        for i, e in enumerate(FL_):
            w = 5 * t + 2 * PI * i / 7
            e.location = c + Vector((.24 * math.cos(w), .20 * math.sin(w), .26 + .07 * math.sin(3 * w + i)))
            e.rotation_euler = (0, 0, w + PI)
        cr = seg(u, .60, .70)
        hd = Vector((-.45, 5.2, tz + 1.90))
        CR.location = hd + Vector((0, 0, 2.2 * (1 - cr) ** 2)) if cr > 0 else (0, 0, -30)
        CR.rotation_euler = (0, .10 * math.sin(3 * t), 3 * cr)
        for F, i in FR:
            q = seg(u, .70 + .035 * i, .80 + .035 * i)
            p0 = Vector((-2.2 + .95 * i, 6.7 + .3 * (i % 2), .05))
            p1 = Vector((-.45 + .55 * math.cos(1.3 * i + 2.2), 5.2 + .45 * math.sin(1.3 * i + 2.2), tz + .34))
            F[0].location = p0.lerp(p1, q) + Vector((0, 0, 1.1 * math.sin(PI * q)))
            F[1].put((.0, .3), 1.1, lt - 1.2 - .5 * i, .7)
            _croak(t, F, i, .8 * (q <= 0))
        for i, o in enumerate(RG):
            q = (.8 * t + i / 3) % 1
            o.scale = ((.65 + .9 * q) * (1 + .5 * sk),) * 2 + (1,)
        dolly(ease(u), (.45, 1.15, 1.15), (-.15, .75, 1.25), (.05, 6, 1.12), (-.10, 6, 1.02), lerp(25, 23, u), (-.04, .04))
        return {}
    return anim
