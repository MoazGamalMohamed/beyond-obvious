"""FILM 34, scene 6: the first witness: a swamp that has to go again.

Lines: 0 B bring the first witness! what happened to them? | 1 Z a scholar said: they were fighting and sank together in a swamp! | 2 B they drowned while fighting! like boys in a swimming pool! | 3 Z but the rock has another opinion | 4 B and does the rock talk? | 5 Z its grains are sand that the wind carried; there were high dunes here, no swamp | 6 B but I bought fins! | 7 Z this is how we work: we hear the story, then we ask the rock | 8 B the first witness has fallen! who is next?"""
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
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_witness)), dict(t0=w(1) - .3, f=live(s_unroll)), dict(t0=g(1, .45), f=live(s_sink)), dict(t0=w(2) - .3, f=live(s_pool)),
            dict(t0=w(3) - .3, f=live(s_rock)), dict(t0=w(4) - .3, f=live(s_ear)), dict(t0=w(5) - .3, f=live(s_grain)), dict(t0=g(5, .55), f=live(s_pull)),
            dict(t0=w(6) - .3, f=live(s_fins)), dict(t0=w(7) - .3, f=live(s_ask)), dict(t0=w(8) - .3, f=live(s_fallen))]


A.SKY["swp34"] = ((.045, .075, .030), [(0, (.012, .022, .008)), (.27, (.24, .33, .085)), (.34, (.11, .20, .060)), (.55, (.030, .075, .030)), (1, (.010, .028, .016))], (-5, -5, 7), 1.5, (.90, 1, .60))


def swamp(k=1., z=-.02, y=(-4, 26), gap=1.5):
    """A green swamp under a green light: still water like oil, reeds, mist. Returns the water."""
    P.air("strm34", .55)
    w = U.Ocean(K.pbr("w_swp", (.012, .040, .014), .04, coat=1.), (-18, 18), y, (150, 120), z, 0, pw=1.2)
    L.reeds(70, ((-6, 6), (4.6, 9)), z, 3, (.8, 1.9), gap)
    L.reeds(22, ((-4.2, 4.2), (.7, 1.6)), z, 5, (.4, .8), 2.1)
    pd = K.pbr("w_pad", (.045, .17, .035), .45, bump=.2, bscale=20, coat=.3)
    q = random.Random(4)
    for i in range(22):
        x, y_ = q.uniform(-4, 4), q.uniform(1.0, 6)
        if abs(x) < 1.3 and y_ < 3.4:
            continue
        cyl(pd, None, (x, y_, z + .008), q.uniform(.12, .26), .010, n=40)
    return w


def green(k=1., tgt=(0, 2.4, .6)):
    """Swamp light."""
    P.air("swp34", 1.)
    K.light("AREA", (-2.4, -1.5, 2.8), 80 * k, (.92, 1, .62), 1., tgt).visible_glossy = False
    K.light("AREA", (2.8, 1., 2.0), 50 * k, (1, .74, .34), 1., tgt).visible_glossy = False


def s_witness(S, T):
    """Bring the first witness! In the tent: a frog sits on the witness stool, with a small bowler and a briefcase, swells its throat: croak; Burghi puts a glass of water before it; it jumps in."""
    d = Y.inside()
    b = Y.burghi()
    e = L.desk(None, (0, 1.75, 0))                                           # noqa: F841
    F = K.empty("frg", (-.35, 1.55, .745))
    m, m2 = K.pbr("w_frg", (.075, .24, .035), .25, coat=.9, bump=.2, bscale=30), K.pbr("w_frb", (.62, .60, .24), .3, coat=.7)
    bd = ball(m, F, (0, .02, .115), (.125, .14, .115))                       # noqa: F841
    ball(m, F, (0, -.09, .20), (.120, .10, .075))
    th = ball(m2, F, (0, -.13, .135), (.09, .07, .06))
    for q in (-1, 1):
        ball(m, F, (q * .075, -.09, .270), .046)
        ball(K.pbr("w_ir52", (.95, .52, .03), .1, coat=1., emit=(.95, .52, .03), es=.16), F, (q * .080, -.118, .277), .034)
        ball(mat("w_pp", (.004, .003, .002), .05, coat=1.), F, (q * .083, -.146, .278), (.020, .008, .009))
        K.tube("frl", [(q * .09, .06, .10), (q * .20, .10, .07), (q * .17, -.05, .015), (q * .20, -.13, .008)], .034, m, F, [1.3, 1.1, .7, .5])
        K.tube("fra", [(q * .08, -.08, .12), (q * .12, -.13, .06), (q * .11, -.18, .008)], .020, m, F, [1.2, 1, .7])
    K.tube("frm", [(-.085, -.165, .205), (0, -.195, .190), (.085, -.165, .205)], .007, O.INK(), F)
    V.lathe("frh", [(.080, 0), (.115, -.002), (.115, .008), (.075, .010), (.070, .055), (.05, .078), (0, .085)], mat("w_bwr", (.030, .022, .014), .6), F, n=50).location = (0, -.075, .305)
    gl, lq = G.glass((.30, 1.50, .745), 1.0)

    def anim(t, lt, u):
        d["st"].data.energy = 30 * (1 + .3 * math.sin(9 * t))
        k = seg(u, .62, .80)
        th.scale = tuple(np.array((.09, .07, .06)) * (1 + .75 * max(0, math.sin(5 * t)) ** 2 * (k == 0)))
        F.location = (lerp(-.35, .30, k), lerp(1.55, 1.50, k), .745 + .75 * math.sin(PI * k) * (1 - .1 * k) - .02 * seg(u, .8, .84) + .12 * (k >= 1))
        F.rotation_euler = (-.7 * math.sin(PI * k), 0, .25 + .3 * k)
        F.scale = (lerp(1.15, .75, k),) * 3
        bu(T, t, lt, b, .05, 2.40, 0, z=.05, look=(lerp(-.45, .4, k), lerp(-.35, -.2, k)), wide=1.0 + .35 * (k > 0), brow=lerp(-.35, .9, k), tilt=.06, arms=(1.5, 1.6 + .6 * (u < .3)), blink=lt - 1.3)
        dolly(u, (-.75, -.35, 1.20), (.05, .05, 1.10), (-.12, 1.8, 1.02), (.05, 1.8, 1.05), 22, (-.04, .05))
        return {}
    return anim


def s_unroll(S, T):
    """A scholar said: a swamp! A green carpet of water rolls itself out over the dunes from a big roll, reeds spring up behind it like the pins of a brush, frogs call: the desert has become a swamp."""
    Y.dunes("eve34", 1., 4, flat=9)
    green(.8)
    w = U.Ocean(K.pbr("w_swp", (.012, .040, .014), .04, coat=1.), (-18, 18), (-4, 26), (150, 120), 0, 0, pw=1.2)
    ro = cyl(K.pbr("w_rol", (.020, .070, .022), .2, coat=.8), None, (0, 0, 0), .32, 30, (0, PI / 2, 0), n=80)
    q = random.Random(3)
    RD = []
    for i in range(58):
        x, y = q.uniform(-6, 6), q.uniform(2.4, 10)
        if abs(x) < 1.2 and y < 5:
            continue
        e = K.empty("rde", (x, y, 0))
        l, a = q.uniform(.7, 1.7), q.uniform(-.15, .15)
        K.tube("rd", [(0, 0, -.1), (.3 * a, 0, .5 * l), (a, .05, l)], .015, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), e, [1.2, 1, .3])
        if i % 4 == 0:
            cyl(mat("l_ct", (.20, .075, .020), .9), e, (a, .05, l), .032, .18)
        RD.append((e, y))

    def anim(t, lt, u):
        f = lerp(11, 1.3, ease(u) ** .9)                                      # the edge of the water comes towards us
        w.set(t, .02)
        v = np.zeros(len(w.o.data.vertices) * 3, np.float32) if hasattr(w, "o") else None
        if v is not None:
            w.o.data.vertices.foreach_get("co", v)
            v = v.reshape(-1, 3)
            v[:, 2] = np.where(v[:, 1] < f, -.6, .055 + v[:, 2] * .5)
            A.put(w.o, v)
        ro.location = (0, f, .22)
        for e, y in RD:
            k = seg(y - f, .1, 1.4)
            e.scale = (1, 1, max(.001, k * (1 + .4 * math.sin(PI * k))))
            e.rotation_euler = (0, .05 * math.sin(1.7 * t + y), 0)
        dolly(u, (-1.6, -2.6, 1.9), (-.4, -2.6, 1.25), (0, 6, .6), (0, 4, .7), 20, (-.05, .04))
        return {}
    return anim


def s_sink(S, T):
    """They were fighting and sank together: Proto and Velo up to the neck in green soup, still at it: a bite, a slap with a wing; they go down, only a frill like a sail and a hand stay; bubbles."""
    w = swamp()
    green()
    R, Q = Y.Raptor((.55, 2.5, 0), -1.1), Y.Proto((-.55, 2.6, 0), 1.0)
    BB = [ball(K.pbr("w_bub", (.24, .34, .10), .05, coat=1., alpha=.4), None, (0, 0, -3), .05) for _ in range(16)]

    def anim(t, lt, u):
        w.set(t, .03)
        d = lerp(-.12, -.80, ease(seg(u, .15, .95)))
        f = math.sin(9 * t)
        Q.E.location.z = d + .03 * f - .02
        R.E.location.z = d - .04 * f + .02
        Q.set(t, look=(.25 * f, -.35 * u), jaw=.25 + .2 * f, lid=.05, roll=.05 * f)
        R.set(t, look=(-.2 + .3 * f, -.35), jaw=.3 - .2 * f, lid=.05, arms=((-1.5 - .4 * f, -.4, .5), (-1.5 + .5 * f, -.4, .5)))
        for i, o in enumerate(BB):
            v = (1.1 * t + i / 16 * 3) % 1
            o.location = (-.3 + .9 * math.sin(3.7 * i), 2.35 + .35 * math.cos(2.9 * i), -.02 + .05 * v)
            o.scale = ((.02 + .07 * v) * (v < .92) * min(1, 2 * u) + .0001,) * 3
        dolly(u, (.95, -.6, .75), (.2, -.35, .60), (.0, 2.5, .42), (.0, 2.5, .25), 25, (.05, -.05))
        return {}
    return anim


def s_pool(S, T):
    """Like boys in a swimming pool! Burghi as a life guard on a high chair among the reeds, a zinc nose, whistle: prrr: he points at a board; a rubber duck and two tails go by."""
    w = swamp(gap=1.8)
    green(1.1, (0, 2.6, 1.2))
    b = Y.burghi()
    du = O.duck(1.6)
    for q in (-1, 1):
        for y in (2.35, 3.0):
            K.tube("lgc", [(.35 + q * .42, y, -.3), (.35 + q * .28, y + .05 * (y > 2.5), 1.30)], .030, Y.ORANGE())
    for i in range(3):
        K.tube("lgc", [(.35 - .40 + .04 * i, 2.35, .20 + .36 * i), (.35 + .40 - .04 * i, 2.35, .20 + .36 * i)], .020, Y.ORANGE())
    box(O.WOOD(0), None, (.35, 2.68, 1.32), (.70, .72, .05))
    rg = K.empty("lbr", (-.12, 2.30, .95))
    ring(U.SAFF(), rg, (0, 0, 0), .20, .055, (PI / 2, 0, 0))
    R, Q = Y.Raptor((0, 0, 0), PI / 2, .9), Y.Proto((0, 0, 0), PI / 2, .85)

    def anim(t, lt, u):
        w.set(t, .03)
        bu(T, t, lt, b, .35, 2.65, -.05, z=1.36, look=(-.4 + .8 * math.sin(2 * t) * .4, -.55), wide=1.0, brow=-.85, tilt=.06 * math.sin(3 * t), nod=.08, arms=(2.3 + .2 * math.sin(12 * t) * (u > .5), 1.3), blink=lt - 1.2)
        x = lerp(-1.9, 1.7, u)
        Q.E.location = (x - 1.35, 1.75, -.62 + .03 * math.sin(3 * t))
        R.E.location = (x + .55, 1.85, -.78 + .03 * math.sin(3 * t + 1))
        Q.set(t, look=(.1, -.25), lid=.1, jaw=.1)
        R.set(t, look=(-.2, -.2), lid=.1, jaw=.1, arms=((-1.4, -.3, .3),) * 2)
        du.location, du.rotation_euler = (lerp(1.7, .75, u), 1.15, .02 + .02 * math.sin(4 * t)), (0, .06 * math.sin(4 * t), 2.9)
        dolly(u, (-1.1, -1.9, .75), (-.25, -1.75, .95), (.05, 2.5, 1.05), (.15, 2.5, 1.15), 21, (-.05, .04))
        return {}
    return anim


def s_rock(S, T):
    """But the rock has another opinion: a red block of stone stands in the swamp like a judge that nobody asked; it clears its throat: dust; an eyebrow of stone goes up."""
    w = swamp()
    green(1.1, (0, 2.6, .8))
    E, e = L.stoneguy((.25, 2.5, -.05), 1.35, -.10)
    for o in E.children:
        if o.type == "MESH" and o.name.startswith("sgy"):
            o.data.materials[0] = Y.SANDM(2)
    z = Y.ziad((-1.05, 2.35, -.02), .4)
    D = W.Dots(120, (.62, .28, .10), .1, "cgh")
    r = np.random.default_rng(1).random((120, 4))

    def anim(t, lt, u):
        w.set(t, .03)
        k = seg(u, .45, .75)
        e.set((lerp(-.5, .1, ease(seg(u, .2, .4))), .1), lerp(.35, .85, ease(seg(u, .05, .3))), lt - 1.5, .0)
        E.scale = (1.35, 1.35, 1.35 * (1 + .05 * math.sin(PI * seg(u, .40, .50))))
        D.set(np.stack([.25 + .9 * (r[:, 0] - .5) * k, 1.95 - 1.1 * k * r[:, 1], .32 + .5 * (r[:, 2] - .3) * k], -1), .012 * r[:, 3] * (0 < k < 1) * (1 - k))
        zi(T, t, z, (.48, -.25, 1.12, .1, .9), RR, 1, yaw=.45, pitch=.10, brows=.45, blink=lt - .8)
        dolly(u, (.95, -1.0, .95), (.25, -1.05, 1.05), (-.2, 2.5, .85), (-.15, 2.5, .85), 21, (.05, -.04))
        return {}
    return anim


def s_ear(S, T):
    """And does the rock talk? Burghi holds an old ear trumpet to the red stone, eyes shut; the stone looks at him from the side, very near."""
    w = swamp()
    green(1.1, (0, 2.6, .8))
    E, e = L.stoneguy((-.45, 2.5, -.05), 1.35, .35)
    for o in E.children:
        if o.type == "MESH" and o.name.startswith("sgy"):
            o.data.materials[0] = Y.SANDM(2)
    b = Y.burghi()
    tr = K.empty("trm", (.42, 2.02, .82))
    V.lathe("trm", [(.16, .0), (.13, .05), (.05, .16), (.022, .30), (.018, .42)], U.GOLD(), tr, n=60).rotation_euler = (0, 1.35, .1)

    def anim(t, lt, u):
        w.set(t, .03)
        e.set((.75, .25 + .1 * math.sin(2 * t)), .75, lt - 1.2, .0)
        s = .02 * math.sin(6 * t)
        tr.location = (.18 + s, 1.98, .92)
        bu(T, t, lt, b, .92 + s, 2.10, -.55, look=(-.6, .2 - .4 * (u > .6)), wide=lerp(.30, 1.25, ease(seg(u, .55, .66))), brow=.6, tilt=-.24, arms=(2.35, 1.2), blink=9)
        dolly(u, (-.25, -.95, 1.0), (.25, -.75, .98), (.15, 2.3, .78), (.20, 2.3, .82), 23, (-.05, .04))
        return {}
    return anim


def s_grain(S, T):
    """Its grains are sand that the wind carried: we fly into the stone: grains as big as houses, round and dull, polished by the wind, honey and rust; warm light falls between them; one turns and shows its small pits."""
    P.air("eve34", .8)
    q = np.random.default_rng(5)
    G0 = []
    for k in range(4):
        o = K.prim("ico_sphere", "grn", K.pbr("w_gr%d" % k, ((.72, .36, .09), (.80, .54, .24), (.52, .17, .045), (.66, .44, .20))[k], .55, bump=.5, bscale=6, coat=.15, sss=.15), None, loc=(0, 0, -50), scale=(1, .92, .86), subdivisions=5)
        v = np.array([p.co for p in o.data.vertices])
        d = np.array([K.fbm(p[0] * 1.6 + 9 * k, p[1] * 1.6, p[2] * 1.6, 4) for p in v])
        A.put(o, v * (1 + .10 * d)[:, None])
        G0.append(o)
    PS = []
    for i in range(4000):
        r_ = q.uniform(.42, .95)
        p = np.array((q.uniform(-5.5, 5.5), q.uniform(1.5, 16), q.uniform(-3.2, 4.8)))
        if (p[0] ** 2 + (p[2] - 1) ** 2) ** .5 < .95 + r_:
            continue
        if all(np.linalg.norm(p - a) > .93 * (r_ + b) for a, b, _ in PS):
            PS.append((p, r_, None))
        if len(PS) > 330:
            break
    GR = []
    for i, (p, r_, _) in enumerate(PS):
        o = G0[i % 4].copy()
        bpy.context.scene.collection.objects.link(o)
        o.location, o.scale, o.rotation_euler = p, (r_, r_ * .92, r_ * .86), tuple(q.uniform(0, 6, 3))
        GR.append((o, tuple(o.rotation_euler), i))
    h = G0[1].copy()
    bpy.context.scene.collection.objects.link(h)
    K.light("POINT", (-.2, 3.0, 1.6), 90, (1, .70, .34), .3).visible_glossy = False
    K.light("POINT", (.4, 9., 1.0), 320, (1, .62, .24), .4).visible_glossy = False
    K.light("AREA", (1.5, -1.0, 2.0), 60, (.55, 1, .75), .8, (0, 4, 1)).visible_glossy = False

    def anim(t, lt, u):
        h.location, h.scale, h.rotation_euler = (.35, 5.2, 1.0 + .06 * math.sin(2 * t)), (.55, .52, .50), (.5 * t, .3, .7 * t)
        for o, r0, i in GR:
            o.rotation_euler = (r0[0] + .04 * math.sin(.9 * t + i), r0[1], r0[2] + .05 * math.sin(.7 * t + 2 * i))
        dolly(u, (-.35, -1.2, 1.35), (.15, 1.9, 1.05), (.2, 5, 1.0), (.35, 6, 1.0), 20, (-.12, .10))
        return {}
    return anim


def s_pull(S, T):
    """High dunes, no swamp: Ziad takes the edge of the water between two fingers and pulls: the whole swamp goes with reeds and frogs like a table cloth; under it dry honey sand, and dunes stand up behind."""
    h = Y.dunes("eve34", 1., 4, flat=5)
    green(.7)
    z = Y.ziad((-1.55, 2.1, 0), -.55)
    n = 110
    a, b_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 60))
    o = K.mesh("clo", np.zeros((n * 60, 3)), OK.grid(n, 60), K.pbr("w_swp", (.012, .055, .018), .06, coat=1.), None)
    q = random.Random(2)
    RD = []
    for i in range(36):
        e = K.empty("rde", (0, 0, 0))
        l = q.uniform(.5, 1.2)
        K.tube("rd", [(0, 0, -.05), (.05, 0, .5 * l), (.02, 0, l)], .013, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), e, [1.2, 1, .3])
        if i % 4 == 0:
            cyl(mat("l_ct", (.20, .075, .020), .9), e, (.02, 0, l), .030, .16)
        RD.append((e, q.random(), q.random()))

    def f(A_, B_, k, t):
        x1 = lerp(9., -1.2, k)                                               # the far edge runs to the hand
        x = lerp(-1.2, x1, A_)
        w = k * (1 - A_) ** 2
        z_ = .12 + .80 * np.exp(-((A_) / .06) ** 2 - ((B_ - .25) / .13) ** 2) + .10 * (1 + np.sin(24 * A_ + 6 * t)) * min(1, 4 * k) * np.exp(-2 * A_) + .30 * k * np.abs(np.sin(17 * A_ + 5 * B_)) * (1 - A_)
        y = 1.55 + (B_ - .25) * lerp(9, 1.6, k ** 2) + .1 * w * np.sin(9 * A_)
        return x, y, z_

    def anim(t, lt, u):
        k = ease(seg(u, .16, .80))
        A.put(o, np.stack(f(a, b_, k, t), -1).reshape(-1, 3))
        for e, p, r in RD:
            x, y, z_ = f(np.array(.12 + .88 * p), np.array(r), k, t)
            e.location = (float(x), float(y), float(z_) - .02)
            e.rotation_euler = (.5 * math.sin(5 * t + 9 * p) * min(1, 3 * k), .7 * k * math.sin(7 * t + 7 * r), 0)
        p_ = -.15 - .12 * math.sin(PI * k)
        zi(T, t, z, (.44, -.30, .95 + .25 * k, .1, .4), (.10, -.42, .95 + .25 * k, .1, .4), 1, yaw=.55, pitch=.12, lean=p_, brows=.3, blink=lt - 1.)
        dolly(u, (.5, -1.9, 1.65), (-.3, -1.7, 1.25), (.0, 3.0, .7), (-.7, 3.0, .85), 21, (.05, -.05))
        return {}
    return anim


def s_fins(S, T):
    """But I bought fins! Burghi alone on the hot dry sand, in a diving mask, snorkel, a rubber ring round his wheel and two huge orange fins: flap; a single drop falls: tsss."""
    Y.dunes("noon34", 1., 4)
    Y.key(1.25, (0, 2, .8))
    b = Y.burghi(hat=False)
    H_ = bpy.data.objects["b_head"]
    ring(Y.ORANGE(), H_, (0, -.24, .10), .27, .030, (PI / 2 - .1, 0, 0)).scale = (1.05, .60, 1)
    K.tube("snk", [(.30, -.20, -.08), (.37, -.12, .10), (.38, -.04, .55)], .026, U.SAFF(), H_)
    rg = ring(K.pbr("w_rbr", (.020, .24, .13), .3, coat=.8), None, (0, 0, 0), .30, .085)
    FN = []
    for q in (-1, 1):
        e = K.empty("fin", (0, 0, 0))
        n = 14
        s, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, 11))
        v = np.stack([w * (.055 + .13 * s ** .8), -.46 * s, .05 * (1 - s) + .012 * np.cos(w * 9) * s], -1).reshape(-1, 3)
        K.mesh("fin", v, OK.grid(n, 11), Y.ORANGE(), e).modifiers.new("t", "SOLIDIFY").thickness = .014
        FN.append((e, q))

    def anim(t, lt, u):
        hop = abs(math.sin(4.4 * t)) * (u < .65)
        x = lerp(-.5, .15, u)
        bu(T, t, lt, b, x, 2.1, .10 * math.sin(4.4 * t) * (u < .65), z=.12 + .10 * hop, look=(0, -.45 * (u > .6)), wide=1.2, brow=.9, tilt=.12 * math.sin(4.4 * t) * (u < .65) + .10 * (u > .65), nod=.14 * (u > .65), arms=(1.9 + .4 * hop, 1.9 + .4 * hop) if u < .65 else (.8, .8), blink=lt - 1.4)
        rg.location, rg.rotation_euler = (x, 2.1, .36 + .10 * hop + .03 * math.sin(8 * t)), (.08 * math.sin(6 * t), .08 * math.cos(6 * t), 0)
        for e, q in FN:
            e.location = (x + q * .16, 1.98, .02 + .16 * max(0, q * math.sin(4.4 * t)) * (u < .65))
            e.rotation_euler = (-.5 * max(0, q * math.sin(4.4 * t)) * (u < .65), 0, q * .28)
        dolly(u, (-.75, -1.3, .45), (.25, -1.2, .85), (-.15, 2.1, .66), (.12, 2.1, .74), 25, (-.05, .04))
        return {}
    return anim


def s_ask(S, T):
    """We hear the story, then we ask the rock: Ziad with the red stone on his palm, blows on it: grains fly up like sparks into the light and draw a dune in the air."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.2, (0, 1.9, 1.1))
    z = Y.ziad((-.35, 2.2, 0), .20)
    st = K.prim("ico_sphere", "stn", Y.SANDM(2), None, loc=(0, 0, 0), scale=(.15, .12, .10), subdivisions=4)
    v = np.array([p.co for p in st.data.vertices])
    A.put(st, v * (1 + .22 * np.array([K.fbm(*(p * 1.8), 3) for p in v]))[:, None])
    n = 700
    D = W.Dots(n, (1, .62, .20), 1.2, "drw")
    r = np.random.default_rng(3).random((n, 4))
    X = lerp(-1.15, 1.25, r[:, 0])
    H1 = 1.62 + .42 * np.maximum(0, np.where(X < .15, (X + 1.15) / 1.3, 1 - (X - .15) / .75)) ** 1.2
    Zt = 1.60 + (H1 - 1.60) * np.sqrt(r[:, 1])

    def anim(t, lt, u):
        k = ease(seg(u, .20, .34))
        zi(T, t, z, (.26, -.40, 1.12, 1.2, .95), RR, 1, yaw=.02, pitch=lerp(.25, -.20, seg(u, .5, .7)), brows=.4, blink=lt - .9)
        c, s = math.cos(.2), math.sin(.2)
        hx, hy = -.35 + .26 * c + .46 * s, 2.2 + .26 * s - .46 * c
        st.location, st.rotation_euler = (hx, hy, 1.27), (0, 0, .5 * t)
        q = np.clip((u - .34 - .30 * r[:, 2]) / .28, 0, 1)
        q = q * q * (3 - 2 * q)
        P_ = np.stack([hx + (X * .72 + .98 - hx) * q + .10 * np.sin(9 * t + 9 * r[:, 3]) * q * (1 - q), hy + (1.72 - hy) * q, 1.32 + (Zt - 1.32 + .1) * q + .25 * q * (1 - q)], -1)
        D.set(P_, .008 * (.5 + r[:, 3]) * (q > 0) * k)
        dolly(u, (1.05, -.75, 1.25), (.55, -1.0, 1.45), (.15, 2.0, 1.35), (.32, 2.0, 1.55), 23, (.05, -.04))
        return {}
    return anim


def s_fallen(S, T):
    """The first witness has fallen! The frog, still with its hat, lies flat on its back on the witness stool; Burghi draws a line through a picture on a blackboard: four witnesses, one crossed; who is next?"""
    d = Y.inside()
    b = Y.burghi()
    bd = U.board((1.10, 2.55, 0), 1.7, 1.05, -.30)
    ic = [[(-.62, 1.36), (-.55, 1.42), (-.46, 1.36), (-.37, 1.42), (-.28, 1.36)], [(-.10 + .09 * math.cos(a), 1.39 + .12 * math.sin(a)) for a in np.linspace(0, 2 * PI, 20)],
          [(.20, 1.32), (.28, 1.48), (.36, 1.32)], [(.46, 1.30), (.52, 1.50), (.62, 1.48), (.70, 1.30)]]
    for q in ic:
        K.tube("chk", [(x, -.036, z_) for x, z_ in q], .009, U.CHALK(), bd)
    cr = K.tube("chr", [(-.68, -.040, 1.28), (-.24, -.040, 1.50)], .014, Y.ORANGE(), bd)
    F = K.empty("frg", (-.80, 1.35, .42))
    m, m2 = K.pbr("w_frg", (.075, .24, .035), .25, coat=.9, bump=.2, bscale=30), K.pbr("w_frb", (.62, .60, .24), .3, coat=.7)
    ball(m2, F, (0, .02, .115), (.125, .14, .10))
    ball(m, F, (0, -.09, .12), (.120, .10, .075))
    LG = []
    for q in (-1, 1):
        ball(m, F, (q * .075, -.10, .185), .046)
        K.tube("fre", [(q * .055, -.145, .200), (q * .10, -.145, .200)], .008, O.INK(), F)
        e = K.empty("frl", (q * .09, .08, .12), F)
        K.tube("frl", [(0, 0, 0), (q * .10, .06, .12), (q * .05, .10, .24), (q * .12, .12, .30)], .030, m, e, [1.3, 1.1, .7, .5])
        LG.append(e)
    st = K.empty("stl", (-.80, 1.35, 0))
    cyl(O.WOOD(1), st, (0, 0, .39), .25, .06)
    for i in range(3):
        a = 2.1 * i + .4
        K.tube("stl", [(.12 * math.cos(a), .12 * math.sin(a), .36), (.22 * math.cos(a), .22 * math.sin(a), 0)], .022, O.WOOD(1), st)

    def anim(t, lt, u):
        d["st"].data.energy = 30 * (1 + .3 * math.sin(9 * t))
        for i, e in enumerate(LG):
            e.rotation_euler.x = .3 * math.sin(16 * t + 2 * i) * math.exp(-4 * u)
        k = seg(u, .16, .30)
        A.pts(cr, [(-.68, -.040, 1.28), (lerp(-.68, -.24, k), -.040, lerp(1.28, 1.50, k))])
        q = ease(seg(u, .45, .6))
        bu(T, t, lt, b, lerp(.02, -.22, q), 2.05, lerp(-.7, .05, q), z=.03, look=(lerp(.5, 0, q), .1), wide=1.1, brow=lerp(-.7, .5, q), tilt=.08 * q, arms=(lerp(1.2, 1.9, q), lerp(2.5 + .1 * math.sin(20 * t), 1.9, q)), blink=lt - 1.)
        dolly(u, (-.95, -.75, 1.05), (.05, -1.10, 1.20), (.35, 2.1, 1.05), (.25, 2.0, .98), 21, (-.05, .04))
        return {}
    return anim
