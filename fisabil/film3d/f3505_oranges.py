"""FILM 35, scene 5: the night of the oranges.

Lines: 0 Z and at night brave men went to see what had happened | 1 B and I brought him a small bed! | 2 Z they saw glowing stones fly out of the crack... like oranges! | 3 B oranges! thank you, my son! ow! ow! hot! | 4 Z back, Burghi! the ground splits here! | 5 B he has eaten the bed! | 6 Z the men went back to the village, opened an old book, and knew what it was | 7 B and what did they find? | 8 Z they found that it is a volcano! | 9 B that is his kind! I want a beautiful name for him! | 10 Z they named him after the village: Paricutin"""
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
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (6, 6, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_brave)), dict(t0=w(1) - .3, f=live(s_bed)), dict(t0=w(2) - .3, f=live(s_oranges)), dict(t0=w(3) - .3, f=live(s_hot)),
            dict(t0=w(4) - .3, f=live(s_back)), dict(t0=w(5) - .3, f=live(s_eaten)), dict(t0=w(6) - .3, f=live(s_book)), dict(t0=w(7) - .3, f=live(s_what)),
            dict(t0=w(8) - .3, f=live(s_volcano)), dict(t0=w(9) - .3, f=live(s_name)), dict(t0=w(10) - .3, f=live(s_village))]


def nightlights(k=1.):
    K.light("AREA", (-2.4, -1.2, 2.6), 46 * k, (.60, 1, .80), 1., (0, 2.4, .8)).visible_glossy = False


def corn(x0=-4., x1=4., y=5.0, n=22, h=1.7, hole=None):
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1)) + .1 * math.sin(5 * i)
        if not (hole and abs(x - hole[0]) < hole[1]):
            M.maize((x, y + .5 * math.sin(3 * i), 0), h + .2 * math.sin(i), i)


def orange(par=None, r=.055):
    return ball(glow("w_org", (1, .20, .010), 1.5), par, (0, 0, 0), r)


def s_brave(S, T):
    """Night. Four lamps in a row come through the maize, on them hats and wide eyes; every step waits for the one before; far ahead the sky is red; the last one walks backwards."""
    PL = M.field(.7, "nit35", 5, .95)
    K.light("AREA", (0, 11, 3.0), 260, (1, .30, .06), 2.5, (0, 2.4, 1.)).visible_glossy = False
    nightlights(.8)
    F = [M.man((-.10, 2.3, 0), .05), M.farmer((.16, 3.1, 0), 0), M.man((-.12, 3.9, 0), 0, .94), M.boy((.14, 4.7, 0), PI, .80)]
    LM = [M.lamp((0, 0, 0), 1., 9) for _ in range(3)]

    def anim(t, lt, u):
        for e, p in PL:
            e.rotation_euler.x = .03 * math.sin(1.7 * t + 9 * p)
        st = (t * 1.5)
        for i, f in enumerate(F):
            q = st - .22 * i
            s = min(1, (q % 1) * 2.4)
            y = (2.9, 3.7, 4.5, 5.25)[i] - .26 * (int(q) + ease(s))
            f.R.location = (f.R.location.x, y, .07 * math.sin(PI * s))
            f.pose(t, look=(.4 * math.sin(2 * t + i), 0), wide=.9, brow=.8, lean=-.05, tilt=.04 * math.sin(5 * t + i), a=(.34, -.42, .98), b=(-.36, -.20, .95), blink=lt - .9 - .4 * i)
            if i < 3:
                L_, lf = LM[i]
                sc = f.R.scale.x
                L_.location = (f.R.location.x + .34 * sc, y - .44 * sc, .70 * sc + .07 * math.sin(PI * s))
                L_.rotation_euler = (.12 * math.sin(5 * t + i), .1 * math.sin(4 * t + i), 0)
                lf(1, t + i)
        dolly(u, (-.70, -.9, .85), (.40, -1.1, 1.10), (.0, 3, .85), (.02, 3, .90), 22, (-.05, .05))
        return {}
    return anim


def s_bed(S, T):
    """And I brought him a small bed: behind the four men a squeak: Burghi pulls a wooden cradle on a cord through the furrows; it jumps over a stone, the blanket slips, he tucks it in, very proud."""
    M.ground("nit35", .9, furrow=.05)
    nightlights(1.4)
    K.light("AREA", (2.4, 6, 2.4), 170, (1, .36, .08), 1.6, (0, 2.4, .6)).visible_glossy = False
    corn()
    b = M.burghi()
    c = M.cradle(None, 1.15)
    cd = K.tube("crd", [(0, 0, 0), (0, 0, 1)], .010, U.SAFF())

    def anim(t, lt, u):
        k = ease(seg(u, .0, .60))
        x = lerp(-1.25, .30, k)
        h = .10 * math.sin(PI * seg(u, .28, .38))
        cx = x + .0 - .95 + .35 * seg(u, .6, .7)
        c.location, c.rotation_euler = (cx, 1.95, .02 + h), (0, .10 * math.sin(7 * t) * (u < .62) + 1.4 * h, .9)
        q = ease(seg(u, .66, .76))
        bu(T, t, lt, b, x, 2.05, lerp(.45, -.55, q), z=.03, look=(lerp(.3, -.6, q), lerp(.0, -.6, q)), wide=1.0, brow=.5, tilt=.06 * math.sin(5 * t), nod=.10 * q, arms=(lerp(1.4, 1.9, q), 1.2), blink=lt - 1.2)
        A.pts(cd, [(cx + .20, 1.90, .32 + h), (x - .30, 1.86, .52)])
        dolly(u, (.75, -.95, .95), (-.15, -.85, 1.00), (-.45, 2.1, .55), (-.10, 2.1, .60), 22, (.05, -.05))
        return {}
    return anim


def s_oranges(S, T):
    """Glowing stones like oranges: the vent, no higher than a stool, pops: one, two, three round embers rise slowly in bows against the night, hang there like fruit, fall, roll through the furrows, leave dark tracks."""
    M.ground("nit35", .8, furrow=.04)
    nightlights()
    corn(y=6.8, h=1.7)
    cn = M.Cone((0, 4.2, 0), 5, 110, 44, 0, 30, watt=130)
    OR = [orange(None, .055 + .03 * (i % 3)) for i in range(16)]
    r = np.random.default_rng(5).random((16, 4))
    LP = [K.light("POINT", (0, 0, -9), 12, (1, .30, .05), .06) for _ in range(5)]
    F = [M.man((-1.75, 3.0, 0), .6), M.farmer((1.85, 3.1, 0), -.6)]

    def anim(t, lt, u):
        br = max(0, math.sin(4.4 * t)) ** 3
        cn.set(t, .42 + .10 * u, .75 + .1 * u, br, smk=.6, sh=3.0, ss=.34)
        for i, o in enumerate(OR):
            q = ((t * .42 + i / 16) % 1) * 1.7
            a = 2 * PI * r[i, 0]
            d = .7 + .9 * r[i, 1]
            f = min(1, q)
            z = .45 + (2.0 + 1.1 * r[i, 2]) * 4 * f * (1 - f) * .62 - .40 * f if q < 1 else .06
            e = d * f + .9 * max(0, q - 1)
            o.location = (e * math.cos(a), 4.2 + e * math.sin(a) * .9 - .3 * f, max(.055, z))
            if i < 5:
                LP[i].location = o.location + Vector((0, -.12, .12))
                LP[i].data.energy = 12 * (1 - .6 * max(0, q - 1))
        for i, f in enumerate(F):
            s = 1 if i else -1
            f.pose(t, look=(-.3 * s, .5), nod=-.16, wide=1., brow=.9, a=(.40, -.2, 1.0 + .2 * br), b=(-.40, -.2, 1.0 + .2 * br), blink=9)
        dolly(u, (-1.0, -1.1, .60), (.55, -1.3, .95), (.0, 4.0, 1.05), (.0, 4.0, 1.35), 22, (-.06, .05))
        return {}
    return anim


def s_hot(S, T):
    """Oranges! thank you, my son! Burghi holds the straw hat under the sky; one falls in: joy; smoke; he throws it from claw to claw, blows; two more; the hat has a round burning hole, he looks at us through it."""
    M.ground("nit35", .85, furrow=.05)
    nightlights(1.4)
    K.light("AREA", (2.4, 5, 2.4), 200, (1, .36, .08), 1.4, (0, 2.2, .8)).visible_glossy = False
    corn(y=5.4)
    b = M.burghi(hat=False)
    h = K.empty("hhl", (0, 0, 0))
    ring_ = V.lathe("hhl", [(.085, .19), (.155, .165), (.195, .08), (.225, .012), (.36, -.022), (.42, .018), (.424, .006), (.36, -.036), (.215, -.004), (.15, .15), (.085, .175)], M.STRAW(), h, n=80)      # noqa: F841
    em = ring(glow("w_emb", (1, .16, .008), 1.6), h, (0, 0, .183), .088, .010)
    pl = cyl(M.STRAW(), h, (0, 0, .183), .090, .014)
    og = [orange(None, .060) for _ in range(3)]
    lp = K.light("POINT", (0, 0, -9), 16, (1, .30, .05), .06)
    SM = M.smoke(12, 6, (.26, .22, .17))

    def anim(t, lt, u):
        a = seg(u, .05, .20)
        jg = (.26 < u < .72)
        e = ease(seg(u, .76, .88))
        w = math.sin(11 * t)
        for i, o in enumerate(og):
            if not jg:
                o.location = (.05, 1.62, lerp(3.2, .78, a * a)) if i == 0 and u < .27 else (0, 0, -9)
            else:
                q = (t * 1.7 + i / 3) % 1
                o.location = (-.34 + .68 * q if int(t * 1.7 + i / 3) % 2 else .34 - .68 * q, 1.58, .98 + .75 * math.sin(PI * q))
        lp.location = og[0].location + Vector((0, -.15, .1)) if og[0].location.z > -5 else (0, 0, -9)
        pl.location.z = .183 if u < .27 else -30
        em.scale = (1, 1, 1) if u >= .27 else (.001,) * 3
        x, y, z = lerp(.05, .0, e), lerp(1.66, 1.42, e), lerp(.55, 1.12, e)
        h.location = (x, y, z) if (u < .27 or u > .72) else (.62, 1.75, .30)
        h.rotation_euler = (lerp(3.14, 1.5, e), 0, 0) if (u < .27 or u > .72) else (3.0, .3, 0)
        SM(t, (x, y, z), (.27 < u) * .5, .8, .2, .4, .12)
        bu(T, t, lt, b, 0, 2.05, 0, z=.03 + .05 * abs(w) * jg, look=(.25 * w * jg, lerp(.6, -.1, a) + .4 * jg), wide=1.15 + .3 * jg, brow=.6 + .35 * jg, tilt=.08 * w * jg, arms=(1.7 + .5 * w * jg + .5 * e, 1.7 - .5 * w * jg + .5 * e), blink=9)
        dolly(u, (-.55, -.75, 1.15), (.0, -.55, 1.12), (.0, 2.0, .95), (.0, 2.0, 1.08), 22, (-.05, .04))
        return {}
    return anim


def s_back(S, T):
    """Back! the ground splits here: a new black line runs between Burghi's wheel and the men's boots, opens a hand wide, red below; they jump left and right; Ziad pulls Burghi away by the neckerchief."""
    M.ground("nit35", .85)
    nightlights(1.3)
    K.light("AREA", (1.4, 7, 2.4), 200, (1, .36, .08), 1.6, (0, 2.4, .6)).visible_glossy = False
    corn(y=6.)
    C = M.Crack([(.5, 6.5), (.1, 5.0), (.35, 3.8), (.0, 2.8), (.2, 1.9), (-.1, 1.0), (.1, -.2)], .24, 6, es=1.4)
    b = M.burghi()
    z = M.ziad((-1.35, 2.7, 0), .5)
    F = [M.man((.55, 3.1, 0), -.3), M.farmer((1.25, 3.7, 0), -.3)]
    D = W.Dots(160, (.36, .19, .09), .1, "crd")
    r = np.random.default_rng(2).random((160, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .50))
        C.set(k, .25 + .75 * seg(u, .4, .7))
        j = seg(u, .30, .48)
        x = lerp(.10, -.62, ease(seg(u, .32, .52)))
        bu(T, t, lt, b, x, 2.35, .1, z=.03 + .18 * math.sin(PI * seg(u, .32, .52)), look=(.4, -.75), wide=1.45, brow=.95, tilt=-.22 * math.sin(PI * seg(u, .32, .6)), arms=(2.4, 2.4), blink=9)
        zi(T, t, z, (lerp(.55, .48, j), -.40, 1.12, .1, .3), RR, 1, yaw=.50, pitch=.10, lean=-.12 * j, brows=.7, blink=9)
        for i, f in enumerate(F):
            jj = ease(seg(u, .26 + .05 * i, .44 + .05 * i))
            f.R.location = ((.55, 1.25)[i] + .45 * jj, f.R.location.y, .32 * math.sin(PI * jj))
            f.pose(t, look=(-.4, -.6), wide=1., brow=.95, a=(.5, -.2, lerp(.9, 1.45, jj)), b=(-.5, -.2, lerp(.9, 1.45, jj)), blink=9)
        q = (r[:, 0] + 1.2 * t) % 1
        i_ = np.minimum((r[:, 1] * k * (C.n - 1)).astype(int), C.n - 1)
        D.set(np.stack([C.P[i_, 0] + .3 * (r[:, 2] - .5), C.P[i_, 1], .05 + .7 * q * (1 - q) * 2 * r[:, 3]], -1), .016 * r[:, 3] * (k > .05))
        sx, sz = M.shock(t, .016 * (.15 < u < .6))
        dolly(u, (.55 + sx, -.95, 1.35 + sz), (-.25 + sx, -1.05, 1.10 + sz), (.0, 2.8, .55), (-.05, 2.8, .62), 22, (.06, -.05))
        return {}
    return anim


def s_eaten(S, T):
    """He has eaten the bed! the cradle stands on the edge, rocks, once, twice, slides into the red gap; a pop, a small flame, one square of the blanket sails down; Burghi's claws come too late."""
    M.ground("nit35", .85, pits=((-.45, 2.1, .50, 2.2),))
    nightlights(1.4)
    K.light("AREA", (-.45, 2.1, -.5), 60, (1, .26, .03), .5, (-.45, 2.1, 3)).visible_glossy = False
    ball(glow("w_pit", (1, .12, .004), 1.1), None, (-.45, 2.1, -1.5), (.7, .7, .1))
    K.light("AREA", (2.4, 6, 2.4), 150, (1, .36, .08), 1.6, (0, 2.4, .6)).visible_glossy = False
    corn(y=5.4)
    b = M.burghi()
    c = M.cradle(None, 1.)
    fr = M.fire((-.45, 2.1, -.25), 1.5, watt=70, sticks=False)
    bl = box(U.SAFF(), None, (0, 0, -9), (.13, .13, .008))

    def anim(t, lt, u):
        r_ = seg(u, .0, .34)
        g = seg(u, .34, .52)
        c.location = (-.45 + .42 * (1 - ease(g)) + 0, 2.02, .10 - 1.7 * g * g)
        c.rotation_euler = (0, -.35 * math.sin(9 * t) * r_ * (g == 0) - 1.2 * g, .3)
        f = seg(u, .54, .60) * (1 - .6 * seg(u, .7, 1.))
        fr(t, f)
        k = seg(u, .56, 1.)
        bl.location, bl.rotation_euler = (-.45 + .5 * math.sin(4 * k * PI) * k * .5, 1.9, .4 + 1.3 * math.sin(PI * min(1, k * 1.3)) - .5 * k) if k > 0 else (0, 0, -9), (2 * k, 6 * k, 0)
        p = seg(u, .40, .54)
        bu(T, t, lt, b, .75 - .22 * p, 2.35, -.65, z=.03, look=(-.55, lerp(-.45, -.8, p)), wide=1.2 + .3 * p, brow=.95, nod=.15 * p, tilt=-.10 * p, arms=(1.6 + .9 * p, 1.6 + .9 * p), blink=lt - .8)
        dolly(u, (-1.1, -.75, 1.35), (-.35, -.60, 1.25), (.05, 2.2, .45), (.10, 2.2, .55), 22, (-.05, .05))
        return {}
    return anim


def s_book(S, T):
    """The old book: a dark room, one lamp; four heads close together over a thick book; dust comes out of it; a finger goes over the lines; page, page; red light through the window on the wall."""
    M.room(.10, day=False)
    K.light("AREA", (-1.45, 5.0, 1.6), 60, (1, .26, .05), .8, (.6, 2.0, 1.0)).visible_glossy = False
    M.table((0, 2.0, 0), 1.7, .9)
    lm, lf = M.lamp((.52, 1.95, .65), 1.25, 34)
    E = K.empty("bok", (0, 1.88, .665))
    ln, pg = K.pbr("w_lth", (.22, .070, .022), .6, bump=.6, bscale=40, coat=.3), K.pbr("w_pgs", (.80, .64, .38), .9)
    box(ln, E, (0, 0, .008), (.72, .46, .016), bevel=.004)
    for q in (-1, 1):
        box(pg, E, (q * .17, 0, .035), (.33, .43, .045), (0, q * .05, 0), bevel=.012)
        for i in range(9):
            box(O.INK(), E, (q * .17, .15 - .037 * i, .0615 + (.008 if q * 1 else 0)), (.22 - .03 * (i % 3), .008, .001), (0, q * .05, 0), bevel=0)
    PG = []
    for i in range(3):
        h = K.empty("pgh", (0, 0, .062), E)
        box(pg, h, (.165, 0, 0), (.33, .42, .003), bevel=0)
        PG.append(h)
    F = [M.man((-.62, 2.55, .12), .35), M.farmer((0, 2.75, .12), 0), M.man((.66, 2.60, .12), -.35, .96)]
    D = W.Dots(90, (1, .74, .36), .4, "dst")
    r = np.random.default_rng(2).random((90, 4))

    def anim(t, lt, u):
        lf(1, t)
        for i, h in enumerate(PG):
            h.rotation_euler = (0, -PI * ease(seg(u, .12 + .16 * i, .28 + .16 * i)), 0)
        for i, f in enumerate(F):
            f.pose(t, look=(.1 * math.sin(3 * t + i), -.75), nod=.22, tilt=(.10, 0, -.10)[i], wide=.3 + .7 * seg(u, .70, .8), brow=.4 + .5 * seg(u, .70, .8), a=(.24, -.50, .80), b=(-.20 + .10 * math.sin(3 * t) * (i == 1), -.52, .80), blink=lt - .8 - .5 * i)
        q = (r[:, 0] + .22 * t) % 1
        D.set(np.stack([.8 * (r[:, 1] - .5), 1.9 + .4 * (r[:, 2] - .5), .70 + .8 * q], -1), .005 * r[:, 3] * np.sin(PI * q))
        dolly(u, (-.75, -.10, 1.65), (.25, .10, 1.45), (.0, 2.1, .82), (.0, 2.1, .88), 23, (-.05, .05))
        return {}
    return anim


def s_what(S, T):
    """And what did they find? seen from the page itself: the book is a frame; over its edge Burghi pushes in between the hats, too near, one eye fills half the picture, reads with the claw, upside down."""
    M.room(.12, day=False)
    K.light("AREA", (-.5, .9, .9), 24, (1, .62, .24), .5, (0, 2.0, 1.1)).visible_glossy = False
    F = [M.man((-.72, 2.55, .12), .35), M.man((.76, 2.60, .12), -.35, .96)]
    b = M.burghi()
    pg = K.pbr("w_pgs", (.80, .64, .38), .9)
    for q in (-1, 1):
        box(pg, None, (q * .32, .95, .60), (.60, .75, .03), (-.10, q * .06, 0), bevel=.01)
    for i in range(7):
        for q in (-1, 1):
            box(O.INK(), None, (q * .32, .70 + .08 * i, .625 + (-.1) * -(.0) + .008 * (3 - i) * -1), (.40 - .05 * (i % 3), .016, .001), (-.10, q * .06, 0), bevel=0)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30))
        for i, f in enumerate(F):
            s = 1 if i else -1
            f.R.location.x = s * (.70 + .22 * k)
            f.pose(t, look=(-.5 * s, -.1), yaw=-.4 * s, wide=.6, brow=.5, a=(.24, -.50, .80), b=(-.24, -.50, .80), blink=lt - .6 - .5 * i)
        bu(T, t, lt, b, 0, lerp(2.9, 1.95, k), 0, z=.12, look=(.35 * math.sin(4 * t), -.75), wide=1.35, brow=.7, nod=.25, tilt=.45 * ease(seg(u, .45, .7)), arms=(1.9, 1.9), blink=lt - 1.)
        cam((.05 + .1 * u, .25, .95), (0, 2.0, 1.02), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_volcano(S, T):
    """A volcano! the book opens by itself: out of the two pages a paper mountain unfolds, folds of ochre and rust, a paper flame, paper smoke on a wire; behind it, through the window, the real one answers: boom."""
    M.room(.10, day=False)
    M.table((0, 2.0, 0), 1.9, 1.0)
    lm, lf = M.lamp((.72, 1.80, .65), 1.1, 26)
    pg = K.pbr("w_pgs", (.80, .64, .38), .9)
    ln = K.pbr("w_lth", (.22, .070, .022), .6, bump=.6, bscale=40, coat=.3)
    box(ln, None, (0, 1.95, .665), (1.10, .66, .016))
    for q in (-1, 1):
        box(pg, None, (q * .265, 1.95, .690), (.52, .62, .035), bevel=.01)
    FC = []
    n = 8
    for i in range(n):
        m = K.pbr("w_pp%d" % (i % 3), ((.42, .13, .035), (.56, .24, .055), (.30, .085, .028))[i % 3], .9, bump=.2, bscale=90)
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        o = K.mesh("fac", [(.36 * math.cos(a0), .25 * math.sin(a0), 0), (.36 * math.cos(a1), .25 * math.sin(a1), 0), (.09 * math.cos(a1), .07 * math.sin(a1), .52), (.09 * math.cos(a0), .07 * math.sin(a0), .52)], [(0, 1, 2, 3)], m, None, smooth=False)
        o.location = (0, 1.95, .71)
        FC.append(o)
    FL = K.empty("pfl", (0, 1.95, 1.18))
    for i in range(5):
        a = -.7 + .35 * i
        o = K.mesh("pfl", [(-.035, 0, 0), (.035, 0, 0), (.045, 0, .12), (0, 0, .26), (-.045, 0, .12)], [(0, 1, 2, 3, 4)], glow("w_pf%d" % (i % 2), ((1, .30, .02), (1, .13, .006))[i % 2], .7), FL, smooth=False)
        o.rotation_euler, o.location = (0, a, 0), (.02 * (i - 2), .01 * i, 0)
    SK = []
    for i in range(4):
        o = V.lathe("psm", [(0, -.02), (.10 + .03 * i, -.01), (.12 + .03 * i, 0), (.10 + .03 * i, .01), (0, .02)], K.pbr("w_ppg", (.36, .33, .25), .9), None, n=10)
        SK.append(o)
    rl = K.light("AREA", (-1.45, 4.6, 1.6), 0, (1, .26, .05), .8, (.3, 2.0, 1.0))
    rl.visible_glossy = False
    F = [M.man((-1.05, 2.75, .12), .5), M.farmer((1.02, 2.80, .12), -.4)]

    def anim(t, lt, u):
        lf(1, t)
        k = ease(seg(u, .10, .38)) * (1 + .12 * math.sin(14 * u) * (1 - u))
        for o in FC:
            o.scale = (1, 1, max(.01, k))
        FL.scale = (max(.001, seg(u, .36, .5)),) * 3
        FL.rotation_euler = (0, .10 * math.sin(6 * t), 0)
        for i, o in enumerate(SK):
            q = ease(seg(u, .42 + .06 * i, .62 + .06 * i))
            o.location = (.05 * math.sin(2 * t + i) + .04 * i, 1.95, 1.18 + (.30 + .16 * i) * q)
            o.scale = (q + .001,) * 3
        bm = math.exp(-4 * max(0, u - .66)) * (u > .66)
        rl.data.energy = 60 + 900 * bm
        sx, sz = M.shock(t, .014 * bm)
        for i, f in enumerate(F):
            s = 1 if i else -1
            f.pose(t, look=(-.4 * s, lerp(-.3, .1, k)), wide=.5 + .5 * k, brow=.8, nod=.06, a=(.34, -.40, .9 + .3 * k), b=(-.34, -.40, .9 + .3 * k), blink=lt - .7 - .4 * i)
        dolly(u, (.75 + sx, -.25, 1.25 + sz), (-.10 + sx, -.35, 1.15 + sz), (.0, 2.0, .92), (.0, 2.0, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_name(S, T):
    """That is his kind! I want a beautiful name: Burghi on the roof at night with a tall pile of name cards, throws one after the other over the shoulder; they sail past the moon like white birds... cream birds."""
    P.air("nit35", 1.)
    O.stars(380, big=1.5)(0)
    nightlights(1.4)
    K.light("AREA", (2.6, 6, 1.0), 170, (1, .36, .08), 1.6, (0, 2.6, 1.0)).visible_glossy = False
    tl = K.pbr("w_tl", (.42, .115, .030), .85, bump=.3, bscale=20, col2=(.27, .070, .022), cscale=5)
    for i in range(26):
        x = -2.7 + .21 * i
        K.tube("tls", [(x, 1.0, -.55), (x, 2.4, .10), (x, 3.8, -.55)], .085, tl)
    mo = ball(glow("w_mo3", (.95, .84, .50), .8), None, (2.6, 14, 4.3), 1.0)       # noqa: F841
    b = M.burghi()
    r = np.random.default_rng(4).random((14, 4))
    CD = [box(M.CREAM(), None, (0, 0, -9), (.24, .003, .15), bevel=.001) for _ in range(14)]
    PLc = [box(M.CREAM(), None, (-.52, 1.95, .16 + .012 * i), (.24, .15, .004), (0, 0, .2 * math.sin(5 * i)), bevel=.001) for i in range(16)]

    def anim(t, lt, u):
        n = u * 13
        for i, o in enumerate(CD):
            q = (n - i) / 5
            if 0 < q < 1:
                o.location = (.15 + 1.9 * q * (.5 + r[i, 0]), 2.0 + 2.2 * q, 1.2 + 1.8 * q - 1.0 * q * q + .15 * math.sin(9 * q + i))
                o.rotation_euler = (5 * q + i, 4 * q, 3 * q)
            else:
                o.location = (0, 0, -9)
        for i, o in enumerate(PLc):
            o.location.z = .16 + .012 * i if i < 16 - n else -9
        s = math.sin(2 * PI * n)
        bu(T, t, lt, b, 0, 2.2, -.10, z=.17, look=(-.35 + .2 * s, -.15), wide=.95, brow=-.35 + .3 * s, tilt=.06 * s, arms=(1.5 + .3 * s, 2.0 + .8 * max(0, s)), blink=lt - 1.)
        dolly(u, (-.75, -.85, 1.05), (-.15, -1.05, .85), (.05, 2.3, .95), (.25, 2.6, 1.15), 22, (-.05, .05))
        return {}
    return anim


def s_village(S, T):
    """After the village: Paricutin: the camera goes up over roofs, tower, lit windows, to the field behind, where the small red mountain stands in the maize and lets go of a ring of sparks, as if it had heard its name."""
    M.ground("nit35", 1.)
    nightlights(1.6)
    q_ = random.Random(3)
    for i, (x, y) in enumerate(((-2.4, 4.2), (.1, 4.8), (2.5, 4.4), (-3.6, 6.8), (-1.2, 7.0), (1.5, 7.2), (3.9, 7.0))):
        M.house((x, y, 0), .85, q_.uniform(-.25, .25), i % 4, .5 + .5 * q_.random())
    M.tower((-.2, 8.6, 0), .72, .1)
    sg = OK.sign("s35_name.png", 1.5, .50, None, (0, 2.6, .95), O.WOOD(1))              # noqa: F841
    for x in (-.55, .55):
        cyl(O.WOOD(0), None, (x, 2.64, .42), .032, .85)
    cn = M.Cone((.9, 15.5, .2), 4, 130, 50, 300, 50, watt=700)
    b = M.burghi()

    def anim(t, lt, u):
        pf = math.exp(-3 * max(0, u - .72)) * (u > .72)
        cn.set(t, 2.0, 2.5, .45 + .4 * math.sin(3 * t) + pf, smk=1.1, sh=4.4, ss=.75, sw=1., bs=1.2 + .8 * pf)
        w = math.sin(7 * t) * pf
        bu(T, t, lt, b, 1.12, 2.5, -.45, z=.03, look=(-.45, -.1 + .4 * pf), wide=1.05, brow=.6, tilt=.08, arms=(1.2, 2.2 + .6 * w), blink=lt - 1.3)
        k = ease(seg(u, .12, 1.))
        dolly(k, (-.55, -.45, .95), (.10, -2.4, 3.3), (.10, 2.6, .90), (.35, 8, 1.10), 23, (-.05, .05))
        return {}
    return anim
