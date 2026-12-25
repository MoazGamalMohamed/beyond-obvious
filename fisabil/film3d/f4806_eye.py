"""FILM 48, scene 6: an eye above the night.

Lines: 0 Z this is a satellite... it sees faint light in the night! | 1 B does it see me when I eat the cake at night? | 2 Z it sees a light a thousand million times weaker than the sun! | 3 B then it will see the thief of the electricity! | 4 Z the scientists searched in old pictures... for a night that a sailor had written about! | 5 B and did they find it? say yes! | 6 Z yes! a patch of light in the middle of the sea... it stayed three nights! | 7 B the sailor was honest! clap for him! | 8 Z and the sea that the yacht saw... was wider than whole countries!"""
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
SOURCES = [(0, 0, "PNAS"), (2, 2, "PNAS"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia"), (8, 8, "PNAS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sat)), dict(t0=w(1) - .3, f=live(s_cake)), dict(t0=w(2) - .3, f=live(s_billion)), dict(t0=w(3) - .3, f=live(s_thief)),
            dict(t0=w(4) - .3, f=live(s_line)), dict(t0=w(5) - .3, f=live(s_sayyes)), dict(t0=w(6) - .3, f=live(s_three)), dict(t0=w(7) - .3, f=live(s_clap)),
            dict(t0=w(8) - .3, f=live(s_wide))]


def patch(n=70, m=12, name="pat", k=1.1, par=None):
    """The shining patch as the satellite saw it: a crooked comma of light. Returns (mesh, a, f)."""
    a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
    mt = K.pbr("w_pat%.1f" % k, (.10, .22, .10), .6, emit=(.50, 1., .34), es=k, bump=.2, bscale=6)
    return K.mesh(name, np.zeros((n * m, 3)), OK.grid(n, m), mt, par), a, f


def comma(a, f, t=0., s=1., w=1.):
    """Points of the patch on the plane (x, z)."""
    th = -.5 + 3.3 * a
    R_ = .30 + .42 * a + .03 * np.sin(9 * a + t)
    wd = w * (.05 + .17 * np.sin(PI * np.clip(a, .01, .99)) ** .8 * (1 + .22 * np.sin(14 * a + 1.3 * t)))
    return s * (R_ + wd * f) * np.cos(th) * 1.25, s * (R_ + wd * f) * np.sin(th) * .85


def s_sat(S, T):
    """High above the night side of the Earth: cities glow like crumbs; the satellite sleeps with its lid down, yawns, its great eye opens, and far below, on the black sea, a pale patch answers."""
    P.air("nite48", .95)
    stars(560, 61, y=(30, 60))
    G = K.empty("glb", (.2, 15, -9.6))
    ball(K.pbr("w_glb", (.012, .040, .036), .35, coat=.4, bump=.15, bscale=3), G, (0, 0, 0), (10.4, 10.4, 10.4))
    r = random.Random(12)
    LND = K.pbr("w_lnd", (.060, .065, .026), .9, bump=.6, bscale=4)
    CT = glow("w_cty", (1., .66, .24), 1.6)

    def on(la, lo, h=10.4):
        return (h * math.sin(lo) * math.cos(la), -h * math.cos(lo) * math.cos(la), h * math.sin(la))
    for la, lo, s in ((.95, -.42, .9), (1.12, .38, 1.1), (.72, .30, .6), (.80, -.10, .35)):
        for i in range(11):
            p = on(la + .14 * s * r.gauss(0, .6), lo + .22 * s * r.gauss(0, .6), 10.38)
            ball(LND, G, p, (.62 * s, .62 * s, .30 * s))
        for i in range(26):
            p = on(la + .16 * s * r.gauss(0, .6), lo + .24 * s * r.gauss(0, .6), 10.62)
            ball(CT, G, p, .020 + .025 * r.random())
    o, a, f = patch(par=G)
    x, y = comma(a, f, 0, .115)
    A.put(o, np.stack([10.46 * np.sin(-.12 + x) * np.cos(.98 + y), -10.46 * np.cos(-.12 + x) * np.cos(.98 + y), 10.46 * np.sin(.98 + y)], -1).reshape(-1, 3))
    q = [nd.inputs["Emission Strength"] for nd in o.active_material.node_tree.nodes if nd.type == "BSDF_PRINCIPLED"]
    Ey = Eye()
    keylight(1.2, (0, 2.8, 2.0))

    def anim(t, lt, u):
        G.rotation_euler = (0, 0, .10 * (u - .5))
        op = ease(seg(u, .30, .42))
        yw = math.sin(PI * seg(u, .10, .28))
        for i in q:
            i.default_value = .12 + 1.5 * ease(seg(u, .48, .72))
        Ey.put(t, (.95 - .25 * u, 4.7, 2.15 + .06 * math.sin(1.2 * t)), (.40 * op + .15 * yw, .20 + .10 * math.sin(.9 * t), -.45 + .10 * yw), .95 + .05 * yw, (-.6 * op, -.55 * op + .1), 1 - op)
        dolly(u, (.45, -.75, 2.05), (-.35, -.25, 2.25), (.10, 6, 1.55), (.0, 6, 1.50), lerp(24, 27, u), (-.07, .05))
        return {}
    return anim


def s_cake(S, T):
    """Three o'clock at night in the kitchen: only the cold cupboard is open, Burghi in front of it with cream on his face and half a cake; behind him, large in the window, the eye looks in; he slowly turns, holds the cake out to it."""
    P.air("room48", .42)
    W1 = K.pbr("w_wal", (.16, .15, .070), .85, bump=.15, bscale=6)
    for x, w in ((-2.6, 1.55), (2.75, 1.35)):
        hb(W1, None, (x, 6.2, 1.8), (w, .08, 2.4), bevel=0)
    hb(W1, None, (.17, 6.2, .20), (1.25, .08, .80), bevel=0)
    hb(W1, None, (.17, 6.2, 3.55), (1.25, .08, .80), bevel=0)
    for x in (-1.06, .17, 1.40):
        hb(O.WOOD(1), None, (x, 6.10, 1.88), (.045, .06, .92), bevel=.01)
    for z_ in (.98, 2.78):
        hb(O.WOOD(1), None, (.17, 6.10, z_), (1.28, .06, .045), bevel=.01)
    stars(200, 62)
    hb(O.WOOD(0), None, (0, 5, -.05), (6, 5, .05), bevel=0)
    FR = K.empty("frg", (-1.75, 4.9, 0))
    hb(MUST(), FR, (0, .10, .95), (.55, .45, .95), bevel=.06)
    hb(K.pbr("w_fri", (.80, .72, .46), .5, emit=(1, .86, .52), es=.75), FR, (.08, -.36, 1.0), (.42, .02, .80), bevel=.02)
    for z_ in (.55, .95, 1.35):
        hb(STEEL(), FR, (.08, -.42, z_), (.41, .08, .008), bevel=0)
    for i in range(7):
        ball((S0.TOM(), OLIV(), HONEY(), PETR())[i % 4], FR, (-.22 + .20 * (i % 4), -.46, (.64, 1.04)[i // 4]), (.07, .05, .08))
    DR = K.empty("frd", (-.52, -.38, .95), FR)
    hb(MUST(), DR, (.0, -.50, 0), (.04, .50, .93), bevel=.04)
    li = K.light("AREA", (-1.4, 4.2, 1.2), 62, (1, .84, .52), .8, tgt=(.1, 3.6, 1.0))
    b = insp(bag=False)
    CK = K.empty("cke", (0, 0, 0))
    cyl(IVOR(), CK, (0, 0, 0), .30, .02)
    a = np.linspace(-.3, PI + .8, 40)
    for j, (m_, h) in enumerate(((O.WOOD(1), .08), (CREAM(), .15), (O.WOOD(1), .22), (S0.TOM(), .285))):
        v = [(0, 0, h - .035), (0, 0, h + .035)] + [(.25 * math.cos(q), .25 * math.sin(q), h + s_ * .035) for q in a for s_ in (-1, 1)]
        fc = [(2 + 2 * i, 4 + 2 * i, 5 + 2 * i, 3 + 2 * i) for i in range(39)] + [(0, 4 + 2 * i, 2 + 2 * i) for i in range(39)] + [(1, 3 + 2 * i, 5 + 2 * i) for i in range(39)] + [(0, 2, 3, 1), (0, 1, 81, 80)]
        K.mesh("cks", v, fc, m_, CK)
    for i in range(5):
        ball(HONEY(), CK, (.16 * math.cos(.2 + .6 * i), .16 * math.sin(.2 + .6 * i), .34), .03)
    H_ = bpy.data.objects["b_head"]
    CR_ = [ball(CREAM(), H_, p, s) for p, s in (((.10, -.255, -.10), (.05, .02, .03)), ((-.12, -.24, -.06), (.035, .02, .025)), ((.02, -.27, -.03), (.03, .02, .02)))]
    Ey = Eye()
    K.light("AREA", (.2, 7.5, 3.2), 60, (.75, 1., .5), 1.5, tgt=(.2, 5, 1.6))
    keylight(.55, (0, 2.8, 1.3))
    assert li and CR_

    def anim(t, lt, u):
        fz = seg(u, .38, .42)
        tr = ease(seg(u, .54, .72))
        ch = math.sin(13 * t) * (1 - fz)
        DR.rotation_euler = (0, 0, .30 + .03 * math.sin(t))
        rot = lerp(lerp(-.35, .0, fz), .30, tr)
        bu(T, t, lt, b, -.30, 3.75, rot, look=(lerp(lerp(-.4, 0, fz), .9, tr), lerp(-.6, .6, tr)), wide=lerp(.7, 1.8, fz), brow=lerp(.2, 1.3, fz), tilt=.03 * ch, nod=.05 + .03 * ch, arms=(1.9 + .05 * ch, lerp(2.05 + .15 * ch, 2.45, tr)), blink=9 if u > .35 else lt - 1)
        CK.location = Vector((.05, 3.22, 1.02 + .04 * ch)).lerp(Vector((.55, 3.45, 1.22)), tr)
        CK.rotation_euler = (.25, 0, .6)
        e = ease(seg(u, .18, .40))
        Ey.put(t, (.25, 7.0, lerp(4.4, 1.98, e) + .03 * math.sin(2 * t)), (0, .03 * math.sin(t), 0), 1.85, (lerp(0, -.35, e), lerp(-.5, -.25, e)), .25 * (1 - e) + .8 * (.88 < u < .92))
        dolly(u, (.45, -.65, 1.45), (-.10, -.10, 1.40), (-.10, 4.6, 1.12), (.05, 4.8, 1.32), lerp(25, 28, u), (.05, -.04))
        return {}
    return anim


def s_billion(S, T):
    """Ziad with the sun as big as a hut on a rope: it dazzles; he pulls a tea cosy of thick wool over it: one more, one more, night; on his palm one grain of light: the eye bends down and sees it at once."""
    P.air("nite48", .75)
    stars(420, 63)
    hb(OLIV(), None, (0, 8, -.06), (12, 8, .05), bevel=0)
    SM = K.pbr("w_sun", (1., .60, .10), .7, emit=(1., .60, .14), es=1.1, bump=.5, bscale=4)
    SU = K.empty("sun", (1.35, 6.0, 1.25))
    ball(SM, SU, (0, 0, 0), 1.05)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cone", "sun", SM, SU, loc=(1.28 * math.cos(a), 0, 1.28 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.15, radius2=.02, depth=.34, vertices=20)
    si = SM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    CO_ = []
    for i, m_ in enumerate((S0.TOM(), PETR(), OLIV())):
        E = K.empty("csy", (1.35, 6.0, 9))
        s = 1.52 + .10 * i
        V.lathe("csy", [(s, -1.35), (s * 1.02, -.5), (s * .93, .3), (s * .66, .95), (s * .25, 1.35), (0, 1.42)], m_, E, n=80)
        for h in (-1.1, -.75, -.4):
            ring(MUST() if i != 0 else IVOR(), E, (0, 0, h), s * 1.02, .04, (0, 0, 0))
        ball(MUST(), E, (0, 0, 1.52), .20)
        CO_.append(E)
    sl = K.light("POINT", (1.0, 4.4, 1.6), 300, (1, .74, .34), .5)
    z = Y0.ziad((-.85, 3.7, 0))
    GR_ = ball(LUM(2.0), None, (0, 0, -9), .022)
    gl = K.light("POINT", (0, 0, -9), 0, (.7, 1., .45), .05)
    Ey = Eye()
    keylight(.70, (0, 2.8, 1.3))

    def anim(t, lt, u):
        cv = [seg(u, .12 + .12 * i, .22 + .12 * i) for i in range(3)]
        SU.rotation_euler = (0, .25 * t, 0)
        dim = 1 - .55 * cv[0] - .35 * cv[1] - .10 * cv[2]
        si.default_value = 1.1 * (1 - .9 * cv[2])
        sl.data.energy = 300 * dim
        for i, E in enumerate(CO_):
            k = ease(cv[i])
            E.location.z = lerp(7.5, 1.25 + .06 * i, k) + .12 * math.sin(PI * seg(cv[i], .8, 1))
            E.rotation_euler = (0, .03 * math.sin(2.4 * t + i), 0)
            E.scale = (1, 1, 1 - .06 * math.sin(PI * seg(u, .22 + .12 * i, .27 + .12 * i)))
        g = ease(seg(u, .48, .60))
        pull = max(math.sin(PI * c) for c in cv)
        L_ = (lerp(.44, .36, g), lerp(-.22, -.40, g), lerp(1.42 - .35 * pull, 1.14, g))
        zi(T, t, z, (*L_, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.75, .40, g), pitch=lerp(-.05, .20, g), brows=.8, blink=lt - 4.)
        p = Vector(z.location) + Vector((L_[0] + .03, L_[1] - .08, L_[2] + .13 + .02 * math.sin(3 * t)))
        GR_.location = p if g > .1 else (0, 0, -9)
        GR_.scale = (.022 * g + .0001,) * 3
        gl.location, gl.data.energy = p + Vector((0, -.05, .05)), 2.2 * g
        e = ease(seg(u, .60, .76))
        Ey.put(t, (lerp(2.8, .72, e), lerp(5.5, 3.9, e), lerp(4.2, 2.02, e) + .03 * math.sin(2 * t)), (.35 * e, .10 * math.sin(t), -.45 * e), .72, (-.55 * e, -.60 * e), .15)
        dolly(u, (-.45, -.95, 1.35), (-.05, .10, 1.50), (.30, 4.8, 1.30), (-.15, 4.0, 1.32), lerp(22, 27, u), (.05, -.05))
        return {}
    return anim


def s_thief(S, T):
    """Burghi on patrol: he rides the satellite like a horse over sleeping roofs and turns its eye like a search light: a cat, a man who looks for his slippers, a tomato; the light falls on Burghi's own house: every window is lit."""
    P.air("nite48", 1.0)
    stars(420, 64)
    r = random.Random(7)
    for i in range(26):
        x, y = -6.4 + 1.15 * (i % 12) + r.uniform(-.1, .1), 5.6 + 1.9 * (i // 12)
        h = .75 + .55 * r.random()
        hb((K.pbr("w_h0", (.24, .15, .060), .85, bump=.2, bscale=8), K.pbr("w_h1", (.13, .16, .080), .85, bump=.2, bscale=8), K.pbr("w_h2", (.28, .20, .085), .85, bump=.2, bscale=8))[i % 3], None, (x, y, h / 2 - .4), (.50, .5, h / 2 + .4), bevel=.02)
        o = K.prim("cone", "rof", (S0.TOM(), PETR(), LEATHER())[i % 3], None, loc=(x, y, h + .24), rot=(0, 0, PI / 4), radius1=.82, radius2=.05, depth=.50, vertices=4)
        assert o
        for q in (-1, 1):
            lit = i == 4
            hb(glow("w_wlt", (1, .70, .26), 1.5) if lit else INK(), None, (x + q * .22, y - .505, h * .55), (.09, .008, .12), bevel=0)
    CT = K.empty("cat", (-2.0, 5.1, .95))
    ball(LEATHER(), CT, (0, 0, .10), (.13, .09, .10))
    ball(LEATHER(), CT, (.13, -.03, .24), .075)
    for q in (-1, 1):
        K.prim("cone", "cat", LEATHER(), CT, loc=(.13 + q * .045, -.03, .32), radius1=.03, radius2=.004, depth=.06, vertices=12)
        ball(LUM(1.2), CT, (.13 + q * .03, -.10, .25), .013)
    K.tube("cat", [(-.12, 0, .10), (-.24, 0, .16), (-.26, 0, .34)], .022, LEATHER(), CT)
    b = insp()
    Ey = Eye()
    BM = K.empty("bem", (0, 0, 0))
    V.lathe("bem", [(.06, 0), (.95, 3.4)], K.pbr("w_bem", (.70, 1., .45), 1., emit=(.70, 1., .45), es=.10, alpha=.09), BM, n=60)
    sl = K.light("SPOT", (0, 0, 0), 260, (.80, 1., .55), .1, tgt=(0, 1, 0))
    keylight(.90, (0, 2.8, 2.0))

    def anim(t, lt, u):
        x = lerp(-1.0, .55, ease(u))
        zz = 2.15 + .10 * math.sin(2.2 * t)
        k = 3 * u
        tg = [Vector((-2.0, 5.0, 1.0)), Vector((.3, 5.4, .6)), Vector((-1.75, 5.1, .7)), Vector((-1.75, 5.1, .7))]
        i = int(min(2.99, k))
        g = tg[i].lerp(tg[i + 1], ease(min(1, max(0, (k - i - .55) / .45))))
        o = Vector((x, 4.15, zz))
        d = (g - o).normalized()
        Ey.put(t, tuple(o), (.55, .10 * math.sin(2 * t), .35 * d.x), .62, (.8 * d.x, -.7), .1)
        BM.location, BM.rotation_mode = o + d * .25, "QUATERNION"
        BM.rotation_quaternion = d.to_track_quat("Z", "Y")
        sl.location, sl.rotation_mode = o + d * .30, "QUATERNION"
        sl.rotation_quaternion = d.to_track_quat("-Z", "Y")
        lst = seg(u, .80, .86)
        bu(T, t, lt, b, x, 4.12, .25, z=zz + .06, look=(.7 * d.x, -.8 + .9 * lst), wide=1.1 + .6 * lst, brow=lerp(-.5, 1.3, lst), tilt=.10 * math.sin(2.2 * t), nod=.10 * (1 - lst), arms=(lerp(2.4 + .1 * math.sin(6 * t), 2.6, lst), lerp(1.8, 2.6, lst)), blink=lt - 1.8)
        CT.rotation_euler = (0, 0, .1 * math.sin(3 * t))
        dolly(u, (-.75, -1.45, 2.25), (.25, -1.15, 1.85), (-.45, 5, 1.75), (-.15, 5, 1.70), 23, (-.06, .06))
        return {}
    return anim


def s_line(S, T):
    """A darkroom with red lamps: hundreds of night pictures on washing lines; two researchers on ladders on wheels roll along them past each other with magnifying glasses; Ziad carries the old log book and compares: this one? no; this one?"""
    P.air("room48", .55)
    room(3)
    hb(O.WOOD(0), None, (0, 7, -.05), (9, 7, .05), bevel=0)
    r = random.Random(4)
    PH = []
    for j, (y, z_) in enumerate(((6.6, 2.75), (5.7, 2.35), (7.6, 1.95), (6.6, 1.45))):
        K.tube("lin", [(-5 + 10 * q, y, z_ + .22 - .22 * math.sin(PI * q)) for q in np.linspace(0, 1, 24)], .008, IVOR(), None)
        for i in range(15):
            q = (i + .6) / 16
            E = K.empty("pho", (-5 + 10 * q, y - .01, z_ + .22 - .22 * math.sin(PI * q)))
            hb(IVOR(), E, (0, 0, -.19), (.17, .004, .17), bevel=0)
            hb(K.pbr("w_ph%d" % (i % 3), ((.022, .048, .040), (.040, .055, .030), (.030, .036, .024))[i % 3], .3, coat=.5), E, (0, -.008, -.175), (.145, .002, .130), bevel=0)
            for _ in range(5):
                ball(CREAM(), E, (r.uniform(-.12, .12), -.012, -.175 + r.uniform(-.1, .1)), .006)
            hb(S0.TOM(), E, (0, -.01, .0), (.012, .012, .035), bevel=.003)
            PH.append((E, r.random() * 6))
    RD = glow("w_red", (1., .22, .07), 1.8)
    for x in (-2.6, 2.8):
        ball(RD, None, (x, 5.0, 3.05), .11)
        K.light("POINT", (x, 4.8, 2.9), 60, (1., .42, .18), .12)
    F_ = []
    for i, (kd, x) in enumerate((("expert1", -1.9), ("lady", 1.9))):
        E = K.empty("ldr", (x, 5.0, 0))
        for q in (-1, 1):
            cyl(O.WOOD(1), E, (q * .24, .12, .85), .025, 1.7)
            ball(INK(), E, (q * .24, .12, .03), .06)
        for h in range(6):
            cyl(O.WOOD(1), E, (0, .12, .25 + .24 * h), .020, .48, (0, PI / 2, 0))
        f = Z.folk(kd, (0, 0, 0), 0., .9)
        f.R.parent = E
        M_ = K.empty("mgl", (0, 0, 0), E)
        ring(BRAS(), M_, (0, 0, 0), .11, .013, (PI / 2, 0, 0))
        cyl(O.WOOD(0), M_, (0, 0, -.19), .016, .17)
        F_.append((E, f, M_, x))
    z = Y0.ziad()
    BK = K.empty("bok", (0, 0, 0))
    hb(LEATHER(), BK, (0, 0, 0), (.26, .17, .015), bevel=.008)
    hb(IVOR(), BK, (0, 0, .02), (.245, .16, .012), bevel=.004)
    for i in range(6):
        for q in (-1, 1):
            hb(INK(), BK, (q * .125, -.11 + .045 * i, .033), (.09 - .02 * (i % 2), .005, .001), bevel=0)
    keylight(.85, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for E, p in PH:
            E.rotation_euler = (.06 * math.sin(1.6 * t + p), .05 * math.sin(1.3 * t + p), 0)
        for i, (E, f, M_, x0) in enumerate(F_):
            s_ = -1 if i else 1
            E.location.x = x0 + s_ * 2.6 * ease(seg(u, .05, .95))
            E.location.y = 5.0 + .75 * i
            up = 1.0 + .06 * math.sin(5 * t + i)
            f.pose(t, look=(s_ * .5, .3), wide=1.3, brow=.7, tilt=.06 * math.sin(2 * t + i), nod=-.04, blink=lt - 1.2 - i, a=(.22, -.40, 1.32 * up), b=(-.24, -.26, .90))
            M_.location = (.22, -.46, 1.50 * up)
        no = abs(math.sin(PI * 2.5 * u))
        z.location = (lerp(-.55, .25, u), 3.65, 0)
        zi(T, t, z, (.16, -.42, 1.02, .1, .2), (-.18, -.42, 1.0, -.1, .2), 1, yaw=.45 * math.sin(2.2 * t), pitch=lerp(.25, -.18, no), brows=.6 + .4 * no, blink=lt - 2.7)
        BK.location, BK.rotation_euler = Vector(z.location) + Vector((.0, -.48, 1.07)), (.55, 0, 0)
        dolly(u, (.75, -.65, 1.55), (-.55, -.45, 1.45), (.10, 5, 1.50), (.0, 5, 1.50), 24, (.05, -.05))
        return {}
    return anim


def s_sayyes(S, T):
    """Burghi cannot stand the suspense: he sits on a drum, bites his claw, the drum roll makes him jump higher and higher; he unrolls a sign that shows only a question mark, bounces against the ceiling of the shot and hangs from the lamp."""
    P.air("room48", .95)
    hb(O.WOOD(0), None, (0, 7, -.05), (9, 7, .05), bevel=0)
    for i in range(15):
        ball((S0.TOM(), OLIV())[i % 2], None, (-4.9 + .70 * i, 7.2, 2.2), (.36, .20, 2.6))
    DM = K.empty("drm", (.05, 4.0, 0))
    cyl(S0.TOM(), DM, (0, 0, .25), .52, .46)
    for h in (.04, .47):
        ring(BRAS(), DM, (0, 0, h), .525, .025, (0, 0, 0))
    SK = cyl(CREAM(), DM, (0, 0, .485), .50, .02)
    for i in range(12):
        a = PI * i / 6
        K.tube("drm", [(.53 * math.cos(a), .53 * math.sin(a), .46), (.53 * math.cos(a + .26), .53 * math.sin(a + .26), .05)], .010, MUST(), DM)
    LA = K.empty("lap", (.05, 4.0, 3.05))
    K.prim("cone", "lap", PETR(), LA, loc=(0, 0, .10), radius1=.42, radius2=.07, depth=.26, vertices=50)
    ball(glow("w_bl", (1, .70, .28), 1.6), LA, (0, 0, -.02), .09)
    cyl(INK(), LA, (0, 0, 1.2), .012, 2.0)
    ll = K.light("POINT", (.05, 3.8, 2.8), 60, (1, .76, .42), .15)
    b = insp()
    SX = []
    for q in (-1, 1):
        E = K.empty("dst", (q * .50, 3.5, .58))
        K.tube("dst", [(0, 0, 0), (q * .42, -.10, .14)], .016, O.WOOD(1), E)
        ball(MUST(), E, (0, 0, 0), .045)
        SX.append((E, q))
    keylight(1.05, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        n = 6
        c = u * n
        i = int(c)
        f = c - i
        amp = .12 + .10 * i
        hang = seg(u, .80, .84)
        h = .50 + 4 * amp * f * (1 - f)
        if hang > 0:
            h = lerp(.55, 1.42, ease(hang))
        sq = max(0, 1 - f / .15) if hang == 0 else 0
        SK.location.z = .485 - .05 * sq
        sw = .30 * math.sin(4.2 * t) * hang
        LA.rotation_euler = (0, sw * .5, 0)
        bu(T, t, lt, b, .05 + .55 * sw, 4.0, .12 * math.sin(3 * t), z=h - .04 * sq, look=(.3 * math.sin(9 * t), .7), wide=1.5 + .3 * math.sin(7 * t), brow=1.2, tilt=.06 * math.sin(11 * t) + .5 * sw, nod=.04, arms=(lerp(2.45 + .10 * math.sin(19 * t), 2.95, hang), lerp(2.45 - .10 * math.sin(19 * t), 2.95, hang)), blink=9)
        for E, q in SX:
            E.location.z = .56 + .10 * abs(math.sin(24 * t + (0 if q > 0 else PI / 2)))
        dolly(u, (-.55, -.45, 1.05), (.35, -.65, 1.55), (.05, 4, 1.05), (.05, 4, 1.65), 24, (-.06, .06))
        return {}
    return anim


def s_three(S, T):
    """Three trays with developing water: Ziad lifts three plates out one after another; in each one the same comma of light on a black sea, each time turned a bit further; over each plate a sickle of a paper moon goes round: one night, two nights, three."""
    P.air("room48", .60)
    room(4)
    hb(O.WOOD(0), None, (.25, 4.35, .60), (2.5, .60, .05), bevel=.02)
    hb(LEATHER(), None, (.25, 4.40, .28), (2.4, .50, .27), bevel=.02)
    PL = []
    for i in range(3):
        x = -.45 + .98 * i
        hb(PETR(), None, (x, 4.25, .68), (.42, .30, .035), bevel=.02)
        hb(K.pbr("w_dev", (.10, .12, .055), .05, coat=1.), None, (x, 4.25, .718), (.39, .27, .004), bevel=0)
        E = K.empty("plt", (x, 4.2, 0))
        hb(IVOR(), E, (0, 0, 0), (.42, .010, .42), bevel=.004)
        hb(K.pbr("w_plk", (.010, .026, .022), .25, coat=.6), E, (0, -.012, .0), (.38, .004, .38), bevel=0)
        o, a, f = patch(name="pt%d" % i, k=1.2, par=E)
        q = comma(a, f, 2.2 * i, .37, .9 - .12 * i)
        g = .32 * i
        A.put(o, np.stack([q[0] * math.cos(g) - q[1] * math.sin(g) + .02, np.full_like(q[0], -.022), q[0] * math.sin(g) + q[1] * math.cos(g) - .06], -1).reshape(-1, 3))
        M_ = K.empty("mon", (0, 0, 0))
        th = np.linspace(-1.25, 1.25, 20)
        v = [(.13 * math.cos(w), 0, .13 * math.sin(w)) for w in th] + [(.13 * math.cos(w) * .45 - .0, 0, .13 * math.sin(w)) for w in th]
        K.mesh("mon", v, [(j, j + 1, 21 + j, 20 + j) for j in range(19)], glow("w_mon", (1, .82, .46), .9), M_).modifiers.new("s", "SOLIDIFY").thickness = .02
        PL.append((E, x, M_))
    DR = [ball(GLASS(.3), None, (0, 0, -9), .018) for _ in range(12)]
    RD = glow("w_red", (1., .22, .07), 1.8)
    ball(RD, None, (-2.2, 5.6, 2.7), .11)
    K.light("POINT", (-1.9, 5.0, 2.6), 70, (1., .42, .18), .12)
    pl = K.light("AREA", (.5, 3.0, 1.3), 0, (.75, 1., .5), 1.2, tgt=(-.8, 3.9, 1.3))
    z = Y0.ziad((-1.30, 3.90, 0))
    keylight(.95, (0, 2.8, 1.5))

    def anim(t, lt, u):
        ks = [ease(seg(u, .10 + .22 * i, .26 + .22 * i)) for i in range(3)]
        for i, (E, x, M_) in enumerate(PL):
            k = ks[i]
            E.location = (x, 4.2, lerp(.30, 1.32, k) + .01 * math.sin(2 * t + i))
            E.rotation_euler = (.05 + .03 * math.sin(1.7 * t + i), .03 * math.sin(1.3 * t + i), 0)
            a = lerp(-2.4, 0, k)
            M_.location = (x + .55 * math.sin(a), 4.25, lerp(.9, 2.06, k))
            M_.scale = (max(.001, k),) * 3
            M_.rotation_euler = (0, a - .4, 0)
        pl.data.energy = 9 * sum(ks)
        for j, o in enumerate(DR):
            i = j % 3
            e = (1.2 * t + j / 5) % 1
            on = 0 < u - (.10 + .22 * i) < .34
            o.location = (PL[i][1] - .3 + .15 * (j // 3), 4.18, PL[i][0].location.z - .42 - .7 * e * e) if on and PL[i][0].location.z - .42 - .7 * e * e > .72 else (0, 0, -9)
        n = sum(ks)
        zi(T, t, z, (.50, -.02 - .1 * math.sin(PI * (n % 1)), .98 + .42 * (n % 1 if n < 3 else 1), .1, .3), (-.24, -.30, 1.0, -.1, .4), 1, yaw=.62 + .10 * n, pitch=.05, brows=.7 + .15 * n, blink=lt - 2.9)
        dolly(u, (-.65, -.35, 1.45), (.45, -.40, 1.40), (-.20, 4.2, 1.18), (.12, 4.2, 1.30), 25, (.05, -.05))
        return {}
    return anim


def s_clap(S, T):
    """A theatre of the sea: the old sailor stands on a barrel in the follow spot, embarrassed, his cap in his hands; Burghi claps with six hands (a clapping machine he turns with a crank), flowers and biscuits rain; the sailor bows, the barrel gives way."""
    P.air("room48", .85)
    hb(O.WOOD(1), None, (0, 6, -.05), (7, 4, .05), bevel=0)
    for i in range(17):
        x = -4.6 + .58 * i
        ball(S0.TOM(), None, (x, 6.9, 2.0), (.31, .18, 2.8))
    SP = spot(None, (.70, 5.0, .0), .80, .035)
    sl = K.light("SPOT", (1.4, 1.5, 4.6), 150, (1, .82, .50), .15, tgt=(.70, 5.0, 1.0))
    BA = K.empty("brl", (.70, 5.0, 0))
    V.lathe("brl", [(0, 0), (.30, 0), (.38, .30), (.30, .60), (0, .60)], O.WOOD(0), BA, n=60)
    for h in (.10, .50):
        ring(BRAS(), BA, (0, 0, h), .335, .016, (0, 0, 0))
    f_ = Z.folk("sailor", (.70, 5.0, .60))
    b = insp()
    MC = K.empty("clm", (.02, 3.55, .0))
    cyl(O.WOOD(0), MC, (0, 0, .35), .035, .70)
    HN = []
    for i in range(3):
        for q in (-1, 1):
            E = K.empty("hnd", (0, 0, .62 + .20 * i), MC)
            hb((MUST(), S0.TOM(), OLIV())[i], E, (0, 0, 0), (.022, .055, .065), bevel=.015)
            for j in range(3):
                hb((MUST(), S0.TOM(), OLIV())[i], E, (0, -.035 + .035 * j, .09), (.018, .013, .045), bevel=.01)
            HN.append((E, q, i))
    r = random.Random(6)
    RN = []
    for i in range(34):
        E = K.empty("rin", (0, 0, -9))
        if i % 3:
            for j in range(5):
                ball((S0.TOM(), MUST())[i % 2], E, (.045 * math.cos(1.257 * j), 0, .045 * math.sin(1.257 * j)), (.030, .012, .030))
            ball(LEATHER(), E, (0, -.01, 0), .022)
        else:
            cyl(HONEY(), E, (0, 0, 0), .055, .02, (PI / 2, 0, 0))
        RN.append((E, r.random(), r.random(), r.random()))
    keylight(1.0, (0, 2.8, 1.3))
    assert sl and SP

    def anim(t, lt, u):
        fl = seg(u, .80, .88)
        bw = math.sin(PI * seg(u, .42, .72))
        f_.R.location = (.70 + .02 * math.sin(3 * t), 5.0, lerp(.60, .12, fl ** 2))
        f_.pose(t, look=(-.2, -.3), wide=lerp(1.0, 1.7, fl), brow=lerp(.8, 1.3, fl), tilt=.08 * math.sin(2 * t), nod=.05 + .35 * bw, blink=lt - 1.3, a=(.12, -.34, .96 - .10 * bw), b=(-.12, -.34, .96 - .10 * bw))
        BA.scale = (1 + .25 * fl, 1 + .25 * fl, 1 - .55 * fl)
        for E, q, i in HN:
            d = abs(math.sin(11 * t + .9 * i))
            E.location.x = q * (.025 + .16 * d)
            E.rotation_euler = (0, q * .55 * d, 0)
        bu(T, t, lt, b, -.70, 3.85, .55, look=(.8, .2), wide=1.1, brow=1.0, tilt=.10 * math.sin(7 * t), arms=(2.0 + .2 * math.sin(11 * t), 2.0 + .10 * math.sin(11 * t)), blink=lt - 1.9)
        for E, p, q, h in RN:
            e = ((.32 + .1 * h) * t + p) % 1
            E.location = (.70 + 2.2 * (q - .5), 4.5 + .7 * h, 3.6 - 3.6 * e)
            E.rotation_euler = (4 * t + 6 * p, 3 * t, 0)
        dolly(u, (-.55, -.65, 1.05), (.35, -.55, 1.45), (.05, 4.6, 1.12), (.12, 4.6, 1.15), 24, (.05, -.05))
        return {}
    return anim


def s_wide(S, T):
    """A map as a carpet: Ziad drops the yacht on it like a toy; from it the light runs out, over one country of felt, over the next, over the third; they do not fill it; the carpet's edge comes and the light runs on over the floor and up the wall."""
    P.air("room48", .95)
    hb(O.WOOD(0), None, (0, 7, -.06), (9, 7, .05), bevel=0)
    hb(OLIV(), None, (0, 8.4, 2), (9, .06, 2.2), bevel=0)
    hb(PETR(), None, (.15, 5.0, .0), (2.7, 1.7, .018), bevel=.01)
    r = random.Random(9)
    for i in range(27):
        for q in (-1, 1):
            K.tube("frn", [(.15 + q * 2.7, 3.36 + .127 * i, .01), (.15 + q * 2.86, 3.36 + .127 * i + .02 * r.random(), .0)], .010, MUST(), None)
    CN = []
    for i, (x, y, s) in enumerate(((-1.35, 5.65, .62), (.55, 5.95, .52), (1.85, 5.35, .60), (1.35, 4.25, .42), (-.95, 4.2, .34))):
        n = 40
        v = [(0, 0, 0)] + [(s * (1 + .16 * math.sin(3 * a + i) + .10 * math.sin(7 * a + 2 * i)) * math.cos(a) * 1.15, s * (1 + .16 * math.sin(3 * a + i) + .10 * math.sin(7 * a + 2 * i)) * math.sin(a) * .8, 0) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
        o = K.mesh("cnt", v, [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)], (MUST(), S0.TOM(), HONEY(), LEATHER(), OLIV())[i], None)
        o.location = (x, y, .035)
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
        CN.append(o)
    LI = K.mesh("spr", np.zeros((90 * 30, 3)), OK.grid(90, 30), K.pbr("w_spr", (.08, .22, .10), .35, emit=(.46, .98, .32), es=.62, coat=.4), None)
    a, f = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 30))
    Y_ = Yacht()
    z = Y0.ziad((-1.05, 3.55, 0))
    ll = K.light("AREA", (.4, 3.4, .2), 0, (.75, 1., .50), 3.0, tgt=(-.4, 4.2, 1.5))
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dr = seg(u, .06, .18)
        k = ease(seg(u, .18, .95))
        R_ = .05 + 4.3 * k
        w = 1 + .10 * np.sin(5 * a + 1.2 * t) + .06 * np.sin(11 * a - 1.7 * t)
        x, y = .25 + 1.15 * R_ * f * w * np.cos(a), 4.75 + .95 * R_ * f * w * np.sin(a)
        hz = .040 + .035 * k + .012 * np.sin(9 * f * R_ - 5 * t) - .035 * f ** 6
        ov = np.maximum(0, y - 8.3)
        A.put(LI, np.stack([x, np.minimum(y, 8.3), hz + ov], -1).reshape(-1, 3))
        for i, o in enumerate(CN):
            o.location.z = .035 + (.085 + .025 * math.sin(1.7 * t + i)) * min(1, max(0, 1.6 * (R_ - math.hypot((o.location.x - .25) / 1.15, (o.location.y - 4.75) / .95) + .4)))
            o.rotation_euler = (.03 * math.sin(1.3 * t + i) * k, .03 * math.sin(1.1 * t + i) * k, 0)
        Y_.put(t, (.25, 4.75, lerp(1.35, .09, dr ** 2) + .03 * math.sin(2 * t) * k), .35 + .3 * u, .42, look=k)
        ll.data.energy = 60 * k
        zi(T, t, z, (lerp(.52, .44, dr), lerp(-.05, -.24, dr), lerp(1.32, 1.10, dr), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.55, .35, k), pitch=lerp(.22, .02, k), brows=.7 + .5 * k, blink=lt - 3.1)
        dolly(u, (.05, -.35, 1.85), (.35, -1.45, 2.75), (-.10, 4.6, .85), (.05, 5.2, .80), 24, (-.05, .04))
        return {}
    return anim
