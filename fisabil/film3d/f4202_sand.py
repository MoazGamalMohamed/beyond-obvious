"""FILM 42, scene 2: eggs in the sand.

Lines: 0 Z in the desert of Mongolia... in the year 1923! | 1 B cars and camels! is this an expedition or a circus?! | 2 Z an expedition that looks for the past... and found eggs! | 3 B eggs in the sand?! who forgot breakfast here?! | 4 Z they are about seventy-five million years old! | 5 B then I will not eat them! | 6 Z and right on top of the eggs... there was a skeleton of bones! | 7 B we have caught her! on top of the eggs! her hand in the dish! | 8 Z between her head and the eggs... ten centimetres!"""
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
    import rishe as S0
    from rishe import FEA, TEAL, TOM, Chick, Nest, Rishe, egg, hb, keylight, page
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Arizona State University"), (4, 4, "Arizona State University"), (6, 6, "Arizona State University"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_convoy)), dict(t0=w(1) - .3, f=live(s_circus)), dict(t0=w(2) - .3, f=live(s_brush)), dict(t0=w(3) - .3, f=live(s_breakfast)),
            dict(t0=w(4) - .3, f=live(s_layers)), dict(t0=w(5) - .3, f=live(s_spoon)), dict(t0=w(6) - .3, f=live(s_skeleton)), dict(t0=w(7) - .3, f=live(s_caught)),
            dict(t0=w(8) - .3, f=live(s_ten))]


def s_convoy(S, T):
    """Red cliffs in an apricot morning; three old open cars bump over the sand one behind the other, their lamps still on, luggage up to the sky; next to them, faster than the cars, trot the camels."""
    S0.gobi(1.05, flat=12)
    CA = [S0.Car(1., i, name="car%d" % i) for i in range(3)]
    CM = [S0.Camel(.95, "cm%d" % i) for i in range(2)]
    DR = [Z.folk(k, (0, 0, -9), 0, .74) for k in ("captain", "clerk1", "sailor")]
    z = S0.ziad()
    keylight(.9, (0, 5, 1.0))
    DS = S0.dust(240, box_=((-6, 6), (3, 10), (0, 1.6)), es=.35, r=.018)

    def anim(t, lt, u):
        DS(t, (.5, 0, .05))
        for i, c in enumerate(CA):
            x = 1.7 + 3.35 * i - 4.4 * u
            y = 6.4 + .25 * math.sin(.9 * x)
            c.set((x, y, .02), .06 * math.cos(.9 * x), 9 * (3.2 - x) * .35, t + i)
            f = DR[i]
            f.R.location = (x + .08, y + .12 * (i > 0), .52 + .03 * abs(math.sin(7 * (t + i))))
            f.R.rotation_euler = (0, 0, -.9)
            f.pose(t + i, look=(-.4, .1), wide=.6, brow=.2, yaw=0, nod=.03 * math.sin(7 * t), tilt=.04 * math.sin(5 * t + i), lean=0, talk=0, blink=lt - .4 * i, a=(-.18, -.40, .95), b=(.18, -.40, .95), bob=0)
        z.location = (1.7 - 4.4 * u - .10, 6.0, .60)
        zi(T, t, z, (.28, -.40, 1.10, .2, .3), (-.55, -.20, 1.35, -.6, .5), ease(seg(u, .1, .3)), yaw=-.35, brows=.6, tilt=.04 * math.sin(6 * t), blink=lt - .9)
        for i, c in enumerate(CM):
            x = 2.0 + 2.6 * i - 7.0 * u
            c.put(t + .6 * i, (x, 4.3 + .4 * i, 0), .03, 7 * lt + 1.5 * i, 1., look=(-.3, .3), wide=.45)
        dolly(u, (1.4, -.60, .55), (-.7, -.95, 1.35), (.4, 5.6, .95), (-.3, 5.6, .95), 23, (.05, -.04))
        return {}
    return anim


def s_circus(S, T):
    """Burghi sits between the two humps like in an armchair, bobs up and down, waves to the public; the camel turns its long neck and looks at him, chewing; behind them a man juggles his luggage."""
    S0.gobi(1.05, flat=9)
    c = S0.Camel(1.12, "cml", load=False)
    b = S0.burghi()
    b.scale = (.82,) * 3
    f = Z.folk("sailor", (1.75, 5.2, 0), -.1, 1.)
    BX = [hb(S0.WALN(i), None, (0, 0, 0), (.16, .13, .11), bevel=.012) for i in range(4)]
    ba = mat("e_bln", (.60, .10, .030), .6)
    for i in range(9):
        K.mesh("pen", [(-4 + i, 7.0, 3.0 - .15 * (i % 2)), (-3.3 + i, 7.0, 3.0 - .15 * (i % 2)), (-3.65 + i, 7.0, 2.5)], [(0, 1, 2)], (ba, U.SAFF(), mat("e_grb", (.08, .22, .07), .8))[i % 3], None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
    keylight(1., (0, 3.2, 1.4))
    DS = S0.dust(140)

    def anim(t, lt, u):
        DS(t)
        ph = 3.4 * lt
        x = .55 - .25 * u
        k = ease(seg(u, .38, .55))
        c.put(t, (x, 3.3, 0), 0, ph, .75 * (1 - .6 * k), look=(.9 * k, .5 * k), wide=.25, turn=-.0 + 1.9 * k, nod=.10 * k)
        c.H.rotation_euler.z = -2.3 * k
        h = .034 * .75 * math.sin(2 * ph) * 1.12
        bu(T, t, lt, b, x + .02, 3.28, -.15, z=1.36 + 2.2 * h, look=(lerp(-.2, -.7, k), lerp(.1, .15, k)), wide=.7 + .4 * k, brow=.9, tilt=.10 * math.sin(2 * ph), arms=(1.3 + .4 * math.sin(7 * t) * (1 - k), 1.6 - .3 * k), blink=lt - 1.2)
        f.pose(t, look=(0, .8), wide=1.2, brow=1., yaw=0, nod=-.2, tilt=.08 * math.sin(5 * t), lean=0, talk=0, blink=lt - 1., a=(-.30, -.32, 1.05 + .15 * math.sin(9 * t)), b=(.30, -.32, 1.05 - .15 * math.sin(9 * t)), bob=.03)
        for i, o in enumerate(BX):
            q = 1.4 * t + PI * i / 2
            o.location = (1.75 + .42 * math.cos(q), 4.85, 1.95 + .62 * abs(math.sin(q)))
            o.rotation_euler = (q, 0, 2 * q)
        dolly(u, (-.75, -1.05, 1.15), (.20, -.75, 1.65), (.10, 3.4, 1.42), (.05, 3.4, 1.62), 24, (-.05, .05))
        return {}
    return anim


def s_brush(S, T):
    """Down on the sand, the light is golden; a brush as soft as a cat's tail strokes; Ziad blows; out of the red come three ribbed tips, then the long backs of eggs that lie side by side like loaves."""
    S0.gobi(1.05, flat=8, cliffs=True, tgt=(0, 2.4, .3))
    z = S0.ziad()
    f = Z.folk("captain", (.95, 3.15, -.62), -.35, 1.)
    st = K.pbr("e_ste", (.50, .27, .105), .8, bump=1., bscale=16, col2=(.38, .20, .080), cscale=3.)
    EG = [egg(None, (-.42 + .30 * i, 2.05 + .10 * (i % 2), -.05), 2.4, (0, 1.25, .5 + .25 * i), i, st) for i in range(4)]
    a, c = np.meshgrid(np.linspace(-1.6, 1.6, 90), np.linspace(1.0, 3.2, 70))
    SA = K.mesh("sac", np.stack([a, c, 0 * a], -1).reshape(-1, 3), OK.grid(90, 70), bpy.data.objects["san"].data.materials[0], None)
    BR = K.empty("bru", (0, 0, 0))
    cyl(S0.WALN(1), BR, (0, 0, .20), .018, .30)
    for i in range(40):
        g = 2.4 * i
        K.tube("bru", [(.02 * math.cos(g), .012 * math.sin(g), .06), (.045 * math.cos(g), .022 * math.sin(g), -.05)], .005, U.SAFF(), BR, [1, .4])
    PU = W.Dots(150, (.70, .34, .11), .15, "e_puf")
    q = np.random.default_rng(3).random((150, 4))
    keylight(1.05, (0, 2.2, .3))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .85))
        n = .10 * (1 - k) * np.exp(-(a / 1.0) ** 2 - ((c - 2.08) / .5) ** 2) + .012 * np.sin(14 * c + 2 * a) + .012 - .10 * k * np.exp(-(a / .72) ** 2 - ((c - 2.08) / .32) ** 2)
        A.put(SA, np.stack([a, c, n], -1).reshape(-1, 3))
        for i, e in enumerate(EG):
            e.location.z = lerp(-.12, .06, ease(seg(u, .10 + .10 * i, .45 + .12 * i)))
        w = math.sin(6 * t)
        bx = -.35 + .75 * u + .16 * w
        BR.location, BR.rotation_euler = (bx, 1.93, .13), (.45, .50 * w, 0)
        p = (q[:, 0] + 1.1 * t) % 1
        PU.set(np.stack([bx + (q[:, 1] - .5) * .5 * p - .25 * w * p, 1.98 + .3 * (q[:, 2] - .5), .05 + .32 * p * q[:, 3]], 1), .006 * (1 - p) + .001)
        z.location = (-.62, 2.95, -.88)
        zi(T, t, z, (bx + .66, -.92, 1.16, .3, .2), (-.18, -.62, 1.00, -.2, .1), 1, yaw=.25, pitch=.42, lean=.18, brows=.8, tilt=.05, blink=lt - .8)
        f.pose(t, look=(-.5, -.7), wide=.7 + .7 * k, brow=.9, yaw=-.2, nod=.35, tilt=-.05, lean=.15, talk=0, blink=lt - 1.1, a=(-.22, -.42, .72), b=(.22, -.42, .70), bob=.01)
        dolly(u, (.35, .10, 1.0), (-.20, .25, .72), (.02, 2.35, .40), (.05, 2.2, .32), 25, (.05, -.05))
        return {}
    return anim


def s_breakfast(S, T):
    """Burghi has laid a table in the middle of the desert: cloth, egg cup, toast in a rack, a pan on a camp fire; he knots a napkin round his neck and rubs his claws; the camel already has the menu in its mouth."""
    S0.gobi(1.05, flat=9)
    b = S0.burghi()
    c = S0.Camel(1., "cml", load=False)
    T_ = K.empty("tbl", (0, 2.55, 0))
    V.lathe("tbl", [(0, .72), (.62, .72), (.64, .70), (.66, .50), (.70, .40)], K.pbr("e_clo", (.62, .13, .040), .95, bump=.3, bscale=30), T_, n=70)
    for i in range(12):
        g = 2 * PI * i / 12
        ball(S0.CREAM(), T_, (.655 * math.cos(g), .655 * math.sin(g), .56), .035)
    V.lathe("cup", [(0, 0), (.09, .0), (.03, .03), (.03, .07), (.10, .13), (.11, .20)], S0.CREAM(), T_, n=40).location = (.0, -.28, .722)
    st = K.pbr("e_ste", (.50, .27, .105), .8, bump=1., bscale=16, col2=(.38, .20, .080), cscale=3.)
    EG = egg(T_, (0, -.28, .97), 2.2, (0, 0, 0), 0, st)
    for i in range(4):
        hb(mat("e_tst", (.56, .30, .085), .95, bump=.6, bscale=20), T_, (-.36 + .06 * i, -.12, .80), (.016, .085, .080), bevel=.012)
    ring(O.BRASS(), T_, (-.27, -.12, .74), .14, .008)
    SP = K.empty("spn", (0, 0, 0))
    ball(O.BRASS(), SP, (0, 0, .16), (.040, .012, .055))
    cyl(O.BRASS(), SP, (0, 0, 0), .010, .22)
    NP = [ball(S0.CREAM(), None, (0, 0, 0), s) for s in ((.15, .030, .17), (.07, .03, .04), (.07, .03, .04))]
    MN = page(None, (0, 0, 0), .5, kind="nest")
    keylight(1.05, (0, 2.6, 1.0))
    DS = S0.dust(100)

    def anim(t, lt, u):
        DS(t)
        bn = .03 * math.sin(3 * t)
        k = ease(seg(u, .35, .5))
        bu(T, t, lt, b, .02, 3.25, .0, z=.10 + bn, look=(0, lerp(.1, -.9, k)), wide=.8, brow=.8, tilt=.10 * math.sin(3 * t), nod=.10 * k, arms=(1.30 + .22 * math.sin(9 * t) * (1 - k), 1.25 + .22 * math.sin(9 * t) * (1 - k)), blink=lt - 1.3)
        for o, p in zip(NP, ((.02, 2.98, .88), (-.08, 2.98, 1.03), (.12, 2.98, 1.03))):
            o.location = (p[0], p[1], p[2] + bn)
        SP.location, SP.rotation_euler = (.42, 2.62, 1.12 + .10 * math.sin(6 * t)), (0, -.6 + .2 * math.sin(6 * t), 0)
        EG.rotation_euler = (0, .05 * math.sin(4 * t), 1.5 * u)
        c.put(t, (2.15, 3.75, 0), .10, 0, 0, look=(-.4, -.2), wide=.35, turn=.2, nod=-.10)
        bpy.context.view_layer.update()
        MN.location = c.H.matrix_world @ Vector((-.36, -.05, -.20))
        MN.rotation_euler = (0, .15 * math.sin(6 * t), .15)
        dolly(u, (-.75, -.70, 1.45), (.40, -.35, 1.30), (.20, 3.0, 1.05), (.12, 3.0, 1.05), 25, (-.04, .05))
        return {}
    return anim


def s_layers(S, T):
    """We sink through the ground like in a lift: layer under layer, red, ochre, brown, a tooth, a shell, a footprint; in each a brass counter turns; at the bottom, in its own small lamplight, the nest: 75 million."""
    P.air("dus42", .9, (0, 3, 1))
    r = np.random.default_rng(5)
    a, c = np.meshgrid(np.linspace(-6, 6, 90), np.linspace(0, 1, 12))
    CO_ = ((.52, .20, .055), (.62, .36, .12), (.34, .125, .045), (.56, .27, .085), (.26, .115, .050), (.48, .20, .070), (.38, .20, .080), (.20, .080, .035))
    for i, q in enumerate(CO_):
        z0 = 2.0 - .95 * i
        w = lambda s_: .10 * np.sin(1.1 * a + 2.1 * s_) + .05 * np.sin(3.1 * a + s_)
        zt, zb = z0 + w(i), z0 - .95 + w(i + 1)
        y = 4.6 + .10 * (i % 2) + .10 * np.sin(5 * a + 3 * c + i) * .4
        K.mesh("lay", np.stack([a, y, zt * (1 - c) + zb * c], -1).reshape(-1, 3), OK.grid(90, 12), K.pbr("e_la%d" % i, q, .95, bump=1., bscale=7, col2=tuple(1.35 * v for v in q), cscale=1.5), None)
        for k in range(6):
            ball(K.pbr("e_peb", (.60, .46, .24), .9, bump=1., bscale=9), None, (r.uniform(-3, 3), 4.55, z0 - .5 + r.uniform(-.3, .3)), tuple(r.uniform(.03, .09, 3)))
    bo = K.pbr("v_bon", (.66, .52, .27), .7, bump=.8, bscale=18)
    V.lathe("tth", [(0, 0), (.06, .10), (.10, .28), (.07, .40)], bo, None, n=30, sx=.6).location = (-1.15, 4.42, .35)
    g = np.linspace(0, 5 * PI, 60)
    K.tube("amm", [(1.05 + .030 * q * math.cos(q), 4.42, -1.25 + .030 * q * math.sin(q)) for q in g], .065, bo, None, [.25 + .75 * i / 59 for i in range(60)])
    for i in range(3):
        K.tube("ftp", [(-1.3 + .0, 4.42, -2.75), (-1.3 + .24 * math.sin(.6 * (i - 1)), 4.42, -2.75 + .30 * math.cos(.6 * (i - 1)))], .05, S0.INK(), None, [1.2, .5])
    NS = Nest((0, 4.05, -5.15), 14, .46, 1.05, 2, m=K.pbr("e_ste", (.50, .27, .105), .8, bump=1., bscale=16, col2=(.38, .20, .080), cscale=3.))
    NS.E.rotation_euler = (.35, 0, 0)
    NM = [S0.num("%d" % n, .42, None, (.0, 4.25, z_)) for n, z_ in ((10, .75), (30, -1.05), (50, -2.75), (75, -4.25))]
    b, z = S0.burghi(), S0.ziad()
    LF = K.empty("lft", (0, 0, 0))
    hb(S0.WALN(0), LF, (0, 0, -.03), (.95, .42, .03), bevel=.01)
    for s in (-1, 1):
        K.tube("rop", [(s * .9, 0, 0), (s * .9, 0, 7.5)], .014, U.SAFF(), LF)
    KL = K.light("AREA", (0, .5, 2), 170, (1, .82, .54), 1.6, (0, 4.2, 1))
    KL.visible_glossy = False
    LP = K.light("POINT", (0, 3.2, 0), 34, (1, .74, .40), .15)
    LP.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .02, .78))
        z0 = lerp(1.0, -5.0, k)
        LF.location = (0, 3.3, z0 - .55)
        sw = .03 * math.sin(3 * t)
        LF.rotation_euler = (0, sw, 0)
        LP.location.z, KL.location.z = z0 + .8, z0 + 1.6
        bu(T, t, lt, b, .50, 3.3, -.25, z=z0 - .55, look=(-.5, -.3 + .5 * math.sin(2 * t)), wide=.8 + .4 * k, brow=.8, tilt=sw * 2, arms=(1.2, 1.5), blink=lt - 1.)
        z.location = (-.52, 3.3, z0 - .55)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.62, -.10, 1.42, -.6, .4), ease(seg(u, .05, .2)), yaw=.35, brows=.6, tilt=sw * 2, blink=lt - .7)
        b.scale = (.72,) * 3
        for o in NM:
            o.location.x = -2.05 + .06 * math.sin(2 * t)
        dolly(u, (.45, -1.10, z0 + .45), (-.25, -.85, z0 + .50), (.0, 4.0, z0 + .30), (.0, 4.0, z0 + .10), 23, (.03, -.03))
        return {}
    return anim


def s_spoon(S, T):
    """Very close: the spoon hangs over the old egg; Burghi's eye beside it; he lays the spoon down, takes the napkin off, puts the egg back on its bed of sand, and tucks it in with the napkin."""
    S0.gobi(1.05, flat=8, tgt=(0, 2.4, .5))
    b = S0.burghi(visor=False)
    st = K.pbr("e_ste", (.50, .27, .105), .8, bump=1., bscale=16, col2=(.38, .20, .080), cscale=3.)
    EG = egg(None, (0, 2.0, .3), 2.6, (0, 0, 0), 0, st)
    NS = Nest((0.05, 2.25, -.03), 14, .46, .9, 1, m=st)
    for e in NS.eggs[9:11]:
        e.scale = (.001,) * 3
    a, c = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(-1, 1, 24))
    NK = K.mesh("nap", np.stack([a, c, 0 * a], -1).reshape(-1, 3), OK.grid(24, 24), K.pbr("e_nap", (.74, .60, .34), .95, bump=.3, bscale=60), None)
    keylight(1.05, (0, 2.2, .6))

    def anim(t, lt, u):
        k = ease(seg(u, .20, .58))
        EG.location = (lerp(.05, -.06, k), lerp(1.75, 1.85, k), lerp(.72, .15, k) + .08 * math.sin(PI * k))
        EG.rotation_euler = (0, 1.25 * k, .4 * k)
        n = ease(seg(u, .58, .80))
        zz = lerp(.75, .0, n) + .235 * np.exp(-(a / .52) ** 2 - (c / .42) ** 2) * n + .02 * np.sin(5 * a + 2) * np.cos(4 * c)
        A.put(NK, np.stack([-.06 + .30 * a, 1.85 + .20 * c, zz + .015 if n else zz * 0 - 9], -1).reshape(-1, 3))
        bu(T, t, lt, b, .08, 2.95, -.02, z=-.12, look=(-.1, -.9), wide=1.1 - .4 * n, brow=1., nod=.32, tilt=.08 * math.sin(2 * t), arms=(1.1, 1.1), blink=lt - .5)
        b.rotation_euler.x = .18
        dolly(u, (.25, .25, .95), (-.12, .32, .85), (.03, 2.4, .72), (.0, 2.3, .55), 29, (.04, -.03))
        return {}
    return anim


def s_skeleton(S, T):
    """From above: with every stroke of three brushes more comes out of the red sand: ribs, a spine, two long arms that lie round a ring of eggs, a small skull with a crest; heads with sun hats bend in from all sides."""
    S0.gobi(1.1, flat=9, cliffs=False, tgt=(0, 3, 0))
    S0.Bones((0, 3.0, -.02), 1.25, 0)
    F = [Z.folk(k, p, r, 1.) for k, p, r in (("captain", (-1.55, 3.7, -.45), .9), ("clerk1", (1.6, 3.75, -.45), -.9), ("sailor", (.15, 4.75, -.45), 0))]
    z = S0.ziad()
    a, c = np.meshgrid(np.linspace(-1.7, 1.7, 110), np.linspace(1.6, 4.5, 100))
    SA = K.mesh("sac", np.stack([a, c, 0 * a], -1).reshape(-1, 3), OK.grid(110, 100), bpy.data.objects["san"].data.materials[0], None)
    keylight(1., (0, 3, .2))

    def anim(t, lt, u):
        k = seg(u, .02, .80)
        w = np.clip((k * 1.35 - (.35 * (a + 1.7) / 3.4 + .65 * (c - 1.6) / 2.9) + .10 * np.sin(6 * a) * np.sin(5 * c)) * 6, 0, 1)
        A.put(SA, np.stack([a, c, .30 - .40 * w * np.exp(-((a / 1.35) ** 6 + ((c - 3.05) / 1.25) ** 6)) - .29 * (1 - np.exp(-((a / 1.55) ** 8 + ((c - 3.05) / 1.38) ** 8))) + .008 * np.sin(20 * c + 3 * a)], -1).reshape(-1, 3))
        for i, f in enumerate(F):
            f.pose(t + i, look=((.6, -.6, 0)[i], -.8), wide=.7 + .7 * k, brow=1., yaw=0, nod=.4, tilt=.05 * math.sin(2 * t + i), lean=.25, talk=0, blink=lt - .5 * i, a=(-.20, -.50, .72 + .05 * math.sin(6 * t + i)), b=(.20, -.50, .70), bob=.01)
        z.location = (-1.62, 2.55, -.42)
        zi(T, t, z, (.55, -.55, .60, .3, .1), (-.10, -.50, .70, -.1, .1), 1, yaw=.70, pitch=.45, lean=.18, brows=.9, blink=lt - .7)
        dolly(u, (.45, .85, 2.75), (-.35, .95, 2.95), (.0, 3.08, .10), (.0, 3.10, .05), 25, (.10, -.08))
        return {}
    return anim


def s_caught(S, T):
    """Flash! an old camera on three legs shoots the evidence: Burghi in a police cap stands beside the skeleton that sits up over the dish of eggs, and claps a handcuff round its wrist; the bone falls off."""
    S0.gobi(.85, "dus42", flat=8, tgt=(0, 3, .7))
    b = S0.burghi(visor=False)
    H_ = bpy.data.objects["b_head"]
    V.lathe("pcp", [(.33, .20), (.36, .24), (.42, .38), (.36, .45), (0, .46)], K.pbr("e_pcp", (.040, .085, .045), .8, bump=.3, bscale=40), H_, n=60, sy=1.05)
    ball(S0.INK(), H_, (0, -.33, .225), (.20, .13, .022), (.2, 0, 0))
    ball(GOLD(), H_, (0, -.405, .35), (.055, .015, .060))
    BO = S0.Bones((.55, 3.1, .42), 1.05, 0)
    BO.E.rotation_euler.x = 1.05
    DI = V.lathe("dsh", [(0, .02), (.5, .03), (.72, .10), (.74, .10), (.52, .0), (0, 0)], O.BRASS(), None, n=70)
    DI.location = (.55, 2.95, .10)
    CF = [ring(IRON(), None, (0, 0, 0), .075, .016, (PI / 2, 0, 0)) for _ in range(2)]
    CA = K.empty("cam", (-1.75, 2.35, 0))
    for g in (0, 2.1, 4.2):
        K.tube("cam", [(0, 0, 1.02), (.34 * math.cos(g), .34 * math.sin(g), 0)], .018, S0.WALN(1), CA)
    CA.rotation_euler.z = .8
    hb(S0.WALN(0), CA, (0, 0, 1.18), (.17, .15, .16), bevel=.012)
    cyl(O.BRASS(), CA, (.24, 0, 1.18), .075, .16, (0, PI / 2, 0))
    ball(mat("e_clt", (.030, .035, .025), .95), CA, (-.22, 0, 1.15), (.22, .20, .26))
    FL = K.light("AREA", (-1.4, 1.6, 1.8), 0, (1, .88, .62), .5, (.4, 3.1, .8))
    FL.visible_glossy = False
    FP = ball(glow("e_fls", (1, .74, .34), 1.2), None, (0, 0, -9), .2)
    keylight(.75, (0, 3, .9))

    def anim(t, lt, u):
        fl = sum(math.exp(-26 * (u - q)) for q in (.04, .52) if u > q)
        FL.data.energy = 900 * fl
        FP.location, FP.scale = (-1.75, 2.2, 1.62) if fl > .02 else (0, 0, -9), (.05 + .20 * min(1, fl),) * 3
        k = ease(seg(u, .30, .42))
        BO.E.rotation_euler.z = .03 * math.sin(2 * t)
        bu(T, t, lt, b, lerp(-.72, -.52, k), 2.75, .35, z=.05 * abs(math.sin(8 * t)), look=(.6, -.2), wide=1., brow=-.8, tilt=.06 * math.sin(5 * t), arms=(1.6, lerp(1.0, 1.35, k)), blink=lt - 1.1)
        w = Vector((lerp(-.25, -.10, k), 2.40, lerp(1.0, .80, k)))
        CF[0].location, CF[1].location = w, w + Vector((-.17, 0, .03))
        CF[0].scale = CF[1].scale = (1.2,) * 3
        dolly(u, (.55, -.75, 1.0), (-.10, -.45, 1.25), (.02, 3.0, .92), (.05, 3.0, .85), 25, (.05, -.05))
        return {}
    return anim


def s_ten(S, T):
    """Between the stone skull and the stone egg stands Burghi, squeezed in and no higher than a matchbox, holds up his arms: here! Ziad's great hand sets a brass ruler beside him; 10."""
    S0.gobi(1.05, flat=8, cliffs=False, tgt=(0, 2.2, .6))
    m = K.pbr("v_bon", (.66, .52, .27), .7, bump=.8, bscale=8, col2=(.50, .36, .16), cscale=1.4)
    SK = K.empty("skl", (.40, 2.75, 1.68))
    SK.scale = (3.4,) * 3
    SK.rotation_euler = (0, 0, PI)
    ball(m, SK, (0, 0, 0), (.115 * 1.3, .10, .085))
    ball(S0.INK(), SK, (-.02, .082, .012), (.040, .030, .036))
    ball(m, SK, (.16, 0, -.02), (.075, .062, .055))
    ball(m, SK, (.02, .02, -.08), (.13, .07, .022))
    V.lathe("crs", [(0, .13), (.04, .11), (.07, 0)], m, SK, n=20, sy=.4, sx=1.5).location = (.03, 0, .07)
    st = K.pbr("e_ste", (.50, .27, .105), .8, bump=1., bscale=6, col2=(.38, .20, .080), cscale=1.2)
    for i in range(4):
        egg(None, (-1.9 + 1.25 * i, 2.9 + .12 * (i % 2), .10), 6.2, (0, PI / 2 - .1, .2 * math.sin(3 * i)), i, st)
    b = S0.burghi()
    b.scale = (.55,) * 3
    RU = K.empty("rul", (1.30, 2.30, 0))
    hb(O.BRASS(), RU, (0, 0, .95), (.13, .018, .95), bevel=.008)
    for i in range(11):
        hb(S0.INK(), RU, (-.13 + (.05 if i % 5 else .085), -.020, .38 + .098 * i), (.05 if i % 5 else .085, .002, .006), bevel=0)
    N_ = S0.num("10", .34, None, (1.78, 2.25, .95))
    z = S0.ziad()
    keylight(1.1, (0, 2.4, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .12, .34))
        RU.location.z = lerp(2.4, 0, k)
        N_.scale = (max(.001, ease(seg(u, .55, .66))),) * 3
        SK.location.z = 1.66 + .008 * math.sin(2 * t)
        bu(T, t, lt, b, .58, 2.72, .05, z=.37, look=(.4 * math.sin(2 * t), .8), wide=1.1, brow=1.1, tilt=.08 * math.sin(3 * t), arms=(1.95, 1.95), blink=lt - 1.)
        z.location = (-1.55, 3.6, 0)
        zi(T, t, z, (.42, -.50, 1.10, .3, .3), (-.24, -.30, 1.0, -.1, .1), ease(seg(u, .3, .5)), yaw=.35, pitch=.08, brows=.6, blink=lt - .8)
        dolly(u, (.55, -.75, 1.25), (-.15, -.45, 1.05), (.05, 2.7, 1.02), (.12, 2.7, .98), 26, (.04, -.05))
        return {}
    return anim
