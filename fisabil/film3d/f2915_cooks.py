"""FILM 29, scene 15: who cooks in our kitchen? The hand warmer; Burghi is the cook; the question; and something ticks in the soup.

Lines: 0 B we solved the case; but our pot is still boiling! | 1 Z Burghi... what is this in the pot? | 2 B that is my heater; I put it in to wash it! | 3 Z case closed; once again | 4 B so I am... I am the cook?! | 5 Z and you, what would you cook, if your fire never went out? | 6 B I bake a cake! and with all the raisins! | 7 Z follow us; for in the next film: a box from the bottom of the sea, that knows when the sun goes dark! | 8 B a clever box? and how old is it? | 9 Z about two thousand years | 10 B Ziad... in the soup something is ticking!"""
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
import f2903_suspects as E3
import f2907_gather as E9
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_still)), dict(t0=w(0) - .3, f=live(s_solved)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_heater)), dict(t0=w(3) - .3, f=live(s_closed)), dict(t0=w(4) - .3, f=live(s_cook)),
            dict(t0=w(5) - .3, f=live(s_you)), dict(t0=w(6) - .3, f=live(s_cake)), dict(t0=w(7) - .3, f=live(s_follow)), dict(t0=w(7) + .32 * (e(7) - w(7)), f=live(s_box)), dict(t0=w(8) - .3, f=live(s_clever)),
            dict(t0=w(9) - .3, f=live(s_age)), dict(t0=w(10) - .3, f=live(s_tick)), dict(t0=e(10) + .2, f=live(s_soup))]


def fr(k=.85, win=None):
    """The kitchen with the pot on the green fridge."""
    P.kitchen(k, win=win)
    E, D = U.fridge((.45, 1.95, 0), -.06, 1.05)
    return U.Pot((.45, 2.0, 1.31), .95), E, D


def warmer(par=None, s=1.):
    """Burghi's hand warmer: a round brass box with holes, a little orange heart of heat, a hook. Returns (E, m)."""
    E = K.empty("wrm", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("uv_sphere", "wmr", U.COPPER(), E, scale=(.15, .075, .15), segments=60, ring_count=36)
    m = K.pbr("o_wmr", (.6, .2, .02), .4, emit=(1, .42, .05), es=.9)
    for i in range(7):
        a = i * PI / 3
        r = 0 if i == 6 else .075
        K.prim("uv_sphere", "wmr", m, E, loc=(r * math.cos(a), -.066 - .008 * (i == 6), r * math.sin(a)), scale=(.018, .010, .018), segments=24, ring_count=16)
    K.prim("torus", "wmr", O.BRASS(), E, loc=(0, 0, .175), rot=(PI / 2, 0, 0), major_radius=.032, minor_radius=.007, major_segments=40)
    K.prim("torus", "wmr", O.BRASS(), E, rot=(PI / 2, 0, 0), major_radius=.150, minor_radius=.010, major_segments=80)
    return E, m


def s_still(S, T):
    """Back in the kitchen, evening: through the steam the pot on the fridge, drops on the tiles, the clock hand; the door opens and the two come in, dusty."""
    p, E, D = fr(.75, 1.55)
    z, b = P.ziad((-1.6, 1.8, 0), .5), U.burghi("sleuth")
    Q_ = np.random.default_rng(1).random((90, 4))
    W_ = W.Dots(90, (.70, .86, .74), 0, "wdp")

    def anim(t, lt, u):
        p.set(t, 1., 1.7)
        a = (Q_[:, 0] + .12 * t) % 1
        W_.set(np.column_stack([-1.8 + 3.6 * Q_[:, 1], 2.40 + 0 * a, 2.5 - 1.6 * a]), .009 * (.4 + Q_[:, 3]))
        k = ease(seg(u, .35, .85))
        x = lerp(-2.9, -.95, k)
        zi(T, t, z, (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6), 1, yaw=.3, brows=.3, blink=lt - 1.6)
        z.location.x = x
        bu(T, t, lt, b, x + .62, 1.55, .5, look=(.7, .4), wide=.4 + .5 * k, brow=-.3, arms=(1.2, 1.4), blink=lt - 1.5)
        cam((lerp(.90, -.05, ease(u)), lerp(-.35, -1.10, u), lerp(1.85, 1.35, u)), (lerp(.42, -.05, ease(u)), 1.9, lerp(1.62, 1.25, u)), 21, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_solved(S, T):
    """We solved the case; but our pot is still boiling! Burghi with both arms up at the fridge."""
    p, E, D = fr(.9)
    b = U.burghi("sleuth")

    def anim(t, lt, u):
        p.set(t, 1., 1.4)
        E.rotation_euler.z = -.06 + .015 * math.sin(31 * t)
        k = seg(u, .45, .60)
        bu(T, t, lt, b, -.45, 1.52, lerp(.1, .5, k), look=(.8 * k, .5 * k), brow=lerp(.9, -.8, k), wide=.2 + .8 * k, tilt=.05 * math.sin(6 * lt), arms=(lerp(1.4, 2.4, k), lerp(1.4, 2.5, k)), blink=lt - .8)
        cam((lerp(-.75, .20, u), lerp(-1.05, -.80, u), lerp(1.05, 1.40, u)), (.0, 1.7, 1.36), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_what(S, T):
    """Burghi... what is this in the pot? Ziad on a stool, a spoon in the soup; a cord comes up with it, and at the cord something round."""
    P.kitchen(.85, win=None)
    p = U.Pot((.42, 1.45, .55), 1.15)
    K.prim("cylinder", "stl", O.WOOD(1), None, loc=(.42, 1.45, .52), radius=.38, depth=.05, vertices=60, bevel=.012)
    K.tube("stl", [(.42, 1.45, 0), (.42, 1.45, .5)], .06, O.WOOD(0), None)
    z = P.ziad((-.42, 1.75, 0), .55)
    E, m = warmer()
    cd = K.tube("crd", [(0, 0, 0), (0, 0, .5)], .008, G.INK(), None)

    def anim(t, lt, u):
        p.set(t, .8, .8)
        p.L.hide_render = True
        for c in p.L.children_recursive:
            c.hide_render = True
        k = ease(seg(u, .25, .75))
        zz = lerp(.62, 1.22, k)
        E.location, E.rotation_euler = (.40, 1.40, zz), (0, .3 * math.sin(3 * lt), .5 * math.sin(1.7 * lt))
        cd.location = (.40, 1.40, zz + .18)
        zi(T, t, z, (.60, -.62, lerp(1.22, 1.58, k), -.6, .3), (-.26, -.18, .95, -.2, .5), 1, yaw=.45, pitch=.10, brows=.7, blink=lt - 1.0)
        cam((lerp(-.50, .20, ease(u)), lerp(-.85, -.60, u), lerp(1.55, 1.40, u)), (.10, 1.5, 1.20), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_heater(S, T):
    """That is my heater! I put it in to wash it! He takes the brass box to his chest, cuddles it, soap bubbles rise."""
    P.kitchen(.85, win=None)
    b = U.burghi("plain")
    E, m = warmer(None, 1.15)
    B_ = CO.Bub(40, .9, .030, .35, 6)
    l = K.light("POINT", (.1, .9, 1.0), 5, U.AMB, .1)

    def anim(t, lt, u):
        k = ease(seg(u, .15, .45))
        E.location, E.rotation_euler = (lerp(.50, .16, k), lerp(1.05, 1.02, k), lerp(1.35, .93, k)), (0, .2 * math.sin(4 * lt), 0)
        U.ES(m, .7 + .5 * math.sin(6 * t))
        B_.set(t, (.15, 1.02, .95), 1.)
        bu(T, t, lt, b, .0, 1.50, .05, look=(.3, lerp(.2, -.5, k)), brow=.9, wide=.3, tilt=.12 * math.sin(3 * lt), arms=(1.45, lerp(2.1, 1.4, k)), blink=lt - .9)
        cam((lerp(.45, -.15, u), lerp(-.75, -.50, u), lerp(1.30, 1.18, u)), (.03, 1.4, 1.10), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_closed(S, T):
    """Case closed; once again. Ziad, dry, stamps his own palm... no: he turns the sign over; steam curls round it."""
    P.kitchen(.85, win=None)
    z = P.ziad((-.20, 1.70, 0), .05)
    G_ = K.empty("sgn", (0, 0, 0))
    U.sign("s29_closed.png", .62, .26, G_, (0, 0, 0))

    def anim(t, lt, u):
        r = PI * (1 - ease(seg(u, .10, .34)))
        G_.location, G_.rotation_euler = (.0, 1.20, 1.02), (.0, 0, r)
        zi(T, t, z, (.30, -.44, 1.04, -.2, .6), (-.30 + .20, -.46, 1.02, -.2, .6), 1, yaw=-.05, tilt=.05, brows=-.15, blink=lt - .7)
        cam((lerp(-.35, .15, u), lerp(-.60, -.45, u), 1.40), (-.05, 1.5, 1.24), 22, roll=lerp(-.03, .03, u))
        return {}
    return anim


def s_cook(S, T):
    """So I am... I am the cook?! The chef's hat falls on his head by itself; he looks up at it; swells with pride."""
    P.kitchen(.9, win=None)
    b, c = U.burghi("plain"), U.burghi("chef")


    def anim(t, lt, u):
        k = seg(u, .38, .50)
        on = u >= .50
        x = .02
        z_ = -.05 * math.sin(PI * seg(u, .50, .60))
        lk = (0, lerp(-.3, .7, seg(u, .25, .5)))
        bu(T, t, lt, c if on else b, x, 1.50, .05, z=z_, look=lk, brow=lerp(-.7, .95, seg(u, .5, .7)), wide=.7, tilt=.05 * math.sin(6 * lt), arms=(1.0 + .9 * on, 1.7 + .5 * (seg(u, .1, .25))), blink=lt - .6)
        bu(T, t, lt, b if on else c, 60, 1.5, 0)
        cam((lerp(-.35, .15, u), lerp(-.75, -.45, u), lerp(1.10, 1.28, u)), (.02, 1.4, 1.25), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_you(S, T):
    """And you, what would you cook, if your fire never went out? Ziad at the table looks straight at us, slides an empty plate and a spoon over the table to us; a small lens of ore glows on it."""
    P.kitchen(.85, win=1.55)
    P.table(.0, 1.05, .74)
    z = P.ziad((.0, 1.90, 0), 0)
    p = U.plate(None, (0, 0, 0), 1.25)
    r, m = U.raisin(p, .8, (0, 0, .075), 2)
    sp = P.spoon((0, 0, 0))
    sp = sp[0] if isinstance(sp, tuple) else sp
    l = K.light("POINT", (0, .8, .95), 4, U.AMB, .1)

    def anim(t, lt, u):
        k = ease(seg(u, .20, .50))
        p.location = (.0, lerp(1.15, .72, k), .678)
        sp.location, sp.rotation_euler, sp.scale = (.30, lerp(1.10, .68, k), .69), (0, 0, .15), (1.4,) * 3
        U.ES(m, .8 + .5 * math.sin(5 * t))
        l.location.y = lerp(1.0, .55, k)
        zi(T, t, z, (.20, lerp(-.60, -.70, k), .92, -.2, .6), (-.34, lerp(-.46, -.40, k), lerp(.95, 1.10, k), -.3, .9), 1, yaw=0, pitch=.02, brows=.7, blink=lt - 1.2)
        cam((lerp(.35, .0, ease(u)), lerp(-.75, -.55, u), lerp(1.55, 1.42, u)), (.0, 1.4, 1.14), 22, roll=lerp(.04, .0, u))
        return {}
    return anim


def s_cake(S, T):
    """I bake a cake! And with all the raisins! A cake as high as the ceiling light, raisins rain on it; Burghi on top with the last one."""
    P.kitchen(.9, win=None)
    P.table(.15, 1.45, .72)
    CK = [U.Cake(.52 - .07 * i, .19, 46 - 5 * i, (.15, 1.45, .665 + .19 * i), None, i) for i in range(5)]
    b = U.burghi("chef")
    RN = [U.raisin(None, .42, (0, 0, 0), 60 + i)[0] for i in range(30)]
    q = np.random.default_rng(7).random((30, 4))
    sc = K.empty("stp", (-.95, 1.55, 0))
    for i in range(6):
        K.tube("stp", [(-.20, 0, .20 + .20 * i), (.20, 0, .20 + .20 * i)], .018, O.WOOD(1), sc)
    for x in (-.21, .21):
        K.tube("stp", [(x, 0, 0), (x, 0, 1.35)], .024, O.WOOD(0), sc)

    def anim(t, lt, u):
        for i, c in enumerate(CK):
            c.E.rotation_euler.z = .3 * lt + i
        for i, r in enumerate(RN):
            k = (.7 * lt + q[i, 0]) % 1
            r.location = (.15 + 1.1 * (q[i, 1] - .5), 1.45 + .8 * (q[i, 2] - .5) - .3, 2.7 - 2.1 * k * k)
            r.rotation_euler = (6 * k, 5 * k + i, 0)
        bu(T, t, lt, b, -.68, 1.45, .7, z=.42 + .05 * abs(math.sin(6 * lt)), look=(.7, .1), brow=.95, wide=.7, tilt=.06 * math.sin(6 * lt), arms=(2.2, 2.3 + .2 * math.sin(9 * lt)), blink=lt - .8)
        cam((lerp(.60, -.25, ease(u)), lerp(-1.25, -.95, u), lerp(.90, 1.45, u)), (-.10, 1.5, lerp(1.15, 1.28, u)), 19, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_follow(S, T):
    """Follow us; for in the next film... Ziad lifts the lid of the soup pot a finger wide; from under the lid comes a sea green light."""
    P.kitchen(.7, win=1.55, look="nite27")
    P.table(.35, 1.05, .60)
    p = U.Pot((.35, 1.05, .665), 1.0, soup=(.03, .34, .24))
    z = P.ziad((-.42, 1.70, 0), .40)
    l = K.light("POINT", (.35, .85, 1.12), 0, (.30, 1, .66), .1)

    def anim(t, lt, u):
        p.set(t, .3, .2)
        k = ease(seg(u, .35, .70))
        p.L.location.z, p.L.rotation_euler = .335 + .16 * k, (0, .35 * k, 0)
        l.data.energy = 14 * k
        zi(T, t, z, (lerp(.48, .60, k), -.58, lerp(1.08, 1.20, k), -.4, .4), (-.26, -.24, .97, -.3, .5), 1, yaw=lerp(.05, .45, seg(u, .4, .6)), pitch=.08 * k, brows=.8, blink=lt - .6)
        cam((lerp(-.35, .15, u), lerp(-.70, -.50, u), lerp(1.45, 1.38, u)), (.05, 1.4, 1.20), 21, roll=lerp(-.04, .03, u))
        return {}
    return anim


def gearbox(s=1.):
    """A box of old green bronze from the sea: a wooden frame, a round face with rings, a small gold sun and a moon on two hands, wheels that show through a break. Returns (E, hands, wheels)."""
    E = K.empty("gbx", (0, 0, 0))
    E.scale = (s,) * 3
    br = K.pbr("o_gbr", (.05, .24, .17), .7, bump=1.4, bscale=14, col2=(.34, .20, .05), cscale=6)
    K.prim("cube", "gbx", K.pbr("o_gwd", (.12, .07, .03), .85, bump=1.2, bscale=12, col2=(.06, .10, .06), cscale=4), E, loc=(0, .12, 0), scale=(.40, .13, .52), size=2, bevel=.02)
    K.prim("cylinder", "gbx", br, E, loc=(0, -.02, .06), rot=(PI / 2, 0, 0), radius=.345, depth=.03, vertices=120, bevel=.006)
    for r in (.34, .27, .15):
        K.prim("torus", "gbx", O.BRASS(), E, loc=(0, -.038, .06), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.007, major_segments=120)
    for i in range(48):
        a = 2 * PI * i / 48
        K.prim("cube", "gbx", O.BRASS(), E, loc=(.305 * math.sin(a), -.038, .06 + .305 * math.cos(a)), rot=(0, a, 0), scale=(.0025, .003, .020 if i % 4 == 0 else .010), size=2)
    H = []
    for L_, c, r in ((.24, O.GOLD(), .034), (.19, O.IVOR(), .028)):
        h = K.empty("gbh", (0, -.055 - .012 * len(H), .06), E)
        K.prim("cube", "gbh", O.BRASS(), h, loc=(0, 0, L_ / 2), scale=(.006, .003, L_ / 2), size=2)
        K.prim("uv_sphere", "gbh", c, h, loc=(0, 0, L_), radius=r, segments=40, ring_count=26)
        H.append(h)
    WL = []
    for x, zz, r, n in ((.0, -.33, .115, 20), (.17, -.38, .070, 12), (-.16, -.38, .066, 11)):
        g_ = K.empty("gbw", (x, -.035, zz), E)
        K.prim("cylinder", "gbw", br, g_, rot=(PI / 2, 0, 0), radius=r, depth=.02, vertices=70)
        for i in range(n):
            a = 2 * PI * i / n
            K.prim("cube", "gbw", br, g_, loc=(r * math.sin(a), 0, r * math.cos(a)), rot=(0, a, 0), scale=(.010, .010, .014), size=2)
        for i in range(4):
            K.prim("cube", "gbw", O.BRASS(), g_, loc=(0, -.012, 0), rot=(0, i * PI / 4, 0), scale=(.007, .003, r * .9), size=2)
        WL.append((g_, 20 / n * (-1 if len(WL) else 1)))
    return E, H, WL


def s_box(S, T):
    """A box from the bottom of the sea, that knows when the sun goes dark! Deep green water, a sunk ship's rib; the box in the sand; its hands move until the moon ball stands before the sun ball: up above, the light goes out for a moment."""
    E9.under(1.15)
    E, H, WL = gearbox(1.35)
    E.location, E.rotation_euler = (.10, 2.3, .74), (-.10, .10, .18)
    for i in range(5):
        x = -2.2 + 1.1 * i
        K.tube("rib", [(x, 4.2, -.1), (x - .1, 4.5, .9), (x + .15, 5.0, 1.7), (x + .6, 5.6, 2.2)], .08, O.WOOD(0), None, [1.2, 1, .8, .4])
    K.tube("rib", [(-3, 4.0, .02), (3.4, 4.1, .06)], .10, O.WOOD(1), None)
    B_ = CO.Bub(40, 2.2, .020, .3, 6)
    sn = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
    e0 = sn.data.energy
    q = random.Random(3)
    FS = []
    for i in range(9):
        f = K.empty("fsh", (0, 0, 0))
        m = mat("o_fs%d" % (i % 2), ((.70, .40, .06), (.10, .42, .30))[i % 2], .3, coat=.6)
        K.prim("uv_sphere", "fsh", m, f, scale=(.075, .022, .036), segments=30, ring_count=20)
        K.prim("cone", "fsh", m, f, loc=(.085, 0, 0), rot=(0, -PI / 2, 0), scale=(1, .25, 1), radius1=.036, depth=.05)
        FS.append((f, q.uniform(0, 6), q.uniform(.9, 1.7), q.uniform(2.2, 3.6)))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .66))
        H[0].rotation_euler.y = .9
        H[1].rotation_euler.y = lerp(-3.6, .9, k)
        for g_, r in WL:
            g_.rotation_euler.y = 3.4 * k * r
        d = math.exp(-((u - .70) / .10) ** 2)
        sn.data.energy = e0 * (1 - .85 * d)
        B_.set(t, (-.3, 2.2, .1), 1.)
        for f, a, zz, y in FS:
            x = 2.4 - ((.55 * t + a) % 4.8)
            f.location, f.rotation_euler = (x, y, zz + .06 * math.sin(2 * t + a)), (0, 0, .25 * math.sin(9 * t + a))
        cam((lerp(-1.0, .28, ease(u)), lerp(-.95, .15, ease(u)), lerp(1.45, .95, u)), (lerp(-.1, .08, u), 2.3, .84), 22, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_clever(S, T):
    """A clever box? And how old is it? Burghi compares: puts reading glasses on, looks into the pot, light plays green on his face."""
    P.kitchen(.7, win=1.55, look="nite27")
    P.table(.30, .95, .60)
    p = U.Pot((.42, .98, .665), .85, soup=(.03, .34, .24))
    b = U.burghi("chef")
    l = K.light("POINT", (.42, .80, 1.10), 10, (.30, 1, .66), .1)
    for q in (-1, 1):
        K.prim("torus", "gls", O.GOLD(), b, loc=(q * .125, -.335, 1.33), rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.010, major_segments=60)
    K.tube("gls", [(-.02, -.34, 1.34), (.02, -.34, 1.34)], .009, O.GOLD(), b)

    def anim(t, lt, u):
        p.set(t, .3, .2)
        k = ease(seg(u, .1, .4))
        p.L.location.z, p.L.rotation_euler = .335 + .20 * k, (0, .5 * k, 0)
        l.data.energy = 9 + 3 * math.sin(6 * t)
        bu(T, t, lt, b, -.18, 1.55, .35, look=(.7, lerp(.1, -.6, k) + .7 * seg(u, .6, .75)), brow=lerp(.6, -.2, u), wide=.6, tilt=.08, arms=(1.0, 1.75), blink=lt - .8)
        cam((lerp(-.45, .10, u), lerp(-.80, -.55, u), lerp(1.40, 1.30, u)), (.05, 1.3, 1.16), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_age(S, T):
    """About two thousand years. The box on the kitchen table, sea water runs from it, a small crab gets off; the hands go one tick on; Ziad wipes the glass... holds his breath."""
    P.kitchen(.75, win=1.55, look="nite27")
    P.table(.35, 1.10, .66)
    E, H, WL = gearbox(.92)
    E.location, E.rotation_euler = (.38, 1.15, 1.16), (0, 0, -.15)
    z = P.ziad((-.52, 1.75, 0), .40)
    D_ = W.Dots(70, (.30, .80, .58), .1, "drp")
    Q_ = np.random.default_rng(4).random((70, 4))
    U.lamplight(.5, (.3, 1.2, 1.1))

    def anim(t, lt, u):
        s = math.floor(3 * lt) + ease(min(1, 6 * ((3 * lt) % 1)))
        H[0].rotation_euler.y, H[1].rotation_euler.y = .06 * s, 1.2 + .22 * s
        for g_, r in WL:
            g_.rotation_euler.y = .3 * s * r
        a = (Q_[:, 0] + .9 * t) % 1
        D_.set(np.column_stack([.02 + .72 * Q_[:, 1], .98 - .05 * Q_[:, 2], .70 + .9 * (1 - a) * Q_[:, 3]]), .009 * (.4 + Q_[:, 2]))
        zi(T, t, z, (.50, -.44, 1.26, -.6, .3), (-.28, -.18, .95, -.2, .5), 1, yaw=.45, pitch=.06, brows=.8, blink=lt - .8)
        cam((lerp(-.30, .30, u), lerp(-.70, -.45, u), lerp(1.45, 1.35, u)), (.10, 1.4, 1.22), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_tick(S, T):
    """Ziad... in the soup something is ticking! Night, both heads over the pot, the lid between them hops: tick, tick; green light from below."""
    P.kitchen(.55, win=1.55, look="nite27")
    P.table(.0, .98, .66)
    p = U.Pot((.0, 1.0, .665), 1.05, soup=(.03, .34, .24))
    z, b = P.ziad((-.62, 1.62, 0), .55), U.burghi("chef")
    l = K.light("POINT", (.0, .82, 1.16), 10, (.30, 1, .66), .12)
    U.lamplight(.45, (0, 1.4, 1.2))

    def anim(t, lt, u):
        p.set(t, .2, .2)
        k = max(0, math.sin(PI * min(1, ((2 * lt) % 1) / .35)))
        p.L.location.z, p.L.rotation_euler = .335 + .09 * k, (0, .16 * k * (-1) ** int(2 * lt), 0)
        l.data.energy = 5 + 13 * k
        zi(T, t, z, (.40, -.36, 1.16, -.9, .2), (-.24, -.26, 1.0, -.3, .4), 1, yaw=.50, pitch=.14, brows=1, blink=lt - .9)
        bu(T, t, lt, b, .62, 1.55, -.45, look=(-.8, lerp(-.6, .1, seg(u, .1, .3) * (1 - seg(u, .6, .7)))), brow=-.8, wide=.9, tilt=-.07 * k, arms=(1.6, 1.2), blink=lt - 1.1)
        cam((lerp(.40, -.10, u), lerp(-.95, -.65, u), lerp(1.45, 1.38, u)), (.0, 1.4, 1.17), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_soup(S, T):
    """Straight down into the pot: the green soup turns, the raisins on it stand on the hours like a clock, and under them something with teeth turns: tick."""
    P.kitchen(.7, win=None)
    p = U.Pot((0, 1.6, .60), 1.6, soup=(.03, .34, .24))
    for c in list(p.L.children_recursive) + [p.L]:
        c.hide_render = True
    R_ = [U.raisin(None, .52, (0, 0, 0), i)[0] for i in range(12)]
    E, H, WL = gearbox(.5)
    E.rotation_euler.x = -PI / 2
    l = K.light("POINT", (.3, 1.3, 1.9), 18, (1, .8, .48), .2)

    def anim(t, lt, u):
        p.set(t, .1, .1)
        s = math.floor(2 * lt) + ease(min(1, 5 * ((2 * lt) % 1)))
        zz = 1.09
        for i, r in enumerate(R_):
            a = 2 * PI * i / 12 + .02 * s
            r.location = (.36 * math.sin(a), 1.6 + .36 * math.cos(a), zz + .01 * math.sin(3 * t + i))
            r.rotation_euler = (-1.2, 0, 0)
        E.location = (0, 1.6 - .02, lerp(.86, 1.06, ease(seg(u, .3, .8))))
        H[0].rotation_euler.y, H[1].rotation_euler.y = .1 * s, .5236 * s
        for g_, r in WL:
            g_.rotation_euler.y = .4 * s * r
        cam((lerp(.45, .06, ease(u)), lerp(.70, 1.35, u), lerp(2.35, 2.75, u)), (0, 1.6, 1.05), 24, roll=lerp(.25, -.05, u))
        return {}
    return anim
