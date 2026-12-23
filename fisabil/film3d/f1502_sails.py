"""FILM 15, scene 2: the leaves that run away.

Lines: (a night forest today; green sails walk over the ground) 0 B Ziad! the leaves of the trees are running away! | 1 Z come, let us see what is under them | 2 B ants! thousands of ants! | 3 Z and each one carries a green piece | 4 B this is a gang! they have stolen a whole tree! |
5 Z and the strange thing... this leaf is not their food | 6 B they do not eat it?! then why do they steal it? | 7 Z this is our mission tonight | 8 B a secret mission? I am ready! and I have a cheese sandwich! | 9 Z and why the sandwich? | 10 B no secret agent works while he is hungry!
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
SOURCES = [(3, 5, "Smithsonian 2024")]
path = lambda y: .55 * math.sin(y * .7) + .25 * math.sin(y * 1.9)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sails)), dict(t0=w(0) - .3, f=live(s_run)), dict(t0=w(1) - .3, f=live(s_kneel)), dict(t0=w(2) - .3, f=live(s_river)), dict(t0=w(3) - .3, f=live(s_twig)), dict(t0=w(4) - .3, f=live(s_gang)), dict(t0=w(5) - .3, f=live(s_strange)),
            dict(t0=w(6) - .3, f=live(s_why)), dict(t0=w(7) - .3, f=live(s_mission)), dict(t0=w(8) - .3, f=live(s_ready)), dict(t0=w(9) - .3, f=live(s_eye)), dict(t0=w(10) - .3, f=live(s_agent))]


class Stream:
    """A river of sails along x = f(y), from y1 towards the camera at y0."""

    def __init__(self, n, h, y0=-3., y1=9., s=.085, v=.55, f=path, wide=.22, seed=1):
        q = np.random.default_rng(seed)
        self.H, self.h, self.a, self.f = A.Horde(n, s, seed=seed), h, (y0, y1, v), f
        self.p, self.w = q.uniform(0, 1, n), q.normal(0, wide, n)

    def set(self, t):
        y0, y1, v = self.a
        P, D = [], []
        for p, w in zip(self.p, self.w):
            y = y1 - ((p + t * v / (y1 - y0)) % 1) * (y1 - y0)
            x = self.f(y) + w
            P.append((x, y, self.h(x, y)))
            D.append(math.atan2(-1, -(self.f(y) - self.f(y - .05)) / .05) + .15 * math.sin(p * 40 + t))
        self.H.set(t, P, D)


def s_sails(S, T):
    """A night forest. Nothing moves... only the ground: a thread of small green sails walks over moss and roots, out of the dark, past the lens."""
    W_ = A.night(1.1, clear=((-1.6, 1.6), (-9, 5)), grass=1100)
    X = Stream(130, W_.h, -2.6, 7., .15, .6)
    K.light("AREA", (1.4, 1.8, 1.6), 34, (.75, 1, .45), .6, (0, 0, 0)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t)
        cam((lerp(.95, .35, ease(u)), lerp(-2.3, -1.5, ease(u)), lerp(.22, .42, u)), (lerp(.1, .3, u), 1.6, lerp(.22, .20, u)), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_run(S, T):
    """The leaves of the trees are running away! Burghi rolls backwards before the green river, lamp on it, arms up; it parts round his wheel."""
    W_ = A.night(1.1)
    X = Stream(200, W_.h, -3.2, 8., .13, .75, wide=.35)
    b = A.scout()
    K.light("AREA", (-1.4, -2.4, 1.8), 60, (1, .80, .46), .7, (0, 0, .9)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t)
        y = lerp(.9, .1, u)
        bu(T, t, lt, b, path(y) + .06 * math.sin(lt * 7), y, .3 + .4 * math.sin(lt * 3), z=W_.h(path(y), y) + .05 * abs(math.sin(lt * 7)), look=(.5 * math.sin(lt * 3), -.8), wide=1., brow=-.6, nod=.18, arms=(2.3 + .4 * math.sin(lt * 9), 2.3 - .4 * math.sin(lt * 9)), blink=lt - 1.6)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.0, -2.7, u), lerp(1.3, .75, u)), (lerp(.3, .1, u), .4, lerp(.85, .85, u)), 29, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_kneel(S, T):
    """Come, let us see what is under them. Ziad bends down to the river of sails, the light of the head lamp glides ahead of the hand."""
    W_ = A.night(1.)
    X = Stream(170, W_.h, -3.2, 8., .13, .5)
    z = A.ziad((-.62, .35, W_.h(-.62, .35)), .45, False)
    b = A.scout()

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t)
        k = ease(seg(u, .15, .7))
        zi(T, t, z, (.20, -.42, lerp(1.1, .82, k), -.8, .2), (-.22, -.30, .92, -.7, .3), ease(seg(u, .0, .3)), brows=.4, pitch=.42 * k, lean=.42 * k, blink=lt - 1.2)
        bu(T, t, lt, b, .75, .75, -.45, z=W_.h(.75, .75), look=(-.6, -.7), wide=.8, brow=.3, nod=.28, arms=(1.1, 1.3), blink=lt - .8)
        cam((lerp(1.2, .2, ease(u)), lerp(-2.7, -2.4, u), lerp(1.0, .72, u)), (lerp(-.1, -.05, u), .3, lerp(1.0, .82, u)), 29, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_river(S, T):
    """Ants! Thousands of ants! The camera dives into the stream and flies upstream between the sails, a hand's breadth over the ground."""
    W_ = A.night(1.35, clear=((-1.6, 1.6), (-9, 9)), grass=900)
    X = Stream(150, W_.h, -4., 9., .30, .55, wide=.42)
    K.light("AREA", (0, -2.0, 1.4), 60, (1, .84, .5), .5, (0, 2, 0)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        X.set(t)
        y = lerp(-2.9, 1.6, ease(u))
        cam((path(y) + .1, y, .40 + .15 * math.sin(3 * u)), (path(y + 2.2), y + 2.2, .22), 24, roll=lerp(-.14, .14, u))
        return {}
    return anim


def moss(k=1.):
    """Close to the ground: moss, a twig as a bridge, bokeh-free night forest behind."""
    return A.night(k, clear=((-1.2, 1.2), (-9, 1.2)), grass=1500, trees=20)


def s_twig(S, T):
    """And each one carries a green piece. One twig lies as a bridge over a ditch; one after the other balances across, the moon stands behind the sails and shines through every vein."""
    W_ = moss(1.1)
    z0 = .62
    tw = R.mat("twg", (.30, .16, .06), .9, bump=.9, bscale=12)
    K.tube("twg", [(-2.4, .05, z0 - .28), (-1.0, .0, z0 - .06), (.4, .02, z0 - .02), (2.4, -.05, z0 + .1)], .07, tw, None, [1.2, 1, .9, .7])
    f = lambda x: z0 - .02 - .035 * x * x if x < 0 else z0 - .01 + .03 * x
    a0 = A.Ant(.42)
    AN = [a0] + [A.clone(a0) for _ in range(4)]
    P = []
    for i, a in enumerate(AN):
        P.append(A.hold(a, A.piece(None, (.95, 1.15, .8, 1.05, .9)[i], 3 + i), .1, .25))
    K.light("AREA", (.4, 1.6, 1.6), 46, (.85, 1, .55), .5, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (-.8, -1.8, 1.4), 16, (1, .80, .5), .5, (0, 0, .7)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        for i, a in enumerate(AN):
            x = -.9 + .78 * i - lt * .42 + .4
            a.put(x, 0, f(x) + .045, PI)
            a.E.rotation_euler = (.10 * math.sin(lt * 3.1 + i), .06 * math.sin(lt * 2 + i), PI)
            a.set(t + .2 * i, .8, pitch=-.15, jaw=.12, blink=lt - .7 * i)
        cam((lerp(-.8, .6, ease(u)), lerp(-1.9, -1.6, u), lerp(.55, .85, u)), (lerp(-.1, .1, u), 0, .88), 31, roll=lerp(-.06, .05, u))
        return {}
    return anim


def bare(loc, h):
    """The robbed tree: only trunk, branches and one last leaf."""
    q = random.Random(3)
    m = R.mat("brk", (.30, .19, .08), .9, bump=1., bscale=9)
    E = K.empty("bar", loc)
    K.tube("br", [(0, 0, -.2), (.08, 0, 1.2), (-.05, 0, 2.5), (.05, 0, 3.6)], .20, m, E, [1.7, 1., .8, .4])
    TP = []
    for i in range(11):
        z, a = 1.7 + .17 * i, i * 2.4
        d = Vector((math.cos(a), .7 * math.sin(a), .55))
        ln = 1.7 - .08 * i
        p0, p1, p2 = Vector((0, 0, z)), Vector((0, 0, z)) + d * ln * .55, Vector((0, 0, z)) + d * ln + Vector((0, 0, .15))
        K.tube("br", [tuple(p0), tuple(p1), tuple(p2)], .06, m, E, [1.3, .8, .25])
        for s in (-1, 1):
            K.tube("br", [tuple(p1), tuple(p1 + Vector((-s * d.y, s * d.x, .5)) * .45)], .028, m, E, [1.2, .3])
        TP.append(p2)
    return E, TP


def s_gang(S, T):
    """This is a gang! They have stolen a whole tree! He points up: a tree without one leaf; down its trunk runs a spiral of green sails; the last leaf wobbles, is cut, and lands on his head."""
    W_ = A.night(1.2, trees=22)
    h = W_.h
    E, TP = bare((.95, 1.6, h(.95, 1.6)), h)
    n = 90
    H = A.Horde(n, .15, seed=2)
    p = np.random.default_rng(1).uniform(0, 1, n)
    b = A.scout()
    lf = K.empty("lst", (0, 0, 0))
    G.leaf(lf, .24, col=(.10, .42, .04))
    K.light("AREA", (-.6, -2.0, 2.6), 90, (1, .82, .5), .8, (.9, 1.6, 2)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        P, D = [], []
        for q in p:
            s = (q + t * .06) % 1
            if s < .62:
                a, z = 14 * s, 3.4 - 5.4 * s
                r = .20 + .10 * (1 - z / 3.4)
                P.append((.95 + r * math.cos(a), 1.6 + r * math.sin(a), h(.95, 1.6) + z))
                D.append(a + 1.9)
            else:
                v = (s - .62) / .38
                P.append((.75 - 2.6 * v, 1.4 - 2.4 * v + .2 * math.sin(9 * v + q * 9), h(.75 - 2.6 * v, 1.4 - 2.4 * v)))
                D.append(-2.4)
        H.set(t, P, D)
        k = seg(u, .45, .92)
        a = Vector((1.2, 1.2, 3.1)).lerp(Vector((-.35, -.05, h(-.35, 0) + 1.62)), k)
        lf.location = a + Vector((.35 * math.sin(k * 11) * math.sin(PI * k), 0, 0))
        lf.rotation_euler = (1.2 * math.cos(k * 11) * (k < 1) - .3, .8 * math.sin(k * 9) * (k < 1), 2 * k)
        bu(T, t, lt, b, -.35, 0, lerp(.7, .2, ease(seg(u, .5, .8))), z=h(-.35, 0), look=(.5, .8 * (1 - .4 * k)), wide=.9, brow=-.8, nod=-.2 * (1 - seg(u, .85, .95)), arms=(1.2, lerp(2.6, 1.6, ease(seg(u, .6, .9)))), blink=lt - 2.)
        cam((lerp(-1.6, -.6, ease(u)), lerp(-3.1, -3.6, u), lerp(.8, 1.4, u)), (lerp(.4, .1, u), .4, lerp(1.9, 1.35, ease(u))), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_strange(S, T):
    """And the strange thing: this leaf is not their food. Nose to nose with one carrier; a juicy piece hangs in front of her mouth; she turns the head away and shuts the jaws."""
    W_ = moss(1.2)
    h = W_.h
    a = A.Ant(.62)
    E = A.piece(None, .42, 5, 1)
    b = A.scout()
    bpy.data.objects["blamp"].data.energy = 60
    K.light("AREA", (-1.0, -1.9, 1.5), 30, (1, .80, .5), .5, (0, 0, .5)).visible_glossy = False
    zz = h(0, 0)

    def anim(t, lt, u):
        W_.grass.set(t)
        a.put(-.20, -.35, h(-.2, -.35), -.35)
        k = ease(seg(u, .40, .55))
        a.set(t, 0, yaw=lerp(-.25, -1.15, k) + .14 * math.sin(lt * 9) * k, pitch=.1 - .35 * k, jaw=0, wide=.3, brow=-.8 * k, lid=.55 * k, blink=lt - .9)
        E.location = (lerp(.95, .50, ease(seg(u, .1, .4))) + .02 * math.sin(lt * 5), -.46, zz + .42 + .02 * math.sin(lt * 4))
        E.rotation_euler = (0, -1.35 + .08 * math.sin(lt * 5), .3)
        bu(T, t, lt, b, 1.02, .75, -.6, z=h(1., .75), look=(-.7, -.6), wide=.7, brow=.4, nod=.25, arms=(1.6, 1.1), blink=lt - 1.6)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.95, -1.6, u), lerp(.6, .5, u)), (lerp(.25, .12, u), 0, lerp(.55, .48, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_why(S, T):
    """They do not eat it?! Then why do they steal it? Over a puddle comes an ant that uses her leaf as a real sail, with moonlight and a wake; his eyes follow it from left to right."""
    W_ = A.night(1.2, clear=((-2.6, 2.6), (-9, 3.5)))
    zz = .16
    wa = R.water((9, 4.2), (0, -.8, zz), (.01, .10, .08), .04, .10, 4)
    b = A.scout()
    a = A.Ant(.34)
    st = K.prim("uv_sphere", "bot", R.mat("bot", (.34, .16, .05), .7, bump=.5, bscale=12), None, scale=(.42, .20, .07), segments=40, ring_count=20)
    sl = A.piece(None, .50, 8, 1)
    K.light("AREA", (1.2, 1.4, 1.8), 40, (.8, 1, .6), .6, (0, -.6, .4)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        x = lerp(-1.35, 1.25, u)
        r = .07 * math.sin(lt * 2.4)
        st.location, st.rotation_euler = (x, -.95, zz + .03 + .015 * math.sin(lt * 3)), (0, r, .1)
        a.put(x - .10, -.95, zz + .06 + .015 * math.sin(lt * 3), .1)
        a.E.rotation_euler.y = r
        a.set(t, 0, yaw=-.5, pitch=-.1, wide=.2, blink=lt - 1.5)
        sl.location, sl.rotation_euler = (x + .06, -.90, zz + .10), (.1 * math.sin(lt * 2), r, .5 + .1 * math.sin(lt * 1.7))
        bu(T, t, lt, b, .0, .75, lerp(.35, -.35, u), z=W_.h(0, .75), look=(lerp(-.9, .9, u), -.5), wide=.9, brow=.5, nod=.16, arms=(1.3, lerp(1.2, 2.2, seg(u, .4, .7))), blink=lt - 2.2)
        cam((lerp(.8, -.6, ease(u)), lerp(-3.4, -3.0, u), lerp(.55, .85, u)), (lerp(-.1, .1, u), 0, lerp(.75, .85, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mission(S, T):
    """This is our mission tonight. Ziad as a black cut-out before the giant moon; the lamp clicks on and draws the face out of the dark."""
    W_ = A.night(.55, clear=((-3.4, 3.4), (-9, 30)), moon=(0, 0))
    h0 = W_.h(0, 0)
    K.prim("uv_sphere", "mo2", K.pbr("mo2", (.95, .85, .50), .8, emit=(1, .78, .36), es=1.5, bump=.8, bscale=2.2), None, loc=(0, 22, 4.9), radius=4.6, segments=80, ring_count=50)
    z = A.ziad((0, 0, h0), 0, False)
    LM = bpy.data.objects["zlamp"]
    F = K.light("AREA", (.9, -1.7, h0 + 1.5), 0, (1, .78, .42), .5, (0, 0, h0 + 1.5))
    F.visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        k = seg(u, .20, .23)
        LM.data.energy, F.data.energy = 130 * k, 34 * k
        zi(T, t, z, (.30, -.38, 1.22, -1.3, .3), None, ease(seg(u, .3, .5)), brows=.5, yaw=lerp(-.55, .0, ease(seg(u, .05, .25))), pitch=.05, lean=.10 * ease(seg(u, .4, .8)), blink=lt - 1.3)
        cam((lerp(-.5, .15, ease(u)), lerp(-3.2, -1.9, ease(u)), h0 + lerp(1.05, 1.45, u)), (0, 0, h0 + lerp(1.45, 1.52, u)), 32, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_ready(S, T):
    """A secret mission? I am ready! And I have a cheese sandwich! He clicks to attention, then pulls it out from behind his back like a sword."""
    W_ = A.night(1.15)
    h0 = W_.h(0, 0)
    b = A.scout()
    X = A.Sandwich(None, 1.25)
    K.light("AREA", (1.5, -2.2, h0 + 2.), 60, (1, .80, .46), .7, (0, 0, h0 + 1)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .46, .60))
        bu(T, t, lt, b, 0, 0, lerp(.05, -.25, k), z=h0 + .10 * math.sin(PI * seg(u, .05, .16)) + .08 * math.sin(PI * seg(u, .5, .62)), look=(lerp(0, .5, k), lerp(.2, .35, k)), wide=.7, brow=.8, nod=-.08, arms=(lerp(2.75, 1.2, ease(seg(u, .4, .5))), lerp(.5, 2.35, k)), blink=lt - 1.3)
        G.hold(b, X.E, 1, (.02, -.05, .03), (0, .15 * math.sin(lt * 4), .5 * math.sin(lt * 2)))
        X.E.hide_render = k < .1
        for o in X.E.children_recursive:
            o.hide_render = k < .1
        cam((lerp(1.1, -.5, ease(u)), lerp(-2.9, -2.35, u), h0 + lerp(.9, 1.25, u)), (lerp(0, .12, u), 0, h0 + lerp(1.1, 1.25, u)), 30, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_eye(S, T):
    """And why the sandwich? Through the hole between two slices we see Ziad with one raised eyebrow."""
    W_ = A.night(1.1)
    h0 = W_.h(0, 0)
    z = A.ziad((0, .9, h0), .0, False)
    X = A.Sandwich(None, 1.0, loc=(.16, -.75, h0 + 1.30))
    X.E.rotation_euler = (.25, .1, .4)
    b = A.scout()
    K.light("AREA", (-1.4, -1.8, h0 + 2.), 44, (1, .80, .46), .7, (0, .5, h0 + 1.4)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        X.E.location = (lerp(-.05, .30, u), -.75, h0 + 1.28 + .03 * math.sin(lt * 5))
        X.E.rotation_euler = (.25, .1 + .2 * math.sin(lt * 3), .4 + lt * .5)
        bu(T, t, lt, b, 5, -5, 0)
        zi(T, t, z, (.24, -.36, 1.12, -1.3, .3), (-.26, -.30, 1.05, -1.2, .3), .8, brows=.9, yaw=.12 * math.sin(lt * 2), pitch=.05, blink=lt - .9)
        cam((lerp(-.35, .1, u), lerp(-1.75, -1.55, u), h0 + lerp(1.36, 1.44, u)), (.02, .6, h0 + 1.46), 28, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_agent(S, T):
    """No secret agent works while he is hungry! He tucks the sandwich under his lamp band like a badge, narrows the eyes, turns with a swing and rolls into the dark after the sails, on tiptoe."""
    W_ = A.night(1.1)
    X_ = Stream(120, W_.h, -3., 9., .13, .5)
    b = A.scout()
    X = A.Sandwich(bpy.data.objects["b_head"], .85, loc=(0, 0, .60))
    K.light("AREA", (-1.5, -2.2, 2.), 60, (1, .80, .46), .7, (0, 0, 1)).visible_glossy = False

    def anim(t, lt, u):
        W_.grass.set(t)
        X_.set(t)
        g = ease(seg(u, .55, .72))
        y = lerp(-.3, 3.2, seg(u, .66, 1.) ** 1.3)
        X.E.location.z = lerp(.95, .575, ease(seg(u, .05, .15)))
        bu(T, t, lt, b, .55, y, lerp(.12, 2.9, g), z=W_.h(.55, y) + .06 * abs(math.sin(lt * 9)) * g, look=(.7 * math.sin(lt * 1.7), .05), wide=.1, brow=-.35, tilt=.07 * math.sin(lt * 3), arms=(lerp(2.2, 1.6, g), lerp(1.5, 1.6, g)), blink=lt - 1.6)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.9, -3.1, u), lerp(1.25, 1.0, u)), (lerp(.4, .5, u), lerp(0, 1.4, g), lerp(1.1, .9, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim
