"""FILM 29, scene 6: an Earth without a tree; Sir Alga; the first ingredient is fresh uranium.

Lines: 0 B where are the trees? where are the people? where are the restaurants? | 1 Z none of that yet; the greatest personality here is... an alga | 2 B good morning, Sir Alga | 3 Z first ingredient in the recipe: fresh uranium | 4 B does uranium go bad? | 5 Z yes! its raisins disappear by themselves, little by little | 6 B and how much was in it in those days? | 7 Z three in every hundred; and today less than one! | 8 B a rich cake! where is my spoon?"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_years)), dict(t0=w(0) - .3, f=live(s_empty)), dict(t0=w(1) - .3, f=live(s_nothing)), dict(t0=g(1, .55), f=live(s_alga)), dict(t0=w(2) - .3, f=live(s_morning)), dict(t0=w(3) - .3, f=live(s_fresh)),
            dict(t0=w(4) - .3, f=live(s_bad)), dict(t0=w(5) - .3, f=live(s_fade)), dict(t0=w(6) - .3, f=live(s_how)), dict(t0=w(7) - .3, f=live(s_three)), dict(t0=w(8) - .3, f=live(s_spoon))]


def oldearth(k=1., look="dusk27", tgt=(0, 3, 1.), z=-.32, shore=2.6, hills=18):
    """Two billion years ago: a shore of bare rust rock, jade water, copper hills, not one leaf. Returns the sea."""
    P.air(look, 1.0 * k, tgt)
    m = K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4, col2=(.24, .10, .035), cscale=2)
    a, b_ = np.meshgrid(np.linspace(-14, 14, 170), np.linspace(-5, shore + 1.4, 80))
    zz = .10 * CO.noise(.55 * a[::2, ::2], .7 * b_[::2, ::2], 3.)
    zz = np.repeat(np.repeat(zz, 2, 0), 2, 1)[:80, :170]
    ker = np.ones(5) / 5
    zz = np.apply_along_axis(lambda r: np.convolve(np.pad(r, 2, "edge"), ker, "valid"), 1, zz)
    zz = np.apply_along_axis(lambda r: np.convolve(np.pad(r, 2, "edge"), ker, "valid"), 0, zz)
    sl = np.clip((b_ - shore + .5 + .25 * np.sin(1.3 * a)) / 1.4, 0, 1)
    K.mesh("shr", np.stack([a, b_, zz - .05 - .75 * sl ** 1.5], -1).reshape(-1, 3), U.grid(170, 80), m, None)
    sea = P.Sea(z, col=K.pbr("o_sea1", (.010, .15, .095), .06, coat=1., sss=.1))
    q = random.Random(5)
    for i in range(hills):
        x = -26 + 52 * i / max(1, hills - 1) + q.uniform(-.8, .8)
        K.prim("ico_sphere", "hil", m, None, loc=(x, q.uniform(24, 34), -1.2), scale=(q.uniform(2.6, 5.), 3., q.uniform(1.6, 5.)), subdivisions=5)
    for i in range(26):
        x, y = q.uniform(-6, 6), q.uniform(1.8, 4.6)
        if abs(x) < 1.3 and y < 2.4:
            continue
        s = q.uniform(.10, .36)
        K.prim("ico_sphere", "hil", m, None, loc=(x, y, -.12), scale=(s * 1.3, s, s * .8), rot=(q.uniform(0, 1), 0, q.uniform(0, 3)), subdivisions=4)
    U.lamplight(.9 * k, (0, 1.6, 1.))
    return sea


def s_years(S, T):
    """A clock runs backwards; years; a strange silence. The camera flies backward over land: cities of light go out, forests sink into the ground, snow comes and goes, and at the end bare rust hills."""
    P.air("dusk27", 1., (0, 6, 1.))
    q = random.Random(12)
    m = K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4, col2=(.24, .10, .035), cscale=2)
    a, b_ = np.meshgrid(np.linspace(-16, 16, 120), np.linspace(-6, 46, 160))
    zz = .55 * np.sin(.45 * a + .3 * b_) * np.sin(.38 * b_) + .22 * np.sin(1.1 * a + 2) * np.sin(.9 * b_)
    K.mesh("lnd", np.stack([a, b_, zz], -1).reshape(-1, 3), U.grid(120, 160), m, None)
    H_ = lambda x, y: .55 * math.sin(.45 * x + .3 * y) * math.sin(.38 * y) + .22 * math.sin(1.1 * x + 2) * math.sin(.9 * y)
    wm = K.pbr("o_wnl", (1, .8, .45), .4, emit=(1, .74, .34), es=2.4)
    HS, TR = [], []
    lf = [K.pbr("o_lf%d" % i, c, .7, bump=1.2, bscale=7, col2=tuple(.55 * v for v in c), cscale=5) for i, c in enumerate(((.045, .20, .060), (.030, .15, .075), (.10, .25, .045)))]
    for i in range(80):
        x, y = q.uniform(-9, 9), q.uniform(2, 30)
        if abs(x) < .8:
            x += 1.6
        e_ = K.empty("hse", (x, y, H_(x, y)))
        h = q.uniform(.6, 2.2)
        K.prim("cube", "hse", mat("o_hs%d" % (i % 3), ((.50, .40, .22), (.06, .20, .14), (.44, .20, .07))[i % 3], .8), e_, loc=(0, 0, h / 2), scale=(.34, .34, h / 2), size=2, bevel=.02)
        for j in range(int(h / .34)):
            for s in (-1, 1):
                K.prim("cube", "hse", wm, e_, loc=(s * .15, -.345, .22 + .32 * j), scale=(.07, .006, .08), size=2)
        HS.append((e_, H_(x, y), h))
    for i in range(150):
        x, y = q.uniform(-10, 10), q.uniform(1.5, 32)
        if abs(x) < .7:
            continue
        e_ = K.empty("tre", (x, y, H_(x, y)))
        h = q.uniform(.7, 1.6)
        K.tube("tre", [(0, 0, 0), (0, 0, h)], .05, O.WOOD(2), e_)
        for c in range(3):
            K.prim("ico_sphere", "tre", lf[(i + c) % 3], e_, loc=(q.uniform(-.2, .2), 0, h + q.uniform(-.2, .3)), scale=(q.uniform(.3, .5), .35, q.uniform(.25, .4)), subdivisions=3)
        TR.append((e_, H_(x, y), h))

    def anim(t, lt, u):
        a_, b2 = ease(seg(u, .10, .34)), ease(seg(u, .38, .68))
        for e_, z_, h in HS:
            e_.location.z = z_ - (h + .3) * a_
        for e_, z_, h in TR:
            e_.location.z = z_ - 1.9 + 1.9 * ease(seg(u, .10, .30)) - 2.4 * b2
        cam((lerp(.0, .4, u), lerp(1.5, -4.5, u), 2.2 + .4 * math.sin(5 * u)), (0, lerp(12, 7, u), .9), 20, roll=.10 * math.sin(6 * u))
        return {}
    return anim


def s_empty(S, T):
    """Where are the trees? Where are the people? Where are the restaurants? A chef on an empty rust shore, turning on the spot, a menu in the claw; three times nothing."""
    sea = oldearth()
    b = U.burghi("chef")
    mn = K.empty("mnu", (0, 0, 0))
    K.prim("cube", "mnu", mat("o_mnu", (.03, .20, .13), .4, coat=.6), mn, scale=(.13, .008, .19), size=2, bevel=.004)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        k = 3 * u
        j = min(2, int(k))
        r = (-.8, .75, .05)
        p = (0,) + r
        rz = lerp(p[j], r[j], ease(seg(k - j, 0, .4)))
        bu(T, t, lt, b, .0, 1.70, rz, look=(rz * .6, .1), wide=.6 + .1 * j, brow=-.3 * j, tilt=.05, arms=(1.4, 1.5), blink=lt - 1.4)
        mn.location, mn.rotation_euler = (.42 * math.cos(rz) , 1.35 + .42 * math.sin(rz), 1.02), (-.2, .1, rz)
        cam((lerp(.7, -.3, u), lerp(-1.6, -1.1, u), lerp(.85, 1.25, u)), (.0, 2.0, 1.12), 19, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_nothing(S, T):
    """None of that yet. Ziad looks over the whole horizon with his hand as a shade: far, bare, copper; only the small waves."""
    sea = oldearth()
    z = P.ziad((-.30, 1.75, 0), .25)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        zi(T, t, z, (.46, -.10, 1.10, -.4, .3), (-.13, -.26, 1.60, -1.3, .2), 1, yaw=lerp(-.6, .6, ease(u)), brows=.4, blink=lt - 1.0)
        cam((lerp(-.75, -.05, u), lerp(-1.0, -.60, u), 1.42), (lerp(-.05, .12, u), 2.2, 1.38), 20, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_alga(S, T):
    """The greatest personality here is... an alga. From a rock pool rises a round green gentleman with a bowler and a monocle; drops run off his hat."""
    sea = oldearth()
    A_ = U.Alga(1.5)
    K.prim("ico_sphere", "pdl", K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4), None, loc=(.05, 2.05, -.24), scale=(.75, .55, .36), subdivisions=5)
    K.prim("cylinder", "pdl", K.pbr("o_pwt", (.02, .26, .17), .04, coat=1.), None, loc=(.05, 2.02, .105), radius=.42, depth=.02, vertices=70)
    bb = CO.Bub(20, .25, .018, .5, 6)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        k = ease(seg(u, .12, .50))
        bb.set(t, (.05, 1.95, .11), 1 - .7 * k)
        A_.set(t, .05, 2.0, lerp(-.62, .10, k), 0, wide=.6 * k, hat=.55 * math.sin(PI * seg(u, .62, .92)), blink=lt - 1.6, talk=.0)
        cam((lerp(-.65, .15, u), lerp(-.20, .15, u), lerp(.95, .62, ease(u))), (.05, 2.0, lerp(.25, .45, u)), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_morning(S, T):
    """Good morning, Sir Alga. The chef bows deep, the alga lifts its bowler; both hats touch."""
    sea = oldearth()
    A_ = U.Alga(1.7)
    b = U.burghi("chef")

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        k = ease(seg(u, .18, .42)) * (1 - .7 * ease(seg(u, .72, .90)))
        A_.set(t, .62, 1.55, 0, -.75, bow=.9 * k, wide=.2, hat=k, talk=.5 * (u > .5) * abs(math.sin(9 * lt)), blink=lt - .7, look=(-.3, .4))
        bu(T, t, lt, b, -.50, 1.65, .75, look=(.6, -.45), brow=.7, wide=.1, tilt=.36 * k, arms=(1.0, 1.2 + .5 * k), blink=lt - 1.0)
        cam((lerp(.35, -.10, u), lerp(-1.0, -.75, u), lerp(.80, 1.0, u)), (.04, 1.6, .85), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_fresh(S, T):
    """First ingredient in the recipe: fresh uranium. A market crate on the shore, full of small dark cakes that glow through; Ziad holds one up to the low sun like a melon seller."""
    sea = oldearth(1., shore=3.2)
    K.prim("cube", "crt", O.WOOD(1), None, loc=(.35, 1.55, .42), scale=(.62, .34, .05), size=2)
    for y in (1.21, 1.89):
        for z_ in (.55, .72):
            K.prim("cube", "crt", O.WOOD(z_ > .6), None, loc=(.35, y, z_), scale=(.64, .015, .07), size=2, bevel=.006)
    for x in (-.27, .97):
        for z_ in (.55, .72):
            K.prim("cube", "crt", O.WOOD(z_ > .6), None, loc=(x, 1.55, z_), scale=(.015, .34, .07), size=2, bevel=.006)
        for y in (1.25, 1.85):
            K.prim("cube", "crt", O.WOOD(0), None, loc=(x, y, .40), scale=(.03, .03, .40), size=2)
    CK = [U.Cake(.17, .10, 22, (-.05 + .27 * (i % 4), 1.40 + .28 * (i // 4), .66 + .03 * (i % 2)), None, i, m=K.pbr("o_urk", (.16, .12, .06), .8, bump=1.2, bscale=14, col2=(.30, .20, .07), cscale=6)) for i in range(8)]
    h = U.Cake(.17, .10, 26, (0, 0, 0), None, 9, m=K.pbr("o_urk", (.16, .12, .06), .8, bump=1.2, bscale=14, col2=(.30, .20, .07), cscale=6))
    z = P.ziad((-.42, 2.15, 0), .15)
    sg = U.sign("s29_uran.png", .72, .20, None, (.35, 1.19, .635), O.WOOD(0))

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        for i, c in enumerate(CK + [h]):
            c.glow(1.4 + .5 * math.sin(3 * t + i))
        k = ease(seg(u, .10, .35))
        h.E.location, h.E.rotation_euler = (lerp(-.12, -.02, k), 1.62, lerp(.85, 1.42, k)), (1.1, .2 * math.sin(2 * lt), 0)
        zi(T, t, z, (.32, -.42, lerp(.95, 1.32, k), -1.2, .1), (-.34, -.32, 1.02, -.3, .4), 1, yaw=.12, brows=.6, blink=lt - .9)
        cam((lerp(.85, .05, ease(u)), lerp(-.95, -.55, u), lerp(1.35, 1.42, u)), (lerp(.2, .02, u), 1.8, 1.15), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_bad(S, T):
    """Does uranium go bad? The chef sniffs at a cake, turns it, looks for a date on the bottom."""
    sea = oldearth(1., shore=3.2)
    b = U.burghi("chef")
    h = U.Cake(.19, .11, 26, (0, 0, 0), None, 9, m=K.pbr("o_urk", (.16, .12, .06), .8, bump=1.2, bscale=14, col2=(.30, .20, .07), cscale=6))

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        h.glow(1.6)
        h.E.location, h.E.rotation_euler = (.30, 1.10, 1.10 + .04 * math.sin(4 * lt)), (.9, lerp(0, 2.4, ease(seg(u, .45, .75))), .3)
        bu(T, t, lt, b, -.08, 1.60, .18, look=(.6, -.25), brow=lerp(.5, -.5, u), wide=.2, tilt=lerp(.14, -.04, seg(u, .4, .6)), arms=(1.1, 1.7), blink=lt - .6)
        cam((lerp(-.45, .25, u), lerp(-.60, -.45, u), 1.18), (.06, 1.5, 1.14), 22, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_fade(S, T):
    """Yes! Its raisins disappear by themselves, little by little. One great cake; day and night race over it, and raisin after raisin goes out: pop... pop... Sir Alga takes his hat off for each."""
    P.air("nite27", .8, (0, 3, 1.1))
    K.prim("cylinder", "tbl", O.WOOD(1), None, loc=(0, 2.2, .60), radius=1.05, depth=.07, vertices=90, bevel=.02)
    K.tube("tbl", [(0, 2.2, 0), (0, 2.2, .58)], .12, O.WOOD(0), None)
    c = U.Cake(.72, .34, 64, (0, 2.2, .64), None, 3)
    A_ = U.Alga(.85)
    l = K.light("AREA", (-2, 0, 2.6), 100, (1, .78, .44), 1., (0, 2.2, .8))
    l.visible_glossy = False
    K.light("AREA", (2.4, -.6, 1.8), 60, (.5, 1, .74), 1., (0, 2.2, .8)).visible_glossy = False
    l2 = K.light("POINT", (0, 1.2, 1.5), 10, U.AMB, .5)

    def anim(t, lt, u):
        n = int(lerp(64, 13, ease(seg(u, .10, .92))))
        c.show(n)
        c.glow(1.6)
        c.E.rotation_euler.z = .35 * lt
        a = 2.4 * lt
        l.location = (2.8 * math.cos(a), .4, 1.2 + 1.8 * abs(math.sin(a)))
        l.data.energy = 60 + 90 * abs(math.sin(a))
        l2.data.energy = 12 * n / 64
        A_.set(t, .88, 1.55, .64, -.5, wide=.1, hat=.5 * abs(math.sin(4 * lt)), blink=lt - 1.1, look=(-.6, .2))
        cam((lerp(-1.0, .25, ease(u)), lerp(-.35, .0, u), lerp(2.0, 1.45, u)), (.05, 2.1, .85), 22, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_how(S, T):
    """And how much was in it in those days? The chef on one knee... on one wheel, before Sir Alga, pen ready; the alga thinks, a bubble comes out of its hat."""
    sea = oldearth()
    A_ = U.Alga(1.35)
    b = U.burghi("chef")
    bb = CO.Bub(5, .8, .035, .06, 8)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        A_.set(t, .60, 1.60, 0, -.45, wide=.3, talk=0, blink=lt - .8, look=(-.5, .6), bow=.0)
        bb.set(t, (.60, 1.58, .62), 1.)
        bu(T, t, lt, b, -.42, 1.62, .65, look=(.6, -.35), brow=.4, wide=.3, tilt=.16, arms=(1.2, 1.5), blink=lt - .8)
        cam((lerp(.75, .15, u), lerp(-.85, -.65, u), lerp(1.05, .95, u)), (.05, 1.6, .88), 21, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_three(S, T):
    """Three in every hundred; and today, less than one! Two slices on two plates, side by side: the old one bursts with amber raisins; the modern one has a single, lonely raisin... with half a bite gone."""
    P.air("dusk27", .8, (0, 3, 1.1))
    K.prim("cube", "tbl", O.WOOD(1), None, loc=(0, 2.0, .60), scale=(1.7, .6, .04), size=2, bevel=.015)
    A_, B_ = U.Cake(.52, .24, 90, (-.62, 2.05, .69), None, 4, cut=4.9), U.Cake(.52, .24, 0, (.68, 2.05, .69), None, 5, cut=4.9)
    A_.E.rotation_euler.z = B_.E.rotation_euler.z = -PI / 2 + PI
    U.plate(None, (-.62, 1.75, .645), 2.0), U.plate(None, (.68, 1.75, .645), 2.0)
    r, rm = U.raisin(None, .42, (.68, 1.42, .82), 4)
    U.ES(rm, .4)
    z = P.ziad((.02, 2.75, 0), 0)
    U.lamplight(1.1, (0, 2., 1.))
    l = K.light("POINT", (-.62, 1.2, 1.1), 14, U.AMB, .3)

    def anim(t, lt, u):
        A_.glow(1.5 + .3 * math.sin(4 * t))
        k = seg(u, .45, .60)
        r.rotation_euler = (0, 0, .5 * math.sin(2 * lt))
        zi(T, t, z, (lerp(.24, .50, k), -.34, lerp(.98, 1.12, k), -.7, .3), (lerp(-.52, -.28, k), -.34, lerp(1.12, .98, k), -.7, .3), 1, yaw=lerp(-.35, .35, k), pitch=.10, brows=lerp(.8, .0, k), blink=lt - 1.2)
        cam((lerp(-.75, .55, ease(u)), lerp(-.20, .05, u), lerp(1.45, 1.35, u)), (lerp(-.45, .42, ease(seg(u, .35, .75))), 2.2, 1.02), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_spoon(S, T):
    """A rich cake! Where is my spoon? The chef comes over the hill with a spoon bigger than himself on his shoulder; Sir Alga climbs into it and sits down."""
    sea = oldearth()
    b = U.burghi("chef")
    A_ = U.Alga(.95)
    sp = K.empty("bsp", (0, 0, 0))
    K.tube("bsp", [(0, 0, -.75), (0, 0, .62)], .035, O.BRASS(), sp, [1.3, 1])
    V.lathe("bsp", [(0, -.10), (.16, -.08), (.27, .02), (.29, .06), (.27, .05), (.15, -.05), (0, -.07)], O.BRASS(), sp, n=70).location = (0, .0, .86)

    def anim(t, lt, u):
        sea.set(t, .25, .1)
        x = lerp(-1.6, .05, ease(seg(u, 0, .6)))
        bu(T, t, lt, b, x, 1.70, .25, z=.04 * abs(math.sin(8 * lt)) * (u < .6), look=(.4, .4 * (u > .6)), brow=.9, wide=.5, tilt=.05 * math.sin(8 * lt), arms=(1.0, 2.0), blink=lt - .9)
        sp.location, sp.rotation_euler = (x + .55, 1.55, .98), (0, .12, 0)
        j = seg(u, .55, .78)
        sx, sz = x + .55 + .86 * .12, 1.86
        A_.set(t, lerp(1.25, sx, j), 1.50, lerp(0, sz, j) + .9 * math.sin(PI * j), -.3, wide=.5, hat=.6 * math.sin(PI * j), blink=lt - 1.0)
        cam((lerp(.55, -.10, u), lerp(-1.75, -1.35, u), lerp(.70, 1.25, u)), (.18, 1.8, lerp(1.05, 1.30, u)), 19, roll=lerp(.06, -.06, u))
        return {}
    return anim
