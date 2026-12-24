"""FILM 38, scene 12: a light like a screw.

Lines: 0 B Ziad... your belly makes a noise | 1 Z that's not my belly! some of his relatives rumble in a very deep voice | 2 B as if there were an elephant in the burrow! | 3 Z they say to the stranger: this is my house | 4 B and what's this glimmer? | 5 Z a light we do not see, and some of their kinds see it: a light that turns like a screw! | 6 B like me?! a light in my shape?! | 7 Z it turns while it walks! | 8 B at last somebody values screws!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from punch import GUARD, SPREAD, Champ, jab, key, water
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "BBC Wildlife"), (3, 3, "BBC Wildlife"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_belly)), dict(t0=w(1) - .3, f=live(s_rumble)), dict(t0=w(2) - .3, f=live(s_elephant)), dict(t0=w(3) - .3, f=live(s_stranger)),
            dict(t0=w(4) - .3, f=live(s_glimmer)), dict(t0=w(5) - .3, f=live(s_screw)), dict(t0=w(6) - .3, f=live(s_likeme)), dict(t0=w(7) - .3, f=live(s_walks)),
            dict(t0=w(8) - .3, f=live(s_atlast))]


def quiet(seed=1, look="nit38", k=1.5, n=34):
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    R.reef(n, ((-7, 7), (4.8, 9), 0), seed, (.9, 2.))
    key(.8, (0, 2.4, .8))
    return bb


def s_belly(S, T):
    """Ziad, your belly makes a noise: after the feast; both on a round coral table, legs hanging; a hum: the sand on the table dances in rings; Burghi lays an ear on Ziad's belly."""
    bb = quiet(1)
    z = R.ziad((-.42, 2.65, 0), .1)
    b = R.burghi()
    D = R.W.Dots(260, (.86, .62, .28), .15, "snd")
    q = np.random.default_rng(2)
    r = np.round(q.uniform(1, 6, 260)) * .16 + q.normal(size=260) * .012
    a = q.uniform(0, 2 * PI, 260)

    def anim(t, lt, u):
        bb(t)
        h = np.abs(np.sin(24 * t - 9 * r)) * .06 * (.6 + .4 * math.sin(3 * t))
        D.set(np.stack([-.1 + r * 1.3 * np.cos(a), 2.25 + r * .7 * np.sin(a), .03 + h], -1), .012)
        k = ease(seg(u, .25, .5))
        bu(T, t, lt, b, lerp(.95, .30, k), 2.35, lerp(-.2, .75, k), z=.02, look=(-.7, -.1), wide=1.1, brow=.7, tilt=-.45 * k, nod=.10 * k, arms=(.9, .9), blink=lt - 1.6)
        zi(T, t, z, (.40, -.30, 1.15, .7, .1), (-.40, -.30, 1.15, .7, .1), k, yaw=.30, pitch=.25 * k, brows=.8, blink=lt - 1.2)
        dolly(u, (.45, -.55, 1.15), (.0, -.35, 1.10), (.05, 2.5, .95), (.0, 2.5, 1.0), 24, (.05, -.05))
        return {}
    return anim


def s_rumble(S, T):
    """Not my belly: the deep hum comes out of the ground: a hole; a brown relative in it hums, the throat trembles, hoops of sound go up; Ziad's hair and coral shiver."""
    bb = quiet(2)
    R.rock((.80, 2.75, .0), (.72, .55, .22), 5)
    cyl(O.INK(), None, (.80, 2.52, .235), .26, .02, n=60)
    c = Champ("wife", 1.05)
    rg = R.rings(5)
    z = R.ziad((-.95, 2.65, 0), .45)

    def anim(t, lt, u):
        bb(t)
        c.pose(t, (.80, 2.72, .02 + .006 * math.sin(60 * t)), -.1, rear=.85, curl=.1, wide=.5, brow=.5, talk=.7 + .3 * math.sin(20 * t), look=(-.3, .2), blink=lt - 2.)
        rg((.80, 2.62, .80), (t * .55) % 1 * 1.4, 1.1, .16, (.0, 0, 0))
        zi(T, t, z, (.56, -.28, 1.0, .7, .1), (-.38, -.24, 1.32, .4, .1), ease(seg(u, .05, .2)), yaw=.42, pitch=.10, tilt=.008 * math.sin(50 * t), brows=.8, blink=lt - 1.8)
        dolly(u, (-.35, -.75, 1.05), (.20, -.65, .95), (-.05, 2.7, .82), (.02, 2.7, .85), 23, (-.05, .05))
        return {}
    return anim


def s_elephant(S, T):
    """An elephant in the burrow! Burghi's picture of it: out of the small hole grows a grey-green trunk, then two great ears; the rock lifts; it takes his bow tie."""
    bb = quiet(3)
    R.rock((.62, 3.1, .0), (1.15, .8, .42), 7)
    m = mat("p_ele", (.26, .25, .17), .85, bump=.7, bscale=22, col2=(.20, .22, .13), cscale=5.)
    H_ = K.empty("ele", (0, 0, 0))
    ball(m, H_, (0, .12, 0), (.46, .42, .44))
    er = []
    for q in (-1, 1):
        e = K.empty("ear", (q * .36, .15, .08), H_)
        ball(m, e, (q * .34, 0, -.02), (.42, .05, .46))
        ball(mat("p_el2", (.50, .30, .15), .8), e, (q * .33, -.035, -.03), (.31, .03, .35))
        er.append((e, q))
        ball(mat("n_gew", (.94, .88, .72), .1, coat=1.), H_, (q * .19, -.26, .12), (.075, .05, .085))
        ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), H_, (q * .185, -.305, .12), (.034, .02, .042))
        K.tube("tsk", [(q * .17, -.24, -.18), (q * .22, -.42, -.28), (q * .21, -.56, -.20)], .035, mat("p_ivr", (.92, .84, .62), .4, coat=.4), H_, [1.2, .9, .3])
    tr = K.tube("trk", [(0, 0, 0)] * 7, .125, m, None, [1.25, 1.1, .95, .8, .7, .62, .55])
    b = R.burghi(bow=False)
    E = K.empty("bwt", (0, 0, 0))
    mb = mat("p_bow", (.95, .46, .035), .4, coat=.7)
    for s in (-1, 1):
        ball(mb, E, (s * .072, 0, 0), (.072, .024, .048), (0, s * .18, 0))
    ball(mb, E, (0, -.01, 0), (.024, .022, .026))

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .10, .50))
        H_.location = (.62, 3.0, lerp(-.55, .72, k))
        H_.rotation_euler = (.05 * math.sin(2 * t), .05 * math.sin(1.6 * t), -.15)
        for e, q in er:
            e.rotation_euler.z = q * (.35 * math.sin(3 * t) + .15)
        g = ease(seg(u, .55, .72))
        q = ease(seg(u, .78, .95))
        c0 = Vector((.60, 2.66, H_.location.z - .10))
        tip = Vector((lerp(.30, -.38, g) + .3 * q, lerp(2.2, 1.98, g), lerp(.35, .92, g) + .55 * q))
        A.pts(tr, [c0.lerp(tip, i / 6) + Vector((0, -.16 * math.sin(PI * i / 6), (-.22 + .30 * q) * math.sin(PI * i / 6))) + Vector((.02 * math.sin(3 * t + i), 0, 0)) for i in range(7)])
        bx = Vector((-.55, 2.12, .885))
        E.location = bx if u < .76 else tip + Vector((-.03, -.12, .02))
        E.rotation_euler = (0, 0, 0) if u < .76 else (0, .4 * math.sin(5 * t), 0)
        bu(T, t, lt, b, -.55, 2.40, -.15, z=.02, look=(.7, .1 + .3 * k), wide=1.1 + .4 * k, brow=-.7, tilt=-.08 * k, arms=(1.0 + .6 * k, 1.0 + .6 * k), blink=lt - 1.)
        dolly(u, (-.35, -.75, 1.05), (.15, -.95, 1.10), (-.05, 2.7, .88), (.08, 2.7, .95), 22, (-.05, .06))
        return {}
    return anim


def s_stranger(S, T):
    """This is my house: the hum runs through the sand to a stranger with a suitcase before the hole; he reads the trembling sand, bows, turns round."""
    bb = quiet(4)
    R.rock((-.85, 3.0, .0), (.72, .55, .22), 5)
    cyl(O.INK(), None, (-.85, 2.77, .235), .26, .02, n=60)
    c = Champ("wife", .85)
    s_ = Champ("rival", .85)
    sc = box(mat("p_cse", (.46, .20, .045), .6, coat=.3), None, (0, 0, 0), (.26, .11, .19), bevel=.02)
    D = R.W.Dots(420, (.86, .62, .28), .15, "snd")
    q = np.random.default_rng(3)
    X, Y = q.uniform(-.75, 1.6, 420), q.uniform(1.7, 3.1, 420)
    z = R.ziad((.35, 3.9, 0), .0)

    def anim(t, lt, u):
        bb(t)
        d = np.hypot(X + .85, Y - 2.75)
        D.set(np.stack([X, Y, .02 + .10 * np.maximum(0, np.sin(7 * d - 13 * t)) ** 4 * np.exp(-.6 * d)], -1), .010)
        c.pose(t, (-.85, 2.95, .02 + .005 * math.sin(60 * t)), .5, rear=.80, curl=.1, wide=.4, brow=.8, talk=.7 + .3 * math.sin(20 * t), look=(.6, 0))
        k = ease(seg(u, .0, .25))
        g = ease(seg(u, .62, .95))
        bw = math.sin(PI * seg(u, .42, .60))
        x = lerp(2.1, .82, k) + 1.4 * g
        s_.pose(t, (x, 2.45, 0), lerp(-PI / 2, PI / 2, ease(seg(u, .60, .70))), rear=.5 - .4 * bw, nod=.4 * bw, wide=.9, walk=(k < 1) or g > 0, brow=-.3, look=(0, -.2))
        sc.location = (x + (-.25 if u < .65 else .25), 2.05, .12 + .02 * abs(math.sin(8 * t)))
        zi(T, t, z, (.42, -.32, 1.22, .5, .1), (-.42, -.32, 1.22, .5, .1), ease(seg(u, .05, .2)), pitch=.08, brows=.6, blink=lt - 1.5)
        dolly(u, (.25, -.75, 1.15), (.05, -.95, 1.0), (.0, 2.9, .78), (.0, 2.9, .78), 22, (.05, -.05))
        return {}
    return anim


def s_glimmer(S, T):
    """What's this glimmer? In the dark a thread of gold flickers over Burghi's head, behind him, under him; he turns after it; it is gone; it is on his nose."""
    bb = quiet(5, "blk38", 2.0)
    b = R.burghi()
    sl = R.Screwlight(120, .05, 4, w=.03)
    L = K.light("POINT", (0, 0, 0), 14, (1, .74, .30), .05)

    def anim(t, lt, u):
        bb(t)
        a = 3.4 * lt
        p = Vector((.62 * math.cos(a), 2.20 + .55 * math.sin(a), 1.15 + .42 * math.sin(1.7 * a)))
        d = Vector((-math.sin(a), .9 * math.cos(a), .8 * math.cos(1.7 * a))).normalized() * .42
        if u > .80:
            p, d = Vector((-.18, 1.80, 1.12)), Vector((.36, 0, .0))
        sl.set(p, p + d, t * 2)
        L.location = p + Vector((0, -.12, 0))
        bu(T, t, lt, b, 0, 2.30, .5 * math.cos(a) * (u < .8), z=.02, look=(math.cos(a), math.sin(1.7 * a)) if u < .8 else (0, -.2), wide=1.3, brow=.7, tilt=.10 * math.sin(a), arms=(1.2, 1.2), blink=9)
        dolly(u, (-.45, -.45, 1.10), (.15, -.30, 1.15), (0, 2.3, 1.02), (0, 2.3, 1.05), 23, (-.05, .05))
        return {}
    return anim


def s_screw(S, T):
    """A light that turns like a screw: from the armour of the champion's tail grows a great golden ribbon of light, winds itself through the reef as a spiral; Ziad's hand follows it."""
    bb = quiet(6, "nit38", 1.4)
    c = Champ("champ", 1.05)
    R.rock((-1.35, 3.2, .0), (.60, .5, .28), 6)
    sl = R.Screwlight(320, .27, 5, w=.085)
    z = R.ziad((-.10, 2.55, 0), .30)
    L = K.light("POINT", (.8, 2.6, 1.6), 1, (1, .74, .30), .3)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .32, .88))
        c.pose(t, (-1.35, 3.15, .24), PI / 2 + .5, rear=.45, curl=.55, wide=.8, look=(.4, .3), blink=lt - 2.)
        sl.set((-1.0, 3.35, 1.22), (2.5, 3.55, 1.72), t, k)
        L.location = (lerp(-1, 2.2, k), 2.9, 1.5)
        L.data.energy = 26 * min(1, 4 * k)
        zi(T, t, z, (.52, -.26, lerp(1.0, 1.45, k), .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .10, .4)), yaw=lerp(-.35, .40, k), brows=.8, blink=lt - 2.6)
        dolly(u, (-.55, -1.05, 1.15), (.35, -1.15, 1.30), (-.30, 3.0, 1.0), (.25, 3.0, 1.15), 21, (-.05, .05))
        return {}
    return anim


def s_likeme(S, T):
    """Like me? A light in my shape? Burghi takes the screw off his own head, holds it beside the light: the same threads: his eyes grow wet with pride."""
    bb = quiet(7, "lag38", 1.05)
    b = R.burghi()
    for o in bpy.data.objects["b_head"].children:
        if o.name.split(".")[0] in ("screw", "shaft", "slot"):
            o.hide_render = True
    E = K.empty("scw", (0, 0, 0))
    m = mat("p_scw", (.90, .58, .20), .28, .95)
    cyl(m, E, (0, 0, .22), .11, .065, bevel=.012, n=48)
    cyl(m, E, (0, 0, .0), .045, .42, n=30)
    box(O.INK(), E, (0, 0, .254), (.17, .026, .010), bevel=0)
    K.tube("scw", [(.055 * math.cos(a), .055 * math.sin(a), .17 - .0125 * a) for a in np.linspace(0, 30, 90)], .013, m, E)
    sl = R.Screwlight(160, .085, 4.8, w=.05)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .10, .35))
        bu(T, t, lt, b, .0, 2.35, 0, z=.02, look=(.7 - 1.4 * seg(u, .45, .55), .1), wide=1.4, brow=.5, tilt=.08 * math.sin(3 * t), arms=(1.95, 1.95), blink=lt - 1.9)
        E.location = (-.50, 2.02, lerp(1.70, 1.28, k))
        E.rotation_euler = (.15, .15, 4 * t)
        sl.set((.52, 2.02, 1.05), (.44, 2.02, 1.52), t * .8, max(.01, k))
        dolly(u, (.35, -.15, 1.15), (.0, .05, 1.18), (0, 2.3, 1.10), (0, 2.3, 1.12), 24, (.04, -.04))
        return {}
    return anim


def s_walks(S, T):
    """It turns while it walks: Ziad leads the light along like a dancer: it winds round his arm, over Burghi, round a coral, away into the dark; everything behind it glows."""
    bb = quiet(8, "nit38", 1.5)
    z = R.ziad((-.62, 2.60, 0), .25)
    b = R.burghi()
    sl = [R.Screwlight(200, .20 + .05 * i, 3.5, ((1, .74, .26), (.98, .58, .12), (.86, .80, .34))[i], .06) for i in range(3)]
    L = K.light("POINT", (0, 2.6, 1.4), 24, (1, .74, .30), .3)

    def anim(t, lt, u):
        bb(t)
        for i, s in enumerate(sl):
            q = (.42 * lt + .33 * i) % 1.0
            x = lerp(-3.6, 3.2, q)
            s.set((x, 2.95 + .5 * math.sin(2 * i), 1.25 + .28 * i), (x + 1.5, 3.05 + .5 * math.sin(2 * i + .8), 1.35 + .25 * i + .2 * math.sin(3 * q)), t)
        L.location = (lerp(-2, 2, (.42 * lt) % 1), 2.5, 1.5)
        a = 1.5 * t
        zi(T, t, z, (.52 + .08 * math.sin(a), -.30, 1.35 + .10 * math.cos(a), .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.35 * math.sin(a * .7), brows=.9, blink=lt - 1.5)
        bu(T, t, lt, b, .72, 2.45, 2 * PI * ease(seg(u, .2, .8)), z=.02, look=(.5, .5), wide=1.2, brow=.8, tilt=.08 * math.sin(4 * t), arms=(1.8, 1.8), blink=9)
        dolly(u, (.45, -.95, 1.05), (-.25, -1.05, 1.15), (.05, 2.8, 1.0), (.05, 2.8, 1.05), 21, (.06, -.06))
        return {}
    return anim


def s_atlast(S, T):
    """At last somebody values screws! Burghi on a small stage, a crown of light round his screw, bows to all sides; the little relative claps with his gloves."""
    bb = quiet(9, "lag38", 1.05)
    cyl(mat("p_rng", (.62, .43, .19), .95, bump=.5, bscale=20), None, (-.15, 2.5, .10), .72, .20, bevel=.04, n=70)
    b = R.burghi()
    c = Champ("wife", .85)
    m = glow("p_scl", (1, .74, .26), 1.1)
    cw = K.empty("crw", (0, 0, .50), bpy.data.objects["b_head"])
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cone", "crw", m, cw, loc=(.17 * math.cos(a), .17 * math.sin(a), .02), rot=(0, PI / 2 - .5, a), radius1=.018, radius2=0, depth=.13 if i % 2 else .08, vertices=8)
    ring(m, cw, (0, 0, 0), .115, .008, (0, 0, 0))
    K.light("SPOT", (-.4, .6, 3.4), 220, (1, .84, .5), .1, (-.15, 2.5, .8), angle=30)

    def anim(t, lt, u):
        bb(t)
        cw.rotation_euler.z = 1.4 * t
        bw = math.sin(PI * seg(u, .45, .62)) + math.sin(PI * seg(u, .70, .88))
        bu(T, t, lt, b, -.15, 2.5, .35 * math.sin(1.3 * t), z=.21, look=(.2, .2), wide=.9, brow=1., nod=.35 * bw, tilt=.06 * math.sin(3 * t), arms=(1.4 + .5 * bw, 1.4 + .5 * bw), blink=lt - 1.4)
        p = abs(math.sin(8 * t))
        c.pose(t, (1.10, 2.65, 0), -.55, rear=.75, curl=.1, wide=1., look=(-.5, .4), fists=((-.05 - .10 * p, -.20, .10), (.05 + .10 * p, -.20, .10)), brow=.2)
        dolly(u, (.45, -.65, 1.05), (.05, -.55, 1.15), (.15, 2.6, .95), (.12, 2.6, 1.0), 23, (-.05, .05))
        return {}
    return anim
