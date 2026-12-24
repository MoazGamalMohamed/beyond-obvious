"""FILM 32, scene 10: all the gold of the Earth.

Lines: 0 B I see golden light... there below us! | 1 Z this is the heart of the Earth. a sea of liquid iron | 2 B a sea of iron? these are my family! | 3 Z and in it is nearly all the gold of the Earth! | 4 B all of it?! and I got tired for one fish! | 5 Z and a little of its metals rises to the top. its trace was found in the lava of Hawaii | 6 B then let us sit in Hawaii... with a spoon | 7 Z Burghi! the Moon is not looking at the gold | 8 B and where is it looking then?"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Geographic"), (3, 3, "Göttingen"), (5, 5, "Göttingen")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_shine)), dict(t0=w(1) - .3, f=live(s_heart)), dict(t0=w(2) - .3, f=live(s_family)), dict(t0=w(3) - .3, f=live(s_gold)),
            dict(t0=w(4) - .3, f=live(s_fish)), dict(t0=w(5) - .3, f=live(s_rise)), dict(t0=g(5, .55), f=live(s_lava)), dict(t0=w(6) - .3, f=live(s_spoon)),
            dict(t0=w(7) - .3, f=live(s_notgold)), dict(t0=w(8) - .3, f=live(s_where))]


def deck(loc=(0, 2.4, 0), w=2.6, d=1.7):
    """A black crust that swims on the liquid metal, its rim glows."""
    E = K.empty("dck", loc)
    n = 70
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 26))
    f = 1 + .16 * np.sin(3 * a + 1) + .09 * np.sin(7 * a) + .05 * np.sin(13 * a + 2)
    z = np.where(r > .93, -.22, .04 * CO.noise(3 * r * np.cos(a), 3 * r * np.sin(a), 3))
    K.mesh("dck", np.stack([w / 2 * r * f * np.cos(a), d / 2 * r * f * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, 26), K.pbr("t_crs", (.055, .024, .013), .75, bump=1.4, bscale=6, col2=(.13, .050, .020), cscale=2.4), E)
    K.tube("dcr", [(w / 2 * 1.0 * (1 + .16 * math.sin(3 * q + 1) + .09 * math.sin(7 * q) + .05 * math.sin(13 * q + 2)) * math.cos(q), d / 2 * (1 + .16 * math.sin(3 * q + 1) + .09 * math.sin(7 * q) + .05 * math.sin(13 * q + 2)) * math.sin(q), -.10) for q in np.linspace(0, 2 * PI, 90)], .03, glow("t_crg", (1, .26, .0), .38), E)
    return E


def key(tgt=(0, 2.4, 1), k=1.):
    K.light("AREA", (-2.4, -1.8, 3.0), 110 * k, (1, .84, .58), 1.2, tgt).visible_glossy = False
    K.light("AREA", (2.4, .2, .3), 80 * k, (1, .56, .14), 1.4, tgt).visible_glossy = False


def roof(k=1.):
    """The lower side of the mantle: a dark red ceiling with hanging drops."""
    n, m = 150, 90
    x, y = np.meshgrid(np.linspace(-16, 16, n), np.linspace(1, 40, m))
    h = 6.2 + 1.0 * CO.noise(.35 * x, .30 * y, 4) - 1.5 * np.clip(CO.noise(.8 * x, .7 * y, 9) - .35, 0, 1) ** 1. - .03 * (y - 8)
    K.mesh("rof", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(n, m), H.GARNET(), None)
    K.light("AREA", (0, 8, .4), 600 * k, (1, .50, .12), 6., (0, 12, 7)).visible_glossy = False


def s_shine(S, T):
    """Golden light: seen from the pot downwards: three heads at the rim, below them a chimney of dark rock and at its end a disc of living gold that grows and grows."""
    H.under((.020, .012, .006))
    tb = H.tube(3.0, 14, H.GARNET(), 5, .30, c=(0, 0))
    m_ = K.pbr("t_mol", (.46, .075, .006), .14, coat=1., bump=.22, bscale=1.5, col2=(.95, .42, .035), cscale=.55, emit=(1, .24, .012), es=.14)
    d = cyl(glow("t_dsc", (1, .36, .0), .55), None, (0, 0, 0), 3.4, .02)
    p = H.Pod(.80)
    z = H.ziad((0, 0, 0), PI - .35)
    b = H.burghi()
    m = H.Moon(.20)
    K.light("AREA", (-1.5, -1.0, 5.0), 150, (1, .84, .58), 1.0, (0, 0, 1)).visible_glossy = False
    l = K.light("POINT", (0, 0, -7), 900, (1, .55, .12), 1.5)
    l.visible_glossy = False

    def anim(t, lt, u):
        tb(.9 * t)
        zz = 0
        d.location.z = lerp(-14, -5.0, ease(u))
        l.location.z = d.location.z + 1.4
        p.set(t, (0, 0, zz), 8, (.05 * math.sin(2 * t), .05 * math.sin(1.7 * t)), .5, .2 * math.sin(t), 0)
        p.L.location.z = 30                                          # no roof: we look in from above
        c = p.at(-.34, .1)
        z.location = c
        zi(T, t, z, (.40, -.50, 1.05, .1, .4), (-.40, -.50, 1.05, .1, .4), 1, yaw=0, pitch=.5, brows=1, blink=lt - 1.)
        c = p.at(.40, .1)
        bu(T, t, lt, b, c[0], c[1], PI + .3, z=c[2], look=(0, -.9), wide=1.2, brow=1, nod=.3, arms=(2.2, 2.4), blink=lt - .8)
        m.set(t, (.05, -.98, 1.02), (0, -.6), 1.2, lt - 1.2, 0, .3)
        a = lerp(-.4, .5, u)
        cam((2.9 * math.sin(a), 2.0 * math.cos(a) + .3, lerp(3.9, 3.3, u)), (0, -.35, -.4), 21, roll=.12 - .24 * u)
        return {}
    return anim


def s_heart(S, T):
    """The heart of the Earth: a sea without a shore: thick golden iron waves under a dark red ceiling; the pot, tiny, comes out of the ceiling; bubbles burst slowly."""
    o = H.goldsea((-3.5, 60), -.3, 1.)
    roof()
    p = H.Pod(.55)
    BB = [ball(K.pbr("t_mol", (.46, .075, .006), .14), None, (0, 0, -3), .3) for _ in range(9)]
    q = random.Random(2)
    PB = [(q.uniform(-6, 6), q.uniform(5, 16), q.random(), q.uniform(.25, .8)) for _ in BB]
    key((0, 7, 2), 2.5)

    def anim(t, lt, u):
        o.set(.45 * t, .55)
        p.set(t, (lerp(.5, .1, u), 8, lerp(5.6, 2.6, ease(u)) + .03 * math.sin(2 * t)), 8, (0, .05 * math.sin(2 * t)), .5)
        for b, (x, y, f, r) in zip(BB, PB):
            a = (f + .35 * t) % 1
            s = r * min(1, 2.2 * a) * (a < .85)
            b.location = (x, y, -.35 + .25 * a)
            b.scale = (max(.001, s), max(.001, s), max(.001, .75 * s))
        dolly(u, (-1.5, -2.2, 2.7), (.7, -1.0, 1.7), (0, 8, 2.6), (0, 8, 1.9), 19, (-.06, .05))
        return {}
    return anim


def s_family(S, T):
    """These are my family: Burghi on the crust spreads his arms: out of the metal rise shiny iron figures like himself, they bow; one gives him a claw: it drips."""
    o = H.goldsea((-3.5, 60), -.3, 1.)
    roof()
    deck((-.45, 2.2, 0), 2.0, 1.3)
    b = H.burghi()
    g = K.pbr("t_figs", (.55, .15, .014), .12, coat=1., metal=1., col2=(.95, .48, .06), cscale=.8, emit=(1, .30, .02), es=.10)
    F = []
    for i in range(4):
        e = K.empty("fam", (0, 0, 0))
        ball(g, e, (0, 0, .30), (.25, .23, .24))
        ball(g, e, (0, 0, .82), (.29, .25, .23))
        K.tube("fam", [(0, 0, .5), (0, 0, .66)], .05, g, e)
        K.tube("fam", [(0, 0, -.5), (0, 0, .1)], .16, g, e, [2.2, .6])
        for s in (-1, 1):
            K.tube("fam", [(s * .22, 0, .36), (s * .42, -.10, .42), (s * .50, -.18, .62)], .045, g, e, [1, .8, 1.3])
            ball(glow("t_fey", (1, .80, .40), 2.5), e, (s * .10, -.235, .86), (.045, .02, .055))
        F.append(e)
    key((-.3, 2.3, .8))

    def anim(t, lt, u):
        o.set(.45 * t, .25)
        for i, e in enumerate(F):
            k = ease(seg(u, .06 + .08 * i, .32 + .08 * i))
            e.location = ((1.05, 1.85, -1.75, .35)[i], (2.9, 4.2, 3.9, 4.8)[i], lerp(-1.4, -.12, k))
            n = math.sin(PI * seg(u, .50 + .05 * i, .75 + .05 * i))
            e.rotation_euler = (.55 * n, .05 * math.sin(3 * t + i), (-.5, -.4, .4, 0)[i])
            e.scale = (1, 1, 1 + .06 * math.sin(4 * t + i))
        bu(T, t, lt, b, -.45, 2.15, .4, z=.02 + .05 * abs(math.sin(7 * t)), look=(.7, 0), wide=1.1, brow=1, tilt=.08 * math.sin(5 * t), arms=(2.2 + .2 * math.sin(6 * t), 2.0 + .2 * math.sin(6 * t)), blink=lt - .9)
        dolly(u, (-.45, -1.8, 1.1), (.40, -1.75, 1.35), (.0, 2.6, .80), (.10, 2.6, .80), 21, (-.05, .05))
        return {}
    return anim


def s_gold(S, T):
    """Nearly all gold of the Earth: coins, cups, crowns swim in the thick swell and melt like butter; Ziad on the crust lets a gold thread run from a ladle into the sea."""
    o = H.goldsea((-3.5, 60), -.3, 1.05)
    roof()
    deck((-.6, 2.4, 0), 2.1, 1.4)
    z = H.ziad((-.62, 2.4, .02), .5)
    q = random.Random(7)
    L = []
    gd = U.GOLD()
    for i in range(46):
        e = K.empty("trs", (0, 0, 0))
        c = i % 6
        if c == 0:
            V.lathe("trs", [(.12, 0), (.03, .03), (.03, .14), (.13, .20), (.15, .36), (.13, .36), (0, .20)], gd, e, n=40)
        elif c == 1:
            for j in range(8):
                a = 2 * PI * j / 8
                K.prim("cone", "trs", gd, e, loc=(.17 * math.cos(a), .17 * math.sin(a), .12), radius1=.05, radius2=0, depth=.16, vertices=4)
            ring(gd, e, (0, 0, .03), .17, .035)
        else:
            cyl(gd, e, (0, 0, 0), .11, .025)
        L.append((e, q.uniform(-4.5, 4.5), q.uniform(3.8, 11), q.uniform(0, 6), q.uniform(.8, 1.4)))
    ld = K.empty("ldl", (0, 0, 0))
    K.tube("ldl", [(0, 0, 0), (-.25, .1, .12), (-.5, .2, .30)], .018, O.WOOD(1), ld)
    ball(H.COPPER(), ld, s=(.10, .10, .07))
    st = cyl(glow("t_thr", (1, .42, .02), .6), None, (0, 0, 0), .018, 1., (0, 0, 0), 20, 0)
    key((-.4, 2.6, 1))

    def anim(t, lt, u):
        o.set(.45 * t, .4)
        for e, x, y, w, s in L:
            m = seg(u, .25 + .1 * math.sin(w), 1.1)
            e.location = (x + .1 * math.sin(t + w), y, o.at(x, y) - .06 - .10 * m)
            e.rotation_euler = (.6 * math.sin(.9 * t + w), .5 * math.cos(1.1 * t + w), w)
            e.scale = (s * (1 + .35 * m), s * (1 + .35 * m), s * (1 - .75 * m))
        zi(T, t, z, (.50, -.30, 1.28, .1, .3), RR, 1, yaw=.55, pitch=.12, brows=.8, blink=lt - 1.)
        ld.location = (.10, 1.95, 1.22 + .02 * math.sin(2 * t))
        ld.rotation_euler = (0, .35, 0)
        k = seg(u, .1, .3)
        st.scale = (1, 1, max(.001, 1.42 * k))
        st.location = (.20, 1.93, 1.17 - .71 * k)
        dolly(u, (.9, -1.8, 1.5), (.25, -1.9, 1.75), (.05, 3, .92), (.10, 3, .85), 21, (.05, -.05))
        return {}
    return anim


def s_fish(S, T):
    """And I got tired for one fish: Burghi fishes in the gold: he pulls with all his might; out comes a tiny solid gold fish on the hook; he compares it with a wet newspaper fish in his bag."""
    o = H.goldsea((-3.5, 60), -.3, 1.)
    roof(.8)
    deck((-.5, 2.2, 0), 1.9, 1.3)
    b = H.burghi()
    rod = K.empty("rod", (0, 0, 0))
    K.tube("rod", [(0, 0, 0), (.45, 0, .42), (1.05, 0, .62)], .016, O.WOOD(1), rod, [1.4, 1, .5])
    ln = cyl(U.CREAM(), None, (0, 0, 0), .005, 1., (0, 0, 0), 8, 0)
    F = K.empty("fsh", (0, 0, 0))
    gd = U.GOLD()
    ball(gd, F, s=(.17, .05, .09))
    K.mesh("fsh", [(.14, 0, 0), (.27, 0, .10), (.23, 0, 0), (.27, 0, -.10)], [(0, 1, 2, 3)], gd, F, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.mesh("fsh", [(-.06, 0, .08), (.02, 0, .15), (.08, 0, .07)], [(0, 1, 2)], gd, F, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    for s in (-1, 1):
        ball(O.INK(), F, (-.10, s * .045, .02), .014)
    key((-.3, 2.3, .9))
    D = W.Dots(60, (1, .45, .03), .7, "drp")
    q = np.random.default_rng(5).random((60, 3))

    def anim(t, lt, u):
        o.set(.45 * t, .3)
        k = ease(seg(u, .38, .50))
        pl = (1 - k) * .5 * math.sin(9 * t)
        bu(T, t, lt, b, -.62 - .08 * abs(pl), 2.15, .5, z=.02, look=(.7, -.6 + .7 * k), wide=1. + .2 * k, brow=1 - 1.6 * k, tilt=-.14 * (1 - k) - .05 * pl, arms=(1.2, 1.5 + .2 * pl), blink=lt - 1.1)
        rod.location = (-.20, 1.85, .95)
        rod.rotation_euler = (0, .30 * (1 - k) + .08 * pl - .15 * k, 0)
        a = rod.rotation_euler.y
        tip = (-.20 + 1.05 * math.cos(a) + .62 * math.sin(a), 1.85, .95 - 1.05 * math.sin(a) + .62 * math.cos(a))
        le = lerp(tip[2] + .35, .55, k)
        ln.location, ln.scale = (tip[0], 1.85, tip[2] - le / 2), (1, 1, le)
        F.location = (tip[0], 1.85, tip[2] - le - .12)
        F.rotation_euler = (0, 1.2 + .3 * math.sin(11 * t) * k, .3 * math.sin(3 * t))
        c = np.clip((3 * (u - .40) - .3 * q[:, 0]) * 2.5, 0, 1)
        D.set(np.stack([tip[0] + .5 * (q[:, 1] - .5) * c, 1.85 + .3 * (q[:, 2] - .5), .1 + 2.6 * c * (1 - c) * (.4 + q[:, 0])], -1), .018 * (c > 0) * (c < 1))
        dolly(u, (.55, -1.5, 1.05), (.0, -1.4, 1.30), (.0, 2.1, .85), (.0, 2.1, 1.0), 21, (-.05, .05))
        return {}
    return anim


def s_rise(S, T):
    """A little of its metals rises: a thin hot stream goes up from the golden sea like smoke from a candle, glitters, through the garnet and the green, all the way up; the camera climbs with one grain of gold with tiny arms... no: grain."""
    H.under((.022, .012, .006))
    n, k = 170, 300
    x, z_ = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-2, 24, k))
    f = CO.noise(.8 * x, .5 * z_, 4)
    o = K.mesh("wal", np.stack([x, 5.4 + .5 * f + .10 * x ** 2 * 0 - .05 * x ** 2, z_], -1).reshape(-1, 3), OK.grid(n, k), H.CE.vcol("t_ris", .85, 1.3, 6), None)
    v = np.clip((z_ + 2) / 26, 0, 1)[..., None]
    c = np.array((.26, .070, .020)) * np.clip(1 - 2.2 * v, 0, 1) + np.array((.075, .130, .032)) * np.clip(1 - np.abs(v - .60) * 3, 0, 1) + np.array((.20, .12, .035)) * np.clip(4 * v - 3, 0, 1) + .012
    H.CE.paint(o, np.clip(c * (1 + .5 * f)[..., None], .004, 1).reshape(-1, 3))
    st = K.tube("plm", [(.34 * math.sin(.9 * q) + .12 * math.sin(2.3 * q), 4.1, q) for q in np.linspace(-2, 24, 70)], .28, K.pbr("t_plm", (.62, .15, .012), .4, coat=.8, bump=.6, bscale=3, col2=(.92, .40, .05), cscale=1.2, emit=(1, .28, .015), es=.5), None, [1.8, 1, .8, .7, .7])
    D = W.Dots(240, (1, .84, .36), 4., "gr")
    q = np.random.default_rng(3).random((240, 4))
    G1 = K.empty("grn", (0, 0, 0))
    o1 = K.prim("ico_sphere", "grn", U.GOLD(), G1, subdivisions=2, radius=.13)
    ey = H.Eyes(G1, .125, .30, .40, .15, O.INK())
    L = K.light("AREA", (-2, .2, 1), 150, (1, .84, .58), 1.4, (0, 4.5, 1))
    L.visible_glossy = False

    def anim(t, lt, u):
        h = lerp(.2, 19.5, ease(u))
        z0 = (q[:, 0] * 26 + 2.2 * t) % 26 - 2
        cx = .34 * np.sin(.9 * z0) + .12 * np.sin(2.3 * z0)
        a = 6.28 * q[:, 1] + 1.5 * t
        r = .34 + .22 * q[:, 2]
        D.set(np.stack([cx + r * np.cos(a), 4.0 + r * np.sin(a), z0], -1), .012 + .016 * q[:, 3])
        G1.location = (.34 * math.sin(.9 * h) + .12 * math.sin(2.3 * h) + .16 * math.sin(3 * t), 3.45, h + .1)
        G1.rotation_euler = (0, .4 * math.sin(4 * t), .3 * math.sin(2 * t))
        ey.set((.2 * math.sin(3 * t), .8), 1.2, lt - 1.)
        L.location.z = h + 1.8
        cam((.9 * math.sin(2.6 * u - 1), -.55, h - .55), (.15, 4, h + .25), 23, roll=.09 * math.sin(3 * u))
        return {}
    return anim


def s_lava(S, T):
    """Trace found in the lava of Hawaii: a night-green coast with palms, a rope of lava runs into the teal sea, steam; scientist's tongs hold a black stone, a hand lens shows a golden twinkle; Ziad."""
    P.air("har31", .9)
    oc = U.Ocean(None, (-30, 30), (3.8, 70), (150, 130), -.12, 0)
    n, m = 160, 110
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-3, 6.2, m))
    h = .18 * CO.noise(1.1 * x, 1.1 * y, 4) - 1.2 * np.clip((y - 3.4 + .5 * np.sin(x)) / 2, 0, 1) + 1.6 * np.clip((x - 1.8) / 5, 0, 1) ** 1.2
    K.mesh("hwi", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("t_hwi", (.030, .022, .017), .7, bump=1.5, bscale=5, col2=(.075, .045, .028), cscale=1.4, coat=.4), None)
    pts = [(4.6 - .55 * i + .25 * math.sin(1.5 * i), 3.9 - .06 * i, 1.35 * (1 - i / 6.) ** 1.2 + .02) for i in range(7)]
    lv = K.tube("lva", pts, .17, K.pbr("t_lva", (.55, .10, .008), .5, coat=.6, bump=.8, bscale=5, col2=(.10, .030, .012), cscale=4, emit=(1, .16, .0), es=.30), None, [1, 1.3, .9, 1.2, 1, 1.4, 1.2])
    ST = W.Dots(120, (.60, .50, .38), .12, "stm")
    q = np.random.default_rng(3).random((120, 4))
    for i, (a, b, s) in enumerate(((-3.2, 3.0, 1.1), (-2.5, 3.4, .9), (3.4, 5.2, 1.3))):
        e = K.empty("plm", (a, b, 0))
        e.scale = (s,) * 3
        K.tube("plm", [(0, 0, -.2), (.10, 0, .9), (.34, 0, 1.9)], .055, O.WOOD(1), e, [1.4, .9, .7])
        for j in range(9):
            g = 2 * PI * j / 9
            K.tube("plf", [(.34, 0, 1.9), (.34 + .45 * math.cos(g), .45 * math.sin(g), 2.10), (.34 + .85 * math.cos(g), .85 * math.sin(g), 1.72)], .05, mat("t_plf", (.050, .17, .045), .7), e, [.6, 1.3, .2])
    z = H.ziad((-.65, 1.9, .05), .35)
    s_ = K.empty("sto", (0, 0, 0))
    ro = K.prim("ico_sphere", "sto", K.pbr("t_hwi", (.030, .022, .017), .7), s_, subdivisions=4, radius=.17)
    for v in ro.data.vertices:
        v.co = v.co * (1 + .10 * math.sin(17 * v.co.x + 2) + .08 * math.sin(21 * v.co.z + 13 * v.co.y))
    TW = W.Dots(16, (1, .80, .30), 6., "twk")
    kk = np.random.default_rng(6).normal(size=(16, 3))
    kk[:, 1] = -np.abs(kk[:, 1])
    kk /= np.linalg.norm(kk, axis=1)[:, None]
    K.light("AREA", (-2.0, -1.4, 2.6), 100, (1, .84, .58), 1.2, (-.2, 2, 1.)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .06)
        zi(T, t, z, (.44, -.44, 1.34, .1, .3), RR, 1, yaw=.40, pitch=.02, brows=.8, blink=lt - 1.)
        s_.location, s_.rotation_euler = (.03, 1.42, 1.52), (.1, .15 * math.sin(2 * t), 0)
        TW.set(np.array((.03, 1.42, 1.52)) + .180 * kk, .010 * np.abs(np.sin(3 * t + np.arange(16) * 1.7)) ** 3 + .001)
        a = (q[:, 0] + .4 * t) % 1
        ST.set(np.stack([1.3 + .7 * (q[:, 1] - .5) * (1 + 2 * a) - .8 * a, 3.6 + .4 * q[:, 2], 2.2 * a], -1), .05 * a * (1 - a) * 2.2 * (.5 + q[:, 3]))
        dolly(u, (.75, -1.2, 1.35), (.25, -.75, 1.50), (.0, 2.2, 1.25), (.05, 2.0, 1.40), 22, (.05, -.05))
        return {}
    return anim


def s_spoon(S, T):
    """Let us sit in Hawaii with a spoon: Burghi in a deck chair at the lava rope with a napkin, sun glasses and a spoon as long as himself held into the... spoon melts and droops like a flower."""
    P.air("har31", 1.)
    oc = U.Ocean(None, (-30, 30), (4.2, 70), (150, 130), -.10, 0)
    x, y = np.meshgrid(np.linspace(-9, 9, 130), np.linspace(-3, 6.4, 90))
    h = .06 * CO.noise(1.1 * x, 1.1 * y, 4) - 1.2 * np.clip((y - 3.8 + .4 * np.sin(x)) / 2, 0, 1)
    K.mesh("bch", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(130, 90), K.pbr("t_snd", (.42, .27, .10), .95, bump=.8, bscale=14, col2=(.30, .18, .065), cscale=1.5), None)
    K.tube("lva", [(3.4, 3.6, .5), (2.2, 2.9, .12), (1.3, 2.4, .04), (.85, 2.0, .02)], .14, K.pbr("t_lva", (.55, .10, .008), .5, coat=.6, bump=.8, bscale=5, col2=(.10, .030, .012), cscale=4, emit=(1, .16, .0), es=.30), None, [1, 1.3, 1, 1.5])
    b = H.burghi()
    for s in (-1, 1):
        K.tube("chr", [(-.75 + .28 * s, 1.9, .02), (-.75 + .28 * s, 2.35, .55), (-.75 + .28 * s, 2.62, 1.0)], .025, O.WOOD(1))
        K.tube("chr", [(-.75 + .28 * s, 2.6, .02), (-.75 + .28 * s, 2.0, .42)], .025, O.WOOD(1))
    n = 20
    a, c = np.meshgrid(np.linspace(-.28, .28, 8), np.linspace(0, 1, n))
    K.mesh("cht", np.stack([-.75 + a, 2.0 + .62 * c, .40 + .60 * c - .16 * np.sin(PI * c)], -1).reshape(-1, 3), OK.grid(8, n), U.SAFF(), None)
    SG = K.empty("sgl", (0, 0, 0))
    sp = [ball(H.COPPER(), None, (0, 0, 0), .026) for _ in range(26)]
    bw = ball(H.COPPER(), None, (0, 0, 0), (.10, .07, .035))
    um = K.empty("umb", (-1.45, 2.7, 0))
    K.tube("umb", [(0, 0, 0), (.05, 0, 2.05)], .022, O.WOOD(1), um)
    for i in range(12):
        g0, g1 = 2 * PI * i / 12, 2 * PI * (i + 1) / 12
        K.mesh("umb", [(.05, 0, 2.15), (.05 + .85 * math.cos(g0), .85 * math.sin(g0), 1.80), (.05 + .85 * math.cos(g1), .85 * math.sin(g1), 1.80)], [(0, 1, 2)], U.TERRA() if i % 2 else U.CREAM(), um, smooth=False)
    K.light("AREA", (-2.0, -1.4, 2.6), 100, (1, .84, .58), 1.2, (-.2, 2, .8)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .06)
        bu(T, t, lt, b, -.72, 2.05, .4, z=.20, look=(.7, -.5 * seg(u, .5, .6)), wide=.55 + .7 * seg(u, .55, .62), brow=.4, tilt=-.10, nod=-.12, arms=(1.2, 1.5), blink=lt - .9)
        k = ease(seg(u, .35, .85))
        P0 = np.array((-.36, 1.76, .98))
        for i, o in enumerate(sp):
            v = i / 25
            an = lerp(.22, .22 - 2.0 * k * v ** 2, 1)
            if i == 0:
                q = P0.copy()
            else:
                q = q + np.array((math.cos(an), .0, math.sin(an))) * .040
            o.location = tuple(q)
        bw.location, bw.rotation_euler = (q[0] + .08 * math.cos(an), 1.76, q[2] + .08 * math.sin(an)), (0, -an, 0)
        dolly(u, (.55, -1.35, 1.15), (-.10, -1.35, 1.0), (-.10, 2.2, .85), (-.05, 2.2, .80), 21, (-.05, .05))
        return {}
    return anim


def s_notgold(S, T):
    """The Moon is not looking at the gold: on the crust: gold light from the left; the Moon has turned its back to it, small and still at the very rim of the crust; Ziad notices, lowers his ladle."""
    o = H.goldsea((-3.5, 60), -.3, .9)
    roof(.7)
    deck((0, 2.4, 0), 3.2, 1.6)
    z = H.ziad((-.70, 2.4, .02), .5)
    m = H.Moon(.27)
    key((0, 2.4, .8))

    def anim(t, lt, u):
        o.set(.45 * t, .3)
        zi(T, t, z, (.44, -.28, 1.12, .1, .7), RR, 1, yaw=.55, pitch=.16, brows=.8, blink=lt - 1.1)
        m.set(t, (.62, 2.0, .30), (.7, .45), 1.1, lt - .9, .25, .35, yaw=lerp(.0, .45, ease(seg(u, .1, .5))))
        dolly(u, (.70, -1.45, .95), (.25, -1.05, .85), (-.05, 2.3, .85), (.10, 2.2, .68), 21, (.05, -.04))
        return {}
    return anim


def s_where(S, T):
    """Where is it looking then? From behind the Moon: beyond the gold sea stands a dark mountain wall, as wide as the world; Burghi comes into the picture, his jaw drops; in the wall something moves slowly up and down."""
    o = H.goldsea((-3.5, 60), -.3, .7)
    g = H.Giant(26, 1.25, ground=False)
    g.E.location.z = -1.4
    K.light("AREA", (-9, 8, 9), 1500, (1, .74, .40), 5., (0, 24, 6)).visible_glossy = False
    K.light("AREA", (0, 18, .2), 900, (1, .46, .10), 6., (0, 26, 7)).visible_glossy = False
    deck((0, 1.6, -.02), 3.4, 1.5)
    m = H.Moon(.26)
    b = H.burghi()
    K.light("AREA", (-2.2, -1.6, 2.6), 60, (1, .84, .58), 1.2, (0, 1.6, .7)).visible_glossy = False

    def anim(t, lt, u):
        o.set(.45 * t, .3)
        g.set(1.6 * t, 1.6)
        m.set(t, (.55, 1.45, .28), (0, .4), 1, 9, 0, .4, yaw=PI - .25)
        x = lerp(-1.6, -.35, ease(seg(u, 0, .35)))
        bu(T, t, lt, b, x, 1.6, PI - .5 if u > .42 else lerp(.6, PI - .5, seg(u, .30, .42)), z=.02, look=(.3, .4), wide=1.3, brow=1, nod=-.10, arms=(1. + .5 * seg(u, .4, .5), 1. + .5 * seg(u, .4, .5)), blink=9)
        dolly(u, (.35, -3.0, 1.0), (.05, -2.3, 1.2), (.0, 6, 1.5), (.0, 8, 2.6), 21, (.03, -.04))
        return {}
    return anim
