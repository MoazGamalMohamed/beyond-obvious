"""FILM 30, scene 5: an X-ray machine of eight tons visits a box as big as a shoe box.

Lines: 0 Z to see the inside we need strong rays | 1 B I have a torch! | 2 Z and this machine weighs... eight tons! | 3 B eight tons... for a shoe box?! | 4 Z and in front of it policemen, clearing the streets! | 5 B make way! we have a box that ticks! | 6 Z look! thirty gears, one over the other! | 7 B and the tiny scholar? | 8 Z I do not see them | 9 B they are hiding! we go in and look!"""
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
    import oklo as OK
    import bronze as Z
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
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
SOURCES = [(2, 2, "Scientific American"), (4, 4, "Scientific American"), (6, 6, "UCL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_beep)), dict(t0=w(0) - .3, f=live(s_rays)), dict(t0=w(1) - .3, f=live(s_torch)), dict(t0=w(2) - .3, f=live(s_eight)), dict(t0=w(3) - .3, f=live(s_shoe)), dict(t0=w(4) - .3, f=live(s_police)),
            dict(t0=w(5) - .3, f=live(s_way)), dict(t0=w(6) - .3, f=live(s_shine)), dict(t0=g(6, .45), f=live(s_thirty)), dict(t0=w(7) - .3, f=live(s_and)), dict(t0=w(8) - .3, f=live(s_not)), dict(t0=w(9) - .3, f=live(s_in))]


def tr_(loc, rot=0., s=1.):
    """The lorry in terracotta with the machine under a cloth of cream on its back."""
    E, WH = Y.truck(loc, rot, s, (.46, .135, .040))
    x = Z.Xray((0, 2.4, 1.02), 1.0)
    x.E.parent = E
    x.E.location, x.E.scale = (0, 2.4, 1.02), (.86,) * 3
    for y in (1.8, 3.1):
        K.tube("stp", [(-1.0, y, 1.05), (-.95, y, 2.75), (0, y, 2.86), (.95, y, 2.75), (1.0, y, 1.05)], .022, Z.CREAM(), E)
    return E, WH, x


def s_beep(S, T):
    """Beep, beep. A street in gold evening light; from round the corner of the picture, backwards, comes something that fills the whole street: washing lines lift, a cat jumps."""
    Z.street()
    E, WH, x = tr_((0, 3.4, 0), PI)
    bl = [K.prim("uv_sphere", "bcn", K.pbr("z_bc%d" % i, (1, .5, .1), .3, emit=(1, .42, .05), es=0), E, loc=(q, 5.18, .95), radius=.075, segments=30, ring_count=20) for i, q in enumerate((-.85, .85))]

    def anim(t, lt, u):
        y = lerp(9.5, 5.4, u)
        E.location, E.rotation_euler = (0, y, .02 * math.sin(19 * t)), (0, .008 * math.sin(13 * t), PI)
        for w_ in WH:
            w_.rotation_euler.x = -2.2 * y
        x.set(t, .2)
        for i, o in enumerate(bl):
            OK.ES(o.data.materials[0], 2.6 * (math.sin(2 * PI * 1.4 * t) > 0))
        cam((lerp(-.9, .5, ease(u)), lerp(-2.2, -1.7, u), lerp(.40, 1.25, ease(u))), (0, 4.0, lerp(1.55, 1.7, u)), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_rays(S, T):
    """To see the inside we need strong rays. Ziad holds a hand in front of the lamp: we see the bones of it glow; he holds the stone up: nothing, black."""
    Z.gallery(.6)
    z = Z.ziad((-.30, 1.95, 0), .15)
    l = Z.Lump(.95)
    E, li = Z.torch()

    def anim(t, lt, u):
        l.set(0)
        k = ease(seg(u, .15, .5))
        l.E.location = (.42, 1.42, lerp(.95, 1.10, k))
        l.E.rotation_euler = (0, 0, .5 * u)
        E.location, E.rotation_euler = (.40, 1.86, 1.27), (.0, 0, .0)
        zi(T, t, z, (.70, -.22, 1.20, -.4, .3), (-.30, -.42, 1.12, -.6, .4), 1, yaw=.40, pitch=.05, brows=.3, blink=lt - 1.)
        cam((lerp(.55, -.20, ease(u)), lerp(-.75, -.55, u), lerp(1.45, 1.35, u)), (.08, 1.7, 1.18), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_torch(S, T):
    """I have a torch! Burghi presses his pocket lamp on the stone; click; it lights up his own face from below; the battery falls out."""
    Z.gallery(.42)
    Z.plinth((.40, 1.5, 0), .68, .32, Z.WD(1))
    l = Z.Lump(1.05)
    l.E.location = (.40, 1.5, .69)
    b = Z.burghi()
    E, li = Z.torch()
    ba = K.prim("cylinder", "bat", Z.NAVY(), None, radius=.022, depth=.09, vertices=36, bevel=.004)

    def anim(t, lt, u):
        l.set(0)
        k = ease(seg(u, .40, .55))
        on = u < .74 and not (.70 < u < .72)
        E.location = (lerp(-.02, -.18, k), lerp(1.28, 1.12, k), lerp(.96, .86, k))
        E.rotation_euler = (lerp(0, -1.9, k), 0, lerp(1.25, -.4, k))
        li.data.energy = 60 * on
        f = max(0, lt - .76 * 1.8)
        ba.location = (-.12 + .1 * f, 1.10, max(.03, .84 - 4 * f * f))
        ba.rotation_euler = (8 * f, 3 * f, 0)
        ba.hide_render = u < .74
        bu(T, t, lt, b, -.40, 1.5, .35 * (1 - k), look=(lerp(.8, .2, k), lerp(-.5, -.3, k)), wide=.3 + .5 * (u > .74), brow=.9 - 1.6 * (u > .74), tilt=.08 * math.sin(4 * lt), arms=(1.1, lerp(1.9, 1.7, k)), blink=lt - .6)
        cam((lerp(.45, -.15, ease(u)), lerp(-.75, -.55, u), lerp(1.25, 1.15, u)), (.0, 1.4, .98), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_eight(S, T):
    """And this machine weighs... eight tons! It is let down from the ceiling on chains; the floor tiles jump, the marble people hop on their pedestals."""
    Z.gallery(.9)
    x = Z.Xray((.0, 2.7, 1), 1.12)
    f = Z.statue("lady", (-1.85, 3.2, .3), .3, 1.)
    f.pose(0, a=(.45, -.35, 1.35), b=(-.5, -.2, .8))
    h = Z.statue("mason", (1.9, 3.2, .3), -.3, 1.)
    h.pose(0, a=(.5, -.35, 1.1), b=(-.4, -.35, 1.45))
    for q in (-1.85, 1.9):
        Z.plinth((q, 3.2, 0), .30, .36)
    C_ = [K.tube("chn", [(q, 2.75, 0), (q * .4, 2.75, 5)], .02, O.BRASS(), None) for q in (-.95, .95)]
    D = W.Dots(300, (.62, .54, .40), 0, "dus")
    r = np.random.default_rng(3).random((300, 4))

    def anim(t, lt, u):
        k = seg(u, .0, .52)
        z_ = 1.9 * (1 - k ** 2)
        b = max(0, lt - .52 * (lt / max(u, 1e-3)))
        x.E.location.z = z_
        x.E.rotation_euler.z = .06 * math.sin(2 * t) * (1 - k)
        for o in C_:
            o.location.z = z_ + 2.25
        x.set(t, seg(u, .60, .80))
        j = abs(math.sin(16 * b)) * math.exp(-4 * b) * .16 if b > 0 else 0
        f.R.location.z, h.R.location.z = .30 + j, .30 + .8 * j
        a = 2 * PI * r[:, 0]
        q = 1 - math.exp(-3 * b)
        D.set(np.column_stack([(1.1 + .9 * r[:, 1] * q) * np.cos(a), 2.6 + (.5 + .8 * r[:, 1] * q) * np.sin(a), .05 + .5 * r[:, 2] * q]), .024 * r[:, 3] * (b > 0) * math.exp(-1.2 * b))
        s_ = .05 * math.exp(-5 * b) * math.sin(50 * b) if b > 0 else 0
        cam((lerp(-.90, .35, ease(u)), -1.35, lerp(.75, 1.25, u) + s_), (0, 2.8, 1.25 + s_), 21, roll=s_ * .8)
        return {}
    return anim


def s_shoe(S, T):
    """Eight tons... for a shoe box?! Burghi, shoe box in one claw, looks from it up, up, up the machine; opens the box: a single red shoe."""
    Z.gallery(.9)
    x = Z.Xray((.95, 2.9, 0), 1.25)
    b = Z.burghi()
    bx = K.empty("shb", (0, 0, 0))
    K.prim("cube", "shb", Z.CREAM(), bx, scale=(.17, .10, .055), size=2, bevel=.004)
    ld = K.empty("shl", (0, .10, .058), bx)
    K.prim("cube", "shb", Z.TERRA(), ld, loc=(0, -.10, .010), scale=(.178, .108, .014), size=2, bevel=.004)
    sh = K.tube("sho", [(-.10, 0, .02), (-.02, 0, .035), (.06, 0, .06), (.09, 0, .09)], .042, Z.NAVY(), bx, [.8, 1.1, 1., .9])

    def anim(t, lt, u):
        x.set(t, .5)
        k = ease(seg(u, .62, .82))
        bx.location, bx.rotation_euler = (.02, 1.12, .92 + .01 * math.sin(3 * t)), (0, .05, .1)
        ld.rotation_euler.x = -1.9 * k
        sh.location.z = .05 * k
        up = seg(u, .12, .42) * (1 - seg(u, .55, .64))
        bu(T, t, lt, b, -.35, 1.55, .30, look=(.6 * up + .5, lerp(-.5, 1, up)), wide=.4 + .6 * up, brow=-.7, tilt=-.12 * up, arms=(1.0, 1.65), blink=lt - .9)
        cam((lerp(-.70, .20, ease(u)), lerp(-1.05, -.65, u), lerp(1.0, 1.35, u)), (.12, 1.9, lerp(1.25, 1.02, k)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_police(S, T):
    """And in front of it policemen, clearing the streets: two round officers walk ahead of the lorry with big gloves; a donkey, no: a horse of marble is carried aside; chairs hop away."""
    Z.street()
    E, WH, x = tr_((0, 6.4, 0), 0, .92)
    F_ = [Z.folk("officer", (q, 2.4, 0), 0, 1.05) for q in (-.72, .72)]
    ch = []
    for i, q in enumerate((-1.3, .2, 1.4)):
        c = K.empty("chr", (q, 1.6, 0))
        K.prim("cylinder", "chr", Z.NAVY(), c, loc=(0, 0, .42), radius=.17, depth=.035, vertices=50, bevel=.008)
        for a in range(4):
            K.tube("chr", [(.13 * math.cos(a * PI / 2 + .8), .13 * math.sin(a * PI / 2 + .8), .4), (.17 * math.cos(a * PI / 2 + .8), .17 * math.sin(a * PI / 2 + .8), 0)], .013, Z.NAVY(), c)
        ch.append(c)

    def anim(t, lt, u):
        y = lerp(7.0, 5.3, u)
        E.location, E.rotation_euler = (0, y, .02 * math.sin(19 * t)), (0, .006 * math.sin(13 * t), 0)
        for w_ in WH:
            w_.rotation_euler.x = 2.2 * y
        x.set(t, .2)
        for i, f in enumerate(F_):
            s_ = math.sin(7 * t)
            f.R.location = (-.72 + 1.44 * i, lerp(2.9, 1.85, u), .03 * abs(s_))
            v = (.55 + .25 * math.sin(5 * t + i), -.25, 1.42)
            f.pose(t, look=(.5 - i, .1), yaw=.25 - .5 * i, brow=-.6, talk=.5 + .5 * math.sin(17 * t), a=v if i else (.40, -.40, 1.15), b=(-.40, -.40, 1.15) if i else (-v[0], v[1], v[2]), blink=lt - .8 - .4 * i)
        for i, c in enumerate(ch):
            k = seg(u, .05 + .10 * i, .55 + .10 * i)
            d = -1 if i < 1 else 1
            c.location = ((-1.3, .2, 1.4)[i] + d * 1.5 * k, 1.2, .22 * abs(math.sin(4 * PI * k)))
            c.rotation_euler = (0, .25 * d * math.sin(4 * PI * k), 0)
        cam((lerp(.85, -.45, ease(u)), lerp(-1.6, -1.25, u), lerp(.85, 1.35, u)), (0, 3.4, 1.35), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_way(S, T):
    """Make way! We have a box that ticks! Burghi stands on the lorry's roof, a pot lid in each claw: bang, bang; the washing on the lines whips past his head."""
    Z.street(1., "hon30", 8)
    E, WH, x = tr_((0, 4.6, 0), 0, .80)
    b = Z.burghi()
    L_ = [V.lathe("pld", [(.19, 0), (.19, .01), (.11, .04), (.02, .05), (.02, .08), (0, .08)], O.BRASS(), None, n=70) for _ in range(2)]

    def anim(t, lt, u):
        y = lerp(5.4, 3.7, u)
        E.location = (0, y, .02 * math.sin(19 * t))
        for w_ in WH:
            w_.rotation_euler.x = 2.2 * y
        x.set(t, .2)
        k = abs(math.sin(2 * PI * 1.25 * lt)) ** .7
        zz = 1.92
        for i, o in enumerate(L_):
            q = -1 if i == 0 else 1
            o.location = (q * (.05 + .34 * k), y - 1.12, zz + .66 + .04 * k)
            o.rotation_euler = (0, q * PI / 2, 0)
        bu(T, t, lt, b, .0, y - .72, .0, z=zz + .03 * (1 - k), look=(.6 * math.sin(3 * lt), .1), wide=.6, brow=.9, tilt=.07 * math.sin(5 * lt), arms=(1.5 + .3 * k, 1.5 + .3 * k), blink=lt - 1.2)
        cam((lerp(-.95, .60, ease(u)), y - 3.3, lerp(1.30, 2.0, u)), (0, y - .6, 2.42), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def layers(par, m=None, s=1.):
    """Thirty gears in a cloud, one over the other, each at its own depth. Returns the list of (empty, speed)."""
    q = random.Random(7)
    P_ = [(0, 0, .42, 64, 0), (.20, .22, .20, 32, 1), (-.24, .20, .22, 36, 1), (.26, -.18, .19, 30, 1), (-.20, -.24, .24, 38, 2), (.02, .34, .15, 24, 2), (.36, .04, .16, 26, 2), (-.38, .0, .15, 24, 2), (.05, -.36, .17, 27, 1), (0, 0, .16, 27, 3)]
    out = []
    for i in range(30):
        if i < 10:
            x, z, r, n, d = P_[i]
        else:
            a, R_ = q.uniform(0, 2 * PI), q.uniform(.10, .46)
            x, z, r, d = R_ * math.sin(a), R_ * math.cos(a) * .95, q.uniform(.055, .13), i % 5
            n = int(150 * r) + 7
        g_ = Z.gear(r * s, n, par, (x * s, (-.10 + .055 * d + .004 * i) * s, z * s), m or (Z.BRZ(), mat("z_br2", (.50, .22, .060), .28, coat=.8), mat("z_br3", (.72, .47, .15), .22, coat=.8))[i % 3], .018 * s, 4 + i % 2)
        out.append((g_, (1 if i % 2 else -1) * .42 / r))
    return out


def s_shine(S, T):
    """Look! The room is dark; the panel hums, the stone turns on its plate, blue light runs through it from top to bottom."""
    Z.gallery(.16)
    x = Z.Xray((.0, 2.6, 0), 1.2)
    l = Z.Lump(1.05, par=x.T)
    l.E.location = (0, 0, .36)
    b = K.prim("cube", "bem", K.pbr("z_bem", (.3, .8, 1), 1., emit=(.36, .84, 1), es=1.3, alpha=.22), x.E, scale=(.62, .20, .012), size=2)
    z, bb = Z.ziad((-1.35, 1.7, 0), .75), Z.burghi()

    def anim(t, lt, u):
        l.set(0)
        x.set(1.6 * t, 1)
        b.location = (0, -.05, lerp(1.35, .70, (lt * .7) % 1))
        zi(T, t, z, (.52, -.42, 1.20, -.6, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, brows=.8, blink=lt - 1.)
        bu(T, t, lt, bb, 1.35, 1.65, -.7, look=(-.8, .2), wide=.8, brow=.3, tilt=-.08, arms=(1.6, 1.3), blink=lt - .7)
        cam((lerp(.70, -.25, ease(u)), lerp(-1.6, -1.05, u), lerp(1.55, 1.25, u)), (.0, 2.3, 1.10), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_thirty(S, T):
    """Thirty gears, one over the other! On the dark screen the stone turns to glass and falls apart into layers; we fly between the wheels, all of them turning."""
    Z.air("nav30", .45)
    K.light("AREA", (-1.6, -.6, 2.6), 46, (.42, .84, 1), 1., (0, 2.2, 1.2)).visible_glossy = False
    K.light("AREA", (1.8, .4, 1.8), 40, (1, .74, .40), 1., (0, 2.2, 1.2)).visible_glossy = False
    E = K.empty("lay", (0, 2.3, 1.2))
    G_ = layers(E, None, 1.45)
    y0 = [g_.location.y for g_, _ in G_]
    o = K.prim("ico_sphere", "gls", K.pbr("z_gho", (.40, .85, .95), .1, coat=1., emit=(.36, .84, 1), es=.35, alpha=.10), E, scale=(.80, .30, .74), subdivisions=5)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .75))
        for (g_, v), y in zip(G_, y0):
            g_.location.y = y * (1 + 4.2 * k)
            g_.rotation_euler.y = v * .6 * t
        o.hide_render = u > .30
        E.rotation_euler = (0, 0, lerp(-.25, .85, ease(u)))
        cam((lerp(-.25, .20, u), lerp(-.30, .30, ease(u)), lerp(1.25, 1.40, u)), (0, 2.3, 1.2), lerp(25, 21, u), roll=lerp(-.05, .08, u))
        return {}
    return anim


def screen(k=1.):
    """A blue X-ray picture on a big frame. Returns its empty."""
    E = K.empty("scr", (0, 0, 0))
    K.prim("cube", "scr", Z.WD(0), E, scale=(.86, .03, .60), size=2, bevel=.012)
    K.prim("cube", "scr", K.pbr("z_scr", (.01, .05, .09), .3, emit=(.02, .12, .20), es=.6), E, loc=(0, -.032, 0), scale=(.81, .004, .55), size=2)
    m = K.pbr("z_xg", (.4, .85, 1), .5, emit=(.40, .86, 1), es=.9, alpha=.34)
    return E, layers(E, m, .88)


def s_and(S, T):
    """And the tiny scholar? Burghi with his nose on the blue picture, a magnifying glass before one eye: an eye as large as a plate."""
    Z.gallery(.30)
    E, G_ = screen()
    E.location, E.rotation_euler.z = (.42, 2.0, 1.12), -.18
    for g_, _ in G_:
        g_.location.y -= .06
    b = Z.burghi()
    mg = K.empty("mag", (0, 0, 0))
    K.prim("torus", "mag", O.BRASS(), mg, rot=(PI / 2, 0, 0), major_radius=.125, minor_radius=.013, major_segments=70)
    K.tube("mag", [(0, 0, -.13), (.02, 0, -.34)], .016, O.WOOD(1), mg)
    K.prim("uv_sphere", "mag", Z.CREAM(), mg, loc=(0, .01, 0), scale=(.118, .02, .118), segments=50, ring_count=30)
    pp = K.prim("uv_sphere", "mag", G.INK(), mg, loc=(0, -.012, 0), scale=(.048, .012, .055), segments=40, ring_count=24)
    K.light("AREA", (-1.2, .1, 1.7), 26, (.42, .84, 1), .8, (-.3, 1.4, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        for g_, v in G_:
            g_.rotation_euler.y = .5 * v * t
        x = lerp(-.50, -.30, ease(u))
        mg.location = (x + .17, 1.06, 1.20 + .012 * math.sin(3 * lt))
        pp.location.x = .035 * math.sin(2.6 * lt)
        bu(T, t, lt, b, x, 1.45, .20, look=(.8 * math.sin(2.6 * lt), 0), wide=.7, brow=-.4, tilt=.08, arms=(1.0, 1.95), blink=lt - 1.)
        cam((lerp(.55, -.10, ease(u)), lerp(-.75, -.50, u), lerp(1.40, 1.25, u)), (.0, 1.5, 1.12), 22, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_not(S, T):
    """I do not see them. Ziad before the picture; the blue wheels turn over his face."""
    Z.gallery(.35)
    E, G_ = screen()
    E.location, E.rotation_euler.z = (.10, 2.65, 1.30), 0
    E.scale = (1.35,) * 3
    for g_, _ in G_:
        g_.location.y -= .06
    z = Z.ziad((-.22, 1.75, 0), .12)
    K.light("AREA", (.9, .3, 1.8), 30, (.42, .84, 1), .8, (-.2, 1.7, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        for g_, v in G_:
            g_.rotation_euler.y = .5 * v * t
        zi(T, t, z, (.44, -.34, 1.12, -.3, .8), (-.42, -.34, 1.12, -.3, .8), 1, yaw=.16 * math.sin(3 * lt), tilt=.10 * u, brows=.7, blink=lt - .7)
        cam((lerp(-.45, .10, u), lerp(-.55, -.40, u), lerp(1.35, 1.42, u)), (-.02, 1.8, 1.32), 23, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_in(S, T):
    """They are hiding! We go in and look! Burghi takes a run; Ziad holds him by the bow tie; both are sucked into the blue picture and get small."""
    Z.gallery(.35)
    E, G_ = screen()
    E.location = (.0, 3.3, 1.25)
    E.scale = (1.9,) * 3
    for g_, _ in G_:
        g_.location.y -= .06
    z, b = Z.ziad((-.6, 1.5, 0), PI), Z.burghi()
    l = K.light("POINT", (0, 2.6, 1.3), 10, (.42, .84, 1), .3)
    D = W.Dots(200, (.46, .88, 1), 1.4, "stv")
    q = np.random.default_rng(8).random((200, 4))
    zs, bs = z.scale.copy(), b.scale.copy()

    def anim(t, lt, u):
        for g_, v in G_:
            g_.rotation_euler.y = (.5 + 2 * u) * v * t
        l.data.energy = 10 + 60 * u ** 2
        k = seg(u, .55, .98) ** 2
        s_ = math.sin(9 * t)
        y = lerp(1.25, 1.75, ease(seg(u, .0, .55)))
        z.location = (lerp(-.62, -.12, k), lerp(y + .1, 3.0, k), lerp(0, 1.15, k))
        z.rotation_euler = (0, 0, PI + 4 * k)
        zi(T, t, z, (.40, -.35 * s_, 1.25, -.4, .6), (-.40, .35 * s_, 1.25, -.4, .6), 1, yaw=.3, brows=.8, blink=lt - 1.)
        z.scale = zs * lerp(1, .10, k)
        bu(T, t, lt, b, lerp(.45, .10, k), lerp(y, 3.0, k), PI - .5 * (1 - k) + 6 * k, z=lerp(.05 * abs(s_), 1.2, k), look=(.5, .2), wide=.8, brow=.9, tilt=.10 * s_, arms=(1.6 + .5 * s_, 1.6 - .5 * s_), blink=lt - .8)
        b.scale = bs * lerp(1, .10, k)
        a = (q[:, 0] + (.4 + u) * t) % 1
        r = 1.2 * (1 - a) ** 1.2
        h = 2 * PI * q[:, 1] + 5 * a
        D.set(np.column_stack([r * np.cos(h), lerp(.6, 3.1, a), 1.25 + r * np.sin(h)]), .009 * seg(u, .4, .7) * (.3 + q[:, 3]))
        cam((lerp(-.60, .10, ease(u)), lerp(-1.6, .40, u ** 2), lerp(1.55, 1.30, u)), (0, 2.8, 1.18), 22, roll=lerp(.03, -.25, u ** 2))
        return {}
    return anim
