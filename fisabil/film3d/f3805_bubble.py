"""FILM 38, scene 5: the second blow.

Lines: 0 B strange! he punched once, and I heard two blows | 1 Z your ear is fine! in every punch there are two blows | 2 B and who struck the second? has he a helper? | 3 Z his helper is a bubble! the water turns to steam, so fast is it | 4 B water boiling at the bottom of the sea?! | 5 Z the bubble is born... then it falls in on itself | 6 B I saw a light! a little flash! | 7 Z yes: heat, sound and light in one moment | 8 B and if he misses? | 9 Z the wave alone may knock him out, without a touch!"""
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Duke University"), (7, 7, "Duke University"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_two)), dict(t0=w(1) - .3, f=live(s_ear)), dict(t0=w(2) - .3, f=live(s_helper)), dict(t0=w(3) - .3, f=live(s_steam)),
            dict(t0=w(4) - .3, f=live(s_boil)), dict(t0=w(5) - .3, f=live(s_born)), dict(t0=w(6) - .3, f=live(s_light)), dict(t0=w(7) - .3, f=live(s_three)),
            dict(t0=w(8) - .3, f=live(s_miss)), dict(t0=w(9) - .3, f=live(s_wave))]


def sea5(seed=1, look="nit38", k=1.3, n=30, reef=True):
    bb = water(look, k, seed=seed)
    R.floor(seed=seed)
    if reef:
        R.reef(n, ((-7, 7), (5.0, 9), 0), seed, (.9, 1.9))
    key(.75, (0, 2.5, .8))
    return bb


def s_two(S, T):
    """Strange: a gong of brass; the champion strikes once; the gong rings twice: two hoops of sound go through the water, one after the other; Burghi counts with two claws."""
    bb = sea5(1, "lag38", 1.)
    for x in (.15, 1.55):
        cyl(O.WOOD(1), None, (x, 2.9, .70), .045, 1.4)
    box(O.WOOD(1), None, (.85, 2.9, 1.40), (1.65, .09, .09), bevel=.02)
    gg = K.empty("gng", (.85, 2.9, 1.38))
    V.lathe("gng", [(0, .05), (.16, .045), (.18, .01), (.46, .0), (.52, -.02), (.53, -.08), (.50, -.08), (0, -.02)], R.GOLD(), gg, n=90).rotation_euler = (PI / 2, 0, 0)
    gg.children[0].location = (0, 0, -.62)
    c = Champ("champ", .95)
    b = R.burghi()
    r1, r2 = R.rings(3), R.rings(3)
    fsh = R.flash()

    def anim(t, lt, u):
        bb(t)
        h, h2 = .16, .34
        p = math.exp(-9 * (u - h)) if u > h else ease(seg(u, h - .03, h))
        c.pose(t, (.78, 2.02, 0), PI - .1, rear=.6, curl=.1, wide=.7, fists=jab(p, 1, .42), look=(0, .1))
        gg.rotation_euler.x = -.16 * sum(math.exp(-4 * (u - q)) * math.sin(26 * (u - q)) for q in (h, h2) if u > q)
        r1((.85, 2.80, .76), seg(u, h, h + .5), 1.5)
        r2((.85, 2.78, .76), seg(u, h2, h2 + .5), 1.5)
        fsh((.80, 2.72, .72), seg(u, h, h + .08), .5)
        bu(T, t, lt, b, -.72, 2.35, -.20, z=.02, look=(.6, 0), wide=1.1 + .3 * (u > h2), brow=.8, tilt=.16 * math.sin(2 * t), arms=(1.3, 1.4 + .6 * seg(u, .6, .7)), blink=lt - 1.6)
        dolly(u, (.05, -.55, 1.15), (-.20, -.75, 1.05), (.10, 2.6, .88), (.05, 2.6, .90), 22, (-.05, .05))
        return {}
    return anim


def s_ear(S, T):
    """Your ear is fine: Ziad looks with a small lamp into Burghi's ear; through the other side the light comes out."""
    bb = sea5(2, "lag38", 1.)
    b, z = R.burghi(), R.ziad((-.62, 2.55, 0), .75)
    j = R.jelly((0, 0, 0), .15, 14, seed=2, n=6)
    bm = R.beam((1.9, 2.25, 1.24), (.78, 2.25, 1.24), .24, (1, .80, .40), .10)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .05, .25))
        bu(T, t, lt, b, .35, 2.25, 0, z=.02, look=(-.8, .1), wide=.8, brow=.4, tilt=.05 * math.sin(3 * t), arms=(.6, .6), blink=lt - 1.)
        zi(T, t, z, (.40, -.36, 1.27, .4, .1), (-.38, -.22, 1.05, .9, 0), k, yaw=.20, pitch=.05, lean=.05, brows=.7, blink=lt - 1.9)
        j(t, (lerp(-.4, -.12, k), 2.20, 1.27))
        bm.hide_render = u < .28
        dolly(u, (.25, .05, 1.30), (-.05, -.05, 1.25), (.05, 2.4, 1.12), (.08, 2.4, 1.14), 24, (.04, -.04))
        return {}
    return anim


def s_helper(S, T):
    """Has he a helper? Burghi looks under the champion, behind him, under a stone: a small crab with two gloves on: he holds up his claws: not me!"""
    bb = sea5(3, "lag38", 1.)
    c = Champ("champ", 1.05)
    b = R.burghi()
    rk = R.rock((1.05, 2.25, .12), (.34, .30, .24), 3)
    cb, mv = AQ.crab(None, (.86, .30, .035), 1.25)
    cb.location = (1.05, 2.05, 0)
    gl = [ball(mat("p_glv", (.60, .035, .010), .32, coat=.9), cb, (q * .23, -.20, .26), (.055,) * 3) for q in (-1, 1)]

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .50, .66))
        rk.location = (1.05 + .10 * k, 2.35, .12 + .62 * k)
        rk.rotation_euler = (0, .4 * k, 0)
        mv(t, 1.2 * k, 1)
        for i, o in enumerate(gl):
            o.location.z = .26 + .10 * k * abs(math.sin(8 * t))
        cb.location.y = lerp(2.28, 1.95, k)
        c.pose(t, (-.25, 2.75, 0), -.2, rear=.6, curl=.1, wide=.9, eyes=((-.5, 0), (.9, -.2)), fists=((-.20, -.13, -.10), (.20, -.13, -.10)), blink=lt - 1.4)
        bu(T, t, lt, b, lerp(-1.15, .52, ease(seg(u, .05, .45))), 2.35, lerp(-.8, -.45, k), z=.02 + .02 * abs(math.sin(8 * t)) * (u < .45), look=(.7, -.6), wide=1.2, brow=.8, nod=.25 * k, tilt=.10 * math.sin(3 * t), arms=(.8, 1.3 + 1.0 * k), blink=lt - 2.)
        dolly(u, (-.45, -.45, .95), (.45, -.35, .80), (-.10, 2.6, .75), (.42, 2.4, .65), 23, (.05, -.06))
        return {}
    return anim


def s_steam(S, T):
    """A bubble: the fist in slow motion; behind it the water tears: a pearl swells to a ball of silver as big as the champion himself; Ziad beside it, reflected in it."""
    bb = sea5(4, "blk38", 2.2, 20)
    c = Champ("champ", 1.45)
    wl = R.rock((1.62, 2.4, .55), (.42, .62, .95), 7, (.34, .24, .11), (.26, .14, .045), rough=.12)
    B = R.Bubble()
    z = R.ziad((-.05, 3.35, 0), .1)
    assert wl

    def anim(t, lt, u):
        bb(t * .3)
        k = ease(seg(u, .05, .38))
        c.pose(t * .3, (-.88, 2.20, .02), PI / 2, rear=.52, curl=.1, wide=.7, look=(0, .1), brow=.8, fists=jab(k - .25 * seg(u, .55, .9), 1, .44))
        r = .42 * ease(seg(u, .34, .85))
        B.set((.88, 2.12, .80), r, .10 * seg(u, .85, 1), t, .02)
        zi(T, t, z, (.46, -.30, 1.32, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .15, .35)), yaw=.20, brows=.8, blink=lt - 2.)
        dolly(u, (.15, -.65, .90), (.45, -.35, 1.0), (.0, 2.5, .85), (.35, 2.5, .90), 22, (-.05, .05))
        return {}
    return anim


def s_boil(S, T):
    """Water boiling at the bottom of the sea? Burghi with a tea pot and a thermometer beside the bubble; he holds a tea bag in; the thermometer whistles."""
    bb = sea5(5, "nit38", 1.5)
    B = R.Bubble()
    b = R.burghi()
    pt = K.empty("pot", (0, 0, 0))
    V.lathe("pot", [(0, 0), (.11, .01), (.16, .08), (.15, .17), (.09, .22), (.03, .235), (.03, .26), (0, .265)], mat("p_pot", (.70, .17, .025), .25, coat=1.), pt, n=50)
    K.tube("pot", [(.13, 0, .08), (.22, 0, .13), (.25, 0, .22)], .024, mat("p_pot", (.70, .17, .025), .25, coat=1.), pt, [1.3, 1, .8])
    K.tube("pot", [(-.12, 0, .17), (-.24, 0, .16), (-.22, 0, .06), (-.14, 0, .05)], .014, R.GOLD(), pt)

    def anim(t, lt, u):
        bb(t)
        B.set((.72, 2.15, .82), .40 + .03 * math.sin(5 * t), .05, t, .03)
        bu(T, t, lt, b, -.45 - .10 * math.sin(2 * t), 2.35, -.45, z=.02, look=(.8, -.1), wide=1.4, brow=.8, tilt=.08 * math.sin(4 * t), arms=(1.0, 1.7), blink=lt - 1.3)
        pt.location, pt.rotation_euler = (.02, 1.95, .92 + .02 * math.sin(4 * t)), (0, .35 + .25 * seg(u, .4, .6), 0)
        dolly(u, (.55, -.35, 1.05), (.10, -.15, 1.0), (.08, 2.3, .95), (.10, 2.3, .95), 24, (.05, -.05))
        return {}
    return anim


def s_born(S, T):
    """It is born, then falls in on itself: we float before it, it is as big as the moon; it stops, dents, a needle of water shoots through; it shrinks to a point; the point becomes white hot gold."""
    bb = water("blk38", 1.6, seed=6, bub=0, rays=False)
    B = R.Bubble(6, 420)
    key(.5, (0, 3, 1))
    r = R.rings(6)
    z = R.ziad((-1.35, 2.75, .10), .7)
    D = R.W.Dots(150, (.98, .84, .50), .6, "tr")
    N = np.random.default_rng(4).normal(size=(150, 3))
    N /= np.linalg.norm(N, axis=1)[:, None]
    K.light("AREA", (2.4, 1.0, 2.6), 90, (.80, 1, .55), 1.4, (.45, 3.2, 1.05))

    def anim(t, lt, u):
        bb(t)
        g = ease(seg(u, .02, .42))
        s = seg(u, .54, .74)
        rr = .92 * g * (1 - s ** 3)
        core = .16 * math.exp(-6 * (u - .74)) if u > .74 else 0
        B.set((.45, 3.2, 1.05), rr if u < .745 else .0005, 1.0 * seg(u, .54, .70), t * .6, core if core > .004 else 0)
        r((.45, 3.2, 1.05), seg(u, .74, 1.1), 2.6, .05)
        a = seg(u, .74, 1.0)
        D.set(np.array([.45, 3.2, 1.05]) + N * (1.5 * a ** .6 + .02) * (.6 + .4 * np.abs(N[:, :1])), .016 * (1 - a) * (a > 0))
        zi(T, t, z, (.56, -.24, 1.30, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.45, brows=.8, blink=lt - 2.)
        dolly(u, (-.25, -.95, 1.1), (.20, -.65, 1.05), (.05, 3.0, 1.0), (.18, 3.0, 1.02), 22, (-.05, .06))
        return {}
    return anim


def s_light(S, T):
    """I saw a light: in Burghi's two big dark visor eyes the flash is mirrored; for a blink the whole black reef stands there in gold."""
    bb = sea5(7, "blk38", 1.6, 40)
    b = R.burghi()
    L = K.light("POINT", (.35, .75, 1.35), 1, (1, .80, .42), .10)
    s = ball(mat("p_sun", (1, .80, .40), .4, emit=(1, .74, .32), es=1.35), None, (.55, 1.25, 1.42), (.02,) * 3)

    def anim(t, lt, u):
        bb(t)
        f = sum(math.exp(-7 * (lt - q)) for q in (.35, 1.5) if lt > q)
        L.data.energy = 1 + 150 * min(1, f)
        s.scale = (.004 + .045 * min(1, f),) * 3
        bu(T, t, lt, b, -.12, 2.15, -.08, z=.02, look=(.5, .1), wide=1.3 + .3 * min(1, f), brow=1., tilt=.08 * math.sin(4 * t), arms=(.8, 1.9 + .2 * math.sin(6 * t)), blink=9)
        dolly(u, (-.40, .05, 1.10), (.05, .20, 1.15), (.02, 2.2, 1.05), (.0, 2.2, 1.08), 23, (-.05, .05))
        return {}
    return anim


def s_three(S, T):
    """Heat, sound and light: Ziad opens his hand over the tiny sun: a pan with an egg on the left, a bell in the middle, a lamp on the right: all three wake at once."""
    bb = sea5(8, "nit38", 1.4)
    z = R.ziad((0, 2.95, 0), 0)
    for i in range(3):
        cyl(R.TERRA() if hasattr(R, "TERRA") else O.WOOD(0), None, (-.95 + .95 * i, 2.2, .26), .22, .52, bevel=.03)
    cyl(IRON(), None, (-.95, 2.2, .545), .19, .035, bevel=.01)
    K.tube("pnh", [(-1.10, 2.10, .55), (-1.36, 1.95, .58)], .018, O.WOOD(1), None)
    ball(mat("p_egg", (.94, .88, .70), .4, coat=.6), None, (-.95, 2.2, .568), (.13, .11, .012))
    ball(mat("p_yok", (.95, .50, .03), .3, coat=1.), None, (-.93, 2.19, .580), (.045, .045, .028))
    bl = K.empty("bel", (0, 2.2, .98))
    V.lathe("bel", [(0, .0), (.05, -.01), (.08, -.10), (.11, -.24), (.17, -.30), (.16, -.31), (.09, -.24), (.05, -.08), (0, -.06)], R.GOLD(), bl, n=60)
    ring(R.GOLD(), bl, (0, 0, .03), .035, .010, (PI / 2, 0, 0))
    lm = glow("p_lm3", (1, .72, .28), .1)
    ball(lm, None, (.95, 2.2, .72), (.13, .13, .15))
    cyl(R.GOLD(), None, (.95, 2.2, .56), .07, .08)
    L = K.light("POINT", (.95, 2.05, .75), 1, (1, .74, .36), .12)
    r = R.rings(4)
    ST = R.W.Dots(40, (.95, .90, .70), .3, "stm")
    q = np.random.default_rng(3)
    P_ = q.uniform(-1, 1, (40, 3))
    s = ball(mat("p_sun", (1, .80, .40), .4, emit=(1, .74, .32), es=1.35), None, (0, 0, -9), (.05,) * 3)

    def anim(t, lt, u):
        bb(t)
        h = .30
        g = max(0, u - h)
        k = min(1, g * 20)
        s.location, s.scale = (0, 2.35, 1.42), (.03 + .05 * math.exp(-8 * g) * k,) * 3
        bl.rotation_euler = (0, .5 * k * math.exp(-2.5 * g) * math.sin(30 * g), 0)
        r((0, 2.12, .82), seg(u, h, h + .75), .95)
        OK.ES(lm, .1 + 1.25 * k)
        L.data.energy = .5 + 26 * k
        a = (P_[:, 2] * .5 + .5 + .5 * t) % 1
        ST.set(np.stack([-.95 + .10 * P_[:, 0] * (1 + a), 2.2 + .08 * P_[:, 1], .60 + .55 * a], -1), .016 * (1 - a) * k)
        v = .05 * math.sin(2 * t)
        zi(T, t, z, (.20, -.44, 1.28 + v, 1.0, .1), (-.20, -.44, 1.28 + v, 1.0, .1), ease(seg(u, .03, .25)), yaw=.25 * math.sin(1.4 * t), pitch=.08, brows=.8, blink=lt - 2.)
        dolly(u, (-.55, -.55, 1.15), (.35, -.65, 1.10), (0, 2.5, .95), (0, 2.5, .95), 23, (.04, -.05))
        return {}
    return anim


def s_miss(S, T):
    """And if he misses? Burghi with gloves and helmet dances before the champion: jabs into nothing: he ducks left, ducks right, sticks out... his bow tie."""
    bb = sea5(9, "lag38", 1.)
    c = Champ("champ", 1.05)
    b = R.burghi(gloves=True, hat=True)

    def anim(t, lt, u):
        bb(t)
        d = math.sin(4 * t)
        bu(T, t, lt, b, .52 + .22 * d, 2.40, .55, z=.02 + .06 * abs(math.cos(4 * t)), look=(-.6, 0), wide=1.0, brow=.9, tilt=.22 * d, arms=(1.5 + .5 * math.sin(8 * t), 1.5 - .5 * math.sin(8 * t)), blink=lt - .8)
        p = seg(u, .55, .58) * (1 - seg(u, .58, .72))
        c.pose(t, (-.75, 2.45, 0), PI / 2 - .35, rear=.6, curl=.1, wide=.5, brow=.8, look=(.2 * d, .3), fists=jab(p, 1, .34), blink=lt - 1.1)
        dolly(u, (-.15, -.55, 1.0), (.20, -.40, .95), (0, 2.4, .85), (.05, 2.4, .85), 24, (-.06, .06))
        return {}
    return anim


def s_wave(S, T):
    """The wave alone: he misses by a hand; a bubble flashes in the water; hoops go out; Burghi, untouched, turns three times round himself and falls flat like a plank."""
    bb = sea5(10, "lag38", 1.)
    c = Champ("champ", 1.05)
    b = R.burghi(gloves=True, hat=True)
    B = R.Bubble(5, 90)
    r = R.rings(5)
    pf = R.puff(50)
    z = R.ziad((-1.55, 3.0, 0), .6)

    def anim(t, lt, u):
        bb(t)
        h = .24
        p = math.exp(-8 * (u - h)) if u > h else ease(seg(u, h - .03, h))
        c.pose(t, (-.78, 2.35, 0), PI / 2, rear=.55, curl=.1, wide=.7, brow=.8, look=(0, .3), fists=jab(p, 1, .42))
        s = seg(u, h, h + .09)
        B.set((.02, 2.28, .62), .20 * math.sin(PI * s), .5 * s, t, .06 * math.exp(-10 * (u - h - .09)) if u > h + .09 else 0)
        r((.05, 2.25, .62), seg(u, h + .08, h + .70), 1.6)
        k = seg(u, h + .12, .62)
        f = ease(seg(u, .62, .76))
        bu(T, t, lt, b, .72 + .25 * k, 2.45, .5 + 6 * PI * ease(k) * (1 if k < 1 else 1), z=.02, look=(.8 * math.sin(9 * t), .8 * math.cos(9 * t)), wide=1.5, brow=-.8, tilt=.25 * math.sin(5 * t) * (1 - f), arms=(.6 + 1. * k * (1 - f), .6 + 1. * k * (1 - f)), blink=9)
        b.rotation_euler = (0, 1.42 * f, .5 + 6 * PI * ease(k))
        b.location.z = .02 + .20 * f
        pf((1.5, 2.4, .02), seg(u, .74, .99), .9)
        zi(T, t, z, (.56, -.26, 1.12, .6, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.45, brows=.8, blink=lt - 1.9)
        dolly(u, (-.25, -.75, 1.05), (.35, -.95, .95), (-.10, 2.6, .85), (.35, 2.6, .70), 22, (.05, -.06))
        return {}
    return anim
