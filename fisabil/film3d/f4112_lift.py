"""FILM 41, scene 12: the lift of the deep.

Lines: 0 B five thousand?! without breakfast?! | 1 Z and without a map! and every morning... she goes down into the dark! | 2 B why does she go down? did she forget something? | 3 Z to hide from the large mouths! and at night she rises! | 4 B a lift! first floor! thousandth floor! cold! cold! | 5 Z every day... hundreds of metres down, and hundreds up! | 6 B I am tired, Ziad! and I am riding on her back! | 7 Z and she has not said a word! | 8 B of course not! she is a fish!"""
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
    import marac as L
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import eel as S0
    from eel import TOM, Eel, Leaf, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Science Advances"), (5, 5, "Science Advances")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_breakfast)), dict(t0=w(1) - .3, f=live(s_dive)), dict(t0=w(2) - .3, f=live(s_drawers)), dict(t0=w(3) - .3, f=live(s_mouths)),
            dict(t0=w(4) - .3, f=live(s_lift)), dict(t0=w(5) - .3, f=live(s_zigzag)), dict(t0=w(6) - .3, f=live(s_tired)), dict(t0=w(7) - .3, f=live(s_silent)),
            dict(t0=w(8) - .3, f=live(s_fish))]


def _lady(r=.16, **k):
    e = Eel(r=r, **k)
    e.silver(1.)
    e.big = 1.7
    return e


def _path(t, at=(0, 3.4, 1.0), L=3.6, amp=.16, up=.42, f=4., slope=0.):
    """Swims to the right, the neck raised; index 0 = head."""
    s = np.linspace(0, 1, 90)
    k = np.clip(1 - s / .16, 0, 1) ** 1.5
    x = L * (.5 - s)
    return np.stack([at[0] + x, at[1] + amp * np.sin(8 * s - f * t) * (.25 + s), at[2] + .5 * amp * np.sin(6 * s - .8 * f * t) * (.2 + s) + up * k + slope * x], 1)


def s_breakfast(S, T):
    """She swims under the bright roof of the sea; on her back a table is laid for two with cloth, eggs and teapot, everything floats up from it; Burghi with a napkin grabs after his toast."""
    S0.under(1.35, tgt=(0, 3.4, 1.2))
    RY = [ball(K.beam_mat("e_ry%d" % i, (1, .84, .42), .25), None, (-3 + 1.9 * i, 7.5, 2.4), (.34, .05, 5.2), (0, .34, 0)) for i in range(4)]
    MT = S0.Motes(130)
    keylight(1., (0, 3.2, 1.2))
    e = _lady()
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.72,) * 3
    TB = K.empty("tbl", (0, 0, 0))
    hb(S0.CREAM(), TB, (0, 0, .42), (.42, .26, .015), bevel=.008)
    for s in (-1, 1):
        hb(S0.CREAM(), TB, (0, s * .262, .32), (.42, .008, .10), bevel=.004)
        for x in (-.34, .34):
            cyl(S0.WALN(1), TB, (x, s * .20, .2), .020, .42)
    TP = K.empty("tpt", (0, 0, 0))
    ball(TOM(), TP, (0, 0, .09), (.12, .12, .10))
    ball(TOM(), TP, (0, 0, .20), .025)
    K.tube("tps", [(.10, 0, .07), (.18, 0, .10), (.23, 0, .19)], .024, TOM(), TP, [1.2, 1, .7])
    ring(TOM(), TP, (-.135, 0, .10), .055, .014, (PI / 2, 0, 0))
    FL = []
    for i in range(9):
        E = K.empty("flt", (0, 0, 0))
        if i % 3 == 0:
            V.lathe("egc", [(0, 0), (.035, 0), (.012, .03), (.038, .06), (.034, .06), (0, .03)], U.SAFF(), E, n=30)
            ball(S0.CREAM(), E, (0, 0, .085), (.034, .034, .045))
        elif i % 3 == 1:
            hb(mat("e_brd1", (.62, .38, .13), .9, bump=.6, bscale=25), E, (0, 0, 0), (.075, .015, .075), bevel=.02)
        else:
            V.lathe("cup", [(0, 0), (.045, 0), (.06, .08), (.053, .08), (.04, .015), (0, .015)], S0.CREAM(), E, n=30)
        FL.append(E)
    NP = K.mesh("npk", [(0, -.268, .60), (-.15, -.262, .74), (.15, -.262, .74), (0, -.262, .74)], [(0, 2, 3), (0, 3, 1)], S0.CREAM(), b, smooth=False)       # noqa: F841

    def anim(t, lt, u):
        for i, r_ in enumerate(RY):
            r_.location.x = -3 + 1.9 * i + .25 * math.sin(.5 * t + i)
        MT.set(t, .16)
        P_ = _path(t, (.10, 3.3, .72 + .05 * math.sin(1.3 * t)), 3.9, .13, .50)
        e.put(P_, t, look=(.2, .4), wide=.4, yaw=.45, blink=lt - .9, brow=.8)
        i = 33
        p = P_[i]
        rl = .05 * math.sin(1.6 * t)
        TB.location, TB.rotation_euler = (float(p[0]) - .02, float(p[1]), float(p[2]) + .10), (rl, 0, 0)
        TP.location = (TB.location.x + .02, TB.location.y, TB.location.z + .45 + .55 * ease(seg(u, .2, .9)))
        TP.rotation_euler = (0, .3 * math.sin(1.4 * t), .4 * t)
        for j, E in enumerate(FL):
            q = max(0, lt - .10 * j)
            E.location = (TB.location.x + (-.32 + .08 * j) * (1 + .35 * q), TB.location.y + .12 * math.sin(3 * j) - .1 * q, TB.location.z + .45 + .28 * q * (.7 + .15 * (j % 4)) + .03 * math.sin(3 * t + j))
            E.rotation_euler = (.8 * q * math.sin(j), .7 * q, .5 * q * j * .3)
        r = P_[49]
        bu(T, t, lt, b, float(r[0]) - .10, float(r[1]) + .02, .60, z=float(r[2]) + .10, look=(.6, .6), wide=1.2, brow=1.1, tilt=.10 * math.sin(3 * t), arms=(1.35 + .2 * math.sin(8 * t), 1.6 + .15 * math.sin(9 * t)), blink=lt - 1.2)
        z.location = (1.95, 3.9, .15 + .07 * math.sin(1.4 * t))
        zi(T, t, z, (.44, -.30, 1.24, .3, .3), (-.42, -.32, 1.16, -.3, .3), 1, yaw=-.45, brows=.7, tilt=.08 * math.sin(1.2 * t), blink=lt - 1.0)
        dolly(u, (-.65, -.75, 1.05), (.45, -.60, 1.45), (.0, 3.2, 1.12), (.05, 3.2, 1.30), 21, (-.06, .06))
        return {}
    return anim


def s_dive(S, T):
    """Morning: above, the sun climbs through the water like an egg yolk; at that moment she turns her nose down; light becomes green, green becomes ink; a paper map flies out of Ziad's hands, blank."""
    P.air("sea41", .45, (0, 4, 0))
    n = 40
    g = K.pbr("e_dpg", (.03, .2, .13), 1.)
    nt = g.node_tree
    B_ = nt.nodes["Principled BSDF"]
    vc = nt.nodes.new("ShaderNodeVertexColor")
    vc.layer_name = "Col"
    nt.links.new(vc.outputs[0], B_.inputs["Emission Color"])
    B_.inputs["Emission Strength"].default_value = .8
    B_.inputs["Base Color"].default_value = (0, 0, 0, 1)
    v = [(x, 15, -26 + 38 * j / (n - 1)) for j in range(n) for x in (-24, 24)]
    BK_ = K.mesh("bck", v, OK.grid(2, n), g, None)
    ca = BK_.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    C_ = []
    for j in range(n):
        q = j / (n - 1)
        c = [np.interp(q, (0, .30, .55, .75, 1), k) for k in ((.002, .004, .020, .10, .55), (.006, .020, .13, .34, .62), (.007, .018, .085, .17, .28))]
        C_ += [tuple(float(k) for k in c) + (1,)] * 2
    ca.data.foreach_set("color", np.array(C_, np.float32).ravel())
    SU = ball(glow("e_sny", (1, .56, .13), 1.25), None, (2.6, 14.4, 5.2), (1.5, .1, 1.5))
    K.light("AREA", (0, 2.6, 6), 420, (1, .82, .46), 4., (0, 3.5, 0)).visible_glossy = False
    KL = K.light("AREA", (-2.4, .0, .6), 130, (.72, 1, .66), 2., (0, 3.4, .2))
    KL.visible_glossy = False
    MT = S0.Motes(220, 4, (.62, .90, .60), .45, ((-4, 4), (2.6, 9)))
    e = _lady()
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.62,) * 3
    MP = K.mesh("map", [(0, 0, 0)] * 100, OK.grid(10, 10), S0.PAPER(0), None)
    U_ = S0.even(S0.SIGN["ask"], 30)
    QM = K.tube("mpq", [(0, 0, 0)] * 30, .014, S0.INK(), None)

    def anim(t, lt, u):
        d = -5.2 * ease(seg(u, .30, .98))
        MT.set(t, .12, (d - 2.4, d + 3.4))
        SU.location.z = lerp(3.4, 5.4, u)
        k = ease(seg(u, .26, .46))
        KL.location.z, KL.data.energy = d + .6, 130 - 70 * ease(seg(u, .5, .98))
        s = np.linspace(0, 1, 90)
        lvl = _path(t, (.10, 3.4, .95 + d), 3.6, .14, .34)
        hd = np.array((.95, 3.0, -.10 + d))
        dn = np.stack([hd[0] - 2.3 * s + .12 * np.sin(6 * s - 4 * t), hd[1] + .5 * s, hd[2] + 2.5 * s + .12 * np.sin(5 * s - 4 * t)], 1)
        P_ = lvl * (1 - k) + dn * k
        e.put(P_, t, look=(.2, .3 - .9 * k), wide=.6, yaw=.45, nod=.35 * k, tilt=.35 * k, blink=lt - 1.0, brow=.8)
        r = P_[46]
        bu(T, t, lt, b, float(r[0]) - .16, float(r[1]) - .10, .55, z=float(r[2]) + .12, look=(.4, -.5), wide=1.1 + .3 * k, brow=1.1, tilt=-.35 * k, arms=(1.55, 1.5), blink=lt - 1.2)
        z.location = (-1.25, 3.3, d + .15 + .06 * math.sin(1.4 * t))
        zi(T, t, z, (.30, -.44, 1.18, .2, .2), (-.22, -.44, 1.18, -.2, .2), 1 - k, yaw=.45, pitch=.10, brows=.8, tilt=.10 * k, blink=lt - .8)
        fl = max(0, (u - .30)) * 5.5
        c = Vector((-1.22 - .35 * fl, 2.78 - .12 * fl, 1.42 + .55 * fl * .9 + (d if u < .30 else -5.2 * ease(seg(.30, .30, .98)))))
        M_ = Matrix.Rotation(.5 * fl, 4, "Y") @ Matrix.Rotation(.35 * math.sin(2 * fl), 4, "X")

        def w(x, z_):
            return tuple(c + M_ @ Vector((x, .04 * math.sin(7 * x + 6 * t) * min(1, fl + .2), z_)))
        A.put(MP, np.array([w(-.34 + .68 * i / 9, -.24 + .48 * j / 9) for j in range(10) for i in range(10)]))
        A.pts(QM, [tuple(Vector(w(x * .34, -.16 + .34 * z_)) + M_ @ Vector((0, -.012, 0))) for x, z_ in U_])
        dolly(u, (.55, -.85, 1.25), (-.35, -.75, .55 + d), (.05, 3.3, 1.15), (.05, 3.3, .50 + d), 21, (.05, -.08))
        return {}
    return anim


def s_drawers(S, T):
    """At the bottom, by the light of an anglerfish on a lead, Burghi rummages in a chest of drawers overgrown with sponges: throws out a key, a single red sock, glasses, a teapot; the lady waits politely."""
    S0.under(.55, tgt=(0, 3.3, 1.1))
    a, c = np.meshgrid(np.linspace(-14, 14, 70), np.linspace(-3, 15, 70))
    K.mesh("snd", np.stack([a, c, .08 * np.sin(1.1 * a) * np.sin(.9 * c)], -1).reshape(-1, 3), OK.grid(70, 70), K.pbr("e_sdd", (.20, .18, .080), .95, bump=.8, bscale=9), None)
    CB = K.empty("cbd", (-.95, 3.55, 0))
    hb(S0.WALN(1), CB, (0, 0, .62), (.55, .30, .62), bevel=.02)
    for j in range(4):
        op = j == 2
        E = K.empty("drw", (0, -.30 - .26 * op, .20 + .28 * j), CB)
        hb(S0.WALN(0), E, (0, 0, 0), (.50, .025, .125), bevel=.012)
        ball(O.BRASS(), E, (0, -.05, 0), .03)
        if op:
            hb(S0.WALN(1), E, (0, .14, -.10), (.48, .14, .012))
            for s in (-1, 1):
                hb(S0.WALN(1), E, (s * .48, .14, -.02), (.012, .14, .09))
    r = random.Random(4)
    for i in range(12):
        ball(mat("e_spg%d" % (i % 3), ((.56, .30, .060), (.36, .40, .10), (.60, .46, .12))[i % 3], .95, bump=1.4, bscale=26), CB, (r.uniform(-.58, .58), r.choice((-.25, .1, .28)), 1.24 + r.uniform(-.02, .05)), (r.uniform(.05, .13), r.uniform(.05, .1), r.uniform(.05, .16)))
    AF = K.empty("ang", (0, 0, 0))
    fm = K.pbr("e_afs", (.23, .13, .045), .5, coat=.6, bump=.8, bscale=16)
    ball(fm, AF, (0, 0, 0), (.36, .27, .29))
    K.tube("afm", [(-.31, -.14, -.02), (-.37, -.02, -.07), (-.31, .14, -.02)], .022, S0.INK(), AF)
    for i in range(7):
        g = -.9 + .3 * i
        K.prim("cone", "aft", S0.CREAM(), AF, loc=(-.355 * math.cos(g * .55), .17 * math.sin(g), -.03 + .03 * (i % 2)), rot=(PI if i % 2 else 0, 0, 0), radius1=.016, radius2=.001, depth=.06, vertices=8)
    for s in (-1, 1):
        ball(S0.CREAM(), AF, (-.23, s * .13 - .03, .16), .055)
        ball(S0.INK(), AF, (-.272, s * .13 - .05, .165), .024)
    TL_ = ball(fm, AF, (.42, 0, .02), (.12, .03, .15))
    K.tube("afr", [(-.10, 0, .27), (-.16, 0, .48), (-.36, 0, .56), (-.48, 0, .44)], .012, fm, AF)
    ball(glow("e_afl", (1, .66, .24), 3.6), AF, (-.49, 0, .40), .055)
    LT = K.light("POINT", (0, 0, 0), 48, (1, .66, .28), .07)
    LT.visible_glossy = False
    LS_ = K.tube("lsh", [(0, 0, 0)] * 10, .009, TOM(), None)
    b, z, e = S0.burghi(), S0.ziad(), _lady(.10)
    TH = [K.empty("thr", (0, 0, 0)) for _ in range(5)]
    ring(O.BRASS(), TH[0], (0, 0, .08), .045, .012, (PI / 2, 0, 0))
    hb(O.BRASS(), TH[0], (0, 0, -.03), (.010, .010, .07), bevel=.002)
    hb(O.BRASS(), TH[0], (.025, 0, -.08), (.025, .008, .012), bevel=.002)
    K.tube("skt", [(0, 0, .12), (0, 0, 0), (.04, 0, -.08), (.13, 0, -.09)], .045, TOM(), TH[1], [1, 1, 1.1, .7])
    for s in (-1, 1):
        ring(S0.INK(), TH[2], (s * .055, 0, 0), .045, .008, (PI / 2, 0, 0))
    ball(U.SAFF(), TH[3], (0, 0, 0), (.09, .09, .075))
    K.tube("tps", [(.07, 0, 0), (.13, 0, .02), (.17, 0, .08)], .018, U.SAFF(), TH[3])
    hb(S0.PAPER(0), TH[4], (0, 0, 0), (.09, .004, .06), bevel=.001)
    MT = S0.Motes(90)
    keylight(.42, (0, 3.2, 1.1))

    def anim(t, lt, u):
        MT.set(t)
        bu(T, t, lt, b, -.42, 2.78, -2.35 if False else -.75, z=.02, look=(-.6, -.4), wide=.9, brow=.7, tilt=-.10 + .06 * math.sin(9 * t), nod=.14, arms=(1.1 + .4 * math.sin(10 * t), 1.1 + .4 * math.sin(10 * t + 2)), blink=lt - 1.0)
        for i, E in enumerate(TH):
            q = lt - .15 - .40 * i
            if q > 0:
                E.location = (-.95 + (.55 + .35 * i) * q * (1 if i % 2 else 1.0), 3.05 - .22 * q, max(.09, .95 + 1.15 * q - .62 * q * q))
                E.rotation_euler = (1.2 * q, 1.7 * q * (-1) ** i, 0)
            else:
                E.location = (0, 0, -5)
        ax, az = .62 + .10 * math.sin(.9 * t), 1.62 + .06 * math.sin(1.5 * t)
        AF.location, AF.rotation_euler = (ax, 3.25, az), (0, .05 * math.sin(1.5 * t), .55 + .1 * math.sin(.8 * t))
        TL_.rotation_euler.z = .5 * math.sin(7 * t)
        LT.location = (ax - .45, 2.85, az + .38)
        p0, p1 = Vector((ax + .10, 3.1, az - .20)), Vector((1.36, 2.92, 1.12))
        A.pts(LS_, [tuple(p0.lerp(p1, j / 9) - Vector((0, 0, .22 * math.sin(PI * j / 9)))) for j in range(10)])
        z.location = (1.66, 3.3, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.28, -.38, 1.10, -.2, .2), 1, yaw=-.45, brows=.6, tilt=.08, blink=lt - .8)
        e.put(S0.even([(-1.95, 2.55, 1.10 + .02 * math.sin(3 * t)), (-1.98, 2.7, .82), (-2.1, 2.9, .4), (-1.85, 2.9, .11), (-1.4, 2.6, .10), (-1.75, 2.4, .10), (-2.2, 2.5, .10)]), t, look=(.7, .0), wide=.3, lids=.2, yaw=.6, blink=lt - 1.4, brow=.7)
        dolly(u, (.55, -.55, 1.15), (-.40, -.35, 1.45), (-.05, 3.1, 1.02), (-.05, 3.1, 1.08), 22, (.05, -.05))
        return {}
    return anim


def s_mouths(S, T):
    """Huge jaws cruise overhead against the bright roof: a shark like a zeppelin, tuna like torpedoes; far below, tiny, she holds her breath behind a rock; the roof turns from day to stars, the jaws yawn, and she rises."""
    P.air("dep41", .35, (0, 4, 1))
    DK = glow("e_dy", (.10, .36, .17), .9)
    K.mesh("bck", [(-26, 16, -14), (26, 16, -14), (26, 16, 17), (-26, 16, 17)], [(0, 1, 2, 3)], DK, None)
    O.stars(500, 9, 15.6, .9) if False else None
    ST = W.Dots(260, (1, .84, .50), 1.6, "e_str")
    q = np.random.default_rng(3).random((260, 4))
    SX = np.stack([-13 + 26 * q[:, 0], np.full(260, 15.6), 1.5 + 8.5 * q[:, 1]], 1)
    sk = K.pbr("e_shk", (.060, .085, .055), .6, coat=.3, bump=.3, bscale=12, col2=(.10, .13, .075), cscale=1.)

    def fishy(s, belly=.30, mouth=True):
        """A big fish that looks to +x with an open jaw."""
        E = K.empty("big", (0, 0, 0))
        n, m = 40, 22
        v = []
        for i in range(n):
            x = i / (n - 1)
            r_ = belly * math.sin(PI * min(.985, .03 + x) ** .8) ** .85
            for j in range(m):
                a = 2 * PI * j / m
                v.append((-1.6 + 3.2 * x, .72 * r_ * math.cos(a), r_ * math.sin(a)))
        K.mesh("bgb", v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)], sk, E)
        K.mesh("bgf", [(-.1, 0, belly * .9), (.45, 0, belly * .9), (-.25, 0, belly * 2.0)], [(0, 1, 2)], sk, E, smooth=False)
        TL = K.empty("tl", (-1.5, 0, 0), E)
        K.mesh("bgt", [(.12, 0, 0), (-.45, 0, .62), (-.22, 0, 0), (-.40, 0, -.50)], [(0, 1, 2), (0, 2, 3)], sk, TL, smooth=False)
        for sd in (-1, 1):
            K.mesh("bgp", [(.55, sd * belly * .5, -.10), (.20, sd * belly * .5, -.12), (.05, sd * (belly * .5 + .55), -.40)], [(0, 1, 2)], sk, E, smooth=False)
            ball(S0.CREAM(), E, (1.10, sd * belly * .46, .10), .055)
            ball(S0.INK(), E, (1.12, sd * (belly * .46 + .035), .10), .028)
        J = K.empty("jaw", (.95, 0, -.08), E)
        ball(mat("e_mth2", (.22, .035, .018), .7), J, (.18, 0, -.04), (.36, belly * .50, .11))
        ball(sk, J, (.16, 0, -.12), (.38, belly * .52, .08))
        for i in range(9):
            g = -1.2 + .3 * i
            K.prim("cone", "bgz", S0.CREAM(), J, loc=(.18 + .33 * math.cos(g), belly * .46 * math.sin(g), .02), rot=(0, 0, 0), radius1=.028, radius2=.001, depth=.11, vertices=8)
            K.prim("cone", "bgy", S0.CREAM(), E, loc=(1.12 + .30 * math.cos(g), belly * .44 * math.sin(g), .02), rot=(PI, 0, 0), radius1=.028, radius2=.001, depth=.10, vertices=8)
        E.scale = (s,) * 3
        return E, TL, J
    FS_ = [fishy(1.5, .40), fishy(.85, .26), fishy(.75, .26), fishy(.8, .26)]
    r = random.Random(4)
    for i in range(9):
        ball(S0.STONE(i % 3), None, (r.uniform(-3.4, 3.4), r.uniform(4.2, 5.4), r.uniform(-.3, .0)), (r.uniform(.4, .9), r.uniform(.3, .6), r.uniform(.3, .65)))
    ball(S0.STONE(1), None, (.35, 3.6, .10), (.62, .42, .52))
    K.mesh("snd", [(-22, -4, -.05), (22, -4, -.05), (22, 15.9, -.05), (-22, 15.9, -.05)], [(0, 1, 2, 3)], K.pbr("e_sdd", (.20, .18, .080), .95, bump=.8, bscale=9), None)
    K.light("AREA", (0, 2.4, 6), 260, (.9, 1, .60), 4., (0, 4, 1)).visible_glossy = False
    keylight(.55, (0, 3.4, .8))
    e, b = _lady(.085), S0.burghi()
    b.scale = (.62,) * 3
    MT = S0.Motes(110)

    def anim(t, lt, u):
        MT.set(t)
        nt = ease(seg(u, .52, .72))
        OK.ES(DK, .9 - .80 * nt)
        ST.set(SX + np.array((0, 0, .1 * math.sin(t))), (.02 + .045 * q[:, 2] ** 2) * nt + 1e-5)
        for i, (E, TL, J) in enumerate(FS_):
            d = 1 if i != 1 else -1
            v_ = (.62, .95, 1.1, 1.0)[i]
            x = d * (-2.9 - .9 * i + v_ * lt * 1.05)
            E.location = (x, (6.6, 5.0, 7.5, 5.8)[i], (2.75, 2.05, 3.35, 2.75)[i] + .08 * math.sin(1.4 * t + i))
            E.rotation_euler = (0, 0, (0 if d > 0 else PI) + .06 * math.sin(3 * t + i))
            TL.rotation_euler.z = .45 * math.sin(4 * t + i)
            J.rotation_euler.y = .22 + .30 * abs(math.sin(1.6 * t + i))
        up = ease(seg(u, .70, .98))
        a = S0.even([(-.10, 3.0, .62), (-.02, 3.1, .42), (.10, 3.2, .20), (-.30, 3.1, .07), (-.75, 3.0, .06), (-.5, 2.8, .06), (-.1, 2.75, .06)])
        s = np.linspace(0, 1, 90)
        c = np.stack([.25 - .55 * s + .10 * np.sin(6 * s - 5 * t), 3.0 + .1 * s, 2.35 - 1.55 * s], 1)
        e.put(S0.mix(a, c, up), t, look=(.7 * math.sin(1.3 * t) * (1 - up), .7), wide=1., yaw=.15, nod=-.25, blink=lt - 2.2, brow=.9, smile=-.3 + 1.6 * up)
        bu(T, t, lt, b, .95, 2.9, -.35, z=-.02, look=(-.2, .8), wide=1.3, brow=1.2, tilt=.05 + .02 * math.sin(30 * t) * (1 - nt), nod=-.12, arms=(1.45, 1.45), blink=lt - 1.2)
        dolly(u, (-.55, -.55, .55), (.35, -.65, .85), (.10, 4, 1.35), (.10, 4, 1.62), 21, (-.05, .05))
        return {}
    return anim


def s_lift(S, T):
    """A brass lift hangs on a chain in the sea; lift boy Burghi in a pillbox cap pulls the lever; the grille shows floor 1: coral, floor 1000: black, icicles, a glowing jellyfish waits with a suitcase."""
    BG = K.empty("bg", (0, 0, 0))
    P.air("dep41", .45, (0, 3.2, 1.1))
    DW = glow("e_dw", (.10, .40, .20), .9)
    K.mesh("bck", [(-22, 12, -12), (22, 12, -12), (22, 12, 15), (-22, 12, 15)], [(0, 1, 2, 3)], DW, None)
    F1, F2 = K.empty("f1", (0, 0, 0)), K.empty("f2", (0, 0, 0))
    r = random.Random(5)
    for i in range(16):
        x, y = r.uniform(-3.8, 3.8), r.uniform(4.6, 7)
        c = AQ.coral(i % 3, (x, y, -.1), r.uniform(.9, 1.6), ((.70, .20, .035), (.74, .46, .05), (.20, .36, .08))[i % 3], i, F1) if False else K.tube("crl", [(x, y, -.1), (x + r.uniform(-.2, .2), y, .5), (x + r.uniform(-.4, .4), y, r.uniform(.9, 1.7))], .10, mat("e_cr%d" % (i % 3), ((.70, .20, .035), (.74, .46, .05), (.20, .36, .08))[i % 3], .7, bump=.8, bscale=16), F1, [1.2, 1, .5])
        for j in range(4):
            K.tube("crm", [(x, y, .3 + .2 * j), (x + r.uniform(-.4, .4), y - .1, .55 + .22 * j), (x + r.uniform(-.55, .55), y - .1, .8 + .25 * j)], .055, c.data.materials[0], F1, [1, .9, .5])
    fs = [AQ.fish(F1, (.72, .30, .045), (.10, .20, .08), .55, i) for i in range(4)]
    fe = [f[0] if isinstance(f, (tuple, list)) else f for f in fs]
    JL = [R.jelly((-1.75, 4.6, 1.3), .42, 16, (1, .50, .12), 1), R.jelly((1.95, 5.2, 1.9), .32, 12, (.72, .92, .30), 2), R.jelly((2.4, 6.5, .8), .3, 0, (1, .50, .12), 3)]
    ice = K.pbr("e_ice", (.62, .84, .70), .12, coat=1., bump=.3, bscale=30)
    LFT = K.empty("lft", (0, 3.3, 0))
    br = O.BRASS()
    for x in (-.78, .78):
        for y in (-.5, .5):
            cyl(br, LFT, (x, y, 1.05), .035, 2.1)
    for z_ in (.02, 2.10):
        hb(S0.WALN(0), LFT, (0, 0, z_), (.84, .56, .05), bevel=.02)
        for y in (-.5, .5):
            hb(br, LFT, (0, y, z_ + (.06 if z_ < 1 else -.06)), (.80, .03, .02))
    V.lathe("lfd", [(.80, 0), (.62, .16), (.25, .27), (.05, .32), (0, .33)], br, LFT, n=60, sy=.68).location = (0, 0, 2.15)
    hb(S0.WALN(1), LFT, (0, .52, 1.05), (.76, .02, 1.0))
    CHN = cyl(mat("e_chn", (.12, .10, .055), .4, metal=.6), LFT, (0, 0, 5.4), .025, 6.)     # noqa: F841
    DL = K.empty("dil", (0, -.55, 2.36), LFT)
    cyl(S0.CREAM(), DL, (0, 0, 0), .19, .03, (PI / 2, 0, 0), 60)
    ring(br, DL, (0, -.02, 0), .19, .018, (PI / 2, 0, 0))
    ND = K.empty("ndl", (0, -.035, -.04), DL)
    hb(TOM(), ND, (0, 0, .065), (.008, .006, .075), bevel=.002)
    N1, N2 = S0.number("1", .30, None, (1.40, 3.0, 1.75)), S0.number("1000", .30, None, (1.52, 3.0, 1.75))
    GR_ = [K.tube("grl", [(0, 0, 0)] * 7, .012, br, LFT) for _ in range(10)]
    LV = K.empty("lvr", (.62, -.35, .72), LFT)
    cyl(br, LV, (0, 0, .16), .016, .32)
    ball(TOM(), LV, (0, 0, .33), .045)
    b, e = S0.burghi(hat=False), _lady(.085)
    H_ = bpy.data.objects["b_head"]
    CPX = K.empty("pbx", (0, .02, .30), H_)
    CPX.rotation_euler = (0, .16, 0)
    cyl(TOM(), CPX, (0, 0, .06), .155, .14, (0, 0, 0), 60)
    ring(U.SAFF(), CPX, (0, 0, .015), .157, .014)
    ring(U.SAFF(), CPX, (0, 0, .12), .157, .010)
    IC = [K.prim("cone", "ici", ice, LFT, loc=(-.74 + .165 * i, -.55, 2.0), rot=(PI, 0, 0), radius1=.03, radius2=.002, depth=.22 + .08 * (i % 3), vertices=10) for i in range(10)]
    K.light("AREA", (0, 1.4, 3.0), 80, (1, .82, .48), 1.2, (0, 3.2, 1.1)).visible_glossy = False
    keylight(.7, (0, 3.2, 1.1))
    MT = S0.Motes(160)
    del BG

    def anim(t, lt, u):
        dn = seg(u, .38, .58)
        cold = ease(seg(u, .55, .66))
        MT.set(t, .10 + 0 * dn, (-1.4, 3.2))
        fast = 0 < dn < 1
        F1.location.z = 9 * ease(dn)
        OK.ES(DW, .9 - .82 * ease(dn))
        for i, E in enumerate(fe):
            E.location = (-3 + (1.1 * t + 1.7 * i) % 6.4, 4.7 + .3 * i, .9 + .35 * i + .1 * math.sin(2 * t + i))
        for i, j in enumerate(JL):
            p = ((-1.75, 4.6, 1.3), (1.95, 5.2, 1.9), (2.4, 6.5, .8))[i]
            j(t, (p[0], p[1], p[2] - 7 * (1 - ease(dn))), 1.)
        LFT.location.z = .05 * math.sin(26 * t) * fast + .02 * math.sin(1.5 * t)
        LFT.rotation_euler.y = .03 * math.sin(1.2 * t)
        op = (ease(seg(u, .06, .16)) - ease(seg(u, .30, .37)) + ease(seg(u, .60, .70)))
        for i, o in enumerate(GR_):
            x = lerp(-.72 + .16 * i, -.72 + .045 * i, op)
            A.pts(o, [(x + .05 * (1 - op) * (-1) ** j, -.53, .08 + .325 * j) for j in range(7)])
        ND.rotation_euler.y = lerp(-1.1, 1.1, ease(dn))
        k1, k2 = ease(seg(u, .10, .18)) - ease(seg(u, .34, .40)), ease(seg(u, .60, .68))
        N1.scale, N2.scale = (k1 + .001,) * 3, (k2 + .001,) * 3
        LV.rotation_euler.y = lerp(-.5, .7, ease(seg(u, .34, .40)))
        for i, o in enumerate(IC):
            o.scale = (cold + .001,) * 3
        sh = .03 * math.sin(44 * t) * cold
        bu(T, t, lt, b, .06 + sh, 3.12, .05, z=.10 + LFT.location.z, look=(.2 * (1 - cold), .1), wide=.7 + .7 * cold, brow=.9, tilt=.05 * math.sin(2 * t), arms=(1.45 if u < .3 else 1.25, 1.1 + .3 * seg(u, .3, .36)), blink=lt - 1.0)
        e.put(S0.even([(-1.42, 2.7, 1.42 + .03 * math.sin(2 * t)), (-1.46, 2.85, 1.12), (-1.55, 3.0, .7), (-1.4, 3.1, .35), (-1.65, 3.2, .05), (-1.95, 3.3, -.2)]), t, look=(.6, .2), wide=.4, yaw=.5, blink=lt - 1.3, brow=.8)
        dolly(u, (.55, -.70, 1.20), (-.35, -.45, 1.45), (.05, 3.2, 1.22), (.05, 3.2, 1.25), 22, (.05, -.05))
        return {}
    return anim


def s_zigzag(S, T):
    """The whole ocean like a long doll's house: seven strips, bright and dark in turn, a small sun or moon over each; through them her glowing track runs down and up, down and up, like a seismograph; she draws it."""
    P.air("rom41", .5, (0, 4, 1.2))
    hb(S0.WALN(1), None, (0, 4.6, 1.25), (3.35, .05, 1.72), bevel=.03)
    N = 7
    w = 6.3 / N
    PA = []
    for i in range(N):
        x = -3.15 + w * (i + .5)
        day = i % 2 == 0
        n = 12
        g = K.pbr("e_zz%d" % i, (0, 0, 0), 1.)
        nt = g.node_tree
        B_ = nt.nodes["Principled BSDF"]
        vc = nt.nodes.new("ShaderNodeVertexColor")
        vc.layer_name = "Col"
        nt.links.new(vc.outputs[0], B_.inputs["Emission Color"])
        B_.inputs["Emission Strength"].default_value = .75
        v, C_ = [], []
        for j in range(n):
            q = j / (n - 1)
            for s in (-1, 1):
                v.append((x + s * w * .485, 4.52, -.28 + 2.55 * q))
                a, b_ = ((.004, .025, .018), (.10, .46, .22)) if day else ((.002, .008, .008), (.012, .060, .050))
                C_.append(tuple(lerp(p, r_, q ** 1.6) for p, r_ in zip(a, b_)) + (1,))
        o = K.mesh("zzp", v, OK.grid(2, n), g, None)
        o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.array(C_, np.float32).ravel())
        sk = glow("e_zs%d" % (i % 2), ((.92, .62, .26), (.020, .045, .040))[i % 2], .8)
        hb(sk, None, (x, 4.53, 2.56), (w * .485, .01, .28), bevel=0)
        if day:
            o = ball(glow("e_sny", (1, .56, .13), 1.25), None, (x, 4.48, 2.60), (.15, .03, .15))
        else:
            o = ball(glow("e_mon", (1, .60, .20), .95), None, (x, 4.48, 2.60), (.12, .03, .12))
            ball(sk, None, (x + .055, 4.45, 2.63), (.105, .02, .105))
        PA.append(o)
        hb(S0.CREAM(), None, (x, 4.47, 2.275), (w * .485, .015, .012), bevel=0)
    for i in range(1, N):
        hb(S0.WALN(0), None, (-3.15 + w * i, 4.48, 1.25), (.018, .03, 1.58), bevel=.004)
    TR = K.tube("trk", [(0, 0, 0)] * 150, .026, glow("e_trk2", (1, .62, .18), 1.7), None)
    e = _lady(.055)
    b, z = S0.burghi(), S0.ziad()
    U.planks(-2, 4.6, 6., 0, -.35)
    keylight(.9, (0, 3.6, 1.1))

    def f(x):
        """Depth of the lady at x: down in the bright strips, up in the dark ones."""
        q = (x + 3.15) / w
        i = int(math.floor(q))
        a = q - i
        lo, hi = .15, 1.85
        k = ease(min(1, max(0, (a - .5) / .5))) if a > .5 else 0
        a0 = lo if i % 2 == 0 else hi
        a1 = hi if i % 2 == 0 else lo
        return lerp(a0, a1, k)

    def anim(t, lt, u):
        X1 = lerp(-2.9, 2.75, ease(seg(u, .03, .93)))
        xs = np.linspace(-3.1, X1 - .30, 150)
        A.pts(TR, [(float(x), 4.40, f(float(x))) for x in xs])
        s = np.linspace(0, .78, 90)
        e.put(np.array([(X1 - float(d) * .85, 4.32 + .03 * math.sin(20 * d - 8 * t), f(X1 - float(d) * .85) + .03 * math.sin(16 * d - 8 * t)) for d in s]), t, look=(.3, .1), wide=.4, yaw=.5, blink=lt - 1.2, brow=.7)
        b_x = lerp(-2.15, -.75, ease(seg(u, .1, .9)))
        bu(T, t, lt, b, b_x, 2.75, .9 + .0, z=-.33, look=(.7, .1), wide=.9, brow=.9, tilt=.10 * math.sin(2 * t), nod=.12 * math.sin(2 * PI * 2.4 * u), arms=(1.0, 1.35), blink=lt - 1.0)
        z.location = (1.62, 3.05, -.35)
        q = lerp(.2, -.5, u)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.50, .04, 1.42 + .10 * math.sin(2 * PI * 2.4 * u), -.4, .5), 1, yaw=-.35, brows=.7, blink=lt - .8)
        del q
        dolly(u, (-1.1, -1.1, 1.05), (.75, -.95, 1.40), (-.55, 4, 1.18), (.35, 4, 1.20), 21, (-.05, .05))
        return {}
    return anim


def _open(k=1., y=16.):
    S0.under(.8 * k, tgt=(0, 3.4, 1.2), y=y)
    keylight(.8 * k, (0, 3.2, 1.2))
    return S0.Motes(150)


def s_tired(S, T):
    """Burghi hangs over her back like a wet towel, tongue out, cap over one eye, one claw trails; she swims on steadily; Ziad beside him has fallen asleep standing up, hooked to her fin."""
    MT = _open(1.1)
    e = _lady(.17)
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.80,) * 3
    TG = K.tube("tng", [(0, 0, 0)] * 6, .038, mat("e_tng", (.56, .12, .040), .5, coat=.7), None, [1, 1, 1, 1, .9, .5])
    ZZ = [ball(K.pbr("e_bbq", (.85, .95, .70), .03, coat=1., alpha=.45), None, (0, 0, 0), .04) for _ in range(7)]
    H_ = bpy.data.objects["b_head"]

    def anim(t, lt, u):
        MT.set(t + .0, .06)
        P_ = _path(t, (.25, 3.3, .85 + .04 * math.sin(1.2 * t)), 4.2, .12, .62, 3.4)
        e.put(P_, t, look=(.3, .1), wide=.3, yaw=.5, blink=lt - 1.2, brow=.4, smile=.6)
        p = P_[42]
        br = .03 * math.sin(2.4 * t)
        bu(T, t, lt, b, float(p[0]) - .1, float(p[1]) - .12, .0, z=float(p[2]) + .30, look=(.1, -.6), wide=.0, brow=1.2, tilt=.05, arms=(.25 + .1 * math.sin(2 * t), .3), blink=(lt - 1.) % 1.6)
        b.rotation_euler = (.35, 1.15 + br, .10)
        b.location = (float(p[0]) - .62, float(p[1]) - .30, float(p[2]) + .30 + br)
        bpy.context.view_layer.update()
        m = H_.matrix_world
        a = m @ Vector((.02, -.30, -.10))
        A.pts(TG, [tuple(a + Vector((.012 * j, -.02 - .010 * j, -.045 * j + .010 * math.sin(3 * t + j)))) for j in range(6)])
        r = P_[62]
        z.location = (float(r[0]) - .35, float(r[1]) + .55, float(r[2]) - .55)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.30, .92, -.1, .1), 1, yaw=.25, pitch=.32 + .03 * math.sin(1.6 * t), tilt=.22, brows=.1, blink=lt % .12)
        for i, o in enumerate(ZZ):
            f = (.35 * t + i / 7) % 1
            o.location = (z.location.x + .1 + .25 * f * math.sin(5 * f + i), z.location.y - .4, z.location.z + 1.62 + .9 * f)
            o.scale = (.015 + .045 * f,) * 3
        dolly(u, (-.60, -.70, 1.05), (.45, -.50, 1.35), (.0, 3.2, 1.05), (.10, 3.2, 1.10), 22, (-.05, .05))
        return {}
    return anim


def s_silent(S, T):
    """Very near: her face fills half the picture, the large eyes shine, bubbles run past; Ziad leans over from behind and looks at her with respect; she blinks once, slowly."""
    MT = _open(1.05)
    e = _lady(.23)
    z = S0.ziad()
    b = S0.burghi()
    b.scale = (.7,) * 3
    BB = [ball(K.pbr("e_bbq", (.85, .95, .70), .03, coat=1., alpha=.45), None, (0, 0, -5), .04) for _ in range(20)]
    q = np.random.default_rng(3).random((20, 4))

    def anim(t, lt, u):
        MT.set(t, .10)
        P_ = np.stack([np.linspace(-.42, -3.6, 90), 2.55 + 1.9 * np.linspace(0, 1, 90) ** 1.2, 1.25 + .04 * math.sin(1.5 * t) - .45 * np.linspace(0, 1, 90) ** .8 + .10 * np.sin(6 * np.linspace(0, 1, 90) - 3.5 * t) * np.linspace(0, 1, 90)], 1)
        cl = math.sin(PI * seg(u, .48, .78))
        e.put(P_, t, look=(.45, .15), wide=.4 * (1 - cl), lids=.92 * cl, yaw=.35, tilt=.05 * math.sin(1.2 * t), blink=9, brow=.5, smile=.9)
        z.location = (.85, 3.15, -.05 + .05 * math.sin(1.4 * t))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.12, -.38, 1.12, -.1, .3), ease(seg(u, .1, .35)), yaw=-.55, pitch=.10, brows=.7, tilt=.10, blink=lt - .7)
        bu(T, t, lt, b, -1.75, 4.1, .55, z=1.05 + .04 * math.sin(2 * t), look=(.7, .0), wide=.6, brow=1., tilt=.12, arms=(.7, .7), blink=lt - 1.1)
        for i, o in enumerate(BB):
            f = (q[i, 0] + .30 * t) % 1
            o.location = (2.6 - 5.2 * f, 2.2 + 1.6 * q[i, 1], .4 + 1.6 * q[i, 2] + .5 * f)
            o.scale = (.012 + .028 * q[i, 3],) * 3
        dolly(u, (.45, .0, 1.15), (.10, .25, 1.30), (.05, 2.8, 1.27), (.08, 2.8, 1.29), 27, (.04, -.04))
        return {}
    return anim


def s_fish(S, T):
    """Burghi bolt upright on her back, one claw in the air, proud of his find; she turns her head round to him, one brow up; behind them a choir of jellyfish nods."""
    MT = _open(1.05)
    e = _lady(.17)
    b, z = S0.burghi(), S0.ziad()
    b.scale = (.85,) * 3
    JL = [R.jelly((-2.2 + 1.1 * i, 5.4 + .4 * (i % 2), 1.6), .34, 8 if i % 2 else 0, ((1, .50, .12), (.72, .92, .30))[i % 2], i) for i in range(5)]

    def anim(t, lt, u):
        MT.set(t, .08)
        for i, j in enumerate(JL):
            j(t, (-2.2 + 1.1 * i, 5.4 + .4 * (i % 2), 1.75 + .16 * math.sin(4.4 * t + .5 * i)), 1.)
        P_ = _path(t, (.42, 3.3, .72 + .04 * math.sin(1.2 * t)), 4.0, .11, .0, 3.2)
        k = ease(seg(u, .34, .56))
        hd = np.array((lerp(1.95, 1.18, k), lerp(3.2, 2.85, k), lerp(1.15, 1.42, k)))
        w = np.clip(1 - np.linspace(0, 1, 90) / .30, 0, 1)[:, None] ** 1.3
        bend = np.array((2.05, 3.05, 1.0))
        g = np.linspace(0, 1, 90)[:, None] / .30
        g = np.clip(g, 0, 1)
        C_ = (1 - g) ** 2 * hd + 2 * g * (1 - g) * bend + g ** 2 * P_[26]
        P_ = P_ * (1 - (g < 1)) + C_ * (g < 1)
        del w
        e.put(P_, t, look=(lerp(.3, -.7, k), .1), wide=.3, lids=.22 * k, yaw=lerp(.5, -.75, k), tilt=.10 * k, blink=lt - 1.0, brow=1.4 * k, smile=-.4 * k + .4)
        p = P_[46]
        bu(T, t, lt, b, float(p[0]) - .05, float(p[1]) - .02, .45, z=float(p[2]) + .10, look=(.4 + .3 * k, .2), wide=.9 + .4 * k, brow=lerp(.9, 1.2, k), tilt=-.05, arms=(1.0, 1.62 - .5 * seg(u, .6, .75)), blink=lt - 1.2)
        z.location = (-1.65, 3.5, .10 + .05 * math.sin(1.4 * t))
        zi(T, t, z, (.20, -.40, 1.10, .1, .2), (-.10, -.44, 1.44, -.02, .6), ease(seg(u, .3, .5)), yaw=.45, pitch=.10, brows=.6, tilt=.12, blink=lt - .8)
        dolly(u, (.60, -.70, 1.15), (-.35, -.45, 1.40), (.05, 3.2, 1.10), (.15, 3.2, 1.15), 22, (.05, -.05))
        return {}
    return anim
