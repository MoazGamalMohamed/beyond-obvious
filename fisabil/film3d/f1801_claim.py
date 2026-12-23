"""FILM 18, scene 1: a report of loss.

Lines: (a bird; a second sun; the wood falls) 0 B eighty million trees! They fell in one moment! | 1 Z and nobody knows who felled them | 2 B I am Burghi, of the insurance company, and I shall pay nothing! | 3 Z before we pay we find out who did it | 4 B when did this happen? |
5 Z on the morning of a day in the year 1908, in Siberia | 6 B and what did they find at the place? | 7 Z they found no hole, no big stone and no trace of anybody | 8 B this is a swindle! I shall write: refused! (a last tree falls on the stamp)
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Royal Museums Greenwich"), (5, 5, "Scientific American"), (7, 7, "APS News 2018")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_bird)), dict(t0=2.0, f=live(s_fall)), dict(t0=w(0) - .3, f=live(s_count)), dict(t0=w(1) - .3, f=live(s_stump)), dict(t0=w(2) - .3, f=live(s_office)), dict(t0=w(3) - .3, f=live(s_form)), dict(t0=w(4) - .3, f=live(s_when)),
            dict(t0=w(5) - .3, f=live(s_train)), dict(t0=w(6) - .3, f=live(s_spoon)), dict(t0=w(7) - .3, f=live(s_empty)), dict(t0=w(8) - .3, f=live(s_refuse))]


def bird(loc, s=1., rot=0.):
    """A small round amber bird. act(t, head, wing)."""
    E = K.empty("brd", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    b, c = R.mat("bdb", (.44, .17, .025), .9, bump=.6, bscale=30), R.mat("bdc", (.72, .56, .28), .9, bump=.5, bscale=30)
    K.prim("uv_sphere", "bd", b, E, loc=(0, 0, .10), rot=(.35, 0, 0), scale=(.075, .105, .080), segments=40, ring_count=24)
    K.prim("uv_sphere", "bd", c, E, loc=(0, -.030, .085), scale=(.062, .080, .066), segments=36, ring_count=22)
    H = K.empty("bh", (0, -.075, .175), E)
    K.prim("uv_sphere", "bd", b, H, scale=(.058, .060, .056), segments=36, ring_count=22)
    U = K.prim("cone", "bd", A.BRASS(), H, loc=(0, -.075, .002), rot=(PI / 2, 0, 0), radius1=.018, radius2=.001, depth=.05, vertices=20)
    L_ = K.prim("cone", "bd", A.BRASS(), H, loc=(0, -.070, -.010), rot=(PI / 2, 0, 0), radius1=.014, radius2=.001, depth=.04, vertices=20)
    for q in (-1, 1):
        K.prim("uv_sphere", "bd", A.BLACK(), H, loc=(q * .036, -.040, .014), radius=.013, segments=18, ring_count=12)
        K.tube("bd", [(q * .025, .0, .03), (q * .028, -.01, 0)], .006, A.BRASS(), E)
    K.prim("uv_sphere", "bd", b, E, loc=(0, .135, .075), rot=(-.3, 0, 0), scale=(.026, .085, .012), segments=24, ring_count=12)
    WG = [K.prim("uv_sphere", "bd", b, E, loc=(q * .070, .025, .11), scale=(.018, .075, .046), segments=26, ring_count=14) for q in (-1, 1)]

    def act(t, open_=0., yaw=0., flap=0.):
        L_.rotation_euler.x = PI / 2 + .6 * open_
        H.rotation_euler = (-.2 * open_, 0, yaw)
        for q, o in zip((-1, 1), WG):
            o.rotation_euler.y = -q * flap * (.6 + .9 * math.sin(t * 34))
    return E, act


def s_bird(S, T):
    """Dawn. A small bird sings on the tip of a larch over a green sea of trees; then a second sun rises behind it, wanders over the sky, too fast; the bird falls silent."""
    A.air("dawn")
    A.ground((200, 200), 60, .8, 5)
    WD = A.Wood(430, 5, (-30, 30, 2.4, 60), h=(2.2, 3.6))
    K.tube("tw", [(-.55, .05, 1.92), (-.1, .0, 2.02), (.35, -.02, 2.06), (.8, .06, 2.20)], .022, A.BARK(), None, [1.3, 1, .8, .4])
    for i in range(16):
        x = -.45 + .075 * i
        K.tube("tw", [(x, 0, 2.0 + .10 * (x + .5)), (x + .05, .10 * (-1) ** i, 2.01 + .10 * (x + .5) + .02 * (i % 3))], .012, A.LEAF(), None, [1, .3])
    E, act = bird((.02, 0, 2.045), 1.25, -.5)
    FB = K.prim("ico_sphere", "fb", K.pbr("fbm", (1, .7, .3), .5, emit=(1, .62, .20), es=7), None, radius=1.3, subdivisions=4)
    TL = W.Dots(260, (1, .50, .08), 2.2, "tl")
    q = np.random.default_rng(3).random((260, 4))
    l = K.light("SUN", (6, 9, 5), 0, (1, .70, .30), .03, (0, 0, 2))
    K.light("AREA", (-1.4, -2.2, 3.2), 60, (1, .80, .48), .8, (0, 0, 2.1)).visible_glossy = False
    a0, b0 = Vector((52, 100, 34)), Vector((-12, 100, 17))

    def anim(t, lt, u):
        WD.fall(None, lt, .03)
        k = seg(u, .42, 1)
        act(lt, (abs(math.sin(lt * 17)) * (u < .46)), lerp(0, -1.0, ease(seg(u, .5, .62))))
        p = a0.lerp(b0, k)
        FB.location = p if k > 0 else (0, 0, -60)
        d = (b0 - a0).normalized()
        f = q[:, 0]
        TL.set(np.column_stack([p[j] - d[j] * 40 * f + (q[:, j + 1] - .5) * (1 + 3 * f) for j in range(3)]), ((.15 + .5 * q[:, 3]) * (1 - f) * (k > 0)) + 1e-5)
        l.data.energy = 7 * k
        cam((lerp(-.55, .25, ease(u)), lerp(-1.75, -1.35, u), lerp(2.05, 2.28, u)), (.02, .4, lerp(2.20, 2.26, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_fall(S, T):
    """White gold light; silence; a wall of wind: from above, all the trees of the world lie down in a ring that runs to the horizon."""
    A.air("dawn", .9)
    A.ground((260, 260), 60, .25, 5)
    WD = A.Wood(950, 8, (-36, 36, -6, 62), h=(2.4, 4.0))
    DU = W.Dots(2600, (.62, .40, .15), .2, "du")
    q = np.random.default_rng(3).random((2600, 4))
    l = K.light("POINT", (0, 24, 14), 0, (1, .76, .36), 3)
    c = (0., 24.)

    def anim(t, lt, u):
        r = 46 * seg(u, .16, .95) ** 1.15
        WD.fall(A.ring(c, r), lt)
        an = 2 * PI * q[:, 0]
        rr = r * (.94 + .10 * q[:, 1])
        DU.set(np.column_stack([c[0] + rr * np.cos(an), c[1] + rr * np.sin(an), .2 + 2.8 * q[:, 2] ** 2]), (.03 + .12 * q[:, 3]) * (r > .5) * (1 - .5 * u) + 1e-5)
        l.data.energy = 160000 * math.exp(-((u - .10) / .07) ** 2)
        sh = .10 * math.sin(lt * 55) * math.exp(-abs(u - .5) * 5)
        cam((lerp(6, -5, ease(u)), lerp(-14, -12, u), lerp(7, 17, ease(u)) + sh), (0, lerp(16, 20, u), 0), 22, roll=lerp(.10, -.06, u))
        return {}
    return anim


def stand(seed=11, n=360, look="dawn", clear=3.0, far=46, k=1.):
    """The place afterwards; all trees point towards us."""
    return A.fallen(seed, n, look, clear, far, k), None


def s_count(S, T):
    """Eighty million trees! They fell in one moment! Burghi with his bowler stands on a trunk, counts them with a huge counting frame of beads, whose beads run out; behind him fallen trees to the horizon."""
    stand()
    TR = K.tube("bt", [(-2.6, 1.1, .20), (0, .95, .24), (2.8, 1.2, .18)], .22, A.BARK(), None, [1.1, 1, .85])
    b = A.burghi()
    F = K.empty("ab", (.62, .62, .55))
    for x in (-.32, .32):
        K.prim("cube", "ab", A.WOOD(), F, loc=(x, 0, .40), scale=(.022, .03, .42), size=2, bevel=.006)
    BD = []
    for r in range(6):
        z_ = .12 + .12 * r
        K.tube("ab", [(-.32, 0, z_), (.32, 0, z_)], .006, A.BRASS(), F)
        for i in range(8):
            BD.append((K.prim("uv_sphere", "bd", (A.REDB, A.AMBER, A.LEAF)[r % 3]() if r % 3 != 1 else R.mat("abm", (.70, .32, .03), .4, coat=.6), F, loc=(0, 0, z_), scale=(.028, .040, .040), segments=24, ring_count=14), r, i, z_))
    A.key(1., (0, .9, 1.2))

    def anim(t, lt, u):
        for o, r, i, z_ in BD:
            g = ease(seg(u, .06 + .10 * r + .011 * i, .12 + .10 * r + .011 * i))
            o.location.x = lerp(-.285 + .058 * i * .95, .285 - .058 * (7 - i) * .95, g)
        F.rotation_euler = (-.1, .04 * math.sin(lt * 9), -.25)
        s = math.sin(lt * 11)
        bu(T, t, lt, b, -.05, 1.0, .1, z=.40, look=(.7, -.2 + .5 * (u > .8)), wide=.9, brow=.6, tilt=.08 * math.sin(lt * 4), arms=(1.75 + .22 * s, 1.2), blink=lt - 1.6)
        cam((lerp(-1.6, .75, ease(u)), lerp(-1.6, -2.5, u), lerp(1.1, 2.0, u)), (.12, 1.4, lerp(1.25, 1.18, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_stump(S, T):
    """And nobody knows who felled them. Ziad kneels by a broken trunk as thick as a table, passes the lens over the splinters; the camera goes through the lens: rings and resin."""
    stand(4, 260)
    K.tube("st", [(.35, 1.0, -.1), (.36, 1.0, .35), (.38, 1.02, .62)], .34, A.BARK(), None, [1.2, 1, .95])
    q = random.Random(2)
    for i in range(46):
        a, r = q.uniform(0, 6.3), .30 * math.sqrt(q.random())
        K.prim("cone", "sp", R.mat("spl", (.62, .36, .12), .8, bump=.6, bscale=30), None, loc=(.38 + r * math.cos(a), 1.02 + r * math.sin(a), .64), rot=(q.uniform(-.2, .2), q.uniform(-.2, .2), 0), radius1=.055, radius2=.004, depth=q.uniform(.16, .52), vertices=5)
    z = A.ziad((-.42, 1.15, -.28), .75)
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", A.BRASS(), LN, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.016, major_segments=70)
    K.prim("uv_sphere", "ln", K.pbr("lng", (.9, 1, .8), .02, coat=1., alpha=.12), LN, scale=(.145, .02, .145), segments=50, ring_count=24)
    K.tube("ln", [(0, 0, -.16), (0, 0, -.38)], .020, A.WOOD(), LN)
    A.key(1.1, (0, 1, .9))

    def anim(t, lt, u):
        P = Vector((lerp(.10, .52, ease(u)), .66, lerp(.88, .98, math.sin(PI * u))))
        LN.location, LN.rotation_euler = P, (0, .22, .1)
        zi(T, t, z, A.grip(z, P + Vector((-.06, .02, -.30)), -1.4, .8), None, 1., brows=.35, yaw=.12, pitch=.34, lean=.16, blink=lt - 1.6)
        cam((lerp(1.25, .25, ease(u)), lerp(-.75, -.55, u), lerp(.75, 1.15, u)), (.18, 1.0, lerp(.95, .92, u)), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_office(S, T):
    """I am Burghi, of the insurance company! And I shall pay nothing! His small suitcase opens and unfolds: a desk, a lamp, a sign, a cash box with three locks, in the middle of the wood; he sits down behind it and turns the key three times."""
    stand(7, 300)
    b = A.burghi()
    DK = K.empty("dk", (0, .78, 0))
    TP = K.prim("cube", "dk", A.LEATH(), DK, loc=(0, 0, .70), scale=(.62, .26, .035), size=2, bevel=.012)
    K.prim("cube", "dk", A.WOOD(), DK, loc=(0, 0, .738), scale=(.59, .235, .008), size=2, bevel=.004)
    LG = [K.empty("lg", (sx * .52, sy * .18, .68), DK) for sx in (-1, 1) for sy in (-1, 1)]
    for e in LG:
        K.tube("dk", [(0, 0, 0), (0, 0, -.68)], .020, A.BRASS(), e)
    SG = K.empty("sg", (0, .20, .74), DK)
    for x in (-.5, .5):
        K.tube("sg", [(x, 0, 0), (x, 0, 1.12)], .014, A.BRASS(), SG)
    D.picture("shop", "s18_shop.png", 1.04, .23, SG, .1, (0, -.012, 1.12))
    K.prim("cube", "sg", A.WOOD(), SG, loc=(0, .012, 1.12), scale=(.545, .014, .135), size=2, bevel=.01)
    BX = K.empty("bx", (-.34, -.04, .75), DK)
    K.prim("cube", "bx", A.STEEL(), BX, loc=(0, 0, .09), scale=(.14, .10, .09), size=2, bevel=.015)
    LK = []
    for i in range(3):
        e = K.empty("lk", (-.08 + .08 * i, -.112, .10), BX)
        K.prim("cylinder", "lk", A.BRASS(), e, rot=(PI / 2, 0, 0), radius=.026, depth=.02, vertices=30)
        K.prim("cube", "lk", A.BLACK(), e, loc=(0, -.012, 0), scale=(.004, .003, .014), size=2)
        LK.append(e)
    LM = K.empty("lm", (.42, 0, .75), DK)
    K.tube("lm", [(0, 0, 0), (0, .05, .18), (-.05, .0, .32)], .012, A.BRASS(), LM)
    V.lathe("lm", [(.10, 0), (.07, .06), (.02, .09), (0, .09)], R.mat("lms", (.03, .20, .08), .4, coat=.6), LM, n=40).location = (-.06, -.02, .27)
    K.light("POINT", (.36, .74, 1.0), 5, (1, .66, .28), .04)
    A.key(1.1, (0, .9, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .22))
        for i, e in enumerate(LG):
            e.rotation_euler.y = (1 if i > 1 else -1) * PI / 2 * (1 - k) * -1
        DK.location.z = -.66 * (1 - k)
        g = ease(seg(u, .18, .34))
        SG.rotation_euler.x = -PI / 2 * (1 - g) + .10 * math.sin(lt * 14) * math.exp(-max(0, u - .34) * 16) * (u > .34)
        for o in (BX, LM):
            o.scale = (max(1e-3, ease(seg(u, .26, .38))),) * 3
        for i, e in enumerate(LK):
            e.rotation_euler.y = PI / 2 * ease(seg(u, .56 + .12 * i, .64 + .12 * i))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .02, 1.36, 0, z=.06 + .30 * math.sin(PI * seg(u, .0, .2)), look=(-.4 * (u > .55), -.6 * (u > .55)), wide=.6, brow=.9, nod=.12 * (u > .55), tilt=.06 * s, arms=(1.3, 1.35 + .1 * math.sin(lt * 9) * (u > .55)), blink=lt - 2.0)
        cam((lerp(.9, -.55, ease(u)), lerp(-1.9, -1.45, u), lerp(1.9, 1.35, u)), (0, .95, lerp(1.05, 1.20, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_form(S, T):
    """Before we pay we find out who did it. Ziad lets the form drop: it unrolls over trunks, up and down like a road, to the horizon; every box is empty."""
    h, WD = stand(9, 260, clear=4.4)
    F = A.Form(.46, 110, 26)
    RO = K.prim("cylinder", "ro", A.PAPER(), None, radius=1, depth=.47, vertices=50)
    z = A.ziad((-.62, 1.0, 0), .20)
    for i in range(7):
        K.tube("lg", [(-2.4 + .3 * (i % 2), 3.0 + 2.2 * i, .10), (2.8, 3.3 + 2.2 * i + .4 * math.sin(i * 2), .16)], .15 + .03 * (i % 3), A.BARK(), None)
    A.key(1.1, (-.3, 1.3, 1.2))

    def path(d):
        if d < 1.15:
            f = d / 1.15
            return Vector((.12, .62 + .55 * f * f, 1.30 - 1.24 * f ** 1.3))
        y = 1.17 + (d - 1.15) * .97
        zz = .05 + sum(.30 * math.exp(-((y - 3.1 - 2.2 * i) / .30) ** 2) for i in range(7))
        return Vector((.12 + .5 * math.sin((y - 1.17) * .35), y, zz))

    def anim(t, lt, u):
        L_ = lerp(1.2, 17, ease(seg(u, .14, .95)))
        F.set(lambda q: (path(q * L_), Vector((1, 0, 0))), Vector((0, -.004, .006)))
        r = .05 + .16 * (1 - L_ / 17)
        RO.location, RO.scale, RO.rotation_euler = path(L_) + Vector((0, .03, r)), (r, r, 1), (L_ * 5, PI / 2, 0)
        zi(T, t, z, A.grip(z, (.10, .74, 1.30), -1.3, .9), A.grip(z, (-.10, .64, 1.33), -1.3, .9), 1., brows=.3, yaw=.25 * math.sin(lt * .9), pitch=.10, lean=.04, blink=lt - 1.9)
        cam((lerp(1.35, .45, ease(u)), lerp(-1.4, -1.9, u), lerp(1.05, 2.25, ease(u))), (lerp(-.15, .05, u), lerp(1.2, 3.2, u), lerp(1.15, .85, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_when(S, T):
    """When did this happen? Burghi's pen hangs over a box; his eyes above the edge of the paper, very near; a big drop of ink falls."""
    stand(12, 180)
    b = A.burghi()
    BR = K.empty("br", (0, .55, .98))
    BR.rotation_euler = (.62, 0, 0)
    K.prim("cube", "br", A.WOOD(), BR, scale=(.52, .34, .014), size=2, bevel=.008)
    K.prim("cube", "br", A.PAPER(), BR, loc=(0, 0, .018), scale=(.47, .30, .003), size=2)
    o = D.picture("frmh", "s18_form.png", .52, .143, BR, .0, (0, .20, .024), (-PI / 2, 0, 0))
    for i in range(4):
        for x0, x1 in ((-.42, .10), (.18, .42)):
            y = .06 - .10 * i
            A.frame([(x0, y - .03, .023), (x1, y - .03, .023), (x1, y + .03, .023), (x0, y + .03, .023), (x0, y - .03, .023)], .0025, A.INK(), BR)
    PN = K.empty("pn", (0, 0, 0), BR)
    K.tube("pn", [(0, 0, 0), (.03, .05, .10), (.12, .18, .36)], .014, A.REDB(), PN, [.25, 1, .9])
    IK = K.prim("uv_sphere", "ik", A.INK(), BR, loc=(-.1, .06, .024), scale=(.03, .03, .003), segments=40, ring_count=12)
    A.key(1.1, (0, .7, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, 1.12, 0, z=.12, look=(.3 * math.sin(lt * 1.7), -.4 + .9 * (u > .45)), wide=.8, brow=-.3, nod=.10, tilt=.08 * math.sin(lt * 2), arms=(1.3, 1.5), blink=lt - .8)
        PN.location = (-.12 + .03 * s, .06, .06 + .03 * math.cos(lt * 4))
        k = ease(seg(u, .35, .8))
        IK.scale = (.055 * k + 1e-4, .050 * k + 1e-4, .003)
        cam((lerp(.6, -.3, ease(u)), lerp(-.75, -.45, u), lerp(1.75, 1.55, u)), (0, .8, 1.12), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_train(S, T):
    """On the morning of a day in 1908, in Siberia. A small steam train crawls through a green wood without end; the camera rises: wood, wood, a silver river, wood up to the horizon."""
    A.air("dawn")
    h = A.ground((360, 360), 120, .55, 6, n=200)
    zf = lambda x, y: h(x, y - 120)
    rail = lambda x: 9 + 1.8 * math.sin(x * .12)
    riv = lambda x: 26 + 5 * math.sin(x * .09 + 1)
    A.Wood(1500, 6, (-48, 48, 3, 95), h=(2., 3.4), z=zf, avoid=lambda x, y: abs(y - rail(x)) < 1.5 or abs(y - riv(x)) < 2.6)
    v = []
    for i in range(140):
        x = -90 + 180 * i / 139
        for s in (-1, 1):
            v.append((x, riv(x) + s * 2.1, max(zf(x, riv(x) + s * 2.1), zf(x, riv(x))) + .22))
    K.mesh("rv", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(139)], A.WATER(), None)
    for s in (-.24, .24):
        K.tube("rl", [(x, rail(x) + s, zf(x, rail(x)) + .42) for x in np.linspace(-50, 50, 90)], .035, A.STEEL(), None)
    for i in range(170):
        x = -50 + 100 * i / 169
        K.prim("cube", "sl", A.BARK(), None, loc=(x, rail(x), zf(x, rail(x)) + .34), rot=(0, 0, .2 * math.cos(x * .12)), scale=(.09, .48, .05), size=2)
    CR = []
    for i in range(6):
        e = K.empty("cr", (0, 0, 0))
        if i == 0:
            K.prim("cylinder", "lo", A.BLACK(), e, loc=(.15, 0, .62), rot=(0, PI / 2, 0), radius=.30, depth=1.3, vertices=50, bevel=.02)
            K.prim("cube", "lo", R.mat("log", (.04, .20, .09), .4, coat=.6), e, loc=(-.72, 0, .72), scale=(.32, .36, .44), size=2, bevel=.03)
            V.lathe("lo", [(.09, 0), (.10, .30), (.17, .42), (.15, .43), (.08, .3)], A.BLACK(), e, n=30).location = (.55, 0, .88)
            K.prim("uv_sphere", "lo", A.BRASS(), e, loc=(.10, 0, .94), radius=.11, segments=24, ring_count=14)
            K.prim("cylinder", "lo", A.AMBER(3.), e, loc=(.82, 0, .70), rot=(0, PI / 2, 0), radius=.10, depth=.05, vertices=30)
        else:
            K.prim("cube", "wa", R.mat("wg%d" % (i % 2), ((.42, .12, .02), (.50, .26, .04))[i % 2], .5, coat=.4), e, loc=(0, 0, .68), scale=(.78, .36, .36), size=2, bevel=.04)
            K.prim("cube", "wa", A.CREAM(), e, loc=(0, 0, 1.06), scale=(.80, .38, .035), size=2, bevel=.03)
            for x in (-.5, -.17, .17, .5):
                K.prim("cube", "wa", R.mat("win", (.9, .6, .2), .2, emit=(1, .62, .20), es=.6), e, loc=(x, -.365, .78), scale=(.10, .01, .12), size=2)
        for x in (-.5, .5):
            for s in (-1, 1):
                K.prim("cylinder", "wh", A.BLACK(), e, loc=(x, s * .28, .20), rot=(PI / 2, 0, 0), radius=.19, depth=.06, vertices=26)
        CR.append(e)
    ST = W.Dots(700, (.82, .74, .56), .22, "stm")
    q = np.random.default_rng(3).random((700, 4))

    def anim(t, lt, u):
        x0 = lerp(-5, 9, u)
        for i, e in enumerate(CR):
            x = x0 - 1.78 * i
            e.location = (x, rail(x), zf(x, rail(x)) + .45)
            e.rotation_euler.z = math.atan(1.8 * .12 * math.cos(x * .12))
            e.rotation_euler.y = -math.atan((zf(x + .5, rail(x + .5)) - zf(x - .5, rail(x - .5))))
        f = (lt * .28 + q[:, 0]) % 1
        X = x0 + .55 - 13 * f
        ST.set(np.column_stack([X, rail(0) + 1.8 * np.sin(X * .12) + (q[:, 1] - .5) * (.2 + 2.2 * f), zf(x0, rail(x0)) + 1.9 + 3.2 * f ** .7 + (q[:, 2] - .5) * 1.4 * f]), (.05 + .24 * q[:, 3]) * (.25 + f) * (1 - f) ** .6)
        cam((lerp(4, 9, ease(u)), lerp(-3, -13, ease(u)), lerp(4.2, 16, ease(u))), (lerp(-1, 4, u), lerp(9, 22, u), lerp(1.2, -1, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_spoon(S, T):
    """And what did they find at the place? Burghi digs with a tea spoon; beside him the heap grows; he throws earth over his own bowler without noticing it."""
    stand(14, 220)
    b = A.burghi()
    HP = M.chunk(None, .42, 5, R.mat("soil", (.15, .075, .030), 1., bump=1., bscale=12), .5, 5)
    HL = K.prim("uv_sphere", "hl", R.mat("soild", (.040, .020, .010), 1.), None, loc=(.10, .42, .0), scale=(.42, .26, .035), segments=50, ring_count=16)
    SP = K.empty("sp", (0, 0, 0))
    K.prim("uv_sphere", "sp", A.STEEL(), SP, loc=(0, 0, 0), scale=(.045, .065, .014), segments=30, ring_count=14)
    K.tube("sp", [(0, .05, .0), (0, .16, .03), (0, .32, .02)], .010, A.STEEL(), SP, [1, .8, 1.2])
    DS = W.Dots(260, (.17, .085, .032), .1, "ds")
    q = np.random.default_rng(3).random((260, 4))
    A.key(1.1, (0, .7, .9))

    def anim(t, lt, u):
        p = (lt * 1.7) % 1
        s = math.sin(p * 2 * PI)
        bu(T, t, lt, b, -.05, .90, .1, z=.0, look=(.2, -.8 + 1.0 * (u > .72)), wide=.6, brow=.2, nod=.20 - .28 * (u > .72), tilt=.06 * s, arms=(1.4 + .5 * s, 1.1), blink=lt - 1.7)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        SP.location, SP.rotation_euler = h + Vector((.02, -.26, -.05)), (.4 - .5 * s, 0, .1)
        HP.location, HP.scale = (.95, 1.0, .05), (.5 + .7 * u, .5 + .6 * u, .4 + .9 * u)
        f = (lt * 1.7 + q[:, 0] * .5) % 1
        x0, x1 = .10, .95 + (q[:, 1] - .5) * .5
        DS.set(np.column_stack([x0 + (x1 - x0) * f, .45 + (.95 - .45) * f + (q[:, 2] - .5) * .3 * f, .15 + 1.9 * f * (1 - f) * 2.2 * (.7 + .5 * q[:, 3])]), .006 + .012 * q[:, 3])
        cam((lerp(-1.0, .9, ease(u)), lerp(-1.4, -1.75, u), lerp(.55, 1.15, u)), (.18, .8, lerp(.82, .88, u)), 24, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_empty(S, T):
    """They found no hole, no big stone and no trace of anybody. Three glass domes on velvet, like in a museum; under each a name plate and a lamp, and under each: nothing. Ziad lifts the last one: only the wind comes out."""
    stand(15, 220, "dusk")
    gl = K.pbr("dog", (.95, 1, .85), .02, coat=1., alpha=.15)
    DM = []
    for i in range(3):
        x = -1.05 + 1.05 * i
        V.lathe("pd", [(0, 0), (.26, 0), (.24, .06), (.14, .12), (.12, .62), (.27, .70), (.29, .74), (0, .74)], A.WOOD(), None, n=60).location = (x, 1.1, 0)
        K.prim("cylinder", "pd", R.mat("vel", (.32, .030, .012), .9, bump=.3, bscale=70), None, loc=(x, 1.1, .75), radius=.25, depth=.03, vertices=60)
        o = V.lathe("do", [(.225, 0), (.225, .28), (.20, .42), (.12, .52), (0, .555)], gl, None, n=60)
        o.location = (x, 1.1, .77)
        K.prim("uv_sphere", "do", A.BRASS(), o, loc=(0, 0, .575), radius=.028, segments=20, ring_count=12)
        K.prim("cube", "pl", A.BRASS(), None, loc=(x, .83, .72), scale=(.13, .008, .035), size=2, bevel=.004)
        l = K.light("SPOT", (x, .5, 2.7), 90, (1, .78, .42), .05, (x, 1.1, .8), None, 26, .5)
        DM.append(o)
    # what the visitors came for: a chalk ring, a dent, a dusty foot print shape without a foot
    K.prim("torus", "ch", A.CREAM(), None, loc=(-1.05, 1.1, .768), major_radius=.13, minor_radius=.006, major_segments=50)
    K.prim("cylinder", "ch", R.mat("vld", (.12, .010, .005), 1.), None, loc=(0, 1.1, .767), scale=(1, .7, 1), radius=.13, depth=.004, vertices=50)
    z = A.ziad((1.72, 1.35, 0), -.55)
    LV = W.Dots(60, (.60, .32, .06), .3, "lv")
    q = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .60, .78))
        P = Vector((1.05, 1.1, .77 + .30 * k))
        DM[2].location, DM[2].rotation_euler = P, (0, .30 * k, 0)
        zi(T, t, z, None, A.grip(z, P + Vector((.10, -.02, .60)), -1.5, .9), ease(seg(u, .42, .58)), brows=.5, yaw=-.35, pitch=.12, lean=.05, blink=lt - 2.1)
        f = np.clip((u - .64) * 3 * (.6 + q[:, 0]), 0, 1)
        LV.set(np.column_stack([1.05 - 2.6 * f * (.5 + q[:, 1]), 1.05 - .6 * f, .85 + .5 * f + .15 * np.sin(f * 12 + 6 * q[:, 2])]), .012 * (f > 0) * (1 - f) + 1e-5)
        x = lerp(-1.3, .85, ease(u))
        cam((x - .1, lerp(-1.15, -1.45, u), lerp(1.45, 1.35, u)), (x + .22, 1.1, 1.08), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_refuse(S, T):
    """This is a swindle! I shall write: refused! He lifts the great stamp with both claws; behind him, slowly, the very last upright tree bends; crash: the stamp is a pancake; the word sticks on his own forehead."""
    stand(17, 240)
    b = A.burghi()
    SP = A.stamp(None, 1.0)
    K.prim("cube", "ds", A.WOOD(), None, loc=(.0, .46, .56), scale=(.70, .26, .03), size=2, bevel=.012)
    for x in (-.6, .6):
        K.prim("cube", "ds", A.WOOD(), None, loc=(x, .46, .27), scale=(.03, .22, .27), size=2, bevel=.01)
    K.prim("cube", "pp", A.PAPER(), None, loc=(.05, .42, .593), scale=(.26, .18, .003), size=2)
    LT = A.Wood([(.55, 3.35)], 3, h=(4.0, 4.0))
    LB = A.refused(bpy.data.objects["b_head"], .26, (0, -.315, .335), (.10, .06, 0))
    PF = W.Dots(420, (.60, .42, .18), .2, "pf")
    q = np.random.default_rng(3).random((420, 4))
    A.key(1.1, (0, .8, 1.1))

    def anim(t, lt, u):
        up = ease(seg(u, .30, .55))
        f = seg(u, .52, .80)
        hit = f >= 1
        LT.fall(lambda x, y: (-.16, -1, f), lt, .0)
        s = math.sin(lt * 5)
        sq = 1 - .85 * hit
        SP.location = (.05, .42, .60 + .75 * up * (1 - hit))
        SP.scale = (1 + .5 * hit, 1 + .5 * hit, sq)
        SP.rotation_euler = (0, .08 * s * (not hit), 0)
        LB.hide_render = not hit
        bu(T, t, lt, b, -.02, .98, .0, z=.02 - .12 * hit * math.exp(-max(0, u - .8) * 14), look=(0, .8 * up * (not hit)), wide=.6 + .5 * hit, brow=.9 - 1.6 * hit, nod=-.10 * up * (not hit), tilt=.05 * s, arms=(lerp(1.4, 2.6, up) * (1 - .5 * hit), lerp(1.4, 2.6, up) * (1 - .5 * hit)), blink=lt - 1.2)
        g = np.clip((u - .80) * 5 * (.6 + .6 * q[:, 0]), 0, 1)
        an = 2 * PI * q[:, 1]
        PF.set(np.column_stack([.1 + (.2 + 1.7 * g) * np.cos(an), .5 + (.2 + 1.3 * g) * np.sin(an), .55 + .9 * g * q[:, 2]]), (.02 + .05 * q[:, 3]) * (g > 0) * (1 - g) + 1e-5)
        sh = .05 * math.sin(lt * 60) * math.exp(-max(0, u - .8) * 16) * hit
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.7, -2.0, u), lerp(1.0, 1.5, u) + sh), (.03, .8, lerp(1.05, 1.15, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim
