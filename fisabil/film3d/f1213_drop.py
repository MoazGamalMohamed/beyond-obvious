"""FILM 12, scene 13: the first drop, and what it wakes.

Lines: 0 B a cloud! A real cloud! | 1 Z take a deep breath. What do you smell? | 2 B a lovely smell! Lovelier than the smell of eggs! | 3 Z this is the smell of the earth when the rain touches it | (thunder; the first drop; then all of them) |
4 B water! Ziad, it is water! | 5 Z not glass. And not iron. And not stones | 6 B Ziad! The sand is moving! | (a head) | 7 B who are you?! Are you a frog? | 8 Z this is the toad of the desert. And this is your customer!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_first", "s_pop")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cloud)), dict(t0=w(1) - .3, f=live(s_breath)), dict(t0=w(2) - .3, f=live(s_smell)), dict(t0=w(3) - .3, f=live(s_earth)), dict(t0=T.we(3) + .15, f=live(s_first)), dict(t0=w(4) - .3, f=live(s_water)),
            dict(t0=w(5) - .3, f=live(s_notglass)), dict(t0=w(6) - .3, f=live(s_moves)), dict(t0=T.we(6) + .1, f=live(s_pop)), dict(t0=w(7) - .3, f=live(s_who)), dict(t0=w(8) - .3, f=live(s_toad)), dict(t0=w(8, 3) - .25, f=live(s_customer))]


WET = (.30, .85, .78)


def rain(n=260, box=((-4, 4), (-1.2, 7), (0, 5)), seed=1):
    return R.Drops(n, box, WET, .35, (.010, .018), 7, seed, "wtr")


class Splash:
    """Little crowns on the ground where drops land. set(t, k)."""

    def __init__(self, n=34, box=((-3, 3), (-1.2, 4)), seed=1, z=.02):
        q = np.random.default_rng(seed)
        self.n, self.z = n, z
        self.p, self.f, self.box = q.uniform(0, 1, n), q.uniform(1.6, 2.6, n), box
        self.D = W.Dots(n * 6, (.55, .95, .88), .5, "spl")
        self.a = np.arange(6) * PI / 3

    def set(self, t, k=1.):
        X, Rr = [], []
        for i in range(self.n):
            c = t * self.f[i] + self.p[i]
            j, g = int(c), c % 1
            x = lerp(*self.box[0], (math.sin(j * 12.9898 + i * 78.233) * 43758.5453) % 1)
            y = lerp(*self.box[1], (math.sin(j * 39.425 + i * 11.135) * 24634.6345) % 1)
            for a in self.a:
                X.append((x + .13 * g * math.cos(a + i), y + .13 * g * math.sin(a + i), self.z + .36 * g - .42 * g * g))
                Rr.append(.0085 * (1 - g) * (1 if i / self.n < k else 0))
        self.D.set(np.array(X), np.array(Rr))


def s_cloud(S, T):
    """A cloud! A real cloud! From below: the edge of the storm slides over us like the roof of a stadium, dark teal and gold at the rim; two small heads, Burghi rides rings round Ziad."""
    R.light("storm", 1, 90)
    R.sand("storm", 1, (150, 130), 45, n=280)
    R.Stall((-3.6, 4.5, 0), .35, 18)
    ST = R.Storm(44, 13, 110, 3)
    m = bpy.data.materials["stc"]
    q = random.Random(4)
    P = [o for o in bpy.data.objects if o.name == "sc"][0].data
    RF = K.empty("rf", (0, 0, 0))
    for i in range(46):
        o = bpy.data.objects.new("sc", P)
        K.link(o, RF)
        s = q.uniform(3, 6)
        o.location, o.scale, o.rotation_euler = (q.uniform(-34, 34), q.uniform(6, 40), 15 + q.uniform(-1, 2)), (s * 1.5, s * 1.3, s * .6), (0, 0, q.uniform(0, 6))
    z, b = R.ziad((0, .2, 0), .15), R.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RF.location.y = lerp(26, -6, u)
        ST.set(t, 0, math.exp(-6 * max(0, lt - 1.3)) if lt > 1.3 else 0, 2)
        a = lt * 2.6 - 1.2
        place(b, 1.15 * math.cos(a), .2 + .8 * math.sin(a), .08 * abs(math.sin(lt * 9)), a + PI)
        C.act(t, s, look=(.2, .9), wide=.9, brow=1., nod=-.16, arms=(2.9, 2.9), blink=lt - 1.1)
        hands(z, HANG, HANG, 0)
        K.face(z, brows=.8, pitch=-.22, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-4.6, -4.0, u), lerp(.45, .60, u)), (0, 2, lerp(2.2, 2.6, u)), 19, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_breath(S, T):
    """Take a deep breath. What do you smell? Ziad with shut eyes, the wind in the scarf, the chest rises; sand and dry petals fly past."""
    R.light("storm", -1)
    R.sand("storm", 2)
    R.Storm(44, 8, 100, 3)
    z = R.ziad((0, 0, 0), .15)
    q = np.random.default_rng(3)
    DU = W.Dots(160, (.85, .58, .28), .1, "du")
    P, r_ = q.uniform(0, 1, (160, 3)), q.uniform(.004, .011, 160)
    pm = K.pbr("ptl", (.95, .30, .02), .6, sss=.2)
    PT = [K.prim("uv_sphere", "fl", pm, None, scale=(.035, .06, .007), segments=20, ring_count=12) for _ in range(9)]
    d = T.we(1) - T.w(1) + .5

    def anim(t, lt, u):
        b = ease(seg(lt, .1, .9))
        hands(z, HANG, ((.62, -.10, 1.22 + .05 * b, -.6, .5), (-.62, -.10, 1.22 + .05 * b, -.6, .5)), b)
        K.face(z, brows=.5, lids=.92 * b * (1 - ease(seg(lt, d * .62, d * .74))), jaw=T.amp(t, "Z"), yaw=.05, pitch=-.14 * b * (1 - seg(lt, d * .6, d * .75)), lean=-.05 * b, blink=9)
        S3.wear(z)
        x = (P[:, 0] + lt * (.30 + .2 * P[:, 2])) % 1
        DU.set(np.stack([-3 + 6 * x, -1.2 + 3 * P[:, 1], .4 + 1.8 * P[:, 2] + .06 * np.sin(lt * 4 + P[:, 0] * 9)], 1), r_)
        for i, o in enumerate(PT):
            k = (i / 9 + lt * .34) % 1
            o.location = (-2.6 + 5.2 * k, -.8 + .22 * i, 1.0 + .10 * i + .18 * math.sin(lt * 3 + i * 2))
            o.rotation_euler = (lt * 4 + i, lt * 3 + i * 2, i)
        cam((lerp(-.8, .3, ease(u)), lerp(-2.8, -2.3, u), lerp(1.3, 1.5, u)), (0, 0, 1.44), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_smell(S, T):
    """A lovely smell! Lovelier than the smell of eggs! He breathes in so hard that he swells like a bubble, rises on the tip of his wheel and hovers, eyes shut."""
    R.light("storm", 1)
    R.sand("storm", 3)
    R.Storm(44, 8, 100, 3)
    b = R.burghi()
    q = np.random.default_rng(5)
    DU = W.Dots(140, (.90, .72, .36), .3, "du")
    P, r_ = q.uniform(0, 1, (140, 3)), q.uniform(.004, .010, 140)
    bd = bpy.data.objects["b_body"] if "b_body" in bpy.data.objects else None

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .0, 1.0))
        place(b, 0, 0, .28 * k + .04 * math.sin(lt * 3), .10 * math.sin(lt * 1.7))
        b.scale = (1 + .10 * k, 1 + .10 * k, 1 + .02 * k)
        C.act(t, s, look=(.1, .7), wide=.1, brow=.35, nod=-.14 * k, tilt=.10 * math.sin(lt * 2.4), arms=(2.0 + .3 * math.sin(lt * 2.4), 2.0 - .3 * math.sin(lt * 2.4)), blink=(lt % 1.1) - .45)
        ph = (P[:, 0] + lt * .55) % 1
        a = P[:, 1] * 6.28 + 2.2 * ph
        R_ = 1.7 * (1 - ph) ** 1.2 + .04
        DU.set(np.stack([R_ * np.cos(a), -.38 - .5 * R_ * np.abs(np.sin(a)), 1.25 + .28 * k + .8 * R_ * (P[:, 2] - .55)], 1), r_ * np.minimum(1, ph * 6))
        cam((lerp(.8, -.4, ease(u)), lerp(-3.4, -2.9, u), lerp(1.0, 1.35, u)), (0, 0, lerp(1.25, 1.50, u)), 22, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_earth(S, T):
    """This is the smell of the earth when the rain touches it. Down among the grains, a drop as big as a house lands, spreads, sinks into the pores; out of it rise tiny bubbles, burst at its skin and throw a golden mist into the air."""
    K.world((.05, .06, .045), 1)
    G.H_.gradient((0, 26, -8), (90, 40), [(0, (.30, .20, .08)), (.3, (.34, .34, .20)), (.6, (.10, .26, .24)), (1, (.02, .12, .13))], 1.)
    q = random.Random(4)
    ms = [K.pbr("gr%d" % i, c, .45, coat=.3, sss=.2, bump=.2, bscale=5) for i, c in enumerate(((.80, .42, .10), (.88, .60, .24), (.62, .28, .07), (.90, .74, .44)))]
    p = [K.prim("ico_sphere", "gr", m, None, subdivisions=4) for m in ms]
    for i, o in enumerate(p):
        c = [v.co * (1 + .28 * K.fbm(v.co.x * 1.6 + i * 5, v.co.y * 1.6, v.co.z * 1.6, 3)) for v in o.data.vertices]
        for v, w in zip(o.data.vertices, c):
            v.co = w
        o.hide_render = True
    for i in range(520):
        o = bpy.data.objects.new("gr", p[q.randrange(4)].data)
        K.link(o)
        s = q.uniform(.12, .27)
        o.location, o.scale, o.rotation_euler = (q.uniform(-3.6, 3.6), q.uniform(-1.6, 6), q.uniform(-.35, -.05)), (s * 1.2, s, s * .85), (q.random() * 6, q.random() * 6, 0)
    K.light("AREA", (-2.6, -2.6, 3.0), 170, (1, .82, .52), 1.3, (0, 0, 0))
    K.light("AREA", (2.6, 3.0, 2.0), 170, (.40, .95, .85), 1.4, (0, 0, .3))
    wm = K.pbr("bigw", (.40, .85, .78), .01, coat=1., alpha=.35, emit=(.1, .5, .45), es=.15)
    D = K.prim("uv_sphere", "bw", wm, None, segments=120, ring_count=70)
    bm = K.pbr("bub2", (.95, 1, .95), .02, coat=1., alpha=.45, emit=(.9, .9, .6), es=.3)
    B = [(K.prim("uv_sphere", "bb", bm, None, segments=30, ring_count=20), q.uniform(-.55, .55), q.uniform(-.40, .10), q.random(), q.uniform(.025, .06)) for _ in range(26)]
    M = W.Dots(700, (1, .72, .28), 1.6, "mist")
    r_ = np.random.default_rng(7)
    a, v, w, ph0 = r_.uniform(0, 6.28, 700), r_.uniform(.1, .6, 700), r_.uniform(.5, 1.5, 700), r_.uniform(0, 1, 700)
    rr = r_.uniform(.004, .012, 700)

    def anim(t, lt, u):
        h = seg(lt, .0, .45)
        g = max(0, lt - .45)
        fl = 1 - math.exp(-4 * g)
        wob = .10 * math.exp(-3 * g) * math.sin(16 * g)
        rx = lerp(.52, 1.02, fl) + wob
        hz = lerp(.60, .42, fl) - wob
        D.location = (0, -.1, lerp(3.0, .30, h * h) if h < 1 else .14)
        D.scale = (rx, rx * .85, hz)
        for o, x, y, p_, r in B:
            c = (g * .9 + p_) % 1
            top = hz * math.sqrt(max(.01, 1 - (x / rx) ** 2 - ((y + .1) / (rx * .85)) ** 2)) + .14
            o.location = (x, y, lerp(.0, top, c))
            o.scale = ((r * (.5 + .7 * c)) if g > .2 and c < .97 else .0001,) * 3
        ph = (ph0 + g * .45) % 1
        on = (g > .35) & (ph0 + g * .45 > 1.05)
        M.set(np.stack([(.55 * np.cos(a) + .5 * ph * v * np.cos(a * 3)) , -.1 + .4 * np.sin(a), .42 + 1.3 * w * ph ** .7 + .08 * np.sin(a * 5 + lt * 3)], 1), np.where(on, rr * (1 - ph), 0))
        cam((lerp(-1.5, .7, ease(u)), lerp(-4.3, -3.3, u), lerp(1.7, 1.0, u)), (0, 0, lerp(.55, .62, u)), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_first(S, T):
    """Thunder. Out of the black cloud comes one single drop; we fall with it, the desert turns below; in it, upside down, the whole world; it goes down on Burghi's straw hat: tock. Silence. Then everything comes down."""
    R.light("storm", 1, 90)
    R.sand("storm", 1, (150, 130), 45, n=260)
    ST = R.Storm(44, 8, 100, 3)
    b, z = R.burghi(), R.ziad((-1.0, .3, 0), .5)
    D = K.prim("uv_sphere", "dr", K.pbr("wtr1", (.55, .95, .88), .01, coat=1., alpha=.55, emit=(.2, .6, .55), es=.3), None, segments=80, ring_count=50)
    HL = K.prim("uv_sphere", "drh", K.pbr("5w", (1, 1, 1), .1, emit=(1, 1, .95), es=3.), None, segments=20, ring_count=12)
    RN = rain(320)
    SP = Splash()
    d = T.w(4) - .3 - T.we(3) - .15
    h = d * .52
    CR = W.Dots(24, (.55, .95, .88), .5, "crn")

    def anim(t, lt, u):
        ST.set(t, 0, max(math.exp(-7 * lt), .7 * math.exp(-8 * max(0, lt - .22)) * (lt > .22)), 1)
        k = min(1, lt / h)
        zt = b.location.z + 1.86
        zz = lerp(8.5, 1.84, k ** 1.25)
        g = max(0, lt - h)
        place(b, .15, 0, -.03 * math.exp(-8 * g) * (g > 0), .05)
        hv = ease(seg(g, .55, .75))
        C.act(t, 0, look=(0, lerp(.95, 1., k)), wide=lerp(.5, 1., seg(g, .1, .25)), brow=.7, nod=-.10, arms=(1.2 + 1.5 * hv, 1.2 + 1.5 * hv), blink=g - .12 if g else 9)
        hands(z, HANG, ((.52, -.20, 1.20 + .1 * hv, -.9, .5), (-.52, -.20, 1.20 + .1 * hv, -.9, .5)), .4 + .6 * hv)
        K.face(z, brows=.6, pitch=-.18, yaw=.1, blink=lt - 1.)
        S3.wear(z)
        w = .10 * math.sin(lt * 17)
        D.location, HL.location = (.15, -.05, zz), (.15 - .03, -.05 - .055, zz + .035)
        D.scale = (.075 * (1 + w), .075 * (1 + w), .085 * (1 - w)) if g == 0 else (.0001,) * 3
        HL.scale = (.014, .006, .014) if g == 0 else (.0001,) * 3
        a = np.arange(24) * 2 * PI / 24
        CR.set(np.stack([.15 + (.05 + .9 * g) * np.cos(a), -.05 + (.05 + .9 * g) * np.sin(a), 1.88 + 1.7 * g - 4.9 * g * g + 0 * a], 1), np.full(24, .017 * math.exp(-3 * g) * (g > 0)))
        r = seg(g, .55, .8)
        RN.set(t, 9., .4, r)
        SP.set(t, r)
        c = ease(seg(lt, h * .80, h * 1.15))
        cz = zz + .05
        cam((lerp(.55, .3, c), lerp(-1.15, -3.3, c), lerp(cz + .10, 1.35, c)), (lerp(.15, -.15, c), 0, lerp(cz, 1.35, c)), lerp(26, 22, c), roll=lerp(.25, .0, ease(min(1, k))))
        return {}
    return anim


def s_water(S, T):
    """Water! Ziad, it is water! He throws his own umbrella away and takes the whole sky with both arms, whirls, a wheel of spray round him."""
    R.light("storm", -1)
    R.sand("storm", 4)
    R.Storm(44, 8, 100, 3)
    for i, (x, y, r) in enumerate(((-.9, -.4, .55), (1.1, .5, .75), (-.4, 1.6, .9), (2.4, -.3, .5))):
        R.puddle((x, y, .035), r, i)
    b = R.burghi()
    U = R.Um(1)
    RN, SP = rain(300, seed=4), Splash(40, seed=4)
    WH = W.Dots(150, (.55, .95, .88), .5, "whl")
    q = np.random.default_rng(2)
    a0, v = q.uniform(0, 6.28, 150), q.uniform(.5, 1.2, 150)
    p = q.uniform(0, 1, 150)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .5)
        SP.set(t)
        place(b, .0, 0, .14 * abs(math.sin(lt * 7)), lt * 5 if lt > 1.0 else .2 * math.sin(lt * 9) + 5 * max(0, lt - 1.0))
        C.act(t, s, look=(.1, .8), wide=.7, brow=1., nod=-.12, tilt=.12 * math.sin(lt * 7), arms=(2.5 + .2 * math.sin(lt * 9), 2.5 - .2 * math.sin(lt * 9)), blink=(lt % 1.2) - .8)
        U.E.location, U.E.rotation_euler = (.6 + 1.3 * lt, .3 + 1.4 * lt, 1.3 + 2.4 * lt - 1.2 * lt * lt), (-1.3 * lt, 1.1 * lt, 2 * lt)
        ph = (p + lt * 1.6) % 1
        a = a0 + 3.5 * ph
        WH.set(np.stack([(.35 + 1.3 * ph * v) * np.cos(a), (.35 + 1.3 * ph * v) * np.sin(a), 1.3 + .7 * ph - 1.9 * ph * ph + .2 * (v - .8)], 1), .013 * (1 - ph) * (1 if lt > .5 else 0))
        cam((lerp(-1.3, 1.1, ease(u)), lerp(-3.9, -3.4, u), lerp(.7, 1.5, u)), (0, 0, 1.30), 21, roll=lerp(-.09, .08, u))
        return {}
    return anim


def s_notglass(S, T):
    """Not glass. And not iron. And not stones. Rain hangs almost still; before Ziad's face, one after the other, a blue splinter, a glowing iron drop and a stone come down, and each turns to water at the touch of his finger."""
    R.light("storm", 1)
    R.sand("storm", 5)
    R.Storm(44, 8, 100, 3)
    z = R.ziad((-.38, .05, 0), .40)
    RN = rain(150, ((-3, 3), (.7, 6), (0, 4)), seed=6)
    gl = K.pbr("glb", (.02, .20, .75), .05, coat=1., alpha=.75, emit=(.02, .2, .7), es=.3)
    A = K.prim("ico_sphere", "sh1", gl, None, scale=(.05, .015, .11), subdivisions=1, bevel=.002)
    for p in A.data.polygons:
        p.use_smooth = False
    B = K.prim("uv_sphere", "sh2", K.pbr("irn", (.5, .10, .01), .25, .3, emit=(1, .22, .01), es=1.6), None, scale=(.055, .055, .075), segments=40, ring_count=26)
    C_ = R.rock(None, .075, 9, (.12, .07, .05))
    O = [A, B, C_]
    s0 = [Vector(o.scale) for o in O]
    BU = W.Dots(180, (.55, .95, .88), .5, "bst")
    q = np.random.default_rng(4)
    N = q.normal(0, 1, (180, 3))
    N /= np.linalg.norm(N, axis=1)[:, None]
    v = q.uniform(.2, 1., 180)
    W_ = T.lines[5]["words"]
    n = len(W_)
    ts = [T.w(5, min(n - 1, int(round(k * n / 3)))) - T.w(5) + .3 for k in range(3)]
    d = T.we(5) - T.w(5) + .6

    def anim(t, lt, u):
        RN.set(t * .12, 7.)
        X, Rr = np.zeros((180, 3)), np.zeros(180)
        tap = 0.
        for i, (o, c, t0) in enumerate(zip(O, s0, ts)):
            hit = t0 + .42
            k = seg(lt, t0 - .35, hit)
            g = lt - hit
            p = Vector((.34, -.52, lerp(2.3, 1.46, k ** .8)))
            o.location = p
            o.rotation_euler = (lt * 2, lt * 3, lt)
            o.scale = c if 0 < k and g < 0 else (.0001,) * 3
            tap = max(tap, 1 - abs(g) * 5)
            if g > 0:
                m = slice(i * 60, i * 60 + 60)
                X[m] = np.array((.34, -.52, 1.46)) + N[m] * (v[m] * (1 - math.exp(-4 * g)) * .38)[:, None] - np.array((0, 0, 1.6 * g * g))
                Rr[m] = .017 * math.exp(-1.7 * g)
        BU.set(X, Rr)
        tap = max(0, tap)
        hands(z, HANG, ((.44, -.36 - .06 * tap, 1.32 + .05 * tap, -.3, .15), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.22, pitch=-.03, blink=lt - d * .7)
        S3.wear(z)
        cam((lerp(-.5, .5, ease(u)), lerp(-2.7, -2.3, u), lerp(1.35, 1.5, u)), (.04, 0, 1.47), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def mound(h=1., seed=2):
    """A heap of wet sand that can crack open. Returns (object, set(k, open))."""
    n, k = 90, 26
    v = [(0, 0, 0)] + [(0, 0, 0)] * (n * k)
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(k - 1) for i in range(n)]
    o = K.mesh("mnd", v, f, K.pbr("wsd", (.42, .25, .09), .55, coat=.3, bump=.7, bscale=22, col2=(.32, .18, .06), cscale=5), None)
    A = np.repeat(np.arange(n)[None] * 2 * PI / n, k, 0)
    R0 = np.repeat(((np.arange(k) + 1) / k)[:, None], n, 1)
    nz = np.array([[K.fbm(r * math.cos(a) * 3 + seed, r * math.sin(a) * 3, seed, 3) for a, r in zip(x, y)] for x, y in zip(A, R0)])

    def put(k_, op=0., t=0.):
        """k_ height 0..1, op 0..1 crater."""
        r = R0 * .62
        z = .26 * k_ * np.exp(-(r / .30) ** 2) * (1 + .5 * nz) + .02 * k_ * np.sin(A * 5 + t * 30) * np.exp(-(r / .3) ** 2)
        z = z * (1 - op * np.exp(-(r / .24) ** 4)) - .06 * (R0 > .97) + .035 * np.maximum(0, nz) * k_ * (R0 < .9)
        P = np.concatenate([[[0, 0, z[0].mean()]], np.stack([r * np.cos(A), r * np.sin(A), z], 2).reshape(-1, 3)])
        o.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        o.data.update()
    return o, put


def s_moves(S, T):
    """Ziad! The sand is moving! Between the puddles a bump wanders about, stops at his wheel, goes round it; he lifts the wheel, he lifts his apron."""
    R.light("storm", 1)
    R.sand("storm", 6)
    R.Storm(44, 8, 100, 3)
    R.puddle((-1.2, .5, .035), .7, 2)
    R.puddle((1.5, 1.0, .035), .8, 3)
    b = R.burghi()
    RN, SP = rain(260, seed=8), Splash(36, seed=8)
    o, put = mound()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .4)
        SP.set(t)
        k = ease(seg(u, .0, .75))
        a = lerp(-2.4, .9, k)
        x, y = .95 * math.sin(a), -.55 - .30 * math.cos(a)
        o.location = (x, y, .0)
        put(.85 + .15 * math.sin(lt * 11), 0, t)
        place(b, .05, .20, .22 * ease(seg(lt, .3, .6)) + .05 * math.sin(lt * 13), .5 * x)
        C.act(t, s, look=(max(-.9, min(.9, x)), -.9), wide=1., brow=-.7, nod=.16, tilt=.08 * math.sin(lt * 17), arms=(2.3, 2.3), blink=lt - 1.2)
        cam((lerp(1.2, -.5, ease(u)), lerp(-3.6, -3.2, u), lerp(1.9, 1.4, u)), (.05, -.2, lerp(.85, .80, u)), 22, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_pop(S, T):
    """The bump stops. Swells. A crack; plop: a round wet head with two golden cat eyes, a lump of sand for a hat; it blinks, one eye, then the other."""
    R.light("storm", -1)
    R.sand("storm", 7)
    R.Storm(44, 8, 100, 3)
    R.puddle((-.9, .5, .035), .6, 4)
    TD = R.Toad((0, .02, -.40), 1.)
    o, put = mound()
    RN, SP = rain(180, ((-2.4, 2.4), (-.5, 4), (0, 3)), seed=9), Splash(30, ((-1.6, 1.6), (-.7, 2)), seed=9)
    CL = W.Dots(110, (.42, .25, .09), .0, "cld")
    q = np.random.default_rng(3)
    a, v, w = q.uniform(0, 6.28, 110), q.uniform(.3, 1.1, 110), q.uniform(.9, 2.6, 110)
    r_ = q.uniform(.008, .028, 110)
    HT = K.prim("ico_sphere", "hts", K.pbr("wsd", (.42, .25, .09), .55), TD.B, loc=(0, -.02, .40), scale=(.10, .09, .045), subdivisions=4)
    d = T.w(7) - .3 - T.we(6) - .1
    h = d * .30

    def anim(t, lt, u):
        RN.set(t, 8., .3)
        SP.set(t)
        g = max(0, lt - h)
        k = 1 - math.exp(-9 * g) * math.cos(17 * g)
        put(lerp(.6, 1.25, ease(min(1, lt / h))) if g == 0 else 1.05, min(1, g * 9), t if g == 0 else 0)
        TD.R.location.z = -.46 + .43 * k * (g > 0)
        TD.pose(t, look=(lerp(-.7, .0, ease(seg(g, .75, .95))), .1), lids=1 - ease(seg(g, .22, .40)), squash=-.12 * math.exp(-6 * g) * (g > 0), wide=.3)
        if .95 < g < 1.12:
            TD.e[0][2].rotation_euler.x = 1.62
        if 1.12 <= g < 1.28:
            TD.e[1][2].rotation_euler.x = 1.62
        CL.set(np.stack([(.10 + v * g) * np.cos(a), (.10 + v * g) * np.sin(a), .25 + w * g - 4.6 * g * g], 1), r_ * (g > 0))
        cam((lerp(-.8, .35, ease(u)), lerp(-2.1, -1.55, u), lerp(.70, .52, u)), (0, 0, lerp(.16, .27, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Who are you?! Are you a frog? He lies flat before the hole, visor to nose with the toad; the toad looks once, slowly, at him from left to right."""
    R.light("storm", 1)
    R.sand("storm", 8)
    R.Storm(44, 8, 100, 3)
    TD = R.Toad((.42, -.35, .04), 1.05)
    o, put = mound()
    o.location = (.42, -.35, 0)
    put(.9, 1.)
    b = R.burghi()
    RN, SP = rain(220, ((-3, 3), (.4, 6), (0, 3.6)), seed=10), Splash(30, ((-2, 2), (.2, 3)), seed=10)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        TD.pose(t, look=(lerp(-.9, -.4, u), .5), yaw=-.75, wide=.4, blink=lt - .9)
        place(b, -.62, -.05, -.30, .9)
        b.rotation_euler.x = 0
        b.rotation_euler.y = .42
        C.act(t, s, look=(.7, -.55), wide=.9, brow=.5, nod=.10, yaw=.05, tilt=.06 * math.sin(lt * 6), arms=(1.5, 1.8), blink=lt - 1.3)
        cam((lerp(.9, .0, ease(u)), lerp(-3.0, -2.5, u), lerp(.75, .85, u)), (.0, -.1, lerp(.68, .72, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_toad(S, T):
    """This is the toad of the desert. Presentation like of a king: rain opens like a curtain round it, it sits on its little hill, the throat goes, drops run off the golden eyes."""
    R.light("storm", -1)
    R.sand("storm", 9)
    R.Storm(44, 8, 100, 3)
    TD = R.Toad((0, 0, .10), 1.15)
    o, put = mound()
    o.scale = (1.4, 1.4, .8)
    put(1., .15)
    R.puddle((-.9, .4, .035), .7, 5)
    R.puddle((1.0, .1, .035), .6, 6)
    RN, SP = rain(240, ((-3, 3), (-.6, 5), (0, 3.2)), seed=11), Splash(36, ((-1.8, 1.8), (-.8, 2.6)), seed=11)
    DR = W.Dots(40, (.70, 1, .92), .5, "dw")
    q = np.random.default_rng(5)
    a, h = q.uniform(PI, 2 * PI, 40), q.uniform(.1, .95, 40)

    def anim(t, lt, u):
        RN.set(t, 8., .2)
        SP.set(t)
        TD.pose(t, look=(lerp(-.6, .1, ease(u)), .15), yaw=lerp(.5, .05, ease(u)), blink=lt - 1.0, arms=0)
        TD.R.location.z = .13
        cam((lerp(-1.5, .5, ease(u)), lerp(-1.9, -1.55, u), lerp(.30, .48, u)), (0, 0, lerp(.34, .36, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_customer(S, T):
    """And this is your customer! Ziad's hand holds the envelope beside it; the toad lifts its own small wet hand: the same, finger for finger. Burghi's chin falls down on its spring behind."""
    R.light("storm", 1)
    R.sand("storm", 10)
    R.Storm(44, 8, 100, 3)
    TD = R.Toad((-.30, -.50, .02), 1.10)
    b = R.burghi()
    E = R.envelope(None, 1.35)
    RN, SP = rain(220, ((-3, 3), (.7, 6), (0, 3.6)), seed=12), Splash(30, ((-2, 2), (.2, 3)), seed=12)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        RN.set(t, 9., .3)
        SP.set(t)
        k = ease(seg(lt, .15, .5))
        TD.pose(t, look=(.8, .2), yaw=.10, wide=.5, arms=.95 * k, blink=lt - 1.0)
        E.location, E.rotation_euler = (lerp(1.3, .30, k), -.56, lerp(.9, .42, k)), (-.12, .04 * math.sin(lt * 4), -.10)
        g = seg(lt, .6, .8)
        place(b, .10, .85, 0, 0)
        C.act(t, 0, look=(-.1, -.9), wide=lerp(.4, 1., g), brow=lerp(.2, 1., g), nod=.15, arms=(1.2 + 1.3 * g, 1.2 + 1.3 * g), blink=lt - .5)
        cam((lerp(.6, -.15, ease(u)), lerp(-2.8, -2.3, u), lerp(.85, .75, u)), (.02, -.2, lerp(.72, .66, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim
