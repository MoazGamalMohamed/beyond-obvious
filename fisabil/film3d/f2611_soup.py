"""FILM 26, scene 11: supper. Burghi stops, the soup does not: slip, slop. A fjord is a soup bowl almost three kilometres wide, and one swing takes a minute and a half."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import lost as O
    import neigh as G
    import island as N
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
SOURCES = [(5, 5, "Quanta Magazine"), (7, 7, "Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_walk)), dict(t0=w(1) - .3, f=live(s_stop)), dict(t0=e(1) + .15, f=live(s_macro)), dict(t0=w(2) - .3, f=live(s_shoe)), dict(t0=w(3) - .3, f=live(s_still)), dict(t0=w(4) - .3, f=live(s_stub)),
            dict(t0=w(5) - .3, f=live(s_bowl)), dict(t0=w(6) - .3, f=live(s_swing)), dict(t0=w(7) - .3, f=live(s_clock)), dict(t0=g(7, .62), f=live(s_needles)), dict(t0=w(8) - .3, f=live(s_aha))]


def slosh(t, t0=0., a=.045, w_=5.2, d=.0):
    return a * math.sin(w_ * t + t0) * math.exp(-d * t)


def soup(s=1., spoon=True):
    E, L_ = G.bowl((0, 0, 0), s, None, spoon=spoon)
    C_ = G.Crumbs(L_, E, 17, 3)

    def f(t, tilt):
        L_.set(t, tilt, .0008)
        C_.set(t, tilt)
    return E, f


class Drops:
    """Drops of soup that jump over the rim: set(t, c, k, side)."""

    def __init__(self, n=90, seed=2, r=.27):
        self.D = W.Dots(n, (.70, .25, .025), .12, "n_sdr")
        self.q, self.r = np.random.default_rng(seed).random((n, 5)), r

    def set(self, f, c, side=1., k=1., fall=.7):
        q = self.q
        g_ = np.clip(f * 1.4 - .4 * q[:, 0], 0, 1)
        a = (q[:, 1] - .5) * 1.5 + (0 if side > 0 else PI)
        r = self.r + (.25 + .35 * q[:, 2]) * g_
        z = c[2] + .18 + k * (.9 + .9 * q[:, 3]) * g_ * .45 - fall * 1.6 * g_ ** 2
        self.D.set(np.column_stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a), z]), np.where((g_ > 0) & (g_ < 1), .006 + .016 * q[:, 4] ** 2, 1e-5))


def s_walk(S, T):
    """I am hungry. I do not solve cases before the soup. He balances a full bowl through a long corridor between the doors, tongue out, step by step; slip, slop, over the rim."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.1, 2, pipe=8, lamps=((-1.8, .9, 2.7), (1.4, .9, 2.7)))
    for x, c, k in ((-2.3, (.012, .165, .085), "ice"), (.0, (.62, .33, .045), "volcano"), (2.3, (.30, .070, .018), "quake")):
        G.sign(G.Door((x, 2.5, 0), c, 1.).S, k)
    b = G.burghi()
    E, sp = soup(1.25)
    D = Drops()

    def anim(t, lt, u):
        f(t, .4)
        x = lerp(-1.15, .75, u)
        s = math.sin(5.2 * lt)
        bu(T, t, lt, b, x, .95, .55, z=.05 + .035 * abs(s), look=(.1, -.75), wide=.4, brow=.2, nod=.08, tilt=.05 * s, arms=(1.55, 1.55), blink=lt - 1.0)
        bpy.context.view_layer.update()
        m = (O.claw(-1) + O.claw(1)) / 2
        E.location, E.rotation_euler = m + Vector((.05, -.07, -.03)), (0, .05 * s, .55)
        sp(t, .070 * math.sin(5.2 * lt - .9))
        k = (5.2 * lt - .9 - PI / 2) / PI
        D.set((k % 1), E.location, 1 if int(k) % 2 == 0 else -1)
        cam((x + lerp(-.75, .35, u), lerp(-1.35, -1.05, u), lerp(1.25, 1.45, u)), (x + .06, .85, 1.02), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_stop(S, T):
    """Stop where you are! What is your soup doing? Ziad's arm like a barrier; Burghi freezes on the spot, wheel in the air; only the soup goes on."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.1, 2, pipe=8, lamps=((-1.8, .9, 2.7), (1.4, .9, 2.7)))
    G.sign(G.Door((1.6, 2.5, 0), (.30, .070, .018), 1.).S, "quake")
    b, z = G.burghi(), G.ziad()
    E, sp = soup(1.25)

    def anim(t, lt, u):
        f(t, .4)
        k = ease(seg(u, .0, .10))
        bu(T, t, lt, b, lerp(-.75, -.46, k), .90, .55, z=.05, look=(lerp(.1, .6, seg(u, .5, .6)), lerp(-.7, .3, seg(u, .5, .6))), wide=.8, brow=-.5, tilt=.10, arms=(1.55, 1.55), blink=lt - 1.3)
        bpy.context.view_layer.update()
        m = (O.claw(-1) + O.claw(1)) / 2
        E.location, E.rotation_euler = m + Vector((.05, -.07, -.03)), (0, 0, .55)
        sp(t, slosh(lt, 0, .075, 5.0, .12))
        z.location, z.rotation_euler = (.72, 1.0, 0), (0, 0, -.55)
        zi(T, t, z, None, (-.26, -.46, 1.36, .9, .9), 1, yaw=-.20, pitch=.12, brows=.7, lids=.2, blink=lt - .9)
        cam((lerp(.75, .05, u), lerp(-1.75, -1.45, u), lerp(1.55, 1.70, u)), (lerp(.12, -.02, u), .85, 1.10), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_macro(S, T):
    """Slip... slop... slip... slop. The bowl from the side, very near: the soup climbs up the right rim, stands, slides back, climbs up the left; carrots travel up and down with it."""
    A.air("night26", 1.1, (0, .5, .3))
    G.paper_((.30, .115, .030), 2.2, 14, 5.4, 5, 0)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .8, -.04), scale=(4, 1.2, .04), size=2, bevel=.01)
    E, sp = soup(1.6, False)
    E.location = (0, .5, 0)
    D = Drops(90, 3, .45)
    O.lamp((-.9, .9, 1.7), .9, 45)
    O.key(1.0, (0, .5, .3))

    def anim(t, lt, u):
        w_ = 3.6
        s = math.sin(w_ * lt)
        sp(t, .062 * s)
        k = (w_ * lt - PI / 2) / PI
        D.set(k % 1 if k > 0 else 0, (0, .5, .10), 1 if int(max(0, k)) % 2 == 0 else -1, .7, .5)
        cam((lerp(-.45, .40, u), lerp(-.70, -.58, u), lerp(.66, .58, u)), (0, .5, .20), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_shoe(S, T):
    """It goes to the right... it comes back to the left... then into my shoe! His pupils swing with the soup; at the end a gush over the rim on to the wheel."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.1, 2, pipe=8, lamps=((-1.8, .9, 2.7), (1.4, .9, 2.7)))
    b = G.burghi()
    E, sp = soup(1.25)
    D = Drops(220, 4, .30)
    PD = K.prim("cylinder", "pd", K.pbr("n_sou", (.62, .245, .035), .10, coat=1., bump=.15, bscale=12), None, loc=(-.10, .52, .012), scale=(1.3, .9, 1), radius=.24, depth=.012, vertices=60)

    def anim(t, lt, u):
        f(t, .4)
        s = math.sin(3.0 * lt)
        k = seg(u, .70, .95)
        bu(T, t, lt, b, 0, .80, .0, z=.05, look=(lerp(.85 * s, 0, seg(u, .62, .7)), lerp(-.5, -.95, seg(u, .62, .7))), wide=lerp(.3, .8, k), brow=-.4, nod=.10 + .12 * seg(u, .66, .74), tilt=.04 * s, arms=(1.55, 1.55), blink=9)
        bpy.context.view_layer.update()
        m = (O.claw(-1) + O.claw(1)) / 2
        E.location, E.rotation_euler = m + Vector((0, -.08, -.03)), (-.10 * seg(u, .66, .72) + 0, 0, 0)
        sp(t, .070 * s)
        q = D.q
        g_ = np.clip(k * 1.5 - .5 * q[:, 0], 0, 1)
        x = E.location.x + (q[:, 1] - .5) * .32
        y = E.location.y - .30 - .10 * g_ * q[:, 2] + .12 * g_
        zz = E.location.z + .20 - (E.location.z + .15) * g_ ** 2
        D.D.set(np.column_stack([x, y, zz]), np.where((g_ > 0) & (g_ < 1), .010 + .022 * q[:, 4] ** 2, 1e-5))
        PD.scale = (max(.001, 1.3 * ease(k)), max(.001, .9 * ease(k)), 1)
        cam((lerp(-.65, .20, u), lerp(-1.65, -1.35, u), lerp(1.55, 1.05, ease(u))), (.0, .7, lerp(1.10, .72, ease(seg(u, .55, .9)))), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_still(S, T):
    """You stood still. And the soup did not! The two stand like statues in the middle of the room; the camera walks round the bowl between their faces, in which it goes on and on."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.1, 2, pipe=8, lamps=((-1.8, .9, 2.7), (1.4, .9, 2.7)))
    b, z = G.burghi(), G.ziad()
    E, sp = soup(1.35)
    K.prim("cylinder", "st", O.WOOD(1), None, loc=(0, .55, .78), radius=.32, depth=.05, vertices=60, bevel=.012)
    K.tube("st", [(0, .55, 0), (0, .55, .76)], .045, O.WOOD(1), None)
    E.location = (0, .55, .805)

    def anim(t, lt, u):
        f(t, .4)
        sp(t, .068 * math.sin(4.2 * lt))
        bu(T, t, lt, b, -.68, .95, .75, z=.10, look=(.5, -.6), wide=.6, brow=-.2, tilt=.02, nod=.14, arms=(.9, .9), blink=lt - 1.1)
        z.location, z.rotation_euler = (.62, 1.0, 0), (0, 0, -.75)
        zi(T, t, z, None, (-.10, -.42, 1.22, .3, .9), 1, yaw=.02, pitch=.32, brows=.5, lean=.10, blink=lt - .8)
        cam((lerp(-.95, .75, u), lerp(-1.15, -1.0, u), lerp(1.75, 1.45, u)), (0, .7, lerp(1.02, 1.05, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_stub(S, T):
    """A stubborn soup. Nose to nose with the bowl: he stares, it slops into his face; he wipes one eye."""
    f = G.flat((.30, .115, .030), 2, 2.6, 24, 1.1, 2, pipe=6, lamps=((-1.6, .9, 2.4), (1.4, .9, 2.4)))
    b = G.burghi()
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .15, .72), scale=(2.2, .42, .04), size=2, bevel=.01)
    E, sp = soup(1.25, False)
    E.location = (.10, .12, .76)
    D = W.Dots(60, (.70, .25, .025), .12, "n_sdr")
    q = np.random.default_rng(4).random((60, 4))

    def anim(t, lt, u):
        f(t, .4)
        sp(t, .075 * math.sin(4.6 * lt))
        k = seg(u, .42, .56)
        h = seg(u, .50, .56)
        bu(T, t, lt, b, .0, .78, .0, z=-.02, look=(.05, lerp(-.8, .0, h)), wide=lerp(-.35, .6, h), brow=lerp(.3, -.8, h), nod=lerp(.26, -.05, h), tilt=.03, arms=(1.1, 1.1), blink=.09 if .52 < u < .66 else 9)
        bpy.context.view_layer.update()
        p = np.array(bpy.data.objects["b_head"].matrix_world @ Vector((0, -.30, .22)))
        c = np.array((.10, .12, .95))
        g_ = np.clip(k * 1.6 - .6 * q[:, 0], 0, 1)[:, None]
        tg = p + np.column_stack([(q[:, 1] - .5) * .42, .02 * q[:, 2], (q[:, 3] - .5) * .36])
        P = c + (tg - c) * g_ + np.array((0, 0, .5)) * (g_ * (1 - g_))
        P[:, 2] -= .25 * max(0, u - .60) * q[:, 2]
        D.set(P, np.where(g_[:, 0] > 0, .010 + .020 * q[:, 2] ** 2, 1e-5))
        cam((lerp(-.65, .15, u), lerp(-1.10, -.90, u), lerp(1.30, 1.12, u)), (.03, .5, 1.03), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bowl(S, T):
    """The strait is a big bowl, too! Almost three kilometres wide. The bowl grows; its rim breaks into ochre cliffs; the soup turns to green water, a tiny ship swims where the carrot was."""
    A.air("fjord26", 1., (0, 1.2, .5))
    O.parquet(-3, 9, 8)
    G.paper_((.105, .125, .042), 6.5, 24, 5.4, 3, 0)
    ST = G.Stage((0, 1.6, .98), 1.0, L=.8)
    E, sp = soup(3.1, True)
    E.location = (0, 1.5, .30)
    K.prim("cylinder", "st", O.WOOD(1), None, loc=(0, 1.6, .24), radius=1.9, depth=.10, vertices=90, bevel=.02)
    SH = G.ship("tour", (0, 0, 0), .13)
    SH.parent = ST.E
    RL = [(o, o.scale.copy()) for o in []]
    K.tube("ru", [(-.80, -.86, .42), (.80, -.86, .42)], .010, O.GOLD(), ST.E)
    for x in (-.80, .80):
        K.tube("ru", [(x, -.86, .32), (x, -.86, .52)], .012, O.GOLD(), ST.E)
    O.lamp((-1.6, .9, 3.0), 1.1, 90)

    def anim(t, lt, u):
        k = ease(seg(u, .24, .52))
        w_ = 2.6
        s = math.sin(w_ * lt)
        sp(t, .050 * s)
        E.scale = (3.1 * (1 - .999 * k),) * 3
        E.location.z = .30 + .45 * k
        ST.E.scale = (max(.001, 1.05 * k),) * 3
        ST.set(t, .115 * s)
        x = .10
        SH.location = (x, -.15, -.10 + .115 * s * math.sin(x / .8 * PI / 2) + .02)
        SH.rotation_euler = (0, -.20 * math.cos(x / .8 * PI / 2) * s, .5)
        cam((lerp(-1.7, .35, u), lerp(-2.1, -1.7, u), lerp(1.95, 1.60, u)), (0, 1.4, lerp(.75, .98, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_swing(S, T):
    """So the water swings between the two mountains! In the cut model: up on the left wall, up on the right wall; Burghi on the cliff swings with it like on a ship and holds on to his cap."""
    A.air("fjord26", 1.05, (0, 1.2, .8))
    G.paper_((.105, .125, .042), 6.5, 44, 9, 3, 0)
    O.parquet(-3, 6.7, 20)
    ST = G.Stage((0, 1.4, 1.0), 1.55, L=.9)
    b = G.burghi()
    b.scale = (.72,) * 3

    def anim(t, lt, u):
        s = math.sin(2.8 * lt)
        ST.set(t, .17 * s)
        h = lerp(0, 1, 1)
        bu(T, t, lt, b, -1.68, 1.2, .55, z=1.0 + 1.55 * .55 - .22, look=(.55 + .3 * s, -.5), wide=.8, brow=-.3, tilt=.22 * s, arms=(2.6, 1.7 + .3 * s), blink=lt - 1.3)
        cam((lerp(.95, -.45, u), lerp(-2.7, -2.3, u), lerp(1.75, 1.45, u)), (lerp(-.10, -.40, u), 1.0, lerp(1.10, 1.35, u)), 19, roll=.10 * s)
        return {}
    return anim


def s_clock(S, T):
    """There and back once in a minute and a half. The brass watch over the cut fjord: while the red hand goes once and a half round, the water goes once there and once back."""
    import f2508_fall as f8_
    A.air("night26", 1.15, (0, 1.2, 1.2))
    G.paper_((.30, .115, .030), 4.2, 24, 5.4, 3, 2)
    O.parquet(-3, 4.4, 12)
    ST = G.Stage((0, 1.4, .72), 1.25, L=.8)
    E, H = f8_.watch(1.0)
    E.location = (.0, 1.35, 2.0)
    K.tube("hk", [(0, 1.35, 2.75), (0, 1.35, 4.4)], .010, O.BRASS(), None)
    O.key(1.3, (0, 1., 1.2))
    O.lamp((-1.5, .7, 2.9), 1., 60)

    def anim(t, lt, u):
        k = min(1, u / .93)
        H.rotation_euler.y = 2 * PI * 1.5 * k
        E.rotation_euler.y = .03 * math.sin(2 * t)
        ST.set(t, .17 * math.sin(2 * PI * k))
        cam((lerp(-1.1, .55, u), lerp(-2.1, -1.8, u), lerp(1.75, 1.55, u)), (0, 1.2, lerp(1.42, 1.32, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_needles(S, T):
    """Do you remember the needles? Left the drum with the comb, right the water: needle and water go to the same side at the same moment."""
    A.air("night26", 1.1, (0, .8, .9))
    G.paper_((.20, .105, .040), 3.0, 24, 5.4, 2, 2)
    K.prim("cube", "tb", O.WOOD(1), None, loc=(0, .9, .40), scale=(3, .8, .05), size=2, bevel=.012)
    D = G.Drum((-.72, .75, .45), "comb", s=1.35)
    ST = G.Stage((.78, 1.0, .98), .56, L=.8)
    O.lamp((0, .7, 2.5), 1., 70)
    O.key(1.1, (0, .8, .9))

    def anim(t, lt, u):
        a = 2.9 * lt / 13 * 1.0
        D.set(a * .985)
        ST.set(t, .19 * math.sin(2.9 * lt))
        cam((lerp(-.75, .35, u), lerp(-1.45, -1.05, u), lerp(1.55, 1.40, u)), (lerp(-.12, .08, u), .8, .98), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_aha(S, T):
    """One beat every minute and a half! Our neighbour... is a bowl of soup! He lifts the bowl like a champion's cup; the lamp behind him makes a halo; soup rains."""
    f = G.flat((.105, .125, .042), 0, 2.6, 24, 1.1, 2, pipe=8, lamps=((-1.8, .9, 2.7), (1.4, .9, 2.7)))
    b, z = G.burghi(), G.ziad()
    E, sp = soup(1.05, False)
    D = Drops(150, 5, .29)
    K.light("SPOT", (0, 2.3, 3.4), 260, (1, .72, .34), .1, (0, .8, 1.3), angle=46)

    def anim(t, lt, u):
        f(t, .5)
        k = ease(seg(u, .46, .60))
        s = math.sin(5 * lt)
        bu(T, t, lt, b, .15, .80, -.05, z=.05 + .05 * abs(s) * k, look=(.1, lerp(-.4, .6, k)), wide=.8, brow=lerp(-.2, 1, k), tilt=.06 * s, arms=(lerp(1.5, 2.75, k),) * 2, blink=lt - .8)
        bpy.context.view_layer.update()
        m = (O.claw(-1) + O.claw(1)) / 2
        E.location, E.rotation_euler = m + Vector((0, lerp(-.08, .02, k), lerp(-.02, .02, k))), (0, .10 * s * k, 0)
        sp(t, .075 * s)
        q_ = (5 * lt - PI / 2) / PI
        D.set(q_ % 1 if k > .5 else 0, E.location, 1 if int(max(0, q_)) % 2 == 0 else -1, 1, 1.)
        z.location, z.rotation_euler = (-.85, 1.15, 0), (0, 0, .35)
        zi(T, t, z, None, None, 1, yaw=.40, pitch=-.06, brows=.6, lids=.25, tilt=-.06, blink=lt - 1.2)
        cam((lerp(-.75, .30, u), lerp(-1.55, -1.75, u), lerp(1.25, .95, u)), (lerp(.02, -.12, u), .85, lerp(1.10, 1.38, k)), 20, roll=lerp(-.07, .05, u))
        return {}
    return anim
