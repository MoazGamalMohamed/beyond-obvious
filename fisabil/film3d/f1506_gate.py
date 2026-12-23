"""FILM 15, scene 6: the guard at the gate.

Lines: 0 Z we have arrived; this is the gate of the city | 1 B and this is a guard! her head is bigger than I am! | 2 Z do not speak; let her smell you | (she sniffs him from the wheel to the feelers... and sneezes) 3 B she sneezed in my face! | 4 Z that is because of the cheese! come on, quickly! |
5 B how deep this place is! | 6 Z it may be more than six metres deep | 7 B and how many rooms does it have? | 8 Z scientists found in one home more than seven thousand rooms! | 9 B seven thousand?! and who tidies them?! | 10 Z millions of inhabitants | 11 B a whole city... under our feet!
"""
import math
import random

try:
    import ants as A
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(6, 10, "Popular Science")]
FULL = ("s_sneeze",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_gate)), dict(t0=w(1) - .3, f=live(s_guard)), dict(t0=w(2) - .3, f=live(s_hush)), dict(t0=T.we(2) + .15, f=live(s_sneeze)), dict(t0=w(3) - .3, f=live(s_face)), dict(t0=w(4) - .3, f=live(s_quick)), dict(t0=w(5) - .3, f=live(s_deep)),
            dict(t0=w(6) - .3, f=live(s_metres)), dict(t0=w(7) - .3, f=live(s_howmany)), dict(t0=w(8) - .3, f=live(s_seven)), dict(t0=w(9) - .3, f=live(s_doors)), dict(t0=w(10) - .3, f=live(s_millions)), dict(t0=w(11) - .3, f=live(s_feet))]


def place(seed=41, k=1., n=60, s=1.):
    M = A.Meadow("eve", 1.25 * k, clear=2.6, seed=seed, n=n, back=(8, 30))
    M.lp = A.gate(4.2, s)
    K.light("AREA", (-1.8, -2.8, 2.4), 75 * k, (1, .80, .48), .8, (0, .5, 1)).visible_glossy = False
    return M


def s_gate(S, T):
    """We have arrived; this is the gate of the city. Between the towers opens a crater with a dark round arch; two lamps burn, and the green river runs into it without end."""
    M = place(41, 1.)
    H = A.Horde(26, .95)
    b, z = A.burghi(), A.ziad((-1.35, -.3, 0), 2.6)
    q = np.random.default_rng(1)
    p, w = np.sort(q.uniform(0, 1, 26)), q.uniform(-.35, .35, 26)

    def anim(t, lt, u):
        M.set(t)
        M.lp.set(t)
        P, D = [], []
        for a, e in zip(p, w):
            s = (a + lt * .07) % 1
            y = lerp(-3.2, 6.8, s)
            P.append((lerp(1.6 + e, e * .8, seg(y, -1, 3)), y, -.05 * seg(y, 3, 6))), D.append(PI / 2 + .25)
        H.set(t, P, D)
        zi(T, t, z, (.34, -.36, 1.20, -1.3, .3), None, ease(seg(u, .2, .45)), brows=.4, yaw=-.5 * seg(u, .3, .5), blink=lt - 1.2)
        bu(T, t, lt, b, -2.15, -.1, 2.7, z=0, look=(0, .3), wide=.7, brow=.3, nod=-.1, arms=(1.2, 1.2), blink=lt - 1.7)
        A.jiggle(t, 1.)
        cam((lerp(-3.0, -.4, ease(u)), lerp(-5.2, -4.2, u), lerp(3.4, 1.7, ease(u))), (lerp(.2, -.2, u), 3, lerp(1.0, 1.35, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_guard(S, T):
    """And this is a guard! Her head is bigger than I am! Out of the arch comes a head like a door; jaws like garden shears; he looks up, up, up."""
    M = place(42, 1.05, 40)
    g = A.Ant(1.75, "guard")
    b = A.burghi()

    def anim(t, lt, u):
        M.set(t)
        M.lp.set(t)
        k = ease(seg(u, .05, .55))
        g.put(.55, lerp(4.6, 1.9, k), .0, -PI / 2 - .15)
        g.set(t, 1 - seg(u, .5, .6), pitch=.10 + .15 * seg(u, .55, .75), yaw=-.2 * seg(u, .55, .7), jaw=.35 * seg(u, .6, .66) * (1 - seg(u, .74, .78)), brow=.7, lid=.15, look=(-.3, -.4), blink=lt - 2.2)
        bu(T, t, lt, b, -.95, -.55, lerp(.3, 2.35, ease(seg(u, .1, .3))), z=0, look=(.3, .9), wide=1., brow=-.7, nod=-.30 * k, arms=(1.3, 1.5), blink=lt - 1.6)
        A.jiggle(t, 1.)
        cam((lerp(-2.4, -.9, ease(u)), lerp(-3.4, -3.0, u), lerp(1.5, .75, u)), (lerp(0, .15, u), .8, lerp(1.1, 1.25, u)), 27, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_hush(S, T):
    """Do not speak; let her smell you. Ziad out of the corner of the mouth, one finger before the lips; the shadow of the jaws falls over both."""
    M = place(43, .9, 40)
    b, z = A.burghi(), A.ziad((.52, 0, 0), -.35)
    g = A.Ant(1.75, "guard")

    def anim(t, lt, u):
        M.set(t)
        M.lp.set(t)
        g.put(1.2 + .4 * u, 2.6, 0, -PI / 2 - .5)
        g.set(t, 0, pitch=.2, brow=.7, lid=.2, look=(-.4, 0), blink=lt - 1.1)
        zi(T, t, z, (-.02, -.30, 1.42, -1.6, .1), None, ease(seg(u, .08, .25)), brows=.7, yaw=-.35, pitch=.06, lean=.05, blink=lt - 1.6)
        bu(T, t, lt, b, -.42, .02, .15, z=0, look=(.9 * (u > .3), .2), wide=.9, brow=-.8, arms=(.6, .6), blink=lt - 2.)
        A.jiggle(t, .3)
        cam((lerp(-.8, .4, ease(u)), lerp(-2.5, -2.1, u), lerp(1.25, 1.4, u)), (.08, 0, 1.28), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sneeze(S, T):
    """She sniffs him from the wheel to the feelers. At the belly she stops. The feelers stand up stiff, the eyes cross, the head goes back, back... HATCHOO: the whole suit flutters, the spoons fly backwards."""
    M = place(44, 1.05, 36)
    g = A.Ant(1.6, "guard")
    b = A.burghi()
    n = 150
    D = W.Dots(n, (.70, .90, .45), .4, "snz")
    q = np.random.default_rng(1)
    v = np.stack([-q.uniform(1.6, 4.2, n), q.normal(0, .55, n), q.normal(.1, .45, n)], 1)

    def anim(t, lt, u):
        M.set(t)
        M.lp.set(t)
        B_ = .80                                                                      # the bang
        a = .5 - .5 * math.cos(PI * seg(u, .05, .52))
        back = ease(seg(u, .60, .78)) * (1 - seg(u, B_ - .01, B_ + .02))
        bang = seg(u, B_, B_ + .03) * (1 - ease(seg(u, B_ + .06, 1.)))
        g.put(1.45 + .25 * back, .1, 0, PI)
        g.set(t, 0, pitch=lerp(.50, -.10, a) - .55 * back + .45 * bang + .02 * math.sin(lt * 40) * (u < .55), feel=.4 + 2.2 * (u < .55), jaw=.2 + .5 * bang, wide=.3 + .7 * back, lid=.95 * bang, look=(0, .1), brow=-.4 * back, blink=9)
        g.B.location.z += .10 * lerp(-1, 1, a)
        for e, s in zip(g.pu, (1, -1)):
            e.rotation_euler.z += .55 * s * seg(u, .55, .62)
        w = bang * math.sin(lt * 50)
        bu(T, t, lt, b, -.52 - .45 * ease(seg(u, B_, .95)), 0, .75, z=0, look=(.7, lerp(-.9, .3, a)), wide=.7 + .3 * back, brow=-.9, tilt=-.10 * a - .30 * bang, nod=0, arms=(.7 + .8 * bang, .7 + .8 * bang), blink=0 if bang > .3 else 9)
        A.jiggle(t * (1 + 4 * (bang > .05)), .3 + 4 * bang)
        for s in (-1, 1):
            bpy.data.objects["sfeel.%d" % s].rotation_euler.y -= 1.0 * bang
        k = seg(u, B_, 1.)
        D.set(np.array((.55, .05, 1.35)) + v * (1 - math.exp(-3 * k)) - np.array((0, 0, 1.1)) * k ** 2, .022 * (k > 0) * (1 - k) * np.ones(n) + 1e-5)
        sh = .05 * bang * math.sin(lt * 57)
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.4, -2.9, u), lerp(.8, 1.3, ease(u)) + sh), (lerp(.0, .1, u), 0, lerp(.75, 1.2, a)), 29, roll=lerp(.06, -.05, u) + sh)
        return {}
    return anim


def s_face(S, T):
    """She sneezed in my face! Green drops hang from his nose ring and spoons; he wipes one eye like a windscreen."""
    M = place(45, 1.05, 36)
    b = A.burghi()
    q = random.Random(4)
    m = R.mat("snt", (.45, .75, .12), .05, coat=1., alpha=.75)
    H = bpy.data.objects["b_head"]
    DR = []
    for i in range(26):
        a, e = q.uniform(-1.3, 1.3), q.uniform(-.7, .8)
        p = (.335 * math.sin(a) * math.cos(e), -.285 * math.cos(a) * math.cos(e), .22 + .25 * math.sin(e))
        DR.append((K.prim("uv_sphere", "snt", m, H, loc=p, radius=q.uniform(.014, .036), segments=20, ring_count=14), Vector(p), q.uniform(.3, 1)))

    def anim(t, lt, u):
        M.set(t)
        M.lp.set(t)
        k = math.sin(PI * seg(u, .35, .75))
        bu(T, t, lt, b, 0, 0, .1, z=0, look=(.2 * math.sin(lt * 3), .1), wide=.7, brow=-.6 + 1.2 * (u > .8), tilt=.05 * math.sin(lt * 21) * (1 - u), arms=(1.2, 1.2 + 1.45 * k), blink=lt - .9)
        A.jiggle(t, .7)
        for o, p, s in DR:
            f = s * u ** 1.5
            o.location, o.scale = p + Vector((0, -.012 * f, -.10 * f)), (1, 1, 1 + 1.1 * f)
        cam((lerp(-.6, .5, ease(u)), lerp(-1.9, -1.6, u), lerp(1.35, 1.25, u)), (0, 0, 1.24), 33, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_quick(S, T):
    """That is because of the cheese! Come on, quickly! Ziad pulls him by one cardboard leg under the sneezing guard's body into the arch."""
    M = place(46, 1.05, 40)
    g = A.Ant(1.75, "guard")
    b, z = A.burghi(), A.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        M.set(t)
        M.lp.set(t)
        s = seg(u, .22, 1.)
        y = lerp(-.7, 4.6, s ** 1.2)
        g.put(2.3, 1.5, 0, PI + .75)
        sn = math.sin(PI * ((lt * .9) % 1)) ** 3
        g.set(t, 0, pitch=-.25 + .7 * sn, lid=.9 * (sn > .4), jaw=.6 * sn, feel=2., brow=-.6)
        r = lerp(.5, PI - .1, ease(seg(u, .08, .26)))
        z.location, z.rotation_euler = (.15 - .15 * s, y + .35 * s, .03 * abs(math.sin(lt * 9))), (0, 0, r)
        zi(T, t, z, (.30, -.38, 1.25, -1.3, .3), (-.28, .24, .98, -.4, .2), ease(seg(u, .05, .2)), brows=.7, lean=.12 * s, blink=lt - .8)
        bu(T, t, lt, b, -.45 + .1 * s, y - .55, lerp(.5, PI - .3, ease(seg(u, .2, .36))), z=.06 * abs(math.sin(lt * 10)) * s, look=(.2, .3), wide=.9, brow=-.3, tilt=.12 * math.sin(lt * 8) * s, arms=(1.4, 2.2), blink=9)
        A.jiggle(t, 2., s)
        cam((lerp(-1.7, .3, ease(u)), lerp(-4.0, -3.0, u), lerp(1.4, 1.6, u)), (lerp(.0, .2, u), lerp(0, 3, s), 1.15), 28, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_deep(S, T):
    """How deep this place is! From below: he hangs over the edge of a shaft; the road winds down in a spiral, lamp under lamp, to a green shine far below."""
    way, LP = A.shaft()
    b = A.burghi()
    H = A.Horde(34, .42)
    q = np.random.default_rng(2)
    p, dn = np.sort(q.uniform(0, 1, 34)), q.random(34) < .6
    K.light("AREA", (.4, -.6, 3.2), 60, (1, .80, .48), .7, (1.7, 0, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        LP.set(t)
        P, D = [], []
        for a, d in zip(p, dn):
            s = (a + (1 if d else -1) * lt * .012) % 1
            x, y, z = way(s)
            r = .92 if d else .78
            P.append((x * r * 1.05, y * r * 1.05, z)), D.append(math.atan2(y, x) + (PI / 2 if d else -PI / 2))
        H.set(t, P, D)
        x, y, z = way(0)
        bu(T, t, lt, b, 1.95, .25, -1.15, z=z + .02, look=(-.2, -.9), wide=1., brow=-.8, nod=.35, arms=(2.2 + .5 * math.sin(lt * 7), 2.2 - .5 * math.sin(lt * 7)), blink=lt - 1.4)
        A.jiggle(t, 1.4)
        cam((lerp(-1.5, -1.0, ease(u)), lerp(-1.0, -1.5, u), lerp(2.7, 3.6, ease(u))), (lerp(1.5, .85, ease(u)), .1, lerp(1.9, .3, ease(u))), 20, roll=lerp(-.12, .14, u))
        return {}
    return anim


def cut(seed=3, n=26, **a):
    L.sky("eve", 60, 1.1)
    RM, WY = A.city(n, seed)
    X = A.Cut(RM, WY, seed=seed, **a)
    K.light("SUN", (-3, -6, 5), .9, (1, .80, .55), .05, (0, 0, 0))
    return X


def s_metres(S, T):
    """It may be more than six metres deep. The earth cut open like a cake: on top stands, for comparison, a grown man; the camera sinks past rooms and passages, metre after metre, on a yellow measuring tape."""
    X = cut(3)
    z = A.ziad((-1.6, .7, 1.18), .3)
    z.scale = (1.35,) * 3
    tp = K.pbr("tpe", (.95, .60, .04), .5, coat=.3)
    TP = K.prim("cube", "tpe", tp, None, loc=(1.25, -.06, -3.4), scale=(.13, .012, 4.6), size=2)
    for i in range(7):
        zz = 1.2 - 1.33 * i
        K.prim("cube", "tpk", Q.BLACK(), None, loc=(1.25, -.078, zz - .02), scale=(.13, .006, .014), size=2)
        if i:
            V.digits(str(i), Q.BLACK(), .24, .01, .001, None, (1.25, -.085, zz + .12))

    def anim(t, lt, u):
        X.set(t, lambda i: seg(-X.R[i][1] * -1, -9 + 0, -8.9) if False else .5 + .5 * seg(ease(u) * 9.5 - (1 - X.R[i][1]), -.8, .3))
        zi(T, t, z, (.28, -.40, 1.05, -1.2, .3), None, .9, brows=.4, pitch=.3, blink=lt - .9)
        TP.scale.z = max(.02, 4.35 * ease(seg(u, .0, .8)))
        TP.location.z = 1.2 - TP.scale.z
        e = ease(u)
        cam((lerp(-.6, 1.4, e), lerp(-5.4, -7.6, e), lerp(2.0, -4.8, e)), (lerp(-.3, .5, e), 0, lerp(1.6, -4.4, e)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_howmany(S, T):
    """And how many rooms does it have? He sits on a seed like on a sledge in a passage with a pencil and paper of leaf and strikes off: one, two, three... the list is longer than he is."""
    fh = A.hall((6, 6, 3.4), k=1.1, seed=3)
    LP = A.Lamps([(-1.7, 1.2, 2.0, .2), (1.8, 1.6, 2.1, .22)])
    b = A.burghi()
    n = 60
    v = []
    for j in range(n):
        f = j / (n - 1)
        s = f * 5.2
        y, z = (-.34, 1.16 - s) if s < 1.05 else (-.34 - (s - 1.05) * .9, .11 + .05 * math.sin(s * 5))
        for i in range(5):
            v.append((-.24 + .12 * i + .10 * math.sin(s * 1.3) * (s > 1), y, z + .02 * math.sin(i)))
    PP = K.mesh("lst", v, [(j * 5 + i, j * 5 + i + 1, (j + 1) * 5 + i + 1, (j + 1) * 5 + i) for j in range(n - 1) for i in range(4)], A.leafmat(3))
    PP.modifiers.new("t", "SOLIDIFY").thickness = .008
    for i in range(7):
        for k in range(5):
            K.prim("cube", "lnk", Q.BLACK(), None, loc=(-.17 + .07 * k, -.352, 1.05 - .13 * i), rot=(0, .15 if k < 4 else 1.1, 0), scale=(.005, .003, .035 if k < 4 else .16), size=2) if k < 4 else None
    pn = K.empty("pnc", (0, 0, 0))
    K.prim("cylinder", "pnc", R.mat("pnc", (.90, .42, .03), .4, coat=.4), pn, radius=.018, depth=.30, vertices=8)
    K.prim("cone", "pnc", R.mat("s_br", (.82, .58, .26), .85, bump=.8, bscale=30), pn, loc=(0, 0, -.18), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.06, vertices=8)

    def anim(t, lt, u):
        LP.set(t)
        bu(T, t, lt, b, 0, 0, .06 * math.sin(lt * 2), z=fh(0, 0) + .02, look=(.6 * math.sin(lt * 4), lerp(-.7, .4, seg(u, .6, .75))), wide=.5, brow=.5, nod=.18 * (1 - seg(u, .6, .75)), arms=(1.55, 1.8 + .14 * math.sin(lt * 13)), blink=lt - 1.)
        A.jiggle(t, .8)
        G.hold(b, pn, 1, (-.02, -.06, .02), (.5, -.4, 0))
        cam((lerp(1.2, -.5, ease(u)), lerp(-3.4, -2.9, u), lerp(1.5, 1.3, u)), (0, -.3, lerp(.85, 1.0, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_seven(S, T):
    """Scientists found in one home more than seven thousand rooms! The camera flies backwards out of one lit room: ten, a hundred, thousands, a night sky of small amber windows in the earth."""
    X = cut(5, 30, x=(-7, 7), z=(-9, 1.2), grass=False)
    n = 7000
    D = W.Dots(n, (1, .52, .10), 1.5, "rms")
    q = np.random.default_rng(3)
    P = np.stack([q.uniform(-62, 62, n), np.full(n, -.02), q.uniform(-62, 1.0, n)], 1)
    for _ in range(3):                                                                # rooms hang on passages: pull them to crooked threads
        P[:, 0] += .35 * np.sin(P[:, 2] * 1.1 + 2 * np.sin(P[:, 0] * .4))
    near = (np.abs(P[:, 0]) < 7.2) & (P[:, 2] > -9.2)
    d = np.hypot(P[:, 0], P[:, 2] + 3)
    r = q.uniform(.12, .30, n) * ~near
    K.prim("plane", "wal", A.earth(0), None, loc=(0, .35, -62), rot=(PI / 2, 0, 0), scale=(160, 126.2, 1), size=1)

    def anim(t, lt, u):
        X.set(t)
        e = ease(seg(u, .05, .95)) ** 1.6
        y = lerp(-3.0, -62, e)
        D.set(P, r * np.clip((-y * 1.15 - d) / 6, 0, 1) * (1 + .15 * np.sin(d * 3 + lt * 3)) + 1e-5)
        cam((lerp(-1.2, 1.5, e), y, lerp(-2.2, -24, e)), (lerp(-1.0, 0, e), 0, lerp(-2.4, -25, e)), 28, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_doors(S, T):
    """Seven thousand?! And who tidies them?! A wall full of round doors, storey over storey; heads pop out, and in again; he turns round himself and does not know where to look."""
    fh = A.hall((7, 7, 5.0), k=.9, seed=5, roots=0)
    q = random.Random(3)
    P = [(x + .25 * (j % 2), z) for j, z in enumerate((.75, 2.05, 3.3)) for x in (-3.4, -1.9, -.4, 1.1, 2.6, 4.0)]
    gl = K.pbr("drg", (.6, .28, .02), .6, emit=(1, .46, .02), es=.32)
    a0 = A.Ant(.95)
    AN = []
    for i, (x, z) in enumerate(P):
        y = 3.6 - .25 * abs(x) * .6
        K.prim("cylinder", "drb", gl, None, loc=(x, y + .10, z), rot=(PI / 2, 0, 0), radius=.50, depth=.05, vertices=40)
        K.prim("torus", "drr", A.earth(0), None, loc=(x, y, z), rot=(PI / 2, 0, 0), major_radius=.55, minor_radius=.15, major_segments=40)
        if i % 2 == 0 or i in (7, 9):
            a = a0 if not AN else A.clone(a0)
            AN.append((a, x, y, z, q.uniform(.6, 1.6), q.uniform(0, 6)))
    K.mesh("wll", [(-7, 3.9, -1), (7, 3.9, -1), (7, 3.9, 7), (-7, 3.9, 7)], [(0, 1, 2, 3)], A.earth(0))
    b = A.burghi()
    K.light("AREA", (0, -1.0, 4.6), 160, (1, .72, .34), 1.8, (0, 3.6, 1.8)).visible_glossy = False

    def anim(t, lt, u):
        for a, x, y, z, v, p in AN:
            k = seg(math.sin(lt * v * 1.6 + p), -.2, .45)
            a.put(x, y + lerp(1.5, .25, k), z - .72, -PI / 2)
            a.set(t, 0, yaw=.5 * math.sin(lt * 2 * v + p), wide=.4, feel=2, blink=(lt + p) % 2.4)
        bu(T, t, lt, b, 0, .3, PI + 1.2 * math.sin(lt * 1.5) if u < .55 else lerp(PI, .15, ease(seg(u, .55, .72))), z=fh(0, .3) + .02, look=(.8 * math.sin(lt * 3), .7), wide=1., brow=-.6, nod=-.15, arms=(2.6, 2.6), blink=9)
        A.jiggle(t, 1.3)
        cam((lerp(-1.0, .8, ease(u)), lerp(-4.4, -3.9, u), lerp(1.0, 1.7, u)), (0, 2, lerp(1.9, 1.7, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_millions(S, T):
    """Millions of inhabitants. The central station: they stream over the floor, over the walls, upside down over the ceiling, in both directions, and no one bumps into anyone; Ziad stands in the middle, arms spread."""
    fh = A.hall((5.6, 9, 4.4), k=1.35, seed=7, roots=0)
    z = A.ziad((0, .4, fh(0, .4)), .0)
    q = np.random.default_rng(4)
    n = 80
    H, H2 = A.Horde(n, .62), A.Horde(n, .62, False, seed=4)
    lane, p, v = q.uniform(-1, 1, n), q.uniform(0, 1, n), q.uniform(.8, 1.2, n)
    LP = A.Lamps([(-2.4, 2.4, 2.7, .24), (2.4, 2.4, 2.7, .24)], 40)

    def way(th, y, s):
        """Point on a round tunnel (angle th from the floor) and its Euler angles; s = direction."""
        x, zz = 3.6 * math.sin(th), 1.75 - 1.75 * math.cos(th)
        if abs(th) < .9:
            zz = max(zz * .3, fh(x, y))
        return (x, y, zz), (0, -th if s > 0 else th, 0)

    def anim(t, lt, u):
        LP.set(t)
        for HH, s, sh in ((H, 1, 0.), (H2, -1, .5)):
            P, D, E = [], [], []
            for a, e, w in zip(lane, p, v):
                y = lerp(-3.4, 8, (e + sh + s * -lt * .10 * w) % 1)
                th = a * 2.6 + .3 * s
                if abs(3.6 * math.sin(th)) < .85 and abs(th) < 1 and abs(y - .4) < 1.5:
                    th += .35 * (1 if th > 0 else -1)
                pt, r = way(th, y, s)
                P.append(pt), D.append(-PI / 2 * s), E.append(th)
            HH.set(t, P, D)
            for o, th in zip(HH.O, E):
                o.rotation_euler = (Matrix.Rotation(-th, 3, "Y") @ Matrix.Rotation(-PI / 2 * s, 3, "Z")).to_euler()
        zi(T, t, z, (.55, -.25, 1.35, -1.6, .2), (-.55, -.25, 1.35, -1.6, .2), ease(seg(u, .1, .35)), brows=.5, yaw=.3 * math.sin(lt), pitch=-.1, blink=lt - 1.)
        cam((lerp(-.6, .5, u), lerp(-4.6, -3.4, ease(u)), lerp(1.0, 1.5, u)), (0, 1, 1.55), 22, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_feet(S, T):
    """A whole city... under our feet! Above, on the grass, giant shoes take one step after the other and know nothing; below, a room shakes, dust falls on Burghi's head, he looks up."""
    L.sky("day", 60, 1.1)
    RM = [(0, .9, .22), (0, -1.0, 1.05), (-2.6, -1.8, .72), (2.7, -1.6, .75), (-1.4, -3.0, .6), (1.5, -3.1, .62), (-4.4, -2.9, .6), (4.4, -2.9, .6), (0, -4.4, .5)]
    X = A.Cut(RM, [(0, 1), (1, 2), (1, 3), (2, 4), (3, 5), (2, 6), (3, 7), (4, 8)], z=(-5.6, .7), seed=4, garden=False, depth=.95, watt=22)
    K.light("SUN", (-3, -6, 5), 1.2, (1, .84, .6), .05, (0, 0, 0))
    b = A.burghi()
    b.scale = (.62,) * 3
    a0 = A.Ant(.42)
    AN = [a0] + [A.clone(a0) for _ in range(5)]
    sm, sl = R.mat("sho", (.56, .20, .03), .6, bump=.3, bscale=30), R.mat("shs", (.80, .70, .46), .7)
    jn = R.mat("jns", (.03, .10, .09), .9, bump=.4, bscale=60)
    SH = []
    for i in range(2):
        E = K.empty("sho", (0, 0, 0))
        K.prim("uv_sphere", "sh", sm, E, loc=(.15, 0, .42), scale=(1.15, .46, .46), segments=50, ring_count=30)
        K.prim("uv_sphere", "sh", sm, E, loc=(-.45, 0, .70), scale=(.52, .42, .55), segments=40, ring_count=26)
        K.prim("cube", "sh", sl, E, loc=(.12, 0, .12), scale=(1.22, .47, .13), size=2, bevel=.12)
        K.tube("sh", [(-.45, 0, .8), (-.35, 0, 2.4), (-.1, 0, 5.)], .48, jn, E, [1., 1.1, 1.3])
        for k in range(4):
            K.tube("sh", [(.05 + .2 * k, -.26, .80 - .035 * k * k * .5), (.10 + .2 * k, 0, .92 - .035 * k * k * .6), (.05 + .2 * k, .26, .80 - .035 * k * k * .5)], .028, sl, E)
        SH.append(E)
    n = 60
    D = W.Dots(n, (.42, .24, .08), .15, "dsf")
    q = np.random.default_rng(1)
    dx, dv = q.uniform(-.7, .7, n), q.uniform(.6, 1.2, n)

    def anim(t, lt, u):
        X.set(t)
        T2 = 1.15
        hit = 0
        for i, E in enumerate(SH):
            c = lt / T2 + .5 * i
            k, f = int(c), c % 1
            sw = seg(f, .45, 1.)
            x = -4.3 + 2.7 * (k + ease(sw)) + 1.35 * i * 0
            E.location = (x + (0 if i else 0), .55 + .75 * i, .72 + .85 * math.sin(PI * sw))
            E.rotation_euler = (0, -.35 * math.sin(2 * PI * sw), 0)
            hit = max(hit, math.exp(-7 * (f if k > 0 else 9)))
        sh = .03 * hit * math.sin(lt * 60)
        f = (lt * .9 * dv + dx * 3) % 1
        D.set(np.stack([dx, np.full(n, -.15) + .1 * dx, -.15 - 1.5 * f ** 1.6], 1), .018 * (.3 + hit) * (1 - f))
        bu(T, t, lt, b, 0, .30, .1, z=-1.76 + sh, look=(.3 * math.sin(lt * 2), 1.), wide=.9, brow=-.5, nod=-.28, arms=(1.4, 1.4), blink=lt - 1.3)
        A.jiggle(t, 1 + 2 * hit)
        for i, a in enumerate(AN):
            x, zz, _ = RM[2 + i]
            a.put(x, .32, zz - .42 + sh, (-.6, -2.5, -.9, -2.2, -.5, -2.6)[i])
            a.set(t, .5, pitch=-.3, feel=1.6, blink=lt - .3 * i)
        cam((lerp(-1.5, .7, ease(u)), lerp(-6.4, -7.4, u), lerp(-1.4, -.4, u)), (0, 0, lerp(-1.0, -.55, u)), 28, roll=lerp(-.05, .05, u) + sh * .4)
        return {}
    return anim
