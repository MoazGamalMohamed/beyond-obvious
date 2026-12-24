"""FILM 28, scene 11: the fisherman laughs. They had known her all along.

Lines: 0 B Mr fisherman! we found a fish that died with the dinosaurs! | 1 Z he is laughing at you | 2 B and why does he laugh? | 3 Z because he knows her. And he has a name for her: gombessa | 4 B he knows her?! and what does he do with her? | 5 Z he throws her into the sea. She tastes bad and gives you a belly ache | 6 B the whole world looks for her... and he throws her away?! | 7 Z she was not lost, Burghi. We did not ask | 8 B the fish says: at last you understood!"""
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
try:
    import f2802_fin as E2
    import f2805_mummy as E5
    import f2808_wanted as E8
    import f2810_flight as E10
except ImportError:
    pass
SOURCES = [(3, 3, "Science News"), (5, 5, "Science News")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_shake)), dict(t0=w(0) - .3, f=live(s_tell)), dict(t0=w(1) - .3, f=live(s_laugh)), dict(t0=w(2) - .3, f=live(s_why)), dict(t0=w(3) - .3, f=live(s_know)), dict(t0=g(3, .5), f=live(s_name)), dict(t0=w(4) - .3, f=live(s_what)),
            dict(t0=w(5) - .3, f=live(s_throw)), dict(t0=g(5, .5), f=live(s_belly)), dict(t0=w(6) - .3, f=live(s_world)), dict(t0=w(7) - .3, f=live(s_ask)), dict(t0=w(8) - .3, f=live(s_says))]


def straw(F):
    """The fisherman's round straw hat."""
    V.lathe("fst", [(.46, .0), (.36, .06), (.24, .15), (.12, .23), (0, .27), (0, .25), (.12, .21), (.24, .13), (.46, -.01)], K.pbr("c_str", (.74, .50, .17), .8, bump=.7, bscale=50), F.H, n=60).location = (0, .02, .27)
    return F


def fisher(loc=(0, 0, 0), rot=0.):
    return straw(CO.folk("clerk2", loc, rot))


def shore(k=1., look="sout27", boat=True, palms=True):
    """A cove with black volcanic rocks, bright sand, a slim boat with an outrigger."""
    sea = E10.beach(k, plane=False)
    q = random.Random(5)
    for i in range(16):
        x = q.choice((-1, 1)) * q.uniform(2.6, 7)
        K.prim("ico_sphere", "rck", K.pbr("c_lav", (.045, .045, .035), .8, bump=1., bscale=7), None, loc=(x, q.uniform(4.6, 8.), -.05), scale=(q.uniform(.3, .9), q.uniform(.3, .7), q.uniform(.25, .75)), subdivisions=4)
    B = None
    if boat:
        B = pirogue((-1.9, 5.0, .1), .35)
    return sea, B


def pirogue(loc=(0, 0, 0), rot=0., s=1.):
    """A slim wooden boat with an outrigger, green stripe."""
    E = K.empty("prg", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    n, m = 40, 13
    V_ = []
    for i in range(n):
        x = -1.9 + 3.8 * i / (n - 1)
        w = .32 * (1 - abs(x / 1.95) ** 2.6)
        h = .42 + .16 * abs(x / 1.9) ** 3
        for j in range(m):
            a = PI * j / (m - 1)
            V_.append((x, -w * math.cos(a), .02 + .16 * abs(x / 1.9) ** 3 + h * (1 - math.sin(a) ** .8)))
    K.mesh("pg", V_, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], O.WOOD(1), E).modifiers.new("t", "SOLIDIFY").thickness = .03
    for s_ in (0, m - 1):
        K.tube("pg", [Vector(V_[i * m + s_]) for i in range(0, n, 3)] + [Vector(V_[(n - 1) * m + s_])], .026, O.EMER(), E)
    for x in (-.8, .8):
        K.tube("pg", [(x, -.35, .46), (x, .5, .52), (x, 1.15, .14)], .024, O.WOOD(0), E)
    K.tube("pg", [(-1.3, 1.17, .16), (0, 1.17, .08), (1.3, 1.17, .16)], .055, O.WOOD(0), E)
    for x in (-.9, .1, 1.0):
        K.prim("cube", "pg", O.WOOD(1), E, loc=(x, 0, .36), scale=(.10, .29, .015), size=2, bevel=.006)
    return E


def s_shake(S, T):
    """A small drum on the beach; a net is shaken out: silver drops and small shells fly at us through golden light; behind the net the fisherman's calm face."""
    sea, B = shore()
    F = fisher((0, 2.6, 0), 0)
    n, m = 30, 20
    N_ = E8.fishnet(n, m)
    X_, Z_ = np.meshgrid(np.linspace(-1.05, 1.05, n), np.linspace(0, 1, m))
    q = np.random.default_rng(3).random((260, 4))
    DR = W.Dots(260, (.62, .90, .72), .3, "drp")

    def anim(t, lt, u):
        sea.set(t, .3)
        h = 1.25 + .22 * math.sin(7 * lt)
        A.put(N_, np.stack([X_ * (1 - .12 * Z_), 1.95 + .12 * np.sin(5 * X_ + 6 * t) * (Z_) - .30 * Z_ * math.cos(7 * lt), h + .1 - 1.05 * Z_ + .10 * np.sin(7 * lt - 5 * Z_) + .05 * np.cos(3 * X_)], -1).reshape(-1, 3))
        F.pose(t, look=(0, 0), brow=.2, a=(.62, -.42, h), b=(-.62, -.42, h), blink=lt - 1.0)
        a = (q[:, 0] + 1.1 * t) % 1
        DR.set(np.column_stack([2.0 * (q[:, 1] - .5) * (1 + .5 * a), 1.9 - 2.2 * a, .5 + .8 * q[:, 2] + .9 * a - 1.9 * a * a]), .012 * (.4 + q[:, 3]))
        cam((lerp(-1.0, .35, u), lerp(-.8, -.45, u), lerp(.8, 1.25, u)), (.0, 2.2, 1.0), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_tell(S, T):
    """Mr fisherman! We found a fish that died with the dinosaurs! Burghi breathless, arms as wide as they go: this big!; the fisherman mends his net and listens politely."""
    sea, B = shore()
    F = fisher((.75, 2.3, 0), -.35)
    b = CO.burghi()
    n, m = 22, 16
    N_ = E8.fishnet(n, m)
    X_, Z_ = np.meshgrid(np.linspace(-.5, .5, n), np.linspace(0, 1, m))
    A.put(N_, np.stack([.62 + X_ * (1 + .4 * Z_), 1.85 - .25 * Z_, .72 - .70 * Z_ + .04 * np.sin(11 * X_)], -1).reshape(-1, 3))

    def anim(t, lt, u):
        sea.set(t, .3)
        F.pose(t, look=(-.6, .0), brow=.3, yaw=-.15, a=(.10 + .03 * math.sin(5 * lt), -.44, .76), b=(-.16, -.44, .76 + .04 * math.sin(5 * lt)), blink=lt - 1.3)
        w = .5 + .5 * math.sin(4 * lt)
        bu(T, t, lt, b, -.72, 1.75, .55, z=.08 * abs(math.sin(5 * lt)), look=(.8, .1), wide=.5, brow=.7, tilt=.06 * math.sin(5 * lt), arms=(lerp(1.5, 1.9, w), lerp(1.5, 1.9, w)), blink=lt - .9)
        cam((lerp(.75, -.40, ease(u)), lerp(-1.35, -.95, u), lerp(1.40, 1.20, u)), (lerp(.05, -.02, u), 2.1, 1.0), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_laugh(S, T):
    """He is laughing at you. The fisherman laughs, his hat hops, the gulls laugh, the boat rocks; Ziad says it out of the corner of his mouth."""
    sea, B = shore()
    F = fisher((.35, 2.3, 0), -.1)
    z = P.ziad((-.65, 2.0, 0), .2)
    gu = [H_.gull((0, 0, 0), .9) for _ in range(2)]

    def anim(t, lt, u):
        sea.set(t, .3)
        s_ = abs(math.sin(8 * lt))
        F.pose(t, look=(-.2, .2), brow=.9, nod=-.22 + .06 * s_, tilt=.10 * math.sin(4 * lt), bob=.05 * s_, talk=1, a=(.16, -.36, .66), b=(-.16, -.36, .66), blink=.08)
        F.R.location.z = .04 * s_
        B.rotation_euler.x = .06 * math.sin(5 * t)
        zi(T, t, z, (.05, -.30, 1.42, .4, .2), None, 1, yaw=-.3, pitch=.04, brows=.5, blink=lt - .6)
        for i, g_ in enumerate(gu):
            H_.gull_walk(g_, t + i, 0, .3 * math.sin(3 * t))
            g_[0].location, g_[0].rotation_euler = (1.35 + .5 * i, 2.6 + .4 * i, 0), (-.35 * abs(math.sin(7 * lt + i)), 0, .3)
        cam((lerp(-1.0, .15, u), lerp(-.95, -.65, u), lerp(1.45, 1.30, u)), (lerp(-.05, .08, u), 2.2, 1.18), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_why(S, T):
    """And why does he laugh? Burghi alone, small, on the big beach; he checks himself: bow tie, wheel, snorkel: everything is on."""
    sea, B = shore()
    b = CO.burghi()

    def anim(t, lt, u):
        sea.set(t, .3)
        bu(T, t, lt, b, .0, 2.0, 0, look=(.6 * math.sin(5 * lt), -.7 * (u < .55)), wide=.2, brow=-.6, tilt=lerp(.0, .16, u), arms=(1.0 + .5 * math.sin(7 * lt), 1.0 - .5 * math.sin(7 * lt)), blink=lt - .7)
        cam((lerp(-.9, -.1, u), lerp(-1.6, -.5, ease(u)), lerp(2.2, 1.35, ease(u))), (0, 2.0, .96), 21, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_know(S, T):
    """Because he knows her. In the boat at night, years ago: a lamp, a line that goes down into the black; the fisherman pulls and up comes the old blue face; they look at each other like neighbours."""
    P.air("nite27", 1., (0, 3, 1))
    sea = P.Sea(.0, y=(-5, 150))
    E = pirogue((0, 2.8, -.12), 0, 1.)
    F = fisher((.0, 2.95, .10), 0)
    F.R.parent = E
    F.R.location = (.0, .05, .16)
    LP = V.lathe("lmp", [(0, 0), (.07, 0), (.08, .02), (.06, .06), (.075, .16), (.05, .22), (0, .24)], K.pbr("c_lmp", (1, .66, .24), .2, emit=(1, .52, .12), es=1.8), E, n=40)
    LP.location = (-.85, -.10, .50)
    l = K.light("POINT", (-.85, -.25, .85), 24, (1, .66, .28), .08, None, E)
    fi, act = CO.cola(None, 1.5)
    O.stars(500, up=True)
    K.light("AREA", (2.6, -.8, 3.6), 80, (.55, 1, .74), 1.2, (0, 2.6, .6)).visible_camera = False
    K.light("AREA", (-1.8, -1.0, 1.8), 34, (1, .72, .36), .8, (0, 2.4, .7)).visible_camera = False
    ln = K.tube("lin", [(0, 0, 0)] * 2, .005, O.IVOR(), None)
    dr = E10.tears(60, 7)

    def anim(t, lt, u):
        sea.set(t, .25)
        E.rotation_euler = (.05 * math.sin(1.4 * t), .02 * math.sin(1.1 * t), 0)
        k = ease(seg(u, .15, .60))
        fi.location, fi.rotation_euler = (.42, 2.02, lerp(-1.1, .12, k) + .03 * math.sin(2 * t)), (0, 1.15, PI / 2 + .1)
        act(t, .1, .8, .25 * k, (.5, .8), lt - 2.0)
        h = .85 + .12 * math.sin(6 * lt) * (1 - seg(u, .6, .66))
        F.pose(t, look=(.4, -.6), brow=.6, lean=.18, nod=.15, yaw=.15, talk=.4 * seg(u, .66, .72), a=(.34, -.52, h), b=(.12, -.46, h - .18), blink=lt - 1.4)
        E8.line(ln, (.36, 2.42, h + .05), (.42, 2.02, lerp(-.3, .80, k)))
        dr(t, [(.42, 1.98, .75 * k), (.50, 2.0, .6 * k), (.34, 2., .5 * k)], k, .010)
        cam((lerp(-1.0, .15, ease(u)), lerp(-1.1, -.55, u), lerp(1.35, 1.10, u)), (lerp(.05, .25, u), 2.6, lerp(.78, .74, u)), 21, roll=.05 * math.sin(1.4 * t))
        return {}
    return anim


def s_name(S, T):
    """And he has a name for her: gombessa. A wall of small wooden boats at sunset; children's chalk drawing of her on a hull; the fisherman's hand pats it: the drawn fish wags her tail."""
    P.air("dusk27", 1., (0, 3, 1))
    K.prim("cube", "snd", K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None, loc=(0, 2, -.3), scale=(14, 8, .3), size=2)
    for i in range(9):
        K.prim("cube", "plk", mat("c_blu%d" % (i % 3), ((.045, .20, .15), (.055, .24, .17), (.035, .16, .13))[i % 3], .55, bump=.4, bscale=14, coat=.2), None, loc=(0, 2.4 + .02 * abs(i - 4), .12 + .245 * i), scale=(3.4, .05, .118), size=2, bevel=.012)
    for i in range(7):
        a = palmy = None
    e = K.empty("chk", (-.12, 2.34, 1.15))
    SK = E5.sketch(e, 1.5, 0)
    ch = K.pbr("c_chk", (.86, .80, .60), .9, emit=(.8, .7, .45), es=.10)
    H0 = []
    for o, f in SK:
        o.data.materials.clear()
        o.data.materials.append(ch)
        if o.type == "CURVE":
            H0.append((o, [Vector(q.co) for q in o.data.splines[0].bezier_points]))
    F = fisher((1.20, 1.75, 0), .55)
    P.key(.75, (0, 2.2, 1.1))
    from f611_curtains import palm
    palm((-3.9, 4.2, 0), 2.0, 2)
    palm((3.9, 4.4, 0), 2.1, 4)

    def anim(t, lt, u):
        w = seg(u, .45, .55)
        for o, L_ in H0:
            for q, c in zip(o.data.splines[0].bezier_points, L_):
                v = Vector(c)
                g_ = max(0, (c.x + .2) / 1.2) ** 1.5
                v.z += .16 * g_ * math.sin(7 * lt - 2 * c.x) * w
                q.co = v
                q.handle_left_type = q.handle_right_type = "AUTO"
        p = .03 * abs(math.sin(9 * lt)) * (.25 < u < .5)
        F.pose(t, look=(-.6, .1), brow=.8, yaw=.1, talk=.4 * (u < .5), a=(.25, -.28, .72), b=(-.40 + p, -.46, 1.10), blink=lt - 1.1)
        cam((lerp(-1.2, .20, ease(u)), lerp(-1.1, -.75, u), lerp(1.05, 1.3, u)), (lerp(-.1, .18, u), 2.2, 1.14), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_what(S, T):
    """He knows her?! And what does he do with her? Burghi springs up like a cork; his eyes come out on springs, nearly."""
    sea, B = shore()
    b = CO.burghi()
    F = fisher((1.0, 2.7, 0), -.3)

    def anim(t, lt, u):
        sea.set(t, .3)
        j = seg(u, .04, .30)
        bu(T, t, lt, b, -.25, 1.75, .3 * ease(seg(u, .45, .6)), z=.55 * math.sin(PI * j), look=(lerp(0, .7, seg(u, .45, .55)), .1), wide=1, brow=lerp(.9, -.4, seg(u, .4, .5)), arms=(lerp(1.0, 2.3, math.sin(PI * j)), lerp(1.0, 2.3, math.sin(PI * j))), blink=lt - 1.2)
        F.pose(t, look=(-.6, 0), brow=.6, a=(.2, -.36, .8), b=(-.2, -.36, .8), blink=lt - .8)
        cam((lerp(-.85, .20, u), lerp(-1.0, -.60, u), lerp(1.05, 1.28, u)), (lerp(-.05, .10, u), 1.95, 1.14), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_throw(S, T):
    """He throws her into the sea. A swing, another, hop: the fish flies in a high arc past the evening sun, fins spread, rather elegant, and goes in without a splash; a small splash comes late."""
    P.air("dusk27", 1., (0, 6, 1.4))
    sea = P.Sea(-.12, y=(3.6, 170))
    K.prim("cube", "snd", K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None, loc=(0, -.4, -.3), scale=(14, 4.6, .3), size=2)
    P.sun((4.5, 60, 7.5), 3.4, 1.2)
    F = fisher((-1.05, 2.5, 0), .9)
    fi, act = CO.cola(None, 1.6)
    P.key(.7, (0, 2.6, 1.1))
    q = np.random.default_rng(3).random((200, 4))
    SP = W.Dots(200, (.80, .74, .46), .3, "spl")

    def anim(t, lt, u):
        sea.set(t, .25)
        sw = math.sin(PI * 2 * u / .24) if u < .30 else 0
        k = seg(u, .30, .74)
        if u < .30:
            p, r = Vector((-.45 + .16 * sw, 2.2, .85 + .12 * abs(sw))), (.0, .35 * sw, .2)
        else:
            p, r = Vector((lerp(-.3, 1.9, k), lerp(2.2, 6.2, k), .9 + 4.6 * k - 5.6 * k * k)), (.2, lerp(.9, -1.15, k), PI + .1)
        fi.location, fi.rotation_euler = p, r
        act(t, .5 * (u > .3), 1, .5 * (u > .3), (.4, .2), lt - .5, spread=1)
        a = .85 + .12 * sw if u < .3 else lerp(1.45, .8, seg(u, .4, .6))
        F.pose(t, look=(.6, .3 * (u > .3)), brow=.5, yaw=.1, lean=.10 * sw, a=(.30, -.42, a), b=(-.10, -.48, a), blink=lt - 1.3)
        g_ = seg(u, .80, 1)
        an = 2 * PI * q[:, 0]
        SP.set(np.column_stack([1.9 + .9 * q[:, 1] * np.cos(an) * g_, 6.2 + .9 * q[:, 1] * np.sin(an) * g_, -.15 + 1.7 * q[:, 2] * g_ - 2.0 * g_ * g_]), .034 * q[:, 3] * (0 < g_))
        cam((lerp(-1.5, .25, ease(u)), lerp(-1.1, -.45, u), lerp(1.0, 1.35, u)), (lerp(-.5, .75, ease(u)), 3.2, lerp(.95, 1.35, math.sin(PI * min(1, u * 1.1)))), 19, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_belly(S, T):
    """She tastes bad and gives you a belly ache. A cook's table on the beach: a spoon goes into a mouth: the airman turns green from chin to cap, his belly ripples like a drum with a cat in it."""
    sea, B = shore(boat=False)
    F = CO.folk("clerk1", (.0, 2.15, 0), 0)
    K.prim("cube", "tab", O.WOOD(1), None, loc=(0, 1.55, .52), scale=(.85, .32, .03), size=2, bevel=.012)
    for x in (-.7, .7):
        K.prim("cube", "tab", O.WOOD(1), None, loc=(x, 1.55, .25), scale=(.04, .26, .25), size=2, bevel=.01)
    P.plate((0, 1.50, .555), .24)
    h, act = CO.cola(None, .62)
    h.location, h.rotation_euler = (0, 1.50, .645), (-.5, 0, .1)
    sp = P.spoon((0, 0, 0))
    sk = F.sk.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    c0 = CO.KINDS["clerk1"]["skin"]
    b = CO.burghi()

    def anim(t, lt, u):
        sea.set(t, .3)
        k = ease(seg(u, .05, .30))
        g_ = ease(seg(u, .38, .62))
        sk.default_value = (*(lerp(a, c, g_) for a, c in zip(c0, (.20, .38, .08))), 1)
        r = .05 * math.sin(19 * lt) * g_
        F.B.scale = (1, 1, 1)
        F.pose(t, look=(0, lerp(-.3, .3, g_)), wide=g_, brow=lerp(.4, 1, g_), tilt=.08 * math.sin(6 * lt) * g_, bob=r, talk=.8 * (u < .32), a=(.10 if g_ < .1 else .16, -.42, lerp(.68, 1.12, k) if g_ < .1 else .62), b=(-.16, -.40, .60), blink=lt - 1.8)
        s_ = sp if hasattr(sp, "location") else sp[0]
        s_.location = (.10, 1.66, lerp(.70, 1.14, k)) if g_ < .1 else (.35, 1.45, .57)
        act(t, .05, .4, .3, (.2, .8), lt - .9)
        bu(T, t, lt, b, 1.05, 1.75, -.4, look=(-.7, .1), wide=.4, brow=-.6, arms=(1.0, .9), blink=lt - 1.1)
        cam((lerp(-.75, .30, u), lerp(-.90, -.55, u), lerp(1.35, 1.25, u)), (lerp(.08, .20, u), 2.0, .96), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_world(S, T):
    """The whole world looks for her... and he throws her away?! A globe with tiny men with magnifying glasses, nets and lamps who run round and round it; on the far side one straw hat, and hop, a fish."""
    P.air("nite27", .9, (0, 2.2, 1.2))
    E = G.earth((0, 2.4, 1.2), .95)
    G.aim(E, 43, -12)
    R_ = K.empty("run", (0, 2.4, 1.2))
    MN = []
    for i in range(13):
        a = 2 * PI * i / 14
        h = K.empty("mnh", (0, 0, 0), R_)
        h.rotation_euler.y = a
        F = CO.folk(("clerk1", "mason", "expert1")[i % 3], (0, 0, 0), PI / 2, .17)
        F.R.parent, F.R.location = h, (0, 0, .955)
        MN.append(F)
    h = K.empty("mnh", (0, 0, 0), R_)
    h.rotation_euler.y = 2 * PI * 13 / 14
    FS = fisher((0, 0, 0), -PI / 2 + .6)
    FS.R.scale = (.20,) * 3
    FS.R.parent, FS.R.location = h, (0, 0, .955)
    fi, act = CO.cola(h, .24)
    b = CO.burghi()
    K.light("AREA", (-2.2, -1.4, 3.0), 130, (1, .80, .48), 1., (0, 2.2, 1.2))
    K.light("AREA", (2.2, -.8, 1.0), 40, (.5, 1, .74), 1., (0, 2.2, 1.2))
    LS = W.Dots(13, (1, .78, .30), 5., "lms")

    def anim(t, lt, u):
        R_.rotation_euler.y = .9 * lt * 1.0 - 2.2
        G.aim(E, 43 + 14 * lt, -12)
        P_ = []
        for i, F in enumerate(MN):
            s_ = math.sin(11 * lt + i)
            F.R.location.z = .955 + .025 * abs(s_)
            F.pose(t, look=(.4 * math.sin(4 * t + i), -.3), brow=-.4, lean=.2, tilt=.12 * s_, a=(.34, -.40, 1.0), b=(-.34, -.30 + .2 * s_, .8), blink=9)
            bpy.context.view_layer.update() if i == 0 else None
            P_.append(F.B.matrix_world @ Vector((.38, -.48, 1.05)))
        LS.set(np.array([tuple(p) for p in P_]), .020)
        k = (lt * .8) % 1
        FS.pose(t, look=(0, .3), brow=.6, a=(.4, -.3, 1.2 if k < .5 else .8), b=(-.4, -.3, 1.2 if k < .5 else .8), blink=9)
        fi.location, fi.rotation_euler = (.06 + .30 * k, -.05, 1.12 + .9 * k - 1.15 * k * k), (0, 3 * k, PI)
        act(t, .4, 1)
        bu(T, t, lt, b, 1.55, 1.5, -.55, look=(-.7, .2), wide=1, brow=-.7, arms=(1.7, 1.7), blink=lt - 1.3)
        cam((lerp(-.65, .50, u), lerp(-1.5, -1.15, u), lerp(1.45, 1.15, u)), (lerp(.15, .35, u), 2.2, 1.22), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_ask(S, T):
    """She was not lost, Burghi. We did not ask. The four sit side by side on the boat at sunset, from behind their feet, looking out: fisherman, Ziad, Burghi; quiet; the sea breathes; a blue tail far out."""
    P.air("dusk27", 1., (0, 8, 1.2))
    sea = P.Sea(-.12, y=(3.8, 170))
    K.prim("cube", "snd", K.pbr("c_bch", (.78, .60, .32), .9, bump=.5, bscale=40), None, loc=(0, -.2, -.3), scale=(14, 4.6, .3), size=2)
    P.sun((-6., 60, 5.5), 3.2, 1.2)
    B = pirogue((0, 3.0, 0), 0, 1.1)
    F, z, b = fisher((-.95, 2.05, 0), .25), P.ziad((.05, 1.95, 0), 0), CO.burghi()
    P.key(.75, (0, 2.2, 1.1))
    fi, act = CO.cola(None, 2.2)

    def anim(t, lt, u):
        sea.set(t, .2)
        k = seg(u, .45, .75)
        fi.location, fi.rotation_euler = (lerp(4.6, 2.4, k), 11, -.75 + 1.05 * math.sin(PI * k)), (0, lerp(.8, -.8, k), 0)
        act(t, .8, 1)
        F.pose(t, look=(.5, 0), brow=.6, yaw=.15, a=(.2, -.3, .72), b=(-.2, -.3, .72), blink=lt - .8)
        zi(T, t, z, (.44, -.26, 1.06, -.5, .5), None, 1, yaw=lerp(-.25, .30, ease(seg(u, .1, .3))), brows=.4, pitch=.04, blink=lt - 1.2)
        bu(T, t, lt, b, 1.05, 1.95, -.25, look=(-.6, .3), brow=-.5, tilt=.08, arms=(.7, .7), blink=lt - 1.0)
        cam((lerp(.95, -.15, ease(u)), lerp(-1.25, -.75, u), lerp(1.55, 1.30, u)), (.05, 2.6, 1.10), 19, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_says(S, T):
    """The fish says: at last you understood! Her head out of the green swell, close; eyes half closed, very satisfied; she sends a jet of water into the lens of the camera, no, into Burghi's snorkel."""
    P.air("sout27", 1.1, (0, 6, 1))
    sea = P.Sea(.05, y=(-3, 170), col=K.pbr("c_trq", (.010, .17, .125), .07, coat=1., sss=.1))
    fi, act = CO.cola(None, 2.2)
    b = CO.burghi()
    P.key(.8, (0, 2.0, .7))
    q = np.random.default_rng(3).random((160, 3))
    JT = W.Dots(160, (.60, .90, .72), .3, "jet")

    def anim(t, lt, u):
        sea.set(t, .25)
        fi.location, fi.rotation_euler = (.62, 2.0, .10 + .05 * math.sin(2.2 * t)), (0, .72, PI + .75 if False else .55)
        act(t, .3, 1, .55 * abs(math.sin(5 * lt)) * (.12 < u < .62) + .35 * (u > .66), (.5, .3), lt - 1.0, brow=.55)
        k = seg(u, .66, .70)
        a = (q[:, 0] + 2.4 * t) % 1
        p = np.column_stack([lerp(-.10, -.98, 1) * a + .02 + 0 * a, 1.72 - .10 * a + .06 * (q[:, 1] - .5), .86 + .75 * a - .55 * a * a + .06 * (q[:, 2] - .5)])
        JT.set(p, .018 * k * (.6 + q[:, 2]))
        bu(T, t, lt, b, -1.05, 1.95, .55, z=-.34 + .04 * math.sin(2 * t), look=(.7, 0), wide=.8 * k, brow=lerp(.3, -.7, k), arms=(1.3, 1.3), blink=(lt - .7) if u < .66 else .08)
        cam((lerp(.55, -.35, ease(u)), lerp(-.75, -.55, u), lerp(.85, 1.05, u)), (lerp(.05, -.22, u), 1.95, lerp(.62, .74, u)), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim
