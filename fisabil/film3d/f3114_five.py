"""FILM 31, scene 14: five minutes.

Lines: 0 B and do we know when it comes? | 1 Z there is a new programme, it learned from a hundred and seventy two buoys | 2 B and what does it tell us? | 3 Z it says: hold on! in five minutes! | 4 B five minutes?! not enough to find my shoe! | 5 Z but enough to close the doors and hold on to something strong | 6 B and is it clever? | 7 Z it knows about three waves out of every four; and it is still learning | 8 B like me at school... but better!"""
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
    import radio as D
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Maryland"), (3, 3, "Maryland"), (7, 7, "Maryland")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_when)), dict(t0=w(1) - .3, f=live(s_class)), dict(t0=g(1, .52), f=live(s_map)), dict(t0=w(2) - .3, f=live(s_what)),
            dict(t0=w(3) - .3, f=live(s_alarm)), dict(t0=w(4) - .3, f=live(s_shoe)), dict(t0=w(5) - .3, f=live(s_doors)), dict(t0=g(5, .56), f=live(s_hold)),
            dict(t0=w(6) - .3, f=live(s_clever)), dict(t0=w(7) - .3, f=live(s_four)), dict(t0=g(7, .62), f=live(s_learn)), dict(t0=w(8) - .3, f=live(s_school))]


class Teacher:
    """The programme: a radio-like box of wood and brass with a round green eye and a paper mouth. set(t, look, talk, lit, blink). 1 high."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("prg", loc)
        E.scale, E.rotation_euler.z = (s,) * 3, rot
        box(O.WOOD(0), E, (0, 0, .50), (.92, .46, .92), bevel=.08)
        box(U.TEAL(), E, (0, -.215, .50), (.80, .05, .80), bevel=.04)
        ring(O.BRASS(), E, (0, -.245, .62), .225, .026, (PI / 2, 0, 0))
        self.g = K.pbr("r_eye", (.05, .40, .26), .2, emit=(.10, .95, .55), es=.8, coat=1.)
        cyl(self.g, E, (0, -.243, .62), .215, .02, (PI / 2, 0, 0), 80, 0)
        self.p = ball(O.INK(), E, (0, -.262, .62), (.085, .02, .095))
        self.gl = ball(U.WHITE(), self.p, (.35, -.9, .4), (.25, .3, .25))
        self.ld = box(U.TEAL(), E, (0, -.268, .74), (.46, .03, .001), bevel=0)
        self.M = K.empty("prm", (0, -.248, .25), E)
        box(O.INK(), self.M, size=(.46, .02, .07), bevel=.01)
        self.pp = K.mesh("prp", np.zeros((40, 3)), OK.grid(20, 2), U.CREAM(), E)
        for q in (-1, 1):
            cyl(O.BRASS(), E, (q * .33, -.25, .25), .045, .05, (PI / 2, 0, 0), 40)
            ball(U.IRON(), E, (q * .32, 0, .03), (.06, .10, .04))
        K.tube("pra", [(.28, .05, .95), (.42, .05, 1.42)], .010, O.BRASS(), E)
        self.lm = glow("r_prl", (1, .42, .06), 2.)
        ball(self.lm, E, (.42, .05, 1.44), .045)

    def set(self, t, look=(0, 0), talk=0., lit=0., blink=9., paper=.0):
        self.p.location = (.085 * look[0], -.262, .62 + .085 * look[1])
        c = 1 if 0 <= blink < .14 else 0
        self.p.scale.z = .095 * (.08 if c else 1)
        self.M.scale.z = 1 + 1.1 * talk
        U.ES(self.lm, .8 + 14 * lit * (math.sin(16 * t) > 0))
        v = np.linspace(0, 1, 20)
        x = np.array([-.17, .17])
        A.put(self.pp, np.concatenate([np.stack([0 * v + a, -.262 - .22 * paper * np.sin(1.3 * v), .235 - paper * (v - .22 * v * v)], -1) for a in x]))


def s_when(S, T):
    """And do we know when it comes? Burghi looks into a crystal ball (an upside-down fishbowl with a goldfish in it); the fish shakes its head."""
    c = U.Cafe("stage", .8)
    P.table(0, 1.35, .66, .68)
    b = U.burghi()
    ring(O.BRASS(), None, (0, 1.30, .70), .19, .022)
    for i in range(5):
        a = PI * i / 5
        ring(U.WHITE(), None, (0, 1.30, .98), .29, .004, (PI / 2, 0, a))
    f = U.Fish(.42, (0, 1.30, .90), base=False)
    V.lathe("trb", [(.30, .0), (.33, .08), (.28, .17), (.10, .22), (0, .23)], U.TERRA(), bpy.data.objects["b_head"], n=60, wave=.03, k=7).location = (0, .02, .22)
    bpy.data.objects["swr"].scale = (.001,) * 3
    ball(U.SAFF(), bpy.data.objects["b_head"], (0, -.27, .36), (.045, .03, .06))
    l = K.light("POINT", (0, 1.15, 1.0), 9, (.40, 1, .80), .2)

    def anim(t, lt, u):
        c.set(t)
        s = math.sin(3 * t)
        k = seg(u, .55, .65)
        f.E.rotation_euler.z = (.9 * math.sin(9 * t)) * k + .3 * s * (1 - k)
        f.E.location.z = .90 + .03 * math.sin(2 * t)
        f.set(t, .6, (0, 0))
        l.data.energy = 9 + 4 * s
        bu(T, t, lt, b, 0, 1.98, .0, z=.08, look=(.4 * math.sin(2 * t), -.6), wide=.6, brow=-.5, tilt=.06 * s, nod=.12, arms=(1.9 + .25 * s, 1.9 - .25 * s), blink=lt - 1.2)
        dolly(u, (.65, -.95, 1.15), (-.30, -.65, 1.30), (0, 1.6, 1.10), (0, 1.6, 1.14), 22, (.05, -.05))
        return {}
    return anim


def s_class(S, T):
    """It learned from 172 buoys: a classroom on the beach at evening; rows and rows of yellow buoys with eyes; in front the box with the green eye; all bob in time."""
    P.air("har31", 1.2)
    K.mesh("bch", [(-30, -6, 0), (30, -6, 0), (30, 40, 0), (-30, 40, 0)], [(0, 1, 2, 3)], K.pbr("r_bch", (.36, .23, .10), .95, bump=.8, bscale=30, col2=(.28, .17, .07), cscale=2), None)
    K.light("AREA", (-4, -1, 6), 620, (1, .76, .44), 2.4, (0, 6, .4)).visible_glossy = False
    tc = Teacher((0, 2.3, .0), 1.15, PI - .25)
    BY = []
    for j in range(7):
        for i in range(9):
            x = (-4 + i) * 1.0 + (.35 if j % 2 else 0)
            y = 4.6 + 1.05 * j
            if j > 3 or abs(x) < 4.4:
                b = U.Buoy(.62, None, (x, y, .26)) if j < 4 else None
                if b is None:
                    e = K.empty("byf", (x, y, .26))
                    e.scale = (.62,) * 3
                    V.lathe("byf", [(0, -.42), (.34, -.40), (.56, 0), (.40, .26), (0, .33)], U.SAFF(), e, n=30)
                    V.lathe("byf", [(.18, .30), (.10, 1.0), (0, 1.0)], U.IRON(), e, n=5)
                    ball(glow("r_byl0", (1, .52, .08), 2.), e, (0, 0, 1.13), .09)
                    BY.append((e, None, i, j))
                else:
                    BY.append((b.E, b, i, j))

    def anim(t, lt, u):
        tc.set(t, (.3 * math.sin(2 * t), 0), abs(math.sin(9 * t)), 0, 9)
        for e, b, i, j in BY:
            s = math.sin(4 * t - .5 * j)
            e.location.z = .26 + .06 * max(0, s)
            e.rotation_euler.y = .10 * math.sin(2 * t + .4 * i)
            if b:
                b.set(t + .3 * i, (-(i - 4) * .22, .1), .2, 1., (t + .41 * i + .7 * j) % 2.7)
        dolly(u, (-3.4, -.3, 2.6), (1.2, .4, 3.0), (-.4, 6.5, .5), (.2, 7.0, .4), 20, (.05, -.05))
        return {}
    return anim


def s_map(S, T):
    """172: a big sea chart on the cafe wall; little yellow lamps go on along the coasts, more and more; the golden number 172 counts itself together."""
    c = U.Cafe("hall", .9)
    e = K.empty("cht", (.25, 2.30, 1.55))
    box(O.WOOD(0), e, (0, .03, 0), (2.7, .05, 1.75), bevel=.02)
    box(K.pbr("r_chm", (.60, .46, .24), .95, bump=.2, bscale=60), e, (0, 0, 0), (2.55, .03, 1.6), bevel=0)
    q = np.random.default_rng(11)
    ln = K.pbr("r_chl", (.38, .22, .07), .95)
    for k, (cx, cz, r, sx) in enumerate(((-.95, .15, .52, .62), (.95, .10, .55, .62), (.05, .62, .22, 1.5))):
        a = np.linspace(0, 2 * PI, 70, endpoint=False)
        w = r * (1 + .16 * np.sin(3 * a + k) + .10 * np.sin(5 * a + 2 * k) + .05 * np.sin(11 * a))
        K.mesh("chl", [(cx + sx * v * math.cos(b), -.020, np.clip(cz + v * math.sin(b), -.74, .74)) for v, b in zip(w, a)], [tuple(range(70))], ln, e, smooth=False)
    for i in range(9):
        K.tube("chg", [(-1.2 + .30 * i, -.017, -.76), (-1.2 + .30 * i, -.017, .76)], .0022, O.INK(), e)
    L_ = []
    for i in range(86):
        k = i % 3
        cx, cz, r, sx = ((-.95, .15, .52, .62), (.95, .10, .55, .62), (.05, .62, .22, 1.5))[k]
        b = q.random() * 6.283
        v = r * (1.12 + .25 * q.random())
        x, z = cx + sx * v * math.cos(b), cz + v * math.sin(b)
        if abs(x) < 1.22 and abs(z) < .74:
            L_.append(ball(glow("r_chp", (1, .60, .10), 4.), e, (x, -.035, z), .020))
    N = [U.number(s, .36, U.GOLD(), None, (.25, 1.95, .98), ext=.03) for s in ("24", "96", "172")]
    z = U.ziad((-1.40, 1.75, 0), .6)

    def anim(t, lt, u):
        c.set(t)
        m = len(L_) * ease(seg(u, .05, .70))
        for i, o in enumerate(L_):
            o.scale = (.020 * min(1, max(.001, m - i)) * (1 + .25 * math.sin(5 * t + i)),) * 3
        j = 0 if u < .22 else 1 if u < .50 else 2
        for i, o in enumerate(N):
            o.scale = ((1 + .15 * math.sin(PI * seg(u, .50, .60)) * (i == 2)) if i == j else .001,) * 3
        zi(T, t, z, (.50, -.10, 1.45 + .06 * math.sin(2 * t), 0, .2), RR, 1, yaw=.5, pitch=-.06, brows=.6, blink=lt - 1.)
        dolly(u, (-1.05, -.95, 1.35), (.45, -.75, 1.55), (-.15, 2.2, 1.35), (.10, 2.2, 1.42), 21, (.05, -.05))
        return {}
    return anim


def s_what(S, T):
    """What does it tell us? Burghi presses his ear to the box; the green eye turns slowly towards him."""
    c = U.Cafe("window", .95)
    U.barrel((.42, 1.75, 0), 1.0)
    tc = Teacher((.42, 1.72, .64), .82, -.12)
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .05, .35))
        tc.set(t, (lerp(.2, -1., ease(seg(u, .55, .7))), .1), 0, 0, lt - 1.1)
        bu(T, t, lt, b, lerp(-.75, -.30, k), 1.66, .15 + .25 * k, z=.06 * k, look=(lerp(-.4, .9, ease(seg(u, .68, .8))), 0), wide=.9 * seg(u, .68, .8), brow=-.3, tilt=-.30 * k, arms=(1.4, 2.3), blink=lt - .8)
        dolly(u, (-.65, -.95, 1.15), (.25, -.65, 1.25), (.02, 1.6, 1.10), (.12, 1.6, 1.14), 22, (.05, -.05))
        return {}
    return anim


def s_alarm(S, T):
    """Hold on! in five minutes! The box shoots a paper strip out, lamp flashes, a big clock behind it with a rust coloured slice of five minutes; Ziad runs into the picture."""
    c = U.Cafe("stage", .85)
    U.barrel((-.30, 1.70, 0), 1.0)
    tc = Teacher((-.30, 1.66, .64), .92, .08)
    e = K.empty("clk", (.95, 2.35, 1.55))
    cyl(U.STEEL(), e, r=.60, h=.10, rot=(PI / 2, 0, 0), n=90, bevel=.02)
    cyl(U.CREAM(), e, (0, -.055, 0), .54, .01, (PI / 2, 0, 0), 90, 0)
    for i in range(12):
        a = PI / 6 * i
        box(O.INK(), e, (.46 * math.sin(a), -.064, .46 * math.cos(a)), (.022 if i % 3 else .036, .006, .07 if i % 3 else .11), (0, a, 0), bevel=0)
    v = np.linspace(0, PI / 6, 14)
    K.mesh("slc", [(0, -.066, 0)] + [(.50 * math.sin(a), -.066, .50 * math.cos(a)) for a in v], [tuple(range(15))], U.TERRA(), e, smooth=False)
    h = K.empty("hnd", (0, -.075, 0), e)
    box(O.INK(), h, (0, 0, .19), (.026, .010, .46), bevel=0)
    U.number("5", .34, U.TERRA(), e, (.0, -.07, -.25), ext=.01)
    z = U.ziad((1.0, 1.4, 0), -.3)
    l = K.light("POINT", (-.05, 1.45, 1.95), 0, (1, .45, .10), .1)

    def anim(t, lt, u):
        c.set(t)
        tc.set(t, (.4 * math.sin(7 * t), .2), abs(math.sin(13 * t)), 1., 9, lerp(.05, .62, ease(seg(u, .10, .6))))
        l.data.energy = 26 * (math.sin(16 * t) > 0)
        tc.E.location.z = .64 + .03 * abs(math.sin(16 * t))
        h.rotation_euler.y = math.floor(4 * lt) * .045 % (PI / 6)
        x = lerp(2.7, .55, ease(seg(u, .0, .30)))
        z.location = (x, 1.42, .03 * abs(math.sin(12 * t)) * (u < .3))
        zi(T, t, z, (.44, -.28, 1.42, 0, .5), (-.44, -.30, 1.38 + .05 * math.sin(9 * t), 0, .5), 1, yaw=-.2, pitch=0, brows=1., blink=lt - 1.5)
        s = .010 * math.sin(37 * t)
        dolly(u, (.75 + s, -1.25, 1.25), (-.15 + s, -1.45, 1.40), (.15, 1.8, 1.22), (.15, 1.8, 1.25), 21, (-.07, .07))
        return {}
    return anim


def s_shoe(S, T):
    """Not enough to find my shoe! Burghi (with one wheel) throws things over his shoulder out of a sea chest: boots, a lobster, a chandelier, a trombone; he holds up one tiny shoe."""
    c = U.Cafe("window", 1.)
    b = U.burghi()
    ch = K.empty("cst", (.45, 1.55, 0))
    box(O.WOOD(0), ch, (0, 0, .22), (.95, .55, .44), bevel=.02)
    ld = K.empty("cld", (0, .26, .45), ch)
    ld.rotation_euler.x = -1.2
    box(O.WOOD(1), ld, (0, -.27, .05), (.97, .56, .10), bevel=.03)
    for x in (-.34, .34):
        box(O.BRASS(), ch, (x, -.28, .22), (.06, .02, .45), bevel=0)
    TH = []
    for i in range(9):
        e = K.empty("thg", (0, 0, 0))
        if i % 3 == 0:
            V.lathe("bot", [(.07, 0), (.085, .02), (.075, .16), (.09, .30), (.07, .30)], (U.SAFF(), U.TERRA(), U.TEAL())[i // 3], e, n=40)
            ball((U.SAFF(), U.TERRA(), U.TEAL())[i // 3], e, (0, -.09, .04), (.075, .13, .05))
        elif i % 3 == 1:
            ball(U.TERRA(), e, s=(.07, .16, .05))
            for q in (-1, 1):
                ball(U.TERRA(), e, (q * .12, -.20, 0), (.05, .09, .03))
                for j in range(3):
                    K.tube("lob", [(q * .05, -.05 + .06 * j, 0), (q * .15, -.07 + .07 * j, -.03)], .008, U.TERRA(), e)
        else:
            V.lathe("tbn", [(.12, 0), (.05, .10), (.02, .20), (.015, .50)], O.BRASS(), e, n=40)
        TH.append(e)
    q = np.random.default_rng(6).random((9, 4))
    sh = K.empty("sho", (0, 0, 0))
    ball(U.TERRA(), sh, (0, -.05, .025), (.04, .075, .03))
    V.lathe("sho", [(.035, .0), (.04, .02), (.036, .07), (.028, .07)], U.TERRA(), sh, n=30)

    def anim(t, lt, u):
        c.set(t)
        on = u < .66
        for i, e in enumerate(TH):
            k = (lt - .26 * i) / .95
            if 0 < k < 1.3:
                e.location = (.40 - (1.1 + 1.0 * q[i, 0]) * k, 1.55 - .9 * q[i, 1] * k, .5 + 3.6 * k - 3.4 * k * k)
                e.rotation_euler = (7 * k * q[i, 2], 8 * k * q[i, 3], 5 * k)
            else:
                e.location = (0, -30, 0)
        s = math.sin(15 * t)
        k = ease(seg(u, .66, .78))
        bu(T, t, lt, b, -.18, 1.62, lerp(1.0, .15, k), look=(lerp(.7, .1, k), lerp(-.7, .5, k)), wide=.3 + .5 * k, brow=lerp(-.6, .6, k), tilt=.08 * s * (1 - k), nod=.14 * (1 - k), arms=(lerp(1.6 + .5 * s, 1.4, k), lerp(1.4 - .5 * s, 2.7, k)), blink=lt - .7, shake=.3 * (1 - k))
        sh.location, sh.rotation_euler = ((.27, 1.42, 1.44) if k > .4 else (0, -30, 0)), (0, .2 * math.sin(4 * t), .6)
        dolly(u, (.75, -1.35, 1.15), (-.25, -1.05, 1.30), (.05, 1.6, .98), (.0, 1.6, 1.10), 21, (-.05, .05))
        return {}
    return anim


def s_doors(S, T):
    """Enough to close the doors: a ship's corridor; one round steel door after the other slams shut, wheel turns, bang, bang, bang, towards us; Ziad turns the last one."""
    K.world((.020, .024, .022), 1)
    m, m2 = U.WHITE(), K.pbr("r_cor", (.12, .22, .18), .6, coat=.4)
    for i in range(-2, 6):
        y = 2.6 + 2.0 * i
        for s in (-1, 1):
            box(m, None, (s * 1.45, y + 1, 1.3), (.10, 2.0, 2.8), bevel=0)
            K.tube("cpp", [(s * 1.30, y, 2.15), (s * 1.30, y + 2, 2.15)], .05, (O.BRASS(), U.TERRA())[s > 0])
        box(m, None, (0, y + 1, 2.65), (3., 2.0, .10), bevel=0)
        for (x, z, w, h) in ((-1.05, 1.3, .80, 2.8), (1.05, 1.3, .80, 2.8), (0, 2.42, 1.4, .5), (0, .06, 1.4, .12)) if i >= 0 else ():
            box(m2, None, (x, y, z), (w, .12, h), bevel=.02)
        K.light("POINT", (0, y + 1.0, 2.35), 40, (1, .78, .48), .12)
    box(K.pbr("r_cfl", (.20, .11, .045), .5, coat=.4, bump=.3, bscale=20), None, (0, 5, -.03), (3., 20, .06), bevel=0)
    K.light("AREA", (-.6, .2, 2.3), 44, (1, .80, .52), .9, (0, 2., 1.1)).visible_glossy = False
    DR = []
    for i in range(5):
        y = 2.6 + 2.0 * i
        h = K.empty("dor", (-.66, y - .08, 1.14))
        box(U.TERRA() if i % 2 else U.TEAL(), h, (.66, 0, 0), (1.32, .07, 2.05), bevel=.03)
        ring(U.STEEL(), h, (.66, -.045, .45), .20, .025, (PI / 2, 0, 0))
        w = K.empty("dwl", (.66, -.10, -.15), h)
        ring(U.SAFF(), w, r=.20, w=.020, rot=(PI / 2, 0, 0))
        for j in range(3):
            a = PI / 3 * j
            K.tube("dwl", [(-.20 * math.cos(a), 0, -.20 * math.sin(a)), (.20 * math.cos(a), 0, .20 * math.sin(a))], .013, U.SAFF(), w)
        DR.append((h, w))
    z = U.ziad((.98, 1.75, 0), PI - .55)

    def anim(t, lt, u):
        for i, (h, w) in enumerate(DR):
            j = 4 - i
            k = seg(u, .04 + .16 * j, .14 + .16 * j)
            h.rotation_euler.z = -1.75 * (1 - k * k)
            w.rotation_euler.y = 6 * ease(seg(u, .14 + .16 * j, .30 + .16 * j))
        g = seg(u, .66, 1.)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.44, -.40, 1.04 + .12 * math.sin(7 * t) * g, .3, .8), 1, yaw=-.1, pitch=0, brows=.3, blink=9)
        bg = sum(math.exp(-60 * max(0, u - (.14 + .16 * j)) ** 1.) * (u > .14 + .16 * j) for j in range(5))
        s = .012 * bg * math.sin(60 * t)
        cam((lerp(-.55, -.35, u) + s, lerp(-.9, -1.35, u), 1.45 + s), (.12, 4, 1.18), 19, roll=lerp(.04, -.04, u) + s)
        return {}
    return anim


def s_hold(S, T):
    """And hold on to something strong: the crew hugs what it finds: the mast, the anchor, the cook hugs his soup pot, Burghi hugs Ziad's leg; the floor tilts."""
    P.air("sto31", 1.2)
    o = U.Ocean(U.GLASSW(1), (-40, 40), (3.4, 90), (180, 160), -1.0, 0, pw=1.6)

    U.planks(-3, 3.2, 6)
    for x in (.50, .95):
        K.tube("ral", [(-6, 3.1, x), (6, 3.1, x)], .028, U.SAFF())
    for i in range(9):
        K.tube("ral", [(-6 + 1.5 * i, 3.1, 0), (-6 + 1.5 * i, 3.1, .95)], .026, U.SAFF())
    K.light("AREA", (-2.4, -1.6, 3.2), 150, (1, .80, .50), 1.4, (0, 2, .9)).visible_glossy = False
    cyl(O.WOOD(0), None, (-1.15, 2.3, 2.5), .13, 5.)
    f1 = folk("sailor", (-1.15, 1.98, 0), PI - .55, .95)
    f2 = folk("clerk2", (1.35, 2.0, 0), -.25, .95)
    p = OK.Pot((1.35, 1.52, .40), .55, lid=False)
    z = U.ziad((.18, 1.85, 0), .05)
    b = U.burghi()
    K.tube("rop", [(-.45, 2.05, 1.95), (.18, 2.0, 1.9), (.8, 2.05, 1.95)], .03, O.WOOD(1))
    K.tube("rop", [(-1.15, 2.3, 2.9), (-.45, 2.05, 1.95)], .02, O.WOOD(1))
    K.tube("rop", [(.8, 2.05, 1.95), (1.6, 2.3, 3.4)], .02, O.WOOD(1))
    rn = U.rain(420, ((-4, 4), (.2, 8), (-1, 5)), slant=1.)

    def anim(t, lt, u):
        o.set(t, 1.7)
        rn(t)
        s = math.sin(2.2 * t)
        f1.pose(t, look=(0, .3), wide=.6, brow=-.8, tilt=.10 * s, a=(.12, -.40, 1.0), b=(-.12, -.40, 1.0), blink=9)
        f2.pose(t, look=(.4 * s, .1), wide=.7, brow=.7, tilt=-.12 * s, a=(.24, -.44, .72), b=(-.24, -.44, .72), blink=lt - .8)
        p.set(t, .3)
        zi(T, t, z, (.44, -.02, 1.86, 0, .8), (-.44, -.02, 1.86, 0, .8), 1, yaw=.3 * s, pitch=.10, brows=.7, blink=lt - 1.2)
        z.rotation_euler.y = .10 * s
        bu(T, t, lt, b, .52, 1.62, -1.0, z=.02, look=(-.5, .5), wide=.9, brow=-1, tilt=.12 * s, arms=(2.0, 2.0), blink=9, shake=.6)
        dolly(u, (-.75, -1.65, 1.15), (.45, -1.45, 1.35), (.05, 2, 1.05), (.10, 2, 1.08), 20, (.13, -.13))
        return {}
    return anim


def s_clever(S, T):
    """And is it clever? Burghi examines the box: he holds up two claws, how many? the box thinks, its eye turns round, and prints a paper that hits him in the face."""
    c = U.Cafe("stage", 1.)
    U.barrel((.50, 1.75, 0), 1.0)
    tc = Teacher((.50, 1.70, .64), .88, -.35)
    b = U.burghi()
    pg = box(U.CREAM(), None, (0, -30, 0), (.26, .006, .20), bevel=0)

    def anim(t, lt, u):
        c.set(t)
        k = seg(u, .30, .62)
        a = 9 * k * PI / 2
        tc.set(t, ((math.cos(a) if 0 < k < 1 else -.9), (math.sin(a) if 0 < k < 1 else 0)), 0, 0, lt - .5)
        j = seg(u, .66, .74)
        h = lt - .74 * lt / max(u, 1e-3)
        if j <= 0:
            pg.location = (0, -30, 0)
        elif j < 1:
            pg.location, pg.rotation_euler = (lerp(.42, -.36, j), lerp(1.42, 1.32, j), lerp(.88, 1.38, j) + .15 * math.sin(PI * j)), (0, 8 * j, 0)
        else:
            pg.location, pg.rotation_euler = (-.36, 1.31, 1.38 - .10 * max(0, h)), (0, .12 * math.sin(6 * h) * math.exp(-2 * h), .25)
        bu(T, t, lt, b, -.48, 1.68, .55 - .25 * seg(u, .7, .8), look=(.7, 0), wide=.3 + .7 * (j >= 1), brow=-.6 + 1.2 * (j >= 1), tilt=-.16 * math.exp(-3 * max(0, h)) * (j >= 1), arms=(1.4, 2.6 + .1 * math.sin(6 * t)), blink=lt - .9)
        dolly(u, (.55, -1.25, 1.25), (-.30, -.95, 1.35), (.0, 1.7, 1.12), (-.02, 1.7, 1.15), 21, (.05, -.05))
        return {}
    return anim


def s_four(S, T):
    """Three out of four: four wave cards on a line; the box's lamp goes from one to the next: tick, tick, tick; at the fourth it scratches its head: that one hides behind its card and giggles."""
    P.air("har31", .95)
    for j in range(9):
        box(O.WOOD(j % 3), None, (0, 3.0, .22 + .42 * j), (12, .07, .41), bevel=.012)
    U.planks(-3, 3, 6)
    K.light("AREA", (-2.4, -1.5, 3.2), 130, (1, .78, .46), 1.4, (0, 2.2, .9)).visible_glossy = False
    WV = [U.Waveling(.82, i) for i in range(4)]
    X = (-1.35, -.45, .45, 1.35)
    CK = []
    for x in X[:3]:
        e = K.empty("tck", (x, 1.95, 1.22))
        K.tube("tck", [(-.12, 0, .02), (-.03, 0, -.10), (.17, 0, .16)], .026, glow("r_tck", (.20, .95, .50), 1.4), e)
        CK.append(e)
    cd = K.empty("crd", (1.35, 1.72, .38))
    box(U.CREAM(), cd, size=(.62, .02, .74), bevel=.01)
    U.number("4", .40, O.INK(), cd, (0, -.014, 0), ext=.004)
    l = K.light("SPOT", (0, .4, 3.4), 260, (1, .82, .50), .08)
    l.data.spot_size = .34


    def anim(t, lt, u):
        for i, w in enumerate(WV):
            if i < 3:
                k = ease(seg(u, .10 + .20 * i, .20 + .20 * i))
                w.set(t, (.2, .2), 1., (t + .8 * i) % 2.4, .12 * math.sin(PI * k) + .03 * math.sin(4 * t + i))
                w.E.location = (X[i], 2.2, .02)
                CK[i].scale = (k * (1 + .4 * math.sin(PI * k)) + .001,) * 3
            else:
                p = .55 + .45 * math.sin(2.6 * t)
                w.set(t, (-.8, .3), 1., (t % 1.9), .04 * math.sin(17 * t))
                w.E.location = (X[i] + .42 * p * ease(seg(u, .55, .7)), 2.2, .02)
        cd.rotation_euler.y = .05 * math.sin(3 * t)
        v = min(3, u / .22 if u < .66 else 3)
        x = np.interp(v, range(4), X)
        l.rotation_euler = mathutils_dir((x, 2.2, .5), l.location)
        dolly(u, (-1.0, -1.75, 1.25), (.55, -1.55, 1.15), (-.35, 2.1, .78), (.35, 2.1, .78), 21, (.04, -.04))
        return {}
    return anim


def mathutils_dir(to, at):
    import mathutils
    return (mathutils.Vector(to) - mathutils.Vector(at)).to_track_quat("-Z", "Y").to_euler()


def s_learn(S, T):
    """And it is still learning: night in the cafe, all asleep over the tables; the box alone awake with a small lamp, a book in front of it, glasses on; its eye goes along the lines."""
    c = U.Cafe("window", .45)
    P.table(.10, 1.55, .66, .74)
    tc = Teacher((.10, 1.72, .66), .72, 0)
    for q in (-1, 1):
        ring(O.BRASS(), tc.E, (q * .15, -.33, .62), .135, .012, (PI / 2, 0, 0))
    K.tube("gls", [(-.02, -.33, .64), (.02, -.33, .64)], .012, O.BRASS(), tc.E)
    bk = K.empty("bok", (.10, 1.20, .68))
    for s in (-1, 1):
        w = K.empty("bkp", (0, 0, 0), bk)
        w.rotation_euler.y = -s * .16
        box(U.CREAM(), w, (s * .15, 0, .015), (.29, .36, .03), bevel=.004)
        for i in range(6):
            box(O.INK(), w, (s * .15, .13 - .05 * i, .032), (.21, .008, .002), bevel=0)
    pf = K.mesh("pfl", np.zeros((40, 3)), OK.grid(20, 2), U.CREAM(), bk)
    l = U.Lantern((.72, 1.42, .68), .7, 20, None, .0)
    b = U.burghi()

    def anim(t, lt, u):
        c.set(t)
        v = (1.1 * t) % 1
        tc.set(t, (lerp(-.7, .7, v), -.8), 0, 0, lt - 1.4)
        k = seg(u, .45, .62)
        a = PI * ease(k)
        s = np.linspace(0, 1, 20)
        x = .29 * s
        P2 = np.stack([x * math.cos(a) - .0, 0 * x, .035 + x * math.sin(a) + .05 * np.sin(PI * s) * math.sin(a)], -1)
        A.put(pf, np.concatenate([P2 + [0, -.18, 0], P2 + [0, .18, 0]]))
        bu(T, t, lt, b, -.72, 1.62, .45, look=(0, -.8), wide=0, brow=.3, nod=.20 + .03 * math.sin(1.4 * t), tilt=.30 + .03 * math.sin(1.4 * t), arms=(1.2, 1.2), blink=.09)
        dolly(u, (.85, -.95, 1.45), (.05, -.55, 1.30), (.0, 1.5, .98), (.05, 1.5, .96), 22, (-.05, .05))
        return {}
    return anim


def s_school(S, T):
    """Like me at school... but better! Burghi as a schoolboy on a bench much too small, marks 3 out of 4 for the box; on his own slate a huge 0 with a face; he hides it behind his back."""
    c = U.Cafe("stage", 1.)
    b = U.burghi()
    box(O.WOOD(1), None, (-.15, 1.30, .46), (.95, .40, .05), bevel=.01)
    for x in (-.55, .25):
        box(O.WOOD(0), None, (x, 1.30, .22), (.05, .36, .44), bevel=.01)
    tc = Teacher((.98, 1.85, .0), 1.05, -.40)
    sl = K.empty("slt", (0, 0, 0))
    box(K.pbr("r_bbd", (.018, .055, .050), .8, bump=.2, bscale=30, col2=(.030, .075, .068), cscale=2), sl, size=(.46, .02, .36), bevel=0)
    for a, bb, w, h in ((0, .19, .50, .035), (0, -.19, .50, .035), (-.24, 0, .035, .35), (.24, 0, .035, .35)):
        box(O.WOOD(1), sl, (a, -.002, bb), (w, .028, h), bevel=.004)
    v = np.linspace(0, 2 * PI, 60)
    z0 = U.Chalk(np.stack([.10 * np.cos(v), .135 * np.sin(v)], -1), sl, .012, -.014)
    z0.set(1)
    for q in (-1, 1):
        ball(U.CREAM(), sl, (q * .035, -.014, .03), (.011, .004, .016))
    m = U.Chalk(np.stack([.045 * np.cos(np.linspace(.2 * PI, .8 * PI, 20)), -.085 + .03 * np.sin(np.linspace(.2 * PI, .8 * PI, 20))], -1), sl, .007, -.016)
    m.set(1)

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .58, .72))
        tc.set(t, (-.8, .1), .4 * abs(math.sin(8 * t)) * (u > .6), 0, lt - .8)
        sl.location, sl.rotation_euler = (lerp(-.15, -.72, k), lerp(1.16, 1.9, k), lerp(.80, .55, k)), (-.15, .06 * math.sin(3 * t) - .5 * k, -.05)
        bu(T, t, lt, b, -.15, 1.68, .10 + .25 * k, z=.02, look=(.8 * k, .2 - .6 * (1 - k)), wide=.3 + .4 * k, brow=.8, tilt=.10 * math.sin(2.5 * t), arms=(lerp(1.6, 1.1, k), lerp(1.6, 1.3, k)), blink=lt - 1.1)
        dolly(u, (-.75, -1.15, 1.15), (.35, -1.35, 1.25), (.10, 1.6, .92), (.22, 1.6, .92), 21, (.05, -.05))
        return {}
    return anim
