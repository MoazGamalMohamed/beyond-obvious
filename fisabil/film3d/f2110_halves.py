"""FILM 21, scene 10: two halves.

Lines: (a paper knife falls; splat) 0 B woe is me! I have cut the employee in two halves! | 1 Z do not cry. Wait two minutes | 2 B the wound has closed! And now I have two! | 3 Z every piece becomes a whole creature | 4 B for ONE salary! I am a great manager! |
5 Z and if he is hungry or thirsty, he dries up and sleeps | 6 B he has become like old bread! Has he died? | 7 Z spray a little water on him (two sprays; a small yawn of bubbles) | 8 B he has woken up! Good morning! | 9 Z and some slept a whole month, then woke... and had not forgotten the lesson | 10 B and I sleep one night and forget where the office is!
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
SOURCES = [(2, 2, "Paris Zoo"), (3, 3, "CNRS"), (5, 5, "CNRS"), (9, 9, "Phil. Trans. B 2019")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_knife)), dict(t0=w(0) - .3, f=live(s_woe)), dict(t0=w(1) - .3, f=live(s_wait)), dict(t0=w(2) - .3, f=live(s_healed)), dict(t0=w(3) - .3, f=live(s_pieces)), dict(t0=w(4) - .3, f=live(s_salary)),
            dict(t0=w(5) - .3, f=live(s_dry)), dict(t0=w(6) - .3, f=live(s_bread)), dict(t0=w(7) - .3, f=live(s_spray)), dict(t0=w(8) - .3, f=live(s_awake)), dict(t0=w(9) - .3, f=live(s_month)), dict(t0=w(10) - .3, f=live(s_forget))]


def archive(k=1., y=2.8, cols=19, rows=14, x0=-5.2, open_=(), tgt=(0, .5, 1.1), window=False):
    """The archive: a wall of small walnut drawers up to the ceiling, brass handles, a ladder on a rail, green lamps. open_ = (col, row) left out for real drawers."""
    A.air("plain", .7 * k)
    K.prim("cube", "fl", mat("y_arf", (.075, .040, .018), .32, bump=.15, bscale=6, col2=(.11, .060, .025), cscale=3), None, loc=(0, 1, -.02), scale=(8, 6, .02), size=2)
    w_, d, g = .56, .34, Y.GOLD()
    B, H = [], []
    for i in range(cols):
        for j in range(rows):
            if (i, j) in open_:
                continue
            x, zz = x0 + w_ * (i + .5), .10 + d * (j + .5)
            B.append((x, y, zz, w_ / 2 - .022, .03, d / 2 - .020))
            H.append((x, y - .046, zz - .02, .045, .012, .010))
    Y.boxes("ar", B, mat("y_arw", (.20, .085, .028), .42, bump=.35, bscale=9, col2=(.14, .055, .018), cscale=4), None, 0, 1, .014)
    Y.boxes("ar", H, g, None, 0, 1, .006)
    Y.boxes("ar", [(x - .0, y - .034, zz + .055, .07, .006, .030) for (x, _, zz, *_r) in B], Y.PAPER(), None, 0, 1, .002)
    K.prim("cube", "ar", Y.INK(), None, loc=(0, y + .06, 2.6), scale=(6, .02, 2.8), size=2)
    K.tube("ar", [(-6, y - .10, 3.4), (0, y - .10, 3.4), (6, y - .10, 3.4)], .022, g)
    for x in (-2.6, 0, 2.6):
        K.tube("la", [(x, 1.3, 5.2), (x, 1.3, 4.0), (x, 1.3, 2.95)], .010, Y.INK())
        K.prim("cone", "la", Y.GREEN(), None, loc=(x, 1.3, 2.88), radius1=.30, radius2=.05, depth=.18, vertices=70)
        K.prim("uv_sphere", "la", Y.AMB(), None, loc=(x, 1.3, 2.80), radius=.085, segments=26, ring_count=16)
        K.light("POINT", (x, 1.2, 2.66), 80 * k, (1, .74, .40), .12)
    A.key(1.05 * k, tgt)


def ladder(x, y=2.62, h=3.5):
    E = K.empty("ld", (x, y, 0))
    w_ = Y.WALN()
    for s_ in (-1, 1):
        K.tube("ld", [(s_ * .24, -.62, .02), (s_ * .24, -.30, h / 2), (s_ * .24, 0, h)], .026, w_, E)
    for i in range(1, 11):
        f = i / 11
        K.prim("cylinder", "ld", w_, E, loc=(0, -.62 * (1 - f), h * f), rot=(0, PI / 2, 0), radius=.018, depth=.48, vertices=20)
    return E


def table(z=.80, w=.95, d=.42, y=.40):
    Y.boxes("tb", [(0, y, z - .03, w, d, .03), (-w + .08, y, z / 2 - .03, .05, d - .06, z / 2 - .03), (w - .08, y, z / 2 - .03, .05, d - .06, z / 2 - .03)], mat("y_dk", (.34, .16, .05), .45, bump=.3, bscale=9), None, 0, 1, .012)


def s_knife(S, T):
    """Burghi's sneeze shakes the picture; the brass paper knife slides off its stand, turns over twice in slow motion before the drawers, and falls between the applicant's two raised arms: splat."""
    archive(tgt=(0, .4, 1.3))
    table()
    KN = K.empty("kn", (0, 0, 0))
    K.mesh("kn", [(-.030, 0, .02), (.030, 0, .02), (.024, 0, -.30), (0, 0, -.40), (-.024, 0, -.30), (0, -.012, .02), (0, -.010, -.36), (0, .012, .02), (0, .010, -.36)], [(0, 5, 6, 4), (5, 1, 2, 6), (4, 6, 3), (6, 2, 3), (0, 4, 8, 7), (7, 8, 2, 1), (4, 3, 8), (8, 3, 2)], Y.STEEL(), KN, smooth=False)
    K.prim("cylinder", "kn", Y.GOLD(), KN, loc=(0, 0, .13), radius=.026, depth=.20, vertices=40, bevel=.006)
    K.prim("uv_sphere", "kn", Y.GOLD(), KN, loc=(0, 0, .25), radius=.036, segments=26, ring_count=16)
    K.prim("cube", "kn", Y.GOLD(), KN, loc=(0, 0, .025), scale=(.070, .016, .012), size=2, bevel=.005)
    B = Y.Blob((0, .40, .80), None, True, 5, 2)
    L_, R_ = Y.Blob((0, .40, .80), None, False, 5, 1), Y.Blob((0, .40, .80), None, False, 6, 1)
    b = Y.burghi()
    n = 60
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.88, .52, .03), .12, "du")

    def anim(t, lt, u):
        k = seg(u, .16, .60)
        sn = math.sin(PI * seg(u, .04, .20))
        bu(T, t, lt, b, .95, 1.35, -.5, z=.10, look=(-.5, -.3 if u > .3 else 0), wide=lerp(-.6, 1, seg(u, .22, .30)), brow=lerp(-1, 1, seg(u, .22, .30)), nod=.45 * sn, arms=(1.0 + 1.2 * seg(u, .24, .4), 1.0 + 1.2 * seg(u, .24, .4)), blink=9)
        z = lerp(2.75, 1.20, k ** 1.7)
        hit = seg(u, .60, .62)
        KN.location, KN.rotation_euler = (.0, .40, lerp(z, 1.18, hit)), (0, (1 - k) * 12.57 + .03 * math.sin(lt * 60) * math.exp(-18 * max(0, u - .6)) * (hit > 0), 0)
        g = math.sin(lt * 6)
        cut = u > .605
        for o in (B,):
            for c in (o.o, *[x for y in o.AR for x in y]):
                c.hide_render = cut
            for c in o.T.children:
                c.hide_render = cut
        if not cut:
            B.set(t, .24, .38, (0, 0), ((-.27, -.06, .50 + .03 * g), (.27, -.06, .50 - .03 * g)), .12, pw=3.)
        f = seg(u, .60, .80)
        s = ease(f)
        for o, sd in ((L_, -1), (R_, 1)):
            for c in (o.o, *o.AR[0]):
                c.hide_render = not cut
            if cut:
                o.E.location.x = sd * lerp(.10, .30, s)
                o.set(t, .19, lerp(.36, .22, s) + .04 * math.sin(f * 9) * (1 - f), (-sd * .06 + sd * .12 * s, 0), [(sd * .24, -.05, lerp(.46, .14, s))], .16, pw=3.)
        a = q[:, 0] * 6.28
        DU.set(np.column_stack([.55 * f * np.cos(a) * q[:, 1], .38 + .4 * f * np.sin(a) * q[:, 1], 1.0 + 1.3 * f * q[:, 2] - 1.6 * f * f]), (.006 + .012 * q[:, 3]) * (0 < f < 1) + 1e-6)
        sh = (.03 * math.sin(lt * 50) * sn) + .02 * math.sin(lt * 70) * math.exp(-20 * max(0, u - .6)) * cut
        cam((lerp(-.9, .25, ease(u)) + sh, lerp(-1.5, -1.25, u), lerp(1.7, 1.45, u) + sh), (.10, .45, lerp(1.55, 1.10, ease(seg(u, .15, .65)))), 23, roll=lerp(-.09, .05, u))
        return {}
    return anim


def halves(d=.30, tie=True, y=.40, z=.80):
    return Y.Blob((-d, y, z), None, tie, 5, 2), Y.Blob((d, y, z), None, False, 6, 2)


def s_woe(S, T):
    """I have cut the employee in two halves! Burghi with both hands at his head behind the table, a half drop left and one right, each with one raised arm; his look flies between them."""
    archive()
    table()
    L_, R_ = Y.Blob((-.32, .36, .80), None, False, 5, 1), Y.Blob((.32, .36, .80), None, False, 6, 1)
    b = Y.burghi()

    def anim(t, lt, u):
        s = math.sin(lt * 4.4)
        q = math.sin(lt * 19) * .010
        for o, sd in ((L_, -1), (R_, 1)):
            o.E.location.x = sd * (.30 + .02 * s)
            o.set(t, .19, .24 + .02 * math.sin(lt * 5 + sd), (sd * .04, 0), [(sd * .23, -.05, .16 + .07 * max(0, sd * s))], .18, pw=3.)
        bu(T, t, lt, b, .02 + q, 1.22, .10 * s, z=.26, look=(.7 * s, -.6), wide=1, brow=1, tilt=.12 * s, nod=.08, arms=(2.35 + .1 * s, 2.35 - .1 * s), shake=.5, blink=lt - 1.9)
        cam((lerp(.9, -.4, ease(u)), lerp(-1.3, -1.05, u), lerp(1.2, 1.5, u)), (0, .8, lerp(1.18, 1.25, u)), 24, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_wait(S, T):
    """Do not cry. Wait two minutes. Ziad puts an egg timer on the table; behind it, big, the torn yellow edge knits together: strand to strand, smooth."""
    archive()
    table()
    L_ = Y.Blob((.30, .42, .80), None, False, 5, 1)
    ST = [K.tube("st", [(0, 0, 0)] * 4, .014, Y.SLIME(), None, [1.5, .8, .8, 1.5]) for _ in range(9)]
    z = Y.ziad((0, 0, 0), 0)
    EG = K.empty("eg", (0, 0, 0))
    K.prim("cylinder", "eg", Y.GREEN(), EG, loc=(0, 0, .05), radius=.095, depth=.10, vertices=60, bevel=.02)
    HD = K.empty("ehd", (0, 0, .10), EG)
    K.prim("uv_sphere", "eg", Y.RUST(), HD, scale=(.092, .092, .062), segments=50, ring_count=30)
    K.prim("cube", "eg", A.CREAM(), HD, loc=(0, 0, .062), scale=(.062, .012, .014), size=2, bevel=.006)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "eg", A.CREAM(), EG, loc=(.097 * math.sin(a), -.097 * math.cos(a), .055), rot=(0, 0, a), scale=(.004, .003, .016 if i % 3 else .026), size=2)

    def anim(t, lt, u):
        k = ease(seg(u, .06, .30))
        z.location, z.rotation_euler = (-.55, 1.20, 0), (0, 0, .30)
        i = Matrix.Rotation(-.30, 4, "Z") @ Matrix.Translation((.55, -1.20, 0))
        c = Vector((-.22, .38, .94)).lerp(Vector((-.50, .62, 1.25)), 1 - k)
        p = i @ (c + Vector((0, .02, .10)))
        rel = ease(seg(u, .36, .50))
        zi(T, t, z, (lerp(p.x, .32, rel), lerp(p.y, -.34, rel), lerp(p.z, 1.14, rel), -.4 * rel, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=.15 * (1 - rel), pitch=.22, brows=.5, blink=lt - 1.2)
        EG.location = c - Vector((0, 0, .14 * (1)))
        HD.rotation_euler.z = -lt * 1.2 * (u > .3)
        g = math.sin(lt * 3)
        m = ease(seg(u, .25, .95))
        L_.set(t, .22, .30, (.02 * g, 0), [(.26, -.05, .22 + .04 * g)], .16, pw=3.)
        for j, o in enumerate(ST):                                                     # the wound: threads that draw together
            a = -.95 + .24 * j
            y, zz = .42 - .19 * math.cos(a) * .9, .83 + .032 * j
            gap = lerp(.075, .0, max(0, min(1, m * 1.6 - .08 * j)))
            x = .20 + .025 * math.sin(j * 2)
            r = Vector((x - gap, y - .02, zz)), Vector((x + gap, y - .02, zz + .01))
            A.pts(o, [r[0], r[0].lerp(r[1], .33) + Vector((0, -.012, .006 * g)), r[0].lerp(r[1], .66) + Vector((0, -.012, -.006 * g)), r[1]])
            o.hide_render = gap <= .003
        cam((lerp(-.8, .45, ease(u)), lerp(-1.1, -.80, u), lerp(1.25, 1.35, u)), (lerp(-.22, .02, u), .62, lerp(1.16, 1.12, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_healed(S, T):
    """The wound has closed! And now I have two! Two round whole drops bow to each other; Burghi hangs a second tie round the second, counts with two fingers."""
    archive()
    table()
    L_, R_ = Y.Blob((-.32, .36, .80), None, True, 5, 2), Y.Blob((.32, .36, .80), None, True, 6, 2)
    b = Y.burghi()

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        for o, sd in ((L_, -1), (R_, 1)):
            w_ = .10 * math.sin(PI * seg(u, .30, .55))
            o.set(t, .19, .30, (-sd * w_, 0), ((-.21, -.06, .32 + .07 * s * sd), (.21, -.06, .32 - .07 * s * sd)), .10, pw=3.)
        k = ease(seg(u, .08, .28))
        for c in R_.T.children:
            c.hide_render = k < .5
        h = abs(math.sin(lt * 6))
        bu(T, t, lt, b, lerp(.10, 0, k), 1.20, .08 * s, z=.24 + .06 * h * (u > .5), look=(lerp(.4, 0, seg(u, .5, .6)), lerp(-.7, -.1, seg(u, .4, .6))), wide=.8, brow=1, tilt=.09 * s, arms=(lerp(1.0, 1.9, seg(u, .4, .55)), lerp(1.35, 1.9, seg(u, .4, .55))), blink=lt - 1.1)
        cam((lerp(-.9, .6, ease(u)), lerp(-1.25, -1.1, u), lerp(1.45, 1.3, u)), (0, .8, lerp(1.18, 1.24, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_pieces(S, T):
    """Every piece becomes a whole creature. Ziad sows yellow crumbs along the edge of an open drawer front row; plop, plop, plop: six little drops stand up one after the other and raise their arms."""
    archive()
    table(.80, 1.35, .42)
    BB = [Y.Blob((-1.05 + .42 * i, .36 + .06 * math.sin(i * 2), .80), None, False, 3 + i, 2) for i in range(6)]
    z = Y.ziad((0, 0, 0), 0)
    CR = [K.prim("ico_sphere", "cr", Y.SLIME(), None, subdivisions=4, radius=.045) for _ in range(6)]

    def anim(t, lt, u):
        x = lerp(-1.15, 1.05, seg(u, .02, .62))
        z.location, z.rotation_euler = (x + .30, 1.22, .012 * abs(math.sin(lt * 7))), (0, 0, .0)
        g = math.sin(lt * 7)
        zi(T, t, z, (.28, -.28, 1.05 + .02 * g, .1, .2), (-.30, -.62, 1.16 + .03 * g, -.1, .8), 1, yaw=-.15, pitch=.24, brows=.6, blink=lt - 2.)
        for i, (B, c) in enumerate(zip(BB, CR)):
            t0 = .06 + .100 * i
            f = seg(u, t0, t0 + .06)
            k = seg(u, t0 + .07, t0 + .22)
            e = ease(k) + .25 * math.sin(PI * k)
            p = B.E.location
            c.hide_render = f <= 0 or k > .3
            c.location = (p.x, p.y, lerp(1.12, .84, f * f))
            on = k > 0
            for o in (B.o, *[y for q in B.AR for y in q]):
                o.hide_render = not on
            if on:
                w_ = math.sin(lt * 6 + i)
                a = ease(seg(k, .6, 1))
                B.set(t, .06 + .095 * e, .05 + .20 * e, (.02 * w_, 0), ((-.17, -.05, lerp(.08, .30, a) + .03 * w_), (.17, -.05, lerp(.08, .30, a) - .03 * w_)), .10, pw=3.)
                for q in B.AR:
                    q[1].scale = (.045,) * 3
        cam((lerp(-1.5, .7, ease(u)), lerp(-1.4, -1.6, u), lerp(1.25, 1.55, u)), (lerp(-.55, .0, ease(u)), .75, lerp(1.10, 1.08, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_salary(S, T):
    """For ONE salary! I am a great manager! Burghi high on the ladder with one single coin; below the two drops stretch up for it from both sides; he polishes it on his waistcoat."""
    archive()
    ladder(-.05)
    b = Y.burghi()
    CN = K.empty("cn", (0, 0, 0))
    K.prim("cylinder", "cn", Y.GOLD(), CN, rot=(PI / 2, 0, 0), radius=.085, depth=.016, vertices=70, bevel=.005)
    K.prim("torus", "cn", Y.GOLD(), CN, loc=(0, -.008, 0), rot=(PI / 2, 0, 0), major_radius=.068, minor_radius=.005, major_segments=60)
    K.mesh("cn", [(-.03, -.012, -.02), (0, -.012, .035), (.03, -.012, -.02)], [(0, 1, 2)], Y.SAFF(), CN, smooth=False)
    L_, R_ = Y.Blob((-.55, 1.55, 0), None, True, 5, 1), Y.Blob((.55, 1.55, 0), None, True, 6, 1)

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = ease(seg(u, .08, .22))
        bu(T, t, lt, b, -.05, 1.85, .10 * s, z=lerp(.70, .92, k), look=(.35, .1 - .4 * seg(u, .7, .8)), wide=.2, brow=lerp(.4, -.3, k), nod=-.10, tilt=.08 * s, arms=(.7, lerp(1.2, 2.35, k)), blink=lt - 1.3)
        bpy.context.view_layer.update()
        CN.location, CN.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, .10)), (0, 0, lt * 3)
        for o, sd in ((L_, -1), (R_, 1)):
            w_ = math.sin(lt * 7 + sd)
            o.set(t, .24, .62 + .06 * w_, (-sd * .08, 0), [(-sd * .10 + .02 * w_, -.10, 1.02 + .10 * w_)], .10, pw=3.)
        cam((lerp(1.2, -.5, ease(u)), lerp(-1.4, -1.1, u), lerp(.65, 1.55, u)), (0, 1.7, lerp(1.35, 1.72, u)), 22, roll=lerp(.09, -.06, u))
        return {}
    return anim


def crust():
    return mat("y_cru", (.34, .17, .035), .95, bump=1., bscale=34, col2=(.20, .085, .018), cscale=9)


class Dryer(Y.Blob):
    """A drop that can dry: dry(k) 0 = fresh and yellow, 1 = a brown wrinkled crust."""

    def __init__(self, loc, seed=5, tie=False, name="y_dry"):
        self.m = K.pbr(name, (.74, .40, .001), .18, coat=.6)
        super().__init__(loc, None, tie, seed, 2, self.m)
        self.b = self.m.node_tree.nodes["Principled BSDF"]

    def dry(self, t, k, arms=None, r=.23, h=.36):
        c = np.array([.74, .40, .001]) * (1 - k) + np.array([.20, .090, .020]) * k
        self.b.inputs["Base Color"].default_value = (*c, 1)
        self.b.inputs["Roughness"].default_value = lerp(.18, .95, k)
        for nm in ("Coat Weight", "Clearcoat"):
            if nm in self.b.inputs:
                self.b.inputs[nm].default_value = .6 * (1 - k)
        self.set(t * (1 - k), lerp(r, r * 1.12, k), lerp(h, .075, ease(k)), (0, 0), arms if k < .45 else None, lerp(.12, .24, k), vein=lerp(.05, .30, k), pw=3.)


def s_dry(S, T):
    """If he is hungry or thirsty he dries up and sleeps. An empty plate, an empty glass; the light runs over the table like an hour; the yellow sinks, wrinkles, turns to a brown crust; Ziad lays a tiny blanket of paper over it."""
    archive()
    table()
    D_ = Dryer((.12, .38, .80))
    V.lathe("pl", [(0, .0), (.10, 0), (.17, .018), (.172, .024), (.10, .008), (0, .008)], A.CREAM(), None, n=70).location = (-.40, .30, .80)
    V.lathe("gs", [(0, 0), (.040, 0), (.052, .15), (.049, .15), (.036, .008), (0, .008)], K.pbr("y_gl", (.80, .92, .70), .02, coat=1., alpha=.16), None, n=50).location = (.52, .26, .80)
    z = Y.ziad((0, 0, 0), 0)
    PP = K.mesh("pp", [(-.17 + .34 * i / 12, -.13 + .26 * j / 8, .03 * math.cos(i * .5 - 3) * math.cos(j * .6 - 2.4)) for i in range(13) for j in range(9)], [(i * 9 + j, (i + 1) * 9 + j, (i + 1) * 9 + j + 1, i * 9 + j + 1) for i in range(12) for j in range(8)], Y.PAPER(), None)
    PP.modifiers.new("s", "SOLIDIFY").thickness = .004
    SN = K.light("SPOT", (0, 0, 4), 420, (1, .72, .34), .10)

    def anim(t, lt, u):
        k = seg(u, .10, .62)
        a = lerp(-1.1, 1.1, seg(u, 0, .7))
        SN.location = (2.6 * math.sin(a), -.6, 1.0 + 2.6 * math.cos(a))
        SN.rotation_euler = (Vector((.1, .4, .8)) - SN.location).to_track_quat("-Z", "Y").to_euler()
        g = math.sin(lt * 3)
        s = 1 - k
        D_.dry(t, k, ((-.26, -.06, .10 + .32 * s + .03 * g), (.26, -.06, .10 + .32 * s - .03 * g)))
        c = ease(seg(u, .66, .88))
        z.location, z.rotation_euler = (.05, 1.30, 0), (0, 0, .0)
        p = Vector((.12, .36, lerp(1.32, .93, c)))
        PP.location, PP.rotation_euler = p, (.25 * (1 - c), .04 * g * (1 - c), .1)
        h = p - Vector((.05, 1.30, 0))
        zi(T, t, z, (h.x + .17, h.y + .10, h.z + .02, .2, .8), (h.x - .17, h.y + .10, h.z + .02, .2, .8), 1, yaw=.05, pitch=.28, brows=.2, blink=lt - 2.1)
        cam((lerp(.95, -.45, ease(u)), lerp(-1.15, -.85, u), lerp(1.5, 1.35, u)), (.04, .60, lerp(1.16, 1.10, u)), 24, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_bread(S, T):
    """He has become like old bread! Has he died? Burghi holds the crust to his ear, knocks on it: crumbs; his lower lid trembles."""
    archive()
    b = Y.burghi()
    E = K.empty("cr", (0, 0, 0))
    o = K.prim("ico_sphere", "cr", crust(), E, subdivisions=6, radius=1)
    for v in o.data.vertices:
        c = v.co
        k = 1 + .16 * K.fbm(c.x * 2.4, c.y * 2.4, c.z * 2.4, 3) + .05 * abs(K.fbm(c.x * 9, c.y * 9, 3, 2))
        v.co = Vector((c.x * .20, c.y * .16, c.z * .055)) * k
    n = 50
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.30, .14, .03), .0, "du")

    def anim(t, lt, u):
        s = math.sin(lt * 13) * (.30 < u < .62)
        k = seg(u, .66, .74)
        g = math.sin(lt * 2.4)
        bu(T, t, lt, b, .0, .95, .12 - .2 * k, z=.18, look=(lerp(.8, .1, k), lerp(-.1, .1, k)), wide=lerp(.3, 1, k), brow=lerp(-.4, 1, k), tilt=lerp(-.20, .10 * g, k), arms=(1.55 + .15 * max(0, s), 1.95), blink=lt - .6)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        E.location, E.rotation_euler = h + Vector((.02, -.05, .06 + .01 * s)), (.9, .3 + .05 * s, .3)
        f = (q[:, 0] + lt * 1.3) % 1
        DU.set(np.column_stack([h.x + .25 * (q[:, 1] - .5), h.y - .08 + .12 * (q[:, 2] - .5), h.z + .02 - 1.3 * f * f]), (.003 + .006 * q[:, 3]) * (u > .32) * (u < .9) + 1e-6)
        cam((lerp(-.8, .55, ease(u)), lerp(-1.15, -.85, u), lerp(1.35, 1.5, u)), (.08, .95, lerp(1.38, 1.42, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_spray(S, T):
    """Spray a little water on him. Ziad with a brass spray bottle: psst, psst: silver mist over the crust; the brown wells up, turns yellow; one bubble, two."""
    archive()
    table()
    D_ = Dryer((.20, .38, .80))
    z = Y.ziad((0, 0, 0), 0)
    BT = K.empty("bt", (0, 0, 0))
    V.lathe("bt", [(0, -.17), (.055, -.17), (.062, -.15), (.062, -.05), (.024, .0), (.022, .03), (0, .03)], Y.GREEN(), BT, n=50)
    Y.boxes("bt", [(.02, 0, .055, .050, .020, .020), (-.035, 0, .02, .008, .010, .045)], Y.GOLD(), BT, 0, 1, .006)
    K.prim("cylinder", "bt", Y.GOLD(), BT, loc=(.085, 0, .058), rot=(0, PI / 2, 0), radius=.010, depth=.04, vertices=20)
    n = 420
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.62, .88, .76), .35, "du")
    FZ = Y.Fizz(6, 3)

    def anim(t, lt, u):
        t1, t2 = .44, .60
        ps = max(math.sin(PI * seg(u, t1, t1 + .10)), math.sin(PI * seg(u, t2, t2 + .10)))
        z.location, z.rotation_euler = (-.62, 1.10, 0), (0, 0, .60)
        i = Matrix.Rotation(-.60, 4, "Z") @ Matrix.Translation((.62, -1.10, 0))
        k = ease(seg(u, .05, .30))
        c = Vector((-.30, .44, 1.20)).lerp(Vector((-.44, .62, 1.02)), 1 - k)
        p = i @ (c + Vector((0, .03, -.02)))
        zi(T, t, z, (p.x, p.y, p.z - .02 * ps, .0, 1.0), (-.30, -.19, .98, 1.05, .35), 1, yaw=.22, pitch=.22, brows=.5, blink=lt - 1.4)
        BT.location, BT.rotation_euler = c, (0, .35 + .06 * ps, 0)
        d = 1 - .45 * ease(seg(u, t1 + .05, t1 + .18)) - .55 * ease(seg(u, t2 + .06, .92))
        w_ = ease(seg(u, .82, .97))
        D_.dry(t, d, ((-.26, -.06, .20 + .24 * w_), (.26, -.06, .20 + .24 * w_)))
        f = np.where(q[:, 0] < .5, np.clip((u - t1 - .05 * q[:, 1]) / .16, 0, 1), np.clip((u - t2 - .05 * q[:, 1]) / .16, 0, 1))
        a = q[:, 2] * 6.28
        r = .16 * f * q[:, 3] ** .5
        DU.set(np.column_stack([-.20 + .42 * f, .42 + r * np.sin(a), 1.24 - .06 * f - .30 * f * f + r * np.cos(a)]), (.0025 + .004 * q[:, 1]) * ((f > 0) & (f < 1)) + 1e-6)
        FZ.set(t, t - lt + .80 * lt / max(u, .01), (.20, .30, .92), .06)
        cam((lerp(-.95, .35, ease(u)), lerp(-1.05, -.80, u), lerp(1.45, 1.30, u)), (lerp(-.12, .06, u), .62, lerp(1.18, 1.08, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_awake(S, T):
    """He has woken up! Good morning! The drop stretches, long as a cat, both arms out of an open drawer as out of a bed; Burghi pulls a string: a little sun of brass comes down over it."""
    archive(open_=((9, 3), (10, 3), (9, 2), (10, 2)))
    E = K.empty("dr", (.40, 2.25, 1.06))
    w_ = mat("y_dk", (.34, .16, .05), .45, bump=.3, bscale=9)
    Y.boxes("dr", [(0, -.42, 0, .56, .03, .20), (-.53, 0, -.03, .02, .42, .15), (.53, 0, -.03, .02, .42, .15), (0, 0, -.17, .54, .42, .015)], w_, E, 0, 1, .012)
    K.prim("cube", "dr", Y.GOLD(), E, loc=(0, -.475, -.03), scale=(.09, .022, .018), size=2, bevel=.008)
    K.prim("uv_sphere", "dr", A.CREAM(), E, loc=(0, .10, .02), scale=(.46, .30, .10), segments=50, ring_count=26)
    B = Y.Blob((.0, .0, .09), E, True, 5, 2)
    b = Y.burghi()
    SN = K.empty("sn", (.40, 2.0, 2.6))
    K.prim("cylinder", "sn", Y.AMB(), SN, rot=(PI / 2, 0, 0), radius=.17, depth=.03, vertices=70)
    for i in range(14):
        a = i * PI / 7
        K.mesh("sn", [(.20 * math.cos(a - .12), 0, .20 * math.sin(a - .12)), (.20 * math.cos(a + .12), 0, .20 * math.sin(a + .12)), (.31 * math.cos(a), 0, .31 * math.sin(a))], [(0, 1, 2)], Y.GOLD(), SN, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("sn", [(0, 0, .2), (0, 0, 1.5), (0, 0, 3)], .006, A.CREAM(), SN)
    LL = K.light("POINT", (.4, 1.75, 2.2), 0, (1, .72, .30), .15)

    def anim(t, lt, u):
        k = ease(seg(u, .06, .40))
        g = math.sin(lt * 3.2)
        y = math.sin(PI * seg(u, .25, .75))
        B.set(t, .24 - .05 * y, .30 + .24 * y, (.05 * g, 0), ((-.28 - .08 * y, -.05, .36 + .28 * y), (.28 + .08 * y, -.05, .36 + .28 * y - .04 * g)), .12, pw=3.)
        SN.location.z, SN.rotation_euler.y = lerp(3.0, 2.12, k), .15 * math.sin(lt * 2.4) * (1 - .5 * k)
        LL.data.energy = 60 * k
        bu(T, t, lt, b, -.62, 1.85, .35 + .1 * g, z=.22 + .04 * abs(math.sin(lt * 6)), look=(.6, .0), wide=.7, brow=1, tilt=.10 * g, arms=(lerp(2.3, 1.7, k) + .2 * g, 1.3), blink=lt - 1.2)
        cam((lerp(1.1, -.35, ease(u)), lerp(-.7, -.5, u), lerp(1.45, 1.65, u)), (-.02, 2.0, lerp(1.45, 1.50, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_month(S, T):
    """Some slept a whole month, then woke, and had not forgotten the lesson. The camera glides up the wall of drawers; a row of paper moons wanes and waxes over it; drawers slide open and yellow arms wave out of them; one of them walks straight over a ridge of salt."""
    C_ = [(7, 4), (9, 6), (11, 5), (8, 8), (10, 9)]
    archive(open_=C_)
    ladder(1.9, h=3.6)
    w_, d = .56, .34
    DR = []
    dk = mat("y_dk", (.34, .16, .05), .45, bump=.3, bscale=9)
    for n_, (i, j) in enumerate(C_):
        E = K.empty("dr", (-5.2 + w_ * (i + .5), 2.8, .10 + d * (j + .5)))
        Y.boxes("dr", [(0, 0, 0, w_ / 2 - .022, .03, d / 2 - .02), (-.24, .25, -.02, .012, .25, .11), (.24, .25, -.02, .012, .25, .11), (0, .25, -.12, .24, .25, .01)], dk, E, 0, 1, .010)
        K.prim("cube", "dr", Y.GOLD(), E, loc=(0, -.046, -.02), scale=(.045, .012, .010), size=2, bevel=.005)
        B = Y.Blob((0, .20, -.10), E, n_ == 1, 3 + n_, 2)
        DR.append((E, B, n_))
    MO = []
    for i in range(9):
        E = K.empty("mo", (0, 2.5, 0))
        K.prim("cylinder", "mo", Y.AMB(), E, rot=(PI / 2, 0, 0), radius=.11, depth=.012, vertices=60)
        ph = -1 + 2 * i / 8
        o = K.prim("cylinder", "mo", Y.GREEN(), E, loc=(.235 * (-1 if ph < 0 else 1) * (1 - abs(ph)), -.012, 0), rot=(PI / 2, 0, 0), radius=.118, depth=.012, vertices=60)
        if i == 4:
            o.location.x = .24
        MO.append(E)
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        for i, E in enumerate(MO):
            x = 2.9 - .52 * i + 3.4 * seg(u, 0, .55) - 1.8
            E.location = (-x, 2.42, 3.05 - .10 * (x) ** 2 * .3)
            E.rotation_euler.y = .08 * math.sin(lt * 2 + i)
        for E, B, n_ in DR:
            k = ease(seg(u, .34 + .06 * n_, .46 + .06 * n_))
            E.location.y = lerp(2.8, 2.38, k)
            g = math.sin(lt * 7 + n_ * 1.3)
            B.set(t, .14, lerp(.05, .24, k), (.02 * g, 0), ((-.15, -.05, lerp(.05, .32, k) + .04 * g), (.15, -.05, lerp(.05, .32, k) - .04 * g)), .10, pw=3.)
            for q in B.AR:
                q[1].scale = (.042,) * 3
        s = math.sin(lt * 2)
        z.location, z.rotation_euler = (-1.35, 1.75, 0), (0, 0, .30)
        zi(T, t, z, (.42, -.30, 1.36 + .03 * s, -.9, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.30, pitch=-.12, brows=.7, blink=lt - 2.6)
        cam((lerp(-1.5, .5, ease(u)), lerp(-1.0, -.65, u), lerp(1.1, 1.9, u)), (lerp(-.7, .0, ease(u)), 2.3, lerp(1.45, 2.15, ease(u))), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_forget(S, T):
    """I sleep one night and forget where the office is! Burghi in his nightcap with a candle and a pillow under his arm opens one drawer after the other and looks in for his office; he shuts his own tie in."""
    C_ = (8, 3)
    archive(.6, open_=(C_,))
    b = Y.burghi()
    NC = K.tube("nc", [(0, 0, 0)] * 5, .17, Y.SAFF(), None, [1.05, .95, .65, .35, .12])
    PB = K.prim("uv_sphere", "nc", A.CREAM(), None, radius=.055, segments=26, ring_count=16)
    w_, d = .56, .34
    E = K.empty("dr", (-5.2 + w_ * 8.5, 2.8, .10 + d * 3.5))
    Y.boxes("dr", [(0, 0, 0, w_ / 2 - .022, .03, d / 2 - .02), (-.24, .25, -.02, .012, .25, .11), (.24, .25, -.02, .012, .25, .11), (0, .25, -.12, .24, .25, .01)], mat("y_dk", (.34, .16, .05), .45, bump=.3, bscale=9), E, 0, 1, .010)
    K.prim("cube", "dr", Y.GOLD(), E, loc=(0, -.046, -.02), scale=(.045, .012, .010), size=2, bevel=.005)
    CA = K.empty("ca", (0, 0, 0))
    V.lathe("ca", [(0, 0), (.09, 0), (.10, .015), (.03, .02), (.03, .04), (0, .04)], Y.GOLD(), CA, n=50)
    K.prim("cylinder", "ca", A.CREAM(), CA, loc=(0, 0, .11), radius=.022, depth=.15, vertices=30)
    FL = K.prim("uv_sphere", "ca", Y.AMB(), CA, loc=(0, 0, .225), scale=(.014, .014, .036), segments=20, ring_count=14)
    LL = K.light("POINT", (0, 0, .28), 30, (1, .62, .22), .05)
    LL.parent = CA

    def anim(t, lt, u):
        g = math.sin(lt * 2.6)
        k = ease(seg(u, .10, .28)) * (1 - ease(seg(u, .56, .64)))
        E.location.y = lerp(2.8, 2.36, k)
        r = seg(u, .64, .74)
        bu(T, t, lt, b, E.location.x - .42 + .04 * g, 1.72, lerp(.75, .0, ease(r)), z=.08, look=(lerp(.5, 0, r), lerp(-.35, .05, r)), wide=lerp(.2, .8, r), brow=lerp(.6, 1, r), nod=.12 * k, tilt=.10 * g, arms=(lerp(1.25, 1.45, r), lerp(1.45, 1.1, r)), blink=lt - 1.)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["phat"].matrix_world
        A.pts(NC, [tuple(M_ @ Vector(p)) for p in ((0, 0, .08), (0, 0, .20), (.08, .02, .32), (.22, 0, .34 + .02 * g), (.34, -.03, .20 + .04 * g))])
        PB.location = M_ @ Vector((.36, -.03, .15 + .05 * g))
        CA.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.04, .02))
        FL.scale.z = .036 * (1 + .15 * math.sin(lt * 17))
        LL.data.energy = 30 * (1 + .08 * math.sin(lt * 23))
        cam((lerp(-1.6, -.2, ease(u)), lerp(-.35, -.15, u), lerp(1.45, 1.3, u)), (E.location.x - .26, 1.95, lerp(1.22, 1.20, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim
