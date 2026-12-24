"""FILM 38, scene 9: the knights of the tail.

Lines: 0 B perhaps he does not like blood | 1 Z no blood here! watch how they duel | 2 B why does this one sleep on his back?! | 3 Z he lifts his tail before him, like a knight's shield | 4 B then they take turns? how kind they are! | 5 Z scientists watched thirty-four duels | 6 B and he with the strongest punch won, of course | 7 Z no! he who struck more often won, he who did not tire | 8 B Pepper never tires! so where is the problem?! | 9 Z I don't know yet. come, let's look through the keyhole"""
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
SOURCES = [(3, 3, "Green and Patek 2015"), (5, 5, "Green and Patek 2015"), (7, 7, "Green and Patek 2015")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_blood)), dict(t0=w(1) - .3, f=live(s_field)), dict(t0=w(2) - .3, f=live(s_back)), dict(t0=w(3) - .3, f=live(s_shield)),
            dict(t0=w(4) - .3, f=live(s_polite)), dict(t0=w(5) - .3, f=live(s_watched)), dict(t0=w(6) - .3, f=live(s_strong)), dict(t0=w(7) - .3, f=live(s_tired)),
            dict(t0=w(8) - .3, f=live(s_problem)), dict(t0=w(9) - .3, f=live(s_keyhole))]


def tent(x, y, s=1., c=0):
    """A knight's tent, two stripes, a ball of gold."""
    m = [mat("p_tn%d%d" % (c, i), ((((.80, .26, .025), (.90, .72, .36)), ((.09, .28, .10), (.90, .60, .10)))[c][i]), .85, bump=.2, bscale=40) for i in (0, 1)]
    n = 16
    for i in range(n):
        a, b = 2 * PI * i / n, 2 * PI * (i + 1) / n
        p = [(math.cos(q) * r, math.sin(q) * r, z) for r, z in ((.62, 0), (.60, .85), (.72, .86), (0.02, 1.62)) for q in (a, b)]
        o = K.mesh("tnt", p, [(0, 1, 3, 2), (4, 5, 7, 6)], m[i % 2], None, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .012
        o.location, o.scale = (x, y, 0), (s,) * 3
    ball(R.GOLD(), None, (x, y, 1.66 * s), (.06 * s,) * 3)


def field(seed=1, look="day38", k=1., crowd=True, tents=True):
    """The tournament ground: tents, pennants on lances, a low rope, fish on a wooden stand."""
    bb = water(look, k, seed=seed)
    R.floor(seed=seed, col=(.42, .36, .165))
    R.reef(30, ((-8, 8), (7, 11), 0), seed, (1.1, 2.2))
    if tents:
        tent(-2.75, 5.3, 1.15, 0)
        tent(2.85, 5.4, 1.15, 1)
    fl = []
    for i in range(7):
        x = -1.65 + .55 * i
        cyl(O.WOOD(1), None, (x, 5.0, .85), .018, 1.7)
        o = K.mesh("pnn", np.zeros((14, 3)), [(2 * a, 2 * a + 1, 2 * a + 3, 2 * a + 2) for a in range(6)], mat("p_tn%d0" % (i % 2), ((.80, .26, .025), (.09, .28, .10))[i % 2], .85), None)
        o.modifiers.new("t", "SOLIDIFY").thickness = .008
        fl.append((o, x))
    cr = R.crowd(lambda i, r: ((-2.0 + .50 * (i % 9), 5.6 + .5 * (i // 9), .35 + .30 * (i // 9)), .0), 18, (.40, .50), seed) if crowd else None
    key(.95, (0, 2.6, .7))

    def f(t, joy=.2):
        bb(t)
        for o, x in fl:
            A.put(o, [(x + .055 * a, 5.0 + .03 * math.sin(4 * t - a + x) * a / 3, 1.66 - (.17 * (1 - a / 6.6)) * (1 if j else -.0) - .05 * a / 6 * (0 if j else 1)) for a in range(7) for j in (0, 1)])
        if cr:
            cr(t, joy)
    return f


def lying(c, t, x, y, d, hit=0., wide=.8, blink=9.):
    """On the back, the tail over the belly towards the rival; d = +1 looks to the right."""
    c.pose(t, (x - .05 * hit * d, y, .02), PI / 2 * d, rear=.10, curl=-.92 - .05 * hit, back=1., wide=wide, look=(0, .3), fists=((-.12, -.10, .0), (.12, -.10, .0)), blink=blink)


def s_blood(S, T):
    """Perhaps he does not like blood: Burghi alone on the tournament field in a cooking pot for a helmet, a wooden spoon as a sword, looks for blood with a lens; behind him tents, pennants."""
    f = field(1)
    b = R.burghi()
    H_ = bpy.data.objects["b_head"]
    V.lathe("pth", [(.345, .30), (.36, .30), (.345, .42), (.30, .56), (.18, .62), (0, .63)], IRON(), H_, n=60)
    K.tube("pth", [(.33, 0, .40), (.50, 0, .43), (.70, .02, .42)], .024, O.WOOD(1), H_)
    sp = K.empty("spo", (0, 0, 0))
    K.tube("spo", [(0, 0, -.10), (0, 0, .42)], .016, O.WOOD(0), sp)
    ball(O.WOOD(0), sp, (0, 0, .48), (.055, .025, .075))

    def anim(t, lt, u):
        f(t)
        x = lerp(-.95, .05, ease(seg(u, .0, .6)))
        bu(T, t, lt, b, x, 2.45, -.12, z=.02 + .03 * abs(math.sin(7 * t)), look=(.6 * math.sin(3 * t), -.4), wide=1.1, brow=-.5, tilt=.08 * math.sin(3.5 * t), arms=(.9, 1.6), blink=lt - 1.4)
        sp.location, sp.rotation_euler = (x + .46, 2.12, .98), (.1, .25 + .15 * math.sin(5 * t), 0)
        dolly(u, (.55, -.95, .95), (-.05, -.85, 1.10), (.0, 3.0, .90), (.0, 3.0, .98), 22, (-.05, .05))
        return {}
    return anim


def s_field(S, T):
    """No blood here: horns; two of them come out of two tents, bow; Ziad as the judge drops a sea leaf."""
    f = field(2)
    a, b_ = Champ("champ", .95), Champ("wife", .95)
    z = R.ziad((0, 3.75, 0), 0)
    lf = K.mesh("lf", [(-.10, 0, 0), (0, 0, .16), (.10, 0, 0), (0, 0, -.20)], [(0, 1, 2, 3)], mat("p_lef", (.16, .42, .06), .6), None)
    lf.modifiers.new("t", "SOLIDIFY").thickness = .008

    def anim(t, lt, u):
        f(t, .5)
        k = ease(seg(u, .0, .42))
        bw = math.sin(PI * seg(u, .48, .72))
        for c, d in ((a, 1), (b_, -1)):
            c.pose(t, (-d * lerp(2.1, .80, k), 2.75, 0), PI / 2 * d, rear=.55 - .5 * bw, curl=.1, wide=.8, walk=(k < 1), nod=.5 * bw, blink=lt - 1.7)
        zi(T, t, z, (.36, -.40, 1.42, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), pitch=.05, brows=.7, blink=lt - 1.3)
        q = max(0, u - .74) * 4
        lf.location, lf.rotation_euler = (.34 + .15 * math.sin(5 * q), 3.28, 1.36 - 1.1 * q), (0, .8 * math.sin(5 * q), 0)
        dolly(u, (-.65, -.95, .75), (.25, -1.05, 1.05), (0, 3.2, .85), (0, 3.2, .85), 21, (.05, -.05))
        return {}
    return anim


def s_back(S, T):
    """Why does he sleep on his back? The one throws himself on his back, feet up; Burghi lays a blanket on him; the feet push it off."""
    f = field(3)
    c = Champ("champ", 1.25)
    b = R.burghi()
    n = 26
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    o = K.mesh("blk", np.zeros((n * n, 3)), OK.grid(n, n), mat("p_blk", (.86, .50, .08), .9, bump=.4, bscale=50))
    o.modifiers.new("t", "SOLIDIFY").thickness = .02

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .02, .20))
        if k < 1:
            c.pose(t, (.42, 2.35, .25 * math.sin(PI * k)), PI / 2 - .3, rear=.4 * (1 - k), curl=-.9 * k, back=k, wide=.8)
        else:
            lying(c, t, .42, 2.35, 1, wide=.9, blink=lt - 2.)
            c.E.rotation_euler.z = PI / 2 - .3
        a, g = ease(seg(u, .35, .55)), ease(seg(u, .72, .86))
        cx = lerp(-.35, .45, a) + .9 * g
        h = .72 * np.exp(-2.2 * (X ** 2 + .8 * Y ** 2)) * a * (1 - g) + .02 * np.sin(5 * X + 4 * t) + lerp(1.0, 0, a) * (1 - .3 * X) + .5 * math.sin(PI * g)
        A.put(o, np.stack([cx + .62 * X, 2.30 + .46 * Y, .06 + h + .03 * np.abs(np.sin(20 * t)) * (.6 < u < .75) * np.exp(-6 * X ** 2)], -1).reshape(-1, 3))
        bu(T, t, lt, b, -.75, 2.45, -.55, z=.02, look=(.8, -.3), wide=1.2 + .3 * g, brow=.7, nod=.12, tilt=.06 * math.sin(3 * t), arms=(1.2, 1.7 - .5 * a), blink=lt - 1.2)
        dolly(u, (-.25, -.55, 1.15), (.20, -.35, 1.05), (-.05, 2.5, .72), (.02, 2.5, .70), 23, (-.05, .05))
        return {}
    return anim


def s_shield(S, T):
    """Like a knight's shield: from the side, very near: the hard ridged tail before the belly; behind it the two eyes peep out left and right; a real shield of iron slides in beside it: the same shape."""
    f = field(4, crowd=False)
    c = Champ("champ", 1.75)
    z = R.ziad((-1.25, 3.1, 0), .45)
    sh = K.empty("shd", (0, 0, 0))
    V.lathe("shd", [(0, .10), (.20, .085), (.36, .03), (.40, -.01), (.38, -.02), (0, .06)], IRON(), sh, n=70).rotation_euler = (PI / 2, 0, 0)
    ring(R.GOLD(), sh, (0, 0, 0), .385, .022, (PI / 2, 0, 0))
    for a in (-.17, 0, .17):
        box(R.GOLD(), sh, (a, -.07 + .25 * abs(a), 0), (.03, .05, .60 - 1.0 * abs(a)), bevel=.01)

    def anim(t, lt, u):
        f(t)
        lying(c, t, .55, 2.55, -1, .3 * abs(math.sin(2 * t)) ** 8, 1., lt - 2.3)
        c.E.rotation_euler.z = -PI / 2 + .75
        k = ease(seg(u, .40, .62))
        sh.location, sh.rotation_euler = (lerp(-2.4, -.62, k), 1.95, .52), (0, .10 * math.sin(2 * t), .35)
        zi(T, t, z, (.56, -.28, 1.15, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.40, pitch=.08, brows=.8, blink=lt - 1.6)
        dolly(u, (-.45, -.65, .95), (.10, -.55, .85), (-.05, 2.6, .70), (.0, 2.6, .66), 23, (.05, -.05))
        return {}
    return anim


def duel(seed, s=1.):
    a, b_ = Champ("champ", s), Champ("wife", s)
    fsh = R.flash()

    def g(t, x=0., y=2.7, per=1.1, wide=.8, stop=None):
        """One strikes, the other holds the shield; then the other way round."""
        q = t / per
        i, r = int(q) % 2, q % 1
        if stop is not None:
            i, r = stop, .99
        p = math.exp(-7 * (r - .45)) if r > .45 else ease(seg(r, .36, .45))
        for c, d, me in ((a, 1, 0), (b_, -1, 1)):
            if me == i:
                c.pose(t, (x - d * .74 * s, y, 0), PI / 2 * d, rear=.42, curl=.1, wide=wide, look=(0, 0), fists=jab(p, 1, .36))
            else:
                lying(c, t, x - d * .80 * s, y, d, p if r > .45 else 0, wide)
        fsh((x + (.10 if i == 0 else -.10) * s, y - .12, .42 * s), seg(r, .45, .62) if stop is None else 0, .45 * s)
        return i, r
    return g, a, b_


def s_polite(S, T):
    """They take turns? How kind! knock; your turn, please; knock; Burghi pours tea between the rounds, both take a cup with two gloves... no hand free."""
    f = field(5)
    g, a, b_ = duel(5, .95)
    b = R.burghi()
    pt = V.lathe("pot", [(0, 0), (.11, .01), (.16, .08), (.15, .17), (.09, .22), (.03, .235), (.03, .26), (0, .265)], mat("p_pot", (.70, .17, .025), .25, coat=1.), None, n=50)

    def anim(t, lt, u):
        f(t, .5)
        g(lt, 0, 2.55, 1.0)
        bu(T, t, lt, b, .0, 3.35, .05 * math.sin(2 * t), z=.02, look=(.9 * (1 if int(lt) % 2 else -1), -.4), wide=1.0, brow=.8, tilt=.12 * math.sin(3 * t), arms=(1.3, 1.6), blink=lt - 1.9)
        pt.location, pt.rotation_euler = (.40, 3.0, .92), (0, -.35, 0)
        dolly(u, (.45, -.75, 1.0), (-.25, -.85, 1.05), (0, 2.8, .75), (0, 2.8, .78), 22, (-.05, .05))
        return {}
    return anim


def s_watched(S, T):
    """Thirty-four duels: a long table with aquariums... no: a hill of little rings; in each a pair knocks; Ziad on a high chair with a slate, marks: 34."""
    bb = water("day38", 1.05, seed=6)
    R.floor(seed=6, col=(.42, .36, .165))
    R.reef(26, ((-8, 8), (9, 12), 0), 6, (1.2, 2.2))
    key(.9, (0, 3, .8))
    P_ = []
    for kd, st in (("champ", 0), ("wife", 1)):
        c = Champ(kd, 1., detail=0)
        if st == 0:
            c.pose(.3, rear=.42, curl=.1, fists=jab(.6, 1, .36))
        else:
            c.pose(.3, (0, 0, .02), 0, rear=.1, curl=-.92, back=1.)
        root = K.empty("prr", (0, 0, 0))
        c.E.parent = root
        o, _ = K.fuse(root)
        o.parent = None
        P_.append(o)
    L = []
    for i in range(34):
        r, j = divmod(i, 7)
        x, y = -2.55 + .85 * j + .42 * (r % 2), 3.2 + .95 * r
        zz = .10 + .22 * r
        cyl(mat("p_rng", (.62, .43, .19), .95, bump=.5, bscale=20), None, (x, y, zz / 2), .37, zz, bevel=.03, n=40)
        for q, d in ((0, 1), (1, -1)):
            o = P_[q] if i == 0 else P_[q].copy()
            if i:
                bpy.context.scene.collection.objects.link(o)
            o.scale = (.36,) * 3
            L.append((o, x - d * .24, y, zz, d, i, q))
    z = R.ziad((-.10, 2.35, 0), .0)
    sl = K.empty("slt", (0, 0, 0))
    box(O.WOOD(0), sl, (0, .012, 0), (.72, .02, .50), bevel=.01)
    box(mat("p_slt", (.040, .100, .055), .85, bump=.15, bscale=20), sl, (0, 0, 0), (.64, .02, .42), bevel=.003)
    n = U.number("34", .32, mat("p_chk", (.92, .80, .50), .9), sl, (0, -.022, 0), ext=.004)

    def anim(t, lt, u):
        bb(t)
        for o, x, y, h, d, i, q in L:
            p = max(0, math.sin(4 * t + 1.7 * i)) ** 8
            o.location = (x + (.05 * p * d if q == 0 else -.02 * p * d), y, h + (.02 * p if q else 0))
            o.rotation_euler = (0, 0, PI / 2 * d)
        k = ease(seg(u, .05, .3))
        zi(T, t, z, (.42, -.42, lerp(.95, 1.02, k), .7, .1), (-.16, -.44, lerp(.95, 1.0, k), .7, .1), k, yaw=.15 * math.sin(1.4 * t), pitch=.03, brows=.8, blink=lt - 1.7)
        sl.location, sl.rotation_euler = (.10, 1.84, lerp(.70, 1.02, k)), (-.12, .03 * math.sin(2 * t), 0)
        v = seg(u, .52, .58)
        n.scale = (.001 if v <= 0 else 1 + .25 * (1 - v),) * 3
        dolly(u, (.75, -1.05, 1.95), (.15, -.95, 1.60), (.15, 3.0, .95), (.08, 3.0, 1.02), 21, (.05, -.05))
        return {}
    return anim


def s_strong(S, T):
    """The strongest won, of course: Burghi strikes the ball of a fairground hammer; the weight climbs up the pole, almost to the bell; stops; falls on his foot."""
    f = field(7)
    b = R.burghi(gloves=True)
    box(O.WOOD(0), None, (.62, 3.0, .12), (.70, .50, .24), bevel=.02)
    box(O.WOOD(1), None, (.62, 3.22, 1.35), (.24, .07, 2.4), bevel=.012)
    for i in range(9):
        box(mat("p_tn%d0" % (i % 2), ((.80, .26, .025), (.09, .28, .10))[i % 2], .85), None, (.62, 3.18, .45 + .21 * i), (.20, .02, .10), bevel=.004)
    bl = V.lathe("bel", [(0, .16), (.08, .15), (.13, .07), (.16, .0), (.15, -.01), (.10, .06), (0, .12)], R.GOLD(), None, n=50)
    bl.location = (.62, 3.18, 2.45)
    w = ball(mat("p_glv", (.60, .035, .010), .32, coat=.9), None, (0, 0, 0), (.085, .06, .085))
    ps = cyl(R.GOLD(), None, (.62, 2.85, .28), .13, .08, bevel=.02)

    def anim(t, lt, u):
        f(t, .5)
        h = .30
        g = max(0, u - h) * 2.6
        p = ease(seg(u, h - .04, h)) - ease(seg(u, h + .05, h + .15))
        ps.location.z = .28 - .05 * p
        zz = .40 + max(0, 3.9 * g - 2.05 * g * g)
        w.location = (.62, 3.12, min(2.30, zz))
        bu(T, t, lt, b, -.18 + .10 * p, 2.50, -.65, z=.02 + .10 * (u < h) * ease(seg(u, .1, h - .04)), look=(.6, -.2 + 1.0 * min(1, g) - 1.2 * seg(u, .8, .9)), wide=1.0 + .4 * (g > 0), brow=.9 - 1.5 * (u > .85), nod=.25 * p, arms=(.6, 2.5 - 1.7 * ease(seg(u, h - .04, h)) if u < h + .1 else .9), blink=lt - 1.1)
        dolly(u, (-.65, -.95, .85), (-.10, -1.25, 1.15), (.15, 3.0, 1.0), (.25, 3.0, 1.28), 21, (.06, -.05))
        return {}
    return anim


def s_tired(S, T):
    """He who struck more often: the duel goes on and on, the sun wanders; one of them slower, a drop of sweat... under water: a bubble; he sinks, waves a little flag."""
    f = field(8, "lag38", 1.1)
    a, b_ = Champ("champ", 1.05), Champ("wife", 1.05)
    fsh = R.flash()
    z = R.ziad((-1.85, 3.25, 0), .5)
    fg = K.empty("wfl", (0, 0, 0))
    cyl(O.WOOD(1), fg, (0, 0, .20), .010, .42)
    K.mesh("wfl", [(0, 0, .40), (.24, 0, .38), (.24, 0, .22), (0, 0, .24)], [(0, 1, 2, 3)], mat("p_ivr", (.92, .84, .62), .8), fg, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008

    def anim(t, lt, u):
        f(t, .4)
        q = lt * 2.6
        r = q % 1
        p = math.exp(-5 * r)
        w = ease(seg(u, .50, .75))
        a.pose(t, (-.50, 2.60, 0), PI / 2, rear=.48, curl=.1, wide=.6, brow=.6, fists=jab(p * (u < .72), 1 if int(q) % 2 else -1, .36))
        if u < .5:
            lying(b_, t, .82, 2.60, -1, p, .8)
        else:
            b_.pose(t, (.82, 2.60, .12 * math.sin(PI * w)), -PI / 2 + .35 * w, rear=.15, curl=lerp(-.92, 0, w), back=1 - w, wide=.0, brow=-.9, fists=((-.18, -.10, -.09), (.18, -.10, -.02)), nod=.2 * w)
        fsh((.16, 2.45, .45), seg(r, 0, .3) if u < .72 else 0, .4)
        fg.location = (.62, 2.18, .28) if u > .72 else (0, 0, -9)
        fg.rotation_euler = (0, .5 * math.sin(6 * t), 0)
        zi(T, t, z, (.56, -.26, 1.18, .5, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.45, brows=.7, blink=lt - 1.9)
        dolly(u, (.35, -.75, .95), (-.25, -.65, .90), (-.05, 2.8, .72), (.0, 2.8, .72), 22, (-.05, .05))
        return {}
    return anim


def s_problem(S, T):
    """Pepper never tires, so where's the problem? Burghi pins notes on a board of cork: fist, spring, bubble, tail; strings run between them; in the middle a big empty ring."""
    bb = water("amb38", 1.35, seed=9, rays=False)
    R.floor((.30, .19, .080), .15, seed=9)
    key(1.05, (0, 2.6, 1.))
    box(mat("p_crk2", (.52, .29, .10), .95, bump=.8, bscale=40), None, (.15, 3.6, 1.30), (2.9, .06, 1.75), bevel=.01)
    for z in (.42, 2.18):
        box(O.WOOD(0), None, (.15, 3.57, z), (3.05, .10, .09), bevel=.02)
    pp = mat("p_ppr", (.90, .78, .50), .85)
    C_ = ((-.95, 1.75), (1.25, 1.78), (-.92, .88), (1.22, .85))
    for i, (x, z) in enumerate(C_):
        box(pp, None, (x, 3.555, z), (.52, .012, .50), (0, .06 * (-1) ** i, 0), bevel=.003)
        ball(mat("p_glv", (.60, .035, .010), .32, coat=.9), None, (x, 3.53, z + .21), (.028,) * 3)
    ball(mat("p_ggchamp", (.62, .050, .010), .22, coat=1.), None, (C_[0][0], 3.52, C_[0][1] - .03), (.13, .05, .13))
    K.tube("sp1", [(C_[1][0] - .15 + .30 * i / 40, 3.52 + .03 * math.cos(1.1 * i), C_[1][1] - .03 + .09 * math.sin(1.1 * i)) for i in range(41)], .011, IRON(), None)
    ring(mat("p_wav", (.30, .42, .16), .3, coat=1.), None, (C_[2][0], 3.53, C_[2][1] - .02), .13, .012, (PI / 2, 0, 0))
    for i in range(4):
        ring(mat("p_dchamp", (.80, .27, .030), .32, coat=.6), None, (C_[3][0], 3.53, C_[3][1] - .02), .035 + .035 * i, .010, (PI / 2, 0, 0))
    cn = (.15, 1.30)
    ring(glow("n_num", (1, .52, .08), 1.25), None, (cn[0], 3.53, cn[1]), .27, .022, (PI / 2, 0, 0))
    for x, z in C_:
        K.tube("str", [(x, 3.53, z + .21), (lerp(x, cn[0], .5), 3.50, lerp(z + .21, cn[1], .5) - .03), (cn[0] + .27 * (1 if x > cn[0] else -1) * .8, 3.53, cn[1] + .16 * (1 if z > 1.3 else -1))], .007, mat("p_str", (.70, .10, .02), .8), None)
    b = R.burghi()

    def anim(t, lt, u):
        bb(t)
        x = lerp(-1.05, -.28, ease(seg(u, .1, .6)))
        bu(T, t, lt, b, x, 2.55, .12 + .3 * math.sin(1.4 * t), z=.02, look=(.7 * math.sin(2.8 * t), .4), wide=1.2, brow=-.6, tilt=.15 * math.sin(2 * t), arms=(1.1, 1.3 + 1.1 * seg(u, .55, .7)), blink=lt - 1.8)
        dolly(u, (.65, -.65, 1.35), (.15, -.45, 1.25), (.05, 3.2, 1.15), (.0, 3.1, 1.18), 22, (.05, -.05))
        return {}
    return anim


def s_keyhole(S, T):
    """Let's look through the keyhole: night; the shell door; light falls out of the keyhole as a thin ray; Ziad and Burghi on tiptoe, one head over the other; the camera goes to the hole."""
    bb = water("nit38", 1.3, seed=10)
    R.floor(seed=10)
    d = R.burrow((.75, 3.5, 0), 1.35, 0)
    R.reef(30, ((-7, 7), (5.6, 9), 0), 10, (.9, 2.))
    key(.75, (0, 2.6, .8))
    bm = R.beam((.62, 1.0, .40), (1.16, 3.35, .66), .20, (1, .74, .30), .16)
    b, z = R.burghi(), R.ziad((-.62, 2.95, 0), .55)
    L = K.light("POINT", (1.0, 3.0, .66), 5, (1, .70, .3), .04)
    assert bm and L

    def anim(t, lt, u):
        bb(t)
        d(0, 0)
        k = ease(seg(u, .0, .45))
        z.location.x = lerp(-1.5, -.45, k)
        zi(T, t, z, (.44, -.34, 1.15, .6, .1), (-.38, -.24, 1.10, .7, .1), k, yaw=.40, pitch=.10, tilt=.08, brows=.7, blink=lt - 2.)
        bu(T, t, lt, b, lerp(-.9, .22, k), 2.35, -.75, z=.02 + .02 * abs(math.sin(9 * t)) * (k < 1), look=(.8, -.4), wide=1.2, brow=.8, tilt=.10, nod=.12, arms=(.7, 1.3), blink=lt - 1.2)
        dolly(ease(u), (-.75, -.85, 1.25), (.45, .15, .95), (.10, 3.0, .82), (.55, 3.0, .76), 22, (.06, -.04))
        return {}
    return anim
