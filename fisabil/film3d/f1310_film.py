"""FILM 13, scene 10: the film that runs backwards.

Lines: 0 B I did not understand! How can anyone go back? | 1 Z imagine a butterfly, hit by the wind | (it folds up and is a caterpillar again) 2 B it has become a caterpillar again! | 3 Z and when the wind calms down, it grows up once more | 4 Z this does not happen to a butterfly. But it happens to this little one |
5 B and what about her body? She had arms and a bell! | 6 Z her cells change their job | 7 B as if the cook went to sleep and woke up as a carpenter! | 8 Z well done! And that is very rare in the world of animals | 9 B a hammer in one hand and a spoon in the other!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import grove as G
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(6, 6, "Natural History Museum"), (8, 8, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_tangle)), dict(t0=w(1) - .3, f=live(s_butterfly)), dict(t0=T.we(1) + .25, f=live(s_fold)), dict(t0=w(2) - .3, f=live(s_worm)), dict(t0=w(3) - .3, f=live(s_again)), dict(t0=w(4) - .3, f=live(s_little)), dict(t0=w(5) - .3, f=live(s_body)),
            dict(t0=w(6) - .3, f=live(s_cells)), dict(t0=w(7) - .3, f=live(s_cook)), dict(t0=w(8) - .3, f=live(s_rare)), dict(t0=w(9) - .3, f=live(s_both))]


def meadow(k=1.):
    """The world inside the film: warm evening light, hills, tall flowers. Returns the flowers."""
    K.world((.06, .055, .026), 1)
    G.H_.gradient((0, 40, -8), (220, 60), [(0, (.60, .16, .015)), (.22, (.90, .34, .03)), (.42, (.80, .52, .12)), (.62, (.12, .42, .32)), (1, (.02, .22, .24))], 1.)
    gr = Q.mat("mdw", (.035, .16, .035), .9, bump=.5, bscale=12, col2=(.10, .20, .02), cscale=1.5)
    n = 90
    v = [((i / (n - 1) - .5) * 40, -6 + 30 * j / (n - 1), .30 * K.fbm(i * .12, j * .12, 3., 3) + .035 * max(0, -6 + 30 * j / (n - 1)) ** 1.3) for j in range(n) for i in range(n)]
    K.mesh("mdw", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], gr)
    q, F = random.Random(6), []
    st = Q.mat("mds", (.07, .26, .05), .6)
    for i in range(34):
        x, y = q.uniform(-5, 5), q.uniform(.6, 7)
        E = K.empty("flw", (x, y, .05 + .035 * max(0, y) ** 1.3))
        h = q.uniform(.5, 1.2)
        K.tube("fl", [(0, 0, -.2), (.03, 0, h * .5), (0, 0, h)], .016, st, E)
        c = Q.mat("fc%d" % (i % 3), ((.95, .52, .04), (.60, .03, .008), (.90, .62, .20))[i % 3], .6, sss=.15)
        for k in range(7):
            a = 2 * PI * k / 7
            o = K.prim("uv_sphere", "fl", c, E, loc=(.10 * math.cos(a), -.02, h + .10 * math.sin(a)), scale=(.065, .014, .040), segments=16, ring_count=10)
            o.rotation_euler.y = -a
        K.prim("uv_sphere", "fl", Q.mat("fcc", (.18, .08, .02), .8), E, loc=(0, -.03, h), radius=.05, segments=20, ring_count=12)
        F.append((E, q.uniform(0, 6)))
    K.light("SUN", (4, -5, 6), 1.15 * k, (1, .74, .40), .05, (0, 0, .8))
    K.light("AREA", (-3, 3, 3), 160 * k, (.35, 1, .75), 2, (0, 0, 1)).visible_glossy = False
    return F


class Butterfly:
    """Orange and black, four wings on hinges. set(open 0..1, flap)."""

    def __init__(self, s=1., par=None):
        E = self.E = K.empty("btf", (0, 0, 0), par)
        E.scale = (s,) * 3
        bk, og, cr = Q.mat("bfk", (.02, .014, .010), .7), Q.mat("bfo", (.95, .33, .015), .6, sss=.2), Q.mat("bfc", (.95, .78, .36), .6)
        K.tube("bf", [(0, 0, -.22), (0, 0, 0), (0, 0, .16)], .035, bk, E, [.5, 1.1, 1])
        self.H = K.empty("bfh", (0, 0, .19), E)
        K.prim("uv_sphere", "bf", bk, self.H, radius=.055, segments=24, ring_count=16)
        Q.eyes(self.H, .028, .030, -.040, .012)
        self.W = []
        for s_ in (-1, 1):
            K.tube("bf", [(s_ * .02, 0, .04), (s_ * .06, -.01, .14), (s_ * .10, -.02, .20)], .006, bk, self.H)
            P = K.empty("bw", (0, 0, 0), E)
            for up in (0, 1):
                out = ((0, .02), (.16, .30), (.42, .42), (.55, .30), (.46, .08), (.20, -.02)) if up else ((0, -.02), (.26, .02), (.40, -.10), (.34, -.30), (.18, -.36), (.05, -.20))
                for k, (sc, m, dy) in enumerate(((1, bk, 0), (.80, og, -.006))):
                    n = 60
                    c = (sum(p[0] for p in out) / 6, sum(p[1] for p in out) / 6)
                    v = [(s_ * c[0], dy, c[1])]
                    for i in range(n):
                        f = i / n * 6
                        a, b, c_, d = (out[(int(f) + z) % 6] for z in (-1, 0, 1, 2))
                        r = f - int(f)
                        p = [.5 * ((2 * b[z]) + (-a[z] + c_[z]) * r + (2 * a[z] - 5 * b[z] + 4 * c_[z] - d[z]) * r * r + (-a[z] + 3 * b[z] - 3 * c_[z] + d[z]) * r ** 3) for z in (0, 1)]
                        v.append((s_ * (c[0] + (p[0] - c[0]) * sc), dy, c[1] + (p[1] - c[1]) * sc))
                    K.mesh("bw", v, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], m, P).modifiers.new("t", "SOLIDIFY").thickness = .004
                for i in range(5):
                    a = i * .22
                    x, z = (.50 - .05 * i, .33 - .055 * i) if up else (.36 - .055 * i, -.17 - .045 * i)
                    K.prim("uv_sphere", "bw", cr, P, loc=(s_ * x, -.008, z), scale=(.013, .004, .013), segments=12, ring_count=8)
            self.W.append((s_, P))

    def set(self, open_=1., flap=0.):
        for s_, P in self.W:
            P.rotation_euler.z = s_ * lerp(1.45, .15, open_) + s_ * flap
            P.scale = (1, 1, 1)


class Worm:
    """The caterpillar: ten rings, two big eyes, little boots. set(t, len 0..1)."""

    def __init__(self, s=1., par=None):
        E = self.E = K.empty("wrm", (0, 0, 0), par)
        E.scale = (s,) * 3
        c = [Q.mat("wm0", (.42, .55, .05), .5, coat=.3, sss=.2), Q.mat("wm1", (.95, .48, .04), .5, coat=.3, sss=.2)]
        self.R = []
        for i in range(10):
            R_ = K.empty("wr", (0, 0, 0), E)
            K.prim("uv_sphere", "wm", c[i % 2], R_, radius=.085 if i else .115, segments=36, ring_count=22)
            if 0 < i:
                for s_ in (-1, 1):
                    K.prim("uv_sphere", "wm", Q.mat("wmb", (.30, .06, .02), .4, coat=.5), R_, loc=(-.01, s_ * .055, -.080), scale=(.035, .024, .024), segments=16, ring_count=10)
            else:
                H = self.H = K.empty("wh", (0, 0, 0), R_)
                H.rotation_euler.z = -PI / 2 + .9
                Q.eyes(H, .046, .048, -.095, .035)
                for s_ in (-1, 1):
                    K.tube("wm", [(s_ * .03, 0, .10), (s_ * .05, 0, .17), (s_ * .08, -.01, .21)], .010, Q.mat("wmb", (.30, .06, .02), .4, coat=.5), H)
            self.R.append(R_)

    def set(self, t, k=1.):
        for i, R_ in enumerate(self.R):
            R_.location = (-.115 * i * k * (1 - .15 * math.sin(t * 5)), 0, .10 + .055 * max(0, math.sin(t * 5 - i * .9)) + (.05 if i == 0 else 0))
            R_.scale = (k ** .5 if i else 1,) * 3


def s_tangle(S, T):
    """How can anyone go back? A small cinema in the club; Burghi hangs in the film: brown strip with sprocket holes round neck, arms and wheel; the more he pulls, the more comes out of the projector."""
    bb = Q.hall(.72, 3.4, xs=(-3.4, 3.4))
    b = Q.burghi()
    fm = Q.mat("flm", (.10, .045, .015), .25, coat=.8)
    hol = Q.LAMP(1.1)
    n = 240
    ST = K.mesh("flm", [(0, 0, 0)] * (n * 2), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], fm)
    HO = [K.prim("cube", "flh", hol, None, scale=(.012, .003, .008), size=2) for _ in range(120)]
    PJ = K.empty("prj", (1.25, .55, .95))
    Q.box((0, 0, 0), (.30, .18, .22), Q.MARB(), PJ, bev=.03)
    K.prim("cylinder", "prj", Q.GOLD(), PJ, loc=(-.38, 0, .04), rot=(0, PI / 2, 0), radius=.09, depth=.18, vertices=40, bevel=.01)
    RL = []
    for x in (-.17, .20):
        R_ = K.empty("rl", (x, 0, .42), PJ)
        K.prim("torus", "rl", Q.GOLD(), R_, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.016, major_segments=60)
        for k in range(3):
            Q.box((0, 0, 0), (.185, .008, .018), Q.GOLD(), R_, (0, k * PI / 3, 0), .002)
        RL.append(R_)
    K.tube("prj", [(1.25, .55, .72), (1.25, .55, 0)], .035, Q.GOLD())
    SP = K.light("SPOT", (.75, .5, 1.0), 170, (1, .82, .48), .04, (-3, -.6, 1.4), None, 36)

    def P(s, lt):
        a = s * 5.2 * 2 * PI
        r = .30 + .07 * math.sin(a * 1.7 + lt)
        k = seg(s, .80, 1)
        p = Vector((-.45 + r * math.cos(a), r * math.sin(a), .30 + 1.05 * s + .03 * math.sin(a * 2 + lt * 3)))
        q = Vector((1.05, .40, 1.40))
        return p.lerp(q, k) + Vector((0, 0, -.35 * math.sin(PI * k)))

    def anim(t, lt, u):
        bb(t)
        co = []
        pt = [P(i / (n - 1), lt) for i in range(n)]
        for z in (-.045, .045):
            for i, p in enumerate(pt):
                co += (p.x, p.y, p.z + z)
        ST.data.vertices.foreach_set("co", co)
        ST.data.update()
        for j, o in enumerate(HO):
            i = min(n - 2, 2 * (j // 2) * 2)
            d = pt[i + 1] - pt[i]
            o.location = pt[i] + Vector((0, 0, .034 if j % 2 else -.034))
            o.rotation_euler = (0, 0, math.atan2(d.y, d.x))
        for R_ in RL:
            R_.rotation_euler.y = -lt * 7
        SP.data.energy = 170 * (1 + .12 * math.sin(lt * 50))
        w = math.sin(lt * 6)
        bu(T, t, lt, b, -.45, 0, .25 + .10 * w, look=(.4 * w, .1), wide=.6, brow=.6, tilt=.12 * w, arms=(1.8 + .4 * w, 1.8 - .4 * w), blink=lt - 1.2)
        cam((lerp(-1.4, .6, u), lerp(-3.5, -3.2, u), lerp(1.2, 1.5, u)), (.15, 0, 1.08), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_butterfly(S, T):
    """Imagine a butterfly, hit by the wind. Inside the film: an evening meadow, a big orange butterfly from flower to flower; then a gust: grass lies flat, petals shoot past, she somersaults."""
    F = meadow()
    B = Butterfly(1.15)
    q = np.random.default_rng(3)
    PT = [K.prim("uv_sphere", "pt", Q.mat("fc%d" % (i % 3), ((.95, .52, .04), (.60, .03, .008), (.90, .62, .20))[i % 3], .6, sss=.15), None, scale=(.05, .012, .030), segments=14, ring_count=8) for i in range(46)]
    A = q.uniform(0, 1, (46, 5))
    ST = [K.prim("cylinder", "gst", K.pbr("gst", (.95, 1, .85), .5, alpha=.35, emit=(.9, 1, .8), es=.5), None, rot=(0, PI / 2, 0), radius=.006, depth=1.6, vertices=8) for _ in range(9)]

    def anim(t, lt, u):
        g = ease(seg(u, .42, .55))
        for E, p in F:
            E.rotation_euler = (0, .06 * math.sin(lt * 2 + p) + g * (.75 + .10 * math.sin(lt * 17 + p)), 0)
        h = seg(u, .45, 1)
        x = lerp(-1.3, .1, ease(seg(u, 0, .45))) + 1.0 * h ** 1.5
        B.E.location = (x, -.3, 1.35 + .16 * math.sin(lt * 3) + .45 * math.sin(PI * h))
        B.E.rotation_euler = (.25, .2 * math.sin(lt * 2) + 9.5 * h, .45)
        B.set(.72 + .28 * math.sin(lt * 15), .15 * math.sin(lt * 15))
        for i, o in enumerate(PT):
            k = (A[i, 0] + lt * (.6 + .5 * A[i, 1])) % 1
            o.location = (lerp(-4, 4, k), -1.2 + 2.4 * A[i, 2], .4 + 2.0 * A[i, 3] + .15 * math.sin(lt * 6 + i))
            o.rotation_euler = (lt * 9 + i, lt * 7, i)
            o.hide_render = g < .15
        for i, o in enumerate(ST):
            k = (i * .37 + lt * 1.5) % 1
            o.location = (lerp(-4.5, 4.5, k), -.6 + .2 * (i % 5), .5 + .24 * i)
            o.hide_render = g < .15
        cam((lerp(-.9, .6, u), lerp(-3.6, -4.0, u), lerp(1.0, 1.35, u)), (lerp(-.4, .25, u), 0, 1.35), 30, roll=lerp(.05, -.06, u) + .02 * g * math.sin(lt * 21))
        return {}
    return anim


def frame_(k=1.):
    """The film gate: a big black mask with rounded sprocket holes left and right, light behind the holes."""
    m = Q.mat("gte", (.012, .008, .005), .5)
    for s in (-1, 1):
        Q.box((s * 1.78, -1.0, 1.35), (.24, .02, 2.2), m, bev=0)
    H = [Q.box((s * 1.76, -1.03, .55 * i), (.085, .008, .12), Q.LAMP(1.5), None, bev=.03) for s in (-1, 1) for i in range(8)]

    def f(p):
        for i, o in enumerate(H):
            o.location.z = ((i % 8) * .55 + p) % 4.4 - .8
    return f


def s_fold(S, T):
    """The film stops, and runs backwards: holes race down at the sides; the butterfly shuts her wings, shrinks into a green case that hangs on the stalk, the case opens and out slips a caterpillar."""
    F = meadow()
    G_ = frame_()
    B = Butterfly(1.25)
    WM = Worm(1.5)
    K.tube("stl", [(.12, .1, -.3), (.10, .1, .9), (.0, .05, 2.0), (-.5, 0, 2.35)], .035, Q.mat("mds", (.07, .26, .05), .6))
    CC = K.empty("ccn", (0, -.05, 1.95))
    V.lathe("ccn", [(0, 0), (.05, -.03), (.13, -.16), (.17, -.36), (.13, -.56), (.05, -.70), (0, -.73)], Q.mat("ccm", (.28, .46, .08), .35, coat=.6, sss=.3), CC, n=50, wave=.03)
    for i in range(9):
        a = 2 * PI * i / 9
        K.prim("uv_sphere", "ccn", Q.GOLD(), CC, loc=(.125 * math.cos(a), .125 * math.sin(a), -.16), radius=.014, segments=12, ring_count=8)

    def anim(t, lt, u):
        for E, p in F:
            E.rotation_euler = (0, .10 * math.sin(lt * 5 + p), 0)
        G_(-lt * 3.2)
        a, c, d = ease(seg(u, .05, .32)), ease(seg(u, .26, .42)), ease(seg(u, .60, .85))
        B.set(1 - a, .1 * math.sin(lt * 20) * (1 - a))
        s = max(1e-3, 1.25 * (1 - .55 * a) * (1 - seg(u, .30, .40)))
        B.E.location, B.E.scale, B.E.rotation_euler = (lerp(-.5, 0, a), -.2, lerp(1.35, 1.6, a)), (s,) * 3, (.2, lerp(-3, 0, a), .3)
        k = max(1e-3, c * (1 - d))
        CC.scale = (k * (1 + .06 * math.sin(lt * 22)), k, max(1e-3, c * (1 - .9 * d)))
        CC.rotation_euler = (0, .14 * math.sin(lt * 12), 0)
        WM.E.scale = (max(1e-3, 1.5 * d),) * 3
        WM.E.location = (lerp(0, .55, d), -.45, lerp(1.4, .12, d ** 1.5))
        WM.set(t, max(.1, d))
        cam((lerp(.5, -.4, u), lerp(-4.2, -3.7, u), 1.4), (.05, 0, lerp(1.45, 1.0, ease(u))), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_worm(S, T):
    """It has become a caterpillar again! Nose to nose: she sits on his claw, blinks, and puts one of her little boots on his nose."""
    F = meadow()
    b = Q.burghi()
    WM = Worm(1.25)
    WM.H.rotation_euler.z = 2.15

    def anim(t, lt, u):
        for E, p in F:
            E.rotation_euler = (0, .06 * math.sin(lt * 2 + p), 0)
        k = ease(seg(u, .05, .3))
        bu(T, t, lt, b, -.40, 0, .75, look=(.75, -.1), wide=1., brow=.8, nod=.02, arms=(.8, 1.75), blink=lt - 1.1)
        WM.E.location, WM.E.rotation_euler = (.42, -.45, 1.10 + .02 * math.sin(lt * 5)), (0, -.5 * k - .06 * math.sin(lt * 5), PI + .35)
        WM.set(t * .8, .8)
        cam((lerp(.9, -.3, u), lerp(-2.8, -2.4, u), lerp(1.15, 1.35, u)), (.05, 0, 1.25), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_again(S, T):
    """And when the wind calms down, she grows up once more. Up the stalk step by step; at the top wings burst open against the sun; six more unfold all over the meadow."""
    F = meadow(1.1)
    K.tube("stl", [(0, .1, -.3), (.03, .1, .8), (0, .1, 2.0)], .035, Q.mat("mds", (.07, .26, .05), .6))
    WM, B = Worm(1.1), Butterfly(1.5)
    BB = [Butterfly(.45 + .1 * (i % 3)) for i in range(5)]
    PO = [(-1.7, .8, 1.5), (1.6, 1.2, 1.9), (-1.0, 2.2, 2.4), (1.15, .2, .95), (2.3, 2.6, 1.6)]

    def anim(t, lt, u):
        for E, p in F:
            E.rotation_euler = (0, .05 * math.sin(lt * 1.6 + p), 0)
        k = seg(u, 0, .45)
        s = 1 - seg(u, .42, .48)
        WM.E.location, WM.E.rotation_euler, WM.E.scale = (-.10, -.05, lerp(.75, 1.75, k)), (0, -PI / 2, 0), (max(1e-3, 1.1 * s),) * 3
        WM.set(t * 1.4, .8)
        a = seg(u, .44, .66)
        B.E.scale = (max(1e-3, 1.5 * ease(a) * (1 + .12 * math.sin(a * 9) * (1 - a))),) * 3
        B.E.location, B.E.rotation_euler = (0, -.15, 1.75 + .25 * seg(u, .7, 1)), (.15, .08 * math.sin(lt * 2), .2)
        B.set(ease(a), .22 * math.sin(lt * 8) * a)
        for i, (o, p) in enumerate(zip(BB, PO)):
            q = seg(u, .58 + .05 * i, .72 + .05 * i)
            o.E.scale = (max(1e-3, (.45 + .1 * (i % 3)) * ease(q)),) * 3
            o.E.location = (p[0] + .1 * math.sin(lt * 2 + i), p[1], p[2] + .1 * math.sin(lt * 3 + i))
            o.E.rotation_euler = (.2, .2 * math.sin(lt + i), .5 * (-1) ** i)
            o.set(.8, .3 * math.sin(lt * 13 + i))
        cam((lerp(-.9, .5, u), lerp(-3.0, -3.3, ease(u)), lerp(.9, 1.6, u)), (0, 0, lerp(1.15, 1.72, u)), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_little(S, T):
    """Not to a butterfly, but to this little one. Ziad's two hands like a pair of scales: on one the butterfly, who shakes her head and flies off; over the other floats the small bell with the red heart."""
    bb = Q.hall(.85, 3.2, xs=(-3., 3.))
    z = Q.ziad((0, 0, 0), 0)
    B, J = Butterfly(.55), Pd.Jelly(.40)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .32, .55))
        zi(T, t, z, (.52, -.34, lerp(1.10, 1.32, k), -1.2, .3), (-.52, -.34, lerp(1.25, 1.06, k), -1.2, .3), ease(seg(lt, .05, .35)), .4, brows=.4, yaw=lerp(-.35, .35, k), blink=lt - 1.2)
        f = seg(u, .40, .85)
        B.E.location = (-.56 - 1.5 * f, -.42, lerp(1.52, 1.34, k) + 1.1 * f + .02 * math.sin(lt * 5))
        B.H.rotation_euler.z = .5 * math.sin(lt * 12) * seg(u, .12, .18) * (1 - seg(u, .36, .4))
        B.E.rotation_euler = (.1, 0, .35)
        B.set(.75, (.20 + .25 * (f > 0)) * math.sin(lt * (5 + 12 * (f > 0))))
        J.E.location = (.56, -.42, lerp(1.66, 1.86, k) + .03 * math.sin(lt * 3.4))
        J.set(t, None, 0)
        cam((lerp(-.6, .5, u), lerp(-3.3, -2.8, u), 1.45), (lerp(-.05, .12, u), 0, 1.38), 30, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_body(S, T):
    """What about her body? She had arms and a bell! He has her as a kit on a workbench: the glass bell like a lampshade, a box full of arms like golden string, the red heart on a cushion, and one screw too many."""
    bb = Q.hall(.95, 3.2, xs=(-3., 3.))
    Q.box((0, -.25, .74), (1.15, .42, .04), Q.mat("wbn", (.36, .16, .05), .6, bump=.5, bscale=6), bev=.01)
    for x in (-1., 1.):
        Q.box((x, -.25, .36), (.05, .30, .36), Q.MARB(), bev=.01)
    b = Q.burghi()
    J1, J2 = Pd.Jelly(.78), Pd.Jelly(.62)
    J1.set(0, .4, 0)
    for o in (J1.T, J1.H):
        o.hide_render = True
    for o in J1.H.children:
        o.hide_render = True
    J1.E.location = (.62, -.42, 1.10)
    J2.set(0, .4, 0)
    for o in (J2.B, J2.H):
        o.hide_render = True
    for o in J2.H.children:
        o.hide_render = True
    Q.box((-.70, -.42, .86), (.26, .20, .08), Q.mat("bxk", (.60, .36, .12), .8, bump=.3, bscale=20), bev=.01)
    HT = K.prim("uv_sphere", "ht", K.pbr("jhe", (.55, .010, .001), .5, emit=(1, .008, .0), es=.15), None, loc=(.02, -.50, .90), scale=(.085, .085, .12), segments=40, ring_count=26)
    K.prim("uv_sphere", "csh", Q.GOLD(), None, loc=(.02, -.50, .79), scale=(.17, .14, .035), segments=40, ring_count=16)
    SC = K.empty("scw", (0, 0, 0))
    K.tube("scw", [(.016 * math.cos(i * .9), .016 * math.sin(i * .9), -.003 * i) for i in range(34)], .006, Q.GOLD(), SC)
    K.prim("cylinder", "scw", Q.GOLD(), SC, loc=(0, 0, .012), radius=.032, depth=.018, vertices=6)

    def anim(t, lt, u):
        bb(t)
        J1.E.rotation_euler = (0, .10 * math.sin(lt * 3), lt * .5)
        J2.E.location, J2.E.rotation_euler = (-.70, -.42, 1.36 + .03 * math.sin(lt * 3)), (0, .12 * math.sin(lt * 4), lt * .4)
        J2.set(t, .4, 0)
        HT.scale = tuple(q * (1 + .08 * max(0, math.sin(lt * 5))) for q in (.085, .085, .12))
        SC.location, SC.rotation_euler = (.24, -.36, 1.36), (.3, .4, lt * 3)
        k = lerp(-.8, .8, ease(seg(u, .1, .45))) if u < .5 else lerp(.8, .25, seg(u, .5, .6))
        bu(T, t, lt, b, 0, .32, -.02, z=.10, look=(k, -.6 + .5 * seg(u, .5, .6)), wide=.6, brow=.5, tilt=.10 * math.sin(lt * 3), arms=(1.3, 2.0), blink=lt - 1.)
        cam((lerp(-1.0, .7, u), lerp(-3.5, -3.1, u), lerp(1.7, 1.35, u)), (0, 0, 1.18), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_cells(S, T):
    """Her cells change their job. A row of small round cells with faces, each with a cook's hat; a bell rings, all hats fly up, turn over in the air, and come down as other hats: helmets, caps, crowns; every one on another head."""
    K.world((.012, .040, .036), 1)
    Q.shaft(40)
    fl = Q.floor((16, 14), 4.)
    K.light("AREA", (-2.8, -3.6, 3.4), 230, (1, .82, .52), 1.5, (0, 0, .5)).visible_glossy = False
    K.light("AREA", (2.8, 2.8, 2.4), 260, (.2, .92, .74), 1.4, (0, 0, .5)).visible_glossy = False
    CC = [(.92, .52, .07), (.10, .52, .40), (.70, .13, .03), (.52, .58, .10)]
    C_ = []
    for i in range(11):
        j = i % 2
        x, y = -1.75 + .35 * i, .45 * j
        E = K.empty("cl", (x, y, .24))
        K.prim("uv_sphere", "cl", K.pbr("clm%d" % (i % 4), CC[i % 4], .15, coat=1., alpha=.62, sss=.2), E, radius=.215, segments=50, ring_count=30)
        K.prim("uv_sphere", "cl", Q.mat("cln%d" % (i % 4), tuple(.45 * c for c in CC[i % 4]), .5), E, loc=(.03, .06, -.03), radius=.085, segments=24, ring_count=16)
        ey = Q.eyes(E, .044, .055, -.180, .045)
        A = K.empty("ha", (0, 0, 0))
        w = Q.IVORY()
        K.prim("cylinder", "ha", w, A, loc=(0, 0, .04), radius=.085, depth=.09, vertices=36)
        for k in range(6):
            K.prim("uv_sphere", "ha", w, A, loc=(.055 * math.cos(k * PI / 3), .055 * math.sin(k * PI / 3), .115), radius=.058, segments=20, ring_count=14)
        B = K.empty("hb", (0, 0, 0))
        if i % 3 == 0:                                                     # a builder's helmet
            m = Q.mat("hbo", (.95, .46, .02), .35, coat=.6)
            V.lathe("hb", [(.125, 0), (.128, .008), (.095, .02), (.088, .07), (.05, .105), (0, .112)], m, B, n=40)
        elif i % 3 == 1:                                                   # a crown
            for k in range(9):
                a = 2 * PI * k / 9
                K.prim("cone", "hb", Q.GOLD(), B, loc=(.075 * math.cos(a), .075 * math.sin(a), .075), radius1=.026, radius2=.002, depth=.08, vertices=10)
            K.prim("torus", "hb", Q.GOLD(), B, loc=(0, 0, .025), scale=(1, 1, 1.8), major_radius=.078, minor_radius=.013)
        else:                                                              # a sailor's cap
            K.prim("cylinder", "hb", Q.mat("hbt", (.04, .24, .24), .7), B, loc=(0, 0, .03), radius=.085, depth=.05, vertices=36, bevel=.01)
            K.prim("cylinder", "hb", Q.IVORY(), B, loc=(0, 0, .065), radius=.110, depth=.03, vertices=36, bevel=.012)
        C_.append((E, A, B, ey))

    def anim(t, lt, u):
        for i, (E, A, B, ey) in enumerate(C_):
            t0 = .28 + .025 * i
            k = seg(u, t0, t0 + .38)
            b_ = abs(math.sin(lt * 5 + i * .8))
            sq = math.exp(-14 * max(0, u - t0 - .38)) * (u > t0 + .38)
            E.location.z = .215 + .035 * b_
            E.scale = (1 + .10 * sq, 1 + .10 * sq, 1 - .16 * sq + .03 * b_)
            top = E.location + Vector((0, 0, .195))
            z = top.z + 1.15 * math.sin(PI * k)
            for o, on in ((A, k < .5), (B, k >= .5)):
                o.location, o.rotation_euler = (top.x, top.y, z), (0, 4 * PI * k, 0)
                o.scale = (1 if on else 1e-3,) * 3
            for q, p in ey:
                q.rotation_euler = (.6 * math.sin(PI * k) * -1, 0, .3 * math.sin(lt * 2 + i))
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(.6, 1.15, u)), (lerp(-.35, .15, u), 0, lerp(.52, .72, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def cookhat(par, s=1.):
    E = K.empty("ck", (0, 0, 0), par)
    E.scale = (s,) * 3
    w = Q.IVORY()
    K.prim("cylinder", "ck", w, E, loc=(0, 0, .08), radius=.20, depth=.18, vertices=50)
    for k in range(8):
        K.prim("uv_sphere", "ck", w, E, loc=(.13 * math.cos(k * PI / 4), .13 * math.sin(k * PI / 4), .24), radius=.125, segments=26, ring_count=16)
    K.prim("uv_sphere", "ck", w, E, loc=(0, 0, .28), radius=.15, segments=26, ring_count=16)
    return E


def hammer(par=None, s=1.):
    E = K.empty("hmr", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("cylinder", "hm", G.WOOD(), E, loc=(0, 0, -.02), radius=.018, depth=.36, vertices=20, bevel=.004)
    K.prim("cylinder", "hm", Q.GOLD(), E, loc=(0, 0, .17), rot=(0, PI / 2, 0), radius=.045, depth=.17, vertices=30, bevel=.008)
    return E


def spoon(par=None, s=1.):
    E = K.empty("spn", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("sp", [(0, 0, -.22), (0, 0, 0), (0, 0, .12)], .013, Q.GOLD(), E, [1.2, .8, 1])
    K.prim("uv_sphere", "sp", Q.GOLD(), E, loc=(0, 0, .17), scale=(.050, .018, .068), segments=30, ring_count=18)
    return E


def s_cook(S, T):
    """The cook fell asleep and woke up as a carpenter! In a brass bed, half moon behind the porthole: Burghi snores under a cook's hat; an alarm clock hops, he shoots up, on his head a carpenter's cap, pencil behind his ear, shavings all round."""
    bb = Q.hall(.62, 2.8, window=True, xs=(-2.6, 2.6))
    b = Q.burghi()
    for o in [o for o in bpy.data.objects if o.parent and o.parent.name.startswith("dhat")]:
        o.hide_render = True
    HP = bpy.data.objects["dhat"]
    CH = cookhat(HP, .92)
    CP = K.empty("cpc", (0, 0, 0), HP)
    m = Q.mat("cpm", (.60, .32, .10), .85, bump=.3, bscale=40)
    V.lathe("cp", [(.22, 0), (.23, .06), (.19, .14), (.10, .175), (0, .18)], m, CP, n=50)
    K.prim("cylinder", "cp", m, CP, loc=(0, -.18, .015), rot=(.15, 0, 0), scale=(1, .8, 1), radius=.17, depth=.015, vertices=40)
    o = K.prim("cylinder", "cp", Q.mat("pnc", (.90, .42, .03), .5), CP, loc=(.24, -.02, -.05), rot=(1.2, 0, 0), radius=.014, depth=.24, vertices=10)
    Q.box((0, .35, .38), (.62, .95, .14), Q.IVORY(), bev=.06)
    for y, h in ((1.25, 1.35), (-.55, .75)):
        for x in (-.62, .62):
            K.tube("bd", [(x, y, 0), (x, y, h)], .028, Q.GOLD())
            K.prim("uv_sphere", "bd", Q.GOLD(), None, loc=(x, y, h + .03), radius=.055, segments=24, ring_count=16)
        K.tube("bd", [(-.62, y, h - .06), (0, y, h + .10), (.62, y, h - .06)], .022, Q.GOLD())
    BL = K.prim("uv_sphere", "blk", Q.mat("blk", (.09, .40, .30), .85, bump=.4, bscale=14, col2=(.80, .42, .06), cscale=3), None, loc=(0, .05, .55), scale=(.68, .78, .22), segments=70, ring_count=40)
    CK = K.empty("alk", (1.05, -.25, .62))
    Q.table((1.05, -.25, 0), .26, .52)
    K.prim("cylinder", "al", Q.IVORY(), CK, rot=(PI / 2, 0, 0), radius=.10, depth=.05, vertices=50)
    K.prim("torus", "al", Q.GOLD(), CK, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.014)
    for s in (-1, 1):
        K.prim("uv_sphere", "al", Q.GOLD(), CK, loc=(s * .07, 0, .11), radius=.042, segments=20, ring_count=14)
        Q.box((s * .02, -.032, .02), (.030, .003, .006), Q.BLACK(), CK, (0, s * .7, 0), 0)
    D = W.Dots(110, (.90, .60, .26), .15, "shv")
    q = np.random.default_rng(8)
    X = q.normal(0, 1, (110, 3)) * (1, .5, .6)
    HM = hammer(None, 1.25)

    def anim(t, lt, u):
        bb(t)
        k = seg(u, .46, .54)
        r = math.sin(lt * 40) * (.36 < u < .52)
        CK.location, CK.rotation_euler = (1.05, -.25, .64 + .05 * abs(r)), (0, .25 * r, 0)
        CH.scale = (max(1e-3, .92 * (u < .47)),) * 3
        CP.scale = (1 if u >= .47 else 1e-3,) * 3
        sn = math.sin(lt * 3.2)
        bu(T, t, lt, b, 0, lerp(.75, .35, k), 0, z=lerp(-.38, .30, k) + .10 * math.sin(PI * seg(u, .5, .62)), look=(0, 0), wide=k, brow=.7 * k, tilt=.22 * (1 - k), nod=lerp(-.25 + .06 * sn, 0, k), arms=(lerp(.2, 1.2, k), lerp(.2, 2.35, k)), blink=0 if u < .46 else lt - 9)
        BL.scale = (.68, .78, lerp(.22 + .03 * sn, .16, k))
        HM.scale = (1.25 * max(1e-3, k),) * 3
        HM.location, HM.rotation_euler = (.42, .02, 1.72 + .3 * k - .28), (.1, .35 + .3 * math.sin(lt * 8), 0)
        g = seg(u, .5, .95)
        D.set((0, .1, 1.1) + X * (.2 + .7 * g ** .5) + np.array((0, 0, -.9 * g * g)), .022 * (u > .5) * (1 - g) + 1e-4)
        cam((lerp(-1.1, .7, u), lerp(-3.5, -3.1, u), lerp(1.6, 1.4, u)), (.10, 0, lerp(.88, 1.15, ease(seg(u, .4, .6)))), 30, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_rare(S, T):
    """Very rare among animals. A dark hall of a thousand little glass boxes, in each a grey stone animal egg; Ziad walks with a lamp; one single box glows."""
    K.world((.008, .022, .020), 1)
    Q.shaft(40, k=.35)
    Q.floor((16, 14), 4.)
    q = np.random.default_rng(4)
    gm = Q.mat("shf", (.06, .025, .010), .5, coat=.5)
    kinds = [Q.mat("eg%d" % i, c, .6, bump=.2, bscale=14) for i, c in enumerate(((.10, .13, .11), (.13, .11, .07), (.07, .11, .10)))]
    for j in range(8):
        Q.box((0, 2.2, .20 + .42 * j), (4.4, .22, .018), gm, bev=.003)
        for i in range(21):
            if (i, j) == (12, 3):
                continue
            o = K.prim("uv_sphere", "eg", kinds[(i * 7 + j * 3) % 3], None, loc=(-4.0 + .4 * i, 2.08, .20 + .42 * j + .14), scale=(.10 * q.uniform(.7, 1.25), .10, .125 * q.uniform(.7, 1.2)), segments=24, ring_count=16)
            o.rotation_euler = tuple(q.uniform(-.4, .4, 3))
    for i in range(12):
        Q.box((-4.4 + .8 * i, 2.2, 1.7), (.018, .22, 1.7), gm, bev=.003)
    J = Pd.Jelly(.19)
    J.E.location = (.8, 1.98, 1.66)
    KL = K.light("POINT", (.8, 1.72, 1.66), 0, (1, .46, .16), .08)
    z = Q.ziad((-1.2, .75, 0), .6)
    LP = K.prim("uv_sphere", "lmp", Q.LAMP(4), None, radius=.05, segments=24, ring_count=16)
    LL = K.light("POINT", (0, 0, 1), 46, (1, .74, .40), .08)
    LL.visible_glossy = False
    K.light("AREA", (-2.4, -3.2, 3.2), 60, (1, .85, .6), 1.6, (0, .8, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        J.set(t, None, 0)
        KL.data.energy = 16 * ease(seg(u, .35, .6))
        x = lerp(-1.5, .10, ease(seg(u, 0, .75)))
        z.location = (x, .85, .012 * abs(math.sin(lt * 6)))
        zi(T, t, z, (.42, -.12, 1.42, -.6, .4), None, 1, brows=.4, yaw=.25, pitch=-.08, blink=lt - 1.2)
        LP.location = LL.location = (x + .52, .95, 1.50)
        LL.location.y = .70
        cam((lerp(-1.4, .5, u), lerp(-3.4, -2.6, u), lerp(1.3, 1.55, u)), (lerp(-.5, .40, u), 1, 1.45), 31, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_both(S, T):
    """A hammer in one hand and a spoon in the other! He tastes the soup with the hammer and hits the nail with the spoon; the spoon bends, the soup splashes."""
    bb = Q.hall(1., 3.0, xs=(-2.9, 2.9))
    b = Q.burghi()
    V.lathe("pot", [(0, .74), (.24, .74), (.27, .78), (.27, 1.02), (.285, 1.03), (.25, 1.03), (.25, .98), (0, .98)], Q.GOLD(), None, n=60).location = (-.52, -.42, 0)
    K.prim("cylinder", "sop", Q.mat("sop", (.90, .36, .03), .25, coat=1.), None, loc=(-.52, -.42, .985), radius=.245, depth=.012, vertices=50)
    Q.table((-.52, -.42, 0), .36, .74)
    Q.table((.55, -.42, 0), .34, .74)
    Q.box((.55, -.42, .79), (.20, .13, .05), Q.mat("plk", (.66, .40, .16), .7, bump=.4, bscale=8), bev=.006)
    NL = K.prim("cylinder", "nl", Q.GOLD(), None, loc=(.55, -.42, .92), radius=.012, depth=.18, vertices=12)
    HM, SPN = hammer(None, 1.1), spoon(None, 1.15)
    D = W.Dots(60, (1, .42, .05), .3, "spl")
    q = np.random.default_rng(2)
    X, V0 = q.normal(0, 1, (60, 2)), q.uniform(1.2, 2.4, 60)

    def anim(t, lt, u):
        bb(t)
        a, c = max(0, math.sin(lt * 7)), max(0, -math.sin(lt * 7))
        HM.location, HM.rotation_euler = (-.44, -.42, 1.22 - .14 * a), (.0, PI + .25, 0)
        SPN.location, SPN.rotation_euler = (.40, -.40, 1.24 + .16 * c - .10 * (1 - c)), (0, 1.25 - .9 * c, 0)
        p = (lt * 7 / (2 * PI) + .75) % 1
        h = p * .9
        D.set(np.stack([-.52 + X[:, 0] * (.08 + .22 * h), -.42 + X[:, 1] * (.08 + .2 * h), 1.0 + V0 * h - 2.6 * h * h], 1), .016 * (1 - p) + 1e-4)
        bu(T, t, lt, b, 0, .15, 0, look=(.6 * math.sin(lt * 7), -.6), wide=.5, brow=.6, tilt=.10 * math.sin(lt * 7), arms=(1.5 + .3 * c, 1.5 + .3 * a), blink=lt - 1.3)
        cam((lerp(.9, -.6, u), lerp(-3.0, -2.6, u), lerp(1.7, 1.4, u)), (0, 0, 1.18), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim
