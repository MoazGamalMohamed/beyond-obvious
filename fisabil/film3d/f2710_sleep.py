"""FILM 27, scene 10: when does he sleep? Stars above and stars below; half a brain; sleep by the drop; and Burghi, who sleeps with all of himself."""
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
    import godwit as P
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
PI = math.pi
SOURCES = [(1, 1, "RNZ"), (3, 3, "RNZ"), (5, 5, "RNZ"), (7, 7, "RNZ")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_twoskies)), dict(t0=w(0) - .3, f=live(s_when)), dict(t0=w(1) - .3, f=live(s_lock)), dict(t0=w(2) - .3, f=live(s_half)), dict(t0=w(3) - .3, f=live(s_brain)), dict(t0=g(3, .52), f=live(s_watch)),
            dict(t0=w(4) - .3, f=live(s_right)), dict(t0=w(5) - .3, f=live(s_doze)), dict(t0=w(6) - .3, f=live(s_dropper)), dict(t0=w(7) - .3, f=live(s_device)), dict(t0=w(8) - .3, f=live(s_all)), dict(t0=e(8) + .1, f=live(s_fall)),
            dict(t0=w(9) - .3, f=live(s_hold))]


def mirror(z=-3.2):
    """The sea without a breath of wind: a mirror of dark green glass."""
    K.prim("cylinder", "mir", K.pbr("g_mir", (.02, .10, .075), .015, .85, emit=(.012, .075, .058), es=.35), None, loc=(0, 30, z), radius=160, depth=.02, vertices=120)


def moonlight(k=1., tgt=(0, 2.2, 2.8)):
    K.light("AREA", (-3.4, -1.2, 5.2), 230 * k, (.66, 1, .80), 2., tgt).visible_glossy = False
    K.light("AREA", (2.6, 3.8, 4.4), 190 * k, (1, .78, .42), 1.6, tgt).visible_glossy = False


def brass_moon(loc, r):
    return K.prim("uv_sphere", "moo", K.pbr("g_moo", (1, .78, .36), .7, emit=(1, .72, .28), es=.75, bump=.4, bscale=4), None, loc=loc, radius=r, segments=60, ring_count=40)


def s_twoskies(S, T):
    """Silence. Stars above, the same stars below; between two skies one small dark bird; a wing tip draws a ring on the black glass."""
    P.air("nite27", 1.2, (0, 6, 1))
    st = O.stars(900, 101, big=1.3, up=True)
    mirror(-1.6)
    brass_moon((-22, 58, 13), 3.2)
    A_ = P.Ride(loc=(0, 9, .2))
    K.light("AREA", (-5, 7, 7), 420, (.8, 1, .75), 2., (0, 9, .8)).visible_glossy = False
    K.light("AREA", (4, 13, 4), 420, (1, .78, .42), 2., (0, 9, .8)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        A_.set(T, t, lt, 3.4, .7, .05 * math.sin(t), yaw=.9, bk=dict(look=(.3, .6), arms=(.8, .8)))
        cam((lerp(-3.4, 2.4, u), lerp(.6, 1.4, u), lerp(-.7, 1.7, u)), (0, 9.5, lerp(-.5, .25, u)), 19, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_when(S, T):
    """Ziad... when does he sleep? Burghi whispers over the back of his seat, a small lantern in his claw; round them only stars."""
    P.air("nite27", 1.2, (0, 2.2, 2.8))
    st = O.stars(900, 102, big=1.2)
    A_ = P.Ride()
    moonlight()
    l_ = K.empty("lan", (0, 0, 0))
    K.prim("cylinder", "ln", O.BRASS(), l_, loc=(0, 0, -.16), radius=.045, depth=.02, vertices=30)
    K.prim("uv_sphere", "ln", K.pbr("g_lnt", (1, .62, .20), .2, emit=(1, .50, .10), es=1.6), l_, loc=(0, 0, -.11), scale=(.034, .034, .045), segments=24, ring_count=16)
    K.tube("ln", [(-.04, 0, -.06), (-.03, 0, -.01), (0, 0, 0), (.03, 0, -.01), (.04, 0, -.06)], .005, O.BRASS(), l_)
    K.prim("cone", "ln", O.BRASS(), l_, loc=(0, 0, -.045), radius1=.05, radius2=.012, depth=.035, vertices=30)
    lp = K.light("POINT", (0, 0, -.11), 7, (1, .66, .26), .05, None, l_)

    def anim(t, lt, u):
        st(t)
        A_.set(T, t, lt, 3.6, .7, .03, bk=dict(rot=.65, look=(.7, .2), wide=.7, brow=-.3, tilt=-.08, arms=(2.0, 1.0), blink=lt - 1.), zk=dict(yaw=-.05, brows=.5))
        bpy.context.view_layer.update()
        l_.location, l_.rotation_euler = O.claw(-1), (0, .15 * math.sin(2.4 * lt), 0)
        cam((lerp(-1.35, -.55, u), lerp(-.25, -.10, u), lerp(3.75, 3.45, u)), (.05, 2.25, 3.26), 20, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_lock(S, T):
    """The greatest secret of the journey: among the stars hangs a brass padlock as big as a house; the bird flies past; we go to the keyhole; inside it is dark."""
    P.air("nite27", 1.2, (0, 6, 2))
    st = O.stars(900, 103, big=1.2)
    E = K.empty("lck", (0, 7, 1.9))
    K.prim("cube", "lk", O.BRASS(), E, scale=(1.35, .42, 1.15), size=2, bevel=.22)
    K.prim("cube", "lk", mat("g_gre2", (.022, .165, .105), .35, coat=.8), E, loc=(0, -.40, 0), scale=(1.08, .05, .90), size=2, bevel=.05)
    K.tube("lk", [(-.85, 0, 1.0), (-.85, 0, 1.75), (-.60, 0, 2.30), (0, 0, 2.55), (.60, 0, 2.30), (.85, 0, 1.75), (.85, 0, 1.0)], .19, O.GOLD(), E)
    for x in (-1.10, 1.10):
        for z in (-.92, .92):
            K.prim("uv_sphere", "lk", O.GOLD(), E, loc=(x, -.42, z), scale=(.085, .05, .085), segments=24, ring_count=14)
    K.prim("torus", "lk", O.GOLD(), E, loc=(0, -.46, .12), rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.045, major_segments=60)
    ik = K.pbr("g_kh", (.002, .004, .003), .9)
    K.prim("cylinder", "lk", ik, E, loc=(0, -.462, .12), rot=(PI / 2, 0, 0), radius=.20, depth=.02, vertices=50)
    K.mesh("lk", [(-.09, -.4725, .06), (.09, -.4725, .06), (.17, -.4725, -.45), (-.17, -.4725, -.45)], [(0, 1, 2, 3)], ik, E)
    B = P.Bird(1.5, "fly")
    K.light("AREA", (-4, 1, 6), 700, (1, .84, .55), 2.5, (0, 7, 2)).visible_glossy = True
    K.light("AREA", (5, 2, 3), 420, (.6, 1, .78), 2.5, (0, 7, 2)).visible_glossy = True

    def anim(t, lt, u):
        st(t)
        E.rotation_euler = (0, .05 * math.sin(1.1 * t), .22 * math.sin(.7 * t))
        B.set(t, 7., .9, look=(-.6, .0), yaw=-.35, wide=.3)
        B.E.location, B.E.rotation_euler = (lerp(-3.2, 3.6, u), 4.9, lerp(1.0, 3.1, u)), (-.1, 0, PI / 2 + .2)
        cam((lerp(2.4, .1, ease(u)), lerp(.4, 2.6, ease(u)), lerp(1.0, 1.95, u)), (0, 7, lerp(2.3, 1.98, u)), 20, roll=lerp(-.09, .03, u))
        return {}
    return anim


def cap_(par, loc, s, rot=(0, 0, 0)):
    """A saffron night cap with a bobble."""
    e = K.empty("ncp", loc, par)
    e.rotation_euler, e.scale = rot, (s,) * 3
    V.lathe("nc", [(1.0, -.05), (1.06, .05), (1.0, .16), (.90, .18), (.62, .60), (.40, .95)], P.SAFF(), e, n=50)
    K.tube("nc", [(0, 0, .85), (.20, 0, 1.25), (.75, 0, 1.30), (1.15, 0, .85)], .40, P.SAFF(), e, [1, .8, .5, .25])
    K.prim("ico_sphere", "nc", P.CLOU(), e, loc=(1.20, 0, .66), scale=(.26,) * 3, subdivisions=3)
    return e


def s_half(S, T):
    """Maybe his half sleeps, and his half steers! The big head of the bird from the front: one eye under a heavy lid and a night cap; the other wide awake, looks at us, at the way, at us."""
    P.air("nite27", 1.2, (0, 2, 1.2))
    st = O.stars(900, 104, big=1.2)
    B = P.Bird(3.4, "fly", loc=(-.35, 2.9, .9), rot=.42, scarf=True)
    cap_(B.H, (-.034, .012, .058), .042, (-.15, -.50, 0))
    ld = K.prim("uv_sphere", "lid", P.FM["buff"](), B.H, loc=(-.045, -.0485, .0225), radius=.0292, segments=40, ring_count=30)
    K.tube("lid", [(-.066, -.066, .017), (-.058, -.074, .012), (-.046, -.0785, .010), (-.034, -.076, .012), (-.024, -.070, .017)], .0024, G.INK(), B.H)
    moonlight(.8, (0, 2, 1.2))

    def anim(t, lt, u):
        st(t)
        B.set(t, 4., .6, look=(.7 * math.sin(2.6 * lt), .1), wide=.7, brow=.4, yaw=.10 * math.sin(1.3 * lt), nod=.05, blink=lt - 1.4)
        B.H.rotation_euler.y = -.16 + .05 * math.sin(1.6 * lt)
        cam((lerp(-.85, .15, u), lerp(-.75, -.50, u), lerp(.80, 1.20, u)), (.16, 1.6, 1.06), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


class Half:
    """Half a brain with eyes. set(t, asleep, look)."""

    def __init__(self, sd, loc, s=1.):
        E = self.E = K.empty("hbr", loc)
        E.scale = (s,) * 3
        n, m = 150, 110
        a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(.001, PI - .001, m))
        X_, Y_, Z_ = np.sin(b) * np.cos(a), np.sin(b) * np.sin(a), np.cos(b)
        w = np.sin(9 * X_ + 3 * np.sin(5 * Y_ + 2 * sd) + 2 * np.sin(6 * Z_)) + .7 * np.sin(10 * Z_ + 4 * np.sin(4 * X_ + sd) + 2 * Y_)
        r = 1 + .055 * np.tanh(2.2 * w)
        V_ = np.stack([np.maximum(sd * X_ * r * .62, .03) * sd, Y_ * r * .60, Z_ * r * .62], -1)
        K.mesh("hb", V_.reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("g_brn", (.60, .30, .13), .38, coat=.5, sss=.25, col2=(.44, .19, .07), cscale=3), E)
        self.ey = []
        for x in (.20, .42):
            e = K.empty("hey", (sd * x, -.60 + .12 * (x > .3), .10), E)
            K.prim("uv_sphere", "hb", mat("g_eyw", (.92, .90, .80), .1, coat=1.), e, radius=.105, segments=40, ring_count=26)
            p = K.empty("hpu", (0, 0, 0), e)
            K.prim("uv_sphere", "hb", G.INK(), p, loc=(0, -.075, 0), radius=.050, segments=30, ring_count=20)
            lid = K.prim("uv_sphere", "hb", K.pbr("g_brl", (.50, .23, .09), .5), e, radius=.114, segments=40, ring_count=26)
            self.ey.append((p, lid))
        self.mo = K.tube("hb", [(sd * .20, -.62, -.16), (sd * .30, -.62, -.20), (sd * .40, -.58, -.16)], .016, G.INK(), E, [.7, 1, .7])
        self.sd = sd

    def set(self, t, asleep, look=(0, 0), blink=9.):
        for p, l in self.ey:
            p.rotation_euler = (look[1] * .6, 0, look[0] * .6)
            k = 1 if asleep > .5 or 0 < blink < .13 else 0
            l.scale = (1, 1, 1) if k else (.001,) * 3
            p.scale = (.001,) * 3 if k else (1, 1, 1)
        self.E.scale.z = self.E.scale.x * (1 + (.035 * math.sin(1.9 * t) if asleep else .02 * math.sin(7 * t)))


def s_brain(S, T):
    """That is no joke. In the sleep of birds half of the brain can sleep: on a shelf in the stars two halves: the left lies under a quilt with a night cap and snores small feathers... the right one looks at us and shrugs."""
    P.air("nite27", 1.1, (0, 2, 1))
    st = O.stars(900, 105, big=1.2)
    K.prim("cube", "shf", O.WOOD(1), None, loc=(0, 2.1, .28), scale=(1.6, .7, .05), size=2, bevel=.02)
    a, b = Half(-1, (-.30, 2.1, .96)), Half(1, (.30, 2.1, .96))
    cap_(a.E, (-.26, .0, .50), .30, (0, -.25, PI))
    q = K.prim("cube", "qui", mat("g_qu2", (.022, .20, .13), .7, bump=.4, bscale=30), None, loc=(-.70, 1.95, .50), scale=(.52, .62, .15), size=2, bevel=.13)
    C = P.Compass((1.12, 1.55, .58), .42)
    C.E.rotation_euler = (1.1, 0, .1)
    F = [P.feather(.16, .025, "buff", None)[0] for _ in range(5)]
    moonlight(.8, (0, 2, 1))

    def anim(t, lt, u):
        st(t)
        a.set(t, 1)
        b.set(t, 0, (.6 * math.sin(2 * lt), -.1), lt - 1.2)
        b.E.rotation_euler.z = .10 * math.sin(2 * lt)
        C.set(.2 * math.sin(3 * t))
        for i, f in enumerate(F):
            k = (.35 * lt + i / 5) % 1
            f.location = (-.62 - .35 * k + .10 * math.sin(6 * k + i), 1.40, 1.05 + 1.0 * k)
            f.rotation_euler = (1.2, .8 * math.sin(5 * k + i), 1 + i)
            f.scale = (min(1, 5 * k, 5 * (1 - k)) + .001,) * 3
        cam((lerp(-1.15, .55, u), lerp(-.85, -.55, u), lerp(1.45, 1.10, u)), (0, 2.0, lerp(1.02, .98, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_watch(S, T):
    """...and the other half stays awake. The night watch: the right half close to a ship's wheel of brass, small in front of the bow... wide awake, turns the spokes; behind it the sleeper turns over."""
    P.air("nite27", 1.1, (0, 2, 1))
    st = O.stars(900, 106, big=1.2)
    b, a = Half(1, (.02, 2.2, 1.0), 1.1), Half(-1, (-1.05, 3.3, .75), .9)
    cap_(a.E, (-.26, .0, .50), .30, (0, -.25, PI))
    H = K.empty("whl", (.42, 1.30, .50))
    K.prim("torus", "wh", O.WOOD(0), H, rot=(PI / 2, 0, 0), major_radius=.34, minor_radius=.032, major_segments=70)
    K.prim("torus", "wh", O.BRASS(), H, rot=(PI / 2, 0, 0), major_radius=.34, minor_radius=.020, major_segments=70, loc=(0, -.02, 0))
    for i in range(8):
        c, s = math.cos(PI * i / 4), math.sin(PI * i / 4)
        K.tube("wh", [(0, 0, 0), (.34 * c, 0, .34 * s), (.47 * c, 0, .47 * s)], .017, O.WOOD(1), H, [1, .9, 1.4])
    K.prim("cylinder", "wh", O.GOLD(), H, rot=(PI / 2, 0, 0), radius=.075, depth=.09, vertices=40)
    K.prim("cube", "wh", O.WOOD(1), None, loc=(.42, 1.42, .24), scale=(.09, .06, .26), size=2, bevel=.02)
    K.prim("cube", "shf", O.WOOD(1), None, loc=(0, 2.4, .05), scale=(4, 1.8, .06), size=2)
    moonlight(.8, (0, 2, 1))

    def anim(t, lt, u):
        st(t)
        r = .7 * math.sin(1.7 * lt)
        H.rotation_euler.y = r
        a.set(t, 1)
        a.E.rotation_euler.y = .25 * math.sin(1.2 * lt)
        b.set(t, 0, (.8 * math.sin(1.7 * lt), .1), lt - .8)
        b.E.rotation_euler.y = .16 * r
        cam((lerp(1.35, .10, u), lerp(-.45, -.25, u), lerp(.75, 1.15, u)), (.05, 2.0, .98), 20, roll=lerp(-.10, .06, u) + .05 * r)
        return {}
    return anim


def s_right(S, T):
    """My right half has been asleep for an hour. Burghi, a saffron patch over one eye; that arm hangs like a wet sock; he lifts it with the other claw; it falls back."""
    P.air("nite27", 1.2, (0, 2.0, 2.9))
    st = O.stars(900, 107, big=1.2)
    A_ = P.Ride(z=False)
    moonlight()
    hd = bpy.data.objects["b_head"]
    K.prim("uv_sphere", "pat", P.SAFF(), hd, loc=(-.155, -.262, .30), scale=(.125, .075, .115), segments=40, ring_count=26)

    def anim(t, lt, u):
        st(t)
        k = math.exp(-((u - .55) / .16) ** 2)
        A_.set(T, t, lt, 3.6, .7, .04, bk=dict(look=(-.4 + .5 * u, -.2), wide=.3, brow=-.5, tilt=-.30 + .03 * math.sin(2 * lt), arms=(.0 + 1.5 * k, 1.1 + .6 * k), blink=lt - .7))
        cam((lerp(.85, -.35, u), lerp(-.20, -.02, u), lerp(3.15, 3.40, u)), (-.03, 2.0, 3.40), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_doze(S, T):
    """Does he slide for a few seconds, and doze? From the side: the wings stand still; the lids fall; he sinks toward the mirror, lower, lower... one eye springs open; a hard beat; up again."""
    P.air("nite27", 1.2, (0, 5, 1))
    st = O.stars(900, 108, big=1.3, up=True)
    mirror(-1.3)
    brass_moon((14, 60, 12), 3.)
    B = P.Bird(3.6, "fly", loc=(0, 5, 1.4))
    K.light("AREA", (-3, 1, 5), 330, (.66, 1, .80), 2., (0, 5, 1)).visible_glossy = False
    K.light("AREA", (3.5, 3, 4), 260, (1, .78, .42), 2., (0, 5, 1)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .12, .68))
        up = ease(seg(u, .72, .95))
        z = lerp(1.7, -.35, k) + 1.7 * up
        slp = .16 < u < .72
        w_ = 11. if u > .72 else 3.
        B.E.location = (lerp(.9, -.9, u), 5, z)
        B.E.rotation_euler = (.16 * (1 - k) * (u > .12) + .10 * slp - .35 * up * (1 - up) * 3, .02, -PI / 2 + .25)
        B.set(t, w_, 1.1 if u > .72 else (.05 if slp else .6), blink=(.06 if slp else 9), nod=.35 * seg(u, .14, .4) * (u < .72), wide=1. if u > .72 else -.2, brow=-1 if u > .72 else 0)
        cam((lerp(-1.2, .8, u), lerp(-1.1, -.7, u), lerp(1.2, .6, u)), (lerp(.6, -.7, u), 5, lerp(1.4, .55, k) + .7 * up), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_dropper(S, T):
    """Sleep by the dropper! A giant glass dropper over his open mouth; a drop with a tiny moon falls: Burghi is asleep; awake; asleep."""
    P.air("nite27", 1.2, (0, 2, 3))
    st = O.stars(900, 109, big=1.2)
    A_ = P.Ride(z=False)
    moonlight()
    E = K.empty("drp", (0, 1.95, 4.05))
    gl = K.pbr("g_dgl", (.62, .95, .80), .03, coat=1., alpha=.30)
    V.lathe("dg", [(.016, 0), (.022, .05), (.05, .14), (.085, .22), (.09, .62), (.075, .64)], gl, E, n=50)
    V.lathe("dg", [(0, .02), (.012, .02), (.018, .06), (.042, .14), (.074, .23), (.074, .44), (0, .44)], K.pbr("g_dlq", (.03, .30, .22), .05, coat=1., emit=(.03, .36, .24), es=.25), E, n=50)
    V.lathe("dg", [(.10, .60), (.11, .64), (.10, .68), (.12, .76), (.13, .92), (.10, 1.06), (0, 1.10)], P.SAFF(), E, n=50)
    D_ = [K.prim("uv_sphere", "dd", K.pbr("g_ddr", (.10, .60, .42), .03, coat=1., emit=(.06, .50, .32), es=.4), None, radius=.034, segments=30, ring_count=20) for _ in range(3)]
    W0 = (.18, .46, .74)

    def anim(t, lt, u):
        st(t)
        sl = any(q + .06 < u < q + .20 for q in W0)
        A_.set(T, t, lt, 3.6, .7, .03, bk=dict(look=(0, .9), wide=.0 if sl else 1, brow=-.2 if sl else .8, nod=.28 if sl else -.22, tilt=.22 if sl else .0, arms=(.6, .6) if sl else (1.8, 1.8), blink=.06 if sl else 9))
        E.location.x = .02 + .05 * math.sin(2 * lt)
        E.rotation_euler.y = .08 * math.sin(2 * lt)
        for o, q in zip(D_, W0):
            k = seg(u, q - .04, q + .06)
            o.location = (E.location.x, 1.95, lerp(4.03, 3.60, k * k))
            o.scale = (1, 1, 1.3)
            o.hide_render = not 0 < k < 1
        cam((lerp(-1.0, .45, u), lerp(-.35, -.15, u), lerp(3.25, 3.55, u)), (.0, 2.0, 3.70), 19, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_device(S, T):
    """Now they put small instruments on birds: a bird on a wooden table wears a tiny brass helmet with a blinking lamp; from it a wire runs to a drum of paper on which a pen draws waves: tall, small, tall."""
    P.hall(.8, seed=31)
    P.table(-.35, 1.2, .62, .75, cloth=False)
    B = P.Bird(1.25, "stand", (-.42, 1.15, .625), .55, scarf=False, seed=5)
    e = K.empty("hlm", (0, .012, .066), B.H)
    K.prim("cube", "hm", O.BRASS(), e, scale=(.030, .036, .016), size=2, bevel=.006)
    lm = K.pbr("g_blk", (1, .45, .05), .3, emit=(1, .40, .03), es=1.)
    K.prim("uv_sphere", "hm", lm, e, loc=(0, -.012, .022), radius=.013, segments=20, ring_count=14)
    K.tube("hm", [(0, .03, .01), (0, .10, .10), (0, .16, .13)], .003, G.INK(), e)
    K.prim("cube", "dm", O.WOOD(0), None, loc=(.58, 1.15, .70), scale=(.36, .20, .07), size=2, bevel=.02)
    K.prim("cylinder", "dm", O.IVOR(), None, loc=(.58, 1.12, .98), rot=(0, PI / 2, 0), radius=.19, depth=.60, vertices=80)
    for s in (-1, 1):
        K.prim("cylinder", "dm", O.BRASS(), None, loc=(.58 + s * .315, 1.12, .98), rot=(0, PI / 2, 0), radius=.205, depth=.025, vertices=80)
        K.prim("cube", "dm", O.BRASS(), None, loc=(.58 + s * .345, 1.12, .85), scale=(.012, .03, .14), size=2)
    n = 300
    LN = K.mesh("lin", np.zeros((n * 2, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], P.RUST(), None)
    PN = K.empty("pen", (0, 0, 0))
    K.tube("dm", [(0, 0, 0), (.02, -.05, .06), (.06, -.10, .18)], .008, O.BRASS(), PN)

    def anim(t, lt, u):
        B.set(t, look=(.8, .1) if u < .5 else (0, .0), yaw=.3 * math.sin(1.4 * lt), nod=.05, brow=.2, blink=lt - .9, wind=0)
        lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.4 * (math.sin(7 * lt) > 0) + .05
        a = np.linspace(-1.35, 1.35, n)                          # angle on the drum
        q = 3.2 * lt - 1.35 + a
        sl = .5 + .5 * np.tanh(3 * np.sin(.9 * q))
        x = .58 + .20 * (sl * np.sin(5 * q) + (1 - sl) * .22 * np.sin(17 * q))
        y, z = 1.12 - .192 * np.cos(a), .98 + .192 * np.sin(a)
        A.put(LN, np.stack([np.column_stack([x - .006, y, z]), np.column_stack([x + .006, y, z])], 1).reshape(-1, 3))
        i = int(n * .78)
        PN.location = (x[i], y[i], z[i])
        cam((lerp(1.25, -.35, u), lerp(-.65, -.45, u), lerp(1.55, 1.30, u)), (lerp(.25, .02, u), 1.15, 1.08), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_all(S, T):
    """As for me... I sleep... with all of me... The lantern goes down; his head sinks to the side, deeper, deeper; he leans over the arm rest; out over the abyss."""
    P.air("nite27", 1.2, (0, 2.0, 2.9))
    st = O.stars(900, 110, big=1.2)
    A_ = P.Ride()
    moonlight()

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .25, 1.))
        A_.set(T, t, lt, 3.2, .7, .10 * k, bk=dict(x=lerp(0, .22, k), look=(0, -.5), wide=-.3, brow=-.3, nod=.10 + .22 * k, tilt=.10 + .55 * k, arms=(.9 - .7 * k, .9 - .8 * k), blink=.09 if u > .45 or .15 < u < .28 else 9), zk=dict(yaw=.1, brows=-.1, pitch=.0))
        cam((lerp(-.9, .25, u), lerp(-.30, -.05, u), lerp(3.05, 3.50, u)), (lerp(0, .15, u), 2.05, 3.24), 20, roll=lerp(.03, -.12, u))
        return {}
    return anim


def s_fall(S, T):
    """A snore, a slide, a long whistle: from above: he falls backwards out of the picture, asleep, arms out like a baby; below him the stars in the water come nearer; his goggles... his pillow after him."""
    P.air("nite27", 1.2, (0, 2, 0))
    st = O.stars(1100, 111, big=1.4)
    mirror(-26)
    b = P.burghi()
    pl = K.prim("torus", "plw", P.SAFF(), None, major_radius=.17, minor_radius=.062, major_segments=40)
    K.light("AREA", (-1.6, .6, 4.), 200, (.66, 1, .80), 1.6, (0, 2, 1)).visible_glossy = False
    K.light("AREA", (2.2, 3.2, 3.), 150, (1, .78, .42), 1.4, (0, 2, 0)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        k = u ** 1.5
        a = 2.2 * lt
        bu(T, t, lt, b, 0, 0, 0, look=(0, 0), wide=-.3, brow=.3, tilt=.1 * math.sin(3 * lt), arms=(2.6, 2.6), blink=.09)
        z = lerp(1.6, -6.5, k)
        b.location, b.rotation_euler = (.15 * math.sin(a), 2.0, z), (-1.15, .25 * math.sin(a), .7 * lt)
        pl.location, pl.rotation_euler = (.55 + .2 * math.sin(2 * a), 1.9, z + .9 + 1.4 * u), (a, .7 * a, 0)
        cam((lerp(.5, -.3, u), lerp(1.0, 1.4, u), lerp(3.6, 3.9, u)), (.05, 2.0, lerp(1.4, -4, u)), 22, roll=lerp(-.2, .5, u))
        return {}
    return anim


def s_hold(S, T):
    """Burghi! Hold on! Below the bird he hangs on the end of the saffron scarf, upside... wide awake, wheel paddling over the stars; above him Ziad leans over the edge and pulls."""
    P.air("nite27", 1.2, (0, 3, 1))
    st = O.stars(1000, 112, big=1.3)
    A_ = P.Ride(loc=(0, 3.4, 2.0), b=False)
    b = P.burghi()
    o, put = P.ribbon(50, .055, P.SAFF())
    K.light("AREA", (-2.4, -1.2, 3.4), 260, (.66, 1, .80), 2., (0, 3, 1.4)).visible_glossy = False
    K.light("AREA", (2.6, .2, 3.8), 220, (1, .78, .42), 2., (0, 3, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        st(t)
        A_.set(T, t, lt, 9., 1.0, -.30 + .08 * math.sin(3 * t), zk=dict(yaw=-.5, pitch=.30, lean=.16, brows=.8), zh=((.02, -.36, 1.22, -.6, .5), (-.40, -.30, 1.02, -.8, .4)))
        a = .35 * math.sin(2.6 * lt)
        top = Vector((-.55, 2.75, 2.55))
        c = top + Vector((1.55 * math.sin(a), -.35, -1.55 * math.cos(a) + .25 * ease(u)))
        bu(T, t, lt, b, 0, 0, 0, look=(.2, .9), wide=1, brow=-1, tilt=.12 * math.sin(9 * lt), arms=(2.95, 2.95), blink=9)
        b.location, b.rotation_euler = c + Vector((0, 0, -1.25)), (0, -a, .25)
        bpy.context.view_layer.update()
        h = (O.claw(-1) + O.claw(1)) / 2 + Vector((0, -.02, .02))
        q = np.linspace(0, 1, 50)[:, None]
        put(np.array(top) * (1 - q) + np.array(h) * q + np.column_stack([.05 * np.sin(5 * q[:, 0] - 5 * t), 0 * q[:, 0], 0 * q[:, 0]]) * np.sin(PI * q), (.9, .1, 0))
        cam((lerp(-1.9, .1, u), lerp(-.9, -.6, u), lerp(.55, 1.35, u)), (lerp(-.5, -.35, u), 3, lerp(1.75, 1.70, u)), 18, roll=lerp(.12, -.05, u))
        return {}
    return anim
