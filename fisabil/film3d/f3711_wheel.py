"""FILM 37, scene 11: the stubborn wheel.

Lines: 0 B and why seventeen? is it their lucky number? | 1 Z I have a beautiful idea. imagine a hungry beast... that comes every three years | 2 B my little brother! | 3 Z if Zuzu came out every twelve years... he would find it before him every time! | 4 B poor Zuzu! and with seventeen? | 5 Z they meet once... every fifty-one years! | 6 B a number that won't be divided! stubborn exactly like me! | 7 Z we call it a prime number. and the other cicada comes out every thirteen years! | 8 B and it is prime too! case closed! | 9 Z not yet. it is a beautiful idea... but nobody has proved it"""
import math
import random

try:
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
    import band as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from band import Zeez, home, key, lawn
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Science News"), (7, 7, "Wikipedia"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lucky)), dict(t0=w(1) - .3, f=live(s_beast)), dict(t0=w(2) - .3, f=live(s_brother)), dict(t0=w(3) - .3, f=live(s_twelve)),
            dict(t0=w(4) - .3, f=live(s_poor)), dict(t0=w(5) - .3, f=live(s_fifty)), dict(t0=w(6) - .3, f=live(s_stubborn)), dict(t0=w(7) - .3, f=live(s_prime)),
            dict(t0=w(8) - .3, f=live(s_closed)), dict(t0=w(9) - .3, f=live(s_unproven))]


def works(k=1., seed=1, back=True):
    """The inside of a tower clock: honey-coloured planks, huge slow wheels in the back, brass rails, warm shafts of light. Returns the back wheels."""
    P.air("gol37", .55 * k)
    fl = O.WOOD(1)
    for i in range(15):
        box(O.WOOD(i % 2), None, (-4.9 + .70 * i, 3.2, -.04), (.68, 6.4, .08), bevel=.012)
    for i in range(13):
        box(mat("n_pl%d" % (i % 3), ((.045, .15, .105), (.055, .175, .12), (.038, .13, .095))[i % 3], .7, bump=.35, bscale=8), None, (-4.8 + .80 * i, 6.1, 2.4), (.78, .08, 5.), bevel=.014)
    for x in (-4.4, 4.4):
        box(fl, None, (x, 5.7, 2.4), (.24, .24, 5.), bevel=.02)
    box(fl, None, (0, 5.7, 3.65), (9.2, .24, .26), bevel=.02)
    B_ = []
    if back:
        for i, (x, z, n, r, c) in enumerate(((-3.2, 2.6, 26, 1.15, (.40, .20, .06)), (-1.25, 3.55, 20, .85, (.55, .29, .06)), (3.3, 2.75, 28, 1.22, (.28, .13, .045)), (1.35, 3.65, 18, .78, (.52, .20, .04)))):
            E, _ = R.wheel(n, r, .14, c, None, .10)
            E.location = (x, 5.6, z)
            B_.append((E, (-1) ** i * 6. / n))
    for i, x in enumerate((-2.2, .6, 2.9)):
        R.beam((x + 1.2, 5.2, 5.0), (x - .6, 3.6, 0), .55, (1, .76, .36), .035)
    K.light("AREA", (0, 1.2, 4.6), 260 * k, (1, .82, .52), 3., (0, 3.4, 1.)).visible_glossy = False
    K.light("AREA", (-3.6, .6, 2.2), 70 * k, (.62, 1, .72), 1.4, (0, 3.4, 1.)).visible_glossy = False
    key(.8 * k, (0, 2.6, 1.))
    return B_


def spin(B_, t, k=.10):
    for E, r in B_:
        E.rotation_euler.y = r * t * k * 6


class Maw:
    """The beast of three years: a round furry purse with legs and a huge jaw; saffron-brown, a little crown of three horns. pose(t, loc, rot, jaw, look, hop)."""

    def __init__(self, s=1.):
        E = self.E = K.empty("maw", (0, 0, 0))
        E.scale = (s,) * 3
        f = mat("n_maw", (.42, .115, .025), .9, bump=1., bscale=26, col2=(.66, .24, .04), cscale=6)
        g = mat("n_mw2", (.10, .015, .008), .5)
        w = mat("n_ivy", (.92, .84, .62), .3, coat=.6)
        self.U_ = K.empty("mwu", (0, .16, .52), E)
        self.L_ = K.empty("mwl", (0, .16, .52), E)
        o = K.prim("uv_sphere", "mwu", f, self.U_, loc=(0, -.16, 0), scale=(.44, .40, .42), segments=60, ring_count=40)
        K.keep(o, lambda v: v.z > -.02)
        o = K.prim("uv_sphere", "mwl", f, self.L_, loc=(0, -.16, 0), scale=(.44, .40, .36), segments=60, ring_count=40)
        K.keep(o, lambda v: v.z < .02)
        cyl(g, self.U_, (0, -.16, .012), .40, .012, bevel=0).scale.y = .9
        cyl(g, self.L_, (0, -.16, -.012), .40, .012, bevel=0).scale.y = .9
        ball(mat("n_tng", (.62, .10, .05), .4, coat=.7), self.L_, (0, -.24, .015), (.19, .25, .035))
        for i in range(9):
            a = -PI * (.08 + .84 * i / 8)
            for H_, q in ((self.U_, -1), (self.L_, 1)):
                b = a + (.15 if q > 0 else 0)
                if q > 0 and i == 8:
                    continue
                K.prim("cone", "tth", w, H_, loc=(.375 * math.cos(b), -.16 + .335 * math.sin(b), q * .06), rot=(0 if q > 0 else PI, 0, 0), radius1=.042, radius2=.004, depth=.13, vertices=16)
        self.ey = []
        for q in (-1, 1):
            e = K.empty("mwe", (q * .17, -.44, .32), self.U_)
            ball(w, e, (0, 0, 0), (.115, .09, .125))
            p = ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), e, (0, -.078, 0), (.045, .02, .055))
            box(f, self.U_, (q * .17, -.50, .465), (.22, .07, .045), (.1, q * -.30, 0), .015)
            self.ey.append(p)
        for i in range(3):
            K.prim("cone", "hrn", w, self.U_, loc=((i - 1) * .16, -.14, .45 - .04 * abs(i - 1)), rot=(0, (i - 1) * .35, 0), radius1=.050, radius2=.006, depth=.20, vertices=24)
        self.F = [ball(f, E, (q * .20, -.06, .07), (.12, .17, .08)) for q in (-1, 1)]
        K.tube("mtl", [(0, .22, .40), (.10, .46, .34), (.30, .56, .52)], .06, f, E, [1.3, .9, .5])
        ball(w, E, (.31, .56, .56), (.06,) * 3)

    def pose(self, t, loc=(0, 0, 0), rot=0., jaw=0., look=(0, 0), hop=0.):
        self.E.location, self.E.rotation_euler = Vector(loc) + Vector((0, 0, hop)), (0, .05 * math.sin(3 * t), rot)
        self.U_.rotation_euler.x, self.L_.rotation_euler.x = .62 * jaw, -.40 * jaw
        for p in self.ey:
            p.location = (.050 * look[0], -.078, .05 * look[1])
        for i, o in enumerate(self.F):
            o.location.z = .07 - hop * .5 * (i == 0)


def tag(n, s, par, loc, m=None):
    """An ivory plate with a number on a wheel's hub; it stays upright while the wheel turns."""
    E = K.empty("tag", loc, par)
    up = bpy.data.objects.get("n_up") or K.empty("n_up", (0, 0, 0))
    c = E.constraints.new("COPY_ROTATION")
    c.target = up
    cyl(R.CREAM(), E, (0, 0, 0), s * 1.15, .03, (PI / 2, 0, 0), bevel=.006)
    ring(R.GOLD(), E, (0, -.016, 0), s * 1.15, .012, (PI / 2, 0, 0))
    U.number(str(n), s, m or mat("n_ink3", (.030, .09, .060), .6), E, (0, -.022, -s * .02))


def s_lucky(S, T):
    """Is it their lucky number? In the clockwork a wheel of 17 teeth, taller than Burghi, rolls in on its teeth and stops in front of him; he polishes the seventeen, kisses the claw."""
    B_ = works(1., 1)
    E, _ = R.wheel(17, 1.0, .24, (.62, .33, .055))
    tag(17, .30, E, (0, -.16, 0))
    b = R.burghi()

    def anim(t, lt, u):
        spin(B_, t)
        k = ease(seg(u, .0, .45))
        x = lerp(4.6, .85, k)
        E.location, E.rotation_euler = (x, 3.05, 1.13 + .01 * abs(math.sin(8.5 * (x - .85)))), (0, (x - .85) / 1.08, 0)
        bu(T, t, lt, b, -.85, 2.35, .50, z=.02 + .10 * math.sin(PI * seg(u, .43, .53)), look=(.8, .2), wide=1.2, brow=.8, tilt=.08 * math.sin(3 * t), arms=(1.1, 1.7 + .25 * math.sin(8 * t) * seg(u, .55, .6)), blink=lt - 1.3)
        dolly(u, (-.75, -1.05, 1.0), (.15, -1.35, 1.35), (.05, 3.0, 1.1), (.05, 3.0, 1.12), 22, (-.05, .05))
        return {}
    return anim


def s_beast(S, T):
    """Imagine a hungry beast that comes every three years: Ziad pulls a lever; from a hatch in the floor, a furry purse full of teeth springs up on a small wheel of three; snap."""
    B_ = works(.95, 2)
    M_ = Maw(1.05)
    E, _ = R.wheel(3, .30, .16, (.62, .19, .03), None, .16)
    E.location = (.55, 2.25, .46)
    tag(3, .15, E, (0, -.12, 0))
    z = R.ziad((-1.05, 2.45, 0), .45)
    lv = K.empty("lvr", (-.42, 2.40, .05))
    K.tube("lvr", [(0, 0, 0), (0, 0, .95)], .022, R.GOLD(), lv)
    ball(mat("n_red", (.62, .06, .012), .4, coat=.8), lv, (0, 0, .98), (.055,) * 3)
    box(O.WOOD(1), None, (-.42, 2.40, .05), (.24, .16, .12), bevel=.015)
    HT = [K.empty("hat", (.55 + q * .62, 3.15, .012)) for q in (-1, 1)]
    for q, H_ in zip((-1, 1), HT):
        box(O.WOOD(0), H_, (-q * .30, 0, .02), (.60, 1.0, .05), bevel=.01)
    hl = box(mat("n_blk", (.008, .006, .004), 1.), None, (.55, 3.15, .004), (1.2, 1.0, .01), bevel=0)

    def anim(t, lt, u):
        spin(B_, t)
        k = ease(seg(u, .14, .30))
        lv.rotation_euler = (0, lerp(-.35, .55, k), 0)
        o = ease(seg(u, .34, .42))
        for q, H_ in zip((-1, 1), HT):
            H_.rotation_euler = (0, q * 1.9 * o, 0)
        j = seg(u, .40, .60)
        up = ease(j)
        c = abs(math.sin(5 * t)) if u > .66 else 0
        M_.pose(t, (.55, 3.15, -1.15 + 1.18 * up + .55 * math.sin(PI * j)), -.1, jaw=c, look=(-.3, -.2))
        E.rotation_euler = (0, 2 * PI / 3 * ease(seg(u, .60, .72)), 0)
        zi(T, t, z, (.62 + .10 * k, -.16, 1.05 - .10 * k, .5, .8), (-.38, -.22, 1.05, .9, 0), seg(u, .02, .12), yaw=.35, brows=.8, lean=-.08 * up, blink=lt - 1.7)
        dolly(u, (.60, -1.05, 1.25), (-.10, -1.0, 1.15), (0, 2.8, .92), (.12, 2.8, .92), 22, (.05, -.05))
        return {}
    return anim


def s_brother(S, T):
    """My little brother! Burghi beside the beast, arm around it, the same huge mouth; it snaps his bow tie."""
    B_ = works(1., 3)
    M_ = Maw(1.35)
    b = R.burghi()

    def anim(t, lt, u):
        spin(B_, t)
        c = math.sin(PI * seg(u, .55, .75))
        M_.pose(t, (.62, 2.55, 0), -.35, jaw=.35 + .35 * abs(math.sin(4 * t)) if u < .52 else .9 * c, look=(-.8, .2), hop=.06 * abs(math.sin(6 * t)))
        bu(T, t, lt, b, -.45, 2.30, .15, z=.02 + .05 * abs(math.sin(6 * t)), look=(.5 + .4 * c, .1), wide=1.1 + .4 * c, brow=.8, tilt=.12 - .35 * c, arms=(1.4, 1.35), blink=lt - 1.)
        dolly(u, (-.55, -.65, 1.10), (.20, -.60, 1.15), (.05, 2.4, .85), (.08, 2.4, .88), 24, (-.05, .05))
        return {}
    return anim


def clash(seed, n, hits):
    """The machine of meetings: a wheel of n teeth with Zuzu on top, the wheel of 3 with the beast on it. hits: does the beast get him?"""
    B_ = works(1., seed)
    E, _ = R.wheel(n, .95 if n == 12 else 1.02, .22, (.62, .33, .055) if n != 12 else (.10, .24, .11))
    E.location = (.62, 3.15, 1.20)
    tag(n, .27, E, (0, -.15, 0))
    F_, _ = R.wheel(3, .40, .22, (.62, .19, .03), None, .20)
    F_.location = (-1.02, 3.15, .72)
    tag(3, .18, F_, (0, -.15, 0))
    for x, z in ((.62, 1.2), (-1.02, .72)):
        box(O.WOOD(1), None, (x, 3.42, z / 2), (.16, .16, z), bevel=.012)
    return B_, E, F_


def s_twelve(S, T):
    """Every twelve years: every full turn of Zuzu's wheel, the beast stands ready: snap: four snaps in a row, Zuzu ducks each time later; Ziad counts on his fingers."""
    B_, E, F_ = clash(4, 12, 1)
    q = Zeez("adult", .50)
    M_ = Maw(.85)
    z = R.ziad((-1.95, 2.15, 0), .55)

    def anim(t, lt, u):
        spin(B_, t)
        p = 1.15
        c = (lt / p) % 1
        s = ease(seg(c, .05, .45))
        E.rotation_euler.y = 2 * PI * (int(lt / p) + s)
        F_.rotation_euler.y = -4 * 2 * PI * (int(lt / p) + s)
        j = math.sin(PI * seg(c, .48, .85))
        q.pose(t, (.62, 3.05, 2.34 - .16 * j), .15, stand=1., wide=1.0 + .5 * j, look=(-.8 * j, .1), arms=((.10, 0, .10 + .3 * j), (-.10, 0, .10 + .3 * j)), blink=9)
        a = seg(c, .30, .55)
        M_.pose(t, (lerp(-1.02, -.05, ease(a) * (1 - seg(c, .85, 1.))), 3.0, 1.34 + .72 * ease(a) * (1 - seg(c, .85, 1.))), .75, jaw=abs(math.sin(3 * PI * seg(c, .5, .9))) + .15, look=(.8, .3))
        zi(T, t, z, (.50, -.28, 1.30 + .06 * j, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .04, .18)), yaw=.35, pitch=-.08, brows=.4 + .5 * j, blink=lt - 2.)
        dolly(u, (.55, -1.35, 1.45), (-.05, -1.45, 1.55), (-.15, 3.0, 1.35), (-.15, 3.0, 1.38), 22, (.05, -.05))
        return {}
    return anim


def s_poor(S, T):
    """Poor Zuzu! Burghi with a plaster over Zuzu's eye... an armful of cotton, turns round, takes the big seventeen wheel off the wall and rolls it in."""
    B_ = works(1., 5)
    q = Zeez("adult", .72)
    b = R.burghi()
    E, _ = R.wheel(17, .80, .20, (.62, .33, .055))
    tag(17, .24, E, (0, -.14, 0))
    pl = box(mat("n_pls", (.86, .60, .34), .8, bump=.3, bscale=40), q.H, (.10, -.34, .24), (.20, .012, .06), (0, .4, 0), .004) if hasattr(q, "H") else None

    def anim(t, lt, u):
        spin(B_, t)
        q.pose(t, (-1.35, 2.55, 0), .35, stand=1., wide=.4 + .6 * seg(u, .5, .6), brow=.6, look=(.6, .1), tilt=.14 * math.sin(2 * t), arms=((.06, 0, .02), (-.06, 0, .02)), blink=lt - 1.2)
        k = ease(seg(u, .38, .85))
        x = lerp(3.4, .92, k)
        E.location, E.rotation_euler = (x, 2.75, .92), (0, (x - .92) / .88, 0)
        d = ease(seg(u, .34, .48))
        bu(T, t, lt, b, lerp(-.40, .02, d), 2.25, lerp(-.65, .75, d), z=.02 + .03 * abs(math.sin(7 * t)) * d, look=(lerp(-.7, .8, d), 0), wide=1.2, brow=.9, tilt=.08, arms=(1.3, 1.3 + .5 * d), blink=lt - 1.8)
        dolly(u, (-.65, -1.0, 1.10), (.20, -1.10, 1.20), (-.25, 2.5, .92), (.0, 2.5, .95), 22, (-.05, .05))
        return {}
    return anim


def s_fifty(S, T):
    """Once in 51 years: the big wheel turns, the beast jumps and snaps at nothing, falls down on its behind; a counter 17, 34, 51: only at 51 the two touch, and Zuzu holds up a sign: closed... ducks away."""
    B_, E, F_ = clash(6, 17, 0)
    q = Zeez("adult", .50)
    M_ = Maw(.85)
    z = R.ziad((-1.95, 2.15, 0), .55)
    C = K.empty("cnt", (-.80, 4.2, 2.42))
    box(O.WOOD(1), C, (0, .03, 0), (.84, .08, .52), bevel=.02)
    box(R.CREAM(), C, (0, -.015, 0), (.74, .02, .42), bevel=.006)
    N_ = [U.number(str(n), .30, mat("n_ink3", (.030, .09, .060), .6) if n < 51 else mat("n_red", (.62, .06, .012), .7), C, (0, -.032, 0)) for n in (17, 34, 51)]

    def anim(t, lt, u):
        spin(B_, t)
        P_ = [seg(u, .08 + .28 * i, .24 + .28 * i) for i in range(3)]
        n = sum(1 for p in P_ if p >= 1)
        E.rotation_euler.y = 2 * PI * sum(ease(p) for p in P_)
        F_.rotation_euler.y = -2 * PI * 17 / 3 * sum(ease(p) for p in P_)
        for i, o in enumerate(N_):
            o.hide_render = i != max(0, n - 1) or n == 0
        g = [seg(u, .24 + .28 * i, .34 + .28 * i) for i in range(3)]
        miss = math.sin(PI * g[0]) + math.sin(PI * g[1])
        hit = math.sin(PI * g[2])
        q.pose(t, (.62, 3.05, 2.41), .15, stand=1., wide=.7 + .7 * hit, look=(-.8, -.2), arms=((.10, 0, .10), (-.10, 0, .12 + .25 * abs(math.sin(9 * t)) * (hit < .1))), tilt=.10 * math.sin(4 * t), blink=lt - 1.9)
        M_.pose(t, (-1.02 - .25 * miss + .95 * hit, 3.0, 1.34 + .30 * miss + .75 * hit), .75 - 1.5 * miss, jaw=abs(math.sin(14 * t)) * (miss + hit) + .15, look=(.8, .3))
        zi(T, t, z, (.55, -.25, 1.48, .4, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .2)), yaw=.32, pitch=-.08, brows=.8, blink=lt - 1.2)
        dolly(u, (-.35, -1.45, 1.55), (.20, -1.30, 1.50), (-.15, 3.0, 1.42), (-.12, 3.0, 1.45), 22, (-.04, .05))
        return {}
    return anim


def s_stubborn(S, T):
    """Won't be divided: Burghi with an axe... a cake knife on a cake of 17 candles: two parts: one candle left; three parts: two left; he throws the knife away and hugs the cake."""
    B_ = works(1., 7)
    R.bench((.10, 2.35, 0), 1.9, .8, .58)
    b = R.burghi()
    CK = K.empty("cke", (.10, 2.30, .58))
    V.lathe("cke", [(0, 0), (.50, 0), (.52, .02), (.52, .20), (.50, .235), (0, .24)], mat("n_cke", (.88, .70, .36), .7, coat=.3, bump=.2, bscale=20), CK, n=90)
    ring(mat("n_icg", (.36, .13, .04), .4, coat=.8), CK, (0, 0, .235), .50, .030)
    fl = []
    for i in range(17):
        a = 2 * PI * i / 17
        cyl(mat("n_cd%d" % (i % 2), ((.10, .34, .20), (.86, .42, .04))[i % 2], .5), CK, (.40 * math.cos(a), .40 * math.sin(a), .31), .014, .15, bevel=.002)
        fl.append(ball(glow("n_flm", (1, .60, .16), 2.6), CK, (.40 * math.cos(a), .40 * math.sin(a), .41), (.013, .013, .028)))
    U.number("17", .22, mat("n_icg", (.36, .13, .04), .4, coat=.8), None, (.10, 1.768, .69))
    kf = K.empty("knf", (0, 0, 0))
    box(U.STEEL(), kf, (0, 0, .20), (.055, .006, .36), bevel=.002)
    cyl(O.WOOD(1), kf, (0, 0, -.04), .018, .14, bevel=.003)

    def anim(t, lt, u):
        spin(B_, t)
        for i, o in enumerate(fl):
            o.scale.z = .028 * (1 + .25 * math.sin(17 * t + 2 * i))
        k = seg(u, .55, .62)
        c = abs(math.sin(6 * t)) * (k <= 0)
        f = seg(u, .55, .75)
        kf.location = Vector((-.15 + .5 * (int(6 * t / PI) % 2) * (k <= 0), 1.82, 1.02 + .14 * c)) if f <= 0 else Vector((-.15 - 2.2 * f, 1.8, 1.05 + 1.3 * f - 2 * f * f))
        kf.rotation_euler = (0, PI + 9 * f, 0)
        bu(T, t, lt, b, .10, 2.92, 0, z=.16 - .02 * k, look=(0, -.7 + .8 * k), wide=1.2, brow=-.9 + 1.7 * k, nod=.10, tilt=.10 * math.sin(3 * t) * k, arms=(1.3 + .1 * c, 1.3 + .3 * c), blink=lt - 2.)
        dolly(u, (.55, -.75, 1.25), (-.05, -.60, 1.30), (.08, 2.6, 1.0), (.08, 2.6, 1.05), 23, (.05, -.05))
        return {}
    return anim


def s_prime(S, T):
    """A prime number; and the other every 13: two wheels side by side: 17 with Zuzu, 13 with a cousin in a green scarf; they wave to one another; the beast runs from one to the other, never in time."""
    B_ = works(1., 8)
    W1, _ = R.wheel(17, .92, .20, (.62, .33, .055))
    W2, _ = R.wheel(13, .72, .20, (.42, .15, .035))
    W1.location, W2.location = (1.05, 3.35, 1.10), (-.95, 3.35, .92)
    tag(17, .26, W1, (0, -.14, 0))
    tag(13, .22, W2, (0, -.14, 0))
    q, q2 = Zeez("adult", .50), Zeez("adult", .46)
    M_ = Maw(.60)
    z = R.ziad((.05, 2.35, 0), .0)

    def anim(t, lt, u):
        spin(B_, t)
        W1.rotation_euler.y, W2.rotation_euler.y = 1.3 * t, -1.3 * t * 17 / 13
        c = .5 + .5 * math.sin(8 * t)
        q.pose(t, (1.05, 3.25, 2.22), -.25, stand=1., wide=.8, look=(-.8, 0), arms=((.10, 0, .10), (-.14, 0, .18 + .22 * c)), blink=lt - 1.4)
        q2.pose(t + 1, (-.95, 3.25, 1.84), .25, stand=1., wide=.8, look=(.8, .1), arms=((.14, 0, .18 + .22 * (1 - c)), (-.10, 0, .10)), blink=lt - 2.1)
        x = 1.75 * math.sin(1.7 * t)
        M_.pose(t, (x, 2.75, 0), .9 * (1 if math.cos(1.7 * t) > 0 else -1), jaw=.5 * abs(math.sin(9 * t)), look=(.3, .7), hop=.10 * abs(math.sin(9 * t)))
        zi(T, t, z, (.52, -.30, 1.28, .3, .1), (-.52, -.30, 1.18, .3, .1), ease(seg(u, .05, .25)), yaw=.28 * math.sin(1.3 * t), brows=.8, blink=lt - 1.7)
        dolly(u, (-.50, -1.55, 1.35), (.30, -1.55, 1.45), (0, 3.0, 1.22), (.05, 3.0, 1.25), 22, (-.05, .05))
        return {}
    return anim


def s_closed(S, T):
    """Prime too! Case closed! he slams a fat folder shut, dust flies, a stamp as big as his head comes down on it: bang."""
    B_ = works(1., 9)
    R.bench((.12, 2.20, 0), 1.7, .8, .60)
    b = R.burghi()
    f1 = box(mat("n_fld", (.72, .42, .12), .8, bump=.2, bscale=20), None, (.12, 2.10, .64), (.72, .50, .06), bevel=.01)
    H_ = K.empty("fld", (-.24, 2.10, .68))
    box(mat("n_fld", (.72, .42, .12), .8), H_, (.36, 0, 0), (.72, .50, .014), bevel=.004)
    for i in range(3):
        box(R.CREAM(), None, (.12, 2.10, .672 + .003 * i), (.64, .44, .003), bevel=0)
    sg = K.empty("stp", (0, 0, 0))
    cyl(O.WOOD(1), sg, (0, 0, .06), .15, .10, bevel=.02)
    cyl(O.WOOD(1), sg, (0, 0, .20), .045, .22, bevel=.01)
    ball(O.WOOD(1), sg, (0, 0, .34), (.085,) * 3)
    mk = K.empty("mrk", (.12, 2.10, .6875))
    ring(mat("n_red", (.62, .06, .012), .7), mk, (0, 0, 0), .13, .010)
    U.number("17", .13, mat("n_red", (.62, .06, .012), .7), mk, (0, -.005, .002)).rotation_euler = (0, 0, 0)
    DS = W.Dots(60, (.86, .68, .40), .10, "dst")
    r = np.random.default_rng(3).random((60, 3))

    def anim(t, lt, u):
        spin(B_, t)
        k = seg(u, .22, .32)
        H_.rotation_euler = (0, lerp(-2.6, 0, k * k), 0)
        d = seg(u, .32, .70)
        a = 2 * PI * r[:, 0]
        DS.set(np.column_stack([.12 + (.38 + .9 * d * r[:, 1]) * np.cos(a), 2.1 + (.28 + .7 * d * r[:, 1]) * np.sin(a), .68 + .35 * d * r[:, 2]]), .014 * (0 < d) * (1 - d) + .0001)
        s = seg(u, .55, .62)
        up = ease(seg(u, .66, .78))
        sg.location = (.12, 2.10, lerp(1.45, .69, s * s) + .5 * up) if u > .42 else (0, 0, -9)
        mk.scale = (1, 1, 1) if s >= 1 else (.0001,) * 3
        j = .03 * math.sin(40 * t) * (s >= 1) * (1 - seg(u, .62, .72))
        bu(T, t, lt, b, .10, 2.88, 0, z=.14 + j, look=(0, -.5 + .7 * up), wide=1.2, brow=.4, nod=.10 * (1 - up), tilt=.06, arms=(1.4 - .5 * k + .9 * up, 1.6 - .6 * s + .8 * up), blink=lt - 1.)
        dolly(u, (.50, -.60, 1.30), (.0, -.75, 1.25), (.10, 2.5, .98), (.10, 2.5, 1.02), 23, (.05, -.05))
        return {}
    return anim


def s_unproven(S, T):
    """Not yet. a beautiful idea, but nobody has proved it: Ziad opens the folder again: between the wheels one gap: a missing tooth wheel in the air, dotted; Zuzu shrugs."""
    B_ = works(.9, 10)
    W1, _ = R.wheel(17, .80, .20, (.62, .33, .055))
    W1.location = (1.35, 3.35, 1.55)
    tag(17, .24, W1, (0, -.14, 0))
    W2, _ = R.wheel(13, .62, .20, (.42, .15, .035))
    W2.location = (-1.45, 3.45, 1.95)
    tag(13, .19, W2, (0, -.14, 0))
    Q = []
    for i in range(34):                                                         # a wheel that is not there yet: a ring of sparks with a question in it
        a = 2 * PI * i / 34
        Q.append(ball(glow("n_dsh2", (1, .70, .28), 2.2), None, (.02 + .56 * math.sin(a), 3.35, 1.98 + .56 * math.cos(a)), (.020,) * 3))
    qm = K.empty("qmk", (.02, 3.30, 1.98))
    K.tube("qmk", [(.13, 0, .13), (.10, 0, .23), (-.02, 0, .27), (-.13, 0, .19), (-.12, 0, .07), (-.01, 0, -.02), (0, 0, -.12)], .028, glow("n_dsh2", (1, .70, .28), 2.2), qm)
    ball(glow("n_dsh2", (1, .70, .28), 2.2), qm, (0, 0, -.24), (.036,) * 3)
    z = R.ziad((-.55, 2.30, 0), .20)
    q = Zeez("adult", .70)

    def anim(t, lt, u):
        spin(B_, t)
        W1.rotation_euler.y, W2.rotation_euler.y = .5 * t, -.5 * t * 17 / 13
        for i, o in enumerate(Q):
            o.scale = (.020 * (1 + .5 * math.sin(5 * t - .5 * i)),) * 3
        qm.rotation_euler = (0, .10 * math.sin(2 * t), 0)
        s = math.sin(PI * seg(u, .60, .85))
        q.pose(t, (.62, 2.55, 0), -.15, stand=1., wide=.9, look=(-.3, .6), arms=((.12 + .06 * s, 0, .10 + .26 * s), (-.12 - .06 * s, 0, .10 + .26 * s)), tilt=.16 * s, blink=lt - 1.5)
        zi(T, t, z, (.46, -.30, 1.58, .3, .1), (-.48, -.32, 1.10, .9, .1), ease(seg(u, .05, .25)), yaw=.18, pitch=-.10, tilt=.06, brows=.6, blink=lt - 1.9)
        dolly(u, (.50, -1.35, 1.35), (-.05, -1.15, 1.45), (0, 2.9, 1.28), (.0, 2.9, 1.34), 22, (.04, -.04))
        return {}
    return anim
