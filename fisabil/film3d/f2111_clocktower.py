"""FILM 21, scene 11: the clock tower.

Lines: 0 B one exam is left: time. For the train waits for nobody! | 1 Z every hour we open the window for him, and dry air comes (dong; a dry wind) | 2 B he has slowed down! He does not like this air | 3 Z first hour... and a second... and another after it (dong, wind; dong, wind) | 4 B and in the fourth? |
5 Z in the fourth... we open nothing (tick, tick; silence) | 6 B there is no wind. But he slowed down by himself! | 7 Z because he was waiting for it! | 8 B he has a clock in his body?! | 9 Z he has a pulse. And the pulse counts | 10 B accepted! Accepted! Where is my stamp? Who ate the stamp?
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
SOURCES = [(1, 1, "Nature News 2008"), (7, 7, "Nature News 2008")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_tower)), dict(t0=w(1) - .3, f=live(s_window)), dict(t0=e(1) + .15, f=live(s_wind)), dict(t0=w(2) - .3, f=live(s_slow)), dict(t0=w(3) - .3, f=live(s_hours)), dict(t0=e(3) + .15, f=live(s_bell)), dict(t0=w(4) - .3, f=live(s_fourth)),
            dict(t0=w(5) - .3, f=live(s_nothing)), dict(t0=e(5) + .15, f=live(s_silence)), dict(t0=w(6) - .3, f=live(s_alone)), dict(t0=w(7) - .3, f=live(s_waiting)), dict(t0=w(8) - .3, f=live(s_body)), dict(t0=w(9) - .3, f=live(s_pulse)), dict(t0=w(10) - .3, f=live(s_stamp))]


def gear(r, n, th=.10, m=None, par=None, loc=(0, 0, 0), spokes=5):
    """A brass wheel in the xz plane with n teeth. Returns its empty: turn rotation_euler.y."""
    E = K.empty("ge", loc, par)
    m = m or Y.GOLD()
    a = np.linspace(0, 2 * PI, n * 8, endpoint=False)
    ph = (a * n / (2 * PI)) % 1
    R_ = r * (1 + (1.9 / n) * (np.clip(np.minimum(ph, 1 - ph) * 9 - 1.1, 0, 1) - .5))
    ri = r * .74
    v, f, k = [], [], len(a)
    for rr, yy in ((R_, -th / 2), (R_, th / 2), (np.full(k, ri), th / 2), (np.full(k, ri), -th / 2)):
        v += [(q * math.cos(b), yy, q * math.sin(b)) for q, b in zip(rr, a)]
    for i in range(k):
        j = (i + 1) % k
        for u in range(4):
            w = (u + 1) % 4
            f.append((u * k + i, u * k + j, w * k + j, w * k + i))
    o = K.mesh("ge", v, f, m, E, smooth=False)
    b_ = o.modifiers.new("b", "BEVEL")
    b_.width, b_.segments, b_.limit_method = .010, 2, "ANGLE"
    for i in range(spokes):
        t = i * 2 * PI / spokes
        K.prim("cube", "ge", m, E, loc=(r * .42 * math.cos(t), 0, r * .42 * math.sin(t)), rot=(0, -t, 0), scale=(r * .36, th * .32, r * .055), size=2, bevel=.012)
    K.prim("cylinder", "ge", m, E, rot=(PI / 2, 0, 0), radius=r * .15, depth=th * 1.6, vertices=60, bevel=.012)
    K.prim("cylinder", "ge", Y.STEEL(), E, rot=(PI / 2, 0, 0), radius=r * .06, depth=th * 2.2, vertices=40)
    return E


GEARS = [(-3.1, 2.7, 3.0, 1.25, 30, 1), (-1.55, 2.95, 4.25, .72, 18, -1), (3.0, 2.8, 1.15, 1.0, 24, 1), (3.55, 2.6, 2.95, .85, 20, -1), (-3.6, 2.4, .85, .78, 18, -1), (1.9, 3.0, 4.4, .66, 16, 1)]


class Tower:
    """Inside a clock tower: behind everything the huge milky dial glows amber, its hands seen from behind; brass wheels, beams, a pendulum; to the right a round window with a shutter. set(t, h, open, sw)."""

    def __init__(self, k=1., pend=True, window=True, tgt=(0, .8, 1.2), gears=True):
        A.air("plain", .6 * k)
        n = 40
        Y.boxes("fl", [(-7 + 14 * (i + .5) / n, 1., -.02, 7. / n - .006, 5., .02) for i in range(n)], mat("y_fl2", (.15, .072, .028), .5, bump=.4, bscale=7, col2=(.10, .045, .016), cscale=3), None, 0, 1, .006)
        K.prim("cube", "wl", mat("y_brk", (.13, .055, .022), .95, bump=1., bscale=7, col2=(.09, .035, .014), cscale=5), None, loc=(0, 4.45, 3), scale=(8, .08, 3.2), size=2)
        g = Y.GOLD()
        DL = K.empty("dl", (.10, 4.25, 2.75))
        K.prim("cylinder", "dl", K.pbr("y_dial", (.80, .55, .24), .5, emit=(1, .58, .16), es=.55), DL, rot=(PI / 2, 0, 0), radius=1.95, depth=.05, vertices=160)
        K.prim("torus", "dl", g, DL, loc=(0, -.05, 0), rot=(PI / 2, 0, 0), major_radius=1.98, minor_radius=.09, major_segments=160)
        K.prim("torus", "dl", Y.INK(), DL, loc=(0, -.04, 0), rot=(PI / 2, 0, 0), major_radius=1.42, minor_radius=.016, major_segments=140)
        for i in range(60):
            a = i * PI / 30
            b = i % 5 == 0
            K.prim("cube", "dl", Y.INK(), DL, loc=(1.66 * math.sin(a), -.04, 1.66 * math.cos(a)), rot=(0, a, 0), scale=(.045 if b else .012, .008, .17 if b else .07), size=2)
        self.HH, self.MH = K.empty("hh", (0, -.09, 0), DL), K.empty("mh", (0, -.13, 0), DL)
        for E, L_, w in ((self.HH, .95, .075), (self.MH, 1.45, .050)):
            K.mesh("hd", [(-w * .5, 0, -.22), (w * .5, 0, -.22), (w, 0, L_ * .6), (0, 0, L_), (-w, 0, L_ * .6)], [(0, 1, 2, 3, 4)], Y.INK(), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
        K.prim("cylinder", "dl", g, DL, loc=(0, -.14, 0), rot=(PI / 2, 0, 0), radius=.10, depth=.10, vertices=50)
        l = K.light("AREA", (.1, 3.9, 2.75), 170 * k, (1, .60, .20), 3.2, (0, 0, 1.2))
        l.visible_glossy = False
        self.G = [(gear(r, n_, .13, Y.GOLD() if i % 2 else K.pbr("y_br2", (.42, .19, .05), .28, metal=1.), None, (x, y, z)), sg / r) for i, (x, y, z, r, n_, sg) in enumerate(GEARS)] if gears else []
        for x in (-2.35, 2.45):
            K.prim("cube", "bm", Y.WALN(), None, loc=(x, 3.6, 2.8), scale=(.12, .12, 2.9), size=2, bevel=.02)
        K.prim("cube", "bm", Y.WALN(), None, loc=(0, 3.6, 5.15), scale=(5, .14, .14), size=2, bevel=.02)
        self.PD = None
        if pend:
            P = self.PD = K.empty("pd", (-.55, 2.5, 5.2))
            K.prim("cylinder", "pd", g, P, loc=(0, 0, -1.9), radius=.022, depth=3.8, vertices=24)
            K.prim("cylinder", "pd", g, P, loc=(0, 0, -3.85), rot=(PI / 2, 0, 0), radius=.36, depth=.09, vertices=90, bevel=.03)
            K.prim("torus", "pd", Y.RUST(), P, loc=(0, -.05, -3.85), rot=(PI / 2, 0, 0), major_radius=.24, minor_radius=.014, major_segments=70)
        self.SH = None
        if window:
            W_ = K.empty("wn", (1.75, 3.2, 1.65))
            K.prim("torus", "wn", g, W_, rot=(PI / 2, 0, 0), major_radius=.52, minor_radius=.055, major_segments=90)
            K.prim("cylinder", "wn", K.pbr("y_nit", (.008, .045, .05), .4, emit=(.05, .42, .40), es=.4), W_, loc=(0, .06, 0), rot=(PI / 2, 0, 0), radius=.52, depth=.02, vertices=90)
            self.SH = K.empty("sh", (.52, -.05, 0), W_)
            K.prim("cylinder", "wn", Y.GREEN(), self.SH, loc=(-.52, 0, 0), rot=(PI / 2, 0, 0), radius=.50, depth=.05, vertices=90, bevel=.012)
            for z in (-.2, 0, .2):
                K.prim("cube", "wn", g, self.SH, loc=(-.52, -.03, z), scale=(.40, .008, .018), size=2, bevel=.004)
        A.key(1.15 * k, tgt)

    def set(self, t, h=0., op=0., sw=1.):
        self.HH.rotation_euler.y, self.MH.rotation_euler.y = h * PI / 6, (h % 1) * 2 * PI
        for E, s in self.G:
            E.rotation_euler.y = s * t * .35
        if self.PD:
            self.PD.rotation_euler.y = .20 * math.sin(t * 2.6) * sw
        if self.SH:
            self.SH.rotation_euler.z = 1.9 * op


class Wind:
    """Dry air: streaks and small leaves that blow from the window over the beam; set(t, k)."""

    def __init__(self, a=(1.9, 3.0, 1.75), b=(-2.0, -.4, .85), n=22, lv=26, seed=4, w=.55):
        q = np.random.default_rng(seed)
        self.q, self.a, self.b, self.w = q.random((n + lv, 5)), np.array(a), np.array(b), w
        m = K.pbr("y_wnd", (.85, .80, .55), .8, alpha=.22, emit=(1, .85, .5), es=.10)
        self.S = [K.tube("ws", [(0, 0, 0)] * 6, .008, m, None, [.1, .7, 1, 1, .7, .1]) for _ in range(n)]
        self.L = []
        for i in range(lv):
            c = .035 + .03 * self.q[n + i, 4]
            o = K.mesh("wl", [(-c, 0, 0), (-.3 * c, .55 * c, .012), (.4 * c, .5 * c, .01), (c, 0, 0), (.4 * c, -.5 * c, .01), (-.3 * c, -.55 * c, .012)], [(0, 1, 2, 3, 4, 5)], mat("y_lf%d" % (i % 3), ((.36, .13, .025), (.50, .24, .035), (.20, .10, .025))[i % 3], .7, sss=.2), None)
            self.L.append(o)

    def pos(self, u, r, t):
        p = self.a[None] + (self.b - self.a)[None] * u[:, None]
        s = self.w * (.35 + .9 * u)
        return p + np.stack([s * (r[1] - .5) * 1.2, s * (r[2] - .5) * 2, s * (r[3] - .5) * 1.5 + .10 * np.sin(u * 7 + r[1] * 9 + t * 3)], -1)

    def set(self, t, k=1.):
        n = len(self.S)
        for o, r in zip(self.S, self.q[:n]):
            u = ((t * 1.1 + r[0] * 7) % 1.3) - .15
            o.hide_render = k <= .02
            o.data.bevel_depth = .008 * k
            A.pts(o, [tuple(p) for p in self.pos(np.clip(u + np.linspace(-.13, .13, 6), 0, 1), r, t)])
        for o, r in zip(self.L, self.q[n:]):
            u = (t * .8 + r[0] * 7) % 1.
            o.hide_render = k <= .02
            o.location = self.pos(np.array([u]), r, t)[0]
            o.scale = (k,) * 3
            o.rotation_euler = (t * 7 + r[1] * 9, t * 5 * r[2], t * 6 + r[3] * 9)


def beam(z=.80, y=.55, x0=-2.6, x1=2.6):
    """The brass ruler on trestles on which the applicant creeps: a tick every ten centimetres."""
    Y.boxes("be", [((x0 + x1) / 2, y, z - .03, (x1 - x0) / 2, .24, .03)], K.pbr("y_br2", (.42, .19, .05), .28, metal=1.), None, 0, 1, .010)
    Y.boxes("be", [(x0 + .1 * i, y - .20, z + .001, .004, .035 if i % 5 else .06, .002) for i in range(1, int((x1 - x0) * 10))], Y.INK(), None, 0, 1, 0)
    for x in (x0 + .5, x1 - .5):
        for s in (-1, 1):
            K.prim("cylinder", "be", Y.WALN(), None, loc=(x + .12 * s, y + .06, z / 2 - .03), rot=(0, -.28 * s, 0), radius=.028, depth=z, vertices=24)


def creep(B, t, x, go, y=.52, z=.80):
    """The applicant on the beam: long and quick (go 1) or round, thick, still (0)."""
    g = math.sin(t * 6)
    B.E.location = (x, y, z)
    B.set(t * (.25 + .75 * go), lerp(.20, .22, go), lerp(.34, .27, go), (-.09 * go, 0), ((lerp(-.13, -.33, go), -.10, lerp(.20, .22 + .04 * g, go)), (lerp(.13, .22, go), -.10, lerp(.20, .28 - .04 * g, go))), .12, pw=3.)


def s_tower(S, T):
    """One exam is left: time. We fly between slowly turning brass wheels; before the glowing dial Burghi stands on a wheel's rim and holds up a pocket watch as big as a plate; it opens with a snap."""
    TW = Tower(window=False)
    b = Y.burghi()
    WT = K.empty("wt", (0, 0, 0))
    K.prim("cylinder", "wt", Y.GOLD(), WT, rot=(PI / 2, 0, 0), radius=.20, depth=.05, vertices=80, bevel=.015)
    K.prim("cylinder", "wt", A.CREAM(), WT, loc=(0, -.027, 0), rot=(PI / 2, 0, 0), radius=.17, depth=.004, vertices=80)
    K.prim("torus", "wt", Y.GOLD(), WT, loc=(0, 0, .245), rot=(PI / 2, 0, 0), major_radius=.040, minor_radius=.010, major_segments=40)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "wt", Y.INK(), WT, loc=(.14 * math.sin(a), -.031, .14 * math.cos(a)), rot=(0, a, 0), scale=(.005, .002, .016), size=2)
    H1 = K.empty("h1", (0, -.034, 0), WT)
    K.prim("cube", "wt", Y.RUST(), H1, loc=(0, 0, .05), scale=(.006, .002, .07), size=2)
    G1 = gear(1.0, 24, .14, None, None, (-1.75, -.6, .35))
    G2 = gear(.7, 18, .14, None, None, (1.75, -.3, 2.55))

    def anim(t, lt, u):
        TW.set(t, 11.4 + .02 * t)
        G1.rotation_euler.y, G2.rotation_euler.y = lt * .35, -lt * .5
        s = math.sin(lt * 4)
        k = ease(seg(u, .35, .50))
        bu(T, t, lt, b, .05, 1.25, .06 * s, z=.05, look=(lerp(0, .5, k), lerp(-.05, .1, k)), wide=lerp(-.1, .7, k), brow=lerp(-1, .3, k), tilt=.06 * s, arms=(lerp(.7, 1.0, k), lerp(1.0, 2.0, k)), blink=lt - 2.4)
        bpy.context.view_layer.update()
        WT.location, WT.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.06, .22)), (0, .06 * s, -.1)
        H1.rotation_euler.y = lt * 6
        q = ease(u)
        cam((lerp(-1.4, .55, q), lerp(-4.2, -1.7, q), lerp(1.9, 1.35, q)), (lerp(.3, .10, q), lerp(2.0, 1.3, q), lerp(1.9, 1.38, q)), lerp(21, 24, q), roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_window(S, T):
    """Every hour we open the window for him. The applicant creeps busily along the brass ruler; Ziad pulls a cord; the round shutter swings open, cold green light and the first leaves come in."""
    TW = Tower()
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    WD = Wind()
    z = Y.ziad((0, 0, 0), 0)
    CD = K.tube("cd", [(0, 0, 0)] * 3, .008, A.CREAM())
    LL = K.light("SPOT", (1.75, 3.0, 1.75), 0, (.55, 1, .82), .3)
    LL.data.spot_size = 1.0
    LL.rotation_euler = (Vector((-.2, .5, .8)) - Vector((1.75, 3.0, 1.75))).to_track_quat("-Z", "Y").to_euler()

    def anim(t, lt, u):
        op = ease(seg(u, .58, .78))
        TW.set(t, lerp(11.9, 12, seg(u, 0, .5)), op)
        LL.data.energy = 330 * op
        WD.set(t, seg(u, .66, .80))
        creep(B, t, lerp(.35, -.35, u), 1)
        z.location, z.rotation_euler = (1.15, 1.95, 0), (0, 0, -.30)
        p = ease(seg(u, .50, .66))
        g = math.sin(lt * 2.4)
        zi(T, t, z, (.30, -.30, lerp(1.62, 1.30, p), -1.2, .8), (-.28, -.28, 1.05 + .02 * g, .1, .3), 1, yaw=-.35, pitch=.10, brows=.5, blink=lt - 2.)
        h = z.matrix_basis @ Vector((.30, -.30, lerp(1.62, 1.30, p)))
        A.pts(CD, [tuple(h + Vector((0, 0, -.16))), tuple(h), (1.45, 3.1, 2.25)])
        cam((lerp(-1.4, .1, ease(u)), lerp(-1.7, -1.5, u), lerp(1.25, 1.45, u)), (lerp(.0, .62, ease(u)), 1.4, lerp(1.05, 1.28, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_wind(S, T):
    """Dong. Close on the beam: streaks of dry air and leaves shoot over the yellow one; he pulls both arms in, becomes round and thick, slows down, trembles."""
    TW = Tower(window=False)
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    WD = Wind((2.2, 1.6, 1.45), (-2.2, -.2, .95), 30, 40)

    def anim(t, lt, u):
        TW.set(t, 12.02)
        go = 1 - ease(seg(u, .14, .38))
        WD.set(t, seg(u, .02, .14) * (1 - .5 * seg(u, .85, 1)))
        x = lerp(.18, -.10, ease(seg(u, 0, .40)))
        creep(B, t, x + .006 * math.sin(lt * 45) * (1 - go), go)
        cam((lerp(-.85, .55, ease(u)), lerp(-1.25, -1.0, u), lerp(.98, 1.25, u)), (x + .02, .55, lerp(.98, .99, u)), 25, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_slow(S, T):
    """He has slowed down! He does not like this air. Burghi leans slantwise into the wind, holds his cap with one hand; bow, leaves and all blow past him."""
    TW = Tower()
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    b = Y.burghi()
    WD = Wind((2.3, 2.6, 1.8), (-2.4, -.4, 1.1), 30, 44, w=.9)

    def anim(t, lt, u):
        k = 1 - .8 * seg(u, .70, .85)
        TW.set(t, 12.05, 1)
        WD.set(t, k)
        creep(B, t, .62 - .02 * u, .15 * u)
        s = math.sin(lt * 17) * .02 * k
        bu(T, t, lt, b, -.18, 1.32, .30, z=.05, look=(.6, -.45), wide=lerp(-.35, .7, 1 - k), brow=-.7, tilt=.30 * k + s, nod=.05, arms=(2.35 * k + .8 * (1 - k), 1.2 + s), shake=.4, blink=9)
        cam((lerp(1.2, -.45, ease(u)), lerp(-1.4, -1.2, u), lerp(1.15, 1.4, u)), (.15, .95, lerp(1.14, 1.18, u)), 23, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_hours(S, T):
    """First hour, second, and another after it. The dial fills the picture, its shadow hand jumps from one to two to three; before it, small and black against the amber, the drop creeps along the beam: creeps, stops, creeps, stops."""
    TW = Tower(.8, pend=False, window=False, gears=False, tgt=(0, 2, 2))
    beam(1.55, 2.9, -2.3, 2.5)
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    WD = Wind((3.2, 2.7, 2.3), (-3.2, 2.5, 1.7), 26, 40, w=.8)
    b = Y.burghi()

    def anim(t, lt, u):
        n = min(2.999, u * 3)
        i, f = int(n), n % 1
        j = i + 1 + 0 * f
        h = lerp(j - 1, j, ease(seg(f, .0, .28)))
        TW.set(t, h)
        bl = seg(f, .30, .40) * (1 - seg(f, .62, .76))
        WD.set(t, bl)
        go = 1 - bl
        x = 1.45 - .75 * (i + (seg(f, 0, .32) * .45 + seg(f, .70, 1.) * .55))
        creep(B, t, x, go, 2.88, 1.55)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -1.45, 1.7, -.6, z=.0, look=(.4, .35), wide=.5, brow=.6, tilt=.06 * s, arms=(.6, 1.2), blink=lt - 1.4)
        cam((lerp(1.0, -.6, ease(u)), lerp(-2.2, -1.4, u), lerp(1.5, 1.8, u)), (.05, 3.0, lerp(2.2, 2.08, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bell(S, T):
    """Dong, wind; dong, wind. From below into the great bell: it swings over us, the clapper strikes twice, dust falls, dry leaves whirl out of its mouth."""
    A.air("plain", .8)
    g = K.pbr("y_br2", (.42, .19, .05), .28, metal=1.)
    P = K.empty("bl", (0, 1.6, 4.2))
    V.lathe("bl", [(0, -.10), (.30, -.10), (.42, -.22), (.50, -.55), (.60, -1.0), (.82, -1.42), (1.0, -1.62), (.97, -1.66), (.76, -1.42), (.54, -1.0), (.44, -.55), (.36, -.26), (0, -.18)], g, P, n=120)
    for zz, r in ((-.62, .525), (-1.30, .765), (-1.38, .80)):
        K.prim("torus", "bl", Y.GOLD(), P, loc=(0, 0, zz), major_radius=r, minor_radius=.020, major_segments=120)
    C_ = K.empty("clp", (0, 0, -.25), P)
    K.prim("cylinder", "bl", Y.STEEL(), C_, loc=(0, 0, -.62), radius=.035, depth=1.25, vertices=30)
    K.prim("uv_sphere", "bl", Y.STEEL(), C_, loc=(0, 0, -1.28), scale=(.17, .17, .20), segments=50, ring_count=30)
    K.prim("cube", "bm", Y.WALN(), None, loc=(0, 1.6, 4.35), scale=(3, .14, .14), size=2, bevel=.02)
    for x in (-1.9, 1.9):
        K.prim("cube", "bm", Y.WALN(), None, loc=(x, 1.6, 2.4), scale=(.14, .14, 2.4), size=2, bevel=.02)
    G_ = [gear(1.0, 24, .13, Y.GOLD(), None, (-1.9, 2.9, 3.6)), gear(.8, 20, .13, g, None, (1.7, 3.0, 4.6))]
    WD = Wind((0, 1.6, 3.2), (.3, -1.2, .9), 14, 60, w=1.5)
    K.light("POINT", (1.2, .0, 1.2), 240, (1, .68, .30), .3)
    K.light("POINT", (-1.6, .6, 2.4), 130, (.55, 1, .82), .3)
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        a = u * 2 * 2 * PI
        P.rotation_euler.y = .42 * math.sin(a)
        C_.rotation_euler.y = -.55 * math.sin(a - .7) * (1 - .3 * abs(math.sin(a)))
        for i, E in enumerate(G_):
            E.rotation_euler.y = lt * (.4, -.5)[i]
        k = math.sin(PI * ((u * 2) % 1)) ** .5
        WD.set(t, k)
        sh = .015 * math.sin(lt * 60) * math.exp(-7 * ((u * 2 + .75) % 1))
        g_ = math.sin(lt * 8)
        z.location, z.rotation_euler = (-.75, .55, .75), (-.1, 0, .35)
        zi(T, t, z, (.16, -.10, 1.60, -1.2, 1.0), (-.16, -.10, 1.60, -1.2, 1.0), 1, yaw=.1 * g_, pitch=-.25, brows=-.8, blink=9)
        cam((lerp(.55, -.35, ease(u)) + sh, lerp(-1.3, -1.6, u), lerp(1.0, 1.35, u) + sh), (lerp(-.1, .05, u), 1.4, lerp(2.75, 2.65, u)), 20, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_fourth(S, T):
    """And in the fourth? Burghi whispers: he hangs head first... no, he rides up on the rim of a great wheel from below into the picture, a finger at his mouth, eyes left and right."""
    TW = Tower(window=False, pend=False)
    G_ = gear(1.55, 34, .30, None, None, (.0, 1.7, -.55), 7)
    b = Y.burghi()

    def anim(t, lt, u):
        TW.set(t, lerp(3.3, 3.9, u))
        a = lerp(.75, .0, ease(seg(u, 0, .55)))
        G_.rotation_euler.y = a + .3
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 1.60 * math.sin(a), 1.45, .0, z=-.55 + 1.60 * math.cos(a) + .02, look=(.8 * s, .0), wide=.6, brow=.9, tilt=.7 * a + .05 * s, arms=(1.0, 2.05), blink=lt - 1.1)
        cam((lerp(-.6, .35, ease(u)), lerp(-1.5, -1.1, u), lerp(1.55, 1.95, u)), (lerp(.45, .02, ease(u)), 1.5, lerp(1.75, 2.12, u)), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_nothing(S, T):
    """In the fourth... we open nothing. Ziad leans with his back against the closed shutter, cord wound round his fist, lifts a finger; behind him the hand goes to four."""
    TW = Tower(tgt=(1.2, 2.2, 1.2))
    z = Y.ziad((0, 0, 0), 0)
    CD = K.tube("cd", [(0, 0, 0)] * 3, .008, A.CREAM())
    K.light("POINT", (1.0, 1.0, 1.9), 34, (1, .74, .40), .2)

    def anim(t, lt, u):
        TW.set(t, lerp(3.75, 4., ease(seg(u, .3, .8))), 0)
        k = ease(seg(u, .20, .42))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (1.62, 2.55, 0), (0, 0, -.10)
        zi(T, t, z, (.26, -.26, 1.05, .0, 1.0), (lerp(-.26, -.04, k), lerp(-.24, -.24, k), lerp(1.05, 1.43, k), lerp(.1, -1.3, k), .9), 1, yaw=-.15 + .1 * g, pitch=.05, brows=.7, blink=lt - 1.9)
        h = z.matrix_basis @ Vector((.26, -.26, 1.05))
        A.pts(CD, [tuple(h), tuple(h + Vector((.10, .15, .5))), (2.0, 3.1, 2.25)])
        cam((lerp(.35, 1.55, ease(u)), lerp(-.05, .30, u), lerp(1.55, 1.50, u)), (lerp(1.05, 1.50, ease(u)), 2.8, lerp(1.62, 1.45, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_silence(S, T):
    """Tick, tick; silence. No leaf moves. Dust hangs in the amber light; the yellow one creeps, creeps... and all by himself draws in his arms and stops."""
    TW = Tower(window=True, tgt=(0, .6, 1.))
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    n = 260
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (1, .70, .32), .9, "du")

    def anim(t, lt, u):
        TW.set(t, lerp(3.98, 4.02, u), 0, 1.)
        DU.set(np.column_stack([-2 + 4 * q[:, 0] + .05 * np.sin(lt * .6 + q[:, 3] * 9), -.2 + 2.4 * q[:, 1], .5 + 1.7 * q[:, 2] + .04 * np.sin(lt * .5 + q[:, 0] * 9)]), .0025 + .004 * q[:, 3])
        go = 1 - ease(seg(u, .38, .72))
        x = .42 - .55 * (1 - (1 - seg(u, 0, .72)) ** 2.2)
        creep(B, t, x, go)
        cam((lerp(-1.0, .30, ease(u)), lerp(-1.5, -.95, ease(u)), lerp(1.05, 1.15, u)), (lerp(.12, -.10, u), .60, lerp(1.06, .98, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_alone(S, T):
    """There is no wind. But he slowed down by himself! Burghi licks a finger and holds it into the air, feels at the closed shutter, turns round to the drop on the beam with his mouth open."""
    TW = Tower()
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    b = Y.burghi()

    def anim(t, lt, u):
        TW.set(t, 4.05, 0)
        k = ease(seg(u, .42, .58))
        s = math.sin(lt * 5)
        creep(B, t, -.45, .0)
        bu(T, t, lt, b, lerp(.75, .30, k), 1.45, lerp(-.5, .15, k), z=.04 + .03 * abs(math.sin(lt * 9)) * (1 - k), look=(lerp(.5, -.75, k), lerp(.4, -.5, k)), wide=lerp(.2, 1, k), brow=lerp(-.4, 1, k), tilt=lerp(.08 * s, -.12, k), arms=(lerp(.7, 1.7, k), lerp(2.25 + .05 * s, 1.7, k)), blink=lt - 1.)
        cam((lerp(1.1, -.6, ease(u)), lerp(-1.4, -1.25, u), lerp(1.45, 1.3, u)), (lerp(.45, .02, ease(u)), 1.0, lerp(1.28, 1.16, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_waiting(S, T):
    """Because he was waiting for it! Ziad bends down to the beam, eye to eye with the drop that has pulled up its collar; he smiles and shields it with a hand."""
    TW = Tower(window=False)
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        TW.set(t, 4.08)
        creep(B, t, .22, .0)
        g = math.sin(lt * 2.4)
        k = ease(seg(u, .05, .35))
        z.location, z.rotation_euler = (-.38, 1.20, 0), (lerp(0, .10, k), 0, .42)
        zi(T, t, z, (lerp(.28, .40, k), lerp(-.26, -.50, k), lerp(1.04, 1.18, k) + .015 * g, -.1, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.18, pitch=lerp(.12, .26, k), brows=.7, blink=lt - 1.2)
        cam((lerp(1.0, -.25, ease(u)), lerp(-1.05, -.80, u), lerp(1.15, 1.25, u)), (lerp(.05, -.06, u), .78, lerp(1.18, 1.22, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_body(S, T):
    """He has a clock in his body?! Burghi holds a ticking alarm clock to the yellow belly, the other end of a stethoscope on his own ear light; clock and belly jump in step."""
    TW = Tower(window=False)
    beam()
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    b = Y.burghi()
    AC = K.empty("ac", (0, 0, 0))
    K.prim("cylinder", "ac", Y.RUST(), AC, rot=(PI / 2, 0, 0), radius=.12, depth=.09, vertices=70, bevel=.015)
    K.prim("cylinder", "ac", A.CREAM(), AC, loc=(0, -.047, 0), rot=(PI / 2, 0, 0), radius=.102, depth=.004, vertices=70)
    for s_ in (-1, 1):
        K.prim("uv_sphere", "ac", Y.GOLD(), AC, loc=(s_ * .075, 0, .125), scale=(.050, .050, .032), segments=30, ring_count=18)
        K.prim("cylinder", "ac", Y.GOLD(), AC, loc=(s_ * .07, 0, -.125), rot=(0, -s_ * .4, 0), radius=.010, depth=.06, vertices=16)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "ac", Y.INK(), AC, loc=(.082 * math.sin(a), -.051, .082 * math.cos(a)), rot=(0, a, 0), scale=(.004, .002, .010), size=2)
    H1 = K.empty("h1", (0, -.053, 0), AC)
    K.prim("cube", "ac", Y.INK(), H1, loc=(0, 0, .03), scale=(.005, .002, .045), size=2)

    def anim(t, lt, u):
        TW.set(t, 4.1)
        tk = (lt * 2.4) % 1
        j = math.exp(-tk * 7) * math.sin(tk * 20)
        B.E.location = (.20, .52, .80)
        B.set(t, .23 * (1 + .10 * j), .34 * (1 - .08 * j), (0, 0), ((-.24, -.08, .44 + .05 * j), (.26, -.08, .34)), .10, pw=3.)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.36, 1.28, .30, z=.14, look=(.65, -.55), wide=.9, brow=1, tilt=.18 + .03 * s, nod=.10, arms=(.7, 1.10), blink=lt - 1.4)
        AC.location, AC.rotation_euler = (-.17, .40, .98 + .012 * j), (0, .10 * j, .35)
        H1.rotation_euler.y = math.floor(lt * 2.4) * PI / 6
        cam((lerp(-.9, .5, ease(u)), lerp(-1.15, -.95, u), lerp(1.2, 1.3, u)), (-.03, .8, lerp(1.17, 1.20, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_pulse(S, T):
    """He has a pulse. And the pulse counts. From above: a great yellow fan of branching rivers on a dark plate, light runs outwards through all branches in waves, one, two, three; the shadow of the pendulum sweeps over it in the same time."""
    A.air("plain", .7)
    A.ground((40, 40), 10, .012, 3, Y.AGAR())
    q = random.Random(7)
    BR = []
    m = Y.SLIME()

    def grow(p, a, L_, r, d, dep):
        n = 4
        P = [p]
        for i in range(n):
            a += q.uniform(-.16, .16)
            P.append((P[-1][0] + L_ / n * math.cos(a), P[-1][1] + L_ / n * math.sin(a)))
        o = K.tube("fa", [(x, y, r * .5) for x, y in P], r, m, None, [1.15, 1.05, .95, .88, .8])
        o.scale.z = .7
        BR.append((o, r, d + L_ / 2))
        if dep:
            for s_ in ((-1, 1) if dep > 1 or q.random() < .8 else (q.choice((-1, 1)),)):
                grow(P[-1], a + s_ * q.uniform(.28, .50), L_ * q.uniform(.68, .82), r * .68, d + L_, dep - 1)
    for i in range(9):
        grow((0, 1.2), i * 2 * PI / 9 + q.uniform(-.1, .1), q.uniform(.55, .70), .085, 0, 4)
    C0 = Y.Blob((0, 1.2, 0), None, False, 5, 0)
    PD = K.empty("pd", (0, .3, 5.0))
    K.prim("cylinder", "pd", Y.GOLD(), PD, loc=(0, 0, -1.7), radius=.022, depth=3.4, vertices=24)
    K.prim("cylinder", "pd", Y.GOLD(), PD, loc=(0, 0, -3.5), rot=(PI / 2, 0, 0), radius=.34, depth=.09, vertices=90, bevel=.03)
    n = 220
    r_ = np.random.default_rng(3).random((n, 3))
    DU = W.Dots(n, (1, .62, .16), 2.4, "du")
    A.key(1.2, (0, 1.0, .2))
    K.light("POINT", (-1.6, -.6, 2.2), 110, (1, .72, .36), .15)
    PT = [([Vector(p.co) for p in o.data.splines[0].bezier_points], d) for o, _, d in BR]

    def anim(t, lt, u):
        w_ = 2 * PI * 1.0
        for o, r, d in BR:
            f = math.sin(w_ * lt - d * 2.6)
            o.data.bevel_depth = r * (1 + .30 * f)
        C0.set(t, .30 * (1 + .06 * math.sin(w_ * lt)), .18 * (1 + .25 * math.sin(w_ * lt)), (0, 0), None, .16)
        P = []
        fl = .5 + .5 * math.sin(w_ * lt)
        for a, b_, c in r_:
            pts, d = PT[int(a * len(PT))]
            s = (b_ + .30 * math.sin(w_ * lt - d * 2.6)) % 1 * (len(pts) - 1.001)
            i = int(s)
            v = pts[i].lerp(pts[i + 1], s % 1)
            P.append((v.x + .02 * (c - .5), v.y + .02 * (c - .5), .075))
        DU.set(P, .009)
        PD.rotation_euler.y = .34 * math.sin(w_ * lt / 2)
        a = lerp(-.35, .30, ease(u))
        cam((3.4 * math.sin(a), 1.1 - 3.4 * math.cos(a), lerp(3.4, 2.5, u)), (0, 1.0, lerp(.25, .45, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_stamp(S, T):
    """Accepted! Accepted! Where is my stamp? Burghi rummages, looks under his cap, into a drawer; behind him the drop bulges with something stamp-shaped, burps a bubble, and the handle peeps out of its head."""
    TW = Tower(window=False)
    Y.boxes("tb", [(.30, .55, .77, 1.15, .36, .03)], Y.WALN(), None, 0, 1, .012)
    B = Y.Blob((.78, .50, .80), None, True, 5, 2)
    HN = K.empty("hn", (.78, .50, .80))
    V.lathe("hn", [(.035, -.10), (.030, .02), (.045, .06), (.075, .10), (.082, .15), (.060, .20), (0, .215)], Y.WALN(), HN, n=50)
    b = Y.burghi()
    HT = bpy.data.objects["phat"]
    h0 = HT.location.copy()
    FZ = Y.Fizz(5, 3)
    PP = K.prim("cube", "pp", Y.PAPER(), None, loc=(-.25, .45, .803), rot=(0, 0, .1), scale=(.20, .14, .002), size=2)

    def anim(t, lt, u):
        TW.set(t, 4.2)
        s = math.sin(lt * 9)
        k = ease(seg(u, .80, .90))
        lf = math.sin(PI * seg(u, .38, .62))
        HT.location = h0 + Vector((0, 0, .26 * lf))
        bu(T, t, lt, b, lerp(-.45, -.20, seg(u, .3, .7)), 1.30, lerp(.35 * s, .35, k), z=.14, look=(lerp(.7 * s, .8, k), lerp(-.4, -.45, k)), wide=lerp(.6, 1, k), brow=lerp(-.5, 1, k), tilt=.08 * s * (1 - k), arms=(lerp(1.1 + .5 * abs(s), 1.5, k), lerp(1.1 + 1.2 * lf, 1.6, k)), blink=lt - 1.8)
        e = ease(seg(u, .52, .72))
        g = math.sin(lt * 4)
        B.set(t, .24, .40 + .02 * g, (.02 * g, 0), ((-.25, -.08, .16), (.25, -.08, .18 + .02 * g)), .10, pw=3.)
        HN.location, HN.rotation_euler = (.78 + .02 * g, .50, .80 + .30 + .24 * e), (.05 * g, .18 * g * e, 0)
        FZ.set(t, t - lt + .56 * lt / max(u, .01), (.90, .36, 1.18), .07)
        cam((lerp(-1.2, .60, ease(u)), lerp(-1.4, -1.05, u), lerp(1.25, 1.4, u)), (lerp(-.15, .32, ease(u)), .9, lerp(1.18, 1.20, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim
