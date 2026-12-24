"""FILM 38, scene 1: the champion who does not come out.

Lines: 0 B good evening, sea! in one hour, the fight of the year! | 1 Z and the champion? | 2 B locked himself in, does not answer | 3 Z strange! his punch breaks glass | 4 B his rival has arrived: Volcano, twice his size | 5 Z how long is ours? | 6 B a small banana | 7 Z a mantis shrimp, here called Pepper | 8 B a champion afraid? I'll find the secret"""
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
SOURCES = [(3, 3, "National Geographic"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ring)), dict(t0=w(1) - .3, f=live(s_where)), dict(t0=w(2) - .3, f=live(s_door)), dict(t0=w(3) - .3, f=live(s_glass)),
            dict(t0=w(4) - .3, f=live(s_volcano)), dict(t0=w(5) - .3, f=live(s_poster)), dict(t0=w(6) - .3, f=live(s_banana)), dict(t0=w(7) - .3, f=live(s_name)),
            dict(t0=w(8) - .3, f=live(s_secret))]


def night(seed=1, n=64, look="lag38", lamps=True, st=True):
    """The coral colosseum: ring, stands, reef. Returns set(t, joy)."""
    bb = water(look, 1., seed=seed)
    R.floor(seed=seed)
    ar = R.arena((0, 3.0, 0), 1.55, lamps, seed=seed)
    cr = R.stands(n, 4.6, seed) if st else (lambda t, joy=0: None)
    R.reef(30, ((-9, 9), (8.2, 12), .2), seed, (1.2, 2.6))
    R.reef(12, ((-5.4, 5.4), (1.0, 4.6), 0), seed + 7, (.5, .9), lambda x, y: abs(x) < 2.8)
    key(.62, (0, 2.9, .8))

    def f(t, joy=.3):
        bb(t)
        ar(t)
        cr(t, joy)
    return f


def s_ring(S, T):
    """Good evening, sea! The camera dives from high over the coral stands down to the ring; amber jellyfish swing; Burghi rises with the microphone, arms wide, in the middle."""
    f = night(1, 84)
    b = R.burghi()
    mc = U.mic((0, 0, 0), .98, .9)

    def anim(t, lt, u):
        f(t, .9)
        k = ease(seg(u, .0, .30))
        bu(T, t, lt, b, 0, 3.05, .06 * math.sin(2 * t), z=lerp(-.9, .09, k), look=(.5 * math.sin(1.5 * t), .3), wide=1.1, brow=.8, tilt=.10 * math.sin(3 * t), arms=(1.6 + .3 * math.sin(4 * t), 1.6 - .3 * math.sin(4 * t)), blink=lt - 2.)
        mc.location = (.36, 2.70, .06)
        dolly(ease(u), (1.9, -2.6, 3.6), (-.35, -.75, 1.15), (0, 4.2, .9), (0, 3.2, 1.02), 21, (.10, -.03))
        return {}
    return anim


def s_where(S, T):
    """And the champion? The lamp of the ring falls on an empty corner: a small stool, a towel, no one. Ziad points at it."""
    f = night(2, 60)
    z = R.ziad((-1.15, 2.55, .06), .55)
    cyl(O.WOOD(0), None, (.95, 3.35, .20), .20, .05)
    for a in range(3):
        cyl(O.WOOD(1), None, (.95 + .13 * math.cos(2.1 * a), 3.35 + .13 * math.sin(2.1 * a), .10), .020, .22)
    box(mat("p_twl", (.86, .70, .40), .9, bump=.5, bscale=60), None, (.95, 3.20, .24), (.24, .05, .02), bevel=.01)
    box(mat("p_twl", (.86, .70, .40), .9, bump=.5, bscale=60), None, (.95, 3.165, .14), (.24, .02, .20), bevel=.008)
    K.light("SPOT", (.95, 2.6, 3.4), 240, (1, .84, .50), .1, (.95, 3.35, .1), angle=26)

    def anim(t, lt, u):
        f(t, .15)
        zi(T, t, z, (.62, -.30, 1.20, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .08, .3)), yaw=.45, pitch=.05, brows=.7, blink=lt - 1.)
        dolly(u, (.95, -.35, 1.05), (.45, .05, .95), (-.05, 3.1, .85), (.10, 3.1, .75), 22, (-.05, .05))
        return {}
    return anim


def s_door(S, T):
    """He has locked himself in: a round shell door in a rock; Burghi knocks with his claw, puts his ear on it, knocks with his whole head."""
    bb = water("lag38", 1., seed=3)
    R.floor(seed=3)
    d = R.burrow((.55, 3.1, 0), 1.25, -.12)
    R.reef(26, ((-6, 6), (4.6, 8), 0), 3, (.9, 1.9))
    R.reef(8, ((-3.6, 3.6), (2.4, 3.6), 0), 5, (.4, .7), lambda x, y: -1.7 < x < 2.0)
    j = R.jelly((-.62, 2.35, 1.72), .28, 20)
    key(.9, (.3, 2.6, .7))
    b = R.burghi()

    def anim(t, lt, u):
        bb(t)
        j(t)
        n = max(0, math.sin(15 * lt)) if .10 < u < .34 or .68 < u < .92 else 0
        d(0, 0, .015 * n)
        e = ease(seg(u, .38, .46)) * (1 - ease(seg(u, .62, .68)))
        bu(T, t, lt, b, -.42 + .10 * e, 2.25 + .25 * e, -.75, z=.02, look=(.9, 0), wide=.9 + .4 * e, brow=.8, tilt=.28 * e + .05 * n * (u > .6), nod=.10 * n * (u > .6), arms=(.6, 1.45 + .35 * n), blink=lt - 1.9)
        dolly(u, (-1.35, -.35, 1.15), (-.55, -.65, 1.05), (.15, 2.8, .75), (.10, 2.7, .78), 23, (.05, -.05))
        return {}
    return anim


def s_glass(S, T):
    """His punch breaks glass! In the dark, a pane as tall as a man; a small glove comes from the left: the pane bursts into golden shards that hang in the water."""
    bb = water("blk38", 1.2, rays=False, seed=4)
    R.floor((.30, .22, .11), .1, seed=4)
    c = Champ("champ", 1.25)
    K.light("AREA", (-2.2, .2, 1.8), 60, (1, .80, .48), .9, (-.3, 2.5, .5)).visible_glossy = False
    K.light("AREA", (2.2, 4.2, 2.0), 110, (.95, 1, .55), 1.0, (.4, 2.5, .7))
    q = random.Random(5)
    gm = mat("p_gls", (.66, .86, .55), .05, coat=1., alpha=.34)
    SH = []
    for i in range(9):
        for j_ in range(9):
            y, z = 1.55 + .22 * i, .10 + .20 * j_
            v = [(0, dy + q.uniform(-.035, .035) * (0 < i < 8), dz + q.uniform(-.03, .03)) for dy, dz in ((-.11, -.10), (.11, -.10), (.11, .10), (-.11, .10))]
            o = K.mesh("shd", v, [(0, 1, 2), (0, 2, 3)], gm, None, smooth=False)
            o.modifiers.new("t", "SOLIDIFY").thickness = .018
            SH.append((o, Vector((.55, y, z)), Vector((q.uniform(.5, 2.0), (y - 2.45) * q.uniform(.4, 1.0), (z - .55) * q.uniform(.4, 1.) + q.uniform(-.1, .4))), [q.uniform(-4, 4) for _ in range(3)]))
    fl = R.flash()

    def anim(t, lt, u):
        bb(t)
        h = .46
        k = max(0, math.exp(-7 * (u - h) * 3) if u > h else ease(seg(u, h - .035, h)))
        c.pose(t, (-.42 + .12 * k, 2.45, .02), PI / 2, rear=.55, curl=.10, wide=.7, brow=.9, look=(0, .1), fists=jab(k, 1, .44), blink=lt - .6)
        g = max(0, u - h)
        for o, p, v, a in SH:
            e = 1 - math.exp(-3.2 * g)
            o.location = p + v * e * .85 + Vector((0, 0, -.15 * g))
            o.rotation_euler = [x * e for x in a]
        fl((.50, 2.40, .55), seg(u, h, h + .10), .8)
        dolly(u, (.05, -.75, .70), (.75, -.55, .95), (.0, 2.6, .60), (.35, 2.7, .75), 23, (.05, -.07))
        return {}
    return anim


def s_volcano(S, T):
    """His rival has arrived: over the edge of the stands a big dark red one climbs into the ring: scars, a gold belt, fists like melons; the crowd shrinks back."""
    f = night(5, 70)
    v = Champ("rival", 2.35, scar=True, belt=True)
    b = R.burghi()
    pf = R.puff()

    def anim(t, lt, u):
        f(t, .9 * (1 - seg(u, .3, .5)))
        k = ease(seg(u, .08, .48))
        v.pose(t, (lerp(2.5, .62, k), 3.2, .08 + .25 * math.sin(PI * k)), lerp(-1.0, -.18, k), rear=lerp(.2, .72, ease(seg(u, .42, .62))), curl=.12, walk=1 - seg(u, .44, .5), wide=.25, brow=1., look=(-.3, -.1), fists=R.GUARD if u < .68 else tuple((x * (1 + .5 * abs(math.sin(9 * t))), y, z) for x, y, z in R.GUARD), talk=.4)
        pf((.62, 2.9, .10), seg(u, .47, .75), .9)
        bu(T, t, lt, b, -1.10, 2.45, .30, z=.08, look=(.8, .4), wide=1.3, brow=.9, tilt=-.10, arms=(1.0, 1.7), blink=lt - 2.)
        dolly(u, (-.65, -1.0, .75), (.15, -.95, .60), (.35, 3.1, .85), (.05, 3.0, .98), 21, (-.07, .06))
        return {}
    return anim


def s_poster(S, T):
    """How long is ours? Ziad holds a ruler of wood beside the empty name place on the wall; behind him the rival practises: the rock shakes."""
    f = night(6, 50)
    z = R.ziad((-.62, 2.45, .06), .15)
    v = Champ("rival", 2.0, scar=True, belt=True)
    E = K.empty("rul", (0, 0, 0))
    box(O.WOOD(0), E, (0, 0, 0), (.62, .014, .085), bevel=.004)
    for i in range(16):
        box(O.INK(), E, (-.29 + .0387 * i, -.009, .028 if i % 5 else .018), (.005, .004, .026 if i % 5 else .046), bevel=0)

    def anim(t, lt, u):
        f(t, .3)
        k = abs(math.sin(5 * t)) ** 6
        v.pose(t, (1.05, 3.45, .08), -.35, rear=.7, curl=.1, wide=.3, brow=.9, fists=jab(k, 1 if math.sin(5 * t) > 0 else -1), look=(-.2, 0))
        zi(T, t, z, (.44, -.42, 1.13, .9, .1), (-.14, -.42, 1.13, .9, .1), ease(seg(u, .0, .22)), yaw=.10, pitch=.05, brows=.8, blink=lt - .9)
        E.location, E.rotation_euler = (-.47, 1.98, lerp(.9, 1.20, ease(seg(u, .0, .22)))), (-.15, .04 * math.sin(2 * t), .15)
        dolly(u, (.45, -.75, 1.2), (.10, -.55, 1.18), (.05, 2.9, 1.0), (-.05, 2.7, 1.08), 24, (.04, -.04))
        return {}
    return anim


def s_banana(S, T):
    """Like a small banana! On Burghi's open claw lies a banana; a tiny drawing... no: the champion's shadow falls beside it: exactly as long."""
    bb = water("lag38", 1., seed=7)
    R.floor(seed=7)
    R.reef(40, ((-7, 7), (5, 9), 0), 7, (.9, 1.9))
    j = R.jelly((-.75, 2.9, 1.75), .3, 26, seed=1)
    key(1., (0, 2.2, .7))
    b = R.burghi()
    rk = R.rock((.30, 1.75, .18), (.62, .42, .34), 3)
    ym = mat("p_ban", (.92, .66, .040), .4, coat=.4, bump=.15, bscale=12)
    B_ = K.empty("ban", (0, 0, 0))
    K.tube("ban", [(-.21, 0, .10), (-.13, 0, .015), (0, 0, -.018), (.13, 0, .015), (.20, 0, .085)], .050, ym, B_, [.35, 1, 1.1, 1, .40])
    cyl(mat("p_bst", (.22, .15, .03), .8), B_, (.215, 0, .110), .014, .05, (0, .7, 0))
    c = Champ("champ", .40)

    def anim(t, lt, u):
        bb(t)
        j(t)
        k = ease(seg(u, .10, .32))
        B_.location, B_.rotation_euler = (lerp(-.10, .26, k), 1.88, lerp(1.1, .66, k)), (0, .1 * math.sin(3 * t) * (1 - k), 0)
        c.pose(t, (.24, 1.50, .50) if u > .36 else (0, 0, -9), PI / 2 - .12, rear=.0, wide=.7, look=(.0, .1), blink=lt - 1.)
        bu(T, t, lt, b, -.62, 2.35, .12, z=.02, look=(.7, -.5), wide=1.0, brow=.8, tilt=-.10, nod=.14, arms=(.9, 1.35), blink=lt - 1.3)
        dolly(u, (.55, -.75, 1.05), (.20, -.55, .98), (-.05, 2.0, .80), (-.02, 1.9, .78), 24, (-.05, .05))
        return {}
    return anim


def s_name(S, T):
    """A mantis shrimp, here called Pepper: he shows himself as he was: green armour, orange edges, two round red gloves, each eye turning by itself; the camera goes round him."""
    bb = water("day38", 1., seed=8)
    R.floor(seed=8)
    R.rock((0, 2.35, .02), (.95, .75, .22), 6)
    R.reef(44, ((-7, 7), (4.2, 9), 0), 8, (.8, 1.9))
    R.reef(8, ((-2.6, 2.6), (2.0, 3.6), 0), 9, (.35, .6), lambda x, y: abs(x) < 1.2)
    key(1., (0, 2.3, .5))
    c = Champ("champ", 1.15)

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .50, .56)
        p = math.sin(PI * seg(u, .72, .80))
        c.pose(t, (0, 2.45, .20), .35 * math.sin(.7 * t), rear=.62 * ease(seg(u, .05, .35)), curl=.10, wide=.75, eyes=((.8 * math.sin(1.7 * t), .5 * math.cos(1.3 * t)), (.8 * math.cos(1.1 * t), -.5 * math.sin(1.9 * t))) if k <= 0 else ((0, 0), (0, 0)), fists=jab(p, 1, .30) if u > .4 else None, brow=.6 * k, blink=lt - 2.4)
        dolly(u, (-1.15, .55, .75), (.60, .55, .68), (0, 2.4, .60), (0, 2.35, .68), 27, (-.06, .05))
        return {}
    return anim


def s_secret(S, T):
    """A champion afraid? I'll find the secret! Burghi in a detective's coat of light: with a lamp in the claw he creeps along the ring; behind the shell door two eyes look out of the keyhole's gap, gone."""
    bb = water("nit38", 1.1, seed=9)
    R.floor(seed=9)
    d = R.burrow((.95, 3.5, 0), 1.2, -.15)
    R.reef(34, ((-7, 7), (5, 9), 0), 9, (.9, 2.))
    key(.55, (0, 2.6, .8))
    b = R.burghi()
    c = Champ("soft", .85)
    j = R.jelly((0, 0, 0), .20, 26, seed=2, n=7)

    def anim(t, lt, u):
        bb(t)
        g = ease(seg(u, .45, .55)) * (1 - ease(seg(u, .72, .77)))
        d(.30 * g, 10)
        c.pose(t, (.80, 3.62, .30), -.10, rear=.45, wide=1., look=(-.8, 0), jelly=1., blink=lt - 3.1)
        x = lerp(-1.5, -.42, ease(seg(u, 0, .6)))
        bu(T, t, lt, b, x, 2.30, -.35, z=.02 + .03 * abs(math.sin(5 * t)), look=(.6 if u > .55 else -.5, .1), wide=1.0 + .4 * (u > .74), brow=.7, tilt=.12 * math.sin(2.5 * t), arms=(.6, 1.55), blink=lt - 1.6)
        j(t, (x + .46, 1.88, 1.10))
        dolly(u, (-.95, -.45, 1.05), (.10, -.65, 1.0), (-.45, 2.7, .82), (.12, 2.8, .82), 23, (.05, -.05))
        return {}
    return anim
