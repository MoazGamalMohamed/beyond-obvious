"""FILM 21, scene 13: the road nobody takes.

Lines: (threads snap softly, one after the other) 0 B Ziad! His small veins are vanishing! Who wipes them out? | 1 Z nobody. If a strong river runs through a vein, it grows | 2 B and if nobody passes through it? | 3 Z it shrinks... then vanishes | 4 B so he did not CHOOSE the best road! | 5 Z yes! He built all the roads, then left what is of no use. This is the secret! (dong: twenty six) |
6 B twenty six hours! Put the map of the engineers over it! | 7 Z the length of the two networks is close! And his ways are short like theirs | 8 B they studied for years... and he ate oats! | 9 Z but the engineers beat him in one thing: if a line is cut, their network stays stronger | 10 B so I need both. I shall call them! | 11 Z and where are they now? | 12 B still under my window. This floor is high!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Science 2010"), (3, 3, "Science 2010"), (7, 7, "Science 2010"), (9, 9, "Science 2010")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_snap)), dict(t0=w(0) - .3, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_river)), dict(t0=w(2) - .3, f=live(s_empty)), dict(t0=w(3) - .3, f=live(s_shrink)), dict(t0=w(4) - .3, f=live(s_choose)), dict(t0=w(5) - .3, f=live(s_allroads)),
            dict(t0=w(6) - .3, f=live(s_overlay)), dict(t0=w(7) - .3, f=live(s_alike)), dict(t0=w(8) - .3, f=live(s_scrolls)), dict(t0=w(9) - .3, f=live(s_cut)), dict(t0=w(10) - .3, f=live(s_both)), dict(t0=w(11) - .3, f=live(s_where)), dict(t0=w(12) - .3, f=live(s_under))]


def s_snap(S, T):
    """The sheet is gone; between the thick veins a net of thin threads; close over the ground: a thread pales, thins, snaps, both ends curl back; then the next, and the next."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((.16, .20), 11.), 11.)
    q = random.Random(4)
    ST = []
    for i in range(9):
        x, y, a, L_ = q.uniform(-1.0, 1.0), q.uniform(-.5, 1.7), q.uniform(-.9, .9), q.uniform(.45, .8)
        d = Vector((math.cos(a), math.sin(a), 0)) * L_
        c = Vector((x, y, .06))
        ST.append([K.tube("st", [(0, 0, 0)] * 5, .020, Y.SLIME(), None, [1.5, 1, .7, .5, .35]) for _ in range(2)] + [c, d, .10 + .085 * i])
    A.key(1.4, (0, .4, .3))

    def anim(t, lt, u):
        D_.set(lerp(16.6, 18.6, u), t)
        for a, b_, c, d, t0 in ST:
            th = 1 - .7 * seg(u, t0 - .25, t0)
            k = 1 - (1 - seg(u, t0, t0 + .10)) ** 3
            for o, s in ((a, -1), (b_, 1)):
                o.data.bevel_depth = .020 * th * (1 - seg(u, t0 + .20, t0 + .42)) + 1e-5
                p0 = c + d * s
                P = []
                for j in range(5):
                    f = j / 4
                    p = p0.lerp(c, f)
                    cr = k * f
                    P.append(p + d * s * .45 * cr * f + Vector((.03 * math.sin(j * 2 + lt * 9) * cr, 0, .16 * math.sin(PI * f) * k + .02 * math.sin(PI * f))))
                A.pts(o, P)
        cam((lerp(-1.3, .6, ease(u)), lerp(-1.6, -1.2, u), lerp(.42, .85, u)), (lerp(-.1, .15, u), .55, lerp(.10, .05, u)), 24, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_who(S, T):
    """His small veins are vanishing! Who wipes them out? Burghi holds on to a thread with both claws; it pulls itself out of his hands like a noodle; he looks under the flake for the culprit with an eraser."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((-.18, .12), 11.), 11.)
    b = Y.burghi()
    TH = K.tube("th", [(0, 0, 0)] * 6, .022, Y.SLIME(), None, [1.6, 1.1, .9, .8, .7, .5])
    A.key(1.4, (0, .4, .9))

    def anim(t, lt, u):
        D_.set(lerp(17.4, 18.6, u), t)
        k = ease(seg(u, .46, .58))
        s = math.sin(lt * 13) * (1 - k)
        tn = .06 * math.sin(lt * 9) * (1 - k)
        bu(T, t, lt, b, .30 - tn, .45, lerp(-.75, .05, k), z=.05, look=(lerp(-.4, .7 * math.sin(lt * 4), k), lerp(-.3, -.5, k)), wide=1, brow=lerp(-1, .8, k), tilt=lerp(.16, .05, k), arms=(lerp(1.35, 2.0, k), lerp(1.35, 2.0, k)), shake=.5, blink=lt - 2.6)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        e_ = Vector(h).lerp(Vector((-1.4, 1.2, .08)), 1 - (1 - seg(u, .50, .72)) ** 2) + Vector((0, 0, .5 * math.sin(PI * seg(u, .50, .72))))
        a = Vector((-1.7, 1.3, .06))
        A.pts(TH, [a.lerp(e_, f) + Vector((0, .02 * s, -.22 * math.sin(PI * f) * (1 - .8 * (1 - k)) * f + .012 * s * math.sin(PI * f))) for f in (0, .2, .4, .6, .8, 1)])
        cam((lerp(-1.0, .6, ease(u)), lerp(-2.1, -1.8, u), lerp(.80, 1.15, u)), (lerp(-.05, .20, u), .45, lerp(.78, .86, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


class Tubes:
    """Two glass-clear yellow veins one over the other from left to right: the upper with a river of golden grains, the lower almost empty. set(t, big, small): their radii."""

    def __init__(self, y=1.6, za=1.75, zb=.62, L_=3.4):
        self.m = K.pbr("y_tub", (1, .52, .05), .06, coat=1., alpha=.26, emit=(1, .46, .04), es=.05)
        n, j = 90, 40
        self.x, self.a = np.linspace(-L_, L_, n), np.arange(j) * 2 * PI / j
        f = [(i * j + k, i * j + (k + 1) % j, (i + 1) * j + (k + 1) % j, (i + 1) * j + k) for i in range(n - 1) for k in range(j)]
        self.O = [K.mesh("tub", np.zeros((n * j, 3)), f, self.m, None) for _ in range(2)]
        self.y, self.z, self.L = y, (za, zb), L_
        g = np.random.default_rng(3)
        self.q = g.random((520, 4))
        self.D = W.Dots(520, (1, .62, .16), 1.6, "tg")
        self.q2 = g.random((7, 4))
        self.D2 = W.Dots(7, (1, .62, .16), 1.2, "tg2")

    def ax(self, x, i, t):
        return self.y + .10 * np.sin(x * .8 + i * 2), self.z[i] + .07 * np.sin(x * 1.1 + i + .4 * t)

    def set(self, t, big, small, gap=0.):
        for i, (o, r) in enumerate(zip(self.O, (big, small))):
            cy, cz = self.ax(self.x, i, t)
            rr = r * (1 + (.09 if i == 0 else .03) * np.sin(self.x * 2.4 - t * 4))
            if i == 1:
                rr = rr * (1 - gap * np.exp(-(self.x / (.25 + 1.6 * gap)) ** 2)) * (1 - .25 * np.sin(self.x * 5) * (1 - r / .4))
                rr = np.maximum(rr, 1e-4)
            o.hide_render = r < .004
            P = np.stack([np.repeat(self.x[:, None], len(self.a), 1), cy[:, None] + rr[:, None] * np.cos(self.a)[None], cz[:, None] + rr[:, None] * np.sin(self.a)[None]], -1)
            A.put(o, P.reshape(-1, 3))
        q = self.q
        sp = 1.5 * (1 - .75 * q[:, 1] ** 1.0)
        x = ((q[:, 0] * 2 * self.L + t * sp) % (2 * self.L)) - self.L
        cy, cz = self.ax(x, 0, t)
        a, r = q[:, 2] * 2 * PI + .4 * t, big * .86 * q[:, 1] ** .5
        self.D.set(np.column_stack([x, cy + r * np.cos(a), cz + r * np.sin(a)]), .012 + .022 * q[:, 3])
        q = self.q2
        x = ((q[:, 0] * 2 * self.L + t * .18) % (2 * self.L)) - self.L
        cy, cz = self.ax(x, 1, t)
        self.D2.set(np.column_stack([x, cy, cz - small * .4]), .012 * (small > .06) + 1e-6)


def s_river(S, T):
    """Nobody. If a strong river runs through a vein, it grows. Two clear veins cross the dark; in the upper a river of golden grains roars by; it swells and swells; Ziad stands before it, his hair blows, his hand on the warm wall."""
    A.air("plain", .8)
    A.ground((50, 50), 10, .012, 3, Y.AGAR())
    TB = Tubes(1.6, 1.55, .45)
    z = Y.ziad((0, 0, 0), 0)
    K.light("AREA", (0, 3.2, 1.6), 90, (1, .60, .22), 2.6, (0, 0, 1.4)).visible_glossy = False
    A.key(1.25, (0, .6, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 2.6)
        TB.set(t, lerp(.24, .66, ease(seg(u, .10, .90))), .13)
        z.location, z.rotation_euler = (-.30, .35, 0), (0, 0, .20)
        k = ease(seg(u, .10, .28))
        zi(T, t, z, (lerp(.26, .52, k), lerp(-.26, .30, k), lerp(1.04, 1.40, k) + .02 * g, lerp(.1, -.6, k), lerp(.2, -.2, k)), (-.30, -.26, 1.06 + .03 * g, .1, .1), 1, yaw=.25 * math.sin(lt * .8), pitch=.02, brows=.7, blink=lt - 1.8)
        cam((lerp(-1.4, .7, ease(u)), lerp(-2.6, -2.2, u), lerp(1.1, 1.45, u)), (lerp(-.05, .05, u), 1., lerp(1.15, 1.22, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_empty(S, T):
    """And if nobody passes through it? Burghi sits as the only passenger in a wide, empty yellow tunnel on a small bench with a suitcase; one dry leaf rolls by."""
    V_ = Y.Vein(3.0, grains=26, lamps=5)
    b = Y.burghi()
    h0 = V_.h(0., 1.0, 0.)
    Y.boxes("bn", [(.55, 1.45, h0 + .40, .62, .20, .025), (.55, 1.64, h0 + .74, .62, .02, .12), (.02, 1.45, h0 + .18, .03, .18, .20), (1.08, 1.45, h0 + .18, .03, .18, .20)], Y.WALN(), None, 0, 1, .012)
    SC = K.empty("sc", (-.62, 1.0, h0 + .20))
    K.prim("cube", "sc", Y.RUST(), SC, scale=(.26, .10, .18), size=2, bevel=.03)
    K.tube("sc", [(-.08, 0, .18), (-.06, 0, .25), (.06, 0, .25), (.08, 0, .18)], .014, Y.GOLD(), SC)
    for x in (-.15, .15):
        K.prim("cube", "sc", Y.GOLD(), SC, loc=(x, -.004, 0), scale=(.022, .102, .183), size=2, bevel=.006)
    c = .10
    LF = K.mesh("lf", [(-c, 0, 0), (-.3 * c, .55 * c, .03), (.4 * c, .5 * c, .02), (c, 0, 0), (.4 * c, -.5 * c, .02), (-.3 * c, -.55 * c, .03)], [(0, 1, 2, 3, 4, 5)], mat("y_lf0", (.36, .13, .025), .7, sss=.2), None)
    LF.modifiers.new("s", "SOLIDIFY").thickness = .005

    def anim(t, lt, u):
        V_.set(t * .12, 0, .3)
        s = math.sin(lt * 2.4)
        x = lerp(-1.9, 1.7, u)
        LF.location = (x, .55, h0 + .13 + .16 * abs(math.sin(lt * 5)))
        LF.rotation_euler = (lt * 2, lt * 6, .4)
        bu(T, t, lt, b, .45, 1.35, -.15, z=h0 + .30, look=(clamp((x - .45) * .8), -.35), wide=.4, brow=.8, tilt=.08 * s, arms=(.8, .9), blink=lt - 1.2)
        cam((lerp(-1.1, .5, ease(u)), lerp(-1.9, -1.5, u), h0 + lerp(.75, 1.2, u)), (.12, 1.2, h0 + lerp(.85, .98, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def clamp(x):
    return max(-1., min(1., x))


def s_shrink(S, T):
    """It shrinks... then vanishes. The same two veins from the other side: the lower grows thin as a finger, as a thread, tears in the middle; both ends draw out of the picture, while the upper glows and swells; Ziad crouches, looks after the last drop."""
    A.air("plain", .8)
    A.ground((50, 50), 10, .012, 3, Y.AGAR())
    TB = Tubes(1.3, 2.05, .85)
    z = Y.ziad((0, 0, 0), 0)
    DR = K.prim("uv_sphere", "dr", Y.SLIME(), None, segments=30, ring_count=18)
    K.light("AREA", (0, 3.2, 1.6), 90, (1, .60, .22), 2.6, (0, 0, 1.4)).visible_glossy = False
    A.key(1.25, (0, .6, 1.1))

    def anim(t, lt, u):
        g = math.sin(lt * 2.6)
        k = ease(seg(u, .05, .55))
        gp = ease(seg(u, .55, .90))
        TB.set(t, lerp(.50, .62, u), lerp(.26, .035, k) * (1 - seg(u, .80, 1.)), gp)
        f = seg(u, .60, .74)
        DR.hide_render = not 0 < f < 1
        DR.location, DR.scale = (.05, 1.25, lerp(.80, .03, f * f)), (.028, .028, .040)
        z.location, z.rotation_euler = (.85, .55, 0), (0, 0, -.45)
        zi(T, t, z, (.28, -.26, 1.04 + .02 * g, .1, .2), (lerp(-.26, -.42, k), lerp(-.26, -.36, k), lerp(1.04, .96, k), .3, .3), 1, yaw=-.30, pitch=.26, brows=.3, blink=lt - 1.2)
        cam((lerp(1.1, -.7, ease(u)), lerp(-2.4, -2.1, u), lerp(1.35, 1.0, u)), (.12, .95, lerp(1.22, 1.12, u)), 22, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_choose(S, T):
    """So he did not CHOOSE the best road! Burghi on the greatest flake, where all veins meet; he turns once round himself with stretched arm like a compass needle; stops; lights come on in his eyes."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((.0, -.04), 11.), 11.)
    LP = Y.Lamps(D_)
    b = Y.burghi()
    A.key(1.4, (0, .4, .9))

    def anim(t, lt, u):
        D_.set(20.5, t)
        LP.on(26, t)
        k = ease(seg(u, .02, .52))
        s = math.sin(lt * 4)
        e = seg(u, .54, .60)
        bu(T, t, lt, b, .02, .42, lerp(-5.9, .05, k), z=.24, look=(0, lerp(-.2, .2, e)), wide=lerp(.1, 1, e), brow=lerp(-.6, 1, e), tilt=.07 * s * e, arms=(lerp(.6, 2.2, e), lerp(1.6, 2.2, e)), blink=lt - 2.4)
        cam((lerp(.8, -.6, ease(u)), lerp(-2.3, -2.0, u), lerp(1.9, 1.05, u)), (0, .4, lerp(.75, .98, u)), 23, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_allroads(S, T):
    """Yes! He built all the roads, then left what is of no use. This is the secret! The whole land from high above in one breath: first gold everywhere, then holes, threads, and at last a clear shining network with amber towns; the camera sinks to its heart."""
    A.air("plain", 1.)
    D_ = Y.Tokyo((0, 0, 0), 8.)
    LP = Y.Lamps(D_, r=.005)
    A.key(1.25, (0, 0, 0))

    def anim(t, lt, u):
        h = float(np.interp(u, [0, .10, .30, .50, .72, 1.], [9.5, 12.5, 14., 17., 21., 25.5]))
        D_.set(h, t)
        LP.on(h, t)
        k = ease(u)
        a = lerp(.30, -.12, k)
        R_ = lerp(14.0, 8.2, k)
        cam((R_ * math.sin(a) * .75, -.3 - R_ * math.cos(a) * .75, R_ * .92), (lerp(0, .3, k), lerp(.6, -.1, k), 0), 26, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_overlay(S, T):
    """Twenty six hours! Put the map of the engineers over it! The counter falls to twenty six; Burghi winds a crank; out of the dark above, a net of green light comes down on chains over the golden one; he ducks."""
    A.air("plain", 1.1)
    D_ = Y.Tokyo(Y.spot((.10, .02), 6.), 6.)
    LP = Y.Lamps(D_, r=.004)
    b = Y.burghi()
    CK = Y.Clock((1.55, 2.2, 1.0), 1.0, (26,))
    CR = K.empty("cr", (-.12, .16, .92))
    K.prim("cube", "cr", Y.GREEN(), None, loc=(-.12, .30, .45), scale=(.09, .09, .45), size=2, bevel=.02)
    K.prim("cylinder", "cr", Y.GOLD(), CR, rot=(PI / 2, 0, 0), radius=.13, depth=.03, vertices=50)
    K.prim("cylinder", "cr", Y.GOLD(), CR, loc=(.10, -.07, 0), rot=(PI / 2, 0, 0), radius=.018, depth=.14, vertices=24)
    A.key(1.35, (0, .4, 1.))
    CH = [K.tube("ch", [(x, y, 0), (x, y, 6), (x, y, 12)], .012, Y.STEEL()) for x, y in ((-3, 1), (3, 1), (-3, 5), (3, 5))]

    def anim(t, lt, u):
        D_.set(26., t)
        LP.on(26, t)
        CK.set(26)
        k = seg(u, .08, .90)
        D_.rail(max(.001, .30 + .30 * ease(k)))
        for o in CH:
            o.location.z = D_.RL.location.z
        CR.rotation_euler.y = lt * 5
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.62, .42, .40, z=.04, look=(lerp(.5, .3, u), lerp(.6, .2, k)), wide=.7, brow=.6, tilt=.06 * s, arms=(.8, 1.15 + .22 * s), blink=lt - 1.6)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.0, -3.5, u), lerp(.75, 1.35, u)), (lerp(-.35, .1, u), .7, lerp(1.0, 1.28, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_alike(S, T):
    """The length of the two networks is close! And his ways are short like theirs. From above: the green net sinks the last hand's breadth, green over gold, line by line nearly the same; the picture turns slowly."""
    A.air("plain", 1.)
    D_ = Y.Tokyo((0, 0, 0), 8.)
    LP = Y.Lamps(D_, r=.005)
    A.key(1.2, (0, 0, 0))

    def anim(t, lt, u):
        D_.set(26., t)
        LP.on(26, t)
        D_.rail(lerp(.55, 1.0, ease(seg(u, .0, .42))))
        k = ease(u)
        a = lerp(-.35, .22, k)
        R_ = lerp(9.5, 13.2, k)
        cam((R_ * .70 * math.sin(a), -.2 - R_ * .70 * math.cos(a), R_ * lerp(.70, .98, k)), (.1, lerp(.2, -.1, k), lerp(.6, 0, k)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def engineer(loc, rot=0., i=0, s=1.):
    m = A.Man(loc, rot, ((.40, .30, .14), (.10, .24, .17), (.34, .15, .06))[i % 3], ((.52, .27, .14), (.30, .14, .07), (.60, .34, .19))[i % 3], None, (None, (.40, .36, .28), (.12, .05, .02))[i % 3], True, s=s, pants=(.08, .06, .035))
    K.prim("uv_sphere", "vs", K.pbr("y_vis", (.10, .80, .30), .1, coat=1., alpha=.6), m.H, loc=(0, -.155, .245), rot=(.35, 0, 0), scale=(.150, .100, .010), segments=40, ring_count=12)
    K.prim("torus", "vs", Y.INK(), m.H, loc=(0, .01, .25), scale=(1, .98, .8), major_radius=.160, minor_radius=.012, major_segments=60)
    K.tube("vs", [(.14, -.05, .19), (.165, -.10, .20), (.17, -.19, .22)], .008, Y.SAFF(), m.H)
    return m


def s_scrolls(S, T):
    """They studied for years... and he ate oats! Left a mountain of rolled plans out of which three engineers with green eyeshades look, dizzy; right, on a cushion, the drop with a napkin and a spoon; Burghi in between weighs them with his hands."""
    Y.office(1., map_=False, window=False, desk=False, clock=None, tgt=(0, .8, 1.))
    q = random.Random(6)
    for i in range(110):
        r = q.uniform(0, 1.05)
        a = q.uniform(0, 6.28)
        zz = .06 + max(0, .95 * (1 - r / 1.05)) * q.uniform(.7, 1)
        K.prim("cylinder", "ro", (Y.PAPER, Y.PAPER, Y.SAFF, Y.GREEN)[q.randrange(4)]() if i % 7 == 0 else Y.PAPER(), None, loc=(-1.25 + r * math.cos(a), 1.55 + .75 * r * math.sin(a), zz), rot=(PI / 2 + q.uniform(-.5, .5), q.uniform(-.4, .4), q.uniform(0, 6.28)), radius=q.uniform(.030, .050), depth=q.uniform(.5, .85), vertices=24)
    M_ = [engineer((-1.62, 1.75, -.35), .25, 0), engineer((-1.18, 1.95, .0), .1, 1), engineer((-.80, 1.72, -.42), -.05, 2)]
    B = Y.Blob((1.02, 1.05, .22), None, False, 5, 2)
    K.prim("uv_sphere", "cu", Y.RUST(), None, loc=(1.02, 1.05, .12), scale=(.44, .38, .13), segments=60, ring_count=30)
    NP = K.empty("np", (0, 0, 0), B.E)
    K.mesh("np", [(-.10, 0, .03), (.10, 0, .03), (.12, -.03, -.09), (0, -.045, -.20), (-.12, -.03, -.09)], [(0, 1, 2, 3, 4)], A.CREAM(), NP, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .010
    BW = Y.bowl(None, (.55, .80, .0), .20, .12)
    for i in range(12):
        Y.oat(None, (.55 + q.uniform(-.10, .10), .80 + q.uniform(-.10, .10), .10 + .02 * (i % 3)), .05, i)
    FO = Y.oat(None, (0, 0, 0), .05, 3)
    b = Y.burghi()

    def anim(t, lt, u):
        g = math.sin(lt * 5)
        for i, m in enumerate(M_):
            m.H.rotation_euler = (.10 * math.sin(lt * 2 + i), .16 * math.sin(lt * 1.6 + i * 2), .3 + .2 * math.sin(lt + i))
            m.look(.5 * math.sin(lt * 3 + i * 2), .5 * math.cos(lt * 3 + i * 2), .75 if (lt + i * .6) % 2.2 > .15 else .1, .2)
        k = (lt * .9) % 1
        tp = Vector((lerp(-.34, -.04, ease(min(1, k * 1.6))), -.16, .30 + .28 * math.sin(PI * min(1, k * 1.6))))
        B.set(t, .24, .40 + .03 * math.sin(k * 6.28), (-.03, 0), (tuple(tp), (.25, -.08, .30 + .03 * g)), .10, pw=3.)
        FO.location = B.E.location + tp + Vector((0, -.05, .05))
        FO.hide_render = k > .62
        c = B.o.data.vertices[int(B.J * .55) * B.N + 3 * B.N // 4].co
        NP.location = (c.x, c.y - .02, c.z)
        s = math.sin(lt * 2.2)
        bu(T, t, lt, b, .02, 1.45, .12 * s, z=.06, look=(-.7 * s, -.2), wide=.6, brow=.7, tilt=.12 * s, arms=(1.35 + .3 * s, 1.35 - .3 * s), blink=lt - 1.7)
        cam((lerp(-1.1, .5, ease(u)), lerp(-1.9, -1.7, u), lerp(1.2, 1.45, u)), (lerp(-.35, .02, ease(u)), 1.3, lerp(.92, .90, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_cut(S, T):
    """The engineers beat him in one thing: if a line is cut, their network stays stronger. Two small nets on two boards: gold like a tree, green with rings; Ziad cuts one line in each with big scissors: in the gold one three towns go dark, in the green one the light runs round the other way and all stay lit."""
    A.air("plain", 1.)
    A.ground((50, 50), 10, .012, 3, Y.AGAR())
    N_ = [(0, 0), (.42, .20), (.75, .46), (.80, -.05), (-.40, .30), (-.72, .52), (-.45, -.30), (-.05, -.50), (.42, -.42), (.05, .52)]
    TREE = [(0, 1), (1, 2), (1, 3), (0, 4), (4, 5), (0, 6), (6, 7), (7, 8), (4, 9)]
    LOOP = TREE + [(9, 2), (3, 8), (5, 6), (0, 7)]
    BD = []
    for sd, ed, m, nm in ((-1, TREE, Y.SLIME(), "g"), (1, LOOP, K.pbr("y_ra", (.02, .46, .20), .35, emit=(.03, 1, .36), es=.42), "r")):
        E = K.empty("bd", (sd * 1.14, 1.45, 1.32))
        E.rotation_euler = (-.18, 0, -sd * .20)
        X = 1 if sd < 0 else -1
        K.prim("cube", "bd", Y.INK(), E, loc=(0, .04, 0), scale=(.94, .02, .70), size=2, bevel=.02)
        A.frame([(-.94, 0, -.70), (.94, 0, -.70), (.94, 0, .70), (-.94, 0, .70), (-.94, 0, -.70)], .026, Y.GOLD(), E)
        for i in (-.6, .6):
            K.prim("cylinder", "bd", Y.WALN(), E, loc=(i, .10, -1.0), rot=(-.12, 0, 0), radius=.028, depth=.90, vertices=20)
        TU, LA = {}, []
        for a, b_ in ed:
            p, q = Vector((X * N_[a][0], -.03, N_[a][1])), Vector((X * N_[b_][0], -.03, N_[b_][1]))
            c = (p + q) / 2 + Vector((.02, 0, .03)) * (1 if nm == "g" else 0)
            TU[(a, b_)] = (K.tube("nt", [p, p.lerp(c, .6), p.lerp(c, 1.)], .022 if nm == "g" else .014, m, E), K.tube("nt", [q, q.lerp(c, .6), q.lerp(c, 1.)], .022 if nm == "g" else .014, m, E), p, q, c)
        for i, (x, zz) in enumerate(N_):
            mm = K.pbr("y_nl%s%d" % (nm, i), (.60, .34, .10), .3, emit=(1, .56, .12), es=1.2)
            K.prim("uv_sphere", "nl", mm, E, loc=(X * x, -.05, zz), radius=.052 if i else .075, segments=26, ring_count=16)
            LA.append(mm)
        BD.append((E, TU, LA))
    z = Y.ziad((0, 0, 0), 0)
    SCS = []
    for _ in range(2):
        SC = K.empty("sc", (0, 0, 0))
        BLD = []
        for s_ in (-1, 1):
            H = K.empty("sh", (0, 0, 0), SC)
            K.mesh("sc", [(-.016, 0, 0), (.016, 0, 0), (.004, 0, .24)], [(0, 1, 2)], Y.STEEL(), H, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
            K.prim("torus", "sc", Y.RUST(), H, loc=(-s_ * .045, 0, -.13), rot=(PI / 2, 0, 0), scale=(.8, 1.2, 1), major_radius=.045, minor_radius=.011, major_segments=40)
            K.tube("sc", [(0, 0, 0), (-s_ * .012, 0, -.05), (-s_ * .03, 0, -.09)], .010, Y.RUST(), H)
            BLD.append((H, s_))
        SCS.append((SC, BLD))
    n = 46
    qq = np.random.default_rng(4).random(n)
    DU = W.Dots(n, (.60, 1, .70), 3., "du")
    A.key(1.3, (0, 1., 1.2))
    dark = {2, 1, 3}

    def anim(t, lt, u):
        c1, c2 = .46, .74
        for j, ((E, TU, LA), c) in enumerate(zip(BD, (c1, c2))):
            a, b_, p, q, m = TU[(0, 1)]
            g = ease(seg(u, c, c + .05))
            for o, e_ in ((a, p), (b_, q)):
                f = 1 - .55 * g
                dr = Vector((0, 0, -.10 * g))
                A.pts(o, [e_, e_.lerp(m, .6 * f) + dr * .3, e_.lerp(m, f) + dr])
            for i, mm in enumerate(LA):
                off = j == 0 and i in dark and u > c + .03 + .02 * (i != 1)
                fl = j == 1 and i in dark and c + .02 < u < c + .07 and int(lt * 14) % 2
                mm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .0 if off or fl else 1.2
        E = BD[1][0]
        way = [N_[i] for i in (0, 7, 8, 3, 1, 2)]
        f = (qq * 1 + lt * .55) % 1
        P = W.line(np.array([(-x, -.075, zz) for x, zz in way]), f)
        M_ = E.matrix_world
        DU.set([tuple(M_ @ Vector(p)) for p in P], .012 * (u > c2 + .05) + 1e-6)
        mid = [BD[j][0].matrix_world @ BD[j][1][(0, 1)][4] for j in (0, 1)]
        w_ = ease(seg(u, .52, .66))
        z.location, z.rotation_euler = (lerp(-.22, .22, w_), .92, 0), (0, 0, 0)
        HN = []
        for j, (c, sg) in enumerate(((c1, -1), (c2, 1))):
            k = ease(seg(u, c - .22, c - .06)) * (1 - ease(seg(u, c + .06, c + .16)))
            rest = Vector((sg * .32, -.38, 1.12))
            p = mid[j] + Vector((0, -.12, -.20)) - Vector(z.location)
            h = rest.lerp(p, k)
            HN.append(h)
            SC, BLD = SCS[j]
            SC.location, SC.rotation_euler = Vector(z.location) + h + Vector((0, -.03, .10)), (-.1, 0, 0)
            op = .32 * (1 - math.sin(PI * seg(u, c - .05, c + .05)))
            for H, s_ in BLD:
                H.rotation_euler.y = s_ * op
        zi(T, t, z, (HN[1].x, HN[1].y, HN[1].z, -.4, .8), (HN[0].x, HN[0].y, HN[0].z, -.4, .8), 1, yaw=lerp(-.40, .40, w_), pitch=.02, brows=.5, blink=lt - 2.6)
        cam((lerp(-1.1, .9, ease(u)), lerp(-2.6, -2.9, u), lerp(1.35, 1.5, u)), (lerp(-.35, .35, ease(seg(u, .3, .75))), 1.2, lerp(1.22, 1.20, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_both(S, T):
    """So I need both. I shall call them! Burghi at the old telephone, the receiver upside down at his ear light, a green plan in one arm and the drop in the other, cheek to cheek."""
    Y.office(1., map_=True, window=True, clock=None, tgt=(0, .6, 1.2))
    b = Y.burghi()
    B = Y.Blob((.42, .92, .80), None, True, 5, 2)
    PH = K.empty("ph", (-.62, .30, .80))
    V.lathe("ph", [(0, 0), (.15, 0), (.15, .02), (.09, .10), (.05, .13), (0, .13)], Y.INK(), PH, n=50)
    K.prim("cylinder", "ph", Y.GOLD(), PH, loc=(0, -.105, .065), rot=(1.0, 0, 0), radius=.055, depth=.012, vertices=40)
    RC = K.empty("rc", (0, 0, 0))
    K.tube("rc", [(0, 0, -.13), (.05, 0, -.07), (.06, 0, 0), (.05, 0, .07), (0, 0, .13)], .022, Y.INK(), RC)
    for s_ in (-1, 1):
        K.prim("cylinder", "rc", Y.GOLD(), RC, loc=(-.02, 0, s_ * .135), rot=(0, PI / 2 + s_ * .4, 0), radius=.045, depth=.045, vertices=40, bevel=.01)
    CB = K.tube("cb", [(0, 0, 0)] * 4, .010, Y.INK())
    RO = K.prim("cylinder", "ro", Y.GREEN(), None, radius=.05, depth=.75, vertices=30)

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        q = .010 * math.sin(lt * 40) * (u < .3)
        bu(T, t, lt, b, -.12, 1.02, .08 * s, z=.30, look=(lerp(.7, -.6, seg(u, .45, .55)), lerp(-.2, .1, seg(u, .45, .55))), wide=.5, brow=.9, tilt=.12 + .04 * s, arms=(2.15, 1.35), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        RC.location, RC.rotation_euler = h + Vector((.02, -.05, .05)), (0, .35, 0)
        A.pts(CB, [(-.55, .34, .86), (-.75, .30, .95 + .03 * s), (h.x - .10, h.y - .10, h.z - .32), tuple(h + Vector((-.03, -.05, -.10)))])
        PH.location.x = -.62 + q
        h2 = bpy.data.objects["b_hand.1"].matrix_world.translation
        RO.location, RO.rotation_euler = h2 + Vector((.02, .02, .10)), (.2, .5, 0)
        B.set(t, .22, .52 + .03 * s, (-.12, 0), ((-.30, -.10, .62 + .03 * s), (.22, -.10, .30)), .10, pw=3.)
        cam((lerp(1.0, -.6, ease(u)), lerp(-1.3, -1.1, u), lerp(1.3, 1.6, u)), (.0, .8, lerp(1.22, 1.30, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_where(S, T):
    """And where are they now? Ziad looks into an empty paper basket, behind a curtain of plans, then at the open window: a paper rope is tied to its frame and moves."""
    Y.office(1., map_=False, window=True, clock=None, desk=False, tgt=(0, 1.2, 1.2))
    z = Y.ziad((0, 0, 0), 0)
    RP = K.tube("rp", [(0, 0, 0)] * 4, .035, Y.PAPER())
    K.prim("cube", "ct", Y.WALN(), None, loc=(.95, 2.35, .30), scale=(.16, .16, .30), size=2, bevel=.02)

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        k = ease(seg(u, .45, .65))
        A.pts(RP, [(.95, 2.30, .55), (1.25, 2.55, .85 + .03 * s), (1.6, 2.95, 1.42 + .04 * s), (1.85, 3.15, 1.38)])
        z.location, z.rotation_euler = (lerp(-.25, .15, k), 1.35, 0), (0, 0, lerp(-.25, .9, k))
        g = math.sin(lt * 2.6)
        zi(T, t, z, (lerp(.36, .40, k), lerp(-.28, -.30, k), lerp(1.12, 1.18, k) + .04 * g, .3, -.4), (-.34, -.28, 1.12 + .04 * g, .3, -.4), 1, yaw=lerp(-.4, .45, k), pitch=.0, brows=.8, blink=lt - 1.)
        cam((lerp(-1.2, -.3, ease(u)), lerp(-1.3, -1.0, u), lerp(1.45, 1.55, u)), (lerp(-.10, .55, ease(u)), 1.7, lerp(1.25, 1.28, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_under(S, T):
    """Still under my window. This floor is high! Outside at night: far below the lit window the paper rope swings, and on it, one below the other, hang three engineers with green eyeshades; one drinks tea; Burghi waves from above."""
    A.air("plain", 1.5)
    w_ = mat("y_br", (.30, .115, .050), .85, bump=.5, bscale=12)
    B_ = []
    for j in range(66):
        for i in range(-13, 14):
            x, zz = i * .30 + (j % 2) * .15, 3.6 - j * .12
            if abs(x) < .92 and .95 < zz < 2.75:
                continue
            B_.append((x, 1.2, zz, .142, .06, .052))
    Y.boxes("bk", B_, w_, None, .012, 5, .008)
    K.prim("cube", "in", K.pbr("y_in", (1, .60, .22), .6, emit=(1, .48, .12), es=.9), None, loc=(0, 3.0, 1.8), scale=(2.2, .02, 1.6), size=2)
    A.frame([(-.80, 1.12, 1.0), (.80, 1.12, 1.0), (.80, 1.12, 2.70), (-.80, 1.12, 2.70), (-.80, 1.12, 1.0)], .05, Y.GOLD())
    K.prim("cube", "sl", A.CREAM(), None, loc=(0, 1.05, .92), scale=(.98, .20, .05), size=2, bevel=.015)
    b = Y.burghi()
    RP = K.tube("rp", [(0, 0, 0)] * 6, .038, Y.PAPER())
    M_ = [engineer((0, 0, 0), 0, i, .80) for i in range(3)]
    TC = K.empty("tc", (0, 0, 0))
    V.lathe("tc", [(0, 0), (.04, 0), (.065, .06), (.058, .06), (.035, .01), (0, .01)], A.CREAM(), TC, n=40)
    A.key(1.35, (0, .7, .2))
    K.light("POINT", (-.8, -.6, -1.0), 60, (1, .70, .34), .2)

    def anim(t, lt, u):
        sw = .10 * math.sin(lt * 2.2)
        P = [Vector((.42 + sw * f ** 1.5 * 1.5, .92 - .06 * min(1, f), 1.0 - 1.0 * f)) for f in (0, .5, 1.4, 2.4, 3.4, 4.2)]
        A.pts(RP, P)
        for i, m in enumerate(M_):
            f = 1.55 + 1.02 * i
            x = .42 + sw * f ** 1.5 * 1.5
            m.E.location = (x, .70, 1.0 - f - .62)
            m.E.rotation_euler = (0, .10 * math.sin(lt * 2.2 + .5), .35 * (-1) ** i)
            iv = Matrix.Translation(m.E.location) @ m.E.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((.8, .8, .8, 1))
            iv = iv.inverted()
            m.arm(1, tuple(iv @ Vector((x + .02, .88, 1.0 - f + .78))))
            if i != 1:
                m.arm(-1, tuple(iv @ Vector((x - .02, .88, 1.0 - f + .62))))
            else:
                sp = max(0, math.sin(lt * 2.4))
                q = Vector((-.10, -.30, 1.20 + .18 * sp))
                m.arm(-1, tuple(q))
                TC.location = iv.inverted() @ (q + Vector((0, -.03, .03)))
                TC.rotation_euler = (.6 * sp, 0, 0)
            m.look(.3 * math.sin(lt * 2 + i), lerp(-.6, .9, seg(u, .3, .45)) if i != 1 else 0, 1, .2)
            m.H.rotation_euler.x = -.25 * seg(u, .3, .45) * (i != 1)
        s = math.sin(lt * 6)
        bu(T, t, lt, b, -.22, .98, .10, z=.92, look=(.3, -.9), wide=.5, brow=.7, nod=.36, tilt=.08 * s, arms=(1.0, 2.0 + .25 * s), blink=lt - 1.3)
        k = ease(seg(u, .12, .85))
        cam((lerp(-.9, .7, k), lerp(-2.6, -4.4, k), lerp(1.9, -.2, k)), (lerp(.0, .22, k), 1., lerp(1.75, -.10, k)), lerp(22, 24, u), roll=lerp(-.07, .05, u))
        return {}
    return anim
