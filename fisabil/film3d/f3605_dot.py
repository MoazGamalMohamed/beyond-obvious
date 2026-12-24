"""FILM 36, scene 5: the picture of the wanted one.

Lines: 0 B I want its picture... to hang it up everywhere! | 1 Z this is the best picture of it | 2 B a dot?! this is a dot! | 3 Z it was small and far. nobody ever saw its shape | 4 B and how do I draw the face of a dot? | 5 Z watch it well. it shines... then fades... then shines! | 6 B does it wink at me? | 7 Z no, it tumbles! and its light grows ten times... then goes back | 8 B ten times? so Mumu is no ball! | 9 Z well done! for the light of a ball does not change however it turns"""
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
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_walls)), dict(t0=w(1) - .3, f=live(s_best)), dict(t0=w(2) - .3, f=live(s_dot)), dict(t0=w(3) - .3, f=live(s_far)),
            dict(t0=w(4) - .3, f=live(s_draw)), dict(t0=w(5) - .3, f=live(s_watch)), dict(t0=w(6) - .3, f=live(s_wink)), dict(t0=w(7) - .3, f=live(s_ten)),
            dict(t0=w(8) - .3, f=live(s_noball)), dict(t0=w(9) - .3, f=live(s_ball))]


def gallery(k=1., n=6, frames=True):
    """A long gallery at night: a brick wall with honey frames, a picture lamp over each."""
    P.air("blk36", .7)
    box(O.WOOD(0), None, (0, 4, -.03), (14, 14, .06))
    box(K.pbr("q_gwl", (.24, .072, .022), .9, bump=.35, bscale=30), None, (0, 4.4, 2.2), (14, .1, 4.6))
    box(R.GOLD(), None, (0, 4.32, .30), (14, .05, .06))
    K.light("AREA", (-2.4, -1.2, 2.9), 85 * k, (1, .82, .52), 1., (0, 2.4, 1.)).visible_glossy = False
    K.light("AREA", (2.8, .8, 2.2), 45 * k, (.45, 1, .82), 1., (0, 2.6, 1.2)).visible_glossy = False


def frame(loc, w=.9, h=1.1, m=None):
    """A gilded frame with a dark night in it. Returns the empty."""
    E = K.empty("frg", loc)
    box(K.pbr("q_nig2", (.006, .022, .024), .6), E, (0, 0, 0), (w, .02, h), bevel=0)
    g = m or R.GOLD()
    for x, z, a, b in ((0, h / 2, w + .14, .08), (0, -h / 2, w + .14, .08), (-w / 2, 0, .08, h + .14), (w / 2, 0, .08, h + .14)):
        box(g, E, (x, -.03, z), (a, .09, b), bevel=.02)
    for x in (-w / 2, w / 2):
        for z in (-h / 2, h / 2):
            ball(g, E, (x, -.06, z), (.062, .04, .062))
    return E


def s_walls(S, T):
    """I want its picture everywhere! Burghi runs along a street with a glue pot and a brush; empty posters appear on every wall, on a cone, on a lamp post, on... Ziad's back."""
    road()
    key(1.05)
    box(K.pbr("q_gwl", (.24, .072, .022), .9, bump=.35, bscale=30), None, (0, 4.2, 1.2), (12, .1, 2.6))
    R.post((-2.2, 3.7, 0), 2.6, 0, 70)
    R.post((1.7, 3.7, 0), 2.6, 0, 70)
    b = R.burghi()
    r = random.Random(3)
    PP = [box(R.CREAM(), None, (0, 0, -60), (.44, .012, .58), bevel=.002) for _ in range(11)]
    XZ = [(-2.6 + .52 * i, 1.05 + .72 * (i % 2) + r.uniform(-.06, .06), r.uniform(-.09, .09)) for i in range(11)]
    pot = K.empty("glp", (0, 0, 0))
    V.lathe("glp", [(0, 0), (.09, 0), (.10, .14), (.092, .14), (.08, .02), (0, .02)], R.IRON(), pot, n=40)

    def anim(t, lt, u):
        x = lerp(-2.5, 2.4, ease(u) * .4 + .6 * u)
        for i, (o, (a, z, w)) in enumerate(zip(PP, XZ)):
            on = x > a - .12
            o.location = (a, 4.13, z) if on else (0, 0, -60)
            o.rotation_euler = (0, w, 0)
        bu(T, t, lt, b, x, 3.2, .75 + .4 * math.sin(7 * t), z=.02 + .05 * abs(math.sin(8 * t)), look=(.3, .4), wide=.9, brow=.9, tilt=.12 * math.sin(7 * t), arms=(1.6 + .8 * math.sin(14 * t), 1.0), blink=9)
        pot.location = (x + .34, 2.98, .52)
        dolly(u, (-1.3, -.9, 1.2), (.9, -.9, 1.35), (-1.6, 3.6, 1.05), (1.4, 3.6, 1.05), 23, (.04, -.05))
        return {}
    return anim


def s_best(S, T):
    """This is the best picture of it: a velvet curtain of moss green opens on a gilded frame; in the frame, all dark, one dot."""
    gallery(1.)
    E = frame((.45, 4.2, 1.45), 1.5, 1.35)
    d = ball(glow("q_dt5", (1, .72, .30), 4), E, (0, -.03, 0), (.014, .006, .014))
    z = R.ziad((-1.0, 2.9, 0), .45)
    n, m = 90, 2
    CU = [K.mesh("cur", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("q_cur", (.030, .125, .045), .85, bump=.4, bscale=90, sss=.05), None) for _ in range(2)]
    cyl(R.GOLD(), None, (.45, 3.86, 2.42), .025, 2.9, (0, PI / 2, 0))
    K.light("SPOT", (.45, 2.6, 3.2), 180, (1, .80, .46), .08, (.45, 4.2, 1.4), angle=50).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .16, .52))
        for s, o in zip((-1, 1), CU):
            q = np.linspace(0, 1, n)
            w = lerp(1.15, .30, k)
            x = .45 + s * (1.18 - w * q)
            y = 3.86 + (.05 + .05 * k) * np.sin(2 * PI * 7 * q + s) + .02 * np.sin(3 * t + 5 * q) * k * (1 - k) * 4
            A.put(o, np.concatenate([np.stack([x, y, 0 * q + 2.42], -1), np.stack([x, y * 1.0, 0 * q + .55], -1)]))
        d.scale = (.014 * (1 + .15 * math.sin(4 * t)), .006, .014 * (1 + .15 * math.sin(4 * t)))
        zi(T, t, z, (.56, -.18, lerp(1.0, 1.45, k), .3, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.40, brows=.5, blink=lt - .9)
        dolly(u, (-.45, -.65, 1.25), (.30, .35, 1.42), (.10, 4, 1.30), (.36, 4.2, 1.42), 23, (.03, -.04))
        return {}
    return anim


def s_dot(S, T):
    """A dot?! Burghi goes so close that his nose... his whistle touches the glass; his eye is reflected round the dot; he tries to wipe it off with a cloth."""
    gallery(1.1)
    E = frame((.42, 2.35, 1.05), .92, .92)
    ball(glow("q_dt5", (1, .72, .30), 4), E, (0, -.03, 0), (.012, .006, .012))
    b = R.burghi()
    cl = K.prim("uv_sphere", "clt", R.SAFF(), None, scale=(.075, .03, .06), segments=30, ring_count=18)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        w = seg(u, .55, .62)
        cl.location = (.42 + .12 * math.sin(13 * t) * w, 2.28, 1.05 + .08 * math.cos(13 * t) * w) if w else (0, 0, -60)
        bu(T, t, lt, b, lerp(-.75, -.28, k), 1.95, .55, z=.04, look=(.9, .15), wide=1.4, brow=.9 - 1.4 * w, tilt=.10, nod=-.02, yaw=.25, arms=(.6, 1.2 + .8 * w), blink=lt - 1.0)
        dolly(u, (-.35, -.55, 1.15), (.25, -.25, 1.12), (.0, 2.2, 1.02), (.12, 2.2, 1.04), 24, (.05, -.05))
        return {}
    return anim


def s_far(S, T):
    """It was small and far: we fly out of the dot: the dot becomes the stone, close; then back, back, past planets, over the roofs of a town, into the eye of the telescope: it is a dot again."""
    P.air("blk36", .9)
    ST = O.stars(1100, 17, 70, 1.3)
    m = Mumu("stone", .5)
    Q = Round((-2.6, 10, -2.4), 1., 520)
    K.light("AREA", (-3, -2, 3), 160, (1, .74, .40), 1., (0, 2, 1)).visible_glossy = False
    d = ball(glow("q_dt5", (1, .72, .30), 4), None, (0, 0, 0), (.02,) * 3)
    rg = ring(R.IRON(), None, (0, -.45, 1.10), .42, .13, (PI / 2, 0, 0))

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        k = ease(seg(u, .10, .72))
        y = lerp(2.2, 58, k ** 2.2)
        m.set((lerp(.1, .8, k), y, lerp(1.1, 5.0, k)), .6 * t, 1.)
        d.location = (lerp(.1, .8, k), y, lerp(1.1, 5.0, k))
        d.scale = ((.001 + .16 * seg(k, .55, 1.)),) * 3
        rg.location.y = lerp(-3, .10, ease(seg(u, .62, .82)))
        rg.location.z = lerp(1.1, 1.20, u)
        dolly(u, (-.15, -.7, 1.2), (.05, -.9, 1.15), (.05, 3, 1.1), (.05, 3, 1.38), 24, (.10, -.02))
        return {}
    return anim


def s_draw(S, T):
    """How do I draw the face of a dot? an easel, a sheet, Burghi in a painter's smock... with charcoal behind the ear: he draws round the dot a hat, a moustache, two legs."""
    gallery(1.1, 0)
    b = R.burghi()
    E = K.empty("esl", (.48, 2.35, 0))
    E.rotation_euler.z = -.22
    for x, y in ((-.34, 0), (.34, 0), (0, .5)):
        K.tube("esl", [(x * 1.2, y, 0), (x * .3, .05, 1.75)], .018, O.WOOD(1), E)
    box(O.WOOD(1), E, (0, -.03, .58), (.85, .08, .035))
    box(R.CREAM(), E, (0, 0, 1.08), (.86, .02, .96), bevel=.003)
    k_ = K.pbr("q_chr", (.018, .022, .020), .95)
    ball(k_, E, (0, -.014, 1.12), (.018, .006, .018))
    ST = [[(-.11, 1.05), (-.05, 1.085), (0, 1.07), (.05, 1.085), (.11, 1.05)], [(-.16, 1.25), (.16, 1.25)], [(-.09, 1.25), (-.085, 1.38), (.085, 1.38), (.09, 1.25)], [(.13 * math.cos(a), 1.13 + .13 * math.sin(a)) for a in np.linspace(.9, 2 * PI - 5.4 + 2 * PI, 14)], [(-.05, 1.0), (-.07, .84), (-.12, .83)], [(.05, 1.0), (.07, .84), (.12, .83)]]
    L_ = [K.tube("chl", [(x, -.014, z) for x, z in p], .008, k_, E) for p in ST]

    def anim(t, lt, u):
        n = seg(u, .06, .92) * len(L_)
        for i, o in enumerate(L_):
            o.data.bevel_factor_end = max(0, min(1, n - i))
            o.location.z = 0 if n > i else -60
        i = min(len(ST) - 1, int(n))
        f = n - i
        p = ST[i][min(len(ST[i]) - 1, int(f * len(ST[i])))]
        bu(T, t, lt, b, -.28 + .5 * p[0], 1.95, .50, z=.04, look=(.8, .3 * (p[1] - 1.05) / .2), wide=.7, brow=.9 * math.sin(3 * t), tilt=.10 * math.sin(4 * t), nod=0, yaw=.2, arms=(.5, 1.55 + 1.6 * (p[1] - 1.0) + .1 * math.sin(16 * t)), blink=lt - 1.1)
        dolly(u, (-.25, -.65, 1.30), (.25, -.35, 1.18), (.10, 2.2, 1.0), (.20, 2.2, 1.03), 23, (-.04, .05))
        return {}
    return anim


def s_watch(S, T):
    """Watch it well: it shines, fades, shines: in the dark only the dot, its light swells over both faces from the side and goes, swells, goes."""
    P.air("blk36", .35)
    ST = O.stars(500, 18, 60, 1.0)
    ST(0)
    z = R.ziad((-.55, 2.5, 0), .55)
    b = R.burghi()
    d = ball(glow("q_dt6", (1, .74, .32), 6), None, (.95, 1.75, 1.42), (.03,) * 3)
    lp = K.light("POINT", (.95, 1.65, 1.42), 0, (1, .78, .42), .05)
    lp.visible_glossy = False

    def anim(t, lt, u):
        f = .5 + .5 * math.cos(2 * PI * (lt - .2) / 1.9)
        f = .1 + .9 * f ** 1.5
        d.scale = (.010 + .030 * f,) * 3
        lp.data.energy = 85 * f
        zi(T, t, z, (.36, -.30, 1.02, .8, 0), (-.38, -.22, 1.02, .9, 0), 1, yaw=.42, pitch=.03, brows=.6, blink=lt - 2.2)
        bu(T, t, lt, b, .22, 2.75, .45, z=.02, look=(.9, .4), wide=.7 + .6 * f, brow=.5, yaw=.2, tilt=.05, arms=(.3, .3), blink=9)
        dolly(u, (-.05, -.55, 1.30), (.35, -.35, 1.32), (.10, 2.3, 1.20), (.25, 2.2, 1.24), 25, (.04, -.05))
        return {}
    return anim


def s_wink(S, T):
    """Does it wink at me? Burghi winks back: once left, once right, both; the dot answers each time."""
    P.air("blk36", .6)
    ST = O.stars(500, 19, 60, 1.0)
    ST(0)
    key(.8)
    b = R.burghi()
    d = ball(glow("q_dt6", (1, .74, .32), 6), None, (-.62, 1.7, 1.45), (.03,) * 3)
    lp = K.light("POINT", (-.62, 1.6, 1.45), 0, (1, .78, .42), .05)
    lp.visible_glossy = False

    def anim(t, lt, u):
        n = int(lt * 1.7)
        q = (lt * 1.7) % 1
        f = 1 - .9 * (.5 < q < .8)
        d.scale = (.010 + .028 * f,) * 3
        lp.data.energy = 60 * f
        bu(T, t, lt, b, .18, 2.05, -.25, z=.02, look=(-.8, .4), wide=.8, brow=.9, tilt=.12 * (1 if n % 2 else -1), arms=(.4, 1.6), blink=9)
        w = .1 < q < .4
        for s in (-1, 1):
            if w and (n % 3 == 2 or s == (1 if n % 3 else -1)):
                bpy.data.objects["b_eye.%d" % s].scale.z = .07
        dolly(u, (.30, -.10, 1.15), (-.20, .0, 1.22), (-.05, 2, 1.08), (-.08, 2, 1.12), 24, (-.06, .05))
        return {}
    return anim


def s_ten(S, T):
    """It tumbles! its light grows ten times: the long stone turns before a lamp: seen from the side a wide bright flank, from the end a small dark spot; under it ten little lamps on a board light up one after the other and go out."""
    P.air("blk36", .55)
    ST = O.stars(600, 20, 60, 1.1)
    m = Mumu("cigar", .95)
    K.light("AREA", (-1.0, -2.0, 2.0), 300, (1, .82, .50), .5, (0, 3, 1.5)).visible_glossy = False
    box(O.WOOD(0), None, (0, 2.4, .42), (2.7, .14, .30), bevel=.02)
    G_ = [ball(K.pbr("q_tb%d" % i, (.30, .22, .10), .15, coat=1., emit=(1, .60, .14), es=.0), None, (-1.125 + .25 * i, 2.31, .44), (.082, .05, .082)) for i in range(10)]
    MT = [bpy.data.materials["q_tb%d" % i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"] for i in range(10)]

    def anim(t, lt, u):
        ST(t)
        a = 2 * PI * (lt / 3.4)
        m.E.location, m.E.rotation_euler = (0, 3.3, 1.52), (.35 * math.sin(a), .08 * math.sin(a * .7), a)
        f = abs(math.cos(a))
        n = 1 + 9 * f
        for i, s in enumerate(MT):
            s.default_value = 2.6 * max(0, min(1, n - i))
        assert len(G_) == 10
        dolly(u, (-.6, -.75, 1.35), (.45, -.55, 1.15), (0, 3, 1.10), (0, 3, 1.08), 24, (.05, -.05))
        return {}
    return anim


def s_noball(S, T):
    """Ten times? so Mumu is no ball! Burghi throws the ball he has painted over his shoulder: it bounces off a frame, off a second, comes back on his cap."""
    gallery(1.1)
    for x in (-1.5, 0, 1.5):
        frame((x, 4.2, 1.55), .8, .95)
    b = R.burghi()
    o = ball(K.pbr("q_bl5", (.62, .22, .04), .35, coat=.7, col2=(.70, .52, .22), cscale=2), None, (0, 0, 0), (.13,) * 3)
    PT = [(.42, 1.75, .95), (.9, 2.6, 1.9), (1.5, 4.0, 1.55), (.6, 3.0, 2.2), (-1.4, 4.0, 1.75), (-.7, 2.9, 2.15), (.0, 2.12, 1.52)]

    def anim(t, lt, u):
        k = seg(u, .22, .80) * (len(PT) - 1)
        i = min(len(PT) - 2, int(k))
        f = min(1, k - i)
        p = Vector(PT[i]).lerp(Vector(PT[i + 1]), f)
        hit = seg(u, .80, .84) * (1 - seg(u, .84, .95))
        o.location = p + Vector((0, 0, .06 * hit))
        o.rotation_euler = (9 * u, 7 * u, 0)
        bu(T, t, lt, b, 0, 2.15, .0, z=.02 - .05 * hit, look=(.5 * math.sin(5 * t) * (u > .25), .7 * (u > .7)), wide=1.0 + .5 * hit, brow=.9 - 1.5 * hit, tilt=.05, arms=(.6, 1.3 + 1.2 * seg(u, .14, .24)), blink=9)
        dolly(u, (-.45, -.75, 1.05), (.35, -.80, 1.30), (0, 2.8, 1.12), (0, 2.8, 1.18), 22, (.04, -.05))
        return {}
    return anim


def s_ball(S, T):
    """Well done: a ball and the long stone turn side by side in the same lamp; two lines of light draw themselves behind: one flat as a table, the other mountains and valleys; Ziad between them."""
    P.air("blk36", .6)
    ST = O.stars(400, 21, 60, 1.0)
    ST(0)
    key(1.1, (0, 2.6, 1.2))
    z = R.ziad((-.02, 2.75, -.15), .05)
    bl = ball(K.pbr("q_bl6", (.33, .115, .045), .8, bump=1., bscale=10, col2=(.17, .062, .030), cscale=3.5), None, (-1.0, 2.5, 1.5), (.25,) * 3)
    m = Mumu("cigar", .40)
    n = 150
    D = [W.Dots(n, c, 2.6, "crv%d" % i) for i, c in enumerate(((.50, 1, .62), (1, .60, .14)))]

    def anim(t, lt, u):
        a = 2 * PI * lt / 2.6
        bl.rotation_euler = (.3, 0, a)
        m.E.location, m.E.rotation_euler = (1.0, 2.5, 1.5), (.2, 0, a)
        q = np.linspace(0, 1, n)
        g = 2 * PI * (lt - 2.2 * (1 - q)) / 2.6
        on = (lt - 2.2 * (1 - q) > 0)
        D[0].set(np.stack([-1.55 + 1.1 * q, 0 * q + 2.45, 0 * q + .86], -1), .011 * on)
        D[1].set(np.stack([.45 + 1.1 * q, 0 * q + 2.45, .72 + .34 * np.abs(np.cos(g))], -1), .011 * on)
        zi(T, t, z, (.55, -.22, 1.38, .3, .1), (-.55, -.22, 1.38, .3, .1), ease(seg(u, .05, .22)), yaw=.35 * math.sin(1.4 * t), brows=.8, blink=lt - 1.3)
        dolly(u, (-.35, -.95, 1.15), (.35, -.80, 1.25), (0, 2.6, 1.14), (0, 2.6, 1.16), 23, (-.04, .04))
        return {}
    return anim
