"""FILM 35, scene 11: lightning out of ash.

Lines: 0 B Ziad, your hair stands up! and I give off sparks! | 1 Z put your head down! the grains of ash rub on each other, and so make lightning! | 2 B ash makes lightning?! | 3 Z nobody died here by the lava. but this lightning killed three people | 4 B three people... | 5 Z that is why scientists fear the cloud of ash, and not the lava alone | 6 B I did not write this in the photo album | 7 Z write it. an honest album has everything in it"""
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
    import milpa as M
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hair)), dict(t0=w(1) - .3, f=live(s_down)), dict(t0=w(1) + 2.6, f=live(s_rub)), dict(t0=w(2) - .3, f=live(s_ash)),
            dict(t0=w(3) - .3, f=live(s_strike)), dict(t0=w(4) - .3, f=live(s_three)), dict(t0=w(5) - .3, f=live(s_fear)), dict(t0=w(6) - .3, f=live(s_album)),
            dict(t0=w(7) - .3, f=live(s_write))]


BL = lambda es=7.: glow("w_blt%d" % es, (1, .74, .22), .42 * es)                             # noqa: E731


class Ash:
    """The cloud of ash: hundreds of dark lumps in a rolling tower. set(t). bolts flash inside it."""

    def __init__(self, c=(0, 13, 0), h=9., r=2.2, n=170, seed=3, bolts=9):
        self.c, self.h, self.r_ = c, h, r
        self.S = M.smoke(n, seed, (.10, .078, .060))
        self.B, rd = [], random.Random(seed)
        for i in range(bolts):
            z = c[2] + h * rd.uniform(.30, .95)
            x = c[0] + rd.uniform(-.7, .7) * r * (.6 + z / h)
            a = (x, c[1] - r * 1.35, z)
            b_ = (x + rd.uniform(-1.6, 1.6), c[1] - r * 1.5, z - rd.uniform(2.2, 4.6))
            self.B.append((L.bolt(None, a, b_, 10 + i + seed, .026, BL(), 14, .34), Vector(a)))
        self.l = K.light("POINT", (c[0], c[1] - 2.4 * r, h * .6), 0, (1, .84, .50), .6)
        self.l.visible_glossy = False
        self.sd = seed

    def set(self, t, k=1., rate=2.2):
        self.S(t, self.c, 1., self.h, self.r_, .07, self.r_ * .62)
        n = int(t * rate)
        f = t * rate - n
        r = random.Random(n * 7 + self.sd)
        i = r.randrange(len(self.B))
        on = k > r.random() and (f < .10 or .16 < f < .24)
        for j, (O_, _) in enumerate(self.B):
            for o in O_:
                o.location = (0, 0, 0) if (on and j == i) else (0, 0, -60)
        self.l.location = self.B[i][1] + Vector((0, -1.5, -.5))
        self.l.data.energy = 1500 * on
        return on


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (.86, 1, .74), 1., (0, 2.2, .9)).visible_glossy = False


def s_hair(S, T):
    """Your hair stands up! under the dark cloud: fine strands rise from Ziad's head like the seeds of a dandelion; between Burghi's two claws a small yellow spark jumps: tzz; another between hat and nose."""
    M.ground("ash35", .8, M.ASCHE())
    fills(1.4)
    z = M.ziad((-.40, 2.4, 0), .22)
    hr = K.pbr("w_hr", (.016, .011, .009), .6)
    r = random.Random(3)
    HR = []
    for i in range(70):
        a, e = r.uniform(0, 2 * PI), r.uniform(.15, 1.35)
        d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        o = K.tube("hrs", [(0, 0, 0), tuple(d * .11 + Vector((0, 0, .015))), tuple(d * .19 + Vector((0, 0, .06)))], .0032, hr, None, [1.3, 1, .4])
        HR.append((o, d, r.random()))
    b = M.burghi()
    SP = [L.bolt(None, (-.17, 0, 0), (.17, 0, 0), 20 + i, .008, BL(5.), 8, .06) for i in range(4)]
    lp = K.light("POINT", (.55, 1.6, .9), 0, (1, .84, .5), .1)
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .05, .5))
        zi(T, t, z, (.42, -.30, lerp(.95, 1.30, k), .5, .1), (-.42, -.30, lerp(.95, 1.30, k), .5, .1), 1, yaw=.28, pitch=-.08 * k, brows=.75, blink=lt - .8)
        zi_ = Vector((-.40 + .015, 2.40, 1.70))
        for o, d, p in HR:
            o.location = zi_ + Vector((d.x * .075, d.y * .085, d.z * .055))
            o.scale = (k * (.8 + .5 * p) + .001,) * 3
            o.rotation_euler = (.08 * math.sin(9 * t + 9 * p), .08 * math.cos(8 * t + 7 * p), 0)
        n = int(t * 11)
        on = (n * 7 % 5) < 3 and u > .12
        for i, O_ in enumerate(SP):
            for o in O_:
                o.location = (.55, 1.62, .86) if (on and n % 4 == i) else (0, 0, -30)
        lp.data.energy = 7 * on
        w = math.sin(20 * t) * .04
        bu(T, t, lt, b, .55, 2.25, -.25, z=.03, look=(-.6 + .9 * seg(u, .5, .6), .35 - .9 * seg(u, .5, .6)), wide=1.45, brow=.95, tilt=w, arms=(1.6, 1.6), blink=9)
        dolly(u, (.60, -.45, 1.10), (-.10, -.60, 1.20), (.05, 2.3, 1.12), (.05, 2.3, 1.22), 22, (.05, -.05))
        return {}
    return anim


def s_down(S, T):
    """Put your head down! Ziad throws himself down behind a black block, pulls Burghi by the bow... with him; hat pressed on; over them the first yellow crack goes through the cloud."""
    M.ground("ash35", .8, M.ASCHE())
    fills(1.4)
    AC = Ash((.3, 14, 0), 9.5, 2.4, 170, 3, 8)
    M.blocks(lambda x, y: .02, 60, 3, (.25, .50), ((-1.7, 1.7), (1.35, 1.62)))
    z = M.ziad((-.45, 2.5, 0), .1)
    b = M.burghi()

    def anim(t, lt, u):
        AC.set(t, 1.)
        k = ease(seg(u, .06, .26))
        z.location = (-.45, 2.5, -.62 * k)
        zi(T, t, z, (lerp(.42, .62, k), lerp(-.30, -.12, k), lerp(1.2, 1.28, k), .6, .1), (lerp(-.42, -.10, k), lerp(-.30, -.16, k), lerp(1.2, 1.82, k), 1.6, .1), 1, yaw=.2, pitch=.18 * k, lean=.18 * k, brows=.7, blink=lt - .9)
        bu(T, t, lt, b, .42, 2.35, -.1, z=lerp(.03, -.42, ease(seg(u, .12, .30))), look=(-.2 + .4 * math.sin(3 * t), .6), wide=1.4, brow=.95, tilt=-.10 * k, nod=.06, arms=(lerp(1.2, 2.5, k), lerp(1.2, 2.5, k)), blink=9)
        sx, sz = M.shock(t, .008)
        dolly(u, (.45 + sx, -.95, 1.05), (-.15 + sx, -1.15, .85 + sz), (.05, 3, 1.15), (.10, 3, 1.35), 21, (.05, -.05))
        return {}
    return anim


def s_rub(S, T):
    """The grains rub on each other: inside the cloud, grain as big as a house: two rough splinters turn, scrape along each other; little yellow lights stay on one of them, more, more; then a jump to the next: crack."""
    P.air("ash35", .35)
    K.light("AREA", (-3, -1.5, 3.5), 210, (1, .84, .55), 1.4, (0, 2.6, 1)).visible_glossy = False
    K.light("AREA", (3, 4.5, 1.5), 170, (1, .44, .12), 1.2, (0, 2.6, 1)).visible_glossy = False
    m = [K.pbr("w_gn%d" % i, c, .45, bump=1., bscale=9, col2=tuple(.5 * q for q in c), cscale=4, coat=.25) for i, c in enumerate(((.13, .095, .070), (.20, .125, .070), (.075, .062, .052)))]

    def grain(s, i, n=3):
        o = K.prim("ico_sphere", "grn", m[i % 3], None, loc=(0, 0, 0), scale=(1, 1, 1), subdivisions=n)
        v = np.array([p.co for p in o.data.vertices])
        c = np.array([[math.sin(3.1 * i + 2.4 * j), math.cos(5.3 * i + 1.7 * j), math.sin(1.3 * i + 4.1 * j)] for j in range(9)])
        c /= np.linalg.norm(c, axis=1)[:, None]
        k = np.min(np.where(v @ c.T > .05, .74 / np.maximum(v @ c.T, .05), 9), axis=1)
        A.put(o, v * np.minimum(1.15, k)[:, None] * np.array((1.15, .9, .85)) * s)
        for p in o.data.polygons:
            p.use_smooth = False
        return o
    GA, GB = grain(.62, 1, 5), grain(.58, 2, 5)
    r = np.random.default_rng(4).random((60, 6))
    G_ = [grain(.10 + .16 * r[i, 0] ** 2, i) for i in range(60)]
    D = W.Dots(130, (1, .62, .14), 2., "chg")
    dv = np.random.default_rng(5).normal(size=(130, 3))
    dv /= np.linalg.norm(dv, axis=1)[:, None]
    BO = [L.bolt(None, (-.30, 0, .25), (.42, 0, -.20), 40 + i, .016, BL(9.), 9, .10) for i in range(3)]
    lp = K.light("POINT", (0, 1.7, 1.0), 0, (1, .84, .5), .2)
    lp.visible_glossy = False

    def anim(t, lt, u):
        s = .10 * math.sin(7 * t) * (u < .72)
        g = ease(seg(u, .72, .80))
        pa, pb = Vector((-.50 - .16 * g + .4 * s, 2.6, 1.10 + s)), Vector((.50 + .16 * g - .4 * s, 2.55, .95 - s))
        GA.location, GA.rotation_euler = pa, (.3 + .5 * t, .2 + .7 * t, 0)
        GB.location, GB.rotation_euler = pb, (1 - .6 * t, .5, .8 * t)
        for i, o in enumerate(G_):
            q = (r[i, 1] + .10 * t) % 1
            o.location = (-4 + 8 * q, 2.0 + 5 * r[i, 2], -.6 + 3.4 * r[i, 3] + .15 * math.sin(2 * t + i))
            if abs(o.location.x) < 1.2 and o.location.y < 3.4:
                o.location.y += 1.6
            o.rotation_euler = (t * r[i, 4] * 2, t * r[i, 5] * 2, i)
        k = seg(u, .06, .70)
        on = (np.arange(130) / 130 < k) * (u < .80)
        D.set(np.array(pa)[None] + dv * .60, on * (.016 + .008 * np.sin(22 * t + np.arange(130))))
        n = int(t * 14) % 3
        fl = .78 < u < .92
        for i, O_ in enumerate(BO):
            for o in O_:
                o.location = (0, 1.95, 1.02) if (fl and n == i) else (0, 0, -40)
        lp.data.energy = 90 * fl * (.5 + .5 * math.sin(60 * t))
        dolly(u, (.45, -.15, 1.35), (-.25, .15, .95), (0, 2.6, 1.0), (0, 2.6, 1.02), 23, (.10, -.10))
        return {}
    return anim


def s_ash(S, T):
    """Ash makes lightning?! Burghi rubs a wool sock on the own belly, holds the claw to the nose of... to a copper pot: a small bolt: tzak! the hat jumps; he looks at the claw, at the cloud, puts the claw behind the back."""
    M.ground("ash35", .85, M.ASCHE())
    fills(1.5)
    AC = Ash((-1.6, 15, 0), 9.5, 2.2, 130, 5, 6)
    b = M.burghi(hat=False)
    h = M.straw(None, 1.22, K.pbr("w_bnd", (.020, .20, .10), .7))
    box(O.WOOD(1), None, (.80, 2.05, .30), (.42, .42, .60), bevel=.02)
    V.lathe("pot", [(0, 0), (.14, 0), (.17, .05), (.17, .22), (.185, .23), (.16, .23), (.155, .05), (0, .02)], H.COPPER(), None, n=70).location = (.80, 2.05, .60)
    sk = K.pbr("w_sok", (.66, .30, .050), .95, bump=1., bscale=40, col2=(.42, .12, .02), cscale=14)
    so = K.tube("sok", [(0, 0, .12), (0, 0, .02), (-.02, -.03, -.05), (-.08, -.05, -.07)], .045, sk, None, [1, 1, 1.1, .8])
    BO = [L.bolt(None, (.47, 1.85, .88), (.66, 1.98, .80), 60 + i, .010, BL(9.), 8, .05) for i in range(3)]
    lp = K.light("POINT", (.56, 1.8, .9), 0, (1, .84, .5), .1)
    lp.visible_glossy = False

    def anim(t, lt, u):
        AC.set(t, .8)
        rb = (u < .42)
        w = math.sin(17 * t) * rb
        z_ = seg(u, .50, .54)
        fl = .54 < u < .64
        j = math.exp(-5 * max(0, u - .54)) * (u > .54)
        k = ease(seg(u, .74, .86))
        so.location = (.0 + .10 * w, 1.68, .62) if rb else (-.45, 1.9, .06)
        so.rotation_euler = (0, .3 * w, 0) if rb else (1.4, 0, .4)
        bu(T, t, lt, b, .05 - .22 * k, 2.2 + .08 * k, -.12 + .25 * k, z=.03 + .16 * j, look=(lerp(.6, -.55, k), lerp(-.35, .45, k)), wide=lerp(1.0, 1.45, seg(u, .54, .58)), brow=lerp(.2, .95, seg(u, .54, .58)), tilt=.10 * w, arms=(1.3 + .3 * w, lerp(lerp(1.4, 1.75, z_), .6, k)), blink=9)
        h.location, h.rotation_euler = (.05 - .22 * k, 2.2 + .08 * k, 1.42 + .85 * math.sin(PI * seg(u, .54, .72))), (-.14, .08 + 6.28 * ease(seg(u, .54, .72)), 0)
        n = int(t * 16) % 3
        for i, O_ in enumerate(BO):
            for o in O_:
                o.location = (0, 0, 0) if (fl and n == i) else (0, 0, -40)
        lp.data.energy = 16 * fl
        dolly(u, (-.35, -.55, 1.05), (.35, -.40, 1.10), (.20, 2.2, .98), (.10, 2.2, 1.05), 22, (-.05, .05))
        return {}
    return anim


def s_strike(S, T):
    """Nobody by the lava; but this lightning took three: the whole mountain at night, small in the picture; the cloud above it stands three times as high; bolt on bolt, yellow, without a sound; three lamps on the field go out one by one."""
    M.ground("nit35", .9, M.ASCHE())
    cn = M.Cone((.0, 13.0, 0), 4, 200, 60, 260, 0, watt=500)
    AC = Ash((.0, 13.2, 2.4), 9.5, 1.9, 200, 4, 12)
    K.light("AREA", (-3, 0, 4), 90, (.6, 1, .8), 2., (0, 6, .5)).visible_glossy = False
    LM = [M.lamp((x, y, 0), 1.1, 12) for x, y in ((-1.1, 4.2), (.15, 3.4), (1.3, 4.6))]

    def anim(t, lt, u):
        cn.set(t, 2.6, 2.8, .5 + .4 * math.sin(3 * t), smk=0, bs=1.)
        AC.set(t, 1.2, 2.6)
        for i, (L_, lf) in enumerate(LM):
            lf(1 - seg(u, .52 + .13 * i, .56 + .13 * i), t + i)
        dolly(u, (-1.0, -.6, .85), (.45, -1.2, 1.15), (.0, 6, 1.95), (.0, 6, 2.15), 19, (-.04, .04))
        return {}
    return anim


def s_three(S, T):
    """Three people...: three straw hats hang on the arms of a bare tree; ash falls on them, very slowly; Burghi's own hat comes off; he holds it before the chest."""
    M.ground("ash35", .7, M.ASCHE())
    fills(1.2)
    K.light("AREA", (2.4, 5.0, 2.4), 120, (1, .56, .22), 1.2, (0, 2.6, 1.)).visible_glossy = False
    w = K.pbr("w_dtr", (.060, .040, .026), .95, bump=1., bscale=18)
    K.tube("tre", [(.75, 3.3, -.1), (.72, 3.3, .6), (.80, 3.3, 1.2), (.70, 3.3, 1.9), (.78, 3.3, 2.5)], .085, w, None, [1.5, 1.1, .9, .6, .3])
    for P_ in ([(.78, 3.3, 1.05), (.35, 3.2, 1.35), (.02, 3.15, 1.42)], [(.74, 3.3, 1.5), (1.15, 3.2, 1.75), (1.55, 3.15, 1.80)], [(.72, 3.3, 1.85), (.45, 3.2, 2.05), (.25, 3.15, 2.22)], [(1.2, 3.2, 1.77), (1.35, 3.25, 2.05), (1.5, 3.2, 2.25)]):
        K.tube("trb", P_, .040, w, None, [1.2, .8, .4])
    HT = [M.straw(None, .92, K.pbr("w_bk%d" % i, c, .7)) for i, c in enumerate(((.36, .10, .02), (.020, .16, .085), (.30, .20, .06)))]
    b = M.burghi(hat=False)
    h = M.straw(None, 1.22, K.pbr("w_bnd", (.020, .20, .10), .7))
    D = W.Dots(200, (.16, .13, .10), .05, "ash")
    r = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        for i, (o, p) in enumerate(zip(HT, ((.06, 3.05, 1.30), (1.52, 3.05, 1.68), (.28, 3.05, 2.10)))):
            o.location, o.rotation_euler = p, (1.15 + .05 * math.sin(1.6 * t + i), 0, .08 * math.sin(1.3 * t + 2 * i))
        q = (r[:, 0] + .09 * t) % 1
        D.set(np.stack([3.4 * (r[:, 1] - .45) + .12 * np.sin(1.5 * t + 9 * r[:, 3]), 1.6 + 2 * r[:, 2], 2.8 * (1 - q)], -1), .005 + .009 * r[:, 3])
        k = ease(seg(u, .12, .45))
        x, y = -.62, 2.35
        bu(T, t, lt, b, x, y, .35, z=.0, look=(.55, lerp(.45, .1, k)), wide=.95, brow=.95, nod=.10 * k, tilt=.06, arms=(lerp(2.4, 1.35, k), lerp(2.4, 1.35, k)), blink=lt - 1.6)
        h.location = (lerp(x, x + .16, k), lerp(y + .02, y - .52, k), lerp(1.42, .66, k))
        h.rotation_euler = (lerp(-.14, 1.35, k), .08, .30 * k)
        dolly(u, (-.35, -.75, 1.15), (.15, -.70, 1.22), (.10, 2.8, 1.22), (.20, 2.8, 1.30), 22, (-.03, .03))
        return {}
    return anim


def s_fear(S, T):
    """Scientists fear the cloud, not the lava alone: a scale: on the left pan a lump of red lava, on the right a small grey cloud; Ziad lets both go: the cloud's side falls; the cloud flashes once."""
    M.ground("ash35", .85, M.ASCHE())
    fills(1.4)
    z = M.ziad((-.02, 2.75, 0), .0)
    br = H.COPPER()
    cyl(br, None, (0, 2.0, .03), .20, .05)
    cyl(br, None, (0, 2.0, .62), .026, 1.20)
    ball(br, None, (0, 2.0, 1.24), .045)
    bm = K.empty("bem", (0, 2.0, 1.20))
    K.tube("bem", [(-.72, 0, 0), (-.35, 0, .05), (0, 0, .02), (.35, 0, .05), (.72, 0, 0)], .022, br, bm)
    PN = []
    for q in (-1, 1):
        e = K.empty("pan", (0, 0, 0))
        V.lathe("pan", [(0, -.42), (.16, -.41), (.22, -.37), (.23, -.37), (.17, -.425), (0, -.435)], br, e, n=60)
        for i in range(3):
            a = 2.1 * i + .5
            K.tube("pnc", [(0, 0, 0), (.22 * math.cos(a), .22 * math.sin(a), -.375)], .006, br, e)
        PN.append((e, q))
    bk = K.pbr("w_blk", (.022, .017, .014), .95, bump=1., bscale=7, col2=(.060, .042, .032), cscale=3)
    r = random.Random(3)
    ball(glow("w_lmp", (1, .16, 0), 1.0), PN[0][0], (0, 0, -.32), (.13, .13, .085))
    for i in range(16):
        a, e_ = r.uniform(0, 2 * PI), r.uniform(-.2, 1.4)
        ball(bk, PN[0][0], (.125 * math.cos(a) * math.cos(e_), .125 * math.sin(a) * math.cos(e_), -.32 + .085 * math.sin(e_)), (.045, .040, .030), (a, e_, 0))
    cl = K.pbr("w_ccl", (.20, .16, .12), .95, bump=.5, bscale=20)
    CL = [ball(cl, PN[1][0], (.15 * math.cos(2.4 * i) * (i / 14) ** .5, .13 * math.sin(2.4 * i) * (i / 14) ** .5, -.26 + .05 * (i % 4)), .075 + .02 * (i % 3)) for i in range(15)]
    BO = L.bolt(PN[1][0], (.02, -.20, -.12), (-.05, -.22, -.40), 71, .010, BL(9.), 8, .05)
    lp = K.light("POINT", (.7, 1.6, .9), 0, (1, .84, .5), .1)
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .18, 1.)
        a = .34 * (1 - math.exp(-7 * k) * math.cos(16 * k)) * (k > 0)
        bm.rotation_euler.y = a
        for e, q in PN:
            e.location = (.72 * q * math.cos(a), 2.0, 1.20 - .72 * q * math.sin(a))
        for i, o in enumerate(CL):
            o.rotation_euler = (t * .4 + i, 0, 0)
        fl = .62 < u < .70 and int(t * 24) % 3 != 1
        for o in BO:
            o.location = (0, 0, 0) if fl else (0, 0, -40)
        lp.data.energy = 26 * fl
        g = ease(seg(u, .14, .22))
        zi(T, t, z, (lerp(.70, .55, g), lerp(-.62, -.30, g), lerp(.95, 1.12, g), .1, .2), (lerp(-.70, -.50, g), lerp(-.62, -.30, g), lerp(.95, 1.05, g), .1, .2), 1, yaw=.30 * seg(u, .2, .3), pitch=.12, brows=.4, blink=lt - 1.)
        dolly(u, (-.65, -.65, 1.05), (.30, -.55, 1.12), (.0, 2.2, 1.0), (.05, 2.2, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_album(S, T):
    """I did not write this in the album: Burghi on a stone, the album open on the lap: the last page is empty; he looks at it, at the cloud; the pencil in the claw hangs down."""
    M.ground("ash35", .8, M.ASCHE())
    fills(1.4)
    AC = Ash((1.6, 15, 0), 9.5, 2.0, 120, 5, 6)
    al, ld = M.album(None, 1.25, 1.)
    b = M.burghi()
    pn = K.empty("pnc", (0, 0, 0))
    cyl(U.SAFF(), pn, (0, 0, 0), .014, .20)
    K.prim("cone", "pnt", M.CREAM(), pn, loc=(0, 0, -.115), rot=(PI, 0, 0), radius1=.014, radius2=.002, depth=.035)

    def anim(t, lt, u):
        AC.set(t, .4)
        k = ease(seg(u, .45, .62))
        bu(T, t, lt, b, 0, 2.2, -.05, z=.0, look=(lerp(-.1, .5, k), lerp(-.75, .45, k)), wide=1.0, brow=.95, nod=lerp(.16, -.05, k), tilt=.08, arms=(1.4, 1.55), blink=lt - 1.4)
        al.location, al.rotation_euler = (.10, 1.66, .64 + .008 * math.sin(2 * t)), (.75, 0, 0)
        pn.location, pn.rotation_euler = (.42, 1.68, .80), (.2, .5 + .15 * math.sin(2 * t), 0)
        dolly(u, (-.35, -.35, 1.30), (.20, -.15, 1.25), (.02, 2.0, .90), (.05, 2.1, 1.00), 22, (-.04, .04))
        return {}
    return anim


def s_write(S, T):
    """Write it: over the shoulder on the page: the pencil draws three small hats, one after the other, a line under them; a grain of ash falls on the paper; the claw does not wipe it away."""
    P.air("ash35", .5)
    K.light("AREA", (-1.0, .4, 2.2), 26, (1, .86, .60), .6, (0, 1.6, .7)).visible_glossy = False
    K.light("AREA", (1.6, 2.6, 1.6), 22, (1, .56, .20), .8, (0, 1.6, .7)).visible_glossy = False
    box(O.WOOD(1), None, (0, 1.7, .60), (2.6, 1.6, .06), bevel=.01)
    al, ld = M.album(None, 2.3, 1.)
    al.location = (.02, 1.62, .635)
    ik = O.INK()

    def hat(x):
        s = np.linspace(0, 2 * PI, 50)
        a = [(x + .115 * math.cos(q), 1.66 + .030 * math.sin(q), .738) for q in s]
        q2 = np.linspace(PI, 0, 24)
        c = [(x + .060 * math.cos(q), 1.675 + .075 * math.sin(q), .738) for q in q2]
        return a + c
    P_ = [hat(x) for x in (-.24, .03, .30)]
    P_.append([(-.36 + .78 * i / 20, 1.52 + .006 * math.sin(i), .738) for i in range(21)])
    C_ = [K.tube("hdr", p, .0045, ik) for p in P_]
    for o in C_:
        o.data.bevel_factor_mapping_end = "SPLINE"
    pn = K.empty("pnc", (0, 0, 0))
    cyl(U.SAFF(), pn, (0, 0, .30), .022, .52)
    K.prim("cone", "pnt", M.CREAM(), pn, loc=(0, 0, .02), rot=(PI, 0, 0), radius1=.022, radius2=.003, depth=.05)
    cw = K.empty("clw", (0, 0, .34), pn)
    te = K.pbr("w_cwt", (.010, .28, .25), .35, coat=.5)
    ball(te, cw, (.10, .10, .02), .070)
    for q in (-1, 0, 1):
        K.tube("clw", [(.10, .10, .02), (.05 + .02 * q, .02, .04 + .04 * q), (.005, -.015, .02 * q), (-.02, .01, .02 * q)], .020, U.TERRA(), cw, [1.2, 1, .9, .6])
    K.tube("clw", [(.10, .10, .02), (.35, .40, .25), (.75, .80, .30)], .042, te, cw)
    D = W.Dots(40, (.10, .080, .062), .03, "ash")
    r = np.random.default_rng(3).random((40, 4))

    def anim(t, lt, u):
        n = seg(u, .06, .80) * 4
        i = min(3, int(n))
        f = min(1, (n - i) * 1.15)
        for j, o in enumerate(C_):
            o.data.bevel_factor_end = 1. if j < i else (f if j == i else 0.)
            o.location.z = 0 if j <= i else -5
        q = P_[i]
        s = f * (len(q) - 1)
        a = min(len(q) - 2, int(s))
        p = l3(q[a], q[a + 1], s - a)
        up = .10 * math.sin(PI * min(1, max(0, (n - i) * 1.15 - 1) / .15)) + .25 * ease(seg(u, .82, .95))
        pn.location, pn.rotation_euler = (p[0], p[1], p[2] + up), (-.35, .45 + .03 * math.sin(9 * t), 0)
        g = (r[:, 0] * .8 + .22 * t) % 1
        D.set(np.stack([1.4 * (r[:, 1] - .5), 1.3 + .8 * r[:, 2], np.maximum(.742, .742 + 1.1 * (1 - 1.4 * g))], -1), .004 + .005 * r[:, 3])
        dolly(u, (-.35, .62, 1.62), (.25, .72, 1.42), (.0, 1.68, .72), (.05, 1.68, .74), 24, (-.06, .05))
        return {}
    return anim
