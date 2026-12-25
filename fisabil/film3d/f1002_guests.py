"""FILM 10, scene 2: the complaint desk. A fish with pearls wants her pool, a camel loves the beach that never ends, and the manager learns the size of the theft.

Lines: 0 B one moment, one by one! | 1 Z this fish asks: where is the pool? | 2 B tell her it is being cleaned | 3 Z the camel says the beach is excellent, but it does not end | 4 B my first happy guest | 5 Z this is not any sea, this is the Mediterranean
6 B a whole sea? and where did all this water go? | 7 Z let us go down and ask; take your cap, the bottom is hot | 8 B no matter, I write it on the bill: a free trip | 9 Z free? then do not write it | 10 B I shall write it twice!
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import numpy as np
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f1001_gone import pots, rail, tiles
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = []


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_queue)), dict(t0=w(1) - .3, f=live(s_fish)), dict(t0=w(2) - .3, f=live(s_mop)), dict(t0=w(3) - .3, f=live(s_camel)), dict(t0=w(4) - .3, f=live(s_happy)), dict(t0=w(5) - .3, f=live(s_painting)),
            dict(t0=w(6) - .3, f=live(s_bucket)), dict(t0=w(7) - .3, f=live(s_gate)), dict(t0=w(8) - .3, f=live(s_bill)), dict(t0=w(9) - .3, f=live(s_free)), dict(t0=w(10) - .3, f=live(s_twice))]


def s_queue(S, T):
    """Six bells ring at once. A queue of guests with towels and suitcases goes through the whole hall; behind the desk the manager has only two claws."""
    H_.room(win=(-2.2, 2.4))
    tiles(-7, 2.6)
    H_.desk((.0, .55, 0), 1.35)
    b = H_.burghi()
    BL = [H_.bell(None, (x, .38, .915), 1.) for x in (-1.0, -.62, .62, 1.0)]
    F = H_.Fish((-1.05, -.75, 0), PI - .6)
    CM = H_.Camel((2.1, -.35, 0), -PI / 2 - .55, 1.0)
    CR = H_.crabs(4, (-.35, -.85, 0), 1.7)
    kb = K.prim("cube", "kb", K.pbr("bdw", (.30, .11, .035), .45, coat=.4, bump=.3, bscale=6), None, loc=(0, 2.55, 1.95), scale=(.95, .035, .42), size=2, bevel=.02)
    KY = []
    for i in range(12):
        k = H_.key(None, .9)
        k.location = (-.78 + .31 * (i % 6), 2.49, 2.20 - .36 * (i // 6))
        KY.append(k)
    hit = [random.Random(i).uniform(0, 1) for i in range(4)]

    def anim(t, lt, u):
        w = math.sin(lt * 13)
        place(b, .22 * math.sin(lt * 3.4), 1.12, .22 + .05 * abs(math.sin(lt * 7)), .12 * math.sin(lt * 3.4))
        C.act(t, T.amp(t, "B"), look=(.9 * math.sin(lt * 5), -.3), wide=.9, brow=-.8, yaw=.35 * math.sin(lt * 3.4 + .4), arms=(2.0 + .7 * w, 2.0 - .7 * w), blink=lt - 1.3, shake=.5)
        for (E, P), a in zip(BL, hit):
            q = (lt * 2.6 + a) % 1
            P.location.z = .125 - .02 * (q < .15)
            E.rotation_euler.y = .10 * math.sin(lt * 60) * math.exp(-6 * q)
            E.location.z = .915 + .03 * math.exp(-9 * q)
        F.pose(t, look=(0, .7), wide=.5, talk=.5 + .5 * math.sin(lt * 9), blink=lt - .9)
        F.R.location.y = -.75 + .03 * math.sin(lt * 5)
        CM.pose(t, look=(0, 0), nod=.10 * math.sin(lt * 3), yaw=.2 * math.sin(lt * 1.5), mouth=.5 + .5 * math.sin(lt * 7))
        for i, (E, mv, p) in enumerate(CR):
            mv(lt + i, .5 + .5 * math.sin(lt * 8 + i))
            E.rotation_euler.z = PI + .2 * math.sin(lt * 4 + i)
            E.location.z = .07 * abs(math.sin(lt * 9 + i * 1.3))
        cam((lerp(-2.4, .6, ease(u)), lerp(-4.0, -4.9, u), lerp(1.0, 1.9, u)), (lerp(-.1, .25, u), .2, lerp(1.0, 1.05, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_fish(S, T):
    """The old lady in her bowl, pearls and hat, has a question. Ziad puts his ear to the glass; bubbles rise with every word."""
    H_.room(win=(1.9,), tgt=(0, 0, 1))
    tiles(-7, 2.6)
    F = H_.Fish((.40, .0, 0), -.35, 1.25)
    z = H_.ziad((-.52, .25, 0), .85)
    BB = [(K.prim("uv_sphere", "bb", K.pbr("bbl", (.85, 1, .95), .02, coat=1., alpha=.35), None, segments=16, ring_count=10), random.Random(i).random(), random.Random(i + 9).uniform(-1, 1)) for i in range(12)]

    def anim(t, lt, u):
        s = T.amp(t, "Z")
        F.pose(t, look=(-.8, .4), wide=.4 + .3 * s, talk=s, yaw=-.45, up=.03 * math.sin(lt * 5), blink=lt - 1.5)
        z.rotation_euler.x = .20
        hands(z, HANG, ((.46, -.30, 1.30, .1, .5), (-.18, -.30, 1.62, .4, .7)), ease(seg(lt, .1, .6)))
        K.face(z, brows=.7, lids=.25, jaw=s, yaw=.25, pitch=.12, blink=lt - 2.1)
        S3.wear(z)
        for o, a, x in BB:
            q = (lt * .8 + a) % 1
            o.location, o.scale = (.34 + .10 * x + .03 * math.sin(q * 12), -.12 + .05 * x, .65 + .30 + .28 * q), ((.012 + .012 * abs(x)) * (.3 + s) + .001,) * 3
        cam((lerp(1.5, .3, ease(u)), lerp(-2.3, -1.9, u), lerp(1.05, 1.35, u)), (lerp(.1, .06, u), .0, lerp(1.10, 1.18, u)), 27, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_mop(S, T):
    """It is being cleaned! He pulls a mop out from under the desk and wipes the air with great care, one eye on the lady."""
    H_.room(win=(-1.9,), tgt=(0, 0, 1))
    tiles(-7, 2.6)
    H_.desk((.95, .75, 0), 1.0)
    b = H_.burghi()
    M = K.empty("mop", (0, 0, 0))
    K.tube("mo", [(0, 0, 0), (0, 0, .7), (0, 0, 1.35)], .018, K.pbr("mow", (.62, .36, .13), .6), M)
    K.prim("cylinder", "mo", K.pbr("htq", H_.TURQ, .5, coat=.2), M, loc=(0, 0, .02), radius=.05, depth=.08, vertices=24)
    ST = []
    for i in range(22):
        a = i * 2.4
        q = .05 + .13 * math.sqrt(i / 22)
        ST.append(K.tube("mo", [(0, 0, 0), (q * .7 * math.cos(a), q * .7 * math.sin(a), -.10), (q * 1.2 * math.cos(a), q * 1.2 * math.sin(a), -.26)], .017, K.pbr("bdl", (.96, .90, .76), .9), M, [1, 1.2, .7]))
    BK = K.empty("bk", (-.95, -.25, 0))
    V.lathe("bk", [(0, .02), (.17, .02), (.23, .36), (.25, .37), (.24, .39), (.21, .37), (.16, .06), (0, .06)], K.pbr("5s", (.75, .78, .80), .15, 1.), BK, n=50)
    K.prim("cylinder", "bk", K.pbr("wtb", (.02, .32, .32), .05, coat=1.), BK, loc=(0, 0, .28), radius=.205, depth=.01, vertices=40)

    def anim(t, lt, u):
        w = math.sin(lt * 5.2)
        place(b, .08 * w, -.05, .02 * abs(w), .10 * w)
        C.act(t, T.amp(t, "B"), look=(-.9 if lt < 1.6 else .7, .1), wide=.2, brow=.9, yaw=-.15 * w, tilt=.08 * w, arms=(1.55 + .2 * w, 1.75 - .2 * w), blink=lt - 1.55)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        g = bpy.data.objects["b_hand.-1"].matrix_world.translation
        d = Vector((.55 * w, -.45, -.62)).normalized()
        M.location = Vector((h.x, h.y - .06, h.z)) + d * .80
        M.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.1, -2.8, u), lerp(.75, 1.15, u)), (lerp(.05, .10, u), 0, lerp(.92, .98, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_camel(S, T):
    """The camel likes it. A parasol, a deck chair, a rubber ring; and from above: white beach to the left, white beach to the right, and no water anywhere."""
    H_.air("noon", tgt=(0, 0, .8), sunx=-13, y=60, z=-6)
    H_.salt(scale=.9)
    H_.walls(50, 7., 2, 130)
    CM = H_.Camel((.35, .1, 0), .55, 1.0)
    H_.parasol((-.55, .6, 0), 2.3, 1.15, tilt=(0, .10))
    tw = K.pbr("twl0", H_.TURQ, .95, bump=.8, bscale=90)
    K.prim("cube", "tw", tw, None, loc=(-.75, -.55, .012), rot=(0, 0, .3), scale=(.42, .85, .012), size=2, bevel=.01)
    DR = K.empty("dr", (-1.25, .1, 0))
    V.lathe("dr", [(0, 0), (.09, 0), (.095, .02), (.02, .04), (.018, .12), (.10, .20), (.115, .34), (.108, .34), (.09, .20), (0, .15)], K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.22), DR, n=40)
    K.prim("cylinder", "dr", K.pbr("jui", (1, .50, .03), .05, coat=1.), DR, loc=(0, 0, .25), radius=.095, depth=.12, vertices=40)
    K.tube("dr", [(.02, 0, .2), (.05, 0, .36), (.10, 0, .47)], .010, K.pbr("hcr", H_.CREAM, .6), DR)
    TR = [K.prim("uv_sphere", "tr", K.pbr("trk", (.52, .48, .40), .95), None, loc=(.6 + .22 * i + .2 * (i % 2), .9 + .75 * i, .004), scale=(.10 + .006 * i, .13 + .006 * i, .006), segments=20, ring_count=8) for i in range(34)]

    def anim(t, lt, u):
        CM.pose(t, look=(0, 0), lid=.2, nod=.08 * math.sin(lt * 2.2) - .05, yaw=.25 * math.sin(lt * 1.2), mouth=T.amp(t, "Z"), tilt=.06 * math.sin(lt * 1.7))
        k = ease(seg(u, .05, 1.))
        cam((lerp(-1.4, 1.2, k), lerp(-2.9, -11., k ** 1.6), lerp(1.0, 7.5, k ** 1.6)), (lerp(.1, .4, k), lerp(.0, 3., k), lerp(1.15, .6, k)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_happy(S, T):
    """My first happy guest! He shakes the camel's hoof with both claws, a golden star on the bell board lights up; the camel goes on chewing."""
    H_.air("day", tgt=(0, 0, 1), sunx=9, y=44)
    tiles(-7, 3.2, land=True)
    HT = H_.Hotel((.8, 3.2, 0), 1.)
    b = H_.burghi()
    CM = H_.Camel((.62, .25, 0), -1.0, 1.0)
    KEY = H_.key(None, 1.5)
    q = random.Random(2)
    PC = [(K.prim("cube", "pc", K.pbr("pcc%d" % (i % 3), ((.95, .56, .05), (.02, .32, .28), (.80, .12, .02))[i % 3], .6), None, scale=(.018, .003, .012), size=2), q.uniform(-1.3, 1.3), q.uniform(-.6, .9), q.random()) for i in range(44)]

    def anim(t, lt, u):
        w = math.sin(lt * 15)
        k = ease(seg(lt, .1, .45))
        place(b, -.60, -.18, .05 * abs(math.sin(lt * 9)), .75)
        C.act(t, T.amp(t, "B"), look=(.6, .6), wide=.9, brow=1., yaw=.1, nod=-.10, arms=(1.35 + .16 * w * k, 1.35 + .16 * w * k), blink=lt - 1.5)
        CM.pose(t, look=(0, 0), nod=.04 * w * k + .06, yaw=-.15, mouth=.5 + .5 * math.sin(lt * 6), legs=[(0, 0), (0, 0), (0, 0), (0, 0)][:0] or [((1.25 + .10 * w) * k, .9 * k), (0, 0), (0, 0), (0, 0)])
        bpy.context.view_layer.update()
        h = CM.H.matrix_world @ Vector((.02, -.44, -.09))
        KEY.location, KEY.rotation_euler = (h.x, h.y - .01, h.z), (0, .3 * math.sin(lt * 6), 0)
        for o, x, y, a in PC:
            s = (lt * .5 + a) % 1
            o.location, o.rotation_euler = (x + .1 * math.sin(lt * 4 + a * 9), y, 2.8 * (1 - s)), (lt * 5 + a * 6, lt * 3, a * 6)
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.4, -3.0, u), lerp(.7, 1.15, u)), (lerp(.05, .0, u), .1, lerp(1.08, 1.12, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_painting(S, T):
    """This is no ordinary sea. The great painting in the hall: a blue sea in a golden frame; its water sinks, the painted ships sit down on the painted ground, and a last drop falls out of the frame on the carpet."""
    H_.room((.10, .30, .24), low=False, win=(), tgt=(0, .8, 1.5), y=2.2)
    tiles(-7, 2.2)
    FR = K.empty("fr", (.35, 2.05, 1.72))
    for x, z_, a, c in ((0, .98, 1.62, .09), (0, -.98, 1.62, .09), (-1.55, 0, .09, 1.05), (1.55, 0, .09, 1.05)):
        K.prim("cube", "fr", H_.GOLD(), FR, loc=(x, -.05, z_), scale=(a, .07, c), size=2, bevel=.03)
    for i in range(26):
        K.prim("uv_sphere", "fr", H_.GOLD(), FR, loc=(-1.5 + .12 * i, -.13, .98 if i % 2 else -.98), radius=.035, segments=14, ring_count=10)
    H_.gradient((.35, 2.06, .78), (1.5, 1.9), [(0, (1, .62, .22)), (.35, (.95, .74, .38)), (.7, (.20, .56, .56)), (1, (.03, .34, .46))], .75)
    n = 90
    bot = [(-.62 - .26 * math.exp(-((x + .55) / .45) ** 2) * 1.0 + .16 * math.exp(-((x + .02) / .12) ** 2) - .22 * math.exp(-((x - .75) / .42) ** 2) + .70 * seg(abs(x), 1.22, 1.5)) for x in np.linspace(-1.5, 1.5, n)]
    xs = np.linspace(-1.5, 1.5, n)
    v = [(x, -.012, z_) for x, z_ in zip(xs, bot)] + [(x, -.012, -.98) for x in xs]
    g = K.mesh("pg", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], K.pbr("pgr", (.62, .32, .11), .8, bump=.6, bscale=12, col2=(.44, .20, .07), cscale=4), FR, smooth=False)
    WA = K.mesh("pw", [(0, 0, 0)] * (2 * n), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], K.pbr("pwt", (.01, .30, .36), .12, coat=1., bump=.5, bscale=9), FR, smooth=False)
    SH = []
    for x, s, c in ((-.62, 1., (.75, .14, .03)), (.62, .85, (.90, .56, .10))):
        E = K.empty("ps", (x, -.05, .3), FR)
        K.mesh("ps", [(-.16 * s, 0, .07 * s), (.17 * s, 0, .07 * s), (.11 * s, 0, 0), (-.11 * s, 0, 0)], [(0, 1, 2, 3)], K.pbr("psh", (.20, .07, .03), .7), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03
        K.mesh("ps", [(.0, 0, .09 * s), (.0, 0, .40 * s), (.15 * s, 0, .12 * s)], [(0, 1, 2)], K.pbr("psc%.2f" % c[0], c, .8), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        K.mesh("ps", [(-.02 * s, 0, .10 * s), (-.02 * s, 0, .36 * s), (-.13 * s, 0, .12 * s)], [(0, 1, 2)], K.pbr("psd", H_.CREAM, .8), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
        SH.append((E, x))
    DP = K.prim("uv_sphere", "dp", K.pbr("wtb", (.02, .32, .32), .05, coat=1.), None, segments=20, ring_count=14, radius=.035)
    z = H_.ziad((-1.55, .55, 0), -.0)
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .35, d * .92))
        L = lerp(.35, -.60, k)
        co = []
        for x, z_ in zip(xs, bot):
            co += (x, -.03, max(z_ - .001, L + .018 * math.sin(x * 16 - lt * 5) + .012 * math.sin(x * 31 + lt * 7)))
        for x, z_ in zip(xs, bot):
            co += (x, -.03, z_ - .002)
        WA.data.vertices.foreach_set("co", co)
        WA.data.update()
        for E, x in SH:
            zb = float(np.interp(x, xs, bot))
            fl = L > zb + .02
            E.location.z = max(L, zb) - (.02 if fl else 0)
            E.rotation_euler.y = .10 * math.sin(lt * 3 + x * 4) if fl else (.42 if x > 0 else -.38) * ease(seg(zb + .02 - L, 0, .12))
        f = max(0, lt - d * .86)
        DP.location = (.35, 1.92, .66 + .05 * seg(lt, d * .7, d * .86) * -1 - 4.9 * f * f)
        DP.scale = (seg(lt, d * .6, d * .8) + .001,) * 3
        hands(z, HANG, ((.52, -.10, 1.58, .1, .2), (-.36, -.26, 1.04, .1, .7)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(-1.5, .6, ease(u)), lerp(-4.2, -2.6, ease(u)), lerp(1.25, 1.65, u)), (lerp(-.35, .25, u), 1.2, lerp(1.42, 1.62, u)), 26, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_bucket(S, T):
    """A whole sea?! And where did all this water go? He turns a bucket upside down, looks into it, looks under it, puts it on his head."""
    H_.air("day", tgt=(0, 0, 1), sunx=-14, y=62, z=-12)
    tiles(-7, 1.8)
    rail(1.55, -9, 9)
    H_.valley("day", 10., 2.2, seed=3)
    pots(((2.2, .8, 1.),))
    b = H_.burghi()
    BK = K.empty("bk", (0, 0, 0))
    V.lathe("bk", [(0, 0), (.20, .0), (.28, .42), (.30, .43), (.29, .45), (.26, .43), (.19, .03), (0, .03)], K.pbr("bkt", (.95, .52, .04), .35, coat=.6), BK, n=50)
    HA = K.tube("bk", [(-.28, 0, .42), (-.20, 0, .62), (0, 0, .70), (.20, 0, .62), (.28, 0, .42)], .012, K.pbr("5s", (.75, .78, .80), .15, 1.), BK)
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        a = ease(seg(lt, .25, .6))                                                         # turns it over
        c = ease(seg(lt, d * .74, d * .84))                                                # on the head
        place(b, .0, -.05, .04 * abs(math.sin(lt * 8)) * (1 - c), .12 * math.sin(lt * 2.4))
        lk = seg(lt, d * .3, d * .4)
        C.act(t, T.amp(t, "B"), look=(-.5 + .4 * lk, lerp(-.6, .8, lk) * (1 - c)), wide=.8, brow=-.7, nod=lerp(.12, -.18, lk) * (1 - c), yaw=-.2 * (1 - c), arms=(lerp(1.35, 2.75, lk), lerp(1.1, 2.75, lk)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        p, q = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        m = (p + q) / 2
        up = Vector((m.x * .3 - .10, m.y - .28, m.z + .20)).lerp(Vector((.0, -.20, 1.80)), lk)
        BK.location = up.lerp(Vector((.0, -.03, 1.86 + .04 * abs(math.sin(lt * 14)) * (lt < d * .95))), c)
        BK.rotation_euler = (.25 * (1 - lk), PI * a, .2 * math.sin(lt * 3))
        BK.scale = (1 + .22 * c, 1 + .22 * c, 1)                                         # wide enough for his cap
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.0, -2.6, u), lerp(.75, 1.35, u)), (lerp(.05, -.02, u), 0, lerp(1.05, 1.18, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_gate(S, T):
    """Let us go down and ask. Ziad opens the little gate in the balustrade: behind it a staircase goes over the edge. The wind takes the first leaf."""
    H_.air("day", tgt=(0, .3, 1), sunx=14, y=62, z=-12)
    tiles(-7, 1.8)
    rail(1.55, -9, 9, gate=(-.62, .62))
    H_.valley("day", 10., 2.2, seed=3)
    cr, go = K.pbr("rlc", H_.CREAM, .7, bump=.2, bscale=14), H_.GOLD()
    for q in (-1, 1):
        K.prim("cube", "gp", cr, None, loc=(q * .70, 1.55, .52), scale=(.12, .13, .52), size=2, bevel=.02)
        K.prim("uv_sphere", "gp", go, None, loc=(q * .70, 1.55, 1.13), radius=.10, segments=30, ring_count=20)
    G = K.empty("gt", (-.58, 1.55, 0))
    ir = K.pbr("gir", (.015, .16, .15), .35, .6)
    for z_ in (.12, .86):
        K.tube("gt", [(0, 0, z_), (.56, 0, z_), (1.12, 0, z_)], .020, ir, G)
    for i in range(8):
        K.tube("gt", [(.03 + .152 * i, 0, .06), (.03 + .152 * i, 0, .5), (.03 + .152 * i, 0, .98)], .013, ir, G)
        K.prim("uv_sphere", "gt", go, G, loc=(.03 + .152 * i, 0, 1.0), radius=.022, segments=14, ring_count=8)
    for i in range(5):                                                                     # first steps over the edge
        K.prim("cube", "gs", K.pbr("ldm", (.70, .46, .22), .95, bump=.8, bscale=6), None, loc=(0, 1.95 + .36 * i, -.12 - .24 * i), scale=(.62, .20, .14), size=2, bevel=.03)
    b = H_.burghi()
    z = H_.ziad((-1.15, .85, 0), -.6)
    KS = H_.key(None, 1.)

    def anim(t, lt, u):
        k = ease(seg(lt, .5, 1.3))
        G.rotation_euler.z = 1.75 * k + .04 * math.sin(lt * 6) * k
        hands(z, HANG, ((.42, -.34, 1.20, .1, .3), (-.38, -.24, 1.04, .1, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(.3, .55, k), pitch=.05, blink=lt - 1.9)
        S3.wear(z)
        place(b, lerp(1.25, .95, k), .55, 0, lerp(-.3, -2.2, seg(lt, 1.2, 1.7)))
        C.act(t, 0, look=(-.5, -.5), wide=lerp(.4, .9, k), brow=-.7, yaw=-.2, nod=.1, arms=(.6 + .3 * k, .6), blink=lt - 1.4, shake=.4 * k)
        KS.location = (0, 0, -9)
        cam((lerp(1.0, -.2, ease(u)), lerp(-3.0, -1.7, ease(u)), lerp(1.2, 2.1, u)), (lerp(.0, .05, u), 1.3, lerp(1.0, .55, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def pen(par=None):
    E = K.empty("pen", (0, 0, 0), par)
    K.tube("pn", [(0, 0, 0), (.02, 0, .14), (.07, 0, .30)], .012, K.pbr("pnf", (.90, .56, .10), .7), E, [.4, 1.2, 3.])
    return E


def s_bill(S, T):
    """No matter: on the bill! Close: the claw with a feather pen, the paper runs over the counter; he writes with his whole body."""
    H_.room(win=(2.0,), tgt=(0, 0, 1))
    tiles(-7, 2.6)
    H_.desk((0, .10, 0), 1.3)
    b = H_.burghi()
    n = 40
    pp = K.pbr("blp", (.96, .88, .68), .8, sss=.1)
    PA = K.mesh("pa", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], pp)
    LN = [K.prim("cube", "pl", K.pbr("bli", (.05, .10, .10), .6), None, scale=(.10 - .03 * (i % 3), .008, .0015), size=2) for i in range(10)]
    P = pen()
    H_.bell(None, (.85, .05, .91), 1.2)

    def at(s):                                                                             # the paper: over the desk, down the front
        if s < .62:
            return Vector((0, .38 - s, .916 + .010 * math.sin(s * 14)))
        q = s - .62
        return Vector((0, -.29 - .06 * math.sin(q * 3), .905 - q + .0))

    def anim(t, lt, u):
        L = .62 + .55 * ease(seg(lt, .2, 2.6))
        co = []
        for i in range(n):
            p = at(L * i / (n - 1))
            co += (-.22, p.y, p.z, .14, p.y, p.z)
        PA.data.vertices.foreach_set("co", co)
        PA.data.update()
        w = math.sin(lt * 17)
        wr = seg(lt, .3, .5)
        for i, l in enumerate(LN):
            s = .24 + .07 * i + .26 * lt
            vis = s < L - .04
            p = at(min(s, L))
            l.location = (-.04, p.y, p.z + .003) if vis and s < .60 else (-.04, p.y - .004, p.z) if vis else (0, 0, -9)
            l.rotation_euler.x = 0 if s < .60 else PI / 2
        place(b, .02 + .04 * math.sin(lt * 4), .78, .22, 0)
        b.rotation_euler.x = .16
        C.act(t, T.amp(t, "B"), look=(-.3, -.8), wide=.2, brow=.8, nod=.18, tilt=.10 * math.sin(lt * 4), arms=(1.30 + .05 * w * wr, .9), blink=lt - 1.2)
        P.location = (-.04 + .07 * math.sin(lt * 17) * wr, .13 + .015 * math.sin(lt * 31), .93)
        P.rotation_euler = (.3, .35 + .18 * w * wr, .4)
        cam((lerp(-1.3, .4, ease(u)), lerp(-2.2, -1.9, u), lerp(1.65, 1.35, u)), (lerp(-.02, .04, u), .3, lerp(1.05, 1.10, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_free(S, T):
    """Free? Then do not write it. Ziad has the end of the paper between two fingers; it goes across the hall and round the lady's bowl."""
    H_.room(win=(-1.6, 2.6), tgt=(0, 0, 1))
    tiles(-7, 2.6)
    z = H_.ziad((-.45, .15, 0), .15)
    F = H_.Fish((1.25, .35, 0), -.5, 1.05)
    n = 70
    pp = K.pbr("blp", (.96, .88, .68), .8, sss=.1)
    PA = K.mesh("pa", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], pp)

    def anim(t, lt, u):
        hands(z, HANG, ((.30, -.42, 1.34, .1, .4), (-.34, -.22, 1.02, .1, .7)), 1)
        K.face(z, brows=lerp(.0, .9, seg(lt, .2, .4)), lids=.25, jaw=T.amp(t, "Z"), yaw=.15 + .2 * seg(lt, 1.2, 1.5), pitch=.08, blink=lt - 1.3)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.30, -.50, 1.42))
        F.pose(t, look=(-.6, .5), wide=.6, yaw=-.4, talk=.2, blink=lt - .8)
        co = []
        for i in range(n):
            s = i / (n - 1)
            a = lerp(-2.6, 2.4, seg(s, .35, 1.))
            q = Vector((1.25 + .44 * math.cos(a), .35 + .44 * math.sin(a) * 1., .80 - .28 * seg(s, .35, 1.)))
            p = h.lerp(Vector((1.25 + .44 * math.cos(-2.6), .35 + .44 * math.sin(-2.6), .80)), seg(s, 0, .35)) + Vector((0, 0, -.30 * math.sin(PI * seg(s, 0, .35)))) if s < .35 else q
            wv = .015 * math.sin(s * 22 - lt * 5)
            co += (p.x, p.y + wv, p.z + .085, p.x, p.y + wv, p.z - .085)
        PA.data.vertices.foreach_set("co", co)
        PA.data.update()
        cam((lerp(-.7, .9, ease(u)), lerp(-3.0, -2.7, u), lerp(1.2, 1.45, u)), (lerp(.05, .25, u), .1, lerp(1.22, 1.18, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_twice(S, T):
    """I shall write it twice! Two stamps, one in each claw: bang, bang; the whole desk jumps, the crabs on it jump too."""
    H_.room(win=(-2.1,), tgt=(0, 0, 1))
    tiles(-7, 2.6)
    D = H_.desk((0, .10, 0), 1.3)
    b = H_.burghi()
    ST = []
    for q in (-1, 1):
        E = K.empty("st", (0, 0, 0))
        K.prim("cylinder", "st", K.pbr("stw", (.30, .10, .03), .4, coat=.5), E, loc=(0, 0, .10), radius=.028, depth=.13, vertices=24)
        K.prim("uv_sphere", "st", K.pbr("stw", (.30, .10, .03), .4, coat=.5), E, loc=(0, 0, .18), radius=.045, segments=24, ring_count=16)
        K.prim("cube", "st", K.pbr("prt", H_.RED, .5), E, loc=(0, 0, .02), scale=(.085, .060, .022), size=2, bevel=.008)
        ST.append((E, q))
    MK = [K.prim("torus", "mk", K.pbr("mkm", (.75, .06, .02), .7), None, loc=(q * .30, -.12, .913), scale=(1.2, .8, .1), major_radius=.065, minor_radius=.010, major_segments=40) for q in (-1, 1)]
    K.prim("cube", "pp", K.pbr("blp", (.96, .88, .68), .8, sss=.1), None, loc=(0, -.10, .906), scale=(.50, .20, .003), size=2)
    CR = H_.crabs(3, (.66, -.02, .905), .95, towels=False)
    d = T.we(10) - T.w(10) + .3
    hits = (d * .55, d * .55 + .36, d + .25, d + .52)

    def anim(t, lt, u):
        j = sum(math.exp(-9 * (lt - h)) * abs(math.sin(22 * (lt - h))) for h in hits if lt > h)
        D.location.z = .06 * j
        place(b, 0, .78, .22 + .05 * j, 0)
        dn = [0, 0]
        for i, h in enumerate(hits):
            dn[i % 2] = max(dn[i % 2], seg(lt, h - .10, h) * (1 - seg(lt, h + .06, h + .22)))
        C.act(t, T.amp(t, "B"), look=(0, -.4), wide=.6, brow=1., nod=.10 + .1 * j, arms=(lerp(2.5, 1.15, dn[0]), lerp(2.5, 1.15, dn[1])), blink=lt - .9)
        for (E, q), k in zip(ST, dn):
            E.location = (q * .30, lerp(-.02, -.12, k), lerp(1.45, .915, k) + .0)
            E.rotation_euler = (-.3 * (1 - k), q * .25 * (1 - k), 0)
        for i, m in enumerate(MK):
            m.scale = (1.2, .8, .1) if lt > hits[i] else (.001,) * 3
        for i, (E, mv, p) in enumerate(CR):
            mv(lt, .5)
            E.location = (p[0] + .02, p[1] + .10, p[2] + (.22 - .05 * i) * j)
        cam((lerp(1.2, -.3, ease(u)), lerp(-2.7, -2.2, u), lerp(1.05, 1.45, u)), (lerp(.10, .05, u), .3, lerp(1.10, 1.12, u)), 25, roll=lerp(.08, -.05, u) + .03 * j)
        return {}
    return anim
