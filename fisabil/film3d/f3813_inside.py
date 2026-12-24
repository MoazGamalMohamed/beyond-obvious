"""FILM 38, scene 13: inside.

Lines: 0 B who is this, inside? | 1 Z his wife! in some of their kinds the pair stays together, up to twenty years! | 2 B twenty years with a boxer?! and the dishes?! | 3 Z he doesn't box at home! | 4 B and what's this beautiful ball? | 5 Z these are their eggs, and they care for them together | 6 B that's why he didn't flee! | 7 Z yes. he was guarding all this, with two hands of dough | 8 B don't look at me like that! some salt got into my eye!"""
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
SOURCES = [(1, 1, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_inside)), dict(t0=w(1) - .3, f=live(s_wife)), dict(t0=w(2) - .3, f=live(s_dishes)), dict(t0=w(3) - .3, f=live(s_home)),
            dict(t0=w(4) - .3, f=live(s_ball)), dict(t0=w(5) - .3, f=live(s_eggs)), dict(t0=w(6) - .3, f=live(s_why)), dict(t0=w(7) - .3, f=live(s_dough)),
            dict(t0=w(8) - .3, f=live(s_salt))]


def s_inside(S, T):
    """Who is this inside? The round door swings; Burghi's head comes in, then his lamp; in the honey light someone turns round on the bed."""
    f = R.den(1)
    w = Champ("wife", 1.05)
    c = Champ("soft", .95)
    b = R.burghi()

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .05, .35))
        bu(T, t, lt, b, lerp(-2.6, -1.10, k), 2.15, -.75, z=.02, look=(.8, 0), wide=1.0 + .5 * seg(u, .5, .6), brow=.7, tilt=.10, arms=(.6, 1.3), blink=lt - 1.9)
        g = ease(seg(u, .40, .58))
        w.pose(t, (1.35, 3.35, .32), lerp(PI * .8, -.45, g), rear=.55, curl=.1, wide=.9, look=(-.5, 0), blink=lt - 2.5)
        c.pose(t, (.38, 2.95, 0), -.30, rear=.5, curl=.1, wide=.8, jelly=.5, look=(-.6, .2), fists=((-.17, -.11, -.10), (.17, -.11, -.10)), blink=lt - 1.2)
        dolly(u, (.35, -.95, 1.15), (.10, -.65, 1.05), (-.05, 3.0, .85), (.15, 3.0, .82), 21, (.05, -.05))
        return {}
    return anim


def s_wife(S, T):
    """His wife: on the wall a row of twenty small shells, one for each year; the two before them, feeler on feeler; Ziad counts along the row."""
    f = R.den(2, bed=False)
    w, c = Champ("wife", .98), Champ("soft", .98)
    z = R.ziad((-1.45, 2.85, 0), .5)
    for i in range(20):
        r, j = divmod(i, 10)
        o = R.club_shell((-.62 + .235 * j, 4.25, 1.42 - .27 * r), .085, i)
        assert o
    n = U.number("20", .34, glow("n_num", (1, .52, .08), 1.25), None, (1.95, 4.0, 1.30))

    def anim(t, lt, u):
        f(t)
        q = .06 * math.sin(1.5 * t)
        w.pose(t, (.98, 2.85, 0), -.95, rear=.6, curl=.1, wide=.6, tilt=-.14 + q, look=(-.5, .1), blink=lt - 2.)
        c.pose(t, (.16, 2.85, 0), .95, rear=.6, curl=.1, wide=.6, tilt=.14 - q, look=(.5, .1), jelly=.3, fists=((-.17, -.11, -.10), (.17, -.11, -.10)), blink=lt - 2.1)
        v = seg(u, .70, .75)
        n.scale = (.001 if v <= 0 else 1 + .3 * (1 - v),) * 3
        k = ease(seg(u, .05, .2))
        zi(T, t, z, (.54, -.26, 1.35, .3, .1), (-.38, -.22, 1.05, .9, 0), k, yaw=.42 + .1 * math.sin(t), brows=.8, blink=lt - 2.6)
        dolly(u, (-.45, -.65, 1.15), (.25, -.55, 1.10), (-.05, 3.2, .95), (.18, 3.2, .95), 22, (-.05, .05))
        return {}
    return anim


def s_dishes(S, T):
    """And the dishes? Burghi holds a tower of plates and cups in fright; it sways; behind him a glove lifts, only to scratch the head."""
    f = R.den(3, bed=False)
    b = R.burghi()
    c = Champ("champ", 1.05)
    cl = ((.90, .72, .40), (.80, .28, .03), (.88, .52, .08), (.20, .34, .10))
    P_ = []
    for i in range(13):
        if i % 4 == 3:
            o = V.lathe("cup", [(0, 0), (.07, .0), (.11, .06), (.12, .13), (.10, .13), (.09, .06), (0, .02)], mat("p_ch%d" % (i % 4), cl[i % 4], .15, coat=1.), None, n=40)
            h = .13
        else:
            r = .24 - .012 * i
            o = V.lathe("plt", [(0, .0), (r * .55, .0), (r, .035), (r * .97, .045), (r * .5, .015), (0, .014)], mat("p_ch%d" % (i % 4), cl[i % 4], .15, coat=1.), None, n=50)
            h = .042
        P_.append((o, h))

    def anim(t, lt, u):
        f(t)
        sw = .10 * math.sin(3.1 * t) * (1 + u)
        z_ = 1.08
        for i, (o, h) in enumerate(P_):
            q = i / 13
            o.location = (-.38 + sw * q * q * 1.6, 1.92, z_)
            o.rotation_euler = (0, sw * q * 1.2, 0)
            z_ += h
        p = ease(seg(u, .45, .55)) * (1 - ease(seg(u, .80, .90)))
        c.pose(t, (.85, 3.10, 0), -.35, rear=.62, curl=.1, wide=.8, look=(-.4, .1), fists=((-.13, -.15, .0), (.12 - .02 * p, -.16 + .06 * p, .02 + .22 * p + .015 * p * math.sin(16 * t))), nod=.1 * p, blink=lt - 1.)
        bu(T, t, lt, b, -.38 + .3 * sw, 2.35, .0, z=.02, look=(.6 * (u > .45), .3), wide=1.5, brow=-.9, tilt=-sw, arms=(1.75, 1.75), shake=.3 * p, blink=9)
        dolly(u, (.45, -.35, 1.05), (.05, -.45, 1.20), (.05, 2.6, 1.02), (.08, 2.6, 1.08), 23, (.05, -.05))
        return {}
    return anim


def s_home(S, T):
    """He doesn't box at home: two red gloves hang on a nail by the door... no: he dusts his cups with a feather star, ever so softly; one topples; both dive and catch it."""
    f = R.den(4, bed=False)
    c, w = Champ("champ", 1.0), Champ("wife", .95)
    z = R.ziad((-1.40, 2.75, 0), .5)
    box(O.WOOD(0), None, (.55, 3.45, .62), (1.5, .36, .05), bevel=.012)
    for x in (-.1, 1.2):
        cyl(O.WOOD(1), None, (x, 3.45, .31), .04, .60)
    cp = K.empty("cp", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.12, .005), (.045, .05), (.04, .14), (.11, .20), (.15, .37), (.13, .37), (.09, .22), (0, .19)], R.GOLD(), cp, n=50)
    du = K.empty("dst", (0, 0, 0))
    K.tube("dst", [(0, 0, 0), (0, 0, .22)], .010, O.WOOD(1), du)
    FE = [K.tube("dsf", [(0, 0, 0)] * 3, .012, mat("p_fth", (.92, .52, .07), .9), du, [1, 1.4, .3]) for _ in range(12)]

    def anim(t, lt, u):
        f(t)
        sw = math.sin(5 * t)
        for i, o in enumerate(FE):
            a = 2 * PI * i / 12
            A.pts(o, [(0, 0, .20), (.07 * math.cos(a), .07 * math.sin(a), .30), (.14 * math.cos(a) - .04 * sw, .14 * math.sin(a), .33)])
        g = seg(u, .55, .66)
        d = u > .55
        cp.location = (.62 + .20 * g, 3.30 - .40 * g, .65 - .30 * g * g)
        cp.rotation_euler = (0, 1.1 * g, 0)
        du.location = (.42 + .10 * sw, 3.02, .72) if not d else (.10, 2.5, max(.05, .72 - 3 * (u - .55)))
        du.rotation_euler = (-.3, .5 * sw + 1.2 * d, 0)
        c.pose(t, (.20 + .10 * g, 2.95, 0), PI - .9 if not d else PI / 2 - .2, rear=.65 - .25 * g, curl=.1, wide=.8 + .3 * g, look=(0, .2), fists=jab(.35 + .1 * sw, 1, .3) if not d else ((.05, -.38, .02), (.20, -.38, .02)))
        w.pose(t, (1.45 - .10 * g, 2.85, 0), -PI / 2 + .3, rear=.55 - .2 * g, curl=.1, wide=.7 + .4 * g, look=(-.3, 0), fists=((-.13, -.17, .0), (.13, -.17, .0)) if not d else ((-.10, -.36, .0), (.08, -.36, .0)), blink=lt - .9)
        zi(T, t, z, (.42, -.24, 1.05, .8, .1), (-.38, -.22, 1.05, .9, 0), .7, yaw=.45, brows=.9 * (1 if u > .55 else .5), blink=lt - 1.4)
        dolly(u, (-.30, -.55, 1.05), (.25, -.65, 1.0), (.0, 3.0, .75), (.18, 3.0, .72), 22, (-.05, .05))
        return {}
    return anim


def s_ball(S, T):
    """What's this beautiful ball? In a cradle of sponge a ball of amber eggs, light within; in every bead two dark dots; Burghi's face behind it, gold all over."""
    f = R.den(5, .7, bed=False)
    b = R.burghi()
    E, mv = R.eggs(.30, 520)
    E.location = (.12, 1.75, .92)
    R.rock((.12, 1.85, .12), (.48, .40, .55), 5, (.52, .32, .10), (.62, .42, .15), rough=.12)
    L = K.light("POINT", (.12, 1.35, 1.25), 5, (1, .72, .3), .1)
    L2 = K.light("POINT", (.12, 2.05, 1.05), 9, (1, .58, .16), .1)

    def anim(t, lt, u):
        f(t)
        mv(t)
        E.rotation_euler.z = .35 * t
        L.data.energy, L2.data.energy = 4 + math.sin(2 * t), 9 + 3 * math.sin(2 * t)
        bu(T, t, lt, b, -.42 + .25 * u, 2.45, -.15, z=.10, look=(.5, -.4), wide=1.4, brow=.8, tilt=.12 * math.sin(1.5 * t), nod=.16, arms=(1.2, 1.2), blink=lt - 2.)
        dolly(u, (.55, .05, 1.15), (.10, .35, 1.10), (.02, 2.0, 1.02), (.08, 1.9, 1.0), 26, (.05, -.05))
        return {}
    return anim


def s_eggs(S, T):
    """They care for them together: they hand the ball to each other, turn it, blow water over it; she sleeps, he holds; he sleeps, she holds: the light outside wanders over the round window."""
    f = R.den(6)
    w, c = Champ("wife", 1.1), Champ("soft", 1.1)
    z = R.ziad((-1.55, 2.95, 0), .5)
    E, mv = R.eggs(.17, 260)
    L = K.light("POINT", (0, 0, 0), 4, (1, .62, .2), .08)

    def anim(t, lt, u):
        f(t)
        mv(t)
        g = .5 - .5 * math.cos(2 * PI * min(1, u * 1.0) * 1.5)
        x = lerp(.30, .82, g)
        E.location = (x, 2.42, .52 + .10 * math.sin(PI * g))
        E.rotation_euler = (0, 2 * g, 1.2 * t)
        L.location = (x, 2.1, .85)
        a = ((.02, -.24, -.10), (.20, -.24, -.06))
        b_ = ((-.20, -.24, -.06), (-.02, -.24, -.10))
        r = ((-.17, -.11, -.10), (.17, -.11, -.10))
        m = lambda p, q, k: tuple(tuple(lerp(i, j, k) for i, j in zip(v, y)) for v, y in zip(p, q))   # noqa: E731
        c.pose(t, (-.02, 2.72, 0), .55, rear=.55, curl=.1, wide=lerp(.7, .0, g), nod=.18 * g, look=(.3, -.4), jelly=.25, fists=m(a, r, g), talk=.6 * (g < .5) * abs(math.sin(3 * t)))
        w.pose(t, (1.16, 2.72, 0), -.55, rear=.55, curl=.1, wide=lerp(.0, .7, g), nod=.18 * (1 - g), look=(-.3, -.4), fists=m(r, b_, g), talk=.6 * (g > .5) * abs(math.sin(3 * t)))
        zi(T, t, z, (.44, -.28, 1.12, .6, .1), (-.38, -.24, 1.10, .7, .1), ease(seg(u, .05, .25)), yaw=.45, pitch=.05, brows=.7, blink=lt - 1.8)
        dolly(u, (-.25, -.65, 1.05), (.25, -.45, .95), (.0, 2.8, .72), (.25, 2.8, .68), 22, (-.04, .04))
        return {}
    return anim


def s_why(S, T):
    """That's why he didn't flee! Burghi sees the bundle by the tunnel: untouched; he looks to the eggs, to the bundle, and understands; carries the bundle back to the shelf."""
    f = R.den(7, bed=False)
    b = R.burghi()
    ball(glow("p_wy-1", (.010, .055, .040), .5), None, (-1.62, 4.22, .72), (.52, .05, .66), (0, 0, .5))
    ring(mat("p_fr", (.62, .44, .19), .85, bump=.7, bscale=22), None, (-1.60, 4.16, .72), .60, .10, (PI / 2, 0, .5))
    B_ = K.empty("bnd", (0, 0, 0))
    ball(mat("p_blk", (.86, .50, .08), .9, bump=.4, bscale=50), B_, (0, 0, 0), (.22, .19, .19))
    K.tube("bnd", [(0, 0, .16), (.12, -.04, .40), (.26, -.06, .70)], .018, O.WOOD(1), B_)
    E, mv = R.eggs(.22, 360)
    E.location = (1.32, 3.05, .62)
    R.rock((1.32, 3.1, .05), (.36, .32, .34), 5, (.52, .32, .10), (.62, .42, .15), rough=.12)
    K.light("POINT", (1.30, 2.6, .95), 10, (1, .62, .2), .08)
    w = Champ("wife", .85)

    def anim(t, lt, u):
        f(t)
        mv(t)
        g = ease(seg(u, .40, .52))
        k = ease(seg(u, .62, .80))
        B_.location = (lerp(-.95, -.42, k), lerp(2.75, 2.05, k), lerp(.19, .95, k))
        bu(T, t, lt, b, -.45, 2.45, lerp(-.5, .45, g) * (1 - k), z=.02, look=(lerp(-.8, .8, g) * (1 - k), lerp(-.6, -.2, g)), wide=1.2 + .3 * g, brow=lerp(-.4, .9, g), tilt=.10 * math.sin(2 * t), arms=(1.0 + .5 * k, 1.0 + .5 * k), blink=lt - 1.)
        w.pose(t, (1.75, 3.25, 0), -.65, rear=.55, curl=.1, wide=.6, look=(-.4, .1), blink=lt - 1.6)
        dolly(u, (.45, -.55, 1.10), (.0, -.65, 1.05), (.05, 2.8, .82), (.10, 2.8, .82), 22, (.05, -.05))
        return {}
    return anim


def s_dough(S, T):
    """With two hands of dough: near: the pale soft gloves round the amber ball, light through them; the camera rises to his face: tired, at peace; Ziad a shadow behind."""
    f = R.den(8, .65, bed=False)
    c = Champ("soft", 2.0)
    E, mv = R.eggs(.27, 460)
    z = R.ziad((-1.35, 3.6, 0), .4)
    L = K.light("POINT", (.25, 1.95, .75), 6, (1, .60, .18), .08)

    def anim(t, lt, u):
        f(t)
        mv(t)
        q = .02 * math.sin(1.8 * t)
        c.pose(t, (.25, 2.75, -.10), 0, rear=.68, curl=.1, wide=lerp(.55, .30, u), brow=-.3, nod=.16, look=(0, -.5), fists=((-.13 - q, -.215, -.17), (.13 + q, -.215, -.17)), jelly=.15, blink=lt - 2.6)
        E.location, E.rotation_euler = (.25, 1.98, .47), (0, 0, .4 * t)
        L.data.energy = 6 + 1.5 * math.sin(1.8 * t)
        zi(T, t, z, (.42, -.22, 1.02, .9, .1), (-.38, -.22, 1.05, .9, 0), .4, yaw=.35, pitch=.08, brows=.3, blink=lt - 1.9)
        dolly(ease(u), (.65, .05, .55), (.05, -.35, 1.05), (.22, 2.0, .52), (.18, 2.6, .92), 24, (.05, -.04))
        return {}
    return anim


def s_salt(S, T):
    """Don't look at me like that! Burghi turned away, an amber handkerchief at the visor; a pearl of air leaves his eye... rises; he blows his nose: a trumpet; the eggs all turn to him."""
    f = R.den(9, .9, bed=False)
    b = R.burghi()
    hk = K.mesh("hnk", np.zeros((100, 3)), OK.grid(10, 10), mat("p_hnk", (.92, .54, .08), .9, bump=.3, bscale=60), None)
    hk.modifiers.new("t", "SOLIDIFY").thickness = .008
    X, Y = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(-1, 1, 10))
    D = [ball(mat("p_tea", (.86, .96, .66), .03, coat=1., alpha=.45), None, (0, 0, -9), (.03,) * 3) for _ in range(5)]
    c = Champ("soft", .9)
    E, mv = R.eggs(.17, 260)
    E.location = (1.12, 2.75, .56)

    def anim(t, lt, u):
        f(t)
        mv(t)
        k = ease(seg(u, .15, .30)) * (1 - ease(seg(u, .60, .70)))
        n = max(0, math.sin(20 * t)) * (.78 < u < .92)
        kk = max(k, ease(seg(u, .72, .78)))
        cx, cz = -.30, lerp(.75, 1.24, kk)
        A.put(hk, np.stack([cx + .17 * X + .02 * np.sin(5 * Y + t), 1.86 + .04 * np.sin(4 * X + 3 * Y) - .08 * n * (1 - X ** 2), cz + .17 * Y], -1).reshape(-1, 3))
        bu(T, t, lt, b, -.30, 2.35, lerp(.9, .1, ease(seg(u, .0, .12))), z=.02, look=(-.5, -.3), wide=.9, brow=-1., tilt=.10 * math.sin(2 * t), nod=.08 + .10 * n, arms=(1.0 + .75 * kk, 1.0 + .75 * kk), shake=.5 * n, blink=(lt * 1.3) % 1.1)
        for i, o in enumerate(D):
            q = (lt * .45 + i / 5) % 1
            o.location = (-.13 + .05 * math.sin(6 * q + i), 1.98, 1.18 + 1.1 * q)
            o.scale = (.012 + .022 * q,) * 3
        c.pose(t, (1.12, 3.05, 0), -.45, rear=.55, curl=.1, wide=.9, look=(-.6, .2), jelly=.3, fists=((-.12, -.24, -.10), (.12, -.24, -.10)), tilt=.12, blink=lt - 1.4)
        dolly(u, (.35, -.35, 1.10), (-.02, -.15, 1.08), (.05, 2.5, .95), (.05, 2.5, .95), 24, (.05, -.05))
        return {}
    return anim
